#!/usr/bin/env python3
"""Band Rhythm Counting Worksheets, Level 2 (TpT 163): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify rhythms, counts, notation (from the rendered SVG), layout, clipping, pages, fonts, files

Structure copied from tpt/037-band-rhythm-counting-worksheets/gen.py and extended with ties, syncopation, cut time (2/2) and 6/8.
Every exercise is one `Ex` object: measures of tokens (note or rest, kind, dot, tie flags, start, duration). The worksheet and the
answer key are drawn from the same object; the written-in count of each token is computed from its start time and the meter.
`--check` does not trust that data: it parses the rendered HTML/SVG, re-adds every measure with exact fractions, recomputes every
count with a second method, and checks stems, beams, ties (curved arcs between two note heads), rests, barlines and clipping.

Counting conventions used throughout (stated on the reference pages):
  4/4, 3/4, 2/4   1 & 2 & 3 & 4 &   (quarter note = 1 beat; an eighth note on the "and" is written &)
  2/2 cut time    1 & 2 &           (2 beats a measure, half note = 1 beat, so a quarter note is half a beat: it gets a number or an &)
  6/8             1 2 3 4 5 6       (eighth note = 1 count; the same style as Level 1)
  tie             only the first note of a tie is played; the count of the tied-to note is written in (parentheses)
"""
import json
import os
import random
import re
import subprocess
import sys
from dataclasses import dataclass
from fractions import Fraction as F
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "band-rhythm-counting-worksheets-level-2"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#2B65D9"   # cobalt blue: not used by the 12 latest covers (purple, green, teal, copper, red-orange, navy, aubergine, gold, raspberry, olive, slate, crimson) nor by 037 (teal)
TITLE = "Band Rhythm Counting Worksheets"
LISTING_TITLE = "Band Rhythm Counting Worksheets Level 2 | Ties, Syncopation, Cut Time, 6/8"

S = 7.0              # staff space in pt on worksheets
SVG_W = 540.0        # exercise width in pt (7.5 in)
STAFF_X0 = 22.0
FIRST_BAR = 50.0     # where the first measure starts (after label + time signature)
Y0 = 31.0            # staff line y inside a worksheet exercise svg
BOX_W, BOX_H = 20.0, 19.0
BOX_DY = 16.0        # top of the count box below the staff line
SW = 0.13 * S        # stem and beam stroke

# ------------------------------------------------------------------ music model
KIND_DUR = {"whole": F(1), "half": F(1, 2), "quarter": F(1, 4), "eighth": F(1, 8)}
DUR8 = {"whole": 8, "half": 4, "quarter": 2, "eighth": 1}
HEAD_W = {"whole": 1.688, "half": 1.18, "quarter": 1.18, "eighth": 1.18}
REST_W = {"whole": 1.128, "half": 1.128, "quarter": 1.08, "eighth": 0.988}
NOTE_GLYPH = {"whole": 0xE1D2, "half": 0xE1D3, "quarter": 0xE1D5, "eighth": 0xE1D7}
REST_GLYPH = {"whole": 0xE4E3, "half": 0xE4E4, "quarter": 0xE4E5, "eighth": 0xE4E6}
HEAD_GLYPH = {"whole": 0xE0A2, "half": 0xE0A3, "quarter": 0xE0A4, "eighth": 0xE0A4}
DOT_GLYPH = 0xE1E7
CUT_GLYPH = 0xE08B
METERS = {"4/4": (4, 4), "3/4": (3, 4), "2/4": (2, 4), "2/2": (2, 2), "6/8": (6, 8)}
UNIT = {"4/4": F(1, 4), "3/4": F(1, 4), "2/4": F(1, 4), "2/2": F(1, 4), "6/8": F(1, 8)}   # grid a cell starts on
SIMPLE = ("4/4", "3/4", "2/4")
METER_NAME = {"4/4": "4/4", "3/4": "3/4", "2/4": "2/4", "2/2": "2/2 (cut time)", "6/8": "6/8"}


@dataclass
class Tok:
    kind: str
    rest: bool
    dot: bool
    start: F      # start inside the measure, fraction of a whole note
    dur: F
    count: str = ""
    tie_next: bool = False   # tied to the next note head
    tied: bool = False       # tied from the previous note head


@dataclass
class Ex:
    page: int
    num: int
    meter: str
    measures: list

    @property
    def id(self):
        return f"{self.page}.{self.num}"

    @property
    def label(self):
        return "Ex" if self.page == 0 else str(self.num)


def meter_len(meter):
    n, d = METERS[meter]
    return F(n, d)


def tok_dur(kind, dot):
    return KIND_DUR[kind] * (F(3, 2) if dot else 1)


