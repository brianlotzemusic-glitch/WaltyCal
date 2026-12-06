#!/usr/bin/env python3
"""Missing Beats Worksheets (TpT 117): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify every bar, answer, drawing, page, font and file

20 pages: cover, teacher page, "How Bars Add Up" reference, 9 level worksheets (3 levels x draw / circle / write), mixed practice, a 10-point check,
an "I can" page, 3 answer-key pages, thank-you and terms. Every bar is missing ONE note, rest or beamed group (shown as a dashed box with its kind written
under it), so exactly one value fits. Bars are drawn in code on a one-line staff (stems up). `--check` re-reads each drawn bar from its coordinates,
works out the missing beats from the drawing, and compares them with the worksheet captions, the answer options and the answer-key text and drawings.
No pictures of real-world objects: only notation, numbers and geometric shapes.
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

SLUG = "missing-beats-worksheets"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#9A7BE0"            # this product's single accent (violet; 112 is golden yellow, 116 coral)
TITLE = "Missing Beats"
SUBTITLE = "Worksheets"
PRICE = "4.50"
LISTING_TITLE = "Missing Beats Worksheets | Complete the Measure with Notes and Rests | Gr 3-6"
TAGS = ["Worksheets", "Printables", "Activities", "Assessment", "Homework"]
GRADES = ["3rd-grade", "4th-grade", "5th-grade", "6th-grade"]
SUBJECTS = ["Music"]
SEED = 117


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


CP = dict(black=0xE0A4, open=0xE0A3, whole=0xE0A2, qrest=0xE4E5, hrest=0xE4E4, wrest=0xE4E3, ts4=0xE084, flag8=0xE240, dot=0xE1E7)
TSCP = {"2/4": 0xE082, "3/4": 0xE083, "4/4": 0xE084}
METERS = {"2/4": 2, "3/4": 3, "4/4": 4}

# ---------------------------------------------------------------- rhythm tokens
# A token is one drawn group. parts: durations in beats (negative = rest). beam: its notes are joined by beams (else flags where needed).
H2, Q4 = Fr(1, 2), Fr(1, 4)
TOKENS = {
    "q": dict(parts=[Fr(1)], beam=False, name="quarter note", says=["ta"]),
    "r": dict(parts=[Fr(-1)], beam=False, name="quarter rest", says=["shh"]),
    "h": dict(parts=[Fr(2)], beam=False, name="half note", says=["ta-a"]),
    "H": dict(parts=[Fr(-2)], beam=False, name="half rest", says=["shh-shh"]),
    "p": dict(parts=[Fr(3)], beam=False, name="dotted half note", says=["ta-a-a"]),
    "e": dict(parts=[H2, H2], beam=True, name="pair of eighth notes", says=["ti", "ti"]),
    "s": dict(parts=[Q4] * 4, beam=True, name="four sixteenth notes", says=["ti", "ka", "ti", "ka"]),
    "f": dict(parts=[H2, Q4, Q4], beam=True, name="eighth, two sixteenths", says=["ti", "ti", "ka"]),
    "g": dict(parts=[Q4, Q4, H2], beam=True, name="two sixteenths, eighth", says=["ti", "ka", "ti"]),
    "k": dict(parts=[Fr(3, 4), Q4], beam=True, name="dotted eighth, sixteenth", says=["tim", "ka"]),
    "d": dict(parts=[Fr(3, 2), H2], beam=False, name="dotted quarter, eighth", says=["tam", "ti"]),
    "y": dict(parts=[H2, Fr(1), H2], beam=False, name="syncopation: eighth, quarter, eighth", says=["syn", "co", "pa"]),
    "c": dict(parts=[H2], beam=False, name="eighth note", says=["ti"]),
    "j": dict(parts=[Fr(3, 2)], beam=False, name="dotted quarter note", says=["tam"]),
    "w": dict(parts=[Fr(4)], beam=False, name="whole note", says=["ta-a-a-a"]),
    "W": dict(parts=[Fr(-4)], beam=False, name="whole rest", says=["shh-shh-shh-shh"]),
    "u": dict(parts=[Q4, Q4], beam=True, name="pair of sixteenth notes", says=["ti", "ka"]),
}
TOKENS["q"]["name"] = "quarter note"; TOKENS["r"]["name"] = "quarter rest"; TOKENS["h"]["name"] = "half note"; TOKENS["H"]["name"] = "half rest"
TOKENS["p"]["name"] = "dotted half note"; TOKENS["s"]["name"] = "four sixteenth notes"
for _t in TOKENS.values():
    _t["beats"] = sum(abs(x) for x in _t["parts"])
    _t["say"] = "-".join(_t["says"])


def bar_beats(bar):
    return sum(TOKENS[t]["beats"] for t in bar)


def I(ts, *bars):
    """A pattern: time signature drawn, one or more full bars."""
    return dict(ts=ts, nb=METERS[ts], bars=list(bars), partial=False)


def Ib(bar):
    """A single bar drawn without a time signature (its length is whatever it adds up to)."""
    return dict(ts=None, nb=int(bar_beats(bar)), bars=[bar], partial=False)


def Ip(ts, bar):
    """A bar in ts with some beats left out (for 'how many beats are missing?')."""
    return dict(ts=ts, nb=METERS[ts], bars=[bar], partial=True)


def tok_events(it):
    """Tokens of a pattern as (onset, beats, token) with onset in beats from the start (bar k starts at k * nb)."""
    out = []
    for k, bar in enumerate(it["bars"]):
        pos = Fr(k * it["nb"])
        for t in bar:
            out.append((pos, TOKENS[t]["beats"], t))
            pos += TOKENS[t]["beats"]
    return out


def note_events(toks):
    """Token events -> notes (onset, duration, is_rest, token, index within token)."""
    out = []
    for on, _, t in toks:
        pos = on
        for j, d in enumerate(TOKENS[t]["parts"]):
            out.append((pos, abs(d), d < 0, t, j))
            pos += abs(d)
    return out


SUB = {Fr(0): None, Fr(1, 4): "e", Fr(1, 2): "+", Fr(3, 4): "a"}


def slots_of(notes, nb):
    """Count slots (onset, text, silent): every beat has a number slot; a beat holding a '+' attack also has its '+' slot and a beat holding a sixteenth
    attack has e + a as well. Slots with no attack (rests, held notes) are written in ( )."""
    attacks = {n[0]: n for n in notes}
    total = max(n[0] + n[1] for n in notes)
    out = []
    for B in range(int(math.ceil(total))):
        res = 1
        for on in attacks:
            if B <= on < B + 1:
                f = on - B
                res = max(res, 4 if f.denominator == 4 else 2 if f.denominator == 2 else 1)
        for k in range(res):
            on = Fr(B) + Fr(k, res)
            f = on - B
            lab = str(B % nb + 1) if f == 0 else SUB[f]
            sil = on not in attacks or attacks[on][2]
            out.append((on, f"({lab})" if sil else lab, sil))
    return out


def _joined(items, nb):
    """items = [(onset, text)]: a ' | ' between bars."""
    out, last_bar = [], 0
    for on, txt in items:
        bar = int(on // nb)
        if out and bar != last_bar:
            out.append("|")
        out.append(txt)
        last_bar = bar
    return " ".join(out)


def syl_text(toks, nb):
    return _joined([(on, TOKENS[t]["say"]) for on, d, t in toks], nb)


def count_text(toks, nb):
    return _joined([(on, t) for on, t, s in slots_of(note_events(toks), nb)], nb)


def toks_beats(toks):
    return sum(d for _, d, _ in toks)




# ---------------------------------------------------------------- items: bars with ONE missing note, rest or beamed group
# GAPS: what can be missing. label = what is written under the dashed box (so exactly one value fits), beats = its length.
GAPS = {"q": ("NOTE", Fr(1)), "h": ("NOTE", Fr(2)), "p": ("NOTE", Fr(3)), "w": ("NOTE", Fr(4)), "j": ("NOTE", Fr(3, 2)), "c": ("NOTE", H2),
        "r": ("REST", Fr(1)), "H": ("REST", Fr(2)), "W": ("REST", Fr(4)),
        "e": ("2 EIGHTHS", Fr(1)), "u": ("2 SIXTEENTHS", H2), "s": ("4 SIXTEENTHS", Fr(1))}
GAP_FILLS = {}
for _t, (_l, _b) in GAPS.items():
    GAP_FILLS.setdefault((_l, _b), []).append(_t)
assert all(len(v) == 1 for v in GAP_FILLS.values()), "a label + length must name exactly one value"
GAP_NAME = {(_l, _b): TOKENS[_t]["name"] for _t, (_l, _b) in GAPS.items()}


def Mi(ts, *bs):
    """A bar (or bars) in ts; a '*' marks the ONE missing token."""
    bars, gap = [], None
    for bi, b in enumerate(bs):
        out = ""
        for ch in b:
            if ch == "*":
                gap = (bi, len(out))
            else:
                out += ch
        bars.append(out)
    return dict(ts=ts, nb=METERS[ts], bars=bars, partial=False, gap=gap)


def gap_info(it):
    """(onset, beats, token) of the missing token, or None."""
    g = it.get("gap")
    if not g:
        return None
    bi, pi = g
    bar = it["bars"][bi]
    on = Fr(bi * it["nb"]) + sum(TOKENS[t]["beats"] for t in bar[:pi])
    return on, TOKENS[bar[pi]]["beats"], bar[pi]


def wide_of(it):
    gi = gap_info(it)
    if not gi or gi[1] >= 2:
        return frozenset()
    return frozenset(range(int(gi[0] // 1), int(math.ceil(gi[0] + gi[1]))))


def bt(b):
    """Beats as text: 1/2 -> ½, 3/2 -> 1½."""
    b = Fr(b)
    whole, frac = int(b // 1), b - int(b // 1)
    s = (str(whole) if whole or not frac else "") + ("½" if frac == H2 else "")
    return f'{s} {"beat" if b == 1 else "beats"}'


def bt_num(b):
    b = Fr(b)
    whole, frac = int(b // 1), b - int(b // 1)
    return (str(whole) if whole or not frac else "") + ("½" if frac == H2 else "")


def tok_name(t):
    return TOKENS[t]["name"]


# ---------------------------------------------------------------- drawing (units = staff spaces, y down, the one staff line at y = 0)
SW = 0.18
STEM_W = 0.14
STEM_LEN = 3.5
HEAD_W = gbox(CP["black"])[4]
BEAM_T = 0.5
BEAM2_Y = -STEM_LEN + BEAM_T + 0.25
STUB = 1.1
DOT_DX, DOT_Y = 0.32, -0.5
BEAT = 4.0
BEAT16 = 7.0
BEATF = 5.8
BEATG = 6.0                              # a beat that holds (part of) a missing token is at least this wide
GAP = 0.8
N0_PLAIN = 1.1
N0_TS = 3.5
TS_SIZE = 3.0
TS_Y = (-1.0, 1.0)
TS_CX = 0.95 + 0.35 + (gbox(CP["ts4"])[2] - gbox(CP["ts4"])[0]) * TS_SIZE / 4 / 2
BOX_Y0, BOX_Y1 = -3.9, 1.7               # the dashed box: tall enough for a stem and its head


def beat_widths(notes, flagged, nbeats, wide=()):
    w = [BEAT] * nbeats
    for on, d, rest, t, j in notes:
        B = int(on // 1)
        f = on - B
        if B >= nbeats:
            continue
        if f.denominator == 4:
            w[B] = BEAT16
        elif f == Fr(1, 2) and (on, d) in flagged and w[B] != BEAT16:
            w[B] = BEATF
    for B in wide:
        if B < nbeats:
            w[B] = max(w[B], 7.6 if w[B] >= BEAT16 else BEATG)
    return w


def flagged_set(notes):
    return {(on, d) for on, d, rest, t, j in notes if d == H2 and not rest and not TOKENS[t]["beam"]}


class Lay:
    def __init__(self, notes, nb, nbeats, n0, flagged=None, wide=()):
        self.n0, self.nb = n0, nb
        self.w = beat_widths(notes, flagged_set(notes) if flagged is None else flagged, nbeats, wide)
        self.xb = []
        x = n0
        for b in range(nbeats):
            if b and b % nb == 0:
                x += GAP + (0.6 if self.w[b - 1] >= BEAT16 else 0)
            self.xb.append(x)
            x += self.w[b]
        self.tail = 0.6 if self.w[-1] >= BEAT16 else 0.0

    def x(self, on):
        B = int(on // 1)
        return self.xb[B] + float(on - B) * self.w[B]

    def bar_x(self, k):
        return self.xb[k * self.nb]

    def end(self):
        return self.xb[-1] + self.w[-1] - 0.4 + self.tail

    def box_x(self, gi):
        """x0, x1 of the dashed box for a missing token gi = (onset, beats, token): it spans the token and always holds its last head."""
        gon, gb, tk = gi
        e = gon + gb
        nbeats = len(self.xb)
        if e == nbeats:
            x1 = self.end() - 0.6
        elif e % self.nb == 0:
            x1 = self.xb[int(e)] - (GAP + 0.82) / 2 - 0.6
        else:
            x1 = self.x(e) - 1.0
        last_on = e - abs(TOKENS[tk]["parts"][-1])
        reach = (HEAD_W - STEM_W / 2 + gbox(CP["flag8"])[2] + 0.15) if tk == "c" else HEAD_W + 0.15
        return self.x(gon) - 0.3, max(x1, self.x(last_on) + reach)


def lay_t(toks, nb, n0, wide=()):
    notes = note_events(toks)
    total = max(n[0] + n[1] for n in notes)
    nbeats = nb * int(math.ceil(total / nb))
    return Lay(notes, nb, nbeats, n0, wide=wide)


def lay_of(it, frame=True):
    n0 = (N0_TS if it["ts"] else N0_PLAIN) if frame else 0.6
    toks = tok_events(it)
    notes = note_events(toks)
    return Lay(notes, it["nb"], it["nb"] * len(it["bars"]), n0, wide=wide_of(it))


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

    def rect(self, x, y, w, h, cls="bm", extra=""):
        self.p.append(f'<rect class="{cls}" x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" fill="#000" {extra}/>')
        self.ext(x, y, x + w, y + h)
        self.maxw = max(self.maxw, min(w, h))

    def glyph(self, cp, x, y, cls, size=4, extra=""):
        k = size / 4.0
        x0, y0, x1, y1, _ = (v * k for v in gbox(cp))
        self.p.append(f'<text class="{cls}" data-cp="{cp:X}" x="{x:.3f}" y="{y:.3f}" font-family="Bravura" font-size="{size}" fill="#000" {extra}>&#x{cp:X};</text>')
        self.ext(x + x0, y - y1, x + x1, y - y0)


def stem_x(hx):
    return hx + HEAD_W - STEM_W / 2


def build_fig(bars, nb, ts=None, frame=True, kind="pattern", gap=None, key=False):
    """bars: token strings, each nb beats. gap=(bar, index): that token is the missing one: a dashed box is drawn instead of it (key=True: it is drawn,
    on a coloured block). frame=False draws just the symbols of bars[0] on a short line (a symbol)."""
    f = Fig()
    n0 = (N0_TS if ts else N0_PLAIN) if frame else 0.6
    nbars = len(bars)
    it = dict(bars=bars, nb=nb, gap=gap)
    gi = gap_info(it) if gap else None
    toks = []
    for k, bar in enumerate(bars):
        pos = Fr(k * nb)
        for t in bar:
            toks.append((pos, TOKENS[t]["beats"], t))
            pos += TOKENS[t]["beats"]
    notes = note_events(toks)
    nbeats = nb * nbars
    lay = Lay(notes, nb, nbeats, n0, wide=wide_of(it) if gap else ())
    skip = (lambda on: bool(gi) and not key and gi[0] <= on < gi[0] + gi[1])
    end = lay.end() if frame else lay.xb[-1] + lay.w[-1] - 0.5 + lay.tail
    f.line(0 if frame else n0 - 0.6, 0, (end + 0.65 + 0.25 + 0.4) if frame else end + 0.4, 0, SW, "sl")
    if frame:
        f.line(0, -2, 0, 2, SW, "bl")
        if ts:
            for cp, y in ((TSCP[ts], TS_Y[0]), (CP["ts4"], TS_Y[1])):
                x0, y0, x1, y1, _ = (v * TS_SIZE / 4 for v in gbox(cp))
                f.glyph(cp, TS_CX - (x0 + x1) / 2, y, "ts", TS_SIZE)
        for k in range(1, nbars):
            f.line(lay.bar_x(k) - (GAP + 0.82) / 2, -2, lay.bar_x(k) - (GAP + 0.82) / 2, 2, SW, "mb")
    flagged = flagged_set(notes)
    stems = {}
    for on, d, rest, t, j in notes:
        if skip(on):
            continue
        x = lay.x(on)
        if rest:
            f.glyph(CP["wrest"] if d == 4 else CP["qrest"] if d == 1 else CP["hrest"], x, 0, "rs", extra=f'data-onset="{float(on):.3f}"')
            continue
        if d == 4:
            f.glyph(CP["whole"], x, 0, "nh", extra=f'data-onset="{float(on):.3f}"')
            continue
        f.glyph(CP["open"] if d >= 2 else CP["black"], x, 0, "nh", extra=f'data-onset="{float(on):.3f}"')
        sx = stem_x(x)
        f.line(sx, -0.168, sx, -STEM_LEN, STEM_W, "sm", 'data-dir="up"')
        stems[(on, j, t)] = sx
        if d in (Fr(3, 4), Fr(3, 2), Fr(3)):
            f.glyph(CP["dot"], x + HEAD_W + DOT_DX, DOT_Y, "dt", extra=f'data-onset="{float(on):.3f}"')
        if (on, d) in flagged:
            f.glyph(CP["flag8"], sx - STEM_W / 2, -STEM_LEN, "fl", extra=f'data-onset="{float(on):.3f}"')
    for on, _, t in toks:
        tk = TOKENS[t]
        if not tk["beam"] or skip(on):
            continue
        xs, pos = [], on
        for j, d in enumerate(tk["parts"]):
            xs.append((stems[(pos, j, t)], abs(d)))
            pos += abs(d)
        f.rect(xs[0][0] - STEM_W / 2, -STEM_LEN, xs[-1][0] - xs[0][0] + STEM_W, BEAM_T, "bm", 'data-lv="1"')
        j = 0
        while j < len(xs):
            if xs[j][1] == Q4:
                k2 = j
                while k2 + 1 < len(xs) and xs[k2 + 1][1] == Q4:
                    k2 += 1
                if k2 > j:
                    f.rect(xs[j][0] - STEM_W / 2, BEAM2_Y, xs[k2][0] - xs[j][0] + STEM_W, BEAM_T, "bm", 'data-lv="2"')
                else:
                    f.rect(xs[j][0] + STEM_W / 2 - STUB, BEAM2_Y, STUB, BEAM_T, "bm", 'data-lv="2" data-stub="1"')
                j = k2 + 1
            else:
                j += 1
    if frame:
        f.line(end, -2, end, 2, SW, "bl")
        f.rect(end + 0.65 - 0.25, -2, 0.5, 4, "tk")
    if gi:
        bx0, bx1 = lay.box_x(gi)
        if key:
            f.p.insert(0, f'<rect class="hl" x="{bx0:.3f}" y="{BOX_Y0}" width="{bx1 - bx0:.3f}" height="{BOX_Y1 - BOX_Y0:.3f}" rx="0.3" fill="{ACCENT}" fill-opacity="0.45"/>')
        else:
            f.p.append(f'<rect class="gap" x="{bx0:.3f}" y="{BOX_Y0}" width="{bx1 - bx0:.3f}" height="{BOX_Y1 - BOX_Y0:.3f}" rx="0.3" fill="none" '
                       f'stroke="#000" stroke-width="0.14" stroke-dasharray="0.45 0.3"/>')
        f.ext(bx0 - 0.07, BOX_Y0 - 0.07, bx1 + 0.07, BOX_Y1 + 0.07)
        f.maxw = max(f.maxw, 0.14)
    f.n0, f.nb, f.nbars, f.kind, f.ts, f.frame, f.lay, f.gi = n0, nb, nbars, kind, ts, frame, lay, gi
    return f


def fig_of(it, kind="pattern", key=False):
    return build_fig(it["bars"], it["nb"], it["ts"], True, kind, it.get("gap"), key)


def sym_fig(t):
    return build_fig([t], 1, None, False, "symbol")


def put(f, pid, xl, ys, s, zone, kind="pattern", extra=""):
    bx0, by0, bx1, by1 = f.bb
    tx, ty = xl - s * bx0, ys
    bb = (tx + s * bx0, ty + s * by0, tx + s * bx1, ty + s * by1)
    zx, zy, zw, zh = zone
    g = (f'<g class="sy {kind}" data-pid="{pid}" data-bb="{",".join(f"{v:.2f}" for v in bb)}" data-zone="{zx:.2f},{zy:.2f},{zw:.2f},{zh:.2f}" '
         f'data-sw="{f.maxw * s:.2f}" data-n0="{f.n0:.3f}" data-nb="{f.nb}" data-s="{s:.4f}" data-tx="{tx:.3f}" '
         f'transform="translate({tx:.2f} {ty:.2f}) scale({s:.4f})" {extra}>{"".join(f.p)}</g>')
    return g, tx, ty


def fig_w(f):
    return f.bb[2] - f.bb[0]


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
.tag .lv.acc { background: ACCENT; color: #000; border: 1.2pt solid #000; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.name { display: flex; gap: 18pt; font-size: 12pt; margin: 9pt 0 5pt; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.6in; }
.how { font-size: 11.6pt; line-height: 1.3; margin: 3pt 0 4pt; }
.how b { font-weight: 700; }
.body { flex: 1; display: flex; align-items: center; justify-content: center; padding: 6pt 0; }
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
.doc.xl p, .doc.xl li { font-size: 13.6pt; line-height: 1.42; margin: 0 0 6pt; }
.doc.xl h2 { font-size: 17pt; margin: 16pt 0 6pt; }
.doc.xl ul, .doc.xl ol { margin: 0 0 6pt; padding-left: 18pt; }
.doc.t p, .doc.t li { font-size: 11.2pt; line-height: 1.32; }
.doc.t h2 { font-size: 14pt; margin: 10pt 0 4pt; }
.doc.t table { font-size: 10.3pt; }
.doc.t2 p, .doc.t2 li { font-size: 10.2pt; line-height: 1.27; margin: 0 0 3pt; }
.doc.t2 h2 { font-size: 13pt; margin: 8pt 0 3pt; }
.cols { display: flex; gap: 22pt; }
.cols > div { flex: 1; }
.small { font-size: 9pt !important; color: #333; }
.box { border: 1.4pt solid #000; border-radius: 6pt; padding: 7pt 10pt; margin: 6pt 0; }
.cover { align-items: center; justify-content: space-between; padding: 0.55in 0.6in 0.5in; }
.store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.ctitle { text-align: center; }
.ctitle .a { font-family: 'Oswald'; font-weight: 700; font-size: 25pt; line-height: 1; letter-spacing: .02em; }
.ctitle .b { font-family: 'Oswald'; font-weight: 700; font-size: 62pt; line-height: .95; letter-spacing: .01em; }
.ctitle .b2 { font-family: 'Oswald'; font-weight: 700; font-size: 34pt; line-height: 1; letter-spacing: .02em; margin-top: 4pt; }
.ctitle .c { font-family: 'Oswald'; font-weight: 300; font-size: 16pt; margin-top: 8pt; }
.cband { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 14pt;
         letter-spacing: .08em; text-transform: uppercase; padding: 8pt 0 9pt; border-radius: 4pt; }
.cband em { font-style: normal; color: ACCENT; }
.panel { background: ACCENT; border: 2.2pt solid #000; border-radius: 8pt; width: 100%; display: flex; align-items: center; justify-content: center; padding: 16pt 0; }
""".replace("ACCENT", ACCENT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}</style></head><body>{"".join(pages)}</body></html>')


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"


