#!/usr/bin/env python3
"""Key Signature Task Cards (TpT 192): 40 cards, name the major key or write the signature, sharps and flats, grades 5-9.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify every drawn signature (clef, kind, order, staff position), every answer, claims, placeholders, layout, pages, fonts, files

Structure follows tpt/180-rhythm-reading-task-cards-level-2 (card pages, record sheets, key pages, scoot page, second render pass for the cover mock-up)
and the staff drawing of tpt/183-major-scales-and-key-signatures-level-2 (Bravura clef and accidental glyphs placed on staff steps).

Model: a card is (level, type, key, clef). Types: name (read a signature, write the major key), write (key given: draw the signature, write how many signs and
their letters in order), choose (read a signature, pick A, B or C), last (name the last sharp or flat). Major keys only, so every signature has exactly one answer.
`--check` does not trust the data: it parses the drawn SVG of every card, key entry, reference staff and cover/preview card, re-derives the clef, the kind, the
number, the letters and the staff position of every sharp and flat from its y coordinate, recomputes the major key by the rules taught on the reference page and
compares it with the answer printed on the key and with the data behind the card.
"""
import json
import os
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

SLUG = "key-signature-task-cards"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#B3502B"   # terracotta clay: covers 168-191 are fuchsia, teal, indigo, brown, orange-gold, rose, yellow, slate, sand, red, tangerine, purple, wine, green, navy, lime, magenta, cyan, olive...; none is a mid clay orange-brown
ACC_TXT = "#8E3A1B"
LIGHT = "#F0B79D"
TITLE = "Key Signature Task Cards"
LISTING_TITLE = "Key Signature Task Cards | Name the Major Key, Sharps and Flats, Scoot | Gr 5-9"
PRICE = "4.50"
GRADES_TXT = "5\u20139"
EN = "\u2013"

# ------------------------------------------------------------------ music model
LETTERS = "CDEFGAB"
CLEF_GLYPH = {"treble": 0xE050, "bass": 0xE062}
GLYPH_CLEF = {v: k for k, v in CLEF_GLYPH.items()}
CLEF_W = {"treble": 2.684, "bass": 2.736}                  # advance in staff spaces (Bravura)
CLEF_UP = {"treble": 4.392, "bass": 1.048}                 # ink above / below the glyph origin, staff spaces
CLEF_DN = {"treble": 2.633, "bass": 2.54}
WANT_ANCHOR_STEP = {"treble": 2, "bass": 6}                # step of the G line / F line (bottom line = step 0, each half space = 1)
ACC_GLYPH = {"#": 0xE262, "b": 0xE260}
GLYPH_ACC = {v: k for k, v in ACC_GLYPH.items()}
ACC_W = {"#": 0.996, "b": 0.904}
ACC_Y = {"#": (-1.392, 1.4), "b": (-0.7, 1.756)}          # ink below / above the glyph origin, staff spaces (y grows downwards in the drawing)
ACC_NAME = {"#": "sharp", "b": "flat"}

KEYS = ["C", "G", "D", "A", "E", "B", "F#", "C#", "F", "Bb", "Eb", "Ab", "Db", "Gb", "Cb"]
KEY_N = {"C": 0, "G": 1, "D": 2, "A": 3, "E": 4, "B": 5, "F#": 6, "C#": 7, "F": -1, "Bb": -2, "Eb": -3, "Ab": -4, "Db": -5, "Gb": -6, "Cb": -7}
ORDER_SHARPS = "FCGDAEB"
ORDER_FLATS = "BEADGCF"
# staff step of every sign in the signature, in order (bottom line = 0): treble F5 C5 G5 D5 A4 E5 B4 / B4 E5 A4 D5 G4 C5 F4;
# bass F3 C3 G3 D3 A2 E3 B2 / B2 E3 A2 D3 G2 C3 F3
SIG_STEPS = {"treble": {"#": [8, 5, 9, 6, 3, 7, 4], "b": [4, 7, 3, 6, 2, 5, 1]},
             "bass": {"#": [6, 3, 7, 4, 1, 5, 2], "b": [2, 5, 1, 4, 0, 3, 6]}}


def key_kind(key):
    n = KEY_N[key]
    return "#" if n > 0 else "b" if n < 0 else ""


def key_count(key):
    return abs(KEY_N[key])


def sig_letters(key):
    n = KEY_N[key]
    return list(ORDER_SHARPS[:n]) if n > 0 else list(ORDER_FLATS[:-n]) if n < 0 else []


def count_word(key):
    n = key_count(key)
    return "no sharps or flats" if n == 0 else f"{n} {ACC_NAME[key_kind(key)]}{'s' if n != 1 else ''}"


def write_ans(key):
    """ASCII answer of a 'write' card: count and letters in order."""
    if key_count(key) == 0:
        return "none"
    k = key_kind(key)
    return f"{count_word(key)}: " + " ".join(l + k for l in sig_letters(key))


def last_ans(key):
    return sig_letters(key)[-1] + key_kind(key)


# ------------------------------------------------------------------ the 40 cards
NAME_T, WRITE_T, CHOOSE_T, LAST_T = "name", "write", "choose", "last"
TYPE_NAME = {NAME_T: "Name the key", WRITE_T: "Write the signature", CHOOSE_T: "Choose the key", LAST_T: "Find the last sign"}
TYPE_SHORT = {NAME_T: "write the major key", WRITE_T: "write how many and which", CHOOSE_T: "write A, B or C", LAST_T: "write the last sharp or flat"}
LEVEL_NAME = {1: "Level 1", 2: "Level 2", 3: "Level 3"}
LEVEL_KEYS = {1: "up to 3 sharps or flats", 2: "up to 5 sharps or flats", 3: "up to 7 sharps or flats"}
LEVEL_CARDS = {1: (1, 14), 2: (15, 28), 3: (29, 40)}
T, B = "treble", "bass"
SPEC = [
    # level 1: C G D A F Bb Eb
    (1, NAME_T, "G", T), (1, NAME_T, "F", B), (1, WRITE_T, "D", T), (1, CHOOSE_T, "Bb", T), (1, NAME_T, "A", B), (1, LAST_T, "Eb", T), (1, NAME_T, "Eb", B),
    (1, WRITE_T, "F", B), (1, CHOOSE_T, "D", B), (1, NAME_T, "C", T), (1, LAST_T, "A", B), (1, WRITE_T, "G", T), (1, CHOOSE_T, "Eb", T), (1, NAME_T, "Bb", B),
    # level 2: adds E B Ab Db
    (2, NAME_T, "E", T), (2, NAME_T, "Ab", B), (2, WRITE_T, "E", B), (2, CHOOSE_T, "B", T), (2, LAST_T, "Ab", T), (2, NAME_T, "Db", T), (2, WRITE_T, "Ab", T),
    (2, NAME_T, "B", B), (2, CHOOSE_T, "Db", B), (2, LAST_T, "E", B), (2, NAME_T, "A", T), (2, WRITE_T, "Db", B), (2, NAME_T, "Eb", T), (2, CHOOSE_T, "Ab", B),
    # level 3: adds F# C# Gb Cb
    (3, NAME_T, "F#", T), (3, NAME_T, "Gb", B), (3, WRITE_T, "C#", T), (3, CHOOSE_T, "Cb", T), (3, LAST_T, "F#", B), (3, NAME_T, "C#", B),
    (3, WRITE_T, "Gb", T), (3, NAME_T, "Cb", T), (3, CHOOSE_T, "C#", B), (3, WRITE_T, "Cb", B), (3, LAST_T, "Gb", T), (3, NAME_T, "Ab", T),
]
NCARDS = len(SPEC)


def options_for(key, n):
    """Three distinct major keys, the right one in slot n % 3. Wrong ones are the neighbours on the circle of fifths (one sign more or fewer)."""
    order = sorted(KEYS, key=lambda k: KEY_N[k])
    i = order.index(key)
    cand = [order[j] for j in (i - 1, i + 1, i - 2, i + 2) if 0 <= j < len(order)]
    wrong = cand[:2]
    slot = n % 3
    opts = wrong[:]
    opts.insert(slot, key)
    return opts


def make_cards():
    cards = []
    for i, (lv, typ, key, clef) in enumerate(SPEC):
        n = i + 1
        c = dict(n=n, level=lv, typ=typ, key=key, clef=clef)
        if typ == CHOOSE_T:
            c["opts"] = options_for(key, n)
        cards.append(c)
    return cards


CARDS = make_cards()
PER_PAGE = 8
N_CARDPAGES = NCARDS // PER_PAGE            # 5
ROUNDS = N_CARDPAGES
N_REC = 2
REC_PER = NCARDS // N_REC
KEY_PER = 20
N_KEY = NCARDS // KEY_PER
P_COVER, P_TEACH, P_REF, P_SCOOT = 1, 2, 3, 4
P_CARD0 = 5
P_REC0 = P_CARD0 + N_CARDPAGES
P_KEY0 = P_REC0 + N_REC
P_TERMS = P_KEY0 + N_KEY
TOTAL_PAGES = P_TERMS


def key_page_no(n):
    return P_KEY0 + (n - 1) // KEY_PER


# ------------------------------------------------------------------ text helpers
CSS_AC = ".ac { font-family: 'Bravura'; font-size: 1.16em; font-weight: 400; line-height: 0; position: relative; display: inline; vertical-align: baseline; margin: 0 .04em 0 .05em; }\n.ac.s { top: -.35em; }\n.ac.f { top: -.217em; }"


def ac(a):
    return f'<span class="ac {"s" if a == "#" else "f"}">&#x{ACC_GLYPH[a]:X};</span>'


