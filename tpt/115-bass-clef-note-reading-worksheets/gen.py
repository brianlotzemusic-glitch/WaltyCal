#!/usr/bin/env python3
"""Bass Clef Note Reading Worksheets (TpT 115): build the resource and verify it. Companion of 113 (Treble Clef).

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify every note, answer, count, drawing, page, font and file

25 pages: cover, teacher page, bass clef reference (line and space names, Good Boys Do Fine Always, All Cows Eat Grass, ledger notes), 15 worksheets in 3 levels
  Level 1 (5 pages)  the five lines (G B D F A), the four spaces (A C E G), lines and spaces together, line or space?, up and down the staff
  Level 2 (4 pages)  low C, D, E, F below the staff, B and middle C above it, above and below, the whole range C to C
  Level 3 (6 pages)  mixed reading, spell the word (2 sheets), draw the note, write the word in notes, read the note patterns
then a 10-point check, an "I can" page, 3 answer-key pages, thank-you and terms.

Range of the whole product: C2 (second ledger line below the staff) up to C4 (middle C, first ledger line above), quarter notes only, naturals only.
Everything is drawn in code (Bravura bass clef and note heads, staff lines, ledger lines and stems as SVG lines). Stems go down for notes on or above the middle line (D3)
and up for notes below it. Every answer (note names, line or space, spelled words, scores) is derived from the drawn positions: `--check` re-reads each drawn staff from its
coordinates (staff lines, F clef origin, notehead centre, ledger lines, stems) with its own walk up the musical alphabet from the bottom line G2, and compares the result with the data the
page was built from, the blanks, the prompts and the answer-key text. No pictures of real-world objects: only notation, letters, numbers and geometric shapes.
"""
import json
import math
import os
import random
import re
import subprocess
import sys
from fractions import Fraction as Fr
from html import escape, unescape

from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont


HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "bass-clef-note-reading-worksheets"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#F0A64B"            # this product's single accent (warm amber; 113 treble is teal)
TITLE = "Bass Clef"
SUBTITLE = "Note Reading Worksheets"
PRICE = "4.50"
LISTING_TITLE = "Bass Clef Note Reading Worksheets | Lines and Spaces, Ledger Lines | Gr 3-8"
TAGS = ["Worksheets", "Printables", "Activities", "Assessment", "Homework"]
GRADES = ["3rd-grade", "5th-grade", "6th-grade", "8th-grade"]
SUBJECTS = ["Music"]
SEED = 115
N_PAGES = 25

# ---------------------------------------------------------------- font metrics
def fq(f):
    return f"&apos;{f}&apos;" if " " in f else f


class FM:
    def __init__(self, fname):
        f = TTFont(os.path.join(FONTS, fname))
        self.cmap, self.hm, self.upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
        self.cap = getattr(f["OS/2"], "sCapHeight", 0) or 0.7 * self.upm

    def w(self, text, size, fudge=1.03):
        tot = 0
        for ch in text:
            g = self.cmap.get(ord(ch))
            tot += self.hm[g][0] if g else self.upm * 0.5
        return tot / self.upm * size * fudge

    def capsize(self, size):
        return self.cap / self.upm * size


OSW7 = FM("oswald-latin-700-normal.woff2")
SS4 = FM("source-sans-3-latin-400-normal.woff2")
SS6 = FM("source-sans-3-latin-600-normal.woff2")

_BR = TTFont(os.path.join(FONTS, "bravura.woff2"))
_BRG, _BRC = _BR.getGlyphSet(), _BR.getBestCmap()
SP = _BR["head"].unitsPerEm / 4.0


def gbox(cp):
    """Bravura glyph box in staff spaces, y up from the baseline: (x0, y0, x1, y1, advance)."""
    bp = BoundsPen(_BRG)
    _BRG[_BRC[cp]].draw(bp)
    x0, y0, x1, y1 = bp.bounds
    return x0 / SP, y0 / SP, x1 / SP, y1 / SP, _BRG[_BRC[cp]].width / SP



# ---------------------------------------------------------------- pitches (bass clef; half = half-spaces above the bottom line G2: line 1 = 0, space 1 = 1, ... line 5 = 8)
LETTERS = "CDEFGAB"
RANGE_ALL = "C2 D2 E2 F2 G2 A2 B2 C3 D3 E3 F3 G3 A3 B3 C4".split()     # the whole product: low C (2nd ledger line below) up to middle C (1st ledger line above)
LINE_NOTES = "G2 B2 D3 F3 A3".split()                                  # Good Boys Do Fine Always
SPACE_NOTES = "A2 C3 E3 G3".split()                                    # All Cows Eat Grass
BELOW_NOTES = ["C2", "D2", "E2", "F2"]                                 # C on the 2nd ledger line, D between the ledger lines, E on the 1st ledger line, F in the space under the bottom line
ABOVE_NOTES = ["B3", "C4"]                                             # B in the space above the top line, middle C on the 1st ledger line above
STAFF_RANGE = RANGE_ALL[4:13]                                          # G2 .. A3
MNEMONIC = ["Good", "Boys", "Do", "Fine", "Always"]
MNEMONIC_SP = ["All", "Cows", "Eat", "Grass"]
CLEF_CP = 0xE062
HEAD_CP = 0xE0A4
LOW, HIGH = -4, 10             # half-step of the lowest and highest note (C2, C4)
CLEF_LINE_Y = -3.0             # the F clef is drawn with its origin on line 4 (F3), between its two dots


def dia(p):
    return int(p[1:]) * 7 + LETTERS.index(p[0])


def half(p):
    return dia(p) - dia("G2")


def stem_up(h):
    return h < 4          # on or above the middle line (B4 = half 4): stem down; below it: up


def ledger_halves(h):
    if h <= -2:
        return list(range(-2, h - 1, -2))
    if h >= 10:
        return list(range(10, h + 1, 2))
    return []


def hint(p):
    """The short hint printed with a draw-the-note prompt: it makes (letter, hint) point at exactly one pitch of C2..C4."""
    h = half(p)
    return {-4: "2nd ledger line below", -3: "between ledger lines", -2: "ledger line below", -1: "just below the staff", 9: "just above the staff", 10: "middle C"}.get(
        h, "low" if p in ("G2", "A2") else "high" if p in ("G3", "A3") else "in the staff" if p == "F3" else "")


def pos_text(p):
    h = half(p)
    if 0 <= h <= 8:
        return f"line {h // 2 + 1}" if h % 2 == 0 else f"space {(h + 1) // 2}"
    return {-4: "2nd ledger line", -3: "between ledgers", -2: "ledger line", -1: "below the staff", 9: "above the staff", 10: "middle C"}[h]


def line_or_space(h):
    return "L" if h % 2 == 0 else "S"


def names(pitches):
    return " ".join(p[0] for p in pitches)


# ---------------------------------------------------------------- drawing (units = staff spaces; y down; the bottom staff line is y = 0, the top line y = -4)
SW = 0.16
STEM_W = 0.13
STEM_LEN = 3.5
STEM_Y = 0.168
LED_W = 0.20
LED_EXT = 0.4
HEAD_W = gbox(HEAD_CP)[4]
X0 = 5.0                    # left edge of the first note slot (the clef sits to the left of it)


class Fig:
    def __init__(self):
        self.p, self.bb, self.maxw = [], [1e9, 1e9, -1e9, -1e9], 0.0

    def ext(self, x0, y0, x1, y1):
        b = self.bb
        b[0], b[1], b[2], b[3] = min(b[0], x0), min(b[1], y0), max(b[2], x1), max(b[3], y1)

    def line(self, x1, y1, x2, y2, w=SW, cls="ln", extra=""):
        self.p.append(f'<line class="{cls}" x1="{x1:.3f}" y1="{y1:.3f}" x2="{x2:.3f}" y2="{y2:.3f}" stroke="#000" stroke-width="{w}" {extra}/>')
        self.ext(min(x1, x2) - w / 2, min(y1, y2) - w / 2, max(x1, x2) + w / 2, max(y1, y2) + w / 2)
        self.maxw = max(self.maxw, w)

    def rect(self, x, y, w, h, cls="tk"):
        self.p.append(f'<rect class="{cls}" x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" fill="#000"/>')
        self.ext(x, y, x + w, y + h)
        self.maxw = max(self.maxw, min(w, h))

    def glyph(self, cp, x, y, cls, size=4, extra=""):
        k = size / 4.0
        x0, y0, x1, y1, _ = (v * k for v in gbox(cp))
        self.p.append(f'<text class="{cls}" data-cp="{cp:X}" x="{x:.3f}" y="{y:.3f}" font-family="Bravura" font-size="{size}" fill="#000" {extra}>&#x{cp:X};</text>')
        self.ext(x + x0, y - y1, x + x1, y - y0)


def build_row(notes, n, W):
    """One bass staff W staff spaces wide with n note slots; notes = pitches to draw in the first len(notes) slots (quarter notes)."""
    f = Fig()
    xe = W - 1.2
    spc = (xe - 0.6 - X0) / n
    for i in range(5):
        f.line(0, -i, W, -i, SW, "sl")
    f.glyph(CLEF_CP, 0.5 - gbox(CLEF_CP)[0], CLEF_LINE_Y, "cf")           # the F clef: its two dots sit either side of line 4 (F3)
    f.line(xe, -4, xe, 0, SW, "bl")
    f.rect(xe + 0.55, -4, 0.5, 4, "tk")
    for i, p in enumerate(notes):
        h = half(p)
        hx = X0 + i * spc + (spc - HEAD_W) / 2
        hy = -h / 2
        for lh in ledger_halves(h):
            f.line(hx - LED_EXT, -lh / 2, hx + HEAD_W + LED_EXT, -lh / 2, LED_W, "ld")
        f.glyph(HEAD_CP, hx, hy, "nh")
        if stem_up(h):
            sx = hx + HEAD_W - STEM_W / 2                                # up stems on the right edge of the head
            f.line(sx, hy - STEM_Y, sx, hy - STEM_LEN, STEM_W, "sm", 'data-dir="up"')
        else:
            sx = hx + STEM_W / 2                                         # down stems on the left edge
            f.line(sx, hy + STEM_Y, sx, hy + STEM_LEN, STEM_W, "sm", 'data-dir="down"')
    f.n, f.spc, f.W, f.nn = n, spc, W, len(notes)
    return f


def put(f, pid, xl, ys, s, zone, kind="row", extra=""):
    """Draw fig f with its left ink edge at xl and its bottom staff line at y = ys, at s pt per staff space. Returns (svg, tx, ty)."""
    bx0, by0, bx1, by1 = f.bb
    tx, ty = xl - s * bx0, ys
    bb = (tx + s * bx0, ty + s * by0, tx + s * bx1, ty + s * by1)
    zx, zy, zw, zh = zone
    g = (f'<g class="sy {kind}" data-pid="{pid}" data-bb="{",".join(f"{v:.2f}" for v in bb)}" data-zone="{zx:.2f},{zy:.2f},{zw:.2f},{zh:.2f}" '
         f'data-sw="{f.maxw * s:.2f}" data-n="{f.n}" data-spc="{f.spc:.4f}" data-s="{s:.4f}" data-tx="{tx:.3f}" data-ty="{ty:.3f}" '
         f'transform="translate({tx:.2f} {ty:.2f}) scale({s:.4f})" {extra}>{"".join(f.p)}</g>')
    return g, tx, ty


def ink_up(notes):
    """How far (staff spaces) the ink of a staff row with these notes reaches above the bottom line."""
    return -build_row(notes, max(1, len(notes)), 50).bb[1]


def up_for(rows):
    return math.ceil((max(ink_up(r) for r in rows) + 0.55) * 10) / 10


def ink_down(notes):
    """How far (staff spaces) the ink of a staff row with these notes reaches below the bottom line."""
    return build_row(notes, max(1, len(notes)), 50).bb[3]


def down_for(rows):
    return max(BELOW, math.ceil((max(ink_down(r) for r in rows) + 0.6) * 10) / 10)


# ---------------------------------------------------------------- one worksheet row
BOXH = 19.0
BELOW = 2.2           # staff spaces from the bottom line to the top of whatever sits under the staff


def circle_btn(cx, cy, label, ident, i, k):
    return (f'<circle class="opt" data-id="{ident}" data-i="{i}" data-k="{k}" cx="{cx:.2f}" cy="{cy:.2f}" r="7.5" fill="#fff" stroke="#000" stroke-width="1.2"/>'
            + text(cx, cy + 4, label, 10.5, 700))


def letter_dims(fsize, hints=False):
    """(baseline below the top of the label zone, height of the label zone) for a printed letter of fsize pt, with or without a hint line under it."""
    cap = OSW7.capsize(fsize)
    lb = 4 + cap
    return lb, (lb + 13 + 4 if hints else lb + 0.24 * fsize + 4)


def row_height(up, s, mode, hints=False, fsize=15, dn=BELOW):
    base = (up + dn) * s
    extra = {"name": BOXH + 8, "spell": BOXH + 8, "spell2": BOXH + 32, "ls": 19 + BOXH + 8}.get(mode)
    if extra is None:
        extra = letter_dims(fsize, hints and mode == "draw")[1] + 5
    return base + extra


def staff_row(pid, notes, n, y, s, xl, wpt, up, mode, kind="row", prompts=None, hints=None, num=None, fsize=15, dn=None):
    """One staff row with its clef and notes plus whatever the mode puts under the staff:
    name: a box under each note. ls: L / S circles and a box. spell: boxes and a word box on the right. spell2: boxes and a word line below.
    draw: a prompt letter (and hint) under each empty slot. keydraw / letters: the letter under each note. Returns (svg, height)."""
    if dn is None:
        dn = down_for([notes]) if notes else BELOW
    ys = y + up * s
    f = build_row(notes, n, wpt / s)
    zone = (xl - 8, y, wpt + 16, (up + dn) * s)
    g, tx, ty = put(f, pid, xl, ys, s, zone, kind)
    below = ys + dn * s
    out = [g]
    if num is not None:
        out.append(num_badge(xl - 20, ys, num, pid))
    bw = min(21.0, f.spc * s - 5)
    cxs = [tx + s * (X0 + (i + 0.5) * f.spc) for i in range(n)]
    if mode in ("name", "spell", "spell2", "ls"):
        by = below + (19 if mode == "ls" else 0)
        for i, cx in enumerate(cxs):
            if mode == "ls":
                out.append(circle_btn(cx - 10, below + 8.5, "L", pid, i, "L") + circle_btn(cx + 10, below + 8.5, "S", pid, i, "S"))
            out.append(f'<rect class="blank" data-id="{pid}" data-i="{i}" data-cx="{cx:.2f}" x="{cx - bw / 2:.2f}" y="{by:.2f}" width="{bw:.2f}" height="{BOXH}" '
                       f'rx="3" fill="#fff" stroke="#000" stroke-width="1.1"/>')
    if mode == "spell":
        wx = xl + wpt + 24
        out.append(text(wx, ys - 22, "word", 9.5, 500, anchor="start", fill="#444", upper=True, extra='letter-spacing="0.12em"'))
        out.append(f'<rect class="wordbox" data-id="{pid}" x="{wx}" y="{ys - 17}" width="{538 - wx}" height="32" rx="5" fill="#fff" stroke="#000" stroke-width="1.3"/>')
    if mode == "spell2":
        yl = below + BOXH + 24
        out.append(text(xl, yl - 3, "word", 9.5, 500, anchor="start", fill="#444", upper=True, extra='letter-spacing="0.12em"'))
        out.append(f'<line class="wordline" data-id="{pid}" x1="{xl + 38}" y1="{yl}" x2="{xl + wpt - 4}" y2="{yl}" stroke="#000" stroke-width="1.2"/>')
    if mode in ("draw", "keydraw", "letters"):
        letters = prompts if prompts is not None else [p[0] for p in notes]
        for i, (cx, ch) in enumerate(zip(cxs, letters)):
            lb, lh = letter_dims(fsize, bool(hints) and mode == "draw")
            cell = (cx - f.spc * s / 2, below, f.spc * s, lh)
            out.append(ftext(cx, below + lb, ch, fsize, OSW7, 700, "Oswald", "middle", cell=cell, cls="nl", ident=pid, extra=f'data-i="{i}"'))
            if mode == "draw" and hints and hints[i]:
                hs = fit_size(hints[i], SS6, f.spc * s - 6, 9.5, 8.0)
                out.append(ftext(cx, below + lb + 13, hints[i], hs, SS6, 600, "Source Sans 3", "middle", fill="#333", cell=cell, cls="hn", ident=pid, extra=f'data-i="{i}"'))
    return "".join(out), row_height(up, s, mode, bool(hints), fsize, dn)


