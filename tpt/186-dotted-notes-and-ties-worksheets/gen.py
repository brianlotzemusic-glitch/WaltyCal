#!/usr/bin/env python3
"""Dotted Notes and Ties Worksheets (TpT 186): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   re-read every staff from the rendered HTML and verify the worksheets, keys, layout and images

12 worksheets (grades 4-8, 2/4 3/4 4/4): what a dot does, count-and-write beats under notes, add the dot to make the bar full, tie across a
barline and count the total, spot the mistake, complete the bar, mixed review. Whole, half, quarter and eighth notes, dotted half and dotted quarter
notes, and ties across barlines are the only notation drawn (no rests, no sixteenths, no dotted eighths, no slurs).

`--check` does not trust the data: it parses every staff of the rendered HTML (noteheads, dots, beams, ties, barlines, gaps, boxes), adds every bar
up against its meter, recomputes every answer in the key from the notation of the student pages, checks every page reference and every count the
text claims, checks that nothing drawn comes closer than GAP to anything else, and that the rasters are not stale.
"""
import json
import math
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from html import escape, unescape

from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "dotted-notes-and-ties-worksheets"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#6F3B1B"   # cocoa brown: none of the covers 173-185 is brown (rose, yellow, slate, sand, red, tangerine, purple, wine, green, navy, lime, teal)
LIGHT = "#F2CFA6"    # light tint of the accent for dots on the black band and the tie highlight
TITLE = "Dotted Notes and Ties"
LISTING_TITLE = "Dotted Notes and Ties Worksheets | Rhythm Counting, Add the Dot, Tie | Gr 4-8"
PRICE = "4.50"
GRADES_TXT = "4\u20138"
EN = "\u2013"
TAGS = ["Worksheets", "Printables", "Activities", "Assessment", "Handouts"]
SUBJECTS = ["Music", "Instrumental Music"]
GRADES = ["4th-grade", "5th-grade", "6th-grade", "7th-grade"]

# ------------------------------------------------------------------ drawing constants
S = 7.0              # staff space in pt
STAFF_X0 = 22.0
Y0 = 29.0            # staff line y
SW = 0.13 * S        # stem and beam stroke
BEAM_T = 0.5 * S
BAR_UP, BAR_DN = 2.0 * S, 0.5 * S
BAR_W = 1.1
KSLOT = 14.0         # room per eighth-note unit
MINSLOT = 22.0
BOXSLOT = 28.0       # smallest slot of a note that has a write-in box under it
PADL, PADR = 8.0, 9.0
GMAX = 6.5
GTARGET = 2.4
GAP = 2.8            # pt: 8 px at 250 dpi is 2.3 pt; minimum clear space between drawn things
TIE_DY, TIE_H, TIE_T = 7.2, 5.6, 2.0
BOX_W, BOX_H, BOX_TOP = 24.0, 15.0, 15.0     # write-in box under a note (top offset from the staff line)
SVG_W = 540.0

UNITS = {"w": 8, "h": 4, "q": 2, "e": 1}                  # eighth-note units
KIND = {"w": "whole", "h": "half", "q": "quarter", "e": "eighth"}
HEAD_W = {"whole": 1.688, "half": 1.18, "quarter": 1.18, "eighth": 1.18}
NOTE_GLYPH = {"whole": 0xE1D2, "half": 0xE1D3, "quarter": 0xE1D5, "eighth": 0xE1D7}
HEAD_GLYPH = 0xE0A4
DOT_GLYPH = 0xE1E7
DIGIT = 0xE080
DIGIT_W = 1.8
METERS = {"2/4": (2, 4), "3/4": (3, 4), "4/4": (4, 4)}
MU = {"2/4": 4, "3/4": 6, "4/4": 8}                        # eighth units in a bar
NAME = {"w": "whole", "h": "half", "q": "quarter", "e": "eighth"}


@dataclass
class Tok:
    sym: str            # w h q e
    dot: bool
    start: int
    tie_next: bool = False
    tied: bool = False
    hl: str = ""        # "", "dot" or "note": drawn in the accent colour

    @property
    def kind(self):
        return KIND[self.sym]

    @property
    def u(self):
        b = UNITS[self.sym]
        return b * 3 // 2 if self.dot else b


@dataclass
class Bar:
    toks: list
    gap: tuple = None   # (index, units): a dashed gap drawn before toks[index]


def fmt_b(u):
    """Eighth units -> beats text (2 units = 1 beat)."""
    w, h = divmod(u, 2)
    if h:
        return f"{w}\u00bd" if w else "\u00bd"
    return str(w)


def tok_name(sym, dot):
    return ("dotted " if dot else "") + NAME[sym] + " note"


def mk_bar(src, tied_in=False, hl=None, gap=None):
    """'q. e e~' -> Bar. ~ after the last token ties it to the next bar. hl: {index: 'dot'|'note'}. gap: (index, units) before toks[index]."""
    toks, pos = [], 0
    words = src.split()
    for i, w in enumerate(words):
        tie = w.endswith("~")
        w = w.rstrip("~")
        dot = w.endswith(".")
        w = w[:-1] if dot else w
        if gap is not None and gap[0] == i:
            pos += gap[1]
        t = Tok(w, dot, pos, tie_next=tie, tied=(tied_in and i == 0), hl=(hl or {}).get(i, ""))
        toks.append(t)
        pos += t.u
    return Bar(toks, gap)


def bar_units(b):
    return sum(t.u for t in b.toks) + (b.gap[1] if b.gap else 0)


def build_bars(srcs):
    """List of bar strings -> [Bar]; a '~' at the end of a bar ties its last note to the first note of the next bar."""
    out, tied = [], False
    for s in srcs:
        b = mk_bar(s, tied_in=tied)
        tied = b.toks[-1].tie_next
        out.append(b)
    assert not tied, srcs
    return out


def aligned(bar):
    """Beaming sense: an eighth starts on a beat only when it pairs with the next eighth; it starts off the beat only as the second of a pair or right after a dotted quarter."""
    ts = bar.toks
    for i, t in enumerate(ts):
        if t.sym != "e":
            if t.start % 2:
                return False
            continue
        if t.start % 2 == 0:
            if not (i + 1 < len(ts) and ts[i + 1].sym == "e" and ts[i + 1].start == t.start + 1):
                return False
        else:
            p = ts[i - 1] if i else None
            if not (p and ((p.sym == "e" and p.start == t.start - 1 and p.start % 2 == 0) or (p.sym == "q" and p.dot and p.start == t.start - 3))):
                return False
    return True


# ------------------------------------------------------------------ glyph geometry
_BRAV = TTFont(os.path.join(FONTS, "bravura.woff2"))
_CMAP, _GS, _UPM = _BRAV.getBestCmap(), _BRAV.getGlyphSet(), _BRAV["head"].unitsPerEm
_BOUNDS = {}


def glyph_bounds(cp):
    if cp not in _BOUNDS:
        bp = BoundsPen(_GS)
        _GS[_CMAP[cp]].draw(bp)
        _BOUNDS[cp] = bp.bounds
    return _BOUNDS[cp]


def gbox(cp, x, y, size):
    x0, y0, x1, y1 = glyph_bounds(cp)
    k = size / _UPM
    return (x + x0 * k, y - y1 * k, x + x1 * k, y - y0 * k)


def _adv(fontfile, chars):
    f = TTFont(os.path.join(FONTS, fontfile))
    cm, hm, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    return {ch: hm[cm[ord(ch)]][0] / upm for ch in chars}


LAB_ADV = _adv("oswald-latin-700-normal.woff2", "0123456789\u00bd.")
CAP = 0.81


def fx(v):
    return f"{v:.2f}"


def g(cp, x, y, size, fill="#000", cls="gl"):
    return f'<text class="{cls}" data-cp="{cp:X}" x="{x:.2f}" y="{y:.2f}" font-family="Bravura" font-size="{size:.2f}" fill="{fill}">&#x{cp:X};</text>'


def rect_overlap_gap(a, b):
    dx = max(b[0] - a[2], a[0] - b[2], 0)
    dy = max(b[1] - a[3], a[1] - b[3], 0)
    return math.hypot(dx, dy)


GEO_ERRS = []


def geo_check(parts, name):
    """parts: [(object id, label, box)]. Two parts of different objects must stay GAP apart."""
    for i in range(len(parts)):
        for k in range(i + 1, len(parts)):
            a, b = parts[i], parts[k]
            if a[0] == b[0]:
                continue
            d = rect_overlap_gap(a[2], b[2])
            if d < GAP - 1e-6:
                GEO_ERRS.append(f"{name}: {a[1]} and {b[1]} are {d:.2f} pt apart (< {GAP})")


# ------------------------------------------------------------------ layout
def slot_of(t, boxes):
    return max(BOXSLOT if boxes else MINSLOT, KSLOT * t.u)


def gap_slot(gp):
    return max(36.0, KSLOT * gp[1])


def bar_content(b, boxes):
    c = sum(slot_of(t, boxes) for t in b.toks)
    if b.gap:
        c += gap_slot(b.gap)
    return c


def ts_w():
    return DIGIT_W * S


def sys_first(meter):
    return STAFF_X0 + 6 + ts_w() + 8 if meter else STAFF_X0 + 14


def choose_w(bars, meter, boxes, full=False):
    first = sys_first(meter)
    fixed = (PADL + PADR) * len(bars)
    content = sum(bar_content(b, boxes) for b in bars)
    w = first + fixed + content * GTARGET + 8
    if full:
        return SVG_W
    return min(SVG_W, w)


def geometry(bars, meter, boxes, w):
    first = sys_first(meter)
    fixed = (PADL + PADR) * len(bars)
    content = sum(bar_content(b, boxes) for b in bars)
    gs = (w - 8 - first - fixed) / content
    xs, ranges, x = [], [], first
    for b in bars:
        cw = bar_content(b, boxes) * gs
        m0, m1 = x, x + PADL + cw + PADR
        cur, row = m0 + PADL, []
        gx = None
        for i, t in enumerate(b.toks):
            if b.gap and b.gap[0] == i:
                gx = (cur, cur + gap_slot(b.gap) * gs)
                cur += gap_slot(b.gap) * gs
            sl = slot_of(t, boxes) * gs
            row.append(cur + sl / 2)
            cur += sl
        if b.gap and b.gap[0] == len(b.toks):
            gx = (cur, cur + gap_slot(b.gap) * gs)
        xs.append((row, gx))
        ranges.append((m0, m1))
        x = m1
    return xs, ranges, gs


def beat_runs(bar):
    """Runs of two eighths inside one beat (they are beamed); other eighths carry a flag."""
    runs, ts = [], bar.toks
    i = 0
    while i < len(ts):
        if ts[i].sym == "e" and i + 1 < len(ts) and ts[i + 1].sym == "e" and ts[i].start // 2 == ts[i + 1].start // 2 and ts[i + 1].start == ts[i].start + 1:
            runs.append((i, i + 1))
            i += 2
        else:
            i += 1
    return runs


def stem_right(cx):
    return cx + HEAD_W["quarter"] * S / 2


def tie_path(x1, x2, y):
    a, b = x1 + 2.6, x2 - 2.6
    ys = y + TIE_DY
    k = min(0.3 * (b - a), 14.0)
    h = TIE_H
    d = (f"M{a:.2f} {ys:.2f} C{a + k:.2f} {ys + h:.2f} {b - k:.2f} {ys + h:.2f} {b:.2f} {ys:.2f} "
         f"C{b - k:.2f} {ys + h - TIE_T:.2f} {a + k:.2f} {ys + h - TIE_T:.2f} {a:.2f} {ys:.2f}Z")
    return d, (a, ys, b, ys + 0.75 * h)


def ts_glyphs(meter, x, y0, parts, oid):
    n, d = METERS[meter]
    out = []
    for txt, dy in ((str(n), -S), (str(d), S)):
        cp = DIGIT + int(txt)
        out.append(g(cp, x, y0 + dy, 4 * S, cls="ts"))
        parts.append((oid, f"time signature {txt}", gbox(cp, x, y0 + dy, 4 * S)))
    return "".join(out)


def label_w(txt, fs):
    return sum(LAB_ADV[ch] for ch in txt) * fs


