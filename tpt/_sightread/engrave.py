"""Engraving: concert-pitch data -> 19 part books + conductor score (LilyPond). Parts and score both read the SAME built data."""
import os, re, subprocess, shutil, concurrent.futures as cf
from dataclasses import dataclass
from core import *
from build import *

@dataclass
class PE:                      # one engraved event of a part (written pitch)
    t: int; dur: int; w: int = None; letter: int = 0; alter: int = 0
    tie: bool = False; art: str = ""; slur: str = ""; breath: bool = False; drum: str = ""; roll: bool = False; concert: int = None; grace: int = 0; lbl: str = ""; stk: str = ""

SHIFTS = (-36, -24, -12, 0, 12, 24, 36)

def assign_all(built):
    """-> ({(part, section_index): (voice, shift) or None}, [problems]). Pitched parts get a voice from the section's plan and an octave
    shift that keeps every note of that voice inside the part's range for the piece's year, nearest to the instrument's comfortable centre."""
    year = built.piece.year; out = {}; errs = []
    for si, (sec, b0, b1, win) in enumerate(built.secs):
        plan = built.piece.plans[sec.plan]
        for p in PARTS:
            if p.name in ("Snare Drum", "Bass Drum"): out[(p.name, si)] = ("sd" if p.name.startswith("Snare") else "bd", 0); continue
            if p.name == "Timpani": out[(p.name, si)] = ("tp", 0); continue
            if p.name == "Auxiliary Percussion": out[(p.name, si)] = ("ax", 0); continue
            role = plan.get(p.name, "-")
            if role == "-": out[(p.name, si)] = None; continue
            notes = [e.midi for bar in built.voices[role][b0 - 1:b1] for e in bar if e.midi is not None]
            if not notes: out[(p.name, si)] = None; continue
            lo, hi = range_at(p, built.piece.level); ok = [k for k in SHIFTS if min(notes) + p.semis + k >= lo and max(notes) + p.semis + k <= hi]
            if not ok:
                errs.append(f"#{built.piece.num} section {sec.label}: {p.name} cannot play '{role}' ({midi_name(min(notes))}-{midi_name(max(notes))} concert) inside its Level {built.piece.level} range {midi_name(lo)}-{midi_name(hi)} written")
                out[(p.name, si)] = None; continue
            mean = sum(notes) / len(notes)
            out[(p.name, si)] = (role, min(ok, key=lambda k: abs(p.center - (mean + k))))
    return out, errs

def part_bars(built, part, asg, concert_view=False):
    """list of bars (list of PE) for one part. concert_view: sounding pitch (for the score) instead of written."""
    bars = []
    for bi, cx in enumerate(built.bars):
        a = asg.get((part.name, cx.sec))
        if a is None: bars.append([PE(0, cx.meter.ticks)]); continue
        voice, shift = a; out = []
        for e in built.voices[voice][bi]:
            if e.drum:
                out.append(PE(e.t, e.dur, drum=e.drum, art=e.art, roll=e.roll, grace=e.grace, lbl=e.lbl, stk=e.stk)); continue
            if e.midi is None: out.append(PE(e.t, e.dur)); continue
            if concert_view or not part.keysig:
                key = cx.key; w = e.midi + shift + (0 if (concert_view or part.semis == 0) else part.semis)
            else:
                key = transpose_key(cx.key, part.steps, part.semis); w = e.midi + shift + part.semis
            L, al = spelled(key, e.s, e.a)
            if (BASE_PC[L] + al) % 12 != w % 12: raise AssertionError(f"spelling mismatch {part.name} bar {cx.n}: {midi_name(w)} vs {LET[L]}{al}")
            out.append(PE(e.t, e.dur, w, L, al, e.tie, e.art, e.slur, e.breath, concert=e.midi + shift))
        bars.append(norm_rests(out, cx) if voice in ("sd", "bd", "tp", "ax") else out)
    return bars

def absorb_long(out, cx):
    """bass drum only: a hit on beat 1 (or beat 3 of 4/4) that is followed by silent beats is written as one longer note instead of a quarter plus rests
    (half note, dotted half or whole note), because that is the simpler thing to read: the quarter-note rests between the hits disappear"""
    T = cx.meter.ticks; cells = rest_cells(cx); even = all(g == 12 for s, g in cells)
    hits = [x for x in out if x.drum]
    if not hits or any(x.roll for x in hits): return out
    new = []
    for i, x in enumerate(hits):
        nxt = hits[i + 1].t if i + 1 < len(hits) else T; gap = nxt - x.t; d = x.dur
        if even and cells:
            if x.t == 0 and gap >= 48 and T == 48: d = 48
            elif x.t == 0 and gap >= 36 and T in (36, 48): d = 36
            elif x.t % 24 == 0 and gap >= 24: d = 24
        elif x.t == 0 and gap >= 36 and T == 36: d = 36
        new.append(PE(x.t, max(d, x.dur) if d != x.dur else x.dur, drum=x.drum, art=x.art, stk=x.stk))
    res = []; t = 0
    for x in new:
        if x.t > t: res.append(PE(t, x.t - t))
        res.append(x); t = x.t + x.dur
    if t < T: res.append(PE(t, T - t))
    return res