def nm(name):
    """'Bb' -> B + flat glyph (html)."""
    return name[0] + (ac(name[1:]) if name[1:] else "")


def major(key):
    return f"{nm(key)} major"


def fx(v):
    return f"{v:.2f}"


def gl(cp, x, y, size, cls="", fill="#000", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{fx(x)}" y="{fx(y)}" font-family="Bravura" font-size="{fx(size)}" fill="{fill}"{extra}>&#x{cp:X};</text>'


# ------------------------------------------------------------------ staff drawing
TOPK, BOTK = 2.4, 2.2
S_CARD = 7.0
S_KEY = 4.6
CARD_STAFF_W = 220.0
MIN_GAP = 2.4        # pt: 8 px at 250 dpi is 2.3 pt


def clef_end(clef, S):
    return 3.0 + CLEF_W[clef] * S


def sig_pitch(S):
    return S * 1.0 + max(0.6 * S, 3.0)


def sig_x(clef, S, i):
    return clef_end(clef, S) + max(1.0 * S, 3.5) + i * sig_pitch(S)


def staff_svg(clef, key, w, S, ctx, px=None, style="display:block", cls="ns"):
    """One staff with the clef and the signature of `key` (None or 'blank' = clef only). px = width in CSS px (else pt)."""
    top = TOPK * S
    h = (TOPK + 4 + BOTK) * S
    sig = key if key and key != "blank" else None
    if px:
        size = f'width="{px}px" height="{h * px / w:.1f}px"'
    else:
        size = f'width="{fx(w)}pt" height="{fx(h)}pt"'
    o = [f'<svg class="{cls}" data-ctx="{ctx}" data-s="{S}" data-clef="{clef}" data-key="{sig or ("blank" if key == "blank" else "")}" xmlns="http://www.w3.org/2000/svg" '
         f'viewBox="0 0 {fx(w)} {fx(h)}" {size} style="{style}">']
    for k in range(5):
        y = top + k * S
        o.append(f'<line class="sl" x1="2.00" y1="{fx(y)}" x2="{fx(w - 2)}" y2="{fx(y)}" stroke="#000" stroke-width="{fx(0.13 * S)}"/>')
    o.append(gl(CLEF_GLYPH[clef], 3.0, top + 4 * S - WANT_ANCHOR_STEP[clef] * S / 2, 4 * S, "clef"))
    if sig and KEY_N[sig]:
        kind = key_kind(sig)
        for i in range(key_count(sig)):
            y = top + 4 * S - SIG_STEPS[clef][kind][i] * S / 2
            o.append(gl(ACC_GLYPH[kind], sig_x(clef, S, i), y, 4 * S, "ksa", "#000", f' data-acc="{kind}"'))
    o.append("</svg>")
    return "".join(o)


def staff_h(S):
    return (TOPK + 4 + BOTK) * S


# ------------------------------------------------------------------ instruction and answer text
def instr_html(c):
    k, t = c["key"], c["typ"]
    if t == NAME_T:
        return "Name the major key of this key signature."
    if t == CHOOSE_T:
        return "Which major key has this key signature? Write A, B or C."
    if t == LAST_T:
        kind = "sharp" if KEY_N[k] > 0 else "flat"
        return f"Name the last {kind} in this signature: the one farthest from the clef."
    return (f"Draw the key signature of {major(k)} on the staff. Then write how many {'sharps' if KEY_N[k] > 0 else 'flats'} it has and name them in order.")


def answer_ascii(c):
    t, k = c["typ"], c["key"]
    if t == NAME_T:
        return f"{k} major"
    if t == WRITE_T:
        return write_ans(k)
    if t == LAST_T:
        return last_ans(k)
    return "ABC"[c["opts"].index(k)] + ": " + f"{k} major"


def answer_html(c):
    t, k = c["typ"], c["key"]
    if t == NAME_T:
        return major(k)
    if t == WRITE_T:
        if key_count(k) == 0:
            return "no sharps or flats"
        kind = key_kind(k)
        return f"{count_word(k)}: " + " ".join(nm(l + kind) for l in sig_letters(k))
    if t == LAST_T:
        return nm(last_ans(k))
    return "ABC"[c["opts"].index(k)] + ": " + major(k)


# ------------------------------------------------------------------ fonts, css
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
.top .t { font-size: 25pt; }
.top .t small { display: block; font-family: 'Oswald'; font-weight: 300; text-transform: none; font-size: 12pt; letter-spacing: 0; margin-top: 4pt; }
.tag { text-align: right; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag .lv.ak { background: ACCENT; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.name { display: flex; gap: 18pt; font-size: 12pt; margin: 9pt 0 5pt; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.6in; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; margin-top: auto; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.cutnote { font-size: 9.5pt; font-style: italic; margin: 5pt 0 4pt; }
.grid { flex: 1; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: repeat(4, 1fr); margin-bottom: 5pt; }
.cd { border: 1pt dashed #444; padding: 8pt 10pt 6pt; display: flex; flex-direction: column; overflow: hidden; background: #fff; }
.cd .hd { display: flex; align-items: center; gap: 6pt; }
.cd .num { flex: 0 0 auto; min-width: 24pt; text-align: center; background: #fff; border: 1.6pt solid #000; border-radius: 6pt; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; line-height: 1; padding: 3pt 5pt 3.5pt; }
.cd .ty { flex: 1; font-family: 'Oswald'; font-weight: 700; font-size: 11.5pt; text-transform: uppercase; letter-spacing: .02em; line-height: 1.2; white-space: nowrap; }
.cd .lvb { flex: 0 0 auto; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 500; font-size: 8.5pt; letter-spacing: .06em; text-transform: uppercase; padding: 2pt 5pt 2.5pt; border-radius: 3pt; line-height: 1; white-space: nowrap; }
.cd .ins { font-size: 10pt; line-height: 1.2; margin: 5pt 0 3pt; min-height: 24pt; }
.cd svg { flex-shrink: 0; margin-top: 1pt; }
.cd .opts { margin-top: 3pt; font-size: 10.5pt; line-height: 1.15; display: flex; gap: 14pt; }
.cd .opt { display: flex; gap: 4pt; align-items: baseline; white-space: nowrap; }
.cd .opt b { font-family: 'Oswald'; font-weight: 700; font-size: 11pt; }
.cd .opt > span { font-family: 'Oswald'; font-weight: 500; font-size: 10.5pt; letter-spacing: .02em; }
.cd .wl { margin-top: 3pt; font-family: 'Oswald'; font-weight: 500; font-size: 9pt; letter-spacing: .04em; color: #333; text-transform: uppercase; }
.keys { flex: 1; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: repeat(10, 1fr); column-gap: 14pt; margin-top: 4pt; }
.ke { border-bottom: .6pt solid #bbb; padding: 0; display: flex; gap: 8pt; align-items: center; overflow: hidden; }
.ke .kr { flex: 1; }
.ke .kt { display: flex; gap: 5pt; align-items: baseline; font-family: 'Oswald'; font-weight: 700; font-size: 10pt; text-transform: uppercase; white-space: nowrap; }
.ke .kt b { background: #000; color: #fff; border-radius: 3pt; padding: 1pt 5pt 1.5pt; font-size: 9pt; }
.ke .kt span { font-weight: 300; font-size: 8.5pt; text-transform: none; }
.ke .ans { font-size: 10.5pt; margin-top: 1pt; line-height: 1.1; }
.ke .ans b { font-family: 'Oswald'; font-weight: 700; color: ACCTXT; }
.rr { display: flex; align-items: center; gap: 8pt; height: 29.5pt; border-bottom: .7pt solid #bbb; }
.rr .n { flex: 0 0 auto; min-width: 28pt; text-align: center; border: 1.6pt solid #000; border-radius: 6pt; font-family: 'Oswald'; font-weight: 700; font-size: 14pt; line-height: 1; padding: 3pt 4pt 3.5pt; }
.rr .tp { flex: 0 0 170pt; white-space: nowrap; font-family: 'Oswald'; font-weight: 500; font-size: 9pt; text-transform: uppercase; letter-spacing: .04em; }
.rr .tp i { display: block; font-style: normal; font-weight: 300; text-transform: none; font-size: 8.5pt; letter-spacing: 0; }
.rr .ln { flex: 1; border-bottom: 1pt solid #000; height: 18pt; }
.rr .lb { flex: 0 0 auto; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 500; font-size: 7.5pt; letter-spacing: .06em; text-transform: uppercase; padding: 2pt 5pt 2.5pt; border-radius: 3pt; line-height: 1; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13pt; margin: 8pt 0 3pt; letter-spacing: .02em; }
.doc h2 .acc { color: ACCENT; }
.doc p, .doc li { font-size: 10pt; line-height: 1.28; margin: 0 0 3.5pt; }
.doc ul, .doc ol { margin: 0 0 4pt; padding-left: 16pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 8pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 9.5pt; margin: 2pt 0 3pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 2.5pt 6pt; text-align: left; vertical-align: top; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; }
.small { font-size: 9.5pt !important; color: #333; }
.rstaff { margin: 4pt 0 7pt; }
.rstaff .rt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 10.5pt; margin-bottom: 1pt; }
.rpair { display: grid; grid-template-columns: 1fr 1fr; gap: 10pt; }
.tips { display: grid; grid-template-columns: 1fr 1fr; gap: 7pt; margin: 4pt 0 4pt; }
.tip { border: 1.3pt solid #000; border-radius: 6pt; padding: 4pt 8pt 5pt; font-size: 9.8pt; line-height: 1.25; }
.tip b { display: block; font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 10pt; letter-spacing: .03em; }
.desks { display: flex; align-items: center; gap: 4pt; margin: 5pt 0 6pt; }
.desks .dk { border: 1.5pt solid #000; border-radius: 4pt; font-family: 'Oswald'; font-weight: 700; font-size: 12pt; width: 36pt; height: 30pt; display: flex; align-items: center; justify-content: center; }
.desks .ar { font-family: 'Oswald'; font-size: 12pt; }
""".replace("ACCENT", ACCENT).replace("ACCTXT", ACC_TXT) + CSS_AC

SQ_CSS = """
body { font-family: 'Source Sans 3', sans-serif; }
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 30px; padding-left: .32em; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: 1; white-space: nowrap; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; white-space: nowrap; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; height: 84px; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .08em; font-size: 38px; line-height: 84px; white-space: nowrap; }
.sq .band em { font-style: normal; color: LIGHT; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; }
.shot img { display: block; width: 100%; height: auto; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 20px; line-height: 1.1; }
.cover .panel { position: absolute; left: 40px; top: 76px; width: 920px; height: 340px; background: ACCENT; border-radius: 18px; }
.cover .t1 { position: absolute; left: 70px; top: 100px; font-family: 'Oswald'; font-weight: 700; font-size: 122px; line-height: 1; color: #fff; letter-spacing: .01em; white-space: nowrap; }
.cover .t2 { position: absolute; left: 70px; top: 232px; font-family: 'Oswald'; font-weight: 700; font-size: 104px; line-height: 1; color: #fff; letter-spacing: .01em; white-space: nowrap; }
.cover .rib { position: absolute; background: #fff; color: #000; font-family: 'Oswald'; font-weight: 700; font-size: 34px; padding: 6px 18px 8px; border-radius: 8px; line-height: 1; letter-spacing: .03em; white-space: nowrap; }
.cover .mock { position: absolute; left: 800px; top: 236px; width: 128px; height: auto; transform: rotate(5deg); border: 2px solid #000; box-shadow: 4px 4px 0 #000; background: #fff; }
.cover .cards { position: absolute; left: 40px; top: 440px; width: 920px; display: flex; gap: 20px; }
.cover .cc { width: 450px; border: 3px solid #000; border-radius: 14px; background: #fff; padding: 10px 16px 8px; height: 330px; overflow: hidden; }
.cover .cc .ch { display: flex; align-items: center; gap: 12px; margin-bottom: 2px; }
.cover .cc .cn { border: 3px solid #000; border-radius: 9px; font-family: 'Oswald'; font-weight: 700; font-size: 30px; line-height: 1; padding: 3px 10px 5px; }
.cover .cc .ct { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 26px; line-height: 1; white-space: nowrap; flex: 1; }
.cover .cc .cl { background: #000; color: #fff; font-family: 'Oswald'; font-weight: 500; font-size: 20px; text-transform: uppercase; padding: 4px 11px 5px; border-radius: 6px; line-height: 1; letter-spacing: .05em; white-space: nowrap; }
.cover .cc svg { display: block; margin-top: 10px; }
.cover .cc .ci { font-size: 22px; line-height: 1.2; margin-top: 8px; }
.cover .cc .co { font-family: 'Oswald'; font-weight: 500; font-size: 26px; margin-top: 18px; display: flex; gap: 22px; white-space: nowrap; }
.cover .cc .co b { font-weight: 700; margin-right: 6px; }
.cover .cc .wl { font-family: 'Oswald'; font-weight: 500; font-size: 26px; margin-top: 22px; }
.cover .series { position: absolute; left: 40px; right: 40px; top: 806px; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 26px; letter-spacing: .08em; text-transform: uppercase; white-space: nowrap; }
.cover .series em { font-style: normal; color: ACCTXT; }
.cover .ac { font-size: 1.1em; }
.sqcard { width: 436px; border: 2px solid #000; border-radius: 10px; padding: 12px 14px 10px; background: #fff; height: 300px; overflow: hidden; }
.sqcard .ch { display: flex; align-items: center; gap: 8px; margin-bottom: 4px; }
.sqcard .cn { border: 2.5px solid #000; border-radius: 7px; font-family: 'Oswald'; font-weight: 700; font-size: 22px; line-height: 1; padding: 2px 7px 3px; }
.sqcard .ct { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 18px; line-height: 1; white-space: nowrap; flex: 1; }
.sqcard .cl { background: #000; color: #fff; font-family: 'Oswald'; font-weight: 500; font-size: 14px; text-transform: uppercase; padding: 3px 8px 4px; border-radius: 5px; line-height: 1; letter-spacing: .05em; }
.sqcard .ci { font-size: 16px; line-height: 1.2; margin: 7px 0 0; min-height: 38px; }
.sqcard svg { display: block; margin-top: 8px; }
.sqcard .co { font-family: 'Oswald'; font-weight: 500; font-size: 17px; margin-top: 10px; display: flex; gap: 16px; white-space: nowrap; }
.sqcard .co b { margin-right: 6px; }
.sqcard .wl { font-family: 'Oswald'; font-weight: 500; font-size: 16px; margin-top: 10px; color: #333; }
.sq .ac { font-size: 1.1em; }
""".replace("ACCENT", ACCENT).replace("LIGHT", LIGHT).replace("ACCTXT", ACC_TXT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}{SQ_CSS}</style></head><body>{"".join(pages)}</body></html>')


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'*{{box-sizing:border-box}}html,body{{margin:0;background:#fff}}{CSS_AC}{SQ_CSS}</style></head><body>{body}</body></html>')


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"
WM = '<div class="wm">PREVIEW</div>'


def top(title, sub, tag, tagsub, ak=False):
    return (f'<div class="top"><div class="h t">{title}<small>{sub}</small></div>'
            f'<div class="tag"><div class="lv{" ak" if ak else ""}">{tag}</div><div class="ln">{tagsub}</div></div></div>')


# ------------------------------------------------------------------ cards, record sheets, keys
def card_staff_key(c):
    return "blank" if c["typ"] == WRITE_T else c["key"]


def card_html(c):
    n, k = c["n"], c["key"]
    opts = ""
    if c["typ"] == CHOOSE_T:
        opts = '<div class="opts">' + "".join(f'<div class="opt" data-l="{l}" data-k="{o}"><b>{l}</b><span>{nm(o)} major</span></div>' for l, o in zip("ABC", c["opts"])) + "</div>"
    elif c["typ"] in (NAME_T, LAST_T):
        opts = '<div class="wl">Answer on your record sheet</div>'
    else:
        opts = '<div class="wl">Draw it here, then answer on your record sheet</div>'
    return (f'<div class="cd" data-n="{n}" data-level="{c["level"]}" data-type="{c["typ"]}" data-key="{k}">'
            f'<div class="hd"><span class="num">{n}</span><span class="ty">{TYPE_NAME[c["typ"]]}</span><span class="lvb">{LEVEL_NAME[c["level"]]}</span></div>'
            f'<div class="ins">{instr_html(c)}</div>{staff_svg(c["clef"], card_staff_key(c), CARD_STAFF_W, S_CARD, f"card:{n}")}{opts}</div>')


def card_page(k, wm=False):
    cards = CARDS[k * PER_PAGE:(k + 1) * PER_PAGE]
    a, b = cards[0]["n"], cards[-1]["n"]
    lvs = sorted({c["level"] for c in cards})
    lvtxt = " and ".join(LEVEL_NAME[x] for x in lvs)
    return (f'<section class="page" data-kind="cards" data-page="{k + 1}">{WM if wm else ""}'
            f'{top("Key Signature Task Cards", f"Cards {a}{EN}{b} · {lvtxt}", f"CARDS {a}{EN}{b}", "Cut on the dashed lines")}'
            f'<div class="cutnote">Cut along the dashed lines. Record answers on the record sheet (pages {P_REC0}{EN}{P_REC0 + N_REC - 1}); answer key on page {key_page_no(a)}'
            f'{"" if key_page_no(a) == key_page_no(b) else f"{EN}{key_page_no(b)}"}.</div>'
            f'<div class="grid">{"".join(card_html(c) for c in cards)}</div>'
            f'{foot(COPY, f"Page {P_CARD0 + k}")}</section>')


def record_page(rp, wm=False):
    a, b = rp * REC_PER + 1, (rp + 1) * REC_PER
    rows = "".join(f'<div class="rr" data-n="{c["n"]}" data-type="{c["typ"]}"><span class="n">{c["n"]}</span><span class="tp">{TYPE_NAME[c["typ"]]}<i>{TYPE_SHORT[c["typ"]]}</i></span>'
                   f'<span class="ln"></span><span class="lb">{LEVEL_NAME[c["level"]]}</span></div>' for c in CARDS[a - 1:b])
    last = (f'<div style="margin-top:8pt;font-family:Oswald;font-weight:500;font-size:12pt">Total correct: ______ / {NCARDS}</div>' if rp == N_REC - 1 else "")
    return (f'<section class="page" data-kind="rec" data-page="{rp + 1}">{WM if wm else ""}'
            f'{top("Record Sheet", f"Key Signature Task Cards · cards {a}{EN}{b}", f"CARDS {a}{EN}{b}", f"Sheet {rp + 1} of {N_REC}")}'
            f'<div class="name">Name<span></span>Date<span class="d"></span></div>'
            f'<div>{rows}</div>{last}{foot(COPY, f"Page {P_REC0 + rp}")}</section>')


def key_entry(c):
    n = c["n"]
    return (f'<div class="ke" data-n="{n}" data-type="{c["typ"]}" data-key="{c["key"]}">{staff_svg(c["clef"], c["key"], 112.0, S_KEY, f"key:{n}")}'
            f'<div class="kr"><div class="kt"><b>{n}</b>{TYPE_NAME[c["typ"]]}<span>{LEVEL_NAME[c["level"]]}</span></div>'
            f'<div class="ans" data-ans="{escape(answer_ascii(c))}">Answer: <b>{answer_html(c)}</b></div></div></div>')


def key_page(i, wm=False):
    a, b = i * KEY_PER + 1, (i + 1) * KEY_PER
    return (f'<section class="page" data-kind="key" data-page="{i + 1}">'
            f'{top("Answer Key", f"Cards {a}{EN}{b}", "ANSWER KEY", "The signature is drawn for every card", ak=True)}'
            f'<div class="keys">{"".join(key_entry(c) for c in CARDS[a - 1:b])}</div>'
            f'{foot(COPY, f"Answer key · Page {P_KEY0 + i}")}</section>')


# ------------------------------------------------------------------ teacher notes, reference, scoot, terms
def n_of(typ):
    return sum(1 for c in CARDS if c["typ"] == typ)


def teacher_page(wm=False):
    lrows = "".join(f'<tr><td><b>{LEVEL_NAME[lv]}</b></td><td>{a}{EN}{b} ({b - a + 1} cards)</td><td>{LEVEL_KEYS[lv]}</td><td>{", ".join(nm(k) for k in keys_of(lv))}</td></tr>'
                    for lv, (a, b) in LEVEL_CARDS.items())
    trows = "".join(f'<tr><td><b>{TYPE_NAME[t]}</b></td><td>{n_of(t)} cards</td><td>{d}</td></tr>' for t, d in (
        (NAME_T, "Read the signature and write the major key."), (WRITE_T, "Given the key, draw its signature and write how many signs and which."),
        (CHOOSE_T, "Read the signature and pick A, B or C."), (LAST_T, "Name the last sharp or flat, the one farthest from the clef.")))
    return (f'<section class="page doc" data-kind="teach">{WM if wm else ""}<div class="rule"><h1>Teacher Notes</h1><div class="l" style="font-size:13pt">'
            f'{TITLE} · grades {GRADES_TXT}</div></div>'
            f'<p>{NCARDS} task cards on key signatures in the fifteen major keys, in treble and bass clef. Every card has exactly one correct answer, and the answer key '
            f'shows the signature drawn for every card. Follows Major Scales and Key Signatures (Level 2); students should know the names of the notes in both clefs.</p>'
            f'<h2>Three levels <span class="acc">·</span></h2>'
            f'<table><tr><th>Level</th><th>Cards</th><th>Signatures</th><th>Major keys</th></tr>{lrows}</table>'
            f'<h2>Four kinds of card <span class="acc">·</span></h2>'
            f'<table><tr><th>Task</th><th>How many</th><th>What students do</th></tr>{trows}</table>'
            f'<h2>How key signatures are written <span class="acc">·</span></h2>'
            f'<ul><li>Sharps are added in the order <b>F C G D A E B</b>; flats in the reverse order <b>B E A D G C F</b>. They sit on the same lines and spaces in the same order every time; '
            f'the treble and bass clef positions differ, and both are shown on the student reference page.</li>'
            f'<li><b>Sharps:</b> the major key is one half step above the last sharp. <b>Flats:</b> the major key is the next-to-last flat; one flat is F major. No signs is C major.</li>'
            f'<li>Only major keys are used, so a signature never has two answers. Cards with sharps and flats never mix the two in one signature.</li></ul>'
            f'<h2>Five ways to use the cards <span class="acc">·</span></h2>'
            f'<ol><li><b>Center:</b> one card page, a pencil and a record sheet.</li><li><b>Scoot:</b> one card page is one round of 8 cards (page {P_SCOOT}).</li>'
            f'<li><b>Whole class:</b> show a card on the board and vote A, B or C.</li><li><b>Exit ticket:</b> one card per student on the way out.</li>'
            f'<li><b>Partner check:</b> partners swap record sheets and mark them with the key (pages {P_KEY0}{EN}{P_KEY0 + N_KEY - 1}).</li></ol>'
            f'<p class="small">National Core Arts Standards, Music: MU:Pr4.2 (analyzing notation), grades {GRADES_TXT}. Optional alignment. '
            f'No songs, lyrics or copyrighted characters are used.</p>'
            f'{foot(COPY, f"Page {P_TEACH}")}</section>')


def keys_of(lv):
    lo = {1: -1, 2: 3, 3: 5}[lv]
    return [k for k in KEYS if lo < key_count(k) <= {1: 3, 2: 5, 3: 7}[lv]]


def reference_page(wm=False):
    def block(kind, clef):
        key = {("#", T): "C#", ("b", T): "Cb", ("#", B): "C#", ("b", B): "Cb"}[(kind, clef)]
        nm_ = "Sharps" if kind == "#" else "Flats"
        order = " ".join(l + kind for l in (ORDER_SHARPS if kind == "#" else ORDER_FLATS))
        return (f'<div class="rstaff"><div class="rt">{nm_} · {clef} clef</div>{staff_svg(clef, key, 250.0, 6.0, f"ref:{kind}:{clef}")}'
                f'<div style="font-size:9.5pt;margin-top:1pt">{" ".join(nm(l + kind) for l in (ORDER_SHARPS if kind == "#" else ORDER_FLATS))}</div></div>')
    tips = ('<div class="tips"><div class="tip"><b>Sharps: go up a half step</b>Find the last sharp. The major key is the note one half step above it. '
            f'Sharps on F, C, G: the last is G{ac("#")}, so the key is A.</div>'
            f'<div class="tip"><b>Flats: next to last</b>The major key is named by the next-to-last flat. B{ac("b")} E{ac("b")} A{ac("b")}: the next-to-last is E{ac("b")}, so the key is E{ac("b")} major.</div>'
            f'<div class="tip"><b>Two you just remember</b>No sharps or flats is C major. One flat (B{ac("b")}) is F major.</div>'
            f'<div class="tip"><b>Count the signs</b>G 1 sharp · D 2 · A 3 · E 4 · B 5 · F{ac("#")} 6 · C{ac("#")} 7. F 1 flat · B{ac("b")} 2 · E{ac("b")} 3 · A{ac("b")} 4 · D{ac("b")} 5 · G{ac("b")} 6 · C{ac("b")} 7.</div></div>')
    sh = [k for k in KEYS if KEY_N[k] >= 0]
    fl = [k for k in KEYS if KEY_N[k] < 0]
    rows = "".join(f'<tr><td><b>{nm(k)} major</b></td><td>{count_word(k)}</td><td>{" ".join(nm(l + key_kind(k)) for l in sig_letters(k)) or "none"}</td></tr>' for k in sh + fl[:0])
    rows2 = "".join(f'<tr><td><b>{nm(k)} major</b></td><td>{count_word(k)}</td><td>{" ".join(nm(l + key_kind(k)) for l in sig_letters(k))}</td></tr>' for k in sorted(fl, key=lambda q: -KEY_N[q]))
    keytable = (f'<h2>All fifteen major keys <span class="acc">·</span></h2><div class="rpair"><table><tr><th>Key</th><th>Signs</th><th>In order</th></tr>{rows}</table>'
                f'<table><tr><th>Key</th><th>Signs</th><th>In order</th></tr>{rows2}</table></div>')
    return (f'<section class="page doc" data-kind="ref">{WM if wm else ""}<div class="rule"><h1>Student Reference</h1><div class="l" style="font-size:13pt">'
            f'Where the sharps and flats go, and how to name the key</div></div>'
            f'<div class="rpair">{block("#", T)}{block("#", B)}</div><div class="rpair">{block("b", T)}{block("b", B)}</div>{tips}{keytable}'
            f'{foot(COPY, f"Page {P_REF}")}</section>')


def scoot_page(wm=False):
    rows = "".join(f'<tr><td><b>Round {r + 1}</b></td><td>Cards {r * PER_PAGE + 1}{EN}{(r + 1) * PER_PAGE}</td><td>{" and ".join(LEVEL_NAME[x] for x in sorted({c["level"] for c in CARDS[r * PER_PAGE:(r + 1) * PER_PAGE]}))}</td>'
                   f'<td>Page {P_CARD0 + r}</td></tr>' for r in range(ROUNDS))
    desks = '<span class="ar">\u2192</span>'.join(f'<span class="dk">{i}</span>' for i in range(1, PER_PAGE + 1))
    return (f'<section class="page doc" data-kind="scoot">{WM if wm else ""}<div class="rule"><h1>Scoot Directions</h1><div class="l" style="font-size:13pt">One card page (8 cards) is one round</div></div>'
            f'<h2>Set up <span class="acc">·</span></h2>'
            f'<ol><li>Print and cut the card pages (pages {P_CARD0}{EN}{P_CARD0 + N_CARDPAGES - 1}). Choose a round from the table; each round is one page of 8 cards.</li>'
            f'<li>Put one card on each of 8 desks and number the desks 1 to 8. Card numbers do not need to match the desk numbers.</li>'
            f'<li>Give every student a record sheet (pages {P_REC0}{EN}{P_REC0 + N_REC - 1}), a pencil and a copy of the student reference page if they need it.</li></ol>'
            f'<table><tr><th>Round</th><th>Cards</th><th>Level</th><th>Printed on</th></tr>{rows}</table>'
            f'<div class="desks">{desks}</div>'
            f'<h2>How to scoot <span class="acc">·</span></h2>'
            f'<ol><li>Each student starts at a different desk and reads the card there.</li>'
            f'<li>Students write the answer on the record sheet, in the row with the same number as the card. On a Write the signature card they also draw the signature on the card\u2019s staff, so laminate the cards or use dry-erase markers.</li>'
            f'<li>When you call \u201cScoot!\u201d, everyone moves one desk forward, in the direction of the arrows. The student at desk 8 moves to desk 1.</li>'
            f'<li>Keep going until everyone has been to all 8 desks, then check the answers with the key (pages {P_KEY0}{EN}{P_KEY0 + N_KEY - 1}).</li></ol>'
            f'<h2>Timing and tips <span class="acc">·</span></h2>'
            f'<ul><li>Allow about 45 to 60 seconds a card on Level 1 and a little longer on Levels 2 and 3. A round of 8 takes about 8 to 10 minutes.</li>'
            f'<li>Fewer than 8 students: leave some desks empty with their cards in place and skip them. More than 8: print a second copy of the page and run two groups at once.</li>'
            f'<li>If time runs out, collect the record sheets and finish the round the next day.</li></ul>'
            f'{foot(COPY, f"Page {P_SCOOT}")}</section>')


def terms_page(wm=False):
    return (f'<section class="page doc" data-kind="terms"><div class="rule"><h1>Thank You and Terms of Use</h1><div class="l" style="font-size:13pt">{TITLE}</div></div>'
            f'<h2>Thank you and please rate this resource</h2><p>Thank you for choosing {BRAND}. Please leave a rating on Teachers Pay Teachers: you earn TpT credits for feedback, and it helps other teachers find this resource. '
            f'Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Terms of use</h2><p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. One teacher\u2019s licence for use with their own students.</p>'
            f'<p><b>You may:</b> copy for your own classes; post to a password-protected class site; use with your students when you have a sub.</p>'
            f'<p><b>You may not:</b></p>'
            f'<ul><li>Share with other teachers, schools or districts (additional licences are on TpT).</li><li>Post any part of it on a public website, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. If something looks wrong, let me know there and I will fix it.</p>'
            f'<h2>Credits</h2><ul><li>Cards, layouts and answer keys: original work, {BRAND} by {STORE}.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'{foot(COPY, f"Page {P_TERMS}")}</section>')


# ------------------------------------------------------------------ cover and square previews
def sq_card(c, px=408, cover=False):
    opts = ""
    if c["typ"] == CHOOSE_T:
        opts = '<div class="co">' + "".join(f'<span><b>{l}</b>{nm(o)} major</span>' for l, o in zip("ABC", c["opts"])) + "</div>"
    elif c["typ"] == WRITE_T:
        opts = '<div class="wl">Draw it, then write how many.</div>'
    elif c["typ"] == NAME_T:
        opts = '<div class="wl">Major key: ____________</div>'
    else:
        opts = '<div class="wl">Last sign: ______</div>'
    w = CARD_STAFF_W
    cls = "cc chk" if cover else "sqcard chk"
    return (f'<div class="{cls}"><div class="ch"><span class="cn">{c["n"]}</span><span class="ct">{TYPE_NAME[c["typ"]]}</span><span class="cl">{LEVEL_NAME[c["level"]]}</span></div>'
            f'<div class="ci">{instr_html(c)}</div>{staff_svg(c["clef"], card_staff_key(c), w, S_CARD, f"sq:{c["n"]}", px=px, cls="ns sqs")}{opts}</div>')


def card_no(level, typ, key):
    return next(c for c in CARDS if c["level"] == level and c["typ"] == typ and c["key"] == key)


COVER_PICKS = [(1, NAME_T, "Eb"), (1, CHOOSE_T, "D")]


def cover_body(mock_src):
    c1 = next(c for c in CARDS if c["typ"] == NAME_T and c["key"] == "Eb" and c["clef"] == T)
    c2 = next(c for c in CARDS if c["typ"] == CHOOSE_T and c["key"] == "Cb")
    cards = sq_card(c1, 404, True) + sq_card(c2, 404, True)
    return (f'<div class="sq cover">'
            f'<div class="store chk" style="position:absolute;top:28px;left:0;right:0;margin:0 auto;width:max-content">{BRAND}</div>'
            f'<div class="panel" data-edge="1"></div>'
            f'<div class="t1 chk">KEY SIGNATURE</div><div class="t2 chk">TASK CARDS</div>'
            f'<div class="rib chk" style="left:70px;top:350px">{NCARDS} CARDS</div><div class="rib chk" style="left:270px;top:350px">SCOOT + ANSWER KEYS</div>'
            f'<img class="mock chk" src="{mock_src}">'
            f'<div class="cards">{cards}</div>'
            f'<div class="series chk">Music task cards series <em>\u00b7</em> sharps and flats <em>\u00b7</em> treble and bass</div>'
            f'<div class="band chk" data-edge="1">GRADES {GRADES_TXT} <em>\u00b7</em> {TOTAL_PAGES} PAGES <em>\u00b7</em> 15 MAJOR KEYS</div></div>')


def cover_page(mock_src):
    return (f'<section class="page" data-kind="cover" style="padding:0"><div style="position:absolute;left:50%;top:50%;width:1000px;height:1000px;margin:-500px 0 0 -500px;'
            f'transform:scale(.8)">{cover_body(mock_src)}</div></section>')


def cover_square(mock_src):
    return sq_doc(cover_body(mock_src))


def shot(src, width, label=""):
    lab = f'<div class="lbl chk">{label}</div>' if label else ""
    return f'<div style="width:{width}px"><div class="shot chk"><img src="{src}"></div>{lab}</div>'


def preview_square_1(img):
    labs = [f"Level 1 \u00b7 cards 1{EN}14", f"Level 2 \u00b7 cards 15{EN}28", f"Level 3 \u00b7 cards 29{EN}40"]
    shots = "".join(shot(img[i], 290, labs[i]) for i in range(3))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:22px">3 levels of key signatures</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:10px">From 3 sharps or flats up to all fifteen major keys</div>'
        f'<div style="display:flex;gap:36px;margin-top:34px">{shots}</div>'
        f'<div class="chk" style="margin-top:34px;font-family:Oswald;font-weight:300;font-size:27px;line-height:1.35;text-align:center;white-space:nowrap">'
        f'<b style="font-weight:700">Level 1</b> up to 3 signs · <b style="font-weight:700">Level 2</b> up to 5 · <b style="font-weight:700">Level 3</b> up to 7<br>'
        f'8 cards to a page, 2 columns, cut on the dashed lines</div>'
        f'<div class="band chk" data-edge="1">{NCARDS} cards <em>·</em> {LEVEL_CARDS[1][1]} + {LEVEL_CARDS[2][1] - LEVEL_CARDS[2][0] + 1} + {LEVEL_CARDS[3][1] - LEVEL_CARDS[3][0] + 1} by level</div></div>')


def preview_square_2(img):
    pair = "".join(shot(img[i], 424, lab) for i, lab in ((0, "Scoot directions"), (1, "Record sheet")))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:22px">Scoot, record, check</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:10px">Directions, numbered record sheets and a full answer key are included</div>'
        f'<div style="display:flex;gap:64px;margin-top:34px">{pair}</div>'
        f'<div class="band chk" data-edge="1">{ROUNDS} scoot rounds <em>·</em> {N_REC} record sheets <em>·</em> keys</div></div>')


PREVIEW3_PICKS = [(NAME_T, "A", B), (WRITE_T, "D", T), (CHOOSE_T, "B", T), (LAST_T, "Eb", T)]


def preview3_cards():
    out = []
    for typ, key, clef in PREVIEW3_PICKS:
        out.append(next(c for c in CARDS if c["typ"] == typ and c["key"] == key and c["clef"] == clef))
    return out


def preview_square_3():
    cards = "".join(sq_card(c, 404) for c in preview3_cards())
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:60px;margin-top:20px">Four kinds of card</div>'
        f'<div style="display:grid;grid-template-columns:repeat(2,436px);gap:20px 20px;margin-top:36px;justify-content:center">{cards}</div>'
        f'<div class="band chk" data-edge="1">4 kinds of task <em>·</em> treble and bass clef</div></div>')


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


def full_pages(mock_src):
    pages = [cover_page(mock_src), teacher_page(), reference_page(), scoot_page()]
    pages += [card_page(k) for k in range(N_CARDPAGES)]
    pages += [record_page(r) for r in range(N_REC)]
    pages += [key_page(i) for i in range(N_KEY)]
    pages.append(terms_page())
    return pages


SHOT_PAGES = [("card", 0), ("card", 2), ("card", 4), ("scoot", 0), ("rec", 0)]       # watermarked pages the square previews use
MOCK_PAGE = ("card", 1)
PREVIEW_PICKS = [("ref", 0), ("card", 0), ("card", 2), ("scoot", 0)]


def page_of(kind, i, wm):
    return {"card": lambda: card_page(i, wm), "scoot": lambda: scoot_page(wm), "rec": lambda: record_page(i, wm), "ref": lambda: reference_page(wm), "teach": lambda: teacher_page(wm)}[kind]()


def listing_text():
    desc = f"""Students can name C, G and D major, but a key signature with five flats makes them guess? These {NCARDS} printable key signature task cards give grade {GRADES_TXT} students focused practice: read the sharps or flats on the staff and name the major key, or start from the key and write the signature. Scoot directions, numbered record sheets and a full answer key are included, so the cards can run as a center without you checking every one.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
• Cover and teacher notes: the 3 levels, the 4 kinds of card, how signatures are written (2 pages)
• Student reference page: where the sharps and flats go in treble and bass clef, and how to name the key (1 page)
• Scoot directions with a table of {ROUNDS} rounds (1 page)
• {NCARDS} task cards, 8 to a page, with dashed cutting lines ({N_CARDPAGES} pages)
• Student record sheets with {NCARDS} numbered rows, in {N_REC} pages ({N_REC} pages)
• Answer key for all {NCARDS} cards, with the signature drawn for every card ({N_KEY} pages)
• Thank-you and terms of use page (1 page)

THREE LEVELS
• Level 1 (cards 1{EN}14): up to 3 sharps or flats: C, G, D, A, F, B-flat and E-flat major
• Level 2 (cards 15{EN}28): up to 5 sharps or flats: adds E, B, A-flat and D-flat major
• Level 3 (cards 29{EN}40): up to 7 sharps or flats: adds F-sharp, C-sharp, G-flat and C-flat major
All {len(KEYS)} major keys are used, in treble and bass clef. Major keys only, so every signature has exactly one answer.

FOUR KINDS OF CARD
• Name the key ({n_of(NAME_T)} cards): read the signature and write the major key
• Write the signature ({n_of(WRITE_T)} cards): draw the signature of a major key and write how many signs it has and which
• Choose the key ({n_of(CHOOSE_T)} cards): pick A, B or C
• Find the last sign ({n_of(LAST_T)} cards): name the last sharp or flat in the signature

HOW IT WORKS
Print, cut apart on the dashed lines and put the cards at a center, around the room for a scoot, or on the projector for a whole-class vote. Students write each answer in the record-sheet row with the card number, then check with the key. One card page (8 cards) is one scoot round on 8 desks.

GOOD TO KNOW
• Grades {GRADES_TXT}: general music, band, orchestra and choir. Follows Major Scales and Key Signatures (Level 2)
• Evergreen: works any time of the year
• Prints well in black and white
• No songs, lyrics or copyrighted characters

Part of the Hudson Beat music task cards series.
Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.
"""
    up = f"""# UPLOAD: {TITLE} (TpT 192)

These fields follow the order of TpT's "Add a resource" form. Evergreen item: list any time. Follow-on to TpT 183 (Major Scales and Key Signatures Level 2).

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL_PAGES} pages, US Letter portrait.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages (student reference, a Level 1 card page, a Level 2 card page, scoot directions; no answer key page).

## 1. Title

```
{LISTING_TITLE}
```
({len(LISTING_TITLE)} characters; the limit is 80.)

## 2. Description

```
{desc}```

## 3. Grades

5, 6, 7, 8 (tpt.json: 5th-grade to 8th-grade; TpT allows four grades, the description says grades {GRADES_TXT})

## 4. Subjects

- Music

## 5. Resource type

- Task Cards
- Centers
- Printables
- Activities
- Assessment

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Pr4.2 (analyzing notation), grades {GRADES_TXT}. Optional.

## 7. Price

**${PRICE}** ({TOTAL_PAGES}-page classroom single).

## 8. Free or paid / preview

Paid. Preview PDF: student reference, a Level 1 card page, a Level 2 card page and the scoot directions, all watermarked. The images show real student pages only and no answer key page.

## 9. Before you publish

- [ ] Nothing seasonal in the listing; it can go live right away.
- Open owner question: logo beside HUDSON BEAT (see tpt/STYLE.md).
"""
    tj = {"price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
          "grades": ["5th-grade", "6th-grade", "7th-grade", "8th-grade"], "subjects": ["Music"],
          "tags": ["Task Cards", "Centers", "Printables", "Activities", "Assessment"], "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
          "files": {"product": os.path.basename(PDF), "preview": os.path.basename(PREVIEW_PDF), "thumb1": "cover.png",
                    "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"}}
    return up, tj


def build():
    os.makedirs(BUILD, exist_ok=True)
    problems = verify_data()
    if problems:
        print("\n".join(problems))
        sys.exit("data check failed; not rendering")
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS]:
        if os.path.exists(p):
            os.remove(p)
    shots_html = [page_of(k, i, True) for k, i in SHOT_PAGES] + [page_of(*MOCK_PAGE, False)]
    shots = write("shots.html", html_doc(shots_html, "shots"))
    prev = write("preview.html", html_doc([page_of(k, i, True) for k, i in PREVIEW_PICKS], "Preview"))
    render([{"html": shots, "pdf": os.path.join(BUILD, "shots.pdf")}, {"html": prev, "pdf": PREVIEW_PDF}])
    names = []
    for n in range(len(shots_html)):
        subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(n + 1), "-l", str(n + 1), "-singlefile", os.path.join(BUILD, "shots.pdf"),
                        os.path.join(BUILD, f"sh{n + 1}")], check=True)
        names.append(f"sh{n + 1}.png")
    full = write("resource.html", html_doc(full_pages(names[-1]), TITLE))
    render([{"html": full, "pdf": PDF}])
    sq = [write("cover.html", cover_square(names[-1])), write("p1.html", preview_square_1([names[0], names[1], names[2]])),
          write("p2.html", preview_square_2([names[3], names[4]])), write("p3.html", preview_square_3())]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    up, tj = listing_text()
    with open(UPLOAD, "w") as f:
        f.write(up)
    with open(TPT_JSON, "w") as f:
        json.dump(tj, f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")


# ------------------------------------------------------------------ checks
def verify_data():
    errs = []
    if NCARDS != 40:
        errs.append("card count")
    for lv, (a, b) in LEVEL_CARDS.items():
        for c in CARDS[a - 1:b]:
            if c["level"] != lv:
                errs.append(f"card {c['n']} is not level {lv}")
            if key_count(c["key"]) > {1: 3, 2: 5, 3: 7}[lv]:
                errs.append(f"card {c['n']}: {c['key']} has too many signs for level {lv}")
    for c in CARDS:
        if c["typ"] == CHOOSE_T:
            if len(set(c["opts"])) != 3 or c["opts"].count(c["key"]) != 1:
                errs.append(f"card {c['n']}: options not distinct")
        if c["typ"] == LAST_T and key_count(c["key"]) == 0:
            errs.append(f"card {c['n']}: no last sign in C major")
    return errs


# ---- independent derivation from the drawn SVG (different code path from the drawing)
PITCH_SHARPS = [("F", 5), ("C", 5), ("G", 5), ("D", 5), ("A", 4), ("E", 5), ("B", 4)]       # treble, in order
PITCH_FLATS = [("B", 4), ("E", 5), ("A", 4), ("D", 5), ("G", 4), ("C", 5), ("F", 4)]
SEMI = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def diatonic(letter, octave):
    return octave * 7 + LETTERS.index(letter)


def expected_steps(clef, kind):
    """Staff step (half spaces above the bottom line) of each sign, from note names alone. Treble bottom line E4; bass bottom line G2 (= the treble pitches two octaves lower, F3 etc)."""
    seq = PITCH_SHARPS if kind == "#" else PITCH_FLATS
    bottom = diatonic("E", 4) if clef == "treble" else diatonic("G", 2)
    out = []
    for letter, octv in seq:
        dn = diatonic(letter, octv)
        if clef == "bass":
            dn -= 14 if True else 0
            # bass pitches: the nearest octave that lies on the staff (G2..A4 lines and spaces)
            while dn < bottom - 0:
                dn += 7
            while dn > bottom + 8:
                dn -= 7
        out.append(dn - bottom)
    return out


def spell_major(kind, letters):
    """Major key named by a signature: sharps -> half step above the last sharp; flats -> next-to-last flat (one flat = F)."""
    if not letters:
        return "C"
    if kind == "#":
        last = letters[-1]
        tonic_letter = LETTERS[(LETTERS.index(last) + 1) % 7]
        want = (SEMI[last] + 1 + 1) % 12          # last sharp is one semitone above its natural; key is one semitone above the sharpened note
        nat = SEMI[tonic_letter]
        diff = (want - nat) % 12
        acc = "" if diff == 0 else "#" if diff == 1 else "b" if diff == 11 else "?"
        return tonic_letter + acc
    if len(letters) == 1:
        return "F"
    return letters[-2] + "b"


def attr_f(e, name):
    return float(e.attrib[name])


def parse_staff(txt):
    """-> dict ctx, clef, key attr, signs [(kind, letter, step)], boxes, errors"""
    errs = []
    root = ET.fromstring(txt)
    A = root.attrib
    ctx = A["data-ctx"]
    S = float(A["data-s"])
    vb = [float(v) for v in A["viewBox"].split()]
    W, H = vb[2], vb[3]
    lines = sorted(float(e.attrib["y1"]) for e in root.iter() if e.tag.endswith("line") and e.attrib.get("class") == "sl")
    if len(lines) != 5 or any(abs(lines[i + 1] - lines[i] - S) > 0.02 for i in range(4)):
        errs.append(f"{ctx}: staff lines wrong")
        return dict(ctx=ctx, errs=errs, signs=[], clef=None, boxes=[], key=A.get("data-key"))
    bottom = lines[-1]
    clef = None
    boxes = []
    signs = []
    for e in root.iter():
        c = e.attrib.get("class")
        if e.tag.endswith("text") and c == "clef":
            clef = GLYPH_CLEF.get(ord(e.text))
            x, y = attr_f(e, "x"), attr_f(e, "y")
            if clef is None:
                errs.append(f"{ctx}: unknown clef glyph")
                continue
            st = (bottom - y) / (S / 2)
            if abs(st - WANT_ANCHOR_STEP[clef]) > 0.02:
                errs.append(f"{ctx}: {clef} clef on the wrong line")
            boxes.append(("clef", (x, y - CLEF_UP[clef] * S, x + CLEF_W[clef] * S, y + CLEF_DN[clef] * S)))
        if e.tag.endswith("text") and c == "ksa":
            kind = GLYPH_ACC.get(ord(e.text))
            x, y = attr_f(e, "x"), attr_f(e, "y")
            st = (bottom - y) / (S / 2)
            if abs(st - round(st)) > 0.02:
                errs.append(f"{ctx}: sign is not on a line or space")
            signs.append((kind, round(st), x))
            lo, hi = ACC_Y[kind]
            boxes.append((f"sign{len(signs)}", (x, y - hi * S, x + ACC_W[kind] * S, y - lo * S)))
    if clef is None:
        errs.append(f"{ctx}: no clef")
    for bx in boxes:
        b = bx[1]
        if b[0] < 1.0 or b[2] > W - 1.0 or b[1] < 1.0 or b[3] > H - 1.0:
            errs.append(f"{ctx}: {bx[0]} leaves the drawing area {[round(v, 1) for v in b]} in {W:.0f}x{H:.1f}")
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i][1], boxes[j][1]
            dx = max(b[0] - a[2], a[0] - b[2], 0)
            dy = max(b[1] - a[3], a[1] - b[3], 0)
            gp = (dx * dx + dy * dy) ** 0.5
            if gp < MIN_GAP:
                errs.append(f"{ctx}: {boxes[i][0]} and {boxes[j][0]} only {gp:.2f} pt apart")
    return dict(ctx=ctx, clef=clef, errs=errs, signs=signs, boxes=boxes, key=A.get("data-key"), S=S, W=W)


def sig_reading(p):
    """(kind, letters, errors) read from the drawn signs only: the order and places must match the standard signature for the clef."""
    errs = list(p["errs"])
    sg = p["signs"]
    if not sg:
        return "", [], errs
    kinds = {s[0] for s in sg}
    if len(kinds) != 1:
        errs.append(f"{p['ctx']}: sharps and flats mixed")
        return "", [], errs
    kind = sg[0][0]
    want = expected_steps(p["clef"], kind)[:len(sg)]
    got = [s[1] for s in sg]
    if got != want:
        errs.append(f"{p['ctx']}: {kind} positions {got} in {p['clef']} clef, expected {want}")
    xs = [s[2] for s in sg]
    if xs != sorted(xs):
        errs.append(f"{p['ctx']}: signs not left to right in order")
    # letter of each sign from its staff step (clef -> pitch)
    base = diatonic("E", 4) if p["clef"] == "treble" else diatonic("G", 2)
    letters = [LETTERS[(base + s[1]) % 7] for s in sg]
    std = list(ORDER_SHARPS if kind == "#" else ORDER_FLATS)[:len(sg)]
    if letters != std:
        errs.append(f"{p['ctx']}: letters {letters} differ from the standard order {std}")
    return kind, letters, errs


def key_from_reading(kind, letters):
    return spell_major(kind, letters)


def attr(tag, name):
    m = re.search(rf'\b{name}="([^"]*)"', tag)
    return m.group(1) if m else None


def staff_blocks(html):
    return re.findall(r"<svg class=\"ns[^>]*>.*?</svg>", html, re.S)


def text_of(html):
    t = re.sub(r"<style.*?</style>", "", html, flags=re.S)
    t = re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return t


def pdf_text(path):
    return subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True).stdout


def check():
    errs = []
    ok = []
    errs += verify_data()
    for p in (PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON):
        if not os.path.exists(p):
            errs.append(f"missing {os.path.basename(p)}")
    if errs:
        print("\n".join(errs))
        sys.exit(1)
    res = open(os.path.join(BUILD, "resource.html")).read()
    prev = open(os.path.join(BUILD, "preview.html")).read()

    # ---- every staff in the resource, previews and cover: drawn signature re-read and checked
    allhtml = {"resource": res, "preview": prev, "cover": open(os.path.join(BUILD, "cover.html")).read(),
               "p1": open(os.path.join(BUILD, "p1.html")).read(), "p2": open(os.path.join(BUILD, "p2.html")).read(), "p3": open(os.path.join(BUILD, "p3.html")).read()}
    nstaff = 0
    readings = {}
    for where, html in allhtml.items():
        for blk in staff_blocks(html):
            p = parse_staff(blk)
            kind, letters, e = sig_reading(p)
            errs += [f"{where}: {x}" for x in e]
            nstaff += 1
            drawn = p["key"]
            if drawn and drawn != "blank":
                k = key_from_reading(kind, letters)
                if k != drawn:
                    errs.append(f"{where} {p['ctx']}: drawn signature reads as {k} major but is labelled {drawn}")
            if drawn == "blank" and p["signs"]:
                errs.append(f"{where} {p['ctx']}: a blank staff has signs")
            if where == "resource":
                readings[p["ctx"]] = (p, kind, letters)
    ok.append(f"{nstaff} staves re-read from their drawn glyphs (clef, kind, order, steps, clearances)")

    # ---- every key of the 15 appears in both clefs somewhere, and every reference staff is right
    for clef in (T, B):
        for kind in ("#", "b"):
            p, k, l = readings[f"ref:{kind}:{clef}"]
            if len(l) != 7:
                errs.append(f"reference {kind} {clef}: {len(l)} signs")

    # ---- cards: data vs drawn staff vs key page
    cards_html = re.findall(r'<div class="cd" data-n="(\d+)" data-level="(\d)" data-type="(\w+)" data-key="([A-Gb#]+)">(.*?)</div></div>(?=<div class="cd"|</div><div class="foot"|<div class="foot")', res, re.S)
    cd = {}
    for m in re.finditer(r'<div class="cd" data-n="(\d+)" data-level="(\d)" data-type="(\w+)" data-key="([A-Gb#]+)">(.*?)(?=<div class="cd"|<div class="foot"|</div><div class="foot")', res, re.S):
        cd[int(m.group(1))] = dict(level=int(m.group(2)), typ=m.group(3), key=m.group(4), body=m.group(5))
    if sorted(cd) != list(range(1, 41)):
        errs.append(f"card pages hold {len(cd)} cards, not 40")
    ke = {}
    for m in re.finditer(r'<div class="ke" data-n="(\d+)" data-type="(\w+)" data-key="([A-Gb#]+)">(.*?)(?=<div class="ke"|</div></section>|<div class="foot")', res, re.S):
        ke[int(m.group(1))] = dict(typ=m.group(2), key=m.group(3), body=m.group(4))
    if sorted(ke) != list(range(1, 41)):
        errs.append(f"key pages hold {len(ke)} entries, not 40")
    for n in range(1, 41):
        c = CARDS[n - 1]
        if n not in cd or n not in ke:
            continue
        cc, kk = cd[n], ke[n]
        if (cc["typ"], cc["key"], cc["level"]) != (c["typ"], c["key"], c["level"]) or kk["typ"] != c["typ"] or kk["key"] != c["key"]:
            errs.append(f"card {n}: card, key page and data disagree")
        # clef of card and key must agree
        pc, kindc, lc = readings[f"card:{n}"]
        pk, kindk, lk = readings[f"key:{n}"]
        if pc["clef"] != pk["clef"] or pc["clef"] != c["clef"]:
            errs.append(f"card {n}: clef differs between card, key and data")
        keydrawn = key_from_reading(kindk, lk)
        # the answer printed on the key page
        am = re.search(r'data-ans="([^"]*)"', kk["body"])
        ans = am.group(1) if am else None
        typ = c["typ"]
        ins = re.sub(r"<[^>]+>", "", re.search(r'<div class="ins">(.*?)</div>', cc["body"], re.S).group(1))
        ins = re.sub(r"\s+", " ", ins).replace("\u266d", "b").replace("\u266f", "#")     # Bravura glyph code points are private-use: names come from the data attributes instead
        if typ == NAME_T:
            if pc["key"] != keydrawn:
                errs.append(f"card {n}: card staff is {pc['key']} but the key staff reads {keydrawn}")
            if ans != f"{keydrawn} major":
                errs.append(f"card {n}: key says '{ans}', drawn signature reads {keydrawn} major")
        elif typ == CHOOSE_T:
            opts = re.findall(r'data-l="([ABC])" data-k="([A-Gb#]+)"', cc["body"])
            if [l for l, _ in opts] != ["A", "B", "C"] or len({k for _, k in opts}) != 3:
                errs.append(f"card {n}: options are not A B C distinct")
            hits = [l for l, k in opts if k == keydrawn]
            if len(hits) != 1 or ans != f"{hits[0] if hits else '?'}: {keydrawn} major":
                errs.append(f"card {n}: key '{ans}' but the drawn signature reads {keydrawn} major and the matching option is {hits}")
            if pc["key"] != keydrawn:
                errs.append(f"card {n}: choose card staff does not match")
            # each wrong option really is a different major key (different signature), so only one matches
            for l, k in opts:
                if k != keydrawn and KEY_N[k] == KEY_N[keydrawn]:
                    errs.append(f"card {n}: option {l} has the same signature")
        elif typ == LAST_T:
            want = (letters_last := lk[-1]) + kindk
            if not lk:
                errs.append(f"card {n}: no signs to name")
            if pc["key"] != keydrawn:
                errs.append(f"card {n}: card staff does not match the key staff")
            if ans != want:
                errs.append(f"card {n}: key says '{ans}', last sign drawn is {want}")
        else:   # write
            if pc["key"] != "blank" or pc["signs"]:
                errs.append(f"card {n}: write card should have an empty staff")
            wa = "none" if not lk else f"{len(lk)} {'sharp' if kindk == '#' else 'flat'}{'s' if len(lk) != 1 else ''}: " + " ".join(l + kindk for l in lk)
            if ans != wa:
                errs.append(f"card {n}: key says '{ans}', drawn signature gives '{wa}'")
            # the key named on the card text must be the drawn key
            mt = re.search(r"Draw the key signature of (.*?) major on", re.sub(r"<[^>]+>", lambda m: "", cc["body"]).replace("&#xE262;", "#").replace("&#xE260;", "b"))
            if not mt or mt.group(1).replace(" ", "") != keydrawn.replace(" ", ""):
                errs.append(f"card {n}: instruction names '{mt.group(1) if mt else None}', drawn key is {keydrawn}")
    ok.append("40 cards: card data, card staff, key staff and printed answer agree (name, choose, last, write)")

    # ---- claims: keys covered, counts per type, clefs per level
    drawn_keys = {key_from_reading(readings[f'key:{n}'][1], readings[f'key:{n}'][2]) for n in range(1, 41)}
    if drawn_keys != set(KEYS):
        errs.append(f"keys drawn on the answer key {sorted(drawn_keys)} are not all 15 major keys")
    for clef in (T, B):
        if sum(1 for n in range(1, 41) if readings[f"key:{n}"][0]["clef"] == clef) < 15:
            errs.append(f"fewer than 15 cards in {clef} clef")
    types = {t: sum(1 for n in cd if cd[n]["typ"] == t) for t in TYPE_NAME}
    up = open(UPLOAD).read()
    for t, cnt in types.items():
        if f"{TYPE_NAME[t]} ({cnt} cards)" not in up:
            errs.append(f"UPLOAD.md count for '{TYPE_NAME[t]}' is not {cnt}")
    ok.append(f"all 15 keys drawn; kinds {types}; both clefs used")

    # ---- raw placeholders and leftovers in every text layer
    pat = re.compile(r"\{[^}]{0,40}\}|\bNone\b|\bnan\b|undefined|%s|\[[A-Z_]+\]|[A-G]\{[b#]\}|&amp;[a-z]+;|\\u[0-9a-fA-F]{4}")
    for name, txt in [("resource html", text_of(res)), ("preview html", text_of(prev)), ("UPLOAD.md", up), ("tpt.json", open(TPT_JSON).read())] + \
            [(os.path.basename(p), pdf_text(p)) for p in (PDF, PREVIEW_PDF)] + [(w, text_of(h)) for w, h in allhtml.items() if w not in ("resource", "preview")]:
        if name == "tpt.json":
            continue
        for m in pat.finditer(txt):
            errs.append(f"{name}: raw placeholder or leftover '{m.group(0)}'")
    ok.append("no raw placeholders ({b}, None, %s, stray braces) in HTML, PDFs, UPLOAD.md")

    # ---- pages, fonts, sizes
    def npages(path):
        out = subprocess.run(["pdfinfo", path], capture_output=True, text=True).stdout
        return int(re.search(r"Pages:\s+(\d+)", out).group(1)), re.search(r"Page size:\s+(.*)", out).group(1)
    n, sz = npages(PDF)
    if n != TOTAL_PAGES or "612 x 792" not in sz:
        errs.append(f"product PDF: {n} pages, size {sz}; expected {TOTAL_PAGES} pages Letter")
    n2, sz2 = npages(PREVIEW_PDF)
    if n2 != 4 or "612 x 792" not in sz2:
        errs.append(f"preview PDF: {n2} pages, size {sz2}")
    pt = pdf_text(PREVIEW_PDF)
    if prev.count('class="wm"') != 4:
        errs.append("preview PDF: watermark not on all 4 pages")
    if "The signature is drawn for every card" in pt:
        errs.append("preview PDF holds an answer key page")
    for path in (PDF, PREVIEW_PDF):
        fonts = subprocess.run(["pdffonts", path], capture_output=True, text=True).stdout
        for l in fonts.splitlines()[2:]:
            m = re.search(r"\s(yes|no)\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$", l)
            if not m or m.group(1) != "yes":
                errs.append(f"{os.path.basename(path)}: font not embedded: {l}")
    from PIL import Image
    for p in (COVER_PNG, *PREVIEW_PNGS):
        im = Image.open(p)
        if im.size != (2000, 2000):
            errs.append(f"{os.path.basename(p)} is {im.size}")
        # edges: no drawn art touching the four edges except the full-width band and colour panel that are meant to bleed
        px = im.convert("RGB")
        for name, coords in (("top", [(x, 0) for x in range(0, 2000, 4)]), ("left", [(0, y) for y in range(0, 1500, 4)]), ("right", [(1999, y) for y in range(0, 1500, 4)])):
            if any(px.getpixel(c) != (255, 255, 255) for c in coords):
                errs.append(f"{os.path.basename(p)}: ink touches the {name} edge")
    ok.append(f"product PDF {n} pages, preview PDF {n2} pages watermarked, fonts embedded, 4 images 2000x2000 with clear edges")

    # ---- metadata
    tj = json.load(open(TPT_JSON))
    if len(LISTING_TITLE) > 80:
        errs.append("title over 80 characters")
    if tj["pages"] != TOTAL_PAGES or tj["price"] != PRICE:
        errs.append("tpt.json pages or price")
    if f"**${PRICE}**" not in up or f"{TOTAL_PAGES} pages" not in up:
        errs.append("UPLOAD.md price or page count")
    for k in ("Major keys only",):
        if k not in up:
            errs.append(f"UPLOAD.md lacks '{k}'")
    r = subprocess.run([sys.executable, os.path.join(os.path.dirname(TPT), "tools", "tpt-validate.py"), HERE], capture_output=True, text=True)
    if r.returncode != 0:
        errs.append("tpt-validate: " + r.stdout.strip())

    # ---- layout: nothing clipped or overflowing (Chromium measure)
    lay = os.path.join(BUILD, "layout.js")
    with open(lay, "w") as f:
        f.write(LAYOUT_JS)
    job = subprocess.run(["node", lay, os.path.join(BUILD, "resource.html")] + [os.path.join(BUILD, h) for h in ("cover.html", "p1.html", "p2.html", "p3.html")],
                         capture_output=True, text=True, env=node_env())
    if job.returncode != 0:
        errs.append("layout measure failed: " + job.stderr[-400:])
    else:
        for line in job.stdout.strip().splitlines():
            errs.append("layout: " + line)
    ok.append("layout measured in Chromium: no card, key entry, page or square element overflows or leaves its box")

    print("\n".join("ok   " + x for x in ok))
    if errs:
        print("\n".join("FAIL " + e for e in errs))
        sys.exit(1)
    print("CHECK PASSED")


LAYOUT_JS = r"""
const { chromium } = require('playwright'); const url = require('url');
(async () => {
  const b = await chromium.launch(); const bad = [];
  for (const f of process.argv.slice(2)) {
    const ctx = await b.newContext({ viewport: { width: 1100, height: 1200 } }); const page = await ctx.newPage();
    await page.goto(url.pathToFileURL(f).href, { waitUntil: 'load' }); await page.evaluate(() => document.fonts.ready);
    const r = await page.evaluate(() => {
      const out = [];
      const over = (el, box, label) => {
        if (el.scrollHeight > el.clientHeight + 1 || el.scrollWidth > el.clientWidth + 1) out.push(label + ' scroll ' + el.scrollWidth + 'x' + el.scrollHeight + ' in ' + el.clientWidth + 'x' + el.clientHeight);
      };
      document.querySelectorAll('.page').forEach((p, i) => {
        over(p, p, 'page ' + (i + 1));
        const pr = p.getBoundingClientRect(); const foot = p.querySelector('.foot');
        p.querySelectorAll('*').forEach(e => { if (e.closest('svg') && e.tagName !== 'svg') return; if (e.closest('.wm') || e.closest('[data-kind=cover]')) return; const r = e.getBoundingClientRect();
          if (r.width && (r.right > pr.right - 24 || r.left < pr.left + 24 || r.bottom > pr.bottom - 20)) out.push('page ' + (i + 1) + ' element near the edge: ' + e.tagName + '.' + e.className);
          if (foot && !foot.contains(e) && r.height && r.bottom > foot.getBoundingClientRect().top + 0.5 && r.top < foot.getBoundingClientRect().bottom && !e.contains(foot) && e.className !== 'grid' && e.className !== 'keys' && !e.closest('.grid') && !e.closest('.keys')) out.push('page ' + (i + 1) + ' overlaps the footer: ' + e.tagName + '.' + e.className);
        });
      });
      document.querySelectorAll('.cd, .ke, .cc, .sqcard').forEach(e => {
        const er = e.getBoundingClientRect();
        e.querySelectorAll('*').forEach(c => { if ((c.closest('svg') && c.tagName !== 'svg') || c.classList.contains('ac')) return; const r = c.getBoundingClientRect(); if (r.width && (r.right > er.right + 0.5 || r.bottom > er.bottom + 0.5 || r.left < er.left - 0.5)) out.push(e.className + ' ' + (e.dataset.n || '') + ' child out of box: ' + c.tagName + '.' + c.className); }); });
      document.querySelectorAll('.sq .chk').forEach(e => { if (e.dataset.edge) return; const r = e.getBoundingClientRect(); if (!e.closest('.sq')) return; const s = e.closest('.sq').getBoundingClientRect();
        if (r.left < s.left + 8 || r.right > s.right - 8 || r.top < s.top + 8 || r.bottom > s.bottom + 0.5 && !e.dataset.edge) out.push('square element near the edge: ' + e.className + ' ' + Math.round(r.left - s.left) + ',' + Math.round(r.top - s.top)); });
      return out;
    });
    r.forEach(x => bad.push(f.split('/').pop() + ': ' + x)); await ctx.close();
  }
  await b.close(); console.log(bad.join('\n'));
})();
"""


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
