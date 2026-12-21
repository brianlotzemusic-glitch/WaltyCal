#!/usr/bin/env python3
"""Food Color by Note (TpT 159): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs) into this folder
    python3 gen.py --check   verify data, answer keys, pages, fonts and files

Worksheets and answer keys are rendered from the same `Sheet` objects: each
region stores the symbol printed in it, and the answer key colour is looked up
from that printed symbol through the sheet's key. `--check` confirms that the
lookup lands on the colour the picture was designed with, for every region.

Rendering uses Playwright + Chromium (HTML/SVG -> PDF/PNG) with the OFL fonts in
../fonts, embedded as subsets. Run with NODE_PATH=$(npm root -g) available, or
let this script find it.
"""
import json
import os
import random
import re
import subprocess
import sys
from dataclasses import dataclass, field
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from shapely.geometry import box as sbox  # noqa: E402
from shapely.ops import unary_union  # noqa: E402

import notation as N  # noqa: E402
from pictures import PICTURES, ART, RECOLOR, MIN_SPACE, json_path, W, H, trimmed_area, line_gray  # noqa: E402
from regions import build_regions, place, n_symbols, fit_label, label_layout, LABEL_MIN, InkField, CLEAR_FIT, CLEAR_MIN, CLEAR_STEPS  # noqa: E402
from shapely.geometry import Polygon  # noqa: E402
from shapely import affinity  # noqa: E402

TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "food-color-by-note"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")

STORE = "Brian Lotze"      # copyright holder
BRAND = "Hudson Beat"      # store line on covers and previews (owner, 4 Oct)
YEAR = 2026
ACCENT = "#C2255C"  # this product's single accent (raspberry; not used by the 12 latest covers)

COLORS = {  # crayon name -> answer-key fill
    "orange": "#F28C28", "yellow": "#FFD94A", "red": "#D6402F", "green": "#5DBB63", "blue": "#74B9FF", "white": "#FFFFFF", "accent": ACCENT,
    # cover-only tints of the accent (the cover stays black + one accent, per STYLE.md)
    "accent_lt": "#F0B3C8", "accent_xlt": "#FBE9F0", "accent_dk": "#7A1238",
}
LEVELS = {
    "A": {"name": "Rhythm values", "kind": "rhythm", "grades": "2–3",
          "how": "Find the note or rest in each space. Match it to the key, then color the space. Small spaces show the name (or its first letter): just color them."},
    "B": {"name": "Treble clef notes", "kind": "treble", "grades": "3–5",
          "how": "Name the note in each space. Find that letter in the key, then color the space. Small spaces show the letter: just color them."},
    "C": {"name": "Bass clef notes", "kind": "bass", "grades": "4–6",
          "how": "Name the note in each space. Find that letter in the key, then color the space. Small spaces show the letter: just color them."},
}
HELPER = {"treble": "Treble clef — lines: E G B D F · spaces: F A C E",
          "bass": "Bass clef — lines: G B D F A · spaces: A C E G"}

MARGIN = 2.0  # pt of white space kept around every symbol inside its region


# ---------------------------------------------------------------- data
@dataclass
class Sheet:
    level: str
    slug: str
    title: str
    key: dict            # colour -> symbol (rhythm id, or letter name)
    regions: list        # dicts: id, poly, color, symbols [(cx, cy, symbol_or_pitch)]
    ink: object
    number: int = 0
    key_page: int = 0
    page: int = 0
    extra: dict = field(default_factory=dict)

    def symbol_class(self, printed):
        """The key entry a printed symbol belongs to: rhythm id as is, pitch -> letter."""
        return printed if self.level == "A" else printed[0]

    def inverse(self):
        return {v: k for k, v in self.key.items()}

    def answer_color(self, region):
        """Colour for the answer key, derived from the symbols printed on the worksheet."""
        inv = self.inverse()
        cols = {inv[self.symbol_class(sym)] for _, _, sym in region["symbols"]} | {inv[e["key"]] for e in region["extras"]}
        assert len(cols) == 1, f"region {region['id']} has symbols of different colours"
        return cols.pop()


RHYTHM_WORD = {"whole": "whole", "half": "half", "quarter": "quarter", "eighth": "eighth", "qrest": "rest"}
RHYTHM_INITIAL = {"whole": "W", "half": "H", "quarter": "Q", "eighth": "E", "qrest": "R"}   # last resort in a tiny space
GLYPH_MIN_S = 3.4     # smallest staff-space size for a rhythm symbol shrunk into a small space


def small_glyph(poly, sym, field=None):
    """Level A last resort: the rhythm symbol itself, shrunk (staff space 9 down to GLYPH_MIN_S) until it fits."""
    g = N.RHYTHM[sym][0]
    (x0, y0), (x1, y1) = N.GLYPH[g][1], N.GLYPH[g][2]
    s = N.A_SPACE
    while s >= GLYPH_MIN_S - 1e-9:
        bw, bh = (x1 - x0) * s + 2.0, (y1 - y0) * s + 2.0
        if field is not None:
            for clear in CLEAR_STEPS:
                c = field.fit(poly, bw, bh, clear)
                if c:
                    return c[0], c[1], s
        else:
            pts = place(poly, Polygon(), bw, bh, 1, step=1.0)
            if pts:
                return pts[0][0], pts[0][1], s
        s -= 0.2
    return None


def box_for(level):
    if level == "A":
        w, h = N.rhythm_box()
    else:
        w, h = N.staff_box()
    return w + 2 * MARGIN, h + 2 * MARGIN


_GEOM = {}
DROPPED = {}   # slug -> source ids printed as ink (cannot hold a letter)
FIELD = {}     # slug -> InkField: distance to the printed ink


def picture_regions(slug, fn):
    if slug not in _GEOM:
        layers, ink = fn()
        regions, _ = build_regions(layers, [])      # the spaces are exactly the polygons of the art
        ink_u = unary_union(ink)
        FIELD[slug] = InkField(line_gray(slug, ART[slug]["png"]), ART[slug], ink_u, W, H)
        # Thin frames, tails and slivers (thin frames, tiny whites) that cannot hold even the widest
        # letter (W) clear of the ink are printed as line work, like the sub-MIN_SPACE slivers: nobody could colour them.
        drop = {r["src_id"] for r in regions if not fit_label(r["poly"], "W", FIELD[slug])}
        if drop:
            ink = ink + [r["poly"].buffer(0.3) for r in regions if r["src_id"] in drop]
            layers = [l for l in layers if l["src_id"] not in drop]
            regions, _ = build_regions(layers, [])
            ink_u = unary_union(ink)
            FIELD[slug] = InkField(line_gray(slug, ART[slug]["png"]), ART[slug], ink_u, W, H)
            DROPPED[slug] = sorted(drop)
        _GEOM[slug] = (regions, ink_u)
    return _GEOM[slug]


