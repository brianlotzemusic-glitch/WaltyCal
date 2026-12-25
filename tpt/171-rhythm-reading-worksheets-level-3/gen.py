#!/usr/bin/env python3
"""Rhythm Reading Worksheets, Level 3 (TpT 171): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify rhythms, counts, notation (from the rendered SVG), layout, clipping, pages, fonts, files

Structure copied from tpt/163-band-rhythm-counting-worksheets-level-2/gen.py (counting engine, answer keys, check) and
tpt/166-sixteenth-note-rhythm-practice-pack/gen.py (sixteenth beams and stubs), rebuilt for compound meter, mixed meter and sixteenth rests/ties.
Every exercise is one `Ex` object: measures of tokens (note or rest, kind, dot, tie flags, start and duration in SIXTEENTHS) plus one time
signature per measure. The worksheet and the answer key are drawn from the same object; the written-in count of each token is computed
from its start and the meter. `--check` does not trust that data: it parses the rendered HTML/SVG, re-adds every measure with exact
integers, recomputes every count with a second method, and checks stems, beams (incl. sixteenth beams and stubs), ties, rests, barlines,
time signatures and clipping.

Counting conventions (stated on the reference pages):
  2/4, 3/4, 4/4          1 e & a 2 e & a ...        (beat = quarter note; e = first sixteenth, & = eighth, a = third sixteenth)
  6/8, 9/8, 12/8         1 la li 2 la li ...        (pulse = dotted quarter = 3 eighths; a sixteenth between two eighths is counted &)
  tie                    only the first note is played; the count of the tied-to note is written in (parentheses)
  mixed meter            every measure is counted in its own time signature; the eighth note keeps the same length
"""
import json
import os
import random
import re
import subprocess
import sys
from dataclasses import dataclass, field
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "rhythm-reading-worksheets-level-3"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#3A3AB0"   # indigo: not used by the covers 164-170 (violet, cerulean, forest green, grass green, fuchsia, teal, wave blue) nor by 163 (cobalt)
LIGHT = "#A9ACF2"    # light tint of the accent for dots on the black band
TITLE = "Rhythm Reading Worksheets"
LISTING_TITLE = "Rhythm Reading Worksheets Level 3 | 6/8, Mixed Meter, 16th Rests & Ties | Gr 5-9"
PRICE = "5.00"
GRADES_TXT = "5\u20139"

S = 7.0              # staff space in pt on worksheets
SVG_W = 540.0        # exercise width in pt (7.5 in)
STAFF_X0 = 22.0
Y0 = 31.0            # staff line y inside a worksheet exercise svg
KEY_Y0 = 27.0
BOX_W, BOX_H = 22.0, 19.0
BOX_DY = 18.0        # top of the count box below the staff line
SW = 0.13 * S        # stem and beam stroke
BEAM_T = 0.5 * S
BEAM_PITCH = 0.75 * S
STUB = 1.25 * S
MINSLOT = 24.5       # smallest horizontal room for one token (count box + gap)
KSLOT = 6.0          # extra room: slot = max(MINSLOT, KSLOT * duration in sixteenths)
PADL, PADR = 8.0, 9.0
GMAX = 2.6           # a line may stretch its token slots at most this much (else it looks empty)

# ------------------------------------------------------------------ music model (all durations in sixteenth notes)
DUR = {"whole": 16, "half": 8, "quarter": 4, "eighth": 2, "sixteenth": 1}
SHORT = {"w": "whole", "h": "half", "q": "quarter", "e": "eighth", "s": "sixteenth"}
HEAD_W = {"whole": 1.688, "half": 1.18, "quarter": 1.18, "eighth": 1.18, "sixteenth": 1.18}
REST_W = {"whole": 1.128, "half": 1.128, "quarter": 1.08, "eighth": 0.988, "sixteenth": 1.28}
NOTE_GLYPH = {"whole": 0xE1D2, "half": 0xE1D3, "quarter": 0xE1D5, "eighth": 0xE1D7, "sixteenth": 0xE1D9}
REST_GLYPH = {"whole": 0xE4E3, "half": 0xE4E4, "quarter": 0xE4E5, "eighth": 0xE4E6, "sixteenth": 0xE4E7}
HEAD_GLYPH = {"whole": 0xE0A2, "half": 0xE0A3, "quarter": 0xE0A4, "eighth": 0xE0A4, "sixteenth": 0xE0A4}
DOT_GLYPH = 0xE1E7
DIGIT = 0xE080
DIGIT_W = 1.8        # advance of a time-signature digit in staff spaces
METERS = {"2/4": (2, 4), "3/4": (3, 4), "4/4": (4, 4), "6/8": (6, 8), "9/8": (9, 8), "12/8": (12, 8)}
METER_U = {"2/4": 8, "3/4": 12, "4/4": 16, "6/8": 12, "9/8": 18, "12/8": 24}     # sixteenths in a measure
COMPOUND = ("6/8", "9/8", "12/8")
SIMPLE = ("2/4", "3/4", "4/4")
SIMPLE_SYL = ["", "e", "&", "a"]
COMP_SYL = ["", "&", "la", "&", "li", "&"]


def group_u(meter):
    """Sixteenths in one beat group: a quarter note in simple meter, a dotted quarter in compound meter."""
    return 6 if meter in COMPOUND else 4


@dataclass
class Tok:
    kind: str
    rest: bool
    dot: bool
    start: int        # sixteenths from the start of the measure
    dur: int
    count: str = ""
    tie_next: bool = False
    tied: bool = False


@dataclass
class Ex:
    page: int
    num: int
    meters: list      # one time signature per measure
    measures: list
    cells: list = field(default_factory=list)

    @property
    def id(self):
        return f"{self.page}.{self.num}"

    @property
    def label(self):
        return "Ex" if self.page == 0 else str(self.num)


def tok_dur(kind, dot):
    d = DUR[kind]
    return d * 3 // 2 if dot else d


def count_label(meter, start):
    """Count written under a token that starts `start` sixteenths into a measure (table lookup; the check recomputes it another way)."""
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


# cells: every cell starts on a beat-group boundary and fills whole groups
SIMPLE_BASIC = ["q", "qr", "e e", "e er", "er e", "h", "hr"]
SIMPLE_DOT = ["q. e", "e q e", "e q."]
SIMPLE_16 = ["s s s s", "e s s", "s s e", "s e s", "e. s", "s e."]
SIMPLE_16R = ["e s sr", "e sr s", "sr s e", "s sr e", "sr s s s", "s sr s s", "s s sr s", "s s s sr", "sr s sr s", "s sr s sr",
              "sr sr s s", "s s sr sr", "sr s s sr", "e. sr", "sr sr e", "e sr sr", "er s s", "q. er", "q. s s"]
SIMPLE_TIE = ["q~ q", "q~ e e", "e e~ e e", "q.~ e", "q~ e. s", "s~ s s s", "s s~ s s", "s s s~ s", "s~ s e", "e s~ s", "e~ s s", "s s~ e",
              "q~ s s s s", "e. s~ s e.", "s s e~ e s s", "e s s~ s s e"]
COMP_BASIC = ["q.", "q.r", "e e e", "q e", "e q", "qr e", "q er", "e e er", "e er e", "er e e"]
COMP_16 = ["s s e e", "e s s e", "e e s s", "s s s s e", "e s s s s", "s s s s s s", "s e s e", "e. s e", "e e. s", "q s s", "s s q"]
COMP_16R = ["s sr e e", "e sr s e", "sr s e e", "e s sr e", "q sr s", "s s er e", "e. sr e", "sr s sr s e", "er s s e", "e e sr sr", "e s e sr"]
COMP_TIE = ["e e~ e", "e~ e e", "q~ e", "e~ q", "s~ s e e", "e s~ s e", "s s~ s s e", "e e s~ s", "q.~ q.", "e e e~ e e e", "q.~ e e e"]
COMP_MULTI = ["q. q.", "h."]
# a cell whose first token is a half note or longer may only start on beats 1 and 3 (4/4), 1 and 2 (3/4), 1 (2/4)
HALF_STARTS = {"2/4": (0,), "3/4": (0, 1), "4/4": (0, 2), "6/8": (0,), "9/8": (0, 1), "12/8": (0, 1, 2)}
ALL_CELLS = (SIMPLE_BASIC + SIMPLE_DOT + SIMPLE_16 + SIMPLE_16R + SIMPLE_TIE + COMP_BASIC + COMP_16 + COMP_16R + COMP_TIE + COMP_MULTI)


