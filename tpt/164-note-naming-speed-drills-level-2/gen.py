#!/usr/bin/env python3
"""Note Naming Speed Drills, Level 2 (TpT 164): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify notes, answer keys, notation geometry, layout, clipping, pages, fonts and files

Model: a drill item is (staff step, accidental) in a clef. Step 0 is the bottom staff line, +1 per line/space upward
(lines are even, spaces odd, ledger lines are even steps below 0 or above 8). The generator names a note from the clef's
BOTTOM-LINE pitch (treble E4, bass G2, alto F3). `--check` does not trust that: it parses the rendered HTML and recomputes
every note name from the drawn geometry (y of the notehead against the staff lines and the clef glyph's own anchor pitch:
G4 for the G clef, F3 for the F clef, C4 for the C clef), then verifies the clef position, ledger lines (count, placement,
width), stem direction and side, the accidental (glyph, position before the head, no collision with ledger lines, heads,
barlines, clef or cell number) and the answer zone, and compares every answer-key entry to its drill item, item by item.

Convention used for accidentals (printed on the student guide and the teacher notes): an accidental stands before its
notehead and, in real music, lasts to the end of the bar. Here EVERY NOTE HAS ITS OWN BAR (a barline follows each note), so
an accidental affects only the note it stands in front of. No naturals, key signatures or double accidentals are used.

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

SLUG = "note-naming-speed-drills-level-2"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#6D3FC8"   # violet: not used by the 12 latest covers (152-163), 043 (orange) or 163 (cobalt)
TITLE = "Note Naming Speed Drills, Level 2"
UPLOAD_TITLE = "Note Naming Speed Drills Level 2: Ledger Lines, Sharps, Flats | Treble Bass Alto"
PRICE = "4.00"

# ------------------------------------------------------------------ music model
LETTERS = "CDEFGAB"
CLEFS = ["treble", "bass", "alto"]
CLEF_PREFIX = {"treble": "T", "bass": "B", "alto": "A"}
CLEF_LABEL = {"treble": "Treble clef", "bass": "Bass clef", "alto": "Alto clef"}
BOTTOM_LINE = {"treble": ("E", 4), "bass": ("G", 2), "alto": ("F", 3)}
CLEF_GLYPH = {"treble": 0xE050, "bass": 0xE062, "alto": 0xE05C}
CLEF_STEP = {"treble": 2, "bass": 6, "alto": 4}      # staff step the clef glyph's origin sits on
CLEF_W = {"treble": 671, "bass": 684, "alto": 699}   # glyph advance/bbox right edge, Bravura units (1000 = 4 spaces)
GLYPH_CLEF = {v: k for k, v in CLEF_GLYPH.items()}
ACC_GLYPH = {"#": 0xE262, "b": 0xE260}
GLYPH_ACC = {v: k for k, v in ACC_GLYPH.items()}
ACC_BOX = {"#": (249, 350, -348), "b": (226, 439, -175)}   # width, top, bottom in Bravura units (y up)
HEAD_GLYPH = 0xE0A4
HEAD_W = 1.18
NDRILL = 5
PER_DRILL = 40
COLS, ROWS = 5, 8
TOPK, BOTK = 3.9, 3.6      # staff-space padding above and below the staff in a row
ACC_STEPS = (-4, 12)       # accidentals only on notes up to two ledger lines out (so a row stays short)
S_DRILL = 5.0

SHARP_OK = set("CDFGA")   # no E#, B#
FLAT_OK = set("DEGAB")    # no Cb, Fb


def note_name(clef, step, acc=""):
    """Generator naming: diatonic count up from the bottom line. Returns (name, octave)."""
    letter, octave = BOTTOM_LINE[clef]
    dn = octave * 7 + LETTERS.index(letter) + step
    return LETTERS[dn % 7] + acc, dn // 7


SYM = {"#": '<span class="bv">&#xE262;</span>', "b": '<span class="bv">&#xE260;</span>'}


def acc_html(name):
    """'F#' -> F plus the Bravura sharp glyph (so no text font has to carry the symbol)."""
    if len(name) == 1:
        return name
    return f'{name[0]}<span class="bv">&#x{ACC_GLYPH[name[1]]:X};</span>'


# ------------------------------------------------------------------ the 15 drills
# (title, step lo, step hi, accidental probability, skill line)
LEVELS = [
    ("Ledger lines above and below", -4, 12, 0.0, "Staff plus two ledger lines each way."),
    ("Up to three ledger lines", -6, 14, 0.0, "Up to three ledger lines each way."),
    ("Sharps and flats in the staff", 0, 8, 0.65, "Sharps and flats on lines and spaces."),
    ("Sharps and flats on ledger lines", -4, 12, 0.55, "Sharps and flats with ledger lines."),
    ("Mixed challenge", -6, 14, 0.40, "Everything, up to three ledger lines."),
]


def drill_id(clef, n):
    return f"{CLEF_PREFIX[clef]}{n}"


def acc_options(clef, step):
    if not ACC_STEPS[0] <= step <= ACC_STEPS[1]:
        return []
    letter = note_name(clef, step)[0]
    opts = []
    if letter in SHARP_OK:
        opts.append("#")
    if letter in FLAT_OK:
        opts.append("b")
    return opts


def build_drill(clef, n):
    title, lo, hi, accp, _ = LEVELS[n - 1]
    pool = list(range(lo, hi + 1))
    for attempt in range(2000):
        rng = random.Random(f"nns2-{clef}-{n}-{attempt}")
        weights = [2 if (s < 0 or s > 8) else 1 for s in pool]
        steps = []
        for i in range(PER_DRILL):
            ok = [(p_, w_) for p_, w_ in zip(pool, weights)
                  if (not steps or p_ != steps[-1]) and not (i >= COLS and p_ == steps[i - COLS])]
            unseen = [p_ for p_, _ in ok if p_ not in steps]
            need = len(set(pool) - set(steps))
            if unseen and need >= PER_DRILL - i:
                steps.append(rng.choice(unseen))
            else:
                steps.append(rng.choices([p_ for p_, _ in ok], [w_ * (3 if p_ in unseen else 1) for p_, w_ in ok])[0])
        if set(steps) != set(pool):
            continue
        items = []
        for s in steps:
            acc = ""
            if accp:
                o = acc_options(clef, s)
                p = accp
                if n == 4:
                    p = 0.85 if (s < 0 or s > 8) else 0.3
                if o and rng.random() < p:
                    acc = rng.choice(o)
            items.append((s, acc))
        if accp:
            na = sum(1 for _, a in items if a)
            if na < int(PER_DRILL * accp * 0.8):
                continue
            if sum(1 for _, a in items if a == "#") < 4 or sum(1 for _, a in items if a == "b") < 4:
                continue
            if n == 4 and sum(1 for s, a in items if a and (s < 0 or s > 8)) < 10:
                continue
        if any(items[i] == items[i + 1] for i in range(len(items) - 1)):
            continue
        if any(items[i] == items[i + COLS] for i in range(len(items) - COLS)):
            continue
        return items
    raise RuntimeError(f"no valid draw for {clef} {n}")


def make_drills():
    return {(c, n): build_drill(c, n) for c in CLEFS for n in range(1, NDRILL + 1)}


def ledger_table():
    """Names of the notes ON ledger lines 1-3 below and above the staff, per clef (letters only)."""
    out = {}
    for c in CLEFS:
        below = [note_name(c, -2 * k)[0] for k in (1, 2, 3)]
        above = [note_name(c, 8 + 2 * k)[0] for k in (1, 2, 3)]
        out[c] = (below, above)
    return out


# ------------------------------------------------------------------ notation drawing
def fx(v):
    return f"{v:.2f}"


def g(cp, x, y, size, cls="", fill="#000", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{fx(x)}" y="{fx(y)}" font-family="Bravura" font-size="{fx(size)}" fill="{fill}"{extra}>&#x{cp:X};</text>'


def stem_len(step, S):
    return max(3.5 * S, abs(step - 4) / 2 * S)


def staff_open(w, h, S, top, ctx, x0=2.0):
    out = [f'<svg class="ns" data-ctx="{ctx}" data-s="{S}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fx(w)} {fx(h)}" '
           f'width="{fx(w)}pt" height="{fx(h)}pt" style="display:block">']
    for k in range(5):
        y = top + k * S
        out.append(f'<line class="sl" x1="{fx(x0)}" y1="{fx(y)}" x2="{fx(w - 2)}" y2="{fx(y)}" stroke="#000" stroke-width="{fx(0.13 * S)}"/>')
    return out


def clef_svg(clef, S, top, x=3.0):
    bottom = top + 4 * S
    y = bottom - CLEF_STEP[clef] * S / 2
    return g(CLEF_GLYPH[clef], x, y, 4 * S, "clef")


def note_svg(clef, step, acc, cx, S, top, item=None):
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
    if acc:
        # the accidental clears the ledger lines of its own note (they reach 0.4 spaces left of the head)
        right = left - (ext + 0.25 * S if leds else 0.3 * S)
        w = ACC_BOX[acc][0] * 4 * S / 1000
        out.append(g(ACC_GLYPH[acc], right - w, y, 4 * S, "acc"))
    out.append(g(HEAD_GLYPH, left, y, 4 * S, "head"))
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


def drill_row_svg(clef, did, row, items, S=S_DRILL, w=540.0, answer=True, numbers=True):
    """One staff row of COLS notes. Each note has its own bar (barline after it), a cell number and an answer line."""
    top = TOPK * S
    yb = top + 4 * S + BOTK * S
    h = yb + (2.8 * S if answer else 0)
    out = staff_open(w, h, S, top, f"drill:{did}:{row}")
    out.append(clef_svg(clef, S, top))
    x_start = 3 + 3.0 * S + 6
    cw = (w - 2 - x_start) / COLS
    for k, (step, acc) in enumerate(items):
        idx = row * COLS + k + 1
        cl = x_start + k * cw
        cx = cl + 0.58 * cw
        if answer:
            out.append(f'<rect class="az" x="{fx(cx - 4.4 * S)}" y="{fx(yb + 0.1 * S)}" width="{fx(8.8 * S)}" height="{fx(2.6 * S)}" fill="#fff"/>')
            out.append(f'<line class="al" x1="{fx(cx - 3.8 * S)}" y1="{fx(yb + 1.9 * S)}" x2="{fx(cx + 3.8 * S)}" y2="{fx(yb + 1.9 * S)}" '
                       f'stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
        out.append(note_svg(clef, step, acc, cx, S, top, item=idx))
        if numbers:
            out.append(f'<text class="num" x="{fx(cl + 4)}" y="{fx(1.7 * S)}" font-family="Oswald" font-weight="500" font-size="{fx(1.7 * S)}">{idx}</text>')
        bx = cl + cw
        if k < COLS - 1:
            out.append(f'<line class="bar" x1="{fx(bx)}" y1="{fx(top)}" x2="{fx(bx)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
        else:
            out.append(f'<line class="bar" x1="{fx(bx - 0.5 * S)}" y1="{fx(top)}" x2="{fx(bx - 0.5 * S)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
            out.append(f'<line class="barf" x1="{fx(bx - 0.17 * S)}" y1="{fx(top)}" x2="{fx(bx - 0.17 * S)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(0.5 * S)}"/>')
    out.append("</svg>")
    return "".join(out)


def label_svg(letter_name, cx, y, col="#000", fs=13):
    name = letter_name
    if len(name) == 1:
        inner = name
    else:
        inner = f'{name[0]}<tspan dy="{-0.3 * fs * 1.2:.1f}" font-family="Bravura" font-weight="400" font-size="{fs * 1.2:.1f}">&#x{ACC_GLYPH[name[1]]:X};</tspan>'
    return (f'<text class="rl" x="{fx(cx)}" y="{fx(y)}" text-anchor="middle" font-family="Oswald" font-weight="700" '
            f'font-size="{fs}" fill="{col}">{inner}</text>')


def row_svg(clef, notes, ctx, w, S, labels=True, mark_c=False):
    """A staff with several notes in a row and the name under each (reference pages)."""
    top = TOPK * S
    lab_h = 22 if labels else 0
    h = top + 4 * S + BOTK * S + lab_h
    out = staff_open(w, h, S, top, ctx)
    out.append(clef_svg(clef, S, top))
    n = len(notes)
    x_start = 3 + 3.0 * S + 10
    gap = (w - 6 - x_start) / n
    for i, (step, acc) in enumerate(notes):
        cx = x_start + gap * (i + 0.5)
        out.append(note_svg(clef, step, acc, cx, S, top))
        if labels:
            nm, octv = note_name(clef, step, acc)
            col = ACCENT if (step < 0 or step > 8) else "#000"
            out.append(label_svg(nm, cx, h - 6, col))
    out.append("</svg>")
    return "".join(out)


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
.bv { font-family: 'Bravura'; font-weight: 400; line-height: 0; position: relative; top: -.3em; }
svg.ns { position: relative; z-index: 2; }
.top { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.2pt solid #000; padding-bottom: 6pt; }
.h { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .01em; line-height: 1; }
.top .t { font-size: 22pt; }
.top .t small { display: block; font-family: 'Oswald'; font-weight: 300; text-transform: none; font-size: 12pt; letter-spacing: 0; margin-top: 4pt; }
.tag { text-align: right; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag .lv.ak { background: ACCENT; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 10.5pt; margin-top: 3pt; }
.name { display: flex; gap: 14pt; align-items: flex-end; font-size: 12pt; margin: 8pt 0 4pt; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.3in; }
.name span.sc { flex: 0 0 .5in; }
.how { font-size: 10.5pt; margin: 2pt 0 4pt; line-height: 1.28; }
.how b { font-weight: 700; }
.grid { display: block; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 1; }
.kb { margin-top: 8pt; }
.kb .kt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; border-bottom: 1pt solid #000; padding-bottom: 2pt; margin-bottom: 3pt; display: flex; justify-content: space-between; }
.kb .kt span { font-weight: 300; text-transform: none; font-size: 10pt; }
.kg { display: grid; grid-template-columns: repeat(10, 1fr); }
.kc { height: 21pt; line-height: 1; overflow: hidden; display: flex; align-items: baseline; gap: 4pt; padding: 4pt 3pt; border-bottom: .5pt solid #bbb; }
.kc i { font-style: normal; font-family: 'Oswald'; font-weight: 300; font-size: 8.5pt; width: 11pt; text-align: right; }
.kc b { font-family: 'Oswald'; font-weight: 700; font-size: 14pt; color: ACCENT; }
.kc .bv { font-size: 14pt; margin-left: 1pt; color: ACCENT; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 11pt 0 4pt; letter-spacing: .02em; }
.doc p, .doc li { font-size: 11pt; line-height: 1.36; margin: 0 0 5pt; }
.doc ul, .doc ol { margin: 0 0 4pt; padding-left: 18pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 8pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 10pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 3.5pt 6pt; text-align: left; vertical-align: top; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; }
.doc td .bv { font-size: 11pt; }
.small { font-size: 9pt !important; color: #333; }
.steps { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8pt; margin: 6pt 0 8pt; }
.steps div { border: 1.3pt solid #000; border-radius: 6pt; padding: 6pt 7pt; font-size: 10.5pt; line-height: 1.3; }
.steps b { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12pt; }
.steps b em { font-style: normal; color: ACCENT; }
.bands { display: grid; grid-template-columns: repeat(4, 1fr); gap: 6pt; margin: 4pt 0 6pt; }
.bands div { border: 1.3pt solid #000; border-radius: 6pt; text-align: center; padding: 4pt 2pt; font-size: 9.5pt; line-height: 1.2; }
.bands b { display: block; font-family: 'Oswald'; font-weight: 700; font-size: 16pt; color: ACCENT; }
.refrow { margin: 3pt 0 8pt; }
.refrow .rt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12.5pt; margin: 8pt 0 0; }
.refrow .rt span { font-weight: 300; text-transform: none; font-size: 10.5pt; margin-left: 6pt; }
.refrow svg { display: block; width: 100%; height: auto; }
.pcover { padding: 0; }
.pcover .sqwrap { width: 8.5in; height: 8.5in; overflow: hidden; position: relative; }
.pcover .sqwrap .sq { position: absolute; left: 0; top: 0; transform: scale(.816); transform-origin: 0 0; }
.pcover .inside { padding: .32in .6in 0; font-size: 11.5pt; line-height: 1.4; }
.pcover .inside h3 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 0 0 4pt; }
.pcover .inside ul { margin: 0; padding-left: 18pt; columns: 2; column-gap: 24pt; }
.pcover .inside li { margin: 0 0 3pt; break-inside: avoid; }
""".replace("ACCENT", ACCENT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}{SQ_CSS}</style></head><body>{"".join(pages)}</body></html>')


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"

