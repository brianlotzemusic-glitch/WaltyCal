#!/usr/bin/env python3
"""Solfege Sight-Singing Worksheets (TpT 188): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify melodies, syllables, keys, bars, answer keys, drawn geometry, layout, clipping, claims, pages, fonts and files

Structure follows tpt/183-major-scales-and-key-signatures-level-2/gen.py (Bravura notation, geometry checker, cover/preview frame).
Scope: movable-do solfege (do re mi fa sol la ti do) in seven major keys on the treble staff: C; G D A (1-3 sharps); F B-flat E-flat (1-3 flats), 4/4, quarter and half notes.
Model: a note on the staff is a step (0 = bottom line E4, +1 per line/space); a key is drawn as Bravura sign glyphs after the clef; do = the key note.
`--check` does not trust the generator: it parses every drawn staff in build/resource.html (clef glyph -> anchor pitch G4, sign glyph and notehead positions -> letter, octave;
stem and head glyphs -> durations; barlines -> bars) and recomputes from that geometry alone: the key of each signature, the solfege syllable of every note
(do = the key note, checked against the major-scale pitch classes), that every melody lies between low do and high do and ends on do, that every bar adds up to 4 beats,
that stems point the right way, every answer-key cell, every label printed under a note, and every countable claim (pages, worksheets, keys, cross-references).
It also tests clear space (>= 3 pt, more than 8 px at 250 dpi) between every pair of drawn things and clipping. Nothing is cached: all rasters are rebuilt on every run.
Rendering: Playwright + Chromium (HTML/SVG -> PDF/PNG) with the OFL fonts in ../fonts. No audio is made or claimed.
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

SLUG = "solfege-sight-singing-worksheets"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#1783D1"    # sky blue (hue about 205): covers 174-187 are rose, yellow, slate, sand, red, tangerine, purple, wine, green, navy, lime, teal, cocoa, magenta
ACC_TXT = "#0B5C97"   # darker sky blue for small text on white
LIGHT = "#9ED4F5"     # light tint for dots on the black band
TITLE = "Solfege Sight-Singing Worksheets"
UPLOAD_TITLE = "Solfege Sight-Singing Worksheets | Do Re Mi Major Scale & Name the Key | Gr 3-8"
PRICE = "4.50"

# ------------------------------------------------------------------ music model
LETTERS = "CDEFGAB"
PCS = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
BASE_DN = 4 * 7 + LETTERS.index("E")        # bottom line of the treble staff is E4
ANCHOR_DN = 4 * 7 + LETTERS.index("G")      # G clef -> G4
WANT_ANCHOR_STEP = 2                         # G4 is the 2nd line, step 2
CLEF_GLYPH = 0xE050
CLEF_W, CLEF_UP, CLEF_DN = 2.684, 4.392, 2.633
HEAD_B, HEAD_H = 0xE0A4, 0xE0A3              # Bravura black and half notehead
HEAD_W = 1.18
STEM_SW = 0.12
STEM_LEN = 3.5
STEM_ANCH = 0.168
TS4 = 0xE084
ACC_GLYPH = {"#": 0xE262, "b": 0xE260}
GLYPH_ACC = {v: k for k, v in ACC_GLYPH.items()}
ACC_W = {"#": 0.996, "b": 0.904}
ACC_Y = {"#": (-1.392, 1.4), "b": (-0.7, 1.756)}
PAD_PT = 3.0          # clear space between any two drawn things (> 8 px at 250 dpi = 2.3 pt)
SYL = ["do", "re", "mi", "fa", "sol", "la", "ti"]
PRIME = "\u2032"

KEYS = ["C", "G", "D", "A", "F", "Bb", "Eb"]
KEY_N = {"C": 0, "G": 1, "D": 2, "A": 3, "F": -1, "Bb": -2, "Eb": -3}
SIG_STEPS = {"#": [8, 5, 9, 6], "b": [4, 7, 3, 6]}     # F5 C5 G5 D5 / B4 E5 A4 D5
ORDER_SHARPS, ORDER_FLATS = "FCGD", "BEAD"
TONIC_STEP = {"C": -2, "G": 2, "D": -1, "A": 3, "F": 1, "Bb": 4, "Eb": 0}   # low do: C4 G4 D4 A4 F4 Bb4 Eb4
KEY_WORD = {"C": "no sharps or flats", "G": "1 sharp", "D": "2 sharps", "A": "3 sharps", "F": "1 flat", "Bb": "2 flats", "Eb": "3 flats"}
MAJOR_SEMI = [0, 2, 4, 5, 7, 9, 11]


def key_letter(k):
    return k[0]


def sig_kind(k):
    return "#" if KEY_N[k] > 0 else "b" if KEY_N[k] < 0 else ""


def sig_letters(k):
    n = abs(KEY_N[k])
    return list((ORDER_SHARPS if KEY_N[k] > 0 else ORDER_FLATS)[:n])


def letter_of(step):
    return LETTERS[(BASE_DN + step) % 7]


def octave_of(step):
    return (BASE_DN + step) // 7


def n_ledger(step):
    if step < 0:
        return (-step) // 2
    if step > 8:
        return (step - 8) // 2
    return 0


def key_pc(k):
    return (PCS[key_letter(k)] + (-1 if k[1:] == "b" else 0)) % 12


def degree_pc_ok(k, d):
    """Independent pitch-class test: the drawn letter plus the signature's sign must be the d-th major-scale pitch."""
    st = TONIC_STEP[k] + d
    l = letter_of(st)
    acc = 1 if (KEY_N[k] > 0 and l in sig_letters(k)) else -1 if (KEY_N[k] < 0 and l in sig_letters(k)) else 0
    return (PCS[l] + acc) % 12 == (key_pc(k) + MAJOR_SEMI[d % 7]) % 12


def model_ok():
    sigs = set()
    for k in KEYS:
        if letter_of(TONIC_STEP[k]) != key_letter(k):
            return f"{k}: low do is on {letter_of(TONIC_STEP[k])}"
        if len(sig_letters(k)) != abs(KEY_N[k]):
            return f"{k}: signature letters"
        kind = sig_kind(k)
        for i, l in enumerate(sig_letters(k)):
            if letter_of(SIG_STEPS[kind][i]) != l:
                return f"{k}: signature place {i}"
        for d in range(8):
            if not degree_pc_ok(k, d):
                return f"{k}: degree {d} is not the major-scale pitch"
            st = TONIC_STEP[k] + d
            if n_ledger(st) > 1:
                return f"{k}: degree {d} needs {n_ledger(st)} ledger lines"
        sigs.add(tuple(sig_letters(k)) + (kind,))
    if len(sigs) != len(KEYS):
        return "two keys share a signature"
    return True


# ------------------------------------------------------------------ fonts and text metrics
def _font(fontfile):
    f = TTFont(os.path.join(FONTS, fontfile))
    return f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm


OSW = {w: _font(f"oswald-latin-{w}-normal.woff2") for w in (300, 500, 700)}
CAP = 0.81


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


_BRV = TTFont(os.path.join(FONTS, "bravura.woff2"))
_CM, _GL = _BRV.getBestCmap(), _BRV["glyf"]


def gbox(cp):
    """Ink box of a Bravura glyph in staff spaces: (xmin, ymin, xmax, ymax), y up from the baseline."""
    g = _GL[_CM[cp]]
    return g.xMin / 250.0, g.yMin / 250.0, g.xMax / 250.0, g.yMax / 250.0


TS_BOX = gbox(TS4)
TS_W = TS_BOX[2] - TS_BOX[0]

# ------------------------------------------------------------------ staff drawing
TOPK = 2.7
LBL_K = 4.2          # label baseline, staff spaces below the bottom line
LINE_K = 4.5         # blank line, staff spaces below the bottom line
ZONE_K = 5.0         # svg bottom, staff spaces below the bottom line


def sig_pitch(S):
    return S * 1.0 + max(0.6 * S, 3.0)


def clef_end(S):
    return 3.0 + CLEF_W * S


def sig_x(S, i):
    return clef_end(S) + max(1.0 * S, 3.5) + i * sig_pitch(S)


def sig_end(S, n):
    return sig_x(S, n - 1) + ACC_W["#"] * S if n else clef_end(S)


def ts_x(S, n):
    return sig_end(S, n) + max(1.0 * S, 3.5)


def staff_geom(S, key, w, nbars):
    n = abs(KEY_N[key])
    x_ts = ts_x(S, n)
    x_ts_end = x_ts + TS_W * S
    start = x_ts_end + max(0.8 * S, 3.5)
    end = w - 2 - 1.0 * S
    wb = (end - start) / (4 * nbars)
    return x_ts, start, wb, end


def labels_of(degs, primes):
    out = []
    for d in degs:
        s = SYL[d % 7]
        if primes and d == 7:
            s += PRIME
        out.append(s)
    return out