def cell_ok(p, meter, pos):
    """May cell p start `pos` sixteenths into a measure in this meter?"""
    G = group_u(meter)
    u = cell_u(p)
    if u % G or pos % G or pos + u > METER_U[meter]:
        return False
    toks = parse_cell(p)
    if toks[0][0] in ("half", "whole") and (pos // G) not in HALF_STARTS[meter]:
        return False
    if meter in COMPOUND:
        return p in COMP_BASIC + COMP_16 + COMP_16R + COMP_TIE + COMP_MULTI
    return p in SIMPLE_BASIC + SIMPLE_DOT + SIMPLE_16 + SIMPLE_16R + SIMPLE_TIE + ["h."]


def make_measure(meter, names):
    pos = 0
    out = []
    for nm in names:
        assert cell_ok(nm, meter, pos), (meter, nm, pos)
        toks = parse_cell(nm)
        for i, (kind, rest, dot, tie) in enumerate(toks):
            if tie:
                assert not rest and i + 1 < len(toks) and not toks[i + 1][1], (nm, "tie")
            d = tok_dur(kind, dot)
            out.append(Tok(kind, rest, dot, pos, d, count_label(meter, pos), tie, i > 0 and toks[i - 1][3]))
            pos += d
    assert pos == METER_U[meter], (meter, names, pos)
    return out


def slot_of(t):
    return max(MINSLOT, KSLOT * t.dur)


def ts_w(meter):
    n, d = METERS[meter]
    return DIGIT_W * S * max(len(str(n)), len(str(d)))


def meter_layout(meters, measures, w=SVG_W):
    """(first_bar, fixed width, content width, available width) for a line; the line fits when content * 1 <= available - fixed."""
    first = STAFF_X0 + 6 + ts_w(meters[0]) + 8
    fixed = sum(PADL + PADR + ((ts_w(meters[i]) + 6) if i and meters[i] != meters[i - 1] else 0) for i in range(len(measures)))
    content = sum(slot_of(t) for ms in measures for t in ms)
    return first, fixed, content, w - first


def line_fits(meters, measures):
    first, fixed, content, avail = meter_layout(meters, measures)
    g = (avail - fixed) / content
    return 1.0 <= g <= GMAX


def random_measure(rng, meter, allowed, featured, budget=99):
    names = [n for n in allowed if any(cell_ok(n, meter, p) for p in range(0, METER_U[meter], group_u(meter)))]
    for _ in range(400):
        pos, picked, ntok = 0, [], 0
        while pos < METER_U[meter]:
            opts = [n for n in names if cell_ok(n, meter, pos) and ntok + len(parse_cell(n)) <= budget]
            if not opts:
                break
            w = [(4 if n in featured else 1) * (3.0 / len(parse_cell(n))) for n in opts]
            n = rng.choices(opts, w)[0]
            picked.append(n)
            ntok += len(parse_cell(n))
            pos += cell_u(n)
        if pos == METER_U[meter] and any(not t[1] for n in picked for t in parse_cell(n)):
            return picked
    raise RuntimeError(f"cannot fill {meter} from {allowed} with {budget} tokens")


def add_bar_ties(rng, measures, p, force, meters):
    """Tie the last note of a measure to the first note of the next one (never across a change of time signature: those ties touched the new numerals). Returns the number of ties."""
    cands = [i for i in range(len(measures) - 1) if not measures[i][-1].rest and not measures[i + 1][0].rest and meters[i] == meters[i + 1]]
    chosen = set()
    if force and cands:
        chosen.add(rng.choice(cands))
    for i in cands:
        if rng.random() < p:
            chosen.add(i)
    for i in chosen:
        measures[i][-1].tie_next = True
        measures[i + 1][0].tied = True
    return len(chosen)


# ------------------------------------------------------------------ the 10 worksheets (the order is the order of difficulty)
# lines: the time signatures of the 6 lines (one per measure); allowed/featured cells; need = how many different featured cells a page must use
L66 = [["6/8", "6/8"]] * 6
PAGES = [
    dict(title="Compound meter: 6/8 in two pulses", unit="Unit 1", lines=L66,
         allowed=COMP_BASIC, featured=["e e e", "q.", "q e", "e q"], need=4,
         skill="6/8 has two big pulses. Count 1 la li 2 la li. Three eighth notes are beamed together, and a dotted quarter note fills a whole pulse.",
         bar_p=0, force=False, min_bar=0, example=[("6/8", ["e e e", "q."]), ("6/8", ["q e", "e q"])], ex_bars=[]),
    dict(title="6/8: rests, ties and dotted rhythms", unit="Unit 1", lines=L66,
         allowed=COMP_BASIC + COMP_TIE[:4] + ["q.~ q.", "q. q.", "h."], featured=["e e~ e", "e~ e e", "q~ e", "e~ q", "q.~ q.", "q.r", "er e e"], need=5,
         skill="A tie joins two notes into one sound: write the count of the second note in (parentheses). A dotted quarter rest is a whole silent pulse.",
         bar_p=0.4, force=False, min_bar=3, example=[("6/8", ["e e~ e", "q.r"]), ("6/8", ["q.", "q~ e"])], ex_bars=[]),
    dict(title="9/8 and 12/8: three and four pulses", unit="Unit 2",
         lines=[["9/8", "9/8"], ["12/8", "12/8"], ["9/8", "9/8"], ["12/8", "12/8"], ["9/8", "9/8"], ["12/8", "12/8"]],
         allowed=COMP_BASIC + COMP_TIE[:5] + COMP_MULTI + ["q.~ q.", "e e e~ e e e"], featured=["q.", "e e e", "q e", "e q", "q. q.", "q.~ q.", "q.r"], need=5,
         skill="9/8 has three pulses (1 la li 2 la li 3 la li) and 12/8 has four. Each pulse is a dotted quarter note, or three eighth notes.",
         bar_p=0.3, force=False, min_bar=1, example=[("9/8", ["e e e", "q.", "q e"]), ("12/8", ["q.", "e e e", "q. q."])], ex_bars=[]),
    dict(title="6/8 with sixteenth notes", unit="Unit 3", lines=L66,
         allowed=COMP_BASIC + COMP_16 + COMP_TIE[:6], featured=["s s e e", "e s s e", "e e s s", "s s s s e", "e s s s s", "e. s e", "s s s s s s"], need=5,
         skill="Two sixteenth notes fit in the time of one eighth note. Count the second sixteenth of a pair on the &: 1 & la, or 1 la &.",
         bar_p=0, force=False, min_bar=0, example=[("6/8", ["s s e e", "e. s e"]), ("6/8", ["e s s e", "q."])], ex_bars=[]),
    dict(title="Mixed meter: 3/4 and 6/8", unit="Unit 4",
         lines=[["3/4", "6/8"], ["6/8", "3/4"], ["3/4", "6/8", "3/4"], ["6/8", "3/4", "6/8"], ["6/8", "6/8", "3/4"], ["3/4", "3/4", "6/8"]],
         allowed=SIMPLE_BASIC + SIMPLE_DOT + COMP_BASIC + ["q.~ q."], featured=["q", "e e", "q. e", "e q e", "e e e", "q.", "q e", "e q"], need=6,
         skill="The time signature changes at the barline. Count each measure in its own meter: 3/4 as 1 & 2 & 3 &, 6/8 as 1 la li 2 la li. The eighth note stays the same length.",
         bar_p=0.35, force=False, min_bar=1, example=[("3/4", ["q", "e e", "q"]), ("6/8", ["e e e", "q."])], ex_bars=[]),
    dict(title="Mixed meter: more changes", unit="Unit 4",
         lines=[["4/4", "6/8"], ["2/4", "3/4", "6/8"], ["6/8", "2/4", "9/8"], ["3/4", "12/8"], ["6/8", "4/4"], ["9/8", "3/4", "2/4"]],
         allowed=SIMPLE_BASIC + SIMPLE_DOT + COMP_BASIC + ["q.~ q.", "q~ q", "e e~ e e", "e e~ e", "q~ e"], featured=["q", "e e", "q. e", "q.", "e e e", "q e", "e q e", "e q"], need=6,
         skill="Read the time signature of every measure before you count. Compound measures are counted in pulses (1 la li), simple measures in beats (1 & 2 &).",
         bar_p=0.35, force=False, min_bar=0, example=[("2/4", ["q", "q"]), ("9/8", ["q.", "e e e", "q e"])], ex_bars=[]),
    dict(title="Sixteenth rests in 2/4, 3/4 and 4/4", unit="Unit 5",
         lines=[["2/4", "2/4"], ["3/4", "3/4"], ["4/4"], ["2/4", "2/4"], ["3/4", "3/4"], ["4/4"]],
         allowed=SIMPLE_BASIC[:5] + SIMPLE_16 + SIMPLE_16R, featured=SIMPLE_16R[:16], need=7,
         skill="A sixteenth rest is a silent sixteenth: a quarter of a beat. Count it exactly like a note: 1 e & a. Nothing is played on the count of a rest.",
         bar_p=0, force=False, min_bar=0, example=[("2/4", ["e s sr", "sr s e"]), ("2/4", ["s sr s s", "q"])], ex_bars=[]),
    dict(title="Sixteenth ties in 2/4, 3/4 and 4/4", unit="Unit 5",
         lines=[["2/4", "2/4"], ["3/4", "3/4"], ["4/4"], ["2/4", "2/4"], ["3/4", "3/4"], ["4/4"]],
         allowed=SIMPLE_BASIC[:5] + SIMPLE_16 + SIMPLE_16R[:8] + SIMPLE_TIE, featured=SIMPLE_TIE, need=6,
         skill="A tie joins a sixteenth to the note after it, even across a beat or a barline. Only the first note is played: write the count of the tied note in (parentheses).",
         bar_p=0.35, force=False, min_bar=3, example=[("2/4", ["s s~ s s", "q"]), ("2/4", ["e s s~ s s e", ])], ex_bars=[]),
    dict(title="Sixteenth rests and ties in 6/8 and 9/8", unit="Unit 6",
         lines=[["6/8", "6/8"], ["9/8", "9/8"], ["6/8", "6/8"], ["9/8", "9/8"], ["6/8", "6/8"], ["9/8", "9/8"]],
         allowed=COMP_BASIC + COMP_16[:6] + COMP_16R + COMP_TIE, featured=COMP_16R + COMP_TIE[4:], need=7,
         skill="In compound meter a sixteenth between two eighth positions is counted &. Rests are counted; a tied note is counted in (parentheses).",
         bar_p=0.35, force=False, min_bar=3, example=[("6/8", ["s sr e e", "e s~ s e"]), ("6/8", ["e sr s e", "q."])], ex_bars=[]),
    dict(title="Challenge: every meter, every skill", unit="Unit 7",
         lines=[["2/4", "6/8", "3/4"], ["12/8", "4/4"], ["3/4", "9/8"], ["6/8", "2/4", "4/4"], ["4/4", "6/8"], ["9/8", "3/4", "6/8"]],
         allowed=SIMPLE_BASIC[:5] + SIMPLE_DOT + SIMPLE_16 + SIMPLE_16R[:10] + SIMPLE_TIE[:12] + COMP_BASIC + COMP_16[:6] + COMP_16R[:6] + COMP_TIE,
         featured=SIMPLE_16R[:6] + SIMPLE_TIE[3:10] + COMP_16R[:3] + COMP_TIE[:6], need=8,
         skill="Everything in this book at once: compound and simple meters, sixteenth rests, ties and changes of time signature. Read each time signature, then count.",
         bar_p=0.3, force=False, min_bar=0, example=None, ex_bars=[]),
]
NPAGES = len(PAGES)
assert NPAGES == 10
PER_PAGE = 6


def build_line(rng, meters, allowed, featured, seen):
    first, fixed, _, avail = meter_layout(meters, [[]] * len(meters))
    tmax = (avail - fixed) / MINSLOT
    total_u = sum(METER_U[m] for m in meters)
    for _ in range(400):
        try:
            names = [random_measure(rng, m, allowed, featured, max(2, int(1.25 * tmax * METER_U[m] / total_u + 0.5))) for m in meters]
        except RuntimeError:
            continue
        measures = [make_measure(m, nm) for m, nm in zip(meters, names)]
        if not line_fits(meters, measures):
            continue
        key = (tuple(meters), tuple(tuple(n) for n in names))
        if seen.get(key):
            continue
        seen[key] = 1
        return names, measures
    raise RuntimeError(f"no line for {meters}")


def build_page(pi):
    spec = PAGES[pi]
    for attempt in range(600):
        rng = random.Random(f"level3-rhythm-{pi}-{attempt}")
        exs, seen, nbar = [], {}, 0
        for n, meters in enumerate(spec["lines"]):
            names, measures = build_line(rng, meters, spec["allowed"], spec["featured"], seen)
            if spec["bar_p"]:
                nbar += add_bar_ties(rng, measures, spec["bar_p"], spec["force"], meters)
            exs.append(Ex(pi + 1, n + 1, list(meters), measures, names))
        used = {nm for e in exs for names in e.cells for nm in names}
        if len([f_ for f_ in spec["featured"] if f_ in used]) >= spec["need"] and nbar >= spec["min_bar"]:
            return exs
    raise RuntimeError(f"page {pi + 1}: no valid draw")


def make_exercises():
    return [build_page(pi) for pi in range(NPAGES)]


def demo_ex(spec, num=1, bars=(), page=0):
    """spec: list of (meter, [cells]) -> Ex; bars: measure indexes tied to the next measure."""
    measures = [make_measure(m, c) for m, c in spec]
    for i in bars:
        assert not measures[i][-1].rest and not measures[i + 1][0].rest
        measures[i][-1].tie_next = True
        measures[i + 1][0].tied = True
    return Ex(page, num, [m for m, _ in spec], measures, [c for _, c in spec])


def example_ex(pi):
    spec = PAGES[pi]["example"]
    return demo_ex(spec, pi + 1, PAGES[pi]["ex_bars"]) if spec else None


# ------------------------------------------------------------------ drawing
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


def exercise_geometry(ex, w=SVG_W):
    """x centre of every token, measure x ranges, and where each changed time signature is drawn. Shared by drawing and the layout check."""
    first, fixed, content, avail = meter_layout(ex.meters, ex.measures, w)
    gs = (avail - fixed) / content
    xs, bars, tsx = [], [], []
    x = first
    for mi, toks in enumerate(ex.measures):
        change = mi > 0 and ex.meters[mi] != ex.meters[mi - 1]
        tsw = (ts_w(ex.meters[mi]) + 6) if change else 0
        cw = sum(slot_of(t) for t in toks) * gs
        m0, m1 = x, x + tsw + PADL + cw + PADR
        tsx.append(m0 + 4 if change else None)
        cur, row = m0 + tsw + PADL, []
        for t in toks:
            sl = slot_of(t) * gs
            row.append(cur + sl / 2)
            cur += sl
        xs.append(row)
        bars.append((m0, m1))
        x = m1
    return xs, bars, tsx, first


def stem_right(cx):
    return cx + HEAD_W["quarter"] * S / 2


def group_top(toks, run, y0):
    return y0 - (3.75 if any(toks[i].kind == "sixteenth" for i in run) else 3.5) * S


def beam_rects(meter, toks, xs, y0):
    """Expected beam rectangles (level, x, y, w) for one measure: primary over each group, secondary over runs of sixteenths, stubs for a lone sixteenth."""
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


def tie_path(x1, x2, y, gap=None):
    """Filled lens-shaped arc below two note heads (stems point up), from just right of head 1 to just left of head 2.
    gap=(g0, g1): a changed time signature sits between the heads, so the tie is drawn as two arcs (head 1 to the barline,
    new time signature to head 2) in one path and never runs through the numerals."""
    if gap:
        return _lens(x1 + 2.6, gap[0], y) + " " + _lens(gap[1], x2 - 2.6, y)
    return _lens(x1 + 2.6, x2 - 2.6, y)


def _lens(a, b, y):
    ys = y + 4.8
    k = min(0.3 * (b - a), 14.0)
    h = 6.4
    return (f"M{a:.2f} {ys:.2f} C{a + k:.2f} {ys + h:.2f} {b - k:.2f} {ys + h:.2f} {b:.2f} {ys:.2f} "
            f"C{b - k:.2f} {ys + h - 2.3:.2f} {a + k:.2f} {ys + h - 2.3:.2f} {a:.2f} {ys:.2f}Z")


def ex_height(mode, y0):
    if mode in ("ws", "fill"):
        return y0 + BOX_DY + BOX_H + 3
    return y0 + 27


def ts_glyphs(meter, x, y0, s, cls="ts"):
    """Time signature stacked on the staff line: numerator above, denominator below, centred on each other. Returns (svg, width)."""
    n, d = METERS[meter]
    ns, ds = str(n), str(d)
    wmax = max(len(ns), len(ds)) * DIGIT_W * s
    out = []
    for txt, dy in ((ns, -s), (ds, s)):
        x0 = x + (wmax - len(txt) * DIGIT_W * s) / 2
        for k, ch in enumerate(txt):
            out.append(g(DIGIT + int(ch), x0 + k * DIGIT_W * s, y0 + dy, 4 * s, cls=cls))
    return "".join(out), wmax


def exercise_svg(ex, mode, cls="ex", w=SVG_W, pxw=None):
    """mode 'ws' (blank count boxes), 'fill' (boxes with the counts written in) or 'key' (counts written in, compact)."""
    s = S
    xs, bars, tsx, first = exercise_geometry(ex, w)
    y0 = Y0 if mode in ("ws", "fill") else KEY_Y0
    h = ex_height(mode, y0)
    size_attr = f'width="{pxw}px" height="{h * pxw / w:.1f}px"' if pxw else f'width="{w:.0f}pt" height="{h:.0f}pt"'
    out = [f'<svg class="{cls}" data-mode="{mode}" data-ex="{ex.id}" data-meter="{ex.meters[0]}" data-w="{w:.0f}" data-h="{h:.1f}" data-y0="{y0:.1f}" '
           f'xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.1f}" {size_attr} style="display:block;overflow:hidden">']
    out.append(f'<text class="lab" x="0" y="{y0 + 5:.1f}" font-family="Oswald" font-weight="700" font-size="15">{ex.label}</text>')
    out.append(f'<line class="staff" x1="{STAFF_X0}" y1="{y0}" x2="{w - 1}" y2="{y0}" stroke="#000" stroke-width="{0.16 * s:.2f}"/>')
    out.append(f'<line class="bar0" x1="{STAFF_X0}" y1="{y0 - 2 * s}" x2="{STAFF_X0}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="1.1"/>')
    out.append(f'<g class="tsg" data-meter="{ex.meters[0]}">{ts_glyphs(ex.meters[0], STAFF_X0 + 6, y0, s)[0]}</g>')
    sw = SW
    for mi, toks in enumerate(ex.measures):
        meter = ex.meters[mi]
        if tsx[mi] is not None:
            out.append(f'<g class="tsg" data-meter="{meter}">{ts_glyphs(meter, tsx[mi], y0, s)[0]}</g>')
        out.append(f'<g class="meas" data-ex="{ex.id}" data-meter="{meter}">')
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
                sx = stem_right(cx) - sw / 2
                out.append(f'<line class="stem" x1="{sx:.2f}" y1="{y0 - 0.168 * s:.2f}" x2="{sx:.2f}" y2="{top:.2f}" stroke="#000" stroke-width="{sw:.2f}"/>')
                if t.dot:
                    out.append(g(DOT_GLYPH, cx - hw / 2 + hw + 0.35 * s, y0 - 0.5 * s, 4 * s, "#000", "dot"))
            else:
                out.append(token_svg(t.kind, t.rest, t.dot, cx, y0, s))
            shown = f"({t.count})" if t.tied else t.count
            if mode in ("ws", "fill"):
                out.append(f'<rect class="box" x="{cx - BOX_W / 2:.2f}" y="{y0 + BOX_DY:.1f}" width="{BOX_W}" height="{BOX_H}" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>')
            if mode in ("fill", "key"):
                ty = y0 + (BOX_DY + 14.5 if mode == "fill" else 26)
                fs = (15 if len(shown) <= 2 else 12.5) if mode == "fill" else (14 if len(shown) <= 2 else 12.5)
                out.append(f'<text class="cnt" x="{cx:.2f}" y="{ty:.1f}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{fs}" fill="{ACCENT}">{escape(shown)}</text>')
            out.append("</g>")
        for lvl, bx, by, bw in beam_rects(meter, toks, xs[mi], y0):
            out.append(f'<rect class="beam" data-lvl="{lvl}" x="{bx:.2f}" y="{by:.2f}" width="{bw:.2f}" height="{BEAM_T:.2f}" fill="#000"/>')
        out.append("</g>")
    flat = [(mi, ti, t) for mi, ms in enumerate(ex.measures) for ti, t in enumerate(ms)]
    for k, (mi, ti, t) in enumerate(flat):
        if t.tie_next:
            mj, tj, _ = flat[k + 1]
            gap = None
            if mj != mi and tsx[mj] is not None:
                gap = (bars[mi][1] - 2.0, tsx[mj] + ts_w(ex.meters[mj]) + 3.5)
            out.append(f'<path class="tie" data-from="{mi}:{ti}" data-to="{mj}:{tj}" d="{tie_path(xs[mi][ti], xs[mj][tj], y0, gap)}" fill="#000"/>')
    for mi in range(len(ex.measures)):
        bx = bars[mi][1]
        if mi == len(ex.measures) - 1:
            out.append(f'<line class="barend1" x1="{w - 6.5:.1f}" y1="{y0 - 2 * s}" x2="{w - 6.5:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="1.1"/>')
            out.append(f'<line class="barend2" x1="{w - 3.8:.1f}" y1="{y0 - 2 * s}" x2="{w - 3.8:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="3"/>')
        else:
            out.append(f'<line class="bar" x1="{bx:.1f}" y1="{y0 - 2 * s}" x2="{bx:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="1.1"/>')
    out.append("</svg>")
    return "".join(out)


# ------------------------------------------------------------------ text helpers
def counts_for(meters, kind):
    """The counts for the biggest measure of this class among `meters`."""
    if kind == "simple":
        ms = [m for m in SIMPLE if m in meters]
        if not ms:
            return None
        beats = max(METERS[m][0] for m in ms)
        return ", ".join(ms), " ".join(f"{b + 1} e & a" for b in range(beats))
    ms = [m for m in COMPOUND if m in meters]
    if not ms:
        return None
    pulses = max(METERS[m][0] // 3 for m in ms)
    return ", ".join(ms), " ".join(f"{b + 1} la li" for b in range(pulses))


def counting_line(meters):
    out = []
    for kind in ("simple", "compound"):
        c = counts_for(meters, kind)
        if c:
            out.append(f"{c[0]}: {c[1]}")
    return " · ".join(out)


def meter_label(meters):
    return " · ".join(dict.fromkeys(meters))


def page_meters(pi):
    return [m for ln in PAGES[pi]["lines"] for m in ln]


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
.h { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .01em; line-height: 1; }
.l { font-family: 'Oswald'; font-weight: 300; }
.top { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.2pt solid #000; padding-bottom: 6pt; }
.top .t { font-size: 25pt; }
.top .t small { display: block; font-family: 'Oswald'; font-weight: 300; text-transform: none; font-size: 12pt; letter-spacing: 0; margin-top: 4pt; }
.tag { text-align: right; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag .lv.ak { background: ACCENT; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.name { display: flex; gap: 18pt; font-size: 12pt; margin: 9pt 0 5pt; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.6in; }
.how { font-size: 11.5pt; margin: 2pt 0 5pt; }
.how b { font-weight: 700; }
.cnt { font-size: 10pt; font-style: italic; margin: 1pt 0 0; }
.exs { flex: 1; display: flex; flex-direction: column; justify-content: space-around; padding: 4pt 0 2pt; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.keyblock { margin-top: 6pt; }
.keyblock .kt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12.5pt; border-bottom: 1pt solid #000; padding-bottom: 2pt; margin-bottom: 5pt; display: flex; justify-content: space-between; }
.keyblock .kt span { font-weight: 300; text-transform: none; font-size: 10.5pt; }
.keyblock svg { margin: 0 0 1pt; width: 88%; height: auto; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 12pt 0 4pt; letter-spacing: .02em; }
.doc h2 .acc { color: ACCENT; }
.doc p, .doc li { font-size: 11pt; line-height: 1.36; margin: 0 0 5pt; }
.doc ul { margin: 0 0 4pt; padding-left: 16pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 8pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 10pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 3.5pt 6pt; text-align: left; vertical-align: top; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; }
.cols { display: flex; gap: 22pt; }
.cols > div { flex: 1; }
.small { font-size: 9.5pt !important; color: #333; }
.tn p, .tn li { font-size: 9.2pt; line-height: 1.25; margin-bottom: 2.5pt; }
.rf1 h2 { margin-top: 6pt; margin-bottom: 2pt; }
.rf1 .rule { margin-bottom: 4pt; }
.rf1 .rl { margin-top: 3pt; }
.rf1 table { font-size: 9.5pt; }
.rf1 td, .rf1 th { padding: 2.5pt 6pt; }
.tn h2 { margin-top: 7pt; font-size: 12.5pt; }
.refgrid { display: grid; gap: 6pt; margin: 3pt 0 4pt; }
.refcell { border: 1.3pt solid #000; border-radius: 6pt; text-align: center; padding: 3pt 2pt 3pt; }
.refcell b { display: block; font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9pt; }
.refcell span { font-size: 9.5pt; display: block; line-height: 1.2; }
.rl { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 10pt; margin: 6pt 0 0; letter-spacing: .03em; }
.exnote { font-size: 10pt; margin: 0 0 6pt; }
.page svg { flex-shrink: 0; }
""".replace("ACCENT", ACCENT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}{SQ_CSS}</style></head><body>{"".join(pages)}</body></html>')


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"

# page numbers: 1 cover, 2 teacher notes, 3-4 reference, 5-14 worksheets, 15-19 answer keys, 20 terms
P_COVER, P_TEACH, P_REF1, P_REF2 = 1, 2, 3, 4
P_WS0 = 5
P_KEY0 = P_WS0 + NPAGES            # 15
N_KEYPAGES = NPAGES // 2
P_TERMS = P_KEY0 + N_KEYPAGES      # 20
TOTAL_PAGES = P_TERMS
N_LINES = NPAGES * PER_PAGE


def ws_page_no(pi):
    return P_WS0 + pi


def key_page_no(pi):
    return P_KEY0 + pi // 2


def worksheet_page(pi, exs, watermark=False):
    spec = PAGES[pi]
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    ex = example_ex(pi)
    how = (f'<div class="how"><b>Write in the counts.</b> {escape(spec["skill"])} Write the count in the box under each note or rest, '
           f'at the place where it begins.{" The first line is an example." if ex else ""}</div>')
    tie_note = (" · A tied note: write its count in (parentheses)." if any(t.tied for e in exs for ms in e.measures for t in ms) else "")
    lines = ([exercise_svg(ex, "fill")] if ex else []) + [exercise_svg(e, "ws") for e in exs]
    return (f'<section class="page" data-kind="ws">{wm}'
            f'<div class="top"><div class="h t">Rhythm Reading · Level 3<small>{pi + 1}. {escape(spec["title"])}</small></div>'
            f'<div class="tag"><div class="lv">WORKSHEET {pi + 1}</div><div class="ln">{spec["unit"]} · {meter_label(page_meters(pi))}</div></div></div>'
            f'<div class="name">Name<span></span>Date<span class="d"></span></div>{how}'
            f'<div class="cnt">Counts to use: {counting_line(page_meters(pi))}{tie_note}</div>'
            f'<div class="exs">{"".join(lines)}</div>'
            f'{foot(COPY, f"Answer key on page {key_page_no(pi)} · Page {ws_page_no(pi)}")}</section>')


def key_block(pi, exs):
    return (f'<div class="keyblock"><div class="kt"><div>Worksheet {pi + 1}<span> · {escape(PAGES[pi]["title"])}</span></div>'
            f'<span>page {ws_page_no(pi)}</span></div>{"".join(exercise_svg(e, "key") for e in exs)}</div>')


def key_page(kp, all_exs):
    pis = [2 * kp, 2 * kp + 1]
    return (f'<section class="page" data-kind="key">'
            f'<div class="top"><div class="h t">Answer Key<small>Worksheets {pis[0] + 1} and {pis[1] + 1}</small></div>'
            f'<div class="tag"><div class="lv ak">ANSWER KEY</div><div class="ln">Counts are written where each note begins</div></div></div>'
            f'{"".join(key_block(pi, all_exs[pi]) for pi in pis)}'
            f'<div style="flex:1"></div>{foot(COPY, f"Answer key · Page {P_KEY0 + kp}")}</section>')


# ------------------------------------------------------------------ cover
COVER_SPECS = [
    [("6/8", ["e e e", "e e e"])],
    [("3/4", ["q", "q", "q"]), ("6/8", ["q.", "e e e"])],
]


def cover_lines():
    exs = [demo_ex(spec, i + 1, page=1) for i, spec in enumerate(COVER_SPECS)]
    return [exercise_svg(e, "fill", cls="cvx", w=300, pxw=590) for e in exs], exs


def cover_body(mock_src):
    lines, _ = cover_lines()
    return (f'<div class="sq cover">'
            f'<div class="store chk" style="position:absolute;top:28px;left:0;right:0;margin:0 auto;width:max-content">{BRAND}</div>'
            f'<div class="blk chk" data-edge="1"><div class="hero chk">'
            f'<div class="ch"><span class="pill">6/8</span><span class="cht">Count and write</span></div>'
            f'{"".join(lines)}</div>'
            f'<div class="side"><div class="ribbon chk">NO PREP</div><div class="ribbon2 chk">KEYS INCLUDED</div>'
            f'<img class="mock" src="{mock_src}"></div></div>'
            f'<div class="t1 chk">RHYTHM READING</div><div class="t2 chk">WORKSHEETS</div>'
            f'<div class="row chk"><span class="lvl">LEVEL 3</span><span class="rt">Compound meter · Mixed meter · 16th rests</span></div>'
            f'<div class="band chk" data-edge="1">GRADES {GRADES_TXT} <em>\u00b7</em> {TOTAL_PAGES} PAGES <em>\u00b7</em> {NPAGES} WORKSHEETS</div></div>')


def cover_page(mock_src):
    return f'<section class="page" style="padding:0"><div style="position:absolute;left:50%;top:50%;width:1000px;height:1000px;margin:-500px 0 0 -500px;transform:scale(.8)">{cover_body(mock_src)}</div></section>'


# ------------------------------------------------------------------ teacher notes, reference, terms
UNIT_TOPIC = {"Unit 1": "Compound meter: 6/8 pulses, rests, ties", "Unit 2": "9/8 and 12/8", "Unit 3": "6/8 with sixteenth notes",
              "Unit 4": "Mixed meter: changing time signatures", "Unit 5": "Sixteenth rests and ties in 2/4, 3/4, 4/4",
              "Unit 6": "Sixteenth rests and ties in 6/8 and 9/8", "Unit 7": "Challenge: every meter, every skill"}


EN = "\u2013"


def unit_rows():
    units = {}
    for i, p in enumerate(PAGES):
        units.setdefault(p["unit"], []).append(i)
    return units


def teacher_page():
    rows = "".join(
        f'<tr><td style="white-space:nowrap"><b>{u}</b></td><td>{UNIT_TOPIC[u]}</td>'
        f'<td style="white-space:nowrap">{"Worksheet" if len(idx) == 1 else "Worksheets"} {idx[0] + 1 if len(idx) == 1 else f"{idx[0] + 1}{EN}{idx[-1] + 1}"}</td>'
        f'<td style="white-space:nowrap">{"p." if len(idx) == 1 else "pp."} {ws_page_no(idx[0]) if len(idx) == 1 else f"{ws_page_no(idx[0])}{EN}{ws_page_no(idx[-1])}"}</td></tr>'
        for u, idx in unit_rows().items())
    return (f'<section class="page doc tn"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">{TITLE}, Level 3 · {NPAGES} worksheets · grades {GRADES_TXT}</div></div>'
            f'<div class="cols"><div>'
            f'<h2>How to use</h2><ul>'
            f'<li>Students look at the time signature of each measure, then write the count in the box under every note and every rest, at the place where it begins.</li>'
            f'<li><b>Compound meter (6/8, 9/8, 12/8).</b> Count in pulses: <b>1 la li 2 la li</b>. A pulse is a dotted quarter note, or three eighth notes beamed together. '
            f'Students who count 1 2 3 4 5 6 can write the number under the "la" and "li" instead; say so before they start.</li>'
            f'<li><b>Simple meter (2/4, 3/4, 4/4).</b> Count in beats: <b>1 e &amp; a</b>. The "e" is the second sixteenth of a beat, the "&amp;" is the eighth-note off-beat and "a" is the fourth sixteenth.</li>'
            f'<li><b>Mixed meter.</b> The time signature changes at the barline. Every measure is counted in its own meter, and the eighth note keeps the same length: a 3/4 measure and a 6/8 measure both hold six eighth notes.</li>'
            f'<li><b>Sixteenth rests</b> are counted exactly like notes: a silent e, &amp; or a. <b>Ties</b>: only the first note is played, so the count of the tied-to note goes in (parentheses).</li>'
            f'<li>Check with the answer key, or clap, tap or play on one note: say the counts aloud, then play. Every worksheet has 6 counting lines.</li></ul>'
            f'<h2>Great for</h2><p>Band, orchestra, choir and general music in grades {GRADES_TXT}: warm-ups, homework, sub plans, rhythm quizzes, and before sight-reading music in 6/8, 9/8, 12/8 or with changing time signatures.</p>'
            f'</div><div>'
            f'<h2>Unit guide</h2><table><tr><th>Unit</th><th>Skill</th><th>Sheets</th><th>Pages</th></tr>{rows}</table>'
            f'<p class="small">Pages {P_REF1}\u2013{P_REF2} are student reference pages. Pages {P_WS0}\u2013{P_KEY0 - 1} are the worksheets, '
            f'in order of difficulty. Pages {P_KEY0}\u2013{P_TERMS - 1} are the answer keys: two worksheets per page, with the count written in accent color under every note and rest.</p>'
            f'<h2>Before you start</h2><p>Students should already read quarter, eighth and sixteenth notes, dotted notes and eighth rests, and count 2/4, 3/4 and 4/4. '
            f'This level follows Rhythm Reading Worksheets, Level 2, but works on its own for students who can count sixteenth notes.</p>'
            f'<h2>Standards</h2><p>Practices reading, counting and understanding rhythm and meter. Supports the National Core Arts Standards for Music, Performing '
            f'(MU:Pr4.2, understanding the elements of music), in grades {GRADES_TXT}.</p>'
            f'<h2>Good to know</h2><p class="small">The rhythms are written on a one-line staff so students focus on counting, not pitch; all notes of a tie are on the same line, so they have the same pitch. '
            f'Every measure is checked to add up to its time signature, and the keys are built from the same data as the worksheets. '
            f'No songs, lyrics or copyrighted characters are used.</p>'
            f'</div></div>{foot(COPY, "Page 2")}</section>')


def ref_cell(kind, rest, dot, label):
    svg = (f'<svg width="50pt" height="38pt" viewBox="0 0 60 46"><line x1="6" y1="26" x2="54" y2="26" stroke="#000" stroke-width="1.1"/>'
           f'{token_svg(kind, rest, dot, 28, 26, 6.6)}</svg>')
    name = f"{'dotted ' if dot else ''}{kind} {'rest' if rest else 'note'}"
    return f'<div class="refcell">{svg}<b>{name}</b><span>{label}</span></div>'


def ref_row(title, items, word):
    cells = "".join(ref_cell(k, r, d, lab) for k, r, d, lab in items)
    return f'<div class="rl">{title}</div><div class="refgrid" style="grid-template-columns:repeat({len(items)},1fr)">{cells}</div>'


def ref_page_1():
    e1 = demo_ex([("6/8", ["e e e", "q."]), ("6/8", ["q e", "e q"])], 1)
    e2 = demo_ex([("9/8", ["q.", "e e e", "q e"])], 2)
    e3 = demo_ex([("12/8", ["q.", "e e e", "q. q."])], 3)
    return (f'<section class="page doc rf1" data-kind="ref"><div class="rule"><h1>Reference: Compound Meter</h1>'
            f'<div class="l" style="font-size:13pt">Student reference. Keep this page nearby while you count.</div></div>'
            f'{ref_row("In 6/8, 9/8 and 12/8 (the eighth note gets one count)", [("eighth", 0, 0, "1 count"), ("quarter", 0, 0, "2 counts"), ("quarter", 0, 1, "3 counts: one pulse"), ("half", 0, 1, "6 counts")], "count")}'
            f'{ref_row("In 2/4, 3/4 and 4/4 (the quarter note gets one beat)", [("sixteenth", 0, 0, "¼ beat"), ("eighth", 0, 0, "½ beat"), ("eighth", 0, 1, "¾ beat"), ("quarter", 0, 0, "1 beat"), ("quarter", 0, 1, "1½ beats")], "beat")}'
            f'<p class="small">In compound meter an eighth note is one count and a sixteenth note is half a count. A rest lasts as long as the note with the same name: count it, but do not play. A dot makes a note half as long again.</p>'
            f'<h2>Counting each time signature</h2>'
            f'<table><tr><th>Meter</th><th>Pulses or beats</th><th>Write these counts</th></tr>'
            f'<tr><td><b>6/8</b></td><td>2 pulses (dotted quarter notes)</td><td>1 la li 2 la li</td></tr>'
            f'<tr><td><b>9/8</b></td><td>3 pulses</td><td>1 la li 2 la li 3 la li</td></tr>'
            f'<tr><td><b>12/8</b></td><td>4 pulses</td><td>1 la li 2 la li 3 la li 4 la li</td></tr>'
            f'<tr><td><b>2/4, 3/4, 4/4</b></td><td>2, 3 or 4 beats (quarter notes)</td><td>1 e &amp; a 2 e &amp; a 3 e &amp; a 4 e &amp; a</td></tr>'
            f'<tr><td><b>Sixteenth in 6/8, 9/8, 12/8</b></td><td>between two eighth positions</td><td>1 &amp; la &amp; li &amp;</td></tr></table>'
            f'<h2>Worked examples</h2>'
            f'<div class="exnote">6/8: two pulses a measure. Three beamed eighth notes or one dotted quarter note fill each pulse.</div>{exercise_svg(e1, "key", cls="rf")}'
            f'<div class="exnote" style="margin-top:3pt">9/8 has three pulses.</div>{exercise_svg(e2, "key", cls="rf")}'
            f'<div class="exnote" style="margin-top:3pt">12/8 has four pulses.</div>{exercise_svg(e3, "key", cls="rf")}'
            f'<div style="flex:1"></div>{foot(COPY, "Page 3")}</section>')


def ref_page_2():
    e1 = demo_ex([("2/4", ["e s sr", "sr s e"]), ("2/4", ["s sr s s", "q"])], 1)
    e2 = demo_ex([("2/4", ["s s~ s s", "q"]), ("2/4", ["q", "e e"])], 2, bars=[0])
    e3 = demo_ex([("3/4", ["q", "e e", "q"]), ("6/8", ["e e e", "q."]), ("3/4", ["q", "q", "q"])], 3)
    return (f'<section class="page doc" data-kind="ref"><div class="rule"><h1>Reference: Rests, Ties, Mixed Meter</h1>'
            f'<div class="l" style="font-size:13pt">Student reference: three ideas used in the worksheets.</div></div>'
            f'<h2>Sixteenth rests <span class="acc">·</span> <span class="l" style="text-transform:none;font-size:11pt">a silent sixteenth: ¼ of a beat</span></h2>'
            f'<ul><li>Count a rest exactly like a note. In 4/4 a sixteenth rest on the "e" is counted <b>e</b>; nothing is played.</li>'
            f'<li>A rest breaks a beam: the notes before and after it are beamed separately.</li></ul>'
            f'<div class="exnote">Sixteenth rests on the a, the e and the &amp;: each rest has its own count.</div>{exercise_svg(e1, "key", cls="rf")}'
            f'<h2>Ties <span class="acc">·</span> <span class="l" style="text-transform:none;font-size:11pt">a curved line between two notes of the same pitch</span></h2>'
            f'<ul><li>A tie joins two notes into <b>one</b> long sound. Play the first note and hold it for both values.</li>'
            f'<li>Write the count of the tied-to note in <b>(parentheses)</b>: you count it, but you do not play it again. A tie can stay inside a beat or cross a barline.</li></ul>'
            f'<div class="exnote">Inside a beat: the second sixteenth is tied to the third, so the count (&amp;) is not played. Across the barline: the quarter note at the start of measure 2 is tied.</div>{exercise_svg(e2, "key", cls="rf")}'
            f'<h2>Mixed meter <span class="acc">·</span> <span class="l" style="text-transform:none;font-size:11pt">the time signature changes at a barline</span></h2>'
            f'<ul><li>Read the new time signature, then count that measure in its own meter. The eighth note stays the same length, so 3/4 and 6/8 each hold six eighth notes.</li>'
            f'<li>3/4 is counted in three beats (1 e &amp; a 2 e &amp; a 3 e &amp; a); 6/8 is counted in two pulses (1 la li 2 la li).</li></ul>'
            f'{exercise_svg(e3, "key", cls="rf")}'
            f'<div style="flex:1"></div>{foot(COPY, "Page 4")}</section>')


def terms_page():
    return (f'<section class="page doc"><div class="rule"><h1>Terms of Use</h1>'
            f'<div class="l" style="font-size:13pt">Thank you for your purchase, and please rate this resource!</div></div>'
            f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use this resource with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Use the pages with your own students when you have a substitute teacher.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. '
            f'Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public website, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Thank you and please rate this resource</h2><p>Please leave a rating on Teachers Pay Teachers: you earn TpT credits for feedback, and it helps other teachers find this resource. '
            f'Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. '
            f'If something looks wrong, let me know there and I will fix it.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>Rhythms, layouts and answer keys: original work, {BRAND} by {STORE}.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TERMS}")}</section>')


def full_pages(all_exs, mock_src):
    pages = [cover_page(mock_src), teacher_page(), ref_page_1(), ref_page_2()]
    pages += [worksheet_page(pi, all_exs[pi]) for pi in range(NPAGES)]
    pages += [key_page(kp, all_exs) for kp in range(N_KEYPAGES)]
    pages.append(terms_page())
    return pages


# preview PDF: reference page, then three worksheets (one per new skill). Never an answer key page.
PREVIEW_PICKS = [("ref1", 0), ("ws", 2), ("ws", 4), ("ws", 6)]
PREVIEW_SHOTS = [("ref1", 0), ("ref2", 0), ("ws", 2), ("ws", 4), ("ws", 6)]   # watermarked pages the square previews use


def wm_page(html):
    i = html.index(">") + 1
    return html[:i] + '<div class="wm">PREVIEW</div>' + html[i:]


def preview_pages(all_exs):
    out = []
    for kind, i in PREVIEW_PICKS:
        out.append(wm_page(ref_page_1()) if kind == "ref1" else wm_page(ref_page_2()) if kind == "ref2" else worksheet_page(i, all_exs[i], True))
    return out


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
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 20px; line-height: 1.1; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 18px; }
.card { box-sizing: border-box; border: 2px solid #000; border-radius: 8px; padding: 14px 14px 12px; background: #fff; }
.card .ct { font-family: 'Oswald'; font-weight: 700; font-size: 21px; text-transform: uppercase; line-height: 1.1; margin-bottom: 6px; white-space: nowrap; }
.cover .blk { position: absolute; left: 40px; top: 76px; width: 920px; height: 470px; background: ACCENT; border-radius: 18px; display: flex; align-items: center; justify-content: space-between; padding: 0 24px; }
.cover .hero { width: 626px; background: #fff; border: 3px solid #000; border-radius: 14px; padding: 14px 16px 14px; }
.cover .hero .ch { display: flex; align-items: center; gap: 14px; border-bottom: 3px solid #000; padding-bottom: 9px; margin-bottom: 8px; }
.cover .hero .pill { background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 26px; padding: 3px 14px 4px; border-radius: 6px; white-space: nowrap; }
.cover .hero .cht { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 28px; white-space: nowrap; }
.cover .hero svg { margin: 0 0 2px; }
.cover .side { width: 226px; display: flex; flex-direction: column; align-items: stretch; gap: 12px; }
.cover .ribbon { background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 50px; text-align: center; padding: 10px 0 12px; border-radius: 8px; line-height: 1; letter-spacing: .03em; white-space: nowrap; }
.cover .ribbon2 { background: #fff; color: #000; font-family: 'Oswald'; font-weight: 700; font-size: 31px; text-align: center; padding: 9px 0 10px; border-radius: 8px; line-height: 1; letter-spacing: .02em; white-space: nowrap; }
.cover .mock { display: block; width: 154px; height: auto; margin: 6px 0 0 -26px; transform: rotate(5deg); border: 2px solid #000; box-shadow: 4px 4px 0 #000; background: #fff; }
.cover .t1 { position: absolute; top: 568px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 70px; line-height: 1; letter-spacing: .01em; white-space: nowrap; }
.cover .t2 { position: absolute; top: 652px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 156px; line-height: 1; letter-spacing: .01em; white-space: nowrap; }
.cover .row { position: absolute; top: 826px; left: 0; right: 0; margin: 0 auto; width: max-content; display: flex; align-items: center; gap: 22px; }
.cover .lvl { background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 46px; padding: 6px 22px 8px; border-radius: 8px; line-height: 1; white-space: nowrap; letter-spacing: .03em; }
.cover .rt { font-family: 'Oswald'; font-weight: 300; font-size: 33px; white-space: nowrap; }
""".replace("ACCENT", ACCENT).replace("LIGHT", LIGHT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'*{{box-sizing:border-box}}html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{body}</body></html>')


def cover_square(mock_src):
    return sq_doc(cover_body(mock_src))


def shot(src, width, label=""):
    lab = f'<div class="lbl chk">{label}</div>' if label else ""
    return f'<div style="width:{width}px"><div class="shot chk"><img src="{src}"></div>{lab}</div>'


def preview_square_1(img):
    labs = ["9/8 and 12/8", "Mixed meter", "Sixteenth rests"]
    shots = "".join(shot(img[i], 272, labs[i]) for i in range(3))
    units = "".join(f'<div><b style="font-weight:700">{u}</b> \u00b7 {t}</div>' for u, t in UNIT_TOPIC.items())
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:22px">Compound meter, mixed meter</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:10px">Real student pages: write the count under every note and rest</div>'
        f'<div style="display:flex;gap:48px;margin-top:28px">{shots}</div>'
        f'<div class="chk" style="display:flex;flex-direction:column;gap:0;width:max-content;margin-top:22px;font-family:Oswald;font-weight:300;font-size:20px;line-height:1.22;white-space:nowrap">{units}</div>'
        f'<div class="band chk" data-edge="1">{NPAGES} worksheets <em>·</em> {N_LINES} counting lines <em>·</em> keys</div></div>')


def preview_square_2(img):
    pair = "".join(shot(img[i], 424, lab) for i, lab in ((0, "Compound meter reference"), (1, "Rests, ties, mixed meter")))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:22px">Two reference pages</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:10px">Students keep them nearby while they count</div>'
        f'<div style="display:flex;gap:64px;margin-top:34px">{pair}</div>'
        f'<div class="band chk" data-edge="1">Teacher notes <em>·</em> reference <em>·</em> answer keys</div></div>')


def preview_square_3(all_exs):
    cards = []
    for pi in range(NPAGES):
        ex = all_exs[pi][0]
        svg = exercise_svg(ex, "ws", cls="mini", pxw=412)
        t = PAGES[pi]["title"]
        cards.append(f'<div class="card chk" style="width:440px"><div class="ct">{pi + 1}. {escape(t)}</div>{svg}</div>')
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:50px;margin-top:22px">{NPAGES} worksheets in order of difficulty</div>'
        f'<div style="display:grid;grid-template-columns:440px 440px;gap:20px 20px;margin-top:26px;justify-content:center">{"".join(cards)}</div>'
        f'<div class="band chk" data-edge="1">The first line of each worksheet</div></div>')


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


def listing_text(all_exs):
    n_ex = sum(1 for p in PAGES if p["example"])
    desc = f"""Students can count 4/4 and sixteenth notes but freeze when the music is in 6/8, changes meter, or hides a sixteenth rest or a tie? These {NPAGES} no-prep {TITLE} (Level 3) give grade {GRADES_TXT} students the next step: they write the count under every note and rest, from 6/8, 9/8 and 12/8 to mixed meter, sixteenth rests and ties. {NPAGES} worksheets in order of difficulty, each with 6 counting lines, plus answer keys. Great for band, orchestra, choir and general music.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
• Cover and teacher notes with a unit guide and page list (2 pages)
• Student reference pages: how to count compound meter; sixteenth rests, ties and mixed meter, with worked examples (2 pages)
• {NPAGES} worksheets with 6 counting lines on each, in order of difficulty ({NPAGES} pages)
• Answer keys for all {NPAGES} worksheets, two worksheets per page, with every count written in ({N_KEYPAGES} pages)
• Terms of use, credits and a thank-you page (1 page)

THE 7 UNITS
1. Compound meter: 6/8 pulses, rests, dotted rhythms and ties (worksheets 1-2)
2. 9/8 and 12/8: three and four pulses (3)
3. 6/8 with sixteenth notes (4)
4. Mixed meter: the time signature changes at the barline, 3/4 and 6/8 and more (5-6)
5. Sixteenth rests and ties in 2/4, 3/4 and 4/4 (7-8)
6. Sixteenth rests and ties in 6/8 and 9/8 (9)
7. Challenge: every meter and every skill in one worksheet (10)

HOW IT WORKS
Students check the time signature of each measure, then write the count in the box under each note or rest at the place where it begins. Compound meter is counted 1 la li 2 la li; simple meter is counted 1 e & a 2 e & a. A tied note is counted in (parentheses) because it is not played again. {n_ex} of the {NPAGES} worksheets start with a worked example line. Rhythms are written on a one-line staff so the focus stays on counting, not pitch. Every line is built by code so that each measure adds up to its time signature, and each answer key is built from the same data as its worksheet. Use for warm-ups, homework, quizzes, sub plans, or before sight-reading music in 6/8, 9/8, 12/8 or with changing time signatures.

GOOD TO KNOW
• Grades {GRADES_TXT}. Stand-alone, and the next step after Rhythm Reading Worksheets, Level 2 for students who can already count sixteenth notes.
• Compound meter is counted 1 la li 2 la li; a sixteenth between two eighth positions is counted &. The counting is explained on the reference pages.
• Print in black and white; the answer keys use one accent color.
• No songs, lyrics or copyrighted characters.

Part of the Rhythm Reading Worksheets series. Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this resource.
Follow the Hudson Beat store for new music resources every week.
"""
    up = f"""# UPLOAD: {TITLE}, Level 3 (TpT 171)

These fields follow the order of TpT's "Add a resource" form. Evergreen item: list any time. Follow-on to the live items 112 and 116 (Rhythm Reading Worksheets, Levels 1 and 2).

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL_PAGES} pages, US Letter.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages (compound-meter reference, worksheet 3, worksheet 5, worksheet 7; no answer key page).

## 1. Title

```
{LISTING_TITLE}
```

## 2. Description

```
{desc}```

## 3. Grades

5, 6, 7, 8, 9 (TpT takes four grade boxes: 6th, 7th, 8th and 9th are selected in tpt.json; grade 5 is in the title and description)

## 4. Subjects

- Music
- Instrumental Music

## 5. Resource type

- Worksheets
- Printables
- Activities
- Homework

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Pr4.2 (understanding the elements of music, including rhythm and meter), grades {GRADES_TXT}. Optional.

## 7. Price

**$5** ({TOTAL_PAGES}-page classroom single, owner range $4.50–6.50).

## 8. Free or paid / preview

Paid. Preview PDF: the compound-meter reference page, worksheet 3 (9/8 and 12/8), worksheet 5 (mixed meter) and worksheet 7 (sixteenth rests), all watermarked. The images show real student pages only and no answer key page.

## 9. Before you publish

- [ ] Nothing seasonal in the listing; it can go live right away.
- Open owner questions: (1) Logo beside HUDSON BEAT (see tpt/STYLE.md). (2) Compound meter is counted 1 la li 2 la li (a sixteenth between two eighths as &); the teacher notes say that students who count 1 2 3 4 5 6 can write the numbers instead.
"""
    tj = {"price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
          "grades": ["6th-grade", "7th-grade", "8th-grade", "9th-grade"], "subjects": ["Music", "Instrumental Music"],
          "tags": ["Worksheets", "Printables", "Activities", "Homework"], "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
          "files": {"product": os.path.basename(PDF), "preview": os.path.basename(PREVIEW_PDF), "thumb1": "cover.png",
                    "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"}}
    return up, tj


def build():
    os.makedirs(BUILD, exist_ok=True)
    all_exs = make_exercises()
    problems = verify_data(all_exs)
    if problems:
        print("\n".join(problems))
        sys.exit("data check failed; not rendering")
    shots_html = []
    for kind, i in PREVIEW_SHOTS:
        shots_html.append(wm_page(ref_page_1()) if kind == "ref1" else wm_page(ref_page_2()) if kind == "ref2" else worksheet_page(i, all_exs[i], True))
    shots_html.append(worksheet_page(6, all_exs[6]))      # un-watermarked worksheet 7: the page mock-up on the cover
    prev = write("preview.html", html_doc(preview_pages(all_exs), "Preview"))
    shots = write("shots.html", html_doc(shots_html, "shots"))
    full = write("resource.html", html_doc(full_pages(all_exs, "sh6.png"), TITLE))
    render([{"html": prev, "pdf": PREVIEW_PDF}, {"html": shots, "pdf": os.path.join(BUILD, "shots.pdf")}])
    names = []
    for n in range(len(shots_html)):
        subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(n + 1), "-l", str(n + 1), "-singlefile", os.path.join(BUILD, "shots.pdf"),
                        os.path.join(BUILD, f"sh{n + 1}")], check=True)
        names.append(f"sh{n + 1}.png")
    render([{"html": full, "pdf": PDF}])
    sq = [write("cover.html", cover_square(names[5])), write("p1.html", preview_square_1([names[2], names[3], names[4]])),
          write("p2.html", preview_square_2([names[0], names[1]])), write("p3.html", preview_square_3(all_exs))]
    outs = [COVER_PNG] + PREVIEW_PNGS
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, outs)])
    up, tj = listing_text(all_exs)
    with open(UPLOAD, "w") as f:
        f.write(up)
    with open(TPT_JSON, "w") as f:
        json.dump(tj, f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")


# ------------------------------------------------------------------ checks
from fractions import Fraction as Fr

WHOLE = {"whole": Fr(1), "half": Fr(1, 2), "quarter": Fr(1, 4), "eighth": Fr(1, 8), "sixteenth": Fr(1, 16)}


def expected_count(meter, pos):
    """Second method: pos = position in the measure as a fraction of a whole note."""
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


def verify_data(all_exs):
    """Checks on the in-memory data: structure, bar sums, counts (second method), ties, layout, coverage."""
    errs = []
    for name in ALL_CELLS:
        toks = parse_cell(name)
        if any(d and k == "sixteenth" for k, _, d, _ in toks):
            errs.append(f"cell {name}: dotted sixteenth")
        if any(r and d and k not in ("quarter", "half") for k, r, d, _ in toks):
            errs.append(f"cell {name}: dotted rest of an odd value")
        comp = name in COMP_BASIC + COMP_16 + COMP_16R + COMP_TIE + COMP_MULTI
        if cell_u(name) % (6 if comp else 4):
            errs.append(f"cell {name}: length {cell_u(name)} does not fill whole groups")
    for pi, exs in enumerate(all_exs):
        spec = PAGES[pi]
        if len(exs) != PER_PAGE:
            errs.append(f"page {pi + 1}: {len(exs)} exercises")
        nbar = 0
        used = set()
        for ex in list(exs) + ([example_ex(pi)] if example_ex(pi) else []):
            if len(ex.meters) != len(ex.measures):
                errs.append(f"{ex.id}: meters/measures mismatch")
            xs, bars, tsx, first = exercise_geometry(ex)
            flat = [t for ms in ex.measures for t in ms]
            if ex.page and not line_fits(ex.meters, ex.measures):
                errs.append(f"{ex.id}: line does not fit its width or is too sparse")
            for k, t in enumerate(flat):
                if t.tie_next and (k + 1 >= len(flat) or not flat[k + 1].tied or t.rest or flat[k + 1].rest):
                    errs.append(f"{ex.id}: tie from token {k + 1} does not reach a note")
                if t.tied and (k == 0 or not flat[k - 1].tie_next):
                    errs.append(f"{ex.id}: tied token {k + 1} has no tie before it")
                if t.tied and (flat[k - 1].kind != t.kind and not (flat[k - 1].kind and t.kind)):
                    errs.append(f"{ex.id}: tie between odd tokens")
            if ex.page:
                nbar += sum(1 for mi in range(len(ex.measures) - 1) if ex.measures[mi][-1].tie_next)
                used.update(nm for names in ex.cells for nm in names)
            prev_x = None
            for mi, toks in enumerate(ex.measures):
                meter = ex.meters[mi]
                pos = Fr(0)
                for ti, t in enumerate(toks):
                    d = WHOLE[t.kind] * (Fr(3, 2) if t.dot else 1)
                    if t.dot and t.kind == "sixteenth":
                        errs.append(f"{ex.id}: dotted sixteenth")
                    if t.dur != d * 16:
                        errs.append(f"{ex.id} m{mi + 1} t{ti + 1}: dur {t.dur} != {d * 16}")
                    if t.start != pos * 16:
                        errs.append(f"{ex.id} m{mi + 1} t{ti + 1}: start {t.start} != {pos * 16}")
                    want = expected_count(meter, pos)
                    if t.count != want:
                        errs.append(f"{ex.id} m{mi + 1} t{ti + 1}: count {t.count!r}, expected {want!r}")
                    pos += d
                if pos != meter_whole(meter):
                    errs.append(f"{ex.id} m{mi + 1}: durations add to {pos}, {meter} needs {meter_whole(meter)}")
                if all(t.rest for t in toks):
                    errs.append(f"{ex.id} m{mi + 1}: a measure of only rests")
                m0, m1 = bars[mi]
                for ti, x in enumerate(xs[mi]):
                    if prev_x is not None and x - prev_x < BOX_W + 2:
                        errs.append(f"{ex.id}: count boxes {x - prev_x:.1f}pt apart (need {BOX_W + 2:.0f})")
                    prev_x = x
                    if not (m0 + 4 < x - BOX_W / 2 and x + BOX_W / 2 < m1 - 3):
                        errs.append(f"{ex.id} m{mi + 1}: token {ti + 1} leaves its measure box")
                    if x + 2.4 * S >= m1 - 2.5:
                        errs.append(f"{ex.id} m{mi + 1}: token {ti + 1} too close to the barline")
        if nbar < spec["min_bar"]:
            errs.append(f"page {pi + 1}: only {nbar} barline ties, need {spec['min_bar']}")
        if len([f_ for f_ in spec["featured"] if f_ in used]) < spec["need"]:
            errs.append(f"page {pi + 1}: only {len([f_ for f_ in spec['featured'] if f_ in used])} featured rhythms used, need {spec['need']}")
        lines_meters = [tuple(e.meters) for e in exs]
        if lines_meters != [tuple(m) for m in spec["lines"]]:
            errs.append(f"page {pi + 1}: line meters differ from the page spec")
        sigs = [[[(t.kind, t.rest, t.dot, t.tie_next) for t in m] for m in e.measures] for e in exs]
        if len({str(s_) for s_ in sigs}) != len(sigs):
            errs.append(f"page {pi + 1}: two identical lines")
    flat_all = [(ex, t) for exs in all_exs for ex in exs for ms in ex.measures for t in ms]
    metersets = {m for exs in all_exs for ex in exs for m in ex.meters}
    for m in METERS:
        if m not in metersets:
            errs.append(f"meter {m} never used")
    if not any(len(set(ex.meters)) > 1 for exs in all_exs for ex in exs):
        errs.append("no mixed-meter line")
    if not any(t.kind == "sixteenth" and t.rest for _, t in flat_all):
        errs.append("no sixteenth rests in the book")
    if not any(t.tied and t.kind == "sixteenth" for _, t in flat_all) or not any(t.tie_next and t.kind == "sixteenth" for _, t in flat_all):
        errs.append("no ties with sixteenth notes")
    if not any(t.rest and t.dot for _, t in flat_all):
        errs.append("no dotted rest")
    for pi in (3, 8):
        if not any(t.kind == "sixteenth" for ex in all_exs[pi] for ms in ex.measures for t in ms if ex.meters[ex.measures.index(ms)] in COMPOUND):
            errs.append(f"page {pi + 1}: no sixteenth notes in compound meter")
    return errs


def ex_blocks(html):
    return re.findall(r'<svg [^>]*data-ex="[^"]+"[^>]*>.*?</svg>', html, re.S)


def attr(tag, name):
    m = re.search(rf'\b{name}="([^"]*)"', tag)
    return m.group(1) if m else None


def verify_svg(block, fname):
    """Notation checks straight from one rendered SVG. Returns (errors, tokens, rests, notes, ties)."""
    from html import unescape
    errs = []
    head = re.match(r"<svg [^>]*>", block).group(0)
    eid, mode = attr(head, "data-ex"), attr(head, "data-mode")
    w, h, y0 = float(attr(head, "data-w")), float(attr(head, "data-h")), float(attr(head, "data-y0"))
    tag = f"{fname} {eid} ({mode})"
    meas_chunks = block.split('<g class="meas"')[1:]
    n_meas = len(meas_chunks)
    if len(re.findall(r'class="staff"', block)) != 1:
        errs.append(f"{tag}: staff line count")
    bars = [float(x) for x in re.findall(r'<line class="bar" x1="([\d.]+)"', block)]
    if len(bars) != n_meas - 1:
        errs.append(f"{tag}: {len(bars)} inner barlines for {n_meas} measures")
    if len(re.findall(r'class="barend1"', block)) != 1 or len(re.findall(r'class="barend2"', block)) != 1:
        errs.append(f"{tag}: final double barline missing")
    for m in re.finditer(r'<line class="(bar\w*)" x1="([\d.]+)" y1="([\d.]+)" x2="[\d.]+" y2="([\d.]+)" stroke="#000" stroke-width="([\d.]+)"', block):
        cls, x, ya, yb, sw = m.groups()
        x, ya, yb, sw = float(x), float(ya), float(yb), float(sw)
        if x + sw / 2 > w or x - sw / 2 < 0:
            errs.append(f"{tag}: {cls} at x={x} clipped by the viewBox (width {w})")
        if abs((yb - ya) - 4 * S) > 0.01 or abs(ya - (y0 - 2 * S)) > 0.01:
            errs.append(f"{tag}: {cls} does not span the staff")
    # ---- time signatures: one before the first measure, one before every measure whose meter differs from the one before
    body = block
    ts_groups = re.findall(r'<g class="tsg" data-meter="([^"]+)">(.*?)</g>', body, re.S)
    meas_meters = [attr(c.split(">")[0], "data-meter") for c in [' ' + ch for ch in meas_chunks]]
    want_ts = [meas_meters[0]] + [meas_meters[i] for i in range(1, n_meas) if meas_meters[i] != meas_meters[i - 1]]
    if [m for m, _ in ts_groups] != want_ts:
        errs.append(f"{tag}: time signatures drawn {[m for m, _ in ts_groups]}, expected {want_ts}")
    for m, inner in ts_groups:
        n, d = (int(v) for v in m.split("/"))
        want = [f"{DIGIT + int(c):X}" for c in str(n)] + [f"{DIGIT + int(c):X}" for c in str(d)]
        got = re.findall(r'class="ts"[^>]*>&#x([0-9A-F]+);', inner)
        if got != want:
            errs.append(f"{tag}: time signature glyphs {got}, expected {want} for {m}")
    # ---- tokens
    toks_all = []
    ntok = nrest = nnote = 0
    first_x_of_measure, last_x_of_measure = [], []
    for mi, chunk in enumerate(meas_chunks):
        chunk = chunk.split('</g><g class="tsg"')[0].split('</g><g class="meas"')[0]
        meter = meas_meters[mi]
        toks, stems = [], []
        pos = Fr(0)
        for tm in re.finditer(r'<g class="tok"([^>]*)>(.*?)</g>', chunk, re.S):
            ta, inner = tm.groups()
            kind, rest, dot = attr(ta, "data-kind"), int(attr(ta, "data-rest")), int(attr(ta, "data-dot"))
            count, tie, tied, x = attr(ta, "data-count"), int(attr(ta, "data-tie")), int(attr(ta, "data-tied")), float(attr(ta, "data-x"))
            ntok += 1
            nrest += rest
            nnote += 1 - rest
            if kind not in WHOLE:
                errs.append(f"{tag}: unknown kind {kind}")
                continue
            glyphs = [int(c, 16) for c in re.findall(r'class="(?:gl|dot)"[^>]*>&#x([0-9A-F]+);', inner)]
            has_dot_glyph = bool(re.search(r'class="dot"', inner))
            stem = re.search(r'<line class="stem" x1="([\d.]+)" y1="([\d.]+)" x2="[\d.]+" y2="([\d.]+)" stroke="#000" stroke-width="([\d.]+)"', inner)
            main = [c for c in glyphs if c != DOT_GLYPH]
            if rest:
                if main != [REST_GLYPH[kind]]:
                    errs.append(f"{tag} m{mi + 1}: rest glyph {main} for a {kind} rest")
                if stem or tie or tied:
                    errs.append(f"{tag} m{mi + 1}: a rest has a stem or a tie")
                if dot and kind not in ("quarter", "half"):
                    errs.append(f"{tag} m{mi + 1}: dotted {kind} rest")
            elif stem:
                if kind not in ("eighth", "sixteenth") or main != [HEAD_GLYPH[kind]]:
                    errs.append(f"{tag} m{mi + 1}: stem-line note is not a beamed eighth or sixteenth head")
                sx, sy1, sy2, ssw = (float(v) for v in stem.groups())
                if abs((sx + ssw / 2) - (x + HEAD_W["quarter"] * S / 2)) > 0.05:
                    errs.append(f"{tag} m{mi + 1}: stem not on the right edge of the head (up stem)")
                if not sy2 < sy1:
                    errs.append(f"{tag} m{mi + 1}: stem does not point up")
                stems.append((sx, ssw, sy2))
            elif main != [NOTE_GLYPH[kind]]:
                errs.append(f"{tag} m{mi + 1}: note glyph {main} for a {kind} note")
            if bool(dot) != has_dot_glyph:
                errs.append(f"{tag} m{mi + 1}: dot flag {dot} but dot glyph {has_dot_glyph}")
            shown = re.search(r'class="cnt"[^>]*>([^<]*)<', inner)
            shown = unescape(shown.group(1)) if shown else None
            box = re.search(r'class="box"', inner)
            want_shown = f"({count})" if tied else count
            if mode == "ws":
                if shown is not None or not box:
                    errs.append(f"{tag} m{mi + 1}: worksheet token must have an empty box and no number")
            elif mode == "fill":
                if not box or shown != want_shown:
                    errs.append(f"{tag} m{mi + 1}: filled box shows {shown!r}, expected {want_shown!r}")
            elif shown != want_shown:
                errs.append(f"{tag} m{mi + 1}: key shows {shown!r}, expected {want_shown!r}")
            try:
                want = expected_count(meter, pos)
            except KeyError:
                want = None
                errs.append(f"{tag} m{mi + 1}: no count for position {pos} in {meter}")
            if want is not None and count != want:
                errs.append(f"{tag} m{mi + 1}: written count {count!r} but the note starts at {pos}: expected {want!r}")
            toks.append((kind, rest, dot, tie, tied, x, pos))
            pos += WHOLE[kind] * (Fr(3, 2) if dot else 1)
        if pos != meter_whole(meter):
            errs.append(f"{tag} m{mi + 1}: measure adds up to {pos}, {meter} needs {meter_whole(meter)}")
        # beams, recomputed from the tokens: groups per dotted quarter (compound) or quarter (simple); sixteenth levels and stubs
        grp = Fr(3, 8) if meter in COMPOUND else Fr(1, 4)
        runs, cur = [], []
        for i, (kind, rest, dot, tie, tied, x, st) in enumerate(toks):
            if kind in ("eighth", "sixteenth") and not rest:
                if cur and int(toks[cur[-1]][6] / grp) != int(st / grp):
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
        toks_all.append(toks)
        if toks:
            first_x_of_measure.append(toks[0][5])
            last_x_of_measure.append(toks[-1][5])
        if any(t[5] - BOX_W / 2 < 0 or t[5] + BOX_W / 2 > w for t in toks):
            errs.append(f"{tag} m{mi + 1}: a count box leaves the picture")
    # inner barlines lie between the last token of a measure and the first of the next, clear of both count boxes
    for i, bx in enumerate(bars):
        if i + 1 < len(last_x_of_measure) + 0 and i + 1 < len(first_x_of_measure):
            if bx < last_x_of_measure[i] + BOX_W / 2 + 1 or bx > first_x_of_measure[i + 1] - BOX_W / 2 - 1:
                errs.append(f"{tag}: barline {i + 1} at x={bx} touches a count box")
    # a changed time signature sits between its barline and the first token of its measure
    ts_x = [[float(v) for v in re.findall(r'class="ts"[^>]*x="([\d.]+)"', inner)] or [float(v) for v in re.findall(r'x="([\d.]+)"[^>]*class="ts"', inner)] for _, inner in ts_groups]
    ts_x = [[float(v) for v in re.findall(r'<text class="ts" x="([\d.]+)"', inner)] for _, inner in ts_groups]
    changed = [i for i in range(1, n_meas) if meas_meters[i] != meas_meters[i - 1]]
    for k, mi in enumerate(changed):
        xs_ = ts_x[k + 1]
        n, d = (int(v) for v in meas_meters[mi].split("/"))
        right = max(xs_) + DIGIT_W * S
        if min(xs_) < bars[mi - 1] + 1 or right > first_x_of_measure[mi] - BOX_W / 2 - 1:
            errs.append(f"{tag}: changed time signature of measure {mi + 1} is not clear of the barline and the first count box")
    # ---- ties
    flat = [t for ms in toks_all for t in ms]
    index = {(mi, ti): k for k, (mi, ti) in enumerate((mi, ti) for mi, ms in enumerate(toks_all) for ti in range(len(ms)))}
    arcs = re.findall(r'<path class="tie" data-from="(\d+):(\d+)" data-to="(\d+):(\d+)" d="([^"]+)"', block)
    want_ties = [k for k, t in enumerate(flat) if t[3]]
    if len(arcs) != len(want_ties):
        errs.append(f"{tag}: {len(arcs)} tie arcs drawn, {len(want_ties)} tie flags")
    for a, b, c, d_, dpath in arcs:
        ka, kb = index[(int(a), int(b))], index[(int(c), int(d_))]
        if kb != ka + 1:
            errs.append(f"{tag}: tie joins tokens {ka + 1} and {kb + 1}, which are not neighbours")
            continue
        t1, t2 = flat[ka], flat[kb]
        if t1[1] or t2[1]:
            errs.append(f"{tag}: tie touches a rest")
        if not (t1[3] and t2[4]):
            errs.append(f"{tag}: tie flags missing on its two notes")
        nums = [float(v) for v in re.findall(r"-?\d+\.?\d*", dpath)]
        if len(nums) == 28:   # split tie across a changed time signature: two lens arcs
            sx, sy, ex_, ey = nums[0], nums[1], nums[20], nums[21]
            ctrl_y = [nums[i] for i in (3, 5, 9, 11, 17, 19, 23, 25)]
            if abs(nums[7] - sy) > 0.01 or abs(nums[15] - sy) > 0.01:
                errs.append(f"{tag}: split tie arcs are not level")
        else:
            sx, sy, ex_, ey = nums[0], nums[1], nums[6], nums[7]
            ctrl_y = [nums[3], nums[5], nums[9], nums[11]]
        hw1, hw2 = HEAD_W[t1[0]] * S, HEAD_W[t2[0]] * S
        if not (t1[5] - hw1 / 2 <= sx <= t1[5] + hw1 / 2 + 0.2):
            errs.append(f"{tag}: tie starts at x={sx}, not on head {ka + 1}")
        if not (t2[5] - hw2 / 2 - 0.2 <= ex_ <= t2[5] + hw2 / 2):
            errs.append(f"{tag}: tie ends at x={ex_}, not on head {kb + 1}")
        if abs(sy - ey) > 0.01 or sy <= y0 + 0.5 * S:
            errs.append(f"{tag}: tie ends are not just below the heads (stems up)")
        if min(ctrl_y) < sy:
            errs.append(f"{tag}: tie curves towards the stems, expected below the heads")
        depth = 0.75 * (max(ctrl_y) - sy) + sy
        if depth + 1 > y0 + BOX_DY - 1:
            errs.append(f"{tag}: tie arc reaches the count box")
        if mode == "key" and depth + 1 > y0 + 26 - 11.5:
            errs.append(f"{tag}: tie arc touches the written count")
    # nothing leaves the picture; rests clear of the count boxes
    for m in re.finditer(r'<text class="(?:gl|dot|ts)" x="([\d.]+)"', block):
        if float(m.group(1)) < 0 or float(m.group(1)) > w:
            errs.append(f"{tag}: a glyph starts outside the picture")
    for m in re.finditer(r'<rect class="box" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', block):
        x, y, bw, bh = (float(v) for v in m.groups())
        if x < 0 or x + bw > w or y + bh + 0.5 > h:
            errs.append(f"{tag}: a count box is clipped by the picture")
        if y < y0 + 2 * S + 2:
            errs.append(f"{tag}: a count box touches the lowest rest ink")
    return errs, ntok, nrest, nnote, len(arcs)


def verify_html():
    errs = []
    p = os.path.join(BUILD, "resource.html")
    if not os.path.exists(p):
        return ["build/resource.html missing: run gen.py first"], 0, 0, 0, 0
    html = open(p).read()
    blocks = ex_blocks(html)
    ws, key = {}, {}
    tt = nt = nn = nties = 0
    for b in blocks:
        e, ntok, nrest, nnote, nt_ = verify_svg(b, "resource.html")
        errs += e
        head = re.match(r"<svg [^>]*>", b).group(0)
        eid, mode = attr(head, "data-ex"), attr(head, "data-mode")
        if not eid.startswith("0.") and not eid.startswith("1.") or (eid.startswith("1.") and 'class="ex"' in head):
            (ws if mode == "ws" else key)[eid] = b
            if mode == "key":
                tt += ntok
                nt += nrest
                nn += nnote
                nties += nt_
    if len(ws) != N_LINES or len(key) != N_LINES:
        errs.append(f"html has {len(ws)} worksheet lines and {len(key)} key lines, expected {N_LINES} each")

    def toks_of(b):
        return [(attr(t, "data-kind"), attr(t, "data-rest"), attr(t, "data-dot"), attr(t, "data-count"), attr(t, "data-tie"), attr(t, "data-tied"), attr(t, "data-x"))
                for t in re.findall(r'<g class="tok"[^>]*>', b)]

    def meters_of(b):
        return re.findall(r'<g class="meas" data-ex="[^"]*" data-meter="([^"]+)"', b)
    for eid in ws:
        if eid in key and (toks_of(ws[eid]) != toks_of(key[eid]) or meters_of(ws[eid]) != meters_of(key[eid])):
            errs.append(f"{eid}: worksheet and answer key rhythms differ")
    return errs, tt, nt, nn, nties


def text_of(html):
    t = re.sub(r"<style.*?</style>", " ", html, flags=re.S)
    t = re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    from html import unescape
    return re.sub(r"\s+", " ", unescape(t))


GRAMMAR = [
    (r"(?<![\d½/.])1 (beats|counts|measures)\b", "plural after 1"),
    (r"(?<!\d)½ (beats|counts)\b", "plural after ½"),
    (r"(?<![/\d])\b(?:[2-9]|[1-9]\d+) (beat|count|measure|note|rest)(?![a-z])", "singular after a number above 1"),
    (r"\b1½ (beat|count)(?![a-z])", "singular after 1½"),
    (r"\ba (?!one\b|unit\b|use)(eighth|a|e|i|o|u)\w*\b", "'a' before a vowel sound"),
    (r"\ban (quarter|half|whole|dotted|tied|beamed)\b", "'an' before a consonant sound"),
    (r"\b([A-Za-z]{2,}) \1\b", "repeated word"),
]


def grammar_errors(text, where):
    errs = []
    for pat, why in GRAMMAR:
        for m in re.finditer(pat, text, re.I):
            ctx = text[max(0, m.start() - 25): m.end() + 25]
            if why == "repeated word" and m.group(1).lower() in ("that", "had", "preview"):
                continue
            errs.append(f"{where}: grammar ({why}): '...{ctx}...'")
    return errs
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
        const sq = document.querySelector('.sq'); const sr = R(sq);
        const els = [...document.querySelectorAll('.chk')];
        for (const e of els) {
          const r = R(e); const edge = e.dataset.edge;
          if (!edge && (r.left < 24 || r.right > 976 || r.top < 12 || r.bottom > 976)) errs.push('too close to the image edge: ' + name(e) + ' ' + [r.left, r.top, r.right, r.bottom].map(v => Math.round(v)).join(','));
          if (e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).display !== 'inline') errs.push('text wider than its box: ' + name(e));
          if (e.scrollHeight > e.clientHeight + 1 && /(shot|card|hero|blk)/.test(e.className)) errs.push('content taller than its box: ' + name(e));
          for (const img of e.querySelectorAll('img')) { const ir = R(img); const er = R(e); if (ir.bottom > er.bottom + 0.5 || ir.right > er.right + 0.5 || img.naturalWidth === 0) errs.push('image cut by its frame: ' + name(e)); }
        }
        for (let i = 0; i < els.length; i++) for (let k = i + 1; k < els.length; k++) {
          const a = els[i], b = els[k]; if (a.contains(b) || b.contains(a)) continue;
          const g = gap(R(a), R(b)); if (g < 10) errs.push('elements closer than 10px (' + Math.round(g) + '): ' + name(a) + ' | ' + name(b));
        }
        for (const p of els) for (const c of els) { if (p !== c && p.contains(c)) { const pr = R(p), cr = R(c); const m = Math.min(cr.left - pr.left, pr.right - cr.right, cr.top - pr.top, pr.bottom - cr.bottom); if (m < 14) errs.push('child has less than 14px padding inside its parent (' + Math.round(m) + '): ' + name(c) + ' in ' + name(p)); } }
        for (const s of document.querySelectorAll('svg')) { const r = R(s); const par = s.parentElement ? R(s.parentElement) : r; if (r.right > par.right + 0.5 || r.left < par.left - 0.5) errs.push('svg wider than its parent'); }
      } else {
        for (const pg of document.querySelectorAll('.page')) {
          const pr = R(pg);
          if (pg.scrollHeight > pg.clientHeight + 1) errs.push('page content overflows (page ' + (1 + [...document.querySelectorAll('.page')].indexOf(pg)) + ' ' + pg.dataset.kind + '): ' + (pg.scrollHeight - pg.clientHeight) + 'px');
          const kids = [...pg.children].filter(c => !c.classList.contains('wm'));
          for (let i = 1; i < kids.length; i++) if (R(kids[i]).top < R(kids[i - 1]).bottom - 0.5) errs.push('overlap between blocks on a page: ' + name(kids[i - 1]) + ' | ' + name(kids[i]));
          const f = pg.querySelector('.foot'); if (f && R(f).bottom > pr.bottom - 0.3 * 96 + 2) errs.push('footer too low on page ' + (1 + [...document.querySelectorAll('.page')].indexOf(pg)));
          for (const s of pg.querySelectorAll('svg.ex, svg.rf')) { const r = R(s); if (Math.abs(r.width - parseFloat(s.dataset.w) * 96 / 72) > 2 && !s.closest('.keyblock')) errs.push('exercise squeezed to ' + Math.round(r.width) + 'px on page ' + (1 + [...document.querySelectorAll('.page')].indexOf(pg))); if (r.left < pr.left + 0.45 * 96 || r.right > pr.right - 0.45 * 96) errs.push('exercise outside the page margins'); if (r.bottom > (f ? R(f).top : pr.bottom) + 0.5) errs.push('exercise runs into the footer'); }
          for (const e of pg.querySelectorAll('.refcell, td, th, .tag, .top, li, p')) { if (e.scrollWidth > e.clientWidth + 1) errs.push('text clipped in ' + name(e)); }
          const lines = [...pg.querySelectorAll('svg.ex')]; for (let i = 1; i < lines.length; i++) if (R(lines[i]).top < R(lines[i - 1]).bottom - 0.5) errs.push('two exercise lines overlap');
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


def verify_files():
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
        n = i + 1
        if P_WS0 <= n < P_KEY0 and f"WORKSHEET {n - P_WS0 + 1}" not in t.upper().replace("\n", " "):
            errs.append(f"PDF page {n}: worksheet heading missing")
        if P_KEY0 <= n < P_TERMS and "ANSWER KEY" not in t.upper():
            errs.append(f"PDF page {n}: answer key heading missing")
        if n == P_COVER and (f"{TOTAL_PAGES} PAGES" not in t.upper() or f"{NPAGES} WORKSHEETS" not in t.upper()):
            errs.append("PDF cover page: page or worksheet count missing")
    prev = PdfReader(PREVIEW_PDF)
    txt = " ".join(prev.pages[i].extract_text() for i in range(4))
    if txt.count("PREVIEW") < 4:
        errs.append("preview PDF: watermark missing on some pages")
    for i in range(4):
        t = prev.pages[i].extract_text() or ""
        if "ANSWER KEY" in t.upper() and "Answer key on page" not in t:
            errs.append(f"preview PDF page {i + 1}: is an answer key page")
    for pth in (os.path.join(BUILD, n) for n in ("preview.html", "shots.html", "p1.html", "p2.html", "p3.html", "cover.html")):
        if os.path.exists(pth):
            h_ = open(pth).read()
            if 'class="keyblock"' in h_ or 'data-kind="key"' in h_:
                errs.append(f"{os.path.basename(pth)} contains an answer key block")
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
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    else:
        title = m.group(1).strip()
        if len(title) > 80:
            errs.append(f"UPLOAD.md: title is {len(title)} chars (max 80)")
        if not title.startswith("Rhythm Reading Worksheets") or "Level 3" not in title:
            errs.append("UPLOAD.md: title must lead with 'Rhythm Reading Worksheets' and say 'Level 3'")
    for need in ("$5", f"{TOTAL_PAGES} pages", f"{NPAGES} worksheets", "leave a rating", "Follow the Hudson Beat store", f"{N_KEYPAGES} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    low = up.lower()
    for bad in ("checked by hand", "handmade", "classroom-tested", "bestseller", "best-selling", "ai tools", "created with the help"):
        if bad in low:
            errs.append(f"UPLOAD.md: says '{bad}'")
    errs += grammar_errors(text_of(up), "UPLOAD.md")
    tj = json.load(open(TPT_JSON))
    tags, subs = set(load_json("TAG-OPTIONS.json")["options"]), set(load_json("SUBJECT-OPTIONS.json"))
    if not 1 <= len(tj["tags"]) <= 6 or any(t not in tags for t in tj["tags"]):
        errs.append(f"tpt.json tags invalid: {tj['tags']}")
    if not 1 <= len(tj["subjects"]) <= 3 or any(s not in subs for s in tj["subjects"]):
        errs.append(f"tpt.json subjects invalid: {tj['subjects']}")
    if tj["grades"] != ["6th-grade", "7th-grade", "8th-grade", "9th-grade"]:
        errs.append("tpt.json grades must be 6th-9th (four boxes)")
    if tj.get("pages") != TOTAL_PAGES or TOTAL_PAGES != 20:
        errs.append(f"tpt.json pages {tj.get('pages')} != {TOTAL_PAGES} (must be 20)")
    for slot, fn in tj["files"].items():
        if not os.path.exists(os.path.join(HERE, fn)):
            errs.append(f"tpt.json file {slot}: {fn} missing")
    if tj["price"] != PRICE:
        errs.append(f"tpt.json price should be {PRICE}")
    return errs


def check():
    all_exs = make_exercises()
    errs = verify_data(all_exs)
    e2, ntok, nrest, nnote, nties = verify_html()
    errs += e2
    for n in ("preview.html", "shots.html", "cover.html", "p1.html", "p2.html", "p3.html"):
        p = os.path.join(BUILD, n)
        if not os.path.exists(p):
            errs.append(f"build/{n} missing: run gen.py first")
            continue
        for b in ex_blocks(open(p).read()):
            errs += verify_svg(b, n)[0]
    for n in ("resource.html", "preview.html", "p1.html", "p2.html", "p3.html", "cover.html"):
        p = os.path.join(BUILD, n)
        if os.path.exists(p):
            errs += grammar_errors(text_of(open(p).read()), n)
    errs += verify_files()
    errs += layout_check()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        sys.exit(1)
    nmeas = sum(len(ex.measures) for exs in all_exs for ex in exs)
    print(f"CHECK OK: {N_LINES} exercises, {nmeas} measures, {ntok} tokens ({nnote} notes, {nrest} rests, {nties} ties) in the rendered key; "
          f"every measure adds up to its own time signature; counts, stems, beams (incl. sixteenth beams and stubs), ties, rests, time signatures and barlines recomputed from the rendered SVG; "
          f"worksheets and keys match; layout, padding and clipping ok on cover, previews and every page; grammar ok; PDF {TOTAL_PAGES} Letter pages, preview 4 (no answer key), "
          f"fonts embedded; images 2000x2000 with clear edges; UPLOAD.md and tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
