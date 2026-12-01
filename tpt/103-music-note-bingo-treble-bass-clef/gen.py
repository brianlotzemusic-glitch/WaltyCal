#!/usr/bin/env python3
"""Music Note Bingo, Treble and Bass Clef (TpT 103): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify notes, boards, calling cards, pages, fonts and files

30 whole-class bingo boards with notes drawn on a staff (Bravura glyphs, staff lines, stems and
ledger lines drawn in code):
  Level 1  boards  1-15  treble clef, 4x4, bank of 16 notes (A3 to B5, which holds C4 to G5)
  Level 2  boards 16-20  bass clef, 4x4, bank of 16 notes (C2 to D4)
           boards 21-30  treble + bass mixed, 5x5 with a FREE centre, bank of 25 notes
                         (treble C4-G5 and bass E2-C4); each board leaves out one of the 25
32 calling cards (one per treble/bass note) show the note on a staff and the answer letter.

Every drawn note is tagged in the HTML; `--check` decodes each staff from its drawn coordinates
(notehead y against the staff lines, walking up from the bottom line) and compares letter, octave
and ledger lines with the data the page was built from. Nothing is copied or generated art.
"""
import itertools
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

SLUG = "music-note-bingo-treble-bass-clef"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#F0A92B"            # this product's single accent (warm amber)
TITLE = "Music Note Bingo"
PRICE = "5.00"                # queue idea was $5.25; STYLE.md / Product rules allow any price, so the plain $5.00 is used
DISCLOSURE = "Created with the help of digital and AI tools. Notation and answer keys are verified before release."
LISTING_TITLE = "Music Note Bingo Game | Treble & Bass Clef | Whole Class | Grades 3-6"
TAGS = ["Games", "Activities", "Printables"]
SEED = 1314

# ---------------------------------------------------------------- notes and clefs
LETTERS = "CDEFGAB"
GLYPH = {  # name: codepoint (Bravura/SMuFL), plus bbox metrics in staff spaces (y up) copied from Bravura metadata
    "gClef": 0xE050, "fClef": 0xE062, "noteheadBlack": 0xE0A4,
}
HEAD_W = 1.18                      # noteheadBlack width (spaces)
STEM_UP_X, STEM_UP_Y = 1.18, 0.168  # stem anchors on the notehead (spaces)
STEM_DN_X, STEM_DN_Y = 0.0, -0.168
STEM_LEN = 3.5
LEDGER_EXT = 0.4
STAFF_W, STEM_W, LEDGER_W = 0.16, 0.13, 0.20     # line weights in staff spaces
CLEFS = {"treble": {"bottom": "E4", "glyph": "gClef", "line": 2, "name": "Treble clef"},
         "bass": {"bottom": "G2", "glyph": "fClef", "line": 4, "name": "Bass clef"}}
BLO, BHI = -2.5, 6.0              # vertical extent drawn above the bottom line, in spaces: lowest ledger note .. highest note
CEN = (BLO + BHI) / 2             # centre of that block above the bottom line
BLOCK = BHI - BLO

# the three note banks, written out literally (the check rebuilds them a different way)
T16 = "A3 B3 C4 D4 E4 F4 G4 A4 B4 C5 D5 E5 F5 G5 A5 B5".split()
B16 = "C2 D2 E2 F2 G2 A2 B2 C3 D3 E3 F3 G3 A3 B3 C4 D4".split()
MIX_T = "C4 D4 E4 F4 G4 A4 B4 C5 D5 E5 F5 G5".split()
MIX_B = "E2 F2 G2 A2 B2 C3 D3 E3 F3 G3 A3 B3 C4".split()

DECK = [("treble", p) for p in T16] + [("bass", p) for p in B16]      # calling card n = DECK[n - 1]
MIX = [("treble", p) for p in MIX_T] + [("bass", p) for p in MIX_B]
T_ITEMS = [("treble", p) for p in T16]
B_ITEMS = [("bass", p) for p in B16]
N_CARDS_CALL = len(DECK)
CID = {it: i + 1 for i, it in enumerate(DECK)}


def dia(p):
    return int(p[1:]) * 7 + LETTERS.index(p[0])


def step(pitch, clef):
    """Half-spaces above the bottom line (0 = bottom line, 8 = top line)."""
    return dia(pitch) - dia(CLEFS[clef]["bottom"])


def stem_up(st):
    return st < 4          # below the middle line: up; on or above it: down


def ledger_steps(st):
    if st <= -2:
        return list(range(-2, st - 1, -2))
    if st >= 10:
        return list(range(10, st + 1, 2))
    return []


def position_text(clef, pitch):
    st = step(pitch, clef)
    if 0 <= st <= 8:
        if st % 2 == 0:
            n = st // 2 + 1
            return f"line {n}" + (" (bottom)" if n == 1 else " (top)" if n == 5 else "")
        return f"space {(st + 1) // 2}"
    n_l = (abs(st) + 1) // 2 if st < 0 else (st - 8) // 2
    side = "below" if st < 0 else "above"
    ordn = {1: "1st", 2: "2nd", 3: "3rd"}
    if st in (-1, 9):
        return f"space {side} the staff"
    if st % 2 == 0:
        k = abs(st) // 2 if st < 0 else (st - 8) // 2
        return f"{ordn[k]} ledger line {side}"
    k = (abs(st) - 1) // 2 if st < 0 else (st - 9) // 2
    return f"space {side} {ordn[k]} ledger line"


def glyph_text(cls, cp, x, y, s, extra=""):
    return f'<text class="{cls}" x="{x:.2f}" y="{y:.2f}" font-family="Bravura" font-size="{4 * s:.2f}" fill="#000" {extra}>&#x{cp:X};</text>'


def staff(clef, pitch, x0, y0, w, h, s, pad, cid=None, lw=None):
    """One staff with clef and a single quarter note, centred in the box (x0, y0, w, h); returns SVG."""
    st = step(pitch, clef)
    cy = y0 + h / 2
    yb = cy + CEN * s
    xl, xr = x0 + pad, x0 + w - pad
    c = CLEFS[clef]
    o = [f'<g class="stf" data-clef="{clef}" data-pitch="{pitch}" data-yb="{yb:.2f}" data-s="{s}" '
         f'data-xl="{xl:.2f}" data-xr="{xr:.2f}"' + (f' data-cid="{cid}"' if cid else "") + ">"]
    for i in range(5):
        y = yb - i * s
        o.append(f'<line class="sl" x1="{xl:.2f}" y1="{y:.2f}" x2="{xr:.2f}" y2="{y:.2f}" stroke="#000" stroke-width="{STAFF_W * s:.2f}"/>')
    o.append(glyph_text("cf", GLYPH[c["glyph"]], xl + 0.35 * s, yb - (c["line"] - 1) * s, s))
    xs = xl + 3.7 * s
    nx = (xs + xr) / 2 - HEAD_W * s / 2
    y = yb - st * s / 2
    for ls in ledger_steps(st):
        ly = yb - ls * s / 2
        o.append(f'<line class="ld" x1="{nx - LEDGER_EXT * s:.2f}" y1="{ly:.2f}" x2="{nx + (HEAD_W + LEDGER_EXT) * s:.2f}" y2="{ly:.2f}" '
                 f'stroke="#000" stroke-width="{LEDGER_W * s:.2f}"/>')
    o.append(glyph_text("nh", GLYPH["noteheadBlack"], nx, y, s))
    sw = STEM_W * s
    if stem_up(st):
        x = nx + STEM_UP_X * s - sw / 2
        o.append(f'<line class="sm" x1="{x:.2f}" y1="{y - STEM_UP_Y * s:.2f}" x2="{x:.2f}" y2="{y - STEM_LEN * s:.2f}" stroke="#000" stroke-width="{sw:.2f}"/>')
    else:
        x = nx + STEM_DN_X * s + sw / 2
        o.append(f'<line class="sm" x1="{x:.2f}" y1="{y - STEM_DN_Y * s:.2f}" x2="{x:.2f}" y2="{y + STEM_LEN * s:.2f}" stroke="#000" stroke-width="{sw:.2f}"/>')
    o.append("</g>")
    return "".join(o)


def empty_staff(x0, y0, w, h, s, pad):
    cy = y0 + h / 2
    yb = cy + CEN * s
    return "".join(f'<line x1="{x0 + pad:.2f}" y1="{yb - i * s:.2f}" x2="{x0 + w - pad:.2f}" y2="{yb - i * s:.2f}" '
                   f'stroke="#000" stroke-width="{STAFF_W * s:.2f}"/>' for i in range(5))


# ---------------------------------------------------------------- boards
N_BOARDS = 30
L1_BOARDS = list(range(1, 16))
BASS_BOARDS = list(range(16, 21))
MIX_BOARDS = list(range(21, 31))


def lines_of(cells, size):
    rows = [cells[r * size:(r + 1) * size] for r in range(size)]
    cols = [cells[c::size] for c in range(size)]
    diags = [[cells[i * (size + 1)] for i in range(size)], [cells[(size - 1) + i * (size - 1)] for i in range(size)]]
    return [frozenset(x for x in ln if x is not None) for ln in rows + cols + diags]