def melody_svg(ctx, key, degs, durs, kind, w=505.0, S=6.0, mode="", lbl_fs=None, zone=None, mel="", extra_attrs=""):
    """One staff with a 4/4 melody. kind:
    blank   a blank line under every note
    given   like blank, but the notes listed in `given` (set of indices) already show their syllable
    ans     every syllable printed under its note (no lines)
    draw    only the first note drawn; every slot has its syllable printed; the student draws the rest (quarters only)
    lab     no lines; only the notes listed in `given` show their syllable
    """
    given = ()
    if isinstance(kind, tuple):
        kind, given = kind
    assert sum(durs) % 4 == 0 and len(degs) == len(durs)
    nbars = sum(durs) // 4
    top = TOPK * S
    bottom = top + 4 * S
    zone_k = zone if zone is not None else ZONE_K
    h = bottom + zone_k * S
    n = abs(KEY_N[key])
    x_ts, start, wb, end = staff_geom(S, key, w, nbars)
    o = [f'<svg class="ns" data-ctx="{ctx}" data-s="{S}" data-kind="{kind}" data-key="{key}" data-mel="{mel}" xmlns="http://www.w3.org/2000/svg" '
         f'viewBox="0 0 {fx(w)} {fx(h)}" width="{fx(w)}pt" height="{fx(h)}pt" style="display:block">']
    for k in range(5):
        y = top + k * S
        o.append(f'<line class="sl" x1="2.00" y1="{fx(y)}" x2="{fx(w - 2)}" y2="{fx(y)}" stroke="#000" stroke-width="{fx(0.13 * S)}"/>')
    yc = top + 4 * S - WANT_ANCHOR_STEP * S / 2
    o.append(gl(CLEF_GLYPH, 3.0, yc, 4 * S, "clef"))
    if n:
        kd = sig_kind(key)
        for i in range(n):
            y = top + 4 * S - SIG_STEPS[kd][i] * S / 2
            o.append(gl(ACC_GLYPH[kd], sig_x(S, i), y, 4 * S, "ksa", "#000", f' data-acc="{kd}"'))
    for j, cy in enumerate((top + 1 * S, top + 3 * S)):
        base = cy + (TS_BOX[1] + TS_BOX[3]) / 2 * S
        o.append(gl(TS4, x_ts - TS_BOX[0] * S, base, 4 * S, "ts", "#000", f' data-row="{j}"'))
    # bars
    for b in range(1, nbars):
        bx = start + 4 * wb * b
        o.append(f'<line class="bar" x1="{fx(bx)}" y1="{fx(top)}" x2="{fx(bx)}" y2="{fx(bottom)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
    fb = end
    o.append(f'<line class="bar" x1="{fx(fb - 0.5 * S)}" y1="{fx(top)}" x2="{fx(fb - 0.5 * S)}" y2="{fx(bottom)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
    o.append(f'<line class="barf" x1="{fx(fb - 0.17 * S)}" y1="{fx(top)}" x2="{fx(fb - 0.17 * S)}" y2="{fx(bottom)}" stroke="#000" stroke-width="{fx(0.5 * S)}"/>')
    fs = lbl_fs or 1.75 * S
    primes = kind in ("draw",) or mode == "primes"
    labs = labels_of(degs, primes)
    t = 0.0
    slots = []
    for i, (d, du) in enumerate(zip(degs, durs)):
        cx = start + (t + 0.5) * wb
        slots.append(cx)
        t += du
        drawn = kind != "draw" or i == 0
        if drawn:
            o.append(note_el(TONIC_STEP[key] + d, cx, S, top, du, f"{ctx}#{i}"))
    if kind == "draw":                           # one label per quarter slot
        slots = [start + (i + 0.5) * wb for i in range(8)]
    ybase = bottom + LBL_K * S
    yline = bottom + LINE_K * S
    for i, cx in enumerate(slots):
        show = kind in ("ans", "draw") or (kind in ("given", "lab") and i in given)
        if kind in ("blank", "given"):
            bw = min(wb * 0.78, 40.0)
            o.append(f'<line class="bl" data-i="{i}" x1="{fx(cx - bw / 2)}" y1="{fx(yline)}" x2="{fx(cx + bw / 2)}" y2="{fx(yline)}" stroke="#000" stroke-width="0.9"/>')
        if show:
            tw = text_w(labs[i], 500, fs)
            o.append(f'<text class="lb" data-i="{i}" x="{fx(cx - tw / 2)}" y="{fx(ybase)}" font-family="Oswald" font-weight="500" font-size="{fx(fs)}" fill="#000">{labs[i]}</text>')
    o.append("</svg>")
    return "".join(o)


def note_el(step, cx, S, top, dur, item):
    bottom = top + 4 * S
    y = bottom - step * S / 2
    hw = HEAD_W * S
    left = cx - hw / 2
    ext = 0.4 * S
    cp = HEAD_B if dur == 1 else HEAD_H
    o = [f'<g class="nt" data-item="{item}" data-dur="{dur}">']
    leds = list(range(-2, step - 1, -2)) if step < 0 else []
    leds += list(range(10, step + 1, 2)) if step > 8 else []
    for e in leds:
        ly = bottom - e * S / 2
        o.append(f'<line class="led" x1="{fx(left - ext)}" y1="{fx(ly)}" x2="{fx(left + hw + ext)}" y2="{fx(ly)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
    o.append(gl(cp, left, y, 4 * S, "head"))
    sw = STEM_SW * S
    if step >= 4:
        x = left + sw / 2
        y1 = y + STEM_ANCH * S
        y2 = y1 + STEM_LEN * S
    else:
        x = left + hw - sw / 2
        y1 = y - STEM_ANCH * S
        y2 = y1 - STEM_LEN * S
    o.append(f'<line class="stem" x1="{fx(x)}" y1="{fx(y1)}" x2="{fx(x)}" y2="{fx(y2)}" stroke="#000" stroke-width="{fx(sw)}"/>')
    o.append("</g>")
    return "".join(o)


def sig_only_svg(ctx, key, w, S):
    """Staff with clef and signature only (no time signature)."""
    top = TOPK * S
    h = top + 4 * S + 2.4 * S
    n = abs(KEY_N[key])
    o = [f'<svg class="ns" data-ctx="{ctx}" data-s="{S}" data-kind="sig" data-key="{key}" data-mel="" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fx(w)} {fx(h)}" '
         f'width="{fx(w)}pt" height="{fx(h)}pt" style="display:block">']
    for k in range(5):
        y = top + k * S
        o.append(f'<line class="sl" x1="2.00" y1="{fx(y)}" x2="{fx(w - 2)}" y2="{fx(y)}" stroke="#000" stroke-width="{fx(0.13 * S)}"/>')
    o.append(gl(CLEF_GLYPH, 3.0, top + 4 * S - WANT_ANCHOR_STEP * S / 2, 4 * S, "clef"))
    if n:
        kd = sig_kind(key)
        for i in range(n):
            o.append(gl(ACC_GLYPH[kd], sig_x(S, i), top + 4 * S - SIG_STEPS[kd][i] * S / 2, 4 * S, "ksa", "#000", f' data-acc="{kd}"'))
    o.append("</svg>")
    return "".join(o)


# ------------------------------------------------------------------ melodies and worksheets
NWS = 12
P_COVER, P_TEACH, P_GUIDE, P_REF = 1, 2, 3, 4
P_WS0 = 5
P_KEY0 = P_WS0 + NWS          # 17
KEY_LAYOUT = [[1, 2, 3, 4], [5, 6, 7, 8, 9], [10, 11, 12]]
NKEY = len(KEY_LAYOUT)
P_TERMS = P_KEY0 + NKEY       # 20
TOTAL_PAGES = P_TERMS


def ws_page_no(n):
    return P_WS0 + n - 1


def key_page_of(n):
    for i, grp in enumerate(KEY_LAYOUT):
        if n in grp:
            return P_KEY0 + i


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


def rhythm(rng, halves):
    if not halves:
        return [1] * 8
    b1 = rng.choice([[1, 1, 1, 1], [1, 1, 1, 1], [2, 1, 1], [1, 1, 2], [1, 2, 1], [2, 2]])
    b2 = rng.choice([[1, 1, 2], [1, 1, 2], [2, 2], [1, 1, 1, 1]])
    return b1 + b2


def gen_melody(rng, mel, halves, min_do=0):
    for _ in range(4000):
        durs = rhythm(rng, halves)
        n = len(durs)
        degs = [0] * n
        degs[-1] = 0 if rng.random() < 0.8 else 7
        ok = True
        for i in range(n - 2, -1, -1):
            cur = degs[i + 1]
            if mel == "step":
                cand = [cur - 1, cur + 1]
            elif mel == "triad":
                cand = [t for t in (0, 2, 4, 7) if t != cur and abs(t - cur) <= 3]
            else:
                cand = [cur - 2, cur - 1, cur + 1, cur + 2]
            cand = [c for c in cand if 0 <= c <= 7]
            if not cand:
                ok = False
                break
            degs[i] = rng.choice(cand)
        if not ok:
            continue
        d = [abs(b - a) for a, b in zip(degs, degs[1:])]
        if mel == "mix" and not (d.count(2) >= 1 and d.count(1) >= 2):
            continue
        if mel == "triad" and n < 5:
            continue
        if sum(1 for x in degs if x in (0, 7)) < max(min_do, 1):
            continue
        if min_do and sum(1 for x in degs if x in (0, 7)) >= n - 1:
            continue
        if mel == "step" and len(set(degs)) < 3:
            continue
        return degs, durs
    raise RuntimeError("no melody")


DRAW_LEN = 8   # syllables per draw-the-notes staff; the first note is given


def gen_draw(rng):
    for _ in range(4000):
        degs = [0]
        for i in range(1, 7):
            cand = [c for c in (degs[-1] - 2, degs[-1] - 1, degs[-1] + 1, degs[-1] + 2) if 1 <= c <= 6]
            degs.append(rng.choice(cand))
        last = rng.choice([0, 7]) if False else 7 if degs[-1] >= 5 else 0
        if abs(last - degs[-1]) > 2:
            continue
        degs.append(last)
        d = [abs(b - a) for a, b in zip(degs, degs[1:])]
        if d.count(2) >= 1 and len(set(degs[1:7])) >= 4:
            return degs, [1] * DRAW_LEN
    raise RuntimeError("no draw melody")


UP = list(range(8))
DOWN = list(reversed(range(8)))
EVENS, ODDS = {0, 2, 4, 6}, {1, 3, 5, 7}
# tag, title, skill, directions; items are built in make_all()
WS_META = {
    1: ("SCALE", "The C major scale", "do re mi fa sol la ti do",
        "Each staff is in C major, in 4/4, with four quarter notes in each bar. <b>Do</b> is the note C. Write the solfege syllable on the line under each note: "
        "do re mi fa sol la ti do going up, and the same syllables backwards going down. Where a syllable is already written, it is right: use it to find the rest."),
    2: ("STEPS", "Stepwise melodies in C", "steps up and down, quarters and halves",
        "Each melody is in C major and moves by step. Do is C. Write the syllable under each note. A half note lasts two beats, a quarter note one, and each bar has four beats."),
    3: ("SCALE", "Scales in G and F", "the same syllables, new notes",
        "Do moves when the key moves. In G major (one sharp) do is G. In F major (one flat) do is F. Write the syllables under each scale, up or down. Some are already written."),
    4: ("SCALE", "Scales in D and B♭", "two sharps and two flats",
        "In D major (two sharps) do is D. In B♭ major (two flats) do is B♭. Write the syllables under each scale. Some are already written."),
    5: ("SCALE", "Scales in A and E♭", "three sharps and three flats",
        "In A major (three sharps) do is A. In E♭ major (three flats) do is E♭. Write the syllables under each scale. Some are already written."),
    6: ("STEPS", "Stepwise melodies in every key", "seven keys, one syllable pattern",
        "Each melody moves by step, and every key is used once. Find do from the key signature, then write the syllable under each note."),
    7: ("KEYS", "Name the key from do", "signature + last note = key",
        "The last note of each melody is do. Look at the key signature and at where do sits, then write the name of the key: the note name of do, with its sharp or flat."),
    8: ("KEYS", "Find do, name the key", "spot every do",
        "Write <b>do</b> on the line under every do (low or high) and leave the other lines empty. Then write the key of the melody. Count the notes from the left to talk about them."),
    9: ("SKIPS", "Skips: do mi sol", "thirds and the do-mi-sol chord",
        "These melodies skip between the notes do, mi, sol and high do, so the notes jump over a line or space. Find do from the key signature and write the syllable under each note."),
    10: ("SKIPS", "Steps and skips in every key", "mixed motion, seven keys",
         "Each melody mixes steps and skips. Find do from the key signature, then write the syllable under each note. Every key is used once."),
    11: ("DRAW", "Draw the notes", "syllables to notes",
         f"The syllables are printed under each staff. The first note is do and is drawn for you. Draw a quarter note for each syllable after the first one ({DRAW_LEN - 1} notes per staff), between low do and high do (written do′). Make the stems point the right way."),
    12: ("REVIEW", "Sight-singing review", "key, do and syllables together",
         "Find the key from the signature and write it. Then write the syllable under each note. Sing each melody when your teacher says."),
}
WS_TAG = {n: v[0] for n, v in WS_META.items()}
WS_TITLE = {n: v[1] for n, v in WS_META.items()}
WS_SKILL = {n: v[2] for n, v in WS_META.items()}
WS_DIR = {n: v[3] for n, v in WS_META.items()}


def make_all():
    """{n: [item dicts]}; deterministic."""
    rng = random.Random(188)
    seen = set()
    out = {}

    def mk(kind, key, degs, durs, mel, keyq=False, given=(), tag=""):
        sig = (key, tuple(degs), tuple(durs))
        assert mel == "scale" or sig not in seen, f"duplicate melody {sig}"
        seen.add(sig)
        return dict(kind=kind, key=key, degs=list(degs), durs=list(durs), mel=mel, keyq=keyq, given=set(given), tag=tag)

    def fresh(key, mel, halves, min_do=0):
        for _ in range(200):
            d, r = gen_melody(rng, mel, halves, min_do)
            if (key, tuple(d), tuple(r)) not in seen:
                return d, r
        raise RuntimeError("no fresh melody")

    def scale(kind, key, up, given=()):
        return mk(kind, key, UP if up else DOWN, [1] * 8, "scale", given=given)

    out[1] = [scale("blank", "C", True), scale("blank", "C", False), scale("given", "C", True, EVENS), scale("given", "C", False, ODDS),
              mk("blank", "C", *fresh("C", "step", False), "step"), mk("blank", "C", *fresh("C", "step", False), "step")]
    out[2] = [mk("blank", "C", *fresh("C", "step", True), "step") for _ in range(7)]
    out[3] = [scale("blank", "G", True), scale("blank", "G", False), scale("blank", "F", True), scale("blank", "F", False),
              scale("given", "G", True, EVENS), scale("given", "F", False, ODDS)]
    out[4] = [scale("blank", "D", True), scale("blank", "D", False), scale("blank", "Bb", True), scale("blank", "Bb", False),
              scale("given", "D", False, ODDS), scale("given", "Bb", True, EVENS)]
    out[5] = [scale("blank", "A", True), scale("blank", "A", False), scale("blank", "Eb", True), scale("blank", "Eb", False),
              scale("given", "A", True, ODDS), scale("given", "Eb", False, EVENS)]
    out[6] = [mk("blank", k, *fresh(k, "step", False), "step") for k in ("G", "F", "D", "Bb", "A", "Eb", "C")]
    items7 = []
    for k in ("D", "Bb", "G", "Eb", "C", "A", "F"):
        d, r = fresh(k, "step", True)
        items7.append(mk("lab", k, d, r, "step", keyq=True, given={len(d) - 1}))
    out[7] = items7
    out[8] = [mk("blank", k, *fresh(k, "mix", True, min_do=2), "mix", keyq=True) for k in ("C", "G", "F", "D", "Bb", "A")]
    out[9] = [mk("blank", k, *fresh(k, "triad", True), "triad") for k in ("C", "G", "F", "D", "A", "Bb", "Eb")]
    out[10] = [mk("blank", k, *fresh(k, "mix", True), "mix") for k in ("Eb", "A", "Bb", "D", "F", "G", "C")]
    out[11] = []
    for k in ("F", "D", "C", "Eb", "A", "G", "Bb"):
        d, r = gen_draw(rng)
        out[11].append(mk("draw", k, d, r, "draw"))
    out[12] = [mk("blank", k, *fresh(k, m, True), m, keyq=True) for k, m in (("F", "step"), ("D", "mix"), ("Eb", "triad"), ("G", "mix"), ("A", "step"), ("Bb", "triad"))]
    return out


def syl_text(it):
    return " ".join(labels_of(it["degs"], False))


def dos_of(it):
    return [i + 1 for i, d in enumerate(it["degs"]) if d in (0, 7)]


def ctx_of(n, i):
    return f"W{n}.{i}"


def item_svg(n, i, it, ans=False, w=505.0, S=6.0):
    kind = it["kind"]
    k = (it["kind"], it["given"]) if kind in ("given", "lab") else kind
    if ans:
        k = "ans"
    return melody_svg(ctx_of(n, i) if not ans else f"K.{ctx_of(n, i)}", it["key"], it["degs"], it["durs"], k, w=w, S=S, mel=it["mel"],
                      mode="primes" if kind == "draw" else "")


# ------------------------------------------------------------------ html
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
.part { font-size: 10.5pt; line-height: 1.28; margin: 5pt 0 7pt; }
.part b.dr { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; color: ACCTXT; margin-right: 4pt; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 1; }
.items { display: flex; flex-direction: column; gap: 7pt; }
.it { display: flex; gap: 4pt; align-items: flex-start; }
.it .no { font-family: 'Oswald'; font-weight: 500; font-size: 10pt; width: 13pt; flex: 0 0 13pt; text-align: right; padding-top: 2pt; }
.it .bd { flex: 1; min-width: 0; }
.ln2 { display: flex; align-items: flex-end; gap: 4pt; font-size: 10.5pt; margin-top: 2pt; }
.ln2 .bk { flex: 0 0 70pt; border-bottom: 1pt solid #000; height: 14pt; }
.ln2 .lab { font-family: 'Oswald'; font-weight: 500; font-size: 9.5pt; text-transform: uppercase; letter-spacing: .05em; white-space: nowrap; }
.kb { margin-top: 7pt; }
.kb .kt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; border-bottom: 1pt solid #000; padding-bottom: 2pt; margin-bottom: 3pt; display: flex; justify-content: space-between; }
.kb .kt span { font-weight: 300; text-transform: none; font-size: 9.5pt; }
.kg { display: grid; grid-template-columns: repeat(2, 1fr); column-gap: 14pt; }
.kc { height: 18pt; line-height: 1; overflow: hidden; display: flex; align-items: baseline; gap: 4pt; padding: 4pt 3pt; border-bottom: .5pt solid #bbb; white-space: nowrap; }
.kc i { font-style: normal; font-family: 'Oswald'; font-weight: 300; font-size: 8.5pt; width: 12pt; text-align: right; flex: 0 0 12pt; }
.kc b { font-family: 'Oswald'; font-weight: 700; font-size: 11pt; color: ACCTXT; }
.kc em { font-style: normal; font-family: 'Oswald'; font-weight: 500; font-size: 9.5pt; color: #333; margin-left: 4pt; }
.kd { display: grid; grid-template-columns: repeat(2, 1fr); gap: 3pt 14pt; margin-top: 2pt; }
.kd .dd { display: flex; gap: 3pt; align-items: flex-start; }
.kd .dd i { font-style: normal; font-family: 'Oswald'; font-weight: 300; font-size: 8.5pt; width: 12pt; flex: 0 0 12pt; text-align: right; padding-top: 1pt; }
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
.ex { border: 1.3pt solid #000; border-radius: 6pt; padding: 5pt 8pt 4pt; margin: 3pt 0 5pt; }
.ex .rt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; margin-bottom: 2pt; }
.ex p { font-size: 9.8pt; line-height: 1.28; margin: 2pt 0 0; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 10pt; margin: 3pt 0 5pt; }
.two .ex { margin: 0; }
.rg { display: grid; grid-template-columns: 1fr 1fr; gap: 8pt 12pt; margin-top: 4pt; }
.rg .ex { margin: 0; padding: 4pt 7pt 3pt; }
.rg .ex .rt small { font-weight: 300; text-transform: none; font-size: 9.5pt; margin-left: 4pt; }
.lad { display: flex; gap: 0; margin: 4pt 0 6pt; }
.lad div { flex: 1; text-align: center; border: 1.3pt solid #000; margin-left: -1.3pt; padding: 3pt 0 4pt; }
.lad div b { display: block; font-family: 'Oswald'; font-weight: 700; font-size: 16pt; line-height: 1.1; color: ACCTXT; }
.lad div span { font-family: 'Oswald'; font-weight: 300; font-size: 9.5pt; }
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
    return f'<span class="ac {"s" if a == "#" else "f"}">&#x{ACC_GLYPH[a]:X};</span>'


def nm(name):
    """'Bb' -> B + flat glyph (html)."""
    return name[0] + (ac(name[1:]) if name[1:] else "")


def rich(text):
    return escape(text).replace("♭", ac("b")).replace("♯", ac("#"))


def item_html(n, i, it):
    kl = ""
    if it["keyq"]:
        kl = '<div class="ln2"><span class="lab">Key:</span><span class="bk"></span><span class="lab">major</span></div>'
    if it["kind"] == "lab":       # key line to the right of the staff, so the page holds seven items
        svg = item_svg(n, i, it, w=385.0)
        return (f'<div class="it" data-item="{ctx_of(n, i)}" data-kind="{it["kind"]}" data-mel="{it["mel"]}"><span class="no">{i}</span>'
                f'<div class="bd" style="display:flex;gap:10pt;align-items:flex-start">{svg}<div style="padding-top:22pt">{kl}</div></div></div>')
    svg = item_svg(n, i, it)
    return (f'<div class="it" data-item="{ctx_of(n, i)}" data-kind="{it["kind"]}" data-mel="{it["mel"]}"><span class="no">{i}</span>'
            f'<div class="bd">{svg}{kl}</div></div>')


def ws_page(n, all_ws, wm=False):
    wmd = '<div class="wm">PREVIEW</div>' if wm else ""
    body = "".join(item_html(n, i + 1, it) for i, it in enumerate(all_ws[n]))
    return (f'<section class="page" data-ws="W{n}">{wmd}'
            f'<div class="top"><div class="h t">Solfege Sight-Singing<small>{n}. {rich(WS_TITLE[n])}</small></div>'
            f'<div class="tag"><div class="lv">{WS_TAG[n]} · {n}</div><div class="ln">{rich(WS_SKILL[n])}</div></div></div>'
            f'<div class="name">Name<span></span>Date<span class="d"></span>Score<span class="sc"></span></div>'
            f'<div class="part"><b class="dr">Directions</b>{WS_DIR[n].replace("♭", ac("b")).replace("♯", ac("#"))}</div><div class="items">{body}</div>'
            f'<div style="flex:1"></div>{foot(COPY, f"Answer key on page {key_page_of(n)} · Page {ws_page_no(n)}")}</section>')


def key_block(n, all_ws):
    its = all_ws[n]
    if its[0]["kind"] == "draw":
        cells = "".join(f'<div class="dd" data-ws="W{n}" data-item="{ctx_of(n, i + 1)}"><i>{i + 1}</i>{item_svg(n, i + 1, it, ans=True, w=250.0, S=4.0)}</div>' for i, it in enumerate(its))
        grid = f'<div class="kd">{cells}</div>'
    else:
        cells = ""
        for i, it in enumerate(its):
            at = f'data-ws="W{n}" data-item="{ctx_of(n, i + 1)}"'
            kname = f' data-key="{it["key"]}"' if it["keyq"] else ""
            if it["kind"] == "lab":
                cells += f'<div class="kc" {at}{kname}><i>{i + 1}</i><b>{nm(it["key"])} major</b></div>'
            elif it["mel"] == "triad" or True:
                if n == 8:
                    d = dos_of(it)
                    cells += (f'<div class="kc" {at} data-dos="{" ".join(map(str, d))}"{kname}><i>{i + 1}</i><b>do under notes {", ".join(map(str, d))}</b>'
                              f'<em>{nm(it["key"])} major</em></div>')
                else:
                    em = f'<em>{nm(it["key"])} major</em>' if it["keyq"] else ""
                    cells += f'<div class="kc" {at} data-syl="{syl_text(it)}"{kname}><i>{i + 1}</i><b>{syl_text(it)}</b>{em}</div>'
        grid = f'<div class="kg">{cells}</div>'
    return (f'<div class="kb"><div class="kt"><div>{n}. {rich(WS_TITLE[n])}</div><span>Page {ws_page_no(n)}</span></div>{grid}</div>')


def key_page(i, all_ws):
    ns = KEY_LAYOUT[i]
    blocks = "".join(key_block(n, all_ws) for n in ns)
    return (f'<section class="page" data-key="1"><div class="top"><div class="h t">Answer Key<small>Solfege Sight-Singing Worksheets</small></div>'
            f'<div class="tag"><div class="lv ak">ANSWER KEY</div><div class="ln">Worksheets {rng_text(ns)}</div></div></div>'
            f'{blocks}<div style="flex:1"></div>{foot(COPY, f"Answer key · Page {P_KEY0 + i}")}</section>')


def key_where():
    return "; ".join(f"page {P_KEY0 + i} for worksheets {rng_text(g)}" for i, g in enumerate(KEY_LAYOUT))


# ------------------------------------------------------------------ teacher, guide, reference, terms
GUIDE_EX = dict(key="C", degs=[0, 2, 4, 2, 0, 2, 0], durs=[1, 1, 1, 1, 1, 1, 2])
PV_EX = dict(key="D", degs=[0, 1, 2, 4, 2, 1, 0], durs=[1, 1, 1, 1, 1, 1, 2])


def teacher_page(all_ws):
    rows = ""
    for n in range(1, NWS + 1):
        rows += f"<tr><td>{n}</td><td>{rich(WS_TITLE[n])}</td><td>{rich(WS_SKILL[n])}</td><td>{ws_page_no(n)}</td></tr>"
    keys_txt = ", ".join(nm(k) for k in KEYS)
    return (f'<section class="page doc tn" data-page="teacher"><div class="rule"><h1>Teacher Notes</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'{TITLE} · grades 3–8</div></div>'
            f'<h2>What this is</h2><p>{NWS} worksheets that take students from the first solfege syllables to the full major scale on the staff. They use <b>movable do</b>: '
            f'do is the key note of whatever major key is on the staff, and the syllables are do re mi fa sol la ti do. Students write the syllable under each note, '
            f'find do from the key signature, name the key, and draw notes from syllables. The singing is done by you and your class: there is no audio in this resource.</p>'
            f'<table><tr><th>#</th><th>Worksheet</th><th>Skill</th><th>Page</th></tr>{rows}</table>'
            f'<h2>How to use</h2><ul>'
            f'<li><b>Teach it first.</b> The student guide (page {P_GUIDE}) shows the syllables, where the half steps are and how to find do from a key signature. '
            f'Page {P_REF} shows low do and high do in every key.</li>'
            f'<li><b>Print and sing.</b> Print the pages, hand them out and let students write. Then sing each melody together on the syllables, with your own starting note, a piano or a pitch pipe: '
            f'you choose the tempo and pitch. Besides the printed pages, students need a pencil and you need some way to give the starting note.</li>'
            f'<li><b>Check.</b> Answer keys are on pages {P_KEY0}–{P_TERMS - 1}: {key_where()}.</li></ul>'
            f'<h2>Good to know</h2><ul>'
            f'<li>Treble clef only, 4/4 only, quarter and half notes only. Every bar has four beats.</li>'
            f'<li>Seven major keys: {keys_txt}. That is no sharps or flats, 1 to 3 sharps and 1 to 3 flats. No melody uses a note outside its key.</li>'
            f'<li>Every melody lies between low do and high do and ends on do, with at most one ledger line above or below the staff. Syllables do not show the octave, except that high do is written do{PRIME} on worksheet 11.</li>'
            f'<li>Worksheets 1–7 move by step only. Worksheet 9 uses the do-mi-sol skips (every note is do, mi, sol or high do). Worksheets 8 and 10 mix steps and skips; worksheet 12 has steps, skips and do-mi-sol.</li>'
            f'<li>&ldquo;Name the key&rdquo; has one answer: no two of the seven signatures are the same, and the key is the name of do.</li></ul>'
            f'<p class="small">Supports National Core Arts Standards, Music, Anchor Standard 4 (reading and notating music) as a fluency skill. No songs, lyrics or copyrighted characters are used; every melody is original.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TEACH}")}</section>')


def guide_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    lad = "".join(f'<div><b>{SYL[i % 7]}</b><span>{i + 1} · {"CDEFGABC"[i]}</span></div>' for i in range(8))
    c_sc = melody_svg("ex:scale-C", "C", list(range(8)), [1] * 8, "ans", w=250.0, S=4.8, mel="scale")
    g_sc = melody_svg("ex:scale-G", "G", list(range(8)), [1] * 8, "ans", w=250.0, S=4.8, mel="scale")
    d_sig = sig_only_svg("ex:sig-D", "D", 230.0, 7.0)
    b_sig = sig_only_svg("ex:sig-Bb", "Bb", 230.0, 7.0)
    tune = melody_svg("ex:tune-C", GUIDE_EX["key"], GUIDE_EX["degs"], GUIDE_EX["durs"], "ans", w=340.0, S=5.6, mel="triad")
    return (f'<section class="page doc" data-page="guide">{wm}<div class="rule"><h1>Reading Solfege on the Staff</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'A student guide: the syllables, do, the keys and the rhythm</div></div>'
            f'<p>Solfege gives every note of the scale a syllable. With <b>movable do</b>, do is always the home note of the key, so the same syllables fit every major key. '
            f'Below, the numbers are the steps of the scale and the letters are the notes of C major.</p>'
            f'<div class="lad">{lad}</div>'
            f'<div class="steps"><div><b><em>½</em> Half steps</b>The half steps are <b style="display:inline;font-size:10.5pt">mi–fa</b> and <b style="display:inline;font-size:10.5pt">ti–do</b>. The other neighbours are whole steps.</div>'
            f'<div><b><em>do{PRIME}</em> High do</b>The scale ends on the next do up. It is written <b style="display:inline;font-size:10.5pt">do{PRIME}</b> when the page must tell low do from high do.</div>'
            f'<div><b><em>4/4</em> Beats</b>Four beats in every bar. A quarter note is 1 beat and a half note is 2 beats.</div>'
            f'<div><b><em>3</em> Skips</b>A skip jumps over a line or space. The do-mi-sol skips are do to mi, mi to sol, and sol to high do.</div></div>'
            f'<h2>The same syllables in a new key</h2><div class="two">'
            f'<div class="ex"><div class="rt">C major: do is C</div>{c_sc}<p>No sharps or flats. Do is on the ledger line below the staff.</p></div>'
            f'<div class="ex"><div class="rt">G major: do is G</div>{g_sc}<p>One sharp (F{ac("#")}). The syllables stay the same; the notes move, and ti is F{ac("#")}.</p></div></div>'
            f'<h2>Find do from the key signature</h2><div class="two">'
            f'<div class="ex" data-ex="sig" data-key="D"><div class="rt">Sharps: a half step above the last sharp</div>{d_sig}'
            f'<p>Two sharps: F{ac("#")} C{ac("#")}. One half step above the last sharp, C{ac("#")}, is <b>D</b>. Do is D: <b>D major</b>. (Use the same rule for G, D and A major.)</p></div>'
            f'<div class="ex" data-ex="sig" data-key="Bb"><div class="rt">Flats: the next-to-last flat</div>{b_sig}'
            f'<p>Two flats: B{ac("b")} E{ac("b")}. The next-to-last flat is <b>B{ac("b")}</b>. Do is B{ac("b")}: <b>B{ac("b")} major</b>. (Use it for B{ac("b")} and E{ac("b")} major. One flat is always F major.)</p></div></div>'
            f'<h2>A melody to sing</h2><div class="ex" data-ex="tune"><div class="rt">Read it, write it, sing it</div>{tune}'
            f'<p>This C major melody starts on do, skips up through mi to sol, and comes home to do. Point to each note while you sing its syllable.</p></div>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_GUIDE}")}</section>')


def ref_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    cards = ""
    for k in KEYS:
        sv = melody_svg(f"ref:{k}", k, [0, 7], [2, 2], "ans", w=235.0, S=5.2, mode="primes", mel="")
        if KEY_N[k]:
            letters = " ".join(l + ("♯" if KEY_N[k] > 0 else "♭") for l in sig_letters(k))
            sg = f"{KEY_WORD[k].capitalize()}: {rich(letters)}"
        else:
            sg = "No sharps or flats"
        cards += (f'<div class="ex" data-ex="ref" data-key="{k}"><div class="rt">{nm(k)} major<small>{sg}</small></div>{sv}'
                  f'<p>Do is <b>{nm(k)}</b>: low do and high do are both {nm(k)}.</p></div>')
    cards += ('<div class="ex"><div class="rt">How to find do</div>'
              f'<p><b>No sharps or flats:</b> C major.</p><p><b>Sharps:</b> do is one half step above the last sharp.</p>'
              f'<p><b>Flats:</b> do is the next-to-last flat. One flat is F major.</p><p>Then count up: do re mi fa sol la ti do{PRIME}.</p></div>')
    return (f'<section class="page doc" data-page="ref">{wm}<div class="rule"><h1>Where Is Do?</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'Low do and high do in the seven keys of this resource</div></div>'
            f'<div class="rg">{cards}</div>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_REF}")}</section>')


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
            f'<li>Melodies, scales, layouts and answer keys: original work, {BRAND} by {STORE}.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TERMS}")}</section>')


# ------------------------------------------------------------------ cover + preview squares
COVER_CSS = """
.cover .panel { position: absolute; left: 0; right: 0; top: 384px; height: 312px; background: ACCENT; }
.cover .t1 { position: absolute; top: 64px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 150px; line-height: 1; letter-spacing: .01em; white-space: nowrap; color: #000; }
.cover .t2 { position: absolute; top: 224px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 102px; line-height: 1; letter-spacing: .01em; white-space: nowrap; color: ACCTXT; }
.cover .t3 { position: absolute; top: 338px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 300; font-size: 32px; line-height: 1; letter-spacing: .03em; white-space: nowrap; color: #000; }
.cover .ccard { position: absolute; background: #fff; border: 3px solid #000; border-radius: 14px; }
.cover .ccard svg { display: block; width: 100%; height: auto; }
.cover .rbn { position: absolute; top: 624px; height: 52px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 34px;
              text-align: center; border-radius: 9px; line-height: 46px; white-space: nowrap; padding: 0 18px; border: 3px solid #000; }
.cover .pill { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 30px; padding: 2px 14px 3px;
               border-radius: 6px; white-space: nowrap; line-height: 1.5; letter-spacing: .04em; }
.cover .mock { position: absolute; left: 826px; top: 716px; width: 140px; transform: rotate(3deg); border: 2px solid #000; box-shadow: 5px 5px 0 #000; background: #fff; z-index: 3; }
.cover .mock img { display: block; width: 100%; }
.cover .big { position: absolute; font-family: 'Oswald'; font-weight: 700; font-size: 50px; line-height: 1.12; text-transform: uppercase; color: #000; white-space: nowrap; }
.cover .big b { color: ACCTXT; font-weight: 700; }
""".replace("ACCTXT", ACC_TXT).replace("ACCENT", ACCENT)

COVER_SCALE = dict(key="C", degs=list(range(8)), durs=[1] * 8)


def cover_body(mock_src):
    sc = melody_svg("cover:scale", COVER_SCALE["key"], COVER_SCALE["degs"], COVER_SCALE["durs"], "ans", w=520.0, S=7.5, lbl_fs=15.0, mel="scale")
    sg = sig_only_svg("cover:sig-D", "D", 250.0, 8.0)
    return (f'<div class="sq cover"><div class="panel chk" data-edge="1"></div>'
            f'<div class="store chk" style="position:absolute;top:18px;left:0;right:0;margin:0 auto;width:max-content;margin-top:0">{BRAND}</div>'
            f'<div class="t1 chk">SOLFEGE</div><div class="t2 chk">SIGHT-SINGING</div><div class="t3 chk">Worksheets: do-re-mi to the full major scale</div>'
            f'<div class="ccard chk" style="left:40px;top:404px;width:920px;height:200px;padding:0 18px;display:flex;align-items:center"><div style="width:100%">{sc}</div></div>'
            f'<div class="rbn chk" style="left:40px;background:#000;color:#fff">{NWS} WORKSHEETS</div>'
            f'<div class="rbn chk" style="right:40px;background:#fff;color:#000">ANSWER KEYS</div>'
            f'<div class="big chk" style="left:40px;top:722px"><b>7</b> MAJOR KEYS<br>STEPS + SKIPS<br>NAME THE KEY</div>'
            f'<div class="ccard chk" style="left:452px;top:724px;width:350px;height:170px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px">'
            f'<div style="width:280px">{sg}</div><span class="pill chk">2 SHARPS · DO = D</span></div>'
            f'<img class="mock" src="{mock_src}">'
            f'<div class="band chk" data-edge="1">GRADES 3–8 <em>·</em> {NWS} WORKSHEETS <em>·</em> {TOTAL_PAGES} PAGES</div></div>')


INSIDE_ITEMS = [f"{NWS} worksheets: write the syllables under the notes, the major scale, find do, name the key, steps and skips, draw the notes",
                "Seven major keys on the treble staff: C, G, D, A, F, B♭ and E♭", "Student guide with worked examples",
                "Reference page: low do and high do in every key", "Quarter and half notes in 4/4; every bar adds up", "Teacher notes",
                "Answer keys for every worksheet", "Terms of use and rating page"]


def cover_page(mock_src):
    inside = "".join(f"<li>{rich(x)}</li>" for x in INSIDE_ITEMS)
    return (f'<section class="page pcover"><div class="sqwrap">{cover_body(mock_src)}</div>'
            f'<div class="inside"><h3>Inside · {TOTAL_PAGES} pages</h3><ul>{inside}</ul></div></section>')


def shot(src, width, label=""):
    lab = f'<div class="lbl chk">{label}</div>' if label else ""
    return f'<div style="width:{width}px"><div class="shot chk"><img src="{src}"></div>{lab}</div>'


PV_PICKS = [2, 9, 11]


def preview_square_1(img):
    shots = "".join(shot(img[i], 258, f"Worksheet {n}") for i, n in enumerate(PV_PICKS))
    lv = [f'<div><b style="font-weight:700">{n}</b> · {rich(WS_TITLE[n])}</div>' for n in range(1, NWS + 1)]
    cols = (f'<div style="display:grid;grid-template-columns:auto auto;column-gap:40px;font-family:Oswald;font-weight:300;font-size:21px;line-height:1.25;white-space:nowrap">'
            f'<div>{"".join(lv[:6])}</div><div>{"".join(lv[6:])}</div></div>')
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:22px">{NWS} worksheets, 7 keys</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:8px">Real student pages: write the syllables, skip do-mi-sol, draw the notes</div>'
        f'<div style="display:flex;gap:38px;margin-top:24px">{shots}</div>'
        f'<div class="chk" style="margin-top:22px">{cols}</div>'
        f'<div class="band chk" data-edge="1">{NWS} worksheets <em>·</em> {TOTAL_PAGES} pages <em>·</em> grades 3–8</div></div>')


def preview_square_2(img):
    pair = "".join(shot(img[i], 430, lab) for i, lab in ((0, "Student guide"), (1, "Where is do?")))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:24px">Two pages to keep handy</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:10px">A guide with worked examples and do in every key</div>'
        f'<div style="display:flex;gap:56px;margin-top:30px">{pair}</div>'
        f'<div class="band chk" data-edge="1">Student guide <em>·</em> reference page <em>·</em> answer keys</div></div>')


def preview_square_3():
    K = PV_EX["key"]
    a_sig = sig_only_svg("pv:sig-D", K, 200.0, 9.0)
    mel = melody_svg("pv:tune-D", K, PV_EX["degs"], PV_EX["durs"], "ans", w=520.0, S=6.5, mel="")
    sg = " ".join(l + sig_kind(K) for l in sig_letters(K))
    sgh = " ".join(l + ac(sig_kind(K)) for l in sig_letters(K))
    last = sig_letters(K)[-1]
    cards = (
        f'<div class="lcard chk" style="width:900px;height:216px"><div class="ct"><span class="chk"><b>1</b> · Find do from the signature</span></div>'
        f'<div style="display:flex;gap:30px;align-items:center"><div style="width:320px;flex:0 0 320px">{a_sig}</div>'
        f'<div class="cp chk">Two sharps: {sgh}<br>A half step above {last}{ac(sig_kind(K))} is {key_letter(K)}<br>Do is <b>{key_letter(K)}</b></div></div></div>'
        f'<div class="lcard chk" style="width:900px;height:216px"><div class="ct"><span class="chk"><b>2</b> · Write the syllable under each note</span></div>'
        f'<div style="width:640px;margin:0 auto">{mel}</div></div>'
        f'<div class="lcard chk" style="width:900px;height:216px"><div class="ct"><span class="chk"><b>3</b> · Sing it, then name the key</span></div>'
        f'<div style="display:flex;justify-content:space-between;align-items:center;margin-top:12px"><div class="cp chk">Your class sings the melody on the syllables.<br>Do is {key_letter(K)}, so the key is <b>{key_letter(K)} major</b>.</div>'
        f'<span class="pill chk" style="font-size:46px;padding:4px 20px 6px;margin-right:12px">{key_letter(K)} MAJOR</span></div></div>')
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:62px;margin-top:20px">How it works in 3 steps</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:8px">Find do, write it, sing it</div>'
        f'<div style="display:flex;flex-direction:column;gap:16px;margin-top:22px">{cards}</div>'
        f'<div class="band chk" data-edge="1">Treble clef <em>·</em> 7 keys <em>·</em> answer keys included</div></div>')


# ------------------------------------------------------------------ pages + listing files
def full_pages(all_ws):
    pages = [cover_page("mock.png"), teacher_page(all_ws), guide_page(), ref_page()]
    pages += [ws_page(n, all_ws) for n in range(1, NWS + 1)]
    pages += [key_page(i, all_ws) for i in range(NKEY)]
    pages.append(terms_page())
    return pages


PREVIEW_PICKS = [("guide", 0), ("w", 2), ("w", 9), ("w", 11)]


def preview_pages(all_ws):
    return [guide_page(True) if k == "guide" else ws_page(n, all_ws, True) for k, n in PREVIEW_PICKS]


PAGE_LIST = [
    ("Cover", 1),
    ("Teacher notes with a worksheet guide", 1),
    ("Student guide: the syllables, half steps, finding do, rhythm, worked examples", 1),
    ("Reference: low do and high do in the seven keys", 1),
    ("Worksheets 1–5: the C major scale, stepwise melodies in C, scales in G, F, D, B-flat, A and E-flat", 5),
    ("Worksheets 6–8: stepwise melodies in every key, name the key from do, find do", 3),
    ("Worksheets 9–10: do-mi-sol skips, steps and skips in every key", 2),
    ("Worksheets 11–12: draw the notes, sight-singing review", 2),
    ("Answer keys", NKEY),
    ("Terms of use, credits and rating page", 1),
]
assert sum(n for _, n in PAGE_LIST) == TOTAL_PAGES
WS_GROUPS = [("Worksheets 1–5", 5), ("Worksheets 6–8", 3), ("Worksheets 9–10", 2), ("Worksheets 11–12", 2)]


def desc_text():
    ladder = "  ".join(f"{n}. {WS_TITLE[n].replace('♭', '-flat')}" for n in range(1, NWS + 1))
    included = "\n".join(f"• {lab} ({n} page{'s' if n != 1 else ''})" for lab, n in PAGE_LIST)
    return f"""Ready to move students from do-re-mi to reading a whole major scale? Solfege Sight-Singing Worksheets gives them {NWS} print-and-sing worksheets with movable do: write the solfege syllable under every note, find do from the key signature, name the key, read stepwise melodies and then do-mi-sol skips, and draw notes from syllables. Quarter and half notes in 4/4, treble clef, seven major keys, answer keys included. For general music and choir, grades 3–8.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
{included}

THE {NWS} WORKSHEETS
{ladder}

HOW IT WORKS
Teach with the student guide (the syllables, the half steps, how to find do), hand out a worksheet, then sing each melody together on the syllables and check with the answer key. You and your class do the singing: there is no audio in this resource. Each page has a name and date line and fits one class period, a bell ringer or homework.

GOOD TO KNOW
• Keys: C, G, D and A major (no sharps, then 1 to 3 sharps) and F, B-flat and E-flat major (1 to 3 flats). Each signature is different, so every "name the key" question has one answer.
• Treble clef only, 4/4 only, quarter and half notes only. Every bar adds up to four beats.
• Every melody lies between low do and high do and ends on do, with at most one ledger line above or below the staff.
• Students should know the note names on the treble staff and what a sharp and a flat do. Print in black and white; students need only a pencil. No songs, lyrics or copyrighted characters: every melody is original."""


def upload_md():
    included = "\n".join(f"• {lab} ({n} page{'s' if n != 1 else ''})" for lab, n in PAGE_LIST)
    return f"""# UPLOAD: {TITLE} (TpT 188)

These fields follow the order of TpT's "Add a resource" form. Evergreen item: list any time. Follow-on to Solfege Snowball Melody Cards (050, pentatonic do re mi sol la patterns) and to the note-naming worksheets (178): this one is the full major scale, movable do, key signatures and naming the key, for general music and choir.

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

3, 4, 5, 6 (the form takes at most four; the cover and description say grades 3–8)

## 4. Subjects

- Music
- Vocal Music

## 5. Resource type (tags)

- Worksheets
- Printables
- Activities
- Bell Ringers
- Homework

## 6. Price

${PRICE} (evergreen)

## 7. Page list (must total the PDF: {TOTAL_PAGES} pages)

{included}
"""


def tpt_json():
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": ["3rd-grade", "4th-grade", "5th-grade", "6th-grade"],
        "subjects": ["Music", "Vocal Music"],
        "tags": ["Worksheets", "Printables", "Activities", "Bell Ringers", "Homework"],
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


MOCK_WS = 3


def build():
    os.makedirs(BUILD, exist_ok=True)
    for fn in os.listdir(BUILD):                      # no cached rasters: everything below is rebuilt from the current ACCENT
        if fn.endswith((".png", ".pdf", ".html")):
            os.remove(os.path.join(BUILD, fn))
    assert model_ok() is True, model_ok()
    all_ws = make_all()
    full = write("resource.html", html_doc(full_pages(all_ws), TITLE))
    prev = write("preview.html", html_doc(preview_pages(all_ws), "Preview"))
    extra = write("extra.html", html_doc([ref_page(True)], "Extra"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}, {"html": extra, "pdf": os.path.join(BUILD, "extra.pdf")}])
    for i in range(1, 5):
        subprocess.run(["pdftoppm", "-png", "-r", "150", "-f", str(i), "-l", str(i), "-singlefile", PREVIEW_PDF, os.path.join(BUILD, f"pv{i}")], check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "150", "-singlefile", os.path.join(BUILD, "extra.pdf"), os.path.join(BUILD, "pvx")], check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(ws_page_no(MOCK_WS)), "-l", str(ws_page_no(MOCK_WS)), "-singlefile", PDF,
                    os.path.join(BUILD, "mock")], check=True)
    render([{"html": full, "pdf": PDF}])  # second pass: page 1 now finds mock.png
    sq = [write("cover.html", sq_doc(cover_body("mock.png"))), write("p1.html", preview_square_1(["pv2.png", "pv3.png", "pv4.png"])),
          write("p2.html", preview_square_2(["pv1.png", "pvx.png"])), write("p3.html", preview_square_3())]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(), f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json ({TOTAL_PAGES} pages)")


