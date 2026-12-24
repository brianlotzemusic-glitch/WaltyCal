#!/usr/bin/env python3
"""Ledger Lines Note Reading Worksheets (TpT 168): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify notes, answer keys, notation geometry, layout, clipping, pages, fonts and files

Structure copied from tpt/164-note-naming-speed-drills-level-2/gen.py (notation model, staff-row drawing, geometry checker).
Model: a note is a staff step in a clef. Step 0 is the bottom staff line, +1 per line/space upward (lines are even, spaces odd;
ledger lines are the even steps below 0 or above 8). The generator names a note from the clef's bottom-line pitch (treble E4, bass G2).
`--check` does not trust that: it parses the rendered HTML, recomputes every note name from the drawn geometry (the clef glyph's own
anchor pitch: G4 for the G clef, F3 for the F clef), verifies clef position, ledger lines (count, placement, length), stems, cells,
answer zones, then recomputes every answer-key entry from the DRAWN worksheet (letters, ledger-line counts, secret words,
spot-the-mistake verdicts, higher-note pairs, notes drawn in the draw-the-note keys) and compares it with the key.
Rendering: Playwright + Chromium (HTML/SVG -> PDF/PNG) with the OFL fonts in ../fonts. Bravura draws the notation.
"""
import json
import os
import random
import re
import subprocess
import sys
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "ledger-lines-note-reading-worksheets"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#B01E9B"   # fuchsia: not used by the covers 150-167 (greens, teals, blues, violets, aubergine, raspberry, reds, gold, olive, slate, copper)
LIGHT = "#F0A6E4"    # light tint of the accent for dots on the black band
TITLE = "Ledger Lines Note Reading Worksheets"
UPLOAD_TITLE = "Ledger Lines Note Reading Worksheets | Treble & Bass Clef | Grades 5-9 | Keys"
PRICE = "4.50"

# ------------------------------------------------------------------ music model
LETTERS = "CDEFGAB"
CLEFS = ["treble", "bass"]
CLEF_PREFIX = {"treble": "T", "bass": "B"}
CLEF_LABEL = {"treble": "Treble clef", "bass": "Bass clef"}
BOTTOM_LINE = {"treble": ("E", 4), "bass": ("G", 2)}
CLEF_GLYPH = {"treble": 0xE050, "bass": 0xE062}
CLEF_STEP = {"treble": 2, "bass": 6}
CLEF_W = {"treble": 671, "bass": 684}
GLYPH_CLEF = {v: k for k, v in CLEF_GLYPH.items()}
HEAD_GLYPH = 0xE0A4
HEAD_W = 1.18
TOPK, BOTK = 3.9, 3.6
S_WS = 5.8
COLS = 6
W = 540.0
ABOVE = list(range(9, 15))          # steps from the space above the top line to the third ledger line above
BELOW = list(range(-1, -7, -1))
LED12 = sorted(BELOW + ABOVE)
NWS = 6


def note_name(clef, step):
    letter, octave = BOTTOM_LINE[clef]
    dn = octave * 7 + LETTERS.index(letter) + step
    return LETTERS[dn % 7], dn // 7


def letter_of(clef, step):
    return note_name(clef, step)[0]


def n_ledger(step):
    if step < 0:
        return (-step) // 2
    if step > 8:
        return (step - 8) // 2
    return 0


def side_of(step):
    return "above" if step > 8 else "below"


def ledger_table():
    out = {}
    for c in CLEFS:
        out[c] = ([letter_of(c, -2 * k) for k in (1, 2, 3)], [letter_of(c, 8 + 2 * k) for k in (1, 2, 3)])
    return out


# ------------------------------------------------------------------ the 12 worksheets
WS_TITLE = {1: "Notes above the staff", 2: "Notes below the staff", 3: "Above and below: count the ledger lines",
            4: "Draw the note", 5: "Secret words", 6: "Spot the mistake"}
WS_SKILL = {1: "Name notes up to three ledger lines above.", 2: "Name notes up to three ledger lines below.",
            3: "Name notes and count their ledger lines.", 4: "Draw notes above and below the staff.",
            5: "Read ledger-line notes to spell words.", 6: "Check names; compare note heights."}
WORDS = {"treble": ["BADGE", "FACADE", "DECAF", "BEGGED", "BAGGED", "CAFE"],
         "bass": ["DEFACE", "FADED", "CAGED", "BEEF", "DEAF", "GAGGED"]}


