#!/usr/bin/env python3
"""Treble Clef Note Name Task Cards with Scoot (TpT 149): build the resource and verify it.

    python3 gen.py            build everything (PDFs, PNGs, UPLOAD.md, tpt.json, art/hero.png) into this folder
    python3 gen.py --check    verify notes, keys, card uniqueness, layout, fonts, files

Grades 2-5. 48 task cards, 8 per page with cut lines, in three bands of 16:

    Band 1  LINES   the five line notes E4 G4 B4 D5 F5 (5 one-note multiple-choice cards, 11 two-note write-the-names cards)
    Band 2  SPACES  the four space notes F4 A4 C5 E5 (4 one-note multiple-choice cards, all 12 two-note write-the-names cards)
    Band 3  MIXED   lines, spaces and the notes just outside the staff, C4 (ledger line) to A5 (ledger line)
                    (4 one-note multiple-choice cards, 12 three-note write-the-names cards)

Plus teacher notes, scoot directions, a student reference page, three record sheets, an answer key and terms.

Accuracy: every staff is drawn to SVG with Bravura. --check parses the drawn SVG of every card back (staff lines, treble
clef on the G line, notehead height, ledger lines, stem side and direction) and turns each notehead into a pitch from
the geometry alone. That must equal the card's answer, the record-sheet row count and the answer-key text in the PDF.
Notation uses Bravura (SMuFL) through item 001's notation.py. Hero art is drawn in code (a fan of task cards).
"""
import importlib.util
import json
import os
import random
import re
import subprocess
import sys
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(TPT, rel))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


N = _load("notation001", "001-halloween-color-by-note/notation.py")

FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
ART = os.path.join(HERE, "art")
HERO_PNG = os.path.join(ART, "hero.png")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "treble-clef-note-name-task-cards"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#2E8B6E"          # this product's single accent (music-room green)
TINT = "#DDF0E8"
TITLE = "Treble Clef Task Cards"
LISTING_TITLE = "Treble Clef Note Name Task Cards | 48 Cards, Scoot Game | Music Gr 2-5"
PRICE = "4.50"
TAGS = ["Task Cards", "Games", "Activities", "Printables", "Flash Cards", "Worksheets"]
SUBJECTS = ["Music"]
GRADES = ["2nd-grade", "3rd-grade", "4th-grade", "5th-grade"]

# ---------------------------------------------------------------- pages
P_COVER, P_TEACH, P_SCOOT, P_REF = 1, 2, 3, 4
P_CARDS = [5, 6, 7, 8, 9, 10]          # two pages per band, 8 cards each
P_REC = [11, 12, 13]
P_KEY, P_TERMS = 14, 15
TOTAL_PAGES = P_TERMS
PAGE_KEYS = {
    P_COVER: "TASK CARDS", P_TEACH: "Teacher Notes", P_SCOOT: "How to play scoot", P_REF: "Student Reference",
    P_CARDS[0]: "Cards 1–8", P_CARDS[1]: "Cards 9–16", P_CARDS[2]: "Cards 17–24", P_CARDS[3]: "Cards 25–32",
    P_CARDS[4]: "Cards 33–40", P_CARDS[5]: "Cards 41–48",
    P_REC[0]: "Record Sheet 1", P_REC[1]: "Record Sheet 2", P_REC[2]: "Record Sheet 3", P_KEY: "Answer Key", P_TERMS: "Terms of Use",
}
PREVIEW_PICKS = [P_SCOOT, P_CARDS[0], P_CARDS[5], P_REC[0]]
BANDS = [("LINES", "Level 1", "Lines only", 1, 16), ("SPACES", "Level 2", "Spaces only", 17, 32), ("MIXED", "Level 3", "Lines, spaces and beyond", 33, 48)]

# ---------------------------------------------------------------- the content
LINE_NOTES = ["E4", "G4", "B4", "D5", "F5"]
SPACE_NOTES = ["F4", "A4", "C5", "E5"]
OUTSIDE_NOTES = ["C4", "D4", "G5", "A5"]          # Level 3 single cards: below and above the staff
FULL_RANGE = ["C4", "D4", "E4", "F4", "G4", "A4", "B4", "C5", "D5", "E5", "F5", "G5", "A5"]
LETTERS = "CDEFGAB"


def pitch_from_step(step):
    """Independent of notation.py: the bottom treble line is E4, and each half-space is one letter up."""
    k = LETTERS.index("E") + step
    return f"{LETTERS[k % 7]}{4 + k // 7}"


def staff_step(p):
    return (int(p[1:]) * 7 + LETTERS.index(p[0])) - (4 * 7 + LETTERS.index("E"))


def is_line(p):
    st = staff_step(p)
    return 0 <= st <= 8 and st % 2 == 0


def is_space(p):
    st = staff_step(p)
    return 0 <= st <= 8 and st % 2 == 1


def make_cards():
    rnd = random.Random(149149)
    cards = []          # (band, kind, pitches, choices)

    def singles(band, pool):
        order = pool[:]
        rnd.shuffle(order)
        return [(band, "choose", [p]) for p in order]

    def pairs(band, pool, count):
        allp = [[a, b] for a in pool for b in pool if a != b]
        rnd.shuffle(allp)
        return [(band, "write", p) for p in allp[:count]]

    b1 = singles(1, LINE_NOTES) + pairs(1, LINE_NOTES, 11)
    b2 = singles(2, SPACE_NOTES) + pairs(2, SPACE_NOTES, 12)
    seen = set()
    triples = []
    while len(triples) < 12:
        t = rnd.sample(FULL_RANGE, 3)
        key = tuple(sorted(t))
        if key in seen:
            continue
        if not (any(is_line(p) for p in t) and any(is_space(p) for p in t)):
            continue
        seen.add(key)
        triples.append(t)
    # every pitch of C4..A5 must appear somewhere in Level 3
    while True:
        used = set(OUTSIDE_NOTES) | {p for t in triples for p in t}
        if used == set(FULL_RANGE):
            break
        triples = []
        seen = set()
        while len(triples) < 12:
            t = rnd.sample(FULL_RANGE, 3)
            key = tuple(sorted(t))
            if key in seen or not (any(is_line(p) for p in t) and any(is_space(p) for p in t)):
                continue
            seen.add(key)
            triples.append(t)
    b3 = singles(3, OUTSIDE_NOTES) + [(3, "write", t) for t in triples]
    # shuffle inside each band so single and multi-note cards mix (but no band mixing)
    for b in (b1, b2, b3):
        rnd.shuffle(b)
    allc = b1 + b2 + b3
    # multiple-choice options: the answer, one neighbour letter and one letter two steps away, answer spot rotated
    spots = [0, 1, 2] * 6
    rnd.shuffle(spots)
    si = 0
    out = []
    for band, kind, ps in allc:
        ch = None
        if kind == "choose":
            i = LETTERS.index(ps[0][0])
            near = [LETTERS[(i + rnd.choice([-1, 1])) % 7]]
            far = LETTERS[(i + rnd.choice([-2, 2])) % 7]
            ch = near + [far]
            rnd.shuffle(ch)
            ch.insert(spots[si], ps[0][0])
            si += 1
        out.append({"band": band, "kind": kind, "pitches": ps, "choices": ch})
    for n, c in enumerate(out, 1):
        c["n"] = n
    return out


CARDS = make_cards()


def answer(c):
    return " ".join(p[0] for p in c["pitches"])


# ---------------------------------------------------------------- notation
S_CARD = 7.0


def staff_svg(pitches, x0, yb, s, length, head="quarter", start=4.1, labels=None, label_fill=ACCENT, numbers=False, color="#000"):
    """A treble staff (clef + notes) with its bottom line at yb. Returns (svg, note centre xs)."""
    out = []
    for i in range(5):
        y = yb - i * s
        out.append(f'<line x1="{x0:.2f}" y1="{y:.2f}" x2="{x0 + length:.2f}" y2="{y:.2f}" stroke="#000" '
                   f'stroke-width="{N.STAFF_W * s:.2f}"/>')
    out.append(N.glyph("gClef", x0 + 0.25 * s, yb - s, s))
    area0 = x0 + start * s
    area = length - start * s - 0.6 * s
    gap = area / max(1, len(pitches))
    hw = N.GLYPH["noteheadWhole" if head == "whole" else "noteheadBlack"][2][0] * s
    xs = []
    for i, p in enumerate(pitches):
        cx = area0 + gap * (i + 0.5)
        out.append(N.note_svg(p, "treble", cx - hw / 2, yb, s, head))
        xs.append(cx)
        if labels is not None:
            out.append(f'<text x="{cx:.2f}" y="{yb + 4.6 * s:.2f}" font-family="Oswald" font-weight="700" font-size="{2.1 * s:.2f}" '
                       f'text-anchor="middle" fill="{label_fill}">{labels[i]}</text>')
        if numbers:
            out.append(f'<text x="{cx:.2f}" y="{yb + 4.3 * s:.2f}" font-family="Oswald" font-weight="500" font-size="{1.55 * s:.2f}" '
                       f'text-anchor="middle" fill="#666">{i + 1}</text>')
    return "".join(out), xs


def svg_wrap(w, h, body, cls="ns", extra=""):
    return (f'<svg class="{cls}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}pt" height="{h}pt" '
            f'style="display:block;overflow:visible" {extra}>{body}</svg>')