# ================================================================== checks
IND_ROOT_PC = {(0, ""): 0}
IND_PC_NAME = {0: "C", 7: "G", 2: "D", 9: "A", 5: "F", 10: "Bb", 3: "Eb"}
IND_TONIC = {"C": ("C", 4), "G": ("G", 4), "D": ("D", 4), "A": ("A", 4), "F": ("F", 4), "Bb": ("B", 4), "Eb": ("E", 4)}
IND_SIG = {"#": ["F5", "C5", "G5", "D5"], "b": ["B4", "E5", "A4", "D5"]}       # written out independently of SIG_STEPS
IND_MAJOR = [0, 2, 4, 5, 7, 9, 11]
RX_CELL = re.compile(r'<div class="kc" ([^>]*)>(.*?)</div>', re.S)
RX_ATTR = re.compile(r'([\w-]+)="([^"]*)"')
RX_SVGS = re.compile(r'<svg class="ns"[^>]*>.*?</svg>', re.S)


def key_from_sig(kind, count):
    if count == 0:
        return "C"
    pc = (7 * count) % 12 if kind == "#" else (-7 * count) % 12
    return IND_PC_NAME.get(pc)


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
    S = float(A["data-s"])
    res = dict(ctx=ctx, kind=A["data-kind"], mel=A.get("data-mel", ""), attr_key=A.get("data-key"), S=S, errs=[], notes=[], sig=[], labels=[], blanks=[], bars=[],
               key=None, clef=False, ledger_above=0, ledger_below=0, nbars=0)
    err = res["errs"]
    vb = [float(v) for v in A["viewBox"].split()]
    w, h = vb[2], vb[3]
    lines = sorted(float(e.attrib["y1"]) for e in root.iter() if local(e.tag) == "line" and e.attrib.get("class") == "sl")
    if len(lines) != 5 or any(abs((lines[i + 1] - lines[i]) - S) > 0.02 for i in range(4)):
        err.append(f"{ctx}: staff lines wrong")
        return res
    top, bottom = lines[0], lines[4]
    boxes = []

    def step_of(y, what):
        st = (bottom - y) / (S / 2)
        if abs(st - round(st)) > 0.02:
            err.append(f"{ctx}: {what} is not on a line or space (step {st:.2f})")
        return round(st)

    def pitch_of(step):
        dn = ANCHOR_DN + (step - WANT_ANCHOR_STEP)
        return LETTERS[dn % 7], dn // 7, dn

    sigs, bars, barfs, tss = [], [], [], []
    gid = 0
    for e in root.iter():
        t, c = local(e.tag), e.attrib.get("class")
        if t == "text" and c == "clef":
            x, y = float(e.attrib["x"]), float(e.attrib["y"])
            if ord(e.text) != 0xE050 or step_of(y, "clef") != WANT_ANCHOR_STEP:
                err.append(f"{ctx}: clef wrong (treble clef must sit on the G line)")
            res["clef"] = True
            boxes.append(("clef", None, (x, y - CLEF_UP * S, x + CLEF_W * S, y + CLEF_DN * S)))
        elif t == "text" and c == "ksa":
            x, y = float(e.attrib["x"]), float(e.attrib["y"])
            acc = GLYPH_ACC.get(ord(e.text))
            if acc is None or acc != e.attrib.get("data-acc"):
                err.append(f"{ctx}: signature sign glyph wrong")
                continue
            st = step_of(y, "signature sign")
            l, o, _ = pitch_of(st)
            sigs.append(dict(x=x, acc=acc, pitch=f"{l}{o}", letter=l))
            boxes.append(("ksa", None, acc_box(x, y, S, acc)))
        elif t == "text" and c == "ts":
            x, y = float(e.attrib["x"]), float(e.attrib["y"])
            if ord(e.text) != TS4:
                err.append(f"{ctx}: time signature glyph wrong")
            ink = (x + TS_BOX[0] * S, y - TS_BOX[3] * S, x + TS_BOX[2] * S, y - TS_BOX[1] * S)
            row = int(e.attrib["data-row"])
            want_c = top + (1 if row == 0 else 3) * S
            if abs((ink[1] + ink[3]) / 2 - want_c) > 0.1 or ink[1] < top - 0.1 or ink[3] > bottom + 0.1:
                err.append(f"{ctx}: time signature digit {row} not inside its half of the staff")
            tss.append(row)
            boxes.append(("ts", None, ink))
        elif t == "g" and c == "nt":
            gid += 1
            head = stem = None
            leds = []
            for ch in e:
                tt, cc = local(ch.tag), ch.attrib.get("class")
                if tt == "text" and cc == "head":
                    head = (float(ch.attrib["x"]), float(ch.attrib["y"]), ord(ch.text))
                elif tt == "line" and cc == "stem":
                    stem = tuple(float(ch.attrib[k]) for k in ("x1", "y1", "x2", "y2")) + (float(ch.attrib["stroke-width"]),)
                elif tt == "line" and cc == "led":
                    leds.append((float(ch.attrib["x1"]), float(ch.attrib["y1"]), float(ch.attrib["x2"]), float(ch.attrib["stroke-width"])))
            if head is None or stem is None or head[2] not in (HEAD_B, HEAD_H):
                err.append(f"{ctx}: note group malformed")
                continue
            hx, hy, cp = head
            dur = 1 if cp == HEAD_B else 2
            st = step_of(hy, "notehead")
            l, o, dn = pitch_of(st)
            want = n_ledger(st)
            if len(leds) != want:
                err.append(f"{ctx}: {len(leds)} ledger lines for step {st}, need {want}")
            for x1, ly, x2, sw in leds:
                boxes.append(("led", gid, (x1, ly - sw / 2, x2, ly + sw / 2)))
                if step_of(ly, "ledger line") % 2 or abs(x1 - (hx - 0.4 * S)) > 0.05:
                    err.append(f"{ctx}: ledger line misplaced")
            hw = HEAD_W * S
            boxes.append(("head", gid, (hx, hy - 0.5 * S, hx + hw, hy + 0.5 * S)))
            sx1, sy1, sx2, sy2, ssw = stem
            up = sy2 < sy1
            if up != (st < 4):
                err.append(f"{ctx}: stem points {'up' if up else 'down'} on step {st}")
            if up and abs((sx1 + ssw / 2) - (hx + hw)) > 0.05:
                err.append(f"{ctx}: up stem is not on the right edge of its head")
            if not up and abs((sx1 - ssw / 2) - hx) > 0.05:
                err.append(f"{ctx}: down stem is not on the left edge of its head")
            if abs(abs(sy2 - sy1) - STEM_LEN * S) > 0.05 or abs(abs(sy1 - hy) - STEM_ANCH * S) > 0.05 or abs(sx1 - sx2) > 0.001:
                err.append(f"{ctx}: stem length or start wrong")
            boxes.append(("stem", gid, (sx1 - ssw / 2, min(sy1, sy2), sx1 + ssw / 2, max(sy1, sy2))))
            res["notes"].append(dict(x=hx + hw / 2, step=st, letter=l, octave=o, dn=dn, dur=dur, ledger=want, above=st > 8, below=st < 0, stem_up=up))
            if want:
                res["ledger_above" if st > 8 else "ledger_below"] = max(res["ledger_above" if st > 8 else "ledger_below"], want)
        elif t == "line" and c == "bar":
            x = float(e.attrib["x1"])
            bars.append(x)
            boxes.append(("bar", None, (x - 0.08 * S, float(e.attrib["y1"]), x + 0.08 * S, float(e.attrib["y2"]))))
        elif t == "line" and c == "barf":
            x = float(e.attrib["x1"])
            barfs.append(x)
            boxes.append(("barf", None, (x - 0.25 * S, float(e.attrib["y1"]), x + 0.25 * S, float(e.attrib["y2"]))))
        elif t == "line" and c == "bl":
            y = float(e.attrib["y1"])
            x1, x2 = float(e.attrib["x1"]), float(e.attrib["x2"])
            boxes.append(("bl", None, (x1, y - 0.5, x2, y + 0.5)))
            res["blanks"].append(dict(i=int(e.attrib["data-i"]), x=(x1 + x2) / 2, w=x2 - x1))
        elif t == "text" and c == "lb":
            x, y, fs = float(e.attrib["x"]), float(e.attrib["y"]), float(e.attrib["font-size"])
            wd = text_w(e.text, 500, fs)
            boxes.append(("lb", None, (x, y - CAP * fs, x + wd, y)))
            res["labels"].append(dict(i=int(e.attrib["data-i"]), x=x + wd / 2, text=e.text, y=y, fs=fs))
    if not res["clef"]:
        err.append(f"{ctx}: no clef")
        return res
    # key from the signature glyphs
    sigs.sort(key=lambda d: d["x"])
    res["sig"] = sigs
    kinds = {s["acc"] for s in sigs}
    if len(kinds) > 1:
        err.append(f"{ctx}: signature mixes sharps and flats")
    kind = next(iter(kinds)) if kinds else ""
    if sigs and [s["pitch"] for s in sigs] != IND_SIG[kind][:len(sigs)]:
        err.append(f"{ctx}: signature signs in the wrong order or places {[s['pitch'] for s in sigs]}")
    if len(sigs) > 3:
        err.append(f"{ctx}: more than 3 sharps or flats")
    key = key_from_sig(kind, len(sigs))
    res["key"] = key
    if key is None:
        err.append(f"{ctx}: signature is not one of the seven keys")
    if res["kind"] != "sig":
        if sorted(tss) != [0, 1]:
            err.append(f"{ctx}: time signature 4/4 is missing")
        barfs_, bars_ = sorted(barfs), sorted(bars)
        if len(barfs_) != 1 or not bars_ or abs(bars_[-1] + 0.33 * S - barfs_[0]) > 0.05:
            err.append(f"{ctx}: final barline wrong")
            inter = []
        else:
            inter = bars_[:-1]
        res["nbars"] = len(inter) + 1
        res["notes"].sort(key=lambda d: d["x"])
        sums = [0] * res["nbars"]
        for nt in res["notes"]:
            sums[sum(1 for b in inter if b < nt["x"])] += nt["dur"]
        res["sums"] = sums
        if res["kind"] != "draw" and any(sv != 4 for sv in sums):
            err.append(f"{ctx}: bars add up to {sums}, not 4 beats each")
        if res["kind"] == "draw" and (len(res["notes"]) != 1 or res["nbars"] != 2):
            err.append(f"{ctx}: a draw staff must have 1 drawn note and 2 bars")
        # solfege from the drawn geometry
        if key:
            rl, ro = IND_TONIC[key]
            tdn = ro * 7 + LETTERS.index(rl)
            rpc = {v: k for k, v in IND_PC_NAME.items()}[key]
            for nt in res["notes"]:
                off = nt["dn"] - tdn
                nt["off"] = off
                if not 0 <= off <= 7:
                    err.append(f"{ctx}: a note lies outside low do .. high do (offset {off})")
                    nt["deg"] = None
                    continue
                d = off % 7
                nt["deg"] = d
                nt["syl"] = SYL[d]
                nt["prime"] = off == 7
                acc = 0
                if nt["letter"] in [s["letter"] for s in sigs]:
                    acc = 1 if kind == "#" else -1
                if (PCS[nt["letter"]] + acc) % 12 != (rpc + IND_MAJOR[d]) % 12:
                    err.append(f"{ctx}: note {nt['letter']} is not degree {d} of {key} major")
                if nt["letter"] != LETTERS[(LETTERS.index(rl) + d) % 7]:
                    err.append(f"{ctx}: letter mismatch for degree {d}")
    # clearance and clipping
    for i in range(len(boxes)):
        ti, gi, bi = boxes[i]
        if bi[0] < 0.4 or bi[1] < 0.4 or bi[2] > w - 0.4 or bi[3] > h - 0.4:
            err.append(f"{ctx}: {ti} is clipped by the edge of its drawing {tuple(round(v, 1) for v in bi)} in {w:.0f}x{h:.0f}")
        for j in range(i + 1, len(boxes)):
            tj, gj, bj = boxes[j]
            if gi is not None and gi == gj:
                continue
            if {ti, tj} in ({"lb", "bl"}, {"bar", "barf"}) or (ti == tj == "ts"):
                continue
            if overlap(bi, bj, PAD_PT):
                err.append(f"{ctx}: {ti} and {tj} closer than {PAD_PT} pt")
    return res