# page numbers
P_COVER, P_TEACH, P_GUIDE, P_REF, P_PROG = 1, 2, 3, 4, 5
P_DR0 = 6


def drill_page_no(clef, n):
    return P_DR0 + CLEFS.index(clef) * NDRILL + n - 1


P_KEY0 = P_DR0 + 3 * NDRILL       # 21
P_TERMS = P_KEY0 + 3              # 24
TOTAL_PAGES = P_TERMS


def key_page_no(clef):
    return P_KEY0 + CLEFS.index(clef)


def drill_page(clef, n, items, watermark=False):
    did = drill_id(clef, n)
    title, _, _, accp, skill = LEVELS[n - 1]
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    rows = "".join(drill_row_svg(clef, did, r, items[r * COLS:(r + 1) * COLS]) for r in range(ROWS))
    if accp:
        how = (f'<div class="how"><b>Set a timer for one minute.</b> Write the letter name under each note, left to right, row by row; '
               f'skip any you are unsure of. Write a sharp or flat after the letter: {acc_html("F#")} or {acc_html("Bb")} '
               f'(F# and Bb are fine). Each note has its own bar, so an accidental counts for that note only.</div>')
    else:
        how = ('<div class="how"><b>Set a timer for one minute.</b> Write the letter name under each note, left to right, row by row; '
               'skip any you are unsure of. A short line through a note is a ledger line: count from the staff to find the name.</div>')
    return (f'<section class="page">{wm}'
            f'<div class="top"><div class="h t">Note Naming Speed Drills · Level 2<small>{n}. {escape(title)}</small></div>'
            f'<div class="tag"><div class="lv">{CLEF_LABEL[clef].upper()} · {n}</div><div class="ln">{escape(skill)}</div></div></div>'
            f'<div class="name">Name<span></span>Date<span class="d"></span>Correct<span class="sc"></span>/ {PER_DRILL}</div>{how}'
            f'<div class="grid">{rows}</div><div style="flex:1"></div>'
            f'{foot(COPY, f"Answer key on page {key_page_no(clef)} · Page {drill_page_no(clef, n)}")}</section>')


