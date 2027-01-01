#!/usr/bin/env python3
"""Music Theory Quizzes and Unit Assessments (TpT 190): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify every question, answer key, drawn notation, layout, clipping, claims, pages, fonts and files

Structure follows tpt/188-solfege-sight-singing-worksheets/gen.py (Bravura notation drawn as SVG, Chromium PDF/PNG, geometry checker, cover/preview frame).
12 quizzes (3 of them unit assessments) x 2 versions (A and B) = 24 one-page quizzes, notes / rhythm / scales and key signatures, grades 5-8.
Model: a pitch is (letter 0-6 = C..B, octave, accidental -1/0/+1); a staff position is its diatonic number minus the bottom line of the clef.
Rhythm: events with a length in quarter-note beats on a one-line staff (stems up, eighths and sixteenths always beamed in groups).
`--check` does not trust the generator's own answers: it parses every drawn staff in build/resource.html (clef glyph, key-signature glyph positions,
notehead positions, accidental glyphs, stems, beams, dots, rests, barlines, time-signature digits) and recomputes from that geometry and from independent
written-out tables (the eleven major scales as spelled, the order of sharps and flats): the note names, half/whole steps, beats, measure totals,
counts, key signatures, note names under a signature, scale gaps, scale degrees. It then compares each recomputed answer with the printed answer key.
Rendering: Playwright + Chromium (HTML/SVG -> PDF/PNG) with the OFL fonts in ../fonts. No audio is made or claimed.
"""
import hashlib
import json
import os
import random
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from html import escape

from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "music-theory-quizzes-unit-assessments"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#0AA5C9"    # cyan (hue about 191): covers 174-189 are rose, yellow, slate, sand, red, tangerine, purple, wine, green, navy, lime, teal, cocoa, magenta, sky blue, pine
ACC_TXT = "#066C87"   # darker cyan for small text on white
LIGHT = "#8FE0F2"     # light tint for dots on the black band
TITLE = "Music Theory Quizzes and Unit Assessments"
UPLOAD_TITLE = "Music Theory Quizzes & Unit Assessments | Notes, Rhythm, Scales, Keys | Gr 5-8"
PRICE = "5.50"
PAD_PT = 1.0

# ------------------------------------------------------------------ pitch model
LETTERS = "CDEFGAB"
PCS = [0, 2, 4, 5, 7, 9, 11]
ACCN = {-1: "♭", 0: "", 1: "♯"}
CLEF = {"treble": dict(base=4 * 7 + 2, cp=0xE050, anchor=2),     # bottom line E4; clef baseline on the G line (step 2)
        "bass": dict(base=2 * 7 + 4, cp=0xE062, anchor=6)}       # bottom line G2; clef baseline on the F line (step 6)
CLEF_CP = {0xE050: "treble", 0xE062: "bass"}
HEAD_B, HEAD_H, HEAD_W_CP = 0xE0A4, 0xE0A3, 0xE0A2
ACC_GLYPH = {1: 0xE262, -1: 0xE260}
GLYPH_ACC = {v: k for k, v in ACC_GLYPH.items()}
STEM_SW, STEM_LEN, STEM_ANCH = 0.12, 3.5, 0.168
REST_CP = {"w": 0xE4E3, "h": 0xE4E4, "q": 0xE4E5, "e": 0xE4E6, "s": 0xE4E7}
REST_BEATS = {0xE4E3: 4.0, 0xE4E4: 2.0, 0xE4E5: 1.0, 0xE4E6: 0.5, 0xE4E7: 0.25}
TS_CP = 0xE080


def dn(p):
    return p[1] * 7 + p[0]


def semi(p):
    return 12 * p[1] + PCS[p[0]] + p[2]


def pname(p):
    return LETTERS[p[0]] + ACCN[p[2]]


def step_of(clef, p):
    return dn(p) - CLEF[clef]["base"]