_FIT = {}


def small_space_entry(slug, r, level, entry):
    """The letter / name (or, level A last resort, shrunk symbol) for a space too small for the level's symbol."""
    k = (slug, r["id"], level, entry)
    if k not in _FIT:
        text = RHYTHM_WORD[entry] if level == "A" else entry
        fld = FIELD[slug]
        fit = fit_label(r["poly"], text)
        e = None
        if fit:
            e = {"kind": "label", "text": text, "key": entry, "cx": fit[0], "cy": fit[1], "size": fit[2], "rot": fit[3]}
            if fld.clearance(label_box(e)) < CLEAR_FIT:      # touches or crowds the printed lines: refit away from them
                fit = fit_label(r["poly"], text, fld)
                e = {"kind": "label", "text": text, "key": entry, "cx": fit[0], "cy": fit[1], "size": fit[2], "rot": fit[3]} if fit else None
        if e is None and level == "A":
            sg = small_glyph(r["poly"], entry, fld)
            if sg:
                e = {"kind": "glyph", "key": entry, "cx": sg[0], "cy": sg[1], "s": sg[2]}
        if e is None and level == "A":      # a tiny space: just the first letter of the name (W, H, Q, E, R)
            fit = fit_label(r["poly"], RHYTHM_INITIAL[entry], fld)
            if fit:
                e = {"kind": "label", "text": RHYTHM_INITIAL[entry], "key": entry, "cx": fit[0], "cy": fit[1], "size": fit[2], "rot": 0}
        _FIT[k] = e
    return _FIT[k]


_BIG = {}


def big_place(slug, r, level, bw, bh):
    k = (slug, r["id"], level)
    if k not in _BIG:
        pts = place(r["poly"], Polygon(), bw, bh, n_symbols(r["poly"]))
        fld = FIELD[slug]
        ok = [p for p in pts if fld.clearance(sbox(p[0] - bw / 2 + MARGIN, p[1] - bh / 2 + MARGIN, p[0] + bw / 2 - MARGIN, p[1] + bh / 2 - MARGIN)) >= CLEAR_FIT]
        if len(ok) < len(pts):      # a symbol would touch the printed lines: place it by the ink distance instead
            c = fld.fit(r["poly"].buffer(-MARGIN), bw - 2 * MARGIN, bh - 2 * MARGIN, CLEAR_FIT)
            ok = [c] if c else []
        _BIG[k] = ok
    return _BIG[k]


def build_sheet(level, slug, title, i, regions, ink, attempt):
    bw, bh = box_for(level)
    colours = sorted({r["color"] for r in regions}, key=list(COLORS).index)
    rng = random.Random(f"{level}-{slug}-v{attempt}")
    if level == "A":
        pool = list(N.RHYTHM)
    else:
        pool = list(N.LETTERS)
        rng.shuffle(pool)
        pool = sorted(pool[:len(colours)], key=N.LETTERS.index)
    syms = pool[:len(colours)]
    rng.shuffle(syms)
    key = dict(zip(colours, syms))
    clef = LEVELS[level]["kind"]
    octave_cycle = {}
    regs, bad, shrunk = [], 0, 0
    for r in regions:
        pts = big_place(slug, r, level, bw, bh)
        symbols, extras = [], []
        for cx, cy in pts:
            if level == "A":
                symbols.append((cx, cy, key[r["color"]]))
            else:
                letter = key[r["color"]]
                options = [p for p in N.CLEFS[clef]["range"] if p[0] == letter]
                k = octave_cycle.get(letter, 0)
                octave_cycle[letter] = k + 1
                symbols.append((cx, cy, options[k % len(options)]))
        if not pts:   # small space: the letter name (levels B, C) or the key's symbol name (level A)
            e = small_space_entry(slug, r, level, key[r["color"]])
            if e:
                extras.append(e)
                shrunk += e["kind"] == "glyph"
            else:
                bad += 1
        regs.append({"id": r["id"], "poly": r["poly"], "color": r["color"], "symbols": symbols, "extras": extras,
                     "src_id": r["src_id"]})
    return Sheet(level, slug, title, key, regs, ink, number=i + 1), (bad, shrunk)


def make_sheets():
    """Level A: the rhythm names have different lengths, so the key (which colour gets which symbol) is the first of
    the first 40 shuffles (seeded, so the build never changes) that puts a symbol, name or small symbol in every space."""
    sheets = []
    for level in LEVELS:
        for i, (slug, title, fn) in enumerate(PICTURES):
            regions, ink = picture_regions(slug, fn)
            best = None
            for attempt in range(1, 41):
                sh, score = build_sheet(level, slug, title, i, regions, ink, attempt)
                if best is None or score < best[1]:
                    best = (sh, score)
                if score == (0, 0) or (level != "A" and score[0] == 0):
                    break
            sheets.append(best[0])
    return sheets


# ---------------------------------------------------------------- svg
def poly_path(p):
    def ring(c):
        return "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in c.coords) + "Z"
    return ring(p.exterior) + "".join(ring(i) for i in p.interiors)


def geom_path(g):
    if g.is_empty:
        return ""
    return "".join(poly_path(p) for p in (g.geoms if hasattr(g, "geoms") else [g]))


def symbol_svg(level, sym, cx, cy):
    if level == "A":
        return N.rhythm_svg(sym, cx, cy)
    return N.mini_staff_svg(sym, LEVELS[level]["kind"], cx, cy)


def lines_png(slug):
    """Name (inside build/) of the line art with a transparent background: black ink, nothing else."""
    from PIL import Image
    import numpy as np
    name = f"lines-{slug}.png"
    path = os.path.join(BUILD, name)
    if not os.path.exists(path) or os.path.getmtime(path) < os.path.getmtime(ART[slug]["png"]):
        g = line_gray(slug, ART[slug]["png"])
        rgba = np.zeros(g.shape + (4,), np.uint8)
        rgba[..., 3] = 255 - g          # alpha = darkness; colour stays black
        Image.fromarray(rgba, "RGBA").save(path, optimize=True)
    return name


def label_svg(e):
    """Letter or symbol name printed in a small space: Source Sans 3 bold, ink centred on (cx, cy)."""
    x, y, _, _ = label_layout(e["text"], e["size"])
    rot = f' transform="rotate({e["rot"]} {e["cx"]:.2f} {e["cy"]:.2f})"' if e["rot"] else ""
    return (f'<text x="{e["cx"] + x:.2f}" y="{e["cy"] + y:.2f}" style="font-family:\'Source Sans 3\',sans-serif;font-weight:700" '
            f'font-size="{e["size"]:.2f}" fill="#000"{rot}>{e["text"]}</text>')