def count_label(meter, start):
    """Count written under a token that starts `start` (fraction of a whole note) into the measure."""
    if meter == "6/8":
        e = start * 8
        assert e.denominator == 1, f"6/8 start {start}"
        return str(int(e) + 1)
    if meter == "2/2":
        q = start * 4
        assert q.denominator == 1, f"2/2 start {start}"
        return str(int(q) // 2 + 1) if int(q) % 2 == 0 else "&"
    b = start * 4
    if b.denominator == 1:
        return str(int(b) + 1)
    assert b % 1 == F(1, 2), f"simple-meter start {start}"
    return "&"


# ---- rhythm cells. name -> (tokens, allowed start units per meter; None = any whole unit). Token flags: t = tied to next, T = tied from previous
def _t(kind, rest=0, dot=0, flag=""):
    return (kind, rest, dot, flag)


ALLQ = {"4/4": None, "3/4": None, "2/4": None, "2/2": None}
CELLS = {
    "Q": ([_t("quarter")], ALLQ),
    "QR": ([_t("quarter", 1)], ALLQ),
    "H": ([_t("half")], {"4/4": (0, 2), "3/4": (0, 1), "2/4": (0,), "2/2": (0, 2)}),
    "HR": ([_t("half", 1)], {"4/4": (0, 2), "3/4": (0, 1), "2/4": (0,), "2/2": (0, 2)}),
    "W": ([_t("whole")], {"4/4": (0,), "2/2": (0,)}),
    "WR": ([_t("whole", 1)], {"4/4": (0,), "2/2": (0,)}),
    "DH": ([_t("half", 0, 1)], {"4/4": (0, 1), "3/4": (0,), "2/2": (0, 1), "6/8": (0,)}),
    "E2": ([_t("eighth"), _t("eighth")], {m: None for m in SIMPLE}),
    "EER": ([_t("eighth"), _t("eighth", 1)], {m: None for m in SIMPLE}),
    "ERE": ([_t("eighth", 1), _t("eighth")], {m: None for m in SIMPLE}),
    "DQE": ([_t("quarter", 0, 1), _t("eighth")], {m: None for m in SIMPLE}),
    "SEQE": ([_t("eighth"), _t("quarter"), _t("eighth")], {m: None for m in SIMPLE}),            # eighth, quarter, eighth (syncopation)
    "EDQ": ([_t("eighth"), _t("quarter", 0, 1)], {m: None for m in SIMPLE}),                      # eighth, dotted quarter (syncopation)
    "QHQ": ([_t("quarter"), _t("half"), _t("quarter")], {"4/4": (0,), "2/2": (0,)}),              # quarter, half, quarter (syncopation)
    "QtQ": ([_t("quarter", 0, 0, "t"), _t("quarter", 0, 0, "T")], {"4/4": (1,), "2/2": (1,)}),
    "QtH": ([_t("quarter", 0, 0, "t"), _t("half", 0, 0, "T")], {"4/4": (1,), "2/2": (1,)}),
    "HtQ": ([_t("half", 0, 0, "t"), _t("quarter", 0, 0, "T")], {"4/4": (1,), "2/2": (1,)}),
    "EttE": ([_t("eighth"), _t("eighth", 0, 0, "t"), _t("eighth", 0, 0, "T"), _t("eighth")], {"4/4": (0, 1, 2), "3/4": (0, 1), "2/4": (0,)}),
    # 6/8 (grid = eighth notes)
    "DQ": ([_t("quarter", 0, 1)], {"6/8": (0, 3)}),
    "EEE": ([_t("eighth")] * 3, {"6/8": (0, 3)}),
    "QE": ([_t("quarter"), _t("eighth")], {"6/8": (0, 3)}),
    "EQ": ([_t("eighth"), _t("quarter")], {"6/8": (0, 3)}),
    "QRER": ([_t("quarter", 1), _t("eighth", 1)], {"6/8": (0, 3)}),
    "EEER": ([_t("eighth"), _t("eighth"), _t("eighth", 1)], {"6/8": (0, 3)}),
    "QQQ": ([_t("quarter")] * 3, {"6/8": (0,)}),                                                  # three quarter notes: counts 1 3 5
    "EQEQ": ([_t("eighth"), _t("quarter"), _t("eighth"), _t("quarter")], {"6/8": (0,)}),
    "EEtE": ([_t("eighth"), _t("eighth", 0, 0, "t"), _t("eighth", 0, 0, "T")], {"6/8": (0, 3)}),
    "QtE": ([_t("quarter", 0, 0, "t"), _t("eighth", 0, 0, "T")], {"6/8": (0, 3)}),
    "EtQ": ([_t("eighth", 0, 0, "t"), _t("quarter", 0, 0, "T")], {"6/8": (0, 3)}),
}


def cell_span(name, meter):
    return sum(tok_dur(k, bool(d)) for k, _, d, _ in CELLS[name][0]) / UNIT[meter]


def make_measure(meter, names):
    pos = F(0)
    out = []
    for nm in names:
        toks, starts = CELLS[nm]
        assert meter in starts, (meter, nm)
        ok = starts[meter]
        assert ok is None or pos / UNIT[meter] in ok, (meter, nm, pos)
        for kind, rest, dot, flag in toks:
            d = tok_dur(kind, bool(dot))
            out.append(Tok(kind, bool(rest), bool(dot), pos, d, count_label(meter, pos), "t" in flag, "T" in flag))
            pos += d
    assert pos == meter_len(meter), (meter, names, pos)
    return out


def random_measure(rng, meter, allowed, featured):
    names = [n for n in allowed if meter in CELLS[n][1]]
    units = int(meter_len(meter) / UNIT[meter])
    for _ in range(300):
        pos, picked = 0, []
        while pos < units:
            opts = [n for n in names if cell_span(n, meter) <= units - pos and (CELLS[n][1][meter] is None or pos in CELLS[n][1][meter])]
            if not opts:
                break
            w = [3 if n in featured else 1 for n in opts]
            n = rng.choices(opts, w)[0]
            picked.append(n)
            pos += int(cell_span(n, meter))
        if pos == units and (picked == ["WR"] or any(not t[1] for n in picked for t in CELLS[n][0])):
            return picked
    raise RuntimeError(f"cannot fill {meter} from {allowed}")


def add_bar_ties(rng, measures, p, force):
    """Tie the last note of a measure to the first note of the next one (same pitch). Returns the number of ties made."""
    cands = [i for i in range(len(measures) - 1) if not measures[i][-1].rest and not measures[i + 1][0].rest]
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
# title, meters (cycled over the 6 lines), allowed cells, featured cells, skill line, unit, p(bar tie), force a bar tie in every line, min bar ties on the page, example (meter, cells per measure, bar tie after measure i)
PAGES = [
    dict(title="Warm-up: eighths and dotted rhythms", meters=["4/4", "3/4", "2/4"],
         allowed=["Q", "QR", "H", "HR", "DH", "E2", "EER", "ERE", "DQE"], featured=["DQE", "ERE", "EER"], unit="Unit 1",
         skill="A quick review before the new skills: count eighth notes as 1 &, and count the eighth note after a dotted quarter on the &.",
         bar_p=0, force=False, min_bar=0, example=None),
    dict(title="Ties inside a measure", meters=["4/4", "3/4"],
         allowed=["Q", "QR", "H", "E2", "QtQ", "QtH", "HtQ", "EttE"], featured=["QtQ", "QtH", "HtQ", "EttE"], unit="Unit 2",
         skill="A tie joins two notes into one longer sound. Write the count of the second note in (parentheses): you count it, but you do not play it again.",
         bar_p=0, force=False, min_bar=0, example=("4/4", [["Q", "QtQ", "Q"], ["H", "E2", "Q"]], [])),
    dict(title="Ties across the barline", meters=["4/4", "3/4", "2/4"],
         allowed=["Q", "H", "DH", "E2", "W"], featured=["Q", "H"], unit="Unit 2",
         skill="A tie can cross the barline. Count the tied note at the start of the next measure in (parentheses).",
         bar_p=0.45, force=True, min_bar=8, example=("4/4", [["Q", "Q", "H"], ["H", "Q", "Q"]], [0])),
    dict(title="Ties and eighth notes", meters=["4/4", "2/4", "3/4"],
         allowed=["Q", "QR", "H", "E2", "EttE"], featured=["EttE"], unit="Unit 2",
         skill="A tie can join eighth notes across a beat. Write the count of the second note in (parentheses).",
         bar_p=0.4, force=False, min_bar=3, example=("4/4", [["Q", "EttE", "Q"], ["E2", "Q", "H"]], [])),
    dict(title="Syncopation: eighth, quarter, eighth", meters=["4/4", "2/4"],
         allowed=["Q", "QR", "H", "E2", "SEQE"], featured=["SEQE"], unit="Unit 3",
         skill="Syncopation: the quarter note starts on the & and is held through the next beat. Write the count where each note begins.",
         bar_p=0, force=False, min_bar=0, example=("4/4", [["SEQE", "Q", "Q"], ["Q", "SEQE", "Q"]], [])),
    dict(title="Syncopation: more patterns", meters=["4/4", "3/4"],
         allowed=["Q", "QR", "H", "E2", "SEQE", "EDQ", "QHQ"], featured=["QHQ", "EDQ", "SEQE"], unit="Unit 3",
         skill="Look for notes that start on the & or on beat 2 and are held across the beat that follows. Count only where each note begins.",
         bar_p=0, force=False, min_bar=0, example=("4/4", [["QHQ"], ["EDQ", "H"]], [])),
    dict(title="Cut time (2/2): first steps", meters=["2/2"],
         allowed=["Q", "QR", "H", "HR", "W", "WR", "DH"], featured=["H", "HR", "DH"], unit="Unit 4",
         skill="Cut time has 2 beats in a measure and the half note gets the beat. Count 1 & 2 &: a quarter note is half a beat.",
         bar_p=0, force=False, min_bar=0, example=("2/2", [["Q", "Q", "H"], ["DH", "Q"]], [])),
    dict(title="Cut time: ties and syncopation", meters=["2/2"],
         allowed=["Q", "QR", "H", "DH", "QHQ", "QtQ", "QtH", "HtQ"], featured=["QHQ", "QtQ", "QtH", "HtQ"], unit="Unit 4",
         skill="In cut time a half note can start on the &. Write the count of the second note of a tie in (parentheses).",
         bar_p=0.4, force=False, min_bar=3, example=("2/2", [["Q", "QtQ", "Q"], ["QHQ"]], [])),
    dict(title="Six-eight time: three quarters, rests and ties", meters=["6/8"],
         allowed=["DQ", "EEE", "QE", "EQ", "QQQ", "EQEQ", "QRER", "EEER", "EEtE", "QtE", "EtQ"], featured=["QQQ", "EQEQ", "EEtE", "QtE", "EtQ"], unit="Unit 5",
         skill="In 6/8 count 1 2 3 4 5 6. Three quarter notes in a row start on 1, 3 and 5. Write the count of the second note of a tie in (parentheses).",
         bar_p=0.4, force=False, min_bar=3, example=("6/8", [["QQQ"], ["EEtE", "DQ"]], [])),
    dict(title="Challenge: every meter", meters=["4/4", "2/2", "6/8", "3/4", "2/4", "6/8"],
         allowed=["Q", "QR", "H", "DH", "E2", "EER", "DQE", "SEQE", "EDQ", "QHQ", "QtQ", "HtQ", "EttE", "DQ", "EEE", "QE", "EQ", "QQQ", "EEtE", "QRER"],
         featured=["SEQE", "QHQ", "QQQ", "EttE", "QtQ", "EEtE", "HtQ"], unit="Unit 6",
         skill="Every skill in this book: ties, syncopation, cut time and 6/8. Read the time signature of each line before you count.",
         bar_p=0.35, force=False, min_bar=3, example=None),
]
NPAGES = len(PAGES)
assert NPAGES == 10
PER_PAGE = 6
FEATURE_MIN = 2


def measures_per_line(meter):
    return 3 if meter in ("3/4", "2/4") else 2


def tie_count(ex):
    return sum(t.tied for ms in ex.measures for t in ms)


def feature_min(cell, meters):
    """2 uses when the page has at least 8 measures where the cell can go, else 1."""
    room = sum(measures_per_line(meters[n % len(meters)]) for n in range(PER_PAGE) if meters[n % len(meters)] in CELLS[cell][1])
    return FEATURE_MIN if room >= 8 else 1


def build_page(pi):
    spec = PAGES[pi]
    meters, allowed, featured = spec["meters"], spec["allowed"], spec["featured"]
    for attempt in range(1500):
        rng = random.Random(f"level2-rhythm-{pi}-{attempt}")
        used, exs, seen = [], [], {}
        nbar = 0
        for n in range(PER_PAGE):
            meter = meters[n % len(meters)]
            ms_names = []
            for _ in range(measures_per_line(meter)):
                for _ in range(30):
                    names = random_measure(rng, meter, allowed, featured)
                    key = (meter, tuple(names))
                    if seen.get(key, 0) < (2 if len(names) == 1 else 1):
                        break
                seen[key] = seen.get(key, 0) + 1
                ms_names.append(names)
                used.append((meter, names))
            measures = [make_measure(meter, nm) for nm in ms_names]
            if spec["bar_p"]:
                nbar += add_bar_ties(rng, measures, spec["bar_p"], spec["force"])
            exs.append(Ex(pi + 1, n + 1, meter, measures))
        flat = [nm for _, names in used for nm in names]
        ok = all(flat.count(f_) >= feature_min(f_, meters) for f_ in featured if any(m in CELLS[f_][1] for m in meters))
        ok = ok and nbar >= spec["min_bar"]
        sig = [[[ (t.kind, t.rest, t.dot, t.tie_next) for t in m] for m in e.measures] for e in exs]
        ok = ok and all(sig[i] != sig[i + 1] for i in range(len(sig) - 1))
        if spec["force"]:
            ok = ok and all(any(t.tied for ms in e.measures[1:] for t in ms[:1]) for e in exs)
        if ok:
            return exs
    raise RuntimeError(f"page {pi + 1}: no valid draw")


def make_exercises():
    return [build_page(pi) for pi in range(NPAGES)]


def example_ex(pi):
    spec = PAGES[pi]["example"]
    if not spec:
        return None
    meter, names, bars = spec
    measures = [make_measure(meter, n) for n in names]
    for i in bars:
        assert not measures[i][-1].rest and not measures[i + 1][0].rest
        measures[i][-1].tie_next = True
        measures[i + 1][0].tied = True
    return Ex(0, pi + 1, meter, measures)


def demo_ex(meter, names, num=1, bars=()):
    measures = [make_measure(meter, n) for n in names]
    for i in bars:
        measures[i][-1].tie_next = True
        measures[i + 1][0].tied = True
    return Ex(0, num, meter, measures)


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


def beat_len(meter):
    return F(3, 8) if meter == "6/8" else F(1, 4)


def beam_groups(meter, toks):
    """Runs of consecutive eighth notes (no rests between) inside one beat group, as lists of token indices."""
    bl = beat_len(meter)
    runs, cur = [], []
    for i, t in enumerate(toks):
        if t.kind == "eighth" and not t.rest and not t.dot:
            if cur and int(toks[cur[-1]].start / bl) != int(t.start / bl):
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
    """x centre of every token + measure x ranges. Shared by drawing and the layout check."""
    nm = len(ex.measures)
    mw = (w - FIRST_BAR) / nm
    xs, bars = [], []
    for mi, toks in enumerate(ex.measures):
        m0 = FIRST_BAR + mi * mw
        pad = 9.0
        usable = mw - 2 * pad - 4
        L = meter_len(ex.meter)
        xs.append([m0 + pad + float(t.start / L) * usable + 6 for t in toks])
        bars.append((m0, m0 + mw))
    return xs, bars


def tie_path(x1, x2, y):
    """Filled lens-shaped arc below two note heads (stems point up), from just right of head 1 to just left of head 2."""
    a, b = x1 + 2.6, x2 - 2.6
    ys = y + 4.8
    k = min(0.3 * (b - a), 14.0)
    h = 6.4
    return (f"M{a:.2f} {ys:.2f} C{a + k:.2f} {ys + h:.2f} {b - k:.2f} {ys + h:.2f} {b:.2f} {ys:.2f} "
            f"C{b - k:.2f} {ys + h - 2.3:.2f} {a + k:.2f} {ys + h - 2.3:.2f} {a:.2f} {ys:.2f}Z")


def ex_height(mode, y0, grid=False):
    if mode in ("ws", "fill"):
        return y0 + BOX_DY + BOX_H + 2 + 1
    return y0 + 27 + (13 if grid else 0)


def exercise_svg(ex, mode, cls="ex", w=SVG_W, pxw=None, grid=False):
    """mode 'ws' (blank count boxes), 'fill' (boxes with the counts written in) or 'key' (counts written in, compact)."""
    s = S
    xs, bars = exercise_geometry(ex, w)
    y0 = Y0 if mode in ("ws", "fill") else 27.0
    h = ex_height(mode, y0, grid)
    size_attr = f'width="{pxw}px" height="{h * pxw / w:.1f}px"' if pxw else f'width="{w:.0f}pt" height="{h:.0f}pt"'
    out = [f'<svg class="{cls}" data-mode="{mode}" data-ex="{ex.id}" data-meter="{ex.meter}" data-w="{w:.0f}" data-h="{h:.1f}" data-y0="{y0:.1f}" '
           f'xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.1f}" {size_attr} style="display:block;overflow:hidden">']
    out.append(f'<text class="lab" x="0" y="{y0 + 5:.1f}" font-family="Oswald" font-weight="700" font-size="15">{ex.label}</text>')
    out.append(f'<line class="staff" x1="{STAFF_X0}" y1="{y0}" x2="{w - 1}" y2="{y0}" stroke="#000" stroke-width="{0.16 * s:.2f}"/>')
    out.append(f'<line class="bar0" x1="{STAFF_X0}" y1="{y0 - 2 * s}" x2="{STAFF_X0}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="1.1"/>')
    n, d = METERS[ex.meter]
    if ex.meter == "2/2":
        out.append(g(CUT_GLYPH, STAFF_X0 + 6, y0, 4 * s, cls="ts"))
    else:
        out.append(g(0xE080 + n, STAFF_X0 + 6, y0 - s, 4 * s, cls="ts"))
        out.append(g(0xE080 + d, STAFF_X0 + 6, y0 + s, 4 * s, cls="ts"))
    sw = SW
    for mi, toks in enumerate(ex.measures):
        out.append(f'<g class="meas" data-ex="{ex.id}" data-meter="{ex.meter}">')
        runs = beam_groups(ex.meter, toks)
        beamed = {i for r in runs if len(r) > 1 for i in r}
        for i, t in enumerate(toks):
            cx = xs[mi][i]
            out.append(f'<g class="tok" data-kind="{t.kind}" data-rest="{int(t.rest)}" data-dot="{int(t.dot)}" data-count="{t.count}" '
                       f'data-tie="{int(t.tie_next)}" data-tied="{int(t.tied)}" data-x="{cx:.2f}">')
            if i in beamed:
                left = cx - HEAD_W["eighth"] * s / 2
                out.append(g(HEAD_GLYPH["eighth"], left, y0, 4 * s))
                sx = left + 1.18 * s - sw / 2
                out.append(f'<line class="stem" x1="{sx:.2f}" y1="{y0 - 0.168 * s:.2f}" x2="{sx:.2f}" y2="{y0 - 3.5 * s:.2f}" stroke="#000" stroke-width="{sw:.2f}"/>')
            else:
                out.append(token_svg(t.kind, t.rest, t.dot, cx, y0, s))
            shown = f"({t.count})" if t.tied else t.count
            if mode in ("ws", "fill"):
                out.append(f'<rect class="box" x="{cx - BOX_W / 2:.2f}" y="{y0 + BOX_DY:.1f}" width="{BOX_W}" height="{BOX_H}" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>')
            if mode in ("fill", "key"):
                ty = y0 + (BOX_DY + 14.5 if mode == "fill" else 26)
                fs = 13 if (t.tied and mode == "fill") else 15
                out.append(f'<text class="cnt" x="{cx:.2f}" y="{ty:.1f}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{fs}" fill="{ACCENT}">{escape(shown)}</text>')
            out.append("</g>")
        for r in runs:
            if len(r) > 1:
                x1 = xs[mi][r[0]] - HEAD_W["eighth"] * s / 2 + 1.18 * s - sw
                x2 = xs[mi][r[-1]] - HEAD_W["eighth"] * s / 2 + 1.18 * s
                out.append(f'<rect class="beam" x="{x1:.2f}" y="{y0 - 3.5 * s:.2f}" width="{x2 - x1:.2f}" height="{0.5 * s:.2f}" fill="#000"/>')
        out.append("</g>")
    # ties: arcs between consecutive note heads (also across a barline)
    flat = [(mi, ti, t) for mi, ms in enumerate(ex.measures) for ti, t in enumerate(ms)]
    for k, (mi, ti, t) in enumerate(flat):
        if t.tie_next:
            mj, tj, _ = flat[k + 1]
            out.append(f'<path class="tie" data-from="{mi}:{ti}" data-to="{mj}:{tj}" d="{tie_path(xs[mi][ti], xs[mj][tj], y0)}" fill="#000"/>')
    for mi in range(len(ex.measures)):
        bx = bars[mi][1]
        if mi == len(ex.measures) - 1:
            out.append(f'<line class="barend1" x1="{bx - 5.2:.1f}" y1="{y0 - 2 * s}" x2="{bx - 5.2:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="1.1"/>')
            out.append(f'<line class="barend2" x1="{bx - 2.6:.1f}" y1="{y0 - 2 * s}" x2="{bx - 2.6:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="3"/>')
        else:
            out.append(f'<line class="bar" x1="{bx:.1f}" y1="{y0 - 2 * s}" x2="{bx:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="1.1"/>')
    if grid:   # light reference row of every half beat / count, for the student reference page
        gy = y0 + 39
        L = meter_len(ex.meter)
        for mi in range(len(ex.measures)):
            m0, m1 = bars[mi]
            usable = (m1 - m0) - 22
            step = F(1, 8)
            k = F(0)
            while k < L:
                x = m0 + 9 + float(k / L) * usable + 6
                lab = count_label(ex.meter, k) if (ex.meter == "6/8" or k % UNIT[ex.meter] == 0 or k % F(1, 8) == 0) else ""
                if ex.meter == "2/2" and k % F(1, 4) != 0:
                    lab = ""
                if lab:
                    out.append(f'<text class="grid" x="{x:.2f}" y="{gy:.1f}" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="10" fill="#777">{lab}</text>')
                k += step if ex.meter != "2/2" else F(1, 4)
    out.append("</svg>")
    return "".join(out)


# ------------------------------------------------------------------ text helpers
def tok_name(kind, rest, dot):
    return f"{'dotted ' if dot else ''}{kind} {'rest' if rest else 'note'}"


def amount(units, word):
    """'1 beat', '2 beats', '½ beat', '1½ beats' (grammar-safe)."""
    u = F(units)
    txt = {F(1, 2): "½", F(3, 2): "1½"}.get(u)
    if txt is None:
        assert u.denominator == 1, u
        txt = str(int(u))
    return f"{txt} {word}" + ("" if txt in ("1", "½") else "s")


def counting_line(exs):
    out = []
    for m in dict.fromkeys(ex.meter for ex in exs):
        if m == "6/8":
            out.append("6/8: 1 2 3 4 5 6")
        else:
            n = METERS[m][0]
            out.append(f"{METER_NAME[m]}: " + " ".join(f"{i}" if j == 0 else "&" for i in range(1, n + 1) for j in (0, 1)))
    return " · ".join(out)


# ------------------------------------------------------------------ pages (html)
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
.tn p, .tn li { font-size: 9.5pt; line-height: 1.28; margin-bottom: 3pt; }
.rf1 h2 { margin-top: 6pt; margin-bottom: 2pt; }
.rf1 .rule { margin-bottom: 4pt; }
.rf1 .rl { margin-top: 3pt; }
.rf1 table { font-size: 9.5pt; }
.rf1 td, .rf1 th { padding: 2.5pt 6pt; }
.tn h2 { margin-top: 9pt; font-size: 13pt; }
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


def ws_page_no(pi):
    return P_WS0 + pi


def key_page_no(pi):
    return P_KEY0 + pi // 2


def meter_label(meters):
    return " · ".join(METER_NAME[m] for m in dict.fromkeys(meters))


def worksheet_page(pi, exs, watermark=False):
    spec = PAGES[pi]
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    ex = example_ex(pi)
    how = (f'<div class="how"><b>Write in the counts.</b> {escape(spec["skill"])} Write the count in the box under each note or rest, '
           f'at the place where it begins.{" The first line is an example." if ex else ""}</div>')
    tie_note = (" · A tied note: write its count in (parentheses)." if any(t.tied for e in exs for ms in e.measures for t in ms) else "")
    lines = ([exercise_svg(ex, "fill")] if ex else []) + [exercise_svg(e, "ws") for e in exs]
    return (f'<section class="page" data-kind="ws">{wm}'
            f'<div class="top"><div class="h t">Rhythm Counting · Level 2<small>{pi + 1}. {escape(spec["title"])}</small></div>'
            f'<div class="tag"><div class="lv">WORKSHEET {pi + 1}</div><div class="ln">{spec["unit"]} · {meter_label(spec["meters"])}</div></div></div>'
            f'<div class="name">Name<span></span>Date<span class="d"></span></div>{how}'
            f'<div class="cnt">Counts to use: {counting_line(exs)}{tie_note}</div>'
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
def cover_card_lines(all_exs):
    """A real excerpt of worksheet 10: its heading and first three lines (the first one filled in, like a student mid-way)."""
    exs = all_exs[9][:3]
    return [exercise_svg(exs[0], "fill", cls="cvx", pxw=590)] + [exercise_svg(e, "ws", cls="cvx", pxw=590) for e in exs[1:]], exs


def cover_body(all_exs):
    lines, exs = cover_card_lines(all_exs)
    chips = "".join(f'<div class="chip chk">{c}</div>' for c in ("Ties", "Syncopation", "Cut time", "6/8"))
    return (f'<div class="sq cover">'
            f'<div class="store chk" style="position:absolute;top:28px;left:0;right:0;margin:0 auto;width:max-content">{BRAND}</div>'
            f'<div class="blk chk" data-edge="1"><div class="hero chk">'
            f'<div class="ch"><span class="pill">WORKSHEET 10</span><span class="cht">Challenge: every meter</span></div>'
            f'{"".join(lines)}</div>'
            f'<div class="side"><div class="ribbon chk">NO PREP</div>{chips}</div></div>'
            f'<div class="t1 chk">BAND RHYTHM COUNTING</div><div class="t2 chk">WORKSHEETS</div>'
            f'<div class="row chk"><span class="lvl">LEVEL 2</span><span class="rt">Write in the counts · 60 practice lines</span></div>'
            f'<div class="band chk" data-edge="1">GRADES 6\u20139 <em>\u00b7</em> 20 PAGES <em>\u00b7</em> ANSWER KEYS</div></div>')


def cover_page(all_exs):
    return f'<section class="page" style="padding:0"><div style="position:absolute;left:50%;top:50%;width:1000px;height:1000px;margin:-500px 0 0 -500px;transform:scale(.8)">{cover_body(all_exs)}</div></section>'


# ------------------------------------------------------------------ teacher notes, reference, terms
UNIT_TOPIC = {"Unit 1": "Warm-up: eighths and dotted rhythms", "Unit 2": "Ties: inside a measure, across the barline, with eighths",
              "Unit 3": "Syncopation", "Unit 4": "Cut time (2/2)", "Unit 5": "6/8: three quarters, rests and ties", "Unit 6": "Challenge: every meter"}


def unit_rows():
    units = {}
    for i, p in enumerate(PAGES):
        units.setdefault(p["unit"], []).append(i)
    return units


def teacher_page():
    rows = "".join(
        f'<tr><td style="white-space:nowrap"><b>{u}</b></td><td>{UNIT_TOPIC[u]}</td>'
        f'<td style="white-space:nowrap">{"Worksheet" if len(idx) == 1 else "Worksheets"} {idx[0] + 1 if len(idx) == 1 else f"{idx[0] + 1}–{idx[-1] + 1}"}</td>'
        f'<td style="white-space:nowrap">{"p." if len(idx) == 1 else "pp."} {ws_page_no(idx[0]) if len(idx) == 1 else f"{ws_page_no(idx[0])}–{ws_page_no(idx[-1])}"}</td></tr>'
        for u, idx in unit_rows().items())
    return (f'<section class="page doc tn"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">{TITLE}, Level 2 · 10 worksheets · grades 6–9</div></div>'
            f'<div class="cols"><div>'
            f'<h2>How to use</h2><ul>'
            f'<li>Students look at the time signature, then write the count in the box under every note and every rest, at the place where it begins.</li>'
            f'<li>Rests are counted exactly like notes. They are silent beats, not skipped ones.</li>'
            f'<li><b>Ties.</b> Only the first note of a tie is played. Students write the count of the tied-to note in (parentheses): they count it, but do not play it again.</li>'
            f'<li><b>Syncopation.</b> A note that starts on the &amp; (or on beat 2 of a quarter-half-quarter pattern) is held across the next beat. '
            f'Nothing is written for the held beat unless a new note begins there.</li>'
            f'<li><b>Cut time (2/2).</b> This book counts cut time in two beats, <b>1 &amp; 2 &amp;</b>: the half note gets the beat, so a quarter note is half a beat and gets a number or an &amp;. '
            f'Some teachers count cut time 1 2 3 4; if you do, tell students before they start.</li>'
            f'<li><b>6/8.</b> The eighth note gets one count: 1 2 3 4 5 6, as in Level 1. Counts 1 and 4 are the strong pulses. '
            f'Students who count in two (1-la-li 2-la-li) write the numbers 1–6 anyway.</li>'
            f'<li>Check with the answer key, or clap, tap or play on one note: say the counts aloud, then play. Every worksheet has 6 counting lines; some start with a worked example line.</li></ul>'
            f'<h2>Great for</h2><p>Band, orchestra and general music in grades 6–9: warm-ups, homework, sub plans, rhythm quizzes, and before sight-reading music with ties, syncopation, cut time or 6/8.</p>'
            f'</div><div>'
            f'<h2>Unit guide</h2><table><tr><th>Unit</th><th>Skill</th><th>Sheets</th><th>Pages</th></tr>{rows}</table>'
            f'<p class="small">Pages {P_REF1}–{P_REF2} are student reference pages (how to count each meter; ties and syncopation). Pages {P_WS0}–{P_KEY0 - 1} are the worksheets, '
            f'in order of difficulty. Pages {P_KEY0}–{P_TERMS - 1} are the answer keys: two worksheets per page, with the count written in accent color under every note and rest.</p>'
            f'<h2>Before you start</h2><p>Students should already read quarter, half, whole and dotted notes and rests, eighth notes and eighth rests, and the time signatures 4/4, 3/4, 2/4 and 6/8. '
            f'This level follows Beginning Band Rhythm Counting Worksheets (Level 1) but works on its own for students who can count eighth notes.</p>'
            f'<h2>Standards</h2><p>Practices reading, counting and understanding rhythm and meter. Supports the National Core Arts Standards for Music, Performing '
            f'(MU:Pr4.2, understanding the elements of music), in grades 6–9.</p>'
            f'<h2>Good to know</h2><p class="small">The rhythms are written on a one-line staff so students focus on counting, not pitch; all notes of a tie are on the same line, so they have the same pitch. '
            f'Every line is built by a program that checks that its measures add up to the time signature, and the keys are built from the same data as the worksheets. '
            f'No sixteenth notes are used. No songs, lyrics or copyrighted characters are used.</p>'
            f'</div></div>{foot(COPY, "Page 2")}</section>')


def ref_cell(kind, rest, dot, label):
    svg = (f'<svg width="50pt" height="32pt" viewBox="0 0 60 38"><line x1="6" y1="24" x2="54" y2="24" stroke="#000" stroke-width="1.1"/>'
           f'{token_svg(kind, rest, dot, 28, 24, 7.5)}</svg>')
    return f'<div class="refcell">{svg}<b>{tok_name(kind, rest, dot)}</b><span>{label}</span></div>'


def ref_row(title, items, word):
    cells = "".join(ref_cell(k, r, d, amount(u, word)) for k, r, d, u in items)
    return f'<div class="rl">{title}</div><div class="refgrid" style="grid-template-columns:repeat({len(items)},1fr)">{cells}</div>'


def ref_page_1():
    ex1 = demo_ex("4/4", [["Q", "E2", "H"], ["DQE", "QR", "Q"]], 1)
    ex2 = demo_ex("2/2", [["Q", "Q", "H"], ["DH", "Q"]], 2)
    ex3 = demo_ex("6/8", [["DQ", "EEE"], ["QE", "EQ"]], 3)
    return (f'<section class="page doc rf1" data-kind="ref"><div class="rule"><h1>Reference: How to Count</h1>'
            f'<div class="l" style="font-size:13pt">Student reference. Keep this page nearby while you count.</div></div>'
            f'{ref_row("In 4/4, 3/4 and 2/4 (the quarter note gets the beat)", [("whole", 0, 0, 4), ("half", 0, 0, 2), ("quarter", 0, 0, 1), ("eighth", 0, 0, F(1, 2)), ("quarter", 0, 1, F(3, 2))], "beat")}'
            f'{ref_row("In 2/2, cut time (the half note gets the beat)", [("whole", 0, 0, 2), ("half", 0, 0, 1), ("quarter", 0, 0, F(1, 2)), ("half", 0, 1, F(3, 2))], "beat")}'
            f'{ref_row("In 6/8 (the eighth note gets one count)", [("eighth", 0, 0, 1), ("quarter", 0, 0, 2), ("quarter", 0, 1, 3), ("half", 0, 1, 6)], "count")}'
            f'<p class="small">A rest lasts as long as the note with the same name: count it, but do not play. A dot makes a note half as long again.</p>'
            f'<h2>Counting each time signature</h2>'
            f'<table><tr><th>Meter</th><th>Beats in a measure</th><th>Write these counts</th></tr>'
            f'<tr><td><b>4/4</b></td><td>4 beats, quarter note = 1 beat</td><td>1 &amp; 2 &amp; 3 &amp; 4 &amp;</td></tr>'
            f'<tr><td><b>3/4</b></td><td>3 beats, quarter note = 1 beat</td><td>1 &amp; 2 &amp; 3 &amp;</td></tr>'
            f'<tr><td><b>2/4</b></td><td>2 beats, quarter note = 1 beat</td><td>1 &amp; 2 &amp;</td></tr>'
            f'<tr><td><b>2/2</b> cut time</td><td>2 beats, half note = 1 beat</td><td>1 &amp; 2 &amp;</td></tr>'
            f'<tr><td><b>6/8</b></td><td>6 counts, eighth note = 1 count</td><td>1 2 3 4 5 6</td></tr></table>'
            f'<h2>Worked examples</h2>'
            f'<div class="exnote">2/2 cut time: a quarter note is half a beat, so it gets a number or an &amp;. Write the count where each note begins.</div>{exercise_svg(ex2, "key", cls="rf")}'
            f'<div class="exnote" style="margin-top:3pt">6/8: six counts. A dotted quarter note lasts 3 counts.</div>{exercise_svg(ex3, "key", cls="rf")}'
            f'<div style="flex:1"></div>{foot(COPY, "Page 3")}</section>')


def ref_page_2():
    e1 = demo_ex("4/4", [["Q", "QtQ", "Q"], ["H", "Q", "Q"]], 1)
    e2 = demo_ex("4/4", [["Q", "Q", "H"], ["H", "Q", "Q"]], 2, bars=[0])
    e3 = demo_ex("4/4", [["SEQE", "Q", "Q"], ["QHQ"]], 3)
    e4 = demo_ex("2/2", [["QHQ"], ["Q", "Q", "H"]], 4)
    return (f'<section class="page doc" data-kind="ref"><div class="rule"><h1>Reference: Ties and Syncopation</h1>'
            f'<div class="l" style="font-size:13pt">Student reference: two ideas that move rhythms off the beat.</div></div>'
            f'<h2>Ties <span class="acc">·</span> <span class="l" style="text-transform:none;font-size:11pt">a curved line between two notes of the same pitch</span></h2>'
            f'<ul><li>A tie joins two notes into <b>one</b> long sound. Play the first note and hold it for both values.</li>'
            f'<li>Write the count of the first note as usual. Write the count of the tied-to note in <b>(parentheses)</b>: you count it, but you do not play it again.</li>'
            f'<li>A tie can stay inside a measure or cross a barline.</li></ul>'
            f'<div class="exnote">Inside a measure: the second quarter note is tied, so it is counted (3) but not played.</div>{exercise_svg(e1, "key", cls="rf", grid=True)}'
            f'<div class="exnote" style="margin-top:3pt">Across the barline: the half note at the start of measure 2 is tied to the half note before it.</div>{exercise_svg(e2, "key", cls="rf", grid=True)}'
            f'<h2>Syncopation <span class="acc">·</span> <span class="l" style="text-transform:none;font-size:11pt">a note starts off the beat and is held across the next one</span></h2>'
            f'<ul><li>Count the note where it <b>begins</b>. A quarter note that starts on the &amp; is held through the next beat, so that beat has no number of its own.</li>'
            f'<li>Use the grey counts under each line to see where the notes land.</li></ul>'
            f'<div class="exnote">Eighth, quarter, eighth: the quarter note starts on the first &amp; and is held through beat 2. Quarter, half, quarter: the half note starts on 2 and is held through 3.</div>{exercise_svg(e3, "key", cls="rf", grid=True)}'
            f'<div class="exnote" style="margin-top:3pt">The same quarter, half, quarter idea in cut time: the half note starts on the first &amp;.</div>{exercise_svg(e4, "key", cls="rf", grid=True)}'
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


def full_pages(all_exs):
    pages = [cover_page(all_exs), teacher_page(), ref_page_1(), ref_page_2()]
    pages += [worksheet_page(pi, all_exs[pi]) for pi in range(NPAGES)]
    pages += [key_page(kp, all_exs) for kp in range(N_KEYPAGES)]
    pages.append(terms_page())
    return pages


# preview PDF: reference page, then three worksheets (one per new skill). Never an answer key page.
PREVIEW_PICKS = [("ref1", 0), ("ws", 2), ("ws", 6), ("ws", 8)]


def watermark(html):
    return html.replace("</section>", '<div class="wm">PREVIEW</div></section>', 1) if html.endswith("</section>") else html.replace('">', '"><div class="wm">PREVIEW</div>', 1)


def wm_page(html):
    # put the watermark as the first child of the section
    i = html.index(">") + 1
    return html[:i] + '<div class="wm">PREVIEW</div>' + html[i:]


def preview_pages(all_exs):
    out = []
    for kind, i in PREVIEW_PICKS:
        if kind == "ref1":
            out.append(wm_page(ref_page_1()))
        elif kind == "ref2":
            out.append(wm_page(ref_page_2()))
        else:
            out.append(worksheet_page(i, all_exs[i], True))
    return out


# ------------------------------------------------------------------ square images (cover + previews)
SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 30px; padding-left: .32em; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: 1; white-space: nowrap; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; white-space: nowrap; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; height: 84px; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .08em; font-size: 38px; line-height: 84px; white-space: nowrap; }
.sq .band em { font-style: normal; color: #7FA6F2; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; }
.shot img { display: block; width: 100%; height: auto; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 20px; line-height: 1.1; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 18px; }
.card { box-sizing: border-box; border: 2px solid #000; border-radius: 8px; padding: 18px 14px 16px; background: #fff; }
.card .ct { font-family: 'Oswald'; font-weight: 700; font-size: 21px; text-transform: uppercase; line-height: 1.1; margin-bottom: 8px; white-space: nowrap; }
.card .ct em { font-style: normal; color: ACCENT; }
.cover .blk { position: absolute; left: 40px; top: 76px; width: 920px; height: 470px; background: ACCENT; border-radius: 18px; display: flex; align-items: center; justify-content: space-between; padding: 0 24px; }
.cover .hero { width: 626px; background: #fff; border: 3px solid #000; border-radius: 14px; padding: 14px 16px 14px; }
.cover .hero .ch { display: flex; align-items: center; gap: 14px; border-bottom: 3px solid #000; padding-bottom: 9px; margin-bottom: 10px; }
.cover .hero .pill { background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 23px; padding: 3px 12px 4px; border-radius: 6px; white-space: nowrap; }
.cover .hero .cht { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 27px; white-space: nowrap; }
.cover .hero svg { margin: 0 0 3px; }
.cover .side { width: 226px; display: flex; flex-direction: column; gap: 12px; }
.cover .ribbon { background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 50px; text-align: center; padding: 10px 0 12px; border-radius: 8px; line-height: 1; letter-spacing: .03em; white-space: nowrap; }
.cover .chip { background: #fff; color: #000; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 31px; text-align: center; padding: 9px 0 10px; border-radius: 8px; line-height: 1; white-space: nowrap; }
.cover .t1 { position: absolute; top: 568px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 70px; line-height: 1; letter-spacing: .01em; white-space: nowrap; }
.cover .t2 { position: absolute; top: 652px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 156px; line-height: 1; letter-spacing: .01em; white-space: nowrap; }
.cover .row { position: absolute; top: 826px; left: 0; right: 0; margin: 0 auto; width: max-content; display: flex; align-items: center; gap: 22px; }
.cover .lvl { background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 46px; padding: 6px 22px 8px; border-radius: 8px; line-height: 1; white-space: nowrap; letter-spacing: .03em; }
.cover .rt { font-family: 'Oswald'; font-weight: 300; font-size: 33px; white-space: nowrap; }
""".replace("ACCENT", ACCENT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'*{{box-sizing:border-box}}html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{body}</body></html>')


def cover_square(all_exs):
    return sq_doc(cover_body(all_exs))


def shot(src, width, label=""):
    lab = f'<div class="lbl chk">{label}</div>' if label else ""
    return f'<div style="width:{width}px"><div class="shot chk"><img src="{src}"></div>{lab}</div>'


def preview_square_1(img):
    labs = ["Ties across the barline", "Syncopation", "Cut time (2/2)"]
    shots = "".join(shot(img[i], 272, labs[i]) for i in range(3))
    units = "".join(f'<div><b style="font-weight:700">{u}</b> \u00b7 {t}</div>' for u, t in UNIT_TOPIC.items())
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:22px">Ties, syncopation, cut time</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:10px">Real student pages: write the count under every note and rest</div>'
        f'<div style="display:flex;gap:48px;margin-top:30px">{shots}</div>'
        f'<div class="chk" style="display:flex;flex-direction:column;gap:2px;width:max-content;margin-top:26px;font-family:Oswald;font-weight:300;font-size:23px;white-space:nowrap">{units}</div>'
        f'<div class="band chk" data-edge="1">10 worksheets <em>·</em> 60 counting lines <em>·</em> 6/8 too</div></div>')


def preview_square_2(img):
    pair = "".join(shot(img[i], 424, lab) for i, lab in ((0, "How to count each meter"), (1, "Ties and syncopation")))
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
        cards.append(f'<div class="card chk" style="width:440px"><div class="ct">{pi + 1}. {escape(PAGES[pi]["title"].split(":")[0] if len(PAGES[pi]["title"]) > 34 else PAGES[pi]["title"])}</div>{svg}</div>')
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:50px;margin-top:22px">10 worksheets in order of difficulty</div>'
        f'<div style="display:grid;grid-template-columns:440px 440px;gap:26px 20px;margin-top:30px;justify-content:center">{"".join(cards)}</div>'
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


PREVIEW_SHOTS = [("ref1", 0), ("ref2", 0), ("ws", 2), ("ws", 4), ("ws", 6)]   # watermarked pages the square previews use


def listing_text():
    n_lines = NPAGES * PER_PAGE
    desc = f"""Students can count quarter and eighth notes but stall on ties, syncopation, cut time and 6/8? These {TITLE} Level 2 worksheets give them the next step: they write the count under every note and rest, from ties and syncopation to cut time (2/2) and 6/8. {NPAGES} worksheets in order of difficulty, each with 6 counting lines, plus answer keys. Great for band, orchestra and general music in grades 6–9.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
• Cover and teacher notes with a unit guide and page list (2 pages)
• Student reference pages: how to count each meter and note value; ties and syncopation with worked examples (2 pages)
• {NPAGES} worksheets, 6 counting lines on each, in order of difficulty ({NPAGES} pages)
• Answer keys for all {NPAGES} worksheets, two worksheets per page, with every count written in ({N_KEYPAGES} pages)
• Terms of use, credits and a thank-you page (1 page)

THE 6 UNITS
1. Warm-up: eighths and dotted rhythms (worksheet 1)
2. Ties: inside a measure, across the barline and with eighth notes (2–4)
3. Syncopation: eighth-quarter-eighth, quarter-half-quarter and eighth-dotted quarter (5–6)
4. Cut time (2/2), counted 1 & 2 &, with ties and syncopation (7–8)
5. 6/8: three quarter notes, rests and ties, counted 1 2 3 4 5 6 (9)
6. Challenge: every meter and every skill in one worksheet (10)

HOW IT WORKS
Students check the time signature, then write the count in the box under each note or rest at the place where it begins. A tied note is counted in (parentheses) because it is not played again. Some worksheets start with a worked example line. Rhythms are written on a one-line staff so the focus stays on counting, not pitch. Every line is built by code so that each measure adds up to its time signature, and each answer key is built from the same data as its worksheet. Use for warm-ups, homework, quizzes, sub plans, or before sight-reading music with ties, syncopation, cut time or 6/8.

GOOD TO KNOW
• Grades 6–9. Stand-alone, and the next step after Beginning Band Rhythm Counting Worksheets (quarter notes to 6/8) for students who can already count eighth notes.
• Cut time is counted in two (1 & 2 &); 6/8 is counted 1 2 3 4 5 6. Both are explained on the reference page.
• Print in black and white; the answer keys use one accent color.
• No sixteenth notes; no songs, lyrics or copyrighted characters.

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this resource.
Follow the Hudson Beat store for new music resources every week.
"""
    up = f"""# UPLOAD: {TITLE}, Level 2 (TpT 163)

These fields follow the order of TpT's "Add a resource" form. Evergreen item: list any time. Follow-on to the live item 037 (Beginning Band Rhythm Counting Worksheets).

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL_PAGES} pages, US Letter.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages (counting reference, worksheet 3, worksheet 7, worksheet 9; no answer key page).

## 1. Title

```
{LISTING_TITLE}
```

## 2. Description

```
{desc}```

## 3. Grades

6, 7, 8, 9

## 4. Subjects

- Music
- Instrumental Music

## 5. Resource type

- Worksheets
- Printables
- Activities

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Pr4.2 (understanding the elements of music, including rhythm and meter), grades 6–9. Optional.

## 7. Price

**$5** (paid; 20-page classroom single, owner range $4.50–6.50).

## 8. Free or paid / preview

Paid. Preview PDF: the counting reference page, worksheet 3 (ties across the barline), worksheet 7 (cut time) and worksheet 9 (6/8), all watermarked. The images show real student pages only and no answer key page.

## 9. Before you publish

- [ ] Nothing seasonal in the listing; it can go live right away.
- Open owner questions: (1) Logo beside HUDSON BEAT (see tpt/STYLE.md). (2) Cut time is counted in two (1 & 2 &) and 6/8 as 1–6; the teacher notes say so and mention the other common ways.
"""
    tj = {"price": "5.00", "license_price": "5.00", "tax_code": "Other Digital Goods - No Physical Media",
          "grades": ["6th-grade", "7th-grade", "8th-grade", "9th-grade"], "subjects": ["Music", "Instrumental Music"],
          "tags": ["Worksheets", "Printables", "Activities"], "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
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
    # 1) watermarked page sources for previews (and the preview PDF)
    shots_html = []
    for kind, i in PREVIEW_SHOTS:
        shots_html.append(wm_page(ref_page_1()) if kind == "ref1" else wm_page(ref_page_2()) if kind == "ref2" else worksheet_page(i, all_exs[i], True))
    prev = write("preview.html", html_doc(preview_pages(all_exs), "Preview"))
    shots = write("shots.html", html_doc(shots_html, "shots"))
    full = write("resource.html", html_doc(full_pages(all_exs), TITLE))
    render([{"html": prev, "pdf": PREVIEW_PDF}, {"html": shots, "pdf": os.path.join(BUILD, "shots.pdf")}, {"html": full, "pdf": PDF}])
    names = []
    for n in range(len(PREVIEW_SHOTS)):
        subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(n + 1), "-l", str(n + 1), "-singlefile", os.path.join(BUILD, "shots.pdf"),
                        os.path.join(BUILD, f"sh{n + 1}")], check=True)
        names.append(f"sh{n + 1}.png")
    sq = [write("cover.html", cover_square(all_exs)), write("p1.html", preview_square_1([names[2], names[3], names[4]])),
          write("p2.html", preview_square_2([names[0], names[1]])), write("p3.html", preview_square_3(all_exs))]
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
def verify_data(all_exs):
    """Checks on the in-memory data: structure, bar sums, counts (second method), ties, layout."""
    errs = []
    for pi, exs in enumerate(all_exs):
        if len(exs) != PER_PAGE:
            errs.append(f"page {pi + 1}: {len(exs)} exercises")
        spec = PAGES[pi]
        nbar = 0
        for ex in list(exs) + ([example_ex(pi)] if example_ex(pi) else []):
            L = meter_len(ex.meter)
            xs, bars = exercise_geometry(ex)
            prev_x = None
            flat = [t for ms in ex.measures for t in ms]
            for k, t in enumerate(flat):
                if t.tie_next:
                    if k + 1 >= len(flat) or not flat[k + 1].tied or t.rest or flat[k + 1].rest:
                        errs.append(f"{ex.id}: tie from token {k + 1} does not reach a note")
                if t.tied and (k == 0 or not flat[k - 1].tie_next):
                    errs.append(f"{ex.id}: tied token {k + 1} has no tie before it")
            if ex.page:
                nbar += sum(1 for mi in range(len(ex.measures) - 1) if ex.measures[mi][-1].tie_next)
            for mi, toks in enumerate(ex.measures):
                if sum(t.dur for t in toks) != L:
                    errs.append(f"{ex.id} m{mi + 1}: durations add to {sum(t.dur for t in toks)}, meter is {L}")
                e = 0
                for ti, t in enumerate(toks):
                    d8 = DUR8[t.kind] * (3 if t.dot else 2) // 2
                    if t.dot and DUR8[t.kind] % 2:
                        errs.append(f"{ex.id}: dotted eighth not allowed")
                    if t.dur * 8 != d8:
                        errs.append(f"{ex.id} m{mi + 1} t{ti + 1}: dur {t.dur} != {d8}/8")
                    want = expected_count(ex.meter, e)
                    if t.count != want:
                        errs.append(f"{ex.id} m{mi + 1} t{ti + 1}: count {t.count!r}, expected {want!r}")
                    if t.start * 8 != e:
                        errs.append(f"{ex.id} m{mi + 1} t{ti + 1}: start {t.start} != {e}/8")
                    e += d8
                if e != int(L * 8):
                    errs.append(f"{ex.id} m{mi + 1}: {e}/8 in the bar, meter {ex.meter}")
                if all(t.rest for t in toks) and not (len(toks) == 1 and toks[0].kind == "whole"):
                    errs.append(f"{ex.id} m{mi + 1}: a measure of only rests")
                m0, m1 = bars[mi]
                for ti, x in enumerate(xs[mi]):
                    if prev_x is not None and x - prev_x < BOX_W + 2:
                        errs.append(f"{ex.id}: count boxes {x - prev_x:.1f}pt apart (need {BOX_W + 2:.0f})")
                    prev_x = x
                    if not (m0 + 4 < x - BOX_W / 2 and x + BOX_W / 2 < m1 - 3):
                        errs.append(f"{ex.id} m{mi + 1}: token {ti + 1} leaves its measure box")
                    if x + 2.2 * S >= m1 - 2:
                        errs.append(f"{ex.id} m{mi + 1}: token {ti + 1} too close to the barline")
            if ex.meter not in spec["meters"]:
                errs.append(f"{ex.id}: meter {ex.meter} not on the page spec")
        if nbar < spec["min_bar"]:
            errs.append(f"page {pi + 1}: only {nbar} barline ties, need {spec['min_bar']}")
        kinds = {(t.kind, t.rest, t.dot, t.tie_next, t.tied) for ex in exs for ms in ex.measures for t in ms}
        for f_ in spec["featured"]:
            if not any(m in CELLS[f_][1] for m in spec["meters"]):
                continue
            need = {(k, bool(r), bool(d), "t" in fl, "T" in fl) for k, r, d, fl in CELLS[f_][0]}
            if not need <= kinds:
                errs.append(f"page {pi + 1}: featured rhythm {f_} missing")
    # every skill of the title appears: ties, syncopation, cut time, 6/8
    flat_all = [ex for exs in all_exs for ex in exs]
    if not any(t.tied for ex in flat_all for ms in ex.measures for t in ms):
        errs.append("no ties in the book")
    if not any(ex.meter == "2/2" for ex in flat_all) or not any(ex.meter == "6/8" for ex in flat_all):
        errs.append("cut time or 6/8 missing")
    return errs


def expected_count(meter, e):
    """Second method: e = eighths from the start of the measure."""
    if meter == "6/8":
        return str(e + 1)
    if meter == "2/2":
        if e % 2:
            raise ValueError("eighth position in cut time")
        return str(e // 4 + 1) if e % 4 == 0 else "&"
    return str(e // 2 + 1) if e % 2 == 0 else "&"


def ex_blocks(html):
    return re.findall(r'<svg [^>]*data-ex="[^"]+"[^>]*>.*?</svg>', html, re.S)


def attr(tag, name):
    m = re.search(rf'\b{name}="([^"]*)"', tag)
    return m.group(1) if m else None


def verify_svg(block, fname):
    """Notation checks straight from one rendered SVG. Returns (errors, tokens, rests, notes, ties)."""
    errs = []
    head = re.match(r"<svg [^>]*>", block).group(0)
    eid, mode, meter = attr(head, "data-ex"), attr(head, "data-mode"), attr(head, "data-meter")
    w, h, y0 = float(attr(head, "data-w")), float(attr(head, "data-h")), float(attr(head, "data-y0"))
    tag = f"{fname} {eid} ({mode})"
    n_meas = block.count('<g class="meas"')
    # ---- staff, barlines, time signature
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
    ts = re.findall(r'class="ts"[^>]*>&#x([0-9A-F]+);', block)
    n, d = METERS[meter]
    want_ts = [f"{CUT_GLYPH:X}"] if meter == "2/2" else [f"{0xE080 + n:X}", f"{0xE080 + d:X}"]
    if ts != want_ts:
        errs.append(f"{tag}: time signature glyphs {ts}, expected {want_ts}")
    # bars end positions must equal the measure ends
    mw = (w - FIRST_BAR) / n_meas
    ends = [FIRST_BAR + (i + 1) * mw for i in range(n_meas - 1)]
    if any(abs(a - b) > 0.06 for a, b in zip(bars, ends)):
        errs.append(f"{tag}: inner barlines not at the measure ends")
    # ---- tokens
    toks_all, ntok = [], 0
    nrest = nnote = 0
    L8 = {"4/4": 8, "3/4": 6, "2/4": 4, "2/2": 8, "6/8": 6}[meter]
    meas_chunks = block.split('<g class="meas"')[1:]
    for mi, chunk in enumerate(meas_chunks):
        chunk = chunk.split("</g><g class=\"meas\"")[0]
        toks = []
        e = 0
        stems = []
        eighth_flags = []
        for tm in re.finditer(r'<g class="tok"([^>]*)>(.*?)</g>', chunk, re.S):
            ta, inner = tm.groups()
            kind, rest, dot = attr(ta, "data-kind"), int(attr(ta, "data-rest")), int(attr(ta, "data-dot"))
            count, tie, tied, x = attr(ta, "data-count"), int(attr(ta, "data-tie")), int(attr(ta, "data-tied")), float(attr(ta, "data-x"))
            ntok += 1
            nrest += rest
            nnote += 1 - rest
            glyphs = [int(c, 16) for c in re.findall(r'class="(?:gl|dot)"[^>]*>&#x([0-9A-F]+);', inner)]
            has_dot_glyph = bool(re.search(r'class="dot"', inner))
            stem = re.search(r'<line class="stem" x1="([\d.]+)" y1="([\d.]+)" x2="[\d.]+" y2="([\d.]+)" stroke="#000" stroke-width="([\d.]+)"', inner)
            if kind not in DUR8:
                errs.append(f"{tag}: unknown kind {kind}")
                continue
            # glyph check
            main = [c for c in glyphs if c != DOT_GLYPH]
            if rest:
                if main != [REST_GLYPH[kind]]:
                    errs.append(f"{tag} m{mi + 1}: rest glyph {main} for a {kind} rest")
                if stem:
                    errs.append(f"{tag} m{mi + 1}: a rest has a stem")
                if tie or tied:
                    errs.append(f"{tag} m{mi + 1}: tie on a rest")
            else:
                if stem:
                    if kind != "eighth" or main != [HEAD_GLYPH["eighth"]]:
                        errs.append(f"{tag} m{mi + 1}: stem-line note is not a beamed eighth head")
                    hw = HEAD_W["eighth"] * S
                    sx, sy1, sy2, ssw = (float(v) for v in stem.groups())
                    if abs((sx + ssw / 2) - (x + hw / 2)) > 0.05:
                        errs.append(f"{tag} m{mi + 1}: stem not on the right edge of the head (up stem)")
                    if not sy2 < sy1:
                        errs.append(f"{tag} m{mi + 1}: stem does not point up")
                    stems.append((sx, ssw, sy2))
                else:
                    if main != [NOTE_GLYPH[kind]]:
                        errs.append(f"{tag} m{mi + 1}: note glyph {main} for a {kind} note")
                    if kind == "eighth":
                        eighth_flags.append(x)
            if bool(dot) != has_dot_glyph:
                errs.append(f"{tag} m{mi + 1}: dot flag {dot} but dot glyph {has_dot_glyph}")
            # count written / box
            shown = re.search(r'class="cnt"[^>]*>([^<]*)<', inner)
            if shown:
                from html import unescape
                shown = re.match(r"(.*)", unescape(shown.group(1)))
            box = re.search(r'class="box"', inner)
            want_shown = f"({count})" if tied else count
            if mode == "ws":
                if shown or not box:
                    errs.append(f"{tag} m{mi + 1}: worksheet token must have an empty box and no number")
            elif mode == "fill":
                if not box or not shown or shown.group(1) != want_shown:
                    errs.append(f"{tag} m{mi + 1}: filled box shows {shown.group(1) if shown else None!r}, expected {want_shown!r}")
            else:
                if not shown or shown.group(1) != want_shown:
                    errs.append(f"{tag} m{mi + 1}: key shows {shown.group(1) if shown else None!r}, expected {want_shown!r}")
            # independent count
            try:
                want = expected_count(meter, e)
            except ValueError as ex_:
                errs.append(f"{tag} m{mi + 1}: {ex_}")
                want = None
            if want is not None and count != want:
                errs.append(f"{tag} m{mi + 1}: written count {count!r} but the note starts at eighth {e}: expected {want!r}")
            toks.append((kind, rest, dot, tie, tied, x, e))
            e += DUR8[kind] * (3 if dot else 2) // 2
        if e != L8:
            errs.append(f"{tag} m{mi + 1}: {e} eighths in the measure, {meter} has {L8}")
        # ---- beams: recompute the groups from the tokens, compare with the drawn beam rects
        bl8 = 3 if meter == "6/8" else 2
        runs, cur = [], []
        for i, (kind, rest, dot, tie, tied, x, st) in enumerate(toks):
            if kind == "eighth" and not rest and not dot:
                if cur and toks[cur[-1]][6] // bl8 != st // bl8:
                    runs.append(cur)
                    cur = []
                cur.append(i)
            else:
                if cur:
                    runs.append(cur)
                cur = []
        if cur:
            runs.append(cur)
        want_runs = [r for r in runs if len(r) > 1]
        beams = [tuple(float(v) for v in m.groups()) for m in re.finditer(r'<rect class="beam" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', chunk)]
        if len(beams) != len(want_runs):
            errs.append(f"{tag} m{mi + 1}: {len(beams)} beams drawn, {len(want_runs)} beamed groups expected")
        else:
            for run, (bx, by, bw, bh) in zip(want_runs, beams):
                hw = HEAD_W["eighth"] * S
                xs_ = [toks[i][5] + hw / 2 for i in run]    # right edge of each head = stem right edge
                if abs(bx + bw - xs_[-1]) > 0.05 or abs(bx - (xs_[0] - SW)) > 0.05:
                    errs.append(f"{tag} m{mi + 1}: a beam does not run from the first to the last stem of its group")
                tops = [s_[2] for s_ in stems if any(abs(s_[0] + s_[1] / 2 - xx) < 0.05 for xx in xs_)]
                if len(tops) != len(run) or any(abs(t - by) > 0.01 for t in tops):
                    errs.append(f"{tag} m{mi + 1}: beam is not attached to every stem top of its group")
        n_beamed = sum(len(r) for r in want_runs)
        if len(stems) != n_beamed:
            errs.append(f"{tag} m{mi + 1}: {len(stems)} stem lines for {n_beamed} beamed notes")
        toks_all.append(toks)
        if h and any(t[5] - BOX_W / 2 < 0 or t[5] + BOX_W / 2 > w for t in toks):
            errs.append(f"{tag} m{mi + 1}: a count box leaves the picture")
    # ---- ties: curved arcs between two consecutive note heads of the same line (same pitch: one-line staff)
    flat = [t for ms in toks_all for t in ms]
    index = {(mi, ti): k for k, (mi, ti) in enumerate((mi, ti) for mi, ms in enumerate(toks_all) for ti in range(len(ms)))}
    arcs = re.findall(r'<path class="tie" data-from="(\d+):(\d+)" data-to="(\d+):(\d+)" d="([^"]+)"', block)
    want_ties = [k for k, t in enumerate(flat) if t[3]]
    if len(arcs) != len(want_ties):
        errs.append(f"{tag}: {len(arcs)} tie arcs drawn, {len(want_ties)} tie flags")
    hw_of = lambda kind: HEAD_W[kind] * S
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
        sx, sy = nums[0], nums[1]
        ex_, ey = nums[6], nums[7]
        cys = nums[3], nums[5], nums[7], nums[9], nums[11] if len(nums) > 11 else 0
        ctrl_y = [nums[3], nums[5], nums[9], nums[11]]
        # start under head 1, end under head 2
        if not (t1[5] - hw_of(t1[0]) / 2 <= sx <= t1[5] + hw_of(t1[0]) / 2 + 0.2):
            errs.append(f"{tag}: tie starts at x={sx}, not on head {ka + 1}")
        if not (t2[5] - hw_of(t2[0]) / 2 - 0.2 <= ex_ <= t2[5] + hw_of(t2[0]) / 2):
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
        if (t1[0] == "eighth") != (t1[0] == "eighth"):
            pass
    # nothing leaves the picture
    for m in re.finditer(r'<text class="(?:gl|dot|ts)" x="([\d.]+)"', block):
        if float(m.group(1)) < 0 or float(m.group(1)) > w:
            errs.append(f"{tag}: a glyph starts outside the picture")
    for m in re.finditer(r'<rect class="box" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', block):
        x, y, bw, bh = (float(v) for v in m.groups())
        if x < 0 or x + bw > w or y + bh + 0.5 > h:
            errs.append(f"{tag}: a count box is clipped by the picture")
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
        sig = re.sub(r'class="cnt"[^>]*>[^<]*<', "", re.sub(r'data-mode="\w+"', "", b))
        sig = re.sub(r'<rect class="box"[^>]*/>', "", sig)
        sig = re.sub(r'<text class="grid".*?</text>', "", sig)
        sig = re.sub(r'data-(?:y0|h)="[\d.]+"', "", sig)
        if not eid.startswith("0."):
            (ws if mode == "ws" else key)[eid] = sig
            if mode == "key":
                tt += ntok
                nt += nrest
                nn += nnote
                nties += nt_
    if len(ws) != NPAGES * PER_PAGE or len(key) != NPAGES * PER_PAGE:
        errs.append(f"html has {len(ws)} worksheet lines and {len(key)} key lines, expected {NPAGES * PER_PAGE} each")
    # the worksheet's rhythm (heights differ, so compare the token data) equals the key's
    def toks_of(b):
        return [(attr(t, "data-kind"), attr(t, "data-rest"), attr(t, "data-dot"), attr(t, "data-count"), attr(t, "data-tie"), attr(t, "data-tied"), attr(t, "data-x"))
                for t in re.findall(r'<g class="tok"[^>]*>', b)]
    wsb = {attr(re.match(r"<svg [^>]*>", b).group(0), "data-ex"): b for b in blocks if 'data-mode="ws"' in b[:200]}
    keyb = {attr(re.match(r"<svg [^>]*>", b).group(0), "data-ex"): b for b in blocks if 'data-mode="key"' in b[:200] and not b.startswith('<svg class="rf"')}
    for eid in ws:
        if eid in keyb and toks_of(wsb[eid]) != toks_of(keyb[eid]):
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
    prev = PdfReader(PREVIEW_PDF)
    txt = " ".join(prev.pages[i].extract_text() for i in range(4))
    if txt.count("PREVIEW") < 4:
        errs.append("preview PDF: watermark missing on some pages")
    for i in range(4):
        if "ANSWER KEY" in (prev.pages[i].extract_text() or "").upper() and "Answer key on page" not in prev.pages[i].extract_text():
            errs.append(f"preview PDF page {i + 1}: is an answer key page")
    if any(k in ("key",) for k, _ in PREVIEW_PICKS) or any(k == "key" for k, _ in PREVIEW_SHOTS):
        errs.append("a preview uses an answer key page")
    for pth in (os.path.join(BUILD, n) for n in ("preview.html", "shots.html", "p1.html", "p2.html", "p3.html", "cover.html")):
        if os.path.exists(pth):
            h_ = open(pth).read()
            if 'class="keyblock"' in h_ or "ANSWER KEY</div>" in h_.replace("ak\">", ""):
                errs.append(f"{os.path.basename(pth)} contains an answer key block")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        im = Image.open(p).convert("RGB")
        if im.size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000")
            continue
        # art must not touch the left/right/top edges (the black band and the cover colour block are the only things allowed near the sides)
        px = im.load()
        band_top = 2000 - 168
        edge_rows = range(0, band_top - 2)
        cover = p == COVER_PNG
        for x in list(range(0, 24)) + list(range(1976, 2000)):
            for y in edge_rows:
                if any(c < 245 for c in px[x, y]):
                    errs.append(f"{os.path.basename(p)}: non-white pixel in the edge margin at ({x},{y})")
                    break
            else:
                continue
            break
        for y in range(0, 20):
            if any(any(c < 245 for c in px[x, y]) for x in range(0, 2000, 4)):
                errs.append(f"{os.path.basename(p)}: non-white pixel in the top margin")
                break
        if cover:   # the colour block must stay clear of the white title text region: title region is white around its edges
            pass
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    else:
        title = m.group(1).strip()
        if len(title) > 80:
            errs.append(f"UPLOAD.md: title is {len(title)} chars (max 80)")
        if not title.startswith("Band Rhythm Counting Worksheets") or "Level 2" not in title:
            errs.append("UPLOAD.md: title must lead with 'Band Rhythm Counting Worksheets' and say 'Level 2'")
    for need in ("$5", f"{TOTAL_PAGES} pages", f"{NPAGES} worksheets", "leave a rating", "Follow the Hudson Beat store"):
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
    if tj["price"] != "5.00":
        errs.append("tpt.json price should be 5.00")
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
    # grammar over every sentence in the product and the images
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
    print(f"CHECK OK: {NPAGES * PER_PAGE} exercises, {nmeas} measures, {ntok} tokens ({nnote} notes, {nrest} rests, {nties} ties) in the rendered key; "
          f"every measure adds up to its meter; counts, stems, beams, ties (curved arcs between same-pitch heads), rests and barlines recomputed from the rendered SVG; "
          f"worksheets and keys match; layout, padding and clipping ok on cover, previews and every page; grammar ok; PDF {TOTAL_PAGES} Letter pages, preview 4 (no answer key), "
          f"fonts embedded; images 2000x2000 with clear edges; UPLOAD.md and tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
