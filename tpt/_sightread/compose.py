"""Rule-based composer: chords -> voice-led inner parts and bass, accompaniment styles, percussion. The author writes the tune
(melody, optional counter-melody) and the chord plan per section; everything else is generated from them, in concert pitch, once."""
import re
from dataclasses import dataclass, field
from core import *

# ------------------------------------------------------------------ chords
ROMAN = re.compile(r"(b|#)?(VII|VI|IV|V|III|II|I|vii|vi|iv|v|iii|ii|i)(o|\+|h)?(M7|7)?(65|43|42|64|6)?")
_ORD = ["i", "ii", "iii", "iv", "v", "vi", "vii"]

@dataclass
class Chord:
    key: Key; num: str; tones: list; inv: int; seventh: bool
    @property
    def pcs(self): return [t[0] for t in self.tones]
    @property
    def root_pc(self): return self.tones[0][0]
    @property
    def bass_tone(self): return self.tones[self.inv]

def chord_of(key, num):
    m = ROMAN.fullmatch(num)
    if not m: raise ValueError(f"bad chord {num!r}")
    pre, rn, q, ext, fig = m.groups()
    s = _ORD.index(rn.lower()); a = {"b": -1, "#": 1, None: 0}[pre]
    root = (key.tonic_pc + key.scale[s] + a) % 12
    upper = rn.isupper()
    ivs = [0, 3, 6] if q in ("o", "h") else [0, 4, 8] if q == "+" else [0, 4, 7] if upper else [0, 3, 7]
    seventh = ext is not None or fig in ("65", "43", "42")
    if seventh:
        ivs.append(11 if ext == "M7" else 9 if q == "o" else 10)
    inv = {None: 0, "6": 1, "65": 1, "64": 2, "43": 2, "42": 3}[fig]
    tones = []
    for k, iv in enumerate(ivs):
        pc = (root + iv) % 12; st = (s + 2 * k) % 7
        tones.append((pc, st, (pc - (key.tonic_pc + key.scale[st]) + 6) % 12 - 6))
    return Chord(key, num, tones, inv, seventh)

@dataclass
class Slot:
    bar: int; t0: int; dur: int; chord: Chord; key: Key
    h1: tuple = None; h2: tuple = None; bass: tuple = None       # (midi, s, a)

def parse_chords(text, ctxs):
    """'I | IV V | ii*3 V' -> slots. Chords in one bar share it equally, or by weights (X*3 Y)."""
    bars = [b.strip() for b in text.split("|")]
    if len(bars) != len(ctxs): raise ValueError(f"{len(bars)} chord bars, {len(ctxs)} expected")
    slots = []
    for btxt, cx in zip(bars, ctxs):
        toks = btxt.split(); ws = [int(t.split("*")[1]) if "*" in t else 1 for t in toks]
        tot = sum(ws); t = 0
        for tok, w in zip(toks, ws):
            d = cx.meter.ticks * w // tot
            if d * tot != cx.meter.ticks * w: raise ValueError(f"bar {cx.n}: chords do not divide the bar")
            slots.append(Slot(cx.n, t, d, chord_of(cx.key, tok.split("*")[0]), cx.key)); t += d
    return slots

# ------------------------------------------------------------------ voice leading (inner parts)
def _cands(chord, lo, hi):
    return [(m, s, a) for (pc, s, a) in chord.tones for m in range(lo, hi + 1) if m % 12 == pc]

def _perfect(x, y): return abs(x - y) % 12 in (0, 7)

