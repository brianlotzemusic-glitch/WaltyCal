#!/usr/bin/env python3
"""Rhythm Bingo: Quarter, Eighth and Half Notes (TpT 107): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify the patterns, boards, drawn notation, cards, pages, fonts and files

24 one-measure rhythm patterns in 4/4 (quarter notes, two beamed eighths, half notes, quarter rests, half rests), each drawn in code
on a one-line rhythm staff (all stems up, the convention for one-line percussion staves).
30 boards, 4 x 4, one per page: every board holds 16 of the 24 patterns (its own set, in its own arrangement), no two boards share a set
or a winning line, each pattern is on 20 boards and lands in each square on 1 or 2 boards. 24 calling cards (pattern with ta / ti-ti / ta-a / shh under each note),
a clap-and-say key, a calling list and an answer verification page with per-pattern counts computed from the boards.
`--check` re-reads every drawn pattern from its coordinates (heads, stems, beams, rests) and re-derives the durations and syllables.
No AI art, no real-world objects, no generated images: only notation and geometric shapes.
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

SLUG = "rhythm-bingo-quarter-eighth-half-notes"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#F0832F"            # this product's single accent (orange)
TITLE = "Rhythm Bingo"
SUBTITLE = "Quarter, Eighth and Half Notes"
PRICE = "4.50"
DISCLOSURE = "Created with the help of digital and AI tools. Notation and answer keys are verified before release."
LISTING_TITLE = "Rhythm Bingo Game | Quarter, Eighth and Half Notes | Music Centers | Gr K-3"
TAGS = ["Games", "Activities", "Centers", "Printables"]
GRADES = ["kindergarten", "1st-grade", "2nd-grade", "3rd-grade"]
SEED = 1107
TRIALS = 10000
N_BOARDS = 30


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


CP = dict(black=0xE0A4, open=0xE0A3, qrest=0xE4E5, hrest=0xE4E4, ts4=0xE084)

# ---------------------------------------------------------------- the pattern pool
# tokens: q quarter note (1 beat), e two beamed eighths (1 beat), r quarter rest (1), h half note (2), H half rest (2)
TOKENS = {
    "q": dict(beats=Fr(1), name="quarter note", say="ta"),
    "e": dict(beats=Fr(1), name="two eighth notes", say="ti-ti"),
    "r": dict(beats=Fr(1), name="quarter rest", say="shh"),
    "h": dict(beats=Fr(2), name="half note", say="ta-a"),
    "H": dict(beats=Fr(2), name="half rest", say="shh-shh"),
}
PATTERNS = ["qqqq", "eeee", "qqh", "hqq", "qhq", "hh", "qeqq", "qqH", "qrqq", "qqqr", "hqr", "rqh", "hH", "Hh", "eqh", "eeqr",
            "eeqq", "qqee", "eqeq", "eeh", "heq", "qeh", "eqrq", "qrqe"]
BOARD_SIZE = 16                   # patterns on one 4 x 4 board, drawn from the pool
N_PAT = len(PATTERNS)
IDS = list(range(1, N_PAT + 1))


def pat_says(p):
    return " ".join(TOKENS[t]["say"] for t in p)


def pat_count(p):
    """Counting line: beat numbers, & for the off-beat eighth, silent beats in brackets."""
    out, b = [], 1
    for t in p:
        if t == "q":
            out.append(f"{b}")
        elif t == "e":
            out.append(f"{b} &")
        elif t == "r":
            out.append(f"({b})")
        elif t == "h":
            out.append(f"{b} ({b + 1})")
        else:
            out.append(f"({b}) ({b + 1})")
        b += int(TOKENS[t]["beats"])
    return "  ".join(out)


def pat_words(p):
    """Plain-English reading, e.g. 'quarter, two eighths, quarter, quarter'."""
    nm = {"q": "quarter", "e": "two eighths", "r": "quarter rest", "h": "half", "H": "half rest"}
    return ", ".join(nm[t] for t in p)


def pat_beats(p):
    return sum(TOKENS[t]["beats"] for t in p)


# ---------------------------------------------------------------- drawing (units = staff spaces, y down, the one staff line at y = 0)
SW = 0.18
STEM_W = 0.14
STEM_LEN = 3.5
HEAD_W = gbox(CP["black"])[4]
BEAM_T = 0.5
BEAT = 4.0                        # width of one beat
N0_PLAIN = 1.1                    # first beat starts this far right of the left bar line
N0_TS = 3.5                       # ... with the time signature in front
TS_SIZE = 3.2                     # time-signature digit font size: digits are 0.5 * size tall per... see TS_Y
TS_Y = (-1.0, 1.0)                # baselines (= digit centres): top 4 centred in the upper half, bottom 4 in the lower half
TS_X = 0.95                       # left of the digit box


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

    def rect(self, x, y, w, h, cls="bm"):
        self.p.append(f'<rect class="{cls}" x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" fill="#000"/>')
        self.ext(x, y, x + w, y + h)
        self.maxw = max(self.maxw, min(w, h))

    def glyph(self, cp, x, y, cls, size=4, extra=""):
        k = size / 4.0
        x0, y0, x1, y1, _ = (v * k for v in gbox(cp))
        self.p.append(f'<text class="{cls}" data-cp="{cp:X}" x="{x:.3f}" y="{y:.3f}" font-family="Bravura" font-size="{size}" fill="#000" {extra}>&#x{cp:X};</text>')
        self.ext(x + x0, y - y1, x + x1, y - y0)


def build_fig(p, ts=False, frame=True, kind="pattern"):
    """One measure of pattern p (token string). frame=False draws just the symbols on a short line (for the key)."""
    f = Fig()
    n0 = N0_TS if ts else N0_PLAIN
    end = n0 + 4 * BEAT - 0.4
    if not frame:
        n0 = 0.6
        end = n0 + sum(float(TOKENS[t]["beats"]) for t in p) * BEAT - 0.5
    f.line(0 if frame else n0 - 0.6, 0, (end + 0.65 + 0.25 + 0.4) if frame else end + 0.4, 0, SW, "sl")
    if frame:
        f.line(0, -2, 0, 2, SW, "bl")
        if ts:
            for y in TS_Y:
                x0, y0, x1, y1, _ = (v * TS_SIZE / 4 for v in gbox(CP["ts4"]))
                f.glyph(CP["ts4"], TS_X + 0.35 - x0 + 0.0, y, "ts", TS_SIZE)
    b = 0.0
    for t in p:
        x = n0 + b * BEAT
        if t in "qh":
            cp = CP["black"] if t == "q" else CP["open"]
            f.glyph(cp, x, 0, "nh", extra=f'data-onset="{b:.3f}"')
            sx = x + HEAD_W - STEM_W / 2
            f.line(sx, -0.168, sx, -STEM_LEN, STEM_W, "sm", 'data-dir="up"')
        elif t == "e":
            xs = []
            for k in (0, 1):
                hx = x + k * BEAT / 2
                f.glyph(CP["black"], hx, 0, "nh", extra=f'data-onset="{b + k / 2:.3f}"')
                sx = hx + HEAD_W - STEM_W / 2
                f.line(sx, -0.168, sx, -STEM_LEN, STEM_W, "sm", 'data-dir="up"')
                xs.append(sx)
            f.rect(xs[0] - STEM_W / 2, -STEM_LEN, xs[1] - xs[0] + STEM_W, BEAM_T, "bm")
        elif t == "r":
            f.glyph(CP["qrest"], x, 0, "rs", extra=f'data-onset="{b:.3f}"')
        elif t == "H":
            f.glyph(CP["hrest"], x, 0, "rs", extra=f'data-onset="{b:.3f}"')
        b += float(TOKENS[t]["beats"])
    if frame:
        xt = end
        f.line(xt, -2, xt, 2, SW, "bl")
        f.rect(xt + 0.65 - 0.25, -2, 0.5, 4, "tk")
    f.n0, f.kind = n0, kind
    return f


def place(f, pid, zx, zy, zw, zh, k=1.0, pad=8.0, kind="pattern", extra=""):
    """Draw fig f centred in the zone at the largest scale <= PREF*k that fits with `pad` clear."""
    bx0, by0, bx1, by1 = f.bb
    bw, bh = bx1 - bx0, by1 - by0
    s = min(PREF * k, (zw - 2 * pad) / bw, (zh - 2 * pad) / bh)
    for _ in range(6):                      # padding is at least the thickest stroke drawn (the final bar line), at the final scale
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


PREF = 7.0
FIGS = {i: build_fig(PATTERNS[i - 1]) for i in IDS}
FIGS_TS = {i: build_fig(PATTERNS[i - 1], ts=True) for i in IDS}


# ---------------------------------------------------------------- boards (Latin-square deal)
def lines_of(cells, size=4):
    rows = [cells[r * size:(r + 1) * size] for r in range(size)]
    cols = [cells[c::size] for c in range(size)]
    diags = [[cells[i * (size + 1)] for i in range(size)], [cells[(size - 1) + i * (size - 1)] for i in range(size)]]
    return [frozenset(x) for x in rows + cols + diags]


def deal(seed):
    """Boards are dealt one at a time. Each board takes 16 of the 24 patterns (the 16 least used so far, with random noise, so every
    pattern ends up on about 20 boards) as a set no earlier board has, then arranges them so each pattern visits the squares it has
    used least (1 or 2 boards per square) and no row, column or diagonal repeats an earlier board's winning line."""
    rnd = random.Random(seed)
    used = {i: 0 for i in IDS}
    use = {i: [0] * 16 for i in IDS}
    seen, sets, boards = set(), set(), []
    for n in range(N_BOARDS):
        for _ in range(4000):
            pick = sorted(IDS, key=lambda i: used[i] + rnd.random() * 2.2)[:BOARD_SIZE]
            if frozenset(pick) in sets:
                continue
            order = pick[:]
            rnd.shuffle(order)
            free, cells = list(range(16)), [0] * 16
            for pid in order:
                m = min(use[pid][c] for c in free)
                c = rnd.choice([c for c in free if use[pid][c] == m])
                cells[c] = pid
                free.remove(c)
            if any(use[cells[c]][c] >= 2 for c in range(16)):
                continue
            ls = lines_of(cells)
            if any(l in seen for l in ls):
                continue
            break
        else:
            return boards
        for c in range(16):
            use[cells[c]][c] += 1
            used[cells[c]] += 1
        seen.update(lines_of(cells))
        sets.add(frozenset(cells))
        boards.append({"n": n + 1, "cells": cells})
    return boards