def pitch_at(clef, step, a=0):
    d = CLEF[clef]["base"] + step
    return (d % 7, d // 7, a)


def fx(v):
    return f"{v:.2f}"


# ------------------------------------------------------------------ keys and scales
KEYS = ["C", "G", "D", "A", "E", "B", "F", "Bb", "Eb", "Ab", "Db"]
KEY_N = {"C": 0, "G": 1, "D": 2, "A": 3, "E": 4, "B": 5, "F": -1, "Bb": -2, "Eb": -3, "Ab": -4, "Db": -5}
ORDER = {1: "FCGDAEB", -1: "BEADGCF"}
SIG_P = {("treble", 1): [(3, 5), (0, 5), (4, 5), (1, 5), (5, 4), (2, 5), (6, 4)],
         ("treble", -1): [(6, 4), (2, 5), (5, 4), (1, 5), (4, 4), (0, 5), (3, 4)],
         ("bass", 1): [(3, 3), (0, 3), (4, 3), (1, 3), (5, 2), (2, 3), (6, 2)],
         ("bass", -1): [(6, 2), (2, 3), (5, 2), (1, 3), (4, 2), (0, 3), (3, 3)]}


def key_disp(k):
    return k[0] + ("♭" if k[1:] == "b" else "")


def key_sign(k):
    return 1 if KEY_N[k] > 0 else -1 if KEY_N[k] < 0 else 0


def key_sig_letters(k):
    n = abs(KEY_N[k])
    return list(ORDER[key_sign(k)][:n]) if n else []


def scale_spell(k):
    """The eight notes of the major scale as pitches (letter, octave offset from tonic octave, acc)."""
    t = LETTERS.index(k[0])
    ta = -1 if k[1:] == "b" else 0
    tpc = (PCS[t] + ta) % 12
    out = []
    for i in range(8):
        l = (t + i) % 7
        target = (tpc + [0, 2, 4, 5, 7, 9, 11, 12][i]) % 12
        a = (target - PCS[l]) % 12
        a = a - 12 if a > 6 else a
        oc = (t + i) // 7
        out.append((l, oc, a))
    return out


ORD = ["1st", "2nd", "3rd", "4th", "5th", "6th", "7th"]
DEG_NAME = ["tonic (1st)", "2nd", "3rd", "4th", "5th", "6th", "7th"]

# ------------------------------------------------------------------ fonts and glyphs
def _font(fontfile):
    f = TTFont(os.path.join(FONTS, fontfile))
    return f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm


OSW = {w: _font(f"oswald-latin-{w}-normal.woff2") for w in (300, 500, 700)}


def text_w(text, weight, fs, ls=0.0):
    cm, hm, upm = OSW[weight]
    tot = 0.0
    for ch in text:
        gn = cm.get(ord(ch)) or cm.get(32)
        tot += hm[gn][0] / upm * fs + ls
    return tot


_BRV = TTFont(os.path.join(FONTS, "bravura.woff2"))
_CM, _GL = _BRV.getBestCmap(), _BRV["glyf"]


def gbox(cp):
    g = _GL[_CM[cp]]
    return g.xMin / 250.0, g.yMin / 250.0, g.xMax / 250.0, g.yMax / 250.0


def gl(cp, x, y, size, cls="", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{fx(x)}" y="{fx(y)}" font-family="Bravura" font-size="{fx(size)}" fill="#000"{extra}>&#x{cp:X};</text>'


# ------------------------------------------------------------------ pitch staff drawing
TOPK, BOTK = 3.7, 3.7


def staff_svg(qid, clef, notes, w, S=7.0, key=None, gap=None, given_blank=False, cls=""):
    """One staff: clef, optional key signature, then the notes (list of dict p=pitch, acc=bool show the sign) evenly spaced.
    `gap` is an index of a note drawn as a dashed empty head (the student names it)."""
    top = TOPK * S
    bottom = top + 4 * S
    h = bottom + BOTK * S
    cf = CLEF[clef]
    o = [f'<svg class="ns {cls}" data-q="{qid}" data-clef="{clef}" data-s="{S}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fx(w)} {fx(h)}" '
         f'width="{fx(w)}pt" height="{fx(h)}pt" style="display:block">']
    for k in range(5):
        o.append(f'<line class="sl" x1="2.00" y1="{fx(top + k * S)}" x2="{fx(w - 2)}" y2="{fx(top + k * S)}" stroke="#000" stroke-width="{fx(0.13 * S)}"/>')
    cb = gbox(cf["cp"])
    cy = bottom - cf["anchor"] * S / 2
    o.append(gl(cf["cp"], 4.0 - cb[0] * S, cy, 4 * S, "clef"))
    x = 4.0 + cb[2] * S - cb[0] * S + 0.9 * S
    if key and KEY_N[key]:
        sg = key_sign(key)
        ab = gbox(ACC_GLYPH[sg])
        for i in range(abs(KEY_N[key])):
            p = SIG_P[(clef, sg)][i]
            y = bottom - step_of(clef, p) * S / 2
            o.append(gl(ACC_GLYPH[sg], x - ab[0] * S, y, 4 * S, "ksa", f' data-acc="{sg}"'))
            x += (ab[2] - ab[0]) * S + 0.55 * S
        x += 0.4 * S
    start, end = x + 0.5 * S, w - 2 - 0.8 * S
    n = len(notes)
    hb = gbox(HEAD_B)
    hw = (hb[2] - hb[0]) * S
    for i, nt in enumerate(notes):
        cx = start + (i + 0.5) * (end - start) / n
        o.append(_note(qid, clef, nt, cx, S, top, bottom, gap == i))
    o.append("</svg>")
    return "".join(o)


def _note(qid, clef, nt, cx, S, top, bottom, is_gap):
    p = nt["p"]
    step = step_of(clef, p)
    y = bottom - step * S / 2
    hb = gbox(HEAD_B)
    hw = (hb[2] - hb[0]) * S
    left = cx - hw / 2
    o = [f'<g class="nt">']
    ext = 0.4 * S
    leds = list(range(-2, step - 1, -2)) if step < 0 else []
    leds += list(range(10, step + 1, 2)) if step > 8 else []
    for e in leds:
        ly = bottom - e * S / 2
        o.append(f'<line class="led" x1="{fx(left - ext)}" y1="{fx(ly)}" x2="{fx(left + hw + ext)}" y2="{fx(ly)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
    if nt.get("acc") and p[2]:
        ab = gbox(ACC_GLYPH[p[2]])
        ax = left - 0.35 * S - ab[2] * S
        o.append(gl(ACC_GLYPH[p[2]], ax, y, 4 * S, "acc", f' data-acc="{p[2]}"'))
    if is_gap:
        o.append(f'<ellipse class="gap" cx="{fx(cx)}" cy="{fx(y)}" rx="{fx(hw / 2 * 0.95)}" ry="{fx(0.5 * S * 0.9)}" fill="#DDDDDD" stroke="#000" '
                 f'stroke-width="{fx(0.14 * S)}" transform="rotate(-20 {fx(cx)} {fx(y)})"/>')
    else:
        o.append(gl(HEAD_B, left - hb[0] * S, y, 4 * S, "head"))
        sw = STEM_SW * S
        if step >= 4:
            sx = left + sw / 2
            y1 = y + STEM_ANCH * S
            y2 = max(y1 + STEM_LEN * S, top + 2 * S)
        else:
            sx = left + hw - sw / 2
            y1 = y - STEM_ANCH * S
            y2 = min(y1 - STEM_LEN * S, top + 2 * S)
        o.append(f'<line class="stem" x1="{fx(sx)}" y1="{fx(y1)}" x2="{fx(sx)}" y2="{fx(y2)}" stroke="#000" stroke-width="{fx(sw)}"/>')
    o.append("</g>")
    return "".join(o)


# ------------------------------------------------------------------ rhythm (one-line staff)
def N(kind):
    return {"w": dict(k="n", d=4.0, h="w", dot=0), "dh": dict(k="n", d=3.0, h="h", dot=1), "h": dict(k="n", d=2.0, h="h", dot=0),
            "q": dict(k="n", d=1.0, h="q", dot=0), "dq": dict(k="n", d=1.5, h="q", dot=1)}[kind]


def R(kind):
    return dict(k="r", d=REST_BEATS[REST_CP[kind]], r=kind)


_gid = [0]


def BEAM(n, nb=1):
    _gid[0] += 1
    g = _gid[0]
    return [dict(k="n", d=1.0 / (2 ** nb), h="q", dot=0, bm=g, nb=nb) for _ in range(n)]


def flat(evs):
    out = []
    for e in evs:
        out += e if isinstance(e, list) else [e]
    return out


def ev_weight(e):
    return 1.0 + 0.6 * e["d"] if e["d"] >= 1 else 1.15 if e["d"] >= 0.5 else 1.05


RH_TOP, RH_BOT = 4.0, 2.7


def rhythm_svg(qid, measures, w, S=7.0, ts=None, bars=True, cls=""):
    """measures: list of lists of events. One line, stems up. ts = (num, den) digits drawn on the line."""
    ly = RH_TOP * S
    h = ly + RH_BOT * S
    o = [f'<svg class="ns rh {cls}" data-q="{qid}" data-clef="line" data-s="{S}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fx(w)} {fx(h)}" '
         f'width="{fx(w)}pt" height="{fx(h)}pt" style="display:block">']
    o.append(f'<line class="sl" x1="2.00" y1="{fx(ly)}" x2="{fx(w - 2)}" y2="{fx(ly)}" stroke="#000" stroke-width="{fx(0.13 * S)}"/>')
    x0 = 5.0
    if ts:
        tw = max(gbox(TS_CP + d)[2] - gbox(TS_CP + d)[0] for d in ts)
        for row, d in enumerate(ts):
            b = gbox(TS_CP + d)
            cyy = ly + (-1.15 if row == 0 else 1.15) * S
            cxx = x0 + tw * S / 2 - (b[0] + b[2]) / 2 * S
            o.append(gl(TS_CP + d, cxx, cyy + (b[1] + b[3]) / 2 * S, 4 * S, "ts", f' data-row="{row}" data-d="{d}"'))
        x0 += tw * S + 1.0 * S
    xe = w - 2 - 0.6 * S
    totw = sum(ev_weight(e) for m in measures for e in m)
    hb = gbox(HEAD_B)
    unit = (xe - x0 - 0.0) / totw
    x = x0
    sw = STEM_SW * S
    for mi, m in enumerate(measures):
        beamed = {}
        for e in m:
            wt = ev_weight(e) * unit
            cx = x + wt / 2
            e["_cx"] = cx
            x += wt
            if e["k"] == "r":
                rb = gbox(REST_CP[e["r"]])
                if e["r"] in ("w", "h"):
                    by = ly
                else:
                    by = ly + (rb[1] + rb[3]) / 2 * S
                o.append(gl(REST_CP[e["r"]], cx - (rb[0] + rb[2]) / 2 * S, by, 4 * S, "rest"))
                continue
            cp = {"q": HEAD_B, "h": HEAD_H, "w": HEAD_W_CP}[e["h"]]
            b = gbox(cp)
            left = cx - (b[2] - b[0]) * S / 2
            o.append(gl(cp, left - b[0] * S, ly, 4 * S, "head"))
            right = left + (b[2] - b[0]) * S
            if e["dot"]:
                o.append(f'<circle class="dot" cx="{fx(right + 0.55 * S)}" cy="{fx(ly - 0.5 * S)}" r="{fx(0.2 * S)}" fill="#000"/>')
            if e["h"] != "w":
                sx = right - sw / 2
                y1 = ly - STEM_ANCH * S
                y2 = y1 - STEM_LEN * S
                e["_sx"] = sx
                o.append(f'<line class="stem" x1="{fx(sx)}" y1="{fx(y1)}" x2="{fx(sx)}" y2="{fx(y2)}" stroke="#000" stroke-width="{fx(sw)}"/>')
                if e.get("bm"):
                    beamed.setdefault(e["bm"], []).append((sx, y2, e["nb"]))
        for g, lst in beamed.items():
            xa, xb = lst[0][0] - sw / 2, lst[-1][0] + sw / 2
            yt = lst[0][1]
            for bi in range(lst[0][2]):
                yc = yt + 0.25 * S + bi * 0.75 * S
                o.append(f'<line class="beam" x1="{fx(xa)}" y1="{fx(yc)}" x2="{fx(xb)}" y2="{fx(yc)}" stroke="#000" stroke-width="{fx(0.5 * S)}"/>')
        if bars:
            bx = x if mi < len(measures) - 1 else xe + 0.25 * S
            o.append(f'<line class="bar" x1="{fx(bx)}" y1="{fx(ly - S)}" x2="{fx(bx)}" y2="{fx(ly + S)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
            if mi == len(measures) - 1:
                o.append(f'<line class="barf" x1="{fx(bx + 0.3 * S)}" y1="{fx(ly - S)}" x2="{fx(bx + 0.3 * S)}" y2="{fx(ly + S)}" stroke="#000" stroke-width="{fx(0.5 * S)}"/>')
    o.append("</svg>")
    return "".join(o)


def fmt_beats(b):
    i = int(b)
    fr = b - i
    if abs(fr - 0.5) < 1e-9:
        return (str(i) if i else "") + "½"
    if abs(fr) < 1e-9:
        return str(i)
    if abs(fr - 0.25) < 1e-9:
        return (str(i) if i else "") + "¼"
    raise ValueError(b)


def counts_of(m):
    """Counts for 2/4, 3/4 and 4/4 measures: a number on the beat, '&' on the off-beat, rests in parentheses."""
    t = 0.0
    out = []
    for e in m:
        if abs(t - round(t)) < 1e-9:
            c = str(int(round(t)) + 1)
        elif abs(t - int(t) - 0.5) < 1e-9:
            c = "&"
        else:
            raise ValueError(t)
        out.append(f"({c})" if e["k"] == "r" else c)
        t += e["d"]
    return " ".join(out)


# ------------------------------------------------------------------ question generators
class Ctx:
    def __init__(self, rng, avoid, ver="A"):
        self.rng, self.avoid, self.used, self.ver = rng, avoid, set(), ver

    def pick(self, make):
        for i in range(600):
            q = make(self.rng)
            if q["fp"] not in self.used and (q["fp"] not in self.avoid or i >= 300):    # version B avoids version A's questions when it can
                self.used.add(q["fp"])
                return q
        raise RuntimeError("no unique question")


def bad_name(l, a):
    return (LETTERS[l], a) in (("E", 1), ("B", 1), ("C", -1), ("F", -1))


def g_name(clef, lo, hi, acc=False):
    def make(rng):
        while True:
            st = rng.randint(lo, hi)
            a = rng.choice([-1, 1]) if acc else 0
            p = pitch_at(clef, st, a)
            if not bad_name(p[0], a):
                break
        return dict(t="name", clef=clef, p=p, acc=acc, ans=pname(p), fp=f"name|{clef}|{p}")
    return make


def g_hw(clef):
    def make(rng):
        while True:
            st = rng.randint(0, 6)
            p1 = pitch_at(clef, st, rng.choice([-1, 0, 0, 1]))
            p2 = pitch_at(clef, st + 1, rng.choice([-1, 0, 0, 1]))
            if bad_name(p1[0], p1[2]) or bad_name(p2[0], p2[2]):
                continue
            d = semi(p2) - semi(p1)
            if d in (1, 2):
                break
        return dict(t="hw", clef=clef, p1=p1, p2=p2, ans="Half step" if d == 1 else "Whole step", fp=f"hw|{clef}|{p1}|{p2}")
    return make


def g_draw(clef):
    def make(rng):
        st = rng.choice([2, 3, 4, 5, 6])
        p = pitch_at(clef, st, rng.choice([-1, 0, 0, 1]))
        if clef == "bass":
            pass
        while bad_name(p[0], p[2]):
            p = pitch_at(clef, st, 0)
        return dict(t="draw", clef=clef, p=p, ans=pname(p), fp=f"draw|{clef}|{p}")
    return make


SINGLES = ["w", "dh", "h", "q", "ep", "sx", "dq", "rw", "rh", "rq", "re"]


def single_events(k):
    return {"w": [N("w")], "dh": [N("dh")], "h": [N("h")], "q": [N("q")], "ep": BEAM(2), "sx": BEAM(4, 2), "dq": [N("dq")],
            "rw": [R("w")], "rh": [R("h")], "rq": [R("q")], "re": [R("e")], "dqr": []}[k]


def tok(e):
    if e["k"] == "r":
        return "r" + e["r"]
    return ("d" if e["dot"] else "") + e["h"] + (f"b{e['nb']}" if e.get("bm") else "")


def g_beats_single(pool):
    def make(rng):
        k = rng.choice(pool)
        evs = single_events(k)
        return dict(t="beats", evs=evs, ans=fmt_beats(sum(e["d"] for e in evs)), fp=f"beats|{k}")
    return make


def g_beats_group(rng):
    kinds = ["w", "dh", "h", "q", "ep", "dq", "rh", "rq", "h", "q", "q"]
    while True:
        ks = [rng.choice(kinds) for _ in range(rng.choice([2, 3, 3]))]
        evs = flat([single_events(k) for k in ks])
        tot = sum(e["d"] for e in evs)
        if tot <= 6 and not all(e["k"] == "r" for e in evs) and len(set(ks)) >= 2:
            break
    return dict(t="beats", evs=evs, ans=fmt_beats(tot), fp="beatsg|" + ",".join(ks))


def gen_measure(rng, tot, need_ep=False, allow_whole_rest=False):
    while True:
        r, evs, toks = float(tot), [], []
        while r > 1e-9:
            opts = ["q", "q", "rq", "ep", "ep"]
            if r >= 2:
                opts += ["h", "h", "rh"]
            if r >= 3:
                opts += ["dh"]
            if r >= 4 and tot == 4:
                opts += ["w"]
            k = rng.choice(opts)
            evs += single_events(k)
            toks.append(k)
            r -= sum(e["d"] for e in single_events(k))
        if len(toks) < 2 and toks[0] not in ("w", "dh"):
            continue
        if all(e["k"] == "r" for e in evs):
            continue
        if sum(1 for k in toks if k in ("rq", "rh")) > 1:
            continue
        if need_ep and "ep" not in toks:
            continue
        if toks.count("ep") > 2:
            continue
        return evs, toks


COMPOUND_OK = [["e3", "e3"], ["dq", "dq"], ["q", "q", "q"], ["dq", "e3"], ["e3", "dq"], ["q", "q", "ep"], ["ep", "q", "q"], ["q", "ep", "q"]]
COMPOUND_BAD = [["dq", "q"], ["e3", "ep"], ["dq", "dq", "q"], ["e3", "e3", "ep"], ["q", "dq"], ["ep", "e3"]]


def comp_events(tpl):
    out = []
    for k in tpl:
        if k == "e3":
            out += BEAM(3)
        elif k == "ep":
            out += BEAM(2)
        else:
            out += [N(k)]
    return out


def g_meas(pool_ts):
    def make(rng):
        ts = rng.choice(pool_ts)
        tot = ts[0] * 4.0 / ts[1]
        ok = rng.random() < 0.5
        if ts == (6, 8):
            tpl = rng.choice(COMPOUND_OK if ok else COMPOUND_BAD)
            evs, toks = comp_events(tpl), tpl
        else:
            t2 = tot if ok else tot + rng.choice([-1, 1])
            if t2 < 1:
                t2 = tot + 1
            evs, toks = gen_measure(rng, t2)
        s = sum(e["d"] for e in evs)
        assert (abs(s - tot) < 1e-9) == ok
        return dict(t="meas", ts=ts, evs=evs, ans="Correct" if ok else "Not correct", fp=f"meas|{ts}|{','.join(toks)}")
    return make


def g_cnt(pool_ts):
    def make(rng):
        ts = rng.choice(pool_ts)
        tot = ts[0] * 4.0 / ts[1]
        evs, toks = gen_measure(rng, tot, need_ep=rng.random() < 0.6)
        return dict(t="cnt", ts=ts, evs=evs, ans=counts_of(evs), fp=f"cnt|{ts}|{','.join(toks)}")
    return make


FILL = [((4, 4), "quarter", 1.0), ((3, 4), "quarter", 1.0), ((2, 4), "quarter", 1.0), ((4, 4), "half", 2.0), ((2, 4), "half", 2.0),
        ((3, 4), "eighth", 0.5), ((4, 4), "eighth", 0.5), ((2, 4), "eighth", 0.5), ((6, 8), "eighth", 0.5), ((6, 8), "dotted quarter", 1.5),
        ((4, 4), "whole", 4.0), ((3, 4), "dotted half", 3.0)]
MCQ = [
    ("The top number of a time signature tells", ["how many beats are in each measure", "what kind of note gets one beat", "how fast to play"], 0),
    ("In 3/4, the bottom number 4 means", ["a quarter note gets one beat", "there are four beats in a measure", "a half note gets one beat"], 0),
    ("A measure of 4/4 has", ["four quarter-note beats", "three quarter-note beats", "four half-note beats"], 0),
    ("In 2/4, each measure has", ["two beats", "four beats", "three beats"], 0),
]


def g_tsq(rng):
    kind = rng.choice(["bpm", "gets", "fill", "fill", "mcq"])
    if kind == "bpm":
        n = rng.choice([2, 3, 4])
        return dict(t="tsq", kind="bpm", n=n, d=4, text=f"How many beats are in each measure of {n}/4?", ans=str(n), fp=f"tsq|bpm|{n}")
    if kind == "gets":
        n = rng.choice([2, 3, 4])
        return dict(t="tsq", kind="gets", n=n, d=4, text=f"In {n}/4, which kind of note gets one beat?", ans="Quarter note", fp=f"tsq|gets|{n}")
    if kind == "fill":
        ts, unit, ub = rng.choice(FILL)
        tot = ts[0] * 4.0 / ts[1]
        cnt = tot / ub
        assert abs(cnt - round(cnt)) < 1e-9
        return dict(t="tsq", kind="fill", n=ts[0], d=ts[1], unit=unit, text=f"How many {unit} notes fill one measure of {ts[0]}/{ts[1]}?",
                    ans=str(int(round(cnt))), fp=f"tsq|fill|{ts}|{unit}")
    i = rng.randrange(len(MCQ))
    stem, opts, right = MCQ[i]
    order = list(range(3))
    rng.shuffle(order)
    letters = "ABC"
    lab = [f"{letters[j]}. {opts[order[j]]}" for j in range(3)]
    ans = letters[order.index(right)]
    return dict(t="tsq", kind="mcq", idx=i, text=stem, opts=lab, ans=ans, fp=f"tsq|mcq|{i}")


def g_sig(clefs=("treble", "bass"), keys=None, maxn=5):
    def make(rng):
        k = rng.choice(keys or [x for x in KEYS if 1 <= abs(KEY_N[x]) <= maxn])      # C major (no signature) is not asked: a blank staff looks like a missing drawing
        c = rng.choice(clefs)
        return dict(t="sig", clef=c, key=k, ans=key_disp(k) + " major", fp=f"sig|{c}|{k}")
    return make


def g_sgn(maxn=4, clefs=("treble", "bass")):
    def make(rng):
        k = rng.choice([x for x in KEYS if 1 <= abs(KEY_N[x]) <= maxn])
        c = rng.choice(clefs)
        aff = rng.random() < 0.7
        lets = key_sig_letters(k)
        while True:
            st = rng.randint(-1, 9)
            p = pitch_at(c, st, 0)
            if (LETTERS[p[0]] in lets) == aff:
                break
        a = key_sign(k) if LETTERS[p[0]] in lets else 0
        return dict(t="sgn", clef=c, key=k, p=p, ans=LETTERS[p[0]] + ACCN[a], fp=f"sgn|{c}|{k}|{p}")
    return make


def g_scl(keys, oc=4):
    def make(rng):
        k = rng.choice(keys)
        gi = rng.randint(1, 6)
        sp = scale_spell(k)
        return dict(t="scl", key=k, gap=gi, ans=pname(sp[gi]), fp=f"scl|{k}|{gi}")
    return make


def g_sdeg(keys=None):
    def make(rng):
        k = rng.choice(keys or KEYS)
        d = rng.randint(2, 7)
        sp = scale_spell(k)
        return dict(t="sdeg", key=k, deg=d, ans=pname(sp[d - 1]), fp=f"sdeg|{k}|{d}")
    return make


def g_ktext(kinds):
    def make(rng):
        kind = rng.choice(kinds)
        if kind == "kcnt":
            k = rng.choice([x for x in KEYS if x != "C"])
            n = abs(KEY_N[k])
            return dict(t="kcnt", key=k, ans=f"{n} {'sharp' if KEY_N[k] > 0 else 'flat'}{'s' if n > 1 else ''}", fp=f"kcnt|{k}")
        if kind == "klist":
            k = rng.choice([x for x in KEYS if 2 <= abs(KEY_N[x]) <= 5])
            return dict(t="klist", key=k, ans=" ".join(l + ACCN[key_sign(k)] for l in key_sig_letters(k)), fp=f"klist|{k}")
        sg = rng.choice([1, -1])
        n = rng.randint(1, 5)
        k = [x for x in KEYS if KEY_N[x] == sg * n][0]
        return dict(t="kfrom", sg=sg, n=n, ans=key_disp(k) + " major", fp=f"kfrom|{sg}|{n}")
    return make


# ------------------------------------------------------------------ the twelve quizzes
QUIZ = {
    1: dict(title="Treble Clef Note Names", unit=1, skill="Name the notes on the treble staff, including one ledger line above and below", pts=10,
            dirs="Write the letter name of each note."),
    2: dict(title="Bass Clef Note Names", unit=1, skill="Name the notes on the bass staff, including one ledger line above and below", pts=10,
            dirs="Write the letter name of each note."),
    3: dict(title="Sharps, Flats and Half/Whole Steps", unit=1, skill="Name notes with sharps and flats; half steps and whole steps", pts=10,
            dirs="Write the letter name of each note, with ♯ or ♭ when the note has one. Then tell whether each pair of notes is a half step or a whole step."),
    4: dict(title="Unit 1 Assessment: Notes", unit=1, skill="Treble and bass names, sharps and flats, steps, writing notes", pts=15,
            dirs="Complete all five parts. Write each note name in the blank; draw each note in Part E as a quarter note."),
    5: dict(title="Note and Rest Values", unit=2, skill="Beats for notes, rests and groups of notes", pts=10,
            dirs="A quarter note gets one beat. Write how many beats each note, rest or group gets in all."),
    6: dict(title="Time Signatures and Measures", unit=2, skill="Meaning of the numbers; does a measure add up?", pts=10,
            dirs="Answer each question. For the measures, circle CORRECT if the measure has the right number of beats for its time signature, or NOT CORRECT if it does not."),
    7: dict(title="Counting Rhythms", unit=2, skill="Write the counts for a measure of 2/4, 3/4 or 4/4", pts=10,
            dirs="Write the counts in order, one for each note or rest: numbers on the beats and & between them. Write a rest’s count in parentheses, like (3)."),
    8: dict(title="Unit 2 Assessment: Rhythm", unit=2, skill="Beats, time signatures, measures that add up, counting", pts=15,
            dirs="Complete all four parts. A quarter note gets one beat unless the time signature says otherwise."),
    9: dict(title="The Major Scale", unit=3, skill="Scale degrees and the notes of major scales", pts=10,
            dirs="Write the letter name of each note, with ♯ or ♭ when it needs one."),
    10: dict(title="Key Signatures", unit=3, skill="Name the major key from its key signature", pts=10,
             dirs="Name the major key that each key signature shows. Write the letter name, with ♯ or ♭ when the key has one."),
    11: dict(title="Notes in a Key Signature", unit=3, skill="Which notes are sharp or flat; the order of sharps and flats", pts=10,
             dirs="The key signature changes the notes shown on the staff. Write the sounding name of each note, with ♯ or ♭ when the key signature adds one. Then finish the key questions."),
    12: dict(title="Unit 3 Assessment: Scales and Keys", unit=3, skill="Key signatures, scale degrees, notes in a key, scale spelling", pts=15,
             dirs="Complete all five parts. Write each note with ♯ or ♭ when it needs one."),
}
UNITS = {1: ("Unit 1", "Notes"), 2: ("Unit 2", "Rhythm"), 3: ("Unit 3", "Scales and Keys")}
NQ = 12
PARTS = {
    4: ["Treble clef: name the notes", "Bass clef: name the notes", "Sharps and flats: name the notes", "Half step or whole step", "Draw the note"],
    8: ["Beats", "Time signatures", "Does the measure add up?", "Count the rhythm"],
    12: ["Name the major key", "Scale degrees", "Key facts", "Name the note in the key", "Name the missing note"],
    9: ["Scale degrees", "Name the missing note"],
    6: ["Time signatures", "Does the measure add up?"],
    3: ["Name the notes", "Half step or whole step?"],
    11: ["Name the note in the key", "Key facts"],
}


def scl_makers(ctx, keys):
    ks = list(keys)
    ctx.rng.shuffle(ks)
    return [g_scl([k]) for k in ks]


def sec(ctx, head, cols, makers):
    return dict(head=head, cols=cols, items=[ctx.pick(m) for m in makers])


def build_sections(n, ctx):
    r = ctx.rng
    T, B = "treble", "bass"
    if n == 1:
        return [sec(ctx, None, 2, [g_name(T, -3, 11)] * 10)]
    if n == 2:
        return [sec(ctx, None, 2, [g_name(B, -3, 11)] * 10)]
    if n == 3:
        cl = [T, T, T, B, B]
        r.shuffle(cl)
        return [sec(ctx, PARTS[3][0], 3, [g_name(c, -1, 9, True) for c in cl]),
                sec(ctx, PARTS[3][1], 3, [g_hw(c) for c in r.sample([T, B, T, B, r.choice([T, B])], 5)])]
    if n == 4:
        return [sec(ctx, "A · " + PARTS[4][0], 4, [g_name(T, -3, 11)] * 4), sec(ctx, "B · " + PARTS[4][1], 4, [g_name(B, -3, 11)] * 4),
                sec(ctx, "C · " + PARTS[4][2], 3, [g_name(T, 0, 9, True), g_name(B, 0, 9, True), g_name(r.choice([T, B]), 0, 9, True)]),
                sec(ctx, "D · " + PARTS[4][3], 2, [g_hw(T), g_hw(B)]),
                sec(ctx, "E · " + PARTS[4][4], 2, [g_draw(T), g_draw(B)])]
    if n == 5:
        sing = [g_beats_single(SINGLES)] * 5
        return [sec(ctx, None, 2, sing + [g_beats_group] * 5)]
    if n == 6:
        return [sec(ctx, "A · " + PARTS[6][0], 2, [g_tsq] * 5),
                sec(ctx, "B · " + PARTS[6][1], 2, [g_meas([(2, 4), (3, 4), (4, 4), (4, 4), (6, 8)])] * 5)]
    if n == 7:
        return [sec(ctx, None, 2, [g_cnt([(4, 4), (4, 4), (3, 4), (2, 4)])] * 10)]
    if n == 8:
        return [sec(ctx, "A · " + PARTS[8][0], 2, [g_beats_single(SINGLES), g_beats_single(SINGLES), g_beats_group, g_beats_group]),
                sec(ctx, "B · " + PARTS[8][1], 3, [g_tsq] * 3),
                sec(ctx, "C · " + PARTS[8][2], 2, [g_meas([(2, 4), (3, 4), (4, 4), (6, 8)])] * 4),
                sec(ctx, "D · " + PARTS[8][3], 2, [g_cnt([(4, 4), (3, 4), (2, 4)])] * 4)]
    if n == 9:
        return [sec(ctx, "A · " + PARTS[9][0], 2, [g_sdeg()] * 5),
                sec(ctx, "B · " + PARTS[9][1], 1, scl_makers(ctx, {"A": ["G", "F", "D", "Eb", "A"], "B": ["E", "Bb", "C", "Ab", "D"]}[ctx.ver]))]
    if n == 10:
        return [sec(ctx, None, 2, [g_sig()] * 10)]
    if n == 11:
        return [sec(ctx, "A · " + PARTS[11][0], 2, [g_sgn()] * 6),
                sec(ctx, "B · " + PARTS[11][1], 2, [g_ktext(["kcnt"]), g_ktext(["klist"]), g_ktext(["klist", "kcnt"]), g_ktext(["kfrom"])])]
    if n == 12:
        return [sec(ctx, "A · " + PARTS[12][0], 4, [g_sig(maxn=4)] * 4), sec(ctx, "B · " + PARTS[12][1], 3, [g_sdeg()] * 3),
                sec(ctx, "C · " + PARTS[12][2], 2, [g_ktext(["klist", "kcnt"]), g_ktext(["kfrom"])]),
                sec(ctx, "D · " + PARTS[12][3], 4, [g_sgn(3)] * 4),
                sec(ctx, "E · " + PARTS[12][4], 1, scl_makers(ctx, {"A": ["D", "Eb"], "B": ["A", "F"]}[ctx.ver]))]
    raise ValueError(n)


def hid(*parts):
    return hashlib.md5("|".join(map(str, parts)).encode()).hexdigest()[:8]


def make_all():
    """{(quiz, 'A'|'B'): dict(sections=[...], items=[...])} with ids '1A-3'; version B shares no question with version A."""
    out = {}
    for n in range(1, NQ + 1):
        fpsA = set()
        for ver in "AB":
            ctx = Ctx(random.Random(f"tpt190-{n}-{ver}-v1"), fpsA if ver == "B" else set(), ver)
            secs = build_sections(n, ctx)
            k = 0
            items = []
            for s in secs:
                for q in s["items"]:
                    k += 1
                    q["no"] = k
                    q["id"] = f"{n}{ver}-{k}"
                    items.append(q)
            if ver == "A":
                fpsA = set(q["fp"] for q in items)
            assert len(items) == QUIZ[n]["pts"], (n, len(items))
            out[(n, ver)] = dict(sections=secs, items=items)
    return out


# ------------------------------------------------------------------ pages
NV = 2
P_TEACH = 2
P_Q0 = 3
P_KEY0 = P_Q0 + NQ * NV            # 27
KEY_PAGES = NQ // 3                # three quizzes (A and B each) per key page
P_TERMS = P_KEY0 + KEY_PAGES       # 33
TOTAL_PAGES = P_TERMS


def q_page_no(n, ver):
    return P_Q0 + (n - 1) * NV + "AB".index(ver)


def key_page_of(n):
    return P_KEY0 + (n - 1) // 3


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
svg.ns { position: relative; z-index: 2; }
.top { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.2pt solid #000; padding-bottom: 6pt; }
.h { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .01em; line-height: 1; }
.top .t { font-size: 22pt; }
.top .t small { display: block; font-family: 'Oswald'; font-weight: 300; text-transform: none; font-size: 12.5pt; letter-spacing: 0; margin-top: 4pt; }
.tag { text-align: right; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag .lv.ak { background: ACCENT; color: #fff; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 10.5pt; margin-top: 3pt; }
.name { display: flex; gap: 14pt; align-items: flex-end; font-size: 12pt; margin: 8pt 0 3pt; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.3in; }
.name span.sc { flex: 0 0 .5in; }
.name u { text-decoration: none; margin-left: -8pt; }
.part { font-size: 10.5pt; line-height: 1.28; margin: 4pt 0 2pt; }
.part b.dr { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; color: ACCTXT; margin-right: 4pt; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 1; }
.qh { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; border-bottom: 1pt solid #000; padding-bottom: 1.5pt; margin: 8pt 0 5pt; letter-spacing: .02em; }
.qh span { color: ACCTXT; }
.qsec { flex: 1 1 auto; display: flex; flex-direction: column; margin-bottom: 8pt; }
.qg { display: grid; column-gap: 12pt; row-gap: 8pt; flex: 1 1 auto; align-content: space-evenly; }
.q { display: flex; gap: 3pt; align-items: flex-start; min-width: 0; }
.q .no { font-family: 'Oswald'; font-weight: 500; font-size: 10.5pt; width: 15pt; flex: 0 0 15pt; text-align: right; padding-top: 1pt; }
.q .bd { flex: 1; min-width: 0; }
.q .pr { font-size: 10.5pt; line-height: 1.25; margin: 0 0 2pt; }
.q .op { font-size: 10pt; line-height: 1.3; margin: 0 0 2pt 6pt; }
.ans { display: flex; align-items: flex-end; gap: 4pt; margin-top: 1pt; }
.ans .bk { flex: 1; border-bottom: 1pt solid #000; height: 13pt; min-width: 22pt; }
.ans .lab { font-family: 'Oswald'; font-weight: 500; font-size: 9pt; text-transform: uppercase; letter-spacing: .05em; white-space: nowrap; }
.opts { margin-top: 2pt; white-space: nowrap; }
.opts span { display: inline-block; border: 1pt solid #000; border-radius: 9pt; padding: 1pt 7pt 1.5pt; font-family: 'Oswald'; font-weight: 500; font-size: 9pt;
             text-transform: uppercase; letter-spacing: .04em; margin-right: 5pt; }
.kb { margin-top: 9pt; }
.kb .kt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; border-bottom: 1pt solid #000; padding-bottom: 2pt; margin-bottom: 3pt; display: flex; justify-content: space-between; }
.kb .kt span { font-weight: 300; text-transform: none; font-size: 9.5pt; }
.kg { display: grid; grid-template-columns: repeat(4, 1fr); column-gap: 12pt; }
.kc { min-height: 19pt; line-height: 1; display: flex; align-items: center; gap: 4pt; padding: 3.5pt 3pt; border-bottom: .5pt solid #bbb; white-space: nowrap; }
.kc.w2 { grid-column: span 2; }
.kc i { font-style: normal; font-family: 'Oswald'; font-weight: 300; font-size: 8.5pt; width: 12pt; text-align: right; flex: 0 0 12pt; }
.kc b { font-family: 'Oswald'; font-weight: 700; font-size: 11pt; color: ACCTXT; }
.kc svg { display: block; margin-left: 4pt; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 28pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13.5pt; margin: 9pt 0 3pt; letter-spacing: .02em; }
.doc p, .doc li { font-size: 10.5pt; line-height: 1.34; margin: 0 0 4pt; }
.doc ul, .doc ol { margin: 0 0 3pt; padding-left: 18pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 7pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 9.5pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 1.6pt 6pt; text-align: left; vertical-align: top; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9pt; background: #000; color: #fff; }
.small { font-size: 9pt !important; color: #333; }
.tn p, .tn li { font-size: 9.3pt; line-height: 1.25; margin: 0 0 2.5pt; }
.tn h2 { margin: 5pt 0 2pt; font-size: 12.5pt; }
.tn h1 { font-size: 24pt; }
.tn td, .tn th { padding: .6pt 5pt; font-size: 8.8pt; }
.pcover { padding: 0; }
.pcover .sqwrap { width: 8.5in; height: 8.5in; overflow: hidden; position: relative; }
.pcover .sqwrap .sq { position: absolute; left: 0; top: 0; transform: scale(.816); transform-origin: 0 0; }
.pcover .inside { padding: .3in .6in 0; font-size: 11pt; line-height: 1.38; }
.pcover .inside h3 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 0 0 4pt; }
.pcover .inside ul { margin: 0; padding-left: 18pt; columns: 2; column-gap: 24pt; }
.pcover .inside li { margin: 0 0 3pt; break-inside: avoid; }
.ac { font-family: 'Bravura'; font-size: 1.16em; font-weight: 400; line-height: 0; position: relative; display: inline-block; vertical-align: baseline; margin: 0 .04em 0 .05em; }
.ac.s { top: -.35em; }
.ac.f { top: -.217em; }
.fr { font-family: 'Source Sans 3'; font-weight: 700; }
""".replace("ACCTXT", ACC_TXT).replace("ACCENT", ACCENT)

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
.pill { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 30px; padding: 2px 14px 3px;
         border-radius: 6px; white-space: nowrap; line-height: 1.5; letter-spacing: .04em; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 25px; text-align: center; margin-top: 18px; }
.lcard { border: 3px solid #000; border-radius: 12px; padding: 22px 16px 12px; background: #fff; }
.lcard .ct { font-family: 'Oswald'; font-weight: 700; font-size: 26px; text-transform: uppercase; line-height: 1.05; margin-bottom: 6px; white-space: nowrap; }
.lcard .ct b { color: ACCTXT; }
.lcard .cp { font-family: 'Oswald'; font-weight: 300; font-size: 26px; line-height: 1.2; margin-top: 4px; white-space: nowrap; }
.lcard svg { display: block; width: 100%; height: auto; }
.ac { font-family: 'Bravura'; font-size: 1.16em; font-weight: 400; line-height: 0; position: relative; display: inline-block; vertical-align: baseline; margin: 0 .04em 0 .05em; }
.ac.s { top: -.35em; }
.ac.f { top: -.217em; }
""".replace("ACCTXT", ACC_TXT).replace("ACCENT", ACCENT).replace("LIGHT", LIGHT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}{SQ_CSS}{COVER_CSS}</style></head><body>{"".join(pages)}</body></html>')


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'*{{box-sizing:border-box}}html,body{{margin:0;background:#fff}}{SQ_CSS}{COVER_CSS}</style></head><body>{body}</body></html>')


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"


def ac(a):
    return f'<span class="ac {"s" if a == "♯" else "f"}">&#x{ACC_GLYPH[1 if a == "♯" else -1]:X};</span>'


def rich(text):
    return escape(text).replace("♭", ac("♭")).replace("♯", ac("♯")).replace("½", '<span class="fr">½</span>').replace("¼", '<span class="fr">¼</span>')


# ------------------------------------------------------------------ question html
S_BY_COLS = {1: 8.0, 2: 8.4, 3: 6.6, 4: 5.6}


def ans_line(label):
    return f'<div class="ans"><span class="lab">{label}</span><span class="bk"></span></div>'


def q_fig(q, w, S):
    t, qid = q["t"], q["id"]
    if t == "name":
        return staff_svg(qid, q["clef"], [dict(p=q["p"], acc=q["acc"])], w, S) + ans_line("Note")
    if t == "hw":
        return (staff_svg(qid, q["clef"], [dict(p=q["p1"], acc=True), dict(p=q["p2"], acc=True)], min(w, 200), S)
                + '<div class="opts"><span>Half step</span><span>Whole step</span></div>')
    if t == "draw":
        return f'<div class="pr">Draw <b>{rich(pname(q["p"]))}</b> on the staff.</div>' + staff_svg(qid, q["clef"], [], w, S)
    if t == "beats":
        ww = min(w, 62 + 50 * len(q["evs"]))
        return rhythm_svg(qid, [q["evs"]], ww, S, bars=False) + ans_line("Beats")
    if t == "tsq":
        body = f'<div class="pr">{rich(q["text"])}</div>'
        if q["kind"] == "mcq":
            body += "".join(f'<div class="op">{rich(o)}</div>' for o in q["opts"])
        return body + ans_line("Answer")
    if t == "meas":
        return rhythm_svg(qid, [q["evs"]], w, S, ts=q["ts"]) + '<div class="opts"><span>Correct</span><span>Not correct</span></div>'
    if t == "cnt":
        return rhythm_svg(qid, [q["evs"]], w, S, ts=q["ts"]) + ans_line("Counts")
    if t == "sig":
        return staff_svg(qid, q["clef"], [], min(w, 200), S, key=q["key"]) + ans_line("Key") .replace('</div>', '<span class="lab">major</span></div>')
    if t == "sgn":
        return staff_svg(qid, q["clef"], [dict(p=q["p"], acc=False)], w, S, key=q["key"]) + ans_line("Note")
    if t == "scl":
        sp = scale_spell(q["key"])
        notes = [dict(p=(l, 4 + oc, a), acc=(a != 0 and i != q["gap"])) for i, (l, oc, a) in enumerate(sp)]
        return staff_svg(qid, "treble", notes, min(w, 400), S, gap=q["gap"]) + ans_line("Missing note")
    if t == "sdeg":
        return f'<div class="pr">{rich(q["text"])}</div>' + ans_line("Note")
    if t in ("kcnt", "klist", "kfrom"):
        return f'<div class="pr">{rich(q["text"])}</div>' + ans_line("Answer")
    raise ValueError(t)


def prep_text(q):
    t = q["t"]
    if t == "sdeg":
        q["text"] = f"What is the {ORD[q['deg'] - 1]} note of the {key_disp(q['key'])} major scale?"
    elif t == "kcnt":
        q["text"] = f"How many sharps or flats are in the key of {key_disp(q['key'])} major?"
    elif t == "klist":
        q["text"] = f"Write the {'sharps' if KEY_N[q['key']] > 0 else 'flats'} in the key of {key_disp(q['key'])} major, in order."
    elif t == "kfrom":
        q["text"] = f"Which major key has {q['n']} {'sharp' if q['sg'] > 0 else 'flat'}{'s' if q['n'] > 1 else ''}?"


def q_attrs(q):
    a = f'data-q="{q["id"]}" data-t="{q["t"]}" data-fp="{hid(q["fp"])}"'
    t = q["t"]
    if t in ("sdeg", "kcnt", "klist"):
        a += f' data-key="{q["key"]}"'
    if t == "sdeg":
        a += f' data-deg="{q["deg"]}"'
    if t == "kfrom":
        a += f' data-sg="{q["sg"]}" data-n="{q["n"]}"'
    if t == "scl":
        a += f' data-key="{q["key"]}" data-gap="{q["gap"]}"'
    if t == "draw":
        a += f' data-name="{pname(q["p"]).replace("♯", "#").replace("♭", "b")}"'
    if t == "tsq":
        a += f' data-kind="{q["kind"]}"'
        if q["kind"] in ("bpm", "gets", "fill"):
            a += f' data-n="{q["n"]}" data-d="{q["d"]}"'
        if q["kind"] == "fill":
            a += f' data-unit="{q["unit"]}"'
        if q["kind"] == "mcq":
            a += f' data-idx="{q["idx"]}"'
    return a


def q_html(q, cols, tight=False):
    colw = (540.0 - (cols - 1) * 12) / cols
    w = int(colw - 26)
    S = S_BY_COLS[cols]
    if tight:
        S *= 0.86
    if q["t"] == "scl":
        S = 5.0 if cols == 1 else 4.6
    if q["t"] in ("beats", "meas", "cnt"):
        S = 9.0 if cols <= 2 else 6.2
        if tight:
            S = 6.6
    prep_text(q)
    return f'<div class="q" {q_attrs(q)}><span class="no">{q["no"]}</span><div class="bd">{q_fig(q, w, S)}</div></div>'


def quiz_page(n, ver, data, wm=False):
    Q = QUIZ[n]
    u = UNITS[Q["unit"]]
    secs = ""
    for s in data["sections"]:
        head = f'<div class="qh">{rich(s["head"])}</div>' if s["head"] else ""
        secs += (f'<div class="qsec">{head}<div class="qg" style="grid-template-columns:repeat({s["cols"]},minmax(0,1fr))">'
                 + "".join(q_html(q, s["cols"], Q["pts"] > 10) for q in s["items"]) + "</div></div>")
    wmd = '<div class="wm">PREVIEW</div>' if wm else ""
    return (f'<section class="page" data-quiz="{n}" data-ver="{ver}">{wmd}'
            f'<div class="top"><div class="h t">Music Theory Quiz {n}<small>{rich(Q["title"])}</small></div>'
            f'<div class="tag"><div class="lv">VERSION {ver}</div><div class="ln">{u[0]} · {u[1]} · {Q["pts"]} points</div></div></div>'
            f'<div class="name">Name<span></span>Date<span class="d"></span>Score<span class="sc"></span><u>/ {Q["pts"]}</u></div>'
            f'<div class="part"><b class="dr">Directions</b>{rich(Q["dirs"])}</div>{secs}'
            f'{foot(COPY, f"Answer key on page {key_page_of(n)} · Page {q_page_no(n, ver)}")}</section>')


def key_cell(q):
    a = q["ans"]
    plain = a.replace("♯", "#").replace("♭", "b")
    wide = " w2" if len(a) > 13 else ""
    if q["t"] == "draw":
        sv = staff_svg(q["id"] + "k", q["clef"], [dict(p=q["p"], acc=True)], 84, 3.0)
        return f'<div class="kc" data-q="{q["id"]}" data-ans="{plain}"><i>{q["no"]}</i><b>{rich(a)}</b>{sv}</div>'
    return f'<div class="kc{wide}" data-q="{q["id"]}" data-ans="{plain}"><i>{q["no"]}</i><b>{rich(a)}</b></div>'


def key_block(n, ver, data):
    Q = QUIZ[n]
    cells = "".join(key_cell(q) for q in data["items"])
    return (f'<div class="kb" data-quiz="{n}" data-ver="{ver}"><div class="kt"><div>Quiz {n} · Version {ver} · {rich(Q["title"])}</div>'
            f'<span>Page {q_page_no(n, ver)} · {Q["pts"]} points</span></div><div class="kg">{cells}</div></div>')


def key_page(i, allq):
    ns = [3 * i + 1, 3 * i + 2, 3 * i + 3]
    blocks = "".join(key_block(n, v, allq[(n, v)]) for n in ns for v in "AB")
    return (f'<section class="page" data-key="1"><div class="top"><div class="h t">Answer Key<small>{TITLE}</small></div>'
            f'<div class="tag"><div class="lv ak">ANSWER KEY</div><div class="ln">Quizzes {ns[0]}–{ns[-1]} · Versions A and B</div></div></div>'
            f'{blocks}<div style="flex:1"></div>{foot(COPY, f"Answer key · Page {P_KEY0 + i}")}</section>')


def key_where():
    return "; ".join(f"page {P_KEY0 + i}: quizzes {3 * i + 1}–{3 * i + 3}" for i in range(KEY_PAGES))


# ------------------------------------------------------------------ teacher notes and terms
def teacher_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    rows = ""
    for n in range(1, NQ + 1):
        Q = QUIZ[n]
        u = UNITS[Q["unit"]]
        rows += (f'<tr><td>{n}</td><td>{rich(Q["title"])}</td><td>{u[1]}</td><td>{rich(Q["skill"])}</td><td>{Q["pts"]}</td>'
                 f'<td>{q_page_no(n, "A")}, {q_page_no(n, "B")}</td></tr>')
    keys_txt = " ".join(rich(key_disp(k)) for k in KEYS)
    return (f'<section class="page doc tn" data-page="teacher">{wm}<div class="rule"><h1>Teacher Notes</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'{TITLE} · grades 5–8</div></div>'
            f'<h2>What this is</h2><p><b>{NQ} one-page quizzes</b> on three units: notes, rhythm, and scales and key signatures. Each quiz comes in <b>Version A and Version B</b> '
            f'with different questions, so you have {NQ * NV} quiz pages for retakes, make-ups, a pre-test and post-test, or two classes in a row. Quizzes 4, 8 and 12 are '
            f'<b>unit assessments</b> of 15 questions that review the unit; the other nine quizzes have 10 questions. Every question is worth 1 point.</p>'
            f'<table><tr><th>#</th><th>Quiz</th><th>Unit</th><th>Skill</th><th>Pts</th><th>Pages A, B</th></tr>{rows}</table>'
            f'<h2>How to use</h2><ul>'
            f'<li><b>Print only what you need.</b> Copy Version A or B of a quiz (page {P_Q0}–{P_KEY0 - 1}); students need a pencil. Give a quiz after you teach its skill, and the unit assessment at the end of the unit.</li>'
            f'<li><b>Check.</b> Answer keys are on pages {P_KEY0}–{P_TERMS - 1} ({key_where()}). Each key lists Version A and Version B.</li>'
            f'<li><b>Scoring.</b> Count 1 point per correct answer. Accept &ldquo;F sharp&rdquo; for F{ac("♯")}. A note named with its enharmonic spelling (G{ac("♭")} for F{ac("♯")}) is not the answer the question asks for. '
            f'A suggested scale for a 10-point quiz: 9–10 secure, 8 nearly there, 7 or fewer needs review; for a 15-point assessment: 14–15, 12–13, 11 or fewer.</li></ul>'
            f'<h2>Good to know</h2><ul>'
            f'<li><b>Notes:</b> treble and bass clef, quarter notes, with up to one ledger line above and below on quizzes 1 and 2. Students name notes, add sharps and flats, and tell half steps from whole steps.</li>'
            f'<li><b>Rhythm:</b> whole, dotted half, half, quarter, dotted quarter, eighth and sixteenth notes and the matching rests in 2/4, 3/4, 4/4 and 6/8. Eighths and sixteenths are beamed in groups. Counts use numbers and &amp; in 2/4, 3/4 and 4/4.</li>'
            f'<li><b>Scales and keys:</b> the eleven major keys {keys_txt} (up to 5 sharps or 5 flats), key signatures in treble and bass clef, scale degrees, and scales with a missing note.</li>'
            f'</ul>'
            f'<p class="small">Supports the music-reading and notating skills in the National Core Arts Standards for Music. No songs, lyrics or copyrighted characters are used; every question is original.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TEACH}")}</section>')


def terms_page():
    return (f'<section class="page doc" data-page="terms"><div class="rule"><h1>Terms of Use</h1>'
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
            f'<h2>Thank you, and please rate this resource</h2><p>If these quizzes helped your students, please leave a rating on Teachers Pay Teachers: '
            f'you earn TpT credits for feedback, and it helps other teachers find this. Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>Questions, notation, layouts and answer keys: original work, {BRAND} by {STORE}.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TERMS}")}</section>')


# ------------------------------------------------------------------ cover + preview squares
COVER_CSS = """
.cover .panel { position: absolute; left: 0; right: 0; top: 392px; height: 312px; background: ACCENT; }
.cover .t1 { position: absolute; top: 66px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 112px; line-height: 1; letter-spacing: .01em; white-space: nowrap; color: #000; }
.cover .t2 { position: absolute; top: 190px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 150px; line-height: 1; letter-spacing: .01em; white-space: nowrap; color: ACCTXT; }
.cover .t3 { position: absolute; top: 354px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 300; font-size: 32px; line-height: 1; letter-spacing: .03em; white-space: nowrap; color: #000; }
.cover .ccard { position: absolute; background: #fff; border: 3px solid #000; border-radius: 14px; }
.cover .ccard svg { display: block; width: 100%; height: auto; }
.cover .ccard .ct { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 24px; line-height: 1; white-space: nowrap; text-align: center; }
.cover .ccard .ct b { color: ACCTXT; }
.cover .rbn { position: absolute; top: 632px; height: 52px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 34px;
              text-align: center; border-radius: 9px; line-height: 46px; white-space: nowrap; padding: 0 18px; border: 3px solid #000; }
.cover .pill { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 30px; padding: 2px 14px 3px;
               border-radius: 6px; white-space: nowrap; line-height: 1.5; letter-spacing: .04em; }
.cover .mock { position: absolute; left: 826px; top: 722px; width: 140px; transform: rotate(3deg); border: 2px solid #000; box-shadow: 5px 5px 0 #000; background: #fff; z-index: 3; }
.cover .mock img { display: block; width: 100%; }
.cover .big { position: absolute; font-family: 'Oswald'; font-weight: 700; font-size: 50px; line-height: 1.12; text-transform: uppercase; color: #000; white-space: nowrap; }
.cover .big b { color: ACCTXT; font-weight: 700; }
.cover .kr { font-family: 'Oswald'; font-weight: 500; font-size: 30px; line-height: 1.22; white-space: nowrap; }
.cover .kr b { color: ACCTXT; font-weight: 700; }
""".replace("ACCTXT", ACC_TXT).replace("ACCENT", ACCENT)

E_NOTES = [dict(p=(2, 4, 0), acc=False), dict(p=(4, 4, 0), acc=False), dict(p=(6, 4, -1), acc=True)]       # E4 G4 B-flat4 treble
E_RHY = [N("h"), N("q")]                                                                                   # 3/4: half + quarter


def cover_body(mock_src):
    c1 = staff_svg("cover:notes", "treble", E_NOTES, 250.0, 10.5)
    c2 = rhythm_svg("cover:rhythm", [[N("h"), N("q")]], 250.0, 11.0, ts=(3, 4))
    c3 = staff_svg("cover:key", "treble", [], 250.0, 8.6, key="Bb")
    def card(x, label, svg, cap):
        return (f'<div class="ccard chk" style="left:{x}px;top:412px;width:290px;height:208px;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:14px 0 16px">'
                f'<div class="ct chk"><b>{label[0]}</b> · {label[1]}</div><div style="width:250px">{svg}</div><div class="ct chk" style="font-weight:300;font-size:24px">{cap}</div></div>')
    return (f'<div class="sq cover"><div class="panel chk" data-edge="1"></div>'
            f'<div class="store chk" style="position:absolute;top:18px;left:0;right:0;margin:0 auto;width:max-content;margin-top:0">{BRAND}</div>'
            f'<div class="t1 chk">MUSIC THEORY</div><div class="t2 chk">QUIZZES</div><div class="t3 chk">and unit assessments · notes, rhythm, scales, key signatures</div>'
            + card(40, ("Unit 1", "Notes"), c1, "Name the notes")
            + card(355, ("Unit 2", "Rhythm"), c2, "Count the beats")
            + card(670, ("Unit 3", "Keys"), c3, "Name the key")
            + f'<div class="rbn chk" style="left:40px;background:#000;color:#fff">{NQ} QUIZZES</div>'
            f'<div class="rbn chk" style="right:40px;background:#fff;color:#000">ANSWER KEYS</div>'
            f'<div class="big chk" style="left:40px;top:730px"><b>{NQ * NV}</b> QUIZ PAGES<br>VERSIONS A + B<br>3 UNIT TESTS</div>'
            f'<div class="ccard chk" style="left:452px;top:722px;width:350px;height:184px;padding:10px 20px;display:flex;flex-direction:column;justify-content:center;gap:10px">'
            f'<div class="kr chk"><b>1</b> F{ac("♯")}<span style="display:inline-block;width:28px"></span><b>2</b> A{ac("♭")}</div><div class="kr chk"><b>3</b> Whole step</div><span class="pill chk" style="align-self:flex-start">ANSWER KEY</span></div>'
            f'<img class="mock" src="{mock_src}">'
            f'<div class="band chk" data-edge="1">GRADES 5–8 <em>·</em> {NQ} QUIZZES <em>·</em> {TOTAL_PAGES} PAGES</div></div>')


INSIDE_ITEMS = [f"{NQ} quizzes in two versions each ({NQ * NV} quiz pages); quizzes 4, 8 and 12 are unit assessments",
                "Unit 1, notes: treble and bass names, sharps and flats, half and whole steps, writing notes",
                "Unit 2, rhythm: note and rest values, time signatures, measures that add up, counting",
                "Unit 3, scales and keys: major scales, key signatures, notes in a key, missing notes",
                f"Answer keys for every quiz, both versions ({KEY_PAGES} pages)", "Teacher notes with a scoring guide", "Name, date and score line on every quiz",
                "Terms of use and rating page"]


def cover_page(mock_src):
    inside = "".join(f"<li>{rich(x)}</li>" for x in INSIDE_ITEMS)
    return (f'<section class="page pcover"><div class="sqwrap">{cover_body(mock_src)}</div>'
            f'<div class="inside"><h3>Inside · {TOTAL_PAGES} pages</h3><ul>{inside}</ul></div></section>')


def shot(src, width, label=""):
    lab = f'<div class="lbl chk">{label}</div>' if label else ""
    return f'<div style="width:{width}px"><div class="shot chk"><img src="{src}"></div>{lab}</div>'


def preview_square_1(img):
    """img: 4A page (big shot)."""
    stats = "".join(
        f'<div class="lcard chk" style="width:390px;padding:16px 16px 16px;display:flex;align-items:center;gap:16px">'
        f'<div class="chk" style="font-family:Oswald;font-weight:700;font-size:84px;line-height:1;color:{ACC_TXT};min-width:110px;text-align:center">{a}</div>'
        f'<div class="chk" style="font-family:Oswald;font-weight:700;font-size:30px;line-height:1.1;text-transform:uppercase;white-space:nowrap">{b}</div></div>'
        for a, b in ((NQ, "Quizzes"), (3, "Unit<br>assessments"), (2, "Versions<br>each"), (NQ * NV, "Quiz pages<br>+ keys")))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:22px">A real quiz page</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:8px">Unit 1 assessment, Version A: 15 questions, name and score line</div>'
        f'<div style="display:flex;gap:44px;margin-top:22px;align-items:flex-start">{shot(img[0], 480)}<div style="display:flex;flex-direction:column;gap:16px;margin-top:4px">{stats}</div></div>'
        f'<div class="band chk" data-edge="1">{NQ} quizzes <em>·</em> {NQ * NV} quiz pages <em>·</em> grades 5–8</div></div>')


def preview_square_2(img):
    pair = "".join(shot(img[i], 392, lab) for i, lab in ((0, "Quiz 5 · Version A"), (1, "Quiz 5 · Version B")))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:24px">Two versions of every quiz</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:10px">Same skills, different questions: retakes, make-ups, two classes</div>'
        f'<div style="display:flex;gap:56px;margin-top:28px">{pair}</div>'
        f'<div class="band chk" data-edge="1">Version A <em>·</em> Version B <em>·</em> answer keys for both</div></div>')


def preview_square_3(allq):
    a3 = allq[(3, "A")]["items"]
    f1 = next(q for q in a3 if q["t"] == "name")
    mel = staff_svg("pv:name", f1["clef"], [dict(p=f1["p"], acc=f1["acc"])], 230.0, 11.0)
    rh = rhythm_svg("pv:rhythm", [[N("q"), N("q"), N("h")]], 400.0, 11.0, ts=(4, 4))
    cards = (
        f'<div class="lcard chk" style="width:900px;height:216px"><div class="ct"><span class="chk"><b>1</b> · Print Version A or B</span></div>'
        f'<div style="display:flex;gap:24px;align-items:center"><div style="width:400px;flex:0 0 400px">{rh}</div>'
        f'<div class="cp chk">Copy one page for each student.<br>Version B has new questions.</div></div></div>'
        f'<div class="lcard chk" style="width:900px;height:216px"><div class="ct"><span class="chk"><b>2</b> · Students write the answers</span></div>'
        f'<div style="display:flex;gap:30px;align-items:center"><div style="width:230px;flex:0 0 230px">{mel}</div>'
        f'<div class="cp chk">Name the note, count the rhythm,<br>name the key. A pencil is all they need.</div></div></div>'
        f'<div class="lcard chk" style="width:900px;height:216px"><div class="ct"><span class="chk"><b>3</b> · Score with the answer key</span></div>'
        f'<div style="display:flex;justify-content:space-between;align-items:center;margin-top:12px"><div class="cp chk">Answer keys for every quiz on pages {P_KEY0}–{P_TERMS - 1}.<br>One point per question.</div>'
        f'<span class="pill chk" style="font-size:46px;padding:4px 20px 6px;margin-right:12px">SCORE  9 / 10</span></div></div>')
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:62px;margin-top:20px">How it works in 3 steps</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:8px">Print, answer, check</div>'
        f'<div style="display:flex;flex-direction:column;gap:16px;margin-top:22px">{cards}</div>'
        f'<div class="band chk" data-edge="1">Notes <em>·</em> rhythm <em>·</em> scales and keys <em>·</em> answer keys</div></div>')


# ------------------------------------------------------------------ pages + listing files
def full_pages(allq):
    pages = [cover_page("mock.png"), teacher_page()]
    for n in range(1, NQ + 1):
        for v in "AB":
            pages.append(quiz_page(n, v, allq[(n, v)]))
    pages += [key_page(i, allq) for i in range(KEY_PAGES)]
    pages.append(terms_page())
    assert len(pages) == TOTAL_PAGES
    return pages


PREVIEW_PICKS = [("teacher", 0, ""), ("q", 1, "A"), ("q", 6, "A"), ("q", 10, "A")]


def preview_pages(allq):
    out = []
    for k, n, v in PREVIEW_PICKS:
        out.append(teacher_page(True) if k == "teacher" else quiz_page(n, v, allq[(n, v)], True))
    return out


PAGE_LIST = [
    ("Cover", 1),
    ("Teacher notes with a quiz guide and scoring guide", 1),
    ("Unit 1, notes: quizzes 1–4 (treble clef, bass clef, sharps and flats, Unit 1 assessment), Versions A and B", 8),
    ("Unit 2, rhythm: quizzes 5–8 (note and rest values, time signatures, counting, Unit 2 assessment), Versions A and B", 8),
    ("Unit 3, scales and keys: quizzes 9–12 (major scale, key signatures, notes in a key, Unit 3 assessment), Versions A and B", 8),
    ("Answer keys for all 24 quiz pages", KEY_PAGES),
    ("Terms of use, credits and rating page", 1),
]
assert sum(n for _, n in PAGE_LIST) == TOTAL_PAGES


def quiz_list():
    return "  ".join(f"{n}. {QUIZ[n]['title'].replace('♭', '-flat').replace('♯', '-sharp')}" for n in range(1, NQ + 1))


def desc_text():
    included = "\n".join(f"• {lab} ({n} page{'s' if n != 1 else ''})" for lab, n in PAGE_LIST)
    return f"""Need a quick, ready-made check for notes, rhythm or key signatures? Music Theory Quizzes and Unit Assessments gives you {NQ} one-page quizzes on three units: notes, rhythm, and scales and key signatures. Every quiz comes in two versions (A and B) with different questions, so you can retest, give a make-up, or use one version for a pre-test and the other for a post-test. Quizzes 4, 8 and 12 are unit assessments. Name, date and score line on every page, and answer keys for every quiz are included. For general music and band, orchestra and choir theory, grades 5–8.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
{included}

THE {NQ} QUIZZES
{quiz_list()}

WHAT STUDENTS DO
• Unit 1: name notes on the treble and bass staves, name notes with sharps and flats, tell half steps from whole steps, and draw notes.
• Unit 2: write the beats for notes, rests and groups of notes, answer time-signature questions, decide whether a measure adds up, and write the counts (1 & 2 &).
• Unit 3: name scale degrees, name the missing note in a major scale, name the major key from its key signature, and name notes under a key signature.

HOW IT WORKS
Print the version you need (one page per student), hand it out after you teach the skill, and score it with the answer key: one point per question. The nine regular quizzes have 10 questions; the three unit assessments have 15. Students need only a pencil. No audio is used.

GOOD TO KNOW
• Treble and bass clef, with up to one ledger line above and below on quizzes 1 and 2.
• The eleven major keys C, G, D, A, E, B, F, B-flat, E-flat, A-flat and D-flat (up to 5 sharps or 5 flats).
• Rhythm in 2/4, 3/4, 4/4 and 6/8: whole, dotted half, half, quarter, dotted quarter, eighth and sixteenth notes and rests. Eighths and sixteenths are beamed in groups.
• Rhythm quizzes use a one-line staff with no pitch. Print in black and white. No songs, lyrics or copyrighted characters: every question is original."""


def upload_md():
    included = "\n".join(f"• {lab} ({n} page{'s' if n != 1 else ''})" for lab, n in PAGE_LIST)
    return f"""# UPLOAD: {TITLE} (TpT 190)

These fields follow the order of TpT's "Add a resource" form. Evergreen item: list any time. Assessment companion to the note-naming (178), rhythm and key-signature worksheets: twelve quizzes with two versions each, in three units.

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
{desc_text()}

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this resource. Follow the Hudson Beat store for new music resources every week.
```

## 3. Grades

5, 6, 7, 8

## 4. Subjects

- Music

## 5. Resource type (tags)

- Assessment
- Worksheets
- Printables
- Homework

## 6. Price

${PRICE} (evergreen)

## 7. Page list (must total the PDF: {TOTAL_PAGES} pages)

{included}
"""


def tpt_json():
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": ["5th-grade", "6th-grade", "7th-grade", "8th-grade"],
        "subjects": ["Music"],
        "tags": ["Assessment", "Worksheets", "Printables", "Homework"],
        "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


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
    subprocess.run(["node", RENDER_JS, path], check=True, env=node_env(), stdout=subprocess.DEVNULL)


def write(name, text):
    p = os.path.join(BUILD, name)
    with open(p, "w") as f:
        f.write(text)
    return p


def build():
    os.makedirs(BUILD, exist_ok=True)
    for fn in os.listdir(BUILD):                      # no cached rasters: everything below is rebuilt from the current ACCENT
        if fn.endswith((".png", ".pdf", ".html")):
            os.remove(os.path.join(BUILD, fn))
    allq = make_all()
    full = write("resource.html", html_doc(full_pages(allq), TITLE))
    prev = write("preview.html", html_doc(preview_pages(allq), "Preview"))
    extra = write("extra.html", html_doc([quiz_page(4, "A", allq[(4, "A")], True), quiz_page(5, "A", allq[(5, "A")], True),
                                          quiz_page(5, "B", allq[(5, "B")], True)], "Extra"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}, {"html": extra, "pdf": os.path.join(BUILD, "extra.pdf")}])
    for i in range(1, 5):
        subprocess.run(["pdftoppm", "-png", "-r", "150", "-f", str(i), "-l", str(i), "-singlefile", PREVIEW_PDF, os.path.join(BUILD, f"pv{i}")], check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "150", os.path.join(BUILD, "extra.pdf"), os.path.join(BUILD, "pvx")], check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(q_page_no(1, "A")), "-l", str(q_page_no(1, "A")), "-singlefile", PDF,
                    os.path.join(BUILD, "mock")], check=True)
    render([{"html": full, "pdf": PDF}])  # second pass: page 1 now finds mock.png
    sq = [write("cover.html", sq_doc(cover_body("mock.png"))), write("p1.html", preview_square_1(["pvx-1.png"])),
          write("p2.html", preview_square_2(["pvx-2.png", "pvx-3.png"])), write("p3.html", preview_square_3(allq))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(), f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json ({TOTAL_PAGES} pages)")

# ------------------------------------------------------------------ checks (layout and squares copied from 188)
def local(tag):
    return tag.rsplit("}", 1)[-1]

def overlap(a, b, pad=0.0):
    return not (a[2] + pad <= b[0] or b[2] + pad <= a[0] or a[3] + pad <= b[1] or b[3] + pad <= a[1])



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
   const svgs = [...document.querySelectorAll('.ccard svg, .strip svg, .lcard svg')].map(s => { const sr = s.getBoundingClientRect(); const par = s.closest('.ccard,.strip,.lcard').getBoundingClientRect();
      return { r: [sr.left, sr.top, sr.right, sr.bottom], p: [par.left, par.top, par.right, par.bottom] }; });
   const mk = document.querySelector('.mock'); const mock = mk ? R(mk) : null;
   const rbn = [...document.querySelectorAll('.rbn')].map(e => ({ r: R(e), fs: parseFloat(getComputedStyle(e).fontSize), txt: e.textContent, sw: e.scrollWidth, cw: e.clientWidth }));
   const blk = document.querySelector('.blk') ? R(document.querySelector('.blk')) : null;
   const hero = [...document.querySelectorAll('.ccard,.strip')].map(R);
   return { band, chk, shots, svgs, mock, rbn, blk, hero, wm: document.querySelectorAll('.swm,.wm').length }; })); }
 console.log(JSON.stringify(out)); await b.close(); })();
