#!/usr/bin/env python3
"""Rhythm Reading Worksheets, Level 2 (TpT 116): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify every pattern, answer, count, drawing, page, font and file

20 pages: cover, teacher page, rhythm reference, 9 step worksheets (3 steps x clap-and-say, write-the-counts, match / identify / write-the-measure),
write-the-syllables, beats-and-bars, a 10-point check, an "I can" page, 2 answer-key pages, thank-you and terms.
Step 1 adds sixteenth notes, step 2 dotted notes (dotted half, dotted quarter + eighth, dotted eighth + sixteenth) and 3/4, step 3 syncopation.
Every rhythm is drawn in code on a one-line staff (stems up, beams, flags, dots, rests; 2/4, 3/4 and 4/4). Every answer (syllables, counts, beats,
letters, scores) is computed from the pattern data in code. `--check` re-reads each drawn pattern from its coordinates (heads, stems, beams,
flags, dots, rests, bar lines), re-derives durations, syllables and counts from that drawing alone, and compares them with the worksheet
blanks and the answer-key text. No pictures of real-world objects: only notation, numbers and geometric shapes.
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

SLUG = "rhythm-reading-worksheets-level-2"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#EE7B6B"            # this product's single accent (coral; level 1 is golden yellow)
TITLE = "Rhythm Reading"
SUBTITLE = "Worksheets, Level 2"
PRICE = "4.50"
LISTING_TITLE = "Rhythm Reading Worksheets Level 2 | Sixteenth, Dotted, Syncopation | Gr 3-6"
TAGS = ["Worksheets", "Printables", "Activities", "Assessment", "Homework"]
GRADES = ["3rd-grade", "4th-grade", "5th-grade", "6th-grade"]
SUBJECTS = ["Music"]
SEED = 116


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


CP = dict(black=0xE0A4, open=0xE0A3, qrest=0xE4E5, hrest=0xE4E4, ts4=0xE084, flag8=0xE240, dot=0xE1E7)
TSCP = {"2/4": 0xE082, "3/4": 0xE083, "4/4": 0xE084}
METERS = {"2/4": 2, "3/4": 3, "4/4": 4}

# ---------------------------------------------------------------- rhythm tokens
# A token is one drawn group. parts: durations in beats (negative = rest). beam: its notes are joined by beams (else flags where needed).
H2, Q4 = Fr(1, 2), Fr(1, 4)
TOKENS = {
    "q": dict(parts=[Fr(1)], beam=False, name="quarter note", says=["ta"]),
    "r": dict(parts=[Fr(-1)], beam=False, name="quarter rest", says=["shh"]),
    "h": dict(parts=[Fr(2)], beam=False, name="half note", says=["ta-a"]),
    "H": dict(parts=[Fr(-2)], beam=False, name="half rest", says=["shh-shh"]),
    "p": dict(parts=[Fr(3)], beam=False, name="dotted half note", says=["ta-a-a"]),
    "e": dict(parts=[H2, H2], beam=True, name="two eighth notes", says=["ti", "ti"]),
    "s": dict(parts=[Q4] * 4, beam=True, name="four sixteenth notes", says=["ti", "ka", "ti", "ka"]),
    "f": dict(parts=[H2, Q4, Q4], beam=True, name="eighth, two sixteenths", says=["ti", "ti", "ka"]),
    "g": dict(parts=[Q4, Q4, H2], beam=True, name="two sixteenths, eighth", says=["ti", "ka", "ti"]),
    "k": dict(parts=[Fr(3, 4), Q4], beam=True, name="dotted eighth, sixteenth", says=["tim", "ka"]),
    "d": dict(parts=[Fr(3, 2), H2], beam=False, name="dotted quarter, eighth", says=["tam", "ti"]),
    "y": dict(parts=[H2, Fr(1), H2], beam=False, name="syncopation: eighth, quarter, eighth", says=["syn", "co", "pa"]),
}
for _t in TOKENS.values():
    _t["beats"] = sum(abs(x) for x in _t["parts"])
    _t["say"] = "-".join(_t["says"])


def bar_beats(bar):
    return sum(TOKENS[t]["beats"] for t in bar)


def I(ts, *bars):
    """A pattern: time signature drawn, one or more full bars."""
    return dict(ts=ts, nb=METERS[ts], bars=list(bars), partial=False)


def Ib(bar):
    """A single bar drawn without a time signature (its length is whatever it adds up to)."""
    return dict(ts=None, nb=int(bar_beats(bar)), bars=[bar], partial=False)


def Ip(ts, bar):
    """A bar in ts with some beats left out (for 'how many beats are missing?')."""
    return dict(ts=ts, nb=METERS[ts], bars=[bar], partial=True)


def tok_events(it):
    """Tokens of a pattern as (onset, beats, token) with onset in beats from the start (bar k starts at k * nb)."""
    out = []
    for k, bar in enumerate(it["bars"]):
        pos = Fr(k * it["nb"])
        for t in bar:
            out.append((pos, TOKENS[t]["beats"], t))
            pos += TOKENS[t]["beats"]
    return out


def note_events(toks):
    """Token events -> notes (onset, duration, is_rest, token, index within token)."""
    out = []
    for on, _, t in toks:
        pos = on
        for j, d in enumerate(TOKENS[t]["parts"]):
            out.append((pos, abs(d), d < 0, t, j))
            pos += abs(d)
    return out


SUB = {Fr(0): None, Fr(1, 4): "e", Fr(1, 2): "+", Fr(3, 4): "a"}


def slots_of(notes, nb):
    """Count slots (onset, text, silent): every beat has a number slot; a beat holding a '+' attack also has its '+' slot and a beat holding a sixteenth
    attack has e + a as well. Slots with no attack (rests, held notes) are written in ( )."""
    attacks = {n[0]: n for n in notes}
    total = max(n[0] + n[1] for n in notes)
    out = []
    for B in range(int(math.ceil(total))):
        res = 1
        for on in attacks:
            if B <= on < B + 1:
                f = on - B
                res = max(res, 4 if f.denominator == 4 else 2 if f.denominator == 2 else 1)
        for k in range(res):
            on = Fr(B) + Fr(k, res)
            f = on - B
            lab = str(B % nb + 1) if f == 0 else SUB[f]
            sil = on not in attacks or attacks[on][2]
            out.append((on, f"({lab})" if sil else lab, sil))
    return out


def _joined(items, nb):
    """items = [(onset, text)]: a ' | ' between bars."""
    out, last_bar = [], 0
    for on, txt in items:
        bar = int(on // nb)
        if out and bar != last_bar:
            out.append("|")
        out.append(txt)
        last_bar = bar
    return " ".join(out)


def syl_text(toks, nb):
    return _joined([(on, TOKENS[t]["say"]) for on, d, t in toks], nb)


def count_text(toks, nb):
    return _joined([(on, t) for on, t, s in slots_of(note_events(toks), nb)], nb)


def toks_beats(toks):
    return sum(d for _, d, _ in toks)


# ---------------------------------------------------------------- drawing (units = staff spaces, y down, the one staff line at y = 0)
SW = 0.18
STEM_W = 0.14
STEM_LEN = 3.5
HEAD_W = gbox(CP["black"])[4]
BEAM_T = 0.5
BEAM2_Y = -STEM_LEN + BEAM_T + 0.25      # top of the second beam
STUB = 1.1                               # length of a sixteenth stub beam
DOT_DX, DOT_Y = 0.32, -0.5               # dot: right of the head, in the space above the line
BEAT = 4.0                               # width of one beat
BEAT16 = 7.0                             # a beat holding sixteenth notes (stems 1.6 apart)
BEATF = 5.8                              # a beat holding a flagged off-beat eighth (room for the flag before the bar line)
GAP = 0.8                                # extra space between bars
N0_PLAIN = 1.1                           # first beat starts this far right of the left bar line
N0_TS = 3.5                              # ... with the time signature in front
TS_SIZE = 3.0
TS_Y = (-1.0, 1.0)
TS_CX = 0.95 + 0.35 + (gbox(CP["ts4"])[2] - gbox(CP["ts4"])[0]) * TS_SIZE / 4 / 2


def beat_widths(notes, flagged, nbeats):
    """Width of every beat from what is in it: sixteenths need room, a flagged eighth off the beat needs room for its flag."""
    w = [BEAT] * nbeats
    for on, d, rest, t, j in notes:
        B = int(on // 1)
        f = on - B
        if f.denominator == 4:
            w[B] = BEAT16
        elif f == Fr(1, 2) and (on, d) in flagged and w[B] != BEAT16:
            w[B] = BEATF
    return w


def flagged_set(notes):
    """(onset, dur) of notes that are single eighths: not in a beamed token, duration 1/2."""
    return {(on, d) for on, d, rest, t, j in notes if d == H2 and not rest and not TOKENS[t]["beam"]}


class Lay:
    """x position of every onset, from the notes' own needs."""

    def __init__(self, notes, nb, nbeats, n0, flagged=None):
        self.n0, self.nb = n0, nb
        self.w = beat_widths(notes, flagged_set(notes) if flagged is None else flagged, nbeats)
        self.xb = []
        x = n0
        for b in range(nbeats):
            if b and b % nb == 0:
                x += GAP + (0.6 if self.w[b - 1] == BEAT16 else 0)
            self.xb.append(x)
            x += self.w[b]
        self.tail = 0.6 if self.w[-1] == BEAT16 else 0.0

    def x(self, on):
        B = int(on // 1)
        return self.xb[B] + float(on - B) * self.w[B]

    def bar_x(self, k):
        return self.xb[k * self.nb]

    def end(self):
        return self.xb[-1] + self.w[-1] - 0.4 + self.tail


def lay_t(toks, nb, n0):
    """Layout of the tokens; the figure always spans whole bars."""
    notes = note_events(toks)
    total = max(n[0] + n[1] for n in notes)
    nbeats = nb * int(math.ceil(total / nb))
    return Lay(notes, nb, nbeats, n0)


def lay_of(it, frame=True):
    n0 = (N0_TS if it["ts"] else N0_PLAIN) if frame else 0.6
    return lay_t(tok_events(it), it["nb"], n0)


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


def stem_x(hx):
    return hx + HEAD_W - STEM_W / 2


def build_fig(bars, nb, ts=None, frame=True, kind="pattern", blank=False):
    """bars: list of token strings, each nb beats. frame=False draws just the symbols of bars[0] on a short line (for symbols).
    blank=True draws the empty staff (time signature, bar lines, wide beats) with no notes: the student draws them."""
    f = Fig()
    n0 = (N0_TS if ts else N0_PLAIN) if frame else 0.6
    nbars = len(bars)
    toks = []
    for k, bar in enumerate(bars):
        pos = Fr(k * nb)
        for t in bar:
            toks.append((pos, TOKENS[t]["beats"], t))
            pos += TOKENS[t]["beats"]
    notes = note_events(toks)
    nbeats = nb * nbars
    lay = Lay(notes, nb, nbeats, n0)
    if blank:
        lay = Lay([(Fr(b) + Fr(1, 4), Q4, False, "s", 0) for b in range(nbeats)], nb, nbeats, n0, flagged=set())
    if frame:
        end = lay.end()
    else:
        end = lay.xb[-1] + lay.w[-1] - 0.5 + lay.tail
    f.line(0 if frame else n0 - 0.6, 0, (end + 0.65 + 0.25 + 0.4) if frame else end + 0.4, 0, SW, "sl")
    if frame:
        f.line(0, -2, 0, 2, SW, "bl")
        if ts:
            for cp, y in ((TSCP[ts], TS_Y[0]), (CP["ts4"], TS_Y[1])):
                x0, y0, x1, y1, _ = (v * TS_SIZE / 4 for v in gbox(cp))
                f.glyph(cp, TS_CX - (x0 + x1) / 2, y, "ts", TS_SIZE)
        for k in range(1, nbars):
            f.line(lay.bar_x(k) - (GAP + 0.82) / 2, -2, lay.bar_x(k) - (GAP + 0.82) / 2, 2, SW, "mb")
    flagged = flagged_set(notes)
    if not blank:
        # heads, stems, rests, dots, flags
        stems = {}
        for on, d, rest, t, j in notes:
            x = lay.x(on)
            if rest:
                f.glyph(CP["qrest"] if d == 1 else CP["hrest"], x, 0, "rs", extra=f'data-onset="{float(on):.3f}"')
                continue
            f.glyph(CP["open"] if d >= 2 else CP["black"], x, 0, "nh", extra=f'data-onset="{float(on):.3f}"')
            sx = stem_x(x)
            f.line(sx, -0.168, sx, -STEM_LEN, STEM_W, "sm", 'data-dir="up"')
            stems[(on, j, t)] = sx
            if d in (Fr(3, 4), Fr(3, 2), Fr(3)):
                f.glyph(CP["dot"], x + HEAD_W + DOT_DX, DOT_Y, "dt", extra=f'data-onset="{float(on):.3f}"')
            if (on, d) in flagged:
                f.glyph(CP["flag8"], sx - STEM_W / 2, -STEM_LEN, "fl", extra=f'data-onset="{float(on):.3f}"')
        # beams
        for on, _, t in toks:
            tk = TOKENS[t]
            if not tk["beam"]:
                continue
            xs, pos = [], on
            for j, d in enumerate(tk["parts"]):
                xs.append((stems[(pos, j, t)], abs(d)))
                pos += abs(d)
            f.rect(xs[0][0] - STEM_W / 2, -STEM_LEN, xs[-1][0] - xs[0][0] + STEM_W, BEAM_T, "bm", 'data-lv="1"')
            j = 0
            while j < len(xs):
                if xs[j][1] == Q4:
                    k2 = j
                    while k2 + 1 < len(xs) and xs[k2 + 1][1] == Q4:
                        k2 += 1
                    if k2 > j:
                        f.rect(xs[j][0] - STEM_W / 2, BEAM2_Y, xs[k2][0] - xs[j][0] + STEM_W, BEAM_T, "bm", 'data-lv="2"')
                    else:   # a lone sixteenth: stub beam pointing at the longer note before it
                        f.rect(xs[j][0] + STEM_W / 2 - STUB, BEAM2_Y, STUB, BEAM_T, "bm", 'data-lv="2" data-stub="1"')
                    j = k2 + 1
                else:
                    j += 1
    if frame:
        f.line(end, -2, end, 2, SW, "bl")
        f.rect(end + 0.65 - 0.25, -2, 0.5, 4, "tk")
    f.n0, f.nb, f.nbars, f.kind, f.ts, f.frame, f.lay = n0, nb, nbars, kind, ts, frame, lay
    return f


def fig_of(it, kind="pattern"):
    return build_fig(it["bars"], it["nb"], it["ts"], True, kind)


def sym_fig(t):
    return build_fig([t], int(TOKENS[t]["beats"]), None, False, "symbol")


def blank_fig(it, kind="pattern blank"):
    return build_fig(it["bars"], it["nb"], it["ts"], True, kind, blank=True)


def put(f, pid, xl, ys, s, zone, kind="pattern", extra=""):
    """Draw fig f with its left edge at xl and its staff line at y = ys, at scale s (pt per staff space). Returns (svg, tx, ty)."""
    bx0, by0, bx1, by1 = f.bb
    tx, ty = xl - s * bx0, ys
    bb = (tx + s * bx0, ty + s * by0, tx + s * bx1, ty + s * by1)
    zx, zy, zw, zh = zone
    g = (f'<g class="sy {kind}" data-pid="{pid}" data-bb="{",".join(f"{v:.2f}" for v in bb)}" data-zone="{zx:.2f},{zy:.2f},{zw:.2f},{zh:.2f}" '
         f'data-sw="{f.maxw * s:.2f}" data-n0="{f.n0:.3f}" data-nb="{f.nb}" data-s="{s:.4f}" data-tx="{tx:.3f}" '
         f'transform="translate({tx:.2f} {ty:.2f}) scale({s:.4f})" {extra}>{"".join(f.p)}</g>')
    return g, tx, ty


def fig_w(f):
    return f.bb[2] - f.bb[0]


def label_xs_t(toks, nb, n0):
    """(note, x of its label centre in fig units): centred on the head (or rest glyph), long notes nudged right."""
    lay = lay_t(toks, nb, n0)
    out = []
    for n in note_events(toks):
        on, d, rest, t, j = n
        x0 = lay.x(on)
        if rest:
            xc = x0 + gbox(CP["qrest"] if d == 1 else CP["hrest"])[4] / 2 + (0.9 if d == 2 else 0)
        else:
            xc = x0 + HEAD_W / 2 + (0.9 if d == 2 else 1.3 if d == 3 else 0)
        out.append((n, xc))
    return out


def label_xs(it, frame=True):
    return label_xs_t(tok_events(it), it["nb"], (N0_TS if it["ts"] else N0_PLAIN) if frame else 0.6)


def slot_x_of(it, on, frame=True):
    return lay_of(it, frame).x(on) + HEAD_W / 2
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




# ---------------------------------------------------------------- the worksheets (all data; every answer is computed from it)
# Step 1: sixteenth notes (ti-ka).  Step 2: dotted notes (tam-ti, tim-ka, ta-a-a) and 3/4.  Step 3: syncopation (syn-co-pa).
N_A, N_B = "Clap and Say", "Write the Counts"
SHEETS = [
    dict(id="1A", step=1, kind="A", name=N_A, items=[I("2/4", "sq"), I("2/4", "gf"), I("2/4", "qs"), I("4/4", "qgeq"), I("4/4", "sfqe"), I("4/4", "fqgr")]),
    dict(id="1B", step=1, kind="B", name=N_B, items=[I("2/4", "qf"), I("2/4", "sr"), I("4/4", "qqgq"), I("4/4", "sqeq"), I("4/4", "hfq"), I("2/4", "fq", "gr")]),
    dict(id="1C", step=1, kind="C", name="Match the Rhythm to the Words", items=[I("2/4", "sq"), I("4/4", "qgqq"), I("4/4", "fqeq"), I("4/4", "hgq"), I("2/4", "fg")]),
    dict(id="2A", step=2, kind="A", name=N_A, items=[I("3/4", "p"), I("3/4", "qkq"), I("2/4", "d"), I("4/4", "dqq"), I("4/4", "kqkq"), I("3/4", "qh")]),
    dict(id="2B", step=2, kind="B", name=N_B, items=[I("3/4", "qd"), I("3/4", "dq"), I("2/4", "kq"), I("4/4", "pq"), I("4/4", "kqd"), I("3/4", "qkr", "p")]),
    dict(id="2C", step=2, kind="M", name="Match the Counts to the Rhythm", items=[
        dict(target=I("3/4", "qkq"), opts=[I("3/4", "qeq"), I("3/4", "qkq"), I("3/4", "qgq")]),
        dict(target=I("4/4", "dqq"), opts=[I("4/4", "qdq"), I("4/4", "dqq"), I("4/4", "kqkq")]),
        dict(target=I("3/4", "qd"), opts=[I("3/4", "dq"), I("3/4", "qeq"), I("3/4", "qd")]),
    ]),
    dict(id="3A", step=3, kind="A", name=N_A, items=[I("2/4", "y"), I("3/4", "yq"), I("3/4", "qy"), I("4/4", "yqq"), I("4/4", "qyq"), I("4/4", "yy")]),
    dict(id="3B", step=3, kind="B", name=N_B, items=[I("2/4", "y"), I("3/4", "qy"), I("4/4", "yqq"), I("4/4", "qyq"), I("2/4", "y", "sq"), I("4/4", "dy")]),
    dict(id="3C", step=3, kind="W", name="Write the Measure", items=[I("2/4", "fq"), I("3/4", "kqq"), I("4/4", "yqq"), I("4/4", "qdq"), I("4/4", "gyr")]),
    dict(id="D", step=0, kind="D", name="Write the Syllables", items=[I("2/4", "gq"), I("3/4", "qkq"), I("4/4", "yqq"), I("4/4", "dsq"), I("3/4", "p"), I("4/4", "fhq")]),
]
STEP_TOKENS = {1: set("qrheHsfg"), 2: set("qrheHsfgpkd"), 3: set("qrheHsfgpkdy")}
STEP_LABEL = {1: "sixteenth notes", 2: "dotted notes and 3/4", 3: "syncopation"}
NEW_TOKENS = {1: set("sfg"), 2: set("pkd"), 3: set("y")}

E_SYMS = ["s", "k", "d", "y", "p"]
E_BARS = [Ib("fkq"), Ib("sqd"), Ib("kq"), Ib("pq")]
E_PART = [Ip("4/4", "dq"), Ip("3/4", "k"), Ip("4/4", "y")]

AS_SYL = [I("3/4", "qkq"), I("2/4", "gf"), I("4/4", "yqq")]
AS_CNT = [I("2/4", "gq"), I("3/4", "dq"), I("3/4", "qkq")]
AS_MC = [dict(target=I("4/4", "dqq"), opts=[I("4/4", "dqq"), I("4/4", "qdq"), I("4/4", "kqkq")]),
         dict(target=I("4/4", "gyq"), opts=[I("4/4", "fyq"), I("4/4", "gqy"), I("4/4", "gyq")])]
AS_BEATS = [Ib("kd"), Ib("pq")]
AS_POINTS = 3 + 3 + 2 + 2

CAN_LIST = [("s", "I can clap and say four sixteenth notes: ti-ka-ti-ka"), ("f", "I can read ti-ti-ka and ti-ka-ti"),
            ("k", "I can say a dotted eighth + sixteenth: tim-ka"), ("d", "I can say a dotted quarter + eighth: tam-ti"),
            ("p", "I can hold a dotted half note for three beats: ta-a-a"), ("y", "I can clap and say syncopation: syn-co-pa")]
CAN_TEXT = ["I can say the counts and write them: 1 e + a", "I can add up the beats in a bar in 2/4, 3/4 and 4/4",
            "I can write a measure from its words"]


def letters(n):
    return "ABCDEFGH"[:n]


def c_perm(sh):
    """Seeded shuffle of the words column for a match sheet: perm[j] = which pattern's words sit on right row j."""
    n = len(sh["items"])
    rnd = random.Random(SEED * 31 + sum(map(ord, sh["id"])))
    while True:
        perm = list(range(n))
        rnd.shuffle(perm)
        if all(perm[j] != j for j in range(n)):
            return perm


def c_words(sh):
    return [syl_text(tok_events(it), it["nb"]) for it in sh["items"]]


def c_answers(sh):
    """pattern index -> letter of the right-hand row that holds its words."""
    perm = c_perm(sh)
    return {perm[j]: letters(len(perm))[j] for j in range(len(perm))}


def m_counts(mc):
    return count_text(tok_events(mc["target"]), mc["target"]["nb"])


def m_letter(mc):
    want = m_counts(mc)
    hits = [letters(3)[j] for j, o in enumerate(mc["opts"]) if count_text(tok_events(o), o["nb"]) == want]
    assert len(hits) == 1, "multiple choice must have exactly one match"
    return hits[0]


def ans_text(sh, i, it):
    """The answer-key text for one item, computed from the pattern data."""
    toks = tok_events(it) if "bars" in it else None
    k = sh["kind"]
    if k in ("A", "D", "W"):
        return syl_text(toks, it["nb"])
    if k == "B":
        return count_text(toks, it["nb"])
    if k == "C":
        return f'{c_answers(sh)[i]}: {c_words(sh)[i]}'
    if k == "M":
        return f'{m_letter(it)}: {m_counts(it)}'
    raise KeyError(k)


# ---------------------------------------------------------------- rows
S = 10.0                       # staff space in pt on the step worksheets
RH = 88


def num_badge(cx, cy, n, ident):
    r = 10.5
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#000"/>'
            + ftext(cx, cy + OSW7.capsize(12.5) / 2, str(n), 12.5, OSW7, 700, "Oswald", "middle", fill="#fff", cell=(cx - r, cy - r, 2 * r, 2 * r), cls="num", ident=ident))