def voice_lead(slots, mel_at, win, key_at, inversions=False):
    """Dynamic programme over chord slots for the two inner parts h1 (upper) and h2 (lower) and, when `inversions` is on, the bass tone
    (root, or the chord's third at a small cost). Minimises motion; forbids crossing; penalises parallel 5ths/8ves (including against the
    tune), clashes with the tune, a missing chord third or seventh, a doubled leading tone, wide spacing and big leaps."""
    blo, bhi = win["bass"]
    states = []
    for sl in slots:
        ch = sl.chord
        tones = [(ch.inv, 0)] if (ch.inv or not inversions) else [(0, 0), (1, 7)]       # (tone index, cost)
        bopts = []
        for k, cost in tones:
            pc, st, al = ch.tones[k]
            for m in range(blo, bhi + 1):
                if m % 12 == pc: bopts.append(((m, st, al), cost))
        c1 = _cands(ch, *win["h1"]); c2 = _cands(ch, *win["h2"])
        sts = [(x, y, b, cost) for x in c1 for y in c2 for (b, cost) in bopts if x[0] > y[0] and y[0] > b[0]]
        if not sts: raise ValueError(f"bar {sl.bar}: no voicing of {sl.chord.num} in windows {win}")
        states.append(sts)
    ltpc = lambda sl: (sl.key.tonic_pc - 1) % 12
    def local(i, st):
        sl = slots[i]; h1, h2, bs, bcost = st; c = bcost; mel = mel_at(sl.bar, sl.t0)
        voices = [h1[0], h2[0], bs[0]] + ([mel[0]] if mel else [])
        third = sl.chord.tones[1][0]; sev = sl.chord.tones[3][0] if sl.chord.seventh else None
        if third not in {v % 12 for v in voices}: c += 25
        if sev is not None and sev not in {v % 12 for v in voices}: c += 12
        if sl.chord.root_pc not in {v % 12 for v in voices}: c += 8
        if sum(1 for v in voices if v % 12 == ltpc(sl)) > 1 and sl.chord.root_pc != ltpc(sl): c += 40
        if mel and mel[1]:
            for v in (h1[0], h2[0], bs[0]):
                if abs(v - mel[0]) % 12 in (1, 11): c += 40
        if abs(h1[0] - h2[0]) > 12: c += (abs(h1[0] - h2[0]) - 12) * 2
        if h1[0] == h2[0]: c += 6
        return c
    def trans(i, a, b):
        pa, pb = slots[i - 1], slots[i]; c = 0
        va = [a[0][0], a[1][0], a[2][0]]; vb = [b[0][0], b[1][0], b[2][0]]
        ma, mb = mel_at(pa.bar, pa.t0), mel_at(pb.bar, pb.t0)
        if ma and mb: va.append(ma[0]); vb.append(mb[0])
        for k in (0, 1):
            d = abs(vb[k] - va[k]); c += d + (max(0, d - 7) * 2)
        c += abs(vb[2] - va[2]) * 0.3
        for x in range(len(va)):
            for y in range(x + 1, len(va)):
                if _perfect(va[x], va[y]) and _perfect(vb[x], vb[y]) and abs(va[x] - va[y]) % 12 == abs(vb[x] - vb[y]) % 12 \
                        and va[x] != vb[x] and va[y] != vb[y] and (vb[x] - va[x]) * (vb[y] - va[y]) > 0:
                    c += 30
        return c
    INF = 10 ** 9; best = [{} for _ in slots]; back = [{} for _ in slots]
    for st in states[0]: best[0][st] = local(0, st)
    for i in range(1, len(slots)):
        for st in states[i]:
            lc = local(i, st); bv, bp = INF, None
            for pst, pv in best[i - 1].items():
                v = pv + trans(i, pst, st)
                if v < bv: bv, bp = v, pst
            best[i][st] = bv + lc; back[i][st] = bp
    st = min(best[-1], key=best[-1].get)
    for i in range(len(slots) - 1, -1, -1):
        slots[i].h1, slots[i].h2, slots[i].bass = st[0], st[1], st[2]; st = back[i].get(st)

# ------------------------------------------------------------------ bar assembly helpers
def mkev(t, d, p, **kw):
    e = Ev(t, d, **kw)
    if p is not None: e.midi, e.s, e.a = p
    return e

def fill(hits, ticks, who=""):
    """hits: list of Ev (t, dur) possibly unsorted; returns the bar with explicit rests; refuses overlaps / overflow."""
    hits = sorted(hits, key=lambda e: e.t); out, t = [], 0
    for e in hits:
        if e.t < t: raise ValueError(f"{who}: overlapping events at tick {e.t}")
        if e.t > t: out.append(Ev(t, e.t - t))
        out.append(e); t = e.t + e.dur
    if t > ticks: raise ValueError(f"{who}: events run past the bar ({t} > {ticks})")
    if t < ticks: out.append(Ev(t, ticks - t))
    return out

def merge_rests(bar):
    out = []
    for e in bar:
        if out and out[-1].midi is None and e.midi is None and not e.drum and not out[-1].drum: out[-1].dur += e.dur
        else: out.append(e)
    return out

class Ctx:
    """everything a style needs about one bar"""
    def __init__(self, cx, slots, win, sec, bar_in_sec, n_bars):
        self.cx, self.slots, self.win, self.sec, self.i, self.nb = cx, slots, win, sec, bar_in_sec, n_bars
    def slot(self, t):
        for sl in self.slots:
            if sl.t0 <= t < sl.t0 + sl.dur: return sl
        return self.slots[-1]
    @property
    def ticks(self): return self.cx.meter.ticks
    @property
    def last(self): return self.i == self.nb - 1

def _near(win, pc, anchor, prefer_low=True):
    opts = [m for m in range(win[0], win[1] + 1) if m % 12 == pc]
    return min(opts, key=lambda x: (abs(x - anchor), x if prefer_low else -x)) if opts else anchor

def bass_pitch(role, sl, nxt, win):
    """role: root fifth third oct app (approach to the next slot's bass). Returns (midi, s, a) in the bass window."""
    anchor = sl.bass[0]; ch = sl.chord
    if role == "root": return sl.bass
    if role == "oct":
        up = anchor + 12
        return (up, sl.bass[1], sl.bass[2]) if up <= win[1] else sl.bass
    k = {"fifth": 2, "third": 1}.get(role)
    if k is not None:
        for kk in (k, 3 - k, 0):                                  # the requested tone, else the other one, else the root: whichever has a note inside the bass window
            pc, s, a = ch.tones[kk]
            if any(m % 12 == pc for m in range(win[0], win[1] + 1)): return (_near(win, pc, anchor), s, a)
        return sl.bass
    if role == "app":                                    # diatonic step toward the next bass note
        tgt = nxt.bass[0] if nxt else anchor
        up = tgt > anchor
        sc = sl.key.scale; best = None
        for s in range(7):
            pc = (sl.key.tonic_pc + sc[s]) % 12
            for m in range(win[0], win[1] + 1):
                if m % 12 == pc and 0 < abs(m - tgt) <= 2 and (m < tgt if up else m > tgt):
                    cand = (m, s, 0)
                    if best is None or abs(m - anchor) < abs(best[0] - anchor): best = cand
        return best or sl.bass
    raise ValueError(role)

