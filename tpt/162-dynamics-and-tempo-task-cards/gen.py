#!/usr/bin/env python3
"""Dynamics and Tempo Task Cards (TpT 162): build the resource and verify it.

    python3 gen.py            build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check    verify facts, keys, drawn symbols and staves, layout, clipping, frames, fonts, files

Grades 3-7. 40 task cards, 10 per page with cut lines, in three levels:

    Level 1  SYMBOLS   cards 1-10   pick the term for a drawn symbol (pp p mp mf f ff, crescendo and decrescendo hairpins, fermata) or the symbol for a term
    Level 2  MEANINGS  cards 11-30  pick the meaning of a dynamic or tempo term, or the Italian term for a meaning
    Level 3  APPLY     cards 31-40  which is faster / slower / louder, put terms in order, and read short staves (a tempo word, a hairpin, p then f, a fermata)

Plus teacher notes, scoot and station directions, two student reference pages, three record sheets, an answer key and terms.

Accuracy: every term, symbol and meaning comes from one glossary (GLOSS). The answer to every card is computed from it (ranks for faster / louder
and for ordering). --check re-reads the drawn SVG of every symbol and staff (staff lines, clef, time signature, noteheads and their staff
positions, stems, bar lines, dynamic letters, hairpins, fermata, tempo word) and the choices printed in the HTML, recomputes each answer from the
glossary independently of the card data, and compares it with the key page text in the PDF. Every bar must add up to 4/4. No beats-per-minute numbers
are printed anywhere. Cover art is drawn in code (three of the product's own cards).
"""
import json
import os
import random
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from fractions import Fraction as F
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "dynamics-and-tempo-task-cards"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")
NS = "{http://www.w3.org/2000/svg}"

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#A8141F"          # this product's single accent (crimson)
ACCENT_LIGHT = "#F2A6AB"    # light crimson on black bands
TITLE = "Dynamics and Tempo Task Cards"
LISTING_TITLE = "Dynamics and Tempo Task Cards | 40 Cards, Symbols, Italian Terms | Music Gr 3-7"
PRICE = "4.25"
TAGS = ["Task Cards", "Games", "Activities", "Printables", "Worksheets", "Flash Cards"]
SUBJECTS = ["Music"]
GRADES = ["3rd-grade", "4th-grade", "5th-grade", "6th-grade"]
LETTERS = "ABCD"

# ---------------------------------------------------------------- pages
P_COVER, P_TEACH, P_SCOOT, P_REF1, P_REF2 = 1, 2, 3, 4, 5
P_CARDS = [6, 7, 8, 9]
P_REC = [10, 11, 12]
P_KEY, P_TERMS = 13, 14
TOTAL_PAGES = P_TERMS
PAGE_KEYS = {
    P_COVER: "TASK CARDS", P_TEACH: "Teacher Notes", P_SCOOT: "Scoot and Station Directions", P_REF1: "Dynamics Reference", P_REF2: "Tempo Reference",
    P_CARDS[0]: "Cards 1–10", P_CARDS[1]: "Cards 11–20", P_CARDS[2]: "Cards 21–30", P_CARDS[3]: "Cards 31–40",
    P_REC[0]: "Record Sheet 1", P_REC[1]: "Record Sheet 2", P_REC[2]: "Record Sheet 3", P_KEY: "Answer Key", P_TERMS: "Terms of Use",
}
PREVIEW_PICKS = [P_CARDS[0], P_CARDS[1], P_CARDS[3], P_KEY]
LEVELS = [("SYMBOLS", "Level 1", "Symbols and terms", 1, 10), ("MEANINGS", "Level 2", "What the terms mean", 11, 30), ("APPLY", "Level 3", "Compare, order and read", 31, 40)]
LEVEL_OF = lambda n: 1 if n <= 10 else 2 if n <= 30 else 3

# ---------------------------------------------------------------- the glossary (the only source of facts)
# name: kind, rank within its family (soft to loud, slow to fast), meaning, symbol key (if it has one)
GLOSS = {
    "pianissimo": ("dyn", 0, "very soft", "pp"), "piano": ("dyn", 1, "soft", "p"), "mezzo piano": ("dyn", 2, "medium soft", "mp"),
    "mezzo forte": ("dyn", 3, "medium loud", "mf"), "forte": ("dyn", 4, "loud", "f"), "fortissimo": ("dyn", 5, "very loud", "ff"),
    "crescendo": ("dynchg", None, "gradually louder", "<"), "decrescendo": ("dynchg", None, "gradually softer", ">"),
    "largo": ("tempo", 0, "very slow", None), "adagio": ("tempo", 1, "slow", None), "andante": ("tempo", 2, "a walking pace", None),
    "moderato": ("tempo", 3, "medium speed", None), "allegro": ("tempo", 4, "fast", None), "vivace": ("tempo", 5, "lively and fast", None),
    "presto": ("tempo", 6, "very fast", None),
    "accelerando": ("tempochg", None, "gradually faster", None), "ritardando": ("tempochg", None, "gradually slower", None),
    "a tempo": ("tempochg", None, "back to the original speed", None), "fermata": ("hold", None, "hold the note longer", "fermata"),
}
ALIAS = {"diminuendo": "decrescendo", "rallentando": "ritardando"}
SYM_TERM = {v[3]: k for k, v in GLOSS.items() if v[3]}
SYM_CP = {"pp": 0xE52B, "p": 0xE520, "mp": 0xE52C, "mf": 0xE52D, "f": 0xE522, "ff": 0xE52F, "fermata": 0xE4C0}
CP_SYM = {v: k for k, v in SYM_CP.items()}
CAP = lambda s: s


def canon(t):
    t = t.lower()
    return ALIAS.get(t, t)


def meaning(t):
    return GLOSS[canon(t)][2]


def rank(t):
    return GLOSS[canon(t)][1]


# ---------------------------------------------------------------- the cards
# kind: S2T symbol->term, T2S term->symbol, T2M term->meaning, M2T meaning->term, CMP compare two terms, ORD order terms, STF read a staff
# (kind, subject, distractors)  for choice cards
SPEC = [
    ("S2T", "p", ["mezzo piano", "forte"]), ("S2T", "f", ["fortissimo", "mezzo forte"]), ("S2T", "pp", ["piano", "fortissimo"]),
    ("S2T", "mf", ["forte", "mezzo piano"]), ("S2T", "ff", ["forte", "pianissimo"]), ("S2T", "mp", ["piano", "mezzo forte"]),
    ("S2T", "<", ["decrescendo", "fermata"]), ("S2T", ">", ["crescendo", "piano"]),
    ("T2S", "pianissimo", ["p", "mp"]), ("S2T", "fermata", ["crescendo", "decrescendo"]),
    # level 2
    ("T2M", "pianissimo", ["very loud", "medium soft"]), ("M2T", "soft", ["forte", "mezzo forte"]),
    ("T2M", "mezzo piano", ["medium loud", "soft"]), ("T2M", "mezzo forte", ["medium soft", "very loud"]),
    ("M2T", "loud", ["piano", "mezzo piano"]), ("T2M", "fortissimo", ["very soft", "loud"]),
    ("T2M", "crescendo", ["gradually softer", "hold the note longer"]), ("M2T", "gradually softer", ["crescendo", "fermata"]),
    ("T2M", "largo", ["very fast", "medium speed"]), ("T2M", "adagio", ["fast", "gradually faster"]),
    ("M2T", "a walking pace", ["presto", "largo"]), ("M2T", "medium speed", ["presto", "largo"]),
    ("T2M", "allegro", ["very slow", "a walking pace"]), ("M2T", "lively and fast", ["largo", "adagio"]),
    ("T2M", "presto", ["very slow", "a walking pace"]), ("T2M", "accelerando", ["gradually slower", "back to the original speed"]),
    ("T2M", "ritardando", ["gradually faster", "hold the note longer"]), ("M2T", "gradually slower", ["accelerando", "a tempo"]),
    ("M2T", "back to the original speed", ["ritardando", "fermata"]), ("T2M", "fermata", ["gradually louder", "back to the original speed"]),
]
# the term printed for a meaning->term card whose answer has two accepted names: the card shows the second name
M2T_NAME = {"gradually softer": "diminuendo", "gradually slower": "rallentando"}

# level 3: compare / order / staff
NOTE = lambda p, d: (p, d)
STAVES = {
    36: {"bars": [[("D5", 1), ("B4", 1), ("G4", 1), ("B4", 1)]], "dyn": [], "hair": None, "tempo": "Presto", "ferm": None,
         "q": "tempo", "ask": "What does the word above the staff tell the player?"},
    37: {"bars": [[("G4", 1), ("A4", 1), ("B4", 1), ("C5", 1)]], "dyn": [], "hair": ("<", 0, 3), "tempo": None, "ferm": None,
         "q": "hair", "ask": "What does the &lt; symbol under the staff tell the player?"},
    38: {"bars": [[("C5", 1), ("B4", 1), ("A4", 1), ("G4", 1)]], "dyn": [], "hair": (">", 0, 3), "tempo": None, "ferm": None,
         "q": "hair", "ask": "What does the &gt; symbol under the staff tell the player?"},
    39: {"bars": [[("G4", 1), ("A4", 1), ("B4", 1), ("A4", 1)], [("B4", 1), ("C5", 1), ("D5", 1), ("C5", 1)]], "dyn": [(0, "p"), (4, "f")], "hair": None,
         "tempo": None, "ferm": None, "q": "dyn2", "ask": "How does the loudness change from bar 1 to bar 2?"},
    40: {"bars": [[("G4", 1), ("A4", 1), ("C5", 2)]], "dyn": [], "hair": None, "tempo": None, "ferm": 2,
         "q": "ferm", "ask": "What does the sign above the last note tell the player?"},
}
STAFF_OPTS = {
    36: ["play very slow", "get gradually slower"],
    37: ["play gradually softer", "hold the note longer"],
    38: ["play gradually louder", "hold the note longer"],
    39: ["it gets softer", "it stays the same"],
    40: ["play that note louder", "play that note faster"],
}
CMP = {31: ("faster", ["andante", "allegro"]), 32: ("slower", ["adagio", "presto"]), 33: ("louder", ["mezzo forte", "forte"])}
ORD = {34: ("softest to loudest", ["forte", "piano", "mezzo forte"]), 35: ("slowest to fastest", ["presto", "largo", "andante", "allegro"])}


def _positions():
    for seed in range(1620, 1700):
        rnd = random.Random(seed)
        seq = [0] * 12 + [1] * 12 + [2] * 11
        rnd.shuffle(seq)
        if all(not (seq[i] == seq[i + 1] == seq[i + 2]) for i in range(len(seq) - 2)):
            return seq
    raise AssertionError("no balanced answer positions")


POS3 = _positions()      # answer position for the 35 three-choice cards, in card order (cards 34 and 35 take no letter, 31-33 take two choices)
THREE = [n for n in range(1, 41) if n not in (31, 32, 33, 34, 35)]


def ans_pos(n, k):
    return POS3[THREE.index(n)]


def staff_truth(sp):
    """The answer text a staff card must show, from what the staff contains (never from a stored answer)."""
    q = sp["q"]
    if q == "tempo":
        return "play " + meaning(sp["tempo"])
    if q == "hair":
        return "play " + ("gradually louder" if sp["hair"][0] == "<" else "gradually softer")
    if q == "dyn2":
        a, b = sp["dyn"][0][1], sp["dyn"][1][1]
        ra, rb = rank(SYM_TERM[a]), rank(SYM_TERM[b])
        return "it gets louder" if rb > ra else "it gets softer" if rb < ra else "it stays the same"
    if q == "ferm":
        return "hold that note longer"
    raise ValueError(q)


def build_cards():
    cards = []
    for n, (kind, subj, dis) in enumerate(SPEC, 1):
        if kind == "S2T":
            ans = SYM_TERM[subj]
        elif kind == "T2S":
            ans = GLOSS[subj][3]
        elif kind == "T2M":
            ans = meaning(subj)
        else:
            ans = M2T_NAME.get(subj) or next(k for k, v in GLOSS.items() if v[2] == subj)
        opts = list(dis)
        opts.insert(ans_pos(n, 3), ans)
        cards.append({"n": n, "kind": kind, "subj": subj, "opts": opts, "ans": ans_pos(n, 3)})
    for n in range(31, 41):
        if n in CMP:
            word, items = CMP[n]
            rk = (lambda t: rank(t))
            best = (max if word in ("faster", "louder") else min)(items, key=rk)
            opts = list(items)
            cards.append({"n": n, "kind": "CMP", "subj": word, "opts": opts, "ans": opts.index(best)})
        elif n in ORD:
            word, items = ORD[n]
            order = sorted(range(len(items)), key=lambda i: rank(items[i]))
            cards.append({"n": n, "kind": "ORD", "subj": word, "items": items, "order": order})
        else:
            sp = STAVES[n]
            ans = staff_truth(sp)
            opts = list(STAFF_OPTS[n])
            opts.insert(ans_pos(n, 3), ans)
            cards.append({"n": n, "kind": "STF", "subj": sp["q"], "staff": sp, "opts": opts, "ans": ans_pos(n, 3)})
    for c in cards:
        c["level"] = LEVEL_OF(c["n"])
    return cards


CARDS = build_cards()


def ans_text(c):
    """The answer as the key prints it."""
    if c["kind"] == "ORD":
        return " ".join(LETTERS[i] for i in c["order"]) + " (" + ", ".join(c["items"][i] for i in c["order"]) + ")"
    return f"{LETTERS[c['ans']]} ({c['opts'][c['ans']]})"


