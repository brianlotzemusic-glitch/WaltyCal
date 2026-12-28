#!/usr/bin/env python3
"""Music Intervals Worksheets (TpT 181): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify notes, interval sizes, answer keys, notation geometry, layout, clipping, claims, pages, fonts and files

Structure copied from tpt/178-sharps-flats-naturals-note-naming-worksheets/gen.py (staff-row drawing, geometry checker, cover/preview frame).
Model: a note is a staff step in a clef. Step 0 is the bottom staff line, +1 per line/space upward (lines even, spaces odd; ledger lines are the even
steps below 0 or above 8; at most one ledger line is used, so steps -2..10). Every note is a natural note (no sharps, flats or key signatures).
The interval SIZE of two notes is the number of lines and spaces from the lower to the higher note, counting both: |step1 - step2| + 1.
A harmonic interval is two whole notes stacked on one stem-less column (for a 2nd the two heads sit side by side, the lower one on the left);
a melodic interval is two quarter notes one after the other (the second may be higher or lower).
`--check` does not trust the model: it parses the rendered HTML and recomputes every note's letter, octave and staff position from the drawn
geometry alone (the clef glyph anchors the pitch: G4 for the G clef, F3 for the F clef), including ledger lines, stems, head types and clear space
(>= 3 pt, i.e. > 8 px at 250 dpi) around every note, numeral and label; then recomputes every interval size, spot-the-mistake verdict and drawn answer
note from the DRAWN worksheets and compares it with the answer keys. It also tests every countable claim in UPLOAD.md, tpt.json, the teacher notes,
the cover and the previews against the rendered pages. Nothing is cached: all rasters are rebuilt from the current ACCENT on every run.
Rendering: Playwright + Chromium (HTML/SVG -> PDF/PNG) with the OFL fonts in ../fonts. Bravura draws the notation.
"""
import json
import os
import random
import re
import subprocess
import sys
from html import escape

from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "music-intervals-worksheets"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#8A1538"   # deep wine / burgundy: none of the covers 166-180 is a dark wine (166 green, 167 green, 168 magenta, 169 teal, 170 blue, 171 indigo, 172 brown, 173 orange-gold, 174 rose, 175 yellow, 176 slate, 177 sand, 178 signal red, 179 tangerine, 180 purple); this cover is also the only one with a full-bleed colour field
ACC_TXT = "#8A1538"  # the same wine is dark enough for text on white
LIGHT = "#F2A7BD"    # light tint of the accent for dots on the black band
TITLE = "Music Intervals Worksheets"
UPLOAD_TITLE = "Music Intervals Worksheets | Count, Name & Write 2nds to Octaves | Gr 6-9"
PRICE = "4.75"

# ------------------------------------------------------------------ music model
LETTERS = "CDEFGAB"
CLEFS = ["treble", "bass"]
BOTTOM_LINE = {"treble": ("E", 4), "bass": ("G", 2)}
CLEF_GLYPH = {"treble": 0xE050, "bass": 0xE062}
CLEF_STEP = {"treble": 2, "bass": 6}                      # staff step the clef glyph's origin sits on
CLEF_W = {"treble": 671, "bass": 684}                     # glyph advance, Bravura units (1000 = 4 spaces)
CLEF_UP = {"treble": 1098, "bass": 262}                   # glyph extent above / below its origin
CLEF_DN = {"treble": 658, "bass": 635}
GLYPH_CLEF = {v: k for k, v in CLEF_GLYPH.items()}
HEAD_GLYPH = {"q": 0xE0A4, "w": 0xE0A2}                   # Bravura filled quarter-note head, whole-note head
GLYPH_HEAD = {v: k for k, v in HEAD_GLYPH.items()}
HEAD_W = {"q": 1.18, "w": 1.688}                          # ink width in staff spaces (glyph bbox from the font)
ACC_CODES = (0xE260, 0xE261, 0xE262)                      # flat, natural, sharp: none may appear in this product
TOPK, BOTK = 3.9, 3.9
STK = 3.9
S_WS = 5.4
W = 540.0
PAD_PT = 3.0                                              # clearance kept from any glyph (> 8 px at 250 dpi is 2.3 pt)
BASE_DN = {c: o * 7 + LETTERS.index(l) for c, (l, o) in BOTTOM_LINE.items()}
LO, HI = -2, 10                                           # steps used: one ledger line below to one above
SIZES = list(range(2, 9))
ORD = {2: "2nd", 3: "3rd", 4: "4th", 5: "5th", 6: "6th", 7: "7th", 8: "8th"}
NWS = 12


def size_word(size):
    """The printed name of an interval size: 2nd..7th and octave."""
    return "octave" if size == 8 else ORD[size]


WORD_SIZE = {size_word(s): s for s in SIZES}


def letter_of(clef, step):
    return LETTERS[(BASE_DN[clef] + step) % 7]


def span_letters(clef, lo, hi):
    return [letter_of(clef, s) for s in range(lo, hi + 1)]


def n_ledger(step):
    if step < 0:
        return (-step) // 2
    if step > 8:
        return (step - 8) // 2
    return 0


# ------------------------------------------------------------------ the 12 worksheets
WS_TITLE = {1: "2nds and 3rds: treble staff", 2: "4ths and 5ths: treble staff", 3: "6ths, 7ths and octaves: treble staff",
            4: "Every size: treble staff", 5: "2nds to 5ths: bass staff", 6: "6ths, 7ths, octaves and review: bass staff",
            7: "Spot the mistake", 8: "Name the interval: both staves", 9: "Write the note above: treble staff",
            10: "Write the note below: bass staff", 11: "Write the note above or below: both staves", 12: "Mixed review"}
WS_SKILL = {1: "Count lines and spaces: 2nds and 3rds.", 2: "Count lines and spaces: 4ths and 5ths.",
            3: "Count lines and spaces: 6ths, 7ths, octaves.", 4: "Name any interval, 2nd to octave.",
            5: "Name 2nds to 5ths in bass clef.", 6: "Name 6ths to octaves, then every size.",
            7: "Check printed sizes; fix the wrong ones.", 8: "Name intervals on both staves.",
            9: "Draw the note above the given note.", 10: "Draw the note below the given note.",
            11: "Draw notes above and below.", 12: "Names and drawn notes, harmonic and melodic."}
CLEF_TAG = {frozenset(["treble"]): "TREBLE CLEF", frozenset(["bass"]): "BASS CLEF", frozenset(["treble", "bass"]): "TREBLE + BASS"}
T, B = "treble", "bass"


def P(letter, kind, mode, rows, per, n, sizes, dirs=None):
    return dict(letter=letter, kind=kind, mode=mode, rows=rows, per=per, n=n, sizes=sizes, dirs=dirs)


SPECS = {
    1: [P("A", "size", "H", [T, T], 6, 12, [2, 3]), P("B", "size", "M", [T, T, T], 4, 12, [2, 3])],
    2: [P("A", "size", "H", [T, T], 6, 12, [4, 5]), P("B", "size", "M", [T, T, T], 4, 12, [4, 5])],
    3: [P("A", "size", "H", [T, T], 6, 12, [6, 7, 8]), P("B", "size", "M", [T, T, T], 4, 12, [6, 7, 8])],
    4: [P("A", "size", "H", [T, T], 6, 12, SIZES), P("B", "size", "M", [T, T, T], 4, 12, SIZES)],
    5: [P("A", "size", "H", [B, B], 6, 12, [2, 3, 4, 5]), P("B", "size", "M", [B, B, B], 4, 12, [2, 3, 4, 5])],
    6: [P("A", "size", "H", [B, B], 6, 12, [6, 7, 8]), P("B", "size", "M", [B, B, B], 4, 12, SIZES)],
    7: [P("A", "spot", "H", [T, T], 6, 12, SIZES), P("B", "spot", "M", [B, B, B], 4, 12, SIZES)],
    8: [P("A", "size", "H", [T, B], 6, 12, SIZES), P("B", "size", "M", [B, T, B], 4, 12, SIZES)],
    9: [P("A", "draw", "M", [T, T, T], 4, 12, [2, 3, 4, 5], ["above"]), P("B", "draw", "M", [T, T, T], 4, 12, [5, 6, 7, 8], ["above"])],
    10: [P("A", "draw", "M", [B, B, B], 4, 12, [2, 3, 4, 5], ["below"]), P("B", "draw", "M", [B, B, B], 4, 12, [5, 6, 7, 8], ["below"])],
    11: [P("A", "draw", "M", [T, B, T], 4, 12, SIZES, ["above", "below"]), P("B", "draw", "M", [B, T, B], 4, 12, SIZES, ["above", "below"])],
    12: [P("A", "size", "HMHM", [T, B, T, B], 6, 24, SIZES), P("B", "draw", "M", [T, B], 4, 8, SIZES, ["above", "below"])],
}


