#!/usr/bin/env python3
"""Valentine's Day Music Bingo (TpT 139): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify the pools, boards, drawn notation and symbols, cards, pages, fonts and files

30 five-by-five boards, one per page, each with a heart FREE space in the centre:
  Level 1  boards  1-15   notes and rests with their names (5), plus 24 one-measure rhythm patterns in 4/4
                          (quarter, two eighths, half notes, quarter and half rests)
  Level 2  boards 16-30   adds dotted half, whole, sixteenth notes and the whole rest (4 named symbols), 14 more rhythm patterns,
                          17 music symbols (dynamics, hairpins, repeat sign, segno, coda, fermata, clefs, accidentals) and 6 tempo words
70 calling cards: a clap-and-say card for every rhythm pattern, a read-aloud definition with its answer for every symbol and word.
Everything is drawn in code: Bravura (SMuFL) glyphs for the notation, lines and rectangles for staves, bars and beams, and hearts built
from a rotated square and two half circles. `--check` re-reads every drawn note, rest, stem, beam, dot and symbol from its coordinates and
checks it against the item it stands for, then checks every board square, card, list row, page and file.
No generated images, no real-world objects, nothing from the shared art library.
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

SLUG = "valentines-day-music-bingo"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#D6336C"            # this product's single accent (raspberry rose)
TITLE = "Valentine's Day Music Bingo"
PRICE = "4.50"
LISTING_TITLE = "Valentine's Day Music Bingo | Rhythm and Symbols Game | Music Centers | Gr 2-5"
TAGS = ["Valentine's Day", "Games", "Activities", "Centers", "Printables"]
GRADES = ["2nd-grade", "3rd-grade", "4th-grade", "5th-grade"]
SEED = 3139
TRIALS = 10000
N_BOARDS = 30
SIZE = 5
FREE_AT = 12


# ---------------------------------------------------------------- font metrics (read from the shipped font files)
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
SSI = FM("source-sans-3-latin-400-italic.woff2")     # italic drawn bold (synthesized) for tempo words

_BR = TTFont(os.path.join(FONTS, "bravura.woff2"))
_BRG, _BRC = _BR.getGlyphSet(), _BR.getBestCmap()
SP = _BR["head"].unitsPerEm / 4.0


def gbox(cp):
    """Bravura glyph box in staff spaces, y up from the baseline: (x0, y0, x1, y1, advance)."""
    bp = BoundsPen(_BRG)
    _BRG[_BRC[cp]].draw(bp)
    x0, y0, x1, y1 = bp.bounds
    return x0 / SP, y0 / SP, x1 / SP, y1 / SP, _BRG[_BRC[cp]].width / SP


CP = dict(black=0xE0A4, open=0xE0A3, whole=0xE0A2, qrest=0xE4E5, hrest=0xE4E4, wrest=0xE4E3, dot=0xE1E7, ts4=0xE084,
          p=0xE520, f=0xE522, pp=0xE52B, mp=0xE52C, mf=0xE52D, ff=0xE52F, segno=0xE047, coda=0xE048, fermata=0xE4C0,
          flat=0xE260, natural=0xE261, sharp=0xE262, gclef=0xE050, fclef=0xE062)


# ---------------------------------------------------------------- hearts: a rotated square and two half circles (simple shapes only)
def heart_geom(cx, cy, d):
    r = d / math.sqrt(2)
    return dict(path=f"M{cx:.3f} {cy - d:.3f} A{r:.3f} {r:.3f} 0 0 0 {cx - d:.3f} {cy:.3f} L{cx:.3f} {cy + d:.3f} L{cx + d:.3f} {cy:.3f} "
                     f"A{r:.3f} {r:.3f} 0 0 0 {cx:.3f} {cy - d:.3f}Z",
                bb=(cx - d * (0.5 + 1 / math.sqrt(2)), cy - d * (0.5 + 1 / math.sqrt(2)), cx + d * (0.5 + 1 / math.sqrt(2)), cy + d))


def heart(cx, cy, d, fill=ACCENT, stroke="#000", sw=1.6, cls="ht", extra=""):
    """A heart centred (about) at cx, cy; d = half the diagonal of the square it is built on. Records its box including the stroke."""
    g = heart_geom(cx, cy, d)
    x0, y0, x1, y1 = g["bb"]
    bb = (x0 - sw / 2, y0 - sw / 2, x1 + sw / 2, y1 + sw / 2)
    st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ""
    return (f'<path class="{cls}" data-bb="{",".join(f"{v:.2f}" for v in bb)}" d="{g["path"]}" fill="{fill}"{st} {extra}/>')


def heart_inline(size_pt, fill=ACCENT):
    """Small inline heart for headings (HTML): the same square-and-two-half-circles construction."""
    d = 10.0
    g = heart_geom(0, 0, d)
    x0, y0, x1, y1 = g["bb"]
    pad = 1.2
    w, h = x1 - x0 + 2 * pad, y1 - y0 + 2 * pad
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size_pt * w / h:.2f}pt" height="{size_pt}pt" viewBox="{x0 - pad:.2f} {y0 - pad:.2f} {w:.2f} {h:.2f}" '
            f'style="display:inline-block;vertical-align:-1pt"><path d="{g["path"]}" fill="{fill}" stroke="#000" stroke-width="1.4" stroke-linejoin="round"/></svg>')


# ---------------------------------------------------------------- rhythm tokens
# q quarter note, e two beamed eighths, r quarter rest, h half note, H half rest, d dotted half note, w whole note, W whole rest, s four beamed sixteenths
TOKENS = {
    "q": dict(beats=Fr(1), name="quarter note", say="ta", tw=3.4),
    "e": dict(beats=Fr(1), name="two eighth notes", say="ti-ti", tw=3.8),
    "r": dict(beats=Fr(1), name="quarter rest", say="shh", tw=3.4),
    "h": dict(beats=Fr(2), name="half note", say="ta-a", tw=6.8),
    "H": dict(beats=Fr(2), name="half rest", say="shh-shh", tw=6.8),
    "d": dict(beats=Fr(3), name="dotted half note", say="ta-a-a", tw=9.8),
    "w": dict(beats=Fr(4), name="whole note", say="ta-a-a-a", tw=16.0),
    "W": dict(beats=Fr(4), name="whole rest", say="shh-shh-shh-shh", tw=16.0),
    "s": dict(beats=Fr(1), name="four sixteenth notes", say="ti-ka-ti-ka", tw=7.0),
}
E_GAP = 2.0        # distance between the two eighth-note heads
S_GAP = 1.6        # distance between sixteenth-note heads
DOT_GAP = 0.35     # head right edge to dot left edge
L1_PATTERNS = ["qqqq", "eeee", "qqh", "hqq", "qhq", "hh", "qeqq", "qqH", "qrqq", "qqqr", "hqr", "rqh", "hH", "Hh", "eqh", "eeqr",
               "eeqq", "qqee", "eqeq", "eeh", "heq", "qeh", "eqrq", "qrqe"]
L2_PATTERNS = ["dq", "qd", "dr", "rd", "sd", "ds", "sqqq", "qsqq", "qqsq", "ssh", "hss", "sqh", "ssqq", "qqss"]
L1_NAMED = "qrhHe"            # named symbols on Level 1 (quarter note, quarter rest, half note, half rest, two eighths)
L2_NAMED = "dwWs"             # named symbols on Level 2 (dotted half note, whole note, whole rest, four sixteenths)


def pat_says(p):
    return " ".join(TOKENS[t]["say"] for t in p)


def pat_count(p):
    """Counting line: beat numbers, e & a for sixteenths, & for the off-beat eighth; a bracket marks a beat you do not clap (held or silent)."""
    out, b = [], 1
    for t in p:
        if t == "q":
            out.append(f"{b}")
        elif t == "e":
            out.append(f"{b} &")
        elif t == "s":
            out.append(f"{b} e & a")
        elif t == "r":
            out.append(f"({b})")
        elif t == "h":
            out.append(f"{b} ({b + 1})")
        elif t == "H":
            out.append(f"({b}) ({b + 1})")
        elif t == "d":
            out.append(f"{b} ({b + 1}) ({b + 2})")
        else:
            raise KeyError(t)
        b += int(TOKENS[t]["beats"])
    return "  ".join(out)


def pat_words(p):
    nm = {"q": "quarter", "e": "two eighths", "r": "quarter rest", "h": "half", "H": "half rest", "d": "dotted half", "s": "four sixteenths"}
    return ", ".join(nm[t] for t in p)


def pat_beats(p):
    return sum(TOKENS[t]["beats"] for t in p)


# ---------------------------------------------------------------- symbols and terms (Level 2): drawn on a five-line staff where needed
# (key, name, abbreviation, definition, group)
SYMBOL_ROWS = [
    ("pp", "pianissimo", "pp", "Very soft.", "Dynamics"),
    ("p", "piano", "p", "Soft.", "Dynamics"),
    ("mp", "mezzo piano", "mp", "Medium soft: a little louder than piano.", "Dynamics"),
    ("mf", "mezzo forte", "mf", "Medium loud: a little softer than forte.", "Dynamics"),
    ("f", "forte", "f", "Loud.", "Dynamics"),
    ("ff", "fortissimo", "ff", "Very loud.", "Dynamics"),
    ("cresc", "crescendo", "cresc.", "Gradually get louder.", "Dynamics"),
    ("decresc", "decrescendo", "dim.", "Gradually get softer. Also called diminuendo.", "Dynamics"),
    ("repeat", "repeat sign", "", "Go back to the matching start sign (or the beginning) and play that part again.", "Signs"),
    ("segno", "segno", "", "The sign you jump back to when you see D.S.", "Signs"),
    ("coda", "coda", "", "A special closing section. Jump to it at the To Coda sign.", "Signs"),
    ("fermata", "fermata", "", "Hold the note longer than its written value.", "Signs"),
    ("treble", "treble clef", "", "Marks the G above middle C (line 2). Used for higher notes.", "Signs"),
    ("bass", "bass clef", "", "Marks the F below middle C (line 4). Used for lower notes.", "Signs"),
    ("sharp", "sharp", "", "Raises the note by one half step.", "Signs"),
    ("flat", "flat", "", "Lowers the note by one half step.", "Signs"),
    ("natural", "natural", "", "Cancels a sharp or flat: play the plain note.", "Signs"),
]
WORD_ROWS = [
    ("largo", "", "Very slow and broad."),
    ("adagio", "", "Slow and relaxed: a little faster than largo."),
    ("andante", "", "A walking pace: moderately slow."),
    ("allegro", "", "Fast and lively."),
    ("presto", "", "Very fast: faster than allegro."),
    ("ritardando", "rit.", "Gradually slow down. Abbreviated rit."),
]
NAMED_DEF = {
    "q": "One beat of sound. We say “ta”.",
    "r": "One beat of silence. We say “shh”.",
    "h": "Two beats of sound. We say “ta-a”.",
    "H": "Two beats of silence. We say “shh-shh”.",
    "e": "Two sounds in one beat, joined by a beam. We say “ti-ti”.",
    "d": "Three beats of sound: a half note plus a dot worth one more beat. We say “ta-a-a”.",
    "w": "Four beats of sound: a whole measure in 4/4. An open head with no stem.",
    "W": "Four beats of silence in 4/4. It hangs below the line.",
    "s": "Four quick sounds in one beat, joined by two beams. We say “ti-ka-ti-ka”.",
}
GROUP_SHORT = {"Note values": "NOTE VALUES", "Rhythm": "CLAP AND SAY", "Dynamics": "DYNAMICS", "Signs": "SIGNS", "Tempo": "TEMPO"}


def build_items():
    items = []

    def add(**k):
        k["id"] = len(items) + 1
        items.append(k)

    for t in L1_NAMED:
        add(level=1, kind="nsym", tok=t, key=None, name=TOKENS[t]["name"], abbr="", defn=NAMED_DEF[t], group="Note values")
    for p in L1_PATTERNS:
        add(level=1, kind="pat", pat=p, key=None, name=pat_says(p), abbr="", defn="", group="Rhythm")
    for t in L2_NAMED:
        add(level=2, kind="nsym", tok=t, key=None, name=TOKENS[t]["name"], abbr="", defn=NAMED_DEF[t], group="Note values")
    for p in L2_PATTERNS:
        add(level=2, kind="pat", pat=p, key=None, name=pat_says(p), abbr="", defn="", group="Rhythm")
    for key, name, abbr, defn, grp in SYMBOL_ROWS:
        add(level=2, kind="sym", key=key, name=name, abbr=abbr, defn=defn, group=grp)
    for name, abbr, defn in WORD_ROWS:
        add(level=2, kind="word", key=None, name=name, abbr=abbr, defn=defn, group="Tempo")
    return items


ITEMS = build_items()
N_ITEMS = len(ITEMS)
BY_ID = {it["id"]: it for it in ITEMS}
L_POOL = {lv: [it["id"] for it in ITEMS if it["level"] == lv] for lv in (1, 2)}
L_BOARDS = {1: list(range(1, 16)), 2: list(range(16, 31))}
IDS = [it["id"] for it in ITEMS]


# ---------------------------------------------------------------- rhythm drawing (units = staff spaces, y down, the one staff line at y = 0)
SW = 0.18
STEM_W = 0.14
STEM_LEN = 3.5
HEAD_W = gbox(CP["black"])[4]
OPEN_W = gbox(CP["open"])[4]
BEAM_T = 0.5
BEAM2_Y = -STEM_LEN + BEAM_T + 0.25
N0_PLAIN = 1.1
N0_TS = 3.5
TS_SIZE = 3.2
TS_Y = (-1.0, 1.0)
TS_X = 0.95
DOT_Y = -0.5
STAFF_SYM = 9.0           # staff length of a single-symbol drawing
STAFF_CX = 4.5


def ink_w(t):
    """Width of one token's ink from its first glyph's x to its right edge (staff spaces)."""
    if t == "q":
        return HEAD_W
    if t == "e":
        return E_GAP + HEAD_W
    if t == "s":
        return 3 * S_GAP + HEAD_W
    if t == "h":
        return OPEN_W
    if t == "d":
        return OPEN_W + DOT_GAP + gbox(CP["dot"])[4]
    if t == "w":
        return gbox(CP["whole"])[2]
    if t == "r":
        return gbox(CP["qrest"])[2]
    if t == "H":
        return gbox(CP["hrest"])[2]
    if t == "W":
        return gbox(CP["wrest"])[2]
    raise KeyError(t)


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

    def rect(self, x, y, w, h, cls="bm", extra=""):
        self.p.append(f'<rect class="{cls}" x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" fill="#000" {extra}/>')
        self.ext(x, y, x + w, y + h)
        self.maxw = max(self.maxw, min(w, h))

    def glyph(self, cp, x, y, cls, size=4, extra=""):
        k = size / 4.0
        x0, y0, x1, y1, _ = (v * k for v in gbox(cp))
        self.p.append(f'<text class="{cls}" data-cp="{cp:X}" x="{x:.3f}" y="{y:.3f}" font-family="Bravura" font-size="{size}" fill="#000" {extra}>&#x{cp:X};</text>')
        self.ext(x + x0, y - y1, x + x1, y - y0)


def stem_up(f, hx):
    sx = hx + HEAD_W - STEM_W / 2
    f.line(sx, -0.168, sx, -STEM_LEN, STEM_W, "sm", 'data-dir="up"')
    return sx


def draw_token(f, t, x):
    """Draw token t with its first glyph at x."""
    if t == "q":
        f.glyph(CP["black"], x, 0, "nh")
        stem_up(f, x)
    elif t == "h":
        f.glyph(CP["open"], x, 0, "nh")
        stem_up(f, x)
    elif t == "d":
        f.glyph(CP["open"], x, 0, "nh")
        stem_up(f, x)
        f.glyph(CP["dot"], x + OPEN_W + DOT_GAP, DOT_Y, "dt")
    elif t == "w":
        f.glyph(CP["whole"], x, 0, "nh")
    elif t == "e":
        xs = []
        for k in (0, 1):
            hx = x + k * E_GAP
            f.glyph(CP["black"], hx, 0, "nh")
            xs.append(stem_up(f, hx))
        f.rect(xs[0] - STEM_W / 2, -STEM_LEN, xs[1] - xs[0] + STEM_W, BEAM_T, "bm")
    elif t == "s":
        xs = []
        for k in range(4):
            hx = x + k * S_GAP
            f.glyph(CP["black"], hx, 0, "nh")
            xs.append(stem_up(f, hx))
        f.rect(xs[0] - STEM_W / 2, -STEM_LEN, xs[-1] - xs[0] + STEM_W, BEAM_T, "bm")
        f.rect(xs[0] - STEM_W / 2, BEAM2_Y, xs[-1] - xs[0] + STEM_W, BEAM_T, "bm")
    elif t == "r":
        f.glyph(CP["qrest"], x, 0, "rs")
    elif t == "H":
        f.glyph(CP["hrest"], x, 0, "rs")
    elif t == "W":
        f.glyph(CP["wrest"], x, 0, "rs")
    else:
        raise KeyError(t)


def build_fig(p, ts=False, frame=True, kind="pattern"):
    """frame=True: one measure of pattern p on a one-line staff (start bar, final bar). frame=False: a single token p on a short staff, centred."""
    f = Fig()
    if frame:
        n0 = N0_TS if ts else N0_PLAIN
        end = n0 + sum(TOKENS[t]["tw"] for t in p) - 0.4
        f.line(0, 0, end + 0.65 + 0.25 + 0.4, 0, SW, "sl")
        f.line(0, -2, 0, 2, SW, "bl")
        if ts:
            for y in TS_Y:
                x0, y0, x1, y1, _ = (v * TS_SIZE / 4 for v in gbox(CP["ts4"]))
                f.glyph(CP["ts4"], TS_X + 0.35 - x0, y, "ts", TS_SIZE)
        x = n0
        for t in p:
            draw_token(f, t, x)
            x += TOKENS[t]["tw"]
        f.line(end, -2, end, 2, SW, "bl")
        f.rect(end + 0.65 - 0.25, -2, 0.5, 4, "tk")
    else:
        assert len(p) == 1
        n0 = STAFF_CX - ink_w(p) / 2
        f.line(0, 0, STAFF_SYM, 0, SW, "sl")
        draw_token(f, p, n0)
    f.n0, f.kind = n0, kind
    return f


PREF = 7.0


def place(f, pid, zx, zy, zw, zh, k=1.0, pad=8.0, kind="pattern", extra=""):
    """Draw fig f centred in the zone at the largest scale <= PREF*k that fits with `pad` clear (and at least the thickest stroke)."""
    bx0, by0, bx1, by1 = f.bb
    bw, bh = bx1 - bx0, by1 - by0
    s = min(PREF * k, (zw - 2 * pad) / bw, (zh - 2 * pad) / bh)
    for _ in range(6):
        s2 = min(PREF * k, (zw - 2 * max(pad, f.maxw * s)) / bw, (zh - 2 * max(pad, f.maxw * s)) / bh)
        if abs(s2 - s) < 1e-4:
            break
        s = s2
    tx = zx + zw / 2 - s * (bx0 + bx1) / 2
    ty = zy + zh / 2 - s * (by0 + by1) / 2
    bb = (tx + s * bx0, ty + s * by0, tx + s * bx1, ty + s * by1)
    return (f'<g class="sy {kind}" data-pid="{pid}" data-bb="{",".join(f"{v:.2f}" for v in bb)}" '
            f'data-zone="{zx:.2f},{zy:.2f},{zw:.2f},{zh:.2f}" data-sw="{f.maxw * s:.2f}" data-n0="{f.n0:.3f}" data-s="{s:.4f}" data-tx="{tx:.3f}" '
            f'transform="translate({tx:.2f} {ty:.2f}) scale({s:.4f})" {extra}>{"".join(f.p)}</g>'), s, tx, ty


PAT_FIGS = {it["id"]: build_fig(it["pat"]) for it in ITEMS if it["kind"] == "pat"}
PAT_FIGS_TS = {it["id"]: build_fig(it["pat"], ts=True) for it in ITEMS if it["kind"] == "pat"}
TOK_FIGS = {t: build_fig(t, frame=False, kind="symbol") for t in TOKENS}


# ---------------------------------------------------------------- symbol drawing (five-line staff: top line y = 0)
S_SW = 0.16
S_STEM_W = 0.13


class SFig:
    def __init__(self):
        self.p, self.bb, self.maxw = [], [1e9, 1e9, -1e9, -1e9], 0.0

    def ext(self, x0, y0, x1, y1):
        b = self.bb
        b[0], b[1], b[2], b[3] = min(b[0], x0), min(b[1], y0), max(b[2], x1), max(b[3], y1)

    def line(self, x1, y1, x2, y2, w=S_SW, cls="ln", extra=""):
        self.p.append(f'<line class="{cls}" x1="{x1:.3f}" y1="{y1:.3f}" x2="{x2:.3f}" y2="{y2:.3f}" stroke="#000" stroke-width="{w}" {extra}/>')
        self.ext(min(x1, x2) - w / 2, min(y1, y2) - w / 2, max(x1, x2) + w / 2, max(y1, y2) + w / 2)
        self.maxw = max(self.maxw, w)

    def staff(self, x0, x1):
        for i in range(5):
            self.line(x0, i, x1, i, S_SW, "sl")

    def bar(self, x, w=S_SW, cls="bl"):
        self.line(x, -S_SW / 2, x, 4 + S_SW / 2, w, cls)

    def dots(self, x):
        for y in (1.5, 2.5):
            self.p.append(f'<circle class="rd" cx="{x:.3f}" cy="{y}" r="0.2" fill="#000"/>')
            self.ext(x - 0.2, y - 0.2, x + 0.2, y + 0.2)

    def glyph(self, cp, x, y, cls="gl", extra="", size=4):
        k = size / 4.0
        x0, y0, x1, y1, _ = (v * k for v in gbox(cp))
        self.p.append(f'<text class="{cls}" data-cp="{cp:X}" x="{x:.3f}" y="{y:.3f}" font-family="Bravura" font-size="{size}" fill="#000" {extra}>&#x{cp:X};</text>')
        self.ext(x + x0, y - y1, x + x1, y - y0)

    def note(self, x, step):
        """Quarter note, head left edge at x. step = half-spaces above the bottom line (E4 = 0 in treble clef)."""
        assert 0 <= step <= 8
        y = 4 - step / 2
        up = step < 4
        self.glyph(CP["black"], x, y, "nh", f'data-step="{step}"')
        if up:
            sx = x + HEAD_W - S_STEM_W / 2
            self.line(sx, y - 0.168, sx, y - STEM_LEN, S_STEM_W, "sm", 'data-dir="up"')
        else:
            sx = x + S_STEM_W / 2
            self.line(sx, y + 0.168, sx, y + STEM_LEN, S_STEM_W, "sm", 'data-dir="down"')
        return x + HEAD_W / 2


def start_repeat(f, x):
    f.bar(x + 0.25, 0.5, "tk")
    f.bar(x + 0.95)
    f.dots(x + 1.55)


def end_repeat(f, xr):
    f.dots(xr - 1.55)
    f.bar(xr - 0.95)
    f.bar(xr - 0.25, 0.5, "tk")


def build_sfig(key):
    f = SFig()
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
    elif key in ("segno", "coda"):
        f.glyph(CP[key], 0, 0)
    elif key == "fermata":
        f.staff(0, 6.4)
        hx = f.note(2.6, 4)
        f.glyph(CP["fermata"], hx - 1.21, -1.2, "gl", 'data-art="above"')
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
    else:
        raise KeyError(key)
    return f


SYMKEYS = [r[0] for r in SYMBOL_ROWS]
SFIGS = {k: build_sfig(k) for k in SYMKEYS}
SPREF = {k: 11.5 for k in SYMKEYS}
SPREF.update({k: 22.0 for k in ("pp", "p", "mp", "mf", "f", "ff")})
SPREF.update(cresc=11.0, decresc=11.0, segno=24.0, coda=18.0)


def place_sym(key, zx, zy, zw, zh, k=1.0, pad=8.0, item=None, extra_cls=""):
    f = SFIGS[key]
    bx0, by0, bx1, by1 = f.bb
    bw, bh = bx1 - bx0, by1 - by0
    s = min(SPREF[key] * k, (zw - 2 * pad) / bw, (zh - 2 * pad) / bh)
    for _ in range(6):                      # padding is at least the thickest stroke drawn, at the final scale
        s2 = min(SPREF[key] * k, (zw - 2 * max(pad, f.maxw * s)) / bw, (zh - 2 * max(pad, f.maxw * s)) / bh)
        if abs(s2 - s) < 1e-4:
            break
        s = s2
    tx = zx + zw / 2 - s * (bx0 + bx1) / 2
    ty = zy + zh / 2 - s * (by0 + by1) / 2
    bb = (tx + s * bx0, ty + s * by0, tx + s * bx1, ty + s * by1)
    return (f'<g class="sy sym{extra_cls}" data-key="{key}" data-id="{item}" data-bb="{",".join(f"{v:.2f}" for v in bb)}" '
            f'data-zone="{zx:.2f},{zy:.2f},{zw:.2f},{zh:.2f}" data-sw="{f.maxw * s:.2f}" transform="translate({tx:.2f} {ty:.2f}) scale({s:.4f})">'
            f'{"".join(f.p)}</g>')


def word_sym(it, zx, zy, zw, zh, k=1.0, pad=8.0, extra_cls=""):
    """Tempo words have no symbol: the word is set in bold italic, as printed in scores."""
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
    return (f'<g class="sy word{extra_cls}" data-key="word" data-id="{it["id"]}" data-bb="{",".join(f"{v:.2f}" for v in bb)}" '
            f'data-zone="{zx:.2f},{zy:.2f},{zw:.2f},{zh:.2f}" data-sw="1">{"".join(out)}</g>')


def item_picture(it, zx, zy, zw, zh, k=1.0, pad=8.0, ts=False, extra_cls=""):
    """The picture of any item: a one-measure pattern, a single note or rest, a music symbol, or a tempo word."""
    if it["kind"] == "pat":
        figs = PAT_FIGS_TS if ts else PAT_FIGS
        return place(figs[it["id"]], it["id"], zx, zy, zw, zh, k, pad, "pattern" + extra_cls)[0]
    if it["kind"] == "nsym":
        return place(TOK_FIGS[it["tok"]], it["tok"], zx, zy, zw, zh, k * 1.35, pad, "symbol" + extra_cls, f'data-id="{it["id"]}"')[0]
    if it["kind"] == "sym":
        return place_sym(it["key"], zx, zy, zw, zh, k, pad, it["id"], extra_cls)
    return word_sym(it, zx, zy, zw, zh, k, pad, extra_cls)


# ---------------------------------------------------------------- boards
def lines_of(cells, size=SIZE):
    rows = [cells[r * size:(r + 1) * size] for r in range(size)]
    cols = [cells[c::size] for c in range(size)]
    diags = [[cells[i * (size + 1)] for i in range(size)], [cells[(size - 1) + i * (size - 1)] for i in range(size)]]
    return [frozenset(x for x in ln if x is not None) for ln in rows + cols + diags]


def kind_counts(ids):
    c = {"nsym": 0, "pat": 0, "sym": 0, "word": 0}
    for i in ids:
        c[BY_ID[i]["kind"]] += 1
    return c


def deal(seed):
    """Each board takes the 24 items used least so far (random tie-break), so every item ends up on almost the same number of boards;
    the heart FREE space sits in the centre square."""
    rnd = random.Random(seed)
    boards = []
    for level in (1, 2):
        pool = L_POOL[level]
        counts = {i: 0 for i in pool}
        for j in range(15):
            ids = sorted(counts, key=lambda i: (counts[i], rnd.random()))[:24]
            for i in ids:
                counts[i] += 1
            rnd.shuffle(ids)
            cells = ids[:FREE_AT] + [None] + ids[FREE_AT:]
            boards.append({"n": L_BOARDS[level][j], "level": level, "cells": cells, "bank": frozenset(ids)})
    return boards


MIN_KINDS = {1: {"nsym": 2, "pat": 14}, 2: {"nsym": 2, "pat": 6, "sym": 6, "word": 2}}


def board_errors(boards):
    errs = []
    if len(boards) != N_BOARDS:
        errs.append(f"{len(boards)} boards, expected {N_BOARDS}")
    cards = set(IDS)
    for b in boards:
        cells = b["cells"]
        got = [c for c in cells if c is not None]
        pool = set(L_POOL[b["level"]])
        if len(cells) != 25 or cells[FREE_AT] is not None or any(c is None for i, c in enumerate(cells) if i != FREE_AT):
            errs.append(f"board {b['n']}: the free space must be the centre square and the only free square")
        if len(got) != 24 or len(set(got)) != 24 or not set(got) <= pool:
            errs.append(f"board {b['n']}: squares are not 24 distinct items from its level's pool")
        if not set(got) <= cards:
            errs.append(f"board {b['n']}: a square has no calling card")
        kc = kind_counts(got)
        for kd, need in MIN_KINDS[b["level"]].items():
            if kc[kd] < need:
                errs.append(f"board {b['n']}: fewer than {need} {kd} squares")
    if len({tuple(b["cells"]) for b in boards}) != len(boards):
        errs.append("two boards have the same layout")
    if len({b["bank"] for b in boards}) != len(boards):
        errs.append("two boards hold the same set of items")
    seen = {}
    for b in boards:
        for ln in lines_of(b["cells"]):
            if ln in seen and seen[ln] != b["n"]:
                errs.append(f"boards {seen[ln]} and {b['n']} share a winning line")
            seen[ln] = b["n"]
    for lvl in (1, 2):
        use = appearances(boards, lvl)
        if max(use.values()) - min(use.values()) > 1:
            errs.append(f"level {lvl}: items appear {min(use.values())} to {max(use.values())} times (spread over 1)")
    return errs


def appearances(boards, level):
    return {i: sum(i in b["bank"] for b in boards if b["level"] == level) for i in L_POOL[level]}


def find_seed(start=SEED):
    s = start
    while board_errors(deal(s)):
        s += 1
    return s


BOARDS = deal(find_seed(SEED))


def simulate(boards, trials=TRIALS, seed=19):
    """Random call orders, all 15 boards of a level in play (free space covered): calls until the first bingo and how often boards tie on it."""
    rnd = random.Random(seed)
    out = {}
    for level in (1, 2):
        bs = [b for b in boards if b["level"] == level]
        lns = [[sorted(ln) for ln in lines_of(b["cells"])] for b in bs]
        deck = list(L_POOL[level])
        first, ties = [], 0
        for _ in range(trials):
            rnd.shuffle(deck)
            pos = {i: k for k, i in enumerate(deck)}
            times = [min(max(pos[i] for i in ln) for ln in bl) for bl in lns]
            m = min(times)
            first.append(m + 1)
            ties += times.count(m) > 1
        first.sort()
        out[level] = dict(median=first[len(first) // 2], p10=first[trials // 10], p90=first[trials * 9 // 10], ties=ties / trials, earliest=first[0])
    return out


SIM = simulate(BOARDS)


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
.tag .lv.ak { background: ACCENT; }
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
.doc p, .doc li { font-size: 10.6pt; line-height: 1.34; margin: 0 0 4pt; }
.doc ul, .doc ol { margin: 0 0 4pt; padding-left: 15pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 6pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 10.5pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 3pt 6pt; text-align: left; vertical-align: middle; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 10pt; background: #000; color: #fff; }
.doc.lg p, .doc.lg li { font-size: 12.3pt; line-height: 1.38; margin: 0 0 5pt; }
.doc.lg h2 { font-size: 15.5pt; margin: 14pt 0 5pt; }
.doc.t p, .doc.t li { font-size: 11pt; line-height: 1.32; }
.doc.t h2 { font-size: 13.5pt; margin: 9pt 0 4pt; }
.doc.t table { font-size: 10.3pt; }
.doc.m p, .doc.m li { font-size: 11.4pt; }
.doc.m h2 { font-size: 14pt; }
.cb { display: inline-block; width: 9pt; height: 9pt; border: 1pt solid #000; margin-right: 3pt; vertical-align: -1pt; }
.cols { display: flex; gap: 22pt; }
.cols > div { flex: 1; }
.small { font-size: 9pt !important; color: #333; }
.box { border: 1.4pt solid #000; border-radius: 6pt; padding: 7pt 10pt; margin: 6pt 0; }
.cover { align-items: center; justify-content: space-between; padding: 0.5in 0.6in 0.5in; }
.store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.ctitle { text-align: center; }
.ctitle .a { font-family: 'Oswald'; font-weight: 700; font-size: 44pt; line-height: 1; letter-spacing: .02em; }
.ctitle .b { font-family: 'Oswald'; font-weight: 700; font-size: 78pt; line-height: .95; letter-spacing: .01em; }
.ctitle .c { font-family: 'Oswald'; font-weight: 300; font-size: 16pt; margin-top: 8pt; }
.cband { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 14pt;
         letter-spacing: .08em; text-transform: uppercase; padding: 8pt 0 9pt; border-radius: 4pt; }
.cband em { font-style: normal; color: #fff; }
.panel { background: ACCENT; border: 2.2pt solid #000; border-radius: 8pt; width: 100%; display: flex; align-items: center; justify-content: center; padding: 14pt 0; }
""".replace("ACCENT", ACCENT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}</style></head><body>{"".join(pages)}</body></html>')


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"