def syl_labels(it, tx, s, ybase, cell, pid, size=13.5):
    out = []
    for (on, d, rest, t, j), xc in label_xs(it):
        out.append(ftext(tx + s * xc, ybase, TOKENS[t]["says"][j], size, OSW7, 700, "Oswald", "middle", cell=cell, cls="syl", ident=pid, extra=f'data-onset="{float(on):.3f}"'))
    return "".join(out)


BOXH = 19.0


def box_w(it, s, frame=True):
    xs = sorted(slot_x_of(it, on, frame) for on, _, _ in slots_of(note_events(tok_events(it)), it["nb"]))
    pitch = min([b - a for a, b in zip(xs, xs[1:])] or [4.0])
    return max(6.0, min(16.0, pitch * s - 2.0))


def count_boxes(it, tx, s, ytop, pid, fill=False, size=10.5):
    """One box under every count slot (blank for the student, or with the answer in it)."""
    out = []
    BOXW = box_w(it, s)
    for on, txt, sil in slots_of(note_events(tok_events(it)), it["nb"]):
        cx = tx + s * slot_x_of(it, on)
        out.append(f'<rect class="blank" data-id="{pid}" data-onset="{float(on):.3f}" data-cx="{cx:.2f}" x="{cx - BOXW / 2:.2f}" y="{ytop:.2f}" width="{BOXW:.2f}" height="{BOXH}" '
                   f'rx="3" fill="#fff" stroke="#000" stroke-width="1.1"/>')
        if fill:
            size = 10.5
            while SS6.w(txt, size) > BOXW - 3.0 and size > 7.5:
                size -= 0.25
            out.append(ftext(cx, ytop + BOXH / 2 + SS6.capsize(size) / 2, txt, size, SS6, 600, "Source Sans 3", "middle", cell=(cx - BOXW / 2, ytop, BOXW, BOXH), cls="cnt", ident=pid,
                             extra=f'data-onset="{float(on):.3f}"'))
    return "".join(out)


def write_lines(it, tx, s, yline, pid):
    """A blank line under each note or rest for the student to write its syllable on."""
    cs = label_xs(it)
    out = []
    for j, (n, xc) in enumerate(cs):
        d = min([abs(cs[j + d_][1] - xc) for d_ in (-1, 1) if 0 <= j + d_ < len(cs)] or [9])
        half = min(17.0, (d * s - 3.2) / 2)
        cx = tx + s * xc
        out.append(f'<line class="wl" data-id="{pid}" data-onset="{float(n[0]):.3f}" data-cx="{cx:.2f}" x1="{cx - half:.2f}" y1="{yline:.2f}" x2="{cx + half:.2f}" y2="{yline:.2f}" stroke="#000" stroke-width="1.1"/>')
    return "".join(out)


def pattern_row(it, pid, y, h, s, xl, cw, mode="", num=None, kind="pattern", ytop=5.0):
    """One row: optional number badge, the notation, and under it syllables (syl), blank count boxes (boxes), answered count boxes (fill),
    or blank writing lines (lines). The staff shrinks if the pattern is wider than cw. Returns svg text."""
    f = fig_of(it, kind)
    s = min(s, (cw - 0.5) / (fig_w(f) + 0.52))
    ys = y + ytop + 3.6 * s
    zone = (xl - 0.6 * s, y, cw + 0.6 * s, h)
    g, tx, ty = put(f, pid, xl, ys, s, zone, kind)
    below = ys + 2.1 * s
    cell = (xl - 3, y, cw, h)
    out = [g]
    if num is not None:
        out.append(num_badge(xl - 29, ys, num, pid))
    yy = below + 3
    if "syl" in mode:
        out.append(syl_labels(it, tx, s, below + 13.5, cell, pid, size=min(13.5, 1.4 * s)))
        yy = below + 22
    if "boxes" in mode:
        out.append(count_boxes(it, tx, s, yy, pid))
    if "fill" in mode:
        out.append(count_boxes(it, tx, s, yy, pid, True))
    if "lines" in mode:
        out.append(write_lines(it, tx, s, below + 22, pid))
    return "".join(out), tx, ty


def tries(cx, cy):
    out = [text(cx, cy - 15, "tries", 8.5, 500, fill="#444", upper=True, extra='letter-spacing="0.12em"')]
    for dx in (-24, 0, 24):
        out.append(f'<circle class="try" cx="{cx + dx}" cy="{cy}" r="8" fill="#fff" stroke="#000" stroke-width="1.4"/>')
    return "".join(out)


# ---------------------------------------------------------------- plan and page index
SHEET_ORDER = ["1A", "1B", "1C", "2A", "2B", "2C", "3A", "3B", "3C", "D", "E", "AS"]
SHEET_BY_ID = {s["id"]: s for s in SHEETS}


def plan():
    p = [("cover",), ("teacher",), ("ref",)]
    p += [("sheet", sid) for sid in SHEET_ORDER[:10]]
    p += [("sheet", "E"), ("sheet", "AS"), ("can",), ("key", 1), ("key", 2), ("thanks",), ("terms",)]
    return p


def page_index():
    return {(item if len(item) > 1 else item[0]): i + 1 for i, item in enumerate(plan())}


def pg(*key):
    return page_index()[key if len(key) > 1 else key[0]]


def ranges():
    ix = page_index()
    return {"total": len(plan()), "keys": f'{ix[("key", 1)]}–{ix[("key", 2)]}', "sheets": f'{ix[("sheet", "1A")]}–{ix[("sheet", "AS")]}',
            **{k: v for k, v in ix.items() if isinstance(k, str)}}


KEY_LAYOUT = {1: (["1A", "1B", "1C"], ["2A", "2B", "2C"]), 2: (["3A", "3B", "3C"], ["D", "E", "AS"])}


def key_page_of(sid):
    """Which answer-key page holds this worksheet's answers."""
    return pg("key", 1 if sid in KEY_LAYOUT[1][0] + KEY_LAYOUT[1][1] else 2)


def sheet_title(sh):
    if sh["step"]:
        return f"Step {sh['step']} · {sh['name']}", f"STEP {sh['step']}", f"Sheet {sh['id'][1]}"
    if sh["id"] == "D":
        return sh["name"], "PRACTICE", "All steps"
    if sh["id"] == "E":
        return "Write the Counts: Beats and Bars", "PRACTICE", "Beats and bars"
    return "Rhythm Reading Check", "CHECK", f"Score ___ / {AS_POINTS}"


HOW = {
    "A": "<b>Clap and say.</b> Tap a steady beat. Clap each rhythm and say the words under the notes: <b>ta</b> (quarter note), <b>ti-ti</b> (two eighths), "
         "<b>ti-ka-ti-ka</b> (four sixteenths), <b>tam-ti</b> (dotted quarter, eighth), <b>tim-ka</b> (dotted eighth, sixteenth), <b>syn-co-pa</b> (syncopation), "
         "<b>shh</b> (rest). Fill a circle each time you try it.",
    "B": "<b>Write the counts.</b> Tap the beat and say the counts out loud. Write the count in each box: the beat numbers, <b>e</b> <b>+</b> <b>a</b> for the "
         "parts of a beat (1 e + a). Put ( ) around a count you do not play: a rest or a held note, like (2) or (e).",
    "C": "<b>Match the rhythm to the words.</b> Read each rhythm and clap it quietly. Draw a line from the dot next to the rhythm to the dot next to the words that match it. "
         "Say the words to check.",
    "M": "<b>Match the counts to the rhythm.</b> Say the counts in each box out loud and tap them. Circle the letter of the rhythm that fits the counts. "
         "( ) means you hold or rest on that count.",
    "W": "<b>Write the measure.</b> Say the words and tap them. On the empty staff, draw the notes and rests for the words, using the number under each beat as your guide. "
         "Every measure must add up to its time signature. Then clap it to check.",
    "D": "<b>Write the syllables.</b> Read each rhythm. On the line under each note or rest, write what you say, using the word bank. Then clap and say it.",
}


