#!/usr/bin/env python3
"""Rhythm Dictation, Levels 4-6 (TpT 185): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   re-read every staff from the rendered HTML and verify the exercises, layout and images

30 exercises in 3 levels (4, 5, 6), the follow-on to Rhythm Dictation, Levels 1-3. Each exercise has a teacher script (the rhythm in notation with the
counts to say, meter, tempo, count-in, number of performances), a student page (blank bars with barlines and the time signature) and an answer key.
No audio ships: the teacher claps or plays each rhythm from the printed script.

Exercises are stored as bars of notation cells. `--check` does not trust that data: it parses every staff of the rendered HTML (time signature glyphs,
noteheads, rests, dots, stems, beams, ties, barlines, count labels), adds up every bar against its time signature, recomputes every count label,
recomputes which rhythm elements each level uses (sixteenths, syncopation, ties, rests, 6/8) and compares the numbers printed in the pages and in
UPLOAD.md, checks that scripts, student pages and keys agree, that every printed page reference is true for every item on the page, and that
no two drawn elements touch (>= 2.4 pt clear: 8 px at 250 dpi).
"""
import json
import math
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from fractions import Fraction as Fr
from html import escape, unescape

from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "rhythm-dictation-levels-4-6"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#0A7F94"   # deep cyan-teal: none of the covers 173-184 or 062 is this hue (white and black type both sit on it)
LIGHT = "#8FE3F0"    # light tint of the accent for dots on the black band
TITLE = "Rhythm Dictation"
LISTING_TITLE = "Rhythm Dictation Levels 4-6 | Sixteenths, Syncopation, Ties, 6/8 | Gr 4-9"
PRICE = "4.50"
GRADES_TXT = "4\u20139"
EN = "\u2013"
TAGS = ["Worksheets", "Printables", "Activities", "Assessment", "Bell Ringers"]
SUBJECTS = ["Music", "Instrumental Music"]
GRADES = ["4th-grade", "5th-grade", "6th-grade", "7th-grade"]
LEVEL_GRADES = {4: "4\u20136", 5: "5\u20138", 6: "6\u20139"}
LEVELS = (4, 5, 6)
LEVEL_NAME = {4: "Sixteenth notes", 5: "Syncopation, ties and eighth rests", 6: "6/8, sixteenth rests and ties"}

S = 7.0              # staff space in pt
SVG_W = 540.0        # system width in pt (7.5 in)
STAFF_X0 = 22.0
KEY_Y0 = 29.0        # staff line y in a script/key system
BLANK_Y0 = 28.0      # staff line y in a student (blank) system
LAB_DY = 22.5        # label baseline below the staff line
LAB_FS = 13.0
SW = 0.13 * S        # stem and beam stroke
BEAM_T = 0.5 * S
BEAM_PITCH = 0.75 * S
STUB = 1.25 * S
BAR_UP, BAR_DN = 2.0 * S, 0.55 * S     # barlines run from 2 spaces above the line to just under the noteheads, so a tie never crosses one
BAR_W = 1.1
MINSLOT = 22.0       # smallest horizontal room for one token (its label plus a gap)
KSLOT = 6.0          # extra room: slot = max(MINSLOT, KSLOT * duration in sixteenths)
PADL, PADR = 8.0, 9.0
GMAX = 6.5           # a system may stretch its token slots at most this much
GAP = 2.8            # pt: 8 px at 250 dpi is 2.3 pt. Minimum clear space between drawn elements.

# ------------------------------------------------------------------ music model (all durations in sixteenth notes)
DUR = {"whole": 16, "half": 8, "quarter": 4, "eighth": 2, "sixteenth": 1}
SHORT = {"w": "whole", "h": "half", "q": "quarter", "e": "eighth", "s": "sixteenth"}
HEAD_W = {"whole": 1.688, "half": 1.18, "quarter": 1.18, "eighth": 1.18, "sixteenth": 1.18}
REST_GLYPH = {"whole": 0xE4E3, "half": 0xE4E4, "quarter": 0xE4E5, "eighth": 0xE4E6, "sixteenth": 0xE4E7}
NOTE_GLYPH = {"whole": 0xE1D2, "half": 0xE1D3, "quarter": 0xE1D5, "eighth": 0xE1D7, "sixteenth": 0xE1D9}
HEAD_GLYPH = {"whole": 0xE0A2, "half": 0xE0A3, "quarter": 0xE0A4, "eighth": 0xE0A4, "sixteenth": 0xE0A4}
REST_W = {"whole": 1.128, "half": 1.128, "quarter": 1.08, "eighth": 0.988, "sixteenth": 1.28}
DOT_GLYPH = 0xE1E7
DIGIT = 0xE080
DIGIT_W = 1.8
METERS = {"2/4": (2, 4), "3/4": (3, 4), "4/4": (4, 4), "6/8": (6, 8)}
METER_U = {"2/4": 8, "3/4": 12, "4/4": 16, "6/8": 12}       # sixteenths in a bar
COMPOUND = ("6/8",)
SIMPLE_SYL = ["", "e", "&", "a"]
COMP_SYL = ["", "&", "la", "&", "li", "&"]
WHOLE = {"whole": Fr(1), "half": Fr(1, 2), "quarter": Fr(1, 4), "eighth": Fr(1, 8), "sixteenth": Fr(1, 16)}
KIND_NAME = {"whole": "whole", "half": "half", "quarter": "quarter", "eighth": "eighth", "sixteenth": "sixteenth"}


def group_u(meter):
    """Sixteenths in one beat group: a quarter note in simple meter, a dotted quarter in compound meter."""
    return 6 if meter in COMPOUND else 4


@dataclass
class Tok:
    kind: str
    rest: bool
    dot: bool
    start: int        # sixteenths from the start of the bar
    dur: int
    count: str = ""
    tie_next: bool = False
    tied: bool = False


@dataclass
class Sys:
    """One system (a line of one or two bars) of an exercise."""
    num: int          # exercise number 1-30 (0 for reference-page demos)
    idx: int          # system index within the exercise, 0 or 1
    meters: list
    measures: list
    last: bool = True
    uid: str = ""

    @property
    def id(self):
        return self.uid or f"{self.num}.{self.idx + 1}"


def tok_dur(kind, dot):
    d = DUR[kind]
    return d * 3 // 2 if dot else d


def count_label(meter, start):
    b, r = divmod(start, group_u(meter))
    syl = COMP_SYL if meter in COMPOUND else SIMPLE_SYL
    return str(b + 1) if r == 0 else syl[r]


def parse_cell(p):
    """'e. s~ s' -> [(kind, rest, dot, tie_next)]. r = rest, . = dot, ~ = tied to the next token."""
    out = []
    for w in p.split():
        tie = w.endswith("~")
        w = w.rstrip("~")
        rest = w.endswith("r")
        w = w[:-1] if rest else w
        dot = w.endswith(".")
        w = w[:-1] if dot else w
        out.append((SHORT[w], rest, dot, tie))
    return out


def cell_u(p):
    return sum(tok_dur(k, d) for k, _, d, _ in parse_cell(p))


# cells: every cell starts on a beat-group boundary and fills whole groups. No ties inside a cell: ties only cross barlines (a tie inside a bar
# sounds exactly like one longer note, so a dictation answer would not be unique).
SIMPLE_BASIC = ["q", "qr", "e e", "e er", "er e", "h", "hr", "h."]
SIMPLE_DOT = ["q. e", "e q e"]
SIMPLE_16 = ["s s s s", "e s s", "s s e", "s e s", "e. s", "s e."]
SIMPLE_16R = ["e s sr", "e sr s", "sr s e", "s sr e", "sr s s s", "s sr s s", "s s sr s", "s s s sr", "sr s sr s", "s sr s sr",
              "sr sr s s", "s s sr sr", "sr s s sr", "e. sr", "sr sr e", "e sr sr", "er s s", "q. er", "q. s s"]
COMP_BASIC = ["q.", "q.r", "e e e", "q e", "e q", "qr e", "q er", "e e er", "e er e", "er e e"]
COMP_16 = ["s s e e", "e s s e", "e e s s", "s s s s e", "e s s s s", "s s s s s s", "s e s e", "e. s e", "e e. s", "q s s", "s s q"]
COMP_16R = ["s sr e e", "e sr s e", "sr s e e", "e s sr e", "q sr s", "s s er e", "e. sr e", "sr s sr s e", "er s s e", "e e sr sr", "e s e sr"]
COMP_MULTI = ["q. q.", "h."]
SIMPLE_CELLS = SIMPLE_BASIC + SIMPLE_DOT + SIMPLE_16 + SIMPLE_16R
COMP_CELLS = COMP_BASIC + COMP_16 + COMP_16R + COMP_MULTI
HALF_STARTS = {"2/4": (0,), "3/4": (0, 1), "4/4": (0, 2), "6/8": (0,)}
# what each level may use (the build asserts it)
L4_CELLS = ["q", "qr", "e e", "h", "hr", "h."] + ["s s s s", "e s s", "s s e"]
L5_CELLS = L4_CELLS + ["e er", "er e", "q. e", "e q e", "s e s", "e. s", "s e."]
L6_CELLS = None   # everything in SIMPLE_CELLS and COMP_CELLS


