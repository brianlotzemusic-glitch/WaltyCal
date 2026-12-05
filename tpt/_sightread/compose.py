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
        pc, s, a = ch.tones[k]; return (_near(win, pc, anchor), s, a)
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

STYLES = {"homo": st_homo, "waltz": st_waltz, "march": st_march, "swing": st_swing, "jig": st_jig, "drive": st_drive}

# ------------------------------------------------------------------ percussion (concert; timpani is pitched)
def _timp_pitch(sl, win):
    """timpani are tuned to tonic or dominant of the key: play whichever is a chord tone (root preferred)"""
    k = sl.key; cand = [((k.tonic_pc, 0, 0)), (((k.tonic_pc + 7) % 12), 4, 0)]
    pick = next((x for x in cand if x[0] in sl.chord.pcs), cand[0])
    base = pick[0]; opts = [m for m in range(win[0], win[1] + 1) if m % 12 == base]
    m = opts[0] if opts else None
    if m is None: return None
    s = pick[1]; return (m, s, 0)

def perc_bar(c, style, spec):
    """spec: dict(crash=[bars], roll=[bars], fill=[bars], rest=[bars], sd=bool, bd=bool, tp=bool) bars are absolute bar numbers"""
    n = c.cx.n; T = c.ticks; out = {"sd": [], "bd": [], "tp": []}
    rest = n in spec.get("rest", []); crash = n in spec.get("crash", []); roll = n in spec.get("roll", []); fl = n in spec.get("fill", [])
    tw = c.win["timp"]
    def tp(t, d, art=""):
        p = _timp_pitch(c.slot(t), tw)
        if p: out["tp"].append(mkev(t, d, p, art=art))
    def sd(t, d, art="", r=False): out["sd"].append(mkev(t, d, None, drum="sn", art=art, roll=r))
    def bd(t, d, art=""): out["bd"].append(mkev(t, d, None, drum="bd", art=art))
    def cy(t, d, art=""): out["bd"].append(mkev(t, d, None, drum="cym", art=art))
    if rest: pass
    elif style == "homo":
        if spec.get("tp", True):
            for sl in c.slots:
                if sl.t0 == 0 and (c.i % 2 == 0 or c.last): tp(sl.t0, min(sl.dur, 48), "-")
        if roll: sd(0, T, "", True)
        elif spec.get("sdp"):
            for t in range(0, T, 12): sd(t, 12, "")
        if spec.get("bdp") and not crash: bd(0, 24); bd(24, 24)
    elif style == "waltz":
        bd(0, 12);
        for t in (12, 24): sd(t, 12, "!")
        for sl in c.slots:
            if sl.t0 == 0: tp(0, 12, "!")
    elif style == "march":
        sc = T // 24
        sd(0, 6 * sc, ">"); sd(6 * sc, 6 * sc); sd(12 * sc, 6 * sc, ">"); sd(18 * sc, 6 * sc)
        bd(0, 12 * sc); bd(12 * sc, 12 * sc)
        tp(0, 12 * sc, "!"); tp(12 * sc, 12 * sc, "!")
    elif style == "swing":
        bd(0, 12, "-"); bd(24, 12, "-"); sd(12, 12, "!"); sd(36, 12, "!")
        tp(0, 12, "!"); tp(24, 12, "!")
    elif style == "jig":
        for b in range(2):
            sd(b * 18, 6, ">"); sd(b * 18 + 6, 6); sd(b * 18 + 12, 6)
            bd(b * 18, 18); tp(b * 18, 18, "-")
    elif style == "drive":
        t = 0
        for gi, g in enumerate(c.cx.meter.beats):
            bd(t, 6 if gi else 12, ">"); tp(t, min(g, 12), ">")
            if gi % 2 == 1 or len(c.cx.meter.beats) == 1: sd(t, 6, ">")
            t += g
    # explicit extras (the author lists the bars)
    if crash and not rest:
        has_bd = any(e.t == 0 and e.drum == "bd" for e in out["bd"])
        out["bd"] = [e for e in out["bd"] if e.t != 0]
        out["bd"].append(mkev(0, 24 if style == "homo" else 12, None, drum="bd+cym" if has_bd else "cym", art=">"))
    if fl and not rest:
        k = max(0, T - 24)
        out["sd"] = [e for e in out["sd"] if e.t + e.dur <= k]
        for u in range(k, T, 6): sd(u, 3); sd(u + 3, 3)
    return out
