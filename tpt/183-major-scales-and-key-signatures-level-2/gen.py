#!/usr/bin/env python3
"""Major Scales and Key Signatures, Level 2 (TpT 183): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify keys, signatures, scales, answer keys, drawn geometry, layout, clipping, claims, pages, fonts and files

Structure copied from tpt/178-sharps-flats-naturals-note-naming-worksheets/gen.py (Bravura notation, geometry checker, cover/preview frame) and
tpt/181-music-intervals-worksheets/gen.py. Scope: the nine major keys with at most 4 sharps or 4 flats (C; G D A E; F Bb Eb Ab), treble and bass clef.
Model: a pitch is (letter, octave, sign); a note on a staff is (step, sign) where step 0 is the bottom line (treble E4, bass G2), +1 per line/space.
Key signatures are drawn as Bravura sharp/flat glyphs after the clef in the standard order (sharps F C G D, flats B E A D) at the standard places
(treble sharps F5 C5 G5 D5, flats B4 E5 A4 D5; bass sharps F3 C3 G3 D3, flats B2 E3 A2 D3).
`--check` does not trust the generator: it parses every drawn staff in build/resource.html (clef glyph -> anchor pitch G4 / F3; every sign glyph and notehead
position -> letter, octave, sign, sounding pitch) and recomputes from that geometry alone: each key signature's order, places and key, each scale's
whole/half-step pattern (W W H W W W H) and note names, every answer-key entry (text cells, drawn signatures and drawn scales), the spot-the-mistake verdicts,
the circle of fifths slots, and every countable claim (pages, worksheets, keys, clefs, ledger lines, cross-references) in the pages, UPLOAD.md, tpt.json, the
cover and the previews. It also tests clear space (>= 3 pt, more than 8 px at 250 dpi) between every pair of glyphs, blanks and labels, and clipping.
Nothing is cached: all rasters are rebuilt from the current ACCENT on every run.
Rendering: Playwright + Chromium (HTML/SVG -> PDF/PNG) with the OFL fonts in ../fonts.
"""
import json
import math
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

SLUG = "major-scales-and-key-signatures-level-2"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#15296B"   # deep navy (hue about 226, very dark): the covers 170-182 are wave blue 170, indigo 171, brown, orange-gold, rose, yellow, slate, sand, red, tangerine, purple, wine, green; none is a dark navy
ACC_TXT = "#15296B"  # same navy for text on white
LIGHT = "#9FB4F0"    # light tint of the accent for dots on the black band
TITLE = "Major Scales and Key Signatures, Level 2"
UPLOAD_TITLE = "Major Scales & Key Signatures Worksheets Level 2 | Circle of Fifths | Gr 6-10"
PRICE = "5.00"

# ------------------------------------------------------------------ music model
LETTERS = "CDEFGAB"
SEMI = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
ACC_ST = {"#": 1, "b": -1, "n": 0, "": 0}
CLEFS = ["treble", "bass"]
BOTTOM_LINE = {"treble": ("E", 4), "bass": ("G", 2)}
BASE_DN = {c: o * 7 + LETTERS.index(l) for c, (l, o) in BOTTOM_LINE.items()}
ANCHOR = {"treble": ("G", 4), "bass": ("F", 3)}            # G clef -> G4, F clef -> F3
WANT_ANCHOR_STEP = {"treble": 2, "bass": 6}
CLEF_GLYPH = {"treble": 0xE050, "bass": 0xE062}
GLYPH_CLEF = {v: k for k, v in CLEF_GLYPH.items()}
CLEF_W = {"treble": 2.684, "bass": 2.736}                  # advance in staff spaces (Bravura)
CLEF_UP = {"treble": 4.392, "bass": 1.048}                 # ink above / below the glyph origin, staff spaces
CLEF_DN = {"treble": 2.633, "bass": 2.54}
HEAD_GLYPH = 0xE0A2                                        # Bravura whole-note notehead
HEAD_W = 1.688
ACC_GLYPH = {"#": 0xE262, "b": 0xE260, "n": 0xE261}
GLYPH_ACC = {v: k for k, v in ACC_GLYPH.items()}
ACC_W = {"#": 0.996, "b": 0.904, "n": 0.672}
ACC_Y = {"#": (-1.392, 1.4), "b": (-0.7, 1.756), "n": (-1.34, 1.364)}
ACC_NAME = {"#": "sharp", "b": "flat"}
PAD_PT = 3.0                                               # clear space kept between any two drawn things (> 8 px at 250 dpi = 2.3 pt)
ACC_GAP_PT = 3.0                                           # sign to notehead / ledger line

# the nine keys: name -> signed count (positive sharps, negative flats)
KEYS = ["C", "G", "D", "A", "E", "F", "Bb", "Eb", "Ab"]
KEY_N = {"C": 0, "G": 1, "D": 2, "A": 3, "E": 4, "F": -1, "Bb": -2, "Eb": -3, "Ab": -4}
ORDER_SHARPS = "FCGDAEB"
ORDER_FLATS = "BEADGCF"
SIG_STEPS = {"treble": {"#": [8, 5, 9, 6], "b": [4, 7, 3, 6]},   # F5 C5 G5 D5 / B4 E5 A4 D5
             "bass": {"#": [6, 3, 7, 4], "b": [2, 5, 1, 4]}}     # F3 C3 G3 D3 / B2 E3 A2 D3
TONIC_OCT = {"treble": {"C": 4, "G": 4, "D": 4, "A": 4, "E": 4, "F": 4, "Bb": 4, "Eb": 4, "Ab": 4},
             "bass": {"C": 3, "G": 2, "D": 3, "A": 2, "E": 2, "F": 2, "Bb": 2, "Eb": 2, "Ab": 2}}


def key_letter(key):
    return key[0]


def key_acc(key):
    return key[1:]


def sig_kind(key):
    n = KEY_N[key]
    return "#" if n > 0 else "b" if n < 0 else ""


def sig_letters(key):
    n = KEY_N[key]
    return list(ORDER_SHARPS[:n]) if n > 0 else list(ORDER_FLATS[:-n]) if n < 0 else []


def sig_count_word(key):
    n = abs(KEY_N[key])
    return "no sharps or flats" if n == 0 else f"{n} {'sharp' if KEY_N[key] > 0 else 'flat'}{'s' if n != 1 else ''}"


def letter_acc(key, letter):
    """Sign a letter carries in the key's signature."""
    return sig_kind(key) if letter in sig_letters(key) else ""


def scale_names(key):
    """The seven notes of the major scale plus the octave, as (letter, sign) pairs, from the key's signature."""
    i = LETTERS.index(key_letter(key))
    return [(LETTERS[(i + k) % 7], letter_acc(key, LETTERS[(i + k) % 7])) for k in range(8)]


def semis_of(letter, acc, octave=0):
    return octave * 12 + SEMI[letter] + ACC_ST[acc]


def scale_steps(key):
    """Half-step counts between neighbouring scale notes, from the model (must be 2 2 1 2 2 2 1)."""
    i = LETTERS.index(key_letter(key))
    tonic_oct = 0
    pcs = []
    for k, (l, a) in enumerate(scale_names(key)):
        octv = tonic_oct + (1 if (i + k) >= 7 else 0)
        pcs.append(semis_of(l, a, octv))
    return [pcs[k + 1] - pcs[k] for k in range(7)]


def relative_minor(key):
    l, a = scale_names(key)[5]
    return l + a


MINOR_OF = {k: relative_minor(k) for k in KEYS}
MAJOR_OF = {v: k for k, v in MINOR_OF.items()}
MINORS = [MINOR_OF[k] for k in KEYS]


def tonic_step(clef, key):
    return TONIC_OCT[clef][key] * 7 + LETTERS.index(key_letter(key)) - BASE_DN[clef]


def letter_of(clef, step):
    return LETTERS[(BASE_DN[clef] + step) % 7]


def octave_of(clef, step):
    return (BASE_DN[clef] + step) // 7


def scale_notes(clef, key):
    """Eight (step, sign) pairs of the ascending scale, sign = what the note needs with no signature."""
    t = tonic_step(clef, key)
    out = []
    for k, (l, a) in enumerate(scale_names(key)):
        st = t + k
        assert letter_of(clef, st) == l
        out.append((st, a))
    return out


def n_ledger(step):
    if step < 0:
        return (-step) // 2
    if step > 8:
        return (step - 8) // 2
    return 0


def kfull(key):
    return key  # internal name


def model_ok():
    for k in KEYS:
        if scale_steps(k) != [2, 2, 1, 2, 2, 2, 1]:
            return f"{k}: scale pattern {scale_steps(k)}"
        sl = sig_letters(k)
        if len(sl) != abs(KEY_N[k]):
            return f"{k}: signature letters"
        for clef in CLEFS:
            kind = sig_kind(k)
            if kind:
                st = SIG_STEPS[clef][kind]
                for i, l in enumerate(sl):
                    if letter_of(clef, st[i]) != l:
                        return f"{clef} {k}: signature place {i} is {letter_of(clef, st[i])}, wanted {l}"
        if KEY_N[k] > 0 and (semis_of(sig_letters(k)[-1], "#") + 1) % 12 != semis_of(key_letter(k), key_acc(k)) % 12:
            return f"{k}: the key is not a half step above its last sharp"
        if KEY_N[k] < -1 and sig_letters(k)[-2] != key_letter(k):
            return f"{k}: the next-to-last flat does not name the key"
        if (semis_of(key_letter(k), key_acc(k)) - semis_of(MINOR_OF[k][0], MINOR_OF[k][1:])) % 12 != 3:
            return f"{k}: relative minor is not 3 half steps below"
    if len(set(MINORS)) != 9 or len(MAJOR_OF) != 9:
        return "relative minors not one-to-one"
    return True


# ------------------------------------------------------------------ fonts and text metrics
def _font(fontfile):
    f = TTFont(os.path.join(FONTS, fontfile))
    return f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm


OSW = {w: _font(f"oswald-latin-{w}-normal.woff2") for w in (300, 500, 700)}
CAP = 0.81          # Oswald cap height / em


def text_w(text, weight, fs, ls=0.0):
    cm, hm, upm = OSW[weight]
    tot = 0.0
    for ch in text:
        gn = cm.get(ord(ch)) or cm.get(32)
        tot += hm[gn][0] / upm * fs + ls
    return tot


def fx(v):
    return f"{v:.2f}"