def cell_ok(p, meter, pos):
    """May cell p start `pos` sixteenths into a bar in this meter?"""
    G = group_u(meter)
    u = cell_u(p)
    if u % G or pos % G or pos + u > METER_U[meter]:
        return False
    toks = parse_cell(p)
    if toks[0][0] in ("half", "whole") and (pos // G) not in HALF_STARTS[meter]:
        return False
    return p in (COMP_CELLS if meter in COMPOUND else SIMPLE_CELLS)


def split_bar(src):
    """'e q e/q/q~' -> (['e q e', 'q', 'q'], tie_out)"""
    cells = [c.strip() for c in src.split("/")]
    tie = cells[-1].endswith("~")
    if tie:
        cells[-1] = cells[-1][:-1].strip()
    return cells, tie


def make_measure(meter, src, tied_in):
    cells, tie_out = split_bar(src)
    pos, out = 0, []
    for nm in cells:
        assert cell_ok(nm, meter, pos), (meter, nm, pos, src)
        toks = parse_cell(nm)
        for i, (kind, rest, dot, tie) in enumerate(toks):
            assert not tie
            d = tok_dur(kind, dot)
            out.append(Tok(kind, rest, dot, pos, d, count_label(meter, pos)))
            pos += d
    assert pos == METER_U[meter], (meter, src, pos)
    if tie_out:
        assert not out[-1].rest
        out[-1].tie_next = True
    if tied_in:
        assert not out[0].rest, ("a tie must land on a note", src)
        out[0].tied = True
    assert not all(t.rest for t in out), ("a bar of only rests", src)
    return out, cells


# ------------------------------------------------------------------ the 30 exercises
# (level, meter, BPM, bars). "|" separates bars, "/" separates cells, a trailing "~" ties the bar's last note to the first note of the next bar.
# In 6/8 the BPM is the dotted-quarter pulse.
EX_SRC = [
    # Level 4: sixteenth notes (groups of four, eighth + two sixteenths, two sixteenths + eighth); quarter and half rests; 4/4, 3/4, 2/4
    (4, "4/4", 60, "s s s s/q/q/q | q/q/e e/q"),
    (4, "4/4", 60, "q/s s s s/h | e s s/e s s/q/q"),
    (4, "3/4", 66, "q/s s s s/q | e s s/q/q | s s e/e e/q | h."),
    (4, "4/4", 66, "e e/s s e/q/qr | s s s s/q/e e/q | q/e s s/q/q | e s s/s s e/h"),
    (4, "2/4", 72, "s s s s/q | e s s/e e | q/s s e | s s e/qr"),
    (4, "3/4", 72, "q/q/s s s s | e s s/q/q"),
    (4, "4/4", 72, "q/q/s s e/q | e s s/qr/s s s s/q"),
    (4, "4/4", 76, "s s e/q/e e/q | q/s s s s/q/qr | e s s/e s s/h | s s s s/q/e e/q"),
    (4, "3/4", 76, "s s s s/s s s s/q | q/e s s/q | s s e/hr | s s s s/e e/q"),
    (4, "4/4", 80, "e s s/s s e/q/q | q/qr/s s s s/q | s s s s/e e/s s e/q | e e/s s s s/h"),
    # Level 5: syncopation (eighth-quarter-eighth), ties across the barline, eighth rests, dotted rhythms
    (5, "4/4", 66, "e q e/q/q | q/e q e/q"),
    (5, "4/4", 72, "e q e/q/q | q/q/h | e q e/q/q~ | q/e e/h"),
    (5, "3/4", 72, "e q e/q | q/q/q | e q e/q~ | q/h"),
    (5, "4/4", 76, "q/q/e q e | e er/q/e q e | h/e e/q~ | q/q/h"),
    (5, "2/4", 80, "e q e | q/q | q/q~ | q/e e"),
    (5, "4/4", 80, "q/q/q/q~ | q/e q e/q"),
    (5, "4/4", 80, "q. e/q/q | e q e/q/q | q/e. s/q/q | s e s/q/e q e"),
    (5, "3/4", 84, "e er/e e/q | er e/q/q | e q e/q~ | q/q/q"),
    (5, "4/4", 88, "e. s/e e/q/q~ | q/e q e/q | s e s/q/e er/q | e q e/e q e"),
    (5, "4/4", 92, "e q e/e er/q | er e/q/h | e e/q/e q e~ | e e/q/h"),
    # Level 6: 6/8 (dotted quarter = pulse) with sixteenths, rests and ties; then simple meter with sixteenth rests, syncopation and ties together
    (6, "6/8", 54, "q./e e e | q e/q."),
    (6, "6/8", 60, "q./e e e | q e/e q | q./q.~ | q./e e e"),
    (6, "6/8", 60, "s s e e/q. | e s s e/q e | e e e/q er | e e s s/q."),
    (6, "6/8", 66, "q./er e e | e. s e/q. | q./e e e~ | e e e/q."),
    (6, "6/8", 66, "s s s s e/q. | e s s s s/q e | q./e e. s | q e/q."),
    (6, "6/8", 60, "e e e/q. | e q/q er"),
    (6, "6/8", 72, "s sr e e/q. | e sr s e/e e e | q./e. sr e | e e e/er s s e"),
    (6, "4/4", 72, "e s sr/q/e e/q~ | q/e q e/q | sr s s s/e e/s s e/q | s sr e/e q e/q"),
    (6, "3/4", 80, "e. sr/q/q | s s sr s/e q e | e s sr/e e/q~ | q/e q e"),
    (6, "4/4", 88, "s sr e/e q e/q | q/s s sr s/e er/q | q/e. s/e q e~ | e s sr/s s e/h"),
]
assert len(EX_SRC) == 30


@dataclass
class Ex:
    num: int
    level: int
    meter: str
    bpm: int
    src: str
    bars: list = field(default_factory=list)       # list of lists of Tok (all bars)
    cells: list = field(default_factory=list)
    systems: list = field(default_factory=list)

    @property
    def nbars(self):
        return len(self.bars)

    @property
    def plays(self):
        return 3 if self.nbars == 2 else 4

    @property
    def points(self):
        return 2 * self.nbars


def make_exercises():
    exs = []
    for i, (lvl, meter, bpm, src) in enumerate(EX_SRC):
        num = i + 1
        bar_srcs = [b.strip() for b in src.split("|")]
        ex = Ex(num, lvl, meter, bpm, src)
        tied = False
        for b in bar_srcs:
            toks, cells = make_measure(meter, b, tied)
            tied = toks[-1].tie_next
            ex.bars.append(toks)
            ex.cells.append(cells)
        assert not tied, (num, "tie out of the last bar")
        assert ex.nbars in (2, 4), (num, ex.nbars)
        # systems of two bars; a tie never crosses from system 1 to system 2
        for si in range(ex.nbars // 2):
            ms = ex.bars[2 * si: 2 * si + 2]
            ex.systems.append(Sys(num, si, [meter] * 2, ms, last=(si == ex.nbars // 2 - 1)))
        if ex.nbars == 4:
            assert not ex.bars[1][-1].tie_next, (num, "tie across the system break")
        exs.append(ex)
    return exs


EXS = make_exercises()
LEVEL_EXS = {k: [e for e in EXS if e.level == k] for k in LEVELS}
assert [len(LEVEL_EXS[k]) for k in LEVELS] == [10, 10, 10]
for _k in LEVELS:
    _allowed = {4: L4_CELLS, 5: L5_CELLS, 6: None}[_k]
    _seen = set()
    for _e in LEVEL_EXS[_k]:
        _names = {c for bc in _e.cells for c in bc}
        if _allowed is not None:
            assert _names <= set(_allowed), (_e.num, _names - set(_allowed))
        assert _e.src not in _seen
        _seen.add(_e.src)
assert len({e.src for e in EXS}) == 30
LEVEL_BARS_TOTAL = {k: sum(e.nbars for e in LEVEL_EXS[k]) for k in LEVELS}
LEVEL_POINTS = {k: 2 * v for k, v in LEVEL_BARS_TOTAL.items()}
TOTAL_POINTS = sum(LEVEL_POINTS.values())
ALL_SYS = [s for e in EXS for s in e.systems]
for e in EXS:
    assert len(e.systems) == e.nbars // 2


# ------------------------------------------------------------------ rhythm elements (one definition, used by the pages and recomputed by --check from the drawing)
def bar_flags(toks, meter):
    """Which rhythm elements one bar contains. Syncopation: a note that starts off the beat in a simple meter and is still sounding at the next beat
    (an eighth-quarter-eighth quarter, or a note tied across the barline from an off-beat onset)."""
    f = set()
    for t in toks:
        if t.rest:
            f.add({"quarter": "rest-quarter", "half": "rest-half", "eighth": "rest-eighth", "sixteenth": "rest-sixteenth"}[t.kind])
            continue
        if t.kind == "sixteenth":
            f.add("sixteenth")
        if t.dot and t.kind in ("quarter", "eighth"):
            f.add("dotted")
        if t.dot and t.kind == "half":
            f.add("dotted-half")
        if meter not in COMPOUND and t.start % 4 != 0:
            end = t.start + t.dur
            if t.tie_next:
                end = 10 ** 6
            if end > (t.start // 4 + 1) * 4:
                f.add("sync")
    if any(t.tie_next for t in toks):
        f.add("tie")
    if meter in COMPOUND:
        f.add("6/8")
    return f


def ex_flags(bars, meter):
    out = set()
    for b in bars:
        out |= bar_flags(b, meter)
    return out


def bar_numbers_of(bars, meter, flag):
    return [i + 1 for i, b in enumerate(bars) if flag in bar_flags(b, meter)]


def tie_bars(bars):
    return [i + 1 for i, b in enumerate(bars) if b[-1].tie_next]


def span_text(nums):
    if len(nums) == 1:
        return f"bar {nums[0]}"
    if nums == list(range(nums[0], nums[-1] + 1)) and len(nums) > 2:
        return f"bars {nums[0]}{EN}{nums[-1]}"
    return "bars " + (" and ".join(str(n) for n in nums) if len(nums) == 2 else ", ".join(str(n) for n in nums[:-1]) + f" and {nums[-1]}")


def listen_for(bars, meter):
    """The 'listen for' line of a script and the 'look for' line of a key, from the bars alone."""
    fl = ex_flags(bars, meter)
    out = []
    if "6/8" in fl:
        out.append("6/8 (two pulses a bar)")
    if "sixteenth" in fl:
        out.append("sixteenth notes")
    if "sync" in fl:
        out.append("syncopation (" + span_text(bar_numbers_of(bars, meter, "sync")) + ")")
    if "tie" in fl:
        tb = tie_bars(bars)
        out.append("a tie across the barline (" + (f"bars {tb[0]}{EN}{tb[0] + 1}" if len(tb) == 1 else " and ".join(f"bars {n}{EN}{n + 1}" for n in tb)) + ")")
    rests = [r for r in ("quarter", "half", "eighth", "sixteenth") if f"rest-{r}" in fl]
    if rests:
        out.append(f"{'rest' if len(rests) == 1 else 'rests'}: " + ", ".join(rests))
    if "dotted" in fl:
        out.append("dotted notes")
    if not out:
        out.append("quarter notes and eighth notes")
    return out


# ------------------------------------------------------------------ counts (second method, used by the data check)
def expected_count(meter, pos):
    """pos = position in the bar as a fraction of a whole note."""
    if meter in COMPOUND:
        pulse, rem = divmod(pos, Fr(3, 8))
        table = {Fr(0): str(int(pulse) + 1), Fr(1, 16): "&", Fr(1, 8): "la", Fr(3, 16): "&", Fr(1, 4): "li", Fr(5, 16): "&"}
    else:
        beat, rem = divmod(pos * 4, 1)
        rem = rem / 4
        table = {Fr(0): str(int(beat) + 1), Fr(1, 16): "e", Fr(1, 8): "&", Fr(3, 16): "a"}
    return table[rem]


def meter_whole(meter):
    n, d = meter.split("/")
    return Fr(int(n), int(d))


def label_of(t):
    """The text printed under a token: (3) when it is tied to the note before, [3] for a rest."""
    return f"({t.count})" if t.tied else f"[{t.count}]" if t.rest else t.count


def bpm_text(e):
    return (f"{e.bpm} BPM (dotted quarter note = {e.bpm})" if e.meter == "6/8" else f"{e.bpm} BPM (quarter note = {e.bpm})")


COUNT_IN = {"4/4": "1 2 3 4", "3/4": "1 2 3", "2/4": "1 2", "6/8": "1 2 1 2"}
COUNT_IN_NOTE = {"4/4": "one bar of four beats", "3/4": "one bar of three beats", "2/4": "one bar of two beats",
                 "6/8": "two bars of two pulses each"}


# ------------------------------------------------------------------ layout
def slot_of(t):
    return max(MINSLOT, KSLOT * t.dur)


def ts_w(meter):
    n, d = METERS[meter]
    return DIGIT_W * S * max(len(str(n)), len(str(d)))


def meter_layout(meters, measures, w=SVG_W):
    first = STAFF_X0 + 6 + ts_w(meters[0]) + 8
    fixed = sum(PADL + PADR for _ in measures)
    content = sum(slot_of(t) for ms in measures for t in ms)
    return first, fixed, content, w - first


def line_fits(meters, measures):
    first, fixed, content, avail = meter_layout(meters, measures)
    g = (avail - fixed) / content
    return 1.0 <= g <= GMAX


def exercise_geometry(sy, w=SVG_W):
    """x centre of every token, bar x ranges. Shared by drawing and the layout check."""
    first, fixed, content, avail = meter_layout(sy.meters, sy.measures, w)
    gs = (avail - fixed) / content
    xs, bars = [], []
    x = first
    for mi, toks in enumerate(sy.measures):
        cw = sum(slot_of(t) for t in toks) * gs
        m0, m1 = x, x + PADL + cw + PADR
        cur, row = m0 + PADL, []
        for t in toks:
            sl = slot_of(t) * gs
            row.append(cur + sl / 2)
            cur += sl
        xs.append(row)
        bars.append((m0, m1))
        x = m1
    return xs, bars, first


# ------------------------------------------------------------------ drawing
def fx(v):
    return f"{v:.2f}"


def g(cp, x, y, size, fill="#000", cls="gl"):
    return f'<text class="{cls}" x="{x:.2f}" y="{y:.2f}" font-family="Bravura" font-size="{size:.2f}" fill="{fill}">&#x{cp:X};</text>'


def token_svg(kind, rest, dot, cx, y, s, fill="#000"):
    """One note or rest centred on x=cx on the line y (no beam)."""
    size = 4 * s
    if rest:
        w = REST_W[kind] * s
        out = g(REST_GLYPH[kind], cx - w / 2, y, size, fill)
        if dot:
            out += g(DOT_GLYPH, cx + w / 2 + 0.3 * s, y - 0.5 * s, size, fill, "dot")
        return out
    hw = HEAD_W[kind] * s
    left = cx - hw / 2
    out = g(NOTE_GLYPH[kind], left, y, size, fill)
    if dot:
        out += g(DOT_GLYPH, left + hw + 0.35 * s, y - 0.5 * s, size, fill, "dot")
    return out


def beat_groups(meter, toks):
    """Runs of consecutive beamable notes (eighth, dotted eighth, sixteenth; no rests between) inside one beat group, as lists of token indices."""
    G = group_u(meter)
    runs, cur = [], []
    for i, t in enumerate(toks):
        if t.kind in ("eighth", "sixteenth") and not t.rest:
            if cur and toks[cur[-1]].start // G != t.start // G:
                runs.append(cur)
                cur = []
            cur.append(i)
        else:
            if cur:
                runs.append(cur)
            cur = []
    if cur:
        runs.append(cur)
    return runs


def stem_right(cx):
    return cx + HEAD_W["quarter"] * S / 2


def group_top(toks, run, y0):
    return y0 - (3.75 if any(toks[i].kind == "sixteenth" for i in run) else 3.5) * S


def beam_rects(meter, toks, xs, y0):
    """Expected beam rectangles (level, x, y, w) for one bar."""
    out = []
    for run in beat_groups(meter, toks):
        if len(run) < 2:
            continue
        top = group_top(toks, run, y0)
        r = [stem_right(xs[i]) for i in run]
        out.append((1, r[0] - SW, top, r[-1] - (r[0] - SW)))
        k = 0
        while k < len(run):
            if toks[run[k]].kind != "sixteenth":
                k += 1
                continue
            j = k
            while j + 1 < len(run) and toks[run[j + 1]].kind == "sixteenth":
                j += 1
            y2 = top + BEAM_PITCH
            if j > k:
                out.append((2, r[k] - SW, y2, r[j] - (r[k] - SW)))
            elif k == len(run) - 1:
                out.append((2, r[k] - STUB, y2, STUB))
            else:
                out.append((2, r[k] - SW, y2, STUB))
            k = j + 1
    return out


TIE_DY, TIE_H, TIE_T = 5.0, 5.6, 2.0


def _lens(a, b, y):
    ys = y + TIE_DY
    k = min(0.3 * (b - a), 14.0)
    h = TIE_H
    return (f"M{a:.2f} {ys:.2f} C{a + k:.2f} {ys + h:.2f} {b - k:.2f} {ys + h:.2f} {b:.2f} {ys:.2f} "
            f"C{b - k:.2f} {ys + h - TIE_T:.2f} {a + k:.2f} {ys + h - TIE_T:.2f} {a:.2f} {ys:.2f}Z")


def tie_path(x1, x2, y):
    """Filled lens-shaped arc below two note heads (stems point up), from just right of head 1 to just left of head 2."""
    return _lens(x1 + 2.6, x2 - 2.6, y)


def ts_glyphs(meter, x, y0, s, cls="ts"):
    n, d = METERS[meter]
    ns, ds = str(n), str(d)
    wmax = max(len(ns), len(ds)) * DIGIT_W * s
    out = []
    for txt, dy in ((ns, -s), (ds, s)):
        x0 = x + (wmax - len(txt) * DIGIT_W * s) / 2
        for k, ch in enumerate(txt):
            out.append(g(DIGIT + int(ch), x0 + k * DIGIT_W * s, y0 + dy, 4 * s, cls=cls))
    return "".join(out), wmax


def sys_height(mode):
    return BLANK_Y0 + 2 * S + 10 if mode == "blank" else KEY_Y0 + LAB_DY + 4


def lab_fs(txt):
    return LAB_FS if len(txt) <= 3 else 11.5


def system_svg(sy, mode, cls="ex", w=SVG_W, pxw=None, n_blank=2):
    """mode 'script' (counts in dark grey), 'key' (counts in the accent colour) or 'blank' (barlines and the time signature only, equal bars)."""
    s = S
    meter = sy.meters[0]
    y0 = BLANK_Y0 if mode == "blank" else KEY_Y0
    h = sys_height(mode)
    last = sy.last
    if mode == "blank":
        first = STAFF_X0 + 6 + ts_w(meter) + 8
        step = (w - 10 - first) / n_blank
        bars = [(first + step * i, first + step * (i + 1)) for i in range(n_blank)]
        xs = [[] for _ in range(n_blank)]
    else:
        xs, bars, first = exercise_geometry(sy, w)
    size_attr = f'width="{pxw}px" height="{h * pxw / w:.1f}px"' if pxw else f'width="{w:.0f}pt" height="{h:.0f}pt"'
    out = [f'<svg class="{cls}" data-mode="{mode}" data-ex="{sy.id}" data-meter="{meter}" data-w="{w:.0f}" data-h="{h:.1f}" data-y0="{y0:.1f}" '
           f'data-last="{int(last)}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.1f}" {size_attr} style="display:block;overflow:hidden">']
    out.append(f'<line class="staff" x1="{STAFF_X0}" y1="{y0}" x2="{w - 1}" y2="{y0}" stroke="#000" stroke-width="{0.16 * s:.2f}"/>')
    out.append(f'<line class="bar0" x1="{STAFF_X0}" y1="{y0 - BAR_UP:.2f}" x2="{STAFF_X0}" y2="{y0 + BAR_DN:.2f}" stroke="#000" stroke-width="{BAR_W}"/>')
    out.append(f'<g class="tsg" data-meter="{meter}">{ts_glyphs(meter, STAFF_X0 + 6, y0, s)[0]}</g>')
    labcol = ACCENT if mode == "key" else "#333"
    for mi in range(len(bars)):
        if mode != "blank":
            toks = sy.measures[mi]
            out.append(f'<g class="meas" data-ex="{sy.id}" data-meter="{meter}">')
            runs = beat_groups(meter, toks)
            beamed = {i for r in runs if len(r) > 1 for i in r}
            for i, t in enumerate(toks):
                cx = xs[mi][i]
                out.append(f'<g class="tok" data-kind="{t.kind}" data-rest="{int(t.rest)}" data-dot="{int(t.dot)}" data-count="{t.count}" '
                           f'data-tie="{int(t.tie_next)}" data-tied="{int(t.tied)}" data-x="{cx:.2f}">')
                if i in beamed:
                    hw = HEAD_W["quarter"] * s
                    out.append(g(HEAD_GLYPH[t.kind], cx - hw / 2, y0, 4 * s))
                    run = next(r for r in runs if i in r)
                    top = group_top(toks, run, y0)
                    sx = stem_right(cx) - SW / 2
                    out.append(f'<line class="stem" x1="{sx:.2f}" y1="{y0 - 0.168 * s:.2f}" x2="{sx:.2f}" y2="{top:.2f}" stroke="#000" stroke-width="{SW:.2f}"/>')
                    if t.dot:
                        out.append(g(DOT_GLYPH, cx - hw / 2 + hw + 0.35 * s, y0 - 0.5 * s, 4 * s, "#000", "dot"))
                else:
                    out.append(token_svg(t.kind, t.rest, t.dot, cx, y0, s))
                shown = label_of(t)
                out.append(f'<text class="cnt" x="{cx:.2f}" y="{y0 + LAB_DY:.1f}" text-anchor="middle" font-family="Oswald" font-weight="700" '
                           f'font-size="{lab_fs(shown)}" fill="{labcol}">{escape(shown)}</text>')
                out.append("</g>")
            for lvl, bx, by, bw in beam_rects(meter, toks, xs[mi], y0):
                out.append(f'<rect class="beam" data-lvl="{lvl}" x="{bx:.2f}" y="{by:.2f}" width="{bw:.2f}" height="{BEAM_T:.2f}" fill="#000"/>')
            out.append("</g>")
    if mode != "blank":
        flat = [(mi, ti, t) for mi, ms in enumerate(sy.measures) for ti, t in enumerate(ms)]
        for k, (mi, ti, t) in enumerate(flat):
            if t.tie_next:
                mj, tj, _ = flat[k + 1]
                out.append(f'<path class="tie" data-from="{mi}:{ti}" data-to="{mj}:{tj}" d="{tie_path(xs[mi][ti], xs[mj][tj], y0)}" fill="#000"/>')
    for mi in range(len(bars)):
        bx = bars[mi][1]
        if mi == len(bars) - 1:
            if last:
                out.append(f'<line class="barend1" x1="{w - 6.5:.1f}" y1="{y0 - BAR_UP:.2f}" x2="{w - 6.5:.1f}" y2="{y0 + BAR_DN:.2f}" stroke="#000" stroke-width="{BAR_W}"/>')
                out.append(f'<line class="barend2" x1="{w - 3.8:.1f}" y1="{y0 - BAR_UP:.2f}" x2="{w - 3.8:.1f}" y2="{y0 + BAR_DN:.2f}" stroke="#000" stroke-width="3"/>')
            else:
                out.append(f'<line class="barend1" x1="{w - 4.5:.1f}" y1="{y0 - BAR_UP:.2f}" x2="{w - 4.5:.1f}" y2="{y0 + BAR_DN:.2f}" stroke="#000" stroke-width="{BAR_W}"/>')
        else:
            out.append(f'<line class="bar" x1="{bx:.1f}" y1="{y0 - BAR_UP:.2f}" x2="{bx:.1f}" y2="{y0 + BAR_DN:.2f}" stroke="#000" stroke-width="{BAR_W}"/>')
    out.append("</svg>")
    return "".join(out)


def systems_svg(e, mode, scale=1.0, cls="ex"):
    """All systems of one exercise, stacked."""
    w = SVG_W * scale
    parts = []
    for sy in e.systems:
        parts.append(system_svg(sy, mode, cls=cls))
    return "".join(parts)


# ------------------------------------------------------------------ fonts, css
def font_css():
    f = os.path.relpath(FONTS, BUILD)
    faces = [("Oswald", 300, "normal", "oswald-latin-300-normal"), ("Oswald", 500, "normal", "oswald-latin-500-normal"),
             ("Oswald", 700, "normal", "oswald-latin-700-normal"),
             ("Source Sans 3", 400, "normal", "source-sans-3-latin-400-normal"),
             ("Source Sans 3", 400, "italic", "source-sans-3-latin-400-italic"),
             ("Source Sans 3", 600, "normal", "source-sans-3-latin-600-normal"),
             ("Source Sans 3", 700, "normal", "source-sans-3-latin-700-normal"),
             ("Bravura", 400, "normal", "bravura")]
    return "".join(f"@font-face{{font-family:'{n}';font-weight:{w};font-style:{s};src:url('{f}/{file}.woff2') format('woff2');}}"
                   for n, w, s, file in faces)


CSS = """
@page { size: 8.5in 11in; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: #fff; color: #000; }
body { font-family: 'Source Sans 3', sans-serif; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.page { width: 8.5in; height: 11in; position: relative; overflow: hidden; page-break-after: always; break-after: page;
        padding: 0.42in 0.5in 0.38in; display: flex; flex-direction: column; }
.page:last-child { page-break-after: auto; break-after: auto; }
.top { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.2pt solid #000; padding-bottom: 6pt; }
.top .t { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .01em; line-height: 1; font-size: 25pt; }
.top .t small { display: block; font-family: 'Oswald'; font-weight: 300; text-transform: none; font-size: 12pt; letter-spacing: 0; margin-top: 4pt; }
.tag { text-align: right; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag .lv.ak { background: ACCENT; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.nd { display: flex; gap: 10pt; align-items: flex-end; font-size: 12pt; margin: 8pt 0 3pt; }
.nd .ln { flex: 1; border-bottom: 1pt solid #000; height: 14pt; }
.how { font-size: 10.2pt; line-height: 1.25; margin: 4pt 0 2pt; }
.how b { font-weight: 700; }
.stack { flex: 1; display: flex; flex-direction: column; justify-content: space-between; padding: 2pt 0 3pt; }
.eb { padding: 0 0 0; }
.ebh { display: flex; align-items: baseline; gap: 9pt; border-bottom: .9pt solid #000; padding: 0 0 1.5pt; margin-bottom: 1pt; font-size: 9.6pt; white-space: nowrap; }
.ebh .en { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; background: #000; color: #fff; padding: 1pt 6pt 1.5pt; border-radius: 3pt; letter-spacing: .03em; }
.ebh .en.ak { background: ACCENT; }
.ebh .mt { font-family: 'Oswald'; font-weight: 700; font-size: 12pt; }
.ebh .sp { flex: 1; }
.ebh b { font-weight: 700; }
.ebh .sc2 { font-size: 10.5pt; }
.ebn { font-size: 9.2pt; line-height: 1.2; margin: 0; }
.ebn b { font-weight: 700; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 11pt 0 4pt; letter-spacing: .02em; }
.doc h2 .acc { color: ACCENT; }
.doc p, .doc li { font-size: 10.6pt; line-height: 1.32; margin: 0 0 4.5pt; }
.doc ul, .doc ol { margin: 0 0 4pt; padding-left: 16pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 8pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 9.8pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 3pt 6pt; text-align: left; vertical-align: top; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; }
.doc td.c, .doc th.c { text-align: center; }
.cols { display: flex; gap: 20pt; }
.cols > div { flex: 1; }
.small { font-size: 9.4pt !important; color: #333; }
.box { border: 1.3pt solid #000; border-radius: 6pt; padding: 6pt 9pt 3pt; margin: 4pt 0 6pt; }
.rl { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 10.5pt; margin: 7pt 0 1pt; letter-spacing: .03em; }
.exnote { font-size: 9.8pt; margin: 0 0 1pt; }
.page svg { flex-shrink: 0; }
.trk td { text-align: left; }
.ilist { margin: 0; padding-left: 14pt; }
.ilist li { font-size: 10pt; margin-bottom: 3pt; }
.tn p, .tn li { font-size: 9.4pt; line-height: 1.22; margin-bottom: 2.5pt; }
.tn h2 { margin-top: 8pt; font-size: 13pt; }
.tn table { font-size: 9.3pt; }
.tn td, .tn th { padding: 2pt 5pt; }
""".replace("ACCENT", ACCENT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}{SQ_CSS}</style></head><body>{"".join(pages)}</body></html>')


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"

# ------------------------------------------------------------------ page map
P_COVER, P_TEACH, P_SCORE, P_REF1, P_REF2 = 1, 2, 3, 4, 5
P_LEVEL0 = 6                       # each level: 2 script pages, 2 student pages, 2 key pages
TOTAL_LEVEL_PAGES = 6
P_TRACK = P_LEVEL0 + 3 * TOTAL_LEVEL_PAGES      # 24
P_TERMS = P_TRACK + 1                           # 25
TOTAL_PAGES = P_TERMS
PER_PAGE = 5


def level_index(level):
    return level - 4


def ex_range(level, half):
    a = level_index(level) * 10 + half * PER_PAGE + 1
    return a, a + PER_PAGE - 1


def p_script(level, half):
    return P_LEVEL0 + TOTAL_LEVEL_PAGES * level_index(level) + half


def p_student(level, half):
    return p_script(level, half) + 2


def p_key(level, half):
    return p_script(level, half) + 4


def half_of(num):
    return ((num - 1) % 10) // PER_PAGE


def level_of(num):
    return EXS[num - 1].level


def pages_of(kind, num):
    lv, h = level_of(num), half_of(num)
    return {"script": p_script, "student": p_student, "key": p_key}[kind](lv, h)


def prange(kind, level):
    a, b = (p_script, p_student, p_key)[("script", "student", "key").index(kind)](level, 0), (p_script, p_student, p_key)[("script", "student", "key").index(kind)](level, 1)
    return f"{a}{EN}{b}", a, b


def wm_div(on):
    return '<div class="wm">PREVIEW</div>' if on else ""


def top_block(sub, tag, tagline, ak=False):
    return (f'<div class="top"><div class="t">{TITLE} · Levels 4{EN}6<small>{sub}</small></div>'
            f'<div class="tag"><div class="lv{" ak" if ak else ""}">{tag}</div><div class="ln">{tagline}</div></div></div>')


def doc_head(h1, sub):
    return f'<div class="rule"><h1>{h1}</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">{sub}</div></div>'


def page_kind_name(kind):
    return {"script": "Teacher scripts", "student": "Student pages", "key": "Answer key"}[kind]


# ------------------------------------------------------------------ exercise pages
SCALE = 0.855         # script and key systems are drawn at 93 % so that five exercises fit a page


def head_svgs(e, mode):
    out = []
    for sy in e.systems:
        svg = system_svg(sy, mode, cls="ex")
        out.append(svg.replace(f'width="{SVG_W:.0f}pt" height="{sys_height(mode):.0f}pt"',
                               f'width="{SVG_W * SCALE:.1f}pt" height="{sys_height(mode) * SCALE:.1f}pt"', 1) if mode != "blank" else svg)
    return "".join(out)


def script_block(e):
    fl = listen_for(e.bars, e.meter)
    return (f'<div class="eb" data-ex="{e.num}" data-meter="{e.meter}" data-bars="{e.nbars}" data-bpm="{e.bpm}" data-plays="{e.plays}" data-lv="{e.level}">'
            f'<div class="ebh"><span class="en">Exercise {e.num}</span><span class="mt">{e.meter}</span><span>{e.nbars} bars</span>'
            f'<span>{bpm_text(e)}</span><span class="sp"></span><span>Count in: <b>{COUNT_IN[e.meter]}</b></span><span>Perform it <b>{e.plays}</b> times</span></div>'
            f'{head_svgs(e, "script")}'
            f'<p class="ebn"><b>Listen for:</b> {escape("; ".join(fl))}.</p></div>')


def student_block(e):
    svgs = "".join(system_svg(sy, "blank", cls="ex") for sy in e.systems)
    return (f'<div class="eb" data-ex="{e.num}" data-meter="{e.meter}" data-bars="{e.nbars}" data-points="{e.points}">'
            f'<div class="ebh"><span class="en">Exercise {e.num}</span><span class="mt">{e.meter}</span><span>{e.nbars} bars</span><span class="sp"></span>'
            f'<span class="sc2">Score ______ / <b>{e.points}</b></span></div>{svgs}</div>')


def key_block(e):
    fl = listen_for(e.bars, e.meter)
    return (f'<div class="eb" data-ex="{e.num}" data-meter="{e.meter}" data-bars="{e.nbars}" data-points="{e.points}">'
            f'<div class="ebh"><span class="en ak">Exercise {e.num}</span><span class="mt">{e.meter}</span><span>{e.nbars} bars</span>'
            f'<span class="sp"></span><span><b>{e.points}</b> points</span></div>'
            f'{head_svgs(e, "key")}'
            f'<p class="ebn"><b>In this answer:</b> {escape("; ".join(fl))}.</p></div>')


def exercise_page(kind, level, half, wm=False):
    a, b = ex_range(level, half)
    n_s, n_t, n_k = p_script(level, half), p_student(level, half), p_key(level, half)
    page = {"script": n_s, "student": n_t, "key": n_k}[kind]
    lg = LEVEL_GRADES[level]
    if kind == "key":
        top = top_block(f"Level {level} answer key · exercises {a}{EN}{b}", "ANSWER KEY", f"Level {level} · grades {lg}", ak=True)
    else:
        top = top_block(f"Level {level} {page_kind_name(kind).lower()} · exercises {a}{EN}{b}", f"LEVEL {level}", f"Grades {lg} · {LEVEL_NAME[level]}")
    refs = {"script": f"Student pages: page {n_t} · Answer key: page {n_k}", "student": f"Teacher scripts: page {n_s} · Answer key: page {n_k}",
            "key": f"Teacher scripts: page {n_s} · Student pages: page {n_t}"}[kind]
    blocks = "".join({"script": script_block, "student": student_block, "key": key_block}[kind](EXS[n - 1]) for n in range(a, b + 1))
    if kind == "script":
        how = ('<div class="how"><b>For the teacher only.</b> Read each rhythm from the notation as you perform it. Count in at the printed tempo, then clap, tap or play it on one pitch '
               'the number of times shown. Say and clap each printed count. [ Square brackets ] mark a rest: stay silent. ( Round brackets ) mark the held end of a tied note: do not clap it again.</div>')
    elif kind == "student":
        how = ('<div class="how"><b>Listen, clap it back, think it silently, then write.</b> Your teacher performs each rhythm. Write what you heard in the empty bars on the staff. '
               'Every bar must add up to the time signature. Ties go across the barline.</div>')
    else:
        how = ('<div class="how"><b>How to check.</b> Compare each bar, then clap your bars back from the notation. The counts under the notes are the counts the teacher says: '
               '[ ] is a rest and ( ) is the held end of a tied note.</div>')
    nd = ('<div class="nd"><span>Name</span><span class="ln"></span><span>Date</span><span class="ln" style="max-width:110pt"></span>'
          '<span>Class</span><span class="ln" style="max-width:90pt"></span></div>') if kind == "student" else ""
    return (f'<section class="page" data-kind="{kind}" data-page="{page}" data-lv="{level}" data-first="{a}" data-last="{b}">{wm_div(wm)}{top}{nd}{how}'
            f'<div class="stack">{blocks}</div>{foot(COPY, f"Page {page} · {refs}")}</section>')


# ------------------------------------------------------------------ teacher notes, scoring, references, tracker, terms
def level_feature_count(level, flag):
    return sum(1 for e in LEVEL_EXS[level] if flag in ex_flags(e.bars, e.meter))


def level_meters(level):
    ms = [m for m in ("2/4", "3/4", "4/4", "6/8") if any(e.meter == m for e in LEVEL_EXS[level])]
    return ", ".join(ms)


def level_nbars_text(level):
    n2 = sum(1 for e in LEVEL_EXS[level] if e.nbars == 2)
    n4 = sum(1 for e in LEVEL_EXS[level] if e.nbars == 4)
    return f"{n2} two-bar and {n4} four-bar"


def rest_levels_count(level, names):
    return sum(1 for e in LEVEL_EXS[level] if any(f"rest-{n}" in ex_flags(e.bars, e.meter) for n in names))


FEATURE_ROWS = [("Sixteenth notes", "sixteenth"), ("Syncopation (a note that starts off the beat and is held across the next beat)", "sync"),
                ("Ties across a barline", "tie"), ("Quarter or half rests", ("rest-quarter", "rest-half")), ("Eighth rests", "rest-eighth"),
                ("Sixteenth rests", "rest-sixteenth"), ("6/8", "6/8")]


def feat_count(level, flag):
    flags = flag if isinstance(flag, tuple) else (flag,)
    return sum(1 for e in LEVEL_EXS[level] if ex_flags(e.bars, e.meter) & set(flags))


def feature_table():
    rows = ""
    for label, flag in FEATURE_ROWS:
        key = flag if isinstance(flag, str) else "+".join(flag)
        rows += f'<tr data-feat="{key}"><td>{label}</td>' + "".join(
            f'<td class="c" data-lv="{k}">{feat_count(k, flag)}</td>' for k in LEVELS) + "</tr>"
    return (f'<table data-table="features"><tr><th>Exercises (out of 10 per level) that contain</th>'
            + "".join(f'<th class="c" style="width:48pt">Level {k}</th>' for k in LEVELS) + f'</tr>{rows}</table>')


def pref(kind, level):
    txt, a, b = prange(kind, level)
    return f'<span data-ref="{kind}" data-lv="{level}" data-a="{a}" data-b="{b}">{txt}</span>'


def teacher_page(wm=False):
    lvrows = ""
    for k in LEVELS:
        a, b = (k - 4) * 10 + 1, (k - 4) * 10 + 10
        lvrows += (f'<tr data-lv="{k}"><td><b>Level {k}</b></td><td>{LEVEL_GRADES[k]}</td><td>{LEVEL_NAME[k]}. Meters: {level_meters(k)}. {level_nbars_text(k)} exercises.</td>'
                   f'<td>{a}{EN}{b}</td><td>scripts {pref("script", k)}<br>students {pref("student", k)}<br>keys {pref("key", k)}</td></tr>')
    return (f'<section class="page doc tn" data-kind="teacher">{wm_div(wm)}{doc_head("Teacher Notes", f"{TITLE}, Levels 4{EN}6 · 30 exercises · grades {GRADES_TXT}")}'
            f'<p><b>What this is.</b> Thirty rhythm dictation exercises in three levels, the follow-on to Rhythm Dictation, Levels 1{EN}3 (a separate product; this one also works on its own for students who '
            f'can write quarter, eighth and half notes and rests). Students hear a rhythm, clap it back, think it silently and write it in notation. '
            f'Each exercise has a <b>teacher script</b>, a <b>student page</b> with blank bars and an <b>answer key</b>. No audio is included: you clap, tap or play every rhythm yourself.</p>'
            f'<h2>Running one exercise</h2><ol>'
            f'<li>Copy the student pages for your class. Keep the script pages and the answer keys. Look over the script before you teach it: you read the rhythm from its notation while you perform it.</li>'
            f'<li>Tell students the meter and the number of bars (both are printed on their page).</li>'
            f'<li>Count in aloud at the printed tempo, then perform the rhythm: 3 times for a two-bar exercise and 4 times for a four-bar exercise. Play 1: students listen. Play 2: students clap it back. '
            f'Play 3: students think it silently, tap the beat and start writing. Play 4 (four-bar exercises): students check their bars.</li>'
            f'<li>Students finish writing, then check with the answer key or swap with a partner. Score each bar 2, 1 or 0 (page {P_SCORE}).</li></ol>'
            f'<h2>Levels and pages</h2><table data-table="levels"><tr><th style="width:44pt">Level</th><th style="width:36pt">Grades</th><th>What it adds</th><th style="width:58pt">Exercises</th><th style="width:76pt">Pages</th></tr>{lvrows}</table>'
            f'<h2>What each level uses</h2>{feature_table()}'
            f'<p class="small">Counts are taken from the notation on the pages. Sixteenth notes are counted 1 e &amp; a and 6/8 is counted 1 la li 2 la li (see the reference pages, {P_REF1} and {P_REF2}). '
            f'A tied note is one sound; it appears in the script as a count in round brackets. Every tie crosses a barline, so there is only one correct way to write it.</p>'
            f'<h2>Standards</h2><p>The exercises support the Performing process of the National Core Arts Standards (reading and writing rhythmic notation). Please match them to your own curriculum. '
            f'No songs, lyrics or copyrighted characters are used.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TEACH}")}</section>')


def example_exercise():
    """The worked scoring example: the first four-bar Level 5 exercise whose tie joins bars 3 and 4."""
    for e in LEVEL_EXS[5]:
        if e.nbars == 4 and tie_bars(e.bars) == [3]:
            return e
    raise AssertionError("no scoring example exercise")


def score_page(wm=False):
    bands = ""
    for k in LEVELS:
        T = LEVEL_POINTS[k]
        sec, dev = math.ceil(0.9 * T), math.ceil(0.7 * T)
        bands += (f'<tr data-lv="{k}"><td><b>Level {k}</b></td><td class="c tb">{LEVEL_BARS_TOTAL[k]}</td><td class="c tp">{T}</td>'
                  f'<td>{sec} to {T}</td><td>{dev} to {sec - 1}</td><td>0 to {dev - 1}</td></tr>')
    ex = example_exercise()
    return (f'<section class="page doc" data-kind="score">{wm_div(wm)}{doc_head("Scoring and Assessment", "Score every bar, then add up the exercise")}'
            f'<p>Score each <b>bar</b> separately, so a student who writes one bar wrongly still earns credit for the others. Every bar is worth 2 points. '
            f'An exercise is worth 2 points for each of its bars: 4 points for two bars and 8 points for four bars.</p>'
            f'<table><tr><th style="width:44pt">Points</th><th>What the bar looks like</th></tr>'
            f'<tr><td><b>2</b></td><td>Exactly right. Every note and rest value is correct and in the right order, beams and ties are correct, and the bar adds up to the time signature.</td></tr>'
            f'<tr><td><b>1</b></td><td>Almost. The bar adds up to the time signature but one note or rest value is wrong, or the rhythm is right but has one notation slip such as a missing beam or a missing tie.</td></tr>'
            f'<tr><td><b>0</b></td><td>The bar does not add up to the time signature, or it is blank.</td></tr></table>'
            f'<h2>Totals for each level</h2>'
            f'<table class="bands" data-table="bands"><tr><th style="width:52pt">Level</th><th class="c" style="width:40pt">Bars</th><th class="c" style="width:46pt">Points</th><th>Secure (90% or more)</th><th>Developing (70% to 89%)</th><th>Needs another pass</th></tr>{bands}</table>'
            f'<p class="small">All 30 exercises together are worth <span class="tt">{TOTAL_POINTS}</span> points. Students record their points on the progress tracker (page {P_TRACK}).</p>'
            f'<h2>How to assess quickly</h2><ul>'
            f'<li><b>Check the sum first.</b> Have students count each bar aloud against the time signature. A bar that does not add up scores 0 and is easy to spot.</li>'
            f'<li><b>Then check the pattern.</b> Compare the bar with the answer key beat by beat. Look first at the rests, then at the ties and held notes, then at the beams.</li>'
            f'<li><b>Name the error.</b> Write one word beside a lost point: <i>sum</i>, <i>rest</i>, <i>value</i>, <i>beam</i> or <i>tie</i>. Students fix the bar and clap it back for full credit.</li>'
            f'<li><b>Peer check.</b> Partners swap papers, clap each other\'s bars from the notation and mark them with the answer key before you collect the pages.</li></ul>'
            f'<h2>Example</h2><p>A student writes Exercise {ex.num} (four bars, {ex.points} points). Bars 1, 2 and 4 are exactly right and earn 6 points. In bar 3 the student writes the right note values '
            f'but leaves out the tie into bar 4, so bar 3 earns 1 point. The exercise score is {ex.points - 1} out of {ex.points}.</p>'
            f'<h2>Where to look in the key</h2><p>Each answer key shows the notation with the counts under it. Level 4 keys are on pages {pref("key", 4)}, '
            f'Level 5 keys on pages {pref("key", 5)} and Level 6 keys on pages {pref("key", 6)}.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_SCORE}")}</section>')


def demo_sys(uid, meter, bars_src, last=True):
    """A reference-page system built from bar strings, drawn in key mode like the answer keys."""
    ms, tied = [], False
    for b in bars_src:
        toks, _ = make_measure(meter, b, tied)
        tied = toks[-1].tie_next
        ms.append(toks)
    assert not tied or not last
    return Sys(0, 0, [meter] * len(ms), ms, last=last, uid=uid)


def ref_svg(sy, w=SVG_W * 0.92):
    return system_svg(sy, "key", cls="rf").replace(f'width="{SVG_W:.0f}pt" height="{sys_height("key"):.0f}pt"', f'width="{w:.1f}pt" height="{sys_height("key") * w / SVG_W:.1f}pt"', 1)


def where_text(t, meter):
    G = group_u(meter)
    return f"beat {t.start // G + 1}" if t.start % G == 0 else f"the {t.count} of {t.start // G + 1}"


def rest_caption_of(bars, meter, rest_word):
    parts = []
    for bi, toks in enumerate(bars):
        rs = [where_text(t, meter) for t in toks if t.rest]
        parts.append(f"Bar {bi + 1}: " + (f"{rest_word} on " + " and ".join(rs) if rs else "no rests"))
    return ". ".join(parts) + "."


def rest_caption(sy):
    kinds = {t.kind for ms in sy.measures for t in ms if t.rest}
    assert len(kinds) == 1
    k = kinds.pop()
    return rest_caption_of(sy.measures, sy.meters[0], ("an " if k == "eighth" else "a ") + k + " rest")


def ref1_page(wm=False):
    s1 = demo_sys("R1.1", "4/4", ["s s s s/e s s/s s e/s e s", "e. s/e e/q/q"], last=True)
    s2 = demo_sys("R1.2", "4/4", ["e q e/q/q", "q/e q e/q"], last=True)
    s3 = demo_sys("R1.3", "4/4", ["q/e er/er e/q", "e er/q/er e/q"], last=True)
    return (f'<section class="page doc" data-kind="ref" data-page="{P_REF1}">{wm_div(wm)}{doc_head("Reference: Sixteenths, Syncopation, Eighth Rests", "Keep this page nearby while you write")}'
            f'<h2>Sixteenth notes <span class="acc">·</span> <span style="font-family:Oswald;font-weight:300;text-transform:none;font-size:11pt">four sixteenths fill one beat</span></h2>'
            f'<table data-table="ref1"><tr><th>Pattern (each fills one beat)</th><th style="width:90pt">Say it</th></tr>'
            f'<tr><td><b>Four sixteenth notes</b>, joined by two beams</td><td>1 e &amp; a</td></tr>'
            f'<tr><td><b>Eighth note, then two sixteenth notes</b></td><td>1 &amp; a</td></tr>'
            f'<tr><td><b>Two sixteenth notes, then an eighth note</b></td><td>1 e &amp;</td></tr>'
            f'<tr><td><b>Sixteenth, eighth, sixteenth</b></td><td>1 e a</td></tr>'
            f'<tr><td><b>Dotted eighth, then a sixteenth</b></td><td>1 a</td></tr></table>'
            f'<div class="exnote">Bar 1 shows the first four patterns, one in each beat. Bar 2 starts with the dotted eighth and sixteenth.</div>{ref_svg(s1)}'
            f'<h2>Syncopation <span class="acc">·</span> <span style="font-family:Oswald;font-weight:300;text-transform:none;font-size:11pt">a note that starts off the beat and is held across the next beat</span></h2>'
            f'<ul><li>The usual pattern is <b>eighth, quarter, eighth</b>. The quarter note starts on the &amp; of the beat and is still sounding when the next beat arrives.</li>'
            f'<li>Write the quarter note between the two eighth notes. Count 1 &amp; 2 &amp;: clap on the 1, on the first &amp; and on the last &amp;, and hold the quarter note through the 2. The counts printed under the notes show only where notes start.</li></ul>'
            f'<div class="exnote">Eighth, quarter, eighth takes two beats: in bar 1 it starts on beat 1, in bar 2 it starts on beat 2.</div>{ref_svg(s2)}'
            f'<h2>Eighth rests <span class="acc">·</span> <span style="font-family:Oswald;font-weight:300;text-transform:none;font-size:11pt">half a beat of silence</span></h2>'
            f'<ul><li>Count a rest like a note: it keeps its place in the beat. Nothing is played on a count in [ square brackets ] in the scripts and keys.</li></ul>'
            f'<div class="exnote">{rest_caption(s3)}</div>{ref_svg(s3)}'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_REF1}")}</section>')


def ref2_page(wm=False):
    t1 = demo_sys("R2.1", "4/4", ["q/q/q/q~", "q/e q e/q"], last=True)
    t2 = demo_sys("R2.2", "4/4", ["e s sr/q/sr s s s/q", "s sr e/e e/s s s sr/q"], last=True)
    t3 = demo_sys("R2.3", "6/8", ["q./e e e", "q e/e q"], last=True)
    t4 = demo_sys("R2.4", "6/8", ["s s e e/q.", "e. s e/e e e"], last=True)
    return (f'<section class="page doc" data-kind="ref" data-page="{P_REF2}">{wm_div(wm)}{doc_head("Reference: Ties, Sixteenth Rests, 6/8", "Keep this page nearby while you write")}'
            f'<h2>Ties <span class="acc">·</span> <span style="font-family:Oswald;font-weight:300;text-transform:none;font-size:11pt">two notes joined into one sound</span></h2>'
            f'<ul><li>A tie is a curved line between two notes on the same pitch. Play the first note and hold it for both values.</li>'
            f'<li>When a held note crosses a barline, write it as two notes joined by a tie. In the scripts and keys the count of the second note is in ( round brackets ): you say it, but you do not clap it again.</li></ul>'
            f'<div class="exnote">Bar 1 ends with a quarter note tied to the first note of bar 2. It sounds like one note lasting two beats.</div>{ref_svg(t1)}'
            f'<h2>Sixteenth rests <span class="acc">·</span> <span style="font-family:Oswald;font-weight:300;text-transform:none;font-size:11pt">a quarter of a beat of silence</span></h2>'
            f'<ul><li>A sixteenth rest has two flags. It stands in for one of the four sixteenths of a beat, so count it (e, &amp; or a) and stay silent.</li></ul>'
            f'<div class="exnote">{rest_caption(t2)}</div>{ref_svg(t2)}'
            f'<h2>6/8 <span class="acc">·</span> <span style="font-family:Oswald;font-weight:300;text-transform:none;font-size:11pt">two pulses in every bar</span></h2>'
            f'<ul><li>Each pulse is a dotted quarter note or three eighth notes, beamed in a group of three. Count every bar 1 la li 2 la li.</li>'
            f'<li>A sixteenth note is half of an eighth note, so a pulse can hold a pair of sixteenths and an eighth. The count for a sixteenth between two eighth positions is &amp;.</li></ul>'
            f'<div class="exnote">6/8 with a dotted quarter note, three eighth notes, a quarter and an eighth, and an eighth and a quarter.</div>{ref_svg(t3)}'
            f'<div class="exnote" style="margin-top:3pt">6/8 with sixteenth notes: two sixteenths and two eighths; a dotted eighth, a sixteenth and an eighth.</div>{ref_svg(t4)}'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_REF2}")}</section>')


I_CAN = {4: ["write four sixteenth notes in one beat", "write an eighth and two sixteenths, and two sixteenths and an eighth", "write quarter rests and half rests",
             "make every bar add up in 2/4, 3/4 and 4/4", "clap my answer back and check it"],
         5: ["write eighth, quarter, eighth syncopation", "write a tie across a barline", "write eighth rests",
             "write a dotted quarter and an eighth, or a dotted eighth and a sixteenth", "keep four bars in my head"],
         6: ["write 6/8 in two pulses with eighths in groups of three", "write sixteenth notes and sixteenth rests", "write ties in 4/4, 3/4 and 6/8",
             "write syncopation and sixteenths in the same bar", "find and fix my own mistakes"]}


def track_page(wm=False):
    tabs = ""
    for k in LEVELS:
        rows = "".join(f'<tr data-ex="{e.num}"><td>{e.num}</td><td>{e.meter}</td><td>____ / <span class="mx">{e.points}</span></td></tr>' for e in LEVEL_EXS[k])
        tabs += (f'<div style="flex:1"><table class="trk" data-lv="{k}"><tr><th colspan="3">Level {k} · grades {LEVEL_GRADES[k]}</th></tr>'
                 f'<tr><th style="width:30pt">No.</th><th style="width:34pt">Meter</th><th>Points</th></tr>{rows}'
                 f'<tr><td colspan="2"><b>Total</b></td><td>____ / <b class="lt">{LEVEL_POINTS[k]}</b></td></tr></table></div>')
    ican = "".join(f'<div class="box" style="flex:1"><div class="rl" style="margin-top:0">Level {k}: I can</div><ul class="ilist">{"".join(f"<li>{t}</li>" for t in I_CAN[k])}</ul></div>' for k in LEVELS)
    return (f'<section class="page doc" data-kind="track">{wm_div(wm)}{doc_head("Progress Tracker", "Record your points after each exercise and check off what you can do")}'
            f'<div class="nd" style="margin:0 0 8pt"><span>Name</span><span class="ln"></span><span>Class</span><span class="ln" style="max-width:120pt"></span></div>'
            f'<div style="display:flex;gap:12pt">{tabs}</div>'
            f'<p class="small" style="margin-top:6pt">Each bar is worth 2 points (see page {P_SCORE}). All 30 exercises together are worth <span class="tt">{TOTAL_POINTS}</span> points.</p>'
            f'<h2>Self-assessment</h2><div class="cols" style="margin-top:2pt">{ican}</div>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TRACK}")}</section>')


def terms_page(wm=False):
    return (f'<section class="page doc" data-kind="terms">{wm_div(wm)}{doc_head("Terms of Use", "Thank you for your purchase!")}'
            f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use this resource with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Use the pages with your own students when you have a substitute teacher.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public website, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. If something looks wrong, let me know there and I will fix it.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>The rhythms, scripts, student pages and answer keys are original work, {BRAND} by {STORE}.</li>'
            f'<li>The notation, charts and text are drawn in code.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<h2>Printing tips</h2><ul><li>Print the student pages single-sided in black and white. The staff lines and barlines print clearly without color.</li>'
            f'<li>Keep the teacher scripts and answer keys for yourself. Copy only the student pages and the progress tracker for your class, so students never see the answers.</li></ul>'
            f'<h2>What is in this file ({TOTAL_PAGES} pages)</h2><p>Page 1 cover, page {P_TEACH} teacher notes, page {P_SCORE} scoring and assessment, pages {P_REF1}{EN}{P_REF2} reference pages, '
            f'pages {P_LEVEL0}{EN}{P_TRACK - 1} the teacher scripts, student pages and answer keys for Levels 4, 5 and 6, '
            f'page {P_TRACK} progress tracker and page {P_TERMS} these terms.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TERMS}")}</section>')


def full_pages(mock_src):
    pages = [cover_page(mock_src), teacher_page(), score_page(), ref1_page(), ref2_page()]
    for lv in LEVELS:
        for kind in ("script", "student", "key"):
            for h in (0, 1):
                pages.append(exercise_page(kind, lv, h))
    pages += [track_page(), terms_page()]
    assert len(pages) == TOTAL_PAGES, len(pages)
    return pages


# preview PDF: reference page, a Level 4 script page, a Level 5 student page, a Level 6 answer key page
PREVIEW_PICKS = [("ref2", None), ("script", (4, 0)), ("student", (5, 0)), ("key", (6, 0))]
SHOT_LIST = [("script", (4, 0)), ("script", (5, 0)), ("script", (6, 0)), ("student", (5, 0)), ("key", (5, 0)), ("ref2", None)]    # watermarked pages the squares use
MOCK = ("script", (6, 0))
PAGE_FOR_SHOT = lambda kind, arg, wm: (ref2_page(wm) if kind == "ref2" else exercise_page(kind, arg[0], arg[1], wm))


def preview_pages():
    return [PAGE_FOR_SHOT(k, a, True) for k, a in PREVIEW_PICKS]


# ------------------------------------------------------------------ square images (cover + previews)
SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 30px; padding-left: .32em; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: 1; white-space: nowrap; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; white-space: nowrap; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; height: 84px; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .08em; font-size: 38px; line-height: 84px; white-space: nowrap; }
.sq .band em { font-style: normal; color: LIGHT; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; }
.shot img { display: block; width: 100%; height: auto; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 24px; text-align: center; margin-top: 20px; line-height: 1.1; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 19px; margin-top: 2px; }
.lvrow { box-sizing: border-box; border: 3px solid #000; border-radius: 12px; width: 920px; height: 208px; display: flex; align-items: center; gap: 24px; padding: 0 22px; background: #fff; }
.lvrow .badge { background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; text-align: center; border-radius: 10px; width: 150px; padding: 8px 0 10px; line-height: 1; flex: none; }
.lvrow .badge b { display: block; font-size: 56px; }
.lvrow .badge span { display: block; font-size: 24px; font-weight: 500; margin-top: 4px; }
.lvrow .txt { width: 290px; flex: none; font-family: 'Source Sans 3'; font-size: 21px; line-height: 1.22; }
.lvrow .txt b { font-family: 'Oswald'; font-weight: 700; font-size: 25px; text-transform: uppercase; display: block; margin-bottom: 4px; line-height: 1.05; }
.lvrow .stf { flex: none; width: 380px; }
.cover .blk { position: absolute; left: 40px; top: 64px; width: 920px; height: 440px; background: ACCENT; border-radius: 18px; }
.cover .t1 { position: absolute; left: 34px; top: 20px; font-family: 'Oswald'; font-weight: 700; font-size: 124px; line-height: 1; color: #fff; letter-spacing: .01em; white-space: nowrap; }
.cover .t2 { position: absolute; left: 34px; top: 156px; font-family: 'Oswald'; font-weight: 700; font-size: 124px; line-height: 1; color: #fff; letter-spacing: .01em; white-space: nowrap; }
.cover .lvl { position: absolute; left: 34px; top: 296px; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 58px; padding: 6px 24px 8px; border-radius: 10px; line-height: 1; white-space: nowrap; letter-spacing: .03em; }
.cover .rt { position: absolute; left: 34px; top: 384px; font-family: 'Oswald'; font-weight: 300; font-size: 29px; color: #fff; white-space: nowrap; line-height: 1; }
.cover .mock { position: absolute; right: 38px; top: 38px; width: 218px; height: auto; transform: rotate(4deg); border: 2px solid #000; box-shadow: 6px 6px 0 #000; background: #fff; }
.cover .card { position: absolute; left: 40px; top: 518px; width: 920px; height: 238px; border: 3px solid #000; border-radius: 14px; background: #fff; box-sizing: border-box; }
.cover .card .ch { position: absolute; left: 22px; top: 14px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30px; letter-spacing: .04em; white-space: nowrap; line-height: 1; }
.cover .card .ch em { font-style: normal; color: ACCENT; }
.cover .card .chip { position: absolute; left: 22px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 20px; background: #000; color: #fff; padding: 3px 12px 4px; border-radius: 5px; white-space: nowrap; line-height: 1; }
.cover .card .chip.ak { background: ACCENT; }
.cover .card .sv { position: absolute; left: 216px; }
.cover .rib { position: absolute; top: 770px; font-family: 'Oswald'; font-weight: 700; font-size: 38px; line-height: 1; padding: 9px 22px 11px; border-radius: 8px; white-space: nowrap; letter-spacing: .03em; }
.cover .series { position: absolute; left: 40px; top: 850px; width: 920px; height: 38px; border: 2px solid #000; border-radius: 8px; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 21px; letter-spacing: .14em; line-height: 34px; text-transform: uppercase; white-space: nowrap; }
""".replace("ACCENT", ACCENT).replace("LIGHT", LIGHT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'*{{box-sizing:border-box}}html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{body}</body></html>')


COVER_EX = 28      # exercise 28: sixteenths, a sixteenth rest, a tie and syncopation in its first two bars


def scaled(svg, px, w=SVG_W):
    m = re.match(r"<svg ", svg)
    svg = re.sub(r'width="[\d.]+pt" height="([\d.]+)pt"', lambda mm: f'width="{px}px" height="{float(mm.group(1)) * px / w:.1f}px"', svg, count=1)
    return svg


def cover_body(mock_src):
    e = EXS[COVER_EX - 1]
    sy = e.systems[0]
    key = scaled(system_svg(sy, "key", cls="cvx"), 680)
    blank = scaled(system_svg(sy, "blank", cls="cvx"), 680)
    return (f'<div class="sq cover">'
            f'<div class="store chk" style="position:absolute;top:18px;left:0;right:0;margin:0 auto;width:max-content">{BRAND}</div>'
            f'<div class="blk chk" data-edge="1"><div class="t1 chk">RHYTHM</div><div class="t2 chk">DICTATION</div>'
            f'<div class="lvl chk">LEVELS 4{EN}6</div>'
            f'<div class="rt chk">Sixteenths · Syncopation · Ties · 6/8</div>'
            f'<img class="mock chk" src="{mock_src}"></div>'
            f'<div class="card chk" data-edge="1"><div class="ch chk">Hear it <em>·</em> Clap it <em>·</em> Write it</div>'
            f'<div class="chip chk" style="top:82px">Student page</div><div class="sv chk" style="top:60px">{blank}</div>'
            f'<div class="chip ak chk" style="top:170px">Answer key</div><div class="sv chk" style="top:146px">{key}</div></div>'
            f'<div class="rib chk" style="left:40px;background:#000;color:#fff">30 EXERCISES</div>'
            f'<div class="rib chk" style="right:40px;background:{ACCENT};color:#fff">SCRIPTS + ANSWER KEYS</div>'
            f'<div class="series chk" data-edge="1">{BRAND} · Rhythm Dictation Series</div>'
            f'<div class="band chk" data-edge="1">GRADES {GRADES_TXT} <em>\u00b7</em> 3 LEVELS <em>\u00b7</em> {TOTAL_PAGES} PAGES</div></div>')


def cover_page(mock_src):
    return (f'<section class="page" data-kind="cover" style="padding:0"><div style="position:absolute;left:50%;top:50%;width:1000px;height:1000px;'
            f'margin:-500px 0 0 -500px;transform:scale(.8)">{cover_body(mock_src)}</div></section>')


def cover_square(mock_src):
    return sq_doc(cover_body(mock_src))


def shot(src, width, label="", sub=""):
    lab = f'<div class="lbl chk">{label}{f"<span>{sub}</span>" if sub else ""}</div>' if label else ""
    return f'<div style="width:{width}px"><div class="shot chk"><img src="{src}"></div>{lab}</div>'


def preview_square_1(img):
    labs = [(f"Level {k}", f"Grades {LEVEL_GRADES[k]}") for k in LEVELS]
    shots = "".join(shot(img[i], 272, labs[i][0], labs[i][1]) for i in range(3))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:70px;margin-top:22px">Three levels of dictation</div>'
        f'<div class="sub chk" style="font-size:30px;margin-top:10px">Teacher script pages: the rhythm, the counts, the tempo</div>'
        f'<div style="display:flex;gap:48px;margin-top:32px">{shots}</div>'
        f'<div class="band chk" data-edge="1">10 exercises a level <em>\u00b7</em> 30 in all</div></div>')


def preview_square_2(img):
    labs = [("Teacher script", "you perform it"), ("Student page", "blank bars to write in"), ("Answer key", "counts under every note")]
    shots = "".join(shot(img[i], 272, labs[i][0], labs[i][1]) for i in range(3))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:70px;margin-top:22px">Script, page and key</div>'
        f'<div class="sub chk" style="font-size:30px;margin-top:10px">Five exercises on each page, in the same order on all three</div>'
        f'<div style="display:flex;gap:48px;margin-top:32px">{shots}</div>'
        f'<div class="band chk" data-edge="1">Scoring page <em>\u00b7</em> reference pages <em>\u00b7</em> tracker</div></div>')


def level_card(k):
    e = LEVEL_EXS[k][0]
    svg = scaled(system_svg(e.systems[0], "key", cls="mini"), 380)
    if k == 4:
        l1 = f"Sixteenth notes in {feat_count(4, 'sixteenth')} of 10 exercises"
        l2 = f"Quarter or half rests in {feat_count(4, ('rest-quarter', 'rest-half'))}"
    elif k == 5:
        l1 = f"Syncopation in {feat_count(5, 'sync')} of 10 exercises"
        l2 = f"Ties across a barline in {feat_count(5, 'tie')}"
    else:
        l1 = f"6/8 in {feat_count(6, '6/8')} of 10 exercises"
        l2 = f"Sixteenth rests in {feat_count(6, 'rest-sixteenth')}"
    return (f'<div class="lvrow chk"><div class="badge chk"><b>{k}</b><span>LEVEL</span></div>'
            f'<div class="txt chk"><b>{escape(LEVEL_NAME[k])}</b>Grades {LEVEL_GRADES[k]}<br>{l1}<br>{l2}</div>'
            f'<div class="stf chk">{svg}</div></div>')


def preview_square_3():
    cards = "".join(level_card(k) for k in LEVELS)
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:62px;margin-top:20px">What each level adds</div>'
        f'<div class="sub chk" style="font-size:28px;margin-top:14px">First two bars of the first exercise in each level</div>'
        f'<div style="display:flex;flex-direction:column;gap:14px;margin-top:20px">{cards}</div>'
        f'<div class="band chk" data-edge="1">Grades {GRADES_TXT} <em>\u00b7</em> {TOTAL_PAGES} pages <em>\u00b7</em> keys included</div></div>')


# ------------------------------------------------------------------ render
def node_env():
    env = dict(os.environ)
    if not env.get("NODE_PATH"):
        env["NODE_PATH"] = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    return env


def render(jobs):
    path = os.path.join(BUILD, "jobs.json")
    with open(path, "w") as f:
        json.dump(jobs, f)
    subprocess.run(["node", RENDER_JS, path], check=True, env=node_env())


def write(name, text):
    p = os.path.join(BUILD, name)
    with open(p, "w") as f:
        f.write(text)
    return p


def listing_text():
    c = feat_count
    l4_s, l4_r = c(4, "sixteenth"), c(4, ("rest-quarter", "rest-half"))
    l5_y, l5_t, l5_e, l5_d = c(5, "sync"), c(5, "tie"), c(5, "rest-eighth"), c(5, "dotted")
    l6_8, l6_sr, l6_t, l6_y = c(6, "6/8"), c(6, "rest-sixteenth"), c(6, "tie"), c(6, "sync")
    n2 = {k: sum(1 for e in LEVEL_EXS[k] if e.nbars == 2) for k in LEVELS}
    desc = f"""Ready to take rhythm dictation past quarter and eighth notes? Rhythm Dictation, Levels 4-6 gives you 30 exercises for grades 4-9: a teacher script, a student page with blank bars and an answer key for every exercise, in three levels of ten. You perform each rhythm yourself from the printed script (no audio is included). Students clap it back, hear it silently in their heads and write it down in notation. It is the follow-on to Rhythm Dictation, Levels 1-3, and it also works on its own for students who can already write quarter, eighth and half notes and rests.

THE THREE LEVELS
Level 4 (grades 4-6): sixteenth notes in {l4_s} of 10 exercises, quarter or half rests in {l4_r} of 10 exercises, in 2/4, 3/4 and 4/4.
Level 5 (grades 5-8): syncopation in {l5_y} of 10 exercises, ties across a barline in {l5_t} of 10 exercises, eighth rests in {l5_e} of 10 exercises, dotted rhythms in {l5_d} of 10 exercises.
Level 6 (grades 6-9): 6/8 in {l6_8} of 10 exercises, sixteenth rests in {l6_sr} of 10 exercises, ties in {l6_t} of 10 exercises, syncopation in {l6_y} of 10 exercises, with sixteenth notes in 4/4, 3/4 and 6/8.
Exercise lengths: Level 4 has {n2[4]} two-bar and {10 - n2[4]} four-bar exercises, Level 5 has {n2[5]} two-bar and {10 - n2[5]} four-bar exercises, and Level 6 has {n2[6]} two-bar and {10 - n2[6]} four-bar exercises.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
• Cover (1 page)
• Teacher notes: the steps for running an exercise, levels and page numbers, what each level uses (1 page)
• Scoring and assessment: 2-1-0 points for every bar and totals for each level (1 page)
• Two reference pages: sixteenths, syncopation and eighth rests; ties, sixteenth rests and 6/8 (2 pages)
• 30 teacher scripts, the rhythm in notation with the counts, tempo, count-in and number of performances (6 pages)
• 30 student pages with blank bars, the time signature already printed (6 pages)
• 30 answer keys (6 pages)
• Progress tracker with a self-assessment checklist (1 page)
• Terms of use and credits (1 page)
Total: {TOTAL_PAGES} pages, 30 exercises.

HOW IT WORKS
1. Copy the student pages and keep the script pages and answer keys for yourself.
2. Count in at the printed tempo and perform the rhythm from the script, 3 times for a two-bar exercise and 4 times for a four-bar exercise: clap, tap or play it on one pitch.
3. Students clap it back, think it silently and write it in the blank bars. Every bar must add up to the time signature.
4. Check with the answer key and score each bar 2, 1 or 0.
You read each rhythm from the script page as you perform it, so look it over before you teach it.

GOOD TO KNOW
• The counts are 1 e & a for 2/4, 3/4 and 4/4 and 1 la li 2 la li for 6/8; both are explained on the reference pages.
• Every tie crosses a barline, so each rhythm has one correct way to write it.
• Rhythms are on a one-line staff, so students focus on rhythm and not on pitch.
• Prints in black and white. No songs, lyrics or copyrighted characters.

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this resource.
Follow the Hudson Beat store for new music resources every week.
"""
    up = f"""# UPLOAD: {LISTING_TITLE} (TpT 185)

These fields follow the order of TpT's "Add a resource" form. Evergreen item: list any time. Follow-on to the live item 062 (Rhythm Dictation, Levels 1-3).

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL_PAGES} pages, US Letter.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages (reference page {P_REF2}, Level 4 teacher scripts page {p_script(4, 0)}, Level 5 student page {p_student(5, 0)}, Level 6 answer key page {p_key(6, 0)}).

## 1. Title

```
{LISTING_TITLE}
```
({len(LISTING_TITLE)} characters; the limit is 80.) Plain search words first, no seasonal words.

## 2. Description

```
{desc}```

## 3. Grades

TpT allows only 4 grade levels, so the form gets 4th, 5th, 6th and 7th. They sit in the middle of the 4-9 range and cover all three levels (Level 4 grades 4-6, Level 5 grades 5-8, Level 6 grades 6-9). The listing title and description say grades 4-9.

## 4. Subjects and tags

- Subjects: {", ".join(SUBJECTS)}
- Tags: {", ".join(TAGS)}

## 5. Page count by section (totals {TOTAL_PAGES})

- Cover: 1
- Teacher notes: 1
- Scoring and assessment: 1
- Reference pages: 2
- Level 4 teacher scripts, exercises 1-10: 2 (pages {prange("script", 4)[0].replace(EN, "-")})
- Level 4 student pages: 2 (pages {prange("student", 4)[0].replace(EN, "-")})
- Level 4 answer keys: 2 (pages {prange("key", 4)[0].replace(EN, "-")})
- Level 5 teacher scripts, exercises 11-20: 2 (pages {prange("script", 5)[0].replace(EN, "-")})
- Level 5 student pages: 2 (pages {prange("student", 5)[0].replace(EN, "-")})
- Level 5 answer keys: 2 (pages {prange("key", 5)[0].replace(EN, "-")})
- Level 6 teacher scripts, exercises 21-30: 2 (pages {prange("script", 6)[0].replace(EN, "-")})
- Level 6 student pages: 2 (pages {prange("student", 6)[0].replace(EN, "-")})
- Level 6 answer keys: 2 (pages {prange("key", 6)[0].replace(EN, "-")})
- Progress tracker: 1
- Terms of use and credits: 1
- Total: {TOTAL_PAGES}

## 6. Standards

None cited by code. The teacher notes name the Performing process of the National Core Arts Standards in general terms and ask teachers to match it to their own curriculum.

## 7. Price

**${PRICE}** (paid; {TOTAL_PAGES}-page classroom single, owner range $4.50-6.50).

## 8. Preview

Paid. Preview PDF: reference page {P_REF2} (ties, sixteenth rests, 6/8), Level 4 teacher scripts (page {p_script(4, 0)}), Level 5 student page (page {p_student(5, 0)}) and a Level 6 answer key (page {p_key(6, 0)}), all watermarked.

## 9. Before you click publish

- Evergreen: no season check needed.
- Art: all notation, charts and covers are drawn in code (no pictures of instruments or people).
- Open owner question: logo beside HUDSON BEAT (see tpt/STYLE.md).
"""
    tj = {"price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
          "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS, "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
          "files": {"product": os.path.basename(PDF), "preview": os.path.basename(PREVIEW_PDF), "thumb1": "cover.png",
                    "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"}}
    return up, tj


def build():
    os.makedirs(BUILD, exist_ok=True)
    problems = verify_data()
    if problems:
        print("\n".join(problems))
        sys.exit("data check failed; not rendering")
    shots_html = [PAGE_FOR_SHOT(k, a, True) for k, a in SHOT_LIST] + [PAGE_FOR_SHOT(MOCK[0], MOCK[1], False)]
    prev = write("preview.html", html_doc(preview_pages(), "Preview"))
    shots = write("shots.html", html_doc(shots_html, "shots"))
    render([{"html": prev, "pdf": PREVIEW_PDF}, {"html": shots, "pdf": os.path.join(BUILD, "shots.pdf")}])
    names = []
    for n in range(len(shots_html)):
        subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(n + 1), "-l", str(n + 1), "-singlefile", os.path.join(BUILD, "shots.pdf"),
                        os.path.join(BUILD, f"sh{n + 1}")], check=True)
        names.append(f"sh{n + 1}.png")
    full = write("resource.html", html_doc(full_pages(names[-1]), TITLE))
    render([{"html": full, "pdf": PDF}])
    sq = [write("cover.html", cover_square(names[-1])), write("p1.html", preview_square_1(names[0:3])),
          write("p2.html", preview_square_2([names[1], names[3], names[4]])), write("p3.html", preview_square_3())]
    outs = [COVER_PNG] + PREVIEW_PNGS
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, outs)])
    up, tj = listing_text()
    with open(UPLOAD, "w") as f:
        f.write(up)
    with open(TPT_JSON, "w") as f:
        json.dump(tj, f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")


# ------------------------------------------------------------------ checks
_BRAV = TTFont(os.path.join(FONTS, "bravura.woff2"))
_CMAP, _GS = _BRAV.getBestCmap(), _BRAV.getGlyphSet()
_UPM = _BRAV["head"].unitsPerEm
_BOUNDS = {}


def glyph_bounds(cp):
    if cp not in _BOUNDS:
        bp = BoundsPen(_GS)
        _GS[_CMAP[cp]].draw(bp)
        _BOUNDS[cp] = bp.bounds
    return _BOUNDS[cp]


def gbox(cp, x, y, size):
    x0, y0, x1, y1 = glyph_bounds(cp)
    k = size / _UPM
    return (x + x0 * k, y - y1 * k, x + x1 * k, y - y0 * k)


def _adv(fontfile, chars):
    f = TTFont(os.path.join(FONTS, fontfile))
    cm, hm, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    return {ch: hm[cm[ord(ch)]][0] / upm for ch in chars}


LAB_ADV = _adv("oswald-latin-700-normal.woff2", "0123456789&elai()[]")
CAP = 0.81


def label_box(txt, cx, base, fs):
    w = sum(LAB_ADV[ch] for ch in txt) * fs
    return (cx - w / 2, base - CAP * fs, cx + w / 2, base + 0.04 * fs)


def verify_data():
    """Checks on the in-memory data: bar sums, counts (second method), ties, level content, layout."""
    errs = []
    for e in EXS:
        if e.meter not in {4: ("2/4", "3/4", "4/4"), 5: ("2/4", "3/4", "4/4"), 6: ("2/4", "3/4", "4/4", "6/8")}[e.level]:
            errs.append(f"{e.num}: meter")
        for bi, toks in enumerate(e.bars):
            pos = Fr(0)
            for ti, t in enumerate(toks):
                d = WHOLE[t.kind] * (Fr(3, 2) if t.dot else 1)
                if t.dot and t.kind in ("sixteenth", "eighth") and t.rest:
                    errs.append(f"{e.num}: dotted {t.kind} rest")
                if t.dur != d * 16 or t.start != pos * 16:
                    errs.append(f"{e.num} b{bi + 1} t{ti + 1}: duration or start")
                if t.count != expected_count(e.meter, pos):
                    errs.append(f"{e.num} b{bi + 1} t{ti + 1}: count {t.count!r} expected {expected_count(e.meter, pos)!r}")
                pos += d
            if pos != meter_whole(e.meter):
                errs.append(f"{e.num} b{bi + 1}: adds up to {pos}, {e.meter} needs {meter_whole(e.meter)}")
            if toks[-1].tie_next and (bi + 1 >= len(e.bars) or not e.bars[bi + 1][0].tied or toks[-1].rest):
                errs.append(f"{e.num} b{bi + 1}: tie does not land on the first note of the next bar")
            for ti, t in enumerate(toks):
                if t.tie_next and ti != len(toks) - 1:
                    errs.append(f"{e.num} b{bi + 1}: tie inside a bar")
                if t.tied and ti != 0:
                    errs.append(f"{e.num} b{bi + 1}: tied note inside a bar")
        for sy in e.systems:
            if not line_fits(sy.meters, sy.measures):
                errs.append(f"{sy.id}: system does not fit its width or is too sparse")
    # level content
    fl = {e.num: ex_flags(e.bars, e.meter) for e in EXS}
    for e in LEVEL_EXS[4]:
        if "sixteenth" not in fl[e.num]:
            errs.append(f"{e.num}: Level 4 exercise without sixteenth notes")
        if fl[e.num] & {"sync", "tie", "6/8", "rest-eighth", "rest-sixteenth", "dotted"}:
            errs.append(f"{e.num}: Level 4 exercise uses a later element {sorted(fl[e.num])}")
    for e in LEVEL_EXS[5]:
        if "sync" not in fl[e.num]:
            errs.append(f"{e.num}: Level 5 exercise without syncopation")
        if fl[e.num] & {"6/8", "rest-sixteenth"}:
            errs.append(f"{e.num}: Level 5 exercise uses a Level 6 element")
    if feat_count(5, "tie") < 5 or feat_count(5, "rest-eighth") < 3 or feat_count(5, "dotted") < 2:
        errs.append("Level 5 is missing ties, eighth rests or dotted rhythms")
    if feat_count(6, "6/8") < 5 or feat_count(6, "rest-sixteenth") < 3 or feat_count(6, "tie") < 3 or feat_count(6, "sync") < 2:
        errs.append("Level 6 is missing 6/8, sixteenth rests, ties or syncopation")
    if not any(t.kind == "sixteenth" for e in LEVEL_EXS[6] if e.meter == "6/8" for b in e.bars for t in b):
        errs.append("Level 6: no sixteenth notes in 6/8")
    if not any(e.meter == m and "tie" in fl[e.num] for e in LEVEL_EXS[6] for m in ("4/4", "3/4")) or not any(e.meter == "6/8" and "tie" in fl[e.num] for e in LEVEL_EXS[6]):
        errs.append("Level 6: ties not in both simple meter and 6/8")
    if not any("sync" in bar_flags(b, e.meter) and "sixteenth" in bar_flags(b, e.meter) for e in LEVEL_EXS[6] for b in e.bars):
        errs.append("Level 6: no bar with syncopation and sixteenths together")
    for k in (4,):
        if not any("rest-quarter" in fl[e.num] for e in LEVEL_EXS[k]) or not any("rest-half" in fl[e.num] for e in LEVEL_EXS[k]):
            errs.append("Level 4 needs quarter and half rests")
    cover_e = EXS[COVER_EX - 1]
    cf = ex_flags(cover_e.bars[:2], cover_e.meter)
    if not {"sixteenth", "rest-sixteenth", "tie", "sync"} <= cf:
        errs.append("cover exercise lacks an element shown on the cover")
    return errs


def attr(tag, name):
    m = re.search(rf'\b{name}="([^"]*)"', tag)
    return m.group(1) if m else None


def sys_blocks(html):
    return re.findall(r'<svg [^>]*data-ex="[^"]+"[^>]*>.*?</svg>', html, re.S)


def _rect_gap(a, b):
    dx = max(b[0] - a[2], a[0] - b[2], 0)
    dy = max(b[1] - a[3], a[1] - b[3], 0)
    return math.hypot(dx, dy)


def _bez(p0, p1, p2, p3, n=100):
    pts = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        pts.append((u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
                    u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1]))
    return pts


def parse_system(block, fname):
    """Everything about one rendered system, recomputed from the SVG. Returns (errors, info)."""
    errs = []
    head = re.match(r"<svg [^>]*>", block).group(0)
    eid, mode = attr(head, "data-ex"), attr(head, "data-mode")
    w, h, y0 = float(attr(head, "data-w")), float(attr(head, "data-h")), float(attr(head, "data-y0"))
    last = attr(head, "data-last") == "1"
    meter_attr = attr(head, "data-meter")
    tag = f"{fname} {eid} ({mode})"
    items = []                      # (group, kind, rect)
    meas_chunks = block.split('<g class="meas"')[1:]
    n_meas = len(meas_chunks)
    if len(re.findall(r'class="staff"', block)) != 1:
        errs.append(f"{tag}: staff line count")
    inner_bars = []
    for m in re.finditer(r'<line class="(bar0|bar|barend1|barend2)" x1="([\d.]+)" y1="([\d.]+)" x2="[\d.]+" y2="([\d.]+)" stroke="#000" stroke-width="([\d.]+)"', block):
        cls, x, ya, yb, sw = m.groups()
        x, ya, yb, sw = float(x), float(ya), float(yb), float(sw)
        if x + sw / 2 > w or x - sw / 2 < 0:
            errs.append(f"{tag}: {cls} at x={x} clipped by the viewBox (width {w})")
        if abs(ya - (y0 - BAR_UP)) > 0.01 or abs(yb - (y0 + BAR_DN)) > 0.01:
            errs.append(f"{tag}: {cls} does not have the standard barline height")
        items.append((None, cls, (x - sw / 2, ya, x + sw / 2, yb)))
        if cls == "bar":
            inner_bars.append(x)
    n_bar_cls = lambda c: len(re.findall(rf'class="{c}"', block))
    n_bars = n_meas if mode != "blank" else 2
    if len(inner_bars) != n_bars - 1:
        errs.append(f"{tag}: {len(inner_bars)} inner barlines for {n_bars} bars")
    if n_bar_cls("bar0") != 1 or n_bar_cls("barend1") != 1 or n_bar_cls("barend2") != (1 if last else 0):
        errs.append(f"{tag}: opening or closing barlines wrong (last={last})")
    # time signature
    tsg = re.findall(r'<g class="tsg" data-meter="([^"]+)">(.*?)</g>', block, re.S)
    if len(tsg) != 1 or tsg[0][0] != meter_attr:
        errs.append(f"{tag}: one time signature expected, got {[m for m, _ in tsg]}")
    for m, inner in tsg:
        n, d = (int(v) for v in m.split("/"))
        want = [f"{DIGIT + int(c):X}" for c in str(n)] + [f"{DIGIT + int(c):X}" for c in str(d)]
        got = re.findall(r'class="ts"[^>]*>&#x([0-9A-F]+);', inner)
        if got != want:
            errs.append(f"{tag}: time signature glyphs {got}, expected {want} for {m}")
        for gm in re.finditer(r'<text class="ts" x="([\d.]+)" y="([\d.]+)" font-family="Bravura" font-size="([\d.]+)"[^>]*>&#x([0-9A-F]+);', inner):
            items.append((("ts",), "ts", gbox(int(gm.group(4), 16), float(gm.group(1)), float(gm.group(2)), float(gm.group(3)))))
    if mode == "blank":
        if re.search(r'class="tok"|class="beam"|class="tie"|class="cnt"', block):
            errs.append(f"{tag}: a student system must be blank")
        return errs, {"id": eid, "mode": mode, "meter": meter_attr, "n_bars": n_bars, "items": items, "toks": [], "w": w, "h": h, "y0": y0, "last": last}
    meter = meter_attr
    toks_all, stems_by_meas = [], []
    tok_index = {}
    flat_k = 0
    for mi, chunk in enumerate(meas_chunks):
        chunk = chunk.split('</g><g class="meas"')[0]
        toks, stems = [], []
        pos = Fr(0)
        for tm in re.finditer(r'<g class="tok"([^>]*)>(.*?)</g>', chunk, re.S):
            ta, inner = tm.groups()
            kind, rest, dot = attr(ta, "data-kind"), int(attr(ta, "data-rest")), int(attr(ta, "data-dot"))
            count, tie, tied, x = attr(ta, "data-count"), int(attr(ta, "data-tie")), int(attr(ta, "data-tied")), float(attr(ta, "data-x"))
            ti = len(toks)
            grp = ("tok", mi, ti)
            if kind not in WHOLE:
                errs.append(f"{tag}: unknown kind {kind}")
                continue
            glyph_tags = re.findall(r'<text class="(gl|dot)" x="([\d.]+)" y="([\d.]+)" font-family="Bravura" font-size="([\d.]+)"[^>]*>&#x([0-9A-F]+);</text>', inner)
            for cl, gx, gy, gs, gc in glyph_tags:
                items.append((grp, cl, gbox(int(gc, 16), float(gx), float(gy), float(gs))))
            main = [int(gc, 16) for cl, _, _, _, gc in glyph_tags if cl == "gl"]
            has_dot = any(cl == "dot" for cl, *_ in glyph_tags)
            stem = re.search(r'<line class="stem" x1="([\d.]+)" y1="([\d.]+)" x2="[\d.]+" y2="([\d.]+)" stroke="#000" stroke-width="([\d.]+)"', inner)
            if rest:
                if main != [REST_GLYPH[kind]]:
                    errs.append(f"{tag} m{mi + 1}: rest glyph {main} for a {kind} rest")
                if stem or tie or tied:
                    errs.append(f"{tag} m{mi + 1}: a rest has a stem or a tie")
                if dot:
                    errs.append(f"{tag} m{mi + 1}: dotted rest")
            elif stem:
                if kind not in ("eighth", "sixteenth") or main != [HEAD_GLYPH[kind]]:
                    errs.append(f"{tag} m{mi + 1}: stem-line note is not a beamed eighth or sixteenth head")
                sx, sy1, sy2, ssw = (float(v) for v in stem.groups())
                if abs((sx + ssw / 2) - (x + HEAD_W["quarter"] * S / 2)) > 0.05:
                    errs.append(f"{tag} m{mi + 1}: stem not on the right edge of the head (up stem)")
                if not sy2 < sy1:
                    errs.append(f"{tag} m{mi + 1}: stem does not point up")
                stems.append((sx, ssw, sy2))
                items.append((grp, "stem", (sx - ssw / 2, sy2, sx + ssw / 2, sy1)))
            elif main != [NOTE_GLYPH[kind]]:
                errs.append(f"{tag} m{mi + 1}: note glyph {main} for a {kind} note")
            if bool(dot) != has_dot:
                errs.append(f"{tag} m{mi + 1}: dot flag {dot} but dot glyph {has_dot}")
            if kind in ("whole", "half") and False:
                pass
            lab = re.search(r'<text class="cnt" x="([\d.]+)" y="([\d.]+)" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="([\d.]+)" fill="(#[0-9A-Fa-f]+)">([^<]*)</text>', inner)
            if not lab:
                errs.append(f"{tag} m{mi + 1}: token without a count label")
                shown = None
            else:
                shown = unescape(lab.group(5))
                items.append((grp, "label", label_box(shown, float(lab.group(1)), float(lab.group(2)), float(lab.group(3)))))
                if abs(float(lab.group(1)) - x) > 0.01 or abs(float(lab.group(2)) - (y0 + LAB_DY)) > 0.01:
                    errs.append(f"{tag} m{mi + 1}: label is not centred under its note")
                want_col = ACCENT if mode == "key" else "#333"
                if lab.group(4).lower() != want_col.lower():
                    errs.append(f"{tag} m{mi + 1}: label colour")
            try:
                want = expected_count(meter, pos)
            except KeyError:
                want = None
                errs.append(f"{tag} m{mi + 1}: no count for position {pos} in {meter}")
            if want is not None:
                want_shown = f"({want})" if tied else f"[{want}]" if rest else want
                if count != want:
                    errs.append(f"{tag} m{mi + 1}: data-count {count!r} but the note starts at {pos}: expected {want!r}")
                if shown != want_shown:
                    errs.append(f"{tag} m{mi + 1}: label shows {shown!r}, expected {want_shown!r}")
            toks.append((kind, rest, dot, tie, tied, x, pos))
            tok_index[(mi, ti)] = flat_k
            flat_k += 1
            pos += WHOLE[kind] * (Fr(3, 2) if dot else 1)
        if pos != meter_whole(meter):
            errs.append(f"{tag} m{mi + 1}: bar adds up to {pos}, {meter} needs {meter_whole(meter)}")
        # beams recomputed from the tokens
        grpw = Fr(3, 8) if meter in COMPOUND else Fr(1, 4)
        runs, cur = [], []
        for i, (kind, rest, dot, tie, tied, x, st) in enumerate(toks):
            if kind in ("eighth", "sixteenth") and not rest:
                if cur and int(toks[cur[-1]][6] / grpw) != int(st / grpw):
                    runs.append(cur)
                    cur = []
                cur.append(i)
            else:
                if cur:
                    runs.append(cur)
                cur = []
        if cur:
            runs.append(cur)
        want_beams = []
        for run in [r for r in runs if len(r) > 1]:
            top = y0 - (3.75 if any(toks[i][0] == "sixteenth" for i in run) else 3.5) * S
            rr = [toks[i][5] + HEAD_W["quarter"] * S / 2 for i in run]
            want_beams.append((1, rr[0] - SW, top, rr[-1] - rr[0] + SW))
            k = 0
            while k < len(run):
                if toks[run[k]][0] != "sixteenth":
                    k += 1
                    continue
                j = k
                while j + 1 < len(run) and toks[run[j + 1]][0] == "sixteenth":
                    j += 1
                y2 = top + 0.75 * S
                if j > k:
                    want_beams.append((2, rr[k] - SW, y2, rr[j] - rr[k] + SW))
                elif k == len(run) - 1:
                    want_beams.append((2, rr[k] - 1.25 * S, y2, 1.25 * S))
                else:
                    want_beams.append((2, rr[k] - SW, y2, 1.25 * S))
                k = j + 1
            for i in run:
                st_ = [s_ for s_ in stems if abs(s_[0] + s_[1] / 2 - (toks[i][5] + HEAD_W["quarter"] * S / 2)) < 0.05]
                if len(st_) != 1 or abs(st_[0][2] - top) > 0.01:
                    errs.append(f"{tag} m{mi + 1}: stem of a beamed note is missing or does not reach its beam")
        beams = [(int(m.group(1)), float(m.group(2)), float(m.group(3)), float(m.group(4)), float(m.group(5)))
                 for m in re.finditer(r'<rect class="beam" data-lvl="(\d)" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', chunk)]
        if any(abs(b[4] - BEAM_T) > 0.01 for b in beams):
            errs.append(f"{tag} m{mi + 1}: beam thickness")
        got = sorted((b[0], round(b[1], 1), round(b[2], 1), round(b[3], 1)) for b in beams)
        exp = sorted((b[0], round(b[1], 1), round(b[2], 1), round(b[3], 1)) for b in want_beams)
        if len(got) != len(exp) or any(abs(a[1] - b[1]) > 0.11 or abs(a[2] - b[2]) > 0.11 or abs(a[3] - b[3]) > 0.11 or a[0] != b[0] for a, b in zip(got, exp)):
            errs.append(f"{tag} m{mi + 1}: beams drawn {got}, expected {exp}")
        n_beamed = sum(len(r) for r in runs if len(r) > 1)
        if len(stems) != n_beamed:
            errs.append(f"{tag} m{mi + 1}: {len(stems)} stem lines for {n_beamed} beamed notes")
        for b in beams:
            items.append((("beam", mi), "beam", (b[1], b[2], b[1] + b[3], b[2] + b[4])))
        toks_all.append(toks)
        stems_by_meas.append(stems)
    flat = [t for ms in toks_all for t in ms]
    # ties
    arcs = re.findall(r'<path class="tie" data-from="(\d+):(\d+)" data-to="(\d+):(\d+)" d="([^"]+)"', block)
    want_ties = [k for k, t in enumerate(flat) if t[3]]
    if len(arcs) != len(want_ties):
        errs.append(f"{tag}: {len(arcs)} tie arcs drawn, {len(want_ties)} tie flags")
    tie_pts = []
    for a, b, c, d_, dpath in arcs:
        ka, kb = tok_index[(int(a), int(b))], tok_index[(int(c), int(d_))]
        if kb != ka + 1 or int(a) == int(c):
            errs.append(f"{tag}: a tie must join the last note of a bar to the first note of the next bar")
            continue
        t1, t2 = flat[ka], flat[kb]
        if t1[1] or t2[1] or t1[0] != t2[0] and False:
            errs.append(f"{tag}: tie touches a rest")
        if not (t1[3] and t2[4]):
            errs.append(f"{tag}: tie flags missing on its two notes")
        nums = [float(v) for v in re.findall(r"-?\d+\.?\d*", dpath)]
        if len(nums) != 14:
            errs.append(f"{tag}: tie path has {len(nums)} numbers")
            continue
        sx, sy, ex_, ey = nums[0], nums[1], nums[6], nums[7]
        hw1, hw2 = HEAD_W[t1[0]] * S, HEAD_W[t2[0]] * S
        if not (t1[5] - hw1 / 2 <= sx <= t1[5] + hw1 / 2 + 0.2):
            errs.append(f"{tag}: tie starts at x={sx}, not on head {ka + 1}")
        if not (t2[5] - hw2 / 2 - 0.2 <= ex_ <= t2[5] + hw2 / 2):
            errs.append(f"{tag}: tie ends at x={ex_}, not on head {kb + 1}")
        if abs(sy - ey) > 0.01 or sy <= y0 + 0.5 * S:
            errs.append(f"{tag}: tie ends are not just below the heads (stems up)")
        c1, c2, e1 = (nums[2], nums[3]), (nums[4], nums[5]), (nums[6], nums[7])
        low = _bez((nums[0], nums[1]), c1, c2, e1)
        c3, c4, e2 = (nums[8], nums[9]), (nums[10], nums[11]), (nums[12], nums[13])
        up = _bez(e1, c3, c4, e2)
        if min(p[1] for p in low + up) < sy - 0.01:
            errs.append(f"{tag}: tie curves towards the stems, expected below the heads")
        tie_pts.append(((("tok", int(a), int(b)), ("tok", int(c), int(d_))), low + up))
    # clearances: every pair of drawn elements >= GAP apart, except pairs that touch by construction
    def exempt(a, b):
        ga, ka_, _ = a
        gb, kb_, _ = b
        if ga is not None and ga == gb:
            return True
        if {ka_, kb_} <= {"beam", "stem"}:
            return True
        if {ka_, kb_} == {"barend1", "barend2"}:
            return True
        return False
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if exempt(items[i], items[j]):
                continue
            gp = _rect_gap(items[i][2], items[j][2])
            if gp < GAP:
                errs.append(f"{tag}: {items[i][1]} and {items[j][1]} are only {gp:.2f} pt apart")
    for owners, pts in tie_pts:
        for gname, kind, rect in items:
            if kind in ("ts",) and gname is None:
                continue
            gp = min(math.hypot(max(rect[0] - p[0], p[0] - rect[2], 0), max(rect[1] - p[1], p[1] - rect[3], 0)) for p in pts)
            need = 0.6 if gname in owners else GAP
            if kind in ("beam", "stem") and gname not in owners:
                need = GAP
            if gp < need:
                errs.append(f"{tag}: a tie is only {gp:.2f} pt from a {kind}")
    for gname, kind, rect in items:
        if rect[0] < 0 or rect[2] > w or rect[1] < 0 or rect[3] > h:
            errs.append(f"{tag}: a {kind} leaves the picture ({[round(v, 1) for v in rect]}, picture {w}x{h})")
    info = {"id": eid, "mode": mode, "meter": meter, "n_bars": n_meas, "toks": toks_all, "items": items, "w": w, "h": h, "y0": y0, "last": last}
    return errs, info


def text_of(html):
    t = re.sub(r"<style.*?</style>", " ", html, flags=re.S)
    t = re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", unescape(t))


GRAMMAR = [
    (r"(?<![\d½/.])1 (beats|counts|bars|measures)\b", "plural after 1"),
    (r"(?<!\d)½ (beats|counts)\b", "plural after ½"),
    (r"(?<![/\d])(?<!/ )\b(?:[2-9]|[1-9]\d+) (beat|count|bar|measure|note|rest|page)(?![a-z])", "singular after a number above 1"),
    (r"(?<!& )(?<!the )\ba (?!one\b|unit\b|use)(eighth|a|e|i|o|u)\w*\b", "'a' before a vowel sound"),
    (r"\ban (quarter|half|whole|dotted|tied|beamed|sixteenth)\b", "'an' before a consonant sound"),
    (r"\b([A-Za-z]{2,}) \1\b", "repeated word"),
]


def grammar_errors(text, where):
    errs = []
    for pat, why in GRAMMAR:
        for m in re.finditer(pat, text, re.I):
            ctx = text[max(0, m.start() - 25): m.end() + 25]
            if why == "repeated word" and m.group(1).lower() in ("that", "had", "preview", "level"):
                continue
            errs.append(f"{where}: grammar ({why}): '...{ctx}...'")
    return errs


def pages_of_html(html):
    """[(kind, page attr, section html)] for every page of a document, in order."""
    out = []
    for m in re.finditer(r'<section class="page[^"]*"([^>]*)>(.*?)</section>', html, re.S):
        out.append((attr(m.group(1), "data-kind"), attr(m.group(1), "data-page"), m.group(0)))
    return out


def toks_to_bars(info):
    """Rebuild Tok objects from parsed tokens so the shared rhythm functions can be applied to what was drawn."""
    bars = []
    for toks in info["toks"]:
        b = []
        for kind, rest, dot, tie, tied, x, pos in toks:
            cnt = expected_count(info["meter"], pos)
            b.append(Tok(kind, bool(rest), bool(dot), int(pos * 16), int(WHOLE[kind] * (Fr(3, 2) if dot else 1) * 16), cnt, bool(tie), bool(tied)))
        bars.append(b)
    return bars


def sig_of(info):
    return [[(t[0], t[1], t[2], t[3], t[4], str(t[6])) for t in bar] for bar in info["toks"]]


def verify_resource(errs):
    p = os.path.join(BUILD, "resource.html")
    if not os.path.exists(p):
        errs.append("build/resource.html missing: run gen.py first")
        return None
    html = open(p).read()
    pages = pages_of_html(html)
    if len(pages) != TOTAL_PAGES:
        errs.append(f"resource.html has {len(pages)} pages, expected {TOTAL_PAGES}")
    kind_pages = {}
    for i, (kind, pg, sec) in enumerate(pages, 1):
        kind_pages.setdefault(kind, []).append(i)
        if pg is not None and int(pg) != i:
            errs.append(f"page {i}: data-page says {pg}")
        m = re.search(r'<div class="foot"><span>[^<]*</span><span>Page (\d+)', sec)
        if kind != "cover" and (not m or int(m.group(1)) != i):
            errs.append(f"page {i}: footer page number {m.group(1) if m else None}")
    # fixed pages
    want = {"cover": [1], "teacher": [P_TEACH], "score": [P_SCORE], "ref": [P_REF1, P_REF2], "track": [P_TRACK], "terms": [P_TERMS]}
    for k, v in want.items():
        if kind_pages.get(k) != v:
            errs.append(f"{k} pages are {kind_pages.get(k)}, expected {v}")
    # parse every system of every page
    infos = {}          # (kind, id) -> info
    page_ex = {}        # page -> exercise numbers
    for i, (kind, pg, sec) in enumerate(pages, 1):
        for b in sys_blocks(sec):
            e, info = parse_system(b, f"resource.html p{i}")
            errs += e
            infos[(i, info["mode"], info["id"])] = info
        page_ex[i] = [int(n) for n in re.findall(r'<div class="eb" data-ex="(\d+)"', sec)]
    # every exercise: found once as script, student page and key; pages and references true for every item
    where = {}
    for i, (kind, pg, sec) in enumerate(pages, 1):
        if kind in ("script", "student", "key"):
            lv = int(attr(re.match(r"<section[^>]*>", sec).group(0), "data-lv"))
            for n in page_ex[i]:
                where.setdefault(n, {})[kind] = i
                if EXS[n - 1].level != lv:
                    errs.append(f"page {i}: exercise {n} is not Level {lv}")
            if sorted(page_ex[i]) != list(range(min(page_ex[i]), min(page_ex[i]) + 5)):
                errs.append(f"page {i}: exercises {page_ex[i]} are not five in a row")
            foot_ = re.search(r'<div class="foot">.*?</div>', sec, re.S).group(0)
            refs = {"script": re.search(r"Teacher scripts: page (\d+)", foot_), "student": re.search(r"Student pages: page (\d+)", foot_),
                    "key": re.search(r"Answer key: page (\d+)", foot_)}
            for rk, rm in refs.items():
                if rk == kind:
                    if rm:
                        errs.append(f"page {i}: footer refers to its own kind")
                    continue
                if not rm:
                    errs.append(f"page {i}: footer lacks the {rk} reference")
                    continue
                tgt = int(rm.group(1))
                for n in page_ex[i]:
                    if n not in page_ex.get(tgt, []) or pages[tgt - 1][0] != rk:
                        errs.append(f"page {i}: footer says the {rk} page is {tgt}, but exercise {n} is not on it")
    for n in range(1, 31):
        w = where.get(n, {})
        if sorted(w) != ["key", "script", "student"]:
            errs.append(f"exercise {n}: found on {w}")
    # per exercise: compare script, key and student, recompute rhythm facts from the drawing
    drawn = {}
    for n in range(1, 31):
        e = EXS[n - 1]
        w = where.get(n, {})
        if not w:
            continue
        sc = [infos[(w["script"], "script", sy.id)] for sy in e.systems if (w["script"], "script", sy.id) in infos]
        ky = [infos[(w["key"], "key", sy.id)] for sy in e.systems if (w["key"], "key", sy.id) in infos]
        st = [infos[(w["student"], "blank", sy.id)] for sy in e.systems if (w["student"], "blank", sy.id) in infos]
        if not (len(sc) == len(ky) == len(st) == len(e.systems)):
            errs.append(f"exercise {n}: system counts differ (script {len(sc)}, key {len(ky)}, student {len(st)}, expected {len(e.systems)})")
            continue
        for a, b_, c in zip(sc, ky, st):
            if sig_of(a) != sig_of(b_):
                errs.append(f"exercise {n}: script and key rhythms differ")
            if not (a["meter"] == b_["meter"] == c["meter"] == e.meter):
                errs.append(f"exercise {n}: meters differ between script, key and student page")
            if not (a["n_bars"] == b_["n_bars"] == c["n_bars"] == 2):
                errs.append(f"exercise {n}: a system does not have two bars")
        bars = [b for info in ky for b in toks_to_bars(info)]
        drawn[n] = {"bars": bars, "meter": ky[0]["meter"]}
        nb = len(bars)
        # headings and numbers printed for this exercise
        for kind, i in w.items():
            sec = pages[i - 1][2]
            blk = re.search(rf'<div class="eb" data-ex="{n}"([^>]*)>', sec)
            ta = blk.group(1)
            if int(attr(ta, "data-bars")) != nb or attr(ta, "data-meter") != drawn[n]["meter"]:
                errs.append(f"exercise {n} ({kind}): heading bars/meter differ from the drawing ({nb} bars, {drawn[n]['meter']})")
            if kind in ("student", "key") and int(attr(ta, "data-points")) != 2 * nb:
                errs.append(f"exercise {n} ({kind}): points differ from 2 x {nb}")
            chunk = sec[blk.start(): sec.find('<div class="eb" data-ex=', blk.end()) if sec.find('<div class="eb" data-ex=', blk.end()) > 0 else len(sec)]
            ctext = text_of(chunk)
            if kind == "script":
                plays = 3 if nb == 2 else 4
                m = re.search(r"Perform it (\d+) times", ctext)
                if int(attr(ta, "data-plays")) != plays or not m or int(m.group(1)) != plays:
                    errs.append(f"exercise {n}: performances should be {plays} for {nb} bars")
                mt = drawn[n]["meter"]
                ci = " ".join(str(k + 1) for k in range(int(mt.split("/")[0]))) if mt != "6/8" else "1 2 1 2"
                m = re.search(r"Count in: ([\d ]+?) Perform", ctext)
                if not m or m.group(1).strip() != ci:
                    errs.append(f"exercise {n}: count-in printed {m.group(1) if m else None!r}, expected {ci!r}")
                m = re.search(r"(\d+) BPM \((dotted quarter|quarter) note = (\d+)\)", ctext)
                if not m or int(m.group(1)) != int(m.group(3)) or int(m.group(1)) != int(attr(ta, "data-bpm")) or (m.group(2) == "dotted quarter") != (mt == "6/8"):
                    errs.append(f"exercise {n}: tempo text wrong")
                m = re.search(r"(\d+) bars", ctext)
                if not m or int(m.group(1)) != nb:
                    errs.append(f"exercise {n}: '{m.group(0) if m else None}' but the drawing has {nb} bars")
            if kind == "student":
                m = re.search(r"/ (\d+)\s*$", ctext) or re.search(r"Score _+ / (\d+)", ctext)
                if not m or int(m.group(1)) != 2 * nb:
                    errs.append(f"exercise {n}: score box says {m.group(1) if m else None}, expected {2 * nb}")
                m = re.search(r"(\d+) bars", ctext)
                if not m or int(m.group(1)) != nb:
                    errs.append(f"exercise {n} (student): bars text")
            if kind in ("script", "key"):
                lf = "; ".join(listen_for(bars, drawn[n]["meter"]))
                label = "Listen for:" if kind == "script" else "In this answer:"
                m = re.search(rf'<p class="ebn"><b>{label}</b> (.*?)\.</p>', chunk)
                if not m or unescape(m.group(1)) != lf:
                    errs.append(f"exercise {n} ({kind}): '{label}' line {m.group(1) if m else None!r} differs from the drawing: {lf!r}")
    # level facts recomputed from the drawing
    lv_feat = {k: {} for k in LEVELS}
    for n, d in drawn.items():
        for f_ in ex_flags(d["bars"], d["meter"]):
            lv_feat[EXS[n - 1].level][f_] = lv_feat[EXS[n - 1].level].get(f_, 0) + 1
    tp = pages[P_TEACH - 1][2]
    for label, flag in FEATURE_ROWS:
        key = flag if isinstance(flag, str) else "+".join(flag)
        row = re.search(rf'<tr data-feat="{re.escape(key)}">(.*?)</tr>', tp, re.S)
        if not row:
            errs.append(f"teacher notes: feature row {key} missing")
            continue
        printed = [int(v) for v in re.findall(r'data-lv="\d">(\d+)<', row.group(1))]
        flags = flag if isinstance(flag, tuple) else (flag,)
        got = [sum(1 for n, d in drawn.items() if EXS[n - 1].level == k and ex_flags(d["bars"], d["meter"]) & set(flags)) for k in LEVELS]
        if printed != got:
            errs.append(f"teacher notes: '{key}' counts printed {printed}, drawn {got}")
    # level table: exercises, meters, bars
    for k in LEVELS:
        row = re.search(rf'<tr data-lv="{k}"><td><b>Level {k}</b></td>(.*?)</tr>', tp, re.S)
        ns = [n for n in drawn if EXS[n - 1].level == k]
        t = text_of(row.group(1)) if row else ""
        meters = ", ".join(m for m in ("2/4", "3/4", "4/4", "6/8") if any(drawn[n]["meter"] == m for n in ns))
        n2 = sum(1 for n in ns if len(drawn[n]["bars"]) == 2)
        if f"Meters: {meters}." not in t or f"{n2} two-bar and {len(ns) - n2} four-bar" not in t or f"{(k - 4) * 10 + 1}{EN}{(k - 4) * 10 + 10}" not in t:
            errs.append(f"teacher notes: Level {k} row disagrees with the drawing ({meters}; {n2} two-bar)")
    for m in re.finditer(r'<span data-ref="(\w+)" data-lv="(\d)" data-a="(\d+)" data-b="(\d+)">([^<]*)</span>', html):
        kind, lv, a, b, txt = m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4)), m.group(5)
        if txt != f"{a}{EN}{b}" or b != a + 1:
            errs.append(f"page reference text '{txt}' does not match {a},{b}")
        for pgn in (a, b):
            if pages[pgn - 1][0] != kind or EXS[page_ex[pgn][0] - 1].level != lv:
                errs.append(f"page reference to {kind} pages of Level {lv} is wrong: page {pgn} is a {pages[pgn - 1][0]} page")
    # scoring page
    sp = pages[P_SCORE - 1][2]
    for k in LEVELS:
        row = re.search(rf'<tr data-lv="{k}">.*?class="c tb">(\d+)</td><td class="c tp">(\d+)</td>(.*?)</tr>', sp, re.S)
        ns = [n for n in drawn if EXS[n - 1].level == k]
        nb_ = sum(len(drawn[n]["bars"]) for n in ns)
        if not row or int(row.group(1)) != nb_ or int(row.group(2)) != 2 * nb_:
            errs.append(f"scoring page: Level {k} totals differ from the drawing ({nb_} bars)")
        else:
            T = 2 * nb_
            cells = [c for c in re.findall(r"<td>([^<]*)</td>", row.group(3))]
            sec_, dev = math.ceil(0.9 * T), math.ceil(0.7 * T)
            if cells != [f"{sec_} to {T}", f"{dev} to {sec_ - 1}", f"0 to {dev - 1}"]:
                errs.append(f"scoring page: Level {k} bands {cells}")
    tt = re.search(r'class="tt">(\d+)<', sp)
    if not tt or int(tt.group(1)) != 2 * sum(len(d["bars"]) for d in drawn.values()):
        errs.append("scoring page: grand total differs from the drawing")
    ex = example_exercise()
    de = drawn[ex.num]
    if len(de["bars"]) != 4 or tie_bars(de["bars"]) != [3] or f"Exercise {ex.num} (four bars, {ex.points} points)" not in text_of(sp) or f"{ex.points - 1} out of {ex.points}" not in text_of(sp):
        errs.append("scoring example does not match its exercise")
    if not re.search(rf"progress tracker \(page {P_TRACK}\)", text_of(sp)):
        errs.append("scoring page: tracker reference")
    tt_ = text_of(tp)
    if f"(page {P_SCORE})" not in tt_ or f"reference pages, {P_REF1} and {P_REF2})" not in tt_:
        errs.append("teacher notes: page references to scoring/reference pages")
    trk = pages[P_TRACK - 1][2]
    if f"see page {P_SCORE}" not in text_of(trk):
        errs.append("tracker: scoring reference")
    for k in LEVELS:
        tb = re.search(rf'<table class="trk" data-lv="{k}">(.*?)</table>', trk, re.S).group(1)
        rows = re.findall(r'<tr data-ex="(\d+)"><td>\d+</td><td>([\d/]+)</td><td>____ / <span class="mx">(\d+)</span>', tb)
        ns = [n for n in drawn if EXS[n - 1].level == k]
        if [int(r[0]) for r in rows] != sorted(ns) or any(r[1] != drawn[int(r[0])]["meter"] or int(r[2]) != 2 * len(drawn[int(r[0])]["bars"]) for r in rows):
            errs.append(f"tracker: Level {k} rows differ from the drawing")
        lt = re.search(r'class="lt">(\d+)<', tb)
        if not lt or int(lt.group(1)) != sum(2 * len(drawn[n]["bars"]) for n in ns):
            errs.append(f"tracker: Level {k} total")
    tm = text_of(pages[P_TERMS - 1][2])
    exp_terms = (f"Page 1 cover, page {P_TEACH} teacher notes, page {P_SCORE} scoring and assessment, pages {P_REF1}{EN}{P_REF2} reference pages, "
                 f"pages {P_LEVEL0}{EN}{P_TRACK - 1} the teacher scripts, student pages and answer keys for Levels 4, 5 and 6, page {P_TRACK} progress tracker and page {P_TERMS} these terms.")
    if exp_terms not in tm or f"({TOTAL_PAGES} pages)" not in tm or TOTAL_PAGES != len(pages):
        errs.append("terms page: page list differs from the file")
    if kind_pages.get("script") != [p_script(k, h) for k in LEVELS for h in (0, 1)] or kind_pages.get("student") != [p_student(k, h) for k in LEVELS for h in (0, 1)] \
            or kind_pages.get("key") != [p_key(k, h) for k in LEVELS for h in (0, 1)]:
        errs.append("exercise page numbers differ from the page map")
    # reference pages
    rp1 = pages[P_REF1 - 1][2]
    infos_ref = {k[2]: v for k, v in infos.items() if k[0] in (P_REF1, P_REF2)}
    r11 = infos_ref.get("R1.1")
    if r11:
        labs = [[(("[" + str(expected_count(r11["meter"], t[6])) + "]") if t[1] else str(expected_count(r11["meter"], t[6]))) for t in bar] for bar in r11["toks"]]
        beats = []
        for bar in r11["toks"]:
            cur = {}
            for t in bar:
                cur.setdefault(int(t[6] * 4), []).append(expected_count(r11["meter"], t[6]))
            beats += [" ".join(v) for _, v in sorted(cur.items())]
        norm = [" ".join(["1"] + v.split()[1:]) if v.split()[0].isdigit() else v for v in beats]
        want = ["1 e & a", "1 & a", "1 e &", "1 e a", "1 a", "1", "1", "1"]
        if norm[:5] != want[:5]:
            errs.append(f"reference page {P_REF1}: sixteenth patterns drawn {norm[:5]}, table says {want[:5]}")
        rows = re.findall(r"<tr><td><b>[^<]*</b>[^<]*</td><td>([^<]*)</td></tr>", unescape(rp1))
        if [r.strip() for r in rows] != want[:5]:
            errs.append(f"reference page {P_REF1}: table counts {rows}")
        kinds1 = [[(t[0], t[1], t[2]) for t in bar] for bar in r11["toks"]]
        if kinds1[0][:4] != [("sixteenth", 0, 0)] * 4 or kinds1[1][:2] != [("eighth", 0, 1), ("sixteenth", 0, 0)]:
            errs.append("reference page: bar 1 / bar 2 pattern claims differ from the drawing")
    r12 = infos_ref.get("R1.2")
    if r12:
        b = r12["toks"]
        if [t[0] for t in b[0][:3]] != ["eighth", "quarter", "eighth"] or [t[0] for t in b[1][1:4]] != ["eighth", "quarter", "eighth"] or b[0][0][6] != 0 or b[1][1][6] != Fr(1, 4):
            errs.append("reference page: syncopation example claims differ from the drawing")
    for uid in ("R1.3", "R2.2"):
        inf = infos_ref.get(uid)
        if inf:
            bars_ = toks_to_bars(inf)
            kinds = {t.kind for b in bars_ for t in b if t.rest}
            if len(kinds) != 1:
                errs.append(f"{uid}: caption needs one rest kind")
                continue
            k_ = kinds.pop()
            cap = rest_caption_of(bars_, inf["meter"], ("an " if k_ == "eighth" else "a ") + k_ + " rest")
            page_i = P_REF1 if uid.startswith("R1") else P_REF2
            if cap not in text_of(pages[page_i - 1][2]):
                errs.append(f"{uid}: rest caption '{cap}' not on its page")
    r21 = infos_ref.get("R2.1")
    if r21:
        b = r21["toks"]
        if not (b[0][-1][3] and b[1][0][4] and b[0][-1][0] == b[1][0][0] == "quarter" and b[0][-1][1] == 0):
            errs.append("reference page: tie example differs from its caption (two quarter notes, two beats)")
    r23, r24 = infos_ref.get("R2.3"), infos_ref.get("R2.4")
    if r23 and r24:
        kinds = lambda inf: [[(t[0], t[2]) for t in bar] for bar in inf["toks"]]
        if kinds(r23) != [[("quarter", 1), ("eighth", 0), ("eighth", 0), ("eighth", 0)] if False else [("quarter", 1), ("eighth", 0), ("eighth", 0), ("eighth", 0)], [("quarter", 0), ("eighth", 0), ("eighth", 0), ("quarter", 0)]]:
            errs.append("reference page: 6/8 example 1 differs from its caption")
        k4 = kinds(r24)
        if k4[0][:4] != [("sixteenth", 0), ("sixteenth", 0), ("eighth", 0), ("eighth", 0)] or k4[1][:3] != [("eighth", 1), ("sixteenth", 0), ("eighth", 0)]:
            errs.append("reference page: 6/8 sixteenth example differs from its caption")
    return {"pages": pages, "infos": infos, "drawn": drawn, "kind_pages": kind_pages, "where": where, "feat": lv_feat}


def verify_squares(errs, res):
    drawn = res["drawn"]
    first_sys = {}
    for (i, mode, uid), info in res["infos"].items():
        if mode == "key":
            first_sys[uid] = info
    for n in ("cover.html", "p1.html", "p2.html", "p3.html", "preview.html", "shots.html"):
        p = os.path.join(BUILD, n)
        if not os.path.exists(p):
            errs.append(f"build/{n} missing: run gen.py first")
            continue
        h_ = open(p).read()
        for b in sys_blocks(h_):
            e, info = parse_system(b, n)
            errs += e
            if info["mode"] == "key" and info["id"] in first_sys and sig_of(info) != sig_of(first_sys[info["id"]]):
                errs.append(f"{n}: system {info['id']} differs from the product page")
            if info["mode"] == "key" and info["id"] not in first_sys:
                errs.append(f"{n}: system {info['id']} is not in the product")
    cov = open(os.path.join(BUILD, "cover.html")).read()
    c_ids = [attr(re.match(r"<svg [^>]*>", b).group(0), "data-ex") for b in sys_blocks(cov)]
    if c_ids != [f"{COVER_EX}.1", f"{COVER_EX}.1"]:
        errs.append(f"cover shows systems {c_ids}")
    de = drawn.get(COVER_EX)
    if de:
        fl = ex_flags(de["bars"][:2], de["meter"])
        if not {"sixteenth", "rest-sixteenth", "tie", "sync"} <= fl:
            errs.append("cover exercise no longer shows sixteenths, a sixteenth rest, a tie and syncopation in its first two bars")
    ct = text_of(cov).upper()
    n_ex = len(drawn)
    grades = sorted({int(g) for lv in LEVEL_GRADES.values() for g in re.findall(r"\d", lv.replace(EN, " "))})
    if f"GRADES {min(grades)}{EN}{max(grades)}" not in ct or "3 LEVELS" not in ct or f"{TOTAL_PAGES} PAGES" not in ct or f"{n_ex} EXERCISES" not in ct:
        errs.append("cover: grade range, level count, page count or exercise count differs from the product")
    p3 = open(os.path.join(BUILD, "p3.html")).read()
    t3 = text_of(p3)
    for k in LEVELS:
        if k == 4:
            want = [f"Sixteenth notes in {res['feat'][4].get('sixteenth', 0)} of 10 exercises", f"Quarter or half rests in {sum(1 for n, d in drawn.items() if EXS[n - 1].level == 4 and ex_flags(d['bars'], d['meter']) & {'rest-quarter', 'rest-half'})}"]
        elif k == 5:
            want = [f"Syncopation in {res['feat'][5].get('sync', 0)} of 10 exercises", f"Ties across a barline in {res['feat'][5].get('tie', 0)}"]
        else:
            want = [f"6/8 in {res['feat'][6].get('6/8', 0)} of 10 exercises", f"Sixteenth rests in {res['feat'][6].get('rest-sixteenth', 0)}"]
        for w_ in want:
            if w_ not in t3:
                errs.append(f"preview 3: missing '{w_}'")
    ids3 = [attr(re.match(r"<svg [^>]*>", b).group(0), "data-ex") for b in sys_blocks(p3)]
    if ids3 != ["1.1", "11.1", "21.1"]:
        errs.append(f"preview 3 shows systems {ids3}")


def verify_listing(errs, res):
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
        return
    title = m.group(1).strip()
    if len(title) > 80:
        errs.append(f"UPLOAD.md: title is {len(title)} chars (max 80)")
    if not title.startswith("Rhythm Dictation") or "Levels 4-6" not in title:
        errs.append("UPLOAD.md: title must lead with 'Rhythm Dictation' and say 'Levels 4-6'")
    for word in re.findall(r"[A-Za-z/]+", title):
        pass
    feat = res["feat"]
    d = res["drawn"]
    t = text_of(up)
    claims = [(4, r"Sixteenth notes in (\d+) of 10", "sixteenth"), (5, r"syncopation in (\d+) of 10", "sync"), (5, r"ties across a barline in (\d+) of 10", "tie"),
              (5, r"eighth rests in (\d+) of 10", "rest-eighth"), (5, r"dotted rhythms in (\d+) of 10", "dotted"), (6, r"6/8 in (\d+) of 10", "6/8"),
              (6, r"sixteenth rests in (\d+) of 10", "rest-sixteenth"), (6, r"ties in (\d+) of 10", "tie"), (6, r"syncopation in (\d+) of 10", "sync")]
    lines = {4: re.search(r"Level 4 \(grades 4-6\): (.*)", up), 5: re.search(r"Level 5 \(grades 5-8\): (.*)", up), 6: re.search(r"Level 6 \(grades 6-9\): (.*)", up)}
    for lv, rx, flag in claims:
        ln = lines[lv].group(1) if lines[lv] else ""
        mm = re.search(rx, ln, re.I)
        if not mm or int(mm.group(1)) != feat[lv].get(flag, 0):
            errs.append(f"UPLOAD.md: Level {lv} '{flag}' says {mm.group(1) if mm else None}, drawing has {feat[lv].get(flag, 0)}")
    mm = re.search(r"quarter or half rests in (\d+) of 10", lines[4].group(1) if lines[4] else "", re.I)
    qh = sum(1 for n, dd in d.items() if EXS[n - 1].level == 4 and ex_flags(dd["bars"], dd["meter"]) & {"rest-quarter", "rest-half"})
    if not mm or int(mm.group(1)) != qh:
        errs.append("UPLOAD.md: Level 4 quarter or half rests count")
    n2 = {k: sum(1 for n, dd in d.items() if EXS[n - 1].level == k and len(dd["bars"]) == 2) for k in LEVELS}
    ml = re.search(r"Level 4 has (\d+) two-bar and (\d+) four-bar exercises, Level 5 has (\d+) two-bar and (\d+) four-bar exercises, and Level 6 has (\d+) two-bar and (\d+) four-bar", up)
    if not ml or [int(x) for x in ml.groups()] != [n2[4], 10 - n2[4], n2[5], 10 - n2[5], n2[6], 10 - n2[6]]:
        errs.append("UPLOAD.md: exercise lengths differ from the drawing")
    for lv, mt in ((4, ("2/4", "3/4", "4/4")), (5, ("2/4", "3/4", "4/4"))):
        used = {dd["meter"] for n, dd in d.items() if EXS[n - 1].level == lv}
        if used != set(mt):
            errs.append(f"Level {lv} meters {used}")
    for need in (f"{TOTAL_PAGES} pages", "30 exercises", "leave a rating", "Follow the Hudson Beat store", "$" + PRICE, "(6 pages)"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    secs = {"teacher scripts": 6, "student pages": 6, "answer keys": 6}
    total = 0
    for ln in re.findall(r"^• (.*?) \((\d+) pages?\)$", up, re.M):
        total += int(ln[1])
    if total != TOTAL_PAGES:
        errs.append(f"UPLOAD.md: 'what's included' pages add up to {total}, expected {TOTAL_PAGES}")
    tot2 = sum(int(x) for x in re.findall(r"^- (?:Cover|Teacher notes|Scoring and assessment|Reference pages|Progress tracker|Terms of use and credits|Level \d [a-z ,0-9-]+?): (\d+)", up, re.M))
    if tot2 != TOTAL_PAGES:
        errs.append(f"UPLOAD.md: page count by section adds up to {tot2}, expected {TOTAL_PAGES}")
    low = up.lower()
    for bad in ("no prep", "checked by hand", "handmade", "classroom-tested", "bestseller", "best-selling", "ai tools", "created with the help", "no-prep"):
        if bad in low:
            errs.append(f"UPLOAD.md: says '{bad}'")
    errs += grammar_errors(t, "UPLOAD.md")
    for ranges in re.findall(r"pages (\d+)-(\d+)\)", up):
        pass
    for lv in LEVELS:
        for kind, label in (("script", "teacher scripts"), ("student", "student pages"), ("key", "answer keys")):
            a, b = prange(kind, lv)[1:]
            mm = re.search(rf"Level {lv} {label}[^:\n]*: 2 \(pages {a}-{b}\)", up)
            if not mm:
                errs.append(f"UPLOAD.md: Level {lv} {label} pages not {a}-{b}")
            kp = res["kind_pages"][kind]
            if a not in kp or b not in kp:
                errs.append(f"UPLOAD.md: pages {a}-{b} are not {kind} pages")
    pv = re.search(r"reference page (\d+), Level 4 teacher scripts page (\d+), Level 5 student page (\d+), Level 6 answer key page (\d+)\)", up)
    if not pv or [int(x) for x in pv.groups()] != [res["kind_pages"]["ref"][1], res["kind_pages"]["script"][0], res["kind_pages"]["student"][2], res["kind_pages"]["key"][4]]:
        errs.append("UPLOAD.md: preview page list wrong")


LAYOUT_JS = r"""
const { chromium } = require('playwright'); const fs = require('fs'), url = require('url');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); const browser = await chromium.launch(); const out = {};
  for (const j of jobs) {
    const page = await browser.newPage({ viewport: { width: j.width || 1000, height: j.height || 1000 } });
    await page.goto(url.pathToFileURL(j.html).href, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    out[j.html] = await page.evaluate((mode) => {
      const errs = [], R = e => e.getBoundingClientRect();
      const gap = (a, b) => { const dx = Math.max(b.left - a.right, a.left - b.right, 0), dy = Math.max(b.top - a.bottom, a.top - b.bottom, 0); return Math.hypot(dx, dy); };
      const name = e => (e.className && e.className.baseVal === undefined ? e.className : '') + ':' + (e.textContent || '').trim().slice(0, 24);
      if (mode === 'square') {
        const els = [...document.querySelectorAll('.chk')];
        for (const e of els) {
          const r = R(e); const edge = e.dataset.edge;
          if (!edge && (r.left < 24 || r.right > 976 || r.top < 12 || r.bottom > 976)) errs.push('too close to the image edge: ' + name(e) + ' ' + [r.left, r.top, r.right, r.bottom].map(v => Math.round(v)).join(','));
          if (e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).display !== 'inline') errs.push('text wider than its box: ' + name(e));
          if (e.scrollHeight > e.clientHeight + 1 && /(shot|card|hero|blk|lvrow)/.test(e.className)) errs.push('content taller than its box: ' + name(e));
          for (const img of e.querySelectorAll('img')) { const ir = R(img); const er = R(e); if (ir.bottom > er.bottom + 0.5 || ir.right > er.right + 0.5 || img.naturalWidth === 0) errs.push('image cut by its frame: ' + name(e)); }
        }
        for (let i = 0; i < els.length; i++) for (let k = i + 1; k < els.length; k++) {
          const a = els[i], b = els[k]; if (a.contains(b) || b.contains(a)) continue;
          const g = gap(R(a), R(b)); if (g < 10) errs.push('elements closer than 10px (' + Math.round(g) + '): ' + name(a) + ' | ' + name(b));
        }
        for (const p of els) for (const c of els) { if (p !== c && p.contains(c)) { const pr = R(p), cr = R(c); const m = Math.min(cr.left - pr.left, pr.right - cr.right, cr.top - pr.top, pr.bottom - cr.bottom); if (m < 14) errs.push('child has less than 14px padding inside its parent (' + Math.round(m) + '): ' + name(c) + ' in ' + name(p)); } }
        for (const s of document.querySelectorAll('svg')) { const r = R(s); const par = s.parentElement ? R(s.parentElement) : r; if (r.right > par.right + 0.5 || r.left < par.left - 0.5) errs.push('svg wider than its parent'); }
      } else {
        const pgs = [...document.querySelectorAll('.page')];
        for (const pg of pgs) {
          const pr = R(pg); const pn = 1 + pgs.indexOf(pg);
          if (pg.scrollHeight > pg.clientHeight + 1) errs.push('page content overflows (page ' + pn + ' ' + pg.dataset.kind + '): ' + (pg.scrollHeight - pg.clientHeight) + 'px');
          const kids = [...pg.children].filter(c => !c.classList.contains('wm'));
          for (let i = 1; i < kids.length; i++) if (R(kids[i]).top < R(kids[i - 1]).bottom - 0.5) errs.push('overlap between blocks on page ' + pn + ': ' + name(kids[i - 1]) + ' | ' + name(kids[i]));
          const f = pg.querySelector('.foot'); if (f && R(f).bottom > pr.bottom - 0.3 * 96 + 2) errs.push('footer too low on page ' + pn);
          for (const s of pg.querySelectorAll('svg.ex, svg.rf')) { const r = R(s); if (r.left < pr.left + 0.45 * 96 || r.right > pr.right - 0.45 * 96) errs.push('exercise outside the page margins on page ' + pn); if (r.bottom > (f ? R(f).top : pr.bottom) + 0.5) errs.push('exercise runs into the footer on page ' + pn); }
          for (const e of pg.querySelectorAll('td, th, .tag, .top, li, p, .ebh, .how')) { if (e.scrollWidth > e.clientWidth + 1) errs.push('text clipped on page ' + pn + ' in ' + name(e)); }
          const ebs = [...pg.querySelectorAll('.eb')]; for (let i = 1; i < ebs.length; i++) if (R(ebs[i]).top < R(ebs[i - 1]).bottom + 2) errs.push('two exercise blocks touch on page ' + pn);
          for (const eb of ebs) { const kids2 = [...eb.children]; for (let i = 1; i < kids2.length; i++) if (R(kids2[i]).top < R(kids2[i - 1]).bottom - 0.5) errs.push('overlap inside an exercise block on page ' + pn); }
        }
      }
      return errs;
    }, j.mode);
    await page.close();
  }
  await browser.close(); console.log(JSON.stringify(out));
})().catch(e => { console.error(e); process.exit(1); });
"""


def layout_check():
    errs = []
    js = write("layout.js", LAYOUT_JS)
    jobs = [{"html": os.path.join(BUILD, n), "mode": "square"} for n in ("cover.html", "p1.html", "p2.html", "p3.html")]
    jobs += [{"html": os.path.join(BUILD, "resource.html"), "mode": "pdf", "width": 816, "height": 1056},
             {"html": os.path.join(BUILD, "preview.html"), "mode": "pdf", "width": 816, "height": 1056}]
    path = write("layout-jobs.json", json.dumps(jobs))
    r = subprocess.run(["node", js, path], capture_output=True, text=True, env=node_env())
    if r.returncode:
        return [f"layout check could not run: {r.stderr[-300:]}"]
    res = json.loads(r.stdout)
    for html, es in res.items():
        errs += [f"{os.path.basename(html)}: {e}" for e in es[:8]]
    return errs


def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(line.split()[0], line.split()[-5]) for line in out]


def load_json(name):
    return json.load(open(os.path.join(TPT, name)))


def verify_files(res):
    errs = []
    from pypdf import PdfReader
    from PIL import Image
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON, os.path.join(TPT, "STYLE.md"), RENDER_JS]:
        if not os.path.exists(p):
            errs.append(f"missing {os.path.relpath(p, TPT)}")
    if errs:
        return errs
    for path, want_pages in ((PDF, TOTAL_PAGES), (PREVIEW_PDF, 4)):
        rd = PdfReader(path)
        if len(rd.pages) != want_pages:
            errs.append(f"{os.path.basename(path)}: {len(rd.pages)} pages, expected {want_pages}")
        for i, pg in enumerate(rd.pages):
            w, h = float(pg.mediabox.width), float(pg.mediabox.height)
            if abs(w - 612) > 1 or abs(h - 792) > 1:
                errs.append(f"{os.path.basename(path)} p{i + 1}: {w:.0f}x{h:.0f}pt, not US Letter")
        fonts = pdf_fonts(path)
        for name, emb in fonts:
            if emb != "yes":
                errs.append(f"{os.path.basename(path)}: font {name} not embedded")
        names = " ".join(n for n, _ in fonts)
        for fam in ("Bravura", "Oswald", "SourceSans3"):
            if fam.lower() not in names.lower().replace(" ", ""):
                errs.append(f"{os.path.basename(path)}: {fam} not found in PDF fonts")
    rd = PdfReader(PDF)
    for i, pg in enumerate(rd.pages):
        t = pg.extract_text() or ""
        if len(t.strip()) < 40:
            errs.append(f"PDF page {i + 1} looks blank")
    t1 = (rd.pages[0].extract_text() or "").upper().replace("\n", " ")
    if f"{TOTAL_PAGES} PAGES" not in t1 or "30 EXERCISES" not in t1 or "RHYTHM" not in t1:
        errs.append("PDF cover page: counts or title missing")
    # PDF page 1 must show the page mock-up: an image drawn on the cover page
    if "/Subtype /Image" not in str(rd.pages[0].get("/Resources", {}).get("/XObject", {})) and not list(rd.pages[0].images):
        errs.append("PDF page 1 has no mock-up image")
    for i in range(1, TOTAL_PAGES):
        txt = (rd.pages[i].extract_text() or "")
        if f"Page {i + 1}" not in txt:
            errs.append(f"PDF page {i + 1}: footer number missing")
    prev = PdfReader(PREVIEW_PDF)
    for i in range(4):
        t = prev.pages[i].extract_text() or ""
        if "PREVIEW" not in t:
            errs.append(f"preview PDF page {i + 1}: watermark missing")
    want_pp = [P_REF2, p_script(4, 0), p_student(5, 0), p_key(6, 0)]
    for i, pn in enumerate(want_pp):
        a = re.sub(r"\s+", " ", (prev.pages[i].extract_text() or "").replace("PREVIEW", ""))[:400]
        b = re.sub(r"\s+", " ", (rd.pages[pn - 1].extract_text() or ""))[:400]
        if a.split("Page")[0][:120] != b.split("Page")[0][:120]:
            errs.append(f"preview PDF page {i + 1} is not page {pn} of the product")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        im = Image.open(p).convert("RGB")
        if im.size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000")
            continue
        px = im.load()
        band_top = 2000 - 168
        for x in list(range(0, 24)) + list(range(1976, 2000)):
            bad = next((y for y in range(0, band_top - 2) if any(c < 245 for c in px[x, y])), None)
            if bad is not None:
                errs.append(f"{os.path.basename(p)}: non-white pixel in the edge margin at ({x},{bad})")
                break
        for y in range(0, 20):
            if any(any(c < 245 for c in px[x, y]) for x in range(0, 2000, 4)):
                errs.append(f"{os.path.basename(p)}: non-white pixel in the top margin")
                break
    tj = json.load(open(TPT_JSON))
    tags, subs = set(load_json("TAG-OPTIONS.json")["options"]), set(load_json("SUBJECT-OPTIONS.json"))
    if not 1 <= len(tj["tags"]) <= 6 or any(t not in tags for t in tj["tags"]):
        errs.append(f"tpt.json tags invalid: {tj['tags']}")
    if not 1 <= len(tj["subjects"]) <= 3 or any(s not in subs for s in tj["subjects"]):
        errs.append(f"tpt.json subjects invalid: {tj['subjects']}")
    if len(tj["grades"]) > 4:
        errs.append("tpt.json: more than four grades")
    if tj.get("pages") != TOTAL_PAGES:
        errs.append(f"tpt.json pages {tj.get('pages')} != {TOTAL_PAGES}")
    for slot, fn in tj["files"].items():
        if not os.path.exists(os.path.join(HERE, fn)):
            errs.append(f"tpt.json file {slot}: {fn} missing")
    if tj["price"] != PRICE:
        errs.append(f"tpt.json price should be {PRICE}")
    usage = open(os.path.join(TPT, "_art", "USAGE.md")).read()
    if not re.search(r"^\d{4}-\d\d-\d\d \| 185 \|", usage, re.M):
        errs.append("tpt/_art/USAGE.md has no line for 185")
    return errs


def check():
    errs = verify_data()
    res = verify_resource(errs)
    if res:
        verify_squares(errs, res)
        verify_listing(errs, res)
    for n in ("resource.html", "preview.html", "p1.html", "p2.html", "p3.html", "cover.html"):
        p = os.path.join(BUILD, n)
        if os.path.exists(p):
            errs += grammar_errors(text_of(open(p).read()), n)
    # no stale files: every build html is newer than gen.py's data, every raster is newer than its html
    for html, png in (("cover.html", COVER_PNG), ("p1.html", PREVIEW_PNGS[0]), ("p2.html", PREVIEW_PNGS[1]), ("p3.html", PREVIEW_PNGS[2]), ("resource.html", PDF), ("preview.html", PREVIEW_PDF)):
        a, b = os.path.join(BUILD, html), png
        if os.path.exists(a) and os.path.exists(b) and os.path.getmtime(b) + 2 < os.path.getmtime(a):
            errs.append(f"{os.path.basename(b)} is older than build/{html}: stale raster, run gen.py")
    if os.path.exists(os.path.join(BUILD, "sh7.png")) and os.path.exists(os.path.join(BUILD, "resource.html")) and \
            os.path.getmtime(os.path.join(BUILD, "sh7.png")) > os.path.getmtime(os.path.join(BUILD, "resource.html")) + 120:
        errs.append("mock-up image is newer than resource.html")
    if res:
        errs += verify_files(res)
    errs += layout_check()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        print(f"({len(errs)} problems)")
        sys.exit(1)
    d = res["drawn"]
    nbars = sum(len(x["bars"]) for x in d.values())
    ntok = sum(len(b) for x in d.values() for b in x["bars"])
    nties = sum(1 for x in d.values() for b in x["bars"] if b[-1].tie_next)
    print(f"CHECK OK: {len(d)} exercises, {nbars} bars, {ntok} tokens, {nties} barline ties read back from the rendered key; every bar (scripts, keys, student bars, reference pages, cover, previews) "
          f"adds up to its time signature; counts, stems, beams, ties, rests, dots, barlines and time signatures recomputed from the SVG; no two drawn elements closer than {GAP} pt; "
          f"scripts, student pages and keys agree; every page reference and level count recomputed from the pages; UPLOAD.md numbers match; PDF {TOTAL_PAGES} Letter pages, preview 4; "
          f"fonts embedded; images 2000x2000 with clear edges; layout ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