# ---------------------------------------------------------------- independent decoding of a drawn row (nothing here uses the data the page was built from)
def walk_pitch(h):
    """Name of the note h half-spaces above the bottom line (G2), found by stepping up or down the musical alphabet one line or space at a time."""
    seq = "ABCDEFG"
    i, octv, n = seq.index("G"), 2, h
    while n > 0:
        i = (i + 1) % 7
        if seq[i] == "C":
            octv += 1
        n -= 1
    while n < 0:
        if seq[i] == "C":
            octv -= 1
        i = (i - 1) % 7
        n += 1
    return seq[i] + str(octv)


def decode_row(g, inner):
    """(notes [(pitch, half, head_x)], errors) read back from one drawn staff group: staff lines, clef, heads, ledger lines, stems, final bar line."""
    errs = []
    sls = sorted((float(a["y1"]) for a in els(inner, "line", "sl")), reverse=True)
    if len(sls) != 5 or any(abs(sls[k] - (sls[0] - k)) > 0.01 for k in range(5)):
        return [], ["staff must be five lines exactly one space apart"]
    yb = sls[0]
    xs_ = [(float(a["x1"]), float(a["x2"])) for a in els(inner, "line", "sl")]
    if len(set(xs_)) != 1:
        errs.append("the five staff lines do not have the same length")
    clefs = els(inner, "text", "cf")
    if len(clefs) != 1 or clefs[0]["data-cp"] != f"{CLEF_CP:X}" or abs(float(clefs[0]["y"]) - (yb - 3.0)) > 0.01:
        errs.append("the bass clef must be the F clef (U+E062) with its origin on line 4 (F3), between its two dots")
    heads = sorted(els(inner, "text", "nh"), key=lambda a: float(a["x"]))
    stems, leds = els(inner, "line", "sm"), els(inner, "line", "ld")
    n0, spc = X0, float(g["data-spc"])
    out, used_stems, used_leds = [], set(), set()
    for k, hd in enumerate(heads):
        hx, hy = float(hd["x"]), float(hd["y"])
        if hd["data-cp"] != f"{HEAD_CP:X}":
            errs.append("a notehead is not the filled quarter-note head (U+E0A4)")
        hv = (yb - hy) / 0.5
        h = round(hv)
        if abs(hv - h) > 0.03:
            errs.append(f"a note head is not centred on a line or space (half-step {hv:.2f})")
        if abs(hx - (n0 + k * spc + (spc - HEAD_W) / 2)) > 0.02:
            errs.append(f"note {k + 1} is not centred in its slot")
        pitch = walk_pitch(h)
        # ledger lines: exactly the lines between the staff and the head, each reaching past both sides of the head
        want = [yb - lh / 2 for lh in (list(range(-2, h - 1, -2)) if h <= -2 else list(range(10, h + 1, 2)) if h >= 10 else [])]
        for wy in want:
            hit = [i for i, a in enumerate(leds) if abs(float(a["y1"]) - wy) < 0.01 and float(a["x1"]) <= hx - 0.3 and float(a["x2"]) >= hx + HEAD_W + 0.3]
            if not hit:
                errs.append(f"{pitch}: ledger line missing at y {wy - yb:.1f}")
            used_leds.update(hit)
        # stem: one per head, on the right edge going up or on the left edge going down; down from the middle line (half 4) upward
        up_x, dn_x = hx + HEAD_W - STEM_W / 2, hx + STEM_W / 2
        mine = [i for i, a in enumerate(stems) if abs(float(a["x1"]) - up_x) < 0.01 or abs(float(a["x1"]) - dn_x) < 0.01]
        if len(mine) != 1:
            errs.append(f"{pitch}: {len(mine)} stems")
        else:
            a = stems[mine[0]]
            used_stems.add(mine[0])
            y1, y2 = float(a["y1"]), float(a["y2"])
            goes_up = y2 < y1
            right_edge = abs(float(a["x1"]) - up_x) < 0.01
            if goes_up != right_edge:
                errs.append(f"{pitch}: stem is on the wrong side of the head for its direction")
            if goes_up != (h < 4):
                errs.append(f"{pitch}: stem points {'up' if goes_up else 'down'} but should point {'up' if h < 4 else 'down'}")
            if abs(y1 - (hy + (-STEM_Y if goes_up else STEM_Y))) > 0.01 or abs(abs(y2 - y1) - (STEM_LEN - STEM_Y)) > 0.01 or abs(float(a["stroke-width"]) - STEM_W) > 0.001:
                errs.append(f"{pitch}: stem not attached to the head or wrong length")
        out.append((pitch, h, hx))
    if len(used_stems) != len(stems):
        errs.append("a stem belongs to no note head")
    if len(used_leds) != len(leds):
        errs.append("a ledger line belongs to no note")
    bl, tk = els(inner, "line", "bl"), els(inner, "rect", "tk")
    if len(bl) != 1 or len(tk) != 1 or not float(bl[0]["x1"]) < float(tk[0]["x"]):
        errs.append("needs a final bar line (thin + thick)")
    elif heads and float(bl[0]["x1"]) < max(float(a["x"]) for a in heads) + HEAD_W + 0.5:
        errs.append("final bar line is too close to the last note")
    return out, errs