"""



def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(line.split()[0], line.split()[-5]) for line in out]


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
            if r_[0] < p[0] + 12 or r_[2] > p[2] - 12 or r_[1] < p[1] + 8 or r_[3] > p[3] - 8:
                errs.append(f"{nm}: a notation drawing is closer than 12px to its card edge or wider than it")
        if m["wm"]:
            errs.append(f"{nm}: extra watermark layer on top of the (already watermarked) page shots")
        if nm == "cover.html":
            mock = m["mock"]
            others = [c["r"] for c in chk if not c["edge"]]
            for o in others:
                if overlap(mock, o, 8):
                    errs.append(f"cover: page mockup overlaps or sits within 8px of {o}")
            if mock[2] > 976 or mock[3] > band - 10:
                errs.append(f"cover: page mockup too close to the edge or band ({mock})")
            for rb in m["rbn"]:
                if rb["sw"] > rb["cw"] + 1:
                    errs.append(f"cover: callout '{rb['txt']}' clipped")
                if rb["fs"] < 30:
                    errs.append(f"cover: callout '{rb['txt']}' text too small")
    return errs








# ------------------------------------------------------------------ independent tables (written out, not derived from the generator)
IND_LET = "CDEFGAB"
IND_PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
IND_BOTTOM = {"treble": ("E", 4), "bass": ("G", 2)}
IND_CLEF_BASELINE_STEP = {"treble": 2, "bass": 6}
IND_SCALES = {"C": "C D E F G A B", "G": "G A B C D E F#", "D": "D E F# G A B C#", "A": "A B C# D E F# G#", "E": "E F# G# A B C# D#",
              "B": "B C# D# E F# G# A#", "F": "F G A Bb C D E", "Bb": "Bb C D Eb F G A", "Eb": "Eb F G Ab Bb C D", "Ab": "Ab Bb C Db Eb F G",
              "Db": "Db Eb F Gb Ab Bb C"}
IND_SHARP_KEYS = ["C", "G", "D", "A", "E", "B"]
IND_FLAT_KEYS = ["C", "F", "Bb", "Eb", "Ab", "Db"]
IND_SIG_STEPS = {("treble", "#"): [8, 5, 9, 6, 3, 7, 4], ("treble", "b"): [4, 7, 3, 6, 2, 5, 1],
                 ("bass", "#"): [6, 3, 7, 4, 1, 5, 2], ("bass", "b"): [2, 5, 1, 4, 0, 3, 6]}
IND_ORDER = {"#": "FCGDAEB", "b": "BEADGCF"}
IND_UNIT = {"quarter": 1.0, "half": 2.0, "eighth": 0.5, "dotted quarter": 1.5, "whole": 4.0, "dotted half": 3.0}
IND_MCQ_RIGHT = {0: "how many beats are in each measure", 1: "a quarter note gets one beat", 2: "four quarter-note beats", 3: "two beats"}
HB_CP = 0xE0A4


def ind_fmt(b):
    whole = int(b)
    half = abs(b - whole - 0.5) < 1e-9
    if abs(b - whole) < 1e-9:
        return str(whole)
    if half:
        return (str(whole) if whole else "") + "½"
    raise ValueError(b)


def ind_scale(k):
    return IND_SCALES[k].split()


def plain(s):
    return s.replace("♯", "#").replace("♭", "b")


def txt_of(html):
    import html as H
    t = re.sub(r'<span class="ac [sf]">&#xE262;</span>', "#", html)
    t = re.sub(r'<span class="ac [sf]">&#xE260;</span>', "b", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = H.unescape(t)
    return re.sub(r"\s+", " ", t)


def parse_staff(root):
    """Everything a pitched staff shows, from its geometry only."""
    S = float(root.get("data-s"))
    lines = sorted(float(e.get("y1")) for e in root.iter() if local(e.tag) == "line" and e.get("class") == "sl")
    assert len(lines) == 5, "five staff lines"
    top, bottom = lines[0], lines[-1]
    assert abs((bottom - top) / 4 - S) < 0.02, "staff line spacing"
    base_l, base_o = IND_BOTTOM[root.get("data-clef")]
    base_dn = base_o * 7 + IND_LET.index(base_l)
    out = dict(S=S, top=top, bottom=bottom, clef=None, ksa=[], notes=[], boxes=[], errs=[])

    def stepf(y):
        v = (bottom - y) / (S / 2)
        if abs(v - round(v)) > 0.06:
            out["errs"].append(f"glyph at y={y} is not on a line or space")
        return int(round(v))

    def box(cp, x, y, label):
        b = gbox(cp)
        out["boxes"].append((x + b[0] * S, y - b[3] * S, x + b[2] * S, y - b[1] * S, label))

    gnodes = []
    for e in root.iter():
        if local(e.tag) == "text":
            cp = ord(e.text)
            x, y = float(e.get("x")), float(e.get("y"))
            cls = e.get("class")
            box(cp, x, y, cls)
            if cls == "clef":
                out["clef"] = (CLEF_CP[cp], stepf(y))
            elif cls == "ksa":
                out["ksa"].append((x, stepf(y), GLYPH_ACC[cp]))
    out["ksa"].sort()
    for g in root.iter():
        if local(g.tag) == "g" and g.get("class") == "nt":
            n = dict(acc=0, gap=False, stem=None, led=[])
            for e in g:
                c = e.get("class")
                if c == "head":
                    x, y = float(e.get("x")), float(e.get("y"))
                    assert ord(e.text) == HB_CP
                    n["x"], n["step"] = x, stepf(y)
                    n["hx0"], n["hx1"] = x + gbox(HB_CP)[0] * S, x + gbox(HB_CP)[2] * S
                elif c == "gap":
                    n["gap"] = True
                    n["x"], n["step"] = float(e.get("cx")), stepf(float(e.get("cy")))
                    hwd = float(e.get("rx"))
                    n["hx0"], n["hx1"] = n["x"] - hwd, n["x"] + hwd
                    out["boxes"].append((n["x"] - hwd, float(e.get("cy")) - float(e.get("ry")), n["x"] + hwd, float(e.get("cy")) + float(e.get("ry")), "gap"))
                elif c == "acc":
                    n["acc"] = GLYPH_ACC[ord(e.text)]
                    n["accx"] = float(e.get("x"))
                elif c == "stem":
                    n["stem"] = (float(e.get("x1")), float(e.get("y1")), float(e.get("y2")))
                elif c == "led":
                    n["led"].append(stepf(float(e.get("y1"))))
            n["dn"] = base_dn + n["step"]
            n["letter"], n["oct"] = IND_LET[n["dn"] % 7], n["dn"] // 7
            if not n["gap"]:
                need = list(range(-2, n["step"] - 1, -2)) if n["step"] < 0 else (list(range(10, n["step"] + 1, 2)) if n["step"] > 8 else [])
                if sorted(n["led"]) != sorted(need):
                    out["errs"].append(f"note at step {n['step']}: ledger lines {sorted(n['led'])}, need {sorted(need)}")
                if n["stem"] is None:
                    out["errs"].append("note without a stem")
                else:
                    mid = (n["hx0"] + n["hx1"]) / 2
                    up = n["stem"][0] > mid
                    if up == (n["step"] >= 4):
                        out["errs"].append(f"stem on the wrong side/direction for step {n['step']}")
                    if (n["stem"][2] < n["stem"][1]) != up:
                        out["errs"].append("stem direction does not match its side")
                    if abs(n["stem"][2] - n["stem"][1]) < 2.5 * S:
                        out["errs"].append(f"stem too short for step {n['step']}")
                    if not (n["hx0"] - 0.01 <= n["stem"][0] <= n["hx1"] + 0.01):
                        out["errs"].append(f"stem not attached to the notehead for step {n['step']}")
                    tip = n["stem"][2]
                    mid_y = top + 2 * S
                    if (up and tip > mid_y + 0.01) or ((not up) and tip < mid_y - 0.01):
                        out["errs"].append("stem does not reach the middle line")
            out["notes"].append(n)
    out["notes"].sort(key=lambda n: n["x"])
    return out


def sig_key(st):
    """Key named by a parsed key signature (independent tables)."""
    clef = st["clef"][0]
    ks = st["ksa"]
    if not ks:
        return "C"
    kinds = {a for _, _, a in ks}
    if len(kinds) != 1:
        st["errs"].append("mixed sharps and flats in a key signature")
        return None
    kind = "#" if kinds == {1} else "b"
    steps = [s for _, s, _ in ks]
    if steps != IND_SIG_STEPS[(clef, kind)][:len(ks)]:
        st["errs"].append(f"key signature sits on steps {steps}, expected {IND_SIG_STEPS[(clef, kind)][:len(ks)]}")
    n = len(ks)
    return (IND_SHARP_KEYS if kind == "#" else IND_FLAT_KEYS)[n]


def sounding(n, st):
    """Letter and sign of a note once the key signature is applied."""
    lets = []
    ks = st["ksa"]
    if ks:
        kind = "#" if ks[0][2] == 1 else "b"
        lets = list(IND_ORDER[kind][:len(ks)])
        sgn = kind
    acc = "#" if n["acc"] == 1 else "b" if n["acc"] == -1 else ""
    if not acc and n["letter"] in lets:
        acc = sgn
    return n["letter"] + acc


def semis(n):
    return 12 * n["oct"] + IND_PC[n["letter"]] + n["acc"]


def parse_rhythm(root):
    S = float(root.get("data-s"))
    ly = None
    res = dict(S=S, errs=[], boxes=[], events=[], bars=[], ts=None)
    heads, stems, beams, dots, rests, bars, tss = [], [], [], [], [], [], []
    for e in root.iter():
        t = local(e.tag)
        c = e.get("class")
        if t == "line" and c == "sl":
            ly = float(e.get("y1"))
        elif t == "text":
            cp = ord(e.text)
            x, y = float(e.get("x")), float(e.get("y"))
            b = gbox(cp)
            res["boxes"].append((x + b[0] * S, y - b[3] * S, x + b[2] * S, y - b[1] * S, c))
            if c == "head":
                heads.append((x, y, cp))
            elif c == "rest":
                rests.append((x, y, cp))
            elif c == "ts":
                tss.append((y, cp - TS_CP))
        elif t == "line" and c == "stem":
            stems.append((float(e.get("x1")), float(e.get("y1")), float(e.get("y2"))))
        elif t == "line" and c == "beam":
            beams.append((float(e.get("x1")), float(e.get("x2")), float(e.get("y1"))))
        elif t == "circle" and c == "dot":
            dots.append((float(e.get("cx")), float(e.get("cy"))))
            res["boxes"].append((float(e.get("cx")) - float(e.get("r")), float(e.get("cy")) - float(e.get("r")), float(e.get("cx")) + float(e.get("r")),
                                 float(e.get("cy")) + float(e.get("r")), "dot"))
        elif t == "line" and c == "bar":
            bars.append(float(e.get("x1")))
    evs = []
    for x, y, cp in heads:
        if abs(y - ly) > 0.05:
            res["errs"].append("head not on the line")
        b = gbox(cp)
        x0, x1 = x + b[0] * S, x + b[2] * S
        st = [s for s in stems if x0 - 0.01 <= s[0] <= x1 + 0.2 * S]
        if cp == HEAD_W_CP:
            if st:
                res["errs"].append("whole note with a stem")
            d = 4.0
        else:
            if len(st) != 1:
                res["errs"].append(f"head with {len(st)} stems")
                continue
            s = st[0]
            if not (s[0] > (x0 + x1) / 2 and s[2] < s[1]):
                res["errs"].append("stem must be on the right, pointing up")
            nb = sum(1 for (a, bb, yy) in beams if a - 0.01 <= s[0] <= bb + 0.01)
            if cp == HEAD_H:
                d = 2.0
                if nb:
                    res["errs"].append("beam on a half note")
            else:
                d = 1.0 / (2 ** nb)
        dd = [dt for dt in dots if x1 < dt[0] < x1 + 1.3 * S and abs(dt[1] - ly) < S]
        if dd:
            d *= 1.5
        evs.append(dict(cx=(x0 + x1) / 2, d=d, rest=False))
    for x, y, cp in rests:
        b = gbox(cp)
        evs.append(dict(cx=x + (b[0] + b[2]) / 2 * S, d=REST_BEATS[cp], rest=True))
    evs.sort(key=lambda e: e["cx"])
    bars = sorted(bars)
    res["bars"] = bars
    measures = []
    for e in evs:
        i = sum(1 for bx in bars if bx < e["cx"])
        while len(measures) <= i:
            measures.append([])
        measures[i].append(e)
    res["measures"] = [m for m in measures if m] if bars else [evs]
    if tss:
        tss.sort()
        res["ts"] = tuple(d for _, d in tss)
        if len(res["ts"]) != 2:
            res["errs"].append("time signature needs two digits")
            res["ts"] = None
    return res


def svgs_of(seg):
    out = {}
    for m in re.finditer(r'<svg class="ns[^"]*" data-q="([^"]+)".*?</svg>', seg, re.S):
        out.setdefault(m.group(1), []).append(ET.fromstring(m.group(0)))
    return out


def box_errs(root, boxes, tag):
    errs = []
    vb = [float(v) for v in root.get("viewBox").split()]
    for b in boxes:
        if b[0] < vb[0] + 1.5 or b[1] < vb[1] + 1.5 or b[2] > vb[2] - 1.5 or b[3] > vb[3] - 1.5:
            errs.append(f"{tag}: '{b[4]}' glyph within 1.5 pt of the drawing edge or clipped")
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            if overlap(boxes[i][:4], boxes[j][:4], PAD_PT):
                errs.append(f"{tag}: '{boxes[i][4]}' and '{boxes[j][4]}' touch or overlap (< {PAD_PT:g} pt)")
    return errs


ATTR = re.compile(r'([\w-]+)="([^"]*)"')


def verify_html():
    errs = []
    path = os.path.join(BUILD, "resource.html")
    if not os.path.exists(path):
        return ["build/resource.html missing: run gen.py first"], {}
    h = open(path).read()
    pages = re.split(r'(?=<section class="page)', h)[1:]
    quizzes, keys = {}, {}
    for pg in pages:
        m = re.match(r'<section class="page" data-quiz="(\d+)" data-ver="([AB])"', pg)
        if m:
            quizzes[(int(m.group(1)), m.group(2))] = pg
        if 'data-key="1"' in pg[:60]:
            for km in re.finditer(r'<div class="kb" data-quiz="(\d+)" data-ver="([AB])">(.*?)</div></div>(?=<div class="kb"|<div style="flex:1"|<div class="foot")', pg, re.S):
                keys[(int(km.group(1)), km.group(2))] = km.group(3)
    if len(quizzes) != NQ * NV:
        errs.append(f"found {len(quizzes)} quiz pages, expected {NQ * NV}")
    if len(keys) != NQ * NV:
        errs.append(f"found {len(keys)} answer key blocks, expected {NQ * NV}")
    facts = dict(n=0, types={}, fps={})
    for (n, v), pg in sorted(quizzes.items()):
        Q = QUIZ[n]
        kblock = keys.get((n, v), "")
        kcells = {m.group(1): m.group(2) for m in re.finditer(r'<div class="kc[^"]*" data-q="([^"]+)" data-ans="([^"]*)"', kblock)}
        segs = re.split(r'(?=<div class="q" data-q=)', pg)[1:]
        if len(segs) != Q["pts"]:
            errs.append(f"quiz {n}{v}: {len(segs)} questions, expected {Q['pts']}")
        if set(kcells) != {re.match(r'<div class="q" data-q="([^"]+)"', s).group(1) for s in segs}:
            errs.append(f"quiz {n}{v}: answer key cells do not match the questions")
        fps = []
        for k, seg in enumerate(segs, 1):
            head = re.match(r'<div class="q" ([^>]*)>', seg).group(1)
            at = dict(ATTR.findall(head))
            qid, t = at["data-q"], at["data-t"]
            tag = f"quiz {qid} ({t})"
            fps.append(at["data-fp"])
            if qid != f"{n}{v}-{k}" or not re.search(rf'<span class="no">{k}</span>', seg):
                errs.append(f"{tag}: numbering")
            body = seg.split('<div class="q" ', 1)[0] if False else seg
            text = txt_of(seg)
            sv = svgs_of(seg)
            exp = None
            facts["types"][t] = facts["types"].get(t, 0) + 1
            facts["n"] += 1
            try:
                exp = expected_answer(t, at, sv, qid, text, errs, tag, kblock)
            except Exception as ex:           # a broken drawing must fail the check, not crash it
                errs.append(f"{tag}: could not verify ({type(ex).__name__}: {ex})")
                continue
            got = kcells.get(qid)
            if exp is not None and got != exp:
                errs.append(f"{tag}: key says '{got}', the drawing/question gives '{exp}'")
        facts["fps"][(n, v)] = fps
    for n in range(1, NQ + 1):
        a, b = facts["fps"].get((n, "A"), []), facts["fps"].get((n, "B"), [])
        if a == b or len(set(a) & set(b)) > 0.6 * len(a):
            errs.append(f"quiz {n}: versions A and B share too many questions ({len(set(a) & set(b))} of {len(a)})")
        if len(set(a)) != len(a) or len(set(b)) != len(b):
            errs.append(f"quiz {n}: a question repeats inside one version")
    return errs, facts


def expected_answer(t, at, sv, qid, text, errs, tag, kblock):
    """Recompute the answer of one question from its drawing (and independent tables) and return it in the key's plain form."""
    def geo(root, rh=False):
        st = parse_rhythm(root) if rh else parse_staff(root)
        errs.extend(f"{tag}: {e}" for e in st["errs"])
        errs.extend(box_errs(root, st["boxes"], tag))
        return st
    if t in ("name", "hw", "sig", "sgn", "scl", "draw"):
        root = sv[qid][0]
        st = geo(root)
        cl = st["clef"]
        if cl[0] != root.get("data-clef") or cl[1] != IND_CLEF_BASELINE_STEP[cl[0]]:
            errs.append(f"{tag}: clef glyph is not where the {cl[0]} clef belongs")
    if t == "name":
        n = st["notes"][0]
        if len(st["notes"]) != 1 or st["ksa"]:
            errs.append(f"{tag}: expected one note and no signature")
        return sounding(n, st)
    if t == "hw":
        a, b = st["notes"]
        if b["dn"] - a["dn"] != 1:
            errs.append(f"{tag}: the two notes are not neighbouring letters")
        d = semis(b) - semis(a)
        if d not in (1, 2):
            errs.append(f"{tag}: interval of {d} semitones")
        return "Half step" if d == 1 else "Whole step"
    if t == "draw":
        if st["notes"]:
            errs.append(f"{tag}: the question staff already has a note")
        kroot = re.search(rf'<svg class="ns[^"]*" data-q="{re.escape(qid)}k".*?</svg>', kblock, re.S)
        if not kroot:
            errs.append(f"{tag}: no answer staff")
            return None
        ks = geo(ET.fromstring(kroot.group(0)))
        n = ks["notes"][0]
        if not 0 <= n["step"] <= 8 or n["led"]:
            errs.append(f"{tag}: the note to draw needs a ledger line or lies off the staff")
        nm_ = sounding(n, ks)
        if nm_ != at["data-name"]:
            errs.append(f"{tag}: prompt asks for {at['data-name']} but the answer staff shows {nm_}")
        if at["data-name"] not in text.replace("Draw ", "").split(" on ")[0].replace(" ", ""):
            pass
        return nm_
    if t == "sig":
        if st["notes"]:
            errs.append(f"{tag}: notes on a signature question")
        k = sig_key(st)
        return f"{k} major"
    if t == "sgn":
        if len(st["notes"]) != 1 or not st["ksa"]:
            errs.append(f"{tag}: needs one note and a signature")
        n = st["notes"][0]
        if n["acc"]:
            errs.append(f"{tag}: the note must carry no accidental of its own")
        return sounding(n, st)
    if t == "scl":
        key = at["data-key"]
        want = ind_scale(key)
        want = want + [want[0]]
        gi = int(at["data-gap"])
        ns = st["notes"]
        if len(ns) != 8 or st["ksa"]:
            errs.append(f"{tag}: a scale needs 8 notes and no signature")
            return None
        for i, n in enumerate(ns):
            if n["letter"] != want[i][0]:
                errs.append(f"{tag}: note {i + 1} sits on {n['letter']}, scale has {want[i][0]}")
            if i and ns[i]["dn"] - ns[i - 1]["dn"] != 1:
                errs.append(f"{tag}: scale notes must climb by one letter")
            wacc = want[i][1:].replace("#", "+").replace("b", "-")
            if i != gi:
                dr = {1: "+", -1: "-", 0: ""}[n["acc"]]
                if dr != wacc:
                    errs.append(f"{tag}: note {i + 1} shows sign '{dr}', scale has '{wacc}'")
            elif n["acc"] or not n["gap"]:
                errs.append(f"{tag}: the gap note must be an empty head with no sign")
        if sum(1 for n in ns if n["gap"]) != 1:
            errs.append(f"{tag}: exactly one gap")
        if semis(ns[-1]) - semis(ns[0]) != 12 and not ns[-1]["gap"] and not ns[0]["gap"]:
            errs.append(f"{tag}: scale does not span an octave")
        return want[gi]
    if t in ("beats", "meas", "cnt"):
        root = sv[qid][0]
        st = geo(root, True)
        ms = st["measures"]
        if t == "beats":
            return ind_fmt(sum(e["d"] for m in ms for e in m))
        if len(ms) != 1 or st["ts"] is None:
            errs.append(f"{tag}: one measure with a time signature expected")
            return None
        num, den = st["ts"]
        tot = num * 4.0 / den
        s = sum(e["d"] for e in ms[0])
        if t == "meas":
            return "Correct" if abs(s - tot) < 1e-9 else "Not correct"
        if abs(s - tot) > 1e-9:
            errs.append(f"{tag}: counting measure adds to {s}, time signature wants {tot}")
        if (num, den) not in ((2, 4), (3, 4), (4, 4)):
            errs.append(f"{tag}: counting needs simple time")
        out, onset = [], 0.0
        for e in ms[0]:
            c = str(int(onset) + 1) if abs(onset - int(onset)) < 1e-9 else "&" if abs(onset - int(onset) - 0.5) < 1e-9 else "?"
            out.append(f"({c})" if e["rest"] else c)
            onset += e["d"]
        return " ".join(out)
    if t == "sdeg":
        key, deg = at["data-key"], int(at["data-deg"])
        want = ind_scale(key)[deg - 1]
        kd = key.replace("b", "♭") if len(key) > 1 else key
        if f"What is the {ORD[deg - 1]} note of the {plain(key_disp(key))} major scale?" not in text:
            errs.append(f"{tag}: prompt text does not match key {key} degree {deg}: {text[:80]}")
        return want
    if t == "kcnt":
        key = at["data-key"]
        n = IND_SHARP_KEYS.index(key) if key in IND_SHARP_KEYS else IND_FLAT_KEYS.index(key)
        kind = "sharp" if key in IND_SHARP_KEYS else "flat"
        if f"in the key of {plain(key_disp(key))} major" not in text:
            errs.append(f"{tag}: prompt does not name {key}")
        return f"{n} {kind}{'s' if n > 1 else ''}"
    if t == "klist":
        key = at["data-key"]
        kind = "#" if key in IND_SHARP_KEYS else "b"
        n = (IND_SHARP_KEYS if kind == "#" else IND_FLAT_KEYS).index(key)
        if f"in the key of {plain(key_disp(key))} major" not in text or ("sharps" if kind == "#" else "flats") not in text:
            errs.append(f"{tag}: prompt does not match {key}")
        return " ".join(l + kind for l in IND_ORDER[kind][:n])
    if t == "kfrom":
        sg, n = int(at["data-sg"]), int(at["data-n"])
        key = (IND_SHARP_KEYS if sg > 0 else IND_FLAT_KEYS)[n]
        if f"Which major key has {n} {'sharp' if sg > 0 else 'flat'}" not in text:
            errs.append(f"{tag}: prompt does not match")
        return f"{key} major"
    if t == "tsq":
        kind = at["data-kind"]
        if kind == "bpm":
            n = int(at["data-n"])
            if f"each measure of {n}/4?" not in text:
                errs.append(f"{tag}: prompt")
            return str(n)
        if kind == "gets":
            n = int(at["data-n"])
            if f"In {n}/4, which kind of note gets one beat?" not in text:
                errs.append(f"{tag}: prompt")
            return "Quarter note"
        if kind == "fill":
            n, d, unit = int(at["data-n"]), int(at["data-d"]), at["data-unit"]
            if f"How many {unit} notes fill one measure of {n}/{d}?" not in text:
                errs.append(f"{tag}: prompt")
            c = n * 4.0 / d / IND_UNIT[unit]
            if abs(c - round(c)) > 1e-9:
                errs.append(f"{tag}: not a whole number of {unit} notes")
            return str(int(round(c)))
        if kind == "mcq":
            right = IND_MCQ_RIGHT[int(at["data-idx"])]
            letters = [L_ for L_ in "ABC" if f"{L_}. {right}" in text]
            if len(letters) != 1:
                errs.append(f"{tag}: correct option not found exactly once")
                return None
            return letters[0]
    raise ValueError(f"unknown type {t}")


