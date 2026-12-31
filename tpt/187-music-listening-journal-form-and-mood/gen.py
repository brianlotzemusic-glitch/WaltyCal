#!/usr/bin/env python3
"""Music Listening Journal, Form and Mood (TpT 187): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   re-read the rendered HTML and verify the counts, labels, page references, layout and images

20 pages for ANY recording the teacher chooses: a cover, a teacher page with a "choose a recording" guide, a journal title page, a vocabulary page,
12 response pages (form: AB/ABA map, rondo map, theme and variations, form timeline; tempo: word bank, tempo graph; dynamics: graph, dynamics
detective; mood: word bank with evidence, mood over time; plus a listening snapshot and a put-it-together page), a sharing page, a self-reflection
page, a rubric and the terms. No recording, audio or answer key ships. Everything is drawn in code; dynamics and hairpins are Bravura glyphs.

`--check` does not trust the data: it parses every rendered page, counts the form-map boxes, graph rows and columns, word-bank words and table
rows that the listing claims, checks the tempo and dynamics terms and glyphs against their meanings, checks that every example form map is
internally consistent, checks every page reference, checks that no drawn text comes closer than GAP to a line, box or other text, and that the
rasters are not stale.
"""
import json
import os
import re
import subprocess
import sys
from collections import Counter
from html import escape, unescape

from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "music-listening-journal-form-and-mood"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#C2188A"   # magenta: not used by covers 174-186 (rose, yellow, slate, sand, red, tangerine, purple, wine, green, navy, lime, teal, cocoa) or 071/132
LIGHT = "#F6B8E2"    # light tint of the accent
TINT = "#FBE0F1"     # very light tint for filled boxes
TITLE = "Music Listening Journal"
SUBT = "Form and Mood"
LISTING_TITLE = "Music Listening Journal Form and Mood | 12 Response Pages | Any Recording Gr 4-8"
PRICE = "4.00"
GRADES_TXT = "4\u20138"
EN = "\u2013"
TAGS = ["Worksheets", "Graphic Organizers", "Printables", "Activities", "Rubrics", "Handouts"]
SUBJECTS = ["Music", "Speaking & Listening"]
GRADES = ["4th-grade", "5th-grade", "7th-grade", "8th-grade"]

GAP = 2.8            # pt: 8 px at 250 dpi is 2.3 pt; minimum clear space between text/glyphs and any line or box
W = 540.0            # width of the drawing area of a page in pt

# ------------------------------------------------------------------ page plan
NR = 12
P_COVER, P_TEACH, P_TITLE, P_VOCAB = 1, 2, 3, 4
P_R0 = 5
P_SHARE, P_REFLECT, P_RUBRIC, P_TERMS = 17, 18, 19, 20
TOTAL_PAGES = 20


def p_r(n):
    return P_R0 + n - 1


# ------------------------------------------------------------------ the subject matter (all terms checked by --check)
TEMPO = [("Largo", "very slow and broad"), ("Adagio", "slow"), ("Andante", "a walking pace"), ("Moderato", "a moderate speed"),
         ("Allegro", "fast and lively"), ("Presto", "very fast")]                     # slowest to fastest
TEMPO_CHANGE = [("Accelerando", "gradually faster"), ("Ritardando", "gradually slower (rit.)"), ("A tempo", "back to the earlier tempo")]
# dynamics, quietest to loudest: (mark, SMuFL code point, Italian name, meaning)
DYN = [("pp", 0xE52B, "pianissimo", "very quiet"), ("p", 0xE520, "piano", "quiet"), ("mp", 0xE52C, "mezzo piano", "medium quiet"),
       ("mf", 0xE52D, "mezzo forte", "medium loud"), ("f", 0xE522, "forte", "loud"), ("ff", 0xE52F, "fortissimo", "very loud")]
HAIR_CRESC, HAIR_DECR = 0xE53E, 0xE53F
MOODS = ["joyful", "calm", "peaceful", "excited", "playful", "energetic", "mysterious", "suspenseful", "sad", "lonely", "angry", "tense",
         "proud", "majestic", "gentle", "dreamy", "hopeful", "serious", "graceful", "stormy", "bold", "silly", "tender", "restless"]
FORM_PATTERNS = {"AB": "AB", "ABA": "ABA", "Rondo": "ABACA", "Rondo long": "ABACABA"}
NCOLS = 12           # time columns in both graphs


def valid_form(seq):
    """A form string is consistent when it starts with A and every new letter is the next unused letter."""
    seen = []
    for ch in seq:
        if ch not in seen:
            if ch != chr(ord("A") + len(seen)):
                return False
            seen.append(ch)
    return bool(seq) and seq[0] == "A"


def verify_data():
    errs = []
    if [t[0] for t in TEMPO] != ["Largo", "Adagio", "Andante", "Moderato", "Allegro", "Presto"]:
        errs.append("tempo words are not in order slowest to fastest")
    if [d[0] for d in DYN] != ["pp", "p", "mp", "mf", "f", "ff"]:
        errs.append("dynamics not in order")
    for mk, cp, name, mean in DYN:
        if {"pp": ("pianissimo", "very quiet"), "p": ("piano", "quiet"), "mp": ("mezzo piano", "medium quiet"), "mf": ("mezzo forte", "medium loud"),
            "f": ("forte", "loud"), "ff": ("fortissimo", "very loud")}[mk] != (name, mean):
            errs.append(f"dynamic {mk} wrong")
    for name, seq in FORM_PATTERNS.items():
        if not valid_form(seq):
            errs.append(f"form pattern {name} {seq} inconsistent")
    if FORM_PATTERNS["AB"] != "AB" or FORM_PATTERNS["ABA"] != "ABA" or FORM_PATTERNS["Rondo"].count("A") != 3 or FORM_PATTERNS["Rondo long"].count("A") != 4:
        errs.append("form pattern content")
    for seq in (FORM_PATTERNS["Rondo"], FORM_PATTERNS["Rondo long"]):
        if any(c != "A" for c in seq[0::2]):
            errs.append("rondo: A must return after every other section")
    if len(MOODS) != 24 or len(set(MOODS)) != 24:
        errs.append("mood bank is not 24 distinct words")
    return errs


# ------------------------------------------------------------------ font metrics for the text-clearance check
def _load(fontfile):
    f = TTFont(os.path.join(FONTS, fontfile))
    return f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm


FONT_FILES = {"os7": "oswald-latin-700-normal.woff2", "os5": "oswald-latin-500-normal.woff2", "os3": "oswald-latin-300-normal.woff2",
              "ss4": "source-sans-3-latin-400-normal.woff2", "ss6": "source-sans-3-latin-600-normal.woff2", "ss7": "source-sans-3-latin-700-normal.woff2",
              "ssi": "source-sans-3-latin-400-italic.woff2"}
FONT_CSS = {"os7": ("Oswald", 700, "normal"), "os5": ("Oswald", 500, "normal"), "os3": ("Oswald", 300, "normal"),
            "ss4": ("Source Sans 3", 400, "normal"), "ss6": ("Source Sans 3", 600, "normal"), "ss7": ("Source Sans 3", 700, "normal"),
            "ssi": ("Source Sans 3", 400, "italic")}
_FM = {k: _load(v) for k, v in FONT_FILES.items()}


def tw(s, font, size):
    cm, hm, upm = _FM[font]
    tot = 0.0
    for ch in s:
        gn = cm.get(ord(ch))
        tot += hm[gn][0] / upm if gn else 0.5
    return tot * size * 1.03


_BRAV = TTFont(os.path.join(FONTS, "bravura.woff2"))
_CMAP, _GS, _UPM = _BRAV.getBestCmap(), _BRAV.getGlyphSet(), _BRAV["head"].unitsPerEm
_BOUNDS = {}


def glyph_bounds(cp):
    if cp not in _BOUNDS:
        bp = BoundsPen(_GS)
        _GS[_CMAP[cp]].draw(bp)
        _BOUNDS[cp] = bp.bounds
    return _BOUNDS[cp]


def ink(cp, size):
    """Ink box of a Bravura glyph with its origin at (0,0): (x0,y0,x1,y1) in svg coordinates (y down)."""
    x0, y0, x1, y1 = glyph_bounds(cp)
    k = size / _UPM
    return (x0 * k, -y1 * k, x1 * k, -y0 * k)


GEO_ERRS = []


def bgap(a, b):
    dx = max(b[0] - a[2], a[0] - b[2], 0)
    dy = max(b[1] - a[3], a[1] - b[3], 0)
    return (dx * dx + dy * dy) ** 0.5


def inside(a, b):
    return a[0] >= b[0] and a[1] >= b[1] and a[2] <= b[2] and a[3] <= b[3]