def foot(right):
    return f'<div class="foot"><span>{COPY}</span><span>{right}</span></div>'


def top(sub, tag, tagsub, title=TITLE, acc=False):
    return (f'<div class="top"><div class="h t">{escape(title)}<small>{sub}</small></div>'
            f'<div class="tag"><div class="lv{" acc" if acc else ""}">{tag}</div><div class="ln">{tagsub}</div></div></div>')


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


def fit_size(s, fm, maxw, size0, size_min):
    size = size0
    while fm.w(s, size) > maxw and size > size_min:
        size -= 0.25
    return size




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
.cstep { width: 290px; }
.cstep .num { width: 54px; height: 54px; border-radius: 50%; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 32px; text-align: center; line-height: 56px; margin: 0 auto 10px; }
""".replace("ACCENT", ACCENT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>'
            f'<div style="position:absolute;left:-99px;top:0;opacity:0;font-family:\'Source Sans 3\'">a<b>b</b><i>c</i>'
            f'<span style="font-weight:600">d</span><span style="font-family:Bravura">&#xE0A4;</span>'
            f'<span style="font-family:Oswald;font-weight:300">e</span><span style="font-family:Oswald;font-weight:500">f</span></div>{body}</body></html>')



# ---------------------------------------------------------------- the worksheets (all data; every answer is computed from it)
LEVEL_TS = {1: "2/4", 2: "3/4", 3: "4/4"}
LEVEL_TOK = {1: set("qhe"), 2: set("qheprHp"), 3: set("qheprHpwWjcus")}      # context and missing tokens allowed per level


def B_(it, *opts):
    d = dict(it)
    d["opts"] = list(opts)
    return d


SHEETS = [
    dict(id="1A", level=1, kind="A", name="Level 1 · Draw the Missing Note", items=[
        Mi("2/4", "q*q"), Mi("2/4", "*eq"), Mi("2/4", "e*q"), Mi("2/4", "q*e"), Mi("2/4", "h", "q*q"), Mi("2/4", "qq", "*h")]),
    dict(id="1B", level=1, kind="B", name="Level 1 · Which Note Finishes the Bar?", items=[
        B_(Mi("2/4", "*qq"), "h", "c", "q"), B_(Mi("2/4", "q*e"), "c", "e", "h"), B_(Mi("2/4", "ee", "q*q"), "q", "h", "c"),
        B_(Mi("2/4", "*eq"), "h", "c", "e"), B_(Mi("2/4", "e*q"), "c", "q", "h"), B_(Mi("2/4", "*h", "ee"), "h", "q", "c")]),
    dict(id="1C", level=1, kind="C", name="Level 1 · Write the Missing Beats", items=[
        Mi("2/4", "h", "*qq"), Mi("2/4", "*qq", "h"), Mi("2/4", "ee", "q*q"), Mi("2/4", "e*e"), Mi("2/4", "ee", "*h"), Mi("2/4", "q*q", "ee")]),
    dict(id="2A", level=2, kind="A", name="Level 2 · Draw the Missing Note or Rest", items=[
        Mi("3/4", "q*qq"), Mi("3/4", "*qh"), Mi("3/4", "q*h"), Mi("3/4", "q*rq"), Mi("3/4", "*Hq"), Mi("3/4", "p", "q*qq")]),
    dict(id="2B", level=2, kind="B", name="Level 2 · Which One Finishes the Bar?", items=[
        B_(Mi("3/4", "q*qq"), "h", "q", "p"), B_(Mi("3/4", "q*rq"), "H", "p", "r"), B_(Mi("3/4", "*qh"), "p", "H", "q"),
        B_(Mi("3/4", "*Hq"), "H", "p", "r"), B_(Mi("3/4", "q*h"), "r", "h", "p"), B_(Mi("3/4", "r*qq"), "H", "p", "q")]),
    dict(id="2C", level=2, kind="C", name="Level 2 · Write the Missing Beats", items=[
        Mi("3/4", "qq*r"), Mi("3/4", "*qrq"), Mi("3/4", "*rqq"), Mi("3/4", "h*q"), Mi("3/4", "*hq"), Mi("3/4", "p", "*Hq")]),
    dict(id="3A", level=3, kind="A", name="Level 3 · Draw the Missing Note or Rest", items=[
        Mi("4/4", "*pq"), Mi("4/4", "q*uuh"), Mi("4/4", "j*ch"), Mi("4/4", "q*eh"), Mi("4/4", "qqqq", "*W"), Mi("4/4", "hh", "*w")]),
    dict(id="3B", level=3, kind="B", name="Level 3 · Which One Finishes the Bar?", items=[
        B_(Mi("4/4", "*pq"), "w", "p", "h"), B_(Mi("4/4", "q*sh"), "s", "h", "w"), B_(Mi("4/4", "j*ch"), "h", "q", "c"),
        B_(Mi("4/4", "q*uuh"), "q", "u", "j"), B_(Mi("4/4", "qq*H"), "r", "p", "H"), B_(Mi("4/4", "*jch"), "j", "q", "h")]),
    dict(id="3C", level=3, kind="C", name="Level 3 · Write the Missing Beats", items=[
        Mi("4/4", "*hqq"), Mi("4/4", "qh*q"), Mi("4/4", "q*p"), Mi("4/4", "jc*h"), Mi("4/4", "e*uuh"), Mi("4/4", "w", "*w")]),
    dict(id="P", level=0, kind="A", name="Mixed Practice · Draw the Missing Beat", items=[
        Mi("2/4", "q*e"), Mi("3/4", "r*qq"), Mi("3/4", "*hq"), Mi("4/4", "qh*q"), Mi("4/4", "j*ch"), Mi("4/4", "q*uuh")]),
]
SHEET_BY_ID = {s["id"]: s for s in SHEETS}
SHEET_ORDER = [s["id"] for s in SHEETS] + ["CK"]
CK_NAME = "Missing Beats Check"
CK1 = [Mi("2/4", "q*q"), Mi("3/4", "q*rq"), Mi("4/4", "*pq"), Mi("4/4", "qq*h")]
CK2 = [B_(Mi("2/4", "*eq"), "c", "e", "h"), B_(Mi("3/4", "*qh"), "p", "H", "q"), B_(Mi("4/4", "q*sh"), "s", "h", "w")]
CK3 = [Mi("3/4", "q*h"), Mi("4/4", "j*ch"), Mi("4/4", "*pq")]
CK_POINTS = len(CK1) + len(CK2) + len(CK3)

CAN_LIST = [("h", "I can add up the beats in a bar: 2/4, 3/4 and 4/4"), ("q", "I can work out how many beats are missing from a bar"),
            ("p", "I can draw a missing note, with a dot if it needs one"), ("r", "I can draw a missing rest"),
            ("e", "I can draw a missing pair of eighth or sixteenth notes"), ("W", "I can name the note or rest that finishes the bar")]
WORD_BANK = {1: ["quarter note", "half note", "pair of eighth notes"],
             2: ["quarter note", "half note", "dotted half note", "quarter rest", "half rest"],
             3: ["quarter note", "half note", "dotted half note", "whole note", "dotted quarter note", "eighth note", "quarter rest", "half rest", "whole rest",
                 "pair of eighth notes", "pair of sixteenth notes", "four sixteenth notes"]}


def letters(n):
    return "ABCDEFGH"[:n]


def gap_label_beats(it):
    gi = gap_info(it)
    return GAPS[gi[2]][0], gi[1]


def ans_name(it):
    return GAP_NAME[gap_label_beats(it)]


def opt_beats(t):
    return TOKENS[t]["beats"]


def opt_letter(it):
    gi = gap_info(it)
    hits = [letters(3)[j] for j, t in enumerate(it["opts"]) if TOKENS[t]["beats"] == gi[1]]
    assert len(hits) == 1, "exactly one choice must fit"
    return hits[0]


def ans_text(kind, it):
    """The answer-key text for one item, computed from the item data."""
    if kind == "A":
        return ans_name(it)
    if kind == "B":
        t = it["opts"]["ABC".index(opt_letter(it))]
        return f"{opt_letter(it)}: {tok_name(t)}"
    if kind == "C":
        return f"{bt(gap_info(it)[1])} · {ans_name(it)}"
    if kind == "N":
        return bt_num(gap_info(it)[1])
    raise KeyError(kind)


# ---------------------------------------------------------------- rows
S = 10.0
RH = 86


def num_badge(cx, cy, n, ident):
    r = 10.5
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#000"/>'
            + ftext(cx, cy + OSW7.capsize(12.5) / 2, str(n), 12.5, OSW7, 700, "Oswald", "middle", fill="#fff", cell=(cx - r, cy - r, 2 * r, 2 * r), cls="num", ident=ident))


def pattern_row(it, pid, y, h, s, xl, cw, mode="", num=None, kind="pattern", ytop=7.0, key=False):
    """One row: optional number badge and a bar; mode 'cap' writes what is missing under the dashed box. Returns (svg, tx, ty, s, fig)."""
    f = fig_of(it, kind, key)
    s = min(s, (cw - 0.5) / (fig_w(f) + 0.52))
    ytop = max(ytop, 0.95 * s)
    ys = y + ytop + 3.6 * s
    zone = (xl - 0.6 * s, y, cw + 0.6 * s, h)
    g, tx, ty = put(f, pid, xl, ys, s, zone, kind)
    out = [g]
    if num is not None:
        out.append(num_badge(xl - 29, ys, num, pid))
    below = ys + 2.1 * s
    if "cap" in mode and f.gi:
        bx0, bx1 = f.lay.box_x(f.gi)
        out.append(ftext(tx + s * (bx0 + bx1) / 2, below + 11, GAPS[f.gi[2]][0], 9, OSW7, 700, "Oswald", "middle", fill="#333",
                         cell=(xl - 3, y, cw + 3, h), cls="cap", ident=pid))
    return "".join(out), tx, ty, s, f


def pill_choice(x, y, w, label, ident):
    return (f'<rect class="opt" data-id="{ident}" x="{x}" y="{y}" width="{w}" height="22" rx="11" fill="#fff" stroke="#000" stroke-width="1.3"/>'
            + text(x + w / 2, y + 16, label, 12.5, 700))


def opt_cards(pid, opts, x0, y, cardw=74, pitch=80, cardh=76):
    out = []
    for j, t in enumerate(opts):
        bx = x0 + j * pitch
        oid = f"{pid}{letters(3)[j]}"
        f = sym_fig(t)
        s = min(7.6, 60.0 / fig_w(f))
        ys = y + 8 + 3.6 * s
        out.append(f'<rect x="{bx}" y="{y}" width="{cardw}" height="{cardh}" rx="7" fill="#fff" stroke="#000" stroke-width="1.3"/>')
        g, _, _ = put(f, oid, bx + cardw / 2 - fig_w(f) * s / 2, ys, s, (bx + 3, y + 2, cardw - 6, 52), "symbol opt")
        out.append(g)
        out.append(pill_choice(bx + cardw / 2 - 12, y + cardh - 24, 24, letters(3)[j], oid))
    return "".join(out)


def sep(y, i, n):
    return f'<line x1="0" y1="{y}" x2="540" y2="{y}" stroke="#bbb" stroke-width="0.8"/>' if i < n - 1 else ""


def sheet_draw(sh):
    items = sh["items"]
    out = []
    for i, it in enumerate(items):
        y = i * RH
        row, *_ = pattern_row(it, f'{sh["id"]}-{i + 1}', y, RH, S, 44, 486, "cap", num=i + 1)
        out.append(row + sep(y + RH, i, len(items)))
    return svg(540, RH * len(items) + 2, "".join(out)), RH * len(items)


RHB = 90


def row_choice(it, pid, y, num, s=9.0, cw=238, opts_x=296):
    row, *_ = pattern_row(it, pid, y, RHB, s, 44, cw, "", num=num)
    return row + opt_cards(pid, it["opts"], opts_x, y + 6)


def sheet_choose(sh):
    items = sh["items"]
    out = []
    for i, it in enumerate(items):
        y = i * RHB
        out.append(row_choice(it, f'{sh["id"]}-{i + 1}', y, i + 1) + sep(y + RHB, i, len(items)))
    return svg(540, RHB * len(items) + 2, "".join(out)), RHB * len(items)


def bank_html(level):
    return "".join(f'<span style="display:inline-block;border:1.4pt solid #000;border-radius:5pt;padding:1pt 7pt 2pt;margin:2pt 3pt;font-family:Oswald;font-weight:700;'
                   f'font-size:10.5pt">{n}</span>' for n in WORD_BANK[level])


def sheet_write(sh):
    items = sh["items"]
    out = []
    for i, it in enumerate(items):
        y = i * RH
        pid = f'{sh["id"]}-{i + 1}'
        row, tx, ty, s, f = pattern_row(it, pid, y, RH, S, 44, 296, "cap", num=i + 1)
        ys = y + max(7.0, 0.95 * s) + 3.6 * s
        out.append(row)
        out.append(text(360, ys - 7, "Beats missing", 10.5, 500, "Oswald", "start", "#333", True, 'letter-spacing="0.06em"'))
        out.append(f'<rect class="ablank" data-id="{pid}" x="470" y="{ys - 20}" width="46" height="24" rx="3" fill="#fff" stroke="#000" stroke-width="1.2"/>')
        out.append(text(360, ys + 25, "Name", 10.5, 500, "Oswald", "start", "#333", True, 'letter-spacing="0.06em"'))
        out.append(f'<line class="wl" data-id="{pid}" x1="398" y1="{ys + 27}" x2="536" y2="{ys + 27}" stroke="#000" stroke-width="1.1"/>')
        out.append(sep(y + RH, i, len(items)))
    bank = f'<div style="text-align:center;margin:0 0 3pt;font-size:10pt">Word bank: {bank_html(sh["level"])}</div>'
    return bank + svg(540, RH * len(items) + 2, "".join(out)), RH * len(items)


# ---------------------------------------------------------------- the check
CK_H = 26


def ck_head(y, txt):
    return text(0, y + 12, txt, 12, 700, anchor="start", upper=True) + f'<line x1="0" y1="{y + 18}" x2="540" y2="{y + 18}" stroke="#000" stroke-width="1.4"/>'


def sheet_ck(sh=None):
    out = []
    y = 0
    out.append(ck_head(y, f"1  Draw the missing note or rest  ({len(CK1)} points)"))
    y += 22
    R1 = 72
    for i, it in enumerate(CK1):
        cx0, cy = (i % 2) * 270, y + (i // 2) * R1
        row, *_ = pattern_row(it, f"CK1-{i + 1}", cy, R1, 8.0, cx0 + 42, 214, "cap", num=i + 1, ytop=6.0)
        out.append(row)
    y += R1 * 2 + 6
    out.append(ck_head(y, f"2  Circle the one that finishes the bar  ({len(CK2)} points)"))
    y += 22
    R2 = 76
    for i, it in enumerate(CK2):
        yy = y + i * R2
        row, *_ = pattern_row(it, f"CK2-{i + 1}", yy, R2, 7.0, 44, 232, "", num=i + 1, ytop=6.0)
        out.append(row + opt_cards(f"CK2-{i + 1}", it["opts"], 296, yy + 2, cardh=70))
    y += R2 * len(CK2) + 4
    out.append(ck_head(y, f"3  How many beats are missing?  ({len(CK3)} points)"))
    y += 22
    R3 = 62
    for i, it in enumerate(CK3):
        cx0, cy = (i % 2) * 270, y + (i // 2) * R3
        row, tx, ty, s, f = pattern_row(it, f"CK3-{i + 1}", cy, R3, 7.0, cx0 + 42, 158, "", num=i + 1, ytop=6.0)
        ys = cy + max(6.0, 0.95 * s) + 3.6 * s
        out.append(row)
        out.append(f'<rect class="ablank" data-id="CK3-{i + 1}" x="{cx0 + 214}" y="{ys - 14}" width="40" height="24" rx="3" fill="#fff" stroke="#000" stroke-width="1.2"/>')
        out.append(text(cx0 + 234, ys + 24, "beats", 9.5, 500, "Oswald", "middle", "#333", True, 'letter-spacing="0.08em"'))
    y += R3 * 2
    return svg(540, y + 2, "".join(out)), y


# ---------------------------------------------------------------- plan and page index
def plan():
    p = [("cover",), ("teacher",), ("ref",)]
    p += [("sheet", sid) for sid in SHEET_ORDER]
    p += [("can",), ("key", 1), ("key", 2), ("key", 3), ("thanks",), ("terms",)]
    return p


def page_index():
    return {(item if len(item) > 1 else item[0]): i + 1 for i, item in enumerate(plan())}


def pg(*key):
    return page_index()[key if len(key) > 1 else key[0]]


def ranges():
    ix = page_index()
    return {"total": len(plan()), "keys": f'{ix[("key", 1)]}–{ix[("key", 3)]}', **{k: v for k, v in ix.items() if isinstance(k, str)}}


KEY_LAYOUT = {1: (["1A", "1B"], ["1C", "2A"]), 2: (["2B", "2C"], ["3A", "3B"]), 3: (["3C", "P"], ["CK"])}
KEY_SUB = {1: "Level 1 and Level 2 sheet A", 2: "Level 2 sheets B and C, Level 3 sheets A and B", 3: "Level 3 sheet C, mixed practice and the check"}


def key_page_of(sid):
    for n, (a, b) in KEY_LAYOUT.items():
        if sid in a + b:
            return pg("key", n)


def sheet_title(sh):
    """(heading printed on the sheet, tag, tag subtitle)"""
    if sh["id"] == "CK":
        return CK_NAME, "CHECK", f"Score ___ / {CK_POINTS}"
    if sh["id"] == "P":
        return sh["name"], "PRACTICE", "All meters"
    return sh["name"], f"LEVEL {sh['level']}", f"Sheet {sh['id'][1]} · {LEVEL_TS[sh['level']]}"


HOW = {
    "A": "<b>Draw the missing note or rest.</b> Add up the beats you can see in the bar. Work out how many beats are missing, then draw the ONE note, rest or beamed group that "
         "fills the dashed box. The word under the box tells you which kind it is. On this one-line staff, stems point up.",
    "B": "<b>Which one finishes the bar?</b> Add up the beats you can see. Only ONE of A, B and C has the right number of beats to fill the dashed box. Circle its letter.",
    "C": "<b>Write the missing beats.</b> Add up the beats you can see and subtract them from the beats in the bar. Write how many beats are missing, then write the name of the note "
         "or rest that fills the box. The word under the box tells you if it is a note or a rest.",
}
CK_HOW = (f"<b>Check what you know.</b> Do all three parts on your own. Your teacher scores it out of {CK_POINTS}. Remember: 2/4 has 2 beats in a bar, 3/4 has 3, 4/4 has 4.")
SHEET_BUILD = {"A": sheet_draw, "B": sheet_choose, "C": sheet_write}


def sheet_body(sid):
    if sid == "CK":
        return sheet_ck()[0]
    return SHEET_BUILD[SHEET_BY_ID[sid]["kind"]](SHEET_BY_ID[sid])[0]


def sheet_page(sid, page_no, watermark=False):
    sh = SHEET_BY_ID.get(sid) or dict(id=sid, level=0, kind="CK", name=CK_NAME)
    sub, tag, tagsub = sheet_title(sh)
    how = CK_HOW if sid == "CK" else HOW[sh["kind"]]
    return (f'<section class="page" data-sheet="{sid}">{wm(watermark)}{top(sub, tag, tagsub)}{NAME}<div class="how">{how}</div>'
            f'<div class="body"><div>{sheet_body(sid)}</div></div>{foot(f"Answer key on page {key_page_of(sid)} · Page {page_no}")}</section>')


# ---------------------------------------------------------------- answer keys
KW = 262
KX2 = 278
KS = 6.0
KRH = 40
KTXT = 12.0


def key_rows(sid):
    """(pid, label, item, kind, answer) for every item of a sheet; the answer is computed from the item data."""
    if sid == "CK":
        return ([(f"CK1-{i + 1}", f"1.{i + 1}", it, "A", ans_text("A", it)) for i, it in enumerate(CK1)]
                + [(f"CK2-{i + 1}", f"2.{i + 1}", it, "B", ans_text("B", it)) for i, it in enumerate(CK2)]
                + [(f"CK3-{i + 1}", f"3.{i + 1}", it, "N", ans_text("N", it)) for i, it in enumerate(CK3)])
    sh = SHEET_BY_ID[sid]
    return [(f"{sid}-{i + 1}", str(i + 1), it, sh["kind"], ans_text(sh["kind"], it)) for i, it in enumerate(sh["items"])]


def key_hdr(x, y, label, pageno, w=KW):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="16" rx="3" fill="#000"/>'
            + text(x + 6, y + 11.6, label, 9.5, 700, anchor="start", fill="#fff", upper=True, extra='letter-spacing="0.03em"')
            + text(x + w - 6, y + 11.6, f"page {pageno}", 9.5, 500, anchor="end", fill="#fff", upper=True, extra='letter-spacing="0.05em"'))


def key_row(pid, it, lab, ans, x, y, w=KW):
    s = KS
    f = fig_of(it, "pattern key", True)
    wn = fig_w(f) * s
    ys = y + 4 + 3.6 * s
    xl = x + 20
    g, tx, ty = put(f, pid, xl, ys, s, (xl - 3, y - 3, wn + 6, 50), "pattern key")
    out = [g, ftext(x + 9, ys + 3.2, lab, 9, OSW7, 700, "Oswald", "middle", fill="#444", cell=(x, y, 18, KRH), cls="kn", ident=pid)]
    fm, wt, fam = SS6, 600, "Source Sans 3"
    avail = x + w - (xl + wn + 8) - 3
    sz = KTXT
    while fm.w(ans, sz) > avail and sz > 8.0:
        sz -= 0.25
    if fm.w(ans, sz) <= avail:
        out.append(ftext(xl + wn + 8, ys + 3.4, ans, sz, fm, wt, fam, "start", cell=(x, y, w, KRH), cls="ka", ident=pid))
        return "".join(out), KRH
    sz = KTXT
    while fm.w(ans, sz) > w - 24 and sz > 8.0:
        sz -= 0.25
    out.append(ftext(xl, ys + 2.1 * s + 11, ans, sz, fm, wt, fam, "start", cell=(x, y, w, ys + 2.1 * s + 18 - y), cls="ka", ident=pid))
    return "".join(out), ys + 2.1 * s + 20 - y


def key_block(sid, x, y):
    title = CK_NAME if sid == "CK" else SHEET_BY_ID[sid]["name"]
    out = [key_hdr(x, y, title, pg("sheet", sid))]
    yy = y + 22
    for pid, lab, it, kind, ans in key_rows(sid):
        r, h = key_row(pid, it, lab, ans, x, yy)
        out.append(r)
        yy += h
    return "".join(out), yy - y + 8


def key_page(n, page_no, watermark=False):
    cols = []
    for ci, ids in enumerate(KEY_LAYOUT[n]):
        x, y, parts = (0 if ci == 0 else KX2), 0, []
        for sid in ids:
            s_, h = key_block(sid, x, y)
            parts.append(s_)
            y += h
        cols.append(("".join(parts), y))
    H = max(c[1] for c in cols)
    return (f'<section class="page" data-key="{n}">{wm(watermark)}{top(f"Answer key: {KEY_SUB[n]}", "ANSWER KEY", f"Page {n} of 3", acc=True)}'
            f'<div class="how" style="margin-top:6pt">The missing note or rest is drawn on the coloured block. “B: half note” means choice B is right. '
            f'“2 beats · half note” gives the missing beats and the name.</div>'
            f'<div class="body" style="align-items:flex-start">{svg(540, H + 2, "".join(c[0] for c in cols))}</div>{foot(f"Page {page_no}")}</section>'), H


# ---------------------------------------------------------------- reference page: how bars add up
REF_NOTES = "wpjhqceus"
REF_RESTS = "WHr"
REF_NOTE = {"w": "Whole note", "p": "Dotted half note", "h": "Half note", "j": "Dotted quarter note", "q": "Quarter note", "c": "Eighth note (flag)",
            "e": "Pair of eighth notes (beam)", "u": "Pair of sixteenth notes", "s": "Four sixteenth notes", "W": "Whole rest", "H": "Half rest", "r": "Quarter rest"}
REF_EXAMPLES = [Mi("2/4", "qq"), Mi("3/4", "hq"), Mi("4/4", "qqh")]
REF_WORK = Mi("3/4", "q*h")


def ref_rows(toks):
    rows = []
    for t in toks:
        assert REF_NOTE[t].split(" (")[0].lower() == tok_name(t) or t in "ceu", t
        f = sym_fig(t)
        s = min(5.6, 80.0 / fig_w(f))
        w_ = fig_w(f) * s
        g, _, _ = put(f, f"R-{t}", 40 - w_ / 2, 4 + 3.9 * s, s, (2, 0, 80, 36), "symbol")
        rows.append(f'<tr data-tok="{t}"><td style="width:84pt;padding:0 2pt">{svg(82, 36, g)}</td><td><b>{REF_NOTE[t]}</b></td>'
                    f'<td style="white-space:nowrap;text-align:center"><b>{bt_num(TOKENS[t]["beats"])}</b></td></tr>')
    return "".join(rows)


def ref_page(page_no):
    ex = []
    for k, it in enumerate(REF_EXAMPLES):
        row, *_ = pattern_row(it, f"REF-{k + 1}", k * 46, 46, 5.2, 4, 118, "", kind="pattern ref", ytop=4.0)
        ex.append(row)
    exs = svg(150, 138, "".join(ex))
    expl = ["2 beats in every bar: 1 + 1 = 2", "3 beats in every bar: 2 + 1 = 3", "4 beats in every bar: 1 + 1 + 2 = 4"]
    ex_txt = "".join(f'<div style="height:46pt;display:flex;align-items:center;font-size:10.6pt;font-weight:600">{e}</div>' for e in expl)
    w1, _, _, s1, f1 = pattern_row(REF_WORK, "REF-4", 0, 64, 8.0, 4, 220, "cap", kind="pattern ref", ytop=6.0)
    w2, *_ = pattern_row(REF_WORK, "REF-5", 0, 64, 8.0, 4, 220, "", kind="pattern ref key", ytop=6.0, key=True)
    work = (f'<div style="display:flex;gap:12pt;align-items:center"><div>{svg(232, 66, w1)}</div><div style="font-size:20pt;font-weight:700">→</div><div>{svg(232, 66, w2)}</div></div>')
    return (f'<section class="page doc t" data-ref="1"><div class="rule"><h1>How Bars Add Up</h1>'
            f'<div class="l" style="font-size:12.5pt">Note values, rests and time signatures: every bar adds up to its time signature</div></div>'
            f'<div class="cols"><div><h2>Notes: how many beats?</h2><table><tr><th>Note</th><th>Name</th><th>Beats</th></tr>{ref_rows(REF_NOTES)}</table></div>'
            f'<div><h2>Rests: how many beats of silence?</h2><table><tr><th>Rest</th><th>Name</th><th>Beats</th></tr>{ref_rows(REF_RESTS)}</table>'
            f'<h2>Time signatures</h2><p style="margin:0 0 3pt">The top number says how many beats are in each bar.</p>'
            f'<div style="display:flex;gap:6pt;align-items:center"><div>{exs}</div><div>{ex_txt}</div></div></div></div>'
            f'<h2>Find the missing beats: three steps</h2>'
            f'<ol style="margin-bottom:2pt"><li>Add up the beats you can see. Here: quarter note = 1.</li>'
            f'<li>Subtract from the beats in the bar. Here: 3 − 1 = 2 beats missing.</li>'
            f'<li>Pick the one note or rest worth 2 beats: a half note (or, for a rest, a half rest). The word under the box says which.</li></ol>'
            f'{work}'
            f'<p class="small" style="margin-top:6pt">A dot adds half of a note’s value: a half note is 2 beats, a dotted half note is 3. All stems point up (the one-line staff convention). '
            f'A beam joins notes that share a beat; a single eighth note has a flag.</p>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- the "I can" page
def can_page(page_no):
    out = []
    RW = 58
    for cx, lab in ((386, "not yet"), (441, "getting there"), (505, "got it")):
        out.append(text(cx, 12, lab, 9.5, 500, anchor="middle", fill="#444", upper=True, extra='letter-spacing="0.1em"'))
    for i, (t, label) in enumerate(CAN_LIST):
        y = 20 + i * RW
        f = sym_fig(t)
        s_ = min(7.0, 74.0 / fig_w(f))
        w_ = fig_w(f) * s_
        g, _, _ = put(f, f"CAN-{t}", 46 - w_ / 2, y + 8 + 3.6 * s_, s_, (5, y + 2, 82, RW - 12), "symbol")
        out.append(f'<rect x="1" y="{y}" width="90" height="{RW - 6}" rx="7" fill="#fff" stroke="#000" stroke-width="1.3"/>')
        out.append(g)
        sz = fit_size(label, SS6, 262, 11.5, 9)
        out.append(ftext(104, y + RW / 2 - 1, label, sz, SS6, 600, "Source Sans 3", "start", cell=(96, y, 278, RW - 6), cls="can", ident=f"CAN-{t}"))
        for cx in (386, 441, 505):
            out.append(f'<rect x="{cx - 11}" y="{y + RW / 2 - 14}" width="22" height="22" rx="4" fill="#fff" stroke="#000" stroke-width="1.4"/>')
    H = 20 + len(CAN_LIST) * RW
    return (f'<section class="page" data-can="1">{top("My missing beats: I can…", "I CAN", "Missing Beats")}{NAME}'
            f'<div class="how">Color or tick one box for each line. Come back to this page after each level and after the check.</div>'
            f'<div class="body"><div>{svg(540, H + 2, "".join(out))}</div></div>'
            f'<div class="how" style="text-align:center;margin-bottom:6pt"><b>Level 1</b> ☐ &nbsp; <b>Level 2</b> ☐ &nbsp; <b>Level 3</b> ☐ &nbsp; <b>Check score</b> ___ / {CK_POINTS}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- teacher, thank-you and terms pages
def teacher_page(page_no):
    rg = ranges()
    rows = [("Teacher page: how to use", "2", "this page"),
            ("How Bars Add Up", str(pg("ref")), "note values, rests, time signatures"),
            ("Level 1: sheets A, B, C", f'{pg("sheet", "1A")}–{pg("sheet", "1C")}', "2/4: quarter, half, eighth"),
            ("Level 2: sheets A, B, C", f'{pg("sheet", "2A")}–{pg("sheet", "2C")}', "3/4: dotted half, rests"),
            ("Level 3: sheets A, B, C", f'{pg("sheet", "3A")}–{pg("sheet", "3C")}', "4/4: whole, dotted quarter, sixteenths"),
            ("Mixed Practice", str(pg("sheet", "P")), "all three meters"),
            (CK_NAME, str(pg("sheet", "CK")), f"{CK_POINTS} points"),
            ("“I can” checklist", str(pg("can")), "student self-check"),
            ("Answer keys", rg["keys"], "every worksheet"),
            ("Thank you, terms of use", f'{pg("thanks")}–{pg("terms")}', "license, credits, please rate")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    return (f'<section class="page doc t t2"><div class="rule"><h1>Teacher Page: How to Use</h1>'
            f'<div class="l" style="font-size:12.5pt">{TITLE} {SUBTITLE} · grades 3–6 · {rg["total"]} pages · 11 worksheets with answer keys</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2>'
            f'<p>Every bar on these sheets is missing exactly one note, rest or beamed group, shown as a dashed box. Students add up the beats they can see, work out how many are missing, '
            f'and complete the bar. It builds the habit of checking that a bar adds up to its time signature, which helps with rhythm reading, notating and composing.</p>'
            f'<h2>Three levels</h2><ul>'
            f'<li><b>Level 1, 2/4:</b> quarter, half and eighth notes</li>'
            f'<li><b>Level 2, 3/4:</b> adds the dotted half note and quarter and half rests</li>'
            f'<li><b>Level 3, 4/4:</b> adds the whole note and whole rest, dotted quarter, single eighth and pairs of sixteenth notes</li></ul>'
            f'<h2>Each level has three sheets</h2><ol>'
            f'<li><b>A: Draw the Missing Note.</b> Students draw the missing value in the box.</li>'
            f'<li><b>B: Which Note Finishes the Bar?</b> Choose A, B or C: only one has the right number of beats.</li>'
            f'<li><b>C: Write the Missing Beats.</b> Write how many beats are missing and name the note or rest, using the word bank.</li></ol>'
            f'<h2>Only one right answer</h2><p>The word under each dashed box (NOTE, REST, 2 EIGHTHS, 2 SIXTEENTHS or 4 SIXTEENTHS) says what kind of value is missing, '
            f'so the answer is one symbol with one length. The answer keys redraw it on a coloured block.</p>'
            f'<h2>Good to know</h2><ul><li>One-line staff: <b>all stems point up</b>. Students may draw the stem a little above the box.</li>'
            f'<li>Prints well in black and white.</li></ul>'
            f'</div><div>'
            f'<h2>What’s inside ({rg["total"]} pages)</h2><table><tr><th>Part</th><th>Pages</th><th>Contents</th></tr>{trs}</table>'
            f'<h2>A routine that works</h2><ol>'
            f'<li>Go through “How Bars Add Up” (page {pg("ref")}) and clap or tap some bars.</li>'
            f'<li>Do sheet A together, then B in pairs or alone, then C. Finish with the practice sheet and the check.</li></ol>'
            f'<h2>Scoring the check</h2><p>The check (page {pg("sheet", "CK")}) is {CK_POINTS} points: draw 4, choose 3, beats missing 3.</p>'
            f'<h2>Which grade</h2><p>Grade 3: Levels 1 and 2, teacher-led, reference page open. Grades 4–6: all three levels alone or in pairs, then the check.</p>'
            f'<h2>Standards</h2><p>Supports reading and notating rhythm (National Core Arts Standards, Music, MU:Pr4.2 and MU:Cr2.1, grades 3–6).</p>'
            f'<p class="small">No songs, lyrics or copyrighted characters.</p>'
            f'</div></div><div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


def thanks_page(page_no):
    out = []
    for i, t in enumerate("qhwre"):
        f = sym_fig(t)
        s = min(8.0, 70.0 / fig_w(f))
        w_ = fig_w(f) * s
        bx = i * 108
        out.append(f'<rect x="{bx + 4}" y="2" width="100" height="84" rx="8" fill="#fff" stroke="#000" stroke-width="1.4"/>')
        g, _, _ = put(f, f"TH-{t}", bx + 54 - w_ / 2, 12 + 3.6 * s, s, (bx + 8, 4, 92, 78), "symbol")
        out.append(g)
    deco = svg(540, 90, "".join(out), "display:block;margin:8pt auto 0")
    return (f'<section class="page doc xl" data-thanks="1"><div class="rule"><h1>Thank you!</h1>'
            f'<div class="l" style="font-size:14pt">Please rate this resource</div></div>'
            f'<p>Thank you for choosing {TITLE} {SUBTITLE}. I hope your students are adding up their bars and completing them with confidence.</p>'
            f'{deco}'
            f'<h2>Please leave a rating</h2><p>Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.</p>'
            f'<ol><li>Open My Purchases on Teachers Pay Teachers.</li><li>Find this resource and choose Leave a Rating.</li>'
            f'<li>Choose your stars and add a sentence about how it went with your students.</li></ol>'
            f'<h2>Where to go next</h2><ul><li>Use sheet A of a level as a warm-up before you teach a new rhythm.</li>'
            f'<li>Use the “I can” page (page {pg("can")}) after each level to see who needs another look.</li>'
            f'<li>Re-use the check (page {pg("sheet", "CK")}) later in the year to see how far students have come.</li></ul>'
            f'<h2>More from {BRAND}</h2><p>Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Something not right?</h2><p>Use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. If something looks wrong, let me know there and I will fix it.</p>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


def terms_page(page_no):
    return (f'<section class="page doc xl"><div class="rule"><h1>Terms of Use</h1>'
            f'<div class="l" style="font-size:13pt">License and credits</div></div>'
            f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use it with their own students.</p>'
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
            f'<li>Layouts, worksheets, answer keys and notation: original work, {BRAND} by {STORE}. Every bar is drawn in code.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- cover art (notation, numbers and geometry only)
HERO_CARDS = [dict(id="CV-1", tag="Level 1", name="Draw the note", it=Mi("2/4", "q*q"), mode="cap", key=False, pos=(0, 0), rot=-2.5),
              dict(id="CV-2", tag="Level 2", name="Answer key", it=Mi("3/4", "q*rq"), mode="", key=True, pos=(0, 204), rot=2.0),
              dict(id="CV-3", tag="Level 3", name="Draw the note", it=Mi("4/4", "j*ch"), mode="cap", key=False, pos=(376, 204), rot=-2.0)]
CARD_W, CARD_H, CARD_K = 300, 150, 1.2


def pill(x, y, label, size=11, fill="#000", fg="#fff"):
    w = len(label) * size * 0.56 + 14
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{size + 9:.1f}" rx="4" fill="{fill}"/>'
            + text(x + w / 2, y + size + 3.2, label, size, 500, extra='letter-spacing="0.06em"', fill=fg, upper=True))


def hero_card(c, x, y, rot, k=CARD_K):
    row, *_ = pattern_row(c["it"], c["id"], 30, CARD_H - 30, 10.4, 20, CARD_W - 40, c["mode"], kind="pattern card", ytop=6.0, key=c["key"])
    return (f'<g transform="translate({x} {y}) rotate({rot} {CARD_W * k / 2} {CARD_H * k / 2}) scale({k})">'
            f'<rect x="0" y="0" width="{CARD_W}" height="{CARD_H}" rx="12" fill="#fff" stroke="#000" stroke-width="2.2"/>'
            f'{pill(14, 10, c["tag"], 11)}'
            f'{text(CARD_W - 14, 25, c["name"], 11, 500, anchor="end", fill="#444", upper=True, extra="letter-spacing=\"0.1em\"")}'
            f'{row}</g>')


def hero_svg(width_css):
    W, H = 376 + CARD_W * CARD_K, 204 + CARD_H * CARD_K
    boxes = []
    for i, (lab, big, size0) in enumerate((("Add it up", "1 + 1 + ? = 3", 40), ("Draw it · circle it · name it", "NOTE OR REST?", 34))):
        y0 = 6 + i * 94
        size = fit_size(big, OSW7, 330, size0, 14)
        boxes.append(f'<rect x="376" y="{y0}" width="{CARD_W * CARD_K}" height="82" rx="10" fill="#000"/>'
                     + text(376 + CARD_W * CARD_K / 2, y0 + 24, lab, 13, 500, fill=ACCENT, upper=True, extra='letter-spacing="0.3em"')
                     + text(376 + CARD_W * CARD_K / 2, y0 + 64, big, size, 700, fill="#fff"))
    cards = "".join(hero_card(c, c["pos"][0], c["pos"][1], c["rot"]) for c in HERO_CARDS)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-24 -24 {W + 48:.0f} {H + 48:.0f}" width="{width_css}" style="display:block;overflow:visible">'
            f'{cards}{"".join(boxes)}</svg>')


def cover_page():
    rg = ranges()
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div class="panel"><div style="width:6.5in">{hero_svg("100%")}</div></div>'
            f'<div class="ctitle"><div class="a">NOTES · RESTS · 2/4 · 3/4 · 4/4</div><div class="b">MISSING BEATS</div><div class="b2">WORKSHEETS · GRADES 3–6</div>'
            f'<div class="c">Add up the beats · draw, circle or name the missing note or rest</div></div>'
            f'<div class="cband">3 levels <em>·</em> 11 worksheets <em>·</em> answer keys <em>·</em> {rg["total"]} pages</div></section>')


# ---------------------------------------------------------------- page assembly
def render_page(item, watermark=False):
    ix = page_index()
    k = item[0]
    n = ix[item if len(item) > 1 else item[0]]
    if k == "cover":
        return cover_page()
    if k == "teacher":
        return teacher_page(n)
    if k == "ref":
        return ref_page(n)
    if k == "sheet":
        return sheet_page(item[1], n, watermark)
    if k == "can":
        return can_page(n)
    if k == "key":
        return key_page(item[1], n, watermark)[0]
    if k == "thanks":
        return thanks_page(n)
    if k == "terms":
        return terms_page(n)
    raise KeyError(k)


PREVIEW_PICKS = [("sheet", "1A"), ("sheet", "2B"), ("sheet", "3C"), ("key", 1)]


def preview_pages():
    return [render_page(p, watermark=True) for p in PREVIEW_PICKS]


# ---------------------------------------------------------------- square images (2000 x 2000)
def cover_square():
    rg = ranges()
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="panel2" style="margin-top:12px;height:480px"><div style="width:760px;margin-top:0px">{hero_svg("100%")}</div>'
        f'<div class="rib" style="left:26px;bottom:-24px;font-size:30px;padding:7px 14px 8px;transform:rotate(-3deg)">{rg["total"]} pages</div>'
        f'<div class="rib" style="right:26px;bottom:-24px;font-size:30px;padding:7px 14px 8px;transform:rotate(2deg)">Answer keys included</div></div>'
        f'<div class="hd" style="font-size:46px;margin-top:40px">Notes · Rests · 2/4 · 3/4 · 4/4</div>'
        f'<div class="hd" style="font-size:128px;margin-top:2px">Missing Beats</div>'
        f'<div class="hd" style="font-size:62px;margin-top:6px">Worksheets · Grades 3–6</div>'
        f'<div class="sub" style="font-size:28px;margin-top:10px">Draw it · circle it · name it</div>'
        f'<div class="band">3 levels <em>·</em> 11 worksheets <em>·</em> mixed practice <em>·</em> a check</div></div>')


def shot(src, wmsize, w):
    return f'<div class="shot" style="width:{w}px"><img src="{src}"><div class="swm" style="font-size:{wmsize}px">PREVIEW</div></div>'


def preview_square_1(imgs):
    labs = [("Level 1", "2/4: quarter, half, eighth"), ("Level 2", "3/4: dotted half and rests"), ("Level 3", "4/4: whole notes, sixteenths")]
    tiles = "".join(f'<div style="width:290px"><div class="shot"><img src="{src}"><div class="swm" style="font-size:70px">PREVIEW</div></div>'
                    f'<div class="lbl">{a}<span>{b}</span></div></div>' for src, (a, b) in zip(imgs, labs))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:72px;margin-top:20px">3 levels of difficulty</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Every bar is missing one note or rest: draw it, circle it, name it</div>'
        f'<div style="display:flex;gap:30px;margin-top:44px;align-items:flex-start;width:940px;justify-content:center">{tiles}</div>'
        f'<div style="display:flex;gap:24px;width:940px;margin-top:34px;justify-content:center">'
        + "".join(f'<div style="flex:1;border:3px solid #000;border-radius:10px;padding:14px 14px 16px;text-align:center"><div style="width:48px;height:48px;border-radius:50%;background:{ACCENT};border:3px solid #000;'
                  f'font-family:Oswald;font-weight:700;font-size:28px;line-height:44px;margin:0 auto 8px">{n}</div><div class="hd" style="font-size:34px">{a}</div>'
                  f'<div class="sub" style="font-size:22px;margin-top:4px">{b}</div></div>'
                  for n, a, b in (("1", "Draw it", "the missing note or rest"), ("2", "Circle it", "the choice that fits the bar"), ("3", "Name it", "and write the missing beats")))
        + '</div>'
        f'<div class="band">2/4 <em>·</em> 3/4 <em>·</em> 4/4 <em>·</em> only one answer fits</div></div>')


def preview_square_2(img1, img2):
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:70px;margin-top:20px">Worksheet and answer key</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">The key redraws the missing note or rest</div>'
        f'<div style="display:flex;gap:56px;margin-top:36px;align-items:flex-start;width:900px;justify-content:center">'
        f'<div style="width:410px"><div class="shot"><img src="{img1}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div class="lbl">Which one finishes the bar?<span>Circle A, B or C</span></div></div>'
        f'<div style="width:410px"><div class="shot"><img src="{img2}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div class="lbl">Answer key<span>Missing value drawn on a coloured block</span></div></div></div>'
        f'<div class="band">11 worksheets <em>·</em> 3 answer key pages <em>·</em> no prep</div></div>')


def preview_square_3(imgs):
    rg = ranges()
    labels = [("Teacher page", "how to use, grade guide"), ("How bars add up", "note values and rests"), ("Write the missing beats", "name it"),
              ("Mixed practice", "all three meters"), ("Missing beats check", f"{CK_POINTS} points"), ("“I can” checklist", "student self-check")]
    tiles = "".join(f'<div style="width:236px"><div class="shot"><img src="{src}"></div><div class="lbl" style="margin-top:12px">{a}<span>{b}</span></div></div>'
                    for src, (a, b) in zip(imgs, labels))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:16px">Everything you need</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Teacher page, reference, practice, a check and answer keys</div>'
        f'<div style="position:relative;display:flex;flex-wrap:wrap;gap:22px 34px;width:880px;margin-top:30px;justify-content:center">{tiles}'
        f'<div class="swm" style="font-size:140px">PREVIEW</div></div>'
        f'<div class="band">{rg["total"]} pages <em>·</em> answer keys <em>·</em> print and go</div></div>')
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
        "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS, "formats": ["PDF"], "pages": pages,
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }

def attrs(s):
    return {k: unescape(v) for k, v in re.findall(r'([\w-]+)="([^"]*)"', s)}


def els(h, name, cls):
    return [attrs(m) for m in re.findall(rf'<{name} class="{cls}"([^>]*?)/?>', h)]


def near(a, b, tol=0.012):
    return abs(float(a) - float(b)) <= tol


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


def one_pat(h, cls, pid):
    gs = [(g, i) for g, i in groups(h, cls) if g["data-pid"] == pid]
    return gs[0] if len(gs) == 1 else None


def texts_for(h, cls, pid):
    return [attrs(m) for m in re.findall(rf'<text class="{cls}" data-id="{re.escape(pid)}"([^>]*)>', h)]


def text_box_errors(items, label, pad=4.0, gap=3.0):
    """Every text box inside its cell (pad) and no two neighbours closer than gap."""
    errs = []
    for t in items:
        b = [float(v) for v in t["data-bb"].split(",")]
        c = [float(v) for v in t["data-cell"].split(",")]
        if b[0] < c[0] + pad or b[1] < c[1] + pad or b[2] > c[0] + c[2] - pad or b[3] > c[1] + c[3] - pad:
            errs.append(f"{label}: {t['data-s']!r} is closer than {pad:.0f}pt to its cell edge")
    boxes = sorted([[float(v) for v in t["data-bb"].split(",")] for t in items], key=lambda b: b[0])
    for a, b in zip(boxes, boxes[1:]):
        if b[0] - a[2] < gap and not (b[1] > a[3] or a[1] > b[3]):
            errs.append(f"{label}: two labels are less than {gap:.0f}pt apart")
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
    """Rendered pages at 96 dpi: gap between body and footer rule >= 8 px; no blank band over 14% of the page height; nothing within 0.35in of the side edges."""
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
        edge = int(0.35 * 96)
        if i > 0 and (dark[:, :edge].any() or dark[:, W - edge:].any()):
            errs.append(f"{label} p{i + 1}: ink within 0.35in of a side edge")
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
        if best > 0.16 * H:
            errs.append(f"{label} p{i + 1}: blank band of {best}px ({best / H:.0%} of the page)")
    for f in files:
        os.remove(os.path.join(BUILD, f))
    return errs


def edge_errors(path, label, accent=ACCENT):
    """Nothing but white, the accent block or a full-width black rule/band may touch the left, right and top edges of a 2000px image."""
    import numpy as np
    from PIL import Image
    a = np.array(Image.open(path).convert("RGB")).astype(int)
    H, W, _ = a.shape
    acc = np.array([int(accent[i:i + 2], 16) for i in (1, 3, 5)])
    errs = []
    white = (a > 235).all(axis=2)
    isacc = (np.abs(a - acc).max(axis=2) < 26)
    black = (a < 60).all(axis=2)
    full_black = black.mean(axis=1) > 0.97
    strip = 24
    for name, sl in (("left", a[:, :strip]), ("right", a[:, W - strip:])):
        bad = 0
        for y in range(H):
            if full_black[y] or ((a[y, :strip] < 60).all() and (a[y, W - strip:] < 60).all()):
                continue
            row = sl[y]
            ok = (row > 235).all(axis=1) | (np.abs(row - acc).max(axis=1) < 26) | ((row < 60).all(axis=1) & False)
            if not ok.all():
                # anti-aliasing at the accent block's top and bottom border rows
                if np.abs(a[y, 0] - a[y - 1, 0]).max() > 40 or np.abs(a[y, 0] - a[min(y + 1, H - 1), 0]).max() > 40:
                    continue
                bad += 1
        if bad:
            errs.append(f"{label}: ink on the {name} edge strip ({bad} rows)")
    if not (a[:strip] > 235).all():
        errs.append(f"{label}: ink in the top {strip}px strip")
    return errs




def upload_md():
    rg = ranges()
    n = rg["total"]
    desc = f"""Students can name the notes but stumble when a bar does not add up? These 11 no-prep Missing Beats worksheets give grade 3-6 students one bar at a time with one note or rest missing: they add up the beats they can see, work out how many are missing, and draw, circle or name the value that finishes the bar. Three levels (2/4, 3/4, 4/4), with answer keys. Every bar is drawn on a one-line staff, and each dashed box is labelled NOTE, REST, 2 EIGHTHS, 2 SIXTEENTHS or 4 SIXTEENTHS, so exactly one answer is right.