def system_svg(bars, meter, mode="blank", boxes=False, vals=None, w=None, sid="", full=False, only_tied_boxes=False, cls="ex", ring=None):
    """One line of 1-2 bars (meter None: a loose row of notes without barlines).
    mode 'blank' = what students see; 'key' = write-in boxes filled in, accent items drawn.
    boxes: write-in box under every note (or only under tied notes when only_tied_boxes)."""
    if w is None:
        w = choose_w(bars, meter, boxes, full)
    xs, ranges, gs = geometry(bars, meter, boxes, w)
    if gs < 1.0 - 1e-6:
        raise SystemExit(f"system {sid}: bars do not fit ({gs:.2f})")
    if gs > GMAX:
        raise SystemExit(f"system {sid}: too stretched ({gs:.2f})")
    has_box = boxes or only_tied_boxes
    has_tie = any(t.tie_next for b in bars for t in b.toks)
    has_gap = any(b.gap for b in bars)
    h = Y0 + (BOX_TOP + BOX_H + 4 if has_box else (TIE_DY + TIE_H + 6 if has_tie else (17 if has_gap else 10)))
    parts, out = [], []
    uid = 0

    def nid():
        nonlocal uid
        uid += 1
        return uid

    out.append(f'<svg class="{cls}" data-sys="{sid}" data-mode="{mode}" data-meter="{meter or ""}" data-w="{w:.1f}" data-h="{h:.1f}" '
               f'xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}" width="{w:.1f}pt" height="{h:.1f}pt" style="display:block;overflow:hidden">')
    out.append(f'<line class="staff" x1="{STAFF_X0}" y1="{Y0}" x2="{w - 1:.1f}" y2="{Y0}" stroke="#000" stroke-width="{0.16 * S:.2f}"/>')
    if meter:
        parts.append((nid(), "left barline", (STAFF_X0 - 0.55, Y0 - BAR_UP, STAFF_X0 + 0.55, Y0 + BAR_DN)))
        out.append(f'<line class="bar0" x1="{STAFF_X0}" y1="{Y0 - BAR_UP:.2f}" x2="{STAFF_X0}" y2="{Y0 + BAR_DN:.2f}" stroke="#000" stroke-width="{BAR_W}"/>')
        out.append(f'<g class="tsg" data-meter="{meter}">{ts_glyphs(meter, STAFF_X0 + 6, Y0, parts, nid())}</g>')
    flat = []
    for mi, b in enumerate(bars):
        row, gx = xs[mi]
        mdesc = f'data-meter="{meter or ""}" data-gap="{b.gap[1] if b.gap else 0}"'
        out.append(f'<g class="meas" {mdesc}>')
        runs = beat_runs(b)
        in_run = {i: r for r in runs for i in r}
        run_obj = {r: nid() for r in runs}
        for i, t in enumerate(b.toks):
            cx = row[i]
            obj = run_obj[in_run[i]] if i in in_run else nid()
            col = ACCENT if t.hl == "note" else "#000"
            dcol = ACCENT if t.hl in ("dot", "note") else "#000"
            hw = HEAD_W[t.kind] * S
            out.append(f'<g class="tok" data-kind="{t.sym}" data-dot="{int(t.dot)}" data-u="{t.u}" data-tie="{int(t.tie_next)}" data-tied="{int(t.tied)}" data-hl="{t.hl}" data-x="{cx:.2f}">')
            if i in in_run:
                out.append(g(HEAD_GLYPH, cx - hw / 2, Y0, 4 * S, col))
                parts.append((obj, "eighth head", gbox(HEAD_GLYPH, cx - hw / 2, Y0, 4 * S)))
                top = Y0 - 3.5 * S
                sx = stem_right(cx) - SW / 2
                out.append(f'<line class="stem" x1="{sx:.2f}" y1="{Y0 - 0.168 * S:.2f}" x2="{sx:.2f}" y2="{top:.2f}" stroke="{col}" stroke-width="{SW:.2f}"/>')
                parts.append((obj, "stem", (sx - SW / 2, top, sx + SW / 2, Y0)))
            else:
                out.append(g(NOTE_GLYPH[t.kind], cx - hw / 2, Y0, 4 * S, col))
                parts.append((obj, f"{t.kind} note", gbox(NOTE_GLYPH[t.kind], cx - hw / 2, Y0, 4 * S)))
            if t.dot:
                dx = cx - hw / 2 + hw + 0.35 * S
                out.append(g(DOT_GLYPH, dx, Y0 - 0.5 * S, 4 * S, dcol, "dot"))
                parts.append((obj, "dot", gbox(DOT_GLYPH, dx, Y0 - 0.5 * S, 4 * S)))
            out.append("</g>")
            flat.append((mi, i))
            show = boxes or (only_tied_boxes and (t.tie_next or t.tied))
            if show:
                bx0, by0 = cx - BOX_W / 2, Y0 + BOX_TOP
                bo = nid()
                parts.append((bo, "write-in box", (bx0 - 0.5, by0 - 0.5, bx0 + BOX_W + 0.5, by0 + BOX_H + 0.5)))
                txt = fmt_b(t.u) if (mode == "key") else ""
                out.append(f'<g class="box" data-val="{fmt_b(t.u)}" data-shown="{escape(txt)}"><rect x="{bx0:.2f}" y="{by0:.2f}" width="{BOX_W}" height="{BOX_H}" rx="2" fill="#fff" stroke="#000" stroke-width="1"/>')
                if txt:
                    fs = 11.5
                    out.append(f'<text x="{cx:.2f}" y="{by0 + BOX_H - 2.9:.2f}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{fs}" fill="{ACCENT}">{txt}</text>')
                    tw = label_w(txt, fs)
                    top_t = by0 + BOX_H - 2.9 - CAP * fs
                    if tw > BOX_W - 2 * GAP or top_t < by0 + GAP - 0.2:
                        GEO_ERRS.append(f"{sid}: value {txt} does not fit its box")
                out.append("</g>")
        if b.gap:
            gi = b.gap[0]
            gx0, gx1 = gx
            pad = 5.0
            out.append(f'<g class="gap" data-u="{b.gap[1]}"><rect x="{gx0 + pad:.2f}" y="{Y0 - 14:.2f}" width="{gx1 - gx0 - 2 * pad:.2f}" height="28" rx="3" fill="none" stroke="#000" stroke-width="1" stroke-dasharray="3 2.5"/></g>')
            parts.append((nid(), "gap box", (gx0 + pad - 0.5, Y0 - 14.5, gx1 - pad + 0.5, Y0 + 14.5)))
        for (i, j) in beat_runs(b):
            r0, r1 = stem_right(row[i]), stem_right(row[j])
            top = Y0 - 3.5 * S
            bo = nid()
            out.append(f'<rect class="beam" x="{r0 - SW:.2f}" y="{top:.2f}" width="{r1 - (r0 - SW):.2f}" height="{BEAM_T:.2f}" fill="{"#000"}"/>')
            parts.append((run_obj[(i, j)], "beam", (r0 - SW, top, r1, top + BEAM_T)))
        out.append("</g>")
    # ties
    tie_parts = []
    for mi, b in enumerate(bars):
        for i, t in enumerate(b.toks):
            if t.tie_next:
                assert i == len(b.toks) - 1 and mi + 1 < len(bars), "a tie must cross a barline"
                x1, x2 = xs[mi][0][i], xs[mi + 1][0][0]
                d, box = tie_path(x1, x2, Y0)
                out.append(f'<path class="tie" data-from="{mi}:{i}" data-to="{mi + 1}:0" d="{d}" fill="{ACCENT if mode == "key" and False else "#000"}"/>')
                parts.append((nid(), "tie", box))
    # barlines
    for mi in range(len(bars)):
        if not meter:
            break
        bx = ranges[mi][1]
        if mi == len(bars) - 1:
            x1, x2 = w - 6.5, w - 3.8
            out.append(f'<line class="barend1" x1="{x1:.1f}" y1="{Y0 - BAR_UP:.2f}" x2="{x1:.1f}" y2="{Y0 + BAR_DN:.2f}" stroke="#000" stroke-width="{BAR_W}"/>')
            out.append(f'<line class="barend2" x1="{x2:.1f}" y1="{Y0 - BAR_UP:.2f}" x2="{x2:.1f}" y2="{Y0 + BAR_DN:.2f}" stroke="#000" stroke-width="3"/>')
            parts.append((nid(), "final barline", (x1 - 0.55, Y0 - BAR_UP, x2 + 1.5, Y0 + BAR_DN)))
        else:
            out.append(f'<line class="bar" x1="{bx:.1f}" y1="{Y0 - BAR_UP:.2f}" x2="{bx:.1f}" y2="{Y0 + BAR_DN:.2f}" stroke="#000" stroke-width="{BAR_W}"/>')
            parts.append((nid(), "barline", (bx - 0.55, Y0 - BAR_UP, bx + 0.55, Y0 + BAR_DN)))
    out.append("</svg>")
    geo_check(parts, sid)
    return "".join(out)


def options_svg(opts, sid, correct=None, mode="blank"):
    """Answer choices A-D: one note each on a loose staff line, letter under it. opts = list of 'q' / 'q.' strings."""
    slot = 56.0
    w = 14 + slot * len(opts)
    h = Y0 + 30
    parts, out = [], []
    out.append(f'<svg class="ex" data-sys="{sid}" data-mode="{mode}" data-meter="" data-opts="1" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}" '
               f'width="{w:.1f}pt" height="{h:.1f}pt" style="display:block;overflow:hidden">')
    out.append(f'<line class="staff" x1="2" y1="{Y0}" x2="{w - 2:.1f}" y2="{Y0}" stroke="#000" stroke-width="{0.16 * S:.2f}"/>')
    for k, o in enumerate(opts):
        dot = o.endswith(".")
        sym = o.rstrip(".")
        t = Tok(sym, dot, 0)
        cx = 7 + slot * k + slot / 2 - 4
        hw = HEAD_W[t.kind] * S
        on = (correct == k and mode == "key")
        col = ACCENT if on else "#000"
        out.append(f'<g class="tok" data-kind="{sym}" data-dot="{int(dot)}" data-u="{t.u}" data-tie="0" data-tied="0" data-hl="" data-x="{cx:.2f}">')
        out.append(g(NOTE_GLYPH[t.kind], cx - hw / 2, Y0, 4 * S, col))
        parts.append((10 * k + 1, "option note", gbox(NOTE_GLYPH[t.kind], cx - hw / 2, Y0, 4 * S)))
        if dot:
            dx = cx - hw / 2 + hw + 0.35 * S
            out.append(g(DOT_GLYPH, dx, Y0 - 0.5 * S, 4 * S, col, "dot"))
            parts.append((10 * k + 1, "dot", gbox(DOT_GLYPH, dx, Y0 - 0.5 * S, 4 * S)))
        out.append("</g>")
        letter = "ABCD"[k]
        lx = 7 + slot * k + slot / 2 - 4
        ly = Y0 + 25
        fs = 13.0
        out.append(f'<text class="optl" data-letter="{letter}" x="{lx:.2f}" y="{ly}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{fs}" fill="{ACCENT if on else "#000"}">{letter}</text>')
        lw = sum(LAB_ADV.get(c, 0.62) for c in "0") * fs * 0 + 0.62 * fs
        parts.append((10 * k + 2, "letter", (lx - lw / 2, ly - CAP * fs, lx + lw / 2, ly + 0.04 * fs)))
    out.append("</svg>")
    geo_check(parts, sid)
    return "".join(out)


# ------------------------------------------------------------------ content: the twelve worksheets
@dataclass
class Item:
    kind: str                 # count, adddot, tie, mistake, extradot, complete
    meter: str
    srcs: list                # bar strings (student state for adddot)
    extra: dict = field(default_factory=dict)


def I(kind, meter, *srcs, **extra):
    return Item(kind, meter, list(srcs), extra)


WS = {}   # number -> dict(title, how, parts=[(heading, [Item])])

# WS1 is custom (the dot and the numbers); WS 2-12 are lists of items
WS_TITLES = {
    1: "What a dot does",
    2: "Count and write: 2/4 and 3/4",
    3: "Count and write: 4/4",
    4: "Count and write: dotted notes",
    5: "Add the dot: make the bar full",
    6: "Add the dot: 4/4 bars",
    7: "Tie across the barline: count the total",
    8: "Tie across the barline: longer ties",
    9: "Spot the mistake: is the bar full?",
    10: "Spot the mistake: the extra dot",
    11: "Complete the bar",
    12: "Mixed review",
}

WS[2] = [I("count", "2/4", "h", "q q"), I("count", "2/4", "q e e", "e e q"), I("count", "2/4", "e e e e", "q. e"),
         I("count", "3/4", "h q", "q h"), I("count", "3/4", "q q q", "q q e e"), I("count", "3/4", "e e q q", "h.")]
WS[3] = [I("count", "4/4", "w", "h h"), I("count", "4/4", "h. q", "q h."), I("count", "4/4", "h q q", "q q h"),
         I("count", "4/4", "q h q", "q q q q"), I("count", "4/4", "q. e q q", "q q q. e"), I("count", "4/4", "h q. e", "e e h.")]
WS[4] = [I("count", "3/4", "q. e q", "q q. e"), I("count", "3/4", "q. e e e", "e e q. e"), I("count", "4/4", "q. e q. e", "q. e h"),
         I("count", "4/4", "q. e e e q", "q q. e q"), I("count", "4/4", "e e q. e q", "q. e e e e e"), I("count", "4/4", "h. e e", "e e e e q. e")]
WS[5] = [I("adddot", "2/4", "q e"), I("adddot", "3/4", "h", "q e e e"), I("adddot", "3/4", "e e q e"), I("adddot", "4/4", "h q", "q h")]
WS[6] = [I("adddot", "4/4", "h e e", "e e h"), I("adddot", "4/4", "h q e", "q e h"), I("adddot", "4/4", "e e e e q e", "q e e e e e"), I("adddot", "4/4", "e e q e e e")]
WS[7] = [I("tie", "2/4", "q q~", "q q"), I("tie", "2/4", "q e e~", "q q"), I("tie", "3/4", "q h~", "q h"),
         I("tie", "3/4", "q q q~", "h q"), I("tie", "4/4", "q q h~", "q h q"), I("tie", "4/4", "h h~", "h q q")]
WS[8] = [I("tie", "4/4", "h q q~", "h h"), I("tie", "4/4", "q q q q~", "w"), I("tie", "4/4", "h h~", "w"), I("tie", "3/4", "q q q~", "q. e q"),
         I("tie", "3/4", "q q. e~", "e e q q"), I("tie", "4/4", "q h.~", "q h q"), I("tie", "4/4", "q q q. e~", "q. e q q"), I("tie", "4/4", "h h~", "h. q")]
WS[9] = [I("mistake", "2/4", "q. q", "q. e"), I("mistake", "2/4", "h.", "q e"), I("mistake", "3/4", "h. q", "q q. e"),
         I("mistake", "3/4", "q q", "h."), I("mistake", "4/4", "h. q", "q q. q"), I("mistake", "4/4", "h. h", "q. e q. e")]
WS[10] = [I("extradot", "2/4", "q. q", "q. e"), I("extradot", "3/4", "h. q", "q. e q"), I("extradot", "3/4", "q. q q", "h."),
          I("extradot", "4/4", "h. h", "h. e e"), I("extradot", "4/4", "q. q q q", "q q q. e"), I("extradot", "4/4", "q q h.", "e e h.")]
# complete the bar: (meter, full bar, index of the removed note, options, index of the right option)
COMPLETE = [("2/4", "q q", 1, ["h", "q", "e", "q."], 1), ("2/4", "q. e", 0, ["q", "h", "q.", "e"], 2),
            ("3/4", "q h", 1, ["h", "q", "h.", "e"], 0), ("3/4", "h q", 0, ["h.", "q.", "q", "h"], 3),
            ("3/4", "q q. e", 1, ["q", "h", "q.", "e"], 2), ("4/4", "q. e q q", 0, ["q.", "q", "h", "h."], 0),
            ("4/4", "h. q", 0, ["h", "q.", "w", "h."], 3), ("4/4", "q h q", 1, ["q.", "h", "h.", "w"], 1)]
WS[11] = [I("complete", m, full, idx=idx, opts=opts, right=right) for (m, full, idx, opts, right) in COMPLETE]

# WS12 mixed review: sections of the same item types
WS12 = [("A. Count and write", [I("count", "3/4", "h.", "q. e e e")]),
        ("B. Add the dot", [I("adddot", "4/4", "q e h")]),
        ("C. Tie", [I("tie", "3/4", "q q q~", "q q q"), I("tie", "4/4", "h q q~", "q q h")]),
        ("D. Is it full?", [I("mistake", "4/4", "q. e h", "q q. q")]),
        ("E. Complete", [I("complete", "3/4", "q. e q", idx=0, opts=["q", "h", "q.", "e"], right=2)])]

# the dot in WS5 and WS6 and WS12: the student bars; the full bars come from dotting the one right note


# ------------------------------------------------------------------ analysis (answers are computed here, then compared with the rendered pages by --check)
def verdict(total_u, meter):
    return "full" if total_u == MU[meter] else ("many" if total_u > MU[meter] else "few")