def read_staff(svgtxt, s):
    """Parse a staff drawn by staff_svg back into pitches, using only the drawn geometry. Returns (pitches, errors)."""
    errs = []
    lines = [(float(a), float(b), float(c), float(d), w) for a, b, c, d, w in
             re.findall(r'<line x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)" stroke="#000" stroke-width="([\d.]+)"/>', svgtxt)]
    staff = sorted({round(l[1], 2) for l in lines if l[4] == f"{N.STAFF_W * s:.2f}" and abs(l[1] - l[3]) < 0.01})
    if len(staff) != 5:
        return None, [f"found {len(staff)} staff lines"]
    gaps = [staff[i + 1] - staff[i] for i in range(4)]
    sp = sum(gaps) / 4
    if max(gaps) - min(gaps) > 0.05:
        errs.append("staff lines unevenly spaced")
    yb = staff[-1]
    clefs = re.findall(r'<text x="([-\d.]+)" y="([-\d.]+)" font-family="Bravura" font-size="([\d.]+)" fill="[^"]+">&#xE050;</text>', svgtxt)
    if len(clefs) != 1 or abs(float(clefs[0][1]) - (yb - sp)) > 0.05:
        errs.append("treble clef is not sitting on the G line (line 2)")
    elif abs(float(clefs[0][2]) - 4 * sp) > 0.05:
        errs.append("treble clef is the wrong size")
    if any(g in svgtxt for g in ("&#xE062;", "&#xE05C;")):
        errs.append("a non-treble clef is drawn")
    heads = [(float(x), float(y), g) for x, y, g in
             re.findall(r'<text x="([-\d.]+)" y="([-\d.]+)" font-family="Bravura" font-size="[\d.]+" fill="[^"]+">&#x(E0A4|E0A2);</text>', svgtxt)]
    heads.sort()
    ledgers = [l for l in lines if l[4] == f"{N.LEDGER_W * s:.2f}"]
    stems = [l for l in lines if l[4] == f"{N.STEM_W * s:.2f}"]
    pitches = []
    for hx, hy, g in heads:
        st = (yb - hy) / (sp / 2)
        if abs(st - round(st)) > 0.02:
            errs.append(f"notehead at y={hy} is between a line and a space")
        st = round(st)
        p = pitch_from_step(st)
        pitches.append(p)
        hw = (1.18 if g == "E0A4" else 1.688) * sp
        mine = sorted(round((yb - l[1]) / (sp / 2)) for l in ledgers if l[0] < hx + hw / 2 < l[2])
        want = sorted(list(range(-2, st - 1, -2)) if st <= -2 else list(range(10, st + 1, 2)) if st >= 10 else [])
        if mine != want:
            errs.append(f"{p}: ledger lines at steps {mine}, should be {want}")
        for l in ledgers:
            if l[0] < hx + hw / 2 < l[2] and not (l[0] < hx and l[2] > hx + hw):
                errs.append(f"{p}: ledger line does not run past both sides of the head")
        if g == "E0A4":
            st_lines = [l for l in stems if hx - 0.3 < l[0] < hx + hw + 0.3]
            if len(st_lines) != 1:
                errs.append(f"{p}: {len(st_lines)} stems")
            else:
                l = st_lines[0]
                up = min(l[1], l[3]) < hy - sp
                if up != (st < 4):
                    errs.append(f"{p}: stem {'up' if up else 'down'}; notes below the middle line take stems up, the others down")
                if abs(abs(l[1] - l[3]) - 3.5 * sp) > 0.6 * sp:
                    errs.append(f"{p}: stem length off")
                if (up and abs(l[0] - (hx + hw)) > 0.15 * sp) or ((not up) and abs(l[0] - hx) > 0.15 * sp):
                    errs.append(f"{p}: stem on the wrong side of the notehead")
        else:
            if any(hx - 0.3 < l[0] < hx + hw + 0.3 for l in stems):
                errs.append(f"{p}: a whole note has a stem")
    return pitches, errs