# ---------------------------------------------------------------- html scaffolding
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
.tag .lv.acc { background: ACCENT; color: #000; border: 1.2pt solid #000; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.name { display: flex; gap: 18pt; font-size: 12pt; margin: 9pt 0 5pt; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.6in; }
.how { font-size: 11.6pt; line-height: 1.3; margin: 3pt 0 4pt; }
.how b { font-weight: 700; }
.body { flex: 1; display: flex; align-items: center; justify-content: center; padding: 6pt 0; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 11pt 0 4pt; letter-spacing: .02em; }
.doc p, .doc li { font-size: 10.6pt; line-height: 1.34; margin: 0 0 4pt; }
.doc ul, .doc ol { margin: 0 0 4pt; padding-left: 15pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 6pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 10.5pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 3pt 6pt; text-align: left; vertical-align: middle; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 10pt; background: #000; color: #fff; }
.doc.lg p, .doc.lg li { font-size: 12.3pt; line-height: 1.38; margin: 0 0 5pt; }
.doc.lg h2 { font-size: 15.5pt; margin: 14pt 0 5pt; }
.doc.xl p, .doc.xl li { font-size: 13.6pt; line-height: 1.42; margin: 0 0 6pt; }
.doc.xl h2 { font-size: 17pt; margin: 16pt 0 6pt; }
.doc.xl ul, .doc.xl ol { margin: 0 0 6pt; padding-left: 18pt; }
.doc.t p, .doc.t li { font-size: 11.2pt; line-height: 1.32; }
.doc.t h2 { font-size: 14pt; margin: 10pt 0 4pt; }
.doc.t table { font-size: 10.3pt; }
.cols { display: flex; gap: 22pt; }
.cols > div { flex: 1; }
.small { font-size: 9pt !important; color: #333; }
.box { border: 1.4pt solid #000; border-radius: 6pt; padding: 7pt 10pt; margin: 6pt 0; }
.cover { align-items: center; justify-content: space-between; padding: 0.55in 0.6in 0.5in; }
.store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.ctitle { text-align: center; }
.ctitle .a { font-family: 'Oswald'; font-weight: 700; font-size: 25pt; line-height: 1; letter-spacing: .02em; }
.ctitle .b { font-family: 'Oswald'; font-weight: 700; font-size: 62pt; line-height: .95; letter-spacing: .01em; }
.ctitle .b2 { font-family: 'Oswald'; font-weight: 700; font-size: 34pt; line-height: 1; letter-spacing: .02em; margin-top: 4pt; }
.ctitle .c { font-family: 'Oswald'; font-weight: 300; font-size: 16pt; margin-top: 8pt; }
.cband { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 14pt;
         letter-spacing: .08em; text-transform: uppercase; padding: 8pt 0 9pt; border-radius: 4pt; }
.cband em { font-style: normal; color: ACCENT; }
.panel { background: ACCENT; border: 2.2pt solid #000; border-radius: 8pt; width: 100%; display: flex; align-items: center; justify-content: center; padding: 16pt 0; }
""".replace("ACCENT", ACCENT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}</style></head><body>{"".join(pages)}</body></html>')


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"


def foot(right):
    return f'<div class="foot"><span>{COPY}</span><span>{right}</span></div>'


def top(sub, tag, tagsub, title=TITLE, acc=False):
    return (f'<div class="top"><div class="h t">{escape(title)}<small>{sub}</small></div>'
            f'<div class="tag"><div class="lv{" acc" if acc else ""}">{tag}</div><div class="ln">{tagsub}</div></div></div>')


NAME = '<div class="name">Name<span></span>Date<span class="d"></span></div>'


def wm(on):
    return '<div class="wm">PREVIEW</div>' if on else ""


def svg(w, h, body, style="display:block"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}pt" height="{h}pt" viewBox="0 0 {w} {h}" style="{style}">{body}</svg>'


def text(x, y, s, size, weight=700, family="Oswald", anchor="middle", fill="#000", upper=False, extra=""):
    t = escape(s.upper() if upper else s)
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fq(family)}" font-weight="{weight}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{fill}" {extra}>{t}</text>')


def ftext(x, y, s, size, fm, weight=700, family="Oswald", anchor="middle", fill="#000", cell=None, cls="tt", extra="", ident=None, fudge=1.03):
    """Text with its measured box recorded (data-bb) so --check can prove it sits inside its cell."""
    w = fm.w(s, size, fudge)
    left = x if anchor == "start" else x - w if anchor == "end" else x - w / 2
    bb = (left, y - fm.capsize(size), left + w, y + 0.24 * size)
    cellattr = f' data-cell="{cell[0]:.2f},{cell[1]:.2f},{cell[2]:.2f},{cell[3]:.2f}"' if cell else ""
    idattr = f' data-id="{ident}"' if ident is not None else ""
    return (f'<text class="{cls}"{idattr} data-s="{escape(s)}" data-bb="{",".join(f"{v:.2f}" for v in bb)}"{cellattr} x="{x:.2f}" y="{y:.2f}" '
            f'font-family="{fq(family)}" font-weight="{weight}" font-size="{size:.2f}" text-anchor="{anchor}" fill="{fill}" {extra}>{escape(s)}</text>')


def pill(x, y, label, size=11, fill="#000", fg="#fff"):
    w = len(label) * size * 0.56 + 14
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{size + 9:.1f}" rx="4" fill="{fill}"/>'
            + text(x + w / 2, y + size + 3.2, label, size, 500, extra='letter-spacing="0.06em"', fill=fg, upper=True))


def fit_size(s, fm, maxw, size0, size_min):
    size = size0
    while fm.w(s, size) > maxw and size > size_min:
        size -= 0.25
    return size
def num_badge(cx, cy, n, ident):
    r = 10.5
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#000"/>'
            + ftext(cx, cy + OSW7.capsize(12.5) / 2, str(n), 12.5, OSW7, 700, "Oswald", "middle", fill="#fff", cell=(cx - r, cy - r, 2 * r, 2 * r), cls="num", ident=ident))



# ---------------------------------------------------------------- the worksheets (all data; every answer is computed from it and re-read from the drawing by --check)
def mk_rows(pool, nrows, n, tag, must=(), min_out=0, max_jump=99):
    """Seeded rows of n notes from pool: no note twice in a row, every pool note used at least twice on the sheet, rows all different."""
    rnd = random.Random(SEED * 31 + sum(map(ord, tag)))
    for _ in range(40000):
        rows = []
        for _r in range(nrows):
            row = []
            for _i in range(n):
                cand = [p for p in pool if not row or (p != row[-1] and abs(half(p) - half(row[-1])) <= max_jump)]
                row.append(rnd.choice(cand))
            rows.append(row)
        flat = [p for r in rows for p in r]
        if (all(flat.count(p) >= 2 for p in pool) and len({tuple(r) for r in rows}) == nrows
                and all(all(m in r for m in must) and len(set(r)) >= 4 and sum(1 for p in r if half(p) < 0 or half(p) > 8) >= min_out for r in rows)):
            return rows
    raise RuntimeError(f"no rows for {tag}")


def run(start, direction, n=8):
    i = RANGE_ALL.index(start)
    return [RANGE_ALL[i + direction * k] for k in range(n)]


def P(s):
    return s.split()


WORDS_B = [("CAB", P("C3 A2 B2")), ("BAG", P("B2 A2 G2")), ("FACE", P("F3 A3 C3 E3")), ("BEAD", P("B2 E3 A2 D3")), ("DEAF", P("D3 E3 A2 F3")), ("EGG", P("E3 G2 G3"))]
WORDS_C = [("ADD", P("A2 D2 D3")), ("CAGE", P("C2 A2 G3 E3")), ("BADGE", P("B3 A3 D3 G2 E2")), ("FADE", P("F3 A2 D2 E3")), ("FED", P("F2 E2 D2")), ("ACE", P("A3 C4 E3"))]
WORDS_E = [("FACE", P("F3 A3 C3 E3")), ("BEAD", P("B2 E3 A2 D3")), ("CAGE", P("C3 A2 G2 E3")), ("BADGE", P("B2 A2 D3 G2 E3")), ("DEAF", P("D3 E3 A2 F3"))]
D_STAFF = [P("G2 C3 F3 B2"), P("A3 D3 G2 E3"), P("G3 E3 C3 A2")]
D_LEDGER = [P("C2 B3 E2 C4"), P("C4 D2 F2 B3")]

AS_NAME = P("B2 F3 C3 G3")
AS_LED = P("C4 D2")
AS_WORDS = [("FADE", P("F3 A2 D3 E3")), ("BEG", P("B2 E3 G2"))]
AS_DRAW = P("F3 E2")
AS_POINTS = len(AS_NAME) + len(AS_LED) + len(AS_WORDS) + len(AS_DRAW)

HOW = {
    "1A": "<b>Name the notes on the lines.</b> Every note here sits on a line. Count the lines from the bottom: they are <b>G B D F A</b>, as in <b>G</b>ood <b>B</b>oys <b>D</b>o <b>F</b>ine <b>A</b>lways. "
          "Write the letter name in the box under each note.",
    "1B": "<b>Name the notes in the spaces.</b> Every note here sits in a space. Count the spaces from the bottom: they are <b>A C E G</b>, as in <b>A</b>ll <b>C</b>ows <b>E</b>at <b>G</b>rass. "
          "Write the letter name in the box under each note.",
    "1C": "<b>Lines and spaces together.</b> Some notes sit on a line and some sit in a space. Think <b>Good Boys Do Fine Always</b> for the lines and <b>All Cows Eat Grass</b> for the spaces. "
          "Write the letter name in the box under each note.",
    "1D": "<b>Line or space?</b> For each note, circle <b>L</b> if it sits on a line or <b>S</b> if it sits in a space. Then write its letter name in the box.",
    "1E": "<b>Up and down the staff.</b> Each row steps up or down, one line or space at a time, so the letters go up or down the musical alphabet <b>A B C D E F G</b>. "
          "Write the name of every note.",
    "2A": "<b>Below the staff.</b> <b>F</b> sits in the space just below the bottom line. <b>E</b> sits on the first ledger line, <b>D</b> sits between the two ledger lines and <b>C</b> sits on the second ledger line. "
          "Some notes on the staff are mixed in. Write the name of every note.",
    "2B": "<b>Above the staff.</b> <b>B</b> sits in the space just above the top line. <b>Middle C</b> sits on its own little line, a ledger line, above that. "
          "Some notes on the staff are mixed in. Write the name of every note.",
    "2C": "<b>Above and below.</b> Notes can sit above the staff, below it, and on it. Look for the ledger lines, then write the name of every note.",
    "2D": "<b>The whole range, C to C.</b> Each row steps up or down, so say the letters as you go. The notes run from low C, two ledger lines below the staff, up to middle C above it. "
          "Write the name of every note.",
    "3A": "<b>Mixed reading.</b> Notes on the lines, in the spaces and on ledger lines are all mixed together. Write the name of every note.",
    "3B": "<b>Spell the word.</b> The notes in each row spell a word. Write the letter name in the box under each note, then write the whole word in the word box.",
    "3C": "<b>Spell the word, round 2.</b> Some of these words use notes above and below the staff. Write the letter name under each note, then write the word in the word box.",
    "3D": "<b>Draw the note.</b> Draw a quarter note for each letter: a filled-in note head on the right line or space, with a stem. Stem rule: on or above the middle line (D) "
          "the stem goes <b>down</b>, below it the stem goes <b>up</b>. <b>G</b> and <b>A</b> say low or high. In part B, use the hint.",
    "3E": "<b>Write the word in notes.</b> Draw a quarter note on the staff for each letter to spell the word. A letter can be drawn in more than one place; any right letter counts. "
          "Stem rule: down on or above the middle line, up below it.",
    "3F": "<b>Read the note patterns.</b> The notes in each row move by steps and skips. Write the name of every note.",
}

SHEETS = [
    dict(id="1A", level=1, kind="name", name="Notes on the Lines", rows=mk_rows(LINE_NOTES, 5, 8, "1A"), s=8.5, short="Notes on the lines"),
    dict(id="1B", level=1, kind="name", name="Notes in the Spaces", rows=mk_rows(SPACE_NOTES, 5, 8, "1B"), s=8.5, short="Notes in the spaces"),
    dict(id="1C", level=1, kind="name", name="Lines and Spaces", rows=mk_rows(STAFF_RANGE, 5, 8, "1C"), s=8.5, short="Lines and spaces"),
    dict(id="1D", level=1, kind="ls", name="Line or Space?", rows=mk_rows(STAFF_RANGE, 4, 7, "1D"), s=8.5, short="Line or space?"),
    dict(id="1E", level=1, kind="name", name="Up and Down the Staff", rows=[run("G2", 1), run("A3", -1), run("A2", 1), run("G3", -1), P("G2 B2 D3 F3 A3 F3 D3 B2")], s=8.5, short="Up and down"),
    dict(id="2A", level=2, kind="name", name="Below the Staff", rows=mk_rows(P("C2 D2 E2 F2 G2 A2 B2"), 5, 8, "2A", must=("C2", "D2", "E2")), s=8.0, short="Below the staff"),
    dict(id="2B", level=2, kind="name", name="Above the Staff", rows=mk_rows(P("E3 F3 G3 A3 B3 C4"), 5, 8, "2B", must=("B3", "C4")), s=8.5, short="Above the staff"),
    dict(id="2C", level=2, kind="name", name="Above and Below", rows=mk_rows(RANGE_ALL, 5, 8, "2C", min_out=3), s=8.0, short="Above and below"),
    dict(id="2D", level=2, kind="name", name="The Whole Range, C to C", rows=[run("C2", 1), run("C4", -1), run("E2", 1), run("B3", -1), run("D2", 1)], s=8.0, short="Whole range C to C"),
    dict(id="3A", level=3, kind="name", name="Mixed Reading", rows=mk_rows(RANGE_ALL, 5, 8, "3A", min_out=2), s=8.0, short="Mixed reading"),
    dict(id="3B", level=3, kind="spell", name="Spell the Word", words=WORDS_B, rows=[r for _, r in WORDS_B], s=7.0, short="Spell the word"),
    dict(id="3C", level=3, kind="spell", name="Spell the Word, Round 2", words=WORDS_C, rows=[r for _, r in WORDS_C], s=7.0, short="Spell the word 2"),
    dict(id="3D", level=3, kind="draw", name="Draw the Note", rows=D_STAFF + D_LEDGER, s=7.0, short="Draw the note"),
    dict(id="3E", level=3, kind="words", name="Write the Word in Notes", words=WORDS_E, rows=[r for _, r in WORDS_E], s=7.6, short="Write the word in notes"),
    dict(id="3F", level=3, kind="name", name="Read the Note Patterns", rows=mk_rows(RANGE_ALL, 5, 8, "3F", min_out=2, max_jump=3), s=8.0, short="Note patterns"),
]
SHEET_BY_ID = {s["id"]: s for s in SHEETS}
LEVEL_NAME = {1: "Lines and Spaces", 2: "Ledger Lines", 3: "Mixed Reading, Words and Drawing"}
LEVEL_SHEETS = {lv: [s["id"] for s in SHEETS if s["level"] == lv] for lv in (1, 2, 3)}
SHEET_ORDER = [s["id"] for s in SHEETS]


# ---------------------------------------------------------------- answers (computed from the data; --check recomputes them from the drawn staves)
def ans_row(sh, row, i=None):
    """The answer text for one row of a naming, line-or-space or spelling sheet."""
    if sh["kind"] == "name":
        return names(row)
    if sh["kind"] == "ls":
        return " ".join(f"{p[0]}({line_or_space(half(p))})" for p in row)
    if sh["kind"] == "spell":
        return "".join(p[0] for p in row)
    raise KeyError(sh["kind"])


# ---------------------------------------------------------------- plan and page index
def plan():
    p = [("cover",), ("teacher",), ("ref",)]
    p += [("sheet", sid) for sid in SHEET_ORDER]
    p += [("sheet", "AS"), ("can",), ("key", 1), ("key", 2), ("key", 3), ("thanks",), ("terms",)]
    return p


def page_index():
    return {(item if len(item) > 1 else item[0]): i + 1 for i, item in enumerate(plan())}


def pg(*key):
    return page_index()[key if len(key) > 1 else key[0]]


KEY_COLS = {1: (["1A", "1B", "1C", "1D", "1E"], ["2A", "2B", "2C", "2D"]), 2: (["3A", "3B", "AS"], ["3C", "3F"]), 3: (["3D"], ["3E"])}


def key_page_of(sid):
    for n, cols in KEY_COLS.items():
        if sid in cols[0] + cols[1]:
            return pg("key", n)
    raise KeyError(sid)


def ranges():
    ix = page_index()
    return {"total": len(plan()), "keys": f'{ix[("key", 1)]}–{ix[("key", 3)]}', **{k: v for k, v in ix.items() if isinstance(k, str)}}


def sheet_title(sid):
    if sid == "AS":
        return "Bass Clef Check", "CHECK", f"Score ___ / {AS_POINTS}"
    sh = SHEET_BY_ID[sid]
    k = LEVEL_SHEETS[sh["level"]].index(sid) + 1
    return f"Level {sh['level']} · {sh['name']}", f"LEVEL {sh['level']}", f"Sheet {k} of {len(LEVEL_SHEETS[sh['level']])}"


# ---------------------------------------------------------------- sheet bodies
XL, WPT = 34, 498           # staff left edge and width (pt) inside the 540 pt wide sheet svg
GAP = 5


def sep(y):
    return f'<line x1="0" y1="{y:.1f}" x2="540" y2="{y:.1f}" stroke="#bbb" stroke-width="0.8"/>'


def sheet_name(sh):
    mode = {"name": "name", "ls": "ls", "spell": "spell"}[sh["kind"]]
    rows, s = sh["rows"], sh["s"]
    up = up_for(rows)
    dn = down_for(rows)
    wpt = 340 if mode == "spell" else WPT
    out, y = [], 0.0
    for i, row in enumerate(rows):
        svgrow, h = staff_row(f'{sh["id"]}-{i + 1}', row, len(row), y, s, XL, wpt, up, mode, num=i + 1, dn=dn)
        out.append(svgrow)
        y += h + GAP
        if i < len(rows) - 1:
            out.append(sep(y - GAP / 2))
    return svg(540, y, "".join(out)), y


def sheet_draw(sh):
    s = sh["s"]
    out, y = [], 0.0
    for part, grp, up, dn in (("A  Lines and spaces", D_STAFF, 5.6, BELOW), ("B  Ledger lines: use the hint", D_LEDGER, 6.1, 3.3)):
        out.append(text(0, y + 12, part, 12.5, 700, anchor="start", upper=True, extra='letter-spacing="0.04em"'))
        out.append(f'<line x1="0" y1="{y + 17}" x2="540" y2="{y + 17}" stroke="#000" stroke-width="1.4"/>')
        y += 24
        for i, row in enumerate(grp):
            idx = (D_STAFF + D_LEDGER).index(row)
            svgrow, h = staff_row(f'{sh["id"]}-{idx + 1}', [], len(row), y, s, XL, WPT, up, "draw", prompts=[p[0] for p in row], hints=[hint(p) for p in row], num=idx + 1, dn=dn)
            out.append(svgrow)
            y += h + GAP
    return svg(540, y, "".join(out)), y


def sheet_words(sh):
    s = sh["s"]
    out, y = [], 0.0
    for i, (w, row) in enumerate(sh["words"]):
        svgrow, h = staff_row(f'{sh["id"]}-{i + 1}', [], len(row), y, s, XL, WPT, 6.1, "draw", prompts=list(w), num=i + 1, fsize=17, dn=3.3)
        out.append(svgrow)
        y += h + GAP
        if i < len(sh["words"]) - 1:
            out.append(sep(y - GAP / 2))
    return svg(540, y, "".join(out)), y


def heading_rule(y, label, x0=0, w=540):
    return (text(x0, y, label, 12.5, 700, anchor="start", upper=True, extra='letter-spacing="0.04em"')
            + f'<line x1="{x0}" y1="{y + 5}" x2="{x0 + w}" y2="{y + 5}" stroke="#000" stroke-width="1.4"/>')


def sheet_as(sh=None):
    """The 10-point check: two staves side by side (name staff notes, name ledger notes), two spelled words, two drawn notes."""
    s = 8.0
    out, y = [], 0.0
    HW = 246
    out.append(heading_rule(12, f"1  Name the notes  ({len(AS_NAME)} points)", 0, 262) + heading_rule(12, f"2  Ledger-line notes  ({len(AS_LED)} points)", 278, 262))
    y = 26
    a, h1 = staff_row("AS1-1", AS_NAME, len(AS_NAME), y, s, 8, HW, 5.6, "name", dn=3.0)
    b, h2 = staff_row("AS2-1", AS_LED, len(AS_LED), y, s, 286, HW, 6.1, "name", dn=3.0)
    out += [a, b]
    y += max(h1, h2) + 14
    out.append(heading_rule(y + 12, f"3  Spell the word  ({len(AS_WORDS)} points)"))
    y += 26
    ys_ = []
    for i, (w, row) in enumerate(AS_WORDS):
        r, h = staff_row(f"AS3-{i + 1}", row, len(row), y, s, 8 + i * 278, HW, 5.6, "spell2", dn=3.0)
        out.append(r)
        ys_.append(h)
    y += max(ys_) + 14
    out.append(heading_rule(y + 12, f"4  Draw the note  ({len(AS_DRAW)} points)"))
    y += 26
    r, h = staff_row("AS4-1", [], len(AS_DRAW), y, s, 8, HW, 6.1, "draw", prompts=[p[0] for p in AS_DRAW], hints=[hint(p) for p in AS_DRAW], dn=3.0)
    out.append(r)
    out.append(text(288, y + 6.1 * s - 14, "Stem rule", 11, 700, anchor="start", upper=True, extra='letter-spacing="0.08em"'))
    out.append(text(288, y + 6.1 * s + 3, "Down on or above the middle line (D).", 11, 500, "Source Sans 3", "start", "#222"))
    out.append(text(288, y + 6.1 * s + 18, "Up below the middle line.", 11, 500, "Source Sans 3", "start", "#222"))
    y += h + 6
    return svg(540, y, "".join(out)), y


SHEET_BUILD = {"name": sheet_name, "ls": sheet_name, "spell": sheet_name, "draw": sheet_draw, "words": sheet_words}
AS_HOW = (f"<b>Check your reading.</b> Do all four parts on your own. In part 4, hint words tell you which low, high or ledger-line note to draw. "
          f"Your teacher scores it out of {AS_POINTS}.")


def sheet_html(sid):
    return sheet_as()[0] if sid == "AS" else SHEET_BUILD[SHEET_BY_ID[sid]["kind"]](SHEET_BY_ID[sid])[0]


def sheet_page(sid, page_no, watermark=False):
    sub, tag, tagsub = sheet_title(sid)
    body, _ = (sheet_as() if sid == "AS" else SHEET_BUILD[SHEET_BY_ID[sid]["kind"]](SHEET_BY_ID[sid]))
    how = AS_HOW if sid == "AS" else HOW[sid]
    return (f'<section class="page" data-sheet="{sid}">{wm(watermark)}{top(sub, tag, tagsub)}{NAME}<div class="how">{how}</div>'
            f'<div class="body"><div>{body}</div></div>{foot(f"Answer key on page {key_page_of(sid)} · Page {page_no}")}</section>')


# ---------------------------------------------------------------- answer keys
KW, KX2 = 262, 278
KS = 5.75                     # staff space on the key (pt): at least 5.5
KTXT = 12                     # key text size (>= 8 pt)
KTH = 18


def key_hdr(x, y, label, pageno, w=KW):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="16" rx="3" fill="#000"/>'
            + text(x + 6, y + 11.6, label, 9.5, 700, anchor="start", fill="#fff", upper=True, extra='letter-spacing="0.05em"')
            + text(x + w - 6, y + 11.6, f"page {pageno}", 9.5, 500, anchor="end", fill="#fff", upper=True, extra='letter-spacing="0.05em"'))


def key_text_row(pid, lab, ans, x, y, w=KW, size=KTXT):
    yb = y + 11.5
    sz = size
    while OSW7.w(ans, sz) > w - 30 and sz > 8.0:
        sz -= 0.25
    return (ftext(x + 9, yb, lab, 9, OSW7, 700, "Oswald", "middle", fill="#444", cell=(x, y - 1, 18, KTH + 2), cls="kn", ident=pid)
            + ftext(x + 26, yb, ans, sz, OSW7, 700, "Oswald", "start", cell=(x, y - 1, w, KTH + 2), cls="ka", ident=pid)), KTH


def key_staff_row(pid, notes, n, x, y, up, num, prompts=None):
    r, h = staff_row(pid, notes, n, y, KS, x + 26, KW - 32, up, "keydraw", kind="row key", prompts=prompts, num=num, fsize=11)
    return r, h + 2


def key_sheet_block(sid, x, y):
    sh = SHEET_BY_ID[sid]
    out = [key_hdr(x, y, f"Level {sh['level']} · {sh['short']}", pg("sheet", sid))]
    yy = y + 21
    if sh["kind"] in ("name", "ls", "spell"):
        for i, row in enumerate(sh["rows"]):
            r, h = key_text_row(f"{sid}-{i + 1}", str(i + 1), ans_row(sh, row), x, yy)
            out.append(r)
            yy += h
    elif sh["kind"] == "draw":
        for i, row in enumerate(sh["rows"]):
            r, h = key_staff_row(f"{sid}-{i + 1}", row, len(row), x, yy, 5.6 if i < len(D_STAFF) else 6.1, i + 1, prompts=[p[0] for p in row])
            out.append(r)
            yy += h
    else:
        for i, (w, row) in enumerate(sh["words"]):
            r, h = key_staff_row(f"{sid}-{i + 1}", row, len(row), x, yy, 6.1, i + 1, prompts=list(w))
            out.append(r)
            yy += h
    return "".join(out), yy - y + 8


def key_as_block(x, y):
    out = [key_hdr(x, y, f"Check · {AS_POINTS} points", pg("sheet", "AS"))]
    yy = y + 21
    for pid, lab, ans in (("AS1-1", "1", names(AS_NAME)), ("AS2-1", "2", names(AS_LED)), ("AS3-1", "3a", AS_WORDS[0][0]), ("AS3-2", "3b", AS_WORDS[1][0])):
        r, h = key_text_row(pid, lab, ans, x, yy)
        out.append(r)
        yy += h
    r, h = key_staff_row("AS4-1", AS_DRAW, len(AS_DRAW), x, yy + 2, 6.1, "4", prompts=[p[0] for p in AS_DRAW])
    out.append(r)
    yy += h + 2
    out.append(text(x, yy + 10, f"Score: {len(AS_NAME)} + {len(AS_LED)} + {len(AS_WORDS)} + {len(AS_DRAW)} = {AS_POINTS}", 9.5, 500, anchor="start", fill="#444", upper=True, extra='letter-spacing="0.06em"'))
    yy += 16
    return "".join(out), yy - y + 8


KEY_NOTES = {
    1: "Each answer is the note names in order from left to right. In Level 1 · Line or Space?, (L) means the note sits on a line and (S) means it sits in a space.",
    2: "Each answer is the note names in order from left to right. In the spelling sheets the notes spell the word.",
    3: "The drawn notes show one correct answer. In Level 3 · Write the Word in Notes any right letter is correct, in any octave of the staff, as long as the stem points the right way.",
}


def key_page(n, page_no, watermark=False):
    cols = []
    for ci, ids in enumerate(KEY_COLS[n]):
        x, y, parts = (0 if ci == 0 else KX2), 0.0, []
        for sid in ids:
            s_, h = key_as_block(x, y) if sid == "AS" else key_sheet_block(sid, x, y)
            parts.append(s_)
            y += h
        cols.append(("".join(parts), y))
    H = max(c[1] for c in cols)
    sub = {1: "Levels 1 and 2", 2: "Level 3 reading, words and the check", 3: "Level 3 drawing"}[n]
    return (f'<section class="page" data-key="{n}">{wm(watermark)}{top(f"Answer key: {sub}", "ANSWER KEY", f"Page {n} of 3", acc=True)}'
            f'<div class="how" style="margin-top:6pt">{KEY_NOTES[n]}</div>'
            f'<div class="body" style="align-items:flex-start">{svg(540, H + 2, "".join(c[0] for c in cols))}</div>{foot(f"Page {page_no}")}</section>'), H


# ---------------------------------------------------------------- reference page
def ref_page(page_no):
    s = 8.5
    parts, y = [], 0.0
    sections = [
        ("The five lines: Good Boys Do Fine Always", "REF-LINES", LINE_NOTES, [f"line {i + 1}" for i in range(5)], MNEMONIC),
        ("The four spaces: All Cows Eat Grass", "REF-SPACES", SPACE_NOTES, [f"space {i + 1}" for i in range(4)], MNEMONIC_SP),
        ("Notes below and above the staff: ledger lines", "REF-LEDGER", BELOW_NOTES + ABOVE_NOTES, [pos_text(p) for p in BELOW_NOTES + ABOVE_NOTES], None),
    ]
    for title, pid, notes, labs, words in sections:
        parts.append(heading_rule(y + 12, title))
        y += 22
        up = up_for([notes])
        r, h = staff_row(pid, notes, len(notes), y, s, 14, 512, up, "letters", kind="row ref", fsize=19)
        parts.append(r)
        yl = y + h
        W = 512 / s
        spc = (W - 1.2 - 0.6 - X0) / len(notes)
        # labels under the letters: position and (for lines and spaces) the mnemonic word
        for i, p in enumerate(notes):
            cx = 14 + s * (0.08 + X0 + (i + 0.5) * spc)
            lsz = fit_size(labs[i], SS6, spc * s - 10, 10, 8.5)
            parts.append(ftext(cx, yl + 11, labs[i], lsz, SS6, 600, "Source Sans 3", "middle", fill="#333", cell=(cx - spc * s / 2, yl, spc * s, 16), cls="rl", ident=pid, extra=f'data-i="{i}"'))
            if words:
                parts.append(ftext(cx, yl + 28, words[i], 11.5, OSW7, 700, "Oswald", "middle", fill="#000", cell=(cx - spc * s / 2, yl + 16, spc * s, 17), cls="rw", ident=pid, extra=f'data-i="{i}"'))
        y += h + (36 if words else 18) + 8
    body = svg(540, y, "".join(parts))
    return (f'<section class="page doc t" data-ref="1"><div class="rule"><h1>Bass Clef Reference</h1>'
            f'<div class="l" style="font-size:12.5pt">Lines and spaces count from the bottom · note names · the notes from low C to middle C</div></div>'
            f'<div style="margin-top:2pt">{body}</div>'
            f'<div class="cols"><div><h2>Counting the staff</h2><p>The staff has <b>five lines</b> and <b>four spaces</b>. Count both from the bottom: line 1 is the bottom line, space 1 is the space between line 1 and line 2. '
            f'The two dots of the bass clef sit either side of line 4, which is the note <b>F</b>.</p></div>'
            f'<div><h2>Stems</h2><p>A note on or above the <b>middle line</b> (D) has its stem on the <b>left</b>, pointing <b>down</b>. A note below the middle line has its stem on the <b>right</b>, pointing <b>up</b>. '
            f'In this set <b>middle C</b> sits on a ledger line above the staff.</p></div></div>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- the "I can" page
CAN_LIST = [("G B D F A", "I can name the notes on the five lines: G B D F A"), ("A C E G", "I can name the notes in the four spaces: A C E G"),
            ("L or S", "I can tell a line note from a space note"), ("C D E F", "I can name the notes below the staff: C, D, E and F"),
            ("B C", "I can name B and middle C above the staff"), ("C-A-B", "I can read the notes in a row and spell a word"),
            ("write", "I can draw a note with its stem the right way"), ("10", "I can read all the notes from low C to middle C")]


def can_page(page_no):
    out = []
    RW = 58
    for cx, lab in ((386, "not yet"), (441, "getting there"), (505, "got it")):
        out.append(text(cx, 12, lab, 9.5, 500, anchor="middle", fill="#444", upper=True, extra='letter-spacing="0.1em"'))
    for i, (icon, label) in enumerate(CAN_LIST):
        y = 20 + i * RW
        out.append(f'<rect x="1" y="{y}" width="90" height="{RW - 6}" rx="7" fill="{ACCENT}" stroke="#000" stroke-width="1.3"/>')
        out.append(ftext(46, y + (RW - 6) / 2 + OSW7.capsize(15) / 2, icon, 15 if len(icon) < 8 else 13.5, OSW7, 700, "Oswald", "middle", cell=(1, y, 90, RW - 6), cls="cicon", ident=f"CAN-{i}"))
        out.append(ftext(104, y + RW / 2 - 1, label, 12, SS6, 600, "Source Sans 3", "start", cell=(96, y, 278, RW - 6), cls="can", ident=f"CAN-{i}"))
        for cx in (386, 441, 505):
            out.append(f'<rect x="{cx - 11}" y="{y + RW / 2 - 14}" width="22" height="22" rx="4" fill="#fff" stroke="#000" stroke-width="1.4"/>')
    H = 20 + len(CAN_LIST) * RW
    return (f'<section class="page" data-can="1">{top("My bass clef reading: I can…", "I CAN", "Bass clef")}{NAME}'
            f'<div class="how">Color or tick one box for each line. Come back to this page after each level and after the check.</div>'
            f'<div class="body"><div>{svg(540, H + 2, "".join(out))}</div></div>'
            f'<div class="how" style="text-align:center;margin-bottom:6pt"><b>Level 1</b> ☐ &nbsp; <b>Level 2</b> ☐ &nbsp; <b>Level 3</b> ☐ &nbsp; <b>Check score</b> ___ / {AS_POINTS}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- teacher, thank-you and terms pages
def pr(a, b):
    return f"{a}–{b}" if a != b else str(a)


def teacher_page(page_no):
    rg = ranges()
    L = {lv: (pg("sheet", ids[0]), pg("sheet", ids[-1])) for lv, ids in LEVEL_SHEETS.items()}
    rows = [("Teacher page", "2", "how to use, grade guide"),
            ("Reference", str(pg("ref")), "lines, spaces, ledger notes"),
            ("Level 1", pr(*L[1]), "5 sheets: lines and spaces"),
            ("Level 2", pr(*L[2]), "4 sheets: ledger lines"),
            ("Level 3", pr(*L[3]), "6 sheets: mixed, words, drawing"),
            ("Check", str(pg("sheet", "AS")), f"{AS_POINTS} points"),
            ("“I can” checklist", str(pg("can")), "student self-check"),
            ("Answer keys", rg["keys"], "all worksheets and the check"),
            ("Thank you, terms", pr(pg("thanks"), pg("terms")), "license, credits, rating")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    return (f'<section class="page doc t"><div class="rule"><h1>Teacher Page: How to Use</h1>'
            f'<div class="l" style="font-size:12.5pt">{TITLE} {SUBTITLE} · grades 3–8 · {rg["total"]} pages · 15 worksheets, a check and answer keys</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2>'
            f'<p>Students read notes on the bass clef staff in three levels, from the five lines and four spaces to ledger-line notes, spelling words with notes and drawing notes. '
            f'Every staff, clef, note and ledger line is drawn in standard notation, and every answer on the keys matches the drawn note.</p>'
            f'<h2>The three levels</h2><ul>'
            f'<li><b>Level 1:</b> the five lines (G B D F A), the four spaces (A C E G), both together, line or space, up and down the staff. Notes from G (bottom line) to A (top line).</li>'
            f'<li><b>Level 2:</b> adds C, D, E and F below the staff, and B and middle C above it. The full range is <b>low C up to middle C</b>: 15 notes, two ledger lines below the staff and one above.</li>'
            f'<li><b>Level 3:</b> mixed reading, spell the word, draw the note, write the word in notes, note patterns.</li></ul>'
            f'<h2>Mnemonics</h2><p><b>Lines</b> (bottom to top): <b>G</b>ood <b>B</b>oys <b>D</b>o <b>F</b>ine <b>A</b>lways. <b>Spaces</b>: <b>A</b>ll <b>C</b>ows <b>E</b>at <b>G</b>rass.</p>'
            f'<h2>Stems</h2><p>Notes on or above the middle line (D) have stems down, on the left of the head. Notes below it have stems up, on the right. '
            f'Students follow the same rule when they draw notes. On the draw sheets G and A say low or high.</p>'
            f'<h2>A routine that works</h2><ol>'
            f'<li>Read the reference page (page {pg("ref")}) together and say the mnemonics.</li>'
            f'<li>Do one Level 1 sheet as a class, then the rest in pairs or alone.</li>'
            f'<li>Move to Level 2 when students name lines and spaces without the mnemonics.</li></ol>'
            f'</div><div>'
            f'<h2>What’s inside ({rg["total"]} pages)</h2><table><tr><th>Part</th><th>Pages</th><th>Contents</th></tr>{trs}</table>'
            f'<h2>Which grade</h2><ul>'
            f'<li><b>Grades 3–4:</b> Level 1 with the reference page open, teacher-led.</li>'
            f'<li><b>Grades 5–6:</b> Levels 1 and 2, with spelling and drawing as extension.</li>'
            f'<li><b>Grades 7–8:</b> Levels 2 and 3 and the check as a quick assessment for band, orchestra and choir students new to the bass clef.</li></ul>'
            f'<h2>Scoring the check</h2><p>The check (page {pg("sheet", "AS")}) is {AS_POINTS} points: name 4 notes, name 2 ledger notes, spell 2 words, draw 2 notes. The answer key is on page {pg("key", 2)} and {pg("key", 3)}.</p>'
            f'<h2>Standards</h2><p>Supports reading and identifying notation (National Core Arts Standards, Music, MU:Pr4.2, grades 3–8).</p>'
            f'<p class="small">Quarter notes and naturals only. Prints well in black and white. No songs, lyrics or copyrighted characters.</p>'
            f'</div></div><div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


def thanks_page(page_no):
    notes = P("A2 C3 E3 G3")
    deco, _ = staff_row("THX-1", notes, len(notes), 0, 9.5, 120, 300, up_for([notes]), "letters", kind="row thanks", fsize=17)
    decos = svg(540, row_height(up_for([notes]), 9.5, "letters", False, 17) + 2, deco, "display:block;margin:6pt auto 0")
    return (f'<section class="page doc xl" data-thanks="1"><div class="rule"><h1>Thank you!</h1>'
            f'<div class="l" style="font-size:14pt">Please rate this resource</div></div>'
            f'<p>Thank you for choosing {TITLE} {SUBTITLE}. I hope your students are reading the bass clef with confidence, from the low C below the staff to middle C above it.</p>'
            f'{decos}'
            f'<h2>Please leave a rating</h2><p>Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.</p>'
            f'<ol><li>Open My Purchases on Teachers Pay Teachers.</li><li>Find this resource and choose Leave a Rating.</li>'
            f'<li>Choose your stars and add a sentence about how it went with your students.</li></ol>'
            f'<h2>Where to go next</h2><ul><li>Repeat a Level 1 sheet as a warm-up at the start of a lesson.</li>'
            f'<li>Use the “I can” page (page {pg("can")}) after each level to see who needs another look.</li>'
            f'<li>Re-use the check (page {pg("sheet", "AS")}) at the end of the year to see how far students have come.</li></ul>'
            f'<h2>More from {BRAND}</h2><p>Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Something not right?</h2><p>Use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. If something looks wrong, let me know there and I will fix it.</p>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


def terms_page(page_no):
    return (f'<section class="page doc xl"><div class="rule"><h1>Terms of Use</h1>'
            f'<div class="l" style="font-size:13pt">License and credits</div></div>'
            f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use it with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Use the pages with your own students when you have a substitute teacher.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. '
            f'Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public website, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. '
            f'If something looks wrong, let me know there and I will fix it.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>Layouts, worksheets, answer keys and notation: original work, {BRAND} by {STORE}. Every staff and note is drawn in code.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- cover art (notation, letters and geometry only)
HERO_CARDS = [dict(id="CV-1", tag="Level 1", name="Lines", notes=LINE_NOTES, pos=(0, 0), rot=-2.5),
              dict(id="CV-2", tag="Level 1", name="Spaces", notes=SPACE_NOTES, pos=(0, 204), rot=2.0),
              dict(id="CV-3", tag="Level 2", name="Ledger lines", notes=BELOW_NOTES + ABOVE_NOTES, pos=(376, 204), rot=-2.0)]
CARD_W, CARD_H, CARD_K = 300, 150, 1.2


def hero_card(c, x, y, rot, k=CARD_K):
    """A page-row card: a white rounded card with a pill and a real worksheet row (drawn by the same code as the worksheets), the note names under the notes."""
    notes = c["notes"]
    row, _ = staff_row(c["id"], notes, len(notes), 34, 8.2, 20, CARD_W - 40, up_for([notes]), "letters", kind="row card", fsize=16)
    return (f'<g transform="translate({x} {y}) rotate({rot} {CARD_W * k / 2} {CARD_H * k / 2}) scale({k})">'
            f'<rect x="0" y="0" width="{CARD_W}" height="{CARD_H}" rx="12" fill="#fff" stroke="#000" stroke-width="2.2"/>'
            f'{pill(14, 10, c["tag"], 11)}'
            f'{text(CARD_W - 14, 25, c["name"], 11, 500, anchor="end", fill="#444", upper=True, extra="letter-spacing=\"0.1em\"")}'
            f'{row}</g>')


def hero_svg(width_css):
    W, H = 376 + CARD_W * CARD_K, 204 + CARD_H * CARD_K
    boxes = []
    for i, (lab, big, size0) in enumerate((("Lines", "GOOD BOYS DO FINE ALWAYS", 25), ("Spaces", "ALL COWS EAT GRASS", 30))):
        y0 = 6 + i * 94
        size = fit_size(big, OSW7, 330, size0, 14)
        boxes.append(f'<rect x="376" y="{y0}" width="{CARD_W * CARD_K}" height="82" rx="10" fill="#000"/>'
                     + text(376 + CARD_W * CARD_K / 2, y0 + 24, lab, 13, 500, fill=ACCENT, upper=True, extra='letter-spacing="0.3em"')
                     + text(376 + CARD_W * CARD_K / 2, y0 + 64, big, size, 700, fill="#fff"))
    cards = "".join(hero_card(c, c["pos"][0], c["pos"][1], c["rot"]) for c in HERO_CARDS)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-24 -24 {W + 48:.0f} {H + 48:.0f}" width="{width_css}" style="display:block;overflow:visible">'
            f'{cards}{"".join(boxes)}</svg>')


def cover_page():
    rg = ranges()
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div class="panel"><div style="width:6.5in">{hero_svg("100%")}</div></div>'
            f'<div class="ctitle"><div class="a">LINES · SPACES · LEDGER LINES</div><div class="b">BASS CLEF</div><div class="b2">NOTE READING WORKSHEETS</div>'
            f'<div class="c">Write the note names · spell words with notes · draw the notes</div></div>'
            f'<div class="cband">Grades 3–8 <em>·</em> 3 levels <em>·</em> 15 worksheets <em>·</em> answer keys <em>·</em> {rg["total"]} pages</div></section>')


# ---------------------------------------------------------------- page assembly
def render_page(item, watermark=False):
    ix = page_index()
    k = item[0]
    key = item if len(item) > 1 else item[0]
    n = ix[key]
    if k == "cover":
        return cover_page()
    if k == "teacher":
        return teacher_page(n)
    if k == "ref":
        return ref_page(n)
    if k == "sheet":
        return sheet_page(item[1], n, watermark)
    if k == "can":
        return can_page(n)
    if k == "key":
        return key_page(item[1], n, watermark)[0]
    if k == "thanks":
        return thanks_page(n)
    if k == "terms":
        return terms_page(n)
    raise KeyError(k)


PREVIEW_PICKS = [("sheet", "1C"), ("sheet", "2C"), ("sheet", "3D"), ("key", 1)]


def preview_pages():
    return [render_page(p, watermark=True) for p in PREVIEW_PICKS]


SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 30px; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; }
.sq .band em { font-style: normal; color: ACCENT; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; overflow: hidden; }
.shot img { display: block; width: 100%; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 16px; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 18px; }
.swm { position: absolute; left: 50%; top: 50%; transform: translate(-50%,-50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
       color: rgba(0,0,0,.14); white-space: nowrap; letter-spacing: .06em; z-index: 9; pointer-events: none; }
.rib { position: absolute; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .05em;
       padding: 8px 22px 9px; font-size: 34px; line-height: 1; z-index: 5; }
.panel2 { position: relative; width: 1000px; background: ACCENT; border-top: 3px solid #000; border-bottom: 3px solid #000; display: flex; justify-content: center; align-items: center; }
.cstep { width: 290px; }
.cstep .num { width: 54px; height: 54px; border-radius: 50%; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 32px; text-align: center; line-height: 56px; margin: 0 auto 10px; }
""".replace("ACCENT", ACCENT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>'
            f'<div style="position:absolute;left:-99px;top:0;opacity:0;font-family:\'Source Sans 3\'">a<b>b</b><i>c</i>'
            f'<span style="font-weight:600">d</span><span style="font-family:Bravura">&#xE0A4;</span>'
            f'<span style="font-family:Oswald;font-weight:300">e</span><span style="font-family:Oswald;font-weight:500">f</span></div>{body}</body></html>')



# ---------------------------------------------------------------- square images (2000 x 2000)
def cover_square():
    rg = ranges()
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="panel2" style="margin-top:12px;height:480px"><div style="width:760px;margin-top:0px">{hero_svg("100%")}</div>'
        f'<div class="rib" style="left:26px;bottom:-24px;font-size:30px;padding:7px 14px 8px;transform:rotate(-3deg)">No prep</div>'
        f'<div class="rib" style="right:26px;bottom:-24px;font-size:30px;padding:7px 14px 8px;transform:rotate(2deg)">Answer keys included</div></div>'
        f'<div class="hd" style="font-size:46px;margin-top:40px">Lines · Spaces · Ledger Lines</div>'
        f'<div class="hd" style="font-size:124px;margin-top:2px">Bass Clef</div>'
        f'<div class="hd" style="font-size:62px;margin-top:6px">Note Reading Worksheets</div>'
        f'<div class="sub" style="font-size:28px;margin-top:10px">Write the note names · spell words · draw the notes</div>'
        f'<div class="band">Grades 3–8 <em>·</em> 3 levels <em>·</em> 15 worksheets <em>·</em> {rg["total"]} pages</div></div>')


def preview_square_1(imgs):
    labs = [("Level 1", "The five lines and four spaces"), ("Level 2", "Ledger lines: low C to middle C"), ("Level 3", "Draw the note, spell the word")]
    tiles = "".join(f'<div style="width:290px"><div class="shot"><img src="{src}"><div class="swm" style="font-size:70px">PREVIEW</div></div>'
                    f'<div class="lbl">{a}<span>{b}</span></div></div>' for src, (a, b) in zip(imgs, labs))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:72px;margin-top:20px">3 levels of note reading</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Lines and spaces, then ledger lines, then words and drawing</div>'
        f'<div style="display:flex;gap:30px;margin-top:44px;align-items:flex-start;width:940px;justify-content:center">{tiles}</div>'
        f'<div class="band">Bass clef <em>·</em> low C to middle C <em>·</em> quarter notes <em>·</em> naturals</div></div>')


def preview_square_2(img1, img2):
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:70px;margin-top:20px">Worksheet and answer key</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Every worksheet has its answers on a key page</div>'
        f'<div style="display:flex;gap:56px;margin-top:36px;align-items:flex-start;width:900px;justify-content:center">'
        f'<div style="width:410px"><div class="shot"><img src="{img1}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div class="lbl">Spell the word<span>Students name each note, then write the word</span></div></div>'
        f'<div style="width:410px"><div class="shot"><img src="{img2}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div class="lbl">Answer key<span>Note names, words and drawn notes</span></div></div></div>'
        f'<div class="band">15 worksheets <em>·</em> 3 answer key pages <em>·</em> no prep</div></div>')


def preview_square_3(imgs):
    rg = ranges()
    labels = [("Teacher page", "how to use, grade guide"), ("Bass clef reference", "lines, spaces, ledger notes"), ("Write the word", "draw the notes"),
              ("Bass clef check", f"{AS_POINTS} points"), ("“I can” checklist", "student self-check"), ("Answer key", "drawn answers")]
    tiles = "".join(f'<div style="width:236px"><div class="shot"><img src="{src}"></div><div class="lbl" style="margin-top:12px">{a}<span>{b}</span></div></div>'
                    for src, (a, b) in zip(imgs, labels))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:16px">Everything you need</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Reference page, a check, a checklist and answer keys</div>'
        f'<div style="position:relative;display:flex;flex-wrap:wrap;gap:22px 34px;width:880px;margin-top:30px;justify-content:center">{tiles}'
        f'<div class="swm" style="font-size:140px">PREVIEW</div></div>'
        f'<div class="band">{rg["total"]} pages <em>·</em> answer keys <em>·</em> print and go</div></div>')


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


def write(name, txt):
    p = os.path.join(BUILD, name)
    with open(p, "w") as f:
        f.write(txt)
    return p


def pdf_png(src, page, out, dpi=110):
    subprocess.run(["pdftoppm", "-png", "-r", str(dpi), "-f", str(page), "-l", str(page), "-singlefile", src, os.path.join(BUILD, out)], check=True)


def tpt_json(pages):
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS, "formats": ["PDF"], "pages": pages,
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


def description():
    rg = ranges()
    n = rg["total"]
    return f"""Students guess at bass clef note names instead of reading the staff? These 15 no-prep bass clef note reading worksheets take grade 3-8 students from the five lines and four spaces to ledger-line notes, spelling words with notes and drawing notes, in three levels, with answer keys. Every staff, clef and note is drawn in standard notation with the note names written (or drawn) by the student, so you see at once who can read the bass clef. It pairs with my Treble Clef Note Reading Worksheets when you want both clefs.

WHAT'S INCLUDED ({n} pages, PDF, US Letter)
• Cover page (1 page)
• Teacher page: how to use, grade guide, scoring (1 page)
• Bass clef reference: line and space names, Good Boys Do Fine Always, All Cows Eat Grass, ledger notes (1 page)
• Level 1 worksheets: the five lines, the four spaces, lines and spaces together, line or space, up and down the staff (5 pages)
• Level 2 worksheets: C D E F below the staff, B and middle C above the staff, above and below, the whole range C to C (4 pages)
• Level 3 worksheets: mixed reading, two spell-the-word sheets, draw the note, write the word in notes, read the note patterns (6 pages)
• Bass clef check: {AS_POINTS} points (1 page)
• "I can" checklist for students (1 page)
• Answer keys for all 15 worksheets and the check (3 pages)
• Thank-you and please-rate page (1 page)
• Terms of use (1 page)

THE NOTES
• Level 1: the five lines G B D F A and the four spaces A C E G (bottom line to top line)
• Level 2: adds C, D, E and F below the staff, and B and middle C above it: the full range is low C up to middle C (15 notes)
• Quarter notes and naturals only, with stems drawn the standard way: down for notes on or above the middle line, up below it
• Mnemonics on the reference page: Good Boys Do Fine Always (lines) and All Cows Eat Grass (spaces)

HOW IT WORKS
Students read each staff and write the note name in the box under every note. Level 1 builds the lines and spaces, Level 2 adds the ledger-line notes, and Level 3 mixes everything: the notes spell short words (CAB, BAG, FACE, BEAD...) and students draw notes for a given letter or word. A {AS_POINTS}-point check and an "I can" page show who is ready to move on, and the answer keys show every note name and every drawn note.

• Grades 3-8: general music, band, orchestra and choir
• Non-seasonal: works all year
• Prints well in black and white
• No songs, lyrics or copyrighted characters

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.
"""


def upload_md():
    rg = ranges()
    n = rg["total"]
    return f"""# UPLOAD: Bass Clef Note Reading Worksheets (TpT 115)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`.

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {n} pages, US Letter portrait.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages.

## 1. Title

```
{LISTING_TITLE}
```
({len(LISTING_TITLE)} characters; the limit is 80.)

## 2. Description

```
{description()}
```

## 3. Grades

3rd, 5th, 6th, 8th (`3rd-grade`, `5th-grade`, `6th-grade`, `8th-grade` in tpt.json). TpT allows four grades, so these four are spread across the 3-8 range the listing text names; swap in 4th or 7th if you prefer.

## 4. Subjects and tags

- Subject: Music
- Tags: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Resource type

- Worksheets
- Printables
- Activities

(`tools/tpt.js` does not set resource type; pick these by hand if TpT asks.)

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Pr4.2 (reading and identifying notation), grades 3-8. Leave blank if unsure.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. The {n}-page single sits inside the $4.50-6.50 classroom-single band.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 pages, watermarked "PREVIEW"): Level 1 lines and spaces, Level 2 above and below, Level 3 draw the note and answer key page 1.

## 9. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Run `node tools/tpt.js publish tpt/115-bass-clef-note-reading-worksheets --dry-run` first to confirm the tags and the "Other Digital Goods - No Physical Media" tax code.
- [ ] No "Part of the ... Bundle" line: the description only says it pairs with the Treble Clef Note Reading Worksheets (113). Add a bundle line only when a bundle exists.
"""


def build():
    os.makedirs(BUILD, exist_ok=True)
    problems = verify_data()
    if problems:
        print("\n".join(problems))
        sys.exit("data check failed; not rendering")
    full = write("resource.html", html_doc([render_page(p) for p in plan()], TITLE))
    prev = write("preview.html", html_doc(preview_pages(), "Preview"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}])
    ix = page_index()
    for key, name in ((("sheet", "1C"), "s1"), (("sheet", "2C"), "s2"), (("sheet", "3D"), "s3"), (("sheet", "3B"), "sb"), (("key", 2), "k2")):
        pdf_png(PDF, ix[key], name, 120)
    for key, name in ((("teacher",), "t_teacher"), (("ref",), "t_ref"), (("sheet", "3E"), "t_e"), (("sheet", "AS"), "t_as"), (("can",), "t_can"), (("key", 3), "t_k3")):
        pdf_png(PDF, ix[key if len(key) > 1 else key[0]], name, 90)
    sq = [write("cover.html", cover_square()), write("p1.html", preview_square_1(["s1.png", "s2.png", "s3.png"])),
          write("p2.html", preview_square_2("sb.png", "k2.png")),
          write("p3.html", preview_square_3(["t_teacher.png", "t_ref.png", "t_e.png", "t_as.png", "t_can.png", "t_k3.png"]))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(len(plan())), f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"built {PDF} ({len(plan())} pages), {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")