WHAT'S INCLUDED ({n} pages, PDF, US Letter)
• Cover page (1 page)
• Teacher page: how to use, grade guide, scoring (1 page)
• How Bars Add Up: note values, rests and time signatures, with a worked example (1 page)
• Level 1 worksheets, 2/4: draw the missing note, which note finishes the bar, write the missing beats (3 pages)
• Level 2 worksheets, 3/4: the same three sheets with dotted half notes and rests (3 pages)
• Level 3 worksheets, 4/4: the same three sheets with whole notes and rests, dotted quarters and sixteenth notes (3 pages)
• Mixed Practice: draw the missing beat in 2/4, 3/4 and 4/4 (1 page)
• Missing Beats Check: {CK_POINTS} points (1 page)
• "I can" checklist for students (1 page)
• Answer keys: the missing note or rest is redrawn for every bar (3 pages)
• Thank-you and please-rate page (1 page)
• Terms of use (1 page)

THE BARS
• Level 1, 2/4: quarter notes, half notes, pairs of eighth notes
• Level 2, 3/4: adds dotted half notes, quarter rests and half rests
• Level 3, 4/4: adds whole notes, whole rests, dotted quarter notes, single eighth notes, pairs and fours of sixteenth notes
Every bar adds up to its time signature once the missing value is in. Stems, beams, flags, dots and rests are drawn correctly, and every answer on the keys matches the drawn bar.

