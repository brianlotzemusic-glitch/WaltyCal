#!/usr/bin/env python3
"""Time Signature Worksheets (TpT 174): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify bars, bar lines, time signatures, answer keys, notation geometry, layout, clearances, claims, files

Structure copied from tpt/169-rest-reading-worksheets/gen.py (pages, keys, cover, previews, layout checks), tpt/166 and tpt/171 (rhythm counting).
Model: a bar is a list of cells (Q, E2, H, DH, W in 2/4 3/4 4/4; EEE, QE, EQ, QD in 6/8); a cell is a list of notes (kind, dotted).
Durations are in EIGHTH-NOTE units (whole 8, dotted half 6, half 4, dotted quarter 3, quarter 2, eighth 1).
Every note sits on the middle line of a five-line staff, stems down (no clef: only rhythm matters here), drawn with Bravura glyphs;
beamed eighths are drawn as heads + stems + a beam rectangle (pairs in 2/4 3/4 4/4, groups of three in 6/8).
`--check` does not trust the data: it parses the rendered HTML, recomputes every note value, start, bar line, bar sum, beam group, time signature
and count from the DRAWN glyphs and lines, derives each answer from the DRAWN worksheet, and compares it with the key. It also measures
clearances (note/stem/dot/beam to barline, time-signature numeral, box and neighbour), page layout, cover and preview squares, claims and files.
Fonts: Bravura (notation), Oswald, Source Sans 3 (../fonts, OFL).
"""
import json
import os
import random
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "time-signature-worksheets"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#B8446C"   # dusty rose: clearly between crimson 162 and fuchsia 168 in hue/lightness, not green/teal/violet/orange (rescue 2: replaces jade)
LIGHT = "#F4B6C9"    # light tint of the accent for dots on the black band
TITLE = "Time Signature Worksheets"
UPLOAD_TITLE = "Time Signature Worksheets | 2/4 3/4 4/4 6/8 | Count, Bar Lines | Gr 4-7 | Keys"
PRICE = "4.25"
PXU_PAGE = 250 / 72.0      # output pixels per point at 250 dpi
GAP_PX = 8.5               # minimum clearance between a symbol and a barline / numeral / box, in output pixels (the rule asks for 8)

# ------------------------------------------------------------------ music model (durations in eighth notes)
DURS = {("whole", 0): 8, ("half", 1): 6, ("half", 0): 4, ("quarter", 1): 3, ("quarter", 0): 2, ("eighth", 0): 1}
NOTE_CP = {"whole": 0xE0A2, "half": 0xE1D4, "quarter": 0xE1D6, "eighth": 0xE1D8}   # stem-down glyphs; beamed eighths use head + stem + beam
CP_NOTE = {v: k for k, v in NOTE_CP.items()}
HEAD_CP = 0xE0A4
DOT_CP = 0xE1E7
DIGIT_CP = {n: 0xE080 + n for n in range(10)}
# Bravura ink boxes in staff spaces (xmin, ymin, xmax, ymax; y up from the glyph origin), read from the font file with fontTools
INK = {0xE0A2: (0.0, -0.5, 1.688, 0.5), 0xE0A4: (0.0, -0.5, 1.18, 0.5), 0xE1D4: (0.0, -3.5, 1.365, 0.58), 0xE1D6: (0.0, -3.5, 1.328, 0.564),
       0xE1D8: (0.0, -3.528, 1.328, 0.564), 0xE1E7: (0.0, -0.2, 0.4, 0.2), 0xE082: (0.08, -1.028, 1.704, 1.016), 0xE083: (0.08, -1.004, 1.604, 0.996),
       0xE084: (0.08, -1.0, 1.8, 1.004), 0xE086: (0.08, -0.996, 1.656, 1.004), 0xE088: (0.08, -1.036, 1.664, 1.037)}
HEAD_W = 1.18
METERS = {"2/4": 4, "3/4": 6, "4/4": 8, "6/8": 6}      # eighths in a bar
METER_ORDER = ["2/4", "3/4", "4/4", "6/8"]
SIMPLE = ("2/4", "3/4", "4/4")
CELLS = {"Q": [("quarter", 0)], "E2": [("eighth", 0), ("eighth", 0)], "H": [("half", 0)], "DH": [("half", 1)], "W": [("whole", 0)],
         "EEE": [("eighth", 0)] * 3, "QE": [("quarter", 0), ("eighth", 0)], "EQ": [("eighth", 0), ("quarter", 0)], "QD": [("quarter", 1)]}
BEAMED = {"E2", "EEE"}
CELL_NAMES = {"Q": "quarter note", "E2": "two eighth notes", "H": "half note", "DH": "dotted half note", "W": "whole note",
              "EEE": "three eighth notes", "QE": "quarter + eighth", "EQ": "eighth + quarter", "QD": "dotted quarter note"}

S_LINE = 6.4          # staff space (pt) on full-width lines
S_BOX = 6.6           # staff space on count worksheets
SW = 0.13             # stem stroke (staff spaces)
BEAM_T = 0.5          # beam thickness (staff spaces)
BOX_W, BOX_H = 18.0, 19.0
TOP = 16.0
TSCOL = 2.7           # width of the time-signature column in staff spaces
COLW = 260.0


def fmt_beats(e):
    """Beats (quarter notes) for a duration in eighths."""
    w, h = divmod(e, 2)
    return (str(w) if w or not h else "") + ("½" if h else "")


def tok(kind, dot, start, beam=None):
    return dict(kind=kind, dot=dot, start=start, dur=DURS[(kind, dot)], beam=beam)


def bar_tokens(cells, offset=0, bidx=0):
    toks, pos = [], offset
    for ci, c in enumerate(cells):
        gid = f"{bidx}.{ci}" if c in BEAMED else None
        for kind, dot in CELLS[c]:
            t = tok(kind, dot, pos, gid)
            toks.append(t)
            pos += t["dur"]
    return toks


def cells_total(cells):
    return sum(DURS[k] for c in cells for k in CELLS[c])


def line_tokens(line):
    toks, pos = [], 0
    for bi, cells in enumerate(line["bars"]):
        toks += bar_tokens(cells, pos, bi)
        pos += cells_total(cells)
    return toks


def line_total(line):
    return sum(cells_total(b) for b in line["bars"])


def line_bounds(line):
    out, pos = [], 0
    for cells in line["bars"][:-1]:
        pos += cells_total(cells)
        out.append(pos)
    return out


def simple_cells(beats):
    out = []

    def rec(b, acc):
        if b == beats:
            out.append(tuple(acc))
            return
        for c in ("Q", "E2"):
            rec(b + 1, acc + [c])
        if b + 2 <= beats and ((beats == 2 and b == 0) or (beats == 3 and b in (0, 1)) or (beats == 4 and b in (0, 2))):
            rec(b + 2, acc + ["H"])
        if beats == 3 and b == 0:
            rec(3, acc + ["DH"])
        if beats == 4 and b == 0:
            rec(4, acc + ["W"])
    rec(0, [])
    return out


ALL_BARS = {"2/4": simple_cells(2), "3/4": simple_cells(3), "4/4": simple_cells(4),
            "6/8": [(a, b) for a in ("EEE", "QE", "EQ", "QD") for b in ("EEE", "QE", "EQ", "QD")]}
WEIGHT = {"Q": 3.0, "E2": 2.0, "H": 1.2, "DH": 1.0, "W": 0.8, "EEE": 2.0, "QE": 1.6, "EQ": 1.6, "QD": 2.2}


def simple_valid(toks):
    """Positional validity in 2/4 3/4 4/4: notes of a beat or more start on a beat, no dotted quarter, eighths come in beat pairs."""
    for t in toks:
        if t["dur"] == 3:
            return False
        if t["dur"] >= 2 and t["start"] % 2:
            return False
    es = {t["start"] for t in toks if t["dur"] == 1}
    for s in es:
        if (s + 1 if s % 2 == 0 else s - 1) not in es:
            return False
    return True


def c68_valid(toks):
    """Positional validity in 6/8: no note crosses the middle of the bar, except a note that fills the bar."""
    return all(t["start"] >= 3 or t["start"] + t["dur"] <= 3 or (t["start"] == 0 and t["dur"] == 6) for t in toks)


def ambiguous6(cells):
    """A bar of six eighths that could be read in both 3/4 and 6/8 from note positions alone."""
    toks = bar_tokens(cells)
    return simple_valid(toks) and c68_valid(toks)


def strict68(toks):
    """6/8 under the stated convention: two groups of three eighths (starts 0 and 3), each one dotted quarter or three eighths joined in a beam of three.
    A bar of two dotted quarters is left out of the identify questions (it can be felt as 3/4 hemiola), so a 6/8 bar there has at least one group of three eighths."""
    ngroup = 0
    for lo in (0, 3):
        g = [t for t in toks if lo <= t["start"] < lo + 3]
        if len(g) == 1 and g[0]["dur"] == 3 and g[0]["start"] == lo:
            continue
        if len(g) == 3 and all(t["dur"] == 1 for t in g):
            ngroup += 1
            continue
        return False
    return ngroup >= 1


def fit_bar(meter, toks):
    """Does one bar (notes with starts relative to the bar) fit `meter` under the convention?
    2/4 3/4 4/4: the right number of beats, every note of a beat or more starts on a beat, eighths come in beamed beat pairs.
    6/8: exactly two groups of three (see strict68)."""
    if sum(t["dur"] for t in toks) != METERS[meter]:
        return False
    return strict68(toks) if meter == "6/8" else simple_valid(toks)


def fit_meters(bars_toks):
    """The time signatures (of the four taught) that every bar of a line fits."""
    return [m for m in METER_ORDER if all(fit_bar(m, b) for b in bars_toks)]


def id_ok(meter, cells):
    """A bar may be used where a student writes or chooses the time signature only if exactly its own time signature fits it
    (and, for 3/4, it is not six eighths in a row: the old rule)."""
    if meter == "3/4" and ambiguous6(cells):
        return False
    return fit_meters([bar_tokens(cells)]) == [meter]


def pick_bar(rng, meter, exclude=(), need=None):
    for _ in range(5000):
        pool = ALL_BARS[meter]
        cells = rng.choices(pool, [sum(WEIGHT[c] for c in b) / len(b) for b in pool])[0]
        if cells in exclude or (need and not need(cells)):
            continue
        return cells
    raise RuntimeError(f"no bar for {meter}")


def distinct(rng, meters, count, need=None, ok=lambda m, c: True, nbars=1, sheet_unique=True):
    """`count` lines; line i uses meters[i % len(meters)] with nbars bars (int or list), all different inside a line and between lines."""
    out, seen = [], set()
    for _ in range(20000):
        if len(out) == count:
            break
        meter = meters[len(out) % len(meters)]
        nb = nbars[len(out) % len(nbars)] if isinstance(nbars, list) else nbars
        bars = []
        for _k in range(nb):
            c = None
            for _t in range(500):
                c = pick_bar(rng, meter, exclude=bars, need=None)
                if ok(meter, c):
                    break
            bars.append(c)
        key = (meter, tuple(bars))
        line = dict(meter=meter, bars=bars)
        if key in seen or (need and not need(line)):
            continue
        if nb == 1 and sheet_unique and any(l["meter"] == meter and l["bars"] == bars for l in out):
            continue
        seen.add(key)
        out.append(line)
    if len(out) != count:
        raise RuntimeError("could not build lines")
    return out


# ------------------------------------------------------------------ the 10 worksheets
NWS = 10
WS_TITLE = {1: "Count the beats in 2/4 and 3/4", 2: "Count the beats in 4/4", 3: "Count the beats in 6/8",
            4: "Add bar lines in 2/4 and 3/4", 5: "Add bar lines in 4/4", 6: "Add bar lines in 6/8 and 3/4",
            7: "Write the time signature: 2/4, 3/4, 4/4", 8: "Write the time signature: all four",
            9: "Choose the time signature", 10: "Which bar is wrong?"}
WS_SHORT = {1: "Beats in 2/4, 3/4", 2: "Beats in 4/4", 3: "Count in 6/8", 4: "Bar lines 2/4, 3/4", 5: "Bar lines 4/4", 6: "Bar lines 6/8, 3/4",
            7: "Write it: 2/4 3/4 4/4", 8: "Write it: all four", 9: "Choose it", 10: "Find the wrong bar"}
WS_SKILL = {1: "Count each bar and write its beats.", 2: "Count bars of four beats.", 3: "Count 1 la li 2 la li.",
            4: "Draw the bar lines for 2/4 and 3/4.", 5: "Draw the bar lines for 4/4.", 6: "Draw the bar lines for 6/8 and 3/4.",
            7: "Write the time signature of each bar.", 8: "Write 2/4, 3/4, 4/4 or 6/8.", 9: "Circle the one time signature that fits.",
            10: "Find the bar that does not add up."}
WS_HOW = {
    1: "These bars have no time signature yet. Write the count in the box under every note (1 &amp; 2 &amp;), then write how many beats are in the bar. "
       "A quarter note is 1 beat, a half note 2, a dotted half note 3. Two eighth notes joined together make 1 beat.",
    2: "Write the count in the box under every note, then write how many beats are in the bar. A whole note is 4 beats. Most of these bars are in 4/4; a few are in 2/4 or 3/4.",
    3: "6/8 is counted in two groups of three: <b>1 la li 2 la li</b>. Write the count in the box under every note, at the place where the note starts. "
       "A dotted quarter note fills a whole group of three.",
    4: "Each line starts with its time signature, and the bar lines are missing. Add up the beats as you go from left to right and draw a bar line each time "
       "you reach the number on top of the time signature. The last bar line is already there.",
    5: "Every bar in 4/4 holds four beats. Add up the beats as you go and draw a bar line every time you reach 4. The last bar line is already there.",
    6: "6/8 bars hold six eighth notes, in two groups of three. 3/4 bars hold three beats. Look at the time signature at the start of each line and draw the missing bar lines. "
       "The last bar line is already there.",
    7: "Add up the beats in each bar. The top number of the time signature is the number of beats in a bar and the bottom 4 means a quarter note is one beat. "
       "Write the time signature in the box.",
    8: "Write the time signature in the box. Add up the bar first. 6/8 and 3/4 both have six eighth notes, so look at how the notes are grouped: "
       "6/8 is two groups of three (eighth notes joined in threes, or a dotted quarter note), 3/4 is three quarter-note beats.",
    9: "Add up the bar. Circle the letter of the one time signature that the bar fits. 3/4 is three quarter-note beats; 6/8 is two groups of three eighths. "
       "Some questions have three choices.",
    10: "Each line has a time signature and three bars. Two bars add up; one does not. Write the number of the wrong bar, then circle TOO MANY if it holds more than the "
        "time signature allows or TOO FEW if it holds less.",
}
NITEMS = {1: 12, 2: 12, 3: 10, 4: 8, 5: 8, 6: 8, 7: 8, 8: 8, 9: 8, 10: 6}
MODE = {1: "count", 2: "count", 3: "count", 4: "bars", 5: "bars", 6: "bars", 7: "ts", 8: "ts", 9: "mc", 10: "fix"}


def option_set(meter):
    """Options offered for a choose-it question: all four, except that a 6/8 question never offers 3/4 (so it has three options)."""
    return [m for m in METER_ORDER if not (meter == "6/8" and m == "3/4")]


def mixed(rng, lst):
    for _ in range(5000):
        l2 = lst[:]
        rng.shuffle(l2)
        if all(l2[i] != l2[i + 1] for i in range(len(l2) - 1)):
            return l2
    return lst


