#!/usr/bin/env python3
"""Time Signature Task Cards (TpT 154): build the resource and verify it.

    python3 gen.py            build everything (PDFs, PNGs, UPLOAD.md, tpt.json, art/hero.png) into this folder
    python3 gen.py --check    verify rhythms, keys, card uniqueness, layout, fonts, files

Grades 4-8. 40 task cards, 10 per page with cut lines, in three levels:

    Level 1  COUNT   cards 1-10   count the beats in a bar (no time signature shown, 5 cards) or say which beat a marked note begins on
                                  (time signature shown, 5 cards)
    Level 2  BAR LINE cards 11-30 the time signature is shown and the barlines are missing: cards 11-20 need one bar line, cards 21-30 need two;
                                  the answer is the number of the note (or rest, or beamed pair) each bar line comes after
    Level 3  PICK    cards 31-40  two complete bars with no time signature; pick 2/4, 3/4 or 4/4 from three choices

Plus teacher notes, scoot and station directions, two student reference pages (what the top and bottom number mean, counting syllables,
note and rest values), three record sheets, an answer key and terms.

Accuracy: every rhythm is drawn to SVG with Bravura. --check parses the drawn SVG of every card back (staff line, clef, time signature digits,
noteheads, stems, dots, beams, rests, bar lines, note numbers, markers) and turns it into durations with exact fractions. Every bar must add
up to the time signature; an "add the bar line" card must have exactly one placement for each bar line (no note may cross it); the printed
answer, the record-sheet rows and the answer-key text in the PDF must all equal what the picture says. Hero art is drawn in code
(a fan of the product's own task cards).
"""
import importlib.util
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
ART = os.path.join(HERE, "art")
HERO_PNG = os.path.join(ART, "hero.png")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "time-signature-task-cards"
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
ACCENT = "#8E5A2B"          # this product's single accent (copper brown)
TINT = "#F1E4D6"
ACCENT_LIGHT = "#E3B98C"    # light copper on black bands
TITLE = "Time Signature Task Cards"
LISTING_TITLE = "Time Signature Task Cards | 40 Cards, Count Beats, Add Bar Lines | Music Gr 4-8"
PRICE = "4.50"
TAGS = ["Task Cards", "Games", "Activities", "Printables", "Worksheets", "Flash Cards"]
SUBJECTS = ["Music"]
GRADES = ["4th-grade", "5th-grade", "6th-grade", "7th-grade"]

# ---------------------------------------------------------------- pages
P_COVER, P_TEACH, P_SCOOT, P_REF1, P_REF2 = 1, 2, 3, 4, 5
P_CARDS = [6, 7, 8, 9]                 # ten cards per page
P_REC = [10, 11, 12]
P_KEY, P_TERMS = 13, 14
TOTAL_PAGES = P_TERMS
PAGE_KEYS = {
    P_COVER: "TASK CARDS", P_TEACH: "Teacher Notes", P_SCOOT: "How to play scoot", P_REF1: "Student Reference", P_REF2: "Student Reference",
    P_CARDS[0]: "Cards 1–10", P_CARDS[1]: "Cards 11–20", P_CARDS[2]: "Cards 21–30", P_CARDS[3]: "Cards 31–40",
    P_REC[0]: "Record Sheet 1", P_REC[1]: "Record Sheet 2", P_REC[2]: "Record Sheet 3", P_KEY: "Answer Key", P_TERMS: "Terms of Use",
}
PREVIEW_PICKS = [P_SCOOT, P_CARDS[0], P_CARDS[2], P_KEY]
LEVELS = [("COUNT", "Level 1", "Count the beats", 1, 10), ("BAR LINE", "Level 2", "Add the bar line", 11, 30), ("PICK", "Level 3", "Pick the time signature", 31, 40)]
LEVEL_OF = lambda n: 1 if n <= 10 else 2 if n <= 30 else 3

# ---------------------------------------------------------------- the rhythm model
# A bar is a list of units. One unit = one numbered group on the card: a note, a rest or a beamed pair of eighth notes.
#   Q quarter note (1)   R quarter rest (1)   H half note (2)   D dotted half note (3)   W whole note (4)   P two beamed eighth notes (1)
UNIT = {"Q": F(1), "R": F(1), "H": F(2), "D": F(3), "W": F(4), "P": F(1)}
HALF_AT = {2: {F(0)}, 3: {F(0), F(1)}, 4: {F(0), F(2)}}      # where a half note may start in a bar of 2, 3 or 4 beats
UNIT_NAME = {"Q": "quarter note", "R": "quarter rest", "H": "half note", "D": "dotted half note", "W": "whole note", "P": "two eighth notes"}
# events: kind, duration. One unit makes one or two events.
UNIT_EVENTS = {"Q": [("q", F(1))], "R": [("r", F(1))], "H": [("h", F(2))], "D": [("hd", F(3))], "W": [("w", F(4))], "P": [("e", F(1, 2)), ("e", F(1, 2))]}


def bar_ok(seq, T):
    t, rests = F(0), 0
    for u in seq:
        if u == "H" and t not in HALF_AT[T]:
            return False
        if u == "D" and (t != 0 or T not in (3, 4)):
            return False
        if u == "W" and T != 4:
            return False
        if u == "R":
            rests += 1
        t += UNIT[u]
    return t == T and rests <= 1 and seq != ["R"]


def all_bars(T):
    out = []

    def rec(acc, t):
        if t == T:
            if bar_ok(acc, T):
                out.append(tuple(acc))
            return
        for u in "QRHDWP":
            if t + UNIT[u] <= T:
                rec(acc + [u], t + UNIT[u])
    rec([], F(0))
    return out


BARS = {T: all_bars(T) for T in (2, 3, 4)}
LETTERS = "ABC"


def starts(bar):
    """(unit, start time inside the bar) for each unit of one bar."""
    t, out = F(0), []
    for u in bar:
        out.append((u, t))
        t += UNIT[u]
    return out


def build_cards(seed):
    rnd = random.Random(seed)
    cards, seen = [], set()

    def add(c):
        key = (c["type"], c["ts"], tuple(map(tuple, c["bars"])), c.get("mark"))
        if key in seen:
            return False
        seen.add(key)
        cards.append(c)
        return True

    def pick(T, avoid=()):
        opts = [b for b in BARS[T] if b not in avoid]
        spec = [b for b in opts if "D" in b or "W" in b]
        if spec and rnd.random() < 0.3:
            return rnd.choice(spec)
        return rnd.choice(opts)

    # Level 1: five "count the beats" cards (no time signature) and five "which beat" cards (time signature shown)
    for T in (2, 3, 4, 4, 3):
        while not add({"type": "A", "ts": None, "bars": [list(pick(T))]}):
            pass
    for T in (2, 3, 4, 4, 3):
        while True:
            b = pick(T)
            elig = [i for i, (u, t) in enumerate(starts(b)) if u in "QHDW"]
            marks = [i for i in elig if starts(b)[i][1] > 0]
            if not marks:
                continue
            if add({"type": "B", "ts": T, "bars": [list(b)], "mark": rnd.choice(marks)}):
                break
    # Level 2: add the bar line(s). Cards 11-20 need one bar line (2 bars), cards 21-30 need two (3 bars).
    for T in (2, 2, 2, 3, 3, 3, 4, 4, 4, 4):
        while True:
            b1 = pick(T)
            b2 = pick(T, avoid=(b1,))
            if add({"type": "C", "ts": T, "bars": [list(b1), list(b2)]}):
                break
    for T in (2, 2, 2, 2, 2, 2, 3, 3, 3, 3):
        while True:
            b1 = pick(T)
            b2 = pick(T, avoid=(b1,))
            b3 = pick(T, avoid=(b1, b2))
            if T == 3 and (b1 + b2 + b3).count("P") > 2:
                continue
            if add({"type": "C", "ts": T, "bars": [list(b1), list(b2), list(b3)]}):
                break
    # Level 3: pick the time signature (two bars, no time signature drawn)
    orders = [(2, 3, 4), (3, 4, 2), (4, 2, 3), (2, 4, 3), (3, 2, 4), (4, 3, 2)]
    tops = [2, 2, 2, 3, 3, 3, 4, 4, 4, 4]
    for T in tops:
        while True:
            b1 = pick(T)
            b2 = pick(T, avoid=(b1,))
            ch = list(rnd.choice(orders))
            if add({"type": "D", "ts": None, "T": T, "bars": [list(b1), list(b2)], "choices": ch}):
                break
    for n, c in enumerate(cards, 1):
        c["n"] = n
        c["level"] = LEVEL_OF(n)
    return cards


def unit_list(c):
    return [u for b in c["bars"] for u in b]


def total_beats(c):
    return sum(UNIT[u] for u in unit_list(c))


def answer(c):
    t = c["type"]
    if t == "A":
        n = int(total_beats(c))
        return f"{n} beats"
    if t == "B":
        i = c["mark"]
        return f"beat {int(starts(c['bars'][0])[i][1]) + 1}"
    if t == "C":
        T = c["ts"]
        cuts, acc = [], F(0)
        for j, u in enumerate(unit_list(c), 1):
            acc += UNIT[u]
            if acc % T == 0 and acc < total_beats(c):
                cuts.append(j)
        return "after " + " and ".join(map(str, cuts))
    if t == "D":
        L = LETTERS[c["choices"].index(c["T"])]
        return f"{L} ({c['T']}/4)"


def make_cards():
    for seed in range(154000, 154400):
        cards = build_cards(seed)
        ans = [answer(c) for c in cards]
        a_tot = [int(total_beats(c)) for c in cards if c["type"] == "A"]
        b_ans = [answer(c) for c in cards if c["type"] == "B"]
        d_let = [answer(c)[0] for c in cards if c["type"] == "D"]
        allu = {u for c in cards for u in unit_list(c)}
        l1u = {u for c in cards if c["level"] == 1 for u in unit_list(c)}
        by_level = lambda lv, ch: sum(1 for c in cards if c["level"] == lv and any(x in unit_list(c) for x in ch))
        if (allu == set("QRHDWP") and len(set(b_ans)) >= 3 and all(3 <= d_let.count(L) <= 4 for L in LETTERS) and len({c["n"] for c in cards}) == 40
                and by_level(1, "P") >= 3 and by_level(1, "R") >= 2 and by_level(1, "H") >= 2 and by_level(2, "R") >= 6 and by_level(2, "P") >= 8
                and by_level(2, "H") >= 6 and by_level(3, "P") >= 4 and by_level(3, "R") >= 3 and by_level(3, "H") >= 3
                and ("D" in l1u or "W" in l1u) and sum(1 for c in cards if "D" in unit_list(c)) >= 3 and sum(1 for c in cards if "W" in unit_list(c)) >= 2):
            return cards
    raise AssertionError("no seed found")


CARDS = make_cards()

# ---------------------------------------------------------------- drawing
G_HEAD, G_HALF, G_WHOLE, G_REST, G_DOT, G_NEUTRAL, G_TS0 = 0xE0A4, 0xE0A3, 0xE0A2, 0xE4E5, 0xE1E7, 0xE069, 0xE080
HEAD_W = {G_HEAD: 1.18, G_HALF: 1.18, G_WHOLE: 1.688}
REST_W, CLEF_W = 1.08, 1.528
TS_W = {2: 1.784, 3: 1.684, 4: 1.88}
STEM_X, STEM_LEN = 0.168, 3.5
S_CARD = 6.2
BEAM_H = 0.5