# ------------------------------------------------------------------ styles: each returns {voice: [Ev]} for ONE bar (concert pitch)
def _hit(v, t, d, sl, role, art="", tag=""):
    return mkev(t, d, getattr(sl, role), art=art, tag=tag)

def st_homo(c, mel_bar):
    """chorale: inner parts and bass attack with every melody note of a quarter or longer (and at every chord change)"""
    pts = sorted({e.t for e in mel_bar if e.midi is not None and e.dur >= 12} | {sl.t0 for sl in c.slots} | {0})
    out = {"h1": [], "h2": [], "bass": []}
    for k, t in enumerate(pts):
        end = pts[k + 1] if k + 1 < len(pts) else c.ticks; sl = c.slot(t)
        for v, role in (("h1", "h1"), ("h2", "h2"), ("bass", "bass")):
            out[v].append(mkev(t, end - t, getattr(sl, role)))
    return out

def st_waltz(c, mel_bar):
    out = {"h1": [], "h2": [], "bass": []}; alt = c.i % 2 == 1
    for sl in c.slots:
        role = "fifth" if (alt and sl.dur >= c.ticks) else "root"
        out["bass"].append(mkev(sl.t0, 12, bass_pitch(role, sl, None, c.win["bass"]), art="-"))
    for t in range(12, c.ticks, 12):
        sl = c.slot(t)
        out["h1"].append(mkev(t, 12, sl.h1, art="!")); out["h2"].append(mkev(t, 12, sl.h2, art="!"))
    return out

def st_march(c, mel_bar):
    sc = c.ticks // 24                                    # 2/4 -> 1, 2/2 -> 2
    out = {"h1": [], "h2": [], "bass": []}
    for b in range(2):
        t = b * 12 * sc; sl = c.slot(t); nxt = None
        role = "root" if b == 0 or sl.t0 == t else "fifth"
        out["bass"].append(mkev(t, 6 * sc, bass_pitch(role, sl, nxt, c.win["bass"]), art="!"))
        t2 = t + 6 * sc; sl2 = c.slot(t2)
        out["h1"].append(mkev(t2, 6 * sc, sl2.h1, art="!")); out["h2"].append(mkev(t2, 6 * sc, sl2.h2, art="!"))
    return out

def st_swing(c, mel_bar):
    out = {"h1": [], "h2": [], "bass": []}
    for q in range(4):
        t = q * 12; sl = c.slot(t); nxt = None
        for s2 in c.slots:
            if s2.t0 > sl.t0: nxt = s2; break
        if q == 0 or t == sl.t0: role = "root"
        elif q == 1: role = "third" if (c.i % 2 == 0) else "fifth"
        elif q == 2: role = "fifth" if (c.i % 2 == 0) else "oct"
        else: role = "app"
        if q == 3 and not nxt:
            nxt = c.slot(0)
            if c.last: role = "fifth"
        out["bass"].append(mkev(t, 12, bass_pitch(role, sl, nxt, c.win["bass"]), art="-"))
    cells = [[(12, 12), (36, 12)], [(0, 18), (18, 6)]][c.i % 2 if c.sec.get("comp", "alt") == "alt" else 0]
    for (t, d) in cells:
        sl = c.slot(t); out["h1"].append(mkev(t, d, sl.h1, art="!" if d < 18 else "-")); out["h2"].append(mkev(t, d, sl.h2, art="!" if d < 18 else "-"))
    return out

def st_jig(c, mel_bar):
    out = {"h1": [], "h2": [], "bass": []}
    for b in range(2):
        t = b * 18; sl = c.slot(t)
        out["bass"].append(mkev(t, 18, bass_pitch("root" if b == 0 or sl.t0 == t else "fifth", sl, None, c.win["bass"]), art="-"))
        for u in (6, 12):
            sl2 = c.slot(t + u); out["h1"].append(mkev(t + u, 6, sl2.h1, art="!")); out["h2"].append(mkev(t + u, 6, sl2.h2, art="!"))
    return out