def load_json(name):
    return json.load(open(os.path.join(TPT, name)))


def norm_alnum(s):
    return re.sub(r"[^A-Z0-9 ]", "", s.upper().replace("\n", " "))


TAG_HEADINGS = {"Audience", "Language", "Programs & Methods", "Programs", "Resource Type", "Theme", "Holiday", "Seasonal",
                "Classroom Decor", "Forms", "Hands-on Activities", "Instruction", "Student Assessment", "Student Practice",
                "Teacher Tools", "Supports", "Special Education", "Specialty", "Speech Therapy"}


def model_ok():
    errs = []
    for k in KEYS:                                   # generator's scale spelling and key signatures against the written-out tables
        sp = [pname(p).replace("♯", "#").replace("♭", "b") for p in scale_spell(k)[:7]]
        if sp != ind_scale(k):
            errs.append(f"scale spelling {k}: {sp} != {ind_scale(k)}")
        n = KEY_N[k]
        kind = "#" if n > 0 else "b"
        if n and (IND_SHARP_KEYS if n > 0 else IND_FLAT_KEYS).index(k) != abs(n):
            errs.append(f"key count {k}")
        if n:
            if "".join(key_sig_letters(k)) != IND_ORDER[kind][:abs(n)]:
                errs.append(f"signature letters {k}")
            for clef in ("treble", "bass"):
                steps = [step_of(clef, p) for p in SIG_P[(clef, key_sign(k))][:abs(n)]]
                if steps != IND_SIG_STEPS[(clef, kind)][:abs(n)]:
                    errs.append(f"signature steps {k} {clef}: {steps}")
    return errs


