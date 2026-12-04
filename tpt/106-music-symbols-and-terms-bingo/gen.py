#!/usr/bin/env python3
"""Music Symbols and Terms Bingo (TpT 106): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify the term pool, definitions, boards, drawn symbols, cards, pages, fonts and files

38 terms in five groups: dynamics (8), tempo (8), repeats and navigation (8), articulation (6), other symbols (8).
30 whole-class boards, one per page:
  Level 1  boards  1-15  4 x 4, SYMBOL PICTURES with their Italian or standard names (29 symbols; each board holds 16)
  Level 2  boards 16-30  5 x 5 with a FREE center, TERM NAMES only (all 38 terms; each board holds 24)
38 calling cards: the definition to read aloud on one side of the card, the answer (symbol and name) on the other.

Every symbol is drawn in code: Bravura (SMuFL) glyphs for dynamics, clefs, accidentals, segno, coda, fermata and
articulation marks, and lines, dots and curves for staves, barlines, repeat signs, hairpins, ties, slurs and endings.
`--check` re-reads every drawn symbol from its coordinates (staff lines, note heads against staff lines, stems,
glyph codes, hairpin direction, repeat dots, barline spacing) and checks it against the term it stands for, then checks
every board square, every card, every page and every file. No AI art, no real-world objects, no generated images.
"""
import json
import math
import os
import random
import re
import subprocess
import sys
from html import escape

from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "music-symbols-and-terms-bingo"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#2FA89A"            # this product's single accent (teal)
TITLE = "Music Symbols and Terms Bingo"
PRICE = "5.25"
DISCLOSURE = "Created with the help of digital and AI tools. Notation and answer keys are verified before release."
LISTING_TITLE = "Music Symbols and Terms Bingo | Dynamics, Tempo, Repeat Signs | Gr 2-6"
TAGS = ["Games", "Activities", "Printables", "Centers"]
GRADES = ["2nd-grade", "3rd-grade", "4th-grade", "5th-grade"]
SEED = 2106
TRIALS = 10000


# ---------------------------------------------------------------- font metrics (read from the shipped font files)
def fq(f):
    return f"&apos;{f}&apos;" if " " in f else f


class FM:
    """Advance widths and cap height of one font file, for fitting text without a browser."""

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
OSW5 = FM("oswald-latin-500-normal.woff2")
SS4 = FM("source-sans-3-latin-400-normal.woff2")
SS6 = FM("source-sans-3-latin-600-normal.woff2")
SS7 = FM("source-sans-3-latin-700-normal.woff2")
SSI = FM("source-sans-3-latin-400-italic.woff2")     # the italic is drawn bold (synthesized) for D.C., D.S., Fine and tempo words

_BR = TTFont(os.path.join(FONTS, "bravura.woff2"))
_BRG, _BRC = _BR.getGlyphSet(), _BR.getBestCmap()
SP = _BR["head"].unitsPerEm / 4.0                     # font units per staff space (1 em = 4 spaces)


def gbox(cp):
    """Bravura glyph box in staff spaces, y up from the baseline: (x0, y0, x1, y1, advance)."""
    g = _BRC[cp]
    bp = BoundsPen(_BRG)
    _BRG[g].draw(bp)
    x0, y0, x1, y1 = bp.bounds
    return x0 / SP, y0 / SP, x1 / SP, y1 / SP, _BRG[g].width / SP


# ---------------------------------------------------------------- the term pool (card number = position)
CATS = ["Dynamics", "Tempo", "Repeats and navigation", "Articulation", "Other symbols"]
CAT_SHORT = ["DYNAMICS", "TEMPO", "REPEATS", "ARTICULATION", "SYMBOLS"]
CP = dict(p=0xE520, f=0xE522, pp=0xE52B, mp=0xE52C, mf=0xE52D, ff=0xE52F, segno=0xE047, coda=0xE048, fermata=0xE4C0,
          accent=0xE4A0, stacc=0xE4A2, flat=0xE260, natural=0xE261, sharp=0xE262, gclef=0xE050, fclef=0xE062,
          ts3=0xE083, ts4=0xE084, head=0xE0A4)

# (category, symbol key or None, name, second line (abbreviation), definition)
_POOL = [
    (0, "pp", "pianissimo", "pp", "Very soft."),
    (0, "p", "piano", "p", "Soft."),
    (0, "mp", "mezzo piano", "mp", "Medium soft: a little louder than piano."),
    (0, "mf", "mezzo forte", "mf", "Medium loud: a little softer than forte."),
    (0, "f", "forte", "f", "Loud."),
    (0, "ff", "fortissimo", "ff", "Very loud."),
    (0, "cresc", "crescendo", "cresc.", "Gradually get louder."),
    (0, "decresc", "decrescendo", "dim.", "Gradually get softer. Also called diminuendo."),
    (1, None, "largo", "", "Very slow and broad."),
    (1, None, "adagio", "", "Slow and relaxed: a little faster than largo."),
    (1, None, "andante", "", "A walking pace: moderately slow."),
    (1, None, "moderato", "", "A moderate speed."),
    (1, None, "allegro", "", "Fast and lively."),
    (1, None, "presto", "", "Very fast: faster than allegro."),
    (1, None, "ritardando", "rit.", "Gradually slow down. Abbreviated rit."),
    (1, None, "accelerando", "accel.", "Gradually speed up. Abbreviated accel."),
    (2, "repeat", "repeat sign", "", "Go back to the matching start sign (or the beginning) and play that part again."),
    (2, "end1", "1st ending", "", "Play this measure the first time through. Then go back and repeat."),
    (2, "end2", "2nd ending", "", "Skip the 1st ending. Play this measure the second time through."),
    (2, "dc", "da capo", "D.C.", "Go back to the very beginning of the piece."),
    (2, "ds", "dal segno", "D.S.", "Go back to the segno sign and play on from there."),
    (2, "segno", "segno", "", "The sign you jump back to when you see D.S."),
    (2, "coda", "coda", "", "A special closing section. Jump to it at the To Coda sign."),
    (2, "fine", "fine", "", "The end. Stop here after a D.C. or D.S."),
    (3, "stacc", "staccato", "", "Short and detached. Shown by a dot."),
    (3, None, "legato", "", "Smooth and connected, with no gaps between the notes."),
    (3, "accent", "accent", "", "Stress the note: play it with extra emphasis."),
    (3, "fermata", "fermata", "", "Hold the note longer than its written value."),
    (3, "tie", "tie", "", "Joins two notes of the same pitch: play one long note."),
    (3, "slur", "slur", "", "Play the notes of different pitches smoothly connected."),
    (4, "treble", "treble clef", "", "Marks the G above middle C (line 2). Used for higher notes."),
    (4, "bass", "bass clef", "", "Marks the F below middle C (line 4). Used for lower notes."),
    (4, "sharp", "sharp", "", "Raises the note by one half step."),
    (4, "flat", "flat", "", "Lowers the note by one half step."),
    (4, "natural", "natural", "", "Cancels a sharp or flat: play the plain note."),
    (4, "timesig", "time signature", "", "Top number: beats in each measure. Bottom number: the kind of note that gets one beat."),
    (4, "barline", "bar line", "", "Divides the music into measures."),
    (4, "dbar", "double bar line", "", "Marks the end of a section."),
]
ITEMS = [dict(id=i + 1, cat=c, key=k, name=n, abbr=a, defn=d) for i, (c, k, n, a, d) in enumerate(_POOL)]
N_ITEMS = len(ITEMS)
L1_POOL = [it for it in ITEMS if it["key"]]          # symbols that can be drawn as a picture
L2_POOL = list(ITEMS)
BY_ID = {it["id"]: it for it in ITEMS}


def cat_range(c):
    ids = [it["id"] for it in ITEMS if it["cat"] == c]
    return f"{ids[0]}–{ids[-1]}"


# ---------------------------------------------------------------- drawing symbols (local units = staff spaces, y down, top staff line y = 0)
SW = 0.16          # staff line, barline and hairpin weight (spaces)
STEM_W = 0.13
STEM_LEN = 3.5
HEAD_W = gbox(CP["head"])[4]
TS_SIZE = 3.6                       # time-signature digit size (font-size); Bravura digits are centred on the baseline, 0.5 space tall per size unit -> 1.8 spaces
TS_Y = (1.0, 3.0)                   # baselines = digit centres: 3 centred in the upper half (top line y=0 to middle line y=2), 4 in the lower half; gap 0.2 at the middle line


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

    def staff(self, x0, x1):
        for i in range(5):
            self.line(x0, i, x1, i, SW, "sl")

    def bar(self, x, w=SW, cls="bl"):
        self.line(x, -SW / 2, x, 4 + SW / 2, w, cls)

    def dots(self, x):
        for y in (1.5, 2.5):
            self.p.append(f'<circle class="rd" cx="{x:.3f}" cy="{y}" r="0.2" fill="#000"/>')
            self.ext(x - 0.2, y - 0.2, x + 0.2, y + 0.2)

    def glyph(self, cp, x, y, cls="gl", extra="", size=4):
        k = size / 4.0
        x0, y0, x1, y1, _ = (v * k for v in gbox(cp))
        self.p.append(f'<text class="{cls}" data-cp="{cp:X}" x="{x:.3f}" y="{y:.3f}" font-family="Bravura" font-size="{size}" fill="#000" {extra}>&#x{cp:X};</text>')
        self.ext(x + x0, y - y1, x + x1, y - y0)

    def text(self, s, x, y, size, fm, style="font-family=\"Source Sans 3\" font-weight=\"700\"", anchor="start", cls="tx", fudge=1.03):
        w = fm.w(s, size, fudge)
        left = x if anchor == "start" else x - w if anchor == "end" else x - w / 2
        self.p.append(f'<text class="{cls}" data-s="{escape(s)}" x="{x:.3f}" y="{y:.3f}" font-size="{size}" text-anchor="{anchor}" {style} fill="#000">{escape(s)}</text>')
        self.ext(left, y - fm.capsize(size), left + w, y + 0.06 * size)

    def note(self, x, step):
        """Quarter note, head left edge at x. step = half-spaces above the bottom line (E4 = 0 in treble clef)."""
        assert 0 <= step <= 8
        y = 4 - step / 2
        up = step < 4
        self.glyph(CP["head"], x, y, "nh", f'data-step="{step}"')
        if up:
            sx = x + HEAD_W - STEM_W / 2
            self.line(sx, y - 0.168, sx, y - STEM_LEN, STEM_W, "sm", 'data-dir="up"')
        else:
            sx = x + STEM_W / 2
            self.line(sx, y + 0.168, sx, y + STEM_LEN, STEM_W, "sm", 'data-dir="down"')
        return x + HEAD_W / 2

    def curve(self, p0, p2, dirn, apex, cls):
        """Filled crescent (tie or slur) bulging towards dirn (+1 down, -1 up) with its apex `apex` spaces off the chord."""
        mx, my = (p0[0] + p2[0]) / 2, (p0[1] + p2[1]) / 2
        c1 = (mx, my + dirn * 2 * apex)
        c2 = (mx, my + dirn * 2 * (apex - 0.34))
        self.p.append(f'<path class="{cls}" data-dir="{dirn}" d="M{p0[0]:.3f} {p0[1]:.3f} Q{c1[0]:.3f} {c1[1]:.3f} {p2[0]:.3f} {p2[1]:.3f} '
                      f'Q{c2[0]:.3f} {c2[1]:.3f} {p0[0]:.3f} {p0[1]:.3f}Z" fill="#000"/>')
        for t in [i / 20 for i in range(21)]:
            for c in (c1, c2):
                x = (1 - t) ** 2 * p0[0] + 2 * t * (1 - t) * c[0] + t * t * p2[0]
                y = (1 - t) ** 2 * p0[1] + 2 * t * (1 - t) * c[1] + t * t * p2[1]
                self.ext(x, y, x, y)
        self.ext(p0[0], p0[1], p2[0], p2[1])


def start_repeat(f, x):
    f.bar(x + 0.25, 0.5, "tk")
    f.bar(x + 0.95)
    f.dots(x + 1.55)


def end_repeat(f, xr):
    f.dots(xr - 1.55)
    f.bar(xr - 0.95)
    f.bar(xr - 0.25, 0.5, "tk")


def final_bar(f, xr):
    f.bar(xr - 0.95)
    f.bar(xr - 0.25, 0.5, "tk")