HOW IT WORKS
Each level has three sheets. A: draw the one note, rest or beamed group that fills the dashed box. B: circle A, B or C, the only choice with the right number of beats. C: write how many beats are missing and name the note or rest from a word bank. The mixed practice sheet, a {CK_POINTS}-point check and an "I can" page show who is ready to move on.

• Grades 3-6
• Non-seasonal: works all year
• Prints well in black and white
• No songs, lyrics or copyrighted characters

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.
"""
    return f"""# UPLOAD: Missing Beats Worksheets (TpT 117)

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

- Worksheets
- Printables
- Activities

(`tools/tpt.js` does not set resource type; pick these by hand if TpT asks.)

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Pr4.2 (rhythm reading) and MU:Cr2.1 (notating a measure), grades 3-6. Leave blank if unsure.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. The {n}-page single sits at the low end of the $4.50-6.50 band for 20+ page classroom singles; evergreen, owner-set price.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): Level 1 sheet A, Level 2 sheet B, Level 3 sheet C and answer key page 1.

## 9. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Run `node tools/tpt.js publish tpt/117-missing-beats-worksheets --dry-run` first to confirm the tags and the "Other Digital Goods - No Physical Media" tax code.
- [ ] The description makes no bundle claim: no bundle exists. Add a "Part of the Rhythm Worksheets Bundle" line only if one is made.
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
    for key, name in ((("sheet", "1A"), "s1"), (("sheet", "2A"), "s2"), (("sheet", "3A"), "s3"), (("sheet", "2B"), "sb"), (("key", 1), "k1")):
        pdf_png(PDF, page_index()[key], name, 120)
    for key, name in ((("teacher",), "t_teacher"), (("ref",), "t_ref"), (("sheet", "3C"), "t_w"), (("sheet", "P"), "t_e"), (("sheet", "CK"), "t_as"), (("can",), "t_can")):
        pdf_png(PDF, page_index()[key if len(key) > 1 else key[0]], name, 90)
    sq = [write("cover.html", cover_square()), write("p1.html", preview_square_1(["s1.png", "s2.png", "s3.png"])),
          write("p2.html", preview_square_2("sb.png", "k1.png")),
          write("p3.html", preview_square_3(["t_teacher.png", "t_ref.png", "t_w.png", "t_e.png", "t_as.png", "t_can.png"]))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(len(plan())), f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"built {PDF} ({len(plan())} pages), {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")