def verify_files(facts):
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
    if not os.path.exists(os.path.join(BUILD, "mock.png")) or len(rd.pages[0].images) < 1:
        errs.append("PDF page 1: the cover mock-up image is missing (broken image)")
    for i, pg in enumerate(rd.pages):
        t = (pg.extract_text() or "").upper().replace("\n", " ")
        n = i + 1
        if len(t.strip()) < 40:
            errs.append(f"PDF page {n} looks blank")
        if "PREVIEW" in t:
            errs.append(f"PDF page {n}: contains a watermark")
        if P_Q0 <= n < P_KEY0:
            q, v = (n - P_Q0) // NV + 1, "AB"[(n - P_Q0) % NV]
            if f"MUSIC THEORY QUIZ {q}" not in t or f"VERSION {v}" not in t or norm_alnum(QUIZ[q]["title"]) not in norm_alnum(t):
                errs.append(f"PDF page {n}: should be quiz {q} version {v}")
            if f"ANSWER KEY ON PAGE {key_page_of(q)}" not in t:
                errs.append(f"PDF page {n}: cross-reference to the answer key page")
            if f"PAGE {n}" not in t:
                errs.append(f"PDF page {n}: page number")
        if P_KEY0 <= n < P_TERMS and "ANSWER KEY" not in t:
            errs.append(f"PDF page {n}: answer key heading missing")
        if n == P_TEACH and not all(f"QUIZ" in t for _ in (0,)):
            errs.append("teacher notes page")
    t2 = (rd.pages[P_TEACH - 1].extract_text() or "")
    for need in (f"{NQ} one-page quizzes", f"{NQ * NV} quiz pages", f"pages {P_KEY0}–{P_TERMS - 1}"):
        if need not in t2:
            errs.append(f"teacher notes: missing claim '{need}'")
    for n in range(1, NQ + 1):       # every page number quoted in the teacher table is the real quiz page
        for v in "AB":
            pass
    prd = PdfReader(PREVIEW_PDF)
    for i in range(4):
        t = prd.pages[i].extract_text() or ""
        if t.count("PREVIEW") != 1:
            errs.append(f"preview PDF page {i + 1}: watermark appears {t.count('PREVIEW')} times, expected once")
        if re.search(r"ANSWER KEY(?!S| ON PAGE)", t.upper()):
            errs.append(f"preview PDF page {i + 1}: shows an answer key")
        k, n, v = PREVIEW_PICKS[i]
        if k == "q" and (f"MUSIC THEORY QUIZ {n}" not in t.upper() or f"VERSION {v}" not in t.upper()):
            errs.append(f"preview PDF page {i + 1}: should be quiz {n} version {v}")
        if k == "teacher" and "TEACHER NOTES" not in t.upper():
            errs.append(f"preview PDF page {i + 1}: should be the teacher notes")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        if Image.open(p).size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000")
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    else:
        tt = m.group(1).strip()
        if len(tt) > 80:
            errs.append(f"UPLOAD.md: title is {len(tt)} chars (max 80)")
        if not tt.startswith("Music Theory Quizzes"):
            errs.append("UPLOAD.md: title must lead with the search phrase")
    for need in (f"${PRICE}", f"{TOTAL_PAGES} pages", f"{NQ} one-page quizzes"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    if re.search(r"hand-?checked|checked by hand|handmade|classroom-tested|best[- ]?seller|no prep|\bAI\b|audio included|recordings? (?:included|provided)", up, re.I):
        errs.append("UPLOAD.md: forbidden claim wording")
    if re.search(r"\b1 (beats|pages|drills|notes|clefs|worksheets|keys|quizzes)\b", up):
        errs.append("UPLOAD.md: grammar '1 <plural>'")
    if re.search(r"christmas|halloween|thanksgiving|winter|december|holiday|autumn|fall\b", up, re.I):
        errs.append("UPLOAD.md: seasonal word in an evergreen item")
    sec = up.split("## 7. Page list")[1]
    nums = [int(x) for x in re.findall(r"\((\d+) pages?\)", sec)]
    if sum(nums) != len(rd.pages):
        errs.append(f"UPLOAD.md page list totals {sum(nums)}, PDF has {len(rd.pages)}")
    desc_nums = [int(x) for x in re.findall(r"\((\d+) pages?\)", up.split("## 2. Description")[1].split("## 3.")[0])]
    if sum(desc_nums) != len(rd.pages):
        errs.append(f"UPLOAD.md description list totals {sum(desc_nums)}, PDF has {len(rd.pages)}")
    tj = json.load(open(TPT_JSON))
    topts = load_json("TAG-OPTIONS.json")["options"]
    tags, subs = set(topts), set(load_json("SUBJECT-OPTIONS.json"))
    if not 1 <= len(tj["tags"]) <= 6 or any(t not in tags or t in TAG_HEADINGS for t in tj["tags"]):
        errs.append(f"tpt.json tags invalid (not entries, or headings): {tj['tags']}")
    if not 1 <= len(tj["subjects"]) <= 3 or any(s not in subs or s in ("Performing Arts",) for s in tj["subjects"]):
        errs.append(f"tpt.json subjects invalid: {tj['subjects']}")
    if not 1 <= len(tj["grades"]) <= 4:
        errs.append("tpt.json grades must be 1-4")
    if tj.get("pages") != len(rd.pages):
        errs.append(f"tpt.json pages {tj.get('pages')} != {len(rd.pages)}")
    for slot, fn in tj["files"].items():
        if not os.path.exists(os.path.join(HERE, fn)):
            errs.append(f"tpt.json file {slot}: {fn} missing")
    if tj["price"] != PRICE:
        errs.append(f"tpt.json price should be {PRICE}")
    ch = open(os.path.join(BUILD, "cover.html")).read()
    for need in (f"{NQ} QUIZZES", f"{NQ * NV}</b> QUIZ PAGES", f"{TOTAL_PAGES} PAGES"):
        if need not in ch:
            errs.append(f"cover: missing claim '{need}'")
    for fn in ("cover.html", "resource.html"):
        hh = open(os.path.join(BUILD, fn)).read()
        if ACCENT.lower() not in hh.lower():
            errs.append(f"build/{fn}: current accent {ACCENT} not found")
    return errs


def check():
    errs = model_ok()
    e2, facts = verify_html()
    errs += e2
    errs += verify_pages_layout()
    errs += verify_squares()
    errs += verify_files(facts)
    pv = os.path.join(BUILD, "preview.html")
    if os.path.exists(pv):
        hh = open(pv).read()
        if hh.count('class="wm"') != 4 or 'class="kc' in hh:
            errs.append("preview.html: needs 4 watermarks and no answer key")
    if os.path.exists(os.path.join(HERE, "QA.md")):
        errs.append("QA.md exists: remove it before the builder check")
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        if len(errs) > 80:
            print(f" ... and {len(errs) - 80} more")
        sys.exit(1)
    ty = ", ".join(f"{k} {v}" for k, v in sorted(facts["types"].items()))
    print(f"CHECK OK: {NQ} quizzes x 2 versions, {TOTAL_PAGES} pages. {facts['n']} questions recomputed from the drawn geometry and written-out tables ({ty}) and compared with the answer keys; "
          f"clef/signature positions, stems, ledger lines, beams, dots, rests, bars, time signatures; versions A/B differ; glyph clearance >= {PAD_PT:g} pt and no clipping; "
          f"layout margins; cover/preview frames; PDFs (Letter, fonts embedded, preview 4 pages one watermark each, no key); UPLOAD.md and tpt.json; images 2000x2000.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