def label_box(e):
    """The label's ink box on the page, as a polygon (for the fit checks)."""
    _, _, hw, hh = label_layout(e["text"], e["size"])
    b = sbox(e["cx"] - hw, e["cy"] - hh, e["cx"] + hw, e["cy"] + hh)
    return affinity.rotate(b, -e["rot"], origin=(e["cx"], e["cy"])) if e["rot"] else b


def glyph_box(e):
    g = N.RHYTHM[e["key"]][0]
    (x0, y0), (x1, y1) = N.GLYPH[g][1], N.GLYPH[g][2]
    return sbox(e["cx"] - (x1 - x0) * e["s"] / 2, e["cy"] - (y1 - y0) * e["s"] / 2, e["cx"] + (x1 - x0) * e["s"] / 2, e["cy"] + (y1 - y0) * e["s"] / 2)


def picture_svg(sheet, answer=False, fills=None, show_symbols=None, width="100%", stroke=1.6, frame=True):
    """The line art (PNG) on top of the coloured spaces. fills: optional {region_id: colour name} override (cover art).
    stroke is kept for callers; the weight of the lines is that of the art."""
    show_symbols = (not answer) if show_symbols is None else show_symbols
    a = ART[sheet.slug]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{a["x"] - 2:.1f} {a["y"] - 2:.1f} {a["w"] + 4:.1f} {a["h"] + 4:.1f}" '
           f'width="{width}" style="display:block"><rect x="{a["x"] - 2:.1f}" y="{a["y"] - 2:.1f}" width="{a["w"] + 4:.1f}" height="{a["h"] + 4:.1f}" fill="#fff"/>']
    for r in sheet.regions:
        if fills is not None:
            col = COLORS[fills[r["id"]]] if r["id"] in fills else "#fff"
        else:
            col = COLORS[sheet.answer_color(r)] if answer else "#fff"
        out.append(f'<path d="{poly_path(r["poly"])}" fill="{col}" fill-rule="evenodd" stroke="{col}" stroke-width="1.2" stroke-linejoin="round"/>')
    out.append(f'<image href="{lines_png(sheet.slug)}" x="{a["x"]:.2f}" y="{a["y"]:.2f}" width="{a["w"]:.2f}" height="{a["h"]:.2f}"/>')
    out.append(f'<path d="{geom_path(sheet.ink)}" fill="#000" fill-rule="evenodd"/>')
    if show_symbols:
        for r in sheet.regions:
            if fills is not None and r["id"] in fills:
                continue
            for cx, cy, sym in r["symbols"]:
                out.append(symbol_svg(sheet.level, sym, cx, cy))
            for e in r["extras"]:
                out.append(label_svg(e) if e["kind"] == "label" else N.rhythm_svg(e["key"], e["cx"], e["cy"], e["s"]))
    out.append("</svg>")
    return "".join(out)


def key_symbol_svg(level, sym):
    if level == "A":
        w, h = N.rhythm_box(6.0)
        return (f'<svg width="{w + 6:.0f}pt" height="{h + 6:.0f}pt" viewBox="0 0 {w + 6:.1f} {h + 6:.1f}">'
                f'{N.rhythm_svg(sym, (w + 6) / 2, (h + 6) / 2, 6.0)}</svg>')
    return f'<span class="kletter">{sym}</span>'


def key_html(sheet):
    cells = []
    for colour, sym in sheet.key.items():
        label = N.RHYTHM[sym][1] if sheet.level == "A" else f"{sym}"
        sub = f'<div class="kname">{escape(label)}</div>' if sheet.level == "A" else ""
        cells.append(f'<div class="kcell"><div class="ksym">{key_symbol_svg(sheet.level, sym)}{sub}</div>'
                     f'<div class="keq">=</div><div class="kcol"><span class="sw" style="background:{COLORS[colour]}"></span>'
                     f'<span class="cname">{colour}</span></div></div>')
    return f'<div class="key">{"".join(cells)}</div>'