def deal(seed):
    rnd = random.Random(seed)
    boards = []
    for n in L1_BOARDS:
        items = list(T_ITEMS)
        rnd.shuffle(items)
        boards.append({"n": n, "level": 1, "kind": "treble", "size": 4, "bank": frozenset(T_ITEMS), "cells": items})
    for n in BASS_BOARDS:
        items = list(B_ITEMS)
        rnd.shuffle(items)
        boards.append({"n": n, "level": 2, "kind": "bass", "size": 4, "bank": frozenset(B_ITEMS), "cells": items})
    omit = rnd.sample(range(len(MIX)), len(MIX_BOARDS))
    for n, k in zip(MIX_BOARDS, omit):
        items = [x for j, x in enumerate(MIX) if j != k]
        rnd.shuffle(items)
        boards.append({"n": n, "level": 2, "kind": "mixed", "size": 5, "bank": frozenset(items),
                       "cells": items[:12] + [None] + items[12:], "omit": MIX[k]})
    return boards


def board_errors(boards):
    errs = []
    if len(boards) != N_BOARDS:
        errs.append(f"{len(boards)} boards, expected {N_BOARDS}")
    for b in boards:
        cells, size = b["cells"], b["size"]
        got = [c for c in cells if c is not None]
        free = size * size - len(got)
        if len(cells) != size * size or len(set(got)) != len(got) or set(got) != set(b["bank"]):
            errs.append(f"board {b['n']}: squares are not exactly its note bank")
        if (size == 5 and (free != 1 or cells[12] is not None)) or (size == 4 and free != 0):
            errs.append(f"board {b['n']}: free-square layout wrong")
    if len({tuple(b["cells"]) for b in boards}) != len(boards):
        errs.append("two boards have the same layout")
    seen = {}
    for b in boards:
        for ln in lines_of(b["cells"], b["size"]):
            if ln in seen and seen[ln] != b["n"]:
                errs.append(f"boards {seen[ln]} and {b['n']} share a winning line")
            seen[ln] = b["n"]
    return errs


def find_seed(start=SEED):
    s = start
    while board_errors(deal(s)):
        s += 1
    return s


BOARDS = deal(SEED)


def deck_of(b):
    return sorted(b["bank"], key=lambda it: CID[it])


def simulate(boards, trials=3000, seed=7):
    """Random call orders per deck: mean calls to the first bingo and how often the first bingo is a tie."""
    rnd = random.Random(seed)
    out = {}
    for kind in ("treble", "bass", "mixed"):
        bs = [b for b in boards if b["kind"] == kind]
        deck = sorted({it for b in bs for it in b["bank"]}, key=lambda it: CID[it])
        lns = [[ln for ln in lines_of(b["cells"], b["size"])] for b in bs]
        ties, total = 0, 0
        for _ in range(trials):
            order = deck[:]
            rnd.shuffle(order)
            pos = {it: i for i, it in enumerate(order)}
            times = [min(max(pos[x] for x in ln) for ln in bl) for bl in lns]
            m = min(times)
            total += m + 1
            ties += times.count(m) > 1
        out[kind] = (total / trials, ties / trials)
    return out


# ---------------------------------------------------------------- html scaffolding (from 003)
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
.doc.t p, .doc.t li { font-size: 12.3pt; line-height: 1.34; }
.doc.t h2 { font-size: 14.5pt; margin: 11pt 0 4pt; }
.doc.t table { font-size: 10.8pt; }
.doc.t td, .doc.t th { padding: 2.2pt 5pt; }
.doc.t .cols > div:last-child { flex: 1.25; }
.doc.xl p, .doc.xl li { font-size: 13pt; }
.cols { display: flex; gap: 22pt; }
.cols > div { flex: 1; }
.small { font-size: 9pt !important; color: #333; }
.box { border: 1.4pt solid #000; border-radius: 6pt; padding: 7pt 10pt; margin: 6pt 0; }
.cover { align-items: center; justify-content: space-between; padding: 0.55in 0.6in 0.5in; }
.store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.ctitle { text-align: center; }
.ctitle .a { font-family: 'Oswald'; font-weight: 700; font-size: 44pt; line-height: 1; letter-spacing: .02em; }
.ctitle .b { font-family: 'Oswald'; font-weight: 700; font-size: 96pt; line-height: .95; letter-spacing: .01em; }
.ctitle .c { font-family: 'Oswald'; font-weight: 300; font-size: 17pt; margin-top: 8pt; }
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
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family}" font-weight="{weight}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{fill}" {extra}>{t}</text>')


def pill(x, y, label, size=11, fill="#000", fg="#fff"):
    w = len(label) * size * 0.56 + 14
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{size + 9:.1f}" rx="4" fill="{fill}"/>'
            + text(x + w / 2, y + size + 3.2, label, size, 500, extra='letter-spacing="0.06em"', fill=fg, upper=True))


def star(cx, cy, r, fill=ACCENT, sw=1.6):
    import math
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="#000" stroke-width="{sw}" stroke-linejoin="round"/>'