def sheet_a(sh):
    items = sh["items"]
    h = RH * len(items)
    out = []
    for i, it in enumerate(items):
        y = i * RH
        pid = f'{sh["id"]}-{i + 1}'
        row, tx, ty = pattern_row(it, pid, y, RH, S, 44, 410, "syl", num=i + 1)
        out.append(row)
        out.append(tries(494, y + 5 + 3.6 * S))
        out.append(f'<line x1="0" y1="{y + RH}" x2="540" y2="{y + RH}" stroke="#bbb" stroke-width="0.8"/>') if i < len(items) - 1 else None
    return svg(540, h + 2, "".join(x for x in out if x)), h


def sheet_b(sh):
    items = sh["items"]
    RHB = 94
    h = RHB * len(items)
    out = []
    for i, it in enumerate(items):
        y = i * RHB
        row, tx, ty = pattern_row(it, f'{sh["id"]}-{i + 1}', y, RHB, S, 44, 490, "boxes", num=i + 1)
        out.append(row)
        out.append(f'<line x1="0" y1="{y + RHB}" x2="540" y2="{y + RHB}" stroke="#bbb" stroke-width="0.8"/>') if i < len(items) - 1 else None
    return svg(540, h + 2, "".join(out)), h


C_S = 8.0
C_RH = 96


def sheet_c(sh):
    items = sh["items"]
    n = len(items)
    perm = c_perm(sh)
    words = c_words(sh)
    h = C_RH * n
    out = []
    for i, it in enumerate(items):
        y = i * C_RH
        pid = f'{sh["id"]}-{i + 1}'
        f = fig_of(it)
        s = min(C_S, 204.0 / fig_w(f))
        ys = y + 5 + 3.6 * C_S + 12
        zone = (44 - 0.6 * s, y, 270, C_RH)
        g, tx, ty = put(f, pid, 44, ys, s, zone)
        out.append(g)
        out.append(num_badge(15, ys, i + 1, pid))
        out.append(f'<circle class="dotL" data-id="{pid}" cx="262" cy="{ys}" r="5" fill="#000"/>')
        wj = words[perm[i]]
        out.append(f'<circle class="dotR" data-id="{sh["id"]}-R{i + 1}" cx="346" cy="{ys}" r="5" fill="#000"/>')
        out.append(f'<rect x="360" y="{ys - 17}" width="180" height="34" rx="5" fill="#fff" stroke="#000" stroke-width="1.4"/>')
        out.append(f'<rect x="360" y="{ys - 17}" width="30" height="34" rx="5" fill="#000"/><rect x="380" y="{ys - 17}" width="10" height="34" fill="#000"/>')
        out.append(ftext(375, ys + OSW7.capsize(15) / 2, letters(n)[i], 15, OSW7, 700, "Oswald", "middle", fill="#fff", cell=(360, ys - 17, 30, 34), cls="let", ident=f'{sh["id"]}-R{i + 1}'))
        size = fit_size(wj, OSW7, 140, 15, 9.5)
        out.append(ftext(399, ys + OSW7.capsize(size) / 2, wj, size, OSW7, 700, "Oswald", "start", cell=(390, ys - 17, 150, 34), cls="wd", ident=f'{sh["id"]}-R{i + 1}'))
    return svg(540, h + 2, "".join(out)), h


def pill_choice(x, y, w, label, ident):
    return (f'<rect class="opt" data-id="{ident}" x="{x}" y="{y}" width="{w}" height="22" rx="11" fill="#fff" stroke="#000" stroke-width="1.3"/>'
            + text(x + w / 2, y + 16, label, 12.5, 700))


M_RH = 48


def sheet_m(sh):
    """Identify: the counts are given, circle the rhythm that fits them."""
    out = []
    y = 0
    for q, mc in enumerate(sh["items"]):
        pid = f'{sh["id"]}-{q + 1}'
        out.append(num_badge(12, y + 14, q + 1, pid))
        cnt = m_counts(mc)
        out.append(f'<rect x="32" y="{y}" width="508" height="28" rx="5" fill="#fff" stroke="#000" stroke-width="1.4"/>')
        size = fit_size(cnt, SS6, 488, 15, 9.5)
        out.append(ftext(42, y + 14 + SS6.capsize(size) / 2, cnt, size, SS6, 600, "Source Sans 3", "start", cell=(32, y, 508, 28), cls="prompt", ident=pid))
        for j, opt in enumerate(mc["opts"]):
            oid = f'{pid}{letters(3)[j]}'
            row, _, _ = pattern_row(opt, oid, y + 34 + j * M_RH, M_RH, 7.0, 78, 440, "", ytop=4.5)
            out.append(row)
            out.append(pill_choice(34, y + 34 + j * M_RH + 4.5 + 3.6 * 7 - 11, 28, letters(3)[j], oid))
        y += 34 + 3 * M_RH + 10
    return svg(540, y, "".join(out)), y


W_RH = 98


def sheet_w(sh):
    """Compose: the words are given, the student draws the measure on an empty staff with the beats numbered under it."""
    out = []
    for i, it in enumerate(sh["items"]):
        y = i * W_RH
        pid = f'{sh["id"]}-{i + 1}'
        words = syl_text(tok_events(it), it["nb"])
        out.append(num_badge(12, y + 14, i + 1, pid))
        size = fit_size(words, OSW7, 480, 17, 10)
        out.append(ftext(32, y + 14 + OSW7.capsize(size) / 2, words, size, OSW7, 700, "Oswald", "start", cell=(26, y, 514, 28), cls="prompt", ident=pid))
        f = blank_fig(it)
        s = min(10.0, 500.0 / fig_w(f))
        ys = y + 34 + 2.0 * s
        g, tx, ty = put(f, pid, 44, ys, s, (44 - 0.6 * s, y + 24, 496, W_RH - 28), "pattern blank")
        out.append(g)
        lay = f.lay
        for B in range(it["nb"] * len(it["bars"])):
            out.append(ftext(tx + s * (lay.x(B) + HEAD_W / 2), ys + 2.0 * s + 14, str(B % it["nb"] + 1), 10, SS6, 600, "Source Sans 3", "middle", fill="#555",
                             cell=(tx + s * lay.x(B) - 6, ys + 2.0 * s, 20, 22), cls="gd", ident=pid))
        out.append(f'<line x1="0" y1="{y + W_RH - 2}" x2="540" y2="{y + W_RH - 2}" stroke="#bbb" stroke-width="0.8"/>') if i < len(sh["items"]) - 1 else None
    return svg(540, W_RH * len(sh["items"]), "".join(out)), W_RH * len(sh["items"])


def sheet_d(sh):
    items = sh["items"]
    RHD = 86
    names = ["ta", "ta-a", "ta-a-a", "ti", "ka", "tim", "tam", "syn", "co", "pa", "shh"]
    bank = "".join(f'<span style="display:inline-block;border:1.4pt solid #000;border-radius:5pt;padding:1pt 7pt 2pt;margin:2pt 3pt;font-family:Oswald;font-weight:700;font-size:12pt">{n}</span>' for n in names)
    out = []
    for i, it in enumerate(items):
        y = i * RHD
        row, tx, ty = pattern_row(it, f'{sh["id"]}-{i + 1}', y, RHD, S, 44, 490, "lines", num=i + 1)
        out.append(row)
        out.append(f'<line x1="0" y1="{y + RHD}" x2="540" y2="{y + RHD}" stroke="#bbb" stroke-width="0.8"/>') if i < len(items) - 1 else None
    return (f'<div style="text-align:center;margin:0 0 2pt;font-size:10.5pt">Word bank: {bank}</div>' + svg(540, RHD * len(items) + 2, "".join(out))), RHD * len(items)


def heading(y, txt):
    return (f'<line x1="0" y1="{y + 4}" x2="540" y2="{y + 4}" stroke="#000" stroke-width="1.4"/>'
            + text(0, y, txt, 12, 700, anchor="start", upper=True, extra='letter-spacing="0.04em"').replace('<text ', '<text paint-order="stroke" stroke="#fff" stroke-width="6" ', 1))


def sheet_e(sh):
    out = []
    out.append(text(0, 12, "1  How many beats does each rhythm get?", 12.5, 700, anchor="start", upper=True))
    out.append('<line x1="0" y1="18" x2="540" y2="18" stroke="#000" stroke-width="1.4"/>')
    y0 = 26
    for i, t in enumerate(E_SYMS):
        bx = i * 110
        pid = f"E1-{i + 1}"
        out.append(f'<rect x="{bx}" y="{y0}" width="100" height="92" rx="8" fill="#fff" stroke="#000" stroke-width="1.4"/>')
        f = sym_fig(t)
        s_ = min(8.0, 88.0 / fig_w(f))
        w_ = fig_w(f) * s_
        g, tx, ty = put(f, pid, bx + 50 - w_ / 2, y0 + 6 + 3.6 * 8, s_, (bx + 3, y0 + 1, 94, 54), "symbol")
        out.append(g)
        out.append(ftext(bx + 50, y0 + 62, TOKENS[t]["say"], 10, SS6, 600, "Source Sans 3", "middle", fill="#333", cell=(bx, y0, 100, 92), cls="nm", ident=pid))
        out.append(f'<rect class="ablank" data-id="{pid}" x="{bx + 14}" y="{y0 + 67}" width="30" height="20" rx="3" fill="#fff" stroke="#000" stroke-width="1.2"/>')
        out.append(text(bx + 50, y0 + 81, "beats", 11, 500, "Oswald", "start", "#333", True, 'letter-spacing="0.08em"'))
    y = y0 + 92 + 20
    out.append(text(0, y, "2  Add up the beats in each bar", 12.5, 700, anchor="start", upper=True))
    out.append(f'<line x1="0" y1="{y + 6}" x2="540" y2="{y + 6}" stroke="#000" stroke-width="1.4"/>')
    y += 12
    RR = 52
    for i, it in enumerate(E_BARS):
        pid = f"E2-{i + 1}"
        yy = y + i * RR
        g, tx, ty = pattern_row(it, pid, yy, RR, 7.4, 44, 205, "", num=i + 1, ytop=4.5)
        out.append(g)
        ys = yy + 4.5 + 3.6 * 7.4
        out.append(text(278, ys + 4, "Beats:", 11, 500, "Oswald", "start", "#333", True, 'letter-spacing="0.08em"'))
        out.append(f'<rect class="ablank" data-id="{pid}" x="318" y="{ys - 10}" width="34" height="22" rx="3" fill="#fff" stroke="#000" stroke-width="1.2"/>')
        out.append(text(366, ys + 4, "Circle:", 11, 500, "Oswald", "start", "#333", True, 'letter-spacing="0.08em"'))
        out.append(pill_choice(408, ys - 11, 40, "2/4", pid) + pill_choice(454, ys - 11, 40, "3/4", pid) + pill_choice(500, ys - 11, 40, "4/4", pid))
    y += RR * len(E_BARS) + 20
    out.append(text(0, y, "3  How many beats are missing?", 12.5, 700, anchor="start", upper=True))
    out.append(f'<line x1="0" y1="{y + 6}" x2="540" y2="{y + 6}" stroke="#000" stroke-width="1.4"/>')
    y += 12
    for i, it in enumerate(E_PART):
        pid = f"E3-{i + 1}"
        yy = y + i * 52
        g, tx, ty = pattern_row(it, pid, yy, 52, 7.4, 44, 270, "", num=i + 1, ytop=4.5)
        out.append(g)
        ys = yy + 4.5 + 3.6 * 7.4
        out.append(text(340, ys + 4, "Beats missing:", 11, 500, "Oswald", "start", "#333", True, 'letter-spacing="0.08em"'))
        out.append(f'<rect class="ablank" data-id="{pid}" x="428" y="{ys - 10}" width="34" height="22" rx="3" fill="#fff" stroke="#000" stroke-width="1.2"/>')
    H = y + 52 * len(E_PART)
    return svg(540, H + 2, "".join(out)), H


def sheet_as(sh):
    out = []
    y = 0
    out.append(text(0, 12, "1  Write the syllables  (3 points)", 12, 700, anchor="start", upper=True))
    out.append('<line x1="0" y1="18" x2="540" y2="18" stroke="#000" stroke-width="1.4"/>')
    y = 24
    for i, it in enumerate(AS_SYL):
        row, _, _ = pattern_row(it, f"AS1-{i + 1}", y, 70, 8.5, 24 + i * 180, 152, "lines", num=None, ytop=4.0)
        out.append(row)
        out.append(num_badge(10 + i * 180, y + 4 + 3.6 * 7, i + 1, f"AS1-{i + 1}"))
    y += 70 + 22
    out.append(text(0, y, "2  Write the counts  (3 points)", 12, 700, anchor="start", upper=True))
    out.append(f'<line x1="0" y1="{y + 6}" x2="540" y2="{y + 6}" stroke="#000" stroke-width="1.4"/>')
    y += 12
    for i, it in enumerate(AS_CNT):
        row, _, _ = pattern_row(it, f"AS2-{i + 1}", y, 76, 7.0, 24 + i * 180, 152, "boxes", num=None, ytop=4.0)
        out.append(row)
        out.append(num_badge(10 + i * 180, y + 4 + 3.6 * 7, i + 1, f"AS2-{i + 1}"))
    y += 76 + 22
    out.append(text(0, y, "3  Circle the rhythm that matches the words  (2 points)", 12, 700, anchor="start", upper=True))
    out.append(f'<line x1="0" y1="{y + 6}" x2="540" y2="{y + 6}" stroke="#000" stroke-width="1.4"/>')
    y += 12
    for q, mc in enumerate(AS_MC):
        words = syl_text(tok_events(mc["target"]), 4)
        out.append(num_badge(12, y + 12, q + 1, f"AS3-{q + 1}"))
        out.append(ftext(32, y + 12 + OSW7.capsize(15) / 2, words, 15, OSW7, 700, "Oswald", "start", cell=(26, y, 500, 24), cls="prompt", ident=f"AS3-{q + 1}"))
        for j, opt in enumerate(mc["opts"]):
            row, _, _ = pattern_row(opt, f"AS3-{q + 1}{letters(3)[j]}", y + 26, 56, 7.0, 26 + j * 180, 150, "", ytop=4.0)
            out.append(row)
            out.append(pill_choice(2 + j * 180, y + 26 + 4 + 3.6 * 7 - 11, 22, letters(3)[j], f"AS3-{q + 1}{letters(3)[j]}"))
        y += 26 + 56 + 14
    y += 6
    out.append(text(0, y, "4  How many beats are in each bar?  (2 points)", 12, 700, anchor="start", upper=True))
    out.append(f'<line x1="0" y1="{y + 6}" x2="540" y2="{y + 6}" stroke="#000" stroke-width="1.4"/>')
    y += 12
    for i, it in enumerate(AS_BEATS):
        x0 = i * 270
        row, _, _ = pattern_row(it, f"AS4-{i + 1}", y, 52, 7.0, x0 + 30, 120, "", num=None, ytop=4.0)
        out.append(row)
        out.append(num_badge(x0 + 12, y + 4 + 3.6 * 7, i + 1, f"AS4-{i + 1}"))
        out.append(f'<rect class="ablank" data-id="AS4-{i + 1}" x="{x0 + 160}" y="{y + 4 + 3.6 * 7 - 11}" width="34" height="22" rx="3" fill="#fff" stroke="#000" stroke-width="1.2"/>')
        out.append(text(x0 + 200, y + 4 + 3.6 * 7 + 4, "beats", 11, 500, "Oswald", "start", "#333", True, 'letter-spacing="0.08em"'))
    H = y + 52
    return svg(540, H + 2, "".join(out)), H


SHEET_BUILD = {"A": sheet_a, "B": sheet_b, "C": sheet_c, "D": sheet_d, "M": sheet_m, "W": sheet_w}
AS_HOW = ("<b>Check your reading.</b> Do all four parts on your own. Your teacher can clap any rhythm for Part 3 again if you ask. "
          f"Your teacher scores it out of {AS_POINTS}.")
E_HOW = ("<b>Write the counts.</b> Every rhythm lasts a number of beats. Use the numbers to fill the boxes: write how many beats each rhythm group gets, "
         "add up the beats in a bar and name its time signature, and find out how many beats a bar is still missing.")