def parse_all(html):
    out, errs = {}, []
    for m in RX_SVGS.finditer(html):
        r = parse_svg(m.group(0))
        errs += r["errs"]
        if r["ctx"] in out and r["ctx"] not in ("ref:",):
            pass
        out.setdefault(r["ctx"], r)
    return out, errs


def sylls(r):
    return [n["syl"] for n in r["notes"]]


def offs(r):
    return [n["off"] for n in r["notes"]]


def name_txt(k):
    return k[0] + ("♭" if k[1:] == "b" else "")


def strip_html(x):
    x = re.sub(r'<span class="ac s">.*?</span>', "♯", x)
    x = re.sub(r'<span class="ac f">.*?</span>', "♭", x)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x)).strip()


def check_melody_rules(r, errs):
    ctx, mel = r["ctx"], r["mel"]
    ns = r["notes"]
    if r["kind"] in ("sig",) or not ns:
        return
    o = [n.get("off") for n in ns]
    if None in o:
        return
    if r["kind"] != "draw":
        if o[-1] not in (0, 7):
            errs.append(f"{ctx}: melody does not end on do")
        if {n["dur"] for n in ns} - {1, 2}:
            errs.append(f"{ctx}: note values other than quarter and half")
    d = [abs(b - a) for a, b in zip(o, o[1:])]
    if mel == "scale":
        if o not in (list(range(8)), list(range(7, -1, -1))):
            errs.append(f"{ctx}: not a full scale up or down {o}")
    elif mel == "step" and (set(d) != {1} and d):
        errs.append(f"{ctx}: a stepwise melody has a leap {o}")
    elif mel == "triad" and any(x not in (0, 2, 4, 7) for x in o):
        errs.append(f"{ctx}: a do-mi-sol melody uses another note {o}")
    elif mel == "mix" and not (2 in d and 1 in d and max(d) <= 2):
        errs.append(f"{ctx}: a mixed melody needs steps and skips of a third only {o}")
    if mel == "draw" or r["kind"] == "draw":
        pass