# ---------------------------------------------------------------- html scaffolding
def font_css(rel=None):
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
.h { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .01em; line-height: 1; }
.top .t { font-size: 25pt; }
.top .t small { display: block; font-family: 'Oswald'; font-weight: 300; text-transform: none; font-size: 12pt; letter-spacing: 0; margin-top: 4pt; }
.tag { text-align: right; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag .lv.ak { background: ACCENT; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.name { display: flex; gap: 18pt; font-size: 12pt; margin: 9pt 0 5pt; align-items: flex-end; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.6in; }
.main { flex: 1; display: flex; flex-direction: column; min-height: 0; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; margin-top: 6pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13.5pt; margin: 10pt 0 4pt; letter-spacing: .02em; }
.doc h2 .acc { color: ACCENT; }
.doc p, .doc li { font-size: 10.6pt; line-height: 1.32; margin: 0 0 4pt; }
.doc ul, .doc ol { margin: 0 0 4pt; padding-left: 15pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 6pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 10pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 2.4pt 5pt; text-align: left; vertical-align: middle; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; letter-spacing: .04em; }
.cols { display: flex; gap: 22pt; }
.cols > div { flex: 1; min-width: 0; }
.small { font-size: 9pt !important; color: #333; }
.box { border: 1.4pt solid #000; border-radius: 8pt; padding: 8pt 11pt; margin-bottom: 8pt; }
.box h2 { margin-top: 0 !important; }
.steps { display: flex; flex-direction: column; gap: 8pt; margin-top: 4pt; }
.step { display: flex; gap: 11pt; align-items: flex-start; border: 1.4pt solid #000; border-radius: 8pt; padding: 7pt 11pt; }
.step .num { flex: 0 0 26pt; height: 26pt; border-radius: 50%; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt;
             text-align: center; line-height: 27pt; }
.step p { margin: 0 !important; font-size: 10.6pt; line-height: 1.3; }
.step b.t { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .02em; font-size: 12pt; display: block; margin-bottom: 1pt; }
/* cards */
.cg { flex: 1; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: repeat(4, 1fr); margin-top: 8pt; border-top: .9pt dashed #444; border-left: .9pt dashed #444; min-height: 0; }
.card { border-right: .9pt dashed #444; border-bottom: .9pt dashed #444; padding: 8pt 9pt 7pt; position: relative; display: flex; flex-direction: column; min-height: 0; overflow: hidden; }
.card .row { display: flex; justify-content: space-between; align-items: center; }
.card .cn { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 13pt; padding: 1pt 8pt 2pt; border-radius: 4pt; letter-spacing: .03em; }
.card .bd { font-family: 'Oswald'; font-weight: 500; font-size: 9pt; letter-spacing: .14em; color: ACCENT; text-transform: uppercase; }
.card .stf { flex: 1; display: flex; align-items: center; justify-content: center; min-height: 0; }
.card .ask { display: flex; align-items: center; justify-content: center; gap: 9pt; font-size: 10.5pt; font-weight: 600; }
.card .ask .ch { display: inline-block; min-width: 27pt; text-align: center; border: 1.5pt solid #000; border-radius: 14pt; font-family: 'Oswald'; font-weight: 700;
                 font-size: 14pt; padding: 1pt 6pt 2pt; line-height: 1.15; }
.card .ask .q { margin-right: 4pt; }
/* record sheets */
.rg { flex: 1; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: repeat(8, 1fr); column-gap: 18pt; row-gap: 7pt; margin-top: 8pt; min-height: 0; }
.rr { border: 1.4pt solid #000; border-radius: 8pt; display: flex; align-items: center; gap: 9pt; padding: 0 10pt; min-height: 0; }
.rr .cn { flex: 0 0 auto; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 1pt 9pt 2pt; border-radius: 4pt; }
.rr .ab { display: flex; gap: 9pt; flex: 1; justify-content: flex-start; }
.rr .ab span { width: 38pt; height: 38pt; border: 1.4pt solid #000; border-radius: 6pt; }
.rr .hint { font-size: 8.5pt; color: #444; margin-left: auto; text-align: right; line-height: 1.2; }
.score { display: flex; gap: 22pt; font-family: 'Oswald'; font-weight: 500; font-size: 12pt; margin: 8pt 0 0; letter-spacing: .04em; text-transform: uppercase; align-items: flex-end; }
.score span.ln { flex: 0 0 .7in; border-bottom: 1pt solid #000; height: 14pt; }
/* answer key */
.kcols { display: flex; gap: 14pt; margin-top: 6pt; }
.kcols > div { flex: 1; }
.keyt { border-collapse: collapse; width: 100%; table-layout: fixed; }
.keyt th { font-family: 'Oswald'; font-weight: 700; background: #000; color: #fff; text-transform: uppercase; font-size: 11.5pt; padding: 3pt 6pt; letter-spacing: .05em; text-align: left; }
.keyt th small { font-weight: 300; text-transform: none; letter-spacing: 0; font-size: 9.5pt; display: block; }
.keyt td { border-bottom: .8pt solid #bbb; padding: 3.2pt 6pt; font-size: 11pt; }
.keyt td.c { font-family: 'Oswald'; font-weight: 700; width: 30pt; }
.keyt td.a { font-family: 'Oswald'; font-weight: 700; color: ACCENT; font-size: 13.5pt; letter-spacing: .12em; }
.cover { align-items: center; justify-content: space-between; padding: 0.5in 0.6in 0.5in; }
.store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.panel { background: ACCENT; border: 2.2pt solid #000; border-radius: 8pt; width: 100%; display: flex; align-items: center; justify-content: center; overflow: hidden; }
.panel img { width: 100%; display: block; }
.ctitle { text-align: center; }
.ctitle .a { font-family: 'Oswald'; font-weight: 700; font-size: 34pt; line-height: 1; letter-spacing: .02em; }
.ctitle .b { white-space: nowrap; font-family: 'Oswald'; font-weight: 700; font-size: 84pt; line-height: .95; letter-spacing: .01em; }
.ctitle .c { font-family: 'Oswald'; font-weight: 300; font-size: 16pt; margin-top: 8pt; }
.cband { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 14pt;
         letter-spacing: .08em; text-transform: uppercase; padding: 8pt 0 9pt; border-radius: 4pt; }
.cband em { font-style: normal; color: TINTC; }
.sheet { width: 100%; }
""".replace("ACCENT", ACCENT).replace("TINTC", "#7FD1B2")


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}</style></head><body>{"".join(pages)}</body></html>')


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"
WM = '<div class="wm">PREVIEW</div>'
NAME = '<div class="name">Name<span></span>Date<span class="d"></span></div>'


def foot(right):
    return f'<div class="foot"><span>{COPY}</span><span>{right}</span></div>'


def top(sub, tag, tagsub, ak=False):
    return (f'<div class="top"><div class="h t">{escape(TITLE)}<small>{sub}</small></div>'
            f'<div class="tag"><div class="lv{" ak" if ak else ""}">{tag}</div><div class="ln">{tagsub}</div></div></div>')


def nobreak(html):
    parts = re.split(r"(<svg.*?</svg>)", html, flags=re.S)
    return "".join(p if p.startswith("<svg") else re.sub(r"(?<=\d)–(?=\d)", "⁠–⁠", p) for p in parts)


def page(body, wm=False, cls="page"):
    return f'<section class="{cls}">{WM if wm else ""}{nobreak(body)}</section>'


def pgfoot(n, extra=""):
    return foot(f"{extra}Page {n}")


# ---------------------------------------------------------------- cards
CARD_W, CARD_H = 252, 82


def card_html(c):
    s = S_CARD
    body, _ = staff_svg(c["pitches"], 1, 48, s, CARD_W - 2, numbers=(c["kind"] == "write"))
    sv = svg_wrap(CARD_W, CARD_H, body, extra=f'data-card="{c["n"]}" data-s="{s}"')
    band = BANDS[c["band"] - 1][0]
    if c["kind"] == "choose":
        ask = '<div class="ask"><span class="q">Which note name?</span>' + "".join(f'<span class="ch">{x}</span>' for x in c["choices"]) + "</div>"
    else:
        k = len(c["pitches"])
        ask = f'<div class="ask"><span class="q">Write the {k} note names, left to right.</span></div>'
    return (f'<div class="card" data-n="{c["n"]}"><div class="row"><span class="cn">{c["n"]}</span><span class="bd">{band}</span></div>'
            f'<div class="stf">{sv}</div>{ask}</div><!--/card-->')


def cards_page(idx, wm=False):
    pg = P_CARDS[idx]
    band = idx // 2
    first = idx * 8 + 1
    name, lv, desc, lo, hi = BANDS[band]
    cs = [c for c in CARDS if first <= c["n"] <= first + 7]
    body = (top(f"Cards {first}–{first + 7} · cut on the dashed lines", lv, f"{name.title()}: {desc.lower()}")
            + '<div class="main"><div class="cg">' + "".join(card_html(c) for c in cs) + '</div></div>'
            + pgfoot(pg, f"Record sheet on page {P_REC[band]} · Key on page {P_KEY} · "))
    return page(body, wm)


# ---------------------------------------------------------------- record sheets
def record_page(band, wm=False):
    name, lv, desc, lo, hi = BANDS[band]
    cs = [c for c in CARDS if lo <= c["n"] <= hi]
    rows = []
    for c in cs:
        k = len(c["pitches"])
        hint = "write the<br>letter" if c["kind"] == "choose" else f"write {k}<br>letters"
        rows.append(f'<div class="rr" data-n="{c["n"]}" data-k="{k}"><span class="cn">{c["n"]}</span>'
                    f'<span class="ab">{"<span></span>" * k}</span><span class="hint">{hint}</span></div>')
    # two columns, 8 rows each, filled column by column
    left, right = rows[:8], rows[8:]
    grid = "".join(f"{l}{r}" for l, r in zip(left, right))
    body = (top(f"Record Sheet {band + 1} · cards {lo}–{hi}", lv, f"{name.title()}: {desc.lower()}")
            + NAME
            + '<div class="score"><span>I started at card</span><span class="ln"></span><span>My score</span><span class="ln"></span><span>/ 16</span></div>'
            + f'<div class="main"><div class="rg">{grid}</div></div>'
            + pgfoot(P_REC[band], f"Answer key on page {P_KEY} · "))
    return page(body, wm)


# ---------------------------------------------------------------- reference page
def ref_page(wm=False):
    s = 7.0
    full, _ = staff_svg(FULL_RANGE, 1, 56, s, 520, head="whole", start=4.4, labels=[p[0] for p in FULL_RANGE])
    lines, _ = staff_svg(LINE_NOTES, 1, 44, s, 250, head="whole", start=4.4, labels=[p[0] for p in LINE_NOTES])
    spaces, _ = staff_svg(SPACE_NOTES, 1, 44, s, 250, head="whole", start=4.4, labels=[p[0] for p in SPACE_NOTES])
    outside, _ = staff_svg(["C4", "D4", "G5", "A5"], 1, 56, s, 250, head="whole", start=4.4, labels=["C", "D", "G", "A"])
    body = (top("Student Reference · the treble staff from low C to high A", "Reference", "Keep it on your desk")
            + '<div class="doc main">'
            + '<h2 style="margin-top:12pt">All the notes in these task cards <span class="acc">·</span> C4 to A5</h2>'
            + svg_wrap(522, 100, full, extra='data-ref="full" data-s="7.0"')
            + '<div class="cols" style="margin-top:6pt"><div>'
            + '<h2>Line notes <span class="acc">·</span> E G B D F</h2>'
            + svg_wrap(252, 88, lines, extra='data-ref="lines" data-s="7.0"')
            + '<p style="margin-top:4pt"><b>Every Good Boy Does Fine</b> gives the letters from the bottom line to the top line.</p>'
            + '</div><div>'
            + '<h2>Space notes <span class="acc">·</span> F A C E</h2>'
            + svg_wrap(252, 88, spaces, extra='data-ref="spaces" data-s="7.0"')
            + '<p style="margin-top:4pt">The spaces spell <b>FACE</b>, from the bottom space to the top space.</p>'
            + '</div></div>'
            + '<div class="cols" style="margin-top:2pt"><div>'
            + '<h2>Below and above the staff</h2>'
            + svg_wrap(252, 100, outside, extra='data-ref="outside" data-s="7.0"')
            + '</div><div>'
            + '<div class="box" style="margin-top:24pt"><p style="margin:0">C is on a short <b>ledger line</b> below the staff (middle C). D sits in the space under the bottom line. '
            'G sits in the space above the top line. A is on a ledger line above the staff.</p></div>'
            + '</div></div>'
            + '<h2>Three things to remember</h2><ul>'
            + '<li>Read the staff from the bottom up: the letters go <b>A B C D E F G</b> and then start again on A.</li>'
            + '<li>A note on a line has the line through its middle. A note in a space sits between two lines.</li>'
            + '<li>The note names are only letters. These cards have no sharps or flats.</li></ul>'
            + '</div>' + pgfoot(P_REF))
    return page(body, wm, "page doc")


# ---------------------------------------------------------------- teacher pages
def teacher_page(wm=False):
    body = (top("Teacher notes", "Teacher", "Read me first")
            + '<div class="doc main"><h2 style="margin-top:10pt">What this is</h2>'
            '<p>A set of <b>48 treble clef task cards</b> for grades 2–5 with a three-level path: lines only, spaces only, then lines, spaces and the notes just outside the staff. '
            'Each card is a drawn staff with one, two or three notes. Students name the notes on a record sheet, and the set plays well as a <b>scoot game</b> (page ' + str(P_SCOOT) + ') or at a station or center. '
            'No device or instrument is needed.</p>'
            '<h2>The three levels</h2>'
            '<table><tr><th>Level</th><th>Cards</th><th>Notes</th><th>How students answer</th></tr>'
            '<tr><td><b>1 · Lines</b></td><td>1–16</td><td>E G B D F (the five lines)</td><td>5 cards with 3 letter choices; 11 cards with 2 notes to name</td></tr>'
            '<tr><td><b>2 · Spaces</b></td><td>17–32</td><td>F A C E (the four spaces)</td><td>4 cards with 3 letter choices; 12 cards with 2 notes to name</td></tr>'
            '<tr><td><b>3 · Mixed</b></td><td>33–48</td><td>C4 to A5: lines, spaces, and notes on ledger lines and just outside the staff</td><td>4 cards with 3 letter choices; 12 cards with 3 notes to name</td></tr></table>'
            '<p class="small">Grade guide: grade 2 starts with Levels 1 and 2 (cards 1–32); grades 3–5 use all three. Cards 33–48 use middle C on a ledger line below the staff and A on a ledger line above it.</p>'
            '<h2>What is in the file</h2>'
            '<table><tr><th>Pages</th><th>What</th></tr>'
            f'<tr><td>{P_TEACH}–{P_SCOOT}</td><td>Teacher notes and scoot directions</td></tr>'
            f'<tr><td>{P_REF}</td><td>Student reference: the treble staff from C to A, line and space notes, ledger lines</td></tr>'
            f'<tr><td>{P_CARDS[0]}–{P_CARDS[-1]}</td><td>48 task cards, 8 per page with cut lines and card numbers (2 pages per level)</td></tr>'
            f'<tr><td>{P_REC[0]}–{P_REC[-1]}</td><td>3 record sheets, one per level</td></tr>'
            f'<tr><td>{P_KEY}</td><td>Answer key for all 48 cards</td></tr>'
            f'<tr><td>{P_TERMS}</td><td>Terms of use and credits</td></tr></table>'
            '<h2 style="margin-top:6pt">Get ready</h2><ul>'
            '<li>Print pages ' + f'{P_CARDS[0]}–{P_CARDS[-1]}' + ' on white or colored card stock and cut on the dashed lines. Laminate if you want to use them again and again.</li>'
            '<li>Print one record sheet for each student for each level you use (pages ' + f'{P_REC[0]}–{P_REC[-1]}' + '). Print the answer key (page ' + str(P_KEY) + ') for yourself or for self-checking.</li>'
            '<li>Print the reference page (page ' + str(P_REF) + ') for desks or the wall.</li></ul>'
            '<h2>Good to know</h2><p class="small">Notes are written on the treble clef with stems up below the middle line and down on or above it, as in standard notation. '
            'There are no sharps, flats or key signatures, and no rhythm reading is needed (every note is a quarter note). '
            'Skills: naming the lines and spaces of the treble staff and notes just outside it. This supports the Performing strand of the National Core Arts Standards for music '
            '(for example MU:Pr4.2); please match the skills to your own curriculum. No songs, lyrics or copyrighted characters are used.</p>'
            '</div>' + pgfoot(P_TEACH))
    return page(body, wm, "page doc")


def scoot_page(wm=False):
    body = (top("How to play scoot", "Scoot", "A moving game for the whole class")
            + '<div class="doc main"><p style="margin-top:8pt;font-size:11pt">In scoot, every student starts at a different task card, answers it, and moves to the next one when the teacher calls “Scoot!” '
            'The class works through the whole set without anyone waiting in line.</p>'
            '<div class="steps">'
            '<div class="step"><span class="num">1</span><div><b class="t">Set up the room</b><p>Put one card on each desk or table spot, face up, in number order around the room. '
            'Use cards 1–16 for up to 16 students, add cards 17–32 for up to 32, and use all 48 for up to 48. A card has its number in the black box at the top.</p></div></div>'
            '<div class="step"><span class="num">2</span><div><b class="t">Hand out the record sheets</b><p>Give each student the matching record sheet and a pencil. '
            'Students stand or sit at a card, write their name, and write “I started at card ___.”</p></div></div>'
            '<div class="step"><span class="num">3</span><div><b class="t">Answer, then scoot</b><p>Students read the card and write the letter names in the row with the same number on their record sheet. '
            'Cards with three letter choices need one letter; the other cards need the note names from left to right. '
            'After the time is up, call “Scoot!” and everyone moves to the next card in number order.</p></div></div>'
            '<div class="step"><span class="num">4</span><div><b class="t">Finish and check</b><p>The game ends when every student is back at the card they started on. '
            'Use the answer key on page ' + str(P_KEY) + ' to check together, or let partners swap sheets and check each other.</p></div></div>'
            '</div>'
            '<div class="cols" style="margin-top:10pt"><div class="box"><h2>Timing</h2><ul style="margin:0">'
            '<li>One-note cards: 30 seconds</li><li>Two-note cards: 45 seconds</li><li>Three-note cards: 60 seconds</li>'
            '<li>Mixed sets: use the longest time or call “Scoot!” when most students are ready.</li></ul></div>'
            '<div class="box"><h2>If the class is not the right size</h2><ul style="margin:0">'
            '<li>More students than cards: pair students and put two at each card.</li>'
            '<li>Fewer students than cards: leave empty seats with their card face down, and students skip them.</li>'
            '<li>Short on time: play with one level at a time.</li></ul></div></div>'
            '<h2>Other ways to use the cards</h2><ul>'
            '<li><b>Station or center:</b> a small group works through 8 or 16 cards with one record sheet each.</li>'
            '<li><b>Walk the wall:</b> tape cards around the room and let students visit them in any order, writing the card number with every answer.</li>'
            '<li><b>Warm-up:</b> show one card on the board for a quick whole-class answer.</li>'
            '<li><b>Quiet reading:</b> the sheets are silent practice. No instrument is needed.</li></ul>'
            '</div>' + pgfoot(P_SCOOT))
    return page(body, wm, "page doc")


# ---------------------------------------------------------------- answer key
def key_page(wm=False):
    cols = []
    for name, lv, desc, lo, hi in BANDS:
        rows = "".join(f'<tr><td class="c">{c["n"]}</td><td class="a">{answer(c)}</td></tr>' for c in CARDS if lo <= c["n"] <= hi)
        cols.append(f'<div><table class="keyt"><tr><th colspan="2">{name}<small>cards {lo}–{hi}</small></th></tr>{rows}</table></div>')
    body = (top("Answer key for all 48 cards", "Key", "Letter names, left to right", ak=True)
            + '<div class="doc main"><div class="kcols">' + "".join(cols) + '</div>'
            '<p class="small" style="margin-top:8pt">For cards with two or three notes, the letters are in order from the left note to the right note. '
            'Accept capital or small letters. For cards with three choices, the answer is the letter of the note shown.</p>'
            '<div class="box" style="margin-top:6pt"><p style="margin:0"><b>Where the notes are.</b> Lines (bottom to top): E G B D F. Spaces (bottom to top): F A C E. '
            'Below and above the staff: C (ledger line below), D (space below the staff), G (space above the staff), A (ledger line above).</p></div>'
            '</div>' + pgfoot(P_KEY))
    return page(body, wm, "page doc")


# ---------------------------------------------------------------- terms
def terms_page(wm=False):
    body = (f'<div class="doc main"><div class="rule"><h1>Terms of Use</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">Thank you for your purchase!</div></div>'
            f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use this resource with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Use the pages with your own students when you have a substitute teacher.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public website, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Please rate this resource</h2><p>If these cards helped your students, please leave a rating on Teachers Pay Teachers: you earn TpT credits for feedback, and it helps other teachers find this resource. '
            f'Follow the {BRAND} store for new music resources.</p>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. If something looks wrong, let me know there and I will fix it.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>The cards, staves, record sheets, answer key and cover art: original work, {BRAND} by {STORE}. No songs are used.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<h2>What is in this file</h2><p>Page 1 cover, pages {P_TEACH}–{P_SCOOT} teacher notes and scoot directions, page {P_REF} student reference, pages {P_CARDS[0]}–{P_CARDS[-1]} the 48 task cards, '
            f'pages {P_REC[0]}–{P_REC[-1]} record sheets, page {P_KEY} answer key, and page {P_TERMS} these terms.</p>'
            + '</div>' + pgfoot(P_TERMS))
    return page(body, wm, "page doc")


# ---------------------------------------------------------------- hero art, drawn in code (a fan of three task cards)
HERO_W, HERO_H = 1600, 900
HERO_STAVES = []          # (svg text, s): read back by --check


def hero_card(cx, cy, w, h, rot, n, band, pitches, s, kind, choices, vis_left, staff_len, label=None):
    """One white task card drawn at (cx, cy) rotated rot degrees. The staff starts at card-local x = vis_left."""
    lx = -w / 2
    ty = -h / 2
    yb = 1.3 * s
    body, _ = staff_svg(pitches, vis_left, yb, s, staff_len, numbers=(kind == "write"))
    HERO_STAVES.append((body, s))
    o = [f'<g transform="translate({cx},{cy}) rotate({rot})">',
         f'<rect x="{lx + 8}" y="{ty + 10}" width="{w}" height="{h}" rx="22" fill="#000" opacity=".25"/>',
         f'<rect x="{lx}" y="{ty}" width="{w}" height="{h}" rx="22" fill="#fff" stroke="#000" stroke-width="7"/>']
    bx = lx + 26
    o.append(f'<rect x="{bx}" y="{ty + 22}" width="{26 + 26 * len(str(n))}" height="46" rx="9" fill="#000"/>')
    o.append(f'<text x="{bx + (26 + 26 * len(str(n))) / 2}" y="{ty + 57}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="34" fill="#fff">{n}</text>')
    bandx = lx + w - 28 if rot <= 0 else lx + w - 28
    o.append(f'<text x="{bandx}" y="{ty + 55}" text-anchor="end" font-family="Oswald" font-weight="500" font-size="24" letter-spacing="3.5" fill="{ACCENT}">{band}</text>')
    o.append(body)
    if kind == "choose":
        px = lx + 26
        o.append(f'<text x="{lx + w / 2}" y="{h / 2 - 98}" text-anchor="middle" font-family="&quot;Source Sans 3&quot;" font-weight="600" font-size="30" fill="#000">Which note name?</text>')
        cw, gapx = 84, 18
        x0 = -(3 * cw + 2 * gapx) / 2
        for i, ch in enumerate(choices):
            o.append(f'<rect x="{x0 + i * (cw + gapx)}" y="{h / 2 - 78}" width="{cw}" height="52" rx="26" fill="#fff" stroke="#000" stroke-width="5"/>')
            o.append(f'<text x="{x0 + i * (cw + gapx) + cw / 2}" y="{h / 2 - 39}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="36" fill="#000">{ch}</text>')
    else:
        o.append(f'<text x="{vis_left}" y="{ty + 104}" text-anchor="start" font-family="&quot;Source Sans 3&quot;" font-weight="600" font-size="26" fill="#000">'
                 f'Name the {len(pitches)} notes.</text>')
    o.append("</g>")
    return "".join(o)


def hero_svg():
    HERO_STAVES.clear()
    back_l = hero_card(305, 478, 530, 410, -6, 24, "SPACES", ["A4", "E5"], 13, "write", None, -265 + 80, 360)
    back_r = hero_card(1295, 478, 530, 410, 6, 41, "MIXED", ["C4", "F4", "A5"], 13, "write", None, -265 + 150, 360)
    front = hero_card(800, 452, 700, 560, 0, 7, "LINES", ["D5"], 24, "choose", ["B", "C", "D"], -300, 600)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {HERO_W} {HERO_H}" width="{HERO_W}" height="{HERO_H}" style="display:block">'
            f'<rect width="{HERO_W}" height="{HERO_H}" fill="{ACCENT}"/>{back_l}{back_r}{front}</svg>')


# ---------------------------------------------------------------- cover
def cover_page():
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div class="panel"><img src="../art/hero.png"></div>'
            f'<div class="ctitle"><div class="a">TREBLE CLEF NOTE NAME</div><div class="b">TASK CARDS</div>'
            f'<div class="c">48 cards · scoot game directions · record sheets · answer key</div></div>'
            f'<div class="cband">Grades 2–5 <em>·</em> 3 levels <em>·</em> {TOTAL_PAGES} pages</div></section>')


PAGE_FUNCS = {P_COVER: lambda wm: cover_page(), P_TEACH: teacher_page, P_SCOOT: scoot_page, P_REF: ref_page,
              P_KEY: key_page, P_TERMS: terms_page}
for _i, _p in enumerate(P_CARDS):
    PAGE_FUNCS[_p] = (lambda i: lambda wm: cards_page(i, wm))(_i)
for _i, _p in enumerate(P_REC):
    PAGE_FUNCS[_p] = (lambda i: lambda wm: record_page(i, wm))(_i)


def full_pages(wm=False):
    return [PAGE_FUNCS[p](wm) for p in range(1, TOTAL_PAGES + 1)]


# ---------------------------------------------------------------- square images (2000 x 2000)
SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 26px; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; }
.sq .band em { font-style: normal; color: #7FD1B2; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; overflow: hidden; }
.shot img { display: block; width: 100%; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 16px; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 19px; margin-top: 2px; }
.rib { position: absolute; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .05em;
       padding: 8px 18px 9px; font-size: 30px; line-height: 1; z-index: 5; }
.panel2 { position: relative; width: 1000px; background: ACCENT; border-top: 3px solid #000; border-bottom: 3px solid #000; display: flex; justify-content: center; align-items: center; overflow: hidden; }
.stepc { display: flex; flex-direction: column; align-items: center; width: 290px; }
.stepc .num { width: 56px; height: 56px; border-radius: 50%; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 34px; text-align: center; line-height: 58px; margin-bottom: 10px; border: 2px solid #000; }
.stepc .cap { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 24px; margin-top: 16px; text-align: center; }
.stepc .cap span { display: block; font-weight: 300; text-transform: none; font-size: 19px; margin-top: 2px; }
.crop { width: 290px; height: 420px; overflow: hidden; background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; }
.crop img { position: absolute; display: block; }
""".replace("ACCENT", ACCENT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'html,body{{margin:0;background:#fff;font-family:"Source Sans 3",sans-serif}}{SQ_CSS}</style></head><body>'
            '<div style="position:absolute;opacity:0"><span style="font-family:\'Source Sans 3\';font-weight:700">x</span><span style="font-family:\'Source Sans 3\';font-style:italic">x</span>'
            '<span style="font-family:\'Source Sans 3\';font-weight:600">x</span><span style="font-family:Bravura">&#xE0A4;</span></div>'
            f'{body}</body></html>')


def cover_square():
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="panel2" style="margin-top:14px;height:566px">'
        f'<img src="../art/hero.png" style="width:1000px;display:block;margin-top:0">'
        f'<div class="rib" style="left:22px;top:18px;transform:rotate(-3deg)">Scoot game</div>'
        f'<div class="rib" style="right:22px;top:18px;transform:rotate(3deg)">Answer key included</div>'
        f'<div style="position:absolute;right:30px;bottom:26px;width:190px;transform:rotate(5deg);z-index:4"><div class="shot" style="box-shadow:5px 5px 0 #000"><img src="pv_cards.png"></div></div></div>'
        f'<div class="hd" style="font-size:58px;margin-top:16px">Treble Clef Note Names</div>'
        f'<div class="hd" style="font-size:156px;margin-top:2px">Task Cards</div>'
        f'<div class="sub" style="font-size:28px;margin-top:6px">48 cards · lines, spaces and ledger notes · record sheets</div>'
        f'<div class="band">Grades 2–5 <em>·</em> 3 levels <em>·</em> {TOTAL_PAGES} pages</div></div>')


def shots_row(imgs, caps, width=290, gap=26):
    cols = "".join(
        f'<div style="width:{width}px;display:flex;flex-direction:column;align-items:center"><div class="shot" style="overflow:hidden"><img src="{imgs[i]}"{' style="filter:blur(5px)"' if caps[i][0] == "Answer key" else ""}></div>'
        f'<div class="lbl">{caps[i][0]}<span>{caps[i][1]}</span></div></div>' for i in range(len(imgs)))
    return f'<div style="display:flex;gap:{gap}px;align-items:flex-start;justify-content:center">{cols}</div>'


def preview_square_1(imgs):
    caps = [("Level 1 · Lines", "Cards 1–16 · E G B D F"), ("Level 2 · Spaces", "Cards 17–32 · F A C E"), ("Level 3 · Mixed", "Cards 33–48 · C to A")]
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:88px;margin-top:24px">48 cards in 3 levels</div>'
        f'<div class="sub" style="font-size:29px;margin-top:10px">Lines first, then spaces, then lines, spaces and ledger notes</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:62px;padding-top:14px">{shots_row(imgs, caps, 304, 20)}'
        f'<div class="sub" style="font-size:26px;margin-top:22px">One note with 3 choices, or 2–3 notes to name</div></div>'
        f'<div class="band">8 cards per page <em>·</em> cut lines <em>·</em> card numbers</div></div>')


def crop_box(img, scale_w, ox, oy):
    return f'<div class="crop"><img src="{img}" style="width:{scale_w}px;left:{-ox}px;top:{-oy}px"></div>'


def preview_square_2(crops):
    caps = [("Put a card at each desk", "Cards are numbered"), ("Fill in the record sheet", "Write the letter names"), ("Scoot to the next number", "Check with the key")]
    cols = "".join(
        f'<div class="stepc"><div class="num">{i + 1}</div>{crops[i]}<div class="cap">{caps[i][0]}<span>{caps[i][1]}</span></div></div>' for i in range(3))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:72px;margin-top:24px">How scoot works</div>'
        f'<div class="sub" style="font-size:29px;margin-top:10px">Directions and timing are on page {P_SCOOT}</div>'
        f'<div style="flex:1;display:flex;gap:28px;align-items:center;padding-top:0;justify-content:center;padding-bottom:62px">{cols}</div>'
        f'<div class="band">Whole class moving <em>·</em> no devices <em>·</em> no instruments</div></div>')


def preview_square_3(imgs):
    caps = [("Record sheet", "One for each level"), ("Answer key", "All 48 cards on one page"), ("Student reference", "Lines, spaces, ledger notes")]
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:26px">Record sheets and answer key</div>'
        f'<div class="sub" style="font-size:28px;margin-top:10px">Everything for the lesson, ready to print</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:62px;padding-top:14px">{shots_row(imgs, caps, 304, 20)}<div class="sub" style="font-size:26px;margin-top:22px">Print one record sheet for each student</div></div>'
        f'<div class="band">{TOTAL_PAGES} pages <em>·</em> teacher notes <em>·</em> terms of use</div></div>')


# ---------------------------------------------------------------- render / build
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


def upload_md():
    desc = f"""Teaching treble clef note names? These 48 printable task cards give grades 2–5 plenty of practice naming the lines, the spaces and the notes just outside the staff, in order from easier to harder. Use them as a scoot game, at a center, or as a whole-class warm-up. Print, cut and go: no device, keyboard or instrument is needed.

The cards come in three levels of 16. Level 1 uses only the five line notes (E G B D F), Level 2 uses only the four space notes (F A C E), and Level 3 mixes lines, spaces and notes below and above the staff, from middle C on its ledger line up to A. Some cards show one note with three letter choices; the others show two or three notes that students name from left to right. Every note is drawn with correct stems and ledger lines, and there are no sharps or flats.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
• Cover (1 page)
• Teacher notes and scoot game directions with timing and ways to use the cards (2 pages)
• Student reference: the treble staff from C to A, line notes, space notes and ledger-line notes (1 page)
• 48 task cards, 8 per page with cut lines and card numbers, 16 per level (6 pages)
• 3 record sheets, one per level, with answer boxes and a score line (3 pages)
• Answer key for all 48 cards (1 page)
• Terms of use and credits, with a note on rating the resource (1 page)

HOW IT WORKS
Put the cards on desks in number order and give each student a record sheet. Students read the card at their desk, write the note names in the row with the same number, and move to the next card when you call “Scoot!” Use cards 1–16 for up to 16 students, add a level for each 16 more. The timing guide, class-size tips and other ways to use the cards (stations, walk the wall, warm-up) are on the scoot page.

• Grades 2–5 (grade 2: start with Levels 1 and 2)
• 48 task cards in 3 levels, with an answer key
• Prints well in black and white; no prep beyond cutting

Part of the Hudson Beat music note-reading line. Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this. Follow the Hudson Beat store for new music resources every week."""
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 149)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`.

**Evergreen.** Not tied to a season; build any time. **How this differs from 006** (Winter Treble Clef Note Names Task Cards, 72 cards, winter theme, clip-card and word-spelling format): 149 is a plain evergreen set of 48 cards in a scoot format with 8-per-page cut lines, one record sheet per level and a scoot directions page. It has no seasonal art or words. It also differs from 103 (bingo) and 113 (worksheets).

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL_PAGES} pages, US Letter portrait.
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

2nd, 3rd, 4th, 5th (`2nd-grade` ... `5th-grade` in tpt.json).

## 4. Subjects and tags

- Subjects: {", ".join(SUBJECTS)}
- Tags: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Page count by section (totals {TOTAL_PAGES})

- Cover: 1
- Teacher notes and scoot directions: 2
- Student reference: 1
- Task cards: 6
- Record sheets: 3
- Answer key: 1
- Terms of use and credits: 1
- Total: {TOTAL_PAGES}

## 6. Standards

None cited by code. The teacher notes name the Performing strand of the National Core Arts Standards for music (for example MU:Pr4.2) and ask teachers to match the skills to their own curriculum.

## 7. Price

**${PRICE}** (paid; {TOTAL_PAGES} pages, under the 20-page tier).

## 8. Preview

Paid. Preview PDF: scoot directions, a Level 1 card page, a Level 3 card page and a blank record sheet, all watermarked.

## 9. Before you click publish

- [ ] Nothing seasonal; evergreen.
- All notation is drawn in code and read back by `gen.py --check`; the answer key is computed from the same data.
- Cover art is a drawing of task cards made in code (no library picture; the music stand is retired).
- Open owner question: logo beside HUDSON BEAT (see tpt/STYLE.md).
"""


def tpt_json():
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS, "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png", "thumb2": "preview-1.png",
                  "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


def build():
    from pypdf import PdfReader, PdfWriter
    from PIL import Image
    os.makedirs(BUILD, exist_ok=True)
    os.makedirs(ART, exist_ok=True)
    hero = write("hero.html", f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}html,body{{margin:0;background:{ACCENT}}}</style></head><body>'
                 f'<div style="position:absolute;opacity:0"><span style="font-family:Oswald;font-weight:700">x</span><span style="font-family:Oswald;font-weight:500">x</span>'
                 f'<span style="font-family:\'Source Sans 3\';font-weight:600">x</span><span style="font-family:Bravura">&#xE0A4;</span></div>{hero_svg()}</body></html>')
    render([{"html": hero, "png": HERO_PNG, "width": HERO_W, "height": HERO_H, "scale": 1}])
    full = write("resource.html", html_doc(full_pages(False), TITLE))
    wmh = write("watermarked.html", html_doc(full_pages(True), "Watermarked"))
    render([{"html": full, "pdf": PDF}, {"html": wmh, "pdf": os.path.join(BUILD, "watermarked.pdf")}])
    rd = PdfReader(os.path.join(BUILD, "watermarked.pdf"))
    w = PdfWriter()
    for p in PREVIEW_PICKS:
        w.add_page(rd.pages[p - 1])
    with open(PREVIEW_PDF, "wb") as f:
        w.write(f)
    for p in (P_SCOOT, P_CARDS[0], P_CARDS[2], P_CARDS[4], P_CARDS[5], P_REC[0], P_KEY, P_REF):
        subprocess.run(["pdftoppm", "-png", "-r", "130", "-f", str(p), "-l", str(p), "-singlefile",
                        os.path.join(BUILD, "watermarked.pdf"), os.path.join(BUILD, f"pg{p}")], check=True)
    for src, dst in ((f"pg{P_CARDS[0]}", "pv_cards"),):
        Image.open(os.path.join(BUILD, src + ".png")).save(os.path.join(BUILD, dst + ".png"))
    # crops for the three "how it works" steps (positions from the 130 dpi page images, 1105 x 1430 px)
    pil = Image.open(os.path.join(BUILD, f"pg{P_CARDS[0]}.png"))
    W = pil.size[0]
    sq = [write("cover.html", cover_square()),
          write("p1.html", preview_square_1([f"pg{P_CARDS[0]}.png", f"pg{P_CARDS[2]}.png", f"pg{P_CARDS[4]}.png"])),
          write("p2.html", preview_square_2([
              crop_box(f"pg{P_CARDS[0]}.png", 630, 311, 100),
              crop_box(f"pg{P_REC[0]}.png", 483, 14, 30),
              crop_box(f"pg{P_KEY}.png", 560, 30, 60)])),
          write("p3.html", preview_square_3([f"pg{P_REC[0]}.png", f"pg{P_KEY}.png", f"pg{P_REF}.png"]))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(), f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, art/hero.png, UPLOAD.md, tpt.json")


# ---------------------------------------------------------------- checks
LAYOUT_JS = r"""
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const out = [];
  for (const f of process.argv.slice(2)) {
    const p = await b.newPage({ viewport: { width: 816, height: 1056 } });
    await p.goto(url.pathToFileURL(f).href, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const r = await p.evaluate(() => {
      const res = [];
      document.querySelectorAll('.page').forEach((pg, i) => {
        const pr = pg.getBoundingClientRect();
        const ft = pg.querySelector('.foot');
        const ftop = ft ? ft.getBoundingClientRect().top : pr.bottom;
        if (pg.scrollHeight > pg.clientHeight + 1) res.push(`page ${i + 1}: content overflows the page`);
        pg.querySelectorAll('*').forEach(el => {
          if (ft && ft.contains(el)) return;
          if (el.closest('.wm') || el.classList.contains('wm')) return;
          if (el.closest('svg') && !el.matches('svg')) return;
          const r = el.getBoundingClientRect();
          if (r.height === 0 || r.width === 0) return;
          if (el.matches('.cover, .cover *')) return;
          if (r.bottom > ftop - 3) res.push(`page ${i + 1}: ${el.tagName}.${el.className && el.className.baseVal !== undefined ? el.className.baseVal : el.className} bottom is ${(r.bottom - ftop).toFixed(1)}px vs the footer rule (needs <= -3)`);
          if (r.right > pr.right - 0.35 * 96 + 0.5 || r.left < pr.left + 0.35 * 96 - 0.5) res.push(`page ${i + 1}: ${el.tagName}.${el.className} too close to the page edge`);
        });
        // every card: its contents stay inside the cell, and the staff never touches the choices row
        pg.querySelectorAll('.card').forEach(cd => {
          const cr = cd.getBoundingClientRect();
          cd.querySelectorAll('*').forEach(e => {
            if (e.closest('svg') && !e.matches('svg')) return;
            const r = e.getBoundingClientRect();
            if (r.bottom > cr.bottom - 3 || r.top < cr.top || r.right > cr.right - 2 || r.left < cr.left) res.push(`page ${i + 1}: card ${cd.dataset.n}: ${e.tagName}.${e.className} leaves the card`);
          });
          const sv = cd.querySelector('svg'), ask = cd.querySelector('.ask'), row = cd.querySelector('.row');
          if (sv && ask && sv.getBoundingClientRect().bottom > ask.getBoundingClientRect().top - 2) res.push(`page ${i + 1}: card ${cd.dataset.n}: staff touches the prompt`);
          if (sv && row && sv.getBoundingClientRect().top < row.getBoundingClientRect().bottom + 1) res.push(`page ${i + 1}: card ${cd.dataset.n}: staff touches the number row`);
        });
        pg.querySelectorAll('td, th').forEach(td => {
          if (td.scrollWidth > td.clientWidth + 1) res.push(`page ${i + 1}: text overflows a table cell: "${td.innerText.trim().slice(0, 30)}"`);
        });
        pg.querySelectorAll('.rr').forEach(rr => {
          const q = rr.getBoundingClientRect();
          rr.querySelectorAll('*').forEach(e => { const r = e.getBoundingClientRect(); if (r.right > q.right - 3 || r.bottom > q.bottom || r.top < q.top) res.push(`page ${i + 1}: record row ${rr.dataset.n}: ${e.className} leaves the row`); });
        });
      });
      return res;
    });
    out.push(...r.map(x => f.split('/').pop() + ': ' + x));
    await p.close();
  }
  await b.close();
  console.log(JSON.stringify(out));
})().catch(e => { console.error(e); process.exit(1); });
"""

COVER_JS = r"""
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 1000 } });
  await p.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => {
    const out = [];
    const items = [...document.querySelectorAll('.rib, .shot, .hd, .sub, .store, .stepc, .lbl')].map(e => [e, e.getBoundingClientRect()]);
    items.forEach(([e, r]) => {
      if (r.left < 14 || r.right > 986) out.push(e.className + ' too close to a side edge');
      if (e.scrollWidth > e.clientWidth + 1 && e.matches('.hd,.sub')) out.push('text clipped: ' + e.innerText);
    });
    const band = document.querySelector('.band').getBoundingClientRect();
    items.forEach(([e, r]) => { if (r.bottom > band.top - 6) out.push((e.className || e.tagName) + ' touches the bottom band'); });
    const ribs = [...document.querySelectorAll('.rib')].map(x => x.getBoundingClientRect());
    for (let i = 0; i < ribs.length; i++) for (let j = i + 1; j < ribs.length; j++) if (!(ribs[i].right < ribs[j].left || ribs[j].right < ribs[i].left)) out.push('ribbons overlap');
    const shot = document.querySelector('.panel2 .shot');
    if (shot) { const s = shot.getBoundingClientRect(); ribs.forEach(q => { if (!(q.right < s.left || q.left > s.right || q.bottom < s.top || q.top > s.bottom)) out.push('a ribbon covers the page mockup'); });
      if (s.bottom > band.top) out.push('mockup runs into the band'); }
    const heads = [...document.querySelectorAll('.hd')].map(e => parseFloat(getComputedStyle(e).fontSize));
    if (document.querySelector('.panel2') && Math.max(...heads) < 120) out.push('big title line is under 12% of the height');
    const hs = [...document.querySelectorAll('.hd')].map(e => e.getBoundingClientRect());
    for (let i = 0; i < hs.length; i++) for (let j = i + 1; j < hs.length; j++) if (!(hs[i].bottom <= hs[j].top + 2 || hs[j].bottom <= hs[i].top + 2)) out.push('title lines overlap');
    return out;
  });
  console.log(JSON.stringify(r));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
"""


def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(p.split()[0], p.split()[-5]) for p in out]


CARD_RE = re.compile(r'<div class="card" data-n="(\d+)">(.*?)<!--/card-->', re.S)
SVG_RE = re.compile(r'<svg class="ns".*?</svg>', re.S)


def verify_data():
    errs = []
    if len(CARDS) != 48:
        errs.append(f"{len(CARDS)} cards, expected 48")
    keys = [tuple(c["pitches"]) for c in CARDS]
    if len(set(keys)) != 48:
        errs.append("duplicate cards: " + str([k for k in set(keys) if keys.count(k) > 1]))
    sets = [(tuple(sorted(c["pitches"])), c["kind"]) for c in CARDS]
    if len({s for s in sets if len(s[0]) == 1}) != len([s for s in sets if len(s[0]) == 1]):
        errs.append("a one-note card is repeated")
    for c in CARDS:
        lo, hi = {1: (1, 16), 2: (17, 32), 3: (33, 48)}[c["band"]]
        if not lo <= c["n"] <= hi:
            errs.append(f"card {c['n']} is in band {c['band']}")
        k = len(c["pitches"])
        want = {(1, "choose"): 1, (1, "write"): 2, (2, "choose"): 1, (2, "write"): 2, (3, "choose"): 1, (3, "write"): 3}[(c["band"], c["kind"])]
        if k != want:
            errs.append(f"card {c['n']}: {k} notes, expected {want}")
        for p in c["pitches"]:
            if p not in FULL_RANGE:
                errs.append(f"card {c['n']}: {p} is outside C4-A5")
            if c["band"] == 1 and not is_line(p):
                errs.append(f"card {c['n']}: {p} is not a line note (Level 1)")
            if c["band"] == 2 and not is_space(p):
                errs.append(f"card {c['n']}: {p} is not a space note (Level 2)")
        if c["band"] == 3 and c["kind"] == "write" and not (any(is_line(p) for p in c["pitches"]) and any(is_space(p) for p in c["pitches"])):
            errs.append(f"card {c['n']}: a mixed card needs a line and a space")
        if c["kind"] == "write" and len(set(c["pitches"])) != len(c["pitches"]):
            errs.append(f"card {c['n']}: repeated note")
        if c["kind"] == "choose":
            ch = c["choices"]
            if len(ch) != 3 or len(set(ch)) != 3 or ch.count(c["pitches"][0][0]) != 1:
                errs.append(f"card {c['n']}: choices {ch} do not hold the answer once")
    for band, (lo, hi) in {1: (1, 16), 2: (17, 32), 3: (33, 48)}.items():
        n1 = sum(1 for c in CARDS if c["band"] == band and c["kind"] == "choose")
        if n1 != {1: 5, 2: 4, 3: 4}[band]:
            errs.append(f"band {band}: {n1} choice cards")
    seen = {p for c in CARDS if c["band"] == 3 for p in c["pitches"]}
    if seen != set(FULL_RANGE):
        errs.append(f"Level 3 misses pitches {sorted(set(FULL_RANGE) - seen)}")
    for band, pool in ((1, LINE_NOTES), (2, SPACE_NOTES)):
        used = {p for c in CARDS if c["band"] == band for p in c["pitches"]}
        if used != set(pool):
            errs.append(f"band {band} does not use every note")
    spots = [c["choices"].index(c["pitches"][0][0]) for c in CARDS if c["kind"] == "choose"]
    if max(spots.count(i) for i in range(3)) > 7:
        errs.append(f"answer spots uneven: {[spots.count(i) for i in range(3)]}")
    return errs


def verify_html():
    errs = []
    html = open(os.path.join(BUILD, "resource.html")).read()
    found = {}
    for n, blk in CARD_RE.findall(html):
        n = int(n)
        sv = SVG_RE.findall(blk)
        if len(sv) != 1:
            errs.append(f"card {n}: {len(sv)} staves")
            continue
        ps, e = read_staff(sv[0], S_CARD)
        errs += [f"card {n}: {x}" for x in e]
        found[n] = ps
        c = CARDS[n - 1]
        if ps != c["pitches"]:
            errs.append(f"card {n}: drawn {ps} but the data says {c['pitches']}")
        m = re.findall(r'<span class="ch">([A-G])</span>', blk)
        if c["kind"] == "choose":
            if m != c["choices"] or m.count(ps[0][0]) != 1 if ps else True:
                errs.append(f"card {n}: printed choices {m} do not match the answer {ps}")
        elif m:
            errs.append(f"card {n}: a write card shows choices")
        if f'<span class="cn">{n}</span>' not in blk:
            errs.append(f"card {n}: number badge missing")
    if sorted(found) != list(range(1, 49)):
        errs.append(f"cards found in the HTML: {len(found)} (need 48 numbered 1-48)")
    if [tuple(found.get(i, [])) for i in range(1, 49)] and len({tuple(v) for v in found.values()}) != 48:
        errs.append("the drawn cards are not all different")
    # record sheets: one row per card, answer boxes = number of notes
    rows = re.findall(r'<div class="rr" data-n="(\d+)" data-k="(\d+)"><span class="cn">\1</span><span class="ab">((?:<span></span>)+)</span>', html)
    if len(rows) != 48:
        errs.append(f"{len(rows)} record rows, expected 48")
    for n, k, boxes in rows:
        if boxes.count("<span></span>") != int(k) or int(k) != len(CARDS[int(n) - 1]["pitches"]):
            errs.append(f"record sheet row {n}: boxes do not match the card")
    # answer key in the html matches the drawn notes
    key = re.findall(r'<td class="c">(\d+)</td><td class="a">([A-G](?: [A-G])*)</td>', html)
    if len(key) != 48:
        errs.append(f"{len(key)} answer-key rows, expected 48")
    for n, a in key:
        want = " ".join(p[0] for p in found.get(int(n), []))
        if a != want:
            errs.append(f"answer key row {n}: '{a}' but the drawn notes read '{want}'")
    # reference page and hero staves
    refs = re.findall(r'<svg class="ns"[^>]*data-ref="(\w+)"[^>]*>(.*?)</svg>', html, re.S)
    want_ref = {"full": FULL_RANGE, "lines": LINE_NOTES, "spaces": SPACE_NOTES, "outside": ["C4", "D4", "G5", "A5"]}
    got = {}
    for name, blk in refs:
        ps, e = read_staff(blk, 7.0)
        errs += [f"reference {name}: {x}" for x in e]
        got[name] = ps
        if ps != want_ref[name]:
            errs.append(f"reference {name}: drawn {ps}, expected {want_ref[name]}")
        labs = re.findall(r'font-weight="700" font-size="[\d.]+" text-anchor="middle" fill="[^"]+">([A-G])</text>', blk)
        if labs != [p[0] for p in want_ref[name]]:
            errs.append(f"reference {name}: labels {labs} do not match the notes")
    if set(got) != set(want_ref):
        errs.append(f"reference staves found: {sorted(got)}")
    hero_svg()
    for body, s in HERO_STAVES:
        ps, e = read_staff(body, s)
        errs += [f"hero staff: {x}" for x in e]
        if not ps:
            errs.append("hero staff: no notes")
    return errs, found


def verify_layout():
    js = os.path.join(BUILD, "layout.js")
    with open(js, "w") as f:
        f.write(LAYOUT_JS)
    files = [os.path.join(BUILD, n) for n in ("resource.html", "watermarked.html")]
    if not all(os.path.exists(x) for x in files):
        return ["build html missing: run gen.py first"]
    r = subprocess.run(["node", js, *files], capture_output=True, text=True, env=node_env())
    if r.returncode != 0:
        return [f"layout script failed: {r.stderr[-300:]}"]
    return json.loads(r.stdout.strip().splitlines()[-1])


def verify_cover_dom():
    js = os.path.join(BUILD, "cover-check.js")
    with open(js, "w") as f:
        f.write(COVER_JS)
    out = []
    for n in ("cover.html", "p1.html", "p2.html", "p3.html"):
        r = subprocess.run(["node", js, os.path.join(BUILD, n)], capture_output=True, text=True, env=node_env())
        if r.returncode != 0:
            return [f"cover check failed: {r.stderr[-300:]}"]
        res = json.loads(r.stdout.strip().splitlines()[-1])
        if n != "cover.html":
            res = [x for x in res if "ribbon" not in x and "mockup" not in x]
        out += [f"{n}: {x}" for x in res]
    return out


def verify_images():
    errs = []
    from PIL import Image
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        name = os.path.basename(p)
        im = Image.open(p).convert("L")
        if im.size != (2000, 2000):
            errs.append(f"{name}: not 2000x2000")
            continue
        px = im.load()
        if sum(1 for x in range(2000) if px[x, 0] < 200):
            errs.append(f"{name}: ink touches the top edge")
        if name == "cover.png":
            continue
        rows = [sum(1 for x in range(0, 2000, 8) if px[x, y] < 200) for y in range(0, 2000, 2)]
        ytop = 2000
        for y in range(1998, 0, -2):
            if rows[y // 2] > 0.9 * 250:
                ytop = y
            else:
                break
        last = max((y for y in range(0, ytop, 2) if rows[y // 2] > 0), default=0)
        if ytop - last > 200:
            errs.append(f"{name}: {ytop - last}px blank above the bottom band")
        run = best = 0
        for y in range(120, ytop, 2):
            run, best = (run + 2, max(best, run + 2)) if rows[y // 2] == 0 else (0, best)
        if best > 260:
            errs.append(f"{name}: blank band of {best}px")
    hi = Image.open(HERO_PNG)
    if hi.size != (HERO_W, HERO_H):
        errs.append("art/hero.png has the wrong size")
    return errs


def verify_files(found):
    errs = []
    from pypdf import PdfReader
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON, HERO_PNG, os.path.join(TPT, "STYLE.md"), RENDER_JS]:
        if not os.path.exists(p):
            errs.append(f"missing {os.path.relpath(p, TPT)}")
    if errs:
        return errs
    for path, want in ((PDF, TOTAL_PAGES), (PREVIEW_PDF, 4)):
        rd = PdfReader(path)
        if len(rd.pages) != want:
            errs.append(f"{os.path.basename(path)}: {len(rd.pages)} pages, expected {want}")
        for i, pg in enumerate(rd.pages):
            if abs(float(pg.mediabox.width) - 612) > 1 or abs(float(pg.mediabox.height) - 792) > 1:
                errs.append(f"{os.path.basename(path)} p{i + 1}: not US Letter")
        fonts = pdf_fonts(path)
        for name, emb in fonts:
            if emb != "yes":
                errs.append(f"{os.path.basename(path)}: font {name} not embedded")
        names = " ".join(n for n, _ in fonts).lower().replace(" ", "")
        for fam in ("bravura", "oswald", "sourcesans3"):
            if fam not in names:
                errs.append(f"{os.path.basename(path)}: {fam} not found in PDF fonts")
    rd = PdfReader(PDF)
    norm = lambda s: re.sub(r"(\d) – (\d)", r"\1–\2", " ".join((s or "").replace("⁠", "").split()))
    texts = [norm(pg.extract_text()) for pg in rd.pages]
    for i, t in enumerate(texts):
        if len(t) < 40:
            errs.append(f"PDF page {i + 1} looks blank")
        if "PREVIEW" in t.upper():
            errs.append(f"product PDF page {i + 1} carries a PREVIEW watermark")
        if i >= 1 and not re.search(rf"Page {i + 1}\b", t):
            errs.append(f"PDF page {i + 1}: footer does not say Page {i + 1}")
    for p, key in PAGE_KEYS.items():
        if key.lower() not in texts[p - 1].lower():
            errs.append(f"page order: expected '{key}' on page {p}")
    # the key page text matches every card drawn
    kt = texts[P_KEY - 1]
    for n in range(1, 49):
        want = " ".join(p[0] for p in found.get(n, []))
        m = re.search(rf"(?<!\d){n} ([A-G](?:(?= |$)(?: [A-G](?![A-Za-z])))*)(?![A-Za-z])", kt)
        if not m or m.group(1) != want:
            errs.append(f"answer-key page text for card {n}: '{m.group(1) if m else None}' vs drawn '{want}'")
    # every card number appears on its page, 8 per page, in the right place
    for idx, pg in enumerate(P_CARDS):
        nums = {str(idx * 8 + k) for k in range(1, 9)}
        t = texts[pg - 1]
        for n in nums:
            if not re.search(rf"(?<!\d){n}(?!\d)", t):
                errs.append(f"card page {pg}: number {n} not found")
    for i in range(3):
        t = texts[P_REC[i] - 1]
        lo, hi = BANDS[i][3], BANDS[i][4]
        for n in range(lo, hi + 1):
            if not re.search(rf"(?<!\d){n}(?!\d)", t):
                errs.append(f"record sheet {i + 1}: row {n} missing in the PDF text")
    prd = PdfReader(PREVIEW_PDF)
    for i, p in enumerate(PREVIEW_PICKS):
        t = norm(prd.pages[i].extract_text())
        if t.count("PREVIEW") != 1:
            errs.append(f"preview PDF page {i + 1}: expected exactly one PREVIEW watermark")
        if PAGE_KEYS[p].lower() not in t.lower():
            errs.append(f"preview PDF page {i + 1} should be '{PAGE_KEYS[p]}'")
    for n in ("p1.html", "p2.html", "p3.html", "cover.html"):
        h = open(os.path.join(BUILD, n)).read()
        if "PREVIEW" in h or 'class="wm"' in h:
            errs.append(f"{n}: has its own watermark text (the page shots already carry one)")
    errs += verify_images()
    errs += verify_cover_dom()
    first = texts[0].lower()
    if f"{TOTAL_PAGES} pages" not in first or "48 cards" not in first or "3 levels" not in first:
        errs.append("cover text does not state the page count, card count and levels")
    t1 = texts[P_TEACH - 1]
    for need in (f"page {P_SCOOT}", f"{P_CARDS[0]}–{P_CARDS[-1]}", f"{P_REC[0]}–{P_REC[-1]}", f"{P_KEY}", f"page {P_REF}", "48 treble clef task cards"):
        if need.lower() not in t1.lower():
            errs.append(f"teacher notes: missing '{need}'")
    tt = texts[-1]
    for need in (f"pages {P_TEACH}–{P_SCOOT}", f"page {P_REF}", f"pages {P_CARDS[0]}–{P_CARDS[-1]}", f"pages {P_REC[0]}–{P_REC[-1]}", f"page {P_KEY}", f"page {P_TERMS}", "rating"):
        if need not in tt:
            errs.append(f"terms page: missing '{need}'")
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    else:
        title = m.group(1).strip()
        if len(title) > 80:
            errs.append(f"UPLOAD.md: title is {len(title)} chars")
        if re.search(r"winter|snow|holiday|christmas|lunar", title, re.I):
            errs.append("UPLOAD.md: seasonal word in the title")
        for d in glob_titles():
            if d == title:
                errs.append("title duplicates an existing product's title")
    for need in (f"${PRICE}", f"{TOTAL_PAGES} pages", "Total: " + str(TOTAL_PAGES), "Please leave a rating", "Follow the Hudson Beat store"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    sec = up.split("## 5. Page count by section")[1].split("##")[0]
    nums = [int(x) for x in re.findall(r"^- (?!Total)[^\n]*: (\d+)$", sec, re.M)]
    if sum(nums) != TOTAL_PAGES:
        errs.append(f"UPLOAD.md page list sums to {sum(nums)}, PDF has {TOTAL_PAGES}")
    desc = up.split("## 2. Description")[1].split("## 3.")[0]
    dn = [int(x) for x in re.findall(r"\((\d+) pages?\)\s*$", desc, re.M)]
    if sum(dn) != TOTAL_PAGES:
        errs.append(f"UPLOAD.md description page list sums to {sum(dn)}, PDF has {TOTAL_PAGES}")
    tj = json.load(open(TPT_JSON))
    tags = set(json.load(open(os.path.join(TPT, "TAG-OPTIONS.json")))["options"])
    subs = set(json.load(open(os.path.join(TPT, "SUBJECT-OPTIONS.json"))))
    if any(t not in tags for t in tj["tags"]) or any(s not in subs for s in tj["subjects"]):
        errs.append("tpt.json tags or subjects invalid")
    if tj.get("pages") != TOTAL_PAGES or tj["price"] != PRICE or not 1 <= len(tj["grades"]) <= 4 or "answer_key" not in tj:
        errs.append("tpt.json pages, price, grades or answer_key mismatch")
    vis = lambda h: re.sub(r"<[^>]+>", " ", re.sub(r"<style.*?</style>", " ", h, flags=re.S))
    everything = list(texts) + [up] + [vis(open(os.path.join(BUILD, n)).read()) for n in ("p1.html", "p2.html", "p3.html", "cover.html")]
    for i, t in enumerate(everything):
        low = " " + t.lower() + " "
        for bad in ("colour", "centre", "favourite", "practise", "organise", "grey"):
            if bad in low:
                errs.append(f"text {i + 1}: non-US spelling '{bad}'")
        for bad in ("recomputed", "in code", "verified by", "handmade", "hand-checked", "classroom-tested", "artificial", " ai ", "generated by",
                    "winter", "christmas", "holiday", "snow"):
            if bad in low and not (bad == "in code" and i == len(texts)) and not (bad == "winter" and i == len(texts)) and not (bad == "holiday" and i == len(texts)):
                errs.append(f"text {i + 1}: avoid '{bad}'")
    return errs


def glob_titles():
    out = []
    for d in sorted(os.listdir(TPT)):
        p = os.path.join(TPT, d, "UPLOAD.md")
        if os.path.exists(p) and not d.startswith("149"):
            m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", open(p).read(), re.M | re.S)
            if m:
                out.append(m.group(1).strip())
    return out


def check():
    errs = verify_data()
    e2, found = verify_html()
    errs += e2
    errs += verify_layout()
    errs += verify_files(found)
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        sys.exit(1)
    print(f"CHECK OK: 48 cards, all different, read back from the drawn SVG (staff lines, G-line treble clef, line/space position, ledger lines, stem side and direction) "
          f"and equal to the data, the record-sheet rows and the answer-key text in the PDF; Level 1 only line notes, Level 2 only space notes, Level 3 covers C4-A5; "
          f"choices hold the answer once; reference and hero staves read back; every box ends above the footer and inside its card; "
          f"{TOTAL_PAGES} Letter pages, preview 4 (one watermark each); fonts embedded; images 2000x2000; UPLOAD.md and tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