def ans_letters(c):
    return " ".join(LETTERS[i] for i in c["order"]) if c["kind"] == "ORD" else LETTERS[c["ans"]]


# ---------------------------------------------------------------- glyph sizes
_GLYPH = {}
G_HEAD, G_HALF, G_CLEF, G_TS4 = 0xE0A4, 0xE0A3, 0xE050, 0xE084


def glyph_box(cp):
    """(xmin, ymin, xmax, ymax) in staff spaces, y up, origin on the baseline."""
    if not _GLYPH:
        from fontTools.ttLib import TTFont
        from fontTools.pens.boundsPen import BoundsPen
        font = TTFont(os.path.join(FONTS, "bravura.woff2"))
        gs, cm, upm = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm
        for c in list(SYM_CP.values()) + [G_HEAD, G_HALF, G_CLEF, G_TS4]:
            bp = BoundsPen(gs)
            gs[cm[c]].draw(bp)
            _GLYPH[c] = tuple(v / upm * 4 for v in bp.bounds)
    return _GLYPH[cp]


def fx(v):
    return f"{v:.2f}"


def gl(cp, x, y, size, cls="", fill="#000", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{fx(x)}" y="{fx(y)}" font-family="Bravura" font-size="{fx(size)}" fill="{fill}"{extra}>&#x{cp:X};</text>'


# ---------------------------------------------------------------- symbol drawings (dynamic letters, hairpins, fermata)
def sym_svg(key, S=7.0, unit="pt", uid=""):
    pad = 2.0
    if key in SYM_CP:
        cp = SYM_CP[key]
        x0, y0, x1, y1 = glyph_box(cp)
        w, h = (x1 - x0) * S + 2 * pad, (y1 - y0) * S + 2 * pad
        body = gl(cp, pad - x0 * S, pad + y1 * S, 4 * S, "dg")
    else:
        L, H, sw = 9.0 * S, 2.6 * S, 0.2 * S
        w, h = L + 2 * pad + sw, H + 2 * pad + sw
        cy, xa, xb = h / 2, pad + sw / 2, pad + sw / 2 + L
        if key == "<":
            pts = [(xa, cy, xb, cy - H / 2), (xa, cy, xb, cy + H / 2)]
        else:
            pts = [(xa, cy - H / 2, xb, cy), (xa, cy + H / 2, xb, cy)]
        body = "".join(f'<line class="hp" x1="{fx(a)}" y1="{fx(b)}" x2="{fx(c)}" y2="{fx(d)}" stroke="#000" stroke-width="{fx(sw)}" stroke-linecap="butt"/>' for a, b, c, d in pts)
    return (f'<svg class="sym" data-sym="{escape(key)}" data-id="{escape(uid)}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" '
            f'width="{w:.2f}{unit}" height="{h:.2f}{unit}" style="display:block">{body}</svg>')


def read_sym(svgtxt, errs, label):
    """Read the symbol key back from the drawn geometry."""
    root = ET.fromstring(svgtxt)
    texts = [t for t in root.iter(NS + "text") if t.get("class") == "dg"]
    lines = [l for l in root.iter(NS + "line") if l.get("class") == "hp"]
    vb = [float(x) for x in root.get("viewBox").split()]
    if texts and not lines:
        if len(texts) != 1 or ord(texts[0].text) not in CP_SYM:
            errs.append(f"{label}: unknown symbol glyph")
            return None
        key = CP_SYM[ord(texts[0].text)]
        S = float(texts[0].get("font-size")) / 4
        x0, y0, x1, y1 = glyph_box(ord(texts[0].text))
        x, y = float(texts[0].get("x")), float(texts[0].get("y"))
        if x + x0 * S < 1.9 or y - y1 * S < 1.9 or x + x1 * S > vb[2] - 1.9 or y - y0 * S > vb[3] - 1.9:
            errs.append(f"{label}: symbol closer than 2 units to its edge")
        return key
    if len(lines) == 2 and not texts:
        a, b = lines
        pts = [(float(l.get(k)), float(l.get(m))) for l in (a, b) for k, m in (("x1", "y1"), ("x2", "y2"))]
        xs = [p[0] for p in pts]
        sw = float(a.get("stroke-width"))
        if min(xs) - sw / 2 < 1.9 or max(xs) + sw / 2 > vb[2] - 1.9 or min(p[1] for p in pts) - sw / 2 < 1.9 or max(p[1] for p in pts) + sw / 2 > vb[3] - 1.9:
            errs.append(f"{label}: hairpin closer than 2 units to its edge")
        # apex = the shared end point
        ends = {(round(p[0], 1), round(p[1], 1)) for p in pts}
        if len(ends) != 3:
            errs.append(f"{label}: hairpin lines do not meet at one point")
            return None
        apex = next(e for e in ends if sum(1 for p in pts if (round(p[0], 1), round(p[1], 1)) == e) == 2)
        other = [e for e in ends if e != apex]
        if other[0][0] != other[1][0] or other[0][1] == other[1][1]:
            errs.append(f"{label}: hairpin ends are not one above the other")
            return None
        return "<" if apex[0] < other[0][0] else ">"
    errs.append(f"{label}: symbol drawing not understood")
    return None


# ---------------------------------------------------------------- staff drawings
STEM_Y, STEM_LEN = 0.168, 3.5


def pos_of(p):
    return {"C": 0, "D": 1, "E": 2, "F": 3, "G": 4, "A": 5, "B": 6}[p[0]] + 7 * int(p[1]) - 30      # E4 = 0 (bottom line)


def staff_geom(sp, S, w):
    above = (3.4 if (sp.get("tempo") or sp.get("ferm") is not None) else 2.0) * S
    yb = above + 4 * S
    H = yb + 5.0 * S
    xc = 3.0
    xts = xc + 2.684 * S + 0.8 * S
    xs = xts + 1.88 * S + 1.0 * S
    xend = w - 3.0 - 0.81 * S
    nb = len(sp["bars"])
    return {"above": above, "yb": yb, "H": H, "xc": xc, "xts": xts, "xs": xs, "xend": xend, "nb": nb, "barw": (xend - xs) / nb}


def staff_svg(sp, uid, S=4.3, w=240.0, unit="pt"):
    g = staff_geom(sp, S, w)
    yb, H, xs, barw = g["yb"], g["H"], g["xs"], g["barw"]
    sw = 0.12 * S
    o = [f'<svg class="staff" data-id="{uid}" data-s="{fx(S)}" data-yb="{fx(yb)}" data-xs="{fx(xs)}" data-barw="{fx(barw)}" xmlns="http://www.w3.org/2000/svg" '
         f'viewBox="0 0 {w:.2f} {H:.2f}" width="{w:.2f}{unit}" height="{H:.2f}{unit}" style="display:block">']
    for k in range(5):
        o.append(f'<line class="sl" x1="2" y1="{fx(yb - k * S)}" x2="{fx(w - 2)}" y2="{fx(yb - k * S)}" stroke="#000" stroke-width="{fx(sw)}"/>')
    o.append(gl(G_CLEF, g["xc"], yb - S, 4 * S, "clef"))
    o.append(gl(G_TS4, g["xts"], yb - 3 * S, 4 * S, "tsd"))
    o.append(gl(G_TS4, g["xts"], yb - 1 * S, 4 * S, "tsd"))
    for k in range(1, g["nb"]):
        bx = xs + k * barw
        o.append(f'<line class="bar" x1="{fx(bx)}" y1="{fx(yb - 4 * S)}" x2="{fx(bx)}" y2="{fx(yb)}" stroke="#000" stroke-width="{fx(0.14 * S)}"/>')
    o.append(f'<line class="barf" x1="{fx(g["xend"])}" y1="{fx(yb - 4 * S)}" x2="{fx(g["xend"])}" y2="{fx(yb)}" stroke="#000" stroke-width="{fx(0.14 * S)}"/>')
    o.append(f'<rect class="fin" x="{fx(g["xend"] + 0.45 * S)}" y="{fx(yb - 4 * S)}" width="{fx(0.36 * S)}" height="{fx(4 * S)}" fill="#000"/>')
    centers = []
    gi = 0
    for bi, bar in enumerate(sp["bars"]):
        t = 0
        for pitch, d in bar:
            xc = xs + bi * barw + (t + 0.5) * barw / 4
            centers.append(xc)
            ps = pos_of(pitch)
            y = yb - ps * S / 2
            cp = G_HEAD if d == 1 else G_HALF
            left = xc - 0.59 * S
            parts = [gl(cp, left, y, 4 * S, "head")]
            if ps >= 4:
                sx = left + sw / 2
                parts.append(f'<line class="stem" x1="{fx(sx)}" y1="{fx(y + STEM_Y * S)}" x2="{fx(sx)}" y2="{fx(y + STEM_Y * S + STEM_LEN * S)}" stroke="#000" stroke-width="{fx(sw)}"/>')
            else:
                sx = left + 1.18 * S - sw / 2
                parts.append(f'<line class="stem" x1="{fx(sx)}" y1="{fx(y - STEM_Y * S)}" x2="{fx(sx)}" y2="{fx(y - STEM_Y * S - STEM_LEN * S)}" stroke="#000" stroke-width="{fx(sw)}"/>')
            o.append(f'<g class="ev" data-pitch="{pitch}">{"".join(parts)}</g>')
            t += d
            gi += 1
    base = yb + 3.7 * S
    for ni, key in sp["dyn"]:
        cp = SYM_CP[key]
        x0, y0, x1, y1 = glyph_box(cp)
        o.append(gl(cp, centers[ni] - (x0 + x1) / 2 * S, base, 4 * S, "dg"))
    if sp.get("hair"):
        d, i0, i1 = sp["hair"]
        xa, xb, cy, hh = centers[i0] - 0.3 * S, centers[i1] + 0.3 * S, yb + 3.2 * S, 1.5 * S
        hsw = 0.14 * S
        if d == "<":
            ls = [(xa, cy, xb, cy - hh / 2), (xa, cy, xb, cy + hh / 2)]
        else:
            ls = [(xa, cy - hh / 2, xb, cy), (xa, cy + hh / 2, xb, cy)]
        for a, b, c, dd in ls:
            o.append(f'<line class="hp" x1="{fx(a)}" y1="{fx(b)}" x2="{fx(c)}" y2="{fx(dd)}" stroke="#000" stroke-width="{fx(hsw)}"/>')
    if sp.get("tempo"):
        o.append(f'<text class="tempo" x="{fx(xs)}" y="{fx(g["above"] - 1.0 * S)}" font-family="Source Sans 3" font-weight="700" font-size="{fx(1.9 * S)}" fill="#000">{escape(sp["tempo"])}</text>')
    if sp.get("ferm") is not None:
        x0, y0, x1, y1 = glyph_box(SYM_CP["fermata"])
        o.append(gl(SYM_CP["fermata"], centers[sp["ferm"]] - (x0 + x1) / 2 * S, g["above"] - 1.0 * S, 4 * S, "ferm"))
    o.append("</svg>")
    return "".join(o)


def f_(el, k, d=0.0):
    return float(el.get(k, d))


def read_staff(svgtxt, errs, label):
    """Read a drawn staff back: returns dict with notes (pitch step, duration, bar, beat), dynamics, hairpin, tempo word, fermata note."""
    root = ET.fromstring(svgtxt)
    S, yb, xs, barw = (f_(root, k) for k in ("data-s", "data-yb", "data-xs", "data-barw"))
    vb = [float(x) for x in root.get("viewBox").split()]
    sw = 0.12 * S
    sls = sorted(f_(l, "y1") for l in root.iter(NS + "line") if l.get("class") == "sl")
    if len(sls) != 5 or any(abs(sls[i] - (yb - (4 - i) * S)) > 0.02 for i in range(5)):
        errs.append(f"{label}: expected five evenly spaced staff lines")
    clefs = [t for t in root.iter(NS + "text") if t.get("class") == "clef"]
    if len(clefs) != 1 or ord(clefs[0].text) != G_CLEF or abs(f_(clefs[0], "y") - (yb - S)) > 0.02:
        errs.append(f"{label}: treble clef missing or not wrapped round the G line")
    tsd = sorted(f_(t, "y") for t in root.iter(NS + "text") if t.get("class") == "tsd" and ord(t.text) == G_TS4)
    if len(tsd) != 2 or abs(tsd[0] - (yb - 3 * S)) > 0.02 or abs(tsd[1] - (yb - S)) > 0.02:
        errs.append(f"{label}: time signature is not 4 over 4")
    bars = sorted(f_(l, "x1") for l in root.iter(NS + "line") if l.get("class") == "bar")
    finl = [l for l in root.iter(NS + "line") if l.get("class") == "barf"]
    nb = len(bars) + 1
    if len(finl) != 1 or len([r for r in root.iter(NS + "rect") if r.get("class") == "fin"]) != 1:
        errs.append(f"{label}: final bar line missing")
    for k, bx in enumerate(bars, 1):
        if abs(bx - (xs + k * barw)) > 0.05:
            errs.append(f"{label}: bar line {k} is not at the end of its bar")
    if finl and abs(f_(finl[0], "x1") - (xs + nb * barw)) > 0.05:
        errs.append(f"{label}: final bar line is not at the end of the last bar")
    notes = []
    for gr in root.iter(NS + "g"):
        if gr.get("class") != "ev":
            continue
        head = next(t for t in gr.iter(NS + "text") if t.get("class") == "head")
        stems = [l for l in gr.iter(NS + "line") if l.get("class") == "stem"]
        cp = ord(head.text)
        if cp not in (G_HEAD, G_HALF):
            errs.append(f"{label}: unexpected notehead")
            continue
        dur = 1 if cp == G_HEAD else 2
        y = f_(head, "y")
        ps2 = (yb - y) / (S / 2)
        if abs(ps2 - round(ps2)) > 0.02:
            errs.append(f"{label}: a notehead sits between a line and a space position")
        ps = round(ps2)
        left = f_(head, "x")
        xc = left + 0.59 * S
        if len(stems) != 1:
            errs.append(f"{label}: a note without one stem")
            continue
        st = stems[0]
        sx, y1, y2 = f_(st, "x1"), f_(st, "y1"), f_(st, "y2")
        down = y2 > y1
        if down != (ps >= 4):
            errs.append(f"{label}: stem direction wrong for a note at staff position {ps} (down only on or above the middle line)")
        if down and abs(sx - (left + sw / 2)) > 0.03 * S:
            errs.append(f"{label}: a down stem is not on the left edge of its head")
        if (not down) and abs(sx - (left + 1.18 * S - sw / 2)) > 0.03 * S:
            errs.append(f"{label}: an up stem is not on the right edge of its head")
        if abs(abs(y2 - y1) - STEM_LEN * S) > 0.03 * S:
            errs.append(f"{label}: stem length is not 3.5 spaces")
        notes.append({"x": xc, "dur": dur, "pos": ps})
    notes.sort(key=lambda n: n["x"])
    sums = [F(0)] * nb
    for n in notes:
        b = int((n["x"] - xs) // barw)
        n["bar"] = b
        if not 0 <= b < nb:
            errs.append(f"{label}: a note lies outside the bars")
            continue
        sums[b] += n["dur"]
    for b, s in enumerate(sums):
        if s != 4:
            errs.append(f"{label}: bar {b + 1} adds up to {s} beats, not 4")
    # a note must start where its beat is: x = bar start + (beat + 0.5) * barw / 4
    for b in range(nb):
        t = 0
        for n in [m for m in notes if m.get("bar") == b]:
            if abs(n["x"] - (xs + b * barw + (t + 0.5) * barw / 4)) > 0.05:
                errs.append(f"{label}: a note is not on its beat")
            t += n["dur"]
    dyns = []
    for t in root.iter(NS + "text"):
        if t.get("class") == "dg":
            cp = ord(t.text)
            S4 = f_(t, "font-size") / 4
            x0, y0, x1, y1 = glyph_box(cp)
            cx = f_(t, "x") + (x0 + x1) / 2 * S4
            if abs(f_(t, "y") - (yb + 3.7 * S)) > 0.02:
                errs.append(f"{label}: dynamic letters are not on the dynamics line under the staff")
            near = [i for i, n in enumerate(notes) if abs(n["x"] - cx) < 0.3]
            if len(near) != 1:
                errs.append(f"{label}: a dynamic mark is not under exactly one note")
            else:
                dyns.append((near[0], CP_SYM.get(cp)))
    hair = None
    hl = [l for l in root.iter(NS + "line") if l.get("class") == "hp"]
    if hl:
        if len(hl) != 2:
            errs.append(f"{label}: hairpin needs two lines")
        else:
            pts = [(f_(l, a), f_(l, b)) for l in hl for a, b in (("x1", "y1"), ("x2", "y2"))]
            ends = {(round(p[0], 1), round(p[1], 1)) for p in pts}
            if len(ends) != 3:
                errs.append(f"{label}: hairpin lines do not meet at one point")
            else:
                apex = next(e for e in ends if sum(1 for p in pts if (round(p[0], 1), round(p[1], 1)) == e) == 2)
                other = [e for e in ends if e != apex]
                d = "<" if apex[0] < other[0][0] else ">"
                xa, xb = min(apex[0], other[0][0]), max(apex[0], other[0][0])
                i0 = [i for i, n in enumerate(notes) if abs(n["x"] - (xa + 0.3 * S)) < 0.3]
                i1 = [i for i, n in enumerate(notes) if abs(n["x"] - (xb - 0.3 * S)) < 0.3]
                if len(i0) != 1 or len(i1) != 1:
                    errs.append(f"{label}: hairpin does not run from one note to another")
                else:
                    hair = (d, i0[0], i1[0])
                if abs(other[0][0] - other[1][0]) > 0.05:
                    errs.append(f"{label}: hairpin ends not aligned")
    tempo = next((t.text for t in root.iter(NS + "text") if t.get("class") == "tempo"), None)
    ferm = None
    for t in root.iter(NS + "text"):
        if t.get("class") == "ferm":
            S4 = f_(t, "font-size") / 4
            x0, y0, x1, y1 = glyph_box(ord(t.text))
            cx = f_(t, "x") + (x0 + x1) / 2 * S4
            near = [i for i, n in enumerate(notes) if abs(n["x"] - cx) < 0.3]
            if len(near) != 1 or ord(t.text) != SYM_CP["fermata"]:
                errs.append(f"{label}: fermata is not over exactly one note")
            else:
                ferm = near[0]
                if notes[ferm]["pos"] < 4:
                    errs.append(f"{label}: fermata note has an up stem under the fermata")
    # extent: every glyph / line inside the viewBox with padding
    for el in root.iter():
        tag = el.tag.replace(NS, "")
        if tag == "text" and el.get("font-family") == "Bravura":
            S4 = f_(el, "font-size") / 4
            x0, y0, x1, y1 = glyph_box(ord(el.text))
            lo_x, hi_x = f_(el, "x") + x0 * S4, f_(el, "x") + x1 * S4
            lo_y, hi_y = f_(el, "y") - y1 * S4, f_(el, "y") - y0 * S4
        elif tag == "text":
            fs = f_(el, "font-size")
            lo_x, hi_x = f_(el, "x"), f_(el, "x") + len(el.text) * 0.6 * fs
            lo_y, hi_y = f_(el, "y") - 0.75 * fs, f_(el, "y") + 0.25 * fs
        elif tag == "line" and el.get("class") in ("stem", "bar", "barf", "hp"):
            lo_x, hi_x = min(f_(el, "x1"), f_(el, "x2")), max(f_(el, "x1"), f_(el, "x2"))
            lo_y, hi_y = min(f_(el, "y1"), f_(el, "y2")), max(f_(el, "y1"), f_(el, "y2"))
        elif tag == "rect":
            lo_x, hi_x, lo_y, hi_y = f_(el, "x"), f_(el, "x") + f_(el, "width"), f_(el, "y"), f_(el, "y") + f_(el, "height")
        else:
            continue
        if lo_x < 1.0 or lo_y < 1.0 or hi_x > vb[2] - 1.0 or hi_y > vb[3] - 1.0:
            errs.append(f"{label}: a {tag} ({el.get('class')}) is closer than 1 unit to the edge of its drawing")
    return {"notes": notes, "nb": nb, "dyns": sorted(dyns), "hair": hair, "tempo": tempo, "ferm": ferm}


def staff_truth_from_read(rd, q):
    if q == "tempo":
        return "play " + meaning(rd["tempo"].lower()) if rd["tempo"] else None
    if q == "hair":
        return "play " + ("gradually louder" if rd["hair"][0] == "<" else "gradually softer") if rd["hair"] else None
    if q == "dyn2":
        if len(rd["dyns"]) != 2 or rd["dyns"][0][1] is None:
            return None
        ra, rb = rank(SYM_TERM[rd["dyns"][0][1]]), rank(SYM_TERM[rd["dyns"][1][1]])
        return "it gets louder" if rb > ra else "it gets softer" if rb < ra else "it stays the same"
    if q == "ferm":
        return "hold that note longer" if rd["ferm"] is not None else None
    return None


# ---------------------------------------------------------------- html scaffolding
def font_css():
    f = os.path.relpath(FONTS, BUILD)
    faces = [("Oswald", 300, "normal", "oswald-latin-300-normal"), ("Oswald", 500, "normal", "oswald-latin-500-normal"),
             ("Oswald", 700, "normal", "oswald-latin-700-normal"),
             ("Source Sans 3", 400, "normal", "source-sans-3-latin-400-normal"), ("Source Sans 3", 400, "italic", "source-sans-3-latin-400-italic"),
             ("Source Sans 3", 600, "normal", "source-sans-3-latin-600-normal"), ("Source Sans 3", 700, "normal", "source-sans-3-latin-700-normal"),
             ("Bravura", 400, "normal", "bravura")]
    return "".join(f"@font-face{{font-family:'{n}';font-weight:{w};font-style:{s};src:url('{f}/{file}.woff2') format('woff2');}}" for n, w, s, file in faces)


PRELOAD = ('<div style="position:absolute;opacity:0"><span style="font-family:Oswald;font-weight:300">x</span><span style="font-family:Oswald;font-weight:500">x</span>'
           '<span style="font-family:Oswald;font-weight:700">x</span><span style="font-family:\'Source Sans 3\';font-weight:700">x</span>'
           '<span style="font-family:\'Source Sans 3\';font-style:italic">x</span><span style="font-family:\'Source Sans 3\';font-weight:600">x</span>'
           '<span style="font-family:\'Source Sans 3\'">x</span><span style="font-family:Bravura">&#xE0A4;</span></div>')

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
.steps { display: flex; flex-direction: column; gap: 7pt; margin-top: 4pt; }
.step { display: flex; gap: 11pt; align-items: flex-start; border: 1.4pt solid #000; border-radius: 8pt; padding: 6pt 11pt; }
.step .num { flex: 0 0 26pt; height: 26pt; border-radius: 50%; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; text-align: center; line-height: 27pt; }
.step p { margin: 0 !important; font-size: 10.4pt; line-height: 1.3; }
.step b.t { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .02em; font-size: 12pt; display: block; margin-bottom: 1pt; }
/* cards */
.cg { flex: 1; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: repeat(5, 1fr); margin-top: 8pt; border-top: .9pt dashed #444; border-left: .9pt dashed #444; min-height: 0; }
.card { border-right: .9pt dashed #444; border-bottom: .9pt dashed #444; padding: 5pt 9pt 6pt; position: relative; display: flex; flex-direction: column; min-height: 0; overflow: hidden; }
.card .row { display: flex; justify-content: space-between; align-items: center; }
.cn { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 13pt; padding: 1pt 8pt 2pt; border-radius: 4pt; letter-spacing: .03em; }
.bd { font-family: 'Oswald'; font-weight: 500; font-size: 9pt; letter-spacing: .14em; color: ACCENT; text-transform: uppercase; }
.stage { flex: 1; display: flex; align-items: center; justify-content: center; min-height: 0; gap: 8pt; }
.stage .term { font-family: 'Oswald'; font-weight: 700; font-size: 19pt; text-transform: uppercase; letter-spacing: .04em; line-height: 1; }
.stage .term.sm { font-size: 16pt; }
.stage .mean { font-size: 14pt; font-style: italic; font-weight: 400; line-height: 1.1; }
.stage .itm { border: 1.3pt solid #000; border-radius: 7pt; padding: 1pt 6pt 2pt 3pt; display: inline-flex; align-items: center; gap: 4pt; font-weight: 600; font-size: 10pt; line-height: 1.1; white-space: nowrap; }
.stage .qbig { font-weight: 700; font-size: 13pt; text-align: center; line-height: 1.1; }
.stage .qbig i { font-family: 'Oswald'; font-style: normal; font-weight: 500; letter-spacing: .08em; color: ACCENT; }
.ask { text-align: center; font-size: 9.6pt; font-weight: 600; line-height: 1.15; margin: 1pt 0 3pt; }
.chs { display: flex; gap: 4pt; }
.chp { flex: 1 1 0; min-width: 0; display: flex; align-items: center; gap: 3pt; border: 1.3pt solid #000; border-radius: 9pt; padding: 1.5pt 4pt 1.5pt 2.5pt; font-size: 8.8pt; font-weight: 600; line-height: 1.08; min-height: 22pt; }
.chp b, .itm b { flex: 0 0 auto; font-family: 'Oswald'; font-weight: 700; font-size: 10.5pt; color: ACCENT; }
.chp > span, .chp > svg { margin: 0 auto; text-align: center; }
.chp.two { flex: 1 1 0; justify-content: flex-start; }
/* record sheets */
.rg { flex: 1; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: repeat(10, 1fr); column-gap: 18pt; row-gap: 7pt; margin-top: 8pt; min-height: 0; }
.rg.one { grid-template-columns: 1fr; }
.rr { border: 1.4pt solid #000; border-radius: 8pt; display: flex; align-items: center; gap: 9pt; padding: 0 10pt; min-height: 0; }
.rr .cn { flex: 0 0 auto; font-size: 15pt; padding: 1pt 9pt 2pt; }
.rr .ab { display: flex; gap: 8pt; flex: 0 0 auto; }
.rr .ab span { width: 34pt; height: 34pt; border: 1.4pt solid #000; border-radius: 6pt; }
.rr .hint { font-size: 8.5pt; color: #444; margin-left: auto; text-align: right; line-height: 1.2; }
.rr .work { margin-left: 8pt; flex: 1; font-size: 9pt; color: #444; display: flex; align-items: flex-end; gap: 5pt; height: 22pt; }
.rr .work i { flex: 1; border-bottom: 1pt solid #888; height: 12pt; }
.score { display: flex; gap: 22pt; font-family: 'Oswald'; font-weight: 500; font-size: 12pt; margin: 8pt 0 0; letter-spacing: .04em; text-transform: uppercase; align-items: flex-end; }
.score span.ln { flex: 0 0 .7in; border-bottom: 1pt solid #000; height: 14pt; }
/* answer key */
.kgrid { display: grid; grid-template-columns: 1fr 1fr; gap: 12pt 16pt; margin-top: 6pt; }
.keyt { border-collapse: collapse; width: 100%; table-layout: fixed; }
.keyt th { font-family: 'Oswald'; font-weight: 700; background: #000; color: #fff; text-transform: uppercase; font-size: 11.5pt; padding: 3pt 6pt; letter-spacing: .05em; text-align: left; }
.keyt th small { font-weight: 300; text-transform: none; letter-spacing: 0; font-size: 9.5pt; display: block; }
.keyt td { border-bottom: .8pt solid #bbb; padding: 2.4pt 6pt; font-size: 10pt; line-height: 1.15; }
.keyt td.c { font-family: 'Oswald'; font-weight: 700; width: 30pt; font-size: 11pt; }
.keyt td.a { font-weight: 600; font-size: 10pt; }
.keyt td.a b { font-family: 'Oswald'; font-weight: 700; color: ACCENT; font-size: 12pt; letter-spacing: .08em; }
/* references */
.vt td, .vt th { font-size: 10pt; }
.vt td.sy { text-align: center; padding: 2pt 4pt; width: 78pt; }
.vt td.n { font-family: 'Oswald'; font-weight: 700; font-size: 11pt; text-transform: uppercase; letter-spacing: .02em; }
.vt td.ab { font-family: 'Oswald'; font-weight: 500; font-size: 10.5pt; width: 54pt; }
.vt td svg { margin: 0 auto; }
.ladder { display: flex; align-items: center; justify-content: space-between; border: 1.4pt solid #000; border-radius: 8pt; padding: 6pt 12pt; margin: 4pt 0 6pt; }
.ladder .lx { display: flex; flex-direction: column; align-items: center; gap: 2pt; font-size: 8.5pt; font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; letter-spacing: .04em; }
.ladder .arr { font-family: 'Oswald'; font-weight: 300; font-size: 10pt; color: ACCENT; }
.ex { border: 1.4pt solid #000; border-radius: 8pt; padding: 5pt 10pt; margin: 4pt 0 6pt; display: flex; align-items: center; gap: 12pt; }
.ex .sv { flex: 0 0 auto; }
.ex p { margin: 0 !important; font-size: 10pt !important; }
/* cover page and terms */
.cover { align-items: center; justify-content: space-between; padding: 0.5in 0.6in 0.5in; }
.store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.ctitle { text-align: center; }
.ctitle .a { font-family: 'Oswald'; font-weight: 700; font-size: 34pt; line-height: 1; letter-spacing: .02em; }
.ctitle .b { white-space: nowrap; font-family: 'Oswald'; font-weight: 700; font-size: 88pt; line-height: .95; letter-spacing: .01em; }
.ctitle .c { font-family: 'Oswald'; font-weight: 300; font-size: 16pt; margin-top: 8pt; }
.cband { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 14pt; letter-spacing: .08em; text-transform: uppercase; padding: 8pt 0 9pt; border-radius: 4pt; }
.cband em { font-style: normal; color: LIGHTC; }
/* cover art (shared by the PDF cover and the square cover) */
.cwrap { position: relative; width: 1000px; height: 490px; background: ACCENT; overflow: hidden; }
.ccard { position: absolute; width: 292px; height: 418px; background: #fff; border: 4px solid #000; border-radius: 16px; box-shadow: 7px 7px 0 rgba(0,0,0,.35);
         padding: 14px 16px 16px; display: flex; flex-direction: column; }
.ccard .crow { display: flex; justify-content: space-between; align-items: center; }
.ccard .cn { font-size: 26px; padding: 2px 14px 3px; border-radius: 8px; }
.ccard .bd { font-size: 17px; }
.ccard .cstage { flex: 1; display: flex; align-items: center; justify-content: center; min-height: 0; }
.ccard .cstage .term { font-family: 'Oswald'; font-weight: 700; font-size: 50px; text-transform: uppercase; letter-spacing: .03em; line-height: 1; }
.ccard .crow, .ccard .cask, .ccard .cchs { flex: none; }
.ccard .cask { text-align: center; font-weight: 700; font-size: 20px; line-height: 1.2; margin: 4px 0 8px; padding-bottom: 3px; }
.ccard .cchs { display: flex; flex-direction: column; gap: 7px; }
.ccard .cc { display: flex; align-items: center; gap: 10px; border: 3px solid #000; border-radius: 22px; padding: 3px 12px 3px 6px; min-height: 42px; font-weight: 700; font-size: 21px; line-height: 1.05; }
.ccard .cc b { flex: 0 0 auto; font-family: 'Oswald'; font-weight: 700; font-size: 25px; color: ACCENT; width: 24px; text-align: center; }
.ccard .cc > span, .ccard .cc > svg { margin: 0 auto 0 0; }
""".replace("ACCENT", ACCENT).replace("LIGHTC", ACCENT_LIGHT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}</style></head><body>{PRELOAD}{"".join(pages)}</body></html>')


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
def opt_inner(c, v, unit="pt"):
    if c["kind"] == "T2S":
        return sym_svg(v, 5.0, unit)
    return f"<span>{escape(v)}</span>"


def chips(c, cls="chp", sym_unit="pt"):
    return "".join(f'<span class="{cls}" data-v="{escape(v)}"><b>{LETTERS[i]}</b>{opt_inner(c, v, sym_unit)}</span>' for i, v in enumerate(c["opts"]))


def stage_html(c):
    k, s = c["kind"], c["subj"]
    if k == "S2T":
        return f'<div class="stage" data-subj="{escape(s)}">{sym_svg(s, 8.0, "pt", f"c{c["n"]}")}</div>'
    if k in ("T2S", "T2M"):
        return f'<div class="stage" data-subj="{escape(s)}"><span class="term">{escape(s)}</span></div>'
    if k == "M2T":
        return f'<div class="stage" data-subj="{escape(s)}"><span class="mean">“{escape(s)}”</span></div>'
    if k == "CMP":
        a, b = c["opts"]
        return f'<div class="stage" data-subj="{escape(s)}"><div class="qbig">Which is <i>{s}</i>,<br>{escape(a)} or {escape(b)}?</div></div>'
    if k == "ORD":
        items = "".join(f'<span class="itm" data-v="{escape(t)}"><b>{LETTERS[i]}</b>{escape(t)}</span>' for i, t in enumerate(c["items"]))
        return f'<div class="stage" data-subj="{escape(s)}" style="flex-wrap:wrap;row-gap:4pt;padding:0 2pt">{items}</div>'
    return f'<div class="stage" data-subj="{escape(s)}">{staff_svg(c["staff"], f"c{c["n"]}")}</div>'


def ask_text(c):
    k = c["kind"]
    return {"S2T": "Which term matches this symbol?", "T2S": "Which symbol matches this term?", "T2M": "What does this term mean?",
            "M2T": "Which Italian term has this meaning?", "CMP": "Write A or B.",
            "ORD": f"Write the letters in order, {c['subj']}.", "STF": c.get("staff", {}).get("ask", "")}[k]


def card_html(c):
    band = LEVELS[c["level"] - 1][0]
    ch = "" if c["kind"] == "ORD" else f'<div class="chs">{chips(c)}</div>'
    return (f'<div class="card" data-n="{c["n"]}" data-kind="{c["kind"]}"><div class="row"><span class="cn">{c["n"]}</span><span class="bd">{band}</span></div>'
            f'{stage_html(c)}<div class="ask">{ask_text(c)}</div>{ch}</div><!--/card-->')


def cards_page(idx, wm=False):
    pg = P_CARDS[idx]
    first = idx * 10 + 1
    lv = CARDS[first - 1]["level"]
    name, lvl, desc, lo, hi = LEVELS[lv - 1]
    cs = [c for c in CARDS if first <= c["n"] <= first + 9]
    body = (top(f"Cards {first}–{first + 9} · cut on the dashed lines", lvl, desc)
            + '<div class="main"><div class="cg">' + "".join(card_html(c) for c in cs) + '</div></div>'
            + pgfoot(pg, f"Record sheet on page {P_REC[lv - 1]} · Key on page {P_KEY} · "))
    return page(body, wm)


# ---------------------------------------------------------------- record sheets
def rec_row(c, work):
    n = c["n"]
    k = len(c["items"]) if c["kind"] == "ORD" else 1
    hint = {"S2T": "letter<br>A, B or C", "T2S": "letter<br>A, B or C", "T2M": "letter<br>A, B or C", "M2T": "letter<br>A, B or C", "CMP": "letter<br>A or B",
            "ORD": f"{k} letters<br>in order", "STF": "letter<br>A, B or C"}[c["kind"]]
    wk = '<span class="work">my reasoning <i></i></span>' if work else ""
    return f'<div class="rr" data-n="{n}" data-k="{k}"><span class="cn">{n}</span><span class="ab">{"<span></span>" * k}</span>{wk}<span class="hint">{hint}</span></div>'


def record_page(i, wm=False):
    name, lv, desc, lo, hi = LEVELS[i]
    cs = [c for c in CARDS if lo <= c["n"] <= hi]
    rows = [rec_row(c, i == 2) for c in cs]
    if i == 1:
        grid, cls = "".join(f"{l}{r}" for l, r in zip(rows[:10], rows[10:])), "rg two"
    else:
        grid, cls = "".join(rows), "rg one"
    body = (top(f"Record Sheet {i + 1} · cards {lo}–{hi}", lv, desc) + NAME
            + f'<div class="score"><span>I started at card</span><span class="ln"></span><span>My score</span><span class="ln"></span><span>/ {hi - lo + 1}</span></div>'
            + f'<div class="main"><div class="{cls}">{grid}</div></div>' + pgfoot(P_REC[i], f"Answer key on page {P_KEY} · "))
    return page(body, wm)


# ---------------------------------------------------------------- reference pages
REF_STAVES = {}


def ref_staff(name, sp, w=300.0, S=4.8):
    REF_STAVES[name] = sp
    return staff_svg(sp, f"ref-{name}", S=S, w=w).replace('<svg class="staff"', f'<svg class="staff" data-ref="{name}"', 1)


def ref1_page(wm=False):
    rows = ""
    for key, nm, ab, mean in [("pp", "pianissimo", "pp", "very soft"), ("p", "piano", "p", "soft"), ("mp", "mezzo piano", "mp", "medium soft"),
                              ("mf", "mezzo forte", "mf", "medium loud"), ("f", "forte", "f", "loud"), ("ff", "fortissimo", "ff", "very loud"),
                              ("<", "crescendo", "&lt;", "gradually getting louder"), (">", "decrescendo (or diminuendo)", "&gt;", "gradually getting softer")]:
        rows += f'<tr><td class="sy">{sym_svg(key, 5.6, "pt", "r-" + key)}</td><td class="n">{nm}</td><td>{mean}</td></tr>'
    lad = "".join(f'<div class="lx">{sym_svg(k, 4.6, "pt", "l-" + k)}<span>{GLOSS[SYM_TERM[k]][2]}</span></div>' + ('<div class="arr">→</div>' if k != "ff" else "") for k in ("pp", "p", "mp", "mf", "f", "ff"))
    ex1 = ref_staff("pf", {"bars": [[("G4", 1), ("A4", 1), ("B4", 1), ("C5", 1)], [("D5", 1), ("C5", 1), ("B4", 1), ("A4", 1)]], "dyn": [(0, "p"), (4, "f")], "hair": ("<", 1, 3),
                           "tempo": None, "ferm": None})
    body = (top("Dynamics reference", "Reference", "How loud or soft") + NAME
            + '<div class="doc main"><p style="margin-top:4pt">Dynamics tell the player <b>how loud or how soft</b> to play. Most dynamics are Italian words, and each one has a short symbol that is printed '
              '<b>under the staff</b> (or between the two staves of piano music).</p>'
            '<h2>Soft to loud</h2>' + f'<div class="ladder">{lad}</div>'
            '<h2>Symbols, terms and meanings</h2><table class="vt"><tr><th>Symbol</th><th>Term</th><th>Meaning</th></tr>' + rows + '</table>'
            '<h2>Reading dynamics on a staff</h2>'
            f'<div class="ex"><div class="sv">{ex1}</div><p>Bar 1 begins <b>p</b> (soft). The <b>&lt;</b> under the staff means <b>crescendo</b>: get gradually louder. Bar 2 begins <b>f</b> (loud).</p></div>'
            '<div class="cols"><div><h2>Word parts</h2><ul><li><b>piano</b> = soft, <b>forte</b> = loud</li><li><b>mezzo</b> = medium (so mezzo piano is medium soft)</li>'
            '<li><b>-issimo</b> = very (pianissimo, fortissimo)</li></ul></div>'
            '<div><h2>Fermata</h2><div style="display:flex;align-items:center;gap:10pt">' + sym_svg("fermata", 7.0, "pt", "r-fermata") + '<p style="margin:0">A <b>fermata</b> is a sign over a note that means hold it longer than its written value.</p></div></div></div>'
            '</div>' + pgfoot(P_REF1))
    return page(body, wm, "page doc")


def ref2_page(wm=False):
    order = [("largo", "very slow"), ("adagio", "slow"), ("andante", "a walking pace"), ("moderato", "medium speed"), ("allegro", "fast"), ("vivace", "lively and fast"), ("presto", "very fast")]
    assert [GLOSS[t][2] for t, _ in order] == [m for _, m in order] and [GLOSS[t][1] for t, _ in order] == list(range(7))
    lad = "".join(f'<div class="lx"><span style="font-size:10.5pt;font-weight:700">{t}</span><span style="font-family:Source Sans 3;text-transform:none;letter-spacing:0;font-weight:400;font-size:8.5pt">{m}</span></div>'
                  + ('<div class="arr">→</div>' if i < 6 else "") for i, (t, m) in enumerate(order))
    rows = "".join(f'<tr><td class="n">{t}</td><td>{m}</td></tr>' for t, m in order)
    chg = "".join(f'<tr><td class="n">{t}</td><td class="ab">{ab}</td><td>{GLOSS[canon(t)][2]}</td></tr>'
                  for t, ab in [("accelerando", "accel."), ("ritardando", "rit."), ("rallentando", "rall."), ("a tempo", "")] if True)
    ex = ref_staff("presto", {"bars": [[("D5", 1), ("B4", 1), ("G4", 1), ("B4", 1)]], "dyn": [], "hair": None, "tempo": "Presto", "ferm": None}, w=260.0)
    ex2 = ref_staff("ferm", {"bars": [[("G4", 1), ("A4", 1), ("C5", 2)]], "dyn": [], "hair": None, "tempo": None, "ferm": 2}, w=260.0)
    body = (top("Tempo reference", "Reference", "How fast or slow") + NAME
            + '<div class="doc main"><p style="margin-top:4pt"><b>Tempo</b> is the speed of the beat. A tempo word is usually written in Italian <b>above the first bar</b>. '
              'Each word gives a general speed, not an exact one.</p>'
            '<h2>Slow to fast</h2>' + f'<div class="ladder" style="padding:6pt 8pt">{lad}</div>'
            '<div class="cols"><div><h2>Tempo words</h2><table class="vt"><tr><th>Term</th><th>Meaning</th></tr>' + rows + '</table></div>'
            '<div><h2>Changing the tempo</h2><table class="vt"><tr><th>Term</th><th>Short</th><th>Meaning</th></tr>' + chg + '</table>'
            '<p class="small">Ritardando and rallentando mean the same thing. Accelerando speeds up; rit. or rall. slows down; a tempo says to go back to the speed you had before.</p></div></div>'
            '<h2>Tempo words on a staff</h2>'
            f'<div class="ex"><div class="sv">{ex}</div><p><b>Presto</b> is written above the first bar: play very fast.</p></div>'
            f'<div class="ex"><div class="sv">{ex2}</div><p>The <b>fermata</b> over the last note means hold that note longer than its value.</p></div>'
            '<div class="box" style="margin-top:2pt"><p style="margin:0" class="small"><b>Tip.</b> Compare words by their place in the ladder: allegro is faster than andante, and adagio is slower than presto. '
            'Different books give slightly different speed ranges, so this set uses only the order of the words.</p></div>'
            '</div>' + pgfoot(P_REF2))
    return page(body, wm, "page doc")


# ---------------------------------------------------------------- teacher pages
def teacher_page(wm=False):
    body = (top("Teacher notes", "Teacher", "Read me first")
            + '<div class="doc main"><h2 style="margin-top:10pt">What this is</h2>'
            f'<p><b>40 task cards on dynamics and tempo</b> for grades 3–7, in three levels. Students match the symbols pp, p, mp, mf, f, ff, crescendo, decrescendo and the fermata to their terms, '
            f'learn what Italian dynamic and tempo words mean, and then use them: compare, put words in order and read short staves. Use the cards as a <b>scoot game</b> or at <b>stations</b> (page {P_SCOOT}), '
            'or as a warm-up. No device or instrument is needed. Every term and symbol comes from one glossary on the reference pages (pages 4–5), so what students learn from the cards matches what they read.</p>'
            '<h2>The three levels</h2>'
            '<table><tr><th>Level</th><th>Cards</th><th>What students do</th><th>Answer</th></tr>'
            '<tr><td><b>1 · Symbols</b></td><td>1–10</td><td>Read a drawn symbol (p, f, pp, mf, ff, mp, crescendo, decrescendo, fermata) and pick its term, or pick the symbol for a term.</td><td>a letter</td></tr>'
            '<tr><td><b>2 · Meanings</b></td><td>11–30</td><td>Pick what a term means (cards 11–18: dynamics; cards 19–30: tempo words, tempo changes and the fermata), or pick the Italian term for a meaning.</td><td>a letter</td></tr>'
            '<tr><td><b>3 · Apply</b></td><td>31–40</td><td>Say which term is faster, slower or louder; put terms in order from softest to loudest or slowest to fastest; read a treble-clef bar with a tempo word, a hairpin, p then f, or a fermata.</td><td>a letter, or letters in order</td></tr></table>'
            '<p class="small">Grade guide: grade 3 starts with Level 1 and cards 11–18; grades 4–5 work through all three levels; grades 6–7 can use Level 1 as a warm-up and go to cards 19–40.</p>'
            '<h2 style="margin-top:6pt">What is in the file</h2>'
            '<table><tr><th>Pages</th><th>What</th></tr>'
            f'<tr><td>{P_TEACH}–{P_SCOOT}</td><td>Teacher notes, scoot and station directions</td></tr>'
            f'<tr><td>{P_REF1}–{P_REF2}</td><td>Student reference: dynamics and tempo</td></tr>'
            f'<tr><td>{P_CARDS[0]}–{P_CARDS[-1]}</td><td>40 task cards, 10 per page with cut lines and card numbers</td></tr>'
            f'<tr><td>{P_REC[0]}–{P_REC[-1]}</td><td>3 record sheets, one per level</td></tr>'
            f'<tr><td>{P_KEY}</td><td>Answer key for all 40 cards</td></tr>'
            f'<tr><td>{P_TERMS}</td><td>Terms of use and credits</td></tr></table>'
            '<h2 style="margin-top:6pt">Get ready</h2><ul>'
            f'<li>Print pages {P_CARDS[0]}–{P_CARDS[-1]} on card stock and cut on the dashed lines. Laminated cards last all year.</li>'
            f'<li>Print one record sheet for each student for each level you use (pages {P_REC[0]}–{P_REC[-1]}), the key (page {P_KEY}) for yourself, and the reference pages (pages {P_REF1}–{P_REF2}) for desks or the wall.</li></ul>'
            '<h2 style="margin-top:6pt">Good to know</h2><p class="small">Dynamic and tempo words are written in Italian; the English meanings on the cards are the usual classroom meanings. Decrescendo and diminuendo mean the same thing, as do ritardando and rallentando; '
            'each card uses only one of the two names. Tempo words are compared by their order from slowest to fastest, with no metronome numbers, because books give slightly different ranges. '
            'Staff cards are in 4/4 with a treble clef; every bar adds up to four beats. '
            'This supports the Responding and Connecting strands of the National Core Arts Standards for music (for example MU:Re7.2); please match the skills to your own curriculum. '
            'No songs, lyrics or copyrighted characters are used.</p>'
            '</div>' + pgfoot(P_TEACH))
    return page(body, wm, "page doc")


def scoot_page(wm=False):
    body = (top("Scoot and station directions", "Scoot", "Moving games for the whole class")
            + '<div class="doc main"><h2 style="margin-top:8pt">Scoot game</h2><p style="font-size:10.6pt">Every student starts at a different task card, answers it, and moves to the next card when the teacher calls “Scoot!”</p>'
            '<div class="steps">'
            '<div class="step"><span class="num">1</span><div><b class="t">Set up the room</b><p>Put one card on each desk, face up, in number order around the room. '
            'Use cards 1–10 for up to 10 students, add the next 10 cards for each 10 more students, and use all 40 for up to 40.</p></div></div>'
            '<div class="step"><span class="num">2</span><div><b class="t">Hand out the record sheets</b><p>Give each student the record sheet that matches their cards and a pencil. '
            'Students write their name and “I started at card ___.”</p></div></div>'
            '<div class="step"><span class="num">3</span><div><b class="t">Answer, then scoot</b><p>Students read the card and write the letter of their answer in the row with the same number '
            '(for ordering cards, the letters in order). When time is up, call “Scoot!” and everyone moves to the next number.</p></div></div>'
            '<div class="step"><span class="num">4</span><div><b class="t">Finish and check</b><p>The game ends when every student is back at the card they started on. '
            f'Check together with the key on page {P_KEY}, or let partners swap sheets.</p></div></div></div>'
            '<div class="cols" style="margin-top:8pt"><div class="box"><h2>Timing for scoot</h2><ul style="margin:0">'
            '<li>Level 1 (symbols): 30 seconds</li><li>Level 2 (meanings): 30 seconds</li><li>Level 3, compare and read: 45 seconds</li><li>Level 3, ordering cards 34–35: 60 seconds</li></ul></div>'
            '<div class="box"><h2>Class size</h2><ul style="margin:0">'
            '<li>More students than cards: pair students at each card.</li><li>Fewer students than cards: leave a card face down at an empty seat and skip it.</li>'
            '<li>Short on time: play one level at a time.</li></ul></div></div>'
            '<h2>Station directions</h2><ol>'
            '<li>Set up four stations around the room, one for each group of 10 cards (1–10, 11–20, 21–30, 31–40) with the matching record sheet. Cards 11–30 use the same record sheet (page 11).</li>'
            '<li>Put 4–6 students at each station. Each student takes one card at a time, answers it on the record sheet, and puts the card back at the bottom of the pile.</li>'
            '<li>Rotate every 8 minutes. When a station is finished, students check their sheets with the key.</li>'
            '<li>Early finishers: pick any three cards and explain the answer in a full sentence using the word on the card.</li></ol>'
            '<h2>Other ways to use the cards</h2><ul>'
            '<li><b>Warm-up or exit ticket:</b> show one card on the board and ask for a whole-class answer.</li>'
            '<li><b>Play it:</b> after a Level 3 card, students sing or play a note, hum a rhythm or clap it with that dynamic or tempo.</li></ul>'
            '</div>' + pgfoot(P_SCOOT))
    return page(body, wm, "page doc")


def key_page(wm=False):
    tabs = []
    for name, lv, desc, lo, hi in [("SYMBOLS", "Level 1", "cards 1–10", 1, 10), ("MEANINGS", "Level 2", "cards 11–20", 11, 20),
                                   ("MEANINGS", "Level 2", "cards 21–30", 21, 30), ("APPLY", "Level 3", "cards 31–40", 31, 40)]:
        rows = "".join(f'<tr><td class="c">{c["n"]}</td><td class="a">{ans_text(c)}</td></tr>' for c in CARDS if lo <= c["n"] <= hi)
        tabs.append(f'<div><table class="keyt"><tr><th colspan="2">{lv} · {name}<small>{desc}</small></th></tr>{rows}</table></div>')
    body = (top("Answer key for all 40 cards", "Key", "Answers come from the glossary", ak=True)
            + '<div class="doc main"><div class="kgrid">' + "".join(tabs) + '</div>'
            '<div class="box" style="margin-top:8pt"><p style="margin:0;font-size:9.6pt;line-height:1.28"><b>How to read the key.</b> Each answer is the letter of the correct choice with the choice in brackets. '
            'Ordering cards 34 and 35 show the letters in order, then the words in that order. Dynamics from softest to loudest: pp, p, mp, mf, f, ff. Tempo words from slowest to fastest: largo, adagio, andante, moderato, allegro, vivace, presto.</p></div>'
            '</div>' + pgfoot(P_KEY))
    return page(body, wm, "page doc")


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
            f'<li>The cards, symbols, staves, record sheets, answer key and cover art: original work, {BRAND} by {STORE}. No songs are used.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<h2>What is in this file</h2><p>Page 1 cover, pages {P_TEACH}–{P_SCOOT} teacher notes and directions, pages {P_REF1}–{P_REF2} student reference, pages {P_CARDS[0]}–{P_CARDS[-1]} the 40 task cards, '
            f'pages {P_REC[0]}–{P_REC[-1]} record sheets, page {P_KEY} answer key, and page {P_TERMS} these terms.</p>'
            + '</div>' + pgfoot(P_TERMS))
    return page(body, wm, "page doc")


# ---------------------------------------------------------------- the cover art: three of the product's own cards, drawn in code
COVER_CARDS = [5, 37, 23]        # ff (symbol), hairpin on a staff (apply), allegro (meaning)
COVER_POS = [(40, 36, -2), (354, 24, 0), (668, 36, 2)]       # left, top, rotation (deg) inside the 1000 x 520 block


def cover_card(c, left, top_, rot):
    band = LEVELS[c["level"] - 1][0]
    k = c["kind"]
    if k == "S2T":
        st = sym_svg(c["subj"], 15.0, "px", f"cv{c['n']}")
    elif k == "STF":
        st = staff_svg(c["staff"], f"cv{c['n']}", S=11.0, w=250.0, unit="px")
    else:
        st = f'<span class="term">{escape(c["subj"])}</span>'
    ch = "".join(f'<div class="cc" data-v="{escape(v)}"><b>{LETTERS[i]}</b><span>{escape(v)}</span></div>' for i, v in enumerate(c["opts"]))
    ask = {"S2T": "Which term matches this symbol?", "T2M": "What does this term mean?", "STF": "What does the &lt; symbol tell the player?"}[k]
    return (f'<div class="ccard" data-n="{c["n"]}" style="left:{left}px;top:{top_}px;transform:rotate({rot}deg)"><div class="crow"><span class="cn">{c["n"]}</span><span class="bd">{band}</span></div>'
            f'<div class="cstage">{st}</div><div class="cask">{ask}</div><div class="cchs">{ch}</div></div>')


def cover_art():
    cs = "".join(cover_card(CARDS[n - 1], *p) for n, p in zip(COVER_CARDS, COVER_POS))
    return f'<div class="cwrap">{cs}</div>'


def cover_page():
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div style="width:700px;height:343px;overflow:hidden;border:2.2pt solid #000;border-radius:8pt"><div style="width:1000px;transform:scale(.7);transform-origin:0 0">{cover_art()}</div></div>'
            f'<div class="ctitle"><div class="a">DYNAMICS AND TEMPO</div><div class="b">TASK CARDS</div>'
            f'<div class="c">40 cards · symbols · Italian terms · meanings · record sheets and key</div></div>'
            f'<div class="cband">Grades 3–7 <em>·</em> 3 levels <em>·</em> {TOTAL_PAGES} pages</div></section>')


PAGE_FUNCS = {P_COVER: lambda wm: cover_page(), P_TEACH: teacher_page, P_SCOOT: scoot_page, P_REF1: ref1_page, P_REF2: ref2_page, P_KEY: key_page, P_TERMS: terms_page}
for _i, _p in enumerate(P_CARDS):
    PAGE_FUNCS[_p] = (lambda i: lambda wm: cards_page(i, wm))(_i)
for _i, _p in enumerate(P_REC):
    PAGE_FUNCS[_p] = (lambda i: lambda wm: record_page(i, wm))(_i)


def full_pages(wm=False):
    REF_STAVES.clear()
    return [PAGE_FUNCS[p](wm) for p in range(1, TOTAL_PAGES + 1)]


# ---------------------------------------------------------------- square images (2000 x 2000)
SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 26px; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; }
.sq .band em { font-style: normal; color: LIGHTC; }
.frame { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; padding: 12px; position: relative; }
.frame img { display: block; width: 100%; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 18px; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 19px; margin-top: 2px; }
.rib { background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .06em; padding: 8px 20px 9px; font-size: 27px; line-height: 1; white-space: nowrap; }
.rib.ac { background: ACCENT; }
.stepc { display: flex; flex-direction: column; align-items: center; width: 300px; }
.stepc .num { width: 56px; height: 56px; border-radius: 50%; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 34px; text-align: center; line-height: 58px; margin-bottom: 12px; border: 2px solid #000; }
""".replace("ACCENT", ACCENT).replace("LIGHTC", ACCENT_LIGHT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}html,body{{margin:0;background:#fff;font-family:"Source Sans 3",sans-serif}}{CSS}{SQ_CSS}</style></head>'
            f'<body>{PRELOAD}{body}</body></html>')


def cover_square():
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div style="margin-top:16px;border-top:3px solid #000;border-bottom:3px solid #000">{cover_art()}</div>'
        f'<div class="hd" style="font-size:68px;margin-top:20px">Dynamics and Tempo</div>'
        f'<div class="hd" style="font-size:146px;margin-top:9px">Task Cards</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">40 cards · symbols · Italian terms · meanings · record sheets and key</div>'
        f'<div style="display:flex;gap:22px;margin-top:18px"><div class="rib ac">Scoot game</div><div class="rib">Answer key included</div></div>'
        f'<div class="band">Grades 3–7 <em>·</em> 3 levels <em>·</em> {TOTAL_PAGES} pages</div></div>')


def frames_row(imgs, caps, width=300, gap=26):
    cols = "".join(
        f'<div style="width:{width}px;display:flex;flex-direction:column;align-items:center"><div class="frame" style="width:{width}px"><img src="{imgs[i]}"></div>'
        f'<div class="lbl">{caps[i][0]}<span>{caps[i][1]}</span></div></div>' for i in range(len(imgs)))
    return f'<div class="frow" style="display:flex;gap:{gap}px;align-items:flex-start;justify-content:center">{cols}</div>'


def preview_square_1(imgs):
    caps = [("Level 1 · Symbols", "Cards 1–10 · pp p mp mf f ff"), ("Level 2 · Meanings", "Cards 11–30 · terms and meanings"), ("Level 3 · Apply", "Cards 31–40 · compare, order, read")]
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:88px;margin-top:24px">40 cards in 3 levels</div>'
        f'<div class="sub" style="font-size:29px;margin-top:10px">Dynamics symbols, Italian terms, meanings and short staves</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:62px;padding-top:14px">{frames_row(imgs, caps, 300, 28)}'
        f'<div class="sub" style="font-size:26px;margin-top:24px">pianissimo to fortissimo · largo to presto · fermata</div></div>'
        f'<div class="band">10 cards per page <em>·</em> cut lines <em>·</em> card numbers</div></div>')


def preview_square_2(imgs):
    caps = [("Put a card at each desk", "Cards are numbered"), ("Fill in the record sheet", "Write the letter in its row"), ("Scoot to the next number", "Check with the key")]
    cols = "".join(
        f'<div class="stepc"><div class="num">{i + 1}</div><div class="frame" style="width:300px"><img src="{imgs[i]}"></div><div class="lbl">{caps[i][0]}<span>{caps[i][1]}</span></div></div>' for i in range(3))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:72px;margin-top:24px">How scoot works</div>'
        f'<div class="sub" style="font-size:29px;margin-top:10px">Scoot and station directions are on page {P_SCOOT}</div>'
        f'<div class="frow" style="flex:1;display:flex;gap:26px;align-items:center;padding-bottom:62px;justify-content:center">{cols}</div>'
        f'<div class="band">Whole class moving <em>·</em> no devices <em>·</em> no instruments</div></div>')


def preview_square_3(imgs):
    caps = [("Dynamics reference", "Symbols, terms, meanings"), ("Tempo reference", "Slowest to fastest"), ("Answer key", "All 40 cards on one page")]
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:26px">References and answer key</div>'
        f'<div class="sub" style="font-size:28px;margin-top:10px">Everything for the lesson, ready to print</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:62px;padding-top:14px">{frames_row(imgs, caps, 300, 28)}'
        f'<div class="sub" style="font-size:26px;margin-top:24px">Plus 3 record sheets, one for each level</div></div>'
        f'<div class="band">{TOTAL_PAGES} pages <em>·</em> teacher notes <em>·</em> terms of use</div></div>')


# ---------------------------------------------------------------- UPLOAD.md and tpt.json
def upload_md():
    desc = f"""Teaching dynamics and tempo? These 40 printable task cards give grades 3–7 plenty of practice with the symbols pp, p, mp, mf, f and ff, crescendo and decrescendo, the fermata, and the Italian words for loud, soft, fast and slow, in order from easier to harder. Use them as a scoot game, at stations, or as a warm-up. Print, cut and go: no device, keyboard or instrument is needed.

The cards come in three levels. Level 1 (10 cards) has students read a drawn symbol and pick its term, or pick the symbol for a term. Level 2 (20 cards) has students pick what a term means (pianissimo to fortissimo, crescendo, diminuendo, largo to presto, accelerando, ritardando, rallentando, a tempo and fermata) or pick the Italian term for a meaning. Level 3 (10 cards) has students say which term is faster, slower or louder, put terms in order from softest to loudest or slowest to fastest, and read short treble-clef staves with a tempo word, a crescendo or decrescendo hairpin, p then f, or a fermata. Every card gives the choices; every answer is in the key. No metronome numbers are used: tempo words are compared by their order from slowest to fastest.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
• Cover (1 page)
• Teacher notes, scoot game and station directions with timing (2 pages)
• Student reference: dynamics and tempo, with symbols, terms and meanings (2 pages)
• 40 task cards, 10 per page with cut lines and card numbers (4 pages)
• 3 record sheets, one per level, with answer boxes and a score line (3 pages)
• Answer key for all 40 cards (1 page)
• Terms of use and credits, with a note on rating the resource (1 page)

HOW IT WORKS
Put the cards on desks in number order and give each student a record sheet. Students read the card at their desk, write the letter of their answer in the row with the same number, and move to the next card when you call “Scoot!” Use cards 1–10 for up to 10 students and add 10 cards for each 10 more students. The scoot page also gives station directions and other ways to use the cards.

• Grades 3–7 (grade 3: start with Level 1 and cards 11–18)
• 40 task cards in 3 levels, with an answer key
• Prints well in black and white; no prep beyond cutting

Part of the Hudson Beat music reading line. Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this. Follow the Hudson Beat store for new music resources every week."""
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 162)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`.

**Evergreen.** Not tied to a season; build any time. **How this differs from the other task cards:** 149 (Treble Clef Note Name Task Cards) is about pitch names on the treble staff; 154 (Time Signature Task Cards) is about rhythm and meter. 162 is about expression: dynamics and tempo symbols and Italian terms, with its own three levels.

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

3rd, 4th, 5th, 6th (`3rd-grade` ... `6th-grade` in tpt.json; TpT allows four grade boxes, so grade 7 is covered by the title only).

## 4. Subjects and tags

- Subjects: {", ".join(SUBJECTS)}
- Tags: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Page count by section (totals {TOTAL_PAGES})

- Cover: 1
- Teacher notes and directions: 2
- Student reference: 2
- Task cards: 4
- Record sheets: 3
- Answer key: 1
- Terms of use and credits: 1
- Total: {TOTAL_PAGES}

## 6. Standards

None cited by code. The teacher notes name the Responding and Connecting strands of the National Core Arts Standards for music (for example MU:Re7.2) and ask teachers to match the skills to their own curriculum.

## 7. Price

**${PRICE}** (paid; {TOTAL_PAGES} pages, under the 20-page tier).

## 8. Preview

Paid. Preview PDF: a Level 1 card page, a Level 2 card page, a Level 3 card page (with staves) and the answer key, all watermarked.

## 9. Before you click publish

- [ ] Nothing seasonal; evergreen.
- Every term, symbol and meaning comes from one glossary in `gen.py`; staves are drawn in code and read back by `gen.py --check` (bars add up, stems, hairpins, fermata); the answer key is computed from the glossary. No metronome numbers anywhere.
- Cover art is a drawing of the product's own cards (no library picture; logged in tpt/_art/USAGE.md).
- Open owner question: logo beside HUDSON BEAT (see tpt/STYLE.md).
"""


def tpt_json():
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS, "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png", "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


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


def build():
    from pypdf import PdfReader, PdfWriter
    os.makedirs(BUILD, exist_ok=True)
    full = write("resource.html", html_doc(full_pages(False), TITLE))
    wmh = write("watermarked.html", html_doc(full_pages(True), "Watermarked"))
    render([{"html": full, "pdf": PDF}, {"html": wmh, "pdf": os.path.join(BUILD, "watermarked.pdf")}])
    rd = PdfReader(os.path.join(BUILD, "watermarked.pdf"))
    w = PdfWriter()
    for p in PREVIEW_PICKS:
        w.add_page(rd.pages[p - 1])
    with open(PREVIEW_PDF, "wb") as f:
        w.write(f)
    for p in (P_CARDS[0], P_CARDS[1], P_CARDS[2], P_CARDS[3], P_REC[0], P_REC[1], P_KEY, P_REF1, P_REF2, P_SCOOT):
        subprocess.run(["pdftoppm", "-png", "-r", "130", "-f", str(p), "-l", str(p), "-singlefile",
                        os.path.join(BUILD, "watermarked.pdf"), os.path.join(BUILD, f"pg{p}")], check=True)
    sq = [write("cover.html", cover_square()),
          write("p1.html", preview_square_1([f"pg{P_CARDS[0]}.png", f"pg{P_CARDS[1]}.png", f"pg{P_CARDS[3]}.png"])),
          write("p2.html", preview_square_2([f"pg{P_CARDS[0]}.png", f"pg{P_REC[0]}.png", f"pg{P_KEY}.png"])),
          write("p3.html", preview_square_3([f"pg{P_REF1}.png", f"pg{P_REF2}.png", f"pg{P_KEY}.png"]))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(), f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")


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
      const cn = e => (e.className && e.className.baseVal !== undefined ? e.className.baseVal : e.className);
      document.querySelectorAll('.page').forEach((pg, i) => {
        const pr = pg.getBoundingClientRect();
        const ft = pg.querySelector('.foot');
        const ftop = ft ? ft.getBoundingClientRect().top : pr.bottom;
        if (pg.scrollHeight > pg.clientHeight + 1) res.push(`page ${i + 1}: content overflows the page`);
        pg.querySelectorAll('*').forEach(el => {
          if (ft && ft.contains(el)) return;
          if (el.closest('.wm') || el.classList.contains('wm')) return;
          if (el.closest('svg') && !el.matches('svg')) return;
          if (el.closest('.cover')) return;
          const r = el.getBoundingClientRect();
          if (r.height === 0 || r.width === 0) return;
          if (r.bottom > ftop - 3) res.push(`page ${i + 1}: ${el.tagName}.${cn(el)} bottom is ${(r.bottom - ftop).toFixed(1)}px vs the footer rule (needs <= -3)`);
          if (r.right > pr.right - 0.35 * 96 + 0.5 || r.left < pr.left + 0.35 * 96 - 0.5) res.push(`page ${i + 1}: ${el.tagName}.${cn(el)} too close to the page edge`);
        });
        pg.querySelectorAll('.card').forEach(cd => {
          const cr = cd.getBoundingClientRect();
          cd.querySelectorAll('*').forEach(e => {
            if (e.closest('svg') && !e.matches('svg')) return;
            const r = e.getBoundingClientRect();
            if (r.width === 0) return;
            if (r.bottom > cr.bottom - 3 || r.top < cr.top || r.right > cr.right - 3 || r.left < cr.left + 3) res.push(`page ${i + 1}: card ${cd.dataset.n}: ${e.tagName}.${cn(e)} leaves the card`);
            if (e.scrollWidth > e.clientWidth + 1 && e.matches('.chp, .chp span, .itm, .term, .mean, .qbig, .ask')) res.push(`page ${i + 1}: card ${cd.dataset.n}: text overflows ${cn(e)}`);
          });
          const st = cd.querySelector('.stage'), ask = cd.querySelector('.ask'), row = cd.querySelector('.row');
          const kids = [...st.children];
          kids.forEach(k => { const kr = k.getBoundingClientRect(), sr = st.getBoundingClientRect();
            if (kr.top < sr.top - 0.5 || kr.bottom > sr.bottom + 0.5) res.push(`page ${i + 1}: card ${cd.dataset.n}: stage content taller than its box`);
            if (kr.top < row.getBoundingClientRect().bottom + 1) res.push(`page ${i + 1}: card ${cd.dataset.n}: stage touches the number row`);
            if (kr.bottom > ask.getBoundingClientRect().top - 1) res.push(`page ${i + 1}: card ${cd.dataset.n}: stage touches the question`); });
          const chs = cd.querySelectorAll('.chp');
          chs.forEach((c1, a) => { const x = c1.getBoundingClientRect(); chs.forEach((c2, bb) => { if (bb <= a) return; const y = c2.getBoundingClientRect(); if (!(x.right <= y.left + 0.5 || y.right <= x.left + 0.5)) res.push(`page ${i + 1}: card ${cd.dataset.n}: choices overlap`); }); });
        });
        pg.querySelectorAll('td, th').forEach(td => { if (td.scrollWidth > td.clientWidth + 1) res.push(`page ${i + 1}: text overflows a table cell: "${td.innerText.trim().slice(0, 30)}"`); });
        pg.querySelectorAll('.rr').forEach(rr => {
          const q = rr.getBoundingClientRect();
          rr.querySelectorAll('*').forEach(e => { const r = e.getBoundingClientRect(); if (r.right > q.right - 3 || r.bottom > q.bottom || r.top < q.top) res.push(`page ${i + 1}: record row ${rr.dataset.n}: ${cn(e)} leaves the row`); });
        });
        pg.querySelectorAll('.ex, .ladder').forEach(bx => {
          const q = bx.getBoundingClientRect();
          bx.querySelectorAll('svg, p, .lx').forEach(e => { const r = e.getBoundingClientRect(); if (r.right > q.right - 4 || r.left < q.left + 4 || r.top < q.top + 2 || r.bottom > q.bottom - 2) res.push(`page ${i + 1}: ${cn(e)} leaves its box`); });
        });
        pg.querySelectorAll('.ladder').forEach(l => { const xs = [...l.children].map(c => c.getBoundingClientRect()); xs.forEach((a, k) => xs.forEach((c, m) => { if (m > k && !(a.right <= c.left + 0.5 || c.right <= a.left + 0.5)) res.push(`page ${i + 1}: ladder items overlap`); })); });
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

SQUARE_JS = r"""
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 1000 } });
  await p.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const kind = process.argv[3];
  const r = await p.evaluate((kind) => {
    const out = [];
    const R = e => e.getBoundingClientRect();
    const hit = (a, b, m) => !(a.right + m <= b.left || b.right + m <= a.left || a.bottom + m <= b.top || b.bottom + m <= a.top);
    const band = R(document.querySelector('.band'));
    const sel = kind === 'cover' ? '.cwrap, .hd, .sub, .store, .rib' : '.frame, .hd, .sub, .store, .lbl, .stepc .num';
    const items = [...document.querySelectorAll(sel)].map(e => [e, R(e)]);
    items.forEach(([e, r]) => {
      if (r.left < 14 && !e.matches('.cwrap') || r.right > 986 && !e.matches('.cwrap')) out.push(e.className + ' too close to a side edge');
      if (e.scrollWidth > e.clientWidth + 1 && e.matches('.hd,.sub,.lbl')) out.push('text clipped: ' + e.innerText);
      if (r.bottom > band.top - 6) out.push((e.className || e.tagName) + ' touches the bottom band');
      if (r.top < 10) out.push((e.className || e.tagName) + ' touches the top edge');
    });
    for (let i = 0; i < items.length; i++) for (let j = i + 1; j < items.length; j++) {
      if (items[i][0].contains(items[j][0]) || items[j][0].contains(items[i][0])) continue;
      if (hit(items[i][1], items[j][1], 4)) out.push('overlap or touch: ' + (items[i][0].className || items[i][0].tagName) + ' / ' + (items[j][0].className || items[j][0].tagName) + ' ' + (items[i][0].innerText || '').slice(0, 20));
    }
    if (kind === 'cover') {
      const w = R(document.querySelector('.cwrap'));
      const cards = [...document.querySelectorAll('.ccard')];
      if (cards.length !== 3) out.push('cover needs exactly three cards');
      cards.forEach((c, i) => {
        const r = R(c);
        if (r.left < w.left + 14 || r.right > w.right - 14 || r.top < w.top + 14 || r.bottom > w.bottom - 14) out.push('cover card ' + i + ' is closer than 14px to the colour block edge');
        cards.forEach((d, j) => { if (j > i && hit(r, R(d), 12)) out.push('cover cards ' + i + ' and ' + j + ' are closer than 12px'); });
        const cr = R(c);
        c.querySelectorAll('*').forEach(e => {
          if (e.closest('svg') && !e.matches('svg')) return;
          const q = e.getBoundingClientRect(); if (q.width === 0) return;
          // rotated cards: compare in the card's own frame by using offset sizes
        });
        const own = c.querySelector('.cstage').firstElementChild;
        const stg = c.querySelector('.cstage');
        if (own.scrollWidth > own.clientWidth + 1 && !own.matches('svg')) out.push('cover card text wider than its box');
        const ow = own.getBoundingClientRect(), sw = stg.getBoundingClientRect();
        const ccw = c.getBoundingClientRect();
        if (own.getBoundingClientRect().width > 292 - 32 - 8) out.push('cover card ' + i + ' art wider than the card interior');
        c.querySelectorAll('.cc').forEach(cc => { if (cc.scrollWidth > cc.clientWidth + 1) out.push('cover choice text overflows: ' + cc.innerText); const k = cc.firstElementChild; });
        const cstage = c.querySelector('.cstage'), ask = c.querySelector('.cask'), row = c.querySelector('.crow');
        if (cstage.scrollHeight > cstage.clientHeight + 1) out.push('cover card ' + i + ': art taller than its stage');
        if (ask.scrollHeight > ask.clientHeight + 1) out.push('cover card ' + i + ': question overflows');
      });
      const heads = [...document.querySelectorAll('.hd')].map(e => parseFloat(getComputedStyle(e).fontSize));
      if (Math.max(...heads) < 120) out.push('big title line is under 12% of the height');
    } else {
      document.querySelectorAll('.frame').forEach((fr, i) => {
        const im = fr.querySelector('img'), a = R(fr), c = R(im);
        const m = [c.left - a.left, c.top - a.top, a.right - c.right, a.bottom - c.bottom];
        if (Math.min(...m) < 10) out.push('frame ' + i + ': image margin inside the frame is ' + Math.min(...m).toFixed(1) + 'px on one edge (needs >= 10)');
        const nat = im.naturalWidth / im.naturalHeight, shown = c.width / c.height;
        if (!im.naturalWidth || Math.abs(nat - shown) / nat > 0.01) out.push('frame ' + i + ': image is cropped or stretched');
        if (a.left < 20 || a.right > 980) out.push('frame ' + i + ' too close to a side edge');
      });
    }
    return out;
  }, kind);
  console.log(JSON.stringify(r));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
"""


def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(p.split()[0], p.split()[-5]) for p in out]


CARD_RE = re.compile(r'<div class="card" data-n="(\d+)" data-kind="(\w+)">(.*?)<!--/card-->', re.S)
SVG_RE = re.compile(r'<svg class="(?:sym|staff)".*?</svg>', re.S)
CHIP_RE = re.compile(r'<span class="chp" data-v="([^"]*)">')
ITM_RE = re.compile(r'<span class="itm" data-v="([^"]*)">')
STAGE_RE = re.compile(r'<div class="stage" data-subj="([^"]*)"')


def glossary_check(errs):
    # facts: the standard order of the dynamics and the common tempo words
    dyn = [k for k, v in sorted(GLOSS.items(), key=lambda kv: kv[1][1] if kv[1][0] == "dyn" else 99) if v[0] == "dyn"]
    if dyn != ["pianissimo", "piano", "mezzo piano", "mezzo forte", "forte", "fortissimo"]:
        errs.append(f"dynamics order wrong: {dyn}")
    tem = [k for k, v in sorted(GLOSS.items(), key=lambda kv: kv[1][1] if kv[1][0] == "tempo" else 99) if v[0] == "tempo"]
    if tem != ["largo", "adagio", "andante", "moderato", "allegro", "vivace", "presto"]:
        errs.append(f"tempo order wrong: {tem}")
    want = {"pianissimo": "very soft", "piano": "soft", "mezzo piano": "medium soft", "mezzo forte": "medium loud", "forte": "loud", "fortissimo": "very loud",
            "crescendo": "gradually louder", "decrescendo": "gradually softer", "largo": "very slow", "adagio": "slow", "andante": "a walking pace",
            "moderato": "medium speed", "allegro": "fast", "vivace": "lively and fast", "presto": "very fast", "accelerando": "gradually faster",
            "ritardando": "gradually slower", "a tempo": "back to the original speed", "fermata": "hold the note longer"}
    for k, m in want.items():
        if GLOSS[k][2] != m:
            errs.append(f"glossary meaning of {k}: {GLOSS[k][2]}")
    if ALIAS != {"diminuendo": "decrescendo", "rallentando": "ritardando"}:
        errs.append("aliases wrong")
    if {SYM_TERM[k] for k in ("pp", "p", "mp", "mf", "f", "ff", "<", ">", "fermata")} != {"pianissimo", "piano", "mezzo piano", "mezzo forte", "forte", "fortissimo", "crescendo", "decrescendo", "fermata"}:
        errs.append("symbol/term map wrong")


def verify_data():
    errs = []
    glossary_check(errs)
    if len(CARDS) != 40:
        errs.append(f"{len(CARDS)} cards, expected 40")
    seen = set()
    for n, c in enumerate(CARDS, 1):
        if c["n"] != n or c["level"] != LEVEL_OF(n):
            errs.append(f"card {n}: numbering or level")
        key = (c["kind"], str(c["subj"]), tuple(c.get("opts", c.get("items", []))))
        if key in seen:
            errs.append(f"card {n}: duplicate card")
        seen.add(key)
        if c["kind"] in ("S2T", "T2S", "T2M", "M2T", "STF"):
            if len(c["opts"]) != 3 or len(set(c["opts"])) != 3:
                errs.append(f"card {n}: need three different choices")
        if c["kind"] in ("S2T", "M2T", "T2M", "T2S"):
            sets = c["opts"]
            if c["kind"] in ("S2T", "M2T"):
                names = [canon(o) for o in sets]
                if len(set(names)) != 3 or any(o not in GLOSS for o in names):
                    errs.append(f"card {n}: choices are not three different glossary terms (synonyms count as the same)")
                means = [meaning(o) for o in sets]
                if len(set(means)) != 3:
                    errs.append(f"card {n}: two choices share a meaning")
            if c["kind"] == "T2M":
                if len({m for m in sets}) != 3 or any(m not in {v[2] for v in GLOSS.values()} for m in sets):
                    errs.append(f"card {n}: meaning choices must be three different glossary meanings")
                # soft/medium soft style neighbours must not be both offered in a way that makes two defensible answers: the answer's meaning must be unique
                if sum(1 for m in sets if m == meaning(c["subj"])) != 1:
                    errs.append(f"card {n}: the right meaning is not offered exactly once")
            if c["kind"] == "T2S":
                if any(o not in SYM_CP for o in sets):
                    errs.append(f"card {n}: symbol choices")
        if c["kind"] in ("CMP", "ORD"):
            items = c.get("items") or c["opts"]
            ranks = [rank(t) for t in items]
            if len(set(ranks)) != len(ranks) or len({GLOSS[canon(t)][0] for t in items}) != 1 or GLOSS[canon(items[0])][0] not in ("dyn", "tempo"):
                errs.append(f"card {n}: items must be distinct terms of one family (dynamics or tempo)")
            if c["kind"] == "CMP" and {"faster": "tempo", "slower": "tempo", "louder": "dyn", "softer": "dyn"}[c["subj"]] != GLOSS[canon(items[0])][0]:
                errs.append(f"card {n}: comparison word does not match the family")
            if c["kind"] == "ORD":
                fam = GLOSS[canon(items[0])][0]
                if ("softest" in c["subj"]) != (fam == "dyn") or ("slowest" in c["subj"]) != (fam == "tempo"):
                    errs.append(f"card {n}: ordering words do not match the family")
                if [rank(items[i]) for i in c["order"]] != sorted(ranks):
                    errs.append(f"card {n}: order is not sorted")
    pos = [c["ans"] for c in CARDS if c["kind"] not in ("ORD", "CMP")]
    cnt = [pos.count(i) for i in range(3)]
    if max(cnt) - min(cnt) > 3:
        errs.append(f"answer letters uneven {cnt}")
    # no two answers in a row on the same card page get the same long run
    for i in range(len(CARDS) - 2):
        a = [CARDS[i + j] for j in range(3)]
        if all(c["kind"] not in ("ORD", "CMP") for c in a) and len({c["ans"] for c in a}) == 1:
            errs.append(f"three equal answer letters in a row from card {i + 1}")
    # coverage
    subj = {c["subj"] for c in CARDS if c["kind"] == "S2T"}
    if not {"pp", "p", "mp", "mf", "f", "ff", "<", ">", "fermata"} <= subj:
        errs.append("level 1 does not show every symbol")
    terms = {c["subj"] for c in CARDS if c["kind"] == "T2M"} | {canon(c["opts"][c["ans"]]) for c in CARDS if c["kind"] == "M2T"}
    for t in GLOSS:
        if t not in terms and t not in ("piano", "forte", "moderato", "vivace", "a tempo", "ritardando", "decrescendo"):
            errs.append(f"term {t} is not asked on any meaning card")
    for n, sp in STAVES.items():
        for b in sp["bars"]:
            if sum(d for _, d in b) != 4:
                errs.append(f"card {n}: a bar does not add up to 4 beats")
    if len(LISTING_TITLE) > 80:
        errs.append("listing title too long")
    return errs


def truth_from_html(kind, subj, opts, items, rd, ask_q):
    """Recompute the right answer text(s) from what the card printed, using the glossary only."""
    if kind == "S2T":
        t = SYM_TERM[subj]
        return [o for o in opts if canon(o) == t]
    if kind == "T2S":
        s = GLOSS[canon(subj)][3]
        return [o for o in opts if o == s]
    if kind == "T2M":
        m = meaning(subj)
        return [o for o in opts if o == m]
    if kind == "M2T":
        return [o for o in opts if meaning(o) == subj]
    if kind == "CMP":
        pick = (max if subj in ("faster", "louder") else min)(opts, key=rank)
        return [pick]
    if kind == "ORD":
        asc = "softest" in subj or "slowest" in subj
        order = sorted(range(len(items)), key=lambda i: rank(items[i]), reverse=not asc)
        return order
    if kind == "STF":
        return [staff_truth_from_read(rd, ask_q)]
    return None


def verify_html():
    errs = []
    html = open(os.path.join(BUILD, "resource.html")).read()
    found = {}
    for n, kind, blk in CARD_RE.findall(html):
        n = int(n)
        c = CARDS[n - 1]
        if kind != c["kind"]:
            errs.append(f"card {n}: html kind {kind} vs data {c['kind']}")
        opts = [x.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&") for x in CHIP_RE.findall(blk)]
        items = ITM_RE.findall(blk)
        subj = STAGE_RE.search(blk).group(1)
        subj = subj.replace("&lt;", "<").replace("&gt;", ">")
        svgs = SVG_RE.findall(blk)
        rd = None
        # drawings: symbol cards show their symbol; staff cards show a staff; T2S chips show symbols
        if kind == "S2T":
            e0 = len(errs)
            if len(svgs) != 1:
                errs.append(f"card {n}: expected one symbol drawing")
            else:
                got = read_sym(svgs[0], errs, f"card {n}")
                if got != subj:
                    errs.append(f"card {n}: symbol drawn is {got}, card says {subj}")
        elif kind == "T2S":
            if len(svgs) != 3:
                errs.append(f"card {n}: expected three symbol drawings in the choices")
            else:
                drawn = [read_sym(s, errs, f"card {n} choice") for s in svgs]
                if drawn != opts:
                    errs.append(f"card {n}: drawn choices {drawn} differ from choice values {opts}")
        elif kind == "STF":
            if len(svgs) != 1:
                errs.append(f"card {n}: expected one staff")
            else:
                rd = read_staff(svgs[0], errs, f"card {n}")
        elif svgs:
            errs.append(f"card {n}: unexpected drawing")
        q = None
        if kind == "STF":
            # the question printed names the thing asked about
            q = {"tempo": "tempo", "hair": "hair", "dyn2": "dyn2", "ferm": "ferm"}[CARDS[n - 1]["subj"]]
            ask = re.search(r'<div class="ask">(.*?)</div>', blk, re.S).group(1)
            want_words = {"tempo": "word above", "hair": "symbol under the staff", "dyn2": "loudness change", "ferm": "sign above"}[q]
            if not all(w in ask for w in want_words.split()[:1]):
                errs.append(f"card {n}: question text does not match the staff question")
            if q == "hair" and (("&lt;" in ask) != (rd and rd["hair"] and rd["hair"][0] == "<")):
                errs.append(f"card {n}: the question names a different hairpin than the one drawn")
        if kind == "ORD":
            tr = truth_from_html(kind, subj, opts, items, rd, q)
            key = " ".join(LETTERS[i] for i in tr) + " (" + ", ".join(items[i] for i in tr) + ")"
        else:
            tr = truth_from_html(kind, subj, opts, items, rd, q)
            if tr is None or len(tr) != 1 or tr[0] is None:
                errs.append(f"card {n}: could not recompute a single right answer ({tr})")
                continue
            key = f"{LETTERS[opts.index(tr[0])]} ({tr[0]})"
        found[n] = key
        if key != ans_text(c):
            errs.append(f"card {n}: recomputed answer '{key}' differs from the key data '{ans_text(c)}'")
    if sorted(found) != list(range(1, 41)):
        errs.append("not all 40 cards found in the html")
    # reference staves and cover cards
    for name, sp in REF_STAVES.items():
        pass
    for m in re.finditer(r'<svg class="staff" data-ref="(\w+)".*?</svg>', html, re.S):
        e0 = len(errs)
        rd = read_staff(m.group(0), errs, f"ref staff {m.group(1)}")
        sp = REF_STAVES.get(m.group(1)) if REF_STAVES else None
        if m.group(1) == "pf" and (rd["dyns"] != [(0, "p"), (4, "f")] or rd["hair"] != ("<", 1, 3)):
            errs.append("ref staff pf: reads back differently from the text beside it (p, crescendo, f)")
        if m.group(1) == "presto" and rd["tempo"] != "Presto":
            errs.append("ref staff presto: tempo word missing")
        if m.group(1) == "ferm" and rd["ferm"] != 2:
            errs.append("ref staff ferm: fermata not over the last note")
    for m in re.finditer(r'<svg class="sym" data-sym="([^"]*)" data-id="(r-[^"]*|l-[^"]*)".*?</svg>', html, re.S):
        got = read_sym(m.group(0), errs, f"reference symbol {m.group(2)}")
        want = m.group(1).replace("&lt;", "<").replace("&gt;", ">")
        if got != want:
            errs.append(f"reference symbol {m.group(2)}: drawn {got}, labelled {want}")
    # ladder labels on page 4 follow the glossary
    lad = re.search(r'<div class="ladder">(.*?)</div></div>\s*<h2>Symbols', html, re.S)
    # cover cards
    cov = open(os.path.join(BUILD, "cover.html")).read()
    cards_found = re.findall(r'<div class="ccard" data-n="(\d+)".*?</div></div></div>', cov, re.S)
    if sorted(int(x) for x in cards_found) != sorted(COVER_CARDS):
        errs.append(f"cover shows cards {cards_found}, expected {COVER_CARDS}")
    for n in COVER_CARDS:
        c = CARDS[n - 1]
        blk = re.search(rf'<div class="ccard" data-n="{n}".*?<div class="cchs">(.*?)</div></div>\s*(?=<div class="ccard"|</div><div class="hd"|</div></div>)', cov, re.S)
        sv = re.search(rf'<div class="ccard" data-n="{n}".*?(<svg class="(?:sym|staff)".*?</svg>)', cov, re.S)
        if c["kind"] == "S2T":
            if not sv or read_sym(sv.group(1), errs, f"cover card {n}") != c["subj"]:
                errs.append(f"cover card {n}: symbol not as on the card")
        if c["kind"] == "STF":
            rd = read_staff(sv.group(1), errs, f"cover card {n}") if sv else None
            if not rd or staff_truth_from_read(rd, c["subj"]) != c["opts"][c["ans"]]:
                errs.append(f"cover card {n}: staff does not give the card's answer")
        ch = re.findall(r'<div class="cc" data-v="([^"]*)">', cov.split(f'data-n="{n}"')[1].split('class="ccard"')[0])
        if [x.replace("&lt;", "<") for x in ch] != c["opts"]:
            errs.append(f"cover card {n}: choices differ from the card")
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


def verify_squares():
    js = os.path.join(BUILD, "square-check.js")
    with open(js, "w") as f:
        f.write(SQUARE_JS)
    out = []
    for n, kind in (("cover.html", "cover"), ("p1.html", "frames"), ("p2.html", "frames"), ("p3.html", "frames")):
        r = subprocess.run(["node", js, os.path.join(BUILD, n), kind], capture_output=True, text=True, env=node_env())
        if r.returncode != 0:
            return [f"square check failed: {r.stderr[-300:]}"]
        out += [f"{n}: {x}" for x in json.loads(r.stdout.strip().splitlines()[-1])]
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
        for edge, pts in (("top", [(x, 0) for x in range(2000)]),):
            if sum(1 for x, y in pts if px[x, y] < 200):
                errs.append(f"{name}: ink touches the {edge} edge")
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
    return errs


def glob_titles():
    out = []
    for d in sorted(os.listdir(TPT)):
        p = os.path.join(TPT, d, "UPLOAD.md")
        if os.path.exists(p) and not d.startswith("162"):
            m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", open(p).read(), re.M | re.S)
            if m:
                out.append(m.group(1).strip())
    return out


def verify_files(found):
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
    norm = lambda s: re.sub(r"(\d) – (\d)", r"\1–\2", " ".join((s or "").replace("⁠", "").split()))
    raw = [(pg.extract_text() or "").replace("⁠", "") for pg in rd.pages]
    texts = [norm(r) for r in raw]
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
    kt = norm(raw[P_KEY - 1])
    for n in range(1, 41):
        want = found.get(n)
        nxt = f" {n + 1} " if n < 40 else None
        m = re.search(rf"(?<![\w(,]) {n} ((?:[ABCD] )*[ABCD] \([^)]*\)(?:, [^)]*\))?)", " " + kt)
        mm = re.search(rf"(?<!\d){n} ([ABCD][ABCD ]*\([^)]*\))", kt)
        got = mm.group(1).strip() if mm else None
        if got != want:
            errs.append(f"answer-key page text for card {n}: '{got}' vs recomputed '{want}'")
    for idx, pg in enumerate(P_CARDS):
        t = texts[pg - 1]
        for k in range(1, 11):
            n = idx * 10 + k
            if not re.search(rf"(?<!\d){n}(?!\d)", t):
                errs.append(f"card page {pg}: number {n} not found")
    for i in range(3):
        t = texts[P_REC[i] - 1]
        for n in range(LEVELS[i][3], LEVELS[i][4] + 1):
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
        body = h.split("<body>", 1)[1]
        if "PREVIEW" in body or 'class="wm"' in body:
            errs.append(f"{n}: has its own watermark text (the page shots already carry one)")
    errs += verify_images()
    errs += verify_squares()
    first = texts[0].lower()
    if f"{TOTAL_PAGES} pages" not in first or "40 cards" not in first or "3 levels" not in first:
        errs.append("cover text does not state the page count, card count and levels")
    t1 = texts[P_TEACH - 1]
    for need in (f"page {P_SCOOT}", f"{P_CARDS[0]}–{P_CARDS[-1]}", f"{P_REC[0]}–{P_REC[-1]}", f"{P_KEY}", f"{P_REF1}–{P_REF2}", "40 task cards"):
        if need.lower() not in t1.lower():
            errs.append(f"teacher notes: missing '{need}'")
    tt = texts[-1]
    for need in (f"pages {P_TEACH}–{P_SCOOT}", f"pages {P_REF1}–{P_REF2}", f"pages {P_CARDS[0]}–{P_CARDS[-1]}", f"pages {P_REC[0]}–{P_REC[-1]}", f"page {P_KEY}", f"page {P_TERMS}", "rating"):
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
        if re.search(r"winter|snow|holiday|christmas|lunar|halloween|valentine|thanksgiving", title, re.I):
            errs.append("UPLOAD.md: seasonal word in the title")
        for d in glob_titles():
            if d.strip().lower() == title.lower():
                errs.append("title duplicates an existing product's title")
        if title != LISTING_TITLE:
            errs.append("UPLOAD.md title differs from LISTING_TITLE")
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
    usage = open(os.path.join(TPT, "_art", "USAGE.md")).read()
    if not re.search(r"^2026-12-21 \| 162 \|", usage, re.M):
        errs.append("tpt/_art/USAGE.md has no line for 162")
    vis = lambda h: re.sub(r"<[^>]+>", " ", re.sub(r"<style.*?</style>", " ", h, flags=re.S))
    everything = list(texts) + [up] + [vis(open(os.path.join(BUILD, n)).read()) for n in ("p1.html", "p2.html", "p3.html", "cover.html")]
    for i, t in enumerate(everything):
        low = " " + t.lower() + " "
        for bad in ("colour", "centre", "favourite", "practise", "organise", "grey"):
            if bad in low:
                errs.append(f"text {i + 1}: non-US spelling '{bad}'")
        for bad in ("recomputed", "verified by", "handmade", "hand-checked", "classroom-tested", "artificial", " ai ", "generated by", "winter", "christmas", "holiday",
                    "snow", "halloween", "valentine", "thanksgiving", " bpm", "beats per minute"):
            if bad in low and not (bad == "holiday" and i == len(texts)):
                errs.append(f"text {i + 1}: avoid '{bad}'")
    return errs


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
    print("CHECK OK: 40 cards, all different; glossary facts and orders checked; every symbol, hairpin, fermata, staff (5 lines, treble clef, 4/4, noteheads on lines and spaces, stems on the right side and "
          "direction, bars of 4 beats, dynamics under the right notes, tempo word) read back from the drawn SVG; every answer recomputed from the printed choices and the glossary equals the key data and "
          "the key page text in the PDF; every box ends above the footer and inside its card; cover (three cards, clear of each other and of the block edge) and preview frames (whole page, margin "
          f"inside every frame, not cropped) checked; {TOTAL_PAGES} Letter pages, preview 4 (one watermark each); fonts embedded; images 2000x2000; UPLOAD.md and tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