def verify_html():
    errs = []
    path = os.path.join(BUILD, "resource.html")
    if not os.path.exists(path):
        return ["build/resource.html missing"], None, None
    html = open(path).read()
    pages = ["<section class=\"page" + p for p in html.split('<section class="page')[1:]]
    P, e1 = parse_all(html)
    errs += e1
    for pv in ("preview.html", "cover.html", "p3.html"):
        pth = os.path.join(BUILD, pv)
        if os.path.exists(pth):
            Q, e2 = parse_all(open(pth).read())
            errs += [f"{pv}: {x}" for x in e2]
            for k, v in Q.items():
                P.setdefault(k, v)
    facts = dict(html=html, pages=pages, P=P, keys_seen=set(), ledger={"above": 0, "below": 0}, nchecked=0, mels={}, kinds={})
    for r in P.values():
        facts["ledger"]["above"] = max(facts["ledger"]["above"], r["ledger_above"])
        facts["ledger"]["below"] = max(facts["ledger"]["below"], r["ledger_below"])
        if r["attr_key"] and r["key"] and r["attr_key"] != r["key"]:
            errs.append(f"{r['ctx']}: drawn signature is {r['key']} major, generator said {r['attr_key']}")
        check_melody_rules(r, errs)
        # every printed label sits under its note and is that note's syllable
        if r["notes"] and r["kind"] not in ("draw", "sig"):
            exp_prime = r["ctx"].startswith("ref:") or r["ctx"].startswith("K.W11.")
            for lb in r["labels"]:
                cand = [n for n in r["notes"] if abs(n["x"] - lb["x"]) < 0.6]
                if len(cand) != 1 or cand[0].get("syl") is None:
                    errs.append(f"{r['ctx']}: label '{lb['text']}' is not centred under one note")
                    continue
                n = cand[0]
                want = n["syl"] + (PRIME if (n["prime"] and exp_prime) else "")
                if lb["text"] != want:
                    errs.append(f"{r['ctx']}: label '{lb['text']}' under a note that is '{want}'")
                facts["nchecked"] += 1
            for b in r["blanks"]:
                cand = [n for n in r["notes"] if abs(n["x"] - b["x"]) < 0.6]
                if len(cand) != 1:
                    errs.append(f"{r['ctx']}: blank line is not centred under one note")
            if r["kind"] in ("blank", "given"):
                if len(r["blanks"]) != len(r["notes"]) or sorted(b["i"] for b in r["blanks"]) != list(range(len(r["notes"]))):
                    errs.append(f"{r['ctx']}: blank lines do not match the notes")
            if r["kind"] == "blank" and r["labels"]:
                errs.append(f"{r['ctx']}: a blank item prints a syllable")
            if r["kind"] == "ans" and len(r["labels"]) != len(r["notes"]):
                errs.append(f"{r['ctx']}: answer staff must label every note")
            # blank and label share a slot
            if r["kind"] == "given":
                if not r["labels"] or len(r["labels"]) >= len(r["notes"]):
                    errs.append(f"{r['ctx']}: 'given' item must show some, not all, syllables")
    return errs, facts, P