def fx(v):
    return f"{v:.2f}"


def gl(cp, x, y, size, cls="", fill="#000"):
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{fx(x)}" y="{fx(y)}" font-family="Bravura" font-size="{fx(size)}" fill="{fill}">&#x{cp:X};</text>'


def expand(bars):
    """bars (lists of units) -> events with absolute start time, unit index and bar index."""
    ev, t, ui = [], F(0), 0
    for bi, bar in enumerate(bars):
        for u in bar:
            for kind, d in UNIT_EVENTS[u]:
                ev.append({"kind": kind, "dur": d, "t": t, "unit": ui, "bar": bi, "code": u})
                t += d
            ui += 1
    return ev, t


def geom(w, S, ts, T, nb, barred, kind):
    """Layout numbers shared by the drawing and by the reader."""
    x = 3.0
    xclef = None if kind == "sym" else x
    if kind != "sym":
        x += CLEF_W * S + 0.6 * S
    xts = None
    if ts:
        xts = x
        x += TS_W[ts] * S + 0.6 * S
    if kind == "sym":
        x = 8.0
    right = 0.81 * S + 3.0
    avail = w - x - right
    total = T * nb
    u = avail / (nb * (T + 0.5)) if barred else avail / (total + 0.5)
    return {"xclef": xclef, "xts": xts, "xs": x, "u": u, "lead": 0.5 * u, "T": T, "nb": nb, "barred": barred, "S": S, "w": w}