def key_block(clef, n, items):
    did = drill_id(clef, n)
    cells = "".join(f'<div class="kc" data-drill="{did}" data-item="{i + 1}" data-ans="{note_name(clef, s, a)[0]}">'
                    f'<i>{i + 1}</i><b>{acc_html(note_name(clef, s, a)[0])}</b></div>' for i, (s, a) in enumerate(items))
    return (f'<div class="kb"><div class="kt"><div>{CLEF_LABEL[clef]} · drill {n}<span> · {escape(LEVELS[n - 1][0])}</span></div>'
            f'<span>page {drill_page_no(clef, n)}</span></div><div class="kg">{cells}</div></div>')


def key_page(clef, drills):
    return (f'<section class="page">'
            f'<div class="top"><div class="h t">Answer Key<small>{CLEF_LABEL[clef]}, drills 1 to {NDRILL}</small></div>'
            f'<div class="tag"><div class="lv ak">ANSWER KEY</div><div class="ln">Numbers match the notes, row by row</div></div></div>'
            f'{"".join(key_block(clef, n, drills[(clef, n)]) for n in range(1, NDRILL + 1))}'
            f'<div style="flex:1"></div>{foot(COPY, f"Answer key · Page {key_page_no(clef)}")}</section>')


def best_rows(clef, n, items, k=2):
    """Rows of a drill that show the drill's skill best (used for the cover and the level cards)."""
    scored = []
    for r in range(ROWS):
        row = items[r * COLS:(r + 1) * COLS]
        led = sum(1 for s, a in row if s < 0 or s > 8)
        acc = sum(1 for s, a in row if a)
        both = sum(1 for s, a in row if a and (s < 0 or s > 8))
        deep = sum(1 for s, a in row if s <= -4 or s >= 12 or s <= -6 or s >= 14)
        scored.append((both * 4 + acc * 2 + led + deep * 0.5, r))
    scored.sort(key=lambda t: (-t[0], t[1]))
    return sorted(r for _, r in scored[:k])


# ------------------------------------------------------------------ student / teacher pages
def teacher_page(drills):
    lev = "".join(f"<tr><td>{i + 1}</td><td>{escape(t)}</td><td>{escape(s)}</td></tr>" for i, (t, _, _, _, s) in enumerate(LEVELS))
    ranges = "".join(f"<tr><td>{CLEF_LABEL[c]}</td><td>{drill_page_no(c, 1)}–{drill_page_no(c, NDRILL)}</td>"
                     f"<td>Drills 1–{NDRILL}. Answer key on page {key_page_no(c)}.</td></tr>" for c in CLEFS)
    timing = ('<table><tr><th>Time</th><th>What happens</th></tr>'
              '<tr><td>30 sec</td><td><b>Ready.</b> Hand out the drill face down or ask students to name the clef and the first note only. Name and date.</td></tr>'
              '<tr><td>60 sec</td><td><b>Go.</b> Start the timer. Students write a letter name under every note they can, row by row.</td></tr>'
              '<tr><td>10 sec</td><td><b>Pencils down.</b> Students draw a line after their last answer.</td></tr>'
              '<tr><td>2 min</td><td><b>Check.</b> Swap with a partner or use the key. Count correct answers (out of 40).</td></tr>'
              '<tr><td>1 min</td><td><b>Record.</b> Colour one bar on the progress chart. About 5 minutes in all.</td></tr></table>')
    return (f'<section class="page doc"><div class="rule"><h1>Teacher Notes</h1><div class="l" style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'Note Naming Speed Drills, Level 2 · treble, bass and alto clef</div></div>'
            f'<h2>What this is</h2><p>{3 * NDRILL} one-minute drills, {NDRILL} in each clef, of {PER_DRILL} single notes each ({3 * NDRILL * PER_DRILL} notes in all). '
            f'It practises what comes after the lines and spaces: ledger lines above and below the staff, and sharps and flats. '
            f'Students should already read the staff in the clef they are using. The answer is the letter name only (no octave).</p>'
            f'<h2>Timing routine</h2>{timing}'
            f'<p>Repeat a drill another day for a new score. Beginners can start with 90 seconds and work down to 60.</p>'
            f'<h2>Accidental convention used</h2><p>A sharp {SYM["#"]} or flat {SYM["b"]} stands before its note. In real music it lasts to the end of the bar; '
            f'here <b>every note has its own bar</b> (a barline follows each note), so an accidental affects only the note it stands in front of. '
            f'Names are written as a letter and the accidental: {acc_html("F#")}, {acc_html("Bb")} (F# and Bb are fine). '
            f'There are no naturals, key signatures or double accidentals, and no E{SYM["#"]}, B{SYM["#"]}, C{SYM["b"]} or F{SYM["b"]}. '
            f'Accidentals appear only on notes with up to two ledger lines.</p>'
            f'<h2>The five levels (same in every clef)</h2><table><tr><th>#</th><th>Level</th><th>What is on the page</th></tr>{lev}</table>'
            f'<p>Pages: treble drills {drill_page_no("treble", 1)}–{drill_page_no("treble", NDRILL)}, bass {drill_page_no("bass", 1)}–{drill_page_no("bass", NDRILL)}, alto {drill_page_no("alto", 1)}–{drill_page_no("alto", NDRILL)}; answer keys on pages {key_page_no("treble")}–{key_page_no("alto")}. Alto clef: the C clef is centred on the middle line, which is middle C (C4). Scoring bands on the student guide: 20 getting there, 30 solid, 35 fast, 40 lightning. '
            f'They are personal goals, not grades.</p>'
            f'<p class="small">Supports National Core Arts Standards, Music, Anchor Standard 4 (notation reading) as a fluency warm-up. '
            f'No songs, lyrics or copyrighted characters are used.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TEACH}")}</section>')


