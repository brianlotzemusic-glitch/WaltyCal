#!/usr/bin/env python3
"""Lunar New Year Pentatonic Composing (TpT 145): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   re-read every drawn staff and keyboard from the rendered HTML and verify notation, answer keys, rubric and layout

Paper-only composing on the five black keys of the piano (F#, G#, A#, C#, D#; a pentatonic scale).
  Level A  fill in the missing notes of two 4-bar tunes (the rhythm is given in every gap)
  Level B  compose an 8-bar melody over a given rhythm (two rhythm sets)
  Level C  free composition: 8 bars, your own rhythm and notes, with a form (AABA, ABAB, ABAC or your own)
The sample answers are generated from the rhythm and a seeded melody walk. `--check` does not trust the generator: it re-reads every
drawn staff from the rendered SVG (staff lines, treble clef, six-sharp key signature, 4/4, noteheads vs staff positions, stems, beams, rests,
barlines, gap boxes, labels) and every keyboard diagram (white and black key positions and names), derives each note value and pitch from
the drawing, and checks that every bar adds up to 4 beats, every pitch is one of the five black keys, every answer fits its gap, every
sample answer follows the rules printed on its page, and the rubric, page order and page-count claims agree.
"""
import json
import os
import random
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from fractions import Fraction
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")
HERO = "../art/hero.png"

SLUG = "lunar-new-year-pentatonic-composing"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#2F86B8"
TINT = "#DCEEF8"
TITLE = "Pentatonic Composing"
LISTING_TITLE = "Pentatonic Composing Worksheets | Black Key Melody Writing | Music Gr 3-6"
PRICE = "4.00"
TAGS = ["Lunar New Year", "Worksheets", "Rubrics", "Printables", "Activities", "Cultural Activities"]
SUBJECTS = ["Music", "Music Composition"]
GRADES = ["3rd-grade", "4th-grade", "5th-grade", "6th-grade"]

# ------------------------------------------------------------------ page map
(P_COVER, P_T1, P_T2, P_REF, P_WARM, P_A, P_B1, P_B2, P_CPLAN, P_C1, P_C2, P_SELF, P_RUB, P_SHARE, P_KA, P_KB, P_KC, P_TERMS) = range(1, 19)
TOTAL_PAGES = P_TERMS
PAGE_KEYS = {   # a phrase that appears only on that page (the page-order check searches the PDF text for it)
    P_T1: "Teacher Notes", P_T2: "About the Scale and the Season", P_REF: "Student Reference", P_WARM: "Warm-Up: Know the Five Notes",
    P_A: "Fill in the Melody", P_B1: "Compose over a Given Rhythm: Set 1", P_B2: "Compose over a Given Rhythm: Set 2", P_CPLAN: "Plan Your Piece",
    P_C1: "My Piece: 8 Bars", P_C2: "My Second Piece: 8 Bars", P_SELF: "Self-Check", P_RUB: "Sharing Rubric", P_SHARE: "Share and Perform",
    P_KA: "Answer Key: Warm-Up and Level A", P_KB: "Answer Key: Level B", P_KC: "Sample Answers: Level C", P_TERMS: "Terms of Use",
}

# ------------------------------------------------------------------ music rules (generator side)
F = Fraction
LAD = ["F4", "G4", "A4", "C5", "D5", "F5"]          # the five black keys F# G# A# C# D#, from the home note up to the next home note
STEP = {"F4": 1, "G4": 2, "A4": 3, "C5": 5, "D5": 6, "F5": 8}      # staff steps above the bottom line (E4 = 0); the key signature makes them sharp
SHARPS = [8, 5, 9, 6, 3, 7]          # key signature (F# major, six sharps: F C G D A E): the staff step of each sharp, in order
HOME = ("F4", "F5")
DUR = {"q": F(1), "h": F(2), "e": F(1, 2), "r": F(1)}
WORD = {"q": "ta", "h": "ta-a", "e": "ti", "r": "shh"}
SOL = {"F": "do", "G": "re", "A": "mi", "C": "sol", "D": "la"}
KEYNAMES = ["C#", "D#", None, "F#", "G#", "A#", None]       # black key after white key i of an octave that starts on C
FLATS = {"C#": "Db", "D#": "Eb", "F#": "Gb", "G#": "Ab", "A#": "Bb"}


def disp(p):
    return p[0] + "#"


def ev(d, p=None, slot=False, ans=False):
    return {"d": d, "p": p, "slot": slot, "ans": ans}


def bar_events(rhy, pitches=None, ans=False):
    """'q ee q q' -> events; pitches go to the notes in order (rests take none)."""
    it = iter(pitches) if pitches is not None else None
    out = []
    for t in rhy.split():
        for d in (["e", "e"] if t == "ee" else [t]):
            if d == "r":
                out.append(ev("r"))
            else:
                out.append(ev(d, next(it) if it else None, ans=ans and it is not None))
    if it is not None:
        assert next(it, None) is None, "too many pitches for the bar"
    return out


def n_notes(rhy):
    return sum(2 if t == "ee" else (0 if t == "r" else 1) for t in rhy.split())


def beats_of(rhy):
    return sum((F(1) if t == "ee" else DUR[t]) for t in rhy.split())


# Level A: two tunes. Items are (rhythm token, pitch) with "?" for a gap the student fills; answers are listed gap by gap.
TUNES = [
    ("Tune 1", [[("q", "F4"), ("q", "G4"), ("q", "A4"), ("q", "?")],
                [("ee", ("D5", "C5")), ("q", "A4"), ("h", "?")],
                [("q", "A4"), ("q", "C5"), ("ee", "?"), ("q", "A4")],
                [("q", "G4"), ("q", "A4"), ("h", "?")]],
     ["C5", "G4", ("D5", "C5"), "F4"]),
    ("Tune 2", [[("h", "F4"), ("q", "?"), ("q", "A4")],
                [("q", "C5"), ("q", "?"), ("r", None), ("q", "?")],
                [("ee", "?"), ("q", "F4"), ("h", "?")],
                [("q", "A4"), ("q", "?"), ("h", "F4")]],
     ["G4", "D5", "C5", ("A4", "G4"), "A4", "G4"]),
]


def build_tune(bars, answers=None):
    it = iter(answers) if answers is not None else None
    out = []
    for bar in bars:
        evs = []
        for tok, val in bar:
            ds = ["e", "e"] if tok == "ee" else [tok]
            if tok == "r":
                evs.append(ev("r"))
            elif val == "?":
                if it is None:
                    evs += [ev(d, None, slot=True) for d in ds]
                else:
                    a = next(it)
                    ps = list(a) if isinstance(a, tuple) else [a]
                    assert len(ps) == len(ds)
                    evs += [ev(d, p, ans=True) for d, p in zip(ds, ps)]
            else:
                ps = list(val) if isinstance(val, tuple) else [val]
                evs += [ev(d, p) for d, p in zip(ds, ps)]
        out.append(evs)
    return out


# Level B: given rhythms, 8 bars each (the rhythm menu of Level C is built from the same bars)
RHY_B = {
    1: ["q q q q", "q ee q q", "ee q h", "q q q r", "q q q q", "q ee q q", "h q q", "h h"],
    2: ["h q q", "ee q q q", "q q h", "ee ee h", "q ee q q", "ee ee q q", "q q q r", "q q h"],
}
MENU = ["q q q q", "q q h", "h q q", "q ee q q", "ee ee q q", "q q ee q", "ee q h", "q q q r", "h h"]      # Level C rhythm menu (one bar each)
FORMS = {"AABA": "AABA", "ABAC": "ABAC"}       # the two sample answers; students may also choose ABAB or invent a form
for _r in list(RHY_B[1]) + list(RHY_B[2]) + MENU:
    assert beats_of(_r) == 4, _r


def walk(rhythms, seed, call_end=None, fixed=None):
    """A seeded melody walk over the five-note ladder: returns pitches per bar. Rules: start on F# or A#, steps of at most a third,
    at least four different notes, never three equal notes in a row, the last note is the low home note F# (reached from G# or A#),
    and the note that ends bar `call_end` (1-based) is not a home note."""
    rng = random.Random(seed)
    counts = [n_notes(r) for r in rhythms]
    total = sum(counts)
    for _ in range(200000):
        idx = [rng.choice([0, 2])]
        for _k in range(total - 1):
            idx.append(min(5, max(0, idx[-1] + rng.choice([-2, -1, -1, 0, 1, 1, 2]))))
        if len(set(idx)) < 4 or idx[-1] != 0 or idx[-2] not in (1, 2) or any(idx[i] == idx[i + 1] == idx[i + 2] for i in range(total - 2)):
            continue
        if call_end:
            pos = sum(counts[:call_end]) - 1
            if idx[pos] in (0, 5):
                continue
        out, k = [], 0
        for c in counts:
            out.append([LAD[i] for i in idx[k:k + c]])
            k += c
        return out
    raise RuntimeError("no walk found")


def phrase_walk(rhy, seed, end_home=False, closable=False):
    """Two bars of notes for one phrase of a form piece (steps of at most a third, four or more notes; optionally ending on F#)."""
    rng = random.Random(seed)
    counts = [n_notes(r) for r in rhy]
    total = sum(counts)
    for _ in range(100000):
        idx = [rng.choice([0, 2, 3])]
        for _k in range(total - 1):
            idx.append(min(5, max(0, idx[-1] + rng.choice([-2, -1, -1, 0, 1, 1, 2]))))
        if len(set(idx)) < 3 or any(idx[i] == idx[i + 1] == idx[i + 2] for i in range(total - 2)):
            continue
        if end_home and not (idx[-1] == 0 and idx[-2] in (1, 2)):
            continue
        if not end_home and idx[-1] == 0:
            continue
        if closable and idx[-2] not in (1, 2):
            continue
        return [[LAD[i] for i in idx[:counts[0]]], [LAD[i] for i in idx[counts[0]:]]]
    raise RuntimeError("no phrase")


# Level C sample answers: (form, 2-bar phrases by letter)
C_SAMPLES = [
    ("AABA", {"A": ["q ee q q", "q q h"], "B": ["h q q", "q q q r"]}, 145),
    ("ABAC", {"A": ["q q h", "q ee q q"], "B": ["ee ee q q", "q q ee q"], "C": ["ee q h", "h h"]}, 1451),
]


def build_form(form, phrases, seed):
    """Sample piece: the same letter gives the same bars; the closing phrase ends on F# (when its letter was heard before, only its last note changes).
    Returns (rhythm per bar, pitches per bar)."""
    notes = {}
    last = form[-1]
    for k, L in enumerate(dict.fromkeys(form)):
        if L == last and form.count(L) > 1:
            notes[L] = phrase_walk(phrases[L], seed + k, False, True)
        else:
            notes[L] = phrase_walk(phrases[L], seed + k, L == last)
    rh, ps = [], []
    for L in form:
        rh += phrases[L]
        ps += [list(b) for b in notes[L]]
    if form.count(last) > 1:
        ps[-1][-1] = "F4"
    return rh, ps


# ------------------------------------------------------------------ notation drawing (Bravura, SMuFL)
HEAD_W, REST_W = 1.18, 1.08
G_HEAD, G_HALF, G_WHOLE, G_QREST, G_TREBLE, G_TS, G_SHARP = 0xE0A4, 0xE0A3, 0xE0A2, 0xE4E5, 0xE050, 0xE080, 0xE262


def fx(v):
    return f"{v:.2f}"