def spread(rng, values, count, cols=COLS, extra=lambda lst: True):
    """`count` items covering `values` evenly; no equal neighbours, no equal item directly above (cols earlier)."""
    for _ in range(5000):
        lst = list(values) * (count // len(values)) + rng.sample(list(values), count % len(values))
        rng.shuffle(lst)
        if any(lst[i] == lst[i + 1] for i in range(count - 1)):
            continue
        if any(lst[i] == lst[i + cols] for i in range(count - cols)):
            continue
        if extra(lst):
            return lst
    raise RuntimeError("no spread")


def build_words(clef, rng):
    for _ in range(2000):
        items = []
        for wd in WORDS[clef]:
            steps = []
            for ch in wd:
                opts = [s for s in range(-6, 15) if letter_of(clef, s) == ch and (not steps or s != steps[-1])]
                ledg = [s for s in opts if s < 0 or s > 8]
                steps.append(rng.choice(ledg) if ledg and rng.random() < 0.85 else rng.choice(opts))
            items.append((wd, steps))
        allsteps = [s for _, st in items for s in st]
        n_led = sum(1 for s in allsteps if s < 0 or s > 8)
        if n_led >= 0.75 * len(allsteps) and any(s <= -4 for s in allsteps) and any(s >= 12 for s in allsteps):
            return items
    raise RuntimeError("words")


def build_ws(clef, n):
    rng = random.Random(f"ll168-{clef}-{n}")
    wid = f"{CLEF_PREFIX[clef]}{n}"
    parts = []
    if n in (1, 2):
        vals = ABOVE if n == 1 else BELOW
        sd = "above" if n == 1 else "below"
        parts.append(dict(letter="A", kind="name", items=spread(rng, vals, 24), zone="ans",
                          how=f"Write the letter name under each note. Count from the staff: the note is {sd} it."))
        parts.append(dict(letter="B", kind="draw", items=spread(rng, vals, 12), zone="draw",
                          how=f"Draw each note {sd} the staff. Add its ledger lines, and no more than you need. Use a whole note or a quarter note."))
    elif n == 3:
        parts.append(dict(letter="A", kind="name", items=spread(rng, LED12, 24), zone="ans",
                          how="Write the letter name under each note."))
        parts.append(dict(letter="B", kind="count", items=rng.sample(LED12, 12), zone="ans",
                          how="Count the ledger lines the note needs and write the number (0, 1, 2 or 3). A note just above or below the staff needs 0."))
    elif n == 4:
        parts.append(dict(letter="A", kind="draw", items=spread(rng, LED12, 30), zone="draw",
                          how="Draw the note named in each box, above or below the staff as shown. Add the ledger lines it needs."))
    elif n == 5:
        parts.append(dict(letter="A", kind="word", items=build_words(clef, rng), zone="ans",
                          how="Write the letter name under each note, then read the letters left to right to find the secret word."))
    else:
        items = spread(rng, LED12, 18)
        for _ in range(500):
            wrong = set(rng.sample(range(18), 8))
            if sum(1 for i in wrong if items[i] > 8) >= 3 and sum(1 for i in wrong if items[i] < 0) >= 3:
                break
        sp = []
        for i, s in enumerate(items):
            t = letter_of(clef, s)
            if i in wrong:
                d = rng.choice([-1, 1] if rng.random() < 0.7 else [-2, 2])
                p = letter_of(clef, s + d)
                sp.append((s, p))
            else:
                sp.append((s, t))
        parts.append(dict(letter="A", kind="spot", items=sp, zone="spot",
                          how="A name is printed under each note. If it is right, write OK on the line. If it is wrong, write the correct letter."))
        pairs = []
        while len(pairs) < 12:
            a, b = rng.sample(range(-6, 15), 2)
            if abs(a - b) > 4 or (0 <= a <= 8 and 0 <= b <= 8):
                continue
            if (a, b) in pairs or (b, a) in pairs:
                continue
            pairs.append((a, b))
        parts.append(dict(letter="B", kind="pair", items=pairs, zone="ans",
                          how="Which note is higher in each pair? Write 1 for the first note or 2 for the second."))
    return dict(id=wid, clef=clef, n=n, title=WS_TITLE[n], skill=WS_SKILL[n], parts=parts)


def make_all():
    return {(c, n): build_ws(c, n) for c in CLEFS for n in range(1, NWS + 1)}


# ------------------------------------------------------------------ notation drawing
def fx(v):
    return f"{v:.2f}"


def g(cp, x, y, size, cls="", fill="#000", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{fx(x)}" y="{fx(y)}" font-family="Bravura" font-size="{fx(size)}" fill="{fill}"{extra}>&#x{cp:X};</text>'


def stem_len(step, S):
    return max(3.5 * S, abs(step - 4) / 2 * S)


def staff_open(w, h, S, top, ctx, x0=2.0, x1=None):
    x1 = (w - 2) if x1 is None else x1
    out = [f'<svg class="ns" data-ctx="{ctx}" data-s="{S}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fx(w)} {fx(h)}" '
           f'width="{fx(w)}pt" height="{fx(h)}pt" style="display:block">']
    for k in range(5):
        y = top + k * S
        out.append(f'<line class="sl" x1="{fx(x0)}" y1="{fx(y)}" x2="{fx(x1)}" y2="{fx(y)}" stroke="#000" stroke-width="{fx(0.13 * S)}"/>')
    return out


def clef_svg(clef, S, top, x=3.0):
    y = top + 4 * S - CLEF_STEP[clef] * S / 2
    return g(CLEF_GLYPH[clef], x, y, 4 * S, "clef")


def note_svg(clef, step, cx, S, top, item=None, fill="#000"):
    bottom = top + 4 * S
    y = bottom - step * S / 2
    hw = HEAD_W * S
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
    out.append(g(HEAD_GLYPH, left, y, 4 * S, "head", fill))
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


ZONE_H = {"ans": 2.8, "spot": 4.4, "draw": 4.0, "key": 2.8, "none": 0.0}


def cell_row_svg(clef, cells, ctx, S=S_WS, w=W, zone="ans", numbers=True, cw=None, word_line=False):
    """One staff row. cells: list of dict(num=int, notes=[steps], letter=..., side=..., printed=...). Every cell has its own bar."""
    top = TOPK * S
    yb = top + 4 * S + BOTK * S
    h = yb + ZONE_H[zone] * S
    n = len(cells)
    x_start = 3 + 3.0 * S + 6
    if cw is None:
        cw = (w - 2 - x_start) / n
    x_end = x_start + cw * n
    out = staff_open(w, h, S, top, f"{ctx}:{zone}", x1=x_end if word_line else None)
    out.append(clef_svg(clef, S, top))
    final = x_end if word_line else w - 2
    cw_used = (final - x_start) / n
    for k, c in enumerate(cells):
        cl = x_start + k * cw_used
        pos = [0.58] if len(c["notes"]) <= 1 else [0.30, 0.68]
        cx0 = cl + pos[0] * cw_used
        mid = cl + 0.5 * cw_used
        num = c["num"]
        if zone in ("ans", "spot"):
            zh = 2.6 if zone == "ans" else 4.2
            out.append(f'<rect class="az" x="{fx(mid - 4.4 * S)}" y="{fx(yb + 0.1 * S)}" width="{fx(8.8 * S)}" height="{fx(zh * S)}" fill="#fff"/>')
            ly = yb + (1.9 if zone == "ans" else 3.9) * S
            if zone == "spot":
                out.append(f'<text class="pl" data-item="{num}" data-letter="{c["printed"]}" x="{fx(mid)}" y="{fx(yb + 2.15 * S)}" text-anchor="middle" '
                           f'font-family="Oswald" font-weight="700" font-size="{fx(2.3 * S)}">{c["printed"]}</text>')
            out.append(f'<line class="al" x1="{fx(mid - 3.8 * S)}" y1="{fx(ly)}" x2="{fx(mid + 3.8 * S)}" y2="{fx(ly)}" '
                       f'stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
        elif zone == "draw":
            out.append(f'<text class="dl" data-item="{num}" data-letter="{c["letter"]}" data-side="{c["side"]}" x="{fx(mid)}" y="{fx(yb + 2.3 * S)}" '
                       f'text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{fx(2.4 * S)}">{c["letter"]}</text>')
            out.append(f'<text class="ds" x="{fx(mid)}" y="{fx(yb + 3.75 * S)}" text-anchor="middle" font-family="Oswald" font-weight="500" '
                       f'font-size="{fx(1.4 * S)}" letter-spacing=".05em">{c["side"].upper()} THE STAFF</text>')
        elif zone == "key":
            out.append(f'<text class="kl" data-item="{num}" data-letter="{c["letter"]}" x="{fx(mid)}" y="{fx(yb + 2.3 * S)}" text-anchor="middle" '
                       f'font-family="Oswald" font-weight="700" font-size="{fx(2.2 * S)}" fill="{ACCENT}">{c["letter"]}</text>')
        for j, st in enumerate(c["notes"]):
            sub = "" if len(c["notes"]) == 1 else "ab"[j]
            out.append(note_svg(clef, st, cl + pos[j] * cw_used, S, top, item=f"{num}{sub}"))
        if numbers:
            out.append(f'<text class="num" x="{fx(cl + 4)}" y="{fx(1.7 * S)}" font-family="Oswald" font-weight="500" font-size="{fx(1.7 * S)}">{num}</text>')
        bx = cl + cw_used
        sw = 0.16 * S
        if k < n - 1:
            out.append(f'<line class="bar" x1="{fx(bx)}" y1="{fx(top)}" x2="{fx(bx)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(sw)}"/>')
        else:
            out.append(f'<line class="bar" x1="{fx(bx - 0.5 * S)}" y1="{fx(top)}" x2="{fx(bx - 0.5 * S)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(sw)}"/>')
            out.append(f'<line class="barf" x1="{fx(bx - 0.17 * S)}" y1="{fx(top)}" x2="{fx(bx - 0.17 * S)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(0.5 * S)}"/>')
    if word_line:
        wx0 = x_end + 16
        ly = yb + 1.9 * S
        out.append(f'<text class="wlab" x="{fx(wx0)}" y="{fx(ly - 4)}" font-family="Oswald" font-weight="500" font-size="{fx(1.6 * S)}" letter-spacing=".08em">SECRET WORD</text>')
        out.append(f'<line class="wl" x1="{fx(wx0)}" y1="{fx(ly)}" x2="{fx(w - 6)}" y2="{fx(ly)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
    out.append("</svg>")
    return "".join(out)


def label_svg(name, cx, y, col="#000", fs=13):
    return (f'<text class="rl" x="{fx(cx)}" y="{fx(y)}" text-anchor="middle" font-family="Oswald" font-weight="700" '
            f'font-size="{fs}" fill="{col}">{name}</text>')


def row_svg(clef, steps, ctx, w, S, labels=True, ledcolor=True, fs=13):
    """A staff with several notes in a row and the letter name under each (reference pages, examples, cover)."""
    top = TOPK * S
    lab_h = (fs + 9) if labels else 0
    h = top + 4 * S + BOTK * S + lab_h
    out = staff_open(w, h, S, top, ctx)
    out.append(clef_svg(clef, S, top))
    n = len(steps)
    x_start = 3 + 3.0 * S + 10
    gap = (w - 6 - x_start) / n
    for i, step in enumerate(steps):
        cx = x_start + gap * (i + 0.5)
        out.append(note_svg(clef, step, cx, S, top))
        if labels:
            col = ACCENT if (ledcolor and (step < 0 or step > 8)) else "#000"
            out.append(label_svg(letter_of(clef, step), cx, h - 6, col, fs))
    out.append("</svg>")
    return "".join(out)


# ------------------------------------------------------------------ cells from worksheet data
def part_cells(clef, part):
    kind = part["kind"]
    cells = []
    for i, it in enumerate(part["items"], 1):
        if kind in ("name", "count"):
            cells.append(dict(num=i, notes=[it]))
        elif kind == "draw":
            cells.append(dict(num=i, notes=[], letter=letter_of(clef, it), side=side_of(it)))
        elif kind == "word":
            cells.append(dict(num=i, notes=it[1]))
        elif kind == "spot":
            cells.append(dict(num=i, notes=[it[0]], printed=it[1]))
        elif kind == "pair":
            cells.append(dict(num=i, notes=list(it)))
    return cells


def part_rows(clef, ws, part, S=S_WS):
    """The student rows of a part, as svg strings."""
    kind = part["kind"]
    cells = part_cells(clef, part)
    out = []
    if kind == "word":
        for r, (wd, steps) in enumerate(part["items"]):
            c = [dict(num=k + 1, notes=[s]) for k, s in enumerate(steps)]
            out.append(cell_row_svg(clef, c, f"ws:{ws['id']}:{part['letter']}:{r}", S, zone="ans", cw=word_cw(S), word_line=True, w=W))
        return out
    for r in range(0, len(cells), COLS):
        out.append(cell_row_svg(clef, cells[r:r + COLS], f"ws:{ws['id']}:{part['letter']}:{r // COLS}", S, zone=part["zone"]))
    return out


# word rows: fixed cell width so the staff stops after the last note
def word_cw(S):
    return 9.6 * S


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
.tag .lv.ak { background: ACCENT; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 10.5pt; margin-top: 3pt; }
.name { display: flex; gap: 14pt; align-items: flex-end; font-size: 12pt; margin: 8pt 0 4pt; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.3in; }
.name span.sc { flex: 0 0 .5in; }
.part { font-size: 10.5pt; line-height: 1.28; margin: 7pt 0 3pt; }
.part b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; color: ACCENT; margin-right: 4pt; }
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
.kc { height: 19pt; line-height: 1; overflow: hidden; display: flex; align-items: baseline; gap: 3pt; padding: 4pt 3pt; border-bottom: .5pt solid #bbb; }
.kc i { font-style: normal; font-family: 'Oswald'; font-weight: 300; font-size: 8pt; width: 11pt; text-align: right; }
.kc b { font-family: 'Oswald'; font-weight: 700; font-size: 13pt; color: ACCENT; }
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
.steps b em { font-style: normal; color: ACCENT; }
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
.lcard { border: 3px solid #000; border-radius: 12px; padding: 10px 14px 8px; background: #fff; width: 430px; }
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
.cover .mock { position: absolute; left: 616px; top: 252px; width: 196px; transform: rotate(3deg); border: 2px solid #000; box-shadow: 5px 5px 0 #000; background: #fff; }
.cover .mock img { display: block; width: 100%; }
.cover .t1 { position: absolute; top: 622px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 118px; line-height: 1; letter-spacing: .01em; white-space: nowrap; }
.cover .t2 { position: absolute; top: 752px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 60px; line-height: 1; letter-spacing: .01em; white-space: nowrap; }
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
P_COVER, P_TEACH, P_GUIDE, P_REF = 1, 2, 3, 4
P_WS0 = 5
P_KEY0 = P_WS0 + 2 * NWS      # 17
NKEY = 3
P_TERMS = P_KEY0 + NKEY       # 20
TOTAL_PAGES = P_TERMS


def ws_page_no(clef, n):
    return P_WS0 + CLEFS.index(clef) * NWS + n - 1


KEY_LAYOUT = [[("treble", 1), ("treble", 2), ("treble", 3), ("treble", 4)],
              [("bass", 1), ("bass", 2), ("bass", 3), ("bass", 4)],
              [("treble", 5), ("treble", 6), ("bass", 5), ("bass", 6)]]


def key_page_of(clef, n):
    for i, grp in enumerate(KEY_LAYOUT):
        if (clef, n) in grp:
            return P_KEY0 + i


def ws_page(ws, watermark=False):
    clef, n = ws["clef"], ws["n"]
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    body = ""
    for part in ws["parts"]:
        pl = f'<b>Part {part["letter"]}</b>' if len(ws["parts"]) > 1 else '<b>Directions</b>'
        body += f'<div class="part">{pl}{escape(part["how"])}</div><div class="grid">{"".join(part_rows(clef, ws, part))}</div>'
    return (f'<section class="page">{wm}'
            f'<div class="top"><div class="h t">Ledger Lines · Note Reading<small>{n}. {escape(ws["title"])}</small></div>'
            f'<div class="tag"><div class="lv">{CLEF_LABEL[clef].upper()} · {n}</div><div class="ln">{escape(ws["skill"])}</div></div></div>'
            f'<div class="name">Name<span></span>Date<span class="d"></span>Score<span class="sc"></span></div>{body}'
            f'<div style="flex:1"></div>{foot(COPY, f"Answer key on page {key_page_of(clef, n)} · Page {ws_page_no(clef, n)}")}</section>')


# ------------------------------------------------------------------ answer keys
def part_answers(clef, part):
    """(item number, answer text) for every key cell computed from the DATA (the check recomputes them from the drawn pages)."""
    out = []
    for i, it in enumerate(part["items"], 1):
        k = part["kind"]
        if k == "name":
            out.append((i, letter_of(clef, it)))
        elif k == "count":
            out.append((i, str(n_ledger(it))))
        elif k == "word":
            out.append((i, "".join(letter_of(clef, s) for s in it[1])))
        elif k == "spot":
            t = letter_of(clef, it[0])
            out.append((i, "OK" if it[1] == t else t))
        elif k == "pair":
            out.append((i, "1" if it[0] > it[1] else "2"))
    return out


def key_block(ws):
    clef = ws["clef"]
    wid = ws["id"]
    html = (f'<div class="kb"><div class="kt"><div>{CLEF_LABEL[clef]} · worksheet {ws["n"]}<span> · {escape(ws["title"])}</span></div>'
            f'<span>page {ws_page_no(clef, ws["n"])}</span></div>')
    for part in ws["parts"]:
        multi = len(ws["parts"]) > 1
        if part["kind"] == "draw":
            if multi:
                html += f'<div class="pt">Part {part["letter"]}: the notes to draw, with their letters</div>'
            cells = part_cells(clef, part)
            per = 12 if len(cells) == 12 else 10
            for r in range(0, len(cells), per):
                cs = [dict(num=c["num"], notes=[part["items"][c["num"] - 1]], letter=c["letter"]) for c in cells[r:r + per]]
                html += cell_row_svg(clef, cs, f"kd:{wid}:{part['letter']}:{r // per}", 4.4, zone="key")
        else:
            if multi:
                html += f'<div class="pt">Part {part["letter"]}</div>'
            cls = "kg w3" if part["kind"] == "word" else "kg"
            cells = "".join(f'<div class="kc" data-ws="{wid}" data-part="{part["letter"]}" data-item="{i}" data-ans="{a}"><i>{i}</i><b>{a}</b></div>'
                            for i, a in part_answers(clef, part))
            html += f'<div class="{cls}">{cells}</div>'
    return html + "</div>"


def key_page(i, all_ws):
    blocks = "".join(key_block(all_ws[k]) for k in KEY_LAYOUT[i])
    return (f'<section class="page">'
            f'<div class="top"><div class="h t">Answer Key<small>Ledger Lines · Note Reading</small></div>'
            f'<div class="tag"><div class="lv ak">ANSWER KEY</div><div class="ln">Numbers match the cells, row by row</div></div></div>'
            f'{blocks}<div style="flex:1"></div>{foot(COPY, f"Answer key · Page {P_KEY0 + i}")}</section>')


# ------------------------------------------------------------------ teacher / student / reference pages
SHORT_LEDGER = {"treble": "Middle C is on the first ledger line below the staff.", "bass": "Middle C is on the first ledger line above the staff."}


def teacher_page():
    rows = ""
    for n in range(1, NWS + 1):
        rows += (f"<tr><td>{n}</td><td>{escape(WS_TITLE[n])}</td><td>{escape(WS_SKILL[n])}</td>"
                 f"<td>{ws_page_no('treble', n)}</td><td>{ws_page_no('bass', n)}</td></tr>")
    return (f'<section class="page doc"><div class="rule"><h1>Teacher Notes</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'{TITLE} · treble and bass clef · grades 5–9</div></div>'
            f'<h2>What this is</h2><p>Twelve worksheets, six in treble clef and six in bass clef, on one skill: reading notes that sit above and below the staff on '
            f'ledger lines. Students name notes, count ledger lines, draw notes, read notes to spell words and check printed names for mistakes. '
            f'It follows on from reading the lines and spaces of the staff, and leads on to note naming with sharps and flats. '
            f'Students should already know the five lines and four spaces in the clef they are using. Letter names only (no octave numbers).</p>'
            f'<h2>The six skills (the same ladder in each clef)</h2>'
            f'<table><tr><th>#</th><th>Worksheet</th><th>Skill</th><th>Treble page</th><th>Bass page</th></tr>{rows}</table>'
            f'<h2>How to use</h2><ul>'
            f'<li><b>Teach it first.</b> Page {P_GUIDE} is a student guide: count up from the top line or down from the bottom line, one letter at a time. '
            f'Page {P_REF} is a reference page with every note from three ledger lines below to three above, in both clefs.</li>'
            f'<li><b>Practise.</b> Worksheets 1 and 2 take one side at a time; 3 mixes both and adds counting ledger lines; 4 asks students to draw; '
            f'5 spells words; 6 checks names and compares pitch heights. Each sheet fits one class period or a homework slot.</li>'
            f'<li><b>Check.</b> The answer keys are pages {P_KEY0}–{P_TERMS - 1}. The draw-the-note keys show the notes drawn on a staff.</li>'
            f'<li><b>Differentiate.</b> Start with worksheets 1 and 2 in the clef students know best. Allow the reference page for support, then take it away.</li></ul>'
            f'<h2>Good to know</h2><ul>'
            f'<li>Ledger lines are drawn slightly wider than the notehead. Notes on or above the middle line have stems down; below it, stems up.</li>'
            f'<li>Each note has its own bar, so every cell is a separate question. There are no sharps, flats, rests or rhythms to read.</li>'
            f'<li>Secret words use only the letters A to G. Worksheet 6 prints a name under each note and about half of them are wrong.</li></ul>'
            f'<p class="small">Supports National Core Arts Standards, Music, Anchor Standard 4 (notation reading) as a fluency skill. '
            f'No songs, lyrics or copyrighted characters are used.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TEACH}")}</section>')


def count_path(clef, step_to):
    """Letters from the nearest staff line to the target step, as 'F line, G space, A ledger line ...'."""
    if step_to > 8:
        seq = list(range(8, step_to + 1))
    else:
        seq = list(range(0, step_to - 1, -1))
    parts = []
    for s in seq:
        L = letter_of(clef, s)
        if 0 <= s <= 8:
            kind = "line" if s % 2 == 0 else "space"
        else:
            kind = "ledger line" if s % 2 == 0 else "space"
        parts.append(f"<b>{L}</b> ({kind})")
    return ", ".join(parts), seq


def guide_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    t_txt, t_seq = count_path("treble", 12)
    b_txt, b_seq = count_path("bass", -4)
    t_row = row_svg("treble", t_seq, "ex:treble", 250, 7.0, labels=True)
    b_row = row_svg("bass", b_seq, "ex:bass", 250, 7.0, labels=True)
    t = ledger_table()
    trip = lambda x: " ".join(x)
    return (f'<section class="page doc">{wm}<div class="rule"><h1>How to Read Ledger Lines</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'A student guide: count from the staff, one letter at a time</div></div>'
            f'<div class="steps"><div><b><em>1</em> Clef</b>Treble or bass? The clef tells you the letter of each line and space.</div>'
            f'<div><b><em>2</em> Side</b>Is the note above or below the staff?</div>'
            f'<div><b><em>3</em> Count</b>Start at the nearest staff line. Say one letter for each line or space.</div>'
            f'<div><b><em>4</em> Check</b>Landmark: is middle C where you expect it?</div></div>'
            f'<p>A <b>ledger line</b> is a short extra line drawn above or below the staff so that a note can sit higher or lower. '
            f'The letters keep going: A B C D E F G, then start again. Going up the staff the letters go forward; going down they go backward. '
            f'A ledger line is a <b>line</b>, so the notes on it are line notes, and the notes between ledger lines are space notes.</p>'
            f'<h2>Two worked examples</h2><div class="two">'
            f'<div class="ex"><div class="rt">Treble clef · second ledger line above</div>{t_row}'
            f'<p>Count up from the top line: {t_txt}. The note is <b>{letter_of("treble", 12)}</b>.</p></div>'
            f'<div class="ex"><div class="rt">Bass clef · second ledger line below</div>{b_row}'
            f'<p>Count down from the bottom line: {b_txt}. The note is <b>{letter_of("bass", -4)}</b>.</p></div></div>'
            f'<h2>Landmarks</h2><ul>'
            f'<li><b>Treble.</b> Above the staff the ledger lines are {trip(t["treble"][1])}; below they are {trip(t["treble"][0])}. {SHORT_LEDGER["treble"]}</li>'
            f'<li><b>Bass.</b> Above the staff the ledger lines are {trip(t["bass"][1])}; below they are {trip(t["bass"][0])}. {SHORT_LEDGER["bass"]}</li>'
            f'<li>Middle C is the same pitch in both clefs, so it joins the two staves: one ledger line below the treble staff, one above the bass staff.</li></ul>'
            f'<h2>Watch out</h2><ul>'
            f'<li>Do not start at the clef sign: count from the staff line nearest the note.</li>'
            f'<li>Count every ledger line and every space between them. A note just above the top line is in a space and needs no ledger line.</li>'
            f'<li>Stems: a note on or above the middle line has its stem down on the left; below the middle line the stem goes up on the right.</li></ul>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_GUIDE}")}</section>')


REF_STEPS = list(range(-6, 15))


def ref_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    rows = []
    for c in CLEFS:
        rows.append(f'<div class="refrow"><div class="rt">{CLEF_LABEL[c]}<span>{SHORT_LEDGER[c][:-1].lower()}</span></div>'
                    f'{row_svg(c, REF_STEPS, f"ref:{c}", 540, 6.2, labels=True)}</div>')
    t = ledger_table()
    trs = "".join(f'<tr><td>{CLEF_LABEL[c]}</td>' + "".join(f'<td data-clef="{c}" data-led="b{k + 1}">{t[c][0][k]}</td>' for k in range(3)) +
                  "".join(f'<td data-clef="{c}" data-led="a{k + 1}">{t[c][1][k]}</td>' for k in range(3)) + '</tr>' for c in CLEFS)
    return (f'<section class="page doc">{wm}<div class="rule"><h1>Ledger Line Reference</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'Every note from three ledger lines below to three above · fuchsia letters are outside the staff</div></div>'
            f'{"".join(rows)}'
            f'<h2>Notes on the ledger lines themselves</h2>'
            f'<table><tr><th>Clef</th><th>Below 1</th><th>Below 2</th><th>Below 3</th><th>Above 1</th><th>Above 2</th><th>Above 3</th></tr>{trs}</table>'
            f'<p class="small">Below 1 means the first ledger line below the staff, counting away from the staff. The notes in the spaces between are the letters between these.</p>'
            f'<h2>Number of ledger lines</h2>'
            f'<table><tr><th>Where the note is</th><th>Ledger lines needed</th></tr>'
            f'<tr><td>Inside the staff, or in the space just above or below it</td><td>0</td></tr>'
            f'<tr><td>On the first ledger line, or in the space beyond it</td><td>1</td></tr>'
            f'<tr><td>On the second ledger line, or in the space beyond it</td><td>2</td></tr>'
            f'<tr><td>On the third ledger line</td><td>3</td></tr></table>'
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
INSIDE = ["12 worksheets: 6 treble clef, 6 bass clef", "Notes above the staff, below the staff, and mixed (up to 3 ledger lines)",
          "Name, count, draw, spell words, spot the mistake, compare heights", "Student guide with worked examples",
          "Ledger-line reference for both clefs", "Teacher notes", "Answer keys for every worksheet", "Terms of use and rating page"]


def cover_body(mock_src):
    tr = row_svg("treble", ABOVE, "ex:cov-treble", 560, 12, labels=True, fs=28)
    ba = row_svg("bass", BELOW, "ex:cov-bass", 560, 12, labels=True, fs=28)
    return (f'<div class="sq cover"><div class="store chk" style="position:absolute;top:26px;left:0;right:0;margin:0 auto;width:max-content">{BRAND}</div>'
            f'<div class="blk chk" data-edge="1"><div class="hero2 chk">'
            f'<div class="ch"><span class="pill">TREBLE</span><span class="cht">notes above the staff</span></div>{tr}'
            f'<div class="ch" style="margin-top:4px"><span class="pill">BASS</span><span class="cht">notes below the staff</span></div>{ba}</div>'
            f'<div class="rbn" style="top:34px;background:#000;color:#fff;font-size:50px;padding:11px 0 13px">NO PREP</div>'
            f'<div class="rbn" style="top:112px;background:#fff;color:#000;font-size:31px;padding:11px 0 12px">ANSWER KEYS</div>'
            f'<div class="mock"><img src="{mock_src}"></div></div>'
            f'<div class="t1 chk">LEDGER LINES</div><div class="t2 chk">NOTE READING WORKSHEETS</div>'
            f'<div class="row chk"><span class="lvl">TREBLE + BASS</span><span class="rt">Above and below the staff</span></div>'
            f'<div class="band chk" data-edge="1">GRADES 5–9 <em>·</em> 20 PAGES <em>·</em> ANSWER KEYS</div></div>')


def cover_page(mock_src):
    inside = "".join(f"<li>{x}</li>" for x in INSIDE)
    return (f'<section class="page pcover"><div class="sqwrap">{cover_body(mock_src)}</div>'
            f'<div class="inside"><h3>Inside · {TOTAL_PAGES} pages</h3><ul>{inside}</ul></div></section>')


def shot(src, width, label=""):
    lab = f'<div class="lbl chk">{label}</div>' if label else ""
    return f'<div style="width:{width}px"><div class="shot chk"><img src="{src}"></div>{lab}</div>'


def preview_square_1(img):
    labs = ["1 · Notes above", "4 · Draw the note", "6 · Spot the mistake"]
    shots = "".join(shot(img[i], 284, labs[i]) for i in range(3))
    lv = "".join(f'<div><b style="font-weight:700">{n}</b> · {escape(WS_TITLE[n])}</div>' for n in range(1, NWS + 1))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:24px">Six skills, two clefs</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:10px">Real student pages: name, draw, count and check</div>'
        f'<div style="display:flex;gap:38px;margin-top:28px">{shots}</div>'
        f'<div class="chk" style="display:flex;flex-direction:column;width:max-content;margin-top:30px;font-family:Oswald;font-weight:300;font-size:24px;white-space:nowrap;line-height:1.25">{lv}</div>'
        f'<div class="band chk" data-edge="1">12 worksheets <em>·</em> 20 pages <em>·</em> grades 5–9</div></div>')


def preview_square_2(img):
    pair = "".join(shot(img[i], 430, lab) for i, lab in ((0, "Ledger line reference"), (1, "Student guide")))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:24px">Two pages to keep handy</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:10px">Every ledger-line note, and how to count to it</div>'
        f'<div style="display:flex;gap:56px;margin-top:30px">{pair}</div>'
        f'<div class="band chk" data-edge="1">Teacher notes <em>·</em> reference <em>·</em> answer keys</div></div>')


def sample_row(all_ws, clef, n, S=4.7, w=410.0):
    ws = all_ws[(clef, n)]
    part = ws["parts"][0]
    if part["kind"] == "word":
        steps = part["items"][0][1]
        cells = [dict(num=k + 1, notes=[s]) for k, s in enumerate(steps)]
        return cell_row_svg(clef, cells, f"sm:{ws['id']}", S, w=w, zone="none", numbers=False)
    if part["kind"] == "draw":
        cells = [dict(num=k + 1, notes=[s], letter=letter_of(clef, s)) for k, s in enumerate(part["items"][:6])]
        return cell_row_svg(clef, cells, f"sm:{ws['id']}", S, w=w, zone="key", numbers=False)
    cells = part_cells(clef, part)[:6]
    return cell_row_svg(clef, cells, f"sm:{ws['id']}", S, w=w, zone="none", numbers=False)


def preview_square_3(all_ws):
    cards = []
    for n in range(1, NWS + 1):
        svgs = sample_row(all_ws, "treble", n) + sample_row(all_ws, "bass", n)
        cards.append(f'<div class="lcard chk"><div class="ct"><b>{n}</b> · {escape(WS_TITLE[n].split(":")[0])}</div>{svgs}</div>')
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:62px;margin-top:20px">Six skills in every clef</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:8px">A row from each worksheet: treble on top, bass below</div>'
        f'<div style="display:grid;grid-template-columns:430px 430px;gap:16px 20px;margin-top:20px;justify-content:center">{"".join(cards)}</div>'
        f'<div class="band chk" data-edge="1">Treble <em>·</em> bass <em>·</em> keys included</div></div>')


# ------------------------------------------------------------------ pages + listing files
def full_pages(all_ws):
    pages = [cover_page("mock.png"), teacher_page(), guide_page(), ref_page()]
    for c in CLEFS:
        pages += [ws_page(all_ws[(c, n)]) for n in range(1, NWS + 1)]
    pages += [key_page(i, all_ws) for i in range(NKEY)]
    pages.append(terms_page())
    return pages


PREVIEW_PICKS = [("r", None, 0), ("w", "treble", 1), ("w", "treble", 4), ("w", "bass", 6)]


def preview_pages(all_ws):
    return [ref_page(True) if k == "r" else ws_page(all_ws[(c, n)], True) for k, c, n in PREVIEW_PICKS]


PAGE_LIST = [
    ("Cover", 1),
    ("Teacher notes with a worksheet guide", 1),
    ("Student guide: how to read ledger lines, with worked examples", 1),
    ("Ledger-line reference for treble and bass clef", 1),
    ("Treble clef worksheets 1–6", NWS),
    ("Bass clef worksheets 1–6", NWS),
    ("Answer keys (draw-the-note keys show the notes)", NKEY),
    ("Terms of use, credits and rating page", 1),
]
assert sum(n for _, n in PAGE_LIST) == TOTAL_PAGES


def upload_md():
    included = "\n".join(f"• {lab} ({n} page{'s' if n != 1 else ''})" for lab, n in PAGE_LIST)
    ladder = "  ".join(f"{n}. {WS_TITLE[n]}" for n in range(1, NWS + 1))
    return f"""# UPLOAD: {TITLE} (TpT 168)

These fields follow the order of TpT's "Add a resource" form. Evergreen item: list any time. Follow-on to note naming (the live Note Naming Speed Drills, 043, and Level 2, 164).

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
Students freeze when notes climb above or drop below the staff? These ledger line worksheets teach them to count from the staff and read every note. Ledger Lines Note Reading Worksheets has 12 print-and-go pages, 6 for treble clef and 6 for bass clef: students name notes, count ledger lines, draw notes, spell secret words from notes and catch mistakes in printed note names. Low-prep practice for general music, band, orchestra, choir and piano, grades 5–9.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
{included}

THE SIX SKILLS (the same ladder in each clef)
{ladder}

HOW IT WORKS
Teach the counting method with the student guide (it has one worked example in each clef), hand out a worksheet, and check with the answer key. Each page has a name and date line and is built for one class period, a bell ringer, homework or a sub plan. The reference page shows every note from three ledger lines below to three above, in both clefs.

GOOD TO KNOW
• Ledger lines: up to three above and up to three below the staff, in treble and bass clef.
• Letter names only (no octave numbers). No sharps, flats, rests or rhythms, so the page stays about one skill.
• Draw-the-note answer keys show the notes on a staff. Print in black and white.
• Students should already know the lines and spaces of the staff in the clef they use. No songs, lyrics or copyrighted characters.

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this resource. Follow the Hudson Beat store for new music resources every week.
```

## 3. Grades

6, 7, 8, 9 (the form takes at most four; the cover and description say grades 5–9)

## 4. Subjects

- Music
- Instrumental Music

## 5. Resource type (tags)

- Worksheets
- Printables
- Activities
- Bell Ringers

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
        "tags": ["Worksheets", "Printables", "Activities", "Bell Ringers"],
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


def build():
    os.makedirs(BUILD, exist_ok=True)
    all_ws = make_all()
    full = write("resource.html", html_doc(full_pages(all_ws), TITLE))
    prev = write("preview.html", html_doc(preview_pages(all_ws), "Preview"))
    extra = write("extra.html", html_doc([guide_page(True)], "Extra"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}, {"html": extra, "pdf": os.path.join(BUILD, "extra.pdf")}])
    for i in range(1, 5):
        subprocess.run(["pdftoppm", "-png", "-r", "150", "-f", str(i), "-l", str(i), "-singlefile", PREVIEW_PDF, os.path.join(BUILD, f"pv{i}")], check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "150", "-singlefile", os.path.join(BUILD, "extra.pdf"), os.path.join(BUILD, "pvx")], check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(ws_page_no("treble", 1)), "-l", str(ws_page_no("treble", 1)), "-singlefile", PDF,
                    os.path.join(BUILD, "mock")], check=True)
    sq = [write("cover.html", sq_doc(cover_body("mock.png"))), write("p1.html", preview_square_1(["pv2.png", "pv3.png", "pv4.png"])),
          write("p2.html", preview_square_2(["pv1.png", "pvx.png"])), write("p3.html", preview_square_3(all_ws))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(), f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json ({TOTAL_PAGES} pages)")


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
RX_LAB = re.compile(r'<text class="(pl|dl|kl)" data-item="(\d+)" data-letter="([A-G])"(?: data-side="(above|below)")?[^>]*>([A-G])</text>')
RX_RL = re.compile(r'<text class="rl" [^>]*>([A-G])</text>')
RX_WL = re.compile(rf'<line class="wl" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')

LINE_LETTERS = {"treble": "EGBDF", "bass": "GBDFA"}
SPACE_LETTERS = {"treble": "FACE", "bass": "ACEG"}
ANCHOR = {"treble": ("G", 4), "bass": ("F", 3)}      # G clef -> G4, F clef -> F3 (independent of BOTTOM_LINE)
WANT_ANCHOR_STEP = {"treble": 2, "bass": 6}


def overlap(a, b, pad=0.0):
    return not (a[2] + pad <= b[0] or b[2] + pad <= a[0] or a[3] + pad <= b[1] or b[3] + pad <= a[1])


def anchor_name(clef, step):
    letter, octave = ANCHOR[clef]
    dn = octave * 7 + LETTERS.index(letter) + (step - WANT_ANCHOR_STEP[clef])
    return LETTERS[dn % 7]


def parse_notes(svg_body, S, w, h, ctx):
    """Parse one rendered staff. Returns (notes, labels, errors); every name is recomputed from drawn geometry only."""
    errs = []
    lines = [float(m.group(2)) for m in RX_SL.finditer(svg_body)]
    if len(lines) != 5:
        return [], [], [f"{ctx}: {len(lines)} staff lines"]
    if any(abs((lines[i + 1] - lines[i]) - S) > 0.02 for i in range(4)):
        errs.append(f"{ctx}: staff line spacing is not {S}")
    bottom = max(lines)
    cm = RX_CLEF.search(svg_body)
    if not cm:
        return [], [], [f"{ctx}: no clef"]
    clef = GLYPH_CLEF.get(int(cm.group(4), 16))
    if clef is None:
        return [], [], [f"{ctx}: unknown clef glyph"]
    anchor_letter, anchor_oct = ANCHOR[clef]
    cx0, cy = float(cm.group(1)), float(cm.group(2))
    anchor_step = round((bottom - cy) / (S / 2))
    if anchor_step != WANT_ANCHOR_STEP[clef]:
        errs.append(f"{ctx}: {clef} clef is drawn on step {anchor_step}, must be {WANT_ANCHOR_STEP[clef]}")
    up_u = {"treble": 1098, "bass": 262}[clef]
    dn_u = {"treble": 658, "bass": 635}[clef]
    clef_box = (cx0, cy - up_u * 4 * S / 1000, cx0 + CLEF_W[clef] * 4 * S / 1000, cy + dn_u * 4 * S / 1000)
    if clef_box[1] < 0 or clef_box[3] > h or clef_box[0] < 0:
        errs.append(f"{ctx}: clef clipped by the drawing edge")
    parts = ctx.split(":")
    kind, zone = parts[0], parts[-1]
    cell_row = kind in ("ws", "kd")
    bars = sorted(float(m.group(1)) for m in RX_BAR.finditer(svg_body))
    barf = [float(m.group(1)) for m in RX_BARF.finditer(svg_body)]
    nums = [(float(m.group(1)), float(m.group(2)), float(m.group(3)), int(m.group(4))) for m in RX_NUMT.finditer(svg_body)]
    labs = [(m.group(1), int(m.group(2)), m.group(3), m.group(4), m.group(5)) for m in RX_LAB.finditer(svg_body)]
    als = [tuple(float(m.group(i)) for i in range(1, 5)) for m in RX_AL.finditer(svg_body)]
    azs = [tuple(float(m.group(i)) for i in range(1, 5)) for m in RX_AZ.finditer(svg_body)]
    ncell = len(bars)
    if cell_row:
        if len(barf) != 1 or len(nums) != ncell or ncell < 1:
            errs.append(f"{ctx}: bars/final bar/numbers mismatch ({len(bars)}/{len(barf)}/{len(nums)})")
        if zone in ("ans", "spot") and (len(als) != ncell or len(azs) != ncell):
            errs.append(f"{ctx}: {len(als)} answer lines, {len(azs)} answer zones for {ncell} cells")
        if zone == "spot" and sum(1 for L in labs if L[0] == "pl") != ncell:
            errs.append(f"{ctx}: printed names missing")
        if zone == "draw" and sum(1 for L in labs if L[0] == "dl") != ncell:
            errs.append(f"{ctx}: draw labels missing")
        for L in labs:
            if L[2] != L[4]:
                errs.append(f"{ctx}: label text {L[4]} differs from data-letter {L[2]}")
    notes = []
    nts = list(RX_NT.finditer(svg_body))
    if cell_row and zone == "draw" and nts:
        errs.append(f"{ctx}: the draw-the-note worksheet already contains notes")
    prev_right = clef_box[2] + 0.3 * S
    if cell_row:
        prev_right = clef_box[2] + 0.3 * S
    cur_cell = -1
    for nt in nts:
        b = nt.group(2)
        item = nt.group(1) or ""
        hm = RX_HEAD.search(b)
        hx, hy = float(hm.group(1)), float(hm.group(2))
        if abs(float(hm.group(3)) - 4 * S) > 0.01:
            errs.append(f"{ctx}: notehead size")
        off = (cy - hy) / (S / 2)
        if abs(off - round(off)) > 0.02:
            errs.append(f"{ctx}: notehead off the grid ({off})")
        off = round(off)
        pos = LETTERS.index(anchor_letter) + off
        letter = LETTERS[pos % 7]
        step = round((bottom - hy) / (S / 2))
        if 0 <= step <= 8:
            want = LINE_LETTERS[clef][step // 2] if step % 2 == 0 else SPACE_LETTERS[clef][step // 2]
            if want != letter:
                errs.append(f"{ctx}: staff-position strings say {want}, geometry says {letter}")
        hw = HEAD_W * S
        head_box = (hx, hy - 0.5 * S, hx + hw, hy + 0.5 * S)
        need = set(range(-2, step - 1, -2)) if step < 0 else set()
        if step > 8:
            need |= set(range(10, step + 1, 2))
        got, led_boxes = [], []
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
            led_boxes.append((x1, y1 - 0.08 * S, x2, y1 + 0.08 * S))
            if y1 < 0 or y1 > h:
                errs.append(f"{ctx}: ledger line outside the drawing")
        if sorted(got) != sorted(need):
            errs.append(f"{ctx}: ledger lines {sorted(got)} but note at step {step} needs {sorted(need)}")
        boxes = [head_box] + led_boxes
        sm = RX_STEM.search(b)
        if not sm:
            errs.append(f"{ctx}: note has no stem")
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
        if cell_row and item:
            cnum = int(re.match(r"\d+", item).group())
            k = cnum - (nums[0][3] if nums else 1)
            if k >= ncell:
                errs.append(f"{ctx}: item {item} beyond the cells")
            else:
                left_bar = (bars[k - 1] if k > 0 else clef_box[2])
                right_bar = bars[k] if k < len(bars) else w
                for bx in boxes:
                    if bx[2] > right_bar - 0.3 * S:
                        errs.append(f"{ctx}: item {item} runs into the barline after it")
                    if bx[0] < left_bar + 0.2 * S:
                        errs.append(f"{ctx}: item {item} runs into the barline or clef before it")
                if k < len(nums):
                    nx, ny, nfs, nval = nums[k]
                    if nval != cnum:
                        errs.append(f"{ctx}: cell number {nval} over item {item}")
                    nb = (nx, ny - nfs * 0.8, nx + 0.62 * nfs * len(str(nval)), ny)
                    for bx in boxes:
                        if overlap(nb, bx, 0.5):
                            errs.append(f"{ctx}: cell number {nval} touches a note part")
                    if overlap(nb, clef_box, 0.5):
                        errs.append(f"{ctx}: cell number {nval} touches the clef")
                if zone in ("ans", "spot") and k < len(als):
                    a, z = als[k], azs[k]
                    zb = (z[0], z[1], z[0] + z[2], z[1] + z[3])
                    cellmid = ((bars[k - 1] if k > 0 else None) or None)
                    for bx in boxes:
                        if overlap(zb, bx):
                            errs.append(f"{ctx}: answer zone {item} overlaps notation")
                    if not (zb[0] <= a[0] and zb[2] >= a[2] and zb[1] <= a[1] <= zb[3]):
                        errs.append(f"{ctx}: answer zone {item} does not cover its answer line")
                    if zb[3] > h + 0.01:
                        errs.append(f"{ctx}: answer zone {item} outside the drawing")
        notes.append({"clef": clef, "step": step, "letter": letter, "item": item, "nled": len(got), "hy": hy})
    return notes, labs, errs


def verify_geometry_files(names):
    errs, nn = [], 0
    for fn in names:
        p = os.path.join(BUILD, fn)
        if not os.path.exists(p):
            errs.append(f"build/{fn} missing")
            continue
        for pm in RX_SVG.finditer(open(p).read()):
            ctx, S, w, h, body = pm.group(1), float(pm.group(2)), float(pm.group(3)), float(pm.group(4)), pm.group(5)
            notes, labs, e = parse_notes(body, S, w, h, ctx)
            errs += e
            nn += len(notes)
            if ctx.startswith("ex:"):
                rl = RX_RL.findall(body)
                if len(rl) != len(notes) or any(a != n_["letter"] for a, n_ in zip(rl, notes)):
                    errs.append(f"{fn} {ctx}: labels disagree with geometry")
    return errs, nn


def verify_html():
    errs = []
    path = os.path.join(BUILD, "resource.html")
    if not os.path.exists(path):
        return ["build/resource.html missing: run gen.py first"], 0, 0
    html = open(path).read()
    pages = html.split('<section class="page')[1:]
    if len(pages) != TOTAL_PAGES:
        errs.append(f"resource.html has {len(pages)} pages, expected {TOTAL_PAGES}")
    all_ws = make_all()
    obs = {}      # (wsid, part, item number) -> dict of what is DRAWN
    nnotes = 0
    kd = {}
    for pm in RX_SVG.finditer(html):
        ctx, S, w, h, body = pm.group(1), float(pm.group(2)), float(pm.group(3)), float(pm.group(4)), pm.group(5)
        notes, labs, e = parse_notes(body, S, w, h, ctx)
        errs += e
        nnotes += len(notes)
        kind = ctx.split(":")[0]
        if kind == "ws":
            _, wid, pl, row, zone = ctx.split(":")
            clef = {v: k for k, v in CLEF_PREFIX.items()}[wid[0]]
            for nn_ in notes:
                if nn_["clef"] != clef:
                    errs.append(f"{ctx}: drawn in the {nn_['clef']} clef, worksheet is {clef}")
                if nn_["letter"] != anchor_name(clef, nn_["step"]):
                    errs.append(f"{ctx}: anchor naming disagrees")
            if zone == "ans" and pl == "A" and wid[1] == "5":
                # word rows: cell number is the position in the word, key by row
                obs[(wid, pl, "word", int(row) + 1)] = [n_ for n_ in notes]
                if not RX_WL.search(body):
                    errs.append(f"{ctx}: no secret-word line")
                continue
            for n_ in notes:
                c = int(re.match(r"\d+", n_["item"]).group())
                num = c
                sub = n_["item"][len(str(c)):]
                obs.setdefault((wid, pl, num), {})[sub] = n_
            for L in labs:
                obs.setdefault((wid, pl, L[1]), {})["lab_" + L[0]] = L
        elif kind == "kd":
            _, wid, pl, row, zone = ctx.split(":")
            per = 12 if len(re.findall(r'class="nt"', body)) and False else None
            for n_ in notes:
                kd.setdefault((wid, pl), {})[(int(row), int(n_["item"]))] = n_
            for L in labs:
                kd.setdefault((wid, pl), {}).setdefault("labels", {})[(int(row), L[1])] = L
        elif kind == "ref":
            rl = RX_RL.findall(body)
            if len(rl) != len(notes) or any(a != n_["letter"] for a, n_ in zip(rl, notes)):
                errs.append(f"{ctx}: labels disagree with geometry")
            c = ctx.split(":")[1]
            if [n_["step"] for n_ in notes] != REF_STEPS:
                errs.append(f"{ctx}: reference notes are not steps {REF_STEPS[0]}..{REF_STEPS[-1]}")
            cs = [(n_["step"]) for n_ in notes if n_["letter"] == "C"]
            want = {"treble": -2, "bass": 10}[c]
            if want not in cs:
                errs.append(f"{ctx}: middle C should be on step {want}")
        elif kind == "ex":
            rl = RX_RL.findall(body)
            if len(rl) != len(notes) or any(a != n_["letter"] for a, n_ in zip(rl, notes)):
                errs.append(f"{ctx}: labels disagree with geometry")
    for m in re.finditer(r'<td data-clef="(\w+)" data-led="([ab])(\d)">([A-G])</td>', html):
        c, side, k, val = m.group(1), m.group(2), int(m.group(3)), m.group(4)
        step = -2 * k if side == "b" else 8 + 2 * k
        if anchor_name(c, step) != val:
            errs.append(f"ledger table {c} {side}{k}: shows {val}, geometry says {anchor_name(c, step)}")
    if len(re.findall(r'data-led="', html)) != 12:
        errs.append("ledger table does not hold 12 cells")
    # ---- worksheets vs data, then keys vs the drawn pages
    expected_key = {}
    for (clef, n), ws in all_ws.items():
        wid = ws["id"]
        for part in ws["parts"]:
            pl, kind, items = part["letter"], part["kind"], part["items"]
            if kind == "word":
                for r, (wd, steps) in enumerate(items, 1):
                    ns = obs.get((wid, pl, "word", r), [])
                    if len(ns) != len(wd):
                        errs.append(f"{wid} word {r}: {len(ns)} notes for {wd}")
                        continue
                    spelled = "".join(x["letter"] for x in sorted(ns, key=lambda x: int(x["item"])))
                    if spelled != wd:
                        errs.append(f"{wid} word {r}: notes spell {spelled}, data says {wd}")
                    if [x["step"] for x in sorted(ns, key=lambda x: int(x["item"]))] != steps:
                        errs.append(f"{wid} word {r}: drawn steps differ from data")
                    expected_key[(wid, pl, r)] = spelled
                allw = [x for r in range(1, len(items) + 1) for x in obs.get((wid, pl, "word", r), [])]
                led = sum(1 for x in allw if x["step"] < 0 or x["step"] > 8)
                if led < 0.75 * len(allw):
                    errs.append(f"{wid}: only {led}/{len(allw)} ledger-zone notes in the words")
                continue
            for i, it in enumerate(items, 1):
                o = obs.get((wid, pl, i))
                if o is None:
                    errs.append(f"{wid} part {pl} item {i}: not drawn")
                    continue
                if kind in ("name", "count"):
                    nt = o.get("")
                    if not nt or nt["step"] != it:
                        errs.append(f"{wid} {pl}{i}: drawn step differs from data")
                        continue
                    expected_key[(wid, pl, i)] = nt["letter"] if kind == "name" else str(nt["nled"])
                    if kind == "name" and nt["letter"] != letter_of(clef, it):
                        errs.append(f"{wid} {pl}{i}: drawn note reads {nt['letter']}, data says {letter_of(clef, it)}")
                elif kind == "draw":
                    lab = o.get("lab_dl")
                    if not lab or lab[2] != letter_of(clef, it) or lab[3] != side_of(it):
                        errs.append(f"{wid} {pl}{i}: draw label differs from data")
                    expected_key[(wid, pl, i)] = ("draw", lab[2] if lab else "?", lab[3] if lab else "?")
                elif kind == "spot":
                    nt, lab = o.get(""), o.get("lab_pl")
                    if not nt or not lab:
                        errs.append(f"{wid} {pl}{i}: missing note or printed name")
                        continue
                    expected_key[(wid, pl, i)] = "OK" if lab[2] == nt["letter"] else nt["letter"]
                elif kind == "pair":
                    na, nb = o.get("a"), o.get("b")
                    if not na or not nb or (na["step"], nb["step"]) != tuple(it) or na["step"] == nb["step"]:
                        errs.append(f"{wid} {pl}{i}: pair differs from data")
                        continue
                    expected_key[(wid, pl, i)] = "1" if na["hy"] < nb["hy"] else "2"   # smaller y = higher on the page
            # per-part range rules
            allst = [s for it in items for s in ([it[0]] if kind == "spot" else it if kind == "pair" else [it])] if kind not in ("word",) else []
            if kind in ("name", "draw") and n == 1 and set(allst) != set(ABOVE):
                errs.append(f"{wid}: worksheet 1 steps must cover exactly {ABOVE}")
            if kind in ("name", "draw") and n == 2 and set(allst) != set(BELOW):
                errs.append(f"{wid}: worksheet 2 steps must cover exactly {BELOW}")
            if kind in ("name", "draw", "count") and n in (3, 4) and set(allst) != set(LED12):
                errs.append(f"{wid}: steps do not cover all 12 ledger-zone positions")
            if kind in ("name", "draw") and any(items[i] == items[i + 1] for i in range(len(items) - 1)):
                errs.append(f"{wid}: repeated neighbouring note")
            if kind == "draw":
                # each (letter, side) must identify exactly one step inside the range used
                seen = {}
                for s in range(-6, 15):
                    if s < 0 or s > 8:
                        seen.setdefault((letter_of(clef, s), side_of(s)), []).append(s)
                for it in items:
                    if len([s for s in seen[(letter_of(clef, it), side_of(it))] if n_ledger(s) <= 3]) != 1:
                        errs.append(f"{wid}: draw label for step {it} is ambiguous")
                        break
            if kind == "spot":
                nw = sum(1 for s, p in items if p != letter_of(clef, s))
                if not 6 <= nw <= 10:
                    errs.append(f"{wid}: {nw} wrong names (want 6-10)")
    # ---- keys
    key = {}
    rx = r'<div class="kc" data-ws="(\w+)" data-part="(\w)" data-item="(\d+)" data-ans="(\w+)"><i>(\d+)</i><b>(\w+)</b></div>'
    for m in re.finditer(rx, html):
        wid, pl, item, ans, si, shown = m.group(1), m.group(2), int(m.group(3)), m.group(4), int(m.group(5)), m.group(6)
        if (wid, pl, item) in key:
            errs.append(f"key: {wid}{pl} item {item} twice")
        if si != item or shown != ans:
            errs.append(f"key: {wid}{pl} item {item} shows {shown}/{si}, data {ans}")
        key[(wid, pl, item)] = ans
    if html.count('class="kc"') != len(key):
        errs.append("key: unparsed key cells")
    for k, v in expected_key.items():
        if isinstance(v, tuple):
            _, letter, side = v
            wid, pl, i = k
            part_items = [p_ for p_ in all_ws[({"T": "treble", "B": "bass"}[wid[0]], int(wid[1]))]["parts"] if p_["letter"] == pl][0]["items"]
            per = 12 if len(part_items) == 12 else 10
            row, col = divmod(i - 1, per)
            nt = kd.get((wid, pl), {}).get((row, i))
            lab = kd.get((wid, pl), {}).get("labels", {}).get((row, i))
            if not nt or not lab:
                errs.append(f"draw key {wid}{pl} item {i}: note or label missing")
                continue
            if nt["letter"] != letter or side_of(nt["step"]) != side or lab[2] != letter:
                errs.append(f"draw key {wid}{pl} item {i}: key note reads {nt['letter']} {side_of(nt['step'])}, worksheet asks {letter} {side}")
            # the notehead must be the nearest note with that letter on that side (one possibility within three ledger lines)
        else:
            if key.get(k) != v:
                errs.append(f"key {k}: shows {key.get(k)}, drawn worksheet gives {v}")
    nd = sum(1 for v in expected_key.values() if isinstance(v, tuple))
    nonkey = len(expected_key) - nd
    if len(key) != nonkey:
        errs.append(f"key: {len(key)} text cells for {nonkey} text answers")
    for wid_pl, d in kd.items():
        if len([k for k in d if k != "labels"]) != sum(1 for k, v in expected_key.items() if isinstance(v, tuple) and k[:2] == wid_pl):
            errs.append(f"draw key {wid_pl}: wrong number of notes")
    return errs, nnotes, len(key) + nd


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
   const svgs = [...document.querySelectorAll('.hero2 svg, .lcard svg')].map(s => { const sr = s.getBoundingClientRect(); const par = s.parentElement.getBoundingClientRect();
      return { r: [sr.left, sr.top, sr.right, sr.bottom], p: [par.left, par.top, par.right, par.bottom] }; });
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
    for i, pg in enumerate(rd.pages):
        t = (pg.extract_text() or "").upper().replace("\n", " ")
        n = i + 1
        if len(t.strip()) < 40:
            errs.append(f"PDF page {n} looks blank")
        if "PREVIEW" in t:
            errs.append(f"PDF page {n}: contains a watermark")
        if P_WS0 <= n < P_KEY0:
            k = n - P_WS0
            c, d = CLEFS[k // NWS], k % NWS + 1
            if CLEF_LABEL[c].upper() not in t or f"{d}. {WS_TITLE[d].upper()}" not in t:
                errs.append(f"PDF page {n}: worksheet heading for {c} {d} missing")
        if P_KEY0 <= n < P_TERMS and "ANSWER KEY" not in t:
            errs.append(f"PDF page {n}: answer key heading missing")
    prd = PdfReader(PREVIEW_PDF)
    for i in range(4):
        t = prd.pages[i].extract_text() or ""
        if t.count("PREVIEW") != 1:
            errs.append(f"preview PDF page {i + 1}: watermark appears {t.count('PREVIEW')} times, expected once")
        if "ANSWER KEY" in t.upper().replace("ANSWER KEY ON PAGE", ""):
            errs.append(f"preview PDF page {i + 1}: shows an answer key")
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
        if not tt.startswith("Ledger Lines Note Reading Worksheets"):
            errs.append("UPLOAD.md: title must lead with Ledger Lines Note Reading Worksheets")
    for need in ("$4.50", f"{TOTAL_PAGES} pages", "12 "):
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
    tags, subs = set(load_json("TAG-OPTIONS.json")["options"]), set(load_json("SUBJECT-OPTIONS.json"))
    if not 1 <= len(tj["tags"]) <= 6 or any(t not in tags for t in tj["tags"]):
        errs.append(f"tpt.json tags invalid: {tj['tags']}")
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
    return errs


def check():
    errs = []
    if note_name("treble", -2) != ("C", 4) or note_name("bass", 10) != ("C", 4):
        errs.append("middle C misplaced on the ledger lines")
    if [letter_of("treble", s) for s in (10, 12, 14)] != list("ACE") or [letter_of("bass", s) for s in (-2, -4, -6)] != list("ECA"):
        errs.append("ledger-line landmarks wrong")
    e2, nn, nk = verify_html()
    errs += e2
    e3, n3 = verify_geometry_files(["cover.html", "p3.html"])
    errs += e3
    errs += verify_preview_html()
    errs += verify_pages_layout()
    errs += verify_squares()
    errs += verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:60]))
        sys.exit(1)
    print(f"CHECK OK: 12 worksheets; {nn} rendered notes recomputed from staff geometry in both clefs (clef position, ledger line count/length/centring, stems, "
          f"cells, answer zones ok; +{n3} on cover/preview); {nk} key entries recomputed from the drawn worksheets (letters, ledger-line counts, words, "
          f"spot-the-mistake verdicts, higher notes, drawn answer notes); pages inside margins; cover and previews: no overlaps, padding ok; "
          f"PDF {TOTAL_PAGES} Letter pages, preview 4 (one watermark each, no key), fonts embedded; images 2000x2000; UPLOAD.md and tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