# ---------------------------------------------------------------- html pages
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
.how { font-size: 11.5pt; margin: 2pt 0 7pt; }
.how b { font-weight: 700; }
.key { display: flex; gap: 6pt; justify-content: center; margin-bottom: 4pt; }
.kcell { flex: 1; border: 1.3pt solid #000; border-radius: 6pt; display: flex; align-items: center; justify-content: center; gap: 5pt; padding: 3pt 5pt; min-height: 56pt; }
.ksym { display: flex; flex-direction: column; align-items: center; }
.kname { font-size: 7.5pt; line-height: 1; margin-top: 1pt; white-space: nowrap; }
.kletter { font-family: 'Oswald'; font-weight: 700; font-size: 26pt; line-height: 1; }
.keq { font-family: 'Oswald'; font-weight: 300; font-size: 16pt; }
.kcol { display: flex; flex-direction: column; align-items: center; gap: 2pt; }
.sw { display: inline-block; width: 20pt; height: 20pt; border-radius: 50%; border: 1.2pt solid #000; }
.cname { font-family: 'Oswald'; font-weight: 500; font-size: 10pt; text-transform: uppercase; letter-spacing: .03em; }
.helper { text-align: center; font-size: 9.5pt; margin: 1pt 0 5pt; font-style: italic; }
.pic { margin-top: 4pt; flex: 1; display: flex; align-items: center; justify-content: center; }
.pic svg { width: 7.5in; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
/* text pages */
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 14pt 0 4pt; letter-spacing: .02em; }
.doc h2 .acc { color: ACCENT; }
.doc p, .doc li { font-size: 11pt; line-height: 1.38; margin: 0 0 5pt; }
.doc ul { margin: 0 0 4pt; padding-left: 16pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 8pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 10.5pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 4pt 6pt; text-align: left; vertical-align: top; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 10pt; background: #000; color: #fff; }
.cols { display: flex; gap: 22pt; }
.cols > div { flex: 1; }
.small { font-size: 9pt !important; color: #333; }
.refrow { display: flex; justify-content: space-between; gap: 8pt; margin: 4pt 0 6pt; }
.refcell { flex: 1; border: 1.3pt solid #000; border-radius: 6pt; text-align: center; padding: 6pt 2pt 5pt; }
.refcell b { display: block; font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 10pt; }
.refcell span { font-size: 9.5pt; }
/* cover page (letter) */
.cover { align-items: center; justify-content: space-between; padding: 0.55in 0.6in 0.5in; }
.store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.ctitle { text-align: center; }
.ctitle .a { font-family: 'Oswald'; font-weight: 700; font-size: 44pt; line-height: 1; letter-spacing: .02em; }
.ctitle .b { font-family: 'Oswald'; font-weight: 700; font-size: 74pt; line-height: .95; letter-spacing: .01em; }
.ctitle .c { font-family: 'Oswald'; font-weight: 300; font-size: 17pt; margin-top: 8pt; }
.cband { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 14pt;
         letter-spacing: .08em; text-transform: uppercase; padding: 8pt 0 9pt; border-radius: 4pt; }
.cband em { font-style: normal; color: #F0B3C8; }
""".replace("ACCENT", ACCENT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}</style></head><body>{"".join(pages)}</body></html>')


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"


def worksheet_page(sh, watermark=False):
    lv = LEVELS[sh.level]
    helper = f'<div class="helper">{HELPER[lv["kind"]]}</div>' if sh.level != "A" else '<div class="helper">Every note and rest is shown without a staff. Look at the notehead, stem and flag.</div>'
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    return (f'<section class="page">{wm}'
            f'<div class="top"><div class="h t">Food Color by Note<small>{sh.number}. {escape(sh.title)}</small></div>'
            f'<div class="tag"><div class="lv">LEVEL {sh.level}</div><div class="ln">{lv["name"]}</div></div></div>'
            f'<div class="name">Name<span></span>Date<span class="d"></span></div>'
            f'<div class="how"><b>How to play:</b> {lv["how"]}</div>'
            f'{key_html(sh)}{helper}'
            f'<div class="pic">{picture_svg(sh)}</div>'
            f'{foot(COPY, f"Level {sh.level} · Answer key on page {sh.key_page} · Page {sh.page}")}</section>')


def answer_page(sh, watermark=False):
    lv = LEVELS[sh.level]
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    return (f'<section class="page">{wm}'
            f'<div class="top"><div class="h t">Answer Key<small>{sh.number}. {escape(sh.title)} — Level {sh.level}, {lv["name"].lower()}</small></div>'
            f'<div class="tag"><div class="lv ak">ANSWER KEY</div><div class="ln">Level {sh.level} · {lv["name"]}</div></div></div>'
            f'<div class="how" style="margin-top:9pt">Every space is colored from the symbol, letter or name printed in it on the worksheet (page {sh.page}).</div>'
            f'{key_html(sh)}<div class="helper">&nbsp;</div>'
            f'<div class="pic">{picture_svg(sh, answer=True)}</div>'
            f'{foot(COPY, f"Level {sh.level} answer key · Page {sh.key_page}")}</section>')


COVER_PIC = ("B", "icecream")


def cover_sheet(sheets):
    return next(s for s in sheets if (s.level, s.slug) == COVER_PIC)


def cover_art(sheet):
    """The ice cream cone colored in the accent and its tints (one-accent rule); the other spaces stay white with their
    notes, so the cover still shows the activity."""
    tone = {"yellow": "accent", "orange": "accent_lt", "red": "accent_lt", "blue": "accent_xlt"}
    return {r["id"]: tone[r["color"]] for r in sheet.regions if r["color"] in tone}


def cover_page(sheets):
    pic = cover_sheet(sheets)
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div style="width:7.3in">{picture_svg(pic, fills=cover_art(pic))}</div>'
            f'<div class="ctitle"><div class="a">FOOD</div><div class="b">COLOR BY NOTE</div>'
            f'<div class="c">Pizza, ice cream and fruit pictures · Rhythm · Treble clef · Bass clef — 3 levels with answer keys</div></div>'
            f'<div class="cband">Grades 2–6 <em>·</em> 27 worksheets <em>·</em> 27 answer keys</div></section>')


NUM = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine'}


def teacher_page(sheets, toc):
    rows = "".join(f'<tr><td style="white-space:nowrap"><b>Level {k}</b></td><td>{v["name"]}</td><td style="white-space:nowrap">Grades {v["grades"]}</td><td>{toc[k]}</td></tr>' for k, v in LEVELS.items())
    nc = {}
    for s in sheets:
        if s.level == "A":
            nc[s.title] = len({r["color"] for r in s.regions})
    n5 = sum(1 for v in nc.values() if v == 5)
    n4 = sum(1 for v in nc.values() if v == 4)
    assert n5 + n4 == 9, nc
    colornote = f"{NUM[n5].capitalize()} of the nine pictures use all five; the other {NUM[n4]} use four."
    pics = ", ".join(f"{i + 1}. {t}" for i, (_, t, _) in enumerate(PICTURES))
    return (f'<section class="page doc"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">Food Color by Note · 3 levels · grades 2–6</div></div>'
            f'<div class="cols"><div>'
            f'<h2>How to use</h2><ul>'
            f'<li>Pick a level for each student or group, print the worksheets single-sided, and hand out crayons or colored pencils.</li>'
            f'<li>Students read the symbol in each space, find it in the color key, and color the space. Every space has a symbol in it, or, in small spaces, a letter (levels B and C) or the symbol’s name (level A): just color those by the key.</li>'
            f'<li>Every key uses up to five colors: orange, yellow, red, green and blue. {colornote} Each color is also written as a word, so the pages work in black and white too.</li>'
            f'<li>Check with the answer key that follows each level. Keys are full-color pages you can print or project.</li>'
            f'<li>All three levels use the same nine food pictures, so one class can color the same picture at three different reading levels.</li></ul>'
            f'<h2>Great for</h2><ul><li>Early finishers and music centers</li><li>Sub plans (no music background needed with the answer keys)</li>'
            f'<li>A quick check of note-reading before or after your notation lessons, any time of year</li></ul>'
            f'</div><div>'
            f'<h2>Level guide</h2><table><tr><th>Level</th><th>Skill</th><th>Suggested</th><th>Pages</th></tr>{rows}</table>'
            f'<p class="small">Level A: whole, half, quarter and eighth notes and the quarter rest. Level B: treble-clef notes from middle C (C4) to A5. '
            f'Level C: bass-clef notes from E2 to middle C (C4). Ledger-line notes are included in levels B and C. '
            f'Each key uses letter names, and the same letter can appear in two octaves.</p>'
            f'<h2>Standards</h2><p>Practices reading standard notation: note and rest values, and note names on the treble and bass staff. '
            f'Supports the National Core Arts Standards for Music, Performing (reading notation, MU:Pr4.2) in grades 2–6.</p>'
            f'<h2>What’s inside</h2><p class="small">Page 3: student reference (note values and note names). {toc["all"]}. '
            f'Last page: terms of use and credits. Pictures: {pics}.</p>'
            f'<p class="small">No songs, lyrics or copyrighted characters are used. The nine pictures are cartoon-style line art: a pizza slice, an ice cream cone, an apple, a watermelon, a cupcake, a hamburger, a strawberry, a banana and a cookie with a glass of milk. The big background of each picture is one large space with one symbol, letter or name, so students color it in one color.</p>'
            f'</div></div>'
            f'{foot(COPY, "Page 2")}</section>')


def reference_page():
    cells = []
    for sym, (g, name, beats) in N.RHYTHM.items():
        w, h = N.rhythm_box(8.0)
        svg = (f'<svg width="{w + 10:.0f}pt" height="{h + 8:.0f}pt" viewBox="0 0 {w + 10:.1f} {h + 8:.1f}">'
               f'{N.rhythm_svg(sym, (w + 10) / 2, (h + 8) / 2, 8.0)}</svg>')
        cells.append(f'<div class="refcell">{svg}<b>{name}</b><span>{beats}</span></div>')
    s = 7.0
    staffs = []
    for clef in ("treble", "bass"):
        svg_body, length = N.reference_staff_svg(clef, 6, 9 * s, s)
        staffs.append(f'<svg width="100%" viewBox="0 0 {length + 12:.1f} {14.2 * s:.1f}">{svg_body}</svg>')
    return (f'<section class="page doc"><div class="rule"><h1>Student Reference</h1>'
            f'<div class="l" style="font-size:13pt">Keep this page nearby while you color.</div></div>'
            f'<h2>Level A <span class="acc">·</span> Note and rest values <span class="l" style="text-transform:none;font-size:11pt">(beats in 4/4 time)</span></h2>'
            f'<div class="refrow">{"".join(cells)}</div>'
            f'<h2>Level B <span class="acc">·</span> Treble clef note names</h2>{staffs[0]}'
            f'<p class="small" style="text-align:center">Lines (bottom to top): E G B D F · Spaces: F A C E · The first note, C, is middle C on a ledger line.</p>'
            f'<h2>Level C <span class="acc">·</span> Bass clef note names</h2>{staffs[1]}'
            f'<p class="small" style="text-align:center">Lines (bottom to top): G B D F A · Spaces: A C E G · The last note, C, is middle C on a ledger line.</p>'
            f'<h2>Stems</h2><p>Notes below the middle line have stems going <b>up</b> on the right. Notes on or above the middle line have stems going <b>down</b> on the left. '
            f'The stem never changes the note name: only where the notehead sits does.</p>'
            f'<div style="flex:1"></div>{foot(COPY, "Page 3")}</section>')


def terms_page(page_no):
    return (f'<section class="page doc"><div class="rule"><h1>Terms of Use</h1>'
            f'<div class="l" style="font-size:13pt">Thank you for your purchase!</div></div>'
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
            f'<h2>Credits</h2><ul>'
            f'<li>Pictures, layouts and answer keys: original work, {BRAND} by {STORE}.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<p class="small"></p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- layout
def paginate(sheets):
    page = 4
    toc = {}
    for level in LEVELS:
        ls = [s for s in sheets if s.level == level]
        first = page
        for s in ls:
            s.page = page
            page += 1
        for s in ls:
            s.key_page = page
            page += 1
        toc[level] = f"{first}–{first + 8} worksheets, {first + 9}–{page - 1} keys"
    toc["all"] = "; ".join(f"Level {k}: pages {toc[k]}" for k in LEVELS)
    return page, toc  # page = terms page number


def full_pages(sheets):
    terms_no, toc = paginate(sheets)
    pages = [cover_page(sheets), teacher_page(sheets, toc), reference_page()]
    for level in LEVELS:
        ls = [s for s in sheets if s.level == level]
        pages += [worksheet_page(s) for s in ls]
        pages += [answer_page(s) for s in ls]
    pages.append(terms_page(terms_no))
    return pages, terms_no


PREVIEW_PICKS = [("A", "cupcake", "ws"), ("B", "icecream", "ws"), ("C", "pizza", "ws"), ("C", "pizza", "key")]


def preview_pages(sheets):
    out = []
    for level, slug, kind in PREVIEW_PICKS:
        s = next(x for x in sheets if x.level == level and x.slug == slug)
        out.append(worksheet_page(s, watermark=True) if kind == "ws" else answer_page(s, watermark=True))
    return out


# ---------------------------------------------------------------- square images (2000 x 2000)
SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 34px; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; }
.sq .band em { font-style: normal; color: #F0B3C8; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; overflow: hidden; }
.shot img { display: block; width: 100%; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 16px; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 18px; }
.sq .blk { position: absolute; left: 0; right: 0; top: 70px; height: 530px; background: ACCENT; }
.rib { position: absolute; right: 0; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase;
       letter-spacing: .05em; padding: 8px 26px 10px 34px; line-height: 1; white-space: nowrap; border-radius: 6px 0 0 6px; }
.mock { position: absolute; background: #fff; border: 2px solid #000; box-shadow: 6px 6px 0 rgba(0,0,0,.55); overflow: hidden; }
.mock img { display: block; width: 100%; }
.series { position: absolute; left: 0; right: 0; bottom: 76px; height: 44px; background: #FBE9F0; color: #000; text-align: center;
          font-family: 'Oswald'; font-weight: 500; font-size: 22px; letter-spacing: .24em; text-transform: uppercase; line-height: 44px; }
.lvl { border: 2.5px solid #000; border-radius: 10px; padding: 14px 16px; margin-bottom: 18px; background: #fff; }
.lvl b { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 32px; }
.lvl span { display: block; font-family: 'Oswald'; font-weight: 500; font-size: 24px; margin-top: 2px; }
.lvl i { display: block; font-style: normal; font-family: 'Oswald'; font-weight: 300; font-size: 22px; }
.step { width: 290px; text-align: center; position: relative; }
.step .num { margin: 0 auto 14px; z-index: 3; width: 52px; height: 52px; border-radius: 50%; background: ACCENT; color: #fff;
             font-family: 'Oswald'; font-weight: 700; font-size: 34px; line-height: 52px; }
.crop { width: 290px; height: 376px; border: 2px solid #000; box-shadow: 8px 8px 0 #000; overflow: hidden; position: relative; background: #fff; }
.crop img { position: absolute; display: block; }
.crop.z::before { content: ""; position: absolute; left: 0; right: 0; top: 0; height: 9px; background: #fff; z-index: 2; }
.swm { position: absolute; left: 50%; top: 50%; transform: translate(-50%,-50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
       color: rgba(0,0,0,.14); white-space: nowrap; letter-spacing: .06em; }
""".replace("ACCENT", ACCENT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body><span style="position:absolute;left:-99px;top:0;font:700 10px \'Source Sans 3\'">A</span>{body}</body></html>')


# cover geometry (px of the 1000 px square): hero card, orange-free panel, tilted mini worksheet
HERO = (44, 152, 640)          # left, top, width (card is HERO_H tall)
PANEL = (70, 660)              # top, bottom
MOCK = (730, 330, 214)         # left, top, width


def cover_boxes():
    import math
    a0 = ART[COVER_PIC[1]]
    hero_h = HERO[2] * (a0["h"] + 4) / (a0["w"] + 4)
    hero = (HERO[0], HERO[1], HERO[0] + HERO[2] + 8, HERO[1] + hero_h + 8)          # with its 8 px shadow
    w, h = MOCK[2], MOCK[2] * 11 / 8.5
    a = math.radians(5)
    ex, ey = (w * math.cos(a) + h * math.sin(a)) / 2, (w * math.sin(a) + h * math.cos(a)) / 2
    cx, cy = MOCK[0] + w / 2, MOCK[1] + h / 2
    mock = (cx - ex, cy - ey, cx + ex + 6, cy + ey + 6)                              # with its 6 px shadow
    return hero, mock


def cover_square(sheets, page_img):
    cb = cover_sheet(sheets)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="blk" style="top:70px;height:590px"></div>'
        f'<div style="position:absolute;left:{HERO[0]}px;top:{HERO[1]}px;width:{HERO[2]}px;background:#fff;box-shadow:8px 8px 0 #000">{picture_svg(cb, fills=cover_art(cb))}</div>'
        f'<div class="rib" style="top:84px;font-size:46px">3 levels</div>'
        f'<div class="rib" style="top:156px;font-size:32px">Answer keys</div>'
        f'<div class="mock" style="left:{MOCK[0]}px;top:{MOCK[1]}px;width:{MOCK[2]}px;transform:rotate(5deg)"><img src="{page_img}"></div>'
        f'<div class="hd" style="font-size:60px;position:absolute;top:668px">Food</div>'
        f'<div class="hd" style="font-size:126px;position:absolute;top:722px">Color by Note</div>'
        f'<div class="sub" style="font-size:29px;position:absolute;top:840px">Pizza, ice cream and fruit · Rhythm · Treble · Bass</div>'
        f'<div class="series">{BRAND} · Color by Note series</div>'
        f'<div class="band">Grades 2–6 <em>·</em> 3 levels <em>·</em> 27 worksheets</div></div>')


def preview_square_1(img):
    levels = "".join(
        f'<div class="lvl"><b>Level {k}</b><span>{LEVELS[k]["name"]}</span><i>Grades {LEVELS[k]["grades"]}</i></div>' for k in "ABC")
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:78px;margin-top:20px">27 worksheets + 27 keys</div>'
        f'<div class="sub" style="font-size:27px;margin-top:8px">Real pages: color by rhythm, treble clef or bass clef</div>'
        f'<div style="display:flex;gap:36px;margin-top:34px;align-items:flex-start">'
        f'<div class="shot" style="width:500px"><img src="{img}"></div>'
        f'<div style="width:360px;margin-top:20px">{levels}</div></div>'
        f'<div class="band">3 levels <em>·</em> 9 pictures <em>·</em> 58 pages</div></div>')


def preview_square_2(crops):
    steps = [("Read the symbol", "Find the note or rest in each space."), ("Match the key", "Find it in the color key at the top."),
             ("Color the space", "Fill the space with that color.")]
    cells = "".join(
        f'<div class="step"><div class="num">{i + 1}</div>'
        f'<div class="crop{' z' if css.find('top:-96') > 0 else ''}" style="height:{ch}px"><img src="{src}" style="{css}"></div>'
        f'<div class="lbl">{t}<span>{d}</span></div></div>' for i, ((t, d), (src, css, ch)) in enumerate(zip(steps, crops)))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:78px;margin-top:20px">How it works</div>'
        f'<div class="sub" style="font-size:27px;margin-top:8px">Three steps, no prep: print and color</div>'
        f'<div style="display:flex;gap:26px;margin-top:70px">{cells}</div>'
        f'<div class="band">Color by rhythm, treble clef or bass clef</div></div>')


def preview_square_3(sheets):
    cells = "".join(
        f'<div style="width:262px"><div style="border:2px solid #000">{picture_svg(s, answer=True, stroke=2.0, frame=False)}</div>'
        f'<div class="lbl" style="font-size:18px;margin-top:3px">{s.number}. {escape(s.title)}</div></div>'
        for s in sheets if s.level == "B")
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:60px;margin-top:12px">What\u2019s inside: 9 pictures</div>'
        f'<div style="position:relative;display:flex;flex-wrap:wrap;gap:10px 22px;width:840px;margin-top:16px;justify-content:center">{cells}'
        f'<div class="swm" style="font-size:150px">PREVIEW</div></div>'
        f'<div class="band">Teacher notes <em>·</em> reference page <em>·</em> 54 pages of worksheets and keys</div></div>')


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


def write(name, text):
    p = os.path.join(BUILD, name)
    with open(p, "w") as f:
        f.write(text)
    return p


def build():
    os.makedirs(BUILD, exist_ok=True)
    sheets = make_sheets()
    problems = verify_data(sheets)
    if problems:
        print("\n".join(problems))
        sys.exit("data check failed; not rendering")
    pages, _ = full_pages(sheets)
    full = write("resource.html", html_doc(pages, "Food Color by Note"))
    prev = write("preview.html", html_doc(preview_pages(sheets), "Preview"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}])
    # page images for the square previews (from the watermarked preview PDF, plus unmarked worksheet pages for crops)
    for i in range(1, 5):
        subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(i), "-l", str(i), "-singlefile", PREVIEW_PDF,
                        os.path.join(BUILD, f"pv{i}")], check=True)
    plain = write("plain.html", html_doc([worksheet_page(next(x for x in sheets if x.level == "B" and x.slug == "icecream")),
                                          answer_page(next(x for x in sheets if x.level == "B" and x.slug == "icecream"))], "plain"))
    render([{"html": plain, "pdf": os.path.join(BUILD, "plain.pdf")}])
    subprocess.run(["pdftoppm", "-png", "-r", "220", "-f", "1", "-l", "1", "-singlefile", os.path.join(BUILD, "plain.pdf"), os.path.join(BUILD, "ws")], check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "220", "-f", "2", "-l", "2", "-singlefile", os.path.join(BUILD, "plain.pdf"), os.path.join(BUILD, "ak")], check=True)
    # crops: image scaled so the page is 640 px wide; offsets pick the part of the page shown
    crops = [("ws.png", "width:290px;left:0;top:-96px", 286), ("ws.png", "width:290px;left:0;top:0", 376),
             ("ak.png", "width:290px;left:0;top:-86px", 286)]
    sq = [write("cover.html", cover_square(sheets, "ws.png")), write("p1.html", preview_square_1("pv3.png")),
          write("p2.html", preview_square_2(crops)), write("p3.html", preview_square_3(sheets))]
    outs = [COVER_PNG] + PREVIEW_PNGS
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, outs)])
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews")