def cells_of(page_html):
    out = {}
    for m in RX_CELL.finditer(page_html):
        at = dict(RX_ATTR.findall(m.group(1)))
        if "data-item" in at:
            out[at["data-item"]] = (at, strip_html(m.group(2)))
    for m in re.finditer(r'<div class="dd" data-ws="(W\d+)" data-item="([^"]+)">', page_html):
        out[m.group(2)] = ({"data-ws": m.group(1), "data-item": m.group(2), "draw": "1"}, "")
    return out


EXPECT = {   # worksheet -> (keys, key-once?, mels, needs given, needs halves)
    1: ({"C"}, False, {"scale", "step"}), 2: ({"C"}, False, {"step"}), 3: ({"G", "F"}, False, {"scale"}), 4: ({"D", "Bb"}, False, {"scale"}),
    5: ({"A", "Eb"}, False, {"scale"}), 6: (set(KEYS), True, {"step"}), 7: (set(KEYS), True, {"step"}), 8: ({"C", "G", "F", "D", "Bb", "A"}, True, {"mix"}),
    9: (set(KEYS), True, {"triad"}), 10: (set(KEYS), True, {"mix"}), 11: (set(KEYS), True, {"draw"}), 12: ({"F", "D", "Eb", "G", "A", "Bb"}, True, {"step", "mix", "triad"}),
}