def guide_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    ex = [(1, "#"), (4, "b"), (-2, "#"), (10, "b")]
    exrow = row_svg("treble", ex, "ex:treble", 360, 6.2, labels=True)
    t = ledger_table()
    tr, bs, al = t["treble"], t["bass"], t["alto"]
    def trip(x):
        return " ".join(x)
    return (f'<section class="page doc">{wm}<div class="rule"><h1>How to Drill</h1><div class="l" style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'A student guide: ledger lines, sharps and flats, beat your best</div></div>'
            f'<div class="steps"><div><b><em>1</em> Ready</b>Name and date. Pencil ready. Eyes on note 1, top left.</div>'
            f'<div><b><em>2</em> Go</b>The timer starts. Write each letter under its note, row by row.</div>'
            f'<div><b><em>3</em> Stop</b>Pencils down when time is called. Draw a line after your last answer.</div>'
            f'<div><b><em>4</em> Check</b>Use the key. Count correct answers (out of 40) and colour the progress chart.</div></div>'
            f'<h2>Scoring (out of 40)</h2><div class="bands"><div><b>20</b>Getting there</div><div><b>30</b>Solid</div><div><b>35</b>Fast</div><div><b>40</b>Lightning</div></div>'
            f'<p>Only correct answers count. Skip a note you are not sure of, finish the row, then go back.</p>'
            f'<h2>Ledger lines</h2><p>A ledger line is a short extra line above or below the staff. Count from the staff: line, space, line, space. '
            f'Notes <b>on</b> the first, second and third ledger line are on page {P_REF}. Quick landmarks:</p>'
            f'<ul><li><b>Treble</b> above the staff: {trip(tr[1])}; below: {trip(tr[0])}. Middle C is on the first ledger line below.</li>'
            f'<li><b>Bass</b> above the staff: {trip(bs[1])}; below: {trip(bs[0])}. Middle C is on the first ledger line above.</li>'
            f'<li><b>Alto</b> above the staff: {trip(al[1])}; below: {trip(al[0])}. Middle C is the middle line.</li></ul>'
            f'<h2>Sharps and flats</h2>'
            f'<div style="display:flex;gap:14pt;align-items:center"><div style="width:360pt;flex:none">{exrow}</div>'
            f'<div style="font-size:10.5pt;line-height:1.3">A <b>sharp</b> {SYM["#"]} raises a note a half step, a <b>flat</b> {SYM["b"]} lowers it. '
            f'Keep the letter and add the symbol: {acc_html("F#")}, {acc_html("Bb")}, {acc_html("C#")}, {acc_html("Ab")}.</div></div>'
            f'<ul><li>The symbol stands <b>before</b> the note, on the same line or space.</li>'
            f'<li><b>Bars:</b> an accidental lasts to the end of the bar. In these drills every note has its own bar, so it counts for that note only.</li>'
            f'<li>Write {acc_html("F#")} or F#, {acc_html("Bb")} or Bb: both are right. You will not meet naturals, E{SYM["#"]}, B{SYM["#"]}, C{SYM["b"]} or F{SYM["b"]}.</li></ul>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_GUIDE}")}</section>')


REF_STEPS = list(range(-6, 15))


def ref_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    rows = []
    for c in CLEFS:
        extra = {"treble": "middle C is on the first ledger line below the staff",
                 "bass": "middle C is on the first ledger line above the staff",
                 "alto": "middle C is on the middle line"}[c]
        rows.append(f'<div class="refrow"><div class="rt">{CLEF_LABEL[c]}<span>{extra}</span></div>'
                    f'{row_svg(c, [(s, "") for s in REF_STEPS], f"ref:{c}", 540, 6.0, labels=True)}</div>')
    t = ledger_table()
    trs = "".join(f'<tr><td>{CLEF_LABEL[c]}</td>' + "".join(f'<td data-clef="{c}" data-led="b{k + 1}">{t[c][0][k]}</td>' for k in range(3)) +
                  "".join(f'<td data-clef="{c}" data-led="a{k + 1}">{t[c][1][k]}</td>' for k in range(3)) + '</tr>' for c in CLEFS)
    return (f'<section class="page doc">{wm}<div class="rule"><h1>Ledger Line Reference</h1><div class="l" style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'Every note from three ledger lines below to three above · violet letters are outside the staff</div></div>'
            f'{"".join(rows)}'
            f'<h2>Notes on the ledger lines themselves</h2>'
            f'<table><tr><th>Clef</th><th>Below 1</th><th>Below 2</th><th>Below 3</th><th>Above 1</th><th>Above 2</th><th>Above 3</th></tr>{trs}</table>'
            f'<p class="small">Below 1 means the first ledger line below the staff, counting away from the staff. '
            f'Notes keep going up and down the alphabet: A B C D E F G, then start again. A sharp or flat keeps the letter.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_REF}")}</section>')


def progress_page():
    rh, slot = 3.3, 34.0
    blocks = []
    for c in CLEFS:
        W = 30 + slot * NDRILL * 3 + 4
        H = 40 * rh + 32
        out = [f'<svg viewBox="0 0 {W} {H}" width="{W}pt" height="{H}pt" style="display:block;margin:0 auto" xmlns="http://www.w3.org/2000/svg">']
        for v in range(0, 41):
            y = 4 + (40 - v) * rh
            heavy = v % 5 == 0
            out.append(f'<line x1="30" y1="{y:.2f}" x2="{W - 4}" y2="{y:.2f}" stroke="{"#000" if heavy else "#ccc"}" stroke-width="{0.9 if heavy else 0.4}"/>')
            if heavy:
                out.append(f'<text x="26" y="{y + 3:.2f}" text-anchor="end" font-family="Oswald" font-weight="500" font-size="8">{v}</text>')
        gy = 4 + (40 - 30) * rh
        out.append(f'<line x1="30" y1="{gy}" x2="{W - 4}" y2="{gy}" stroke="{ACCENT}" stroke-width="1.6" stroke-dasharray="5 3"/>')
        for k in range(NDRILL * 3 + 1):
            x = 30 + k * slot
            heavy = k % 3 == 0
            out.append(f'<line x1="{x}" y1="4" x2="{x}" y2="{4 + 40 * rh}" stroke="#000" stroke-width="{1.0 if heavy else 0.4}"/>')
        for k in range(NDRILL * 3):
            out.append(f'<text x="{30 + k * slot + slot / 2}" y="{4 + 40 * rh + 11}" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="8">{k % 3 + 1}</text>')
        for k in range(NDRILL):
            out.append(f'<text x="{30 + k * 3 * slot + 1.5 * slot}" y="{4 + 40 * rh + 24}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="9.5">DRILL {k + 1}</text>')
        out.append("</svg>")
        blocks.append(f'<div class="refrow"><div class="rt">{CLEF_LABEL[c]}<span>three tries per drill (1, 2, 3) · score out of 40 · dashed line is 30 (solid)</span></div>{"".join(out)}</div>')
    return (f'<section class="page doc"><div class="rule"><h1>My Progress Chart</h1><div class="l" style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'Colour a bar up to your score after each try</div></div>'
            f'<div class="name" style="margin-top:2pt">Name<span></span>Class<span class="d"></span></div>'
            f'{"".join(blocks)}<div style="flex:1"></div>{foot(COPY, f"Page {P_PROG}")}</section>')


def terms_page():
    return (f'<section class="page doc"><div class="rule"><h1>Terms of Use</h1>'
            f'<div class="l" style="font-family:Oswald;font-weight:300;font-size:13pt">Thank you for your purchase!</div></div>'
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
            f'<h2>Thank you, and please rate this resource</h2><p>If these drills helped your students, please leave a rating on Teachers Pay Teachers: '
            f'you earn TpT credits for feedback, and it helps other teachers find this. Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>Notes, layouts and answer keys: original work, {BRAND} by {STORE}.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TERMS}")}</section>')