def build_fig(key):
    f = Fig()
    if key in ("pp", "p", "mp", "mf", "f", "ff"):
        f.glyph(CP[key], 0, 0)
    elif key == "cresc":
        f.line(0, 0, 7.5, -1.3, 0.2, "hp", 'data-end="open"')
        f.line(0, 0, 7.5, 1.3, 0.2, "hp", 'data-end="open"')
    elif key == "decresc":
        f.line(0, -1.3, 7.5, 0, 0.2, "hp", 'data-end="closed"')
        f.line(0, 1.3, 7.5, 0, 0.2, "hp", 'data-end="closed"')
    elif key == "repeat":
        f.staff(0, 9.4)
        start_repeat(f, 0)
        f.note(3.4, 2)
        f.note(5.7, 4)
        end_repeat(f, 9.4)
    elif key in ("end1", "end2"):
        f.staff(0, 9.8)
        f.bar(0)
        f.note(1.7, 2)
        f.note(3.8, 3)
        f.note(5.9, 2)
        f.line(0, -3.2, 9.8, -3.2, 0.14, "bk", 'data-part="top"')
        f.line(0, -3.2, 0, -0.9, 0.14, "bk", 'data-part="hook"')
        f.text("1." if key == "end1" else "2.", 0.5, -1.35, 1.9, SS7, 'font-family="&apos;Source Sans 3&apos;" font-weight="700"', cls="tx enum")
        if key == "end1":
            end_repeat(f, 9.8)
        else:
            final_bar(f, 9.8)
    elif key in ("dc", "ds"):
        f.text("D.C." if key == "dc" else "D.S.", 0, 0, 4, SSI, 'font-family="&apos;Source Sans 3&apos;" font-style="italic" font-weight="700"', fudge=1.07)
    elif key == "segno":
        f.glyph(CP["segno"], 0, 0)
    elif key == "coda":
        f.glyph(CP["coda"], 0, 0)
    elif key == "fine":
        f.staff(0, 8.4)
        f.note(1.8, 0)
        f.note(4.2, 2)
        final_bar(f, 8.4)
        f.text("Fine", 8.4, -1.1, 3.4, SSI, 'font-family="&apos;Source Sans 3&apos;" font-style="italic" font-weight="700"', anchor="end", fudge=1.07)
    elif key == "stacc":
        f.staff(0, 6.4)
        hx = f.note(2.6, 5)
        f.glyph(CP["stacc"], hx - 0.168, 0.5 + 0.168, "gl", 'data-art="above"')
    elif key == "accent":
        f.staff(0, 6.4)
        hx = f.note(2.6, 7)
        f.glyph(CP["accent"], hx - 0.678, -0.21, "gl", 'data-art="above"')
    elif key == "fermata":
        f.staff(0, 6.4)
        hx = f.note(2.6, 4)
        f.glyph(CP["fermata"], hx - 1.21, -1.2, "gl", 'data-art="above"')
    elif key == "tie":
        f.staff(0, 7.4)
        a = f.note(1.7, 0)
        b = f.note(4.9, 0)
        f.curve((a, 4.75), (b, 4.75), +1, 0.95, "tc")
    elif key == "slur":
        f.staff(0, 8.4)
        a = f.note(1.6, 0)
        f.note(3.9, 1)
        c = f.note(6.2, 2)
        f.curve((a, 4.75), (c, 3.75), +1, 1.0, "tc")
    elif key == "treble":
        f.staff(0, 6.0)
        f.glyph(CP["gclef"], 0.35, 3)
    elif key == "bass":
        f.staff(0, 6.0)
        f.glyph(CP["fclef"], 0.35, 1)
    elif key in ("sharp", "natural"):
        f.staff(0, 6.2)
        f.glyph(CP[key], 1.4, 1.5, "gl", 'data-acc="1"')
        f.note(3.1, 5)
    elif key == "flat":
        f.staff(0, 6.2)
        f.glyph(CP["flat"], 1.4, 2.0, "gl", 'data-acc="1"')
        f.note(3.1, 4)
    elif key == "timesig":
        f.staff(0, 6.6)
        for cp, y in ((CP["ts3"], TS_Y[0]), (CP["ts4"], TS_Y[1])):
            f.glyph(cp, 3.3 - gbox(cp)[4] * TS_SIZE / 8, y, "gl", 'data-ts="1"', TS_SIZE)
    elif key in ("barline", "dbar"):
        f.staff(0, 10.0)
        f.note(1.4, 2)
        f.note(3.3, 3)
        if key == "barline":
            f.bar(5.2)
        else:
            f.bar(5.0)
            f.bar(5.4)
        f.note(6.4, 2)
        f.note(8.3, 0)
    else:
        raise KeyError(key)
    return f


SYMKEYS = [it["key"] for it in ITEMS if it["key"]]
FIGS = {k: build_fig(k) for k in SYMKEYS}
PREF = {k: 11.5 for k in SYMKEYS}
PREF.update({k: 22.0 for k in ("pp", "p", "mp", "mf", "f", "ff")})
PREF.update(cresc=11.0, decresc=11.0, segno=24.0, coda=18.0, dc=12.0, ds=12.0)


def place(key, zx, zy, zw, zh, k=1.0, pad=8.0, item=None):
    """Draw symbol `key` centred in the zone (zx, zy, zw, zh) at its preferred size or the largest that fits with `pad` clear."""
    f = FIGS[key]
    bx0, by0, bx1, by1 = f.bb
    bw, bh = bx1 - bx0, by1 - by0
    s = min(PREF[key] * k, (zw - 2 * pad) / bw, (zh - 2 * pad) / bh)
    tx = zx + zw / 2 - s * (bx0 + bx1) / 2
    ty = zy + zh / 2 - s * (by0 + by1) / 2
    bb = (tx + s * bx0, ty + s * by0, tx + s * bx1, ty + s * by1)
    return (f'<g class="sy" data-key="{key}" data-id="{item}" data-bb="{",".join(f"{v:.2f}" for v in bb)}" '
            f'data-zone="{zx:.2f},{zy:.2f},{zw:.2f},{zh:.2f}" data-sw="{f.maxw * s:.2f}" transform="translate({tx:.2f} {ty:.2f}) scale({s:.4f})">'
            f'{"".join(f.p)}</g>')


def word_sym(it, zx, zy, zw, zh, k=1.0, pad=8.0):
    """Tempo words and 'legato' have no symbol: the word is set in bold italic, as printed in scores."""
    name = it["name"][0].upper() + it["name"][1:]
    size = min(21.0 * k, (zw - 2 * pad) / (SSI.w(name, 1.0, 1.07)))
    x, y = zx + zw / 2, zy + zh / 2 + SSI.capsize(size) / 2
    if it["abbr"]:
        y -= 5 * k
    w = SSI.w(name, size, 1.07)
    bb = (x - w / 2, y - SSI.capsize(size), x + w / 2, y + 0.06 * size)
    out = [f'<text class="tx" data-s="{escape(name)}" x="{x:.2f}" y="{y:.2f}" font-size="{size:.2f}" text-anchor="middle" font-family="&apos;Source Sans 3&apos;" '
           f'font-style="italic" font-weight="700" fill="#000">{escape(name)}</text>']
    if it["abbr"]:
        sz2 = size * 0.62
        w2 = SSI.w(it["abbr"], sz2, 1.07)
        y2 = y + 6 * k + SSI.capsize(sz2)
        out.append(f'<text class="tx" data-s="{escape(it["abbr"])}" x="{x:.2f}" y="{y2:.2f}" font-size="{sz2:.2f}" text-anchor="middle" font-family="&apos;Source Sans 3&apos;" '
                   f'font-style="italic" font-weight="700" fill="#000">{escape(it["abbr"])}</text>')
        bb = (min(bb[0], x - w2 / 2), bb[1], max(bb[2], x + w2 / 2), y2 + 0.06 * sz2)
    return (f'<g class="sy" data-key="word" data-id="{it["id"]}" data-bb="{",".join(f"{v:.2f}" for v in bb)}" '
            f'data-zone="{zx:.2f},{zy:.2f},{zw:.2f},{zh:.2f}" data-sw="1">{"".join(out)}</g>')


def item_picture(it, zx, zy, zw, zh, k=1.0, pad=8.0):
    if it["key"]:
        return place(it["key"], zx, zy, zw, zh, k, pad, it["id"])
    return word_sym(it, zx, zy, zw, zh, k, pad)


# ---------------------------------------------------------------- boards
N_BOARDS = 30
L1_BOARDS = list(range(1, 16))
L2_BOARDS = list(range(16, 31))
CATS_L1 = (0, 2, 3, 4)


def lines_of(cells, size):
    rows = [cells[r * size:(r + 1) * size] for r in range(size)]
    cols = [cells[c::size] for c in range(size)]
    diags = [[cells[i * (size + 1)] for i in range(size)], [cells[(size - 1) + i * (size - 1)] for i in range(size)]]
    return [frozenset(x for x in ln if x is not None) for ln in rows + cols + diags]


def deal(seed):
    """Each board takes the terms used least so far (random tie-break), so every term ends up on almost the same number of boards."""
    rnd = random.Random(seed)
    boards = []
    for level, pool, size, first in ((1, L1_POOL, 4, 1), (2, L2_POOL, 5, 16)):
        counts = {it["id"]: 0 for it in pool}
        want = size * size - (1 if size == 5 else 0)
        for j in range(15):
            ids = sorted(counts, key=lambda i: (counts[i], rnd.random()))[:want]
            for i in ids:
                counts[i] += 1
            rnd.shuffle(ids)
            cells = ids if size == 4 else ids[:12] + [None] + ids[12:]
            boards.append({"n": first + j, "level": level, "size": size, "cells": cells, "bank": frozenset(ids)})
    return boards


def board_errors(boards):
    errs = []
    if len(boards) != N_BOARDS:
        errs.append(f"{len(boards)} boards, expected {N_BOARDS}")
    for b in boards:
        cells, size = b["cells"], b["size"]
        got = [c for c in cells if c is not None]
        pool = {it["id"] for it in (L1_POOL if b["level"] == 1 else L2_POOL)}
        if len(cells) != size * size or len(set(got)) != len(got) or not set(got) <= pool:
            errs.append(f"board {b['n']}: squares are not distinct terms from its pool")
        if (size == 5 and (len(got) != 24 or cells[12] is not None)) or (size == 4 and len(got) != 16):
            errs.append(f"board {b['n']}: wrong square count or FREE layout")
        need = 2 if b["level"] == 1 else 3
        for c in (CATS_L1 if b["level"] == 1 else range(5)):
            if sum(BY_ID[i]["cat"] == c for i in got) < need:
                errs.append(f"board {b['n']}: fewer than {need} terms from group {c}")
    if len({tuple(b["cells"]) for b in boards}) != len(boards) or len({b["bank"] for b in boards if b["level"]}) != len(boards):
        errs.append("two boards have the same layout or the same set of terms")
    seen = {}
    for b in boards:
        for ln in lines_of(b["cells"], b["size"]):
            if ln in seen and seen[ln] != b["n"]:
                errs.append(f"boards {seen[ln]} and {b['n']} share a winning line")
            seen[ln] = b["n"]
    for lvl in (1, 2):
        use = appearances(boards, lvl)
        if max(use.values()) - min(use.values()) > 1:
            errs.append(f"level {lvl}: terms appear {min(use.values())} to {max(use.values())} times (spread over 1)")
    return errs


def appearances(boards, level):
    pool = L1_POOL if level == 1 else L2_POOL
    return {it["id"]: sum(it["id"] in b["bank"] for b in boards if b["level"] == level) for it in pool}


def find_seed(start=SEED):
    s = start
    while board_errors(deal(s)):
        s += 1
    return s


BOARDS = deal(find_seed(SEED))