def pos_x(g, t):
    t = F(t)
    if g["barred"]:
        k = int(t // g["T"])
        return g["xs"] + k * (g["lead"] + float(g["T"]) * g["u"]) + g["lead"] + float(t - k * g["T"]) * g["u"]
    return g["xs"] + g["lead"] + float(t) * g["u"]


def bar_x(g, k):
    """x of the bar line that ends bar k (0-based)."""
    if g["barred"]:
        return g["xs"] + (k + 1) * (g["lead"] + float(g["T"]) * g["u"])
    return g["xs"] + g["lead"] + (k + 1) * float(g["T"]) * g["u"]


def rhythm_svg(bars, kind, uid, ts=None, w=248.0, S=S_CARD, numbers=False, mark=None, barred=True, counts=False, final=True):
    """One rhythm on a one-line staff. kind: card (clef, optional time signature, final bar line), ex (the same with counts), sym (one symbol, no clef or bars).
    bars: list of bars (lists of unit codes). barred: draw the bar lines between bars (False: continuous, for 'add the bar line' cards).
    mark: global unit index of the marked note (a triangle under it)."""
    ev, total = expand(bars)
    nb = len(bars)
    T = sum(UNIT[u] for u in bars[0])
    for b in bars:
        assert sum(UNIT[u] for u in b) == T, (bars, "bars differ in length")
    if ts:
        assert T == ts, (bars, ts)
    g = geom(w, S, ts, int(T), nb, barred if nb > 1 else True, kind)
    y0 = 4.9 * S
    H = y0 + (4.4 * S if (counts or numbers) else 2.5 * S)
    sw = 0.13 * S
    if kind == "sym":
        w = 40.0
        g = geom(w, S, None, int(T), 1, True, "sym")
        g["xs"], g["lead"], g["u"] = 10.0, 0.0, 18.0
    o = [f'<svg class="ns" data-kind="{kind}" data-id="{uid}" data-s="{fx(S)}" data-y0="{fx(y0)}" data-xs="{fx(g["xs"])}" data-u="{fx(g["u"])}" '
         f'data-lead="{fx(g["lead"])}" data-barred="{int(g["barred"])}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {H:.2f}" width="{w:.2f}pt" height="{H:.2f}pt" '
         f'style="display:block;overflow:visible">']
    o.append(f'<line class="sl" x1="2" y1="{fx(y0)}" x2="{fx(w - 2)}" y2="{fx(y0)}" stroke="#000" stroke-width="{fx(sw)}"/>')
    if kind != "sym":
        o.append(gl(G_NEUTRAL, g["xclef"], y0, 4 * S, "clef"))
    if ts:
        o.append(gl(G_TS0 + ts, g["xts"], y0 - 1.25 * S, 4 * S, "tsd"))
        o.append(gl(G_TS0 + 4, g["xts"], y0 + 1.25 * S, 4 * S, "tsd"))
    if kind != "sym":
        if g["barred"]:
            for k in range(nb - 1):
                bx = bar_x(g, k)
                o.append(f'<line class="bar" x1="{fx(bx)}" y1="{fx(y0 - 2 * S)}" x2="{fx(bx)}" y2="{fx(y0 + 2 * S)}" stroke="#000" stroke-width="{fx(0.14 * S)}"/>')
        if final:
            bx = bar_x(g, nb - 1)
            o.append(f'<line class="barf" x1="{fx(bx)}" y1="{fx(y0 - 2 * S)}" x2="{fx(bx)}" y2="{fx(y0 + 2 * S)}" stroke="#000" stroke-width="{fx(0.14 * S)}"/>')
            o.append(f'<rect class="fin" x="{fx(bx + 0.45 * S)}" y="{fx(y0 - 2 * S)}" width="{fx(0.36 * S)}" height="{fx(4 * S)}" fill="#000"/>')
    tip = y0 - STEM_X * S - STEM_LEN * S
    stem_x, centers = {}, {}
    for i, e in enumerate(ev):
        xc = pos_x(g, e["t"])
        e["x"] = xc
        k = e["kind"]
        if k == "r":
            o.append(f'<g class="ev">{gl(G_REST, xc - REST_W * S / 2, y0, 4 * S, "rest")}</g>')
            continue
        cp = {"q": G_HEAD, "e": G_HEAD, "h": G_HALF, "hd": G_HALF, "w": G_WHOLE}[k]
        hw = HEAD_W[cp] * S
        left = xc - hw / 2
        parts = [gl(cp, left, y0, 4 * S, "head")]
        if k != "w":
            sx = left + hw - sw / 2
            stem_x[i] = sx
            parts.append(f'<line class="stem" x1="{fx(sx)}" y1="{fx(y0 - STEM_X * S)}" x2="{fx(sx)}" y2="{fx(tip)}" stroke="#000" stroke-width="{fx(sw)}"/>')
        if k == "hd":
            parts.append(gl(G_DOT, left + hw + 0.45 * S, y0 - 0.5 * S, 4 * S, "dot"))
        o.append(f'<g class="ev">{"".join(parts)}</g>')
    idx = 0
    unit_c = []
    for ui in range(sum(len(b) for b in bars)):
        evs = [i for i, e in enumerate(ev) if e["unit"] == ui]
        unit_c.append(sum(ev[i]["x"] for i in evs) / len(evs))
        if len(evs) == 2:
            x1, x2 = stem_x[evs[0]] - sw / 2, stem_x[evs[1]] + sw / 2
            o.append(f'<rect class="beam" x="{fx(x1)}" y="{fx(tip)}" width="{fx(x2 - x1)}" height="{fx(BEAM_H * S)}" fill="#000"/>')
    if numbers:
        for ui, cx in enumerate(unit_c):
            o.append(f'<text class="num" x="{fx(cx)}" y="{fx(y0 + 3.5 * S)}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{fx(1.7 * S)}" fill="{ACCENT}">{ui + 1}</text>')
    if mark is not None:
        cx = unit_c[mark]
        o.append(f'<polygon class="mark" points="{fx(cx)},{fx(y0 + 1.0 * S)} {fx(cx + 0.7 * S)},{fx(y0 + 2.2 * S)} {fx(cx - 0.7 * S)},{fx(y0 + 2.2 * S)}" fill="{ACCENT}"/>')
    if counts:
        starts_t = {e["t"] for e in ev}
        for bi in range(nb):
            for b in range(int(T)):
                t = F(bi * int(T) + b)
                held = t not in starts_t
                o.append(f'<text class="cnt" x="{fx(pos_x(g, t))}" y="{fx(y0 + 3.7 * S)}" text-anchor="middle" font-family="Oswald" font-weight="700" '
                         f'font-size="{fx(1.9 * S)}" fill="{"#999" if held else "#000"}">{b + 1}</text>')
        for e in ev:
            if e["kind"] == "e" and (e["t"] % 1) == F(1, 2):
                o.append(f'<text class="cnt" x="{fx(e["x"])}" y="{fx(y0 + 3.7 * S)}" text-anchor="middle" font-family="Oswald" font-weight="700" '
                         f'font-size="{fx(1.9 * S)}" fill="#000">&amp;</text>')
    o.append("</svg>")
    return "".join(o)


def svg_w(c):
    return 248.0


def card_svg(c):
    n = c["n"]
    t = c["type"]
    if t == "A":
        return rhythm_svg(c["bars"], "card", f"c{n}")
    if t == "B":
        return rhythm_svg(c["bars"], "card", f"c{n}", ts=c["ts"], mark=c["mark"])
    if t == "C":
        return rhythm_svg(c["bars"], "card", f"c{n}", ts=c["ts"], numbers=True, barred=False)
    return rhythm_svg(c["bars"], "card", f"c{n}")


# ---------------------------------------------------------------- reading a drawn rhythm back (used by --check)
_GLYPH = {}


def glyph_box(cp):
    if not _GLYPH:
        from fontTools.ttLib import TTFont
        from fontTools.pens.boundsPen import BoundsPen
        font = TTFont(os.path.join(FONTS, "bravura.woff2"))
        gs, cm, upm = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm
        for c in (G_HEAD, G_HALF, G_WHOLE, G_REST, G_DOT, G_NEUTRAL, G_TS0 + 2, G_TS0 + 3, G_TS0 + 4):
            bp = BoundsPen(gs)
            gs[cm[c]].draw(bp)
            _GLYPH[c] = tuple(v / upm * 4 for v in bp.bounds)
    return _GLYPH[cp]


def f_(el, k, d=0.0):
    return float(el.get(k, d))


def cp_of(el):
    return ord((el.text or "?")[0])


def check_extent(root, label, errs):
    """Every drawn shape and glyph sits inside the viewBox with padding at least its stroke width (and at least 1 unit)."""
    vb = [float(x) for x in root.get("viewBox").split()]
    W, H = vb[2], vb[3]
    for el in root.iter():
        tag = el.tag.replace(NS, "")
        sw = f_(el, "stroke-width") if el.get("stroke") not in (None, "none") else 0.0
        xs, ys = [], []
        if tag == "line":
            if el.get("class") == "sl":
                continue
            xs, ys = [f_(el, "x1"), f_(el, "x2")], [f_(el, "y1"), f_(el, "y2")]
        elif tag == "rect":
            xs, ys = [f_(el, "x"), f_(el, "x") + f_(el, "width")], [f_(el, "y"), f_(el, "y") + f_(el, "height")]
        elif tag == "polygon":
            nums = [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", el.get("points", ""))]
            xs, ys = nums[0::2], nums[1::2]
        elif tag == "text":
            if el.get("font-family") == "Bravura":
                S = f_(el, "font-size") / 4
                x0, y0b, x1, y1b = glyph_box(cp_of(el))
                xs = [f_(el, "x") + x0 * S, f_(el, "x") + x1 * S]
                ys = [f_(el, "y") - y1b * S, f_(el, "y") - y0b * S]
            else:
                fs = f_(el, "font-size")
                wd = len((el.text or "").strip()) * 0.6 * fs
                cx = f_(el, "x")
                xs = [cx - wd / 2, cx + wd / 2]
                ys = [f_(el, "y") - 0.75 * fs, f_(el, "y") + 0.25 * fs]
        else:
            continue
        pad = max(sw, 1.0)
        if min(xs) - sw / 2 < pad - 1e-6 or min(ys) - sw / 2 < pad - 1e-6 or max(xs) + sw / 2 > W - pad + 1e-6 or max(ys) + sw / 2 > H - pad + 1e-6:
            errs.append(f"{label}: a {tag} is closer to the viewBox edge than max(stroke, 1)")


def read_rhythm(svgtxt, errs):
    """Re-read one drawn rhythm from its geometry only. Returns a dict (events with exact durations and start times, units, bars, time signature)."""
    root = ET.fromstring(svgtxt)
    kind = root.get("data-kind")
    label = f'{kind} {root.get("data-id")}'
    S, y0, xs, u, lead = (f_(root, k) for k in ("data-s", "data-y0", "data-xs", "data-u", "data-lead"))
    sw = 0.13 * S
    sls = [el for el in root.iter(NS + "line") if el.get("class") == "sl"]
    if len(sls) != 1 or abs(f_(sls[0], "y1") - y0) > 0.02 or abs(f_(sls[0], "y2") - y0) > 0.02 or f_(sls[0], "stroke-width") < 0.08 * S:
        errs.append(f"{label}: expected exactly one horizontal staff line")
        return None
    clefs = [t for t in root.iter(NS + "text") if t.get("class") == "clef"]
    tsd = sorted((f_(t, "y"), cp_of(t) - G_TS0) for t in root.iter(NS + "text") if t.get("class") == "tsd")
    bars = sorted(f_(l, "x1") for l in root.iter(NS + "line") if l.get("class") == "bar")
    finl = [l for l in root.iter(NS + "line") if l.get("class") == "barf"]
    fins = [r for r in root.iter(NS + "rect") if r.get("class") == "fin"]
    ts = None
    if kind in ("card", "ex"):
        if len(clefs) != 1 or cp_of(clefs[0]) != G_NEUTRAL or abs(f_(clefs[0], "y") - y0) > 0.02:
            errs.append(f"{label}: neutral clef missing or off the line")
        if len(finl) != 1 or len(fins) != 1:
            errs.append(f"{label}: expected a thin and a thick final bar line")
    elif clefs or tsd or bars or finl or fins:
        errs.append(f"{label}: symbol example should have no clef, time signature or bar line")
    if tsd:
        if len(tsd) != 2 or tsd[1][1] != 4 or tsd[0][1] not in (2, 3, 4) or abs(tsd[0][0] - (y0 - 1.25 * S)) > 0.02 or abs(tsd[1][0] - (y0 + 1.25 * S)) > 0.02:
            errs.append(f"{label}: time signature digits are not drawn as 2, 3 or 4 over 4 around the line")
        else:
            ts = tsd[0][1]
    beams = [(f_(r, "x"), f_(r, "x") + f_(r, "width"), f_(r, "y"), f_(r, "height")) for r in root.iter(NS + "rect") if r.get("class") == "beam"]
    evs = []
    tip_expect = y0 - STEM_X * S - STEM_LEN * S
    for gr in root.iter(NS + "g"):
        if gr.get("class") != "ev":
            continue
        head = next((t for t in gr.iter(NS + "text") if t.get("class") == "head"), None)
        rest = next((t for t in gr.iter(NS + "text") if t.get("class") == "rest"), None)
        dots = [t for t in gr.iter(NS + "text") if t.get("class") == "dot"]
        stems = [l for l in gr.iter(NS + "line") if l.get("class") == "stem"]
        if rest is not None:
            if head is not None or stems or dots or cp_of(rest) != G_REST or abs(f_(rest, "y") - y0) > 0.02:
                errs.append(f"{label}: a rest is not a quarter rest on the line")
            evs.append({"kind": "rest", "x": f_(rest, "x") + REST_W * S / 2, "dur": F(1)})
            continue
        if head is None:
            errs.append(f"{label}: an event without a head")
            continue
        cp = cp_of(head)
        if cp not in HEAD_W or abs(f_(head, "y") - y0) > 0.02:
            errs.append(f"{label}: notehead glyph or position wrong")
            continue
        hw = HEAD_W[cp] * S
        left = f_(head, "x")
        e = {"kind": "note", "x": left + hw / 2, "cp": cp, "sx": None, "swd": sw, "dot": len(dots)}
        if cp == G_WHOLE:
            if stems or dots:
                errs.append(f"{label}: a whole note has a stem or a dot")
            e["dur"] = F(4)
        else:
            if len(stems) != 1:
                errs.append(f"{label}: a note without exactly one stem")
                continue
            sm = stems[0]
            sx, y1, y2 = f_(sm, "x1"), f_(sm, "y1"), f_(sm, "y2")
            if abs(sx - (left + hw - sw / 2)) > 0.03 * S or abs(y1 - (y0 - STEM_X * S)) > 0.03 * S or abs(y2 - tip_expect) > 0.03 * S:
                errs.append(f"{label}: stem is not on the right edge of its head going up to full length")
            e["sx"], e["tip"] = sx, y2
            if len(dots) > 1:
                errs.append(f"{label}: more than one dot")
            if dots:
                d = dots[0]
                if cp != G_HALF:
                    errs.append(f"{label}: a dot on a note that is not a half note")
                if not (left + hw < f_(d, "x") < left + hw + 1.0 * S) or abs(f_(d, "y") - (y0 - 0.5 * S)) > 0.02:
                    errs.append(f"{label}: dot is not just right of the head in the space above the line")
        evs.append(e)
    evs.sort(key=lambda e: e["x"])
    # beams: each joins exactly two eighth-note stems, from the left edge of the first to the right edge of the second
    beamed = set()
    for bx1, bx2, by, bh in beams:
        cov = [i for i, e in enumerate(evs) if e["kind"] == "note" and e["sx"] is not None and bx1 - 0.02 <= e["sx"] - e["swd"] / 2 and e["sx"] + e["swd"] / 2 <= bx2 + 0.02]
        if len(cov) != 2 or cov[1] != cov[0] + 1:
            errs.append(f"{label}: a beam must join exactly two neighbouring stems")
            continue
        if abs(by - tip_expect) > 0.03 * S or abs(bh - BEAM_H * S) > 0.03 * S:
            errs.append(f"{label}: beam at an unexpected height")
        if abs(bx1 - (evs[cov[0]]["sx"] - sw / 2)) > 0.03 or abs(bx2 - (evs[cov[1]]["sx"] + sw / 2)) > 0.03:
            errs.append(f"{label}: beam does not end exactly at its outer stems")
        if any(i in beamed for i in cov):
            errs.append(f"{label}: a stem has two beams")
        beamed.update(cov)
    for i, e in enumerate(evs):
        if e["kind"] != "note":
            continue
        if e["cp"] == G_HEAD:
            e["dur"] = F(1, 2) if i in beamed else F(1)
        elif e["cp"] == G_HALF:
            e["dur"] = F(3) if e["dot"] else F(2)
            if i in beamed:
                errs.append(f"{label}: half note with a beam")
    # units: a rest, a note, or two beamed eighths
    units, i = [], 0
    while i < len(evs):
        if i in beamed:
            units.append([i, i + 1])
            i += 2
        else:
            units.append([i])
            i += 1
    t = F(0)
    for e in evs:
        e["t"] = t
        t += e["dur"]
    total = t
    for un in units:
        if len(un) == 2 and (evs[un[0]]["dur"] != F(1, 2) or evs[un[1]]["dur"] != F(1, 2) or evs[un[0]]["t"].denominator != 1):
            errs.append(f"{label}: beamed eighth notes are not a pair on one beat")
    res = {"events": evs, "units": units, "ts": ts, "total": total, "kind": kind, "root": root, "S": S, "y0": y0}
    if kind == "sym":
        if len(evs) < 1 or len(evs) > 2:
            errs.append(f"{label}: symbol example holds {len(evs)} events")
        check_extent(root, label, errs)
        return res
    # bars: the bar lines drawn, or the bar lines the time signature implies
    nbar_lines = len(bars)
    T = F(ts) if ts else (total / (nbar_lines + 1))
    if T <= 0 or (total % T) != 0:
        errs.append(f"{label}: the music ({total} beats) does not fill a whole number of bars of {T}")
        return res
    nb = int(total // T)
    barred = nbar_lines > 0 or nb == 1
    if nbar_lines and nbar_lines != nb - 1:
        errs.append(f"{label}: {nbar_lines} inner bar lines for {nb} bars")
        return res
    res.update({"T": T, "nb": nb, "barred": barred})
    g = {"xs": xs, "u": u, "lead": lead, "T": int(T), "barred": barred}
    for e in evs:
        if abs(e["x"] - pos_x(g, e["t"])) > 0.3:
            errs.append(f"{label}: an event is not where its time position puts it")
            break
    if barred:
        for k, bx in enumerate(bars):
            if abs(bx - bar_x(g, k)) > 0.3:
                errs.append(f"{label}: bar line {k + 1} is not at the end of its bar")
        if nb > 1:
            # every inner bar line must fall exactly between two units
            for k in range(1, nb):
                if not any(evs[un[0]]["t"] == k * T for un in units):
                    errs.append(f"{label}: a note crosses bar line {k}")
    if finl and abs(f_(finl[0], "x1") - bar_x(g, nb - 1)) > 0.3:
        errs.append(f"{label}: final bar line is not at the end of the last bar")
    if len(evs) > 1 and min(b["x"] - a["x"] for a, b in zip(evs, evs[1:])) < HEAD_W[G_HEAD] * S + 1.0:
        errs.append(f"{label}: neighbouring noteheads crowd or overlap")
    # unit rules (the same rules the generator follows)
    for un in units:
        e0 = evs[un[0]]
        tin = e0["t"] % T
        if e0["kind"] == "note" and e0["cp"] == G_HALF and not e0["dot"] and int(T) in HALF_AT and tin not in HALF_AT[int(T)]:
            errs.append(f"{label}: half note starts on an off-beat of the bar")
    # unit centres, numbers, marker
    cent = [sum(evs[i]["x"] for i in un) / len(un) for un in units]
    res["centres"] = cent
    nums = sorted((f_(t, "x"), (t.text or "").strip()) for t in root.iter(NS + "text") if t.get("class") == "num")
    res["numbers"] = nums
    if nums:
        if [n for _, n in nums] != [str(k + 1) for k in range(len(units))] or any(abs(x - c) > 0.3 for (x, _), c in zip(nums, cent)):
            errs.append(f"{label}: unit numbers are not 1..n under the units")
    mk = [p for p in root.iter(NS + "polygon") if p.get("class") == "mark"]
    res["mark"] = None
    if mk:
        pts = [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", mk[0].get("points"))]
        mx = pts[0]
        near = [k for k, c in enumerate(cent) if abs(c - mx) < 0.3]
        if len(mk) != 1 or len(near) != 1:
            errs.append(f"{label}: the marker is not under exactly one unit")
        else:
            un = units[near[0]]
            if len(un) != 1 or evs[un[0]]["kind"] != "note" or evs[un[0]]["t"].denominator != 1:
                errs.append(f"{label}: the marked unit is not a note that starts on a beat")
            res["mark"] = near[0]
    # counts under the example staves
    if kind == "ex":
        cnt = sorted((f_(t, "x"), (t.text or "").strip(), t.get("fill")) for t in root.iter(NS + "text") if t.get("class") == "cnt")
        want = []
        for k in range(nb):
            for b in range(int(T)):
                tt = F(k * int(T) + b)
                held = not any(e["t"] == tt for e in evs)
                want.append((round(pos_x(g, tt), 1), str(b + 1), "#999" if held else "#000"))
        for e in evs:
            if e["kind"] == "note" and e["dur"] == F(1, 2) and e["t"] % 1 == F(1, 2):
                want.append((round(e["x"], 1), "&", "#000"))
        got = sorted((x, tx, fl) for x, tx, fl in cnt)
        want = sorted((x, tx, fl) for x, tx, fl in want)
        if len(got) != len(want) or any(abs(a[0] - b[0]) > 0.3 or a[1:] != b[1:] for a, b in zip(got, want)):
            errs.append(f"{label}: counts under the staff do not match the notation: {got} vs {want}")
    check_extent(root, label, errs)
    return res


def read_card_answer(res, ctype, errs, label):
    """The answer the PICTURE gives, as the same text the key prints (type A, B, C). Type D is handled with the printed choices."""
    evs, units = res["events"], res["units"]
    if ctype == "A":
        if res["ts"] is not None or res["nb"] != 1:
            errs.append(f"{label}: a count card shows a time signature or more than one bar")
        return f"{int(res['total'])} beats"
    if ctype == "B":
        if res["ts"] is None or res["nb"] != 1 or res["total"] != res["ts"]:
            errs.append(f"{label}: the bar does not add up to the time signature")
        if res["mark"] is None:
            errs.append(f"{label}: no marked note")
            return None
        return f"beat {int(evs[units[res['mark']][0]]['t']) + 1}"
    if ctype == "C":
        if res["ts"] is None or res["barred"] or res["nb"] < 2:
            errs.append(f"{label}: a bar line card must show a time signature and no inner bar lines")
            return None
        T = res["T"]
        cuts = []
        for k in range(1, res["nb"]):
            hits = [j + 1 for j, un in enumerate(units) if evs[un[0]]["t"] == k * T]
            if len(hits) != 1:
                errs.append(f"{label}: bar line {k} has {len(hits)} possible places")
                return None
            cuts.append(hits[0] - 1)
        return "after " + " and ".join(map(str, cuts))
    return None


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
.cg { flex: 1; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: repeat(5, 1fr); margin-top: 8pt; border-top: .9pt dashed #444; border-left: .9pt dashed #444; min-height: 0; }
.card { border-right: .9pt dashed #444; border-bottom: .9pt dashed #444; padding: 5pt 9pt 5pt; position: relative; display: flex; flex-direction: column; min-height: 0; overflow: hidden; }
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
""".replace("ACCENT", ACCENT).replace("TINTC", ACCENT_LIGHT)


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




EXTRA_CSS = """
.card .stf { padding: 0; }
.card .ask { flex-direction: column; gap: 2pt; font-size: 10pt; line-height: 1.2; text-align: center; }
.card .ask .q { margin: 0; }
.card .ask .row2 { display: flex; gap: 8pt; justify-content: center; align-items: center; }
.card .ch { display: inline-flex; align-items: center; gap: 5pt; min-width: 0; padding: 0 8pt 0 5pt !important; border-radius: 12pt !important; }
.card .ch .fr { font-size: 10pt; }
.card .ch b { font-family: 'Oswald'; font-weight: 700; font-size: 11pt; color: ACCENT; }
.fr { display: inline-flex; flex-direction: column; align-items: center; line-height: 1; font-family: 'Oswald'; font-weight: 700; font-size: 12pt; }
.fr i { font-style: normal; display: block; }
.fr i:first-child { border-bottom: 1.2pt solid #000; padding: 0 3pt 1pt; }
.fr i:last-child { padding-top: 1pt; }
.tri { display: inline-block; vertical-align: -1pt; }
.rg.one { grid-template-columns: 1fr; grid-template-rows: repeat(10, 1fr); row-gap: 6pt; }
.rg.two { grid-template-rows: repeat(10, 1fr); }
.rr .work { margin-left: 14pt; flex: 1; font-size: 9pt; color: #444; display: flex; align-items: flex-end; gap: 5pt; height: 22pt; }
.rr .work i { flex: 1; border-bottom: 1pt solid #888; height: 12pt; }
.rr .ab span { border-radius: 6pt; }
.rr .hint { max-width: 74pt; }
.kgrid { display: grid; grid-template-columns: 1fr 1fr; gap: 12pt 16pt; margin-top: 6pt; }
.keyt td.a { font-size: 12pt; letter-spacing: .06em; }
.keyt td { padding: 2pt 6pt; }
.keyt td.c, .keyt td.a { line-height: 1.15; }
.keyt td.a small { font-family: 'Source Sans 3'; font-weight: 400; font-size: 8.5pt; color: #444; letter-spacing: 0; }
.refrow { display: flex; align-items: center; gap: 12pt; border: 1.4pt solid #000; border-radius: 8pt; padding: 5pt 10pt; margin-bottom: 6pt; }
.refrow .lab { flex: 0 0 96pt; }
.refrow .lab b { display: block; font-family: 'Oswald'; font-weight: 700; font-size: 17pt; text-transform: uppercase; line-height: 1; }
.refrow .lab span { font-size: 9.5pt; line-height: 1.2; display: block; margin-top: 2pt; }
.refrow .sv { flex: 1; display: flex; justify-content: center; }
.vt td, .vt th { font-size: 10pt; }
.vt td.sy { text-align: center; padding: 1pt 4pt; width: 70pt; }
.vt td.n { font-family: 'Oswald'; font-weight: 700; font-size: 11pt; text-transform: uppercase; letter-spacing: .02em; }
.vt td.b { text-align: center; font-family: 'Oswald'; font-weight: 700; font-size: 12pt; width: 50pt; }
.vt td.c { font-family: 'Oswald'; font-weight: 500; font-size: 11pt; letter-spacing: .04em; width: 74pt; }
.defs { columns: 2; column-gap: 20pt; }
.defs p { break-inside: avoid; margin: 0 0 4pt; font-size: 10pt; line-height: 1.28; }
.defs b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 10pt; letter-spacing: .03em; }
""".replace("ACCENT", ACCENT)
CSS += EXTRA_CSS

TRI = f'<svg class="tri" width="9pt" height="8pt" viewBox="0 0 9 8"><polygon points="4.5,0.6 8.4,7.4 0.6,7.4" fill="{ACCENT}"/></svg>'


def fr(top):
    return f'<span class="fr"><i>{top}</i><i>4</i></span>'


def tsfr(top):
    return f'<b>{top}/4</b>'


# ---------------------------------------------------------------- cards
def card_ask(c):
    t = c["type"]
    if t == "A":
        return '<div class="ask"><span class="q">How many beats are in this bar?</span><span class="q" style="font-size:9pt;color:#444">Write the number.</span></div>'
    if t == "B":
        return f'<div class="ask"><span class="q">Which beat does the {TRI} note begin on?</span><span class="q" style="font-size:9pt;color:#444">Write the beat number.</span></div>'
    if t == "C":
        k = len(c["bars"]) - 1
        if k == 1:
            q = "Add the missing bar line.<br>Which note number does it come after?"
        else:
            q = "Add the 2 missing bar lines.<br>Which note numbers do they come after?"
        return f'<div class="ask"><span class="q">{q}</span></div>'
    chips = "".join(f'<span class="ch"><b>{LETTERS[i]}</b>{fr(top)}</span>' for i, top in enumerate(c["choices"]))
    return f'<div class="ask"><span class="q">Pick the time signature.</span><div class="row2">{chips}</div></div>'


def card_html(c):
    band = LEVELS[c["level"] - 1][0]
    return (f'<div class="card" data-n="{c["n"]}" data-type="{c["type"]}"><div class="row"><span class="cn">{c["n"]}</span><span class="bd">{band}</span></div>'
            f'<div class="stf">{card_svg(c)}</div>{card_ask(c)}</div><!--/card-->')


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
    n, t = c["n"], c["type"]
    k = 1 if t != "C" else len(c["bars"]) - 1
    hint = {"A": "beats<br>in the bar", "B": "beat<br>number", "C": "after note<br>number" + ("s" if k > 1 else ""), "D": "letter<br>A, B or C"}[t]
    wk = '<span class="work">my counting <i></i></span>' if work else ""
    return (f'<div class="rr" data-n="{n}" data-k="{k}"><span class="cn">{n}</span><span class="ab">{"<span></span>" * k}</span>{wk}<span class="hint">{hint}</span></div>')


def record_page(i, wm=False):
    name, lv, desc, lo, hi = LEVELS[i]
    cs = [c for c in CARDS if lo <= c["n"] <= hi]
    work = i != 1
    rows = [rec_row(c, work) for c in cs]
    if i == 1:
        grid = "".join(f"{l}{r}" for l, r in zip(rows[:10], rows[10:]))
        cls = "rg two"
    else:
        grid = "".join(rows)
        cls = "rg one"
    body = (top(f"Record Sheet {i + 1} · cards {lo}–{hi}", lv, desc) + NAME
            + f'<div class="score"><span>I started at card</span><span class="ln"></span><span>My score</span><span class="ln"></span><span>/ {hi - lo + 1}</span></div>'
            + f'<div class="main"><div class="{cls}">{grid}</div></div>'
            + pgfoot(P_REC[i], f"Answer key on page {P_KEY} · "))
    return page(body, wm)


# ---------------------------------------------------------------- reference pages
REFS = {}      # name -> (bars, kwargs, data-beats or None) used by the layout and the checks


def ref_svg(name, bars, kind="ex", **kw):
    REFS[name] = (bars, kw, kind)
    s = rhythm_svg(bars, kind, f"ref-{name}", **kw)
    return s.replace('<svg class="ns"', f'<svg class="ns" data-ref="{name}"', 1)


def ref1_page(wm=False):
    ex24 = ref_svg("ts24", [["Q", "P"], ["H"]], ts=2, w=360.0, counts=True, S=6.4)
    ex34 = ref_svg("ts34", [["Q", "Q", "Q"], ["H", "Q"]], ts=3, w=360.0, counts=True, S=6.4)
    ex44 = ref_svg("ts44", [["Q", "P", "Q", "R"], ["D", "Q"]], ts=4, w=360.0, counts=True, S=6.4)
    work_a = ref_svg("work-a", [["Q", "P", "Q"], ["H", "Q"]], "card", ts=3, w=262.0, numbers=True, barred=False, S=6.0)
    work_b = ref_svg("work-b", [["Q", "P", "Q"], ["H", "Q"]], "ex", ts=3, w=262.0, counts=True, S=6.0)
    big = (f'<div style="display:flex;gap:10pt;align-items:center"><div class="fr" style="font-size:38pt;line-height:.9"><i style="padding:0 8pt 2pt;border-bottom-width:2.4pt">3</i><i>4</i></div>'
           '<div style="font-size:11pt;line-height:1.3"><p style="margin:0 0 4pt"><b>Top number</b>: how many beats are in every bar.</p>'
           '<p style="margin:0"><b>Bottom number</b>: which note gets one beat. A <b>4</b> means the quarter note gets one beat.</p></div></div>')
    body = (top("Student Reference · time signatures and bar lines", "Reference", "Keep it on your desk")
            + '<div class="doc main">'
            + '<h2 style="margin-top:8pt">Read a time signature <span class="acc">·</span> two numbers at the start of the music</h2>'
            + '<div class="box">' + big + '</div>'
            + '<h2>Three time signatures in these cards <span class="acc">·</span> count along</h2>'
            + f'<div class="refrow"><div class="lab"><b>2/4</b><span>2 beats in every bar. Count 1 2.</span></div><div class="sv">{ex24}</div></div>'
            + f'<div class="refrow"><div class="lab"><b>3/4</b><span>3 beats in every bar. Count 1 2 3.</span></div><div class="sv">{ex34}</div></div>'
            + f'<div class="refrow"><div class="lab"><b>4/4</b><span>4 beats in every bar. Count 1 2 3 4.</span></div><div class="sv">{ex44}</div></div>'
            + '<p class="small" style="margin:0 0 2pt">Grey numbers are beats that a long note or a rest is still holding. A <b>bar line</b> is the line that comes at the end of each bar; the <b>final bar line</b> has a thick line.</p>'
            + '<h2>How to add a missing bar line</h2>'
            + '<div class="cols"><div><ol style="margin-top:2pt"><li>The top number of the time signature is <b>3</b>.</li>'
            '<li>Count the beats of each note or rest, starting at note 1.</li><li>When the count reaches the top number, stop: the bar line goes <b>after that note</b>.</li>'
            '<li>Start counting again after the bar line.</li></ol></div>'
            '<div><p class="small" style="margin:2pt 0 3pt"><b>Step 1: the music with no bar line</b></p>' + work_a +
            '<p class="small" style="margin:6pt 0 3pt"><b>Step 2: 1 + 1 + 1 = 3, so the bar line goes after note 3</b></p>' + work_b + '</div></div>'
            + '</div>' + pgfoot(P_REF1))
    return page(body, wm, "page doc")


SYM_ROWS = [("sym-whole", "W", "Whole note", "4", "1 2 3 4", "ta-a-a-a"), ("sym-dhalf", "D", "Dotted half note", "3", "1 2 3", "ta-a-a"),
            ("sym-half", "H", "Half note", "2", "1 2", "ta-a"), ("sym-quarter", "Q", "Quarter note", "1", "1", "ta"),
            ("sym-eighths", "P", "Two eighth notes", "1 in all", "1 &", "ti-ti"), ("sym-qrest", "R", "Quarter rest", "1", "1", "shh (silent)")]


def ref2_page(wm=False):
    rows = ""
    for name, code, nm, beats, cnt, say in SYM_ROWS:
        s = ref_svg(name, [[code]], "sym", S=7.5).replace(f'data-ref="{name}"', f'data-ref="{name}" data-beats="{UNIT[code]}"', 1)
        rows += f'<tr><td class="n">{nm}</td><td class="sy">{s}</td><td class="b">{beats}</td><td class="c">{cnt}</td><td class="c">{say}</td></tr>'
    body = (top("Student Reference · notes, rests and counting", "Reference", "Keep it on your desk")
            + '<div class="doc main">'
            + '<h2 style="margin-top:10pt">Notes and rests in these cards <span class="acc">·</span> in 2/4, 3/4 and 4/4</h2>'
            + f'<table class="vt"><tr><th>Name</th><th>Looks like</th><th>Beats</th><th>Count</th><th>Say</th></tr>{rows}</table>'
            + '<div class="cols" style="margin-top:6pt"><div class="box"><h2>A dot adds half</h2><p style="margin:0">A dot after a note makes it longer by half of its own value. '
            'A half note is 2 beats. Half of 2 is 1. So a <b>dotted half note</b> is 2 + 1 = <b>3 beats</b>.</p></div>'
            '<div class="box"><h2>Beamed eighth notes</h2><p style="margin:0">Two eighth notes joined by a beam share <b>one beat</b>. Count them <b>1 &amp;</b> (say “1 and”) and say <b>ti-ti</b>. Each one is half a beat.</p></div></div>'
            + '<h2>Words to know</h2><div class="defs">'
            '<p><b>Beat</b> the steady pulse you can tap your foot to.</p>'
            '<p><b>Bar (measure)</b> one group of beats between two bar lines.</p>'
            '<p><b>Bar line</b> a line across the staff that marks the end of a bar.</p>'
            '<p><b>Final bar line</b> a thin line and a thick line that end the music.</p>'
            '<p><b>Time signature</b> two numbers at the start of the music.</p>'
            '<p><b>Top number</b> how many beats are in each bar.</p>'
            '<p><b>Bottom number</b> which kind of note gets one beat. 4 means the quarter note.</p>'
            '<p><b>Rest</b> a silent beat. A quarter rest is 1 beat of silence.</p></div>'
            + '<div class="box" style="margin-top:4pt;padding:5pt 11pt"><p style="margin:0;font-size:10pt"><b>Check your work.</b> Add up the beats in each bar. A bar that adds up to 2 belongs to 2/4, 3 to 3/4 and 4 to 4/4.</p></div>'
            + '</div>' + pgfoot(P_REF2))
    return page(body, wm, "page doc")


# ---------------------------------------------------------------- teacher pages
def teacher_page(wm=False):
    body = (top("Teacher notes", "Teacher", "Read me first")
            + '<div class="doc main"><h2 style="margin-top:10pt">What this is</h2>'
            f'<p><b>40 task cards on time signatures</b> for grades 4–8, in three levels. Students count the beats in a bar, add the missing bar line to a rhythm, and pick the time signature for a measure. '
            f'Use them as a <b>scoot game</b> (page {P_SCOOT}), at a station or center, or as a whole-class warm-up. No device or instrument is needed. Every card is made of quarter, half, dotted half and whole notes, '
            'pairs of beamed eighth notes and quarter rests, in 2/4, 3/4 and 4/4.</p>'
            '<h2>The three levels</h2>'
            '<table><tr><th>Level</th><th>Cards</th><th>What students do</th><th>Answer</th></tr>'
            '<tr><td><b>1 · Count</b></td><td>1–10</td><td>Cards 1–5: count the beats in one bar (no time signature shown). Cards 6–10: say which beat the marked note begins on (time signature shown).</td><td>a number</td></tr>'
            '<tr><td><b>2 · Bar line</b></td><td>11–30</td><td>The time signature is shown and the bar lines are missing. Cards 11–20 need one bar line; cards 21–30 need two. Every note, rest or pair of eighths has a small number. '
            'Students name the number each bar line comes after.</td><td>note number(s)</td></tr>'
            '<tr><td><b>3 · Pick</b></td><td>31–40</td><td>Two bars with no time signature. Students add up the beats in a bar and pick 2/4, 3/4 or 4/4 from three choices.</td><td>a letter</td></tr></table>'
            '<p class="small">Grade guide: grade 4 starts with Level 1 and cards 11–20. Grades 5–6 work through all three levels. Grades 7–8 can go straight to cards 21–40 for review and use Level 1 as a warm-up.</p>'
            '<h2 style="margin-top:6pt">What is in the file</h2>'
            '<table><tr><th>Pages</th><th>What</th></tr>'
            f'<tr><td>{P_TEACH}–{P_SCOOT}</td><td>Teacher notes and scoot directions</td></tr>'
            f'<tr><td>{P_REF1}–{P_REF2}</td><td>Student reference: what the top and bottom number mean, counting, note and rest values, words to know</td></tr>'
            f'<tr><td>{P_CARDS[0]}–{P_CARDS[-1]}</td><td>40 task cards, 10 per page with cut lines and card numbers</td></tr>'
            f'<tr><td>{P_REC[0]}–{P_REC[-1]}</td><td>3 record sheets, one per level</td></tr>'
            f'<tr><td>{P_KEY}</td><td>Answer key for all 40 cards</td></tr>'
            f'<tr><td>{P_TERMS}</td><td>Terms of use and credits</td></tr></table>'
            '<h2 style="margin-top:6pt">Get ready</h2><ul>'
            f'<li>Print pages {P_CARDS[0]}–{P_CARDS[-1]} on card stock and cut on the dashed lines. If you laminate them, students can add the bar line with a dry-erase marker and still write the number on the record sheet.</li>'
            f'<li>Print one record sheet for each student for each level you use (pages {P_REC[0]}–{P_REC[-1]}), the answer key (page {P_KEY}) for yourself, and the reference pages (pages {P_REF1}–{P_REF2}) for desks or the wall.</li></ul>'
            '<h2 style="margin-top:6pt">Good to know</h2><p class="small">Only 2/4, 3/4 and 4/4 are used, so the quarter note is always one beat; 6/8 and other compound time signatures are not covered. '
            'Every bar adds up exactly to its time signature. Each bar line card has only one place for each bar line: counting from the first note, a bar line can only go where the beats reach the top number, and no note is ever cut by a bar line. '
            'Cards use a one-line staff with no pitch, so the whole class works on rhythm alone. '
            'This supports the Performing and Responding strands of the National Core Arts Standards for music (for example MU:Pr4.2); please match the skills to your own curriculum. '
            'No songs, lyrics or copyrighted characters are used.</p>'
            '</div>' + pgfoot(P_TEACH))
    return page(body, wm, "page doc")


def scoot_page(wm=False):
    body = (top("How to play scoot", "Scoot", "A moving game for the whole class")
            + '<div class="doc main"><p style="margin-top:8pt;font-size:11pt">In scoot, every student starts at a different task card, answers it, and moves to the next card when the teacher calls “Scoot!” '
            'The class works through the cards without anyone waiting in line.</p>'
            '<div class="steps">'
            '<div class="step"><span class="num">1</span><div><b class="t">Set up the room</b><p>Put one card on each desk or table spot, face up, in number order around the room. '
            'Use cards 1–10 for up to 10 students, add the next 10 cards for each 10 more students, and use all 40 for up to 40. Each card has its number in the black box at the top.</p></div></div>'
            '<div class="step"><span class="num">2</span><div><b class="t">Hand out the record sheets</b><p>Give each student the matching record sheet and a pencil. '
            'Students stand or sit at a card, write their name, and write “I started at card ___.”</p></div></div>'
            '<div class="step"><span class="num">3</span><div><b class="t">Answer, then scoot</b><p>Students read the card and write the answer in the row with the same number: the number of beats, the beat number, the note number(s) the bar line comes after, or the letter of the time signature. '
            'When the time is up, call “Scoot!” and everyone moves to the next card in number order.</p></div></div>'
            '<div class="step"><span class="num">4</span><div><b class="t">Finish and check</b><p>The game ends when every student is back at the card they started on. '
            f'Use the answer key on page {P_KEY} to check together, or let partners swap sheets and check each other.</p></div></div>'
            '</div>'
            '<div class="cols" style="margin-top:10pt"><div class="box"><h2>Timing</h2><ul style="margin:0">'
            '<li>Level 1 (count): 30 seconds</li><li>Cards 11–20 (one bar line): 45 seconds</li><li>Cards 21–30 (two bar lines): 60 seconds</li><li>Level 3 (pick): 30 seconds</li>'
            '<li>Mixed sets: use the longest time or call “Scoot!” when most students are ready.</li></ul></div>'
            '<div class="box"><h2>If the class is not the right size</h2><ul style="margin:0">'
            '<li>More students than cards: pair students and put two at each card.</li>'
            '<li>Fewer students than cards: leave empty seats with their card face down, and students skip them.</li>'
            '<li>Short on time: play one level at a time.</li></ul></div></div>'
            '<h2>Other ways to use the cards</h2><ul>'
            '<li><b>Station or center:</b> a small group works through 10 or 20 cards with one record sheet each, and checks with the key on page ' + str(P_KEY) + '.</li>'
            '<li><b>Walk the wall:</b> tape cards around the room and let students visit them in any order, writing the card number with every answer.</li>'
            '<li><b>Warm-up or exit ticket:</b> show one card on the board and ask for a quick whole-class answer.</li>'
            '<li><b>Say it aloud:</b> after a card, students clap the rhythm while counting out loud (1 2 3 &amp;) to prove the bar adds up.</li></ul>'
            '</div>' + pgfoot(P_SCOOT))
    return page(body, wm, "page doc")


# ---------------------------------------------------------------- answer key
def key_page(wm=False):
    tabs = []
    for name, lv, desc, lo, hi in [("COUNT", "Level 1", "cards 1–10", 1, 10), ("BAR LINE", "Level 2", "cards 11–20, one bar line", 11, 20),
                                   ("BAR LINE", "Level 2", "cards 21–30, two bar lines", 21, 30), ("PICK", "Level 3", "cards 31–40", 31, 40)]:
        rows = "".join(f'<tr><td class="c">{c["n"]}</td><td class="a">{answer(c)}</td></tr>' for c in CARDS if lo <= c["n"] <= hi)
        tabs.append(f'<div><table class="keyt"><tr><th colspan="2">{lv} · {name}<small>{desc}</small></th></tr>{rows}</table></div>')
    body = (top("Answer key for all 40 cards", "Key", "Answers computed from the notation", ak=True)
            + '<div class="doc main"><div class="kgrid">' + "".join(tabs) + '</div>'
            '<div class="box" style="margin-top:8pt"><p style="margin:0;font-size:9.6pt;line-height:1.28"><b>How to read the key.</b> Level 1: the number of beats in the bar, or the beat the marked note begins on. '
            'Level 2: “after 3” means the bar line goes between note 3 and note 4; “after 2 and 4” means one bar line after note 2 and one after note 4. A beamed pair of eighth notes is one numbered note group, '
            'and a rest has its own number. Level 3: the letter of the correct time signature, with the time signature in brackets.</p></div>'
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
            f'<li>The cards, rhythms, record sheets, answer key and cover art: original work, {BRAND} by {STORE}. No songs are used.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<h2>What is in this file</h2><p>Page 1 cover, pages {P_TEACH}–{P_SCOOT} teacher notes and scoot directions, pages {P_REF1}–{P_REF2} student reference, pages {P_CARDS[0]}–{P_CARDS[-1]} the 40 task cards, '
            f'pages {P_REC[0]}–{P_REC[-1]} record sheets, page {P_KEY} answer key, and page {P_TERMS} these terms.</p>'
            + '</div>' + pgfoot(P_TERMS))
    return page(body, wm, "page doc")


# ---------------------------------------------------------------- hero art, drawn in code (a fan of the product's own cards)
HERO_W, HERO_H = 1600, 900
HERO_RHYTHMS = []         # full svg strings drawn into the hero: read back by --check


def inner_svg(svgtxt):
    m = re.match(r'<svg[^>]*viewBox="0 0 ([\d.]+) ([\d.]+)"[^>]*>(.*)</svg>$', svgtxt, re.S)
    return float(m.group(1)), float(m.group(2)), m.group(3)


def hero_card(cx, cy, w, h, rot, c, scale):
    svgtxt = card_svg(c)
    HERO_RHYTHMS.append((c, svgtxt))
    sw_, sh_, inner = inner_svg(svgtxt)
    lx, ty = -w / 2, -h / 2
    o = [f'<g transform="translate({cx},{cy}) rotate({rot})">',
         f'<rect x="{lx + 9}" y="{ty + 11}" width="{w}" height="{h}" rx="24" fill="#000" opacity=".25"/>',
         f'<rect x="{lx}" y="{ty}" width="{w}" height="{h}" rx="24" fill="#fff" stroke="#000" stroke-width="7"/>']
    nbw = 26 + 26 * len(str(c["n"]))
    o.append(f'<rect x="{lx + 28}" y="{ty + 24}" width="{nbw}" height="50" rx="10" fill="#000"/>')
    o.append(f'<text x="{lx + 28 + nbw / 2}" y="{ty + 62}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="38" fill="#fff">{c["n"]}</text>')
    o.append(f'<text x="{lx + w - 30}" y="{ty + 60}" text-anchor="end" font-family="Oswald" font-weight="500" font-size="28" letter-spacing="4" fill="{ACCENT}">{LEVELS[c["level"] - 1][0]}</text>')
    sx = -sw_ * scale / 2
    sy = ty + 96
    o.append(f'<g transform="translate({sx:.1f},{sy:.1f}) scale({scale})">{inner}</g>')
    qy = sy + sh_ * scale + 20
    fs = 34 if w > 800 else 26
    t = c["type"]
    if t == "C":
        o.append(f'<text x="0" y="{qy + fs}" text-anchor="middle" font-family="&quot;Source Sans 3&quot;" font-weight="600" font-size="{fs}" fill="#000">Add the missing bar line.</text>')
        o.append(f'<text x="0" y="{qy + fs * 2.25}" text-anchor="middle" font-family="&quot;Source Sans 3&quot;" font-weight="600" font-size="{fs}" fill="#000">It comes after which note number?</text>')
    elif t == "A":
        o.append(f'<text x="0" y="{qy + fs}" text-anchor="middle" font-family="&quot;Source Sans 3&quot;" font-weight="600" font-size="{fs}" fill="#000">How many beats are in this bar?</text>')
    else:
        o.append(f'<text x="0" y="{qy + fs}" text-anchor="middle" font-family="&quot;Source Sans 3&quot;" font-weight="600" font-size="{fs}" fill="#000">Pick the time signature.</text>')
        cw, gap = 92, 16
        x0 = -(3 * cw + 2 * gap) / 2
        for i, tp in enumerate(c["choices"]):
            bx = x0 + i * (cw + gap)
            by = qy + fs * 1.7
            o.append(f'<rect x="{bx}" y="{by}" width="{cw}" height="66" rx="33" fill="#fff" stroke="#000" stroke-width="5"/>')
            o.append(f'<text x="{bx + 24}" y="{by + 43}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="30" fill="{ACCENT}">{LETTERS[i]}</text>')
            o.append(f'<text x="{bx + 62}" y="{by + 30}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="28" fill="#000">{tp}</text>')
            o.append(f'<line x1="{bx + 50}" y1="{by + 34}" x2="{bx + 74}" y2="{by + 34}" stroke="#000" stroke-width="3"/>')
            o.append(f'<text x="{bx + 62}" y="{by + 59}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="28" fill="#000">4</text>')
    o.append("</g>")
    return "".join(o)


def hero_svg():
    HERO_RHYTHMS.clear()
    left = hero_card(318, 232, 580, 420, -4, CARDS[2], 1.8)
    right = hero_card(1282, 232, 580, 420, 4, CARDS[35], 1.8)
    front = hero_card(800, 628, 920, 470, 0, CARDS[18], 3.4)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {HERO_W} {HERO_H}" width="{HERO_W}" height="{HERO_H}" style="display:block">'
            f'<rect width="{HERO_W}" height="{HERO_H}" fill="{ACCENT}"/>{left}{right}{front}</svg>')


# ---------------------------------------------------------------- cover
def cover_page():
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div class="panel"><img src="../art/hero.png"></div>'
            f'<div class="ctitle"><div class="a">TIME SIGNATURE</div><div class="b">TASK CARDS</div>'
            f'<div class="c">40 cards · count the beats · add the bar line · pick the time signature</div></div>'
            f'<div class="cband">Grades 4–8 <em>·</em> 3 levels <em>·</em> {TOTAL_PAGES} pages</div></section>')


PAGE_FUNCS = {P_COVER: lambda wm: cover_page(), P_TEACH: teacher_page, P_SCOOT: scoot_page, P_REF1: ref1_page, P_REF2: ref2_page,
              P_KEY: key_page, P_TERMS: terms_page}
for _i, _p in enumerate(P_CARDS):
    PAGE_FUNCS[_p] = (lambda i: lambda wm: cards_page(i, wm))(_i)
for _i, _p in enumerate(P_REC):
    PAGE_FUNCS[_p] = (lambda i: lambda wm: record_page(i, wm))(_i)


def full_pages(wm=False):
    REFS.clear()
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
.crop { width: 290px; height: 374px; overflow: hidden; background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; }
.crop img { position: absolute; display: block; }
""".replace("ACCENT", ACCENT).replace("LIGHTC", ACCENT_LIGHT)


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
        f'<div class="rib" style="left:50%;margin-left:-75px;top:40px;font-size:25px;transform:rotate(-3deg)">Scoot game</div>'
        f'<div class="rib" style="left:50%;margin-left:-70px;top:104px;font-size:25px;transform:rotate(3deg)">Answer key</div>'
        f'<div style="position:absolute;right:30px;bottom:26px;width:190px;transform:rotate(5deg);z-index:4"><div class="shot" style="box-shadow:5px 5px 0 #000"><img src="pv_cards.png"></div></div></div>'
        f'<div class="hd" style="font-size:66px;margin-top:16px">Time Signature</div>'
        f'<div class="hd" style="font-size:156px;margin-top:2px">Task Cards</div>'
        f'<div class="sub" style="font-size:28px;margin-top:6px">40 cards · count beats · add bar lines · pick the time signature</div>'
        f'<div class="band">Grades 4–8 <em>·</em> 3 levels <em>·</em> {TOTAL_PAGES} pages</div></div>')


def shots_row(imgs, caps, width=290, gap=26):
    cols = "".join(
        f'<div style="width:{width}px;display:flex;flex-direction:column;align-items:center"><div class="shot"><img src="{imgs[i]}"></div>'
        f'<div class="lbl">{caps[i][0]}<span>{caps[i][1]}</span></div></div>' for i in range(len(imgs)))
    return f'<div style="display:flex;gap:{gap}px;align-items:flex-start;justify-content:center">{cols}</div>'


def preview_square_1(imgs):
    caps = [("Level 1 · Count", "Cards 1–10 · how many beats?"), ("Level 2 · Bar line", "Cards 11–30 · add the bar line"), ("Level 3 · Pick", "Cards 31–40 · 2/4, 3/4 or 4/4")]
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:88px;margin-top:24px">40 cards in 3 levels</div>'
        f'<div class="sub" style="font-size:29px;margin-top:10px">Count the beats, add the bar line, pick the time signature</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:62px;padding-top:14px">{shots_row(imgs, caps, 304, 20)}'
        f'<div class="sub" style="font-size:26px;margin-top:22px">2/4, 3/4 and 4/4 · notes, rests and beamed eighths</div></div>'
        f'<div class="band">10 cards per page <em>·</em> cut lines <em>·</em> card numbers</div></div>')


def crop_box(img, scale_w, ox, oy):
    return f'<div class="crop"><img src="{img}" style="width:{scale_w}px;left:{-ox}px;top:{-oy}px"></div>'


def preview_square_2(crops):
    caps = [("Put a card at each desk", "Cards are numbered"), ("Fill in the record sheet", "Write the answer in its row"), ("Scoot to the next number", "Check with the key")]
    cols = "".join(
        f'<div class="stepc"><div class="num">{i + 1}</div>{crops[i]}<div class="cap">{caps[i][0]}<span>{caps[i][1]}</span></div></div>' for i in range(3))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:72px;margin-top:24px">How scoot works</div>'
        f'<div class="sub" style="font-size:29px;margin-top:10px">Directions and timing are on page {P_SCOOT}</div>'
        f'<div style="flex:1;display:flex;gap:28px;align-items:center;padding-top:0;justify-content:center;padding-bottom:62px">{cols}</div>'
        f'<div class="band">Whole class moving <em>·</em> no devices <em>·</em> no instruments</div></div>')


def preview_square_3(imgs):
    caps = [("Record sheet", "One for each level"), ("Answer key", "All 40 cards on one page"), ("Student reference", "Top number, bottom number, counting")]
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
    desc = f"""Teaching time signatures? These 40 printable task cards give grades 4–8 plenty of practice counting the beats in a bar, adding the missing bar line and picking the time signature, in order from easier to harder. Use them as a scoot game, at a center, or as a whole-class warm-up. Print, cut and go: no device, keyboard or instrument is needed.

The cards come in three levels. Level 1 (10 cards) has students count the beats in a bar, or say which beat a marked note begins on. Level 2 (20 cards) shows the time signature but leaves out the bar lines: students add one bar line (10 cards) or two bar lines (10 cards) and write the number of the note each one comes after. Level 3 (10 cards) shows two complete bars with no time signature, and students pick 2/4, 3/4 or 4/4 from three choices. Rhythms use quarter, half, dotted half and whole notes, beamed eighth notes and quarter rests, in 2/4, 3/4 and 4/4. Every bar adds up exactly, and every bar line card has just one correct place for each bar line.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
• Cover (1 page)
• Teacher notes and scoot game directions with timing and ways to use the cards (2 pages)
• Student reference: what the top and bottom number mean, counting, note and rest values, words to know (2 pages)
• 40 task cards, 10 per page with cut lines and card numbers (4 pages)
• 3 record sheets, one per level, with answer boxes and a score line (3 pages)
• Answer key for all 40 cards (1 page)
• Terms of use and credits, with a note on rating the resource (1 page)

HOW IT WORKS
Put the cards on desks in number order and give each student a record sheet. Students read the card at their desk, write the answer in the row with the same number, and move to the next card when you call “Scoot!” Use cards 1–10 for up to 10 students and add 10 cards for each 10 more students. The timing guide, class-size tips and other ways to use the cards (stations, walk the wall, warm-up) are on the scoot page. If you laminate the cards, students can add the bar line with a dry-erase marker.

• Grades 4–8 (grade 4: start with Level 1 and cards 11–20)
• 40 task cards in 3 levels, with an answer key
• Prints well in black and white; no prep beyond cutting

Part of the Hudson Beat music reading line. Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this. Follow the Hudson Beat store for new music resources every week."""
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 154)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`.

**Evergreen.** Not tied to a season; build any time. **How this differs from the other task cards:** 149 (Treble Clef Note Name Task Cards) is about pitch on the treble staff; 154 is about rhythm and meter only (time signatures, counting beats, bar lines) on a one-line staff, with 40 cards in a different set of levels. It also differs from 152 (rhythm I have, who has: syllables for grades K–3).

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

4th, 5th, 6th, 7th (`4th-grade` ... `7th-grade` in tpt.json; TpT allows four grade boxes, so grade 8 is covered by the title only).

## 4. Subjects and tags

- Subjects: {", ".join(SUBJECTS)}
- Tags: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Page count by section (totals {TOTAL_PAGES})

- Cover: 1
- Teacher notes and scoot directions: 2
- Student reference: 2
- Task cards: 4
- Record sheets: 3
- Answer key: 1
- Terms of use and credits: 1
- Total: {TOTAL_PAGES}

## 6. Standards

None cited by code. The teacher notes name the Performing and Responding strands of the National Core Arts Standards for music (for example MU:Pr4.2) and ask teachers to match the skills to their own curriculum.

## 7. Price

**${PRICE}** (paid; {TOTAL_PAGES} pages, under the 20-page tier).

## 8. Preview

Paid. Preview PDF: scoot directions, a Level 1 card page, a Level 2 card page (two bar lines) and the answer key, all watermarked.

## 9. Before you click publish

- [ ] Nothing seasonal; evergreen.
- Every rhythm is drawn in code and read back by `gen.py --check`; every bar adds up exactly and the answer key is computed from the same data.
- Cover art is a drawing of the product's own task cards (no library picture; logged in tpt/_art/USAGE.md).
- Open owner question: logo beside HUDSON BEAT (see tpt/STYLE.md).
"""


def tpt_json():
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS, "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png", "thumb2": "preview-1.png",
                  "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


CROPS = {"c1": (286, 0, 0), "c2": (286, 0, 0), "c3": (286, 0, 0)}  # whole page scaled to fit the frame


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
    for p in (P_SCOOT, P_CARDS[0], P_CARDS[1], P_CARDS[2], P_CARDS[3], P_REC[0], P_REC[1], P_KEY, P_REF1):
        subprocess.run(["pdftoppm", "-png", "-r", "130", "-f", str(p), "-l", str(p), "-singlefile",
                        os.path.join(BUILD, "watermarked.pdf"), os.path.join(BUILD, f"pg{p}")], check=True)
    Image.open(os.path.join(BUILD, f"pg{P_CARDS[0]}.png")).save(os.path.join(BUILD, "pv_cards.png"))
    sq = [write("cover.html", cover_square()),
          write("p1.html", preview_square_1([f"pg{P_CARDS[0]}.png", f"pg{P_CARDS[1]}.png", f"pg{P_CARDS[3]}.png"])),
          write("p2.html", preview_square_2([
              crop_box(f"pg{P_CARDS[0]}.png", *CROPS["c1"]),
              crop_box(f"pg{P_REC[0]}.png", *CROPS["c2"]),
              crop_box(f"pg{P_KEY}.png", *CROPS["c3"])])),
          write("p3.html", preview_square_3([f"pg{P_REC[1]}.png", f"pg{P_KEY}.png", f"pg{P_REF1}.png"]))]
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
        pg.querySelectorAll('.card').forEach(cd => {
          const cr = cd.getBoundingClientRect();
          cd.querySelectorAll('*').forEach(e => {
            if (e.closest('svg') && !e.matches('svg')) return;
            const r = e.getBoundingClientRect();
            if (r.bottom > cr.bottom - 3 || r.top < cr.top || r.right > cr.right - 2 || r.left < cr.left) res.push(`page ${i + 1}: card ${cd.dataset.n}: ${e.tagName}.${e.className && e.className.baseVal !== undefined ? e.className.baseVal : e.className} leaves the card`);
          });
          const sv = cd.querySelector('svg.ns'), ask = cd.querySelector('.ask'), row = cd.querySelector('.row');
          if (sv && ask && sv.getBoundingClientRect().bottom > ask.getBoundingClientRect().top - 2) res.push(`page ${i + 1}: card ${cd.dataset.n}: staff touches the prompt`);
          if (sv && row && sv.getBoundingClientRect().top < row.getBoundingClientRect().bottom + 1) res.push(`page ${i + 1}: card ${cd.dataset.n}: staff touches the number row`);
          if (ask) { const ar = ask.getBoundingClientRect(); if (ar.bottom > cr.bottom - 4) res.push(`page ${i + 1}: card ${cd.dataset.n}: prompt too close to the card bottom`); }
        });
        pg.querySelectorAll('td, th').forEach(td => {
          if (td.scrollWidth > td.clientWidth + 1) res.push(`page ${i + 1}: text overflows a table cell: "${td.innerText.trim().slice(0, 30)}"`);
        });
        pg.querySelectorAll('.rr').forEach(rr => {
          const q = rr.getBoundingClientRect();
          rr.querySelectorAll('*').forEach(e => { const r = e.getBoundingClientRect(); if (r.right > q.right - 3 || r.bottom > q.bottom || r.top < q.top) res.push(`page ${i + 1}: record row ${rr.dataset.n}: ${e.className} leaves the row`); });
        });
        pg.querySelectorAll('.refrow').forEach(rr => {
          const q = rr.getBoundingClientRect();
          rr.querySelectorAll('svg.ns').forEach(e => { const r = e.getBoundingClientRect(); if (r.right > q.right - 4 || r.left < q.left + 4) res.push(`page ${i + 1}: a reference staff leaves its box`); });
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
    for (let i = 0; i < ribs.length; i++) for (let j = i + 1; j < ribs.length; j++) if (!(ribs[i].right < ribs[j].left || ribs[j].right < ribs[i].left || ribs[i].bottom < ribs[j].top || ribs[j].bottom < ribs[i].top)) out.push('ribbons overlap');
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


CARD_RE = re.compile(r'<div class="card" data-n="(\d+)" data-type="([ABCD])">(.*?)<!--/card-->', re.S)
SVG_RE = re.compile(r'<svg class="ns".*?</svg>', re.S)


def sig_of(res):
    return tuple((e["kind"], e["dur"]) for e in res["events"])


def verify_data():
    errs = []
    if len(CARDS) != 40:
        errs.append(f"{len(CARDS)} cards, expected 40")
    keys = [(c["type"], c["ts"], tuple(map(tuple, c["bars"])), c.get("mark"), tuple(c.get("choices") or ())) for c in CARDS]
    if len(set(keys)) != 40:
        errs.append("duplicate cards")
    # no two cards may have the same rhythm and the same task (type, time signature, rhythm, marker)
    for n, c in enumerate(CARDS, 1):
        if c["n"] != n:
            errs.append(f"card {n}: numbering")
        want = {1: "AB", 2: "C", 3: "D"}[c["level"]]
        if c["type"] not in want or c["level"] != LEVEL_OF(n):
            errs.append(f"card {n}: wrong type {c['type']} for level {c['level']}")
        for b in c["bars"]:
            if sum(UNIT[u] for u in b) != (c["ts"] or c.get("T") or sum(UNIT[u] for u in c["bars"][0])):
                errs.append(f"card {n}: a bar does not add up to {c['ts'] or c.get('T')}")
            if not bar_ok(list(b), int(sum(UNIT[u] for u in b))):
                errs.append(f"card {n}: bar {b} breaks the bar rules")
        if c["type"] == "A":
            tot = total_beats(c)
            if tot not in (2, 3, 4) or len(c["bars"]) != 1:
                errs.append(f"card {n}: count card total {tot}")
        if c["type"] == "B":
            T = c["ts"]
            st = starts(c["bars"][0])
            u, t0 = st[c["mark"]]
            if u not in "QHDW" or t0.denominator != 1 or t0 == 0:
                errs.append(f"card {n}: marked unit {u} at {t0}")
            if sum(UNIT[x] for x in c["bars"][0]) != T:
                errs.append(f"card {n}: bar not {T} beats")
        if c["type"] == "C":
            T = c["ts"]
            want_bars = 2 if n <= 20 else 3
            if len(c["bars"]) != want_bars or len(set(map(tuple, c["bars"]))) != want_bars:
                errs.append(f"card {n}: bars {len(c['bars'])}, expected {want_bars} all different")
            # exactly one place for each bar line: the prefix sums are strictly increasing, so each multiple of T is met by at most one boundary;
            # it must be met exactly (no note crosses a bar line), and nothing else may be a boundary at a multiple of T
            acc, bounds = F(0), []
            for j, u in enumerate(unit_list(c), 1):
                acc += UNIT[u]
                bounds.append((j, acc))
            tot = total_beats(c)
            places = [j for j, a in bounds if a % T == 0 and a < tot]
            if len(places) != want_bars - 1 or any(sum(1 for j, a in bounds if a == k * T) != 1 for k in range(1, want_bars)):
                errs.append(f"card {n}: bar line places {places} are not exactly one per bar line")
        if c["type"] == "D":
            if sorted(c["choices"]) != [2, 3, 4] or c["choices"].count(c["T"]) != 1:
                errs.append(f"card {n}: choices {c['choices']}")
            b0, b1 = (sum(UNIT[u] for u in b) for b in c["bars"])
            if not (b0 == b1 == c["T"]) or c["bars"][0] == c["bars"][1]:
                errs.append(f"card {n}: the two bars must add up to {c['T']} and differ")
    ds = [answer(c)[0] for c in CARDS if c["type"] == "D"]
    if max(ds.count(L) for L in LETTERS) > 4:
        errs.append(f"answer letters uneven: {[ds.count(L) for L in LETTERS]}")
    allu = {u for c in CARDS for u in unit_list(c)}
    if allu != set("QRHDWP"):
        errs.append(f"units used {sorted(allu)}")
    return errs


def verify_html():
    errs = []
    html = open(os.path.join(BUILD, "resource.html")).read()
    found, sigs = {}, {}
    for n, ctype, blk in CARD_RE.findall(html):
        n = int(n)
        c = CARDS[n - 1]
        if ctype != c["type"]:
            errs.append(f"card {n}: html type {ctype} vs data {c['type']}")
        sv = SVG_RE.findall(blk)
        if len(sv) != 1:
            errs.append(f"card {n}: {len(sv)} rhythm drawings")
            continue
        e0 = len(errs)
        res = read_rhythm(sv[0], errs)
        errs[e0:] = [f"card {n}: {x}" if not x.startswith("card") else x for x in errs[e0:]]
        if res is None:
            continue
        # durations and units read back from the picture equal the data
        exp_ev, exp_tot = expand(c["bars"])
        if [(e["dur"]) for e in res["events"]] != [e["dur"] for e in exp_ev]:
            errs.append(f"card {n}: drawn durations {[str(e['dur']) for e in res['events']]} differ from the data")
        if [len(u) for u in res["units"]] != [len(UNIT_EVENTS[u]) for u in unit_list(c)]:
            errs.append(f"card {n}: drawn note groups differ from the data")
        if res["total"] != exp_tot:
            errs.append(f"card {n}: drawn total {res['total']} vs {exp_tot}")
        got = None
        if c["type"] in "ABC":
            got = read_card_answer(res, c["type"], errs, f"card {n}")
            if got != answer(c):
                errs.append(f"card {n}: the picture says '{got}' but the key says '{answer(c)}'")
        else:
            ch = re.findall(r'<span class="ch"><b>([ABC])</b><span class="fr"><i>(\d)</i><i>4</i></span></span>', blk)
            if [l for l, _ in ch] != list(LETTERS) or [int(t) for _, t in ch] != c["choices"]:
                errs.append(f"card {n}: printed choices {ch} differ from the data")
            if res["ts"] is not None or res["nb"] != 2 or not res["barred"]:
                errs.append(f"card {n}: a pick card needs two barred bars and no time signature")
            sums = {}
            for un in res["units"]:
                pass
            bar_tot = [F(0), F(0)]
            for e in res["events"]:
                bar_tot[0 if e["t"] < res["T"] else 1] += e["dur"]
            if bar_tot[0] != bar_tot[1]:
                errs.append(f"card {n}: the two bars differ: {bar_tot}")
            tops = [int(t) for _, t in ch if int(t) == bar_tot[0]]
            if len(tops) != 1:
                errs.append(f"card {n}: {len(tops)} choices fit a bar of {bar_tot[0]} beats")
            else:
                letter = [l for l, t in ch if int(t) == bar_tot[0]][0]
                got = f"{letter} ({tops[0]}/4)"
                if got != answer(c):
                    errs.append(f"card {n}: the picture says '{got}' but the key says '{answer(c)}'")
            if res["numbers"] or res["mark"] is not None:
                errs.append(f"card {n}: a pick card has note numbers or a marker")
        if c["type"] != "C" and res["numbers"]:
            errs.append(f"card {n}: unexpected note numbers")
        if c["type"] == "C" and len(res["numbers"]) != len(res["units"]):
            errs.append(f"card {n}: note numbers missing")
        if f'<span class="cn">{n}</span>' not in blk:
            errs.append(f"card {n}: number badge missing")
        found[n] = got
        sigs[n] = (c["type"], res["ts"], sig_of(res), res["mark"], tuple(c.get("choices") or ()))
    if sorted(found) != list(range(1, 41)):
        errs.append(f"cards found in the HTML: {len(found)} (need 40 numbered 1-40)")
    if len(set(sigs.values())) != len(sigs):
        errs.append("the drawn cards are not all different")
    rows = re.findall(r'<div class="rr" data-n="(\d+)" data-k="(\d+)"><span class="cn">\1</span><span class="ab">((?:<span></span>)+)</span>', html)
    if len(rows) != 40:
        errs.append(f"{len(rows)} record rows, expected 40")
    for n, k, boxes in rows:
        c = CARDS[int(n) - 1]
        want = len(c["bars"]) - 1 if c["type"] == "C" else 1
        if boxes.count("<span></span>") != int(k) or int(k) != want:
            errs.append(f"record sheet row {n}: boxes do not match the card")
    key = re.findall(r'<td class="c">(\d+)</td><td class="a">([^<]+)</td>', html)
    if len(key) != 40:
        errs.append(f"{len(key)} answer-key rows, expected 40")
    for n, a in key:
        if a != found.get(int(n)):
            errs.append(f"answer key row {n}: '{a}' but the drawn notes read '{found.get(int(n))}'")
    # reference examples
    refs = re.findall(r'<svg class="ns" data-ref="([\w-]+)"(?: data-beats="([\d/]+)")?[^>]*>.*?</svg>', html, re.S)
    ref_svgs = re.findall(r'(<svg class="ns" data-ref="[\w-]+".*?</svg>)', html, re.S)
    names = []
    for txt in ref_svgs:
        m = re.match(r'<svg class="ns" data-ref="([\w-]+)"(?: data-beats="([\d/]+)")?', txt)
        name = m.group(1)
        names.append(name)
        e0 = len(errs)
        res = read_rhythm(txt, errs)
        errs[e0:] = [f"reference {name}: {x}" for x in errs[e0:]]
        if res is None:
            continue
        if m.group(2) is not None:
            if res["total"] != F(m.group(2)):
                errs.append(f"reference {name}: draws {res['total']} beats, label says {m.group(2)}")
        if name in ("ts24", "ts34", "ts44"):
            top_ = int(name[2])
            if res["ts"] != top_ or res["total"] != 2 * top_ or res["nb"] != 2:
                errs.append(f"reference {name}: two bars of {top_} beats expected, got {res['nb']} bars of {res.get('T')} in {res['ts']}")
        if name == "work-a":
            if read_card_answer(res, "C", errs, "reference work-a") != "after 3":
                errs.append("reference work-a: the worked example should say 'after 3'")
        if name == "work-b":
            if res["ts"] != 3 or res["nb"] != 2 or not res["barred"]:
                errs.append("reference work-b: expected 3/4 with the bar line added")
    want_names = {"ts24", "ts34", "ts44", "work-a", "work-b"} | {r[0] for r in SYM_ROWS}
    if set(names) != want_names:
        errs.append(f"reference drawings found: {sorted(names)}")
    # hero rhythms
    hero_svg()
    for c, txt in HERO_RHYTHMS:
        e0 = len(errs)
        res = read_rhythm(txt, errs)
        errs[e0:] = [f"hero card {c['n']}: {x}" for x in errs[e0:]]
        if res and c["type"] in "ABC" and read_card_answer(res, c["type"], errs, f"hero card {c['n']}") != answer(c):
            errs.append(f"hero card {c['n']}: picture and key disagree")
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


def key_text_row(kt, n):
    m = re.search(rf"(?m)^{n} (.+)$", kt)
    return m.group(1).strip() if m else None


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
    kt = "\n".join(" ".join(l.split()) for l in raw[P_KEY - 1].splitlines())
    for n in range(1, 41):
        want = found.get(n)
        got = key_text_row(kt, n)
        if got is None or got != want:
            errs.append(f"answer-key page text for card {n}: '{got}' vs drawn '{want}'")
    for idx, pg in enumerate(P_CARDS):
        t = texts[pg - 1]
        for k in range(1, 11):
            n = idx * 10 + k
            if not re.search(rf"(?<!\d){n}(?!\d)", t):
                errs.append(f"card page {pg}: number {n} not found")
    for i in range(3):
        t = texts[P_REC[i] - 1]
        lo, hi = LEVELS[i][3], LEVELS[i][4]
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
    if not re.search(r"^2026-12-19 \| 154 \|", usage, re.M):
        errs.append("tpt/_art/USAGE.md has no line for 154")
    vis = lambda h: re.sub(r"<[^>]+>", " ", re.sub(r"<style.*?</style>", " ", h, flags=re.S))
    everything = list(texts) + [up] + [vis(open(os.path.join(BUILD, n)).read()) for n in ("p1.html", "p2.html", "p3.html", "cover.html")]
    for i, t in enumerate(everything):
        low = " " + t.lower() + " "
        for bad in ("colour", "centre", "favourite", "practise", "organise", "grey"):
            if bad in low and not (bad == "grey" and i < len(texts) and i + 1 in (P_REF1,)):
                errs.append(f"text {i + 1}: non-US spelling '{bad}'")
        for bad in ("recomputed", "verified by", "handmade", "hand-checked", "classroom-tested", "artificial", " ai ", "generated by",
                    "winter", "christmas", "holiday", "snow", "halloween", "valentine", "thanksgiving"):
            if bad in low and not (bad in ("winter", "holiday") and i == len(texts)):
                errs.append(f"text {i + 1}: avoid '{bad}'")
    return errs


def glob_titles():
    out = []
    for d in sorted(os.listdir(TPT)):
        p = os.path.join(TPT, d, "UPLOAD.md")
        if os.path.exists(p) and not d.startswith("154"):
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
    print("CHECK OK: 40 cards, all different, read back from the drawn SVG (staff line, clef, time signature digits, noteheads, stems, dots, beams, rests, bar lines, "
          "note numbers, markers) with exact fractions: every bar adds up to its time signature, every bar line card has exactly one place for each bar line, "
          "the answer read from the picture equals the key, the record-sheet rows and the answer-key text in the PDF; Level 3 choices hold the answer once; "
          "reference and hero rhythms read back; every box ends above the footer and inside its card; "
          f"{TOTAL_PAGES} Letter pages, preview 4 (one watermark each); fonts embedded; images 2000x2000; UPLOAD.md and tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