def pattern_totals(boards):
    """pattern id -> number of boards it is on."""
    return {i: sum(i in b["cells"] for b in boards) for i in IDS}


def board_errors(boards):
    errs = []
    if len(boards) != N_BOARDS:
        errs.append(f"{len(boards)} boards, expected {N_BOARDS}")
    for b in boards:
        if len(set(b["cells"])) != BOARD_SIZE or len(b["cells"]) != BOARD_SIZE or not set(b["cells"]) <= set(IDS):
            errs.append(f"board {b['n']}: not {BOARD_SIZE} different patterns from the pool")
    if len({tuple(b["cells"]) for b in boards}) != len(boards):
        errs.append("two boards have the same layout")
    if len({frozenset(b["cells"]) for b in boards}) != len(boards):
        errs.append("two boards hold the same set of patterns")
    seen = {}
    for b in boards:
        for ln in lines_of(b["cells"]):
            if ln in seen and seen[ln] != b["n"]:
                errs.append(f"boards {seen[ln]} and {b['n']} share a winning line")
            seen[ln] = b["n"]
    cc = cell_counts(boards)
    flat = [v for row in cc.values() for v in row]
    if max(flat) - min(flat) > 1:
        errs.append(f"a pattern lands in one square on {min(flat)} to {max(flat)} boards (spread over 1)")
    tot = pattern_totals(boards)
    if max(tot.values()) - min(tot.values()) > 0:
        errs.append(f"pattern board counts range {min(tot.values())} to {max(tot.values())} (want all equal)")
    return errs


def cell_counts(boards):
    """pattern id -> list of 16 counts: on how many boards it sits in each square."""
    return {i: [sum(b["cells"][c] == i for b in boards) for c in range(16)] for i in IDS}


def find_seed(start=SEED):
    s = start
    while board_errors(deal(s)):
        s += 1
    return s


BOARDS = deal(find_seed(SEED))