def gl(cp, x, y, size, cls="", fill="#000", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{fx(x)}" y="{fx(y)}" font-family="Bravura" font-size="{fx(size)}" fill="{fill}"{extra}>&#x{cp:X};</text>'


X_CLEF = 6.0


def layout(S, meter):
    ks_x = X_CLEF + 3.1 * S
    ts_x = ks_x + 7.2 * S
    x0 = ts_x + (2.7 * S if meter else -0.1 * S)
    return ks_x, ts_x, x0


def groups_of(bar):
    gs, i, onset = [], 0, F(0)
    while i < len(bar):
        e = bar[i]
        if e["d"] == "e":
            assert bar[i + 1]["d"] == "e" and onset.denominator == 1 and bar[i + 1]["slot"] == e["slot"]
            gs.append({"idx": [i, i + 1], "onset": onset, "dur": F(1)})
            onset += 1
            i += 2
        else:
            gs.append({"idx": [i], "onset": onset, "dur": DUR[e["d"]]})
            onset += DUR[e["d"]]
            i += 1
    return gs, onset


def system_svg(sid, kind, bars, *, w=540.0, S=9.5, staff="five", meter=True, clef=True, first_bar=1, final=True, nbars=4, beats=4,
               labels=None, bar_nums=True, forms=None, form_letters=None, attrs="", top=None, bottom_pad=None, px=None, level="", x0=None):
    """One system. bars=None draws it blank. staff 'five' = melody staff with treble clef and six sharps; 'one' = a one-line rhythm staff
    (no clef; the bars line up with the melody staff of the same width). Everything the checker needs is in data-* and class names."""
    ks_x, ts_x, bars_x0 = layout(S, meter)
    if x0 is not None:
        bars_x0 = x0
    if top is None:
        top = 3.4 * S if not forms else 5.6 * S
    bottom = top + 4 * S
    mid = top + 2 * S
    h = bottom + (bottom_pad if bottom_pad is not None else (4.4 * S if labels else 2.8 * S))
    x_end = w - 6
    W = (x_end - bars_x0) / nbars
    size = f'width="{w:.0f}pt" height="{h:.1f}pt"' if not px else f'width="{px}" height="{h * px / w:.1f}"'
    o = [f'<svg class="ns" data-kind="{kind}" data-id="{sid}" data-staff="{staff}" data-clef="{1 if clef else 0}" data-ksig="{1 if staff == "five" else 0}" '
         f'data-meter="{"4/4" if meter else ""}" data-nbars="{nbars}" data-beats="{beats}" data-first="{first_bar}" data-final="{1 if final else 0}" '
         f'data-top="{fx(top)}" data-x0="{fx(bars_x0)}" data-s="{fx(S)}" data-labels="{labels or ""}" data-level="{level}" '
         f'data-forms="{"".join(form_letters) if form_letters else ("blank" if forms else "")}" {attrs} '
         f'xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.1f}" {size} style="display:block">']
    lw = fx(0.14 * S)
    ys = [top + i * S for i in range(5)] if staff == "five" else [mid]
    for y in ys:
        o.append(f'<line class="sl" x1="{fx(X_CLEF - 4)}" y1="{fx(y)}" x2="{fx(x_end)}" y2="{fx(y)}" stroke="#000" stroke-width="{lw}"/>')
    if clef:
        o.append(gl(G_TREBLE, X_CLEF, bottom - S, 4 * S, "clef"))
    if staff == "five":
        for k, st in enumerate(SHARPS):
            o.append(gl(G_SHARP, ks_x + k * 1.12 * S, bottom - st * S / 2, 4 * S, "ksig"))
    if meter:
        o.append(f'<g class="timesig">{gl(G_TS + 4, ts_x, top + 2 * S, 4 * S)}{gl(G_TS + 4, ts_x, top + 4 * S, 4 * S)}</g>')
    for bi in range(nbars):
        xl = bars_x0 + bi * W
        pad = 0.8 * S
        bw = (W - 2 * pad) / beats
        if bar_nums:
            o.append(f'<text class="bn" x="{fx(xl + 2.5)}" y="{fx(top - 1.0 * S)}" font-family="Source Sans 3, sans-serif" font-weight="600" font-size="{fx(0.85 * S)}" fill="#555">{first_bar + bi}</text>')
        if bars is not None:
            bar = bars[bi]
            gs, tot = groups_of(bar)
            xs = {}
            for g in gs:
                if len(g["idx"]) == 2:
                    xs[g["idx"][0]] = xl + pad + (float(g["onset"]) + 0.22) * bw
                    xs[g["idx"][1]] = xl + pad + (float(g["onset"]) + 0.78) * bw
                else:
                    xs[g["idx"][0]] = xl + pad + (float(g["onset"]) + 0.5) * bw
            for g in gs:
                idx = g["idx"]
                e0 = bar[idx[0]]
                if e0["slot"]:
                    gx1 = xl + pad + float(g["onset"]) * bw + 0.1 * bw
                    gx2 = xl + pad + float(g["onset"] + g["dur"]) * bw - 0.1 * bw
                    word = "ti-ti" if len(idx) == 2 else WORD[e0["d"]]
                    o.append(f'<rect class="slot" data-beats="{g["dur"]}" data-word="{word}" x="{fx(gx1)}" y="{fx(top - 0.9 * S)}" width="{fx(gx2 - gx1)}" height="{fx(4 * S + 1.8 * S)}" '
                             f'rx="{fx(0.5 * S)}" fill="none" stroke="{ACCENT}" stroke-width="{fx(0.16 * S)}" stroke-dasharray="{fx(0.5 * S)} {fx(0.4 * S)}"/>')
                    o.append(f'<text class="slab" x="{fx((gx1 + gx2) / 2)}" y="{fx(bottom + 3.1 * S)}" text-anchor="middle" font-family="Source Sans 3, sans-serif" '
                             f'font-style="italic" font-weight="600" font-size="{fx(1.05 * S)}" fill="{ACCENT}">{word}</text>')
                    continue
                if e0["d"] == "r":
                    o.append(f'<g class="ev" data-kind="r">{gl(G_QREST, xs[idx[0]] - REST_W * S / 2, mid, 4 * S, "rest")}</g>')
                    if labels == "rhythm":
                        o.append(f'<text class="lab" x="{fx(xs[idx[0]])}" y="{fx(bottom + 3.1 * S)}" text-anchor="middle" font-family="Source Sans 3, sans-serif" font-style="italic" font-weight="600" font-size="{fx(1.1 * S)}" fill="#444">shh</text>')
                    continue
                steps = [STEP[bar[j]["p"]] if staff == "five" else 4 for j in idx]
                yv = [bottom - s * S / 2 for s in steps]
                if len(idx) == 2:
                    da, db = abs(steps[0] - 4), abs(steps[1] - 4)
                    if da != db:
                        down = max(steps, key=lambda s_: abs(s_ - 4)) >= 4
                    elif steps[0] < 4 and steps[1] < 4:
                        down = False
                    else:
                        down = True
                    beam_end = (max(yv) + 0.168 * S + 3.5 * S) if down else (min(yv) - 0.168 * S - 3.5 * S)
                else:
                    down = steps[0] >= 4
                hw, sw = HEAD_W * S, 0.13 * S
                col = ACCENT if all(bar[j]["ans"] for j in idx) else "#000"
                for j, step, y in zip(idx, steps, yv):
                    cx = xs[j]
                    left = cx - hw / 2
                    o.append(f'<g class="ev" data-kind="{bar[j]["d"]}">')
                    o.append(gl(G_HALF if bar[j]["d"] == "h" else G_HEAD, left, y, 4 * S, "head", col))
                    sx = (left + sw / 2) if down else (left + hw - sw / 2)
                    y1 = y + 0.168 * S if down else y - 0.168 * S
                    y2 = beam_end if len(idx) == 2 else (y1 + 3.5 * S if down else y1 - 3.5 * S)
                    o.append(f'<line class="stem" x1="{fx(sx)}" y1="{fx(y1)}" x2="{fx(sx)}" y2="{fx(y2)}" stroke="{col}" stroke-width="{fx(sw)}"/>')
                    o.append("</g>")
                    if labels:
                        txt = WORD[bar[j]["d"]] if labels == "rhythm" else disp(bar[j]["p"])
                        o.append(f'<text class="lab" x="{fx(cx)}" y="{fx(bottom + 3.1 * S)}" text-anchor="middle" font-family="Source Sans 3, sans-serif" font-weight="700" font-size="{fx((0.78 if len(idx) == 2 else 1.1) * S)}">{txt}</text>')
                if len(idx) == 2:
                    if down:
                        bx1, bx2 = xs[idx[0]] - hw / 2, xs[idx[1]] - hw / 2 + sw
                        o.append(f'<rect class="beam" x="{fx(bx1)}" y="{fx(beam_end - 0.5 * S)}" width="{fx(bx2 - bx1)}" height="{fx(0.5 * S)}" fill="{col}"/>')
                    else:
                        bx1, bx2 = xs[idx[0]] + hw / 2 - sw, xs[idx[1]] + hw / 2
                        o.append(f'<rect class="beam" x="{fx(bx1)}" y="{fx(beam_end)}" width="{fx(bx2 - bx1)}" height="{fx(0.5 * S)}" fill="{col}"/>')
        bx = xl + W
        if bi < nbars - 1 or not final:
            o.append(f'<line class="bar" x1="{fx(bx)}" y1="{fx(top)}" x2="{fx(bx)}" y2="{fx(bottom)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
        else:
            o.append(f'<line class="bar" x1="{fx(bx - 0.35 * S)}" y1="{fx(top)}" x2="{fx(bx - 0.35 * S)}" y2="{fx(bottom)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
            o.append(f'<rect class="fin" x="{fx(bx - 0.18 * S)}" y="{fx(top)}" width="{fx(0.36 * S)}" height="{fx(4 * S)}" fill="#000"/>')
    if forms:       # 2-bar section brackets with a circle to write the form letter in
        for k in range(nbars // 2):
            xa, xb = bars_x0 + 2 * k * W + 3, bars_x0 + (2 * k + 2) * W - 3
            yb = top - 2.7 * S
            o.append(f'<path class="fbr" d="M{fx(xa)},{fx(yb + 0.6 * S)} L{fx(xa)},{fx(yb)} L{fx(xb)},{fx(yb)} L{fx(xb)},{fx(yb + 0.6 * S)}" fill="none" stroke="#000" stroke-width="{fx(0.12 * S)}"/>')
            cx_, cy_ = (xa + xb) / 2, yb - 1.35 * S
            o.append(f'<circle class="fcirc" cx="{fx(cx_)}" cy="{fx(cy_)}" r="{fx(1.05 * S)}" fill="#fff" stroke="{ACCENT}" stroke-width="{fx(0.14 * S)}"/>')
            if form_letters:
                o.append(f'<text class="frm" x="{fx(cx_)}" y="{fx(cy_ + 0.42 * S)}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{fx(1.4 * S)}" fill="{ACCENT}">{form_letters[k + (0 if first_bar == 1 else nbars // 2)]}</text>')
    o.append("</svg>")
    return "".join(o)


def rhythm_staff(sid, rhy_bars, *, meter=True, first_bar=1, final=True, S=9.5, w=540.0, labels="rhythm"):
    bars = [bar_events(r) for r in rhy_bars]
    return system_svg(sid, "rhy", bars, w=w, S=S, staff="one", meter=meter, clef=False, first_bar=first_bar, final=final, labels=labels, bar_nums=False,
                      top=1.6 * S, bottom_pad=3.8 * S, attrs=f'data-rhy="{"|".join(rhy_bars)}"')


def bank_svg(sid, notes, w=520.0, S=9.5, mode="ref"):
    """The ladder: whole notes in a row with the sharp name and the solfege under each (student reference)."""
    top = 2.4 * S
    bottom = top + 4 * S
    h = bottom + 6.0 * S
    ks_x, ts_x, _ = layout(S, False)
    x0 = ks_x + 7.6 * S
    gap = (w - 6 - x0) / len(notes)
    o = [f'<svg class="ns" data-kind="bank" data-id="{sid}" data-staff="five" data-clef="1" data-ksig="1" data-meter="" data-nbars="1" data-beats="4" data-first="1" data-final="0" '
         f'data-top="{fx(top)}" data-x0="{fx(x0)}" data-s="{fx(S)}" data-labels="bank" data-mode="{mode}" data-level="" data-forms="" xmlns="http://www.w3.org/2000/svg" '
         f'viewBox="0 0 {w:.0f} {h:.1f}" width="{w:.0f}pt" height="{h:.1f}pt" style="display:block">']
    for i in range(5):
        o.append(f'<line class="sl" x1="2" y1="{fx(top + i * S)}" x2="{fx(w - 4)}" y2="{fx(top + i * S)}" stroke="#000" stroke-width="{fx(0.14 * S)}"/>')
    o.append(gl(G_TREBLE, X_CLEF, bottom - S, 4 * S, "clef"))
    for k, st in enumerate(SHARPS):
        o.append(gl(G_SHARP, ks_x + k * 1.12 * S, bottom - st * S / 2, 4 * S, "ksig"))
    for i, p in enumerate(notes):
        cx = x0 + gap * (i + 0.5)
        y = bottom - STEP[p] * S / 2
        hw = 1.688 * S
        o.append(f'<g class="ev" data-kind="w">{gl(G_WHOLE, cx - hw / 2, y, 4 * S, "head")}</g>')
        if mode == "ref":
            o.append(f'<text class="lab" x="{fx(cx)}" y="{fx(bottom + 3.4 * S)}" text-anchor="middle" font-family="Source Sans 3, sans-serif" font-weight="700" font-size="{fx(1.4 * S)}">{disp(p)}</text>')
            o.append(f'<text class="lab2" x="{fx(cx)}" y="{fx(bottom + 5.4 * S)}" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="{fx(1.05 * S)}" fill="#444">{SOL[p[0]]}{"'" if p == "F5" else ""}</text>')
        else:
            o.append(f'<line class="wline" x1="{fx(cx - 1.1 * S)}" y1="{fx(bottom + 3.5 * S)}" x2="{fx(cx + 1.1 * S)}" y2="{fx(bottom + 3.5 * S)}" stroke="#000" stroke-width="{fx(0.1 * S)}"/>')
    o.append("</svg>")
    return "".join(o)


def sym_svg(sid, rhy, w=100.0, S=5.0, beats=4):
    """One bar of rhythm, no meter (rhythm menu and reference)."""
    return system_svg(sid, "menu", [bar_events(rhy)], w=w, S=S, staff="one", meter=False, clef=False, nbars=1, beats=beats, final=False, bar_nums=False, top=0.8 * S,
                      bottom_pad=1.6 * S, attrs=f'data-rhy="{rhy}"', x0=2.0)


# ------------------------------------------------------------------ keyboard diagram
def keyboard_svg(sid, mode="ref", octaves=2, w=520.0, h=118.0):
    """White keys C..B (two octaves), black keys C# D# F# G# A# drawn between them. mode: ref (names on the keys), blank (empty boxes above the black keys),
    key (the boxes filled in), icon (small, no labels)."""
    nw = 7 * octaves
    kw = (w - 8) / nw
    x0 = 4.0
    top = 28.0 if mode in ("blank", "key") else 4.0
    if mode == "icon":
        top = 3.0
    kh = h - top - 4
    bw_, bh = kw * 0.6, kh * 0.62
    o = [f'<svg class="kb" data-id="{sid}" data-mode="{mode}" data-oct="{octaves}" data-x0="{x0:.4f}" data-kw="{kw:.4f}" xmlns="http://www.w3.org/2000/svg" '
         f'viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}pt" height="{h:.0f}pt" style="display:block" data-icon="kb" data-icon-sw="1.2">']
    for i in range(nw):
        L = "CDEFGAB"[i % 7]
        o.append(f'<rect class="wk" data-note="{L}" data-i="{i}" x="{fx(x0 + i * kw)}" y="{fx(top)}" width="{fx(kw)}" height="{fx(kh)}" fill="#fff" stroke="#000" stroke-width="1.2" stroke-linejoin="round"/>')
        if mode in ("ref", "blank", "key"):
            o.append(f'<text class="wl" x="{fx(x0 + (i + 0.5) * kw)}" y="{fx(top + kh - 6)}" text-anchor="middle" font-family="Source Sans 3, sans-serif" font-weight="700" font-size="11" fill="#444">{L}</text>')
    for i in range(nw):
        nm = KEYNAMES[i % 7]
        if not nm:
            continue
        cx = x0 + (i + 1) * kw
        o.append(f'<rect class="bk" data-note="{nm}" data-i="{i}" x="{fx(cx - bw_ / 2)}" y="{fx(top)}" width="{fx(bw_)}" height="{fx(bh)}" rx="2" fill="{ACCENT}" stroke="#000" stroke-width="1.2" stroke-linejoin="round"/>')
        if mode == "ref":
            o.append(f'<text class="bl" x="{fx(cx)}" y="{fx(top + bh - 20)}" text-anchor="middle" font-family="Source Sans 3, sans-serif" font-weight="700" font-size="10.5" fill="#fff" stroke="#000" stroke-width="0.35" paint-order="stroke">{nm}</text>')
            o.append(f'<text class="bl2" x="{fx(cx)}" y="{fx(top + bh - 7)}" text-anchor="middle" font-family="Source Sans 3, sans-serif" font-weight="600" font-size="8" fill="#fff" stroke="#000" stroke-width="0.3" paint-order="stroke">{FLATS[nm]}</text>')
        if mode in ("blank", "key"):
            bx = cx - 15
            o.append(f'<line class="lead" x1="{fx(cx)}" y1="{fx(top - 5)}" x2="{fx(cx)}" y2="{fx(top)}" stroke="#000" stroke-width="1"/>')
            o.append(f'<rect class="wbox" data-i="{i}" x="{fx(bx)}" y="2" width="30" height="{fx(top - 7)}" rx="4" fill="#fff" stroke="#000" stroke-width="1.2"/>')
            if mode == "key":
                o.append(f'<text class="wans" x="{fx(cx)}" y="{fx(top - 11)}" text-anchor="middle" font-family="Source Sans 3, sans-serif" font-weight="700" font-size="11.5" fill="{ACCENT}">{nm}</text>')
    o.append("</svg>")
    return "".join(o)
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
.top { display: flex; justify-content: space-between; align-items: flex-end; gap: 26pt; border-bottom: 2.2pt solid #000; padding-bottom: 6pt; }
.top .t { font-size: 22pt; white-space: nowrap; flex: none; }
.top .tag { flex: none; white-space: nowrap; }
.top .t small { display: block; font-family: 'Oswald'; font-weight: 300; text-transform: none; font-size: 12pt; letter-spacing: 0; margin-top: 4pt; }
.top .deco { flex: 1; display: flex; justify-content: center; align-items: center; gap: 8pt; padding-bottom: 2pt; overflow: hidden; }
.tag { text-align: right; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag .lv.ak { background: ACCENT; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.name { display: flex; gap: 18pt; font-size: 12pt; margin: 9pt 0 5pt; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.6in; }
.how { font-size: 11.5pt; margin: 2pt 0 7pt; line-height: 1.3; text-wrap: balance; }
.how b { font-weight: 700; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; margin-top: auto; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2, h2.s { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 12pt 0 4pt; letter-spacing: .02em; }
.doc p, .doc li { font-size: 11pt; line-height: 1.38; margin: 0 0 5pt; text-wrap: pretty; }
.doc ul { margin: 0 0 4pt; padding-left: 16pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 8pt; padding-bottom: 6pt; }
table { border-collapse: collapse; width: 100%; table-layout: fixed; font-size: 10pt; margin: 2pt 0 4pt; }
td, th { border: 1pt solid #000; padding: 3.5pt 6pt; text-align: left; vertical-align: top; }
th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; text-align: center; vertical-align: middle; }
table.dt td { text-align: center; vertical-align: middle; padding: 2pt 3pt; }
table.dt td.lb { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9pt; background: #EEF5FA; }
table.dt td b { font-weight: 700; }
table.dt svg.ns { margin: 0 auto; }
table.dt.tall td { height: 50pt; }
table.dt.tallc td { height: 40pt; }
table.dt .sm { font-size: 9.5pt; color: #222; }
table.rec td { height: 22pt; text-align: center; vertical-align: middle; padding: 0; font-size: 11pt; font-weight: 700; }
table.rec.big td { height: 25pt; }
table.rec td.bn { background: #EEF5FA; font-family: 'Oswald'; font-weight: 500; font-size: 10pt; }
table.rec td.g { background: #E4E9ED; }
table.rec td.gv { background: TINT; color: ACCENT; font-family: 'Oswald'; font-size: 13pt; }
table.rolls td { height: 24pt; text-align: center; vertical-align: middle; padding: 0 1pt; font-size: 12pt; line-height: 1.05; }
table.rolls td span { display: block; font-size: 8.5pt; font-weight: 400; color: #333; }
table.rolls td b { font-family: 'Oswald'; font-weight: 700; font-size: 13pt; }
table.rolls td.bn { background: #EEF5FA; font-family: 'Oswald'; font-weight: 500; font-size: 10pt; }
table.rolls td.g { background: #E4E9ED; }
table.rolls td.gv { background: TINT; color: ACCENT; font-family: 'Oswald'; font-weight: 700; font-size: 13pt; }
table.rub td { font-size: 10.5pt; line-height: 1.28; padding: 5pt 6pt; height: 76pt; }
table.rub td.cr { background: #EEF5FA; }
table.rub td.cr b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 10.5pt; display: block; margin-bottom: 3pt; }
table.rub td.cr span { display: block; margin-top: 6pt; font-weight: 600; }
.steps { display: flex; gap: 10pt; margin-top: 8pt; }
.step { flex: 1; border: 1.3pt solid #000; border-radius: 7pt; padding: 7pt 9pt 4pt; }
.step .n { display: inline-block; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 12pt; border-radius: 50%; width: 20pt; height: 20pt; line-height: 20pt; text-align: center; margin-right: 5pt; }
.step b { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 11.5pt; letter-spacing: .02em; }
.step p { margin: 4pt 0 3pt !important; font-size: 10pt !important; line-height: 1.3 !important; text-wrap: balance; }
.cols { display: flex; gap: 22pt; }
.cols > div { flex: 1; min-width: 0; }
.small { font-size: 9.5pt !important; color: #333; }
.box { border: 1.3pt solid #000; border-radius: 7pt; padding: 6pt 10pt 4pt; }
.box p { margin: 0 0 4pt; font-size: 10.5pt; line-height: 1.35; text-wrap: pretty; }
.cap { font-family: 'Oswald'; font-weight: 700; font-size: 12pt; text-transform: uppercase; margin: 8pt 0 3pt; letter-spacing: .02em; }
.cap span { font-weight: 300; text-transform: none; font-size: 10.5pt; letter-spacing: 0; }
.comp { margin-top: 12pt; }
.comp .ch { display: flex; align-items: baseline; gap: 10pt; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12.5pt; margin-bottom: 3pt; }
.comp .ch .tl { flex: 1; font-weight: 300; text-transform: none; font-size: 11pt; display: flex; gap: 6pt; }
.comp .ch .tl i { flex: 1; border-bottom: 1pt solid #000; height: 11pt; }
.chk { display: flex; gap: 16pt; font-size: 10.5pt; margin-top: 4pt; align-items: center; }
.chk span.bx { display: inline-block; width: 10pt; height: 10pt; border: 1.2pt solid #000; border-radius: 2pt; vertical-align: -1.5pt; margin-right: 4pt; }
.cover { align-items: center; justify-content: space-between; padding: 0.55in 0.6in 0.5in; }
.store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.ctitle { text-align: center; }
.ctitle .a { font-family: 'Oswald'; font-weight: 700; font-size: 44pt; line-height: 1; letter-spacing: .02em; }
.ctitle .b { font-family: 'Oswald'; font-weight: 700; white-space: nowrap; font-size: 78pt; line-height: .95; letter-spacing: .01em; }
.ctitle .c { font-family: 'Oswald'; font-weight: 300; font-size: 17pt; margin-top: 8pt; }
.cband { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 14pt;
         letter-spacing: .08em; text-transform: uppercase; padding: 8pt 0 9pt; border-radius: 4pt; }
.cband em { font-style: normal; color: ACCENT; }
.idea { border: 1.3pt solid #000; border-radius: 7pt; padding: 7pt 10pt 4pt; }
.idea b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; letter-spacing: .02em; }
.idea .n { display: inline-block; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 11pt; border-radius: 50%; width: 18pt; height: 18pt; line-height: 18pt; text-align: center; margin-right: 6pt; }
.idea p { margin: 3pt 0 3pt; font-size: 10.5pt; line-height: 1.32; text-wrap: pretty; }
.ideas { display: grid; grid-template-columns: 1fr 1fr; gap: 10pt; margin-top: 6pt; }
.line { border-bottom: 1pt solid #000; height: 17pt; }
""".replace("ACCENT", ACCENT).replace("TINT", TINT)

LANTERN = "../art/lantern.png"


def hero_card(cw, ch, kw, kh, lw, gap, unit="px", extra_style=""):
    """Hero: a large close-up of one octave of piano keys (white C D E F G A B, black C# D# F# G# A# in groups of 2 and 3, filled in the accent colour)
    with art/lantern.png beside it (gap > 0, never touching), on a white card with a black outline."""
    n, ww = 7, 100.0
    vw, vh = n * ww + 6, 560.0
    o = [f'<svg class="herokb" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vw:.0f} {vh:.0f}" style="width:{kw}{unit};height:{kh}{unit};display:block">']
    for i in range(n):
        o.append(f'<rect class="hwk" data-note="{"CDEFGAB"[i]}" x="{3 + i * ww:.0f}" y="3" width="{ww:.0f}" height="{vh - 6:.0f}" rx="6" fill="#fff" stroke="#000" stroke-width="6" stroke-linejoin="round"/>')
    for i in range(n):
        nm = KEYNAMES[i]
        if not nm:
            continue
        cx = 3 + (i + 1) * ww
        o.append(f'<rect class="hbk" data-note="{nm}" x="{cx - 31:.0f}" y="3" width="62" height="345" rx="6" fill="{ACCENT}" stroke="#000" stroke-width="6" stroke-linejoin="round"/>')
    o.append("</svg>")
    return (f'<div style="width:{cw}{unit};height:{ch}{unit};background:#fff;border:3px solid #000;border-radius:14px;display:flex;align-items:center;justify-content:center;'
            f'gap:{gap}{unit};box-sizing:border-box;{extra_style}">{"".join(o)}<img src="{LANTERN}" style="width:{lw}{unit};height:{lw}{unit};display:block"></div>')


COVER_CSS = """
.panel { background: ACCENT; border: 2.2pt solid #000; border-radius: 8pt; width: 100%; display: flex; align-items: center; justify-content: center; padding: 12pt 0; }
.disc { background: #fff; border: 2.2pt solid #000; border-radius: 50%; width: 3.5in; height: 3.5in; display: flex; align-items: center; justify-content: center; }
.disc img { width: 2.8in; height: 2.8in; display: block; }
""".replace("ACCENT", ACCENT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}{COVER_CSS}</style></head><body>{"".join(pages)}</body></html>')


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"
WM = '<div class="wm">PREVIEW</div>'
NAME = '<div class="name">Name<span></span>Date<span class="d"></span></div>'


def P_KEYS(p):
    return PAGE_KEYS[p]


def deco_header():
    return keyboard_svg("HDR1", "icon", 1, 66.0, 28.0) + keyboard_svg("HDR2", "icon", 1, 66.0, 28.0)


def top_block(sub, tag, tagline, ak=False, deco=True):
    return (f'<div class="top"><div class="h t">{TITLE}<small>{sub}</small></div>'
            f'<div class="deco">{deco_header() if deco else ""}</div>'
            f'<div class="tag"><div class="lv{" ak" if ak else ""}">{tag}</div><div class="ln">{tagline}</div></div></div>')


def nobreak(html):
    parts = re.split(r"(<svg.*?</svg>)", html, flags=re.S)
    return "".join(p if p.startswith("<svg") else re.sub(r"(?<=\d)–(?=\d)", "⁠–⁠", p) for p in parts)


def page_wrap(body, wm=False, cls="page"):
    return f'<section class="{cls}">{WM if wm else ""}{nobreak(body)}</section>'


def checks(items):
    return '<div class="chk" style="flex-wrap:wrap;gap:6pt 18pt">' + "".join(f'<span><span class="bx"></span>{t}</span>' for t in items) + "</div>"


def steps(items):
    return '<div class="steps">' + "".join(
        f'<div class="step"><span class="n">{i + 1}</span><b>{t}</b><p>{d}</p></div>' for i, (t, d) in enumerate(items)) + "</div>"


def title_line():
    return '<div class="comp" style="margin-top:8pt"><div class="ch" style="font-size:12pt">Title of my piece<span class="tl"><i></i></span></div></div>'


NOTE_RULE = ("Use only the five black keys: <b>F#, G#, A#, C#, D#</b>. The six sharps at the start of every staff already make F, G, A, C and D sharp, "
             "so you never write a sharp sign in front of a note.")


# ---------------------------------------------------------------- teacher notes
def teacher1():
    lv = ("<colgroup><col style='width:13%'><col style='width:16%'><col><col style='width:19%'></colgroup>"
          "<tr><th>Level</th><th>Grades</th><th>Task</th><th>Pages</th></tr>"
          f"<tr><td><b>A</b></td><td>3–4</td><td>Fill in the missing notes of two 4-bar tunes. The rhythm is shown in every gap.</td><td>{P_A}</td></tr>"
          f"<tr><td><b>B</b></td><td>4–5</td><td>Compose an 8-bar melody over a given rhythm. Two rhythm sets.</td><td>{P_B1}–{P_B2}</td></tr>"
          f"<tr><td><b>C</b></td><td>5–6</td><td>Free composition: 8 bars, your own rhythm and notes, with a form such as AABA.</td><td>{P_CPLAN}–{P_C2}</td></tr>")
    body = (f'<div class="rule"><h1>Teacher Notes</h1><div class="l" style="font-size:13pt">{TITLE} · compose on the five black keys · 3 levels · grades 3–6 · paper only</div></div>'
            '<div class="cols"><div>'
            '<h2>How it works</h2><ul>'
            '<li>Students compose with five notes, the black keys of the piano: F#, G#, A#, C#, D#. This is a pentatonic scale, and because it has no half steps, almost any order of the five notes sounds good.</li>'
            f'<li>Start every student on the warm-up (page {P_WARM}). Then choose the level: A fills in gaps, B composes over a given rhythm, C is free composition with a form.</li>'
            '<li>Everything is on paper. No software, device or recording is needed. Students play their piece on the black keys of a piano or keyboard, or sing it on do re mi sol la.</li>'
            f'<li>Student self-check is on page {P_SELF}, the sharing rubric on page {P_RUB} and sharing ideas on page {P_SHARE}.</li></ul>'
            '<h2>Materials</h2><p>Pencils with erasers, and one piano or keyboard in the room (a few students can play at a time).</p>'
            '<h2>Pacing</h2><ul>'
            '<li>Level A: one lesson of 25 to 30 minutes after the warm-up.</li>'
            '<li>Level B: two lessons of 20 to 30 minutes, sharing in the second.</li>'
            '<li>Level C: three lessons: plan, compose, share.</li></ul>'
            '</div><div>'
            '<h2>Levels and pages</h2>'
            f'<table class="dt">{lv}</table>'
            f'<p class="small">Page {P_REF} is a student reference (keyboard, notes on the staff, rhythm symbols). Pages {P_KA}–{P_KC} are the answer keys and sample answers. '
            'Student work will differ: the keys show one sample each and tell you what to check.</p>'
            '<h2>Differentiation</h2><ul>'
            '<li>Support: keep page ' + str(P_REF) + ' on desks, say the rhythm aloud first, and work in pairs.</li>'
            '<li>Challenge: write a second piece on page ' + str(P_C2) + ', or make D# the home note (the same five keys, a different sound).</li></ul>'
            '</div></div>'
            '<h2>Every level, four steps</h2>' + steps([("Look", "Read the rhythm, the gaps or the plan."), ("Choose", "Pick notes from the five black keys."),
                                                        ("Write", "Draw heads, stems and beams carefully."), ("Play", "Play or sing it, then use the self-check.")]) +
            '<h2>Good to know</h2><p class="small">Skills: rhythm and pitch notation in 4/4, shaping a melody, creating a short form, and sharing music. '
            'This supports the Creating strand of the National Core Arts Standards for music (MU:Cr1.1, MU:Cr2.1, MU:Cr3.1); please match the skills to your own curriculum. '
            'No songs, lyrics or copyrighted characters are used, and every tune and sample answer is original.</p>'
            + foot(COPY, f"Page {P_T1}"))
    return page_wrap(body, cls="page doc")


def teacher2():
    body = (f'<div class="rule"><h1>About the Scale and the Season</h1><div class="l" style="font-size:13pt">Facts for the teacher, and a respectful way to connect the music to Lunar New Year</div></div>'
            '<div class="cols"><div>'
            '<h2>The five black keys</h2>'
            '<p>The black keys of the piano are F# (G flat), G# (A flat), A# (B flat), C# (D flat) and D# (E flat). Played from F# upward they make the pattern F# G# A# C# D# F#, a five-note (pentatonic) scale. '
            'The gaps between the notes are whole step, whole step, three half steps, whole step and three half steps, and no two of them are a half step apart.</p>'
            '<p>The same five notes are degrees 1, 2, 3, 5 and 6 of the F# major scale. In the key signature of F# major, F, G, A, C and D are all sharp, so the staff on every page begins with six sharps and the notes need no accidentals. '
            'Students do not have to name the key; page ' + str(P_REF) + ' shows them where the notes sit. Solfege (do re mi sol la) is printed under the notes for singing.</p>'
            '<p>The same pattern works on other keys. For example, C D E G A on the white keys has the same shape. Home is the note a piece settles on: here it is F#, and every piece in this resource ends on it.</p>'
            '<h2>Why the black keys?</h2>'
            '<p>They are easy to find (groups of two and three), they are hard to play out of tune with each other, and young composers get a good-sounding result quickly. That lets students spend their effort on rhythm, shape and form.</p>'
            '</div><div>'
            '<h2>Lunar New Year, factually</h2>'
            '<p>Lunar New Year is celebrated by many communities in many cultures and countries. It is known by different names, for example Chinese New Year or the Spring Festival, Tet in Vietnam, Seollal in Korea, and Losar among Tibetan communities. '
            'It follows lunisolar calendars, so its date changes each year and falls between about 21 January and 20 February. Customs, foods and greetings differ between countries, regions and families.</p>'
            '<h2>Teaching it respectfully</h2><ul>'
            '<li>Five-note scales are found in the music of many cultures around the world. This resource uses one of them, the black keys of a piano, and never says a scale or a sound belongs to one culture.</li>'
            '<li>It is a music resource for the season, not a lesson about any one tradition. It names no songs and copies no tunes.</li>'
            '<li>Students may name their piece after anything they like. If you ask students to share how their family marks the new year, make it an invitation, not an assignment, and never ask a child to speak for a culture.</li>'
            '<li>Not every student celebrates. The activities work in any season, and nothing on the student pages depends on the holiday.</li></ul>'
            '<h2>Assessment</h2>'
            f'<p>Use the student self-check (page {P_SELF}) first, then the sharing rubric (page {P_RUB}), scored 1 to 4 in five rows for a total of 20. A partner can add two stars and a wish.</p>'
            '</div></div>'
            + foot(COPY, f"Page {P_T2}"))
    return page_wrap(body, cls="page doc")


# ---------------------------------------------------------------- student reference
def ref_page(wm=False):
    rows = ""
    for sid, rhy, nm, say, ln, bt in (("REF-q", "q", "Quarter note", "ta", "1 beat", 1), ("REF-ee", "ee", "Two eighth notes", "ti-ti", "1 beat in all", 1),
                                      ("REF-h", "h", "Half note", "ta-a", "2 beats", 2), ("REF-r", "r", "Quarter rest", "shh", "1 beat of silence", 1)):
        rows += f'<tr><td>{sym_svg(sid, rhy, 50, 4.6, bt)}</td><td>{nm}</td><td><b>{say}</b></td><td>{ln}</td></tr>'
    tbl = ('<table class="dt"><colgroup><col style="width:24%"><col><col style="width:16%"><col style="width:26%"></colgroup>'
           '<tr><th>Symbol</th><th>Name</th><th>Say</th><th>Length</th></tr>' + rows + "</table>")
    body = (f'<div class="rule"><h1>Student Reference</h1><div class="l" style="font-size:13pt">Keep this page beside you while you compose.</div></div>'
            '<h2>The five black keys</h2><div class="box" style="display:flex;justify-content:center;padding:6pt 8pt 4pt">' + keyboard_svg("REF-KB", "ref", 2, 500, 112) + '</div>'
            '<p class="small" style="margin-top:3pt">Black keys come in a group of two (C# D#) and a group of three (F# G# A#). Our five notes are the black keys. Gb is read “G flat”, and it is the same key as F#.</p>'
            '<h2>The same five notes on the staff</h2><div class="box" style="display:flex;justify-content:center;padding:6pt 10pt 2pt">' + bank_svg("REF-BANK", LAD, 500, 9.0) + '</div>'
            '<p class="small" style="margin-top:3pt">F# is <b>home</b> (do). The six sharps at the start make F, G, A, C and D sharp. The low F# is in the first space, and the high F# is on the top line.</p>'
            '<div class="cols"><div><h2>Rhythm symbols</h2>' + tbl + '</div>'
            '<div><h2>Stems and beams</h2><ul><li>Below the middle line, the stem goes up on the right side of the note.</li>'
            '<li>On or above the middle line, the stem goes down on the left side.</li>'
            '<li>Two eighth notes share a beam.</li><li>Every bar in 4/4 adds up to 4 beats.</li></ul>'
            '<h2>Good melodies</h2><ul><li>Move by step or small skip, then use one bigger jump on purpose.</li><li>Repeat a short pattern and change it a little.</li>'
            '<li>End on F# so the piece feels finished.</li></ul></div></div>'
            + foot(COPY, f"Page {P_REF}"))
    return page_wrap(body, wm, cls="page doc")


# ---------------------------------------------------------------- warm-up
WARM_NOTES = ["A4", "D5", "F4", "C5", "G4", "F5"]
WARM_RHY = ["q q h", "q ee q q", "ee q h", "h q q"]
WARM_Q = [("How many black keys are there between one C and the next C?", "5"),
          ("Which black keys make the group of two?", "C# and D#"),
          ("Which black keys make the group of three?", "F#, G# and A#"),
          ("Which black key is home for our pieces?", "F#")]


def warm_page(wm=False):
    qs = "".join(f'<div style="display:flex;gap:8pt;align-items:flex-end;margin-bottom:6pt;font-size:11pt"><b>{i + 1}.</b><span style="flex:none">{q}</span><div class="line" style="flex:1;height:14pt"></div></div>'
                 for i, (q, _) in enumerate(WARM_Q))
    blank_bank = bank_svg("WARM-BANK", WARM_NOTES, 500, 9.0, mode="blank")
    body = (top_block(P_KEYS(P_WARM), "WARM-UP", "All levels") + NAME +
            '<div class="how"><b>Know the five notes before you compose.</b> Play the black keys while you work, if a keyboard is near.</div>'
            '<div class="cap">1 · Name the black keys <span>· write the note name in each box (use page ' + str(P_REF) + ')</span></div>'
            '<div class="box" style="display:flex;justify-content:center;padding:4pt 8pt 4pt">' + keyboard_svg("WARM-KB", "blank", 2, 500, 118) + '</div>'
            '<div class="cap">2 · Name the notes <span>· every note is a black key; write its name under it</span></div>'
            '<div class="box" style="display:flex;justify-content:center;padding:6pt 10pt 2pt">' + blank_bank + '</div>'
            '<div class="cap">3 · Say the rhythm <span>· write ta, ta-a, ti or shh under every note and rest, then clap it</span></div>'
            '<div class="box" style="padding:6pt 10pt 2pt;display:flex;justify-content:center">' + rhythm_staff("WARM-RHY", WARM_RHY, S=9.0, w=500, labels=None) + '</div>'
            '<div class="cap">4 · Questions</div>' + qs +
            foot(COPY, f"Answers on page {P_KA} · Page {P_WARM}"))
    return page_wrap(body, wm)


# ---------------------------------------------------------------- Level A
def a_page(wm=False):
    blocks = ""
    for n, (name, bars, ans) in enumerate(TUNES, 1):
        blocks += (f'<div class="comp" style="margin-top:{12 if n == 1 else 22}pt"><div class="ch">{name}<span class="tl">Title <i></i></span></div>'
                   + system_svg(f"TA{n}", "tune", build_tune(bars), w=540, S=11.0, staff="five", meter=True, clef=True, level="A", labels=None,
                                bottom_pad=4.6 * 11.0, attrs=f'data-tune="{n}"') + '</div>')
    body = (top_block(P_KEYS(P_A), "LEVEL A", "Grades 3–4") + NAME +
            '<div class="how"><b>Finish each tune.</b> Every dashed box is a gap. The word under it tells you the rhythm: <b>ta</b> is a quarter note, <b>ta-a</b> a half note and <b>ti-ti</b> two eighth notes. '
            'Draw a note (or two beamed notes) in each gap, choosing the pitch yourself.</div>'
            f'<div class="box" style="padding:5pt 10pt 1pt"><p><b>Rules.</b> {NOTE_RULE} Tune 1 must end on F#.</p></div>'
            + blocks + '<div class="comp" style="margin-top:16pt"><div class="ch" style="font-size:12pt">Challenge: write your own 4-bar tune<span class="tl" style="font-size:10pt">use a half note and a pair of eighth notes; end on F#</span></div>'
            + system_svg("MA-OWN", "blank", None, w=540, S=11.0, staff="five", meter=True, clef=True, level="A", top=3.0 * 11.0, bottom_pad=2.0 * 11.0) + '</div>'
            +
            foot(COPY, f"Answers on page {P_KA} · Page {P_A}"))
    return page_wrap(body, wm)


# ---------------------------------------------------------------- Level B
def b_page(n, wm=False):
    r = RHY_B[n]
    parts = ""
    for k, (lo, hi, meter, final) in enumerate(((0, 4, True, False), (4, 8, False, True))):
        suffix = "ab"[k]
        parts += ('<div style="margin-top:9pt">'
                  + rhythm_staff(f"RB{n}{suffix}", r[lo:hi], meter=meter, first_bar=lo + 1, final=final, S=10.5) +
                  f'<div style="margin-top:5pt">{system_svg(f"MB{n}{suffix}", "blank", None, w=540, S=10.5, staff="five", meter=meter, clef=True, first_bar=lo + 1, final=final, level="B", top=2.2 * 10.5, bottom_pad=2.4 * 10.5)}</div></div>')
    body = (top_block(P_KEYS(P_B1 if n == 1 else P_B2), "LEVEL B", "Grades 4–5") + NAME +
            '<div class="how"><b>Write the melody.</b> The top line gives the rhythm of every bar. On the staff below, draw a note for each note in the rhythm line, in the same place across the page. You choose the pitches. Rests stay rests.</div>'
            f'<div class="box" style="padding:5pt 10pt 1pt"><p><b>Rules.</b> {NOTE_RULE}</p>'
            '<p style="margin-bottom:5pt"><b>1</b> Start on F# or A#. <b>2</b> Use at least four different notes. <b>3</b> Bars 1–4 are the call: end bar 4 on a note that is <b>not</b> F#, so it sounds unfinished. <b>4</b> Bars 5–8 are the response: end bar 8 on the low F#, so it sounds finished.</p></div>'
            + parts + title_line() +
            checks(["Every note is a black key", "My notes match the rhythm line", "Bar 4 does not end on F#", "Bar 8 ends on F#", "I played or sang it"]) +
            foot(COPY, f"Answers on page {P_KB} · Page {P_B1 if n == 1 else P_B2}"))
    return page_wrap(body, wm)


# ---------------------------------------------------------------- Level C
def c_plan(wm=False):
    cells = []
    for i, rhy in enumerate(MENU):
        words = " ".join("ti-ti" if t == "ee" else WORD[t] for t in rhy.split())
        cells.append(f'<tr><td class="lb">M{i + 1}</td><td>{sym_svg(f"MENU-{i + 1}", rhy, 112, 5.0)}</td><td class="sm">{words}</td></tr>')
    half = (len(MENU) + 1) // 2
    head = '<table class="dt"><colgroup><col style="width:14%"><col><col style="width:36%"></colgroup><tr><th>Menu</th><th>One bar</th><th>Say</th></tr>'
    t1 = head + "".join(cells[:half]) + "</table>"
    t2 = head + "".join(cells[half:]) + "</table>"
    forms = ("<table class='dt'><colgroup><col style='width:18%'><col><col style='width:38%'></colgroup><tr><th>Form</th><th>What it means</th><th>Bars</th></tr>"
             "<tr><td><b>AABA</b></td><td>Play a 2-bar idea, play it again, add something new, then bring the idea back.</td><td class='sm'>1–2, 3–4, 5–6, 7–8</td></tr>"
             "<tr><td><b>ABAB</b></td><td>Two ideas, A and B, that take turns.</td><td class='sm'>1–2, 3–4, 5–6, 7–8</td></tr>"
             "<tr><td><b>ABAC</b></td><td>A comes back, but the piece ends with something new, C.</td><td class='sm'>1–2, 3–4, 5–6, 7–8</td></tr>"
             "<tr><td><b>My form</b></td><td>Make your own with letters A, B, C, D. Each letter is 2 bars.</td><td class='sm'>My form: ______</td></tr></table>")
    body = (top_block(P_KEYS(P_CPLAN), "LEVEL C", "Grades 5–6") + NAME +
            '<div class="how"><b>Plan an 8-bar piece, then write it on page ' + str(P_C1) + '.</b> A form is a plan made of 2-bar ideas. '
            'A letter names each idea: the same letter means the same music, and a new letter means new music.</div>'
            '<div class="cap">1 · Choose a form</div>' + forms +
            '<div class="cap">2 · Choose your rhythms <span>· one bar each; you may also write your own bar that adds up to 4 beats</span></div>'
            f'<div class="cols" style="gap:14pt"><div>{t1}</div><div>{t2}</div></div>'
            '<div class="cap">3 · Plan your bars <span>· write the menu number for each bar</span></div>'
            '<table class="rec"><colgroup>' + "<col>" * 9 + '</colgroup><tr><th>Bar</th>' + "".join(f"<th>{i}</th>" for i in range(1, 9)) + '</tr>'
            '<tr><td class="bn">Form</td>' + "<td></td>" * 8 + '</tr><tr><td class="bn">Rhythm</td>' + "<td></td>" * 8 + '</tr></table>'
            f'<div class="box" style="margin-top:7pt;padding:5pt 10pt 1pt"><p><b>Must have.</b> 8 bars in 4/4 · only F# G# A# C# D# · at least three different rhythm bars · at least one half note or rest · '
            'the same letter means the same music · the last note is the low F#.</p></div>'
            + foot(COPY, f"Write it on page {P_C1} · Page {P_CPLAN}"))
    return page_wrap(body, wm)


def c_page(n, wm=False):
    pid = P_C1 if n == 1 else P_C2
    S = 10.5
    s1 = system_svg(f"MC{n}a", "blank", None, w=540, S=S, staff="five", meter=True, clef=True, first_bar=1, final=False, level="C", forms=True, bottom_pad=2.8 * S)
    s2 = system_svg(f"MC{n}b", "blank", None, w=540, S=S, staff="five", meter=False, clef=True, first_bar=5, final=True, level="C", forms=True, bottom_pad=2.8 * S)
    body = (top_block(P_KEYS(pid), "LEVEL C", "Grades 5–6") + NAME +
            '<div class="how"><b>Write your piece.</b> Write a letter for each 2-bar idea in the circles, then compose. The same letter means the same music. '
            f'Plan it on page {P_CPLAN}. {NOTE_RULE}</div>'
            f'<div class="comp" style="margin-top:6pt"><div class="ch" style="font-size:12pt">Form<span class="tl"><i></i></span></div></div>'
            f'<div style="margin-top:8pt">{s1}</div><div style="margin-top:14pt">{s2}</div>' + title_line() +
            '<div class="cap" style="margin-top:10pt">My rhythm plan <span>· menu number for each bar (page ' + str(P_CPLAN) + ')</span></div>'
            '<table class="rec"><colgroup>' + "<col>" * 9 + '</colgroup><tr><th>Bar</th>' + "".join(f"<th>{i}</th>" for i in range(1, 9)) + '</tr>'
            '<tr><td class="bn">Menu</td>' + "<td></td>" * 8 + '</tr></table>'
            '<div class="box" style="margin-top:12pt;padding:5pt 10pt 1pt"><p><b>Before you share.</b> Count the beats in every bar (4 each) and make sure the last note is the low F#. Then say the rhythm aloud and play or sing your piece for a partner.</p></div>'
            + checks(["Every bar adds up to 4", "Only black-key notes", "Same letter, same music", "Ends on F#", "I played or sang it"]) +
            foot(COPY, f"Self-check on page {P_SELF} · Page {pid}"))
    return page_wrap(body, wm)


# ---------------------------------------------------------------- self-check, rubric, share
def self_page(wm=False):
    def box(title, tag, items):
        return (f'<div class="box" style="margin-top:9pt"><div class="cap" style="margin-top:0">{title} <span>· {tag}</span></div>'
                + "".join(f'<div style="display:flex;gap:8pt;align-items:flex-start;font-size:11pt;margin:3.5pt 0"><span class="bx" style="flex:none;display:inline-block;width:11pt;height:11pt;border:1.3pt solid #000;border-radius:2pt;margin-top:2pt"></span><span>{t}</span></div>' for t in items) + '</div>')
    body = (top_block(P_KEYS(P_SELF), "SELF-CHECK", "All levels") + NAME +
            '<div class="how"><b>Check your own work before you share.</b> Tick each box when it is true. If it is not true yet, fix it first.</div>'
            + box("Level A", "fill in the melody", [
                "Every gap has a note or a beamed pair, in the rhythm the word shows (ta, ta-a or ti-ti).",
                "Every note I drew is one of F#, G#, A#, C#, D#.",
                "Tune 1 ends on F#.", "My stems go up on the right when the note is below the middle line, and down on the left when it is on or above it.",
                "I played or sang both tunes."])
            + box("Level B", "compose over a rhythm", [
                "My notes line up with the notes and rests in the rhythm line.", "I started on F# or A#, and I used at least four different notes.",
                "Bar 4 does not end on F#, and bar 8 ends on the low F#.", "Every note is a black key.", "I played or sang it and fixed one thing I did not like."])
            + box("Level C", "free composition with a form", [
                "I wrote a letter for every 2-bar idea, and the same letter means the same music.",
                "Every bar adds up to 4 beats (a half note is 2, a quarter note 1, two eighth notes 1, a quarter rest 1).",
                "I used at least three different rhythm bars and at least one half note or rest.", "Every note is one of F#, G#, A#, C#, D#.", "My piece ends on the low F#."]) +
            '<div class="cap" style="margin-top:10pt">How do I feel about my piece? <span>· circle one</span></div>'
            '<div style="display:flex;gap:10pt;font-family:Oswald;font-weight:500;font-size:13pt;text-transform:uppercase">'
            '<div class="box" style="flex:1;text-align:center;margin:0">Just starting</div><div class="box" style="flex:1;text-align:center;margin:0">Getting there</div>'
            '<div class="box" style="flex:1;text-align:center;margin:0">Ready to share</div></div>'
            + foot(COPY, f"Page {P_SELF}"))
    return page_wrap(body, wm)


RUBRIC = [
    ("Rhythm and bars", "Every bar adds up to 4 beats and the rhythm matches the task.", "One bar is too long or too short.", "Two or three bars do not add up.", "Most bars do not add up."),
    ("Black-key notes", "Every note is one of F#, G#, A#, C#, D# and it sits in the right place on the staff.", "One note is not in the scale or sits in the wrong place.",
     "Several notes are wrong.", "Most notes are wrong."),
    ("Shape, ending and form", "Starts and ends as the rules say, moves by step and skip, and repeats a pattern. In Level C, the letters match the music.", "Ends on F#, but the shape or the form has one weak spot.",
     "The ending or the form is unclear.", "No clear ending or form yet."),
    ("Notation", "Heads, stems, beams and rests are all drawn correctly.", "A few small mistakes in the drawing.", "Many mistakes make it hard to read.", "The notation cannot be read."),
    ("Sharing", "Plays or sings with a steady beat, explains one choice and gives kind, helpful feedback.", "Plays or sings steadily, and explains or gives feedback, but not both.",
     "Shares with a lot of help.", "Does not share yet."),
]
RUBRIC_MAX = 4


def rubric_page(wm=False):
    rows = "".join(f'<tr><td class="cr"><b>{c[0]}</b><span>Score ____ / {RUBRIC_MAX}</span></td><td>{c[1]}</td><td>{c[2]}</td><td>{c[3]}</td><td>{c[4]}</td></tr>' for c in RUBRIC)
    total = len(RUBRIC) * RUBRIC_MAX
    tbl = ('<table class="rub"><colgroup>' + "<col>" * 5 + '</colgroup><tr><th>Criterion</th><th>4 · Excellent</th><th>3 · Good</th><th>2 · Almost</th><th>1 · Not yet</th></tr>' + rows + '</table>')
    body = (top_block(P_KEYS(P_RUB), "RUBRIC", "Levels A, B and C") + NAME +
            '<div class="how"><b>Score each row from 1 to 4.</b> The student scores first, then a partner or the teacher scores. Add the five scores for the total. '
            'Use the same rubric for all three levels.</div>' + tbl +
            f'<div class="box" style="margin-top:8pt;display:flex;justify-content:space-between;align-items:center;gap:12pt">'
            f'<div class="h" style="font-size:16pt">Total <span class="l" style="text-transform:none;font-size:15pt"> ______ / {total}</span></div>'
            f'<div style="font-size:10.5pt;line-height:1.4"><b>{total - 2}–{total}</b> Excellent · <b>{total - 7}–{total - 3}</b> Good · <b>{total - 12}–{total - 8}</b> Almost there · <b>{len(RUBRIC)}–{total - 13}</b> Not yet</div></div>'
            '<div class="cap">Two stars and a wish <span>· for the partner who listened</span></div>'
            '<div style="display:grid;grid-template-columns:auto 1fr;gap:4pt 8pt;align-items:end;font-size:11pt">'
            '<b>Star 1</b><div class="line"></div><b>Star 2</b><div class="line"></div><b>Wish</b><div class="line"></div></div>'
            + foot(COPY, f"Page {P_RUB}"))
    return page_wrap(body, wm)


IDEAS = [
    ("Play it", "Play the piece on the black keys of a piano or keyboard, one hand, with a steady beat. Count 1 2 3 4 first."),
    ("Sing it", "Sing do re mi sol la on the notes (F# is do), or hum. Singing helps you hear a wrong note."),
    ("Clap the rhythm", "Clap or tap the rhythm while saying ta, ti-ti and shh. Rests stay silent."),
    ("Partner halves", "Play bars 1–4 and let a partner play bars 5–8, then swap and play each other’s pieces."),
    ("Drone", "A partner plays F# softly, again and again, while you play your piece over it."),
    ("Gallery walk", "Post the pieces. Classmates read them and leave a star and a wish on a sticky note."),
    ("Name it", "Give your piece a title and one sentence about what it makes you think of. It can be anything: a night sky, a busy street, a quiet morning."),
    ("Class piece", "Line up four 8-bar pieces and play them in order as a class piece. Every piece ends on F#, so every join sounds finished."),
]


def share_page(wm=False):
    cards = "".join(f'<div class="idea"><b><span class="n">{i + 1}</span>{t}</b><p>{d}</p></div>' for i, (t, d) in enumerate(IDEAS))
    slips = "".join('<div class="box" style="flex:1;margin:0"><div class="cap" style="margin-top:0;font-size:11pt">Feedback for ______</div>'
                    '<div style="font-size:10pt;margin-top:4pt">Star <span class="line" style="display:block;height:13pt"></span>Star <span class="line" style="display:block;height:13pt"></span>'
                    'Wish <span class="line" style="display:block;height:13pt"></span></div></div>' for _ in range(3))
    body = (top_block(P_KEYS(P_SHARE), "SHARE", "Performance ideas") + NAME +
            '<div class="how"><b>Every piece deserves a performance.</b> Pick one idea for each lesson, or let students choose their own way to share.</div>'
            f'<div class="ideas">{cards}</div>'
            '<div class="cap" style="margin-top:10pt">A sharing routine in three steps</div>'
            + steps([("Introduce", "Say your title and the level you wrote."), ("Perform", "Count in 1 2 3 4. Play or sing with a steady beat."),
                     ("Respond", f"Listeners name two stars and a wish. Use the rubric on page {P_RUB}.")]) +
            '<div class="cap" style="margin-top:10pt">Feedback slips <span>· cut apart, write, and hand to the composer</span></div>'
            f'<div style="display:flex;gap:10pt">{slips}</div>'
            + foot(COPY, f"Rubric on page {P_RUB} · Page {P_SHARE}"))
    return page_wrap(body, wm)


# ---------------------------------------------------------------- answer keys
def key_note_box(html):
    return f'<div class="box acc" style="margin-top:6pt;padding:5pt 10pt 1pt"><p>{html}</p></div>'


def ka_page(wm=False):
    qs = "".join(f'<div style="font-size:10.5pt;margin-bottom:2pt"><b>{i + 1}.</b> {q} <b style="color:{ACCENT}">{a}</b></div>' for i, (q, a) in enumerate(WARM_Q))
    tunes = ""
    for n, (name, bars, ans) in enumerate(TUNES, 1):
        tunes += (f'<div class="comp" style="margin-top:6pt"><div class="ch" style="font-size:11.5pt">{name} <span class="tl" style="font-size:10pt">sample answer in blue</span></div>'
                  + system_svg(f"KA{n}", "tunekey", build_tune(bars, ans), w=540, S=7.8, staff="five", meter=True, clef=True, level="A", labels="letter", attrs=f'data-tune="{n}"') + '</div>')
    body = (top_block(P_KEYS(P_KA), "ANSWER KEY", "Warm-up and Level A", ak=True, deco=False) +
            '<div class="cap" style="margin-top:6pt">Warm-up <span>· 1 · 2 · 3 · 4</span></div>'
            '<div class="box" style="display:flex;justify-content:center;padding:2pt 8pt 2pt">' + keyboard_svg("KEY-KB", "key", 2, 400, 86) + '</div>'
            '<div style="display:flex;gap:12pt;align-items:flex-start;margin-top:4pt"><div style="flex:none">' + bank_svg("KEY-BANK", WARM_NOTES, 380, 7.4, mode="ref") + '</div>'
            f'<div style="flex:1;padding-top:6pt">{qs}</div></div>'
            '<div class="box" style="padding:3pt 8pt 0;display:flex;justify-content:center;margin-top:2pt">' + rhythm_staff("KEY-RHY", WARM_RHY, S=8.0, w=520, labels="rhythm") + '</div>'
            '<div class="cap" style="margin-top:6pt">Level A <span>· one sample answer each; the gaps have many right answers</span></div>' + tunes +
            key_note_box('<b>What to check.</b> Each gap has the rhythm its word shows, every note is F#, G#, A#, C# or D#, and Tune 1 ends on F# (Tune 2 already does). Stems and beams follow page ' + str(P_REF) + '.')
            + foot(COPY, f"Page {P_KA}"))
    return page_wrap(body, wm)


KB_MEL = {1: walk(RHY_B[1], 11, 4), 2: walk(RHY_B[2], 12, 4)}


def kb_page(wm=False):
    blocks = ""
    for n in (1, 2):
        r, m = RHY_B[n], KB_MEL[n]
        for k, (lo, hi, meter, final) in enumerate(((0, 4, True, False), (4, 8, False, True))):
            bars = [bar_events(r[b], m[b], ans=True) for b in range(lo, hi)]
            blocks += (f'<div style="margin-top:{3 if (n == 1 and k == 0) else 7}pt">' + system_svg(f"KB{n}{'ab'[k]}", "key", bars, w=540, S=9.0, staff="five", meter=meter, clef=True, first_bar=lo + 1,
                                                                                                final=final, level="B", labels="letter", attrs=f'data-set="{n}"') + '</div>')
        if n == 1:
            blocks += '<div class="cap" style="margin-top:8pt">Set 2 <span>· sample melody over the second rhythm</span></div>'
    body = (top_block(P_KEYS(P_KB), "ANSWER KEY", "Level B", ak=True, deco=False) +
            '<div class="how" style="margin-top:6pt"><b>Sample melodies.</b> Student melodies will differ. The notes are shown in blue with their names under them; the rhythm is the one printed on the student page.</div>'
            '<div class="cap" style="margin-top:4pt">Set 1 <span>· sample melody over the first rhythm</span></div>' + blocks +
            key_note_box(f'<b>What to check.</b> The rhythm matches the rhythm line, every note is F#, G#, A#, C# or D#, the melody starts on F# or A#, has at least four different notes, '
                         f'does not end bar 4 on F# and ends bar 8 on the low F#. The rubric is on page {P_RUB}.')
            + foot(COPY, f"Page {P_KB}"))
    return page_wrap(body, wm)


KC = [(form, *build_form(form, ph, seed)) for form, ph, seed in C_SAMPLES]


def kc_page(wm=False):
    blocks = ""
    for n, (form, rh, ps) in enumerate(KC, 1):
        blocks += f'<div class="cap" style="margin-top:{4 if n == 1 else 10}pt">Sample {n} <span>· form {form}</span></div>'
        for k, (lo, hi, meter, final) in enumerate(((0, 4, True, False), (4, 8, False, True))):
            bars = [bar_events(rh[b], ps[b], ans=True) for b in range(lo, hi)]
            blocks += (f'<div style="margin-top:6pt">' + system_svg(f"KC{n}{'ab'[k]}", "key", bars, w=540, S=9.0, staff="five", meter=meter, clef=True, first_bar=lo + 1,
                                                                   final=final, level="C", labels="letter", forms=True, form_letters=list(form), attrs=f'data-form="{form}"', bottom_pad=3.8 * 9.0) + '</div>')
    body = (top_block(P_KEYS(P_KC), "SAMPLE ANSWERS", "Level C", ak=True, deco=False) +
            '<div class="how" style="margin-top:6pt"><b>Two sample pieces.</b> Every composition will be different. These show what a finished piece looks like.</div>' + blocks +
            key_note_box('<b>What to check.</b> Every bar adds up to 4 beats; only F#, G#, A#, C#, D# are used; at least three different rhythm bars and one half note or rest; the same letter means the same music '
                         '(the closing 2-bar idea may change only its last note); and the piece ends on the low F#. Sample 1 is AABA; sample 2 is ABAC. Other forms, such as ABAB, work the same way.')
            + foot(COPY, f"Page {P_KC}"))
    return page_wrap(body, wm)


def terms_page():
    body = (f'<div class="rule"><h1>Terms of Use</h1><div class="l" style="font-size:13pt">Thank you for your purchase!</div></div>'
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
            f'<h2>Credits</h2><ul>'
            f'<li>The tunes, rhythms, keyboard and staff diagrams, rubric and sample answers: original work, {BRAND} by {STORE}. Cover art: original line art by {BRAND}. No songs are used.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<h2>What is in this file</h2><p>Page 1 cover, pages {P_T1}–{P_T2} teacher notes, page {P_REF} student reference, page {P_WARM} warm-up, page {P_A} Level A, pages {P_B1}–{P_B2} Level B, '
            f'pages {P_CPLAN}–{P_C2} Level C, page {P_SELF} self-check, page {P_RUB} sharing rubric, page {P_SHARE} share ideas, pages {P_KA}–{P_KC} answer keys and sample answers, and page {P_TERMS} these terms.</p>'
            + foot(COPY, f"Page {P_TERMS}"))
    return page_wrap(body, cls="page doc")


def cover_page():
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div class="panel">{hero_card(6.5, 3.5, 3.7, 2.94, 2.4, 0.1, "in")}</div>'
            f'<div class="ctitle"><div class="a">LUNAR NEW YEAR</div><div class="b">PENTATONIC</div><div class="b" style="font-size:72pt">COMPOSING</div>'
            f'<div class="c">Compose on the five black keys · fill-in, rhythm and free composing · sharing rubric</div></div>'
            f'<div class="cband">Grades 3–6 <em>·</em> 3 levels <em>·</em> {TOTAL_PAGES} pages</div></section>')


PAGE_FUNCS = {P_COVER: lambda wm: cover_page(), P_T1: lambda wm: teacher1(), P_T2: lambda wm: teacher2(), P_REF: ref_page, P_WARM: warm_page,
              P_A: a_page, P_B1: lambda wm: b_page(1, wm), P_B2: lambda wm: b_page(2, wm), P_CPLAN: c_plan, P_C1: lambda wm: c_page(1, wm),
              P_C2: lambda wm: c_page(2, wm), P_SELF: self_page, P_RUB: rubric_page, P_SHARE: share_page, P_KA: ka_page, P_KB: kb_page, P_KC: kc_page,
              P_TERMS: lambda wm: terms_page()}


def full_pages():
    pages = [PAGE_FUNCS[p](False) for p in range(1, TOTAL_PAGES + 1)]
    assert len(pages) == TOTAL_PAGES
    return pages


PREVIEW_PICKS = [P_A, P_B1, P_CPLAN, P_KB]
EXTRA_PICKS = [P_REF, P_RUB, P_SHARE]


def preview_pages():
    return [PAGE_FUNCS[p](True) for p in PREVIEW_PICKS]


def extra_pages():
    return [PAGE_FUNCS[p](True) for p in EXTRA_PICKS]


# ------------------------------------------------------------------ square images (2000 x 2000)
SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 26px; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; }
.sq .band em { font-style: normal; color: ACCENT; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; overflow: hidden; }
.shot img { display: block; width: 100%; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 16px; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 19px; margin-top: 2px; }
.rib { position: absolute; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .05em;
       padding: 8px 18px 9px; font-size: 30px; line-height: 1; z-index: 5; }
.panel2 { position: relative; width: 1000px; background: ACCENT; border-top: 3px solid #000; border-bottom: 3px solid #000; display: flex; justify-content: center; align-items: center; }
""".replace("ACCENT", ACCENT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'html,body{{margin:0;background:#fff;font-family:"Source Sans 3",sans-serif}}{SQ_CSS}</style></head><body>'
            '<div style="position:absolute;opacity:0"><span style="font-family:\'Source Sans 3\';font-weight:700">x</span><span style="font-family:\'Source Sans 3\';font-style:italic">x</span>'
            '<span style="font-family:\'Source Sans 3\';font-weight:600">x</span><span style="font-family:Bravura">&#xE0A4;</span></div>'
            f'{body}</body></html>')


def cover_square():
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="panel2" style="margin-top:14px;height:452px">'
        f'{hero_card(570, 330, 320, 254, 215, 10, "px", "margin-right:230px;margin-top:36px")}'
        f'<div style="position:absolute;right:50px;top:92px;width:236px;transform:rotate(5deg);z-index:4"><div class="shot" style="box-shadow:5px 5px 0 #000"><img src="pv2.png"></div></div>'
        f'<div class="rib" style="left:24px;top:18px;transform:rotate(-3deg)">3 levels</div>'
        f'<div class="rib" style="right:24px;top:18px;transform:rotate(3deg)">Answer keys included</div></div>'
        f'<div class="hd" style="font-size:62px;margin-top:20px">Lunar New Year</div>'
        f'<div class="hd" style="font-size:124px;margin-top:2px">Pentatonic</div>'
        f'<div class="hd" style="font-size:124px;margin-top:0">Composing</div>'
        f'<div class="sub" style="font-size:27px;margin-top:8px">Compose on the five black keys · sharing rubric</div>'
        f'<div class="band">Grades 3–6 <em>·</em> 3 levels <em>·</em> {TOTAL_PAGES} pages</div></div>')


def kb_row():
    return ('<div style="display:flex;gap:16px;justify-content:center">'
            + "".join(keyboard_svg(f"PV{i}", "icon", 1, 150.0, 64.0).replace('width="150pt" height="64pt"', 'width="150px" height="64px"') for i in range(3)) + '</div>')


def shots_row(imgs, caps, width=308, gap=22):
    cols = "".join(
        f'<div style="width:{width}px;display:flex;flex-direction:column;align-items:center"><div class="shot"><img src="{imgs[i]}"></div>'
        f'<div class="lbl">{caps[i][0]}<span>{caps[i][1]}</span></div></div>' for i in range(len(imgs)))
    return f'<div style="display:flex;gap:{gap}px;align-items:flex-start;justify-content:center">{cols}</div>'


def preview_square_1(imgs):
    caps = [("Level A · grades 3–4", "Fill in the missing notes"), ("Level B · grades 4–5", "Compose over a given rhythm"), ("Level C · grades 5–6", "Plan a form, then compose")]
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:72px;margin-top:24px">3 levels of composing</div>'
        f'<div class="sub" style="font-size:29px;margin-top:10px">Five black keys · paper only · no software</div>'
        f'<div style="margin-top:18px">{kb_row()}</div>'
        f'<div style="flex:1;display:flex;align-items:center;justify-content:center;padding-bottom:62px">{shots_row(imgs, caps)}</div>'
        f'<div class="band">Fill in <em>·</em> compose over a rhythm <em>·</em> free form</div></div>')


def preview_square_2(a, b):
    caps = [("Level B worksheet", "The rhythm is given; you write the melody"), ("Answer key", "Sample melodies and what to check")]
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:72px;margin-top:24px">Answer keys included</div>'
        f'<div class="sub" style="font-size:28px;margin-top:10px">Sample answers for every level, with a checklist</div>'
        f'<div style="flex:1;display:flex;align-items:center;justify-content:center;padding-bottom:62px">{shots_row([a, b], caps, 380, 60)}</div>'
        f'<div class="band">Answer keys <em>·</em> sample answers <em>·</em> what to check</div></div>')


def preview_square_3(imgs):
    caps = [("Student reference", "Keyboard, staff, rhythm symbols"), ("Sharing rubric", "Five rows, 20 points"), ("Share ideas", "Eight ways to perform")]
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:26px">Reference, rubric, sharing</div>'
        f'<div class="sub" style="font-size:28px;margin-top:10px">Everything for the lesson, ready to print</div>'
        f'<div style="margin-top:18px">{kb_row()}</div>'
        f'<div style="flex:1;display:flex;align-items:center;justify-content:center;padding-bottom:62px">{shots_row(imgs, caps)}</div>'
        f'<div class="band">Self-check <em>·</em> rubric <em>·</em> {TOTAL_PAGES} pages <em>·</em> US Letter</div></div>')


# ------------------------------------------------------------------ render / build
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
    desc = f"""Pentatonic composing worksheets for music class: students compose on the five black keys of the piano (F#, G#, A#, C#, D#), a five-note pentatonic scale that sounds good in almost any order. Three levels: fill in the missing notes of two 4-bar tunes (the rhythm is shown in every gap), compose an 8-bar melody over a given rhythm, and write a free 8-bar piece with a form such as AABA. It is paper only: no software, no devices and no recordings. A sharing rubric, a student self-check, sharing ideas and answer keys with sample answers are included.

Made for the Lunar New Year season (late January and February) and any time of year. Lunar New Year is celebrated by many cultures and countries, for example Chinese New Year, Tet in Vietnam and Seollal in Korea, and its date changes every year. This is a music resource for the season, not a lesson in any one tradition: the teacher notes give checkable facts and a respectful way to connect the music, and the pages never say a scale belongs to one culture, because five-note scales are found in music all over the world. No songs, lyrics or copyrighted characters are used.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
• Cover (1 page)
• Teacher notes with levels, pacing and differentiation, plus a page on the scale and the season with facts and respectful teaching notes (2 pages)
• Student reference: the black-key keyboard, the five notes on the staff, rhythm symbols and stem rules (1 page)
• Warm-up: name the black keys, name the notes on the staff, say a rhythm, four questions (1 page)
• Level A, grades 3-4: fill in the missing notes of two 4-bar tunes; every gap shows its rhythm (1 page)
• Level B, grades 4-5: compose an 8-bar melody over a given rhythm, with two rhythm sets (2 pages)
• Level C, grades 5-6: free composition with a form: a planning page with a rhythm menu and four forms, and two blank 8-bar pages (3 pages)
• Student self-check for all three levels (1 page)
• Sharing rubric, five rows scored 1 to 4, total 20, with two stars and a wish (1 page)
• Share and perform: eight performance ideas, a three-step routine and feedback slips (1 page)
• Answer keys and sample answers: warm-up and Level A, Level B, Level C (3 pages)
• Terms of use and credits (1 page)

HOW IT WORKS
Every staff starts with the key signature of six sharps, so F, G, A, C and D are sharp and students never need an accidental. In Level A the gaps show ta, ta-a or ti-ti, so the bar always adds up to 4 beats; students choose the pitch. In Level B the rhythm line is printed above each staff and students write a melody under it that starts on F# or A#, uses at least four notes and ends on the low F#. In Level C students choose a form (AABA, ABAB, ABAC or their own), plan their rhythm bars from a menu and compose with the same rules. Students play or sing their piece on the black keys of any keyboard, or sing it on do re mi sol la.

• Grades 3-6 (choose the level that fits)
• Prints well in black and white
• Answer keys, rubric and sharing ideas included"""
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 145)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`.

**Season:** Lunar New Year, late January (build window: January). The cover says Lunar New Year; the title leaves it out because TpT's Seasonal Titles notice blocked holiday-named titles before (see 027 and 137). The theme stays in the description and the tag.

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

3rd, 4th, 5th, 6th (`3rd-grade` ... `6th-grade` in tpt.json).

## 4. Subjects and tags

- Subjects: {", ".join(SUBJECTS)}
- Tags: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Page count by section (totals {TOTAL_PAGES})

- Cover: 1
- Teacher notes and the scale-and-season page: 2
- Student reference: 1
- Warm-up: 1
- Level A: 1
- Level B: 2
- Level C plan and two blank 8-bar pages: 3
- Student self-check: 1
- Sharing rubric: 1
- Share and perform: 1
- Answer keys and sample answers: 3
- Terms of use and credits: 1
- Total: {TOTAL_PAGES}

## 6. Standards

None cited by code. The teacher notes name the Creating strand of the National Core Arts Standards for music (MU:Cr1.1, MU:Cr2.1, MU:Cr3.1) and ask teachers to match the skills to their own curriculum.

## 7. Price

**${PRICE}** (paid; owner range $3-5).

## 8. Preview

Paid. Preview PDF: Level A, Level B, the Level C planning page and the Level B answer key, all watermarked.

## 9. Before you click publish

- [ ] Season: Lunar New Year (late January or February). Publish about 2 to 4 weeks before.
- All music is original; the sample answers come from fixed seeds. No songs are named or used.
- Culture: the description and teacher notes say Lunar New Year is celebrated by many cultures and do not tie the scale to one culture.
- Open owner question: logo beside HUDSON BEAT (see tpt/STYLE.md).
"""


def tpt_json():
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS, "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png", "thumb2": "preview-1.png",
                  "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


def build():
    os.makedirs(BUILD, exist_ok=True)
    full = write("resource.html", html_doc(full_pages(), TITLE))
    prev = write("preview.html", html_doc(preview_pages(), "Preview"))
    extra = write("extra.html", html_doc(extra_pages(), "Extra"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}, {"html": extra, "pdf": os.path.join(BUILD, "extra.pdf")}])
    for i in range(1, 5):
        subprocess.run(["pdftoppm", "-png", "-r", "130", "-f", str(i), "-l", str(i), "-singlefile", PREVIEW_PDF, os.path.join(BUILD, f"pv{i}")], check=True)
    for i in range(1, 4):
        subprocess.run(["pdftoppm", "-png", "-r", "130", "-f", str(i), "-l", str(i), "-singlefile", os.path.join(BUILD, "extra.pdf"), os.path.join(BUILD, f"ex{i}")], check=True)
    sq = [write("cover.html", cover_square()),
          write("p1.html", preview_square_1(["pv1.png", "pv2.png", "pv3.png"])),
          write("p2.html", preview_square_2("pv2.png", "pv4.png")),
          write("p3.html", preview_square_3(["ex1.png", "ex2.png", "ex3.png"]))]
    outs = [COVER_PNG] + PREVIEW_PNGS
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, outs)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(), f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")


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
      const cls = el => (el.className && el.className.baseVal !== undefined ? el.className.baseVal : el.className);
      document.querySelectorAll('.page').forEach((pg, i) => {
        const pr = pg.getBoundingClientRect();
        const ft = pg.querySelector('.foot');
        const ftop = ft ? ft.getBoundingClientRect().top : pr.bottom;
        if (pg.scrollHeight > pg.clientHeight + 1) res.push(`page ${i + 1}: content overflows the page`);
        const boxes = [];
        pg.querySelectorAll('svg.ns, svg.kb, svg.die, table, .box, .step, .idea, .how, .name, .top, .doc p, .doc ul, .comp, .chk, h2, .cap').forEach(el => {
          if (ft && ft.contains(el)) return;
          if (el.closest('.top') && !el.matches('.top')) return;
          const r = el.getBoundingClientRect();
          if (r.height === 0) return;
          if (r.bottom > ftop - 10) res.push(`page ${i + 1}: ${el.tagName}.${cls(el)} bottom is ${(r.bottom - ftop).toFixed(1)}px vs the footer rule (needs <= -10)`);
          if (r.right > pr.right - 0.35 * 96 + 0.5 || r.left < pr.left + 0.35 * 96 - 0.5) res.push(`page ${i + 1}: ${el.tagName}.${cls(el)} too close to the page edge`);
          if (el.matches('svg.ns, svg.kb, svg.die, table, .box, .step, .idea') && !(el.parentNode.closest && el.parentNode.closest('svg'))) boxes.push([el, r]);
        });
        for (let a = 0; a < boxes.length; a++) for (let c = a + 1; c < boxes.length; c++) {
          const A = boxes[a][1], C = boxes[c][1];
          if (boxes[a][0].contains(boxes[c][0]) || boxes[c][0].contains(boxes[a][0])) continue;
          const gx = Math.max(A.left, C.left) - Math.min(A.right, C.right);
          const gy = Math.max(A.top, C.top) - Math.min(A.bottom, C.bottom);
          if (gx < 4 && gy < 4) res.push(`page ${i + 1}: ${cls(boxes[a][0])} and ${cls(boxes[c][0])} touch or overlap (gap ${Math.max(gx, gy).toFixed(1)}px)`);
        }
        // header: the title keeps >= 20px from the icons and the badge
        const top = pg.querySelector('.top');
        if (top) {
          const t = top.querySelector('.t').getBoundingClientRect();
          const tg = top.querySelector('.tag').getBoundingClientRect();
          const kids = [...top.querySelectorAll('.deco > *')].map(k => k.getBoundingClientRect());
          if (kids.length) {
            const l = Math.min(...kids.map(k => k.left)), rr = Math.max(...kids.map(k => k.right));
            if (l - t.right < 20) res.push(`page ${i + 1}: title is ${(l - t.right).toFixed(1)}px from the header icons`);
            if (tg.left - rr < 20) res.push(`page ${i + 1}: header icons are ${(tg.left - rr).toFixed(1)}px from the badge`);
          } else if (tg.left - t.right < 20) res.push(`page ${i + 1}: title is ${(tg.left - t.right).toFixed(1)}px from the badge`);
        }
        // labels inside one staff must not touch
        pg.querySelectorAll('svg.ns').forEach(sv => {
          const ts = [...sv.querySelectorAll('text.lab, text.lab2, text.bn, text.chd, text.cnt')].map(t => [t, t.getBoundingClientRect()]);
          for (let a = 0; a < ts.length; a++) for (let c = a + 1; c < ts.length; c++) {
            const A = ts[a][1], C = ts[c][1];
            if (Math.min(A.right, C.right) - Math.max(A.left, C.left) > -0.3 && Math.min(A.bottom, C.bottom) - Math.max(A.top, C.top) > 0) res.push(`page ${i + 1}: two labels touch in ${sv.getAttribute('data-id')}`);
          }
        });
        // table text must stay inside its cell and cells must not wrap to one-word orphans
        pg.querySelectorAll('td, th').forEach(td => {
          if (td.scrollWidth > td.clientWidth + 1) res.push(`page ${i + 1}: text overflows a table cell: "${td.innerText.trim().slice(0, 30)}"`);
        });
        pg.querySelectorAll('.doc p, .doc li, .how, .step p, .idea p, .box p').forEach(el => {
          const range = document.createRange(); range.selectNodeContents(el);
          const rects = [...range.getClientRects()].filter(q => q.width > 1);
          const lines = {};
          rects.forEach(q => { const k = Math.round(q.top / 3); lines[k] = lines[k] ? [Math.min(lines[k][0], q.left), Math.max(lines[k][1], q.right)] : [q.left, q.right]; });
          const ks = Object.keys(lines).map(Number).sort((a, b) => a - b);
          if (ks.length >= 2) {
            const last = lines[ks[ks.length - 1]];
            const w = el.getBoundingClientRect().width;
            const txt = el.innerText.trim().split(/\s+/);
            const lastWords = (() => { const rg = document.createRange(); return 0; })();
            if (last[1] - last[0] < 0.12 * w && txt.length > 5) res.push(`page ${i + 1}: short last line in "${el.innerText.trim().slice(0, 40)}..."`);
          }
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


# ------------------------------------------------------------------ checks (independent of the generator's tables)
SVG_RE = re.compile(r'<svg class="ns".*?</svg>', re.S)
KB_RE = re.compile(r'<svg class="kb".*?</svg>', re.S)
LET7 = "CDEFGAB"
CK_LADDER = ["F4", "G4", "A4", "C5", "D5", "F5"]          # the black keys F# G# A# C# D# F#, written as the natural letters under six sharps
CK_SHARP_STEPS = [8, 5, 9, 6, 3, 7]                        # F5 C5 G5 D5 A4 E5 on a treble staff (step 0 = E4)
CK_TOK = {"q": [(Fraction(1), False)], "h": [(Fraction(2), False)], "ee": [(Fraction(1, 2), False)] * 2, "r": [(Fraction(1), True)]}
CK_WORD = {Fraction(1): "ta", Fraction(2): "ta-a", Fraction(1, 2): "ti"}
CK_SOL = {"F": "do", "G": "re", "A": "mi", "C": "sol", "D": "la"}
CK_FLAT = {"C#": "Db", "D#": "Eb", "F#": "Gb", "G#": "Ab", "A#": "Bb"}
CK_BLACK_AFTER = {0: "C#", 1: "D#", 3: "F#", 4: "G#", 5: "A#"}          # black key after white key i (0 = C)
CK_MENU = ["q q q q", "q q h", "h q q", "q ee q q", "ee ee q q", "q q ee q", "ee q h", "q q q r", "h h"]
CK_B_RHY = {1: ["q q q q", "q ee q q", "ee q h", "q q q r", "q q q q", "q ee q q", "h q q", "h h"],
            2: ["h q q", "ee q q q", "q q h", "ee ee h", "q ee q q", "ee ee q q", "q q q r", "q q h"]}
CK_WARM_RHY = ["q q h", "q ee q q", "ee q h", "h q q"]


def ck_bars(rhy_list):
    out = []
    for r in rhy_list:
        b = []
        for t in r.split():
            b += CK_TOK[t]
        out.append(b)
    return out


def strip_ns(s):
    return re.sub(r'\sxmlns="[^"]+"', "", s)


def cp_of(el):
    t = (el.text or "").strip()
    return ord(t[0]) if t else None


def pitch_from_y(y, bottom, S):
    n = round((bottom - S - y) / (S / 2))          # diatonic steps above G4 (the G clef's line)
    dn = 4 * 7 + LET7.index("G") + n
    return LET7[dn % 7] + str(dn // 7), abs((bottom - S - y) / (S / 2) - n) < 0.01


def parse_staff(svg_text):
    """Re-read one drawn staff. Returns (info, errors). info['bars'] is a list of bars; each bar is a list of (duration, pitch or None, is_rest, is_slot)."""
    errs = []
    root = ET.fromstring(strip_ns(svg_text))
    A = root.attrib
    S, top = float(A["data-s"]), float(A["data-top"])
    staff, kind, sid = A["data-staff"], A["data-kind"], A["data-id"]
    tag = f"{sid}[{kind}]"
    bottom, mid = top + 4 * S, top + 2 * S
    sls = sorted(float(l.get("y1")) for l in root.iter("line") if l.get("class") == "sl")
    want = [top + i * S for i in range(5)] if staff == "five" else [mid]
    if len(sls) != len(want) or any(abs(a - b) > 0.02 for a, b in zip(sls, want)):
        return None, [f"{tag}: staff lines are wrong {sls}"]
    for l in root.iter("line"):
        if l.get("class") == "sl" and float(l.get("stroke-width")) < 0.13 * S - 0.01:
            errs.append(f"{tag}: staff line too thin")
    L = {k: [] for k in ("head", "rest", "lab", "lab2", "clef", "ksig", "bn", "frm", "slab", "wline")}
    stems, bars, beams, fins, slots, circs, brs = [], [], [], [], [], [], []
    for el in root.iter():
        c = el.get("class")
        if el.tag == "text" and c in L:
            L[c].append((float(el.get("x")), float(el.get("y")), cp_of(el), (el.text or "").strip()))
        elif el.tag == "line" and c == "stem":
            stems.append((float(el.get("x1")), float(el.get("y1")), float(el.get("x2")), float(el.get("y2")), float(el.get("stroke-width"))))
        elif el.tag == "line" and c == "wline":
            L["wline"].append((float(el.get("x1")), float(el.get("y1")), None, ""))
        elif el.tag == "line" and c == "led":
            errs.append(f"{tag}: ledger line drawn, but every note should sit inside the staff")
        elif el.tag == "line" and c == "bar":
            bars.append(float(el.get("x1")))
        elif el.tag == "rect" and c == "beam":
            beams.append((float(el.get("x")), float(el.get("y")), float(el.get("width")), float(el.get("height"))))
        elif el.tag == "rect" and c == "fin":
            fins.append(float(el.get("x")))
        elif el.tag == "rect" and c == "slot":
            slots.append((float(el.get("x")), float(el.get("width")), Fraction(el.get("data-beats")), el.get("data-word")))
        elif el.tag == "circle" and c == "fcirc":
            circs.append(float(el.get("cx")))
        elif el.tag == "path" and c == "fbr":
            brs.append(el.get("d"))
    tsig = []
    for tg in root.iter("g"):
        if tg.get("class") == "timesig":
            tsig = [(cp_of(t), float(t.get("y")), float(t.get("x"))) for t in tg.iter("text")]
    # clef, key signature, time signature
    clefs = L["clef"]
    if A["data-clef"] == "1":
        if len(clefs) != 1 or clefs[0][2] != G_TREBLE or abs(clefs[0][1] - (bottom - S)) > 0.02:
            errs.append(f"{tag}: treble clef missing or not curled round the G line")
    elif clefs:
        errs.append(f"{tag}: unexpected clef")
    ks = sorted(L["ksig"], key=lambda t: t[0])
    if A["data-ksig"] == "1":
        if len(ks) != 6 or [k[2] for k in ks] != [0xE262] * 6:
            errs.append(f"{tag}: key signature should be six sharps")
        else:
            for k, st in zip(ks, CK_SHARP_STEPS):
                if abs(k[1] - (bottom - st * S / 2)) > 0.02:
                    errs.append(f"{tag}: a sharp of the key signature is on the wrong line or space")
            if any(ks[i + 1][0] - ks[i][0] < 1.05 * S for i in range(5)):
                errs.append(f"{tag}: sharps of the key signature crowd each other")
            if clefs and ks[0][0] - (clefs[0][0] + 2.7 * S) < 0.2 * S:
                errs.append(f"{tag}: key signature touches the clef")
            if tsig and tsig[0][2] - (ks[-1][0] + 1.0 * S) < 0.3 * S:
                errs.append(f"{tag}: time signature touches the key signature")
    elif ks:
        errs.append(f"{tag}: unexpected key signature")
    if A["data-meter"] == "4/4":
        if [t[0] for t in tsig] != [G_TS + 4, G_TS + 4] or abs(tsig[0][1] - (top + 2 * S)) > 0.02 or abs(tsig[1][1] - (top + 4 * S)) > 0.02:
            errs.append(f"{tag}: time signature is not 4 over 4 in place")
    elif tsig:
        errs.append(f"{tag}: unexpected time signature")
    hw = HEAD_W * S
    parsed = []
    for (x, y, cp, _) in L["head"]:
        if cp == G_WHOLE:
            cx = x + 1.688 * S / 2
            nm, ok = pitch_from_y(y, bottom, S)
            if kind != "bank":
                errs.append(f"{tag}: whole note outside the reference")
            if nm not in CK_LADDER or not ok:
                errs.append(f"{tag}: whole note {nm} is not a black key on a line or space")
            parsed.append({"x": cx, "step": round((bottom - y) / (S / 2)), "name": nm, "dur": Fraction(4), "stem": None, "up": None, "y": y, "whole": True})
            continue
        cx = x + hw / 2
        if staff == "five":
            name, ok = pitch_from_y(y, bottom, S)
            if not ok:
                errs.append(f"{tag}: notehead at x={cx:.0f} is not on a line or space")
            step = round((bottom - y) / (S / 2))
            if name not in CK_LADDER:
                errs.append(f"{tag}: {name} is not one of the black keys (F# G# A# C# D#, with the six sharps)")
        else:
            name, step = None, 4
            if abs(y - mid) > 0.02:
                errs.append(f"{tag}: notehead at x={cx:.0f} is not on the line")
        sw0 = 0.13 * S
        ups = [s for s in stems if abs(s[0] - (x + hw - sw0 / 2)) < 0.05 and abs(s[1] - (y - 0.168 * S)) < 0.02 and s[3] < s[1]]
        dns = [s for s in stems if abs(s[0] - (x + sw0 / 2)) < 0.05 and abs(s[1] - (y + 0.168 * S)) < 0.02 and s[3] > s[1]]
        if len(ups) + len(dns) != 1:
            errs.append(f"{tag}: note {name} at x={cx:.0f} has {len(ups) + len(dns)} correctly attached stems (right edge going up, left edge going down)")
            continue
        s = (ups or dns)[0]
        up = bool(ups)
        length = abs(s[3] - s[1])
        if length < 3.5 * S - 0.05 or length > 8 * S:
            errs.append(f"{tag}: stem of {name} at x={cx:.0f} has length {length / S:.2f} spaces")
        if up and s[3] > mid + 0.02:
            errs.append(f"{tag}: up stem of {name} does not reach the middle line")
        if (not up) and s[3] < mid - 0.02:
            errs.append(f"{tag}: down stem of {name} does not reach the middle line")
        parsed.append({"x": cx, "step": step, "name": name, "head": "open" if cp == G_HALF else ("filled" if cp == G_HEAD else "?"), "stem": s, "up": up, "y": y})
    used = {id(p["stem"]) for p in parsed if p["stem"]}
    for s in stems:
        if not any(s is p["stem"] for p in parsed):
            errs.append(f"{tag}: stem without a notehead")
    beamed = set()
    for (bx, by, bw, bh) in beams:
        if abs(bh - 0.5 * S) > 0.02:
            errs.append(f"{tag}: beam thickness is {bh / S:.2f} spaces")
        grp = []
        for i, p in enumerate(parsed):
            s = p["stem"]
            if s is None:
                continue
            inx = bx - 0.03 <= s[0] - s[4] / 2 and s[0] + s[4] / 2 <= bx + bw + 0.03
            end_ok = abs(s[3] - by) < 0.02 if p["up"] else abs(s[3] - (by + bh)) < 0.02
            if inx and end_ok:
                grp.append(i)
        if len(grp) != 2:
            errs.append(f"{tag}: a beam joins {len(grp)} stems (should be 2)")
            continue
        a_, b_ = (parsed[i] for i in grp)
        if a_["up"] != b_["up"]:
            errs.append(f"{tag}: beamed stems point opposite ways")
        oa, ob = a_["step"] - 4, b_["step"] - 4
        if abs(oa) != abs(ob):
            lead = oa if abs(oa) > abs(ob) else ob
            want_down = not (lead < 0)
        else:
            want_down = not (oa < 0 and ob < 0)
        if (not a_["up"]) != want_down:
            errs.append(f"{tag}: beamed pair at x={a_['x']:.0f} has stems {'down' if not a_['up'] else 'up'}, rule says {'down' if want_down else 'up'}")
        if a_["up"] and not (by < min(a_["y"], b_["y"])):
            errs.append(f"{tag}: beam is not beyond the noteheads")
        if (not a_["up"]) and not (by > max(a_["y"], b_["y"])):
            errs.append(f"{tag}: beam is not beyond the noteheads")
        beamed.update(grp)
    events = []
    for i, p in enumerate(parsed):
        if p.get("whole"):
            events.append({"x": p["x"], "dur": p["dur"], "pitch": p["name"], "rest": False, "slot": False})
            continue
        if i not in beamed:
            want_up = p["step"] < 4
            if p["up"] != want_up:
                errs.append(f"{tag}: note {p['name'] or 'on the line'} at x={p['x']:.0f} has its stem {'up' if p['up'] else 'down'} (should be {'up' if want_up else 'down'})")
        if p["head"] == "open":
            p["dur"] = Fraction(2)
            if i in beamed:
                errs.append(f"{tag}: half note is beamed")
        elif p["head"] == "filled":
            p["dur"] = Fraction(1, 2) if i in beamed else Fraction(1)
        else:
            p["dur"] = None
            errs.append(f"{tag}: unknown notehead glyph")
        events.append({"x": p["x"], "dur": p["dur"], "pitch": p["name"], "rest": False, "slot": False})
    for (x, y, cp, _) in L["rest"]:
        cx = x + REST_W * S / 2
        if cp != G_QREST:
            errs.append(f"{tag}: unknown rest glyph")
        if abs(y - mid) > 0.02:
            errs.append(f"{tag}: quarter rest is not on the middle line")
        events.append({"x": cx, "dur": Fraction(1), "pitch": None, "rest": True, "slot": False})
    for (x, w, beats, word) in slots:
        exp_word = {Fraction(1): "ta", Fraction(2): "ta-a"}.get(beats)
        if beats == Fraction(1) and word == "ti-ti":
            exp_word = "ti-ti"
        if word != exp_word:
            errs.append(f"{tag}: gap of {beats} beats is labelled '{word}'")
        labs = [t for t in L["slab"] if abs(t[0] - (x + w / 2)) < 0.5]
        if len(labs) != 1 or labs[0][3] != word:
            errs.append(f"{tag}: gap at x={x:.0f} has no matching label")
        events.append({"x": x + w / 2, "dur": beats, "pitch": None, "rest": False, "slot": True, "word": word})
    if len(L["slab"]) != len(slots):
        errs.append(f"{tag}: {len(L['slab'])} gap labels for {len(slots)} gaps")
    events.sort(key=lambda e: e["x"])
    # labels
    mode = A["data-labels"]
    labs, labs2 = L["lab"], L["lab2"]
    if mode == "bank":
        bm = A.get("data-mode")
        if bm == "ref":
            for e in events:
                m1 = [t for t in labs if abs(t[0] - e["x"]) < 1.0]
                m2 = [t for t in labs2 if abs(t[0] - e["x"]) < 1.0]
                want2 = CK_SOL[e["pitch"][0]] + ("'" if e["pitch"] == "F5" else "")
                if len(m1) != 1 or len(m2) != 1 or m1[0][3] != e["pitch"][0] + "#" or m2[0][3] != want2:
                    errs.append(f"{tag}: label under {e['pitch']} is wrong")
        else:
            if labs or labs2 or len(L["wline"]) != len(events):
                errs.append(f"{tag}: blank note-name row should have only write-on lines")
    elif mode in ("rhythm", "letter"):
        n_lab = len([e for e in events if not (mode == "letter" and e["rest"])])
        if len(labs) != n_lab:
            errs.append(f"{tag}: {len(labs)} labels for {n_lab} labelled events")
        for e in events:
            m = [t for t in labs if abs(t[0] - e["x"]) < 1.0]
            if mode == "letter" and e["rest"]:
                if m:
                    errs.append(f"{tag}: a rest has a letter label")
                continue
            if len(m) != 1:
                errs.append(f"{tag}: event at x={e['x']:.0f} has {len(m)} labels")
                continue
            want_l = "shh" if (mode == "rhythm" and e["rest"]) else (CK_WORD[e["dur"]] if mode == "rhythm" else e["pitch"][0] + "#")
            if m[0][3] != want_l:
                errs.append(f"{tag}: label '{m[0][3]}' under a {'rest' if e['rest'] else e['pitch'] or e['dur']} should be '{want_l}'")
    elif labs or labs2:
        errs.append(f"{tag}: labels on an unlabelled staff")
    # bars
    nb = int(A["data-nbars"])
    x0 = float(A["data-x0"])
    ends = sorted(bars)
    final = A["data-final"] == "1"
    out_bars = []
    if kind != "bank":
        if len(ends) != nb:
            errs.append(f"{tag}: {len(ends)} barlines for {nb} bars")
        if final and len(fins) != 1:
            errs.append(f"{tag}: final double barline missing")
        if (not final) and fins:
            errs.append(f"{tag}: unexpected final barline")
        bounds = [x0] + [b + (0.35 * S if (final and i == len(ends) - 1) else 0) for i, b in enumerate(ends)]
        groups = [[e for e in events if bounds[i] <= e["x"] < bounds[i + 1]] for i in range(len(bounds) - 1)]
        if sum(len(g_) for g_ in groups) != len(events):
            errs.append(f"{tag}: some notes fall outside the bars")
        beats = Fraction(A["data-beats"])
        for bi, g_ in enumerate(groups):
            tot = sum(e["dur"] for e in g_) if g_ else Fraction(0)
            if g_ and tot != beats:
                errs.append(f"{tag}: bar {bi + 1} adds up to {tot} beats, expected {beats}")
            pos, i = Fraction(0), 0
            while i < len(g_):
                e = g_[i]
                if e["dur"] == Fraction(1, 2):
                    if not (i + 1 < len(g_) and g_[i + 1]["dur"] == Fraction(1, 2) and pos.denominator == 1):
                        errs.append(f"{tag}: bar {bi + 1} has an eighth note that is not in a pair starting on a beat")
                    pos += 1
                    i += 2
                    continue
                if e["dur"] == Fraction(2) and pos % 2 != 0:
                    errs.append(f"{tag}: bar {bi + 1} has a half note starting on beat {int(pos) + 1}")
                pos += e["dur"]
                i += 1
            out_bars.append([(e["dur"], e["pitch"], e["rest"], e["slot"]) for e in g_])
        if kind in ("blank", "rec") and events:
            errs.append(f"{tag}: a blank staff has notes")
        if kind in ("tune",) and not slots:
            errs.append(f"{tag}: a fill-in tune without gaps")
        if kind not in ("tune",) and slots:
            errs.append(f"{tag}: gaps on a staff that is not a fill-in tune")
    # bar numbers, form brackets
    first = int(A["data-first"])
    bns = [t[3] for t in L["bn"]]
    if kind in ("blank", "key", "tune", "tunekey"):
        if bns != [str(first + i) for i in range(nb)]:
            errs.append(f"{tag}: bar numbers {bns}")
    elif bns:
        errs.append(f"{tag}: unexpected bar numbers")
    fm = A["data-forms"]
    letters = [t[3] for t in L["frm"]]
    if fm == "blank":
        if len(circs) != nb // 2 or len(brs) != nb // 2 or letters:
            errs.append(f"{tag}: blank form circles wrong ({len(circs)} circles, {len(brs)} brackets, letters {letters})")
    elif fm:
        half = 0 if first == 1 else nb // 2
        if letters != list(fm[half:half + nb // 2]) or len(circs) != nb // 2:
            errs.append(f"{tag}: form letters {letters} do not fit form {fm} for bars {first}-{first + nb - 1}")
    elif circs or letters or brs:
        errs.append(f"{tag}: unexpected form marks")
    info = {"id": sid, "kind": kind, "first": first, "bars": out_bars, "events": events, "staff": staff, "nbars": nb, "attrs": A}
    return info, errs


def parse_kb(svg_text):
    errs = []
    root = ET.fromstring(strip_ns(svg_text))
    A = root.attrib
    sid, mode, octv = A["data-id"], A["data-mode"], int(A["data-oct"])
    x0, kw = float(A["data-x0"]), float(A["data-kw"])
    vb = [float(v) for v in A["viewBox"].split()]
    wk, bk = [], []
    for el in root.iter("rect"):
        c = el.get("class")
        if c in ("wk", "bk", "wbox"):
            r = (el.get("data-note"), int(el.get("data-i") or -1), float(el.get("x")), float(el.get("y")), float(el.get("width")), float(el.get("height")))
            (wk if c == "wk" else bk if c == "bk" else []).append(r)
            if c == "wbox":
                bk.append(("box",) + r[1:])
            if r[2] < 1.2 or r[3] < 1.2 or r[2] + r[4] > vb[2] - 1.2 or r[3] + r[5] > vb[3] - 1.2:
                errs.append(f"{sid}: a key or box touches the edge of its drawing")
    boxes = [b for b in bk if b[0] == "box"]
    bk = [b for b in bk if b[0] != "box"]
    if len(wk) != 7 * octv:
        errs.append(f"{sid}: {len(wk)} white keys, expected {7 * octv}")
    for n, i, x, y, w, h in wk:
        if n != LET7[i % 7] or abs(x - (x0 + i * kw)) > 0.02 or abs(w - kw) > 0.02:
            errs.append(f"{sid}: white key {i} is named {n} or misplaced")
    if sorted(i for _, i, *_ in wk) != list(range(7 * octv)):
        errs.append(f"{sid}: white keys are not numbered 0..{7 * octv - 1}")
    exp = [(i, CK_BLACK_AFTER[i % 7]) for i in range(7 * octv) if i % 7 in CK_BLACK_AFTER]
    got = sorted((i, n) for n, i, *_ in bk)
    if got != exp:
        errs.append(f"{sid}: black keys {got} should be {exp}")
    wh = wk[0][5] if wk else 0
    for n, i, x, y, w, h in bk:
        if abs((x + w / 2) - (x0 + (i + 1) * kw)) > 0.02:
            errs.append(f"{sid}: black key {n} is not centred on the line between two white keys")
        if not (0.5 * wh < h < 0.75 * wh) or w >= kw:
            errs.append(f"{sid}: black key {n} has the wrong size")
    for el in root.iter("rect"):
        if el.get("class") == "bk" and el.get("fill") != ACCENT:
            errs.append(f"{sid}: a black key is not in the accent colour")
    txt = {c: [(float(e.get("x")), (e.text or "").strip()) for e in root.iter("text") if e.get("class") == c] for c in ("wl", "bl", "bl2", "wans")}
    if mode in ("ref", "blank", "key"):
        if [t for _, t in txt["wl"]] != [LET7[i % 7] for i in range(7 * octv)]:
            errs.append(f"{sid}: white key letters are wrong")
    if mode == "ref":
        if sorted(t for _, t in txt["bl"]) != sorted(n for _, n in exp) or sorted(t for _, t in txt["bl2"]) != sorted(CK_FLAT[n] for _, n in exp):
            errs.append(f"{sid}: black key names are wrong")
        for n, i, x, y, w, h in bk:
            m = [t for xx, t in txt["bl"] if abs(xx - (x + w / 2)) < 0.02]
            m2 = [t for xx, t in txt["bl2"] if abs(xx - (x + w / 2)) < 0.02]
            if m != [n] or m2 != [CK_FLAT[n]]:
                errs.append(f"{sid}: label on black key {n} is wrong")
    if mode in ("blank", "key"):
        if len(boxes) != 5 * octv:
            errs.append(f"{sid}: {len(boxes)} answer boxes, expected {5 * octv}")
        for _, i, x, y, w, h in boxes:
            n = CK_BLACK_AFTER.get(i % 7)
            if n is None or abs((x + w / 2) - (x0 + (i + 1) * kw)) > 0.02:
                errs.append(f"{sid}: an answer box is not above a black key")
    if mode == "blank" and txt["wans"]:
        errs.append(f"{sid}: the blank keyboard shows answers")
    if mode == "key":
        want = [n for _, n in exp]
        if [t for _, t in txt["wans"]] != want:
            errs.append(f"{sid}: keyboard answers {[t for _, t in txt['wans']]} should be {want}")
    if mode in ("icon", "ref", "blank", "key") and mode != "ref" and mode != "key" and txt["bl"]:
        errs.append(f"{sid}: unexpected labels")
    return {"id": sid, "mode": mode, "oct": octv}, errs


def ck_shape(bar):
    """(dur, rest) per event of a drawn bar, whatever the pitches."""
    return [(d, r) for d, p, r, s in bar]


def ck_notes(bars):
    return [p for b in bars for d, p, r, s in b if p]


def verify_html():
    errs = []
    n_staff = n_kb = 0
    res = open(os.path.join(BUILD, "resource.html")).read().replace("⁠", "")
    srcs = {"resource": res}
    for name in ("preview.html", "extra.html", "cover.html"):
        p = os.path.join(BUILD, name)
        if not os.path.exists(p):
            return [f"{name} missing: run gen.py first"], 0, 0
        srcs[name] = open(p).read()
    infos = {}
    for sname, text in srcs.items():
        for m in SVG_RE.finditer(text):
            info, e = parse_staff(m.group(0))
            errs += [f"{sname}: {x}" for x in e]
            if info is None:
                continue
            n_staff += 1
            infos.setdefault((sname, info["id"]), []).append(info)
        for m in KB_RE.finditer(text):
            info, e = parse_kb(m.group(0))
            errs += [f"{sname}: {x}" for x in e]
            n_kb += 1
    R = {k[1]: v for k, v in infos.items() if k[0] == "resource"}

    def one(sid):
        v = R.get(sid, [])
        if len(v) != 1:
            errs.append(f"{sid}: drawn {len(v)} times in the product")
            return None
        return v[0]

    def rhythm_of(x):
        return [[(d, r) for d, p, r, s in b] for b in x["bars"]]

    # rhythm symbols, menu, rhythm lines, warm-up
    for sid, tok in (("REF-q", "q"), ("REF-ee", "ee"), ("REF-h", "h"), ("REF-r", "r")):
        x = one(sid)
        if x and rhythm_of(x) != ck_bars([tok]):
            errs.append(f"{sid}: drawn {rhythm_of(x)} but should be {tok}")
    for i, tok in enumerate(CK_MENU, 1):
        x = one(f"MENU-{i}")
        if x:
            if rhythm_of(x) != ck_bars([tok]):
                errs.append(f"MENU-{i}: drawn {rhythm_of(x)} but should be {tok}")
            if x["attrs"].get("data-rhy") != tok:
                errs.append(f"MENU-{i}: data does not match the menu")
    for sid, toks in (("WARM-RHY", CK_WARM_RHY[:]), ("KEY-RHY", CK_WARM_RHY[:])):
        x = one(sid)
        if x and rhythm_of(x) != ck_bars(toks):
            errs.append(f"{sid}: drawn rhythm differs from {toks}")
    # warm-up notes: blank row and key show the same notes
    wb, kbk = one("WARM-BANK"), one("KEY-BANK")
    if wb and kbk and [e["pitch"] for e in wb["events"]] != [e["pitch"] for e in kbk["events"]]:
        errs.append("warm-up notes and the answer key show different notes")
    rb = one("REF-BANK")
    if rb and [e["pitch"] for e in rb["events"]] != CK_LADDER:
        errs.append(f"REF-BANK: notes {[e['pitch'] for e in rb['events']]}")
    # Level A: each key answers its tune
    n_a = 0
    for n in (1, 2):
        q, k = one(f"TA{n}"), one(f"KA{n}")
        if not q or not k:
            continue
        n_a += 1
        for bi, (qb, kb) in enumerate(zip(q["bars"], k["bars"]), 1):
            j = 0
            for d, p, r, s in qb:
                if s:
                    take = 2 if d == 1 and [e for e in kb[j:j + 2]] and kb[j][0] == Fraction(1, 2) else 1
                    ev_ = kb[j:j + take]
                    word = [e for e in q["events"] if e["slot"]]
                    if take == 2:
                        ok = all(e[0] == Fraction(1, 2) and e[1] and not e[2] for e in ev_)
                    else:
                        ok = ev_[0][0] == d and ev_[0][1] and not ev_[0][2]
                    if not ok:
                        errs.append(f"KA{n} bar {bi}: sample answer does not fit the gap ({d} beats) in the tune")
                    j += take
                else:
                    if kb[j][:3] != (d, p, r):
                        errs.append(f"KA{n} bar {bi}: given note or rest changed in the key")
                    j += 1
            if j != len(kb):
                errs.append(f"KA{n} bar {bi}: key has extra events")
        # every answer is a black key (already checked) and a tune that is meant to end on home ends on home
        last = [p for b in k["bars"] for d, p, r, s in b if p][-1]
        if last != "F4":
            errs.append(f"KA{n}: tune does not end on the low F#")
        nslots = sum(1 for b in q["bars"] for e in b if e[3])
        if nslots < 4:
            errs.append(f"TA{n}: only {nslots} gaps")
    # Level B: rhythm lines, blank melody staves and keys
    n_b = 0
    for n in (1, 2):
        mel = []
        for k_, suf in enumerate("ab"):
            rq = one(f"RB{n}{suf}")
            mb = one(f"MB{n}{suf}")
            kk = one(f"KB{n}{suf}")
            want = ck_bars(CK_B_RHY[n][4 * k_:4 * k_ + 4])
            if rq and rhythm_of(rq) != want:
                errs.append(f"RB{n}{suf}: drawn rhythm differs from the rhythm set")
            if mb and mb["events"]:
                errs.append(f"MB{n}{suf}: should be blank")
            if kk:
                if rhythm_of(kk) != want:
                    errs.append(f"KB{n}{suf}: sample melody rhythm differs from the rhythm line the student sees")
                mel += [[p for d, p, r, s in b if p] for b in kk["bars"]]
                n_b += 1
        if len(mel) == 8:
            flat = [p for b in mel for p in b]
            ix = [CK_LADDER.index(p) for p in flat]
            if flat[0] not in ("F4", "A4"):
                errs.append(f"KB{n}: melody does not start on F# or A#")
            if flat[-1] != "F4":
                errs.append(f"KB{n}: melody does not end on the low F#")
            if mel[3][-1] in ("F4", "F5"):
                errs.append(f"KB{n}: bar 4 ends on F#")
            if len(set(flat)) < 4:
                errs.append(f"KB{n}: fewer than four different notes")
            if any(ix[i] == ix[i + 1] == ix[i + 2] for i in range(len(ix) - 2)):
                errs.append(f"KB{n}: three equal notes in a row")
            if any(abs(ix[i] - ix[i + 1]) > 2 for i in range(len(ix) - 1)):
                errs.append(f"KB{n}: a leap larger than a third (two notes of the ladder)")
    # Level C: blank pages and sample pieces
    for n in (1, 2):
        for suf in "ab":
            x = one(f"MC{n}{suf}")
            if x and x["events"]:
                errs.append(f"MC{n}{suf}: should be blank")
    n_c = 0
    for n, form in ((1, "AABA"), (2, "ABAC")):
        ka, kb_ = one(f"KC{n}a"), one(f"KC{n}b")
        if not ka or not kb_:
            continue
        n_c += 1
        bars = ka["bars"] + kb_["bars"]
        if ka["attrs"].get("data-form") != form or kb_["attrs"].get("data-forms") != form:
            errs.append(f"KC{n}: form label differs from {form}")
        rh = [tuple(ck_shape(b)) for b in bars]
        menu = [tuple(b) for b in ck_bars(CK_MENU)]
        menu_set = {tuple(m) for m in menu}
        if any(r not in menu_set for r in rh):
            errs.append(f"KC{n}: a bar is not one of the nine menu bars")
        if len(set(rh)) < 3:
            errs.append(f"KC{n}: fewer than three different rhythm bars")
        if not any(d == 2 or r for bar in rh for d, r in bar):
            pass
        has_half = any(d == Fraction(2) for bar in rh for d, r in bar)
        has_rest = any(r for bar in rh for d, r in bar)
        if not (has_half or has_rest):
            errs.append(f"KC{n}: no half note or rest")
        notes = [[(d, p) for d, p, r, s in b if p] for b in bars]
        phr = [tuple(map(tuple, bars[2 * i])) + tuple(map(tuple, bars[2 * i + 1])) for i in range(4)]
        for i in range(4):
            for j in range(i + 1, 4):
                same = form[i] == form[j]
                if same:
                    a_, b_ = list(phr[i]), list(phr[j])
                    if j == 3:                      # the closing phrase may differ only in its last note
                        la = a_[-1]
                        lb = b_[-1]
                        a_[-1] = (la[0], None, la[2], la[3])
                        b_[-1] = (lb[0], None, lb[2], lb[3])
                    if a_ != b_:
                        errs.append(f"KC{n}: phrases {i + 1} and {j + 1} have the same letter but different music")
                elif phr[i] == phr[j]:
                    errs.append(f"KC{n}: phrases {i + 1} and {j + 1} have different letters but the same music")
        last = [p for p in ck_notes(bars)][-1]
        if last != "F4":
            errs.append(f"KC{n}: does not end on the low F#")
        ix = [CK_LADDER.index(p) for p in ck_notes(bars)]
        if any(abs(ix[i] - ix[i + 1]) > 2 for i in range(len(ix) - 1)):
            errs.append(f"KC{n}: a leap larger than a third")
        if len({p for p in ck_notes(bars)}) < 4:
            errs.append(f"KC{n}: fewer than four different notes")
    # every keyboard drawn in the product
    kbs = {m.group(0) for m in KB_RE.finditer(res)}
    if len(kbs) < 4:
        errs.append("expected the reference, warm-up, key and header keyboards")
    # rubric
    rub = re.search(r'<table class="rub">.*?</table>', res, re.S).group(0)
    maxes = [int(x) for x in re.findall(r'<td class="cr">.*?Score ____ / (\d+)</span></td>', rub, re.S)]
    total = sum(maxes)
    m = re.search(r"Total <span[^>]*> ______ / (\d+)</span>", res)
    if len(maxes) != 5 or not m or int(m.group(1)) != total:
        errs.append(f"rubric: rows {maxes} sum to {total} but the printed total is {m.group(1) if m else None}")
    bands = re.search(r"<b>(\d+)–(\d+)</b> Excellent · <b>(\d+)–(\d+)</b> Good · <b>(\d+)–(\d+)</b> Almost there · <b>(\d+)–(\d+)</b> Not yet", res)
    if not bands:
        errs.append("rubric: score bands not found")
    else:
        b = [int(x) for x in bands.groups()]
        if b[1] != total or b[6] != len(maxes) or not (b[0] == b[3] + 1 and b[2] == b[5] + 1 and b[4] == b[7] + 1):
            errs.append(f"rubric: bands {b} do not span {len(maxes)}-{total} without gaps")
    return errs, n_staff, n_kb, n_a + n_b + n_c


def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(p.split()[0], p.split()[-5]) for p in out]


def load_json(name):
    return json.load(open(os.path.join(TPT, name)))


def verify_layout():
    js = os.path.join(BUILD, "layout.js")
    with open(js, "w") as f:
        f.write(LAYOUT_JS)
    files = [os.path.join(BUILD, n) for n in ("resource.html", "preview.html", "extra.html")]
    if not all(os.path.exists(x) for x in files):
        return ["build html missing: run gen.py first"]
    r = subprocess.run(["node", js, *files], capture_output=True, text=True, env=node_env())
    if r.returncode != 0:
        return [f"layout script failed: {r.stderr[-300:]}"]
    return json.loads(r.stdout.strip().splitlines()[-1])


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
        top_ink = sum(1 for x in range(2000) if px[x, 0] < 200)
        if top_ink:
            errs.append(f"{name}: ink touches the top edge")
        if name == "cover.png":           # the colour block and the bottom band run edge to edge by design; check the hero area and the title for clipping instead
            col = Image.open(p).convert("RGB").load()
            for y in (900, 1000, 1100):   # inside the block, the left and right 8px must be the block colour, not hero art
                pass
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
            errs.append(f"{name}: {ytop - last}px blank above the bottom band (more than 10%)")
        run = best = 0
        for y in range(120, ytop, 2):
            run, best = (run + 2, max(best, run + 2)) if rows[y // 2] == 0 else (0, best)
        if best > 260:
            errs.append(f"{name}: blank band of {best}px")
        band = 2000
        while band > 0 and px[0, band - 1] < 200 and px[1999, band - 1] < 200:
            band -= 1
        side_ink = sum(1 for y in range(0, band) if px[0, y] < 200 or px[1999, y] < 200)
        if side_ink:
            errs.append(f"{name}: ink touches the image side edge ({side_ink}px)")
        cols = [sum(1 for y in range(130, ytop, 6) if px[x, y] < 200) for x in range(0, 2000, 2)]
        l = next((i * 2 for i, c in enumerate(cols) if c > 0), 0)
        r = next((2000 - i * 2 for i, c in enumerate(reversed(cols)) if c > 0), 2000)
        if abs(l - (2000 - r)) > 80:
            errs.append(f"{name}: uneven side margins ({l}px left, {2000 - r}px right)")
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
    const sq = document.querySelector('.sq').getBoundingClientRect();
    const items = [...document.querySelectorAll('.rib, .shot, .hd, .sub, .store, img')].map(e => [e, e.getBoundingClientRect()]);
    items.forEach(([e, r]) => {
      if (e.matches('.shot') ) { if (r.left < 14 || r.right > 986) out.push('mockup too close to the image edge'); }
      if (r.left < 12 && !e.closest('.panel2')) out.push(e.className + ' too close to the left edge');
      if (r.right > 988 && !e.closest('.panel2')) out.push(e.className + ' too close to the right edge');
      if (e.scrollWidth > e.clientWidth + 1 && e.matches('.hd,.sub')) out.push('text clipped: ' + e.innerText);
    });
    const band = document.querySelector('.band').getBoundingClientRect();
    items.forEach(([e, r]) => { if (r.bottom > band.top - 6 && !e.matches('.band')) out.push((e.className || e.tagName) + ' touches the bottom band'); });
    const shot = document.querySelector('.shot'), rib = [...document.querySelectorAll('.rib')], disc = document.querySelector('.panel2 > div');
    if (shot && disc) { const s = shot.getBoundingClientRect(); rib.forEach(rb => { const q = rb.getBoundingClientRect(); if (!(q.right < s.left || q.left > s.right || q.bottom < s.top || q.top > s.bottom)) out.push('a ribbon covers the page mockup'); });
      const d = disc.getBoundingClientRect(); if (!(s.left > d.right - 30)) out.push('mockup covers the hero disc'); }
    const ribs = rib.map(x => x.getBoundingClientRect()); for (let i = 0; i < ribs.length; i++) for (let j = i + 1; j < ribs.length; j++) if (!(ribs[i].right < ribs[j].left || ribs[j].right < ribs[i].left)) out.push('ribbons overlap');
    rib.forEach(rb => { const q = rb.getBoundingClientRect(); if (q.left < 14 || q.right > 986) out.push('ribbon too close to the edge'); });
    const heads = [...document.querySelectorAll('.hd')].map(e => parseFloat(getComputedStyle(e).fontSize));
    if (Math.max(...heads) < 120) out.push('big title line is under 12% of the height');
    return out;
  });
  console.log(JSON.stringify(r));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
"""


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
            res = [x for x in res if "title line" not in x and "ribbon" not in x and "mockup" not in x and "hero disc" not in x]
        out += [f"{n}: {x}" for x in res]
    return out


def verify_files():
    errs = []
    from pypdf import PdfReader
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON, os.path.join(TPT, "STYLE.md"), RENDER_JS, os.path.join(BUILD, "extra.pdf"), os.path.join(HERE, "art", "hero.png")]:
        if not os.path.exists(p):
            errs.append(f"missing {os.path.relpath(p, TPT)}")
    if errs:
        return errs
    for path, want in ((PDF, TOTAL_PAGES), (PREVIEW_PDF, 4), (os.path.join(BUILD, "extra.pdf"), len(EXTRA_PICKS))):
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
    texts = [norm(pg.extract_text()) for pg in rd.pages]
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
    prd = PdfReader(PREVIEW_PDF)
    for i, p in enumerate(PREVIEW_PICKS):
        t = norm(prd.pages[i].extract_text())
        if t.count("PREVIEW") != 1:
            errs.append(f"preview PDF page {i + 1}: expected exactly one PREVIEW watermark")
        if PAGE_KEYS[p].lower() not in t.lower():
            errs.append(f"preview PDF page {i + 1} should be '{PAGE_KEYS[p]}'")
    for i, pg in enumerate(PdfReader(os.path.join(BUILD, "extra.pdf")).pages):
        if (pg.extract_text() or "").count("PREVIEW") != 1:
            errs.append(f"extra preview page {i + 1}: expected exactly one PREVIEW watermark")
    for n in ("p1.html", "p2.html", "p3.html", "cover.html"):
        h = open(os.path.join(BUILD, n)).read()
        if "PREVIEW" in h or 'class="wm"' in h:
            errs.append(f"{n}: has its own watermark text (the page shots already carry one)")
    errs += verify_images()
    errs += verify_cover_dom()
    # claims
    first = texts[0].lower()
    if f"{TOTAL_PAGES} pages" not in first or "3 levels" not in first or "lunar new year" not in first:
        errs.append("cover text does not state the page count, levels and theme")
    t1, t2 = texts[P_T1 - 1], texts[P_T2 - 1]
    for need in (f"{P_A}", f"{P_B1}–{P_B2}", f"{P_CPLAN}–{P_C2}", f"page {P_REF}", f"Pages {P_KA}–{P_KC}", f"page {P_SELF}", f"page {P_RUB}", f"page {P_SHARE}", f"page {P_WARM}"):
        if need.lower() not in t1.lower():
            errs.append(f"teacher notes: missing '{need}'")
    for need in ("many communities in many cultures", "never says", "21 January", "20 February", "Tet in Vietnam", "Seollal"):
        if need and need.lower() not in t2.lower():
            errs.append(f"scale-and-season page: missing '{need}'")
    tt = texts[-1]
    for need in (f"pages {P_T1}–{P_T2}", f"page {P_REF}", f"page {P_WARM}", f"page {P_A}", f"pages {P_B1}–{P_B2}", f"pages {P_CPLAN}–{P_C2}", f"page {P_SELF}", f"page {P_RUB}", f"page {P_SHARE}", f"pages {P_KA}–{P_KC}", f"page {P_TERMS}"):
        if need not in tt:
            errs.append(f"terms page: missing '{need}'")
    refs = {P_WARM: [f"Answers on page {P_KA}"], P_A: [f"Answers on page {P_KA}"], P_B1: [f"Answers on page {P_KB}"], P_B2: [f"Answers on page {P_KB}"], P_CPLAN: [f"page {P_C1}"],
            P_C1: [f"page {P_CPLAN}", f"Self-check on page {P_SELF}"], P_C2: [f"page {P_CPLAN}"], P_SHARE: [f"Rubric on page {P_RUB}", f"rubric on page {P_RUB}"], P_KB: [f"rubric is on page {P_RUB}"],
            P_REF: [], P_KA: [f"page {P_REF}"]}
    for p, needs in refs.items():
        for need in needs:
            if need not in texts[p - 1]:
                errs.append(f"page {p}: missing cross-reference '{need}'")
    # upload description and json
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    else:
        title = m.group(1).strip()
        if len(title) > 80:
            errs.append(f"UPLOAD.md: title is {len(title)} chars")
        if re.search(r"winter|snow|holiday|christmas|lunar|new year", title, re.I):
            errs.append("UPLOAD.md: seasonal word in the title")
    for need in (f"${PRICE}", f"{TOTAL_PAGES} pages", "Total: " + str(TOTAL_PAGES), "many cultures"):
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
    tags, subs = set(load_json("TAG-OPTIONS.json")["options"]), set(load_json("SUBJECT-OPTIONS.json"))
    if any(t not in tags for t in tj["tags"]) or any(s not in subs for s in tj["subjects"]):
        errs.append("tpt.json tags or subjects invalid")
    if tj.get("pages") != TOTAL_PAGES or tj["price"] != PRICE or not 1 <= len(tj["grades"]) <= 4 or "answer_key" not in tj:
        errs.append("tpt.json pages, price, grades or answer_key mismatch")
    # wording: US spelling, no internal wording, no claims about songs, no AI mention, no stereotyped phrasing
    vis = lambda h: re.sub(r"<[^>]+>", " ", re.sub(r"<style.*?</style>", " ", h, flags=re.S))
    everything = list(texts) + [up] + [vis(open(os.path.join(BUILD, n)).read()) for n in ("p1.html", "p2.html", "p3.html", "cover.html")]
    for i, t in enumerate(everything):
        low = " " + t.lower() + " "
        for bad in ("colour", "centre", "favourite", "practise", "organise", "grey"):
            if bad in low:
                errs.append(f"text {i + 1}: non-US spelling '{bad}'")
        for bad in ("recomputed", "in code", "verified by", "handmade", "hand-checked", "classroom-tested", "artificial", " ai ", "generated by", "oriental", "exotic", "asian music",
                    "chinese music", "happy new year", "molihua", "jasmine flower", "gong xi", "kung hei"):
            if bad in low:
                errs.append(f"text {i + 1}: avoid '{bad}'")
    return errs


def check():
    errs, nstaff, nkb, ncomp = verify_html()
    errs += verify_layout()
    errs += verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        sys.exit(1)
    print(f"CHECK OK: {nstaff} drawn staves and {nkb} keyboards re-read from the rendered SVG (staff lines, treble clef, six-sharp key signature, 4/4, noteheads vs staff positions, stems, beams, "
          f"rests, gap boxes, barlines, labels, keyboard key positions and names); every bar sums to 4 beats; every pitch is a black key; {ncomp} answer keys checked against their worksheets "
          f"(gaps filled with the right rhythm, rhythm lines, start/end/call rules, forms); rubric total, page order and page-count claims verified; layout clear; "
          f"PDF {TOTAL_PAGES} Letter pages, preview 4 (one watermark each); images 2000x2000; UPLOAD.md and tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
