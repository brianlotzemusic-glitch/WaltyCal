#!/usr/bin/env python3
"""Sixteenth Note Rhythm Practice Pack (TpT 166): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify rhythms, counts, notation (re-read from the rendered SVG), layout, clipping, pages, fonts, files

Structure copied from tpt/163-band-rhythm-counting-worksheets-level-2/gen.py and rebuilt for sixteenth notes (grades 3-6).
Every exercise is one `Ex` object: measures of tokens (note or rest, kind, start in sixteenths, duration in sixteenths, count).
The worksheet and its answer key are drawn from the same object; the count of every token is computed from its start time.
`--check` does not trust that data: it parses the rendered SVG, works out each note's value from what is drawn (note glyph, or the
number of beams that reach its stem), re-adds every measure with exact integers, recomputes every count with a second method and
checks stems, beams (double beams, partial beams), rests, barlines, blank beats and clipping.

Counting syllables used throughout (stated once on the reference page): 1 e & a  (say "one-ee-and-uh"). 4/4, 3/4 and 2/4 only.
  Cells (one beat unless noted): quarter note or rest, two eighths, four sixteenths, eighth + two sixteenths,
  two sixteenths + eighth, sixteenth + eighth + sixteenth; a half note or half rest takes two beats. No dotted rhythms, no ties.
"""
import json
import os
import random
import re
import subprocess
import sys
from dataclasses import dataclass, field
from fractions import Fraction as F
from html import escape, unescape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "sixteenth-note-rhythm-practice-pack"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#17803B"   # forest green: not used by the covers 153-165 (teal, copper, red-orange, navy, aubergine, gold, raspberry, olive, slate, crimson, cobalt, violet, cerulean)
TITLE = "Sixteenth Note Rhythm Practice Pack"
LISTING_TITLE = "Sixteenth Note Rhythm Practice Pack | Count, Clap & Write | Grades 3-6 | No Prep"
PRICE = "4.50"

S = 7.0              # staff space in pt
SVG_W = 540.0        # worksheet exercise width in pt (7.5 in)
KEY_W = 270.0        # answer-key cell width (two cells per row)
STAFF_X0 = 22.0
Y0 = 31.0            # staff line y inside a worksheet exercise svg
KEY_Y0 = 27.5
BOX_W, BOX_H = 16.0, 19.0
BOX_DY = 16.0        # top of the count box below the staff line
SW = 0.13 * S        # stem and beam stroke
BEAM_T = 0.5 * S     # beam thickness
BEAM_PITCH = 0.75 * S
STUB = 1.25 * S      # partial (stub) beam length
PAD = 6.0

# ------------------------------------------------------------------ music model (all durations in sixteenth notes)
DUR16 = {"half": 8, "quarter": 4, "eighth": 2, "sixteenth": 1}
HEAD_W = 1.18        # notehead width in staff spaces (Bravura)
REST_W = {"half": 1.128, "quarter": 1.08}
NOTE_GLYPH = {"half": 0xE1D3, "quarter": 0xE1D5}
REST_GLYPH = {"half": 0xE4E4, "quarter": 0xE4E5}
GLYPH_REST_KIND = {v: k for k, v in REST_GLYPH.items()}
GLYPH_NOTE_KIND = {v: k for k, v in NOTE_GLYPH.items()}
HEAD_GLYPH = 0xE0A4
CUT = None
METERS = {"4/4": 4, "3/4": 3, "2/4": 2}     # beats per measure (quarter-note beat)
METER_NAME = {"4/4": "4/4", "3/4": "3/4", "2/4": "2/4"}
MEAS_PER_LINE = {"4/4": 1, "3/4": 1, "2/4": 2}
SYL = ["", "e", "&", "a"]        # the count said at 0, 1, 2, 3 sixteenths into a beat (the beat number comes first)


@dataclass
class Tok:
    kind: str
    rest: bool
    start: int       # sixteenths from the start of the measure
    dur: int
    count: str = ""