def rest_cells(cx):
    """the grid rests and hits are written on: quarter notes in simple meters (cut time included), the meter's own groups in compound / irregular meters"""
    T = cx.meter.ticks
    gs = [12] * (T // 12) if (cx.meter.den in (2, 4) and T % 12 == 0) else list(cx.meter.beats)
    out, t = [], 0
    for g in gs: out.append((t, g)); t += g
    return out

def norm_rests(evs, cx):
    """percussion rests the way they are printed in published band parts: a rest never straddles the middle of a bar (no half rest on beats 2-3), a
    half rest only on beat 1 or 3 (beat 1 in 3/4), every other rest is a quarter rest per beat, and rests inside a beat are eighth or sixteenth rests"""
    isr = lambda x: x.w is None and not x.drum
    merged = []
    for x in evs:
        if isr(x) and merged and isr(merged[-1]) and merged[-1].t + merged[-1].dur == x.t: merged[-1] = PE(merged[-1].t, merged[-1].dur + x.dur)
        else: merged.append(x)
    if len(merged) == 1 and isr(merged[0]): return merged
    cells = rest_cells(cx); starts = [s for s, g in cells]; beats = [g for s, g in cells]
    even = all(g == 12 for g in beats)
    out = []
    for x in merged:
        if not isr(x): out.append(x); continue
        t, b = x.t, x.t + x.dur
        while t < b:
            k = max(i for i, s in enumerate(starts) if s <= t); s0, g = starts[k], beats[k]
            if t == s0 and b >= s0 + g:
                two = even and k + 1 < len(beats) and b >= s0 + 2 * g and (t % 24 == 0 or (len(beats) == 3 and t == 0))
                d = 2 * g if two else g
            else:
                L = min(b, s0 + g) - t
                d = next(c for c in ((12, 6, 3) if g == 18 else (6, 3)) if c <= L and (t - s0) % c == 0)
            out.append(PE(t, d)); t += d
    return out

def plan_breaths(built, asg):
    """winds get a breath mark where they have played longer than a comfortable time without a rest. Mutates the Ev flags of the source voices
    per part would be wrong (voices are shared), so breath marks are returned as {part: {(bar_index, event_index)}}."""
    out = {}; y = built.piece.year; limit = {1: 8.0, 2: 10.0, 3: 12.0, 4: 14.0}[y]
    tempo = 60.0; per_bar_bpm = []
    unit = 12
    for cx in built.bars:
        if cx.tempo:
            _, bpm, u = cx.tempo; unit = {"q": 12, "q.": 18, "h": 24, "e": 6}[u]; tempo = bpm * unit / 12.0   # quarter-notes per minute
        per_bar_bpm.append(tempo)
    for p in PARTS:
        if p.kind not in ("w", "b"): continue
        bars = part_bars(built, p, asg); marks = set(); elapsed = 0.0
        flat = [(bi, ei, e) for bi, b in enumerate(bars) for ei, e in enumerate(b)]
        for k, (bi, ei, e) in enumerate(flat):
            sec = e.dur / 12.0 * 60.0 / per_bar_bpm[bi]
            if e.w is None:
                if e.dur >= 12: elapsed = 0.0
                else: elapsed += sec
                continue
            elapsed += sec
            nxt = flat[k + 1][2] if k + 1 < len(flat) else None
            at_bar_end = (e.t + e.dur == built.bars[bi].meter.ticks)
            if elapsed >= limit * 0.75 and (at_bar_end or e.dur >= 24) and nxt is not None and nxt.w is not None and not e.tie:
                marks.add((bi, ei)); elapsed = 0.0
        out[p.name] = marks
    return out


# ------------------------------------------------------------------ LilyPond text
DUR = {72: "1.", 48: "1", 36: "2.", 24: "2", 18: "4.", 12: "4", 9: "8.", 6: "8", 3: "16"}
TDUR = {8: "4", 4: "8"}
ART = {">": "->", "!": "-.", "-": "--", "^": "-^"}

def _dur(d, trip):
    if trip: return TDUR[d]
    if d not in DUR: raise ValueError(f"cannot write a duration of {d} ticks")
    return DUR[d]

def _tempo_ly(t):
    text, bpm, unit = t
    u = {"q": "4", "q.": "4.", "h": "2", "e": "8", "e.": "8."}[unit]
    if text == "Swing":              # the swing marking of a drum-set part: two eighths = quarter-eighth triplet
        return f'\\tempo \\markup {{ \\bold "Swing!" \\concat {{ "(" \\note {{8}} #UP \\note {{8}} #UP " = " \\note {{4}} #UP \\raise #1 \\tiny "3" \\note {{8}} #UP ")" }} }} {u} = {bpm}'
    return f'\\tempo "{text}" {u} = {bpm}'

def ly_events(evs, cx, drum_staff, dyn_pending, extra):
    """events of one bar -> LilyPond text. dyn_pending: list [dynamic, hairpin-start, hairpin-end, text] to attach to the first sounding event."""
    if all(e.w is None and not e.drum for e in evs) and (len(evs) == 1):
        return f"R1*{cx.meter.num}/{cx.meter.den}", False
    toks, i, first_done = [], 0, False
    def attach():
        nonlocal first_done
        s = ""
        if not first_done:
            first_done = True
            dyn, hs, he, txt = dyn_pending
            if he: s += "\\!"
            if dyn: s += f"\\{dyn}"
            if hs: s += "\\<" if hs == "cresc" else "\\>"
            if txt: s += f'^\\markup {{ \\italic "{txt}" }}'
        return s
    def one(e, trip):
        d = _dur(e.dur, trip)
        if drum_staff:
            if e.w is None and not e.drum: return f"r{d}"
            _m = {"sn": "sn", "rim": "ss", "bd": "bd", "cym": "cymc", "cymr": "cymr", "ride": "cymr", "tri": "tri", "tamb": "tamb", "mar": "mar", "wbh": "wbh"}; _n = [_m[x] for x in e.drum.split("+")]
            name = _n[0] if len(_n) == 1 else "<" + " ".join(_n) + ">"
            pre = "\\acciaccatura sn8 " if e.grace == 1 else "\\appoggiatura { sn32[ sn32] } " if e.grace == 2 else ""        # flam: slashed grace note slurred to its main note; drag: two small slurred notes
            lab = f'^\\markup {{ \\tiny \\bold "{e.lbl}" }}' if e.lbl else ""
            if e.stk:
                opp = "l" if e.stk == "R" else "r"; txt = (opp * e.grace if e.grace else "") + e.stk
                lab += f'^\\markup {{ \\tiny "{txt}" }}'
            s = pre + f"{name}{d}" + (":32" if e.roll else "") + ("~" if e.tie else "") + (ART[e.art] if e.art else "") + lab + attach()
            return s
        if e.w is None: return f"r{d}"
        s = lily_pitch(e.letter, e.alter, e.w) + d
        if e.tie: s += "~"
        if e.art: s += "".join(ART[c] for c in e.art)
        if e.slur: s += e.slur
        s += attach()
        if e.breath: s += " \\breathe"
        return s
    while i < len(evs):
        e = evs[i]
        if e.dur in (4, 8):
            grp, tot = [], 0
            while i < len(evs) and tot < 24 and evs[i].dur in (4, 8):
                grp.append(evs[i]); tot += evs[i].dur; i += 1
                if tot == 12 or (tot == 24 and all(g.dur == 8 for g in grp)): break
            if tot not in (12, 24): raise ValueError(f"bar {cx.n}: unfinished triplet group ({tot} ticks)")
            toks.append("\\tuplet 3/2 { " + " ".join(one(g, True) for g in grp) + " }")
        else:
            toks.append(one(e, False)); i += 1
    return " ".join(toks), True

def _dyn_plan(built):
    """per bar: dynamic, hairpin start/end, text. Hairpins are attached per part only where the part has notes (see part_ly)."""
    plan = {}
    for sec, b0, b1, win in built.secs:
        for (f, t, kind) in sec.hairpins:
            plan.setdefault(b0 + f - 1, {})["hs"] = kind; plan.setdefault(b0 + t - 1, {})["he"] = True
        for b, txt in sec.text.items(): plan.setdefault(b0 + b - 1, {})["txt"] = txt
    for cx in built.bars:
        if cx.dyn: plan.setdefault(cx.n, {})["dyn"] = cx.dyn
    return plan

BDSTYLE = "#'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))"
SDSTYLE = "#'((snare default #f 0) (sidestick cross #f 0))"

def apply_breaths(bars, marks):
    for (bi, ei) in marks: bars[bi][ei].breath = True

_RB = re.compile(r"^(?P<pre>.*?)(?P<t>[Rs])1\*(?P<f>\d+/\d+) \| % (?P<n>\d+)(?P<brk>\n  \\break)?$", re.S)

def merge_mm(bars):
    return bars          # DISABLED: with LilyPond 2.24 a rehearsal mark plus skipped bars stretches whole systems (page counts explode); bars stay as single whole-bar rests with their bar numbers
    """two or more empty bars in a row (inside a section, no new key / meter / mark / tempo) become one multi-measure rest with its bar count"""
    out = []; i = 0
    while i < len(bars):
        m = _RB.match(bars[i])
        if not m or m["brk"]: out.append(bars[i]); i += 1; continue
        j = i + 1
        while j < len(bars):
            mj = _RB.match(bars[j])
            if not mj or mj["pre"].strip() or mj["f"] != m["f"]: break
            j += 1
            if mj["brk"]: break
        if m["pre"].strip():                 # a mark / tempo / meter on the first bar stays on a bar of its own (LilyPond stretches a line wrongly when a mark sits on a multi-measure rest)
            out.append(bars[i]); i += 1; m = _RB.match(bars[i]) if i < j else None
            if i >= j: continue
        if j - i >= 2:
            last = _RB.match(bars[j - 1])
            out.append(f'{m["pre"]}{m["t"]}1*{m["f"]}*{j - i} | % {m["n"]}-{last["n"]}' + (last["brk"] or ""))
        else: out.extend(bars[i:j])
        i = j
    return out

def staff_music(built, part, bars, concert_view, with_marks, compress, drum_kind=None, quiet=False, as_list=False, sound=None, sink=None):
    """the LilyPond music of one staff for one example (all bars)."""
    plan = _dyn_plan(built); out = []; cur_dyn = None; pend_end = False
    hs_open = False
    sig = None
    for bi, (evs, cx) in enumerate(zip(bars, built.bars)):
        pre = []
        key = cx.key if (concert_view or not part.keysig) else transpose_key(cx.key, part.steps, part.semis)
        if bi == 0 or cx.new_meter: pre.append(cx.meter.lily)
        if part.keysig and (bi == 0 or cx.new_key): pre.append(key.lily)
        if with_marks and cx.tempo and not quiet: pre.append(_tempo_ly(cx.tempo))
        if cx.mark and not quiet: pre.append("\\mark \\default")
        p = plan.get(cx.n, {})
        sounding = any(e.w is not None or e.drum for e in evs)
        if sound is not None: sounding = sound[bi]
        dyn = p.get("dyn") if p.get("dyn") != cur_dyn else None
        hs = p.get("hs") if (sounding and p.get("hs")) else None
        he = bool(p.get("he")) and sounding and hs_open
        txt = p.get("txt") if sounding else None
        if sounding and p.get("dyn"): cur_dyn = p["dyn"]
        if dyn is None and sounding and cur_dyn and cx.n == 1: dyn = cur_dyn
        if hs: hs_open = True
        if he: hs_open = False
        if quiet: dyn = hs = txt = None; he = False
        if sink is not None:                       # dynamics are collected and written in a voice of their own (see _drum_pair_staff)
            sink.append((dyn if sounding else None, hs, he, txt)); body, _ = ly_events(evs, cx, drum_kind is not None, [None, None, False, None], None)
        else: body, _ = ly_events(evs, cx, drum_kind is not None, [dyn if sounding else None, hs, he, txt], None)
        out.append((" ".join(pre) + " " + body + f" | % {cx.n}").strip())
        if (bi + 1) % 8 == 0 and bi + 1 < len(bars): out[-1] += "\n  \\break"
    return out if as_list else "\n  ".join(merge_mm(out))

HEADER_FONT = ""
def esc(s): return s.replace('"', "'")

PARTS_PAPER = r"""
\paper { paper-width = 8.5\in paper-height = 11\in left-margin = 0.55\in right-margin = 0.55\in top-margin = 0.45\in bottom-margin = 0.5\in
  indent = 0 ragged-right = ##f ragged-bottom = ##t ragged-last-bottom = ##t page-breaking = #ly:minimal-breaking
  system-system-spacing = #'((basic-distance . 16) (minimum-distance . 11) (padding . 3) (stretchability . 3))
  score-system-spacing = #'((basic-distance . 12) (minimum-distance . 9) (padding . 2) (stretchability . 0))
  markup-system-spacing = #'((basic-distance . 6) (minimum-distance . 4) (padding . 1) (stretchability . 0))
  score-markup-spacing = #'((basic-distance . 9) (minimum-distance . 6) (padding . 1) (stretchability . 0))
  scoreTitleMarkup = \markup { \column { \vspace #1.6
       \line {
         \vcenter \override #'(font-name . "TeX Gyre Schola Bold") \fontsize #10 \fromproperty #'header:number
         \hspace #1.4 \vcenter \with-color #(x11-color 'grey55) \override #'(thickness . 1.6) \draw-line #'(0 . 5.2) \hspace #1.6
         \vcenter \column {
           \with-color #(x11-color 'grey35) \fontsize #-1 \bold "FOCUS"
           \vspace #0.2
           \override #'(line-width . 112) \fontsize #-0.5 \wordwrap-field #'header:opus } }
       \vspace #0.5 \with-color #(x11-color 'grey70) \draw-hline \vspace #0.4 } }
  bookTitleMarkup = ##f
  oddHeaderMarkup = \markup { \fill-line { \bold \fromproperty #'header:instrument \fromproperty #'page:page-number-string } }
  evenHeaderMarkup = \markup { \fill-line { \bold \fromproperty #'header:instrument \fromproperty #'page:page-number-string } }
  oddFooterMarkup = \markup { \fill-line { \fontsize #-3 \fromproperty #'header:footer } }
  evenFooterMarkup = \markup { \fill-line { \fontsize #-3 \fromproperty #'header:footer } } }
\layout { \context { \Score \override BarNumber.break-visibility = #end-of-line-invisible barNumberVisibility = #all-bar-numbers-visible
    \override BarNumber.font-size = #-3 \override BarNumber.padding = #1.4 \override RehearsalMark.stencil = #(make-stencil-boxer 0.1 0.8 ly:text-interface::print)
    \override RehearsalMark.font-size = #1 \override MultiMeasureRest.expand-limit = #2 \override MetronomeMark.padding = #1.8 \override MetronomeMark.outside-staff-padding = #1.2
    \override RehearsalMark.padding = #2.0 \override RehearsalMark.outside-staff-padding = #1.4 \override TextScript.padding = #1.4 \override TextScript.outside-staff-padding = #1.0
    \override Script.padding = #0.9
    \override StaffGrouper.staff-staff-spacing.basic-distance = #7 \override StaffGrouper.staff-staff-spacing.minimum-distance = #5 \override StaffGrouper.staff-staff-spacing.padding = #0.5 }
  \context { \Voice \override DynamicLineSpanner.staff-padding = #3.2 \override DynamicLineSpanner.outside-staff-padding = #1.0 }
  \context { \Staff \override TimeSignature.break-align-anchor-alignment = #CENTER } }
"""

HEADER_FONT = ""
def esc(s): return s.replace('"', "'")


def _bookpart_header(built, part_title, footer, year=None):
    p = built.piece
    return (f'\\header {{ title = "No. {p.num}" instrument = \\markup {{ {part_title} }} footer = "{esc(footer)}" }}')

def _score_header(built, part=None):
    from perc_notes import note_for
    txt = note_for(built.piece, part.name, built.piece.blurb) if part else built.piece.blurb
    return f'\\header {{ piece = "No. {built.piece.num}" number = "{built.piece.num}" opus = "{esc(txt)}" }}'

FOOTER = "Hudson Beat · The Daily Read"

def instrument_markup(name):
    FL = '\\concat { B \\override #\'(font-name . "FreeSerif Bold") "♭" }'
    return name.replace(" in Bb", " in " + FL).replace(", Bb)", ", " + FL + ")").replace("(", " (").replace("  ", " ")

# Standard band notation on ONE five-line staff with the percussion clef: snare on the third space (stems up), bass drum on the bottom space (stems down),
# crash / ride / other aux as x noteheads above the staff (stems up with the snare). Positions: lines are -4 -2 0 2 4, spaces -3 -1 1 3, above the staff 5.
PAIRSTYLE = "'((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))"

def merge_percussion(built, sd_part, bd_part, asg):
    """-> (upper, lower): per-bar PE lists. Upper voice = snare, cross-stick and every cymbal / aux hit; lower voice = bass drum only.
    Hits that start together become one chord; a hit never runs into the next one (durations are trimmed), gaps become rests."""
    sd_bars = part_bars(built, sd_part, asg); bd_bars = part_bars(built, bd_part, asg); upper, lower = [], []
    for bi, cx in enumerate(built.bars):
        T = cx.meter.ticks; up = {}; dn = {}
        for e in sd_bars[bi]:
            if e.drum: up.setdefault(e.t, {"n": [], "d": [], "art": "", "roll": False}); u = up[e.t]; u["n"].append(e.drum); u["d"].append(e.dur); u["art"] = u["art"] or e.art; u["roll"] = u["roll"] or e.roll; u["grace"] = e.grace; u["lbl"] = e.lbl; u["stk"] = e.stk
        for e in bd_bars[bi]:
            if not e.drum: continue
            for nm in e.drum.split("+"):
                if nm == "bd": dn[e.t] = PE(e.t, e.dur, drum="bd", art=e.art)
                else:
                    up.setdefault(e.t, {"n": [], "d": [], "art": "", "roll": False}); u = up[e.t]; u["n"].append(nm); u["d"].append(e.dur); u["art"] = u["art"] or e.art
        def mk(ht, d, h):
            if isinstance(h, PE): return PE(ht, d, drum=h.drum, art=h.art, grace=h.grace, stk=h.stk)
            return PE(ht, d, drum="+".join(sorted(set(h["n"]), key=lambda x: ["sn", "rim", "cym", "cymr"].index(x) if x in ("sn", "rim", "cym", "cymr") else 9)), art=h["art"], roll=h["roll"], grace=h.get("grace", 0), lbl=h.get("lbl", ""), stk=h.get("stk", ""))
        def line(hits, absorb=False):
            """simple, legible drum rhythm: there is no sustain, so a hit is written as the beat unit (quarter note on a beat, eighths when the beat is divided,
            an eighth after an eighth rest on an offbeat); rests only fill whole silent beats and the offbeat before a hit, never the tail of a note.
            Rolls keep their written length."""
            ts = sorted(hits); out = []; cells = rest_cells(cx); skip = 0
            if any(t % 3 for t in ts):                                   # a triplet bar: keep the written values, only the gaps become rests
                t = 0
                for i, ht in enumerate(ts):
                    nxt = ts[i + 1] if i + 1 < len(ts) else T; h = hits[ht]; d = min((h.dur if isinstance(h, PE) else (max(h["d"]) if h["roll"] else min(h["d"]))), nxt - ht)
                    if ht > t: out.append(PE(t, ht - t))
                    out.append(mk(ht, d, h)); t = ht + d
                if t < T: out.append(PE(t, T - t))
                return norm_rests(out, cx)
            isroll = lambda h: (h.roll if isinstance(h, PE) else h["roll"])
            for (c0, g) in cells:
                if c0 < skip: continue
                inc = [t for t in ts if c0 <= t < c0 + g]
                rl = [t for t in inc if isroll(hits[t])]
                if rl:                                                   # a roll: keep its length (up to the next hit), then carry on after it
                    t0 = rl[0]; nxt = min([t for t in ts if t > t0] + [T]); h = hits[t0]
                    d = max(h["d"]) if not isinstance(h, PE) else h.dur
                    d = min(d, nxt - t0)
                    pre = [t for t in inc if t < t0]
                    for t in pre: out.append(mk(t, 6 if t % 12 == 0 and t0 - t >= 6 else max(x for x in (12, 6, 3) if x <= t0 - t), hits[t]))
                    if pre: out.insert(len(out) - len(pre), PE(c0, pre[0] - c0)) if pre[0] > c0 else None
                    elif t0 > c0: out.append(PE(c0, t0 - c0))
                    out.append(mk(t0, d, h)); skip = t0 + d; continue
                if not inc: out.append(PE(c0, g)); continue
                if inc[0] > c0: out.append(PE(c0, inc[0] - c0))
                for k, t in enumerate(inc):
                    end = inc[k + 1] if k + 1 < len(inc) else c0 + g; room = end - t; o = t - c0
                    d = next(x for x in ((18, 12, 6, 3) if g == 18 else (12, 6, 3)) if x <= room and o % x == 0)
                    out.append(mk(t, d, hits[t]))
                    if room > d: out.append(PE(t + d, room - d))
            if absorb and out: out = absorb_long(out, cx)
            return norm_rests(out, cx) if out else [PE(0, T)]
        upper.append(line(up)); lower.append(line(dn, True))
    return upper, lower

def _pair_music(built, sd_part, bd_part, asg, with_marks=True):
    up_bars, dn_bars = merge_percussion(built, sd_part, bd_part, asg)
    if not with_marks:
        return (staff_music(built, sd_part, up_bars, False, False, True, "sd", False, True), staff_music(built, bd_part, dn_bars, False, False, True, "bd", True, True), None)
    sound = [any(x.drum for x in u) or any(x.drum for x in d) for u, d in zip(up_bars, dn_bars)]
    sink = []
    up = staff_music(built, sd_part, up_bars, False, True, True, "sd", False, True, sound, sink)
    dn = staff_music(built, bd_part, dn_bars, False, False, True, "bd", True, True)
    firsts = [min([x.t for x in u if x.drum] + [x.t for x in d if x.drum] + [10 ** 6]) for u, d in zip(up_bars, dn_bars)]
    return up, dn, (sink, firsts)

def _skips(n):
    """a span of n ticks as written skips"""
    out = []
    for v in (48, 36, 24, 18, 12, 9, 6, 3):
        while n >= v: out.append(f"s{DUR[v]}"); n -= v
    return out

def _dyn_voice(built, dyn):
    """one bar after another of skips; the dynamic (and any hairpin or text) sits on the skip that starts at the bar's first hit of EITHER drum, so it is
    written below the first note, whichever voice plays it"""
    sink, firsts = dyn; bars = []
    for (d, hs, he, txt), cx, f in zip(sink, built.bars, firsts):
        T = cx.meter.ticks; tok = ""
        if he: tok += "\\!"
        if d: tok += f"\\{d}"
        if hs: tok += "\\<" if hs == "cresc" else "\\>"
        if txt: tok += f'^\\markup {{ \\italic "{txt}" }}'
        if not tok: bars.append(" ".join(_skips(T))); continue
        f = f if f < T else 0
        parts = (_skips(f) if f else []) + _skips(T - f)
        parts[len(_skips(f)) if f else 0] += tok
        bars.append(" ".join(parts))
    return "\n  ".join(bars)

def _drum_pair_staff(built, sd_part, bd_part, asg, name="", with_marks=True):
    import re
    up, dn, dyn = _pair_music(built, sd_part, bd_part, asg, with_marks); ups, bars2 = [], []
    for u, d in zip(up, dn):
        d = d.replace("\\break", "")
        ur, dr = "R1*" in u.split("|")[0], "R1*" in d.split("|")[0]
        if ur and dr: d = re.sub(r"R1\*(\d+/\d+)", r"s1*\1", d)                        # both voices silent: one bar rest, the lower voice spaces
        elif ur: u = re.sub(r"R1\*(\d+/\d+)", r"s1*\1", u)                              # only the snare is silent the whole bar: its rest is omitted
        elif dr: d = re.sub(r"R1\*(\d+/\d+)", r"s1*\1", d)                              # only the bass drum is silent the whole bar: its rest is omitted
        ups.append(u); bars2.append(d)
    up = merge_mm(ups); bars2 = merge_mm(bars2)
    w = f"\\override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table {PAIRSTYLE})" + ((f' instrumentName = {name}' if name.startswith("\\markup") else f' instrumentName = "{name}"') if name else "")
    return (f"\\new DrumStaff \\with {{ {w} }} << \\new DrumVoice {{ \\voiceOne \\override Slur.direction = #DOWN \\override Slur.height-limit = #0.45 \\override Rest.staff-position = #3 \\override MultiMeasureRest.staff-position = #2 \\override DynamicLineSpanner.direction = #DOWN \\drummode {{ \\compressMMRests {{ " + "\n  ".join(up) + "\n \\bar \"|.\" } } } "
            f"\\new DrumVoice {{ \\voiceTwo \\override Rest.staff-position = #-5.2 \\override MultiMeasureRest.staff-position = #-3 \\drummode {{ " + "\n  ".join(bars2) + "\n \\bar \"|.\" } } " + (("\\new DrumVoice { \\dynamicDown \\drummode { " + _dyn_voice(built, dyn) + " } } ") if dyn else "") + ">>")

AXSTYLE = "'((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))"
AUXNAME = "Auxiliary Percussion"

def _aux_staff(built, part, asg, name="", with_marks=True):
    """auxiliary percussion: one line, the instrument named above its first note"""
    music = staff_music(built, part, part_bars(built, part, asg), False, with_marks, True, "ax", False)
    w = f"\\override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table {AXSTYLE})" + (f' instrumentName = "{name}"' if name else "")
    return f"\\new DrumStaff \\with {{ {w} }} \\drummode {{ \\compressMMRests {{ {music}\n \\bar \"|.\" }} }}"

COMBINED = "Snare Drum"        # the snare and bass drum are one player's book: two voices on one staff

def part_ly(builts, assigns, part, year_staff=14.5, per_page=2, tight=None):
    tight = tight or {}
    """one LilyPond file: the part book. Each page holds `per_page` examples (one bookpart per page); a new school year starts a new page.
    The snare part is engraved together with the bass drum / cymbals part as one two-staff book."""
    if part.name == COMBINED: year_staff = 15
    s = ['\\version "2.24.3"', f"#(set-global-staff-size {year_staff})", PARTS_PAPER.replace("indent = 0 ", "indent = 0.95\\cm " if part.name == COMBINED else "indent = 0 "), "\\header { tagline = ##f }", ""]
    pages, cur = [], []
    for built, asg in zip(builts, assigns):
        if cur and (len(cur) == per_page or cur[0][0].piece.book != built.piece.book): pages.append(cur); cur = []
        cur.append((built, asg))
    if cur: pages.append(cur)
    title = "Snare Drum & Bass Drum" if part.name == COMBINED else instrument_markup(part.name)
    TIGHT = {1: "\\paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) }",
             2: "\\paper { system-system-spacing = #'((basic-distance . 9) (minimum-distance . 6) (padding . 1) (stretchability . 0)) markup-system-spacing = #'((basic-distance . 4) (minimum-distance . 3) (padding . 0.5) (stretchability . 0)) }",
             3: "\\paper { system-system-spacing = #'((basic-distance . 7) (minimum-distance . 4.5) (padding . 0.5) (stretchability . 0)) markup-system-spacing = #'((basic-distance . 3) (minimum-distance . 2) (padding . 0.3) (stretchability . 0)) score-markup-spacing = #'((basic-distance . 5) (minimum-distance . 3) (padding . 0.3) (stretchability . 0)) }"}
    for pi, pg in enumerate(pages):
        scores = []
        for built, asg in pg:
            if part.name == COMBINED:
                staff = _drum_pair_staff(built, part, PART["Bass Drum"], asg, '\\markup \\center-column { "S.D." "B.D." }')
            elif part.name == AUXNAME:
                staff = _aux_staff(built, part, asg)
            else:
                bars = part_bars(built, part, asg); apply_breaths(bars, plan_breaths(built, asg).get(part.name, set()))
                if part.name == "Timpani" or part.kind != "p" or part.name.startswith("Mallets"):
                    music = staff_music(built, part, bars, False, True, True, None)
                    staff = f"\\new Staff {{ \\clef {part.clef} \\compressMMRests {{ {music}\n \\bar \"|.\" }} }}"
            scores.append(f"\\score {{ {_score_header(built, part)} {staff}\n }}")
        y = pg[0][0].piece.book or ('Year ' + str(pg[0][0].piece.year))
        s.append(f"\\bookpart {{ {TIGHT[tight[pi]] if pi in tight else ''} {_bookpart_header(pg[0][0], title + ' — The Daily Read: ' + str(y), FOOTER)}\n" + "\n".join(scores) + " }\n")
    return "\n".join(s)

SCORE_PAPER = r"""
\paper { paper-width = 17\in paper-height = 11\in left-margin = 0.7\in right-margin = 0.6\in top-margin = 0.45\in bottom-margin = 0.5\in
  indent = 2.6\cm short-indent = 0 ragged-right = ##f ragged-bottom = ##f systems-per-page = 1 page-breaking = #ly:minimal-breaking
  bookTitleMarkup = ##f
  scoreTitleMarkup = \markup { \column {
       \override #'(baseline-skip . 2.4) \line {
         \override #'(font-name . "TeX Gyre Schola Bold") \fontsize #5 \fromproperty #'header:number
         \hspace #1 \with-color #(x11-color 'grey55) \override #'(thickness . 1.4) \draw-line #'(0 . 3.4) \hspace #1
         \column { \with-color #(x11-color 'grey35) \fontsize #-1 \bold "FOCUS"
           \override #'(line-width . 190) \fontsize #-1 \wordwrap-field #'header:opus } }
       \vspace #0.3 } }
  oddFooterMarkup = \markup { \fill-line { \fontsize #-2 \fromproperty #'header:footer } }
  evenFooterMarkup = \markup { \fill-line { \fontsize #-2 \fromproperty #'header:footer } } }
\layout { \context { \Score \override BarNumber.break-visibility = #end-of-line-invisible barNumberVisibility = #all-bar-numbers-visible
    \override BarNumber.font-size = #-3 \override RehearsalMark.stencil = #(make-stencil-boxer 0.1 0.8 ly:text-interface::print)
    \override RehearsalMark.font-size = #1 \override MultiMeasureRest.expand-limit = #2 \override MetronomeMark.padding = #1.4 \override RehearsalMark.padding = #1.4 \override StaffGrouper.staff-staff-spacing.basic-distance = #6.2
    \override StaffGrouper.staff-staff-spacing.minimum-distance = #5 \override StaffGrouper.staff-staff-spacing.padding = #0.5 }
  \context { \Staff \override TimeSignature.break-align-anchor-alignment = #CENTER } }
"""

SCORE_CLEF = {"Bass Clarinet": "bass", "Baritone Saxophone": "bass", "Euphonium (treble clef, Bb)": "bass", "String Bass": "bass", "Tenor Saxophone": "treble_8"}

def score_ly(builts, assigns, staff_size=8.2):
    s = ['\\version "2.24.3"', f"#(set-global-staff-size {staff_size})", SCORE_PAPER, "\\header { tagline = ##f }", ""]
    for built, asg in zip(builts, assigns):
        groups = []
        first = True
        for grp in SCORE_ORDER:
            staves = []
            for nm in grp:
                part = PART[nm]; bars = part_bars(built, part, asg, concert_view=True)
                if nm.startswith("Bass Drum"): continue                       # shares the snare's staff
                if nm == AUXNAME:
                    staves.append(_aux_staff(built, part, asg, "Aux.", False)); first = False; continue
                if nm.startswith("Snare"):
                    staves.append(_drum_pair_staff(built, part, PART["Bass Drum"], asg, "S.D./B.D.", False)); first = False; continue
                kind = None
                music = staff_music(built, part, bars, True, first, False, kind)
                name = f'instrumentName = "{part.name if len(part.name) < 22 else part.short}" shortInstrumentName = "{part.short}"'
                name = f'instrumentName = "{part.short}"'
                if kind == "sd": st = f"\\new DrumStaff \\with {{ {name} \\override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table {SDSTYLE}) \\override Clef.stencil = ##f }} \\drummode {{ {music}\n \\bar \"|.\" }}"
                elif kind == "bd": st = f"\\new DrumStaff \\with {{ {name} \\override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table {BDSTYLE}) \\override Clef.stencil = ##f }} \\drummode {{ {music}\n \\bar \"|.\" }}"
                else: st = f"\\new Staff \\with {{ {name} }} {{ \\clef \"{SCORE_CLEF.get(nm, part.clef)}\" {music}\n \\bar \"|.\" }}"
                staves.append(st); first = False
            groups.append("\\new StaffGroup << " + "\n".join(staves) + " >>")
        s.append(f"\\bookpart {{ {_bookpart_header(built, '', FOOTER).replace('instrument = ' + chr(92) + 'markup {  }', '')}\n \\score {{ {_score_header(built)} << " + "\n".join(groups) + " >> } }\n")
    return "\n".join(s)

# ------------------------------------------------------------------ compile
def compile_ly(path, outdir):
    r = subprocess.run(["lilypond", "-dno-point-and-click", "-o", os.path.join(outdir, os.path.splitext(os.path.basename(path))[0]), path],
                       capture_output=True, text=True)
    log = (r.stdout + r.stderr)
    return r.returncode, log

def compile_all(jobs, outdir, workers=4):
    """jobs: list of .ly paths -> {path: (rc, log)}"""
    with cf.ThreadPoolExecutor(workers) as ex:
        futs = {ex.submit(compile_ly, j, outdir): j for j in jobs}
        return {futs[f]: f.result() for f in cf.as_completed(futs)}