def build_ws(n):
    rng = random.Random(f"ts174-{n}")
    mode = MODE[n]
    cnt = NITEMS[n]
    if n == 1:
        pool = [(m, c) for m in ("2/4", "3/4") for c in ALL_BARS[m]]
        items = []
        for _ in range(500):
            sel = rng.sample(pool, cnt)
            if any(c == ("DH",) for m, c in sel) and sum(m == "2/4" for m, c in sel) >= 4:
                break
        items = [dict(meter=m, bars=[c]) for m, c in mixed(rng, sel)]
        for it in items:
            it["bars"] = [it["bars"][0]]
    elif n == 2:
        sel = []
        for _ in range(500):
            sel = [("4/4", c) for c in rng.sample(ALL_BARS["4/4"], 8)] + [("3/4", rng.choice(ALL_BARS["3/4"])), ("2/4", rng.choice(ALL_BARS["2/4"])),
                                                                         ("3/4", rng.choice(ALL_BARS["3/4"])), ("2/4", rng.choice(ALL_BARS["2/4"]))]
            if ("4/4", ("W",)) in sel and len(set(sel)) == 12:
                break
        items = [dict(meter=m, bars=[c]) for m, c in mixed(rng, sel)]
    elif n == 3:
        sel = []
        for _ in range(500):
            sel = rng.sample(ALL_BARS["6/8"], cnt)
            if any("QD" in c for c in sel) and sum(("EEE" in c) for c in sel) >= 3:
                break
        items = [dict(meter="6/8", bars=[c]) for c in mixed(rng, sel)]
    elif n == 4:
        items = distinct(rng, ["2/4", "3/4"], cnt, nbars=[4, 3])
    elif n == 5:
        items = distinct(rng, ["4/4"], cnt, nbars=[3, 2, 3, 2])
    elif n == 6:
        items = distinct(rng, ["6/8", "3/4", "6/8"], cnt, nbars=3)
    elif n in (7, 8, 9):
        meters = {7: ["2/4", "3/4", "4/4"], 8: ["6/8", "2/4", "4/4", "3/4"], 9: ["3/4", "6/8", "2/4", "4/4"]}[n]
        for _ in range(200):
            items = distinct(rng, meters * 3, cnt, ok=id_ok, nbars=1 if n == 9 else 2)
            order = [it["meter"] for it in items]
            if len(set(order[:4])) >= 3:
                break
        items = mixed_lines(rng, items)
        if n == 9:
            for it in items:
                opts = option_set(it["meter"])
                rng.shuffle(opts)
                it["opts"] = opts
                it["ans"] = "ABCD"[opts.index(it["meter"])]
            for _ in range(3000):
                if all(not (items[i]["ans"] == items[i + 1]["ans"] == items[i + 2]["ans"]) for i in range(len(items) - 2)) and len({it["ans"] for it in items}) == 4:
                    break
                for it in items:
                    rng.shuffle(it["opts"])
                    it["ans"] = "ABCD"[it["opts"].index(it["meter"])]
    else:
        meters = ["2/4", "4/4", "3/4", "6/8", "4/4", "6/8"]
        items = []
        for i in range(cnt):
            meter = meters[i]
            for _ in range(500):
                good = [pick_bar(rng, meter) for _k in range(3)]
                if len({tuple(b) for b in good}) < 3:
                    continue
                bad_idx = rng.randrange(3)
                kind = "few" if i % 2 == 0 else "many"
                base = list(good[bad_idx])
                if kind == "few":
                    if len(base) < 2:
                        continue
                    bad = tuple(base[:-1])
                else:
                    bad = tuple(base + (["QD"] if meter == "6/8" else ["Q"]))
                bars = [tuple(b) for b in good]
                bars[bad_idx] = bad
                items.append(dict(meter=meter, bars=bars, bad=bad_idx + 1, dirn=kind))
                break
    return dict(n=n, id=f"W{n}", mode=mode, title=WS_TITLE[n], skill=WS_SKILL[n], how=WS_HOW[n], items=items)


def mixed_lines(rng, items):
    for _ in range(5000):
        l2 = items[:]
        rng.shuffle(l2)
        if all(l2[i]["meter"] != l2[i + 1]["meter"] for i in range(len(l2) - 1)):
            return l2
    return items


def make_all():
    return {n: build_ws(n) for n in range(1, NWS + 1)}