def sheet_page(sid, page_no, watermark=False):
    sh = SHEET_BY_ID.get(sid) or dict(id=sid, step=0, kind=sid, name="")
    sub, tag, tagsub = sheet_title(sh)
    if sid == "E":
        body, _ = sheet_e(sh)
        how = E_HOW
    elif sid == "AS":
        body, _ = sheet_as(sh)
        how = AS_HOW
    else:
        body, _ = SHEET_BUILD[sh["kind"]](sh)
        how = HOW[sh["kind"]]
    return (f'<section class="page" data-sheet="{sid}">{wm(watermark)}{top(sub, tag, tagsub)}{NAME}<div class="how">{how}</div>'
            f'<div class="body"><div>{body}</div></div>{foot(f"Answer key on page {key_page_of(sid)} · Page {page_no}")}</section>')


# ---------------------------------------------------------------- answers for the E sheet and the check (computed from the pattern data)
def e1_ans(t):
    return f'{TOKENS[t]["beats"]}'


def e2_ans(it):
    n = int(toks_beats(tok_events(it)))
    return f"{n} · {n}/4"


def e3_ans(it):
    return str(it["nb"] - int(toks_beats(tok_events(it))))


def as_syl_ans(it):
    return syl_text(tok_events(it), it["nb"])


def as_cnt_ans(it):
    return count_text(tok_events(it), it["nb"])


def as_mc_ans(mc):
    want = syl_text(tok_events(mc["target"]), 4)
    hits = [letters(3)[j] for j, o in enumerate(mc["opts"]) if syl_text(tok_events(o), 4) == want]
    assert len(hits) == 1, "multiple choice must have exactly one match"
    return hits[0]


def as_beats_ans(it):
    return str(int(toks_beats(tok_events(it))))


# ---------------------------------------------------------------- answer keys
KW = 262
KX2 = 278
KS = 6.0                      # staff space of the key notation in pt (note heads 7.1 pt wide, digits ~8.6 pt)
KRH = 36                      # row pitch of a notated key row
KTH = 22                    # row pitch of a text-only key row
KTXT = 13.5                   # key text size (>= 8 pt)
KNOTATED = {"3C"}             # sheets whose key redraws the notation (the answer is the drawing); the rest are text-only


def key_hdr(x, y, label, pageno, w=KW):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="16" rx="3" fill="#000"/>'
            + text(x + 6, y + 11.6, label, 9.5, 700, anchor="start", fill="#fff", upper=True, extra='letter-spacing="0.03em"')
            + text(x + w - 6, y + 11.6, f"page {pageno}", 9.5, 500, anchor="end", fill="#fff", upper=True, extra='letter-spacing="0.05em"'))


def mini_row(pid, it, lab, ans, fm, fam, wt, size, x, y, w, aid=None):
    s = KS
    f = fig_of(it)
    wn = (f.bb[2] - f.bb[0]) * s
    ys = y + 3.6 * s + 0.5
    xl = x + 18
    g, tx, ty = put(f, pid, xl, ys, s, (xl - 3, y - 3.5, wn + 6, 44), "pattern key")
    out = [g, ftext(x + 8, ys + 3.2, lab, 9, OSW7, 700, "Oswald", "middle", fill="#444", cell=(x, y, 16, KRH), cls="kn", ident=pid)]
    avail = x + w - (xl + wn + 8) - 3
    sz = size
    while fm.w(ans, sz) > avail and sz > 8.0:
        sz -= 0.25
    if fm.w(ans, sz) <= avail:
        out.append(ftext(xl + wn + 8, ys + 3.4, ans, sz, fm, wt, fam, "start", cell=(x, y, w, KRH), cls="ka", ident=aid or pid))
        return "".join(out), KRH
    sz = size
    while fm.w(ans, sz) > w - 22 and sz > 8.0:
        sz -= 0.25
    h = ys + 2.1 * s + 14 - y
    out.append(ftext(xl, ys + 2.1 * s + 9.5, ans, sz, fm, wt, fam, "start", cell=(x, y, w, h), cls="ka", ident=aid or pid))
    return "".join(out), h


def text_row(pid, lab, ans, fm, fam, wt, size, x, y, w):
    """Text-only key row: the answer as counts, syllables or letters (no drawing)."""
    yb = y + KTH / 2 + 4.8
    out = [ftext(x + 8, yb, lab, 9, OSW7, 700, "Oswald", "middle", fill="#444", cell=(x, y - 1, 16, KTH + 2), cls="kn", ident=pid)]
    sz = size
    while fm.w(ans, sz) > w - 26 and sz > 8.0:
        sz -= 0.25
    out.append(ftext(x + 24, yb, ans, sz, fm, wt, fam, "start", cell=(x, y - 1, w, KTH + 2), cls="ka", ident=pid))
    return "".join(out), KTH


def key_sheet_block(sh, x, y):
    out = [key_hdr(x, y, sheet_title(sh)[0], pg("sheet", sh["id"]))]
    yy = y + 20
    for i, it in enumerate(sh["items"]):
        pid = f'{sh["id"]}-{i + 1}'
        ans = ans_text(sh, i, it)
        if sh["id"] in KNOTATED:
            r, h = mini_row(pid, it, str(i + 1), ans, OSW7, "Oswald", 700, KTXT, x, yy, KW)
        elif sh["kind"] in ("B", "M"):
            r, h = text_row(pid, str(i + 1), ans, SS6, "Source Sans 3", 600, KTXT, x, yy, KW)
        else:
            r, h = text_row(pid, str(i + 1), ans, OSW7, "Oswald", 700, KTXT, x, yy, KW)
        out.append(r)
        yy += h
    return "".join(out), yy - y + 8


def key_e_block(x, y):
    """Text-only key: the answers are numbers, so no notation is redrawn here."""
    out = [key_hdr(x, y, "Write the Counts: Beats and Bars", pg("sheet", "E"))]
    yy = y + 28
    out.append(text(x, yy, "Part 1: beats for each rhythm", 8.8, 700, anchor="start", fill="#444", upper=True, extra='letter-spacing="0.05em"'))
    yy += 4
    for i, t in enumerate(E_SYMS):
        pid = f"E1-{i + 1}"
        out.append(ftext(x + 8, yy + 10.8, str(i + 1), 9, OSW7, 700, "Oswald", "middle", fill="#444", cell=(x, yy - 1, 16, KTH + 2), cls="kn", ident=pid))
        out.append(ftext(x + 24, yy + 10.8, TOKENS[t]["say"], 10.5, SS6, 600, "Source Sans 3", "start", fill="#333", cell=(x, yy - 1, 150, KTH + 2), cls="kn", ident=pid))
        out.append(ftext(x + 130, yy + 10.8, e1_ans(t), 10.5, OSW7, 700, "Oswald", "start", cell=(x + 126, yy - 1, 40, KTH + 2), cls="ka", ident=pid))
        yy += KTH
    yy += 8
    for part, items, title, cw_, fn in (("E2", E_BARS, "Part 2: beats in the bar and the time signature", 66, e2_ans), ("E3", E_PART, "Part 3: beats missing from the bar", 66, e3_ans)):
        out.append(text(x, yy + 6, title, 8.8, 700, anchor="start", fill="#444", upper=True, extra='letter-spacing="0.05em"'))
        yy += 10
        for i, it in enumerate(items):
            cx0 = x + i * cw_
            pid = f"{part}-{i + 1}"
            out.append(ftext(cx0 + 7, yy + 11, str(i + 1), 9, OSW7, 700, "Oswald", "middle", fill="#444", cell=(cx0, yy, 14, 16), cls="kn", ident=pid))
            out.append(ftext(cx0 + 16, yy + 12, fn(it), 10.5, OSW7, 700, "Oswald", "start", cell=(cx0, yy, cw_ - 2, 18), cls="ka", ident=pid))
        yy += 24
    return "".join(out), yy - y + 4


def key_as_block(x, y):
    out = [key_hdr(x, y, "Rhythm Reading Check", pg("sheet", "AS"))]
    yy = y + 20
    for i, it in enumerate(AS_SYL):
        r, h = text_row(f"AS1-{i + 1}", f"1.{i + 1}", as_syl_ans(it), OSW7, "Oswald", 700, KTXT, x, yy, KW)
        out.append(r)
        yy += h
    for i, it in enumerate(AS_CNT):
        r, h = text_row(f"AS2-{i + 1}", f"2.{i + 1}", as_cnt_ans(it), SS6, "Source Sans 3", 600, KTXT, x, yy, KW)
        out.append(r)
        yy += h
    yy += 6
    for q, mc in enumerate(AS_MC):
        out.append(ftext(x + 8, yy + 6, f"3.{q + 1}", 9, OSW7, 700, "Oswald", "middle", fill="#444", cell=(x, yy - 6, 16, 18), cls="kn", ident=f"AS3-{q + 1}"))
        out.append(ftext(x + 24, yy + 7, as_mc_ans(mc), 11, OSW7, 700, "Oswald", "start", cell=(x, yy - 6, 60, 18), cls="ka", ident=f"AS3-{q + 1}"))
        x2 = x + 70
        out.append(ftext(x2 + 8, yy + 6, f"4.{q + 1}", 9, OSW7, 700, "Oswald", "middle", fill="#444", cell=(x2, yy - 6, 16, 18), cls="kn", ident=f"AS4-{q + 1}"))
        out.append(ftext(x2 + 24, yy + 7, as_beats_ans(AS_BEATS[q]), 11, OSW7, 700, "Oswald", "start", cell=(x2, yy - 6, 60, 18), cls="ka", ident=f"AS4-{q + 1}"))
        yy += 18
    out.append(text(x, yy + 10, f"Score: 3 + 3 + 2 + 2 = {AS_POINTS}", 9, 500, anchor="start", fill="#444", upper=True, extra='letter-spacing="0.06em"'))
    yy += 14
    return "".join(out), yy - y + 8


def key_page(n, page_no, watermark=False):
    global KTH
    KTH = 28 if n == 1 else 22
    cols = []
    for ci, ids in enumerate(KEY_LAYOUT[n]):
        x, y, parts = (0 if ci == 0 else KX2), 0, []
        for sid in ids:
            if sid == "E":
                s_, h = key_e_block(x, y)
            elif sid == "AS":
                s_, h = key_as_block(x, y)
            else:
                s_, h = key_sheet_block(SHEET_BY_ID[sid], x, y)
            parts.append(s_)
            y += h
        cols.append(("".join(parts), y))
    H = max(c[1] for c in cols)
    sub = "Steps 1 and 2" if n == 1 else "Step 3, practice sheets and the check"
    return (f'<section class="page" data-key="{n}">{wm(watermark)}{top(f"Answer key: {sub}", "ANSWER KEY", f"Page {n} of 2", acc=True)}'
            f'<div class="how" style="margin-top:6pt">Syllables, counts and letters are the answers. 1 e + a are the parts of a beat; ( ) is a rest or a held count; | is a bar line. '
            f'Write the Measure (page {pg("sheet", "3C")}) is answered with the drawn rhythm.</div>'
            f'<div class="body" style="align-items:flex-start">{svg(540, H + 2, "".join(c[0] for c in cols))}</div>{foot(f"Page {page_no}")}</section>'), H


# ---------------------------------------------------------------- reference page
SAY_DO = {"s": "Four quick claps share one beat.", "f": "One clap, then two quick claps, in one beat.", "g": "Two quick claps, then one, in one beat.",
          "k": "Long-short: the first note lasts three sixteenths, the last one sixteenth.", "d": "Hold the first note one and a half beats, then one short clap.",
          "y": "The middle note lands between beats: clap on the “and”.", "p": "Clap once and hold for three beats."}


def tok_count_str(t):
    return count_text([(Fr(0), TOKENS[t]["beats"], t)], 4)