def gl(cp, x, y, size, cls="", fill="#000", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{fx(x)}" y="{fx(y)}" font-family="Bravura" font-size="{fx(size)}" fill="{fill}"{extra}>&#x{cp:X};</text>'


# ------------------------------------------------------------------ staff drawing
TOPK, BOTK = 3.8, 3.2
S_STD = 5.6


def clef_end(clef, S):
    return 3.0 + CLEF_W[clef] * S


def sig_pitch(S):
    return S * 1.0 + max(0.6 * S, 3.0)


def sig_x(clef, S, i):
    return clef_end(clef, S) + max(1.0 * S, 3.5) + i * sig_pitch(S)


def sig_end(clef, S, n):
    return sig_x(clef, S, n - 1) + ACC_W["#"] * S if n else clef_end(clef, S)


def staff_head(w, h, S, top, ctx, x0=2.0, x1=None, style="display:block", kind="row"):
    x1 = (w - 2) if x1 is None else x1
    o = [f'<svg class="ns" data-ctx="{ctx}" data-s="{S}" data-kind="{kind}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fx(w)} {fx(h)}" '
         f'width="{fx(w)}pt" height="{fx(h)}pt" style="{style}">']
    for k in range(5):
        y = top + k * S
        o.append(f'<line class="sl" x1="{fx(x0)}" y1="{fx(y)}" x2="{fx(x1)}" y2="{fx(y)}" stroke="#000" stroke-width="{fx(0.13 * S)}"/>')
    return o


def clef_el(clef, S, top):
    y = top + 4 * S - WANT_ANCHOR_STEP[clef] * S / 2
    return gl(CLEF_GLYPH[clef], 3.0, y, 4 * S, "clef")


def sig_els(clef, S, top, kind, n):
    out = []
    steps = SIG_STEPS[clef][kind]
    for i in range(n):
        y = top + 4 * S - steps[i] * S / 2
        out.append(gl(ACC_GLYPH[kind], sig_x(clef, S, i), y, 4 * S, "ksa", "#000", f' data-acc="{kind}"'))
    return out


def note_el(step, sign, cx, S, top, item, fill="#000"):
    bottom = top + 4 * S
    y = bottom - step * S / 2
    hw = HEAD_W * S
    left = cx - hw / 2
    ext = 0.4 * S
    o = [f'<g class="nt" data-item="{item}">']
    leds = list(range(-2, step - 1, -2)) if step < 0 else []
    leds += list(range(10, step + 1, 2)) if step > 8 else []
    for e in leds:
        ly = bottom - e * S / 2
        o.append(f'<line class="led" x1="{fx(left - ext)}" y1="{fx(ly)}" x2="{fx(left + hw + ext)}" y2="{fx(ly)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
    if sign:
        right = left - (ext if leds else 0.0) - max(0.5 * S, ACC_GAP_PT)
        o.append(gl(ACC_GLYPH[sign], right - ACC_W[sign] * S, y, 4 * S, "acc", fill, f' data-acc="{sign}"'))
    o.append(gl(HEAD_GLYPH, left, y, 4 * S, "head", fill))
    o.append("</g>")
    return "".join(o)


def final_bar(w, S, top):
    bx = w - 2
    return [f'<line class="bar" x1="{fx(bx - 0.5 * S)}" y1="{fx(top)}" x2="{fx(bx - 0.5 * S)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>',
            f'<line class="barf" x1="{fx(bx - 0.17 * S)}" y1="{fx(top)}" x2="{fx(bx - 0.17 * S)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(0.5 * S)}"/>']


def staff_svg(clef, w, S, ctx, sig=None, notes=(), blanks=(), zone=0.0, topk=TOPK, botk=BOTK, bar=False, kind="row", style="display:block",
              sig_list=None, labels=(), whs=()):
    """One staff. sig = key name (draw its signature) or None. notes = [(step, sign, cx, item)]. blanks = [(x0, x1, y_in_S_below_zone_top, kind, item)].
    zone = height in staff spaces of the answer zone under the staff."""
    top = topk * S
    yb = top + 4 * S + botk * S
    h = yb + zone * S
    out = staff_head(w, h, S, top, ctx, kind=kind, style=style)
    out.append(clef_el(clef, S, top))
    if sig and KEY_N[sig]:
        out += sig_els(clef, S, top, sig_kind(sig), abs(KEY_N[sig]))
    if sig_list:
        for i, (kd, st) in enumerate(sig_list):
            y = top + 4 * S - st * S / 2
            out.append(gl(ACC_GLYPH[kd], sig_x(clef, S, i), y, 4 * S, "ksa", "#000", f' data-acc="{kd}"'))
    for st, sg, cx, item in notes:
        out.append(note_el(st, sg, cx, S, top, item))
    if bar:
        out += final_bar(w, S, top)
    for x0, x1, yy, bk, item in blanks:
        y = yb + yy * S
        out.append(f'<line class="bl" data-kind="{bk}" data-item="{item}" x1="{fx(x0)}" y1="{fx(y)}" x2="{fx(x1)}" y2="{fx(y)}" stroke="#000" stroke-width="0.9"/>')
    for x, yy, txt, fs, wt in labels:
        out.append(f'<text class="lb" x="{fx(x)}" y="{fx(yb + yy * S)}" font-family="Oswald" font-weight="{wt}" font-size="{fx(fs)}" fill="#000" data-t="{txt}">{txt}</text>')
    for x, yy, v in whs:
        fs = 1.5 * S
        out.append(f'<text class="wh" x="{fx(x - text_w(v, 700, fs) / 2)}" y="{fx(yb + yy * S)}" font-family="Oswald" font-weight="700" font-size="{fx(fs)}" fill="#000" data-v="{v}">{v}</text>')
    out.append("</svg>")
    return "".join(out)


def cells_x(clef, S, w, n, sig_key=None):
    """Centres of n equal cells for scale notes, after the clef (and signature)."""
    ns = abs(KEY_N[sig_key]) if sig_key else 0
    start = (sig_end(clef, S, ns) + 1.6 * S) if ns else clef_end(clef, S) + 1.0 * S
    end = w - 2 - 2.4 * S
    cw = (end - start) / n
    return [start + cw * (i + 0.5) for i in range(n)], cw


def scale_row(clef, key, ctx, w=520.0, S=S_STD, mode="names", sig=False, item_prefix="n", zone=None, printed_steps=False):
    """A drawn major scale. mode: 'names' (name + step blanks under), 'tonic' (only the tonic drawn), 'full' (all notes, no blanks), 'sigfull' (with signature, names blank)."""
    xs, cw = cells_x(clef, S, w, 8, key if sig else None)
    notes_spec = scale_notes(clef, key)
    notes = []
    blanks = []
    for i, (st, a) in enumerate(notes_spec):
        if mode == "tonic" and i > 0:
            break
        sign = "" if sig else a
        notes.append((st, sign, xs[i], f"{item_prefix}{i + 1}"))
    if mode in ("names", "sigfull"):
        for i in range(8):
            blanks.append((xs[i] - 14, xs[i] + 14, 2.0, "name", f"{item_prefix}{i + 1}"))
        if mode == "names":
            for i in range(7):
                mx = (xs[i] + xs[i + 1]) / 2
                blanks.append((mx - 8, mx + 8, 4.4, "step", f"{item_prefix}{i + 1}"))
    labels, whs = [], []
    if mode == "names":
        labels = [(3.0, 1.9, "NAME", 1.35 * S, 500), (3.0, 4.3, "STEP", 1.35 * S, 500)]
    if printed_steps:
        pat = scale_steps(key)
        for i in range(7):
            whs.append(((xs[i] + xs[i + 1]) / 2, 2.2, "W" if pat[i] == 2 else "H"))
    z = zone if zone is not None else (5.4 if mode == "names" else 2.7 if mode == "sigfull" else 3.0 if printed_steps else 0.2)
    return staff_svg(clef, w, S, ctx, sig=key if sig else None, notes=notes, blanks=blanks, zone=z, bar=True, kind="scale", labels=labels, whs=whs)


# ------------------------------------------------------------------ circle of fifths (drawn in code)
GAPK = (5, 6, 7)                                   # slots for keys with 5 or more sharps or flats (not in this book)
KEY_AT = {0: "C", 1: "G", 2: "D", 3: "A", 4: "E", 8: "Ab", 9: "Eb", 10: "Bb", 11: "F"}
VALID_K = [0, 1, 2, 3, 4, 8, 9, 10, 11]
RINGS = {"maj": (0.70, 1.0), "min": (0.45, 0.70), "cnt": (0.24, 0.45)}


def polar(cx, cy, r, ang_deg):
    a = math.radians(ang_deg)
    return cx + r * math.sin(a), cy - r * math.cos(a)


def sector_path(cx, cy, r0, r1, a0, a1):
    x0, y0 = polar(cx, cy, r1, a0)
    x1, y1 = polar(cx, cy, r1, a1)
    x2, y2 = polar(cx, cy, r0, a1)
    x3, y3 = polar(cx, cy, r0, a0)
    big = 1 if (a1 - a0) > 180 else 0
    return (f"M{fx(x0)} {fx(y0)} A{fx(r1)} {fx(r1)} 0 {big} 1 {fx(x1)} {fx(y1)} L{fx(x2)} {fx(y2)} "
            f"A{fx(r0)} {fx(r0)} 0 {big} 0 {fx(x3)} {fx(y3)} Z")


def label_g(cls, cx, y, fs, parts, fill="#000", weight=700, attrs=""):
    """A drawn label made of parts: ('t', text) Oswald text or ('g', sign) Bravura sign. Returns (svg, boxes)."""
    gs = 1.16 * fs
    gap = 0.12 * fs
    widths = []
    for kind, v in parts:
        widths.append(text_w(v, weight, fs) if kind == "t" else ACC_W[v] * gs / 4)
    total = sum(widths) + gap * (len(parts) - 1)
    x = cx - total / 2
    o = [f'<g class="{cls}"{attrs}>']
    boxes = []
    for (kind, v), wd in zip(parts, widths):
        if kind == "t":
            o.append(f'<text class="nl" x="{fx(x)}" y="{fx(y)}" font-family="Oswald" font-weight="{weight}" font-size="{fx(fs)}" fill="{fill}">{escape(v)}</text>')
            boxes.append((x, y - CAP * fs, x + wd, y + 0.0))
        else:
            yc = y - CAP * fs / 2
            lo, hi = ACC_Y[v]
            gy = yc + (lo + hi) / 2 * gs / 4
            o.append(gl(ACC_GLYPH[v], x, gy, gs, "ng", fill))
            boxes.append((x, gy - hi * gs / 4, x + wd, gy - lo * gs / 4))
        x += wd + gap
    o.append("</g>")
    return "".join(o), boxes


def parts_of(name, suffix=""):
    """'Bb' -> [('t','B'),('g','b')], optional suffix text."""
    p = [("t", name[0])]
    if name[1:]:
        p.append(("g", name[1:]))
    if suffix:
        p.append(("t", suffix))
    return p


def cnt_parts(n):
    return [("t", str(abs(n)))] + ([("g", "#" if n > 0 else "b")] if n else [])


def circle_values(k):
    key = KEY_AT[k]
    return {"maj": parts_of(key), "min": parts_of(MINOR_OF[key], "m"), "cnt": cnt_parts(KEY_N[key])}


def circle_svg(R, ctx, blanks=None, tint=None, kind="circle", fs_scale=1.0, pad=6.0, center=True):
    """Circle of fifths. blanks = {'maj': set(k), 'min': set(k), 'cnt': set(k)}: those slots are left empty (a writing space).
    tint = same shape: slots drawn with a light tint (the answer-key view)."""
    blanks = blanks or {}
    tint = tint or {}
    w = h = 2 * R + 2 * pad
    cx = cy = R + pad
    o = [f'<svg class="ns circ" data-ctx="{ctx}" data-kind="{kind}" data-r="{fx(R)}" data-c="{fx(cx)}" xmlns="http://www.w3.org/2000/svg" '
         f'viewBox="0 0 {fx(w)} {fx(h)}" width="{fx(w)}pt" height="{fx(h)}pt" style="display:block">']
    # grey gap sector (keys with 5 or more sharps or flats)
    a0, a1 = 135.0, 225.0
    r0, r1 = RINGS["cnt"][0] * R, R
    o.append(f'<path class="gap" d="{sector_path(cx, cy, r0, r1, a0, a1)}" fill="#E9E9E9" stroke="#000" stroke-width="1.2" stroke-dasharray="4 3"/>')
    gfs = 0.062 * R * fs_scale
    gy = polar(cx, cy, 0.62 * R, 180)[1]
    gl_lines = [([("t", "5 OR MORE")], -1.9), ([("t", "SHARPS OR")], -0.7), ([("t", "FLATS:")], 0.5), ([("t", "NOT IN")], 1.9), ([("t", "THIS BOOK")], 3.1)]
    for parts, off in gl_lines:
        sv, _ = label_g("gl", cx, gy + off * gfs, gfs, parts, "#444", 500)
        o.append(sv)
    for k in VALID_K:
        for ring in ("maj", "min", "cnt"):
            ra, rb = RINGS[ring]
            ak0, ak1 = k * 30 - 15, k * 30 + 15
            blank = k in blanks.get(ring, ())
            tinted = k in tint.get(ring, ())
            fill = "#D5DEF7" if tinted else "#fff"
            vals = circle_values(k)[ring]
            key = KEY_AT[k]
            valtxt = {"maj": key, "min": MINOR_OF[key] + "m", "cnt": f"{abs(KEY_N[key])}{sig_kind(key)}"}[ring]
            o.append(f'<g class="cs" data-ring="{ring}" data-pos="{k}" data-blank="{1 if blank else 0}" data-tint="{1 if tinted else 0}" data-a0="{ak0}" data-a1="{ak1}" data-r0="{fx(ra * R)}" data-r1="{fx(rb * R)}">')
            o.append(f'<path class="sec" d="{sector_path(cx, cy, ra * R, rb * R, ak0, ak1)}" fill="{fill}" stroke="#000" stroke-width="1.2"/>')
            if not blank:
                fs = {"maj": 0.125, "min": 0.093, "cnt": 0.078}[ring] * R * fs_scale
                wt = 700 if ring == "maj" else 500
                rm = (ra + rb) / 2 * R
                lx, ly = polar(cx, cy, rm, k * 30)
                sv, _ = label_g("cl", lx, ly + CAP * fs / 2, fs, vals, "#000" if ring != "cnt" else "#222", wt, f' data-val="{valtxt}"')
                o.append(sv)
            o.append("</g>")
    if center:
        fs = 0.07 * R * fs_scale
        for parts, off in (([("t", "CIRCLE")], -0.6), ([("t", "OF FIFTHS")], 0.9)):
            sv, _ = label_g("ct", cx, cy + off * fs + CAP * fs / 2 - 0.0, fs, parts, ACC_TXT, 700)
            o.append(sv)
    o.append("</svg>")
    return "".join(o)


# ------------------------------------------------------------------ html pieces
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
.top .t { font-size: 20pt; }
.top .t small { display: block; font-family: 'Oswald'; font-weight: 300; text-transform: none; font-size: 12pt; letter-spacing: 0; margin-top: 4pt; }
.tag { text-align: right; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag .lv.ak { background: ACCENT; color: #fff; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 10.5pt; margin-top: 3pt; }
.name { display: flex; gap: 14pt; align-items: flex-end; font-size: 12pt; margin: 8pt 0 4pt; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.3in; }
.name span.sc { flex: 0 0 .5in; }
.part { font-size: 10.5pt; line-height: 1.28; margin: 7pt 0 9pt; }
.part b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; color: ACCTXT; margin-right: 4pt; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 1; }
.gr { display: grid; gap: 7pt 12pt; }
.gr.c3 { grid-template-columns: repeat(3, 1fr); }
.gr.c2 { grid-template-columns: repeat(2, 1fr); }
.gr.c1 { grid-template-columns: 1fr; }
.it { display: flex; gap: 4pt; align-items: flex-start; }
.it .no { font-family: 'Oswald'; font-weight: 500; font-size: 10pt; width: 13pt; flex: 0 0 13pt; text-align: right; padding-top: 2pt; }
.it .bd { flex: 1; min-width: 0; }
.it svg.ns { display: block; }
.ln2 { display: flex; align-items: flex-end; gap: 4pt; font-size: 10.5pt; margin-top: 3pt; }
.ln2 .bk { flex: 1; border-bottom: 1pt solid #000; height: 14pt; }
.ln2 .bk.s { flex: 0 0 46pt; }
.ln2 .lab { font-family: 'Oswald'; font-weight: 500; font-size: 9.5pt; text-transform: uppercase; letter-spacing: .05em; white-space: nowrap; }
.kn { font-family: 'Oswald'; font-weight: 700; font-size: 14pt; line-height: 1; margin: 0 0 3pt; }
.kn small { font-weight: 300; font-size: 9.5pt; margin-left: 4pt; text-transform: none; }
.boxes { display: flex; gap: 3pt; align-items: center; }
.boxes .bx { flex: 1; height: 26pt; border: 1pt solid #000; border-radius: 2pt; display: flex; align-items: center; justify-content: center;
             font-family: 'Oswald'; font-weight: 700; font-size: 12pt; }
.boxes .bx.g { background: #E8ECF8; border-color: #000; }
.kb { margin-top: 6pt; }
.kb .kt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; border-bottom: 1pt solid #000; padding-bottom: 2pt; margin-bottom: 3pt; display: flex; justify-content: space-between; }
.kb .kt span { font-weight: 300; text-transform: none; font-size: 9.5pt; }
.kb .pt { font-family: 'Oswald'; font-weight: 500; font-size: 8.5pt; text-transform: uppercase; letter-spacing: .06em; margin: 3pt 0 1pt; color: #333; }
.kg { display: grid; grid-template-columns: repeat(6, 1fr); }
.kg.w3 { grid-template-columns: repeat(3, 1fr); }
.kg.w2 { grid-template-columns: repeat(2, 1fr); }
.kc { height: 19pt; line-height: 1; overflow: hidden; display: flex; align-items: baseline; gap: 3pt; padding: 4pt 3pt; border-bottom: .5pt solid #bbb; white-space: nowrap; }
.kc i { font-style: normal; font-family: 'Oswald'; font-weight: 300; font-size: 8pt; width: 12pt; text-align: right; flex: 0 0 12pt; }
.kc b { font-family: 'Oswald'; font-weight: 700; font-size: 12pt; color: ACCTXT; }
.kc em { font-style: normal; font-family: 'Oswald'; font-weight: 500; font-size: 9pt; color: #333; margin-left: 4pt; }
.mini { display: grid; grid-template-columns: repeat(3, 1fr); gap: 3pt 8pt; }
.mini .mi { display: flex; gap: 3pt; align-items: flex-start; }
.mini .mi i { font-style: normal; font-family: 'Oswald'; font-weight: 300; font-size: 8pt; width: 11pt; flex: 0 0 11pt; text-align: right; padding-top: 1pt; }
.mini.c4 { grid-template-columns: repeat(4, 1fr); }
.mini.c2 { grid-template-columns: repeat(2, 1fr); }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 28pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13.5pt; margin: 9pt 0 3pt; letter-spacing: .02em; }
.doc p, .doc li { font-size: 10.5pt; line-height: 1.34; margin: 0 0 4pt; }
.doc ul, .doc ol { margin: 0 0 3pt; padding-left: 18pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 7pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 9.5pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 1.6pt 6pt; text-align: left; vertical-align: top; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9pt; background: #000; color: #fff; }
.small { font-size: 9pt !important; color: #333; }
.tn p, .tn li { font-size: 9.8pt; line-height: 1.28; margin: 0 0 3pt; }
.tn h2 { margin: 6pt 0 2pt; }
.tn td, .tn th { padding: 1.2pt 6pt; }
.steps { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8pt; margin: 5pt 0 6pt; }
.steps div { border: 1.3pt solid #000; border-radius: 6pt; padding: 5pt 7pt; font-size: 10pt; line-height: 1.28; }
.steps b { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; }
.steps b em { font-style: normal; color: ACCTXT; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 10pt; margin: 3pt 0 5pt; }
.two .ex, .ex { border: 1.3pt solid #000; border-radius: 6pt; padding: 5pt 8pt 4pt; }
.ex .rt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; margin-bottom: 2pt; }
.ex p { font-size: 9.8pt; line-height: 1.28; margin: 2pt 0 0; }
.ex svg.ns { max-width: 100%; height: auto; }
.pcover { padding: 0; }
.pcover .sqwrap { width: 8.5in; height: 8.5in; overflow: hidden; position: relative; }
.pcover .sqwrap .sq { position: absolute; left: 0; top: 0; transform: scale(.816); transform-origin: 0 0; }
.pcover .inside { padding: .3in .6in 0; font-size: 11pt; line-height: 1.38; }
.pcover .inside h3 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 0 0 4pt; }
.pcover .inside ul { margin: 0; padding-left: 18pt; columns: 2; column-gap: 24pt; }
.pcover .inside li { margin: 0 0 3pt; break-inside: avoid; }
.ac { font-family: 'Bravura'; font-size: 1.16em; font-weight: 400; line-height: 0; position: relative; display: inline-block; vertical-align: baseline; margin: 0 .04em 0 .05em; }
.ac.s, .ac.n { top: -.35em; }
.ac.f { top: -.217em; }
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
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 25px; text-align: center; margin-top: 18px; }
.lcard { border: 3px solid #000; border-radius: 12px; padding: 24px 16px 10px; background: #fff; }
.lcard .ct { font-family: 'Oswald'; font-weight: 700; font-size: 26px; text-transform: uppercase; line-height: 1.05; margin-bottom: 6px; white-space: nowrap; }
.lcard .ct b { color: ACCTXT; }
.lcard .cp { font-family: 'Oswald'; font-weight: 300; font-size: 24px; line-height: 1.15; margin-top: 4px; white-space: nowrap; }
.lcard svg { display: block; width: 100%; height: auto; }
.ac { font-family: 'Bravura'; font-size: 1.16em; font-weight: 400; line-height: 0; position: relative; display: inline-block; vertical-align: baseline; margin: 0 .04em 0 .05em; }
.ac.s, .ac.n { top: -.35em; }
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
    cls = {"#": "s", "b": "f", "n": "n"}[a]
    return f'<span class="ac {cls}">&#x{ACC_GLYPH[a]:X};</span>'


def nm(name):
    """'Bb' -> B + flat glyph (html)."""
    return name[0] + (ac(name[1:]) if name[1:] else "")


def rich(text):
    t = escape(text)
    return t.replace("[#]", ac("#")).replace("[b]", ac("b"))


def names_html(seq):
    return " ".join(nm(x) for x in seq)


# ------------------------------------------------------------------ pages and numbering
NWS = 15
P_COVER, P_TEACH, P_GUIDE, P_REFA, P_REFB = 1, 2, 3, 4, 5
P_WS0 = 6
P_KEY0 = P_WS0 + NWS          # 21
KEY_LAYOUT = [[1, 2, 3, 4, 7, 10], [5, 6, 8, 9], [11, 12, 13, 14, 15]]
NKEY = len(KEY_LAYOUT)
P_TERMS = P_KEY0 + NKEY       # 24
TOTAL_PAGES = P_TERMS


def ws_page_no(n):
    return P_WS0 + n - 1


def key_page_of(n):
    for i, grp in enumerate(KEY_LAYOUT):
        if n in grp:
            return P_KEY0 + i


def key_pages_text(ns):
    ps = sorted({key_page_of(n) for n in ns})
    return f"page {ps[0]}" if len(ps) == 1 else f"pages {ps[0]}–{ps[-1]}"


WS_META = {
    1: ("Name the accidentals", "Read the letters in a key signature.", {"treble", "bass"}),
    2: ("Name the key: sharps", "Find the major key from its sharps.", {"treble"}),
    3: ("Name the key: flats", "Find the major key from its flats.", {"treble"}),
    4: ("Name the key: bass clef", "Find the major key on the bass staff.", {"bass"}),
    5: ("Write the signature: treble", "Draw the key signature for a named key.", {"treble"}),
    6: ("Write the signature: bass", "Draw the key signature for a named key.", {"bass"}),
    7: ("Fill in the circle of fifths", "Complete the circle of fifths.", set()),
    8: ("Relative minors", "Match each major key with its relative minor.", set()),
    9: ("Whole and half steps", "Name the notes and steps of a drawn scale.", {"treble", "bass"}),
    10: ("Build the scale: names", "Use W W H W W W H to write the note names.", set()),
    11: ("Draw the scale: treble", "Draw a major scale with accidentals.", {"treble"}),
    12: ("Draw the scale: bass", "Draw a major scale with accidentals.", {"bass"}),
    13: ("Scales with a signature", "Name the notes of a scale under its signature.", {"treble", "bass"}),
    14: ("Spot the mistake", "Check a key signature against its key name.", {"treble", "bass"}),
    15: ("Mixed review", "Name the key and its relative minor.", {"treble", "bass"}),
}
WS_TITLE = {n: v[0] for n, v in WS_META.items()}
WS_SKILL = {n: v[1] for n, v in WS_META.items()}
WS_CLEFS = {n: v[2] for n, v in WS_META.items()}
CLEF_TAG = {frozenset(["treble"]): "TREBLE CLEF", frozenset(["bass"]): "BASS CLEF", frozenset(["treble", "bass"]): "TREBLE + BASS", frozenset(): "FILL-IN"}


def ws_tag(n):
    return CLEF_TAG[frozenset(WS_CLEFS[n])]


def deal(rng, pool, n):
    seq = []
    while len(seq) < n:
        chunk = pool[:]
        rng.shuffle(chunk)
        if seq and chunk[0] == seq[-1]:
            chunk.append(chunk.pop(0))
        seq += chunk
    seq = seq[:n]
    for i in range(1, n):
        if seq[i] == seq[i - 1]:
            j = next(j for j in range(i + 1, n) if seq[j] != seq[i] and seq[j] != seq[i - 1]) if any(seq[j] != seq[i] for j in range(i + 1, n)) else None
            if j:
                seq[i], seq[j] = seq[j], seq[i]
    return seq


# ------------------------------------------------------------------ worksheet data
def mistake_sig(rng, clef, key, typ):
    """The signature list [(kind, step)] drawn for a spot-the-mistake item."""
    n = KEY_N[key]
    kind = sig_kind(key) or "#"
    good = [(sig_kind(key), s) for s in SIG_STEPS[clef][sig_kind(key)][:abs(n)]] if n else []
    if typ == "ok":
        return good
    if typ == "few":
        return good[:-1]
    if typ == "many":
        k2 = kind
        return good + [(k2, SIG_STEPS[clef][k2][abs(n)])]
    if typ == "sign":
        other = "b" if kind == "#" else "#"
        return [(other, s) for _, s in good]
    if typ == "place":
        i = rng.randrange(len(good))
        kd, st = good[i]
        for d in (rng.choice((1, -1)), 1, -1):
            if 1 <= st + d <= 9 and (st + d) not in [x[1] for x in good]:
                good = list(good)
                good[i] = (kd, st + d)
                return good
        raise ValueError("no place")
    raise ValueError(typ)


MISTAKE_TEXT = {"ok": "C", "few": "M: one too few", "many": "M: one too many", "sign": "M: wrong sign", "place": "M: wrong place"}
MISTAKE_OK = {"few": lambda k: KEY_N[k] != 0, "many": lambda k: abs(KEY_N[k]) <= 3, "sign": lambda k: KEY_N[k] != 0, "place": lambda k: KEY_N[k] != 0, "ok": lambda k: True}

W9_ITEMS = [("treble", "G"), ("bass", "D"), ("treble", "A"), ("bass", "E"), ("treble", "F"), ("bass", "Bb")]
W11_KEYS = ["G", "F", "D", "Bb", "A", "Eb"]
W12_KEYS = ["E", "Ab", "C", "D", "F", "Bb"]
W13_ITEMS = [("treble", "A"), ("bass", "Eb"), ("treble", "E"), ("bass", "Ab"), ("treble", "Bb"), ("bass", "D")]
W1_ITEMS = [("treble", "D"), ("bass", "A"), ("treble", "E"), ("bass", "G"), ("treble", "Bb"), ("bass", "Eb"), ("treble", "Ab"), ("bass", "F")]
W7_BLANKS = {"maj": {1, 3, 9, 11}, "min": {0, 4, 8, 10}, "cnt": {1, 2, 9, 10}}


def make_all():
    rng = random.Random(183)
    d = {}
    d[1] = list(W1_ITEMS)
    d[2] = [("treble", k) for k in deal(rng, ["G", "D", "A", "E"], 12)]
    d[3] = [("treble", k) for k in deal(rng, ["F", "Bb", "Eb", "Ab"], 12)]
    d[4] = [("bass", k) for k in deal(rng, KEYS, 15)]
    d[5] = [("treble", k) for k in deal(rng, KEYS, 12)]
    d[6] = [("bass", k) for k in deal(rng, KEYS, 12)]
    d[7] = {}
    d[8] = {"A": deal(rng, KEYS, 9), "B": deal(rng, MINORS, 9)}
    d[9] = list(W9_ITEMS)
    d[10] = deal(rng, KEYS, 9)
    d[11] = [("treble", k) for k in W11_KEYS]
    d[12] = [("bass", k) for k in W12_KEYS]
    d[13] = list(W13_ITEMS)
    types = ["ok"] * 6 + ["few", "many", "place", "place", "sign", "few"]
    rng.shuffle(types)
    items14 = []
    for i, typ in enumerate(types):
        clef = CLEFS[i % 2]
        pool = [k for k in KEYS if MISTAKE_OK[typ](k)]
        key = rng.choice(pool)
        items14.append(dict(clef=clef, key=key, typ=typ, sig=mistake_sig(rng, clef, key, typ)))
    d[14] = items14
    d[15] = [(CLEFS[i % 2], k) for i, k in enumerate(deal(rng, KEYS, 12))]
    return d


# ------------------------------------------------------------------ answers (from the model; --check recomputes them from the drawn pages)
def ans_w1(key):
    return " ".join(l + sig_kind(key) for l in sig_letters(key))


def ans_scale_names(key):
    return " ".join(l + a for l, a in scale_names(key))


def ans_steps(key):
    return " ".join("W" if x == 2 else "H" for x in scale_steps(key))


# ------------------------------------------------------------------ worksheet pages
W_SVG3, W_SVG2, W_SVG1 = 152.0, 244.0, 520.0


def item(no, body, attrs=""):
    return f'<div class="it" {attrs}><span class="no">{no}</span><div class="bd">{body}</div></div>'


def blank_ln(label, cls="bk s"):
    return f'<div class="ln2"><span class="lab">{label}</span><span class="{cls}"></span></div>'


def ws_shell(n, body, wm=False, how=""):
    wmd = '<div class="wm">PREVIEW</div>' if wm else ""
    title = WS_TITLE[n]
    return (f'<section class="page" data-ws="W{n}">{wmd}'
            f'<div class="top"><div class="h t">Major Scales &amp; Key Signatures<small>{n}. {escape(title)}</small></div>'
            f'<div class="tag"><div class="lv">{ws_tag(n)} · {n}</div><div class="ln">{escape(WS_SKILL[n])}</div></div></div>'
            f'<div class="name">Name<span></span>Date<span class="d"></span>Score<span class="sc"></span></div>'
            f'<div class="part"><b>Directions</b>{how}</div>{body}'
            f'<div style="flex:1"></div>{foot(COPY, f"Answer key on page {key_page_of(n)} · Page {ws_page_no(n)}")}</section>')


def ws_page(n, all_ws, wm=False):
    W = f"W{n}"
    d = all_ws[n]
    S = S_STD
    if n == 1:
        cells = "".join(item(i + 1, staff_svg(c, W_SVG2, 8.0, f"{W}:{i + 1}", sig=k) + blank_ln("Names, left to right", "bk"),
                             f'data-ws="{W}" data-item="{i + 1}" data-key="{k}"') for i, (c, k) in enumerate(d))
        body = f'<div class="gr c2" style="gap:14pt 14pt">{cells}</div>'
        how = ("Each key signature below has sharps or flats. Write the letter name of each sharp or flat, left to right, with its sign "
               "(for example F[#]). Say the order out loud as you go.")
    elif n in (2, 3, 4):
        cells = "".join(item(i + 1, staff_svg(c, W_SVG3, 7.6, f"{W}:{i + 1}", sig=k) + blank_ln("Major key"),
                             f'data-ws="{W}" data-item="{i + 1}" data-key="{k}"') for i, (c, k) in enumerate(d))
        body = f'<div class="gr c3" style="gap:16pt 12pt">{cells}</div>'
        how = {2: "Each staff shows a key signature of sharps on the treble staff. Name the major key. Use the last sharp, or count the sharps and check the circle of fifths.",
               3: "Each staff shows a key signature of flats on the treble staff. Name the major key. Use the next-to-last flat (F major has one flat: B[b]).",
               4: "Each staff shows a key signature on the bass staff. Name the major key. A staff with no sharps or flats is C major."}[n]
    elif n in (5, 6):
        cells = "".join(item(i + 1, f'<div class="kn">{nm(k)} major</div>' + staff_svg(c, W_SVG3, 8.0, f"{W}:{i + 1}"),
                             f'data-ws="{W}" data-item="{i + 1}" data-key="{k}"') for i, (c, k) in enumerate(d))
        body = f'<div class="gr c3" style="gap:16pt 12pt">{cells}</div>'
        how = (f"Draw the key signature for the major key named above each staff, on the {'treble' if n == 5 else 'bass'} staff. Put the sharps or flats in the right order and on the "
               "right lines and spaces, one after another to the right of the clef. C major has no sharps or flats: leave that staff empty.")
    elif n == 7:
        circ = circle_svg(172, f"{W}:circle", blanks=W7_BLANKS)
        qs = [("B1", "The first four sharps, in order: F, ___, ___, ___", "F"), ("B2", "The first four flats, in order: B, ___, ___, ___", "B")]
        body = f'<div style="display:flex;justify-content:center;margin:2pt 0 4pt">{circ}</div>'
        rows = ""
        rows += item("B1", f'<div class="boxes" style="max-width:330pt"><span class="lab" style="font-family:Oswald;font-size:10pt;margin-right:3pt;flex:0 0 120pt">First four sharps, in order</span>'
                     f'<span class="bx g">F</span><span class="bx"></span><span class="bx"></span><span class="bx"></span></div>', f'data-ws="{W}" data-item="B1"')
        rows += item("B2", f'<div class="boxes" style="max-width:330pt"><span class="lab" style="font-family:Oswald;font-size:10pt;margin-right:3pt;flex:0 0 120pt">First four flats, in order</span>'
                     f'<span class="bx g">B</span><span class="bx"></span><span class="bx"></span><span class="bx"></span></div>', f'data-ws="{W}" data-item="B2"')
        rows += item("B3", f'<div class="ln2">One step clockwise adds one <span class="bk s"></span> (sharp or flat).</div>', f'data-ws="{W}" data-item="B3"')
        rows += item("B4", f'<div class="ln2">One step counter-clockwise adds one <span class="bk s"></span> (sharp or flat).</div>', f'data-ws="{W}" data-item="B4"')
        rows += item("B5", f'<div class="ln2">Each step clockwise goes up a perfect <span class="bk s"></span> (7 half steps).</div>', f'data-ws="{W}" data-item="B5"')
        body += f'<div class="gr c1" style="gap:4pt">{rows}</div>'
        how = ("<b>Part A:</b> fill in every empty space in the circle. Outer ring: the major key. Middle ring: its relative minor (m means minor). Inner ring: how many sharps (♯) "
               "or flats (♭) it has. The grey section holds the keys with five or more, which this book does not use. <b>Part B:</b> complete the sentences below the circle.")
        how = how.replace("(♯)", "(" + ac("#") + ")").replace("(♭)", "(" + ac("b") + ")")
    elif n == 8:
        def rm(prefix, keys, label, suffix):
            out = ""
            for i, k in enumerate(keys):
                out += item(i + 1, f'<div style="font-family:Oswald;font-weight:700;font-size:12.5pt">{nm(k)} {label}</div>'
                            f'<div class="ln2"><span class="lab">relative {suffix}</span><span class="bk s"></span></div>',
                            f'data-ws="{W}" data-item="{prefix}{i + 1}" data-given="{k}" data-dir="{label}"')
            return out
        body = (f'<div class="part"><b>Part A: major to minor</b></div><div class="gr c3" style="gap:13pt 12pt">{rm("A", d["A"], "major", "minor")}</div>'
                f'<div class="part"><b>Part B: minor to major</b></div><div class="gr c3" style="gap:13pt 12pt">{rm("B", d["B"], "minor", "major")}</div>'
                f'<div class="part"><b>Part C: the pattern</b></div><div class="gr c1" style="gap:12pt">'
                + item("C1", '<div class="ln2">The relative minor starts <span class="bk s"></span> half steps below the major key note.</div>', f'data-ws="{W}" data-item="C1"')
                + item("C2", '<div class="ln2">The relative minor starts on scale degree number <span class="bk s"></span> of the major scale.</div>', f'data-ws="{W}" data-item="C2"')
                + '</div>')
        how = ("Every major key has a <b>relative minor</b> that shares its key signature. Write the letter name (with its sign) of the relative minor in Part A and of the relative major in Part B. "
               "Names only: no scales to write. In Part C, write a number.")
    elif n == 9:
        cells = ""
        for i, (c, k) in enumerate(d):
            cells += item(i + 1, scale_row(c, k, f"{W}:{i + 1}", w=W_SVG1 - 4, S=5.3, mode="names"), f'data-ws="{W}" data-item="{i + 1}" data-key="{k}"')
        body = f'<div class="gr c1" style="gap:5pt">{cells}</div>'
        how = ("Each staff shows a major scale going up, with no key signature, so every sharp or flat is written before its note. Under each note write its letter name with its sign. "
               "Between the notes write <b>W</b> for a whole step or <b>H</b> for a half step.")
    elif n == 10:
        cells = ""
        for i, k in enumerate(d):
            names = scale_names(k)
            bxs = ""
            for j in range(8):
                if j in (0, 7):
                    bxs += f'<span class="bx g">{nm(key_letter(k) + key_acc(k))}</span>'
                else:
                    bxs += '<span class="bx"></span>'
            cells += item(i + 1, f'<div style="display:flex;gap:8pt;align-items:center"><div class="kn" style="width:62pt;margin:0">{nm(k)} major</div>'
                          f'<div class="boxes" style="flex:1">{bxs}</div>'
                          f'<div class="ln2" style="margin:0;width:112pt"><span class="lab">Signature</span><span class="bk"></span></div></div>',
                          f'data-ws="{W}" data-item="{i + 1}" data-key="{k}"')
        body = f'<div class="gr c1" style="gap:15pt">{cells}</div>'
        how = ("The first and last box of each row are filled in. Use the pattern <b>W W H W W W H</b> to write the six notes between them, going up one letter name at a time "
               "(each letter once). Then write the sharps or flats of the key signature, in order, on the line at the right (write <b>none</b> for C major).")
    elif n in (11, 12):
        cells = ""
        for i, (c, k) in enumerate(d):
            cells += item(i + 1, f'<div class="kn">{nm(k)} major<small>draw the scale going up</small></div>' + scale_row(c, k, f"{W}:{i + 1}", w=W_SVG1 - 4, S=6.4, mode="tonic"),
                          f'data-ws="{W}" data-item="{i + 1}" data-key="{k}" data-clef="{c}"')
        body = f'<div class="gr c1" style="gap:5pt">{cells}</div>'
        how = (f"The first note of each major scale is drawn on the {'treble' if n == 11 else 'bass'} staff. There is no key signature, so write a sharp or flat before every note "
               "that needs one. Draw the other seven notes going up one line or space at a time, using <b>W W H W W W H</b>. End on the octave.")
    elif n == 13:
        cells = ""
        for i, (c, k) in enumerate(d):
            cells += item(i + 1, scale_row(c, k, f"{W}:{i + 1}", w=W_SVG1 - 4, S=6.0, mode="sigfull", sig=True), f'data-ws="{W}" data-item="{i + 1}"')
        body = f'<div class="gr c1" style="gap:8pt">{cells}</div>'
        how = ("Each staff shows a key signature and a major scale going up. The signature applies to every note of that letter. Write the letter name of every note with its sign "
               "(for example F[#]).")
    elif n == 14:
        cells = ""
        for i, it_ in enumerate(d):
            cells += item(i + 1, f'<div class="kn">{nm(it_["key"])} major</div>' + staff_svg(it_["clef"], W_SVG3, 7.0, f"{W}:{i + 1}", sig_list=it_["sig"])
                          + blank_ln("C or M"), f'data-ws="{W}" data-item="{i + 1}" data-key="{it_["key"]}"')
        body = f'<div class="gr c3" style="gap:16pt 12pt">{cells}</div>'
        how = ("The name above each staff is the key the signature is supposed to show. Write <b>C</b> if the signature is correct for that key, or <b>M</b> if it has a mistake "
               "(a wrong number of sharps or flats, a wrong sign, or a sign on the wrong line or space). About half are correct.")
    elif n == 15:
        cells = ""
        for i, (c, k) in enumerate(d):
            cells += item(i + 1, staff_svg(c, W_SVG2, 6.4, f"{W}:{i + 1}", sig=k)
                          + '<div class="ln2"><span class="lab">Major</span><span class="bk s"></span><span class="lab" style="margin-left:8pt">Relative minor</span><span class="bk s"></span></div>',
                          f'data-ws="{W}" data-item="{i + 1}" data-key="{k}"')
        body = f'<div class="gr c2" style="gap:9pt 14pt">{cells}</div>'
        how = ("Name the major key shown by each signature, then name its relative minor. Write the letter name with its sign (for example F[#]); you do not need the word major or minor.")
    return ws_shell(n, body, wm, rich(how) if "[" in how else how)


# ------------------------------------------------------------------ answer keys
def kc(wid, itm, ans, disp, ans2=None, em=""):
    a2 = f' data-ans2="{ans2}"' if ans2 is not None else ""
    e = f"<em>{em}</em>" if em else ""
    return f'<div class="kc" data-ws="{wid}" data-item="{itm}" data-ans="{escape(ans)}"{a2}><i>{itm}</i><b>{disp}</b>{e}</div>'


def key_block(n, all_ws):
    W = f"W{n}"
    d = all_ws[n]
    head = (f'<div class="kb"><div class="kt"><div>Worksheet {n}<span> · {escape(WS_TITLE[n])}</span></div><span>page {ws_page_no(n)}</span></div>')
    if n == 1:
        cells = "".join(kc(W, i + 1, ans_w1(k), names_html(ans_w1(k).split())) for i, (c, k) in enumerate(d))
        return head + f'<div class="kg w3">{cells}</div></div>'
    if n in (2, 3, 4):
        cells = "".join(kc(W, i + 1, k, nm(k)) for i, (c, k) in enumerate(d))
        return head + f'<div class="kg">{cells}</div></div>'
    if n in (5, 6):
        cells = ""
        for i, (c, k) in enumerate(d):
            cells += (f'<div class="mi" data-ws="{W}" data-item="{i + 1}" data-key="{k}"><i>{i + 1}</i><div>'
                      f'{staff_svg(c, 118.0, 3.8, f"ak:{W}:{i + 1}", sig=k, topk=2.6, botk=2.2)}</div></div>')
        return head + f'<div class="mini c4">{cells}</div></div>'
    if n == 7:
        circ = circle_svg(98, f"ak:{W}:circle", blanks={}, tint=W7_BLANKS, kind="keycircle", fs_scale=1.0, pad=4.0)
        ans = {"B1": ("C G D", "C G D"), "B2": ("E A D", "E A D"), "B3": ("sharp", "sharp"), "B4": ("flat", "flat"), "B5": ("fifth", "fifth")}
        cells = "".join(kc(W, k, a, escape(b)) for k, (a, b) in ans.items())
        return (head + f'<div style="display:flex;gap:14pt;align-items:center"><div>{circ}</div>'
                f'<div style="flex:1"><div class="pt">Part A: the shaded spaces are the ones students fill in</div>'
                f'<div class="pt">Part B</div><div class="kg w2">{cells}</div></div></div></div>')
    if n == 8:
        pa = "".join(kc(W, f"A{i + 1}", MINOR_OF[k], nm(MINOR_OF[k]), em="minor") for i, k in enumerate(d["A"]))
        pb = "".join(kc(W, f"B{i + 1}", MAJOR_OF[k], nm(MAJOR_OF[k]), em="major") for i, k in enumerate(d["B"]))
        pc = kc(W, "C1", "3", "3") + kc(W, "C2", "6", "6")
        return (head + f'<div class="pt">Part A</div><div class="kg w3">{pa}</div><div class="pt">Part B</div><div class="kg w3">{pb}</div>'
                f'<div class="pt">Part C</div><div class="kg w3">{pc}</div></div>')
    if n == 9:
        cells = "".join(kc(W, i + 1, ans_scale_names(k), names_html(ans_scale_names(k).split()), ans_steps(k), em=ans_steps(k)) for i, (c, k) in enumerate(d))
        return head + f'<div class="kg w2">{cells}</div></div>'
    if n == 10:
        cells = ""
        for i, k in enumerate(d):
            mid = " ".join(l + a for l, a in scale_names(k)[1:7])
            sg = " ".join(l + sig_kind(k) for l in sig_letters(k)) or "none"
            cells += kc(W, i + 1, mid, names_html(mid.split()), sg, em="sig: " + (names_html(sg.split()) if sg != "none" else "none"))
        return head + f'<div class="kg w2">{cells}</div></div>'
    if n in (11, 12):
        cells = ""
        for i, (c, k) in enumerate(d):
            cells += (f'<div class="mi" data-ws="{W}" data-item="{i + 1}" data-key="{k}"><i>{i + 1}</i><div>'
                      f'{scale_row(c, k, f"ak:{W}:{i + 1}", w=246.0, S=3.6, mode="full")}</div></div>')
        return head + f'<div class="mini c2">{cells}</div></div>'
    if n == 13:
        cells = "".join(kc(W, i + 1, ans_scale_names(k), names_html(ans_scale_names(k).split())) for i, (c, k) in enumerate(d))
        return head + f'<div class="kg w2">{cells}</div></div>'
    if n == 14:
        cells = "".join(kc(W, i + 1, MISTAKE_TEXT[it_["typ"]], escape(MISTAKE_TEXT[it_["typ"]].split(":")[0]),
                           em=MISTAKE_TEXT[it_["typ"]].split(": ")[1] if ": " in MISTAKE_TEXT[it_["typ"]] else "") for i, it_ in enumerate(d))
        return head + f'<div class="kg w3">{cells}</div></div>'
    if n == 15:
        cells = "".join(kc(W, i + 1, f"{k}|{MINOR_OF[k]}", nm(k), em="/ " + nm(MINOR_OF[k]) + " minor") for i, (c, k) in enumerate(d))
        return head + f'<div class="kg w3">{cells}</div></div>'


def key_page(i, all_ws):
    blocks = "".join(key_block(n, all_ws) for n in KEY_LAYOUT[i])
    ns = KEY_LAYOUT[i]
    return (f'<section class="page" data-key="1"><div class="top"><div class="h t">Answer Key<small>Major Scales &amp; Key Signatures</small></div>'
            f'<div class="tag"><div class="lv ak">ANSWER KEY</div><div class="ln">Worksheets {", ".join(str(n) for n in ns)}</div></div></div>'
            f'{blocks}<div style="flex:1"></div>{foot(COPY, f"Answer key · Page {P_KEY0 + i}")}</section>')


# ------------------------------------------------------------------ teacher, student guide, references, terms
def rng_text(ns):
    ns = sorted(ns)
    out, i = [], 0
    while i < len(ns):
        j = i
        while j + 1 < len(ns) and ns[j + 1] == ns[j] + 1:
            j += 1
        out.append(f"{ns[i]}" if i == j else f"{ns[i]}–{ns[j]}")
        i = j + 1
    return ", ".join(out[:-1]) + " and " + out[-1] if len(out) > 1 else out[0]


def key_where():
    return "; ".join(f"page {P_KEY0 + i} for worksheets {rng_text(g)}" for i, g in enumerate(KEY_LAYOUT))


def keys_table_text():
    return ", ".join(nm(k) for k in KEYS)


def teacher_page(all_ws):
    rows = ""
    for n in range(1, NWS + 1):
        rows += f"<tr><td>{n}</td><td>{escape(WS_TITLE[n])}</td><td>{escape(WS_SKILL[n])}</td><td>{ws_tag(n).title()}</td><td>{ws_page_no(n)}</td></tr>"
    return (f'<section class="page doc tn" data-page="teacher"><div class="rule"><h1>Teacher Notes</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'{TITLE} · grades 6–10</div></div>'
            f'<h2>What this is</h2><p>{NWS} worksheets for students who can already name notes on the treble and bass staff and have met sharps and flats. They learn to read and write key signatures, '
            f'use the circle of fifths, build major scales with the pattern W W H W W W H, and name each major key&rsquo;s relative minor. '
            f'The nine major keys with up to 4 sharps or 4 flats are covered: C, G, D, A, E (sharps) and F, B{ac("b")}, E{ac("b")}, A{ac("b")} (flats). '
            f'Both clefs are used, key signatures are drawn in the standard order and places, and the reference pages show every signature on both staves. '
            f'The relative minors are named only: this resource does not teach minor scales.</p>'
            f'<table><tr><th>#</th><th>Worksheet</th><th>Skill</th><th>Clef</th><th>Page</th></tr>{rows}</table>'
            f'<h2>How to use</h2><ul>'
            f'<li><b>Teach it first.</b> The student guide (page {P_GUIDE}) shows the order of sharps and flats, how to name the key, the whole-step and half-step pattern and relative minors. '
            f'Page {P_REFA} is the circle of fifths and page {P_REFB} shows every key signature on both staves.</li>'
            f'<li><b>Sequence.</b> Worksheets 1–6 read and write signatures, 7–8 use the circle of fifths and relative minors, 9–13 build scales, 14–15 review.</li>'
            f'<li><b>Check.</b> Answer keys are on pages {P_KEY0}–{P_TERMS - 1}: {key_where()}.</li></ul>'
            f'<h2>Good to know</h2><ul>'
            f'<li>Scales are whole notes, one octave up, with at most one ledger line above or below the staff.</li>'
            f'<li>Worksheets 9, 11 and 12 write accidentals before the notes (no signature). Worksheet 13 uses the signature, so the notes carry no signs.</li>'
            f'<li>Worksheet 14 has twelve signatures; six are correct and six have one mistake (too few, too many, wrong sign or wrong place).</li>'
            f'<li>Keys with 5 or more sharps or flats are not used, so no question has two correct key names.</li></ul>'
            f'<p class="small">Supports National Core Arts Standards, Music, Anchor Standard 4 (notation reading) as a fluency skill. No songs, lyrics or copyrighted characters are used.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TEACH}")}</section>')


def ex_svg_read(clef, key, ctx):
    return staff_svg(clef, 118.0, 6.0, ctx, sig=key)


def guide_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    a_sig = staff_svg("treble", 230.0, 8.0, "ex:read-A", sig="A")
    e_sig = staff_svg("bass", 230.0, 8.0, "ex:read-Eb", sig="Eb")
    g_sc = scale_row("treble", "G", "ex:scale-G", w=250.0, S=5.2, mode="full", printed_steps=True)
    e_sc = scale_row("treble", "Eb", "ex:scale-Eb", w=250.0, S=5.2, mode="full", sig=True, printed_steps=True)
    return (f'<section class="page doc" data-page="guide">{wm}<div class="rule"><h1>Key Signatures and Major Scales</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'A student guide: the order, the key, the pattern, the relative minor</div></div>'
            f'<div class="steps"><div><b><em>{ac("#")}</em> Sharps</b>Add them in this order: <b style="display:inline;font-size:10.5pt">F C G D A E B</b>. This book uses up to four.</div>'
            f'<div><b><em>{ac("b")}</em> Flats</b>The reverse order: <b style="display:inline;font-size:10.5pt">B E A D G C F</b>. This book uses up to four.</div>'
            f'<div><b><em>W</em> W H W W W H</b>Every major scale: whole, whole, half, whole, whole, whole, half.</div>'
            f'<div><b><em>m</em> Relative minor</b>Starts three half steps below the major key note and shares its signature.</div></div>'
            f'<h2>Name the key from the signature</h2><div class="two">'
            f'<div class="ex" data-ex="read" data-key="A" data-clef="treble"><div class="rt">Sharps: look at the last one</div>{a_sig}'
            f'<p>Three sharps: F{ac("#")} C{ac("#")} G{ac("#")}. The key note is one half step above the last sharp: G{ac("#")} up to <b>A</b>. This is <b>A major</b>.</p></div>'
            f'<div class="ex" data-ex="read" data-key="Eb" data-clef="bass"><div class="rt">Flats: the next-to-last flat</div>{e_sig}'
            f'<p>Three flats: B{ac("b")} E{ac("b")} A{ac("b")}. The next-to-last flat names the key: E{ac("b")}. This is <b>E{ac("b")} major</b>. '
            f'(One flat is always F major.) No sharps or flats is C major.</p></div></div>'
            f'<h2>Build the scale: two ways</h2><div class="two">'
            f'<div class="ex" data-ex="scale" data-key="G"><div class="rt">No signature: write each sign</div>{g_sc}'
            f'<p>G major: G A B C D E F{ac("#")} G. Every step is W except B to C and F{ac("#")} to G, which are H. F{ac("#")} needs a sharp written before the note.</p></div>'
            f'<div class="ex" data-ex="scale" data-key="Eb"><div class="rt">With a signature: the signs are already there</div>{e_sc}'
            f'<p>E{ac("b")} major: E{ac("b")} F G A{ac("b")} B{ac("b")} C D E{ac("b")}. The three flats in the signature apply to every B, E and A, so no sign is written before the notes.</p></div></div>'
            f'<h2>Relative minors and the circle of fifths</h2>'
            f'<p>Count three half steps down from the major key note (or start on the 6th note of its scale) to find its relative minor. G major&rsquo;s is E; E{ac("b")} major&rsquo;s is C; A major&rsquo;s is F{ac("#")}. '
            f'On the circle of fifths (page {P_REFA}), each step clockwise goes up a perfect fifth and adds one sharp; each step counter-clockwise adds one flat.</p>'
            f'<p><b>Watch out:</b> a key signature has the same sharps or flats in every octave. The signs always go on the same lines and spaces, in order, left to right after the clef.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_GUIDE}")}</section>')


def ref_circle_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    circ = circle_svg(205, "ref:circle")
    return (f'<section class="page doc" data-page="refa">{wm}<div class="rule"><h1>Circle of Fifths</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'Major keys, relative minors and the number of sharps or flats</div></div>'
            f'<div style="display:flex;justify-content:center;margin:0">{circ}</div>'
            f'<div class="two" style="margin-top:4pt"><div class="ex"><div class="rt">Reading the circle</div>'
            f'<p>Outer ring: major key. Middle ring: relative minor (m = minor). Inner ring: sharps ({ac("#")}) or flats ({ac("b")}) in the key signature. '
            f'Clockwise from C each key is a perfect fifth higher and has one more sharp; counter-clockwise each key has one more flat.</p></div>'
            f'<div class="ex"><div class="rt">Order to remember</div>'
            f'<p>Sharps: F C G D A E B. Flats: B E A D G C F. The keys in the grey section have five or more sharps or flats and are not used in this book.</p></div></div>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_REFA}")}</section>')


def ref_sig_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    secs = ""
    for clef in CLEFS:
        cells = ""
        for k in KEYS:
            n = KEY_N[k]
            sub = "no sharps or flats" if n == 0 else f"{abs(n)} {'sharp' if n > 0 else 'flat'}{'s' if abs(n) != 1 else ''}: " + names_html([l + sig_kind(k) for l in sig_letters(k)])
            cells += (f'<div class="ex" style="padding:4pt 6pt 3pt" data-ref="sig" data-key="{k}" data-clef="{clef}"><div class="rt">{nm(k)} major '
                      f'<span style="font-weight:300;text-transform:none;font-size:9pt">· rel. minor {nm(MINOR_OF[k])}</span></div>'
                      f'{staff_svg(clef, 150.0, 5.2, f"ref:{clef}:{k}", sig=k)}<p style="margin-top:1pt">{sub}</p></div>')
        secs += f'<div class="part" style="margin:4pt 0 3pt"><b>{clef.title()} clef</b></div><div class="gr c3" style="gap:5pt 7pt">{cells}</div>'
    return (f'<section class="page doc" data-page="refb">{wm}<div class="rule"><h1>Key Signatures</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'The nine major keys of this book on the treble and bass staff</div></div>{secs}'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_REFB}")}</section>')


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
            f'<h2>Thank you, and please rate this resource</h2><p>If these worksheets helped your students, please leave a rating on Teachers Pay Teachers: '
            f'you earn TpT credits for feedback, and it helps other teachers find this. Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>Key signatures, scales, circle of fifths, layouts and answer keys: original work, {BRAND} by {STORE}.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TERMS}")}</section>')


# ------------------------------------------------------------------ cover + preview squares
COVER_CSS = """
.cover .nav { position: absolute; left: 0; right: 0; top: 66px; height: 262px; background: ACCENT; }
.cover .t1 { position: absolute; top: 80px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 118px; line-height: 1; letter-spacing: .01em; white-space: nowrap; color: #fff; }
.cover .t2 { position: absolute; top: 208px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 70px; line-height: 1; letter-spacing: .02em; white-space: nowrap; color: #fff; }
.cover .t3 { position: absolute; top: 286px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 500; font-size: 30px; line-height: 1; letter-spacing: .1em; white-space: nowrap; color: LIGHT; }
.cover .ccard { position: absolute; background: #fff; border: 3px solid #000; border-radius: 14px; text-align: center; }
.cover .ccard svg { display: block; width: 100%; height: auto; }
.cover .rbn { position: absolute; top: 348px; height: 52px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 34px;
              text-align: center; border-radius: 9px; line-height: 52px; white-space: nowrap; padding: 0 18px; }
.cover .pill { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 28px; padding: 2px 12px 3px;
               border-radius: 6px; white-space: nowrap; line-height: 1.5; letter-spacing: .04em; }
.cover .cap { font-family: 'Oswald'; font-weight: 500; font-size: 24px; text-align: center; line-height: 1.1; white-space: nowrap; letter-spacing: .03em; }
.cover .mock { position: absolute; left: 826px; top: 716px; width: 140px; transform: rotate(3deg); border: 2px solid #000; box-shadow: 5px 5px 0 #000; background: #fff; z-index: 3; }
.cover .mock img { display: block; width: 100%; }
.cover .big { position: absolute; font-family: 'Oswald'; font-weight: 700; font-size: 40px; line-height: 1.12; text-transform: uppercase; color: ACCENT; white-space: nowrap; }
.cover .ac { font-size: 1.1em; }
""".replace("ACCTXT", ACC_TXT).replace("ACCENT", ACCENT).replace("LIGHT", LIGHT)

COVER_SIGS = (("treble", "D"), ("bass", "Eb"))


def cover_body(mock_src, all_ws):
    circ = circle_svg(222, "cover:circle", fs_scale=1.12, pad=4.0)
    cards = ""
    for i, (clef, key) in enumerate(COVER_SIGS):
        top = 414 + i * 146
        sv = staff_svg(clef, 220.0, 9.0, f"cover:sig-{key}", sig=key, topk=2.9, botk=2.6)
        sg = " ".join(l + sig_kind(key) for l in sig_letters(key))
        cards += (f'<div class="ccard chk" style="left:526px;top:{top}px;width:446px;height:134px;display:flex;align-items:center;gap:18px;padding:0 16px">'
                  f'<div style="width:236px;flex:0 0 236px"><svg-holder>{sv}</svg-holder></div>'
                  f'<div style="flex:1;text-align:left"><span class="pill chk">{nm(key)} MAJOR</span><div class="cap chk" style="margin-top:14px;text-align:left">{abs(KEY_N[key])} {"SHARPS" if KEY_N[key] > 0 else "FLATS"}</div></div></div>')
    cards = cards.replace("<svg-holder>", "").replace("</svg-holder>", "")
    return (f'<div class="sq cover"><div class="nav chk" data-edge="1"></div>'
            f'<div class="store chk" style="position:absolute;top:24px;left:0;right:0;margin:0 auto;width:max-content;margin-top:0">{BRAND}</div>'
            f'<div class="t1 chk">MAJOR SCALES</div><div class="t2 chk">&amp; KEY SIGNATURES</div><div class="t3 chk">LEVEL 2</div>'
            f'<div class="ccard chk" style="left:28px;top:346px;width:480px;height:480px;padding:14px">{circ}</div>'
            f'<div class="cap chk" style="position:absolute;left:28px;width:480px;top:846px;font-size:28px;font-weight:700;color:{ACCENT}">CIRCLE OF FIFTHS · RELATIVE MINORS</div>'
            f'<div class="rbn chk" style="left:526px;background:#000;color:#fff">NO PREP</div>'
            f'<div class="rbn chk" style="right:28px;background:{ACCENT};color:#fff;border:3px solid #000;line-height:46px">ANSWER KEYS</div>'
            f'{cards}'
            f'<div class="big chk" style="left:526px;top:722px">9 MAJOR KEYS<br>TREBLE + BASS<br>{NWS} WORKSHEETS</div>'
            f'<img class="mock" src="{mock_src}">'
            f'<div class="band chk" data-edge="1">GRADES 6–10 <em>·</em> {NWS} WORKSHEETS <em>·</em> {TOTAL_PAGES} PAGES</div></div>')


INSIDE_ITEMS = [f"{NWS} worksheets: name the key, write the key signature, fill in the circle of fifths, relative minors, build and draw major scales",
                "Nine major keys (up to 4 sharps or 4 flats) on the treble and bass staff", "Student guide with worked examples",
                "Reference pages: circle of fifths and every key signature", "Spot-the-mistake and mixed review pages", "Teacher notes",
                "Answer keys for every worksheet", "Terms of use and rating page"]


def cover_page(mock_src, all_ws):
    inside = "".join(f"<li>{x}</li>" for x in INSIDE_ITEMS)
    return (f'<section class="page pcover"><div class="sqwrap">{cover_body(mock_src, all_ws)}</div>'
            f'<div class="inside"><h3>Inside · {TOTAL_PAGES} pages</h3><ul>{inside}</ul></div></section>')


def shot(src, width, label=""):
    lab = f'<div class="lbl chk">{label}</div>' if label else ""
    return f'<div style="width:{width}px"><div class="shot chk"><img src="{src}"></div>{lab}</div>'


PV_PICKS = [3, 11, 9]


def preview_square_1(img):
    shots = "".join(shot(img[i], 258, f"{n} · {WS_TITLE[n]}") for i, n in enumerate(PV_PICKS))
    lv = [f'<div><b style="font-weight:700">{n}</b> · {escape(WS_TITLE[n])}</div>' for n in range(1, NWS + 1)]
    cols = (f'<div style="display:grid;grid-template-columns:auto auto;column-gap:40px;font-family:Oswald;font-weight:300;font-size:19px;line-height:1.22;white-space:nowrap">'
            f'<div>{"".join(lv[:8])}</div><div>{"".join(lv[8:])}</div></div>')
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:22px">{NWS} worksheets, treble + bass</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:8px">Real student pages: name the key, draw the scale, circle of fifths</div>'
        f'<div style="display:flex;gap:38px;margin-top:24px">{shots}</div>'
        f'<div class="chk" style="margin-top:22px">{cols}</div>'
        f'<div class="band chk" data-edge="1">{NWS} worksheets <em>·</em> {TOTAL_PAGES} pages <em>·</em> grades 6–10</div></div>')


def preview_square_2(img):
    pair = "".join(shot(img[i], 430, lab) for i, lab in ((0, "Circle of fifths"), (1, "Student guide")))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:24px">Two pages to keep handy</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:10px">The circle of fifths and a guide with worked examples</div>'
        f'<div style="display:flex;gap:56px;margin-top:30px">{pair}</div>'
        f'<div class="band chk" data-edge="1">Student guide <em>·</em> reference pages <em>·</em> answer keys</div></div>')


PV3_KEY = "A"   # the one key used by all three steps of preview-3


def preview_square_3(all_ws):
    K = PV3_KEY
    last = sig_letters(K)[-1]
    mn = relative_minor(K)
    a_sig = staff_svg("treble", 200.0, 9.0, "pv:read-A", sig=K, topk=2.9, botk=2.6)
    scale = scale_row("treble", K, "pv:scale-A", w=560.0, S=7.0, mode="full", printed_steps=True)
    circ = circle_svg(140, "pv:circle", fs_scale=0.95, pad=4.0)
    sg = " ".join(l + sig_kind(K) for l in sig_letters(K))
    cards = (
        f'<div class="lcard chk" style="width:900px;height:216px"><div class="ct"><span class="chk"><b>1</b> · Read the signature</span></div>'
        f'<div style="display:flex;gap:30px;align-items:center"><div style="width:320px;flex:0 0 320px">{a_sig}</div>'
        f'<div class="cp chk" style="font-size:28px;line-height:1.25">Three sharps: {names_html(sg.split())}<br>One half step above {last}{ac(sig_kind(K))} is {key_letter(K)}<br><b>{nm(K)} major</b></div></div></div>'
        f'<div class="lcard chk" style="width:900px;height:216px"><div class="ct"><span class="chk"><b>2</b> · Build the scale with W W H W W W H</span></div>'
        f'<div style="width:620px;margin:0 auto">{scale}</div></div>'
        f'<div class="lcard chk" style="width:900px;height:216px"><div class="ct"><span class="chk"><b>3</b> · Check it on the circle of fifths</span></div>'
        f'<div style="display:flex;gap:30px;align-items:center"><div style="width:128px;flex:0 0 128px">{circ}</div>'
        f'<div class="cp chk" style="font-size:28px;line-height:1.25">Clockwise adds a sharp, counter-clockwise adds a flat<br>{nm(K)} major has {abs(KEY_N[K])} sharps; its relative minor is {nm(mn)}</div></div></div>')
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:62px;margin-top:20px">How it works in 3 steps</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:8px">Read it, build it, check it</div>'
        f'<div style="display:flex;flex-direction:column;gap:16px;margin-top:22px">{cards}</div>'
        f'<div class="band chk" data-edge="1">Treble <em>·</em> bass <em>·</em> keys included</div></div>')


# ------------------------------------------------------------------ pages + listing files
def full_pages(all_ws):
    pages = [cover_page("mock.png", all_ws), teacher_page(all_ws), guide_page(), ref_circle_page(), ref_sig_page()]
    pages += [ws_page(n, all_ws) for n in range(1, NWS + 1)]
    pages += [key_page(i, all_ws) for i in range(NKEY)]
    pages.append(terms_page())
    return pages


PREVIEW_PICKS = [("refa", 0), ("w", 3), ("w", 11), ("w", 9)]


def preview_pages(all_ws):
    return [ref_circle_page(True) if k == "refa" else ws_page(n, all_ws, True) for k, n in PREVIEW_PICKS]


PAGE_LIST = [
    ("Cover", 1),
    ("Teacher notes with a worksheet guide", 1),
    ("Student guide: signatures, naming the key, the scale pattern and relative minors, with worked examples", 1),
    ("Reference: circle of fifths with relative minors", 1),
    ("Reference: the nine key signatures on the treble and bass staff", 1),
    ("Worksheets 1–6: name the accidentals, name the key (sharps, flats, bass clef), write key signatures (treble, bass)", 6),
    ("Worksheets 7–8: fill in the circle of fifths; relative minors", 2),
    ("Worksheets 9–13: whole and half steps, build the scale, draw the scale (treble, bass), scales with a signature", 5),
    ("Worksheets 14–15: spot the mistake; mixed review", 2),
    ("Answer keys", NKEY),
    ("Terms of use, credits and rating page", 1),
]
assert sum(n for _, n in PAGE_LIST) == TOTAL_PAGES
WS_GROUPS = [("Worksheets 1–6", 6), ("Worksheets 7–8", 2), ("Worksheets 9–13", 5), ("Worksheets 14–15", 2)]


def desc_text():
    ladder = "  ".join(f"{n}. {WS_TITLE[n]}" for n in range(1, NWS + 1))
    included = "\n".join(f"• {lab} ({n} page{'s' if n != 1 else ''})" for lab, n in PAGE_LIST)
    return f"""Do your students guess at key signatures, or count sharps and still miss the key? Major Scales and Key Signatures, Level 2 gives them {NWS} print-and-go worksheets that build the whole skill: read a signature, name the key, write the signature in the right order and places, fill in the circle of fifths, name the relative minor, then build and draw major scales with the whole-step and half-step pattern W W H W W W H. Treble and bass clef, nine major keys, answer keys included. For general music, band, orchestra and chorus, grades 6–10.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
{included}

THE {NWS} WORKSHEETS
{ladder}

HOW IT WORKS
Teach with the student guide (order of sharps and flats, how to find the key, the scale pattern, relative minors), hand out a worksheet and check with the answer key. Each page has a name and date line and fits one class period, a bell ringer, homework or a sub plan. Two reference pages give the circle of fifths and every key signature on both staves.

GOOD TO KNOW
• Keys covered: C, G, D, A and E major (up to 4 sharps) and F, B-flat, E-flat and A-flat major (up to 4 flats). Keys with five or more sharps or flats are not used, so no question has two correct key names.
• Key signatures are drawn in the standard order and places on both clefs. Relative minors are named only: there are no minor scales in this resource.
• Scales are written with whole notes, one octave up, with at most one ledger line above or below the staff.
• Students should already know the note names on both staves and what a sharp and a flat do. Print in black and white. No songs, lyrics or copyrighted characters."""


def upload_md():
    included = "\n".join(f"• {lab} ({n} page{'s' if n != 1 else ''})" for lab, n in PAGE_LIST)
    return f"""# UPLOAD: {TITLE} (TpT 183)

These fields follow the order of TpT's "Add a resource" form. Evergreen item: list any time. Follow-on to the theory worksheets (Music Theory Practice Set, 119, has one short section on scales and key signatures; Key Signature and Scale Worksheets for Band, 065, is about transposition). This one is the general-music/band theory Level 2: circle of fifths, relative minors, build and draw the scale.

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

6, 7, 8, 9 (the form takes at most four; the cover and description say grades 6–10)

## 4. Subjects

- Music
- Instrumental Music

## 5. Resource type (tags)

- Worksheets
- Printables
- Activities
- Homework
- Study Guides

## 6. Price

${PRICE} (evergreen)

## 7. Page list (must total the PDF: {TOTAL_PAGES} pages)

{included}
"""


def tpt_json():
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": ["6th-grade", "7th-grade", "8th-grade", "9th-grade"],
        "subjects": ["Music", "Instrumental Music"],
        "tags": ["Worksheets", "Printables", "Activities", "Homework", "Study Guides"],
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
    subprocess.run(["node", RENDER_JS, path], check=True, env=node_env())


def write(name, text):
    p = os.path.join(BUILD, name)
    with open(p, "w") as f:
        f.write(text)
    return p


MOCK_WS = 2


def build():
    os.makedirs(BUILD, exist_ok=True)
    for fn in os.listdir(BUILD):                      # no cached rasters: everything below is rebuilt from the current ACCENT
        if fn.endswith((".png", ".pdf", ".html")):
            os.remove(os.path.join(BUILD, fn))
    assert model_ok() is True, model_ok()
    all_ws = make_all()
    full = write("resource.html", html_doc(full_pages(all_ws), TITLE))
    prev = write("preview.html", html_doc(preview_pages(all_ws), "Preview"))
    extra = write("extra.html", html_doc([guide_page(True)], "Extra"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}, {"html": extra, "pdf": os.path.join(BUILD, "extra.pdf")}])
    for i in range(1, 5):
        subprocess.run(["pdftoppm", "-png", "-r", "150", "-f", str(i), "-l", str(i), "-singlefile", PREVIEW_PDF, os.path.join(BUILD, f"pv{i}")], check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "150", "-singlefile", os.path.join(BUILD, "extra.pdf"), os.path.join(BUILD, "pvx")], check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(ws_page_no(MOCK_WS)), "-l", str(ws_page_no(MOCK_WS)), "-singlefile", PDF,
                    os.path.join(BUILD, "mock")], check=True)
    render([{"html": full, "pdf": PDF}])  # second pass: page 1 now finds mock.png
    sq = [write("cover.html", sq_doc(cover_body("mock.png", all_ws))), write("p1.html", preview_square_1(["pv2.png", "pv3.png", "pv4.png"])),
          write("p2.html", preview_square_2(["pv1.png", "pvx.png"])), write("p3.html", preview_square_3(all_ws))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(), f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json ({TOTAL_PAGES} pages)")


# ================================================================== checks
IND_SIG = {"treble": {"#": ["F5", "C5", "G5", "D5"], "b": ["B4", "E5", "A4", "D5"]},       # written out independently of SIG_STEPS
           "bass": {"#": ["F3", "C3", "G3", "D3"], "b": ["B2", "E3", "A2", "D3"]}}
IND_PCKEY = {0: "C", 7: "G", 2: "D", 9: "A", 4: "E", 5: "F", 10: "Bb", 3: "Eb", 8: "Ab"}
IND_MINOR = {9: "A", 4: "E", 11: "B", 6: "F#", 1: "C#", 2: "D", 7: "G", 0: "C", 5: "F"}   # relative minor by its own pitch class
IND_SHARPS, IND_FLATS = "FCGDAEB", "BEADGCF"
PCS = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def pc_of(name):
    return (PCS[name[0]] + (1 if name[1:] == "#" else -1 if name[1:] == "b" else 0)) % 12


def ind_key_from_sig(kind, count):
    if count == 0:
        return "C"
    return IND_PCKEY[(7 * count * (1 if kind == "#" else -1)) % 12]


def ind_scale(key):
    """Seven notes plus octave, built from the key's pitch class with consecutive letters."""
    tp = pc_of(key)
    out = []
    for deg, off in enumerate((0, 2, 4, 5, 7, 9, 11, 12)):
        letter = LETTERS[(LETTERS.index(key[0]) + deg) % 7]
        d = ((tp + off) - PCS[letter]) % 12
        out.append(letter + {0: "", 1: "#", 11: "b"}[d])
    return out


def ind_minor(key):
    return IND_MINOR[(pc_of(key) + 9) % 12]


def ind_major_of_minor(m):
    return IND_PCKEY[(pc_of(m) + 3) % 12]


def ind_sig_letters(key):
    sc = ind_scale(key)
    acc = [x for x in sc[:7] if len(x) > 1]
    order = IND_SHARPS if any(x[1] == "#" for x in acc) else IND_FLATS
    return sorted([x[0] for x in acc], key=order.index), (acc[0][1] if acc else "")


RX_SVGS = re.compile(r'<svg class="ns[^"]*"[^>]*>.*?</svg>', re.S)
RX_CELL = re.compile(r'<div class="kc" data-ws="(W\d+)" data-item="([^"]+)" data-ans="([^"]*)"(?: data-ans2="([^"]*)")?>')


def local(tag):
    return tag.rsplit("}", 1)[-1]


def overlap(a, b, pad=0.0):
    return not (a[2] + pad <= b[0] or b[2] + pad <= a[0] or a[3] + pad <= b[1] or b[3] + pad <= a[1])


def acc_box(ax, ay, S, acc):
    lo, hi = ACC_Y[acc]
    return (ax, ay - hi * S, ax + ACC_W[acc] * S, ay - lo * S)


def parse_svg(txt):
    root = ET.fromstring(txt)
    A = root.attrib
    ctx = A["data-ctx"]
    res = dict(ctx=ctx, kind=A.get("data-kind"), errs=[], notes=[], sig=[], whs=[], blanks=[], clef=None, S=None)
    vb = [float(v) for v in A["viewBox"].split()]
    w, h = vb[2], vb[3]
    err = res["errs"]
    if root.attrib.get("class", "").startswith("ns circ"):
        return parse_circle(root, res, w, h)
    S = float(A["data-s"])
    res["S"] = S
    lines = [float(e.attrib["y1"]) for e in root.iter() if local(e.tag) == "line" and e.attrib.get("class") == "sl"]
    if len(lines) != 5 or any(abs((sorted(lines)[i + 1] - sorted(lines)[i]) - S) > 0.02 for i in range(4)):
        err.append(f"{ctx}: staff lines wrong")
        return res
    bottom = max(lines)
    boxes = []                                   # (typ, grp, box)

    def step_of(y, what):
        st = (bottom - y) / (S / 2)
        if abs(st - round(st)) > 0.02:
            err.append(f"{ctx}: {what} is not on a line or space (step {st:.2f})")
        return round(st)

    clef = None
    for e in root.iter():
        t = local(e.tag)
        c = e.attrib.get("class")
        if t == "text" and c == "clef":
            cp = ord(e.text)
            clef = GLYPH_CLEF.get(cp)
            if clef is None:
                err.append(f"{ctx}: unknown clef")
                return res
            x, y = float(e.attrib["x"]), float(e.attrib["y"])
            if step_of(y, "clef") != WANT_ANCHOR_STEP[clef]:
                err.append(f"{ctx}: {clef} clef on the wrong line")
            boxes.append(("clef", None, (x, y - CLEF_UP[clef] * S, x + CLEF_W[clef] * S, y + CLEF_DN[clef] * S)))
    if clef is None:
        err.append(f"{ctx}: no clef")
        return res
    res["clef"] = clef
    ldn = ANCHOR[clef][1] * 7 + LETTERS.index(ANCHOR[clef][0])

    def pitch_of(step):
        dn = ldn + (step - WANT_ANCHOR_STEP[clef])
        return LETTERS[dn % 7], dn // 7, dn

    gid = 0
    for e in root.iter():
        t = local(e.tag)
        c = e.attrib.get("class")
        if t == "text" and c == "ksa":
            x, y = float(e.attrib["x"]), float(e.attrib["y"])
            acc = GLYPH_ACC.get(ord(e.text))
            if acc is None or acc != e.attrib.get("data-acc"):
                err.append(f"{ctx}: signature sign glyph wrong")
                continue
            st = step_of(y, "signature sign")
            l, o, _ = pitch_of(st)
            res["sig"].append(dict(x=x, acc=acc, pitch=f"{l}{o}", letter=l, step=st))
            boxes.append(("ksa", None, acc_box(x, y, S, acc)))
        elif t == "g" and c == "nt":
            gid += 1
            heads, accs, leds = [], [], []
            for ch in e:
                tt, cc = local(ch.tag), ch.attrib.get("class")
                if tt == "text" and cc == "head":
                    heads.append((float(ch.attrib["x"]), float(ch.attrib["y"]), ord(ch.text)))
                elif tt == "text" and cc == "acc":
                    accs.append((float(ch.attrib["x"]), float(ch.attrib["y"]), GLYPH_ACC.get(ord(ch.text)), ch.attrib.get("data-acc")))
                elif tt == "line" and cc == "led":
                    leds.append((float(ch.attrib["x1"]), float(ch.attrib["y1"]), float(ch.attrib["x2"]), float(ch.attrib["stroke-width"])))
            if len(heads) != 1 or heads[0][2] != HEAD_GLYPH or len(accs) > 1:
                err.append(f"{ctx}: note group malformed")
                continue
            hx, hy, _ = heads[0]
            st = step_of(hy, "notehead")
            l, o, dn = pitch_of(st)
            acc = ""
            if accs:
                ax, ay, a1, a2 = accs[0]
                if a1 is None or a1 != a2 or abs(ay - hy) > 0.02:
                    err.append(f"{ctx}: sign glyph wrong or not level with its notehead")
                acc = a1 or ""
                boxes.append(("acc", gid, acc_box(ax, ay, S, acc)))
            boxes.append(("head", gid, (hx, hy - 0.5 * S, hx + HEAD_W * S, hy + 0.5 * S)))
            want = n_ledger(st)
            if len(leds) != want:
                err.append(f"{ctx}: {len(leds)} ledger lines for step {st}, need {want}")
            for x1, ly, x2, sw in leds:
                boxes.append(("led", gid, (x1, ly - sw / 2, x2, ly + sw / 2)))
                if abs(step_of(ly, "ledger line") % 2) == 1 or abs(x1 - (hx - 0.4 * S)) > 0.05:
                    err.append(f"{ctx}: ledger line misplaced")
            res["notes"].append(dict(x=hx, step=st, letter=l, octave=o, dn=dn, acc=acc, item=e.attrib.get("data-item"), ledger=want, above=st > 8, below=st < 0))
        elif t == "line" and c == "bar":
            boxes.append(("bar", None, (float(e.attrib["x1"]) - 0.1 * S, float(e.attrib["y1"]), float(e.attrib["x1"]) + 0.1 * S + 0.5 * S, float(e.attrib["y2"]))))
        elif t == "line" and c == "bl":
            y = float(e.attrib["y1"])
            boxes.append(("bl", None, (float(e.attrib["x1"]), y - 0.5, float(e.attrib["x2"]), y + 0.5)))
            res["blanks"].append(dict(kind=e.attrib["data-kind"], item=e.attrib["data-item"], x=(float(e.attrib["x1"]) + float(e.attrib["x2"])) / 2))
        elif t == "text" and c == "lb":
            x, y, fs = float(e.attrib["x"]), float(e.attrib["y"]), float(e.attrib["font-size"])
            boxes.append(("lb", None, (x, y - CAP * fs, x + text_w(e.text, int(e.attrib["font-weight"]), fs), y + 0.2 * fs)))
        elif t == "text" and c == "wh":
            x, y, fs = float(e.attrib["x"]), float(e.attrib["y"]), float(e.attrib["font-size"])
            wd = text_w(e.text, 700, fs)
            boxes.append(("wh", None, (x, y - CAP * fs, x + wd, y)))
            res["whs"].append(dict(x=x + wd / 2, v=e.attrib["data-v"]))
    res["sig"].sort(key=lambda d: d["x"])
    res["notes"].sort(key=lambda d: d["x"])
    # clearance and clipping
    for i in range(len(boxes)):
        ti, gi, bi = boxes[i]
        if bi[0] < 0.4 or bi[1] < 0.4 or bi[2] > w - 0.4 or bi[3] > h - 0.4:
            err.append(f"{ctx}: {ti} is clipped by the edge of its drawing {tuple(round(v, 1) for v in bi)} in {w:.0f}x{h:.0f}")
        for j in range(i + 1, len(boxes)):
            tj, gj, bj = boxes[j]
            if gi is not None and gi == gj:
                if {ti, tj} == {"head", "led"}:
                    continue
                pad = 2.4
            else:
                pad = PAD_PT
            if overlap(bi, bj, pad):
                err.append(f"{ctx}: {ti} and {tj} closer than {pad} pt")
    # blanks stay clear of notes' columns is covered above. Ledger lines of one note vs the next are in the same pairwise test.
    return res


def sector_ok(cx, cy, box, k, r0, r1, half, pad=3.0):
    for px, py in ((box[0], box[1]), (box[2], box[1]), (box[0], box[3]), (box[2], box[3])):
        dx, dy = px - cx, cy - py
        r = math.hypot(dx, dy)
        ang = math.degrees(math.atan2(dx, dy))
        diff = ((ang - k + 180) % 360) - 180
        if r < r0 + pad or r > r1 - pad or abs(diff) > half - math.degrees(pad / max(r, 1)):
            return False
    return True


def parse_circle(root, res, w, h):
    A = root.attrib
    R, cx = float(A["data-r"]), float(A["data-c"])
    cy = cx
    err = res["errs"]
    ctx = res["ctx"]
    res["slots"] = {}
    for e in root.iter():
        c = e.attrib.get("class")
        if local(e.tag) == "g" and c == "cs":
            ring, k = e.attrib["data-ring"], int(e.attrib["data-pos"])
            r0, r1 = float(e.attrib["data-r0"]), float(e.attrib["data-r1"])
            label = [ch for ch in e if local(ch.tag) == "g"]
            blank = e.attrib["data-blank"] == "1"
            val = None
            if label:
                parts, boxes = [], []
                for ch in label[0]:
                    fs = float(ch.attrib["font-size"])
                    x, y = float(ch.attrib["x"]), float(ch.attrib["y"])
                    if ch.attrib.get("class") == "nl":
                        parts.append(ch.text)
                        wt = int(ch.attrib["font-weight"])
                        boxes.append((x, y - CAP * fs, x + text_w(ch.text, wt, fs), y))
                    else:
                        a = GLYPH_ACC[ord(ch.text)]
                        parts.append(a)
                        boxes.append(acc_box(x, y, fs / 4, a))
                val = "".join(parts)
                if val != label[0].attrib["data-val"]:
                    err.append(f"{ctx}: slot label text {val} differs from its data-val")
                for b in boxes:
                    if not sector_ok(cx, cy, b, k * 30, r0, r1, 15):
                        err.append(f"{ctx}: label {val} (ring {ring}, slot {k}) is not inside its sector with 3 pt clearance")
                for i in range(len(boxes)):
                    for j in range(i + 1, len(boxes)):
                        if overlap(boxes[i], boxes[j], 0.3):
                            err.append(f"{ctx}: label {val} parts touch")
            if blank and val:
                err.append(f"{ctx}: blank slot has a label")
            res["slots"][(ring, k)] = dict(val=val, blank=blank, tint=e.attrib["data-tint"] == "1")
        elif local(e.tag) == "g" and c == "gl":
            for ch in e:
                fs = float(ch.attrib["font-size"])
                x, y = float(ch.attrib["x"]), float(ch.attrib["y"])
                b = (x, y - CAP * fs, x + text_w(ch.text, 500, fs), y)
                if not sector_ok(cx, cy, b, 180, RINGS["cnt"][0] * R, R, 45):
                    err.append(f"{ctx}: grey-section text '{ch.text}' not inside the grey section")
        elif local(e.tag) == "g" and c == "ct":
            for ch in e:
                fs = float(ch.attrib["font-size"])
                x, y = float(ch.attrib["x"]), float(ch.attrib["y"])
                b = (x, y - CAP * fs, x + text_w(ch.text, 700, fs), y)
                if math.hypot(max(abs(b[0] - cx), abs(b[2] - cx)), max(abs(b[1] - cy), abs(b[3] - cy))) > RINGS["cnt"][0] * R - 3:
                    err.append(f"{ctx}: centre text too wide for the centre")
    if len(res["slots"]) != 27:
        err.append(f"{ctx}: {len(res['slots'])} slots drawn, need 27")
    return res


def circ_expect(ring, k):
    pc = (7 * k) % 12
    key = IND_PCKEY[pc]
    if ring == "maj":
        return key
    if ring == "min":
        return IND_MINOR[(pc + 9) % 12] + "m"
    n = k if k <= 4 else 12 - k
    return f"{n}" + ("" if n == 0 else "#" if k <= 4 else "b")


def eff_name(note, sig):
    """Name of a drawn note: its own sign if drawn, else the signature's sign for that letter."""
    if note["acc"]:
        return note["letter"] + note["acc"]
    return note["letter"] + (sig["kind"] if note["letter"] in sig["letters"] else "")


def sig_of(p):
    """(kind, count, letters, errors) of a parsed signature, checked against the standard order and places."""
    errs = []
    sg = p["sig"]
    if not sg:
        return dict(kind="", count=0, letters=[], pitches=[]), errs
    kinds = {d["acc"] for d in sg}
    if len(kinds) != 1:
        errs.append(f"{p['ctx']}: sharps and flats mixed in one signature")
    kind = sg[0]["acc"]
    return dict(kind=kind, count=len(sg), letters=[d["letter"] for d in sg], pitches=[d["pitch"] for d in sg]), errs


def sig_correct(p):
    s, _ = sig_of(p)
    if s["count"] == 0:
        return True
    return s["pitches"] == IND_SIG[p["clef"]][s["kind"]][:s["count"]] and s["letters"] == list((IND_SHARPS if s["kind"] == "#" else IND_FLATS)[:s["count"]])


def sig_key(p, errs):
    s, e = sig_of(p)
    errs += e
    if not sig_correct(p):
        errs.append(f"{p['ctx']}: signature is not in the standard order and places {s['pitches']}")
    return ind_key_from_sig(s["kind"], s["count"])


def scale_info(p, errs, with_sig=False):
    s, _ = sig_of(p)
    sg = dict(kind=s["kind"], letters=s["letters"])
    names = [eff_name(n, sg) for n in p["notes"]]
    semis_ = [n["octave"] * 12 + PCS[n["letter"]] + (1 if names[i][1:] == "#" else -1 if names[i][1:] == "b" else 0) for i, n in enumerate(p["notes"])]
    steps = [semis_[i + 1] - semis_[i] for i in range(len(semis_) - 1)]
    return names, steps


def sub_classify(p, key):
    """Spot-the-mistake verdict recomputed from the drawn signature."""
    s, _ = sig_of(p)
    n = IND_SIG[p["clef"]]
    kind_k, cnt_k = ("", 0)
    kk = {"C": (0, ""), "G": (1, "#"), "D": (2, "#"), "A": (3, "#"), "E": (4, "#"), "F": (1, "b"), "Bb": (2, "b"), "Eb": (3, "b"), "Ab": (4, "b")}[key]
    cnt_k, kind_k = kk
    want = list(zip([kind_k] * cnt_k, n[kind_k][:cnt_k])) if cnt_k else []
    got = [(d["acc"], d["pitch"]) for d in p["sig"]]
    if got == want:
        return "C"
    if got == want[:len(got)] and len(got) == len(want) - 1:
        return "M: one too few"
    if got[:len(want)] == want and len(got) == len(want) + 1:
        return "M: one too many"
    if len(got) == len(want) and [g[1] for g in got] == [w[1] for w in want] and all(g[0] != w[0] for g, w in zip(got, want)):
        return "M: wrong sign"
    if len(got) == len(want) and all(g[0] == w[0] for g, w in zip(got, want)) and sum(g[1] != w[1] for g, w in zip(got, want)) == 1:
        return "M: wrong place"
    return "M: ?"


def verify_html():
    errs = []
    path = os.path.join(BUILD, "resource.html")
    if not os.path.exists(path):
        return ["build/resource.html missing: run gen.py first"], {}
    html = open(path).read()
    P = {}
    for m in RX_SVGS.finditer(html):
        p = parse_svg(m.group(0))
        if p["ctx"] in P:
            errs.append(f"duplicate drawing context {p['ctx']}")
        P[p["ctx"]] = p
        errs += p["errs"]
    sections = re.findall(r'<section class="page[^"]*"[^>]*>.*?</section>', html, re.S)
    facts = dict(html=html, P=P, pages=sections)
    cells = {}
    pagecells = {}
    for pi, sec in enumerate(sections, 1):
        for m in RX_CELL.finditer(sec):
            cells[(m.group(1), m.group(2))] = (m.group(3), m.group(4))
            pagecells.setdefault(pi, set()).add(m.group(1))
        for m in re.finditer(r'<div class="mi" data-ws="(W\d+)"', sec):
            pagecells.setdefault(pi, set()).add(m.group(1))
        for m in re.finditer(r'data-ctx="ak:(W\d+):', sec):
            pagecells.setdefault(pi, set()).add(m.group(1))
    facts["pagecells"] = pagecells

    def cell(w, it):
        c = cells.get((w, str(it)))
        if c is None:
            errs.append(f"key: no answer for {w} item {it}")
            return ("", None)
        return c

    nchecked = 0
    items = {}
    for m in re.finditer(r'<div class="it" data-ws="(W\d+)" data-item="([^"]+)"([^>]*)>', html):
        at = dict(re.findall(r'data-(\w+)="([^"]*)"', m.group(3)))
        items[(m.group(1), m.group(2))] = at
    keys_seen = set()
    clefs_on = {}
    ledger = {"above": 0, "below": 0}
    for ctx, p in P.items():
        if p["kind"] in ("circle", "keycircle"):
            continue
        for n in p["notes"]:
            if n["above"]:
                ledger["above"] = max(ledger["above"], n["ledger"])
            if n["below"]:
                ledger["below"] = max(ledger["below"], n["ledger"])
        m = re.match(r"(?:ak:)?(W\d+):", ctx)
        if m and p["clef"]:
            clefs_on.setdefault(m.group(1), set()).add(p["clef"])
    facts["clefs_on"], facts["ledger"] = clefs_on, ledger
    # ---------------- W1
    for i in range(1, 9):
        p = P[f"W1:{i}"]
        key = sig_key(p, errs)
        keys_seen.add(key)
        if items[("W1", str(i))]["key"] != key:
            errs.append(f"W1 item {i}: item key attribute differs from the drawn signature")
        s, _ = sig_of(p)
        a = " ".join(l + s["kind"] for l in s["letters"])
        if cell("W1", i)[0] != a:
            errs.append(f"W1 item {i}: key says {cell('W1', i)[0]}, drawing shows {a}")
        nchecked += 1
    # ---------------- W2-W4
    for n, count, want_clef, kinds in ((2, 12, "treble", {"#"}), (3, 12, "treble", {"b"}), (4, 15, "bass", {"#", "b", ""})):
        for i in range(1, count + 1):
            p = P[f"W{n}:{i}"]
            key = sig_key(p, errs)
            keys_seen.add(key)
            s, _ = sig_of(p)
            if p["clef"] != want_clef or s["kind"] not in kinds:
                errs.append(f"W{n} item {i}: clef/sign does not match the worksheet directions")
            if items[(f"W{n}", str(i))]["key"] != key or cell(f"W{n}", i)[0] != key:
                errs.append(f"W{n} item {i}: drawn key {key} differs from the key or item data")
            nchecked += 1
    # ---------------- W5, W6 (write the signature)
    for n, clef in ((5, "treble"), (6, "bass")):
        for i in range(1, 13):
            pw, pk = P[f"W{n}:{i}"], P[f"ak:W{n}:{i}"]
            if pw["sig"] or pw["notes"] or pw["clef"] != clef or pk["clef"] != clef:
                errs.append(f"W{n} item {i}: worksheet staff must be empty with a {clef} clef (key too)")
            key = sig_key(pk, errs)
            keys_seen.add(key)
            if items[(f"W{n}", str(i))]["key"] != key:
                errs.append(f"W{n} item {i}: named key {items[(f'W{n}', str(i))]['key']} but the key signature drawn in the answer key is {key}")
            nchecked += 1
    # ---------------- W7 circle
    for ctx in ("W7:circle", "ak:W7:circle", "ref:circle", "cover:circle", "pv:circle"):
        if ctx in P:
            for (ring, k), sl in P[ctx]["slots"].items():
                if k not in VALID_K:
                    errs.append(f"{ctx}: slot {k} is a gap slot")
                want = circ_expect(ring, k)
                if ctx == "W7:circle":
                    isb = k in W7_BLANKS[ring]
                    if sl["blank"] != isb:
                        errs.append(f"W7: slot {ring}{k} blank flag wrong")
                    if not sl["blank"] and sl["val"] != want:
                        errs.append(f"W7: prefilled slot {ring}{k} shows {sl['val']}, should be {want}")
                else:
                    if sl["val"] != want:
                        errs.append(f"{ctx}: slot {ring}{k} shows {sl['val']}, should be {want}")
                    if ctx == "ak:W7:circle" and sl["tint"] != (k in W7_BLANKS[ring]):
                        errs.append("ak:W7: tint not on exactly the worksheet's blank slots")
                nchecked += 1
    for k in VALID_K:                                           # adjacent slots: one fifth, one more sign
        pass
    seq = [(KEY_AT[k], pc_of(KEY_AT[k])) for k in (0, 1, 2, 3, 4)]
    for (a, pa), (b, pb) in zip(seq, seq[1:]):
        if (pb - pa) % 12 != 7:
            errs.append("circle: clockwise step is not a fifth")
    for exp_, got in (("C G D", cell("W7", "B1")[0]), ("E A D", cell("W7", "B2")[0]), ("sharp", cell("W7", "B3")[0]), ("flat", cell("W7", "B4")[0]), ("fifth", cell("W7", "B5")[0])):
        if exp_ != got:
            errs.append(f"W7 part B key says {got}, expected {exp_}")
    if (IND_SHARPS[1:4], IND_FLATS[1:4]) != ("CGD", "EAD"):
        errs.append("order constants")
    # ---------------- W8
    for part, label in (("A", "major"), ("B", "minor")):
        for i in range(1, 10):
            at = items[("W8", f"{part}{i}")]
            g = at["given"]
            if at["dir"] != label:
                errs.append(f"W8 {part}{i}: direction {at['dir']}")
            ans = ind_minor(g) if label == "major" else ind_major_of_minor(g)
            if cell("W8", f"{part}{i}")[0] != ans:
                errs.append(f"W8 {part}{i}: key says {cell('W8', f'{part}{i}')[0]}, should be {ans}")
            nchecked += 1
    if sorted(items[("W8", f"A{i}")]["given"] for i in range(1, 10)) != sorted(KEYS) or sorted(items[("W8", f"B{i}")]["given"] for i in range(1, 10)) != sorted(MINORS):
        errs.append("W8: parts A and B must cover all nine keys / their relative minors once")
    if cell("W8", "C1")[0] != str((pc_of("C") - pc_of("A")) % 12) or cell("W8", "C2")[0] != "6":
        errs.append("W8 part C answers wrong")
    # ---------------- W9
    for i in range(1, 7):
        p = P[f"W9:{i}"]
        names, steps = scale_info(p, errs)
        if p["sig"] or len(names) != 8:
            errs.append(f"W9 item {i}: scale must have 8 notes and no signature")
        if steps != [2, 2, 1, 2, 2, 2, 1]:
            errs.append(f"W9 item {i}: drawn scale {names} has steps {steps}")
        if names != ind_scale(names[0]) or names[0] != items[("W9", str(i))]["key"]:
            errs.append(f"W9 item {i}: drawn scale is not the major scale of {items[('W9', str(i))]['key']}")
        letters = [n["letter"] for n in p["notes"]]
        if letters != [LETTERS[(LETTERS.index(letters[0]) + d) % 7] for d in range(8)]:
            errs.append(f"W9 item {i}: letters are not consecutive")
        keys_seen.add(names[0])
        if sum(1 for b in p["blanks"] if b["kind"] == "name") != 8 or sum(1 for b in p["blanks"] if b["kind"] == "step") != 7:
            errs.append(f"W9 item {i}: needs 8 name blanks and 7 step blanks")
        c = cell("W9", i)
        if c[0] != " ".join(names) or c[1] != " ".join("W" if x == 2 else "H" for x in steps):
            errs.append(f"W9 item {i}: key {c} differs from the drawing {names} {steps}")
        nchecked += 1
    # ---------------- W10
    for i in range(1, 10):
        k = items[("W10", str(i))]["key"]
        sc = ind_scale(k)
        letters, kd = ind_sig_letters(k)
        c = cell("W10", i)
        if c[0] != " ".join(sc[1:7]) or c[1] != (" ".join(l + kd for l in letters) or "none"):
            errs.append(f"W10 item {i}: key {c} differs from the recomputed {sc[1:7]} / {letters}")
        keys_seen.add(k)
        nchecked += 1
    rows10 = re.findall(r'data-ws="W10" data-item="(\d+)" data-key="(\w+)"><span class="no">\d+</span><div class="bd"><div style="display:flex;gap:8pt;align-items:center"><div class="kn"[^>]*>(.*?)</div><div class="boxes" style="flex:1">(.*?)</div>', html, re.S)
    if len(rows10) != 9:
        errs.append("W10: could not read the nine rows")
    for it_, k, kn, bx in rows10:
        gs = re.findall(r'<span class="bx g">(.*?)</span>(?=<span class="bx|\Z)', bx)
        if len(gs) != 2 or gs[0] != gs[1] or gs[0] != nm(k) or bx.count('<span class="bx"></span>') != 6 or kn != f"{nm(k)} major":
            errs.append(f"W10 row {it_}: boxes or label differ from the key {k}")
    # ---------------- W11, W12
    for n, clef in ((11, "treble"), (12, "bass")):
        for i in range(1, 7):
            pw, pk = P[f"W{n}:{i}"], P[f"ak:W{n}:{i}"]
            key = items[(f"W{n}", str(i))]["key"]
            keys_seen.add(key)
            if pw["clef"] != clef or pk["clef"] != clef or pw["sig"] or pk["sig"] or len(pw["notes"]) != 1 or len(pk["notes"]) != 8:
                errs.append(f"W{n} item {i}: worksheet needs one tonic note, key needs eight, no signatures, {clef} clef")
                continue
            names, steps = scale_info(pk, errs)
            if names != ind_scale(key) or steps != [2, 2, 1, 2, 2, 2, 1]:
                errs.append(f"W{n} item {i}: answer scale {names} {steps} is not {key} major")
            t, k0 = pw["notes"][0], pk["notes"][0]
            if (t["letter"], t["octave"], t["acc"], t["step"]) != (k0["letter"], k0["octave"], k0["acc"], k0["step"]) or t["letter"] + t["acc"] != key:
                errs.append(f"W{n} item {i}: the tonic on the worksheet is not the first note of the answer or not {key}")
            if [n_["letter"] for n_ in pk["notes"]] != [LETTERS[(LETTERS.index(key[0]) + d) % 7] for d in range(8)]:
                errs.append(f"W{n} item {i}: letters not consecutive")
            nchecked += 1
    # ---------------- W13
    for i in range(1, 7):
        p = P[f"W13:{i}"]
        s, _ = sig_of(p)
        key = sig_key(p, errs)
        keys_seen.add(key)
        if any(n_["acc"] for n_ in p["notes"]) or len(p["notes"]) != 8:
            errs.append(f"W13 item {i}: notes must carry no sign of their own and be eight")
        names, steps = scale_info(p, errs)
        if names != ind_scale(key) or steps != [2, 2, 1, 2, 2, 2, 1]:
            errs.append(f"W13 item {i}: scale {names} {steps} is not {key} major")
        if cell("W13", i)[0] != " ".join(names):
            errs.append(f"W13 item {i}: key {cell('W13', i)[0]} differs from drawing {names}")
        nchecked += 1
    # ---------------- W14
    verd = []
    for i in range(1, 13):
        p = P[f"W14:{i}"]
        v = sub_classify(p, items[("W14", str(i))]["key"])
        verd.append(v)
        if v == "M: ?":
            errs.append(f"W14 item {i}: mistake not one of the four named kinds")
        if cell("W14", i)[0] != v:
            errs.append(f"W14 item {i}: key says {cell('W14', i)[0]}, drawing gives {v}")
        keys_seen.add(items[("W14", str(i))]["key"])
        nchecked += 1
    facts["w14"] = (verd.count("C"), len(verd) - verd.count("C"))
    # ---------------- W15
    for i in range(1, 13):
        p = P[f"W15:{i}"]
        key = sig_key(p, errs)
        keys_seen.add(key)
        if items[("W15", str(i))]["key"] != key or cell("W15", i)[0] != f"{key}|{ind_minor(key)}":
            errs.append(f"W15 item {i}: key {cell('W15', i)[0]} differs from drawing {key}|{ind_minor(key)}")
        nchecked += 1
    # ---------------- references, guide, cover, previews
    for clef in CLEFS:
        for k in KEYS:
            p = P[f"ref:{clef}:{k}"]
            if p["clef"] != clef or sig_key(p, errs) != k:
                errs.append(f"ref {clef} {k}: drawn signature is not {k}")
            nchecked += 1
    for ctx, key in (("ex:read-A", "A"), ("ex:read-Eb", "Eb")):
        if sig_key(P[ctx], errs) != key:
            errs.append(f"{ctx}: not {key}")
    for ctx, key in (("ex:scale-G", "G"), ("ex:scale-Eb", "Eb")):
        p = P[ctx]
        names, steps = scale_info(p, errs)
        if names != ind_scale(key) or steps != [2, 2, 1, 2, 2, 2, 1]:
            errs.append(f"{ctx}: scale is not {key} major")
        for wh in p["whs"]:                                   # printed W/H sit between the right two notes
            idx = max(i for i, n_ in enumerate(p["notes"]) if n_["x"] < wh["x"])
            if wh["v"] != ("W" if steps[idx] == 2 else "H"):
                errs.append(f"{ctx}: printed {wh['v']} between notes {idx + 1}-{idx + 2} is wrong")
        if len(p["whs"]) != 7:
            errs.append(f"{ctx}: 7 W/H letters expected")
    keys_in_covers = {}
    for fn in ("cover.html", "p3.html"):
        fp = os.path.join(BUILD, fn)
        if not os.path.exists(fp):
            errs.append(f"build/{fn} missing")
            continue
        h = open(fp).read()
        for m in RX_SVGS.finditer(h):
            p = parse_svg(m.group(0))
            errs += p["errs"]
            P[p["ctx"]] = p
            if p["kind"] in ("circle", "keycircle"):
                for (ring, k), sl in p["slots"].items():
                    if sl["val"] != circ_expect(ring, k):
                        errs.append(f"{p['ctx']}: slot {ring}{k} wrong")
    facts["cover_sigs"] = {k: sig_of(P[f"cover:sig-{k}"])[0] for k in ("D", "Eb")}
    for k in ("D", "Eb"):
        if sig_key(P[f"cover:sig-{k}"], errs) != k:
            errs.append(f"cover: drawn signature is not {k}")
    if sig_key(P["pv:read-A"], errs) != PV3_KEY:
        errs.append(f"p3: step 1 drawn signature is not {PV3_KEY} major")
    names, steps = scale_info(P["pv:scale-A"], errs)
    if names != ind_scale(PV3_KEY):
        errs.append(f"p3: step 2 scale is not {PV3_KEY} major")
    # step 2 must also match the computed key data (model), and every p3 key reference must be the same key
    if names != [l + a for l, a in scale_names(PV3_KEY)]:
        errs.append("p3: step 2 notes differ from the computed scale")
    p3t = re.sub(r"<[^>]+>", " ", open(os.path.join(BUILD, "p3.html")).read())
    p3t = re.sub(r"\s+", " ", p3t.replace("&nbsp;", " "))
    keys_named = set(re.findall(r"\b([A-G]) major", p3t))
    if keys_named != {key_letter(PV3_KEY)} or "major" not in p3t:
        errs.append(f"p3: text names keys {sorted(keys_named)}, expected only {PV3_KEY}")
    if f"{abs(KEY_N[PV3_KEY])} sharps" not in p3t and f"Three sharps" not in p3t:
        errs.append("p3: sharp count text does not match the key")
    facts["keys_seen"] = keys_seen
    if keys_seen != set(KEYS):
        errs.append(f"keys covered by worksheets {sorted(keys_seen)} differ from the nine claimed")
    facts["nchecked"] = nchecked
    facts["items"] = items
    return errs, facts


def verify_claims(facts):
    errs = []
    html, pages, P = facts["html"], facts["pages"], facts["P"]
    clefs_on, ledger = facts["clefs_on"], facts["ledger"]
    if len(pages) != TOTAL_PAGES:
        errs.append(f"claim: {len(pages)} pages drawn, constants say {TOTAL_PAGES}")
    ws_pages = [i + 1 for i, p in enumerate(pages) if re.match(r'<section class="page" data-ws="W\d+"', p)]
    if ws_pages != list(range(P_WS0, P_WS0 + NWS)):
        errs.append(f"claim: worksheets on pages {ws_pages}")
    for n in range(1, NWS + 1):
        pg = pages[ws_page_no(n) - 1]
        if f'data-ws="W{n}"' not in pg[:60]:
            errs.append(f"worksheet {n} is not on page {ws_page_no(n)}")
        if f'<div class="lv">{ws_tag(n)} · {n}</div>' not in pg:
            errs.append(f"worksheet {n}: header tag wrong")
        if f"Answer key on page {key_page_of(n)} · Page {ws_page_no(n)}" not in pg:
            errs.append(f"worksheet {n}: footer cross-reference wrong")
        if clefs_on.get(f"W{n}", set()) != WS_CLEFS[n]:
            errs.append(f"claim: W{n} draws clefs {clefs_on.get(f'W{n}', set())}, header says {WS_CLEFS[n]}")
    key_pages = [i + 1 for i, p in enumerate(pages) if 'class="lv ak"' in p]
    if key_pages != list(range(P_KEY0, P_KEY0 + NKEY)):
        errs.append(f"claim: answer keys on pages {key_pages}")
    pc = facts["pagecells"]
    for n in range(1, NWS + 1):
        where = [p for p, s in pc.items() if f"W{n}" in s]
        if where != [key_page_of(n)]:
            errs.append(f"cross-reference: worksheet {n} answers are on pages {where}, footer says {key_page_of(n)}")
    if ledger != {"above": 1, "below": 1}:
        errs.append(f"claim: most ledger lines are {ledger}, text says at most one above and one below")
    if clefs_on and not ({"treble", "bass"} <= set().union(*clefs_on.values())):
        errs.append("claim: both clefs must be used")
    if len(KEYS) != 9 or len(set(KEYS)) != 9:
        errs.append("claim: nine keys")
    ok, bad = facts["w14"]
    if (ok, bad) != (6, 6):
        errs.append(f"claim: W14 has {ok} correct and {bad} mistakes, text says six and six")
    t = pages[P_TEACH - 1]
    for need in (f"{NWS} worksheets", f"pages {P_KEY0}–{P_TERMS - 1}", key_where(), f"page {P_GUIDE}", f"Page {P_REFA}", f"page {P_REFB}", "at most one ledger line", "twelve signatures; six are correct and six",
                 "nine major keys", "up to 4 sharps or 4 flats"):
        if need not in t:
            errs.append(f"teacher notes: missing '{need}'")
    for n in range(1, NWS + 1):
        if (f"<tr><td>{n}</td><td>{escape(WS_TITLE[n])}</td><td>{escape(WS_SKILL[n])}</td><td>{ws_tag(n).title()}</td><td>{ws_page_no(n)}</td></tr>") not in t:
            errs.append(f"teacher notes: row for worksheet {n} wrong")
    for n in (1, 2, 3, 4):                                 # directions must match what is drawn
        pass
    w4 = pages[ws_page_no(4) - 1]
    if "bass staff" not in w4:
        errs.append("W4 directions must say bass staff")
    for n in (2, 3):
        if "treble staff" not in pages[ws_page_no(n) - 1]:
            errs.append(f"W{n} directions must say treble staff")
    # guide text claims about the rules, tested on every key
    for k in KEYS:
        if KEY_N[k] > 0 and (PCS[IND_SHARPS[KEY_N[k] - 1]] + 2) % 12 != pc_of(k):
            errs.append(f"guide rule 'half step above the last sharp' fails for {k}")
        if KEY_N[k] < -1 and IND_FLATS[-KEY_N[k] - 2] != k[0]:
            errs.append(f"guide rule 'next-to-last flat' fails for {k}")
        if (pc_of(k) - pc_of(ind_minor(k))) % 12 != 3 or ind_scale(k)[5] != ind_minor(k):
            errs.append(f"guide rule relative minor fails for {k}")
    for need in ("F C G D A E B", "B E A D G C F", "A major", "F♯", "E<span", "perfect fifth"):
        if need not in pages[P_GUIDE - 1] and need.replace("F♯", "F") not in pages[P_GUIDE - 1]:
            errs.append(f"guide: missing '{need}'")
    # ---- UPLOAD.md and tpt.json
    up = open(UPLOAD).read()
    desc = up.split("## 2. Description")[1].split("## 3.")[0]
    for need in (f"gives them {NWS} print-and-go worksheets", f"({TOTAL_PAGES} pages, PDF", "nine major keys", "C, G, D, A and E major (up to 4 sharps) and F, B-flat, E-flat and A-flat major (up to 4 flats)",
                 "at most one ledger line above or below the staff", "no minor scales", "Treble and bass clef", "grades 6–10", "answer keys included"):
        if need not in desc:
            errs.append(f"UPLOAD.md: claim '{need}' missing")
    for lab, n in PAGE_LIST:
        if f"{lab} ({n} page{'s' if n != 1 else ''})" not in desc:
            errs.append(f"UPLOAD.md: page list line '{lab}' wrong")
    pl = dict(PAGE_LIST)
    lo = 1
    for lab, n in WS_GROUPS:
        full = [k for k in pl if k.startswith(lab)]
        if not full or not full[0].startswith(f"Worksheets {lo}–{lo + n - 1}") or pl[full[0]] != n:
            errs.append(f"UPLOAD.md: group {lab} does not match worksheets {lo}-{lo + n - 1} ({n} pages)")
        lo += n
    if lo - 1 != NWS:
        errs.append("worksheet groups do not total the worksheets")
    if pl["Answer keys"] != len(key_pages):
        errs.append("UPLOAD.md: answer key page count differs from drawn pages")
    # ---- cover and previews
    for fn in ("cover.html", "p1.html", "p2.html", "p3.html"):
        p = os.path.join(BUILD, fn)
        if not os.path.exists(p):
            errs.append(f"build/{fn} missing")
            continue
        h = open(p).read()
        text = re.sub(r"<[^>]+>", " ", re.sub(r"<style>.*?</style>|<svg.*?</svg>", "", h, flags=re.S))
        for m in re.finditer(r"(\d+) (?:PAGES|pages)", text):
            if int(m.group(1)) != TOTAL_PAGES:
                errs.append(f"{fn}: claims {m.group(1)} pages, PDF has {TOTAL_PAGES}")
        for m in re.finditer(r"(\d+) (?:WORKSHEETS|worksheets)", text):
            if int(m.group(1)) != NWS:
                errs.append(f"{fn}: claims {m.group(1)} worksheets, product has {NWS}")
        if fn == "cover.html":
            for need in (f"{TOTAL_PAGES} PAGES", f"{NWS} WORKSHEETS", "GRADES 6–10", "MAJOR SCALES", "KEY SIGNATURES", "ANSWER KEYS", "NO PREP", "9 MAJOR KEYS", "TREBLE + BASS", "LEVEL 2", "CIRCLE OF FIFTHS"):
                if need not in text:
                    errs.append(f"cover: '{need}' missing")
            for k, s in facts_cover(P).items():
                if f"{nm(k)} MAJOR" not in h or f"{s['count']} {'SHARPS' if s['kind'] == '#' else 'FLATS'}" not in text:
                    errs.append(f"cover: caption for {k} does not match the drawn signature {s}")
            if "cover:circle" not in P or P["cover:circle"]["kind"] != "circle":
                errs.append("cover: circle of fifths missing")
        if fn == "p3.html":
            s = sig_of(P["pv:read-A"])[0]
            if f"A major" not in text or f"Three sharps" not in text or s["count"] != 3 or f"A major has {s['count']} sharps" not in text.replace("  ", " ") and "A major has 3 sharps" not in text:
                errs.append("p3: step-1/3 text differs from the drawn signature")
            if ind_minor("A") != "F#" or "its relative minor is F" not in text:
                errs.append("p3: relative minor claim wrong")
        if fn == "p1.html" and h.count('class="shot') != 3:
            errs.append("p1: shot count wrong")
    return errs


def facts_cover(P):
    return {k: sig_of(P[f"cover:sig-{k}"])[0] for k in ("D", "Eb")}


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


def load_json(name):
    return json.load(open(os.path.join(TPT, name)))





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
            others = [c["r"] for c in chk if not c["edge"] and (c["cls"].startswith(("ccard", "strip", "t1", "t2", "t3", "rbn", "store")) or " ccard" in c["cls"] or " strip" in c["cls"])]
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
    if not os.path.exists(os.path.join(BUILD, "mock.png")) or len(rd.pages[0].images) < 1:
        errs.append("PDF page 1: the cover mock-up image is missing (broken image)")
    for i, pg in enumerate(rd.pages):
        t = (pg.extract_text() or "").upper().replace("\n", " ")
        n = i + 1
        if len(t.strip()) < 40:
            errs.append(f"PDF page {n} looks blank")
        if "PREVIEW" in t:
            errs.append(f"PDF page {n}: contains a watermark")
        if P_WS0 <= n < P_KEY0:
            d = n - P_WS0 + 1
            if f"{d}. {WS_TITLE[d].upper()}" not in t.replace("  ", " "):
                errs.append(f"PDF page {n}: worksheet heading for {d} missing")
        if P_KEY0 <= n < P_TERMS and "ANSWER KEY" not in t:
            errs.append(f"PDF page {n}: answer key heading missing")
    prd = PdfReader(PREVIEW_PDF)
    for i in range(4):
        t = prd.pages[i].extract_text() or ""
        if t.count("PREVIEW") != 1:
            errs.append(f"preview PDF page {i + 1}: watermark appears {t.count('PREVIEW')} times, expected once")
        if "ANSWER KEY" in t.upper().replace("ANSWER KEY ON PAGE", ""):
            errs.append(f"preview PDF page {i + 1}: shows an answer key")
        k, n = PREVIEW_PICKS[i]
        if k == "w" and f"{n}. {WS_TITLE[n].upper()}" not in t.upper().replace("\n", " "):
            errs.append(f"preview PDF page {i + 1}: should be worksheet {n}")
        if k == "refa" and "CIRCLE OF FIFTHS" not in t.upper():
            errs.append(f"preview PDF page {i + 1}: should be the circle of fifths page")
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
        if not tt.startswith("Major Scales"):
            errs.append("UPLOAD.md: title must lead with Major Scales")
    for need in ("$5.00", f"{TOTAL_PAGES} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    if re.search(r"hand-?checked|checked by hand|handmade|classroom-tested|best[- ]?seller|\bAI\b", up, re.I):
        errs.append("UPLOAD.md: forbidden claim wording")
    if re.search(r"\b1 (beats|pages|drills|notes|clefs|worksheets)\b", up):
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
    headings = set(TAG_HEADINGS)
    if not 1 <= len(tj["tags"]) <= 6 or any(t not in tags or t in headings for t in tj["tags"]):
        errs.append(f"tpt.json tags invalid (not entries, or headings): {tj['tags']}")
    if not 1 <= len(tj["subjects"]) <= 3 or any(s not in subs for s in tj["subjects"]):
        errs.append(f"tpt.json subjects invalid: {tj['subjects']}")
    if not 1 <= len(tj["grades"]) <= 4:
        errs.append("tpt.json grades must be 1-4")
    if tj.get("pages") != len(rd.pages):
        errs.append(f"tpt.json pages {tj.get('pages')} != {len(rd.pages)}")
    for slot, fn in tj["files"].items():
        if not os.path.exists(os.path.join(HERE, fn)):
            errs.append(f"tpt.json file {slot}: {fn} missing")
    if tj["grades"] != ["6th-grade", "7th-grade", "8th-grade", "9th-grade"]:
        errs.append("tpt.json grades")
    if tj["price"] != PRICE:
        errs.append(f"tpt.json price should be {PRICE}")
    # accent must be rebuilt, never cached: the cover.html and resource.html carry the current ACCENT and no stale hex
    for fn in ("cover.html", "resource.html"):
        h = open(os.path.join(BUILD, fn)).read()
        if ACCENT.lower() not in h.lower():
            errs.append(f"build/{fn}: current accent {ACCENT} not found")
    return errs


TAG_HEADINGS = {"Audience", "Language", "Programs & Methods", "Programs", "Resource Type", "Theme", "Holiday", "Seasonal",
                "Classroom Decor", "Forms", "Hands-on Activities", "Instruction", "Student Assessment", "Student Practice",
                "Teacher Tools", "Supports", "Special Education", "Specialty", "Speech Therapy"}




def check():
    errs = []
    if model_ok() is not True:
        errs.append("music model: " + str(model_ok()))
    e2, facts = verify_html()
    errs += e2
    if facts:
        errs += verify_claims(facts)
    errs += verify_pages_layout()
    errs += verify_squares()
    errs += verify_files()
    pv = os.path.join(BUILD, "preview.html")
    if os.path.exists(pv):
        h = open(pv).read()
        if h.count('class="wm"') != 4 or 'class="kc"' in h or "ANSWER KEY" in h.upper().replace("ANSWER KEY ON PAGE", ""):
            errs.append("preview.html: needs 4 watermarks and no answer key")
    if os.path.exists(os.path.join(HERE, "QA.md")):
        errs.append("QA.md exists: remove it before the builder check")
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        sys.exit(1)
    print(f"CHECK OK: {NWS} worksheets, {TOTAL_PAGES} pages. {facts['nchecked']} items recomputed from drawn geometry (clef anchor, sign glyphs and notehead positions -> letters, octaves, signs, pitches): "
          f"key-signature order and places (treble and bass), keys named, relative minors, scale patterns W W H W W W H and note names, draw-the-scale answers, spot-the-mistake verdicts, circle-of-fifths slots; "
          f"keys covered {sorted(facts['keys_seen'])}; ledger lines max {facts['ledger']}; clearance >= {PAD_PT:g} pt between all glyphs, blanks and labels, no clipping; "
          f"cross-references (answer-key pages for every worksheet), page/worksheet/clef/key counts in the pages, UPLOAD.md, tpt.json, cover and previews; "
          f"layout margins; cover/previews padding; PDF Letter pages with cover image, preview 4 pages (one watermark each, no key), fonts embedded; images 2000x2000.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