def foot(right):
    return f'<div class="foot"><span>{COPY}</span><span>{right}</span></div>'


def top(sub, tag, tagsub, title=TITLE, ak=False):
    return (f'<div class="top"><div class="h t">{escape(title)} {heart_inline(17)}<small>{sub}</small></div>'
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
LIST_ROWS = 18
N_LIST_PAGES = -(-N_ITEMS // LIST_ROWS)


def plan():
    p = [("cover",), ("teacher",), ("howto",), ("key",)]
    p += [("list", k) for k in range(N_LIST_PAGES)]
    p += [("verify", 1), ("verify", 2)]
    p += [("calls", k) for k in range(N_CALL_PAGES)]
    p += [("board", n) for n in range(1, N_BOARDS + 1)]
    p += [("blank",), ("terms",)]
    return p


def page_index():
    return {(item if len(item) > 1 else item[0]): i + 1 for i, item in enumerate(plan())}


def ranges():
    ix = page_index()
    return {"boards": f'{ix[("board", 1)]}–{ix[("board", N_BOARDS)]}', "l1": f'{ix[("board", 1)]}–{ix[("board", 15)]}',
            "l2": f'{ix[("board", 16)]}–{ix[("board", 30)]}', "calls": f'{ix[("calls", 0)]}–{ix[("calls", N_CALL_PAGES - 1)]}',
            "list": f'{ix[("list", 0)]}–{ix[("list", N_LIST_PAGES - 1)]}', "verify": f'{ix[("verify", 1)]}–{ix[("verify", 2)]}',
            "total": len(plan()), **{k: v for k, v in ix.items() if isinstance(k, str)}}


# ---------------------------------------------------------------- bingo boards (5 x 5, heart FREE space in the centre)
CELL = 108.0
CAP_H = 30.0
PAD = 6.0
TILE_PAD = 5.0


def caption_lines(name, avail, max_size=12.0):
    """One or two lines of Oswald caps that fit `avail` wide; returns (lines, size)."""
    nm = name.upper()
    for size in (max_size, 11.5, 11, 10.5, 10):
        if OSW7.w(nm, size) <= avail:
            return [nm], size
    words = nm.split()
    best = None
    for cut in range(1, len(words)):
        ls = [" ".join(words[:cut]), " ".join(words[cut:])]
        m = max(OSW7.w(t, 1.0) for t in ls)
        if best is None or m < best[0]:
            best = (m, ls)
    return best[1], min(10.5, avail / best[0])


def square_contents(it, x, y, w, h, k=1.0):
    """What one board square shows: notation for a pattern; a picture with its name below for a symbol; the word for a tempo term."""
    cell = (x, y, w, h)
    if it["kind"] == "pat":
        return place(PAT_FIGS[it["id"]], it["id"], x, y, w, h, k, TILE_PAD * k, "pattern")[0]
    if it["kind"] == "word":
        return word_sym(it, x + PAD * k, y + PAD * k, w - 2 * PAD * k, h - 2 * PAD * k, k, 4.0 * k)
    pad, caph = PAD * k, CAP_H * k
    out = [item_picture(it, x + pad, y + pad, w - 2 * pad, h - caph - pad, k, 4.0 * k)]
    nm = it["name"]
    lines, size = caption_lines(nm, w - 2 * pad - 4)
    size *= k
    lh = size * 1.1
    base = y + h - 8 * k - (len(lines) - 1) * lh
    for i, ln in enumerate(lines):
        out.append(ftext(x + w / 2, base + i * lh, ln, size, OSW7, 700, "Oswald", "middle", cell=cell, cls="qcap", ident=it["id"]))
    return "".join(out)


def free_square(x, y, w, h, k=1.0):
    d = 17.0 * k
    ht = heart(x + w / 2, y + h / 2 - 3 * k, d, ACCENT, "#000", 1.8 * k, "ht free")
    ft = ftext(x + w / 2, y + h / 2 + 33 * k, "FREE", 14 * k, OSW7, 700, "Oswald", "middle", cell=(x, y, w, h), cls="fr", extra=f'letter-spacing="{1.4 * k:.1f}"')
    return ht + ft


def board_grid(b, ox=0, oy=0, scale=1.0, sw=1.7):
    w = h = CELL * scale
    out = []
    for i, cid in enumerate(b["cells"]):
        r, c = divmod(i, SIZE)
        x, y = ox + c * w, oy + r * h
        if cid is None:
            out.append(f'<g class="bsq" data-id="free" data-cell="{x:.2f},{y:.2f},{w:.2f},{h:.2f}">{free_square(x, y, w, h, scale)}</g>')
        else:
            out.append(f'<g class="bsq" data-id="{cid}" data-cell="{x:.2f},{y:.2f},{w:.2f},{h:.2f}">{square_contents(BY_ID[cid], x, y, w, h, scale)}</g>')
    H = SIZE * h
    out.append(f'<rect x="{ox + sw / 2}" y="{oy + sw / 2}" width="{SIZE * w - sw}" height="{H - sw}" fill="none" stroke="#000" stroke-width="{sw * 1.5}"/>')
    for k in range(1, SIZE):
        out.append(f'<line x1="{ox + k * w}" y1="{oy}" x2="{ox + k * w}" y2="{oy + H}" stroke="#000" stroke-width="{sw}"/>')
        out.append(f'<line x1="{ox}" y1="{oy + k * h}" x2="{ox + SIZE * w}" y2="{oy + k * h}" stroke="#000" stroke-width="{sw}"/>')
    return "".join(out), SIZE * w, H


def board_page(b, page_no, watermark=False):
    grid, w, h = board_grid(b)
    sub = "Listen or read the clue, find it on your board, then cover it"
    return (f'<section class="page" data-board="{b["n"]}">{wm(watermark)}'
            f'{top(sub, f"LEVEL {b["level"]}", f"Board {b["n"]} of {N_BOARDS}", ak=b["level"] == 2)}'
            f'{NAME}<div class="body">{svg(w + 2, h + 2, f"<g transform=\"translate(1 1)\">{grid}</g>")}</div>'
            f'<div class="how" style="text-align:center">Cover the heart first. Five in a row wins: across, down or diagonal.</div>{foot(f"Page {page_no}")}</section>')


def blank_page(page_no):
    w = h = CELL
    out = []
    for i in range(25):
        r, c = divmod(i, SIZE)
        x, y = c * w, r * h
        if i == FREE_AT:
            out.append(free_square(x, y, w, h))
        else:
            out.append(f'<line x1="{x + 12}" y1="{y + h / 2 + 4}" x2="{x + w - 12}" y2="{y + h / 2 + 4}" stroke="#777" stroke-width="0.9"/>')
    H = SIZE * h
    out.append(f'<rect x="0.85" y="0.85" width="{SIZE * w - 1.7}" height="{H - 1.7}" fill="none" stroke="#000" stroke-width="2.5"/>')
    for k in range(1, SIZE):
        out.append(f'<line x1="{k * w}" y1="0" x2="{k * w}" y2="{H}" stroke="#000" stroke-width="1.7"/>')
        out.append(f'<line x1="0" y1="{k * h}" x2="{SIZE * w}" y2="{k * h}" stroke="#000" stroke-width="1.7"/>')
    how = ("Write or draw one item in each square around the heart: a rhythm pattern, a note or rest, a music symbol or a tempo word. Choose from the "
           f'calling list (pages {ranges()["list"]}), then make calling cards to match.')
    return (f'<section class="page" data-blank="1">{top("Blank board: make your own", "BLANK", "Make your own")}{NAME}'
            f'<div class="how">{how}</div>'
            f'<div class="body">{svg(SIZE * w + 2, H + 2, f"<g transform=\"translate(1 1)\">{"".join(out)}</g>")}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- calling cards
CALL_W, CALL_H = 270, 148
CARD_AREA = (2 * CALL_W, 4 * CALL_H)


def syllable_labels(it, tx, s, line_y, cell, cls="syl"):
    """Syllable under each token of a pattern card, centred on the token's ink."""
    p, f = it["pat"], PAT_FIGS_TS[it["id"]]
    out, x0 = [], f.n0
    for t in p:
        if t == "e":
            xc = x0 + ink_w("e") / 2
        elif t == "s":
            xc = x0 + ink_w("s") / 2
        elif t == "q":
            xc = x0 + HEAD_W / 2
        elif t == "h":
            xc = x0 + HEAD_W / 2 + 0.9
        elif t == "d":
            xc = x0 + HEAD_W / 2 + 2.0
        elif t == "r":
            xc = x0 + gbox(CP["qrest"])[4] / 2
        elif t == "H":
            xc = x0 + gbox(CP["hrest"])[4] / 2 + 0.9
        else:
            raise KeyError(t)
        say = TOKENS[t]["say"]
        size = min(15.0, 0.92 * TOKENS[t]["tw"] * s / OSW7.w(say, 1.0)) if t == "s" else 15.0
        out.append(ftext(tx + s * xc, line_y, say, size, OSW7, 700, "Oswald", "middle", cell=cell, cls=cls, ident=it["id"], extra=f'data-x0="{x0:.3f}"'))
        x0 += TOKENS[t]["tw"]
    return "".join(out)


def card_head(it, x, y, w):
    o = [pill(x + 17, y + 16, f'#{it["id"]}', 12)]
    pw = len(f'#{it["id"]}') * 12 * 0.56 + 14
    o.append(text(x + 17 + pw + 8, y + 31, f'Level {it["level"]}', 9, 500, anchor="start", extra='letter-spacing="0.1em"', upper=True, fill="#444"))
    o.append(heart(x + 17 + pw + 8 + 62, y + 26.2, 3.6, ACCENT, "#000", 0.9, "ht card"))
    o.append(text(x + w - 17, y + 31, GROUP_SHORT[it["group"]], 9.5, 500, anchor="end", extra='letter-spacing="0.1em"'))
    return "".join(o)


def calling_card(it, x, y, w=CALL_W, h=CALL_H):
    cell = (x + 7, y + 7, w - 14, h - 14)
    o = [f'<rect x="{x + 7}" y="{y + 7}" width="{w - 14}" height="{h - 14}" rx="12" fill="#fff" stroke="#000" stroke-width="1.8" data-card="{it["id"]}"/>']
    o.append(card_head(it, x, y, w))
    if it["kind"] == "pat":
        g, s, tx, ty = place(PAT_FIGS_TS[it["id"]], it["id"], x + 14, y + 40, w - 28, 58, 1.7, 4.0, "pattern card")
        o.append(g)
        o.append(syllable_labels(it, tx, s, y + 120, cell))
        return "".join(o)
    o.append(text(x + 20, y + 54, "Read aloud", 8.5, 500, anchor="start", extra='letter-spacing="0.14em"', fill="#A61E4D", upper=True))
    lines = wrap(it["defn"], SS6, 12, 128)
    o.append(f'<g class="dfn" data-id="{it["id"]}">')
    for i, ln in enumerate(lines):
        o.append(ftext(x + 20, y + 72 + i * 14.6, ln, 12, SS6, 600, "Source Sans 3", "start", cell=cell, cls="dl", ident=it["id"]))
    o.append("</g>")
    o.append(f'<line x1="{x + 158}" y1="{y + 42}" x2="{x + 158}" y2="{y + h - 18}" stroke="#666" stroke-width="0.9" stroke-dasharray="5 3"/>')
    o.append(text(x + 210, y + 54, "Answer", 8.5, 500, extra='letter-spacing="0.14em"', upper=True, fill="#444"))
    o.append(item_picture(it, x + 164, y + 58, 92, 54, 0.75, 4.0, extra_cls=" card"))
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
    ids = IDS[k * CALLS_PER_PAGE:(k + 1) * CALLS_PER_PAGE]
    body = cut_grid()
    for i, cid in enumerate(ids):
        body += calling_card(BY_ID[cid], (i % 2) * CALL_W, (i // 2) * CALL_H)
    return (f'<section class="page" data-calls="{k}">{wm(watermark)}'
            f'{top(f"Calling cards #{ids[0]}–#{ids[-1]}", "CALLER", f"Page {k + 1} of {N_CALL_PAGES}")}'
            f'<div class="how" style="margin-top:7pt">Print on card stock and cut on the dashed lines. <b>Pattern cards:</b> clap and say the rhythm. '
            f'<b>Clue cards:</b> read the left side aloud; the answer is on the right. Cards #1–#{len(L_POOL[1])} are Level 1, the rest are Level 2.</div>'
            f'<div class="body">{svg(*CARD_AREA, body)}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- calling list (also the answer list)
ROW_H = 31.0


def list_page(k, page_no, watermark=False):
    ids = IDS[k * LIST_ROWS:(k + 1) * LIST_ROWS]
    W = 540
    o = []
    for r, cid in enumerate(ids):
        it = BY_ID[cid]
        y = r * ROW_H
        cell = (0, y, W, ROW_H)
        if r % 2 == 0:
            o.append(f'<rect x="0" y="{y}" width="{W - 1}" height="{ROW_H}" fill="#f1f1f1"/>')
        o.append(f'<rect x="7" y="{y + ROW_H / 2 - 6}" width="12" height="12" rx="2" fill="#fff" stroke="#000" stroke-width="1.2"/>')
        o.append(text(28, y + ROW_H / 2 + 3.6, f"#{cid}", 10.5, 700, anchor="start"))
        o.append(f'<g class="lrow" data-id="{cid}">')
        if it["kind"] == "pat":
            g, _, _, _ = place(PAT_FIGS[cid], cid, 62, y + 1, 168, ROW_H - 2, 0.62, 2.5, "pattern lst")
            o.append(g)
            o.append(ftext(246, y + 13, pat_says(it["pat"]), 11.5, OSW7, 700, "Oswald", "start", cell=cell, cls="lsay", ident=cid))
            o.append(ftext(246, y + 23.5, pat_words(it["pat"]), 7.8, SS4, 400, "Source Sans 3", "start", fill="#444", cell=cell, cls="lwd", ident=cid))
            o.append(ftext(W - 10, y + 17.5, pat_count(it["pat"]), 10, SS6, 600, "Source Sans 3", "end", cell=cell, cls="lct", ident=cid))
        else:
            o.append(item_picture(it, 62, y + 1, 104, ROW_H - 2, 0.5, 3.0, extra_cls=" lst"))
            nm = it["name"].upper()
            o.append(ftext(172, y + 15, nm, min(11, 108 / OSW7.w(nm, 1.0)), OSW7, 700, "Oswald", "start", cell=cell, cls="ln2", ident=cid))
            o.append(ftext(172, y + 25, it["group"].upper() + f" · LEVEL {it['level']}", 6.8, SS6, 600, "Source Sans 3", "start", fill="#555", cell=cell, cls="lc", ident=cid,
                           extra='letter-spacing="0.08em"'))
            o.append(f'<g class="dfn" data-id="{cid}">')
            dl = wrap(it["defn"], SS4, 9.0, 246)
            y0 = y + (ROW_H / 2 + 3.2 if len(dl) == 1 else 12.6)
            for i, ln in enumerate(dl):
                o.append(ftext(284, y0 + i * 10.4, ln, 9.0, SS4, 400, "Source Sans 3", "start", cell=cell, cls="dl", ident=cid))
            o.append("</g>")
        o.append("</g>")
    body = svg(W, ROW_H * LIST_ROWS + 2, "".join(o))
    lo, hi = ids[0], ids[-1]
    return (f'<section class="page doc" data-list="{k}">{wm(watermark)}{top(f"Calling list and answers: cards #{lo}–#{hi}", "CALLER", "Tick as you call")}'
            f'<div class="how" style="margin-top:8pt;font-size:10.5pt">Tick each item as you call it, and check a winner’s covered squares against this list. Level 1 is cards #1–#{len(L_POOL[1])}; '
            f'Level 2 is #{len(L_POOL[1]) + 1}–#{N_ITEMS}. For rhythm patterns the last column is the count: a bracket is a beat you do not clap (held or silent), and & is the second eighth.</div>'
            f'<div class="body">{body}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- answer verification (one page per level)
def verify_page(level, page_no, watermark=False):
    use = appearances(BOARDS, level)
    rows = []
    for i in L_POOL[level]:
        it = BY_ID[i]
        nm = escape(pat_says(it["pat"])) if it["kind"] == "pat" else escape(it["name"])
        typ = {"pat": "Rhythm pattern", "nsym": "Note or rest", "sym": it["group"], "word": "Tempo word"}[it["kind"]]
        rows.append(f'<tr><td>{i}</td><td><b>{nm}</b></td><td>{typ}</td><td style="text-align:center">{use[i]}</td></tr>')
    mn, mx = min(use.values()), max(use.values())
    cnt = f"{mn}" if mn == mx else f"{mn} or {mx}"
    head = "<tr><th>#</th><th>Item</th><th>Type</th><th>On boards (of 15)</th></tr>"
    pg = "9.8pt" if level == 1 else "8.4pt"
    pad = "2.2pt" if level == 1 else "1.3pt"
    return (f'<section class="page doc" data-verify="{level}">{wm(watermark)}<div class="rule"><h1>Answer Verification: Level {level}</h1>'
            f'<div class="l" style="font-size:12.5pt">Every item on the Level {level} boards, counted from the 15 boards in this file</div></div>'
            f'<style>table.v{level} td, table.v{level} th {{ font-size: {pg} !important; padding: {pad} 4pt !important; }} table.v{level} {{ width: 100%; }}</style>'
            f'<table class="v{level}"><colgroup><col style="width:34pt"><col><col style="width:130pt"><col style="width:110pt"></colgroup>{head}{"".join(rows)}</table>'
            f'<p class="small" style="margin-top:4pt">Each Level {level} board holds 24 of the {len(L_POOL[level])} items plus the heart FREE space, so each item is on {cnt} of the 15 boards. '
            f'No two boards have the same items in the same squares, and no two boards share a winning line. A call that is not on a student’s board is normal.</p>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- rhythm key
KEY_DO = {"q": "Clap once on the beat.", "e": "Clap twice quickly: two claps share one beat.", "r": "No clap. Open your hands and whisper “shh” (a silent beat).",
          "h": "Clap on the first beat, then hold your hands together for the second.", "H": "No clap for two beats. Hands open, whisper “shh-shh”.",
          "d": "Clap on the first beat, then hold your hands together for two more beats.", "w": "Clap on the first beat and hold for four beats.",
          "W": "A whole measure of silence: no clap for four beats.", "s": "Clap four fast, even claps in one beat."}


def key_page(page_no, watermark=False):
    rows = []
    for t in "qerhHdswW":
        f = build_fig(t, frame=False, kind="symbol")
        g, _, _, _ = place(f, t, 0, 0, 84, 38, 1.2, 3.0, "symbol")
        b = int(TOKENS[t]["beats"])
        rows.append(f'<tr data-tok="{t}"><td style="width:92pt;padding:1pt 3pt">{svg(84, 38, g, "display:block")}</td><td><b>{TOKENS[t]["name"].capitalize()}</b></td>'
                    f'<td style="text-align:center">{b}</td><td style="font-family:Oswald;font-weight:700;font-size:12pt;white-space:nowrap">{TOKENS[t]["say"]}</td>'
                    f'<td style="font-size:9.8pt">{KEY_DO[t]}</td></tr>')
    ex = [it for it in ITEMS if it["kind"] == "pat" and it["pat"] in ("qeh", "dq")]
    ex.sort(key=lambda it: ("qeh", "dq").index(it["pat"]))
    ex_svg = svg(CALL_W * 2, CALL_H, f'<g>{calling_card(ex[0], 0, 0)}</g><g transform="translate({CALL_W} 0)">{calling_card(ex[1], 0, 0)}</g>')
    return (f'<section class="page doc t" data-key="1">{wm(watermark)}<div class="rule"><h1>Clap-and-Say Key</h1>'
            f'<div class="l" style="font-size:12.5pt">Nine rhythm symbols: Level 1 uses the first five, Level 2 adds the last four</div></div>'
            f'<table><tr><th>Symbol</th><th>Name</th><th>Beats</th><th>We say</th><th>We do</th></tr>{"".join(rows)}</table>'
            f'<div class="cols"><div><h2>Keep a steady beat</h2><p>Every pattern is one measure of 4/4: <b>four steady beats</b>. Tap or step the beat (1 2 3 4) '
            f'while you clap. The patterns on every card add up to exactly 4 beats.</p></div>'
            f'<div><h2>How to read a card</h2><p>The syllable under each note or rest tells you what to say. Two eighths joined by a beam are one beat: <b>ti-ti</b>. '
            f'Four sixteenths are one beat too: <b>ti-ka-ti-ka</b>. A dot adds half the note’s value.</p></div></div>'
            f'<h2 style="margin-top:4pt">Two examples</h2>{ex_svg}'
            f'<p class="small" style="margin-top:4pt">All stems point up: that is the convention on a one-line rhythm staff, where every note sits on the one line. '
            f'The numbers “1 2 3 4” are the beats; & is the second eighth and “e & a” are the other sixteenths.</p>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- teacher pages
def chance_text():
    a, b = SIM[1], SIM[2]
    return (f"In {TRIALS:,} computer-simulated games per level (cards called in random order, all 15 boards of the level in play, heart covered), the first bingo came "
            f"after a median of {a['median']} calls on Level 1 (middle 80% of games: {a['p10']} to {a['p90']}) and {b['median']} calls on Level 2 "
            f"({b['p10']} to {b['p90']}). In {a['ties']:.0%} of Level 1 games and {b['ties']:.0%} of Level 2 games, two or more boards finished on the same call.")


TIE_RULE = ("If two or more students call BINGO on the same card, they all win: every student whose line was completed by that call shares the win. "
            "For a single winner, use a tie-breaker: draw one more card from the unused pile and clap it or read it; the first tied student to name it correctly wins. "
            "Check every winner against the calling list before you award the win.")

HEART_CELLS = {(0, 1), (0, 3), (1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (2, 0), (2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3), (4, 2)}


def heart_shape_svg():
    c = 22
    out = []
    for r in range(5):
        for k in range(5):
            on = (r, k) in HEART_CELLS
            out.append(f'<rect x="{k * c + 1}" y="{r * c + 1}" width="{c - 2}" height="{c - 2}" fill="{ACCENT if on else "#fff"}" stroke="#000" stroke-width="1"/>')
    return svg(5 * c + 2, 5 * c + 2, "".join(out), "display:block;margin:2pt 0")


def teacher_page(page_no):
    rg = ranges()
    u1, u2 = appearances(BOARDS, 1), appearances(BOARDS, 2)
    n1, n2 = len(L_POOL[1]), len(L_POOL[2])
    rows = [("How to play", rg["howto"], "rules, tie rule, variations"),
            ("Clap-and-say key", rg["key"], "nine rhythm symbols, syllables"),
            (f"Calling list and answers ({N_ITEMS})", rg["list"], "tick boxes, notation, definitions"),
            ("Answer verification (2)", rg["verify"], "each item, how often it appears"),
            (f"Calling cards ({N_ITEMS})", rg["calls"], f"{CALLS_PER_PAGE} per page"),
            (f"Bingo boards ({N_BOARDS})", rg["boards"], "one per page, all different"),
            ("Blank board", rg["blank"], "make your own"),
            ("Terms of use, thank you", rg["terms"], "license, credits, please rate")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    return (f'<section class="page doc t" style="font-size:10pt"><style>.tn p, .tn li {{ font-size: 10.2pt !important; line-height: 1.3 !important; }}</style>'
            f'<div class="tn"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:12.5pt">{TITLE} · grades 2–5 · {N_BOARDS} boards · 2 levels · {N_ITEMS} calling cards</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2>'
            f'<p>A whole-class listening and reading game for a February music lesson. You clap and say a rhythm, or read a clue, and students find it on their 5 × 5 board '
            f'and cover it. Every board has a heart in the centre as a FREE space. The hearts are decoration: the music is what the game checks, and it works any time of year.</p>'
            f'<h2>Two levels</h2><ul>'
            f'<li><b>Level 1</b> (boards 1–15, pages {rg["l1"]}): notes and rests. Five symbols with their names (quarter note, quarter rest, half note, half rest, two eighth notes) '
            f'and 24 one-measure rhythm patterns. {n1} items; each board holds 24.</li>'
            f'<li><b>Level 2</b> (boards 16–30, pages {rg["l2"]}): adds the dotted half note, whole note, whole rest and four sixteenth notes, 14 more rhythm patterns, '
            f'17 music symbols (dynamics, hairpins, repeat sign, segno, coda, fermata, clefs, accidentals) and 6 tempo words. {n2} items; each board holds 24.</li></ul>'
            f'<h2>Different boards, fair counts</h2>'
            f'<p>No two boards are alike and no two share a winning line. Counted from the boards: on Level 1 every item is on {min(u1.values())} or {max(u1.values())} of the 15 boards; '
            f'on Level 2 every item is on {min(u2.values())} or {max(u2.values())} of the 15 boards. Pages {rg["verify"]} list every count.</p>'
            f'<h2>Tie rule</h2><p>Two students can finish on the same call. Agree the rule first: they share the win, or play the tie-breaker on page {rg["howto"]}.</p>'
            f'</div><div>'
            f'<h2>What’s inside ({rg["total"]} pages)</h2><table><tr><th>Part</th><th>Pages</th><th>Contents</th></tr>{trs}</table>'
            f'<h2>Which grade</h2><ul>'
            f'<li><b>Grades 2–3:</b> Level 1, showing the card as you clap.</li>'
            f'<li><b>Grades 3–4:</b> Level 1 with the card hidden, then Level 2.</li>'
            f'<li><b>Grades 4–5:</b> Level 2, reading the clue cards without the name.</li></ul>'
            f'<h2>Getting ready</h2><ul>'
            f'<li>Print the boards you need (pages {rg["boards"]}) single-sided; card stock or lamination lets you reuse them.</li>'
            f'<li>Print and cut the calling cards (pages {rg["calls"]}). Level 1 uses cards #1–#{n1}; Level 2 uses #{n1 + 1}–#{N_ITEMS}.</li>'
            f'<li>Markers: paper hearts, counters, buttons or small paper squares.</li></ul>'
            f'<h2>Standards</h2><p>Supports rhythm reading and understanding of notation and expressive terms (National Core Arts Standards, Music, MU:Pr4.2 and MU:Pr4.3, grades 2–5).</p>'
            f'<p class="small">No songs, lyrics or copyrighted characters are used. Every note, rest and symbol is drawn in standard music notation.</p>'
            f'</div></div></div><div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


def howto_page(page_no):
    rg = ranges()
    n1 = len(L_POOL[1])
    return (f'<section class="page doc t m"><style>.hw p, .hw li {{ font-size: 12pt !important; line-height: 1.38 !important; margin-bottom: 5pt !important; }} .hw h2 {{ font-size: 15pt !important; margin-top: 13pt !important; }}</style>'
            f'<div class="hw"><div class="rule"><h1>How to Play</h1>'
            f'<div class="l" style="font-size:13pt">Listen or read, find it, cover it</div></div>'
            f'<div class="cols"><div>'
            f'<h2>The basic game</h2><ol>'
            f'<li>Choose a level. Give each student a board (pages {rg["boards"]}) and markers. Everyone covers the <b>heart</b> in the centre first.</li>'
            f'<li>Shuffle the calling cards (pages {rg["calls"]}): cards #1–#{n1} for Level 1, #{n1 + 1}–#{N_ITEMS} for Level 2. Draw one.</li>'
            f'<li><b>Rhythm pattern card:</b> count in “1 2 3 4”, then clap and say it (key on page {rg["key"]}). <b>Clue card:</b> read the left side aloud.</li>'
            f'<li>Students find it on their board and cover it. Clap it a second time if they need it.</li>'
            f'<li>Show the card, then tick the item on the calling list (pages {rg["list"]}).</li>'
            f'<li>Five in a row wins: across, down or diagonal. The winner reads or claps back each covered square, and you check them against the list.</li></ol>'
            f'<h2>Ways to call</h2><ul>'
            f'<li><b>Listen only</b> (standard): clap the rhythm or read the clue, card hidden.</li>'
            f'<li><b>See and say</b> (easier): show the card and say the syllables together.</li>'
            f'<li><b>Student caller</b>: a student draws a card and calls it.</li></ul>'
            f'</div><div>'
            f'<h2>Tie rule</h2><div class="box"><p style="margin:0">{TIE_RULE}</p></div>'
            f'<h2>How long does a game take?</h2><p>{chance_text()}</p>'
            f'<h2>Game variations</h2><ul>'
            f'<li><b>Heart shape</b>: cover the 16 squares that make a heart (the picture below). The heart in the centre is part of the shape.</li>'
            f'<li><b>Four corners</b>, <b>X</b> (both diagonals) or <b>blackout</b> (every square).</li>'
            f'<li><b>Name it</b>: the winner names each covered rhythm in words, e.g. “quarter, two eighths, half”.</li></ul>'
            f'<div style="display:flex;gap:10pt;align-items:center"><div>{heart_shape_svg()}</div>'
            f'<p style="font-size:10pt;margin:0">Heart shape: the filled squares must all be covered to call BINGO.</p></div>'
            f'</div></div></div><div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


def terms_page(page_no):
    return (f'<section class="page doc lg"><div class="rule"><h1>Terms of Use</h1>'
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
            f'<li>Layouts, boards, cards, hearts and notation: original work, {BRAND} by {STORE}. Everything is drawn in code.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- cover art (hearts, a tilted board, notation: all drawn in code)
HERO_W, HERO_H = 640, 440
HERO_BOARD = dict(x=122, y=26, k=0.70)       # board card origin and scale


def hero_svg(width_css):
    b = BOARDS[0]
    k = HERO_BOARD["k"]
    grid, w, h = board_grid(b, 0, 0, k, 1.7 * k + 0.4)
    c = CELL * k
    marks = ""
    for i in (0, 6, 18, 24):
        r, cc = divmod(i, SIZE)
        cx, cy = cc * c + c / 2, r * c + c / 2
        marks += f'<rect x="{cc * c + 3}" y="{r * c + 3}" width="{c - 6}" height="{c - 6}" fill="#fff"/>' + heart(cx, cy - 2, 14.5, ACCENT, "#000", 2.4, "ht mark")
    card = (f'<g transform="translate({HERO_BOARD["x"]} {HERO_BOARD["y"]}) rotate(-3 {w / 2} {h / 2})"><rect x="-10" y="-10" width="{w + 20}" height="{h + 20}" rx="10" '
            f'fill="#fff" stroke="#000" stroke-width="3.5"/>{grid}{marks}</g>')
    side = (heart(54, 100, 27, "#fff", "#000", 3.4, "ht big") + heart(52, 218, 17, "#000", "#000", 1, "ht big")
            + heart(50, 322, 22, "#fff", "#000", 3.2, "ht big")
            + heart(588, 92, 21, "#000", "#000", 1, "ht big") + heart(586, 210, 28, "#fff", "#000", 3.4, "ht big") + heart(588, 330, 18, "#fff", "#000", 3.0, "ht big"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {HERO_W} {HERO_H}" width="{width_css}" style="display:block;overflow:visible">{side}{card}</svg>')


def cover_page():
    rg = ranges()
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div class="panel"><div style="width:6.5in">{hero_svg("100%")}</div></div>'
            f'<div class="ctitle"><div class="a">VALENTINE’S DAY</div><div class="b">MUSIC BINGO</div>'
            f'<div class="c">Rhythms · note names · symbols · tempo words · 5 × 5 boards with a heart FREE space</div></div>'
            f'<div class="cband">Grades 2–5 <em>·</em> {N_BOARDS} boards <em>·</em> 2 levels <em>·</em> {N_ITEMS} calling cards <em>·</em> {rg["total"]} pages</div></section>')


# ---------------------------------------------------------------- page assembly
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
    if k == "key":
        return key_page(ix[key], watermark)
    if k == "list":
        return list_page(item[1], ix[key], watermark)
    if k == "verify":
        return verify_page(item[1], ix[key], watermark)
    if k == "calls":
        return calls_page(item[1], ix[key], watermark)
    if k == "board":
        return board_page(BOARDS[item[1] - 1], ix[key], watermark)
    if k == "blank":
        return blank_page(ix[key])
    if k == "terms":
        return terms_page(ix[key])
    raise KeyError(k)


PREVIEW_PICKS = [("board", 1), ("board", 16), ("calls", 0), ("list", 0)]


def preview_pages():
    return [render_page(p, watermark=True) for p in PREVIEW_PICKS]


# ---------------------------------------------------------------- square images (2000 x 2000)
SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 28px; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; }
.sq .band em { font-style: normal; color: #fff; }
.sq .series { position: absolute; left: 0; right: 0; bottom: 62px; background: ACCENT; color: #000; text-align: center; font-family: 'Oswald'; font-weight: 700;
              text-transform: uppercase; letter-spacing: .24em; font-size: 22px; padding: 7px 0 8px; border-top: 3px solid #000; border-bottom: 3px solid #000; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; overflow: hidden; }
.shot img { display: block; width: 100%; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 16px; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 18px; }
.swm { position: absolute; left: 50%; top: 50%; transform: translate(-50%,-50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
       color: rgba(0,0,0,.14); white-space: nowrap; letter-spacing: .06em; z-index: 9; pointer-events: none; }
.rib { position: absolute; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .05em;
       padding: 8px 22px 9px; font-size: 34px; line-height: 1; z-index: 5; }
.panel2 { position: relative; width: 1000px; background: ACCENT; border-top: 3px solid #000; border-bottom: 3px solid #000; display: flex; justify-content: center; align-items: center; }
.step { width: 290px; }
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
        f'<div class="panel2" style="margin-top:12px;height:520px"><div style="width:740px;margin-top:2px">{hero_svg("100%")}</div>'
        f'<div class="rib" style="left:20px;top:18px;font-size:30px;padding:7px 14px 8px;transform:rotate(-4deg)">{N_BOARDS} boards</div>'
        f'<div class="rib" style="right:20px;top:18px;font-size:30px;padding:7px 14px 8px;transform:rotate(4deg)">2 levels</div></div>'
        f'<div class="hd" style="font-size:78px;margin-top:24px">Valentine’s Day</div>'
        f'<div class="hd" style="font-size:122px;margin-top:0px">Music Bingo</div>'
        f'<div class="sub" style="font-size:28px;margin-top:8px">Rhythms · symbols · tempo words · calling cards</div>'
        f'<div class="series">{BRAND} · Music Bingo Series</div>'
        f'<div class="band">Grades 2–5 <em>·</em> {N_BOARDS} boards <em>·</em> {N_ITEMS} calling cards <em>·</em> {rg["total"]} pages</div></div>')


def preview_square_1(img1, img2):
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:70px;margin-top:18px">{N_BOARDS} boards, 2 levels</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Every board is different, with a heart FREE space</div>'
        f'<div style="display:flex;gap:56px;margin-top:34px;align-items:flex-start;width:900px;justify-content:center">'
        f'<div style="width:420px"><div class="shot"><img src="{img1}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div class="lbl">Level 1: board 1<span>Notes, rests and rhythm patterns</span></div></div>'
        f'<div style="width:420px"><div class="shot"><img src="{img2}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div class="lbl">Level 2: board 16<span>Adds symbols, terms and new notes</span></div></div></div>'
        f'<div class="band">{N_BOARDS} boards <em>·</em> {N_ITEMS} calling cards <em>·</em> print and play</div></div>')


def preview_square_2():
    """Thumbnail 3: how it works, three steps, drawn from the real card and board code."""
    b = BOARDS[0]
    pid = next(c for c in b["cells"][:12] if c and BY_ID[c]["kind"] == "pat")
    it = BY_ID[pid]
    card = (svg(CALL_W, CALL_H, calling_card(it, 0, 0), "display:block;width:100%;height:auto")
            + f'<div style="border-top:2px solid #000;text-align:center;font-family:Oswald;font-weight:700;font-size:30px;padding:18px 0 20px;line-height:1;white-space:nowrap">'
              f'<span style="background:#000;color:#fff;padding:4px 12px 6px;border-radius:6px">{escape(pat_says(it["pat"]))}</span></div>')
    w = CELL
    cells = [0, 1, 5, 6]
    sub = "".join(f'<g class="bsq">{square_contents(BY_ID[b["cells"][i]], (j % 2) * w, (j // 2) * w, w, w)}</g>' for j, i in enumerate(cells))
    hit = [j for j, i in enumerate(cells) if b["cells"][i] == pid]
    disc = "".join(f'<rect x="{(j % 2) * w + 2}" y="{(j // 2) * w + 2}" width="{w - 4}" height="{w - 4}" fill="#fff"/>'
                   + heart((j % 2) * w + w / 2, (j // 2) * w + w / 2 - 3, 30, ACCENT, "#000", 3) for j in hit)
    grid = sub + disc + (f'<rect x="1" y="1" width="{2 * w - 2}" height="{2 * w - 2}" fill="none" stroke="#000" stroke-width="2.4"/>'
                         f'<line x1="{w}" y1="0" x2="{w}" y2="{2 * w}" stroke="#000" stroke-width="1.7"/>'
                         f'<line x1="0" y1="{w}" x2="{2 * w}" y2="{w}" stroke="#000" stroke-width="1.7"/>')
    board2 = svg(2 * w, 2 * w, grid, "display:block;width:100%;height:auto")
    scale = 0.5
    sg, w4, h4 = board_grid(b, scale=scale)
    c = CELL * scale
    row = "".join(f'<rect x="{k * c + 2}" y="{2 * c + 2}" width="{c - 4}" height="{c - 4}" fill="#fff"/>'
                  + heart(k * c + c / 2, 2 * c + c / 2 - 1, 11, ACCENT, "#000", 2) for k in range(5))
    board3 = svg(w4 + 2, h4 + 2, f'<g transform="translate(1 1)">{sg}{row}'
                 f'<rect x="1.4" y="1.4" width="{w4 - 2.8}" height="{h4 - 2.8}" fill="none" stroke="#000" stroke-width="2.6"/></g>', "display:block;width:100%;height:auto")
    steps = [("1", card, "Clap and say it", "or read the clue"), ("2", board2, "Find and cover", "Students cover the match"),
             ("3", board3, "Five in a row", "Across, down or diagonal")]
    cols = "".join(f'<div class="step"><div class="num">{n}</div><div class="crop">{img}</div><div class="cap">{a}<span>{b_}</span></div></div>'
                   for n, img, a, b_ in steps)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:72px;margin-top:20px">How it works</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Three steps, no prep beyond printing</div>'
        f'<div style="position:relative;display:flex;gap:24px;margin-top:120px;align-items:flex-start">{cols}'
        f'<div class="swm" style="font-size:160px">PREVIEW</div></div>'
        f'<div class="band">Listen <em>·</em> find <em>·</em> cover <em>·</em> bingo</div></div>')


def preview_square_3(imgs):
    rg = ranges()
    labels = [("Calling cards", f"{N_ITEMS} cards, clap or read"), ("Clap-and-say key", "9 rhythm symbols"), ("Calling list", "tick boxes and answers"),
              ("Answer verification", "every item counted"), ("How to play", "tie rule, variations"), ("Teacher notes", "levels and grades")]
    tiles = "".join(f'<div style="width:206px"><div class="shot"><img src="{src}"></div><div class="lbl" style="margin-top:12px">{a}<span>{b}</span></div></div>'
                    for src, (a, b) in zip(imgs, labels))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:16px">Everything you need</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">{N_BOARDS} boards plus the teacher pages</div>'
        f'<div style="position:relative;display:flex;flex-wrap:wrap;gap:22px 40px;width:900px;margin-top:34px;justify-content:center">{tiles}'
        f'<div class="swm" style="font-size:140px">PREVIEW</div></div>'
        f'<div class="band">{rg["total"]} pages <em>·</em> 2 levels <em>·</em> answer list <em>·</em> teacher notes</div></div>')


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
    subprocess.run(["pdftoppm", "-png", "-r", str(dpi), "-f", str(page), "-l", str(page), "-singlefile", src, os.path.join(BUILD, out)], check=True)


def tpt_json(pages):
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": ["Music"], "tags": TAGS, "formats": ["PDF"], "pages": pages,
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


def upload_md():
    rg = ranges()
    n = rg["total"]
    u1, u2 = appearances(BOARDS, 1), appearances(BOARDS, 2)
    n1, n2 = len(L_POOL[1]), len(L_POOL[2])
    a, b = SIM[1], SIM[2]
    desc = f"""Students can clap a quarter note but go quiet at a rest, and the signs on the page are still a mystery? This Valentine's Day music bingo has them listen to a rhythm or a clue, find it on their 5 × 5 board and cover it, so every call is a quick check on note values, rests, symbols and tempo words. {N_BOARDS} different boards with a heart FREE space, {N_ITEMS} calling cards, two levels, and nothing to prep except printing.

WHAT'S INCLUDED ({n} pages, PDF, US Letter)
• Cover page (1 page)
• Teacher notes (1 page) and How to Play with ways to call, game variations and a tie rule (1 page)
• Clap-and-say key: nine rhythm symbols with syllables and hand actions (1 page)
• Calling list and answers: all {N_ITEMS} items with tick boxes, notation and definitions ({N_LIST_PAGES} pages)
• Answer verification: every item and how often it appears on the boards (2 pages)
• {N_ITEMS} calling cards, {CALLS_PER_PAGE} per page: clap-and-say cards for every rhythm pattern, read-aloud clue cards with answers ({N_CALL_PAGES} pages)
• {N_BOARDS} bingo boards, 5 × 5, one per page ({N_BOARDS} pages): Level 1 boards 1–15, Level 2 boards 16–30
• One blank board to make your own (1 page)
• Terms of use and thank-you page (1 page)

TWO LEVELS
• Level 1 (grades 2–3): quarter note, quarter rest, half note, half rest and two eighth notes by name, plus 24 one-measure rhythm patterns in 4/4. {n1} items; 24 on each board.
• Level 2 (grades 3–5): adds the dotted half note, whole note, whole rest and four sixteenth notes, 14 more rhythm patterns, 17 music symbols (dynamics pp to ff, crescendo, decrescendo, repeat sign, segno, coda, fermata, treble and bass clef, sharp, flat, natural) and 6 tempo words (largo, adagio, andante, allegro, presto, ritardando). {n2} items; 24 on each board.
Every pattern adds up to exactly 4 beats and every note, rest and symbol is drawn in standard music notation, with stems, beams, dots and rests engraved correctly.

DIFFERENT BOARDS, FAIR COUNTS
No two boards are alike and no two share a winning line. Counted from the boards, every Level 1 item is on {min(u1.values())} or {max(u1.values())} of the 15 boards and every Level 2 item is on {min(u2.values())} or {max(u2.values())} of the 15 boards, and the verification pages show every count.

HOW IT WORKS
Draw a card, then clap and say the rhythm or read the clue. Students find it on their board and cover it, starting with the heart in the centre. Five in a row wins, and the winner reads or claps back the covered squares. Variations include a heart shape, four corners, X and blackout, and a tie rule is on the How to Play page. In {TRIALS:,} simulated games the first bingo came after a median of {a['median']} calls on Level 1 and {b['median']} calls on Level 2.

• Grades 2-5
• Valentine's Day theme, with hearts drawn on every board and card
• Prints well in black and white
• No songs, lyrics or copyrighted characters

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week."""
    return f"""# UPLOAD: {TITLE} (TpT 139)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`.

**Live by 15 January 2027** (February product).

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

2nd, 3rd, 4th, 5th (`2nd-grade`, `3rd-grade`, `4th-grade`, `5th-grade` in tpt.json).

## 4. Subjects and tags

- Subject: Music
- Tags: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Resource type

- Games
- Activities
- Printables

(`tools/tpt.js` does not set resource type; pick these by hand if TpT asks.)

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Pr4.2 and MU:Pr4.3 (rhythm reading, notation and expressive terms), grades 2-5. Leave blank if unsure.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. The {n}-page single sits inside the $4.50-6.50 classroom-single band.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 pages, watermarked "PREVIEW"): Level 1 board 1, Level 2 board 16, calling cards #1-#8 and the first page of the calling list and answers.

## 9. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© {YEAR} {STORE} · {BRAND} · For single-classroom use".
- [ ] Run `node tools/tpt.js publish tpt/139-valentines-day-music-bingo --dry-run` first to confirm the tags and the "Other Digital Goods - No Physical Media" tax code.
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
    pdf_png(PDF, ix[("board", 1)], "board1", 120)
    pdf_png(PDF, ix[("board", 16)], "board2", 120)
    for key, name in ((("calls", 0), "t_calls"), (("key",), "t_key"), (("list", 0), "t_list"), (("verify", 1), "t_verify"),
                      (("howto",), "t_how"), (("teacher",), "t_teacher")):
        pdf_png(PDF, ix[key if len(key) > 1 else key[0]], name, 90)
    sq = [write("cover.html", cover_square()), write("p1.html", preview_square_1("board1.png", "board2.png")), write("p2.html", preview_square_2()),
          write("p3.html", preview_square_3(["t_calls.png", "t_key.png", "t_list.png", "t_verify.png", "t_how.png", "t_teacher.png"]))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(len(plan())), f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"built {PDF} ({len(plan())} pages), {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")


# ---------------------------------------------------------------- checks
def attrs(s):
    return {k: unescape(v) for k, v in re.findall(r'([\w-]+)="([^"]*)"', s)}


def els(h, name, cls):
    return [attrs(m) for m in re.findall(rf'<{name} class="{cls}"([^>]*?)/?>', h)]


def near(a, b, tol=0.012):
    return abs(float(a) - float(b)) <= tol


def nums(s):
    return [float(v) for v in s.split(",")]


def inside(bb, rect, m):
    x0, y0, x1, y1 = bb
    rx, ry, rw, rh = rect
    return x0 >= rx + m - 0.011 and y0 >= ry + m - 0.011 and x1 <= rx + rw - m + 0.011 and y1 <= ry + rh - m + 0.011


def read_fig(inner):
    """Re-derive the rhythm from the drawn primitives only. Returns (events, errors); events = (x, duration, kind), x in staff spaces."""
    errs, ev = [], []
    heads, rests = els(inner, "text", "nh"), els(inner, "text", "rs")
    stems, beams, dots = els(inner, "line", "sm"), els(inner, "rect", "bm"), els(inner, "text", "dt")
    used_dots = 0
    used_stems = 0
    for hd in heads:
        cp, hx, hy = hd["data-cp"], float(hd["x"]), float(hd["y"])
        if cp not in ("E0A4", "E0A3", "E0A2") or not near(hy, 0):
            errs.append("notehead glyph or line wrong")
            continue
        if cp == "E0A2":
            if any(abs(float(s["x1"]) - (hx + HEAD_W - STEM_W / 2)) < 0.3 for s in stems):
                errs.append("a whole note must have no stem")
            ev.append((hx, Fr(4), "w"))
            continue
        sx = hx + HEAD_W - STEM_W / 2
        mine = [s for s in stems if near(s["x1"], sx) and near(s["x2"], sx)]
        if len(mine) != 1:
            errs.append(f"head at {hx:.2f} has {len(mine)} stems on its right edge")
            continue
        used_stems += 1
        s = mine[0]
        if not (near(s["y1"], -0.168) and near(s["y2"], -STEM_LEN) and near(s["stroke-width"], STEM_W) and s["data-dir"] == "up"):
            errs.append("stem not attached at the right edge going up to its full length")
        lv = 0
        for level, by in ((1, -STEM_LEN), (2, BEAM2_Y)):
            if any(float(bm["x"]) <= sx - STEM_W / 2 + 1e-6 and sx + STEM_W / 2 <= float(bm["x"]) + float(bm["width"]) + 1e-6
                   and near(bm["y"], by) and near(bm["height"], BEAM_T) for bm in beams):
                lv = level
        hdot = [d for d in dots if near(d["x"], hx + OPEN_W + DOT_GAP) and near(d["y"], DOT_Y) and d["data-cp"] == "E1E7"]
        if cp == "E0A3":
            if lv:
                errs.append("an open (half) note head cannot be beamed")
            if hdot:
                used_dots += 1
                ev.append((hx, Fr(3), "d"))
            else:
                ev.append((hx, Fr(2), "h"))
        else:
            if hdot:
                errs.append("dot on a filled head is not used here")
            ev.append((hx, {0: Fr(1), 1: Fr(1, 2), 2: Fr(1, 4)}[lv], {0: "q", 1: "e", 2: "s"}[lv]))
    if used_stems != len(stems):
        errs.append("a stem is not attached to a head")
    if used_dots != len(dots):
        errs.append("a dot does not belong to a half note")
    for r in rests:
        if not near(r["y"], 0):
            errs.append("rest not on the staff line")
        d = {"E4E5": (Fr(1), "r"), "E4E4": (Fr(2), "H"), "E4E3": (Fr(4), "W")}.get(r["data-cp"])
        if not d:
            errs.append("unknown rest glyph")
            continue
        ev.append((float(r["x"]), d[0], d[1]))
    ev.sort(key=lambda e: e[0])
    for bm in beams:
        inside_heads = [e for e in ev if e[2] in "es" and float(bm["x"]) - 1e-6 <= e[0] + HEAD_W - STEM_W <= float(bm["x"]) + float(bm["width"])]
        lvl = 1 if near(bm["y"], -STEM_LEN) else 2 if near(bm["y"], BEAM2_Y) else 0
        kinds = {e[2] for e in inside_heads}
        n = len(inside_heads)
        ok = (lvl == 1 and ((n == 2 and kinds == {"e"}) or (n == 4 and kinds == {"s"}))) or (lvl == 2 and n == 4 and kinds == {"s"})
        if not ok:
            errs.append("a beam must join exactly two eighth notes, or all four sixteenth notes (two beams)")
    return ev, errs


def derive_tokens(ev, n0):
    """Events -> token string; checks every token starts where the spacing says and eighths / sixteenths group correctly."""
    errs, toks, pos, i = [], "", 0.0, 0
    total = Fr(0)
    while i < len(ev):
        x, dur, kind = ev[i]
        if abs(x - (n0 + pos)) > 0.02:
            errs.append(f"event at x={x:.2f} but the spacing puts the next token at {n0 + pos:.2f}")
        if kind == "e":
            nxt = ev[i + 1] if i + 1 < len(ev) else None
            if not nxt or nxt[2] != "e" or abs(nxt[0] - x - E_GAP) > 0.02:
                errs.append("eighth notes must come in a beamed pair")
                break
            toks += "e"
            total += Fr(1)
            pos += TOKENS["e"]["tw"]
            i += 2
            continue
        if kind == "s":
            grp = ev[i:i + 4]
            if len(grp) < 4 or any(g[2] != "s" for g in grp) or any(abs(grp[j + 1][0] - grp[j][0] - S_GAP) > 0.02 for j in range(3)):
                errs.append("sixteenth notes must come in a group of four")
                break
            toks += "s"
            total += Fr(1)
            pos += TOKENS["s"]["tw"]
            i += 4
            continue
        toks += kind
        total += dur
        pos += TOKENS[kind]["tw"]
        i += 1
    return toks, total, errs


def fig_decode(inner, n0):
    ev, errs = read_fig(inner)
    toks, total, e2 = derive_tokens(ev, n0)
    return toks, total, errs + e2


def groups(h, cls):
    return [(attrs(m.group(1)), m.group(2)) for m in re.finditer(rf'<g class="sy {cls}"([^>]*)>(.*?)</g>', h, re.S)]


def zone_errors(g, label):
    errs = []
    zx, zy, zw, zh = nums(g["data-zone"])
    x0, y0, x1, y1 = nums(g["data-bb"])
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


def fig_group_errors(g, inner, label, expect_tokens, ts=False, frame=True):
    errs = zone_errors(g, label)
    n0 = float(g["data-n0"])
    if frame:
        want_n0 = N0_TS if ts else N0_PLAIN
    else:
        want_n0 = STAFF_CX - ink_w(expect_tokens) / 2
    if not near(n0, want_n0):
        errs.append(f"{label}: first token starts at {n0}, expected {want_n0}")
    lb = local_bb(inner)
    s = float(g["data-s"])
    tm = re.search(r"translate\(([\d.\-]+) ([\d.\-]+)\)", g["transform"])
    tx2, ty = float(tm.group(1)), float(tm.group(2))
    bb = [tx2 + s * lb[0], ty + s * lb[1], tx2 + s * lb[2], ty + s * lb[3]]
    if any(abs(a - float(c)) > 0.05 for a, c in zip(bb, g["data-bb"].split(","))):
        errs.append(f"{label}: recorded box does not match the drawn elements")
    toks, total, e2 = fig_decode(inner, n0)
    errs += [f"{label}: {e}" for e in e2]
    if toks != expect_tokens:
        errs.append(f"{label}: drawing reads as {toks!r}, expected {expect_tokens!r}")
    want = sum(TOKENS[t]["beats"] for t in expect_tokens)
    if total != want or (frame and total != 4):
        errs.append(f"{label}: drawn durations add to {total}, expected {want}")
    sl, bl, tk = els(inner, "line", "sl"), els(inner, "line", "bl"), els(inner, "rect", "tk")
    if len(sl) != 1 or float(sl[0]["y1"]) != 0 or float(sl[0]["y2"]) != 0:
        errs.append(f"{label}: needs exactly one horizontal staff line")
    if frame:
        if len(bl) != 2 or len(tk) != 1:
            errs.append(f"{label}: needs a start bar line and a final bar line (thin + thick)")
        else:
            xs = sorted(float(b["x1"]) for b in bl)
            end = n0 + sum(TOKENS[t]["tw"] for t in expect_tokens) - 0.4
            if not (xs[0] < n0 and near(xs[1], end, 0.02) and float(tk[0]["x"]) > xs[1]):
                errs.append(f"{label}: bar lines misplaced")
        ts_el = els(inner, "text", "ts")
        if (ts and len(ts_el) != 2) or (not ts and ts_el):
            errs.append(f"{label}: time signature digits wrong")
        if ts:
            cys = []
            for t in ts_el:
                k = float(t["font-size"]) / 4
                x0, y0, x1, y1 = (v * k for v in gbox(int(t["data-cp"], 16))[:4])
                cy = float(t["y"]) - (y0 + y1) / 2
                top_, bot_ = float(t["y"]) - y1, float(t["y"]) - y0
                cys.append(cy)
                if t["data-cp"] != "E084":
                    errs.append(f"{label}: time signature digit is not a 4")
                if not (top_ >= -2 + 0.1 and bot_ <= 2 - 0.1) or (top_ < 0 < bot_) or min(abs(top_), abs(bot_)) < SW:
                    errs.append(f"{label}: time-signature digit touches the staff line or leaves its half")
                if float(t["x"]) + x1 > n0 - 0.2:
                    errs.append(f"{label}: time signature runs into the first note")
            if len(cys) == 2 and not (near(cys[0], -1.0, 0.2) and near(cys[1], 1.0, 0.2)):
                errs.append(f"{label}: time-signature digits not centred in the staff halves")
    else:
        if bl or tk:
            errs.append(f"{label}: a single symbol has no bar lines")
        if not (near(sl[0]["x1"], 0) and near(sl[0]["x2"], STAFF_SYM)):
            errs.append(f"{label}: symbol staff line wrong length")
    return errs


EXPECT_DEF = {  # independent of the stored text: each stored definition must contain its standard meaning
    "pianissimo": r"^very soft", "piano": r"^soft\.", "mezzo piano": r"medium soft", "mezzo forte": r"medium loud", "forte": r"^loud",
    "fortissimo": r"^very loud", "crescendo": r"louder", "decrescendo": r"softer.*diminuendo", "largo": r"very slow", "adagio": r"slow",
    "andante": r"walking", "allegro": r"fast", "presto": r"very fast", "ritardando": r"slow down.*rit\.",
    "repeat sign": r"play that part again", "segno": r"D\.S\.", "coda": r"closing section", "fermata": r"longer than its written value",
    "treble clef": r"G above middle C \(line 2\)", "bass clef": r"F below middle C \(line 4\)",
    "sharp": r"raises.*half step", "flat": r"lowers.*half step", "natural": r"cancels a sharp or flat",
    "quarter note": r"^one beat of sound.*“ta”", "quarter rest": r"^one beat of silence.*“shh”", "half note": r"^two beats of sound.*“ta-a”",
    "half rest": r"^two beats of silence.*“shh-shh”", "two eighth notes": r"two sounds in one beat.*beam.*“ti-ti”",
    "dotted half note": r"^three beats of sound.*dot.*“ta-a-a”", "whole note": r"^four beats of sound.*no stem", "whole rest": r"^four beats of silence.*below the line",
    "four sixteenth notes": r"four quick sounds in one beat.*two beams.*“ti-ka-ti-ka”",
}
DYN_CP = {"pp": "E52B", "p": "E520", "mp": "E52C", "mf": "E52D", "f": "E522", "ff": "E52F"}
STAFF_KEYS = {k for k in SYMKEYS if k not in DYN_CP and k not in ("cresc", "decresc", "segno", "coda")}


def sfig_errors(key):
    """Re-read a drawn symbol from its coordinates and compare it with what it means."""
    f = SFIGS[key]
    h = "".join(f.p)
    errs = []
    sl, heads, stems = els(h, "line", "sl"), els(h, "text", "nh"), els(h, "line", "sm")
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
        want_x = x + HEAD_W - S_STEM_W / 2 if up else x + S_STEM_W / 2
        if not near(st["x1"], want_x):
            errs.append(f"{key}: stem not on the correct side of its head")
        if not near(abs(float(st["y2"]) - float(st["y1"])), STEM_LEN - 0.168):
            errs.append(f"{key}: stem length wrong")
        if (float(st["y2"]) < float(st["y1"])) != up:
            errs.append(f"{key}: stem points the wrong way")
    gl = els(h, "text", "gl")
    steps = [int(x["data-step"]) for x in heads]
    hx = [float(x["x"]) + HEAD_W / 2 for x in heads]
    hy = [float(x["y"]) for x in heads]
    bls = sorted(float(b["x1"]) for b in els(h, "line", "bl"))
    tks = sorted(float(b["x1"]) for b in els(h, "line", "tk"))
    dots = els(h, "circle", "rd")
    if key in DYN_CP:
        if len(gl) != 1 or gl[0]["data-cp"] != DYN_CP[key] or not near(gl[0]["y"], 0):
            errs.append(f"{key}: wrong dynamics glyph")
    elif key in ("cresc", "decresc"):
        hp = els(h, "line", "hp")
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
        elif not (tks[0] < bls[0] < xs[0] <= xs[1] < float(heads[0]["x"]) and float(heads[-1]["x"]) + HEAD_W < xs[2] <= xs[3] < bls[1] < tks[1]):
            errs.append("repeat: dots must face the music, thick bars on the outside")
    elif key in ("segno", "coda"):
        if len(gl) != 1 or gl[0]["data-cp"] != {"segno": "E047", "coda": "E048"}[key]:
            errs.append(f"{key}: wrong glyph")
    elif key == "fermata":
        art = [g for g in gl if g.get("data-art")]
        if len(art) != 1 or art[0]["data-cp"] != "E4C0" or steps != [4]:
            errs.append("fermata: wrong glyph or note")
        else:
            x0, y0, x1, y1, _ = gbox(0xE4C0)
            cx = float(art[0]["x"]) + (x0 + x1) / 2
            cy = float(art[0]["y"]) - (y0 + y1) / 2
            if abs(cx - hx[0]) > 0.02:
                errs.append("fermata: not centred over the note head")
            if not cy < hy[0] or not float(art[0]["y"]) < 0:
                errs.append("fermata: must sit above the staff, over the note head")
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
    return errs


def verify_pool():
    errs = []
    if len({it["name"] for it in ITEMS if it["kind"] != "pat"}) != len([i for i in ITEMS if i["kind"] != "pat"]):
        errs.append("duplicate item names")
    if [len(L_POOL[1]), len(L_POOL[2])] != [29, 41] or N_ITEMS != 70:
        errs.append(f"pool sizes {len(L_POOL[1])}/{len(L_POOL[2])}, expected 29/41 (70 cards)")
    sounds = set()
    pats = [it for it in ITEMS if it["kind"] == "pat"]
    if len({it["pat"] for it in pats}) != len(pats) or len(pats) != 38:
        errs.append("rhythm patterns must be 38 distinct patterns (24 + 14)")
    for it in pats:
        p, i = it["pat"], it["id"]
        if set(p) - set(TOKENS) or "w" in p or "W" in p:
            errs.append(f"pattern {i}: unknown or single-symbol token")
            continue
        if pat_beats(p) != 4:
            errs.append(f"pattern {i} {p!r} adds up to {pat_beats(p)} beats")
        allowed = set("qerhH") if it["level"] == 1 else set("qerhHds")
        if not set(p) <= allowed:
            errs.append(f"pattern {i} {p!r} uses symbols outside its level")
        if it["level"] == 2 and not (set(p) & set("ds")):
            errs.append(f"pattern {i} {p!r}: Level 2 patterns must use a dotted half note or sixteenths")
        rests = [t in "rH" for t in p]
        if any(a and b for a, b in zip(rests, rests[1:])):
            errs.append(f"pattern {i} {p!r}: two rests in a row")
        if sum(TOKENS[t]["beats"] for t in p if t in "rH") > 2:
            errs.append(f"pattern {i} {p!r}: more than two beats of rest")
        b, heard = Fr(0), []
        for t in p:
            if t in "qehds":
                heard.append((b, TOKENS[t]["beats"], t))
            b += TOKENS[t]["beats"]
        if tuple(heard) in sounds:
            errs.append(f"pattern {i} {p!r} sounds the same as an earlier pattern")
        sounds.add(tuple(heard))
    l1u = set("".join(it["pat"] for it in pats if it["level"] == 1))
    l2u = set("".join(it["pat"] for it in pats if it["level"] == 2))
    if l1u != set("qerhH"):
        errs.append(f"Level 1 patterns use {sorted(l1u)}, expected q e r h H")
    if not {"d", "s"} <= l2u:
        errs.append("Level 2 patterns must use dotted half notes and sixteenth notes")
    exp = {"q": ("ta", 1), "e": ("ti-ti", 1), "r": ("shh", 1), "h": ("ta-a", 2), "H": ("shh-shh", 2), "d": ("ta-a-a", 3), "w": ("ta-a-a-a", 4),
           "W": ("shh-shh-shh-shh", 4), "s": ("ti-ka-ti-ka", 1)}
    for t, (s, bt) in exp.items():
        if TOKENS[t]["say"] != s or TOKENS[t]["beats"] != bt:
            errs.append(f"token {t}: syllable or beats wrong")
    nm = {"q": "quarter note", "e": "two eighth notes", "r": "quarter rest", "h": "half note", "H": "half rest", "d": "dotted half note", "w": "whole note",
          "W": "whole rest", "s": "four sixteenth notes"}
    if any(TOKENS[t]["name"] != n for t, n in nm.items()):
        errs.append("a token name is wrong")
    if [BY_ID[i]["tok"] for i in IDS if BY_ID[i]["kind"] == "nsym" and BY_ID[i]["level"] == 1] != list("qrhHe") \
            or [BY_ID[i]["tok"] for i in IDS if BY_ID[i]["kind"] == "nsym" and BY_ID[i]["level"] == 2] != list("dwWs"):
        errs.append("named note and rest symbols are not the expected set")
    for it in ITEMS:
        if it["kind"] == "pat":
            continue
        pat = EXPECT_DEF.get(it["name"])
        if not pat or not re.search(pat, it["defn"], re.I):
            errs.append(f"definition of {it['name']} lacks its standard meaning: {it['defn']}")
    for it in ITEMS:
        if it["kind"] == "nsym" and it["tok"] not in "wW" and TOKENS[it["tok"]]["say"] not in it["defn"]:
            errs.append(f"definition of {it['name']} does not carry its syllable")
    sdyn = [it["key"] for it in ITEMS if it["kind"] == "sym" and it["group"] == "Dynamics"][:6]
    if sdyn != ["pp", "p", "mp", "mf", "f", "ff"] or [it["name"] for it in ITEMS if it["kind"] == "sym"][:6] != ["pianissimo", "piano", "mezzo piano", "mezzo forte", "forte", "fortissimo"]:
        errs.append("dynamics are not listed pp to ff")
    if [it["name"] for it in ITEMS if it["kind"] == "word"] != ["largo", "adagio", "andante", "allegro", "presto", "ritardando"]:
        errs.append("tempo words are not listed slow to fast, then ritardando")
    wd = {k: gbox(CP[k])[2] - gbox(CP[k])[0] for k in DYN_CP}
    if not (wd["pp"] > wd["p"] and wd["ff"] > wd["f"] and wd["mp"] > wd["p"] and wd["mf"] > wd["f"]):
        errs.append("dynamics glyph widths look wrong (check code points)")
    if not (gbox(CP["wrest"])[3] <= 0.05 and gbox(CP["wrest"])[1] < -0.4):
        errs.append("whole rest glyph does not hang below its origin line")
    if not (gbox(CP["hrest"])[1] >= -0.02 and gbox(CP["hrest"])[3] > 0.4):
        errs.append("half rest glyph does not sit on its origin line")
    for k in SYMKEYS:
        errs += sfig_errors(k)
    g = heart_geom(0, 0, 10)
    if abs(g["bb"][0] + 12.071) > 0.01 or abs(g["bb"][3] - 10) > 0.01:
        errs.append("heart geometry changed")
    if len(HEART_CELLS) != 16 or (2, 2) not in HEART_CELLS or any((r, 4 - c) not in HEART_CELLS for r, c in HEART_CELLS):
        errs.append("heart-shape variation must be 16 squares, symmetric, including the centre")
    return errs


def board_square_errors(b, chunk, i):
    errs = []
    cid = b["cells"][i]
    cx, cy, cw, ch = nums(attrs(re.search(r'data-cell="[^"]*"', chunk).group(0))["data-cell"])
    lab = f"board {b['n']} square {i + 1}"
    if cid is None:
        hts = els(chunk, "path", "ht free")
        fr = [attrs(t) for t in re.findall(r'<text class="fr"([^>]*)>', chunk)]
        if len(hts) != 1 or len(fr) != 1 or fr[0]["data-s"] != "FREE":
            errs.append(f"{lab}: the free square needs one heart and the word FREE")
        else:
            hb = nums(hts[0]["data-bb"])
            if not inside(hb, (cx, cy, cw, ch), 6.0) or not inside(nums(fr[0]["data-bb"]), (cx, cy, cw, ch), 4.0):
                errs.append(f"{lab}: heart or FREE too close to the square's edge")
            if nums(fr[0]["data-bb"])[1] < hb[3] + 2:
                errs.append(f"{lab}: FREE touches the heart")
            if abs((hb[0] + hb[2]) / 2 - (cx + cw / 2)) > 0.6:
                errs.append(f"{lab}: heart not centred")
        if i != FREE_AT:
            errs.append(f"{lab}: free square is not the centre")
        return errs
    it = BY_ID[cid]
    gs = re.findall(r'<g class="sy ([a-z ]+)"([^>]*)>(.*?)</g>', chunk, re.S)
    caps = [attrs(t) for t in re.findall(r'<text class="qcap"([^>]*)>', chunk)]
    if len(gs) != 1:
        return [f"{lab}: needs exactly one drawing"]
    cls, ga, inner = gs[0]
    g = attrs(ga)
    if it["kind"] == "pat":
        errs += fig_group_errors(g, inner, lab, it["pat"])
        if caps:
            errs.append(f"{lab}: a rhythm square has no caption")
        if int(g["data-pid"]) != cid:
            errs.append(f"{lab}: wrong pattern id")
        x0, y0, x1, y1 = nums(g["data-bb"])
        if min(x0 - cx, y0 - cy, cx + cw - x1, cy + ch - y1) < max(float(g["data-sw"]), 4.0):
            errs.append(f"{lab}: notation too close to its square's edge")
    elif it["kind"] == "nsym":
        errs += fig_group_errors(g, inner, lab, it["tok"], frame=False)
        if len(caps) < 1 or " ".join(c["data-s"] for c in caps) != it["name"].upper():
            errs.append(f"{lab}: caption is not {it['name']}")
    elif it["kind"] == "sym":
        if g["data-key"] != it["key"] or g["data-id"] != str(cid) or "sym" not in cls:
            errs.append(f"{lab}: drawn symbol is not {it['name']}")
        if not inside(nums(g["data-bb"]), tuple(nums(g["data-zone"])), max(float(g["data-sw"]), 1.0)):
            errs.append(f"{lab}: symbol not inside its box with padding")
        if len(caps) < 1 or " ".join(c["data-s"] for c in caps) != it["name"].upper():
            errs.append(f"{lab}: caption is not {it['name']}")
    else:
        txs = [unescape(attrs(t)["data-s"]) for t in re.findall(r'<text class="tx"([^>]*)>', inner)]
        want = [it["name"][0].upper() + it["name"][1:]] + ([it["abbr"]] if it["abbr"] else [])
        if txs != want or caps:
            errs.append(f"{lab}: word square does not read {it['name']}")
        if not inside(nums(g["data-bb"]), (cx, cy, cw, ch), 4.0):
            errs.append(f"{lab}: word too close to its square's edge")
    for c in caps:
        if not inside(nums(c["data-bb"]), (cx, cy, cw, ch), 3.5):
            errs.append(f"{lab}: caption not inside its square with padding")
    if caps and it["kind"] in ("nsym", "sym"):
        gb = nums(g["data-bb"])
        if min(nums(c["data-bb"])[1] for c in caps) < gb[3] + 2:
            errs.append(f"{lab}: caption touches the picture")
    return errs


def verify_pages():
    errs = []
    for b in BOARDS:
        h = board_page(b, 0)
        chunks = h.split('<g class="bsq" data-id="')[1:]
        if len(chunks) != 25:
            errs.append(f"board {b['n']}: {len(chunks)} squares drawn")
            continue
        for i, ch in enumerate(chunks):
            idv = ch.split('"')[0]
            cid = b["cells"][i]
            if idv != ("free" if cid is None else str(cid)):
                errs.append(f"board {b['n']} square {i + 1}: wrong item")
            errs += board_square_errors(b, '<g class="bsq" data-id="' + ch, i)
        if f'LEVEL {b["level"]}' not in h:
            errs.append(f"board {b['n']}: level tag missing")
    seen = []
    for k in range(N_CALL_PAGES):
        h = calls_page(k, 0)
        cards = [int(c) for c in re.findall(r'<rect [^>]*data-card="(\d+)"', h)]
        if cards != IDS[k * CALLS_PER_PAGE:(k + 1) * CALLS_PER_PAGE]:
            errs.append(f"calls page {k}: cards {cards}")
        seen += cards
    if seen != IDS:
        errs.append("calling cards are not exactly every item once, in order")
    for it in ITEMS:
        h = calling_card(it, 0, 0)
        cid = it["id"]
        cell = (7, 7, CALL_W - 14, CALL_H - 14)
        hts = els(h, "path", "ht card")
        if len(hts) != 1:
            errs.append(f"card {cid}: needs one small heart")
        for ht in hts:
            if not inside(nums(ht["data-bb"]), cell, 4.0):
                errs.append(f"card {cid}: heart too close to the card edge")
        if f"LEVEL {it['level']}" not in h.upper():
            errs.append(f"card {cid}: level label missing")
        if it["kind"] == "pat":
            gs = groups(h, "pattern card")
            if len(gs) != 1:
                errs.append(f"card {cid}: needs one pattern drawing")
                continue
            g, inner = gs[0]
            errs += fig_group_errors(g, inner, f"card {cid}", it["pat"], ts=True)
            if not inside(nums(g["data-bb"]), cell, 4.0):
                errs.append(f"card {cid}: notation too close to the card edge")
            toks = fig_decode(inner, float(g["data-n0"]))[0]
            sy = re.findall(r'<text class="syl" data-id="(\d+)" data-s="([^"]*)" data-bb="([^"]+)" data-cell="([^"]+)"[^>]*x="([\d.\-]+)"[^>]*data-x0="([\d.\-]+)"', h)
            want = [TOKENS[t]["say"] for t in toks]
            if [s[1] for s in sy] != want:
                errs.append(f"card {cid}: syllables {[s[1] for s in sy]} do not match the drawn rhythm {want}")
            s_, tx = float(g["data-s"]), float(g["data-tx"])
            pos = 0.0
            for (sid, s, bb, cl, x, x0), t in zip(sy, toks):
                if abs(float(x0) - (float(g["data-n0"]) + pos)) > 0.02:
                    errs.append(f"card {cid}: syllable {s!r} not under its token")
                pos += TOKENS[t]["tw"]
                b0, c0 = nums(bb), nums(cl)
                if not inside(b0, tuple(c0), 4.0):
                    errs.append(f"card {cid}: syllable {s!r} too close to the card edge")
                nx0 = tx + s_ * float(x0)
                if not (nx0 - 2 <= float(x) <= nx0 + s_ * TOKENS[t]["tw"]):
                    errs.append(f"card {cid}: syllable {s!r} not under its note")
            boxes = [nums(bb) for _, _, bb, _, _, _ in sy]
            for p1, p2 in zip(boxes, boxes[1:]):
                if p2[0] - p1[2] < 3:
                    errs.append(f"card {cid}: two syllables are less than 3pt apart")
            gbb = nums(g["data-bb"])
            if boxes and min(b_[1] for b_ in boxes) < gbb[3] + 4:
                errs.append(f"card {cid}: syllables touch the notation")
            if "CLAP AND SAY" not in h:
                errs.append(f"card {cid}: missing the clap-and-say label")
        else:
            dl = [unescape(attrs(t)["data-s"]) for t in re.findall(r'<text class="dl"([^>]*)>', h)]
            cn = [unescape(attrs(t)["data-s"]) for t in re.findall(r'<text class="cn"([^>]*)>', h)]
            sy = re.findall(r'<g class="sy ([a-z ]+)"([^>]*)>(.*?)</g>', h, re.S)
            if " ".join(dl) != it["defn"]:
                errs.append(f"card {cid}: definition text differs from the item's definition")
            if cn != [it["name"].upper()]:
                errs.append(f"card {cid}: answer name differs")
            if len(sy) != 1:
                errs.append(f"card {cid}: needs one answer picture")
            else:
                cls, ga, inner = sy[0]
                g = attrs(ga)
                if it["kind"] == "nsym":
                    errs += fig_group_errors(g, inner, f"card {cid}", it["tok"], frame=False)
                elif it["kind"] == "sym":
                    if g["data-key"] != it["key"] or g["data-id"] != str(cid) or not inside(nums(g["data-bb"]), tuple(nums(g["data-zone"])), max(float(g["data-sw"]), 1.0)):
                        errs.append(f"card {cid}: answer picture is not {it['name']}")
                else:
                    if g["data-key"] != "word" or not inside(nums(g["data-bb"]), tuple(nums(g["data-zone"])), 1.0):
                        errs.append(f"card {cid}: answer word is wrong")
            for t in re.findall(r'<text class="dl"([^>]*)>', h):
                if nums(attrs(t)["data-bb"])[2] > 154:
                    errs.append(f"card {cid}: definition runs into the answer column")
            if len(dl) > 6:
                errs.append(f"card {cid}: definition has too many lines")
            for t in re.findall(r'<text class="(?:dl|cn)"([^>]*)>', h):
                a = attrs(t)
                if not inside(nums(a["data-bb"]), tuple(nums(a["data-cell"])), 4.0):
                    errs.append(f"card {cid}: text '{a['data-s']}' too close to the card edge")
    seen_list = []
    for k in range(N_LIST_PAGES):
        h = list_page(k, 0)
        rows = re.split(r'<g class="lrow" data-id="', h)[1:]
        for row in rows:
            cid = int(row.split('"')[0])
            it = BY_ID[cid]
            seen_list.append(cid)
            if it["kind"] == "pat":
                gs = groups(row, "pattern lst")
                if len(gs) != 1:
                    errs.append(f"list row {cid}: needs one drawing")
                    continue
                g, inner = gs[0]
                errs += fig_group_errors(g, inner, f"list row {cid}", it["pat"])
                toks = fig_decode(inner, float(g["data-n0"]))[0]
                says = re.search(r'class="lsay" data-id="\d+" data-s="([^"]*)"', row)
                cnt = re.search(r'class="lct" data-id="\d+" data-s="([^"]*)"', row)
                if not says or not cnt or unescape(says.group(1)) != pat_says(toks) or unescape(cnt.group(1)) != pat_count(toks):
                    errs.append(f"list row {cid}: says/counts do not match the drawing {toks!r}")
                for bb, cl in re.findall(r'class="(?:lsay|lwd|lct)"[^>]*data-bb="([^"]+)" data-cell="([^"]+)"', row):
                    if not inside(nums(bb), tuple(nums(cl)), 1.0):
                        errs.append(f"list row {cid}: text outside its row")
                if nums(re.search(r'class="lsay"[^>]*data-bb="([^"]+)"', row).group(1))[2] > nums(re.search(r'class="lct"[^>]*data-bb="([^"]+)"', row).group(1))[0] - 6:
                    errs.append(f"list row {cid}: syllables run into the count column")
            else:
                body = row.split(f'<g class="dfn" data-id="{cid}">')[1].split("</g>")[0]
                txt = " ".join(unescape(attrs(t)["data-s"]) for t in re.findall(r'<text class="dl"([^>]*)>', body))
                if txt != it["defn"]:
                    errs.append(f"list row {cid}: definition differs")
                sy = re.findall(r'<g class="sy ([a-z ]+)"([^>]*)>(.*?)</g>', row, re.S)
                if len(sy) != 1:
                    errs.append(f"list row {cid}: needs one picture")
                else:
                    cls, ga, inner = sy[0]
                    g = attrs(ga)
                    if it["kind"] == "nsym":
                        errs += fig_group_errors(g, inner, f"list row {cid}", it["tok"], frame=False)
                    elif g["data-key"] != (it["key"] or "word") or not inside(nums(g["data-bb"]), tuple(nums(g["data-zone"])), 1.0):
                        errs.append(f"list row {cid}: picture is not {it['name']}")
                for t in re.findall(r'<text class="(?:ln2|lc|dl)"([^>]*)>', row):
                    a = attrs(t)
                    if not inside(nums(a["data-bb"]), tuple(nums(a["data-cell"])), 1.0):
                        errs.append(f"list row {cid}: text '{a['data-s']}' outside its row")
                    if nums(a["data-bb"])[2] > 535:
                        errs.append(f"list row {cid}: text runs off the page width")
    if seen_list != IDS:
        errs.append("calling list does not hold every item once, in order")
    for lv in (1, 2):
        h = verify_page(lv, 0)
        use = appearances(BOARDS, lv)
        rows = re.findall(r"<tr><td>(\d+)</td><td><b>([^<]*)</b></td><td>([^<]*)</td><td[^>]*>(\d+)</td></tr>", h)
        if [int(r[0]) for r in rows] != L_POOL[lv]:
            errs.append(f"verification level {lv}: wrong rows")
        for rid, nm, typ, n in rows:
            it = BY_ID[int(rid)]
            want = pat_says(it["pat"]) if it["kind"] == "pat" else it["name"]
            if unescape(nm) != want or int(n) != use[int(rid)] or int(n) != sum(int(rid) in bb["cells"] for bb in BOARDS):
                errs.append(f"verification row {rid} does not match the boards")
    h = key_page(0)
    syms = groups(h, "symbol")
    if [g["data-pid"] for g, _ in syms] != list("qerhHdswW"):
        errs.append("key page: nine symbols missing")
    for g, inner in syms:
        errs += fig_group_errors(g, inner, f"key symbol {g['data-pid']}", g["data-pid"], frame=False)
    for g, inner in groups(h, "pattern card"):
        errs += fig_group_errors(g, inner, f"key example {g['data-pid']}", BY_ID[int(g["data-pid"])]["pat"], ts=True)
    h = blank_page(0)
    if len(els(h, "path", "ht free")) != 1 or "FREE" not in h:
        errs.append("blank board: needs the heart FREE space")
    errs += hero_errors()
    return errs


def hero_errors():
    errs = []
    h = hero_svg("100%")
    boxes = []
    for ht in els(h, "path", "ht big"):
        bb = nums(ht["data-bb"])
        boxes.append(bb)
        if not (6 <= bb[0] and bb[2] <= HERO_W - 6 and 6 <= bb[1] and bb[3] <= HERO_H - 6):
            errs.append("cover art: a heart is too close to the edge of the hero")
        if not (bb[2] <= 116 or bb[0] >= 536):
            errs.append("cover art: a side heart runs into the board")
    for i, a in enumerate(boxes):
        for b in boxes[i + 1:]:
            if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]:
                errs.append("cover art: two hearts overlap")
    k = HERO_BOARD["k"]
    c = CELL * k
    marks = els(h, "path", "ht mark")
    if len(marks) != 4:
        errs.append("cover art: four heart markers expected")
    for m in marks:
        bb = nums(m["data-bb"])
        ok = False
        for i in (0, 6, 18, 24):
            r, cc = divmod(i, SIZE)
            if inside(bb, (cc * c, r * c, c, c), 2.0):
                ok = True
        if not ok:
            errs.append("cover art: a heart marker is not inside its board square")
    w = SIZE * c
    ang = math.radians(3)
    half = (w + 20) / 2
    ex = half * math.cos(ang) + half * math.sin(ang)
    ey = half * math.sin(ang) + half * math.cos(ang)
    cx, cy = HERO_BOARD["x"] + w / 2, HERO_BOARD["y"] + w / 2
    if cx - ex < 100 or cx + ex > HERO_W - 100 or cy - ey < 4 or cy + ey > HERO_H - 4:
        errs.append("cover art: the tilted board does not fit inside the hero")
    return errs


def verify_boards_text():
    errs = board_errors(BOARDS)
    if SIM[1]["earliest"] < 4 or SIM[2]["earliest"] < 4:
        errs.append("simulation: a bingo needs at least 4 calls")
    for b in BOARDS:
        if sorted(i for i in b["cells"] if i is not None) != sorted(b["bank"]):
            errs.append(f"board {b['n']}: bank does not match cells")
        if b["level"] != (1 if b["n"] <= 15 else 2):
            errs.append(f"board {b['n']}: wrong level")
    return errs


def verify_data():
    return verify_pool() + verify_boards_text() + verify_pages()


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


BANNED = ("handmade", "hand-made", "hand-checked", "checked by hand", "classroom-tested", "classroom tested", "ai-generated", "ai art", "created with the help",
          "artificial intelligence", "chatgpt", "midjourney", "christmas", "hanukkah", "santa", "snow")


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
    rg = ranges()
    for i, t in enumerate(txt):
        if i > 0 and "Brian Lotze · Hudson Beat" not in t:
            errs.append(f"page {i + 1}: footer missing")
    for n in range(1, N_BOARDS + 1):
        t = txt[ix[("board", n)] - 1]
        if f"Board {n} of {N_BOARDS}" not in t or f"LEVEL {BOARDS[n - 1]['level']}" not in t.upper():
            errs.append(f"board {n}: page {ix[('board', n)]} lacks its label")
    found = {int(m) for k in range(N_CALL_PAGES) for m in re.findall(r"#(\d+)", txt[ix[("calls", k)] - 1])}
    if not set(IDS) <= found:
        errs.append(f"calling-card pages missing #{sorted(set(IDS) - found)}")
    foundl = {int(m) for k in range(N_LIST_PAGES) for m in re.findall(r"#(\d+)", txt[ix[("list", k)] - 1])}
    if not set(IDS) <= foundl:
        errs.append(f"calling-list pages missing #{sorted(set(IDS) - foundl)}")
    where = {}
    for i, t in enumerate(txt, 1):
        if i == 1:
            continue
        for key, needle in (("teacher", "Teacher Notes"), ("howto", "How to Play"), ("key", "Clap-and-Say Key"), ("terms", "Terms of Use")):
            if needle.upper() in t[:240].upper():
                where.setdefault(key, i)
    for key in ("teacher", "howto", "key", "terms"):
        if where.get(key) != ix[key]:
            errs.append(f"page reference for {key}: plan says {ix[key]}, the PDF has it on {where.get(key)}")
    tn = txt[ix["teacher"] - 1]
    for need in (rg["boards"], rg["calls"], rg["list"], rg["verify"], str(rg["key"]), f"{rg['total']} pages", f"{N_BOARDS} boards", f"{N_ITEMS} calling cards", "2 levels"):
        if str(need).lower() not in tn.lower():
            errs.append(f"teacher notes: '{need}' not found")
    how = txt[ix["howto"] - 1]
    for need in (f"median of {SIM[1]['median']} calls", f"{SIM[2]['median']} calls", "same card, they all win", "tie-breaker", "Heart shape"):
        if need not in how:
            errs.append(f"how to play: '{need}' not found")
    cover = txt[0].upper().replace("’", "'")
    for need in ("VALENTINE'S DAY", "MUSIC BINGO", f"{N_BOARDS} BOARDS", "2 LEVELS", f"{N_ITEMS} CALLING CARDS", f"{rg['total']} PAGES", "GRADES 2–5"):
        if need not in cover:
            errs.append(f"cover page text lacks '{need}'")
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
    tagopts = set(json.load(open(os.path.join(TPT, "TAG-OPTIONS.json")))["options"])
    if not set(tj["tags"]) <= tagopts or "Valentine's Day" not in tj["tags"]:
        errs.append("a tag is not in TAG-OPTIONS.json, or the Valentine's Day tag is missing")
    subopts = json.load(open(os.path.join(TPT, "SUBJECT-OPTIONS.json")))
    subopts = subopts if isinstance(subopts, list) else subopts.get("options", [])
    if not set(tj["subjects"]) <= set(subopts):
        errs.append("a subject is not in SUBJECT-OPTIONS.json")
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    else:
        title = m.group(1).strip()
        if len(title) > 80:
            errs.append(f"UPLOAD.md: title is {len(title)} chars (max 80)")
        if not title.startswith("Valentine's Day Music Bingo"):
            errs.append("UPLOAD.md: title must start with Valentine's Day Music Bingo")
        if title != LISTING_TITLE:
            errs.append("UPLOAD.md: title differs from LISTING_TITLE")
    m2 = re.search(r"^## 2\. Description\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m2:
        errs.append("UPLOAD.md: description block missing")
    else:
        d = m2.group(1)
        if f"({rg['total']} pages" not in d:
            errs.append("UPLOAD.md: description page count does not match the PDF")
        inc = d.split("WHAT'S INCLUDED")[1].split("TWO LEVELS")[0]
        tot = sum(int(x) for x in re.findall(r"\((\d+) pages?\)", inc))
        if tot != rg["total"]:
            errs.append(f"UPLOAD.md: included page counts add to {tot}, PDF has {rg['total']}")
        if "Please leave a rating" not in d or "Follow the Hudson Beat store" not in d:
            errs.append("UPLOAD.md: standard closing lines missing")
        if "?" not in d.split("\n")[0]:
            errs.append("UPLOAD.md: description should open with the teacher's problem")
        for need in (f"{N_BOARDS} different boards", f"{N_ITEMS} calling cards", "two levels", "Grades 2-5"):
            if need not in d:
                errs.append(f"UPLOAD.md: description lacks '{need}'")
    for need in (f"${PRICE}", f"{len(rd.pages)} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    if "please rate" not in txt[ix["terms"] - 1].lower():
        errs.append("terms page lacks the thank-you / please-rate wording")
    hay = " ".join(txt).lower() + " " + up.lower()
    for word in BANNED:
        if word in hay:
            errs.append(f"text mentions '{word}'")
    if "valentine" not in " ".join(txt).lower():
        errs.append("resource text never says Valentine")
    for f in ("release", "uploaded", "QA.md"):
        if os.path.exists(os.path.join(HERE, f)):
            errs.append(f"{f} exists: not written by the builder")
    return errs


def check():
    errs = verify_data() + verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:60]))
        sys.exit(1)
    u1, u2 = appearances(BOARDS, 1), appearances(BOARDS, 2)
    print(f"CHECK OK: {N_ITEMS} items ({len(L_POOL[1])} Level 1, {len(L_POOL[2])} Level 2), 38 rhythm patterns each re-read from their drawn heads, stems, beams, dots and rests "
          f"(durations add to 4 beats, syllables match), 9 single note/rest symbols and 17 music symbols decoded; {N_BOARDS} boards of 24 items plus a centred heart FREE space: "
          f"all layouts and item sets different, no shared winning line, every square has a calling card, Level 1 items on {min(u1.values())}-{max(u1.values())} boards, "
          f"Level 2 items on {min(u2.values())}-{max(u2.values())}; every board square, card, list row, verification row and key symbol decoded and matched; every drawing inside its box "
          f"with padding >= its stroke width; simulated first bingo median {SIM[1]['median']} (L1) and {SIM[2]['median']} (L2) calls; "
          f"PDF {len(plan())} Letter pages (footer gap >= 8px, no blank band > 12%), preview {len(PREVIEW_PICKS)} watermarked pages, fonts embedded; "
          f"images 2000x2000; tpt.json and UPLOAD.md ok.")


if __name__ == "__main__":
    if "--find-seed" in sys.argv:
        print(find_seed())
    elif "--check" in sys.argv:
        check()
    else:
        build()