@dataclass
class Ex:
    page: int
    num: int
    meter: str
    measures: list
    blank: dict = field(default_factory=dict)   # measure index -> beat index left empty (mode "miss")
    mode_hint: str = ""

    @property
    def id(self):
        return f"{self.page}.{self.num}"

    @property
    def label(self):
        if self.page == 0:
            return "Ex"
        if self.page == CLAP_ID:
            return "ABCDEFGH"[self.num - 1]
        if self.page == REF_ID:
            return ""
        if self.mode_hint == "compose" or (self.page == 10 and self.page != 0):
            return "ABC"[(self.num - 1) // 2] + str((self.num - 1) % 2 + 1)
        return str(self.num)


def beats(meter):
    return METERS[meter]


def count_label(start):
    """Count written under a token that starts `start` sixteenths into a measure (second method is expected_count in the check)."""
    beat, sub = divmod(start, 4)
    return str(beat + 1) if sub == 0 else SYL[sub]


# beat cells: name -> (tokens (kind, rest, offset in sixteenths), span in beats)
CELLS = {
    "Q": ([("quarter", 0, 0)], 1),
    "QR": ([("quarter", 1, 0)], 1),
    "H": ([("half", 0, 0)], 2),
    "HR": ([("half", 1, 0)], 2),
    "E2": ([("eighth", 0, 0), ("eighth", 0, 2)], 1),
    "S4": ([("sixteenth", 0, 0), ("sixteenth", 0, 1), ("sixteenth", 0, 2), ("sixteenth", 0, 3)], 1),
    "ESS": ([("eighth", 0, 0), ("sixteenth", 0, 2), ("sixteenth", 0, 3)], 1),
    "SSE": ([("sixteenth", 0, 0), ("sixteenth", 0, 1), ("eighth", 0, 2)], 1),
    "SES": ([("sixteenth", 0, 0), ("eighth", 0, 1), ("sixteenth", 0, 3)], 1),
}
CELL_TEXT = {"Q": "quarter note", "QR": "quarter rest", "H": "half note", "HR": "half rest", "E2": "two eighths", "S4": "four sixteenths",
             "ESS": "eighth and two sixteenths", "SSE": "two sixteenths and eighth", "SES": "sixteenth, eighth, sixteenth"}
H_START = {"4/4": (0, 2), "3/4": (0,), "2/4": (0,)}


def make_measure(meter, names):
    pos = 0
    out = []
    for nm in names:
        toks, span = CELLS[nm]
        if span == 2:
            assert (pos // 4) in H_START[meter], (meter, nm, pos)
        for kind, rest, off in toks:
            out.append(Tok(kind, bool(rest), pos + off, DUR16[kind], count_label(pos + off)))
        pos += span * 4
    assert pos == beats(meter) * 4, (meter, names, pos)
    return out


def random_cells(rng, meter, allowed, featured):
    nb = beats(meter)
    for _ in range(400):
        b, picked = 0, []
        while b < nb:
            opts = [n for n in allowed if CELLS[n][1] <= nb - b and (CELLS[n][1] == 1 or b in H_START[meter])]
            w = [3 if n in featured else 1 for n in opts]
            n = rng.choices(opts, w)[0]
            picked.append(n)
            b += CELLS[n][1]
        if any(not CELLS[n][0][0][1] for n in picked):
            return picked
    raise RuntimeError("cannot fill a measure")


def cells_of(ex_measure_names):
    return ex_measure_names


# ------------------------------------------------------------------ the 10 worksheets
# level, title, meters (one per line), allowed cells, featured cells, skill text, mode, unit label
PAGES = [
    dict(level=1, title="Meet the sixteenth notes", meters=["4/4"] * 6, allowed=["Q", "E2", "S4"], featured=["S4"], mode="ws",
         skill="Four sixteenth notes fit in one beat. Count them 1 e & a.",
         example=("4/4", [["Q", "S4", "E2", "Q"]])),
    dict(level=1, title="Count and clap in 2/4", meters=["2/4"] * 6, allowed=["Q", "QR", "E2", "S4"], featured=["S4", "QR"], mode="ws",
         skill="In 2/4 there are 2 beats in a measure. A rest gets a count too: say it, but do not clap it.", example=None),
    dict(level=1, title="Count and clap in 3/4", meters=["3/4"] * 6, allowed=["Q", "QR", "H", "E2", "S4"], featured=["S4", "H"], mode="ws",
         skill="In 3/4 there are 3 beats in a measure. A half note lasts 2 beats and only its first beat is counted.", example=None),
    dict(level=1, title="Review: three meters", meters=["4/4", "2/4", "3/4", "4/4", "2/4", "3/4"], allowed=["Q", "QR", "H", "HR", "E2", "S4"],
         featured=["S4", "E2", "HR"], mode="ws",
         skill="Check the time signature first. Then count each note or rest where it begins and clap the line.", example=None),
    dict(level=2, title="Eighth + two sixteenths, two sixteenths + eighth", meters=["4/4", "2/4", "4/4", "2/4", "3/4", "3/4"],
         allowed=["Q", "QR", "E2", "S4", "ESS", "SSE"], featured=["ESS", "SSE"], mode="ws",
         skill="An eighth note takes half a beat and two sixteenths take the other half. Eighth + two sixteenths counts 1 & a. Two sixteenths + eighth counts 1 e &.",
         example=("4/4", [["ESS", "SSE", "Q", "E2"]])),
    dict(level=2, title="Sixteenth, eighth, sixteenth", meters=["4/4", "2/4", "3/4", "3/4", "4/4", "2/4"],
         allowed=["Q", "QR", "E2", "S4", "ESS", "SSE", "SES"], featured=["SES"], mode="ws",
         skill="A sixteenth, an eighth and a sixteenth fill one beat. The eighth starts on the e, so the counts are 1 e a.",
         example=("4/4", [["SES", "Q", "SES", "ESS"]])),
    dict(level=2, title="Mixed patterns", meters=["4/4", "2/4", "3/4", "4/4", "2/4", "3/4"],
         allowed=["Q", "QR", "H", "E2", "S4", "ESS", "SSE", "SES"], featured=["ESS", "SSE", "SES", "S4"], mode="ws",
         skill="Every pattern from Levels 1 and 2 is here. Say 1 e & a quietly in your head, write each count, then clap.", example=None),
    dict(level=3, title="Fill the missing beat", meters=["4/4", "2/4", "3/4", "4/4", "2/4", "3/4"],
         allowed=["Q", "E2", "S4", "ESS", "SSE", "SES", "H"], featured=["S4", "ESS", "SSE", "SES"], mode="miss",
         skill="One beat in each measure is empty. The counts are printed under the measure. Draw the notes that match the counts in the dashed box. Beam the notes of a beat together.",
         example=None),
    dict(level=3, title="Write the rhythm to match the counts", meters=["4/4", "2/4", "3/4", "4/4", "2/4"],
         allowed=["Q", "E2", "S4", "ESS", "SSE", "SES"], featured=["S4", "ESS", "SSE", "SES"], mode="match",
         skill="The counts are printed. Draw one note on the staff line at each count. A note lasts until the next count. Every count is a note, so there are no rests. Beam the notes of a beat together.",
         example=None),
    dict(level=3, title="Make your own 4-bar rhythms", meters=["2/4", "2/4", "3/4", "3/4", "4/4", "4/4"], allowed=["Q", "E2", "S4", "ESS", "SSE", "SES"],
         featured=["S4"], mode="compose",
         skill="Write a 4-bar rhythm in each meter, two bars on each staff. Fill every bar with exactly the right number of beats, clap it, then write your counts on the line.",
         example=None),
]
NPAGES = len(PAGES)
assert NPAGES == 10
LEVEL_NAME = {1: "Level 1", 2: "Level 2", 3: "Level 3"}
LEVEL_TASK = {1: "Count and clap", 2: "Mixed patterns", 3: "Write and compose"}
COMPOSE_RULES = ["Use at least one beat of four sixteenth notes.", "Use at least one beat with an eighth note and two sixteenth notes.",
                 "Use a rest or a half note somewhere, and end with a quarter note."]


def line_measures(meter):
    return MEAS_PER_LINE[meter]


def measure_sig(m):
    return tuple((t.kind, t.rest, t.start) for t in m)


def build_cells_page(pi):
    """Choose the cell names for every measure of every line of worksheet pi; retry until featured cells all appear and lines differ."""
    spec = PAGES[pi]
    for attempt in range(2000):
        rng = random.Random(f"sixteenth-{pi}-{attempt}")
        lines, seen = [], {}
        for meter in spec["meters"]:
            ms = []
            for _ in range(line_measures(meter)):
                for _ in range(30):
                    names = random_cells(rng, meter, spec["allowed"], spec["featured"])
                    if seen.get((meter, tuple(names)), 0) < 1:
                        break
                seen[(meter, tuple(names))] = seen.get((meter, tuple(names)), 0) + 1
                ms.append(names)
            lines.append((meter, ms))
        flat = [n for _, ms in lines for names in ms for n in names]
        need = 2 if len(flat) >= 20 else 1
        ok = all(flat.count(f_) >= need for f_ in spec["featured"] if f_ not in ("QR", "HR", "H")) and all(
            sum(1 for _, ms in lines for names in ms if f_ in names) >= 1 for f_ in spec["featured"])
        if spec["mode"] == "match":
            ok = ok and all(sum(1 for _, ms in lines for names in ms if f_ in names) >= 1 for f_ in ("S4", "ESS", "SSE", "SES"))
        if ok:
            return lines
    raise RuntimeError(f"worksheet {pi + 1}: no valid draw")


def make_exercises():
    out = []
    for pi in range(NPAGES):
        spec = PAGES[pi]
        if spec["mode"] == "compose":
            out.append([compose_blank(pi, n + 1, meter) for n, meter in enumerate(spec["meters"])])
            continue
        lines = build_cells_page(pi)
        exs = []
        for n, (meter, ms) in enumerate(lines):
            ex = Ex(pi + 1, n + 1, meter, [make_measure(meter, names) for names in ms])
            if spec["mode"] == "miss":
                rng = random.Random(f"blank-{pi}-{n}")
                for mi, names in enumerate(ms):
                    cand = []
                    b = 0
                    for nm in names:
                        span = CELLS[nm][1]
                        if span == 1 and not CELLS[nm][0][0][1]:
                            cand.append((b, nm))
                        b += span
                    pref = [c for c in cand if c[1] in ("S4", "ESS", "SSE", "SES")]
                    ex.blank[mi] = rng.choice(pref if pref and rng.random() < 0.75 else cand)[0]
            exs.append(ex)
        out.append(exs)
    return out


def compose_blank(pi, n, meter):
    return Ex(pi + 1, n, meter, [[] for _ in range(2)], mode_hint="compose")


def compose_sample(pi, n, meter):
    """A sample answer for compose line n: two bars that obey the page rules (computed, never typed in)."""
    rng = random.Random(f"compose-{n}")
    task = (n - 1) // 2
    names = []
    for mi in range(2):
        if n % 2 == 1 and mi == 0 or n % 2 == 0 and mi == 1:
            allowed = ["Q", "E2", "S4", "ESS", "SSE", "SES"] if mi == 1 else ["Q", "E2", "S4", "ESS"]
        else:
            allowed = ["Q", "E2", "S4", "ESS", "SSE"]
        names.append(random_cells(rng, meter, allowed, ["S4", "ESS", "SES", "SSE"]))
    if n % 2 == 0:
        names[1][-1] = "Q"
    return Ex(pi + 1, n, meter, [make_measure(meter, nm) for nm in names]), names


def compose_samples(pi):
    spec = PAGES[pi]
    out = []
    # one fixed, hand-chosen set of cells per task keeps every rule satisfied; the code builds the tokens, counts and sums
    plan = {
        "2/4": [[["Q", "S4"], ["ESS", "E2"]], [["SSE", "S4"], ["E2", "Q"]]],
        "3/4": [[["Q", "S4", "E2"], ["ESS", "Q", "SSE"]], [["SES", "ESS", "Q"], ["H", "Q"]]],
        "4/4": [[["Q", "S4", "E2", "Q"], ["ESS", "SSE", "QR", "Q"]], [["SES", "Q", "S4", "E2"], ["H", "Q", "Q"]]],
    }
    cnt = {m: 0 for m in plan}
    for n, meter in enumerate(spec["meters"]):
        names = plan[meter][cnt[meter]]
        cnt[meter] += 1
        out.append(Ex(pi + 1, n + 1, meter, [make_measure(meter, nm) for nm in names]))
    return out


def example_ex(pi):
    spec = PAGES[pi]["example"]
    if not spec:
        return None
    meter, names = spec
    return Ex(0, pi + 1, meter, [make_measure(meter, n) for n in names])


def demo_ex(meter, names, num=1, page=0):
    return Ex(page, num, meter, [make_measure(meter, n) for n in names])


# ------------------------------------------------------------------ drawing
def g(cp, x, y, size, fill="#000", cls="gl"):
    return f'<text class="{cls}" x="{x:.2f}" y="{y:.2f}" font-family="Bravura" font-size="{size:.2f}" fill="{fill}">&#x{cp:X};</text>'


def beat_groups(toks):
    """Runs of consecutive eighth/sixteenth notes (no rests between) inside one beat, as lists of token indices (any length)."""
    runs, cur = [], []
    for i, t in enumerate(toks):
        if t.kind in ("eighth", "sixteenth") and not t.rest:
            if cur and toks[cur[-1]].start // 4 != t.start // 4:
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
    """x centre of every token (and every beat start) + measure x ranges. Shared by drawing and the layout check."""
    nm = len(ex.measures)
    fb = first_bar(w)
    mw = (w - fb) / nm
    L16 = beats(ex.meter) * 4
    xs, bars, bx = [], [], []
    for mi, toks in enumerate(ex.measures):
        m0 = fb + mi * mw
        usable = mw - 2 * PAD - 4
        xs.append([m0 + PAD + t.start / L16 * usable + 6 for t in toks])
        bx.append([m0 + PAD + b * 4 / L16 * usable for b in range(beats(ex.meter))])
        bars.append((m0, m0 + mw))
    return xs, bars, bx, usable / L16


def first_bar(w):
    return 50.0 if w > 400 else 44.0


def stem_right(cx):
    """Right edge of an up-stem: the right edge of the notehead centred at cx."""
    return cx + HEAD_W * S / 2


def ex_height(mode, y0):
    if mode in ("ws", "fill", "miss", "match", "compose"):
        return y0 + BOX_DY + BOX_H + 3
    return y0 + 27


def group_top(toks, run, y0):
    return y0 - (3.75 if any(toks[i].kind == "sixteenth" for i in run) else 3.5) * S


def beam_rects(toks, xs, y0, drawn=None):
    """Expected beam rectangles (level, x, y, w) for one measure, from the tokens: primary over each group, secondary over runs of
    sixteenths, stubs for a sixteenth that stands alone in its group."""
    out = []
    for run in beat_groups(toks):
        if len(run) < 2 or (drawn is not None and not drawn[run[0]]):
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
                out.append((2, r[k] - STUB, y2, STUB))          # last note of the group: stub points left
            else:
                out.append((2, r[k] - SW, y2, STUB))            # first (or inner) note: stub points right
            k = j + 1
    return out


def exercise_svg(ex, mode, cls="ex", w=SVG_W, pxw=None):
    """mode: ws (empty count boxes) | fill (boxes with counts, worked example) | key (counts in accent) | say (counts in black, teacher page)
    | miss (counts given, one beat of notes missing) | match (counts given, no notes) | compose (empty staff, grey beat numbers)."""
    s = S
    xs, bars, bxs, step = exercise_geometry(ex, w)
    keymode = mode in ("key", "say")
    y0 = KEY_Y0 if keymode else Y0
    h = ex_height(mode, y0)
    size_attr = f'width="{pxw}px" height="{h * pxw / w:.1f}px"' if pxw else f'width="{w:.0f}pt" height="{h:.0f}pt"'
    out = [f'<svg class="{cls}" data-mode="{mode}" data-ex="{ex.id}" data-meter="{ex.meter}" data-w="{w:.0f}" data-h="{h:.1f}" data-y0="{y0:.1f}" '
           f'xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.1f}" {size_attr} style="display:block;overflow:hidden">']
    out.append(f'<text class="lab" x="0" y="{y0 + 5:.1f}" font-family="Oswald" font-weight="700" font-size="15">{ex.label}</text>')
    out.append(f'<line class="staff" x1="{STAFF_X0}" y1="{y0}" x2="{w - 1}" y2="{y0}" stroke="#000" stroke-width="{0.16 * s:.2f}"/>')
    out.append(f'<line class="bar0" x1="{STAFF_X0}" y1="{y0 - 2 * s}" x2="{STAFF_X0}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="1.1"/>')
    n = beats(ex.meter)
    out.append(g(0xE080 + n, STAFF_X0 + 6, y0 - s, 4 * s, cls="ts"))
    out.append(g(0xE080 + 4, STAFF_X0 + 6, y0 + s, 4 * s, cls="ts"))
    nm = len(ex.measures)
    for mi, toks in enumerate(ex.measures):
        out.append(f'<g class="meas" data-ex="{ex.id}" data-meter="{ex.meter}">')
        blank_beat = ex.blank.get(mi) if mode == "miss" else None
        if blank_beat is not None:
            bx0 = bxs[mi][blank_beat]
            out.append(f'<rect class="blank" x="{bx0 - 1:.2f}" y="{y0 - 4.2 * s:.2f}" width="{4 * step - 4:.2f}" height="{6.7 * s:.2f}" rx="4" '
                       f'fill="none" stroke="#000" stroke-width="1" stroke-dasharray="4 3"/>')
        drawn = [not (mode == "match" or (blank_beat is not None and t.start // 4 == blank_beat)) for t in toks]
        runs = beat_groups(toks)
        beamed = {i for r in runs if len(r) > 1 for i in r}
        for i, t in enumerate(toks):
            cx = xs[mi][i]
            out.append(f'<g class="tok" data-kind="{t.kind}" data-rest="{int(t.rest)}" data-count="{t.count}" data-drawn="{int(drawn[i])}" data-x="{cx:.2f}">')
            if drawn[i]:
                hw = HEAD_W * s
                if i in beamed:
                    out.append(g(HEAD_GLYPH, cx - hw / 2, y0, 4 * s))
                    run = next(r for r in runs if i in r)
                    top = group_top(toks, run, y0)
                    sx = stem_right(cx) - SW / 2
                    out.append(f'<line class="stem" x1="{sx:.2f}" y1="{y0 - 0.168 * s:.2f}" x2="{sx:.2f}" y2="{top:.2f}" stroke="#000" stroke-width="{SW:.2f}"/>')
                elif t.rest:
                    rw = REST_W[t.kind] * s
                    out.append(g(REST_GLYPH[t.kind], cx - rw / 2, y0, 4 * s))
                else:
                    out.append(g(NOTE_GLYPH[t.kind], cx - hw / 2, y0, 4 * s))
            if mode in ("ws", "fill"):
                out.append(f'<rect class="box" x="{cx - BOX_W / 2:.2f}" y="{y0 + BOX_DY:.1f}" width="{BOX_W}" height="{BOX_H}" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>')
            if mode in ("fill", "key", "say", "miss", "match"):
                if mode in ("fill", "miss", "match"):
                    ty, fs = y0 + BOX_DY + 14.5, 15
                else:
                    ty, fs = y0 + 22.5, 13
                fill = ACCENT if mode in ("fill", "key") else "#000"
                out.append(f'<text class="cn" x="{cx:.2f}" y="{ty:.1f}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{fs}" fill="{fill}">{escape(t.count)}</text>')
            out.append("</g>")
        for lvl, bx, by, bw in beam_rects(toks, xs[mi], y0, drawn):
            out.append(f'<rect class="beam" data-lvl="{lvl}" x="{bx:.2f}" y="{by:.2f}" width="{bw:.2f}" height="{BEAM_T:.2f}" fill="#000"/>')
        out.append("</g>")
    if mode == "compose":
        for mi in range(nm):
            for b in range(beats(ex.meter)):
                out.append(f'<text class="grid" x="{bxs[mi][b] + 6:.2f}" y="{y0 + 22:.1f}" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="10" fill="#777">{b + 1}</text>')
        out.append(f'<line class="cline" x1="{first_bar(w):.1f}" y1="{y0 + BOX_DY + 16:.1f}" x2="{w - 1}" y2="{y0 + BOX_DY + 16:.1f}" stroke="#000" stroke-width="0.8"/>')
    for mi in range(nm):
        bx = bars[mi][1]
        if mi == nm - 1:
            out.append(f'<line class="barend1" x1="{bx - 5.2:.1f}" y1="{y0 - 2 * s}" x2="{bx - 5.2:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="1.1"/>')
            out.append(f'<line class="barend2" x1="{bx - 2.6:.1f}" y1="{y0 - 2 * s}" x2="{bx - 2.6:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="3"/>')
        else:
            out.append(f'<line class="bar" x1="{bx:.1f}" y1="{y0 - 2 * s}" x2="{bx:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="1.1"/>')
    out.append("</svg>")
    return "".join(out)


# ------------------------------------------------------------------ text helpers
def amount(units, word):
    """'1 beat', '2 beats', '½ beat', '¼ beat' (grammar-safe)."""
    u = F(units)
    txt = {F(1, 2): "½", F(1, 4): "¼"}.get(u)
    if txt is None:
        assert u.denominator == 1, u
        txt = str(int(u))
    return f"{txt} {word}" + ("" if txt in ("1", "½", "¼") else "s")


def counting_line(meters):
    out = []
    for m in dict.fromkeys(meters):
        out.append(f"{METER_NAME[m]}: " + " ".join(" ".join([str(b + 1), "e", "&", "a"]) for b in range(beats(m))))
    return " · ".join(out)


def tok_text(kind, rest):
    return f"{kind} {'rest' if rest else 'note'}"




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


# ------------------------------------------------------------------ pages (html)
EXTRA_CSS = """
.page > *:not(.wm) { position: relative; z-index: 2; }
.wm { z-index: 1 !important; }
.cb { display: inline-block; width: 11pt; height: 11pt; border: 1.2pt solid #000; border-radius: 2pt; vertical-align: -1.5pt; margin-right: 5pt; background: #fff; }
.clapchk { display: flex; gap: 30pt; font-size: 11pt; border-top: 1pt dashed #777; padding-top: 6pt; margin-top: 4pt; }
.task { display: flex; align-items: baseline; gap: 10pt; margin: 7pt 0 1pt; }
.task b { font-family: 'Oswald'; font-weight: 700; font-size: 13pt; text-transform: uppercase; background: #000; color: #fff; padding: 1pt 8pt 2pt; border-radius: 3pt; }
.task span { font-size: 10.5pt; }
.kgrid { display: grid; grid-template-columns: 270pt 270pt; row-gap: 5pt; margin: 4pt 0 6pt; }
.kgrid .wide { grid-column: 1 / -1; }
.kgrid svg { display: block; }
.bm { display: grid; grid-template-columns: 4.6in 1fr; align-items: center; border-bottom: .8pt solid #999; padding: 1.5pt 0; }
.bm .nm { font-size: 9.5pt; line-height: 1.15; }
.bm .nm b { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 10pt; display: block; }
.bmap { display: grid; grid-template-columns: repeat(4, 1fr); gap: 0; width: 2.4in; height: 24pt; border: 1.3pt solid #000; }
.bmap .h { font-family: 'Oswald'; font-weight: 700; text-align: center; font-size: 11pt; line-height: 13pt; background: #000; color: #fff; text-transform: none; letter-spacing: 0; border-left: 1pt solid #fff; }
.bmap .h:first-child { border-left: 0; }
.bmap .n { background: ACCENT_TINT; border-left: 1.3pt solid #000; height: 11pt; }
.bmap .n.f { border-left: 0; }
.bmap .r { background: repeating-linear-gradient(45deg, #fff, #fff 3pt, #ddd 3pt, #ddd 4pt); }
.bmapw { width: 2.4in; }
.bmhead { display: grid; grid-template-columns: repeat(4, 1fr); width: 2.4in; text-align: center; font-family: 'Oswald'; font-weight: 700; font-size: 11pt; }
.rec { width: 100%; border-collapse: collapse; font-size: 10.5pt; margin: 4pt 0 6pt; }
.rec td, .rec th { border: 1pt solid #000; padding: 4pt 6pt; vertical-align: middle; }
.rec th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; text-align: left; }
.rec td.lvl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 10pt; background: #eee; padding: 3pt 6pt; }
.can { display: grid; grid-template-columns: 1fr 1fr; gap: 3pt 20pt; font-size: 10.5pt; margin: 3pt 0 4pt; }
.can div { display: flex; align-items: flex-start; }
.steps { counter-reset: st; margin: 2pt 0 4pt; padding: 0; list-style: none; }
.steps li { counter-increment: st; font-size: 10.5pt; line-height: 1.3; margin: 0 0 3pt; padding-left: 20pt; position: relative; }
.steps li::before { content: counter(st); position: absolute; left: 0; top: 0; width: 14pt; height: 14pt; border-radius: 7pt; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 9.5pt; text-align: center; line-height: 14pt; }
.chantbl td, .chantbl th { font-size: 10pt; }
""".replace("ACCENT_TINT", "#BFE3CB").replace("ACCENT", ACCENT)
CSS += EXTRA_CSS

# page numbers: 1 cover, 2 teacher notes, 3 reference, 4 clap and say, 5-14 worksheets, 15 record sheet, 16-19 answer keys, 20 terms
P_COVER, P_TEACH, P_REF, P_CLAP = 1, 2, 3, 4
P_WS0 = 5
P_REC = P_WS0 + NPAGES            # 15
P_KEY0 = P_REC + 1                # 16
KEY_GROUPS = [[0, 1, 2], [3, 4, 5], [6, 7], [8, 9]]
N_KEYPAGES = len(KEY_GROUPS)
P_TERMS = P_KEY0 + N_KEYPAGES     # 20
TOTAL_PAGES = P_TERMS
REF_ID, CLAP_ID = 31, 41


def ws_page_no(pi):
    return P_WS0 + pi


def key_page_no(pi):
    return P_KEY0 + next(k for k, grp in enumerate(KEY_GROUPS) if pi in grp)


def level_pages(level):
    idx = [i for i, p in enumerate(PAGES) if p["level"] == level]
    return idx[0], idx[-1]


def level_page_text(level):
    a, b = level_pages(level)
    return f"pages {ws_page_no(a)}–{ws_page_no(b)}"


def meter_label(meters):
    return " · ".join(METER_NAME[m] for m in dict.fromkeys(meters))


def cb(text):
    return f'<span class="cb"></span>{text}'


def worksheet_page(pi, exs, watermark=False):
    spec = PAGES[pi]
    mode = spec["mode"]
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    ex = example_ex(pi)
    ex_note = " The first line is an example." if ex else ""
    if mode == "ws":
        how = (f'<div class="how"><b>Write in the counts.</b> {escape(spec["skill"])} Put the count in the box under each note or rest, '
               f'at the place where it begins.{ex_note}</div>')
    elif mode == "miss":
        how = f'<div class="how"><b>Fill the missing beat.</b> {escape(spec["skill"])}</div>'
    elif mode == "match":
        how = f'<div class="how"><b>Write the rhythm.</b> {escape(spec["skill"])}</div>'
    else:
        how = f'<div class="how"><b>Compose.</b> {escape(spec["skill"])}</div>'
    cnt = f'<div class="cnt">Counts to use: {counting_line(spec["meters"])}</div>' if mode != "compose" else ""
    if mode == "compose":
        body = []
        for t in range(3):
            meter = spec["meters"][2 * t]
            body.append(f'<div class="task"><b>Task {"ABC"[t]}</b><span>{meter} · 4 bars (2 on each staff) · {COMPOSE_RULES[t]}</span></div>')
            body += [exercise_svg(exs[2 * t], "compose"), exercise_svg(exs[2 * t + 1], "compose")]
        lines = body
    else:
        lines = ([exercise_svg(ex, "fill")] if ex else []) + [exercise_svg(e, mode) for e in exs]
    clap = f'<div class="clapchk"><span>{cb("I clapped every line")}</span><span>{cb("I said the counts while I clapped")}</span></div>'
    return (f'<section class="page" data-kind="ws">{wm}'
            f'<div class="top"><div class="h t">Sixteenth Note Rhythm · {LEVEL_NAME[spec["level"]]}<small>{pi + 1}. {escape(spec["title"])}</small></div>'
            f'<div class="tag"><div class="lv">WORKSHEET {pi + 1}</div><div class="ln">{LEVEL_TASK[spec["level"]]} · {meter_label(spec["meters"])}</div></div></div>'
            f'<div class="name">Name<span></span>Date<span class="d"></span></div>{how}{cnt}'
            f'<div class="exs">{"".join(lines)}</div>{clap}'
            f'{foot(COPY, f"Answer key on page {key_page_no(pi)} · Page {ws_page_no(pi)}")}</section>')


def key_cell(e, mode="key"):
    wide = len(e.measures) > 1 and e.meter != "2/4"
    return f'<div class="{"wide" if wide else ""}">{exercise_svg(e, mode, cls="kx", w=SVG_W if wide else KEY_W)}</div>'


def key_block(pi, key_exs):
    spec = PAGES[pi]
    extra = ""
    if spec["mode"] == "compose":
        extra = '<div class="exnote">Answers vary. These are sample answers: check that every bar adds up to its time signature and that the rules for each task are followed.</div>'
    elif spec["mode"] == "miss":
        extra = '<div class="exnote">The counts printed on the worksheet stay the same. The drawn beat is the one that was missing.</div>'
    return (f'<div class="keyblock"><div class="kt"><div>Worksheet {pi + 1}<span> · {escape(spec["title"])}</span></div>'
            f'<span>page {ws_page_no(pi)}</span></div>{extra}<div class="kgrid">{"".join(key_cell(e) for e in key_exs[pi])}</div></div>')


def key_page(kp, key_exs):
    pis = KEY_GROUPS[kp]
    first, last = pis[0] + 1, pis[-1] + 1
    return (f'<section class="page" data-kind="key">'
            f'<div class="top"><div class="h t">Answer Key<small>Worksheets {first} to {last}</small></div>'
            f'<div class="tag"><div class="lv ak">ANSWER KEY</div><div class="ln">Counts are written where each note begins</div></div></div>'
            f'{"".join(key_block(pi, key_exs) for pi in pis)}'
            f'<div style="flex:1"></div>{foot(COPY, f"Answer key · Page {P_KEY0 + kp}")}</section>')


def key_exercises(all_exs):
    """Answer-key exercises: the worksheet exercise itself (same tokens), except the compose page where samples are shown."""
    out = []
    for pi in range(NPAGES):
        out.append(compose_samples(pi) if PAGES[pi]["mode"] == "compose" else all_exs[pi])
    return out


# ------------------------------------------------------------------ cover
def cover_card_lines(all_exs):
    """A real excerpt of worksheet 7 (mixed patterns): its heading and first three lines (the first one filled in, like a student mid-way)."""
    exs = all_exs[6][:3]
    return [exercise_svg(exs[0], "fill", cls="cvx", pxw=590)] + [exercise_svg(e, "ws", cls="cvx", pxw=590) for e in exs[1:]]


def cover_body(all_exs):
    lines = cover_card_lines(all_exs)
    chips = "".join(f'<div class="chip chk">{c}</div>' for c in ("Count", "Clap", "Write"))
    return (f'<div class="sq cover">'
            f'<div class="store chk" style="position:absolute;top:28px;left:0;right:0;margin:0 auto;width:max-content">{BRAND}</div>'
            f'<div class="blk chk" data-edge="1"><div class="hero chk">'
            f'<div class="ch"><span class="pill">WORKSHEET 7</span><span class="cht">Mixed patterns</span></div>'
            f'{"".join(lines)}</div>'
            f'<div class="side"><div class="ribbon chk">NO PREP</div>{chips}</div></div>'
            f'<div class="t1 chk">SIXTEENTH NOTE RHYTHM</div><div class="t2 chk">PRACTICE PACK</div>'
            f'<div class="row chk"><span class="lvl">3 LEVELS</span><span class="rt">Count, clap and write · 1 e &amp; a</span></div>'
            f'<div class="band chk" data-edge="1">GRADES 3\u20136 <em>\u00b7</em> 20 PAGES <em>\u00b7</em> ANSWER KEYS</div></div>')


def cover_page(all_exs):
    return f'<section class="page" style="padding:0"><div style="position:absolute;left:50%;top:50%;width:1000px;height:1000px;margin:-500px 0 0 -500px;transform:scale(.8)">{cover_body(all_exs)}</div></section>'


# ------------------------------------------------------------------ teacher notes, reference, clap and say, record sheet, terms
def teacher_page():
    rows = ""
    for lv, skills in ((1, "Count and clap: quarter notes, eighths and four sixteenths (1 e &amp; a), rests, 4/4, 3/4 and 2/4"),
                       (2, "Mixed patterns: eighth + two sixteenths, two sixteenths + eighth, sixteenth + eighth + sixteenth"),
                       (3, "Write and compose: fill the missing beat, write the rhythm that matches the counts, make your own 4-bar rhythms")):
        a, b = level_pages(lv)
        rows += (f'<tr><td style="white-space:nowrap"><b>{LEVEL_NAME[lv]}</b></td><td>{skills}</td>'
                 f'<td style="white-space:nowrap">Worksheets {a + 1}–{b + 1}</td><td style="white-space:nowrap">pp. {ws_page_no(a)}–{ws_page_no(b)}</td></tr>')
    return (f'<section class="page doc tn"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">{TITLE} · 10 worksheets in 3 levels · grades 3–6</div></div>'
            f'<h2>Level guide</h2><table><tr><th>Level</th><th>Skill</th><th>Sheets</th><th>Pages</th></tr>{rows}</table>'
            f'<p class="small">Page {P_REF} is the student reference page. Page {P_CLAP} is the clap-and-say page. Pages {P_WS0}–{P_REC - 1} are the worksheets, in order of difficulty. '
            f'Page {P_REC} is the record sheet. Pages {P_KEY0}–{P_TERMS - 1} are the answer keys, with the counts written in accent color.</p>'
            f'<div class="cols"><div>'
            f'<h2>How to use</h2><ul>'
            f'<li><b>Count.</b> Students check the time signature, then write the count in the box under every note and rest, at the place where it begins. '
            f'Sixteenth notes are counted <b>1 e &amp; a</b> (page {P_REF}).</li>'
            f'<li><b>Clap.</b> Students say the counts and clap on every note. A rest gets a count, but it is not clapped. '
            f'Page {P_CLAP} is a teacher page for whole-class clap-and-say: show or print it, echo a beat at a time, then clap a whole line.</li>'
            f'<li><b>Write.</b> Level 3 turns the skill around: students fill in a missing beat, draw notes to match printed counts and compose their own 4-bar rhythms.</li>'
            f'<li><b>Record.</b> Page {P_REC} is a record sheet for scores, clap and say checks, and an "I can" list.</li>'
            f'<li><b>Check.</b> Use the answer keys (pages {P_KEY0}–{P_TERMS - 1}). For the compose page the keys show sample answers, so check that each bar adds up.</li>'
            f'<li>Print in black and white. Every page works as a warm-up, a centers task, homework or a sub plan.</li></ul>'
            f'</div><div>'
            f'<h2>Great for</h2><p>General music, band, orchestra and recorder classes in grades 3–6: after students can count quarter and eighth notes and before they read songs with sixteenth notes.</p>'
            f'<h2>Before you start</h2><p>Students should already read quarter notes, quarter rests, half notes and eighth notes, and know that a beat is a steady pulse. '
            f'Level 1 starts with the sixteenth notes themselves.</p>'
            f'<h2>Standards</h2><p>Practices reading, counting and writing rhythm. Supports the National Core Arts Standards for Music, Performing (MU:Pr4.2) '
            f'and Creating (MU:Cr2.1), in grades 3–6.</p>'
            f'<h2>Good to know</h2><p class="small">Rhythms are written on a one-line staff so students focus on counting, not pitch. '
            f'There are no dotted notes and no ties. Every measure is built by a program that checks that it adds up to its time signature, and each key is built from the same data as its worksheet. '
            f'No songs, lyrics or copyrighted characters are used.</p>'
            f'</div></div>{foot(COPY, "Page 2")}</section>')


def beat_demo(name, num):
    """A two-beat example of one beat pattern, with its counts (drawn like any exercise and checked by --check)."""
    return demo_ex("2/4", [[name, name]], num, REF_ID)


def beatmap_row(name, rows_meta):
    """The pattern's one-beat 'map': four boxes headed 1 e & a; each note is a coloured bar from its start to its end; a rest is hatched."""
    toks = CELLS[name][0]
    cells = []
    for kind, rest, off in toks:
        d = DUR16[kind]
        cells.append((off, d, rest))
    html = ""
    for off, d, rest in cells:
        html += f'<div class="n{" r" if rest else ""}{" f" if off == 0 else ""}" style="grid-column:{off + 1} / span {d}"></div>'
    return f'<div class="bmapw"><div class="bmap" style="height:auto;grid-template-rows:auto;border-width:1.3pt">{html}</div></div>'


def ref_page():
    rows = ""
    names = ["Q", "E2", "S4", "ESS", "SSE", "SES"]
    texts = {"Q": ("Quarter note", "1 beat: say 1, clap once"),
             "E2": ("Two eighth notes", "½ beat each: 1 &"),
             "S4": ("Four sixteenth notes", "¼ beat each: 1 e &amp; a"),
             "ESS": ("Eighth + two sixteenths", "1 &amp; a"),
             "SSE": ("Two sixteenths + eighth", "1 e &amp;"),
             "SES": ("Sixteenth + eighth + sixteenth", "1 e a")}
    for k, nm in enumerate(names):
        ex = beat_demo(nm, k + 1)
        head = (f'<div class="bmhead"><span>1</span><span>e</span><span>&amp;</span><span>a</span></div>') if k == 0 else ""
        rows += (f'<div class="bm"><div>{exercise_svg(ex, "key", cls="rf", w=300)}</div>'
                 f'<div><div class="nm"><b>{texts[nm][0]}</b>{texts[nm][1]}</div>{head}{beatmap_row(nm, None)}</div></div>')
    return (f'<section class="page doc rf1" data-kind="ref"><div class="rule"><h1>Reference: Counting Sixteenth Notes</h1>'
            f'<div class="l" style="font-size:13pt">Student reference. Keep this page nearby while you count.</div></div>'
            f'<h2>Count 1 e &amp; a</h2>'
            f'<p>One beat is split into four equal parts. In this book we count the four parts <b>1 e &amp; a</b> (say “one-ee-and-uh”) and use the same words in every measure: '
            f'<b>1 e &amp; a  2 e &amp; a  3 e &amp; a  4 e &amp; a</b>. Some classes say <i>ta-ka-di-mi</i> for four sixteenths: use the words your class already knows. The notes and the beats are the same.</p>'
            f'<table style="margin-top:2pt"><tr><th>Note</th><th>Length</th><th>Same as</th></tr>'
            f'<tr><td>Quarter note</td><td>{amount(1, "beat")}</td><td>2 eighth notes or 4 sixteenth notes</td></tr>'
            f'<tr><td>Eighth note</td><td>{amount(F(1, 2), "beat")}</td><td>2 sixteenth notes</td></tr>'
            f'<tr><td>Sixteenth note</td><td>{amount(F(1, 4), "beat")}</td><td>4 of them make 1 beat</td></tr></table>'
            f'<h2>One beat, six ways <span style="font-family:\'Source Sans 3\';font-weight:400;text-transform:none;font-size:10pt">(each pattern is shown for two beats; the green bar shows how long each note lasts)</span></h2>{rows}'
            f'<p class="small" style="margin:5pt 0 3pt"><b>Beams.</b> Notes in the same beat are joined by a beam. A sixteenth note has two beams: one for the eighth-note part and a second for the sixteenths. '
            f'In eighth + two sixteenths the second beam covers the two sixteenths only. A lone sixteenth in a beat gets a short second beam that points toward its neighbor.</p>'
            f'<p class="small" style="margin:0"><b>Clap and say.</b> Say every count out loud and steadily. Clap only on the counts that have a note: a rest is a silent count. Then say the counts quietly and keep clapping.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_REF}")}</section>')


CLAP_LINES = [("4/4", [["Q", "S4", "E2", "Q"]]), ("2/4", [["S4", "E2"], ["ESS", "Q"]]), ("3/4", [["Q", "SSE", "S4"]]),
              ("4/4", [["ESS", "SSE", "SES", "Q"]]), ("2/4", [["SES", "QR"], ["S4", "S4"]]), ("3/4", [["E2", "ESS", "SES"]])]


def clap_exercises():
    return [Ex(CLAP_ID, n + 1, meter, [make_measure(meter, nm) for nm in ms]) for n, (meter, ms) in enumerate(CLAP_LINES)]


def clap_page(clap_exs):
    def say(n):
        return " ".join(("1" if o == 0 else SYL[o]) for _, _, o in CELLS[n][0])

    def claps(n):
        k = sum(1 for _, r, _ in CELLS[n][0] if not r)
        return f"{k} clap" + ("" if k == 1 else "s")
    echo = "".join(f'<tr><td><b>{CELL_TEXT[n].capitalize()}</b></td><td>{say(n)}</td><td>{claps(n)}</td></tr>'
                   for n in ("Q", "E2", "S4", "ESS", "SSE", "SES"))
    return (f'<section class="page doc tn" data-kind="clap"><div class="rule"><h1>Clap and Say</h1>'
            f'<div class="l" style="font-size:13pt">Teacher page for the whole class: show it, project it, or print it. The counts are written under every note.</div></div>'
            f'<div class="cols"><div><h2>Four steps</h2><ol class="steps">'
            f'<li><b>Echo a beat.</b> Clap one pattern from the table; the class echoes it.</li>'
            f'<li><b>Say the counts</b> of line A together, pointing at each count. Keep the beat steady.</li>'
            f'<li><b>Clap and say.</b> Say each count and clap on every note. Rests are counted but not clapped.</li>'
            f'<li><b>Clap only.</b> Whisper the counts, then think them. Then try lines B to F.</li></ol></div>'
            f'<div><table class="chantbl"><tr><th>One-beat pattern</th><th>Say</th><th>Clap</th></tr>{echo}</table></div></div>'
            f'<div class="exs" style="justify-content:space-evenly">{"".join(exercise_svg(e, "say", cls="ex") for e in clap_exs)}</div>'
            f'{foot(COPY, f"Page {P_CLAP}")}</section>')


def record_page(all_exs):
    totals = []
    for pi in range(NPAGES):
        m = PAGES[pi]["mode"]
        if m == "miss":
            totals.append((sum(len(e.blank) for e in all_exs[pi]), "missing beats"))
        elif m == "compose":
            totals.append((sum(len(e.measures) for e in all_exs[pi]), "bars"))
        else:
            totals.append((len(all_exs[pi]), "lines"))
    rows = ""
    last_level = 0
    for pi in range(NPAGES):
        lv = PAGES[pi]["level"]
        if lv != last_level:
            rows += f'<tr><td class="lvl" colspan="5">{LEVEL_NAME[lv]} · {LEVEL_TASK[lv]}</td></tr>'
            last_level = lv
        n, unit = totals[pi]
        rows += (f'<tr><td style="width:2.3in"><b>{pi + 1}.</b> {escape(PAGES[pi]["title"])}<div class="small" style="margin:0">page {ws_page_no(pi)}</div></td>'
                 f'<td style="width:1.55in">____ / {n} {unit}</td><td style="width:1.2in">{cb("clapped")}</td>'
                 f'<td style="width:1.2in">{cb("said")}</td><td></td></tr>')
    can = ["I can count 1 e &amp; a.", "I can clap four sixteenth notes in one beat.", "I can count eighth + two sixteenths (1 &amp; a).",
           "I can count two sixteenths + eighth (1 e &amp;).", "I can count sixteenth, eighth, sixteenth (1 e a).", "I can count and clap in 2/4, 3/4 and 4/4.",
           "I can fill in a missing beat.", "I can write a rhythm to match counts.", "I can make my own 4-bar rhythm."]
    can_html = "".join(f'<div>{cb(c)}</div>' for c in can)
    return (f'<section class="page doc" data-kind="rec"><div class="rule"><h1>Record Sheet</h1>'
            f'<div class="l" style="font-size:13pt">Keep it in a folder: tick each worksheet when you finish and write your score.</div></div>'
            f'<div class="name" style="margin:2pt 0 4pt">Name<span></span>Class<span class="d"></span></div>'
            f'<table class="rec"><tr><th>Worksheet</th><th>Score (correct / total)</th><th>Clap</th><th>Say</th><th>Date</th></tr>{rows}</table>'
            f'<h2>I can…</h2><div class="can">{can_html}</div>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_REC}")}</section>')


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
    kx = key_exercises(all_exs)
    pages = [cover_page(all_exs), teacher_page(), ref_page(), clap_page(clap_exercises())]
    pages += [worksheet_page(pi, all_exs[pi]) for pi in range(NPAGES)]
    pages.append(record_page(all_exs))
    pages += [key_page(kp, kx) for kp in range(N_KEYPAGES)]
    pages.append(terms_page())
    return pages


# preview PDF: reference page, then one worksheet per level. Never an answer key page, never the clap-and-say page.
PREVIEW_PICKS = [("ref", 0), ("ws", 0), ("ws", 5), ("ws", 7)]


def wm_page(html):
    i = html.index(">") + 1
    return html[:i] + '<div class="wm">PREVIEW</div>' + html[i:]


def preview_pages(all_exs):
    out = []
    for kind, i in PREVIEW_PICKS:
        out.append(wm_page(ref_page()) if kind == "ref" else worksheet_page(i, all_exs[i], True))
    return out


# ------------------------------------------------------------------ square images (cover + previews)
SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 30px; padding-left: .32em; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: 1; white-space: nowrap; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; white-space: nowrap; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; height: 84px; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .08em; font-size: 38px; line-height: 84px; white-space: nowrap; }
.sq .band em { font-style: normal; color: #8FD3A4; }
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
.cover .t2 { position: absolute; top: 652px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 118px; line-height: 1; letter-spacing: .01em; white-space: nowrap; }
.cover .row { position: absolute; top: 826px; left: 0; right: 0; margin: 0 auto; width: max-content; display: flex; align-items: center; gap: 22px; }
.cover .lvl { background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 46px; padding: 6px 22px 8px; border-radius: 8px; line-height: 1; white-space: nowrap; letter-spacing: .03em; }
.cover .rt { font-family: 'Oswald'; font-weight: 300; font-size: 33px; white-space: nowrap; }
""".replace("ACCENT", ACCENT)



SHORT = ["Meet the sixteenths", "Count and clap in 2/4", "Count and clap in 3/4", "Review: three meters", "Eighth + 2 sixteenths",
         "Sixteenth, eighth, sixteenth", "Mixed patterns", "Fill the missing beat", "Match the counts", "Make your own rhythms"]


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'*{{box-sizing:border-box}}html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{body}</body></html>')


def cover_square(all_exs):
    return sq_doc(cover_body(all_exs))


def shot(src, width, label=""):
    lab = f'<div class="lbl chk">{label}</div>' if label else ""
    return f'<div style="width:{width}px"><div class="shot chk"><img src="{src}"></div>{lab}</div>'


def preview_square_1(img):
    labs = ["Level 1: count and clap", "Level 2: mixed patterns", "Level 3: missing beats"]
    shots = "".join(shot(img[i], 272, labs[i]) for i in range(3))
    lv = "".join(f'<div><b style="font-weight:700">{LEVEL_NAME[l]}</b> \u00b7 {LEVEL_TASK[l]}</div>' for l in (1, 2, 3))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:22px">Count, clap and write</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:10px">Real student pages from all three levels</div>'
        f'<div style="display:flex;gap:48px;margin-top:30px">{shots}</div>'
        f'<div class="chk" style="display:flex;flex-direction:column;gap:2px;width:max-content;margin-top:30px;font-family:Oswald;font-weight:300;font-size:26px;white-space:nowrap">{lv}</div>'
        f'<div class="band chk" data-edge="1">3 levels <em>·</em> 10 worksheets <em>·</em> 1 e &amp; a</div></div>')


def preview_square_2(img):
    pair = "".join(shot(img[i], 424, lab) for i, lab in ((0, "Student reference page"), (1, "Level 3: make your own")))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:22px">Reference and compose</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:10px">Students check the counts, then write their own</div>'
        f'<div style="display:flex;gap:64px;margin-top:34px">{pair}</div>'
        f'<div class="band chk" data-edge="1">Teacher notes <em>·</em> record sheet <em>·</em> answer keys</div></div>')


def preview_square_3(all_exs):
    cards = []
    for pi in range(NPAGES):
        ex = all_exs[pi][0]
        svg = exercise_svg(ex, PAGES[pi]["mode"], cls="mini", pxw=412)
        cards.append(f'<div class="card chk" style="width:440px"><div class="ct">{pi + 1}. {escape(SHORT[pi])}</div>{svg}</div>')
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



PREVIEW_SHOTS = [("ref", 0), ("ws", 0), ("ws", 5), ("ws", 7), ("ws", 9)]   # watermarked pages the square previews use


def listing_text():
    nl = sum(len(e) for e in [None] * 0)
    desc = f"""Students can count quarter and eighth notes but freeze when four sixteenth notes land in one beat? This {TITLE} takes them from "1 e & a" to writing their own rhythms. They count, clap and write: 10 no-prep worksheets in 3 levels, with a clap-and-say teacher page, a record sheet and answer keys. For grades 3–6 general music, band, orchestra and recorder.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
• Cover and teacher notes with a level guide and page list (2 pages)
• Student reference page: how to count 1 e & a, the six one-beat patterns, beaming (1 page)
• Clap-and-say teacher page with six lines to echo, say and clap (1 page)
• 10 worksheets in 3 levels (10 pages)
• Record sheet: scores, clap and say checks, and an "I can" list (1 page)
• Answer keys for all 10 worksheets; sample answers for the compose page ({N_KEYPAGES} pages)
• Terms of use, credits and a thank-you page (1 page)

THE 3 LEVELS
Level 1, count and clap (worksheets 1–4): quarter notes, eighth notes and four sixteenth notes in one beat, rests, and the time signatures 4/4, 3/4 and 2/4.
Level 2, mixed patterns (worksheets 5–7): eighth + two sixteenths, two sixteenths + eighth, and sixteenth + eighth + sixteenth.
Level 3, write and compose (worksheets 8–10): fill the missing beat, write the rhythm that matches the counts, and make your own 4-bar rhythms.

HOW IT WORKS
Students check the time signature, write the count in the box under each note or rest, then clap the line. Sixteenth notes are counted 1 e & a; the reference page also mentions ta-ka-di-mi for classes that use it. Rhythms are written on a one-line staff so the focus stays on counting, not pitch. Every measure is built by code so that it adds up to its time signature, and each answer key is built from the same data as its worksheet. Use for warm-ups, centers, homework, assessment or sub plans.

GOOD TO KNOW
• Grades 3–6. Students should already read quarter notes, quarter rests, half notes and eighth notes.
• No dotted notes and no ties; no songs, lyrics or copyrighted characters.
• Print in black and white; the answer keys use one accent color.

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this resource.
Follow the Hudson Beat store for new music resources every week.
"""
    up = f"""# UPLOAD: {TITLE} (TpT 166)

These fields follow the order of TpT's "Add a resource" form. Evergreen item: list any time. Follow-on to the live rhythm counting worksheets (Level 1 and Level 2 for band).

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL_PAGES} pages, US Letter.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages (reference page, worksheet 1, worksheet 6, worksheet 8; no answer key page).

## 1. Title

```
{LISTING_TITLE}
```

## 2. Description

```
{desc}```

## 3. Grades

3, 4, 5, 6

## 4. Subjects

- Music
- Music Composition

## 5. Resource type

- Worksheets
- Printables
- Activities

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Pr4.2 (understanding the elements of music, including rhythm) and MU:Cr2.1 (organizing musical ideas), grades 3–6. Optional.

## 7. Price

**$4.50** (paid; 20-page classroom single, owner range $4.50–6.50).

## 8. Free or paid / preview

Paid. Preview PDF: the reference page and one worksheet from each level, all watermarked. The images show real student pages only and no answer key page.

## 9. Before you publish

- [ ] Nothing seasonal in the listing; it can go live right away.
- Open owner questions: (1) Logo beside HUDSON BEAT (see tpt/STYLE.md). (2) Sixteenth notes are counted 1 e & a (ta-ka-di-mi is mentioned once as another way); dotted-eighth + sixteenth is left out on purpose.
"""
    tj = {"price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
          "grades": ["3rd-grade", "4th-grade", "5th-grade", "6th-grade"], "subjects": ["Music", "Music Composition"],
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
    shots_html = [wm_page(ref_page()) if kind == "ref" else worksheet_page(i, all_exs[i], True) for kind, i in PREVIEW_SHOTS]
    prev = write("preview.html", html_doc(preview_pages(all_exs), "Preview"))
    shots = write("shots.html", html_doc(shots_html, "shots"))
    full = write("resource.html", html_doc(full_pages(all_exs), TITLE))
    render([{"html": prev, "pdf": PREVIEW_PDF}, {"html": shots, "pdf": os.path.join(BUILD, "shots.pdf")}, {"html": full, "pdf": PDF}])
    names = []
    for n in range(len(PREVIEW_SHOTS)):
        subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(n + 1), "-l", str(n + 1), "-singlefile", os.path.join(BUILD, "shots.pdf"),
                        os.path.join(BUILD, f"sh{n + 1}")], check=True)
        names.append(f"sh{n + 1}.png")
    sq = [write("cover.html", cover_square(all_exs)), write("p1.html", preview_square_1([names[1], names[2], names[3]])),
          write("p2.html", preview_square_2([names[0], names[4]])), write("p3.html", preview_square_3(all_exs))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    up, tj = listing_text()
    with open(UPLOAD, "w") as f:
        f.write(up)
    with open(TPT_JSON, "w") as f:
        json.dump(tj, f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")



def ex_blocks(html):
    return re.findall(r'<svg [^>]*data-ex="[^"]+"[^>]*>.*?</svg>', html, re.S)


def attr(tag, name):
    m = re.search(rf'\b{name}="([^"]*)"', tag)
    return m.group(1) if m else None



# ------------------------------------------------------------------ checks
def expected_count(e):
    """Second method: e = sixteenths from the start of the measure."""
    beat, r = e // 4 + 1, e % 4
    return {0: str(beat), 1: "e", 2: "&", 3: "a"}[r]


def all_exercise_lists(all_exs):
    """(name, exercise) for every exercise in the product."""
    out = []
    for pi, exs in enumerate(all_exs):
        out += [(f"ws{pi + 1}", e) for e in exs]
        if example_ex(pi):
            out.append((f"example{pi + 1}", example_ex(pi)))
        if PAGES[pi]["mode"] == "compose":
            out += [(f"sample{pi + 1}", e) for e in compose_samples(pi)]
    out += [("clap", e) for e in clap_exercises()]
    out += [("ref", beat_demo(n, k + 1)) for k, n in enumerate(["Q", "E2", "S4", "ESS", "SSE", "SES"])]
    return out


def verify_data(all_exs):
    """Checks on the in-memory data: structure, bar sums, counts (second method), blank beats, featured patterns, compose rules."""
    errs = []
    for pi, exs in enumerate(all_exs):
        spec = PAGES[pi]
        want_lines = 5 if spec["mode"] == "match" else 6
        if len(exs) != want_lines:
            errs.append(f"worksheet {pi + 1}: {len(exs)} lines, expected {want_lines}")
        if [e.meter for e in exs] != spec["meters"]:
            errs.append(f"worksheet {pi + 1}: meters differ from the page spec")
    for name, ex in all_exercise_lists(all_exs):
        L = beats(ex.meter) * 4
        for mi, toks in enumerate(ex.measures):
            e = 0
            for ti, t in enumerate(toks):
                if t.dur != DUR16[t.kind]:
                    errs.append(f"{name} {ex.id} m{mi + 1} t{ti + 1}: dur {t.dur} != {DUR16[t.kind]}")
                if t.start != e:
                    errs.append(f"{name} {ex.id} m{mi + 1} t{ti + 1}: starts at {t.start}, expected {e}")
                if t.count != expected_count(e):
                    errs.append(f"{name} {ex.id} m{mi + 1} t{ti + 1}: count {t.count!r}, expected {expected_count(e)!r}")
                if t.kind == "half" and (e % 4 or (e // 4) not in H_START[ex.meter]):
                    errs.append(f"{name} {ex.id} m{mi + 1}: half note on beat {e // 4 + 1} of {ex.meter}")
                if t.kind in ("eighth", "sixteenth") and t.rest:
                    errs.append(f"{name} {ex.id}: eighth/sixteenth rests are not used")
                e += t.dur
            if toks and e != L:
                errs.append(f"{name} {ex.id} m{mi + 1}: {e}/16 in the measure, {ex.meter} has {L}")
            if toks and all(t.rest for t in toks):
                errs.append(f"{name} {ex.id} m{mi + 1}: a measure of only rests")
            # every beat group of eighths/sixteenths stays inside its beat and adds up to the beat
            for run in beat_groups(toks):
                tot = sum(toks[i].dur for i in run)
                if tot != 4 or toks[run[0]].start % 4:
                    errs.append(f"{name} {ex.id} m{mi + 1}: a beamed group does not fill exactly one beat")
        if name.startswith("ws"):
            pi = ex.page - 1
            if PAGES[pi]["mode"] == "miss":
                if sorted(ex.blank) != list(range(len(ex.measures))):
                    errs.append(f"{name} {ex.id}: every measure needs one blank beat")
                for mi, b in ex.blank.items():
                    inside = [t for t in ex.measures[mi] if t.start // 4 == b]
                    if not inside or any(t.rest or t.kind == "half" for t in inside):
                        errs.append(f"{name} {ex.id} m{mi + 1}: blank beat {b + 1} is a rest or a half note")
            if PAGES[pi]["mode"] == "match" and any(t.rest for ms in ex.measures for t in ms):
                errs.append(f"{name} {ex.id}: a rest on the 'match the counts' page")
    # featured patterns appear on each page (read back from the tokens)
    for pi, exs in enumerate(all_exs):
        spec = PAGES[pi]
        if spec["mode"] == "compose":
            continue
        pats = set()
        for e in exs:
            for toks in e.measures:
                for run in beat_groups(toks):
                    pats.add(tuple(toks[i].kind[0] for i in run))
        want = {"S4": ("s", "s", "s", "s"), "ESS": ("e", "s", "s"), "SSE": ("s", "s", "e"), "SES": ("s", "e", "s"), "E2": ("e", "e")}
        for f_ in spec["featured"]:
            if f_ in want and want[f_] not in pats:
                errs.append(f"worksheet {pi + 1}: featured pattern {f_} missing")
        if spec["level"] == 1:
            for bad in ("ESS", "SSE", "SES"):
                if want[bad] in pats:
                    errs.append(f"worksheet {pi + 1}: Level 1 uses the Level 2 pattern {bad}")
    # compose samples obey the task rules
    pi = next(i for i, p in enumerate(PAGES) if p["mode"] == "compose")
    smp = compose_samples(pi)
    for e in smp:
        t = {"2/4": 0, "3/4": 1, "4/4": 2}[e.meter]          # Task A = 2/4, B = 3/4, C = 4/4 (every line must obey its task)
        lab = f"compose sample {'ABC'[t]}{e.num} ({e.meter})"
        if len(e.measures) != 4 // 2:
            errs.append(f"{lab}: expected 2 bars on the line")
        toks = [tk for ms in e.measures for tk in ms]
        for ms in e.measures:
            if sum(DUR16[tk.kind] for tk in ms) != beats(e.meter) * 4:
                errs.append(f"{lab}: a bar does not sum to {e.meter}")
        pats = [tuple(tk.kind[0] for tk in ms if tk.start // 4 == b) for ms in e.measures for b in range(beats(e.meter))]
        if t == 0 and ("s", "s", "s", "s") not in pats:
            errs.append(f"{lab} has no beat of four sixteenths")
        if t == 1 and ("e", "s", "s") not in pats:
            errs.append(f"{lab} has no eighth + two sixteenths beat")
        if t == 2:
            if not any(tk.rest or tk.kind == "half" for tk in toks):
                errs.append(f"{lab} has no rest or half note")
            if not (toks[-1].kind == "quarter" and not toks[-1].rest):
                errs.append(f"{lab} does not end with a quarter note")
    return errs


def ex_id_of(head):
    return attr(head, "data-ex")


def verify_svg(block, fname):
    """Notation checks straight from one rendered SVG (the data are not trusted: note values come from the glyphs and the beams).
    Returns (errors, tokens, rests, notes, beams)."""
    errs = []
    head = re.match(r"<svg [^>]*>", block).group(0)
    eid, mode, meter = attr(head, "data-ex"), attr(head, "data-mode"), attr(head, "data-meter")
    w, h, y0 = float(attr(head, "data-w")), float(attr(head, "data-h")), float(attr(head, "data-y0"))
    tag = f"{fname} {eid} ({mode})"
    nb = METERS[meter]
    L16 = nb * 4
    n_meas = block.count('<g class="meas"')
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
    if ts != [f"{0xE080 + nb:X}", f"{0xE084:X}"]:
        errs.append(f"{tag}: time signature glyphs {ts}, expected {[f'{0xE080 + nb:X}', 'E084']}")
    fb = first_bar(w)
    mw = (w - fb) / n_meas
    ends = [fb + (i + 1) * mw for i in range(n_meas - 1)]
    if any(abs(a - b) > 0.06 for a, b in zip(bars, ends)):
        errs.append(f"{tag}: inner barlines not at the measure ends")
    hw = HEAD_W * S
    toks_all, ntok, nrest, nnote, nbeams = [], 0, 0, 0, 0
    chunks = block.split('<g class="meas"')[1:]
    blanks = [tuple(float(v) for v in m.groups()) for m in re.finditer(r'<rect class="blank" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', block)]
    if mode == "miss" and len(blanks) != n_meas:
        errs.append(f"{tag}: {len(blanks)} blank beats for {n_meas} measures")
    if mode != "miss" and blanks:
        errs.append(f"{tag}: a blank beat outside the missing-beat page")
    if mode == "compose":
        if "<g class=\"tok\"" in block and eid.split(".")[0] == "10" and mode == "compose":
            errs.append(f"{tag}: a compose staff must be empty")
        grid = re.findall(r'class="grid"[^>]*>(\d+)<', block)
        if grid != [str(b + 1) for _ in range(n_meas) for b in range(nb)]:
            errs.append(f"{tag}: beat numbers under the compose staff are {grid}")
        if 'class="cline"' not in block:
            errs.append(f"{tag}: no counts line under the compose staff")
    for mi, chunk in enumerate(chunks):
        toks, e = [], 0
        stems, beams = [], []
        for bm in re.finditer(r'<rect class="beam" data-lvl="(\d)" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', chunk):
            lvl, bx, by, bw, bh = bm.groups()
            beams.append((int(lvl), float(bx), float(by), float(bw), float(bh)))
        for tm in re.finditer(r'<g class="tok"([^>]*)>(.*?)</g>', chunk, re.S):
            ta, inner = tm.groups()
            dkind, drest = attr(ta, "data-kind"), int(attr(ta, "data-rest"))
            count, drawn, x = attr(ta, "data-count"), int(attr(ta, "data-drawn")), float(attr(ta, "data-x"))
            ntok += 1
            glyphs = [int(c, 16) for c in re.findall(r'class="gl"[^>]*>&#x([0-9A-F]+);', inner)]
            stem = re.search(r'<line class="stem" x1="([\d.]+)" y1="([\d.]+)" x2="[\d.]+" y2="([\d.]+)" stroke="#000" stroke-width="([\d.]+)"', inner)
            if not drawn:
                if glyphs or stem:
                    errs.append(f"{tag} m{mi + 1}: a token marked not drawn has a notehead or rest")
                if mode not in ("miss", "match"):
                    errs.append(f"{tag} m{mi + 1}: a missing note outside the miss/match pages")
                if not any(bx0 - 0.1 <= x - 6 + 6 and x <= bx0 + bw0 for bx0, _, bw0, _ in blanks) and mode == "miss":
                    errs.append(f"{tag} m{mi + 1}: an undrawn token is outside its dashed beat box")
                kind, rest = dkind, drest
                level = None
            else:
                if mode == "match":
                    errs.append(f"{tag} m{mi + 1}: a note drawn on the 'match the counts' page")
                if mode == "miss" and any(bx0 - 1 <= x <= bx0 + bw0 for bx0, _, bw0, _ in blanks):
                    errs.append(f"{tag} m{mi + 1}: a note drawn inside the dashed (missing) beat")
                main = glyphs
                if stem:
                    sx, sy1, sy2, ssw = (float(v) for v in stem.groups())
                    if main != [HEAD_GLYPH]:
                        errs.append(f"{tag} m{mi + 1}: stemmed note without a plain notehead: {main}")
                    if abs((sx + ssw / 2) - (x + hw / 2)) > 0.05:
                        errs.append(f"{tag} m{mi + 1}: stem not on the right edge of the head (up stem)")
                    if not sy2 < sy1:
                        errs.append(f"{tag} m{mi + 1}: stem does not point up")
                    stems.append((x, sx, ssw, sy2))
                    # note value from the beams that reach this stem
                    level = 0
                    for lv in (1, 2):
                        cov = [b for b in beams if b[0] == lv and b[1] - 0.05 <= sx - ssw / 2 and sx + ssw / 2 <= b[1] + b[3] + 0.05 and abs(b[2] - (sy2 + (lv - 1) * BEAM_PITCH)) < 0.02]
                        if cov:
                            level = lv
                        else:
                            break
                    kind, rest = {1: "eighth", 2: "sixteenth"}.get(level), 0
                    if kind is None:
                        errs.append(f"{tag} m{mi + 1}: a stem with no beam (a flag is not used)")
                        kind = dkind
                else:
                    level = None
                    if len(main) != 1:
                        errs.append(f"{tag} m{mi + 1}: glyphs {main}")
                        kind, rest = dkind, drest
                    elif main[0] in GLYPH_REST_KIND:
                        kind, rest = GLYPH_REST_KIND[main[0]], 1
                    elif main[0] in GLYPH_NOTE_KIND:
                        kind, rest = GLYPH_NOTE_KIND[main[0]], 0
                    else:
                        errs.append(f"{tag} m{mi + 1}: unknown glyph {main[0]:X}")
                        kind, rest = dkind, drest
                if kind != dkind or rest != drest:
                    errs.append(f"{tag} m{mi + 1}: drawn {kind}{' rest' if rest else ''} but data say {dkind}{' rest' if drest else ''}")
            nrest += rest
            nnote += 1 - rest
            # printed counts
            shown = re.search(r'class="cn"[^>]*>([^<]*)<', inner)
            shown = unescape(shown.group(1)) if shown else None
            box = re.search(r'class="box"', inner)
            if mode in ("ws",):
                if shown is not None or not box:
                    errs.append(f"{tag} m{mi + 1}: worksheet token must have an empty box and no number")
            elif mode == "fill":
                if not box or shown != count:
                    errs.append(f"{tag} m{mi + 1}: filled box shows {shown!r}, expected {count!r}")
            elif mode in ("key", "say", "miss", "match"):
                if shown != count:
                    errs.append(f"{tag} m{mi + 1}: printed count {shown!r}, expected {count!r}")
            want = expected_count(e)
            if count != want:
                errs.append(f"{tag} m{mi + 1}: written count {count!r} but the note starts at sixteenth {e}: expected {want!r}")
            toks.append((kind, rest, x, e))
            e += DUR16[kind]
        if toks and e != L16:
            errs.append(f"{tag} m{mi + 1}: {e} sixteenths in the measure, {meter} has {L16}")
        if mode == "compose" and toks:
            errs.append(f"{tag}: a compose staff has notes")
        # ---- beams recomputed from the note values read off the picture
        want_rects = []
        runs, cur = [], []
        for i, (kind, rest, x, st) in enumerate(toks):
            if kind in ("eighth", "sixteenth") and not rest:
                if cur and toks[cur[-1]][3] // 4 != st // 4:
                    runs.append(cur)
                    cur = []
                cur.append(i)
            else:
                if cur:
                    runs.append(cur)
                cur = []
        if cur:
            runs.append(cur)
        drawn_flags = [bool(int(attr(m_.group(1), "data-drawn"))) for m_ in re.finditer(r'<g class="tok"([^>]*)>', chunk)]
        for run in runs:
            if not drawn_flags[run[0]]:
                continue
            if len(run) < 2:
                errs.append(f"{tag} m{mi + 1}: an eighth or sixteenth note alone in its beat (needs a beam partner)")
                continue
            top = y0 - (3.75 if any(toks[i][0] == "sixteenth" for i in run) else 3.5) * S
            r = [toks[i][2] + hw / 2 for i in run]
            want_rects.append((1, round(r[0] - SW, 2), round(top, 2), round(r[-1] - r[0] + SW, 2)))
            k = 0
            while k < len(run):
                if toks[run[k]][0] != "sixteenth":
                    k += 1
                    continue
                j = k
                while j + 1 < len(run) and toks[run[j + 1]][0] == "sixteenth":
                    j += 1
                if j > k:
                    want_rects.append((2, round(r[k] - SW, 2), round(top + BEAM_PITCH, 2), round(r[j] - r[k] + SW, 2)))
                elif k == len(run) - 1:
                    want_rects.append((2, round(r[k] - STUB, 2), round(top + BEAM_PITCH, 2), round(STUB, 2)))
                else:
                    want_rects.append((2, round(r[k] - SW, 2), round(top + BEAM_PITCH, 2), round(STUB, 2)))
                k = j + 1
        got = sorted((lv, round(bx, 2), round(by, 2), round(bw, 2)) for lv, bx, by, bw, bh in beams)
        if len(got) != len(want_rects) or any(abs(a - b) > 0.06 for ga, wa in zip(got, sorted(want_rects)) for a, b in zip(ga, wa)):
            errs.append(f"{tag} m{mi + 1}: beams drawn {got} differ from beams expected {sorted(want_rects)}")
        for lv, bx, by, bw, bh in beams:
            if abs(bh - BEAM_T) > 0.01:
                errs.append(f"{tag} m{mi + 1}: beam thickness {bh}")
        nbeams += len(beams)
        n_stems = sum(1 for i, t in enumerate(toks) if t[0] in ("eighth", "sixteenth") and not t[1] and drawn_flags[i])
        if len(stems) != n_stems:
            errs.append(f"{tag} m{mi + 1}: {len(stems)} stems for {n_stems} beamed notes")
        # ---- layout of the tokens in the measure
        m0 = fb + mi * mw
        m1 = m0 + mw
        prev_x = None
        for kind, rest, x, st in toks:
            if prev_x is not None and x - prev_x < (BOX_W + 1.5 if mode in ("ws", "fill", "miss", "match") else 11.5):
                errs.append(f"{tag} m{mi + 1}: tokens {x - prev_x:.1f}pt apart")
            prev_x = x
            left = x - (BOX_W / 2 if mode in ("ws", "fill", "miss", "match") else hw / 2)
            if not (m0 + 3 <= left and x + hw / 2 + 2 < m1 - 3):
                errs.append(f"{tag} m{mi + 1}: a token leaves its measure box")
            if mode in ("ws", "fill") and x + BOX_W / 2 > m1 - 2:
                errs.append(f"{tag} m{mi + 1}: a count box touches the barline")
        toks_all.append(toks)
    for m in re.finditer(r'<text class="(?:gl|ts)" x="([\d.]+)"', block):
        if float(m.group(1)) < 0 or float(m.group(1)) > w:
            errs.append(f"{tag}: a glyph starts outside the picture")
    for m in re.finditer(r'<rect class="box" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', block):
        x, y, bw, bh = (float(v) for v in m.groups())
        if x < 0 or x + bw > w or y + bh + 0.5 > h:
            errs.append(f"{tag}: a count box is clipped by the picture")
    return errs, ntok, nrest, nnote, nbeams


def verify_html():
    errs = []
    p = os.path.join(BUILD, "resource.html")
    if not os.path.exists(p):
        return ["build/resource.html missing: run gen.py first"], 0, 0, 0, 0
    html = open(p).read()
    blocks = ex_blocks(html)
    ws, key = {}, {}
    tt = nt = nn = nb = 0
    for b in blocks:
        e, ntok, nrest, nnote, nbeams = verify_svg(b, "resource.html")
        errs += e
        head = re.match(r"<svg [^>]*>", b).group(0)
        eid, mode = attr(head, "data-ex"), attr(head, "data-mode")
        toks = [(attr(t, "data-kind"), attr(t, "data-rest"), attr(t, "data-count")) for t in re.findall(r'<g class="tok"[^>]*>', b)]
        if mode in ("ws", "miss", "match", "compose"):
            ws[eid] = toks
        elif mode == "key" and not eid.startswith(("0.", "31.")):
            key[eid] = toks
            tt += ntok
            nt += nrest
            nn += nnote
            nb += nbeams
    want_ids = [f"{pi + 1}.{n + 1}" for pi in range(NPAGES) for n in range(5 if PAGES[pi]["mode"] == "match" else 6)]
    for i_ in want_ids:
        if i_ not in key:
            errs.append(f"{i_}: no answer key line")
        elif PAGES[int(i_.split('.')[0]) - 1]["mode"] != "compose" and ws.get(i_) != key[i_]:
            errs.append(f"{i_}: worksheet and answer key rhythms differ")
    nclap = sum(1 for b in blocks if 'data-mode="say"' in b[:200])
    if nclap != 6:
        errs.append(f"{nclap} clap-and-say lines, expected 6")
    n_ws = sum(1 for i_ in want_ids if i_ in ws)
    if n_ws != len(want_ids):
        errs.append(f"{n_ws} worksheet lines, expected {len(want_ids)}")
    return errs, tt, nt, nn, nb


def text_of(html):
    return strip_counts(_text_of(html))


def strip_counts(t):
    """Counting syllables ('1 e & a', '1 & a', 'e a') are not sentences: replace runs of three or more with COUNTS."""
    return re.sub(r"(?:(?<![\w])(?:[1-4]|e|&|a)(?![\w])\s*){3,}", "COUNTS ", t)


def _text_of(html):
    t = re.sub(r"<style.*?</style>", " ", html, flags=re.S)
    t = re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " | ", t)
    return re.sub(r"\s+", " ", unescape(t))


GRAMMAR = [
    (r"(?<![\d½¼/.])1 (beats|counts|measures|claps|lines|bars)\b", "plural after 1"),
    (r"(?<!\d)[½¼] (beats|counts)\b", "plural after a fraction"),
    (r"(?<![/\d])\b(?:[2-9]|[1-9]\d+) (beat|count|measure|note|rest|line|bar)(?![a-z])", "singular after a number above 1"),
    (r"\ba (?!one\b|unit\b|use)(eighth|a|e|i|o|u)\w*\b", "'a' before a vowel sound"),
    (r"\ban (quarter|half|whole|dotted|tied|beamed|sixteenth|beat|measure)\b", "'an' before a consonant sound"),
    (r"\b([A-Za-z]{2,}) \1\b", "repeated word"),
]


def grammar_errors(text, where):
    errs = []
    for pat, why in GRAMMAR:
        for m in re.finditer(pat, text, re.I):
            ctx = text[max(0, m.start() - 25): m.end() + 25]
            if why == "repeated word" and m.group(1).lower() in ("that", "had", "preview", "say", "counts"):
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
        if P_WS0 <= n < P_REC and f"WORKSHEET {n - P_WS0 + 1}" not in t.upper().replace("\n", " "):
            errs.append(f"PDF page {n}: worksheet heading missing")
        if P_KEY0 <= n < P_TERMS and "ANSWER KEY" not in t.upper():
            errs.append(f"PDF page {n}: answer key heading missing")
    prev = PdfReader(PREVIEW_PDF)
    texts = [prev.pages[i].extract_text() or "" for i in range(4)]
    if sum(t.count("PREVIEW") for t in texts) < 4:
        errs.append("preview PDF: watermark missing on some pages")
    for i, t in enumerate(texts):
        if "Answer key on page" not in t and "ANSWER KEY" in t.upper():
            errs.append(f"preview PDF page {i + 1}: is an answer key page")
        if "Clap and Say" in t or "CLAP AND SAY" in t.split("Page")[0].upper()[:200]:
            errs.append(f"preview PDF page {i + 1}: is the teacher clap-and-say page")
    for pth in (os.path.join(BUILD, n) for n in ("preview.html", "shots.html", "p1.html", "p2.html", "p3.html", "cover.html")):
        if os.path.exists(pth):
            h_ = open(pth).read()
            if 'class="keyblock"' in h_ or 'data-mode="key"' in h_.replace('class="rf"', "") and "rf" not in h_ and "cover" not in pth or 'data-mode="say"' in h_:
                errs.append(f"{os.path.basename(pth)} contains an answer key block")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        im = Image.open(p).convert("RGB")
        if im.size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000")
            continue
        px = im.load()
        band_top = 2000 - 168
        for x in list(range(0, 24)) + list(range(1976, 2000)):
            if any(any(c < 245 for c in px[x, y]) for y in range(0, band_top - 2)):
                errs.append(f"{os.path.basename(p)}: non-white pixel in the edge margin at x={x}")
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
        if not title.startswith("Sixteenth Note Rhythm"):
            errs.append("UPLOAD.md: title must lead with 'Sixteenth Note Rhythm'")
    for need in ("$4.50", f"{TOTAL_PAGES} pages", f"{NPAGES} worksheets", "leave a rating", "Follow the Hudson Beat store", "3, 4, 5, 6"):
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
    if tj["grades"] != ["3rd-grade", "4th-grade", "5th-grade", "6th-grade"]:
        errs.append("tpt.json grades must be 3rd-6th (four boxes)")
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
    e2, ntok, nrest, nnote, nbeams = verify_html()
    errs += e2
    for n in ("preview.html", "shots.html", "p1.html", "p2.html", "p3.html", "cover.html"):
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
    nmeas = sum(len(ex.measures) for _, ex in all_exercise_lists(all_exs))
    print(f"CHECK OK: {len(all_exercise_lists(all_exs))} exercises, {nmeas} measures; in the rendered keys {ntok} tokens ({nnote} notes, {nrest} rests, {nbeams} beams); "
          f"note values re-read from glyphs and beams, every measure adds up to its meter, counts recomputed, beams (double and partial), stems, rests, barlines and blank beats verified from the SVG; "
          f"worksheets and keys match; layout, padding and clipping ok on cover, previews and every page; grammar ok; PDF {TOTAL_PAGES} Letter pages, preview 4 (no answer key), "
          f"fonts embedded; images 2000x2000 with clear edges; UPLOAD.md and tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