class Svg:
    """Tiny SVG builder that records ink boxes of text/glyphs and the strokes of lines/boxes, so geometry can be checked."""

    def __init__(self, w, h, name, cls="gr", unit="pt"):
        self.w, self.h, self.name, self.cls, self.unit = w, h, name, cls, unit
        self.out, self.items = [], []

    def _rec(self, kind, bb, label=""):
        self.items.append((kind, bb, label))

    def raw(self, s):
        self.out.append(s)

    def line(self, x1, y1, x2, y2, sw=1.0, stroke="#000", dash=None, chk=True):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.out.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{stroke}" stroke-width="{sw}"{d} stroke-linecap="round"/>')
        if chk:
            self._rec("line", (min(x1, x2) - sw / 2, min(y1, y2) - sw / 2, max(x1, x2) + sw / 2, max(y1, y2) + sw / 2), f"line@{x1:.0f},{y1:.0f}")

    def rect(self, x, y, w, h, r=0.0, sw=1.0, fill="none", stroke="#000", chk=True, extra=""):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke != "none" else ""
        self.out.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r}" fill="{fill}"{st}{extra}/>')
        if chk:
            self._rec("rect", (x - sw / 2, y - sw / 2, x + w + sw / 2, y + h + sw / 2), f"rect@{x:.0f},{y:.0f}")

    def circle(self, cx, cy, r, sw=1.0, fill="none", stroke="#000"):
        self.out.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
        self._rec("rect", (cx - r - sw / 2, cy - r - sw / 2, cx + r + sw / 2, cy + r + sw / 2), f"circle@{cx:.0f},{cy:.0f}")

    def poly(self, pts, sw=1.0, stroke="#000", fill="none", close=False, chk=True):
        d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts) + (" Z" if close else "")
        self.out.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>')
        if chk:
            segs = list(zip(pts, pts[1:] + ([pts[0]] if close else [])))
            for (xa, ya), (xb, yb) in segs:
                n = max(1, int(max(abs(xb - xa), abs(yb - ya)) // 6))
                for i in range(n):
                    t0, t1 = i / n, (i + 1) / n
                    xs = (xa + (xb - xa) * t0, xa + (xb - xa) * t1)
                    ys = (ya + (yb - ya) * t0, ya + (yb - ya) * t1)
                    self._rec("line", (min(xs) - sw / 2, min(ys) - sw / 2, max(xs) + sw / 2, max(ys) + sw / 2), "poly")

    def text(self, x, y, s, font="ss4", size=10.0, anchor="start", fill="#000", chk=True, data=""):
        fam, wt, st = FONT_CSS[font]
        w = tw(s, font, size)
        x0 = x if anchor == "start" else (x - w / 2 if anchor == "middle" else x - w)
        desc = any(c in s for c in "gjpqy,;()/Q")
        top = y - 0.76 * size
        bot = y + (0.23 * size if desc else 0.02 * size)
        self.out.append(f'<text x="{x:.2f}" y="{y:.2f}" font-family="{fam}" font-weight="{wt}" font-style="{st}" font-size="{size}" text-anchor="{anchor}" '
                        f'fill="{fill}"{data}>{escape(s)}</text>')
        if chk:
            self._rec("text", (x0, top, x0 + w, bot), s[:20])
        return w

    def glyph(self, cp, x, y, size, anchor="start", fill="#000", data=""):
        """Bravura glyph with its ink centred on x (anchor middle) or starting at x."""
        b = ink(cp, size)
        wd = b[2] - b[0]
        ox = x - b[0] if anchor == "start" else (x - (b[0] + b[2]) / 2 if anchor == "middle" else x - b[2])
        self.out.append(f'<text class="gl" x="{ox:.2f}" y="{y:.2f}" font-family="Bravura" font-size="{size}" fill="{fill}" data-cp="{cp:X}"{data}>&#x{cp:X};</text>')
        self._rec("text", (ox + b[0], y + b[1], ox + b[2], y + b[3]), f"glyph {cp:X}")
        return wd

    def glyph_c(self, cp, cx, cy, size, fill="#000", data=""):
        """Bravura glyph with its ink centred on (cx, cy)."""
        b = ink(cp, size)
        return self.glyph(cp, cx, cy - (b[1] + b[3]) / 2, size, "middle", fill, data)

    def fit(self):
        self.h = round(max(b[3] for k, b, l in self.items) + 1.5, 1)
        return self

    def check(self):
        errs = []
        for kind, bb, lab in self.items:
            tol = 0.01 if kind == "text" else 2.0
            if bb[0] < -tol or bb[1] < -tol or bb[2] > self.w + tol or bb[3] > self.h + tol:
                errs.append(f"{self.name}: {kind} {lab} outside the drawing area {tuple(round(v, 1) for v in bb)}")
        texts = [it for it in self.items if it[0] == "text"]
        strokes = [it for it in self.items if it[0] in ("line", "rect")]
        for k, tb, tl in texts:
            for sk, sb, sl in strokes:
                if sk == "rect" and inside(tb, sb):
                    m = min(tb[0] - sb[0], tb[1] - sb[1], sb[2] - tb[2], sb[3] - tb[3])
                    if m < GAP:
                        errs.append(f"{self.name}: text '{tl}' only {m:.1f} pt inside {sl}")
                elif sk == "rect" and inside(sb, tb):
                    errs.append(f"{self.name}: {sl} inside text '{tl}'")
                else:
                    gp = bgap(tb, sb)
                    if gp < GAP:
                        errs.append(f"{self.name}: text '{tl}' only {gp:.1f} pt from {sl}")
        for i in range(len(texts)):
            for j in range(i + 1, len(texts)):
                gp = bgap(texts[i][1], texts[j][1])
                if gp < 2.0:
                    errs.append(f"{self.name}: texts '{texts[i][2]}' and '{texts[j][2]}' only {gp:.1f} pt apart")
        return errs

    def render(self):
        GEO_ERRS.extend(self.check())
        u = self.unit
        return (f'<svg class="{self.cls}" data-name="{self.name}" width="{self.w}{u}" height="{self.h}{u}" viewBox="0 0 {self.w} {self.h}" '
                f'style="overflow:visible" xmlns="http://www.w3.org/2000/svg">{"".join(self.out)}</svg>')


# ------------------------------------------------------------------ drawing components
def fx(v):
    return f"{v:.2f}"


def wline(s, x1, x2, y, sw=0.8):
    s.line(x1, y, x2, y, sw)


def label_line(s, x, y, label, x2, font="ss7", size=10.0, minw=24):
    """Label with its baseline at y, then a writing line to x2 on the same baseline."""
    w = s.text(x, y, label, font, size)
    x1 = x + w + 5
    assert x2 - x1 >= minw, (label, x2 - x1)
    wline(s, x1, x2, y + 2.0)
    return x1


def lines(s, x1, x2, y, n, step=19.0):
    for i in range(n):
        wline(s, x1, x2, y + i * step)
    return y + (n - 1) * step


PH = 17.0


def pill(s, x, y, txt, fs=9.0, font="ss6", on=False):
    """Outline pill (circle it) with top-left at (x, y); returns its width."""
    w = tw(txt, font, fs) + 16
    s.rect(x, y, w, PH, r=PH / 2, sw=1.0, extra=' data-f="pill"')
    s.text(x + w / 2, y + PH / 2 + 0.37 * fs, txt, font, fs, "middle")
    return w


def flow(s, x, y, maxx, items, fs=9.0, hg=6.0, vg=6.0):
    """Pills left to right, wrapping at maxx; returns the bottom y of the last row."""
    cx, cy = x, y
    for it in items:
        w = tw(it, "ss6", fs) + 16
        if cx + w > maxx + 0.01:
            cx, cy = x, cy + PH + vg
        pill(s, cx, cy, it, fs)
        cx += w + hg
    return cy + PH


def chip(s, x, y, txt, fs=10.0, fill="#000", fg="#fff"):
    w = tw(txt, "os7", fs) + 14
    h = fs + 9
    s.rect(x, y, w, h, r=3, sw=0.5, fill=fill, stroke=fill)
    s.text(x + w / 2, y + h / 2 + 0.37 * fs, txt, "os7", fs, "middle", fill=fg)
    return w, h


def card(s, x, y, w, h, r=6, sw=1.2):
    s.rect(x, y, w, h, r=r, sw=sw)


def checkbox(s, x, y, sz=9.0):
    s.raw('<g data-f="cb">')
    s.rect(x, y, sz, sz, r=1.2, sw=1.0)
    s.raw("</g>")


def mini_boxes(s, x, y, seq, bs=24.0, gap=4.0, pat=""):
    """A small map of boxes with a letter in each (the printed example)."""
    s.raw(f'<g data-f="ref" data-pat="{pat}">')
    for i, ch in enumerate(seq):
        bx = x + i * (bs + gap)
        fill = TINT if ch == "A" else "none"
        s.raw(f'<g data-f="refbox" data-letter="{ch}" data-i="{i}">')
        s.rect(bx, y, bs, bs, r=3, sw=1.1, fill=fill)
        s.text(bx + bs / 2, y + bs / 2 + 0.37 * 14, ch, "os7", 14, "middle")
        s.raw("</g>")
    s.raw("</g>")
    return x + len(seq) * (bs + gap) - gap


def yfield(s, x, y, w, h, title, n):
    pass


# ------------------------------------------------------------------ the 12 response pages (drawing areas)
def svg_r1():
    s = Svg(W, 560, "r1")
    label_line(s, 0, 14, "Title", 350)
    label_line(s, 366, 14, "Length (min:sec)", W)
    label_line(s, 0, 40, "Composer or performer (if known)", W)
    s.text(0, 66, "This page is for my", "ss7", 10)
    x = tw("This page is for my", "ss7", 10) + 10
    for t in ("1st listen", "2nd listen", "3rd listen"):
        x += pill(s, x, 54, t) + 8
    cw, ch, gx, gy = 264, 186, 12, 12
    y0 = 88
    boxes = [(0, 0, "FORM"), (1, 0, "TEMPO"), (0, 1, "DYNAMICS"), (1, 1, "MOOD")]
    for cx_, cy_, name in boxes:
        x0, yy = cx_ * (cw + gx), y0 + cy_ * (ch + gy)
        s.raw(f'<g data-f="snap" data-name="{name}">')
        card(s, x0, yy, cw, ch)
        chip(s, x0 + 10, yy + 10, name)
        ix, ox = x0 + 10, x0 + cw - 10
        if name == "FORM":
            s.text(ix, yy + 52, "How many sections did I hear?", "ss6", 9.5)
            flow(s, ix, yy + 58, ox, ["2", "3", "4", "5", "more"])
            s.text(ix, yy + 100, "The closest form (circle one)", "ss6", 9.5)
            flow(s, ix, yy + 106, ox, ["AB", "ABA", "rondo", "theme and variations", "not sure"])
        elif name == "TEMPO":
            s.text(ix, yy + 52, "The closest tempo word (circle one)", "ss6", 9.5)
            flow(s, ix, yy + 58, ox, [t[0] for t in TEMPO])
            s.text(ix, yy + 124, "The tempo (circle one)", "ss6", 9.5)
            flow(s, ix, yy + 130, ox, ["stays steady", "gets faster", "gets slower"])
        elif name == "DYNAMICS":
            s.text(ix, yy + 52, "Mostly it is (circle one)", "ss6", 9.5)
            flow(s, ix, yy + 58, ox, ["quiet", "medium", "loud"])
            s.text(ix, yy + 100, "Over time it (circle one)", "ss6", 9.5)
            flow(s, ix, yy + 106, ox, ["stays the same", "gets louder", "gets softer", "changes a lot"])
        else:
            label_line(s, ix, yy + 56, "One mood word", ox, "ss6", 9.5)
            label_line(s, ix, yy + 84, "Another word that fits", ox, "ss6", 9.5)
            s.text(ix, yy + 112, "What I hear that tells me", "ss6", 9.5)
            lines(s, ix, ox, yy + 134, 2, 22)
        s.raw("</g>")
    yb = y0 + 2 * ch + gy + 28
    s.text(0, yb, "One thing I noticed that surprised me", "ss7", 10)
    lines(s, 0, W, yb + 22, 3, 21)
    return s.fit()


def svg_r2():
    s = Svg(W, 566, "r2")
    s.raw('<g data-f="refpanel">')
    card(s, 0, 0, W, 110)
    s.text(12, 20, "PATTERNS TO LISTEN FOR", "os7", 10.5)
    xe = mini_boxes(s, 12, 30, FORM_PATTERNS["AB"], pat="AB")
    s.text(xe + 12, 30 + 12 + 3.7, "AB (binary form): two different sections", "ss4", 10)
    xe = mini_boxes(s, 12, 62, FORM_PATTERNS["ABA"], pat="ABA")
    s.text(xe + 12, 62 + 12 + 3.7, "ABA (ternary form): A, then a different B, then A comes back", "ss4", 10)
    s.text(12, 102 - 2, "A new letter means music that sounds different. The same letter means the same music.", "ssi", 9.5)
    s.raw("</g>")
    bw, bh, gx = 172, 152, 12
    y0 = 124
    for i in range(6):
        x0, yy = (i % 3) * (bw + gx), y0 + (i // 3) * (bh + 12)
        s.raw(f'<g data-f="fm" data-n="{i + 1}">')
        card(s, x0, yy, bw, bh)
        s.circle(x0 + 20, yy + 21, 11, sw=1.2)
        s.text(x0 + 38, yy + 25, f"Section {i + 1}", "ss7", 10)
        tx = x0 + 38 + tw(f"Section {i + 1}", "ss7", 10) + 8
        s.text(tx, yy + 25, "starts", "ss4", 9)
        wline(s, tx + tw("starts", "ss4", 9) + 4, x0 + bw - 10, yy + 27)
        s.text(x0 + 10, yy + 52, "What I hear:", "ss6", 9.5)
        lines(s, x0 + 10, x0 + bw - 10, yy + 74, 4, 20)
        s.raw("</g>")
    yb = y0 + 2 * bh + 12 + 28
    s.text(0, yb, "The form I hear (circle one)", "ss7", 10)
    xx = tw("The form I hear (circle one)", "ss7", 10) + 12
    for t in ("AB", "ABA", "something else:"):
        xx += pill(s, xx, yb - 12, t) + 8
    wline(s, xx + 2, W, yb + 2)
    s.text(0, yb + 32, "How I can tell section B sounds different from section A", "ss7", 10)
    lines(s, 0, W, yb + 54, 3, 23)
    return s.fit()


def svg_r3():
    s = Svg(W, 566, "r3")
    s.raw('<g data-f="refpanel">')
    card(s, 0, 0, W, 114)
    s.text(12, 20, "RONDO PATTERNS", "os7", 10.5)
    s.text(12, 38, "A rondo has a main theme (A) that keeps coming back, with different sections (B, C) in between.", "ss4", 10)
    xe = mini_boxes(s, 12, 46, FORM_PATTERNS["Rondo"], bs=24, pat="Rondo")
    s.text(xe + 12, 46 + 15.7, f"ABACA: A is heard {FORM_PATTERNS['Rondo'].count('A')} times", "ss4", 10)
    xe = mini_boxes(s, 12, 78, FORM_PATTERNS["Rondo long"], bs=24, pat="Rondo long")
    s.text(xe + 12, 78 + 15.7, f"ABACABA: A is heard {FORM_PATTERNS['Rondo long'].count('A')} times", "ss4", 10)
    s.raw("</g>")
    bw, gp = 70.0, (W - 7 * 70.0) / 6
    y0 = 132
    for i in range(7):
        x0 = i * (bw + gp)
        s.raw(f'<g data-f="fm" data-n="{i + 1}">')
        card(s, x0, y0, bw, 104)
        s.text(x0 + 7, y0 + 16, str(i + 1), "os7", 10)
        s.circle(x0 + bw / 2, y0 + 54, 16, sw=1.2)
        s.text(x0 + 7, y0 + 94, "time", "ss4", 8.5)
        wline(s, x0 + 7 + tw("time", "ss4", 8.5) + 4, x0 + bw - 7, y0 + 96)
        s.raw("</g>")
    yy = y0 + 104 + 30
    s.text(0, yy, "WHAT EACH SECTION SOUNDS LIKE", "os7", 11)
    rows = ["Section A (the part that returns)", "Section B", "Section C", "Any other section"]
    yy += 28
    for r_ in rows:
        label_line(s, 0, yy, r_, W, "ss7", 10, 40)
        wline(s, 0, W, yy + 24)
        yy += 52
    s.text(0, yy + 6, "How many times did A come back?", "ss7", 10)
    wline(s, tw("How many times did A come back?", "ss7", 10) + 9, 230, yy + 8)
    s.text(256, yy + 6, "Is it a rondo? (circle one)", "ss7", 10)
    xx = 256 + tw("Is it a rondo? (circle one)", "ss7", 10) + 8
    for t in ("yes", "no", "not sure"):
        xx += pill(s, xx, yy - 6, t) + 6
    label_line(s, 0, yy + 36, "What made me say so", W, "ss7", 10, 40)
    return s.fit()


VARS = ["tempo", "dynamics", "instruments", "rhythm", "melody", "mood"]


def svg_r4():
    s = Svg(W, 566, "r4")
    s.raw('<g data-f="refpanel">')
    card(s, 0, 0, W, 66)
    s.text(12, 20, "THEME AND VARIATIONS", "os7", 10.5)
    s.text(12, 38, "The theme (the main tune) is played first. Then it is played again with changes. Each changed version", "ss4", 10)
    s.text(12, 53, "is a variation. Listen for what stays the same and for what changes.", "ss4", 10)
    s.raw("</g>")
    s.raw('<g data-f="theme">')
    y0 = 80
    card(s, 0, y0, W, 98)
    chip(s, 10, y0 + 10, "THEME")
    s.text(100, y0 + 24, "starts", "ss4", 9)
    wline(s, 100 + tw("starts", "ss4", 9) + 4, 160, y0 + 26)
    s.text(10, y0 + 50, "What the theme sounds like (tempo, dynamics, instruments, mood):", "ss6", 9.5)
    lines(s, 10, W - 10, y0 + 70, 2, 20)
    s.raw("</g>")
    bw, bh = 264, 158
    y1 = y0 + 98 + 12
    for i in range(4):
        x0, yy = (i % 2) * (bw + 12), y1 + (i // 2) * (bh + 12)
        s.raw(f'<g data-f="var" data-n="{i + 1}">')
        card(s, x0, yy, bw, bh)
        chip(s, x0 + 10, yy + 10, f"VARIATION {i + 1}")
        s.text(x0 + 138, yy + 24, "starts", "ss4", 9)
        wline(s, x0 + 138 + tw("starts", "ss4", 9) + 4, x0 + bw - 10, yy + 26)
        s.text(x0 + 10, yy + 52, "What changed? (tick all that apply)", "ss6", 9.5)
        for k, v in enumerate(VARS):
            cx_, cy_ = x0 + 10 + (k // 3) * 130, yy + 62 + (k % 3) * 17
            checkbox(s, cx_, cy_, 9)
            s.text(cx_ + 15, cy_ + 8.2, v, "ss4", 10)
        label_line(s, x0 + 10, yy + 128, "What stayed the same", x0 + bw - 10, "ss6", 9.5)
        wline(s, x0 + 10, x0 + bw - 10, yy + 147)
        s.raw("</g>")
    yb = y1 + 2 * bh + 12 + 26
    label_line(s, 0, yb, "My favorite variation was number", 250, "ss7", 10)
    label_line(s, 262, yb, "because", W, "ss7", 10)
    wline(s, 0, W, yb + 22)
    return s.fit()


def svg_r5():
    s = Svg(W, 566, "r5")
    cw = W / 20
    for t, name in enumerate(("TIMELINE 1 (listen 1)", "TIMELINE 2 (listen 2)")):
        y0 = t * 118
        s.raw(f'<g data-f="tl" data-n="{t + 1}">')
        s.text(0, y0 + 12, name, "os7", 11)
        for k in range(5):
            bx = k * 5 * cw
            x1 = min(max(bx - 17, 0), W - 34)
            s.raw('<g data-f="tb">')
            wline(s, x1, x1 + 34, y0 + 42)
            s.raw("</g>")
        for c in range(20):
            s.raw('<g data-f="cell">')
            s.rect(c * cw, y0 + 52, cw, 46, sw=1.1)
            s.raw("</g>")
        s.raw("</g>")
    y1 = 250
    s.text(0, y1, "SECTION LENGTHS", "os7", 11)
    cols = [(0, 110, "SECTION"), (110, 130, "STARTS"), (240, 130, "ENDS"), (370, 170, "ABOUT HOW LONG")]
    for (cx_, cwid, hd) in cols:
        s.rect(cx_, y1 + 10, cwid, 24, sw=1.0, fill="#000", stroke="#000")
        s.text(cx_ + 8, y1 + 26.5, hd, "os5", 9, fill="#fff")
    for r_ in range(5):
        for (cx_, cwid, hd) in cols:
            s.rect(cx_, y1 + 34 + r_ * 26, cwid, 26, sw=1.0)
    y2 = y1 + 34 + 5 * 26 + 30
    label_line(s, 0, y2, "The longest section was", 250, "ss7", 10)
    s.text(0, y2 + 32, "The sections were (circle one)", "ss7", 10)
    xx = tw("The sections were (circle one)", "ss7", 10) + 10
    xx += pill(s, xx, y2 + 20, "about the same length") + 6
    pill(s, xx, y2 + 20, "very different lengths")
    s.text(0, y2 + 66, "What told me one section had ended and the next had begun?", "ss7", 10)
    lines(s, 0, W, y2 + 88, 3, 21)
    return s.fit()


def svg_r6():
    s = Svg(W, 566, "r6")
    s.text(0, 14, "SLOWER", "os7", 11)
    s.line(52, 10.5, 480, 10.5, 1.6)
    s.poly([(479, 4.5), (490, 10.5), (479, 16.5)], sw=1.6, close=True, fill="#000")
    s.text(W, 14, "FASTER", "os7", 11, "end")
    cwid = (W - 5 * 7.2) / 6
    wraps = {"very slow and broad": ["very slow", "and broad"], "a walking pace": ["a walking", "pace"], "a moderate speed": ["a moderate", "speed"],
             "fast and lively": ["fast and", "lively"]}
    for i, (wd, mean) in enumerate(TEMPO):
        x0 = i * (cwid + 7.2)
        s.raw(f'<g data-f="tw" data-word="{wd}" data-mean="{mean}">')
        card(s, x0, 34, cwid, 100)
        s.text(x0 + cwid / 2, 66, wd.upper(), "os7", 13, "middle")
        for k, ln in enumerate(wraps.get(mean, [mean])):
            s.text(x0 + cwid / 2, 92 + 15 * k, ln, "ss4", 10, "middle")
        s.raw("</g>")
    s.text(0, 166, "WORDS FOR CHANGING TEMPO", "os7", 11)
    cw3 = (W - 2 * 12) / 3
    for i, (wd, mean) in enumerate(TEMPO_CHANGE):
        x0 = i * (cw3 + 12)
        s.raw(f'<g data-f="tw" data-word="{wd}" data-mean="{mean}">')
        card(s, x0, 176, cw3, 66)
        s.text(x0 + cw3 / 2, 203, wd.upper(), "os7", 13, "middle")
        s.text(x0 + cw3 / 2, 226, mean, "ss4", 10, "middle")
        s.raw("</g>")
    y = 282
    s.text(0, y, "MY TEMPO", "os7", 11)
    s.text(0, y + 32, "1. The tempo word that fits best:", "ss7", 10)
    wline(s, tw("1. The tempo word that fits best:", "ss7", 10) + 8, 300, y + 34)
    s.text(0, y + 68, "2. Beats I counted in 15 seconds:", "ss7", 10)
    x1 = tw("2. Beats I counted in 15 seconds:", "ss7", 10) + 8
    wline(s, x1, x1 + 40, y + 70)
    s.text(x1 + 50, y + 68, "\u00d7 4 =", "ss7", 10)
    x2 = x1 + 50 + tw("\u00d7 4 =", "ss7", 10) + 8
    wline(s, x2, x2 + 40, y + 70)
    s.text(x2 + 50, y + 68, "beats per minute (BPM)", "ss7", 10)
    s.text(0, y + 106, "3. While the music played, the tempo (circle one)", "ss7", 10)
    flow(s, 0, y + 114, W, ["stayed steady", "got faster", "got slower", "changed back and forth"])
    s.text(0, y + 164, "4. I chose that word because", "ss7", 10)
    lines(s, 0, W, y + 188, 3, 22)
    label_line(s, 0, y + 270, "5. Another word I could use to describe the speed", W, "ss7", 10)
    return s.fit()


def svg_r7():
    s = Svg(W, 566, "r7")
    s.text(0, 12, "TEMPO OVER TIME", "os7", 11)
    px, py, pw, rh = 92.0, 24.0, W - 92.0, 52.0
    words = [t[0] for t in TEMPO][::-1]            # fastest at the top
    cw = pw / NCOLS
    s.raw('<g data-f="graph" data-kind="tempo">')
    s.rect(px, py, pw, rh * len(words), sw=1.4)
    for i in range(1, len(words)):
        s.raw('<g data-f="row">')
        s.line(px, py + i * rh, px + pw, py + i * rh, 0.8)
        s.raw("</g>")
    for c in range(1, NCOLS):
        s.raw('<g data-f="col">')
        s.line(px + c * cw, py, px + c * cw, py + rh * len(words), 0.5, stroke="#999")
        s.raw("</g>")
    for i, wd in enumerate(words):
        s.raw(f'<g data-f="rowlabel" data-word="{wd}">')
        s.text(px - 12, py + i * rh + rh / 2 + 4, wd.upper(), "os7", 11, "end")
        s.raw("</g>")
    s.raw("</g>")
    yb = py + rh * len(words) + 20
    s.text(px, yb, "start", "ss6", 9.5)
    s.text(px + pw / 2, yb, "time", "ss6", 9.5, "middle")
    s.text(W, yb, "end", "ss6", 9.5, "end")
    y = yb + 40
    s.text(0, y, "Did the tempo change? (circle one)", "ss7", 10)
    flow(s, 0, y + 8, W, ["no, it stayed steady", "it got faster", "it got slower", "both"])
    label_line(s, 0, y + 56, "Where did it change? (time or part)", W, "ss7", 10)
    s.text(0, y + 88, "What did I hear that told me?", "ss7", 10)
    lines(s, 0, W, y + 110, 3, 21)
    return s.fit()


def svg_r8():
    s = Svg(W, 566, "r8")
    s.text(0, 12, "DYNAMICS OVER TIME", "os7", 11)
    px, py, pw, rh = 122.0, 24.0, W - 122.0, 44.0
    levels = DYN[::-1]                              # loudest at the top
    cw = pw / NCOLS
    s.raw('<g data-f="graph" data-kind="dynamics">')
    s.rect(px, py, pw, rh * len(levels), sw=1.4)
    for i in range(1, len(levels)):
        s.raw('<g data-f="row">')
        s.line(px, py + i * rh, px + pw, py + i * rh, 0.8)
        s.raw("</g>")
    for c in range(1, NCOLS):
        s.raw('<g data-f="col">')
        s.line(px + c * cw, py, px + c * cw, py + rh * len(levels), 0.5, stroke="#999")
        s.raw("</g>")
    for i, (mk, cp, name, mean) in enumerate(levels):
        cy = py + i * rh + rh / 2
        s.raw(f'<g data-f="rowlabel" data-dyn="{mk}">')
        s.glyph_c(cp, 20, cy, 22, data=f' data-dyn="{mk}"')
        s.text(48, cy + 3.5, name, "ss6", 10)
        s.raw("</g>")
    s.raw("</g>")
    yb = py + rh * len(levels) + 20
    s.text(px, yb, "start", "ss6", 9.5)
    s.text(px + pw / 2, yb, "time", "ss6", 9.5, "middle")
    s.text(W, yb, "end", "ss6", 9.5, "end")
    ky = yb + 18
    s.raw('<g data-f="hairkey">')
    card(s, 0, ky, W, 68)
    s.text(12, ky + 21, "Draw a hairpin on your graph where the music gradually changes:", "ss6", 9.5)
    s.glyph_c(HAIR_CRESC, 26, ky + 47, 30, data=' data-hair="cresc"')
    s.text(48, ky + 51, "crescendo: gradually louder", "ss4", 10)
    s.glyph_c(HAIR_DECR, 290, ky + 47, 30, data=' data-hair="decresc"')
    s.text(312, ky + 51, "decrescendo (or diminuendo): gradually softer", "ss4", 10)
    s.raw("</g>")
    y = ky + 68 + 30
    label_line(s, 0, y, "The loudest moment (time or part)", W, "ss7", 10)
    label_line(s, 0, y + 28, "The quietest moment (time or part)", W, "ss7", 10)
    s.text(0, y + 58, "The changes were mostly (circle one)", "ss7", 10)
    x = tw("The changes were mostly (circle one)", "ss7", 10) + 10
    for t in ("sudden", "gradual", "both"):
        x += pill(s, x, y + 46, t) + 6
    s.text(0, y + 88, "What I heard that tells me", "ss7", 10)
    lines(s, 0, W, y + 110, 2, 21)
    return s.fit()


def svg_r9():
    s = Svg(W, 566, "r9")
    rh = 70.0
    hx = [128 + i * 36 for i in range(6)]
    s.text(0, 12, "MOMENT (time or part)", "os5", 9)
    s.text(108, 12, "DYNAMIC I HEAR (circle one)", "os5", 9)
    s.text(350, 12, "CHANGE (circle one)", "os5", 9)
    for r_ in range(6):
        y0 = 24 + r_ * rh
        s.raw(f'<g data-f="drow" data-n="{r_ + 1}">')
        wline(s, 0, 92, y0 + 32)
        for i, (mk, cp, name, mean) in enumerate(DYN):
            s.glyph_c(cp, hx[i], y0 + 26, 20, data=f' data-dyn="{mk}"')
        s.glyph_c(HAIR_CRESC, 372, y0 + 26, 30, data=' data-hair="cresc"')
        s.glyph_c(HAIR_DECR, 418, y0 + 26, 30, data=' data-hair="decresc"')
        pill(s, 450, y0 + 18, "no change")
        s.text(0, y0 + 60, "I can tell because", "ss4", 9.5)
        wline(s, 100, W, y0 + 62)
        s.line(0, y0 + rh - 3, W, y0 + rh - 3, 0.5, stroke="#bbb")
        s.raw("</g>")
    y = 24 + 6 * rh + 22
    s.text(0, y, "SYMBOLS", "os7", 11)
    for i, (mk, cp, name, mean) in enumerate(DYN):
        x0, yy = (i % 3) * 180, y + 28 + (i // 3) * 30
        gw = s.glyph(cp, x0, yy, 18)
        s.text(x0 + 34, yy - 1, f"{name}: {mean}", "ss4", 9.5)
    yy = y + 28 + 2 * 30
    s.glyph_c(HAIR_CRESC, 14, yy - 4, 28, data=' data-hair="cresc"')
    s.text(36, yy, "gradually louder", "ss4", 9.5)
    s.glyph_c(HAIR_DECR, 194, yy - 4, 28, data=' data-hair="decresc"')
    s.text(216, yy, "gradually softer", "ss4", 9.5)
    return s.fit()


def svg_r10():
    s = Svg(W, 566, "r10")
    s.raw('<g data-f="bank">')
    card(s, 0, 0, W, 188)
    s.text(12, 22, "MOOD WORD BANK (tick the words that fit)", "os7", 11)
    for i, wd in enumerate(MOODS):
        c, r_ = i % 4, i // 4
        x0, yy = 14 + c * 131, 42 + r_ * 22
        s.raw(f'<g data-f="mw" data-word="{wd}">')
        checkbox(s, x0, yy - 8, 9)
        s.text(x0 + 16, yy, wd, "ss6", 11)
        s.raw("</g>")
    label_line(s, 14, 176, "My own word", W - 14, "ss6", 10)
    s.raw("</g>")
    s.text(0, 214, "PROVE IT: THREE MOOD WORDS AND THE EVIDENCE", "os7", 11)
    for i in range(3):
        y0 = 226 + i * 108
        s.raw(f'<g data-f="mrow" data-n="{i + 1}">')
        card(s, 0, y0, W, 100)
        label_line(s, 12, y0 + 22, "Mood word", 300, "ss7", 10)
        s.text(12, y0 + 52, "The clue I heard (circle one)", "ss7", 10)
        x = 12 + tw("The clue I heard (circle one)", "ss7", 10) + 10
        for t in ("tempo", "dynamics", "instruments", "melody", "rhythm"):
            x += pill(s, x, y0 + 40, t) + 5
        label_line(s, 12, y0 + 74, "What I hear", W - 12, "ss7", 10)
        wline(s, 12, W - 12, y0 + 92)
        s.raw("</g>")
    return s.fit()


def svg_r11():
    s = Svg(W, 566, "r11")
    names = ["BEGINNING", "MIDDLE", "LATER", "ENDING"]
    for i, nm in enumerate(names):
        y0 = i * 120
        s.raw(f'<g data-f="stage" data-n="{i + 1}">')
        card(s, 0, y0, W, 112)
        chip(s, 10, y0 + 10, nm)
        s.text(150, y0 + 24, "starts at", "ss4", 9.5)
        wline(s, 150 + tw("starts at", "ss4", 9.5) + 5, 270, y0 + 26)
        label_line(s, 292, y0 + 24, "Mood word", W - 12, "ss7", 10)
        s.text(12, y0 + 59, "Energy", "ss7", 10)
        for k in range(5):
            cx_ = 86 + k * 34
            s.raw('<g data-f="en">')
            s.circle(cx_, y0 + 55, 11, sw=1.1)
            s.text(cx_, y0 + 58.5, str(k + 1), "os7", 10, "middle")
            s.raw("</g>")
        s.text(270, y0 + 59, "1 = calm   5 = very intense", "ss4", 9.5)
        label_line(s, 12, y0 + 84, "What I hear that tells me", W - 12, "ss7", 10)
        wline(s, 12, W - 12, y0 + 102)
        s.raw("</g>")
    y = 4 * 120 + 18
    s.text(0, y, "Did the mood change? (circle one)", "ss7", 10)
    x = tw("Did the mood change? (circle one)", "ss7", 10) + 10
    for t in ("no, it stayed the same", "a little", "a lot"):
        x += pill(s, x, y - 12, t) + 6
    label_line(s, 0, y + 32, "What in the music made it change?", W, "ss7", 10)
    wline(s, 0, W, y + 54)
    return s.fit()


def svg_r12():
    s = Svg(W, 566, "r12")
    for i, nm in enumerate(["FORM", "TEMPO", "DYNAMICS", "MOOD"]):
        y0 = i * 104
        s.raw(f'<g data-f="sec" data-name="{nm}">')
        card(s, 0, y0, W, 98)
        cw_, _ = chip(s, 10, y0 + 10, nm)
        label_line(s, 120, y0 + 24, "My answer", W - 12, "ss7", 10)
        s.text(12, y0 + 54, "Evidence from the music", "ss7", 10)
        wline(s, 12 + tw("Evidence from the music", "ss7", 10) + 6, W - 12, y0 + 56)
        wline(s, 12, W - 12, y0 + 76)
        s.raw("</g>")
    y = 4 * 104 + 22
    s.text(0, y, "PUT IT TOGETHER IN WORDS", "os7", 11)
    for k, st in enumerate(["The mood of this recording is", "I know because the tempo is", "the dynamics are", "and the form is"]):
        s.raw('<g data-f="starter">')
        label_line(s, 0, y + 28 + k * 28, st, W, "ss7", 10.5)
        s.raw("</g>")
    return s.fit()


RESP = {1: ("Listening Snapshot", "Snapshot", svg_r1, "Listen to your recording and fill in what you notice. Circle a choice or write a word in each box. "
            f"If you need a word, look on the vocabulary page (page {P_VOCAB})."),
        2: ("Form Map: AB and ABA", "Form", svg_r2, "Each time the music changes to something that sounds different, start a new box. Write the letter in the circle: the first "
            "section is A, a new different section is B, and when the first music comes back, write A again. Use as many boxes as you need and leave the rest empty."),
        3: ("Form Map: Rondo", "Form", svg_r3, "A rondo has a main theme that keeps returning. Write a letter in each circle as you listen: A for the main theme and B or C for the "
            "different sections. Use as many boxes as you need. If your recording is not a rondo, you can still use the boxes to map its sections."),
        4: ("Form Map: Theme and Variations", "Form", svg_r4, "Listen for the theme first, then for each time it comes back changed. Tick everything that changed in each variation and "
            "write what stayed the same. If your recording has fewer than four variations, leave the extra boxes empty."),
        5: ("Form Timeline", "Form", svg_r5, "Each bar has 20 equal cells: cell 1 is the start of the recording and cell 20 is the end. The short lines above the bar mark every "
            "5 cells: write the time (minutes:seconds) on them. Write a section letter (A, B, ...) in the cells that each section covers."),
        6: ("Tempo Word Bank", "Tempo", svg_r6, "Circle the tempo card that fits best. Then find the beats per minute: tap the steady beat and count the beats you tap in 15 seconds. "
            "Use the beat count only if the tempo stays steady."),
        7: ("Tempo Graph", "Tempo", svg_r7, "Draw a line or dots across the graph to show the tempo as the music plays. The left side is the start, the right side is the end, "
            "and a higher row is a faster tempo."),
        8: ("Dynamics Graph", "Dynamics", svg_r8, "Draw a line or dots across the graph to show how loud the music is as it plays. The left side is the start, the right side is the end, "
            "and a higher row is louder. Add a hairpin where the music gradually gets louder or softer."),
        9: ("Dynamics Detective", "Dynamics", svg_r9, "Pick a moment in the music (a time, or a part such as the second section) and write it in the first column. Circle the dynamic you "
            "hear and circle the change, then write how you can tell. The symbols are explained at the bottom of the page."),
        10: ("Mood Word Bank", "Mood", svg_r10, "Tick the words in the mood word bank that fit your recording. Pick the three best, write each in a box below, circle the kind of clue "
             "you heard and write what you heard that shows it."),
        11: ("Mood Over Time", "Mood", svg_r11, "Listen at four points in the recording: the beginning, the middle, later and the ending. Write the time, a mood word, how intense "
             "the music is (1 is calm, 5 is very intense) and what you hear that tells you."),
        12: ("Put It All Together", "All four", svg_r12, "Use your other pages. Write your answer in each row and the evidence you heard, then finish the four sentences at the bottom.")}


# ------------------------------------------------------------------ HTML pages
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
.top { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.2pt solid #000; padding-bottom: 6pt; }
.top .t { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .01em; line-height: 1; font-size: 25pt; }
.top .t small { display: block; font-family: 'Oswald'; font-weight: 300; text-transform: none; font-size: 12pt; letter-spacing: 0; margin-top: 4pt; }
.tag { text-align: right; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag .lv.ak { background: ACCENT; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.nd { display: flex; gap: 10pt; align-items: flex-end; font-size: 11.5pt; margin: 8pt 0 3pt; }
.nd .ln { border-bottom: 1pt solid #000; height: 14pt; }
.how { font-size: 10.2pt; line-height: 1.27; margin: 5pt 0 9pt; }
.how b { font-weight: 700; }
.body { flex-shrink: 0; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; margin-top: auto; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 11pt 0 4pt; letter-spacing: .02em; }
.doc p, .doc li { font-size: 10.6pt; line-height: 1.32; margin: 0 0 4.5pt; }
.doc ul, .doc ol { margin: 0 0 4pt; padding-left: 16pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 8pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 9.8pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 3pt 6pt; text-align: left; vertical-align: middle; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; }
.doc td.c, .doc th.c { text-align: center; }
.tn p, .tn li { font-size: 10pt; line-height: 1.26; margin-bottom: 2.8pt; }
.tn h2 { margin-top: 8pt; font-size: 13pt; margin-bottom: 3pt; }
.tn table { font-size: 9.4pt; }
.tn td, .tn th { padding: 2.2pt 5pt; }
.bv { font-family: 'Bravura'; font-size: 17pt; line-height: 1; }
.vg { display: grid; grid-template-columns: 1fr 1fr; gap: 12pt 14pt; }
.vb { border: 1.2pt solid #000; border-radius: 6pt; padding: 5pt 9pt 3pt; }
.vb h3 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; margin: 0 0 3pt; letter-spacing: .03em; }
.vb h3 span { display: inline-block; background: ACCENT; color: #fff; padding: 0 6pt 1pt; border-radius: 3pt; }
.vb p { font-size: 10.6pt; line-height: 1.3; margin: 0 0 4pt; }
.vb table { font-size: 10.4pt; }
.vb td, .vb th { padding: 3pt 6pt; }
.rub td { font-size: 10.6pt; line-height: 1.3; vertical-align: top; padding: 7pt 6pt; }
.rub th { font-size: 10pt; padding: 5pt 6pt; }
.rub td.k { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; width: 76pt; }
.sq .x { }
""".replace("ACCENT", ACCENT)


def wm_div(on):
    return '<div class="wm">PREVIEW</div>' if on else ""


COPY = f"\u00a9 {YEAR} {STORE} \u00b7 {BRAND} \u00b7 For single-classroom use"


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


def top_block(sub, tag, tagline, ak=False):
    return (f'<div class="top"><div class="t">{TITLE}<small>{sub}</small></div>'
            f'<div class="tag"><div class="lv{" ak" if ak else ""}">{tag}</div><div class="ln">{tagline}</div></div></div>')


def doc_head(h1, sub):
    return f'<div class="rule"><h1>{h1}</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">{sub}</div></div>'


def nd_line():
    return ('<div class="nd"><span>Name</span><span class="ln" style="flex:1.1"></span><span>Date</span><span class="ln" style="flex:.6"></span>'
            '<span>Recording</span><span class="ln" style="flex:1.3"></span></div>')


def resp_page(n, wm=False):
    title, focus, fn, how = RESP[n]
    s = fn()
    return (f'<section class="page" data-kind="resp" data-r="{n}" data-pg="{p_r(n)}">{wm_div(wm)}'
            f'{top_block(title, f"RESPONSE {n}", focus)}{nd_line()}<div class="how">{how}</div>'
            f'<div class="body">{s.render()}</div>'
            f'{foot(COPY, f"Response {n} of {NR} \u00b7 Page {p_r(n)}")}</section>')


def teacher_page(wm=False):
    focus_pages = {"Snapshot": [1], "Form": [2, 3, 4, 5], "Tempo": [6, 7], "Dynamics": [8, 9], "Mood": [10, 11], "All four": [12]}
    rows = "".join(f'<tr data-r="{n}"><td class="c"><b>{n}</b></td><td>{RESP[n][0]}</td><td>{RESP[n][1]}</td><td class="c">{p_r(n)}</td></tr>' for n in range(1, NR + 1))
    table = (f'<table data-table="resp"><tr><th class="c" style="width:26pt">No.</th><th>Response page</th><th style="width:70pt">Focus</th>'
             f'<th class="c" style="width:34pt">Page</th></tr>{rows}</table>')
    return (f'<section class="page doc tn" data-kind="teacher" data-pg="{P_TEACH}">{wm_div(wm)}'
            f'{doc_head("Teacher Page", f"{TITLE}: {SUBT} \u00b7 grades {GRADES_TXT} \u00b7 {NR} response pages \u00b7 {TOTAL_PAGES} pages")}'
            f'<p><b>What this is.</b> {NR} reusable response pages for any recording you choose. Students listen for form, tempo, dynamics and mood, '
            f'and back up what they hear with evidence. The pages are the same for every recording, so you can use them again and again. '
            f'There are no answer keys: students respond to the music you pick.</p>'
            f'<h2>Choose a recording</h2>'
            f'<p><b>No recording, audio or link is included or required.</b> You choose the music, so print the pages you need and pick a recording before class. '
            f'Use music you have the right to play in your classroom. Some categories that work well:</p>'
            f'<ul><li><b>For form:</b> a short piece with clear sections that sound different from each other (for the AB and ABA map), a piece whose main tune keeps '
            f'returning (for the rondo map), or a piece that plays one tune again and again with changes (for theme and variations).</li>'
            f'<li><b>For tempo and dynamics:</b> a piece that speeds up or slows down, or one that gets noticeably louder and softer.</li>'
            f'<li><b>For mood:</b> music from your current unit, or a piece with a strong character.</li>'
            f'<li><b>Your own students:</b> a recording of your class or school ensemble works for every page.</li></ul>'
            f'<p><b>Before class:</b> aim for one to five minutes (or one section of a longer piece), listen to it yourself first, and jot down the times where the music changes. '
            f'Not every recording has every feature, so use only the pages that fit: skip the rondo page if the piece is not a rondo.</p>'
            f'<h2>Using the pages</h2><ol><li>Print the pages you want. Staple the journal title page (page {P_TITLE}) and the response pages you choose into a booklet if you like.</li>'
            f'<li>Play the recording one to three times for each page. Start with Response 1 (page {p_r(1)}), then work through the pages that fit.</li>'
            f'<li>Finish with Response 12 (page {p_r(12)}), then use the sharing page (page {P_SHARE}), the self-reflection page (page {P_REFLECT}) and the rubric (page {P_RUBRIC}).</li></ol>'
            f'<h2>The {NR} response pages</h2>{table}'
            f'<p><b>Prep:</b> print the pages and choose a recording. Students need a pencil. The vocabulary page ({P_VOCAB}) is a student reference.</p>'
            f'<p><b>Standards.</b> These pages support the Responding processes of the National Core Arts Standards for music (for example MU:Re7.1 and MU:Re8.1). '
            f'Please match them to your own curriculum.</p>'
            f'{foot(COPY, f"Page {P_TEACH}")}</section>')


def vocab_page(wm=False):
    tempo_rows = "".join(f"<tr><td><b>{w}</b></td><td>{m}</td></tr>" for w, m in TEMPO)
    change_rows = "".join(f"<tr><td><b>{w}</b></td><td>{m}</td></tr>" for w, m in TEMPO_CHANGE)
    dyn_rows = "".join(f'<tr data-dyn="{mk}"><td class="c"><span class="bv" data-cp="{cp:X}">&#x{cp:X};</span></td><td><b>{name}</b></td><td>{mean}</td></tr>'
                       for mk, cp, name, mean in DYN)
    form = [("section", "a part of a piece that sounds different from the parts before and after it"),
            ("form", "the plan of a piece, shown with letters: A is the first section, B a different section, and so on"),
            ("AB", "binary form: two different sections"), ("ABA", "ternary form: A, then a different B, then A comes back"),
            ("rondo", "the main theme (A) returns again and again between different sections, such as ABACA"),
            ("theme and variations", "a theme is played first, then played again with changes; each changed version is a variation")]
    form_html = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td></tr>" for a, b in form)
    return (f'<section class="page doc" data-kind="vocab" data-pg="{P_VOCAB}">{wm_div(wm)}{doc_head("Vocabulary", "Words for listening: form, tempo, dynamics and mood")}'
            f'<div class="vg">'
            f'<div class="vb" style="grid-column:1 / span 2"><h3><span>Form</span></h3><table data-table="form">{form_html}</table></div>'
            f'<div class="vb"><h3><span>Tempo</span></h3><p><b>beat</b>: the steady pulse you can tap. <b>tempo</b>: how fast or slow the beat is. '
            f'<b>BPM</b>: beats per minute.</p><table data-table="tempo">{tempo_rows}</table>'
            f'<p style="margin-top:4pt"><b>Changing the tempo</b></p><table data-table="tempochange">{change_rows}</table></div>'
            f'<div class="vb"><h3><span>Dynamics</span></h3><p><b>dynamics</b>: how loud or quiet the music is.</p>'
            f'<table data-table="dyn">{dyn_rows}'
            f'<tr data-hair="cresc"><td class="c"><span class="bv" data-cp="{HAIR_CRESC:X}">&#x{HAIR_CRESC:X};</span></td><td><b>crescendo</b></td><td>gradually louder</td></tr>'
            f'<tr data-hair="decresc"><td class="c"><span class="bv" data-cp="{HAIR_DECR:X}">&#x{HAIR_DECR:X};</span></td><td><b>decrescendo</b> (or <b>diminuendo</b>)</td><td>gradually softer</td></tr></table></div>'
            f'<div class="vb" style="grid-column:1 / span 2"><h3><span>Mood and evidence</span></h3>'
            f'<p><b>mood</b>: the feeling the music creates. <b>evidence</b>: what you really hear (the tempo, the dynamics, the instruments, the melody, the rhythm) that shows your idea is true. '
            f'<b>contrast</b>: when two parts sound different from each other. A mood word is only half an answer: say what you hear that makes you choose it.</p></div>'
            f'</div>{foot(COPY, f"Page {P_VOCAB}")}</section>')


def title_page(wm=False):
    s = Svg(W, 296, "title")
    import math
    for ch, x0 in zip("ABA", [0, 195, 390]):
        s.rect(x0, 0, 150, 92, r=8, sw=2, fill=TINT if ch == "A" else "none")
        s.text(x0 + 75, 66, ch, "os7", 56, "middle")
    s.text(W / 2, 118, "form: how the sections are arranged", "os3", 13, "middle")
    base = 270.0
    pts = [(30 + t * 480, base - 18 - 74 * math.sin(math.pi * t) ** 1.3) for t in [k / 100 for k in range(101)]]
    s.line(0, base + 6, W, base + 6, 1.6)
    s.poly(pts, sw=4, stroke=ACCENT)
    s.glyph(DYN[1][1], 0, base - 8, 26)
    s.glyph(DYN[4][1], W / 2 - 6, 164, 30)
    s.glyph(DYN[1][1], W - 18, base - 8, 26)
    s.glyph_c(HAIR_CRESC, 150, 290, 34)
    s.glyph_c(HAIR_DECR, 390, 290, 34)
    toc = "".join(f'<tr data-r="{n}"><td class="c">{n}</td><td>{RESP[n][0]}</td><td>{RESP[n][1]}</td><td class="c">{p_r(n)}</td></tr>' for n in range(1, NR + 1))
    return (f'<section class="page doc" data-kind="title" data-pg="{P_TITLE}">{wm_div(wm)}'
            f'<div style="text-align:center;margin-top:6pt"><div style="font-family:Oswald;font-weight:700;font-size:44pt;line-height:1;text-transform:uppercase">My Listening Journal</div>'
            f'<div style="font-family:Oswald;font-weight:300;font-size:24pt;margin-top:4pt;color:{ACCENT}">{SUBT}</div></div>'
            f'<div class="nd" style="margin:14pt 0 8pt"><span>Name</span><span class="ln" style="flex:1.4"></span><span>Class</span><span class="ln" style="flex:.8"></span>'
            f'<span>Year</span><span class="ln" style="flex:.5"></span></div>'
            f'<div style="margin:10pt 0 10pt">{s.render()}</div>'
            f'<table data-table="toc"><tr><th class="c" style="width:26pt">No.</th><th>In this journal</th><th style="width:70pt">Focus</th><th class="c" style="width:34pt">Page</th></tr>{toc}</table>'
            f'{foot(COPY, f"Page {P_TITLE}")}</section>')


def share_page(wm=False):
    s = Svg(W, 100, "share")
    cols = [(0, 74, "TOPIC"), (74, 188, "WHAT I HEARD"), (262, 188, "WHAT MY PARTNER HEARD"), (450, 90, "SAME OR DIFFERENT?")]
    for cx_, cw_, hd in cols:
        s.rect(cx_, 0, cw_, 26, fill="#000", stroke="#000")
        s.text(cx_ + 7, 17, hd, "os5", 8.5, fill="#fff")
    for r_, topic in enumerate(["FORM", "TEMPO", "DYNAMICS", "MOOD"]):
        y0 = 26 + r_ * 78
        s.raw(f'<g data-f="srow" data-topic="{topic}">')
        for cx_, cw_, hd in cols:
            s.rect(cx_, y0, cw_, 78)
        s.text(7, y0 + 44, topic, "os7", 10.5)
        for k in range(3):
            wline(s, 82, 254, y0 + 26 + k * 20, 0.6)
            wline(s, 270, 442, y0 + 26 + k * 20, 0.6)
        pill(s, 468, y0 + 16, "same")
        pill(s, 468, y0 + 44, "different")
        s.raw("</g>")
    s.fit()
    starters = ["I heard ___ because ___.", "I agree with you about ___ because I also heard ___.",
                "I heard something different: ___. Where in the music did you hear yours?", "Can you show me the part you mean?"]
    sl = "".join(f"<li>{x}</li>" for x in starters)
    return (f'<section class="page doc" data-kind="share" data-pg="{P_SHARE}">{wm_div(wm)}{doc_head("Share What You Heard", "Compare your journal with a partner")}'
            f'<div class="nd" style="margin:0 0 6pt"><span>My name</span><span class="ln" style="flex:1"></span><span>Partner\'s name</span><span class="ln" style="flex:1"></span>'
            f'<span>Recording</span><span class="ln" style="flex:1.2"></span></div>'
            f'<p>Take turns. Share what you wrote on your response pages for one recording, listen to your partner, and write what your partner heard. '
            f'Then circle whether you heard the same thing or something different. Different answers are fine when each one has evidence.</p>'
            f'{s.render()}'
            f'<div style="border:1.3pt solid #000;border-radius:6pt;padding:6pt 10pt 3pt;margin-top:12pt"><h2 style="margin:0 0 3pt">Sentence starters</h2><ul style="margin:0">{sl}</ul></div>'
            f'{foot(COPY, f"Page {P_SHARE}")}</section>')


def reflect_page(wm=False):
    stm = ["I can listen for sections and show the form with letters.", "I can choose a tempo word and explain how I know.",
           "I can describe dynamics with the right symbols and words.", "I can name a mood and give evidence from the music.",
           "I can listen more than once and notice new things."]
    s = Svg(W, 100, "reflect")
    labels = ["1", "2", "3", "4"]
    s.text(W, 12, "1 = not yet   2 = getting there   3 = got it   4 = I can teach it", "ss6", 9.5, "end")
    for i, t in enumerate(stm):
        y0 = 28 + i * 48
        s.raw(f'<g data-f="skill" data-n="{i + 1}">')
        s.text(0, y0 + 22, t, "ss4", 10.5)
        for k in range(4):
            cx_ = 372 + k * 44
            s.circle(cx_, y0 + 18, 12, sw=1.2)
            s.text(cx_, y0 + 22, labels[k], "os7", 11, "middle")
        s.line(0, y0 + 42, W, y0 + 42, 0.5, stroke="#bbb")
        s.raw("</g>")
    y = 28 + 5 * 48 + 22
    prompts = ["The part of listening that was easiest for me", "Something I heard on a later listen that I missed the first time", "Next time I will listen for"]
    for i, p in enumerate(prompts):
        yy = y + i * 90
        s.text(0, yy, p, "ss7", 10.5)
        lines(s, 0, W, yy + 24, 3, 23)
    s.fit()
    return (f'<section class="page doc" data-kind="reflect" data-pg="{P_REFLECT}">{wm_div(wm)}{doc_head("Self-Reflection", "How did my listening go?")}'
            f'<div class="nd" style="margin:0 0 8pt"><span>Name</span><span class="ln" style="flex:1.2"></span><span>Date</span><span class="ln" style="flex:.6"></span>'
            f'<span>Recording</span><span class="ln" style="flex:1.3"></span></div>'
            f'<p>Circle a number for each sentence, then finish the three prompts.</p>{s.render()}{foot(COPY, f"Page {P_REFLECT}")}</section>')


RUBRIC = [("Form", "Every section has a letter, the map matches the music, and I can explain how I knew where the sections changed.",
           "The map mostly matches the music and the letters are right. I give a reason.", "The map shows some of the sections. Letters or reasons are missing.",
           "The map is incomplete or does not show sections."),
          ("Tempo", "I choose a fitting tempo word, show any speeding up or slowing down, and give a clue from the music.",
           "I choose a fitting tempo word and give a clue.", "I choose a tempo word but give no clue, or the word does not fit.", "I do not choose a tempo word."),
          ("Dynamics", "I use the symbols and words correctly, show louder and softer changes on the graph, and give a clue.",
           "I use most symbols and words correctly and show some changes.", "I use a few symbols or words. The graph shows little change.",
           "I do not use dynamics words or symbols."),
          ("Mood and evidence", "I name a mood and give specific evidence from the music (what I heard, and where).",
           "I name a mood and give some evidence.", "I name a mood but the evidence is general, such as \u201cit sounds nice.\u201d", "I name a mood with no evidence."),
          ("Listening and sharing", "I listen again and notice more, share with a partner, and listen to their ideas.",
           "I share my ideas and listen to my partner.", "I share or listen, but not both.", "I do not take part in sharing.")]


def rubric_page(wm=False):
    rows = "".join(f'<tr data-crit="{i + 1}"><td class="k">{c[0]}</td>' + "".join(f"<td>{x}</td>" for x in c[1:]) + "</tr>" for i, c in enumerate(RUBRIC))
    return (f'<section class="page doc" data-kind="rubric" data-pg="{P_RUBRIC}">{wm_div(wm)}{doc_head("Rubric", "For any of the response pages: five criteria, four levels")}'
            f'<p>Score the response pages a student completes for one recording. Each criterion is worth 4, 3, 2 or 1 point, so the total is out of {len(RUBRIC) * 4}. '
            f'Use only the criteria that match the pages you assigned, and divide by the points possible.</p>'
            f'<table class="rub" data-table="rubric"><tr><th>Criterion</th><th class="c">4 Strong</th><th class="c">3 Good</th><th class="c">2 Developing</th><th class="c">1 Beginning</th></tr>{rows}</table>'
            f'<div class="nd" style="margin-top:14pt"><span>Student</span><span class="ln" style="flex:1.3"></span><span>Recording</span><span class="ln" style="flex:1.3"></span>'
            f'<span>Score</span><span class="ln" style="flex:.3"></span><span>/ {len(RUBRIC) * 4}</span></div>'
            f'<div class="nd" style="margin-top:10pt"><span>Comment</span><span class="ln" style="flex:1"></span></div>'
            f'<div class="nd" style="margin-top:10pt"><span class="ln" style="flex:1"></span></div>'
            f'{foot(COPY, f"Page {P_RUBRIC}")}</section>')


def terms_page(wm=False):
    return (f'<section class="page doc tn" data-kind="terms" data-pg="{P_TERMS}">{wm_div(wm)}{doc_head("Terms of Use", "Thank you for your purchase!")}'
            f'<p>\u00a9 {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use this resource with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Use the pages with your own students when you have a substitute teacher.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public website, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. If something looks wrong, let me know there and I will fix it.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>The pages, graphs, form maps and word banks are original work, {BRAND} by {STORE}.</li>'
            f'<li>All drawings, graphs and dynamics symbols are drawn in code. No recording, audio or music is included.</li>'
            f'<li>Music notation font (dynamics and hairpins): Bravura \u00a9 Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<h2>Printing tips</h2><ul><li>Print single-sided. The pages work in black and white; students use a pencil.</li>'
            f'<li>Choose and cue your recording before class: it is not included.</li></ul>'
            f'<h2>What is in this file ({TOTAL_PAGES} pages)</h2><p>Page {P_COVER} cover, page {P_TEACH} teacher page, page {P_TITLE} journal title page, page {P_VOCAB} vocabulary, '
            f'pages {P_R0}{EN}{p_r(NR)} the {NR} response pages, page {P_SHARE} sharing page, page {P_REFLECT} self-reflection, page {P_RUBRIC} rubric and page {P_TERMS} these terms.</p>'
            f'<div style="border:1.3pt solid #000;border-radius:6pt;padding:7pt 10pt;margin:6pt 0 14pt"><h2 style="margin-top:0">Thank you, and please rate this resource</h2>'
            f'<p style="margin:0">Please leave a rating on Teachers Pay Teachers: you earn TpT credits for feedback, and it helps other teachers find this resource. '
            f'Follow the {BRAND} store for new music resources.</p></div>'
            f'{foot(COPY, f"Page {P_TERMS}")}</section>')


# ------------------------------------------------------------------ full resource, preview, squares
def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}{SQ_CSS}</style></head><body>{"".join(pages)}</body></html>')


MOCK_R = 10
PREVIEW_PICKS = [("cover", None), ("teacher", None), ("resp", 3), ("resp", 8)]      # cover with the mock-up, teacher page, rondo map, dynamics graph
SHOT_LIST = [("teacher", None), ("vocab", None), ("title", None), ("resp", 3), ("resp", 8), ("resp", 2)]


def page_for(kind, arg, wm=False, mock=None):
    return {"teacher": lambda: teacher_page(wm), "vocab": lambda: vocab_page(wm), "title": lambda: title_page(wm), "resp": lambda: resp_page(arg, wm),
            "share": lambda: share_page(wm), "reflect": lambda: reflect_page(wm), "rubric": lambda: rubric_page(wm), "terms": lambda: terms_page(wm),
            "cover": lambda: cover_page(mock, wm)}[kind]()


def full_pages(mock_src):
    pages = [cover_page(mock_src), teacher_page(), title_page(), vocab_page()]
    pages += [resp_page(n) for n in range(1, NR + 1)]
    pages += [share_page(), reflect_page(), rubric_page(), terms_page()]
    assert len(pages) == TOTAL_PAGES, len(pages)
    return pages


SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 30px; padding-left: .32em; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: 1; white-space: nowrap; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; white-space: nowrap; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; height: 84px; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .08em; font-size: 38px; line-height: 84px; white-space: nowrap; }
.sq .band em { font-style: normal; color: LIGHT; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; }
.shot img { display: block; width: 100%; height: auto; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 24px; text-align: center; margin-top: 20px; line-height: 1.1; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 19px; margin-top: 2px; }
.cover { background: ACCENT; align-items: stretch; }
.cover .store { color: #fff; position: absolute; top: 18px; left: 50%; transform: translateX(-50%); margin: 0; width: max-content; }
.cover .t1, .cover .t2 { position: absolute; left: 44px; font-family: 'Oswald'; font-weight: 700; line-height: 1; color: #fff; letter-spacing: .01em; white-space: nowrap; }
.cover .t1 { top: 62px; } .cover .t2 { top: 150px; }
.cover .rt { position: absolute; left: 44px; top: 296px; font-family: 'Oswald'; font-weight: 300; font-size: 27px; color: #fff; white-space: nowrap; line-height: 1; }
.cover .card { position: absolute; left: 44px; top: 344px; width: 912px; height: 396px; background: #fff; border-radius: 18px; }
.cover .chip { position: absolute; left: 24px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; background: #000; color: #fff; padding: 4px 14px 5px; border-radius: 6px; white-space: nowrap; line-height: 1; letter-spacing: .04em; }
.cover .sv { position: absolute; left: 24px; }
.cover .mock { position: absolute; left: 690px; top: 22px; width: 196px; height: auto; transform: rotate(4deg); border: 2px solid #000; box-shadow: 6px 6px 0 #000; background: #fff; }
.cover .rib { position: absolute; top: 756px; font-family: 'Oswald'; font-weight: 700; font-size: 40px; line-height: 1; padding: 10px 24px 12px; border-radius: 8px; white-space: nowrap; letter-spacing: .03em; }
.cover .series { position: absolute; left: 44px; top: 836px; width: 912px; height: 44px; border: 2px solid #fff; border-radius: 8px; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 22px; letter-spacing: .14em; line-height: 40px; text-transform: uppercase; white-space: nowrap; color: #fff; }
.cover .band { font-size: 31px; }
.gridc { box-sizing: border-box; border: 3px solid #000; border-radius: 10px; background: #fff; padding: 8px 12px; height: 130px; width: 290px; overflow: hidden; }
.gridc .gn { display: inline-block; font-family: 'Oswald'; font-weight: 700; font-size: 26px; background: ACCENT; color: #fff; padding: 0 9px 2px; border-radius: 6px; line-height: 1.1; }
.gridc .gf { font-family: 'Oswald'; font-weight: 500; font-size: 17px; text-transform: uppercase; letter-spacing: .08em; margin-left: 8px; color: ACCENT; }
.gridc .gt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 20px; line-height: 1.1; margin-top: 4px; }
.gridc .gp { font-family: 'Source Sans 3'; font-size: 16px; margin-top: 2px; color: #333; }
""".replace("ACCENT", ACCENT).replace("LIGHT", LIGHT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'*{{box-sizing:border-box}}html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{body}</body></html>')


def fit_px(text, font, maxw, maxsize, minsize=40):
    size = maxsize
    while size > minsize and tw(text, font, size) > maxw:
        size -= 1
    return size


def cover_form_svg():
    s = Svg(640, 100, "cover-form", cls="cvx", unit="px")
    bw, gp = 196, 26
    for i, ch in enumerate("ABA"):
        x0 = i * (bw + gp)
        s.raw(f'<g data-f="coverbox" data-letter="{ch}">')
        s.rect(x0, 4, bw, 92, r=10, sw=3.5, fill=LIGHT if ch == "A" else "#fff")
        s.text(x0 + bw / 2, 4 + 46 + 0.37 * 66, ch, "os7", 66, "middle")
        s.raw("</g>")
    return s.fit()


def cover_dyn_svg():
    import math
    s = Svg(640, 160, "cover-dyn", cls="cvx", unit="px")
    s.line(0, 112, 640, 112, 3)
    pts = [(46 + t * 548, 100 - 84 * math.sin(math.pi * t) ** 1.3) for t in [k / 100 for k in range(101)]]
    s.poly(pts, sw=7, stroke=ACCENT)
    s.glyph_c(DYN[1][1], 46, 144, 30, data=' data-dyn="p"')
    s.glyph_c(DYN[4][1], 320, 144, 30, data=' data-dyn="f"')
    s.glyph_c(DYN[1][1], 594, 144, 30, data=' data-dyn="p"')
    s.glyph_c(HAIR_CRESC, 183, 144, 38, data=' data-hair="cresc"')
    s.glyph_c(HAIR_DECR, 457, 144, 38, data=' data-hair="decresc"')
    return s.fit()


def cover_body(mock_src):
    a, b = cover_form_svg(), cover_dyn_svg()
    t1, t2 = "MUSIC LISTENING JOURNAL", "FORM AND MOOD"
    f1, f2 = fit_px(t1, "os7", 880, 84), fit_px(t2, "os7", 880, 128)
    mock = f'<img class="mock" src="{mock_src}">' if mock_src else ""
    return (f'<div class="sq cover">'
            f'<div class="store chk">{BRAND}</div>'
            f'<div class="t1 chk" style="font-size:{f1}px">{t1}</div><div class="t2 chk" style="font-size:{f2}px">{t2}</div>'
            f'<div class="rt chk">Form \u00b7 tempo \u00b7 dynamics \u00b7 mood: response pages for any recording you choose</div>'
            f'<div class="card chk" data-edge="1">'
            f'<div class="chip chk" style="top:20px">Form map: ABA</div><div class="sv chk" style="top:62px">{a.render()}</div>'
            f'<div class="chip chk" style="top:178px">Dynamics over time</div><div class="sv chk" style="top:220px">{b.render()}</div>'
            f'{mock}</div>'
            f'<div class="rib chk" style="left:44px;background:#000;color:#fff">{NR} RESPONSE PAGES</div>'
            f'<div class="rib chk" style="right:44px;background:#fff;color:{ACCENT}">ANY RECORDING</div>'
            f'<div class="series chk" data-edge="1">{BRAND} \u00b7 Listening Journal Series</div>'
            f'<div class="band chk" data-edge="1">GRADES {GRADES_TXT} <em>\u00b7</em> {TOTAL_PAGES} PAGES <em>\u00b7</em> FORM <em>\u00b7</em> TEMPO <em>\u00b7</em> DYNAMICS <em>\u00b7</em> MOOD</div></div>')


def cover_page(mock_src, wm=False):
    return (f'<section class="page" data-kind="cover" data-pg="{P_COVER}" style="padding:0">{wm_div(wm)}<div style="position:absolute;left:50%;top:50%;width:1000px;height:1000px;'
            f'margin:-500px 0 0 -500px;transform:scale(.8)">{cover_body(mock_src)}</div></section>')


def cover_square(mock_src):
    return sq_doc(cover_body(mock_src))


def shot(src, width, label="", sub=""):
    lab = f'<div class="lbl chk">{label}{f"<span>{sub}</span>" if sub else ""}</div>' if label else ""
    return f'<div style="width:{width}px"><div class="shot chk"><img src="{src}"></div>{lab}</div>'


def head_sq(h, sub):
    return (f'<div class="store chk">{BRAND}</div><div class="hd chk" style="font-size:72px;margin-top:28px">{h}</div>'
            f'<div class="sub chk" style="font-size:30px;margin-top:14px">{sub}</div>')


def preview_square_1(imgs):
    chips = "".join(f'<div class="chk" style="border:3px solid #000;border-radius:10px;padding:8px 14px;font-family:Oswald;font-weight:700;font-size:24px;text-transform:uppercase;white-space:nowrap;background:#fff">{c}</div>'
                    for c in (f"{NR} response pages", "rubric", "vocabulary", "sharing page"))
    return sq_doc(f'<div class="sq">{head_sq("What&rsquo;s inside", f"{TOTAL_PAGES} pages for any recording you choose")}'
                  f'<div style="display:flex;gap:38px;margin-top:34px;align-items:flex-start">'
                  f'{shot(imgs[0], 270, "Teacher page", "how to choose a recording")}{shot(imgs[1], 270, "Vocabulary", "form, tempo, dynamics, mood")}{shot(imgs[2], 270, "Journal title page", "contents of the booklet")}</div>'
                  f'<div style="display:flex;gap:12px;margin-top:40px">{chips}</div>'
                  f'<div class="band chk" data-edge="1">{NR} RESPONSE PAGES <em>\u00b7</em> {TOTAL_PAGES} PAGES <em>\u00b7</em> GRADES {GRADES_TXT}</div></div>')


def preview_square_2(imgs):
    return sq_doc(f'<div class="sq">{head_sq("Form maps and graphs", "Students fill in the boxes and draw the curves")}'
                  f'<div style="display:flex;gap:44px;margin-top:34px;align-items:flex-start">'
                  f'{shot(imgs[0], 420, f"Response 3 (page {p_r(3)})", "Form map: rondo")}{shot(imgs[1], 420, f"Response 8 (page {p_r(8)})", "Dynamics graph")}</div>'
                  f'<div class="band chk" data-edge="1">FORM <em>\u00b7</em> TEMPO <em>\u00b7</em> DYNAMICS <em>\u00b7</em> MOOD</div></div>')


def preview_square_3():
    cells = "".join(f'<div class="gridc chk"><span class="gn">{n}</span><span class="gf">{RESP[n][1]}</span><div class="gt">{escape(RESP[n][0])}</div><div class="gp">Page {p_r(n)}</div></div>'
                    for n in range(1, NR + 1))
    return sq_doc(f'<div class="sq">{head_sq(f"{NR} response pages", "Use any of them with any recording")}'
                  f'<div style="display:grid;grid-template-columns:repeat(3,290px);gap:16px 18px;margin-top:30px">{cells}</div>'
                  f'<div class="band chk" data-edge="1">GRADES {GRADES_TXT} <em>\u00b7</em> YOU CHOOSE THE RECORDING</div></div>')


# ------------------------------------------------------------------ build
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


def preview_pages(mock_src):
    return [page_for(k, a, True, mock_src) for k, a in PREVIEW_PICKS]


def shot_pages():
    return [page_for(k, a, True) for k, a in SHOT_LIST] + [resp_page(MOCK_R, False)]


def build():
    os.makedirs(BUILD, exist_ok=True)
    for fn in os.listdir(BUILD):      # no stale rasters or pages
        if fn.endswith((".png", ".pdf", ".html")):
            os.remove(os.path.join(BUILD, fn))
    problems = verify_data()
    del GEO_ERRS[:]
    shots_html = shot_pages()
    full_pages("x.png")
    cover_square("x.png")
    preview_square_3()
    if GEO_ERRS:
        print("\n".join(sorted(set(GEO_ERRS))))
        sys.exit("geometry check failed; not rendering")
    if problems:
        print("\n".join(problems))
        sys.exit("data check failed; not rendering")
    shots = write("shots.html", html_doc(shots_html, "shots"))
    render([{"html": shots, "pdf": os.path.join(BUILD, "shots.pdf")}])
    names = []
    for n in range(len(shots_html)):
        subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(n + 1), "-l", str(n + 1), "-singlefile", os.path.join(BUILD, "shots.pdf"),
                        os.path.join(BUILD, f"sh{n + 1}")], check=True)
        names.append(f"sh{n + 1}.png")
    mock = names[-1]
    prev = write("preview.html", html_doc(preview_pages(mock), "Preview"))
    full = write("resource.html", html_doc(full_pages(mock), TITLE))
    render([{"html": prev, "pdf": PREVIEW_PDF}, {"html": full, "pdf": PDF}])
    sq = [write("cover.html", cover_square(mock)), write("p1.html", preview_square_1([names[0], names[1], names[2]])),
          write("p2.html", preview_square_2([names[3], names[4]])), write("p3.html", preview_square_3())]
    outs = [COVER_PNG] + PREVIEW_PNGS
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, outs)])
    up, tj = listing_text()
    with open(UPLOAD, "w") as f:
        f.write(up)
    with open(TPT_JSON, "w") as f:
        json.dump(tj, f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")


# ------------------------------------------------------------------ listing text
# what each response page contains, counted from the rendered pages by --check (page -> {data-f kind: count})
EXPECT = {2: {"fm": 6}, 3: {"fm": 7}, 4: {"theme": 1, "var": 4, "cb": 24}, 5: {"tl": 2, "cell": 40, "tb": 10}, 6: {"tw": 9}, 7: {"graph": 1, "row": 5, "col": NCOLS - 1, "rowlabel": 6},
          8: {"graph": 1, "row": 5, "col": NCOLS - 1, "rowlabel": 6, "hairkey": 1}, 9: {"drow": 6}, 10: {"mw": 24, "cb": 24, "mrow": 3}, 11: {"stage": 4, "en": 20},
          12: {"sec": 4, "starter": 4}, 1: {"snap": 4}}
SECTIONS = [("Cover", 1), ("Teacher page with a choose-a-recording guide", 1), ("Journal title page", 1), ("Vocabulary page", 1),
            ("Response pages", NR), ("Sharing page", 1), ("Self-reflection page", 1), ("Rubric", 1), ("Terms of use and thank-you page", 1)]


def listing_text():
    ids = ", ".join(t[0].lower() for t in TEMPO[:-1]) + f" and {TEMPO[-1][0].lower()}"
    desc = f"""Looking for a listening journal that works with ANY recording? Music Listening Journal: Form and Mood gives you {NR} reusable response pages where students map the form, name the tempo, graph the dynamics and explain the mood, with evidence from the music. Grades {GRADES_TXT}.

YOU CHOOSE THE MUSIC
No recording, audio or link is included or required. Print the pages, choose a recording (a class or school ensemble recording works) and play it one to three times. The teacher page has a "choose a recording" guide that suggests categories of music for each page, never specific pieces.

THE {NR} RESPONSE PAGES
1. Listening Snapshot: a first listen, with one box each for form, tempo, dynamics and mood ({EXPECT[1]["snap"]} boxes)
2. Form Map: AB and ABA: {EXPECT[2]["fm"]} blank form-map boxes, with AB and ABA examples
3. Form Map: Rondo: {EXPECT[3]["fm"]} blank form-map boxes, with ABACA and ABACABA examples
4. Form Map: Theme and Variations: a theme box and {EXPECT[4]["var"]} variation boxes, each with a "what changed" checklist
5. Form Timeline: two timelines of {EXPECT[5]["cell"] // 2} equal cells and a section-lengths table
6. Tempo Word Bank: {ids}, plus accelerando, ritardando and a tempo, and a beats-per-minute count
7. Tempo Graph: a graph with {EXPECT[7]["rowlabel"]} tempo rows and {NCOLS} time columns to draw the tempo over time
8. Dynamics Graph: a graph with {EXPECT[8]["rowlabel"]} dynamics rows (pp to ff, drawn with music symbols) and {NCOLS} time columns, plus a crescendo and decrescendo hairpin key
9. Dynamics Detective: {EXPECT[9]["drow"]} rows: circle the dynamic, circle the change, say how you can tell
10. Mood Word Bank: {EXPECT[10]["mw"]} mood words and {EXPECT[10]["mrow"]} boxes for a mood word, the clue and the evidence
11. Mood Over Time: {EXPECT[11]["stage"]} stages (beginning, middle, later, ending) with a mood word, an energy level and evidence
12. Put It All Together: form, tempo, dynamics and mood answers with evidence, and four sentence starters

ALSO INCLUDED
A journal title page with a contents list, a vocabulary page (form, tempo, dynamics, mood), a sharing page for partners, a self-reflection page, a rubric with 5 criteria and 4 levels, and the terms of use.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
""" + "\n".join(f"\u2022 {n} ({c} page{'s' if c != 1 else ''})" for n, c in SECTIONS) + f"""
Total: {TOTAL_PAGES} pages.

HOW IT WORKS
Print the pages you need and choose a recording. Students respond with a pencil. There are no answer keys, because every page responds to the music you choose. Not every piece has every feature, so use the pages that fit (skip the rondo page if the piece is not a rondo). Prints in black and white.

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this resource.
Follow the Hudson Beat store for new music resources.
"""
    up = f"""# UPLOAD: {LISTING_TITLE} (TpT 187)

These fields follow the order of TpT's "Add a resource" form. Evergreen item: list any time.
Differs from 071 (Listening Journal and Glyphs: general prompts and glyph stamps), 132 (Instrument Spotting: instrument checklist and timeline) and 173 (Carnival of the Animals: a unit built on one named work): this one is for any recording and focuses on form maps, tempo, dynamics graphs and mood evidence.

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL_PAGES} pages, US Letter.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 x 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages (cover, teacher page {P_TEACH}, response 3 page {p_r(3)}, response 8 page {p_r(8)}).

## 1. Title

```
{LISTING_TITLE}
```
({len(LISTING_TITLE)} characters; the limit is 80.) Search phrase first, no seasonal words.

## 2. Description

```
{desc}```

## 3. Grades

TpT allows only 4 grade levels, so the form gets 4th, 5th, 7th and 8th. The title and description say grades {GRADES_TXT}.

## 4. Subjects and tags

- Subjects: {", ".join(SUBJECTS)}
- Tags: {", ".join(TAGS)}

## 5. Page count by section (totals {TOTAL_PAGES})

""" + "\n".join(f"- {n}: {c}" for n, c in SECTIONS) + f"""
- Total: {TOTAL_PAGES}

## 6. Standards

None cited by code. The teacher page names the Responding processes of the National Core Arts Standards for music (MU:Re7.1 and MU:Re8.1) in general terms and asks teachers to match them to their own curriculum.

## 7. Price

**${PRICE}** ({TOTAL_PAGES}-page classroom single; the owner asked for $4).

## 8. Before you click publish

- Evergreen: no season check needed.
- Repertoire-free: no recording, composer or work is named or included; the teacher picks the music (teacher page lists categories only). Print and choose a recording: this is not a no-prep resource.
- Art: every graph, form map, word bank and the dynamics symbols (Bravura) are drawn in code. No pictures of instruments, people or animals, no AI art, no audio.
- No answer keys: every page is a response page.
- Open owner question: logo beside HUDSON BEAT (see tpt/STYLE.md).
"""
    tj = {"price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
          "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS, "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Not Included",
          "files": {"product": os.path.basename(PDF), "preview": os.path.basename(PREVIEW_PDF), "thumb1": "cover.png",
                    "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"}}
    return up, tj


# ------------------------------------------------------------------ checks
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
        const els = [...document.querySelectorAll('.chk')];
        for (const e of els) {
          const r = R(e); const edge = e.dataset.edge;
          if (!edge && (r.left < 24 || r.right > 976 || r.top < 12 || r.bottom > 976)) errs.push('too close to the image edge: ' + name(e) + ' ' + [r.left, r.top, r.right, r.bottom].map(v => Math.round(v)).join(','));
          if (e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).display !== 'inline') errs.push('text wider than its box: ' + name(e));
          if (e.scrollHeight > e.clientHeight + 1 && /(shot|card|hero|blk|lvrow|gridc)/.test(e.className)) errs.push('content taller than its box: ' + name(e));
          for (const img of e.querySelectorAll('img')) { const ir = R(img); const er = R(e); if (ir.bottom > er.bottom + 0.5 || ir.right > er.right + 0.5 || img.naturalWidth === 0) errs.push('image cut by its frame: ' + name(e)); }
        }
        for (let i = 0; i < els.length; i++) for (let k = i + 1; k < els.length; k++) {
          const a = els[i], b = els[k]; if (a.contains(b) || b.contains(a)) continue;
          const g = gap(R(a), R(b)); if (g < 10) errs.push('elements closer than 10px (' + Math.round(g) + '): ' + name(a) + ' | ' + name(b));
        }
        for (const p of els) for (const c of els) { if (p !== c && p.contains(c)) { const pr = R(p), cr = R(c); const m = Math.min(cr.left - pr.left, pr.right - cr.right, cr.top - pr.top, pr.bottom - cr.bottom); if (m < 14) errs.push('child has less than 14px padding inside its parent (' + Math.round(m) + '): ' + name(c) + ' in ' + name(p)); } }
        for (const s of document.querySelectorAll('svg')) { const r = R(s); const par = s.parentElement ? R(s.parentElement) : r; if (r.right > par.right + 0.5 || r.left < par.left - 0.5) errs.push('svg wider than its parent'); }
        const mk = document.querySelector('.cover .mock'); if (mk) { const r = R(mk), c = R(document.querySelector('.cover .card')); if (r.right > c.right || r.bottom > c.bottom || r.top < c.top) errs.push('mock-up leaves the card'); }
      } else {
        const pgs = [...document.querySelectorAll('.page')];
        for (const pg of pgs) {
          const pr = R(pg); const pn = 1 + pgs.indexOf(pg);
          if (pg.scrollHeight > pg.clientHeight + 1) errs.push('page content overflows (page ' + pn + ' ' + pg.dataset.kind + '): ' + (pg.scrollHeight - pg.clientHeight) + 'px');
          const kids = [...pg.children].filter(c => !c.classList.contains('wm'));
          for (let i = 1; i < kids.length; i++) if (R(kids[i]).top < R(kids[i - 1]).bottom - 0.5) errs.push('overlap between blocks on page ' + pn + ': ' + name(kids[i - 1]) + ' | ' + name(kids[i]));
          const f = pg.querySelector('.foot'); if (f && R(f).bottom > pr.bottom - 0.3 * 96 + 2) errs.push('footer too low on page ' + pn);
          for (const s of pg.querySelectorAll('svg.gr')) { const r = R(s); if (r.left < pr.left + 0.45 * 96 || r.right > pr.right - 0.45 * 96) errs.push('drawing outside the page margins on page ' + pn); if (f && r.bottom > R(f).top - 3) errs.push('drawing runs into the footer on page ' + pn); }
          for (const e of pg.querySelectorAll('td, th, .tag, .top, li, p, .how')) { if (e.scrollWidth > e.clientWidth + 1) errs.push('text clipped on page ' + pn + ' in ' + name(e)); }
          for (const s of pg.querySelectorAll('svg text')) { const sr = R(s.ownerSVGElement); const r = R(s); if (r.right > sr.right + 1 || r.left < sr.left - 1) errs.push('svg text outside its drawing on page ' + pn + ': ' + name(s)); }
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


def text_of(html):
    t = re.sub(r"<style.*?</style>", " ", html, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", unescape(t))


def split_pages(html):
    parts = html.split('<section class="page')[1:]
    return ['<section class="page' + p.split("</section>")[0] for p in parts]


def group(html, kind, key=None):
    """All <g data-f="kind"...> groups of a page: returns list of (attrs dict, inner html)."""
    out = []
    for m in re.finditer(r'<g data-f="%s"([^>]*)>' % kind, html):
        depth, i = 1, m.end()
        while depth and i < len(html):
            a, b = html.find("<g", i), html.find("</g>", i)
            if b < 0:
                break
            if 0 <= a < b:
                depth += 1
                i = a + 2
            else:
                depth -= 1
                i = b + 4
        out.append((dict(re.findall(r'data-(\w+)="([^"]*)"', m.group(1))), html[m.end():i - 4]))
    return out


def svg_texts(inner):
    return [unescape(t) for t in re.findall(r"<text[^>]*>([^<]*)</text>", inner)]


def verify_resource(errs):
    html = open(os.path.join(BUILD, "resource.html")).read()
    pages = split_pages(html)
    kinds = ["cover", "teacher", "title", "vocab"] + ["resp"] * NR + ["share", "reflect", "rubric", "terms"]
    if len(pages) != TOTAL_PAGES:
        errs.append(f"{len(pages)} pages, expected {TOTAL_PAGES}")
        return None
    nresp = 0
    for i, pg in enumerate(pages):
        k = re.search(r'data-kind="(\w+)"', pg).group(1)
        pgn = int(re.search(r'data-pg="(\d+)"', pg).group(1))
        if k != kinds[i] or pgn != i + 1:
            errs.append(f"page {i + 1}: kind {k} pg {pgn}")
        if k == "resp":
            nresp += 1
            n = int(re.search(r'data-r="(\d+)"', pg).group(1))
            if n != i + 1 - P_R0 + 1 or p_r(n) != i + 1:
                errs.append(f"response number {n} on page {i + 1}")
            if f"Response {n} of {NR} \u00b7 Page {i + 1}" not in unescape(pg):
                errs.append(f"footer of response {n}")
            if RESP[n][0].lower() not in text_of(pg).lower().replace("  ", " "):
                errs.append(f"title of response {n} missing")
            cnt = Counter(re.findall(r'data-f="(\w+)"', pg))
            for kk, v in EXPECT.get(n, {}).items():
                if cnt[kk] != v:
                    errs.append(f"response {n}: {cnt[kk]} x {kk}, listing says {v}")
            nums = [int(g_[0]["n"]) for g_ in group(pg, "fm")]
            if nums != list(range(1, len(nums) + 1)):
                errs.append(f"response {n}: form boxes not numbered 1..k")
    if nresp != NR:
        errs.append(f"{nresp} response pages, expected {NR}")
    pgs = {i + 1: pg for i, pg in enumerate(pages)}
    full = "".join(pages)

    # every printed example form map is internally consistent (and the claim text beside it is true)
    refs = 0
    for pn in (p_r(2), p_r(3)):
        pg = pgs[pn]
        for attrs, inner in group(pg, "ref"):
            seq = "".join(a["letter"] for a, _ in group(inner, "refbox"))
            refs += 1
            if seq != FORM_PATTERNS[attrs["pat"]] or not valid_form(seq):
                errs.append(f"example form map {attrs['pat']} shows {seq}")
            idx = [int(a["i"]) for a, _ in group(inner, "refbox")]
            if idx != list(range(len(seq))):
                errs.append("example box order")
        for m in re.finditer(r"(ABA|ABACABA|ABACA|AB): ([^<]*)", pg):
            pass
    t3 = text_of(pgs[p_r(3)])
    for seq in ("ABACA", "ABACABA"):
        m = re.search(seq + r": A is heard (\d+) times", t3)
        if not m or int(m.group(1)) != seq.count("A"):
            errs.append(f"rondo example {seq}: A count claim wrong")
    t2 = text_of(pgs[p_r(2)])
    if "AB (binary form): two different sections" not in t2 or "ABA (ternary form): A, then a different B, then A comes back" not in t2:
        errs.append("AB/ABA example labels")
    if refs != 4:
        errs.append(f"{refs} example maps, expected 4")

    # tempo cards (response 6) and graph labels (response 7)
    cards = group(pgs[p_r(6)], "tw")
    want = TEMPO + TEMPO_CHANGE
    if [(a["word"], a["mean"]) for a, _ in cards] != want:
        errs.append("tempo cards differ from the tempo table")
    for (a, inner), (wd, mean) in zip(cards, want):
        tx = svg_texts(inner)
        if tx[0] != wd.upper() or " ".join(tx[1:]) != mean:
            errs.append(f"tempo card text for {wd}: {tx}")
    rl = [a["word"] for a, _ in group(pgs[p_r(7)], "rowlabel")]
    if rl != [t[0] for t in TEMPO][::-1]:
        errs.append(f"tempo graph rows {rl}")
    # vocabulary page tables
    v = pgs[P_VOCAB]
    tt = re.search(r'<table data-table="tempo">(.*?)</table>', v, re.S).group(1)
    if re.findall(r"<td><b>(.*?)</b></td><td>(.*?)</td>", tt) != TEMPO:
        errs.append("vocabulary tempo table")
    tc = re.search(r'<table data-table="tempochange">(.*?)</table>', v, re.S).group(1)
    if re.findall(r"<td><b>(.*?)</b></td><td>(.*?)</td>", tc) != TEMPO_CHANGE:
        errs.append("vocabulary tempo-change table")
    rows = re.findall(r'<tr data-dyn="(\w+)"><td class="c"><span class="bv" data-cp="(\w+)">.*?</span></td><td><b>(.*?)</b></td><td>(.*?)</td></tr>', v)
    if [(m_, int(c, 16), n_, d_) for m_, c, n_, d_ in rows] != DYN:
        errs.append("vocabulary dynamics table")
    for key, cp in (("cresc", HAIR_CRESC), ("decresc", HAIR_DECR)):
        m = re.search(r'<tr data-hair="%s"><td class="c"><span class="bv" data-cp="(\w+)">' % key, v)
        if not m or int(m.group(1), 16) != cp:
            errs.append(f"vocabulary hairpin {key}")
    if "gradually louder" not in v or "gradually softer" not in v:
        errs.append("hairpin meanings")
    # every dynamics glyph anywhere is the right symbol for its label
    ndyn = 0
    for m in re.finditer(r'data-cp="(\w+)"[^>]*data-dyn="(\w+)"|data-dyn="(\w+)"[^>]*data-cp="(\w+)"', full):
        cp, mk = (m.group(1), m.group(2)) if m.group(1) else (m.group(4), m.group(3))
        ndyn += 1
        if int(cp, 16) != {d[0]: d[1] for d in DYN}[mk]:
            errs.append(f"dynamic glyph {cp} labelled {mk}")
    for m in re.finditer(r'data-cp="(\w+)"[^>]*data-hair="(\w+)"', full):
        if int(m.group(1), 16) != {"cresc": HAIR_CRESC, "decresc": HAIR_DECR}[m.group(2)]:
            errs.append(f"hairpin glyph {m.group(1)} labelled {m.group(2)}")
    # dynamics graph (response 8): rows loudest to quietest with the right name beside each symbol
    g8 = group(pgs[p_r(8)], "rowlabel")
    if [a["dyn"] for a, _ in g8] != [d[0] for d in DYN][::-1]:
        errs.append("dynamics graph rows")
    for (a, inner), d in zip(g8, DYN[::-1]):
        if svg_texts(inner) != [d[2]] and svg_texts(inner)[-1:] != [d[2]]:
            errs.append(f"dynamics row label {a['dyn']}: {svg_texts(inner)}")
    # dynamics detective (response 9): six symbols per row in order, plus both hairpins, plus a symbols legend that matches the table
    for a, inner in group(pgs[p_r(9)], "drow"):
        mk = re.findall(r'data-dyn="(\w+)"', inner)
        if mk != [d[0] for d in DYN]:
            errs.append(f"detective row {a['n']} symbols {mk}")
        if re.findall(r'data-hair="(\w+)"', inner) != ["cresc", "decresc"]:
            errs.append(f"detective row {a['n']} hairpins")
    t9 = text_of(pgs[p_r(9)])
    for mk, cp, name, mean in DYN:
        if f"{name}: {mean}" not in t9:
            errs.append(f"detective legend lacks {name}: {mean}")
    if "gradually louder" not in t9 or "gradually softer" not in t9:
        errs.append("detective hairpin legend")
    # mood bank
    mw = [a["word"] for a, _ in group(pgs[p_r(10)], "mw")]
    if mw != MOODS or any(svg_texts(inner) != [a["word"]] for a, inner in group(pgs[p_r(10)], "mw")):
        errs.append("mood words")
    # tables: teacher page and journal title page list the pages truly
    for pn, tag in ((P_TEACH, "resp"), (P_TITLE, "toc")):
        tab = re.search(r'<table data-table="%s">(.*?)</table>' % tag, pgs[pn], re.S).group(1)
        rows = re.findall(r'<tr data-r="(\d+)"><td class="c">(?:<b>)?\d+(?:</b>)?</td><td>(.*?)</td><td>(.*?)</td><td class="c">(\d+)</td></tr>', tab)
        if len(rows) != NR:
            errs.append(f"page {pn} table has {len(rows)} rows")
        for n, ti, fo, pgno in rows:
            n, pgno = int(n), int(pgno)
            if unescape(ti) != RESP[n][0] or fo != RESP[n][1] or pgno != p_r(n):
                errs.append(f"page {pn} table row {n} wrong")
            if f'data-r="{n}" data-pg="{pgno}"' not in pages[pgno - 1]:
                errs.append(f"page {pn} table row {n}: page {pgno} is not response {n}")
    # cross references by name
    want_pg = {"journal title page": P_TITLE, "vocabulary page": P_VOCAB, "sharing page": P_SHARE, "self-reflection page": P_REFLECT, "rubric": P_RUBRIC}
    nref = 0
    for i, pg in enumerate(pages):
        t = text_of(pg)
        for m in re.finditer(r"(journal title page|vocabulary page|sharing page|self-reflection page|rubric) \((?:page )?(\d+)\)", t):
            nref += 1
            if want_pg[m.group(1)] != int(m.group(2)):
                errs.append(f"page {i + 1}: {m.group(1)} is on page {want_pg[m.group(1)]}, text says {m.group(2)}")
        for m in re.finditer(r"Response (\d+) \(page (\d+)\)", t):
            nref += 1
            if p_r(int(m.group(1))) != int(m.group(2)):
                errs.append(f"page {i + 1}: Response {m.group(1)} page")
    tp = text_of(pgs[P_TERMS])
    for must in (f"pages {P_R0}{EN}{p_r(NR)} the {NR} response pages", f"page {P_SHARE} sharing page", f"page {P_RUBRIC} rubric", f"page {P_TERMS} these terms",
                 f"page {P_VOCAB} vocabulary", f"page {P_TITLE} journal title page", f"page {P_TEACH} teacher page"):
        if must not in tp:
            errs.append(f"terms page lacks {must!r}")
    for kind, page_no in (("share", P_SHARE), ("reflect", P_REFLECT), ("rubric", P_RUBRIC), ("terms", P_TERMS), ("vocab", P_VOCAB), ("title", P_TITLE), ("teacher", P_TEACH)):
        if f'data-kind="{kind}" data-pg="{page_no}"' not in pages[page_no - 1]:
            errs.append(f"{kind} is not on page {page_no}")
    # sharing, reflection and rubric
    if len(group(pgs[P_SHARE], "srow")) != 4 or [a["topic"] for a, _ in group(pgs[P_SHARE], "srow")] != ["FORM", "TEMPO", "DYNAMICS", "MOOD"]:
        errs.append("sharing page rows")
    if len(group(pgs[P_REFLECT], "skill")) != 5 or pgs[P_REFLECT].count("<circle") != 20:
        errs.append("reflection page: 5 statements x 4 circles")
    rub = re.search(r'data-table="rubric">(.*?)</table>', pgs[P_RUBRIC], re.S).group(1)
    if len(re.findall(r"<tr data-crit", rub)) != 5 or len(re.findall(r'<td class="k">', rub)) != 5 or "/ 20" not in text_of(pgs[P_RUBRIC]) or len(RUBRIC) * 4 != 20:
        errs.append("rubric: 5 criteria, 20 points")
    for row in re.findall(r"<tr data-crit.*?</tr>", rub, re.S):
        if len(re.findall(r"<td", row)) != 5:
            errs.append("rubric row not 5 cells")
    # no claims the product cannot back
    low = text_of(full).lower()
    for bad in ("no prep", "no-prep", "answer key included", "keys included", "classroom-tested", "hand-checked", "handmade", "ai tools"):
        if bad in low:
            errs.append(f"forbidden claim in the pages: {bad}")
    if "no answer keys" not in low or "no recording, audio or link is included or required" not in low:
        errs.append("teacher page honesty statements")
    for forbid in (".mp3", "http", "www."):
        if forbid in low:
            errs.append(f"link or audio mention in the pages: {forbid}")
    return {"nref": nref, "ndyn": ndyn, "refs": refs}


def verify_listing(errs, res):
    up = open(UPLOAD).read()
    desc = re.search(r"## 2\. Description\n\n```\n(.*?)```", up, re.S).group(1)
    t = re.search(r"## 1\. Title\n\n```\n(.*?)\n```", up, re.S).group(1)
    if t != LISTING_TITLE or len(t) > 80:
        errs.append("title")
    for must in (f"{NR} reusable response pages", f"({TOTAL_PAGES} pages, PDF", f"Total: {TOTAL_PAGES} pages", "No recording, audio or link is included or required",
                 "choose a recording", "There are no answer keys", "Please leave a rating", "Follow the Hudson Beat store",
                 f"{EXPECT[2]['fm']} blank form-map boxes", f"{EXPECT[3]['fm']} blank form-map boxes", f"a theme box and {EXPECT[4]['var']} variation boxes",
                 f"{EXPECT[10]['mw']} mood words", f"{EXPECT[11]['stage']} stages", "5 criteria and 4 levels", "largo, adagio, andante, moderato, allegro and presto"):
        if must not in desc:
            errs.append(f"description lacks {must!r}")
    for bad in ("no prep", "no-prep", "answer keys included", "ai "):
        if bad in desc.lower():
            errs.append(f"description claims {bad!r}")
    for n in range(1, NR + 1):
        if f"{n}. {RESP[n][0]}" not in desc:
            errs.append(f"description lacks response {n} title")
    secs = re.findall(r"^- (.*?): (\d+)$", up.split("## 5.")[1].split("## 6.")[0], re.M)
    total = [int(c) for n, c in secs if n == "Total"]
    parts = sum(int(c) for n, c in secs if n != "Total")
    if total != [TOTAL_PAGES] or parts != TOTAL_PAGES:
        errs.append(f"page count by section {parts} vs total {total}")
    dparts = sum(int(x) for x in re.findall(r"\((\d+) pages?\)", desc.split("WHAT'S INCLUDED")[1]))
    if dparts != TOTAL_PAGES:
        errs.append(f"description sections add to {dparts}")
    tj = json.load(open(TPT_JSON))
    tags = json.load(open(os.path.join(TPT, "TAG-OPTIONS.json")))["options"]
    subs = json.load(open(os.path.join(TPT, "SUBJECT-OPTIONS.json")))
    subs = subs if isinstance(subs, list) else subs.get("options", [])
    for x in tj["tags"]:
        if x not in tags:
            errs.append(f"tag {x} not an option")
    for x in tj["subjects"]:
        if x not in subs:
            errs.append(f"subject {x} not an option")
    if len(tj["grades"]) > 4 or tj["pages"] != TOTAL_PAGES or float(tj["price"]) != 4.0:
        errs.append("tpt.json fields")
    if not LISTING_TITLE.lower().startswith("music listening journal"):
        errs.append("search phrase not first")


def verify_files(res):
    errs = []
    from pypdf import PdfReader
    for pth, n in ((PDF, TOTAL_PAGES), (PREVIEW_PDF, 4)):
        r = PdfReader(pth)
        if len(r.pages) != n:
            errs.append(f"{os.path.basename(pth)} has {len(r.pages)} pages, expected {n}")
        for pg in r.pages:
            if abs(float(pg.mediabox.width) - 612) > 1 or abs(float(pg.mediabox.height) - 792) > 1:
                errs.append("page size is not US Letter")
                break
        if not list(r.pages[0].images):
            errs.append(f"{os.path.basename(pth)}: page 1 shows no mock-up image")
        out = subprocess.run(["pdffonts", pth], capture_output=True, text=True).stdout.splitlines()[2:]
        for line in out:
            if line.split()[-5] != "yes":
                errs.append(f"font not embedded: {line.split()[0]}")
    from PIL import Image
    for pth in [COVER_PNG] + PREVIEW_PNGS:
        if Image.open(pth).size != (2000, 2000):
            errs.append(f"{pth} is not 2000x2000")
    p2 = text_of(open(os.path.join(BUILD, "p2.html")).read())
    m = re.findall(r"Response (\d+) \(page (\d+)\) ([A-Za-z: ]+?)(?= Response|\s*FORM|$)", p2)
    if [(int(a), int(b)) for a, b, _ in m] != [(3, p_r(3)), (8, p_r(8))]:
        errs.append(f"preview 2 labels: {m}")
    else:
        for (a, b, label), want in zip(m, ("Form map: rondo", "Dynamics graph")):
            if want.lower() not in label.lower() and want.lower() not in p2.lower():
                errs.append("preview 2 sublabels")
    if RESP[3][0] != "Form Map: Rondo" or RESP[8][0] != "Dynamics Graph":
        errs.append("preview 2 shows the wrong responses")
    p1 = text_of(open(os.path.join(BUILD, "p1.html")).read())
    for must in (f"{NR} response pages", f"{TOTAL_PAGES} pages", f"Grades {GRADES_TXT}", "Teacher page", "Vocabulary", "Journal title page", "rubric", "sharing page"):
        if must.lower() not in p1.lower():
            errs.append(f"preview 1 lacks {must}")
    p3 = open(os.path.join(BUILD, "p3.html")).read()
    if len(re.findall(r'class="gridc chk"', p3)) != NR:
        errs.append("preview 3 grid count")
    for n in range(1, NR + 1):
        if f"Page {p_r(n)}</div>" not in p3 or escape(RESP[n][0]) not in p3 or f'<span class="gn">{n}</span><span class="gf">{RESP[n][1]}</span>' not in p3:
            errs.append(f"preview 3 card {n}")
    cvh = open(os.path.join(BUILD, "cover.html")).read()
    cv = text_of(cvh)
    for must in (f"{NR} RESPONSE PAGES", f"{TOTAL_PAGES} PAGES", f"GRADES {GRADES_TXT}", "MUSIC LISTENING JOURNAL", "FORM AND MOOD", "ANY RECORDING", "FORM MAP: ABA"):
        if must.lower() not in cv.lower():
            errs.append(f"cover lacks {must}")
    if [a["letter"] for a, _ in group(cvh, "coverbox")] != list("ABA") or not valid_form("ABA"):
        errs.append("cover form map is not ABA")
    cp_ok = {d[0]: d[1] for d in DYN}
    for m in re.finditer(r'data-cp="(\w+)"[^>]*data-dyn="(\w+)"', cvh):
        if int(m.group(1), 16) != cp_ok[m.group(2)]:
            errs.append("cover dynamic glyph")
    if re.findall(r'data-dyn="(\w+)"', cvh) != ["p", "f", "p"] or re.findall(r'data-hair="(\w+)"', cvh) != ["cresc", "decresc"]:
        errs.append("cover dynamics curve labels (p, hairpin up, f, hairpin down, p)")
    for bad in ("no prep", "answer key", "keys included"):
        if bad in cv.lower():
            errs.append(f"cover claims {bad}")
    return errs


def regenerate_all():
    """Rebuild every page and square in memory (collecting geometry errors) and return the texts for the stale check."""
    del GEO_ERRS[:]
    mock = f"sh{len(SHOT_LIST) + 1}.png"
    names = [f"sh{i}.png" for i in range(1, len(SHOT_LIST) + 1)]
    texts = {"shots.html": html_doc(shot_pages(), "shots"),
             "preview.html": html_doc(preview_pages(mock), "Preview"),
             "resource.html": html_doc(full_pages(mock), TITLE),
             "cover.html": cover_square(mock),
             "p1.html": preview_square_1(names[:3]),
             "p2.html": preview_square_2(names[3:5]),
             "p3.html": preview_square_3()}
    return texts


def check():
    errs = verify_data()
    texts = regenerate_all()
    errs += sorted(set(GEO_ERRS))
    for name, t in texts.items():
        p = os.path.join(BUILD, name)
        if not os.path.exists(p) or open(p).read() != t:
            errs.append(f"build/{name} is stale or missing: run gen.py")
    for html, out in (("cover.html", COVER_PNG), ("p1.html", PREVIEW_PNGS[0]), ("p2.html", PREVIEW_PNGS[1]), ("p3.html", PREVIEW_PNGS[2]), ("resource.html", PDF), ("preview.html", PREVIEW_PDF)):
        a = os.path.join(BUILD, html)
        if os.path.exists(a) and os.path.exists(out) and os.path.getmtime(out) + 2 < os.path.getmtime(a):
            errs.append(f"{os.path.basename(out)} is older than build/{html}: stale raster")
    mk = os.path.join(BUILD, f"sh{len(SHOT_LIST) + 1}.png")
    if not os.path.exists(mk) or os.path.getmtime(mk) + 2 < os.path.getmtime(os.path.join(BUILD, "shots.html")):
        errs.append("mock-up image missing or older than shots.html")
    res = None
    if not errs:
        res = verify_resource(errs)
        if res:
            verify_listing(errs, res)
            errs += verify_files(res)
            errs += layout_check()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        print(f"({len(errs)} problems)")
        sys.exit(1)
    print(f"CHECK OK: {TOTAL_PAGES} pages, {NR} response pages; counts of form-map boxes, graph rows/columns, word-bank words, table rows, checkboxes and circles match the listing; "
          f"{res['refs']} example form maps consistent; every tempo card, {res['ndyn']} dynamics glyphs on pages and cover, hairpins and mood words checked against their meanings; "
          f"{res['nref']} page cross-references true; no text closer than {GAP} pt to a line, box or other text in any drawing; "
          f"PDFs {TOTAL_PAGES}/4 Letter pages with page-1 mock-up, fonts embedded; images 2000x2000; layout ok; rasters fresh.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