# ------------------------------------------------------------------ square images + cover
SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 24px; margin-top: 30px; padding-left: .32em; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; height: 74px; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 31px; padding: 17px 0 0; white-space: nowrap; }
.sq .band em { font-style: normal; color: #B9A2F2; }
.sq .block { background: ACCENT; border-radius: 26px; width: 920px; padding: 30px; display: flex; gap: 28px; align-items: center; margin-top: 20px; }
.sq .card2 { background: #fff; border: 3px solid #000; border-radius: 16px; width: 560px; padding: 16px 20px 12px; flex: none; }
.sq .card2 .ch { display: flex; align-items: center; gap: 14px; padding-bottom: 10px; border-bottom: 3px solid #000; margin-bottom: 6px; }
.sq .card2 .tg { background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 25px; padding: 3px 12px 5px; border-radius: 6px; white-space: nowrap; letter-spacing: .03em; }
.sq .card2 .ctt { font-family: 'Oswald'; font-weight: 700; font-size: 23px; text-transform: uppercase; line-height: 1.05; }
.sq .card2 svg { display: block; width: 100%; height: auto; }
.sq .rib { display: flex; flex-direction: column; gap: 14px; width: 252px; flex: none; }
.sq .rib div { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; border-radius: 10px; background: #fff; color: #000; font-size: 33px; line-height: 1.05; padding: 12px 6px 13px; }
.sq .rib div.k { background: #000; color: #fff; font-size: 47px; padding: 14px 6px 16px; }
.sq .pill { display: inline-block; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 50px; line-height: 1; padding: 8px 22px 11px; border-radius: 9px; letter-spacing: .03em; }
.sq .body { flex: 1; width: 100%; padding-bottom: 90px; display: flex; flex-direction: column; align-items: center; min-height: 0; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; padding: 9px; }
.shot img { display: block; width: 100%; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 25px; text-align: center; margin-top: 18px; }
.lcard { border: 3px solid #000; border-radius: 12px; padding: 10px 14px 8px; background: #fff; width: 430px; }
.lcard .ct { font-family: 'Oswald'; font-weight: 700; font-size: 24px; text-transform: uppercase; line-height: 1.05; margin-bottom: 4px; }
.lcard .ct b { color: ACCENT; }
.lcard svg { display: block; width: 100%; height: auto; }
""".replace("ACCENT", ACCENT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'*{{box-sizing:border-box}}html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{body}</body></html>')


COVER_PICK = ("alto", 4)


def cover_body(drills):
    c, n = COVER_PICK
    items = drills[(c, n)]
    rows = best_rows(c, n, items, 2)
    svgs = "".join(drill_row_svg(c, drill_id(c, n), r, items[r * COLS:(r + 1) * COLS], S=10.0, w=520.0) for r in rows)
    return (f'<div class="sq"><div class="store chk">{BRAND}</div>'
            f'<div class="block chk"><div class="card2 chk"><div class="ch"><span class="tg">{CLEF_LABEL[c].upper()} · {n}</span>'
            f'<span class="ctt">{escape(LEVELS[n - 1][0])}</span></div>{svgs}</div>'
            f'<div class="rib chk"><div class="k">One-minute<br>drills</div><div>Ledger lines</div><div>Sharps and flats</div><div>3 clefs</div></div></div>'
            f'<div class="hd chk" style="font-size:72px;margin-top:40px">Note Naming</div>'
            f'<div class="hd chk" style="font-size:132px;margin-top:8px">Speed Drills</div>'
            f'<div class="chk" style="display:flex;align-items:center;gap:20px;margin-top:34px"><span class="pill">LEVEL 2</span>'
            f'<span class="sub" style="font-size:34px">Treble, bass and alto clef</span></div>'
            f'<div class="band chk" data-edge="1">Grades 5–9 <em>·</em> 15 drill pages <em>·</em> answer keys</div></div>')


def cover_square(drills):
    return sq_doc(cover_body(drills))


def cover_page(drills):
    inside = [f"{3 * NDRILL} one-minute drill pages, {PER_DRILL} notes each", "Treble, bass and alto clef (C clef on the middle line)",
              "Ledger lines: up to three above and below", "Sharps and flats before the notes",
              "Teacher notes with a timing routine", "Ledger-line reference and accidental rules",
              "Answer keys for every drill", "Progress chart: three tries per drill"]
    return (f'<section class="page pcover"><div class="sqwrap">{cover_body(drills)}</div>'
            f'<div class="inside"><h3>Inside · {TOTAL_PAGES} pages</h3><ul>{"".join(f"<li>{x}</li>" for x in inside)}</ul></div></section>')


def shot(src, width, label=""):
    lab = f'<div class="lbl chk">{label}</div>' if label else ""
    return f'<div style="width:{width}px"><div class="shot chk"><img src="{src}"></div>{lab}</div>'


def preview_square_1(img):
    labs = ["Treble · drill 2", "Bass · drill 4", "Alto · drill 5"]
    shots = "".join(shot(img[i], 284, labs[i]) for i in range(3))
    lv = "".join(f'<div><b style="font-weight:700">Drill {i + 1}</b> · {escape(t)}</div>' for i, (t, *_rest) in enumerate(LEVELS))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:24px">Ledger lines, sharps, flats</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:10px">Real student pages: 40 notes, one minute, three clefs</div>'
        f'<div style="display:flex;gap:38px;margin-top:30px">{shots}</div>'
        f'<div class="chk" style="display:flex;flex-direction:column;gap:0;width:max-content;margin-top:34px;font-family:Oswald;font-weight:300;font-size:24px;white-space:nowrap;line-height:1.25">{lv}</div>'
        f'<div class="band chk" data-edge="1">15 drills <em>·</em> 600 notes <em>·</em> grades 5–9</div></div>')


def preview_square_2(img):
    pair = "".join(shot(img[i], 430, lab) for i, lab in ((0, "Ledger line reference"), (1, "Student guide")))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:24px">Two pages to keep handy</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:10px">Ledger-line note names and accidental rules</div>'
        f'<div style="display:flex;gap:56px;margin-top:30px">{pair}</div>'
        f'<div class="band chk" data-edge="1">Teacher notes <em>·</em> reference <em>·</em> progress chart</div></div>')


def preview_square_3(drills):
    cards = []
    for n in range(1, NDRILL + 1):
        svgs = ""
        for c in CLEFS:
            items = drills[(c, n)]
            r = best_rows(c, n, items, 1)[0]
            svgs += drill_row_svg(c, drill_id(c, n), r, items[r * COLS:(r + 1) * COLS], S=4.7, w=410.0, answer=False, numbers=False)
        cards.append(f'<div class="lcard chk"><div class="ct"><b>{n}</b> · {escape(LEVELS[n - 1][0])}</div>{svgs}</div>')
    cards.append('<div class="lcard chk" style="background:%s;border-color:%s;display:flex;flex-direction:column;justify-content:center;align-items:center;'
                 'text-align:center;color:#fff"><div style="font-family:Oswald;font-weight:700;font-size:74px;line-height:1">40</div>'
                 '<div style="font-family:Oswald;font-weight:700;font-size:30px;text-transform:uppercase;line-height:1.1;margin-top:6px">notes per page</div>'
                 '<div style="font-family:Oswald;font-weight:300;font-size:28px;margin-top:10px">a new draw on every drill</div></div>' % (ACCENT, ACCENT))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:62px;margin-top:20px">Five levels in every clef</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:8px">A row from each drill: easiest first</div>'
        f'<div style="display:grid;grid-template-columns:430px 430px;gap:16px 20px;margin-top:20px;justify-content:center">{"".join(cards)}</div>'
        f'<div class="band chk" data-edge="1">Treble <em>·</em> bass <em>·</em> alto</div></div>')


# ------------------------------------------------------------------ pages + listing files
def full_pages(drills):
    pages = [cover_page(drills), teacher_page(drills), guide_page(), ref_page(), progress_page()]
    for c in CLEFS:
        pages += [drill_page(c, n, drills[(c, n)]) for n in range(1, NDRILL + 1)]
    pages += [key_page(c, drills) for c in CLEFS]
    pages.append(terms_page())
    return pages


PREVIEW_PICKS = [("r", None, 0), ("d", "treble", 2), ("d", "bass", 4), ("d", "alto", 5)]


def preview_pages(drills):
    out = []
    for k, c, n in PREVIEW_PICKS:
        out.append(ref_page(True) if k == "r" else drill_page(c, n, drills[(c, n)], True))
    return out


PAGE_LIST = [
    ("Cover", 1),
    ("Teacher notes with a timing routine and the accidental convention", 1),
    ("Student guide: how to drill, scoring, ledger-line landmarks, sharps and flats", 1),
    ("Ledger-line reference for treble, bass and alto clef", 1),
    ("Progress chart (three tries per drill)", 1),
    ("Treble clef drills 1–5, 40 notes each", NDRILL),
    ("Bass clef drills 1–5, 40 notes each", NDRILL),
    ("Alto clef drills 1–5, 40 notes each", NDRILL),
    ("Answer keys (one page per clef, item by item)", 3),
    ("Terms of use, credits and rating page", 1),
]
assert sum(n for _, n in PAGE_LIST) == TOTAL_PAGES


def upload_md():
    included = "\n".join(f"• {lab} ({n} page{'s' if n != 1 else ''})" for lab, n in PAGE_LIST)
    levels = "  ".join(f"{i + 1}. {t}" for i, (t, *_r) in enumerate(LEVELS))
    return f"""# UPLOAD: {TITLE} (TpT 164)

These fields follow the order of TpT's "Add a resource" form. Evergreen item: list any time. Follow-on to the live Note Naming Speed Drills (043).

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
Students slow down at ledger lines and sharps and flats? These one-minute note naming drills give them fast, focused practice. Note Naming Speed Drills, Level 2 has {3 * NDRILL} drills, {NDRILL} each for treble clef, bass clef and alto clef, with {PER_DRILL} single notes per page: students write the letter name under every note while the timer runs, then check with the answer key and colour their progress chart. Low-prep practice for general music, band, orchestra and choir, grades 5–9.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
{included}

THE FIVE LEVELS (the same ladder in every clef, easiest first)
{levels}

HOW TO USE
Set a one-minute timer, students name as many notes as they can, then count their correct answers (out of {PER_DRILL}) and colour a bar on the progress chart. Teacher notes give a five-minute timing routine. Repeat any drill for a new personal best. Great as a bell ringer, warm-up, homework, sub-plan filler or station.

GOOD TO KNOW
• Ledger lines: up to three above and below the staff, in all three clefs. Alto clef is drawn correctly, with the C clef centred on the middle line (middle C).
• Sharps and flats stand before the note, and every note has its own bar, so an accidental counts for that note only (stated on the student guide). Names are written like F# or Bb. No naturals, key signatures or double accidentals.
• Students should already read the lines and spaces of the staff in the clef they use.
• Letter names only (no octave numbers); no songs, lyrics or copyrighted characters. Print in black and white.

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

${PRICE[:-3]} (evergreen)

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
    drills = make_drills()
    full = write("resource.html", html_doc(full_pages(drills), TITLE))
    prev = write("preview.html", html_doc(preview_pages(drills), "Preview"))
    extra = write("extra.html", html_doc([guide_page(True)], "Extra"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}, {"html": extra, "pdf": os.path.join(BUILD, "extra.pdf")}])
    for i in range(1, 5):
        subprocess.run(["pdftoppm", "-png", "-r", "150", "-f", str(i), "-l", str(i), "-singlefile", PREVIEW_PDF,
                        os.path.join(BUILD, f"pv{i}")], check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "150", "-singlefile", os.path.join(BUILD, "extra.pdf"), os.path.join(BUILD, "pvx")], check=True)
    sq = [write("cover.html", cover_square(drills)), write("p1.html", preview_square_1(["pv2.png", "pv3.png", "pv4.png"])),
          write("p2.html", preview_square_2(["pv1.png", "pvx.png"])), write("p3.html", preview_square_3(drills))]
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
RX_NT = re.compile(r'<g class="nt"(?: data-item="(\d+)")?>(.*?)</g>', re.S)
RX_LED = re.compile(rf'<line class="led" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_ACC = re.compile(rf'<text class="acc" x="{NUM}" y="{NUM}" font-family="Bravura" font-size="{NUM}"[^>]*>&#x([0-9A-F]+);</text>')
RX_HEAD = re.compile(rf'<text class="head" x="{NUM}" y="{NUM}" font-family="Bravura" font-size="{NUM}"[^>]*>&#x([0-9A-F]+);</text>')
RX_STEM = re.compile(rf'<line class="stem" data-dir="(up|down)" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_BAR = re.compile(rf'<line class="bar" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_BARF = re.compile(rf'<line class="barf" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_NUMT = re.compile(rf'<text class="num" x="{NUM}" y="{NUM}"[^>]*font-size="{NUM}">(\d+)</text>')
RX_AL = re.compile(rf'<line class="al" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_AZ = re.compile(rf'<rect class="az" x="{NUM}" y="{NUM}" width="{NUM}" height="{NUM}" fill="#fff"/>')
RX_LABEL = re.compile(r'<text class="rl" [^>]*>([A-G])(?:<tspan[^>]*>&#x([0-9A-F]+);</tspan>)?</text>')

LINE_LETTERS = {"treble": "EGBDF", "bass": "GBDFA", "alto": "FACEG"}     # bottom to top
SPACE_LETTERS = {"treble": "FACE", "bass": "ACEG", "alto": "GBDF"}
# anchor pitch of each drawn clef glyph, independent of BOTTOM_LINE: G clef -> G4, F clef -> F3, C clef -> C4
ANCHOR = {"treble": ("G", 4), "bass": ("F", 3), "alto": ("C", 4)}
WANT_ANCHOR_STEP = {"treble": 2, "bass": 6, "alto": 4}   # 2nd line, 4th line, middle line from the bottom


def overlap(a, b, pad=0.0):
    return not (a[2] + pad <= b[0] or b[2] + pad <= a[0] or a[3] + pad <= b[1] or b[3] + pad <= a[1])


def parse_notes(svg_body, S, w, h, ctx):
    """Parse one rendered staff. Returns (notes, errors); every name is recomputed from drawn geometry only."""
    errs = []
    lines = [float(m.group(2)) for m in RX_SL.finditer(svg_body)]
    if len(lines) != 5:
        return [], [f"{ctx}: {len(lines)} staff lines"]
    if any(abs((lines[i + 1] - lines[i]) - S) > 0.02 for i in range(4)):
        errs.append(f"{ctx}: staff line spacing is not {S}")
    bottom, top = max(lines), min(lines)
    cm = RX_CLEF.search(svg_body)
    if not cm:
        return [], [f"{ctx}: no clef"]
    clef = GLYPH_CLEF.get(int(cm.group(4), 16))
    if clef is None:
        return [], [f"{ctx}: unknown clef glyph"]
    anchor_letter, anchor_oct = ANCHOR[clef]
    cx0, cy = float(cm.group(1)), float(cm.group(2))
    anchor_step = round((bottom - cy) / (S / 2))
    if anchor_step != WANT_ANCHOR_STEP[clef]:
        errs.append(f"{ctx}: {clef} clef is drawn on step {anchor_step}, must be {WANT_ANCHOR_STEP[clef]}")
    up_u = {"treble": 1098, "bass": 262, "alto": 506}[clef]      # glyph extent above / below its origin, Bravura units
    dn_u = {"treble": 658, "bass": 635, "alto": 506}[clef]
    clef_box = (cx0, cy - up_u * 4 * S / 1000, cx0 + CLEF_W[clef] * 4 * S / 1000, cy + dn_u * 4 * S / 1000)
    if clef_box[1] < 0 or clef_box[3] > h or clef_box[0] < 0:
        errs.append(f"{ctx}: clef clipped by the drawing edge")
    bars = sorted(float(m.group(1)) for m in RX_BAR.finditer(svg_body))
    barf = [float(m.group(1)) for m in RX_BARF.finditer(svg_body)]
    nums = [(float(m.group(1)), float(m.group(2)), float(m.group(3)), int(m.group(4))) for m in RX_NUMT.finditer(svg_body)]
    drill_row = ctx.startswith("drill:")
    if drill_row:
        if len(bars) != COLS or len(barf) != 1 or len(nums) != COLS:
            errs.append(f"{ctx}: expected {COLS} bars, a final bar and {COLS} numbers, got {len(bars)}/{len(barf)}/{len(nums)}")
        als = [tuple(float(m.group(i)) for i in range(1, 5)) for m in RX_AL.finditer(svg_body)]
        azs = [tuple(float(m.group(i)) for i in range(1, 5)) for m in RX_AZ.finditer(svg_body)]
        if len(als) != COLS or len(azs) != COLS:
            errs.append(f"{ctx}: {len(als)} answer lines, {len(azs)} answer zones")
    notes = []
    nts = list(RX_NT.finditer(svg_body))
    prev_right = ccx = clef_box[2] + 0.3 * S
    for k, nt in enumerate(nts):
        b = nt.group(2)
        item = nt.group(1)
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
        octave = anchor_oct + pos // 7
        step = round((bottom - hy) / (S / 2))
        if 0 <= step <= 8:
            want = LINE_LETTERS[clef][step // 2] if step % 2 == 0 else SPACE_LETTERS[clef][step // 2]
            if want != letter:
                errs.append(f"{ctx}: staff-position strings say {want}, geometry says {letter}")
        hw = HEAD_W * S
        head_box = (hx, hy - 0.5 * S, hx + hw, hy + 0.5 * S)
        # ledger lines: exactly the even steps between the staff and the note
        need = set(e for e in range(-2, step - 1, -2)) if step < 0 else set()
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
            e = (bottom - y1) / (S / 2)
            got.append(round(e))
            if abs(e - round(e)) > 0.02:
                errs.append(f"{ctx}: ledger line off grid")
            led_boxes.append((x1, y1 - 0.08 * S, x2, y1 + 0.08 * S))
            if y1 < 0 or y1 > h:
                errs.append(f"{ctx}: ledger line outside the drawing")
        if sorted(got) != sorted(need):
            errs.append(f"{ctx}: ledger lines {sorted(got)} but note at step {step} needs {sorted(need)}")
        # accidental
        acc = ""
        am = RX_ACC.search(b)
        boxes = [head_box] + led_boxes
        if am:
            acc = GLYPH_ACC.get(int(am.group(4), 16), "?")
            ax, ay = float(am.group(1)), float(am.group(2))
            if acc == "?":
                errs.append(f"{ctx}: unknown accidental glyph")
            else:
                wd, up, dn = ACC_BOX[acc]
                abox = (ax, ay - up * 4 * S / 1000, ax + wd * 4 * S / 1000, ay - dn * 4 * S / 1000)
                if abs(ay - hy) > 0.02:
                    errs.append(f"{ctx}: accidental not on the notehead line")
                if abox[2] > hx - 0.2 * S:
                    errs.append(f"{ctx}: accidental too close to or over the notehead")
                for lb in led_boxes:
                    if abox[2] + 0.15 * S > lb[0]:
                        errs.append(f"{ctx}: accidental touches a ledger line")
                if overlap(abox, head_box) or any(overlap(abox, lb) for lb in led_boxes):
                    errs.append(f"{ctx}: accidental collides with the head or a ledger line")
                if abox[0] < prev_right:
                    errs.append(f"{ctx}: accidental runs into the clef or the barline before it")
                if abox[1] < 0 or abox[3] > h:
                    errs.append(f"{ctx}: accidental clipped by the drawing edge")
                if not ACC_STEPS[0] <= step <= ACC_STEPS[1]:
                    errs.append(f"{ctx}: accidental beyond two ledger lines")
                if (acc == "#" and letter not in SHARP_OK) or (acc == "b" and letter not in FLAT_OK):
                    errs.append(f"{ctx}: unwanted accidental on {letter}")
                boxes.append(abox)
                if abox[0] < 0:
                    errs.append(f"{ctx}: accidental outside the drawing")
        # stem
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
        # cell: between the barline before and the barline after; clear of its neighbours
        if drill_row and k < COLS:
            right_bar = bars[k] if k < len(bars) else (barf[0] - 0.5 * S if barf else w)
            for bx in boxes:
                if bx[2] > right_bar - 0.3 * S:
                    errs.append(f"{ctx}: item {item} runs into the barline after it")
                if bx[0] < prev_right and bx is not boxes[0]:
                    pass
            if head_box[0] < prev_right:
                errs.append(f"{ctx}: item {item} notehead runs into the previous bar")
            # cell number clear of this note's parts
            if k < len(nums):
                nx, ny, nfs, nval = nums[k]
                if str(nval) != item:
                    errs.append(f"{ctx}: cell number {nval} over item {item}")
                nb = (nx, ny - nfs * 0.8, nx + 0.62 * nfs * len(str(nval)), ny)
                for bx in boxes:
                    if overlap(nb, bx, 0.5):
                        errs.append(f"{ctx}: cell number {nval} touches a note part")
                if overlap(nb, clef_box, 0.5):
                    errs.append(f"{ctx}: cell number {nval} touches the clef")
                if nb[0] < prev_right - 0.3 * S:
                    errs.append(f"{ctx}: cell number {nval} starts inside the previous bar")
            # answer line centred under the note, answer zone clear of the head and ledger lines
            if k < len(als):
                a = als[k]
                if abs((a[0] + a[2]) / 2 - (hx + hw / 2)) > 0.3:
                    errs.append(f"{ctx}: answer line {item} not centred under its note")
                z = azs[k]
                zb = (z[0], z[1], z[0] + z[2], z[1] + z[3])
                for bx in boxes:
                    if overlap(zb, bx):
                        errs.append(f"{ctx}: answer zone {item} overlaps notation")
                if not (zb[0] <= a[0] and zb[2] >= a[2] and zb[1] <= a[1] <= zb[3]):
                    errs.append(f"{ctx}: answer zone {item} does not cover its answer line")
                if zb[3] > h + 0.01:
                    errs.append(f"{ctx}: answer zone {item} outside the drawing")
            prev_right = right_bar + 0.3 * S
        notes.append({"clef": clef, "step": step, "name": letter + acc, "letter": letter, "octave": octave, "item": item})
    return notes, errs


def anchor_name(clef, step):
    """Independent naming from the clef anchor (not from BOTTOM_LINE)."""
    letter, octave = ANCHOR[clef]
    dn = octave * 7 + LETTERS.index(letter) + (step - WANT_ANCHOR_STEP[clef])
    return LETTERS[dn % 7]


def verify_html():
    errs = []
    path = os.path.join(BUILD, "resource.html")
    if not os.path.exists(path):
        return ["build/resource.html missing: run gen.py first"], 0, 0
    html = open(path).read()
    pages = html.split('<section class="page')[1:]
    if len(pages) != TOTAL_PAGES:
        errs.append(f"resource.html has {len(pages)} pages, expected {TOTAL_PAGES}")
    drills = make_drills()
    ws_names = {}
    nnotes = 0
    for pm in RX_SVG.finditer(html):
        ctx, S, w, h, body = pm.group(1), float(pm.group(2)), float(pm.group(3)), float(pm.group(4)), pm.group(5)
        notes, e = parse_notes(body, S, w, h, ctx)
        errs += e
        nnotes += len(notes)
        kind = ctx.split(":")[0]
        if kind == "drill" and ctx.count(":") == 2:
            _, did, row = ctx.split(":")
            if len(notes) != COLS:
                errs.append(f"{ctx}: {len(notes)} notes in a row of {COLS}")
                continue
            clef = {v: k for k, v in CLEF_PREFIX.items()}[did[0]]
            for k, nn in enumerate(notes):
                if nn["clef"] != clef:
                    errs.append(f"{ctx}: drawn in the {nn['clef']} clef, drill is {clef}")
                if nn["item"] != str(int(row) * COLS + k + 1):
                    errs.append(f"{ctx}: item numbering {nn['item']}")
                if nn["letter"] != anchor_name(clef, nn["step"]):
                    errs.append(f"{ctx}: anchor naming disagrees ({nn['letter']} vs {anchor_name(clef, nn['step'])})")
                ws_names[(did, int(nn["item"]))] = nn["name"]
        elif kind in ("ref", "ex"):
            labels = RX_LABEL.findall(body)
            if len(labels) != len(notes):
                errs.append(f"{ctx}: {len(labels)} labels for {len(notes)} notes")
            for nname, (lab, ag) in zip(notes, labels):
                lab_full = lab + (GLYPH_ACC.get(int(ag, 16), "?") if ag else "")
                if nname["name"] != lab_full:
                    errs.append(f"{ctx}: label {lab_full} but geometry says {nname['name']}")
            if kind == "ref":
                c = ctx.split(":")[1]
                if len(notes) != len(REF_STEPS) or [n_["step"] for n_ in notes] != REF_STEPS:
                    errs.append(f"{ctx}: reference notes are not steps {REF_STEPS[0]}..{REF_STEPS[-1]}")
                cs = [n_ for n_ in notes if n_["letter"] == "C" and n_["octave"] == 4]
                want = {"treble": -2, "bass": 10, "alto": 4}[c]
                if len(cs) != 1 or cs[0]["step"] != want:
                    errs.append(f"{ctx}: middle C should be on step {want}")
    # ledger table on the reference page: recompute independently from the clef anchors
    for m in re.finditer(r'<td data-clef="(\w+)" data-led="([ab])(\d)">([A-G])</td>', html):
        c, side, k, val = m.group(1), m.group(2), int(m.group(3)), m.group(4)
        step = -2 * k if side == "b" else 8 + 2 * k
        if anchor_name(c, step) != val:
            errs.append(f"ledger table {c} {side}{k}: shows {val}, geometry says {anchor_name(c, step)}")
    if len(re.findall(r'data-led="', html)) != 18:
        errs.append("ledger table does not hold 18 cells")
    # worksheets against the drill data and the level definitions
    for c in CLEFS:
        for n in range(1, NDRILL + 1):
            did = drill_id(c, n)
            items = drills[(c, n)]
            if any((did, i) not in ws_names for i in range(1, PER_DRILL + 1)) or len([k for k in ws_names if k[0] == did]) != PER_DRILL:
                errs.append(f"{did}: worksheet does not hold exactly {PER_DRILL} items")
                continue
            for i, (s, a) in enumerate(items, 1):
                if ws_names[(did, i)] != note_name(c, s, a)[0]:
                    errs.append(f"{did} item {i}: drawn note reads {ws_names[(did, i)]}, data says {note_name(c, s, a)[0]}")
            lo, hi, accp = LEVELS[n - 1][1], LEVELS[n - 1][2], LEVELS[n - 1][3]
            if {s for s, _ in items} != set(range(lo, hi + 1)):
                errs.append(f"{did}: steps do not cover the level's range")
            for i, (s, a) in enumerate(items, 1):
                if not lo <= s <= hi:
                    errs.append(f"{did} item {i}: step {s} outside level range")
                if not accp and a:
                    errs.append(f"{did} item {i}: accidental on a natural-only drill")
            if accp:
                na = sum(1 for _, a in items if a)
                if na < int(PER_DRILL * accp * 0.8):
                    errs.append(f"{did}: only {na} accidentals")
            if n == 3 and any(s < 0 or s > 8 for s, _ in items):
                errs.append(f"{did}: ledger line on the in-staff accidental drill")
            if n >= 2 and not any(s <= -4 or s >= 12 for s, _ in items) and n != 3:
                errs.append(f"{did}: no note with two or more ledger lines")
            for i in range(len(items) - 1):
                if items[i] == items[i + 1]:
                    errs.append(f"{did}: repeated note at item {i + 1}")
    # answer keys: item by item
    key = {}
    rx = (r'<div class="kc" data-drill="([A-Z]\d+)" data-item="(\d+)" data-ans="([A-G][#b]?)"><i>(\d+)</i><b>([A-G])'
          r'(?:<span class="bv">&#x([0-9A-F]+);</span>)?</b></div>')
    for m in re.finditer(rx, html):
        did, item, ans, shown_i, letter, accg = m.group(1), int(m.group(2)), m.group(3), int(m.group(4)), m.group(5), m.group(6)
        if (did, item) in key:
            errs.append(f"key: {did} item {item} twice")
        if shown_i != item:
            errs.append(f"key: {did} item {item} labelled {shown_i}")
        shown = letter + (GLYPH_ACC.get(int(accg, 16), "?") if accg else "")
        if shown != ans:
            errs.append(f"key: {did} item {item}: shows {shown}, data-ans {ans}")
        key[(did, item)] = ans
    if html.count('class="kc"') != len(key):
        errs.append(f"key: {html.count('class=\"kc\"')} key cells but {len(key)} parsed")
    for c in CLEFS:
        for n in range(1, NDRILL + 1):
            did = drill_id(c, n)
            for i in range(1, PER_DRILL + 1):
                if key.get((did, i)) != ws_names.get((did, i)):
                    errs.append(f"{did} item {i}: key {key.get((did, i))} vs worksheet note {ws_names.get((did, i))}")
    return errs, nnotes, len(key)


def verify_preview_html():
    errs = []
    p = os.path.join(BUILD, "preview.html")
    if not os.path.exists(p):
        return ["build/preview.html missing"]
    html = open(p).read()
    if html.count('class="wm"') != 4:
        errs.append("preview.html: expected 4 watermarks")
    if "z-index: 2" not in html or "svg.ns { position: relative; z-index: 2; }" not in html:
        errs.append("preview.html: notation is not layered above the watermark")
    if re.search(r"\.wm \{[^}]*z-index: ([2-9])", html):
        errs.append("preview.html: watermark is above the answer zones")
    if html.count('class="az"') != 3 * ROWS * COLS:
        errs.append(f"preview.html: {html.count('class=\"az\"')} answer zones, expected {3 * ROWS * COLS}")
    if "ANSWER KEY" in html.upper().replace("ANSWER KEY ON PAGE", ""):
        errs.append("preview.html: shows an answer key")
    if 'class="kc"' in html:
        errs.append("preview.html: contains answer key cells")
    return errs


LAYOUT_JS = r"""
const { chromium } = require('playwright'); const url = require('url');
(async () => { const f = process.argv[2]; const b = await chromium.launch();
 const p = await (await b.newContext({viewport:{width:900,height:1200}})).newPage();
 await p.goto(url.pathToFileURL(f).href, {waitUntil:'load'}); await p.evaluate(() => document.fonts.ready);
 const out = await p.evaluate(() => { const res = []; const pages = [...document.querySelectorAll('.page')];
  pages.forEach((pg, i) => { const r = pg.getBoundingClientRect(); const lim = 0.3 * 96; let worstB = 0, worstR = 0, worstL = 99999, worstT = 99999;
   pg.querySelectorAll('*').forEach(e => { if (e.closest('.wm') || e.closest('.sqwrap')) return; if (e.closest('svg') && !e.matches('svg')) return;
     const q = e.getBoundingClientRect(); if (!q.width || !q.height) return;
     worstB = Math.max(worstB, q.bottom - r.top); worstR = Math.max(worstR, q.right - r.left); worstL = Math.min(worstL, q.left - r.left); worstT = Math.min(worstT, q.top - r.top); });
   const foot = pg.querySelector('.foot'); const fb = foot ? foot.getBoundingClientRect().bottom - r.top : 0;
   res.push({i: i + 1, h: r.height, w: r.width, worstB, worstR, worstL, worstT, fb, sh: pg.scrollHeight, ch: pg.clientHeight, sw: pg.scrollWidth, cw: pg.clientWidth, cover: pg.classList.contains('pcover')}); });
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
   const svgs = [...document.querySelectorAll('.card2 svg, .lcard svg')].map(s => { const sr = s.getBoundingClientRect(); const par = s.parentElement.getBoundingClientRect();
      return { r: [sr.left, sr.top, sr.right, sr.bottom], p: [par.left, par.top, par.right, par.bottom] }; });
   const ovf = [...document.querySelectorAll('.sq *')].filter(e => e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).overflow !== 'visible').length;
   return { band, chk, shots, svgs, ovf, wm: document.querySelectorAll('.swm,.wm').length }; })); }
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
            errs.append(f"page {n}: content comes within 0.3in of the bottom edge ({m['worstB']:.0f} of {m['h']:.0f}px)")
        if m["worstR"] > m["w"] - lim or m["worstL"] < lim or m["worstT"] < lim:
            errs.append(f"page {n}: content comes within 0.3in of a side or the top edge")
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
                if a["anc"] == j or b["anc"] == i:      # a parent holds its child: padding checked below
                    continue
                if chk[i]["anc"] == chk[j]["anc"] or True:
                    ra, rb = a["r"], b["r"]
                    contains = (ra[0] <= rb[0] and ra[1] <= rb[1] and ra[2] >= rb[2] and ra[3] >= rb[3]) or \
                               (rb[0] <= ra[0] and rb[1] <= ra[1] and rb[2] >= ra[2] and rb[3] >= ra[3])
                    # indirect ancestors (grandchild): skip pairs where one contains the other
                    if contains:
                        continue
                    if overlap(ra, rb, 8):
                        errs.append(f"{nm}: '{a['txt']}' and '{b['txt']}' overlap or sit closer than 8px")
        for k, c in enumerate(chk):
            if c["anc"] >= 0:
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
            if r_[0] < p[0] - 0.5 or r_[2] > p[2] + 0.5:
                errs.append(f"{nm}: a notation drawing is wider than its card")
        if m["wm"]:
            errs.append(f"{nm}: extra watermark layer on top of the (already watermarked) page shots")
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
        names = " ".join(n for n, _ in fonts).lower().replace(" ", "")
        for fam in ("bravura", "oswald", "sourcesans3"):
            if fam not in names:
                errs.append(f"{os.path.basename(path)}: {fam} not found in PDF fonts")
        for name, _ in fonts:
            if any(x in name.lower() for x in ("dejavu", "liberation", "noto", "free")):
                errs.append(f"{os.path.basename(path)}: fallback font {name} used (a symbol missing from the house fonts)")
    rd = PdfReader(PDF)
    for i, pg in enumerate(rd.pages):
        t = (pg.extract_text() or "").upper().replace("\n", " ")
        n = i + 1
        if len(t.strip()) < 40:
            errs.append(f"PDF page {n} looks blank")
        if "PREVIEW" in t:
            errs.append(f"PDF page {n}: contains a watermark")
        if P_DR0 <= n < P_KEY0:
            k = n - P_DR0
            c, d = CLEFS[k // NDRILL], k % NDRILL + 1
            if CLEF_LABEL[c].upper() not in t or f"{d}. {LEVELS[d - 1][0].upper()}" not in t:
                errs.append(f"PDF page {n}: drill heading for {c} {d} missing")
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
        if not tt.startswith("Note Naming Speed Drills") or "Level 2" not in tt:
            errs.append("UPLOAD.md: title must lead with Note Naming Speed Drills + Level 2")
    for need in ("$4", f"{TOTAL_PAGES} pages", f"{PER_DRILL} "):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    if re.search(r"hand-?checked|checked by hand|handmade|classroom-tested|best[- ]?seller|AI\b", up, re.I):
        errs.append("UPLOAD.md: forbidden claim wording")
    if re.search(r"\b1 (beats|pages|drills|notes|clefs)\b", up):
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
    drills = make_drills()
    for (c, n), items in drills.items():
        if len(items) != PER_DRILL:
            errs.append(f"{drill_id(c, n)}: {len(items)} items")
    if note_name("alto", 4) != ("C", 4):
        errs.append("alto middle line is not C4")
    if [note_name("alto", s)[0] for s in (0, 2, 4, 6, 8)] != list("FACEG") or [note_name("alto", s)[0] for s in (1, 3, 5, 7)] != list("GBDF"):
        errs.append("alto lines/spaces wrong")
    if note_name("treble", -2) != ("C", 4) or note_name("bass", 10) != ("C", 4):
        errs.append("middle C misplaced on the ledger lines")
    e2, nn, nk = verify_html()
    errs += e2
    errs += verify_preview_html()
    errs += verify_pages_layout()
    errs += verify_squares()
    errs += verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:60]))
        sys.exit(1)
    print(f"CHECK OK: {len(drills)} drills x {PER_DRILL} items; {nn} rendered notes recomputed from staff geometry in all three clefs "
          f"(clef position, ledger lines, stems, accidentals, bars, answer zones ok); {nk} key entries match their drill items one by one; "
          f"pages stay inside their margins; cover and previews: no overlaps, padding inside panels and frames; "
          f"PDF {TOTAL_PAGES} Letter pages, preview 4 (one watermark each, none over answer lines, no key), fonts embedded; images 2000x2000; "
          f"UPLOAD.md page list totals {TOTAL_PAGES}; tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
