#!/usr/bin/env python3
"""Note Names "I Have, Who Has", treble clef lines and spaces (TpT 160): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   re-read every staff from the rendered HTML and verify the loops, notation, layout and images

Two games of 24 cards, grades 3-6, no pictures. Every card shows two notes on a treble staff (clef, two quarter notes, final barline)
and asks "Who has the notes X then Y?" about another card. Five line notes cannot make 24 different one-note cards, so each card
holds an ordered pair of notes and the pair's letter names identify the card:
  Game 1 LINES   the five line notes E G B D F: all 25 ordered pairs except E-E, so 24 cards.
  Game 2 SPACES  the four space notes F A C E: all 16 ordered pairs, plus 8 review cards that pair one space note with one of the
                 line notes G, B or D (no ledger lines anywhere). Review cards are marked REVIEW.
A game's cards all have different letter sequences, so a "Who has" prompt names exactly one card.
`--check` does not trust the card data: it parses the rendered SVG of every staff (five lines, treble clef on the G line, every
notehead's height, stem side and direction, no ledger lines), turns each notehead into a pitch from the geometry alone and
compares it with the card. It then re-reads the printed "Who has" prompt of every card, proves that each prompt names exactly
one card, and follows the prompts from card 1 to prove that each game is one single closed cycle of 24 cards (card n's "I have"
is the previous card's "Who has", and the last card's "Who has" returns to the START card).
"""
import json
import os
import random
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "note-names-i-have-who-has-treble"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#66741A"          # olive: not used by the 12 latest covers (blue, green, teal, purple, copper, red-orange, navy, aubergine, gold, raspberry)
TINT = "#E9EDD3"
BAND_DOT = "#C9D77A"        # light tint of the accent for the dots in the black band
TITLE = "Note Names: I Have, Who Has"
LISTING_TITLE = "Note Names I Have, Who Has | Treble Clef Lines and Spaces | Music Gr 3-6"
PRICE = "3.50"
TAGS = ["Games", "Activities", "Printables", "Centers"]
SUBJECTS = ["Music"]
GRADES = ["3rd-grade", "4th-grade", "5th-grade", "6th-grade"]

# ------------------------------------------------------------------ note data
LETTERS = "CDEFGAB"
LINE_L = ["E", "G", "B", "D", "F"]                 # the five line notes, bottom to top: E4 G4 B4 D5 F5
SPACE_L = ["F", "A", "C", "E"]                     # the four space notes: F4 A4 C5 E5
PITCH1 = {"E": "E4", "G": "G4", "B": "B4", "D": "D5", "F": "F5"}                 # Game 1 letter -> pitch
PITCH2 = {"F": "F4", "A": "A4", "C": "C5", "E": "E5", "G": "G4", "B": "B4", "D": "D5"}   # Game 2 letter -> pitch (G B D only on review cards)
REVIEW_PAIRS = [("G", "A"), ("A", "B"), ("B", "C"), ("C", "D"), ("D", "E"), ("E", "G"), ("F", "D"), ("B", "F")]
MNEMONIC = "Every Good Boy Does Fine"


def pitch_from_step(step):
    """Independent of the drawing: the bottom treble line is E4 and each half-space is one letter up."""
    k = LETTERS.index("E") + step
    return f"{LETTERS[k % 7]}{4 + k // 7}"


def staff_step(p):
    return (int(p[1:]) * 7 + LETTERS.index(p[0])) - (4 * 7 + LETTERS.index("E"))


def place_name(p):
    """'line 3' or 'space 2', counted from the bottom, from the pitch."""
    st = staff_step(p)
    assert 0 <= st <= 8
    return f"line {st // 2 + 1}" if st % 2 == 0 else f"space {(st - 1) // 2 + 1}"


def syl(card):
    return " ".join(p[0] for p in card["pitches"])


def make_game(level, specs, pmap, seed):
    """specs: list of (letter, letter, review?). Card order = list order (card numbers). Loop order is shuffled from the seed."""
    cards = []
    for a, b, rv in specs:
        cards.append({"pitches": [pmap[a], pmap[b]], "review": rv})
    assert len(cards) == 24
    assert len({syl(c) for c in cards}) == 24, f"game {level}: letter sequences not all different"
    assert len({tuple(c["pitches"]) for c in cards}) == 24
    for c in cards:
        assert all(0 <= staff_step(p) <= 8 for p in c["pitches"]), "note outside the five lines and four spaces"
    for attempt in range(1000):             # first shuffle (from the seed) whose loop does not follow the card numbers
        rng = random.Random(seed + attempt)
        rest = list(range(2, 25))
        rng.shuffle(rest)
        order = [1] + rest
        nxt = {order[i]: order[(i + 1) % 24] for i in range(24)}
        if sum(1 for k in range(1, 25) if nxt[k] == k + 1) <= 2:
            break
    else:
        raise AssertionError("no loop order found")
    return {"level": level, "cards": {i + 1: c for i, c in enumerate(cards)}, "order": order, "next": nxt, "end": order[-1]}


G1_SPEC = [(a, b, False) for a in LINE_L for b in LINE_L if (a, b) != ("E", "E")]
G2_SPEC = [(a, b, False) for a in SPACE_L for b in SPACE_L] + [(a, b, True) for a, b in REVIEW_PAIRS]
assert len(G1_SPEC) == 24 and len(G2_SPEC) == 24
GAMES = {1: make_game(1, G1_SPEC, PITCH1, 16001), 2: make_game(2, G2_SPEC, PITCH2, 16002)}
GAME_SUB = {1: "Lines: E G B D F", 2: "Spaces: F A C E, plus review"}
for _c in GAMES[2]["cards"].values():
    _l = {p[0] for p in _c["pitches"]}
    if _c["review"]:
        assert len(_l & {"G", "B", "D"}) == 1 and len(_l & set(SPACE_L)) == 1, _c
    else:
        assert _l <= set(SPACE_L)


# ------------------------------------------------------------------ drawing
G_HEAD, G_WHOLE, G_CLEF = 0xE0A4, 0xE0A2, 0xE050
HEAD_W, WHOLE_W = 1.18, 1.688
STEM_X = 0.168            # stem anchor height on a quarter head, staff spaces
STEM_LEN = 3.5
CLEF_X = 0.35             # clef origin, staff spaces from the staff start
CLEF_RIGHT = 2.684        # clef ink width, staff spaces
STAFF_W, STEM_W = 0.16, 0.13


def fx(v):
    return f"{v:.2f}"


def gl(cp, x, y, size, cls="", fill="#000"):
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{fx(x)}" y="{fx(y)}" font-family="Bravura" font-size="{fx(size)}" fill="{fill}">&#x{cp:X};</text>'