# ---------------------------------------------------------------- checks
EXPECTED_LEDGERS = {("treble", "C4"): 1, ("treble", "A5"): 1, ("bass", "E2"): 1, ("bass", "C4"): 1}


LARGE_CLOSED = 4000.0   # pt^2: a closed area this big (cut off from the rest of its space by outline at most 5 pt wide) must hold its own symbol


def _entry_points(r, bw, bh):
    """Centres of every symbol / letter / name of a region, as shapely points."""
    from shapely.geometry import Point
    pts = [Point(cx, cy) for cx, cy, _ in r["symbols"]]
    pts += [Point(e["cx"], e["cy"]) for e in r["extras"]]
    return pts


def unmarked_closed_areas(r, bw, bh):
    """Large closed parts of a space (the space eroded by 2.5 pt falls into separate pieces, i.e. a shape outlined on all
    sides or joined to the rest only through a gap of 5 pt or less) that hold none of the space's symbols, letters or names.
    This is what the strawberry leaf was: part of the blue background, outlined, with its symbol elsewhere."""
    from regions import explode
    pts = _entry_points(r, bw, bh)
    out = []
    for c in explode(r["poly"].buffer(-2.5)):
        if c.area >= LARGE_CLOSED and not any(c.buffer(2.6).contains(p) for p in pts):
            out.append(c)
    return out