def simulate(boards, trials=TRIALS, seed=17):
    """Random call orders (all pool cards shuffled), all 30 boards in play: calls until the first bingo, and how often two or more boards finish on that call."""
    rnd = random.Random(seed)
    lns = [[sorted(ln) for ln in lines_of(b["cells"])] for b in boards]
    deck = IDS[:]
    first, ties = [], 0
    for _ in range(trials):
        rnd.shuffle(deck)
        pos = {i: k for k, i in enumerate(deck)}
        times = [min(max(pos[i] for i in ln) for ln in bl) for bl in lns]
        m = min(times)
        first.append(m + 1)
        ties += times.count(m) > 1
    first.sort()
    return dict(median=first[len(first) // 2], p10=first[trials // 10], p90=first[trials * 9 // 10], ties=ties / trials, earliest=first[0], latest=first[-1])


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
.doc.t p, .doc.t li { font-size: 11.4pt; line-height: 1.32; }
.doc.t h2 { font-size: 14pt; margin: 10pt 0 4pt; }
.doc.t table { font-size: 10.3pt; }
.doc.m p, .doc.m li { font-size: 11.8pt; }
.doc.m h2 { font-size: 14.6pt; }
.cb { display: inline-block; width: 9pt; height: 9pt; border: 1pt solid #000; margin-right: 3pt; vertical-align: -1pt; }
.cols { display: flex; gap: 22pt; }
.cols > div { flex: 1; }
.small { font-size: 9pt !important; color: #333; }
.box { border: 1.4pt solid #000; border-radius: 6pt; padding: 7pt 10pt; margin: 6pt 0; }
.cover { align-items: center; justify-content: space-between; padding: 0.55in 0.6in 0.5in; }
.store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.ctitle { text-align: center; }
.ctitle .a { font-family: 'Oswald'; font-weight: 700; font-size: 27pt; line-height: 1; letter-spacing: .02em; }
.ctitle .b { font-family: 'Oswald'; font-weight: 700; font-size: 78pt; line-height: .95; letter-spacing: .01em; }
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


def top(sub, tag, tagsub, title=TITLE):
    return (f'<div class="top"><div class="h t">{escape(title)}<small>{sub}</small></div>'
            f'<div class="tag"><div class="lv">{tag}</div><div class="ln">{tagsub}</div></div></div>')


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
N_CALL_PAGES = N_PAT // CALLS_PER_PAGE


def plan():
    p = [("cover",), ("teacher",), ("howto",), ("key",), ("list",), ("verify",)]
    p += [("calls", k) for k in range(N_CALL_PAGES)]
    p += [("board", n) for n in range(1, N_BOARDS + 1)]
    p += [("blank", "plain"), ("blank", "staff"), ("terms",)]
    return p


def page_index():
    return {(item if len(item) > 1 else item[0]): i + 1 for i, item in enumerate(plan())}


def ranges():
    ix = page_index()
    return {"boards": f'{ix[("board", 1)]}–{ix[("board", N_BOARDS)]}', "calls": f'{ix[("calls", 0)]}–{ix[("calls", N_CALL_PAGES - 1)]}',
            "blank": f'{ix[("blank", "plain")]}–{ix[("blank", "staff")]}', "total": len(plan()),
            **{k: v for k, v in ix.items() if isinstance(k, str)}}


# ---------------------------------------------------------------- boards
TILE_W, TILE_H = 132, 136
TILE_PAD = 8.0


def tile_notation(pid, x, y, w=TILE_W, h=TILE_H, k=1.0):
    g, _, _, _ = place(FIGS[pid], pid, x, y, w, h, k, TILE_PAD)
    return g


def board_grid(b, ox=0, oy=0, scale=1.0, sw=1.7):
    w, h = TILE_W * scale, TILE_H * scale
    out = []
    for i, pid in enumerate(b["cells"]):
        r, c = divmod(i, 4)
        x, y = ox + c * w, oy + r * h
        out.append(f'<g class="bsq" data-pid="{pid}" data-cell="{x:.2f},{y:.2f},{w:.2f},{h:.2f}">{tile_notation(pid, x, y, w, h, scale)}</g>')
    H = 4 * h
    out.append(f'<rect x="{ox + sw / 2}" y="{oy + sw / 2}" width="{4 * w - sw}" height="{H - sw}" fill="none" stroke="#000" stroke-width="{sw * 1.5}"/>')
    for k in range(1, 4):
        out.append(f'<line x1="{ox + k * w}" y1="{oy}" x2="{ox + k * w}" y2="{oy + H}" stroke="#000" stroke-width="{sw}"/>')
        out.append(f'<line x1="{ox}" y1="{oy + k * h}" x2="{ox + 4 * w}" y2="{oy + k * h}" stroke="#000" stroke-width="{sw}"/>')
    return "".join(out), 4 * w, H


def board_page(b, page_no, watermark=False):
    grid, w, h = board_grid(b)
    return (f'<section class="page" data-board="{b["n"]}">{wm(watermark)}'
            f'{top("Listen, find the pattern the caller claps, then cover it", f"BOARD {b["n"]}", f"of {N_BOARDS}")}'
            f'{NAME}<div class="body">{svg(w + 2, h + 2, f"<g transform=\"translate(1 1)\">{grid}</g>")}</div>'
            f'<div class="how" style="text-align:center">Four in a row wins: across, down or diagonal.</div>{foot(f"Page {page_no}")}</section>')


def blank_page(kind, page_no):
    w, h = TILE_W, TILE_H
    out = []
    for i in range(16):
        r, c = divmod(i, 4)
        x, y = c * w, r * h
        if kind == "staff":
            f = build_fig("", ts=False)
            g, _, _, _ = place(f, 0, x, y, w, h, 1.0, TILE_PAD, "blankstaff")
            out.append(g)
    H = 4 * h
    out.append(f'<rect x="0.85" y="0.85" width="{4 * w - 1.7}" height="{H - 1.7}" fill="none" stroke="#000" stroke-width="2.5"/>')
    for k in range(1, 4):
        out.append(f'<line x1="{k * w}" y1="0" x2="{k * w}" y2="{H}" stroke="#000" stroke-width="1.7"/>')
        out.append(f'<line x1="0" y1="{k * h}" x2="{4 * w}" y2="{k * h}" stroke="#000" stroke-width="1.7"/>')
    how = ("Draw your own rhythm pattern in every square, or copy patterns from the calling list (page "
           f'{ranges()["list"]}). Then make matching calling cards.' if kind == "plain" else
           "Each square has a one-line staff and bar lines ready. Write a rhythm that adds up to 4 beats in every square, then play with a partner.")
    sub = "Blank board: draw your own" if kind == "plain" else "Blank board: staff squares"
    return (f'<section class="page" data-blank="{kind}">{top(sub, "BLANK", "Make your own")}{NAME}'
            f'<div class="how">{how}</div>'
            f'<div class="body">{svg(4 * w + 2, H + 2, f"<g transform=\"translate(1 1)\">{"".join(out)}</g>")}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- calling cards
CALL_W, CALL_H = 270, 148
CARD_AREA = (2 * CALL_W, 4 * CALL_H)
CARD_S = 8.6


def syllable_labels(pid, tx, s, line_y, cell, size=15, cls="syl"):
    """Syllable under each token, centred on the token's ink (heads and rests)."""
    p, f = PATTERNS[pid - 1], FIGS_TS[pid]
    out, b = [], 0.0
    for t in p:
        x0 = f.n0 + b * BEAT
        if t == "e":
            xc = x0 + (BEAT / 2 + HEAD_W) / 2
        elif t == "q":
            xc = x0 + HEAD_W / 2
        elif t == "h":
            xc = x0 + HEAD_W / 2 + 0.9       # a two-beat note: label sits a little toward the held beat, clear of a ti-ti before it
        elif t == "r":
            xc = x0 + gbox(CP["qrest"])[4] / 2
        else:
            xc = x0 + gbox(CP["hrest"])[4] / 2 + 0.9
        out.append(ftext(tx + s * xc, line_y, TOKENS[t]["say"], size, OSW7, 700, "Oswald", "middle", cell=cell, cls=cls, ident=pid,
                         extra=f'data-onset="{b:.3f}"'))
        b += float(TOKENS[t]["beats"])
    return "".join(out)


def calling_card(pid, x, y, w=CALL_W, h=CALL_H):
    cell = (x + 7, y + 7, w - 14, h - 14)
    o = [f'<rect x="{x + 7}" y="{y + 7}" width="{w - 14}" height="{h - 14}" rx="12" fill="#fff" stroke="#000" stroke-width="1.8" data-card="{pid}"/>']
    o.append(pill(x + 17, y + 16, f"#{pid}", 12))
    o.append(text(x + w - 17, y + 31, "Clap and say", 9.5, 500, anchor="end", extra='letter-spacing="0.1em"', upper=True, fill="#444"))
    g, s, tx, ty = place(FIGS_TS[pid], pid, x + 14, y + 40, w - 28, 58, 1.7, 4.0, "pattern card")
    o.append(g)
    # the staff line sits at y = ty (local y = 0)
    o.append(syllable_labels(pid, tx, s, y + 118, cell))
    o.append(text(x + w / 2, y + 134, "1  2  3  4", 9, 500, fill="#555", extra='letter-spacing="0.5em"', upper=False)) if False else None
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
    for i, pid in enumerate(ids):
        body += calling_card(pid, (i % 2) * CALL_W, (i // 2) * CALL_H)
    return (f'<section class="page" data-calls="{k}">{wm(watermark)}'
            f'{top(f"Calling cards #{ids[0]}–#{ids[-1]}", "CALLER", f"Page {k + 1} of {N_CALL_PAGES}")}'
            f'<div class="how" style="margin-top:7pt">Print on card stock and cut on the dashed lines. <b>Clap and say the pattern</b> '
            f'(ta, ti-ti, ta-a, shh) while students listen, or show the card for an easier game.</div>'
            f'<div class="body">{svg(*CARD_AREA, body)}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- calling list
LIST_ROW_H = 23.5


def list_page(page_no, watermark=False):
    W = 540
    o = []
    for r, pid in enumerate(IDS):
        y = r * LIST_ROW_H
        cell = (0, y, W, LIST_ROW_H)
        if r % 2 == 0:
            o.append(f'<rect x="0" y="{y}" width="{W - 1}" height="{LIST_ROW_H}" fill="#f1f1f1"/>')
        o.append(f'<rect x="7" y="{y + LIST_ROW_H / 2 - 6}" width="12" height="12" rx="2" fill="#fff" stroke="#000" stroke-width="1.2"/>')
        o.append(text(28, y + LIST_ROW_H / 2 + 3.6, f"#{pid}", 10.5, 700, anchor="start"))
        g, _, _, _ = place(FIGS[pid], pid, 62, y + 1, 168, LIST_ROW_H - 2, 0.62, 2.5, "pattern lst")
        o.append(g)
        o.append(ftext(246, y + 11.2, pat_says(PATTERNS[pid - 1]), 11.5, OSW7, 700, "Oswald", "start", cell=cell, cls="lsay", ident=pid))
        o.append(ftext(246, y + 20.0, pat_words(PATTERNS[pid - 1]), 7.8, SS4, 400, "Source Sans 3", "start", fill="#444", cell=cell, cls="lwd", ident=pid))
        o.append(ftext(W - 10, y + 15.2, pat_count(PATTERNS[pid - 1]), 10, SS6, 600, "Source Sans 3", "end", cell=cell, cls="lct", ident=pid))
    body = svg(W, LIST_ROW_H * N_PAT + 2, "".join(o))
    return (f'<section class="page doc" data-list="1">{wm(watermark)}{top(f"Calling list: the {N_PAT} patterns, what to say, how to count", "CALLER", "Tick as you call")}'
            f'<div class="how" style="margin-top:8pt">Tick each pattern as you call it, and use the list to check a winner’s covered squares. '
            f'The last column is the count (a number in brackets is a beat of silence; & is the second eighth).</div>'
            f'<div class="body">{body}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- answer verification
def verify_page(page_no, watermark=False):
    cc = cell_counts(BOARDS)
    tot = pattern_totals(BOARDS)
    rows = []
    for pid in IDS:
        p = PATTERNS[pid - 1]
        g, _, _, _ = place(FIGS[pid], pid, 0, 0, 120, 19, 0.8, 1.2, "pattern ver")
        rows.append(f'<tr><td>{pid}</td><td style="padding:0.5pt 4pt">{svg(120, 19, g, "display:block")}</td><td><b>{escape(pat_says(p))}</b></td>'
                    f'<td style="text-align:center">{int(pat_beats(p))}</td><td style="text-align:center">{tot[pid]}</td>'
                    f'<td style="text-align:center">{min(cc[pid])}–{max(cc[pid])}</td></tr>')
    head = f"<tr><th>#</th><th>Pattern</th><th>Say</th><th>Beats</th><th>On boards (of {N_BOARDS})</th><th>Per square</th></tr>"
    mn_all, mx_all = min(tot.values()), max(tot.values())
    cnt = f"{mn_all}" if mn_all == mx_all else f"{mn_all} to {mx_all}"
    return (f'<section class="page doc" data-verify="1">{wm(watermark)}<div class="rule"><h1>Answer Verification</h1>'
            f'<div class="l" style="font-size:12.5pt">Every pattern, its beats, and how often it appears, counted from the {N_BOARDS} boards in this file</div></div>'
            f'<style>table.v td, table.v th {{ font-size: 8.6pt !important; padding: 0.8pt 4pt !important; }} table.v {{ width: 100%; }}</style>'
            f'<table class="v">{head}{"".join(rows)}</table>'
            f'<p class="small" style="margin-top:4pt">Every pattern adds up to exactly 4 beats (quarter note and quarter rest = 1, two beamed eighths = 1, half note and half rest = 2). '
            f'Each board holds {BOARD_SIZE} of the {N_PAT} patterns, a different set on every board, and each pattern is on {cnt} of the {N_BOARDS} boards. '
            f'“Per square” is on how many boards the pattern lands in any one of the 16 squares: {min(min(c) for c in cc.values())} to {max(max(c) for c in cc.values())}. '
            f'No two boards share a set of patterns and no two boards share a winning line. A call that is not on a student’s board is normal.</p>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- clap-and-say key
def key_page(page_no, watermark=False):
    rows = []
    do = {"q": "Clap once on the beat.", "e": "Clap twice quickly: two claps share one beat.", "h": "Clap once on the first beat, then hold your hands together for the second beat.",
          "r": "No clap. Open your hands out wide and whisper “shh” (a silent beat).", "H": "No clap for two beats. Hands open, whisper “shh-shh”."}
    for t in "qehrH":
        f = build_fig(t, frame=False, kind="symbol")
        g, _, _, _ = place(f, t, 0, 0, 90, 56, 1.2, 4.0, "symbol")
        rows.append(f'<tr data-tok="{t}"><td style="width:100pt;padding:2pt 4pt">{svg(90, 56, g, "display:block")}</td><td><b>{TOKENS[t]["name"].capitalize()}</b></td>'
                    f'<td style="text-align:center">{int(TOKENS[t]["beats"])}</td><td style="font-family:Oswald;font-weight:700;font-size:15pt;white-space:nowrap">{TOKENS[t]["say"]}</td>'
                    f'<td>{do[t]}</td></tr>')
    ex = []
    for pid in (7, 11):
        ex.append(calling_card(pid, 0, 0).replace(f"#{pid}", f"#{pid}"))
    ex_svg = svg(CALL_W * 2, CALL_H, f'<g>{ex[0]}</g><g transform="translate({CALL_W} 0)">{ex[1]}</g>')
    return (f'<section class="page doc t" data-key="1">{wm(watermark)}<div class="rule"><h1>Clap-and-Say Key</h1>'
            f'<div class="l" style="font-size:12.5pt">Five rhythm symbols, what we say, what we do with our hands</div></div>'
            f'<table><tr><th>Symbol</th><th>Name</th><th>Beats</th><th>We say</th><th>We do</th></tr>{"".join(rows)}</table>'
            f'<div class="cols"><div><h2>Keep a steady beat</h2><p>Every pattern is one measure of 4/4: <b>four steady beats</b>. Tap or step the beat (1 2 3 4) '
            f'while you clap the rhythm. A note or rest is as long as its beats say; the patterns on every card add up to exactly 4.</p></div>'
            f'<div><h2>How to read a card</h2><p>The syllable under each note or rest tells you what to say. Say it as you clap. '
            f'Two eighths joined by a beam are one beat: say <b>ti-ti</b>. A rest is a silent beat: do not clap.</p></div></div>'
            f'<h2 style="margin-top:6pt">Two examples</h2>{ex_svg}'
            f'<p class="small" style="margin-top:6pt">All stems point up: that is the convention on a one-line percussion staff, where every note sits on the one line. '
            f'The numbers “1 2 3 4” are the beats; & stands for the second eighth note of a pair.</p>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- teacher pages
def chance_text():
    a = SIM
    return (f"In {TRIALS:,} computer-simulated games (the {N_PAT} cards called in random order, all {N_BOARDS} boards in play), the first bingo came after a "
            f"median of {a['median']} calls (middle 80% of games: {a['p10']} to {a['p90']}). In {a['ties']:.0%} of games two or more boards completed a line on the same call, "
            f"so decide your tie rule before you start.")


TIE_RULE = ("If two or more students call BINGO on the same card, they all win: every student whose line was completed by that call shares the win. "
            "For a single winner, use a tie-breaker: draw one more card from the unused pile and clap it; the first tied student to say its syllables "
            "correctly wins. Check every winner against the calling list before you award the win.")


def teacher_page(page_no):
    rg = ranges()
    cc = cell_counts(BOARDS)
    mn, mx = min(min(c) for c in cc.values()), max(max(c) for c in cc.values())
    tt = pattern_totals(BOARDS)
    mnt, mxt = min(tt.values()), max(tt.values())
    rows = [("How to play", rg["howto"], "rules, tie rule, variations"),
            ("Clap-and-say key", rg["key"], "5 symbols, syllables, hand actions"),
            (f"Calling list ({N_PAT} patterns)", rg["list"], "tick boxes, syllables, counts"),
            ("Answer verification", rg["verify"], "each pattern, how often it appears"),
            (f"Calling cards ({N_PAT})", rg["calls"], f"{CALLS_PER_PAGE} per page, pattern with syllables"),
            (f"Bingo boards ({N_BOARDS})", rg["boards"], "one per page, all different"),
            ("Blank boards (2)", rg["blank"], "draw your own; staff squares"),
            ("Terms of use, thank you", rg["terms"], "license, credits, please rate")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    return (f'<section class="page doc"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:12.5pt">{TITLE}: {SUBTITLE} · grades K–3 · {N_BOARDS} boards · {N_PAT} calling cards</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2>'
            f'<p>A whole-class listening and reading game for the rhythm symbols students learn first. You clap and say a one-measure pattern '
            f'(or show the card), students find it on their 4 × 4 board and cover it, and the first four in a row wins.</p>'
            f'<h2>The rhythms</h2><ul>'
            f'<li><b>Quarter note</b>: 1 beat, “ta”</li><li><b>Two beamed eighth notes</b>: 1 beat, “ti-ti”</li>'
            f'<li><b>Half note</b>: 2 beats, “ta-a”</li><li><b>Quarter rest</b>: 1 beat of silence, “shh”</li>'
            f'<li><b>Half rest</b>: 2 beats of silence, “shh-shh”</li></ul>'
            f'<p>All {N_PAT} patterns are one measure of 4/4 and add up to exactly 4 beats.</p>'
            f'<h2>Different boards, fair counts</h2>'
            f'<p>Every board holds {BOARD_SIZE} of the {N_PAT} patterns: its own set, in its own arrangement. No two boards have the same set, '
            f'each pattern is on {mnt if mnt == mxt else f"{mnt} to {mxt}"} of the {N_BOARDS} boards, each pattern lands in each of the 16 squares on only {mn} to {mx} boards, and no two boards share a winning line. '
            f'Page {rg["verify"]} lists every count.</p>'
            f'<h2>Tie rule</h2><p>Two students can finish on the same call. Agree the rule first: they share the win, or play the tie-breaker on page {rg["howto"]}.</p>'
            f'</div><div>'
            f'<h2>What’s inside ({rg["total"]} pages)</h2><table><tr><th>Part</th><th>Pages</th><th>Contents</th></tr>{trs}</table>'
            f'<h2>Which grade</h2><ul>'
            f'<li><b>K–1:</b> show the card as you clap, and say the syllables together.</li>'
            f'<li><b>Grade 2:</b> clap the pattern and keep the card hidden: students listen.</li>'
            f'<li><b>Grade 3:</b> clap without saying the syllables, then have a student read the winner’s squares back.</li></ul>'
            f'<h2>Getting ready</h2><ul>'
            f'<li>Print the boards (pages {rg["boards"]}) single-sided; card stock or lamination lets you reuse them for years.</li>'
            f'<li>Print and cut the calling cards (pages {rg["calls"]}). Markers: counters, buttons or paper squares.</li></ul>'
            f'<h2>Standards</h2><p>Supports rhythm reading and performing (National Core Arts Standards, Music, MU:Pr4.2, grades K–3).</p>'
            f'<p class="small">No songs, lyrics or copyrighted characters. Non-seasonal.</p>'
            f'</div></div><div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


def glance_svg():
    """The five rhythm symbols with their syllables and beats, in one strip."""
    W, colw, out = 540, 108, []
    for i, t in enumerate("qehrH"):
        f = build_fig(t, frame=False, kind="symbol")
        x = i * colw
        out.append(f'<rect x="{x + 3}" y="2" width="{colw - 6}" height="96" rx="8" fill="#fff" stroke="#000" stroke-width="1.4"/>')
        g, _, _, _ = place(f, t, x + 6, 8, colw - 12, 44, 1.2, 4.0, "symbol")
        out.append(g)
        out.append(text(x + colw / 2, 70, TOKENS[t]["say"], 17, 700))
        b = int(TOKENS[t]["beats"])
        out.append(text(x + colw / 2, 88, f'{b} beat{"s" if b > 1 else ""}', 10, 500, family="Oswald", fill="#444", upper=True, extra='letter-spacing="0.08em"'))
    return svg(W, 100, "".join(out), "display:block;margin:0 auto")


def howto_page(page_no):
    rg = ranges()
    return (f'<section class="page doc t m"><div class="rule"><h1>How to Play</h1>'
            f'<div class="l" style="font-size:13pt">Listen, find the pattern, cover it</div></div>'
            f'<div class="cols"><div>'
            f'<h2>The basic game</h2><ol>'
            f'<li>Give each student a board (pages {rg["boards"]}) and markers. Every board holds 16 of the {N_PAT} patterns, a different set in a different order, so some calls will not be on a student’s board.</li>'
            f'<li>Shuffle the {N_PAT} calling cards (pages {rg["calls"]}) and draw one.</li>'
            f'<li><b>Clap and say</b> the pattern (see the key on page {rg["key"]}). Count in with “1 2 3 4” first.</li>'
            f'<li>Students find the same pattern on their board and cover it. Clap it a second time if they need it.</li>'
            f'<li>Show the card, then tick the pattern on the calling list (page {rg["list"]}).</li>'
            f'<li>Four in a row wins: across, down or on a diagonal. The winner claps back each covered pattern, and you check them against the list.</li></ol>'
            f'<h2>Ways to call</h2><ul>'
            f'<li><b>Listen only</b> (standard): clap and say it, card hidden.</li>'
            f'<li><b>See and say</b> (easier): show the card and say the syllables together.</li>'
            f'<li><b>Student caller</b>: a student draws a card and claps it.</li></ul>'
            f'</div><div>'
            f'<h2>Tie rule</h2><div class="box"><p style="margin:0">{TIE_RULE}</p></div>'
            f'<h2>How long does a game take?</h2><p>{chance_text()}</p>'
            f'<h2>Variations</h2><ul>'
            f'<li><b>Four corners</b>, <b>X</b> (both diagonals), <b>frame</b> (every square on the edge), two lines, or <b>blackout</b>.</li>'
            f'<li><b>Make your own</b>: students fill a blank board (pages {rg["blank"]}) and swap with a partner.</li>'
            f'<li><b>Name it</b>: the winner names each covered pattern in words, e.g. “quarter, two eighths, half”.</li></ul>'
            f'</div></div><h2 style="margin-top:10pt">The five symbols at a glance</h2>{glance_svg()}<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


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
            f'<li>Layouts, boards, cards and notation: original work, {BRAND} by {STORE}. Every rhythm is drawn in code.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<p class="small">{DISCLOSURE}</p>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- cover art (notation and geometry only)
def marks(cells_xy, w, h, r):
    out = ""
    for cx, cy, cw, ch, x, y in cells_xy:
        out += (f'<rect x="{x + 3}" y="{y + 3}" width="{cw - 6}" height="{ch - 6}" fill="#fff"/>'
                f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#000"/>'
                f'<polyline points="{cx - r * .45},{cy + r * .03} {cx - r * .14},{cy + r * .38} {cx + r * .48},{cy - r * .38}" fill="none" stroke="{ACCENT}" '
                f'stroke-width="{r * .24:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
    return out


def hero_svg(width_css):
    """Two big calling cards (drawn from the real card code), notation and type only."""
    k = 1.3
    def cardg(pid, x, y, rot):
        return (f'<g transform="translate({x} {y}) rotate({rot} {CALL_W * k / 2} {CALL_H * k / 2}) scale({k})">'
                f'<rect x="-2" y="-2" width="{CALL_W + 4}" height="{CALL_H + 4}" rx="14" fill="#fff"/>{calling_card(pid, 0, 0)}</g>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-18 -22 688 457" width="{width_css}" style="display:block;overflow:visible">'
            f'{cardg(7, 0, 0, -2)}{cardg(11, 290, 214, 2)}</svg>')


def cover_page():
    rg = ranges()
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div class="panel"><div style="width:6.4in">{hero_svg("100%")}</div></div>'
            f'<div class="ctitle"><div class="a">QUARTER · EIGHTH · HALF NOTES</div><div class="b">RHYTHM BINGO</div>'
            f'<div class="c">Calling cards with ta and ti-ti · clap-and-say key · 4 × 4 boards</div></div>'
            f'<div class="cband">Grades K–3 <em>·</em> {N_BOARDS} boards <em>·</em> {N_PAT} calling cards <em>·</em> {rg["total"]} pages</div></section>')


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
        return list_page(ix[key], watermark)
    if k == "verify":
        return verify_page(ix[key], watermark)
    if k == "calls":
        return calls_page(item[1], ix[key], watermark)
    if k == "board":
        return board_page(BOARDS[item[1] - 1], ix[key], watermark)
    if k == "blank":
        return blank_page(item[1], ix[key])
    if k == "terms":
        return terms_page(ix[key])
    raise KeyError(k)


PREVIEW_PICKS = [("board", 1), ("calls", 0), ("key",), ("verify",)]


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
        f'<div class="panel2" style="margin-top:12px;height:540px"><div style="width:750px;margin-top:0px">{hero_svg("100%")}</div>'
        f'<div class="rib" style="left:22px;bottom:70px;font-size:30px;padding:7px 14px 8px;transform:rotate(-4deg)">{N_BOARDS} boards</div>'
        f'<div class="rib" style="left:22px;bottom:20px;font-size:30px;padding:7px 14px 8px;transform:rotate(-4deg)">Clap-and-say key</div></div>'
        f'<div class="hd" style="font-size:50px;margin-top:34px">Quarter · Eighth · Half Notes</div>'
        f'<div class="hd" style="font-size:132px;margin-top:0px">Rhythm Bingo</div>'
        f'<div class="sub" style="font-size:29px;margin-top:8px">Calling cards with ta and ti-ti · 4 × 4 boards</div>'
        f'<div class="band">Grades K–3 <em>·</em> {N_BOARDS} boards <em>·</em> {N_PAT} calling cards <em>·</em> {rg["total"]} pages</div></div>')


def preview_square_1(img1, img2):
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:70px;margin-top:18px">{N_BOARDS} different boards</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">A different set of patterns on every board</div>'
        f'<div style="display:flex;gap:56px;margin-top:34px;align-items:flex-start;width:900px;justify-content:center">'
        f'<div style="width:420px"><div class="shot"><img src="{img1}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div class="lbl">Board 1<span>4 × 4, all stems up</span></div></div>'
        f'<div style="width:420px"><div class="shot"><img src="{img2}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div class="lbl">Board 2<span>Different set, new order</span></div></div></div>'
        f'<div class="band">{N_BOARDS} boards <em>·</em> {N_PAT} patterns <em>·</em> print and play</div></div>')


def preview_square_2():
    """Thumbnail 3: how it works, three steps, drawn from the real card and board code."""
    b = BOARDS[0]
    pid = b["cells"][1]
    card = (svg(CALL_W, CALL_H, calling_card(pid, 0, 0), "display:block;width:100%;height:auto")
            + f'<div style="border-top:2px solid #000;text-align:center;font-family:Oswald;font-weight:700;font-size:30px;padding:18px 0 20px;line-height:1;white-space:nowrap">'
              f'<span style="background:#000;color:{ACCENT};padding:4px 12px 6px;border-radius:6px">{escape(pat_says(PATTERNS[pid - 1]))}</span></div>')
    w, h = TILE_W, TILE_H
    sub = "".join(f'<g class="bsq">{tile_notation(b["cells"][r * 4 + c], c * w, r * h)}</g>' for r, c in ((0, 0), (0, 1), (1, 0), (1, 1)))
    cx, cy = w + w / 2, h / 2
    disc = (f'<rect x="{w + 2}" y="2" width="{w - 4}" height="{h - 4}" fill="#fff"/><circle cx="{cx}" cy="{cy}" r="44" fill="#000"/>'
            f'<polyline points="{cx - 20},{cy + 2} {cx - 6},{cy + 17} {cx + 22},{cy - 17}" fill="none" stroke="{ACCENT}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')
    grid = sub + disc + (f'<rect x="1" y="1" width="{2 * w - 2}" height="{2 * h - 2}" fill="none" stroke="#000" stroke-width="2.4"/>'
                         f'<line x1="{w}" y1="0" x2="{w}" y2="{2 * h}" stroke="#000" stroke-width="1.7"/>'
                         f'<line x1="0" y1="{h}" x2="{2 * w}" y2="{h}" stroke="#000" stroke-width="1.7"/>')
    board2 = svg(2 * w, 2 * h, grid, "display:block;width:100%;height:auto")
    sg, w4, h4 = board_grid(b, scale=0.5)
    cw = w * 0.5
    row = "".join(f'<rect x="{c * cw + 2}" y="2" width="{cw - 4}" height="{h * 0.5 - 4}" fill="#fff"/>'
                  f'<circle cx="{c * cw + cw / 2}" cy="{h * 0.25}" r="21" fill="#000"/>'
                  f'<polyline points="{c * cw + cw / 2 - 10},{h * 0.25 + 1} {c * cw + cw / 2 - 3},{h * 0.25 + 8} {c * cw + cw / 2 + 11},{h * 0.25 - 8}" '
                  f'fill="none" stroke="{ACCENT}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' for c in range(4))
    board3 = svg(w4 + 2, h4 + 2, f'<g transform="translate(1 1)">{sg}{row}'
                 f'<rect x="1.4" y="1.4" width="{w4 - 2.8}" height="{h4 - 2.8}" fill="none" stroke="#000" stroke-width="2.6"/></g>', "display:block;width:100%;height:auto")
    steps = [("1", card, "Clap and say it", "ta, ti-ti, ta-a, shh"), ("2", board2, "Find and cover", "Students cover the pattern"),
             ("3", board3, "Four in a row", "Across, down or diagonal")]
    cols = "".join(f'<div class="step"><div class="num">{n}</div><div class="crop">{img}</div><div class="cap">{a}<span>{b_}</span></div></div>'
                   for n, img, a, b_ in steps)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:72px;margin-top:20px">How it works</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Three steps, no prep beyond printing</div>'
        f'<div style="position:relative;display:flex;gap:24px;margin-top:140px;align-items:flex-start">{cols}'
        f'<div class="swm" style="font-size:160px">PREVIEW</div></div>'
        f'<div class="band">Listen <em>·</em> find <em>·</em> cover <em>·</em> bingo</div></div>')


def preview_square_3(imgs):
    rg = ranges()
    labels = [("Calling cards", f"{N_PAT} cards with syllables"), ("Clap-and-say key", "5 symbols, what we do"), ("Calling list", "tick boxes and counts"),
              ("Answer verification", "every pattern counted"), ("How to play", "tie rule, variations"), ("Blank boards", "make your own")]
    tiles = "".join(f'<div style="width:206px"><div class="shot"><img src="{src}"></div><div class="lbl" style="margin-top:12px">{a}<span>{b}</span></div></div>'
                    for src, (a, b) in zip(imgs, labels))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:16px">Everything you need</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">{N_BOARDS} boards plus the teacher pages</div>'
        f'<div style="position:relative;display:flex;flex-wrap:wrap;gap:22px 40px;width:900px;margin-top:34px;justify-content:center">{tiles}'
        f'<div class="swm" style="font-size:140px">PREVIEW</div></div>'
        f'<div class="band">{rg["total"]} pages <em>·</em> clap-and-say key <em>·</em> teacher notes</div></div>')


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
    cc = cell_counts(BOARDS)
    mn, mx = min(min(c) for c in cc.values()), max(max(c) for c in cc.values())
    tt = pattern_totals(BOARDS)
    mnt, mxt = min(tt.values()), max(tt.values())
    a = SIM
    desc = f"""Students clap quarter notes but freeze at a rest, and ti-ti never sticks? This rhythm bingo game has them listen to a pattern, find it on their board and cover it, so every call is a quick rhythm-reading and listening check on quarter notes, eighth notes, half notes and rests. {N_BOARDS} different boards, {N_PAT} calling cards with the syllables under every note, a clap-and-say key, and nothing to prep except printing.

WHAT'S INCLUDED ({n} pages, PDF, US Letter)
• Cover page (1 page)
• Teacher notes (1 page) and How to Play with ways to call, variations and a tie rule (1 page)
• Clap-and-say key: the five symbols, what we say and what we do with our hands (1 page)
• Calling list: all {N_PAT} patterns with tick boxes, syllables and counts (1 page)
• Answer verification: every pattern, its beats and how often it appears on the boards (1 page)
• {N_PAT} calling cards, {CALLS_PER_PAGE} per page, each pattern with ta, ti-ti, ta-a or shh under every note ({N_CALL_PAGES} pages)
• {N_BOARDS} bingo boards, 4 × 4, one per page ({N_BOARDS} pages)
• Two blank boards: draw your own, and one with staff squares ready to write in (2 pages)
• Terms of use and thank-you page (1 page)

THE RHYTHMS
• Quarter note (ta) and quarter rest (shh): 1 beat each
• Two beamed eighth notes (ti-ti): 1 beat
• Half note (ta-a) and half rest (shh-shh): 2 beats each
{N_PAT} one-measure patterns in 4/4, each adding up to exactly 4 beats, drawn on a one-line rhythm staff in standard notation, with stems, beams and rests engraved correctly.

DIFFERENT BOARDS, FAIR COUNTS
Every board holds {BOARD_SIZE} of the {N_PAT} patterns, so each board has its own set as well as its own arrangement. No two boards share a set or a winning line. Each pattern is on {mnt if mnt == mxt else f"{mnt} to {mxt}"} of the {N_BOARDS} boards and lands in each of the 16 squares on only {mn} to {mx} of them, and the verification page shows every count.

HOW IT WORKS
Draw a card and clap and say the pattern (or show the card for an easier game). Students find it on their board and cover it. Four in a row wins, and the winner claps the covered patterns back. A tie rule is on the How to Play page. In {TRIALS:,} simulated games with all {N_BOARDS} boards in play, the first bingo came after a median of {a['median']} calls, and two boards tied on that call in {a['ties']:.0%} of games.

• Grades K-3
• Non-seasonal: works all year
• Prints well in black and white
• No songs, lyrics or copyrighted characters

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.

{DISCLOSURE}"""
    return f"""# UPLOAD: {TITLE}: {SUBTITLE} (TpT 107)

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

Kindergarten, 1st, 2nd, 3rd (`kindergarten`, `1st-grade`, `2nd-grade`, `3rd-grade` in tpt.json).

## 4. Subjects and tags

- Subject: Music
- Tags: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Resource type

- Games
- Activities
- Printables

(`tools/tpt.js` does not set resource type; pick these by hand if TpT asks.)

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Pr4.2 (rhythm reading and performing), grades K-3. Leave blank if unsure.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. The {n}-page single sits inside the $4.50-6.50 classroom-single band.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 pages, watermarked "PREVIEW"): board 1, calling cards #1-#8, the clap-and-say key and the answer verification page.

## 9. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© {YEAR} {STORE} · {BRAND} · For single-classroom use".
- [ ] Run `node tools/tpt.js publish tpt/107-rhythm-bingo-quarter-eighth-half-notes --dry-run` first to confirm the tags and the "Other Digital Goods - No Physical Media" tax code.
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
    pdf_png(PDF, ix[("board", 2)], "board2", 120)
    for key, name in ((("calls", 0), "t_calls"), (("key",), "t_key"), (("list",), "t_list"), (("verify",), "t_verify"),
                      (("howto",), "t_how"), (("blank", "staff"), "t_blank")):
        pdf_png(PDF, ix[key if len(key) > 1 else key[0]], name, 90)
    sq = [write("cover.html", cover_square()), write("p1.html", preview_square_1("board1.png", "board2.png")), write("p2.html", preview_square_2()),
          write("p3.html", preview_square_3(["t_calls.png", "t_key.png", "t_list.png", "t_verify.png", "t_how.png", "t_blank.png"]))]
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


def read_fig(inner, n0, frame=True):
    """Re-derive the rhythm from the drawn primitives only. Returns (events, errors); events = (onset, duration, kind) in beats."""
    errs, ev = [], []
    heads = els(inner, "text", "nh")
    rests = els(inner, "text", "rs")
    stems = els(inner, "line", "sm")
    beams = els(inner, "rect", "bm")
    for hd in heads:
        cp, hx, hy = hd["data-cp"], float(hd["x"]), float(hd["y"])
        if cp not in ("E0A4", "E0A3") or not near(hy, 0):
            errs.append("notehead glyph or line wrong")
            continue
        sx = hx + HEAD_W - STEM_W / 2
        mine = [s for s in stems if near(s["x1"], sx) and near(s["x2"], sx)]
        if len(mine) != 1:
            errs.append(f"head at {hx:.2f} has {len(mine)} stems on its right edge")
            continue
        s = mine[0]
        if not (near(s["y1"], -0.168) and float(s["y2"]) < -3.0 and near(s["stroke-width"], STEM_W)):
            errs.append("stem not attached at the right edge going up")
        nb = sum(1 for bm in beams if float(bm["x"]) <= sx - STEM_W / 2 + 1e-6 and sx + STEM_W / 2 <= float(bm["x"]) + float(bm["width"]) + 1e-6
                 and near(bm["y"], float(s["y2"])) and near(bm["height"], BEAM_T))
        if cp == "E0A3":
            dur = Fr(2) if nb == 0 else None
            kind = "h"
        else:
            dur = {0: Fr(1), 1: Fr(1, 2)}.get(nb)
            kind = "q" if nb == 0 else "e"
        if dur is None:
            errs.append("impossible head/stem/beam combination")
            continue
        ev.append(((hx - n0) / BEAT, dur, kind))
    for r in rests:
        if not near(r["y"], 0):
            errs.append("rest not on the staff line")
        d = {"E4E5": (Fr(1), "r"), "E4E4": (Fr(2), "H")}.get(r["data-cp"])
        if not d:
            errs.append("unknown rest glyph")
            continue
        ev.append(((float(r["x"]) - n0) / BEAT, d[0], d[1]))
    ev.sort(key=lambda e: e[0])
    for bm in beams:
        if len([e for e in ev if e[2] == "e" and float(bm["x"]) - 1e-6 <= n0 + e[0] * BEAT + HEAD_W - STEM_W <= float(bm["x"]) + float(bm["width"])]) != 2:
            errs.append("a beam must join exactly two eighth notes")
    return ev, errs


def derive_tokens(ev):
    """Events -> token string and beat positions; checks onsets are cumulative and eighths pair up on the beat."""
    errs, toks, pos, i = [], "", Fr(0), 0
    while i < len(ev):
        on, dur, kind = ev[i]
        if abs(float(on) - float(pos)) > 0.012:
            errs.append(f"event at beat {float(on):.2f} but the music is at beat {float(pos):.2f}")
        if kind == "e":
            nxt = ev[i + 1] if i + 1 < len(ev) else None
            if not nxt or nxt[2] != "e" or abs(float(nxt[0]) - float(on) - 0.5) > 0.012 or abs(float(on) - round(float(on))) > 0.012:
                errs.append("eighth notes must come in a beamed pair starting on a beat")
                break
            toks += "e"
            pos += Fr(1)
            i += 2
            continue
        toks += kind
        pos += dur
        i += 1
    return toks, pos, errs


def fig_decode(inner, n0, frame=True):
    ev, errs = read_fig(inner, n0, frame)
    toks, total, e2 = derive_tokens(ev)
    return toks, total, errs + e2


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


def fig_group_errors(g, inner, label, expect_tokens=None, ts=False, frame=True):
    errs = zone_errors(g, label)
    n0 = float(g["data-n0"])
    want_n0 = (N0_TS if ts else N0_PLAIN) if frame else 0.6
    if not near(n0, want_n0):
        errs.append(f"{label}: first beat starts at {n0}, expected {want_n0}")
    lb = local_bb(inner)
    s, tx = float(g["data-s"]), float(g["data-tx"])
    ty_m = re.search(r"translate\(([\d.\-]+) ([\d.\-]+)\)", g["transform"])
    tx2, ty = float(ty_m.group(1)), float(ty_m.group(2))
    bb = [tx2 + s * lb[0], ty + s * lb[1], tx2 + s * lb[2], ty + s * lb[3]]
    if any(abs(a - float(c)) > 0.05 for a, c in zip(bb, g["data-bb"].split(","))):
        errs.append(f"{label}: recorded box does not match the drawn elements")
    toks, total, e2 = fig_decode(inner, n0, frame)
    errs += [f"{label}: {e}" for e in e2]
    if expect_tokens is not None:
        if toks != expect_tokens:
            errs.append(f"{label}: drawing reads as {toks!r}, expected {expect_tokens!r}")
        want = sum(TOKENS[t]["beats"] for t in expect_tokens)
        if total != want or (frame and total != 4):
            errs.append(f"{label}: drawn durations add to {total}, expected {want}")
    if frame:
        sl = els(inner, "line", "sl")
        bl = els(inner, "line", "bl")
        tk = els(inner, "rect", "tk")
        if len(sl) != 1 or float(sl[0]["y1"]) != 0 or float(sl[0]["y2"]) != 0:
            errs.append(f"{label}: needs exactly one horizontal staff line")
        if len(bl) != 2 or len(tk) != 1:
            errs.append(f"{label}: needs a start bar line and a final bar line (thin + thick)")
        else:
            xs = sorted(float(b["x1"]) for b in bl)
            lastbeat = n0 + 4 * BEAT
            if not (xs[0] < n0 and xs[1] <= lastbeat and float(tk[0]["x"]) > xs[1] and xs[1] > n0 + 3 * BEAT):
                errs.append(f"{label}: bar lines misplaced")
        ts_el = els(inner, "text", "ts")
        if ts and len(ts_el) != 2 or (not ts and ts_el):
            errs.append(f"{label}: time signature digits wrong")
        if ts:
            cys = []
            for t in ts_el:
                k = float(t["font-size"]) / 4
                x0, y0, x1, y1, _ = (v * k for v in gbox(int(t["data-cp"], 16)))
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
    return errs


def verify_pool():
    errs = []
    if N_PAT < 24 or len(set(PATTERNS)) != N_PAT:
        errs.append("the pool must be at least 24 distinct patterns")
    sounds = set()
    for i, p in enumerate(PATTERNS, 1):
        if pat_beats(p) != 4:
            errs.append(f"pattern {i} {p!r} adds up to {pat_beats(p)} beats")
        if set(p) - set(TOKENS):
            errs.append(f"pattern {i}: unknown token")
            continue
        rests = [t in "rH" for t in p]
        if any(a and b for a, b in zip(rests, rests[1:])):
            errs.append(f"pattern {i} {p!r}: two rests in a row")
        if sum(TOKENS[t]["beats"] for t in p if t in "rH") > 2:
            errs.append(f"pattern {i} {p!r}: more than two beats of rest")
        # what is heard: (onset, sounding length) of each played note; two patterns must not sound the same
        b, heard = Fr(0), []
        for t in p:
            if t in "qeh":
                heard.append((b, TOKENS[t]["beats"], t == "e"))
            b += TOKENS[t]["beats"]
        if tuple(heard) in sounds:
            errs.append(f"pattern {i} {p!r} sounds the same as an earlier pattern")
        sounds.add(tuple(heard))
    # tokens taught: every symbol appears in the pool, and only the five taught symbols are drawn
    used = set("".join(PATTERNS))
    if used != set(TOKENS):
        errs.append(f"pool uses {sorted(used)}, expected {sorted(TOKENS)}")
    # syllable table matches the note names
    exp = {"q": "ta", "e": "ti-ti", "r": "shh", "h": "ta-a", "H": "shh-shh"}
    for t, s in exp.items():
        if TOKENS[t]["say"] != s:
            errs.append(f"syllable for {t} is {TOKENS[t]['say']}")
    if any(TOKENS[t]["beats"] != b for t, b in (("q", 1), ("e", 1), ("r", 1), ("h", 2), ("H", 2))):
        errs.append("token beat values wrong")
    return errs


def verify_pages():
    errs = []
    bad_pool = [i for i in IDS]
    # boards
    for b in BOARDS:
        h = board_page(b, 0)
        sq = re.findall(r'<g class="bsq" data-pid="(\d+)" data-cell="([^"]+)">(.*?)</g></g>', h, re.S)
        sq2 = [(m.group(1), m.group(2), m.group(3)) for m in re.finditer(r'<g class="bsq" data-pid="(\d+)" data-cell="([^"]+)">(<g class="sy.*?</g>)</g>', h, re.S)]
        if len(sq2) != 16:
            errs.append(f"board {b['n']}: {len(sq2)} squares drawn")
            continue
        for i, (pid, cell, inner_g) in enumerate(sq2):
            gm = re.match(r'<g class="sy pattern"([^>]*)>(.*)</g>$', inner_g, re.S)
            g, inner = attrs(gm.group(1)), gm.group(2)
            if int(pid) != b["cells"][i]:
                errs.append(f"board {b['n']} square {i}: wrong pattern id")
            errs += fig_group_errors(g, inner, f"board {b['n']} sq {i + 1}", PATTERNS[b["cells"][i] - 1])
            cx, cy, cw, ch = (float(v) for v in cell.split(","))
            zx, zy, zw, zh = (float(v) for v in g["data-zone"].split(","))
            if (round(cx, 1), round(cy, 1), round(cw, 1), round(ch, 1)) != (round(zx, 1), round(zy, 1), round(zw, 1), round(zh, 1)):
                errs.append(f"board {b['n']} sq {i + 1}: zone != cell")
            # padding to the cell edges: at least the stroke width and at least 4 pt
            x0, y0, x1, y1 = (float(v) for v in g["data-bb"].split(","))
            if min(x0 - cx, y0 - cy, cx + cw - x1, cy + ch - y1) < max(float(g["data-sw"]), 4.0):
                errs.append(f"board {b['n']} sq {i + 1}: notation too close to its square's edge")
    # cards
    for k in range(N_CALL_PAGES):
        h = calls_page(k, 0)
        cards = re.findall(r'<rect [^>]*data-card="(\d+)"', h)
        if [int(c) for c in cards] != IDS[k * CALLS_PER_PAGE:(k + 1) * CALLS_PER_PAGE]:
            errs.append(f"calls page {k}: cards {cards}")
    for pid in IDS:
        h = calling_card(pid, 0, 0)
        gs = groups(h, "pattern card")
        if len(gs) != 1:
            errs.append(f"card {pid}: needs one pattern drawing")
            continue
        g, inner = gs[0]
        p = PATTERNS[pid - 1]
        errs += fig_group_errors(g, inner, f"card {pid}", p, ts=True)
        toks, _, _ = fig_decode(inner, float(g["data-n0"]))
        sy = re.findall(r'<text class="syl" data-id="(\d+)" data-s="([^"]*)" data-bb="([^"]+)" data-cell="([^"]+)"[^>]*x="([\d.\-]+)"[^>]*data-onset="([\d.]+)"', h)
        want = [TOKENS[t]["say"] for t in toks]
        if [s[1] for s in sy] != want:
            errs.append(f"card {pid}: syllables {[s[1] for s in sy]} do not match the drawn rhythm {want}")
        ev, _ = read_fig(inner, float(g["data-n0"]))
        for (sid, s, bb, cell, x, on), e in zip(sy, [e for e in ev if True]):
            pass
        # label x centres under the token, onset matches
        s_, tx = float(g["data-s"]), float(g["data-tx"])
        pos = Fr(0)
        for (sid, s, bb, cell, x, on), t in zip(sy, toks):
            if abs(float(on) - float(pos)) > 0.01:
                errs.append(f"card {pid}: syllable onset {on} != beat {float(pos)}")
            pos += TOKENS[t]["beats"]
            b0 = [float(v) for v in bb.split(",")]
            c0 = [float(v) for v in cell.split(",")]
            if b0[0] < c0[0] + 4 or b0[1] < c0[1] + 4 or b0[2] > c0[0] + c0[2] - 4 or b0[3] > c0[1] + c0[3] - 4:
                errs.append(f"card {pid}: syllable {s!r} too close to the card edge")
            nx0 = tx + s_ * (float(g["data-n0"]) + float(on) * BEAT)
            if not (nx0 - 2 <= float(x) <= nx0 + s_ * 2 * BEAT):
                errs.append(f"card {pid}: syllable {s!r} not under its note")
        boxes = [[float(v) for v in b.split(",")] for _, _, b, _, _, _ in sy]
        for p1, p2 in zip(boxes, boxes[1:]):
            if p2[0] - p1[2] < 3:
                errs.append(f"card {pid}: two syllables are less than 3pt apart")
    h = howto_page(0)
    sy5 = groups(h, "symbol")
    if [g["data-pid"] for g, _ in sy5] != list("qehrH"):
        errs.append("how to play: the five symbols are missing")
    for g, inner in sy5:
        errs += fig_group_errors(g, inner, f"how-to symbol {g['data-pid']}", g["data-pid"], frame=False)
    # calling list
    h = list_page(0)
    gs = groups(h, "pattern lst")
    if len(gs) != N_PAT:
        errs.append("calling list: wrong row count")
    for (g, inner), pid in zip(gs, IDS):
        errs += fig_group_errors(g, inner, f"list row {pid}", PATTERNS[pid - 1])
    says = [(i, unescape(t)) for i, t in re.findall(r'class="lsay" data-id="(\d+)" data-s="([^"]*)"', h)]
    cnts = [(i, unescape(t)) for i, t in re.findall(r'class="lct" data-id="(\d+)" data-s="([^"]*)"', h)]
    for (i, s), (j, c) in zip(says, cnts):
        toks = fig_decode(gs[int(i) - 1][1], float(gs[int(i) - 1][0]["data-n0"]))[0]
        if s != pat_says(toks) or c != pat_count(toks):
            errs.append(f"calling list row {i}: says {s!r}/{c!r} but the drawing is {toks!r}")
    for m in re.finditer(r'class="(?:lsay|lwd|lct)"[^>]*data-bb="([^"]+)" data-cell="([^"]+)"', h):
        b0 = [float(v) for v in m.group(1).split(",")]
        c0 = [float(v) for v in m.group(2).split(",")]
        if b0[0] < c0[0] + 2 or b0[2] > c0[0] + c0[2] - 2 or b0[1] < c0[1] + 1 or b0[3] > c0[1] + c0[3] - 1:
            errs.append("calling list: text outside its row")
    rows = [(float(re.search(r'data-bb="([\d.\-]+),[^"]*"', m).group(1)), float(re.search(r'data-bb="[^,]*,[^,]*,([\d.\-]+),', m).group(1)), i)
            for i, m in enumerate(re.findall(r'<text class="(?:lsay)"[^>]*>', h))]
    # the say text must not run into the count column on the same row
    for m_say, m_ct in zip(re.findall(r'class="lsay"[^>]*data-bb="([^"]+)"', h), re.findall(r'class="lct"[^>]*data-bb="([^"]+)"', h)):
        a = [float(v) for v in m_say.split(",")]
        c = [float(v) for v in m_ct.split(",")]
        if a[2] > c[0] - 6:
            errs.append("calling list: syllables run into the count column")
    # verification
    h = verify_page(0)
    cc = cell_counts(BOARDS)
    seen_rows = 0
    for m in re.finditer(r"<tr><td>(\d+)</td><td[^>]*>(?:<svg.*?</svg>)</td><td><b>([^<]*)</b></td><td[^>]*>(\d+)</td><td[^>]*>(\d+)</td><td[^>]*>([\d–]+)</td></tr>", h, re.S):
        pid = int(m.group(1))
        p = PATTERNS[pid - 1]
        seen_rows += 1
        if m.group(2) != pat_says(p) or int(m.group(3)) != 4 or int(m.group(4)) != sum(pid in b["cells"] for b in BOARDS) \
                or m.group(5) != f"{min(cc[pid])}–{max(cc[pid])}":
            errs.append(f"verification row {pid} does not match the boards")
        if sum(cc[pid]) != int(m.group(4)):
            errs.append(f"verification row {pid}: square counts do not add to the board count")
    if seen_rows != N_PAT:
        errs.append(f"verification page: {seen_rows} rows parsed, expected {N_PAT}")
    if len(re.findall(r"<tr><td>\d+</td><td", h)) != N_PAT:
        errs.append("verification page: wrong number of rows")
    for g, inner in groups(h, "pattern ver"):
        pid = int(g["data-pid"])
        errs += fig_group_errors(g, inner, f"verification {pid}", PATTERNS[pid - 1])
    # clap-and-say key
    h = key_page(0)
    syms = groups(h, "symbol")
    if [g["data-pid"] for g, _ in syms] != list("qehrH"):
        errs.append("key page: symbols missing")
    for g, inner in syms:
        t = g["data-pid"]
        errs += fig_group_errors(g, inner, f"key symbol {t}", t, frame=False)
    for g, inner in groups(h, "pattern card"):
        pid = int(g["data-pid"])
        errs += fig_group_errors(g, inner, f"key example {pid}", PATTERNS[pid - 1], ts=True)
    # blank board with staves
    h = blank_page("staff", 0)
    st = groups(h, "blankstaff")
    if len(st) != 16:
        errs.append("blank staff board: needs 16 staves")
    for g, inner in st:
        errs += zone_errors(g, "blank staff")
        if els(inner, "text", "nh") or els(inner, "text", "rs"):
            errs.append("blank staff board has notes")
    # cover hero
    hs = hero_svg("100%")
    for g, inner in groups(hs, "pattern"):
        errs += fig_group_errors(g, inner, "cover tile", PATTERNS[int(g["data-pid"]) - 1])
    for g, inner in groups(hs, "pattern card"):
        errs += fig_group_errors(g, inner, "cover card", PATTERNS[int(g["data-pid"]) - 1], ts=True)
    return errs


def verify_boards_text():
    errs = board_errors(BOARDS)
    cc = cell_counts(BOARDS)
    for i in IDS:
        if sum(cc[i]) != sum(i in b["cells"] for b in BOARDS):
            errs.append(f"pattern {i}: square counts do not match the boards it is on")
    if SIM["median"] < 4 or SIM["earliest"] < 4:
        errs.append("simulation: a bingo needs at least 4 calls")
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
    """Rendered pages at 96 dpi: gap between body and footer rule >= 8 px; no blank band over 12% of the page height (calling cards and boards excepted by design)."""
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
        if f"BOARD {n}" not in t.upper() or f"of {N_BOARDS}" not in t:
            errs.append(f"board {n}: page {ix[('board', n)]} lacks its label")
    found = {int(m) for k in range(N_CALL_PAGES) for m in re.findall(r"#(\d+)", txt[ix[("calls", k)] - 1])}
    if not set(IDS) <= found:
        errs.append(f"calling-card pages missing #{sorted(set(IDS) - found)}")
    where = {}
    for i, t in enumerate(txt, 1):
        if i == 1:
            continue
        for key, needle in (("teacher", "Teacher Notes"), ("howto", "How to Play"), ("key", "Clap-and-Say Key"), ("verify", "Answer Verification"),
                            ("list", f"Calling list: the {N_PAT}"), ("terms", "Terms of Use")):
            if needle.upper() in t[:220].upper():
                where.setdefault(key, i)
    for key in ("teacher", "howto", "key", "list", "verify", "terms"):
        if where.get(key) != ix[key]:
            errs.append(f"page reference for {key}: plan says {ix[key]}, the PDF has it on {where.get(key)}")
    tn = txt[ix["teacher"] - 1]
    rg = ranges()
    for need in (rg["boards"], rg["calls"], rg["blank"], str(rg["list"]), str(rg["verify"]), str(rg["key"]), f"{rg['total']} pages", f"{N_BOARDS} boards", f"{N_PAT} calling cards"):
        if str(need).lower() not in tn.lower():
            errs.append(f"teacher notes: '{need}' not found")
    how = txt[ix["howto"] - 1]
    for need in (f"median of {SIM['median']} calls", f"{SIM['ties']:.0%} of games", "same card, they all win", "tie-breaker"):
        if need not in how:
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
    tagopts = set(json.load(open(os.path.join(TPT, "TAG-OPTIONS.json")))["options"])
    if not set(tj["tags"]) <= tagopts:
        errs.append("a tag is not in TAG-OPTIONS.json")
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    elif len(m.group(1).strip()) > 80:
        errs.append(f"UPLOAD.md: title is {len(m.group(1).strip())} chars (max 80)")
    m2 = re.search(r"^## 2\. Description\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m2 or DISCLOSURE not in m2.group(1) or "checked by hand" in up:
        errs.append("UPLOAD.md: description block missing the disclosure line (or has the old one)")
    else:
        d = m2.group(1)
        if f"({rg['total']} pages" not in d:
            errs.append("UPLOAD.md: description page count does not match the PDF")
        # the page counts listed under WHAT'S INCLUDED must add up
        inc = d.split("WHAT'S INCLUDED")[1].split("THE RHYTHMS")[0]
        tot = sum(int(x) for x in re.findall(r"\((\d+) pages?\)", inc))
        if tot != rg["total"]:
            errs.append(f"UPLOAD.md: included page counts add to {tot}, PDF has {rg['total']}")
        if "Please leave a rating" not in d or "Follow the Hudson Beat store" not in d:
            errs.append("UPLOAD.md: standard closing lines missing")
        first2 = " ".join(d.split("\n")[:1])
        if "?" not in first2:
            errs.append("UPLOAD.md: description should open with the teacher's problem")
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
        print("\n".join(" - " + e for e in errs[:60]))
        sys.exit(1)
    cc = cell_counts(BOARDS)
    print(f"CHECK OK: {N_PAT} distinct patterns, each re-read from its drawn heads, stems, beams and rests: durations add to 4 beats and syllables match the notes; "
          f"{N_BOARDS} boards: all layouts different, no shared winning line, {N_PAT} patterns each on {min(pattern_totals(BOARDS).values())}-{max(pattern_totals(BOARDS).values())} boards, every board a different 16-pattern set, each in each square on "
          f"{min(min(c) for c in cc.values())}-{max(max(c) for c in cc.values())} boards; every board square, calling card, list row, verification row, key symbol decoded and matched; "
          f"every drawing inside its box with padding >= its stroke width; time-signature digits centred in the staff halves; "
          f"simulated first bingo median {SIM['median']} calls, tie rate {SIM['ties']:.0%}; "
          f"PDF {len(plan())} Letter pages (footer gap >= 8px, no blank band > 12%), preview {len(PREVIEW_PICKS)} watermarked pages, fonts embedded; "
          f"images 2000x2000; tpt.json and UPLOAD.md ok.")


if __name__ == "__main__":
    if "--find-seed" in sys.argv:
        print(find_seed())
    elif "--check" in sys.argv:
        check()
    else:
        build()