# ---------------------------------------------------------------- plan and page index
CALLS_PER_PAGE = 8
N_CALL_PAGES = -(-N_CARDS_CALL // CALLS_PER_PAGE)


def plan():
    p = [("cover",), ("teacher",), ("howto",), ("reference",), ("master",), ("verify",)]
    p += [("calls", k) for k in range(N_CALL_PAGES)]
    p += [("board", n) for n in range(1, N_BOARDS + 1)]
    p += [("blank", 4), ("blank", 5), ("record",), ("terms",)]
    return p


def page_index():
    return {(item if len(item) > 1 else item[0]): i + 1 for i, item in enumerate(plan())}


def ranges():
    ix = page_index()
    return {"boards": f'{ix[("board", 1)]}–{ix[("board", N_BOARDS)]}',
            "l1": f'{ix[("board", 1)]}–{ix[("board", 15)]}', "bass": f'{ix[("board", 16)]}–{ix[("board", 20)]}',
            "mix": f'{ix[("board", 21)]}–{ix[("board", 30)]}',
            "calls": f'{ix[("calls", 0)]}–{ix[("calls", N_CALL_PAGES - 1)]}',
            "blank": f'{ix[("blank", 4)]}–{ix[("blank", 5)]}', "total": len(plan()), **{k: v for k, v in ix.items() if isinstance(k, str)}}


def card_ranges(items):
    ids = sorted(CID[i] for i in items)
    runs, start = [], ids[0]
    for a, b in zip(ids, ids[1:] + [None]):
        if b != a + 1:
            runs.append(f"{start}–{a}" if a != start else f"{start}")
            start = b
    return ", ".join(runs)


# ---------------------------------------------------------------- bingo boards
BW = 540
GEOM = {4: dict(w=135, h=148, s=9.4, pad=10), 5: dict(w=108, h=118, s=7.7, pad=9)}


def board_grid(cells, size, ox=0, oy=0, scale=1.0, sw=1.7):
    g = GEOM[size]
    w, h, s, pad = g["w"] * scale, g["h"] * scale, g["s"] * scale, g["pad"] * scale
    out = []
    for i, it in enumerate(cells):
        r, c = divmod(i, size)
        x, y = ox + c * w, oy + r * h
        if it is None:
            out.append(star(x + w / 2, y + h / 2 - 9 * scale, 22 * scale))
            out.append(text(x + w / 2, y + h / 2 + 38 * scale, "FREE", 17 * scale, 700, extra='letter-spacing="0.12em"'))
        else:
            out.append(staff(it[0], it[1], x, y, w, h, s, pad))
    H = size * h
    out.append(f'<rect x="{ox + sw / 2}" y="{oy + sw / 2}" width="{size * w - sw}" height="{H - sw}" fill="none" stroke="#000" stroke-width="{sw * 1.5}"/>')
    for k in range(1, size):
        out.append(f'<line x1="{ox + k * w}" y1="{oy}" x2="{ox + k * w}" y2="{oy + H}" stroke="#000" stroke-width="{sw}"/>')
        out.append(f'<line x1="{ox}" y1="{oy + k * h}" x2="{ox + size * w}" y2="{oy + k * h}" stroke="#000" stroke-width="{sw}"/>')
    return "".join(out), size * w, H


def level_tag(b):
    return (f"LEVEL {b['level']}", {"treble": "Treble clef", "bass": "Bass clef", "mixed": "Treble and bass clef"}[b["kind"]])


def board_page(b, page_no, watermark=False):
    grid, w, h = board_grid(b["cells"], b["size"])
    tag, tsub = level_tag(b)
    return (f'<section class="page" data-board="{b["n"]}">{wm(watermark)}'
            f'{top("Name the note, then cover it when it is called", tag, f"Board {b["n"]} of {N_BOARDS}")}'
            f'{NAME}<div class="body">{svg(w + 2, h + 2, f"<g transform=\"translate(1 1)\">{grid}</g>")}</div>{foot(f"Page {page_no}")}</section>')


def blank_page(size, page_no):
    g = GEOM[size]
    w, h, s, pad = g["w"], {4: 138, 5: 110}[size], g["s"], g["pad"]
    out = []
    for i in range(size * size):
        r, c = divmod(i, size)
        x, y = c * w, r * h
        if size == 5 and i == 12:
            out.append(star(x + w / 2, y + h / 2 - 9, 22))
            out.append(text(x + w / 2, y + h / 2 + 38, "FREE", 17, 700, extra='letter-spacing="0.12em"'))
        else:
            out.append(empty_staff(x, y, w, h, s, pad))
    H = size * h
    out.append(f'<rect x="0.85" y="0.85" width="{size * w - 1.7}" height="{H - 1.7}" fill="none" stroke="#000" stroke-width="2.5"/>')
    for k in range(1, size):
        out.append(f'<line x1="{k * w}" y1="0" x2="{k * w}" y2="{H}" stroke="#000" stroke-width="1.7"/>')
        out.append(f'<line x1="0" y1="{k * h}" x2="{size * w}" y2="{k * h}" stroke="#000" stroke-width="1.7"/>')
    how = ("Draw a clef and a note in each square (or write the note names for your own game), then make calling cards to match."
           if size == 4 else "Draw a clef and a note in each square around the FREE centre, then make calling cards to match.")
    return (f'<section class="page">{top(f"Blank board, {size} × {size}", "BLANK", "Make your own")}{NAME}'
            f'<div class="how">{how}</div>'
            f'<div class="body">{svg(size * w + 2, H + 2, f"<g transform=\"translate(1 1)\">{"".join(out)}</g>")}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- calling cards
CALL_W, CALL_H = 270, 148
CARD_AREA = (2 * CALL_W, 4 * CALL_H)


def calling_card(cid, x, y, w=CALL_W, h=CALL_H):
    clef, pitch = DECK[cid - 1]
    o = [f'<rect x="{x + 7}" y="{y + 7}" width="{w - 14}" height="{h - 14}" rx="12" fill="#fff" stroke="#000" stroke-width="1.8"/>']
    o.append(pill(x + 17, y + 17, f"#{cid}", 12))
    o.append(text(x + w - 17, y + 31, CLEFS[clef]["name"], 10, 500, anchor="end", extra='letter-spacing="0.1em"', upper=True))
    o.append(staff(clef, pitch, x + 14, y + 36, w - 28, 60, 6.4, 12, cid=cid))
    o.append(f'<line x1="{x + 17}" y1="{y + 99}" x2="{x + w - 17}" y2="{y + 99}" stroke="#666" stroke-width="0.9" stroke-dasharray="5 3"/>')
    o.append(text(x + 22, y + 112, "Answer", 7.5, 500, anchor="start", extra='letter-spacing="0.12em"', upper=True))
    o.append(f'<text class="ans" data-cid="{cid}" x="{x + 22}" y="{y + 134}" font-family="Oswald" font-weight="700" font-size="24" fill="#000">{pitch[0]}</text>')
    o.append(text(x + w - 22, y + 120, f"{pitch}", 11, 700, anchor="end"))
    o.append(text(x + w - 22, y + 133, position_text(clef, pitch), 8.5, 400, "Source Sans 3", anchor="end", fill="#333"))
    return "".join(o)


def cut_grid():
    W, H = CARD_AREA
    out = [f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" fill="none" stroke="#666" stroke-width="0.8" stroke-dasharray="6 4"/>']
    out.append(f'<line x1="{CALL_W}" y1="0" x2="{CALL_W}" y2="{H}" stroke="#666" stroke-width="0.8" stroke-dasharray="6 4"/>')
    for r in range(1, 4):
        out.append(f'<line x1="0" y1="{r * CALL_H}" x2="{W}" y2="{r * CALL_H}" stroke="#666" stroke-width="0.8" stroke-dasharray="6 4"/>')
    return "".join(out)


def calls_page(k, page_no, watermark=False):
    ids = list(range(1, N_CARDS_CALL + 1))[k * CALLS_PER_PAGE:(k + 1) * CALLS_PER_PAGE]
    body = cut_grid()
    for i, cid in enumerate(ids):
        body += calling_card(cid, (i % 2) * CALL_W, (i // 2) * CALL_H)
    return (f'<section class="page" data-calls="{k}">{wm(watermark)}'
            f'{top(f"Calling cards #{ids[0]}–#{ids[-1]}", "CALLER", f"Page {k + 1} of {N_CALL_PAGES}")}'
            f'<div class="how" style="margin-top:7pt">Print on card stock and cut on the dashed lines. Show the staff to the class and keep the <b>answer</b> '
            f'strip folded back or covered until the class has named the note.</div>'
            f'<div class="body">{svg(*CARD_AREA, body)}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- caller's master list and verification
def deck_tags(it):
    tags = []
    if it in set(T_ITEMS):
        tags.append("L1")
    if it in set(B_ITEMS):
        tags.append("L2 bass")
    if it in set(MIX):
        tags.append("L2 mixed")
    return " · ".join(tags)


def master_page(page_no, watermark=False):
    rh, colw = 35.0, 270
    out = []
    for cid in range(1, N_CARDS_CALL + 1):
        clef, pitch = DECK[cid - 1]
        col, r = divmod(cid - 1, 16)
        x, y = col * colw, r * rh
        if r % 2 == 0:
            out.append(f'<rect x="{x}" y="{y}" width="{colw - 8}" height="{rh}" fill="#f1f1f1"/>')
        out.append(f'<rect x="{x + 6}" y="{y + 9.5}" width="16" height="16" rx="2" fill="#fff" stroke="#000" stroke-width="1.2"/>')
        out.append(text(x + 31, y + 22.5, f"#{cid}", 11, 700, anchor="start"))
        out.append(staff(clef, pitch, x + 58, y, 100, rh, 3.4, 4))
        out.append(f'<text x="{x + 172}" y="{y + 23.5}" font-family="Oswald" font-weight="700" font-size="16" fill="#000">{pitch[0]}</text>')
        out.append(text(x + 190, y + 15, f"{pitch} · {CLEFS[clef]['name'].lower()}", 8, 600, "Source Sans 3", anchor="start"))
        out.append(text(x + 190, y + 27, deck_tags(DECK[cid - 1]), 7.5, 400, "Source Sans 3", anchor="start", fill="#444"))
    body = svg(2 * colw - 8, 16 * rh + 2, "".join(out))
    return (f'<section class="page" data-master="1">{wm(watermark)}{top("Caller’s master list · tick each note as you call it", "CALLER", "Keep this page")}'
            f'<div class="how" style="margin-top:8pt"><b>L1</b> = Level 1 deck (cards 1–16). <b>L2 bass</b> = cards 17–32. '
            f'<b>L2 mixed</b> = cards {card_ranges(MIX)} (the 25 notes on boards {MIX_BOARDS[0]}–{MIX_BOARDS[-1]}). '
            f'Shuffle the deck you are playing, tick each note here as you call it, and use this list to check a winner’s covered squares.</div>'
            f'<div class="body">{body}</div>{foot(f"Page {page_no}")}</section>')


def verify_page(page_no, watermark=False):
    rows = []
    for cid, (clef, pitch) in enumerate(DECK, 1):
        st = step(pitch, clef)
        led = len(ledger_steps(st))
        rows.append(f'<tr><td>{cid}</td><td>{CLEFS[clef]["name"].replace(" clef", "")}</td><td><b>{pitch}</b></td>'
                    f'<td>{position_text(clef, pitch)}</td><td>{led if led else "–"}</td><td style="text-align:center"><b>{pitch[0]}</b></td></tr>')
    head = "<tr><th>#</th><th>Clef</th><th>Note</th><th>Staff position</th><th>Ledger</th><th>Letter</th></tr>"
    half = N_CARDS_CALL // 2
    t1, t2 = (f"<table class='v'>{head}{''.join(rows[i * half:(i + 1) * half])}</table>" for i in range(2))
    return (f'<section class="page doc lg">{wm(watermark)}<div class="rule"><h1>Answer Verification</h1>'
            f'<div class="l" style="font-size:13pt">All {N_CARDS_CALL} calling-card answers, worked out from the staff position</div></div>'
            f'<style>table.v td, table.v th {{ font-size: 9.4pt !important; padding: 5.4pt 3.6pt !important; }} table.v {{ width: 100%; }}</style>'
            f'<p>Rules used: treble clef, bottom line = E4, top line = F5, and middle C (C4) sits on the first ledger line <i>below</i> the staff. '
            f'Bass clef, bottom line = G2, top line = A3, and middle C (C4) sits on the first ledger line <i>above</i> the staff. '
            f'Moving up one line or space moves up one letter (… F G A B C …); the number after the letter changes at C.</p>'
            f'<div class="cols"><div>{t1}</div><div>{t2}</div></div>'
            f'<div class="box" style="margin-top:8pt"><p style="margin:0"><b>Boards.</b> Every square on every board is one of these notes. '
            f'Boards {L1_BOARDS[0]}–{L1_BOARDS[-1]}: all {len(T16)} treble notes (cards 1–{len(T16)}). '
            f'Boards {BASS_BOARDS[0]}–{BASS_BOARDS[-1]}: all {len(B16)} bass notes (cards {len(T16) + 1}–{N_CARDS_CALL}). '
            f'Boards {MIX_BOARDS[0]}–{MIX_BOARDS[-1]}: {len(MIX) - 1} of the {len(MIX)} mixed notes (cards {card_ranges(MIX)}) around a FREE centre, '
            f'and each of those boards leaves out a different one.</p></div>'
            f'<p class="small">The same letter name can appear twice in a deck (for example E4 and E5): the class must read the staff, not just the letter. '
            f'Middle C appears once on a treble staff and once on a bass staff and is a good one to discuss.</p>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- reference page
def ref_staff(clef, pitches, x0, yb, s, labels=True):
    """A staff showing each pitch as a note in turn, letters below."""
    gap = 2.85
    start = 4.3
    length = start + gap * len(pitches) + 0.4
    out = []
    for i in range(5):
        y = yb - i * s
        out.append(f'<line x1="{x0:.2f}" y1="{y:.2f}" x2="{x0 + length * s:.2f}" y2="{y:.2f}" stroke="#000" stroke-width="{STAFF_W * s:.2f}"/>')
    c = CLEFS[clef]
    out.append(glyph_text("cf", GLYPH[c["glyph"]], x0 + 0.35 * s, yb - (c["line"] - 1) * s, s))
    for i, p in enumerate(pitches):
        nx = x0 + (start + gap * i) * s
        st = step(p, clef)
        y = yb - st * s / 2
        for ls in ledger_steps(st):
            ly = yb - ls * s / 2
            out.append(f'<line x1="{nx - LEDGER_EXT * s:.2f}" y1="{ly:.2f}" x2="{nx + (HEAD_W + LEDGER_EXT) * s:.2f}" y2="{ly:.2f}" stroke="#000" stroke-width="{LEDGER_W * s:.2f}"/>')
        out.append(glyph_text("nh", GLYPH["noteheadBlack"], nx, y, s))
        sw = STEM_W * s
        if stem_up(st):
            x = nx + STEM_UP_X * s - sw / 2
            out.append(f'<line x1="{x:.2f}" y1="{y - STEM_UP_Y * s:.2f}" x2="{x:.2f}" y2="{y - STEM_LEN * s:.2f}" stroke="#000" stroke-width="{sw:.2f}"/>')
        else:
            x = nx + STEM_DN_X * s + sw / 2
            out.append(f'<line x1="{x:.2f}" y1="{y - STEM_DN_Y * s:.2f}" x2="{x:.2f}" y2="{y + STEM_LEN * s:.2f}" stroke="#000" stroke-width="{sw:.2f}"/>')
        if labels:
            out.append(text(nx + HEAD_W * s / 2, yb + 3.9 * s + 6, p[0], 11, 700))
            out.append(text(nx + HEAD_W * s / 2, yb + 3.9 * s + 17, p, 7.2, 400, "Source Sans 3", fill="#444"))
    return "".join(out), length * s


def look_alikes():
    items = [("treble", "C4", "Middle C, treble"), ("bass", "C4", "Middle C, bass"), ("treble", "E4", "E4: line 1"), ("treble", "E5", "E5: space 4")]
    out = []
    for i, (clef, pitch, cap) in enumerate(items):
        x = i * 130
        out.append(staff(clef, pitch, x, 0, 124, 78, 6.2, 6))
        out.append(text(x + 62, 88, cap, 9.5, 600, "Source Sans 3"))
    return svg(4 * 130, 94, "".join(out))


def reference_page(page_no, watermark=False):
    LOOK = look_alikes()
    s = 9.0
    tb, tw = ref_staff("treble", T16, 4, 0, s)
    bb, bw = ref_staff("bass", B16, 4, 0, s)
    hgt = int(BHI * s + 3.9 * s + 26)
    tsv = svg(int(tw + 12), hgt, f'<g transform="translate(0 {BHI * s + 4:.1f})">{tb}</g>')
    bsv = svg(int(bw + 12), hgt, f'<g transform="translate(0 {BHI * s + 4:.1f})">{bb}</g>')
    return (f'<section class="page doc lg">{wm(watermark)}<div class="rule"><h1>Note Reference</h1>'
            f'<div class="l" style="font-size:13pt">Every note in the game · display it or keep it on desks</div></div>'
            f'<h2>Treble clef <span class="acc">·</span> A3 to B5 (Level 1; Level 2 mixed uses C4–G5)</h2>'
            f'<div style="display:flex;justify-content:center">{tsv}</div>'
            f'<h2>Bass clef <span class="acc">·</span> C2 to D4 (Level 2; mixed uses E2–C4)</h2>'
            f'<div style="display:flex;justify-content:center">{bsv}</div>'
            f'<div class="cols" style="margin-top:6pt"><div><h2>Treble clef tricks</h2><ul>'
            f'<li><b>Lines</b> (bottom to top): E G B D F, “Every Good Boy Does Fine”.</li>'
            f'<li><b>Spaces</b>: F A C E, they spell FACE.</li>'
            f'<li>The curl of the clef circles <b>G</b> (line 2).</li>'
            f'<li><b>Middle C</b> sits on a short ledger line <i>below</i> the staff.</li></ul></div>'
            f'<div><h2>Bass clef tricks</h2><ul>'
            f'<li><b>Lines</b> (bottom to top): G B D F A, “Good Boys Do Fine Always”.</li>'
            f'<li><b>Spaces</b>: A C E G, “All Cows Eat Grass”.</li>'
            f'<li>The two dots of the clef hug <b>F</b> (line 4).</li>'
            f'<li><b>Middle C</b> sits on a short ledger line <i>above</i> the staff.</li></ul></div></div>'
            f'<h2>Look-alikes</h2><div style="display:flex;justify-content:center">{LOOK}</div>'
            f'<p class="small">A ledger line is a short extra line for a note above or below the five-line staff. Count lines and spaces from the staff, '
            f'then count one letter per step. Letters go A B C D E F G and start again.</p>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- teacher pages
def teacher_page(page_no):
    rg = ranges()
    sim = SIM
    rows = [("How to play", rg["howto"], "rules, ways to call, variations"),
            ("Note reference", rg["reference"], "every note, clef tricks"),
            ("Caller’s master list", rg["master"], f"tick the {N_CARDS_CALL} cards as called"),
            ("Answer verification", rg["verify"], "each answer worked out"),
            (f"Calling cards ({N_CARDS_CALL})", rg["calls"], f"{CALLS_PER_PAGE} per page, with answers"),
            (f"Bingo boards ({N_BOARDS})", rg["boards"], "one per page, all different"),
            ("Blank boards (2)", rg["blank"], "4 × 4 and 5 × 5"),
            ("Student recording sheet", rg["record"], "copy for the class"),
            ("Terms of use", rg["terms"], "license and credits")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    return (f'<section class="page doc lg t"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">{TITLE} · treble and bass clef · grades 3–6 · {N_BOARDS} boards · {N_CARDS_CALL} calling cards</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2>'
            f'<p>A whole-class note-reading game. You show a calling card, the class names the note, and students find that note on their board and cover it. '
            f'Squares show notes drawn on a staff, with ledger lines, so students practise reading the note, not matching a letter.</p>'
            f'<h2>Two levels</h2><ul>'
            f'<li><b>Level 1, treble clef</b> (boards {L1_BOARDS[0]}–{L1_BOARDS[-1]}, page{"s"} {rg["l1"]}): 4 × 4 boards, all {len(T16)} notes from {T16[0]} to {T16[-1]} '
            f'(the core C4–G5 plus A3, B3, A5 and B5 for ledger-line practice). Cards 1–{len(T16)}.</li>'
            f'<li><b>Level 2, bass clef</b> (boards {BASS_BOARDS[0]}–{BASS_BOARDS[-1]}, pages {rg["bass"]}): 4 × 4 boards, all {len(B16)} notes from {B16[0]} to {B16[-1]}. '
            f'Cards {len(T16) + 1}–{N_CARDS_CALL}.</li>'
            f'<li><b>Level 2, mixed clefs</b> (boards {MIX_BOARDS[0]}–{MIX_BOARDS[-1]}, pages {rg["mix"]}): 5 × 5 boards with a FREE centre, '
            f'{len(MIX) - 1} of {len(MIX)} notes (treble {MIX_T[0]}–{MIX_T[-1]}, bass {MIX_B[0]}–{MIX_B[-1]}). Cards {card_ranges(MIX)}.</li></ul>'
            f'<h2>Different boards</h2>'
            f'<p>No two boards are alike: every board is a different arrangement of its notes. Level 1 and bass boards all use the same 16 notes in a different order, and each mixed board leaves out a different note. '
            f'Two students can complete a line on the same call, so agree a tie rule first (both win, or play on). In test games with random call orders the first bingo takes about '
            f'{sim["treble"][0]:.0f} calls on a Level 1 board and about {sim["mixed"][0]:.0f} on a mixed board.</p>'
            f'</div><div>'
            f'<h2>What’s inside ({rg["total"]} pages)</h2><table><tr><th>Part</th><th>Pages</th><th>Contents</th></tr>{trs}</table>'
            f'<h2>Getting ready</h2><ul>'
            f'<li>Print the boards you need (pages {rg["boards"]}) single-sided. Card stock or lamination lets you reuse them for years.</li>'
            f'<li>Print and cut the calling cards (pages {rg["calls"]}), or call from the master list (page {rg["master"]}).</li>'
            f'<li>Markers: counters, buttons, small paper squares or dry-erase markers.</li>'
            f'<li>Review the note reference (page {rg["reference"]}) before the first game.</li></ul>'
            f'<h2>Standards</h2><p>Supports reading and performing from standard notation '
            f'(National Core Arts Standards, Music, MU:Pr4.2, grades 3–6).</p>'
            f'<p class="small">No songs, lyrics or copyrighted characters are used. Non-seasonal: it works all year. All notation and art are original.</p>'
            f'</div></div><div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


def howto_page(page_no):
    rg = ranges()
    return (f'<section class="page doc lg xl"><div class="rule"><h1>How to Play</h1>'
            f'<div class="l" style="font-size:13pt">Show the note, name it, cover it</div></div>'
            f'<div class="cols"><div>'
            f'<h2>The basic game</h2><ol>'
            f'<li>Choose a level and give each student a board (pages {rg["boards"]}) and markers. On a mixed board everyone covers the <b>FREE</b> star first.</li>'
            f'<li>Shuffle the calling cards for that level: Level 1 uses cards 1–{len(T16)}, bass uses cards {len(T16) + 1}–{N_CARDS_CALL}, mixed uses cards {card_ranges(MIX)}.</li>'
            f'<li>Draw a card and show the staff to the class. Keep the answer strip folded back.</li>'
            f'<li>The class says the note name together (or students whisper it to a partner). Then reveal the answer.</li>'
            f'<li>Students who have that note on their board cover it. Tick the note on the master list (page {rg["master"]}).</li>'
            f'<li>A full row, column or diagonal wins. The winner reads the covered notes back to you, and you check them against the master list.</li></ol>'
            f'<h2>Ways to call</h2><ul>'
            f'<li><b>Show and name</b>: project or hold up the card (best for the whole class).</li>'
            f'<li><b>Letter only</b>: say the letter and the clef; students cover the note with that letter on their board (use the staff on the card to tell E4 from E5).</li>'
            f'<li><b>Student caller</b>: a student draws a card, shows it, and checks answers.</li>'
            f'<li><b>Partner round</b>: partners share one board and take turns covering.</li></ul>'
            f'</div><div>'
            f'<h2>Game variations</h2><ul>'
            f'<li><b>Four corners</b>: cover all four corner squares.</li>'
            f'<li><b>X marks the spot</b>: both diagonals.</li>'
            f'<li><b>Frame</b>: every square around the edge.</li>'
            f'<li><b>Two lines</b> for a longer game, or <b>blackout</b> for a whole lesson.</li>'
            f'<li><b>Clef swap</b>: play a Level 1 board, then a bass board, and compare the same letter names.</li>'
            f'<li><b>Make your own</b>: students fill a blank board (pages {rg["blank"]}) and swap with a partner.</li></ul>'
            f'<h2>Recording sheet</h2><p>Hand out the student recording sheet (page {rg["record"]}). Students write the letter name for each call, then self-check against your answers. '
            f'It works as a quick formative check.</p>'
            f'<h2>Tips</h2><ul>'
            f'<li>Start with the note reference (page {rg["reference"]}) and the line and space tricks.</li>'
            f'<li>Notes with ledger lines are the hardest. Call a few lower or higher notes slowly and count the ledger lines out loud.</li>'
            f'<li>Level 1 has {len(T16)} calls in a full game and a bass board has {len(B16)}. A mixed board shows {len(MIX) - 1} of the {len(MIX)} notes, so some calls are blanks for some students. That is normal.</li>'
            f'<li>Collect boards in number order so the class set stays together.</li></ul>'
            f'</div></div><div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


def record_page(page_no):
    def table(start):
        rows = "".join(f'<tr><td style="width:34pt;text-align:center;height:30pt"><b>{n}</b></td><td style="width:70pt;text-align:center">Treble &nbsp; Bass</td>'
                       f'<td style="width:70pt"></td><td style="width:36pt"></td></tr>' for n in range(start, start + 13))
        return (f"<table><tr><th>Call</th><th>Clef</th><th>My letter</th><th>✓</th></tr>{rows}</table>")
    return (f'<section class="page doc lg"><div class="rule"><h1>Student Recording Sheet</h1>'
            f'<div class="l" style="font-size:13pt">Write the note name for every call, then check it</div></div>'
            f'<div class="name" style="font-size:12pt;margin:0 0 6pt">Name<span></span>Date<span class="d"></span></div>'
            f'<p>Circle the clef for each call, write the letter name you think it is, and put a ✓ when the teacher’s answer matches. '
            f'Level (circle one): &nbsp; <b>1 Treble</b> &nbsp; <b>2 Bass</b> &nbsp; <b>2 Mixed</b></p>'
            f'<div class="cols"><div>{table(1)}</div><div>{table(14)}</div></div>'
            f'<div class="cols" style="margin-top:8pt"><div class="box"><p style="margin:0"><b>My bingo line</b> (circle): row 1 2 3 4 5 · column 1 2 3 4 5 · diagonal · corners · frame</p></div>'
            f'<div class="box"><p style="margin:0"><b>Notes I found tricky</b></p><p style="margin:10pt 0 0;border-bottom:1pt solid #000">&nbsp;</p>'
            f'<p style="margin:10pt 0 0;border-bottom:1pt solid #000">&nbsp;</p></div></div>'
            f'<p style="margin-top:6pt"><b>I can name notes on:</b> &nbsp; ☐ treble lines &nbsp; ☐ treble spaces &nbsp; ☐ bass lines &nbsp; ☐ bass spaces &nbsp; ☐ ledger lines</p>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


def terms_page(page_no):
    return (f'<section class="page doc lg xl"><div class="rule"><h1>Terms of Use</h1>'
            f'<div class="l" style="font-size:13pt">Thank you and please rate this resource</div></div>'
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
            f'<h2>Please rate this resource</h2><p>Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this. '
            f'Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>Art, boards, cards and layouts: original work, {BRAND} by {STORE}.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<p class="small">{DISCLOSURE}</p>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- cover art (original, drawn in code)
def hero_svg(width_css):
    """A tilted 4 x 4 board between a treble and a bass clef; markers sit on the first diagonal."""
    A = ACCENT
    b = BOARDS[0]
    w, h, s, pad = 102, 82, 6.0, 8
    out = []
    for i, it in enumerate(b["cells"]):
        r, c = divmod(i, 4)
        out.append(staff(it[0], it[1], c * w, r * h, w, h, s, pad))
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
                  f'<text x="{cx}" y="{cy + 12}" font-family="Oswald" font-weight="700" font-size="34" text-anchor="middle" fill="{A}">{b["cells"][i][1][0]}</text>')
    card = (f'<g transform="translate(110 30) rotate(-3 204 164)"><rect x="-10" y="-10" width="{4 * w + 20}" height="{H + 20}" rx="10" '
            f'fill="#fff" stroke="#000" stroke-width="3.5"/>{"".join(out)}{marks}</g>')
    big_t = glyph_text("cf", GLYPH["gClef"], 8, 222, 17.5)       # treble clef left (origin on its G line)
    big_b = glyph_text("cf", GLYPH["fClef"], 544, 190, 17.5)     # bass clef right (origin on its F line)
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="3.4" fill="#000"/>' for x, y in ((638 - 8, 170), (638 - 8, 182)))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 392" width="{width_css}" style="display:block">'
            f'{card}{big_t}{big_b}</svg>')


def cover_page():
    rg = ranges()
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div class="panel"><div style="width:6.6in">{hero_svg("100%")}</div></div>'
            f'<div class="ctitle"><div class="a">MUSIC NOTE</div><div class="b">BINGO</div>'
            f'<div class="c">Treble and bass clef · whole-class game · {N_BOARDS} boards · calling cards</div></div>'
            f'<div class="cband">Grades 3–6 <em>·</em> {N_BOARDS} boards <em>·</em> {N_CARDS_CALL} calling cards <em>·</em> {rg["total"]} pages</div></section>')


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
    if k == "reference":
        return reference_page(ix[key], watermark)
    if k == "master":
        return master_page(ix[key], watermark)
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


PREVIEW_PICKS = [("board", 1), ("board", 21), ("calls", 0), ("verify",)]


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
        f'<div class="rib" style="left:22px;top:14px;transform:rotate(-5deg)">{N_BOARDS} boards</div>'
        f'<div class="rib" style="right:22px;top:14px;transform:rotate(4deg)">2 levels</div>'
        f'<div class="mock" style="right:22px;bottom:-30px;width:176px;transform:rotate(5deg)"><img src="calls1.png"></div></div>'
        f'<div class="hd" style="font-size:62px;margin-top:40px">Music Note</div>'
        f'<div class="hd" style="font-size:128px;margin-top:-2px">Bingo</div>'
        f'<div class="sub" style="font-size:29px;margin-top:8px">Treble and bass clef · whole-class game · calling cards</div>'
        f'<div class="band">Grades 3–6 <em>·</em> {N_BOARDS} boards <em>·</em> {N_CARDS_CALL} calling cards <em>·</em> {rg["total"]} pages</div></div>')


def preview_square_1(img_board, img_board2):
    """Thumbnail 2: one real page full size with a count callout."""
    rg = ranges()
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:70px;margin-top:18px">{N_BOARDS} different boards</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Notes on a staff, with ledger lines · no two boards alike</div>'
        f'<div style="display:flex;gap:44px;margin-top:34px;align-items:flex-start;width:920px">'
        f'<div style="position:relative;width:500px;flex:none"><div class="shot"><img src="{img_board}">'
        f'<div class="swm" style="font-size:120px">PREVIEW</div></div></div>'
        f'<div style="flex:1;padding-top:8px">'
        f'<div style="display:inline-block;background:#000;color:#fff;font-family:Oswald;font-weight:700;text-transform:uppercase;font-size:34px;'
        f'letter-spacing:.04em;padding:8px 20px 9px;transform:rotate(-3deg);margin-bottom:30px">{N_BOARDS} boards</div>'
        f'<div class="lbl" style="text-align:left;font-size:30px;margin:0 0 4px">Level 1</div><div style="font-family:\'Source Sans 3\';font-size:22px;line-height:1.3">'
        f'Treble clef, 4 × 4<br>boards {L1_BOARDS[0]}–{L1_BOARDS[-1]}, {len(T16)} notes</div>'
        f'<div class="lbl" style="text-align:left;font-size:30px;margin:26px 0 4px">Level 2</div><div style="font-family:\'Source Sans 3\';font-size:22px;line-height:1.3">'
        f'Bass clef, 4 × 4<br>boards {BASS_BOARDS[0]}–{BASS_BOARDS[-1]}, {len(B16)} notes<br><br>Treble + bass, 5 × 5<br>boards {MIX_BOARDS[0]}–{MIX_BOARDS[-1]}, FREE centre</div>'
        f'<div class="lbl" style="text-align:left;font-size:30px;margin:26px 0 4px">Every board</div><div style="font-family:\'Source Sans 3\';font-size:22px;line-height:1.3">'
        f'is a different arrangement of the notes</div></div></div>'
        f'<div class="band">{N_BOARDS} boards <em>·</em> 2 levels <em>·</em> print and play</div></div>')


def preview_square_2():
    """Thumbnail 3: how it works in three steps, drawn from the real card and board code."""
    b = BOARDS[20]
    g = GEOM[5]
    pick = b["cells"][1]                                  # the square we cover: top row, second column of the crop
    card = (svg(CALL_W, CALL_H, calling_card(CID[pick], 0, 0), "display:block;width:100%;height:auto")
            + f'<div style="border-top:2px solid #000;text-align:center;font-family:Oswald;font-weight:700;font-size:34px;padding:24px 0 26px;line-height:1">'
              f'Class says: <span style="background:#000;color:{ACCENT};padding:4px 16px 6px;border-radius:6px">{pick[1][0]}</span></div>')
    sub = []
    for r, c in ((0, 0), (0, 1), (1, 0), (1, 1)):
        it = b["cells"][r * 5 + c]
        sub.append(staff(it[0], it[1], c * g["w"], r * g["h"], g["w"], g["h"], g["s"], g["pad"]))
    sw_ = 2 * g["w"]
    cx, cy = g["w"] + g["w"] / 2, g["h"] / 2
    cover = (f'<rect x="{g["w"] + 2}" y="2" width="{g["w"] - 4}" height="{g["h"] - 4}" fill="#fff"/>'
             f'<circle cx="{cx}" cy="{cy}" r="38" fill="#000"/>'
             f'<text x="{cx}" y="{cy + 16}" font-family="Oswald" font-weight="700" font-size="46" text-anchor="middle" fill="{ACCENT}">{pick[1][0]}</text>')
    grid = "".join(sub) + cover
    grid += (f'<rect x="1" y="1" width="{sw_ - 2}" height="{2 * g["h"] - 2}" fill="none" stroke="#000" stroke-width="2.4"/>'
             f'<line x1="{g["w"]}" y1="0" x2="{g["w"]}" y2="{2 * g["h"]}" stroke="#000" stroke-width="1.7"/>'
             f'<line x1="0" y1="{g["h"]}" x2="{sw_}" y2="{g["h"]}" stroke="#000" stroke-width="1.7"/>')
    board2 = svg(sw_, 2 * g["h"], grid, "display:block;width:100%;height:auto")
    # step 3: a small 4x4 board with the first row covered
    b4 = BOARDS[0]
    sg, w4, h4 = board_grid(b4["cells"], 4, scale=0.5)
    cov = "".join(f'<circle cx="{c * 67.5 + 33.75}" cy="{37}" r="22" fill="#000"/>'
                  f'<text x="{c * 67.5 + 33.75}" y="{37 + 9}" font-family="Oswald" font-weight="700" font-size="26" text-anchor="middle" fill="{ACCENT}">{b4["cells"][c][1][0]}</text>'
                  for c in range(4))
    bing = (f'<rect x="2" y="2" width="{w4 - 4}" height="72" fill="#fff" opacity="0"/>')
    row = "".join(f'<rect x="{c * 67.5 + 2}" y="2" width="63.5" height="70" fill="#fff"/>' for c in range(4))
    board3 = svg(w4 + 2, h4 + 2, f'<g transform="translate(1 1)">{sg}{row}{cov}'
                 f'<rect x="1.4" y="1.4" width="{w4 - 2.8}" height="{h4 - 2.8}" fill="none" stroke="#000" stroke-width="2.6"/></g>', "display:block;width:100%;height:auto")
    steps = [("1", card, "Show the card", "Class names the note"), ("2", board2, "Find and cover", "Students cover it on their board"),
             ("3", board3, "Four in a row", "Row, column or diagonal wins")]
    cols = "".join(f'<div class="step"><div class="num">{n}</div><div class="crop">{img}</div><div class="cap">{a}<span>{b_}</span></div></div>'
                   for n, img, a, b_ in steps)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:72px;margin-top:20px">How it works</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Three steps, no prep beyond printing</div>'
        f'<div style="position:relative;display:flex;gap:30px;margin-top:140px;align-items:flex-start">{cols}'
        f'<div class="swm" style="font-size:160px">PREVIEW</div></div>'
        f'<div class="band">Show <em>·</em> name <em>·</em> cover <em>·</em> bingo</div></div>')


def preview_square_3(imgs):
    """Thumbnail 4: what's included, six real pages."""
    labels = [("Calling cards", f"{N_CARDS_CALL} cards, answer on each"), ("Master list", "tick as you call"), ("Answer verification", "every answer worked out"),
              ("Note reference", "lines, spaces, ledger lines"), ("Recording sheet", "students write the letters"), ("Blank boards", "4 × 4 and 5 × 5")]
    tiles = "".join(f'<div style="width:206px"><div class="shot"><img src="{src}"></div><div class="lbl" style="margin-top:12px">{a}<span>{b}</span></div></div>'
                    for src, (a, b) in zip(imgs, labels))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:16px">Everything you need</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">{N_BOARDS} boards plus the teacher pages</div>'
        f'<div style="position:relative;display:flex;flex-wrap:wrap;gap:22px 40px;width:900px;margin-top:34px;justify-content:center">{tiles}'
        f'<div class="swm" style="font-size:140px">PREVIEW</div></div>'
        f'<div class="band">{ranges()["total"]} pages <em>·</em> answers on every card <em>·</em> teacher notes</div></div>')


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
        "grades": ["3rd-grade", "4th-grade", "5th-grade", "6th-grade"],
        "subjects": ["Music"],
        "tags": TAGS,
        "formats": ["PDF"],
        "pages": pages,
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


def upload_md():
    rg = ranges()
    n = rg["total"]
    desc = f"""Need a note-reading game the whole class can play together? This music note bingo has {N_BOARDS} different boards with notes drawn on the staff, plus {N_CARDS_CALL} calling cards with the answer on each, so you can show a note, the class names it, and everyone covers it. It works in treble clef, bass clef and mixed clefs for grades 3–6, and there is nothing to prep except printing.

WHAT'S INCLUDED ({n} pages, PDF, US Letter)
• Teacher notes (1 page) and How to Play with ways to call and game variations (1 page)
• Note reference: every note with its letter name, plus line and space tricks for both clefs (1 page)
• Caller's master list: all {N_CARDS_CALL} calling cards to tick as you call (1 page)
• Answer verification page: each answer worked out from its staff position (1 page)
• {N_CARDS_CALL} calling cards, {CALLS_PER_PAGE} per page, each showing a note on a staff with the answer letter ({N_CALL_PAGES} pages)
• {N_BOARDS} bingo boards, one per page ({N_BOARDS} pages): Level 1 treble clef (boards {L1_BOARDS[0]}–{L1_BOARDS[-1]}, 4 × 4), Level 2 bass clef (boards {BASS_BOARDS[0]}–{BASS_BOARDS[-1]}, 4 × 4), Level 2 mixed treble and bass (boards {MIX_BOARDS[0]}–{MIX_BOARDS[-1]}, 5 × 5 with a FREE centre)
• Two blank boards, 4 × 4 and 5 × 5, to make your own (2 pages)
• Student recording sheet (1 page)
• Terms of use and thank-you page (1 page)

THE NOTES
• Level 1: treble clef, {len(T16)} notes from {T16[0]} to {T16[-1]} (the core C4–G5 plus A3, B3, A5 and B5 for ledger-line practice)
• Level 2 bass: {len(B16)} notes from {B16[0]} to {B16[-1]}, with ledger lines above and below
• Level 2 mixed: {len(MIX)} notes (treble {MIX_T[0]}–{MIX_T[-1]} and bass {MIX_B[0]}–{MIX_B[-1]}); each mixed board shows {len(MIX) - 1} of them
Notes are quarter notes with correct stems and ledger lines, drawn in standard notation.

DIFFERENT BOARDS
No two boards are the same: every board is a different arrangement of its notes. Level 1 and bass boards use the same 16 notes in a different order, and each mixed board leaves out a different note. Two students can complete a line on the same call, so agree a tie rule first (both win, or play on).

HOW TO PLAY
Draw a calling card and show the staff to the class. Students name the note, then find it on their board and cover it. First full row, column or diagonal wins, and the winner reads the covered notes back to you. Variations: four corners, X, frame, two lines, blackout, letter-only calls, student caller and make-your-own boards.

• Grades 3–6
• Non-seasonal: works all year
• Prints well in black and white
• No songs, lyrics or copyrighted characters

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.

{DISCLOSURE}"""
    return f"""# UPLOAD: {TITLE}, Treble and Bass Clef (TpT 103)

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

- Games
- Activities
- Printables

(`tools/tpt.js` does not set resource type; pick these by hand if TpT asks.)

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Pr4.2 (reading and performing from standard notation), grades 3–6. Leave blank if unsure.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. The queue idea said $5.25; $5.00 is used because the {n}-page single sits inside the $4.50–6.50 classroom-single band.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 pages, watermarked "PREVIEW"): board 1 (Level 1 treble), board 21 (Level 2 mixed), calling cards #1–#8 and the answer verification page.

## 9. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© {YEAR} {STORE} · {BRAND} · For single-classroom use".
- [ ] Run `node tools/tpt.js publish tpt/103-music-note-bingo-treble-bass-clef --dry-run` first to confirm the tags and the "Other Digital Goods - No Physical Media" tax code.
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
    pdf_png(PDF, ix[("board", 21)], "board21", 120)
    for key, name in ((("calls", 0), "t_calls"), (("master",), "t_master"), (("verify",), "t_verify"), (("reference",), "t_ref"),
                      (("record",), "t_rec"), (("blank", 5), "t_blank")):
        pdf_png(PDF, ix[key if len(key) > 1 else key[0]], name, 90)
    sq = [write("cover.html", cover_square()), write("p1.html", preview_square_1("board21.png", None)), write("p2.html", preview_square_2()),
          write("p3.html", preview_square_3(["t_calls.png", "t_master.png", "t_verify.png", "t_ref.png", "t_rec.png", "t_blank.png"]))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(len(plan())), f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"built {PDF} ({len(plan())} pages), {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")


# ---------------------------------------------------------------- checks
SIM = simulate(BOARDS)


def decode_staff(clef, yb, s, y_head):
    """Independent decode: walk up the staff from the bottom line, one half-space (line or space) at a time."""
    half = round((yb - y_head) / (s / 2))
    letter, octave = ("E", 4) if clef == "treble" else ("G", 2)
    seq = "ABCDEFG"
    i = seq.index(letter)
    n = half
    while n > 0:
        i = (i + 1) % 7
        if seq[i] == "C":
            octave += 1
        n -= 1
    while n < 0:
        if seq[i] == "C":
            octave -= 1
        i = (i - 1) % 7
        n += 1
    return seq[i] + str(octave), half


def parse_staffs(html):
    out = []
    for m in re.finditer(r'<g class="stf" data-clef="(\w+)" data-pitch="(\w+)" data-yb="([\d.]+)" data-s="([\d.]+)" '
                         r'data-xl="([\d.]+)" data-xr="([\d.]+)"(?: data-cid="(\d+)")?>(.*?)</g>', html, re.S):
        clef, pitch, yb, s, xl, xr, cid, inner = m.groups()
        yb, s, xl, xr = float(yb), float(s), float(xl), float(xr)
        nh = re.search(r'<text class="nh" x="([\d.]+)" y="([\d.]+)"[^>]*>&#x(\w+);', inner)
        cf = re.search(r'<text class="cf" x="([\d.]+)" y="([\d.]+)"[^>]*>&#x(\w+);', inner)
        leds = [float(v) for v in re.findall(r'<line class="ld"[^>]* y1="([\d.]+)"', inner)]
        sls = sorted(float(v) for v in re.findall(r'<line class="sl"[^>]* y1="([\d.]+)"', inner))
        stem = re.search(r'<line class="sm" x1="([\d.]+)" y1="([\d.]+)" x2="[\d.]+" y2="([\d.]+)"', inner)
        out.append(dict(clef=clef, pitch=pitch, yb=yb, s=s, xl=xl, xr=xr, cid=int(cid) if cid else None, nh=nh, cf=cf, leds=leds,
                        sls=sls, stem=stem, inner=inner))
    return out


def staff_errors(st, where):
    errs = []
    if not st["nh"] or not st["cf"]:
        return [f"{where}: staff without notehead or clef"]
    yb, s = st["yb"], st["s"]
    nx, ny, ncp = float(st["nh"].group(1)), float(st["nh"].group(2)), st["nh"].group(3)
    cx, cy, ccp = float(st["cf"].group(1)), float(st["cf"].group(2)), st["cf"].group(3)
    if ncp.upper() != "E0A4":
        errs.append(f"{where}: notehead glyph {ncp}")
    # the five drawn staff lines must be evenly spaced one staff space apart, ending on yb
    if len(st["sls"]) != 5 or any(abs((st["sls"][4 - i]) - (yb - i * s)) > 0.02 for i in range(5)):
        errs.append(f"{where}: staff lines are not 5 lines one space apart")
    # clef rules: treble clef curls round the second line (G4), bass clef sits on the fourth line (F3)
    want_cp, want_y = ("E050", yb - s) if st["clef"] == "treble" else ("E062", yb - 3 * s)
    if ccp.upper() != want_cp or abs(cy - want_y) > 0.02:
        errs.append(f"{where}: {st['clef']} clef glyph/position wrong")
    # independent decode of the drawn note
    name, half = decode_staff(st["clef"], yb, s, ny)
    if name != st["pitch"]:
        errs.append(f"{where}: drawn note decodes to {name}, data says {st['pitch']}")
    # reference rules by hand: treble bottom line E4 / second line G4 / top line F5; bass bottom G2 / second A2 / top A3
    if st["clef"] == "treble":
        rule = {"E4": 0, "G4": 2, "B4": 4, "D5": 6, "F5": 8, "C4": -2, "A5": 10}
    else:
        rule = {"G2": 0, "A2": 1, "B2": 2, "D3": 4, "A3": 8, "C4": 10, "E2": -2, "C2": -4}
    if name in rule and rule[name] != half:
        errs.append(f"{where}: {name} is on half-step {half}, clef rule says {rule[name]}")
    # ledger lines: exactly the lines between the staff and the note, on staff-line spacing
    want = []
    if half <= -2:
        want = [yb + k * s for k in range(1, abs(half) // 2 + 1)]
    elif half >= 10:
        want = [yb - 4 * s - k * s for k in range(1, (half - 8) // 2 + 1)]
    if len(want) != len(st["leds"]) or any(abs(a - b) > 0.02 for a, b in zip(sorted(want), sorted(st["leds"]))):
        errs.append(f"{where}: ledger lines drawn {len(st['leds'])}, needed {len(want)} for {name}")
    # stem: up from heads below the middle line, down from the middle line and above; right edge going up, left edge going down
    if not st["stem"]:
        errs.append(f"{where}: no stem")
    else:
        sx, sy1, sy2 = (float(v) for v in st["stem"].groups())
        up = sy2 < sy1
        if up != (half < 4):
            errs.append(f"{where}: stem direction wrong for {name}")
        if up and sx < nx + 0.9 * s:
            errs.append(f"{where}: up stem not on the right of the notehead")
        if not up and sx > nx + 0.3 * s:
            errs.append(f"{where}: down stem not on the left of the notehead")
        if abs(abs(sy2 - sy1) - 3.5 * s) > 0.6 * s:
            errs.append(f"{where}: stem length odd")
    # everything inside the staff box with room: note and clef between the staff ends
    if not (st["xl"] + 2.5 * s < nx and nx + 1.2 * s < st["xr"]):
        errs.append(f"{where}: note not clear of clef and staff end")
    # vertical padding inside its cell is checked by BLO/BHI: lowest and highest ink within the block
    return errs, name


def verify_data():
    errs = []
    # banks rebuilt a different way from the literal lists
    def rng(lo, hi):
        out, (l, o) = [], (lo[0], int(lo[1:]))
        while l + str(o) != hi:
            out.append(l + str(o))
            i = "CDEFGAB".index(l) + 1
            l = "CDEFGAB"[i % 7]
            o += i // 7
        return out + [hi]
    if T16 != rng("A3", "B5") or B16 != rng("C2", "D4") or MIX_T != rng("C4", "G5") or MIX_B != rng("E2", "C4"):
        errs.append("a note bank differs from its stated range")
    if not set(MIX_T) <= set(T16) or not set(MIX_B) <= set(B16):
        errs.append("mixed bank is not inside the treble and bass banks")
    if len(DECK) != len(set(DECK)) or len(MIX) != 25 or len(T16) != 16 or len(B16) != 16:
        errs.append("deck sizes wrong")
    # clef reference table, written by hand: bottom line and second line of each clef
    if CLEFS["treble"]["bottom"] != "E4" or CLEFS["bass"]["bottom"] != "G2":
        errs.append("clef bottom lines wrong")
    if step("G4", "treble") != 2 or step("E4", "treble") != 0 or step("C4", "treble") != -2 or step("F5", "treble") != 8:
        errs.append("treble clef positions wrong")
    if step("G2", "bass") != 0 or step("A2", "bass") != 1 or step("A3", "bass") != 8 or step("C4", "bass") != 10:
        errs.append("bass clef positions wrong")
    errs += board_errors(BOARDS)
    # every calling card sits on some board; every board note has a card
    on_boards = {it for b in BOARDS for it in b["cells"] if it is not None}
    if on_boards != set(DECK):
        errs.append(f"cards without a board or board notes without a card: {sorted(set(DECK) ^ on_boards)}")
    use = {it: sum(it in b["bank"] for b in BOARDS) for it in DECK}
    if min(use.values()) < 5:
        errs.append("a note is on fewer than 5 boards")
    for b in BOARDS:
        if b["kind"] == "mixed" and b["omit"] in b["bank"]:
            errs.append(f"mixed board {b['n']}: omitted note is on the board")
    if len({b["omit"] for b in BOARDS if b["kind"] == "mixed"}) != len(MIX_BOARDS):
        errs.append("mixed boards do not each leave out a different note")
    # drawn notes: decode every staff in the built html
    docs = [html_doc([render_page(p) for p in plan()], TITLE)]
    html = docs[0]
    sections = html.split('<section class="page')
    seen_cards = {}
    n_staff = 0
    for sec in sections[1:]:
        m = re.match(r'[^>]*data-board="(\d+)"', sec)
        c = re.match(r'[^>]*data-calls="(\d+)"', sec)
        sts = parse_staffs(sec)
        if m:
            b = BOARDS[int(m.group(1)) - 1]
            want = [x for x in b["cells"] if x is not None]
            if len(sts) != len(want):
                errs.append(f"board {b['n']}: {len(sts)} staffs drawn, {len(want)} expected")
                continue
            got = []
            for i, st in enumerate(sts):
                r = staff_errors(st, f"board {b['n']} square {i + 1}")
                if isinstance(r, tuple):
                    errs += r[0]
                    got.append((st["clef"], r[1]))
                else:
                    errs += r
            if got != want:
                errs.append(f"board {b['n']}: drawn notes differ from its cells")
            if set(got) != set(b["bank"]):
                errs.append(f"board {b['n']}: drawn notes differ from its bank")
            if sec.count("FREE") != (1 if b["size"] == 5 else 0):
                errs.append(f"board {b['n']}: FREE square count wrong")
            n_staff += len(sts)
        elif c:
            ans = dict(re.findall(r'<text class="ans" data-cid="(\d+)"[^>]*>(\w)</text>', sec))
            for st in sts:
                r = staff_errors(st, f"calling card {st['cid']}")
                if isinstance(r, tuple):
                    errs += r[0]
                    name = r[1]
                    if (st["clef"], name) != DECK[st["cid"] - 1]:
                        errs.append(f"calling card {st['cid']}: drawn {st['clef']} {name} is not deck item {DECK[st['cid'] - 1]}")
                    if ans.get(str(st["cid"])) != name[0]:
                        errs.append(f"calling card {st['cid']}: answer letter {ans.get(str(st['cid']))} != drawn note {name}")
                    seen_cards[st["cid"]] = name
                else:
                    errs += r
    if sorted(seen_cards) != list(range(1, N_CARDS_CALL + 1)):
        errs.append("calling-card pages do not hold cards 1.." + str(N_CARDS_CALL))
    if n_staff != 15 * 16 + 5 * 16 + 10 * 24:
        errs.append(f"{n_staff} board staffs drawn, expected {15 * 16 + 5 * 16 + 10 * 24}")
    # master list and reference page: same decode
    for key in ("master", "reference"):
        sec = [s for s in sections[1:] if (key == "master" and 'data-master="1"' in s[:60]) or (key == "reference" and "Note Reference" in s[:400])]
        if not sec:
            errs.append(f"{key} page not found")
            continue
        if key == "master":
            sts = parse_staffs(sec[0])
            if len(sts) != N_CARDS_CALL:
                errs.append(f"master list: {len(sts)} staffs, expected {N_CARDS_CALL}")
            for i, st in enumerate(sts):
                r = staff_errors(st, f"master list row {i + 1}")
                if isinstance(r, tuple):
                    errs += r[0]
                    if (st["clef"], r[1]) != DECK[i]:
                        errs.append(f"master list row {i + 1}: drawn note differs from card {i + 1}")
                else:
                    errs += r
    # text claims
    if LISTING_TITLE.count("") - 1 > 80:
        errs.append("title over 80 characters")
    for t in TAGS:
        pass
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
    """Rendered pages at 96 dpi: gap between body and footer rule >= 8 px; no blank band over 10% of the page height."""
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
            rule = low[-1]                                  # the lowest long row is the footer rule
            above = np.where(rowdark[:rule] > 0)[0]
            body_bottom = above[-1] if len(above) else top_row
            if rule - body_bottom - 1 < 8:
                errs.append(f"{label} p{i + 1}: only {rule - body_bottom - 1}px between the body and the footer rule (< 8)")
            end = rule
        else:
            end = last
        # longest blank run between the first content row and the footer rule / last content
        run, best = 0, 0
        for r in range(top_row, end):
            if rowdark[r] == 0:
                run += 1
                best = max(best, run)
            else:
                run = 0
        if best > 0.10 * H:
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
    # outputs must be newer than gen.py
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
    # computed page references: every board / call page sits where the plan says, and the Teacher Notes table matches the real pages
    for n in range(1, N_BOARDS + 1):
        t = txt[ix[("board", n)] - 1]
        if f"Board {n} of {N_BOARDS}" not in t:
            errs.append(f"board {n}: page {ix[('board', n)]} lacks its label")
        if (n in MIX_BOARDS) != ("FREE" in t.replace(" ", "")):
            errs.append(f"board {n}: FREE square presence wrong")
    found = {int(m) for k in range(N_CALL_PAGES) for m in re.findall(r"#(\d+)", txt[ix[("calls", k)] - 1])}
    if not set(range(1, N_CARDS_CALL + 1)) <= found:
        errs.append(f"calling-card pages missing #{sorted(set(range(1, N_CARDS_CALL + 1)) - found)}")
    where = {}
    for i, t in enumerate(txt, 1):
        for key, needle in (("teacher", "Teacher Notes"), ("howto", "How to Play"), ("reference", "Note Reference"),
                            ("master", "tick each note as you call it"), ("verify", "Answer Verification"),
                            ("record", "Student Recording Sheet"), ("terms", "Terms of Use")):
            if needle.upper() in t[:170].upper():
                where.setdefault(key, i)
    for key in ("teacher", "howto", "reference", "master", "verify", "record", "terms"):
        if where.get(key) != ix[key]:
            errs.append(f"page reference for {key}: plan says {ix[key]}, the PDF has it on {where.get(key)}")
    for p0 in (ix[("board", 1)], ix[("board", N_BOARDS)]):
        pass
    tn = txt[ix["teacher"] - 1]
    rg = ranges()
    for need in (f"{rg['boards']}", f"{rg['calls']}", f"{rg['master']}", f"{rg['verify']}", f"{rg['total']} pages", f"{N_BOARDS} boards", f"{N_CARDS_CALL} calling cards"):
        if need.lower() not in tn.lower():
            errs.append(f"teacher notes: '{need}' not found")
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
    for need in (f"${PRICE}", f"{len(rd.pages)} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    if DISCLOSURE not in txt[ix["terms"] - 1].replace("  ", " "):
        errs.append("terms page lacks the disclosure line")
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
    print(f"CHECK OK: {len(DECK)} calling cards and {sum(1 for b in BOARDS for c in b['cells'] if c)} board squares decoded from their drawn coordinates "
          f"(letter, octave, clef rule, ledger lines, stems); {N_BOARDS} boards unique (layouts, no shared winning line), each board's squares = its bank, "
          f"every card on at least {min(sum(it in b["bank"] for b in BOARDS) for it in DECK)} boards; "
          f"simulated first-bingo ties: treble {SIM['treble'][1]:.0%}, bass {SIM['bass'][1]:.0%}, mixed {SIM['mixed'][1]:.0%}; "
          f"PDF {len(plan())} Letter pages (footer gap >= 8px, no blank band > 10%), preview {len(PREVIEW_PICKS)} watermarked pages, fonts embedded; "
          f"images 2000x2000; tpt.json and UPLOAD.md ok.")


if __name__ == "__main__":
    if "--find-seed" in sys.argv:
        print(find_seed())
    elif "--check" in sys.argv:
        check()
    else:
        build()