def verify_data(sheets):
    errs = []
    for sh in sheets:
        tag = f"{sh.level}/{sh.slug}"
        cols = {r["color"] for r in sh.regions}
        if len(cols) > 5:
            errs.append(f"{tag}: {len(cols)} colours (max 5)")
        if set(sh.key) != cols:
            errs.append(f"{tag}: key colours {sorted(sh.key)} != picture colours {sorted(cols)}")
        if len(set(sh.key.values())) != len(sh.key):
            errs.append(f"{tag}: key is not one-to-one")
        for c in sh.key:
            if c not in COLORS:
                errs.append(f"{tag}: unknown colour {c}")
        used = set()
        bw, bh = box_for(sh.level)
        boxes = []
        for r in sh.regions:
            n_sym = len(r["symbols"]) + len(r["extras"])
            if n_sym != 1:
                errs.append(f"{tag}: region {r['id']} ({r['color']}, {r['poly'].area:.0f}pt2) has {n_sym} symbols/letters, expected exactly 1")
            for c in unmarked_closed_areas(r, bw, bh):
                x0, y0, x1, y1 = c.bounds
                errs.append(f"{tag}: region {r['id']} has a closed area of {c.area:.0f}pt2 at ({x0:.0f},{y0:.0f})-({x1:.0f},{y1:.0f}) with no symbol, letter or name")
            for cx, cy, sym in r["symbols"]:
                cls = sh.symbol_class(sym)
                used.add(cls)
                if cls not in sh.inverse():
                    errs.append(f"{tag}: region {r['id']} symbol {sym} is not in the key")
                elif sh.inverse()[cls] != r["color"]:
                    errs.append(f"{tag}: region {r['id']} symbol {sym} maps to {sh.inverse()[cls]}, picture says {r['color']}")
                b = sbox(cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2)
                inner = sbox(cx - bw / 2 + MARGIN, cy - bh / 2 + MARGIN, cx + bw / 2 - MARGIN, cy + bh / 2 - MARGIN)
                if b.difference(r["poly"]).area > 0.01:      # float tolerance: a box that exactly touches its region edge may spill by ~0.001 pt2
                    errs.append(f"{tag}: region {r['id']} symbol box spills outside its region")
                if inner.intersects(sh.ink):
                    errs.append(f"{tag}: region {r['id']} symbol overlaps printed detail")
                cl = FIELD[sh.slug].clearance(inner)
                if cl < CLEAR_MIN:
                    errs.append(f"{tag}: region {r['id']} symbol is {cl:.2f}pt from printed ink (min {CLEAR_MIN})")
                if any(b.intersects(o) for o in boxes):
                    errs.append(f"{tag}: region {r['id']} symbol overlaps another symbol")
                boxes.append(b)
                if sh.level == "A":
                    if sym not in N.RHYTHM:
                        errs.append(f"{tag}: unknown rhythm {sym}")
                else:
                    clef = LEVELS[sh.level]["kind"]
                    if sym not in N.CLEFS[clef]["range"]:
                        errs.append(f"{tag}: {sym} outside {clef} range")
                    st = N.step(sym, clef)
                    mid = N.step({"treble": "B4", "bass": "D3"}[clef], clef)
                    if N.stem_up(st) != (st < mid):
                        errs.append(f"{tag}: stem direction wrong for {sym}")
                    if len(N.ledger_steps(st)) != EXPECTED_LEDGERS.get((clef, sym), 0):
                        errs.append(f"{tag}: ledger lines wrong for {sym}")
            for e in r["extras"]:
                used.add(e["key"])
                if e["key"] not in sh.inverse():
                    errs.append(f"{tag}: region {r['id']} small-space entry {e['key']} is not in the key")
                elif sh.inverse()[e["key"]] != r["color"]:
                    errs.append(f"{tag}: region {r['id']} small-space entry {e['key']} maps to {sh.inverse()[e['key']]}, picture says {r['color']}")
                if e["kind"] == "label":
                    want = N.LETTERS if sh.level != "A" else None
                    if sh.level == "A":
                        if e["text"] not in (RHYTHM_WORD[e["key"]], RHYTHM_INITIAL[e["key"]]):
                            errs.append(f"{tag}: region {r['id']} label {e['text']} is not the key's name for {e['key']}")
                    elif e["text"] != e["key"] or e["text"] not in want:
                        errs.append(f"{tag}: region {r['id']} letter {e['text']} is not the key letter {e['key']}")
                    if e["size"] < LABEL_MIN - 1e-6:
                        errs.append(f"{tag}: region {r['id']} label is only {e['size']:.1f}pt")
                    bx = label_box(e)
                else:
                    if sh.level != "A" or e["s"] < GLYPH_MIN_S - 1e-6:
                        errs.append(f"{tag}: region {r['id']} shrunk symbol not allowed here")
                    bx = glyph_box(e)
                if not bx.buffer(0.5).within(r["poly"]):
                    errs.append(f"{tag}: region {r['id']} letter/name does not fit inside its region")
                if bx.intersects(sh.ink):
                    errs.append(f"{tag}: region {r['id']} letter/name overlaps printed detail")
                cl = FIELD[sh.slug].clearance(bx)
                if cl < CLEAR_MIN:
                    errs.append(f"{tag}: region {r['id']} letter/name '{e.get('text', e['key'])}' is {cl:.2f}pt from printed ink (min {CLEAR_MIN})")
                if any(bx.intersects(o) for o in boxes):
                    errs.append(f"{tag}: region {r['id']} letter/name overlaps another symbol")
                boxes.append(bx)
            if sh.answer_color(r) != r["color"]:
                errs.append(f"{tag}: answer key colour for region {r['id']} disagrees with the picture")
        if used != set(sh.key.values()):
            errs.append(f"{tag}: key entries never used: {set(sh.key.values()) - used}")
    # the regions are the JSON spaces: same count (minus slivers printed as ink), same colour (plus the leaf recolour)
    from shapely import wkt as _wkt
    for slug, _, _ in PICTURES:
        src = {r["id"]: r for r in __import__("pictures").source_regions(next(f for sl, _t, f in __import__("pictures")._FILES if sl == slug), slug)[0]}
        kept = {i: r for i, r in src.items() if r["area"] >= MIN_SPACE and i not in DROPPED.get(slug, [])}
        for sh in (x for x in sheets if x.slug == slug):
            got = {r["src_id"]: r for r in sh.regions}
            if set(got) != set(kept):
                errs.append(f"{sh.level}/{slug}: regions {sorted(set(kept) ^ set(got))} differ from the JSON")
            for i, r in got.items():
                if i not in kept:
                    continue
                want = RECOLOR.get(slug, {}).get(i, kept[i]["color"])
                if r["color"] != want:
                    errs.append(f"{sh.level}/{slug}: region {i} colour {r['color']}, JSON (with recolour) says {want}")
                want_area = trimmed_area(slug, i) or kept[i]["area"]
                if abs(r["poly"].area - want_area) > 0.02 * want_area + 1:
                    errs.append(f"{sh.level}/{slug}: region {i} shape differs from the JSON")
        for i, c in RECOLOR.get(slug, {}).items():     # a recoloured leaf must not share its colour with a neighbour
            me = _wkt.loads(src[i]["wkt"])
            for j, r in kept.items():
                if j != i and me.distance(_wkt.loads(r["wkt"])) < 10 and RECOLOR.get(slug, {}).get(j, r["color"]) == c:
                    errs.append(f"{slug}: recoloured region {i} ({c}) touches region {j} of the same colour")
    # same pictures and region sets across levels
    for slug, _, _ in PICTURES:
        ids = {tuple(r["id"] for r in s.regions) for s in sheets if s.slug == slug}
        if len(ids) != 1:
            errs.append(f"{slug}: levels disagree on regions")
    # clef sanity: staff positions of reference pitches
    for clef, pitch, want in [("treble", "E4", 0), ("treble", "B4", 4), ("treble", "F5", 8), ("treble", "G4", 2),
                              ("bass", "G2", 0), ("bass", "D3", 4), ("bass", "A3", 8), ("bass", "F3", 6)]:
        if N.step(pitch, clef) != want:
            errs.append(f"{clef}: {pitch} at step {N.step(pitch, clef)}, expected {want}")
    return errs