def verify_ws(facts):
    errs = []
    P, pages = facts["P"], facts["pages"]
    wsid = {}
    for i, pg in enumerate(pages):
        m = re.match(r'<section class="page" data-ws="W(\d+)"', pg)
        if m:
            wsid[int(m.group(1))] = i + 1
    if sorted(wsid) != list(range(1, NWS + 1)) or [wsid[n] for n in sorted(wsid)] != list(range(P_WS0, P_WS0 + NWS)):
        errs.append(f"claim: worksheets on pages {wsid}")
    for n_, i_ in wsid.items():       # direction wording vs. what is actually drawn
        recs = [r for k_, r in P.items() if k_.startswith(f"W{n_}.") and r.get("kind") == "draw"]
        if not recs:
            continue
        dtxt = re.sub(r"\s+", " ", strip_html(re.search(r'<div class="part">(.*?)</div>', pages[i_ - 1], re.S).group(1)))
        for r in recs:
            given, todraw = len(r["notes"]), len(r["labels"]) - len(r["notes"])
            if given != 1 or f"({todraw} notes per staff)" not in dtxt or "after the first one" not in dtxt or "every other" in dtxt:
                errs.append(f"W{n_} directions say '{dtxt}' but {given} note is given and {todraw} must be drawn ({r['ctx']})")
    keypages = {}
    for i, pg in enumerate(pages):
        if 'class="lv ak"' in pg:
            keypages[i + 1] = cells_of(pg)
    if sorted(keypages) != list(range(P_KEY0, P_KEY0 + NKEY)):
        errs.append(f"claim: answer keys on pages {sorted(keypages)}")
    where = {}
    for pno, cells in keypages.items():
        for iid in cells:
            where[iid] = pno
    seen_all = set()
    facts["w_info"] = {}
    for n in range(1, NWS + 1):
        pg = pages[wsid[n] - 1]
        items = re.findall(r'<div class="it" data-item="(W\d+\.\d+)" data-kind="(\w+)" data-mel="(\w*)">', pg)
        segs = re.split(r'<div class="it" data-item=', pg)[1:]
        ids = [i for i, _, _ in items]
        if ids != [f"W{n}.{j}" for j in range(1, len(ids) + 1)] or not ids:
            errs.append(f"W{n}: item ids {ids}")
        pnos = {where.get(i) for i in ids}
        if len(pnos) != 1 or None in pnos:
            errs.append(f"W{n}: answers are on pages {pnos}")
            continue
        kp = pnos.pop()
        if f"Answer key on page {kp} · Page {wsid[n]}" not in pg:
            errs.append(f"W{n}: footer cross-reference does not say page {kp}")
        if f'<div class="lv">{WS_TAG[n]} · {n}</div>' not in pg:
            errs.append(f"W{n}: header tag wrong")
        if f"{n}. {rich(WS_TITLE[n])}" not in pg:
            errs.append(f"W{n}: title heading wrong")
        rs = [P.get(i) for i in ids]
        if None in rs:
            errs.append(f"W{n}: an item svg is missing")
            continue
        keys = [r["key"] for r in rs]
        mels = {r["mel"] for r in rs}
        ekeys, once, emels = EXPECT[n]
        if set(keys) != ekeys or (once and len(set(keys)) != len(keys)):
            errs.append(f"W{n}: keys used {keys}, directions say {sorted(ekeys)}{' once each' if once else ''}")
        if mels - emels or (n in (1, 12) and mels != emels and n == 12):
            errs.append(f"W{n}: melody types {mels}, expected {emels}")
        seen_all |= set(keys)
        facts["w_info"][n] = dict(keys=keys, mels=mels, kinds=[r["kind"] for r in rs], durs=[[x["dur"] for x in r["notes"]] for r in rs])
        if len(keypages[kp]) and not all(f'data-ws="W{n}"' in m for m in [re.search(r'<div class="(?:kc|dd)" data-ws="W\d+" data-item="' + re.escape(i) + r'"', pages[kp - 1]).group(0) for i in ids]):
            errs.append(f"W{n}: answer cell labelled with another worksheet")
        for (iid, kind, mel), seg, r in zip(items, segs, rs):
            at, txt = keypages[kp][iid]
            has_keyline = "<span class=\"lab\">Key:</span>" in seg
            if r["kind"] != kind or r["mel"] != mel:
                errs.append(f"{iid}: html attributes differ from the svg")
            if has_keyline != ("data-key" in at):
                errs.append(f"{iid}: the 'Key:' line and the answer key disagree")
            if "data-key" in at:
                if at["data-key"] != r["key"] or f"{name_txt(r['key'])} major" not in txt:
                    errs.append(f"{iid}: key answer '{at['data-key']}/{txt}' but the signature is {r['key']} major")
                facts["nchecked"] += 1
            if kind in ("blank", "given"):
                syl = " ".join(sylls(r))
                if n == 8:
                    dos = [str(i + 1) for i, nn in enumerate(r["notes"]) if nn["deg"] == 0]
                    if at.get("data-dos") != " ".join(dos) or len(dos) < 2 or f"do under notes {', '.join(dos)}" not in txt:
                        errs.append(f"{iid}: 'find do' answer {at.get('data-dos')} but do is note(s) {dos}")
                else:
                    if at.get("data-syl") != syl or syl not in txt:
                        errs.append(f"{iid}: answer '{at.get('data-syl')}' but the drawn notes are {syl}")
                facts["nchecked"] += 1
            elif kind == "lab":
                last = r["notes"][-1]
                acc = "#" if (last["letter"] in [s["letter"] for s in r["sig"]] and r["sig"][0]["acc"] == "#") else "b" if (last["letter"] in [s["letter"] for s in r["sig"]]) else ""
                if last["deg"] != 0 or (last["letter"] + acc) != r["key"]:
                    errs.append(f"{iid}: the last note (do) is {last['letter']}{acc} but the key is {r['key']}")
                if [l["text"] for l in r["labels"]] != ["do"] or abs(r["labels"][0]["x"] - last["x"]) > 0.6:
                    errs.append(f"{iid}: the printed 'do' is not under the last note")
                facts["nchecked"] += 1
            elif kind == "draw":
                ar = P.get(f"K.{iid}")
                if ar is None:
                    errs.append(f"{iid}: drawn answer staff missing")
                    continue
                o = offs(ar)
                if ar["key"] != r["key"] or len(o) != 8 or any(x["dur"] != 1 for x in ar["notes"]) or o[0] != 0 or o[-1] not in (0, 7) or any(not 1 <= x <= 6 for x in o[1:-1]):
                    errs.append(f"{iid}: draw answer staff wrong {o}")
                want = [SYL[x % 7] + (PRIME if x == 7 else "") for x in o]
                if [l["text"] for l in sorted(r["labels"], key=lambda d: d["i"])] != want:
                    errs.append(f"{iid}: labels under the empty staff {[l['text'] for l in r['labels']]} differ from the notes of the answer {want}")
                ls = sorted(r["labels"], key=lambda d: d["i"])
                xs = [l["x"] for l in ls]
                pitch = (xs[-1] - xs[0]) / 7 if len(xs) == 8 else 0
                if len(xs) != 8 or any(abs(xs[k] - (xs[0] + k * pitch)) > 0.1 for k in range(8)) or abs(xs[0] - r["notes"][0]["x"]) > 0.6:
                    errs.append(f"{iid}: labels are not one per quarter slot starting under the drawn note")
                if r["nbars"] != 2 or not (xs[3] < r["notes"][0]["x"] + 4 * pitch - 0.5 * pitch + 0.1):
                    errs.append(f"{iid}: labels do not fall four to a bar")
                facts["nchecked"] += 1
    facts["keys_seen"] = seen_all
    if len(seen_all) != 7 or seen_all != set(KEYS):
        errs.append(f"claim: keys seen {sorted(seen_all)}, expected the seven {KEYS}")
    # keys pages: headings and ranges
    for i in range(NKEY):
        pno = P_KEY0 + i
        pg = pages[pno - 1]
        ws_here = sorted({int(x) for x in re.findall(r'data-ws="W(\d+)"', pg)})
        m = re.search(r'<div class="ln">Worksheets ([^<]+)</div>', pg)
        if not m or m.group(1) != rng_text(ws_here):
            errs.append(f"answer key page {pno}: header says '{m.group(1) if m else None}', page holds worksheets {rng_text(ws_here)}")
        for n in ws_here:
            if f"Page {wsid[n]}</span>" not in pg:
                errs.append(f"answer key page {pno}: block for worksheet {n} does not name page {wsid[n]}")
    # W-specific claims used in the teacher notes / directions
    wi = facts["w_info"]
    if any(not (wi[n]["mels"] <= {"scale", "step"}) for n in range(1, 8)):
        errs.append("claim: worksheets 1-7 must move by step only")
    if wi[9]["mels"] != {"triad"} or wi[8]["mels"] != {"mix"} or wi[10]["mels"] != {"mix"} or wi[12]["mels"] != {"step", "mix", "triad"}:
        errs.append("claim: teacher notes on steps/skips per worksheet do not match")
    if any(d != 1 for ds in wi[1]["durs"] for d in ds):
        errs.append("W1: directions say four quarter notes per bar")
    if not any(d == 2 for ds in wi[2]["durs"] for d in ds):
        errs.append("W2: directions mention half notes but none are drawn")
    if wi[1]["kinds"].count("given") < 1 or wi[3]["kinds"].count("given") < 1 or wi[4]["kinds"].count("given") < 1 or wi[5]["kinds"].count("given") < 1:
        errs.append("scale worksheets say 'some are already written' but none is")
    if "do" + PRIME not in " ".join(l["text"] for n in range(1, 2) for l in []) and not any(l["text"] == "do" + PRIME for i in range(1, 8) for l in P[f"W11.{i}"]["labels"]):
        errs.append("W11 directions mention do' but no label shows it")
    up = [r for i in range(1, 7) for r in [P[f"W1.{i}"]] if r["mel"] == "scale"]
    if not any(offs(r) == list(range(8)) for r in up) or not any(offs(r) == list(range(7, -1, -1)) for r in up):
        errs.append("W1: needs one scale up and one scale down")
    return errs


