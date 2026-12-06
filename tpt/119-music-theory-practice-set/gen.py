#!/usr/bin/env python3
"""Music Theory Practice Set (TpT 119): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify every note, accidental, key signature, time signature, answer, count, drawing, page, font and file

30 pages: cover, teacher page, 4 reference pages (intervals, the major scale, key signatures, time signatures), 16 worksheets in 4 sections
  Section 1 Intervals (treble staff, 2nd to octave, major / perfect / minor only)  1A Count the Interval, 1B Name the Interval, 1C Draw the Note Above, 1D Intervals Mixed Practice
  Section 2 Major Scales (C, G, D, F, B-flat, E-flat)                               2A Build the Major Scale, 2B Whole Steps and Half Steps, 2C The Missing Scale Degree, 2D Spell the Scale
  Section 3 Key Signatures (treble clef, up to 3 sharps or flats)                   3A Name the Major Key, 3B Draw the Key Signature, 3C Count the Sharps and Flats, 3D Key Signatures Mixed Practice
  Section 4 Time Signatures (2/4, 3/4, 4/4 and 6/8)                                 4A What the Numbers Mean, 4B Count the Beats, 4C Add the Time Signature, 4D Do the Bars Add Up?
then a mixed 10-point check, an "I can" page, 4 answer-key pages, thank-you and terms.

Everything is drawn in code (Bravura treble clef, note heads, accidentals, key and time signatures, staff lines, ledger lines, stems, beams and bar lines as SVG).
`--check` re-reads every drawn staff from its coordinates (clef, key signature glyphs on their lines and spaces, time signature digits, note heads, accidentals, dots, ledger lines,
stems, beams, bar lines) with its own walk up the musical alphabet from the bottom line E4, derives intervals (by letter distance and half steps), scales (W W H W W W H), key names
(by spelling every candidate major scale), beat counts and time signatures from what is drawn, and compares them with the data the page was built from and with every answer key.
No pictures of real-world objects: only notation, letters, numbers and geometric shapes.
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

SLUG = "music-theory-practice-set"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#5DB36B"            # this product's single accent (fresh green; 112 yellow, 113 teal, 115 amber, 116 coral, 117 violet)
TITLE = "Music Theory"
SUBTITLE = "Practice Set"
PRICE = "5.50"
LISTING_TITLE = "Music Theory Worksheets | Intervals, Scales, Key and Time Signatures | Gr 5-8"
TAGS = ["Worksheets", "Printables", "Activities", "Assessment", "Homework"]
GRADES = ["5th-grade", "6th-grade", "7th-grade", "8th-grade"]
SUBJECTS = ["Music"]
SEED = 119
N_PAGES = 30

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


# ---------------------------------------------------------------- pitches (treble clef; half = half-spaces above the bottom line E4: line 1 = 0, space 1 = 1, ... line 5 = 8)
LETTERS = "CDEFGAB"
PCS = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
ACCV = {"": 0, "#": 1, "b": -1, "n": 0}
SHARPS_T = ["F5", "C5", "G5", "D5", "A4", "E5", "B4"]        # order of sharps on the treble staff: F C G D A E B
FLATS_T = ["B4", "E5", "A4", "D5", "G4", "C5", "F4"]         # order of flats on the treble staff: B E A D G C F
CLEF_CP, WH, HH, QH = 0xE050, 0xE0A2, 0xE0A3, 0xE0A4
SHARP, FLAT, NAT, DOT, TSD = 0xE262, 0xE260, 0xE261, 0xE1E7, 0xE080
ACC_CP = {"#": SHARP, "b": FLAT, "n": NAT}
CP_ACC = {v: k for k, v in ACC_CP.items()}
HEAD_CP = {"w": WH, "h": HH, "q": QH, "e": QH}
DURV = {"w": Fr(4), "h": Fr(2), "q": Fr(1), "e": Fr(1, 2)}
CLEF_Y = -1.0                   # the G clef is drawn with its origin on line 2 (G4)
STAFF_E4 = "E4"


def dia(p):
    return int(p[1:]) * 7 + LETTERS.index(p[0])


def half(p):
    return dia(p) - dia(STAFF_E4)


def midi(p, acc=""):
    return 12 * (int(p[1:]) + 1) + PCS[p[0]] + ACCV[acc]


def walk_pitch(h):
    """Name of the note h half-spaces above the bottom line (E4), found by stepping up or down the musical alphabet one line or space at a time."""
    seq = "ABCDEFG"
    i, octv, n = seq.index("E"), 4, h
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


def stem_up(h):
    return h < 4              # on or above the middle line (B4 = half 4): stem down; below it: up


def ledger_halves(h):
    if h <= -2:
        return list(range(-2, h - 1, -2))
    if h >= 10:
        return list(range(10, h + 1, 2))
    return []


def say(p, acc):
    return p[0] + {"": "", "#": "#", "b": "b", "n": ""}[acc]


class Nt:
    """One note: pitch (letter + octave), accidental written before it, duration (w h q e), dotted, beam group id (eighths only)."""
    def __init__(s, p, acc="", dur="q", dot=False, bm=0, hl=False):
        s.p, s.acc, s.dur, s.dot, s.bm, s.hl = p, acc, dur, dot, bm, hl

    def beats(s):
        return DURV[s.dur] * (Fr(3, 2) if s.dot else 1)

    def sig(s):
        return (s.p, s.acc, s.beats())


class Slot:
    """An empty place for a note the student draws (box=True: a dashed box is drawn round it; reserve: leave room for an accidental)."""
    def __init__(s, box=False, reserve=True):
        s.box, s.reserve = box, reserve


BAR = "|"


# ---------------------------------------------------------------- drawing (units = staff spaces; y down; the bottom staff line is y = 0, the top line y = -4)
SW, STEM_W, STEM_LEN, STEM_Y, LED_W, LED_EXT, BEAM_T = 0.16, 0.13, 3.5, 0.168, 0.20, 0.4, 0.5
HEAD_W = gbox(QH)[4]
ADV = {"#": gbox(SHARP)[4], "b": gbox(FLAT)[4], "n": gbox(NAT)[4]}
TS_W = gbox(TSD + 4)[4]
BOX_Y0, BOX_Y1 = -5.2, 1.0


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

    def rect(self, x, y, w, h, cls="tk", extra=""):
        self.p.append(f'<rect class="{cls}" x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" fill="#000" {extra}/>')
        self.ext(x, y, x + w, y + h)
        self.maxw = max(self.maxw, min(w, h))

    def glyph(self, cp, x, y, cls, extra=""):
        x0, y0, x1, y1, _ = gbox(cp)
        self.p.append(f'<text class="{cls}" data-cp="{cp:X}" x="{x:.3f}" y="{y:.3f}" font-family="Bravura" font-size="4" fill="#000" {extra}>&#x{cp:X};</text>')
        self.ext(x + x0, y - y1, x + x1, y - y0)


def base_w(it):
    if it is BAR:
        return 1.0
    if isinstance(it, Slot):
        return 3.4
    return {"w": 3.6, "h": 3.0, "q": 2.4, "e": 2.0}[it.dur] + (0.7 if it.dot else 0)


def acc_extra(it):
    if it is BAR:
        return 0.0
    if isinstance(it, Slot):
        return 1.2 if it.reserve else 0.0
    return 1.2 if it.acc else 0.0


KEY_STEP = 0.18


def build_row(items, W, key=0, ts=None, final=True, maxscale=1.9, minw=0.0):
    """One treble staff about W staff spaces wide: G clef, a key signature (key > 0 sharps, key < 0 flats), a time signature (ts = '4/4'; ts = '?' draws a dashed box for the student)
    and the items (Nt, Slot, BAR) spread over the rest. Returns the Fig; f.cent = [(kind, centre x)] per item, f.W = the staff length actually drawn."""
    f = Fig()
    cx0, cy0, cx1, cy1, cadv = gbox(CLEF_CP)
    f.glyph(CLEF_CP, 0.4 - cx0, CLEF_Y, "cf")
    x = 0.4 + cx1 + 0.55
    f.ksx = []
    for k in range(abs(key)):
        p = (SHARPS_T if key > 0 else FLATS_T)[k]
        cp = SHARP if key > 0 else FLAT
        f.glyph(cp, x, -half(p) / 2, "ks")
        f.ksx.append(x + gbox(cp)[4] / 2)
        x += gbox(cp)[4] + KEY_STEP
    if key:
        x += 0.5 - KEY_STEP
    if ts == "?":
        f.p.append(f'<rect class="tsbox" x="{x:.3f}" y="-3.9" width="2.2" height="3.8" rx="0.3" fill="none" stroke="#000" stroke-width="0.14" stroke-dasharray="0.45 0.3"/>')
        f.ext(x - 0.07, -3.97, x + 2.27, 0.07)
        f.maxw = max(f.maxw, 0.14)
        x += 2.2 + 0.7
    elif ts:
        for part, y in ((ts.split("/")[0], -3.0), (ts.split("/")[1], -1.0)):
            f.glyph(TSD + int(part), x, y, "ts")
        x += TS_W + 0.7
    start = x
    n_acc = sum(acc_extra(i) for i in items)
    sum_base = sum(base_w(i) for i in items)
    avail = W - start - (1.7 if final else 0.6) - n_acc
    scale = min(maxscale, avail / sum_base) if items else 1.0
    f.scale = scale
    f.cent = []
    pend = {}
    notes_xy = []
    for it in items:
        sx = x
        inner = base_w(it) * scale
        sw = inner + acc_extra(it)
        if it is BAR:
            bx = sx + inner / 2
            f.line(bx, -4, bx, 0, SW, "mb")
            f.cent.append(("b", bx))
        elif isinstance(it, Slot):
            cx = sx + acc_extra(it) + inner / 2
            f.cent.append(("s", cx))
            if it.box:
                f.p.append(f'<rect class="gp" x="{cx - 1.5:.3f}" y="{BOX_Y0}" width="3.0" height="{BOX_Y1 - BOX_Y0:.3f}" rx="0.3" fill="none" stroke="#000" stroke-width="0.14" stroke-dasharray="0.45 0.3"/>')
                f.ext(cx - 1.57, BOX_Y0 - 0.07, cx + 1.57, BOX_Y1 + 0.07)
                f.maxw = max(f.maxw, 0.14)
        else:
            h = half(it.p)
            hy = -h / 2
            hw = gbox(HEAD_CP[it.dur])[4]
            hx = sx + acc_extra(it) + (inner - hw - (0.5 if it.dot else 0)) / 2
            for lh in ledger_halves(h):
                f.line(hx - LED_EXT, -lh / 2, hx + hw + LED_EXT, -lh / 2, LED_W, "ld")
            if it.acc:
                f.glyph(ACC_CP[it.acc], hx - 0.18 - ADV[it.acc], hy, "ac")
            if getattr(it, "hl", False):
                f.p.insert(0, f'<rect class="hl" x="{hx - 0.5:.3f}" y="{hy - 0.9:.3f}" width="{hw + 1.0:.3f}" height="1.8" rx="0.3" fill="{ACCENT}" fill-opacity="0.5"/>')
                f.ext(hx - 0.5, hy - 0.9, hx + hw + 0.5, hy + 0.9)
            f.glyph(HEAD_CP[it.dur], hx, hy, "nh")
            if it.dot:
                f.glyph(DOT, hx + hw + 0.3, hy if h % 2 else hy - 0.5, "dt")
            f.cent.append(("n", hx + hw / 2))
            notes_xy.append((it, hx, hy, h, hw))
        x += sw
    end = x
    # stems and beams
    groups = {}
    for it, hx, hy, h, hw in notes_xy:
        if it.dur == "w":
            continue
        up = stem_up(h)
        if it.bm:
            groups.setdefault(it.bm, []).append((it, hx, hy, h, hw, up))
            continue
        sx_ = hx + hw - STEM_W / 2 if up else hx + STEM_W / 2
        f.line(sx_, hy + (-STEM_Y if up else STEM_Y), sx_, hy + (-STEM_LEN if up else STEM_LEN), STEM_W, "sm", f'data-dir="{"up" if up else "down"}"')
    for gid, g in groups.items():
        assert len({m[5] for m in g}) == 1 and len(g) >= 2, "a beamed group must have one stem direction and 2+ notes"
        up = g[0][5]
        yend = min(m[2] for m in g) - STEM_LEN if up else max(m[2] for m in g) + STEM_LEN
        xs = []
        for it, hx, hy, h, hw, _ in g:
            sx_ = hx + hw - STEM_W / 2 if up else hx + STEM_W / 2
            f.line(sx_, hy + (-STEM_Y if up else STEM_Y), sx_, yend, STEM_W, "sm", f'data-dir="{"up" if up else "down"}"')
            xs.append(sx_)
        f.rect(xs[0] - STEM_W / 2, yend if up else yend - BEAM_T, xs[-1] - xs[0] + STEM_W, BEAM_T, "bm", f'data-up="{int(up)}"')
    if final:
        xe = end + 0.4
        f.line(xe, -4, xe, 0, SW, "bl")
        f.rect(xe + 0.55, -4, 0.5, 4, "tk")
        Wd = xe + 1.05
    else:
        Wd = end + 0.3
    Wd = max(Wd, minw, max([c + 1.9 for k, c in f.cent if k == "s" and any(isinstance(i, Slot) and i.box for i in items)] or [0]))
    f.W, f.start = Wd, start
    for i in range(5):
        f.p.insert(i, f'<line class="sl" x1="0.000" y1="{-i:.3f}" x2="{Wd:.3f}" y2="{-i:.3f}" stroke="#000" stroke-width="{SW}"/>')
    f.ext(-SW / 2, -4 - SW / 2, Wd + SW / 2, SW / 2)
    f.maxw = max(f.maxw, SW)
    f.final = final
    f.items = items
    f.nslots = sum(isinstance(i, Slot) for i in items)
    return f


def put(f, pid, xl, ys, s, zone, kind="row", extra=""):
    """Draw fig f with its left ink edge at xl and its bottom staff line at y = ys, at s pt per staff space. Returns (svg, tx, ty)."""
    bx0, by0, bx1, by1 = f.bb
    tx, ty = xl - s * bx0, ys
    bb = (tx + s * bx0, ty + s * by0, tx + s * bx1, ty + s * by1)
    zx, zy, zw, zh = zone
    sl = ",".join(f"{c:.3f}" for k, c in f.cent if k == "s")
    g = (f'<g class="sy {kind}" data-pid="{pid}" data-bb="{",".join(f"{v:.2f}" for v in bb)}" data-zone="{zx:.2f},{zy:.2f},{zw:.2f},{zh:.2f}" '
         f'data-sw="{f.maxw * s:.2f}" data-s="{s:.4f}" data-tx="{tx:.3f}" data-ty="{ty:.3f}" data-final="{int(f.final)}" data-slots="{sl}" data-scale="{f.scale:.3f}" '
         f'transform="translate({tx:.2f} {ty:.2f}) scale({s:.4f})" {extra}>{"".join(f.p)}</g>')
    return g, tx, ty


def ink_up(f):
    return -f.bb[1]


def ink_down(f):
    return f.bb[3]


def centers(f, s, tx, kinds="ns"):
    """Page x of each note / slot centre (pt)."""
    return [tx + s * c for k, c in f.cent if k in kinds]


def bar_edges(f, s, tx):
    """Page x of the left edge, each middle bar line and the right end of the notes: (list of (x0, x1) per bar)."""
    bars = [c for k, c in f.cent if k == "b"]
    xs = [f.start] + bars + [f.W - (1.5 if f.final else 0.4)]
    return [(tx + s * a, tx + s * b) for a, b in zip(xs, xs[1:])]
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
.doc.s p, .doc.s li { font-size: 10.1pt; line-height: 1.28; margin: 0 0 3pt; }
.doc.s h2 { font-size: 12.5pt; margin: 8pt 0 3pt; }
.doc.s table { font-size: 9.8pt; }
.doc.s td, .doc.s th { padding: 2pt 5pt; }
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




# ---------------------------------------------------------------- music theory (used to build the worksheets; --check re-derives everything again from the drawing)
IV_SEMIS = {(2, "minor"): 1, (2, "major"): 2, (3, "minor"): 3, (3, "major"): 4, (4, "perfect"): 5, (5, "perfect"): 7,
            (6, "minor"): 8, (6, "major"): 9, (7, "minor"): 10, (7, "major"): 11, (8, "perfect"): 12}
IV_BY_SEMIS = {(n, sm): q for (n, q), sm in IV_SEMIS.items()}
ORD = {2: "2nd", 3: "3rd", 4: "4th", 5: "5th", 6: "6th", 7: "7th", 8: "octave"}
MAJ_STEPS = [2, 2, 1, 2, 2, 2, 1]
MAJ_SEMIS = [0, 2, 4, 5, 7, 9, 11, 12]


def iv_text(num, qual):
    return f"{qual} {ORD[num]}"


def upper_note(lower, lacc, num, qual):
    """The note a major / minor / perfect interval above (letter by counting, accidental by trying the three possibilities for the half steps needed)."""
    d = dia(lower) + num - 1
    p = LETTERS[d % 7] + str(d // 7)
    for acc in ("", "#", "b"):
        if midi(p, acc) - midi(lower, lacc) == IV_SEMIS[(num, qual)]:
            return p, acc
    raise ValueError(f"no {qual} {num} above {lower}{lacc}")


def scale_of(tp, tacc):
    """The eight notes (pitch, accidental) of the major scale from tonic tp+tacc: one letter per degree, accidentals fitted to W W H W W W H."""
    out, m = [], midi(tp, tacc)
    for k in range(8):
        d = dia(tp) + k
        p = LETTERS[d % 7] + str(d // 7)
        diff = m + MAJ_SEMIS[k] - midi(p, "")
        out.append((p, {0: "", 1: "#", -1: "b"}[diff]))
    return out


KEYS = [("C", ""), ("G", ""), ("D", ""), ("A", ""), ("F", ""), ("B", "b"), ("E", "b")]       # the seven keys of the worksheets: up to 3 sharps or flats
KEYN = {("C", ""): 0, ("G", ""): 1, ("D", ""): 2, ("A", ""): 3, ("F", ""): -1, ("B", "b"): -2, ("E", "b"): -3}


def kname(t):
    return f"{t[0]}{'-flat' if t[1] == 'b' else '-sharp' if t[1] == '#' else ''} major"


def kshort(t):
    return t[0] + t[1]


def parse_kname(s):
    s = s.strip()
    assert s.endswith(" major"), s
    s = s[:-6]
    return (s[0], "b" if s.endswith("-flat") else "#" if s.endswith("-sharp") else "")


def sig_pitches(n):
    return [(p, "#") for p in SHARPS_T[:n]] if n > 0 else [(p, "b") for p in FLATS_T[:-n]]


def top_n(ts):
    return int(ts.split("/")[0])


def den_n(ts):
    return int(ts.split("/")[1])


def counts_of(note, ts):
    """How many counts a note lasts in this time signature (the bottom number's note gets one count)."""
    return note.beats() * den_n(ts) / 4


def unit_word(ts):
    return {4: "quarter", 8: "eighth"}[den_n(ts)]


def bar_counts(notes, ts):
    return sum((counts_of(n, ts) for n in notes), Fr(0))


# ---------------------------------------------------------------- rhythm bars: tokens w, dh, h, q, dq, ee, eee
RND = random.Random(SEED)
DOWN_P = ["B4", "C5", "D5", "E5"]
UP_P = ["E4", "F4", "G4", "A4"]
_bm = [0]


def mkbar(toks, side, tag):
    rnd = random.Random(SEED * 17 + sum(map(ord, tag)))
    pool = DOWN_P if side == "d" else UP_P
    out, prev = [], None

    def pick():
        nonlocal prev
        p = rnd.choice([x for x in pool if x != prev])
        prev = p
        return p
    for t in toks.split():
        if t in ("w", "h", "q"):
            out.append(Nt(pick(), "", t))
        elif t == "dh":
            out.append(Nt(pick(), "", "h", True))
        elif t == "dq":
            out.append(Nt(pick(), "", "q", True))
        elif t in ("ee", "eee"):
            _bm[0] += 1
            for _ in range(len(t)):
                out.append(Nt(pick(), "", "e", False, _bm[0]))
        else:
            raise ValueError(t)
    return out


def rhythm_items(bars_tokens, tag, sides="dudud"):
    """Items for a row from bar token strings, alternating the stem side from bar to bar."""
    items, bars = [], []
    for i, tk in enumerate(bars_tokens):
        b = mkbar(tk, sides[i % len(sides)], f"{tag}{i}")
        bars.append(b)
        if i:
            items.append(BAR)
        items += b
    return items, bars


def onset_counts(bar, ts):
    pos, out = Fr(0), []
    for n in bar:
        out.append(int(pos * den_n(ts) / 4) + 1)
        pos += n.beats()
    return out


# ---------------------------------------------------------------- independent decoding of a drawn row (nothing here uses the data the page was built from)
def decode_row(g, inner):
    """Read one drawn staff back from its coordinates. Returns (info, errors); info = dict(key [(pitch, acc)], ts 'n/d' | '?' | None, items [('n', pitch, acc, beats) | ('|',)],
    notes [(pitch, acc, beats, head x, half-step)], groups [[note index...]], slots [x]) ."""
    errs = []
    sls = sorted((float(a["y1"]) for a in els(inner, "line", "sl")), reverse=True)
    if len(sls) != 5 or any(abs(sls[k] - (sls[0] - k)) > 0.01 for k in range(5)):
        return None, ["staff must be five lines exactly one space apart"]
    yb = sls[0]
    if len({(float(a["x1"]), float(a["x2"])) for a in els(inner, "line", "sl")}) != 1:
        errs.append("the five staff lines do not have the same length")
    clefs = els(inner, "text", "cf")
    if len(clefs) != 1 or clefs[0]["data-cp"] != f"{CLEF_CP:X}" or abs(float(clefs[0]["y"]) - (yb + CLEF_Y)) > 0.01:
        errs.append("the treble clef must be the G clef (U+E050) with its origin on line 2 (G4)")
    # key signature
    ks = sorted(els(inner, "text", "ks"), key=lambda a: float(a["x"]))
    key = []
    for a in ks:
        hv = (yb - float(a["y"])) / 0.5
        if abs(hv - round(hv)) > 0.03:
            errs.append("a key signature accidental is not centred on a line or space")
        key.append((walk_pitch(round(hv)), CP_ACC[int(a["data-cp"], 16)]))
    if len({k[1] for k in key}) > 1:
        errs.append("a key signature mixes sharps and flats")
    for a, b in zip(ks, ks[1:]):
        step = ADV[CP_ACC[int(a["data-cp"], 16)]] + KEY_STEP
        if abs(float(b["x"]) - float(a["x"]) - step) > 0.02:
            errs.append("key signature accidentals are not evenly spaced")
    # time signature
    tsd = els(inner, "text", "ts")
    tsbox = els(inner, "rect", "tsbox")
    ts = None
    if tsbox:
        ts = "?"
    elif tsd:
        top_ = [a for a in tsd if abs(float(a["y"]) - (yb - 3.0)) < 0.01]
        bot_ = [a for a in tsd if abs(float(a["y"]) - (yb - 1.0)) < 0.01]
        if len(top_) != 1 or len(bot_) != 1 or len(tsd) != 2 or abs(float(top_[0]["x"]) - float(bot_[0]["x"])) > 0.01:
            errs.append("time signature digits are not one over the other on the middle of the staff")
        else:
            ts = f"{int(top_[0]['data-cp'], 16) - TSD}/{int(bot_[0]['data-cp'], 16) - TSD}"
    # note heads and everything that belongs to them
    heads = sorted(els(inner, "text", "nh"), key=lambda a: float(a["x"]))
    stems, leds, accs, dots = els(inner, "line", "sm"), els(inner, "line", "ld"), els(inner, "text", "ac"), els(inner, "text", "dt")
    beams = els(inner, "rect", "bm")
    used_stems, used_leds, used_acc, used_dots = set(), set(), set(), set()
    notes, head_stem = [], {}
    for k, hd in enumerate(heads):
        hx, hy, cp = float(hd["x"]), float(hd["y"]), int(hd["data-cp"], 16)
        if cp not in (WH, HH, QH):
            errs.append("a note head is not a whole, half or filled head")
        hw = gbox(cp)[4]
        hv = (yb - hy) / 0.5
        h = round(hv)
        if abs(hv - h) > 0.03:
            errs.append(f"a note head is not centred on a line or space (half-step {hv:.2f})")
        pitch = walk_pitch(h)
        want = [yb - lh / 2 for lh in (list(range(-2, h - 1, -2)) if h <= -2 else list(range(10, h + 1, 2)) if h >= 10 else [])]    # ledger lines between the staff and the head
        for wy in want:
            hit = [i for i, a in enumerate(leds) if abs(float(a["y1"]) - wy) < 0.01 and float(a["x1"]) <= hx - 0.3 and float(a["x2"]) >= hx + hw + 0.3]
            if not hit:
                errs.append(f"{pitch}: ledger line missing at y {wy - yb:.1f}")
            used_leds.update(hit)
        # accidental: same height as the head, just to its left
        mine = [i for i, a in enumerate(accs) if abs(float(a["y"]) - hy) < 0.01 and abs(hx - (float(a["x"]) + ADV[CP_ACC[int(a["data-cp"], 16)]]) - 0.18) < 0.02]
        if len(mine) > 1:
            errs.append(f"{pitch}: more than one accidental")
        acc = ""
        if mine:
            used_acc.add(mine[0])
            acc = CP_ACC[int(accs[mine[0]]["data-cp"], 16)]
        # augmentation dot: right of the head, in the space above a line note, in the same space for a space note
        dmine = [i for i, a in enumerate(dots) if abs(float(a["x"]) - (hx + hw + 0.3)) < 0.02 and abs(float(a["y"]) - (hy if h % 2 else hy - 0.5)) < 0.01]
        dotted = bool(dmine)
        used_dots.update(dmine)
        # stem
        up_x, dn_x = hx + hw - STEM_W / 2, hx + STEM_W / 2
        smine = [i for i, a in enumerate(stems) if abs(float(a["x1"]) - up_x) < 0.01 or abs(float(a["x1"]) - dn_x) < 0.01]
        if cp == WH:
            if smine:
                errs.append(f"{pitch}: a whole note has a stem")
        elif len(smine) != 1:
            errs.append(f"{pitch}: {len(smine)} stems")
        else:
            a = stems[smine[0]]
            used_stems.add(smine[0])
            y1, y2 = float(a["y1"]), float(a["y2"])
            goes_up = y2 < y1
            if goes_up != (abs(float(a["x1"]) - up_x) < 0.01):
                errs.append(f"{pitch}: stem is on the wrong side of the head for its direction")
            if goes_up != (h < 4):          # stems down on or above the middle line (B4 = half-step 4), up below it
                errs.append(f"{pitch}: stem points {'up' if goes_up else 'down'} but should point {'up' if h < 4 else 'down'}")
            if abs(y1 - (hy + (-STEM_Y if goes_up else STEM_Y))) > 0.01 or abs(float(a["stroke-width"]) - STEM_W) > 0.001:
                errs.append(f"{pitch}: stem not attached to the head")
            head_stem[k] = (float(a["x1"]), y1, y2, goes_up)
        notes.append(dict(p=pitch, acc=acc, cp=cp, dot=dotted, h=h, hx=hx, hy=hy, hw=hw))
    if len(used_stems) != len(stems):
        errs.append("a stem belongs to no note head")
    if len(used_leds) != len(leds):
        errs.append("a ledger line belongs to no note")
    if len(used_acc) != len(accs):
        errs.append("an accidental belongs to no note")
    if len(used_dots) != len(dots):
        errs.append("a dot belongs to no note")
    # beams
    grp, in_beam = [], {}
    for bm in beams:
        bx, by, bw, bh = (float(bm[k]) for k in ("x", "y", "width", "height"))
        up = bm["data-up"] == "1"
        idx = [k for k, (sx, y1, y2, gu) in head_stem.items() if bx + STEM_W / 2 - 0.01 <= sx <= bx + bw - STEM_W / 2 + 0.01]
        idx.sort()
        if abs(bh - BEAM_T) > 0.001:
            errs.append("a beam is not 0.5 staff spaces thick")
        if len(idx) < 2 or idx != list(range(idx[0], idx[0] + len(idx))):
            errs.append("a beam must join two or more neighbouring notes")
            continue
        for k in idx:
            sx, y1, y2, gu = head_stem[k]
            yend = by if up else by + bh
            if gu != up or abs(y2 - yend) > 0.01 or notes[k]["cp"] != QH:
                errs.append(f"{notes[k]['p']}: beamed stem does not end on the beam, points the wrong way or the head is not a filled head")
            if k in in_beam:
                errs.append("a note is in two beams")
            in_beam[k] = len(grp)
        if abs(head_stem[idx[0]][0] - STEM_W / 2 - bx) > 0.01 or abs(head_stem[idx[-1]][0] + STEM_W / 2 - (bx + bw)) > 0.01:
            errs.append("a beam does not run from the first stem to the last stem")
        grp.append(idx)
    out_notes = []
    for k, n in enumerate(notes):
        cp = n["cp"]
        if k in in_beam:
            dur = "e"
        else:
            dur = {WH: "w", HH: "h", QH: "q"}[cp]
            if k in head_stem and not (abs(abs(head_stem[k][2] - head_stem[k][1]) - (STEM_LEN - STEM_Y)) < 0.01):
                errs.append(f"{n['p']}: stem has the wrong length")
        beats = DURV[dur] * (Fr(3, 2) if n["dot"] else 1)
        out_notes.append((n["p"], n["acc"], beats, n["hx"], n["h"]))
    # bar lines and the final bar line
    mbs = sorted(float(a["x1"]) for a in els(inner, "line", "mb"))
    items = []
    seq = [(float(n[3]), ("n", n[0], n[1], n[2])) for n in out_notes] + [(x, ("|",)) for x in mbs]
    for _, it in sorted(seq, key=lambda t: t[0]):
        items.append(it)
    bl, tk = els(inner, "line", "bl"), els(inner, "rect", "tk")
    fin = g["data-final"] == "1"
    if fin and (len(bl) != 1 or len(tk) != 1 or not float(bl[0]["x1"]) < float(tk[0]["x"])):
        errs.append("needs a final bar line (thin + thick)")
    if not fin and (bl or tk):
        errs.append("unexpected final bar line")
    # spacing: head left edge at least 0.3 from whatever is before it
    prev = -1e9
    for k, n in enumerate(sorted(notes, key=lambda t: t["hx"])):
        left = n["hx"]
        for a in accs:
            ax = float(a["x"])
            if abs(float(a["y"]) - n["hy"]) < 0.01 and n["hx"] - 2.5 < ax < n["hx"]:
                left = min(left, ax)
        if left - prev < 0.3:
            errs.append(f"{n['p']}: crowds the note before it")
        prev = n["hx"] + n["hw"] + (0.8 if n["dot"] else 0)
    slots = [float(v) for v in g["data-slots"].split(",") if v]
    return dict(key=key, ts=ts, items=items, notes=out_notes, groups=grp, slots=slots, yb=yb, hw=[n['hw'] for n in sorted(notes, key=lambda t: t['hx'])]), errs


# ---------------------------------------------------------------- the worksheets: all data. Every answer is computed from it and re-read from the drawing by --check.
def ivd(lower, lacc, num, qual):
    up, uacc = upper_note(lower, lacc, num, qual)
    return dict(lo=lower, la=lacc, num=num, q=qual, up=up, ua=uacc)


def iv_pair_items(d):
    return [Nt(d["lo"], d["la"], "w"), Nt(d["up"], d["ua"], "w")]


def ivn(lower, num):
    """Natural-note pair for the counting sheet: the upper note is just the letter num - 1 steps up (no accidentals)."""
    d = dia(lower) + num - 1
    return dict(lo=lower, la="", num=num, q=None, up=LETTERS[d % 7] + str(d // 7), ua="")


IV_1A = [ivn(p, n) for p, n in (("E4", 3), ("F4", 5), ("D4", 2), ("G4", 8), ("A4", 6), ("E4", 7), ("C4", 4), ("B4", 3), ("D4", 5), ("G4", 2), ("C4", 6), ("F4", 4))]
IV_1B = [ivd(*a) for a in (("C4", "", 3, "major"), ("E4", "", 3, "minor"), ("D4", "", 5, "perfect"), ("G4", "", 2, "major"), ("A4", "", 2, "minor"), ("C4", "", 6, "major"),
                           ("D4", "", 6, "minor"), ("F4", "", 7, "major"), ("G4", "", 7, "minor"), ("B4", "b", 3, "major"), ("F4", "#", 5, "perfect"), ("E4", "", 4, "perfect"))]
IV_1C = [ivd(*a) for a in (("C4", "", 5, "perfect"), ("D4", "", 3, "minor"), ("E4", "", 6, "minor"), ("F4", "", 3, "major"), ("G4", "", 7, "major"), ("A4", "", 2, "minor"),
                           ("D4", "", 8, "perfect"), ("B4", "", 4, "perfect"), ("F4", "#", 3, "minor"), ("B4", "b", 2, "major"))]
IV_1D_A = [ivd(*a) for a in (("G4", "", 3, "major"), ("D4", "", 7, "minor"), ("A4", "", 5, "perfect"), ("F4", "", 6, "minor"))]
IV_1D_B = [ivd(*a) for a in (("C4", "", 7, "major"), ("G4", "", 4, "perfect"), ("E4", "", 2, "major"), ("A4", "", 6, "major"))]
IV_AS = [ivd("E4", "", 4, "perfect"), ivd("A4", "", 3, "minor"), ivd("D4", "", 5, "perfect")]      # check: number, name, draw above

# scales: (tonic pitch, accidental); tonic notes C4 G4 D4 F4 Bb4 Eb4
SCALES = [("C4", ""), ("G4", ""), ("D4", ""), ("F4", ""), ("B4", "b"), ("E4", "b")]
SC = {t: scale_of(*t) for t in SCALES}
SC_NAME = {t: kname((t[0][0], t[1])) for t in SCALES}


def scale_items(t, down=False, drop=None, slots=False, hl=False):
    ns = [Nt(p, a, "w") for p, a in SC[t]]
    if down:
        ns = ns[::-1]
    if drop is not None and not hl:
        ns[drop] = Slot(box=True)
    if drop is not None and hl:
        ns[drop].hl = True
    if slots:
        ns = [ns[0]] + [Slot(box=False) for _ in ns[1:]]
    return ns


STEP_GROUPS = [[("C4", ""), ("D4", ""), ("E4", ""), ("F4", ""), ("G4", "")],
               [("E4", ""), ("F4", ""), ("G4", ""), ("A4", ""), ("B4", "")],
               [("F4", ""), ("G4", ""), ("A4", ""), ("B4", "b"), ("C5", "")],
               [("B4", ""), ("C5", ""), ("D5", ""), ("E5", ""), ("F5", "#")],
               [("G4", ""), ("F4", ""), ("E4", ""), ("D4", ""), ("C4", "")],
               list(SC[("F4", "")])]
GAP_DEG = {("C4", ""): 6, ("G4", ""): 7, ("D4", ""): 3, ("F4", ""): 4, ("B4", "b"): 2, ("E4", "b"): 5}      # missing scale degree per scale (1 = tonic)
SPELL_ROWS = [(("G4", ""), False), (("F4", ""), True), (("D4", ""), False), (("B4", "b"), False), (("E4", "b"), True), (("C4", ""), True)]

# key signatures
KS_3A = [("G", ""), ("B", "b"), ("D", ""), ("F", ""), ("A", ""), ("E", "b"), ("C", ""), ("A", ""), ("E", "b"), ("B", "b")]
KS_3B = [("D", ""), ("F", ""), ("E", "b"), ("A", ""), ("B", "b"), ("G", ""), ("C", ""), ("E", "b"), ("D", ""), ("F", "")]
KS_3C = [("G", ""), ("F", ""), ("D", ""), ("B", "b"), ("A", ""), ("E", "b"), ("B", "b"), ("D", ""), ("F", ""), ("A", "")]
KS_3D_A = [("A", ""), ("F", ""), ("E", "b"), ("D", "")]
KS_3D_B = [("G", ""), ("B", "b"), ("A", ""), ("F", "")]
KS_AS = [("B", "b"), ("A", "")]                                                     # check: name, draw

# time signatures
TS_4A = ["2/4", "6/8", "4/4", "3/4", "6/8", "2/4", "3/4", "4/4"]
BARS_4B = [("2/4", ["q q", "h", "q q"]), ("3/4", ["q q q", "h q", "dh"]), ("4/4", ["q q q q", "h q q", "dh q"]),
           ("4/4", ["w", "q q h", "h h"]), ("6/8", ["dq dq", "eee dq", "eee eee"]), ("6/8", ["dq eee", "dh", "eee eee"])]
BARS_4C = [("4/4", ["q q h", "h q q"]), ("2/4", ["q q", "h"]), ("6/8", ["dq dq", "eee eee"]), ("3/4", ["q h", "q q q"]), ("6/8", ["eee dq", "dq eee"]), ("4/4", ["w", "q q q q"])]
BARS_4D = [("2/4", ["q q", "q", "h q"]), ("3/4", ["q q q", "h", "h h"]), ("4/4", ["h q q", "q q q", "w q"]),
           ("4/4", ["q h q", "dh", "h h"]), ("6/8", ["dq dq", "eee", "dq dq dq"]), ("6/8", ["eee dq", "dq", "dh"])]
TS_AS_NUM = "6/8"                                                                   # check: what the numbers mean
BARS_AS_ADD = ("3/4", ["q q q", "h q"])
BARS_AS_SUM = ("3/4", ["q q"])
TS_LIST = ["2/4", "3/4", "4/4", "6/8"]


def mk_ts_rows(spec, tag, pitch_sides="dudud"):
    rows = []
    for i, (ts, toks) in enumerate(spec):
        items, bars = rhythm_items(toks, f"{tag}{i}", pitch_sides)
        rows.append(dict(ts=ts, toks=toks, items=items, bars=bars))
    return rows


R4B, R4C, R4D = mk_ts_rows(BARS_4B, "b"), mk_ts_rows(BARS_4C, "c"), mk_ts_rows(BARS_4D, "d")
R_AS_ADD = mk_ts_rows([BARS_AS_ADD], "xa")[0]
R_AS_SUM = mk_ts_rows([BARS_AS_SUM], "xs")[0]

STEP_AS = [("B4", ""), ("C5", "")]                                                  # check: half step or whole step
SC_AS = ("F4", "")
GAP_AS = 7


def step_of(a, b):
    d = midi(*b) - midi(*a)
    return {1: "H", 2: "W"}.get(abs(d))


SECTIONS = {1: "Intervals", 2: "Major Scales", 3: "Key Signatures", 4: "Time Signatures"}
SHEETS = [
    dict(id="1A", sec=1, name="Count the Interval", kind="ivnum", s=8.5),
    dict(id="1B", sec=1, name="Name the Interval", kind="ivname", s=8.5),
    dict(id="1C", sec=1, name="Draw the Note Above", kind="ivdraw", s=9.0),
    dict(id="1D", sec=1, name="Intervals Mixed Practice", kind="ivmix", s=8.5),
    dict(id="2A", sec=2, name="Build the Major Scale", kind="scbuild", s=6.8),
    dict(id="2B", sec=2, name="Whole Steps and Half Steps", kind="steps", s=7.5),
    dict(id="2C", sec=2, name="The Missing Scale Degree", kind="scgap", s=6.8),
    dict(id="2D", sec=2, name="Spell the Scale", kind="scspell", s=6.8),
    dict(id="3A", sec=3, name="Name the Major Key", kind="ksname", s=9.5),
    dict(id="3B", sec=3, name="Draw the Key Signature", kind="ksdraw", s=9.5),
    dict(id="3C", sec=3, name="Count the Sharps and Flats", kind="kscount", s=9.5),
    dict(id="3D", sec=3, name="Key Signatures Mixed Practice", kind="ksmix", s=9.5),
    dict(id="4A", sec=4, name="What the Numbers Mean", kind="tsmean", s=9.5),
    dict(id="4B", sec=4, name="Count the Beats", kind="tscount", s=8.2),
    dict(id="4C", sec=4, name="Add the Time Signature", kind="tsadd", s=7.6),
    dict(id="4D", sec=4, name="Do the Bars Add Up?", kind="tssum", s=7.8),
]
SHEET_BY_ID = {s["id"]: s for s in SHEETS}
SEC_SHEETS = {n: [s["id"] for s in SHEETS if s["sec"] == n] for n in SECTIONS}
AS_POINTS = 10


# ---------------------------------------------------------------- plan and page index
def plan():
    p = [("cover",), ("teacher",)] + [("ref", n) for n in (1, 2, 3, 4)]
    p += [("sheet", s["id"]) for s in SHEETS] + [("sheet", "AS"), ("can",)] + [("key", n) for n in (1, 2, 3, 4)] + [("thanks",), ("terms",)]
    return p


def page_index():
    return {(item if len(item) > 1 else item[0]): i + 1 for i, item in enumerate(plan())}


def pg(*key):
    return page_index()[key if len(key) > 1 else key[0]]


KEY_COLS = {1: (["1A", "1B"], ["1C", "1D"]), 2: (["2A", "2B"], ["2C", "2D"]), 3: (["3A", "3B"], ["3C", "3D"]), 4: (["4A", "4B", "4C"], ["4D", "AS"])}


def key_page_of(sid):
    for n, cols in KEY_COLS.items():
        if sid in cols[0] + cols[1]:
            return pg("key", n)
    raise KeyError(sid)


def ranges():
    ix = page_index()
    return {"total": len(plan()), "keys": f'{ix[("key", 1)]}–{ix[("key", 4)]}', "refs": f'{ix[("ref", 1)]}–{ix[("ref", 4)]}', **{k: v for k, v in ix.items() if isinstance(k, str)}}


def sheet_label(sid):
    """The heading printed on a worksheet page and used on its answer key: '1A · Count the Interval'."""
    return f"{sid} · {SHEET_BY_ID[sid]['name']}" if sid != "AS" else "Mixed Check · 10 Points"


# ---------------------------------------------------------------- shared drawing helpers
def sep(y, w=540):
    return f'<line x1="0" y1="{y:.1f}" x2="{w}" y2="{y:.1f}" stroke="#bbb" stroke-width="0.8"/>'


def heading_rule(y, label, x0=0, w=540):
    return (text(x0, y, label, 12.5, 700, anchor="start", upper=True, extra='letter-spacing="0.04em"')
            + f'<line x1="{x0}" y1="{y + 5}" x2="{x0 + w}" y2="{y + 5}" stroke="#000" stroke-width="1.4"/>')


def abox(pid, i, x, y, w, h=24.0):
    return (f'<rect class="blank" data-id="{pid}" data-i="{i}" data-cx="{x + w / 2:.2f}" x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="3" fill="#fff" stroke="#000" stroke-width="1.1"/>')


def cap(x, y, s_, size=9, anchor="start", fill="#444", cls=None, ident=None, cell=None, weight=500):
    """A small caps caption (Oswald 500)."""
    return text(x, y, s_, size, weight, anchor=anchor, fill=fill, upper=True, extra='letter-spacing="0.1em"')


def opt_pill(pid, i, k, x, y, w, h, label, size=11):
    return (f'<rect class="opt" data-id="{pid}" data-i="{i}" data-k="{escape(k)}" x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{h / 2:.1f}" fill="#fff" stroke="#000" stroke-width="1.2"/>'
            + text(x + w / 2, y + h / 2 + OSW7.capsize(size) / 2, label, size, 700))


def ud(figs, upmin=4.8, dnmin=2.0):
    up = max(upmin, math.ceil((max(ink_up(f) for f in figs) + 0.5) * 10) / 10)
    dn = max(dnmin, math.ceil((max(ink_down(f) for f in figs) + 0.5) * 10) / 10)
    return up, dn


def mk_row(pid, f, y, s, xl, up, dn, kind="row"):
    """Draw f with its top (ink allowance `up` staff spaces above the bottom line) at y. Returns (svg, tx, ys)."""
    ys = y + up * s
    g, tx, _ = put(f, pid, xl, ys, s, (xl - 8, y, f.W * s + 16, (up + dn) * s), kind)
    return g, tx, ys


def letter_dims(fsize):
    cap_ = OSW7.capsize(fsize)
    lb = 4 + cap_
    return lb, lb + 0.24 * fsize + 4


def under_letters(pid, cxs, labels, below, fsize, cls="nl", cellw=40, fm=OSW7, weight=700, fill="#000"):
    out = []
    lb, lh = letter_dims(fsize)
    for i, (cx, ch) in enumerate(zip(cxs, labels)):
        cell = (cx - cellw / 2, below, cellw, lh)
        out.append(ftext(cx, below + lb, ch, fsize, fm, weight, "Oswald" if fm is OSW7 else "Source Sans 3", "middle", fill=fill, cell=cell, cls=cls, ident=pid, extra=f'data-i="{i}"'))
    return "".join(out), lh


# ---------------------------------------------------------------- worksheet rows
XL = 34
COLW, COLX = 258, (0, 282)


def pair_items(d, mode, key=False):
    lo = Nt(d["lo"], d["la"], "w")
    if mode == "draw" and not key:
        return [lo, Slot(box=True)]
    return [lo, Nt(d["up"], d["ua"], "w")]


def iv_figs(ds, modes=None):
    return [build_row(pair_items(d, (modes or ["name"] * len(ds))[k]), 20, final=False, maxscale=1.25, minw=15.6) for k, d in enumerate(ds)]


def iv_cell(pid, d, x, y, s, mode, num, up, dn, key=False):
    f = build_row(pair_items(d, mode, key), 20, final=False, maxscale=1.25, minw=15.6)
    xl = x + 28
    g, tx, ys = mk_row(pid, f, y, s, xl, up, dn)
    out = [num_badge(x + 11, ys - 2 * s, num, pid), g]
    right = xl + f.W * s + 12
    mid = ys - 2 * s
    h = (up + dn) * s + 6
    if mode == "num":
        out.append(abox(pid, 0, right, mid - 12, 38))
        out.append(cap(right, mid + 22, "number", 8.5))
    elif mode == "name":
        w = x + COLW - right
        out.append(abox(pid, 0, right, mid - 12, w))
        out.append(cap(right, mid + 22, "interval name", 8.5))
    else:
        h += 18
        out.append(ftext(xl, ys + dn * s + 10, f"{iv_text(d['num'], d['q'])} above", 12.5, OSW7, 700, "Oswald", "start", cell=(xl - 4, ys + dn * s - 2, COLW - 30, 18), cls="pr", ident=pid))
    return "".join(out), h


def grid_sheet(n, cellfn, heads=None, gap=8):
    """Two columns of cells. cellfn(i, x, y) -> (svg, height). heads: {index of the first item of a part: heading text} (a heading starts a new row)."""
    out, y, i = [], 0.0, 0
    while i < n:
        if heads and i in heads:
            out.append(heading_rule(y + 12, heads[i]))
            y += 24
        row = [i] + ([i + 1] if i + 1 < n and not (heads and i + 1 in heads) else [])
        rowh = 0
        for c, k in enumerate(row):
            g, h = cellfn(k, COLX[c], y)
            out.append(g)
            rowh = max(rowh, h)
        i += len(row)
        y += rowh + gap
        if i < n and not (heads and i in heads):
            out.append(sep(y - gap / 2))
    return svg(540, y, "".join(out)), y


def sheet_ivgrid(sh, items, modes, heads=None):
    s = sh["s"]
    up, dn = ud(iv_figs(items, modes))
    return grid_sheet(len(items), lambda k, x, y: iv_cell(f"{sh['id']}-{k + 1}", items[k], x, y, s, modes[k], k + 1, up, dn), heads, 16)


def sheet_ivnum(sh):
    return sheet_ivgrid(sh, IV_1A, ["num"] * len(IV_1A))


def sheet_ivname(sh):
    return sheet_ivgrid(sh, IV_1B, ["name"] * len(IV_1B))


def sheet_ivdraw(sh):
    return sheet_ivgrid(sh, IV_1C, ["draw"] * len(IV_1C))


IV_1D = IV_1D_A + IV_1D_B


def sheet_ivmix(sh):
    return sheet_ivgrid(sh, IV_1D, ["name"] * 4 + ["draw"] * 4, {0: "A  Name the interval: number and kind", 4: "B  Draw the note above"})


# ---------------------------------------------------------------- scales
SXL, SWPT = 96, 440          # staff left edge and width (pt) on the scale sheets: the scale name sits to the left of the staff


def scale_row_fig(items, s):
    return build_row(items, SWPT / s, final=True, maxscale=1.6)


def sc_label(t, down=False):
    return f"{SC_NAME[t]}{' (going down)' if down else ''}"


def name_block(pid, i, t, down, mid):
    """Number badge and the scale name (two lines) to the left of a staff."""
    nm = kname((t[0][0], t[1]))
    a, b = nm.rsplit(" ", 1)
    out = [num_badge(10, mid, i + 1, pid), ftext(26, mid - (3 if not down else 9), a, 14, OSW7, 700, "Oswald", "start", cell=(22, mid - 24, 66, 48), cls="lab", ident=pid),
           ftext(26, mid + (13 if not down else 7), b + (" ↓" if False else ""), 14, OSW7, 700, "Oswald", "start", cell=(22, mid - 24, 66, 48), cls="lab", ident=pid)]
    if down:
        out.append(ftext(26, mid + 21, "going down", 10, SS6, 600, "Source Sans 3", "start", fill="#333", cell=(22, mid - 24, 66, 48), cls="lab", ident=pid))
    return "".join(out)


def scale_sheet(sh, rows, items_fn, under_fn, extra, s):
    """rows: [(tonic, down)]; items_fn(t, down) -> items; under_fn(pid, f, tx, ys, dn, s) -> (svg, height under the staff)."""
    out, y = [], 0.0
    for i, (t, d) in enumerate(rows):
        pid = f"{sh['id']}-{i + 1}"
        f = scale_row_fig(items_fn(t, d), s)
        ff = scale_row_fig(scale_items(t, down=d), s)
        up, dn = ud([f, ff], 5.0, 2.0)
        g, tx, ys = mk_row(pid, f, y, s, SXL, up, dn)
        out += [name_block(pid, i, t, d, ys - 2 * s), g]
        u, uh = under_fn(pid, f, tx, ys, dn, s, t, d)
        out.append(u)
        y += (up + dn) * s + uh + 8
        if i < len(rows) - 1:
            out.append(sep(y - 4))
    return svg(540, y, "".join(out)), y


def sheet_scbuild(sh):
    def under(pid, f, tx, ys, dn, s, t, d):
        lt, lh = under_letters(pid, centers(f, s, tx), [p[0] for p, _ in SC[t]], ys + dn * s, 13, cellw=38)
        return lt, lh
    return scale_sheet(sh, [(t, False) for t in SCALES], lambda t, d: scale_items(t, slots=True), under, None, sh["s"])


def sheet_scgap(sh):
    def under(pid, f, tx, ys, dn, s, t, d):
        lt, lh = under_letters(pid, centers(f, s, tx), [str(k) for k in range(1, 9)], ys + dn * s, 12, cls="deg", cellw=38, fm=OSW7, weight=500, fill="#333")
        return lt, lh
    return scale_sheet(sh, [(t, False) for t in SCALES], lambda t, d: scale_items(t, drop=GAP_DEG[t] - 1), under, None, sh["s"])


def sheet_scspell(sh):
    def under(pid, f, tx, ys, dn, s, t, d):
        return "".join(abox(pid, k, cx - 14, ys + dn * s + 1, 28, 21) for k, cx in enumerate(centers(f, s, tx))), 24
    return scale_sheet(sh, SPELL_ROWS, lambda t, d: scale_items(t, down=d), under, None, sh["s"])


def step_row_fig(grp, s, wpt=440):
    return build_row([Nt(p, a, "w") for p, a in grp], wpt / s, final=False, maxscale=2.6)


def sheet_steps(sh):
    s = sh["s"]
    out, y = [], 0.0
    for i, grp in enumerate(STEP_GROUPS):
        pid = f"{sh['id']}-{i + 1}"
        f = step_row_fig(grp, s)
        up, dn = ud([f], 5.0, 2.0)
        g, tx, ys = mk_row(pid, f, y, s, XL, up, dn)
        out += [num_badge(10, ys - 2 * s, i + 1, pid), g]
        cx = centers(f, s, tx)
        by = ys + dn * s + 2
        for k in range(len(grp) - 1):
            out.append(abox(pid, k, (cx[k] + cx[k + 1]) / 2 - 11, by, 22, 20))
        y += (up + dn) * s + 32
        if i < len(STEP_GROUPS) - 1:
            out.append(sep(y - 5))
    return svg(540, y, "".join(out)), y


# ---------------------------------------------------------------- key signatures
KS_MINW = 10.0


def ks_fig(t, minw=KS_MINW):
    return build_row([], 12, key=KEYN[t], final=False, minw=minw)


def ks_cell(pid, t, x, y, s, mode, num, up, dn, key=False):
    """mode: name (write the key), draw (draw the signature for the key named), count (write how many and which)."""
    f = build_row([], 12, key=0 if (mode == "draw" and not key) else KEYN[t], final=False, minw=15.0 if mode == "draw" else KS_MINW)
    xl = x + 28
    g, tx, ys = mk_row(pid, f, y, s, xl, up, dn)
    out = [num_badge(x + 11, ys - 2 * s, num, pid), g]
    right = xl + f.W * s + 12
    mid = ys - 2 * s
    h = (up + dn) * s + 6
    if mode == "name":
        w = x + COLW - right
        out.append(abox(pid, 0, right, mid - 12, w))
        out.append(cap(right, mid + 22, "major key", 8.5))
    elif mode == "draw":
        out.append(ftext(right, mid + 7, kname(t), 15, OSW7, 700, "Oswald", "start", cell=(right - 4, mid - 12, x + COLW - right + 4, 28), cls="kl", ident=pid))
    else:
        w1 = 40
        out.append(abox(pid, 0, right, mid - 8, w1))
        out.append(cap(right, mid - 12, "how many", 7.5))
        out.append(abox(pid, 1, right + w1 + 10, mid - 8, x + COLW - right - w1 - 10))
        out.append(cap(right + w1 + 10, mid - 12, "which ones", 7.5))
    return "".join(out), h


def ks_figs(ts_, mode):
    return [build_row([], 12, key=KEYN[t], final=False, minw=KS_MINW) for t in ts_]


def sheet_ksgrid(sh, items, modes, heads=None):
    s = sh["s"]
    up, dn = ud(ks_figs(items, "x"), 5.0, 2.0)
    return grid_sheet(len(items), lambda k, x, y: ks_cell(f"{sh['id']}-{k + 1}", items[k], x, y, s, modes[k], k + 1, up, dn), heads, 16)


KS_3D = KS_3D_A + KS_3D_B


def sheet_ksname(sh):
    return sheet_ksgrid(sh, KS_3A, ["name"] * len(KS_3A))


def sheet_ksdraw(sh):
    return sheet_ksgrid(sh, KS_3B, ["draw"] * len(KS_3B))


def sheet_kscount(sh):
    return sheet_ksgrid(sh, KS_3C, ["count"] * len(KS_3C))


def sheet_ksmix(sh):
    return sheet_ksgrid(sh, KS_3D, ["name"] * 4 + ["draw"] * 4, {0: "A  Name the major key", 4: "B  Draw the key signature"})


# ---------------------------------------------------------------- time signatures
def ts_row_fig(row, s, wpt=498, ts=None, maxs=2.0):
    return build_row(row["items"], wpt / s, ts=ts if ts is not None else row["ts"], final=True, maxscale=maxs)


def sheet_tsmean(sh):
    s = sh["s"]
    figs = [build_row([], 12, ts=t, final=False, minw=8.5) for t in TS_4A]
    up, dn = ud(figs, 4.8, 1.6)

    def cell(k, x, y):
        pid = f"{sh['id']}-{k + 1}"
        f = figs[k]
        xl = x + 28
        g, tx, ys = mk_row(pid, f, y, s, xl, up, dn)
        right = xl + f.W * s + 14
        mid = ys - 2 * s
        bx = right + 76
        out = [num_badge(x + 11, mid, k + 1, pid), g,
               cap(right, mid - 8, "counts in a bar", 8), abox(pid, 0, bx + 8, mid - 22, 34, 22),
               cap(right, mid + 21, "one count is a", 8), abox(pid, 1, bx + 8, mid + 3, x + COLW - bx - 8, 22)]
        return "".join(out), (up + dn) * s + 12
    return grid_sheet(len(TS_4A), cell, None, 16)


def sheet_tscount(sh):
    s = sh["s"]
    figs = [ts_row_fig(r, s) for r in R4B]
    up, dn = ud(figs, 5.0, 2.0)
    out, y = [], 0.0
    for i, (r, f) in enumerate(zip(R4B, figs)):
        pid = f"{sh['id']}-{i + 1}"
        g, tx, ys = mk_row(pid, f, y, s, XL, up, dn)
        out += [num_badge(10, ys - 2 * s, i + 1, pid), g]
        cx = centers(f, s, tx, "n")
        for k, c in enumerate(cx):
            out.append(abox(pid, k, c - 10, ys + dn * s + 1, 20, 20))
        y += (up + dn) * s + 28
        if i < len(R4B) - 1:
            out.append(sep(y - 4))
    return svg(540, y, "".join(out)), y


def sheet_tsadd(sh):
    s = sh["s"]
    figs = [ts_row_fig(r, s, ts="?") for r in R4C]
    up, dn = ud(figs, 5.0, 2.0)
    out, y = [], 0.0
    for i, (r, f) in enumerate(zip(R4C, figs)):
        pid = f"{sh['id']}-{i + 1}"
        g, tx, ys = mk_row(pid, f, y, s, XL, up, dn)
        out += [num_badge(10, ys - 2 * s, i + 1, pid), g]
        by = ys + dn * s + 3
        out.append(cap(XL, by + 15, "time signature:", 9.5))
        x0 = XL + 100
        for k, t in enumerate(TS_LIST):
            out.append(opt_pill(pid, k, t, x0 + k * 54, by, 46, 22, t, 12))
        y += (up + dn) * s + 34
        if i < len(R4C) - 1:
            out.append(sep(y - 4))
    return svg(540, y, "".join(out)), y


def sheet_tssum(sh):
    s = sh["s"]
    figs = [ts_row_fig(r, s, maxs=3.2) for r in R4D]
    out, y = [], 0.0
    for i, (r, f) in enumerate(zip(R4D, figs)):
        pid = f"{sh['id']}-{i + 1}"
        up, dn = ud([f], 5.0, 2.0)
        g, tx, ys = mk_row(pid, f, y, s, XL, up, dn)
        out += [num_badge(10, ys - 2 * s, i + 1, pid), g]
        by = ys + dn * s + 2
        for k in range(len(r["bars"])):
            x0 = XL + k * 168
            out.append(cap(x0, by + 15, f"bar {k + 1}", 9))
            out.append(abox(pid, k, x0 + 34, by, 26, 22))
            out.append(opt_pill(pid, k * 2, f"{k}:yes", x0 + 68, by + 1, 36, 20, "yes", 10.5))
            out.append(opt_pill(pid, k * 2 + 1, f"{k}:no", x0 + 108, by + 1, 32, 20, "no", 10.5))
        y += (up + dn) * s + 34
        if i < len(R4D) - 1:
            out.append(sep(y - 5))
    return svg(540, y, "".join(out)), y


SHEET_BUILD = {"ivnum": sheet_ivnum, "ivname": sheet_ivname, "ivdraw": sheet_ivdraw, "ivmix": sheet_ivmix,
               "scbuild": sheet_scbuild, "steps": sheet_steps, "scgap": sheet_scgap, "scspell": sheet_scspell,
               "ksname": sheet_ksname, "ksdraw": sheet_ksdraw, "kscount": sheet_kscount, "ksmix": sheet_ksmix,
               "tsmean": sheet_tsmean, "tscount": sheet_tscount, "tsadd": sheet_tsadd, "tssum": sheet_tssum}

HOW = {
    "1A": "<b>Count the interval.</b> An interval is the distance from one note to another. Count the lower note as <b>1</b> and count every line and space up to the higher note. "
          "Write the interval number in the box: 2, 3, 4, 5, 6, 7 or 8 (the octave).",
    "1B": "<b>Name the interval.</b> First write the number, then decide the kind: <b>major</b>, <b>minor</b> or <b>perfect</b> (use the half steps on the reference page). "
          "Write the full name, for example <b>major 3rd</b>, <b>minor 6th</b> or <b>perfect 5th</b>.",
    "1C": "<b>Draw the note above.</b> Each interval starts on the note shown. Draw a whole note the interval above it. Count the letters to find the line or space, then add a "
          "sharp or flat if the half steps need one.",
    "1D": "<b>Mixed practice.</b> In part A write the full name of each interval. In part B draw the note above. Use the reference page if you need it.",
    "2A": "<b>Build the major scale.</b> The first note of each scale is drawn for you. The letter names are printed under the staff. Draw a whole note for each letter and add a "
          "<b>sharp</b> or <b>flat</b> where the pattern needs one. Remember the pattern: <b>W W H W W W H</b>.",
    "2B": "<b>Whole steps and half steps.</b> Look at each pair of neighbouring notes. Write <b>W</b> if they are a whole step (2 half steps) or <b>H</b> if they are a half step. "
          "Watch for sharps and flats. Row 6 is a whole major scale.",
    "2C": "<b>The missing scale degree.</b> One note of each major scale is missing (dashed box). The numbers under the staff are the scale degrees. "
          "Draw the missing whole note, with a sharp or flat if the scale needs one.",
    "2D": "<b>Spell the scale.</b> Each scale is drawn with its sharps and flats. Write the name of every note in the boxes, with <b>#</b> for a sharp or <b>b</b> for a flat, for example <b>F#</b> or <b>Bb</b>. "
          "Some scales go down.",
    "3A": "<b>Name the major key.</b> Each key signature belongs to one major key. For a sharp key, go up a half step from the last sharp. For a flat key, the next-to-last flat is the key "
          "(one flat is F major). C major has none. Write the key name.",
    "3B": "<b>Draw the key signature.</b> Draw the sharps or flats for each key on the staff, in the right order and on the right lines and spaces. Sharps: <b>F C G D A E B</b>. Flats: <b>B E A D G C F</b>.",
    "3C": "<b>Count the sharps and flats.</b> Write how many sharps or flats are in each key signature, then write which ones they are, in order (for example F# C#).",
    "3D": "<b>Mixed practice.</b> In part A name the major key. In part B draw the key signature for the key named.",
    "4A": "<b>What the numbers mean.</b> The top number says how many counts are in each bar. The bottom number says which note gets one count: <b>4</b> means a quarter note, "
          "<b>8</b> means an eighth note. Fill in both boxes for every time signature.",
    "4B": "<b>Count the beats.</b> Write the count number under each note, where the note starts. Start again at 1 in every bar. In 6/8 count the eighth notes: 1 2 3 4 5 6.",
    "4C": "<b>Add the time signature.</b> Add up each bar, then circle the time signature that fits every bar. In 6/8 an eighth note is 1 count, so a dotted quarter note is 3 counts.",
    "4D": "<b>Do the bars add up?</b> Add up the counts in each bar and write the total in the box. Circle <b>yes</b> if the bar is complete for its time signature or <b>no</b> if it has too many or too few counts.",
}


def sheet_title(sid):
    if sid == "AS":
        return sheet_label("AS"), "CHECK", f"Score ___ / {AS_POINTS}"
    sh = SHEET_BY_ID[sid]
    k = SEC_SHEETS[sh["sec"]].index(sid) + 1
    return sheet_label(sid), f"SECTION {sh['sec']}", f"{SECTIONS[sh['sec']]} · sheet {k} of {len(SEC_SHEETS[sh['sec']])}"


def sheet_body(sid):
    return sheet_AS() if sid == "AS" else SHEET_BUILD[SHEET_BY_ID[sid]["kind"]](SHEET_BY_ID[sid])


def sheet_page(sid, page_no, watermark=False):
    sub, tag, tagsub = sheet_title(sid)
    body, _ = sheet_body(sid)
    how = AS_HOW if sid == "AS" else HOW[sid]
    return (f'<section class="page" data-sheet="{sid}">{wm(watermark)}{top(sub, tag, tagsub)}{NAME}<div class="how">{how}</div>'
            f'<div class="body"><div>{body}</div></div>{foot(f"Answer key on page {key_page_of(sid)} · Page {page_no}")}</section>')


# ---------------------------------------------------------------- the mixed 10-point check
AS_HOW = (f"<b>Mixed check.</b> Ten questions from all four sections, one point each. Use the reference pages only if you need a hint. Your teacher scores it out of {AS_POINTS}.")
AS_S = 6.6
AS_UP, AS_DN = 6.0, 2.25


def as_iv_figs():
    return [build_row(pair_items(d, "name"), 20, final=False, maxscale=1.5) for d in IV_AS]


def as_cell_iv(i, mode, x, y, key=False):
    d = IV_AS[{1: 0, 2: 1, 3: 2}[i]]
    return iv_cell(f"AS-{i}", d, x, y, AS_S, mode, i, AS_UP, AS_DN, key)


def as_step_cell(x, y, key=False):
    pid = "AS-6"
    f = build_row([Nt(p, a, "w") for p, a in STEP_AS], 20, final=False, maxscale=1.5)
    xl = x + 28
    g, tx, ys = mk_row(pid, f, y, AS_S, xl, AS_UP, AS_DN)
    right = xl + f.W * AS_S + 12
    mid = ys - 2 * AS_S
    out = [num_badge(x + 11, mid, 6, pid), g, abox(pid, 0, right, mid - 12, 38), cap(right, mid + 22, "W or H", 8.5)]
    return "".join(out), (AS_UP + AS_DN) * AS_S + 6


def as_gap_row(y, key=False):
    pid = "AS-7"
    items = scale_items(SC_AS, drop=GAP_AS - 1)
    if key:
        items = scale_items(SC_AS)
    f = build_row(items, 330 / 6.4, final=True, maxscale=1.6)
    up, dn = ud([f, build_row(scale_items(SC_AS), 330 / 6.4, final=True, maxscale=1.6)], 5.0, 2.0)
    out = [num_badge(11, y + up * 6.4 - 2 * 6.4, 7, pid), ftext(30, y + 10, "F major: draw the missing note", 11, OSW7, 700, "Oswald", "start", cell=(26, y - 2, 320, 16), cls="lab", ident=pid)]
    y0 = y + 16
    g, tx, ys = mk_row(pid, f, y0, 6.4, 34, up, dn)
    lt, lh = under_letters(pid, centers(f, 6.4, tx), [str(k) for k in range(1, 9)], ys + dn * 6.4, 11, cls="deg", cellw=30, weight=500, fill="#333")
    return "".join(out) + g + lt, 16 + (up + dn) * 6.4 + lh + 6


def as_ts_mean_cell(x, y):
    pid = "AS-8"
    f = build_row([], 12, ts=TS_AS_NUM, final=False, minw=8.5)
    xl = x + 28
    g, tx, ys = mk_row(pid, f, y, AS_S, xl, AS_UP, AS_DN)
    right = xl + f.W * AS_S + 14
    mid = ys - 2 * AS_S
    out = [num_badge(x + 11, mid, 8, pid), g, cap(right, mid - 6, "counts in a bar", 8.5), abox(pid, 0, right + 90, mid - 22, 38, 24)]
    return "".join(out), (AS_UP + AS_DN) * AS_S + 6


def as_ts_add_cell(x, y):
    pid = "AS-9"
    f = ts_row_fig(R_AS_ADD, AS_S, 215, ts="?", maxs=1.6)
    xl = x + 28
    g, tx, ys = mk_row(pid, f, y, AS_S, xl, AS_UP, AS_DN)
    by = ys + AS_DN * AS_S + 2
    out = [num_badge(x + 11, ys - 2 * AS_S, 9, pid), g]
    for k, t in enumerate(TS_LIST):
        out.append(opt_pill(pid, k, t, xl + k * 52, by, 46, 21, t, 11))
    return "".join(out), (AS_UP + AS_DN) * AS_S + 30


def as_ts_sum_cell(x, y):
    pid = "AS-10"
    f = ts_row_fig(R_AS_SUM, AS_S, 215, maxs=1.6)
    xl = x + 28
    g, tx, ys = mk_row(pid, f, y, AS_S, xl, AS_UP, AS_DN)
    by = ys + AS_DN * AS_S + 2
    out = [num_badge(x + 11, ys - 2 * AS_S, 10, pid), g, cap(xl, by + 15, "total", 9), abox(pid, 0, xl + 34, by, 26, 22),
           opt_pill(pid, 0, "0:yes", xl + 68, by + 1, 36, 20, "yes", 10.5), opt_pill(pid, 1, "0:no", xl + 108, by + 1, 32, 20, "no", 10.5)]
    return "".join(out), (AS_UP + AS_DN) * AS_S + 30


def sheet_AS(key=False):
    out, y = [], 0.0
    cells = [(1, lambda x, y_: as_cell_iv(1, "num", x, y_)), (2, lambda x, y_: as_cell_iv(2, "name", x, y_)),
             (3, lambda x, y_: as_cell_iv(3, "draw", x, y_)),
             (4, lambda x, y_: ks_cell("AS-4", KS_AS[0], x, y_, AS_S, "name", 4, AS_UP, AS_DN)),
             (5, lambda x, y_: ks_cell("AS-5", KS_AS[1], x, y_, AS_S, "draw", 5, AS_UP, AS_DN)),
             (6, lambda x, y_: as_step_cell(x, y_))]
    parts = [(1, "A  Intervals"), (4, "B  Key signatures")]
    out.append(heading_rule(12, "Questions 1–4: intervals and a key name"))
    y = 22
    row = []
    for i in (0, 1, 2):
        pass
    h_ = 0
    g1, h1 = cells[0][1](COLX[0], y)
    g2, h2 = cells[1][1](COLX[1], y)
    out += [g1, g2]
    y += max(h1, h2) + 10
    g3, h3 = cells[2][1](COLX[0], y)
    out.append(g3)
    g4, h4 = cells[3][1](COLX[1], y)
    out.append(g4)
    y += max(h3, h4) + 10
    out.append(heading_rule(y + 12, "Questions 5–7: a key signature, a step and a scale"))
    y += 24
    g5, h5 = cells[4][1](COLX[0], y)
    g6, h6 = cells[5][1](COLX[1], y)
    out += [g5, g6]
    y += max(h5, h6) + 8
    g7, h7 = as_gap_row(y)
    out.append(g7)
    y += h7 + 4
    out.append(heading_rule(y + 12, "Questions 8–10: time signatures"))
    y += 24
    g8, h8 = as_ts_mean_cell(COLX[0], y)
    g9, h9 = as_ts_add_cell(COLX[1], y)
    out += [g8, g9]
    y += max(h8, h9) + 8
    g10, h10 = as_ts_sum_cell(COLX[0], y)
    out.append(g10)
    y += h10
    return svg(540, y, "".join(out)), y


# ---------------------------------------------------------------- answers (computed from the data; --check recomputes them from the drawn worksheets)
def names_of(notes):
    return " ".join(say(p, a) for p, a in notes)


def steps_of(grp):
    return " ".join(step_of(a, b) for a, b in zip(grp, grp[1:]))


def sig_text(t):
    n = KEYN[t]
    return "0" if n == 0 else f"{abs(n)}: " + " ".join(p[0] + ("#" if n > 0 else "b") for p, _ in sig_pitches(n))


def mean_text(ts):
    return f"{top_n(ts)} · {unit_word(ts)} note"


def counts_text(r):
    return " | ".join(" ".join(map(str, onset_counts(b, r["ts"]))) for b in r["bars"])


def full_text(r, ts=None):
    return " | ".join(f"{int(bar_counts(b, r['ts']))} {'yes' if bar_counts(b, r['ts']) == top_n(r['ts']) else 'no'}" for b in r["bars"])


def ans_data():
    a = {}
    for i, d in enumerate(IV_1A):
        a[f"1A-{i + 1}"] = str(d["num"])
    for i, d in enumerate(IV_1B):
        a[f"1B-{i + 1}"] = iv_text(d["num"], d["q"])
    for i, d in enumerate(IV_1C):
        a[f"1C-{i + 1}"] = say(d["up"], d["ua"])
    for i, d in enumerate(IV_1D):
        a[f"1D-{i + 1}"] = iv_text(d["num"], d["q"]) if i < 4 else say(d["up"], d["ua"])
    for i, t in enumerate(SCALES):
        a[f"2A-{i + 1}"] = names_of(SC[t])
        a[f"2C-{i + 1}"] = say(*SC[t][GAP_DEG[t] - 1])
    for i, g in enumerate(STEP_GROUPS):
        a[f"2B-{i + 1}"] = steps_of(g)
    for i, (t, d) in enumerate(SPELL_ROWS):
        a[f"2D-{i + 1}"] = names_of(SC[t][::-1] if d else SC[t])
    for i, t in enumerate(KS_3A):
        a[f"3A-{i + 1}"] = kname(t)
    for i, t in enumerate(KS_3B):
        a[f"3B-{i + 1}"] = kname(t)
    for i, t in enumerate(KS_3C):
        a[f"3C-{i + 1}"] = sig_text(t)
    for i, t in enumerate(KS_3D):
        a[f"3D-{i + 1}"] = kname(t)
    for i, ts in enumerate(TS_4A):
        a[f"4A-{i + 1}"] = mean_text(ts)
    for i, r in enumerate(R4B):
        a[f"4B-{i + 1}"] = counts_text(r)
    for i, r in enumerate(R4C):
        a[f"4C-{i + 1}"] = r["ts"]
    for i, r in enumerate(R4D):
        a[f"4D-{i + 1}"] = full_text(r)
    a.update({"AS-1": str(IV_AS[0]["num"]), "AS-2": iv_text(IV_AS[1]["num"], IV_AS[1]["q"]), "AS-3": say(IV_AS[2]["up"], IV_AS[2]["ua"]), "AS-4": kname(KS_AS[0]),
              "AS-5": kname(KS_AS[1]), "AS-6": step_of(*STEP_AS), "AS-7": say(*SC[SC_AS][GAP_AS - 1]), "AS-8": str(top_n(TS_AS_NUM)),
              "AS-9": R_AS_ADD["ts"], "AS-10": full_text(R_AS_SUM)})
    return a


ANS = ans_data()


# ---------------------------------------------------------------- answer keys
KW, KX2 = 262, 278
KS_ = 5.3                     # staff space on the key (pt)
KTXT = 12
KTH = 18


def key_hdr(x, y, label, pageno, w=KW):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="16" rx="3" fill="#000"/>'
            + text(x + 6, y + 11.6, label, 9.5, 700, anchor="start", fill="#fff", upper=True, extra='letter-spacing="0.05em"')
            + text(x + w - 6, y + 11.6, f"page {pageno}", 9.5, 500, anchor="end", fill="#fff", upper=True, extra='letter-spacing="0.05em"'))


def key_sub(x, y, label, w=KW):
    return text(x + 2, y + 10, label, 9, 700, anchor="start", fill="#444", upper=True, extra='letter-spacing="0.08em"'), 15


def ktext(pid, lab, x, y, w=KW, size=KTXT, cx=None):
    ans = ANS[pid]
    yb = y + 11.5
    sz = size
    while OSW7.w(ans, sz) > w - 30 and sz > 8.0:
        sz -= 0.25
    return (ftext(x + 9, yb, lab, 9, OSW7, 700, "Oswald", "middle", fill="#444", cell=(x, y - 1, 18, KTH + 2), cls="kn", ident=pid)
            + ftext(x + 26, yb, ans, sz, OSW7, 700, "Oswald", "start", cell=(x, y - 1, w, KTH + 2), cls="ka", ident=pid)), KTH


def kstaff(pid, lab, f, x, y, up, dn, w, with_text=True, s=KS_):
    """A drawn answer staff with its number badge and (optionally) the answer text to its right."""
    xl = x + 24
    g, tx, ys = mk_row(pid, f, y, s, xl, up, dn, "row key")
    out = [ftext(x + 8, ys - 2 * s + 4, lab, 9, OSW7, 700, "Oswald", "middle", fill="#444", cell=(x, ys - 2 * s - 9, 16, 18), cls="kn", ident=pid), g]
    if with_text:
        ans = ANS[pid]
        tx0 = xl + f.W * s + 5
        sz = 12
        mw = x + w - tx0
        while OSW7.w(ans, sz) > mw - 3 and sz > 8.0:
            sz -= 0.25
        out.append(ftext(tx0, ys - 2 * s + 4, ans, sz, OSW7, 700, "Oswald", "start", cell=(tx0 - 2, ys - 2 * s - 10, mw + 2, 20), cls="ka", ident=pid))
    return "".join(out), (up + dn) * s + 4


def kgrid(cells):
    """Two answer cells per row, 128 pt wide each: cells = [(pid, lab, fig, up, dn)] -> (svg, height)."""
    out, y = [], 0.0
    for i in range(0, len(cells), 2):
        hs = 0
        for c, (pid, lab, f, up, dn) in enumerate(cells[i:i + 2]):
            g, h = kstaff(pid, lab, f, c * 136, y, up, dn, 130)
            out.append(g)
            hs = max(hs, h)
        y += hs + 2
    return "".join(out), y


def iv_key_cells(prefix, items, start=0, offset=0):
    cells = []
    for i, d in enumerate(items):
        f = build_row(pair_items(d, "name", True), 14, final=False, maxscale=1.1)
        cells.append((f"{prefix}-{i + 1 + offset}", str(i + 1 + offset), f, 5.8, 2.2))
    return cells


def ks_key_cells(prefix, items, offset=0):
    return [(f"{prefix}-{i + 1 + offset}", str(i + 1 + offset), build_row([], 12, key=KEYN[t], final=False, minw=8.5), 6.4, 2.0) for i, t in enumerate(items)]


def scale_key_rows(prefix, rows, w_items):
    out, y = [], 0.0
    for i, (t, d) in enumerate(rows):
        f = build_row(w_items(t, d), 212 / KS_, final=True, maxscale=1.3)
        up, dn = ud([f], 5.0, 2.0)
        g, h = kstaff(f"{prefix}-{i + 1}", str(i + 1), f, 0, y, up, dn, KW, with_text=False)
        out.append(g)
        y += h + 1
    return "".join(out), y


def key_block(sid, x, y):
    """The key block for one worksheet at (x, y): returns (svg, height). Header text is the same label the worksheet page prints."""
    sh = SHEET_BY_ID.get(sid)
    out = [key_hdr(x, y, sheet_label(sid), pg("sheet", sid))]
    yy = y + 21

    def add(frag, h):
        nonlocal yy
        out.append(f'<g transform="translate({x} {yy:.1f})">{frag}</g>')
        yy += h

    def texts(prefix, n, labs=None, start=0):
        nonlocal yy
        for i in range(start, start + n):
            r, h = ktext(f"{prefix}-{i + 1}", str(i + 1), x, yy)
            out.append(r)
            yy += h
    k = sh["kind"] if sh else "check"
    if k == "ivnum":
        texts(sid, len(IV_1A))
    elif k == "ivname":
        texts(sid, len(IV_1B))
    elif k == "ivdraw":
        g, h = kgrid(iv_key_cells(sid, IV_1C))
        add(g, h)
    elif k == "ivmix":
        texts(sid, 4)
        fr, h = key_sub(x, yy, "B  note above")
        out.append(fr)
        yy += h
        g, h2 = kgrid(iv_key_cells(sid, IV_1D_B, offset=4))
        add(g, h2)
    elif k == "scbuild":
        g, h = scale_key_rows(sid, [(t, False) for t in SCALES], lambda t, d: scale_items(t))
        add(g, h)
    elif k == "scgap":
        g, h = scale_key_rows(sid, [(t, False) for t in SCALES], lambda t, d: scale_items(t, drop=GAP_DEG[t] - 1, hl=True))
        add(g, h)
    elif k in ("steps", "scspell", "kscount", "ksname", "tsmean", "tscount", "tsadd", "tssum"):
        n = {"steps": len(STEP_GROUPS), "scspell": len(SPELL_ROWS), "kscount": len(KS_3C), "ksname": len(KS_3A), "tsmean": len(TS_4A), "tscount": len(R4B), "tsadd": len(R4C), "tssum": len(R4D)}[k]
        texts(sid, n)
    elif k == "ksdraw":
        g, h = kgrid(ks_key_cells(sid, KS_3B))
        add(g, h)
    elif k == "ksmix":
        texts(sid, 4)
        fr, h = key_sub(x, yy, "B  key signature")
        out.append(fr)
        yy += h
        g, h2 = kgrid(ks_key_cells(sid, KS_3D_B, offset=4))
        add(g, h2)
    else:
        raise KeyError(sid)
    return "".join(out), yy - y + 8


def key_as_block(x, y):
    out = [key_hdr(x, y, sheet_label("AS"), pg("sheet", "AS"))]
    yy = y + 21
    for i in (1, 2):
        r, h = ktext(f"AS-{i}", str(i), x, yy)
        out.append(r)
        yy += h
    cells = []
    # 3 draw the note above, 5 draw the key signature, 7 the missing scale note: drawn answers with their text
    f3 = build_row(pair_items(IV_AS[2], "name", True), 14, final=False, maxscale=1.1)
    g, h = kstaff("AS-3", "3", f3, x, yy, 5.8, 2.2, 130)
    out.append(g)
    yy += h + 2
    r, h = ktext("AS-4", "4", x, yy)
    out.append(r)
    yy += h
    f5 = build_row([], 12, key=KEYN[KS_AS[1]], final=False, minw=8.5)
    g, h = kstaff("AS-5", "5", f5, x, yy, 6.4, 2.0, 130)
    out.append(g)
    yy += h + 2
    for i in (6,):
        r, h = ktext(f"AS-{i}", str(i), x, yy)
        out.append(r)
        yy += h
    f7 = build_row(scale_items(SC_AS, drop=GAP_AS - 1, hl=True), 212 / KS_, final=True, maxscale=1.3)
    up, dn = ud([f7], 5.0, 2.0)
    g, h = kstaff("AS-7", "7", f7, x, yy, up, dn, KW, with_text=False)
    out.append(g)
    yy += h + 2
    for i in (8, 9, 10):
        r, h = ktext(f"AS-{i}", str(i), x, yy)
        out.append(r)
        yy += h
    out.append(text(x, yy + 10, f"Score: 1 point for each correct answer, {AS_POINTS} in all", 9.5, 500, anchor="start", fill="#444", upper=True, extra='letter-spacing="0.06em"'))
    yy += 16
    return "".join(out), yy - y + 8


KEY_NOTES = {
    1: "Intervals are named by counting letters (the number) and then half steps (the kind). In 1C and 1D the drawn note is one correct answer; the letter beside it names it.",
    2: "Scales follow W W H W W W H. In 2A and 2C the drawn staves show the finished scales; the highlighted note in 2C is the missing degree. In 2D each answer reads in the order the notes are drawn (going down where marked).",
    3: "Sharps are added in the order F C G D A E B and flats in the order B E A D G C F. In 3B the drawn staves show each signature. In 3C the answer is the count, then the notes in order.",
    4: "In 4A the first answer is the counts in a bar and the second is the note that gets one count. In 4B the numbers are the counts under each note, bar by bar. In 4D each answer is the total counts, then yes or no.",
}


def key_page(n, page_no, watermark=False):
    cols = []
    for ci, ids in enumerate(KEY_COLS[n]):
        x, y, parts = (0 if ci == 0 else KX2), 0.0, []
        for sid in ids:
            s_, h = key_as_block(x, y) if sid == "AS" else key_block(sid, x, y)
            parts.append(s_)
            y += h
        cols.append(("".join(parts), y))
    H = max(c[1] for c in cols)
    sub = {1: "Section 1 · Intervals", 2: "Section 2 · Major Scales", 3: "Section 3 · Key Signatures", 4: "Section 4 · Time Signatures and the check"}[n]
    return (f'<section class="page" data-key="{n}">{wm(watermark)}{top(f"Answer key: {sub}", "ANSWER KEY", f"Page {n} of 4", acc=True)}'
            f'<div class="how" style="margin-top:6pt">{KEY_NOTES[n]}</div>'
            f'<div class="body" style="align-items:flex-start">{svg(540, H + 2, "".join(c[0] for c in cols))}</div>{foot(f"Page {page_no}")}</section>'), H


# ---------------------------------------------------------------- reference pages
REF_IV = [(2, "minor"), (2, "major"), (3, "minor"), (3, "major"), (4, "perfect"), (5, "perfect"), (6, "minor"), (6, "major"), (7, "minor"), (7, "major"), (8, "perfect")]


def iv_code(num, q):
    return {"minor": "m", "major": "M", "perfect": "P"}[q] + str(num)


REF_C = [upper_note("C4", "", n, q) for n, q in REF_IV]
REF_ROWS = [("REF-IV1", REF_IV[:6], REF_C[:6]), ("REF-IV2", REF_IV[6:], REF_C[6:])]
REF_LOW3 = ["C4", "F4", "G4", "D4"]                     # a third row: the same kind of interval (major 3rd) above other notes
REF_ROW3 = ("REF-IV3", [(3, "major")] * 4, [upper_note(lo, "", 3, "major") for lo in REF_LOW3])
REF_SC = [("C4", ""), ("G4", ""), ("F4", "")]
REF_TS = [("2/4", "q q"), ("3/4", "q q q"), ("4/4", "q q q q"), ("6/8", "dq dq")]
REF_NOTES_44 = [Nt("B4", "", "w"), Nt("C5", "", "h", True), Nt("D5", "", "h"), Nt("E5", "", "q")]
REF_NOTES_68 = [Nt("B4", "", "h", True), Nt("C5", "", "q", True)]


def ref_iv_row(pid, ivs, ups, y, s=8.4, lows=None):
    items = []
    for k, ((n, q), (p, a)) in enumerate(zip(ivs, ups)):
        if k:
            items.append(BAR)
        items += [Nt((lows or ["C4"] * 6)[k], "", "w"), Nt(p, a, "w")]
    f = build_row(items, 512 / s, final=False, maxscale=1.5)
    up, dn = ud([f], 5.0, 2.0)
    g, tx, ys = mk_row(pid, f, y, s, 14, up, dn, "row ref")
    cx = centers(f, s, tx, "n")
    out = [g]
    for k, (n, q) in enumerate(ivs):
        mid = (cx[2 * k] + cx[2 * k + 1]) / 2
        by = ys + dn * s
        out.append(ftext(mid, by + 12, iv_code(n, q), 13, OSW7, 700, "Oswald", "middle", cell=(mid - 40, by - 2, 80, 20), cls="rl", ident=pid, extra=f'data-i="{k}"'))
        out.append(ftext(mid, by + 24, iv_text(n, q), 8.5, SS6, 600, "Source Sans 3", "middle", fill="#333", cell=(mid - 46, by + 15, 92, 14), cls="rn", ident=pid, extra=f'data-i="{k}"'))
    return "".join(out), (up + dn) * s + 32


def table_html(head, rows, widths=None):
    th = "".join(f"<th>{h}</th>" for h in head)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table><tr>{th}</tr>{trs}</table>"


def ref_page(n, page_no):
    if n == 1:
        parts, y = [], 0.0
        parts.append(heading_rule(y + 12, "Every interval above C, from a minor 2nd to the octave"))
        y += 22
        for pid, ivs, ups in REF_ROWS:
            g, h = ref_iv_row(pid, ivs, ups, y)
            parts.append(g)
            y += h + 6
        parts.append(heading_rule(y + 12, "The same kind of interval above other notes: major 3rds"))
        y += 22
        g, h = ref_iv_row(REF_ROW3[0], REF_ROW3[1], REF_ROW3[2], y, 8.4, REF_LOW3)
        parts.append(g)
        y += h + 4
        body = svg(540, y, "".join(parts))
        rows = [(f"<b>{ORD[n_]}</b>", " or ".join(f"{q} {ORD[n_]}" for q in ("minor", "major") if (n_, q) in IV_SEMIS) if n_ not in (4, 5, 8) else f"perfect {ORD[n_]}",
                 " or ".join(str(IV_SEMIS[(n_, q)]) for q in ("minor", "major") if (n_, q) in IV_SEMIS) if n_ not in (4, 5, 8) else str(IV_SEMIS[(n_, "perfect")]))
                for n_ in (2, 3, 4, 5, 6, 7, 8)]
        return (f'<section class="page doc t" data-ref="1"><div class="rule"><h1>Reference: Intervals</h1>'
                f'<div class="l" style="font-size:12.5pt">Count the letters for the number · count the half steps for the kind</div></div>'
                f'<div style="margin-top:2pt">{body}</div>'
                f'<div class="cols"><div><h2>Step 1: the number</h2><p>Count the lower note as <b>1</b>, then every line and space up to the higher note. '
                f'C up to E is C D E, so it is a <b>3rd</b>. The octave is the same letter, 8 notes up.</p>'
                f'<h2>Step 2: the kind</h2><p>Count the <b>half steps</b> (from one key on a keyboard to the very next key, black or white). '
                f'The half steps tell you if a 2nd, 3rd, 6th or 7th is <b>minor</b> (smaller) or <b>major</b> (one half step bigger). '
                f'4ths, 5ths and octaves are <b>perfect</b>.</p>'
                f'<p class="small">M = major, m = minor, P = perfect. This set uses only these intervals; every interval is measured up from the lower note.</p>'
                f'<h2>Worked example</h2><p>C up to A: count C D E F G A, so it is a <b>6th</b>. C to A is 9 half steps, so it is a <b>major 6th</b>. '
                f'C up to A-flat is 8 half steps: a <b>minor 6th</b>.</p></div>'
                f'<div><h2>Names and half steps</h2>{table_html(["Number", "Name", "Half steps"], rows)}</div></div>'
                f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')
    if n == 2:
        parts, y = [], 0.0
        parts.append(heading_rule(y + 12, "The major scale pattern: W W H W W W H"))
        y += 26
        s = 8.2
        for k, t in enumerate(REF_SC):
            pid = f"REF-SC{k + 1}"
            f = build_row(scale_items(t), 440 / s, final=True, maxscale=1.5)
            up, dn = ud([f], 5.0, 2.0)
            g, tx, ys = mk_row(pid, f, y, s, 96, up, dn, "row ref")
            cx = centers(f, s, tx, "n")
            nm = kname((t[0][0], t[1])).rsplit(" ", 1)
            parts.append(ftext(26, ys - 2 * s - 2, nm[0], 14, OSW7, 700, "Oswald", "start", cell=(22, ys - 2 * s - 18, 66, 40), cls="lab", ident=pid))
            parts.append(ftext(26, ys - 2 * s + 14, nm[1], 14, OSW7, 700, "Oswald", "start", cell=(22, ys - 2 * s - 18, 66, 40), cls="lab", ident=pid))
            parts.append(g)
            by = ys + dn * s
            for i in range(7):
                st = step_of(SC[t][i], SC[t][i + 1])
                mx = (cx[i] + cx[i + 1]) / 2
                parts.append(ftext(mx, by + 13, st, 13, OSW7, 700, "Oswald", "middle", cell=(mx - 12, by, 24, 18), cls="rl", ident=pid, extra=f'data-i="{i}"'))
            lt, lh = under_letters(pid, cx, [str(d) for d in range(1, 9)], by + 14, 9.5, cls="rd", cellw=24, weight=500, fill="#555")
            parts.append(lt)
            y += (up + dn) * s + 14 + lh + 14
        body = svg(540, y, "".join(parts))
        trs = [(f"<b>{kname((t[0][0], t[1]))}</b>", names_of(SC[t]), "none" if not KEYN[(t[0][0], t[1])] else " ".join(say(p, a) for p, a in sig_pitches(KEYN[(t[0][0], t[1])])))
               for t in SCALES]
        return (f'<section class="page doc t" data-ref="2"><div class="rule"><h1>Reference: The Major Scale</h1>'
                f'<div class="l" style="font-size:12.5pt">Eight notes, one letter each · whole steps (W) and half steps (H) · the numbers are the scale degrees</div></div>'
                f'<div style="margin-top:2pt">{body}</div>'
                f'<div class="cols"><div><h2>Whole step and half step</h2><p>A <b>half step</b> (H) is the distance to the very next key on a keyboard, black or white. '
                f'A <b>whole step</b> (W) is two half steps. Every major scale goes <b>W W H W W W H</b>: the two half steps sit between degrees 3 and 4 and degrees 7 and 8.</p>'
                f'<p>Use each letter once, in order. When the pattern needs it, add a <b>sharp</b> or <b>flat</b> to the note, never a different letter.</p></div>'
                f'<div><h2>The six scales in this set</h2>{table_html(["Scale", "Notes", "Sharps or flats"], trs)}</div></div>'
                f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')
    if n == 3:
        parts, y = [], 0.0
        s = 10.5
        for pid, key, lab, order in (("REF-SH", 7, "Order of sharps", "F C G D A E B"), ("REF-FL", -7, "Order of flats", "B E A D G C F")):
            parts.append(heading_rule(y + 12, f"{lab}: {order}"))
            y += 22
            f = build_row([], 12, key=key, final=False, minw=14.5)
            up, dn = ud([f], 5.0, 2.0)
            g, tx, ys = mk_row(pid, f, y, s, 14, up, dn, "row ref")
            parts.append(g)
            by = ys + dn * s
            letters = [p[0] for p, _ in sig_pitches(key)]
            for i, (kx, ch) in enumerate(zip(f.ksx, letters)):
                cx_ = tx + s * kx
                parts.append(ftext(cx_, by + 13, ch, 12.5, OSW7, 700, "Oswald", "middle", cell=(cx_ - 6, by, 12, 18), cls="rl", ident=pid, extra=f'data-i="{i}"'))
            y += (up + dn) * s + 30
        parts.append(heading_rule(y + 12, "The seven keys in this set (up to 3 sharps or flats)"))
        y += 26
        cs, cwid = 7.2, 128
        for i, t in enumerate(KEYS):
            pid = f"REF-K{i + 1}"
            f = build_row([], 12, key=KEYN[t], final=False, minw=9.0)
            col, rowi = i % 4, i // 4
            x0 = col * 136 + 6
            yy = y + rowi * 98
            up, dn = 6.4, 2.0
            g, tx, ys = mk_row(pid, f, yy, cs, x0, up, dn, "row ref")
            parts.append(g)
            lab = f"{kname(t)}: " + ("no sharps or flats" if KEYN[t] == 0 else f"{abs(KEYN[t])} {'sharp' if KEYN[t] > 0 else 'flat'}{'s' if abs(KEYN[t]) > 1 else ''}")
            parts.append(ftext(x0, ys + dn * cs + 12, lab, fit_size(lab, SS6, 126, 10, 7.5), SS6, 600, "Source Sans 3", "start", cell=(x0 - 4, ys + dn * cs, 130, 16), cls="rk", ident=pid))
        y += 2 * 98 - 10
        body = svg(540, y, "".join(parts))
        return (f'<section class="page doc t" data-ref="3"><div class="rule"><h1>Reference: Key Signatures</h1>'
                f'<div class="l" style="font-size:12.5pt">The sharps or flats at the start of a staff tell you the key · drawn here on the treble staff</div></div>'
                f'<div style="margin-top:2pt">{body}</div>'
                f'<div class="cols"><div><h2>Finding the key</h2><ul><li><b>No sharps or flats:</b> C major.</li>'
                f'<li><b>Sharps:</b> go <b>up a half step</b> from the last sharp. One sharp (F#) is G major; two sharps (F# C#) is D major.</li>'
                f'<li><b>Flats:</b> the key is the <b>next-to-last flat</b>. Flats B-flat and E-flat: the next-to-last is B-flat, so B-flat major. One flat is F major.</li></ul></div>'
                f'<div><h2>Remember the order</h2><p>Sharps: <b>F</b>ather <b>C</b>harles <b>G</b>oes <b>D</b>own <b>A</b>nd <b>E</b>nds <b>B</b>attle.</p>'
                f'<p>Flats are the same order backwards: <b>B</b>attle <b>E</b>nds <b>A</b>nd <b>D</b>own <b>G</b>oes <b>C</b>harles’s <b>F</b>ather.</p>'
                f'<p class="small">The worksheets stay within 3 sharps or 3 flats. The sharps and flats always sit on the same lines and spaces of the treble staff.</p></div></div>'
                f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')
    # n == 4
    parts, y = [], 0.0
    s = 7.2
    parts.append(heading_rule(y + 12, "Four time signatures, one bar each"))
    y += 22
    for i, (ts, toks) in enumerate(REF_TS):
        pid = f"REF-TS{i + 1}"
        items, bars = rhythm_items([toks], f"ref{i}", "d")
        f = build_row(items, 270 / s, ts=ts, final=True, maxscale=2.4)
        up, dn = ud([f], 5.0, 2.0)
        g, tx, ys = mk_row(pid, f, y, s, 14, up, dn, "row ref")
        parts.append(g)
        txt = f"{top_n(ts)} counts in each bar. A{'n' if ts == '6/8' else ''} {unit_word(ts)} note is 1 count."
        parts.append(ftext(300, ys - 2 * s + 4, txt, 11, SS6, 600, "Source Sans 3", "start", cell=(296, ys - 2 * s - 12, 240, 22), cls="rt", ident=pid))
        y += (up + dn) * s + 8
    y += 4
    for pid, ts, notes, lab in (("REF-V1", "4/4", REF_NOTES_44, "In 4/4 (quarter note = 1 count)"), ("REF-V2", "6/8", REF_NOTES_68, "In 6/8 (eighth note = 1 count)")):
        parts.append(heading_rule(y + 12, lab))
        y += 22
        items = list(notes)
        if pid == "REF-V2":
            _bm[0] += 1
            items += [Nt(q, "", "e", False, _bm[0]) for q in ("D5", "C5", "E5")] + [Nt("B4", "", "q")]
        f = build_row(items, 500 / s, ts=ts, final=False, maxscale=3.4)
        up, dn = ud([f], 5.0, 2.0)
        g, tx, ys = mk_row(pid, f, y, s, 14, up, dn, "row ref")
        parts.append(g)
        cx = centers(f, s, tx, "n")
        by = ys + dn * s
        lbls = ref_value_labels(items, ts)
        for k, (idx, name, cnt) in enumerate(lbls):
            parts.append(ftext(cx[idx], by + 12, cnt, 13, OSW7, 700, "Oswald", "middle", cell=(cx[idx] - 36, by - 2, 72, 20), cls="rl", ident=pid, extra=f'data-i="{k}"'))
            parts.append(ftext(cx[idx], by + 24, name, 8.5, SS6, 600, "Source Sans 3", "middle", fill="#333", cell=(cx[idx] - 46, by + 15, 92, 14), cls="rn", ident=pid, extra=f'data-i="{k}"'))
        y += (up + dn) * s + 30
    body = svg(540, y, "".join(parts))
    return (f'<section class="page doc t" data-ref="4"><div class="rule"><h1>Reference: Time Signatures</h1>'
            f'<div class="l" style="font-size:12.5pt">The top number counts the beats in a bar · the bottom number says which note gets one count</div></div>'
            f'<div style="margin-top:2pt">{body}</div>'
            f'<div class="cols"><div><h2>What the numbers mean</h2><p>The <b>top number</b> is how many counts fill each bar. The <b>bottom number</b> names the note that gets one count: '
            f'<b>4</b> is a quarter note and <b>8</b> is an eighth note.</p>'
            f'<p><b>6/8</b> is a compound time signature: six eighth notes in a bar, usually felt as <b>2 big beats</b>, each a dotted quarter note (3 eighth notes).</p></div>'
            f'<div><h2>Do the bars add up?</h2><p>Add the note values in a bar. A bar is <b>complete</b> when the total equals the top number. A dot adds half the note’s value: '
            f'a dotted half note in 4/4 is 2 + 1 = 3 counts.</p>'
            f'<p class="small">Eighth notes are joined by a beam. In 6/8 a beamed group of three eighth notes is 3 counts.</p></div></div>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


NOTE_NAMES = {("w", False): "whole note", ("h", False): "half note", ("q", False): "quarter note", ("h", True): "dotted half note", ("q", True): "dotted quarter note"}


def ref_value_labels(items, ts):
    """[(index of the note under which the label sits, name, counts text)]: one label per note, or one per beamed group (under its middle note)."""
    out, i = [], 0
    while i < len(items):
        it = items[i]
        if it.bm:
            grp = [k for k in range(len(items)) if items[k] is not BAR and not isinstance(items[k], Slot) and items[k].bm == it.bm]
            tot = sum((counts_of(items[k], ts) for k in grp), Fr(0))
            out.append((grp[len(grp) // 2], f"{len(grp)} eighth notes", f"{int(tot)} counts"))
            i = grp[-1] + 1
            continue
        c = counts_of(it, ts)
        out.append((i, NOTE_NAMES[(it.dur, it.dot)], f"{int(c)} count{'s' if c != 1 else ''}"))
        i += 1
    return out


# ---------------------------------------------------------------- the "I can" page
CAN_LIST = [("2nd–8ve", "I can count the number of an interval from the lines and spaces"), ("m · M · P", "I can name an interval as major, minor or perfect"),
            ("W W H", "I can build a major scale with the pattern W W H W W W H"), ("F# · Bb", "I can use sharps and flats to spell a major scale"),
            ("#  ·  b", "I can name the major key from a key signature (up to 3 sharps or flats)"), ("F C G D", "I can draw a key signature in the right order on the staff"),
            ("4/4", "I can say what the top and bottom numbers of a time signature mean"), ("= 6", "I can add up the counts in a bar, including in 6/8")]


def can_page(page_no):
    out = []
    RW = 58
    for cx, lab in ((386, "not yet"), (441, "getting there"), (505, "got it")):
        out.append(text(cx, 12, lab, 9.5, 500, anchor="middle", fill="#444", upper=True, extra='letter-spacing="0.1em"'))
    for i, (icon, label) in enumerate(CAN_LIST):
        y = 20 + i * RW
        out.append(f'<rect x="1" y="{y}" width="90" height="{RW - 6}" rx="7" fill="{ACCENT}" stroke="#000" stroke-width="1.3"/>')
        out.append(ftext(46, y + (RW - 6) / 2 + OSW7.capsize(15) / 2, icon, 15 if len(icon) < 8 else 13.5, OSW7, 700, "Oswald", "middle", cell=(1, y, 90, RW - 6), cls="cicon", ident=f"CAN-{i}"))
        out.append(ftext(104, y + RW / 2 - 1, label, fit_size(label, SS6, 262, 11.5, 8.5), SS6, 600, "Source Sans 3", "start", cell=(96, y, 278, RW - 6), cls="can", ident=f"CAN-{i}"))
        for cx in (386, 441, 505):
            out.append(f'<rect x="{cx - 11}" y="{y + RW / 2 - 14}" width="22" height="22" rx="4" fill="#fff" stroke="#000" stroke-width="1.4"/>')
    H = 20 + len(CAN_LIST) * RW
    return (f'<section class="page" data-can="1">{top("My music theory: I can…", "I CAN", "Music theory")}{NAME}'
            f'<div class="how">Color or tick one box for each line. Come back to this page after each section and after the check.</div>'
            f'<div class="body"><div>{svg(540, H + 2, "".join(out))}</div></div>'
            f'<div class="how" style="text-align:center;margin-bottom:6pt"><b>Section 1</b> ☐ &nbsp; <b>Section 2</b> ☐ &nbsp; <b>Section 3</b> ☐ &nbsp; <b>Section 4</b> ☐ &nbsp; <b>Check score</b> ___ / {AS_POINTS}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- teacher, thank-you and terms pages
def pr(a, b):
    return f"{a}–{b}" if a != b else str(a)


def teacher_page(page_no):
    rg = ranges()
    S = {n: (pg("sheet", ids[0]), pg("sheet", ids[-1])) for n, ids in SEC_SHEETS.items()}
    rows = [("Teacher page", "2", "how to use, grade guide"),
            ("Reference pages", rg["refs"], "intervals, major scale, key signatures, time signatures"),
            ("Section 1", pr(*S[1]), "4 sheets: intervals"),
            ("Section 2", pr(*S[2]), "4 sheets: major scales"),
            ("Section 3", pr(*S[3]), "4 sheets: key signatures"),
            ("Section 4", pr(*S[4]), "4 sheets: time signatures"),
            ("Mixed check", str(pg("sheet", "AS")), f"{AS_POINTS} points"),
            ("“I can” checklist", str(pg("can")), "student self-check"),
            ("Answer keys", rg["keys"], "all 16 worksheets and the check"),
            ("Thank you, terms", pr(pg("thanks"), pg("terms")), "license, credits, rating")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    sheets = "".join(f"<li><b>{SECTIONS[n]}:</b> " + ", ".join(sheet_label(i) for i in ids) + ".</li>" for n, ids in SEC_SHEETS.items())
    return (f'<section class="page doc s"><div class="rule"><h1>Teacher Page: How to Use</h1>'
            f'<div class="l" style="font-size:12.5pt">{TITLE} {SUBTITLE} · grades 5–8 · {rg["total"]} pages · 16 worksheets, a check and answer keys</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2>'
            f'<p>Four short sections of music theory practice on the treble staff: intervals, major scales, key signatures and time signatures. '
            f'Every staff, clef, note, accidental, key signature and time signature is drawn in standard notation, and every answer on the keys matches what is drawn.</p>'
            f'<h2>The worksheets</h2><ul>{sheets}</ul>'
            f'<h2>What is covered</h2><ul>'
            f'<li><b>Intervals:</b> 2nd to octave, major, minor and perfect only (no augmented or diminished).</li>'
            f'<li><b>Scales:</b> the major scales of C, G, D, F, B-flat and E-flat, with sharps and flats written in.</li>'
            f'<li><b>Key signatures:</b> up to 3 sharps or 3 flats (the reference page shows all seven in order).</li>'
            f'<li><b>Time signatures:</b> 2/4, 3/4, 4/4 and 6/8, with whole, dotted half, half, quarter and dotted quarter notes and beamed eighth notes.</li></ul>'
            f'<h2>A routine that works</h2><ol>'
            f'<li>Read the reference page for the section with the class (pages {rg["refs"]}).</li>'
            f'<li>Do the first sheet together, then the others in pairs or alone.</li>'
            f'<li>Use the mixed check (page {pg("sheet", "AS")}) to see who is ready to move on.</li></ol>'
            f'</div><div>'
            f'<h2>What’s inside ({rg["total"]} pages)</h2><table><tr><th>Part</th><th>Pages</th><th>Contents</th></tr>{trs}</table>'
            f'<h2>Which grade</h2><ul>'
            f'<li><b>Grades 5–6:</b> sections 1 and 4 with the reference pages open, teacher-led.</li>'
            f'<li><b>Grades 7–8:</b> all four sections, then the check as a quick assessment for band, orchestra and choir students.</li></ul>'
            f'<h2>Scoring the check</h2><p>The check (page {pg("sheet", "AS")}) is {AS_POINTS} points, one for each question. The answer key is on page {pg("key", 4)}.</p>'
            f'<h2>Counting in the time signature sheets</h2><p>One count is the note named by the bottom number: a quarter note in 2/4, 3/4 and 4/4 and an eighth note in 6/8 (so a dotted quarter note is 3 counts).</p>'
            f'<h2>Standards</h2><p>Supports reading and identifying the elements of notation (National Core Arts Standards, Music, MU:Pr4.2, grades 5–8).</p>'
            f'<p class="small">Treble clef only. Prints well in black and white. No songs, lyrics or copyrighted characters.</p>'
            f'</div></div><div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


def thanks_page(page_no):
    items = [Nt("C4", "", "w"), Nt("D4", "", "w"), Nt("E4", "", "w"), Nt("F4", "", "w"), Nt("G4", "", "w")]
    f = build_row(items, 330 / 9.5, key=0, final=True, maxscale=1.5)
    up, dn = ud([f], 5.0, 2.0)
    g, tx, ys = mk_row("THX-1", f, 0, 9.5, 100, up, dn, "row thanks")
    decos = svg(540, (up + dn) * 9.5 + 2, g, "display:block;margin:6pt auto 0")
    return (f'<section class="page doc xl" data-thanks="1"><div class="rule"><h1>Thank you!</h1>'
            f'<div class="l" style="font-size:14pt">Please rate this resource</div></div>'
            f'<p>Thank you for choosing {TITLE} {SUBTITLE}. I hope your students are naming intervals, building scales and reading key and time signatures with confidence.</p>'
            f'{decos}'
            f'<h2>Please leave a rating</h2><p>Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.</p>'
            f'<ol><li>Open My Purchases on Teachers Pay Teachers.</li><li>Find this resource and choose Leave a Rating.</li>'
            f'<li>Choose your stars and add a sentence about how it went with your students.</li></ol>'
            f'<h2>Where to go next</h2><ul><li>Repeat a sheet from each section as a warm-up at the start of a lesson.</li>'
            f'<li>Use the “I can” page (page {pg("can")}) after each section to see who needs another look.</li>'
            f'<li>Re-use the mixed check (page {pg("sheet", "AS")}) at the end of the year to see how far students have come.</li></ul>'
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
CARD_W, CARD_H, CARD_K = 300, 150, 1.2
CARD_S = 9.0
HERO_CARDS = [dict(id="CV-1", tag="Section 1", name="Intervals", pos=(0, 0), rot=-2.5, cap="major 3rd", items=[Nt("C4", "", "w"), Nt("E4", "", "w")], key=0, ts=None, final=False),
              dict(id="CV-2", tag="Section 3", name="Key signatures", pos=(0, 204), rot=2.0, cap="D major", items=[], key=2, ts=None, final=False),
              dict(id="CV-3", tag="Section 4", name="Time signatures", pos=(376, 204), rot=-2.0, cap="6/8: 6 counts", items=None, key=0, ts="6/8", final=True)]
for _c in HERO_CARDS:
    if _c["items"] is None:
        _c["items"], _ = rhythm_items(["dq dq"], "cv", "d")


def hero_fig(c):
    return build_row(c["items"], (CARD_W - 40) / CARD_S, key=c["key"], ts=c["ts"], final=c["final"], maxscale=3.0, minw=(CARD_W - 40) / CARD_S)


def hero_card(c, x, y, rot, k=CARD_K):
    f = hero_fig(c)
    up, dn = ud([f], 5.0, 2.0)
    g, tx, ys = mk_row(c["id"], f, 34, CARD_S, 20, up, dn, "row card")
    cap_y = ys + dn * CARD_S
    card_name = text(CARD_W - 14, 25, c["name"], 11, 500, anchor="end", fill="#444", upper=True, extra='letter-spacing="0.1em"')
    return (f'<g transform="translate({x} {y}) rotate({rot} {CARD_W * k / 2} {CARD_H * k / 2}) scale({k})">'
            f'<rect x="0" y="0" width="{CARD_W}" height="{CARD_H}" rx="12" fill="#fff" stroke="#000" stroke-width="2.2"/>'
            f'{pill(14, 10, c["tag"], 11)}'
            f'{card_name}'
            f'{g}'
            f'{ftext(150, cap_y + 14, c["cap"], 15, OSW7, 700, "Oswald", "middle", cell=(20, cap_y, 260, 22), cls="cc", ident=c["id"])}</g>')


def hero_svg(width_css):
    W, H = 376 + CARD_W * CARD_K, 204 + CARD_H * CARD_K
    boxes = []
    for i, (lab, big, size0) in enumerate((("Major scale", "W W H W W W H", 40), ("Order of sharps", "F C G D A E B", 36))):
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
            f'<div class="ctitle"><div class="a">INTERVALS · SCALES · KEY AND TIME SIGNATURES</div><div class="b">MUSIC THEORY</div><div class="b2">PRACTICE SET · GRADES 5–8</div>'
            f'<div class="c">Worksheets with answer keys · treble clef</div></div>'
            f'<div class="cband">4 sections <em>·</em> 16 worksheets <em>·</em> a mixed check <em>·</em> answer keys <em>·</em> {rg["total"]} pages</div></section>')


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
        return ref_page(item[1], n)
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


PREVIEW_PICKS = [("sheet", "1B"), ("sheet", "2C"), ("sheet", "3A"), ("sheet", "4C")]


def preview_pages():
    return [render_page(p, watermark=True) for p in PREVIEW_PICKS]


# ---------------------------------------------------------------- square images (2000 x 2000)
def cover_square():
    rg = ranges()
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="panel2" style="margin-top:12px;height:470px"><div style="width:740px;margin-top:0px">{hero_svg("100%")}</div>'
        f'<div class="rib" style="left:26px;bottom:-14px;font-size:30px;padding:7px 14px 8px;transform:rotate(-2deg)">{rg["total"]} pages</div>'
        f'<div class="rib" style="right:26px;bottom:-14px;font-size:30px;padding:7px 14px 8px;transform:rotate(1.5deg)">Answer keys included</div></div>'
        f'<div class="hd" style="font-size:41px;margin-top:66px">Intervals · Scales · Key and Time Signatures</div>'
        f'<div class="hd" style="font-size:122px;margin-top:6px">Music Theory</div>'
        f'<div class="hd" style="font-size:60px;margin-top:6px">Practice Set · Grades 5–8</div>'
        f'<div class="sub" style="font-size:28px;margin-top:10px">16 worksheets · treble clef · print and go</div>'
        f'<div class="band">4 sections <em>·</em> 16 worksheets <em>·</em> a mixed check <em>·</em> answer keys</div></div>')


def crop_tile(src, w, h, wmsize=70, wm_on=True):
    """A page shown cropped to its top part inside a bordered box of w x h px."""
    sw = f'<div class="swm" style="font-size:{wmsize}px">PREVIEW</div>' if wm_on else ""
    return (f'<div class="shot" style="width:{w}px;height:{h}px"><img src="{src}" style="width:100%;height:auto">{sw}</div>')


def preview_square_1(imgs):
    labs = [("Section 1", "Intervals", "4 worksheets"), ("Section 2", "Major scales", "4 worksheets"), ("Section 3", "Key signatures", "4 worksheets"), ("Section 4", "Time signatures", "4 worksheets")]
    tiles = "".join(f'<div style="width:212px">{crop_tile(src, 212, 300, 52)}<div class="lbl" style="font-size:24px">{a}<span style="font-size:20px;font-weight:700;text-transform:uppercase">{b}</span><span>{c}</span></div></div>'
                    for src, (a, b, c) in zip(imgs, labs))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:72px;margin-top:20px">4 sections of theory</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Intervals, scales, key signatures and time signatures</div>'
        f'<div style="display:flex;gap:26px;margin-top:90px;align-items:flex-start;width:930px;justify-content:center">{tiles}</div>'
        f'<div class="band">16 worksheets <em>·</em> 2nd to octave <em>·</em> 6 major scales <em>·</em> 2/4 3/4 4/4 6/8</div></div>')


def preview_square_2(img1, img2):
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:70px;margin-top:20px">Worksheet and answer key</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Every worksheet has its answers on a key page</div>'
        f'<div style="display:flex;gap:56px;margin-top:36px;align-items:flex-start;width:900px;justify-content:center">'
        f'<div style="width:410px"><div class="shot"><img src="{img1}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div class="lbl">The missing scale degree<span>Draw the note, add the sharp or flat</span></div></div>'
        f'<div style="width:410px"><div class="shot"><img src="{img2}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div class="lbl">Answer key<span>Drawn scales, with the missing note marked</span></div></div></div>'
        f'<div class="band">16 worksheets <em>·</em> 4 answer key pages <em>·</em> no prep</div></div>')


def preview_square_3(imgs):
    rg = ranges()
    labels = [("Teacher page", "how to use, grade guide"), ("Reference pages", "4 pages: one per topic"), ("Key signatures", "name it and draw it"),
              ("Mixed check", f"{AS_POINTS} points"), ("“I can” checklist", "student self-check"), ("Answer keys", "4 pages")]
    tiles = "".join(f'<div style="width:236px"><div class="shot"><img src="{src}"></div><div class="lbl" style="margin-top:12px">{a}<span>{b}</span></div></div>'
                    for src, (a, b) in zip(imgs, labels))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:16px">Everything you need</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Reference pages, a check, a checklist and answer keys</div>'
        f'<div style="position:relative;display:flex;flex-wrap:wrap;gap:22px 34px;width:880px;margin-top:30px;justify-content:center">{tiles}'
        f'<div class="swm" style="font-size:140px">PREVIEW</div></div>'
        f'<div class="band">{rg["total"]} pages <em>·</em> answer keys <em>·</em> print and go</div></div>')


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
    return f"""Students can name the notes but get lost on intervals, scales, key signatures and time signatures? These 16 no-prep music theory worksheets give grade 5-8 students focused practice on each topic, with a reference page for every topic, a mixed 10-point check and answer keys. Every staff, note, sharp, flat, key signature and time signature is drawn in standard notation on the treble staff, so students read real notation instead of guessing from a list, and you can see at once who is ready to move on.

WHAT'S INCLUDED ({n} pages, PDF, US Letter)
• Cover page (1 page)
• Teacher page: how to use, grade guide, scoring (1 page)
• Reference pages: intervals, the major scale, key signatures, time signatures (4 pages)
• Section 1, Intervals: Count the Interval, Name the Interval, Draw the Note Above, Intervals Mixed Practice (4 pages)
• Section 2, Major scales: Build the Major Scale, Whole Steps and Half Steps, The Missing Scale Degree, Spell the Scale (4 pages)
• Section 3, Key signatures: Name the Major Key, Draw the Key Signature, Count the Sharps and Flats, Key Signatures Mixed Practice (4 pages)
• Section 4, Time signatures: What the Numbers Mean, Count the Beats, Add the Time Signature, Do the Bars Add Up? (4 pages)
• Mixed check: {AS_POINTS} points across all four sections (1 page)
• "I can" checklist for students (1 page)
• Answer keys for all 16 worksheets and the check, with drawn answers (4 pages)
• Thank-you and please-rate page (1 page)
• Terms of use (1 page)

WHAT IS COVERED
• Intervals: 2nd to octave, major, minor and perfect only, counted by letters and half steps
• Major scales: C, G, D, F, B-flat and E-flat, built with sharps and flats and the pattern W W H W W W H
• Key signatures: up to 3 sharps or 3 flats on the treble staff (the reference page shows all seven in order)
• Time signatures: 2/4, 3/4, 4/4 and 6/8, with whole, dotted half, half, quarter and dotted quarter notes and beamed eighth notes

HOW IT WORKS
Students read the notation on each sheet and write or draw their answers in the boxes and on the staves. Each section builds from counting and naming to drawing, and the mixed practice sheets and the check pull the four topics together. The "I can" page lets students rate themselves, and the answer keys show every drawn answer, so marking takes minutes.

• Grades 5-8: general music, band, orchestra and choir
• Non-seasonal: works all year
• Prints well in black and white
• No songs, lyrics or copyrighted characters

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.
"""


def upload_md():
    rg = ranges()
    n = rg["total"]
    return f"""# UPLOAD: Music Theory Practice Set (TpT 119)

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

5th, 6th, 7th, 8th (`5th-grade`, `6th-grade`, `7th-grade`, `8th-grade` in tpt.json).

## 4. Subjects and tags

- Subject: Music
- Tags: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Resource type

- Worksheets
- Printables
- Activities

(`tools/tpt.js` does not set resource type; pick these by hand if TpT asks.)

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Pr4.2 (reading and identifying elements of notation), grades 5-8. Leave blank if unsure.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. The {n}-page single sits inside the $4.50-6.50 classroom-single band.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): Section 1 name the interval, Section 2 the missing scale degree, Section 3 name the major key, Section 4 add the time signature.

## 9. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Run `node tools/tpt.js publish tpt/119-music-theory-practice-set --dry-run` first to confirm the tags and the "Other Digital Goods - No Physical Media" tax code.
- [ ] No "Part of the ... Bundle" line: no bundle exists. Add a bundle line only when one does.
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
    shots = {"s1": ("sheet", "1B"), "s2": ("sheet", "2C"), "s3": ("sheet", "3A"), "s4": ("sheet", "4C"), "k2": ("key", 2)}
    for name, key in shots.items():
        pdf_png(PDF, ix[key], name, 120)
    for name, key in (("t_teacher", ("teacher",)), ("t_ref", ("ref", 3)), ("t_ks", ("sheet", "3B")), ("t_as", ("sheet", "AS")), ("t_can", ("can",)), ("t_k4", ("key", 4))):
        pdf_png(PDF, ix[key if len(key) > 1 else key[0]], name, 90)
    sq = [write("cover.html", cover_square()), write("p1.html", preview_square_1(["s1.png", "s2.png", "s3.png", "s4.png"])),
          write("p2.html", preview_square_2("s2.png", "k2.png")),
          write("p3.html", preview_square_3(["t_teacher.png", "t_ref.png", "t_ks.png", "t_as.png", "t_can.png", "t_k4.png"]))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(len(plan())), f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"built {PDF} ({len(plan())} pages), {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")


# ---------------------------------------------------------------- checks: helpers
BLANK_OK = set()          # filled in below, once the page plan is known
KEY_PAGES = None


def texts_for(h, cls, pid):
    return [attrs(m) for m in re.findall(rf'<text class="{cls}" data-id="{re.escape(pid)}"([^>]*)>', h)]


def printed(h, pid, cls="nl"):
    return sorted(texts_for(h, cls, pid), key=lambda a: int(a.get("data-i", "0")))


def els_text(h, cls):
    return [attrs(m) for m in re.findall(rf'<text class="{cls}"([^>]*)>', h)]


def one_row(h, pid, cls="row"):
    gs = [(g, i) for g, i in groups(h, cls) if g["data-pid"] == pid]
    return gs[0] if len(gs) == 1 else None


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
    for m in re.finditer(r'<rect class="(\w+)"([^>]*)/>', inner):
        a = attrs(m.group(2))
        pad = 0.07 if m.group(1) in ("gp", "tsbox") else 0.0
        ext(float(a["x"]) - pad, float(a["y"]) - pad, float(a["x"]) + float(a["width"]) + pad, float(a["y"]) + float(a["height"]) + pad)
    for m in re.finditer(r'<text class="\w+"([^>]*)>', inner):
        a = attrs(m.group(1))
        x0, y0, x1, y1, _ = gbox(int(a["data-cp"], 16))
        ext(float(a["x"]) + x0, float(a["y"]) - y1, float(a["x"]) + x1, float(a["y"]) - y0)
    return b


def exp_items(items):
    """What a drawn row built from `items` must read back as: the notes and bar lines in order (empty slots are not drawn)."""
    out = []
    for it in items:
        if it is BAR:
            out.append(("|",))
        elif isinstance(it, Slot):
            continue
        else:
            out.append(("n", it.p, it.acc, it.beats()))
    return out


def exp_groups(items):
    notes = [it for it in items if it is not BAR and not isinstance(it, Slot)]
    grp, cur = [], []
    for k, n in enumerate(notes):
        if n.bm and cur and notes[cur[-1]].bm == n.bm:
            cur.append(k)
        elif n.bm:
            if len(cur) > 1:
                grp.append(cur)
            cur = [k]
        else:
            if len(cur) > 1:
                grp.append(cur)
            cur = []
    if len(cur) > 1:
        grp.append(cur)
    return grp


def row_errors(h, pid, label, items, key=0, ts=None, cls="row"):
    """Find drawn staff `pid`, decode it from its coordinates and compare with what it was built from. Returns (errors, info, group)."""
    hit = one_row(h, pid, cls)
    if not hit:
        return [f"{label}: staff {pid} not drawn exactly once"], None, None
    g, inner = hit
    errs = zone_errors(g, label)
    info, e2 = decode_row(g, inner)
    errs += [f"{label}: {e}" for e in e2]
    if info is None:
        return errs, None, g
    lb = local_bb(inner)
    s = float(g["data-s"])
    tx, ty = float(g["data-tx"]), float(g["data-ty"])
    bb = [tx + s * lb[0], ty + s * lb[1], tx + s * lb[2], ty + s * lb[3]]
    if any(abs(a - float(c)) > 0.05 for a, c in zip(bb, g["data-bb"].split(","))):
        errs.append(f"{label}: recorded box does not match the drawn elements")
    if info["items"] != exp_items(items):
        errs.append(f"{label}: drawing reads as {info['items']}, built from {exp_items(items)}")
    if info["groups"] != exp_groups(items):
        errs.append(f"{label}: beam groups {info['groups']}, expected {exp_groups(items)}")
    if info["key"] != sig_pitches(key):
        errs.append(f"{label}: key signature reads {info['key']}, expected {sig_pitches(key)}")
    if info["ts"] != ts:
        errs.append(f"{label}: time signature reads {info['ts']}, expected {ts}")
    if len(info["slots"]) != sum(isinstance(i, Slot) for i in items):
        errs.append(f"{label}: wrong number of empty slots")
    if float(g["data-scale"]) < 0.85:
        errs.append(f"{label}: notes squeezed (spacing scale {g['data-scale']} < 0.85)")
    return errs, info, g


def head_cx(g, info):
    """Page x of each head centre (each head's own glyph width)."""
    s, tx = float(g["data-s"]), float(g["data-tx"])
    return [tx + s * (n[3] + w / 2) for n, w in zip(info["notes"], info["hw"])]


def slot_cx(g, info):
    s, tx = float(g["data-s"]), float(g["data-tx"])
    return [tx + s * c for c in info["slots"]]


def boxes(h, pid):
    return sorted((a for a in els(h, "rect", "blank") if a["data-id"] == pid), key=lambda a: int(a["data-i"]))


def box_errors(h, pid, label, n, cxs=None, tol=0.6):
    errs = []
    bx = boxes(h, pid)
    if len(bx) != n or [int(b["data-i"]) for b in bx] != list(range(n)):
        errs.append(f"{label}: {len(bx)} answer boxes, expected {n}")
        return errs
    for k, b in enumerate(bx):
        if float(b["width"]) < 14 or float(b["height"]) < 14:
            errs.append(f"{label}: answer box smaller than 14pt")
        if abs(float(b["data-cx"]) - (float(b["x"]) + float(b["width"]) / 2)) > 0.05:
            errs.append(f"{label}: box centre attribute wrong")
        if cxs is not None and abs(float(b["data-cx"]) - cxs[k]) > tol:
            errs.append(f"{label}: answer box {k + 1} is not centred where it should be")
    xs = sorted((float(b["x"]), float(b["width"])) for b in bx)
    for (a, wa), (b, _) in zip(xs, xs[1:]):
        if b - a - wa < 1.5 and cxs is not None:
            errs.append(f"{label}: two answer boxes are less than 1.5pt apart")
    return errs


def opts(h, pid):
    return sorted(((a["data-k"], int(a["data-i"])) for a in els(h, "rect", "opt") if a["data-id"] == pid), key=lambda t: t[1])


# ---------------------------------------------------------------- derivations from the drawing (independent of the builders)
def drawn_interval(p1, a1, p2, a2):
    """(number, semitones, name or None) of two drawn notes, lower first: number by counting letters, kind by half steps."""
    num = dia(p2) - dia(p1) + 1
    semi = midi(p2, a2) - midi(p1, a1)
    return num, semi, IV_BY_SEMIS.get((num, semi))


def upper_expected(lo, la, num, qual):
    """Arithmetic version: target midi = lower + half steps; letter by counting; accidental = the difference."""
    d = dia(lo) + num - 1
    p = LETTERS[d % 7] + str(d // 7)
    diff = midi(lo, la) + IV_SEMIS[(num, qual)] - midi(p, "")
    return p, {0: "", 1: "#", -1: "b"}[diff]


def spell_major(p, a):
    """Eight (pitch, acc) from a tonic by arithmetic on W W H W W W H."""
    out, m = [], midi(p, a)
    for k in range(8):
        d = dia(p) + k
        q = LETTERS[d % 7] + str(d // 7)
        diff = m + [0, 2, 4, 5, 7, 9, 11, 12][k] - midi(q, "")
        out.append((q, {0: "", 1: "#", -1: "b"}[diff]))
    return out


def key_of_sig(sig):
    """The major key whose scale alters exactly the letters in this signature (tried over every candidate tonic)."""
    want = {p[0]: a for p, a in sig}
    hits = []
    for L in LETTERS:
        for acc in ("", "#", "b"):
            try:
                alt = {q[0]: a for q, a in spell_major(L + "4", acc)[:7] if a}
            except KeyError:                  # a scale that needs a double sharp or flat: not a candidate
                continue
            if alt == want:
                hits.append((L, acc))
    return hits[0] if len(hits) == 1 else None


def sig_of_key(t):
    """Signature pitches drawn on the treble staff for key t: the altered letters, in the standard order, at the standard positions."""
    alt = {q[0]: a for q, a in spell_major(t[0] + "4", t[1])[:7] if a}
    if not alt:
        return []
    acc = set(alt.values())
    assert len(acc) == 1
    order = SHARPS_T if "#" in acc else FLATS_T
    out = [(p, alt[p[0]]) for p in order if p[0] in alt]
    return out


def counts_for(notes_info, ts):
    return [Fr(n[2]) * den_n(ts) / 4 for n in notes_info]


def bars_of(info):
    """[[note tuples (pitch, acc, beats)] per bar] from a decoded row."""
    bars, cur = [], []
    for it in info["items"]:
        if it[0] == "|":
            bars.append(cur)
            cur = []
        else:
            cur.append((it[1], it[2], it[3]))
    bars.append(cur)
    return bars


def derive_ts(bars, groups_, notes):
    """The time signature a set of complete bars implies (None if unclear)."""
    sums = {sum((b[2] for b in bar), Fr(0)) for bar in bars}
    if len(sums) != 1:
        return None
    s = sums.pop()
    if s in (2, 4):
        return f"{int(s)}/4"
    if s != 3:
        return None
    flat = [n for bar in bars for n in bar]
    comp = any(len(g) == 3 for g in groups_) or any(n[2] == Fr(3, 2) for n in flat)
    dh = any(n[2] == 3 for n in flat)
    if comp and dh:
        return None
    if comp:
        return "6/8"
    return None if dh else "3/4"


# ---------------------------------------------------------------- checks: every worksheet is decoded from its drawing and its answers derived from what is drawn
def lab_text(h, pid, cls="lab"):
    return " ".join(a["data-s"] for a in sorted(texts_for(h, cls, pid), key=lambda a: float(a["y"])) if a["data-s"] != "going down")


def pid_list(sid, n):
    return [f"{sid}-{i + 1}" for i in range(n)]


def derive_iv_pair(info):
    n = info["notes"]
    return drawn_interval(n[0][0], n[0][1], n[1][0], n[1][1])


def prompt_parse(txt):
    """'major 3rd above' -> (number, quality)."""
    q, rest = txt.split(" ", 1)
    o = rest.replace(" above", "")
    inv = {v: k for k, v in ORD.items()}
    return inv[o], q


def check_iv_cell(h, pid, label, d, mode, errs, ans, n_boxes=None):
    """mode num / name / draw. Returns nothing; fills ans[pid] with the answer derived from the drawing."""
    items = pair_items(d, mode)
    e_, info, g = row_errors(h, pid, label, items)
    errs += e_
    if info is None:
        return
    if mode in ("num", "name"):
        num, semi, nm = derive_iv_pair(info)
        if info["notes"][1][4] <= info["notes"][0][4]:
            errs.append(f"{label}: the second note must be higher")
        errs += box_errors(h, pid, label, 1)
        if mode == "num":
            if any(info["notes"][k][1] for k in (0, 1)):
                errs.append(f"{label}: counting sheet uses accidentals")
            ans[pid] = str(num)
        else:
            if nm is None:
                errs.append(f"{label}: the drawn interval is not major, minor or perfect ({num}, {semi} half steps)")
            else:
                ans[pid] = f"{nm} {ORD[num]}"
                if (num, nm) != (d["num"], d["q"]):
                    errs.append(f"{label}: drawn interval is {nm} {num}, built as {d['q']} {d['num']}")
    else:
        pr_ = texts_for(h, "pr", pid)
        if len(pr_) != 1 or len(info["slots"]) != 1:
            errs.append(f"{label}: needs one prompt and one empty slot")
            return
        n_, q_ = prompt_parse(pr_[0]["data-s"])
        lo = info["notes"][0]
        if (n_, q_) not in IV_SEMIS:
            errs.append(f"{label}: prompt {pr_[0]['data-s']!r} is not a major/minor/perfect interval")
            return
        up = upper_expected(lo[0], lo[1], n_, q_)
        ans[pid] = say(*up)
        ans[pid + "#note"] = up
        if (n_, q_) != (d["num"], d["q"]):
            errs.append(f"{label}: prompt says {q_} {n_}, built as {d['q']} {d['num']}")
        if up != (d["up"], d["ua"]):
            errs.append(f"{label}: the prompt points at {up}, the data says {(d['up'], d['ua'])}")


def check_ivs(sid, items, modes, h, errs, ans, offset=0):
    for k, d in enumerate(items):
        check_iv_cell(h, f"{sid}-{k + 1 + offset}", f"sheet {sid} item {k + 1 + offset}", d, modes[k], errs, ans)
    nums = [t["data-s"] for t in els_text(h, "num")]
    exp = [str(k + 1 + offset) for k in range(len(items))]
    if nums != exp and sid != "AS":
        errs.append(f"sheet {sid}: item numbers {nums}, expected {exp}")


def check_scale_row(h, pid, label, t, down, errs, mode):
    """mode: build (tonic + 7 empty slots, letters printed), gap (one dashed slot, degrees printed), spell (all drawn, 8 boxes)."""
    items = scale_items(t, down=down, slots=(mode == "build"), drop=GAP_DEG[t] - 1 if mode == "gap" else None)
    e_, info, g = row_errors(h, pid, label, items)
    errs += e_
    if info is None:
        return None
    nm = lab_text(h, pid)
    want_name = kname((t[0][0], t[1]))
    if nm != want_name:
        errs.append(f"{label}: printed name {nm!r}, expected {want_name!r}")
    if ("going down" in " ".join(a["data-s"] for a in texts_for(h, "lab", pid))) != bool(down):
        errs.append(f"{label}: 'going down' label does not match the drawing")
    notes = info["notes"]
    res = {}
    if mode == "build":
        tonic = (notes[0][0], notes[0][1])
        sc = spell_major(*tonic)
        if kname((tonic[0][0], tonic[1])) != nm:
            errs.append(f"{label}: tonic drawn {tonic} but the label says {nm}")
        letters = [a["data-s"] for a in printed(h, pid)]
        if letters != [p[0] for p, _ in sc]:
            errs.append(f"{label}: printed letters {letters} are not the letters of {nm}")
        cx = slot_cx(g, info)
        if len(cx) != 7:
            errs.append(f"{label}: 7 empty slots expected")
        lcx = [(float(a["data-bb"].split(",")[0]) + float(a["data-bb"].split(",")[2])) / 2 for a in printed(h, pid)]
        allc = head_cx(g, info) + cx
        if len(lcx) == 8 and any(abs(a - b) > 0.8 for a, b in zip(lcx, allc)):
            errs.append(f"{label}: printed letters are not centred under their slots")
        errs += text_box_errors(printed(h, pid), label, pad=2.0, gap=1.0)
        res["names"] = names_of(sc)
        res["scale"] = sc
    else:
        got = [(n[0], n[1]) for n in notes]
        if mode == "spell" and down:
            got = got[::-1]
        if mode == "spell":
            tonic = got[0]
            sc = spell_major(*tonic)
            if got != sc:
                errs.append(f"{label}: drawn notes {got} are not a major scale")
            if kname((tonic[0][0], tonic[1])) != nm:
                errs.append(f"{label}: tonic {tonic} but the label says {nm}")
            if len(got) != 8:
                errs.append(f"{label}: 8 notes expected")
            cxs = head_cx(g, info)
            errs += box_errors(h, pid, label, 8, cxs)
            seq = [(n[0], n[1]) for n in notes]
            res["names"] = names_of(seq)
            res["scale"] = sc
        else:
            tonic = (notes[0][0], notes[0][1])
            sc = spell_major(*tonic)
            if kname((tonic[0][0], tonic[1])) != nm:
                errs.append(f"{label}: tonic {tonic} but the label says {nm}")
            degs = printed(h, pid, "deg")
            if [a["data-s"] for a in degs] != [str(k) for k in range(1, 9)]:
                errs.append(f"{label}: degree numbers {[a['data-s'] for a in degs]}")
            sx = slot_cx(g, info)[0]
            dcx = [(float(a["data-bb"].split(",")[0]) + float(a["data-bb"].split(",")[2])) / 2 for a in degs]
            if len(dcx) == 8:
                deg = min(range(8), key=lambda k: abs(dcx[k] - sx)) + 1
                if abs(dcx[deg - 1] - sx) > 0.8:
                    errs.append(f"{label}: the slot is not above a degree number")
                if deg == 1:
                    errs.append(f"{label}: the missing degree cannot be the tonic")
                want = [x for k, x in enumerate(sc) if k != deg - 1]
                if got != want:
                    errs.append(f"{label}: drawn notes {got} are not the scale without degree {deg}")
                if deg != GAP_DEG[t]:
                    errs.append(f"{label}: gap is degree {deg}, built as {GAP_DEG[t]}")
                res["miss"] = sc[deg - 1]
                res["deg"] = deg
            res["scale"] = sc
            errs += text_box_errors(degs, label, pad=2.0, gap=1.0)
    return res


def check_steps_row(h, pid, label, grp, errs):
    e_, info, g = row_errors(h, pid, label, [Nt(p, a, "w") for p, a in grp])
    errs += e_
    if info is None:
        return None
    notes = info["notes"]
    cx = head_cx(g, info)
    errs += box_errors(h, pid, label, len(notes) - 1, [(a + b) / 2 for a, b in zip(cx, cx[1:])])
    out = []
    for a, b in zip(notes, notes[1:]):
        if abs(dia(b[0]) - dia(a[0])) != 1:
            errs.append(f"{label}: neighbouring notes must be on neighbouring letters")
        d = abs(midi(b[0], b[1]) - midi(a[0], a[1]))
        if d not in (1, 2):
            errs.append(f"{label}: a step of {d} half steps is neither W nor H")
        out.append("H" if d == 1 else "W")
    return " ".join(out)


def check_ks_cell(h, pid, label, t, mode, errs, ans):
    """mode name / draw / count."""
    key = 0 if mode == "draw" else KEYN[t]
    e_, info, g = row_errors(h, pid, label, [], key=key, ts=None)
    errs += e_
    if info is None:
        return
    if mode == "draw":
        nm = texts_for(h, "kl", pid)
        if len(nm) != 1:
            errs.append(f"{label}: needs one key label")
            return
        tt = parse_kname(nm[0]["data-s"])
        if tt != t:
            errs.append(f"{label}: label says {nm[0]['data-s']!r}, built for {kname(t)}")
        ans[pid] = kname(tt)
        ans[pid + "#sig"] = sig_of_key(tt)
        if info["key"]:
            errs.append(f"{label}: the staff to draw on already has a signature")
        errs += box_errors(h, pid, label, 0)
        return
    kk = key_of_sig(info["key"])
    if kk is None:
        errs.append(f"{label}: the drawn signature is not a major key")
        return
    if info["key"] != sig_of_key(kk):
        errs.append(f"{label}: signature {info['key']} is not in the standard order and places")
    if len(info["key"]) > 3:
        errs.append(f"{label}: more than 3 sharps or flats")
    if kk != t:
        errs.append(f"{label}: signature belongs to {kname(kk)}, built for {kname(t)}")
    if mode == "name":
        errs += box_errors(h, pid, label, 1)
        ans[pid] = kname(kk)
    else:
        errs += box_errors(h, pid, label, 2)
        n = len(info["key"])
        ans[pid] = "0" if n == 0 else f"{n}: " + " ".join(p[0] + a for p, a in info["key"])


def check_ts_row(h, pid, label, r, errs, mode, ts_override=None):
    ts_ = "?" if mode == "add" else r["ts"]
    e_, info, g = row_errors(h, pid, label, r["items"], ts=ts_)
    errs += e_
    if info is None:
        return None
    ts = r["ts"] if mode != "add" else None
    bars = bars_of(info)
    return info, g, bars


def check_time_sheet(sid, h, rows, mode, errs, ans):
    for i, r in enumerate(rows):
        pid = f"{sid}-{i + 1}"
        label = f"sheet {sid} row {i + 1}"
        res = check_ts_row(h, pid, label, r, errs, mode)
        if not res:
            continue
        info, g, bars = res
        if mode == "add":
            ts = derive_ts(bars, [[k for k in grp] for grp in info["groups"]], info["notes"])
            # groups hold note indices; sizes are all that derive_ts needs
            if ts is None:
                errs.append(f"{label}: the bars do not point at one time signature")
                continue
            if ts != r["ts"]:
                errs.append(f"{label}: bars imply {ts}, built for {r['ts']}")
            if opts(h, pid) != [(t, k) for k, t in enumerate(TS_LIST)]:
                errs.append(f"{label}: option pills are not {TS_LIST}")
            ans[pid] = ts
            for bar in bars:
                if any(n[2] == 3 for n in bar):
                    errs.append(f"{label}: a dotted half note makes 3/4 and 6/8 look alike")
            continue
        ts = info["ts"]
        cnt = [sum((n[2] * den_n(ts) / 4 for n in bar), Fr(0)) for bar in bars]
        if mode == "count":
            for bi, c in enumerate(cnt):
                if c != top_n(ts):
                    errs.append(f"{label}: bar {bi + 1} has {c} counts, not {top_n(ts)}")
            cxs = head_cx(g, info)
            errs += box_errors(h, pid, label, len(info["notes"]), cxs)
            # onset counts: where each note starts within its bar, in counts of this time signature
            parts = []
            for bar in bars:
                pos, cs = Fr(0), []
                for n in bar:
                    cs.append(int(pos * den_n(ts) / 4) + 1)
                    pos += n[2]
                parts.append(" ".join(map(str, cs)))
            ans[pid] = " | ".join(parts)
        else:
            errs += box_errors(h, pid, label, len(bars))
            exp_o = sorted([(f"{k}:yes", 2 * k) for k in range(len(bars))] + [(f"{k}:no", 2 * k + 1) for k in range(len(bars))], key=lambda t: t[1])
            if opts(h, pid) != exp_o:
                errs.append(f"{label}: yes/no pills do not match the {len(bars)} bars")
            ans[pid] = " | ".join(f"{int(c)} {'yes' if c == top_n(ts) else 'no'}" for c in cnt)


def verify_sheet(sid):
    """Returns (errors, answers re-derived from the drawing)."""
    sh = SHEET_BY_ID[sid]
    h = sheet_body(sid)[0]
    errs, ans = [], {}
    k = sh["kind"]
    if k == "ivnum":
        check_ivs(sid, IV_1A, ["num"] * len(IV_1A), h, errs, ans)
    elif k == "ivname":
        check_ivs(sid, IV_1B, ["name"] * len(IV_1B), h, errs, ans)
    elif k == "ivdraw":
        check_ivs(sid, IV_1C, ["draw"] * len(IV_1C), h, errs, ans)
    elif k == "ivmix":
        check_ivs(sid, IV_1D, ["name"] * 4 + ["draw"] * 4, h, errs, ans)
    elif k in ("scbuild", "scgap"):
        mode = "build" if k == "scbuild" else "gap"
        for i, t in enumerate(SCALES):
            r = check_scale_row(h, f"{sid}-{i + 1}", f"sheet {sid} row {i + 1}", t, False, errs, mode)
            if r:
                ans[f"{sid}-{i + 1}#res"] = r
                ans[f"{sid}-{i + 1}"] = r["names"] if mode == "build" else say(*r["miss"]) if "miss" in r else "?"
    elif k == "scspell":
        for i, (t, d) in enumerate(SPELL_ROWS):
            r = check_scale_row(h, f"{sid}-{i + 1}", f"sheet {sid} row {i + 1}", t, d, errs, "spell")
            if r:
                ans[f"{sid}-{i + 1}"] = r["names"]
    elif k == "steps":
        for i, grp in enumerate(STEP_GROUPS):
            r = check_steps_row(h, f"{sid}-{i + 1}", f"sheet {sid} row {i + 1}", grp, errs)
            if r is not None:
                ans[f"{sid}-{i + 1}"] = r
    elif k in ("ksname", "ksdraw", "kscount", "ksmix"):
        items = {"ksname": KS_3A, "ksdraw": KS_3B, "kscount": KS_3C, "ksmix": KS_3D}[k]
        modes = {"ksname": ["name"] * 10, "ksdraw": ["draw"] * 10, "kscount": ["count"] * 10, "ksmix": ["name"] * 4 + ["draw"] * 4}[k]
        for i, t in enumerate(items):
            check_ks_cell(h, f"{sid}-{i + 1}", f"sheet {sid} item {i + 1}", t, modes[i], errs, ans)
        nums = [t["data-s"] for t in els_text(h, "num")]
        if nums != [str(i + 1) for i in range(len(items))]:
            errs.append(f"sheet {sid}: item numbers wrong")
    elif k == "tsmean":
        for i, ts in enumerate(TS_4A):
            pid = f"{sid}-{i + 1}"
            e_, info, g = row_errors(h, pid, f"sheet {sid} item {i + 1}", [], ts=ts)
            errs += e_
            if info:
                errs += box_errors(h, pid, f"sheet {sid} item {i + 1}", 2)
                ans[pid] = f"{top_n(info['ts'])} · {unit_word(info['ts'])} note"
    elif k == "tscount":
        check_time_sheet(sid, h, R4B, "count", errs, ans)
    elif k == "tsadd":
        check_time_sheet(sid, h, R4C, "add", errs, ans)
    elif k == "tssum":
        check_time_sheet(sid, h, R4D, "sum", errs, ans)
    return errs, ans


# ---------------------------------------------------------------- the mixed check, key pages, reference pages and art
def verify_as():
    errs, ans = [], {}
    h = sheet_AS()[0]
    for i, mode in ((1, "num"), (2, "name"), (3, "draw")):
        check_iv_cell(h, f"AS-{i}", f"check item {i}", IV_AS[i - 1], mode, errs, ans)
    check_ks_cell(h, "AS-4", "check item 4", KS_AS[0], "name", errs, ans)
    check_ks_cell(h, "AS-5", "check item 5", KS_AS[1], "draw", errs, ans)
    # 6: whole step or half step
    e_, info, g = row_errors(h, "AS-6", "check item 6", [Nt(p, a, "w") for p, a in STEP_AS])
    errs += e_
    if info:
        n = info["notes"]
        d = abs(midi(n[1][0], n[1][1]) - midi(n[0][0], n[0][1]))
        if abs(dia(n[1][0]) - dia(n[0][0])) != 1 or d not in (1, 2):
            errs.append("check item 6: not a whole or half step on neighbouring letters")
        ans["AS-6"] = "H" if d == 1 else "W"
        errs += box_errors(h, "AS-6", "check item 6", 1)
    # 7: missing scale degree of F major
    items = scale_items(SC_AS, drop=GAP_AS - 1)
    e_, info, g = row_errors(h, "AS-7", "check item 7", items)
    errs += e_
    if info:
        got = [(n[0], n[1]) for n in info["notes"]]
        sc = spell_major(*(got[0]))
        degs = printed(h, "AS-7", "deg")
        dcx = [(float(a["data-bb"].split(",")[0]) + float(a["data-bb"].split(",")[2])) / 2 for a in degs]
        sx = slot_cx(g, info)[0]
        deg = min(range(8), key=lambda k: abs(dcx[k] - sx)) + 1 if len(dcx) == 8 else 0
        if deg != GAP_AS or [x for k, x in enumerate(sc) if k != deg - 1] != got or kname((got[0][0][0], got[0][1])) != "F major":
            errs.append("check item 7: the drawn notes are not F major without the marked degree")
        ans["AS-7"] = say(*sc[deg - 1])
        ans["AS-7#res"] = dict(scale=sc, deg=deg)
        if "F major" not in " ".join(a["data-s"] for a in texts_for(h, "lab", "AS-7")):
            errs.append("check item 7: label")
    # 8: counts in a bar
    e_, info, g = row_errors(h, "AS-8", "check item 8", [], ts=TS_AS_NUM)
    errs += e_
    if info:
        ans["AS-8"] = str(top_n(info["ts"]))
        errs += box_errors(h, "AS-8", "check item 8", 1)
    # 9 add the time signature, 10 does the bar add up
    for pid, r, mode in (("AS-9", R_AS_ADD, "add"), ("AS-10", R_AS_SUM, "sum")):
        res = check_ts_row(h, pid, f"check item {pid[3:]}", r, errs, mode)
        if not res:
            continue
        info, g, bars = res
        if mode == "add":
            ts = derive_ts(bars, info["groups"], info["notes"])
            if ts != r["ts"] or ts is None:
                errs.append("check item 9: the bars do not point at the time signature in the data")
            ans[pid] = ts
            if opts(h, pid) != [(t, k) for k, t in enumerate(TS_LIST)]:
                errs.append("check item 9: option pills")
        else:
            c = sum((n[2] * den_n(info["ts"]) / 4 for n in bars[0]), Fr(0))
            ans[pid] = f"{int(c)} {'yes' if c == top_n(info['ts']) else 'no'}"
            errs += box_errors(h, pid, "check item 10", 1)
            if len(opts(h, pid)) != 2:
                errs.append("check item 10: yes/no pills")
    nums = [t["data-s"] for t in els_text(h, "num")]
    if sorted(nums, key=int) != [str(i) for i in range(1, 11)]:
        errs.append(f"check: item numbers {nums}")
    return errs, ans


def key_ids(sids):
    """Answer ids that must appear as text on a key page (drawn-only answers are checked from their drawings)."""
    drawn_only = {f"2A-{i}" for i in range(1, 7)} | {f"2C-{i}" for i in range(1, 7)} | {"AS-7"}
    out = set()
    for pid in ANS:
        sid = pid.split("-")[0]
        if sid in sids and pid not in drawn_only:
            out.add(pid)
    return out


def verify_key_page(n, derived):
    errs = []
    h, H = key_page(n, 0)
    sids = KEY_COLS[n][0] + KEY_COLS[n][1]
    ka = {}
    for m in re.finditer(r'<text class="ka" data-id="([^"]+)" data-s="([^"]*)" data-bb="([^"]+)" data-cell="([^"]+)"', h):
        pid, s_, bb, cell = m.group(1), unescape(m.group(2)), m.group(3), m.group(4)
        ka[pid] = s_
        errs += text_box_errors([{"data-s": s_, "data-bb": bb, "data-cell": cell}], f"key {pid}", pad=1.0, gap=0)
        b = [float(v) for v in bb.split(",")]
        if b[2] > 540 or b[0] < 0:
            errs.append(f"key {pid}: text leaves the page width")
    want = key_ids(sids)
    if set(ka) != want:
        errs.append(f"key page {n}: answer ids {sorted(set(ka) ^ want)} do not match the worksheets")
    for pid, a in ka.items():
        if derived.get(pid) != a:
            errs.append(f"key page {n}: {pid} reads {a!r}, the worksheet drawing gives {derived.get(pid)!r}")
    # the headings of the blocks equal the headings printed on the worksheets
    heads = [unescape(re.sub(r"<[^>]+>", "", m)) for m in re.findall(r'<text[^>]*>([^<]*)</text>', h)]
    for sid in sids:
        if sheet_label(sid).upper() not in [x.upper() for x in heads]:
            errs.append(f"key page {n}: no block headed {sheet_label(sid)!r}")
    # drawn answers
    drawn = set()
    for g, inner in groups(h, "row key"):
        pid = g["data-pid"]
        sid = pid.split("-")[0]
        s = float(g["data-s"])
        if s < 5.0:
            errs.append(f"key {pid}: staff space {s:.2f} pt < 5.0 pt")
        if sid in ("1C", "1D") or pid == "AS-3":
            d = IV_AS[2] if sid == "AS" else (IV_1C if sid == "1C" else IV_1D)[int(pid.split("-")[1]) - 1]
            up = derived.get(pid + "#note")
            e_, info, g2 = row_errors(h, pid, f"key {pid}", [Nt(d["lo"], d["la"], "w"), Nt(up[0], up[1], "w")] if up else [], cls="row key")
            errs += e_
        elif sid in ("2A", "2C") or pid == "AS-7":
            res = derived.get(pid + "#res")
            sc = res["scale"]
            items = [Nt(p, a, "w") for p, a in sc]
            if sid == "2C" or pid == "AS-7":
                items[res["deg"] - 1].hl = True
            e_, info, g2 = row_errors(h, pid, f"key {pid}", items, cls="row key")
            errs += e_
            if sid == "2C" or pid == "AS-7":
                if len(re.findall(r'<rect class="hl"', inner)) != 1:
                    errs.append(f"key {pid}: one highlighted note expected")
                else:
                    hx = float(attrs(re.search(r'<rect class="hl"([^>]*)/>', inner).group(1))["x"]) + 0.5
                    if not info or abs(hx - info["notes"][res["deg"] - 1][3]) > 0.02:
                        errs.append(f"key {pid}: the highlight is not on degree {res['deg']}")
            if sid == "2A" and info and [(x[0], x[1]) for x in info["notes"]] != spell_major(*[(x[0], x[1]) for x in info["notes"]][0]):
                errs.append(f"key {pid}: not a major scale")
        elif sid in ("3B", "3D") or pid == "AS-5":
            sig = derived.get(pid + "#sig")
            e_, info, g2 = row_errors(h, pid, f"key {pid}", [], key=len(sig) if sig and sig[0][1] == "#" else -len(sig) if sig else 0, cls="row key")
            errs += e_
            if info and info["key"] != sig:
                errs.append(f"key {pid}: signature {info['key']}, expected {sig}")
            if info and key_of_sig(info["key"]) != parse_kname(derived[pid]):
                errs.append(f"key {pid}: the drawn signature is not {derived[pid]}")
        else:
            errs.append(f"key {pid}: unknown drawn answer")
        drawn.add(pid)
    need = {p for p in derived if p.endswith("#note") or p.endswith("#sig") or p.endswith("#res")}
    for p in need:
        pid = p.split("#")[0]
        if pid.split("-")[0] in sids and pid not in drawn:
            errs.append(f"key page {n}: {pid} has no drawn answer")
    for m in re.finditer(r'<text class="(?:ka|kn)"[^>]*font-size="([\d.]+)"', h):
        if float(m.group(1)) < 8.0:
            errs.append(f"key page {n}: text {m.group(1)} pt < 8 pt")
    if H > 600:
        errs.append(f"key page {n}: content is {H:.0f}pt tall (limit 600)")
    return errs


def ref_rows(h, pid, items, key=0, ts=None):
    e_, info, g = row_errors(h, pid, pid, items, key=key, ts=ts, cls="row ref")
    return e_, info, g


def verify_refs():
    errs = []
    # reference 1: intervals above C4
    h = ref_page(1, 0)
    for pid, ivs, ups in REF_ROWS + [REF_ROW3]:
        items = []
        lows = REF_LOW3 if pid == "REF-IV3" else ["C4"] * 6
        for k, (iv, (p, a)) in enumerate(zip(ivs, ups)):
            if k:
                items.append(BAR)
            items += [Nt(lows[k], "", "w"), Nt(p, a, "w")]
        e_, info, g = ref_rows(h, pid, items)
        errs += e_
        if not info:
            continue
        notes = info["notes"]
        rl = sorted(texts_for(h, "rl", pid), key=lambda a: int(a["data-i"]))
        rn = sorted(texts_for(h, "rn", pid), key=lambda a: int(a["data-i"]))
        for k in range(len(notes) // 2):
            num, semi, nm = drawn_interval(notes[2 * k][0], notes[2 * k][1], notes[2 * k + 1][0], notes[2 * k + 1][1])
            if nm is None:
                errs.append(f"{pid} pair {k + 1}: not major/minor/perfect")
                continue
            if rl[k]["data-s"] != {"minor": "m", "major": "M", "perfect": "P"}[nm] + str(num) or rn[k]["data-s"] != f"{nm} {ORD[num]}":
                errs.append(f"{pid} pair {k + 1}: labels {rl[k]['data-s']!r} {rn[k]['data-s']!r}, the drawing is {nm} {ORD[num]}")
        if len(rl) != len(notes) // 2:
            errs.append(f"{pid}: label count")
        errs += text_box_errors(rl, pid + " codes", pad=1.5, gap=1.0)
        errs += text_box_errors(rn, pid + " names", pad=1.5, gap=1.0)
    allpairs = [x for _, ivs, _ in REF_ROWS for x in ivs]
    if sorted(allpairs) != sorted(IV_SEMIS):
        errs.append("reference: not every interval of the set is drawn exactly once")
    # reference 2: scales
    h = ref_page(2, 0)
    for k, t in enumerate(REF_SC):
        pid = f"REF-SC{k + 1}"
        e_, info, g = ref_rows(h, pid, scale_items(t))
        errs += e_
        if not info:
            continue
        got = [(n[0], n[1]) for n in info["notes"]]
        if got != spell_major(*got[0]):
            errs.append(f"{pid}: not a major scale")
        rl = sorted(texts_for(h, "rl", pid), key=lambda a: int(a["data-i"]))
        exp = ["H" if midi(*b) - midi(*a) == 1 else "W" for a, b in zip(got, got[1:])]
        if [a["data-s"] for a in rl] != exp:
            errs.append(f"{pid}: step labels {[a['data-s'] for a in rl]}, the drawing gives {exp}")
        if "".join(exp) != "WWHWWWH":
            errs.append(f"{pid}: steps are not W W H W W W H")
        if [a["data-s"] for a in printed(h, pid, "rd")] != [str(d) for d in range(1, 9)]:
            errs.append(f"{pid}: degree numbers")
        if lab_text(h, pid) != kname((got[0][0][0], got[0][1])):
            errs.append(f"{pid}: scale name label")
        errs += text_box_errors(rl, pid, pad=1.0, gap=1.0)
    # reference 3: key signatures
    h = ref_page(3, 0)
    for pid, key in (("REF-SH", 7), ("REF-FL", -7)):
        e_, info, g = ref_rows(h, pid, [], key=key)
        errs += e_
        if not info:
            continue
        rl = sorted(texts_for(h, "rl", pid), key=lambda a: int(a["data-i"]))
        if [a["data-s"] for a in rl] != [p[0] for p, _ in info["key"]]:
            errs.append(f"{pid}: letters under the signature do not match the drawn accidentals")
        if "".join(a["data-s"] for a in rl) != ("FCGDAEB" if key > 0 else "BEADGCF"):
            errs.append(f"{pid}: order of {'sharps' if key > 0 else 'flats'} wrong")
        ks = {p: a for p, a in info["key"]}
        if len(ks) != 7:
            errs.append(f"{pid}: 7 accidentals expected")
        # standard treble positions, typed by hand: sharps F5 C5 G5 D5 A4 E5 B4, flats B4 E5 A4 D5 G4 C5 F4
        want = ["F5", "C5", "G5", "D5", "A4", "E5", "B4"] if key > 0 else ["B4", "E5", "A4", "D5", "G4", "C5", "F4"]
        if [p for p, _ in info["key"]] != want:
            errs.append(f"{pid}: positions {[p for p, _ in info['key']]}, standard is {want}")
        errs += text_box_errors(rl, pid, pad=1.0, gap=1.0)
    for i, t in enumerate(KEYS):
        pid = f"REF-K{i + 1}"
        e_, info, g = ref_rows(h, pid, [], key=KEYN[t])
        errs += e_
        if not info:
            continue
        kk = key_of_sig(info["key"])
        lab = texts_for(h, "rk", pid)
        n = len(info["key"])
        exp = f"{kname(kk)}: " + ("no sharps or flats" if n == 0 else f"{n} {'sharp' if info['key'][0][1] == '#' else 'flat'}{'s' if n > 1 else ''}") if kk else None
        if len(lab) != 1 or lab[0]["data-s"] != exp:
            errs.append(f"{pid}: label {[a['data-s'] for a in lab]}, the drawing says {exp!r}")
    # reference 4: time signatures and note values
    h = ref_page(4, 0)
    for i, (ts, toks) in enumerate(REF_TS):
        pid = f"REF-TS{i + 1}"
        items, bars = rhythm_items([toks], f"ref{i}", "d")
        e_, info, g = ref_rows(h, pid, items, ts=ts)
        errs += e_
        if not info:
            continue
        c = sum((n[2] * den_n(info["ts"]) / 4 for n in info["notes"]), Fr(0))
        if c != top_n(info["ts"]):
            errs.append(f"{pid}: the example bar has {c} counts in {info['ts']}")
        rt = texts_for(h, "rt", pid)
        exp = f"{top_n(info['ts'])} counts in each bar. A{'n' if den_n(info['ts']) == 8 else ''} {unit_word(info['ts'])} note is 1 count."
        if len(rt) != 1 or rt[0]["data-s"] != exp:
            errs.append(f"{pid}: caption {[a['data-s'] for a in rt]}, expected {exp!r}")
    for pid, ts, notes in (("REF-V1", "4/4", REF_NOTES_44), ("REF-V2", "6/8", None)):
        hit = one_row(h, pid, "row ref")
        if not hit:
            errs.append(f"{pid}: not drawn")
            continue
        g, inner = hit
        info, e2 = decode_row(g, inner)
        errs += [f"{pid}: {e}" for e in e2]
        if not info:
            continue
        if info["ts"] != ts:
            errs.append(f"{pid}: time signature {info['ts']}")
        rl = sorted(texts_for(h, "rl", pid), key=lambda a: int(a["data-i"]))
        rn = sorted(texts_for(h, "rn", pid), key=lambda a: int(a["data-i"]))
        names_ = {(Fr(4), None): "whole note"}
        exp_l, exp_n, i = [], [], 0
        notes_i = info["notes"]
        inb = {k for grp in info["groups"] for k in grp}
        while i < len(notes_i):
            if i in inb:
                grp = [g_ for g_ in info["groups"] if i in g_][0]
                tot = sum((notes_i[k][2] * den_n(ts) / 4 for k in grp), Fr(0))
                exp_l.append(f"{int(tot)} counts")
                exp_n.append(f"{len(grp)} eighth notes")
                i = grp[-1] + 1
                continue
            b = notes_i[i][2]
            nm = {Fr(4): "whole note", Fr(3): "dotted half note", Fr(2): "half note", Fr(1): "quarter note", Fr(3, 2): "dotted quarter note"}[b]
            c = b * den_n(ts) / 4
            exp_l.append(f"{int(c)} count{'s' if c != 1 else ''}")
            exp_n.append(nm)
            i += 1
        if [a["data-s"] for a in rl] != exp_l or [a["data-s"] for a in rn] != exp_n:
            errs.append(f"{pid}: labels {[a['data-s'] for a in rl]} {[a['data-s'] for a in rn]}, the drawing gives {exp_l} {exp_n}")
        errs += text_box_errors(rl, pid, pad=1.0, gap=1.0)
        errs += text_box_errors(rn, pid, pad=1.0, gap=1.0)
    return errs


def verify_art():
    errs = []
    hs = hero_svg("100%")
    for c in HERO_CARDS:
        e_, info, g = row_errors(hs, c["id"], f"cover {c['id']}", c["items"], key=c["key"], ts=c["ts"], cls="row card")
        errs += e_
        cap_ = texts_for(hs, "cc", c["id"])
        if not info or len(cap_) != 1:
            errs.append(f"cover {c['id']}: caption missing")
            continue
        if c["id"] == "CV-1":
            n = info["notes"]
            num, semi, nm = drawn_interval(n[0][0], n[0][1], n[1][0], n[1][1])
            exp = f"{nm} {ORD[num]}"
        elif c["id"] == "CV-2":
            exp = kname(key_of_sig(info["key"]))
        else:
            c_ = sum((n[2] * den_n(info["ts"]) / 4 for n in info["notes"]), Fr(0))
            exp = f"{info['ts']}: {int(c_)} counts"
            if c_ != top_n(info["ts"]):
                errs.append("cover CV-3: bar not complete")
        if cap_[0]["data-s"] != exp:
            errs.append(f"cover {c['id']}: caption {cap_[0]['data-s']!r}, the drawing says {exp!r}")
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', hs).group(1).split()]
    for m in re.finditer(r'<g transform="translate\(([\d.\-]+) ([\d.\-]+)\) rotate\(([\d.\-]+) ([\d.\-]+) ([\d.\-]+)\) scale\(([\d.]+)\)">', hs):
        x, y, rot, cx, cy, k = (float(v) for v in m.groups())
        for px, py in ((0, 0), (CARD_W, 0), (0, CARD_H), (CARD_W, CARD_H)):
            dx, dy = (px * k - cx), (py * k - cy)
            a = math.radians(rot)
            X = x + cx + dx * math.cos(a) - dy * math.sin(a)
            Y = y + cy + dx * math.sin(a) + dy * math.cos(a)
            if not (vb[0] + 8 < X < vb[0] + vb[2] - 8 and vb[1] + 8 < Y < vb[1] + vb[3] - 8):
                errs.append(f"cover card corner ({X:.0f},{Y:.0f}) is within 8 units of the art box edge")
    # thank-you page decoration
    h = thanks_page(0)
    items = [Nt("C4", "", "w"), Nt("D4", "", "w"), Nt("E4", "", "w"), Nt("F4", "", "w"), Nt("G4", "", "w")]
    e_, info, g = row_errors(h, "THX-1", "thanks staff", items, cls="row thanks")
    errs += e_
    # I can page
    errs += text_box_errors(els_text(can_page(0), "can"), "I can", pad=3.0)
    errs += text_box_errors(els_text(can_page(0), "cicon"), "I can icons", pad=3.0)
    return errs


# ---------------------------------------------------------------- checks: the data
def verify_pool():
    errs = []
    # known reference positions, typed by hand (half steps above the bottom line E4)
    for p, h in (("C4", -2), ("D4", -1), ("E4", 0), ("F4", 1), ("G4", 2), ("A4", 3), ("B4", 4), ("C5", 5), ("D5", 6), ("E5", 7), ("F5", 8), ("G5", 9), ("A5", 10), ("B5", 11)):
        if half(p) != h or walk_pitch(h) != p:
            errs.append(f"{p} should be half-step {h}")
    if [half(p) for p in SHARPS_T] != [8, 5, 9, 6, 3, 7, 4] or [half(p) for p in FLATS_T] != [4, 7, 3, 6, 2, 5, 1]:
        errs.append("key signature positions are not F5 C5 G5 D5 A4 E5 B4 / B4 E5 A4 D5 G4 C5 F4")
    if "".join(p[0] for p in SHARPS_T) != "FCGDAEB" or "".join(p[0] for p in FLATS_T) != "BEADGCF":
        errs.append("order of sharps or flats wrong")
    hand_iv = {(2, "minor"): 1, (2, "major"): 2, (3, "minor"): 3, (3, "major"): 4, (4, "perfect"): 5, (5, "perfect"): 7, (6, "minor"): 8, (6, "major"): 9,
               (7, "minor"): 10, (7, "major"): 11, (8, "perfect"): 12}
    if IV_SEMIS != hand_iv:
        errs.append("interval half-step table differs from the hand-typed one")
    hand_sc = {"C major": "C D E F G A B C", "G major": "G A B C D E F# G", "D major": "D E F# G A B C# D", "F major": "F G A Bb C D E F",
               "B-flat major": "Bb C D Eb F G A Bb", "E-flat major": "Eb F G Ab Bb C D Eb"}
    for t in SCALES:
        if names_of(SC[t]) != hand_sc[SC_NAME[t]]:
            errs.append(f"scale {SC_NAME[t]} is {names_of(SC[t])}, hand-typed {hand_sc[SC_NAME[t]]}")
    hand_sig = {"C": [], "G": ["F5"], "D": ["F5", "C5"], "A": ["F5", "C5", "G5"], "F": ["B4"], "Bb": ["B4", "E5"], "Eb": ["B4", "E5", "A4"]}
    for t in KEYS:
        if [p for p, _ in sig_pitches(KEYN[t])] != hand_sig[kshort(t)] or sig_of_key(t) != sig_pitches(KEYN[t]) or key_of_sig(sig_pitches(KEYN[t])) != t:
            errs.append(f"key signature of {kname(t)} wrong")
    if len(KEYS) != 7 or any(abs(v) > 3 for v in KEYN.values()):
        errs.append("keys must be the seven keys up to 3 sharps or flats")
    # intervals
    def iv_ok(d, label):
        if (d["num"], d["q"]) != (d["num"], d["q"]) or d["q"] not in (None, "major", "minor", "perfect"):
            errs.append(f"{label}: quality")
        for p, a in ((d["lo"], d["la"]), (d["up"], d["ua"])):
            if not -2 <= half(p) <= 10 or a not in ("", "#", "b"):
                errs.append(f"{label}: note {p}{a} outside C4..A5 or a bad accidental")
        if d["q"]:
            num, semi, nm = drawn_interval(d["lo"], d["la"], d["up"], d["ua"])
            if (num, nm) != (d["num"], d["q"]):
                errs.append(f"{label}: built as {d['q']} {d['num']} but the notes give {nm} {num} ({semi} half steps)")
            if upper_expected(d["lo"], d["la"], d["num"], d["q"]) != (d["up"], d["ua"]):
                errs.append(f"{label}: upper note")
        else:
            if d["la"] or d["ua"]:
                errs.append(f"{label}: accidentals on the counting sheet")
            if dia(d["up"]) - dia(d["lo"]) + 1 != d["num"]:
                errs.append(f"{label}: number")
    for nm_, lst in (("1A", IV_1A), ("1B", IV_1B), ("1C", IV_1C), ("1D", IV_1D), ("AS", IV_AS)):
        for k, d in enumerate(lst):
            iv_ok(d, f"{nm_} item {k + 1}")
    nums = {d["num"] for d in IV_1A}
    if nums != set(range(2, 9)):
        errs.append("1A must use every number 2..8")
    kinds = {(d["num"], d["q"]) for d in IV_1B + IV_1C + IV_1D + IV_AS}
    if kinds != set(IV_SEMIS):
        errs.append(f"the name and draw sheets miss intervals: {sorted(set(IV_SEMIS) - kinds)}")
    for nm_, lst in (("1B", IV_1B), ("1C", IV_1C)):
        pairs = [(d["lo"], d["la"], d["num"], d["q"]) for d in lst]
        if len(set(pairs)) != len(pairs):
            errs.append(f"{nm_}: repeated interval")
    # scales: every scale in the data must follow W W H W W W H with one letter per degree and accidentals equal to its key signature
    for t in SCALES:
        sc = SC[t]
        letters = [p[0] for p, _ in sc]
        if letters != [LETTERS[(LETTERS.index(letters[0]) + k) % 7] for k in range(8)]:
            errs.append(f"{SC_NAME[t]}: letters are not consecutive")
        ms = [midi(p, a) for p, a in sc]
        if [b - a for a, b in zip(ms, ms[1:])] != [2, 2, 1, 2, 2, 2, 1]:
            errs.append(f"{SC_NAME[t]}: not W W H W W W H")
        alt = {p[0]: a for p, a in sc if a}
        if sorted(alt.items()) != sorted((p[0], a) for p, a in sig_pitches(KEYN[(t[0][0], t[1])])):
            errs.append(f"{SC_NAME[t]}: accidentals do not equal its key signature")
        if any(not -2 <= half(p) <= 11 for p, _ in sc):
            errs.append(f"{SC_NAME[t]}: out of range")
    if [t[0][0] + t[1] for t in SCALES] != ["C", "G", "D", "F", "Bb", "Eb"]:
        errs.append("scales must be C, G, D, F, B-flat, E-flat")
    for k, v in GAP_DEG.items():
        if not 2 <= v <= 8:
            errs.append("gap degree")
    for g in STEP_GROUPS:
        for a, b in zip(g, g[1:]):
            if abs(dia(b[0]) - dia(a[0])) != 1 or abs(midi(*b) - midi(*a)) not in (1, 2):
                errs.append(f"step group {g}: not whole or half steps on neighbouring letters")
    if "".join(step_of(a, b) for a, b in zip(STEP_GROUPS[5], STEP_GROUPS[5][1:])) != "WWHWWWH":
        errs.append("2B row 6 must be a whole major scale")
    # key signature sheets
    for nm_, lst in (("3A", KS_3A), ("3B", KS_3B), ("3C", KS_3C), ("3D", KS_3D), ("AS", KS_AS)):
        if any(t not in KEYN for t in lst):
            errs.append(f"{nm_}: a key outside the seven")
    if {t for t in KS_3A} != set(KEYN) or {t for t in KS_3B} != set(KEYN):
        errs.append("3A and 3B must use all seven keys")
    if any(KEYN[t] == 0 for t in KS_3C):
        errs.append("3C needs keys with sharps or flats")
    # rhythm rows
    for nm_, rows in (("4B", R4B), ("4C", R4C), ("4D", R4D)):
        for i, r in enumerate(rows):
            for bi, bar in enumerate(r["bars"]):
                for n in bar:
                    if r["ts"] != "6/8" and (n.bm or n.dot and n.dur == "q"):
                        errs.append(f"{nm_} row {i + 1}: eighth or dotted quarter notes only in 6/8")
                    if r["ts"] == "6/8" and n.dur in ("w",):
                        errs.append(f"{nm_} row {i + 1}: whole note in 6/8")
                    if not -2 <= half(n.p) <= 10:
                        errs.append(f"{nm_} row {i + 1}: note out of range")
                sides = {stem_up(half(n.p)) for n in bar if n.dur != "w"}
                if len(sides) > 1:
                    errs.append(f"{nm_} row {i + 1} bar {bi + 1}: mixed stem directions")
    if {r["ts"] for r in R4B} != set(TS_LIST) or {r["ts"] for r in R4C} != set(TS_LIST) or {r["ts"] for r in R4D} != set(TS_LIST):
        errs.append("4B, 4C and 4D must each use all four time signatures")
    for i, r in enumerate(R4B):
        for bar in r["bars"]:
            if bar_counts(bar, r["ts"]) != top_n(r["ts"]):
                errs.append(f"4B row {i + 1}: bar not complete")
    for i, r in enumerate(R4C):
        for bar in r["bars"]:
            if bar_counts(bar, r["ts"]) != top_n(r["ts"]):
                errs.append(f"4C row {i + 1}: bar not complete")
    d_yes = sum(bar_counts(b, r["ts"]) == top_n(r["ts"]) for r in R4D for b in r["bars"])
    d_no = sum(bar_counts(b, r["ts"]) != top_n(r["ts"]) for r in R4D for b in r["bars"])
    if d_yes < 5 or d_no < 5:
        errs.append(f"4D should mix right and wrong bars (yes {d_yes}, no {d_no})")
    for r in R4D:
        if any(bar_counts(b, r["ts"]) > top_n(r["ts"]) for b in r["bars"]) is False and all(bar_counts(b, r["ts"]) >= top_n(r["ts"]) for b in r["bars"]):
            pass
    if sum(bar_counts(b, r["ts"]) < top_n(r["ts"]) for r in R4D for b in r["bars"]) < 2 or sum(bar_counts(b, r["ts"]) > top_n(r["ts"]) for r in R4D for b in r["bars"]) < 2:
        errs.append("4D needs bars that are too short and bars that are too long")
    if len(SHEETS) != 16 or any(len(v) != 4 for v in SEC_SHEETS.values()) or len(plan()) != N_PAGES:
        errs.append(f"16 worksheets (4 per section) and {N_PAGES} pages expected (have {len(SHEETS)} and {len(plan())})")
    ids = [s["id"] for s in SHEETS]
    if len(set(sheet_label(i) for i in ids)) != 16:
        errs.append("sheet headings must be unique")
    return errs


def verify_data():
    errs = verify_pool()
    if errs:
        return errs
    derived = {}
    for sh in SHEETS:
        e_, a = verify_sheet(sh["id"])
        errs += e_
        derived.update(a)
    e_, a = verify_as()
    errs += e_
    derived.update(a)
    # the answers the keys are built from (the data) must equal the answers read back from the drawings
    for pid, txt in ANS.items():
        if derived.get(pid) != txt:
            errs.append(f"answer {pid}: the data says {txt!r}, the drawing gives {derived.get(pid)!r}")
    for pid in derived:
        if "#" not in pid and pid not in ANS:
            errs.append(f"answer {pid} has no key entry")
    errs += verify_refs()
    errs += verify_art()
    for n in (1, 2, 3, 4):
        errs += verify_key_page(n, derived)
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
    BLANK_OK.update(ix_ for ix_ in (pg("key", n_) for n_ in (1, 2, 3, 4)))
    errs += raster_errors(PDF, "product")
    rd = PdfReader(PDF)
    txt = [pg_.extract_text().replace("\n", " ") for pg_ in rd.pages]
    norm = [re.sub(r"\s+", " ", t).upper() for t in txt]
    ix, rg = page_index(), ranges()
    if rg["total"] != 30 or len(rd.pages) != 30:
        errs.append(f"the product must be exactly 30 pages (plan {rg['total']}, PDF {len(rd.pages)})")
    for i, t in enumerate(txt):
        if i > 0 and "Brian Lotze · Hudson Beat" not in t:
            errs.append(f"page {i + 1}: footer missing")
    where = {}
    for i, t in enumerate(norm, 1):
        if i == 1:
            continue
        for key, needle in (("teacher", "TEACHER PAGE: HOW TO USE"), ("can", "I CAN"), ("thanks", "THANK YOU!"), ("terms", "TERMS OF USE")):
            if needle in t[:260]:
                where.setdefault(key, i)
        for n_, needle in ((1, "REFERENCE: INTERVALS"), (2, "REFERENCE: THE MAJOR SCALE"), (3, "REFERENCE: KEY SIGNATURES"), (4, "REFERENCE: TIME SIGNATURES")):
            if needle in t[:260]:
                where.setdefault(("ref", n_), i)
    for key in ("teacher", "can", "thanks", "terms"):
        if where.get(key) != ix[key]:
            errs.append(f"page reference for {key}: plan says {ix[key]}, the PDF has it on {where.get(key)}")
    for n_ in (1, 2, 3, 4):
        if where.get(("ref", n_)) != ix[("ref", n_)]:
            errs.append(f"reference {n_}: plan says page {ix[('ref', n_)]}, the PDF has {where.get(('ref', n_))}")
        t = norm[ix[("key", n_)] - 1]
        if "ANSWER KEY" not in t[:300]:
            errs.append(f"answer key {n_} not on page {ix[('key', n_)]}")
    # every worksheet: its printed heading, Name/Date, footer pointer; the same heading on its key page; the heading is used by the teacher page
    for sid in [s["id"] for s in SHEETS] + ["AS"]:
        t = norm[ix[("sheet", sid)] - 1]
        label = re.sub(r"\s+", " ", sheet_label(sid)).upper()
        if label not in t[:300]:
            errs.append(f"sheet {sid}: heading {label!r} not printed at the top of page {ix[('sheet', sid)]}")
        kt = norm[key_page_of(sid) - 1]
        if label not in kt:
            errs.append(f"sheet {sid}: its answer key page {key_page_of(sid)} does not carry the heading {label!r}")
        if f"ANSWER KEY ON PAGE {key_page_of(sid)}" not in t:
            errs.append(f"sheet {sid}: footer does not point to its answer key page {key_page_of(sid)}")
        if "NAME" not in t or "DATE" not in t:
            errs.append(f"sheet {sid}: Name/Date line missing")
        # the answer key block header gives the worksheet's own page number
        m = re.search(re.escape(label) + r" PAGE (\d+)", kt)
        if not m or int(m.group(1)) != ix[("sheet", sid)]:
            errs.append(f"sheet {sid}: key header page number {m.group(1) if m else None}, the worksheet is on page {ix[('sheet', sid)]}")
        if sid != "AS" and label not in norm[ix["teacher"] - 1]:
            errs.append(f"sheet {sid}: the teacher page does not list the heading {label!r}")
    tn = txt[ix["teacher"] - 1]
    for need in (rg["keys"], rg["refs"], f"{rg['total']} pages", "16 worksheets", f"{AS_POINTS} points", "3 sharps"):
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
        inc = d.split("WHAT'S INCLUDED")[1].split("WHAT IS COVERED")[0]
        tot = sum(int(x) for x in re.findall(r"\((\d+) pages?\)", inc))
        if tot != rg["total"]:
            errs.append(f"UPLOAD.md: included page counts add to {tot}, PDF has {rg['total']}")
        if "Please leave a rating" not in d or "Follow the Hudson Beat store" not in d:
            errs.append("UPLOAD.md: standard closing lines missing")
        first = d.split("\n")[0]
        if "?" not in first:
            errs.append("UPLOAD.md: description should open with the teacher's problem")
        if "16 " not in first or "answer keys" not in first:
            errs.append("UPLOAD.md: first lines should state the payoff (16 worksheets, answer keys)")
        if re.search(r"Part of the .* Bundle", d) or re.search(r"\bbundle\b", d, re.I):
            errs.append("UPLOAD.md: bundle claim present but no bundle exists")
        for sid in [s["id"] for s in SHEETS]:
            nm = SHEET_BY_ID[sid]["name"].lower().rstrip("?")
            if nm.replace("do the bars add up", "do the bars add up") not in d.lower():
                errs.append(f"UPLOAD.md: description does not mention sheet {sid} '{nm}'")
    for need in (f"${PRICE}", f"{len(rd.pages)} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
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
    n_notes = 0
    print(f"CHECK OK: {len(SHEETS)} worksheets plus the {AS_POINTS}-point check; every drawn staff re-read from its coordinates (five staff lines, G clef on line 2, key signature accidentals on their "
          f"lines and spaces and in the standard order, time signature digits, note heads on their lines and spaces, accidentals, dots, ledger lines, stem side and direction, beams, bar lines) "
          f"and decoded by a walk up the alphabet from E4; intervals re-derived by letters and half steps, scales checked against W W H W W W H and their key signatures, key names found by "
          f"spelling every candidate major scale, beat counts, bar sums and time signatures re-derived from the notes; every answer-key text, drawn answer and sheet heading equals what "
          f"the drawings give; keys up to 3 sharps or flats; PDF {len(plan())} Letter pages (footer gap, side margins, no blank band), preview {len(PREVIEW_PICKS)} watermarked pages, fonts embedded; "
          f"images 2000x2000 with clear edges; UPLOAD.md page counts add up; no AI wording; tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