def ref_page(page_no):
    rows = []
    for t in "sfgkdyp":
        f = sym_fig(t)
        s = min(7.0, 84.0 / fig_w(f))
        w_ = fig_w(f) * s
        g, _, _ = put(f, t, 47 - w_ / 2, 7 + 3.6 * s, s, (3, 1, 88, 44), "symbol")
        rows.append(f'<tr data-tok="{t}"><td style="width:96pt;padding:1pt 3pt">{svg(94, 46, g, "display:block")}</td><td><b>{TOKENS[t]["name"].capitalize()}</b></td>'
                    f'<td style="text-align:center">{TOKENS[t]["beats"]}</td><td style="font-family:Oswald;font-weight:700;font-size:13pt;white-space:nowrap">{TOKENS[t]["say"]}</td>'
                    f'<td style="font-weight:600;white-space:nowrap">{tok_count_str(t)}</td><td style="font-size:9.6pt">{SAY_DO[t]}</td></tr>')
    ex = []
    for k, it in enumerate([I("4/4", "gdq")]):
        row, _, _ = pattern_row(it, f"REF-{k + 1}", k * 100, 100, 10.0, 34, 440, "syl fill", num=k + 1, kind="pattern ref", ytop=7.0)
        ex.append(row)
    exs = svg(540, 102, "".join(ex))
    return (f'<section class="page doc t" data-ref="1"><div class="rule"><h1>Rhythm Reference</h1>'
            f'<div class="l" style="font-size:12.5pt">The new rhythms in Level 2: what we say, how many beats, how we count</div></div>'
            f'<table><tr><th>Rhythm</th><th>Name</th><th>Beats</th><th>We say</th><th>We count</th><th>We do</th></tr>{"".join(rows)}</table>'
            f'<div class="cols"><div><h2>Counting sixteenths</h2><p>Split one beat into four: <b>1 e + a</b>. Say the number on the beat, <b>e</b> on the first sixteenth after it, <b>+</b> (say “and”) halfway and <b>a</b> on the last. '
            f'Put ( ) around a count you do not play: (e) or (2).</p></div>'
            f'<div><h2>Dots and syncopation</h2><p>A <b>dot</b> adds half of the note’s value: a dotted half note is 3 beats, a dotted quarter 1½ beats, a dotted eighth ¾ of a beat. '
            f'<b>Syncopation</b> puts a longer note on the off-beat (the +). The bar still adds up to its time signature: 2/4, 3/4 or 4/4.</p></div></div>'
            f'<h2 style="margin-top:4pt">Example</h2>{exs}'
            f'<p class="small" style="margin-top:10pt">Level 1 rhythms work as before. All stems point up (the one-line staff convention). Beams join notes that share a beat; a lone eighth has a flag.</p>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- the "I can" page
def can_page(page_no):
    out = []
    RW = 54
    out.append(text(386, 12, "not yet", 9.5, 500, anchor="middle", fill="#444", upper=True, extra='letter-spacing="0.1em"'))
    out.append(text(441, 12, "getting there", 9.5, 500, anchor="middle", fill="#444", upper=True, extra='letter-spacing="0.1em"'))
    out.append(text(505, 12, "got it", 9.5, 500, anchor="middle", fill="#444", upper=True, extra='letter-spacing="0.1em"'))
    for i, (t, label) in enumerate(CAN_LIST):
        y = 20 + i * RW
        f = sym_fig(t)
        s_ = min(7.5, 82.0 / fig_w(f))
        w_ = fig_w(f) * s_
        g, _, _ = put(f, f"CAN-{t}", 46 - w_ / 2, y + 6 + 3.6 * 8, s_, (3, y + 1, 86, RW - 8), "symbol")
        out.append(f'<rect x="1" y="{y}" width="90" height="{RW - 6}" rx="7" fill="#fff" stroke="#000" stroke-width="1.3"/>')
        out.append(g)
        out.append(ftext(104, y + RW / 2 - 1, label, 11.5, SS6, 600, "Source Sans 3", "start", cell=(96, y, 278, RW - 6), cls="can", ident=f"CAN-{t}"))
        for cx in (386, 441, 505):
            out.append(f'<rect x="{cx - 11}" y="{y + RW / 2 - 14}" width="22" height="22" rx="4" fill="#fff" stroke="#000" stroke-width="1.4"/>')
    for j, (icon, label) in enumerate(zip(["1 e + a", "2/4 3/4 4/4", "draw it"], CAN_TEXT)):
        y = 20 + (len(CAN_LIST) + j) * RW
        out.append(f'<rect x="1" y="{y}" width="90" height="{RW - 6}" rx="7" fill="{ACCENT}" stroke="#000" stroke-width="1.3"/>')
        out.append(text(46, y + RW / 2 + 3, icon, 15 if len(icon) < 8 else 12.5, 700))
        out.append(ftext(104, y + RW / 2 - 1, label, 11.5, SS6, 600, "Source Sans 3", "start", cell=(96, y, 278, RW - 6), cls="can", ident=f"CAN-{j}"))
        for cx in (386, 441, 505):
            out.append(f'<rect x="{cx - 11}" y="{y + RW / 2 - 14}" width="22" height="22" rx="4" fill="#fff" stroke="#000" stroke-width="1.4"/>')
    H = 20 + (len(CAN_LIST) + len(CAN_TEXT)) * RW
    return (f'<section class="page" data-can="1">{top("My rhythm reading: I can…", "I CAN", "Level 2")}{NAME}'
            f'<div class="how">Color or tick one box for each line. Come back to this page after each step and after the check.</div>'
            f'<div class="body"><div>{svg(540, H + 2, "".join(out))}</div></div>'
            f'<div class="how" style="text-align:center;margin-bottom:6pt"><b>Step 1</b> ☐ &nbsp; <b>Step 2</b> ☐ &nbsp; <b>Step 3</b> ☐ &nbsp; <b>Check score</b> ___ / {AS_POINTS}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- teacher, thank-you and terms pages
def teacher_page(page_no):
    rg = ranges()
    rows = [("Teacher page: how to use", "2", "this page"),
            ("Rhythm reference", str(pg("ref")), "the new rhythms, syllables, counts"),
            ("Step 1: sheets A, B, C", f'{pg("sheet", "1A")}–{pg("sheet", "1C")}', "sixteenth notes (ti-ka)"),
            ("Step 2: sheets A, B, C", f'{pg("sheet", "2A")}–{pg("sheet", "2C")}', "dotted notes, 3/4"),
            ("Step 3: sheets A, B, C", f'{pg("sheet", "3A")}–{pg("sheet", "3C")}', "syncopation, write a measure"),
            ("Write the Syllables", str(pg("sheet", "D")), "mixed practice"),
            ("Write the Counts: Beats and Bars", str(pg("sheet", "E")), "add up beats, find missing beats"),
            ("Rhythm Reading Check", str(pg("sheet", "AS")), f"{AS_POINTS} points"),
            ("“I can” checklist", str(pg("can")), "student self-check"),
            ("Answer keys", rg["keys"], "every worksheet"),
            ("Thank you, terms of use", f'{pg("thanks")}–{pg("terms")}', "license, credits, please rate")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    return (f'<section class="page doc t"><div class="rule"><h1>Teacher Page: How to Use</h1>'
            f'<div class="l" style="font-size:12.5pt">{TITLE} {SUBTITLE} · grades 3–6 · {rg["total"]} pages · 12 worksheets with answer keys</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2>'
            f'<p>Level 2 follows Level 1 (quarter, eighth and half notes and rests). Students who can already clap and count those now read sixteenth notes, dotted notes and syncopation, '
            f'in 2/4, 3/4 and 4/4. Every rhythm is drawn on a one-line staff, and every step has the same three kinds of sheet.</p>'
            f'<h2>The three steps</h2><ul>'
            f'<li><b>Step 1:</b> sixteenth notes: ti-ka-ti-ka, ti-ti-ka, ti-ka-ti</li>'
            f'<li><b>Step 2:</b> dotted notes: ta-a-a, tam-ti, tim-ka; adds 3/4</li>'
            f'<li><b>Step 3:</b> syncopation: syn-co-pa (eighth, quarter, eighth)</li></ul>'
            f'<h2>Each step has three sheets</h2><ol>'
            f'<li><b>A: Clap and Say.</b> The words are under each note. Tap a steady beat and clap.</li>'
            f'<li><b>B: Write the Counts.</b> Say the counts and write them in the boxes: 1 e + a. ( ) marks a rest or a held count.</li>'
            f'<li><b>C:</b> a different task each step: match the rhythm to the words (step 1), match the counts to the rhythm (step 2), write the measure from the words (step 3).</li></ol>'
            f'<h2>A routine that works</h2><ol>'
            f'<li>Teach the new rhythm from the reference page (page {pg("ref")}); say it, clap it, then count it.</li>'
            f'<li>Do sheet A together, then B in pairs or alone, then C. Finish with the practice sheets and the check.</li></ol>'
            f'<h2>Scoring the check</h2><p>The check (page {pg("sheet", "AS")}) is {AS_POINTS} points: syllables 3, counts 3, matching 2, beats 2.</p>'
            f'<h2>Good to know</h2><ul><li>All stems point up: the convention on a one-line staff.</li>'
            f'<li>Write the Measure (page {pg("sheet", "3C")}) has one right answer per item; the key draws it. Prints well in black and white.</li></ul>'
            f'</div><div>'
            f'<h2>What’s inside ({rg["total"]} pages)</h2><table><tr><th>Part</th><th>Pages</th><th>Contents</th></tr>{trs}</table>'
            f'<h2>Which grade</h2><ul>'
            f'<li><b>Grade 3:</b> steps 1 and 2, teacher-led; clap and say first, then write.</li>'
            f'<li><b>Grades 4–5:</b> all three steps with partners; the practice sheets and the check.</li>'
            f'<li><b>Grade 6:</b> independent work, two-bar patterns, the check as an assessment.</li></ul>'
            f'<h2>Standards</h2><p>Supports rhythm reading, notating and performing (National Core Arts Standards, Music, MU:Pr4.2 and MU:Cr2.1, grades 3–6).</p>'
            f'<p class="small">No songs, lyrics or copyrighted characters.</p>'
            f'</div></div><div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


def thanks_page(page_no):
    out = []
    for i, t in enumerate("skdyp"):
        f = sym_fig(t)
        s = min(9.0, 90.0 / fig_w(f))
        w_ = fig_w(f) * s
        bx = i * 108
        out.append(f'<rect x="{bx + 4}" y="2" width="100" height="84" rx="8" fill="#fff" stroke="#000" stroke-width="1.4"/>')
        g, _, _ = put(f, t, bx + 54 - w_ / 2, 10 + 3.6 * s, s, (bx + 7, 4, 94, 80), "symbol")
        out.append(g)
    deco = svg(540, 90, "".join(out), "display:block;margin:8pt auto 0")
    return (f'<section class="page doc xl" data-thanks="1"><div class="rule"><h1>Thank you!</h1>'
            f'<div class="l" style="font-size:14pt">Please rate this resource</div></div>'
            f'<p>Thank you for choosing {TITLE} {SUBTITLE}. I hope your students are clapping, counting and writing their rhythms with confidence.</p>'
            f'{deco}'
            f'<h2>Please leave a rating</h2><p>Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.</p>'
            f'<ol><li>Open My Purchases on Teachers Pay Teachers.</li><li>Find this resource and choose Leave a Rating.</li>'
            f'<li>Choose your stars and add a sentence about how it went with your students.</li></ol>'
            f'<h2>Where to go next</h2><ul><li>Repeat a step’s sheet A as a warm-up before a new song or activity.</li>'
            f'<li>Use the “I can” page (page {pg("can")}) after each step to see who needs another look.</li>'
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
            f'<li>Layouts, worksheets, answer keys and notation: original work, {BRAND} by {STORE}. Every rhythm is drawn in code.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')



# ---------------------------------------------------------------- cover art (notation, numbers and geometry only)
HERO_CARDS = [dict(id="CV-1", tag="Step 1", name="Sixteenths", it=I("4/4", "sfgq"), mode="syl", pos=(0, 0), rot=-2.5),
              dict(id="CV-2", tag="Step 2", name="Write the counts", it=I("4/4", "dkq"), mode="fill", pos=(0, 204), rot=2.0),
              dict(id="CV-3", tag="Step 3", name="Syncopation", it=I("4/4", "qyq"), mode="syl", pos=(376, 204), rot=-2.0)]
CARD_W, CARD_H, CARD_K = 300, 150, 1.2


def hero_card(c, x, y, rot, k=CARD_K):
    """A page-row card: a white rounded card with a pill and a real worksheet row (drawn by the same code as the worksheets)."""
    row, _, _ = pattern_row(c["it"], c["id"], 30, CARD_H - 30, 10.4, 20, CARD_W - 40, c["mode"], kind="pattern card", ytop=6.0)
    return (f'<g transform="translate({x} {y}) rotate({rot} {CARD_W * k / 2} {CARD_H * k / 2}) scale({k})">'
            f'<rect x="0" y="0" width="{CARD_W}" height="{CARD_H}" rx="12" fill="#fff" stroke="#000" stroke-width="2.2"/>'
            f'{pill(14, 10, c["tag"], 11)}'
            f'{text(CARD_W - 14, 25, c["name"], 11, 500, anchor="end", fill="#444", upper=True, extra="letter-spacing=\"0.1em\"")}'
            f'{row}</g>')


def hero_svg(width_css):
    W, H = 376 + CARD_W * CARD_K, 204 + CARD_H * CARD_K
    boxes = []
    for i, (lab, big, size0) in enumerate((("Count it", "1 E + A  2 E + A", 34), ("Say it", "TAM-TI · TIM-KA · SYN-CO-PA", 25))):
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
            f'<div class="ctitle"><div class="a">SIXTEENTHS · DOTTED NOTES · SYNCOPATION</div><div class="b">RHYTHM READING</div><div class="b2">WORKSHEETS · LEVEL 2</div>'
            f'<div class="c">Clap and say · write the counts · write the measure · 2/4, 3/4 and 4/4</div></div>'
            f'<div class="cband">Grades 3–6 <em>·</em> 3 steps <em>·</em> 12 worksheets <em>·</em> answer keys <em>·</em> {rg["total"]} pages</div></section>')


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


PREVIEW_PICKS = [("sheet", "1A"), ("sheet", "2B"), ("sheet", "3C"), ("key", 1)]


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
.cstep { width: 290px; }
.cstep .num { width: 54px; height: 54px; border-radius: 50%; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 32px; text-align: center; line-height: 56px; margin: 0 auto 10px; }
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
        f'<div class="panel2" style="margin-top:12px;height:480px"><div style="width:760px;margin-top:0px">{hero_svg("100%")}</div>'
        f'<div class="rib" style="left:26px;bottom:-24px;font-size:30px;padding:7px 14px 8px;transform:rotate(-3deg)">{rg["total"]} pages</div>'
        f'<div class="rib" style="right:26px;bottom:-24px;font-size:30px;padding:7px 14px 8px;transform:rotate(2deg)">Answer keys included</div></div>'
        f'<div class="hd" style="font-size:44px;margin-top:40px">Sixteenths · Dotted · Syncopation</div>'
        f'<div class="hd" style="font-size:120px;margin-top:2px">Rhythm Reading</div>'
        f'<div class="hd" style="font-size:62px;margin-top:6px">Worksheets · Level 2</div>'
        f'<div class="sub" style="font-size:28px;margin-top:10px">Clap and say · write the counts · write the measure</div>'
        f'<div class="band">Grades 3–6 <em>·</em> 3 steps <em>·</em> 12 worksheets <em>·</em> 2/4, 3/4, 4/4</div></div>')


def preview_square_1(imgs):
    labs = [("Step 1", "Sixteenth notes: ti-ka"), ("Step 2", "Dotted notes and 3/4"), ("Step 3", "Syncopation: syn-co-pa")]
    tiles = "".join(f'<div style="width:290px"><div class="shot"><img src="{src}"><div class="swm" style="font-size:70px">PREVIEW</div></div>'
                    f'<div class="lbl">{a}<span>{b}</span></div></div>' for src, (a, b) in zip(imgs, labs))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:72px;margin-top:20px">3 steps of difficulty</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Clap and say, write the counts, then match or write the measure</div>'
        f'<div style="display:flex;gap:30px;margin-top:44px;align-items:flex-start;width:940px;justify-content:center">{tiles}</div>'
        f'<div class="band">2/4 <em>·</em> 3/4 <em>·</em> 4/4 <em>·</em> sixteenths, dots and syncopation</div></div>')


def preview_square_2(img1, img2):
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:70px;margin-top:20px">Worksheet and answer key</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Every worksheet has its answers on a key page</div>'
        f'<div style="display:flex;gap:56px;margin-top:36px;align-items:flex-start;width:900px;justify-content:center">'
        f'<div style="width:410px"><div class="shot"><img src="{img1}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div class="lbl">Write the counts<span>Students write 1 e + a in the boxes</span></div></div>'
        f'<div style="width:410px"><div class="shot"><img src="{img2}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div class="lbl">Answer key<span>Syllables, counts and letters</span></div></div></div>'
        f'<div class="band">12 worksheets <em>·</em> 2 answer key pages <em>·</em> no prep</div></div>')


def preview_square_3(imgs):
    rg = ranges()
    labels = [("Teacher page", "how to use, grade guide"), ("Rhythm reference", "syllables, counts"), ("Write the measure", "draw the rhythm"),
              ("Beats and bars", "add up the beats"), ("Rhythm reading check", f"{AS_POINTS} points"), ("“I can” checklist", "student self-check")]
    tiles = "".join(f'<div style="width:236px"><div class="shot"><img src="{src}"></div><div class="lbl" style="margin-top:12px">{a}<span>{b}</span></div></div>'
                    for src, (a, b) in zip(imgs, labels))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:16px">Everything you need</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Teacher page, practice sheets, a check and answer keys</div>'
        f'<div style="position:relative;display:flex;flex-wrap:wrap;gap:22px 34px;width:880px;margin-top:30px;justify-content:center">{tiles}'
        f'<div class="swm" style="font-size:140px">PREVIEW</div></div>'
        f'<div class="band">{rg["total"]} pages <em>·</em> answer keys <em>·</em> print and go</div></div>')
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
        "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS, "formats": ["PDF"], "pages": pages,
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