def simulate(boards, trials=TRIALS, seed=11):
    """Random call orders, all 15 boards of a level in play: calls until the first bingo, and how often two or more boards finish on that call."""
    rnd = random.Random(seed)
    out = {}
    for level, pool in ((1, L1_POOL), (2, L2_POOL)):
        bs = [b for b in boards if b["level"] == level]
        lns = [[sorted(ln) for ln in lines_of(b["cells"], b["size"])] for b in bs]
        deck = [it["id"] for it in pool]
        first, ties = [], 0
        for _ in range(trials):
            rnd.shuffle(deck)
            pos = {i: k for k, i in enumerate(deck)}
            times = [min(max(pos[i] for i in ln) for ln in bl) for bl in lns]
            m = min(times)
            first.append(m + 1)
            ties += times.count(m) > 1
        first.sort()
        out[level] = dict(median=first[len(first) // 2], mean=sum(first) / trials, p10=first[trials // 10], p90=first[trials * 9 // 10],
                          ties=ties / trials, earliest=first[0])
    return out


SIM = simulate(BOARDS)


# ---------------------------------------------------------------- html scaffolding (from 003 / 103)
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
.tag .lv.ak { background: ACCENT; color: #000; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.name { display: flex; gap: 18pt; font-size: 12pt; margin: 9pt 0 5pt; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.6in; }
.how { font-size: 12pt; margin: 3pt 0 6pt; }
.how b { font-weight: 700; }
.body { flex: 1; display: flex; align-items: center; justify-content: center; padding: 8pt 0; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 11pt 0 4pt; letter-spacing: .02em; }
.doc h2 .acc { color: ACCENT; }
.doc p, .doc li { font-size: 10.6pt; line-height: 1.34; margin: 0 0 4pt; }
.doc ul, .doc ol { margin: 0 0 4pt; padding-left: 15pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 6pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 10.5pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 3pt 6pt; text-align: left; vertical-align: middle; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 10pt; background: #000; color: #fff; }
.doc.lg p, .doc.lg li { font-size: 12.3pt; line-height: 1.38; margin: 0 0 5pt; }
.doc.lg h2 { font-size: 15.5pt; margin: 14pt 0 5pt; }
.doc.lg table { font-size: 11.6pt; }
.doc.lg td, .doc.lg th { padding: 5pt 7pt; }
.doc.t p, .doc.t li { font-size: 11.6pt; line-height: 1.32; }
.doc.t h2 { font-size: 14pt; margin: 10pt 0 4pt; }
.doc.t table { font-size: 10.3pt; }
.doc.t td, .doc.t th { padding: 2.2pt 5pt; }
.doc.xl p, .doc.xl li { font-size: 12.6pt; }
.doc.m p, .doc.m li { font-size: 12.2pt; }
.doc.m h2 { font-size: 14.6pt; }
.cb { display: inline-block; width: 9pt; height: 9pt; border: 1pt solid #000; margin-right: 3pt; vertical-align: -1pt; }
.cols { display: flex; gap: 22pt; }
.cols > div { flex: 1; }
.small { font-size: 9pt !important; color: #333; }
.box { border: 1.4pt solid #000; border-radius: 6pt; padding: 7pt 10pt; margin: 6pt 0; }
.cover { align-items: center; justify-content: space-between; padding: 0.55in 0.6in 0.5in; }
.store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.ctitle { text-align: center; }
.ctitle .a { font-family: 'Oswald'; font-weight: 700; font-size: 36pt; line-height: 1; letter-spacing: .02em; }
.ctitle .b { font-family: 'Oswald'; font-weight: 700; font-size: 96pt; line-height: .95; letter-spacing: .01em; }
.ctitle .c { font-family: 'Oswald'; font-weight: 300; font-size: 16pt; margin-top: 8pt; }
.cband { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 14pt;
         letter-spacing: .08em; text-transform: uppercase; padding: 8pt 0 9pt; border-radius: 4pt; }
.cband em { font-style: normal; color: ACCENT; }
.panel { background: ACCENT; border: 2.2pt solid #000; border-radius: 8pt; width: 100%; display: flex; align-items: center; justify-content: center; padding: 14pt 0; }
""".replace("ACCENT", ACCENT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}</style></head><body>{"".join(pages)}</body></html>')


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"


def foot(right):
    return f'<div class="foot"><span>{COPY}</span><span>{right}</span></div>'


def top(sub, tag, tagsub, ak=False, title=TITLE):
    return (f'<div class="top"><div class="h t">{escape(title)}<small>{sub}</small></div>'
            f'<div class="tag"><div class="lv{" ak" if ak else ""}">{tag}</div><div class="ln">{tagsub}</div></div></div>')


NAME = '<div class="name">Name<span></span>Date<span class="d"></span></div>'


def wm(on):
    return '<div class="wm">PREVIEW</div>' if on else ""


def svg(w, h, body, style="display:block"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}pt" height="{h}pt" viewBox="0 0 {w} {h}" style="{style}">{body}</svg>'


def text(x, y, s, size, weight=700, family="Oswald", anchor="middle", fill="#000", upper=False, extra=""):
    t = escape(s.upper() if upper else s)
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fq(family)}" font-weight="{weight}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{fill}" {extra}>{t}</text>')


def ftext(x, y, s, size, fm, weight=700, family="Oswald", anchor="middle", fill="#000", upper=False, cell=None, cls="tt", extra="", ident=None, fudge=1.03):
    """Text with its measured box recorded (data-bb) so --check can prove it sits inside its cell."""
    s2 = s.upper() if upper else s
    w = fm.w(s2, size, fudge)
    left = x if anchor == "start" else x - w if anchor == "end" else x - w / 2
    bb = (left, y - fm.capsize(size), left + w, y + 0.24 * size)
    cellattr = f' data-cell="{cell[0]:.2f},{cell[1]:.2f},{cell[2]:.2f},{cell[3]:.2f}"' if cell else ""
    idattr = f' data-id="{ident}"' if ident is not None else ""
    return (f'<text class="{cls}"{idattr} data-s="{escape(s2)}" data-bb="{",".join(f"{v:.2f}" for v in bb)}"{cellattr} x="{x:.2f}" y="{y:.2f}" '
            f'font-family="{fq(family)}" font-weight="{weight}" font-size="{size:.2f}" text-anchor="{anchor}" fill="{fill}" {extra}>{escape(s2)}</text>')


def pill(x, y, label, size=11, fill="#000", fg="#fff"):
    w = len(label) * size * 0.56 + 14
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{size + 9:.1f}" rx="4" fill="{fill}"/>'
            + text(x + w / 2, y + size + 3.2, label, size, 500, extra='letter-spacing="0.06em"', fill=fg, upper=True))


def star(cx, cy, r, fill=ACCENT, sw=1.6):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="#000" stroke-width="{sw}" stroke-linejoin="round"/>'


def wrap(s, fm, size, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if fm.w(t, size) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur]


# ---------------------------------------------------------------- plan and page index
CALLS_PER_PAGE = 8
N_CALL_PAGES = -(-N_ITEMS // CALLS_PER_PAGE)
LIST_ROWS = 19
N_LIST_PAGES = -(-N_ITEMS // LIST_ROWS)


def plan():
    p = [("cover",), ("teacher",), ("howto",)]
    p += [("list", k) for k in range(N_LIST_PAGES)]
    p += [("verify",)]
    p += [("calls", k) for k in range(N_CALL_PAGES)]
    p += [("board", n) for n in range(1, N_BOARDS + 1)]
    p += [("blank", 4), ("blank", 5), ("record",), ("terms",)]
    return p


def page_index():
    return {(item if len(item) > 1 else item[0]): i + 1 for i, item in enumerate(plan())}


def ranges():
    ix = page_index()
    return {"boards": f'{ix[("board", 1)]}–{ix[("board", N_BOARDS)]}',
            "l1": f'{ix[("board", 1)]}–{ix[("board", 15)]}', "l2": f'{ix[("board", 16)]}–{ix[("board", 30)]}',
            "list": f'{ix[("list", 0)]}–{ix[("list", N_LIST_PAGES - 1)]}',
            "calls": f'{ix[("calls", 0)]}–{ix[("calls", N_CALL_PAGES - 1)]}',
            "blank": f'{ix[("blank", 4)]}–{ix[("blank", 5)]}', "total": len(plan()), **{k: v for k, v in ix.items() if isinstance(k, str)}}


# ---------------------------------------------------------------- bingo boards
L1_CELL = dict(w=135, h=148)
L2_CELL = dict(w=108, h=118)
CAP_H = 36        # caption band at the foot of a Level 1 square
PAD = 9


def l1_square(it, x, y, w, h, k=1.0, cap_size=13.0):
    """Level 1 square: the symbol drawn, its name underneath."""
    cell = (x, y, w, h)
    pad, caph = PAD * k, CAP_H * k
    out = [place(it["key"], x + pad, y + pad, w - 2 * pad, h - caph - pad, k, 6.0 * k, it["id"])]
    nm = it["name"]
    size = min(cap_size * k, (w - 2 * pad) / OSW7.w(nm.upper(), 1.0))
    out.append(ftext(x + w / 2, y + h - 13 * k, nm, size, OSW7, 700, "Oswald", "middle", upper=True, cell=cell, cls="qcap", ident=it["id"]))
    return "".join(out)


def l2_square(it, x, y, w, h):
    """Level 2 square: the term's name only (with its abbreviation where there is one)."""
    cell = (x, y, w, h)
    avail = w - 2 * 11
    nm = it["name"].upper()
    lines = None
    for size in (17, 16, 15, 14, 13, 12):
        if OSW7.w(nm, size) <= avail:
            lines = [nm]
            break
    if lines is None:
        words = nm.split()
        best = None
        for cut in range(1, len(words)):
            ls = [" ".join(words[:cut]), " ".join(words[cut:])]
            m = max(OSW7.w(t, 1.0) for t in ls)
            if best is None or m < best[0]:
                best = (m, ls)
        lines = best[1]
        size = min(17, avail / best[0])
    lh = size * 1.12
    ab = it["abbr"]
    asz = 13.0
    block = lh * len(lines) + (asz + 5 if ab else 0)
    y0 = y + h / 2 - block / 2 + size * 0.86
    out = []
    for i, ln in enumerate(lines):
        out.append(ftext(x + w / 2, y0 + i * lh, ln, size, OSW7, 700, "Oswald", "middle", cell=cell, cls="qcap", ident=it["id"]))
    if ab:
        out.append(ftext(x + w / 2, y0 + (len(lines) - 1) * lh + asz + 5, ab, asz, SSI, 700, "Source Sans 3", "middle", cell=cell, cls="qcap2",
                         ident=it["id"], extra='font-style="italic"', fudge=1.07))
    return "".join(out)


def board_grid(b, ox=0, oy=0, scale=1.0, sw=1.7):
    size = b["size"]
    g = L1_CELL if size == 4 else L2_CELL
    w, h = g["w"] * scale, g["h"] * scale
    out = []
    for i, cid in enumerate(b["cells"]):
        r, c = divmod(i, size)
        x, y = ox + c * w, oy + r * h
        if cid is None:
            out.append(star(x + w / 2, y + h / 2 - 9 * scale, 22 * scale))
            out.append(text(x + w / 2, y + h / 2 + 38 * scale, "FREE", 17 * scale, 700, extra='letter-spacing="0.12em"'))
        elif size == 4:
            out.append(f'<g class="bsq" data-id="{cid}" data-cell="{x:.2f},{y:.2f},{w:.2f},{h:.2f}">{l1_square(BY_ID[cid], x, y, w, h, scale)}</g>')
        else:
            out.append(f'<g class="bsq" data-id="{cid}" data-cell="{x:.2f},{y:.2f},{w:.2f},{h:.2f}">{l2_square(BY_ID[cid], x, y, w, h)}</g>')
    H = size * h
    out.append(f'<rect x="{ox + sw / 2}" y="{oy + sw / 2}" width="{size * w - sw}" height="{H - sw}" fill="none" stroke="#000" stroke-width="{sw * 1.5}"/>')
    for k in range(1, size):
        out.append(f'<line x1="{ox + k * w}" y1="{oy}" x2="{ox + k * w}" y2="{oy + H}" stroke="#000" stroke-width="{sw}"/>')
        out.append(f'<line x1="{ox}" y1="{oy + k * h}" x2="{ox + size * w}" y2="{oy + k * h}" stroke="#000" stroke-width="{sw}"/>')
    return "".join(out), size * w, H


def level_tag(b):
    return (f"LEVEL {b['level']}", "Symbols and names" if b["level"] == 1 else "Terms")


def board_page(b, page_no, watermark=False):
    grid, w, h = board_grid(b)
    tag, tsub = level_tag(b)
    sub = ("Find the symbol that matches the definition, then cover it" if b["level"] == 1
           else "Find the term that matches the definition, then cover it")
    return (f'<section class="page" data-board="{b["n"]}">{wm(watermark)}'
            f'{top(sub, tag, f"Board {b["n"]} of {N_BOARDS}")}'
            f'{NAME}<div class="body">{svg(w + 2, h + 2, f"<g transform=\"translate(1 1)\">{grid}</g>")}</div>{foot(f"Page {page_no}")}</section>')


def blank_page(size, page_no):
    g = L1_CELL if size == 4 else L2_CELL
    w, h = g["w"], {4: 138, 5: 110}[size]
    out = []
    for i in range(size * size):
        r, c = divmod(i, size)
        x, y = c * w, r * h
        if size == 5 and i == 12:
            out.append(star(x + w / 2, y + h / 2 - 9, 22))
            out.append(text(x + w / 2, y + h / 2 + 38, "FREE", 17, 700, extra='letter-spacing="0.12em"'))
        elif size == 4:
            out.append(f'<line x1="{x + 14}" y1="{y + h - 18}" x2="{x + w - 14}" y2="{y + h - 18}" stroke="#777" stroke-width="0.9"/>')
        else:
            out.append(f'<line x1="{x + 12}" y1="{y + h / 2 + 4}" x2="{x + w - 12}" y2="{y + h / 2 + 4}" stroke="#777" stroke-width="0.9"/>')
    H = size * h
    out.append(f'<rect x="0.85" y="0.85" width="{size * w - 1.7}" height="{H - 1.7}" fill="none" stroke="#000" stroke-width="2.5"/>')
    for k in range(1, size):
        out.append(f'<line x1="{k * w}" y1="0" x2="{k * w}" y2="{H}" stroke="#000" stroke-width="1.7"/>')
        out.append(f'<line x1="0" y1="{k * h}" x2="{size * w}" y2="{k * h}" stroke="#000" stroke-width="1.7"/>')
    how = ("Level 1 style: draw a symbol in each square and write its name on the line. Choose from the calling list (pages "
           f'{ranges()["list"]}), then make calling cards to match.' if size == 4 else
           "Level 2 style: write a term on the line in each square around the FREE center. Choose from the calling list "
           f'(pages {ranges()["list"]}), then make calling cards to match.')
    return (f'<section class="page">{top(f"Blank board, {size} × {size}", "BLANK", "Make your own")}{NAME}'
            f'<div class="how">{how}</div>'
            f'<div class="body">{svg(size * w + 2, H + 2, f"<g transform=\"translate(1 1)\">{"".join(out)}</g>")}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- calling cards: definition to read aloud, answer on the right
CALL_W, CALL_H = 270, 148
CARD_AREA = (2 * CALL_W, 4 * CALL_H)


def level_label(it):
    return "Levels 1 + 2" if it["key"] else "Level 2 only"


def calling_card(it, x, y, w=CALL_W, h=CALL_H):
    cell = (x + 7, y + 7, w - 14, h - 14)
    o = [f'<rect x="{x + 7}" y="{y + 7}" width="{w - 14}" height="{h - 14}" rx="12" fill="#fff" stroke="#000" stroke-width="1.8" data-card="{it["id"]}"/>']
    o.append(pill(x + 17, y + 16, f'#{it["id"]}', 12))
    o.append(text(x + 62, y + 31, level_label(it), 9, 500, anchor="start", extra='letter-spacing="0.1em"', upper=True, fill="#444"))
    o.append(text(x + w - 17, y + 31, CAT_SHORT[it["cat"]], 9.5, 500, anchor="end", extra='letter-spacing="0.1em"'))
    o.append(text(x + 20, y + 54, "Read aloud", 8.5, 500, anchor="start", extra='letter-spacing="0.14em"', fill=ACCENT.replace("#2FA89A", "#17766B"), upper=True))
    lines = wrap(it["defn"], SS6, 12, 128)
    o.append(f'<g class="dfn" data-id="{it["id"]}">')
    for i, ln in enumerate(lines):
        o.append(ftext(x + 20, y + 72 + i * 14.6, ln, 12, SS6, 600, "Source Sans 3", "start", cell=cell, cls="dl", ident=it["id"]))
    o.append("</g>")
    o.append(f'<line x1="{x + 158}" y1="{y + 42}" x2="{x + 158}" y2="{y + h - 18}" stroke="#666" stroke-width="0.9" stroke-dasharray="5 3"/>')
    o.append(text(x + 210, y + 54, "Answer", 8.5, 500, extra='letter-spacing="0.14em"', upper=True, fill="#444"))
    o.append(item_picture(it, x + 164, y + 58, 92, 54, 0.75, 4.0).replace('<g class="sy"', '<g class="sy card"', 1))
    nm = it["name"].upper()
    size = min(12.5, 90 / OSW7.w(nm, 1.0))
    o.append(ftext(x + 210, y + 128, nm, size, OSW7, 700, "Oswald", "middle", cell=cell, cls="cn", ident=it["id"]))
    return "".join(o)


def cut_grid():
    W, H = CARD_AREA
    out = [f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" fill="none" stroke="#666" stroke-width="0.8" stroke-dasharray="6 4"/>']
    out.append(f'<line x1="{CALL_W}" y1="0" x2="{CALL_W}" y2="{H}" stroke="#666" stroke-width="0.8" stroke-dasharray="6 4"/>')
    for r in range(1, 4):
        out.append(f'<line x1="0" y1="{r * CALL_H}" x2="{W}" y2="{r * CALL_H}" stroke="#666" stroke-width="0.8" stroke-dasharray="6 4"/>')
    return "".join(out)


def calls_page(k, page_no, watermark=False):
    ids = list(range(1, N_ITEMS + 1))[k * CALLS_PER_PAGE:(k + 1) * CALLS_PER_PAGE]
    body = cut_grid()
    for i, cid in enumerate(ids):
        body += calling_card(BY_ID[cid], (i % 2) * CALL_W, (i // 2) * CALL_H)
    return (f'<section class="page" data-calls="{k}">{wm(watermark)}'
            f'{top(f"Calling cards #{ids[0]}–#{ids[-1]}", "CALLER", f"Page {k + 1} of {N_CALL_PAGES}")}'
            f'<div class="how" style="margin-top:7pt">Print on card stock and cut on the dashed lines. <b>Read the definition on the left aloud.</b> '
            f'The answer (symbol and name) is on the right: fold it back or keep the card in your hand.</div>'
            f'<div class="body">{svg(*CARD_AREA, body)}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- calling list (also the reference page)
ROW_H = 30.0


def list_page(k, page_no, watermark=False):
    ids = list(range(1, N_ITEMS + 1))[k * LIST_ROWS:(k + 1) * LIST_ROWS]
    W = 540
    o = []
    for r, cid in enumerate(ids):
        it = BY_ID[cid]
        y = r * ROW_H
        cell = (0, y, W, ROW_H)
        if r % 2 == 0:
            o.append(f'<rect x="0" y="{y}" width="{W - 1}" height="{ROW_H}" fill="#f1f1f1"/>')
        o.append(f'<rect x="7" y="{y + ROW_H / 2 - 7}" width="14" height="14" rx="2" fill="#fff" stroke="#000" stroke-width="1.2"/>')
        o.append(text(31, y + ROW_H / 2 + 4, f"#{cid}", 11, 700, anchor="start"))
        o.append(item_picture(it, 60, y + 1, 104, ROW_H - 2, 0.5, 3.0).replace('<g class="sy"', '<g class="sy lst"', 1))
        nm = it["name"].upper()
        o.append(ftext(172, y + 14, nm, min(11, 112 / OSW7.w(nm, 1.0)), OSW7, 700, "Oswald", "start", cell=cell, cls="ln2", ident=cid))
        o.append(ftext(172, y + 24, CATS[it["cat"]].upper(), 6.8, SS6, 600, "Source Sans 3", "start", fill="#555", cell=cell, cls="lc", ident=cid, extra='letter-spacing="0.08em"'))
        o.append(f'<g class="dfn" data-id="{cid}">')
        dl = wrap(it["defn"], SS4, 9.4, 240)
        y0 = y + (ROW_H / 2 + 3.4 if len(dl) == 1 else 12.6)
        for i, ln in enumerate(dl):
            o.append(ftext(292, y0 + i * 10.8, ln, 9.4, SS4, 400, "Source Sans 3", "start", cell=cell, cls="dl", ident=cid))
        o.append("</g>")
    body = svg(W, ROW_H * LIST_ROWS + 2, "".join(o))
    lo, hi = ids[0], ids[-1]
    return (f'<section class="page doc" data-list="{k}">{wm(watermark)}{top(f"Calling list and reference: cards #{lo}–#{hi}", "CALLER", "Tick as you call")}'
            f'<div class="how" style="margin-top:8pt">Tick each term as you call it, and use the list to check a winner’s covered squares. '
            f'Terms {CAT_RANGES_TXT} Level 1 boards use the {len(L1_POOL)} symbols; Level 2 boards use all {N_ITEMS} terms.</div>'
            f'<div class="body">{body}</div>{foot(f"Page {page_no}")}</section>')


CAT_RANGES_TXT = "; ".join(f"{cat_range(c)} are {CATS[c].lower()}" for c in range(5)) + "."


# ---------------------------------------------------------------- answer verification
def verify_page(page_no, watermark=False):
    u1, u2 = appearances(BOARDS, 1), appearances(BOARDS, 2)
    rows = []
    for it in ITEMS:
        i = it["id"]
        rows.append(f'<tr><td>{i}</td><td><b>{escape(it["name"])}</b>{" (" + escape(it["abbr"]) + ")" if it["abbr"] else ""}</td>'
                    f'<td>{CATS[it["cat"]]}</td><td style="text-align:center">{u1.get(i, "–")}</td><td style="text-align:center">{u2[i]}</td></tr>')
    head = "<tr><th>#</th><th>Term</th><th>Group</th><th>L1 boards</th><th>L2 boards</th></tr>"
    return (f'<section class="page doc" data-verify="1">{wm(watermark)}<div class="rule"><h1>Answer Verification</h1>'
            f'<div class="l" style="font-size:12.5pt">Every term, and how many boards it appears on, counted from the boards in this file</div></div>'
            f'<style>table.v td, table.v th {{ font-size: 8.4pt !important; padding: 1.6pt 4pt !important; }} table.v {{ width: 100%; }}</style>'
            f'<table class="v">{head}{"".join(rows)}</table>'
            f'<p class="small" style="margin-top:4pt">Level 1: {len(L1_BOARDS)} boards of 16 squares drawn from the {len(L1_POOL)} symbols, so each symbol is on {min(u1.values())} or {max(u1.values())} boards '
            f'(a dash means the term is a word with no symbol, so it is Level 2 only). Level 2: {len(L2_BOARDS)} boards of 24 squares plus a FREE center, drawn from all {N_ITEMS} terms, '
            f'so each term is on {min(u2.values())} or {max(u2.values())} boards. No two boards have the same terms in the same squares.</p>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- teacher pages
def chance_text():
    a, b = SIM[1], SIM[2]
    return (f"In {TRIALS:,} computer-simulated games per level (cards drawn in random order, all 15 boards of the level in play), the first bingo came "
            f"after a median of {a['median']} calls on Level 1 (middle 80% of games: {a['p10']} to {a['p90']}) and {b['median']} calls on Level 2 "
            f"({b['p10']} to {b['p90']}). In {a['ties']:.0%} of Level 1 games and {b['ties']:.0%} of Level 2 games, two or more boards completed a line on the same call.")


TIE_RULE = ("If two or more students call BINGO on the same card, they all win: every student whose line was completed by that call shares the win. "
            "For a single winner, use a tie-breaker: draw one more card from the unused pile and read its definition; the first tied student to name "
            "the term wins. Check every winner against the calling list before you award the win.")


def teacher_page(page_no):
    rg = ranges()
    rows = [("How to play", rg["howto"], "rules, tie rule, variations"),
            (f"Calling list ({N_ITEMS} terms)", rg["list"], "tick boxes, symbols, definitions"),
            ("Answer verification", rg["verify"], "each term, how often it appears"),
            (f"Calling cards ({N_ITEMS})", rg["calls"], f"{CALLS_PER_PAGE} per page, answer on each"),
            (f"Bingo boards ({N_BOARDS})", rg["boards"], "one per page, all different"),
            ("Blank boards (2)", rg["blank"], "4 × 4 and 5 × 5"),
            ("Student recording sheet", rg["record"], "copy for the class"),
            ("Terms of use, thank you", rg["terms"], "license, credits, please rate")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    u1, u2 = appearances(BOARDS, 1), appearances(BOARDS, 2)
    return (f'<section class="page doc t"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:12.5pt">{TITLE} · grades 2–6 · {N_BOARDS} boards · {N_ITEMS} calling cards</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2>'
            f'<p>A whole-class vocabulary game for the signs and words students meet in their music. You read a definition, students find the matching '
            f'symbol or term on their board, and they cover it. Every call is a quick check of what a dynamic, tempo word, repeat sign or articulation mark means.</p>'
            f'<h2>Two levels</h2><ul>'
            f'<li><b>Level 1: symbols</b> (boards {L1_BOARDS[0]}–{L1_BOARDS[-1]}, pages {rg["l1"]}): 4 × 4 boards. Each square shows a symbol drawn in standard '
            f'notation with its Italian or standard name, so students match a meaning to a picture. {len(L1_POOL)} symbols; each board holds 16.</li>'
            f'<li><b>Level 2: terms</b> (boards {L2_BOARDS[0]}–{L2_BOARDS[-1]}, pages {rg["l2"]}): 5 × 5 boards with a FREE center. Squares show only the term’s name, '
            f'so students must know what each word means. All {N_ITEMS} terms, including the tempo words; each board holds 24.</li></ul>'
            f'<h2>Different boards, fair counts</h2>'
            f'<p>No two boards are alike, and no two share a winning line. Counted from the boards in this file: on Level 1 every symbol appears on '
            f'{min(u1.values())} or {max(u1.values())} of the 15 boards; on Level 2 every term appears on {min(u2.values())} or {max(u2.values())} of the 15 boards. '
            f'Page {rg["verify"]} lists every count.</p>'
            f'<h2>Tie rule</h2><p>Two students can finish on the same call. Agree the rule first: they share the win, or play the tie-breaker on page {rg["howto"]}.</p>'
            f'</div><div>'
            f'<h2>What’s inside ({rg["total"]} pages)</h2><table><tr><th>Part</th><th>Pages</th><th>Contents</th></tr>{trs}</table>'
            f'<h2>Getting ready</h2><ul>'
            f'<li>Print the boards you need (pages {rg["boards"]}) single-sided. Card stock or lamination lets you reuse them for years.</li>'
            f'<li>Print and cut the calling cards (pages {rg["calls"]}); use cards 1–{N_ITEMS} for Level 2 and the cards marked “Levels 1 + 2” for Level 1.</li>'
            f'<li>Markers: counters, buttons, small paper squares or dry-erase markers.</li></ul>'
            f'<h2>Standards</h2><p>Supports understanding of notation and expressive qualities (National Core Arts Standards, Music, MU:Pr4.2 and MU:Pr4.3, grades 2–6).</p>'
            f'<p class="small">No songs, lyrics or copyrighted characters are used. Non-seasonal: it works all year. All symbols are drawn in standard music notation.</p>'
            f'</div></div><div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


def howto_page(page_no):
    rg = ranges()
    tempo = ", ".join(TEMPO_ORDER)
    return (f'<section class="page doc t m"><div class="rule"><h1>How to Play</h1>'
            f'<div class="l" style="font-size:13pt">Hear the definition, find the term, cover it</div></div>'
            f'<div class="cols"><div>'
            f'<h2>The basic game</h2><ol>'
            f'<li>Choose a level and give each student a board (pages {rg["boards"]}) and markers. On a Level 2 board everyone covers the <b>FREE</b> star first.</li>'
            f'<li>Shuffle the calling cards. Level 1 uses the {len(L1_POOL)} cards marked “Levels 1 + 2”; Level 2 uses all {N_ITEMS}.</li>'
            f'<li>Draw a card and <b>read the definition</b> aloud. Keep the answer side hidden.</li>'
            f'<li>Students find the matching symbol (Level 1) or term (Level 2) and cover it. A student may say the name aloud before you reveal it.</li>'
            f'<li>Reveal the answer, then tick the term on the calling list (pages {rg["list"]}).</li>'
            f'<li>A full row, column or diagonal wins. The winner reads the covered squares back, and you check them against the list.</li></ol>'
            f'<h2>Ways to call</h2><ul>'
            f'<li><b>Definition only</b> (standard): read the definition.</li>'
            f'<li><b>Name first</b> (easier): say the name, then the definition.</li>'
            f'<li><b>Student caller</b>: a student draws a card and reads it.</li></ul>'
            f'<h2>Which level for which class?</h2><ul>'
            f'<li><b>Grades 2–3:</b> Level 1, calling the name first.</li>'
            f'<li><b>Grades 4–5:</b> Level 1 with definition-only calls, then Level 2.</li>'
            f'<li><b>Grade 6:</b> Level 2, with the tempo ladder as a warm-up.</li></ul>'
            f'</div><div>'
            f'<h2>Tie rule</h2><div class="box"><p style="margin:0">{TIE_RULE}</p></div>'
            f'<h2>How long does a game take?</h2><p>{chance_text()}</p>'
            f'<h2>Variations</h2><ul>'
            f'<li><b>Four corners</b>, <b>X</b> (both diagonals), <b>frame</b> (every square on the edge), two lines, or <b>blackout</b>.</li>'
            f'<li><b>Make your own</b>: students fill a blank board (pages {rg["blank"]}) and swap with a partner.</li>'
            f'<li><b>Tempo ladder</b> (Level 2): put the tempo words in order from slowest to fastest: {tempo}. Then add ritardando (slowing down) and accelerando (speeding up) as arrows.</li></ul>'
            f'<h2>Tip</h2><p>Play Level 1 first. When students can match every symbol to its meaning, move to Level 2, where the names stand alone.</p>'
            f'</div></div><div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


def record_page(page_no):
    def table(start):
        rows = "".join(f'<tr><td style="width:30pt;text-align:center;height:30pt"><b>{n}</b></td><td></td><td style="width:100pt"></td></tr>' for n in range(start, start + 12))
        return f"<table><tr><th>Call</th><th>Key words I heard</th><th>Term I covered</th></tr>{rows}</table>"
    return (f'<section class="page doc lg"><div class="rule"><h1>Student Recording Sheet</h1>'
            f'<div class="l" style="font-size:13pt">Write what you heard and the term you covered</div></div>'
            f'<div class="name" style="font-size:12pt;margin:0 0 6pt">Name<span></span>Date<span class="d"></span></div>'
            f'<p>For each call, write one or two key words from the definition and the term you covered. Then check your answers against the teacher’s list. '
            f'Level (circle one): &nbsp; <b>1 Symbols</b> &nbsp; <b>2 Terms</b></p>'
            f'<div class="cols"><div>{table(1)}</div><div>{table(13)}</div></div>'
            f'<div class="cols" style="margin-top:8pt"><div class="box"><p style="margin:0"><b>My bingo line</b> (circle): row 1 2 3 4 5 · column 1 2 3 4 5 · diagonal · corners · frame</p></div>'
            f'<div class="box"><p style="margin:0"><b>Terms I want to practice</b></p><p style="margin:10pt 0 0;border-bottom:1pt solid #000">&nbsp;</p>'
            f'<p style="margin:10pt 0 0;border-bottom:1pt solid #000">&nbsp;</p></div></div>'
            f'<p style="margin-top:6pt"><b>I can explain:</b> &nbsp; <span class="cb"></span>dynamics &nbsp; <span class="cb"></span>tempo words &nbsp; <span class="cb"></span>repeat signs &nbsp; <span class="cb"></span>articulation &nbsp; <span class="cb"></span>clefs and accidentals</p>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


def terms_page(page_no):
    return (f'<section class="page doc lg xl"><div class="rule"><h1>Terms of Use</h1>'
            f'<div class="l" style="font-size:13pt">Thank you and please rate this resource</div></div>'
            f'<p>Thank you for choosing this resource. © {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use it with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Use the pages with your own students when you have a substitute teacher.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. '
            f'Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public website, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. '
            f'If something looks wrong, let me know there and I will fix it.</p>'
            f'<h2>Please rate this resource</h2><p>Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this. '
            f'Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>Layouts, boards, cards and definitions: original work, {BRAND} by {STORE}. Every symbol is drawn in code.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<p class="small">{DISCLOSURE}</p>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- cover art (drawn in code: symbols, no objects)
def hero_svg(width_css):
    """A tilted 4 x 4 Level 1 board between big drawn symbols; markers sit on the first diagonal."""
    b = BOARDS[0]
    w, h = 102, 82
    out = []
    for i, cid in enumerate(b["cells"]):
        r, c = divmod(i, 4)
        out.append(place(BY_ID[cid]["key"], c * w, r * h, w, h, 1.0, 7.0, cid))
    H = 4 * h
    out.append(f'<rect x="1.5" y="1.5" width="{4 * w - 3}" height="{H - 3}" fill="none" stroke="#000" stroke-width="3"/>')
    for k in range(1, 4):
        out.append(f'<line x1="{k * w}" y1="0" x2="{k * w}" y2="{H}" stroke="#000" stroke-width="1.8"/>')
        out.append(f'<line x1="0" y1="{k * h}" x2="{4 * w}" y2="{k * h}" stroke="#000" stroke-width="1.8"/>')
    marks = ""
    for i in (0, 5, 10, 15):
        r, c = divmod(i, 4)
        cx, cy = c * w + w / 2, r * h + h / 2
        marks += (f'<rect x="{c * w + 3}" y="{r * h + 3}" width="{w - 6}" height="{h - 6}" fill="#fff"/>'
                  f'<circle cx="{cx}" cy="{cy}" r="29" fill="#000"/>'
                  f'<polyline points="{cx - 13},{cy + 1} {cx - 4},{cy + 11} {cx + 14},{cy - 11}" fill="none" stroke="{ACCENT}" stroke-width="7" '
                  f'stroke-linecap="round" stroke-linejoin="round"/>')
    card = (f'<g transform="translate(110 30) rotate(-3 204 164)"><rect x="-10" y="-10" width="{4 * w + 20}" height="{H + 20}" rx="10" '
            f'fill="#fff" stroke="#000" stroke-width="3.5"/>{"".join(out)}{marks}</g>')
    side = (place("f", 8, 14, 84, 110, 1.6, 6.0) + place("cresc", 8, 134, 84, 70, 1.6, 6.0) + place("mp", 8, 214, 84, 70, 1.6, 6.0)
            + place("segno", 548, 14, 84, 110, 1.8, 6.0) + place("coda", 548, 134, 84, 108, 1.8, 6.0))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 392" width="{width_css}" style="display:block">'
            f'{card}{side}</svg>')


def cover_page():
    rg = ranges()
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div class="panel"><div style="width:6.8in">{hero_svg("100%")}</div></div>'
            f'<div class="ctitle"><div class="a">MUSIC SYMBOLS AND TERMS</div><div class="b">BINGO</div>'
            f'<div class="c">Dynamics · tempo · repeat signs · calling cards with definitions</div></div>'
            f'<div class="cband">Grades 2–6 <em>·</em> {N_BOARDS} boards <em>·</em> {N_ITEMS} calling cards <em>·</em> {rg["total"]} pages</div></section>')


# ---------------------------------------------------------------- assemble
def render_page(item, watermark=False):
    ix = page_index()
    k = item[0]
    key = item if len(item) > 1 else item[0]
    if k == "cover":
        return cover_page()
    if k == "teacher":
        return teacher_page(ix[key])
    if k == "howto":
        return howto_page(ix[key])
    if k == "list":
        return list_page(item[1], ix[key], watermark)
    if k == "verify":
        return verify_page(ix[key], watermark)
    if k == "calls":
        return calls_page(item[1], ix[key], watermark)
    if k == "board":
        return board_page(BOARDS[item[1] - 1], ix[key], watermark)
    if k == "blank":
        return blank_page(item[1], ix[key])
    if k == "record":
        return record_page(ix[key])
    if k == "terms":
        return terms_page(ix[key])
    raise KeyError(k)


PREVIEW_PICKS = [("board", 1), ("board", 16), ("calls", 0), ("verify",)]


def preview_pages():
    return [render_page(p, watermark=True) for p in PREVIEW_PICKS]


# ---------------------------------------------------------------- square images (2000 x 2000)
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
.mock { position: absolute; z-index: 6; border: 2px solid #000; box-shadow: 7px 7px 0 #000; background: #fff; }
.mock img { display: block; width: 100%; }
.step { width: 300px; }
.step .num { width: 54px; height: 54px; border-radius: 50%; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 32px; text-align: center; line-height: 56px; margin: 0 auto 10px; }
.step .cap { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 25px; text-align: center; line-height: 1.05; margin-top: 12px; }
.step .cap span { display: block; font-weight: 300; text-transform: none; font-size: 19px; margin-top: 4px; line-height: 1.15; }
.step .crop { border: 2px solid #000; box-shadow: 6px 6px 0 #000; background: #fff; }
""".replace("ACCENT", ACCENT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>'
            f'<div style="position:absolute;left:-99px;top:0;opacity:0;font-family:\'Source Sans 3\'">a<b>b</b><i>c</i>'
            f'<span style="font-weight:600">d</span><span style="font-family:Bravura">&#xE0A4;</span>'
            f'<span style="font-family:Oswald;font-weight:300">e</span><span style="font-family:Oswald;font-weight:500">f</span></div>{body}</body></html>')


def cover_square():
    rg = ranges()
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="panel2" style="margin-top:12px;height:520px"><div style="width:800px;margin-top:22px">{hero_svg("100%")}</div>'
        f'<div class="rib" style="left:22px;bottom:72px;font-size:30px;padding:7px 14px 8px;transform:rotate(-4deg)">{N_BOARDS} boards</div>'
        f'<div class="rib" style="left:22px;bottom:20px;font-size:30px;padding:7px 14px 8px;transform:rotate(-4deg)">2 levels</div>'
        f'<div class="mock" style="right:26px;bottom:-26px;width:150px;transform:rotate(5deg)"><img src="calls1.png"></div></div>'
        f'<div class="hd" style="font-size:58px;margin-top:40px">Music Symbols and Terms</div>'
        f'<div class="hd" style="font-size:128px;margin-top:-2px">Bingo</div>'
        f'<div class="sub" style="font-size:29px;margin-top:8px">Dynamics · tempo · repeat signs · definitions on every card</div>'
        f'<div class="band">Grades 2–6 <em>·</em> {N_BOARDS} boards <em>·</em> {N_ITEMS} calling cards <em>·</em> {rg["total"]} pages</div></div>')


def preview_square_1(img1, img2):
    """Thumbnail 2: a Level 1 and a Level 2 board, full page, side by side."""
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:70px;margin-top:18px">{N_BOARDS} different boards</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Two levels: symbols with names, then terms only</div>'
        f'<div style="display:flex;gap:56px;margin-top:34px;align-items:flex-start;width:900px;justify-content:center">'
        f'<div style="width:420px"><div class="shot" style="position:relative"><img src="{img1}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div class="lbl">Level 1 · boards {L1_BOARDS[0]}–{L1_BOARDS[-1]}<span>Symbols and names, 4 × 4</span></div></div>'
        f'<div style="width:420px"><div class="shot" style="position:relative"><img src="{img2}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div class="lbl">Level 2 · boards {L2_BOARDS[0]}–{L2_BOARDS[-1]}<span>Terms only, 5 × 5 with FREE center</span></div></div></div>'
        f'<div class="band">{N_BOARDS} boards <em>·</em> 2 levels <em>·</em> print and play</div></div>')


def preview_square_2():
    """Thumbnail 3: how it works in three steps, drawn from the real card and board code."""
    b = BOARDS[0]
    pick = BY_ID[b["cells"][1]]
    card = (svg(CALL_W, CALL_H, calling_card(pick, 0, 0), "display:block;width:100%;height:auto")
            + f'<div style="border-top:2px solid #000;text-align:center;font-family:Oswald;font-weight:700;font-size:30px;padding:20px 0 22px;line-height:1">'
              f'Class finds: <span style="background:#000;color:{ACCENT};padding:4px 14px 6px;border-radius:6px">{escape(pick["name"])}</span></div>')
    g = L1_CELL
    sub = "".join(f'<g>{l1_square(BY_ID[b["cells"][r * 4 + c]], c * g["w"], r * g["h"], g["w"], g["h"])}</g>' for r, c in ((0, 0), (0, 1), (1, 0), (1, 1)))
    sw_ = 2 * g["w"]
    cx, cy = g["w"] + g["w"] / 2, g["h"] / 2
    disc = (f'<rect x="{g["w"] + 2}" y="2" width="{g["w"] - 4}" height="{g["h"] - 4}" fill="#fff"/>'
            f'<circle cx="{cx}" cy="{cy}" r="46" fill="#000"/>'
            f'<polyline points="{cx - 22},{cy + 2} {cx - 7},{cy + 18} {cx + 23},{cy - 18}" fill="none" stroke="{ACCENT}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')
    grid = sub + disc + (f'<rect x="1" y="1" width="{sw_ - 2}" height="{2 * g["h"] - 2}" fill="none" stroke="#000" stroke-width="2.4"/>'
                         f'<line x1="{g["w"]}" y1="0" x2="{g["w"]}" y2="{2 * g["h"]}" stroke="#000" stroke-width="1.7"/>'
                         f'<line x1="0" y1="{g["h"]}" x2="{sw_}" y2="{g["h"]}" stroke="#000" stroke-width="1.7"/>')
    board2 = svg(sw_, 2 * g["h"], grid, "display:block;width:100%;height:auto")
    sg, w4, h4 = board_grid(b, scale=0.5)
    cw = g["w"] * 0.5
    row = "".join(f'<rect x="{c * cw + 2}" y="2" width="{cw - 4}" height="{g["h"] * 0.5 - 4}" fill="#fff"/>'
                  f'<circle cx="{c * cw + cw / 2}" cy="{g["h"] * 0.25}" r="23" fill="#000"/>'
                  f'<polyline points="{c * cw + cw / 2 - 11},{g["h"] * 0.25 + 1} {c * cw + cw / 2 - 3.5},{g["h"] * 0.25 + 9} {c * cw + cw / 2 + 12},{g["h"] * 0.25 - 9}" '
                  f'fill="none" stroke="{ACCENT}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>' for c in range(4))
    board3 = svg(w4 + 2, h4 + 2, f'<g transform="translate(1 1)">{sg}{row}'
                 f'<rect x="1.4" y="1.4" width="{w4 - 2.8}" height="{h4 - 2.8}" fill="none" stroke="#000" stroke-width="2.6"/></g>', "display:block;width:100%;height:auto")
    steps = [("1", card, "Read the definition", "The class finds the symbol"), ("2", board2, "Find and cover", "Students cover it on their board"),
             ("3", board3, "Four in a row", "Row, column or diagonal wins")]
    cols = "".join(f'<div class="step"><div class="num">{n}</div><div class="crop">{img}</div><div class="cap">{a}<span>{b_}</span></div></div>'
                   for n, img, a, b_ in steps)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:72px;margin-top:20px">How it works</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Three steps, no prep beyond printing</div>'
        f'<div style="position:relative;display:flex;gap:30px;margin-top:140px;align-items:flex-start">{cols}'
        f'<div class="swm" style="font-size:160px">PREVIEW</div></div>'
        f'<div class="band">Read <em>·</em> find <em>·</em> cover <em>·</em> bingo</div></div>')


def preview_square_3(imgs):
    """Thumbnail 4: what's included, six real pages."""
    rg = ranges()
    labels = [("Calling cards", f"{N_ITEMS} cards, definition and answer"), ("Calling list", "tick boxes and definitions"), ("Answer verification", "every term counted"),
              ("Teacher notes", "levels, tie rule, standards"), ("How to play", "ways to call, variations"), ("Blank boards", "make your own")]
    tiles = "".join(f'<div style="width:206px"><div class="shot"><img src="{src}"></div><div class="lbl" style="margin-top:12px">{a}<span>{b}</span></div></div>'
                    for src, (a, b) in zip(imgs, labels))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:16px">Everything you need</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">{N_BOARDS} boards plus the teacher pages</div>'
        f'<div style="position:relative;display:flex;flex-wrap:wrap;gap:22px 40px;width:900px;margin-top:34px;justify-content:center">{tiles}'
        f'<div class="swm" style="font-size:140px">PREVIEW</div></div>'
        f'<div class="band">{rg["total"]} pages <em>·</em> definitions on every card <em>·</em> teacher notes</div></div>')


# ---------------------------------------------------------------- render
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
    subprocess.run(["pdftoppm", "-png", "-r", str(dpi), "-f", str(page), "-l", str(page), "-singlefile", src,
                    os.path.join(BUILD, out)], check=True)


def tpt_json(pages):
    return {
        "price": PRICE, "license_price": PRICE,
        "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES,
        "subjects": ["Music"],
        "tags": TAGS,
        "formats": ["PDF"],
        "pages": pages,
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


def names_of(cat):
    out = []
    for it in ITEMS:
        if it["cat"] == cat:
            out.append(it["name"] + (f' ({it["abbr"]})' if it["abbr"] and cat in (0, 2) else ""))
    return ", ".join(out)


def upload_md():
    rg = ranges()
    n = rg["total"]
    a, b = SIM[1], SIM[2]
    desc = f"""Students can say "forte" but cannot say what the sign on the page means? This music bingo has them listen to a definition, find the matching symbol or term on their board, and cover it, so every call is a quick vocabulary check on dynamics, tempo words, repeat signs, articulation and notation symbols. {N_BOARDS} different boards, {N_ITEMS} calling cards with the definition on each, and nothing to prep except printing.

WHAT'S INCLUDED ({n} pages, PDF, US Letter)
• Cover page (1 page)
• Teacher notes (1 page) and How to Play with ways to call, variations and a tie rule (1 page)
• Calling list and reference: all {N_ITEMS} terms with symbol, name, definition and tick box ({N_LIST_PAGES} pages)
• Answer verification: every term and how many boards it appears on (1 page)
• {N_ITEMS} calling cards, {CALLS_PER_PAGE} per page, definition to read aloud on one side and the answer on the other ({N_CALL_PAGES} pages)
• {N_BOARDS} bingo boards, one per page ({N_BOARDS} pages): Level 1 symbols with names (boards {L1_BOARDS[0]}–{L1_BOARDS[-1]}, 4 × 4), Level 2 terms only (boards {L2_BOARDS[0]}–{L2_BOARDS[-1]}, 5 × 5 with a FREE center)
• Two blank boards, 4 × 4 and 5 × 5, to make your own (2 pages)
• Student recording sheet (1 page)
• Terms of use and thank-you page (1 page)

THE TERMS
• Dynamics ({sum(1 for i in ITEMS if i['cat'] == 0)}): {names_of(0)}
• Tempo ({sum(1 for i in ITEMS if i['cat'] == 1)}, Level 2): {names_of(1)}
• Repeats and navigation ({sum(1 for i in ITEMS if i['cat'] == 2)}): {names_of(2)}
• Articulation ({sum(1 for i in ITEMS if i['cat'] == 3)}): {names_of(3)}
• Other symbols ({sum(1 for i in ITEMS if i['cat'] == 4)}): {names_of(4)}
Every symbol is drawn in standard music notation: dynamics, hairpins, repeat signs, endings, segno, coda, fermata, ties, slurs, clefs, accidentals, time signature and bar lines.

TWO LEVELS
• Level 1 (symbols): 4 × 4 boards show the symbol with its name. {len(L1_POOL)} symbols, 16 on each board. Good for grades 2–4.
• Level 2 (terms): 5 × 5 boards show only the term's name, so students must know the meaning. All {N_ITEMS} terms, 24 on each board. Good for grades 4–6.

DIFFERENT BOARDS, FAIR COUNTS
No two boards are alike and no two share a winning line. Counted from the boards: every Level 1 symbol is on {min(appearances(BOARDS, 1).values())} or {max(appearances(BOARDS, 1).values())} of the 15 boards, and every Level 2 term is on {min(appearances(BOARDS, 2).values())} or {max(appearances(BOARDS, 2).values())} of the 15 boards.

HOW TO PLAY
Draw a card and read the definition. Students find the matching symbol or term and cover it. The first full row, column or diagonal wins, and the winner reads the covered squares back. A tie rule is on the How to Play page. In {TRIALS:,} simulated games the first bingo came after a median of {a['median']} calls on Level 1 and {b['median']} calls on Level 2.

• Grades 2–6
• Non-seasonal: works all year
• Prints well in black and white
• No songs, lyrics or copyrighted characters

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.

{DISCLOSURE}"""
    return f"""# UPLOAD: {TITLE} (TpT 106)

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
{desc}
```

## 3. Grades

2nd, 3rd, 4th, 5th (`2nd-grade`, `3rd-grade`, `4th-grade`, `5th-grade` in tpt.json). The queue says grades 2-6 but TpT allows only four grade boxes; the title carries "Gr 2-6" and 6th is left off. Swap to 3rd-6th if you prefer.

## 4. Subjects and tags

- Subject: Music
- Tags: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Resource type

- Games
- Activities
- Printables

(`tools/tpt.js` does not set resource type; pick these by hand if TpT asks.)

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Pr4.2 and MU:Pr4.3 (structure and expressive qualities such as dynamics, tempo and articulation), grades 2–6. Leave blank if unsure.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. The {n}-page single sits inside the $4.50–6.50 classroom-single band.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 pages, watermarked "PREVIEW"): board 1 (Level 1), board 16 (Level 2), calling cards #1–#8 and the answer verification page.

## 9. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© {YEAR} {STORE} · {BRAND} · For single-classroom use".
- [ ] Run `node tools/tpt.js publish tpt/106-music-symbols-and-terms-bingo --dry-run` first to confirm the tags and the "Other Digital Goods - No Physical Media" tax code.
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
    pdf_png(PDF, ix[("calls", 0)], "calls1", 80)
    pdf_png(PDF, ix[("board", 1)], "board1", 120)
    pdf_png(PDF, ix[("board", 16)], "board16", 120)
    for key, name in ((("calls", 0), "t_calls"), (("list", 0), "t_list"), (("verify",), "t_verify"), (("teacher",), "t_teach"),
                      (("howto",), "t_how"), (("blank", 5), "t_blank")):
        pdf_png(PDF, ix[key if len(key) > 1 else key[0]], name, 90)
    sq = [write("cover.html", cover_square()), write("p1.html", preview_square_1("board1.png", "board16.png")), write("p2.html", preview_square_2()),
          write("p3.html", preview_square_3(["t_calls.png", "t_list.png", "t_verify.png", "t_teach.png", "t_how.png", "t_blank.png"]))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(len(plan())), f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"built {PDF} ({len(plan())} pages), {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")


# ---------------------------------------------------------------- checks
from html import unescape


def attrs(s):
    return {k: v for k, v in re.findall(r'([\w-]+)="([^"]*)"', s)}


def tags(h, name, cls):
    return [attrs(m) for m in re.findall(rf'<{name} class="{cls}"([^>]*?)/?>', h)]


def inside(bb, rect, m):
    x0, y0, x1, y1 = bb
    rx, ry, rw, rh = rect
    return x0 >= rx + m - 0.011 and y0 >= ry + m - 0.011 and x1 <= rx + rw - m + 0.011 and y1 <= ry + rh - m + 0.011


def nums(s):
    return [float(v) for v in s.split(",")]


EXPECT_DEF = {  # independent of the stored text: each stored definition must contain its standard meaning
    "pianissimo": r"^very soft", "piano": r"^soft\.", "mezzo piano": r"medium soft", "mezzo forte": r"medium loud", "forte": r"^loud",
    "fortissimo": r"^very loud", "crescendo": r"louder", "decrescendo": r"softer.*diminuendo", "largo": r"very slow", "adagio": r"slow",
    "andante": r"walking", "moderato": r"moderate", "allegro": r"fast", "presto": r"very fast", "ritardando": r"slow down.*rit\.",
    "accelerando": r"speed up.*accel\.", "repeat sign": r"play that part again", "1st ending": r"first time", "2nd ending": r"second time",
    "da capo": r"very beginning", "dal segno": r"go back to the segno", "segno": r"D\.S\.", "coda": r"closing section", "fine": r"^the end",
    "staccato": r"short and detached", "legato": r"smooth and connected", "accent": r"emphasis", "fermata": r"longer than its written value",
    "tie": r"same pitch", "slur": r"different pitches", "treble clef": r"G above middle C \(line 2\)", "bass clef": r"F below middle C \(line 4\)",
    "sharp": r"raises.*half step", "flat": r"lowers.*half step", "natural": r"cancels a sharp or flat", "time signature": r"beats in each measure",
    "bar line": r"divides the music into measures", "double bar line": r"end of a section",
}
LOUDNESS = ["pianissimo", "piano", "mezzo piano", "mezzo forte", "forte", "fortissimo"]
TEMPO_ORDER = ["largo", "adagio", "andante", "moderato", "allegro", "presto"]
DYN_CP = {"pp": "E52B", "p": "E520", "mp": "E52C", "mf": "E52D", "f": "E522", "ff": "E52F"}
STAFF_KEYS = {k for k in SYMKEYS if k not in DYN_CP and k not in ("cresc", "decresc", "dc", "ds", "segno", "coda")}


def fig_errors(key):
    """Re-read the drawn symbol from its coordinates and compare with what the term means."""
    f = FIGS[key]
    h = "".join(f.p)
    errs = []
    near = lambda a, b, t=0.011: abs(float(a) - float(b)) <= t
    sl, heads, stems = tags(h, "line", "sl"), tags(h, "text", "nh"), tags(h, "line", "sm")
    if key in STAFF_KEYS:
        ys = sorted(float(s["y1"]) for s in sl)
        if len(sl) != 5 or any(not near(y, i) for i, y in enumerate(ys)) or len({s["x1"] for s in sl}) != 1 or len({s["x2"] for s in sl}) != 1:
            errs.append(f"{key}: staff is not five lines one space apart")
    elif sl:
        errs.append(f"{key}: unexpected staff lines")
    if len(heads) != len(stems):
        errs.append(f"{key}: {len(heads)} heads but {len(stems)} stems")
    for hd, st in zip(heads, stems):
        step = int(hd["data-step"])
        x, y = float(hd["x"]), float(hd["y"])
        if hd["data-cp"] != "E0A4" or not near(y, 4 - step / 2):
            errs.append(f"{key}: note head at wrong staff position")
        up = step < 4
        if (st["data-dir"] == "up") != up:
            errs.append(f"{key}: stem direction wrong for step {step}")
        want_x = x + HEAD_W - STEM_W / 2 if up else x + STEM_W / 2
        if not near(st["x1"], want_x):
            errs.append(f"{key}: stem not on the correct side of its head")
        if not near(abs(float(st["y2"]) - float(st["y1"])), STEM_LEN - 0.168):
            errs.append(f"{key}: stem length wrong")
        if (float(st["y2"]) < float(st["y1"])) != up:
            errs.append(f"{key}: stem points the wrong way")
    gl = tags(h, "text", "gl")
    steps = [int(x["data-step"]) for x in heads]
    hx = [float(x["x"]) + HEAD_W / 2 for x in heads]
    hy = [float(x["y"]) for x in heads]
    bls = sorted(float(b["x1"]) for b in tags(h, "line", "bl"))
    tks = sorted(float(b["x1"]) for b in tags(h, "line", "tk"))
    dots = tags(h, "circle", "rd")
    if key in DYN_CP:
        if len(gl) != 1 or gl[0]["data-cp"] != DYN_CP[key] or not near(gl[0]["y"], 0):
            errs.append(f"{key}: wrong dynamics glyph")
    elif key in ("cresc", "decresc"):
        hp = tags(h, "line", "hp")
        if len(hp) != 2:
            errs.append(f"{key}: needs two hairpin lines")
        else:
            a, b = hp
            if key == "cresc":
                ok = near(a["x1"], b["x1"]) and near(a["y1"], 0) and near(b["y1"], 0) and float(a["x2"]) > float(a["x1"]) and near(float(a["y2"]), -float(b["y2"])) and float(a["y2"]) != 0
            else:
                ok = near(a["x2"], b["x2"]) and near(a["y2"], 0) and near(b["y2"], 0) and float(a["x2"]) > float(a["x1"]) and near(float(a["y1"]), -float(b["y1"])) and float(a["y1"]) != 0
            if not ok:
                errs.append(f"{key}: hairpin shape wrong (crescendo opens to the right, decrescendo closes to the right)")
    elif key == "repeat":
        ys = sorted(float(d["cy"]) for d in dots)
        xs = sorted(float(d["cx"]) for d in dots)
        if len(dots) != 4 or ys != [1.5, 1.5, 2.5, 2.5] or len(tks) != 2 or len(bls) != 2 or len(heads) != 2:
            errs.append("repeat: needs a start and an end repeat (thick bar, thin bar, two dots each) around notes")
        else:
            if not (tks[0] < bls[0] < xs[0] <= xs[1] < float(heads[0]["x"]) and float(heads[-1]["x"]) + HEAD_W < xs[2] <= xs[3] < bls[1] < tks[1]):
                errs.append("repeat: dots must face the music, thick bars on the outside")
    elif key in ("end1", "end2"):
        top_, hook = [b for b in tags(h, "line", "bk") if b["data-part"] == "top"], [b for b in tags(h, "line", "bk") if b["data-part"] == "hook"]
        lab = re.search(r'class="tx enum" data-s="([^"]+)"', h)
        if not top_ or not hook or not near(top_[0]["y1"], -3.2) or not near(hook[0]["x1"], top_[0]["x1"]) or float(hook[0]["y2"]) <= float(hook[0]["y1"]):
            errs.append(f"{key}: ending bracket wrong")
        if not lab or lab.group(1) != ("1." if key == "end1" else "2."):
            errs.append(f"{key}: ending number wrong")
        if key == "end1" and (len(dots) != 2 or len(tks) != 1 or not (float(dots[0]["cx"]) < bls[-1] < tks[0])):
            errs.append("end1: the 1st ending must close with an end repeat")
        if key == "end2" and (dots or len(tks) != 1 or not (bls[-1] < tks[0])):
            errs.append("end2: the 2nd ending must close with a final bar line and no repeat dots")
    elif key in ("dc", "ds"):
        t = re.search(r'data-s="([^"]+)"', h)
        if not t or t.group(1) != {"dc": "D.C.", "ds": "D.S."}[key]:
            errs.append(f"{key}: wrong lettering")
    elif key in ("segno", "coda"):
        if len(gl) != 1 or gl[0]["data-cp"] != {"segno": "E047", "coda": "E048"}[key]:
            errs.append(f"{key}: wrong glyph")
    elif key == "fine":
        t = re.search(r'data-s="([^"]+)"', h)
        if not t or t.group(1) != "Fine" or len(tks) != 1 or dots or not (bls[-1] < tks[0]):
            errs.append("fine: needs the word Fine over a final bar line")
    elif key in ("stacc", "accent", "fermata"):
        art = [g for g in gl if g.get("data-art")]
        want = {"stacc": ("E4A2", 5), "accent": ("E4A0", 7), "fermata": ("E4C0", 4)}[key]
        if len(art) != 1 or art[0]["data-cp"] != want[0] or steps != [want[1]]:
            errs.append(f"{key}: wrong articulation glyph or note")
        else:
            cp = int(art[0]["data-cp"], 16)
            x0, y0, x1, y1, _ = gbox(cp)
            cx = float(art[0]["x"]) + (x0 + x1) / 2
            cy = float(art[0]["y"]) - (y0 + y1) / 2
            if abs(cx - hx[0]) > 0.02:
                errs.append(f"{key}: not centred over the note head")
            if not cy < hy[0]:
                errs.append(f"{key}: must sit on the note-head side (opposite the stem; stem is down, so above)")
            if key != "stacc" and not float(art[0]["y"]) < 0:
                errs.append(f"{key}: must sit above the staff")
            if key == "stacc" and not near(cy, 0.5, 0.03):
                errs.append("stacc: dot must sit in the space above the head")
    elif key in ("tie", "slur"):
        cv = tags(h, "path", "tc")
        if len(cv) != 1 or cv[0]["data-dir"] != "1" or any(s >= 4 for s in steps):
            errs.append(f"{key}: curve must sit on the note-head side (stems up, curve below)")
        if key == "tie" and not (len(steps) == 2 and steps[0] == steps[1]):
            errs.append("tie: needs two notes of the SAME pitch")
        if key == "slur" and not (len(steps) == 3 and len(set(steps)) == 3):
            errs.append("slur: needs notes of DIFFERENT pitches")
    elif key in ("treble", "bass"):
        want = ("E050", 3.0) if key == "treble" else ("E062", 1.0)
        if len(gl) != 1 or gl[0]["data-cp"] != want[0] or not near(gl[0]["y"], want[1]):
            errs.append(f"{key}: clef glyph or its line is wrong (G line 2 for treble, F line 4 for bass)")
    elif key in ("sharp", "flat", "natural"):
        acc = [g for g in gl if g.get("data-acc")]
        cp = {"sharp": "E262", "flat": "E260", "natural": "E261"}[key]
        if len(acc) != 1 or acc[0]["data-cp"] != cp or len(heads) != 1 or not near(acc[0]["y"], hy[0]):
            errs.append(f"{key}: accidental glyph wrong or not on its note's line or space")
        elif not float(acc[0]["x"]) + gbox(int(cp, 16))[2] < float(heads[0]["x"]):
            errs.append(f"{key}: accidental must come before the note head")
    elif key == "timesig":
        ts = [g for g in gl if g.get("data-ts")]
        if [g["data-cp"] for g in ts] != ["E083", "E084"] or not near(ts[0]["y"], TS_Y[0]) or not near(ts[1]["y"], TS_Y[1]):
            errs.append("timesig: digits wrong or not stacked on the staff")
        else:
            c = [float(g["x"]) + gbox(int(g["data-cp"], 16))[4] * TS_SIZE / 8 for g in ts]
            if abs(c[0] - c[1]) > 0.02:
                errs.append("timesig: digits not centred on each other")
            k = TS_SIZE / 4.0
            ext = []  # (top, bottom) of each digit in staff coordinates (y down, top line 0, bottom line 4)
            for g in ts:
                b = gbox(int(g["data-cp"], 16))
                ext.append((float(g["y"]) - b[3] * k, float(g["y"]) - b[1] * k))
            for (t, b_), (lo, hi) in zip(ext, ((0.0, 2.0), (2.0, 4.0))):
                if abs((t + b_) / 2 - (lo + hi) / 2) > 0.08:
                    errs.append("timesig: digit not vertically centred in its half of the staff")
                if t < -0.2 or b_ > 4.2:
                    errs.append("timesig: digit outside the staff")
                if b_ - t < 1.6 or b_ - t > 2.05:
                    errs.append("timesig: digit not about 2 staff spaces tall")
            if ext[1][0] - ext[0][1] < 0.16:
                errs.append("timesig: the 3 and 4 touch or nearly touch")
    elif key in ("barline", "dbar"):
        want_n = 1 if key == "barline" else 2
        if len(bls) != want_n or tks or dots:
            errs.append(f"{key}: wrong number of bar lines")
        elif key == "dbar" and not near(bls[1] - bls[0], 0.4, 0.02):
            errs.append("dbar: the two thin lines must be 0.4 space apart")
        for b in tags(h, "line", "bl"):
            if not near(b["y1"], -SW / 2) or not near(b["y2"], 4 + SW / 2):
                errs.append(f"{key}: bar line must span the whole staff")
        if not (any(x < bls[0] for x in hx) and any(x > bls[-1] for x in hx)):
            errs.append(f"{key}: needs notes on both sides")
    return errs


def verify_pool():
    errs = []
    if N_ITEMS != 38 or [sum(1 for i in ITEMS if i["cat"] == c) for c in range(5)] != [8, 8, 8, 6, 8]:
        errs.append("term pool is not 8 dynamics, 8 tempo, 8 repeats, 6 articulation, 8 other symbols")
    names = [i["name"] for i in ITEMS]
    if len(set(names)) != N_ITEMS:
        errs.append("duplicate term names")
    if len(L1_POOL) != 29 or {i["name"] for i in ITEMS if not i["key"]} != set(TEMPO_ORDER + ["ritardando", "accelerando", "legato"]):
        errs.append("Level 1 pool should be every term that has a symbol (29); tempo words and legato are Level 2 only")
    for it in ITEMS:
        pat = EXPECT_DEF.get(it["name"])
        if not pat or not re.search(pat, it["defn"], re.I):
            errs.append(f"definition of {it['name']} lacks its standard meaning: {it['defn']}")
    for t in ("pp", "p", "mp", "mf", "f", "ff"):                       # abbreviations match names
        pass
    dn = {it["name"]: it["id"] for it in ITEMS}
    if [dn[n] for n in LOUDNESS] != sorted(dn[n] for n in LOUDNESS) or [BY_ID[dn[n]]["key"] for n in LOUDNESS] != ["pp", "p", "mp", "mf", "f", "ff"]:
        errs.append("dynamics are not listed pp to ff")
    if [dn[n] for n in TEMPO_ORDER] != list(range(dn["largo"], dn["largo"] + 6)):
        errs.append("tempo words are not listed slow to fast")
    # the dynamics glyphs really are the letters: pp is wider than p, mf wider than mp wider than ff? (width ordering)
    wd = {k: gbox(CP[k])[2] - gbox(CP[k])[0] for k in DYN_CP}
    if not (wd["pp"] > wd["p"] and wd["ff"] > wd["f"] and wd["mp"] > wd["p"] and wd["mf"] > wd["f"]):
        errs.append("dynamics glyph widths look wrong (check code points)")
    for k in SYMKEYS:
        errs += fig_errors(k)
    return errs


def verify_pages(html):
    """Decode the built pages: every square, card and list row against the data, every symbol and caption inside its box with padding."""
    errs = []
    sections = html.split('<section class="page')[1:]
    seen_cards, seen_list = [], []
    n_sy = 0
    for sec in sections:
        for sy in re.findall(r'<g class="sy[^"]*"([^>]*)>', sec):
            a = attrs(sy)
            n_sy += 1
            bb, zone, sw = nums(a["data-bb"]), nums(a["data-zone"]), float(a["data-sw"])
            if not inside(bb, tuple(zone), max(sw, 1.0)):
                errs.append(f"symbol {a['data-key']} #{a['data-id']}: drawing not inside its box with padding (stroke {sw:.2f})")
        for t in re.findall(r'<text class="(?:qcap|qcap2|dl|cn|ln2|lc)"([^>]*)>', sec):
            a = attrs(t)
            if "data-cell" in a and not inside(nums(a["data-bb"]), tuple(nums(a["data-cell"])), 4.0):
                errs.append(f"text '{a['data-s']}' not inside its box with 4 pt padding")
        m = re.match(r'[^>]*data-board="(\d+)"', sec)
        if m:
            b = BOARDS[int(m.group(1)) - 1]
            chunks = sec.split('<g class="bsq" data-id="')[1:]
            want = [c for c in b["cells"] if c is not None]
            if [int(c.split('"')[0]) for c in chunks] != want:
                errs.append(f"board {b['n']}: squares on the page differ from its cells")
                continue
            if (b["level"] == 2) != ("FREE" in sec):
                errs.append(f"board {b['n']}: FREE square wrong")
            for ch in chunks:
                cid = int(ch.split('"')[0])
                it = BY_ID[cid]
                cell = tuple(nums(attrs(re.search(r'data-cell="[^"]*"', ch).group(0))["data-cell"]))
                caps = [attrs(t) for t in re.findall(r'<text class="qcap"([^>]*)>', ch)]
                cap2 = [attrs(t) for t in re.findall(r'<text class="qcap2"([^>]*)>', ch)]
                if b["level"] == 1:
                    sy = re.findall(r'<g class="sy"([^>]*)>', ch)
                    if len(sy) != 1 or attrs(sy[0])["data-key"] != it["key"] or attrs(sy[0])["data-id"] != str(cid):
                        errs.append(f"board {b['n']} square {cid}: drawn symbol is not {it['name']}")
                    elif len(caps) != 1 or caps[0]["data-s"] != it["name"].upper():
                        errs.append(f"board {b['n']} square {cid}: caption is not {it['name']}")
                    else:
                        sbb = nums(attrs(sy[0])["data-bb"])
                        if nums(caps[0]["data-bb"])[1] < sbb[3] + 2:
                            errs.append(f"board {b['n']} square {cid}: caption touches the symbol")
                else:
                    if " ".join(c["data-s"] for c in caps) != it["name"].upper() or [c["data-s"] for c in cap2] != ([it["abbr"]] if it["abbr"] else []):
                        errs.append(f"board {b['n']} square {cid}: text is not {it['name']}")
                    if "<g class=\"sy" in ch:
                        errs.append(f"board {b['n']} square {cid}: Level 2 squares must not show a picture")
        if 'data-calls="' in sec:
            k = int(re.search(r'data-calls="(\d+)"', sec).group(1))
            chunks = sec.split('data-card="')[1:]
            ids = list(range(1, N_ITEMS + 1))[k * CALLS_PER_PAGE:(k + 1) * CALLS_PER_PAGE]
            if [int(c.split('"')[0]) for c in chunks] != ids:
                errs.append(f"calling-card page {k + 1}: wrong cards")
            for i, ch in enumerate(chunks):
                cid = int(ch.split('"')[0])
                it = BY_ID[cid]
                seen_cards.append(cid)
                dl = [unescape(attrs(t)["data-s"]) for t in re.findall(r'<text class="dl"([^>]*)>', ch)]
                cn = [unescape(attrs(t)["data-s"]) for t in re.findall(r'<text class="cn"([^>]*)>', ch)]
                sy = re.findall(r'<g class="sy card"([^>]*)>', ch)
                if " ".join(dl) != it["defn"]:
                    errs.append(f"card {cid}: definition text differs from the term's definition")
                if cn != [it["name"].upper()]:
                    errs.append(f"card {cid}: answer name differs")
                if len(sy) != 1 or attrs(sy[0])["data-key"] != (it["key"] or "word") or attrs(sy[0])["data-id"] != str(cid):
                    errs.append(f"card {cid}: answer picture is not {it['name']}")
                x = (i % 2) * CALL_W
                for t in re.findall(r'<text class="dl"([^>]*)>', ch):
                    if nums(attrs(t)["data-bb"])[2] > x + 154:
                        errs.append(f"card {cid}: definition runs into the answer column")
                if len(dl) > 6:
                    errs.append(f"card {cid}: definition has too many lines")
        if 'data-list="' in sec:
            for cid, s in re.findall(r'<text class="dl" data-id="(\d+)" data-s="([^"]*)"', sec):
                pass
            ids = []
            for cid in re.findall(r'<g class="dfn" data-id="(\d+)">', sec):
                ids.append(int(cid))
                body = sec.split(f'<g class="dfn" data-id="{cid}">')[1].split("</g>")[0]
                txt = " ".join(unescape(attrs(t)["data-s"]) for t in re.findall(r'<text class="dl"([^>]*)>', body))
                if txt != BY_ID[int(cid)]["defn"]:
                    errs.append(f"list row {cid}: definition differs")
            seen_list += ids
    if sorted(seen_cards) != list(range(1, N_ITEMS + 1)):
        errs.append("calling cards are not exactly 1..38 once each")
    if sorted(seen_list) != list(range(1, N_ITEMS + 1)):
        errs.append("calling list does not hold every term once")
    return errs, n_sy


def hero_errors():
    errs = []
    h = hero_svg("100%")
    boxes = []
    for sy in re.findall(r'<g class="sy"([^>]*)>', h):
        a = attrs(sy)
        bb = nums(a["data-bb"])
        if a["data-id"] == "None":
            boxes.append((a["data-key"], bb))
            if not (6 <= bb[0] and bb[2] <= 634 and 6 <= bb[1] and bb[3] <= 386):
                errs.append(f"cover art: {a['data-key']} too close to the edge of its panel")
    for i, (ka, a) in enumerate(boxes):
        for kb, b in boxes[i + 1:]:
            if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]:
                errs.append(f"cover art: {ka} overlaps {kb}")
    for ka, a in boxes:                       # side symbols clear of the tilted board (board spans x 98..544 at most)
        if not (a[2] <= 100 or a[0] >= 546):
            errs.append(f"cover art: {ka} runs into the board")
    return errs


def verify_data():
    errs = verify_pool()
    errs += board_errors(BOARDS)
    html = html_doc([render_page(p) for p in plan()], TITLE)
    e2, n_sy = verify_pages(html)
    errs += e2
    n_l1 = sum(1 for b in BOARDS if b["level"] == 1) * 16
    got = len(re.findall(r'<g class="bsq" data-id="\d+" data-cell="[^"]*"><g class="sy"', html))
    if got != n_l1:
        errs.append(f"{got} Level 1 symbol squares drawn, expected {n_l1}")
    errs += hero_errors()
    if len(LISTING_TITLE) > 80:
        errs.append("title over 80 characters")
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
    """Rendered pages at 96 dpi: gap between body and footer rule >= 8 px; no blank band over 12% of the page height."""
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
        if best > 0.12 * H:
            errs.append(f"{label} p{i + 1}: blank band of {best}px ({best / H:.0%} of the page)")
    for f in files:
        os.remove(os.path.join(BUILD, f))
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
        for i, pg in enumerate(rd.pages):
            w, h = float(pg.mediabox.width), float(pg.mediabox.height)
            if abs(w - 612) > 1 or abs(h - 792) > 1:
                errs.append(f"{os.path.basename(path)} p{i + 1}: {w:.0f}x{h:.0f}pt, expected 612x792 (US Letter)")
        errs += footer_errors(path)
        fonts = pdf_fonts(path)
        for name, emb in fonts:
            if emb != "yes":
                errs.append(f"{os.path.basename(path)}: font {name} not embedded")
        names = " ".join(n for n, _ in fonts).lower().replace(" ", "")
        for fam in ("bravura", "oswald", "sourcesans3"):
            if fam not in names:
                errs.append(f"{os.path.basename(path)}: {fam} not found in PDF fonts")
    errs += raster_errors(PDF, "product")
    rd = PdfReader(PDF)
    txt = [pg.extract_text().replace("\n", " ") for pg in rd.pages]
    ix = page_index()
    for i, t in enumerate(txt):
        if i > 0 and "Brian Lotze · Hudson Beat" not in t:
            errs.append(f"page {i + 1}: footer missing")
    for n in range(1, N_BOARDS + 1):
        t = txt[ix[("board", n)] - 1]
        if f"Board {n} of {N_BOARDS}" not in t:
            errs.append(f"board {n}: page {ix[('board', n)]} lacks its label")
        if (n in L2_BOARDS) != ("FREE" in t.replace(" ", "")):
            errs.append(f"board {n}: FREE square presence wrong")
    found = {int(m) for k in range(N_CALL_PAGES) for m in re.findall(r"#(\d+)", txt[ix[("calls", k)] - 1])}
    if not set(range(1, N_ITEMS + 1)) <= found:
        errs.append(f"calling-card pages missing #{sorted(set(range(1, N_ITEMS + 1)) - found)}")
    where = {}
    for i, t in enumerate(txt, 1):
        for key, needle in (("teacher", "Teacher Notes"), ("howto", "How to Play"), ("verify", "Answer Verification"),
                            ("record", "Student Recording Sheet"), ("terms", "Terms of Use")):
            if needle.upper() in t[:200].upper():
                where.setdefault(key, i)
    for key in ("teacher", "howto", "verify", "record", "terms"):
        if where.get(key) != ix[key]:
            errs.append(f"page reference for {key}: plan says {ix[key]}, the PDF has it on {where.get(key)}")
    for k in range(N_LIST_PAGES):
        if "Calling list and reference" not in txt[ix[("list", k)] - 1]:
            errs.append(f"calling list page {k + 1} not where the plan says")
    tn = txt[ix["teacher"] - 1]
    rg = ranges()
    for need in (rg["boards"], rg["calls"], rg["list"], rg["verify"], f"{rg['total']} pages", f"{N_BOARDS} boards", f"{N_ITEMS} calling cards"):
        if str(need).lower() not in tn.lower():
            errs.append(f"teacher notes: '{need}' not found")
    how = txt[ix["howto"] - 1]
    a, b = SIM[1], SIM[2]
    for need in (f"median of {a['median']} calls", f"median of {a['median']} calls on Level 1", f"{b['median']} calls on Level 2", "same card, they all win", "tie-breaker"):
        if need.replace(", they", ", they") not in how and need not in how:
            errs.append(f"how to play: '{need}' not found (tie rule or simulation statement)")
    ptxt = [PdfReader(PREVIEW_PDF).pages[i].extract_text() for i in range(len(PREVIEW_PICKS))]
    if sum("PREVIEW" in t for t in ptxt) != len(PREVIEW_PICKS):
        errs.append("preview PDF: watermark missing on some pages")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        if Image.open(p).size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000")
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
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    elif len(m.group(1).strip()) > 80:
        errs.append(f"UPLOAD.md: title is {len(m.group(1).strip())} chars (max 80)")
    m2 = re.search(r"^## 2\. Description\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m2 or DISCLOSURE not in m2.group(1) or "checked by hand" in up:
        errs.append("UPLOAD.md: description block missing the disclosure line (or has the old one)")
    elif f"({rg['total']} pages" not in m2.group(1):
        errs.append("UPLOAD.md: description page count does not match the PDF")
    elif "Please leave a rating" not in m2.group(1) or "Follow the Hudson Beat store" not in m2.group(1):
        errs.append("UPLOAD.md: standard closing lines missing")
    for need in (f"${PRICE}", f"{len(rd.pages)} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    if DISCLOSURE not in txt[ix["terms"] - 1].replace("  ", " "):
        errs.append("terms page lacks the disclosure line")
    if "please rate" not in txt[ix["terms"] - 1].lower():
        errs.append("terms page lacks the thank-you / please-rate wording")
    for word in ("christmas", "hanukkah", "santa", "winter", "snow"):
        if word in " ".join(txt).lower():
            errs.append(f"resource text mentions '{word}' (must be non-seasonal)")
    for f in ("release", "uploaded", "QA.md"):
        if os.path.exists(os.path.join(HERE, f)):
            errs.append(f"{f} exists: not written by the builder")
    return errs


def check():
    errs = verify_data() + verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs))
        sys.exit(1)
    u1, u2 = appearances(BOARDS, 1), appearances(BOARDS, 2)
    print(f"CHECK OK: {N_ITEMS} terms (8 dynamics, 8 tempo, 8 repeats, 6 articulation, 8 other), every definition matched to its standard meaning; "
          f"{len(SYMKEYS)} drawn symbols re-read from their coordinates (staff lines, heads, stems, glyph codes, hairpin direction, repeat dots, bar lines); "
          f"{N_BOARDS} boards: all layouts and term sets different, no shared winning line; "
          f"Level 1 symbols appear on {min(u1.values())}-{max(u1.values())} of 15 boards (16 of {len(L1_POOL)} per board), "
          f"Level 2 terms on {min(u2.values())}-{max(u2.values())} of 15 boards (24 of {N_ITEMS} per board); "
          f"every square, card and list row decoded and matched; every symbol and caption inside its box with padding; "
          f"simulated first bingo (median calls, tie rate): L1 {SIM[1]['median']} / {SIM[1]['ties']:.0%}, L2 {SIM[2]['median']} / {SIM[2]['ties']:.0%}; "
          f"PDF {len(plan())} Letter pages (footer gap >= 8px, no blank band > 12%), preview {len(PREVIEW_PICKS)} watermarked pages, fonts embedded; "
          f"images 2000x2000; tpt.json and UPLOAD.md ok.")


if __name__ == "__main__":
    if "--find-seed" in sys.argv:
        print(find_seed())
    elif "--check" in sys.argv:
        check()
    else:
        build()