def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    rows = []
    for line in out:
        parts = line.split()
        # name type... emb sub uni object ID: emb is the 5th from the end
        rows.append((parts[0], parts[-5]))
    return rows


def verify_files():
    errs = []
    from pypdf import PdfReader
    from PIL import Image
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, os.path.join(TPT, "STYLE.md"), RENDER_JS]:
        if not os.path.exists(p):
            errs.append(f"missing {os.path.relpath(p, TPT)}")
    if errs:
        return errs
    for path, want_pages in ((PDF, 3 + 54 + 1), (PREVIEW_PDF, 4)):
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
        names = " ".join(n for n, _ in fonts)
        for fam in ("Bravura", "Oswald", "SourceSans3"):
            if fam.lower() not in names.lower().replace(" ", ""):
                errs.append(f"{os.path.basename(path)}: {fam} not found in PDF fonts")
    txt = " ".join(PdfReader(PREVIEW_PDF).pages[i].extract_text() for i in range(4))
    if txt.count("PREVIEW") < 4:
        errs.append("preview PDF: watermark missing on some pages")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        if Image.open(p).size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000")
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    elif len(m.group(1).strip()) > 80:
        errs.append(f"UPLOAD.md: title is {len(m.group(1).strip())} chars (max 80)")
    pics = re.search(r"^PICTURES: (.+)$", up, re.M)
    if not pics:
        errs.append("UPLOAD.md: PICTURES line not found")
    else:
        for _, title, _ in PICTURES:
            if title.lower() not in pics.group(1).lower():
                errs.append(f"UPLOAD.md: picture '{title}' missing from the PICTURES line")
    for need in ("", "$4.50", "Food Color by Note", "Color by Note Growing Bundle"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    return errs


def verify_cover():
    errs = []
    hero, mock = cover_boxes()
    if mock[0] < hero[2] + 20:
        errs.append(f"cover: tilted mini worksheet ({mock[0]:.0f}) is closer than 20 px to the hero card (right edge {hero[2]:.0f})")
    if not (mock[1] >= PANEL[0] + 20 and mock[3] <= PANEL[1] - 20 and mock[2] <= 1000 - 20):
        errs.append(f"cover: mini worksheet {tuple(round(v) for v in mock)} lacks 20 px padding inside the panel {PANEL}")
    if not (hero[3] <= PANEL[1] - 20 and hero[1] >= PANEL[0] + 20):
        errs.append("cover: hero card lacks padding inside the panel")
    return errs


def check():
    sheets = make_sheets()
    errs = verify_data(sheets) + verify_cover()
    n_regions = sum(len(s.regions) for s in sheets)
    n_syms = sum(len(r["symbols"]) for s in sheets for r in s.regions)
    n_lets = sum(len(r["extras"]) for s in sheets for r in s.regions)
    errs += verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs))
        sys.exit(1)
    print(f"CHECK OK: {len(sheets)} worksheets + {len(sheets)} answer keys, {n_regions} regions, {n_syms} symbols + {n_lets} letters/names (one per region, inside it, key colour = JSON colour); "
          f"every symbol maps to its region's key colour; answer keys derived from printed symbols; "
          f"PDF {3 + 54 + 1} Letter pages, preview 4 pages, fonts embedded; images 2000x2000; UPLOAD.md ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