def verify_claims(facts):
    errs = []
    html, pages, P = facts["html"], facts["pages"], facts["P"]
    if len(pages) != TOTAL_PAGES:
        errs.append(f"claim: {len(pages)} pages drawn, constants say {TOTAL_PAGES}")
    if facts["ledger"]["above"] > 1 or facts["ledger"]["below"] > 1:
        errs.append(f"claim: most ledger lines {facts['ledger']}, text says at most one above and one below")
    t = pages[P_TEACH - 1]
    for need in (f"{NWS} worksheets", f"pages {P_KEY0}–{P_TERMS - 1}", key_where(), f"page {P_GUIDE}", f"Page {P_REF}", "at most one ledger line", "Seven major keys",
                 "Treble clef only, 4/4 only, quarter and half notes only", "Worksheets 1–7 move by step only", "Worksheet 9 uses the do-mi-sol skips",
                 "Worksheets 8 and 10 mix steps and skips; worksheet 12 has steps, skips and do-mi-sol", "there is no audio in this resource", "grades 3–8"):
        if need not in t:
            errs.append(f"teacher notes: missing '{need}'")
    for n in range(1, NWS + 1):
        if f"<tr><td>{n}</td><td>{rich(WS_TITLE[n])}</td><td>{rich(WS_SKILL[n])}</td><td>{P_WS0 + n - 1}</td></tr>" not in t:
            errs.append(f"teacher notes: row for worksheet {n} wrong")
    # independent rule tests for the guide / reference text
    for k in KEYS:
        n = KEY_N[k]
        rpc = {v: kk for kk, v in IND_PC_NAME.items()}[k]
        if n > 0 and (PCS[sig_letters(k)[-1]] + 1 + 1) % 12 != rpc:
            errs.append(f"guide rule 'a half step above the last sharp' fails for {k}")
        if n < -1 and sig_letters(k)[-2] != k[0]:
            errs.append(f"guide rule 'next-to-last flat' fails for {k}")
    if KEY_N["F"] != -1 or sig_letters("F") != ["B"]:
        errs.append("guide rule 'one flat is always F major' fails")
    if [b - a for a, b in zip(IND_MAJOR, IND_MAJOR[1:] + [12])] != [2, 2, 1, 2, 2, 2, 1]:
        errs.append("guide: half steps are not mi-fa and ti-do")
    g = pages[P_GUIDE - 1]
    for need in ("mi–fa", "ti–do", "F♯".replace("♯", ""), "Do is D", "Do is B", "mi to sol, and sol to high do"):
        if need not in strip_html(g) and need not in g:
            errs.append(f"guide: missing '{need}'")
    sc = P["ex:scale-C"]
    if sylls(sc) != ["do", "re", "mi", "fa", "sol", "la", "ti", "do"] or sc["key"] != "C" or sc["notes"][0]["ledger"] != 1 or not sc["notes"][0]["below"]:
        errs.append("guide: C major example wrong")
    sg = P["ex:scale-G"]
    if sg["key"] != "G" or len(sg["sig"]) != 1 or sg["sig"][0]["letter"] != "F" or sg["notes"][6]["letter"] != "F" or sylls(sg)[6] != "ti":
        errs.append("guide: G major example (ti is F sharp) wrong")
    for kk, cnt, knd in (("D", 2, "#"), ("Bb", 2, "b")):
        s = P[f"ex:sig-{kk}"]
        if s["key"] != kk or len(s["sig"]) != cnt or s["sig"][0]["acc"] != knd:
            errs.append(f"guide: signature example {kk} wrong")
    tu = P["ex:tune-C"]
    if offs(tu) != GUIDE_EX["degs"] or tu["key"] != "C" or offs(tu)[:3] != [0, 2, 4] or offs(tu)[-1] != 0:
        errs.append("guide: the melody text (starts on do, skips to sol, home to do) does not match the drawn notes")
    # reference page
    rp = pages[P_REF - 1]
    for k in KEYS:
        r = P[f"ref:{k}"]
        if r["key"] != k or offs(r) != [0, 7] or [n["dur"] for n in r["notes"]] != [2, 2] or [l["text"] for l in r["labels"]] != ["do", "do" + PRIME]:
            errs.append(f"reference: card {k} wrong")
        if f"Do is <b>{nm(k)}</b>: low do and high do are both {nm(k)}." not in rp:
            errs.append(f"reference: text for {k}")
        want = KEY_WORD[k].capitalize() if KEY_N[k] else "No sharps or flats"
        if want.split(":")[0] not in strip_html(rp) or (len(r["sig"]) and f"{abs(KEY_N[k])} {'sharp' if KEY_N[k] > 0 else 'flat'}" not in KEY_WORD[k]):
            errs.append(f"reference: signature text for {k}")
        if len(r["sig"]) != abs(KEY_N[k]):
            errs.append(f"reference: signature of {k}")
    # UPLOAD.md and tpt.json
    up = open(UPLOAD).read()
    desc = up.split("## 2. Description")[1].split("## 3.")[0]
    for need in (f"gives them {NWS} print-and-sing worksheets", f"({TOTAL_PAGES} pages, PDF", "seven major keys", "C, G, D and A major (no sharps, then 1 to 3 sharps) and F, B-flat and E-flat major (1 to 3 flats)",
                 "at most one ledger line above or below the staff", "Treble clef only, 4/4 only, quarter and half notes only", "there is no audio in this resource", "grades 3–8", "answer keys included",
                 "ends on do", "between low do and high do", "students need only a pencil"):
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
    if pl["Answer keys"] != NKEY:
        errs.append("UPLOAD.md: answer key page count differs from drawn pages")
    # cover and previews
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
        for m in re.finditer(r"(\d+) (?:MAJOR KEYS|keys)\b", text):
            if int(m.group(1)) != len(facts["keys_seen"]):
                errs.append(f"{fn}: claims {m.group(1)} keys, worksheets use {len(facts['keys_seen'])}")
        if fn == "cover.html":
            for need in (f"{TOTAL_PAGES} PAGES", f"{NWS} WORKSHEETS", "GRADES 3–8", "SOLFEGE", "SIGHT-SINGING", "ANSWER KEYS", "7 MAJOR KEYS", "STEPS + SKIPS", "NAME THE KEY", "2 SHARPS · DO = D"):
                if need not in re.sub(r"\s+", " ", text):
                    errs.append(f"cover: '{need}' missing")
            sc = P["cover:scale"]
            if sylls(sc) != ["do", "re", "mi", "fa", "sol", "la", "ti", "do"] or sc["key"] != "C" or len(sc["labels"]) != 8:
                errs.append("cover: the scale with syllables is wrong")
            sd = P["cover:sig-D"]
            if sd["key"] != "D" or len(sd["sig"]) != 2 or sd["sig"][0]["acc"] != "#":
                errs.append("cover: the D major card does not match its drawn signature")
        if fn == "p3.html":
            s, m_ = P["pv:sig-D"], P["pv:tune-D"]
            if s["key"] != "D" or len(s["sig"]) != 2 or [x["letter"] for x in s["sig"]] != ["F", "C"] or offs(m_) != PV_EX["degs"] or m_["key"] != "D":
                errs.append("p3: the drawn signature or melody differs from the text")
            tx = re.sub(r"\s+", " ", strip_html(h))
            for need in ("Two sharps: F♯ C♯", "A half step above C♯ is D", "Do is D", "Do is D, so the key is D major"):
                if need not in tx:
                    errs.append(f"p3: text '{need}' missing")
        if fn == "p1.html" and h.count('class="shot') != 3:
            errs.append("p1: shot count wrong")
    return errs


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






def norm_alnum(s):
    return re.sub(r"[^A-Z0-9 ]", "", s.upper().replace("\n", " "))


TAG_HEADINGS = {"Audience", "Language", "Programs & Methods", "Programs", "Resource Type", "Theme", "Holiday", "Seasonal",
                "Classroom Decor", "Forms", "Hands-on Activities", "Instruction", "Student Assessment", "Student Practice",
                "Teacher Tools", "Supports", "Special Education", "Specialty", "Speech Therapy"}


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
            if norm_alnum(f"{d}. {WS_TITLE[d]}") not in norm_alnum(t):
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
        if k == "w" and norm_alnum(f"{n}. {WS_TITLE[n]}") not in norm_alnum(t):
            errs.append(f"preview PDF page {i + 1}: should be worksheet {n}")
        if k == "guide" and "READING SOLFEGE ON THE STAFF" not in t.upper():
            errs.append(f"preview PDF page {i + 1}: should be the student guide")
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
        if not tt.startswith("Solfege Sight-Singing Worksheets"):
            errs.append("UPLOAD.md: title must lead with the search phrase")
    for need in (f"${PRICE}", f"{TOTAL_PAGES} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    if re.search(r"hand-?checked|checked by hand|handmade|classroom-tested|best[- ]?seller|no prep|\bAI\b|audio included|recordings? (?:included|provided)", up, re.I):
        errs.append("UPLOAD.md: forbidden claim wording")
    if re.search(r"\b1 (beats|pages|drills|notes|clefs|worksheets|keys)\b", up):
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
    for fn in ("cover.html", "resource.html"):
        h = open(os.path.join(BUILD, fn)).read()
        if ACCENT.lower() not in h.lower():
            errs.append(f"build/{fn}: current accent {ACCENT} not found")
    return errs


def check():
    errs = []
    if model_ok() is not True:
        errs.append("music model: " + str(model_ok()))
    e2, facts, P = verify_html()
    errs += e2
    if facts:
        errs += verify_ws(facts)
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
    nstaff = sum(1 for r in P.values() if r["notes"])
    print(f"CHECK OK: {NWS} worksheets, {TOTAL_PAGES} pages. {nstaff} drawn melodies parsed from geometry (clef anchor, sign glyphs, notehead positions, stems, barlines -> letters, octaves, durations, solfege): "
          f"{facts['nchecked']} labels/answers recomputed; keys {sorted(facts['keys_seen'])}; ledger lines max {facts['ledger']}; every bar = 4 beats; stems; low do..high do; "
          f"each melody ends on do; steps/skips per worksheet; clearance >= {PAD_PT:g} pt and no clipping; cross-references (answer-key page for every worksheet, ranges on key pages); "
          f"page/worksheet/key counts in pages, UPLOAD.md, tpt.json, cover and previews; layout margins; PDFs (Letter, cover image, preview 4 pages one watermark each, no key, fonts embedded); images 2000x2000.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