def adddot_index(bar, meter):
    deficit = MU[meter] - bar_units(bar)
    cands = [i for i, t in enumerate(bar.toks) if not t.dot and t.sym in "hq" and t.u == 2 * deficit]
    assert len(cands) == 1, (cands, deficit)
    return cands[0]


def dotted_src(src, idx):
    ws = src.split()
    ws[idx] += "."
    return " ".join(ws)


def complete_student(item):
    """(student Bar with the gap, full Bar, removed Tok)."""
    words = item.srcs[0].split()
    idx = item.extra["idx"]
    full = mk_bar(item.srcs[0])
    removed = full.toks[idx]
    rest = " ".join(w for i, w in enumerate(words) if i != idx)
    return mk_bar(rest, gap=(idx, removed.u)), full, removed


def item_bars(item):
    if item.kind == "tie":
        return build_bars(item.srcs)
    if item.kind == "complete":
        return [complete_student(item)[0]]
    return [mk_bar(s) for s in item.srcs]


def analyze(item):
    """-> (answer string for data-ans, key text). The key text is shown on the answer key pages."""
    k, m = item.kind, item.meter
    bars = item_bars(item)
    if k == "count":
        parts, txt = [], []
        for n, b in enumerate(bars, 1):
            vals = [fmt_b(t.u) for t in b.toks]
            tot = fmt_b(bar_units(b))
            parts.append(",".join(vals) + "=" + tot)
            txt.append(f"bar {n}: " + " + ".join(vals) + f" = {tot}")
        return ";".join(parts), " · ".join(txt)
    if k == "adddot":
        parts, txt = [], []
        for n, b in enumerate(bars, 1):
            idx = adddot_index(b, m)
            t = b.toks[idx]
            now = fmt_b(bar_units(b))
            miss = fmt_b(MU[m] - bar_units(b))
            parts.append(f"{now}/{miss}/{idx}")
            nth = ["1st", "2nd", "3rd", "4th", "5th", "6th"][idx]
            txt.append(f"bar {n}: {now} beats now, {miss} beat{'s' if miss != '1' else ''} missing, dot the {NAME[t.sym]} note (the {nth} note)")
        return ";".join(parts), " · ".join(txt)
    if k == "tie":
        a, b2 = bars[0].toks[-1], bars[1].toks[0]
        tot = fmt_b(a.u + b2.u)
        return f"{fmt_b(a.u)}+{fmt_b(b2.u)}={tot}", f"{fmt_b(a.u)} + {fmt_b(b2.u)} = {tot} beats ({tok_name(a.sym, a.dot)} tied to a {tok_name(b2.sym, b2.dot)})"
    if k == "mistake":
        parts, txt = [], []
        word = {"full": "FULL", "many": "TOO MANY", "few": "TOO FEW"}
        for n, b in enumerate(bars, 1):
            v = verdict(bar_units(b), m)
            tot = fmt_b(bar_units(b))
            parts.append(f"{tot}/{v}")
            txt.append(f"bar {n}: {tot} beats, {word[v]}")
        return ";".join(parts), " · ".join(txt)
    if k == "extradot":
        parts, txt = [], []
        for n, b in enumerate(bars, 1):
            dots = [i for i, t in enumerate(b.toks) if t.dot]
            assert len(dots) == 1
            tot = bar_units(b)
            if tot == MU[m]:
                parts.append(f"{fmt_b(tot)}/ok")
                txt.append(f"bar {n}: {fmt_b(tot)} beats, the bar is OK")
            else:
                i = dots[0]
                t = b.toks[i]
                assert tot - (t.u - t.u * 2 // 3) == MU[m]
                parts.append(f"{fmt_b(tot)}/d{i}")
                nth = ["1st", "2nd", "3rd", "4th", "5th", "6th"][i]
                txt.append(f"bar {n}: {fmt_b(tot)} beats, the dot on the {nth} note (the {NAME[t.sym]} note) is extra; without it the bar has {fmt_b(MU[m])}")
        return ";".join(parts), " · ".join(txt)
    if k == "complete":
        stu, full, removed = complete_student(item)
        right = item.extra["right"]
        letter = "ABCD"[right]
        o = item.extra["opts"][right]
        sym = o.rstrip(".")
        assert Tok(sym, o.endswith("."), 0).u == removed.u
        return letter, f"{letter}: the {tok_name(sym, o.endswith('.'))} ({fmt_b(removed.u)} beats); the other notes add up to {fmt_b(bar_units(full) - removed.u)} of {fmt_b(MU[m])} beats"
    raise ValueError(k)


def verify_data():
    errs = []
    for n, items in list(WS.items()) + [(12, [it for _, its in WS12 for it in its])]:
        for q, it in enumerate(items, 1):
            m = it.meter
            try:
                bars = item_bars(it)
                analyze(it)
            except AssertionError as e:
                errs.append(f"ws{n} item {q}: {e}")
                continue
            if it.kind == "count":
                for b in bars:
                    if bar_units(b) != MU[m] or not aligned(b):
                        errs.append(f"ws{n}.{q}: count bar {[t.sym + ('.' if t.dot else '') for t in b.toks]} not full/aligned")
            if it.kind == "tie":
                for b in bars:
                    if bar_units(b) != MU[m] or not aligned(b):
                        errs.append(f"ws{n}.{q}: tie bar not full/aligned")
            if it.kind == "adddot":
                for s, b in zip(it.srcs, bars):
                    idx = adddot_index(b, m)
                    kb = mk_bar(dotted_src(s, idx))
                    if bar_units(kb) != MU[m] or not aligned(kb):
                        errs.append(f"ws{n}.{q}: dotted bar {s} not full/aligned")
                    # exactly one note can take the dot (checked by adddot_index); no other note, dotted, fills it either
                    fills = [i for i, t in enumerate(b.toks) if not t.dot and bar_units(b) + t.u // 2 == MU[m] and t.u % 2 == 0]
                    if fills != [idx]:
                        errs.append(f"ws{n}.{q}: more than one note fills {s}")
            if it.kind == "mistake":
                pass
            if it.kind == "extradot":
                for b in bars:
                    if sum(1 for t in b.toks if t.dot) != 1:
                        errs.append(f"ws{n}.{q}: extradot bar needs exactly one dot")
            if it.kind == "complete":
                stu, full, removed = complete_student(it)
                if bar_units(full) != MU[m] or not aligned(full):
                    errs.append(f"ws{n}.{q}: complete bar not full")
                us = [Tok(o.rstrip("."), o.endswith("."), 0).u for o in it.extra["opts"]]
                if us.count(removed.u) != 1 or us[it.extra["right"]] != removed.u or len(set(us)) != 4:
                    errs.append(f"ws{n}.{q}: options are not unique")
                if removed.sym not in "hq":
                    errs.append(f"ws{n}.{q}: removed note should be a half or quarter")
    extra = []
    return errs


# ------------------------------------------------------------------ pages
P_COVER, P_TEACH, P_GUIDE, P_REF = 1, 2, 3, 4
P_WS0 = 5
P_KEY0 = 17
P_TERMS = 20
TOTAL_PAGES = 20
NWS = 12


def p_ws(n):
    return P_WS0 + n - 1


def p_key(n):
    return P_KEY0 + (n - 1) // 4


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
.top { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.2pt solid #000; padding-bottom: 6pt; }
.top .t { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .01em; line-height: 1; font-size: 25pt; }
.top .t small { display: block; font-family: 'Oswald'; font-weight: 300; text-transform: none; font-size: 12pt; letter-spacing: 0; margin-top: 4pt; }
.tag { text-align: right; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag .lv.ak { background: ACCENT; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.nd { display: flex; gap: 10pt; align-items: flex-end; font-size: 12pt; margin: 8pt 0 3pt; }
.nd .ln { flex: 1; border-bottom: 1pt solid #000; height: 14pt; }
.how { font-size: 10.2pt; line-height: 1.25; margin: 4pt 0 2pt; }
.how b { font-weight: 700; }
.stack { flex: 1; display: flex; flex-direction: column; justify-content: space-between; padding: 3pt 0 4pt; }
.eb { }
.ebh { display: flex; align-items: baseline; gap: 9pt; border-bottom: .9pt solid #000; padding: 0 0 2pt; margin-bottom: 2pt; font-size: 10pt; white-space: nowrap; }
.ebh .en { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; background: #000; color: #fff; padding: 1pt 6pt 1.5pt; border-radius: 3pt; letter-spacing: .03em; }
.ebh .mt { font-family: 'Oswald'; font-weight: 700; font-size: 12pt; }
.ebh .sp { flex: 1; }
.ebn { font-size: 10pt; margin: 2pt 0 0; display: flex; align-items: baseline; gap: 7pt; white-space: nowrap; line-height: 1.5; }
.ebn b { font-weight: 700; }
.bl { display: inline-block; min-width: 32pt; border-bottom: 1pt solid #000; text-align: center; height: 13pt; line-height: 13pt; vertical-align: baseline; margin: 0 2pt; font-family: 'Oswald'; font-weight: 700; font-size: 11pt; }
.bl.k { color: ACCENT; border-bottom-color: ACCENT; }
.bl.s { min-width: 22pt; }
.opt { display: inline-block; border: 1.1pt solid #000; border-radius: 9pt; padding: 0 7pt; line-height: 14pt; font-family: 'Oswald'; font-weight: 500; font-size: 9pt; letter-spacing: .05em; text-transform: uppercase; }
.opt.on { background: ACCENT; color: #fff; border-color: ACCENT; }
.cplt { display: flex; align-items: center; gap: 10pt; }
.cplt .en { font-family: 'Oswald'; font-weight: 700; font-size: 11.5pt; background: #000; color: #fff; padding: 1pt 6pt 1.5pt; border-radius: 3pt; }
.cplt .mt { font-family: 'Oswald'; font-weight: 700; font-size: 12pt; }
.two { display: flex; gap: 14pt; }
.two .ebn { flex: 1; gap: 5pt; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 11pt 0 4pt; letter-spacing: .02em; }
.doc p, .doc li { font-size: 10.6pt; line-height: 1.32; margin: 0 0 4.5pt; }
.doc ul, .doc ol { margin: 0 0 4pt; padding-left: 16pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 8pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 9.8pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 3pt 6pt; text-align: left; vertical-align: middle; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; }
.doc td.c, .doc th.c { text-align: center; }
.small { font-size: 9.4pt !important; color: #333; }
.box { border: 1.3pt solid #000; border-radius: 6pt; padding: 6pt 9pt 3pt; margin: 4pt 0 6pt; }
.rl { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 10.5pt; margin: 5pt 0 1pt; letter-spacing: .03em; }
.page svg { flex-shrink: 0; }
.tn p, .tn li { font-size: 9.8pt; line-height: 1.26; margin-bottom: 3pt; }
.tn h2 { margin-top: 8pt; font-size: 13pt; }
.tn table { font-size: 9.4pt; }
.tn td, .tn th { padding: 2pt 5pt; }
.wx { border: 1.2pt solid #000; border-radius: 6pt; padding: 5pt 9pt 3pt; margin: 0 0 7pt; }
.wx h3 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; margin: 0 0 2pt; letter-spacing: .03em; }
.wx h3 .n { display: inline-block; background: ACCENT; color: #fff; padding: 0 6pt 1pt; border-radius: 3pt; margin-right: 5pt; }
.wx p { font-size: 10pt; line-height: 1.26; margin: 0 0 3pt; }
.wx .sv { display: flex; gap: 14pt; align-items: flex-end; margin: 2pt 0 2pt; }
.wx .sv .cap { font-family: 'Oswald'; font-weight: 500; font-size: 9pt; text-transform: uppercase; letter-spacing: .06em; margin-bottom: 1pt; }
.rule3 { display: flex; gap: 8pt; margin: 5pt 0 6pt; }
.rule3 > div { flex: 1; border: 1.2pt solid #000; border-radius: 6pt; padding: 5pt 8pt; font-size: 10pt; line-height: 1.25; }
.rule3 b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 10.5pt; display: block; margin-bottom: 1pt; }
.kw { margin: 0 0 6pt; }
.kw h3 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; margin: 0 0 2pt; padding-bottom: 1.5pt; border-bottom: 1pt solid #000; letter-spacing: .02em; }
.kw h3 span { font-weight: 300; text-transform: none; font-size: 9.5pt; }
.kr { font-size: 9.2pt; line-height: 1.22; margin: 0 0 1.4pt; padding-left: 14pt; text-indent: -14pt; }
.kr b { font-family: 'Oswald'; font-weight: 700; color: ACCENT; display: inline-block; width: 14pt; text-indent: 0; }
.kr i { font-style: normal; font-weight: 700; }
.kp { font-family: 'Oswald'; font-weight: 500; font-size: 9pt; text-transform: uppercase; letter-spacing: .05em; margin: 3pt 0 1pt; color: #000; }
.tr1 td { text-align: center; }
""".replace("ACCENT", ACCENT)


def wm_div(on):
    return '<div class="wm">PREVIEW</div>' if on else ""


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


def top_block(sub, tag, tagline, ak=False):
    return (f'<div class="top"><div class="t">{TITLE}<small>{sub}</small></div>'
            f'<div class="tag"><div class="lv{" ak" if ak else ""}">{tag}</div><div class="ln">{tagline}</div></div></div>')


def doc_head(h1, sub):
    return f'<div class="rule"><h1>{h1}</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">{sub}</div></div>'


def bl(text="", cls=""):
    c = "bl" + (" k" if text else "") + (f" {cls}" if cls else "")
    return f'<span class="{c}">{text}</span>'


def opt(txt, on=False):
    return f'<span class="opt{" on" if on else ""}">{txt}</span>'


def sysid(ws, n, extra=""):
    return f"ws{ws}.{n}{extra}"


NO_IDX = ["1st", "2nd", "3rd", "4th", "5th", "6th"]


def item_block(ws, n, it, label=""):
    """Student version of one item."""
    k, m = it.kind, it.meter
    sid = sysid(ws, n)
    head = f'<span class="en">{n}</span><span class="mt">{m}</span><span class="sp"></span>'
    lab = f'<span style="font-family:Oswald;font-weight:500;text-transform:uppercase;letter-spacing:.05em">{label}</span>' if label else ""
    attrs = f'class="eb" data-ws="{ws}" data-item="{n}" data-kind="{k}"'
    bars = item_bars(it)
    if k == "count":
        right = (lab + " " if lab else "") + "Totals: " + " ".join(f'bar {i} {bl()}' for i in range(1, len(bars) + 1))
        svg = system_svg(bars, m, "blank", boxes=True, sid=sid)
        return f'<div {attrs}><div class="ebh">{head}{right}</div>{svg}</div>'
    if k == "adddot":
        svg = system_svg(bars, m, "blank", sid=sid)
        rows = "".join(f'<div class="ebn"><b>Bar {i}</b> beats now {bl("", "s")} beats missing {bl("", "s")} the dot goes on the {bl("", "")} note</div>' for i in range(1, len(bars) + 1))
        return f'<div {attrs}><div class="ebh">{head}</div>{svg}{rows}</div>'
    if k == "tie":
        right = (lab + " " if lab else "") + f'Tied note: {bl("", "s")} + {bl("", "s")} = {bl("", "s")} beats'
        svg = system_svg(bars, m, "blank", sid=sid)
        return f'<div {attrs}><div class="ebh">{head}{right}</div>{svg}</div>'
    if k == "mistake":
        svg = system_svg(bars, m, "blank", sid=sid)
        rows = "".join(f'<div class="ebn"><b>Bar {i}</b> total {bl("", "s")} beats {opt("Full")} {opt("Too many")} {opt("Too few")}</div>' for i in range(1, len(bars) + 1))
        return f'<div {attrs}><div class="ebh">{head}{lab}</div>{svg}<div class="two">{rows}</div></div>'
    if k == "extradot":
        svg = system_svg(bars, m, "blank", sid=sid)
        rows = "".join(f'<div class="ebn"><b>Bar {i}</b> beats now {bl("", "s")} {opt("Bar is OK")} {opt("Extra dot")}</div>' for i in range(1, len(bars) + 1))
        return f'<div {attrs}><div class="ebh">{head}{lab}</div>{svg}<div class="two">{rows}</div></div>'
    if k == "complete":
        svg = system_svg(bars, m, "blank", sid=sid, w=232.0)
        opts = options_svg(it.extra["opts"], sid + "o")
        return f'<div {attrs}><div class="cplt"><span class="en" style="align-self:flex-start;margin-top:14pt">{n}</span><span class="mt">{m}</span>{svg}{opts}</div></div>'
    raise ValueError(k)


def key_row(ws, n, it):
    ans, txt = analyze(it)
    return f'<div class="kr" data-ws="{ws}" data-item="{n}" data-kind="{it.kind}" data-ans="{escape(ans)}"><b>{n}</b>{it.meter}: {txt}</div>'


# ---- worksheet 1 (custom)
WS1_ROWS = [("h", 2, None, None), ("q", 1, None, None), ("h", None, 1, 3), ("q", None, 0.5, 1.5), ("h", 2, 1, None), ("q", 1, None, 1.5)]
# each row: sym, plain beats shown (None = blank), dot adds shown, dotted beats shown
WS1_PLAIN = {"h": 2.0, "q": 1.0}


def hv(v):
    """beats as a number -> text with a half sign"""
    return fmt_b(int(round(v * 2)))


WS1_B = ["q. h q h. e w", "h. q e h q. q"]
WS1_C = [("The dot adds ____ of the note's value.", "half", "half"), ("A dotted half note gets ____ beats.", "3", "3"), ("A dotted quarter note gets ____ beats.", "1\u00bd", "1\u00bd")]


def ws1_rows_html(key):
    rows = ""
    for r, (sym, p, a, d) in enumerate(WS1_ROWS, 1):
        P = WS1_PLAIN[sym]
        D, A = P * 1.5, P / 2
        plain_svg = system_svg([mk_bar(sym)], None, "blank", w=150, sid=f"ws1.A{r}p")
        dot_svg = system_svg([mk_bar(sym + ".")], None, "blank", w=150, sid=f"ws1.A{r}d")

        def cell(shown, true):
            return hv(true) if shown is not None else (bl(hv(true)) if key else bl())
        cells = (f'<td class="c">{plain_svg}</td><td class="c">{dot_svg}</td>'
                 f'<td class="c">{hv(P) if p is not None else (bl(hv(P)) if key else bl())}</td>'
                 f'<td class="c">{hv(A) if a is not None else (bl(hv(A)) if key else bl())}</td>'
                 f'<td class="c">{hv(D) if d is not None else (bl(hv(D)) if key else bl())}</td>')
        rows += f'<tr data-row="{r}" data-p="{hv(P)}" data-a="{hv(A)}" data-d="{hv(D)}">{cells}</tr>'
    return rows


def ws1_page(wm=False):
    n = 1
    rows = ws1_rows_html(False)
    table = (f'<table class="tr1" data-table="ws1a"><tr><th class="c" style="width:90pt">Plain note</th><th class="c" style="width:90pt">Dotted note</th><th class="c">Beats of the plain note</th>'
             f'<th class="c">The dot adds</th><th class="c">Beats of the dotted note</th></tr>{rows}</table>')
    b_rows = ""
    for r, s in enumerate(WS1_B, 1):
        b_rows += system_svg([mk_bar(s)], None, "blank", boxes=True, sid=f"ws1.B{r}", w=SVG_W)
    c_rows = "".join(f'<div class="ebn" data-claim="c{q}" style="font-size:11pt;margin-top:3pt"><b>{q}.</b> {t.replace("____", bl())}</div>' for q, (t, _, _) in enumerate(WS1_C, 1))
    nb = sum(len(mk_bar(s).toks) for s in WS1_B)
    body = (f'<p class="how"><b>A.</b> Look at each pair of notes. The plain note and the dotted note are the same note; the dotted one has a dot. Fill in the blank beats. The dot adds half of the plain note\'s beats. '
            f'<b>B.</b> Write how many beats each of the {nb} notes gets in the box under it. <b>C.</b> Finish the {len(WS1_C)} sentences.</p>'
            f'<div class="eb" data-ws="1" data-part="A"><div class="rl">A. The dot adds half</div>{table}</div>'
            f'<div class="eb" data-ws="1" data-part="B"><div class="rl">B. Write the beats under each note</div>{b_rows}</div>'
            f'<div class="eb" data-ws="1" data-part="C"><div class="rl">C. Finish the sentences</div>{c_rows}</div>')
    return ws_frame(n, body, wm, flow=True)


def ws1_key():
    out = [f'<div class="kp">A. The dot adds half</div>']
    for r, (sym, p, a, d) in enumerate(WS1_ROWS, 1):
        P = WS1_PLAIN[sym]
        out.append(f'<div class="kr" data-ws="1" data-part="A" data-row="{r}" data-ans="{hv(P)}/{hv(P / 2)}/{hv(P * 1.5)}"><b>{r}</b>{NAME[sym]} note {hv(P)} beats, the dot adds {hv(P / 2)}, dotted {NAME[sym]} note {hv(P * 1.5)} beats</div>')
    out.append('<div class="kp">B. Beats under each note</div>')
    for r, s in enumerate(WS1_B, 1):
        b = mk_bar(s)
        vals = ",".join(fmt_b(t.u) for t in b.toks)
        out.append(f'<div class="kr" data-ws="1" data-part="B" data-row="{r}" data-ans="{vals}"><b>{r}</b>{", ".join(fmt_b(t.u) for t in b.toks)}</div>')
    out.append('<div class="kp">C. Sentences</div>')
    for q, (t, a, _) in enumerate(WS1_C, 1):
        out.append(f'<div class="kr" data-ws="1" data-part="C" data-row="{q}" data-ans="{a}"><b>{q}</b>{a}</div>')
    return "".join(out)


# ---- generic worksheet frame
HOW = {}


def ws_frame(n, body, wm=False, flow=False):
    k = p_key(n)
    inner = f'<div class="stack">{body}</div>' if not flow else f'<div class="stack" style="justify-content:space-between">{body}</div>'
    return (f'<section class="page" data-kind="ws" data-ws="{n}">{wm_div(wm)}{top_block(f"Worksheet {n} · {WS_TITLES[n]}", f"WORKSHEET {n}", f"Answer key on page {k}")}'
            f'<div class="nd"><span>Name</span><span class="ln"></span><span>Date</span><span class="ln" style="max-width:130pt"></span></div>'
            f'{inner}{foot(COPY, f"Answer key on page {k} · Page {p_ws(n)}")}</section>')


def nb(items):
    return sum(len(item_bars(it)) for it in items)


def nnotes(items):
    return sum(len(b.toks) for it in items for b in item_bars(it))


def how_text(n):
    items = WS.get(n)
    if n == 2:
        return (f"Each line has two bars, in 2/4 or 3/4: {nb(items)} bars in all. A quarter note gets 1 beat. Write how many beats each note gets in the box under it, "
                f"then add the beats in each bar and write the total. The total must equal the top number of the time signature.")
    if n == 3:
        return (f"Every bar is in 4/4: {nb(items)} bars in all. A quarter note gets 1 beat. Write how many beats each note gets in the box under it, "
                f"then write the total for each bar. Every total must be 4.")
    if n == 4:
        return (f"These {nb(items)} bars have dotted notes, in 3/4 and 4/4. Remember: a dot adds half of the note's beats. Write the beats under each note, "
                f"then the total for each bar. Every 3/4 total must be 3 and every 4/4 total must be 4.")
    if n == 5:
        return (f"Each of these {nb(items)} bars is missing ONE dot, so it does not have enough beats. Write the beats the bar has now and the beats missing, name the note that takes the dot, then draw the one dot "
                f"(right after the note, in the space above the line) that makes the bar add up to its time signature. Only one note can take the dot.")
    if n == 6:
        return (f"Every bar here is in 4/4 and is missing ONE dot. There are {nb(items)} bars. Write the beats the bar has now and the beats missing, name the note that takes the dot, then draw the one dot (right after the note, "
                f"in the space above the line) that makes the bar add up to 4 beats. Only one note can take the dot.")
    if n == 7:
        return (f"In each of the {len(items)} lines the last note of bar 1 is tied to the first note of bar 2. A tie joins the two notes into one longer sound. "
                f"Write the beats of each tied note, then add them to find how long the sound lasts.")
    if n == 8:
        return (f"In each of the {len(items)} lines, a note at the end of bar 1 is tied across the barline to the first note of bar 2. Some of the notes are dotted. "
                f"Write the beats of the first note, the beats of the second, and the total beats of the tied sound.")
    if n == 9:
        return (f"Each line has two bars with the same time signature: {nb(items)} bars in all. Add up the beats in every bar and write the total. "
                f"Then circle FULL (the bar adds up exactly), TOO MANY or TOO FEW. Bar 1 is the first bar of the line and bar 2 is the second.")
    if n == 10:
        return (f"Every one of the {nb(items)} bars has one dotted note. Count the beats. If the bar is full, circle BAR IS OK. If it has too many beats, "
                f"circle EXTRA DOT and draw a circle around the dot that should not be there (the dot, not the whole note). Taking away that one dot makes the bar full.")
    if n == 11:
        return (f"Each of the {len(items)} bars has a dashed box where one note is missing. Work out how many beats the note needs to fill the bar, "
                f"then circle the letter (A, B, C or D) of the note that fits. Only one choice is right.")
    return ""


def ws_page(n, wm=False):
    if n == 1:
        return ws1_page(wm)
    if n == 12:
        return ws12_page(wm)
    items = WS[n]
    body = f'<p class="how">{how_text(n)}</p>' + "".join(item_block(n, q, it) for q, it in enumerate(items, 1))
    return ws_frame(n, body, wm)


def ws12_page(wm=False):
    all_items = [it for _, its in WS12 for it in its]
    q = 0
    body = (f'<p class="how">A mix of all the skills: {len(all_items)} items in five parts. A: write the beats under each note and the bar totals. B: write the beats now and missing and draw the one missing dot. '
            f'C: find how many beats each tied note lasts. D: is each bar full? E: circle the note that completes the bar.</p>')
    for head, items in WS12:
        for it in items:
            q += 1
            body += item_block(12, q, it, label=head)
    return ws_frame(12, body, wm)


def ws12_numbered():
    q, out = 0, []
    for head, items in WS12:
        for it in items:
            q += 1
            out.append((q, it))
    return out


def key_ws(n):
    if n == 1:
        rows = ws1_key()
    elif n == 12:
        rows = "".join(key_row(12, q, it) for q, it in ws12_numbered())
    else:
        rows = "".join(key_row(n, q, it) for q, it in enumerate(WS[n], 1))
    return (f'<div class="kw" data-ws="{n}"><h3>Worksheet {n} <span>· {WS_TITLES[n]} · page {p_ws(n)}</span></h3>{rows}</div>')


def key_page(k, wm=False):
    a = 4 * (k - 1) + 1
    nums = list(range(a, a + 4))
    body = "".join(key_ws(n) for n in nums)
    return (f'<section class="page" data-kind="key" data-key="{k}" data-wsfirst="{nums[0]}" data-wslast="{nums[-1]}">{wm_div(wm)}'
            f'{top_block(f"Answer key · worksheets {nums[0]}{EN}{nums[-1]}", "ANSWER KEY", f"Worksheets {nums[0]}{EN}{nums[-1]}", ak=True)}'
            f'<div style="flex:1;padding-top:6pt">{body}</div>{foot(COPY, f"Page {P_KEY0 + k - 1}")}</section>')


# ---- student guide, reference, teacher notes, terms
def guide_page(wm=False):
    s1 = system_svg([mk_bar("h h. q q.")], None, "key", boxes=True, w=400, sid="guide.1")
    s2 = system_svg([mk_bar("q. e q")], "3/4", "key", boxes=True, w=330, sid="guide.2")
    s3a = system_svg([mk_bar("h q")], "4/4", "blank", w=250, sid="guide.3a")
    s3b = system_svg([mk_bar("h. q", hl={0: "dot"})], "4/4", "key", w=250, sid="guide.3b")
    s4 = system_svg(build_bars(["q q h~", "q h q"]), "4/4", "key", only_tied_boxes=True, w=500, sid="guide.4")
    ex = (f'<div class="wx" data-ex="1"><h3><span class="n">1</span>A dot adds half</h3>'
          f'<p>A half note gets 2 beats. The dot adds half of 2, which is 1 beat, so a dotted half note gets 2 + 1 = 3 beats. '
          f'A quarter note gets 1 beat. The dot adds half of 1, which is \u00bd beat, so a dotted quarter note gets 1 + \u00bd = 1\u00bd beats.</p>'
          f'<div class="sv">{s1}</div></div>'
          f'<div class="wx" data-ex="2"><h3><span class="n">2</span>Count a bar</h3>'
          f'<p>Write the beats under each note, then add them up. In 3/4 the bar must have 3 beats: 1\u00bd + \u00bd + 1 = 3. The bar is full.</p>'
          f'<div class="sv">{s2}</div></div>'
          f'<div class="wx" data-ex="3"><h3><span class="n">3</span>Add the dot</h3>'
          f'<p>This 4/4 bar has 2 + 1 = 3 beats now. It needs 4, so 1 beat is missing. A dot adds half of a note, and half of the half note is 1 beat, so the half note gets the dot: 3 + 1 = 4. '
          f'The dot goes right after the notehead, in the space above the line, never on the line.</p>'
          f'<div class="sv"><div><div class="cap">Before</div>{s3a}</div><div><div class="cap">After</div>{s3b}</div></div></div>'
          f'<div class="wx" data-ex="4"><h3><span class="n">4</span>Tie across the barline</h3>'
          f'<p>A tie joins two notes into one sound. The note at the end of bar 1 is held through the first note of bar 2, so add their beats: a half note (2) tied to a quarter note (1) lasts 2 + 1 = 3 beats. '
          f'You play the first note once and hold it; you do not play the second note again.</p>'
          f'<div class="sv">{s4}</div></div>')
    return (f'<section class="page doc" data-kind="guide">{wm_div(wm)}{doc_head("Student Guide", "Dots and ties: four worked examples")}'
            f'<p style="margin-bottom:5pt">Read each example, then use the same steps on the worksheets. The brown numbers in the boxes are the answers you write on your own page.</p>'
            f'{ex}<div style="flex:1"></div>{foot(COPY, f"Page {P_GUIDE}")}</section>')


REF_ROWS = [("w", False, "4", "whole note", "Held for the whole 4/4 bar."), ("h", True, "3", "dotted half note", "half note 2 + dot 1"),
            ("h", False, "2", "half note", "Two quarter notes fit in one half note."), ("q", True, "1\u00bd", "dotted quarter note", "quarter note 1 + dot \u00bd"),
            ("q", False, "1", "quarter note", "One beat when the bottom number is 4."), ("e", False, "\u00bd", "eighth note", "Two eighth notes fit in one beat.")]


def ref_page(wm=False):
    rows = ""
    for i, (sym, dot, beats, name, how) in enumerate(REF_ROWS, 1):
        svg = system_svg([mk_bar(sym + ("." if dot else ""))], None, "blank", w=190, sid=f"ref.{i}")
        rows += f'<tr data-row="{i}" data-u="{Tok(sym, dot, 0).u}"><td class="c" style="width:150pt">{svg}</td><td><b>{name[0].upper() + name[1:]}</b></td><td class="c"><b>{beats}</b></td><td>{how}</td></tr>'
    table = f'<table data-table="values"><tr><th class="c">Note</th><th>Name</th><th class="c">Beats</th><th>Think of it as</th></tr>{rows}</table>'
    bars = ""
    for m, (n, d) in METERS.items():
        bars += f'<tr data-meter="{m}"><td class="c"><b>{m}</b></td><td class="c">{n}</td><td>{"A bar always adds up to " + str(n) + " beats."}</td></tr>'
    mtable = f'<table data-table="meters"><tr><th class="c" style="width:60pt">Time signature</th><th class="c" style="width:70pt">Beats in a bar</th><th>Check</th></tr>{bars}</table>'
    rules = ('<div class="rule3"><div><b>Rule 1 · The dot</b>A dot adds half of the note\'s beats to the note.</div>'
             '<div><b>Rule 2 · The tie</b>A tie across a barline joins two notes. Add their beats.</div>'
             '<div><b>Rule 3 · The bar</b>Add up the beats. The total must equal the top number.</div></div>')
    return (f'<section class="page doc" data-kind="ref">{wm_div(wm)}{doc_head("Reference Page", "Note values, beats in a bar and the three rules")}'
            f'<h2>Note values (a quarter note gets 1 beat)</h2>{table}<h2>Beats in a bar</h2>{mtable}<h2>Three rules to remember</h2>{rules}'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_REF}")}</section>')


WS_SKILL = {1: "The dot adds half; beats of whole, half, quarter, dotted half and dotted quarter notes", 2: "Count the beats under notes, bar totals, 2/4 and 3/4",
            3: "Count the beats under notes, bar totals, 4/4", 4: "Count beats with dotted half and dotted quarter notes in 3/4 and 4/4",
            5: "Find the one note that takes a dot to fill the bar (2/4, 3/4, 4/4)", 6: "Find the one note that takes a dot to fill the bar (4/4)",
            7: "Tie across a barline: add the beats of the two tied notes", 8: "Tie across a barline with whole, half and dotted notes",
            9: "Add up each bar: full, too many or too few", 10: "Find the dot that does not belong", 11: "Choose the note that completes the bar",
            12: "Mixed review of all the skills"}


def teacher_page(wm=False):
    rows = "".join(f'<tr data-ws="{n}"><td class="c"><b>{n}</b></td><td>{WS_TITLES[n]}</td><td>{WS_SKILL[n]}</td><td class="c">{p_ws(n)}</td><td class="c">{p_key(n)}</td></tr>'
                   for n in range(1, NWS + 1))
    table = (f'<table data-table="ws"><tr><th class="c" style="width:26pt">No.</th><th style="width:150pt">Worksheet</th><th>What it practises</th><th class="c" style="width:34pt">Page</th>'
             f'<th class="c" style="width:34pt">Key</th></tr>{rows}</table>')
    return (f'<section class="page doc tn" data-kind="teacher">{wm_div(wm)}{doc_head("Teacher Notes", f"{TITLE} Worksheets · grades {GRADES_TXT} · {NWS} worksheets · {TOTAL_PAGES} pages")}'
            f'<p><b>What this is.</b> {NWS} worksheets that teach and practise the dot and the tie: what a dot does to a note, counting the beats under notes, adding the missing dot to make a bar full, '
            f'tying a note across a barline and counting the total, spotting mistakes, completing bars and a mixed review. Everything is in 2/4, 3/4 and 4/4, on a one-line staff, so students think about beats and not pitch. '
            f'It follows on from rhythm reading and counting with quarter, half and eighth notes.</p>'
            f'<h2>Notes used</h2><p>Whole, half, quarter and eighth notes, and dotted half and dotted quarter notes. A quarter note gets 1 beat, so a dotted half note gets 3 beats and a dotted quarter note gets 1\u00bd beats. '
            f'Every tie crosses a barline.</p>'
            f'<h2>Using the pages</h2><ol><li>Teach with the student guide (page {P_GUIDE}) and the reference page (page {P_REF}). Project them or copy them for each student.</li>'
            f'<li>Print the student worksheets you need (pages {P_WS0}{EN}{p_ws(NWS)}). Start with Worksheet 1, then work in order or pick the skill your class needs.</li>'
            f'<li>Keep the three answer key pages ({P_KEY0}{EN}{P_KEY0 + 2}) for yourself. Each worksheet\'s footer names its key page.</li>'
            f'<li>Prep is printing only. Students need a pencil.</li></ol>'
            f'<h2>The {NWS} worksheets</h2>{table}'
            f'<h2>Teaching tips</h2><ul><li>For the add-the-dot pages, ask: how many beats does the bar have now, how many does it need, and which note is exactly twice the missing amount?</li>'
            f'<li>Clap or tap the finished bars at a steady beat. A dotted quarter followed by an eighth is a long-short pattern.</li></ul>'
            f'<h2>Standards</h2><p>These pages support the Performing and Responding processes of the National Core Arts Standards (reading and understanding rhythmic notation). '
            f'Please match them to your own curriculum. No songs, lyrics or copyrighted characters are used.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TEACH}")}</section>')


def terms_page(wm=False):
    return (f'<section class="page doc" data-kind="terms">{wm_div(wm)}{doc_head("Terms of Use", "Thank you for your purchase!")}'
            f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use this resource with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Use the pages with your own students when you have a substitute teacher.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public website, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. If something looks wrong, let me know there and I will fix it.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>The worksheets, rhythms and answer keys are original work, {BRAND} by {STORE}.</li>'
            f'<li>The notation, charts and text are drawn in code.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<h2>Printing tips</h2><ul><li>Print the worksheets single-sided in black and white. The notation prints clearly without color.</li>'
            f'<li>Keep the answer key pages for yourself. Copy only the worksheets, so students never see the answers.</li></ul>'
            f'<h2>What is in this file ({TOTAL_PAGES} pages)</h2><p>Page 1 cover, page {P_TEACH} teacher notes, page {P_GUIDE} student guide, page {P_REF} reference page, '
            f'pages {P_WS0}{EN}{p_ws(NWS)} the {NWS} worksheets, pages {P_KEY0}{EN}{P_KEY0 + 2} the answer keys and page {P_TERMS} these terms.</p>'
            f'<div style="border:1.3pt solid #000;border-radius:6pt;padding:7pt 10pt;margin-top:6pt"><h2 style="margin-top:0">Thank you, and please rate this resource</h2>'
            f'<p style="margin:0">Please leave a rating on Teachers Pay Teachers: you earn TpT credits for feedback, and it helps other teachers find this resource. '
            f'Follow the {BRAND} store for new music resources every week.</p></div>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TERMS}")}</section>')


# ------------------------------------------------------------------ full resource, preview, squares
def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}{SQ_CSS}</style></head><body>{"".join(pages)}</body></html>')


MOCK_WS = 5
PREVIEW_PICKS = [("cover", None), ("guide", None), ("ws", 7), ("key", 2)]       # cover with the mock-up, student guide, worksheet 7, answer key page 18
SHOT_LIST = [("guide", None), ("ws", 3), ("key", 1), ("ws", 5), ("key", 2), ("ws", 7)]


def page_for(kind, arg, wm=False, mock=None):
    return {"guide": lambda: guide_page(wm), "ref": lambda: ref_page(wm), "teacher": lambda: teacher_page(wm), "ws": lambda: ws_page(arg, wm),
            "key": lambda: key_page(arg, wm), "terms": lambda: terms_page(wm), "cover": lambda: cover_page(mock, wm)}[kind]()


def full_pages(mock_src):
    pages = [cover_page(mock_src), teacher_page(), guide_page(), ref_page()]
    pages += [ws_page(n) for n in range(1, NWS + 1)]
    pages += [key_page(k) for k in (1, 2, 3)]
    pages.append(terms_page())
    assert len(pages) == TOTAL_PAGES, len(pages)
    return pages


SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 30px; padding-left: .32em; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: 1; white-space: nowrap; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; white-space: nowrap; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; height: 84px; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .08em; font-size: 38px; line-height: 84px; white-space: nowrap; }
.sq .band em { font-style: normal; color: LIGHT; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; }
.shot img { display: block; width: 100%; height: auto; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 24px; text-align: center; margin-top: 20px; line-height: 1.1; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 19px; margin-top: 2px; }
.cover { background: ACCENT; align-items: stretch; }
.cover .store { color: #fff; position: absolute; top: 18px; left: 50%; transform: translateX(-50%); margin: 0; width: max-content; }
.cover .t1, .cover .t2 { position: absolute; left: 44px; font-family: 'Oswald'; font-weight: 700; font-size: 118px; line-height: 1; color: #fff; letter-spacing: .01em; white-space: nowrap; }
.cover .t1 { top: 66px; } .cover .t2 { top: 196px; }
.cover .rt { position: absolute; left: 44px; top: 326px; font-family: 'Oswald'; font-weight: 300; font-size: 27px; color: #fff; white-space: nowrap; line-height: 1; }
.cover .card { position: absolute; left: 44px; top: 368px; width: 912px; height: 372px; background: #fff; border-radius: 18px; }
.cover .chip { position: absolute; left: 24px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; background: #000; color: #fff; padding: 4px 14px 5px; border-radius: 6px; white-space: nowrap; line-height: 1; letter-spacing: .04em; }
.cover .eq { position: absolute; font-family: 'Oswald'; font-weight: 700; font-size: 34px; color: ACCENT; white-space: nowrap; line-height: 1; }
.cover .sv { position: absolute; left: 24px; }
.cover .mock { position: absolute; left: 700px; top: 28px; width: 176px; height: auto; transform: rotate(4deg); border: 2px solid #000; box-shadow: 6px 6px 0 #000; background: #fff; }
.cover .rib { position: absolute; top: 756px; font-family: 'Oswald'; font-weight: 700; font-size: 40px; line-height: 1; padding: 10px 24px 12px; border-radius: 8px; white-space: nowrap; letter-spacing: .03em; }
.cover .series { position: absolute; left: 44px; top: 836px; width: 912px; height: 44px; border: 2px solid #fff; border-radius: 8px; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 22px; letter-spacing: .14em; line-height: 40px; text-transform: uppercase; white-space: nowrap; color: #fff; }
.gridc { box-sizing: border-box; border: 3px solid #000; border-radius: 10px; background: #fff; padding: 8px 12px; height: 118px; width: 290px; overflow: hidden; }
.gridc .gn { display: inline-block; font-family: 'Oswald'; font-weight: 700; font-size: 26px; background: ACCENT; color: #fff; padding: 0 9px 2px; border-radius: 6px; line-height: 1.1; }
.gridc .gt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 20px; line-height: 1.1; margin-top: 4px; }
.gridc .gp { font-family: 'Source Sans 3'; font-size: 16px; margin-top: 2px; color: #333; }
""".replace("ACCENT", ACCENT).replace("LIGHT", LIGHT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'*{{box-sizing:border-box}}html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{body}</body></html>')


def scaled(svg, px, w):
    return re.sub(r'width="[\d.]+pt" height="([\d.]+)pt"', lambda mm: f'width="{px}px" height="{float(mm.group(1)) * px / w:.1f}px"', svg, count=1)


COVER_DOT = ("2/4", "q. e")
COVER_TIE = ["q q h~", "q h q"]


def cover_body(mock_src):
    w1, w2 = 300.0, 380.0
    s1 = scaled(system_svg([mk_bar(COVER_DOT[1])], COVER_DOT[0], "key", boxes=True, w=w1, sid="cover.1", cls="cvx"), 520, w1)
    s2 = scaled(system_svg(build_bars(COVER_TIE), "4/4", "key", only_tied_boxes=True, w=w2, sid="cover.2", cls="cvx"), 640, w2)
    a, b = mk_bar(COVER_DOT[1]).toks
    ta, tb = build_bars(COVER_TIE)[0].toks[-1], build_bars(COVER_TIE)[1].toks[0]
    eq1 = f"{fmt_b(a.u)} + {fmt_b(b.u)} = {fmt_b(a.u + b.u)} beats"
    eq2 = f"{fmt_b(ta.u)} + {fmt_b(tb.u)} = {fmt_b(ta.u + tb.u)} beats"
    mock = f'<img class="mock" src="{mock_src}">' if mock_src else ""
    return (f'<div class="sq cover">'
            f'<div class="store chk">{BRAND}</div>'
            f'<div class="t1 chk">DOTTED NOTES</div><div class="t2 chk">AND TIES</div>'
            f'<div class="rt chk">Rhythm worksheets: count, add the dot, tie across the barline</div>'
            f'<div class="card chk" data-edge="1">'
            f'<div class="chip chk" style="top:18px">The dot adds half</div><div class="eq chk" style="left:300px;top:16px">{eq1}</div><div class="sv chk" style="top:68px">{s1}</div>'
            f'<div class="chip chk" style="top:196px">The tie adds them up</div><div class="eq chk" style="left:340px;top:194px">{eq2}</div><div class="sv chk" style="top:244px">{s2}</div>'
            f'{mock}</div>'
            f'<div class="rib chk" style="left:44px;background:#000;color:#fff">{NWS} WORKSHEETS</div>'
            f'<div class="rib chk" style="right:44px;background:#fff;color:{ACCENT}">ANSWER KEYS INCLUDED</div>'
            f'<div class="series chk" data-edge="1">{BRAND} · Rhythm Reading Series</div>'
            f'<div class="band chk" data-edge="1">GRADES {GRADES_TXT} <em>\u00b7</em> {TOTAL_PAGES} PAGES <em>\u00b7</em> 2/4 3/4 4/4</div></div>')


def cover_page(mock_src, wm=False):
    return (f'<section class="page" data-kind="cover" style="padding:0">{wm_div(wm)}<div style="position:absolute;left:50%;top:50%;width:1000px;height:1000px;'
            f'margin:-500px 0 0 -500px;transform:scale(.8)">{cover_body(mock_src)}</div></section>')


def cover_square(mock_src):
    return sq_doc(cover_body(mock_src))


def shot(src, width, label="", sub=""):
    lab = f'<div class="lbl chk">{label}{f"<span>{sub}</span>" if sub else ""}</div>' if label else ""
    return f'<div style="width:{width}px"><div class="shot chk"><img src="{src}"></div>{lab}</div>'


def head_sq(h, sub):
    return (f'<div class="store chk">{BRAND}</div><div class="hd chk" style="font-size:72px;margin-top:28px">{h}</div>'
            f'<div class="sub chk" style="font-size:30px;margin-top:14px">{sub}</div>')


def preview_square_1(imgs):
    chips = "".join(f'<div class="chk" style="border:3px solid #000;border-radius:10px;padding:8px 14px;font-family:Oswald;font-weight:700;font-size:24px;text-transform:uppercase;white-space:nowrap;background:#fff">{c}</div>'
                    for c in ("1 teacher notes", "1 reference page", f"{NWS} worksheets", "3 answer key pages"))
    return sq_doc(f'<div class="sq">{head_sq("What&rsquo;s inside", f"{NWS} worksheets, a student guide, a reference page and answer keys")}'
                  f'<div style="display:flex;gap:38px;margin-top:34px;align-items:flex-start">'
                  f'{shot(imgs[0], 270, "Student guide", "four worked examples")}{shot(imgs[1], 270, "Count and write", "beats under every note")}{shot(imgs[2], 270, "Answer keys", "3 pages, every answer")}</div>'
                  f'<div style="display:flex;gap:12px;margin-top:40px">{chips}</div>'
                  f'<div class="band chk" data-edge="1">{NWS} WORKSHEETS <em>\u00b7</em> {TOTAL_PAGES} PAGES <em>\u00b7</em> GRADES {GRADES_TXT}</div></div>')


def preview_square_2(imgs):
    return sq_doc(f'<div class="sq">{head_sq("A worksheet and its key", "Add the dot, then check it on the answer key")}'
                  f'<div style="display:flex;gap:44px;margin-top:34px;align-items:flex-start">'
                  f'{shot(imgs[0], 420, "Worksheet 5", "Add the dot: make the bar full")}{shot(imgs[1], 420, f"Answer key page {p_key(5)}", "worksheets 5-8")}</div>'
                  f'<div class="band chk" data-edge="1">COUNT <em>\u00b7</em> ADD THE DOT <em>\u00b7</em> TIE <em>\u00b7</em> CHECK</div></div>')


def preview_square_3():
    cells = "".join(f'<div class="gridc chk"><span class="gn">{n}</span><div class="gt">{escape(WS_TITLES[n].replace(": ", " · ", 1) if False else WS_TITLES[n])}</div><div class="gp">Page {p_ws(n)}</div></div>'
                    for n in range(1, NWS + 1))
    return sq_doc(f'<div class="sq">{head_sq(f"{NWS} worksheets", "Each one is a single page you can print")}'
                  f'<div style="display:grid;grid-template-columns:repeat(3,290px);gap:16px 18px;margin-top:30px">{cells}</div>'
                  f'<div class="band chk" data-edge="1">GRADES {GRADES_TXT} <em>\u00b7</em> 2/4 3/4 4/4 <em>\u00b7</em> KEYS INCLUDED</div></div>')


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


def preview_pages(mock_src):
    return [page_for(k, a, True, mock_src) for k, a in PREVIEW_PICKS]


def build():
    os.makedirs(BUILD, exist_ok=True)
    for fn in os.listdir(BUILD):      # no stale rasters or pages
        if fn.endswith((".png", ".pdf", ".html")):
            os.remove(os.path.join(BUILD, fn))
    problems = verify_data()
    del GEO_ERRS[:]
    shots_html = [page_for(k, a, True) for k, a in SHOT_LIST] + [ws_page(MOCK_WS, False)]
    if GEO_ERRS:
        print("\n".join(sorted(set(GEO_ERRS))))
        sys.exit("geometry check failed; not rendering")
    if problems:
        print("\n".join(problems))
        sys.exit("data check failed; not rendering")
    shots = write("shots.html", html_doc(shots_html, "shots"))
    render([{"html": shots, "pdf": os.path.join(BUILD, "shots.pdf")}])
    names = []
    for n in range(len(shots_html)):
        subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(n + 1), "-l", str(n + 1), "-singlefile", os.path.join(BUILD, "shots.pdf"),
                        os.path.join(BUILD, f"sh{n + 1}")], check=True)
        names.append(f"sh{n + 1}.png")
    mock = names[-1]
    prev = write("preview.html", html_doc(preview_pages(mock), "Preview"))
    full = write("resource.html", html_doc(full_pages(mock), TITLE))
    render([{"html": prev, "pdf": PREVIEW_PDF}, {"html": full, "pdf": PDF}])
    sq = [write("cover.html", cover_square(mock)), write("p1.html", preview_square_1([names[0], names[1], names[2]])),
          write("p2.html", preview_square_2([names[3], names[4]])), write("p3.html", preview_square_3())]
    outs = [COVER_PNG] + PREVIEW_PNGS
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, outs)])
    up, tj = listing_text()
    with open(UPLOAD, "w") as f:
        f.write(up)
    with open(TPT_JSON, "w") as f:
        json.dump(tj, f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")


NOTE_CLAIM = "whole, half, quarter and eighth notes, plus dotted half and dotted quarter notes"
NOTE_SET = {("w", 0), ("h", 0), ("q", 0), ("e", 0), ("h", 1), ("q", 1)}
METER_CLAIM = "2/4, 3/4 and 4/4"
SECTIONS = [("Cover", 1), ("Teacher notes", 1), ("Student guide with four worked examples", 1), ("Reference page", 1),
            ("Student worksheets", NWS), ("Answer key pages", 3), ("Terms of use and thank-you page", 1)]


def listing_text():
    desc = f"""Students mix up what a dot adds and what a tie means? Dotted Notes and Ties Worksheets gives you {NWS} one-page worksheets that build the idea step by step: a dot adds half the note's beats, a tie adds two notes together. Grades 4-8, in {METER_CLAIM}, on a one-line staff so students think about beats and not pitch. It is a follow-on to rhythm counting and reading with quarter, half and eighth notes.

WHAT STUDENTS DO
1. What a dot does: fill in the beats of plain and dotted notes (worksheet 1).
2. Count and write: write how many beats each note gets under the notes, then add up each bar (worksheets 2-4).
3. Add the dot: find the one note that takes a dot to make the bar add up (worksheets 5-6).
4. Tie across the barline: add the beats of two tied notes (worksheets 7-8).
5. Spot the mistake: decide if a bar is full, too many or too few, and find the extra dot (worksheets 9-10).
6. Complete the bar: circle the note that fills the gap (worksheet 11), and a mixed review (worksheet 12).

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
• Cover (1 page)
• Teacher notes with a table of every worksheet and its answer key page (1 page)
• Student guide with four worked examples: the dot, counting a bar, adding a dot, a tie across a barline (1 page)
• Reference page: note values, beats in a bar, three rules (1 page)
• {NWS} student worksheets (pages {P_WS0}-{p_ws(NWS)})
• 3 answer key pages (pages {P_KEY0}-{P_KEY0 + 2}), covering all {NWS} worksheets
• Terms of use and thank-you page (1 page)
Total: {TOTAL_PAGES} pages.

NOTES USED
Only {NOTE_CLAIM} are used, in {METER_CLAIM}. Every tie crosses a barline. Every bar adds up to its time signature, and every question has one correct answer.

HOW IT WORKS
Print the worksheets you need (pages {P_WS0}-{p_ws(NWS)}) and keep the answer key pages ({P_KEY0}-{P_KEY0 + 2}) for yourself. Printing is the only prep, and students need a pencil.

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this resource.
Follow the Hudson Beat store for new music resources every week.
"""
    up = f"""# UPLOAD: {LISTING_TITLE} (TpT 186)

These fields follow the order of TpT's "Add a resource" form. Evergreen item: list any time. Follow-on to the rhythm counting and reading items (for example 171, Rhythm Reading Worksheets Level 3).

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL_PAGES} pages, US Letter.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 x 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages (cover, student guide page {P_GUIDE}, worksheet 7 page {p_ws(7)}, answer key page {P_KEY0 + 1}).

## 1. Title

```
{LISTING_TITLE}
```
({len(LISTING_TITLE)} characters; the limit is 80.) Search phrase first, no seasonal words.

## 2. Description

```
{desc}```

## 3. Grades

TpT allows only 4 grade levels, so the form gets 4th, 5th, 6th and 7th. The title and description say grades 4-8.

## 4. Subjects and tags

- Subjects: {", ".join(SUBJECTS)}
- Tags: {", ".join(TAGS)}

## 5. Page count by section (totals {TOTAL_PAGES})

""" + "\n".join(f"- {n}: {c}" for n, c in SECTIONS) + f"""
- Total: {TOTAL_PAGES}

## 6. Standards

None cited by code. The teacher notes name the Performing and Responding processes of the National Core Arts Standards in general terms.

## 7. Price

**${PRICE}** ({TOTAL_PAGES}-page classroom single, owner range $4.50-6.50).

## 8. Before you click publish

- Evergreen: no season check needed.
- Art: all notation and the cover are drawn in code (no pictures of instruments, people or animals).
- Open owner question: logo beside HUDSON BEAT (see tpt/STYLE.md).
"""
    tj = {"price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
          "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS, "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
          "files": {"product": os.path.basename(PDF), "preview": os.path.basename(PREVIEW_PDF), "thumb1": "cover.png",
                    "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"}}
    return up, tj


LAYOUT_JS = r"""
const { chromium } = require('playwright'); const fs = require('fs'), url = require('url');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); const browser = await chromium.launch(); const out = {};
  for (const j of jobs) {
    const page = await browser.newPage({ viewport: { width: j.width || 1000, height: j.height || 1000 } });
    await page.goto(url.pathToFileURL(j.html).href, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    out[j.html] = await page.evaluate((mode) => {
      const errs = [], R = e => e.getBoundingClientRect();
      const gap = (a, b) => { const dx = Math.max(b.left - a.right, a.left - b.right, 0), dy = Math.max(b.top - a.bottom, a.top - b.bottom, 0); return Math.hypot(dx, dy); };
      const name = e => (e.className && e.className.baseVal === undefined ? e.className : '') + ':' + (e.textContent || '').trim().slice(0, 24);
      if (mode === 'square') {
        const els = [...document.querySelectorAll('.chk')];
        for (const e of els) {
          const r = R(e); const edge = e.dataset.edge;
          if (!edge && (r.left < 24 || r.right > 976 || r.top < 12 || r.bottom > 976)) errs.push('too close to the image edge: ' + name(e) + ' ' + [r.left, r.top, r.right, r.bottom].map(v => Math.round(v)).join(','));
          if (e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).display !== 'inline') errs.push('text wider than its box: ' + name(e));
          if (e.scrollHeight > e.clientHeight + 1 && /(shot|card|hero|blk|lvrow)/.test(e.className)) errs.push('content taller than its box: ' + name(e));
          for (const img of e.querySelectorAll('img')) { const ir = R(img); const er = R(e); if (ir.bottom > er.bottom + 0.5 || ir.right > er.right + 0.5 || img.naturalWidth === 0) errs.push('image cut by its frame: ' + name(e)); }
        }
        for (let i = 0; i < els.length; i++) for (let k = i + 1; k < els.length; k++) {
          const a = els[i], b = els[k]; if (a.contains(b) || b.contains(a)) continue;
          const g = gap(R(a), R(b)); if (g < 10) errs.push('elements closer than 10px (' + Math.round(g) + '): ' + name(a) + ' | ' + name(b));
        }
        for (const p of els) for (const c of els) { if (p !== c && p.contains(c)) { const pr = R(p), cr = R(c); const m = Math.min(cr.left - pr.left, pr.right - cr.right, cr.top - pr.top, pr.bottom - cr.bottom); if (m < 14) errs.push('child has less than 14px padding inside its parent (' + Math.round(m) + '): ' + name(c) + ' in ' + name(p)); } }
        for (const s of document.querySelectorAll('svg')) { const r = R(s); const par = s.parentElement ? R(s.parentElement) : r; if (r.right > par.right + 0.5 || r.left < par.left - 0.5) errs.push('svg wider than its parent'); }
      } else {
        const pgs = [...document.querySelectorAll('.page')];
        for (const pg of pgs) {
          const pr = R(pg); const pn = 1 + pgs.indexOf(pg);
          if (pg.scrollHeight > pg.clientHeight + 1) errs.push('page content overflows (page ' + pn + ' ' + pg.dataset.kind + '): ' + (pg.scrollHeight - pg.clientHeight) + 'px');
          const kids = [...pg.children].filter(c => !c.classList.contains('wm'));
          for (let i = 1; i < kids.length; i++) if (R(kids[i]).top < R(kids[i - 1]).bottom - 0.5) errs.push('overlap between blocks on page ' + pn + ': ' + name(kids[i - 1]) + ' | ' + name(kids[i]));
          const f = pg.querySelector('.foot'); if (f && R(f).bottom > pr.bottom - 0.3 * 96 + 2) errs.push('footer too low on page ' + pn);
          for (const s of pg.querySelectorAll('svg.ex, svg.rf')) { const r = R(s); if (r.left < pr.left + 0.45 * 96 || r.right > pr.right - 0.45 * 96) errs.push('exercise outside the page margins on page ' + pn); if (r.bottom > (f ? R(f).top : pr.bottom) + 0.5) errs.push('exercise runs into the footer on page ' + pn); }
          for (const e of pg.querySelectorAll('td, th, .tag, .top, li, p, .ebh, .how')) { if (e.scrollWidth > e.clientWidth + 1) errs.push('text clipped on page ' + pn + ' in ' + name(e)); }
          const ebs = [...pg.querySelectorAll('.eb')]; for (let i = 1; i < ebs.length; i++) if (R(ebs[i]).top < R(ebs[i - 1]).bottom + 2) errs.push('two exercise blocks touch on page ' + pn);
          for (const eb of ebs) { const kids2 = [...eb.children]; for (let i = 1; i < kids2.length; i++) if (R(kids2[i]).top < R(kids2[i - 1]).bottom - 0.5) errs.push('overlap inside an exercise block on page ' + pn); }
        }
      }
      return errs;
    }, j.mode);
    await page.close();
  }
  await browser.close(); console.log(JSON.stringify(out));
})().catch(e => { console.error(e); process.exit(1); });
"""



# ------------------------------------------------------------------ checks
def layout_check():
    errs = []
    js = write("layout.js", LAYOUT_JS)
    jobs = [{"html": os.path.join(BUILD, n), "mode": "square"} for n in ("cover.html", "p1.html", "p2.html", "p3.html")]
    jobs += [{"html": os.path.join(BUILD, "resource.html"), "mode": "pdf", "width": 816, "height": 1056},
             {"html": os.path.join(BUILD, "preview.html"), "mode": "pdf", "width": 816, "height": 1056}]
    path = write("layout-jobs.json", json.dumps(jobs))
    r = subprocess.run(["node", js, path], capture_output=True, text=True, env=node_env())
    if r.returncode:
        return [f"layout check could not run: {r.stderr[-300:]}"]
    res = json.loads(r.stdout)
    for html, es in res.items():
        errs += [f"{os.path.basename(html)}: {e}" for e in es[:8]]
    return errs


def text_of(html):
    t = re.sub(r"<style.*?</style>", " ", html, flags=re.S)
    t = re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", unescape(t))


SVG_RE = re.compile(r'<svg class="[^"]*" data-sys="([^"]*)" data-mode="(\w+)" data-meter="([^"]*)"(.*?)</svg>', re.S)
TOK_RE = re.compile(r'<g class="tok" data-kind="(\w)" data-dot="(\d)" data-u="(\d+)" data-tie="(\d)" data-tied="(\d)" data-hl="(\w*)" data-x="([\d.]+)">(.*?)</g>', re.S)


def parse_svgs(html):
    out = []
    for m in SVG_RE.finditer(html):
        sid, mode, meter, body = m.group(1), m.group(2), m.group(3), m.group(4)
        d = {"sid": sid, "mode": mode, "meter": meter, "bars": [], "ties": [], "boxes": [], "letters": [], "cps": set(), "beams": len(re.findall(r'class="beam"', body)),
             "opts": 'data-opts="1"' in body[:200]}
        segs = body.split('<g class="meas"')
        for seg in segs[1:] if not d["opts"] else [body]:
            bar = {"syms": [], "dots": [], "us": [], "tie": [], "tied": [], "cp": [], "gap": 0, "dotglyphs": []}
            gm = re.search(r'data-gap="(\d+)"', seg)
            bar["gap"] = int(gm.group(1)) if gm and not d["opts"] else 0
            for t in TOK_RE.finditer(seg):
                bar["syms"].append(t.group(1))
                bar["dots"].append(int(t.group(2)))
                bar["us"].append(int(t.group(3)))
                bar["tie"].append(int(t.group(4)))
                bar["tied"].append(int(t.group(5)))
                inner = t.group(8)
                cps = re.findall(r'data-cp="([0-9A-F]+)"', inner)
                bar["cp"].append(cps[0] if cps else "")
                bar["dotglyphs"].append(inner.count('class="dot"'))
            d["bars"].append(bar)
        d["ties"] = [(tuple(map(int, a.split(":"))), tuple(map(int, b.split(":")))) for a, b in re.findall(r'class="tie" data-from="([\d:]+)" data-to="([\d:]+)"', body)]
        d["boxes"] = re.findall(r'<g class="box" data-val="([^"]*)" data-shown="([^"]*)"', body)
        d["letters"] = re.findall(r'data-letter="(\w)"', body)
        d["cps"] = set(re.findall(r'data-cp="([0-9A-F]+)"', body))
        d["tsg"] = re.findall(r'<g class="tsg" data-meter="([^"]*)"', body)
        out.append(d)
    return out


def sums(b):
    return sum(b["us"])


def derive(kind, meter, svg, opts_svg=None):
    bars = svg["bars"]
    if kind == "count":
        return ";".join(",".join(fmt_b(u) for u in b["us"]) + "=" + fmt_b(sums(b)) for b in bars)
    if kind == "adddot":
        parts = []
        for b in bars:
            deficit = MU[meter] - sums(b)
            c = [i for i, (u, dt, sy) in enumerate(zip(b["us"], b["dots"], b["syms"])) if not dt and sy in "hq" and u == 2 * deficit]
            if len(c) != 1:
                return f"ambiguous {c}"
            parts.append(f"{fmt_b(sums(b))}/{fmt_b(deficit)}/{c[0]}")
        return ";".join(parts)
    if kind == "tie":
        (mi, i), (mj, j) = svg["ties"][0]
        return f"{fmt_b(bars[mi]['us'][i])}+{fmt_b(bars[mj]['us'][j])}={fmt_b(bars[mi]['us'][i] + bars[mj]['us'][j])}"
    if kind == "mistake":
        return ";".join(f"{fmt_b(sums(b))}/" + ("full" if sums(b) == MU[meter] else "many" if sums(b) > MU[meter] else "few") for b in bars)
    if kind == "extradot":
        parts = []
        for b in bars:
            dots = [i for i, d in enumerate(b["dots"]) if d]
            tot = sums(b)
            if len(dots) != 1:
                return "bad"
            if tot == MU[meter]:
                parts.append(f"{fmt_b(tot)}/ok")
            else:
                u = b["us"][dots[0]]
                parts.append(f"{fmt_b(tot)}/d{dots[0]}" if tot - (u - u * 2 // 3) == MU[meter] else "no single dot fixes it")
        return ";".join(parts)
    if kind == "complete":
        gap = bars[0]["gap"]
        if not opts_svg:
            return "no options"
        hits = [opts_svg["letters"][i] for i, u in enumerate(opts_svg["bars"][0]["us"]) if u == gap]
        return hits[0] if len(hits) == 1 else f"options {hits}"
    return "?"


def page_sections(html):
    parts = html.split('<section class="page')[1:]
    return ['<section class="page' + p for p in parts]


KEY_RE = re.compile(r'<div class="kr" data-ws="(\d+)" data-(?:item|part)="(\w+)"(?: data-row="(\d+)")?(?: data-kind="(\w+)")? data-ans="([^"]*)">(.*?)</div>', re.S)


def verify_resource(errs):
    html = open(os.path.join(BUILD, "resource.html")).read()
    pages = page_sections(html)
    if len(pages) != TOTAL_PAGES:
        errs.append(f"resource has {len(pages)} pages, expected {TOTAL_PAGES}")
        return None
    kinds = [re.search(r'data-kind="(\w+)"', p).group(1) for p in pages]
    expect = ["cover", "teacher", "guide", "ref"] + ["ws"] * NWS + ["key"] * 3 + ["terms"]
    if kinds != expect:
        errs.append(f"page order is {kinds}")
    for i, p in enumerate(pages, 1):
        if kinds[i - 1] == "ws":
            n = int(re.search(r'data-ws="(\d+)"', p).group(1))
            if p_ws(n) != i:
                errs.append(f"worksheet {n} sits on page {i}, expected {p_ws(n)}")
        if kinds[i - 1] == "key":
            k = int(re.search(r'data-key="(\d+)"', p).group(1))
            if P_KEY0 + k - 1 != i:
                errs.append(f"key {k} on page {i}")
        if kinds[i - 1] != "cover":
            m = re.search(r'Page (\d+)</span></div></section>', p)
            if not m or int(m.group(1)) != i:
                errs.append(f"page {i}: footer page number {m.group(1) if m else None}")
    # --- all svgs on all pages: every bar adds up to its meter (states that are incomplete on purpose are named)
    items = {}
    for n, its in WS.items():
        for q, it in enumerate(its, 1):
            items[f"ws{n}.{q}"] = (n, q, it)
    for q, it in ws12_numbered():
        items[f"ws12.{q}"] = (12, q, it)
    svgs_by_page = {}
    allsv = []
    for i, p in enumerate(pages, 1):
        svgs_by_page[i] = parse_svgs(p)
    for fname in ("resource.html", "preview.html", "shots.html", "cover.html", "p1.html", "p2.html", "p3.html"):
        fp = os.path.join(BUILD, fname)
        if not os.path.exists(fp):
            errs.append(f"build/{fname} missing")
            continue
        for sv in parse_svgs(open(fp).read()):
            allsv.append((fname, sv))
    incomplete_ok = {"guide.3a"}
    nbars = ntoks = nties = 0
    drawn, meters = set(), set()
    cps_all = set()
    for fname, sv in allsv:
        sid = sv["sid"]
        cps_all |= sv["cps"]
        it = items.get(sid)
        for bi, b in enumerate(sv["bars"]):
            for sy, dt, u, cp, dg in zip(b["syms"], b["dots"], b["us"], b["cp"], b["dotglyphs"]):
                drawn.add((sy, dt))
                ntoks += 1
                if u != UNITS[sy] * (3 if dt else 2) // 2:
                    errs.append(f"{fname} {sid}: token {sy} dot={dt} has {u} units")
                if dg != dt:
                    errs.append(f"{fname} {sid}: {dg} dot glyphs for dot={dt}")
                exp = {"w": "E1D2", "h": "E1D3", "q": "E1D5", "e": "E1D7"}[sy]
                if cp not in (exp, "E0A4" if sy == "e" else exp):
                    errs.append(f"{fname} {sid}: glyph {cp} for {sy}")
        if sv["opts"]:
            continue
        m = sv["meter"]
        if m:
            meters.add(m)
            if sv["tsg"] != [m]:
                errs.append(f"{fname} {sid}: time signature glyph group {sv['tsg']} vs {m}")
        e_head = sum(1 for b in sv["bars"] for cp in b["cp"] if cp == "E0A4")
        if e_head != 2 * sv["beams"]:
            errs.append(f"{fname} {sid}: {e_head} beamed heads but {sv['beams']} beams")
        # ties
        flags = sum(sum(b["tie"]) for b in sv["bars"])
        if flags != len(sv["ties"]):
            errs.append(f"{fname} {sid}: tie flags {flags} vs tie arcs {len(sv['ties'])}")
        for (mi, i), (mj, j) in sv["ties"]:
            nties += 1
            if not (mj == mi + 1 and i == len(sv["bars"][mi]["us"]) - 1 and j == 0 and sv["bars"][mj]["tied"][0]):
                errs.append(f"{fname} {sid}: a tie does not cross a barline from the last to the first note")
        # boxes
        if sv["boxes"] and not sv["ties"] and len(sv["boxes"]) == sum(len(b["us"]) for b in sv["bars"]):
            us = [u for b in sv["bars"] for u in b["us"]]
            for (val, shown), u in zip(sv["boxes"], us):
                if val != fmt_b(u) or (sv["mode"] == "key" and shown != val) or (sv["mode"] == "blank" and shown):
                    errs.append(f"{fname} {sid}: box {val}/{shown} for {u} units")
        for (val, shown) in sv["boxes"]:
            if sv["mode"] == "key" and shown != val:
                errs.append(f"{fname} {sid}: key box not filled")
        if not m:
            continue
        for bi, b in enumerate(sv["bars"]):
            nbars += 1
            tot = sums(b) + b["gap"]
            if sid in incomplete_ok:
                continue
            if it:
                n, q, item = it
                if item.kind in ("count", "tie", "complete") and tot != MU[m]:
                    errs.append(f"{fname} {sid}: bar {bi + 1} has {tot} units, meter {m}")
                if item.kind == "adddot" and not (tot < MU[m] and b["gap"] == 0):
                    errs.append(f"{fname} {sid}: add-the-dot bar is not short")
                if item.kind == "complete" and b["gap"] == 0:
                    errs.append(f"{fname} {sid}: no gap")
            elif tot != MU[m]:
                errs.append(f"{fname} {sid}: bar {bi + 1} has {tot} units, meter {m}")
    allowed_cps = {"E1D2", "E1D3", "E1D5", "E1D7", "E0A4", "E1E7", f"{DIGIT + 2:X}", f"{DIGIT + 3:X}", f"{DIGIT + 4:X}"}
    if cps_all - allowed_cps:
        errs.append(f"unexpected glyphs drawn: {sorted(cps_all - allowed_cps)}")
    if drawn != NOTE_SET:
        errs.append(f"note values drawn {sorted(drawn)} differ from the claim {sorted(NOTE_SET)}")
    if meters != set(METERS):
        errs.append(f"meters drawn {sorted(meters)}")
    # --- keys: recompute every answer from the student pages
    keyrows = {}
    for i in (P_KEY0, P_KEY0 + 1, P_KEY0 + 2):
        for m in KEY_RE.finditer(pages[i - 1]):
            keyrows[(int(m.group(1)), m.group(2), m.group(3), m.group(4), i)] = (m.group(5), m.group(6))
    svg_by_sid = {}
    for i in range(P_WS0, P_WS0 + NWS):
        for sv in svgs_by_page[i]:
            svg_by_sid[sv["sid"]] = (i, sv)
    seen = set()
    for (n, item, row, kind, kpage), (ans, txt) in keyrows.items():
        if kpage != p_key(n):
            errs.append(f"key row of worksheet {n} sits on page {kpage}, expected {p_key(n)}")
        if n == 1:
            seen.add((1, item, row))
            if item == "A":
                r = int(row)
                a = svg_by_sid[f"ws1.A{r}p"][1]["bars"][0]["us"][0] / 2
                d = svg_by_sid[f"ws1.A{r}d"][1]["bars"][0]["us"][0] / 2
                if ans != f"{hv(a)}/{hv(d - a)}/{hv(d)}" or d != 1.5 * a:
                    errs.append(f"ws1 row {r}: key {ans} vs drawn notes {a}, {d}")
                pg = pages[p_ws(1) - 1]
                rm = re.search(rf'<tr data-row="{r}" data-p="([^"]*)" data-a="([^"]*)" data-d="([^"]*)"', pg)
                if not rm or "/".join(rm.groups()) != ans:
                    errs.append(f"ws1 row {r}: table attrs differ from the key")
            elif item == "B":
                sv = svg_by_sid[f"ws1.B{row}"][1]
                if ans != ",".join(fmt_b(u) for u in sv["bars"][0]["us"]):
                    errs.append(f"ws1 part B row {row}: key {ans}")
            continue
        sid = f"ws{n}.{item}"
        seen.add((n, int(item)))
        if sid not in svg_by_sid:
            errs.append(f"key row {sid} has no student item")
            continue
        pg, sv = svg_by_sid[sid]
        o = svg_by_sid.get(sid + "o", (0, None))[1]
        got = derive(kind, sv["meter"], sv, o)
        if got != ans:
            errs.append(f"{sid}: key says {ans!r}, the page works out to {got!r}")
        if kind == "adddot":
            for mm in re.finditer(r"dot the (\w+) note \(the (\d)\w\w note\)", txt):
                bi = [x for x in re.finditer(r"bar (\d+):", txt)]
            for bn, mm in enumerate(re.finditer(r"dot the (\w+) note \(the (\d)\w\w note\)", txt)):
                idx = int(mm.group(2)) - 1
                if NAME[sv["bars"][bn]["syms"][idx]] != mm.group(1):
                    errs.append(f"{sid}: key names the wrong note")
        if kind == "tie":
            (mi, i), (mj, j) = sv["ties"][0]
            sa, sb = sv["bars"][mi]["syms"][i], sv["bars"][mj]["syms"][j]
            da, db = sv["bars"][mi]["dots"][i], sv["bars"][mj]["dots"][j]
            if f"({tok_name(sa, da)} tied to a {tok_name(sb, db)})" not in txt:
                errs.append(f"{sid}: tie note names in the key differ from the notation")
        if p_ws(n) != pg:
            errs.append(f"{sid}: student item is on page {pg}, expected {p_ws(n)}")
    for n, its in list(WS.items()):
        for q in range(1, len(its) + 1):
            if (n, q) not in seen:
                errs.append(f"worksheet {n} item {q} has no key row")
    for q, _ in ws12_numbered():
        if (12, q) not in seen:
            errs.append(f"worksheet 12 item {q} has no key row")
    # --- page references on worksheets: the key page named holds EVERY item of the worksheet
    for n in range(1, NWS + 1):
        p = pages[p_ws(n) - 1]
        kp = [int(x) for x in re.findall(r"Answer key on page (\d+)", text_of(p))]
        if not kp or set(kp) != {p_key(n)}:
            errs.append(f"worksheet {n} names key pages {kp}")
            continue
        kt = pages[kp[0] - 1]
        if f'<div class="kw" data-ws="{n}">' not in kt:
            errs.append(f"worksheet {n} is not on its key page {kp[0]}")
        nkeys = len([1 for k in keyrows if k[0] == n and k[4] == kp[0]])
        ebn = len(re.findall(r'<div class="eb" data-ws="%d" data-item="\d+"' % n, p))
        if n != 1 and ebn != nkeys:
            errs.append(f"worksheet {n}: {ebn} items on the page, {nkeys} key rows on page {kp[0]}")
    # teacher table
    tp = pages[1]
    for n in range(1, NWS + 1):
        m = re.search(rf'<tr data-ws="{n}"><td class="c"><b>{n}</b></td><td>[^<]*</td><td>[^<]*</td><td class="c">(\d+)</td><td class="c">(\d+)</td></tr>', tp)
        if not m or (int(m.group(1)), int(m.group(2))) != (p_ws(n), p_key(n)):
            errs.append(f"teacher table row {n}: {m.groups() if m else None}")
    ranges = {k: (int(re.search(r'data-wsfirst="(\d+)"', pages[P_KEY0 + k - 2]).group(1)), int(re.search(r'data-wslast="(\d+)"', pages[P_KEY0 + k - 2]).group(1))) for k in (1, 2, 3)}
    for n in range(1, NWS + 1):
        a, b = ranges[(n - 1) // 4 + 1]
        if not a <= n <= b:
            errs.append(f"worksheet {n} outside the range of its key page")
    # --- numbers claimed in the how-text, recomputed from the drawing
    for n in range(1, NWS + 1):
        p = pages[p_ws(n) - 1]
        sv = [s for s in svgs_by_page[p_ws(n)] if not s["opts"]]
        t = text_of(re.search(r'<p class="how">.*?</p>', p, re.S).group(0))
        nbar = sum(len(s["bars"]) for s in sv)
        claims = {2: ("bars in all", nbar), 3: ("bars in all", nbar), 4: ("bars have", nbar), 5: ("bars", nbar), 6: ("bars", nbar), 9: ("bars in all", nbar), 10: ("bars", nbar),
                  7: ("lines", len(sv)), 8: ("lines", len(sv)), 11: ("bars", nbar)}
        if n in claims:
            word, val = claims[n]
            m = re.search(r"(\d+) " + word, t)
            if not m or int(m.group(1)) != val:
                errs.append(f"worksheet {n}: text says {m.group(1) if m else None} {word}, drawn {val}")
        if n == 1:
            m = re.search(r"each of the (\d+) notes", t)
            nn = sum(len(s["bars"][0]["us"]) for s in sv if s["sid"].startswith("ws1.B"))
            if not m or int(m.group(1)) != nn:
                errs.append(f"worksheet 1: notes claimed {m.group(1) if m else None}, drawn {nn}")
            if f"Finish the {len(WS1_C)} sentences" not in t or t.count("____") + len(re.findall(r'class="bl"', p)) < 3:
                errs.append("worksheet 1: sentences")
        if n == 12:
            m = re.search(r"(\d+) items", t)
            if not m or int(m.group(1)) != len(re.findall(r'<div class="eb" data-ws="12"', p)):
                errs.append("worksheet 12: item count claim")
        msets = {2: {"2/4", "3/4"}, 3: {"4/4"}, 4: {"3/4", "4/4"}, 6: {"4/4"}}
        if n in msets and {s["meter"] for s in sv} != msets[n]:
            errs.append(f"worksheet {n}: meters drawn {sorted({s['meter'] for s in sv})}")
        if n == 9 or n == 10:
            if any(s["meter"] == "" for s in sv):
                errs.append("meter missing")
            if len({s["meter"] for s in sv}) < 3:
                errs.append(f"worksheet {n}: expected all three meters")
        if n == 10 and not all(sum(b["dots"]) == 1 for s in sv for b in s["bars"]):
            errs.append("worksheet 10: every bar must have exactly one dotted note")
        if n == 11:
            if not all(s["bars"][0]["gap"] > 0 for s in sv):
                errs.append("worksheet 11: a bar without a gap")
    # --- forbidden or unsupported words everywhere
    alltext = " ".join(text_of(open(os.path.join(BUILD, f)).read()) for f in ("resource.html", "preview.html", "cover.html", "p1.html", "p2.html", "p3.html") if os.path.exists(os.path.join(BUILD, f)))
    alltext += " " + (open(UPLOAD).read() if os.path.exists(UPLOAD) else "")
    for bad in (r"sixteenth", r"dotted eighth", r"slur", r"\brests?\b", r"no prep", r"print and go", r"no-prep", r"classroom-tested", r"hand-?made", r"\bAI\b"):
        if re.search(bad, alltext, re.I):
            errs.append(f"unsupported wording found: {bad}")
    return {"drawn": drawn, "nbars": nbars, "ntoks": ntoks, "nties": nties, "pages": pages}


def verify_listing(errs, res):
    up = open(UPLOAD).read()
    desc = re.search(r"## 2\. Description\n\n```\n(.*?)```", up, re.S).group(1)
    t = re.search(r"## 1\. Title\n\n```\n(.*?)\n```", up, re.S).group(1)
    if t != LISTING_TITLE or len(t) > 80:
        errs.append("title")
    for must in (f"{NWS} one-page worksheets", f"({TOTAL_PAGES} pages, PDF", f"Total: {TOTAL_PAGES} pages", NOTE_CLAIM, METER_CLAIM, "3 answer key pages",
                 f"pages {P_WS0}-{p_ws(NWS)}", f"pages {P_KEY0}-{P_KEY0 + 2}", "Please leave a rating", "Follow the Hudson Beat store"):
        if must not in desc:
            errs.append(f"description lacks {must!r}")
    secs = re.findall(r"^- (.*?): (\d+)$", up.split("## 5.")[1].split("## 6.")[0], re.M)
    total = [int(c) for n, c in secs if n == "Total"]
    parts = sum(int(c) for n, c in secs if n != "Total")
    if total != [TOTAL_PAGES] or parts != TOTAL_PAGES:
        errs.append(f"page count by section {parts} vs total {total}")
    tj = json.load(open(TPT_JSON))
    tags = json.load(open(os.path.join(TPT, "TAG-OPTIONS.json")))["options"]
    subs = json.load(open(os.path.join(TPT, "SUBJECT-OPTIONS.json")))
    subs = subs if isinstance(subs, list) else subs.get("options", [])
    for x in tj["tags"]:
        if x not in tags:
            errs.append(f"tag {x} not an option")
    for x in tj["subjects"]:
        if x not in subs:
            errs.append(f"subject {x} not an option")
    if len(tj["grades"]) > 4 or tj["pages"] != TOTAL_PAGES or float(tj["price"]) != 4.5:
        errs.append("tpt.json fields")
    if not LISTING_TITLE.lower().startswith("dotted notes and ties worksheets"):
        errs.append("search phrase not first")


def verify_files(res):
    errs = []
    from pypdf import PdfReader
    for pth, n in ((PDF, TOTAL_PAGES), (PREVIEW_PDF, 4)):
        r = PdfReader(pth)
        if len(r.pages) != n:
            errs.append(f"{os.path.basename(pth)} has {len(r.pages)} pages, expected {n}")
        for pg in r.pages:
            if abs(float(pg.mediabox.width) - 612) > 1 or abs(float(pg.mediabox.height) - 792) > 1:
                errs.append("page size is not US Letter")
                break
        imgs = list(r.pages[0].images)
        if not imgs:
            errs.append(f"{os.path.basename(pth)}: page 1 shows no mock-up image")
        out = subprocess.run(["pdffonts", pth], capture_output=True, text=True).stdout.splitlines()[2:]
        for line in out:
            if line.split()[-5] != "yes":
                errs.append(f"font not embedded: {line.split()[0]}")
    from PIL import Image
    for pth in [COVER_PNG] + PREVIEW_PNGS:
        if Image.open(pth).size != (2000, 2000):
            errs.append(f"{pth} is not 2000x2000")
    # previews: labels name the right pages
    pages = res["pages"]
    p2 = text_of(open(os.path.join(BUILD, "p2.html")).read())
    m = re.search(r"Worksheet (\d+) Add the dot.*?Answer key page (\d+) worksheets (\d+)-(\d+)", p2)
    if not m:
        errs.append("preview 2 labels not found")
    else:
        n, k, a, b = map(int, m.groups())
        ksec = pages[k - 1]
        fa, fb = int(re.search(r'data-wsfirst="(\d+)"', ksec).group(1)), int(re.search(r'data-wslast="(\d+)"', ksec).group(1))
        if (a, b) != (fa, fb) or not fa <= n <= fb or WS_TITLES[n].split(":")[0] != "Add the dot":
            errs.append(f"preview 2 labels disagree with the pages: {m.groups()}")
    p1 = text_of(open(os.path.join(BUILD, "p1.html")).read())
    for must in (f"{NWS} worksheets", f"{TOTAL_PAGES} pages", f"Grades {GRADES_TXT}".upper()):
        if must.lower() not in p1.lower():
            errs.append(f"preview 1 lacks {must}")
    p3 = open(os.path.join(BUILD, "p3.html")).read()
    if len(re.findall(r'class="gridc chk"', p3)) != NWS:
        errs.append("preview 3 grid count")
    for n in range(1, NWS + 1):
        if f"Page {p_ws(n)}</div>" not in p3 or escape(WS_TITLES[n]) not in p3:
            errs.append(f"preview 3 card {n}")
    cv = text_of(open(os.path.join(BUILD, "cover.html")).read())
    for must in (f"{NWS} WORKSHEETS", f"{TOTAL_PAGES} PAGES", f"GRADES {GRADES_TXT}"):
        if must.lower() not in cv.lower():
            errs.append(f"cover lacks {must}")
    return errs


def regenerate_all():
    """Rebuild every page and square in memory (collecting geometry errors) and return the texts for the stale check."""
    del GEO_ERRS[:]
    mock = f"sh{len(SHOT_LIST) + 1}.png"
    texts = {"shots.html": html_doc([page_for(k, a, True) for k, a in SHOT_LIST] + [ws_page(MOCK_WS, False)], "shots"),
             "preview.html": html_doc(preview_pages(mock), "Preview"),
             "resource.html": html_doc(full_pages(mock), TITLE),
             "cover.html": cover_square(mock),
             "p1.html": preview_square_1(["sh1.png", "sh2.png", "sh3.png"]),
             "p2.html": preview_square_2(["sh4.png", "sh5.png"]),
             "p3.html": preview_square_3()}
    return texts


def check():
    errs = verify_data()
    texts = regenerate_all()
    errs += sorted(set(GEO_ERRS))
    for name, t in texts.items():
        p = os.path.join(BUILD, name)
        if not os.path.exists(p) or open(p).read() != t:
            errs.append(f"build/{name} is stale or missing: run gen.py")
    for html, out in (("cover.html", COVER_PNG), ("p1.html", PREVIEW_PNGS[0]), ("p2.html", PREVIEW_PNGS[1]), ("p3.html", PREVIEW_PNGS[2]), ("resource.html", PDF), ("preview.html", PREVIEW_PDF)):
        a = os.path.join(BUILD, html)
        if os.path.exists(a) and os.path.exists(out) and os.path.getmtime(out) + 2 < os.path.getmtime(a):
            errs.append(f"{os.path.basename(out)} is older than build/{html}: stale raster")
    mk = os.path.join(BUILD, f"sh{len(SHOT_LIST) + 1}.png")
    if not os.path.exists(mk) or os.path.getmtime(mk) + 2 < os.path.getmtime(os.path.join(BUILD, "shots.html")):
        errs.append("mock-up image missing or older than shots.html")
    res = None
    if not errs:
        res = verify_resource(errs)
        if res:
            verify_listing(errs, res)
            errs += verify_files(res)
            errs += layout_check()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        print(f"({len(errs)} problems)")
        sys.exit(1)
    print(f"CHECK OK: {TOTAL_PAGES} pages, {NWS} worksheets, {res['nbars']} bars and {res['ntoks']} notes read back from every rendered page, preview, cover and key; "
          f"every bar adds up to its meter (add-the-dot, gap and mistake bars in their stated state); {res['nties']} ties all cross a barline; "
          f"note values drawn = {NOTE_CLAIM}; every key answer recomputed from the student pages; every key and page reference true for every item; "
          f"claimed bar/line/note counts match; no two drawn things closer than {GAP} pt; PDFs {TOTAL_PAGES}/4 Letter pages with page-1 mock-up, fonts embedded; images 2000x2000; layout ok; rasters fresh.")



if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
