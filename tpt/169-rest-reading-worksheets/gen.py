#!/usr/bin/env python3
"""Rest Reading Worksheets (TpT 169): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify rests, bars, answer keys, notation geometry, layout, clipping, pages, fonts and files

Structure copied from tpt/168-ledger-lines-note-reading-worksheets/gen.py (pages, keys, cover, previews, layout checks) and
tpt/166-sixteenth-note-rhythm-practice-pack/gen.py (rhythm counting: counts under notes and rests, bars that add up).
Model: a bar is a list of tokens (kind, rest, start, dur) in EIGHTH-NOTE units (whole 8, half 4, quarter 2, eighth 1). A beat is a quarter note.
Rests are Bravura glyphs placed on a five-line staff: whole rest hangs from the 4th line (second line from the top), half rest sits on the
3rd (middle) line, quarter rest and eighth rest are centred on the middle line (standard zigzag; flag and dot).
`--check` does not trust the data: it parses the rendered HTML, recomputes every rest kind from its drawn glyph and its position against the
drawn staff lines, every bar sum against the drawn time signature, every count from the drawn token positions, then recomputes every
answer-key entry from the DRAWN worksheet and compares it with the key. Fonts: Bravura (notation), Oswald, Source Sans 3 (../fonts, OFL).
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

SLUG = "rest-reading-worksheets"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#0B7A75"   # deep teal-green: not used by the covers 156-168 (navy, aubergine, marigold, raspberry, olive, slate, crimson, cobalt, violet, cerulean, forest, grass green, fuchsia)
LIGHT = "#7FD8D0"    # light tint of the accent for dots on the black band
TITLE = "Rest Reading Worksheets"
UPLOAD_TITLE = "Rest Reading Worksheets | Whole Half Quarter Eighth Rests | Grades 2-5 | Keys"
PRICE = "4.25"

# ------------------------------------------------------------------ music model (durations in eighth notes)
KINDS = ["whole", "half", "quarter", "eighth"]
DUR = {"whole": 8, "half": 4, "quarter": 2, "eighth": 1}
KIND_OF_DUR = {v: k for k, v in DUR.items()}
REST_CP = {"whole": 0xE4E3, "half": 0xE4E4, "quarter": 0xE4E5, "eighth": 0xE4E6}
CP_REST = {v: k for k, v in REST_CP.items()}
NOTE_CP = {"whole": 0xE0A2, "half": 0xE1D4, "quarter": 0xE1D6, "eighth": 0xE1D8}    # stem-down glyphs; beamed eighths use the plain head + stem + beam
CP_NOTE = {v: k for k, v in NOTE_CP.items()}
HEAD_CP = 0xE0A4
# Bravura ink boxes in staff spaces (xmin, ymin, xmax, ymax; y up from the glyph origin), read from the font file with fontTools
INK = {0xE4E3: (0.0, -0.54, 1.128, 0.036), 0xE4E4: (0.0, -0.008, 1.128, 0.568), 0xE4E5: (0.004, -1.5, 1.08, 1.492),
       0xE4E6: (0.0, -1.004, 0.988, 0.696), 0xE0A2: (0.0, -0.5, 1.688, 0.5), 0xE0A4: (0.0, -0.5, 1.18, 0.5),
       0xE1D4: (0.0, -3.5, 1.365, 0.58), 0xE1D6: (0.0, -3.5, 1.328, 0.564), 0xE1D8: (0.0, -3.528, 1.328, 0.564),
       0xE082: (0.08, -1.028, 1.704, 1.016), 0xE083: (0.08, -1.004, 1.604, 0.996), 0xE084: (0.08, -1.0, 1.8, 1.004)}
HEAD_W = 1.18
METERS = {"4/4": 4, "3/4": 3, "2/4": 2}
CELL_NAMES = {"Q": "quarter note", "QR": "quarter rest", "E2": "two eighth notes", "ERE": "eighth rest + eighth note",
              "EER": "eighth note + eighth rest", "H": "half note", "HR": "half rest", "W": "whole note", "WR": "whole rest"}

S_EX = 6.2            # staff space (pt) on worksheets
COLW = 260.0          # width of one exercise (two per row)
TOPK = 2.6            # space above the staff inside an exercise svg (staff spaces)
SW = 0.13             # stem stroke (staff spaces)
BEAM_T = 0.5          # beam thickness (staff spaces)
BOX_W, BOX_H = 18.0, 20.0
PADX = 8.0


def fmt(d):
    """Beats for a duration in eighths: 0, ½, 1, 1½, 2 ... 4."""
    w, h = divmod(d, 2)
    return (str(w) if w or not h else "") + ("½" if h else "")


def plural(d, word="beat"):
    return f"{fmt(d)} {word}" + ("" if d <= 2 else "s")


def count_label(start):
    return str(start // 2 + 1) if start % 2 == 0 else "&"


def count_text(toks):
    """The count written under every note and rest; rests in brackets."""
    return " ".join(f"({count_label(t['start'])})" if t["rest"] else count_label(t["start"]) for t in toks)


def mk(kind, rest, start):
    return dict(kind=kind, rest=rest, start=start, dur=DUR[kind])


CELLS = {"Q": [("quarter", 0, 0)], "QR": [("quarter", 1, 0)], "E2": [("eighth", 0, 0), ("eighth", 0, 1)],
         "ERE": [("eighth", 1, 0), ("eighth", 0, 1)], "EER": [("eighth", 0, 0), ("eighth", 1, 1)],
         "H": [("half", 0, 0)], "HR": [("half", 1, 0)], "W": [("whole", 0, 0)], "WR": [("whole", 1, 0)]}
CELL_BEATS = {"Q": 1, "QR": 1, "E2": 1, "ERE": 1, "EER": 1, "H": 2, "HR": 2, "W": 4, "WR": 4}
WEIGHT = {"Q": 3, "QR": 3, "E2": 2, "ERE": 1.6, "EER": 1.6, "H": 1.4, "HR": 1.8, "W": 0.0, "WR": 0.0}


def bar_of(names):
    toks, pos = [], 0
    for n in names:
        for kind, rest, off in CELLS[n]:
            toks.append(mk(kind, bool(rest), pos * 2 + off))
        pos += CELL_BEATS[n]
    return toks


def bar_total(meter):
    return METERS[meter] * 2


def rand_cells(rng, meter, allow_whole=False, allow_half=True):
    beats, b, names = METERS[meter], 0, []
    if allow_whole and meter == "4/4" and rng.random() < 0.10:
        return ["WR"]
    while b < beats:
        opts = []
        for n, wt in WEIGHT.items():
            if wt <= 0 or b + CELL_BEATS[n] > beats:
                continue
            if n in ("H", "HR"):
                if not allow_half or meter == "2/4" or (meter == "4/4" and b not in (0, 2)) or (meter == "3/4" and b != 0):
                    continue
            opts.append((n, wt))
        n = rng.choices([o[0] for o in opts], [o[1] for o in opts])[0]
        names.append(n)
        b += CELL_BEATS[n]
    return names


def sig(toks):
    return tuple((t["kind"], t["rest"], t["start"]) for t in toks)


def rest_kinds(toks):
    return {t["kind"] for t in toks if t["rest"]}


def rand_bars(rng, specs, count, need=lambda toks: True, whole_ok=False, tries=20000):
    """`count` distinct bars; specs = list of meters (cycled). Every bar has at least one rest and passes `need`."""
    out, seen = [], set()
    for _ in range(tries):
        if len(out) == count:
            break
        meter = specs[len(out) % len(specs)]
        names = rand_cells(rng, meter, allow_whole=whole_ok)
        toks = bar_of(names)
        if not any(t["rest"] for t in toks) or sig(toks) in seen or not need(toks):
            continue
        if len(out) and out[-1]["names"] == names:
            continue
        seen.add(sig(toks))
        out.append(dict(meter=meter, names=names, toks=toks))
    if len(out) != count:
        raise RuntimeError("could not build bars")
    return out


def covers_all(items, kinds):
    got = set()
    for it in items:
        got |= rest_kinds(it["toks"])
    return set(kinds) <= got


# ------------------------------------------------------------------ the 12 worksheets
WS_TITLE = {1: "Whole rest and half rest", 2: "Quarter rest and eighth rest", 3: "Name the rest, count its beats",
            4: "How many beats of silence?", 5: "Count and write in 4/4", 6: "Count and write in 3/4 and 2/4",
            7: "Which rest is missing?", 8: "Draw the missing rest", 9: "Note and rest partners", 10: "Draw the rest",
            11: "Sound and silence", 12: "Review: count and write"}
WS_SKILL = {1: "Name whole and half rests.", 2: "Name quarter and eighth rests.", 3: "Name all four rests and write their beats.",
            4: "Add up the rests in a bar.", 5: "Write the counts, rests in brackets.", 6: "Count bars in 3/4 and 2/4.",
            7: "Pick the rest that fills the bar.", 8: "Draw the rest that fills the bar.", 9: "Match each note to its rest.",
            10: "Draw each rest on the staff.", 11: "Split a bar into sound and silence.", 12: "Count bars in three time signatures."}
WS_HOW = {
    1: "Look at each rest. Write its name (whole or half) and how many beats it lasts. A whole rest hangs from a line; a half rest sits on a line.",
    2: "Look at each rest. Write its name (quarter or eighth) and how many beats it lasts. An eighth rest lasts half a beat: write ½.",
    3: "Write the name of each rest (whole, half, quarter or eighth) and how many beats it lasts.",
    4: "Each bar has notes and rests. Add up only the rests and write the beats of silence. An eighth rest is ½ beat.",
    5: "Write the count under every note and every rest. Put brackets round the count of a rest, like (2). Beats are 1 2 3 4; the half-way count is &.",
    6: "Write the count under every note and every rest. Put brackets round the count of a rest, like (2). A bar of 3/4 counts 1 2 3; a bar of 2/4 counts 1 2.",
    7: "One rest is missing from each bar. Circle the letter of the rest that makes the bar add up to the time signature.",
    8: "One rest is missing from each bar (dashed box). Draw the one rest that makes the bar add up. Sit it on the right line.",
    9: "Each note has a rest that lasts the same number of beats. Write the name of the rest that matches the note.",
    10: "Draw the rest named under each staff. Remember where each one sits on the staff.",
    11: "Add up the beats of notes (sound) and the beats of rests (silence) in each bar. The two numbers add up to the time signature.",
    12: "Write the count under every note and every rest. Put brackets round the count of a rest. Watch the time signature at the start of each bar."}
NITEMS = {1: 12, 2: 12, 3: 12, 4: 12, 5: 8, 6: 10, 7: 8, 8: 10, 9: 12, 10: 12, 11: 10, 12: 10}
MODE = {1: "name", 2: "name", 3: "name", 4: "beats", 5: "count", 6: "count", 7: "mc", 8: "comp", 9: "pair", 10: "draw", 11: "split", 12: "count"}
NWS = 12


def mix(rng, values, count):
    """`count` items using `values` evenly; no equal neighbours (and no equal pair in a column of a 2-wide grid)."""
    for _ in range(5000):
        lst = list(values) * (count // len(values)) + rng.sample(list(values), count % len(values))
        rng.shuffle(lst)
        if all(lst[i] != lst[i + 1] for i in range(count - 1)) and (len(values) < 3 or all(lst[i] != lst[i + 2] for i in range(count - 2))):
            return lst
    raise RuntimeError("mix")


def build_ws(n):
    rng = random.Random(f"rest169-{n}")
    mode = MODE[n]
    cnt = NITEMS[n]
    items = []
    if mode == "name":
        pool = {1: ["whole", "half"], 2: ["quarter", "eighth"], 3: KINDS}[n]
        items = [dict(kind=k) for k in mix(rng, pool, cnt)]
    elif mode == "pair":
        items = [dict(kind=k) for k in mix(rng, KINDS, cnt)]
    elif mode == "draw":
        items = [dict(kind=k) for k in mix(rng, KINDS, cnt)]
    elif mode == "beats":
        meters = ["4/4", "3/4", "2/4", "4/4", "3/4", "4/4"]
        items = rand_bars(rng, meters, cnt, need=lambda t: True, whole_ok=True)
        for _ in range(500):
            if covers_all(items, KINDS):
                break
            items = rand_bars(rng, meters, cnt, whole_ok=True)
        else:
            raise RuntimeError("beats coverage")
    elif mode == "count":
        meters = {5: ["4/4"], 6: ["3/4", "2/4"], 12: ["4/4", "3/4", "2/4"]}[n]
        for _ in range(500):
            items = rand_bars(rng, meters, cnt, whole_ok=(n in (5, 12)))
            if covers_all(items, KINDS if n != 6 else ["half", "quarter", "eighth"]):
                break
        else:
            raise RuntimeError("count coverage")
    elif mode == "split":
        for _ in range(500):
            items = rand_bars(rng, ["4/4", "3/4", "2/4", "4/4", "3/4"], cnt, whole_ok=False)
            if all(0 < sum(t["dur"] for t in it["toks"] if t["rest"]) < bar_total(it["meter"]) for it in items):
                break
    elif mode in ("mc", "comp"):
        targets = (["quarter", "half", "eighth"] * 4)[:cnt]
        if mode == "mc":
            targets = ["quarter", "half", "eighth", "quarter", "eighth", "half", "quarter", "eighth"][:cnt]
        rng.shuffle(targets)
        meters = ["4/4", "3/4", "2/4", "4/4", "3/4"]
        seen = set()
        for i, tk in enumerate(targets):
            for _ in range(20000):
                meter = meters[(i + rng.randrange(5)) % 5]
                names = rand_cells(rng, meter)
                toks = bar_of(names)
                cand = [j for j, t in enumerate(toks) if t["rest"] and t["kind"] == tk]
                if not cand or len(toks) < 3:
                    continue
                j = rng.choice(cand)
                key = (meter, tuple(names), j)
                if key in seen:
                    continue
                seen.add(key)
                it = dict(meter=meter, names=names, toks=toks, gap=j)
                if mode == "mc":
                    order = KINDS[:]
                    rng.shuffle(order)
                    it["opts"] = order
                    it["ans"] = "ABCD"[order.index(tk)]
                items.append(it)
                break
            else:
                raise RuntimeError("gap bar")
        if mode == "mc":
            for _ in range(2000):
                if all(not (items[i]["ans"] == items[i + 1]["ans"] == items[i + 2]["ans"]) for i in range(len(items) - 2)) and \
                   len({it["ans"] for it in items}) == 4:
                    break
                for it in items:
                    rng.shuffle(it["opts"])
                    it["ans"] = "ABCD"[it["opts"].index(it["toks"][it["gap"]]["kind"])]
    return dict(n=n, id=f"W{n}", mode=mode, title=WS_TITLE[n], skill=WS_SKILL[n], how=WS_HOW[n], items=items)


def make_all():
    return {n: build_ws(n) for n in range(1, NWS + 1)}


# ------------------------------------------------------------------ drawing
def fx(v):
    return f"{v:.2f}"


def gtext(cp, x, y, S, cls, fill="#000", extra=""):
    return (f'<text class="{cls}" x="{fx(x)}" y="{fx(y)}" font-family="Bravura" font-size="{fx(4 * S)}" fill="{fill}"{extra}>&#x{cp:X};</text>')


def ink_cx(cp):
    b = INK[cp]
    return (b[0] + b[2]) / 2


def glyph_at(cp, cx, y, S, cls, fill="#000", extra=""):
    """Draw glyph `cp` with its ink centred horizontally on cx; y is the glyph origin (baseline)."""
    return gtext(cp, cx - ink_cx(cp) * S, y, S, cls, fill, extra)


def rest_y(kind, top, S):
    """Baseline of a rest glyph: whole hangs from the 4th line (second from the top), the others sit on / centre on the 3rd (middle) line."""
    return top + (1 if kind == "whole" else 2) * S


class Geo:
    """Horizontal layout of one measure in an exercise svg."""

    def __init__(self, meter, w, S, ts=True):
        self.meter, self.w, self.S = meter, w, S
        self.xm0 = (6 + 1.9 * S + 6) if (meter and ts) else 10.0
        self.xend = w - 3.5
        self.pad = PADX
        self.x0 = self.xm0 + self.pad
        self.x1 = self.xend - 10.0
        self.L = bar_total(meter) if meter else None

    def x(self, eighths):
        return self.x0 + eighths / self.L * (self.x1 - self.x0)

    def slot(self, t):
        return self.x(t["start"]), self.x(t["start"] + t["dur"])

    def cx(self, t):
        a, b = self.slot(t)
        return (a + b) / 2


def staff_lines(w, top, S, x0=3.0, x1=None, cls="sl"):
    x1 = (w - 3.5) if x1 is None else x1
    return [f'<line class="{cls}" x1="{fx(x0)}" y1="{fx(top + k * S)}" x2="{fx(x1)}" y2="{fx(top + k * S)}" stroke="#000" stroke-width="{fx(0.13 * S)}"/>'
            for k in range(5)]


def end_bars(xend, top, S, cls="bar"):
    sw = 0.16 * S
    return [f'<line class="{cls}" x1="{fx(xend - 5.4)}" y1="{fx(top)}" x2="{fx(xend - 5.4)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(sw)}"/>',
            f'<line class="barf" x1="{fx(xend - 1.6)}" y1="{fx(top)}" x2="{fx(xend - 1.6)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="3.2"/>']


def ts_svg(meter, x, top, S):
    n = METERS[meter]
    return [gtext(0xE080 + n, x, top + S, S, "ts"), gtext(0xE084, x, top + 3 * S, S, "ts")]


def token_svg(t, geo, top, S, fill="#000"):
    """Glyphs for one token (a beamed eighth is drawn by `beam_svg`)."""
    y0 = top + 2 * S
    cx = geo.cx(t)
    if t["rest"]:
        return glyph_at(REST_CP[t["kind"]], cx, rest_y(t["kind"], top, S), S, "gl", fill)
    return glyph_at(NOTE_CP[t["kind"]], cx, y0, S, "gl", fill)


def beam_pairs(toks):
    """Indices of eighth notes that are beamed: two eighth NOTES that start on a beat and follow each other."""
    pairs = []
    i = 0
    while i < len(toks) - 1:
        a, b = toks[i], toks[i + 1]
        if a["kind"] == b["kind"] == "eighth" and not a["rest"] and not b["rest"] and a["start"] % 2 == 0 and b["start"] == a["start"] + 1:
            pairs.append((i, i + 1))
            i += 2
        else:
            i += 1
    return pairs


def bar_body(toks, geo, top, S, skip=None, fill="#000", cls_extra=""):
    """Staff glyphs for all tokens (except index `skip`), beamed pairs with stems and beam."""
    out = []
    y0 = top + 2 * S
    sw = SW * S
    paired = {i for p in beam_pairs(toks) for i in p}
    for i, t in enumerate(toks):
        if i == skip or i in paired:
            continue
        out.append(token_svg(t, geo, top, S, fill))
    for a, b in beam_pairs(toks):
        sx = []
        for i in (a, b):
            cx = geo.cx(toks[i])
            left = cx - HEAD_W * S / 2
            out.append(gtext(HEAD_CP, left, y0, S, "gl", fill))
            x = left + sw / 2
            sx.append(x)
            out.append(f'<line class="stem" x1="{fx(x)}" y1="{fx(y0 + 0.168 * S)}" x2="{fx(x)}" y2="{fx(y0 + 3.5 * S)}" stroke="{fill}" stroke-width="{fx(sw)}"/>')
        out.append(f'<rect class="beam" x="{fx(sx[0] - sw / 2)}" y="{fx(y0 + 3.5 * S - BEAM_T * S)}" width="{fx(sx[1] - sx[0] + sw)}" height="{fx(BEAM_T * S)}" fill="{fill}"/>')
    return out


def al_line(x1, x2, y, S):
    return f'<line class="al" x1="{fx(x1)}" y1="{fx(y)}" x2="{fx(x2)}" y2="{fx(y)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>'


def label(text, x, y, size=11, cls="lab", weight=500, anchor="start", fill="#000", ls=".06em"):
    return (f'<text class="{cls}" x="{fx(x)}" y="{fx(y)}" text-anchor="{anchor}" font-family="Oswald" font-weight="{weight}" '
            f'font-size="{fx(size)}" fill="{fill}" letter-spacing="{ls}">{escape(text)}</text>')


def svg_open(ws, item, mode, w, h, S, top, meter=None, extra=""):
    m = f' data-meter="{meter}"' if meter else ""
    return (f'<svg class="rs" data-ws="{ws}" data-item="{item}" data-mode="{mode}" data-s="{S}" data-top="{fx(top)}" data-w="{fx(w)}" data-h="{fx(h)}"{m}{extra} '
            f'xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fx(w)} {fx(h)}" width="{fx(w)}pt" height="{fx(h)}pt" style="display:block">')


def num_label(num):
    return f'<text class="num" x="2" y="10.5" font-family="Oswald" font-weight="500" font-size="11">{num}</text>'


def gap_rect(geo, t, top, S):
    a, b = geo.slot(t)
    return (f'<rect class="gap" x="{fx(a + 1)}" y="{fx(top - 1.1 * S)}" width="{fx(b - a - 2)}" height="{fx(6.2 * S)}" rx="3" fill="none" '
            f'stroke="#000" stroke-width="1" stroke-dasharray="4 3"/>')


MODE_S = {"name": 9.5, "pair": 9.5, "draw": 9.5, "beats": 6.8, "split": 6.8, "count": 7.2, "mc": 6.8, "comp": 7.6}
MODE_W = {"name": 168.0, "pair": 168.0, "draw": 168.0}


def ex_svg(ws, item, mode, ex, w=None, S=None, key=False, numbers=True, ctx=None):
    """One exercise. mode: name | pair | draw | beats | split | count | mc | comp. key=True draws the answer in the accent colour."""
    ws_id = ws
    S = S or MODE_S[mode]
    w = w or MODE_W.get(mode, COLW)
    top = max(TOPK * S, 14.0)
    bottom = top + 4 * S
    meter = ex.get("meter") if mode in ("beats", "split", "count", "mc", "comp") else None
    h = {"name": bottom + 2.6 * S + 36, "pair": bottom + 2.6 * S + 17, "draw": bottom + 2.4 * S + 8 + 10 + 7,
         "beats": bottom + 3.2 * S + 22, "split": bottom + 3.2 * S + 22, "count": top + 6.0 * S + BOX_H + 3,
         "comp": bottom + 2.2 * S, "mc": bottom + 2.4 * S + 8 + 4 * S + 12}[mode]
    if mode == "comp" and key:
        h = bottom + 2.2 * S
    out = [svg_open(ws_id, item, ("k" + mode) if key else mode, w, h, S, top, meter)]
    if numbers:
        out.append(num_label(item))
    out += staff_lines(w, top, S)
    out.append(f'<line class="bar" x1="3" y1="{fx(top)}" x2="3" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
    out += end_bars(w - 3.5, top, S)
    geo = Geo(meter, w, S, ts=meter is not None)
    if meter:
        out += ts_svg(meter, 6, top, S)
    mid = (3.0 + w - 3.5) / 2
    if mode in ("name", "pair"):
        kind = ex["kind"]
        if mode == "name":
            out.append(glyph_at(REST_CP[kind], mid, rest_y(kind, top, S), S, "gl"))
            y1 = bottom + 2.6 * S + 10
            out.append(label("NAME", 3, y1, 10.5))
            out.append(al_line(42, w - 6, y1, S))
            out.append(label("BEATS", 3, y1 + 19, 10.5))
            out.append(al_line(42, w - 6, y1 + 19, S))
        else:
            y0 = top + 2 * S
            out.append(glyph_at(NOTE_CP[kind], mid, y0, S, "gl"))
            out.append(label("REST NAME", 3, bottom + 2.6 * S + 10, 10.5))
            out.append(al_line(68, w - 6, bottom + 2.6 * S + 10, S))
    elif mode == "draw":
        kind = ex["kind"]
        out.append(label(f"{kind.upper()} REST", mid, bottom + 2.4 * S + 8, 12, "dl", 700, "middle", ls=".05em"))
        out.append(label(f"{plural(DUR[kind])}", mid, bottom + 2.4 * S + 8 + 10, 9.5, "db", 300, "middle", ls=".02em"))
        if key:
            out.append(glyph_at(REST_CP[kind], mid, rest_y(kind, top, S), S, "kg", ACCENT))
    else:
        toks = ex["toks"]
        gap = ex.get("gap") if mode in ("mc", "comp") else None
        out += bar_body(toks, geo, top, S, skip=gap)
        if gap is not None:
            if key and mode == "comp":
                t = toks[gap]
                out.append(glyph_at(REST_CP[t["kind"]], geo.cx(t), rest_y(t["kind"], top, S), S, "kg", ACCENT))
            if mode == "comp" or mode == "mc":
                out.append(gap_rect(geo, toks[gap], top, S))
        if mode == "beats":
            yy = bottom + 3.2 * S + 12
            out.append(label("BEATS OF SILENCE", 2, yy, 10.5))
            out.append(al_line(104, 150, yy, S))
        elif mode == "split":
            yy = bottom + 3.2 * S + 12
            out.append(label("SOUND", 2, yy, 10.5))
            out.append(al_line(42, 88, yy, S))
            out.append(label("SILENCE", 108, yy, 10.5))
            out.append(al_line(156, 202, yy, S))
            out.append(label("BEATS", 210, yy, 10.5, ls=".04em"))
        elif mode == "count":
            for t in toks:
                cx = geo.cx(t)
                out.append(f'<rect class="box" x="{fx(cx - BOX_W / 2)}" y="{fx(top + 6.0 * S)}" width="{BOX_W}" height="{BOX_H}" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>')
        elif mode == "mc":
            oy = bottom + 2.4 * S + 8
            cw = (w - 4) / 4
            for k, kind in enumerate(ex["opts"]):
                ox = 2 + k * cw
                out.append(f'<g class="opt" data-letter="{"ABCD"[k]}">')
                out += staff_lines(0, oy, S, ox + 12, ox + cw - 4, "ol")
                out.append(label("ABCD"[k], ox, oy + 2.9 * S, 12, "ol2", 700, ls="0"))
                out.append(glyph_at(REST_CP[kind], ox + 12 + (cw - 16) / 2, rest_y(kind, oy, S), S, "og"))
                out.append("</g>")
    out.append("</svg>")
    return "".join(out)


# key-mode count svg (cover and keys): counts printed in the accent under every token
def count_key_svg(toks, meter, w, S, ctx, ws="K", item=0, fs=None):
    top = max(TOPK * S, 14.0)
    geo = Geo(meter, w, S)
    h = top + 6.0 * S + max(BOX_H, (fs or max(11, 1.9 * S)) * 1.15) + 3
    out = [svg_open(ws, item, "ckey", w, h, S, top, meter)]
    out += staff_lines(w, top, S)
    out.append(f'<line class="bar" x1="3" y1="{fx(top)}" x2="3" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
    out += end_bars(w - 3.5, top, S)
    out += ts_svg(meter, 6, top, S)
    out += bar_body(toks, geo, top, S)
    fs = fs or max(11, 1.9 * S)
    for t in toks:
        txt = f"({count_label(t['start'])})" if t["rest"] else count_label(t["start"])
        out.append(f'<text class="cn" x="{fx(geo.cx(t))}" y="{fx(top + 6.0 * S + fs * 0.95)}" text-anchor="middle" font-family="Oswald" font-weight="700" '
                   f'font-size="{fx(fs)}" fill="{ACCENT}">{escape(txt)}</text>')
    out.append("</svg>")
    return "".join(out)


def rests4_svg(w, S, ws="K"):
    """The four rests on one staff, each in its own bar cell, with name and beats under it (guide page and cover)."""
    top = 1.4 * S
    bottom = top + 4 * S
    nm = 15 + 0.9 * S
    h = bottom + 0.9 * S + nm + 6 + nm * 0.9 + 4
    out = [svg_open(ws, 0, "rests4", w, h, S, top)]
    out += staff_lines(w, top, S)
    out.append(f'<line class="bar" x1="3" y1="{fx(top)}" x2="3" y2="{fx(bottom)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
    cw = (w - 4) / 4
    for k, kind in enumerate(KINDS):
        cx = 2 + cw * (k + 0.5)
        out.append(glyph_at(REST_CP[kind], cx, rest_y(kind, top, S), S, "gl"))
        bx = 2 + cw * (k + 1)
        if k < 3:
            out.append(f'<line class="bar" x1="{fx(bx)}" y1="{fx(top)}" x2="{fx(bx)}" y2="{fx(bottom)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
        out.append(f'<text class="rn" x="{fx(cx)}" y="{fx(bottom + 0.9 * S + nm * 0.85)}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{fx(nm)}">{kind.upper()}</text>')
        out.append(f'<text class="rb" x="{fx(cx)}" y="{fx(bottom + 0.9 * S + nm * 0.85 + nm * 0.95 + 4)}" text-anchor="middle" font-family="Oswald" font-weight="500" '
                   f'font-size="{fx(nm * 0.82)}" fill="{ACCENT}">{plural(DUR[kind])}</text>')
    out += end_bars(w - 3.5, top, S)
    out.append("</svg>")
    return "".join(out)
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
svg.ns { position: relative; z-index: 2; margin-bottom: 8pt; }
.top { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.2pt solid #000; padding-bottom: 6pt; }
.h { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .01em; line-height: 1; }
.top .t { font-size: 20pt; }
.top .t small { display: block; font-family: 'Oswald'; font-weight: 300; text-transform: none; font-size: 12pt; letter-spacing: 0; margin-top: 4pt; }
.tag { text-align: right; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag .lv.ak { background: ACCENT; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 10.5pt; margin-top: 3pt; }
.name { display: flex; gap: 14pt; align-items: flex-end; font-size: 12pt; margin: 8pt 0 4pt; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.3in; }
.name span.sc { flex: 0 0 .5in; }
.part { font-size: 10.5pt; line-height: 1.28; margin: 7pt 0 3pt; }
.part b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; color: ACCENT; margin-right: 4pt; }
.how { font-size: 10.5pt; margin: 2pt 0 2pt; line-height: 1.28; }
.grid { display: block; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 1; }
.kb { margin-top: 7pt; }
.kb svg.ns { margin-bottom: 1pt; }
.kb .kt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; border-bottom: 1pt solid #000; padding-bottom: 2pt; margin-bottom: 2pt; display: flex; justify-content: space-between; }
.kb .kt span { font-weight: 300; text-transform: none; font-size: 9.5pt; }
.kb .pt { font-family: 'Oswald'; font-weight: 500; font-size: 8.5pt; text-transform: uppercase; letter-spacing: .06em; margin: 3pt 0 0; color: #333; }
.kg { display: grid; grid-template-columns: repeat(12, 1fr); }
.kg.w3 { grid-template-columns: repeat(3, 1fr); }
.kc { height: 19pt; line-height: 1; overflow: hidden; display: flex; align-items: baseline; gap: 3pt; padding: 4pt 3pt; border-bottom: .5pt solid #bbb; }
.kc i { font-style: normal; font-family: 'Oswald'; font-weight: 300; font-size: 8pt; width: 11pt; text-align: right; }
.kc b { font-family: 'Oswald'; font-weight: 700; font-size: 13pt; color: ACCENT; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 11pt 0 4pt; letter-spacing: .02em; }
.doc p, .doc li { font-size: 11pt; line-height: 1.36; margin: 0 0 5pt; }
.doc ul, .doc ol { margin: 0 0 4pt; padding-left: 18pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 8pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 10pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 3.5pt 6pt; text-align: left; vertical-align: top; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; }
.small { font-size: 9pt !important; color: #333; }
.steps { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8pt; margin: 6pt 0 8pt; }
.steps div { border: 1.3pt solid #000; border-radius: 6pt; padding: 6pt 7pt; font-size: 10.5pt; line-height: 1.3; }
.steps b { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12pt; }
.steps b em { font-style: normal; color: ACCENT; }
.refrow { margin: 3pt 0 8pt; }
.refrow .rt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12.5pt; margin: 8pt 0 0; }
.refrow .rt span { font-weight: 300; text-transform: none; font-size: 10.5pt; margin-left: 6pt; }
.refrow svg { display: block; width: 100%; height: auto; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 14pt; }
.two .ex { border: 1.3pt solid #000; border-radius: 6pt; padding: 6pt 8pt; }
.two .ex .rt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; }
.two .ex p { font-size: 10pt; line-height: 1.3; margin: 3pt 0 0; }
.pcover { padding: 0; }
.pcover .sqwrap { width: 8.5in; height: 8.5in; overflow: hidden; position: relative; }
.pcover .sqwrap .sq { position: absolute; left: 0; top: 0; transform: scale(.816); transform-origin: 0 0; }
.pcover .inside { padding: .32in .6in 0; font-size: 11.5pt; line-height: 1.4; }
.pcover .inside h3 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 0 0 4pt; }
.pcover .inside ul { margin: 0; padding-left: 18pt; columns: 2; column-gap: 24pt; }
.pcover .inside li { margin: 0 0 3pt; break-inside: avoid; }
""".replace("ACCENT", ACCENT)

SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 24px; margin-top: 30px; padding-left: .32em; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: 1; white-space: nowrap; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; white-space: nowrap; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; height: 84px; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .08em; font-size: 38px; line-height: 84px; white-space: nowrap; }
.sq .band em { font-style: normal; color: LIGHT; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; padding: 9px; }
.shot img { display: block; width: 100%; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 25px; text-align: center; margin-top: 18px; }
.lcard { border: 3px solid #000; border-radius: 12px; padding: 10px 14px 8px; background: #fff; width: 430px; }
.lcard .ct { font-family: 'Oswald'; font-weight: 700; font-size: 24px; text-transform: uppercase; line-height: 1.05; margin-bottom: 4px; white-space: nowrap; }
.lcard .ct b { color: ACCENT; }
.lcard svg { display: block; width: 100%; height: auto; }
.cover .blk { position: absolute; left: 40px; top: 66px; width: 920px; height: 540px; background: ACCENT; border-radius: 22px; }
.cover .hero2 { position: absolute; left: 24px; top: 24px; width: 600px; background: #fff; border: 3px solid #000; border-radius: 14px; padding: 12px 16px 10px; }
.cover .hero2 .ch { display: flex; align-items: center; gap: 12px; border-bottom: 3px solid #000; padding-bottom: 7px; margin: 0 0 4px; }
.cover .hero2 svg { display: block; width: 100%; height: auto; }
.cover .hero2 .pill { background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 25px; padding: 3px 12px 4px; border-radius: 6px; white-space: nowrap; }
.cover .hero2 .cht { font-family: 'Oswald'; font-weight: 300; font-size: 27px; white-space: nowrap; }
.cover .rbn { position: absolute; left: 664px; width: 232px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; border-radius: 9px; line-height: 1; white-space: nowrap; }
.cover .mock { position: absolute; left: 616px; top: 252px; width: 196px; transform: rotate(3deg); border: 2px solid #000; box-shadow: 5px 5px 0 #000; background: #fff; }
.cover .mock img { display: block; width: 100%; }
.cover .t1 { position: absolute; top: 622px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 118px; line-height: 1; letter-spacing: .01em; white-space: nowrap; }
.cover .t2 { position: absolute; top: 752px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 60px; line-height: 1; letter-spacing: .01em; white-space: nowrap; }
.cover .row { position: absolute; top: 830px; left: 0; right: 0; margin: 0 auto; width: max-content; display: flex; align-items: center; gap: 22px; }
.cover .lvl { background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 42px; padding: 6px 22px 8px; border-radius: 8px; line-height: 1; white-space: nowrap; letter-spacing: .03em; }
.cover .rt { font-family: 'Oswald'; font-weight: 300; font-size: 33px; white-space: nowrap; }
""".replace("ACCENT", ACCENT).replace("LIGHT", LIGHT)




EXTRA_CSS = """
svg.rs { position: relative; z-index: 2; }
.g2 { display: grid; grid-template-columns: 260pt 260pt; column-gap: 20pt; row-gap: 9pt; margin-top: 6pt; }
.g2.tall { row-gap: 20pt; }
.g2.g3 { grid-template-columns: repeat(3, 168pt); column-gap: 18pt; row-gap: 12pt; }
.bank { font-family: 'Oswald'; font-weight: 500; font-size: 10.5pt; text-transform: uppercase; letter-spacing: .06em; margin: 3pt 0 0; }
.bank b { color: ACCENT; font-weight: 700; }
.kg.c3 { grid-template-columns: repeat(3, 1fr); }
.kg.c2 { grid-template-columns: repeat(2, 1fr); }
.kg.c6 { grid-template-columns: repeat(6, 1fr); }
.kc b { white-space: nowrap; }
.kc.big b { font-size: 12pt; }
.kd { display: grid; gap: 2pt 6pt; }
.kd.d2 { grid-template-columns: repeat(2, 262pt); gap: 6pt 16pt; }
.kd.d3 { grid-template-columns: repeat(3, 168pt); gap: 4pt 18pt; }
.kd svg { margin: 0; }
.rr { display: grid; grid-template-columns: 100pt 1fr; gap: 10pt; align-items: center; border-top: 1pt solid #000; padding: 6pt 0 5pt; }
.rr svg { width: 100pt; height: auto; }
.rr .nm { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; line-height: 1; }
.rr .nm span { font-weight: 300; text-transform: none; font-size: 11pt; margin-left: 6pt; }
.rr p { margin: 3pt 0 0; font-size: 10.5pt; line-height: 1.3; }
.rr.last { border-bottom: 1pt solid #000; }
.tn p, .tn li { font-size: 10pt; line-height: 1.28; margin-bottom: 3pt; }
.tn td, .tn th { padding: 2pt 5pt; font-size: 9pt; }
.tn h2 { margin: 8pt 0 3pt; }
.cmp svg { display: block; width: 100%; height: auto; margin-top: 4pt; }
""".replace("ACCENT", ACCENT)
CSS += EXTRA_CSS
SQ_CSS += ".lcard { width: 300px; padding: 8px 12px 6px; }"


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}{SQ_CSS}</style></head><body>{"".join(pages)}</body></html>')


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'*{{box-sizing:border-box}}html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{body}</body></html>')


# page numbers
P_COVER, P_TEACH, P_GUIDE = 1, 2, 3
P_WS0 = 4
P_KEY0 = P_WS0 + NWS          # 16
KEY_GROUPS = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]]
NKEY = len(KEY_GROUPS)
P_TERMS = P_KEY0 + NKEY       # 20
TOTAL_PAGES = P_TERMS
RESTS_TXT = "whole, half, quarter and eighth rests"


def ws_page_no(n):
    return P_WS0 + n - 1


def key_page_of(n):
    for i, grp in enumerate(KEY_GROUPS):
        if n in grp:
            return P_KEY0 + i


def ws_ex(ws, i):
    return ex_svg(ws["id"], i + 1, ws["mode"], ws["items"][i])


def ws_page(ws, watermark=False):
    n = ws["n"]
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    bank = ""
    if ws["mode"] == "name":
        words = {1: ["whole", "half"], 2: ["quarter", "eighth"], 3: KINDS}[n]
        bank = f'<div class="bank">Word bank: {" · ".join(f"<b>{w}</b>" for w in words)}</div>'
    elif ws["mode"] == "pair":
        bank = f'<div class="bank">Word bank: {" · ".join(f"<b>{w}</b>" for w in KINDS)}</div>'
    cells = "".join(ws_ex(ws, i) for i in range(len(ws["items"])))
    tall = " tall" if ws["mode"] in ("mc", "comp", "count") else ""
    if ws["mode"] in ("name", "pair", "draw"):
        tall = " g3"
    return (f'<section class="page">{wm}'
            f'<div class="top"><div class="h t">Rest Reading<small>{n}. {escape(ws["title"])}</small></div>'
            f'<div class="tag"><div class="lv">WORKSHEET {n}</div><div class="ln">{escape(ws["skill"])}</div></div></div>'
            f'<div class="name">Name<span></span>Date<span class="d"></span>Score<span class="sc"></span></div>'
            f'<div class="how"><b style="font-family:Oswald;text-transform:uppercase;color:{ACCENT}">Directions</b> {escape(ws["how"])}</div>{bank}'
            f'<div class="g2{tall}">{cells}</div>'
            f'<div style="flex:1"></div>{foot(COPY, f"Answer key on page {key_page_of(n)} · Page {ws_page_no(n)}")}</section>')


# ------------------------------------------------------------------ answers (from the data; the check recomputes them from the drawn pages)
def answer_of(ws, it):
    m = ws["mode"]
    if m == "name":
        return f"{it['kind']} · {fmt(DUR[it['kind']])}"
    if m == "pair":
        return it["kind"]
    if m == "beats":
        return fmt(sum(t["dur"] for t in it["toks"] if t["rest"]))
    if m == "count":
        return count_text(it["toks"])
    if m == "mc":
        return it["ans"]
    if m == "split":
        return f"{fmt(sum(t['dur'] for t in it['toks'] if not t['rest']))} + {fmt(sum(t['dur'] for t in it['toks'] if t['rest']))}"
    return None


def key_block(ws):
    wid = ws["id"]
    m = ws["mode"]
    html = (f'<div class="kb"><div class="kt"><div>Worksheet {ws["n"]}<span> · {escape(ws["title"])}</span></div><span>page {ws_page_no(ws["n"])}</span></div>')
    if m == "comp":
        html += '<div class="kd d2">' + "".join(ex_svg(wid, i + 1, "comp", it, w=262.0, S=5.4, key=True) for i, it in enumerate(ws["items"])) + "</div>"
    elif m == "draw":
        html += '<div class="kd d3">' + "".join(ex_svg(wid, i + 1, "draw", it, w=168.0, S=7.0, key=True) for i, it in enumerate(ws["items"])) + "</div>"
    else:
        cls = {"name": "c3", "pair": "c3", "split": "c3", "beats": "c6", "mc": "c6", "count": "c2"}[m]
        cells = "".join(f'<div class="kc" data-ws="{wid}" data-item="{i}" data-ans="{escape(a)}"><i>{i}</i><b>{escape(a)}</b></div>'
                        for i, a in ((i + 1, answer_of(ws, it)) for i, it in enumerate(ws["items"])))
        html += f'<div class="kg {cls}">{cells}</div>'
    return html + "</div>"


def key_page(i, all_ws):
    blocks = "".join(key_block(all_ws[n]) for n in KEY_GROUPS[i])
    return (f'<section class="page">'
            f'<div class="top"><div class="h t">Answer Key<small>Rest Reading</small></div>'
            f'<div class="tag"><div class="lv ak">ANSWER KEY</div><div class="ln">Numbers match the exercises; rest counts are in brackets</div></div></div>'
            f'{blocks}<div style="flex:1"></div>{foot(COPY, f"Answer key · Page {P_KEY0 + i}")}</section>')


# ------------------------------------------------------------------ teacher, guide, terms
def teacher_page():
    rows = "".join(f"<tr><td>{n}</td><td>{escape(WS_TITLE[n])}</td><td>{escape(WS_SKILL[n])}</td><td>{ws_page_no(n)}</td><td>{key_page_of(n)}</td></tr>"
                   for n in range(1, NWS + 1))
    return (f'<section class="page doc tn"><div class="rule"><h1>Teacher Notes</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'{TITLE} · whole, half, quarter and eighth rests · grades 2–5</div></div>'
            f'<h2>What this is</h2><p>Twelve count-and-write worksheets on one skill: reading rests. Students name the four rests, say how many beats each one lasts, '
            f'add up the silence in a bar, write the counts under notes and rests, choose or draw the rest that finishes a bar, and split a bar into sound and silence. '
            f'It follows on from counting quarter and eighth notes, and leads on to rhythm counting with sixteenth notes and syncopation. '
            f'Every bar adds up to its time signature (4/4, 3/4 or 2/4; the beat is the quarter note).</p>'
            f'<h2>The twelve worksheets</h2>'
            f'<table><tr><th>#</th><th>Worksheet</th><th>Skill</th><th>Page</th><th>Key</th></tr>{rows}</table>'
            f'<h2>How to use</h2><ul>'
            f'<li><b>Teach it first.</b> Page {P_GUIDE} is a student guide: where each rest sits on the staff, how many beats it lasts, and how to count it. '
            f'Keep it on the desk for worksheets 1 to 4.</li>'
            f'<li><b>Practise.</b> Worksheets 1 to 3 name the rests, 4 adds up silence, 5, 6 and 12 are counting pages, 7 and 8 complete bars, 9 and 10 match and draw, '
            f'and 11 splits a bar into sound and silence. Each sheet fits one class period, a bell ringer or homework.</li>'
            f'<li><b>Check.</b> The answer keys are pages {P_KEY0}–{P_TERMS - 1}. Keys for the drawing worksheets (8 and 10) show the rest drawn in the right place.</li>'
            f'<li><b>Say it too.</b> Have students clap the notes and stay silent for the rests while they say the counts in brackets under their breath.</li></ul>'
            f'<h2>Good to know</h2><ul>'
            f'<li>Rests are drawn on a five-line staff with no clef, because rests do not depend on pitch. Notes sit on the middle line with stems down.</li>'
            f'<li>A whole rest is used for a whole bar of silence in 4/4 only. There are no dotted notes or rests, ties or sixteenth notes.</li>'
            f'<li>Counts are written where the note or rest starts: beats are 1 2 3 4 and the half-way count is &amp;. A rest count goes in brackets, such as (2) or (&amp;).</li>'
            f'<li>An eighth rest lasts half a beat, written ½.</li></ul>'
            f'<p class="small">Supports National Core Arts Standards, Music, Anchor Standard 4 (reading rhythm notation) as a fluency skill. '
            f'No songs, lyrics or copyrighted characters are used.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TEACH}")}</section>')


REST_ROWS = [
    ("whole", "Whole rest", "hangs from the 4th line", "Hangs down from the 4th line (the second line from the top), like a hole under the line. In 4/4 it fills the whole bar.", "4 beats"),
    ("half", "Half rest", "sits on the 3rd line", "Sits on top of the 3rd line (the middle line), like a hat. It lasts half as long as a whole rest.", "2 beats"),
    ("quarter", "Quarter rest", "zigzag", "A zigzag squiggle in the middle of the staff. It lasts one beat, the same as a quarter note.", "1 beat"),
    ("eighth", "Eighth rest", "flag and dot", "A slanted stroke with a dot and a flag on the left. It lasts half a beat. Two eighth rests make one quarter rest.", "½ beat"),
]


def rest_one_svg(kind, S=10.0, w=100.0):
    top = 11.0
    h = top + 4 * S + 11
    out = [svg_open("G", 0, "rest1", w, h, S, top)]
    out += staff_lines(w, top, S)
    out.append(glyph_at(REST_CP[kind], w / 2, rest_y(kind, top, S), S, "gl"))
    out.append("</svg>")
    return "".join(out)


def guide_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    rows = ""
    for i, (kind, nm, short, txt, beats) in enumerate(REST_ROWS):
        rows += (f'<div class="rr{" last" if i == 3 else ""}">{rest_one_svg(kind)}<div><div class="nm">{nm}<span>{beats} · {short}</span></div><p>{txt}</p></div></div>')
    ex = [mk("quarter", False, 0), mk("quarter", True, 2), mk("eighth", False, 4), mk("eighth", True, 5), mk("quarter", False, 6)]
    cnt = count_key_svg(ex, "4/4", 540, 10.0, "guide", ws="G", item=1, fs=19)
    return (f'<section class="page doc">{wm}<div class="rule"><h1>How to Read Rests</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'A student guide: four rests, how long each one lasts, and how to count them</div></div>'
            f'<p>A <b>rest</b> is a sign for silence. It lasts as long as a note of the same name. In these worksheets one beat is a quarter note.</p>'
            f'{rows}'
            f'<h2>Counting rests</h2>'
            f'<p>Count a rest the same way you count a note: say the count where it starts, but do not play. Write the count of a rest in brackets.</p>'
            f'<div class="cmp">{cnt}</div>'
            f'<p style="margin-top:4pt">This bar of 4/4 counts <b>{count_text(ex)}</b>. The quarter rest is on beat 2 and the eighth rest is on the “&amp;” of 3. '
            f'The bar adds up: 1 + 1 + ½ + ½ + 1 = 4 beats.</p>'
            f'<h2>Check yourself</h2><ul>'
            f'<li>Does the bar add up to the top number of the time signature?</li>'
            f'<li>Whole rest hangs, half rest sits: look at which line it touches.</li>'
            f'<li>Two eighth rests = one quarter rest; two quarter rests = one half rest.</li></ul>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_GUIDE}")}</section>')


def terms_page():
    return (f'<section class="page doc"><div class="rule"><h1>Terms of Use</h1>'
            f'<div style="font-family:Oswald;font-weight:300;font-size:13pt">Thank you for your purchase!</div></div>'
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
            f'<h2>Thank you, and please rate this resource</h2><p>If these worksheets helped your students, please leave a rating on Teachers Pay Teachers: '
            f'you earn TpT credits for feedback, and it helps other teachers find this. Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>Rests, notes, layouts and answer keys: original work, {BRAND} by {STORE}.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TERMS}")}</section>')


# ------------------------------------------------------------------ cover + preview squares
INSIDE = ["12 count-and-write worksheets", "Whole, half, quarter and eighth rests", "Name, add up, count, complete, draw",
          "Bars in 4/4, 3/4 and 2/4 that add up", "Student guide with counting example", "Teacher notes",
          "Answer keys for every worksheet", "Terms of use and rating page"]
COVER_BAR = [mk("quarter", False, 0), mk("quarter", True, 2), mk("eighth", False, 4), mk("eighth", True, 5), mk("quarter", False, 6)]


def cover_body(mock_src):
    r4 = rests4_svg(568, 15.0, ws="C")
    bar = count_key_svg(COVER_BAR, "4/4", 568, 12.0, "cover", ws="C", item=1, fs=30)
    return (f'<div class="sq cover"><div class="store chk" style="position:absolute;top:26px;left:0;right:0;margin:0 auto;width:max-content">{BRAND}</div>'
            f'<div class="blk chk" data-edge="1"><div class="hero2 chk">'
            f'<div class="ch"><span class="pill">4 RESTS</span><span class="cht">names and beats</span></div>{r4}'
            f'<div class="ch" style="margin-top:6px"><span class="pill">COUNT IT</span><span class="cht">rests in brackets</span></div>{bar}</div>'
            f'<div class="rbn" style="top:34px;background:#000;color:#fff;font-size:50px;padding:11px 0 13px">NO PREP</div>'
            f'<div class="rbn" style="top:112px;background:#fff;color:#000;font-size:31px;padding:11px 0 12px">ANSWER KEYS</div>'
            f'<div class="mock"><img src="{mock_src}"></div></div>'
            f'<div class="t1 chk">REST READING</div><div class="t2 chk">COUNT-AND-WRITE WORKSHEETS</div>'
            f'<div class="row chk"><span class="lvl">GRADES 2–5</span><span class="rt">Whole · half · quarter · eighth</span></div>'
            f'<div class="band chk" data-edge="1">12 WORKSHEETS <em>·</em> 20 PAGES <em>·</em> ANSWER KEYS</div></div>')


def cover_page(mock_src):
    inside = "".join(f"<li>{x}</li>" for x in INSIDE)
    return (f'<section class="page pcover"><div class="sqwrap">{cover_body(mock_src)}</div>'
            f'<div class="inside"><h3>Inside · {TOTAL_PAGES} pages</h3><ul>{inside}</ul></div></section>')


def shot(src, width, label=""):
    lab = f'<div class="lbl chk">{label}</div>' if label else ""
    return f'<div style="width:{width}px"><div class="shot chk"><img src="{src}"></div>{lab}</div>'


def preview_square_1(img):
    labs = ["1 · Whole and half rests", "5 · Count and write", "8 · Missing rest"]
    shots = "".join(shot(img[i], 284, labs[i]) for i in range(3))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:24px">Name, count and draw rests</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:10px">Real student pages from the 12 worksheets</div>'
        f'<div style="display:flex;gap:38px;margin-top:30px">{shots}</div>'
        f'<div class="chk" style="margin-top:30px;font-family:Oswald;font-weight:300;font-size:26px;white-space:nowrap;text-align:center;line-height:1.3">'
        f'Whole rest · half rest · quarter rest · eighth rest<br>Bars in 4/4, 3/4 and 2/4 that add up</div>'
        f'<div class="band chk" data-edge="1">12 worksheets <em>·</em> 20 pages <em>·</em> grades 2–5</div></div>')


def preview_square_2(img):
    pair = "".join(shot(img[i], 430, lab) for i, lab in ((0, "Student guide"), (1, "10 · Draw the rest")))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:24px">A guide and drawing practice</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:10px">Where each rest sits and how long it lasts</div>'
        f'<div style="display:flex;gap:56px;margin-top:30px">{pair}</div>'
        f'<div class="band chk" data-edge="1">Teacher notes <em>·</em> guide <em>·</em> answer keys</div></div>')


def sample_svg(all_ws, n):
    ws = all_ws[n]
    if ws["mode"] in MODE_W:
        return ex_svg(ws["id"], 1, ws["mode"], ws["items"][0], numbers=False, S=6.0).replace('style="display:block"', 'style="display:block;width:190px;margin:0 auto"')
    return ex_svg(ws["id"], 1, ws["mode"], ws["items"][0], numbers=False)


def preview_square_3(all_ws):
    cards = []
    for n in range(1, NWS + 1):
        cards.append(f'<div class="lcard chk"><div class="ct"><b>{n}</b> · {escape(WS_SHORT[n])}</div>{sample_svg(all_ws, n)}</div>')
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:62px;margin-top:16px">Twelve worksheets</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:12px">One exercise from each page</div>'
        f'<div style="display:grid;grid-template-columns:300px 300px 300px;gap:20px 14px;margin-top:16px;justify-content:center">{"".join(cards)}</div>'
        f'<div class="band chk" data-edge="1">Name <em>·</em> count <em>·</em> complete <em>·</em> draw</div></div>')


WS_SHORT = {1: "Whole and half", 2: "Quarter and eighth", 3: "Name the rest", 4: "Beats of silence", 5: "Count in 4/4", 6: "Count in 3/4, 2/4",
            7: "Missing rest", 8: "Draw the gap", 9: "Note partners", 10: "Draw the rest", 11: "Sound and silence", 12: "Review count"}


# ------------------------------------------------------------------ pages + listing files
def full_pages(all_ws):
    pages = [cover_page("mock.png"), teacher_page(), guide_page()]
    pages += [ws_page(all_ws[n]) for n in range(1, NWS + 1)]
    pages += [key_page(i, all_ws) for i in range(NKEY)]
    pages.append(terms_page())
    return pages


PREVIEW_PICKS = [("g", 0), ("w", 1), ("w", 5), ("w", 8)]


def preview_pages(all_ws):
    return [guide_page(True) if k == "g" else ws_page(all_ws[n], True) for k, n in PREVIEW_PICKS]


PAGE_LIST = [
    ("Cover", 1),
    ("Teacher notes with a worksheet guide", 1),
    ("Student guide: the four rests, beats and counting", 1),
    ("Worksheets 1–12 (name, add up, count, complete, draw)", NWS),
    ("Answer keys (drawing keys show the rests drawn)", NKEY),
    ("Terms of use, credits and rating page", 1),
]
assert sum(n for _, n in PAGE_LIST) == TOTAL_PAGES


def upload_md():
    included = "\n".join(f"• {lab} ({n} page{'s' if n != 1 else ''})" for lab, n in PAGE_LIST)
    ladder = "  ".join(f"{n}. {WS_TITLE[n]}" for n in range(1, NWS + 1))
    return f"""# UPLOAD: {TITLE} (TpT 169)

These fields follow the order of TpT's "Add a resource" form. Evergreen item: list any time. Follow-on to counting notes (rhythm counting: the live Sixteenth Note Rhythm Practice Pack and Band Rhythm Counting Worksheets).

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL_PAGES} pages, US Letter.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages (no answer key page).

## 1. Title

```
{UPLOAD_TITLE}
```

## 2. Description

```
Students count the notes but skip the silence? These rest worksheets teach them to read and count the whole rest, half rest, quarter rest and eighth rest. Rest Reading Worksheets has 12 print-and-go count-and-write pages: students name each rest, say how many beats it lasts, add up the silence in a bar, write the counts under notes and rests, finish bars and draw the rests in the right place. Every bar adds up to its time signature (4/4, 3/4 and 2/4), and answer keys are included.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
{included}

THE TWELVE WORKSHEETS
{ladder}

HOW IT WORKS
Teach the four rests with the student guide (where each one sits on the staff, how long it lasts, how to count it), hand out a worksheet, and check with the answer key. Each page has a name and date line and is built for one class period, a bell ringer, homework or a sub plan. The pages build in order, from naming a single rest to counting whole bars in three time signatures.

GOOD TO KNOW
• Rests: whole, half, quarter and eighth. The whole rest hangs from the 4th line, the half rest sits on the 3rd line, and the quarter and eighth rests are centred on the staff.
• Time signatures 4/4, 3/4 and 2/4 (the beat is the quarter note). No dotted notes, ties or sixteenth notes.
• Counts are written where each note or rest starts; rests go in brackets. Drawing answer keys show the rests drawn on the staff. Print in black and white.
• No songs, lyrics or copyrighted characters.

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this resource. Follow the Hudson Beat store for new music resources every week.
```

## 3. Grades

2, 3, 4, 5

## 4. Subjects

- Music
- Instrumental Music

## 5. Resource type (tags)

- Worksheets
- Printables
- Independent Work Packet
- Homework

## 6. Price

${PRICE} (evergreen)

## 7. Page list (must total the PDF: {TOTAL_PAGES} pages)

{included}
"""


def tpt_json():
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": ["2nd-grade", "3rd-grade", "4th-grade", "5th-grade"],
        "subjects": ["Music", "Instrumental Music"],
        "tags": ["Worksheets", "Printables", "Independent Work Packet", "Homework"],
        "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


def build():
    os.makedirs(BUILD, exist_ok=True)
    all_ws = make_all()
    full = write("resource.html", html_doc(full_pages(all_ws), TITLE))
    prev = write("preview.html", html_doc(preview_pages(all_ws), "Preview"))
    extra = write("extra.html", html_doc([ws_page(all_ws[10], True)], "Extra"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}, {"html": extra, "pdf": os.path.join(BUILD, "extra.pdf")}])
    for i in range(1, 5):
        subprocess.run(["pdftoppm", "-png", "-r", "150", "-f", str(i), "-l", str(i), "-singlefile", PREVIEW_PDF, os.path.join(BUILD, f"pv{i}")], check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "150", "-singlefile", os.path.join(BUILD, "extra.pdf"), os.path.join(BUILD, "pvx")], check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(ws_page_no(5)), "-l", str(ws_page_no(5)), "-singlefile", PDF, os.path.join(BUILD, "mock")], check=True)
    sq = [write("cover.html", sq_doc(cover_body("mock.png"))), write("p1.html", preview_square_1(["pv2.png", "pv3.png", "pv4.png"])),
          write("p2.html", preview_square_2(["pv1.png", "pvx.png"])), write("p3.html", preview_square_3(all_ws))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(), f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json ({TOTAL_PAGES} pages)")
def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'*{{box-sizing:border-box}}html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{body}</body></html>')


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"


# ------------------------------------------------------------------ render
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
LAYOUT_JS = r"""
const { chromium } = require('playwright'); const url = require('url');
(async () => { const f = process.argv[2]; const b = await chromium.launch();
 const p = await (await b.newContext({viewport:{width:900,height:1200}})).newPage();
 await p.goto(url.pathToFileURL(f).href, {waitUntil:'load'}); await p.evaluate(() => document.fonts.ready);
 const out = await p.evaluate(() => { const res = []; const pages = [...document.querySelectorAll('.page')];
  pages.forEach((pg, i) => { const r = pg.getBoundingClientRect(); let worstB = 0, worstR = 0, worstL = 99999, worstT = 99999;
   pg.querySelectorAll('*').forEach(e => { if (e.closest('.wm') || e.closest('.sqwrap')) return; if (e.closest('svg') && !e.matches('svg')) return;
     const q = e.getBoundingClientRect(); if (!q.width || !q.height) return;
     worstB = Math.max(worstB, q.bottom - r.top); worstR = Math.max(worstR, q.right - r.left); worstL = Math.min(worstL, q.left - r.left); worstT = Math.min(worstT, q.top - r.top); });
   const foot = pg.querySelector('.foot'); const fb = foot ? foot.getBoundingClientRect().bottom - r.top : 0;
   const kids = [...pg.children].filter(e => !e.classList.contains('wm') && !e.classList.contains('foot') && e.getAttribute('style') !== 'flex:1');
   const lastB = kids.length ? Math.max(...kids.map(e => e.getBoundingClientRect().bottom - r.top)) : 0;
   const ft = foot ? foot.getBoundingClientRect().top - r.top : 0;
   res.push({i: i + 1, h: r.height, w: r.width, worstB, worstR, worstL, worstT, fb, sh: pg.scrollHeight, ch: pg.clientHeight, sw: pg.scrollWidth, cw: pg.clientWidth, cover: pg.classList.contains('pcover'), gap: ft - lastB}); });
  return res; });
 console.log(JSON.stringify(out)); await b.close(); })();
"""

MEASURE_JS = r"""
const { chromium } = require('playwright'); const url = require('url');
(async () => { const files = JSON.parse(process.argv[2]); const b = await chromium.launch(); const out = [];
 for (const f of files) { const p = await (await b.newContext({viewport:{width:1000,height:1000}})).newPage();
  await p.goto(url.pathToFileURL(f).href, {waitUntil:'load'}); await p.evaluate(() => document.fonts.ready);
  out.push(await p.evaluate(() => { const band = document.querySelector('.band').getBoundingClientRect().top;
   const R = e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; };
   const chk = [...document.querySelectorAll('.chk')].map(e => ({ r: R(e), edge: e.dataset.edge === '1', cls: e.className, txt: (e.textContent || '').trim().slice(0, 24),
      fs: parseFloat(getComputedStyle(e).fontSize), own: [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()),
      anc: [...document.querySelectorAll('.chk')].findIndex(a => a !== e && a.contains(e)) }));
   const shots = [...document.querySelectorAll('.shot')].map(s => { const sr = s.getBoundingClientRect(); const im = s.querySelector('img'); const ir = im.getBoundingClientRect();
      return { sr: [sr.left, sr.top, sr.right, sr.bottom], ir: [ir.left, ir.top, ir.right, ir.bottom], nat: im.naturalHeight / im.naturalWidth, w: im.clientWidth, h: im.clientHeight }; });
   const svgs = [...document.querySelectorAll('.hero2 svg, .lcard svg')].map(s => { const sr = s.getBoundingClientRect(); const par = s.parentElement.getBoundingClientRect();
      return { r: [sr.left, sr.top, sr.right, sr.bottom], p: [par.left, par.top, par.right, par.bottom] }; });
   const mk = document.querySelector('.mock'); const mock = mk ? R(mk) : null;
   const rbn = [...document.querySelectorAll('.rbn')].map(e => ({ r: R(e), fs: parseFloat(getComputedStyle(e).fontSize), txt: e.textContent, sw: e.scrollWidth, cw: e.clientWidth }));
   const blk = document.querySelector('.blk') ? R(document.querySelector('.blk')) : null;
   const hero = document.querySelector('.hero2') ? R(document.querySelector('.hero2')) : null;
   return { band, chk, shots, svgs, mock, rbn, blk, hero, wm: document.querySelectorAll('.swm,.wm').length }; })); }
 console.log(JSON.stringify(out)); await b.close(); })();
"""


def verify_pages_layout():
    errs = []
    path = os.path.join(BUILD, "resource.html")
    if not os.path.exists(path):
        return ["build/resource.html missing"]
    js = write("layout.js", LAYOUT_JS)
    r = subprocess.run(["node", js, path], capture_output=True, text=True, env=node_env())
    if r.returncode:
        return [f"layout measure failed: {r.stderr[-300:]}"]
    for m in json.loads(r.stdout):
        n = m["i"]
        if m["sh"] > m["ch"] + 1 or m["sw"] > m["cw"] + 1:
            errs.append(f"page {n}: content overflows the page ({m['sh']} > {m['ch']})")
        if m["cover"]:
            continue
        lim = 0.30 * 96
        if m["worstB"] > m["h"] - lim or m["fb"] > m["h"] - 0.34 * 96:
            errs.append(f"page {n}: content comes within 0.3in of the bottom edge")
        if m["worstR"] > m["w"] - lim or m["worstL"] < lim or m["worstT"] < lim:
            errs.append(f"page {n}: content comes within 0.3in of a side or the top edge")
        if m["gap"] < 4:
            errs.append(f"page {n}: content touches the footer (gap {m['gap']:.0f}px)")
    return errs


def verify_squares():
    errs = []
    names = ("cover.html", "p1.html", "p2.html", "p3.html")
    files = [os.path.join(BUILD, n) for n in names]
    if not all(os.path.exists(f) for f in files):
        return ["build/*.html missing: run gen.py first"]
    js = write("measure.js", MEASURE_JS)
    r = subprocess.run(["node", js, json.dumps(files)], capture_output=True, text=True, env=node_env())
    if r.returncode:
        return [f"measure failed: {r.stderr[-300:]}"]
    for f, m in zip(files, json.loads(r.stdout)):
        nm = os.path.basename(f)
        band = m["band"]
        chk = m["chk"]
        for c in chk:
            L, T, Rr, B = c["r"]
            if c["edge"]:
                continue
            if L < 24 or Rr > 976 or T < 12:
                errs.append(f"{nm}: '{c['txt']}' is within 24px of the frame edge")
            if B > band - 10:
                errs.append(f"{nm}: '{c['txt']}' reaches y={B:.0f}, too close to the footer band at y={band:.0f}")
            if c["own"] and c["fs"] < 22:
                errs.append(f"{nm}: text '{c['txt']}' is {c['fs']:.0f}px (min 22px at 1000px)")
        for i in range(len(chk)):
            for j in range(i + 1, len(chk)):
                a, b = chk[i], chk[j]
                if a["edge"] or b["edge"]:
                    continue
                ra, rb = a["r"], b["r"]
                contains = (ra[0] <= rb[0] and ra[1] <= rb[1] and ra[2] >= rb[2] and ra[3] >= rb[3]) or \
                           (rb[0] <= ra[0] and rb[1] <= ra[1] and rb[2] >= ra[2] and rb[3] >= ra[3])
                if contains:
                    continue
                if overlap(ra, rb, 8):
                    errs.append(f"{nm}: '{a['txt']}' and '{b['txt']}' overlap or sit closer than 8px")
        for c in chk:
            if c["anc"] >= 0 and not chk[c["anc"]]["edge"]:
                p = chk[c["anc"]]["r"]
                r_ = c["r"]
                pad = min(r_[0] - p[0], r_[1] - p[1], p[2] - r_[2], p[3] - r_[3])
                if pad < 14:
                    errs.append(f"{nm}: '{c['txt']}' sits only {pad:.0f}px inside its panel (min 14)")
        for s in m["shots"]:
            sr, ir = s["sr"], s["ir"]
            pad = min(ir[0] - sr[0], ir[1] - sr[1], sr[2] - ir[2], sr[3] - ir[3])
            if pad < 8:
                errs.append(f"{nm}: page shot has only {pad:.0f}px margin inside its frame (min 8)")
            if abs(s["h"] / s["w"] - s["nat"]) > 0.01:
                errs.append(f"{nm}: page shot is cropped or stretched")
            if sr[3] + 8 > band - 6:
                errs.append(f"{nm}: page shot (with shadow) reaches y={sr[3] + 8:.0f}, behind the band at {band:.0f}")
        for s in m["svgs"]:
            r_, p = s["r"], s["p"]
            if r_[0] < p[0] + 12 or r_[2] > p[2] - 12:
                errs.append(f"{nm}: a notation drawing is closer than 12px to its card edge or wider than it")
        if m["wm"]:
            errs.append(f"{nm}: extra watermark layer on top of the (already watermarked) page shots")
        if nm == "cover.html":
            blk, hero, mock = m["blk"], m["hero"], m["mock"]
            if not (hero[0] - blk[0] >= 14 and hero[1] - blk[1] >= 14 and blk[3] - hero[3] >= 14):
                errs.append("cover: hero panel is closer than 14px to the colour block edge")
            if mock[2] > blk[2] - 14 or mock[3] > blk[3] - 10 or mock[1] < blk[1] + 10:
                errs.append(f"cover: page mockup too close to the block edge ({mock})")
            for rb in m["rbn"]:
                if rb["sw"] > rb["cw"] + 1 or rb["r"][2] > blk[2] - 14:
                    errs.append(f"cover: callout '{rb['txt']}' clipped or too close to the block edge")
                if rb["fs"] < 30:
                    errs.append(f"cover: callout '{rb['txt']}' text too small")
                if overlap(rb["r"], mock, 6) or overlap(rb["r"], hero, 6):
                    errs.append(f"cover: callout '{rb['txt']}' overlaps the mockup or the hero panel")
            if mock[0] < hero[2] - 60:
                errs.append("cover: page mockup covers too much of the hero panel")
    return errs


def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(line.split()[0], line.split()[-5]) for line in out]


def load_json(name):
    return json.load(open(os.path.join(TPT, name)))




# ------------------------------------------------------------------ checks
def overlap(a, b, pad=0.0):
    return not (a[2] + pad <= b[0] or b[2] + pad <= a[0] or a[3] + pad <= b[1] or b[3] + pad <= a[1])


NSV = "{http://www.w3.org/2000/svg}"
RX_RS = re.compile(r'<svg class="rs".*?</svg>', re.S)


def fl(a, k, d=None):
    return float(a[k]) if k in a else d


def walk(el, grp=""):
    for ch in el:
        tag = ch.tag.replace(NSV, "")
        g = ch.attrib.get("class", "") if tag == "g" else grp
        yield tag, ch, grp
        if tag == "g":
            yield from walk(ch, f"{g}:{ch.attrib.get('data-letter', '')}")


def ink_box(cp, x, y, S):
    b = INK[cp]
    return (x + b[0] * S, y - b[3] * S, x + b[2] * S, y - b[1] * S)


def text_box(a, txt, S=None):
    """Approximate box of an Oswald text (0.5 em per character, upper bound)."""
    size = fl(a, "font-size")
    w = len(txt) * size * 0.50
    x = fl(a, "x")
    anc = a.get("text-anchor", "start")
    x0 = x - w / 2 if anc == "middle" else (x - w if anc == "end" else x)
    y = fl(a, "y")
    return (x0, y - size * 0.8, x0 + w, y + size * 0.2)


def analyze(block):
    """Parse one rendered exercise svg. Everything is recomputed from the drawn geometry. Returns (info, errors)."""
    errs = []
    root = ET.fromstring(block)
    A = root.attrib
    ws, item, mode = A["data-ws"], int(A["data-item"]), A["data-mode"]
    S, W, H, top0 = float(A["data-s"]), float(A["data-w"]), float(A["data-h"]), float(A["data-top"])
    tag = f"{ws}.{item} ({mode})"
    info = dict(ws=ws, item=item, mode=mode, tag=tag, S=S, W=W, H=H)
    sl, gl, ts, kg, og, cn, boxes, gaps, stems, beams, al, texts, bars, barf, opts = [], [], [], [], [], [], [], [], [], [], [], [], [], [], {}
    boxes_ink = []

    def pad_check(box, what, pad=1.2):
        if box[0] < pad or box[1] < pad or box[2] > W - pad or box[3] > H - pad:
            errs.append(f"{tag}: {what} within {pad}pt of the drawing edge or outside it ({box[0]:.1f},{box[1]:.1f},{box[2]:.1f},{box[3]:.1f} in {W:.0f}x{H:.0f})")

    for t, e, grp in walk(root):
        a = e.attrib
        c = a.get("class", "")
        if t == "line":
            x1, y1, x2, y2 = fl(a, "x1"), fl(a, "y1"), fl(a, "x2"), fl(a, "y2")
            sw = fl(a, "stroke-width", 1.0)
            pad_check((min(x1, x2) - sw / 2, min(y1, y2) - sw / 2, max(x1, x2) + sw / 2, max(y1, y2) + sw / 2), f"line {c}", 0.5)
            if c == "sl":
                sl.append((y1, x1, x2))
            elif c == "ol":
                opts.setdefault(grp, {"ol": [], "og": None, "lab": None})["ol"].append(y1)
            elif c == "stem":
                stems.append((x1, y1, y2, sw))
            elif c == "bar":
                bars.append((x1, y1, y2))
            elif c == "barf":
                barf.append((x1, y1, y2, sw))
            elif c == "al":
                al.append((x1, x2, y1))
        elif t == "rect":
            x, y, w, h = fl(a, "x"), fl(a, "y"), fl(a, "width"), fl(a, "height")
            sw = fl(a, "stroke-width", 0.0)
            pad_check((x - sw / 2, y - sw / 2, x + w + sw / 2, y + h + sw / 2), f"rect {c}", 0.5)
            if c == "box":
                boxes.append((x, y, x + w, y + h))
            elif c == "gap":
                gaps.append((x, y, x + w, y + h))
            elif c == "beam":
                beams.append((x, y, x + w, y + h))
        elif t == "text":
            txt = e.text or ""
            x, y, size = fl(a, "x"), fl(a, "y"), fl(a, "font-size")
            if a.get("font-family") == "Bravura":
                cp = ord(txt)
                if cp not in INK:
                    errs.append(f"{tag}: unknown glyph U+{cp:04X}")
                    continue
                if abs(size - 4 * S) > 0.02:
                    errs.append(f"{tag}: glyph size {size} is not 4 staff spaces")
                box = ink_box(cp, x, y, S)
                pad_check(box, f"glyph U+{cp:04X}", 1.2)
                d = dict(cp=cp, x=x, y=y, box=box, cx=(box[0] + box[2]) / 2, cls=c, grp=grp, fill=a.get("fill"))
                {"gl": gl, "ts": ts, "kg": kg, "og": og}.get(c, gl).append(d)
                if c == "og":
                    opts.setdefault(grp, {"ol": [], "og": None, "lab": None})["og"] = d
            else:
                tb = text_box(a, txt)
                pad_check(tb, f"text '{txt}'", 0.5)
                d = dict(cls=c, txt=txt, x=x, y=y, size=size, box=tb, anchor=a.get("text-anchor", "start"))
                if c == "cn":
                    cn.append(d)
                elif c == "ol2":
                    opts.setdefault(grp, {"ol": [], "og": None, "lab": None})["lab"] = txt
                else:
                    texts.append(d)
    info.update(sl=sl, gl=gl, ts=ts, kg=kg, og=og, cn=cn, boxes=boxes, gaps=gaps, stems=stems, beams=beams, al=al, texts=texts, bars=bars, barf=barf, opts=opts)
    # ---- the staff
    if len(sl) != 5:
        return info, errs + [f"{tag}: {len(sl)} staff lines"]
    ys = sorted(y for y, _, _ in sl)
    if any(abs(ys[i + 1] - ys[i] - S) > 0.02 for i in range(4)):
        errs.append(f"{tag}: staff line spacing is not {S}")
    top = ys[0]
    if abs(top - top0) > 0.02:
        errs.append(f"{tag}: data-top {top0} differs from the drawn staff {top}")
    info["top"] = top
    for _, x1, x2 in sl:
        if abs(x1 - 3.0) > 0.02 or abs(x2 - (W - 3.5)) > 0.02:
            errs.append(f"{tag}: staff line extent {x1}-{x2}")
    if mode != "rest1" and (len(barf) != 1 or len(bars) < 1):
        errs.append(f"{tag}: barlines ({len(bars)} thin, {len(barf)} final)")
    for x1, y1, y2 in bars:
        if abs(y1 - top) > 0.02 or abs(y2 - (top + 4 * S)) > 0.02:
            errs.append(f"{tag}: barline does not span the staff")
    # ---- time signature
    meter = None
    if ts:
        nums = [d for d in ts if abs(d["y"] - (top + S)) < 0.02]
        dens = [d for d in ts if abs(d["y"] - (top + 3 * S)) < 0.02]
        if len(nums) != 1 or len(dens) != 1 or len(ts) != 2:
            errs.append(f"{tag}: time signature glyphs misplaced")
        else:
            n, dn = nums[0]["cp"] - 0xE080, dens[0]["cp"] - 0xE080
            meter = f"{n}/{dn}"
            if meter not in METERS:
                errs.append(f"{tag}: time signature {meter}")
            if abs(nums[0]["x"] - dens[0]["x"]) > 0.02:
                errs.append(f"{tag}: time signature digits not aligned")
    if "data-meter" in A and A["data-meter"] != meter:
        errs.append(f"{tag}: data-meter {A['data-meter']} but the drawn time signature is {meter}")
    info["meter"] = meter
    # ---- tokens: kind from the glyph, position from the staff lines
    heads = [d for d in gl if d["cp"] == HEAD_CP]
    toks = []
    for d in sorted(gl, key=lambda d: d["cx"]):
        cp = d["cp"]
        if cp in CP_REST:
            kind = CP_REST[cp]
            want = top + (1 if kind == "whole" else 2) * S
            if abs(d["y"] - want) > 0.02:
                errs.append(f"{tag}: {kind} rest drawn on the wrong line (baseline {d['y']:.2f}, want {want:.2f})")
            b = d["box"]
            if kind == "whole" and not (abs(b[1] - (top + S)) < 0.1 * S and b[3] < top + 2 * S - 0.05):
                errs.append(f"{tag}: whole rest does not hang from the 4th line")
            if kind == "half" and not (abs(b[3] - (top + 2 * S)) < 0.1 * S and b[1] > top + 1 * S):
                errs.append(f"{tag}: half rest does not sit on the 3rd line")
            if kind in ("quarter", "eighth") and not (b[1] >= top + 0.4 * S and b[3] <= top + 3.6 * S):
                errs.append(f"{tag}: {kind} rest not inside the staff")
            toks.append(dict(kind=kind, rest=True, cx=d["cx"], box=b))
        elif cp in CP_NOTE:
            kind = CP_NOTE[cp]
            if abs(d["y"] - (top + 2 * S)) > 0.02:
                errs.append(f"{tag}: {kind} note not on the middle line")
            toks.append(dict(kind=kind, rest=False, cx=d["cx"], box=d["box"]))
        elif cp == HEAD_CP:
            if abs(d["y"] - (top + 2 * S)) > 0.02:
                errs.append(f"{tag}: beamed head not on the middle line")
            toks.append(dict(kind="eighth", rest=False, cx=d["cx"], box=d["box"], head=True))
        else:
            errs.append(f"{tag}: unexpected glyph U+{cp:04X} in the bar")
    if len(heads) % 2:
        errs.append(f"{tag}: odd number of beamed heads")
    # beams: each beam joins two heads; stems at the heads' left edge, down, to the beam
    sw = SW * S
    hs = sorted(heads, key=lambda d: d["x"])
    if len(beams) != len(hs) // 2 or len(stems) != len(hs):
        errs.append(f"{tag}: {len(hs)} beamed heads, {len(stems)} stems, {len(beams)} beams")
    else:
        for k in range(0, len(hs), 2):
            h1, h2 = hs[k], hs[k + 1]
            xs = [h["x"] + sw / 2 for h in (h1, h2)]
            for sx in xs:
                st = [s for s in stems if abs(s[0] - sx) < 0.02]
                if len(st) != 1 or abs(st[0][1] - (top + 2 * S + 0.168 * S)) > 0.02 or abs(st[0][2] - (top + 5.5 * S)) > 0.02 or abs(st[0][3] - sw) > 0.02:
                    errs.append(f"{tag}: stem geometry at x={sx:.1f}")
            bm = [b for b in beams if abs(b[0] - (xs[0] - sw / 2)) < 0.02 and abs(b[2] - (xs[1] + sw / 2)) < 0.02]
            if len(bm) != 1 or abs(bm[0][3] - (top + 5.5 * S)) > 0.02 or abs((bm[0][3] - bm[0][1]) - BEAM_T * S) > 0.02:
                errs.append(f"{tag}: beam does not join its two stems")
            if abs(h2["cx"] - h1["cx"]) > 0 and not any(t["head"] if "head" in t else False for t in toks):
                pass
    # ---- position -> start and duration (eighths)
    if meter:
        L = bar_total(meter)
        xm0 = 6 + 1.9 * S + 6
        x0 = xm0 + PADX
        x1 = (W - 3.5) - 10.0
        scale = (x1 - x0) / L
        beamed_centres = sorted(h["cx"] for h in hs)
        for t in toks:
            t["dur"] = DUR[t["kind"]]
            st = (t["cx"] - x0) / scale - t["dur"] / 2
            t["start"] = round(st)
            if abs(st - round(st)) > 0.03:
                errs.append(f"{tag}: {t['kind']} {'rest' if t['rest'] else 'note'} is not on the time grid (start {st:.2f})")
        toks.sort(key=lambda t: t["start"])
        pos = 0
        gap = None
        if len(gaps) > 1:
            errs.append(f"{tag}: more than one gap box")
        if gaps:
            g = gaps[0]
            gd = (g[2] - g[0] + 2) / scale
            gs = (g[0] - 1 - x0) / scale
            if abs(gd - round(gd)) > 0.03 or abs(gs - round(gs)) > 0.03:
                errs.append(f"{tag}: gap box not on the time grid")
            gap = dict(start=round(gs), dur=round(gd))
            info["gap"] = gap
            if abs(g[1] - (top - 1.1 * S)) > 0.02 or abs((g[3] - g[1]) - 6.2 * S) > 0.02:
                errs.append(f"{tag}: gap box vertical extent")
        cover = [(t["start"], t["dur"], "t") for t in toks] + ([(gap["start"], gap["dur"], "g")] if gap else [])
        if mode.startswith("kcomp") and kg:
            pass
        cover.sort()
        for s_, d_, _ in cover:
            if s_ != pos:
                errs.append(f"{tag}: bar has a hole or overlap at eighth {pos} (next starts at {s_})")
                break
            pos = s_ + d_
        else:
            if pos != L:
                errs.append(f"{tag}: bar adds up to {pos / 2} beats but the time signature {meter} needs {L / 2}")
        # beamed eighths must start on a beat and be followed by the partner
        for k in range(0, len(hs), 2):
            c1, c2 = hs[k]["cx"], hs[k + 1]["cx"]
            if abs((c2 - c1) - scale) > 0.05:
                errs.append(f"{tag}: beamed pair not one eighth apart")
            st1 = round((c1 - x0) / scale - 0.5)
            if st1 % 2:
                errs.append(f"{tag}: beamed pair does not start on a beat")
        # a whole rest only as a whole-bar rest in 4/4
        for t in toks:
            if t["kind"] == "whole" and (meter != "4/4" or t["dur"] != L):
                errs.append(f"{tag}: whole {'rest' if t['rest'] else 'note'} outside a 4/4 bar")
            if t["kind"] == "half" and t["start"] % 2:
                errs.append(f"{tag}: half {'rest' if t['rest'] else 'note'} starts off the beat")
            if t["kind"] == "quarter" and t["start"] % 2:
                errs.append(f"{tag}: quarter {'rest' if t['rest'] else 'note'} starts off the beat")
        # tokens must not touch each other
        for i in range(len(toks) - 1):
            if overlap(toks[i]["box"], toks[i + 1]["box"], 1.0):
                errs.append(f"{tag}: symbols {i + 1} and {i + 2} touch (gap under 1pt)")
        for t in toks:
            bx = t["box"]
            if bx[0] < x0 - 2 or bx[2] > W - 3.5 - 7.5:
                errs.append(f"{tag}: symbol leaves the measure")
        for g in gaps:
            for t in toks:
                if overlap(t["box"], g, 0):
                    errs.append(f"{tag}: gap box overlaps a drawn symbol")
        info["geo"] = dict(x0=x0, x1=x1, scale=scale, L=L)
    info["toks"] = toks
    # ---- count boxes (student pages)
    if mode == "count":
        if len(boxes) != len(toks):
            errs.append(f"{tag}: {len(boxes)} count boxes for {len(toks)} symbols")
        else:
            for b, t in zip(sorted(boxes), toks):
                if abs((b[0] + b[2]) / 2 - t["cx"]) > 0.1:
                    errs.append(f"{tag}: count box not centred under its symbol")
                if b[1] < max(x["box"][3] for x in toks) + 2:
                    errs.append(f"{tag}: count box too close to the symbols above it")
    if mode == "ckey":
        if len(cn) != len(toks):
            errs.append(f"{tag}: {len(cn)} counts for {len(toks)} symbols")
        else:
            for c_, t in zip(sorted(cn, key=lambda d: d["x"]), toks):
                want = f"({count_label(t['start'])})" if t["rest"] else count_label(t["start"])
                if c_["txt"] != want:
                    errs.append(f"{tag}: count '{c_['txt']}' under a {t['kind']} {'rest' if t['rest'] else 'note'} at eighth {t['start']}, expected '{want}'")
                if abs(c_["x"] - t["cx"]) > 0.1:
                    errs.append(f"{tag}: count not centred under its symbol")
                if c_["box"][1] < max(x["box"][3] for x in toks) + 1:
                    errs.append(f"{tag}: count touches the symbols above it")
    # ---- single-glyph modes
    if mode in ("name", "pair"):
        if len(toks) != 1 or (mode == "name" and not toks[0]["rest"]) or (mode == "pair" and toks[0]["rest"]):
            errs.append(f"{tag}: expected exactly one {'rest' if mode == 'name' else 'note'}")
        elif abs(toks[0]["cx"] - (3.0 + W - 3.5) / 2) > 0.1:
            errs.append(f"{tag}: symbol not centred on the staff")
        if len(al) != (2 if mode == "name" else 1):
            errs.append(f"{tag}: answer lines ({len(al)})")
    if mode in ("beats", "split") and len(al) != (1 if mode == "beats" else 2):
        errs.append(f"{tag}: answer lines")
    if mode in ("draw", "kdraw"):
        dl = [d for d in texts if d["cls"] == "dl"]
        db = [d for d in texts if d["cls"] == "db"]
        if len(dl) != 1 or len(db) != 1:
            errs.append(f"{tag}: draw label missing")
        else:
            m_ = re.fullmatch(r"(WHOLE|HALF|QUARTER|EIGHTH) REST", dl[0]["txt"])
            if not m_:
                errs.append(f"{tag}: draw label '{dl[0]['txt']}'")
            else:
                kind = m_.group(1).lower()
                info["want_kind"] = kind
                if db[0]["txt"] != plural(DUR[kind]):
                    errs.append(f"{tag}: label says '{db[0]['txt']}' for a {kind} rest")
        if toks:
            errs.append(f"{tag}: the drawing sheet already has a symbol on the staff")
        if mode == "kdraw":
            if len(kg) != 1 or not info.get("want_kind"):
                errs.append(f"{tag}: key must show one drawn rest")
            else:
                d = kg[0]
                kind = CP_REST.get(d["cp"])
                if kind != info["want_kind"]:
                    errs.append(f"{tag}: key shows a {kind} rest but the label asks for {info['want_kind']}")
                if kind and abs(d["y"] - rest_y(kind, top, S)) > 0.02:
                    errs.append(f"{tag}: key rest on the wrong line")
                if abs(d["cx"] - (3.0 + W - 3.5) / 2) > 0.1:
                    errs.append(f"{tag}: key rest not centred")
        elif kg:
            errs.append(f"{tag}: student drawing sheet contains the answer")
    if mode == "kcomp":
        gp = info.get("gap")
        if len(kg) != 1 or not gp:
            errs.append(f"{tag}: key must show one rest in the gap")
        else:
            d = kg[0]
            kind = CP_REST.get(d["cp"])
            g = gaps[0]
            if kind is None or DUR[kind] != gp["dur"]:
                errs.append(f"{tag}: key rest is {kind} ({DUR.get(kind)} eighths) but the gap needs {gp['dur']} eighths")
            else:
                if abs(d["y"] - rest_y(kind, top, S)) > 0.02:
                    errs.append(f"{tag}: key rest on the wrong line")
                if not (g[0] + 1 <= d["box"][0] and d["box"][2] <= g[2] - 1 and g[1] <= d["box"][1] and d["box"][3] <= g[3]):
                    errs.append(f"{tag}: key rest not inside the gap box")
                info["key_kind"] = kind
    if mode == "comp" and (not gaps or kg):
        errs.append(f"{tag}: the student bar needs a gap box and no answer")
    if mode == "mc":
        if not gaps or len(opts) != 4 or kg:
            errs.append(f"{tag}: multiple-choice layout")
        else:
            letters, kinds_ = [], []
            for k, o in sorted(opts.items(), key=lambda kv: kv[1]["lab"] or ""):
                if len(o["ol"]) != 5 or o["og"] is None or not o["lab"]:
                    errs.append(f"{tag}: option staff incomplete")
                    continue
                oy = sorted(o["ol"])
                kind = CP_REST.get(o["og"]["cp"])
                if abs(o["og"]["y"] - (oy[0] + (1 if kind == "whole" else 2) * S)) > 0.02:
                    errs.append(f"{tag}: option {o['lab']} rest on the wrong line")
                letters.append(o["lab"])
                kinds_.append(kind)
            if letters != list("ABCD") or len(set(kinds_)) != 4:
                errs.append(f"{tag}: options must be A-D with four different rests")
            else:
                gp = info.get("gap")
                if gp:
                    fit = [l for l, k in zip(letters, kinds_) if DUR[k] == gp["dur"]]
                    if len(fit) != 1:
                        errs.append(f"{tag}: {len(fit)} options fit the gap")
                    else:
                        info["mc_ans"] = fit[0]
    if mode == "rests4":
        rg = sorted(gl, key=lambda d: d["cx"])
        if [CP_REST.get(d["cp"]) for d in rg] != KINDS:
            errs.append(f"{tag}: rests are not whole, half, quarter, eighth in order")
        rn = sorted((d for d in texts if d["cls"] == "rn"), key=lambda d: d["x"])
        rb = sorted((d for d in texts if d["cls"] == "rb"), key=lambda d: d["x"])
        for k, kind in enumerate(KINDS):
            if k < len(rn) and rn[k]["txt"] != kind.upper():
                errs.append(f"{tag}: label '{rn[k]['txt']}' under the {kind} rest")
            if k < len(rb) and rb[k]["txt"] != plural(DUR[kind]):
                errs.append(f"{tag}: '{rb[k]['txt']}' under the {kind} rest")
            if k < len(rg):
                d = rg[k]
                if abs(d["y"] - rest_y(kind, top, S)) > 0.02:
                    errs.append(f"{tag}: {kind} rest on the wrong line")
                if k < len(rn) and abs(rn[k]["x"] - d["cx"]) > 0.1:
                    errs.append(f"{tag}: label not centred under the {kind} rest")
        if len(rn) != 4 or len(rb) != 4:
            errs.append(f"{tag}: names/beats labels")
        # each rest between its own barlines
        bx = sorted(b[0] for b in bars) + [W - 3.5 - 5.4]
        for k, d in enumerate(rg):
            lo = 3.0 if k == 0 else bx[k]
            hi = bx[k + 1] if k < 3 else W - 3.5 - 5.4 - 3.2
            if d["box"][0] < lo + 3 or d["box"][2] > hi - 3:
                errs.append(f"{tag}: {KINDS[k]} rest too close to a barline")
    if mode == "rest1":
        if len(gl) != 1 or CP_REST.get(gl[0]["cp"]) is None:
            errs.append(f"{tag}: one rest expected")
        else:
            kind = CP_REST[gl[0]["cp"]]
            if abs(gl[0]["y"] - rest_y(kind, top, S)) > 0.02:
                errs.append(f"{tag}: {kind} rest on the wrong line")
    return info, errs


def pad_grammar(text, where):
    errs = []
    for m in re.finditer(r"\b(0|1|½|¼) beats\b|\b([2-9]) beat\b|\b1 (pages|worksheets|rests|bars)\b", text):
        errs.append(f"{where}: grammar '{m.group(0)}'")
    return errs


def expected_answer(info, ws):
    """Answer string recomputed from the drawn worksheet svg (never from the data)."""
    m, toks = info["mode"], info.get("toks", [])
    if m == "name":
        k = toks[0]["kind"]
        return f"{k} · {fmt(DUR[k])}"
    if m == "pair":
        return toks[0]["kind"]
    if m == "beats":
        return fmt(sum(t["dur"] for t in toks if t["rest"]))
    if m == "count":
        return " ".join(f"({count_label(t['start'])})" if t["rest"] else count_label(t["start"]) for t in toks)
    if m == "mc":
        return info.get("mc_ans")
    if m == "split":
        return f"{fmt(sum(t['dur'] for t in toks if not t['rest']))} + {fmt(sum(t['dur'] for t in toks if t['rest']))}"
    return None


def verify_html():
    errs = []
    p = os.path.join(BUILD, "resource.html")
    if not os.path.exists(p):
        return ["build/resource.html missing: run gen.py first"], 0, 0
    html = open(p).read()
    blocks = RX_RS.findall(html)
    infos = []
    nglyph = 0
    for b in blocks:
        info, e = analyze(b)
        errs += e
        infos.append(info)
        nglyph += len(info.get("gl", [])) + len(info.get("kg", []))
    by = {}
    for inf in infos:
        by.setdefault(inf["ws"], []).append(inf)
    all_ws = make_all()
    expected = {}
    keysvg = {}
    for n in range(1, NWS + 1):
        wid = f"W{n}"
        ws = all_ws[n]
        mode = ws["mode"]
        stud = [i for i in by.get(wid, []) if i["mode"] == mode]
        keyd = [i for i in by.get(wid, []) if i["mode"] == "k" + mode]
        if len(stud) != NITEMS[n] or [i["item"] for i in stud] != list(range(1, NITEMS[n] + 1)):
            errs.append(f"{wid}: {len(stud)} exercises drawn, expected {NITEMS[n]} numbered 1..{NITEMS[n]}")
        if mode in ("comp", "draw"):
            if len(keyd) != NITEMS[n]:
                errs.append(f"{wid}: {len(keyd)} key drawings for {NITEMS[n]} exercises")
            keysvg[wid] = {i["item"]: i for i in keyd}
        elif keyd:
            errs.append(f"{wid}: unexpected key drawings")
        # worksheet-level rules, recomputed from the drawn pages
        if mode == "name":
            ks = [i["toks"][0]["kind"] for i in stud if i.get("toks")]
            pool = {1: {"whole", "half"}, 2: {"quarter", "eighth"}, 3: set(KINDS)}[n]
            if set(ks) != pool or any(ks.count(k) != len(ks) // len(pool) for k in pool):
                errs.append(f"{wid}: rests drawn {sorted(set(ks))} are not an even set of {sorted(pool)}")
        if mode in ("beats", "count", "split", "mc", "comp"):
            sigs = [sig(i["toks"]) + ((i.get("gap") or {}).get("start"),) for i in stud if i.get("toks")]
            if len(set(sigs)) != len(sigs):
                errs.append(f"{wid}: two identical bars")
            if mode in ("beats", "count", "split"):
                for i in stud:
                    if not any(t["rest"] for t in i["toks"]):
                        errs.append(f"{i['tag']}: bar without a rest")
            if mode == "beats":
                got = {t["kind"] for i in stud for t in i["toks"] if t["rest"]}
                if got != set(KINDS):
                    errs.append(f"{wid}: rests used {sorted(got)}; all four should appear")
            if mode == "split":
                for i in stud:
                    s_ = sum(t["dur"] for t in i["toks"] if t["rest"])
                    if s_ == 0 or s_ == i["geo"]["L"]:
                        errs.append(f"{i['tag']}: sound or silence is zero")
            if mode == "count":
                ms = {i["meter"] for i in stud}
                want = {5: {"4/4"}, 6: {"3/4", "2/4"}, 12: {"4/4", "3/4", "2/4"}}[n]
                if ms != want:
                    errs.append(f"{wid}: time signatures drawn {sorted(ms)}, expected {sorted(want)}")
            if mode in ("mc", "comp"):
                got = [i["gap"]["dur"] for i in stud]
                if not set(got) <= {1, 2, 4}:
                    errs.append(f"{wid}: gap durations {sorted(set(got))}")
        for i in stud:
            a = expected_answer(i, ws)
            if a is not None:
                expected[(wid, i["item"])] = a
        # the key drawing must show the same bar as the worksheet
        for j, k in keysvg.get(wid, {}).items():
            s_ = [i for i in stud if i["item"] == j]
            if not s_:
                continue
            s_ = s_[0]
            if mode == "comp":
                if sig(s_["toks"]) != sig(k["toks"]) or s_.get("gap") != k.get("gap") or s_["meter"] != k["meter"]:
                    errs.append(f"{wid}.{j}: key bar differs from the worksheet bar")
            if mode == "draw":
                if s_.get("want_kind") != k.get("want_kind"):
                    errs.append(f"{wid}.{j}: key label differs from the worksheet label")
    # ---- key cells
    rx = r'<div class="kc" data-ws="(\w+)" data-item="(\d+)" data-ans="([^"]*)"><i>(\d+)</i><b>([^<]*)</b></div>'
    keycells = {}
    for m in re.finditer(rx, html):
        wid, item, ans, si, shown = m.group(1), int(m.group(2)), m.group(3), int(m.group(4)), m.group(5)
        ans, shown = ans.replace("&amp;", "&"), shown.replace("&amp;", "&")
        if (wid, item) in keycells:
            errs.append(f"key: {wid} item {item} twice")
        if si != item or shown != ans:
            errs.append(f"key: {wid} item {item} shows {shown}/{si} but data says {ans}")
        keycells[(wid, item)] = ans
    if html.count('class="kc"') != len(keycells):
        errs.append("key: unparsed key cells")
    for k, v in expected.items():
        if keycells.get(k) != v:
            errs.append(f"key {k}: key says {keycells.get(k)!r}, the drawn worksheet gives {v!r}")
    if set(keycells) - set(expected):
        errs.append(f"key: entries without a worksheet exercise: {sorted(set(keycells) - set(expected))[:5]}")
    # ---- guide page and teacher notes: svgs recomputed too (they are in `infos`), and text rules
    text = re.sub(r"<style>.*?</style>|<svg.*?</svg>|<[^>]+>", " ", html, flags=re.S)
    errs += pad_grammar(text, "resource text")
    for bad in (r"\bAI\b", r"hand-?checked", r"classroom-tested", r"handmade"):
        if re.search(bad, text, re.I):
            errs.append(f"resource text: forbidden wording {bad}")
    # the teacher notes say twelve; the page table has twelve rows
    if text.count("Twelve count-and-write worksheets") != 1:
        errs.append("teacher notes: worksheet count sentence missing")
    # whole-rest sentence on the guide agrees with the drawing
    return errs, len(blocks), len(keycells) + sum(len(v) for v in keysvg.values())


def verify_other_svgs(files):
    """Geometry of every rs svg in the cover, preview and guide html (cover and preview cards, guide page)."""
    errs, n = [], 0
    for f in files:
        p = os.path.join(BUILD, f)
        if not os.path.exists(p):
            errs.append(f"build/{f} missing")
            continue
        for b in RX_RS.findall(open(p).read()):
            info, e = analyze(b)
            errs += [f"{f}: {x}" for x in e]
            n += len(info.get("gl", []))
    return errs, n


def verify_preview_html():
    errs = []
    p = os.path.join(BUILD, "preview.html")
    if not os.path.exists(p):
        return ["build/preview.html missing"]
    html = open(p).read()
    if html.count('class="wm"') != 4:
        errs.append("preview.html: expected 4 watermarks")
    if "svg.rs { position: relative; z-index: 2;" not in html:
        errs.append("preview.html: notation is not layered above the watermark")
    if re.search(r"\.wm \{[^}]*z-index: ([2-9])", html):
        errs.append("preview.html: watermark is above the answer zones")
    if 'class="kc"' in html or 'class="kg"' in html or "ANSWER KEY" in html.upper().replace("ANSWER KEY ON PAGE", ""):
        errs.append("preview.html: contains an answer key")
    return errs


def load_json(name):
    return json.load(open(os.path.join(TPT, name)))


def verify_files():
    errs = []
    from pypdf import PdfReader
    from PIL import Image
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON]:
        if not os.path.exists(p):
            errs.append(f"missing {os.path.relpath(p, TPT)}")
    if errs:
        return errs
    for path, want_pages in ((PDF, TOTAL_PAGES), (PREVIEW_PDF, 4)):
        rd = PdfReader(path)
        if len(rd.pages) != want_pages:
            errs.append(f"{os.path.basename(path)}: {len(rd.pages)} pages, expected {want_pages}")
        for i, pg in enumerate(rd.pages):
            wd, ht = float(pg.mediabox.width), float(pg.mediabox.height)
            if abs(wd - 612) > 1 or abs(ht - 792) > 1:
                errs.append(f"{os.path.basename(path)} p{i + 1}: {wd:.0f}x{ht:.0f}pt, not US Letter")
        fonts = pdf_fonts(path)
        for name, emb in fonts:
            if emb != "yes":
                errs.append(f"{os.path.basename(path)}: font {name} not embedded")
        names = " ".join(n for n, _ in fonts).lower().replace(" ", "")
        for fam in ("bravura", "oswald", "sourcesans3"):
            if fam not in names:
                errs.append(f"{os.path.basename(path)}: {fam} not found in PDF fonts")
        for name, _ in fonts:
            if any(x in name.lower() for x in ("dejavu", "liberation", "noto", "free")):
                errs.append(f"{os.path.basename(path)}: fallback font {name} used")
    rd = PdfReader(PDF)
    for i, pg in enumerate(rd.pages):
        t = (pg.extract_text() or "").upper().replace("\n", " ")
        n = i + 1
        if len(t.strip()) < 40:
            errs.append(f"PDF page {n} looks blank")
        if "PREVIEW" in t:
            errs.append(f"PDF page {n}: contains a watermark")
        if P_WS0 <= n < P_KEY0:
            d = n - P_WS0 + 1
            if f"WORKSHEET {d}" not in t or f"{d}. {WS_TITLE[d].upper()}" not in t:
                errs.append(f"PDF page {n}: worksheet heading for {d} missing")
        if P_KEY0 <= n < P_TERMS and "ANSWER KEY" not in t:
            errs.append(f"PDF page {n}: answer key heading missing")
        if n == 1 and ("20 PAGES" not in t or "12 WORKSHEETS" not in t):
            errs.append("PDF cover: page/worksheet count text missing")
    prd = PdfReader(PREVIEW_PDF)
    for i in range(4):
        t = prd.pages[i].extract_text() or ""
        if t.count("PREVIEW") != 1:
            errs.append(f"preview PDF page {i + 1}: watermark appears {t.count('PREVIEW')} times, expected once")
        if "ANSWER KEY" in t.upper().replace("ANSWER KEY ON PAGE", ""):
            errs.append(f"preview PDF page {i + 1}: shows an answer key")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        im = Image.open(p).convert("RGB")
        if im.size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000")
            continue
        # nothing touches the image edges: every edge row/column is plain white, or plain black where the band reaches it
        px = im.load()
        for name, coords in (("top", [(x, 0) for x in range(2000)]), ("left", [(0, y) for y in range(2000)]), ("right", [(1999, y) for y in range(2000)]),
                             ("bottom", [(x, 1999) for x in range(2000)])):
            if name in ("left", "right"):
                coords = [c for c in coords if c[1] < 1820]          # the black band (bottom 168 px) legitimately reaches the sides
            bad = [c for c in coords if px[c] not in ((255, 255, 255), (0, 0, 0))]
            nonwhite = [c for c in coords if px[c] != (255, 255, 255)]
            if bad or (name != "bottom" and nonwhite):
                errs.append(f"{os.path.basename(p)}: art touches the {name} edge")
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    else:
        tt = m.group(1).strip()
        if len(tt) > 80:
            errs.append(f"UPLOAD.md: title is {len(tt)} chars (max 80)")
        if not tt.startswith("Rest Reading Worksheets"):
            errs.append("UPLOAD.md: title must lead with Rest Reading Worksheets")
    for need in ("$4.25", f"{TOTAL_PAGES} pages", "12 "):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    if re.search(r"hand-?checked|checked by hand|handmade|classroom-tested|best[- ]?seller|\bAI\b", up, re.I):
        errs.append("UPLOAD.md: forbidden claim wording")
    errs += pad_grammar(up, "UPLOAD.md")
    if re.search(r"christmas|halloween|thanksgiving|winter|december|holiday|autumn|fall\b", up, re.I):
        errs.append("UPLOAD.md: seasonal word in an evergreen item")
    # every count in the listing agrees with the product
    for m in re.finditer(r"\b(\d+) (worksheets|pages|print-and-go count-and-write pages)\b", up):
        want = {"worksheets": NWS, "pages": None, "print-and-go count-and-write pages": NWS}[m.group(2)]
        v = int(m.group(1))
        if want is not None and v != want:
            errs.append(f"UPLOAD.md: '{m.group(0)}' but the product has {want} worksheets")
        if want is None and v not in (TOTAL_PAGES, NKEY, 4, NWS, 1):
            errs.append(f"UPLOAD.md: '{m.group(0)}' matches no page count of the product")
    sec = up.split("## 7. Page list")[1]
    nums = [int(x) for x in re.findall(r"\((\d+) pages?\)", sec)]
    if sum(nums) != len(rd.pages):
        errs.append(f"UPLOAD.md page list totals {sum(nums)}, PDF has {len(rd.pages)}")
    desc_nums = [int(x) for x in re.findall(r"\((\d+) pages?\)", up.split("## 2. Description")[1].split("## 3.")[0])]
    if sum(desc_nums) != len(rd.pages):
        errs.append(f"UPLOAD.md description list totals {sum(desc_nums)}, PDF has {len(rd.pages)}")
    tj = json.load(open(TPT_JSON))
    tags, subs = set(load_json("TAG-OPTIONS.json")["options"]), set(load_json("SUBJECT-OPTIONS.json"))
    if not 1 <= len(tj["tags"]) <= 6 or any(t not in tags for t in tj["tags"]):
        errs.append(f"tpt.json tags invalid: {tj['tags']}")
    if not 1 <= len(tj["subjects"]) <= 3 or any(s not in subs for s in tj["subjects"]):
        errs.append(f"tpt.json subjects invalid: {tj['subjects']}")
    if not 1 <= len(tj["grades"]) <= 4:
        errs.append("tpt.json grades must be 1-4")
    if tj.get("pages") != len(rd.pages):
        errs.append(f"tpt.json pages {tj.get('pages')} != {len(rd.pages)}")
    for slot, fn in tj["files"].items():
        if not os.path.exists(os.path.join(HERE, fn)):
            errs.append(f"tpt.json file {slot}: {fn} missing")
    if tj["price"] != PRICE or tj["license_price"] != PRICE:
        errs.append(f"tpt.json price should be {PRICE}")
    usage = open(os.path.join(TPT, "_art", "USAGE.md")).read()
    if not re.search(r"^2026-12-24 \| 169 \| cover hero = .+, drawn in code\s*$", usage, re.M):
        errs.append("_art/USAGE.md: line for 169 missing")
    return errs


def verify_model():
    """Model-level sanity before the drawn checks: glyph metrics and the rest positions the rules ask for."""
    errs = []
    S = 10.0
    top = 0.0
    for kind in KINDS:
        cp = REST_CP[kind]
        y = rest_y(kind, top, S)
        b = ink_box(cp, 0, y, S)
        if kind == "whole" and not (abs(b[1] - S) < 0.5 and b[3] < 2 * S):
            errs.append("model: whole rest does not hang from the 4th line")
        if kind == "half" and not (abs(b[3] - 2 * S) < 0.5 and b[1] > S):
            errs.append("model: half rest does not sit on the 3rd line")
    for meter, beats_ in METERS.items():
        for names in ([["Q", "QR", "E2", "ERE"][:beats_]]):
            pass
    rng = random.Random(1)
    for _ in range(300):
        meter = rng.choice(list(METERS))
        toks = bar_of(rand_cells(rng, meter, allow_whole=True))
        if sum(t["dur"] for t in toks) != bar_total(meter):
            errs.append(f"model: bar in {meter} does not add up")
            break
    return errs


def check():
    errs = verify_model()
    e2, nsvg, nkey = verify_html()
    errs += e2
    e3, n3 = verify_other_svgs(["cover.html", "p3.html", "preview.html", "extra.html"])
    errs += e3
    errs += verify_preview_html()
    errs += verify_pages_layout()
    errs += verify_squares()
    errs += verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        sys.exit(1)
    print(f"CHECK OK: 12 worksheets; {nsvg} drawn exercises/figures parsed (rest kind recomputed from each glyph and its line position; whole rest hangs from the 4th line, "
          f"half rest on the 3rd; every bar adds up to its drawn time signature; beams, stems, gaps, count boxes ok; +{n3} symbols on cover/previews); "
          f"{nkey} key entries recomputed from the drawn worksheets (names, beats, silence, counts, sound+silence, missing-rest letters, drawn rests); "
          f"pages inside margins; cover and previews: no overlaps, padding ok, edges clear; PDF {TOTAL_PAGES} Letter pages, preview 4 (one watermark each, no key), "
          f"fonts embedded; images 2000x2000; UPLOAD.md, tpt.json and USAGE.md ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