def st_drive(c, mel_bar):
    """Year 3-4 drive: eighth-note bass in the meter's groups, chops on group starts and syncopations"""
    out = {"h1": [], "h2": [], "bass": []}; t = 0
    for gi, g in enumerate(c.cx.meter.beats):
        sl = c.slot(t)
        for k in range(g // 6):
            role = "root" if (k == 0 or sl.t0 == t + k * 6) else ("fifth" if k % 3 == 2 else "root")
            out["bass"].append(mkev(t + k * 6, 6, bass_pitch(role, c.slot(t + k * 6), None, c.win["bass"]), art=">" if k == 0 else "!"))
        d = min(g, 18) if (gi == 0 or g >= 18) else g
        out["h1"].append(mkev(t, d, sl.h1, art=">")); out["h2"].append(mkev(t, d, sl.h2, art=">"))
        t += g
    return out

def st_rock(c, mel_bar):
    """eighth-note bass with an octave lift, backbeat chord stabs on 2 and 4 and a push into the next chord"""
    out = {"h1": [], "h2": [], "bass": []}; pat = ["root", "root", "oct", "root", "root", "root", "fifth", "app"] if c.i % 2 == 0 else ["root", "root", "root", "oct", "root", "fifth", "root", "app"]
    for k in range(c.ticks // 6):
        t = k * 6; sl = c.slot(t); nxt = None
        for s2 in c.slots:
            if s2.t0 > sl.t0: nxt = s2; break
        nxt = nxt or c.slot(0)
        role = "root" if t == sl.t0 else pat[k % 8]
        out["bass"].append(mkev(t, 6, bass_pitch(role, sl, nxt, c.win["bass"]), art=">" if k % 4 == 0 else "!"))
    for t in range(12, c.ticks, 24):
        sl = c.slot(t); d = 6 if (c.i % 4 == 3 and c.ticks >= 48 and t == 36) else 12
        out["h1"].append(mkev(t, d, sl.h1, art=">")); out["h2"].append(mkev(t, d, sl.h2, art=">"))
    if c.i % 4 == 3 and c.ticks >= 48:                     # a pushed chord on the "and" of 4
        sl = c.slot(42); out["h1"].append(mkev(42, 6, sl.h1, art=">")); out["h2"].append(mkev(42, 6, sl.h2, art=">"))
    return out

def st_latin(c, mel_bar):
    """tumbao-style bass (long-short, anticipating beat 3 and the next bar) and off-beat chord stabs"""
    out = {"h1": [], "h2": [], "bass": []}
    for (t, d, role) in ([(0, 18, "root"), (18, 6, "fifth"), (24, 18, "root"), (42, 6, "app")] if c.i % 2 == 0 else [(0, 18, "root"), (18, 6, "fifth"), (24, 12, "oct"), (36, 12, "app")]):
        sl = c.slot(t); nxt = None
        for s2 in c.slots:
            if s2.t0 > sl.t0: nxt = s2; break
        nxt = nxt or c.slot(0)
        out["bass"].append(mkev(t, d, bass_pitch("root" if t == sl.t0 else role, sl, nxt, c.win["bass"]), art="-" if d > 6 else "!"))
    for (t, d) in ([(6, 6), (18, 6), (30, 6), (42, 6)] if c.i % 2 == 0 else [(6, 6), (18, 6), (36, 12)]):
        sl = c.slot(t); out["h1"].append(mkev(t, d, sl.h1, art="!")); out["h2"].append(mkev(t, d, sl.h2, art="!"))
    return out

def _bass_walk(c):
    """quarter-note walking bass: root, third or fifth, fifth or octave, approach note into the next chord"""
    out = []
    for q in range(c.ticks // 12):
        t = q * 12; sl = c.slot(t); nxt = next((s2 for s2 in c.slots if s2.t0 > sl.t0), None) or c.slot(0)
        role = "root" if (q == 0 or t == sl.t0) else ("third" if q == 1 and c.i % 2 == 0 else "fifth" if q in (1, 2) else "oct" if q == 2 else "app")
        out.append(mkev(t, 12, bass_pitch(role, sl, nxt, c.win["bass"]), art="-"))
    return out

def st_pulse(c, mel_bar):
    """oom-pah at half-note level: the bass on 1 and 3, the inner voices on 2 and 4"""
    out = {"h1": [], "h2": [], "bass": []}
    for t in range(0, c.ticks, 24):
        sl = c.slot(t); out["bass"].append(mkev(t, 12, bass_pitch("root" if t == sl.t0 or t == 0 else "fifth", sl, None, c.win["bass"]), art="!"))
    for t in range(12, c.ticks, 24):
        sl = c.slot(t); out["h1"].append(mkev(t, 12, sl.h1, art="!")); out["h2"].append(mkev(t, 12, sl.h2, art="!"))
    return out

def st_walk(c, mel_bar):
    """walking quarter-note bass under sustained inner voices"""
    out = {"h1": [], "h2": [], "bass": _bass_walk(c)}
    for sl in c.slots: out["h1"].append(mkev(sl.t0, sl.dur, sl.h1, art="-")); out["h2"].append(mkev(sl.t0, sl.dur, sl.h2, art="-"))
    return out

def st_sync(c, mel_bar):
    """half-note bass, inner voices on the weak beats: quarter, half, quarter"""
    out = {"h1": [], "h2": [], "bass": []}
    for t in range(0, c.ticks, 24):
        sl = c.slot(t); out["bass"].append(mkev(t, min(24, c.ticks - t), bass_pitch("root" if t == sl.t0 or t == 0 else "fifth", sl, None, c.win["bass"]), art="-"))
    if c.ticks >= 48:
        for (t, d) in ((0, 12), (12, 24), (36, 12)):
            sl = c.slot(t); out["h1"].append(mkev(t, d, sl.h1, art="-")); out["h2"].append(mkev(t, d, sl.h2, art="-"))
    else:
        for sl in c.slots: out["h1"].append(mkev(sl.t0, sl.dur, sl.h1)); out["h2"].append(mkev(sl.t0, sl.dur, sl.h2))
    return out

def st_half(c, mel_bar):
    """the inner voices take turns on half notes (h1 on 1 and 3, h2 on 2 and 4) over a whole-note bass"""
    out = {"h1": [], "h2": [], "bass": []}
    for sl in c.slots: out["bass"].append(mkev(sl.t0, sl.dur, sl.bass if False else bass_pitch("root", sl, None, c.win["bass"]), art="-"))
    for t in range(0, c.ticks, 24):
        sl = c.slot(t); out["h1"].append(mkev(t, min(24, c.ticks - t), sl.h1, art="-"))
    for t in range(12, c.ticks, 24):
        sl = c.slot(t); out["h2"].append(mkev(t, min(24, c.ticks - t), sl.h2, art="-"))
    return out

STYLES = {"pulse": st_pulse, "walk": st_walk, "sync": st_sync, "half": st_half, "homo": st_homo, "waltz": st_waltz, "march": st_march, "swing": st_swing, "jig": st_jig, "drive": st_drive, "rock": st_rock, "latin": st_latin}

# ------------------------------------------------------------------ percussion (concert; timpani is pitched)
def _timp_pitch(sl, win):
    """timpani are tuned to tonic or dominant of the key: play whichever is a chord tone (root preferred)"""
    k = sl.key; cand = [((k.tonic_pc, 0, 0)), (((k.tonic_pc + 7) % 12), 4, 0)]
    pick = next((x for x in cand if x[0] in sl.chord.pcs), None)
    if pick is None:
        pick = sl.chord.tones[0] if k.mode not in ("major", "minor") else cand[0]        # modal keys: the timpani follow the chord root when neither tonic nor dominant fits
        pick = (pick[0], pick[1], 0)
    base = pick[0]; opts = [m for m in range(win[0], win[1] + 1) if m % 12 == base]
    m = opts[0] if opts else None
    if m is None: return None
    s = pick[1]; return (m, s, 0)

HL = ("homo", "pulse", "walk", "sync", "half")      # chorale-like textures share the quiet percussion writing

def perc_bar(c, style, spec):
    """Phrase-aware percussion. Every style has several bar patterns (chosen by the bar's place in its 4-bar phrase), a fill at the end of each
    phrase, a crash where a new section starts, and a cadence at the end. Year 1 uses eighth notes only; later years add sixteenths and syncopation.
    spec (author, absolute bar numbers): crash, roll, fill, rest = [bars]; tp=False silences the timpani."""
    n = c.cx.n; T = c.ticks; lv = c.win.get("year", 1); pos = c.i % 4; out = {"sd": [], "bd": [], "tp": []}
    rest = n in spec.get("rest", []); crash = n in spec.get("crash", []); roll = n in spec.get("roll", []); fl = n in spec.get("fill", [])
    tw = c.win["timp"]; sec = c.sec; newsec = c.i == 0 and not sec.get("first"); endsec = c.i == c.nb - 1
    bd_hits, sn_hits = {}, []                              # bd_hits: t -> [dur, {names}, art]
    def tp(t, d, art=""):
        d = min(d, T - t)
        if d <= 0: return
        p = _timp_pitch(c.slot(t), tw)
        if p: out["tp"].append(mkev(t, d, p, art=art))
    def sd(t, d, art="", r=False, name="sn"):
        d = min(d, T - t)
        if d > 0: sn_hits.append(mkev(t, d, None, drum=name, art=art, roll=r))
    def low(t, d, name, art=""):                            # bass drum / cymbals share one staff: hits at one time merge into a chord
        d = min(d, T - t)
        if d <= 0: return
        if t in bd_hits: bd_hits[t][1].add(name); bd_hits[t][0] = min(bd_hits[t][0], d)
        else: bd_hits[t] = [d, {name}, art]
    def P(lst, f):                                          # a list of (t, dur[, art]) into a voice function
        for h in lst: f(h[0], h[1], h[2] if len(h) > 2 else "")
    last_t = T - 12
    if rest: pass
    elif style == "march":
        sc = T // 24; h = lambda *l: [(t * sc, d * sc, *a) for (t, d, *a) in l]
        if lv == 1: snares = [h((0,6,">"),(6,6),(12,6,">"),(18,6)), h((0,6),(6,6),(12,12,">")), h((0,6,">"),(6,6),(12,6),(18,6,">")), h((0,6),(6,6),(12,6,">"),(18,6,">"))]
        else:       snares = [h((0,6,">"),(6,6),(12,6,">"),(18,6)), h((0,9,">"),(9,3),(12,6,">"),(18,6)), h((0,6,">"),(6,3),(9,3),(12,6,">"),(18,3),(21,3)), h((0,6,">"),(6,6),(12,3),(15,3),(18,3),(21,3))]
        P(snares[pos], sd)
        bdp = [[(0, 12), (12, 12)], [(0, 24)] if lv == 1 else [(0, 12), (12, 6), (18, 6)], [(0, 12), (12, 12)], [(0, 12), (12, 6), (18, 6)]][pos]
        P([(t * sc, d * sc) for (t, d) in bdp], lambda t, d, a: low(t, d, "bd"))
        P([(0, 12 * sc, "!"), (12 * sc, 12 * sc, "!")] if pos != 1 else [(0, 18 * sc, "!"), (18 * sc, 6 * sc, "!")], tp)
        if pos == 2 and lv >= 2: low(12 * sc, 12 * sc, "cymr", "-")
    elif style == "waltz":
        low(0, 12, "bd")
        sn = [[(12, 12, "!"), (24, 12, "!")], [(12, 6, "!"), (18, 6), (24, 12, "!")], [(12, 12, "!"), (24, 6), (30, 6)] if lv >= 2 else [(12, 12, "!"), (24, 12, ">")],
              [(12, 12, "!"), (24, 3), (27, 3), (30, 3), (33, 3)] if lv >= 2 else [(12, 12, "!"), (24, 6, ">"), (30, 6, ">")]][pos]
        P(sn, sd)
        if pos in (1, 3): low(24, 12, "bd", "-")
        tp(0, 12, "!")
        if pos == 2: tp(24, 12, "!")
    elif style == "swing":
        ride = [[(0, 12), (12, 6), (18, 6), (24, 12), (36, 6), (42, 6)], [(0, 12), (12, 6), (18, 6), (24, 12), (36, 6), (42, 6)],
                [(0, 12), (12, 6), (18, 6), (24, 12), (36, 12)], [(0, 12), (12, 6), (18, 6), (24, 12)]][pos]
        for (t, d) in ride: low(t, d, "cymr")
        bdt = [(0, 24), (0,), (0, 24, 36), (0, 24)][pos] if lv == 1 else (0, 12, 24, 36)
        for t in bdt: low(t, 12 if (lv == 1 or t in (0, 24)) else 6, "bd", "-")
        sn = [[(18, 6, "!"), (42, 6, "!")], [(18, 6, "!"), (30, 6, "!"), (42, 6, "!")], [(6, 6, "!"), (18, 6, "!"), (36, 6, ">")], [(24, 8), (32, 8), (40, 8, ">")]][pos]
        P(sn, sd); tp(0, 12, "!"); tp(24, 12, "!") if pos != 1 else tp(18, 12, "!")
    elif style == "jig":
        sn = [[(0, 6, ">"), (6, 6), (12, 6), (18, 6, ">"), (24, 6), (30, 6)], [(0, 18, ">"), (18, 6), (24, 6), (30, 6)], [(0, 6, ">"), (6, 6), (12, 6), (18, 18, ">")],
              [(0, 18, ">")] + ([(18 + 3 * k, 3) for k in range(6)] if lv >= 2 else [(18, 6), (24, 6), (30, 6, ">")])][pos]
        P(sn, sd); low(0, 18, "bd"); low(18, 18 if pos in (0, 2) else 6, "bd")
        if pos in (1, 3): low(30 if pos == 1 else 24, 6, "bd")
        tp(0, 18, "-"); tp(18, 18, "-") if pos == 2 else None
    elif style in ("rock", "latin"):
        if style == "rock": pass
        else:
            for k in ((18, 42) if T == 48 else (18,)): low(k, 6, "cymr", "-")       # light cymbal on the "and" of 2 and 4
        if style == "rock":
            bds = [[0, 24], [0, 18, 24], [0, 6, 24, 36] if lv >= 2 else [0, 24], [0, 24, 30] if lv >= 2 else [0, 24]][pos]
            for t in bds: low(t, 6 if t % 12 else (6 if (t + 6) in bds else 12), "bd")
            for k in range(0, T, 12): low(k, 6 if (k + 6) in bds else 12, "cymr", "")     # suspended-cymbal / ride quarters
            for t in range(12, T, 24): sd(t, 12, ">")
            if T == 48:
                if pos == 1: sd(30, 6, "!")
                if pos == 2: sd(6, 6, "!"); sd(24, 6, "!") if lv >= 2 else None
            if pos == 3: sn_hits[:] = [e for e in sn_hits if e.t < 36] + ([mkev(36 + 3 * k, 3, None, drum="sn", art=">" if k == 3 else "") for k in range(4)] if lv >= 2 else [mkev(36, 6, None, drum="sn", art=">"), mkev(42, 6, None, drum="sn", art=">")])
            for t in range(0, T, 24): tp(t, 12, "!")
        else:
            claves = [[0, 18, 36], [12, 24]]
            for t in claves[c.i % 2]: sd(t, 6, "", False, "rim")
            for t in ([0, 18, 24, 42] if c.i % 2 == 0 else [0, 18, 24, 36]): low(t, 12 if t in (0, 24) else 6, "bd")
            if pos == 3 and lv >= 2: sn_hits.extend([mkev(42, 3, None, drum="sn"), mkev(45, 3, None, drum="sn", art=">")])
            tp(0, 18, "-"); tp(18, 6, "!"); tp(24, 18, "-") if c.i % 2 else None
    elif style == "drive":
        t = 0; gs = c.cx.meter.beats
        for gi, g in enumerate(gs):
            low(t, 12 if g > 12 else g, "bd", ">"); tp(t, min(g, 12), ">")
            if pos in (0, 2) and gi % 2 == 1: sd(t, 6, ">")
            if pos == 1 and gi > 0: sd(t, 6, ">"); sd(t + 6, 6) if g > 12 else None
            if pos == 3 and gi == len(gs) - 1: [sd(t + 3 * k, 3, ">" if k == g // 3 - 1 else "") for k in range(g // 3)]
            elif pos == 3 and gi == 0 and len(gs) > 2: sd(t, 6, ">")
            t += g
        if pos == 2 and lv >= 2: low(gs[0], 6, "cymr", "-")
    elif style in HL:
        if spec.get("tp", True):
            for sl in c.slots:
                if sl.t0 == 0 and (c.i % 2 == 0 or c.last): tp(sl.t0, min(sl.dur, 48), "-")
        if roll: sd(0, T, "", True)
        elif spec.get("sdp"):
            comp = c.cx.meter.den == 8
            if T == 48:
                P([[(12, 12), (36, 12)], [(0, 12), (12, 12), (24, 12), (36, 12)], [(0, 12), (12, 12), (24, 24)], [(24, 6), (30, 6), (36, 6), (42, 6, ">")]][pos], sd)
            elif comp:
                P([[(18, 18)], [(0, 18), (18, 18)], [(0, 18), (18, 6), (24, 6), (30, 6)], [(18, 6), (24, 6), (30, 6, ">")]][pos], sd)
            elif T == 36:
                P([[(12, 12), (24, 12)], [(0, 12), (12, 12), (24, 12)], [(0, 12), (24, 12)], [(24, 6), (30, 6, ">")]][pos], sd)
            else:
                P([[(12, 12)], [(0, 12), (12, 12)], [(0, 24)], [(12, 6), (18, 6, ">")]][pos], sd)
        if spec.get("bdp") and not crash:
            comp = c.cx.meter.den == 8
            if T == 48: P([[(0, 24), (24, 24)], [(0, 12), (24, 12)], [(0, 24), (24, 12), (36, 12)], [(0, 48)]][pos], lambda t, d, a: low(t, d, "bd"))
            elif comp: P([[(0, 18)], [(0, 18), (18, 18)], [(0, 36)], [(0, 18), (18, 6), (24, 6)]][pos], lambda t, d, a: low(t, d, "bd"))
            elif T == 36: P([[(0, 12)], [(0, 24)], [(0, 12), (24, 12)], [(0, 36)]][pos], lambda t, d, a: low(t, d, "bd"))
            else: P([[(0, 12)], [(0, 24)], [(0, 12), (12, 12)], [(0, 24)]][pos], lambda t, d, a: low(t, d, "bd"))
    # a crash where each new section begins, a fill at the end of each section (the author may add more)
    if not rest and style not in HL:
        if newsec: crash = True
        if endsec and not c.last_of_piece and style in ("march", "rock", "latin", "swing", "jig", "waltz", "drive") and c.nb >= 8: fl = fl or pos == 3
    for t in sorted(bd_hits):
        d, names, art = bd_hits[t]; nm = "+".join(sorted(names, key=lambda x: {"bd": 0, "cymr": 1, "cym": 2}[x]))
        out["bd"].append(mkev(t, d, None, drum=nm, art=art))
    out["sd"] = list(sn_hits)
    if crash and not rest:
        # a ride pattern is dropped for the bar's first beat; bass drum + crash on the downbeat
        has_bd = any(e.t == 0 and "bd" in e.drum for e in out["bd"]); first = next((e for e in out["bd"] if e.t == 0), None)
        d0 = first.dur if first else 12
        out["bd"] = [e for e in out["bd"] if e.t != 0]
        out["bd"].append(mkev(0, d0 if style not in HL else 24, None, drum="bd+cym" if has_bd or style in ("march", "waltz", "rock", "latin", "jig", "drive", "swing") else "cym", art=">"))
        out["bd"].sort(key=lambda e: e.t)
    if fl and not rest:
        k = max(0, T - 24)
        kept = [e for e in out["sd"] if e.t + e.dur <= k]
        for u in range(k, T, 6): kept.append(mkev(u, 3, None, drum="sn")); kept.append(mkev(u + 3, 3, None, drum="sn"))
        out["sd"] = kept
    return out


# ------------------------------------------------------------------ mallets (bells / xylophone): their own part, not a doubling
MAL_WIN = {1: (67, 81), 2: (66, 84), 3: (66, 84), 4: (65, 84)}

def _arp(sl, win):
    """chord tones of the slot inside the mallet window, ascending: [(midi, s, a), ...]"""
    out = []
    for (pc, st, al) in sl.chord.tones:
        for m in range(win[0], win[1] + 1):
            if m % 12 == pc: out.append((m, st, al))
    return sorted(out)

def mal_bar(c, style):
    """sparkle, ostinato or chimes in the style of the example: broken chords and off-beat figures built from the current chord, in the mallets' range"""
    win = c.win.get("mal") or MAL_WIN[c.win.get("year", 1)]; T = c.ticks; pos = c.i % 4; ev = []
    def tone(t, k):
        a = _arp(c.slot(t), win); return a[k % len(a)] if a else None
    def put(t, d, k, art=""):
        d = min(d, T - t)
        if d <= 0: return
        p = tone(t, k)
        if p: ev.append(mkev(t, d, p, art=art))
    if style == "homo":
        for sl in c.slots:
            put(sl.t0, 12, 3 + (c.i % 2), "-")
            if sl.dur >= 36: put(sl.t0 + 24, 12, 2 + (c.i % 2), "-")
    elif style == "pulse":
        put(12, 12, 2 + (c.i % 2), "!"); put(36, 12, 3 - (c.i % 2), "!")
    elif style == "walk":
        for q in range(T // 12): put(q * 12, 12, q if c.i % 2 == 0 else 3 - q, "-")
    elif style == "sync":
        put(0, 12, 3, "!"); put(12, 24, 2, "-"); put(36, 12, 4, "!")
    elif style == "half":
        put(0, 24, 3, "-"); put(24, 24, 4 if c.i % 2 else 2, "-")
    elif style == "waltz":
        if c.i % 2 == 0: put(12, 12, 1, "!"); put(24, 12, 2, "!")
        else: put(12, 6, 0, "!"); put(18, 6, 1, "!"); put(24, 6, 2, "!"); put(30, 6, 1, "!")
    elif style == "march":
        sc = T // 24
        if pos == 3:
            for k in range(4): put(6 * k * sc, 6 * sc, k, ">" if k == 0 else "!")
        else: put(6 * sc, 6 * sc, 1 + (c.i % 2), "!"); put(18 * sc, 6 * sc, 2 + (c.i % 2), "!")
    elif style == "swing":
        for (t, d, k) in ([(18, 6, 1), (42, 6, 2)], [(6, 6, 0), (30, 6, 1), (42, 6, 2)], [(18, 6, 2), (30, 6, 1), (42, 6, 3)], [(18, 6, 1), (30, 6, 2), (36, 6, 3), (42, 6, 2)])[pos]:
            put(t, d, k, "!")
    elif style == "jig":
        for i, k in enumerate((0, 1, 2, 1, 2, 1) if pos != 3 else (0, 1, 2, 3, 2, 1)): put(i * 6, 6, k, ">" if i % 3 == 0 else "!")
    elif style == "latin":
        for (t, d, k) in ([(6, 6, 1), (18, 6, 2), (30, 6, 1), (42, 6, 3)] if c.i % 2 == 0 else [(6, 6, 2), (18, 6, 1), (36, 6, 3), (42, 6, 2)]): put(t, d, k, "!")
    elif style == "rock":
        ks = (0, 2, 0, 2, 0, 2, 1, 2) if c.i % 2 == 0 else (1, 3, 1, 3, 1, 3, 2, 3)
        for i, k in enumerate(ks[: T // 6]): put(i * 6, 6, k, ">" if i % 2 == 0 else "!")
    elif style == "drive":
        t = 0
        for gi, g in enumerate(c.cx.meter.beats):
            for j in range(g // 6): put(t + 6 * j, 6, gi + j + (pos % 2), ">" if j == 0 else "!")
            t += g
    return ev


# ------------------------------------------------------------------ an auto-generated counter-melody that moves where the tune holds still
CTR_WIN = (51, 58)
def counter_bar(c, mel_bar, state):
    """a line in a complementary rhythm to the tune (quarters under long notes, longer notes under moving ones), on chord tones of the current chord,
    mostly a third or sixth under the tune, never in parallel fifths or octaves with it"""
    T = c.ticks; quarters = T // 12
    mel = [e for e in mel_bar if e.midi is not None]
    longs = sum(1 for e in mel if e.dur >= 24); moving = sum(1 for e in mel if e.dur <= 12)
    if quarters == 4:
        if longs >= max(1, moving): pats = [[12, 12, 12, 12], [12, 12, 24], [24, 12, 12]]
        else: pats = [[24, 24], [48], [24, 12, 12], [12, 12, 24]]
        pat = pats[(c.i + (c.i // 4)) % len(pats)]
    else: pat = [12] * quarters
    def mel_at(t):
        for e in mel:
            if e.t <= t < e.t + e.dur: return e.midi
        return mel[-1].midi if mel else 70
    out, t = [], 0; prev = state.get("prev")
    for d in pat:
        sl = c.slot(t); m = mel_at(t); cands = _arp(sl, CTR_WIN)
        if not cands: t += d; continue
        def cost(p):
            iv = (m - p[0]) % 12; k = 0
            if prev is not None: k += abs(p[0] - prev) * 0.6
            if iv in (0, 7): k += 8
            if iv in (3, 4, 8, 9): k -= 2
            if p[0] >= m: k += 6                        # stay under the tune
            return k
        p = min(cands, key=cost); out.append(mkev(t, d, p, art="-" if d >= 24 else "")); prev = p[0]; t += d
    state["prev"] = prev
    return out