def mode_of(part, i):
    """'H' (harmonic) or 'M' (melodic) for cell i (0-based) of a part."""
    m = part["mode"]
    return m[(i // part["per"]) % len(m)]


def seq_sizes(rng, sizes, n):
    for _ in range(5000):
        out = [sizes[i % len(sizes)] for i in range(n)]
        rng.shuffle(out)
        ok3 = all(not (out[i] == out[i + 1] == out[i + 2]) for i in range(n - 2))
        okadj = len(sizes) == 2 or all(out[i] != out[i + 1] for i in range(n - 1))
        if ok3 and okadj:
            return out
    raise RuntimeError("seq_sizes")


def build_size(rng, part):
    """Items for a size/spot part: dict(size, lo, up). lo is the lower step; up says whether a melodic pair is played upwards."""
    n = part["n"]
    for _ in range(3000):
        ss = seq_sizes(rng, part["sizes"], n)
        items, used, ok = [], set(), True
        for i, sz in enumerate(ss):
            opts = [lo for lo in range(LO, HI - (sz - 1) + 1) if (lo, sz) not in used and not (items and items[-1]["lo"] == lo)]
            if i >= part["per"]:
                opts = [lo for lo in opts if items[i - part["per"]]["lo"] != lo]
            if not opts:
                ok = False
                break
            lo = rng.choice(opts)
            used.add((lo, sz))
            items.append(dict(size=sz, lo=lo, up=rng.random() < 0.5))
        if not ok:
            continue
        mel = [it for i, it in enumerate(items) if mode_of(part, i) == "M"]
        if mel and not (0.4 <= sum(1 for it in mel if it["up"]) / len(mel) <= 0.6):
            continue
        return items
    raise RuntimeError("build_size")


def build_draw(rng, part):
    """Items for a draw part: dict(size, given, dir): the answer is the natural note `size` lines/spaces above or below `given` (always inside steps -2..10)."""
    n = part["n"]
    dirs = part["dirs"]
    for _ in range(3000):
        ss = seq_sizes(rng, part["sizes"], n)
        ds = [dirs[i % len(dirs)] for i in range(n)]
        rng.shuffle(ds)
        items, used, ok = [], set(), True
        for i, sz in enumerate(ss):
            d = ds[i]
            opts = [g_ for g_ in range(0, 9) if LO <= (g_ + (sz - 1) if d == "above" else g_ - (sz - 1)) <= HI
                    and (g_, sz, d) not in used and not (items and items[-1]["given"] == g_)]
            if not opts:
                ok = False
                break
            g_ = rng.choice(opts)
            used.add((g_, sz, d))
            items.append(dict(size=sz, given=g_, dir=d))
        if ok:
            return items
    raise RuntimeError("build_draw")


SPOT_WRONG = 6      # printed sizes that are wrong, in each Part of worksheet 7


def build_spot(rng, part):
    items = build_size(rng, part)
    for _ in range(500):
        wrong = set(rng.sample(range(part["n"]), SPOT_WRONG))
        if len({items[i]["size"] for i in wrong}) >= 4:
            break
    out = []
    for i, it in enumerate(items):
        printed = it["size"]
        if i in wrong:
            cands = [s for s in (it["size"] - 1, it["size"] + 1) if 2 <= s <= 8]
            if rng.random() < 0.3:
                cands = [s for s in SIZES if s != it["size"]]
            printed = rng.choice(cands)
        out.append(dict(it, printed=printed))
    return out


def build_ws(n):
    rng = random.Random(f"int181-{n}")
    parts = []
    for spec in SPECS[n]:
        p = dict(spec)
        p["how"] = None
        p["items"] = build_draw(rng, p) if p["kind"] == "draw" else (build_spot(rng, p) if p["kind"] == "spot" else build_size(rng, p))
        p["zone"] = {"size": "ans", "spot": "spot", "draw": "draw"}[p["kind"]]
        p["rowclef"] = p["rows"]
        p["how"] = how_text(p)
        parts.append(p)
    return dict(id=f"W{n}", n=n, title=WS_TITLE[n], skill=WS_SKILL[n], parts=parts)


def how_text(p):
    modes = set(p["mode"])
    if p["kind"] == "size":
        if modes == {"H"}:
            return ("Each box is one bar with two notes played together (a harmonic interval). Count every line and space from the lower note up to the higher note, "
                    "counting both notes. Write the interval size as a number on the line (a 3rd is 3, an octave is 8). "
                    + ("When the two notes sit side by side (a 2nd), the lower note is the one on the left." if 2 in p["sizes"] else ""))
        if modes == {"M"}:
            return ("Each box is one bar with two notes played one after the other (a melodic interval). The second note may be higher or lower. Count every line and space "
                    "from the lower note to the higher note, counting both notes. Write the interval size as a number on the line (a 3rd is 3, an octave is 8).")
        return ("Each box is one bar. Rows 1 and 3 show two notes played together (harmonic), rows 2 and 4 show two notes played one after the other (melodic). "
                "Count every line and space from the lower note to the higher note, counting both notes. Write the interval size as a number (a 3rd is 3, an octave is 8). "
                "Rows 1 and 3 are treble clef, rows 2 and 4 are bass clef.")
    if p["kind"] == "spot":
        what = "played together (harmonic)" if modes == {"H"} else "played one after the other (melodic)"
        return (f"Each box is one bar with two notes {what}, and a size is printed under them. Count every line and space from the lower note to the higher note, "
                "counting both notes. If the printed size is right, write OK on the line. If it is wrong, write the correct size as a number.")
    dirs = p["dirs"]
    base = ("Each box is one bar with one note and a label. Draw the second note in the empty part of the bar, the size and direction the label says. "
            "Count the given note as 1. A note head is enough.")
    if len(dirs) == 2:
        return base + " The label says ABOVE (higher) or BELOW (lower)."
    return base


def make_all():
    return {n: build_ws(n) for n in range(1, NWS + 1)}


# ------------------------------------------------------------------ notation drawing
def fx(v):
    return f"{v:.2f}"


def g(cp, x, y, size, cls="", fill="#000", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{fx(x)}" y="{fx(y)}" font-family="Bravura" font-size="{fx(size)}" fill="{fill}"{extra}>&#x{cp:X};</text>'


def stem_len(step, S):
    return max(3.5 * S, abs(step - 4) / 2 * S)


def staff_open(w, h, S, top, ctx, x0=2.0, x1=None, style="display:block"):
    x1 = (w - 2) if x1 is None else x1
    out = [f'<svg class="ns" data-ctx="{ctx}" data-s="{S}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fx(w)} {fx(h)}" '
           f'width="{fx(w)}pt" height="{fx(h)}pt" style="{style}">']
    for k in range(5):
        y = top + k * S
        out.append(f'<line class="sl" x1="{fx(x0)}" y1="{fx(y)}" x2="{fx(x1)}" y2="{fx(y)}" stroke="#000" stroke-width="{fx(0.13 * S)}"/>')
    return out


def clef_svg(clef, S, top, x=3.0):
    y = top + 4 * S - CLEF_STEP[clef] * S / 2
    return g(CLEF_GLYPH[clef], x, y, 4 * S, "clef")


def note_svg(clef, step, head, cx, S, top, item=None, fill="#000"):
    """A natural note centred on cx. head 'q': quarter note with stem; 'w': whole note (no stem)."""
    bottom = top + 4 * S
    y = bottom - step * S / 2
    hw = HEAD_W[head] * S
    left = cx - hw / 2
    di = f' data-item="{item}"' if item is not None else ""
    out = [f'<g class="nt"{di}>']
    ext = 0.4 * S
    leds = [e for e in range(-2, step - 1, -2)] if step < 0 else []
    leds += [e for e in range(10, step + 1, 2)] if step > 8 else []
    for e in leds:
        ly = bottom - e * S / 2
        out.append(f'<line class="led" x1="{fx(left - ext)}" y1="{fx(ly)}" x2="{fx(left + hw + ext)}" y2="{fx(ly)}" '
                   f'stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
    out.append(g(HEAD_GLYPH[head], left, y, 4 * S, "head", fill))
    if head == "q":
        sw = 0.13 * S
        L = stem_len(step, S)
        if step < 4:
            sx = left + hw - sw / 2
            out.append(f'<line class="stem" data-dir="up" x1="{fx(sx)}" y1="{fx(y - 0.168 * S)}" x2="{fx(sx)}" y2="{fx(y - 0.168 * S - L)}" '
                       f'stroke="#000" stroke-width="{fx(sw)}"/>')
        else:
            sx = left + sw / 2
            out.append(f'<line class="stem" data-dir="down" x1="{fx(sx)}" y1="{fx(y + 0.168 * S)}" x2="{fx(sx)}" y2="{fx(y + 0.168 * S + L)}" '
                       f'stroke="#000" stroke-width="{fx(sw)}"/>')
    out.append("</g>")
    return "".join(out)


ZONE_H = {"ans": 2.8, "spot": 4.4, "draw": 3.2, "key": 3.0, "cap": 3.3, "none": 0.0}
FX_H = 0.5                  # harmonic column
FX_M = (0.27, 0.70)         # melodic first / second note
FX_D = (0.22, 0.68)         # draw cells: given note / answer note
LABEL_FS = {"pl": 2.3, "dl": 1.9, "kl": 1.9, "cp": 2.3}


def lab_text(size, d=None):
    """The label under a draw / key cell: '5TH ABOVE', 'OCTAVE BELOW'."""
    return size_word(size).upper() + f" {d.upper()}"


def label_svg(cls, mid, y, fs, text, size, d=None, fill="#000", weight=500):
    da = f' data-dir="{d}"' if d else ""
    return (f'<text class="{cls}" data-size="{size}"{da} x="{fx(mid)}" y="{fx(y)}" text-anchor="middle" font-family="Oswald" font-weight="{weight}" '
            f'font-size="{fx(fs)}" fill="{fill}">{text}</text>')


def cell_row_svg(clef, cells, ctx, S=S_WS, w=W, zone="ans", numbers=True, topk=TOPK, botk=BOTK, extra=None, style="display:block"):
    """One staff row. cells: dict(num, notes=[dict(step, head, fx, side)], size, dir, printed). Every cell has its own bar.
    side -1/+1 shifts a whole-note head half its width left/right (the two heads of a harmonic 2nd)."""
    top = topk * S
    yb = top + 4 * S + botk * S
    h = yb + ZONE_H[zone] * S
    n = len(cells)
    x_start = 3 + 3.0 * S + 6
    out = staff_open(w, h, S, top, ctx, style=style)
    out.append(clef_svg(clef, S, top))
    final = w - 2
    cwu = (final - x_start) / n
    for k, c in enumerate(cells):
        cl = x_start + k * cwu
        mid = cl + 0.5 * cwu
        num = c["num"]
        if zone in ("ans", "spot"):
            zh = 2.6 if zone == "ans" else 4.2
            out.append(f'<rect class="az" x="{fx(mid - 4.4 * S)}" y="{fx(yb + 0.1 * S)}" width="{fx(8.8 * S)}" height="{fx(zh * S)}" fill="#fff"/>')
            ly = yb + (1.9 if zone == "ans" else 3.9) * S
            if zone == "spot":
                out.append(label_svg("pl", mid, yb + 2.35 * S, LABEL_FS["pl"] * S, size_word(c["printed"]), c["printed"]))
            out.append(f'<line class="al" x1="{fx(mid - 3.8 * S)}" y1="{fx(ly)}" x2="{fx(mid + 3.8 * S)}" y2="{fx(ly)}" '
                       f'stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
        elif zone == "draw":
            out.append(label_svg("dl", mid, yb + 2.2 * S, LABEL_FS["dl"] * S, lab_text(c["size"], c["dir"]), c["size"], c["dir"]))
        elif zone == "key":
            out.append(label_svg("kl", mid, yb + 2.2 * S, LABEL_FS["kl"] * S, lab_text(c["size"], c["dir"]), c["size"], c["dir"], fill=ACC_TXT, weight=700))
        elif zone == "cap":
            out.append(label_svg("cp", mid, yb + 2.5 * S, LABEL_FS["cp"] * S, size_word(c["size"]), c["size"], weight=700))
        for j, nt in enumerate(c["notes"]):
            cx = cl + nt["fx"] * cwu + nt.get("side", 0) * HEAD_W["w"] * S / 2
            out.append(note_svg(clef, nt["step"], nt["head"], cx, S, top, item=f"{num}{'ab'[j]}"))
        if numbers:
            out.append(f'<text class="num" x="{fx(cl + 4)}" y="{fx(1.7 * S)}" font-family="Oswald" font-weight="500" font-size="{fx(1.7 * S)}">{num}</text>')
        bx = cl + cwu
        sw = 0.16 * S
        if k < n - 1:
            out.append(f'<line class="bar" x1="{fx(bx)}" y1="{fx(top)}" x2="{fx(bx)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(sw)}"/>')
        else:
            out.append(f'<line class="bar" x1="{fx(bx - 0.5 * S)}" y1="{fx(top)}" x2="{fx(bx - 0.5 * S)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(sw)}"/>')
            out.append(f'<line class="barf" x1="{fx(bx - 0.17 * S)}" y1="{fx(top)}" x2="{fx(bx - 0.17 * S)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(0.5 * S)}"/>')
    if extra:
        out.append(extra(x_start, cwu, S, top, yb))
    out.append("</svg>")
    return "".join(out)


# ------------------------------------------------------------------ cells from worksheet data
def pair_notes(size, lo, up, mode):
    """Two notes for an interval of `size` whose lower note is on step lo. Harmonic: stacked whole notes (a 2nd: side by side, lower on the left)."""
    hi = lo + size - 1
    if mode == "H":
        sd = (-1, 1) if size == 2 else (0, 0)
        return [dict(step=lo, head="w", fx=FX_H, side=sd[0]), dict(step=hi, head="w", fx=FX_H, side=sd[1])]
    a, b = (lo, hi) if up else (hi, lo)
    return [dict(step=a, head="q", fx=FX_M[0]), dict(step=b, head="q", fx=FX_M[1])]


def part_cells(part):
    kind = part["kind"]
    cells = []
    for i, it in enumerate(part["items"]):
        num = i + 1
        if kind in ("size", "spot"):
            c = dict(num=num, notes=pair_notes(it["size"], it["lo"], it["up"], mode_of(part, i)), size=it["size"])
            if kind == "spot":
                c["printed"] = it["printed"]
            cells.append(c)
        else:
            cells.append(dict(num=num, notes=[dict(step=it["given"], head="q", fx=FX_D[0])], size=it["size"], dir=it["dir"]))
    return cells


def draw_key_cell(part, i):
    it = part["items"][i]
    ans = it["given"] + (it["size"] - 1) * (1 if it["dir"] == "above" else -1)
    return dict(num=i + 1, notes=[dict(step=it["given"], head="q", fx=FX_D[0]), dict(step=ans, head="q", fx=FX_D[1])], size=it["size"], dir=it["dir"])


def part_rows(ws, part, S=S_WS):
    per = part["per"]
    cells = part_cells(part)
    out = []
    for r in range(0, len(cells), per):
        out.append(cell_row_svg(part["rowclef"][r // per], cells[r:r + per], f"ws:{ws['id']}:{part['letter']}:{r // per}:{part['zone']}", S, zone=part["zone"]))
    return out
# ------------------------------------------------------------------ html pieces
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
svg.ns { position: relative; z-index: 2; margin-bottom: 8pt; }
.top { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.2pt solid #000; padding-bottom: 6pt; }
.h { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .01em; line-height: 1; }
.top .t { font-size: 20pt; }
.top .t small { display: block; font-family: 'Oswald'; font-weight: 300; text-transform: none; font-size: 12pt; letter-spacing: 0; margin-top: 4pt; }
.tag { text-align: right; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag .lv.ak { background: ACCENT; color: #fff; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 10.5pt; margin-top: 3pt; }
.name { display: flex; gap: 14pt; align-items: flex-end; font-size: 12pt; margin: 8pt 0 4pt; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.3in; }
.name span.sc { flex: 0 0 .5in; }
.part { font-size: 10.5pt; line-height: 1.28; margin: 7pt 0 3pt; }
.part b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; color: ACCTXT; margin-right: 4pt; }
.how { font-size: 10.5pt; margin: 2pt 0 2pt; line-height: 1.28; }
.grid { display: block; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 1; }
.kb { margin-top: 7pt; }
.kb svg.ns { margin-bottom: 1pt; }
.kb .kt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; border-bottom: 1pt solid #000; padding-bottom: 2pt; margin-bottom: 2pt; display: flex; justify-content: space-between; }
.kb .kt span { font-weight: 300; text-transform: none; font-size: 9.5pt; }
.kb .pt { font-family: 'Oswald'; font-weight: 500; font-size: 8.5pt; text-transform: uppercase; letter-spacing: .06em; margin: 3pt 0 0; color: #333; }
.kg { display: grid; grid-template-columns: repeat(12, 1fr); }
.kg.w3 { grid-template-columns: repeat(3, 1fr); }
.kc { height: 17pt; line-height: 1; overflow: hidden; display: flex; align-items: baseline; gap: 3pt; padding: 4pt 3pt; border-bottom: .5pt solid #bbb; }
.kc i { font-style: normal; font-family: 'Oswald'; font-weight: 300; font-size: 8pt; width: 11pt; text-align: right; }
.kc b { font-family: 'Oswald'; font-weight: 700; font-size: 13pt; color: ACCTXT; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 11pt 0 4pt; letter-spacing: .02em; }
.doc p, .doc li { font-size: 11pt; line-height: 1.36; margin: 0 0 5pt; }
.doc ul, .doc ol { margin: 0 0 4pt; padding-left: 18pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 8pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 10pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 3.5pt 6pt; text-align: left; vertical-align: top; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; }
.small { font-size: 9pt !important; color: #333; }
.steps { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8pt; margin: 6pt 0 8pt; }
.steps div { border: 1.3pt solid #000; border-radius: 6pt; padding: 6pt 7pt; font-size: 10.5pt; line-height: 1.3; }
.steps b { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12pt; }
.steps b em { font-style: normal; color: ACCTXT; }
.refrow { margin: 3pt 0 8pt; }
.refrow .rt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12.5pt; margin: 8pt 0 0; }
.refrow .rt span { font-weight: 300; text-transform: none; font-size: 10.5pt; margin-left: 6pt; }
.refrow svg { display: block; width: 100%; height: auto; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 14pt; }
.two .ex { border: 1.3pt solid #000; border-radius: 6pt; padding: 6pt 8pt; }
.two .ex .rt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; }
.two .ex p { font-size: 10pt; line-height: 1.3; margin: 3pt 0 0; }
.pcover { padding: 0; }
.pcover .sqwrap { width: 8.5in; height: 8.5in; overflow: hidden; position: relative; }
.pcover .sqwrap .sq { position: absolute; left: 0; top: 0; transform: scale(.816); transform-origin: 0 0; }
.pcover .inside { padding: .32in .6in 0; font-size: 11.5pt; line-height: 1.4; }
.pcover .inside h3 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 0 0 4pt; }
.pcover .inside ul { margin: 0; padding-left: 18pt; columns: 2; column-gap: 24pt; }
.pcover .inside li { margin: 0 0 3pt; break-inside: avoid; }
""".replace("ACCTXT", ACC_TXT).replace("ACCENT", ACCENT)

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
.lcard { border: 3px solid #000; border-radius: 12px; padding: 16px 14px 8px; background: #fff; width: 430px; }
.lcard .ct { font-family: 'Oswald'; font-weight: 700; font-size: 22px; text-transform: uppercase; line-height: 1.05; margin-bottom: 4px; white-space: nowrap; }
.lcard .ct b { color: ACCTXT; }
.lcard svg { display: block; width: 100%; height: auto; }
""".replace("ACCTXT", ACC_TXT).replace("ACCENT", ACCENT).replace("LIGHT", LIGHT)



EXTRA_CSS = """
.cl3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10pt; margin: 4pt 0 6pt; }
.cl3 .ex { border: 1.3pt solid #000; border-radius: 6pt; padding: 5pt 7pt 3pt; }
.cl3 .ex .rt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; }
.cl3 .ex p { font-size: 9.5pt; line-height: 1.25; margin: 1pt 0 0; }
.cl3 svg.ns { width: 100%; height: auto; margin-bottom: 0; }
.two svg.ns { width: 100%; height: auto; margin-bottom: 0; }
.refrow svg.ns { margin-bottom: 0; }
.stk svg.ns { width: 100%; height: auto; margin-bottom: 0; }
.stk { margin: 2pt 0 4pt; }
.tn p, .tn li { font-size: 10pt; line-height: 1.25; margin: 0 0 2pt; }
.tn h2 { margin: 8pt 0 3pt; }
.tn table { font-size: 8.5pt; margin: 4pt 0 2pt; }
.tn td, .tn th { padding: 1pt 5pt; }
"""


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}{EXTRA_CSS}{SQ_CSS}{COVER_CSS}</style></head><body>{"".join(pages)}</body></html>')


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'*{{box-sizing:border-box}}html,body{{margin:0;background:#fff}}{SQ_CSS}{COVER_CSS}</style></head><body>{body}</body></html>')


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"


MY_CSS = """
.cl4 { display: grid; grid-template-columns: 1fr 1fr; gap: 10pt; margin: 4pt 0 6pt; }
.cl4 .ex { border: 1.3pt solid #000; border-radius: 6pt; padding: 5pt 8pt 4pt; }
.cl4 .ex .rt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; }
.cl4 .ex p { font-size: 10pt; line-height: 1.28; margin: 2pt 0 0; }
.cl4 svg.ns { width: 100%; height: auto; margin-bottom: 0; }
.rbox { border: 1.3pt solid #000; border-radius: 6pt; padding: 6pt 9pt; margin: 4pt 0 6pt; font-size: 10.5pt; line-height: 1.3; }
.rbox b.k { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; color: ACCTXT; }
.ref .refrow { margin: 2pt 0 4pt; }
.ref .refrow .rt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; margin: 4pt 0 0; }
.ref .refrow .rt span { font-weight: 300; text-transform: none; font-size: 10pt; margin-left: 6pt; }
.ref .refrow svg.ns { width: 100%; height: auto; margin-bottom: 0; }
.ref table { font-size: 9.5pt; }
""".replace("ACCTXT", ACC_TXT)
EXTRA_CSS += MY_CSS

# page numbers
P_COVER, P_TEACH, P_GUIDE, P_REF = 1, 2, 3, 4
P_WS0 = 5
P_KEY0 = P_WS0 + NWS      # 17
NKEY = 3
P_TERMS = P_KEY0 + NKEY   # 20
TOTAL_PAGES = P_TERMS
KEY_LAYOUT = [[1, 2, 3, 4, 5, 6, 7], [8, 9, 10], [11, 12]]


def ws_page_no(n):
    return P_WS0 + n - 1


def key_page_of(n):
    for i, grp in enumerate(KEY_LAYOUT):
        if n in grp:
            return P_KEY0 + i


def ws_clefs(ws):
    return {c for p in ws["parts"] for c in p["rowclef"]}


def ws_tag(ws):
    return CLEF_TAG[frozenset(ws_clefs(ws))]


def ws_sizes(ws):
    """Interval sizes that appear on a worksheet (answers of its size/spot parts, labels of its draw parts)."""
    return sorted({it["size"] for p in ws["parts"] for it in p["items"]})


def ws_modes(ws):
    out = set()
    for p in ws["parts"]:
        if p["kind"] == "draw":
            out.add("M")
        else:
            out |= {mode_of(p, i) for i in range(p["n"])}
    return out


def sizes_text(sz):
    if sz == SIZES:
        return "2nds to octaves"
    return ", ".join(ORD[s] if s != 8 else "octave" for s in sz)


def ws_page(ws, watermark=False):
    n = ws["n"]
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    body = ""
    for part in ws["parts"]:
        pl = f'<b>Part {part["letter"]}</b>'
        body += f'<div class="part">{pl}{escape(part["how"])}</div><div class="grid">{"".join(part_rows(ws, part))}</div>'
    return (f'<section class="page" data-ws="{ws["id"]}">{wm}'
            f'<div class="top"><div class="h t">Music Intervals<small>{n}. {escape(ws["title"])}</small></div>'
            f'<div class="tag"><div class="lv">{ws_tag(ws)} · {n}</div><div class="ln">{escape(ws["skill"])}</div></div></div>'
            f'<div class="name">Name<span></span>Date<span class="d"></span>Score<span class="sc"></span></div>{body}'
            f'<div style="flex:1"></div>{foot(COPY, f"Answer key on page {key_page_of(n)} · Page {ws_page_no(n)}")}</section>')


# ------------------------------------------------------------------ answer keys
def part_answers(part):
    """Answer text computed from the DATA (the check recomputes every one from the drawn pages)."""
    out = []
    for i, it in enumerate(part["items"]):
        if part["kind"] == "size":
            out.append((i + 1, str(it["size"])))
        elif part["kind"] == "spot":
            out.append((i + 1, "OK" if it["printed"] == it["size"] else str(it["size"])))
    return out


KEY_S = 3.4


def key_groups(part):
    """Draw keys: runs of one clef, split into rows of at most 6 cells."""
    runs, cur = [], []
    for i in range(part["n"]):
        if cur and part["rowclef"][i // part["per"]] != part["rowclef"][cur[0] // part["per"]]:
            runs.append(cur)
            cur = []
        cur.append(i)
    runs.append(cur)
    groups = []
    for run in runs:
        nch = -(-len(run) // 6)
        sz = -(-len(run) // nch)
        groups += [run[k:k + sz] for k in range(0, len(run), sz)]
    return groups


def key_block(ws):
    wid = ws["id"]
    html = (f'<div class="kb"><div class="kt"><div>Worksheet {ws["n"]}<span> · {escape(ws["title"])}</span></div>'
            f'<span>page {ws_page_no(ws["n"])}</span></div>')
    for part in ws["parts"]:
        html += f'<div class="pt">Part {part["letter"]}' + (": the second note to draw, with its label" if part["kind"] == "draw" else "") + "</div>"
        if part["kind"] == "draw":
            for gi, idx in enumerate(key_groups(part)):
                cs = [draw_key_cell(part, i) for i in idx]
                clef = part["rowclef"][idx[0] // part["per"]]
                html += cell_row_svg(clef, cs, f"kd:{wid}:{part['letter']}:{gi}:key", KEY_S, zone="key")
        else:
            cells = "".join(f'<div class="kc" data-ws="{wid}" data-part="{part["letter"]}" data-item="{i}" data-ans="{a}"><i>{i}</i><b>{ORD[int(a)] if a != "OK" else "OK"}</b></div>'
                            for i, a in part_answers(part))
            html += f'<div class="kg">{cells}</div>'
    return html + "</div>"


def key_page(i, all_ws):
    blocks = "".join(key_block(all_ws[k]) for k in KEY_LAYOUT[i])
    return (f'<section class="page">'
            f'<div class="top"><div class="h t">Answer Key<small>Music Intervals</small></div>'
            f'<div class="tag"><div class="lv ak">ANSWER KEY</div><div class="ln">Numbers match the boxes, row by row</div></div></div>'
            f'{blocks}<div style="flex:1"></div>{foot(COPY, f"Answer key · Page {P_KEY0 + i}")}</section>')


# ------------------------------------------------------------------ teacher / student / reference pages
def teacher_page(all_ws):
    rows = ""
    for n in range(1, NWS + 1):
        rows += (f"<tr><td>{n}</td><td>{escape(WS_TITLE[n])}</td><td>{escape(WS_SKILL[n])}</td><td>{ws_tag(all_ws[n]).title()}</td><td>{ws_page_no(n)}</td></tr>")
    return (f'<section class="page doc tn"><div class="rule"><h1>Teacher Notes</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'{TITLE} · treble and bass clef · grades 6–9</div></div>'
            f'<h2>What this is</h2><p>{NWS} worksheets that teach students to find the size of an interval by counting. The size is the number of lines and spaces from the lower note '
            f'to the higher note, counting both notes: C up to E is a 3rd (C, D, E). Worksheets 1–6 name intervals on the treble staff and the bass staff, from 2nds and 3rds up to octaves; '
            f'worksheet 7 asks students to check printed sizes and correct the wrong ones; worksheet 8 names intervals on both staves; worksheets 9–11 turn it around: given a note and a size, '
            f'draw the note above or below; worksheet 12 mixes both. Intervals are shown two ways: <b>harmonic</b> (two whole notes played together, stacked) and <b>melodic</b> '
            f'(two quarter notes played one after the other, going up or down).</p>'
            f'<table><tr><th>#</th><th>Worksheet</th><th>Skill</th><th>Clef</th><th>Page</th></tr>{rows}</table>'
            f'<h2>How to use</h2><ul>'
            f'<li><b>Teach it first.</b> The student guide on page {P_GUIDE} has worked examples and the line-and-space shortcut; '
            f'the reference on page {P_REF} shows every size from 2nd to octave on both staves.</li>'
            f'<li><b>Practise.</b> Worksheets 1–4 and 5–6 go size by size, 7–8 mix everything, 9–12 ask students to draw. Each sheet fits one class period or a homework slot.</li>'
            f'<li><b>Check.</b> The answer keys are on pages {P_KEY0}–{P_TERMS - 1}; the draw-the-note keys show the second note on a staff.</li></ul>'
            f'<h2>Good to know</h2><ul>'
            f'<li>Interval <b>size</b> only (2nd, 3rd, 4th, 5th, 6th, 7th, octave). Quality words such as major, minor and perfect are not used, because every note is a natural note: '
            f'there are no sharps, flats or key signatures.</li>'
            f'<li>Students write the size as a number (a 3rd is 3, an octave is 8). In the draw-the-note worksheets the given note counts as 1, and a note head is enough.</li>'
            f'<li>For a harmonic 2nd the two heads sit side by side, the lower note on the left. For a melodic interval, count from the lower note to the higher note whichever is played first.</li>'
            f'<li>Notes use at most one ledger line above or below the staff. There are no rests and no time signatures.</li>'
            f'<li>Worksheet 7: {SPOT_WRONG} of the 12 printed sizes in each part are wrong; the other {12 - SPOT_WRONG} are right.</li>'
            f'<li>Shortcut: for a 3rd, 5th or 7th both notes sit on lines or both on spaces; for a 2nd, 4th, 6th or octave one note sits on a line and the other in a space.</li></ul>'
            f'<p class="small">Supports National Core Arts Standards, Music, Anchor Standard 4 (notation reading) as a fluency skill. '
            f'No songs, lyrics or copyrighted characters are used.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TEACH}")}</section>')


# guide examples: (id, clef, lo step, hi step, mode)
EXAMPLES = [("1", "treble", -2, 0, "H", "A 3rd: C up to E (harmonic, played together)"),
            ("2", "bass", 0, 4, "M", "A 5th: G up to D (melodic, going up)"),
            ("3", "treble", 3, 6, "M", "A 4th: D down to A (melodic, going down)"),
            ("4", "treble", 1, 2, "H", "A 2nd: F and G (heads side by side)")]


def example_cell(ex):
    _, clef, lo, hi, mode, _ = ex
    size = hi - lo + 1
    if mode == "H":
        notes = pair_notes(size, lo, True, "H")
    elif ex[0] == "3":
        notes = [dict(step=hi, head="q", fx=FX_M[0]), dict(step=lo, head="q", fx=FX_M[1])]
    else:
        notes = [dict(step=lo, head="q", fx=FX_M[0]), dict(step=hi, head="q", fx=FX_M[1])]
    return dict(num=1, notes=notes, size=size)


def guide_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    cards = ""
    for ex in EXAMPLES:
        eid, clef, lo, hi, mode, title = ex
        size = hi - lo + 1
        letters = span_letters(clef, lo, hi)
        if eid == "3":
            counted = "Count from the lower note: " + " ".join(letters) + f" is {len(letters)} letters, so the size is {size}. The size does not change when the melody goes down."
        else:
            counted = "Count both notes: " + " ".join(letters) + f" is {len(letters)} letters, so the size is {size}."
        svg = cell_row_svg(clef, [example_cell(ex)], f"ex:{eid}:0:cap", 7.0, w=250, zone="cap", numbers=False, topk=STK, botk=STK)
        cards += (f'<div class="ex"><div class="rt">{escape(title)}</div>{svg}'
                  f'<p data-ex="{eid}" data-letters="{",".join(letters)}" data-size="{size}">{counted}</p></div>')
    return (f'<section class="page doc">{wm}<div class="rule"><h1>Music Intervals</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'A student guide: count the lines and spaces from one note to the other</div></div>'
            f'<div class="steps"><div><b><em>1</em> Find</b>Find both notes of the interval.</div>'
            f'<div><b><em>2</em> Start</b>Start on the lower note and count it as 1.</div>'
            f'<div><b><em>3</em> Count</b>Count every line and space up to the higher note.</div>'
            f'<div><b><em>4</em> Say</b>The last number is the size: 3 is a 3rd, 8 is an octave.</div></div>'
            f'<div class="rbox"><b class="k">Harmonic</b> intervals are two notes played together: the notes are stacked (whole notes here). '
            f'<b class="k">Melodic</b> intervals are two notes played one after the other (quarter notes here), going up or down. '
            f'A <b>2nd</b> is neighbouring notes, from a line to the next space or from a space to the next line.</div>'
            f'<h2>Four worked examples</h2><div class="cl4">{cards}</div>'
            f'<div class="rbox"><b class="k">Shortcut.</b> If both notes sit on lines, or both sit in spaces, the size is a 3rd, 5th or 7th. '
            f'If one note is on a line and the other is in a space, the size is a 2nd, 4th, 6th or octave.</div>'
            f'<div class="rbox"><b class="k">Watch out.</b> Always count the first note as 1. Counting from 0 gives an answer one too small: C up to E is a 3rd, not a 2nd. '
            f'Every note in this book is a natural note (no sharps or flats), so only the lines and spaces matter.</div>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_GUIDE}")}</section>')


REF_ROWS = [("treble", 0, "H", "ref:th", "Treble clef: harmonic intervals up from the bottom line (E)", "whole notes played together"),
            ("bass", 0, "H", "ref:bh", "Bass clef: harmonic intervals up from the bottom line (G)", "whole notes played together"),
            ("treble", -2, "M", "ref:tm", "Treble clef: melodic intervals up from the C below the staff", "quarter notes played one after the other"),
            ("bass", 3, "M", "ref:bm", "Bass clef: melodic intervals up from the C in the second space", "quarter notes played one after the other")]


def ref_cells(lo, mode):
    return [dict(num=s, notes=pair_notes(s, lo, True, mode), size=s) for s in SIZES]


def ref_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    rows = ""
    for clef, lo, mode, ctx, cap, sub in REF_ROWS:
        rows += (f'<div class="refrow"><div class="rt">{cap}<span>{sub}</span></div>'
                 f'{cell_row_svg(clef, ref_cells(lo, mode), ctx + ":0:cap", 4.6, numbers=False, topk=3.4, botk=3.4, zone="cap")}</div>')
    trs = ""
    for s in SIZES:
        same = s % 2 == 1
        trs += (f'<tr data-size="{s}" data-par="{"same" if same else "mixed"}" data-letters="{"".join(span_letters("treble", -2, -2 + s - 1))}">'
                f'<td><b>{size_word(s)}</b></td><td>{s}</td><td>{" ".join(span_letters("treble", -2, -2 + s - 1))}</td>'
                f'<td>{"a line and a line, or a space and a space" if same else "one on a line, one in a space"}</td></tr>')
    return (f'<section class="page doc ref">{wm}<div class="rule"><h1>Intervals Reference</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'Every interval size from a 2nd to an octave on the treble and bass staff · counting both notes</div></div>'
            f'{rows}<h2>Counting from C (the C below the treble staff)</h2>'
            f'<table><tr><th>Size</th><th>Count</th><th>Letters counted</th><th>On the staff</th></tr>{trs}</table>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_REF}")}</section>')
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
            f'<li>Notes, layouts and answer keys: original work, {BRAND} by {STORE}.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TERMS}")}</section>')




# ------------------------------------------------------------------ cover + preview squares
COVER_CSS = """
.cover { background: ACCENT; }
.cover .store { position: absolute; top: 22px; left: 0; right: 0; margin: 0 auto; width: max-content; color: #fff; }
.cover .t1 { position: absolute; top: 70px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 116px; line-height: 1; letter-spacing: .01em; white-space: nowrap; color: #fff; }
.cover .t2 { position: absolute; top: 214px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 102px; line-height: 1; letter-spacing: .02em; white-space: nowrap; color: #fff; }
.cover .t3 { position: absolute; top: 330px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 300; font-size: 36px; line-height: 1; letter-spacing: .03em; white-space: nowrap; color: #fff; }
.cover .rbn { position: absolute; height: 52px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 34px;
              text-align: center; border-radius: 9px; line-height: 46px; white-space: nowrap; padding: 0 18px; }
.cover .ccard { position: absolute; background: #fff; border: 3px solid #000; border-radius: 14px; padding: 12px 14px 12px; text-align: center; }
.cover .ccard svg { display: block; width: 100%; height: auto; margin-top: 4px; }
.cover .pill { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 26px; padding: 3px 12px 4px;
               border-radius: 6px; white-space: nowrap; line-height: 1.1; letter-spacing: .05em; }
.cover .cap { font-family: 'Oswald'; font-weight: 500; font-size: 26px; text-align: center; line-height: 1.1; white-space: nowrap; margin-top: 6px; }
.cover .cap b { color: ACCENT; }
.cover .mock { position: absolute; left: 764px; top: 404px; width: 186px; transform: rotate(3deg); border: 2px solid #000; box-shadow: 5px 5px 0 #000; background: #fff; z-index: 3; }
.cover .mock img { display: block; width: 100%; }
.cover .l1 { position: absolute; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; color: #fff; white-space: nowrap; text-align: center; line-height: 1; }
""".replace("ACCENT", ACCENT)

HERO_SIZE = 5               # the interval shown on the cover: a harmonic 5th, E up to B on the treble staff
HERO_LO = 0


def hero_extra(x_start, cwu, S, top, yb):
    """Bracket and size label next to the two heads (checked from the drawn geometry)."""
    cx = x_start + FX_HERO * cwu
    hw = HEAD_W["w"] * S
    xb = cx + hw / 2 + 1.1 * S
    bottom = top + 4 * S
    y_lo = bottom - HERO_LO * S / 2
    y_hi = bottom - (HERO_LO + HERO_SIZE - 1) * S / 2
    sw = 0.2 * S
    out = [f'<line class="brk" data-k="v" x1="{fx(xb)}" y1="{fx(y_hi)}" x2="{fx(xb)}" y2="{fx(y_lo)}" stroke="{ACCENT}" stroke-width="{fx(sw)}" stroke-linecap="square"/>',
           f'<line class="brk" data-k="t" x1="{fx(xb - 0.8 * S)}" y1="{fx(y_hi)}" x2="{fx(xb)}" y2="{fx(y_hi)}" stroke="{ACCENT}" stroke-width="{fx(sw)}"/>',
           f'<line class="brk" data-k="t" x1="{fx(xb - 0.8 * S)}" y1="{fx(y_lo)}" x2="{fx(xb)}" y2="{fx(y_lo)}" stroke="{ACCENT}" stroke-width="{fx(sw)}"/>']
    fs = 4.6 * S
    yc = (y_hi + y_lo) / 2
    out.insert(0, f'<rect class="brw" x="{fx(xb + 0.5 * S)}" y="{fx(top - 0.6 * S)}" width="{fx(8.4 * S)}" height="{fx(5.2 * S)}" fill="#fff"/>')
    out.append(f'<text class="brl" x="{fx(xb + 1.3 * S)}" y="{fx(yc + 0.405 * fs)}" font-family="Oswald" font-weight="700" font-size="{fx(fs)}" fill="{ACCENT}">{ORD[HERO_SIZE]}</text>')
    return "".join(out)


FX_HERO = 0.30


def hero_svg():
    notes = pair_notes(HERO_SIZE, HERO_LO, True, "H")
    for n_ in notes:
        n_["fx"] = FX_HERO
    cell = dict(num=1, notes=notes, size=HERO_SIZE)
    return cell_row_svg("treble", [cell], "cov:hero:0:none", 20.0, w=640.0, zone="none", numbers=False, topk=2.6, botk=2.6, extra=hero_extra)


def cover_body(mock_src, all_ws):
    letters = " ".join(span_letters("treble", HERO_LO, HERO_LO + HERO_SIZE - 1))
    card = (f'<div class="ccard chk" style="left:40px;top:396px;width:700px;height:318px"><span class="pill chk">COUNT BOTH NOTES</span>'
            f'{hero_svg()}<div class="cap chk">{letters} <b>=</b> {HERO_SIZE} letters <b>=</b> a {ORD[HERO_SIZE]}</div></div>')
    return (f'<div class="sq cover">'
            f'<div class="store chk">{BRAND}</div>'
            f'<div class="t1 chk">MUSIC INTERVALS</div><div class="t2 chk">WORKSHEETS</div><div class="t3 chk">Count · Name · Write the note above and below</div>'
            f'{card}<img class="mock" src="{mock_src}" style="position:absolute">'
            f'<div class="rbn chk" style="left:40px;top:742px;background:#000;color:#fff">NO PREP</div>'
            f'<div class="rbn chk" style="left:226px;top:742px;background:#fff;color:{ACCENT}">ANSWER KEYS</div>'
            f'<div class="l1 chk" style="top:818px;font-size:34px;font-weight:700;letter-spacing:.04em">TREBLE + BASS · HARMONIC + MELODIC</div>'
            f'<div class="l1 chk" style="top:868px;font-size:28px;font-weight:300;letter-spacing:.03em">2nds · 3rds · 4ths · 5ths · 6ths · 7ths · octaves</div>'
            f'<div class="band chk" data-edge="1">GRADES 6–9 <em>·</em> {NWS} WORKSHEETS <em>·</em> {TOTAL_PAGES} PAGES</div></div>')


INSIDE_ITEMS = [f"{NWS} worksheets: count the lines and spaces, name the interval, draw the note above or below",
                "2nds to octaves on the treble staff and the bass staff, harmonic and melodic",
                "Spot the mistake and mixed review pages",
                "Student guide with four worked examples", "Reference: every size from a 2nd to an octave on both staves", "Teacher notes",
                f"Answer keys for every worksheet (pages {P_KEY0}–{P_TERMS - 1})", "Terms of use and rating page"]


def cover_page(mock_src, all_ws):
    inside = "".join(f"<li>{x}</li>" for x in INSIDE_ITEMS)
    return (f'<section class="page pcover"><div class="sqwrap">{cover_body(mock_src, all_ws)}</div>'
            f'<div class="inside"><h3>Inside · {TOTAL_PAGES} pages</h3><ul>{inside}</ul></div></section>')


def shot(src, width, label=""):
    lab = f'<div class="lbl chk">{label}</div>' if label else ""
    return f'<div style="width:{width}px"><div class="shot chk"><img src="{src}"></div>{lab}</div>'


PREVIEW_PICKS = [("r", 0), ("w", 2), ("w", 7), ("w", 9)]


def preview_square_1(img):
    picks = [PREVIEW_PICKS[i][1] for i in (1, 2, 3)]
    short = {2: "4ths and 5ths", 7: "Spot the mistake", 9: "Write the note above"}
    shots = "".join(shot(img[i], 284, f"{n} · {short[n]}") for i, n in enumerate(picks))
    lv = [f'<div><b style="font-weight:700">{n}</b> · {escape(WS_TITLE[n])}</div>' for n in range(1, NWS + 1)]
    half = NWS // 2
    cols = (f'<div style="display:grid;grid-template-columns:auto auto;column-gap:30px;font-family:Oswald;font-weight:300;font-size:22px;line-height:1.3;white-space:nowrap">'
            f'<div>{"".join(lv[:half])}</div><div>{"".join(lv[half:])}</div></div>')
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:24px">{NWS} interval worksheets</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:10px">Real student pages: count, name and draw intervals</div>'
        f'<div style="display:flex;gap:38px;margin-top:26px">{shots}</div>'
        f'<div class="chk" style="margin-top:26px">{cols}</div>'
        f'<div class="band chk" data-edge="1">{NWS} worksheets <em>·</em> {TOTAL_PAGES} pages <em>·</em> grades 6–9</div></div>')


def preview_square_2(img):
    pair = "".join(shot(img[i], 430, lab) for i, lab in ((0, "Interval reference"), (1, "Student guide")))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:24px">Two pages to keep handy</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:10px">Every size from a 2nd to an octave, treble and bass</div>'
        f'<div style="display:flex;gap:56px;margin-top:30px">{pair}</div>'
        f'<div class="band chk" data-edge="1">Teacher notes <em>·</em> reference <em>·</em> answer keys</div></div>')


SAMPLE_WS = [1, 3, 6, 7, 9, 11]
PV_TITLE = {6: "Bass staff: 6ths to octaves", 11: "Note above or below"}


def sample_svgs(all_ws, n, S=5.0, w=410.0):
    ws = all_ws[n]
    wid = ws["id"]
    out = ""
    for pi, part in enumerate(ws["parts"][:2]):
        idx = list(range(4))
        clef = part["rowclef"][0]
        if part["kind"] == "draw":
            cells = [draw_key_cell(part, i) for i in idx]
            out += cell_row_svg(clef, cells, f"sm:{wid}:{pi}:0:key", S, w=w, zone="key", numbers=False)
        else:
            cells = part_cells(part)[:4]
            out += cell_row_svg(clef, cells, f"sm:{wid}:{pi}:0:{part['zone']}", S, w=w, zone=part["zone"], numbers=False)
    return out


def preview_square_3(all_ws):
    cards = []
    for n in SAMPLE_WS:
        cards.append(f'<div class="lcard chk"><div class="ct"><span class="chk"><b>{n}</b> · {escape(PV_TITLE.get(n, WS_TITLE[n]))}</span></div>{sample_svgs(all_ws, n)}</div>')
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:62px;margin-top:20px">{len(SAMPLE_WS)} of the {NWS} worksheets</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:8px">A few bars from each: harmonic, melodic, spot the mistake, draw the note</div>'
        f'<div style="display:grid;grid-template-columns:430px 430px;gap:30px 20px;margin-top:26px;justify-content:center">{"".join(cards)}</div>'
        f'<div class="band chk" data-edge="1">Treble <em>·</em> bass <em>·</em> keys included</div></div>')


# ------------------------------------------------------------------ pages + listing files
def full_pages(all_ws):
    pages = [cover_page("mock.png", all_ws), teacher_page(all_ws), guide_page(), ref_page()]
    pages += [ws_page(all_ws[n]) for n in range(1, NWS + 1)]
    pages += [key_page(i, all_ws) for i in range(NKEY)]
    pages.append(terms_page())
    return pages


def preview_pages(all_ws):
    return [ref_page(True) if k == "r" else ws_page(all_ws[n], True) for k, n in PREVIEW_PICKS]


PAGE_LIST = [
    ("Cover", 1),
    ("Teacher notes with a worksheet guide", 1),
    ("Student guide: counting intervals, harmonic and melodic, with four worked examples", 1),
    ("Reference: every size from a 2nd to an octave on the treble and bass staff", 1),
    ("Worksheets 1–6: count and name intervals on the treble staff and the bass staff", 6),
    ("Worksheets 7–8: spot the mistake; name intervals on both staves", 2),
    ("Worksheets 9–12: write the note above or below; mixed review", 4),
    ("Answer keys (draw-the-note keys show the notes)", NKEY),
    ("Terms of use, credits and rating page", 1),
]
assert sum(n for _, n in PAGE_LIST) == TOTAL_PAGES


def desc_text():
    ladder = "  ".join(f"{n}. {WS_TITLE[n]}" for n in range(1, NWS + 1))
    included = "\n".join(f"• {lab} ({n} page{'s' if n != 1 else ''})" for lab, n in PAGE_LIST)
    return f"""Do your students guess at intervals? These interval worksheets teach one reliable method: count every line and space from the lower note to the higher note, counting both notes. C up to E is a 3rd. Music Intervals Worksheets has {NWS} print-and-go worksheets on the treble and bass staff: students count and name intervals from 2nds to octaves, check printed sizes, and draw the note above or below a given note. Intervals appear two ways, harmonic (two notes played together) and melodic (one after the other). Low-prep theory practice for general music, band, orchestra and chorus, grades 6–9.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
{included}

THE {NWS} WORKSHEETS
{ladder}

HOW IT WORKS
Teach the counting method with the student guide (four worked examples and a line-and-space shortcut), hand out a worksheet, and check with the answer key. Each page has a name and date line and is built for one class period, a bell ringer, homework or a sub plan. The reference page shows every size from a 2nd to an octave on both staves.

GOOD TO KNOW
• Interval size only (2nd, 3rd, 4th, 5th, 6th, 7th, octave). All notes are natural notes: no sharps, flats or key signatures, so there are no major, minor or perfect names.
• Harmonic intervals use whole notes; melodic intervals use quarter notes. At most one ledger line above or below the staff. Letter names are not needed.
• Draw-the-note answer keys show the second note on a staff. Print in black and white.
• Students should already know the lines and spaces of the treble and bass staff. No songs, lyrics or copyrighted characters."""


def upload_md():
    included = "\n".join(f"• {lab} ({n} page{'s' if n != 1 else ''})" for lab, n in PAGE_LIST)
    return f"""# UPLOAD: {TITLE} (TpT 181)

These fields follow the order of TpT's "Add a resource" form. Evergreen item: list any time. Follow-on to the theory worksheets (note naming 043 and 164, ledger lines 168, alto clef 177, accidentals 178).

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL_PAGES} pages, US Letter.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages (no answer key page).

## 1. Title

```
{UPLOAD_TITLE}
```

## 2. Description

```
{desc_text()}

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this resource. Follow the Hudson Beat store for new music resources every week.
```

## 3. Grades

6, 7, 8, 9

## 4. Subjects

- Music
- Instrumental Music

## 5. Resource type (tags)

- Worksheets
- Printables
- Activities
- Homework

## 6. Price

${PRICE} (evergreen)

## 7. Page list (must total the PDF: {TOTAL_PAGES} pages)

{included}
"""


def tpt_json():
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": ["6th-grade", "7th-grade", "8th-grade", "9th-grade"],
        "subjects": ["Music", "Instrumental Music"],
        "tags": ["Worksheets", "Printables", "Activities", "Homework"],
        "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }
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




# ------------------------------------------------------------------ checks
NUM = r"(-?[\d.]+)"
RX_SVG = re.compile(r'<svg class="ns" data-ctx="([^"]*)" data-s="([\d.]+)"[^>]*viewBox="0 0 ([\d.]+) ([\d.]+)"[^>]*>(.*?)</svg>', re.S)
RX_SL = re.compile(rf'<line class="sl" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_CLEF = re.compile(rf'<text class="clef" x="{NUM}" y="{NUM}" font-family="Bravura" font-size="{NUM}"[^>]*>&#x([0-9A-F]+);</text>')
RX_NT = re.compile(r'<g class="nt"(?: data-item="(\w+)")?>(.*?)</g>', re.S)
RX_LED = re.compile(rf'<line class="led" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_HEAD = re.compile(rf'<text class="head" x="{NUM}" y="{NUM}" font-family="Bravura" font-size="{NUM}"[^>]*>&#x([0-9A-F]+);</text>')
RX_STEM = re.compile(rf'<line class="stem" data-dir="(up|down)" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_BAR = re.compile(rf'<line class="bar" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_BARF = re.compile(rf'<line class="barf" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_NUMT = re.compile(rf'<text class="num" x="{NUM}" y="{NUM}"[^>]*font-size="{NUM}">(\d+)</text>')
RX_AL = re.compile(rf'<line class="al" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_AZ = re.compile(rf'<rect class="az" x="{NUM}" y="{NUM}" width="{NUM}" height="{NUM}" fill="#fff"/>')
RX_LAB = re.compile(rf'<text class="(pl|dl|kl|cp)" data-size="(\d)"(?: data-dir="(\w+)")? x="{NUM}" y="{NUM}" text-anchor="middle" font-family="Oswald" '
                    rf'font-weight="(\d+)" font-size="{NUM}" fill="[^"]*">([^<]*)</text>')
RX_BRK = re.compile(rf'<line class="brk" data-k="(v|t)" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_BRL = re.compile(rf'<text class="brl" x="{NUM}" y="{NUM}" font-family="Oswald" font-weight="700" font-size="{NUM}" fill="[^"]*">([^<]*)</text>')

LINE_LETTERS = {"treble": "EGBDF", "bass": "GBDFA"}      # bottom to top
SPACE_LETTERS = {"treble": "FACE", "bass": "ACEG"}
ANCHOR = {"treble": ("G", 4), "bass": ("F", 3)}           # G clef -> G4, F clef -> F3
WANT_ANCHOR_STEP = {"treble": 2, "bass": 6}


def overlap(a, b, pad=0.0):
    return not (a[2] + pad <= b[0] or b[2] + pad <= a[0] or a[3] + pad <= b[1] or b[3] + pad <= a[1])


def anchor_dn_from_clef(clef, off):
    letter, octave = ANCHOR[clef]
    return octave * 7 + LETTERS.index(letter) + off


def txt_box(x, y, fs, text):
    wd = 0.6 * fs * len(text)
    return (x - wd / 2, y - 0.8 * fs, x + wd / 2, y + 0.2 * fs)


def parse_svg(body, S, w, h, ctx):
    """Parse one rendered staff. Returns (cells, errors). Every letter, octave, head type and staff position is recomputed from drawn geometry only.
    cells: list of dict(num, clef, notes=[dict(sfx, step, head, letter, dn, cx, nled)], labels=[dict(cls, size, dir, text)], size, mode)."""
    errs = []
    lines = [float(m.group(2)) for m in RX_SL.finditer(body)]
    if len(lines) != 5:
        return [], [f"{ctx}: {len(lines)} staff lines"], {}
    if any(abs((lines[i + 1] - lines[i]) - S) > 0.02 for i in range(4)):
        errs.append(f"{ctx}: staff line spacing is not {S}")
    bottom, top = max(lines), min(lines)
    cm = RX_CLEF.search(body)
    if not cm:
        return [], [f"{ctx}: no clef"], {}
    clef = GLYPH_CLEF.get(int(cm.group(4), 16))
    if clef is None:
        return [], [f"{ctx}: unknown clef glyph"], {}
    cx0, cy = float(cm.group(1)), float(cm.group(2))
    anchor_step = round((bottom - cy) / (S / 2))
    if abs((bottom - cy) / (S / 2) - anchor_step) > 0.02 or anchor_step != WANT_ANCHOR_STEP[clef]:
        errs.append(f"{ctx}: {clef} clef is drawn on step {(bottom - cy) / (S / 2):.2f}, must be {WANT_ANCHOR_STEP[clef]}")
    clef_box = (cx0, cy - CLEF_UP[clef] * 4 * S / 1000, cx0 + CLEF_W[clef] * 4 * S / 1000, cy + CLEF_DN[clef] * 4 * S / 1000)
    if clef_box[1] < 0 or clef_box[3] > h or clef_box[0] < 0:
        errs.append(f"{ctx}: clef clipped by the drawing edge")
    kind, zone = ctx.split(":")[0], ctx.split(":")[-1]
    want_nums = kind in ("ws", "kd")
    bars = sorted(float(m.group(1)) for m in RX_BAR.finditer(body))
    barf = [float(m.group(1)) for m in RX_BARF.finditer(body)]
    nums = [(float(m.group(1)), float(m.group(2)), float(m.group(3)), int(m.group(4))) for m in RX_NUMT.finditer(body)]
    ncell = len(bars)
    als = [tuple(float(m.group(i)) for i in range(1, 5)) for m in RX_AL.finditer(body)]
    azs = [tuple(float(m.group(i)) for i in range(1, 5)) for m in RX_AZ.finditer(body)]
    if len(barf) != 1 or ncell < 1 or (want_nums and len(nums) != ncell) or (not want_nums and nums):
        errs.append(f"{ctx}: bars/final bar/numbers mismatch ({len(bars)}/{len(barf)}/{len(nums)})")
    if zone in ("ans", "spot") and (len(als) != ncell or len(azs) != ncell):
        errs.append(f"{ctx}: {len(als)} answer lines, {len(azs)} answer zones for {ncell} cells")
    labs = []
    for m in RX_LAB.finditer(body):
        cls, size, d, lx, ly, wt, fs, text = m.group(1), int(m.group(2)), m.group(3), float(m.group(4)), float(m.group(5)), int(m.group(6)), float(m.group(7)), m.group(8)
        k = sum(1 for b in bars[:-1] if b < lx)
        if cls in ("pl", "cp"):
            if text != size_word(size):
                errs.append(f"{ctx}: label '{text}' does not match its size {size}")
        elif text != lab_text(size, d):
            errs.append(f"{ctx}: label '{text}' does not match size {size} {d}")
        labs.append(dict(cls=cls, size=size, dir=d, text=text, k=k, box=txt_box(lx, ly, fs, text)))
    if zone == "spot" and sum(1 for L in labs if L["cls"] == "pl") != ncell:
        errs.append(f"{ctx}: printed sizes missing")
    if zone == "draw" and sum(1 for L in labs if L["cls"] == "dl") != ncell:
        errs.append(f"{ctx}: draw labels missing")
    if zone == "key" and sum(1 for L in labs if L["cls"] == "kl") != ncell:
        errs.append(f"{ctx}: key labels missing")
    if zone == "cap" and sum(1 for L in labs if L["cls"] == "cp") != ncell:
        errs.append(f"{ctx}: captions missing")
    nts = list(RX_NT.finditer(body))
    groups, order = {}, []
    allboxes = []
    for nt in nts:
        b = nt.group(2)
        item = nt.group(1) or ""
        mi = re.fullmatch(r"(\d+)([ab])", item)
        if not mi:
            errs.append(f"{ctx}: note without a cell item id")
            continue
        cnum, sfx = int(mi.group(1)), mi.group(2)
        hm = RX_HEAD.search(b)
        head = GLYPH_HEAD.get(int(hm.group(4), 16))
        if head is None:
            errs.append(f"{ctx}: unknown notehead glyph")
            continue
        hx, hy = float(hm.group(1)), float(hm.group(2))
        if abs(float(hm.group(3)) - 4 * S) > 0.01:
            errs.append(f"{ctx}: notehead size")
        offf = (cy - hy) / (S / 2)
        if abs(offf - round(offf)) > 0.02:
            errs.append(f"{ctx}: notehead off the grid ({offf})")
        off = round(offf)
        dn = anchor_dn_from_clef(clef, off)
        letter = LETTERS[dn % 7]
        step = round((bottom - hy) / (S / 2))
        if not LO <= step <= HI:
            errs.append(f"{ctx}: note at step {step} is outside the one-ledger-line range")
        if 0 <= step <= 8:
            want = LINE_LETTERS[clef][step // 2] if step % 2 == 0 else SPACE_LETTERS[clef][step // 2]
            if want != letter:
                errs.append(f"{ctx}: staff-position strings say {want}, geometry says {letter}")
        hw = HEAD_W[head] * S
        head_box = (hx, hy - 0.5 * S, hx + hw, hy + 0.5 * S)
        need = set(range(-2, step - 1, -2)) if step < 0 else set()
        if step > 8:
            need |= set(range(10, step + 1, 2))
        got, boxes = [], [head_box]
        for lm in RX_LED.finditer(b):
            x1, y1, x2, y2 = (float(lm.group(i)) for i in range(1, 5))
            if abs(y1 - y2) > 0.01:
                errs.append(f"{ctx}: tilted ledger line")
            if not (x1 <= hx - 0.2 * S and x2 >= hx + hw + 0.2 * S):
                errs.append(f"{ctx}: ledger line does not cover the notehead")
            if x2 - x1 > hw + 1.0 * S:
                errs.append(f"{ctx}: ledger line too long")
            if abs((x1 + x2) / 2 - (hx + hw / 2)) > 0.05:
                errs.append(f"{ctx}: ledger line not centred on its notehead")
            e = (bottom - y1) / (S / 2)
            got.append(round(e))
            if abs(e - round(e)) > 0.02:
                errs.append(f"{ctx}: ledger line off grid")
            boxes.append((x1, y1 - 0.08 * S, x2, y1 + 0.08 * S))
            if y1 < 0 or y1 > h:
                errs.append(f"{ctx}: ledger line outside the drawing")
        if sorted(got) != sorted(need):
            errs.append(f"{ctx}: ledger lines {sorted(got)} but note at step {step} needs {sorted(need)}")
        sm = RX_STEM.search(b)
        if head == "w":
            if sm:
                errs.append(f"{ctx}: whole note has a stem")
        elif not sm:
            errs.append(f"{ctx}: quarter note has no stem")
        else:
            d, x1, y1, x2, y2 = sm.group(1), *(float(sm.group(i)) for i in range(2, 6))
            want_dir = "up" if step < 4 else "down"
            if d != want_dir:
                errs.append(f"{ctx}: stem {d} at step {step}, should be {want_dir}")
            if abs(x1 - x2) > 0.01:
                errs.append(f"{ctx}: stem not vertical")
            mid_y = bottom - 4 * (S / 2)
            if d == "up":
                if not abs(x1 - (hx + hw)) <= 0.13 * S:
                    errs.append(f"{ctx}: up-stem not on the right edge of the head")
                length = y1 - y2
                if abs(y1 - (hy - 0.168 * S)) > 0.05:
                    errs.append(f"{ctx}: up-stem does not start at the head")
                if y2 > mid_y + 0.05:
                    errs.append(f"{ctx}: up-stem does not reach the middle line")
            else:
                if not abs(x1 - hx) <= 0.13 * S:
                    errs.append(f"{ctx}: down-stem not on the left edge of the head")
                length = y2 - y1
                if abs(y1 - (hy + 0.168 * S)) > 0.05:
                    errs.append(f"{ctx}: down-stem does not start at the head")
                if y2 < mid_y - 0.05:
                    errs.append(f"{ctx}: down-stem does not reach the middle line")
            if length < 3.5 * S - 0.05:
                errs.append(f"{ctx}: stem shorter than 3.5 spaces")
            if min(y1, y2) < 0 or max(y1, y2) > h:
                errs.append(f"{ctx}: stem leaves the drawing")
            boxes.append((min(x1, x2) - 0.07 * S, min(y1, y2), max(x1, x2) + 0.07 * S, max(y1, y2)))
        if hy - 0.6 * S < 0 or hy + 0.6 * S > h:
            errs.append(f"{ctx}: notehead clipped by the drawing edge")
        if cnum not in groups:
            groups[cnum] = []
            order.append(cnum)
        groups[cnum].append(dict(sfx=sfx, step=step, head=head, letter=letter, dn=dn, cx=hx + hw / 2, hy=hy, nled=len(got), boxes=boxes, hx=hx))
        allboxes += boxes
    if len(order) != ncell:
        errs.append(f"{ctx}: {len(order)} cells with notes but {ncell} bars")
    cells = []
    for k, cnum in enumerate(order):
        nl = sorted(groups[cnum], key=lambda n_: n_["sfx"])
        if want_nums and k < len(nums) and nums[k][3] != cnum:
            errs.append(f"{ctx}: cell {k + 1} is numbered {nums[k][3]} but holds the notes of item {cnum}")
        left_bar = bars[k - 1] if k > 0 else clef_box[2]
        right_bar = bars[k] if k < len(bars) else 1e9
        harmonic = len(nl) == 2 and all(n_["head"] == "w" for n_ in nl)
        for n_ in nl:
            for bx in n_["boxes"]:
                if bx[2] > right_bar - PAD_PT:
                    errs.append(f"{ctx}: item {cnum} runs into (or is within {PAD_PT}pt of) the barline after it")
                if bx[0] < left_bar + PAD_PT:
                    errs.append(f"{ctx}: item {cnum} is within {PAD_PT}pt of the barline or clef before it")
        if len(nl) == 2:
            a, b2 = nl
            heads = {a["head"], b2["head"]}
            if len(heads) != 1:
                errs.append(f"{ctx}: item {cnum} mixes whole and quarter notes")
            if harmonic:
                lo_, hi_ = (a, b2) if a["step"] < b2["step"] else (b2, a)
                if a["step"] == b2["step"]:
                    errs.append(f"{ctx}: item {cnum}: two identical notes")
                size_ = abs(a["step"] - b2["step"]) + 1
                hwid = HEAD_W["w"] * S
                if size_ == 2:
                    if abs((hi_["cx"] - lo_["cx"]) - hwid) > 0.05:
                        errs.append(f"{ctx}: item {cnum}: the heads of a 2nd must sit side by side, lower note on the left")
                elif abs(a["cx"] - b2["cx"]) > 0.05:
                    errs.append(f"{ctx}: item {cnum}: harmonic notes are not stacked")
            else:
                if not b2["cx"] > a["cx"] + HEAD_W["q"] * S:
                    errs.append(f"{ctx}: item {cnum}: melodic notes not in order left to right")
                if any(overlap(x, y, PAD_PT) for x in a["boxes"] for y in b2["boxes"]):
                    errs.append(f"{ctx}: item {cnum}: the two notes are closer than {PAD_PT}pt")
        elif len(nl) != 1:
            errs.append(f"{ctx}: item {cnum} has {len(nl)} notes")
        size = abs(nl[0]["step"] - nl[1]["step"]) + 1 if len(nl) == 2 else None
        mode = ("H" if harmonic else "M") if len(nl) == 2 else None
        cells.append(dict(num=cnum, clef=clef, notes=nl, size=size, mode=mode, labels=[L for L in labs if L["k"] == k]))
    glyphs = list(allboxes) + [clef_box] + [(bx - 0.08 * S, top, bx + 0.08 * S, top + 4 * S) for bx in bars] + [(bx - 0.25 * S, top, bx + 0.25 * S, top + 4 * S) for bx in barf]
    for nx, ny, nfs, nval in nums:
        nb = (nx, ny - nfs * 0.8, nx + 0.62 * nfs * len(str(nval)), ny)
        for gx in glyphs:
            if overlap(nb, gx, PAD_PT):
                errs.append(f"{ctx}: cell number {nval} is closer than {PAD_PT}pt to a note, clef or barline")
                break
    for L in labs:
        for gx in allboxes + [clef_box]:
            if overlap(L["box"], gx, PAD_PT):
                errs.append(f"{ctx}: label '{L['text']}' closer than {PAD_PT}pt to notation")
                break
        lb = L["box"]
        if lb[0] < 0 or lb[2] > w or lb[3] > h + 0.5:
            errs.append(f"{ctx}: label '{L['text']}' leaves the drawing")
    # answer zones keep clear of notation and sit inside the drawing
    for k, (a, z) in enumerate(zip(als, azs)):
        zb = (z[0], z[1], z[0] + z[2], z[1] + z[3])
        if any(overlap(zb, bx) for bx in allboxes):
            errs.append(f"{ctx}: answer zone {k + 1} overlaps notation")
        if not (zb[0] <= a[0] and zb[2] >= a[2] and zb[1] <= a[1] <= zb[3]) or zb[3] > h + 0.01:
            errs.append(f"{ctx}: answer zone {k + 1} does not cover its answer line or leaves the drawing")
    # cover hero: the bracket and its size label are recomputed from the drawn heads
    if kind == "cov":
        brk = [(m.group(1), *(float(m.group(i)) for i in range(2, 6))) for m in RX_BRK.finditer(body)]
        brl = RX_BRL.search(body)
        c0 = cells[0] if cells else None
        if not c0 or c0["size"] is None or len(brk) != 3 or not brl:
            errs.append(f"{ctx}: bracket or label missing")
        else:
            ys = sorted(n_["hy"] for n_ in c0["notes"])
            vl = [b for b in brk if b[0] == "v"][0]
            if abs(min(vl[2], vl[4]) - ys[0]) > 0.05 or abs(max(vl[2], vl[4]) - ys[1]) > 0.05:
                errs.append(f"{ctx}: bracket does not run from head centre to head centre")
            right = max(n_["hx"] + HEAD_W["w"] * S for n_ in c0["notes"])
            if vl[1] < right + PAD_PT + 0.8 * S:
                errs.append(f"{ctx}: bracket too close to the heads")
            if brl.group(4) != ORD[c0["size"]]:
                errs.append(f"{ctx}: bracket label '{brl.group(4)}' but the drawn interval is a {ORD[c0['size']]}")
            lx, ly, lfs = float(brl.group(1)), float(brl.group(2)), float(brl.group(3))
            lbox = (lx, ly - 0.81 * lfs, lx + 0.6 * lfs * len(brl.group(4)), ly)
            if lbox[0] < vl[1] + PAD_PT or lbox[2] > w - 4 or lbox[1] < 0 or lbox[3] > h:
                errs.append(f"{ctx}: bracket label too close to the bracket or outside the drawing")
    return cells, errs, dict(h=h, S=S, w=w, clef=clef)


def verify_geometry_files(names):
    errs, nn = [], 0
    for fn in names:
        p = os.path.join(BUILD, fn)
        if not os.path.exists(p):
            errs.append(f"build/{fn} missing")
            continue
        for pm in RX_SVG.finditer(open(p).read()):
            ctx, S, w, h, body = pm.group(1), float(pm.group(2)), float(pm.group(3)), float(pm.group(4)), pm.group(5)
            cells, e, _ = parse_svg(body, S, w, h, ctx)
            errs += [f"{fn}: {x}" for x in e]
            nn += sum(len(c["notes"]) for c in cells)
    return errs, nn


def split_pages(html):
    return re.findall(r'<section class="page[^"]*"[^>]*>.*?</section>', html, re.S)


def page_text(p):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", p)).strip()


def verify_html():
    """Parse resource.html: recompute every drawn note, interval size and answer; compare with the keys, headings, claims and cross-references."""
    errs = []
    path = os.path.join(BUILD, "resource.html")
    if not os.path.exists(path):
        return ["build/resource.html missing"], 0, 0, {}
    html = open(path).read()
    pages = split_pages(html)
    facts = dict(pages=len(pages))
    if len(pages) != TOTAL_PAGES:
        errs.append(f"resource.html has {len(pages)} sections, expected {TOTAL_PAGES}")
    if re.search(r"&#x(E260|E261|E262);", html):
        errs.append("a sharp, flat or natural sign is drawn: this product is natural notes only")
    if re.search(r'class="sl"[^>]*>', html) and "keysig" in html:
        errs.append("key signature found")
    nn = nk = 0
    parts = {}          # (n, letter) -> dict(zone, rows=[(clef, cells)])
    keycells = {}       # (n, letter) -> {num: cell}  (draw keys)
    kc = {}             # (n, letter) -> {item: ans}
    key_pages, ws_pages = {}, {}
    all_cells = []
    for pi, pg in enumerate(pages, 1):
        for pm in RX_SVG.finditer(pg):
            ctx, S, w, h, body = pm.group(1), float(pm.group(2)), float(pm.group(3)), float(pm.group(4)), pm.group(5)
            cells, e, geo = parse_svg(body, S, w, h, ctx)
            errs += [f"page {pi}: {x}" for x in e]
            nn += sum(len(c["notes"]) for c in cells)
            all_cells += [c for c in cells if c["size"] is not None]
            pr = ctx.split(":")
            if pr[0] == "ws":
                n, letter, r, zone = int(pr[1][1:]), pr[2], int(pr[3]), pr[4]
                ws_pages.setdefault(n, pi)
                if ws_pages[n] != pi:
                    errs.append(f"worksheet {n} spans pages {ws_pages[n]} and {pi}")
                parts.setdefault((n, letter), dict(zone=zone, rows={}))["rows"][r] = (geo["clef"], cells)
            elif pr[0] == "kd":
                n, letter = int(pr[1][1:]), pr[2]
                key_pages.setdefault(n, set()).add(pi)
                for c in cells:
                    keycells.setdefault((n, letter), {})[c["num"]] = c
        for m in re.finditer(r'<div class="kc" data-ws="W(\d+)" data-part="([A-Z])" data-item="(\d+)" data-ans="(\w+)"><i>\d+</i><b>([^<]*)</b></div>', pg):
            n, letter, item, ans, shown = int(m.group(1)), m.group(2), int(m.group(3)), m.group(4), m.group(5)
            kc.setdefault((n, letter), {})[item] = ans
            key_pages.setdefault(n, set()).add(pi)
            if shown != ("OK" if ans == "OK" else ORD[int(ans)]):
                errs.append(f"key page {pi}: shown answer '{shown}' disagrees with data-ans {ans}")
    wsd = make_all()
    ws_info = {}
    for n in range(1, NWS + 1):
        ws = wsd[n]
        sizes, modes, clefs, dirs = set(), set(), set(), set()
        for spec in ws["parts"]:
            L = spec["letter"]
            pd_ = parts.get((n, L))
            if not pd_:
                errs.append(f"worksheet {n} part {L}: not drawn")
                continue
            cells = []
            for r in sorted(pd_["rows"]):
                clef, cs = pd_["rows"][r]
                if clef != spec["rows"][r]:
                    errs.append(f"worksheet {n} part {L} row {r + 1}: clef {clef}, expected {spec['rows'][r]}")
                clefs.add(clef)
                cells += [(clef, c) for c in cs]
            if [c["num"] for _, c in cells] != list(range(1, spec["n"] + 1)):
                errs.append(f"worksheet {n} part {L}: cell numbers are not 1..{spec['n']}")
            expect_zone = spec["zone"]
            if pd_["zone"] != expect_zone:
                errs.append(f"worksheet {n} part {L}: zone {pd_['zone']}")
            for i, (clef, c) in enumerate(cells):
                kind = spec["kind"]
                if kind == "draw":
                    if len(c["notes"]) != 1 or c["notes"][0]["head"] != "q":
                        errs.append(f"worksheet {n} part {L} item {c['num']}: the empty staff must hold exactly the given quarter note")
                        continue
                    lab = [x for x in c["labels"] if x["cls"] == "dl"]
                    if len(lab) != 1:
                        errs.append(f"worksheet {n} part {L} item {c['num']}: draw label missing")
                        continue
                    g_ = c["notes"][0]["step"]
                    sz, d = lab[0]["size"], lab[0]["dir"]
                    ans = g_ + (sz - 1) * (1 if d == "above" else -1)
                    sizes.add(sz)
                    dirs.add(d)
                    modes.add("M")
                    if not LO <= ans <= HI:
                        errs.append(f"worksheet {n} part {L} item {c['num']}: the answer note would leave the one-ledger-line range")
                    if not 0 <= g_ <= 8:
                        errs.append(f"worksheet {n} part {L} item {c['num']}: given note is off the staff")
                    # key: drawn answer note recomputed
                    kcell = keycells.get((n, L), {}).get(c["num"])
                    if not kcell or len(kcell["notes"]) != 2:
                        errs.append(f"key for worksheet {n} part {L} item {c['num']}: missing")
                        continue
                    nk += 1
                    k1, k2 = kcell["notes"]
                    if kcell["clef"] != clef:
                        errs.append(f"key {n}{L}{c['num']}: key clef {kcell['clef']} differs from the worksheet clef {clef}")
                    if k1["step"] != g_:
                        errs.append(f"key {n}{L}{c['num']}: key's given note is step {k1['step']}, the worksheet's is {g_}")
                    if k2["step"] != ans:
                        errs.append(f"key {n}{L}{c['num']}: drawn answer is step {k2['step']}, a {size_word(sz)} {d} needs step {ans}")
                    kl = [x for x in kcell["labels"] if x["cls"] == "kl"]
                    if len(kl) != 1 or kl[0]["size"] != sz or kl[0]["dir"] != d:
                        errs.append(f"key {n}{L}{c['num']}: key label differs from the worksheet label")
                    if spec["dirs"] and d not in spec["dirs"]:
                        errs.append(f"worksheet {n} part {L}: direction {d} not allowed")
                    if abs(k2["step"] - k1["step"]) + 1 != sz:
                        errs.append(f"key {n}{L}{c['num']}: drawn interval is not a {size_word(sz)}")
                else:
                    if c["size"] is None:
                        errs.append(f"worksheet {n} part {L} item {c['num']}: needs two notes")
                        continue
                    sizes.add(c["size"])
                    modes.add(c["mode"])
                    if c["mode"] != mode_of(spec, i):
                        errs.append(f"worksheet {n} part {L} item {c['num']}: drawn as {c['mode']}, expected {mode_of(spec, i)}")
                    if kind == "size":
                        want = str(c["size"])
                    else:
                        pl = [x for x in c["labels"] if x["cls"] == "pl"]
                        if len(pl) != 1:
                            errs.append(f"worksheet {n} part {L} item {c['num']}: printed size missing")
                            continue
                        want = "OK" if pl[0]["size"] == c["size"] else str(c["size"])
                    got = kc.get((n, L), {}).get(c["num"])
                    nk += 1
                    if got != want:
                        errs.append(f"key {n}{L}{c['num']}: key says {got}, the drawn notes give {want}")
            if spec["kind"] == "spot":
                wrong = sum(1 for _, c in cells if [x for x in c["labels"] if x["cls"] == "pl"][0]["size"] != c["size"])
                if wrong != SPOT_WRONG:
                    errs.append(f"worksheet {n} part {L}: {wrong} printed sizes are wrong, claims say {SPOT_WRONG}")
            if spec["kind"] != "draw" and len(kc.get((n, L), {})) != spec["n"]:
                errs.append(f"key {n}{L}: {len(kc.get((n, L), {}))} answers for {spec['n']} items")
            if spec["kind"] == "draw" and len(keycells.get((n, L), {})) != spec["n"]:
                errs.append(f"key {n}{L}: {len(keycells.get((n, L), {}))} drawn answers for {spec['n']} items")
        ws_info[n] = dict(sizes=sizes, modes=modes, clefs=clefs, dirs=dirs)
        # claims about the worksheet
        if clefs != ws_clefs(ws):
            errs.append(f"worksheet {n}: clefs drawn {sorted(clefs)} differ from the tag claim {sorted(ws_clefs(ws))}")
        if sizes != set(ws_sizes(ws)):
            errs.append(f"worksheet {n}: sizes drawn {sorted(sizes)} differ from the data {ws_sizes(ws)}")
        if modes != ws_modes(ws):
            errs.append(f"worksheet {n}: modes drawn {sorted(modes)} differ from the data {sorted(ws_modes(ws))}")
        if n in TITLE_SIZES and sizes != TITLE_SIZES[n]:
            errs.append(f"worksheet {n}: title promises sizes {sorted(TITLE_SIZES[n])} but the page has {sorted(sizes)}")
        if n in TITLE_CLEF and clefs != {TITLE_CLEF[n]}:
            errs.append(f"worksheet {n}: title promises {TITLE_CLEF[n]} but the page has {sorted(clefs)}")
        if n in TITLE_DIR and dirs != {TITLE_DIR[n]}:
            errs.append(f"worksheet {n}: title promises '{TITLE_DIR[n]}' but the page has {sorted(dirs)}")
        if n == 11 and dirs != {"above", "below"}:
            errs.append("worksheet 11: should have both above and below")
        if n in (8, 11, 12) and clefs != {"treble", "bass"}:
            errs.append(f"worksheet {n}: should use both clefs")
    # page cross-references
    for n in range(1, NWS + 1):
        if ws_pages.get(n) != ws_page_no(n):
            errs.append(f"worksheet {n} is on page {ws_pages.get(n)}, layout says {ws_page_no(n)}")
        kp = key_pages.get(n, set())
        if kp != {key_page_of(n)}:
            errs.append(f"answer key for worksheet {n} is on pages {sorted(kp)}, layout says {key_page_of(n)}")
        if ws_pages.get(n):
            txt = page_text(pages[ws_pages[n] - 1])
            m = re.search(r"Answer key on page (\d+) · Page (\d+)", txt)
            if not m or int(m.group(1)) != sorted(kp)[0] or int(m.group(2)) != ws_pages[n]:
                errs.append(f"worksheet {n}: footer cross-reference '{m.group(0) if m else None}' disagrees with the real pages ({sorted(kp)}, {ws_pages[n]})")
            if f"{n}. {WS_TITLE[n]}" not in txt:
                errs.append(f"worksheet {n}: heading missing on page {ws_pages[n]}")
    keyp = [i for i, pg in enumerate(pages, 1) if 'class="lv ak"' in pg]
    if keyp != list(range(P_KEY0, P_TERMS)):
        errs.append(f"answer-key pages are {keyp}, claims say {P_KEY0}-{P_TERMS - 1}")
    guide = [i for i, pg in enumerate(pages, 1) if 'data-ex="' in pg]
    ref = [i for i, pg in enumerate(pages, 1) if "data-par=" in pg]
    if guide != [P_GUIDE] or ref != [P_REF]:
        errs.append(f"guide on {guide}, reference on {ref}; claims say {P_GUIDE} and {P_REF}")
    teach = page_text(pages[P_TEACH - 1])
    for n in range(1, NWS + 1):
        if f"{n} {WS_TITLE[n]} {WS_SKILL[n]} {ws_tag(wsd[n]).title()} {ws_page_no(n)}" not in teach:
            errs.append(f"teacher notes: worksheet {n} row does not show page {ws_page_no(n)}")
    if f"pages {P_KEY0}–{P_TERMS - 1}" not in teach:
        errs.append("teacher notes: answer key page range text missing")
    if f"page {P_GUIDE} has" not in teach or f"page {P_REF} shows" not in teach:
        errs.append("teacher notes: guide / reference page references missing")
    if f"{NWS} worksheets" not in teach:
        errs.append("teacher notes: worksheet count text missing")
    if f"{SPOT_WRONG} of the 12 printed sizes" not in teach:
        errs.append("teacher notes: spot-the-mistake count text missing")
    # guide examples and reference table, recomputed from the drawn notes
    gp = pages[P_GUIDE - 1]
    gcells = {}
    for pm in RX_SVG.finditer(gp):
        ctx = pm.group(1)
        if ctx.startswith("ex:"):
            cells, e, geo = parse_svg(pm.group(5), float(pm.group(2)), float(pm.group(3)), float(pm.group(4)), ctx)
            gcells[ctx.split(":")[1]] = (geo["clef"], cells)
    for m in re.finditer(r'<p data-ex="(\d)" data-letters="([A-G,]+)" data-size="(\d)">([^<]*)</p>', gp):
        eid, letters, size, text = m.group(1), m.group(2).split(","), int(m.group(3)), m.group(4)
        if eid not in gcells or not gcells[eid][1]:
            errs.append(f"guide example {eid}: no drawing")
            continue
        clef, cells = gcells[eid]
        c = cells[0]
        lo, hi = sorted(n_["step"] for n_ in c["notes"])
        dl = [LETTERS[anchor_dn_from_clef(clef, s - WANT_ANCHOR_STEP_FROM(clef)) % 7] for s in range(lo, hi + 1)]
        if c["size"] != size or dl != letters:
            errs.append(f"guide example {eid}: drawn interval is a {c['size']} with letters {dl}, text says {size} / {letters}")
        if f"{len(letters)} letters, so the size is {size}" not in text:
            errs.append(f"guide example {eid}: text disagrees with its numbers")
    if len(gcells) != len(EXAMPLES):
        errs.append("guide: not every example is drawn")
    rp = pages[P_REF - 1]
    seen = []
    for m in re.finditer(r'<tr data-size="(\d)" data-par="(same|mixed)" data-letters="([A-G]+)">', rp):
        s, par, letters = int(m.group(1)), m.group(2), m.group(3)
        seen.append(s)
        if len(letters) != s or letters[0] != "C" or letters[-1] != LETTERS[(s - 1) % 7]:
            errs.append(f"reference table: letters {letters} are not a {s}")
        if (par == "same") != (s % 2 == 1):
            errs.append(f"reference table: line/space rule wrong for {s}")
    if seen != SIZES:
        errs.append(f"reference table rows {seen}")
    refcells = []
    for pm in RX_SVG.finditer(rp):
        cells, e, geo = parse_svg(pm.group(5), float(pm.group(2)), float(pm.group(3)), float(pm.group(4)), pm.group(1))
        refcells.append(cells)
        if [c["size"] for c in cells] != SIZES:
            errs.append(f"reference row {pm.group(1)}: drawn sizes {[c['size'] for c in cells]}")
    if len(refcells) != 4:
        errs.append("reference page should draw four rows")
    # line/space shortcut: for every drawn interval, same kind of position iff the size is odd
    for c in all_cells:
        a, b = c["notes"]
        if ((a["step"] % 2) == (b["step"] % 2)) != (c["size"] % 2 == 1):
            errs.append(f"shortcut fails for item {c['num']}")
            break
    facts.update(ws_info=ws_info, ncells=len(all_cells))
    return errs, nn, nk, facts


def WANT_ANCHOR_STEP_FROM(clef):
    return WANT_ANCHOR_STEP[clef]


TITLE_SIZES = {1: {2, 3}, 2: {4, 5}, 3: {6, 7, 8}, 4: set(SIZES), 5: {2, 3, 4, 5}, 6: set(SIZES), 9: set(SIZES), 10: set(SIZES)}
TITLE_CLEF = {1: "treble", 2: "treble", 3: "treble", 4: "treble", 5: "bass", 6: "bass", 9: "treble", 10: "bass"}
TITLE_DIR = {9: "above", 10: "below"}


def verify_claims(facts):
    errs = []
    up = open(UPLOAD).read()
    for m in re.finditer(r"(\d+) print-and-go worksheets", up):
        if int(m.group(1)) != NWS:
            errs.append(f"UPLOAD.md says {m.group(1)} worksheets")
    if not re.search(rf"\b{NWS} print-and-go worksheets", up):
        errs.append("UPLOAD.md: worksheet count text missing")
    for m in re.finditer(r"\((\d+) pages, PDF", up):
        if int(m.group(1)) != facts["pages"]:
            errs.append("UPLOAD.md page count wrong")
    if f"`{SLUG}.pdf`, {facts['pages']} pages" not in up:
        errs.append("UPLOAD.md: PDF page count line missing")
    if "4 watermarked pages" not in up:
        errs.append("UPLOAD.md: preview page count text missing")
    if "6, 7, 8, 9" not in up or "grades 6–9" not in up:
        errs.append("UPLOAD.md: grade text missing")
    tj = json.load(open(TPT_JSON))
    if tj["grades"] != ["6th-grade", "7th-grade", "8th-grade", "9th-grade"]:
        errs.append("tpt.json grades differ from grades 6-9")
    if not re.search(r"2nds to octaves", up) or set(range(2, 9)) != {s for i in facts["ws_info"].values() for s in i["sizes"]}:
        errs.append("claim: sizes 2nd to octave must all appear")
    if not all(i["modes"] for i in facts["ws_info"].values()) or {m for i in facts["ws_info"].values() for m in i["modes"]} != {"H", "M"}:
        errs.append("claim: harmonic and melodic must both appear")
    if {c for i in facts["ws_info"].values() for c in i["clefs"]} != {"treble", "bass"}:
        errs.append("claim: treble and bass must both appear")
    cv = open(os.path.join(BUILD, "cover.html")).read()
    txt = page_text(cv)
    m = re.search(r"GRADES (\d)–(\d) · (\d+) WORKSHEETS · (\d+) PAGES", txt)
    if not m or (int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4))) != (6, 9, NWS, facts["pages"]):
        errs.append(f"cover band claims do not match: {m.group(0) if m else None}")
    for need in ("NO PREP", "ANSWER KEYS", "MUSIC INTERVALS", "WORKSHEETS", "TREBLE + BASS", "HARMONIC + MELODIC", "COUNT BOTH NOTES"):
        if need not in txt:
            errs.append(f"cover text missing {need}")
    letters = " ".join(span_letters("treble", HERO_LO, HERO_LO + HERO_SIZE - 1))
    if f"{letters} = {HERO_SIZE} letters = a {ORD[HERO_SIZE]}" not in txt:
        errs.append("cover caption does not match the hero interval")
    if len(letters.split()) != HERO_SIZE:
        errs.append("cover caption letter count")
    p1 = page_text(open(os.path.join(BUILD, "p1.html")).read())
    if f"{NWS} interval worksheets" not in p1 or f"{NWS} worksheets · {facts['pages']} pages · grades 6–9" not in p1:
        errs.append("preview 1 claims do not match")
    p3 = page_text(open(os.path.join(BUILD, "p3.html")).read())
    if f"{len(SAMPLE_WS)} of the {NWS} worksheets" not in p3:
        errs.append("preview 3 claim does not match")
    desc = up.split("## 2. Description")[1].split("## 3.")[0]
    for pat in ("treble and bass staff", "harmonic", "melodic", "no sharps, flats or key signatures", "At most one ledger line", "Harmonic intervals use whole notes; melodic intervals use quarter notes"):
        if pat not in desc:
            errs.append(f"UPLOAD.md description missing: {pat}")
    return errs
def verify_preview_html():
    errs = []
    p = os.path.join(BUILD, "preview.html")
    if not os.path.exists(p):
        return ["build/preview.html missing"]
    html = open(p).read()
    if html.count('class="wm"') != 4:
        errs.append("preview.html: expected 4 watermarks")
    if "svg.ns { position: relative; z-index: 2;" not in html:
        errs.append("preview.html: notation is not layered above the watermark")
    if re.search(r"\.wm \{[^}]*z-index: ([2-9])", html):
        errs.append("preview.html: watermark is above the answer zones")
    if 'class="kc"' in html or 'class="kl"' in html or "ANSWER KEY" in html.upper().replace("ANSWER KEY ON PAGE", ""):
        errs.append("preview.html: contains an answer key")
    return errs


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
   const svgs = [...document.querySelectorAll('.ccard svg, .strip svg, .lcard svg')].map(s => { const sr = s.getBoundingClientRect(); const par = s.closest('.ccard,.strip,.lcard').getBoundingClientRect();
      return { r: [sr.left, sr.top, sr.right, sr.bottom], p: [par.left, par.top, par.right, par.bottom] }; });
   const mk = document.querySelector('.mock'); const mock = mk ? R(mk) : null;
   const rbn = [...document.querySelectorAll('.rbn')].map(e => ({ r: R(e), fs: parseFloat(getComputedStyle(e).fontSize), txt: e.textContent, sw: e.scrollWidth, cw: e.clientWidth }));
   const blk = document.querySelector('.blk') ? R(document.querySelector('.blk')) : null;
   const hero = [...document.querySelectorAll('.ccard,.strip')].map(R);
   return { band, chk, shots, svgs, mock, rbn, blk, hero, wm: document.querySelectorAll('.swm,.wm').length }; })); }
 console.log(JSON.stringify(out)); await b.close(); })();
"""



def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(line.split()[0], line.split()[-5]) for line in out]


def load_json(name):
    return json.load(open(os.path.join(TPT, name)))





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
            if r_[0] < p[0] + 12 or r_[2] > p[2] - 12 or r_[1] < p[1] + 8 or r_[3] > p[3] - 8:
                errs.append(f"{nm}: a notation drawing is closer than 12px to its card edge or wider than it")
        if m["wm"]:
            errs.append(f"{nm}: extra watermark layer on top of the (already watermarked) page shots")
        if nm == "cover.html":
            mock = m["mock"]
            others = [c["r"] for c in chk if not c["edge"] and (c["cls"].startswith(("ccard", "strip", "t1", "t2", "t3", "rbn", "store")) or " ccard" in c["cls"] or " strip" in c["cls"])]
            for o in others:
                if overlap(mock, o, 8):
                    errs.append(f"cover: page mockup overlaps or sits within 8px of {o}")
            if mock[2] > 976 or mock[3] > band - 10:
                errs.append(f"cover: page mockup too close to the edge or band ({mock})")
            for rb in m["rbn"]:
                if rb["sw"] > rb["cw"] + 1:
                    errs.append(f"cover: callout '{rb['txt']}' clipped")
                if rb["fs"] < 30:
                    errs.append(f"cover: callout '{rb['txt']}' text too small")
    return errs



PDF_FONTS_DEF = None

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
    if not os.path.exists(os.path.join(BUILD, "mock.png")) or len(rd.pages[0].images) < 1:
        errs.append("PDF page 1: the cover mock-up image is missing (broken image)")
    for i, pg in enumerate(rd.pages):
        t = (pg.extract_text() or "").upper().replace("\n", " ")
        n = i + 1
        if len(t.strip()) < 40:
            errs.append(f"PDF page {n} looks blank")
        if "PREVIEW" in t:
            errs.append(f"PDF page {n}: contains a watermark")
        if P_WS0 <= n < P_KEY0:
            d = n - P_WS0 + 1
            if f"{d}. {WS_TITLE[d].upper()}" not in t:
                errs.append(f"PDF page {n}: worksheet heading for {d} missing")
        if P_KEY0 <= n < P_TERMS and "ANSWER KEY" not in t:
            errs.append(f"PDF page {n}: answer key heading missing")
    prd = PdfReader(PREVIEW_PDF)
    for i in range(4):
        t = prd.pages[i].extract_text() or ""
        if t.count("PREVIEW") != 1:
            errs.append(f"preview PDF page {i + 1}: watermark appears {t.count('PREVIEW')} times, expected once")
        if "ANSWER KEY" in t.upper().replace("ANSWER KEY ON PAGE", ""):
            errs.append(f"preview PDF page {i + 1}: shows an answer key")
        k, n = PREVIEW_PICKS[i]
        if k == "w" and f"{n}. {WS_TITLE[n].upper()}" not in t.upper().replace("\n", " "):
            errs.append(f"preview PDF page {i + 1}: should be worksheet {n}")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        if Image.open(p).size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000")
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    else:
        tt = m.group(1).strip()
        if len(tt) > 80:
            errs.append(f"UPLOAD.md: title is {len(tt)} chars (max 80)")
        if not tt.startswith("Music Intervals"):
            errs.append("UPLOAD.md: title must lead with Music Intervals")
    for need in (f"${PRICE}", f"{TOTAL_PAGES} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    if re.search(r"hand-?checked|checked by hand|handmade|classroom-tested|best[- ]?seller|\bAI\b", up, re.I):
        errs.append("UPLOAD.md: forbidden claim wording")
    if re.search(r"\b1 (beats|pages|drills|notes|clefs|worksheets)\b", up):
        errs.append("UPLOAD.md: grammar '1 <plural>'")
    if re.search(r"christmas|halloween|thanksgiving|winter|december|holiday|autumn|fall\b", up, re.I):
        errs.append("UPLOAD.md: seasonal word in an evergreen item")
    sec = up.split("## 7. Page list")[1]
    nums = [int(x) for x in re.findall(r"\((\d+) pages?\)", sec)]
    if sum(nums) != len(rd.pages):
        errs.append(f"UPLOAD.md page list totals {sum(nums)}, PDF has {len(rd.pages)}")
    desc_nums = [int(x) for x in re.findall(r"\((\d+) pages?\)", up.split("## 2. Description")[1].split("## 3.")[0])]
    if sum(desc_nums) != len(rd.pages):
        errs.append(f"UPLOAD.md description list totals {sum(desc_nums)}, PDF has {len(rd.pages)}")
    tj = json.load(open(TPT_JSON))
    topts = load_json("TAG-OPTIONS.json")["options"]
    tags, subs = set(topts), set(load_json("SUBJECT-OPTIONS.json"))
    headings = set(TAG_HEADINGS)
    if not 1 <= len(tj["tags"]) <= 6 or any(t not in tags or t in headings for t in tj["tags"]):
        errs.append(f"tpt.json tags invalid (not entries, or headings): {tj['tags']}")
    if not 1 <= len(tj["subjects"]) <= 3 or any(s not in subs for s in tj["subjects"]):
        errs.append(f"tpt.json subjects invalid: {tj['subjects']}")
    if not 1 <= len(tj["grades"]) <= 4:
        errs.append("tpt.json grades must be 1-4")
    if tj.get("pages") != len(rd.pages):
        errs.append(f"tpt.json pages {tj.get('pages')} != {len(rd.pages)}")
    for slot, fn in tj["files"].items():
        if not os.path.exists(os.path.join(HERE, fn)):
            errs.append(f"tpt.json file {slot}: {fn} missing")
    if tj["price"] != PRICE:
        errs.append(f"tpt.json price should be {PRICE}")
    # accent must be rebuilt, never cached: the cover.html and resource.html carry the current ACCENT and no stale hex
    for fn in ("cover.html", "resource.html"):
        h = open(os.path.join(BUILD, fn)).read()
        if ACCENT.lower() not in h.lower():
            errs.append(f"build/{fn}: current accent {ACCENT} not found")
    return errs


TAG_HEADINGS = {"Audience", "Language", "Programs & Methods", "Programs", "Resource Type", "Theme", "Holiday", "Seasonal",
                "Classroom Decor", "Forms", "Hands-on Activities", "Instruction", "Student Assessment", "Student Practice",
                "Teacher Tools", "Supports", "Special Education", "Specialty", "Speech Therapy"}





def build():
    os.makedirs(BUILD, exist_ok=True)
    for fn in os.listdir(BUILD):                      # no cached rasters: everything below is rebuilt from the current ACCENT
        if fn.endswith((".png", ".pdf", ".html")):
            os.remove(os.path.join(BUILD, fn))
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS]:
        if os.path.exists(p):
            os.remove(p)
    all_ws = make_all()
    full = write("resource.html", html_doc(full_pages(all_ws), TITLE))
    prev = write("preview.html", html_doc(preview_pages(all_ws), "Preview"))
    extra = write("extra.html", html_doc([guide_page(True)], "Extra"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}, {"html": extra, "pdf": os.path.join(BUILD, "extra.pdf")}])
    for i in range(1, 5):
        subprocess.run(["pdftoppm", "-png", "-r", "150", "-f", str(i), "-l", str(i), "-singlefile", PREVIEW_PDF, os.path.join(BUILD, f"pv{i}")], check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "150", "-singlefile", os.path.join(BUILD, "extra.pdf"), os.path.join(BUILD, "pvx")], check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(ws_page_no(4)), "-l", str(ws_page_no(4)), "-singlefile", PDF,
                    os.path.join(BUILD, "mock")], check=True)
    render([{"html": full, "pdf": PDF}])  # second pass: page 1 now finds mock.png
    sq = [write("cover.html", sq_doc(cover_body("mock.png", all_ws))), write("p1.html", preview_square_1(["pv2.png", "pv3.png", "pv4.png"])),
          write("p2.html", preview_square_2(["pv1.png", "pvx.png"])), write("p3.html", preview_square_3(all_ws))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(), f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json ({TOTAL_PAGES} pages)")


def model_ok():
    if letter_of("treble", 0) != "E" or letter_of("treble", 4) != "B" or letter_of("bass", 0) != "G" or letter_of("bass", 6) != "F":
        return "bottom-line letters wrong"
    if letter_of("treble", -2) != "C" or letter_of("treble", 2) != "G" or letter_of("bass", 4) != "D":
        return "ledger / middle letters wrong"
    if abs(-2 - 0) + 1 != 3 or span_letters("treble", -2, 0) != list("CDE"):
        return "C up to E must be a 3rd"
    if CLEF_STEP != {"treble": 2, "bass": 6}:
        return "clef anchors wrong"
    if size_word(8) != "octave" or ORD[2] != "2nd" or set(WORD_SIZE.values()) != set(SIZES):
        return "size words"
    return True


def check():
    errs = []
    if model_ok() is not True:
        errs.append("music model: " + str(model_ok()))
    e2, nn, nk, facts = verify_html()
    errs += e2
    if facts:
        errs += verify_claims(facts)
    e3, n3 = verify_geometry_files(["cover.html", "p3.html"])
    errs += e3
    errs += verify_preview_html()
    errs += verify_pages_layout()
    errs += verify_squares()
    errs += verify_files()
    if os.path.exists(os.path.join(HERE, "QA.md")):
        errs.append("QA.md exists: remove it before the builder check (the QA agent writes it afterwards)")
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        sys.exit(1)
    print(f"CHECK OK: {NWS} worksheets; {nn} rendered notes recomputed from staff geometry (letter, octave, head type, stems, ledger lines, clef anchor, cells, answer zones, "
          f">= {PAD_PT:g} pt clearance of every note, numeral and label from its neighbours, the barline and the clef; harmonic 2nds side by side; +{n3} on cover/preview); "
          f"{nk} key entries recomputed from the drawn worksheets (interval sizes, spot-the-mistake verdicts, drawn answer notes); claims (pages, worksheets, clefs, sizes, modes, "
          f"directions, key page cross-references, guide examples, reference table, no accidentals) match the pages; pages inside margins; cover and previews: no overlaps, padding ok; "
          f"PDF {TOTAL_PAGES} Letter pages with the cover image, preview 4 (one watermark each, no key), fonts embedded; images 2000x2000; UPLOAD.md and tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