def staff_svg(pitches, kind, uid, w=246.0, S=9.0, head="quarter", labels=None):
    """One treble staff: clef, the notes in even columns, a barline. kind: card (final barline) or ref (labelled whole notes).
    The viewBox keeps 0.8 staff spaces above the clef and the same below the labels."""
    yb = 6.25 * S                                    # bottom staff line (clef top is 5.39 spaces above it)
    H = yb + (1.64 + 0.7) * S if not labels else yb + 5.0 * S
    left, right = 3.0, w - 3.0
    xc = 6.0 + CLEF_X * S                            # clef origin x
    area0 = xc + CLEF_RIGHT * S + 1.0 * S
    area1 = right - 1.4 * S
    col = (area1 - area0) / len(pitches)
    o = [f'<svg class="ns" data-kind="{kind}" data-id="{uid}" data-s="{fx(S)}" data-yb="{fx(yb)}" data-head="{head}" '
         f'xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {H:.2f}" width="{w:.2f}pt" height="{H:.2f}pt" style="display:block">']
    for i in range(5):
        o.append(f'<line class="sl" x1="{fx(left)}" y1="{fx(yb - i * S)}" x2="{fx(right)}" y2="{fx(yb - i * S)}" stroke="#000" stroke-width="{fx(STAFF_W * S)}"/>')
    o.append(gl(G_CLEF, xc, yb - S, 4 * S, "clef"))
    bx = right - 0.08 * S
    o.append(f'<line class="bar" x1="{fx(bx)}" y1="{fx(yb)}" x2="{fx(bx)}" y2="{fx(yb - 4 * S)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
    hw = (WHOLE_W if head == "whole" else HEAD_W) * S
    sw = STEM_W * S
    for i, p in enumerate(pitches):
        st = staff_step(p)
        assert 0 <= st <= 8, p
        cx = area0 + col * (i + 0.5)
        y = yb - st * S / 2
        nx = cx - hw / 2
        if head == "whole":
            o.append(f'<g class="nt">{gl(G_WHOLE, nx, y, 4 * S, "head")}</g>')
        else:
            if st < 4:          # below the middle line: stem up on the RIGHT of the head
                sx = nx + HEAD_W * S - sw / 2
                st_line = f'<line class="stem" x1="{fx(sx)}" y1="{fx(y - STEM_X * S)}" x2="{fx(sx)}" y2="{fx(y - STEM_LEN * S)}" stroke="#000" stroke-width="{fx(sw)}"/>'
            else:               # on or above the middle line: stem down on the LEFT of the head
                sx = nx + sw / 2
                st_line = f'<line class="stem" x1="{fx(sx)}" y1="{fx(y + STEM_X * S)}" x2="{fx(sx)}" y2="{fx(y + STEM_LEN * S)}" stroke="#000" stroke-width="{fx(sw)}"/>'
            o.append(f'<g class="nt">{gl(G_HEAD, nx, y, 4 * S, "head")}{st_line}</g>')
        if labels:
            o.append(f'<text class="lab" x="{fx(cx)}" y="{fx(yb + 3.6 * S)}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{fx(1.9 * S)}" fill="{ACCENT}">{labels[i]}</text>')
    o.append("</svg>")
    return "".join(o)


def card_svg(game, n):
    return staff_svg(GAMES[game]["cards"][n]["pitches"], "card", f"L{game}-{n:02d}", w=246.0, S=11.0)


# ------------------------------------------------------------------ CSS and page frame
def font_css():
    f = os.path.relpath(FONTS, BUILD)
    faces = [("Oswald", 300, "normal", "oswald-latin-300-normal"), ("Oswald", 500, "normal", "oswald-latin-500-normal"),
             ("Oswald", 700, "normal", "oswald-latin-700-normal"),
             ("Source Sans 3", 400, "normal", "source-sans-3-latin-400-normal"), ("Source Sans 3", 400, "italic", "source-sans-3-latin-400-italic"),
             ("Source Sans 3", 600, "normal", "source-sans-3-latin-600-normal"), ("Source Sans 3", 700, "normal", "source-sans-3-latin-700-normal"),
             ("Bravura", 400, "normal", "bravura")]
    return "".join(f"@font-face{{font-family:'{n}';font-weight:{w};font-style:{s};src:url('{f}/{file}.woff2') format('woff2');}}" for n, w, s, file in faces)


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
.top .t { font-size: 22pt; white-space: nowrap; }
.top .tag { flex: none; white-space: nowrap; }
.top .t small { display: block; font-family: 'Oswald'; font-weight: 300; text-transform: none; font-size: 12pt; letter-spacing: 0; margin-top: 4pt; }
.top.slim .t { font-size: 18pt; }
.top.slim .t small { font-size: 11pt; margin-top: 3pt; }
.tag { text-align: right; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag .lv.ak { background: ACCENT; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 9pt 0 3pt; letter-spacing: .02em; }
.doc p, .doc li { font-size: 10.6pt; line-height: 1.34; margin: 0 0 5pt; }
.doc ul { margin: 0 0 4pt; padding-left: 16pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 8pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; table-layout: fixed; font-size: 10pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 3.5pt 6pt; text-align: left; vertical-align: middle; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; }
.small { font-size: 9pt !important; color: #333; }
.box { border: 1.3pt solid #000; border-radius: 7pt; padding: 7pt 10pt 4pt; margin: 6pt 0; }
.box h3 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12.5pt; margin: 0 0 3pt; letter-spacing: .02em; }
.box p { margin: 0 0 4pt !important; font-size: 10.4pt !important; }
.cols { display: flex; gap: 12pt; }
.cols .box { flex: 1; margin: 6pt 0; }
.steps { display: flex; flex-direction: column; gap: 6pt; margin: 4pt 0 2pt; }
.step { display: flex; gap: 9pt; align-items: flex-start; border: 1.3pt solid #000; border-radius: 7pt; padding: 6pt 10pt 3pt 8pt; }
.step .n { flex: none; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 13pt; border-radius: 50%; width: 22pt; height: 22pt; line-height: 22pt; text-align: center; }
.step p { margin: 0 0 3pt !important; font-size: 10.6pt !important; line-height: 1.3 !important; }
.pt { white-space: nowrap; }
.cinstr { font-size: 10pt; margin: 6pt 0 6pt; line-height: 1.3; }
.cgrid { flex: 1; display: grid; grid-template-columns: 3.68in 3.68in; grid-template-rows: repeat(4, 1fr); gap: 0.15in 0.14in; justify-content: center; padding-bottom: 0.1in; }
.card { border: 1.1pt dashed #000; border-radius: 8pt; padding: 6pt 9pt 5pt; display: flex; flex-direction: column; overflow: hidden; background: #fff; }
.card .ch { display: flex; align-items: center; gap: 7pt; }
.card .cn { background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; line-height: 1; border-radius: 5pt; padding: 3pt 8pt 3.5pt; min-width: 26pt; text-align: center; }
.card .lvt { font-family: 'Oswald'; font-weight: 300; font-size: 9.5pt; letter-spacing: .06em; text-transform: uppercase; }
.card .mk { font-family: 'Oswald'; font-weight: 500; font-size: 7pt; letter-spacing: .1em; padding: 1pt 5pt; border-radius: 8pt; color: #fff; background: ACCENT; }
.card .mk.end { background: #000; }
.card .ic { margin-left: auto; }
.card .lab { font-family: 'Oswald'; font-weight: 500; font-size: 9pt; letter-spacing: .12em; text-transform: uppercase; margin: 1pt 0 0; }
.card svg.ns { margin: auto; }
.card .wh { font-size: 12.5pt; font-weight: 700; line-height: 1.22; margin-top: auto; padding-bottom: 1pt; }
.card .wh .w { color: ACCENT; }
.card .wh .tk { white-space: nowrap; }
.krow td { padding: 2pt 6pt !important; font-size: 10pt; height: 19pt; }
.krow td.ks { font-family: 'Oswald'; font-weight: 700; font-size: 11pt; letter-spacing: .06em; }
.krow td.c { text-align: center; }
.krow .mkc { font-family: 'Oswald'; font-weight: 500; font-size: 8pt; letter-spacing: .08em; color: ACCENT; }
.loop { font-size: 10.6pt; line-height: 1.5; font-weight: 600; margin: 3pt 0 4pt; }
.syt td.sy { text-align: center; }
.syt td.sy svg { margin: 1pt auto; }
.syt td { padding: 1.5pt 6pt !important; }
.syt td.sd { font-family: 'Oswald'; font-weight: 700; font-size: 15pt; letter-spacing: .02em; text-align: center; }
.exbox { border: 1.3pt solid #000; border-radius: 7pt; padding: 4pt 8pt 2pt; flex: 1; }
.exbox svg { margin: 0 auto; }
.cover { align-items: center; justify-content: space-between; padding: 0.5in 0.6in 0.45in; }
.store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.ctitle { text-align: center; }
.ctitle .a { font-family: 'Oswald'; font-weight: 700; font-size: 40pt; line-height: 1; letter-spacing: .02em; }
.ctitle .b { font-family: 'Oswald'; font-weight: 700; white-space: nowrap; font-size: 70pt; line-height: .95; letter-spacing: .01em; }
.ctitle .c { font-family: 'Oswald'; font-weight: 300; font-size: 17pt; margin-top: 8pt; }
.cband { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 14pt;
         letter-spacing: .08em; text-transform: uppercase; padding: 8pt 0 9pt; border-radius: 4pt; }
.cband em { font-style: normal; color: BANDDOT; }
.cgrid { grid-template-rows: repeat(3, 1fr); gap: 0.16in 0.14in; }
.card .wh { font-size: 14.5pt; }
.card .cn { font-size: 17pt; }
.card .lab { font-size: 10pt; }
.card .lvt { font-size: 11pt; }
.card.hc { width: 3.68in; height: 2.25in; border: 1.6pt solid #000; background: #fff; zoom: .9; flex: none; }
.cover .cpanel { background: ACCENT; width: 100%; padding: .22in .25in; display: flex; flex-direction: column; gap: .16in; border-radius: 6pt; }
.cpanel .hcA { align-self: flex-start; }
.cpanel .hcB { align-self: flex-end; }
.cpanel .hcC { align-self: flex-start; margin-left: 1.1in; }
.card .mkr { font-family: 'Oswald'; font-weight: 500; font-size: 7pt; letter-spacing: .1em; padding: .5pt 5pt; border-radius: 8pt; color: ACCENT; border: 1pt solid ACCENT; }
.card .wh .tk { font-size: 17pt; }
.refb { border: 1.3pt solid #000; border-radius: 7pt; padding: 5pt 8pt 2pt; margin: 4pt 0 6pt; }
.refb svg { margin: 0 auto; }
.refb h3 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12.5pt; margin: 0 0 1pt; letter-spacing: .02em; }
.kt td.ks { font-weight: 600; }
.kt td.kcl { font-size: 9pt; }
.tt td { height: 25pt; }
.tt th { text-align: center; }
""".replace("ACCENT", ACCENT).replace("BANDDOT", BAND_DOT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title><style>{font_css()}{CSS}</style></head>'
            f'<body>{"".join(pages)}</body></html>')


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'



COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"

# ------------------------------------------------------------------ page numbers (single source of truth)
P_COVER, P_TEACH, P_HOW, P_REF = 1, 2, 3, 4
P_C1, P_K1, P_C2, P_K2, P_TRACK, P_TERMS = 5, 9, 10, 14, 15, 16   # game 1 cards 5-8, key 9, game 2 cards 10-13, key 14, tracking 15, terms 16
TOTAL_PAGES = P_TERMS
RANGES = ["1–6", "7–12", "13–18", "19–24"]
PAGE_NAMES = {P_COVER: "cover", P_TEACH: "Teacher notes", P_HOW: "How to play", P_REF: "Treble clef reference",
              P_K1: "Game 1 answer key", P_K2: "Game 2 answer key", P_TRACK: "Student tracking sheet", P_TERMS: "Terms of use"}
for _i in range(4):
    PAGE_NAMES[P_C1 + _i] = f"Game 1 cards {RANGES[_i]}"
    PAGE_NAMES[P_C2 + _i] = f"Game 2 cards {RANGES[_i]}"
XREFS = []


def xref(frm, to, text):
    XREFS.append((frm, to, text))
    return text


def wm_div(on):
    return '<div class="wm">PREVIEW</div>' if on else ""


def top_block(sub, tag, tagline, ak=False, slim=False):
    return (f'<div class="top{" slim" if slim else ""}"><div class="h t">{TITLE}<small>{sub}</small></div>'
            f'<div class="tag"><div class="lv{" ak" if ak else ""}">{tag}</div><div class="ln">{tagline}</div></div></div>')


def where_line(card):
    return ", ".join(place_name(p) for p in card["pitches"])


# ------------------------------------------------------------------ pages
def hero_chain():
    """The cover's three cards: three consecutive cards of Game 1's loop (A's Who has is B's I have, B's Who has is C's I have)."""
    g = GAMES[1]
    o = g["order"]
    for i in range(1, len(o) - 3):
        a, b, c = o[i], o[i + 1], o[i + 2]
        if len({syl(g["cards"][x]) for x in (a, b, c)}) == 3 and len({g["cards"][x]["pitches"][0] for x in (a, b, c)}) == 3 and g["end"] not in (a, b, c):
            return a, b, c
    raise AssertionError("no hero chain")


def cover_page():
    a, b, c = hero_chain()
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div class="cpanel"><div class="hcA">{card_html(1, a, hero="A")}</div><div class="hcB">{card_html(1, b, hero="B")}</div>'
            f'<div class="hcC">{card_html(1, c, hero="C")}</div></div>'
            f'<div class="ctitle"><div class="a">NOTE NAMES</div><div class="b">I HAVE, WHO HAS</div>'
            f'<div class="c">Treble clef lines and spaces · two 24-card loop games · answer keys</div></div>'
            f'<div class="cband">Grades 3–6 <em>·</em> 48 cards <em>·</em> {TOTAL_PAGES} pages</div></section>')


def teacher_page(wm=False):
    pace = [("Lesson 1", "Review the five lines and four spaces with the reference page (page %d). Practise reading the line notes E G B D F." % P_REF, "Game 1"),
            ("Lesson 2", "Play Game 1 as a whole class (rules on page %d)." % P_HOW, "Game 1"),
            ("Lesson 3", "Play Game 1 in small groups or with partners. Swap cards between rounds.", "Game 1"),
            ("Lesson 4", "Teach the space notes F A C E. Play Game 2 as a whole class.", "Game 2"),
            ("Lesson 5", "Play Game 2 in groups, then use the tracking sheet (page %d) to see who is ready." % P_TRACK, "Game 2")]
    prow = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in pace)
    return (f'<section class="page doc">{wm_div(wm)}<div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">{TITLE} · treble clef · two games of 24 cards · grades 3–6</div></div>'
            f'<p><b>What this is.</b> Two complete "I have, who has" loop games for the music room. Each card shows two notes on a treble staff and asks for another card\'s notes by their letter names, '
            f'such as "Who has the notes E then G?" Students read the staff, say the letter names and answer in turn. <b>Game 1</b> uses only the five line notes, E G B D F. '
            f'<b>Game 2</b> uses the four space notes, F A C E, and finishes with 8 review cards that mix a space note with a line note (G, B or D). No card uses a ledger line, a sharp or a flat. '
            f'There are only five line notes and four space notes, so each card holds two notes: that makes all 24 cards in a game different, and every "Who has" prompt matches exactly one card. '
            f'There are no pictures or seasonal art.</p>'
            f'<p><b>Getting ready.</b> Print the cards on card stock and cut on the dashed lines. Game 1 cards are on pages {P_C1}–{P_C1 + 3} and Game 2 cards are on pages {P_C2}–{P_C2 + 3}. '
            f'Each game has its own answer key with the order of play: page {P_K1} for Game 1 and page {P_K2} for Game 2. '
            f'Card numbers are only for sorting. Card 1 is marked START and the card that closes the loop is marked END. The rules of play are on page {P_HOW}.</p>'
            f'<h2>Suggested pacing</h2><table><tr><th style="width:52pt">When</th><th>Focus</th><th style="width:52pt">Cards</th></tr>{prow}</table>'
            f'<h2>Differentiation</h2><ul>'
            f'<li><b>Grade 3 and new readers.</b> Start with Game 1 and keep the reference page (page {P_REF}) on display. Partners check a card together before they answer, and students may count up from the bottom line.</li>'
            f'<li><b>Grades 4–6.</b> Students read their own prompts. Move on to Game 2, ask them to say whether each note is on a line or in a space, and challenge the class to close the loop with no mistakes.</li></ul>'
            f'<h2>Assessment ideas</h2><ul>'
            f'<li><b>Listen and look.</b> Use the tracking sheet (page {P_TRACK}) while the loop is played: a mark for reading the staff, for the right letter names, for the right answer card and for reading the prompt aloud.</li>'
            f'<li><b>Exit ticket.</b> Show one card. Students write its two letter names and say if each note is on a line or in a space.</li>'
            f'<li><b>Whiteboards.</b> Say a "Who has" prompt and ask students to draw the two notes on a staff.</li></ul>'
            f'<h2>Standards</h2><p>The games support the Responding and Connecting processes of the National Core Arts Standards through reading and naming notation; please match them to your own curriculum.</p>'
            f'<p class="small">{TOTAL_PAGES} pages in all: notes, how to play, treble clef reference, 48 cards, two answer keys, a tracking sheet and terms. No songs, lyrics or copyrighted characters are used.</p>'
            f'<div style="flex:1"></div>{foot(COPY, "Page 2")}</section>')


def how_page(wm=False):
    steps = [("Deal.", "Give each student one card from the same game. With fewer than 24 students, give some students two cards and have them answer for each. With more than 24, let students share a card as partners."),
             ("Start.", "The student holding card 1, the START card, reads the Who has prompt aloud, such as \"Who has the notes E then G?\""),
             ("Answer.", "Everyone reads the notes on their own card and says their letter names. The student whose two notes match the prompt stands, names the notes aloud, then reads their own Who has prompt."),
             ("Finish.", "Play continues until the END card reads its prompt, which names the START card. The START student then names their own notes and the loop is closed after all 24 cards.")]
    srows = "".join(f'<div class="step"><span class="n">{i + 1}</span><div><p><b>{a}</b> {b}</p></div></div>' for i, (a, b) in enumerate(steps))
    return (f'<section class="page doc">{wm_div(wm)}<div class="rule"><h1>How to Play</h1>'
            f'<div class="l" style="font-size:13pt">Whole class, small groups, partners and quick variations</div></div>'
            f'<p>Every card has an <b>I have</b> staff with two notes and a <b>Who has</b> prompt. The prompt spells out another card\'s notes by letter name, in order from left to right, so exactly one card matches it. '
            f'Because the prompts form one loop, the class visits all 24 cards once and comes back to the start.</p>'
            f'<div class="box"><h3>Before you play</h3><p>Print the cards, cut on the dashed lines and keep each game in its own envelope. Game 1 cards are on pages {xref(P_HOW, P_C1, f"{P_C1}–{P_C1 + 3}")} '
            f'and Game 2 cards are on pages {P_C2}–{P_C2 + 3}. Review the lines and spaces on page {xref(P_HOW, P_REF, str(P_REF))} first. '
            f'The answer keys are on page {xref(P_HOW, P_K1, str(P_K1))} (Game 1) and page {xref(P_HOW, P_K2, str(P_K2))} (Game 2); each lists the full order of play.</p></div>'
            f'<h2>Whole class</h2><div class="steps">{srows}</div>'
            f'<div class="cols"><div class="box"><h3>Small groups</h3><p>Use groups of 4 to 6 students with one set of 24 cards per group. Deal every card, so each student holds several. '
            f'Play exactly like the whole class game. Groups can race to close their loop or aim for no mistakes.</p></div>'
            f'<div class="box"><h3>Partners</h3><p>Partners share one set, spread face up. Partner A reads the Who has prompt on the START card. '
            f'Partner B finds the card with those notes, names them, lays the card next in the row and reads its prompt. Switch roles after each card, and check the row against the key.</p></div></div>'
            f'<div class="box"><h3>Variations</h3><p><b>Line or space.</b> After naming the notes, the student also says where each sits, such as "E, line 1." '
            f'<b>Whiteboards.</b> Everyone writes the two letter names before the answer is given. <b>Beat keeper.</b> One student keeps a steady beat, and each answer must land before the fourth beat. '
            f'<b>Sing it.</b> If your class knows the letter names on pitch, sing the prompt instead of saying it. <b>Review cards.</b> In Game 2, cards 17–24 are marked REVIEW because they mix a space note with a line note.</p></div>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_HOW}")}</section>')


REF_LINES = (["E4", "G4", "B4", "D5", "F5"], LINE_L)
REF_SPACES = (["F4", "A4", "C5", "E5"], SPACE_L)
EXAMPLE = (["G4", "D5"], ["G", "D"])
REF_STAVES = [("ref-lines", REF_LINES), ("ref-spaces", REF_SPACES), ("ref-ex", EXAMPLE)]


def ref_page(wm=False):
    lines_svg = staff_svg(REF_LINES[0], "ref", "ref-lines", w=440.0, S=11.0, head="whole", labels=REF_LINES[1])
    spaces_svg = staff_svg(REF_SPACES[0], "ref", "ref-spaces", w=440.0, S=11.0, head="whole", labels=REF_SPACES[1])
    ex_svg = staff_svg(EXAMPLE[0], "ref", "ref-ex", w=250.0, S=9.0, head="quarter", labels=EXAMPLE[1])
    return (f'<section class="page doc">{wm_div(wm)}<div class="rule"><h1>Treble Clef Reference</h1>'
            f'<div class="l" style="font-size:13pt">The five lines and the four spaces, with the letter names used in the games</div></div>'
            f'<div class="refb"><h3>The five lines · E G B D F</h3>{lines_svg}'
            f'<p style="margin:3pt 0 3pt;text-align:center">Count the lines from the bottom: <b>line 1 is E</b>. Remember <b>{MNEMONIC}</b>.</p></div>'
            f'<div class="refb"><h3>The four spaces · F A C E</h3>{spaces_svg}'
            f'<p style="margin:3pt 0 3pt;text-align:center">Count the spaces from the bottom: <b>space 1 is F</b>. The four space notes spell <b>FACE</b>.</p></div>'
            f'<div class="cols"><div class="refb" style="flex:1"><h3>Read a card</h3>{ex_svg}'
            f'<p style="margin:3pt 0 3pt;text-align:center">Left to right: <b>G</b> on line 2, then <b>D</b> on line 4.</p></div>'
            f'<div class="box" style="flex:1"><h3>Good to know</h3>'
            f'<p>The clef curls around the second line from the bottom. That line is G, so this is the <b>treble clef</b> (the G clef).</p>'
            f'<p>Notes below the middle line have stems that point up, on the right of the note. Notes on or above the middle line have stems that point down, on the left of the note.</p>'
            f'<p>The notes on the cards are read from left to right.</p></div></div>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_REF}")}</section>')


def card_html(game, n, hero=None):
    g = GAMES[game]
    nxt = g["next"][n]
    cd = g["cards"][n]
    mk = ""
    if n == 1:
        mk = '<span class="mk" data-mk="start">START</span>'
    elif n == g["end"]:
        mk = '<span class="mk end" data-mk="end">END</span>'
    if cd["review"]:
        mk += '<span class="mkr" data-rv="1">REVIEW</span>'
    prompt = ' <span class="then">then</span> '.join(f'<span class="tk">{p[0]}</span>' for p in g["cards"][nxt]["pitches"])
    wh = f'<div class="wh"><span class="w">Who has</span> the notes {prompt}?</div>'
    if hero:
        return (f'<div class="card hc" data-hero="{hero}" data-game="{game}" data-hn="{n}"><div class="ch"><span class="cn">{n}</span><span class="lvt">Game {game}</span>{mk}</div>'
                f'<div class="lab">I have</div>{staff_svg(cd["pitches"], "card", f"H{hero}-{n:02d}", w=238.0, S=10.0)}'
                f'{wh}</div><!--/hero-->')
    return (f'<div class="card" data-game="{game}" data-n="{n}"><div class="ch"><span class="cn">{n}</span><span class="lvt">Game {game}</span>{mk}</div>'
            f'<div class="lab">I have</div>{card_svg(game, n)}'
            f'{wh}</div><!--/card-->')


def cards_page(game, k, wm=False):
    page = (P_C1 if game == 1 else P_C2) + k
    cards = "".join(card_html(game, n) for n in range(k * 6 + 1, k * 6 + 7))
    return (f'<section class="page">{wm_div(wm)}{top_block(PAGE_NAMES[page], f"GAME {game}", GAME_SUB[game], slim=True)}'
            f'<div class="cinstr">Cut on the dashed lines. Card numbers are for sorting; they are not the order of play.</div>'
            f'<div class="cgrid">{cards}</div>{foot(COPY, f"Page {page}")}</section>')


def key_page(game, wm=False):
    g = GAMES[game]
    page = P_K1 if game == 1 else P_K2
    rows = ""
    for i, n in enumerate(g["order"]):
        mk = "START" if n == 1 else ("END" if n == g["end"] else "")
        cd = g["cards"][n]
        rows += (f'<tr class="krow" data-step="{i + 1}" data-game="{game}"><td class="c">{i + 1}</td><td class="c kc">{n}</td><td class="c mkc">{mk}</td>'
                 f'<td class="ks">{syl(cd)}</td><td class="kcl">{where_line(cd)}{" · review" if cd["review"] else ""}</td><td class="c kn">{g["next"][n]}</td></tr>')
    loop = " → ".join(str(n) for n in g["order"] + [1])
    return (f'<section class="page doc">{wm_div(wm)}{top_block(PAGE_NAMES[page], "ANSWER KEY", f"Game {game} order of play", ak=True, slim=True)}'
            f'<p style="margin-top:6pt"><b>How to read this key.</b> Each row is one step. The card shown has the notes listed, from left to right, and its Who has prompt names the card in the last column. '
            f'Step 24 is the END card, whose prompt names card 1 again.</p>'
            f'<table class="kt"><tr><th style="width:30pt">Step</th><th style="width:32pt">Card</th><th style="width:46pt"></th><th style="width:76pt">Notes</th><th>Where the notes sit</th><th style="width:56pt">Who has</th></tr>{rows}</table>'
            f'<div class="loop" data-loop="{game}">Loop: {loop}</div>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {page}")}</section>')


def track_page(wm=False):
    rows = "".join('<tr><td></td><td></td><td></td><td></td><td></td><td></td></tr>' for _ in range(20))
    return (f'<section class="page doc">{wm_div(wm)}{top_block(PAGE_NAMES[P_TRACK], "FOR THE TEACHER", "Class record", slim=True)}'
            f'<p style="margin-top:8pt">Class: ____________________ &nbsp; Date: ______________ &nbsp; Game: &nbsp;1 &nbsp;/&nbsp; 2</p>'
            f'<p class="small">Listen while the loop is played. Mark ✓ for secure, / for nearly there, and leave blank for not yet. Use one sheet per game or per round.</p>'
            f'<table class="tt"><tr><th style="width:150pt">Student</th><th>Reads the staff</th><th>Says the letter names</th><th>Line or space</th><th>Reads the prompt</th><th style="width:96pt">Note</th></tr>{rows}</table>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TRACK}")}</section>')


def terms_page(wm=False):
    return (f'<section class="page doc">{wm_div(wm)}<div class="rule"><h1>Terms of Use</h1><div class="l" style="font-size:13pt">Thank you for your purchase!</div></div>'
            f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use this resource with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Use the pages with your own students when you have a substitute teacher.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public website, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. If something looks wrong, let me know there and I will fix it.</p>'
            f'<h2>Please rate this resource</h2><p>If these games work for your class, please leave a rating on Teachers Pay Teachers: you earn TpT credits for feedback, and it helps other teachers find the set. '
            f'Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>The cards, notation and teacher keys are original work, {BRAND} by {STORE}.</li>'
            f'<li>The notation, cards and text are drawn in code.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<h2>What is in this file</h2><p>Page 1 cover, page 2 teacher notes, page {P_HOW} how to play, page {P_REF} treble clef reference, pages {P_C1}–{P_C1 + 3} Game 1 cards, '
            f'page {P_K1} Game 1 answer key, pages {P_C2}–{P_C2 + 3} Game 2 cards, page {P_K2} Game 2 answer key, page {P_TRACK} tracking sheet and page {P_TERMS} these terms.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TERMS}")}</section>')


def full_pages():
    XREFS.clear()
    pages = ([cover_page(), teacher_page(), how_page(), ref_page()] + [cards_page(1, k) for k in range(4)] + [key_page(1)]
             + [cards_page(2, k) for k in range(4)] + [key_page(2), track_page(), terms_page()])
    assert len(pages) == TOTAL_PAGES, len(pages)
    return pages


PREVIEW_PAGES = [P_C1, P_C2, P_HOW, P_K1]


def preview_pages():
    fn = {P_C1: lambda wm: cards_page(1, 0, wm), P_C2: lambda wm: cards_page(2, 0, wm), P_HOW: how_page, P_K1: lambda wm: key_page(1, wm)}
    return [fn[p](True) for p in PREVIEW_PAGES]


# ------------------------------------------------------------------ square images
SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 34px; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; }
.sq .band em { font-style: normal; color: BANDDOT; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; overflow: hidden; }
.shot img { display: block; width: 100%; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 16px; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 18px; }
.swm { position: absolute; left: 50%; top: 50%; transform: translate(-50%,-50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
       color: rgba(0,0,0,.13); white-space: nowrap; letter-spacing: .06em; pointer-events: none; z-index: 5; }
.rib { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; color: #fff; background: ACCENT; letter-spacing: .05em; white-space: nowrap; text-align: center; }
.rib.k { background: #000; }
.panel { position: absolute; left: 0; right: 0; background: ACCENT; }
.sq .card { position: absolute; width: 3.68in; height: 2.25in; background: #fff; border: 2px solid #000; box-shadow: 6px 6px 0 #000; zoom: 1.2; }
.sq .hcw { position: absolute; }
.sq .hcw .card { position: relative; zoom: .92; }
.sq .arrow { position: absolute; }
""".replace("ACCENT", ACCENT).replace("BANDDOT", BAND_DOT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}html,body{{margin:0;background:#fff;font-family:"Source Sans 3",sans-serif}}{CSS}{SQ_CSS}</style></head><body>'
            f'{body}</body></html>')


def hero_box(game, n, tag, x, y):
    return f'<div class="hcw" style="left:{x}px;top:{y}px">{card_html(game, n, hero=tag)}</div>'


def cover_square():
    a, b, c = hero_chain()
    arrows = (f'<svg class="arrow" style="left:428px;top:150px" width="144" height="60" viewBox="0 0 144 60"><path d="M8 30 L124 30" stroke="#fff" stroke-width="8" stroke-linecap="round" fill="none"/>'
              f'<path d="M104 10 L132 30 L104 50" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>'
              f'<svg class="arrow" style="left:690px;top:330px" width="100" height="170" viewBox="0 0 100 170"><path d="M80 8 C80 100 60 136 20 136" stroke="#fff" stroke-width="8" stroke-linecap="round" fill="none"/>'
              f'<path d="M44 114 L18 136 L44 158" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>')
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="panel" style="top:78px;left:44px;right:44px;height:500px"></div>'
        f'{hero_box(1, a, "A", 78, 106)}{hero_box(1, b, "B", 598, 106)}{hero_box(1, c, "C", 338, 340)}{arrows}'
        f'<div style="position:absolute;top:604px;left:0;right:0;text-align:center"><div class="hd" style="font-size:52px">Note Names</div>'
        f'<div class="hd" style="font-size:122px;margin-top:2px">I Have, Who Has</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Treble clef · lines and spaces</div></div>'
        f'<div style="position:absolute;top:856px;left:0;right:0;display:flex;justify-content:center;gap:26px">'
        f'<div class="rib" style="font-size:27px;padding:6px 22px 7px">2 loop games · 24 cards each</div>'
        f'<div class="rib k" style="font-size:27px;padding:6px 22px 7px">Answer keys included</div></div>'
        f'<div class="band">Grades 3–6 <em>·</em> 48 cards <em>·</em> {TOTAL_PAGES} pages</div></div>')


def swm_over(size=230):
    return f'<div class="swm" style="font-size:{size}px">PREVIEW</div>'


def shot(src, w):
    return f'<div class="shot" style="width:{w}px"><img src="{src}"></div>'


def crop(src, w, h, x, y, scale):
    """A cropped piece of a 150-dpi page image (1275 x 1650): shows the box x,y,w/scale,h/scale of the page at the given scale."""
    return (f'<div class="shot" style="width:{w}px;height:{h}px"><img src="{src}" style="position:absolute;left:{-x * scale:.1f}px;top:{-y * scale:.1f}px;width:{1275 * scale:.1f}px"></div>')


CROP_STAFF = (356, 277, 65, 218, 0.62)   # w, h, x, y, scale: shows all of card 1 (dashed edges page x 76-626, y 230-652) with a margin on all four sides; the next card starts at x~650
CROP_KEY = (430, 181, 60, 261, 0.672)    # header + 5 whole rows of the key (rows are 42.9 page px tall); bottom must sit just under a row rule


def preview_square_1(img):
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:26px">Print, cut and play</div>'
        f'<div class="sub" style="font-size:29px;margin-top:8px">Six big cards a page, cut lines included</div>'
        f'<div style="position:absolute;left:0;right:0;top:214px;display:flex;justify-content:center"><div style="width:520px">{shot(img, 520)}</div></div>'
        f'<div class="rib" style="position:absolute;left:60px;top:300px;font-size:44px;line-height:1.05;padding:12px 24px 14px;transform:rotate(-4deg);z-index:6;box-shadow:6px 6px 0 #000">48<br>cards</div>'
        f'<div class="rib k" style="position:absolute;right:56px;top:520px;font-size:34px;line-height:1.1;padding:10px 20px 12px;transform:rotate(3deg);z-index:6;box-shadow:6px 6px 0 #000">2 loop<br>games</div>'
        f'{swm_over(230)}<div class="band">Read it <em>·</em> Name it <em>·</em> Pass it on <em>·</em> {TOTAL_PAGES} pages</div></div>')


def preview_square_2(c, k):
    def row(n, t, d, body):
        return (f'<div style="display:flex;align-items:center;gap:36px;width:900px">{body}<div style="width:430px">'
                f'<div style="display:flex;align-items:center;gap:14px;margin-bottom:10px"><span style="flex:none;width:52px;height:52px;border-radius:50%;background:{ACCENT};color:#fff;font-family:Oswald;font-weight:700;font-size:30px;text-align:center;line-height:52px">{n}</span>'
                f'<span class="hd" style="font-size:44px;text-align:left;line-height:1">{t}</span></div>'
                f'<div style="font-family:Oswald;font-weight:300;font-size:27px;line-height:1.25">{d}</div></div></div>')
    r1 = row(1, "Deal", "One card for every student. Extra cards go to confident readers.", crop(c, 430, 167, 60, 215, 0.372))
    r2 = row(2, "Read the staff", "The START card reads its Who has prompt. Everyone names the notes on their own card.", f'<div style="width:430px;display:flex;justify-content:center">{crop(c, *CROP_STAFF)}</div>')
    r3 = row(3, "Check the key", "The matching card answers and reads on, until the loop closes. The key has the order.", crop(k, *CROP_KEY))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:26px">How it works</div>'
        f'<div class="sub" style="font-size:29px;margin-top:8px">Three steps, no prep beyond cutting</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;padding-bottom:52px">{r1}{r2}{r3}</div>'
        f'{swm_over(230)}<div class="band">Deal <em>·</em> Read <em>·</em> Answer <em>·</em> one closed loop of 24</div></div>')


def preview_square_3(imgs):
    caps = [(PAGE_NAMES[P_TEACH], "Pacing and ideas"), (PAGE_NAMES[P_REF], "Lines, spaces, FACE"), (PAGE_NAMES[P_K1], "Order of play"), (PAGE_NAMES[P_TRACK], "Class record")]
    shots = "".join(f'<div style="width:208px;display:flex;flex-direction:column;align-items:center">{shot(imgs[i], 208)}'
                    f'<div class="lbl" style="font-size:22px;margin-top:18px;line-height:1.05">{caps[i][0]}</div>'
                    f'<div style="font-family:Oswald;font-weight:300;font-size:18px;text-align:center;margin-top:5px">{caps[i][1]}</div></div>' for i in range(4))
    pills = "".join(f'<div style="border:2px solid #000;border-radius:30px;padding:6px 22px;font-family:Oswald;font-weight:500;font-size:24px;letter-spacing:.06em;text-transform:uppercase">{t}</div>'
                    for t in ("Teacher notes", "Answer keys", "Tracking sheet"))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:26px">Keys and notes included</div>'
        f'<div class="sub" style="font-size:29px;margin-top:8px">Everything a sub or a new teacher needs</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:54px;padding-bottom:70px">'
        f'<div style="display:flex;gap:26px;align-items:flex-start">{shots}</div><div style="display:flex;gap:18px">{pills}</div>'
        f'<div style="font-family:Oswald;font-weight:300;font-size:28px;text-align:center;line-height:1.3">Pacing, differentiation and assessment ideas<br>A treble clef reference page and the order of play for all 48 cards</div></div>'
        f'{swm_over(230)}<div class="band">{TOTAL_PAGES} pages <em>·</em> 2 games <em>·</em> 48 cards <em>·</em> keys</div></div>')


# ------------------------------------------------------------------ render / build
def node_env():
    env = dict(os.environ)
    if not env.get("NODE_PATH"):
        env["NODE_PATH"] = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    return env


def render(jobs):
    path = os.path.join(BUILD, "jobs.json")
    with open(path, "w") as fh:
        json.dump(jobs, fh)
    subprocess.run(["node", RENDER_JS, path], check=True, env=node_env())


def write(name, text):
    p = os.path.join(BUILD, name)
    with open(p, "w") as fh:
        fh.write(text)
    return p


PAGE_LIST = [("Cover", 1), ("Teacher notes", 1), ("How to play", 1), ("Treble clef reference", 1), ("Game 1 cards (6 per page)", 4),
             ("Game 1 answer key", 1), ("Game 2 cards (6 per page)", 4), ("Game 2 answer key", 1), ("Student tracking sheet", 1), ("Terms of use and credits", 1)]


def upload_md():
    lst = "\n".join(f"- {n}: {c}" for n, c in PAGE_LIST)
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 160)

These fields follow the order of TpT's "Add a resource" form. Evergreen: no season and no pictures.

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL_PAGES} pages, US Letter.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages.

## 1. Title

```
{LISTING_TITLE}
```
({len(LISTING_TITLE)} characters; the limit is 80.) The thing and its format first, then the content and the grade band. Distinct from the 152 and 056 titles.

## 2. Description

```
Need a note-name game that works the first time and any month of the year? Note Names I Have, Who Has is two complete loop games for the music room, 24 cards each, with an answer key for every game. Hand out the cards, start the loop, and the whole class reads the treble staff, names the notes and answers in turn until the last card brings everyone back to the start. No pictures and no seasonal art: plain notation on big, easy-to-read cards.

Every card shows two notes on a treble staff and asks "Who has the notes ... ?" by naming another card's notes by letter. Game 1 uses only the five line notes, E G B D F. Game 2 uses the four space notes, F A C E, and ends with 8 review cards that mix a space note with a line note. No ledger lines, sharps or flats. Each game is one single closed loop of 24 cards. For music classes in grades 3 to 6.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
• Cover (1 page)
• Teacher notes with pacing, differentiation and assessment ideas (1 page)
• How to play: whole class, small groups, partners and variations (1 page)
• Treble clef reference: the lines, the spaces, EGBDF and FACE (1 page)
• Game 1, lines: 24 cards, 6 per page with cut lines (4 pages)
• Game 1 answer key with the order of play (1 page)
• Game 2, spaces and review: 24 cards, 6 per page with cut lines (4 pages)
• Game 2 answer key with the order of play (1 page)
• Student tracking sheet for reading the staff, letter names, line or space, and reading the prompt (1 page)
• Terms of use and credits (1 page)
Total: {TOTAL_PAGES} pages, 48 cards.

HOW IT WORKS
Print the cards on card stock and cut on the dashed lines. Deal one card to each student, start with the card marked START, and play until the card marked END brings the class back to the start. Card numbers are only for sorting. Use the answer keys to check the order. Every card in a game is different, and each "Who has" prompt matches exactly one card.

• Grades 3-6
• 2 games, 48 cards, two quarter notes on a treble staff
• Prints well in black and white, no prep beyond cutting
• Whole class, small group and partner versions

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.
```

## 3. Grades

3, 4, 5, 6.

## 4. Subjects and tags

- Subjects: {", ".join(SUBJECTS)}
- Tags: {", ".join(TAGS)}

## 5. Page count by section (totals {TOTAL_PAGES})

{lst}
- Total: {TOTAL_PAGES}

## 6. Standards

None cited by code. The teacher notes name the Responding and Connecting processes of the National Core Arts Standards in general terms and ask teachers to match them to their own curriculum.

## 7. Price

**${PRICE}** (small classroom item; evergreen).

## 8. Preview

Paid. Preview PDF: Game 1 cards 1–6 (page {P_C1}), Game 2 cards 1–6 (page {P_C2}), how to play (page {P_HOW}) and the Game 1 answer key (page {P_K1}), all watermarked.

## 9. Before you click publish

- Evergreen: no season check needed.
- Art: no pictures; cards and notation are drawn in code. Cover picture: three of the product's own cards, in olive (logged in tpt/_art/USAGE.md).
- Open owner question: logo beside HUDSON BEAT (see tpt/STYLE.md).
"""


def tpt_json():
    return {"price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media", "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS,
            "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
            "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png", "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"}}


def build():
    os.makedirs(BUILD, exist_ok=True)
    full = write("resource.html", html_doc(full_pages(), TITLE))
    prev = write("preview.html", html_doc(preview_pages(), "Preview"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}])
    for i in (P_TEACH, P_HOW, P_REF, P_C1, P_K1, P_K2, P_TRACK):       # clean (unwatermarked) page shots from the product PDF
        subprocess.run(["pdftoppm", "-png", "-r", "150", "-f", str(i), "-l", str(i), "-singlefile", PDF, os.path.join(BUILD, f"pg{i}")], check=True)
    sq = [write("cover.html", cover_square()),
          write("p1.html", preview_square_1(f"pg{P_C1}.png")),
          write("p2.html", preview_square_2(f"pg{P_C1}.png", f"pg{P_K1}.png")),
          write("p3.html", preview_square_3([f"pg{P_TEACH}.png", f"pg{P_REF}.png", f"pg{P_K1}.png", f"pg{P_TRACK}.png"]))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as fh:
        fh.write(upload_md())
    with open(TPT_JSON, "w") as fh:
        json.dump(tpt_json(), fh, indent=2)
        fh.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")


# ------------------------------------------------------------------ checks
NS = "{http://www.w3.org/2000/svg}"
SVG_RE = re.compile(r'<svg class="ns".*?</svg>', re.S)


def parse_svg(txt):
    return ET.fromstring(txt)


def f(el, k, d=0.0):
    return float(el.get(k, d))


def cp_of(el):
    return ord((el.text or "?")[0])


_GLYPH = {}


def glyph_box(cp):
    """Ink box of a Bravura glyph in staff spaces: (xmin, ymin, xmax, ymax), y up, origin at the glyph origin."""
    if not _GLYPH:
        from fontTools.ttLib import TTFont
        from fontTools.pens.boundsPen import BoundsPen
        font = TTFont(os.path.join(FONTS, "bravura.woff2"))
        gs, cm, upm = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm
        for c in (G_HEAD, G_WHOLE, G_CLEF):
            bp = BoundsPen(gs)
            gs[cm[c]].draw(bp)
            _GLYPH[c] = tuple(v / upm * 4 for v in bp.bounds)
    return _GLYPH[cp]


def check_extent(root, label, errs):
    """Every drawn shape and glyph sits inside the viewBox with padding at least its stroke width (and at least 1 unit)."""
    vb = [float(x) for x in root.get("viewBox").split()]
    W, H = vb[2], vb[3]
    for el in root.iter():
        tag = el.tag.replace(NS, "")
        sw = f(el, "stroke-width", 0.0) if el.get("stroke") not in (None, "none") else 0.0
        xs, ys = [], []
        if tag == "line":
            xs, ys = [f(el, "x1"), f(el, "x2")], [f(el, "y1"), f(el, "y2")]
        elif tag == "text":
            if el.get("font-family") == "Bravura":
                S = f(el, "font-size") / 4
                x0, y0b, x1, y1b = glyph_box(cp_of(el))
                xs = [f(el, "x") + x0 * S, f(el, "x") + x1 * S]
                ys = [f(el, "y") - y1b * S, f(el, "y") - y0b * S]
            else:
                fs = f(el, "font-size")
                wd = len((el.text or "").strip()) * 0.7 * fs
                cx = f(el, "x")
                xs = [cx - wd / 2, cx + wd / 2]
                ys = [f(el, "y") - 0.75 * fs, f(el, "y") + 0.25 * fs]
        else:
            continue
        pad = max(sw, 1.0)
        if min(xs) - sw / 2 < pad - 1e-6 or min(ys) - sw / 2 < pad - 1e-6 or max(xs) + sw / 2 > W - pad + 1e-6 or max(ys) + sw / 2 > H - pad + 1e-6:
            errs.append(f"{label}: a {tag} (stroke {sw}) is closer to the viewBox edge than max(stroke, 1)")


def read_staff(root, errs):
    """Re-read one staff svg from its geometry only. Returns a list of {'pitch','st','x'} (left to right), or None."""
    label = f'{root.get("data-kind")} {root.get("data-id")}'
    S, head_kind = f(root, "data-s"), root.get("data-head")
    sls = [el for el in root.iter(NS + "line") if el.get("class") == "sl"]
    if len(sls) != 5 or any(abs(f(l, "y1") - f(l, "y2")) > 0.02 for l in sls):
        errs.append(f"{label}: expected five horizontal staff lines, found {len(sls)}")
        return None
    ys = sorted(f(l, "y1") for l in sls)
    gaps = [ys[i + 1] - ys[i] for i in range(4)]
    if max(gaps) - min(gaps) > 0.02 or abs(gaps[0] - S) > 0.02:
        errs.append(f"{label}: staff lines unevenly spaced")
    if len({(round(f(l, "x1"), 1), round(f(l, "x2"), 1)) for l in sls}) != 1:
        errs.append(f"{label}: staff lines differ in length")
    if any(f(l, "stroke-width") < 0.12 * S for l in sls):
        errs.append(f"{label}: staff line too thin")
    yb = ys[-1]
    other = [l for l in root.iter(NS + "line") if l.get("class") not in ("sl", "bar", "stem")]
    if other:
        errs.append(f"{label}: unexpected lines (ledger lines are not used)")
    clefs = [t for t in root.iter(NS + "text") if t.get("class") == "clef"]
    allglyphs = [cp_of(t) for t in root.iter(NS + "text") if t.get("font-family") == "Bravura"]
    if len(clefs) != 1 or cp_of(clefs[0]) != G_CLEF or abs(f(clefs[0], "y") - (yb - S)) > 0.02:
        errs.append(f"{label}: treble clef missing or not sitting on the G line (second line from the bottom)")
    elif abs(f(clefs[0], "font-size") - 4 * S) > 0.02:
        errs.append(f"{label}: treble clef is the wrong size")
    if any(c in (0xE062, 0xE05C) for c in allglyphs):
        errs.append(f"{label}: a non-treble clef is drawn")
    bars = [l for l in root.iter(NS + "line") if l.get("class") == "bar"]
    if len(bars) != 1 or abs(f(bars[0], "y1") - yb) > 0.02 or abs(f(bars[0], "y2") - (yb - 4 * S)) > 0.02:
        errs.append(f"{label}: expected one barline spanning the staff")
    notes = []
    for g in root.iter(NS + "g"):
        if g.get("class") != "nt":
            continue
        head = next((t for t in g.iter(NS + "text") if t.get("class") == "head"), None)
        stems = [l for l in g.iter(NS + "line") if l.get("class") == "stem"]
        if head is None:
            errs.append(f"{label}: note without a head")
            continue
        want_cp = G_WHOLE if head_kind == "whole" else G_HEAD
        if cp_of(head) != want_cp or abs(f(head, "font-size") - 4 * S) > 0.02:
            errs.append(f"{label}: notehead glyph wrong for a {head_kind} note")
            continue
        raw = (yb - f(head, "y")) / (S / 2)
        st = round(raw)
        if abs(raw - st) > 0.02:
            errs.append(f"{label}: a notehead sits between a line and a space")
        if not 0 <= st <= 8:
            errs.append(f"{label}: a notehead at step {st} is outside the five lines and four spaces")
            continue
        hx = f(head, "x")
        hw = (WHOLE_W if head_kind == "whole" else HEAD_W) * S
        if head_kind == "whole":
            if stems:
                errs.append(f"{label}: a whole note has a stem")
        else:
            if len(stems) != 1:
                errs.append(f"{label}: step {st} note has {len(stems)} stems")
            else:
                l = stems[0]
                x1, y1, y2, swd = f(l, "x1"), f(l, "y1"), f(l, "y2"), f(l, "stroke-width")
                up = y2 < y1
                if abs(f(l, "x2") - x1) > 0.01:
                    errs.append(f"{label}: stem is not vertical")
                if up != (st < 4):
                    errs.append(f"{label}: step {st}: stem {'up' if up else 'down'}; notes below the middle line take stems up, the others down")
                want_x = hx + hw - swd / 2 if up else hx + swd / 2
                if abs(x1 - want_x) > 0.03 * S:
                    errs.append(f"{label}: step {st}: stem is not on the {'right' if up else 'left'} edge of the head")
                if abs(abs(y2 - y1) - (STEM_LEN - STEM_X) * S) > 0.03 * S and abs(abs(y2 - y1) - (STEM_LEN * S - STEM_X * S)) > 0.03 * S:
                    errs.append(f"{label}: step {st}: stem length off")
                if abs(y1 - (f(head, "y") + (-STEM_X if up else STEM_X) * S)) > 0.03 * S:
                    errs.append(f"{label}: step {st}: stem does not start at the head")
        notes.append({"pitch": pitch_from_step(st), "st": st, "x": hx + hw / 2, "hw": hw})
    notes.sort(key=lambda n: n["x"])
    if len(notes) > 1 and min(b["x"] - a["x"] for a, b in zip(notes, notes[1:])) < notes[0]["hw"] + 2.0 * S:
        errs.append(f"{label}: neighbouring notes crowd each other")
    if clefs and notes and notes[0]["x"] - notes[0]["hw"] / 2 < f(clefs[0], "x") + 2.684 * S + 0.5 * S:
        errs.append(f"{label}: first note too close to the clef")
    labs = sorted((f(t, "x"), (t.text or "").strip()) for t in root.iter(NS + "text") if t.get("class") == "lab")
    if root.get("data-kind") == "ref":
        if [l for _, l in labs] != [n["pitch"][0] for n in notes] or any(abs(lx - n["x"]) > 0.1 for (lx, _), n in zip(labs, notes)):
            errs.append(f"{label}: printed letter names differ from the notes drawn")
    elif labs:
        errs.append(f"{label}: a card staff must not print the answer")
    check_extent(root, label, errs)
    return notes


def card_blocks(html):
    out = {}
    for m in re.finditer(r'<div class="card" data-game="(\d)" data-n="(\d+)">(.*?)<!--/card-->', html, re.S):
        out[(int(m.group(1)), int(m.group(2)))] = m.group(3)
    return out


def prompt_of(block):
    wh = block.split('class="wh">', 1)[1]
    plain = re.sub(r"\s+\?", "?", " ".join(re.sub(r"<[^>]+>", " ", wh).split()))
    toks = re.findall(r'<span class="tk">([^<]+)</span>', wh)
    return toks, plain


def verify_data():
    errs = []
    for g in (1, 2):
        gm = GAMES[g]
        if len({syl(c) for c in gm["cards"].values()}) != 24:
            errs.append(f"game {g}: card data not 24 different letter sequences")
        cur, seen = 1, []
        for _ in range(24):
            seen.append(cur)
            cur = gm["next"][cur]
        if cur != 1 or sorted(seen) != list(range(1, 25)):
            errs.append(f"game {g}: loop data is not one closed cycle of 24")
    return errs


def verify_html():
    errs = []
    html = open(os.path.join(BUILD, "resource.html")).read()
    svgs = SVG_RE.findall(html)
    if len(svgs) != 48 + 3 + len(REF_STAVES):
        errs.append(f"staves: {len(svgs)}, expected {48 + 3 + len(REF_STAVES)}")
    # ---- reference page staves
    refs = {}
    for s in svgs:
        root = parse_svg(s)
        if root.get("data-kind") == "ref":
            e2 = []
            notes = read_staff(root, e2)
            errs += e2
            refs[root.get("data-id")] = notes
    for uid, (pitches, letters) in REF_STAVES:
        got = refs.get(uid)
        if got is None or [n["pitch"] for n in got] != pitches or [n["pitch"][0] for n in got] != letters:
            errs.append(f"reference staff {uid}: notes read back differ from {pitches}")
    if refs.get("ref-lines") and any(n["st"] % 2 for n in refs["ref-lines"]):
        errs.append("reference lines staff has a note in a space")
    if refs.get("ref-spaces") and any(n["st"] % 2 == 0 for n in refs["ref-spaces"]):
        errs.append("reference spaces staff has a note on a line")
    if [n["pitch"] for n in refs.get("ref-lines", [])] != ["E4", "G4", "B4", "D5", "F5"] or [n["pitch"] for n in refs.get("ref-spaces", [])] != ["F4", "A4", "C5", "E5"]:
        errs.append("reference staves are not E G B D F and F A C E")
    for p, L in zip(EXAMPLE[0], EXAMPLE[1]):
        if f"<b>{L}</b> on {place_name(p)}" not in html:
            errs.append(f"reference page text for {L} does not say '{place_name(p)}'")
    # ---- the games
    blocks = card_blocks(html)
    if set(blocks) != {(g, n) for g in (1, 2) for n in range(1, 25)}:
        errs.append(f"card blocks found: {len(blocks)}, expected 48 (two games of cards 1-24)")
        return errs
    deck = {}
    for g in (1, 2):
        gm = GAMES[g]
        read, prompts, marks, rvs, geo = {}, {}, {}, {}, {}
        for n in range(1, 25):
            b = blocks[(g, n)]
            roots = [parse_svg(x) for x in SVG_RE.findall(b)]
            if len(roots) != 1:
                errs.append(f"game {g} card {n}: {len(roots)} staves")
                continue
            e2 = []
            notes = read_staff(roots[0], e2)
            errs += e2
            if notes is None:
                continue
            if len(notes) != 2:
                errs.append(f"game {g} card {n}: {len(notes)} notes drawn, expected 2")
                continue
            read[n] = " ".join(x["pitch"][0] for x in notes)
            geo[n] = notes
            if [x["pitch"] for x in notes] != gm["cards"][n]["pitches"]:
                errs.append(f"game {g} card {n}: notation reads {[x['pitch'] for x in notes]} but the card data says {gm['cards'][n]['pitches']}")
            if roots[0].get("data-id") != f"L{g}-{n:02d}":
                errs.append(f"game {g} card {n}: staff id mismatch")
            if not re.search(rf'<span class="cn">{n}</span>', b):
                errs.append(f"game {g} card {n}: printed number missing")
            if f"Game {g}</span>" not in b:
                errs.append(f"game {g} card {n}: game label missing")
            toks, plain = prompt_of(b)
            prompts[n] = " ".join(toks)
            if not re.search(r"Who has the notes [A-G] then [A-G]\?$", plain):
                errs.append(f"game {g} card {n}: prompt does not read 'Who has the notes X then Y?' ({plain})")
            marks[n] = re.findall(r'data-mk="(\w+)"', b)
            rvs[n] = bool(re.search(r'data-rv="1"', b))
        if len(read) != 24:
            continue
        if len(set(read.values())) != 24:
            errs.append(f"game {g}: the 24 letter sequences are not all different")
        if len({tuple(x["pitch"] for x in geo[n]) for n in geo}) != 24:
            errs.append(f"game {g}: two cards show the same two notes")
        # content level, from the geometry
        for n, notes in geo.items():
            sts = [x["st"] for x in notes]
            if g == 1:
                if any(s % 2 for s in sts):
                    errs.append(f"game 1 card {n}: a note in a space")
                if rvs[n]:
                    errs.append(f"game 1 card {n}: marked REVIEW")
            else:
                spaces = [s for s in sts if s % 2]
                lines_ = [s for s in sts if s % 2 == 0]
                if rvs[n]:
                    if len(spaces) != 1 or len(lines_) != 1 or not {x["pitch"][0] for x in notes if x["st"] % 2 == 0} <= {"G", "B", "D"}:
                        errs.append(f"game 2 card {n}: a review card must pair one space note with one of G, B, D")
                elif lines_:
                    errs.append(f"game 2 card {n}: a non-review card has a line note")
        if g == 2 and sum(rvs.values()) != 8:
            errs.append(f"game 2: {sum(rvs.values())} review cards, expected 8")
        if g == 2 and sorted(n for n in rvs if rvs[n]) != list(range(17, 25)):
            errs.append("game 2: the review cards are not cards 17-24")
        # each prompt names exactly one card
        by_syl = {}
        for n, s in read.items():
            by_syl.setdefault(s, []).append(n)
        ptr = {}
        for n, p in prompts.items():
            hits = by_syl.get(p, [])
            if len(hits) != 1:
                errs.append(f"game {g} card {n}: prompt '{p}' matches {len(hits)} cards")
                continue
            if hits[0] == n:
                errs.append(f"game {g} card {n}: prompt names its own notes")
            ptr[n] = hits[0]
        if len(ptr) != 24:
            continue
        if sorted(ptr.values()) != list(range(1, 25)):
            errs.append(f"game {g}: every card must be named by exactly one prompt")
        cur, seen = 1, []
        for step in range(24):
            seen.append(cur)
            cur = ptr[cur]
            if cur == 1 and step < 23:
                errs.append(f"game {g}: loop returns to card 1 after only {step + 1} steps")
                break
        else:
            if cur != 1 or sorted(seen) != list(range(1, 25)):
                errs.append(f"game {g}: following the prompts from card 1 is not one closed loop of 24")
        end = [n for n in ptr if ptr[n] == 1]
        if len(end) != 1:
            errs.append(f"game {g}: {len(end)} cards point back at card 1")
        for n in range(1, 25):
            want = ["start"] if n == 1 else ["end"] if end and n == end[0] else []
            if marks[n] != want:
                errs.append(f"game {g} card {n}: start/end markers {marks[n]}, expected {want}")
        if seen != gm["order"] or end != [gm["end"]]:
            errs.append(f"game {g}: loop read from the printed prompts differs from the key data")
        if sum(1 for k in range(1, 25) if ptr[k] == k + 1) > 2:
            errs.append(f"game {g}: the loop follows card-number order too often")
        deck[g] = (read, ptr, seen)
        # ---- answer key page
        kp = [p for p in re.split(r'<section class="page', html) if f"data-game=\"{g}\"" in p and 'class="krow"' in p]
        if len(kp) != 1:
            errs.append(f"game {g}: key page not found")
            continue
        rows = re.findall(r'<tr class="krow" data-step="(\d+)" data-game="\d"><td class="c">\d+</td><td class="c kc">(\d+)</td><td class="c mkc">(\w*)</td><td class="ks">([^<]+)</td><td class="kcl">([^<]+)</td><td class="c kn">(\d+)</td></tr>', kp[0])
        if len(rows) != 24 or [int(r[0]) for r in rows] != list(range(1, 25)):
            errs.append(f"game {g} key: {len(rows)} rows")
            continue
        if [int(r[1]) for r in rows] != seen:
            errs.append(f"game {g} key: card order differs from the loop read from the cards")
        for r in rows:
            n, nx = int(r[1]), int(r[5])
            if r[3] != read[n] or ptr[n] != nx:
                errs.append(f"game {g} key step {r[0]}: row disagrees with card {n}")
            where = ", ".join(f"line {x['st'] // 2 + 1}" if x["st"] % 2 == 0 else f"space {(x['st'] - 1) // 2 + 1}" for x in geo[n])
            if r[4] != where + (" · review" if rvs[n] else ""):
                errs.append(f"game {g} key step {r[0]}: 'where the notes sit' does not match the staff of card {n} ({r[4]} vs {where})")
        if [r[2] for r in rows if r[2]] != ["START", "END"] or rows[0][2] != "START" or rows[-1][2] != "END":
            errs.append(f"game {g} key: START/END marks wrong")
        m = re.search(r'data-loop="\d">Loop: ([^<]+)</div>', kp[0])
        if not m or [int(x) for x in m.group(1).split(" → ")] != seen + [1]:
            errs.append(f"game {g} key: loop line differs from the loop")
    # ---- the cover's three cards: a real chain of the loop (each B's I have is the previous card's Who has), re-read from the notation
    hb = {m.group(1): m.group(0) for m in re.finditer(r'<div class="card hc" data-hero="(\w)".*?<!--/hero-->', html, re.S)}
    if sorted(hb) != ["A", "B", "C"]:
        errs.append(f"cover hero cards: found {sorted(hb)}")
    else:
        hs = {}
        for k2, b2 in hb.items():
            ro = [parse_svg(x) for x in SVG_RE.findall(b2)]
            e2 = []
            nn = read_staff(ro[0], e2)
            errs += e2
            hs[k2] = (" ".join(x["pitch"][0] for x in (nn or [])), " ".join(prompt_of(b2)[0]))
        if hs["A"][1] != hs["B"][0] or hs["B"][1] != hs["C"][0] or not all(hs[k2][0] in set(deck[1][0].values()) for k2 in hs if 1 in deck):
            errs.append(f"cover hero cards are not a real chain of the loop: {hs}")
    # theory statements on the pages
    text = " ".join(re.sub(r"<[^>]+>", " ", html).split())
    for need in ("Every Good Boy Does Fine", "spell FACE", "line 1 is E", "space 1 is F", "second line from the bottom", "That line is G",
                 "stems that point up", "stems that point down"):
        if need not in text:
            errs.append(f"missing theory sentence: {need}")
    return errs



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
    const sel = '.hcw, .rib, .hd, .sub, .store, .arrow, .shot, .lbl';
    const isText = e => e.matches('.hd, .sub, .store, .lbl');
    const rectOf = e => { if (!isText(e)) return e.getBoundingClientRect(); const rg = document.createRange(); rg.selectNodeContents(e); return rg.getBoundingClientRect(); };
    const items = [...document.querySelectorAll(sel)].map(e => [e, rectOf(e)]);
    const band = document.querySelector('.band').getBoundingClientRect();
    const name = e => (e.getAttribute('class') || e.tagName) + ':' + (e.innerText || '').trim().slice(0, 14).replace(/\s+/g, ' ');
    items.forEach(([e, r]) => {
      if (r.left < 14 || r.right > 986) out.push(name(e) + ' too close to a side edge');
      if (r.bottom > band.top - 6) out.push(name(e) + ' touches the bottom band');
      if (e.scrollWidth > e.clientWidth + 1 && e.matches('.hd,.sub')) out.push('text clipped: ' + e.innerText);
    });
    for (let i = 0; i < items.length; i++) for (let j = i + 1; j < items.length; j++) {
      const A = items[i][1], B = items[j][1];
      if (items[i][0].contains(items[j][0]) || items[j][0].contains(items[i][0])) continue;
      if (isText(items[i][0]) && isText(items[j][0])) continue;
      const gx = Math.max(A.left, B.left) - Math.min(A.right, B.right);
      const gy = Math.max(A.top, B.top) - Math.min(A.bottom, B.bottom);
      if (gx < 8 && gy < 8) out.push('too close or overlapping: ' + name(items[i][0]) + ' / ' + name(items[j][0]));
    }
    const panel = document.querySelector('.panel');
    if (panel) {
      const pr = panel.getBoundingClientRect();
      document.querySelectorAll('.hcw, .arrow').forEach(e => { const q = e.getBoundingClientRect();
        if (q.left < pr.left + 16 || q.right > pr.right - 16 || q.top < pr.top + 16 || q.bottom > pr.bottom - 16) out.push(name(e) + ' lacks 16px padding inside the colour panel'); });
      const heads = [...document.querySelectorAll('.hd')].map(e => parseFloat(getComputedStyle(e).fontSize));
      if (Math.max(...heads) < 120) out.push('big title line is under 12% of the height');
    }
    document.querySelectorAll('.card').forEach(cd => {
      const box = cd.getBoundingClientRect();
      cd.querySelectorAll('svg, .cn, .mk, .mkr, .wh, .lab, .lvt').forEach(ch => { const s = ch.getBoundingClientRect();
        if (s.left < box.left + 5 || s.right > box.right - 5 || s.top < box.top + 3 || s.bottom > box.bottom - 3) out.push('card content too close to the card edge: ' + ch.getAttribute('class')); });
    });
    return out;
  });
  console.log(JSON.stringify(r));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
"""

HOLIDAY_RE = r"winter|snow|holiday|christmas|december|santa|valentine|halloween|thanksgiving|easter|hanukkah|kwanzaa|ornament|reindeer|turkey|pumpkin"


def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(p.split()[0], p.split()[-5]) for p in out]


def load_json(name):
    return json.load(open(os.path.join(TPT, name)))


LAYOUT_JS = r"""
const { chromium } = require('playwright');
const url = require('url');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const out = [];
  const shotDir = process.argv[2];
  fs.mkdirSync(shotDir, { recursive: true });
  let shotN = 0;
  for (const f of process.argv.slice(3)) {
    const p = await b.newPage({ viewport: { width: 816, height: 1056 }, deviceScaleFactor: 4 });
    await p.goto(url.pathToFileURL(f).href, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const r = await p.evaluate(() => {
      const res = [];
      document.querySelectorAll('.page').forEach((pg, i) => {
        const pr = pg.getBoundingClientRect();
        const ft = pg.querySelector('.foot');
        const ftop = ft ? ft.getBoundingClientRect().top : pr.bottom;
        if (pg.scrollHeight > pg.clientHeight + 1) res.push(`page ${i + 1}: content overflows the page`);
        const boxes = [];
        pg.querySelectorAll('svg.ns, .card, .box, .refb, .step, .doc table, .doc p, .doc ul, .top, .cinstr, .loop').forEach(el => {
          if (ft && ft.contains(el)) return;
          const r = el.getBoundingClientRect();
          if (r.height === 0) return;
          if (r.bottom > ftop - 6) res.push(`page ${i + 1}: ${el.tagName}.${el.getAttribute('class')} bottom ${(r.bottom - ftop).toFixed(1)}px vs footer rule (needs <= -6)`);
          if (r.right > pr.right - 0.35 * 96 + 0.5 || r.left < pr.left + 0.35 * 96 - 0.5) res.push(`page ${i + 1}: element ${el.tagName}.${el.getAttribute('class')} too close to the page edge`);
          if (el.matches('.card, .box, .refb, .step')) boxes.push([el, r]);
        });
        for (let a = 0; a < boxes.length; a++) for (let c = a + 1; c < boxes.length; c++) {
          const A = boxes[a][1], C = boxes[c][1];
          if (boxes[a][0].contains(boxes[c][0]) || boxes[c][0].contains(boxes[a][0])) continue;
          const gx = Math.max(A.left, C.left) - Math.min(A.right, C.right);
          const gy = Math.max(A.top, C.top) - Math.min(A.bottom, C.bottom);
          if (gx < 8 && gy < 8) res.push(`page ${i + 1}: two boxes lack a gutter`);
        }
        // cards: everything inside a card keeps padding from the dashed cut line
        pg.querySelectorAll('.card').forEach(cd => {
          const box = cd.getBoundingClientRect();
          if (cd.scrollHeight > cd.clientHeight + 1 || cd.scrollWidth > cd.clientWidth + 1) res.push(`page ${i + 1}: card ${cd.dataset.n} content overflows its card`);
          cd.querySelectorAll('svg, .cn, .mk, .mkr, .wh, .lab, .lvt').forEach(ch => {
            const s = ch.getBoundingClientRect();
            if (s.left < box.left + 6 || s.right > box.right - 6 || s.top < box.top + 4 || s.bottom > box.bottom - 3) res.push(`page ${i + 1}: card ${cd.dataset.n} ${ch.tagName}.${ch.getAttribute('class')} too close to the cut line`);
          });
          const kids = [...cd.querySelectorAll('.ch, .lab, svg.ns, .wh')].map(e => e.getBoundingClientRect());
          for (let a = 0; a < kids.length - 1; a++) if (kids[a].bottom > kids[a + 1].top + 0.5) res.push(`page ${i + 1}: card ${cd.dataset.n} parts overlap`);
        });
        pg.querySelectorAll('.refb svg').forEach(sv => {
          const box = sv.closest('.refb').getBoundingClientRect();
          const s = sv.getBoundingClientRect();
          if (s.left < box.left + 4 || s.right > box.right - 4 || s.top < box.top + 2 || s.bottom > box.bottom - 2) res.push(`page ${i + 1}: a drawing is too close to its box edge`);
        });
        pg.querySelectorAll('.doc p, .doc li').forEach(el => {
          const range = document.createRange(); range.selectNodeContents(el);
          const rects = [...range.getClientRects()].filter(q => q.width > 1);
          const lines = {};
          rects.forEach(q => { const k = Math.round(q.top / 3); lines[k] = lines[k] ? [Math.min(lines[k][0], q.left), Math.max(lines[k][1], q.right)] : [q.left, q.right]; });
          const ks = Object.keys(lines).map(Number).sort((a, b) => a - b);
          if (ks.length >= 2) {
            const last = lines[ks[ks.length - 1]];
            const w = el.getBoundingClientRect().width;
            const txt = el.innerText.trim().split(/\s+/);
            if (last[1] - last[0] < 0.12 * w && txt.length > 6) res.push(`page ${i + 1}: short last line in "${el.innerText.trim().slice(0, 40)}..."`);
          }
        });
        let maxb = 0;
        pg.querySelectorAll('*').forEach(el => { if (ft && ft.contains(el)) return; if (el.closest('.wm')) return; const r = el.getBoundingClientRect(); if (r.height > 0 && r.width > 0 && el.children.length === 0) maxb = Math.max(maxb, r.bottom); });
        if (i > 0 && ftop - maxb > 90) res.push(`page ${i + 1}: blank band of ${(ftop - maxb).toFixed(0)}px above the footer`);
      });
      return res;
    });
    out.push(...r.map(x => f.split('/').pop() + ': ' + x));
    // rendered-pixel check input: screenshot every notation staff and corner icon on its own
    if (f.endsWith('resource.html')) {
      const handles = await p.$$('svg.ns');
      for (const h of handles) {
        const name = shotDir + '/s' + String(shotN++).padStart(4, '0') + '.png';
        await h.screenshot({ path: name });
      }
    }
    await p.close();
  }
  await b.close();
  console.log(JSON.stringify(out));
})().catch(e => { console.error(e); process.exit(1); });
"""


def verify_layout():
    js = os.path.join(BUILD, "layout.js")
    with open(js, "w") as fh:
        fh.write(LAYOUT_JS)
    files = [os.path.join(BUILD, "resource.html"), os.path.join(BUILD, "preview.html")]
    if not all(os.path.exists(x) for x in files):
        return ["build html missing: run gen.py first"]
    shots = os.path.join(BUILD, "svgshots")
    if os.path.isdir(shots):
        for x in os.listdir(shots):
            os.remove(os.path.join(shots, x))
    r = subprocess.run(["node", js, shots, *files], capture_output=True, text=True, env=node_env())
    if r.returncode != 0:
        return [f"layout script failed: {r.stderr[-300:]}"]
    errs = json.loads(r.stdout.strip().splitlines()[-1])
    # rendered-pixel check: the outer ring of every staff and icon screenshot must be clean white (nothing clipped by its svg box)
    from PIL import Image
    names = sorted(os.listdir(shots))
    want = 48 + 3 + len(REF_STAVES)
    if len(names) != want:
        errs.append(f"svg screenshots: {len(names)}, expected {want}")
    for nme in names:
        im = Image.open(os.path.join(shots, nme)).convert("L")
        px = im.load()
        w, h = im.size
        ring = 4          # device pixels (1 CSS px at 4x)
        bad = any(px[x, y] < 235 for x in range(w) for y in list(range(0, ring)) + list(range(h - ring, h))) or \
            any(px[x, y] < 235 for y in range(h) for x in list(range(0, ring)) + list(range(w - ring, w)))
        if bad:
            errs.append(f"rendered pixels: ink touches the edge of {nme}")
    return errs


def verify_crops():
    """The how-it-works mock-up crops must end on whole rows / keep a margin round the art (measured on the 150-dpi page images)."""
    errs = []
    from PIL import Image
    k = Image.open(os.path.join(BUILD, f"pg{P_K1}.png")).convert("L")
    w, h, x, y, sc = CROP_KEY
    bottom = y + h / sc
    rules = [yy for yy in range(0, k.size[1]) if all(k.getpixel((xx, yy)) < 100 for xx in range(100, 400, 7))]
    if not any(2 <= bottom - r <= 14 for r in rules):
        errs.append(f"key mock-up crop ends at page y={bottom:.0f}, not just under a table row rule (rules at {rules[:12]})")
    c = Image.open(os.path.join(BUILD, f"pg{P_C1}.png")).convert("L")
    w, h, x, y, sc = CROP_STAFF
    box = (int(x), int(y), int(x + w / sc), int(y + h / sc))
    cl = box[0] - 0, box[1], box[2], box[3]
    if not (8 <= 76 - box[0] <= 22 and 8 <= box[2] - 626 <= 22 and 8 <= 230 - box[1] and 8 <= box[3] - 652):
        errs.append(f"staff mock-up: crop {box} must hold card 1 (x 76-626, y 230-652) whole with an 8+ page-px margin and not reach the next card (x 650)")
    return errs


def verify_images():
    errs = verify_crops()
    from PIL import Image
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        name = os.path.basename(p)
        im = Image.open(p).convert("L")
        if im.size != (2000, 2000):
            errs.append(f"{name}: not 2000x2000")
            continue
        px = im.load()
        rows = [sum(1 for x in range(0, 2000, 8) if px[x, y] < 200) for y in range(0, 2000, 2)]
        ytop = 2000
        for y in range(1999, 0, -1):
            if px[2, y] < 60 and px[1997, y] < 60:
                ytop = y
            else:
                break
        for edge, pts in (("top", [(x, y) for x in range(0, 2000, 2) for y in range(0, 14)]),
                          ("left", [(x, y) for x in range(0, 14) for y in range(0, ytop - 4, 2)]),
                          ("right", [(x, y) for x in range(1986, 2000) for y in range(0, ytop - 4, 2)])):
            if any(px[x, y] < 235 for x, y in pts):
                errs.append(f"{name}: art or ink touches the {edge} edge")
        if ytop > 1990 or ytop < 1700:
            errs.append(f"{name}: bottom band not found (starts at {ytop})")
        elif any(px[x, y] > 40 for x in list(range(0, 6)) + list(range(1994, 2000)) for y in range(ytop + 40, 2000)):
            errs.append(f"{name}: bottom band is not solid black to the edge")
        run = best = 0
        for y in range(120, ytop, 2):
            if rows[y // 2] == 0:
                run += 2
                best = max(best, run)
            else:
                run = 0
        if best > 200:
            errs.append(f"{name}: blank band of {best}px")
        last = max((y for y in range(0, ytop, 2) if rows[y // 2] > 0), default=0)
        if ytop - last > 200:
            errs.append(f"{name}: {ytop - last}px blank above the bottom band")
        cols = [x for x in range(0, 2000, 2) if any(px[x, y] < 200 for y in range(120, ytop - 4, 4))]
        if cols and (min(cols) < 40 or max(cols) > 1960):
            errs.append(f"{name}: content within 40px of the left or right edge")
    return errs


def verify_files():
    errs = []
    from pypdf import PdfReader
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON, os.path.join(TPT, "STYLE.md"), RENDER_JS]:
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
    texts = [" ".join((pg.extract_text() or "").split()) for pg in rd.pages]
    for i, t in enumerate(texts):
        if len(t) < 40:
            errs.append(f"PDF page {i + 1} looks blank")
        if "PREVIEW" in t.upper():
            errs.append(f"product PDF page {i + 1} carries a PREVIEW watermark")
        if i + 1 != 1 and f"Page {i + 1}" not in t and f"Page {i + 1}".upper() not in t.upper():
            errs.append(f"PDF page {i + 1} does not print its own page number")
    for pg, name in PAGE_NAMES.items():
        if pg == P_COVER:
            continue
        if name.lower() not in texts[pg - 1].lower():
            errs.append(f"page {pg} does not show its name '{name}'")
    full_pages()
    for frm, to, text in XREFS:
        if text not in texts[frm - 1]:
            errs.append(f"page {frm}: cross-reference text '{text}' not found")
    # every "page N" / "pages N–M" mention names a real page and the thing it points at
    for i, t in enumerate(texts):
        for m in re.finditer(r"(?i)\bpages? (\d+)(?:–(\d+))?", t):
            a, b = int(m.group(1)), int(m.group(2) or m.group(1))
            if a < 1 or b > TOTAL_PAGES or b < a:
                errs.append(f"page {i + 1}: reference '{m.group(0)}' is outside the {TOTAL_PAGES}-page file")
        for m in re.finditer(r"(?i)(reference page) \(page (\d+)\)", t):
            if int(m.group(2)) != P_REF:
                errs.append(f"page {i + 1}: '{m.group(0)[:50]}' points at the wrong page")
    teach, terms, how = texts[P_TEACH - 1], texts[P_TERMS - 1], texts[P_HOW - 1]
    for need in (f"pages {P_C1}–{P_C1 + 3}", f"pages {P_C2}–{P_C2 + 3}", f"page {P_K1}", f"page {P_K2}", f"page {P_HOW}", f"page {P_REF}"):
        for nm, tx in (("teacher notes", teach), ("terms", terms)):
            if need not in tx and not (nm == "terms" and need in (f"page {P_HOW}",) and False):
                errs.append(f"{nm} page lacks the reference '{need}'")
    for need in (f"pages {P_C1}–{P_C1 + 3}", f"pages {P_C2}–{P_C2 + 3}", f"page {P_REF}", f"page {P_K1}", f"page {P_K2}"):
        if need not in how:
            errs.append(f"how-to-play page lacks the reference '{need}'")
    # the numbered steps on the how-to page are 1..4 in order
    if not all(re.search(rf"(?<!\d){n}(?!\d)", how) for n in range(1, 5)):
        errs.append("how-to-play steps 1-4 not all present")
    prd = PdfReader(PREVIEW_PDF)
    for i in range(4):
        t = prd.pages[i].extract_text() or ""
        if t.count("PREVIEW") != 1:
            errs.append(f"preview PDF page {i + 1}: expected exactly one PREVIEW watermark")
        want = PAGE_NAMES[PREVIEW_PAGES[i]]
        if want.lower() not in t.lower():
            errs.append(f"preview PDF page {i + 1} is not '{want}'")
    errs += verify_images()
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    else:
        title = m.group(1).strip()
        if len(title) > 80:
            errs.append(f"UPLOAD.md: title is {len(title)} chars")
        if re.search(HOLIDAY_RE, title, re.I):
            errs.append("UPLOAD.md: seasonal word in the title")
        for other in ("056-holiday-rhythm-i-have-who-has", "152-rhythm-i-have-who-has"):
            old = re.search(r'LISTING_TITLE = "(.+?)"', open(os.path.join(TPT, other, "gen.py")).read())
            if old and title.lower() == old.group(1).lower():
                errs.append(f"UPLOAD.md: title equals the {other[:3]} title")
        if not title.startswith("Note Names I Have, Who Has"):
            errs.append("UPLOAD.md: the thing and its format should come first in the title")
    for need in (f"${PRICE}", f"{TOTAL_PAGES} pages", "48 cards"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    sec = up.split("## 5. Page count by section")[1].split("##")[0]
    nums = [int(x) for x in re.findall(r"^- (?!Total)[^\n]*: (\d+)$", sec, re.M)]
    if sum(nums) != TOTAL_PAGES:
        errs.append(f"UPLOAD.md page list sums to {sum(nums)}, PDF has {TOTAL_PAGES}")
    desc = up.split("## 2. Description")[1].split("## 3.")[0]
    dn = [int(x) for x in re.findall(r"^• [^\n]*\((\d+) pages?\)", desc, re.M)]
    if sum(dn) != TOTAL_PAGES:
        errs.append(f"UPLOAD.md description page list sums to {sum(dn)}, PDF has {TOTAL_PAGES}")
    low = up.lower()
    for bad in ("checked by hand", "handmade", "recomputed", "classroom-tested", "classroom tested", "hand-checked"):
        if bad in low:
            errs.append(f"UPLOAD.md says '{bad}'")
    tj = json.load(open(TPT_JSON))
    tags, subs = set(load_json("TAG-OPTIONS.json")["options"]), set(load_json("SUBJECT-OPTIONS.json"))
    if any(t not in tags for t in tj["tags"]) or any(s not in subs for s in tj["subjects"]):
        errs.append("tpt.json tags or subjects invalid")
    if tj.get("pages") != TOTAL_PAGES or tj["price"] != PRICE or not 1 <= len(tj["grades"]) <= 4:
        errs.append("tpt.json pages, price or grades mismatch")
    first = texts[0].lower()
    if f"{TOTAL_PAGES} pages" not in first or "48 cards" not in first:
        errs.append("cover text does not state the page and card counts")
    if "please leave a rating" not in up.lower() or "follow the hudson beat store" not in up.lower():
        errs.append("UPLOAD.md lacks the standard closing lines")
    if "rate this resource" not in terms.lower():
        errs.append("terms page lacks the rating request")
    allt = " ".join(texts).lower()
    everything = allt + " " + up.lower() + " " + open(TPT_JSON).read().lower()
    if re.search(HOLIDAY_RE, everything, re.I):
        errs.append("a holiday or season word appears in the product, listing or tpt.json")
    if re.search(r"\bai\b|artificial intelligence|ai-generated|generated by", everything):
        errs.append("a mention of AI appears")
    if re.search(r"<img", open(os.path.join(BUILD, "resource.html")).read()):
        errs.append("the product pages contain a picture (img): this edition is notation only")
    for bad in ("qa ", "checker", "recomputed", "verified by code"):
        if bad in allt.replace("answer keys are verified", ""):
            errs.append(f"buyer-facing text contains internal wording '{bad}'")
    for bad in ("colour", "favourite", "rhythmn"):
        if bad in allt:
            errs.append(f"non-US spelling '{bad}'")
    return errs


def verify_cover_dom():
    js = os.path.join(BUILD, "cover-check.js")
    with open(js, "w") as fh:
        fh.write(COVER_JS)
    out = []
    for n in ("cover.html", "p1.html", "p2.html", "p3.html"):
        r = subprocess.run(["node", js, os.path.join(BUILD, n)], capture_output=True, text=True, env=node_env())
        if r.returncode != 0:
            return [f"cover check failed: {r.stderr[-300:]}"]
        res = json.loads(r.stdout.strip().splitlines()[-1])
        if n != "cover.html":
            res = [x for x in res if "too close or overlapping" not in x and "colour panel" not in x]
        out += [f"{n}: {x}" for x in res]
    return out


def check():
    errs = verify_data()
    errs += verify_html()
    errs += verify_layout()
    errs += verify_cover_dom()
    errs += verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        sys.exit(1)
    print(f"CHECK OK: 48 cards, 3 cover cards and {len(REF_STAVES)} reference staves re-read from the drawn SVG (five staff lines, treble clef on the G line, every notehead's pitch from its height, "
          f"stem side and direction, no ledger lines) and equal to the card data; Game 1 only line notes E G B D F, Game 2 only space notes F A C E plus 8 marked review cards; "
          f"all 24 letter sequences differ in each game, each printed prompt names exactly one card, and both games are one single closed loop of 24 "
          f"(card 1 back to card 1 after 24 steps); keys, START/END markers and loop lines agree; no ink on svg edges; layout clear; cover elements clear of each other; "
          f"PDF {TOTAL_PAGES} Letter pages, preview 4 (one watermark each); images 2000x2000 with clean edges; cross-references, UPLOAD.md and tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