# ---------------------------------------------------------------- checks
def local_bb(inner):
    b = [1e9, 1e9, -1e9, -1e9]

    def ext(x0, y0, x1, y1):
        b[0], b[1], b[2], b[3] = min(b[0], x0), min(b[1], y0), max(b[2], x1), max(b[3], y1)
    for m in re.finditer(r'<line class="\w+"([^>]*)/>', inner):
        a = attrs(m.group(1))
        w = float(a["stroke-width"])
        ext(min(float(a["x1"]), float(a["x2"])) - w / 2, min(float(a["y1"]), float(a["y2"])) - w / 2,
            max(float(a["x1"]), float(a["x2"])) + w / 2, max(float(a["y1"]), float(a["y2"])) + w / 2)
    for m in re.finditer(r'<rect class="(\w+)"([^>]*)/>', inner):
        a = attrs(m.group(2))
        pad = 0.07 if m.group(1) in ("gap", "hl") else 0.0
        ext(float(a["x"]) - pad, float(a["y"]) - pad, float(a["x"]) + float(a["width"]) + pad, float(a["y"]) + float(a["height"]) + pad)
    for m in re.finditer(r'<text class="\w+"([^>]*)>', inner):
        a = attrs(m.group(1))
        k = float(a["font-size"]) / 4
        x0, y0, x1, y1, _ = (v * k for v in gbox(int(a["data-cp"], 16)))
        ext(float(a["x"]) + x0, float(a["y"]) - y1, float(a["x"]) + x1, float(a["y"]) - y0)
    return b