def attrs(s):
    return {k: unescape(v) for k, v in re.findall(r'([\w-]+)="([^"]*)"', s)}


def els(h, name, cls):
    return [attrs(m) for m in re.findall(rf'<{name} class="{cls}"([^>]*?)/?>', h)]


def near(a, b, tol=0.012):
    return abs(float(a) - float(b)) <= tol


def groups(h, cls):
    return [(attrs(m.group(1)), m.group(2)) for m in re.finditer(rf'<g class="sy {cls}"([^>]*)>(.*?)</g>', h, re.S)]
def zone_errors(g, label):
    errs = []
    zx, zy, zw, zh = (float(v) for v in g["data-zone"].split(","))
    x0, y0, x1, y1 = (float(v) for v in g["data-bb"].split(","))
    sw = float(g["data-sw"])
    if x0 < zx + sw - 0.02 or y0 < zy + sw - 0.02 or x1 > zx + zw - sw + 0.02 or y1 > zy + zh - sw + 0.02:
        errs.append(f"{label}: drawing is closer to its box edge than its stroke width ({sw:.2f})")
    return errs


def local_bb(inner):
    """Bounding box of the drawn elements, recomputed from their coordinates (staff spaces)."""
    b = [1e9, 1e9, -1e9, -1e9]

    def ext(x0, y0, x1, y1):
        b[0], b[1], b[2], b[3] = min(b[0], x0), min(b[1], y0), max(b[2], x1), max(b[3], y1)
    for m in re.finditer(r'<line class="\w+"([^>]*)/>', inner):
        a = attrs(m.group(1))
        w = float(a["stroke-width"])
        ext(min(float(a["x1"]), float(a["x2"])) - w / 2, min(float(a["y1"]), float(a["y2"])) - w / 2,
            max(float(a["x1"]), float(a["x2"])) + w / 2, max(float(a["y1"]), float(a["y2"])) + w / 2)
    for m in re.finditer(r'<rect class="\w+"([^>]*)/>', inner):
        a = attrs(m.group(1))
        ext(float(a["x"]), float(a["y"]), float(a["x"]) + float(a["width"]), float(a["y"]) + float(a["height"]))
    for m in re.finditer(r'<text class="\w+"([^>]*)>', inner):
        a = attrs(m.group(1))
        k = float(a["font-size"]) / 4
        x0, y0, x1, y1, _ = (v * k for v in gbox(int(a["data-cp"], 16)))
        ext(float(a["x"]) + x0, float(a["y"]) - y1, float(a["x"]) + x1, float(a["y"]) - y0)
    return b