def count_label(start, fam):
    if fam == "68":
        return ["1", "la", "li", "2", "la", "li"][start]
    return str(start // 2 + 1) if start % 2 == 0 else "&"


def count_text(toks, fam):
    return " ".join(count_label(t["start"], fam) for t in toks)


# ------------------------------------------------------------------ drawing
def fx(v):
    return f"{v:.2f}"


def gtext(cp, x, y, S, cls, fill="#000", extra=""):
    return f'<text class="{cls}" x="{fx(x)}" y="{fx(y)}" font-family="Bravura" font-size="{fx(4 * S)}" fill="{fill}"{extra}>&#x{cp:X};</text>'


def ink_cx(cp):
    b = INK[cp]
    return (b[0] + b[2]) / 2


def glyph_at(cp, cx, y, S, cls, fill="#000", extra=""):
    return gtext(cp, cx - ink_cx(cp) * S, y, S, cls, fill, extra)


class Lay:
    """Horizontal layout of one line: time-signature column (optional), then a uniform time grid (one eighth = u points)."""

    def __init__(self, w, S, L, tscol=True, xts=8.0):
        self.w, self.S, self.L = w, S, L
        self.tscol = tscol
        self.xts = xts
        self.x0 = (self.xts + TSCOL * S + 7.0) if tscol else 14.0
        self.x1 = w - 3.5 - 10.0
        self.u = (self.x1 - self.x0) / L

    def x(self, e):
        return self.x0 + e * self.u

    def cx(self, t):
        return self.x(t["start"] + t["dur"] / 2.0)


def staff_lines(w, top, S, x0=3.0, x1=None, cls="sl"):
    x1 = (w - 3.5) if x1 is None else x1
    return [f'<line class="{cls}" x1="{fx(x0)}" y1="{fx(top + k * S)}" x2="{fx(x1)}" y2="{fx(top + k * S)}" stroke="#000" stroke-width="{fx(0.13 * S)}"/>' for k in range(5)]


def vbar(x, top, S, cls="bar", color="#000"):
    return f'<line class="{cls}" x1="{fx(x)}" y1="{fx(top)}" x2="{fx(x)}" y2="{fx(top + 4 * S)}" stroke="{color}" stroke-width="{fx((0.16) * S)}"/>'


def end_bars(xend, top, S):
    return [vbar(xend - 5.4, top, S, "barE"),
            f'<line class="barf" x1="{fx(xend - 1.6)}" y1="{fx(top)}" x2="{fx(xend - 1.6)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="3.2"/>']


def ts_parts(meter):
    a, b = meter.split("/")
    return int(a), int(b)


def ts_svg(meter, lay, top, S, cls="ts", fill="#000"):
    n, d = ts_parts(meter)
    cx = lay.xts + TSCOL * S / 2
    return [glyph_at(DIGIT_CP[n], cx, top + S, S, cls, fill), glyph_at(DIGIT_CP[d], cx, top + 3 * S, S, cls, fill)]


def ts_box(lay, top, S):
    x = lay.xts
    return (f'<rect class="tsbox" x="{fx(x)}" y="{fx(top - 0.6 * S)}" width="{fx(TSCOL * S)}" height="{fx(5.2 * S)}" rx="3" fill="none" '
            f'stroke="#000" stroke-width="1" stroke-dasharray="4 3"/>')


def draw_tokens(toks, lay, top, S, fill="#000", dotfill=None):
    out = []
    y0 = top + 2 * S
    sw = SW * S
    groups = {}
    for t in toks:
        if t["beam"]:
            groups.setdefault(t["beam"], []).append(t)
            continue
        cx = lay.cx(t)
        out.append(glyph_at(NOTE_CP[t["kind"]], cx, y0, S, "gl", fill))
        if t["dot"]:
            out.append(dot_svg(t, cx, top, S, fill))
    for g in groups.values():
        sx = []
        for t in g:
            cx = lay.cx(t)
            left = cx - HEAD_W * S / 2
            out.append(gtext(HEAD_CP, left, y0, S, "gl", fill))
            x = left + sw / 2
            sx.append(x)
            out.append(f'<line class="stem" x1="{fx(x)}" y1="{fx(y0 + 0.168 * S)}" x2="{fx(x)}" y2="{fx(y0 + 3.5 * S)}" stroke="{fill}" stroke-width="{fx(sw)}"/>')
        out.append(f'<rect class="beam" x="{fx(sx[0] - sw / 2)}" y="{fx(y0 + 3.5 * S - BEAM_T * S)}" width="{fx(sx[-1] - sx[0] + sw)}" height="{fx(BEAM_T * S)}" fill="{fill}"/>')
    return out


def head_right(cx, kind, S):
    """Right edge of a note head whose glyph ink is centred on cx."""
    cp = NOTE_CP[kind]
    return cx - ink_cx(cp) * S + INK[cp][2] * S


def dot_svg(t, cx, top, S, fill):
    x = head_right(cx, t["kind"], S) + 0.3 * S
    return gtext(DOT_CP, x, top + 1.5 * S, S, "dot", fill)


def label(text, x, y, size=11, cls="lab", weight=500, anchor="start", fill="#000", ls=".06em"):
    return (f'<text class="{cls}" x="{fx(x)}" y="{fx(y)}" text-anchor="{anchor}" font-family="Oswald" font-weight="{weight}" '
            f'font-size="{fx(size)}" fill="{fill}" letter-spacing="{ls}">{escape(text)}</text>')


def al_line(x1, x2, y, S):
    return f'<line class="al" x1="{fx(x1)}" y1="{fx(y)}" x2="{fx(x2)}" y2="{fx(y)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>'


def svg_open(ws, item, mode, w, h, S, top, L=None, meter=None, fam=None, pxu=PXU_PAGE, extra="", xts=8.0):
    m = f' data-meter="{meter}"' if meter else ""
    ll = f' data-L="{L}"' if L else ""
    ff = f' data-fam="{fam}"' if fam else ""
    return (f'<svg class="rs" data-ws="{ws}" data-item="{item}" data-mode="{mode}" data-s="{S}" data-top="{fx(top)}" data-w="{fx(w)}" data-h="{fx(h)}" '
            f'data-pxu="{pxu:.4f}" data-xts="{xts}"{ll}{m}{ff}{extra} xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fx(w)} {fx(h)}" width="{fx(w)}pt" height="{fx(h)}pt" style="display:block">')


def num_label(num):
    return f'<text class="num" x="2" y="10.5" font-family="Oswald" font-weight="500" font-size="11">{num}</text>'


OPT_S = 4.2
OPT_H = 4 * OPT_S + 12


def line_svg(ws, item, mode, line, w=520.0, S=S_LINE, key=False, numbers=True, ctx=None, pxu=PXU_PAGE, counts=False, hl=False, top=TOP):
    """One exercise line. mode: count | bars | ts | mc | fix | demo.  key=True draws the answer in the accent colour (bars, ts, mc, fix)."""
    meter = line["meter"]
    toks = line_tokens(line)
    L = line_total(line)
    show_ts = mode in ("bars", "fix") or (mode == "count" and meter == "6/8") or (mode == "demo" and not line.get("nots"))
    use_box = mode == "ts"
    xts = 12.0 if hl else 8.0
    lay = Lay(w, S, L, tscol=show_ts or use_box, xts=xts)
    stems_end = top + 5.5 * S
    if mode == "count":
        h = top + 6.4 * S + BOX_H + 4
    elif mode in ("bars", "ts", "demo"):
        h = stems_end + 6 + (15 if counts else 0)
    elif mode == "mc":
        h = stems_end + 6 + 6 + OPT_H + 4
    else:   # fix
        h = stems_end + 12 + 18 + 4
    svg_mode = ("k" + mode) if key else mode
    fam = "simple" if (mode == "count" and meter != "6/8") else None
    meter_attr = meter if (show_ts or (key and (use_box or mode == "mc"))) else None
    out = [svg_open(ws, item, svg_mode, w, h, S, top, L, meter_attr, fam, pxu, xts=xts)]
    if numbers:
        out.append(num_label(item))
    out += staff_lines(w, top, S)
    out.append(vbar(3, top, S, "bar0"))
    out += end_bars(w - 3.5, top, S)
    if show_ts:
        out += ts_svg(meter, lay, top, S, "ts", ACCENT if hl else "#000")
        if hl:
            a = lay.xts - 1.0
            out.append(f'<rect class="hl" x="{fx(a)}" y="{fx(top - 7)}" width="{fx(TSCOL * S + 2.0)}" height="{fx(4 * S + 14)}" rx="6" fill="none" stroke="{ACCENT}" stroke-width="2.4"/>')
    if use_box:
        out.append(ts_box(lay, top, S))
        if key:
            out += ts_svg(meter, lay, top, S, "kts", ACCENT)
    bounds = line_bounds(line)
    for b_ in bounds:
        if mode == "bars":
            if key:
                out.append(vbar(lay.x(b_), top, S, "kbar", ACCENT))
        else:
            out.append(vbar(lay.x(b_), top, S, "bar"))
    out += draw_tokens(toks, lay, top, S)
    if mode == "count":
        for t in toks:
            cx = lay.cx(t)
            out.append(f'<rect class="box" x="{fx(cx - BOX_W / 2)}" y="{fx(top + 6.4 * S)}" width="{BOX_W}" height="{BOX_H}" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>')
        if meter in SIMPLE:
            out.append(label("BEATS", w - 100, 11.5, 10.5))
            out.append(al_line(w - 62, w - 8, 11.5, S))
    if counts:
        fs = 11.5
        edges_ = [0] + line_bounds(line) + [L]
        for t in toks:
            b0_ = max(e for e in edges_ if e <= t["start"])
            out.append(f'<text class="cn" x="{fx(lay.cx(t))}" y="{fx(stems_end + 6 + fs * 0.85 + 2)}" text-anchor="middle" font-family="Oswald" font-weight="700" '
                       f'font-size="{fx(fs)}" fill="{ACCENT}">{escape(count_label(t["start"] - b0_, "68" if meter == "6/8" else "simple"))}</text>')
    if mode == "fix":
        pos = 0
        for bi, cells in enumerate(line["bars"]):
            tt = cells_total(cells)
            cxn = lay.x(pos + tt / 2)
            out.append(f'<text class="bn" x="{fx(cxn)}" y="{fx(top - 5)}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="10">{bi + 1}</text>')
            pos += tt
        yy = stems_end + 12 + 12
        out.append(label("WRONG BAR", 2, yy, 10.5))
        out.append(al_line(70, 100, yy, S))
        for txt, x in (("TOO MANY", 150), ("TOO FEW", 238)):
            out.append(f'<rect class="chip" x="{x}" y="{fx(yy - 12.5)}" width="76" height="17.5" rx="8.5" fill="#fff" stroke="#000" stroke-width="1"/>')
            out.append(label(txt, x + 38, yy, 10.5, "chipt", 500, "middle", ls=".04em"))
        if key:
            out.append(f'<text class="kans" x="78" y="{fx(yy - 1)}" font-family="Oswald" font-weight="700" font-size="12" fill="{ACCENT}">{line["bad"]}</text>')
    if mode == "mc":
        oy = stems_end + 6 + 6
        cw = (w - 4) / 4
        for k, m in enumerate(ctx["opts"]):
            ox = 2 + k * cw
            hit = key and m == meter
            out.append(f'<g class="opt" data-letter="{"ABCD"[k]}">')
            out.append(f'<rect class="optr" x="{fx(ox)}" y="{fx(oy)}" width="{fx(cw - 6)}" height="{fx(OPT_H)}" rx="5" fill="{"#f8e1e9" if hit else "#fff"}" stroke="{ACCENT if hit else "#000"}" stroke-width="{"2" if hit else "1"}"/>')
            out.append(label("ABCD"[k], ox + 8, oy + OPT_H / 2 + 4.5, 13, "ol2", 700, ls="0"))
            cx = ox + 8 + 10 + (cw - 6 - 18) / 2
            n, d = ts_parts(m)
            yt = oy + OPT_H / 2 - 2 * OPT_S
            out.append(glyph_at(DIGIT_CP[n], cx, yt + OPT_S, OPT_S, "ots", ACCENT if hit else "#000"))
            out.append(glyph_at(DIGIT_CP[d], cx, yt + 3 * OPT_S, OPT_S, "ots", ACCENT if hit else "#000"))
            out.append("</g>")
    out.append("</svg>")
    return "".join(out)


def font_css():
    f = os.path.relpath(FONTS, BUILD)
    faces = [("Oswald", 300, "normal", "oswald-latin-300-normal"), ("Oswald", 500, "normal", "oswald-latin-500-normal"),
             ("Oswald", 700, "normal", "oswald-latin-700-normal"),
             ("Source Sans 3", 400, "normal", "source-sans-3-latin-400-normal"),
             ("Source Sans 3", 400, "italic", "source-sans-3-latin-400-italic"),
             ("Source Sans 3", 600, "normal", "source-sans-3-latin-600-normal"),
             ("Source Sans 3", 700, "normal", "source-sans-3-latin-700-normal"),
             ("Bravura", 400, "normal", "bravura")]
    return "".join(f"@font-face{{font-family:'{n}';font-weight:{w};font-style:{s};src:url('{f}/{file}.woff2') format('woff2');}}" for n, w, s, file in faces)


CSS = """
@page { size: 8.5in 11in; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: #fff; color: #000; }
body { font-family: 'Source Sans 3', sans-serif; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.page { width: 8.5in; height: 11in; position: relative; overflow: hidden; page-break-after: always; break-after: page;
        padding: 0.42in 0.5in 0.38in; display: flex; flex-direction: column; }
.page:last-child { page-break-after: auto; break-after: auto; }
.top { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.2pt solid #000; padding-bottom: 6pt; }
.h { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .01em; line-height: 1; }
.top .t { font-size: 20pt; }
.top .t small { display: block; font-family: 'Oswald'; font-weight: 300; text-transform: none; font-size: 12pt; letter-spacing: 0; margin-top: 4pt; }
.tag { text-align: right; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag .lv.ak { background: ACCENT; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 10.5pt; margin-top: 3pt; }
.name { display: flex; gap: 14pt; align-items: flex-end; font-size: 12pt; margin: 8pt 0 4pt; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.3in; }
.name span.sc { flex: 0 0 .5in; }
.how { font-size: 10.5pt; margin: 2pt 0 2pt; line-height: 1.28; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 1; }
.kb { margin-top: 8pt; }
.kb .kt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; border-bottom: 1pt solid #000; padding-bottom: 2pt; margin-bottom: 2pt; display: flex; justify-content: space-between; }
.kb .kt span { font-weight: 300; text-transform: none; font-size: 9.5pt; }
.kg { display: grid; }
.kg.c1 { grid-template-columns: 1fr; }
.kg.c2 { grid-template-columns: repeat(2, 1fr); }
.kg.c3 { grid-template-columns: repeat(3, 1fr); }
.kg.c4 { grid-template-columns: repeat(4, 1fr); }
.kc { height: 21pt; line-height: 1; overflow: hidden; display: flex; align-items: baseline; gap: 4pt; padding: 5pt 3pt; border-bottom: .5pt solid #bbb; white-space: nowrap; }
.kc i { font-style: normal; font-family: 'Oswald'; font-weight: 300; font-size: 8.5pt; width: 12pt; text-align: right; }
.kc b { font-family: 'Oswald'; font-weight: 700; font-size: 12pt; color: ACCENT; }
.kc span { font-family: 'Oswald'; font-weight: 300; font-size: 9pt; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 11pt 0 4pt; letter-spacing: .02em; }
.doc h2 em { font-style: normal; color: ACCENT; }
.doc p, .doc li { font-size: 11pt; line-height: 1.36; margin: 0 0 5pt; }
.doc ul, .doc ol { margin: 0 0 4pt; padding-left: 18pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 8pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 10pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 3.5pt 6pt; text-align: left; vertical-align: top; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; }
.small { font-size: 9pt !important; color: #333; }
.tn p, .tn li { font-size: 10pt; line-height: 1.28; margin-bottom: 3pt; }
.tn td, .tn th { padding: 2pt 5pt; font-size: 9pt; }
.tn h2 { margin: 8pt 0 3pt; }
svg.rs { position: relative; z-index: 2; }
.lines { display: flex; flex-direction: column; gap: 9pt; margin-top: 8pt; }
.g2 { display: grid; grid-template-columns: 260pt 260pt; column-gap: 20pt; row-gap: 9pt; margin-top: 8pt; }
.bank { font-family: 'Oswald'; font-weight: 500; font-size: 10.5pt; text-transform: uppercase; letter-spacing: .06em; margin: 3pt 0 0; }
.kd { display: grid; grid-template-columns: repeat(2, 262pt); gap: 4pt 16pt; margin-top: 3pt; }
.kd svg { margin: 0; }
.ex { border: 1.3pt solid #000; border-radius: 6pt; padding: 6pt 9pt 4pt; margin: 0 0 8pt; }
.ex .et { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12pt; }
.ex .et em { font-style: normal; color: ACCENT; margin-right: 4pt; }
.ex p { font-size: 10pt; line-height: 1.3; margin: 3pt 0 0; }
.ex .cap { font-family: 'Oswald'; font-weight: 500; font-size: 8.5pt; text-transform: uppercase; letter-spacing: .06em; margin: 5pt 0 0; color: #333; }
.qr { display: grid; grid-template-columns: 70pt 1fr; gap: 12pt; align-items: start; border-top: 1pt solid #000; padding: 7pt 0 5pt; }
.qr .big { font-family: 'Oswald'; font-weight: 700; font-size: 30pt; line-height: 1; }
.qr .nm { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13pt; line-height: 1; }
.qr .nm span { font-weight: 300; text-transform: none; font-size: 10.5pt; margin-left: 6pt; }
.qr p { margin: 2pt 0 2pt; font-size: 10pt; line-height: 1.28; }
.qr.last { border-bottom: 1pt solid #000; }
.pcover { padding: 0; }
.pcover .sqwrap { width: 8.5in; height: 8.5in; overflow: hidden; position: relative; }
.pcover .sqwrap .sq { position: absolute; left: 0; top: 0; transform: scale(.816); transform-origin: 0 0; }
.pcover .inside { padding: .32in .6in 0; font-size: 11.5pt; line-height: 1.4; }
.pcover .inside h3 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 0 0 4pt; }
.pcover .inside ul { margin: 0; padding-left: 18pt; columns: 2; column-gap: 24pt; }
.pcover .inside li { margin: 0 0 3pt; break-inside: avoid; }
""".replace("ACCENT", ACCENT)

SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 24px; margin-top: 30px; padding-left: .32em; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: 1; white-space: nowrap; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; white-space: nowrap; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; height: 84px; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .08em; font-size: 38px; line-height: 84px; white-space: nowrap; }
.sq .band em { font-style: normal; color: LIGHT; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; padding: 9px; }
.shot img { display: block; width: 100%; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 25px; text-align: center; margin-top: 18px; }
.lcard { border: 3px solid #000; border-radius: 12px; padding: 8px 14px 6px; background: #fff; width: 452px; }
.lcard .ct { font-family: 'Oswald'; font-weight: 700; font-size: 24px; text-transform: uppercase; line-height: 1.05; margin-bottom: 4px; white-space: nowrap; }
.lcard .ct b { color: ACCENT; }
.lcard svg { display: block; width: 100%; height: auto; }
.cover .blk { position: absolute; left: 40px; top: 66px; width: 920px; height: 540px; background: ACCENT; border-radius: 22px; }
.cover .hero2 { position: absolute; left: 24px; top: 24px; width: 600px; background: #fff; border: 3px solid #000; border-radius: 14px; padding: 12px 16px 10px; }
.cover .hero2 .ch { display: flex; align-items: center; gap: 12px; border-bottom: 3px solid #000; padding-bottom: 7px; margin: 0 0 4px; }
.cover .hero2 svg { display: block; width: 100%; height: auto; }
.cover .hero2 .pill { background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 25px; padding: 3px 12px 4px; border-radius: 6px; white-space: nowrap; }
.cover .hero2 .cht { font-family: 'Oswald'; font-weight: 300; font-size: 27px; white-space: nowrap; }
.cover .rbn { position: absolute; left: 664px; width: 232px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; border-radius: 9px; line-height: 1; white-space: nowrap; }
.cover .mock { position: absolute; left: 640px; top: 252px; width: 196px; transform: rotate(3deg); border: 2px solid #000; box-shadow: 5px 5px 0 #000; background: #fff; }
.cover .mock img { display: block; width: 100%; }
.cover .t1 { position: absolute; top: 622px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 118px; line-height: 1; letter-spacing: .01em; white-space: nowrap; }
.cover .t2 { position: absolute; top: 752px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 56px; line-height: 1; letter-spacing: .01em; white-space: nowrap; }
.cover .row { position: absolute; top: 830px; left: 0; right: 0; margin: 0 auto; width: max-content; display: flex; align-items: center; gap: 22px; }
.cover .lvl { background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 42px; padding: 6px 22px 8px; border-radius: 8px; line-height: 1; white-space: nowrap; letter-spacing: .03em; }
.cover .rt { font-family: 'Oswald'; font-weight: 300; font-size: 33px; white-space: nowrap; }
""".replace("ACCENT", ACCENT).replace("LIGHT", LIGHT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}{SQ_CSS}</style></head><body>{"".join(pages)}</body></html>')


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'*{{box-sizing:border-box}}html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{body}</body></html>')


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"

# page numbers
P_COVER, P_TEACH, P_GUIDE, P_WORKED, P_REF = 1, 2, 3, 4, 5
P_WS0 = 6
P_KEY0 = P_WS0 + NWS          # 16
KEY_GROUPS = [[1, 2, 3], [4, 5, 6], [7, 8], [9, 10]]
NKEY = len(KEY_GROUPS)
P_TERMS = P_KEY0 + NKEY       # 20
TOTAL_PAGES = P_TERMS


def ws_page_no(n):
    return P_WS0 + n - 1


def key_page_of(n):
    for i, grp in enumerate(KEY_GROUPS):
        if n in grp:
            return P_KEY0 + i


def ws_ex(ws, i):
    it = ws["items"][i]
    m = ws["mode"]
    if m == "count":
        return line_svg(ws["id"], i + 1, "count", it, w=COLW, S=S_BOX)
    if m == "mc":
        return line_svg(ws["id"], i + 1, "mc", it, w=COLW, ctx=it)
    return line_svg(ws["id"], i + 1, m, it, ctx=it)


def ws_page(ws, watermark=False):
    n = ws["n"]
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    cells = "".join(ws_ex(ws, i) for i in range(len(ws["items"])))
    cont = f'<div class="g2">{cells}</div>' if ws["mode"] in ("count", "mc") else f'<div class="lines">{cells}</div>'
    return (f'<section class="page">{wm}'
            f'<div class="top"><div class="h t">Time Signatures<small>{n}. {escape(ws["title"])}</small></div>'
            f'<div class="tag"><div class="lv">WORKSHEET {n}</div><div class="ln">{escape(ws["skill"])}</div></div></div>'
            f'<div class="name">Name<span></span>Date<span class="d"></span>Score<span class="sc"></span></div>'
            f'<div class="how"><b style="font-family:Oswald;text-transform:uppercase;color:{ACCENT}">Directions</b> {ws["how"]}</div>'
            f'{cont}'
            f'<div style="flex:1"></div>{foot(COPY, f"Answer key on page {key_page_of(n)} · Page {ws_page_no(n)}")}</section>')


# ------------------------------------------------------------------ answers (from the data; --check recomputes them from the drawn worksheets)
def line_fam(line):
    return "68" if line["meter"] == "6/8" else "simple"


def answer_of(ws, it):
    m = ws["mode"]
    if m == "count":
        toks = line_tokens(it)
        ct = count_text(toks, line_fam(it))
        if it["meter"] == "6/8":
            return ct
        return f"{ct} · {line_total(it) // 2}"
    if m == "ts":
        return it["meter"]
    if m == "mc":
        return it["ans"]
    if m == "fix":
        return f"{it['bad']} · too {it['dirn']}"
    return None


def key_block(ws):
    wid = ws["id"]
    m = ws["mode"]
    html = f'<div class="kb"><div class="kt"><div>Worksheet {ws["n"]}<span> · {escape(ws["title"])}</span></div><span>page {ws_page_no(ws["n"])}</span></div>'
    if m == "bars":
        html += '<div class="kd">' + "".join(line_svg(wid, i + 1, "bars", it, w=262.0, S=3.3, key=True, top=10.0) for i, it in enumerate(ws["items"])) + "</div>"
    else:
        cls = {"count": "c2" if ws["n"] != 3 else "c2", "ts": "c4", "mc": "c4", "fix": "c3"}[m]
        cells = ""
        for i, it in enumerate(ws["items"]):
            a = answer_of(ws, it)
            if m == "count":
                a1, _, a2 = a.partition(" · ")
                inner = f'<b>{escape(a1)}</b>' + (f'<span>{escape(a2)} beat{"s" if a2 != "1" else ""}</span>' if a2 else "")
            else:
                inner = f'<b>{escape(a)}</b>'
            cells += f'<div class="kc" data-ws="{wid}" data-item="{i + 1}" data-ans="{escape(a)}"><i>{i + 1}</i>{inner}</div>'
        html += f'<div class="kg {cls}">{cells}</div>'
    return html + "</div>"


def key_page(i, all_ws):
    blocks = "".join(key_block(all_ws[n]) for n in KEY_GROUPS[i])
    return (f'<section class="page">'
            f'<div class="top"><div class="h t">Answer Key<small>Time Signatures</small></div>'
            f'<div class="tag"><div class="lv ak">ANSWER KEY</div><div class="ln">Numbers match the exercises</div></div></div>'
            f'{blocks}<div style="flex:1"></div>{foot(COPY, f"Answer key · Page {P_KEY0 + i}")}</section>')


# ------------------------------------------------------------------ worked examples, guide, quick reference
EX_COUNT = dict(meter="4/4", bars=[("Q", "E2", "H")])
EX_BARS = dict(meter="3/4", bars=[("E2", "Q", "Q"), ("H", "Q"), ("Q", "Q", "Q")])
EX_TS = dict(meter="6/8", bars=[("EEE", "QD"), ("QD", "EEE")])
EX_FIX = dict(meter="4/4", bars=[("Q", "Q", "H"), ("Q", "E2", "Q", "Q"), ("Q", "H")], bad=3, dirn="few")


def demo(ws, item, line, mode="demo", w=520.0, S=S_LINE, **kw):
    return line_svg(ws, item, mode, line, w=w, S=S, numbers=False, **kw)


def worked_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    ex1 = demo("X1", 1, EX_COUNT, counts=True)
    unb = line_svg("X2", 1, "bars", EX_BARS, numbers=False)
    barred = line_svg("X2", 2, "bars", EX_BARS, numbers=False, key=True)
    ex3 = line_svg("X3", 1, "ts", EX_TS, numbers=False, key=True)
    ex4 = line_svg("X4", 1, "fix", EX_FIX, numbers=False, key=True)
    t1 = bar_tokens(EX_COUNT["bars"][0])
    b3 = [cells_total(b) for b in EX_BARS["bars"]]
    return (f'<section class="page doc">{wm}<div class="rule"><h1>Worked Examples</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'One example of each kind of worksheet, with the thinking written out</div></div>'
            f'<div class="ex"><div class="et"><em>1</em> Count the beats</div>{ex1}'
            f'<p>Say the count where each note starts: the quarter note is <b>1</b>, the two joined eighth notes are <b>2</b> and <b>&amp;</b>, the half note starts on <b>3</b> and lasts through 4. '
            f'Add the values: 1 + 1 + 2 = <b>{line_total(EX_COUNT) // 2} beats</b> in the bar.</p></div>'
            f'<div class="ex"><div class="et"><em>2</em> Add the bar lines</div><div class="cap">Before: no bar lines</div>{unb}<div class="cap">After: a bar line every time the beats reach 3</div>{barred}'
            f'<p>The time signature is 3/4, so every bar holds 3 beats. Eighth notes + quarter + quarter = 1 + 1 + 1 = 3, so the first bar line goes there. '
            f'Half note + quarter note = 2 + 1 = 3: the second bar line. The last bar has 3 quarter notes.</p></div>'
            f'<div class="ex"><div class="et"><em>3</em> Write the time signature</div>{ex3}'
            f'<p>Each bar holds six eighth-note beats. Each bar is a group of three eighth notes joined together plus a dotted quarter note, so it is felt in two groups of three: <b>6/8</b>. '
            f'(A 3/4 bar is three quarter-note beats, counted 1 2 3, with the eighth notes joined in pairs.)</p></div>'
            f'<div class="ex"><div class="et"><em>4</em> Which bar is wrong?</div>{ex4}'
            f'<p>The time signature is 4/4, so each bar needs 4 beats. Bar 1: 1 + 1 + 2 = 4. Bar 2: 1 + 1 + 1 + 1 = 4. Bar 3: 1 + 2 = 3 beats. '
            f'Bar <b>3</b> is wrong: it has <b>too few</b> beats.</p></div>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_WORKED}")}</section>')


def guide_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    g1 = demo("G", 1, dict(meter="3/4", bars=[("E2", "Q", "Q")]), counts=True, w=250.0)
    g2 = demo("G", 2, dict(meter="6/8", bars=[("EEE", "QD")]), counts=True, w=250.0)
    return (f'<section class="page doc tn">{wm}<div class="rule"><h1>Student Guide</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'What a time signature tells you, and how to count, bar and write it</div></div>'
            f'<h2>What the two numbers mean</h2>'
            f'<p>A <b>time signature</b> sits at the start of the music. The <b>top number</b> tells you how many beats are in every bar. '
            f'The <b>bottom number</b> tells you which note gets one beat: 4 means a quarter note, 8 means an eighth note. <b>Bar lines</b> split the music into bars.</p>'
            f'<table><tr><th>Note</th><th>In 2/4, 3/4, 4/4 (quarter note = 1 beat)</th><th>In 6/8 (eighth note = 1 beat)</th></tr>'
            f'<tr><td>Eighth note</td><td>½ beat (two joined = 1 beat)</td><td>1 beat</td></tr>'
            f'<tr><td>Quarter note</td><td>1 beat</td><td>2 beats</td></tr>'
            f'<tr><td>Dotted quarter note</td><td>not used here</td><td>3 beats: a whole group</td></tr>'
            f'<tr><td>Half note</td><td>2 beats</td><td>not used here</td></tr>'
            f'<tr><td>Dotted half note</td><td>3 beats (3/4 bars only)</td><td>not used here</td></tr>'
            f'<tr><td>Whole note</td><td>4 beats (4/4 bars only)</td><td>not used here</td></tr></table>'
            f'<h2>Counting a bar</h2>'
            f'<p>Say the count where each note starts. In 2/4, 3/4 and 4/4 count <b>1 &amp; 2 &amp; 3 &amp; 4 &amp;</b>. In 6/8 count two groups of three: <b>1 la li 2 la li</b>.</p>'
            f'<div style="display:flex;gap:16pt;align-items:flex-start"><div>{g1}<p class="small" style="margin-top:3pt">3/4: counts <b>{count_text(bar_tokens(("E2", "Q", "Q")), "simple")}</b> (3 beats)</p></div>'
            f'<div>{g2}<p class="small" style="margin-top:3pt">6/8: counts <b>{count_text(bar_tokens(("EEE", "QD")), "68")}</b> (two groups of three)</p></div></div>'
            f'<h2>Count, bar, write: three steps</h2><ol>'
            f'<li><b>Count</b> the beats of each note and add them up from the left.</li>'
            f'<li><b>Bar:</b> draw a bar line each time the total reaches the top number. Every bar holds the same number of beats.</li>'
            f'<li><b>Write:</b> the top number is the beats in one bar, the bottom number is the note that gets the beat.</li></ol>'
            f'<h2>3/4 or 6/8?</h2>'
            f'<p>Both bars hold six eighth notes. The rule in this book: a <b>3/4 bar is three quarter-note beats</b>. Notes start on the beats, counted <b>1 2 3</b>, and eighth notes are joined in pairs. '
            f'A <b>6/8 bar is two groups of three eighths</b>, counted <b>1 la li 2 la li</b>. Each group is three eighth notes joined in a beam of three, or one dotted quarter note. '
            f'(On the counting and bar-line sheets a group can also be a quarter note and an eighth note.) Where you choose or write the time signature, 6/8 bars use only beams of three and dotted quarter notes.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_GUIDE}")}</section>')


REF_ROWS = [
    ("2/4", dict(meter="2/4", bars=[("Q", "E2")]), "2 beats in every bar", "Quarter note = 1 beat. Count 1 &amp; 2 &amp;.", True),
    ("3/4", dict(meter="3/4", bars=[("Q", "H")]), "3 beats in every bar", "Quarter note = 1 beat. Count 1 &amp; 2 &amp; 3 &amp;. Eighth notes are joined in pairs.", True),
    ("4/4", dict(meter="4/4", bars=[("Q", "E2", "H")]), "4 beats in every bar", "Quarter note = 1 beat. Count 1 &amp; 2 &amp; 3 &amp; 4 &amp;.", True),
    ("6/8", dict(meter="6/8", bars=[("EEE", "QD")]), "6 eighth-note beats in every bar", "Eighth note = 1 beat. Two groups of three: count 1 la li 2 la li. Eighth notes are joined in threes.", False),
]


def ref_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    rows = ""
    for i, (ts, line, head, txt, simple) in enumerate(REF_ROWS):
        rows += (f'<div class="qr{" last" if i == 3 else ""}"><div class="big">{ts[0]}<br>{ts[2]}</div><div><div class="nm">{ts}<span>{head}</span></div>'
                 f'{demo("R", i + 1, line, counts=True, w=420.0)}<p>{txt}</p></div></div>')
    return (f'<section class="page doc">{wm}<div class="rule"><h1>Quick Reference</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'The four time signatures on one page</div></div>{rows}'
            f'<h2>Check yourself</h2><ul>'
            f'<li>Add up the beats in a bar: does the total match the top number?</li>'
            f'<li>Do all the bars have the same total? If one bar is different, it is the wrong bar.</li>'
            f'<li>Six eighth notes in a bar: is it 3/4 (joined in pairs, counted 1 2 3) or 6/8 (joined in threes, counted in two groups of three)?</li></ul>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_REF}")}</section>')


# ------------------------------------------------------------------ teacher, terms
VALUES_TXT = ("quarter and eighth notes in every time signature; half notes in 2/4, 3/4 and 4/4 (not in 6/8); dotted half notes only in 3/4; whole notes only in 4/4; dotted quarter notes only in 6/8")


def teacher_page():
    rows = "".join(f"<tr><td>{n}</td><td>{escape(WS_TITLE[n])}</td><td>{NITEMS[n]}</td><td>{escape(WS_SKILL[n])}</td><td>{ws_page_no(n)}</td><td>{key_page_of(n)}</td></tr>"
                   for n in range(1, NWS + 1))
    return (f'<section class="page doc tn"><div class="rule"><h1>Teacher Notes</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'{TITLE} · 2/4, 3/4, 4/4 and 6/8 · grades 4–7</div></div>'
            f'<h2>What this is</h2><p>Ten worksheets on one skill: reading the bar and the time signature. Students count the beats in a bar, add the missing bar lines to unbarred rhythms, '
            f'write the time signature for a given rhythm, choose it from the options (three or four), and find the bar that does not add up. '
            f'The time signatures are 2/4, 3/4, 4/4 and 6/8, with 6/8 taught as two groups of three. It follows on from counting rhythms and leads on to reading and counting longer rhythm lines. '
            f'Every bar adds up to its time signature.</p>'
            f'<h2>The ten worksheets</h2>'
            f'<table><tr><th>#</th><th>Worksheet</th><th>Items</th><th>Skill</th><th>Page</th><th>Key</th></tr>{rows}</table>'
            f'<h2>How to use</h2><ul>'
            f'<li><b>Teach it first.</b> Page {P_GUIDE} is a student guide, page {P_WORKED} has one worked example of each kind of worksheet, and page {P_REF} is a one-page quick reference to keep on the desk.</li>'
            f'<li><b>Order.</b> Worksheets 1 to 3 count the beats, 4 to 6 add bar lines, 7 and 8 write the time signature, 9 chooses it and 10 finds the wrong bar. Each sheet fits one class period, a bell ringer or homework.</li>'
            f'<li><b>Check.</b> The answer keys are pages {P_KEY0}–{P_TERMS - 1}. The bar-line keys show the lines drawn in colour.</li>'
            f'<li><b>Say it too.</b> Clap and say the counts: 1 &amp; 2 &amp; (2/4, 3/4, 4/4) and 1 la li 2 la li (6/8).</li></ul>'
            f'<h2>Good to know</h2><ul>'
            f'<li>Note values used: {VALUES_TXT}. There are no rests, ties, sixteenth notes or changes of time signature.</li>'
            f'<li>Every note sits on the middle line of a five-line staff, with no clef, so students focus on rhythm. Eighth notes are joined in pairs in 2/4, 3/4 and 4/4 and in groups of three in 6/8; a single eighth note has a flag.</li>'
            f'<li><b>3/4 or 6/8.</b> 3/4 is three quarter-note beats (eighths joined in pairs); 6/8 is two groups of three eighths (a beam of three or a dotted quarter note). '
            f'Where students write or choose (worksheets 7, 8, 9, cover) every bar fits one time signature under this rule: no eighth + quarter + dotted quarter, no two dotted quarters, and worksheet 9 leaves 3/4 out of its 6/8 questions.</li>'
            f'<li>Counts are written where a note starts. An eighth note on the half-way point of a beat is counted &amp;. In 6/8 the counts are 1 la li 2 la li.</li></ul>'
            f'<p class="small">Supports National Core Arts Standards, Music, Anchor Standard 4 (reading rhythm notation) as a fluency skill. '
            f'No songs, lyrics or copyrighted characters are used.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TEACH}")}</section>')


def terms_page():
    return (f'<section class="page doc"><div class="rule"><h1>Terms of Use</h1>'
            f'<div style="font-family:Oswald;font-weight:300;font-size:13pt">Thank you for your purchase!</div></div>'
            f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use this resource with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Use the pages with your own students when you have a substitute teacher.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. '
            f'Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public website, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. '
            f'If something looks wrong, let me know there and I will fix it.</p>'
            f'<h2>Thank you, and please rate this resource</h2><p>If these worksheets helped your students, please leave a rating on Teachers Pay Teachers: '
            f'you earn TpT credits for feedback, and it helps other teachers find this. Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>Notation, layouts and answer keys: original work, {BRAND} by {STORE}.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TERMS}")}</section>')


# ------------------------------------------------------------------ cover + preview squares
INSIDE = ["10 worksheets: count, bar, write, choose, fix", "2/4, 3/4, 4/4 and 6/8 (6/8 as two groups of three)", "Student guide and quick-reference page",
          "Worked examples for every kind of worksheet", "Teacher notes", "4 answer key pages", "Terms of use and rating page", "US Letter, print and go"]
COVER_L1 = dict(meter="3/4", bars=[("E2", "Q", "Q"), ("H", "Q")])
COVER_L2 = dict(meter="6/8", bars=[("QD", "EEE")], opts=["2/4", "4/4", "6/8"])


def cover_svgs(pxscale):
    """pxscale: output pixels per svg unit for the 568-wide hero drawings (cover is rendered at 2x)."""
    s1 = line_svg("C", 1, "demo", COVER_L1, w=568.0, S=12.0, numbers=False, counts=True, hl=True, pxu=pxscale, top=22.0)
    s2 = line_svg("C", 2, "mc", COVER_L2, w=568.0, S=12.0, numbers=False, key=True, ctx=COVER_L2, pxu=pxscale, top=22.0)
    return s1, s2


def cover_body(mock_src):
    s1, s2 = cover_svgs(2 * 600 / 600.0)
    return (f'<div class="sq cover"><div class="store chk" style="position:absolute;top:26px;left:0;right:0;margin:0 auto;width:max-content">{BRAND}</div>'
            f'<div class="blk chk" data-edge="1"><div class="hero2 chk">'
            f'<div class="ch"><span class="pill">3/4</span><span class="cht">count the beats in each bar</span></div>{s1}'
            f'<div class="ch" style="margin-top:6px"><span class="pill">?</span><span class="cht">choose the time signature</span></div>{s2}</div>'
            f'<div class="rbn" style="top:34px;background:#000;color:#fff;font-size:50px;padding:11px 0 13px">NO PREP</div>'
            f'<div class="rbn" style="top:112px;background:#fff;color:#000;font-size:31px;padding:11px 0 12px">ANSWER KEYS</div>'
            f'<div class="mock"><img src="{mock_src}"></div></div>'
            f'<div class="t1 chk">TIME SIGNATURE</div><div class="t2 chk">COUNT · BAR LINES · WRITE IT</div>'
            f'<div class="row chk"><span class="lvl">GRADES 4–7</span><span class="rt">2/4 · 3/4 · 4/4 · 6/8</span></div>'
            f'<div class="band chk" data-edge="1">{NWS} WORKSHEETS <em>·</em> {TOTAL_PAGES} PAGES <em>·</em> ANSWER KEYS</div></div>')


def cover_page(mock_src):
    inside = "".join(f"<li>{x}</li>" for x in INSIDE)
    return (f'<section class="page pcover"><div class="sqwrap">{cover_body(mock_src)}</div>'
            f'<div class="inside"><h3>Inside · {TOTAL_PAGES} pages</h3><ul>{inside}</ul></div></section>')


def shot(src, width, label=""):
    lab = f'<div class="lbl chk">{label}</div>' if label else ""
    return f'<div style="width:{width}px"><div class="shot chk"><img src="{src}"></div>{lab}</div>'


def preview_square_1(img):
    labs = ["1 · Count the beats", "5 · Add bar lines", "8 · Write it"]
    shots = "".join(shot(img[i], 284, labs[i]) for i in range(3))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:24px">Count, bar and write</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:10px">Real student pages from the {NWS} worksheets</div>'
        f'<div style="display:flex;gap:38px;margin-top:30px">{shots}</div>'
        f'<div class="chk" style="margin-top:34px;font-family:Oswald;font-weight:300;font-size:26px;white-space:nowrap;text-align:center;line-height:1.3">'
        f'2/4 · 3/4 · 4/4 · 6/8<br>Every bar adds up to its time signature</div>'
        f'<div class="band chk" data-edge="1">{NWS} worksheets <em>·</em> {TOTAL_PAGES} pages <em>·</em> grades 4–7</div></div>')


def preview_square_2(img):
    pair = "".join(shot(img[i], 400, lab) for i, lab in ((0, "Worked examples"), (1, "Quick reference")))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:24px">Teach it, then practise it</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:10px">Worked examples and a one-page quick reference</div>'
        f'<div style="display:flex;gap:56px;margin-top:30px">{pair}</div>'
        f'<div class="band chk" data-edge="1">Guide <em>·</em> worked examples <em>·</em> answer keys</div></div>')


def sample_svg(all_ws, n, pxu):
    ws = all_ws[n]
    it = ws["items"][0]
    if ws["mode"] == "count":
        return line_svg(ws["id"], 1, "count", it, w=COLW, S=S_BOX, numbers=False, pxu=pxu).replace('style="display:block"', 'style="display:block;width:290px;margin:0 auto"')
    if ws["mode"] == "mc":
        return line_svg(ws["id"], 1, "mc", it, w=COLW, numbers=False, ctx=it, pxu=pxu).replace('style="display:block"', 'style="display:block;width:290px;margin:0 auto"')
    return line_svg(ws["id"], 1, ws["mode"], it, numbers=False, ctx=it, pxu=pxu)


def preview_square_3(all_ws):
    cards = []
    for n in range(1, NWS + 1):
        w = COLW if all_ws[n]["mode"] in ("count", "mc") else 520.0
        pxu = 2 * (290 if all_ws[n]["mode"] in ("count", "mc") else (452 - 28 - 6)) / w
        cards.append(f'<div class="lcard chk"><div class="ct"><b>{n}</b> · {escape(WS_SHORT[n])}</div>{sample_svg(all_ws, n, pxu)}</div>')
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:62px;margin-top:16px">Ten worksheets</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:10px">One exercise from each page</div>'
        f'<div style="display:grid;grid-template-columns:452px 452px;gap:14px 20px;margin-top:16px;justify-content:center">{"".join(cards)}</div>'
        f'<div class="band chk" data-edge="1">Count <em>·</em> bar <em>·</em> write <em>·</em> choose <em>·</em> fix</div></div>')


# ------------------------------------------------------------------ pages + listing files
def full_pages(all_ws):
    pages = [cover_page("mock.png"), teacher_page(), guide_page(), worked_page(), ref_page()]
    pages += [ws_page(all_ws[n]) for n in range(1, NWS + 1)]
    pages += [key_page(i, all_ws) for i in range(NKEY)]
    pages.append(terms_page())
    return pages


PREVIEW_PICKS = [("worked", 0), ("w", 1), ("w", 5), ("w", 8)]


def preview_pages(all_ws):
    return [worked_page(True) if k == "worked" else ws_page(all_ws[n], True) for k, n in PREVIEW_PICKS]


PAGE_LIST = [
    ("Cover", 1),
    ("Teacher notes with a worksheet guide", 1),
    ("Student guide: what the numbers mean, counting, 3/4 or 6/8", 1),
    ("Worked examples (count, bar lines, time signature, wrong bar)", 1),
    ("Quick-reference page: 2/4, 3/4, 4/4 and 6/8", 1),
    ("Worksheets 1–10 (count the beats, add bar lines, write the time signature, choose, find the wrong bar)", NWS),
    ("Answer keys (bar-line keys show the lines drawn)", NKEY),
    ("Terms of use, credits and rating page", 1),
]
assert sum(n for _, n in PAGE_LIST) == TOTAL_PAGES
TOTAL_ITEMS = sum(NITEMS.values())


def upload_md():
    included = "\n".join(f"• {lab} ({n} page{'s' if n != 1 else ''})" for lab, n in PAGE_LIST)
    ladder = "\n".join(f"{n}. {WS_TITLE[n]}" for n in range(1, NWS + 1))
    return f"""# UPLOAD: {TITLE} (TpT 174)

These fields follow the order of TpT's "Add a resource" form. Evergreen item: list any time. Follow-on to rhythm counting (the live rhythm counting and rhythm reading worksheets).

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL_PAGES} pages, US Letter.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages (worked examples, worksheet 1, worksheet 5, worksheet 8; no answer key page).

## 1. Title

```
{UPLOAD_TITLE}
```

## 2. Description

```
Students can read the notes but not the bar? These time signature worksheets teach them to count the beats in a bar, add the missing bar lines, and write the time signature in 2/4, 3/4, 4/4 and 6/8 (6/8 as two groups of three). {NWS} print-and-go worksheets with {TOTAL_ITEMS} exercises, a student guide, worked examples, a quick-reference page, teacher notes and answer keys. Every bar adds up to its time signature.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
{included}

THE {NWS} WORKSHEETS
{ladder}

HOW IT WORKS
Teach the numbers with the student guide and the worked examples, hand out a worksheet, and check with the answer key. Each page has a name and date line and is built for one class period, a bell ringer, homework or a sub plan. The pages build in order: count the beats, add bar lines, write the time signature, choose it, then find the bar that does not add up.

GOOD TO KNOW
• Time signatures 2/4, 3/4, 4/4 and 6/8. In 6/8 students count 1 la li 2 la li; in the others 1 &amp; 2 &amp;.
• Note values: {VALUES_TXT}. No rests, ties or sixteenth notes.
• Rhythms sit on one line of a five-line staff, so the focus stays on counting and bars, not pitch. Print in black and white.
• No songs, lyrics or copyrighted characters.

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this resource. Follow the Hudson Beat store for new music resources every week.
```

## 3. Grades

4, 5, 6, 7

## 4. Subjects

- Music
- Instrumental Music

## 5. Resource type (tags)

- Worksheets
- Printables
- Independent Work Packet
- Homework

## 6. Price

${PRICE} (evergreen)

## 7. Page list (must total the PDF: {TOTAL_PAGES} pages)

{included}
""".replace("&amp;", "&")


def tpt_json():
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": ["4th-grade", "5th-grade", "6th-grade", "7th-grade"],
        "subjects": ["Music", "Instrumental Music"],
        "tags": ["Worksheets", "Printables", "Independent Work Packet", "Homework"],
        "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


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


def build():
    os.makedirs(BUILD, exist_ok=True)
    all_ws = make_all()
    full = write("resource.html", html_doc(full_pages(all_ws), TITLE))
    prev = write("preview.html", html_doc(preview_pages(all_ws), "Preview"))
    # the cover embeds build/mock.png (a raster of worksheet page 5), so never reuse a stale one:
    # drop it, render the PDF once, re-raster the mock with the current accent, then render the final PDF.
    for stale in ("mock.png", "refpage.png", "pv1.png", "pv2.png", "pv3.png", "pv4.png"):
        if os.path.exists(os.path.join(BUILD, stale)):
            os.remove(os.path.join(BUILD, stale))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}])
    subprocess.run(["pdftoppm", "-png", "-r", "220", "-f", str(ws_page_no(5)), "-l", str(ws_page_no(5)), "-singlefile", PDF, os.path.join(BUILD, "mock")], check=True)
    render([{"html": full, "pdf": PDF}])
    for i in range(1, 5):
        subprocess.run(["pdftoppm", "-png", "-r", "150", "-f", str(i), "-l", str(i), "-singlefile", PREVIEW_PDF, os.path.join(BUILD, f"pv{i}")], check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "150", "-f", str(P_REF), "-l", str(P_REF), "-singlefile", PDF, os.path.join(BUILD, "refpage")], check=True)
    sq = [write("cover.html", sq_doc(cover_body("mock.png"))), write("p1.html", preview_square_1(["pv2.png", "pv3.png", "pv4.png"])),
          write("p2.html", preview_square_2(["pv1.png", "refpage.png"])), write("p3.html", preview_square_3(all_ws))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(), f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json ({TOTAL_PAGES} pages)")


# ================================================================== checks
LAYOUT_JS = r"""
const { chromium } = require('playwright'); const url = require('url');
(async () => { const f = process.argv[2]; const b = await chromium.launch();
 const p = await (await b.newContext({viewport:{width:900,height:1200}})).newPage();
 await p.goto(url.pathToFileURL(f).href, {waitUntil:'load'}); await p.evaluate(() => document.fonts.ready);
 const out = await p.evaluate(() => { const res = []; const pages = [...document.querySelectorAll('.page')];
  pages.forEach((pg, i) => { const r = pg.getBoundingClientRect(); let worstB = 0, worstR = 0, worstL = 99999, worstT = 99999;
   pg.querySelectorAll('*').forEach(e => { if (e.closest('.wm') || e.closest('.sqwrap')) return; if (e.closest('svg') && !e.matches('svg')) return;
     const q = e.getBoundingClientRect(); if (!q.width || !q.height) return;
     worstB = Math.max(worstB, q.bottom - r.top); worstR = Math.max(worstR, q.right - r.left); worstL = Math.min(worstL, q.left - r.left); worstT = Math.min(worstT, q.top - r.top); });
   const foot = pg.querySelector('.foot'); const fb = foot ? foot.getBoundingClientRect().bottom - r.top : 0;
   const kids = [...pg.children].filter(e => !e.classList.contains('wm') && !e.classList.contains('foot') && e.getAttribute('style') !== 'flex:1');
   const lastB = kids.length ? Math.max(...kids.map(e => e.getBoundingClientRect().bottom - r.top)) : 0;
   const ft = foot ? foot.getBoundingClientRect().top - r.top : 0;
   res.push({i: i + 1, h: r.height, w: r.width, worstB, worstR, worstL, worstT, fb, sh: pg.scrollHeight, ch: pg.clientHeight, sw: pg.scrollWidth, cw: pg.clientWidth, cover: pg.classList.contains('pcover'), gap: ft - lastB}); });
  return res; });
 console.log(JSON.stringify(out)); await b.close(); })();
"""

MEASURE_JS = r"""
const { chromium } = require('playwright'); const url = require('url');
(async () => { const files = JSON.parse(process.argv[2]); const b = await chromium.launch(); const out = [];
 for (const f of files) { const p = await (await b.newContext({viewport:{width:1000,height:1000}})).newPage();
  await p.goto(url.pathToFileURL(f).href, {waitUntil:'load'}); await p.evaluate(() => document.fonts.ready);
  out.push(await p.evaluate(() => { const band = document.querySelector('.band').getBoundingClientRect().top;
   const R = e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; };
   const chk = [...document.querySelectorAll('.chk')].map(e => ({ r: R(e), edge: e.dataset.edge === '1', cls: e.className, txt: (e.textContent || '').trim().slice(0, 24),
      fs: parseFloat(getComputedStyle(e).fontSize), own: [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()),
      anc: [...document.querySelectorAll('.chk')].findIndex(a => a !== e && a.contains(e)) }));
   const shots = [...document.querySelectorAll('.shot')].map(s => { const sr = s.getBoundingClientRect(); const im = s.querySelector('img'); const ir = im.getBoundingClientRect();
      return { sr: [sr.left, sr.top, sr.right, sr.bottom], ir: [ir.left, ir.top, ir.right, ir.bottom], nat: im.naturalHeight / im.naturalWidth, w: im.clientWidth, h: im.clientHeight }; });
   const svgs = [...document.querySelectorAll('.hero2 svg, .lcard svg')].map(s => { const sr = s.getBoundingClientRect(); const par = s.parentElement.getBoundingClientRect();
      return { r: [sr.left, sr.top, sr.right, sr.bottom], p: [par.left, par.top, par.right, par.bottom], w: parseFloat(s.dataset.w), pxu: parseFloat(s.dataset.pxu) }; });
   const mk = document.querySelector('.mock'); const mock = mk ? R(mk) : null;
   const rbn = [...document.querySelectorAll('.rbn')].map(e => ({ r: R(e), fs: parseFloat(getComputedStyle(e).fontSize), txt: e.textContent, sw: e.scrollWidth, cw: e.clientWidth }));
   const blk = document.querySelector('.blk') ? R(document.querySelector('.blk')) : null;
   const hero = document.querySelector('.hero2') ? R(document.querySelector('.hero2')) : null;
   return { band, chk, shots, svgs, mock, rbn, blk, hero, wm: document.querySelectorAll('.swm,.wm').length }; })); }
 console.log(JSON.stringify(out)); await b.close(); })();
"""


def verify_pages_layout():
    errs = []
    path = os.path.join(BUILD, "resource.html")
    if not os.path.exists(path):
        return ["build/resource.html missing"]
    js = write("layout.js", LAYOUT_JS)
    r = subprocess.run(["node", js, path], capture_output=True, text=True, env=node_env())
    if r.returncode:
        return [f"layout measure failed: {r.stderr[-300:]}"]
    for m in json.loads(r.stdout):
        n = m["i"]
        if m["sh"] > m["ch"] + 1 or m["sw"] > m["cw"] + 1:
            errs.append(f"page {n}: content overflows the page ({m['sh']} > {m['ch']})")
        if m["cover"]:
            continue
        lim = 0.30 * 96
        if m["worstB"] > m["h"] - lim or m["fb"] > m["h"] - 0.34 * 96:
            errs.append(f"page {n}: content comes within 0.3in of the bottom edge")
        if m["worstR"] > m["w"] - lim or m["worstL"] < lim or m["worstT"] < lim:
            errs.append(f"page {n}: content comes within 0.3in of a side or the top edge")
        if m["gap"] < 4:
            errs.append(f"page {n}: content touches the footer (gap {m['gap']:.0f}px)")
    return errs


def overlap(a, b, pad=0.0):
    return not (a[2] + pad <= b[0] or b[2] + pad <= a[0] or a[3] + pad <= b[1] or b[3] + pad <= a[1])


def verify_squares():
    errs = []
    names = ("cover.html", "p1.html", "p2.html", "p3.html")
    files = [os.path.join(BUILD, n) for n in names]
    if not all(os.path.exists(f) for f in files):
        return ["build/*.html missing: run gen.py first"]
    js = write("measure.js", MEASURE_JS)
    r = subprocess.run(["node", js, json.dumps(files)], capture_output=True, text=True, env=node_env())
    if r.returncode:
        return [f"measure failed: {r.stderr[-300:]}"]
    for f, m in zip(files, json.loads(r.stdout)):
        nm = os.path.basename(f)
        band = m["band"]
        chk = m["chk"]
        for c in chk:
            L, T, Rr, B = c["r"]
            if c["edge"]:
                continue
            if L < 24 or Rr > 976 or T < 12:
                errs.append(f"{nm}: '{c['txt']}' is within 24px of the frame edge")
            if B > band - 10:
                errs.append(f"{nm}: '{c['txt']}' reaches y={B:.0f}, too close to the footer band at y={band:.0f}")
            if c["own"] and c["fs"] < 22:
                errs.append(f"{nm}: text '{c['txt']}' is {c['fs']:.0f}px (min 22px at 1000px)")
        for i in range(len(chk)):
            for j in range(i + 1, len(chk)):
                a, b = chk[i], chk[j]
                if a["edge"] or b["edge"]:
                    continue
                ra, rb = a["r"], b["r"]
                contains = (ra[0] <= rb[0] and ra[1] <= rb[1] and ra[2] >= rb[2] and ra[3] >= rb[3]) or \
                           (rb[0] <= ra[0] and rb[1] <= ra[1] and rb[2] >= ra[2] and rb[3] >= ra[3])
                if contains:
                    continue
                if overlap(ra, rb, 8):
                    errs.append(f"{nm}: '{a['txt']}' and '{b['txt']}' overlap or sit closer than 8px")
        for c in chk:
            if c["anc"] >= 0 and not chk[c["anc"]]["edge"]:
                p = chk[c["anc"]]["r"]
                r_ = c["r"]
                pad = min(r_[0] - p[0], r_[1] - p[1], p[2] - r_[2], p[3] - r_[3])
                if pad < 14:
                    errs.append(f"{nm}: '{c['txt']}' sits only {pad:.0f}px inside its panel (min 14)")
        for s in m["shots"]:
            sr, ir = s["sr"], s["ir"]
            pad = min(ir[0] - sr[0], ir[1] - sr[1], sr[2] - ir[2], sr[3] - ir[3])
            if pad < 8:
                errs.append(f"{nm}: page shot has only {pad:.0f}px margin inside its frame (min 8)")
            if abs(s["h"] / s["w"] - s["nat"]) > 0.01:
                errs.append(f"{nm}: page shot is cropped or stretched")
            if sr[3] + 8 > band - 6:
                errs.append(f"{nm}: page shot (with shadow) reaches y={sr[3] + 8:.0f}, behind the band at {band:.0f}")
        for s in m["svgs"]:
            r_, p = s["r"], s["p"]
            if r_[0] < p[0] + 12 or r_[2] > p[2] - 12:
                errs.append(f"{nm}: a notation drawing is closer than 12px to its card edge or wider than it")
            want = 2 * (r_[2] - r_[0]) / s["w"]
            if abs(want - s["pxu"]) > 0.02 * want:
                errs.append(f"{nm}: drawing scale {want:.3f} px/unit differs from its declared data-pxu {s['pxu']:.3f} (clearance check would be wrong)")
        if m["wm"]:
            errs.append(f"{nm}: extra watermark layer on top of the (already watermarked) page shots")
        if nm == "cover.html":
            blk, hero, mock = m["blk"], m["hero"], m["mock"]
            if not (hero[0] - blk[0] >= 14 and hero[1] - blk[1] >= 14 and blk[3] - hero[3] >= 14):
                errs.append("cover: hero panel is closer than 14px to the colour block edge")
            if mock[2] > blk[2] - 14 or mock[3] > blk[3] - 10 or mock[1] < blk[1] + 10:
                errs.append(f"cover: page mockup too close to the block edge ({mock})")
            for rb in m["rbn"]:
                if rb["sw"] > rb["cw"] + 1 or rb["r"][2] > blk[2] - 14:
                    errs.append(f"cover: callout '{rb['txt']}' clipped or too close to the block edge")
                if rb["fs"] < 30:
                    errs.append(f"cover: callout '{rb['txt']}' text too small")
                if overlap(rb["r"], mock, 6) or overlap(rb["r"], hero, 6):
                    errs.append(f"cover: callout '{rb['txt']}' overlaps the mockup or the hero panel")
            if mock[0] < hero[2] - 60:
                errs.append("cover: page mockup covers too much of the hero panel")
    return errs


def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(line.split()[0], line.split()[-5]) for line in out]


def load_json(name):
    return json.load(open(os.path.join(TPT, name)))


NSV = "{http://www.w3.org/2000/svg}"
RX_RS = re.compile(r'<svg class="rs".*?</svg>', re.S)


def fl(a, k, d=None):
    return float(a[k]) if k in a else d


def walk(el, grp=""):
    for ch in el:
        tag = ch.tag.replace(NSV, "")
        g = ch.attrib.get("class", "") if tag == "g" else grp
        yield tag, ch, grp
        if tag == "g":
            yield from walk(ch, f"{g}:{ch.attrib.get('data-letter', '')}")


def ink_box(cp, x, y, S):
    b = INK[cp]
    return (x + b[0] * S, y - b[3] * S, x + b[2] * S, y - b[1] * S)


def text_box(a, txt):
    """Upper-bound box of an Oswald text (0.55 em per character)."""
    size = fl(a, "font-size")
    w = len(txt) * size * 0.55
    x = fl(a, "x")
    anc = a.get("text-anchor", "start")
    x0 = x - w / 2 if anc == "middle" else (x - w if anc == "end" else x)
    y = fl(a, "y")
    return (x0, y - size * 0.8, x0 + w, y + size * 0.2)


def union(boxes):
    return (min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes))


def hgap(a, b):
    """Horizontal gap between two boxes (negative if they overlap in x)."""
    return max(a[0] - b[2], b[0] - a[2])


def box_gap(a, b):
    """Euclidean-ish gap: max of the axis gaps (negative when overlapping)."""
    return max(a[0] - b[2], b[0] - a[2], a[1] - b[3], b[1] - a[3])


def kind_fam(meter, A):
    return "68" if meter == "6/8" else "simple"


def analyze(block):
    """Parse one rendered exercise svg; everything is recomputed from the drawn geometry. Returns (info, errors)."""
    errs = []
    root = ET.fromstring(block)
    A = root.attrib
    ws, item, mode = A["data-ws"], int(A["data-item"]), A["data-mode"]
    S, W, H, top0 = float(A["data-s"]), float(A["data-w"]), float(A["data-h"]), float(A["data-top"])
    pxu = float(A["data-pxu"])
    xts = float(A.get("data-xts", 8.0))
    gmin = GAP_PX / pxu
    L = int(A["data-L"]) if "data-L" in A else None
    tag = f"{ws}.{item} ({mode})"
    info = dict(ws=ws, item=item, mode=mode, tag=tag, S=S, W=W, H=H)
    sl, gl, ts, kts, dots, stems, beams, al, texts, vbars, boxes, tsbox, chips, hls = [], [], [], [], [], [], [], [], [], [], [], [], [], []
    cn, bn, kans, opts = [], [], [], {}

    def pad_check(box, what, pad=1.2):
        if box[0] < pad or box[1] < pad or box[2] > W - pad or box[3] > H - pad:
            errs.append(f"{tag}: {what} within {pad}pt of the drawing edge or outside it ({box[0]:.1f},{box[1]:.1f},{box[2]:.1f},{box[3]:.1f} in {W:.0f}x{H:.0f})")

    for t, e, grp in walk(root):
        a = e.attrib
        c = a.get("class", "")
        if t == "line":
            x1, y1, x2, y2 = fl(a, "x1"), fl(a, "y1"), fl(a, "x2"), fl(a, "y2")
            sw = fl(a, "stroke-width", 1.0)
            pad_check((min(x1, x2) - sw / 2, min(y1, y2) - sw / 2, max(x1, x2) + sw / 2, max(y1, y2) + sw / 2), f"line {c}", 0.5)
            if c == "sl":
                sl.append((y1, x1, x2))
            elif c == "stem":
                stems.append((x1, y1, y2, sw))
            elif c in ("bar", "bar0", "barE", "barf", "kbar"):
                vbars.append(dict(cls=c, x=x1, y1=y1, y2=y2, sw=sw, box=(x1 - sw / 2, y1, x1 + sw / 2, y2), color=a.get("stroke")))
            elif c == "al":
                al.append((x1, x2, y1))
        elif t == "rect":
            x, y, w, h = fl(a, "x"), fl(a, "y"), fl(a, "width"), fl(a, "height")
            sw = fl(a, "stroke-width", 0.0)
            pad_check((x - sw / 2, y - sw / 2, x + w + sw / 2, y + h + sw / 2), f"rect {c}", 0.5)
            r4 = (x, y, x + w, y + h)
            if c == "box":
                boxes.append(r4)
            elif c == "tsbox":
                tsbox.append(r4)
            elif c == "beam":
                beams.append(r4)
            elif c == "chip":
                chips.append(r4)
            elif c == "hl":
                hls.append((x - sw / 2, y - sw / 2, x + w + sw / 2, y + h + sw / 2, sw))
            elif c == "optr":
                opts.setdefault(grp, {})["rect"] = r4
        elif t == "text":
            txt = e.text or ""
            x, y, size = fl(a, "x"), fl(a, "y"), fl(a, "font-size")
            if a.get("font-family") == "Bravura":
                cp = ord(txt)
                if cp not in INK:
                    errs.append(f"{tag}: unknown glyph U+{cp:04X}")
                    continue
                if abs(size - 4 * S) > 0.02 and c != "ots":
                    errs.append(f"{tag}: glyph size {size} is not 4 staff spaces")
                Sg = OPT_S if c == "ots" else S
                box = ink_box(cp, x, y, Sg)
                pad_check(box, f"glyph U+{cp:04X}", 1.2)
                d = dict(cp=cp, x=x, y=y, box=box, cx=(box[0] + box[2]) / 2, cls=c, grp=grp, fill=a.get("fill"))
                if c == "ts":
                    ts.append(d)
                elif c == "kts":
                    kts.append(d)
                elif c == "dot":
                    dots.append(d)
                elif c == "ots":
                    opts.setdefault(grp, {}).setdefault("ts", []).append(d)
                else:
                    gl.append(d)
            else:
                tb = text_box(a, txt)
                pad_check(tb, f"text '{txt}'", 0.5)
                d = dict(cls=c, txt=txt, x=x, y=y, size=size, box=tb)
                if c == "cn":
                    cn.append(d)
                elif c == "bn":
                    bn.append(d)
                elif c == "kans":
                    kans.append(d)
                elif c == "ol2":
                    opts.setdefault(grp, {})["lab"] = d
                else:
                    texts.append(d)
    info.update(texts=texts, cn=cn, kans=kans, opts=opts, boxes=boxes, al=al, chips=chips)
    if len(sl) != 5:
        return info, errs + [f"{tag}: {len(sl)} staff lines"]
    ys = sorted(y for y, _, _ in sl)
    if any(abs(ys[i + 1] - ys[i] - S) > 0.02 for i in range(4)):
        errs.append(f"{tag}: staff line spacing is not {S}")
    top = ys[0]
    if abs(top - top0) > 0.02:
        errs.append(f"{tag}: data-top {top0} differs from the drawn staff {top}")
    for _, x1, x2 in sl:
        if abs(x1 - 3.0) > 0.02 or abs(x2 - (W - 3.5)) > 0.02:
            errs.append(f"{tag}: staff line extent {x1}-{x2}")
    for v in vbars:
        if abs(v["y1"] - top) > 0.02 or abs(v["y2"] - (top + 4 * S)) > 0.02:
            errs.append(f"{tag}: barline does not span the staff")
    b0 = [v for v in vbars if v["cls"] == "bar0"]
    bE = [v for v in vbars if v["cls"] == "barE"]
    bF = [v for v in vbars if v["cls"] == "barf"]
    if len(b0) != 1 or len(bE) != 1 or len(bF) != 1:
        errs.append(f"{tag}: opening/closing bar lines ({len(b0)},{len(bE)},{len(bF)})")
    # ---- time signature (printed, or the answer drawn in the box)
    meter = None
    drawn_ts = None
    for grpd, name in ((ts, "ts"), (kts, "kts")):
        if not grpd:
            continue
        nums = [d for d in grpd if abs(d["y"] - (top + S)) < 0.02]
        dens = [d for d in grpd if abs(d["y"] - (top + 3 * S)) < 0.02]
        if len(nums) != 1 or len(dens) != 1 or len(grpd) != 2:
            errs.append(f"{tag}: {name} glyphs misplaced")
            continue
        nn, dn = nums[0]["cp"] - 0xE080, dens[0]["cp"] - 0xE080
        m = f"{nn}/{dn}"
        if m not in METERS:
            errs.append(f"{tag}: time signature {m}")
        if abs(nums[0]["cx"] - dens[0]["cx"]) > 0.9 * S * 0.15 + 0.3:
            errs.append(f"{tag}: time signature digits not aligned")
        if name == "ts":
            meter = m
        drawn_ts = m if name == "kts" else drawn_ts
    info["meter"] = meter
    info["answer_ts"] = drawn_ts
    info["has_ts_box"] = bool(tsbox)
    if kts and not tsbox:
        errs.append(f"{tag}: answer numerals drawn with no box")
    if tsbox:
        tb = tsbox[0]
        for d in kts:
            if d["box"][0] < tb[0] + 2 or d["box"][2] > tb[2] - 2 or d["box"][1] < tb[1] + 2 or d["box"][3] > tb[3] - 2:
                errs.append(f"{tag}: answer numeral not inside the time-signature box with padding")
        if ts:
            errs.append(f"{tag}: printed time signature on a write-it line (answer given away or doubled)")
    if "data-meter" in A and (meter or drawn_ts) and A["data-meter"] != (meter or drawn_ts):
        errs.append(f"{tag}: data-meter {A['data-meter']} but the drawn time signature is {meter or drawn_ts}")
    for hb in hls:
        if not ts:
            errs.append(f"{tag}: highlight box without a time signature")
            continue
        tb_ = union([d["box"] for d in ts])
        inner = (hb[0] + hb[4], hb[1] + hb[4], hb[2] - hb[4], hb[3] - hb[4])
        for nm_, g_ in (("left", tb_[0] - inner[0]), ("right", inner[2] - tb_[2]), ("top", tb_[1] - inner[1]), ("bottom", inner[3] - tb_[3])):
            if g_ < gmin:
                errs.append(f"{tag}: highlight box is {g_ * pxu:.1f}px from the numerals on the {nm_} (min {GAP_PX:.0f}px)")
        for v in vbars:
            if v["cls"] == "bar0" and hgap(hb[:4], v["box"]) < gmin:
                errs.append(f"{tag}: highlight box is {hgap(hb[:4], v['box']) * pxu:.1f}px from the opening bar line")
    # ---- tokens
    heads = sorted([d for d in gl if d["cp"] == HEAD_CP], key=lambda d: d["x"])
    sw = SW * S
    if L is None:
        errs.append(f"{tag}: no data-L")
        return info, errs
    tscol = bool(ts or tsbox)
    x0 = (xts + TSCOL * S + 7.0) if tscol else 14.0
    x1 = W - 3.5 - 10.0
    u = (x1 - x0) / L
    # beam groups: stems -> heads; each beam covers its stems
    groups = []
    used = set()
    for bm in sorted(beams):
        stx = [s for s in stems if bm[0] - 0.02 <= s[0] - 0 and s[0] <= bm[2] + 0.02]
        stx.sort()
        hs = []
        for s in stx:
            h_ = [h for h in heads if abs(h["x"] + sw / 2 - s[0]) < 0.02]
            if len(h_) != 1:
                errs.append(f"{tag}: stem at x={s[0]:.1f} has no single head")
                continue
            hs.append(h_[0])
            if abs(s[1] - (top + 2 * S + 0.168 * S)) > 0.02 or abs(s[2] - (top + 5.5 * S)) > 0.02 or abs(s[3] - sw) > 0.02:
                errs.append(f"{tag}: stem geometry at x={s[0]:.1f}")
            used.add(id(s))
        if len(hs) not in (2, 3):
            errs.append(f"{tag}: beam joins {len(hs)} heads")
        if abs(bm[3] - (top + 5.5 * S)) > 0.02 or abs((bm[3] - bm[1]) - BEAM_T * S) > 0.02:
            errs.append(f"{tag}: beam geometry")
        groups.append(hs)
    if len(used) != len(stems):
        errs.append(f"{tag}: a stem belongs to no beam")
    if sum(len(g) for g in groups) != len(heads):
        errs.append(f"{tag}: a note head is not under any beam")
    toks = []
    gid = 0
    for d in gl:
        cp = d["cp"]
        if cp == HEAD_CP:
            continue
        if cp not in CP_NOTE:
            errs.append(f"{tag}: unexpected glyph U+{cp:04X}")
            continue
        if abs(d["y"] - (top + 2 * S)) > 0.02:
            errs.append(f"{tag}: {CP_NOTE[cp]} note not on the middle line")
        toks.append(dict(kind=CP_NOTE[cp], cx=d["cx"], box=d["box"], beam=None, glyph=d))
    for hs in groups:
        gid += 1
        for h in hs:
            if abs(h["y"] - (top + 2 * S)) > 0.02:
                errs.append(f"{tag}: beamed head not on the middle line")
            toks.append(dict(kind="eighth", cx=h["cx"], box=h["box"], beam=gid, glyph=h))
    toks.sort(key=lambda t: t["cx"])
    # dots
    for t in toks:
        t["dot"] = 0
        t["dotbox"] = None
    for dt in dots:
        cand = [t for t in toks if t["beam"] is None and 0 < dt["box"][0] - head_right(t["cx"], t["kind"], S) < 0.9 * S]
        if len(cand) != 1:
            errs.append(f"{tag}: dot at x={dt['x']:.1f} belongs to {len(cand)} notes")
            continue
        t = cand[0]
        t["dot"] += 1
        t["dotbox"] = dt["box"]
        if abs(dt["y"] - (top + 1.5 * S)) > 0.02:
            errs.append(f"{tag}: dot not in the space above the middle line")
        if t["kind"] not in ("quarter", "half"):
            errs.append(f"{tag}: dotted {t['kind']} note is not used")
    for t in toks:
        if t["dot"] > 1:
            errs.append(f"{tag}: a note has {t['dot']} dots")
        base = DURS[(t["kind"], 0)]
        t["dur"] = base + base // 2 if t["dot"] else base
        st = (t["cx"] - x0) / u - t["dur"] / 2
        t["start"] = round(st)
        if abs(st - t["start"]) > 0.03:
            errs.append(f"{tag}: {t['kind']} note is not on the time grid (start {st:.2f})")
    toks.sort(key=lambda t: t["start"])
    # tile [0, L] exactly
    pos = 0
    for t in toks:
        if t["start"] != pos:
            errs.append(f"{tag}: notes leave a hole or overlap at eighth {pos} (next starts at {t['start']})")
            break
        pos = t["start"] + t["dur"]
    else:
        if pos != L:
            errs.append(f"{tag}: notes add up to {pos} eighths but the line is {L}")
    # internal bar lines -> boundaries
    bounds = []
    for v in vbars:
        if v["cls"] in ("bar", "kbar"):
            e = (v["x"] - x0) / u
            if abs(e - round(e)) > 0.03:
                errs.append(f"{tag}: bar line at x={v['x']:.1f} is not on the time grid")
            bounds.append((round(e), v["cls"]))
    bounds.sort()
    kb = [b for b, c in bounds if c == "kbar"]
    pb = [b for b, c in bounds if c == "bar"]
    if kb and pb:
        errs.append(f"{tag}: both printed and key bar lines")
    cuts = sorted(set(kb + pb))
    for b in cuts:
        if any(t["start"] < b < t["start"] + t["dur"] for t in toks):
            errs.append(f"{tag}: bar line at {b} cuts through a note")
    if len(cuts) != len(kb + pb):
        errs.append(f"{tag}: two bar lines at the same place")
    edges = [0] + cuts + [L]
    bar_sums = [edges[i + 1] - edges[i] for i in range(len(edges) - 1)]
    info.update(toks=toks, groups=groups, cuts=cuts, kbars=kb, pbars=pb, bar_sums=bar_sums, L=L, x0=x0, u=u, top=top)
    # ---- beaming convention (the family is the drawn time signature; with none drawn, any family whose convention the drawing follows)
    beam_by_tok = {}
    for t in toks:
        if t["beam"]:
            beam_by_tok.setdefault(t["beam"], []).append(t)

    def conv(fam_):
        out_ = []
        for g_, ts_ in beam_by_tok.items():
            ts_.sort(key=lambda t: t["start"])
            if any(ts_[i + 1]["start"] != ts_[i]["start"] + 1 for i in range(len(ts_) - 1)):
                out_.append("beamed notes are not consecutive eighths")
            st_ = ts_[0]["start"]
            if fam_ == "68":
                if len(ts_) != 3 or st_ % 3:
                    out_.append("6/8 beam must join a group of three starting on a group")
            elif len(ts_) != 2 or st_ % 2:
                out_.append("beam must join a pair starting on a beat")
        for i in range(len(toks) - 1):
            a_, b_ = toks[i], toks[i + 1]
            if a_["kind"] == b_["kind"] == "eighth" and a_["start"] + 1 == b_["start"]:
                span = 3 if fam_ == "68" else 2
                same = a_["start"] // span == b_["start"] // span
                if same != (a_["beam"] is not None and a_["beam"] == b_["beam"]):
                    out_.append(f"eighth notes at {a_['start']} and {b_['start']} are {'not ' if same else ''}beamed but should {'' if same else 'not '}be")
        if fam_ == "simple" and not simple_valid(toks):
            out_.append("notes are not positioned as a simple-meter rhythm")
        return out_

    famd = ("68" if meter == "6/8" else "simple") if meter else A.get("data-fam")
    if famd:
        for e_ in conv(famd):
            errs.append(f"{tag}: {e_}")
    else:
        c1, c2 = conv("simple"), conv("68")
        if c1 and c2:
            errs.append(f"{tag}: the drawing follows neither the 2/4-3/4-4/4 nor the 6/8 beaming convention ({c1[0]}; {c2[0]})")
    # ---- bar sums against the time signature
    info["bar_total_expected"] = METERS.get(meter) if meter else None
    if meter:
        want = METERS[meter]
        if mode == "bars":
            if L % want:
                errs.append(f"{tag}: the line is {L} eighths, not a whole number of {meter} bars")
        elif mode in ("fix", "kfix"):
            info["wrong_bars"] = [i + 1 for i, s_ in enumerate(bar_sums) if s_ != want]
        else:
            if any(s_ != want for s_ in bar_sums):
                errs.append(f"{tag}: bars add up to {bar_sums} eighths but {meter} needs {want} in every bar")
            if meter == "6/8":
                for i in range(len(edges) - 1):
                    loc = [dict(t, start=t["start"] - edges[i]) for t in toks if edges[i] <= t["start"] < edges[i + 1]]
                    if not c68_valid(loc):
                        errs.append(f"{tag}: a note crosses the middle of a 6/8 bar")
    elif mode not in ("bars",) and len(set(bar_sums)) > 1:
        errs.append(f"{tag}: bars of different lengths {bar_sums}")
    # ---- clearances: every musical symbol against bar lines, numerals, boxes, neighbours
    for t in toks:
        t["ubox"] = union([t["box"]] + ([t["dotbox"]] if t["dotbox"] else []))
    groupbox = {}
    for t in toks:
        if t["beam"]:
            groupbox.setdefault(t["beam"], []).append(t)
    sym = []
    for t in toks:
        if t["beam"]:
            continue
        sym.append((f"{t['kind']} at {t['start']}", t["ubox"]))
    for g, ts_ in groupbox.items():
        hb = [t["box"] for t in ts_]
        sb = [(s[0] - s[3] / 2, s[1], s[0] + s[3] / 2, s[2]) for s in stems if any(abs(s[0] - (t["box"][0] + sw / 2)) < 0.02 for t in ts_)]
        bb = [b for b in beams if any(abs(b[0] - (ts_[0]["box"][0])) < 0.5 + sw for _ in [0])]
        sym.append((f"beamed group at {ts_[0]['start']}", union(hb + sb + [b for b in beams if ts_[0]["box"][0] - 0.5 <= b[0] <= ts_[0]["box"][0] + sw + 0.5])))
    ts_boxes = [("time signature", union([d["box"] for d in ts]))] if ts else []
    if tsbox:
        ts_boxes.append(("time-signature box", tsbox[0]))
    for hb in hls:
        ts_boxes.append(("highlight box", hb[:4]))
    for nm, bx in sym:
        for v in vbars:
            gap = hgap(bx, v["box"])
            if bx[3] > v["y1"] and bx[1] < v["y2"] and gap < gmin:
                errs.append(f"{tag}: {nm} is {gap * pxu:.1f}px from a {v['cls']} line (min {GAP_PX:.0f}px at output size)")
        for tn, tbx in ts_boxes:
            gap = box_gap(bx, tbx)
            if gap < gmin:
                errs.append(f"{tag}: {nm} is {gap * pxu:.1f}px from the {tn} (min {GAP_PX:.0f}px)")
        for b in boxes:
            gap = box_gap(bx, b)
            if gap < gmin:
                errs.append(f"{tag}: {nm} is {gap * pxu:.1f}px from a count box")
    for i in range(len(sym) - 1):
        gap = box_gap(sym[i][1], sym[i + 1][1])
        if gap < gmin:
            errs.append(f"{tag}: {sym[i][0]} and {sym[i + 1][0]} are {gap * pxu:.1f}px apart (min {GAP_PX:.0f}px)")
    for tn, tbx in ts_boxes:
        for v in vbars:
            if v["cls"] == "bar0":
                continue
            gap = hgap(tbx, v["box"])
            if gap < gmin:
                errs.append(f"{tag}: {tn} is {gap * pxu:.1f}px from a bar line")
        bz = [d["box"] for d in kts]
        if bz and tn == "time signature":
            pass
    # ---- count boxes
    if boxes:
        bt = sorted(b[0] + (b[2] - b[0]) / 2 for b in boxes)
        want = sorted(t["cx"] for t in toks)
        if len(bt) != len(want) or any(abs(a_ - b_) > 0.02 for a_, b_ in zip(bt, want)):
            errs.append(f"{tag}: count boxes are not centred under the notes")
        for b in boxes:
            if b[1] < top + 5.5 * S:
                errs.append(f"{tag}: a count box starts inside the stems")
    info["boxes_n"] = len(boxes)
    # ---- count texts (answer / demos)
    if cn:
        famx = "68" if meter == "6/8" else "simple"
        got = sorted((c["x"], c["txt"]) for c in cn)
        want_ = sorted((t["cx"], count_label(t["start"] - max(e for e in edges if e <= t["start"]), famx)) for t in toks)
        if len(got) != len(want_) or any(abs(g[0] - w_[0]) > 0.02 or g[1] != w_[1] for g, w_ in zip(got, want_)):
            errs.append(f"{tag}: drawn counts {[g[1] for g in got]} differ from the counts of the drawn notes {[w_[1] for w_ in want_]}")
    # ---- multiple choice
    if opts:
        info["options"] = {}
        for k, o in opts.items():
            letter = k.split(":")[-1]
            tsd = o.get("ts", [])
            if len(tsd) != 2:
                errs.append(f"{tag}: option {letter} has {len(tsd)} numerals")
                continue
            tsd.sort(key=lambda d: d["y"])
            m2 = f"{tsd[0]['cp'] - 0xE080}/{tsd[1]['cp'] - 0xE080}"
            info["options"][letter] = m2
            rc = o["rect"]
            for d in tsd:
                bx = d["box"]
                if bx[0] < rc[0] + 3 or bx[2] > rc[2] - 3 or bx[1] < rc[1] + 3 or bx[3] > rc[3] - 3:
                    errs.append(f"{tag}: option {letter} numeral is not inside its box with padding")
            lb = o.get("lab")
            if not lb or lb["txt"] != letter:
                errs.append(f"{tag}: option label mismatch")
            elif lb["box"][2] > min(d["box"][0] for d in tsd) - 3 or lb["box"][0] < rc[0] + 3:
                errs.append(f"{tag}: option label touches the numerals or the box")
        if len(info["options"]) not in (3, 4) or not set(info["options"].values()) <= set(METERS):
            errs.append(f"{tag}: options {info['options']} are not three or four of the four time signatures")
    # ---- chips and text inside boxes
    for ch in chips:
        inside = [t for t in texts if t["cls"] == "chipt" and ch[0] < t["x"] < ch[2]]
        if len(inside) != 1:
            errs.append(f"{tag}: chip without exactly one label")
            continue
        tb = inside[0]["box"]
        if tb[0] < ch[0] + 4 or tb[2] > ch[2] - 4 or tb[1] < ch[1] + 1.5 or tb[3] > ch[3]:
            errs.append(f"{tag}: chip text '{inside[0]['txt']}' not inside its chip with padding")
    # bar number labels (fix)
    if bn:
        want_c = [(edges[i] + edges[i + 1]) / 2 for i in range(len(edges) - 1)]
        got_c = sorted((c["x"] - x0) / u for c in bn)
        if len(bn) != len(want_c) or any(abs(a_ - b_) > 0.05 for a_, b_ in zip(got_c, want_c)) or [c["txt"] for c in sorted(bn, key=lambda c: c["x"])] != [str(i + 1) for i in range(len(want_c))]:
            errs.append(f"{tag}: bar numbers are not centred over bars 1..n")
        for c in bn:
            for t in toks:
                if box_gap(c["box"], t["ubox"]) < gmin:
                    errs.append(f"{tag}: bar number touches a note")
                    break
    for c in cn:
        for t in toks:
            if box_gap(c["box"], t["ubox"]) < gmin:
                errs.append(f"{tag}: count '{c['txt']}' is too close to a note")
                break
    # label text vs everything drawn on staff
    for tx in texts:
        if tx["cls"] in ("lab",):
            for t in toks:
                if box_gap(tx["box"], t["ubox"]) < 0:
                    errs.append(f"{tag}: label '{tx['txt']}' overlaps a note")
                    break
    # ---- answer line / chip geometry fine; the write-it / choose-it questions must have exactly one answer under the convention
    if mode in ("ts", "kts", "mc", "kmc") and "cuts" in info:
        errs += identify_errs(info)
    return info, errs


def drawn_bars_toks(info):
    """Notes of each DRAWN bar (between the drawn bar lines), with starts relative to the bar."""
    edges = [0] + info["cuts"] + [info["L"]]
    return [[dict(t, start=t["start"] - edges[i]) for t in info["toks"] if edges[i] <= t["start"] < edges[i + 1]] for i in range(len(edges) - 1)]


def identify_errs(info):
    """Every drawn write-it / choose-it question: under the stated 3/4 and 6/8 convention exactly ONE time signature fits the drawn bars;
    in a choose-it question exactly ONE offered option fits, and 3/4 is not offered when the answer is 6/8."""
    errs = []
    tag = info["tag"]
    fits = fit_meters(drawn_bars_toks(info))
    if len(fits) != 1:
        errs.append(f"{tag}: {len(fits)} time signatures fit the drawn bars under the 3/4 / 6/8 convention {fits} (need exactly one)")
        return errs
    info["fits"] = fits
    if info.get("options"):
        offered = list(info["options"].values())
        n_fit = sum(1 for m in offered if m in fits)
        if n_fit != 1:
            errs.append(f"{tag}: {n_fit} offered options fit the drawn bars (need exactly one)")
        if fits[0] == "6/8" and "3/4" in offered:
            errs.append(f"{tag}: the answer is 6/8 but 3/4 is offered as a competing option")
        if len(offered) != len(set(offered)) or sorted(info["options"]) != list("ABCD")[:len(offered)]:
            errs.append(f"{tag}: option letters / duplicates")
    return errs


def key_cells(html):
    return re.findall(r'<div class="kc" data-ws="(W\d+)" data-item="(\d+)" data-ans="([^"]*)">', html)


def verify_html():
    errs = []
    path = os.path.join(BUILD, "resource.html")
    if not os.path.exists(path):
        return ["build/resource.html missing: run gen.py first"], 0, 0, {}
    html = open(path).read().replace("&amp;", "&")
    html_x = open(path).read()
    blocks = RX_RS.findall(html_x)
    infos = {}
    for b in blocks:
        info, e = analyze(b)
        errs += e
        infos[(info["ws"], info["item"], info["mode"])] = info
    all_ws = make_all()
    # worksheet svgs: count and content
    drawn_counts = {}
    for n, ws in all_ws.items():
        wid = ws["id"]
        mode = ws["mode"]
        its = [(k, v) for k, v in infos.items() if k[0] == wid and k[2] == mode]
        if len(its) != len(ws["items"]):
            errs.append(f"{wid}: {len(its)} drawn exercises, data has {len(ws['items'])}")
        drawn_counts[n] = len(its)
        for i, it in enumerate(ws["items"]):
            info = infos.get((wid, i + 1, mode))
            if not info:
                errs.append(f"{wid}.{i + 1}: exercise not drawn")
                continue
            tt = [(t["kind"], t["dot"], t["start"]) for t in info.get("toks", [])]
            mt = [(t["kind"], t["dot"], t["start"]) for t in line_tokens(it)]
            if tt != mt:
                errs.append(f"{wid}.{i + 1}: drawn notes differ from the data")
            # ---- expected answer, recomputed from the DRAWN worksheet
            ans = expected_answer(info, ws, it)
            info["expected"] = ans
    # key checks
    for i in range(NKEY):
        pass
    key_html = html
    kcs = key_cells(key_html)
    kmap = {(w, int(i)): a for w, i, a in kcs}
    for n, ws in all_ws.items():
        wid = ws["id"]
        if ws["mode"] == "bars":
            for i, it in enumerate(ws["items"]):
                kinf = infos.get((wid, i + 1, "kbars"))
                winf = infos.get((wid, i + 1, "bars"))
                if not kinf or not winf:
                    errs.append(f"{wid}.{i + 1}: bar-line key or worksheet missing")
                    continue
                if [(t["kind"], t["dot"], t["start"]) for t in kinf["toks"]] != [(t["kind"], t["dot"], t["start"]) for t in winf["toks"]]:
                    errs.append(f"{wid}.{i + 1}: key notes differ from the worksheet notes")
                if kinf["kbars"] != winf["expected"]:
                    errs.append(f"{wid}.{i + 1}: key draws bar lines at {kinf['kbars']} but the worksheet needs {winf['expected']}")
                if winf["cuts"] or winf["pbars"]:
                    errs.append(f"{wid}.{i + 1}: worksheet already has internal bar lines")
                if any(s_ != METERS[winf["meter"]] for s_ in kinf["bar_sums"]):
                    errs.append(f"{wid}.{i + 1}: key bars do not add up")
        else:
            if len([1 for (w, _) in kmap if w == wid]) != len(ws["items"]):
                errs.append(f"{wid}: key has {len([1 for (w, _) in kmap if w == wid])} answers for {len(ws['items'])} items")
            for i, it in enumerate(ws["items"]):
                winf = infos.get((wid, i + 1, ws["mode"]))
                got = kmap.get((wid, i + 1))
                want = winf["expected"] if winf else None
                if got != want:
                    errs.append(f"{wid}.{i + 1}: key says '{got}' but the drawn worksheet gives '{want}'")
                if ws["mode"] == "mc":
                    if got != it["ans"]:
                        errs.append(f"{wid}.{i + 1}: key letter differs from the data")
    # worked examples: the drawn answers agree with the text beside them
    ex3 = infos.get(("X3", 1, "kts"))
    if not ex3 or ex3["answer_ts"] != expected_ts(ex3) or ex3["answer_ts"] != "6/8":
        errs.append("worked example 3: drawn answer differs from the recomputed time signature (text says 6/8)")
    ex4 = infos.get(("X4", 1, "kfix"))
    if not ex4 or ex4["wrong_bars"] != [3] or ex4["bar_sums"] != [8, 8, 6]:
        errs.append("worked example 4: drawn bars differ from the text (bars 4, 4 and 3 beats; bar 3 wrong)")
    ex1 = infos.get(("X1", 1, "demo"))
    if not ex1 or [(t["kind"], t["dur"]) for t in ex1["toks"]] != [("quarter", 2), ("eighth", 1), ("eighth", 1), ("half", 4)] or ex1["meter"] != "4/4":
        errs.append("worked example 1: drawn notes differ from the text (quarter, two eighths, half in 4/4)")
    ex2 = infos.get(("X2", 2, "kbars"))
    ex2u = infos.get(("X2", 1, "bars"))
    if not ex2 or not ex2u or ex2["kbars"] != [6, 12] or ex2["L"] != 18 or list(range(METERS[ex2u["meter"]], ex2u["L"], METERS[ex2u["meter"]])) != [6, 12]:
        errs.append("worked example 2: key bar lines differ from the text (after 3 beats and after 6 beats)")
    return errs, len(blocks), len(kcs), dict(infos=infos, drawn_counts=drawn_counts, all_ws=all_ws)


def expected_ts(info):
    """Time signature of a drawn write-it / choose line, recomputed from its drawn bars under the convention
    (3/4: quarter-beat units; 6/8: two groups of three). None unless exactly one of the four fits."""
    sums = set(info["bar_sums"])
    if len(sums) != 1:
        return None
    fits = fit_meters(drawn_bars_toks(info))
    return fits[0] if len(fits) == 1 else None


def expected_answer(info, ws, it):
    """The answer to a worksheet exercise, computed from the DRAWN notes, bar lines and time signature."""
    m = ws["mode"]
    toks = info["toks"]
    if m == "count":
        fam = "68" if info["meter"] == "6/8" else "simple"
        ct = count_text(toks, fam)
        if info["meter"] == "6/8":
            return ct
        total = sum(t["dur"] for t in toks)
        return f"{ct} · {total // 2}"
    if m == "bars":
        L = info["L"]
        per = METERS[info["meter"]]
        return list(range(per, L, per))
    if m == "ts":
        r = expected_ts(info)
        if r is None:
            info["err_ts"] = True
        return r
    if m == "mc":
        r = expected_ts(info)
        if r is None:
            return None
        for letter, mm in info["options"].items():
            if mm == r:
                return letter
        return None
    if m == "fix":
        wrong = info["wrong_bars"]
        if len(wrong) != 1:
            return None
        s_ = info["bar_sums"][wrong[0] - 1]
        return f"{wrong[0]} · too {'many' if s_ > METERS[info['meter']] else 'few'}"
    return None


def verify_other_svgs(files):
    """Analyse every drawn svg on the cover, previews and pages that is not in resource.html's exercises."""
    errs = []
    n = 0
    for f in files:
        p = os.path.join(BUILD, f)
        if not os.path.exists(p):
            errs.append(f"build/{f} missing")
            continue
        for b in RX_RS.findall(open(p).read()):
            info, e = analyze(b)
            errs += e
            n += 1
    return errs, n


def verify_cover_drawings():
    errs = []
    p = os.path.join(BUILD, "cover.html")
    blocks = RX_RS.findall(open(p).read())
    infos = [analyze(b) for b in blocks]
    if len(infos) != 2:
        return [f"cover: expected 2 drawings, found {len(infos)}"]
    i1, i2 = infos[0][0], infos[1][0]
    if i1["meter"] != "3/4" or i1["bar_sums"] != [6, 6]:
        errs.append("cover: hero 1 is not two bars of 3/4")
    if i2["options"] and "6/8" not in i2["options"].values():
        errs.append("cover: hero 2 lacks the 6/8 option")
    if expected_ts(i2) != "6/8":
        errs.append(f"cover: the highlighted answer on the choose-it line is not what the drawn bars give ({expected_ts(i2)})")
    hl = [m for m in re.findall(r'class="optr"[^>]*stroke="([^"]+)"', blocks[1])]
    if hl.count(ACCENT) != 1:
        errs.append("cover: exactly one option must be highlighted")
    return errs


def verify_preview_html():
    errs = []
    p = os.path.join(BUILD, "preview.html")
    if not os.path.exists(p):
        return ["build/preview.html missing"]
    html = open(p).read()
    if html.count('class="wm"') != 4:
        errs.append("preview.html: expected 4 watermarks")
    if "svg.rs { position: relative; z-index: 2;" not in html:
        errs.append("preview.html: notation is not layered above the watermark")
    if re.search(r"\.wm \{[^}]*z-index: ([2-9])", html):
        errs.append("preview.html: watermark is above the answer zones")
    if 'class="kc"' in html or 'class="kg"' in html or "ANSWER KEY" in html.upper().replace("ANSWER KEY ON PAGE", ""):
        errs.append("preview.html: contains an answer key")
    return errs


def values_text_from_drawn(seen):
    """The note-values sentence that is literally true of the drawn notes (used to test VALUES_TXT)."""
    def where(ms):
        ms = [m for m in METER_ORDER if m in ms]
        if len(ms) == len(METER_ORDER):
            return "in every time signature"
        if len(ms) == 1:
            return f"only in {ms[0]}"
        out = f"in {', '.join(ms[:-1])} and {ms[-1]}"
        return out + " (not in " + ", ".join(m for m in METER_ORDER if m not in ms) + ")"
    parts = []
    q, e = seen.get(("quarter", 0), set()), seen.get(("eighth", 0), set())
    parts.append(f"quarter and eighth notes {where(q)}" if q == e else f"quarter notes {where(q)}; eighth notes {where(e)}")
    for key, nm in ((("half", 0), "half notes"), (("half", 1), "dotted half notes"), (("whole", 0), "whole notes"), (("quarter", 1), "dotted quarter notes")):
        parts.append(f"{nm} {where(seen.get(key, set()))}")
    return "; ".join(parts)


def verify_claims(ctx):
    """Every claim in the teacher notes, UPLOAD.md, tpt.json and the pages is checked against the drawn pages."""
    errs = []
    infos = ctx["infos"]
    all_ws = ctx["all_ws"]
    drawn_n = {n: len([1 for k in infos if k[0] == f"W{n}" and k[2] == MODE[n]]) for n in range(1, NWS + 1)}
    for n in range(1, NWS + 1):
        if drawn_n[n] != NITEMS[n]:
            errs.append(f"claim: worksheet {n} says {NITEMS[n]} items but {drawn_n[n]} are drawn")
    if TOTAL_ITEMS != sum(drawn_n.values()):
        errs.append("claim: total exercise count")
    # note values per time signature, recomputed from the DRAWN notes of the worksheets (each line's time signature is the drawn one,
    # or the one its drawn bars give when the worksheet asks the student to write it)
    seen = {}
    for k, info in infos.items():
        if not (re.fullmatch(r"W\d+", k[0]) and k[2] in ("count", "bars", "ts", "mc", "fix")):
            continue
        if info["meter"]:
            meter = info["meter"]
        elif info["mode"] in ("ts", "mc"):
            meter = expected_ts(info)
        else:       # beats worksheets 1 and 2 print no time signature: the meter is the one the bar total gives
            meter = {4: "2/4", 6: "3/4", 8: "4/4"}.get(info["bar_sums"][0])
        for t in info["toks"]:
            seen.setdefault((t["kind"], t["dot"]), set()).add(meter)
    claims = {("quarter", 0): set(METER_ORDER), ("eighth", 0): set(METER_ORDER), ("half", 0): {"2/4", "3/4", "4/4"},
              ("half", 1): {"3/4"}, ("whole", 0): {"4/4"}, ("quarter", 1): {"6/8"}}
    for key, ms in seen.items():
        if key not in claims:
            errs.append(f"claim: note value {key} appears but the notes do not list it")
        elif not ms <= claims[key]:
            errs.append(f"claim: {key} appears in {sorted(ms)}, claim allows {sorted(claims[key])}")
    for key, ms in claims.items():
        got = seen.get(key, set())
        if key in (("quarter", 0), ("eighth", 0), ("half", 1), ("whole", 0), ("quarter", 1)) and got != ms:
            errs.append(f"claim: {key} should appear in exactly {sorted(ms)}, appears in {sorted(got)}")
        if key == ("half", 0) and got != ms:
            errs.append(f"claim: half notes should appear in 2/4, 3/4 and 4/4, appear in {sorted(got)}")
    want_txt = values_text_from_drawn(seen)
    if VALUES_TXT != want_txt:
        errs.append(f"claim: note-values sentence is not literally true of the drawn notes: have '{VALUES_TXT}', drawn notes give '{want_txt}'")
    up_txt = open(os.path.join(HERE, "UPLOAD.md")).read() if os.path.exists(os.path.join(HERE, "UPLOAD.md")) else ""
    if up_txt and f"Note values: {want_txt}." not in up_txt:
        errs.append("claim: UPLOAD.md note-values line does not match the drawn notes")
    html = open(os.path.join(BUILD, "resource.html")).read()
    cps = {int(x, 16) for x in re.findall(r"&#x([0-9A-F]{4});", html)}
    if not cps <= set(INK):
        errs.append(f"claim: unexpected glyphs on pages {sorted(hex(c) for c in cps - set(INK))} (no rests, ties or sixteenth notes are drawn)")
    # meters per worksheet
    want_ms = {4: {"2/4", "3/4"}, 5: {"4/4"}, 6: {"6/8", "3/4"}, 7: {"2/4", "3/4", "4/4"}, 8: set(METER_ORDER), 9: set(METER_ORDER), 10: set(METER_ORDER), 3: {"6/8"}}
    for n, ms in want_ms.items():
        got = {it["meter"] for it in all_ws[n]["items"]}
        if got != ms:
            errs.append(f"worksheet {n} meters {sorted(got)}, expected {sorted(ms)}")
    # worksheets 7, 8, 9: exactly one defensible time signature, recomputed from the DRAWN bars
    for n in (7, 8, 9):
        for i in range(NITEMS[n]):
            inf = infos[(f"W{n}", i + 1, MODE[n])]
            r = expected_ts(inf)
            if r is None:
                errs.append(f"W{n}.{i + 1}: no single time signature fits the drawn bars (ambiguous)")
                continue
            if r != all_ws[n]["items"][i]["meter"]:
                errs.append(f"W{n}.{i + 1}: drawn bars give {r} but the data says {all_ws[n]['items'][i]['meter']}")
            fits = fit_meters(drawn_bars_toks(inf))
            if fits != [r]:
                errs.append(f"W{n}.{i + 1}: under the 3/4 / 6/8 convention {fits} fit the drawn bars, so '{r}' is not the only answer")
    # choose worksheet: three or four options (no 3/4 beside a 6/8 answer), exactly one fits, letters vary
    for i in range(NITEMS[9]):
        inf = infos[("W9", i + 1, "mc")]
        fit_letters = [l for l, m in inf["options"].items() if m == expected_ts(inf)]
        if len(fit_letters) != 1:
            errs.append(f"W9.{i + 1}: {len(fit_letters)} options fit")
    letters = [it["ans"] for it in all_ws[9]["items"]]
    if len(set(letters)) < 4:
        errs.append(f"W9 answer letters {letters}")
    # fix worksheet: exactly one wrong bar per line
    for i in range(NITEMS[10]):
        inf = infos[("W10", i + 1, "fix")]
        if len(inf["wrong_bars"]) != 1 or len(inf["bar_sums"]) != 3:
            errs.append(f"W10.{i + 1}: wrong bars {inf['wrong_bars']}")
    for n, ws in all_ws.items():
        sigs = [(it["meter"], tuple(map(tuple, it["bars"]))) for it in ws["items"]]
        if len(set(sigs)) != len(sigs):
            errs.append(f"worksheet {n} repeats an exercise")
    return errs


def verify_files():
    errs = []
    from pypdf import PdfReader
    from PIL import Image
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON]:
        if not os.path.exists(p):
            errs.append(f"missing {os.path.relpath(p, TPT)}")
    if errs:
        return errs
    for path, want_pages in ((PDF, TOTAL_PAGES), (PREVIEW_PDF, 4)):
        rd = PdfReader(path)
        if len(rd.pages) != want_pages:
            errs.append(f"{os.path.basename(path)}: {len(rd.pages)} pages, expected {want_pages}")
        for i, pg in enumerate(rd.pages):
            wd, ht = float(pg.mediabox.width), float(pg.mediabox.height)
            if abs(wd - 612) > 1 or abs(ht - 792) > 1:
                errs.append(f"{os.path.basename(path)} p{i + 1}: {wd:.0f}x{ht:.0f}pt, not US Letter")
        fonts = pdf_fonts(path)
        for name, emb in fonts:
            if emb != "yes":
                errs.append(f"{os.path.basename(path)}: font {name} not embedded")
        names = " ".join(n for n, _ in fonts).lower().replace(" ", "")
        for fam in ("bravura", "oswald", "sourcesans3"):
            if fam not in names:
                errs.append(f"{os.path.basename(path)}: {fam} not found in PDF fonts")
        for name, _ in fonts:
            if any(x in name.lower() for x in ("dejavu", "liberation", "noto", "free")):
                errs.append(f"{os.path.basename(path)}: fallback font {name} used")
    rd = PdfReader(PDF)
    texts = [(pg.extract_text() or "") for pg in rd.pages]
    for i, raw in enumerate(texts):
        t = raw.upper().replace("\n", " ")
        n = i + 1
        if len(t.strip()) < 40:
            errs.append(f"PDF page {n} looks blank")
        if "PREVIEW" in t:
            errs.append(f"PDF page {n}: contains a watermark")
        if P_WS0 <= n < P_KEY0:
            d = n - P_WS0 + 1
            if f"WORKSHEET {d}" not in t or f"{d}. {WS_TITLE[d].upper()}" not in t:
                errs.append(f"PDF page {n}: worksheet heading for {d} missing")
            if f"ANSWER KEY ON PAGE {key_page_of(d)}" not in t:
                errs.append(f"PDF page {n}: key cross-reference")
        if P_KEY0 <= n < P_TERMS and "ANSWER KEY" not in t:
            errs.append(f"PDF page {n}: answer key heading missing")
    heads = {P_TEACH: "TEACHER NOTES", P_GUIDE: "STUDENT GUIDE", P_WORKED: "WORKED EXAMPLES", P_REF: "QUICK REFERENCE", P_TERMS: "TERMS OF USE"}
    for pn, h in heads.items():
        if h not in texts[pn - 1].upper():
            errs.append(f"PDF page {pn}: heading {h} missing")
    t1 = texts[0].upper().replace("\n", " ")
    if f"{TOTAL_PAGES} PAGES" not in t1 or f"{NWS} WORKSHEETS" not in t1:
        errs.append("PDF cover: page/worksheet count text missing")
    prd = PdfReader(PREVIEW_PDF)
    for i in range(4):
        t = prd.pages[i].extract_text() or ""
        if t.count("PREVIEW") != 1:
            errs.append(f"preview PDF page {i + 1}: watermark appears {t.count('PREVIEW')} times, expected once")
        if "ANSWER KEY" in t.upper().replace("ANSWER KEY ON PAGE", ""):
            errs.append(f"preview PDF page {i + 1}: shows an answer key")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        im = Image.open(p).convert("RGB")
        if im.size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000")
            continue
        px = im.load()
        for name, coords in (("top", [(x, 0) for x in range(2000)]), ("left", [(0, y) for y in range(2000)]), ("right", [(1999, y) for y in range(2000)]),
                             ("bottom", [(x, 1999) for x in range(2000)])):
            if name in ("left", "right"):
                coords = [c for c in coords if c[1] < 1820]
            bad = [c for c in coords if px[c] not in ((255, 255, 255), (0, 0, 0))]
            nonwhite = [c for c in coords if px[c] != (255, 255, 255)]
            if bad or (name != "bottom" and nonwhite):
                errs.append(f"{os.path.basename(p)}: art touches the {name} edge")
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    else:
        tt = m.group(1).strip()
        if len(tt) > 80:
            errs.append(f"UPLOAD.md: title is {len(tt)} chars (max 80)")
        if not tt.startswith("Time Signature Worksheets"):
            errs.append("UPLOAD.md: title must lead with Time Signature Worksheets")
    for need in ("$4.25", f"{TOTAL_PAGES} pages", f"{NWS} "):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    if re.search(r"hand-?checked|checked by hand|handmade|classroom-tested|best[- ]?seller|\bAI\b", up, re.I):
        errs.append("UPLOAD.md: forbidden claim wording")
    if re.search(r"christmas|halloween|thanksgiving|winter|december|holiday|autumn|fall\b", up, re.I):
        errs.append("UPLOAD.md: seasonal word in an evergreen item")
    for m in re.finditer(r"\b(\d+) (print-and-go worksheets|worksheets|exercises|pages|answer key pages)\b", up):
        v = int(m.group(1))
        what = m.group(2)
        want = {"print-and-go worksheets": NWS, "worksheets": NWS, "exercises": TOTAL_ITEMS, "answer key pages": NKEY}.get(what)
        if want is not None and v != want:
            errs.append(f"UPLOAD.md: '{m.group(0)}' but the product has {want}")
        if what == "pages" and v not in (TOTAL_PAGES, NKEY, 4, NWS, 1):
            errs.append(f"UPLOAD.md: '{m.group(0)}' matches no page count of the product")
    sec = up.split("## 7. Page list")[1]
    nums = [int(x) for x in re.findall(r"\((\d+) pages?\)", sec)]
    if sum(nums) != len(rd.pages):
        errs.append(f"UPLOAD.md page list totals {sum(nums)}, PDF has {len(rd.pages)}")
    desc_nums = [int(x) for x in re.findall(r"\((\d+) pages?\)", up.split("## 2. Description")[1].split("## 3.")[0])]
    if sum(desc_nums) != len(rd.pages):
        errs.append(f"UPLOAD.md description list totals {sum(desc_nums)}, PDF has {len(rd.pages)}")
    tj = json.load(open(TPT_JSON))
    tags, subs = set(load_json("TAG-OPTIONS.json")["options"]), set(load_json("SUBJECT-OPTIONS.json"))
    if not 1 <= len(tj["tags"]) <= 6 or any(t not in tags for t in tj["tags"]):
        errs.append(f"tpt.json tags invalid: {tj['tags']}")
    if not 1 <= len(tj["subjects"]) <= 3 or any(s not in subs for s in tj["subjects"]):
        errs.append(f"tpt.json subjects invalid: {tj['subjects']}")
    if tj["grades"] != ["4th-grade", "5th-grade", "6th-grade", "7th-grade"]:
        errs.append("tpt.json grades must be 4-7")
    if tj.get("pages") != len(rd.pages):
        errs.append(f"tpt.json pages {tj.get('pages')} != {len(rd.pages)}")
    for slot, fn in tj["files"].items():
        if not os.path.exists(os.path.join(HERE, fn)):
            errs.append(f"tpt.json file {slot}: {fn} missing")
    if tj["price"] != PRICE or tj["license_price"] != PRICE:
        errs.append(f"tpt.json price should be {PRICE}")
    # teacher notes table agrees with the product
    t2 = texts[P_TEACH - 1]
    for n in range(1, NWS + 1):
        if WS_TITLE[n] not in t2:
            errs.append(f"teacher notes: worksheet {n} title missing")
    usage = open(os.path.join(TPT, "_art", "USAGE.md")).read()
    if not re.search(r"^2026-12-26 \| 174 \| cover hero = .+, drawn in code\s*$", usage, re.M):
        errs.append("_art/USAGE.md: line for 174 missing")
    return errs


def verify_model():
    errs = []
    rng = random.Random(1)
    for meter, bars in ALL_BARS.items():
        for cells in bars:
            toks = bar_tokens(cells)
            if sum(t["dur"] for t in toks) != METERS[meter]:
                errs.append(f"model: {cells} does not add up to {meter}")
    if len(ALL_BARS["2/4"]) != 5 or len(ALL_BARS["6/8"]) != 16:
        errs.append("model: bar counts")
    for m in METER_ORDER:
        for cells in ALL_BARS[m]:
            if id_ok(m, cells) and fit_meters([bar_tokens(cells)]) != [m]:
                errs.append(f"model: {cells} passes id_ok but fits {fit_meters([bar_tokens(cells)])}")
    for cells in (("EQ", "QD"), ("QD", "EQ"), ("QD", "QD"), ("QD", "QE")):
        if id_ok("6/8", cells):
            errs.append(f"model: 6/8 bar {cells} must not be used in identify questions")
    # the non-ambiguous pool is non-empty for every meter
    for m in METER_ORDER:
        if not [c for c in ALL_BARS[m] if id_ok(m, c)]:
            errs.append(f"model: no unambiguous bars for {m}")
    return errs


def check():
    errs = verify_model()
    e2, nsvg, nkey, ctx = verify_html()
    errs += e2
    e3, n3 = verify_other_svgs(["cover.html", "p3.html", "preview.html"])
    errs += e3
    if not e2 or ctx:
        try:
            errs += verify_claims(ctx)
        except Exception as ex:      # a failing claim check must not hide behind a traceback
            errs.append(f"claims check crashed: {type(ex).__name__}: {ex}")
    if os.path.exists(os.path.join(BUILD, "cover.html")):
        errs += verify_cover_drawings()
    errs += verify_preview_html()
    errs += verify_pages_layout()
    errs += verify_squares()
    errs += verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        sys.exit(1)
    print(f"CHECK OK: {NWS} worksheets, {TOTAL_ITEMS} exercises; {nsvg} drawn lines/figures parsed (note kind, dot, beam group and start recomputed from the drawn glyphs; "
          f"every bar adds up to its drawn time signature; bar lines, numerals, boxes and neighbours clear by >= {GAP_PX:.0f} px at output size; +{n3} drawings on cover/previews); "
          f"{nkey} key entries and all bar-line keys recomputed from the drawn worksheets (counts, beats, bar lines, time signatures, letters, wrong bars); "
          f"claims (items, note values per meter, meters per sheet, unambiguous time signatures) verified; pages inside margins; cover and previews: no overlaps, padding ok, edges clear; "
          f"PDF {TOTAL_PAGES} Letter pages, preview 4 (one watermark each, no key), fonts embedded; images 2000x2000; UPLOAD.md, tpt.json and USAGE.md ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