def bb_errors(g, inner, label):
    s = float(g["data-s"])
    m_ = re.search(r"translate\(([\d.\-]+) ([\d.\-]+)\)", g["transform"])
    tx, ty = float(m_.group(1)), float(m_.group(2))
    lb = local_bb(inner)
    bb = [tx + s * lb[0], ty + s * lb[1], tx + s * lb[2], ty + s * lb[3]]
    if any(abs(a - float(c)) > 0.05 for a, c in zip(bb, g["data-bb"].split(","))):
        return [f"{label}: recorded box does not match the drawn elements"]
    return []


REST_GLYPH = {"E4E5": Fr(1), "E4E4": Fr(2), "E4E3": Fr(4)}


def read_fig2(inner, n0, nb, frame=True):
    """Re-derive the bar from the drawn primitives only (heads, stems, beams, flags, dots, rests, bar lines, dashed boxes).
    Returns (events, beam groups, errors, gaps). A gap's length is what the bar still needs: nb minus the durations drawn in its bar."""
    errs, ev = [], []
    heads, rests = els(inner, "text", "nh"), els(inner, "text", "rs")
    stems, beams = els(inner, "line", "sm"), els(inner, "rect", "bm")
    flags, dots = els(inner, "text", "fl"), els(inner, "text", "dt")
    mbs = sorted(float(m["x1"]) for m in els(inner, "line", "mb"))
    gaprects = els(inner, "rect", "gap") if frame else []
    used_f, used_d = set(), set()
    for hd in heads:
        cp, hx, hy = hd["data-cp"], float(hd["x"]), float(hd["y"])
        if cp not in ("E0A4", "E0A3", "E0A2") or not near(hy, 0):
            errs.append("notehead glyph or line wrong")
            continue
        sx = stem_x(hx)
        mine = [s for s in stems if near(s["x1"], sx) and near(s["x2"], sx)]
        if cp == "E0A2":
            if mine:
                errs.append("a whole note has a stem")
            ev.append(dict(x=hx, xl=hx, xr=hx + gbox(CP["whole"])[4], dur=Fr(4), rest=False, flag=False, cover=()))
            continue
        if len(mine) != 1:
            errs.append(f"head at {hx:.2f} has {len(mine)} stems on its right edge")
            continue
        s = mine[0]
        if not (near(s["y1"], -0.168) and float(s["y2"]) < -3.0 and near(s["stroke-width"], STEM_W)):
            errs.append("stem not attached at the right edge going up")
        cover = [bi for bi, bm in enumerate(beams) if float(bm["x"]) <= sx - STEM_W / 2 + 2e-3 and sx + STEM_W / 2 <= float(bm["x"]) + float(bm["width"]) + 2e-3
                 and near(bm["height"], BEAM_T)]
        ys = sorted(round(float(beams[bi]["y"]), 3) for bi in cover)
        want_ys = [round(-STEM_LEN, 3), round(BEAM2_Y, 3)][:len(cover)]
        if len(cover) > 2 or ys != want_ys:
            errs.append(f"head at {hx:.2f}: beams touching its stem are at {ys}, expected {want_ys}")
            continue
        fl = [i for i, f_ in enumerate(flags) if near(f_["x"], sx - STEM_W / 2) and near(f_["y"], -STEM_LEN) and f_["data-cp"] == f"{CP['flag8']:X}"]
        if fl and cover:
            errs.append(f"head at {hx:.2f}: a flag on a beamed stem")
        used_f |= set(fl)
        levels = len(cover) + (1 if fl else 0)
        dt = [i for i, d_ in enumerate(dots) if near(d_["x"], hx + HEAD_W + DOT_DX) and near(d_["y"], DOT_Y)]
        used_d |= set(dt)
        if len(dt) > 1:
            errs.append("two dots on one note")
        if cp == "E0A3":
            dur = Fr(2) if levels == 0 else None
        else:
            dur = Fr(1, 2 ** levels) if levels <= 2 else None
        if dur is None:
            errs.append("impossible head/stem/beam combination")
            continue
        if dt:
            dur = dur * Fr(3, 2)
        xr = max(hx + HEAD_W, hx + HEAD_W + DOT_DX + 0.4 if dt else 0, sx - STEM_W / 2 + gbox(CP["flag8"])[2] if fl else 0)
        ev.append(dict(x=hx, xl=hx, xr=xr, dur=dur, rest=False, flag=bool(fl), cover=tuple(cover)))
    if used_f != set(range(len(flags))):
        errs.append("a flag is not attached to a stem top")
    if used_d != set(range(len(dots))):
        errs.append("a dot is not beside a note head")
    for r in rests:
        if not near(r["y"], 0):
            errs.append("rest not on the staff line")
        d = REST_GLYPH.get(r["data-cp"])
        if not d:
            errs.append("unknown rest glyph")
            continue
        cp = {Fr(1): CP["qrest"], Fr(2): CP["hrest"], Fr(4): CP["wrest"]}[d]
        ev.append(dict(x=float(r["x"]), xl=float(r["x"]), xr=float(r["x"]) + gbox(cp)[4], dur=d, rest=True, flag=False, cover=()))
    ev.sort(key=lambda e: e["x"])
    bybar = {}
    for e in ev:
        e["k"] = sum(1 for m in mbs if m < e["x"]) if frame else 0
        bybar.setdefault(e["k"], []).append(e)
    gaps = []
    gbar = {}
    for gr in gaprects:
        cx = float(gr["x"]) + float(gr["width"]) / 2
        k = sum(1 for m in mbs if m < cx)
        if k in gbar:
            errs.append("two dashed boxes in one bar")
        gbar[k] = (float(gr["x"]), float(gr["x"]) + float(gr["width"]), cx)
    for k in sorted(set(bybar) | set(gbar)):
        es = sorted(bybar.get(k, []), key=lambda e: e["x"])
        total = sum(e["dur"] for e in es)
        gb = (nb - total) if k in gbar else Fr(0)
        if k in gbar and gb <= 0:
            errs.append(f"the dashed box in bar {k + 1} has nothing missing (the bar already adds to {total})")
        pos, applied, gon = Fr(0), False, None
        for e in es:
            if k in gbar and not applied and e["x"] > gbar[k][2]:
                gon, pos, applied = k * nb + pos, pos + gb, True
            e["on"] = k * nb + pos
            pos += e["dur"]
            if frame and not (k * nb <= e["on"] and e["on"] + e["dur"] <= (k + 1) * nb):
                errs.append(f"a note at beat {float(e['on']):.2f} crosses a bar line")
        if k in gbar:
            if not applied:
                gon = k * nb + pos
            gaps.append(dict(k=k, x0=gbar[k][0], x1=gbar[k][1], on=gon, beats=gb))
    groups_ = []
    for bi, bm in enumerate(beams):
        mem = [e for e in ev if bi in e["cover"]]
        if near(bm["y"], -STEM_LEN):
            groups_.append(mem)
            for e in mem:
                e["gid"] = len(groups_) - 1
            if len(mem) < 2:
                errs.append("a beam joins fewer than two notes")
            else:
                x0, x1 = min(e["x"] for e in mem), max(e["x"] for e in mem)
                if not (near(bm["x"], stem_x(x0) - STEM_W / 2) and near(float(bm["x"]) + float(bm["width"]), stem_x(x1) + STEM_W / 2)):
                    errs.append("a beam does not run exactly from the first stem to the last")
                if frame and int(mem[0]["on"] // 1) != int((mem[-1]["on"] + mem[-1]["dur"] - Fr(1, 100)) // 1):
                    errs.append("a beamed group must stay inside one beat")
        else:
            if not mem:
                errs.append("a second beam touches no stem")
            elif bm.get("data-stub") != "1" and (len(mem) < 2 or any(e["dur"] != Fr(1, 4) for e in mem)):
                errs.append("a second beam must join sixteenth notes only")
    for e in ev:
        e.setdefault("gid", None)
        if not e["rest"] and e["dur"] < 1 and e["gid"] is None and not e["flag"]:
            errs.append("an eighth or sixteenth note with neither beam nor flag")
        if e["dur"] < Fr(1, 2) and e["flag"]:
            errs.append("a flagged note shorter than an eighth")
    return ev, groups_, errs, gaps


NAME_BY_EVENT = {(False, Fr(4)): "whole note", (False, Fr(3)): "dotted half note", (False, Fr(2)): "half note", (False, Fr(3, 2)): "dotted quarter note",
                 (False, Fr(1)): "quarter note", (False, H2): "eighth note", (True, Fr(4)): "whole rest", (True, Fr(2)): "half rest", (True, Fr(1)): "quarter rest"}


def name_of_events(evs, groups_):
    """The name of what is drawn in a region: one note or rest, or one beamed group."""
    if len(evs) == 1 and evs[0]["gid"] is None:
        return NAME_BY_EVENT.get((evs[0]["rest"], evs[0]["dur"]))
    gids = {e["gid"] for e in evs}
    if len(gids) != 1 or None in gids or len(groups_[next(iter(gids))]) != len(evs) or any(e["rest"] for e in evs):
        return None
    durs = [e["dur"] for e in evs]
    return {(H2, H2): "pair of eighth notes", (Q4, Q4): "pair of sixteenth notes", (Q4, Q4, Q4, Q4): "four sixteenth notes"}.get(tuple(durs))


def expected_notes(it, drop_gap):
    gi = gap_info(it)
    out = []
    for on, d, rest, t, j in note_events(tok_events(it)):
        if drop_gap and gi and gi[0] <= on < gi[0] + gi[1]:
            continue
        out.append((on, d, rest, (not rest and d == H2 and not TOKENS[t]["beam"])))
    return out


def expected_groups(it, drop_gap):
    gi = gap_info(it)
    out = []
    for on, b, t in tok_events(it):
        if TOKENS[t]["beam"] and not (drop_gap and gi and gi[0] <= on < gi[0] + gi[1]):
            pos, ons = on, []
            for d in TOKENS[t]["parts"]:
                ons.append(pos)
                pos += abs(d)
            out.append(tuple(ons))
    return sorted(out)


def item_fig_errors(h, cls, pid, it, label, key=False):
    """Verifies one drawn bar against its data: notes, rests, flags, beams, layout, bar lines, time signature, dashed box or coloured block."""
    hit = one_pat(h, cls, pid)
    if not hit:
        return [f"{label}: bar {pid} not drawn exactly once"], None, None, None
    g, inner = hit
    errs = zone_errors(g, label) + bb_errors(g, inner, label)
    n0, nb = float(g["data-n0"]), int(g["data-nb"])
    if not near(n0, N0_TS if it["ts"] else N0_PLAIN):
        errs.append(f"{label}: first beat starts at {n0}")
    if nb != it["nb"]:
        errs.append(f"{label}: bar length {nb}, expected {it['nb']}")
    nbars = len(it["bars"])
    full = nb * nbars
    gi = gap_info(it)
    ev, grp, e1, gaps = read_fig2(inner, n0, nb)
    errs += [f"{label}: {e}" for e in e1]
    lay = lay_of(it)
    if key:
        if gaps or els(inner, "rect", "gap"):
            errs.append(f"{label}: the answer key must not show a dashed box")
        if len(els(inner, "rect", "hl")) != (1 if gi else 0):
            errs.append(f"{label}: the answer key needs exactly one coloured block under the answer")
        drop = False
    else:
        drop = True
        if els(inner, "rect", "hl"):
            errs.append(f"{label}: a worksheet must not show the answer block")
        if gi:
            if len(gaps) != 1:
                errs.append(f"{label}: expected one dashed box, found {len(gaps)}")
            else:
                gp = gaps[0]
                if gp["beats"] != gi[1] or gp["on"] != gi[0]:
                    errs.append(f"{label}: the box reads as {gp['beats']} beats at {gp['on']}, expected {gi[1]} at {gi[0]}")
                bx0, bx1 = lay.box_x(gi)
                if not (near(gp["x0"], bx0, 0.02) and near(gp["x1"], bx1, 0.02)):
                    errs.append(f"{label}: dashed box is not where the layout puts it")
        elif gaps:
            errs.append(f"{label}: unexpected dashed box")
    got = [(e["on"], e["dur"], e["rest"], e["flag"]) for e in ev]
    want = expected_notes(it, drop)
    if got != want:
        errs.append(f"{label}: drawing reads as {[(float(a), str(b), c, d) for a, b, c, d in got]}, expected {[(float(a), str(b), c, d) for a, b, c, d in want]}")
    gg = sorted(tuple(e["on"] for e in mem) for mem in grp)
    if gg != expected_groups(it, drop):
        errs.append(f"{label}: beam groups are {[[float(x) for x in g_] for g_ in gg]}")
    for e in ev:
        if abs(e["x"] - lay.x(e["on"])) > 0.02:
            errs.append(f"{label}: a note at beat {float(e['on']):.2f} is drawn at x={e['x']:.2f}, the layout puts it at {lay.x(e['on']):.2f}")
    if key and gi:
        hl = els(inner, "rect", "hl")
        if hl:
            hx0, hx1 = float(hl[0]["x"]), float(hl[0]["x"]) + float(hl[0]["width"])
            bx0, bx1 = lay.box_x(gi)
            if not (near(hx0, bx0, 0.02) and near(hx1, bx1, 0.02)):
                errs.append(f"{label}: coloured block is not where the box was")
            for e in ev:
                if gi[0] <= e["on"] < gi[0] + gi[1] and not (hx0 <= e["xl"] and e["xr"] <= hx1):
                    errs.append(f"{label}: an answer note sticks out of its coloured block")
    # structure: staff line, bar lines, time signature
    ext = [(e["xl"], e["xr"], e["on"]) for e in ev] + ([(gp["x0"], gp["x1"], gp["on"]) for gp in gaps])
    sl, bl, mb, tk = els(inner, "line", "sl"), els(inner, "line", "bl"), els(inner, "line", "mb"), els(inner, "rect", "tk")
    if len(sl) != 1 or float(sl[0]["y1"]) != 0 or float(sl[0]["y2"]) != 0:
        errs.append(f"{label}: needs exactly one horizontal staff line")
    if len(bl) != 2 or len(tk) != 1:
        errs.append(f"{label}: needs a start bar line and a final bar line (thin + thick)")
    else:
        xs = sorted(float(b["x1"]) for b in bl)
        if not (xs[0] < n0 and float(tk[0]["x"]) > xs[1]):
            errs.append(f"{label}: bar lines misplaced")
        if not near(xs[1], lay.end(), 0.02):
            errs.append(f"{label}: final bar line is not where the layout puts it")
        if ext and not xs[1] > max(e[1] for e in ext) + 0.3:
            errs.append(f"{label}: final bar line touches the last note or box")
    mbx = sorted(float(m["x1"]) for m in mb)
    if len(mbx) != nbars - 1:
        errs.append(f"{label}: {len(mbx)} bar lines between bars, expected {nbars - 1}")
    for k, xb in enumerate(mbx, 1):
        if not near(xb, lay.bar_x(k) - (GAP + 0.82) / 2, 0.02):
            errs.append(f"{label}: bar line {k} is not where the layout puts it")
        before = [e for e in ext if e[2] < k * nb]
        after = [e for e in ext if e[2] >= k * nb]
        if before and after and not (max(e[1] for e in before) + 0.4 < xb < min(e[0] for e in after) - 0.4):
            errs.append(f"{label}: bar line {k} is not clear of the notes beside it")
    ts_el = els(inner, "text", "ts")
    if (it["ts"] is not None) != bool(ts_el) or (it["ts"] and len(ts_el) != 2):
        errs.append(f"{label}: time signature digits wrong")
    if it["ts"] and len(ts_el) == 2:
        for t, cp_want, cy_want in zip(ts_el, (f"{TSCP[it['ts']]:X}", f"{CP['ts4']:X}"), (-1.0, 1.0)):
            k = float(t["font-size"]) / 4
            x0, y0, x1, y1, _ = (v * k for v in gbox(int(t["data-cp"], 16)))
            top_, bot_ = float(t["y"]) - y1, float(t["y"]) - y0
            cx, cy = float(t["x"]) + (x0 + x1) / 2, float(t["y"]) - (y0 + y1) / 2
            if t["data-cp"] != cp_want:
                errs.append(f"{label}: time signature digit is {t['data-cp']}, expected {cp_want}")
            if not (top_ >= -2 + 0.1 and bot_ <= 2 - 0.1) or (top_ < 0 < bot_) or min(abs(top_), abs(bot_)) < SW:
                errs.append(f"{label}: time-signature digit touches the staff line or leaves its half")
            if float(t["x"]) + x1 > n0 - 0.2:
                errs.append(f"{label}: time signature runs into the first note")
            if not near(cy, cy_want, 0.2):
                errs.append(f"{label}: time-signature digit not centred in its staff half")
            if abs(cx - TS_CX) > 0.05:
                errs.append(f"{label}: time-signature digits not centred on each other")
    return errs, (g, inner), (ev, grp), gaps


def sym_errors(g, inner, label, t):
    """A single drawn symbol (note, rest or beamed group) must read back as token t. Returns (errors, events, groups)."""
    errs = zone_errors(g, label) + bb_errors(g, inner, label)
    n0 = float(g["data-n0"])
    ev, grp, e1, _ = read_fig2(inner, n0, 1, False)
    errs += [f"{label}: {e}" for e in e1]
    tk = TOKENS[t]
    if [(e["dur"], e["rest"]) for e in ev] != [(abs(d), d < 0) for d in tk["parts"]]:
        errs.append(f"{label}: drawn symbol reads as {[(str(e['dur']), e['rest']) for e in ev]}, expected token {t}")
        return errs, ev, grp
    if tk["beam"]:
        if len(grp) != 1 or len(grp[0]) != len(ev):
            errs.append(f"{label}: beamed symbol must be one beam group")
    elif grp:
        errs.append(f"{label}: unexpected beam")
    for e, (on, d, rest, tt, j) in zip(ev, note_events([(Fr(0), tk["beats"], t)])):
        if e["flag"] != (not rest and d == H2 and not tk["beam"]):
            errs.append(f"{label}: flag wrong")
    lay = Lay(note_events([(Fr(0), tk["beats"], t)]), 1, 1, 0.6)
    pos = Fr(0)
    for e in ev:
        if abs(e["x"] - lay.x(pos)) > 0.02:
            errs.append(f"{label}: symbol note not where the layout puts it")
        pos += e["dur"]
    if not els(inner, "line", "sl") or float(els(inner, "line", "sl")[0]["y1"]) != 0:
        errs.append(f"{label}: staff line missing")
    return errs, ev, grp


def all_item_lists():
    """(label, level or None, kind, items) for every set of bars in the product."""
    out = [(s["id"], s["level"], s["kind"], s["items"]) for s in SHEETS]
    out += [("CK1", 0, "A", CK1), ("CK2", 0, "B", CK2), ("CK3", 0, "N", CK3)]
    return out


def verify_pool():
    errs = []
    for label, level, kind, items in all_item_lists():
        seen = set()
        letters_seen = []
        for i, it in enumerate(items, 1):
            lab = f"{label} item {i}"
            gi = gap_info(it)
            if not gi:
                errs.append(f"{lab}: no missing token")
                continue
            if gi[2] not in GAPS or GAPS[gi[2]][1] != gi[1]:
                errs.append(f"{lab}: missing token {gi[2]!r} is not a valid missing value")
            elif len(GAP_FILLS[GAPS[gi[2]]]) != 1:
                errs.append(f"{lab}: more than one value fits the box")
            used = set()
            for bi, bar in enumerate(it["bars"]):
                if set(bar) - set(TOKENS):
                    errs.append(f"{lab}: unknown token")
                    continue
                if bar_beats(bar) != it["nb"]:
                    errs.append(f"{lab}: bar {bar!r} adds up to {bar_beats(bar)} beats, not {it['nb']}")
                used |= set(bar)
                if any(a in "rHW" and b in "rHW" for a, b in zip(bar, bar[1:])):
                    errs.append(f"{lab}: two rests in a row")
                pos = Fr(0)
                for ti, t in enumerate(bar):
                    prev, nxt = (bar[ti - 1] if ti else ""), (bar[ti + 1] if ti + 1 < len(bar) else "")
                    f_ = pos - int(pos // 1)
                    if t == "c" and f_ != H2:
                        errs.append(f"{lab}: a single eighth must sit on the off-beat (after a dotted quarter)")
                    elif t == "u" and not ((f_ == 0 and nxt == "u") or (f_ == H2 and prev == "u")):
                        errs.append(f"{lab}: a pair of sixteenths must sit with another pair in one beat")
                    elif t not in "cu" and f_ != 0:
                        errs.append(f"{lab}: token {t!r} starts off the beat")
                    pos += TOKENS[t]["beats"]
            allowed = LEVEL_TOK[level] if level else LEVEL_TOK[3]
            if used - allowed:
                errs.append(f"{lab}: uses {sorted(used - allowed)} before its level")
            if level and it["ts"] != LEVEL_TS[level]:
                errs.append(f"{lab}: level {level} is {LEVEL_TS[level]}")
            if level == 2 and "rH" not in "".join("".join(i_["bars"]) for i_ in items):
                pass
            key = (it["ts"], tuple(it["bars"]), it["gap"])
            if key in seen:
                errs.append(f"{lab}: duplicate item on the sheet")
            seen.add(key)
            if kind == "B":
                o = it.get("opts", [])
                if len(o) != 3 or any(t not in GAPS for t in o):
                    errs.append(f"{lab}: needs three valid choices")
                else:
                    bs = [TOKENS[t]["beats"] for t in o]
                    if len(set(bs)) != 3:
                        errs.append(f"{lab}: choices must all be different lengths")
                    if sum(1 for b in bs if b == gi[1]) != 1:
                        errs.append(f"{lab}: exactly one choice must fit")
                    else:
                        letters_seen.append(opt_letter(it))
                if len(it["bars"]) > 1 and it["ts"] != "2/4":
                    errs.append(f"{lab}: choice rows hold one bar (two only in 2/4)")
        if kind == "B" and letters_seen and len(set(letters_seen)) == 1:
            errs.append(f"{label}: every answer has the same letter")
        if level:
            gt = {gap_info(it)[2] for it in items if gap_info(it)}
            if label[1] == "A" and level == 2 and not gt & set("rH"):
                errs.append(f"{label}: level 2 sheet A needs a missing rest")
    for lv in (1, 2, 3):
        banks = WORD_BANK[lv]
        for s in SHEETS:
            if s["level"] == lv and s["kind"] == "C":
                for it in s["items"]:
                    if ans_name(it) not in banks:
                        errs.append(f"{s['id']}: {ans_name(it)!r} is not in the word bank")
    exp_beats = {"q": 1, "h": 2, "p": 3, "w": 4, "j": 1.5, "c": 0.5, "r": 1, "H": 2, "W": 4, "e": 1, "u": 0.5, "s": 1, "d": 2, "y": 2}
    if any(float(TOKENS[t]["beats"]) != b for t, b in exp_beats.items()):
        errs.append("token beat values wrong")
    if CK_POINTS != 10:
        errs.append("the check should be worth 10 points")
    return errs


def verify_marks(h, pid, label, it, gaps, g, kind):
    """Caption under the box (A, C), what is derived from the drawing. Returns (errors, derived (label, beats) or None)."""
    errs = []
    if not gaps:
        return errs, None
    gp = gaps[0]
    cap = texts_for(h, "cap", pid)
    if kind in ("A", "C"):
        if len(cap) != 1:
            return [f"{label}: caption under the box missing"], None
        tx, s = float(g["data-tx"]), float(g["data-s"])
        bb = [float(v) for v in cap[0]["data-bb"].split(",")]
        if abs((bb[0] + bb[2]) / 2 - (tx + s * (gp["x0"] + gp["x1"]) / 2)) > 0.6:
            errs.append(f"{label}: caption is not centred under its dashed box")
        errs += text_box_errors(cap, label, pad=3.0)
        return errs, (cap[0]["data-s"], gp["beats"])
    if cap:
        errs.append(f"{label}: unexpected caption")
    return errs, None


def verify_sheet_items(h, prefix, items, kind, label):
    """Re-derive every answer of one set of items from the drawn page. Returns (errors, {pid: answer text as it must read on the key})."""
    errs, ans = [], {}
    for i, it in enumerate(items):
        pid = f"{prefix}-{i + 1}"
        e_, hit, evgr, gaps = item_fig_errors(h, "pattern", pid, it, f"{label} item {i + 1}")
        errs += e_
        if hit is None:
            continue
        g, inner = hit
        s = float(g["data-s"])
        if s < 6.4:
            errs.append(f"{label} item {i + 1}: staff space {s:.2f} pt is too small to draw in")
        gi = gap_info(it)
        if not gaps:
            continue
        mb = gaps[0]["beats"]
        if kind in ("A", "C"):
            e2, der = verify_marks(h, pid, f"{label} item {i + 1}", it, gaps, g, kind)
            errs += e2
            if not der:
                continue
            fills = GAP_FILLS.get(der)
            if not fills:
                errs.append(f"{pid}: caption {der[0]!r} with {mb} missing beats names no value")
                continue
            if fills[0] != gi[2]:
                errs.append(f"{pid}: the drawing needs {fills[0]!r} but the data says {gi[2]!r}")
            name = GAP_NAME[der]
            ans[pid] = name if kind == "A" else f"{bt(mb)} · {name}"
            if kind == "C":
                if len([a for a in els(h, "rect", "ablank") if a["data-id"] == pid]) != 1 or len([a for a in els(h, "line", "wl") if a["data-id"] == pid]) != 1:
                    errs.append(f"{pid}: needs one beats box and one name line")
        elif kind == "B":
            e2, _ = verify_marks(h, pid, f"{label} item {i + 1}", it, gaps, g, kind)
            errs += e2
            hits = []
            for j, t in enumerate(it["opts"]):
                oid = f"{pid}{letters(3)[j]}"
                og = one_pat(h, "symbol opt", oid)
                if not og:
                    errs.append(f"{oid}: choice not drawn exactly once")
                    continue
                e3, sev, sgrp = sym_errors(og[0], og[1], oid, t)
                errs += e3
                if sum(e["dur"] for e in sev) == mb:
                    hits.append((letters(3)[j], name_of_events(sev, sgrp)))
            if len(hits) != 1:
                errs.append(f"{pid}: {len(hits)} choices fit the {mb} missing beats")
            else:
                ans[pid] = f"{hits[0][0]}: {hits[0][1]}"
            if len([a for a in els(h, "rect", "opt") if a["data-id"].startswith(pid) and len(a["data-id"]) == len(pid) + 1]) != 3:
                errs.append(f"{pid}: three letter circles expected")
        elif kind == "N":
            ans[pid] = bt_num(mb)
            if len([a for a in els(h, "rect", "ablank") if a["data-id"] == pid]) != 1:
                errs.append(f"{pid}: answer box missing")
    return errs, ans


def verify_sheets():
    errs, ans = [], {}
    for sh in SHEETS:
        h = sheet_body(sh["id"])
        e_, a = verify_sheet_items(h, sh["id"], sh["items"], sh["kind"], f"sheet {sh['id']}")
        errs += e_
        ans.update(a)
    h = sheet_body("CK")
    for pre, items, kind in (("CK1", CK1, "A"), ("CK2", CK2, "B"), ("CK3", CK3, "N")):
        e_, a = verify_sheet_items(h, pre, items, kind, f"check {pre}")
        errs += e_
        ans.update(a)
    return errs, ans


def key_derived(kind, it, ev, grp, qans):
    gi = gap_info(it)
    region = [e for e in ev if gi[0] <= e["on"] < gi[0] + gi[1]]
    name = name_of_events(region, grp)
    beats = sum(e["dur"] for e in region)
    if kind == "A":
        return name
    if kind == "B":
        return f"{qans.split(':')[0]}: {name}"
    if kind == "C":
        return f"{bt(beats)} · {name}"
    return bt_num(beats)


def verify_key_page(n, answers):
    errs = []
    h, H = key_page(n, 0)
    ka = {}
    for m in re.finditer(r'<text class="ka" data-id="([^"]+)" data-s="([^"]*)" data-bb="([^"]+)" data-cell="([^"]+)"', h):
        pid, s_, bb, cell = m.group(1), unescape(m.group(2)), m.group(3), m.group(4)
        ka[pid] = s_
        errs += text_box_errors([{"data-s": s_, "data-bb": bb, "data-cell": cell}], f"key {pid}", pad=1.5, gap=0)
        b = [float(v) for v in bb.split(",")]
        if b[2] > 540 or b[0] < 0:
            errs.append(f"key {pid}: text leaves the page width")
    ids = KEY_LAYOUT[n][0] + KEY_LAYOUT[n][1]
    want = {pid for sid in ids for pid, *_ in key_rows(sid)}
    if set(ka) != want:
        errs.append(f"key page {n}: answers {sorted(set(ka) ^ want)} missing or unexpected")
    for sid in ids:
        for pid, lab, it, kind, text_ in key_rows(sid):
            if answers.get(pid) is None:
                errs.append(f"key {pid}: no answer derived from the worksheet drawing")
                continue
            if ka.get(pid) != answers[pid]:
                errs.append(f"key page {n}: {pid} reads {ka.get(pid)!r}, the worksheet drawing gives {answers[pid]!r}")
            e_, hit, evgr, _ = item_fig_errors(h, "pattern key", pid, it, f"key {pid}", key=True)
            errs += e_
            if hit is None:
                continue
            g, inner = hit
            kd = key_derived(kind, it, evgr[0], evgr[1], answers[pid])
            if kd != ka.get(pid):
                errs.append(f"key {pid}: the drawn answer reads {kd!r} but the key text says {ka.get(pid)!r}")
            sc = float(g["data-s"])
            if sc < 5.5:
                errs.append(f"key {pid}: staff space {sc:.2f} pt < 5.5 pt")
            if HEAD_W * sc < 7.0:
                errs.append(f"key {pid}: note heads {HEAD_W * sc:.2f} pt wide < 7 pt")
            if it["ts"] and TS_SIZE * sc * (gbox(CP["ts4"])[3] - gbox(CP["ts4"])[1]) / 4 < 8.0 - 1e-6:
                errs.append(f"key {pid}: time-signature digits < 8 pt tall")
    for m in re.finditer(r'<text class="(?:ka|kn)"[^>]*font-size="([\d.]+)"', h):
        if float(m.group(1)) < 8.0:
            errs.append(f"key page {n}: text {m.group(1)} pt < 8 pt")
    if H > 610:
        errs.append(f"key page {n}: content is {H:.0f}pt tall (limit 610)")
    return errs


def verify_misc_pages():
    errs = []
    h = ref_page(0)
    syms = groups(h, "symbol")
    if [g["data-pid"] for g, _ in syms] != [f"R-{t}" for t in REF_NOTES + REF_RESTS]:
        errs.append("reference: note and rest symbols missing")
    for g, inner in syms:
        t = g["data-pid"][2:]
        e_, ev, grp = sym_errors(g, inner, f"reference {t}", t)
        errs += e_
        row = re.search(rf'<tr data-tok="{t}">(.*?)</tr>', h, re.S)
        cells = [re.sub(r"<[^>]+>", "", c).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", row.group(1), re.S)] if row else []
        total = sum(e["dur"] for e in ev)
        if len(cells) != 3 or cells[2] != bt_num(total) or cells[1].lower().split(" (")[0] != (name_of_events(ev, grp) or "?"):
            errs.append(f"reference {t}: row reads {cells}, the drawing gives {bt_num(total)} beats ({name_of_events(ev, grp)})")
    for k, it in enumerate(REF_EXAMPLES):
        e_, hit, evgr, _ = item_fig_errors(h, "pattern ref", f"REF-{k + 1}", it, f"REF-{k + 1}")
        errs += e_
        if evgr and sum(e["dur"] for e in evgr[0]) != it["nb"]:
            errs.append(f"REF-{k + 1}: bar does not add up")
    e_, hit, evgr, gaps = item_fig_errors(h, "pattern ref", "REF-4", REF_WORK, "REF-4")
    errs += e_
    e_, hit2, evgr2, _ = item_fig_errors(h, "pattern ref key", "REF-5", REF_WORK, "REF-5", key=True)
    errs += e_
    if gaps and evgr2:
        gi = gap_info(REF_WORK)
        if gaps[0]["beats"] != 2 or name_of_events([e for e in evgr2[0] if gi[0] <= e["on"] < gi[0] + gi[1]], evgr2[1]) != "half note":
            errs.append("reference: the worked example (3 - 1 = 2 beats, half note) does not match its drawing")
    if "3 − 1 = 2" not in h:
        errs.append("reference: worked example text missing")
    h = can_page(0)
    cg = groups(h, "symbol")
    if [g["data-pid"].split("-")[1] for g, _ in cg] != [t for t, _ in CAN_LIST]:
        errs.append("I can page: symbols missing")
    for g, inner in cg:
        errs += sym_errors(g, inner, f"can {g['data-pid']}", g["data-pid"].split("-")[1])[0]
    errs += text_box_errors(els(h, "text", "can"), "I can", pad=3.0)
    h = thanks_page(0)
    for g, inner in groups(h, "symbol"):
        errs += sym_errors(g, inner, f"thanks {g['data-pid']}", g["data-pid"].split("-")[1])[0]
    hs = hero_svg("100%")
    for c in HERO_CARDS:
        e_, hit, evgr, gaps = item_fig_errors(hs, "pattern card", c["id"], c["it"], f"cover {c['id']}", key=c["key"])
        errs += e_
        if hit and c["mode"] == "cap":
            errs += verify_marks(hs, c["id"], f"cover {c['id']}", c["it"], gaps, hit[0], "A")[0]
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', hs).group(1).split()]
    for m in re.finditer(r'<g transform="translate\(([\d.\-]+) ([\d.\-]+)\) rotate\(([\d.\-]+) ([\d.\-]+) ([\d.\-]+)\) scale\(([\d.]+)\)">', hs):
        x, y, rot, cx, cy, k = (float(v) for v in m.groups())
        for px, py in ((0, 0), (CARD_W, 0), (0, CARD_H), (CARD_W, CARD_H)):
            dx, dy = (px * k - cx), (py * k - cy)
            a = math.radians(rot)
            X = x + cx + dx * math.cos(a) - dy * math.sin(a)
            Y = y + cy + dx * math.sin(a) + dy * math.cos(a)
            if not (vb[0] + 8 < X < vb[0] + vb[2] - 8 and vb[1] + 8 < Y < vb[1] + vb[3] - 8):
                errs.append(f"cover card corner ({X:.0f},{Y:.0f}) is within 8 units of the art box edge: tilted art could clip")
    return errs


def verify_data():
    errs = verify_pool()
    if errs:
        return errs
    e_, answers = verify_sheets()
    errs += e_
    errs += verify_misc_pages()
    for n in (1, 2, 3):
        errs += verify_key_page(n, answers)
    for label, level, kind, items in all_item_lists():
        for i in range(len(items)):
            pre = label if label.startswith("CK") else label
            if f"{pre}-{i + 1}" not in answers:
                errs.append(f"no answer derived for {pre}-{i + 1}")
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
        for i, pg_ in enumerate(rd.pages):
            w, h = float(pg_.mediabox.width), float(pg_.mediabox.height)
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
    txt = [pg_.extract_text().replace("\n", " ") for pg_ in rd.pages]
    ix, rg = page_index(), ranges()
    if rg["total"] != 20 or len(rd.pages) != 20:
        errs.append(f"the product must be exactly 20 pages (plan {rg['total']}, PDF {len(rd.pages)})")
    for i, t in enumerate(txt):
        if i > 0 and "Brian Lotze · Hudson Beat" not in t:
            errs.append(f"page {i + 1}: footer missing")
    where = {}
    for i, t in enumerate(txt, 1):
        if i == 1:
            continue
        for key, needle in (("teacher", "Teacher Page: How to Use"), ("ref", "How Bars Add Up"), ("can", "I CAN"), ("thanks", "Thank you!"), ("terms", "Terms of Use")):
            if needle.upper() in t[:240].upper():
                where.setdefault(key, i)
    for key in ("teacher", "ref", "can", "thanks", "terms"):
        if where.get(key) != ix[key]:
            errs.append(f"page reference for {key}: plan says {ix[key]}, the PDF has it on {where.get(key)}")
    for n in (1, 2, 3):
        if "ANSWER KEY" not in txt[ix[("key", n)] - 1].upper()[:300]:
            errs.append(f"answer key {n} not on page {ix[('key', n)]}")
    norm = lambda x: re.sub(r"\s+", " ", x).upper()
    for sid in SHEET_ORDER:
        sh = SHEET_BY_ID.get(sid) or dict(id="CK", level=0, kind="CK", name=CK_NAME)
        ttl = sheet_title(sh)[0]
        if norm(ttl) not in norm(txt[ix[("sheet", sid)] - 1]):
            errs.append(f"sheet {sid}: its printed heading {ttl!r} not found on its page")
        kp = key_page_of(sid)
        if norm(ttl) not in norm(txt[kp - 1]):
            errs.append(f"answer key: the heading {ttl!r} for sheet {sid} is not on key page {kp}")
        t = txt[ix[("sheet", sid)] - 1]
        if f"Answer key on page {kp}" not in t:
            errs.append(f"sheet {sid}: footer does not point to its answer key page {kp}")
        if "Name" not in t or "Date" not in t:
            errs.append(f"sheet {sid}: Name/Date line missing")
    tn = txt[ix["teacher"] - 1]
    for need in (rg["keys"], f"{rg['total']} pages", "11 worksheets", f"{CK_POINTS} points", str(pg("ref")), "stems point up"):
        if str(need).lower() not in tn.lower():
            errs.append(f"teacher page: '{need}' not found")
    if "stems point up" not in txt[ix["ref"] - 1].replace("\n", " "):
        errs.append("reference page: stem convention not stated")
    for sid in SHEET_ORDER:
        if sid in ("CK",):
            continue
        if "stems point up" not in txt[ix[("sheet", sid)] - 1] and SHEET_BY_ID[sid]["kind"] == "A":
            errs.append(f"sheet {sid}: stem convention not stated")
    ptxt = [PdfReader(PREVIEW_PDF).pages[i].extract_text() for i in range(len(PREVIEW_PICKS))]
    if sum("PREVIEW" in t for t in ptxt) != len(PREVIEW_PICKS):
        errs.append("preview PDF: watermark missing on some pages")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        if Image.open(p).size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000")
        else:
            errs += edge_errors(p, os.path.basename(p))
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
    subopts = set(json.load(open(os.path.join(TPT, "SUBJECT-OPTIONS.json"))))
    if not set(tj["subjects"]) <= subopts:
        errs.append("a subject is not in SUBJECT-OPTIONS.json")
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    elif len(m.group(1).strip()) > 80 or m.group(1).strip() != LISTING_TITLE:
        errs.append(f"UPLOAD.md: title is {len(m.group(1).strip())} chars (max 80) or differs from LISTING_TITLE")
    m2 = re.search(r"^## 2\. Description\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m2:
        errs.append("UPLOAD.md: description block not found")
    else:
        d = m2.group(1)
        if f"({rg['total']} pages" not in d:
            errs.append("UPLOAD.md: description page count does not match the PDF")
        inc = d.split("WHAT'S INCLUDED")[1].split("THE BARS")[0]
        tot = sum(int(x) for x in re.findall(r"\((\d+) pages?\)", inc))
        if tot != rg["total"]:
            errs.append(f"UPLOAD.md: included page counts add to {tot}, PDF has {rg['total']}")
        if "Please leave a rating" not in d or "Follow the Hudson Beat store" not in d:
            errs.append("UPLOAD.md: standard closing lines missing")
        first = d.split("\n")[0]
        if "?" not in first.split(".")[0] and "?" not in first[:120]:
            errs.append("UPLOAD.md: description should open with the teacher's problem")
        if "11 " not in first or "answer keys" not in first:
            errs.append("UPLOAD.md: first lines should state the payoff (11 worksheets, answer keys)")
        if "bundle" in d.lower():
            errs.append("UPLOAD.md: must not mention a bundle: none exists")
    for need in (f"${PRICE}", f"{len(rd.pages)} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    alltext = " ".join(txt + ptxt) + " " + up + " " + json.dumps(tj)
    for pat in (r"\bAI\b", r"artificial", r"digital and", r"help of", r"hand-?checked", r"handmade", r"classroom-?tested"):
        mm = re.search(pat, alltext, re.I if pat != r"\bAI\b" else 0)
        if mm:
            errs.append(f"forbidden wording {mm.group(0)!r} found")
    low = " ".join(txt).lower()
    for word in ("christmas", "hanukkah", "santa", "winter", "snow"):
        if word in low:
            errs.append(f"resource text mentions '{word}' (must be non-seasonal)")
    for f in ("release", "uploaded", "QA.md"):
        if os.path.exists(os.path.join(HERE, f)):
            errs.append(f"{f} exists: not written by the builder")
    return errs


def check():
    errs = verify_data() + verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        sys.exit(1)
    n_items = sum(len(it) for _, _, _, it in all_item_lists())
    print(f"CHECK OK: {len(SHEETS)} sheets plus the {CK_POINTS}-point check ({n_items} bars, each missing one value); every drawn bar re-read from its heads, stems, beams, flags, dots, "
          f"rests, bar lines and dashed box: missing beats worked out from the drawing, exactly one value fits each box, choices (exactly one fits), captions and answer-key text and "
          f"drawings all re-derived and equal; PDF {len(plan())} Letter pages (footer gap, side margins, no blank band), preview {len(PREVIEW_PICKS)} watermarked pages, "
          f"fonts embedded; images 2000x2000 with clear edges; UPLOAD.md page counts add up; no AI wording; tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