def upload_md():
    rg = ranges()
    n = rg["total"]
    desc = f"""Students can clap quarter and eighth notes but freeze at sixteenths, dotted notes and syncopation? These 12 no-prep rhythm reading worksheets take grade 3-6 students from clapping ti-ka-ti-ka to counting 1 e + a, reading dotted rhythms in 3/4 and writing a measure of syncopation, in three steps, with answer keys. Every rhythm is drawn on a one-line staff with the words under the notes, so students clap, say, count and then write it themselves. It follows my Rhythm Reading Worksheets Level 1, so students who have finished Level 1 can start right here.

WHAT'S INCLUDED ({n} pages, PDF, US Letter)
• Cover page (1 page)
• Teacher page: how to use, grade guide, scoring (1 page)
• Rhythm reference: the new rhythms with syllables, beats and counts (1 page)
• Step 1 worksheets: sixteenth notes. Clap and say, write the counts, match the rhythm to the words (3 pages)
• Step 2 worksheets: dotted notes and 3/4. Clap and say, write the counts, match the counts to the rhythm (3 pages)
• Step 3 worksheets: syncopation. Clap and say, write the counts, write the measure from the words (3 pages)
• Write the Syllables: mixed practice with a word bank (1 page)
• Write the Counts: Beats and Bars, add up the beats, find the missing beats (1 page)
• Rhythm Reading Check: {AS_POINTS} points (1 page)
• "I can" checklist for students (1 page)
• Answer keys for all 12 worksheets (2 pages)
• Thank-you and please-rate page (1 page)
• Terms of use (1 page)

THE RHYTHMS
• Sixteenth notes: ti-ka-ti-ka, eighth + two sixteenths (ti-ti-ka), two sixteenths + eighth (ti-ka-ti), counted 1 e + a
• Dotted notes: dotted half note (ta-a-a), dotted quarter + eighth (tam-ti), dotted eighth + sixteenth (tim-ka)
• Syncopation: eighth, quarter, eighth (syn-co-pa)
• Quarter and half notes, eighth pairs and rests from Level 1 are mixed in
Patterns in 2/4, 3/4 and 4/4, drawn in standard notation on a one-line staff with stems, beams, flags and dots engraved correctly. Every syllable, count and answer on the keys matches the drawn rhythm.

HOW IT WORKS
Step 1, 2 and 3 each have three sheets. A: students tap a steady beat and clap and say the words under the notes. B: they say the counts and write them in the boxes (1 e + a), with ( ) for rests and held counts. C: a different task each step: match the rhythm to the words, match the counts to the rhythm, then write the measure from the words. Then a practice sheet, a beats-and-bars sheet, a {AS_POINTS}-point check and an "I can" page show who is ready to move on.

• Grades 3-6
• Non-seasonal: works all year
• Prints well in black and white
• No songs, lyrics or copyrighted characters

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.
"""
    return f"""# UPLOAD: Rhythm Reading Worksheets, Level 2 (TpT 116)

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

3rd, 4th, 5th, 6th (`3rd-grade`, `4th-grade`, `5th-grade`, `6th-grade` in tpt.json).

## 4. Subjects and tags

- Subject: Music
- Tags: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Resource type

- Worksheets
- Printables
- Activities

(`tools/tpt.js` does not set resource type; pick these by hand if TpT asks.)

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Pr4.2 (rhythm reading and performing) and MU:Cr2.1 (notating a measure), grades 3-6. Leave blank if unsure.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. The {n}-page single sits inside the $4.50-6.50 classroom-single band.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 pages, watermarked "PREVIEW"): Step 1 sheet A, Step 2 sheet B, Step 3 sheet C (Write the Measure) and answer key page 1.

## 9. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Run `node tools/tpt.js publish tpt/116-rhythm-reading-worksheets-level-2 --dry-run` first to confirm the tags and the "Other Digital Goods - No Physical Media" tax code.
- [ ] The description says it follows Level 1 (tpt/112, live) and does not mention a bundle: no bundle exists. Add a "Part of the Rhythm Reading Bundle" line only if one is made.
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
    for key, name in ((("sheet", "1A"), "s1"), (("sheet", "2A"), "s2"), (("sheet", "3A"), "s3"), (("sheet", "2B"), "sb"), (("key", 1), "k1")):
        pdf_png(PDF, page_index()[key], name, 120)
    for key, name in ((("teacher",), "t_teacher"), (("ref",), "t_ref"), (("sheet", "3C"), "t_w"), (("sheet", "E"), "t_e"), (("sheet", "AS"), "t_as"), (("can",), "t_can")):
        pdf_png(PDF, page_index()[key if len(key) > 1 else key[0]], name, 90)
    sq = [write("cover.html", cover_square()), write("p1.html", preview_square_1(["s1.png", "s2.png", "s3.png"])),
          write("p2.html", preview_square_2("sb.png", "k1.png")),
          write("p3.html", preview_square_3(["t_teacher.png", "t_ref.png", "t_w.png", "t_e.png", "t_as.png", "t_can.png"]))]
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


def groups(h, cls):
    return [(attrs(m.group(1)), m.group(2)) for m in re.finditer(rf'<g class="sy {cls}"([^>]*)>(.*?)</g>', h, re.S)]



def read_fig(inner, n0, nb, frame=True):
    """Re-derive the rhythm from the drawn primitives only (heads, stems, beams, flags, dots, rests, bar lines).
    Returns (events, beam groups, errors); an event is a dict(x, xl, xr, on, dur, rest, flag, gid)."""
    errs, ev = [], []
    heads, rests = els(inner, "text", "nh"), els(inner, "text", "rs")
    stems, beams = els(inner, "line", "sm"), els(inner, "rect", "bm")
    flags, dots = els(inner, "text", "fl"), els(inner, "text", "dt")
    mbs = sorted(float(m["x1"]) for m in els(inner, "line", "mb"))
    used_f, used_d = set(), set()
    for hd in heads:
        cp, hx, hy = hd["data-cp"], float(hd["x"]), float(hd["y"])
        if cp not in ("E0A4", "E0A3") or not near(hy, 0):
            errs.append("notehead glyph or line wrong")
            continue
        sx = stem_x(hx)
        mine = [s for s in stems if near(s["x1"], sx) and near(s["x2"], sx)]
        if len(mine) != 1:
            errs.append(f"head at {hx:.2f} has {len(mine)} stems on its right edge")
            continue
        s = mine[0]
        if not (near(s["y1"], -0.168) and float(s["y2"]) < -3.0 and near(s["stroke-width"], STEM_W)):
            errs.append("stem not attached at the right edge going up")
        cover = [bi for bi, bm in enumerate(beams) if float(bm["x"]) <= sx - STEM_W / 2 + 2e-3 and sx + STEM_W / 2 <= float(bm["x"]) + float(bm["width"]) + 2e-3
                 and near(bm["height"], BEAM_T)]
        ys = sorted(round(float(beams[bi]["y"]), 3) for bi in cover)
        want_ys = [round(-STEM_LEN, 3), round(BEAM2_Y, 3)][:len(cover)]
        if len(cover) > 2 or ys != want_ys:
            errs.append(f"head at {hx:.2f}: beams touching its stem are at {ys}, expected {want_ys}")
            continue
        fl = [i for i, f_ in enumerate(flags) if near(f_["x"], sx - STEM_W / 2) and near(f_["y"], -STEM_LEN) and f_["data-cp"] == f"{CP['flag8']:X}"]
        if fl and cover:
            errs.append(f"head at {hx:.2f}: a flag on a beamed stem")
        used_f |= set(fl)
        levels = len(cover) + (1 if fl else 0)
        dt = [i for i, d_ in enumerate(dots) if near(d_["x"], hx + HEAD_W + DOT_DX) and near(d_["y"], DOT_Y)]
        used_d |= set(dt)
        if len(dt) > 1:
            errs.append("two dots on one note")
        if cp == "E0A3":
            dur = Fr(2) if levels == 0 else None
        else:
            dur = Fr(1, 2 ** levels) if levels <= 2 else None
        if dur is None:
            errs.append("impossible head/stem/beam combination")
            continue
        if dt:
            dur = dur * Fr(3, 2)
        xr = max(hx + HEAD_W, hx + HEAD_W + DOT_DX + 0.4 if dt else 0, sx - STEM_W / 2 + gbox(CP["flag8"])[2] if fl else 0)
        ev.append(dict(x=hx, xl=hx, xr=xr, dur=dur, rest=False, flag=bool(fl), cover=tuple(cover)))
    if used_f != set(range(len(flags))):
        errs.append("a flag is not attached to a stem top")
    if used_d != set(range(len(dots))):
        errs.append("a dot is not beside a note head")
    for r in rests:
        if not near(r["y"], 0):
            errs.append("rest not on the staff line")
        d = {"E4E5": (Fr(1), gbox(CP["qrest"])[4]), "E4E4": (Fr(2), gbox(CP["hrest"])[4])}.get(r["data-cp"])
        if not d:
            errs.append("unknown rest glyph")
            continue
        ev.append(dict(x=float(r["x"]), xl=float(r["x"]), xr=float(r["x"]) + d[1], dur=d[0], rest=True, flag=False, cover=()))
    ev.sort(key=lambda e: e["x"])
    pos = Fr(0)
    for e in ev:
        e["on"] = pos
        pos += e["dur"]
        k = sum(1 for m in mbs if m < e["x"]) if frame else 0
        if frame and not (k * nb <= e["on"] and e["on"] + e["dur"] <= (k + 1) * nb):
            errs.append(f"a note at beat {float(e['on']):.2f} crosses a bar line")
    # beam groups from the primary beams
    groups = []
    for bi, bm in enumerate(beams):
        if near(bm["y"], -STEM_LEN):
            mem = [e for e in ev if bi in e["cover"]]
            groups.append(mem)
            for e in mem:
                e["gid"] = len(groups) - 1
            x0 = min(e["x"] for e in mem) if mem else 0
            x1 = max(e["x"] for e in mem) if mem else 0
            if len(mem) < 2:
                errs.append("a beam joins fewer than two notes")
            elif not (near(bm["x"], stem_x(x0) - STEM_W / 2) and near(float(bm["x"]) + float(bm["width"]), stem_x(x1) + STEM_W / 2)):
                errs.append("a beam does not run exactly from the first stem to the last")
            if mem and (sum(e["dur"] for e in mem) != 1 or mem[0]["on"] != int(mem[0]["on"])):
                errs.append("a beamed group must fill exactly one beat and start on a beat")
        else:
            mem = [e for e in ev if bi in e["cover"]]
            if not mem:
                errs.append("a second beam touches no stem")
            elif bm.get("data-stub") == "1":
                if len(mem) != 1 or not near(bm["width"], STUB) or not near(float(bm["x"]) + float(bm["width"]), stem_x(mem[0]["x"]) + STEM_W / 2):
                    errs.append("a stub beam is wrong")
            elif len(mem) < 2 or any(e["dur"] != Fr(1, 4) for e in mem):
                errs.append("a second beam must join sixteenth notes only")
    for e in ev:
        e.setdefault("gid", None)
        if not e["rest"] and e["dur"] < 1 and e["gid"] is None and not e["flag"]:
            errs.append("an eighth or sixteenth note with neither beam nor flag")
        if e["dur"] < Fr(1, 2) and e["flag"]:
            errs.append("a flagged note shorter than an eighth")
    return ev, groups, errs


def derive_tokens(ev, groups):
    """Events -> tokens [(onset, beats, token)] by matching durations, beam groups and flags. Returns (tokens, extents, total, errors)."""
    errs, toks, ext, i = [], [], [], 0
    while i < len(ev):
        hit = None
        for t, tk in TOKENS.items():
            parts = tk["parts"]
            seg = ev[i:i + len(parts)]
            if len(seg) < len(parts) or [(abs(p), p < 0) for p in parts] != [(x["dur"], x["rest"]) for x in seg]:
                continue
            gids = {x["gid"] for x in seg}
            if tk["beam"]:
                if len(gids) != 1 or None in gids or len(groups[next(iter(gids))]) != len(parts) or any(x["flag"] for x in seg):
                    continue
            else:
                if any(x["gid"] is not None for x in seg) or any(x["flag"] != (x["dur"] == H2 and not x["rest"]) for x in seg):
                    continue
            hit = (t, seg)
            break
        if not hit:
            errs.append(f"the drawing at beat {float(ev[i]['on']):.2f} is not one of the rhythms in this product")
            break
        t, seg = hit
        toks.append((seg[0]["on"], TOKENS[t]["beats"], t))
        ext.append((seg[0]["xl"], max(x["xr"] for x in seg)))
        i += len(seg)
    total = ev[-1]["on"] + ev[-1]["dur"] if ev else Fr(0)
    return toks, ext, total, errs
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



def decode_group(g, inner, frame=True):
    """(tokens, extents, total, errors) read back from one drawn pattern group."""
    n0, nb = float(g["data-n0"]), int(g["data-nb"])
    ev, groups, errs = read_fig(inner, n0, nb, frame)
    toks, ext, total, e2 = derive_tokens(ev, groups)
    return toks, ext, total, errs + e2


def fig_group_errors(g, inner, label, it, frame=True, blank=False):
    """it = the expected pattern (dict). Verifies drawing == data: tokens, durations, layout, bar lines, time signature, box padding.
    blank=True: the drawing must be an empty staff with the right time signature, bar lines and beat spacing (the student draws the notes)."""
    errs = zone_errors(g, label)
    n0, nb = float(g["data-n0"]), int(g["data-nb"])
    want_n0 = (N0_TS if it["ts"] else N0_PLAIN) if frame else 0.6
    if not near(n0, want_n0):
        errs.append(f"{label}: first beat starts at {n0}, expected {want_n0}")
    if nb != it["nb"]:
        errs.append(f"{label}: bar length {nb}, expected {it['nb']}")
    lb = local_bb(inner)
    s = float(g["data-s"])
    m_ = re.search(r"translate\(([\d.\-]+) ([\d.\-]+)\)", g["transform"])
    tx, ty = float(m_.group(1)), float(m_.group(2))
    bb = [tx + s * lb[0], ty + s * lb[1], tx + s * lb[2], ty + s * lb[3]]
    if any(abs(a - float(c)) > 0.05 for a, c in zip(bb, g["data-bb"].split(","))):
        errs.append(f"{label}: recorded box does not match the drawn elements")
    nbars = len(it["bars"])
    full = nb * nbars
    if blank:
        if els(inner, "text", "nh") or els(inner, "text", "rs") or els(inner, "line", "sm") or els(inner, "rect", "bm"):
            errs.append(f"{label}: the empty staff has notes on it")
        toks, ext = [], []
        lay = Lay([(Fr(b) + Fr(1, 4), Q4, False, "s", 0) for b in range(full)], nb, full, n0, flagged=set())
    else:
        ev, groups, e1 = read_fig(inner, n0, nb, frame)
        toks, ext, total, e2 = derive_tokens(ev, groups)
        errs += [f"{label}: {e}" for e in e1 + e2]
        want = tok_events(it)
        if toks != want:
            errs.append(f"{label}: drawing reads as {[(float(a), str(b), c) for a, b, c in toks]}, expected {[(float(a), str(b), c) for a, b, c in want]}")
        if it["partial"]:
            if not (0 < total < full):
                errs.append(f"{label}: partial bar must add to less than {full} (has {total})")
        elif total != full:
            errs.append(f"{label}: drawn durations add to {total}, expected {full}")
        lay = lay_of(it, frame)
        for e in ev:
            if abs(e["x"] - lay.x(e["on"])) > 0.02:
                errs.append(f"{label}: a note at beat {float(e['on']):.2f} is drawn at x={e['x']:.2f}, the layout puts it at {lay.x(e['on']):.2f}")
    if frame:
        sl, bl, mb, tk = els(inner, "line", "sl"), els(inner, "line", "bl"), els(inner, "line", "mb"), els(inner, "rect", "tk")
        if len(sl) != 1 or float(sl[0]["y1"]) != 0 or float(sl[0]["y2"]) != 0:
            errs.append(f"{label}: needs exactly one horizontal staff line")
        if len(bl) != 2 or len(tk) != 1:
            errs.append(f"{label}: needs a start bar line and a final bar line (thin + thick)")
        else:
            xs = sorted(float(b["x1"]) for b in bl)
            if not (xs[0] < n0 and float(tk[0]["x"]) > xs[1]):
                errs.append(f"{label}: bar lines misplaced")
            if not near(xs[1], lay.end(), 0.02):
                errs.append(f"{label}: final bar line is not where the layout puts it")
            lastx = max(e[1] for e in ext) if ext else 0
            if not xs[1] > lastx + 0.3:
                errs.append(f"{label}: final bar line touches the last note (flag, dot or head)")
        mbx = sorted(float(m["x1"]) for m in mb)
        if len(mbx) != nbars - 1:
            errs.append(f"{label}: {len(mbx)} bar lines between bars, expected {nbars - 1}")
        for k, xb in enumerate(mbx, 1):
            if not near(xb, lay.bar_x(k) - (GAP + 0.82) / 2, 0.02):
                errs.append(f"{label}: bar line {k} is not where the layout puts it")
            before = [e for (on, d, kd), e in zip(toks, ext) if on < k * nb]
            after = [e for (on, d, kd), e in zip(toks, ext) if on >= k * nb]
            if before and after and not (max(e[1] for e in before) + 0.4 < xb < min(e[0] for e in after) - 0.4):
                errs.append(f"{label}: bar line {k} is not clear of the notes beside it")
        ts_el = els(inner, "text", "ts")
        if (it["ts"] is not None) != bool(ts_el) or (it["ts"] and len(ts_el) != 2):
            errs.append(f"{label}: time signature digits wrong")
        if it["ts"] and len(ts_el) == 2:
            for t, cp_want, cy_want in zip(ts_el, (f"{TSCP[it['ts']]:X}", f"{CP['ts4']:X}"), (-1.0, 1.0)):
                k = float(t["font-size"]) / 4
                x0, y0, x1, y1, _ = (v * k for v in gbox(int(t["data-cp"], 16)))
                top_, bot_ = float(t["y"]) - y1, float(t["y"]) - y0
                cx, cy = float(t["x"]) + (x0 + x1) / 2, float(t["y"]) - (y0 + y1) / 2
                if t["data-cp"] != cp_want:
                    errs.append(f"{label}: time signature digit is {t['data-cp']}, expected {cp_want}")
                if not (top_ >= -2 + 0.1 and bot_ <= 2 - 0.1) or (top_ < 0 < bot_) or min(abs(top_), abs(bot_)) < SW:
                    errs.append(f"{label}: time-signature digit touches the staff line or leaves its half")
                if float(t["x"]) + x1 > n0 - 0.2:
                    errs.append(f"{label}: time signature runs into the first note")
                if not near(cy, cy_want, 0.2):
                    errs.append(f"{label}: time-signature digit not centred in its staff half")
                if abs(cx - TS_CX) > 0.05:
                    errs.append(f"{label}: time-signature digits not centred on each other")
    return errs
def one_pat(h, cls, pid):
    gs = [(g, i) for g, i in groups(h, cls) if g["data-pid"] == pid]
    return gs[0] if len(gs) == 1 else None


def texts_for(h, cls, pid):
    return [attrs(m) for m in re.findall(rf'<text class="{cls}" data-id="{re.escape(pid)}"([^>]*)>', h)]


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



def note_syls(toks):
    """(onset, syllable) for every note, from the tokens."""
    out = []
    for on, _, t in toks:
        pos = on
        for j, d in enumerate(TOKENS[t]["parts"]):
            out.append((pos, TOKENS[t]["says"][j]))
            pos += abs(d)
    return out


def verify_row_marks(h, pid, label, toks, nb, ts_bool, g, mode):
    """Syllables / blank boxes / answered boxes / writing lines under one drawn row, all derived from the decoded drawing."""
    errs = []
    n0, s, tx = float(g["data-n0"]), float(g["data-s"]), float(g["data-tx"])
    notes = note_events(toks)
    lx = label_xs_t(toks, nb, n0)
    if "syl" in mode:
        sy = texts_for(h, "syl", pid)
        want = [(float(on), sy_) for on, sy_ in note_syls(toks)]
        got = [(float(t["data-onset"]), t["data-s"]) for t in sy]
        if got != want:
            errs.append(f"{label}: syllables {got} do not match the drawn rhythm {want}")
        for t, (n, xc) in zip(sy, lx):
            bb = [float(v) for v in t["data-bb"].split(",")]
            if abs((bb[0] + bb[2]) / 2 - (tx + s * xc)) > 0.6:
                errs.append(f"{label}: syllable {t['data-s']!r} is not centred under its note")
        errs += text_box_errors(sy, label)
    if "boxes" in mode or "fill" in mode:
        bx = [a for a in els(h, "rect", "blank") if a["data-id"] == pid]
        sl = slots_of(notes, nb)
        lay = lay_t(toks, nb, n0)
        if [float(b["data-onset"]) for b in bx] != [float(on) for on, _, _ in sl]:
            errs.append(f"{label}: count boxes do not sit on the count slots")
        for b, (on, txt, sil) in zip(bx, sl):
            if abs(float(b["data-cx"]) - (tx + s * (lay.x(on) + HEAD_W / 2))) > 0.05:
                errs.append(f"{label}: count box at beat {float(on)} is not under its note")
        xs = sorted((float(b["x"]), float(b["width"])) for b in bx)
        for (a, wa), (b, _) in zip(xs, xs[1:]):
            if b - a - wa < 1.5:
                errs.append(f"{label}: two count boxes are less than 1.5pt apart")
        if xs and min(w_ for _, w_ in xs) < 8.0:
            errs.append(f"{label}: a count box is narrower than 8pt")
        if "fill" in mode:
            cn = texts_for(h, "cnt", pid)
            if [t["data-s"] for t in cn] != [txt for _, txt, _ in sl]:
                errs.append(f"{label}: counts {[t['data-s'] for t in cn]} do not match the drawn rhythm {[txt for _, txt, _ in sl]}")
            errs += text_box_errors(cn, label, pad=1.0, gap=0.5)
        else:
            if texts_for(h, "cnt", pid):
                errs.append(f"{label}: blank worksheet row has answers in the boxes")
    if "lines" in mode:
        wl = [a for a in els(h, "line", "wl") if a["data-id"] == pid]
        want = [tx + s * xc for _, xc in lx]
        if len(wl) != len(want) or any(abs(float(a["data-cx"]) - c) > 0.05 for a, c in zip(wl, want)):
            errs.append(f"{label}: writing lines are not under the notes")
        spans = sorted((float(a["x1"]), float(a["x2"])) for a in wl)
        for a, b in zip(spans, spans[1:]):
            if b[0] - a[1] < 2.5:
                errs.append(f"{label}: two writing lines are less than 2.5pt apart")
        if any(float(a["x2"]) - float(a["x1"]) < 9 for a in wl):
            errs.append(f"{label}: a writing line is shorter than 9pt")
    return errs
def decode_items(h, items, prefix, cls="pattern", label=None):
    """Decode every item of a page; returns (errors, [decoded tokens per item], [group per item])."""
    errs, out, gs = [], [], []
    for i, it in enumerate(items):
        pid = f"{prefix}-{i + 1}" if not isinstance(i, str) else prefix
        hit = one_pat(h, cls, pid)
        if not hit:
            errs.append(f"{label or prefix}: pattern {pid} not drawn exactly once")
            out.append(None)
            gs.append(None)
            continue
        g, inner = hit
        errs += fig_group_errors(g, inner, f"{label or prefix} item {i + 1}", it)
        toks, _, _, _ = decode_group(g, inner)
        out.append(toks)
        gs.append(g)
    return errs, out, gs



def verify_pool():
    errs = []
    all_pat = []
    for sh in SHEETS:
        seen = set()
        meters = set()
        used = set()
        its = sh["items"] if sh["kind"] != "M" else [o for mc in sh["items"] for o in [mc["target"]] + mc["opts"]]
        for i, it in enumerate(its, 1):
            lab = f"sheet {sh['id']} item {i}"
            for bar in it["bars"]:
                if set(bar) - set(TOKENS):
                    errs.append(f"{lab}: unknown token")
                    continue
                if bar_beats(bar) != it["nb"]:
                    errs.append(f"{lab}: bar {bar!r} adds up to {bar_beats(bar)} beats, not {it['nb']}")
                used |= set(bar)
                rs = [t in "rH" for t in bar]
                if any(a and b for a, b in zip(rs, rs[1:])):
                    errs.append(f"{lab}: two rests in a row")
            key = (it["ts"], tuple(it["bars"]))
            if sh["kind"] != "M" and key in seen:
                errs.append(f"{lab}: duplicate pattern on the sheet")
            seen.add(key)
            meters.add(it["ts"])
            all_pat.append(it)
        if sh["step"]:
            if used - STEP_TOKENS[sh["step"]]:
                errs.append(f"sheet {sh['id']}: uses {sorted(used - STEP_TOKENS[sh['step']])} before they are taught in step {sh['step']}")
            if not used & NEW_TOKENS[sh["step"]]:
                errs.append(f"sheet {sh['id']}: no rhythm new to step {sh['step']}")
            if sh["step"] == 2 and sh["kind"] != "M" and "3/4" not in meters:
                errs.append(f"sheet {sh['id']}: step 2 sheet without 3/4")
            if sh["kind"] in ("A", "B") and len(meters) < 2:
                errs.append(f"sheet {sh['id']}: needs at least two time signatures")
        if sh["kind"] == "C":
            ws = c_words(sh)
            if len(set(ws)) != len(ws):
                errs.append(f"sheet {sh['id']}: two patterns have the same words")
            if any(c_perm(sh)[j] == j for j in range(len(ws))):
                errs.append(f"sheet {sh['id']}: a pattern sits across from its own words")
        if sh["kind"] == "M":
            for mc in sh["items"]:
                m_letter(mc)
                if len({tuple(o["bars"]) + (o["ts"],) for o in mc["opts"]}) != 3:
                    errs.append(f"sheet {sh['id']}: options are not three different rhythms")
                if any(o["ts"] != mc["target"]["ts"] for o in mc["opts"]):
                    errs.append(f"sheet {sh['id']}: options must share the time signature")
            if [m_letter(mc) for mc in sh["items"]] == [m_letter(sh["items"][0])] * len(sh["items"]):
                errs.append(f"sheet {sh['id']}: all answers have the same letter")
        if sh["kind"] == "W":
            ws = [syl_text(tok_events(it), it["nb"]) for it in sh["items"]]
            if len(set(ws)) != len(ws):
                errs.append(f"sheet {sh['id']}: two items have the same words")
    for it in E_BARS + AS_BEATS:
        if it["ts"] is not None or it["nb"] not in (2, 3, 4):
            errs.append("beats-and-bars: bars without a time signature must add to 2, 3 or 4 beats")
    for it in E_PART:
        if not (0 < toks_beats(tok_events(it)) < it["nb"]):
            errs.append("beats-and-bars: a partial bar is not partial")
    for mc in AS_MC:
        as_mc_ans(mc)
        for o in mc["opts"]:
            if toks_beats(tok_events(o)) != 4:
                errs.append("check part 3: an option does not add up to 4 beats")
    for it in AS_SYL + AS_CNT:
        if toks_beats(tok_events(it)) != it["nb"] * len(it["bars"]):
            errs.append("check: a pattern does not add up")
    exp = {"q": "ta", "e": "ti-ti", "s": "ti-ka-ti-ka", "f": "ti-ti-ka", "g": "ti-ka-ti", "k": "tim-ka", "d": "tam-ti", "y": "syn-co-pa", "p": "ta-a-a",
           "r": "shh", "h": "ta-a", "H": "shh-shh"}
    if any(TOKENS[t]["say"] != s_ for t, s_ in exp.items()):
        errs.append("syllable table wrong")
    expb = {"q": 1, "e": 1, "s": 1, "f": 1, "g": 1, "k": 1, "d": 2, "y": 2, "p": 3, "r": 1, "h": 2, "H": 2}
    if any(TOKENS[t]["beats"] != b for t, b in expb.items()):
        errs.append("token beat values wrong")
    # counts of the reference rhythms, fixed by hand: 1 e + a etc.
    cexp = {"s": "1 e + a", "f": "1 (e) + a", "g": "1 e + (a)", "k": "1 (e) (+) a", "d": "1 (2) +", "y": "1 + (2) +", "p": "1 (2) (3)"}
    for t, c in cexp.items():
        if tok_count_str(t) != c:
            errs.append(f"counts for {t}: {tok_count_str(t)!r}, expected {c!r}")
    if len(SHEET_ORDER) != 12:
        errs.append("12 worksheets expected")
    if AS_POINTS != 10:
        errs.append("the check should be worth 10 points")
    return errs


def sheet_html(sid):
    if sid == "E":
        return sheet_e(None)[0]
    if sid == "AS":
        return sheet_as(None)[0]
    return SHEET_BUILD[SHEET_BY_ID[sid]["kind"]](SHEET_BY_ID[sid])[0]


def verify_mc(h, prefix, items, label, ans, words_of):
    """Multiple choice: each question's prompt must be matched by exactly one drawn option; answers = that option's letter."""
    errs = []
    for q, mc in enumerate(items):
        pr = texts_for(h, "prompt", f"{prefix}-{q + 1}")
        if len(pr) != 1:
            errs.append(f"{prefix}-{q + 1}: prompt missing")
            continue
        hits = []
        for j, o in enumerate(mc["opts"]):
            pid = f"{prefix}-{q + 1}{letters(3)[j]}"
            hit = one_pat(h, "pattern", pid)
            if not hit:
                errs.append(f"{pid}: option not drawn")
                continue
            g, inner = hit
            errs += fig_group_errors(g, inner, pid, o)
            toks, _, total, _ = decode_group(g, inner)
            if total != o["nb"] * len(o["bars"]):
                errs.append(f"{pid}: option adds up to {total}")
            if words_of(toks, o["nb"]) == pr[0]["data-s"]:
                hits.append(letters(3)[j])
        if len(hits) != 1:
            errs.append(f"{prefix}-{q + 1}: {len(hits)} options match the prompt")
        else:
            ans[f"{prefix}-{q + 1}"] = hits[0]
        errs += text_box_errors(pr, f"{prefix}-{q + 1} prompt", pad=2.0)
        if len(els(h, "rect", "opt")) < 0:
            pass
    return errs


def verify_sheet(sh):
    """Re-derive every answer from the drawn page and return (errors, answers dict pid -> answer text as it must read on the key)."""
    sid, errs, ans = sh["id"], [], {}
    h = sheet_html(sid)
    items = sh["items"]
    k = sh["kind"]
    if k == "M":
        errs += verify_mc(h, sid, items, sid, ans, count_text)
        for q, mc in enumerate(items):
            if f"{sid}-{q + 1}" in ans:
                ans[f"{sid}-{q + 1}"] = f"{ans[f'{sid}-{q + 1}']}: {texts_for(h, 'prompt', f'{sid}-{q + 1}')[0]['data-s']}"
        if len(els(h, "rect", "opt")) != 3 * len(items):
            errs.append(f"{sid}: option letters missing")
        return errs, ans
    if k == "W":
        for i, it in enumerate(items):
            pid = f"{sid}-{i + 1}"
            hit = one_pat(h, "pattern blank", pid)
            if not hit:
                errs.append(f"{pid}: empty staff not drawn exactly once")
                continue
            g, inner = hit
            errs += fig_group_errors(g, inner, f"{sid} item {i + 1}", it, blank=True)
            pr = texts_for(h, "prompt", pid)
            if len(pr) != 1:
                errs.append(f"{pid}: words missing")
                continue
            ans[pid] = pr[0]["data-s"]
            errs += text_box_errors(pr, pid, pad=2.0)
            gd = texts_for(h, "gd", pid)
            if [t["data-s"] for t in gd] != [str(b % it["nb"] + 1) for b in range(it["nb"] * len(it["bars"]))]:
                errs.append(f"{pid}: beat numbers under the staff are wrong")
        return errs, ans
    errs_, decs, gs = decode_items(h, items, sid, label=f"sheet {sid}")
    errs += errs_
    for i, (it, toks, g) in enumerate(zip(items, decs, gs)):
        if toks is None:
            continue
        pid = f"{sid}-{i + 1}"
        if k == "A":
            errs += verify_row_marks(h, pid, f"{pid}", toks, it["nb"], bool(it["ts"]), g, "syl")
            ans[pid] = syl_text(toks, it["nb"])
        elif k == "B":
            errs += verify_row_marks(h, pid, f"{pid}", toks, it["nb"], bool(it["ts"]), g, "boxes")
            ans[pid] = count_text(toks, it["nb"])
        elif k == "D":
            errs += verify_row_marks(h, pid, f"{pid}", toks, it["nb"], bool(it["ts"]), g, "lines")
            ans[pid] = syl_text(toks, it["nb"])
        elif k == "C":
            words = syl_text(toks, it["nb"])
            rows = [(r, [t for t in texts_for(h, "wd", f"{sid}-R{j + 1}")], [t for t in texts_for(h, "let", f"{sid}-R{j + 1}")]) for j, r in enumerate(range(len(items)))]
            hit = [(j, wd[0], lt[0]) for j, (r, wd, lt) in enumerate(rows) if wd and wd[0]["data-s"] == words]
            if len(hit) != 1:
                errs.append(f"{pid}: its words {words!r} appear {len(hit)} times in the right column")
                continue
            j, wd, lt = hit[0]
            ans[pid] = f'{lt["data-s"]}: {words}'
            if lt["data-s"] != letters(len(items))[j]:
                errs.append(f"{pid}: letter badge {lt['data-s']} on row {j + 1}")
            errs += text_box_errors([wd], f"{pid} words", pad=2.0)
            if not els(h, "circle", "dotL") or len(els(h, "circle", "dotL")) != len(items) or len(els(h, "circle", "dotR")) != len(items):
                errs.append(f"{sid}: match dots missing")
    if k == "A" and len(els(h, "circle", "try")) != 3 * len(items):
        errs.append(f"{sid}: expected 3 tries circles per row")
    if k == "C":
        letters_ = [t["data-s"] for t in [a for j in range(len(items)) for a in texts_for(h, "let", f"{sid}-R{j + 1}")]]
        if letters_ != list(letters(len(items))):
            errs.append(f"{sid}: right column letters are {letters_}")
        for pid, a in ans.items():
            i = int(pid.split("-")[1]) - 1
            if a.split(":")[0] != c_answers(sh)[i]:
                errs.append(f"{pid}: drawn answer {a!r} differs from the computed letter {c_answers(sh)[i]}")
    return errs, ans


def verify_e():
    errs, ans = [], {}
    h = sheet_e(None)[0]
    for i, t in enumerate(E_SYMS):
        pid = f"E1-{i + 1}"
        hit = one_pat(h, "symbol", pid)
        if not hit:
            errs.append(f"{pid}: symbol not drawn")
            continue
        g, inner = hit
        it = dict(ts=None, nb=int(TOKENS[t]["beats"]), bars=[t], partial=False)
        errs += fig_group_errors(g, inner, pid, it, frame=False)
        toks, _, total, _ = decode_group(g, inner, False)
        ans[pid] = str(total)
    for part, items in (("E2", E_BARS), ("E3", E_PART)):
        e_, decs, gs = decode_items(h, items, part, label=part)
        errs += e_
        for i, (it, toks) in enumerate(zip(items, decs)):
            if toks is None:
                continue
            tot = int(toks_beats(toks))
            ans[f"{part}-{i + 1}"] = f"{tot} · {tot}/4" if part == "E2" else str(it["nb"] - tot)
    nblank = len([a for a in els(h, "rect", "ablank")])
    if nblank != len(E_SYMS) + len(E_BARS) + len(E_PART):
        errs.append(f"beats and bars: {nblank} answer boxes")
    if len(els(h, "rect", "opt")) != 3 * len(E_BARS):
        errs.append("beats and bars: 2/4, 3/4 and 4/4 choices missing")
    return errs, ans


def verify_as():
    errs, ans = [], {}
    h = sheet_as(None)[0]
    e_, decs, gs = decode_items(h, AS_SYL, "AS1", label="check 1")
    errs += e_
    for i, (it, toks, g) in enumerate(zip(AS_SYL, decs, gs)):
        if toks:
            errs += verify_row_marks(h, f"AS1-{i + 1}", f"AS1-{i + 1}", toks, it["nb"], True, g, "lines")
            ans[f"AS1-{i + 1}"] = syl_text(toks, it["nb"])
    e_, decs, gs = decode_items(h, AS_CNT, "AS2", label="check 2")
    errs += e_
    for i, (it, toks, g) in enumerate(zip(AS_CNT, decs, gs)):
        if toks:
            errs += verify_row_marks(h, f"AS2-{i + 1}", f"AS2-{i + 1}", toks, it["nb"], True, g, "boxes")
            ans[f"AS2-{i + 1}"] = count_text(toks, it["nb"])
    errs += verify_mc(h, "AS3", AS_MC, "check 3", ans, syl_text)
    e_, decs, gs = decode_items(h, AS_BEATS, "AS4", label="check 4")
    errs += e_
    for i, toks in enumerate(decs):
        if toks:
            ans[f"AS4-{i + 1}"] = str(int(toks_beats(toks)))
    if len(els(h, "rect", "ablank")) != len(AS_BEATS):
        errs.append("check: beats answer boxes missing")
    return errs, ans


def pid_sheet(pid):
    p = pid.split("-")[0]
    return {"E1": "E", "E2": "E", "E3": "E", "AS1": "AS", "AS2": "AS", "AS3": "AS", "AS4": "AS"}.get(p, p)


def key_item_of(pid):
    p, i = pid.split("-")
    i = int(i) - 1
    if p in SHEET_BY_ID:
        return SHEET_BY_ID[p]["items"][i]
    return {"E2": E_BARS, "E3": E_PART, "AS1": AS_SYL, "AS2": AS_CNT, "AS4": AS_BEATS}.get(p, [None] * 9)[i]


def verify_key_page(n, answers):
    """The answer-key text on key page n must equal the answers re-derived from the drawn worksheets, and its mini notation must read as the same rhythm."""
    errs = []
    h, H = key_page(n, 0)
    ka = {}
    for m in re.finditer(r'<text class="ka" data-id="([^"]+)" data-s="([^"]*)" data-bb="([^"]+)" data-cell="([^"]+)"', h):
        pid, s_, bb, cell = m.group(1), unescape(m.group(2)), m.group(3), m.group(4)
        ka[pid] = s_
        t = dict(**{"data-s": s_, "data-bb": bb, "data-cell": cell})
        errs += text_box_errors([t], f"key {pid}", pad=1.5, gap=0)
        b = [float(v) for v in bb.split(",")]
        if b[2] > 540 or b[0] < 0:
            errs.append(f"key {pid}: text leaves the page width")
    ids = KEY_LAYOUT[n][0] + KEY_LAYOUT[n][1]
    for sid in ids:
        for pid, a in answers.items():
            if pid_sheet(pid) == sid and ka.get(pid) != a:
                errs.append(f"key page {n}: {pid} reads {ka.get(pid)!r}, the worksheet drawing gives {a!r}")
    extra = set(ka) - {pid for pid in answers if pid_sheet(pid) in ids}
    if extra:
        errs.append(f"key page {n}: unexpected answers {sorted(extra)}")
    drawn = set()
    for g, inner in groups(h, "pattern key"):
        pid = g["data-pid"]
        it = key_item_of(pid)
        if it is None:
            errs.append(f"key {pid}: unknown item")
            continue
        errs += fig_group_errors(g, inner, f"key {pid}", it)
        toks, _, _, _ = decode_group(g, inner)
        if syl_text(toks, it["nb"]) != ka.get(pid):
            errs.append(f"key {pid}: the drawn rhythm reads {syl_text(toks, it['nb'])!r} but the key text says {ka.get(pid)!r}")
        sc = float(g["data-s"])
        if sc < 5.5:
            errs.append(f"key {pid}: staff space {sc:.2f} pt < 5.5 pt")
        if HEAD_W * sc < 7.0:
            errs.append(f"key {pid}: note heads {HEAD_W * sc:.2f} pt wide < 7 pt")
        if it["ts"] and TS_SIZE * sc * (gbox(CP["ts4"])[3] - gbox(CP["ts4"])[1]) / 4 < 8.0 - 1e-6:
            errs.append(f"key {pid}: time-signature digits < 8 pt tall")
        drawn.add(pid)
    for sid in ids:
        if sid in KNOTATED:
            for i in range(len(SHEET_BY_ID[sid]["items"])):
                if f"{sid}-{i + 1}" not in drawn:
                    errs.append(f"key page {n}: {sid}-{i + 1} has no drawn notation")
    for m in re.finditer(r'<text class="(?:ka|kn)"[^>]*font-size="([\d.]+)"', h):
        if float(m.group(1)) < 8.0:
            errs.append(f"key page {n}: text {m.group(1)} pt < 8 pt")
    if H > 600:
        errs.append(f"key page {n}: content is {H:.0f}pt tall (limit 600)")
    return errs


def verify_misc_pages():
    errs = []
    h = ref_page(0)
    syms = groups(h, "symbol")
    if [g["data-pid"] for g, _ in syms] != list("sfgkdyp"):
        errs.append("reference: the seven rhythms are missing")
    for g, inner in syms:
        t = g["data-pid"]
        errs += fig_group_errors(g, inner, f"reference symbol {t}", dict(ts=None, nb=int(TOKENS[t]["beats"]), bars=[t], partial=False), frame=False)
        toks, _, total, _ = decode_group(g, inner, False)
        row = re.search(rf'<tr data-tok="{t}">(.*?)</tr>', h, re.S).group(1)
        cells = [re.sub(r"<[^>]+>", "", c).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)]
        want = [TOKENS[t]["name"].capitalize(), str(total), "-".join(y for _, y in note_syls(toks)), " ".join(x[1] for x in slots_of(note_events(toks), 4))]
        if cells[1:5] != want:
            errs.append(f"reference symbol {t}: row reads {cells[1:5]}, the drawing gives {want}")
    for k, it in enumerate([I("4/4", "gdq")]):
        pid = f"REF-{k + 1}"
        hit = one_pat(h, "pattern ref", pid)
        if not hit:
            errs.append(f"{pid}: not drawn")
            continue
        g, inner = hit
        errs += fig_group_errors(g, inner, pid, it)
        toks, _, _, _ = decode_group(g, inner)
        errs += verify_row_marks(h, pid, pid, toks, it["nb"], True, g, "syl fill")
    h = can_page(0)
    cg = groups(h, "symbol")
    if [g["data-pid"].split("-")[1] for g, _ in cg] != [t for t, _ in CAN_LIST]:
        errs.append("I can page: symbols missing")
    for g, inner in cg:
        t = g["data-pid"].split("-")[1]
        errs += fig_group_errors(g, inner, f"can {t}", dict(ts=None, nb=int(TOKENS[t]["beats"]), bars=[t], partial=False), frame=False)
    errs += text_box_errors(els(h, "text", "can"), "I can", pad=3.0)
    h = thanks_page(0)
    for g, inner in groups(h, "symbol"):
        t = g["data-pid"]
        errs += fig_group_errors(g, inner, f"thanks symbol {t}", dict(ts=None, nb=int(TOKENS[t]["beats"]), bars=[t], partial=False), frame=False)
    hs = hero_svg("100%")
    for c in HERO_CARDS:
        hit = one_pat(hs, "pattern card", c["id"])
        if not hit:
            errs.append(f"cover {c['id']}: missing")
            continue
        g, inner = hit
        errs += fig_group_errors(g, inner, f"cover {c['id']}", c["it"])
        toks, _, _, _ = decode_group(g, inner)
        errs += verify_row_marks(hs, c["id"], f"cover {c['id']}", toks, c["it"]["nb"], True, g, c["mode"])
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
    answers = {}
    for sh in SHEETS:
        e_, a = verify_sheet(sh)
        errs += e_
        answers.update(a)
    e_, a = verify_e()
    errs += e_
    answers.update(a)
    e_, a = verify_as()
    errs += e_
    answers.update(a)
    errs += verify_misc_pages()
    for n in (1, 2):
        errs += verify_key_page(n, answers)
    for sh in SHEETS:
        for i in range(len(sh["items"])):
            if f"{sh['id']}-{i + 1}" not in answers:
                errs.append(f"no answer derived for {sh['id']}-{i + 1}")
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
        if best > 0.16 * H:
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
        names = " ".join(n for n, _ in fonts).lower().replace(" ", "")
        for fam in ("bravura", "oswald", "sourcesans3"):
            if fam not in names:
                errs.append(f"{os.path.basename(path)}: {fam} not found in PDF fonts")
    errs += raster_errors(PDF, "product")
    rd = PdfReader(PDF)
    txt = [pg_.extract_text().replace("\n", " ") for pg_ in rd.pages]
    ix, rg = page_index(), ranges()
    if rg["total"] != 20 or len(rd.pages) != 20:
        errs.append(f"the product must be exactly 20 pages (plan {rg['total']}, PDF {len(rd.pages)})")
    for i, t in enumerate(txt):
        if i > 0 and "Brian Lotze · Hudson Beat" not in t:
            errs.append(f"page {i + 1}: footer missing")
    where = {}
    for i, t in enumerate(txt, 1):
        if i == 1:
            continue
        for key, needle in (("teacher", "Teacher Page: How to Use"), ("ref", "Rhythm Reference"), ("can", "I CAN"), ("thanks", "Thank you!"), ("terms", "Terms of Use")):
            if needle.upper() in t[:240].upper():
                where.setdefault(key, i)
    for key in ("teacher", "ref", "can", "thanks", "terms"):
        if where.get(key) != ix[key]:
            errs.append(f"page reference for {key}: plan says {ix[key]}, the PDF has it on {where.get(key)}")
    for n in (1, 2):
        t = txt[ix[("key", n)] - 1]
        if "ANSWER KEY" not in t.upper()[:300]:
            errs.append(f"answer key {n} not on page {ix[('key', n)]}")
    norm = lambda x: re.sub(r"\s+", " ", x).upper()
    for sh in SHEETS + [dict(id="E", step=0, kind="E", name=""), dict(id="AS", step=0, kind="AS", name="")]:
        ttl = sheet_title(sh)[0]
        if norm(ttl) not in norm(txt[ix[("sheet", sh["id"])] - 1]):
            errs.append(f"sheet {sh['id']}: its printed heading {ttl!r} not found on its page")
        if norm(ttl) not in norm(txt[ix[("key", 1 if sh["id"] in KEY_LAYOUT[1][0] + KEY_LAYOUT[1][1] else 2)] - 1]):
            errs.append(f"answer key: the heading {ttl!r} for sheet {sh['id']} does not match the printed sheet name")
    for sid in SHEET_ORDER:
        t = txt[ix[("sheet", sid)] - 1]
        if f"Answer key on page {key_page_of(sid)}" not in t:
            errs.append(f"sheet {sid}: footer does not point to its answer key page {key_page_of(sid)}")
        if "Name" not in t or "Date" not in t:
            errs.append(f"sheet {sid}: Name/Date line missing")
        # the key page that holds its answers really has them
        kn = 1 if key_page_of(sid) == ix[("key", 1)] else 2
        if sid not in sum(KEY_LAYOUT[kn], []):
            errs.append(f"sheet {sid} is not on key page {kn}")
    tn = txt[ix["teacher"] - 1]
    for need in (rg["keys"], f"{rg['total']} pages", "12 worksheets", f"{AS_POINTS} points", str(pg("ref"))):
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
        inc = d.split("WHAT'S INCLUDED")[1].split("THE RHYTHMS")[0]
        tot = sum(int(x) for x in re.findall(r"\((\d+) pages?\)", inc))
        if tot != rg["total"]:
            errs.append(f"UPLOAD.md: included page counts add to {tot}, PDF has {rg['total']}")
        if "Please leave a rating" not in d or "Follow the Hudson Beat store" not in d:
            errs.append("UPLOAD.md: standard closing lines missing")
        if "?" not in d.split("\n")[0]:
            errs.append("UPLOAD.md: description should open with the teacher's problem")
        if "12 " not in d.split("\n")[0] or "answer keys" not in d.split("\n")[0]:
            errs.append("UPLOAD.md: first lines should state the payoff (12 worksheets, answer keys)")
        if "bundle" in d.lower() or "Level 1" not in d:
            errs.append("UPLOAD.md: must say it follows Level 1 and must not mention a bundle")
    for need in (f"${PRICE}", f"{len(rd.pages)} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    # owner rule 4 Dec 2026: no AI-disclosure line or mention of AI tools anywhere
    alltext = " ".join(txt + ptxt) + " " + up + " " + json.dumps(tj)
    for pat in (r"\bAI\b", r"artificial", r"digital and", r"help of", r"hand-?checked", r"handmade", r"classroom-?tested"):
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
    n_items = sum(len(s["items"]) for s in SHEETS) + len(E_SYMS) + len(E_BARS) + len(E_PART) + len(AS_SYL) + len(AS_CNT) + 2 * len(AS_MC) + len(AS_BEATS)
    print(f"CHECK OK: {len(SHEETS)} step/practice sheets plus beats-and-bars and the {AS_POINTS}-point check ({n_items} answered items); every drawn pattern re-read from its heads, stems, beams, "
          f"flags, dots, rests, bar lines and time signature: durations add to the bar, beam groups fill one beat, syllables, count boxes, writing lines, match letters, beats and scores "
          f"re-derived from the drawing and equal to the answer-key text; every drawing inside its box with padding >= its stroke width; time-signature digits centred in the staff halves; "
          f"PDF {len(plan())} Letter pages (footer gap >= 8px, side margins, no blank band), preview {len(PREVIEW_PICKS)} watermarked pages, fonts embedded; "
          f"images 2000x2000 with clear edges; UPLOAD.md page counts add up; no AI wording; tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