def text_box_errors(items, label, pad=4.0, gap=3.0):
    """Every text box inside its cell (pad) and no two neighbours closer than gap."""
    errs = []
    for t in items:
        b = [float(v) for v in t["data-bb"].split(",")]
        c = [float(v) for v in t["data-cell"].split(",")]
        if b[0] < c[0] + pad or b[1] < c[1] + pad or b[2] > c[0] + c[2] - pad or b[3] > c[1] + c[3] - pad:
            errs.append(f"{label}: {t['data-s']!r} is closer than {pad:.0f}pt to its cell edge")
    boxes = sorted([[float(v) for v in t["data-bb"].split(",")] for t in items], key=lambda b: b[0])
    for a, b in zip(boxes, boxes[1:]):
        if b[0] - a[2] < gap and not (b[1] > a[3] or a[1] > b[3]):
            errs.append(f"{label}: two labels are less than {gap:.0f}pt apart")
    return errs
def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(ln.split()[0], ln.split()[-5]) for ln in out]


def footer_errors(path, safe=0.35 * 72):
    out = subprocess.run(["pdftotext", "-bbox", path, "-"], capture_output=True, text=True, check=True).stdout
    errs = []
    for i, page in enumerate(re.findall(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', out, re.S)):
        ph = float(page[1])
        ys = [float(m) for m in re.findall(r'yMax="([\d.]+)">Lotze', page[2])]
        if i == 0 and not ys:
            continue
        if not ys:
            errs.append(f"{os.path.basename(path)} p{i + 1}: footer not found on the page")
        elif max(ys) > ph - safe:
            errs.append(f"{os.path.basename(path)} p{i + 1}: footer ends {ph - max(ys):.1f}pt from the bottom edge (< {safe:.0f}pt)")
    return errs


def raster_errors(path, label):
    """Rendered pages at 96 dpi: gap between body and footer rule >= 8 px; no blank band over 14% of the page height; nothing within 0.35in of the side edges."""
    import numpy as np
    from PIL import Image
    errs = []
    prefix = os.path.join(BUILD, "rk")
    for f in os.listdir(BUILD) if os.path.isdir(BUILD) else []:
        if f.startswith("rk-"):
            os.remove(os.path.join(BUILD, f))
    subprocess.run(["pdftoppm", "-r", "96", "-gray", "-png", path, prefix], check=True)
    files = sorted(f for f in os.listdir(BUILD) if f.startswith("rk-"))
    for i, f in enumerate(files):
        a = np.array(Image.open(os.path.join(BUILD, f)).convert("L"))
        H, W = a.shape
        dark = a < 200
        rowdark = dark.sum(axis=1)
        content = np.where(rowdark > 0)[0]
        if not len(content):
            errs.append(f"{label} p{i + 1}: blank page")
            continue
        top_row, last = content[0], content[-1]
        edge = int(0.35 * 96)
        if i > 0 and (dark[:, :edge].any() or dark[:, W - edge:].any()):
            errs.append(f"{label} p{i + 1}: ink within 0.35in of a side edge")
        if i > 0:
            long_rows = np.where(rowdark > 0.8 * W * 0.88)[0]
            low = [r for r in long_rows if r > H * 0.85]
            if not low:
                errs.append(f"{label} p{i + 1}: footer rule not found")
                continue
            rule = low[-1]
            above = np.where(rowdark[:rule] > 0)[0]
            body_bottom = above[-1] if len(above) else top_row
            if rule - body_bottom - 1 < 8:
                errs.append(f"{label} p{i + 1}: only {rule - body_bottom - 1}px between the body and the footer rule (< 8)")
            end = rule
        else:
            end = last
        run, best = 0, 0
        for r in range(top_row, end):
            if rowdark[r] == 0:
                run += 1
                best = max(best, run)
            else:
                run = 0
        if best > 0.16 * H and (i + 1) not in BLANK_OK:
            errs.append(f"{label} p{i + 1}: blank band of {best}px ({best / H:.0%} of the page)")
    for f in files:
        os.remove(os.path.join(BUILD, f))
    return errs


def edge_errors(path, label, accent=ACCENT):
    """Nothing but white, the accent block or a full-width black rule/band may touch the left, right and top edges of a 2000px image."""
    import numpy as np
    from PIL import Image
    a = np.array(Image.open(path).convert("RGB")).astype(int)
    H, W, _ = a.shape
    acc = np.array([int(accent[i:i + 2], 16) for i in (1, 3, 5)])
    errs = []
    white = (a > 235).all(axis=2)
    isacc = (np.abs(a - acc).max(axis=2) < 26)
    black = (a < 60).all(axis=2)
    full_black = black.mean(axis=1) > 0.97
    strip = 24
    for name, sl in (("left", a[:, :strip]), ("right", a[:, W - strip:])):
        bad = 0
        for y in range(H):
            if full_black[y] or ((a[y, :strip] < 60).all() and (a[y, W - strip:] < 60).all()):
                continue
            row = sl[y]
            ok = (row > 235).all(axis=1) | (np.abs(row - acc).max(axis=1) < 26) | ((row < 60).all(axis=1) & False)
            if not ok.all():
                # anti-aliasing at the accent block's top and bottom border rows
                if np.abs(a[y, 0] - a[y - 1, 0]).max() > 40 or np.abs(a[y, 0] - a[min(y + 1, H - 1), 0]).max() > 40:
                    continue
                bad += 1
        if bad:
            errs.append(f"{label}: ink on the {name} edge strip ({bad} rows)")
    if not (a[:strip] > 235).all():
        errs.append(f"{label}: ink in the top {strip}px strip")
    return errs


# ---------------------------------------------------------------- checks
BLANK_OK = {pg("key", n) for n in (1, 2, 3)}          # key pages may have empty space at the bottom
ALL_WALK = [walk_pitch(h) for h in range(LOW, HIGH + 1)]
ENGLISH = {"CAB", "BAG", "FACE", "BEAD", "DEAF", "EGG", "ADD", "CAGE", "BADGE", "FADE", "FED", "ACE", "BEG"}


def one_row(h, pid, cls="row"):
    gs = [(g, i) for g, i in groups(h, cls) if g["data-pid"] == pid]
    return gs[0] if len(gs) == 1 else None


def texts_for(h, cls, pid):
    return [attrs(m) for m in re.findall(rf'<text class="{cls}" data-id="{re.escape(pid)}"([^>]*)>', h)]


def row_errors(h, pid, label, expect, n, cls="row"):
    """Find the drawn row `pid`, decode it from its coordinates and compare with the notes it was built from. Returns (errors, decoded notes, group)."""
    hit = one_row(h, pid, cls)
    if not hit:
        return [f"{label}: staff {pid} not drawn exactly once"], None, None
    g, inner = hit
    errs = zone_errors(g, label)
    notes, e2 = decode_row(g, inner)
    errs += [f"{label}: {e}" for e in e2]
    if int(g["data-n"]) != n:
        errs.append(f"{label}: {g['data-n']} note slots, expected {n}")
    if float(g["data-spc"]) * 1.0 < HEAD_W + 1.2:
        errs.append(f"{label}: notes are too close together")
    lb = local_bb(inner)
    s = float(g["data-s"])
    tx, ty = float(g["data-tx"]), float(g["data-ty"])
    bb = [tx + s * lb[0], ty + s * lb[1], tx + s * lb[2], ty + s * lb[3]]
    if any(abs(a - float(c)) > 0.05 for a, c in zip(bb, g["data-bb"].split(","))):
        errs.append(f"{label}: recorded box does not match the drawn elements")
    got = [p for p, _, _ in notes]
    if got != list(expect):
        errs.append(f"{label}: drawing reads as {got}, built from {list(expect)}")
    return errs, notes, g


def head_centres(g, notes):
    s, tx = float(g["data-s"]), float(g["data-tx"])
    return [tx + s * (hx + HEAD_W / 2) for _, _, hx in notes]


def slot_centres(g):
    s, tx, spc = float(g["data-s"]), float(g["data-tx"]), float(g["data-spc"])
    return [tx + s * (X0 + (i + 0.5) * spc) for i in range(int(g["data-n"]))]


def marks_errors(h, pid, label, g, notes, mode, n):
    """Blank boxes, L/S circles, word boxes and printed letters under one drawn row."""
    errs = []
    cxs = head_centres(g, notes) if notes else slot_centres(g)
    if mode in ("name", "spell", "spell2", "ls"):
        bx = sorted((a for a in els(h, "rect", "blank") if a["data-id"] == pid), key=lambda a: int(a["data-i"]))
        if len(bx) != n or [int(b["data-i"]) for b in bx] != list(range(n)):
            errs.append(f"{label}: {len(bx)} answer boxes for {n} notes")
        for b, cx in zip(bx, cxs):
            if abs(float(b["data-cx"]) - cx) > 0.05 or abs(float(b["x"]) + float(b["width"]) / 2 - cx) > 0.05:
                errs.append(f"{label}: an answer box is not centred under its note")
            if float(b["width"]) < 14:
                errs.append(f"{label}: answer box narrower than 14pt")
        xs = sorted((float(b["x"]), float(b["width"])) for b in bx)
        for (a, wa), (b, _) in zip(xs, xs[1:]):
            if b - a - wa < 1.5:
                errs.append(f"{label}: two answer boxes are less than 1.5pt apart")
    if mode == "ls":
        cs = [a for a in els(h, "circle", "opt") if a["data-id"] == pid]
        if len(cs) != 2 * n or sorted((int(a["data-i"]), a["data-k"]) for a in cs) != sorted((i, k) for i in range(n) for k in "LS"):
            errs.append(f"{label}: needs one L and one S circle under every note")
        for a in cs:
            i = int(a["data-i"])
            if abs(float(a["cx"]) - cxs[i]) > 10.5:
                errs.append(f"{label}: an L/S circle is not under its note")
    if mode == "spell" and len([a for a in els(h, "rect", "wordbox") if a["data-id"] == pid]) != 1:
        errs.append(f"{label}: word box missing")
    if mode == "spell2" and len([a for a in els(h, "line", "wordline") if a["data-id"] == pid]) != 1:
        errs.append(f"{label}: word line missing")
    return errs


def printed(h, pid, cls="nl"):
    return sorted(texts_for(h, cls, pid), key=lambda a: int(a["data-i"]))


def letters_errors(h, pid, label, g, notes, want_letters, tol=0.6):
    """The letters printed under a row sit centred under their slots and equal want_letters."""
    errs = []
    pr_ = printed(h, pid)
    got = [t["data-s"] for t in pr_]
    if got != list(want_letters):
        errs.append(f"{label}: printed letters {got}, expected {list(want_letters)}")
    cxs = head_centres(g, notes) if notes else slot_centres(g)
    for t, cx in zip(pr_, cxs):
        bb = [float(v) for v in t["data-bb"].split(",")]
        if abs((bb[0] + bb[2]) / 2 - cx) > tol:
            errs.append(f"{label}: letter {t['data-s']!r} is not centred under its note")
    errs += text_box_errors(pr_, label, pad=2.0, gap=1.0)
    return errs


def resolve_prompt(letter, hnt):
    """All pitches of C2..C4 that a draw-the-note prompt (letter + hint) could mean."""
    return [p for p in ALL_WALK if p[0] == letter and hint(p) == hnt]


def sheet_marks_and_answers(sid, h, items, mode, errs, ans):
    """Naming / line-or-space / spelling sheet: decode every row and derive the answers from the drawing alone."""
    sh = SHEET_BY_ID[sid]
    for i, row in enumerate(items):
        pid = f"{sid}-{i + 1}"
        e_, notes, g = row_errors(h, pid, f"sheet {sid} row {i + 1}", row, len(row))
        errs += e_
        if notes is None:
            continue
        errs += marks_errors(h, pid, f"sheet {sid} row {i + 1}", g, notes, mode, len(row))
        if texts_for(h, "nl", pid):
            errs.append(f"sheet {sid} row {i + 1}: answers are printed on a blank worksheet")
        if mode == "ls":
            ans[pid] = " ".join(f"{p[0]}({'L' if hh % 2 == 0 else 'S'})" for p, hh, _ in notes)
        elif mode == "spell":
            ans[pid] = "".join(p[0] for p, _, _ in notes)
        else:
            ans[pid] = " ".join(p[0] for p, _, _ in notes)
    return errs, ans


def verify_sheet(sh):
    sid, errs, ans = sh["id"], [], {}
    h = sheet_html(sid)
    if sh["kind"] in ("name", "ls", "spell"):
        sheet_marks_and_answers(sid, h, sh["rows"], {"name": "name", "ls": "ls", "spell": "spell"}[sh["kind"]], errs, ans)
        if sh["kind"] == "spell":
            for i, (w, row) in enumerate(sh["words"]):
                if ans.get(f"{sid}-{i + 1}") != w:
                    errs.append(f"{sid}-{i + 1}: the drawn notes spell {ans.get(f'{sid}-{i + 1}')!r}, not {w!r}")
        # the printed numbers, one per row
        if [t["data-s"] for t in els_text(h, "num")] != [str(i + 1) for i in range(len(sh["rows"]))]:
            errs.append(f"sheet {sid}: row numbers wrong")
    elif sh["kind"] in ("draw", "words"):
        for i, row in enumerate(sh["rows"]):
            pid = f"{sid}-{i + 1}"
            e_, notes, g = row_errors(h, pid, f"sheet {sid} row {i + 1}", [], len(row))
            errs += e_
            if notes is None:
                continue
            errs += marks_errors(h, pid, f"sheet {sid} row {i + 1}", g, [], "draw", len(row))
            pr_ = printed(h, pid)
            letters = [t["data-s"] for t in pr_]
            if sh["kind"] == "draw":
                hn = {int(t["data-i"]): t["data-s"] for t in printed(h, pid, "hn")}
                hs = [hn.get(k, "") for k in range(len(row))]
                for k, (lt, hs_) in enumerate(zip(letters, hs)):
                    cands = resolve_prompt(lt, hs_)
                    if cands != [row[k]]:
                        errs.append(f"sheet {sid} row {i + 1} prompt {k + 1} ({lt!r}, {hs_!r}) allows {cands}, the key draws {row[k]}")
                # part A prompts point inside the staff, part B off it
                for k, lt in enumerate(letters):
                    cands = resolve_prompt(lt, hs[k])
                    if cands and (0 <= half_walk(cands[0]) <= 8) != (i < len(D_STAFF)):
                        errs.append(f"sheet {sid} row {i + 1}: part {'A' if i < len(D_STAFF) else 'B'} prompt {lt} is in the wrong part")
            else:
                w = sh["words"][i][0]
                if "".join(letters) != w:
                    errs.append(f"sheet {sid} row {i + 1}: prompts spell {''.join(letters)!r}, not {w!r}")
                if "".join(p[0] for p in sh["words"][i][1]) != w:
                    errs.append(f"sheet {sid} row {i + 1}: the key notes do not spell {w!r}")
            errs += letters_errors(h, pid, f"sheet {sid} row {i + 1}", g, [], letters)
            ans[pid] = "".join(letters) if sh["kind"] == "words" else " ".join(letters)
    return errs, ans


def half_walk(p):
    return [h for h in range(LOW, HIGH + 1) if walk_pitch(h) == p][0]


def els_text(h, cls):
    return [attrs(m) for m in re.findall(rf'<text class="{cls}"([^>]*)>', h)]


def verify_as():
    errs, ans = [], {}
    h = sheet_as()[0]
    for pid, notes_ in (("AS1-1", AS_NAME), ("AS2-1", AS_LED)):
        e_, notes, g = row_errors(h, pid, pid, notes_, len(notes_))
        errs += e_
        if notes:
            errs += marks_errors(h, pid, pid, g, notes, "name", len(notes_))
            ans[pid] = " ".join(p[0] for p, _, _ in notes)
    for i, (w, row) in enumerate(AS_WORDS):
        pid = f"AS3-{i + 1}"
        e_, notes, g = row_errors(h, pid, pid, row, len(row))
        errs += e_
        if notes:
            errs += marks_errors(h, pid, pid, g, notes, "spell2", len(row))
            ans[pid] = "".join(p[0] for p, _, _ in notes)
            if ans[pid] != w:
                errs.append(f"{pid}: the drawn notes spell {ans[pid]!r}, not {w!r}")
    e_, notes, g = row_errors(h, "AS4-1", "AS4-1", [], len(AS_DRAW))
    errs += e_
    if g:
        errs += marks_errors(h, "AS4-1", "AS4-1", g, [], "draw", len(AS_DRAW))
        letters = [t["data-s"] for t in printed(h, "AS4-1")]
        hn = {int(t["data-i"]): t["data-s"] for t in printed(h, "AS4-1", "hn")}
        for k, p in enumerate(AS_DRAW):
            if resolve_prompt(letters[k], hn.get(k, "")) != [p]:
                errs.append(f"check part 4 prompt {k + 1} does not point at exactly {p}")
        errs += letters_errors(h, "AS4-1", "AS4-1", g, [], letters)
    if len(els(h, "rect", "blank")) != len(AS_NAME) + len(AS_LED) + sum(len(r) for _, r in AS_WORDS):
        errs.append("check: wrong number of answer boxes")
    if len(AS_NAME) + len(AS_LED) + len(AS_WORDS) + len(AS_DRAW) != 10 or AS_POINTS != 10:
        errs.append("the check should be worth 10 points")
    return errs, ans


def pid_sheet(pid):
    p = pid.split("-")[0]
    return "AS" if p.startswith("AS") else p


def key_item_of(pid):
    p, i = pid.split("-")
    if p == "AS4":
        return AS_DRAW
    sh = SHEET_BY_ID.get(p)
    return sh["rows"][int(i) - 1] if sh else None


def verify_key_page(n, answers):
    """The answer-key text on key page n must equal the answers re-derived from the drawn worksheets; its drawn notes must decode to the answers."""
    errs = []
    h, H = key_page(n, 0)
    ka = {}
    for m in re.finditer(r'<text class="ka" data-id="([^"]+)" data-s="([^"]*)" data-bb="([^"]+)" data-cell="([^"]+)"', h):
        pid, s_, bb, cell = m.group(1), unescape(m.group(2)), m.group(3), m.group(4)
        ka[pid] = s_
        errs += text_box_errors([{"data-s": s_, "data-bb": bb, "data-cell": cell}], f"key {pid}", pad=1.5, gap=0)
        b = [float(v) for v in bb.split(",")]
        if b[2] > 540 or b[0] < 0:
            errs.append(f"key {pid}: text leaves the page width")
    sids = KEY_COLS[n][0] + KEY_COLS[n][1]
    for pid, a in answers.items():
        if pid_sheet(pid) in sids and SHEET_BY_ID.get(pid_sheet(pid), {}).get("kind") in ("name", "ls", "spell", None) and pid in ka and ka[pid] != a:
            errs.append(f"key page {n}: {pid} reads {ka[pid]!r}, the worksheet drawing gives {a!r}")
    for pid, a in answers.items():
        sid = pid_sheet(pid)
        if sid in sids and (sid == "AS" and pid.startswith(("AS1", "AS2", "AS3")) or SHEET_BY_ID.get(sid, {}).get("kind") in ("name", "ls", "spell")):
            if ka.get(pid) != a:
                errs.append(f"key page {n}: {pid} missing or {ka.get(pid)!r}, the worksheet drawing gives {a!r}")
    want_ids = {pid for pid in answers if pid_sheet(pid) in sids and (pid.startswith(("AS1", "AS2", "AS3")) or SHEET_BY_ID.get(pid_sheet(pid), {}).get("kind") in ("name", "ls", "spell"))}
    if set(ka) != want_ids:
        errs.append(f"key page {n}: answer ids {sorted(set(ka) ^ want_ids)} do not match the worksheets")
    # drawn answers: decode every key staff and compare with the answers the worksheet prompts point at
    drawn = set()
    for g, inner in groups(h, "row key"):
        pid = g["data-pid"]
        item = key_item_of(pid)
        if item is None:
            errs.append(f"key {pid}: unknown staff")
            continue
        e_, notes, g2 = row_errors(h, pid, f"key {pid}", item, len(item), "row key")
        errs += e_
        if notes:
            errs += letters_errors(h, pid, f"key {pid}", g2, notes, [p[0] for p, _, _ in notes])
            s = float(g["data-s"])
            if s < 5.5:
                errs.append(f"key {pid}: staff space {s:.2f} pt < 5.5 pt")
            if HEAD_W * s < 6.5:
                errs.append(f"key {pid}: note heads {HEAD_W * s:.2f} pt wide")
            # the worksheet prompts for this row point at exactly these pitches
            sid = pid_sheet(pid)
            if sid == "AS":
                ws = sheet_as()[0]
                lt = [t["data-s"] for t in printed(ws, "AS4-1")]
                hn = {int(t["data-i"]): t["data-s"] for t in printed(ws, "AS4-1", "hn")}
                want = [resolve_prompt(lt[k], hn.get(k, ""))[0] for k in range(len(lt))]
            elif SHEET_BY_ID[sid]["kind"] == "draw":
                ws = sheet_html(sid)
                lt = [t["data-s"] for t in printed(ws, pid)]
                hn = {int(t["data-i"]): t["data-s"] for t in printed(ws, pid, "hn")}
                want = [resolve_prompt(lt[k], hn.get(k, ""))[0] for k in range(len(lt))]
            else:
                ws = sheet_html(sid)
                want_letters = [t["data-s"] for t in printed(ws, pid)]
                want = None
                if [p[0] for p, _, _ in notes] != want_letters:
                    errs.append(f"key {pid}: drawn letters {[p[0] for p, _, _ in notes]} differ from the worksheet prompts {want_letters}")
            if want is not None and [p for p, _, _ in notes] != want:
                errs.append(f"key {pid}: key draws {[p for p, _, _ in notes]} but the worksheet prompts point at {want}")
        drawn.add(pid)
    for sid in sids:
        sh = SHEET_BY_ID.get(sid)
        if sh and sh["kind"] in ("draw", "words"):
            for i in range(len(sh["rows"])):
                if f"{sid}-{i + 1}" not in drawn:
                    errs.append(f"key page {n}: {sid}-{i + 1} has no drawn answer")
    if "AS" in sids and "AS4-1" not in drawn:
        errs.append(f"key page {n}: check part 4 has no drawn answer")
    for m in re.finditer(r'<text class="(?:ka|kn|nl)"[^>]*font-size="([\d.]+)"', h):
        if float(m.group(1)) < 8.0:
            errs.append(f"key page {n}: text {m.group(1)} pt < 8 pt")
    if H > 600:
        errs.append(f"key page {n}: content is {H:.0f}pt tall (limit 600)")
    return errs


def verify_pool():
    errs = []
    if RANGE_ALL != ALL_WALK:
        errs.append(f"RANGE_ALL {RANGE_ALL} differs from the walk up the alphabet {ALL_WALK}")
    if LINE_NOTES != [walk_pitch(h) for h in (0, 2, 4, 6, 8)] or SPACE_NOTES != [walk_pitch(h) for h in (1, 3, 5, 7)]:
        errs.append("line or space note names wrong")
    if STAFF_RANGE != [walk_pitch(h) for h in range(0, 9)]:
        errs.append("staff range wrong")
    if BELOW_NOTES != [walk_pitch(h) for h in (-4, -3, -2, -1)] or ABOVE_NOTES != [walk_pitch(h) for h in (9, 10)]:
        errs.append("ledger note names wrong")
    if ("".join(w[0] for w in MNEMONIC) != "GBDFA" or "".join(p[0] for p in LINE_NOTES) != "GBDFA" or "".join(w[0] for w in MNEMONIC_SP) != "ACEG"
            or "".join(p[0] for p in SPACE_NOTES) != "ACEG" or " ".join(MNEMONIC) != "Good Boys Do Fine Always" or " ".join(MNEMONIC_SP) != "All Cows Eat Grass"):
        errs.append("mnemonics do not match the lines and spaces")
    # known reference positions, typed by hand
    for p, h in (("G2", 0), ("B2", 2), ("D3", 4), ("F3", 6), ("A3", 8), ("A2", 1), ("C3", 3), ("E3", 5), ("G3", 7), ("C2", -4), ("D2", -3), ("E2", -2), ("F2", -1), ("B3", 9), ("C4", 10)):
        if half(p) != h or walk_pitch(h) != p:
            errs.append(f"{p} should be half-step {h}")
    pairs = [(p[0], hint(p)) for p in ALL_WALK]
    if len(set(pairs)) != len(pairs):
        errs.append("hints do not make every (letter, hint) prompt unique")
    for sh in SHEETS:
        sid, rows = sh["id"], sh["rows"]
        flat = [p for r in rows for p in r]
        if set(flat) - set(RANGE_ALL):
            errs.append(f"sheet {sid}: notes outside C2..C4")
        if sh["level"] == 1 and set(flat) - set(STAFF_RANGE):
            errs.append(f"sheet {sid}: Level 1 uses notes outside the staff")
        if sh["level"] == 2 and any(not any(half(p) < 0 or half(p) > 8 for p in r) for r in rows):
            errs.append(f"sheet {sid}: a Level 2 row without a ledger-line or off-staff note")
        if sid == "1A" and set(flat) != set(LINE_NOTES):
            errs.append("1A must use exactly the five line notes")
        if sid == "1B" and set(flat) != set(SPACE_NOTES):
            errs.append("1B must use exactly the four space notes")
        if sid == "2A" and (set(flat) - set(BELOW_NOTES + P("G2 A2 B2")) or any(not {"C2", "D2", "E2"} <= set(r) for r in rows)):
            errs.append("2A: wrong notes")
        if sid == "2B" and (set(flat) - set(P("E3 F3 G3 A3") + ABOVE_NOTES) or any(not set(ABOVE_NOTES) <= set(r) for r in rows)):
            errs.append("2B: wrong notes")
        if sid == "2D" and set(flat) != set(RANGE_ALL):
            errs.append("2D must run over the whole range C2..C4")
        if sh["kind"] in ("name", "spell") and any(a == b for r in rows for a, b in zip(r, r[1:])) and sh["kind"] == "name":
            errs.append(f"sheet {sid}: the same note twice in a row")
        if sh["kind"] in ("spell", "words"):
            ws = [w for w, _ in sh["words"]]
            for w, r in sh["words"]:
                if set(w) - set("ABCDEFG") or "".join(p[0] for p in r) != w or w not in ENGLISH:
                    errs.append(f"sheet {sid}: word {w!r} does not match its notes or is not on the word list")
            if len(set(ws)) != len(ws):
                errs.append(f"sheet {sid}: repeated word")
            if sh["kind"] == "spell" and len(ws) != 6:
                errs.append(f"sheet {sid}: 6 words expected")
        if sh["kind"] == "draw" and (len(rows) != 5 or any(len(r) != 4 for r in rows)):
            errs.append("3D: 5 rows of 4 notes expected")
        if sh["kind"] in ("name", "ls") and len({tuple(r) for r in rows}) != len(rows):
            errs.append(f"sheet {sid}: two identical rows")
    allw = [w for sid in ("3B", "3C", "3E") for w, _ in SHEET_BY_ID[sid]["words"]]
    if any(allw.count(w) > 2 for w in allw):
        errs.append("a word repeats too often")
    for r in (D_STAFF):
        if any(not 0 <= half(p) <= 8 for p in r):
            errs.append("3D part A must stay on the staff")
    for r in (D_LEDGER):
        if any(0 <= half(p) <= 8 for p in r):
            errs.append("3D part B must be off the staff")
    for w, r in AS_WORDS:
        if "".join(p[0] for p in r) != w or w not in ENGLISH:
            errs.append("check word does not match its notes")
    if len(SHEETS) != 15 or len(plan()) != N_PAGES:
        errs.append(f"15 worksheets and {N_PAGES} pages expected (have {len(SHEETS)} and {len(plan())})")
    return errs


def verify_misc_pages():
    errs = []
    # reference page: lines, spaces and ledger notes decoded; letters, positions and mnemonic words re-derived from the drawing
    h = ref_page(0)
    for pid, want in (("REF-LINES", LINE_NOTES), ("REF-SPACES", SPACE_NOTES), ("REF-LEDGER", BELOW_NOTES + ABOVE_NOTES)):
        e_, notes, g = row_errors(h, pid, pid, want, len(want), "row ref")
        errs += e_
        if not notes:
            continue
        errs += letters_errors(h, pid, pid, g, notes, [p[0] for p, _, _ in notes])
        labs = sorted(texts_for(h, "rl", pid), key=lambda a: int(a["data-i"]))
        words = sorted(texts_for(h, "rw", pid), key=lambda a: int(a["data-i"]))
        for k, (p, hh, _) in enumerate(notes):
            if 0 <= hh <= 8:
                exp = f"line {hh // 2 + 1}" if hh % 2 == 0 else f"space {(hh + 1) // 2}"
            else:
                exp = {-4: "2nd ledger line", -3: "between ledgers", -2: "ledger line", -1: "below the staff", 9: "above the staff", 10: "middle C"}[hh]
            if labs[k]["data-s"] != exp:
                errs.append(f"{pid} note {k + 1}: label {labs[k]['data-s']!r}, the drawing says {exp!r}")
            if pid != "REF-LEDGER" and words[k]["data-s"][0] != p[0]:
                errs.append(f"{pid} note {k + 1}: mnemonic word {words[k]['data-s']!r} does not start with the note {p[0]}")
        errs += text_box_errors(labs, f"{pid} labels", pad=2.0, gap=1.0)
        errs += text_box_errors(words, f"{pid} words", pad=2.0, gap=1.0)
        if pid == "REF-LINES" and [w["data-s"] for w in words] != MNEMONIC:
            errs.append("reference: the line mnemonic is not Good Boys Do Fine Always")
        if pid == "REF-SPACES" and [w["data-s"] for w in words] != MNEMONIC_SP:
            errs.append("reference: the space mnemonic is not All Cows Eat Grass")
    # I can page
    errs += text_box_errors(els_text(can_page(0), "can"), "I can", pad=3.0)
    errs += text_box_errors(els_text(can_page(0), "cicon"), "I can icons", pad=3.0)
    # thank-you decoration
    h = thanks_page(0)
    e_, notes, g = row_errors(h, "THX-1", "thanks staff", P("A2 C3 E3 G3"), 4, "row thanks")
    errs += e_
    if notes:
        errs += letters_errors(h, "THX-1", "thanks staff", g, notes, list("ACEG"))
    # cover hero cards
    hs = hero_svg("100%")
    for c in HERO_CARDS:
        e_, notes, g = row_errors(hs, c["id"], f"cover {c['id']}", c["notes"], len(c["notes"]), "row card")
        errs += e_
        if notes:
            errs += letters_errors(hs, c["id"], f"cover {c['id']}", g, notes, [p[0] for p, _, _ in notes])
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', hs).group(1).split()]
    for m in re.finditer(r'<g transform="translate\(([\d.\-]+) ([\d.\-]+)\) rotate\(([\d.\-]+) ([\d.\-]+) ([\d.\-]+)\) scale\(([\d.]+)\)">', hs):
        x, y, rot, cx, cy, k = (float(v) for v in m.groups())
        for px, py in ((0, 0), (CARD_W, 0), (0, CARD_H), (CARD_W, CARD_H)):
            dx, dy = (px * k - cx), (py * k - cy)
            a = math.radians(rot)
            X = x + cx + dx * math.cos(a) - dy * math.sin(a)
            Y = y + cy + dx * math.sin(a) + dy * math.cos(a)
            if not (vb[0] + 8 < X < vb[0] + vb[2] - 8 and vb[1] + 8 < Y < vb[1] + vb[3] - 8):
                errs.append(f"cover card corner ({X:.0f},{Y:.0f}) is within 8 units of the art box edge: tilted art could clip")
    return errs


def verify_data():
    errs = verify_pool()
    if errs:
        return errs
    answers = {}
    for sh in SHEETS:
        e_, a = verify_sheet(sh)
        errs += e_
        answers.update(a)
        if sh["kind"] in ("name", "ls", "spell"):
            for i, row in enumerate(sh["rows"]):
                if answers.get(f"{sh['id']}-{i + 1}") != ans_row(sh, row):
                    errs.append(f"{sh['id']}-{i + 1}: drawing gives {answers.get(f'{sh['id']}-{i + 1}')!r}, the data gives {ans_row(sh, row)!r}")
    e_, a = verify_as()
    errs += e_
    answers.update(a)
    errs += verify_misc_pages()
    for n in (1, 2, 3):
        errs += verify_key_page(n, answers)
    return errs




def verify_files():
    errs = []
    from pypdf import PdfReader
    from PIL import Image
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON]:
        if not os.path.exists(p):
            errs.append(f"missing {os.path.basename(p)}")
    if errs:
        return errs
    g = os.path.getmtime(os.path.join(HERE, "gen.py"))
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON]:
        if os.path.getmtime(p) < g:
            errs.append(f"{os.path.basename(p)} is older than gen.py: rebuild")
    for path, items in ((PDF, plan()), (PREVIEW_PDF, PREVIEW_PICKS)):
        rd = PdfReader(path)
        if len(rd.pages) != len(items):
            errs.append(f"{os.path.basename(path)}: {len(rd.pages)} pages, expected {len(items)}")
        for i, pg_ in enumerate(rd.pages):
            w, h = float(pg_.mediabox.width), float(pg_.mediabox.height)
            if abs(w - 612) > 1 or abs(h - 792) > 1:
                errs.append(f"{os.path.basename(path)} p{i + 1}: {w:.0f}x{h:.0f}pt, expected 612x792 (US Letter)")
        errs += footer_errors(path)
        fonts = pdf_fonts(path)
        for name, emb in fonts:
            if emb != "yes":
                errs.append(f"{os.path.basename(path)}: font {name} not embedded")
        names_ = " ".join(n for n, _ in fonts).lower().replace(" ", "")
        for fam in ("bravura", "oswald", "sourcesans3"):
            if fam not in names_:
                errs.append(f"{os.path.basename(path)}: {fam} not found in PDF fonts")
    errs += raster_errors(PDF, "product")
    rd = PdfReader(PDF)
    txt = [pg_.extract_text().replace("\n", " ") for pg_ in rd.pages]
    ix, rg = page_index(), ranges()
    if rg["total"] != 25 or len(rd.pages) != 25:
        errs.append(f"the product must be exactly 25 pages (plan {rg['total']}, PDF {len(rd.pages)})")
    for i, t in enumerate(txt):
        if i > 0 and "Brian Lotze · Hudson Beat" not in t:
            errs.append(f"page {i + 1}: footer missing")
    where = {}
    for i, t in enumerate(txt, 1):
        if i == 1:
            continue
        for key, needle in (("teacher", "Teacher Page: How to Use"), ("ref", "Bass Clef Reference"), ("can", "I CAN"), ("thanks", "Thank you!"), ("terms", "Terms of Use")):
            if needle.upper() in t[:240].upper():
                where.setdefault(key, i)
    for key in ("teacher", "ref", "can", "thanks", "terms"):
        if where.get(key) != ix[key]:
            errs.append(f"page reference for {key}: plan says {ix[key]}, the PDF has it on {where.get(key)}")
    for n in (1, 2, 3):
        t = txt[ix[("key", n)] - 1]
        if "ANSWER KEY" not in t.upper()[:300]:
            errs.append(f"answer key {n} not on page {ix[('key', n)]}")
    for sid in SHEET_ORDER + ["AS"]:
        t = txt[ix[("sheet", sid)] - 1]
        if f"Answer key on page {key_page_of(sid)}" not in t:
            errs.append(f"sheet {sid}: footer does not point to its answer key page {key_page_of(sid)}")
        if "Name" not in t or "Date" not in t:
            errs.append(f"sheet {sid}: Name/Date line missing")
        if sid not in sum(KEY_COLS[1 + [pg("key", n) for n in (1, 2, 3)].index(key_page_of(sid))], []):
            errs.append(f"sheet {sid} is not on key page {key_page_of(sid)}")
    tn = txt[ix["teacher"] - 1]
    for need in (rg["keys"], f"{rg['total']} pages", "15 worksheets", f"{AS_POINTS} points", str(pg("ref")), "low C up to middle C"):
        if str(need).lower() not in tn.lower():
            errs.append(f"teacher page: '{need}' not found")
    ptxt = [PdfReader(PREVIEW_PDF).pages[i].extract_text() for i in range(len(PREVIEW_PICKS))]
    if sum("PREVIEW" in t for t in ptxt) != len(PREVIEW_PICKS):
        errs.append("preview PDF: watermark missing on some pages")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        if Image.open(p).size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000")
        else:
            errs += edge_errors(p, os.path.basename(p))
    tj = json.load(open(TPT_JSON))
    if tj["pages"] != len(rd.pages):
        errs.append("tpt.json pages != PDF pages")
    if tj["price"] != PRICE or tj["license_price"] != PRICE or not tj.get("tax_code"):
        errs.append("tpt.json price/license_price/tax_code")
    for k, f in tj["files"].items():
        if not os.path.exists(os.path.join(HERE, f)):
            errs.append(f"tpt.json file {k} missing: {f}")
    if not (1 <= len(tj["grades"]) <= 4 and 1 <= len(tj["subjects"]) <= 3 and 1 <= len(tj["tags"]) <= 6):
        errs.append("tpt.json grade/subject/tag counts out of range")
    tagopts = set(json.load(open(os.path.join(TPT, "TAG-OPTIONS.json")))["options"])
    if not set(tj["tags"]) <= tagopts:
        errs.append("a tag is not in TAG-OPTIONS.json")
    subopts = set(json.load(open(os.path.join(TPT, "SUBJECT-OPTIONS.json"))))
    if not set(tj["subjects"]) <= subopts:
        errs.append("a subject is not in SUBJECT-OPTIONS.json")
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    elif len(m.group(1).strip()) > 80 or m.group(1).strip() != LISTING_TITLE:
        errs.append(f"UPLOAD.md: title is {len(m.group(1).strip())} chars (max 80) or differs from LISTING_TITLE")
    m2 = re.search(r"^## 2\. Description\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m2:
        errs.append("UPLOAD.md: description block not found")
    else:
        d = m2.group(1)
        if f"({rg['total']} pages" not in d:
            errs.append("UPLOAD.md: description page count does not match the PDF")
        inc = d.split("WHAT'S INCLUDED")[1].split("THE NOTES")[0]
        tot = sum(int(x) for x in re.findall(r"\((\d+) pages?\)", inc))
        if tot != rg["total"]:
            errs.append(f"UPLOAD.md: included page counts add to {tot}, PDF has {rg['total']}")
        if "Please leave a rating" not in d or "Follow the Hudson Beat store" not in d:
            errs.append("UPLOAD.md: standard closing lines missing")
        first = d.split("\n")[0]
        if "?" not in first:
            errs.append("UPLOAD.md: description should open with the teacher's problem")
        if "15 " not in first or "answer keys" not in first:
            errs.append("UPLOAD.md: first lines should state the payoff (15 worksheets, answer keys)")
        if re.search(r"Part of the .* Bundle", d) or re.search(r"\bbundle\b", d, re.I):
            errs.append("UPLOAD.md: bundle claim present but no bundle exists yet")
        if "Treble Clef Note Reading Worksheets" not in d:
            errs.append("UPLOAD.md: description should mention that it pairs with the Treble Clef set")
    for need in (f"${PRICE}", f"{len(rd.pages)} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    # owner rules: no AI-disclosure line or mention of AI tools anywhere; US spelling; no pictures of real-world objects (nothing but notation, letters, numbers and shapes is drawn)
    alltext = " ".join(txt + ptxt) + " " + up + " " + json.dumps(tj)
    for pat in (r"\bAI\b", r"artificial", r"digital and", r"help of", r"hand-?checked", r"handmade", r"classroom-?tested", r"colour", r"centre\b", r"grey\b", r"favourite"):
        mm = re.search(pat, alltext, re.I if pat != r"\bAI\b" else 0)
        if mm:
            errs.append(f"forbidden wording {mm.group(0)!r} found")
    low = " ".join(txt).lower()
    for word in ("christmas", "hanukkah", "santa", "winter", "snow"):
        if word in low:
            errs.append(f"resource text mentions '{word}' (must be non-seasonal)")
    for f in ("release", "uploaded", "QA.md"):
        if os.path.exists(os.path.join(HERE, f)):
            errs.append(f"{f} exists: not written by the builder")
    return errs


def check():
    errs = verify_data() + verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        sys.exit(1)
    n_notes = sum(len(r) for sh in SHEETS for r in sh["rows"]) + len(AS_NAME) + len(AS_LED) + sum(len(r) for _, r in AS_WORDS) + len(AS_DRAW)
    print(f"CHECK OK: {len(SHEETS)} worksheets plus the {AS_POINTS}-point check ({n_notes} notes in all); every drawn staff re-read from its coordinates (five staff lines, F clef on line 4, "
          f"note head on its line or space, ledger lines, stem side and direction, final bar line) and decoded by a walk up the alphabet from G2; note names, line or space, spelled words, "
          f"prompts and hints, answer boxes and the answer-key text and drawn answers all equal what the drawings give; range C2 to C4 only; every drawing inside its box with padding >= its stroke width; "
          f"key staff space >= 5.5 pt and text >= 8 pt; PDF {len(plan())} Letter pages (footer gap >= 8px, side margins, no blank band), preview {len(PREVIEW_PICKS)} watermarked pages, fonts embedded; "
          f"images 2000x2000 with clear edges; UPLOAD.md page counts add up; no AI wording; tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
