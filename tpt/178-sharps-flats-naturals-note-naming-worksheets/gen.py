#!/usr/bin/env python3
"""Sharps, Flats and Naturals Note Naming Worksheets (TpT 178): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify notes, accidentals, answer keys, notation geometry, layout, clipping, claims, pages, fonts and files

Structure copied from tpt/177-alto-clef-note-reading-worksheets-viola/gen.py (staff-row drawing, geometry checker, cover/preview frame).
Model: a note is (staff step, sign) in a clef. Step 0 is the bottom staff line, +1 per line/space upward (lines even, spaces odd; ledger lines
are the even steps below 0 or above 8). The sign is "#" sharp, "b" flat, "n" natural or "" (none), drawn as the Bravura glyph directly before
the notehead on the same line or space. Every cell is its own bar, so a sign lasts to the end of its cell for notes on the same step (carry-through),
and a natural cancels it. The generator names a note from the clef's bottom-line pitch (treble E4, bass G2). `--check` does not trust that: it parses the
rendered HTML and recomputes every note's letter, octave, sign and sounding pitch (in half steps) from the drawn geometry alone (the clef glyph's anchor
pitch: G4 for the G clef, F3 for the F clef; the sign glyph's code point), including clear space between each sign and its notehead, ledger lines,
the previous note, the barline and the clef (>= 3 pt, i.e. > 8 px at 250 dpi), then recomputes every answer-key entry from the DRAWN worksheets (letters
with signs, sign identification, carry-through and natural-cancel names, spot-the-mistake verdicts, higher notes, half-step counts, same-sound verdicts,
enharmonic partners, drawn answer notes) and compares it with the key. It also tests every countable claim in UPLOAD.md, tpt.json, the cover and the previews
against the rendered pages. Nothing is cached: all rasters are rebuilt from the current ACCENT on every run.
Rendering: Playwright + Chromium (HTML/SVG -> PDF/PNG) with the OFL fonts in ../fonts. Bravura draws the notation and the sharp, flat and natural signs.
"""
import json
import os
import random
import re
import subprocess
import sys
from html import escape

from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "sharps-flats-naturals-note-naming-worksheets"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#D0262B"   # clear signal red: none of the covers 165-177 is red (cerulean, forest, grass, fuchsia, teal, wave blue, indigo, coffee, marigold orange, dusty rose, sunflower yellow, slate, sand)
ACC_TXT = "#A51B20"  # darker shade of the same red for text on white
LIGHT = "#F4A6A8"    # light tint of the accent for dots on the black band
TITLE = "Sharps, Flats and Naturals Note Naming Worksheets"
UPLOAD_TITLE = "Sharps, Flats & Naturals Note Naming Worksheets | Accidentals | Gr 4-8"
PRICE = "4.50"

# ------------------------------------------------------------------ music model
LETTERS = "CDEFGAB"
SEMI = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
ACC_ST = {"#": 1, "b": -1, "n": 0, "": 0}
CLEFS = ["treble", "bass"]
CLEF_LABEL = {"treble": "Treble clef", "bass": "Bass clef"}
BOTTOM_LINE = {"treble": ("E", 4), "bass": ("G", 2)}
CLEF_GLYPH = {"treble": 0xE050, "bass": 0xE062}
CLEF_STEP = {"treble": 2, "bass": 6}                      # staff step the clef glyph's origin sits on
CLEF_W = {"treble": 671, "bass": 684}                     # glyph advance, Bravura units (1000 = 4 spaces)
CLEF_UP = {"treble": 1098, "bass": 262}                   # glyph extent above / below its origin
CLEF_DN = {"treble": 658, "bass": 635}
GLYPH_CLEF = {v: k for k, v in CLEF_GLYPH.items()}
HEAD_GLYPH = 0xE0A4                                       # Bravura quarter-note (filled) notehead
HEAD_W = 1.18
ACC_GLYPH = {"#": 0xE262, "b": 0xE260, "n": 0xE261}       # Bravura accidentalSharp, accidentalFlat, accidentalNatural
GLYPH_ACC = {v: k for k, v in ACC_GLYPH.items()}
ACC_W = {"#": 0.996, "b": 0.904, "n": 0.672}              # ink width in staff spaces (glyph bbox from the font)
ACC_Y = {"#": (-1.392, 1.4), "b": (-0.7, 1.756), "n": (-1.34, 1.364)}   # ink extent below / above the glyph origin, staff spaces
ACC_NAME = {"#": "sharp", "b": "flat", "n": "natural"}
ACC_GAP = 0.5                                             # staff spaces between a sign and the notehead (or its ledger line)
ACC_PAD = 2.4                                             # pt: >= 8 px at 250 dpi is 2.3 pt
TOPK, BOTK = 3.9, 3.9
STK = 3.9
S_WS = 5.4
COLS = 6
W = 540.0
PAD_PT = 3.0                                              # clearance kept from any glyph (> 8 px at 250 dpi)
BASE_DN = {c: o * 7 + LETTERS.index(l) for c, (l, o) in BOTTOM_LINE.items()}
LO, HI = -2, 10                                           # steps used: one ledger line below to one above
STEPS = list(range(LO, HI + 1))
SHARP_L, FLAT_L = "CDFGA", "DEGAB"                        # letters that take a plain sharp / flat in the core worksheets
NWS = 12


def letter_of(clef, step):
    return LETTERS[(BASE_DN[clef] + step) % 7]


def pitch_dn(clef, step):
    return BASE_DN[clef] + step


def semis(clef, step, eff):
    dn = BASE_DN[clef] + step
    return (dn // 7) * 12 + SEMI[LETTERS[dn % 7]] + ACC_ST[eff]


def n_ledger(step):
    if step < 0:
        return (-step) // 2
    if step > 8:
        return (step - 8) // 2
    return 0


def tag_of(step):
    """The caption under a draw-the-note box. (letter, tag) names exactly one step in -2..10 in either clef."""
    if step > 8:
        return "above"
    if step < 0:
        return "below"
    return "line" if step % 2 == 0 else "space"


TAG_TEXT = {"above": "ABOVE THE STAFF", "below": "BELOW THE STAFF", "line": "ON A STAFF LINE", "space": "IN A STAFF SPACE"}


def effs(notes):
    """Sign in force for each note of a bar: its own sign, else the last sign on the same step earlier in the bar, else none."""
    cur, out = {}, []
    for s, a in notes:
        if a:
            cur[s] = a
        out.append(cur.get(s, ""))
    return out


def name_str(clef, step, eff):
    return letter_of(clef, step) + eff


def allowed(clef, accs, exotic=False):
    out = []
    for s in STEPS:
        L = letter_of(clef, s)
        for a in accs:
            if a == "#" and L not in SHARP_L + ("EB" if exotic else ""):
                continue
            if a == "b" and L not in FLAT_L + ("FC" if exotic else ""):
                continue
            out.append((s, a))
    return out


def universe(clef, exotic=False):
    """Every (step, sign) the pair worksheets may draw: plain, natural, sharp on C D F G A, flat on D E G A B (exotic: also E#, B#, Fb, Cb)."""
    return allowed(clef, ["", "n", "#", "b"], exotic)


def semi_of(clef, note):
    return semis(clef, note[0], note[1])


def other_spelling(clef, note):
    """The one other simple spelling (letter + # / b) of a sharp/flat note, as a name string; None unless exactly one exists."""
    pc = semi_of(clef, note) % 12
    L0 = letter_of(clef, note[0])
    found = []
    for L in LETTERS:
        for a in ("#", "b"):
            if (SEMI[L] + ACC_ST[a]) % 12 == pc and (L, a) != (L0, note[1]):
                found.append(L + a)
    return found[0] if len(found) == 1 and note[1] in ("#", "b") and pc in (1, 3, 6, 8, 10) else None


# ------------------------------------------------------------------ the 12 worksheets
WS_TITLE = {1: "Sharps on the treble staff", 2: "Flats on the treble staff", 3: "Naturals: cancel and carry",
            4: "Sharps, flats and naturals: treble", 5: "Sharps and flats on the bass staff", 6: "Sharps, flats and naturals: bass",
            7: "Draw the note: treble and bass", 8: "Spot the mistake and higher notes", 9: "Count the half steps",
            10: "Enharmonics on the treble staff", 11: "Enharmonics on the bass staff", 12: "Mixed review: both staves"}
WS_SKILL = {1: "Name and draw sharp notes.", 2: "Name and draw flat notes.", 3: "Read signs; carry a sign through the bar.",
            4: "Name and draw all three signs.", 5: "Name and draw sharps and flats in bass clef.",
            6: "Name and draw all three signs in bass clef.", 7: "Draw named notes with their signs on both staves.",
            8: "Check names; find the higher note.", 9: "Count half steps between two notes.",
            10: "Same sound, two names (treble).", 11: "Same sound, two names (bass).", 12: "Names and enharmonics on both staves."}
# clefs drawn on each worksheet page (checked against the drawn staves)
WS_CLEFS = {1: {"treble"}, 2: {"treble"}, 3: {"treble"}, 4: {"treble"}, 5: {"bass"}, 6: {"bass"}, 7: {"treble", "bass"},
            8: {"treble", "bass"}, 9: {"treble", "bass"}, 10: {"treble"}, 11: {"bass"}, 12: {"treble", "bass"}}
CLEF_TAG = {frozenset(["treble"]): "TREBLE CLEF", frozenset(["bass"]): "BASS CLEF", frozenset(["treble", "bass"]): "TREBLE + BASS"}
# signs drawn on each worksheet (notes and printed names together), checked against the drawn pages
WS_SIGNS = {1: {"#"}, 2: {"b"}, 3: {"#", "b", "n"}, 4: {"#", "b", "n"}, 5: {"#", "b"}, 6: {"#", "b", "n"}, 7: {"#", "b", "n"},
            8: {"#", "b", "n"}, 9: {"#", "b", "n"}, 10: {"#", "b", "n"}, 11: {"#", "b", "n"}, 12: {"#", "b", "n"}}


def fill(rng, rowclef, per, kinds):
    """One (step, sign) per cell: kinds[i] is the sign of cell i; clef from the row; no equal step next to or directly above itself."""
    used = {}
    items = []
    for i, k in enumerate(kinds):
        clef = rowclef[i // per]
        opts = [o for o in allowed(clef, [k])
                if not (i > 0 and items[i - 1][0] == o[0]) and not (i >= per and items[i - per][0] == o[0])]
        rng.shuffle(opts)
        opts.sort(key=lambda o: used.get((clef, o), 0))
        pick = opts[0]
        used[(clef, pick)] = used.get((clef, pick), 0) + 1
        items.append(pick)
    return items


def kinds_mix(rng, n, accs):
    for _ in range(2000):
        ks = [accs[i % len(accs)] for i in range(n)]
        rng.shuffle(ks)
        if len(accs) == 1 or all(not (ks[i] == ks[i + 1] == ks[i + 2]) for i in range(n - 2)):
            return ks
    raise RuntimeError("kinds")


def rowclefs(n, per, pattern):
    nrow = (n + per - 1) // per
    return [pattern[r % len(pattern)] for r in range(nrow)]


def part_names(rng, clefpat, accs, n=24, per=COLS):
    rc = rowclefs(n, per, clefpat)
    return fill(rng, rc, per, kinds_mix(rng, n, accs)), rc


def build_pairs(rng, rowclef, mode, n=12):
    """12 pairs of notes. mode 'higher': pitches differ; 'half': the second is 1-4 half steps above the first;
    'same': six pairs sound the same (different spelling) and six do not."""
    for _ in range(40000):
        items, ok = [], True
        diffs = {"half": [1, 1, 1, 1, 2, 2, 2, 3, 3, 4, 1, 2]}.get(mode)
        flags = [True] * 6 + [False] * 6
        rng.shuffle(flags)
        if mode == "same" and any(flags[i] == flags[i + 1] == flags[i + 2] for i in range(n - 2)):
            continue
        if diffs:
            rng.shuffle(diffs)
        for i in range(n):
            clef = rowclef[i // COLS]
            uni = universe(clef, mode == "same")
            a = rng.choice(uni)
            pa = semi_of(clef, a)
            if mode == "half":
                cands = [b for b in uni if semi_of(clef, b) == pa + diffs[i] and b != a]
            elif mode == "higher":
                cands = [b for b in uni if semi_of(clef, b) != pa and abs(b[0] - a[0]) <= 4]
            elif flags[i]:
                cands = [b for b in uni if semi_of(clef, b) == pa and b[0] != a[0]]
            else:
                cands = [b for b in uni if semi_of(clef, b) != pa and (abs(semi_of(clef, b) - pa) <= 2 or abs(semi_of(clef, b) - pa) == 12)
                         and abs(b[0] - a[0]) <= 7]
            if not cands:
                ok = False
                break
            cands = [b for b in cands if not (a[0] == b[0] and b[1] == "" and a[1] != "")]     # no carry-through surprises in comparisons
            if not cands:
                ok = False
                break
            b = rng.choice(cands)
            items.append((a, b))
        if not ok:
            continue
        if len({tuple(x) for x in items}) != n:
            continue
        if mode == "half":
            nat = sum(1 for i, (a, b) in enumerate(items) if a[1] in ("", "n") and b[1] in ("", "n") and semi_of(rowclef[i // COLS], b) - semi_of(rowclef[i // COLS], a) == 1)
            if nat < 2:
                continue
        if mode == "higher":
            if sum(1 for a, b in items if a[0] == b[0]) < 3 or sum(1 for a, b in items if a[0] == b[0]) > 6:
                continue
        if mode == "same":
            ex = sum(1 for i, (a, b) in enumerate(items) if flags[i] and (letter_of(rowclef[i // COLS], a[0]) + a[1] in ("E#", "B#", "Fb", "Cb") or letter_of(rowclef[i // COLS], b[0]) + b[1] in ("E#", "B#", "Fb", "Cb")))
            if ex < 1 or ex > 3:
                continue
            if not any(letter_of(rowclef[i // COLS], a[0]) == letter_of(rowclef[i // COLS], b[0]) for i, (a, b) in enumerate(items) if not flags[i]):
                continue
        return items
    raise RuntimeError("pairs " + mode)


def build_other(rng, rowclef, n=12):
    """12 sharp/flat notes whose one other spelling (the enharmonic partner) is asked for."""
    for _ in range(20000):
        items = []
        for i in range(n):
            clef = rowclef[i // COLS]
            opts = [o for o in allowed(clef, ["#", "b"]) if other_spelling(clef, o)
                    and not (items and items[-1][0] == o[0]) and not (i >= COLS and items[i - COLS][0] == o[0])]
            items.append(rng.choice(opts))
        sh = sum(1 for _, a in items if a == "#")
        pcs = {semi_of(rowclef[i // COLS], it) % 12 for i, it in enumerate(items)}
        if 4 <= sh <= 8 and len(pcs) == 5 and len(set(items)) >= 10:
            return items
    raise RuntimeError("other")


SPOT_N = 18
SPOT_WRONG = 8


def build_spot(rng, rowclef):
    items = fill(rng, rowclef, COLS, kinds_mix(rng, SPOT_N, ["#", "b", "n"]))
    for _ in range(500):
        wrong = set(rng.sample(range(SPOT_N), SPOT_WRONG))
        if sum(1 for i in wrong if items[i][1] == "#") >= 2 and sum(1 for i in wrong if items[i][1] == "b") >= 2 and sum(1 for i in wrong if items[i][1] == "n") >= 2:
            break
    out = []
    for i, (s, a) in enumerate(items):
        clef = rowclef[i // COLS]
        correct = name_str(clef, s, a)
        if i in wrong:
            L = correct[0]
            kind = rng.choice(["letter", "letter", "sign", "sign", "swap"])
            if kind == "letter":
                L = LETTERS[(LETTERS.index(L) + rng.choice([-1, 1])) % 7]
                printed = L + a
            elif kind == "swap" and a in ("#", "b"):
                printed = L + ("b" if a == "#" else "#")
            else:
                printed = L + rng.choice([x for x in ("#", "b", "n", "") if x != a and (x != "" or a != "n")])
                if a == "n" and printed[1:] == "":
                    printed = L + "#"
            if printed == correct:
                printed = L + ("#" if a != "#" else "b")
            out.append((s, a, printed))
        else:
            out.append((s, a, correct))
    return out


def build_cancel(rng):
    """12 one-bar cells of two notes on the same line or space: a sharp or flat, then either a natural sign or no sign (the first sign carries on)."""
    plan = [("#", "n"), ("#", "n"), ("#", "n"), ("b", "n"), ("b", "n"), ("b", "n"), ("#", ""), ("#", ""), ("#", ""), ("b", ""), ("b", ""), ("b", "")]
    for _ in range(5000):
        rng.shuffle(plan)
        if any(plan[i][1] == plan[i + 1][1] == plan[i + 2][1] for i in range(10)):
            continue
        items = []
        for i, (a1, a2) in enumerate(plan):
            opts = [o for o in allowed("treble", [a1]) if not (items and items[-1][0][0] == o[0]) and not (i >= COLS and items[i - COLS][0][0] == o[0])]
            items.append(((rng.choice(opts)[0], a1), None))
            items[-1] = (items[-1][0], (items[-1][0][0], a2))
        if len({it[0][0] for it in items}) >= 8:
            return items
    raise RuntimeError("cancel")


def build_ws(n):
    rng = random.Random(f"acc178-{n}")
    wid = f"W{n}"
    parts = []
    T, B = "treble", "bass"
    if n in (1, 2, 4, 5, 6):
        accs = {1: ["#"], 2: ["b"], 4: ["#", "b", "n"], 5: ["#", "b"], 6: ["#", "b", "n"]}[n]
        clef = B if n in (5, 6) else T
        what = {1: "Each note has a sharp sign.", 2: "Each note has a flat sign.", 4: "The notes have sharp, flat and natural signs.",
                5: "Each note has a sharp or a flat sign.", 6: "The notes have sharp, flat and natural signs."}[n]
        cl = "bass" if clef == B else "treble"
        it, rc = part_names(rng, [clef], accs, 24)
        parts.append(dict(letter="A", kind="name", items=it, rowclef=rc, per=COLS, zone="ans",
                          how=f"Write the note name under each note: the letter, then its sign (for example F[#], B[b] or E[n]). {what} Each box is one bar."))
        it, rc = part_names(rng, [clef], accs, 12)
        parts.append(dict(letter="B", kind="draw", items=it, rowclef=rc, per=COLS, zone="draw",
                          how=f"Draw the note named in each box, in the place the box says, with its sign just before it on the same line or space. "
                              f"Use a whole note or a quarter note. These are {cl} clef staves."))
    elif n == 3:
        rc = [T, T]
        it = fill(rng, rc * 1 + [T] * 0, COLS, kinds_mix(rng, 12, ["#", "b", "n"]))
        parts.append(dict(letter="A", kind="sign", items=it, rowclef=[T, T], per=COLS, zone="ans",
                          how="Which sign comes before each note? Write S for a sharp, F for a flat or N for a natural."))
        parts.append(dict(letter="B", kind="cancel", items=build_cancel(rng), rowclef=[T, T], per=COLS, zone="ans",
                          how="Each bar has two notes on the same line or space. A sign works until the end of its bar, and a natural cancels it. "
                              "Write the name of the second note (the letter and its sign: F[#], B[b] or E[n])."))
    elif n == 7:
        rc = [T, T, T, B, B, B]
        it = fill(rng, rc, 5, kinds_mix(rng, 30, ["#", "b", "n"]))
        parts.append(dict(letter="A", kind="draw", items=it, rowclef=rc, per=5, zone="draw",
                          how="Draw the note named in each box, in the place the box says, with its sign just before it. "
                              "The first three rows are treble clef and the last three rows are bass clef. Use a whole note or a quarter note."))
    elif n == 8:
        rcA = [T, B, T]
        parts.append(dict(letter="A", kind="spot", items=build_spot(rng, rcA), rowclef=rcA, per=COLS, zone="spot",
                          how="A name is printed under each note. If it is right, write OK on the line. If it is wrong, write the correct name (the letter and its sign)."))
        rcB = [B, T]
        parts.append(dict(letter="B", kind="pair", items=build_pairs(rng, rcB, "higher"), rowclef=rcB, per=COLS, zone="ans",
                          how="Each bar has two notes. Which note sounds higher? Write 1 for the first note or 2 for the second. Read the signs: they change the sound."))
    elif n == 9:
        rcA, rcB = [T, T], [B, B]
        parts.append(dict(letter="A", kind="half", items=build_pairs(rng, rcA, "half"), rowclef=rcA, per=COLS, zone="ans",
                          how="Count the half steps going up from the first note to the second note (1, 2, 3 or 4). A sharp raises a note one half step, a flat lowers it one half step. "
                              "E to F and B to C are one half step apart. Treble clef."))
        parts.append(dict(letter="B", kind="half", items=build_pairs(rng, rcB, "half"), rowclef=rcB, per=COLS, zone="ans",
                          how="Count the half steps going up from the first note to the second note (1, 2, 3 or 4). Bass clef."))
    else:  # 10, 11, 12
        if n == 10:
            rcA, rcB = [T, T], [T, T]
        elif n == 11:
            rcA, rcB = [B, B], [B, B]
        else:
            rcA, rcB = [T, B], [B, T]
        if n in (10, 11):
            parts.append(dict(letter="A", kind="same", items=build_pairs(rng, rcA, "same"), rowclef=rcA, per=COLS, zone="ans",
                              how="Do the two notes in each bar sound the same? Write S if they sound the same, D if they sound different. "
                                  "Two names for the same sound are called enharmonic."))
            parts.append(dict(letter="B", kind="other", items=build_other(rng, rcB), rowclef=rcB, per=COLS, zone="ans",
                              how="Write the other name for the same sound (a note with a sharp has a flat name, a note with a flat has a sharp name). Write the letter and its sign."))
        else:
            parts.append(dict(letter="A", kind="name", items=fill(rng, [T, B, T, B], COLS, kinds_mix(rng, 24, ["#", "b", "n"])), rowclef=[T, B, T, B], per=COLS, zone="ans",
                              how="Write the note name under each note: the letter, then its sign. Rows 1 and 3 are treble clef, rows 2 and 4 are bass clef."))
            parts.append(dict(letter="B", kind="other", items=build_other(rng, rcB), rowclef=rcB, per=COLS, zone="ans",
                              how="Write the other name for the same sound (the letter and its sign). The first row is bass clef, the second row is treble clef."))
    return dict(id=wid, n=n, title=WS_TITLE[n], skill=WS_SKILL[n], parts=parts)


def make_all():
    return {n: build_ws(n) for n in range(1, NWS + 1)}


# ------------------------------------------------------------------ notation drawing
def fx(v):
    return f"{v:.2f}"


def g(cp, x, y, size, cls="", fill="#000", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{fx(x)}" y="{fx(y)}" font-family="Bravura" font-size="{fx(size)}" fill="{fill}"{extra}>&#x{cp:X};</text>'


def _adv(fontfile, letters):
    f = TTFont(os.path.join(FONTS, fontfile))
    cm, hm, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    return {ch: hm[cm[ord(ch)]][0] / upm for ch in letters}


LW = {700: _adv("oswald-latin-700-normal.woff2", "ABCDEFG"), 500: _adv("oswald-latin-500-normal.woff2", "ABCDEFG")}
CAP = 0.81          # Oswald cap height / em


def name_geo(cx, y, fs, name, weight=700):
    """Geometry of a drawn note name (letter + Bravura sign): letter x, glyph x/y/size, and ink boxes (letter, sign)."""
    L, a = name[0], name[1:]
    lw = LW[weight][L] * fs
    gs = 1.16 * fs
    gap = 0.14 * fs
    gw = (ACC_W[a] * gs / 4) if a else 0.0
    total = lw + ((gap + gw) if a else 0.0)
    x0 = cx - total / 2
    lbox = (x0, y - CAP * fs, x0 + lw, y)
    out = dict(x0=x0, lw=lw, gs=gs, boxes=[lbox])
    if a:
        yc = y - CAP * fs / 2
        lo, hi = ACC_Y[a]
        gy = yc + (lo + hi) / 2 * gs / 4
        gx = x0 + lw + gap
        out.update(gx=gx, gy=gy)
        out["boxes"].append((gx, gy - hi * gs / 4, gx + gw, gy - lo * gs / 4))
    return out


def name_g(cls, cx, y, fs, name, fill="#000", weight=700, attrs=""):
    geo = name_geo(cx, y, fs, name, weight)
    o = [f'<g class="{cls}" data-name="{name}"{attrs}>',
         f'<text class="nl" x="{fx(geo["x0"])}" y="{fx(y)}" font-family="Oswald" font-weight="{weight}" font-size="{fx(fs)}" fill="{fill}">{name[0]}</text>']
    if name[1:]:
        o.append(g(ACC_GLYPH[name[1:]], geo["gx"], geo["gy"], geo["gs"], "ng", fill))
    o.append("</g>")
    return "".join(o), geo


def stem_len(step, S):
    return max(3.5 * S, abs(step - 4) / 2 * S)


def staff_open(w, h, S, top, ctx, x0=2.0, x1=None, style="display:block"):
    x1 = (w - 2) if x1 is None else x1
    out = [f'<svg class="ns" data-ctx="{ctx}" data-s="{S}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fx(w)} {fx(h)}" '
           f'width="{fx(w)}pt" height="{fx(h)}pt" style="{style}">']
    for k in range(5):
        y = top + k * S
        out.append(f'<line class="sl" x1="{fx(x0)}" y1="{fx(y)}" x2="{fx(x1)}" y2="{fx(y)}" stroke="#000" stroke-width="{fx(0.13 * S)}"/>')
    return out


def clef_svg(clef, S, top, x=3.0):
    y = top + 4 * S - CLEF_STEP[clef] * S / 2
    return g(CLEF_GLYPH[clef], x, y, 4 * S, "clef")


def note_svg(clef, note, cx, S, top, item=None, fill="#000"):
    step, acc = note
    bottom = top + 4 * S
    y = bottom - step * S / 2
    hw = HEAD_W * S
    left = cx - hw / 2
    di = f' data-item="{item}"' if item is not None else ""
    out = [f'<g class="nt"{di}>']
    ext = 0.4 * S
    leds = [e for e in range(-2, step - 1, -2)] if step < 0 else []
    leds += [e for e in range(10, step + 1, 2)] if step > 8 else []
    for e in leds:
        ly = bottom - e * S / 2
        out.append(f'<line class="led" x1="{fx(left - ext)}" y1="{fx(ly)}" x2="{fx(left + hw + ext)}" y2="{fx(ly)}" '
                   f'stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
    if acc:
        right = left - (ext if leds else 0.0) - max(ACC_GAP * S, 2.7)
        out.append(g(ACC_GLYPH[acc], right - ACC_W[acc] * S, y, 4 * S, "acc", fill, f' data-acc="{acc}"'))
    out.append(g(HEAD_GLYPH, left, y, 4 * S, "head", fill))
    sw = 0.13 * S
    L = stem_len(step, S)
    if step < 4:
        sx = left + hw - sw / 2
        out.append(f'<line class="stem" data-dir="up" x1="{fx(sx)}" y1="{fx(y - 0.168 * S)}" x2="{fx(sx)}" y2="{fx(y - 0.168 * S - L)}" '
                   f'stroke="#000" stroke-width="{fx(sw)}"/>')
    else:
        sx = left + sw / 2
        out.append(f'<line class="stem" data-dir="down" x1="{fx(sx)}" y1="{fx(y + 0.168 * S)}" x2="{fx(sx)}" y2="{fx(y + 0.168 * S + L)}" '
                   f'stroke="#000" stroke-width="{fx(sw)}"/>')
    out.append("</g>")
    return "".join(out)


ZONE_H = {"ans": 2.8, "spot": 4.4, "draw": 4.0, "key": 3.2, "none": 0.0, "blank": 0.3}
POS = {1: [0.62], 2: [0.42, 0.78], 3: [0.20, 0.52, 0.84]}


def cell_row_svg(clef, cells, ctx, S=S_WS, w=W, zone="ans", numbers=True, cw=None, topk=TOPK, botk=BOTK, style="display:block"):
    """One staff row. cells: list of dict(num, notes=[(step, sign)], letter/acc/tag (draw, key), printed (spot)). Every cell has its own bar."""
    top = topk * S
    yb = top + 4 * S + botk * S
    h = yb + ZONE_H[zone] * S
    n = len(cells)
    x_start = 3 + 3.0 * S + 6
    out = staff_open(w, h, S, top, ctx, style=style)
    out.append(clef_svg(clef, S, top))
    final = w - 2
    cw_used = (final - x_start) / n
    for k, c in enumerate(cells):
        cl = x_start + k * cw_used
        pos = POS[len(c["notes"])] if c["notes"] else [0.5]
        mid = cl + 0.5 * cw_used
        num = c["num"]
        if zone in ("ans", "spot"):
            zh = 2.6 if zone == "ans" else 4.2
            out.append(f'<rect class="az" x="{fx(mid - 4.4 * S)}" y="{fx(yb + 0.1 * S)}" width="{fx(8.8 * S)}" height="{fx(zh * S)}" fill="#fff"/>')
            ly = yb + (1.9 if zone == "ans" else 3.9) * S
            if zone == "spot":
                gtxt, _ = name_g("pl", mid, yb + 2.35 * S, 2.3 * S, c["printed"], attrs=f' data-item="{num}"')
                out.append(gtxt)
            out.append(f'<line class="al" x1="{fx(mid - 3.8 * S)}" y1="{fx(ly)}" x2="{fx(mid + 3.8 * S)}" y2="{fx(ly)}" '
                       f'stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
        elif zone == "draw":
            gtxt, _ = name_g("dl", mid, yb + 2.3 * S, 2.4 * S, c["letter"] + c["acc"], attrs=f' data-item="{num}" data-side="{c["tag"]}"')
            out.append(gtxt)
            out.append(f'<text class="ds" x="{fx(mid)}" y="{fx(yb + 3.75 * S)}" text-anchor="middle" font-family="Oswald" font-weight="500" '
                       f'font-size="{fx(1.4 * S)}" letter-spacing=".05em">{TAG_TEXT[c["tag"]]}</text>')
        elif zone == "key":
            gtxt, _ = name_g("kl", mid, yb + 2.6 * S, 2.2 * S, c["letter"] + c["acc"], fill=ACC_TXT, attrs=f' data-item="{num}"')
            out.append(gtxt)
        for j, st in enumerate(c["notes"]):
            sub = "" if len(c["notes"]) == 1 else "abc"[j]
            out.append(note_svg(clef, st, cl + pos[j] * cw_used, S, top, item=f"{num}{sub}"))
        if numbers:
            out.append(f'<text class="num" x="{fx(cl + 4)}" y="{fx(1.7 * S)}" font-family="Oswald" font-weight="500" font-size="{fx(1.7 * S)}">{num}</text>')
        bx = cl + cw_used
        sw = 0.16 * S
        if k < n - 1:
            out.append(f'<line class="bar" x1="{fx(bx)}" y1="{fx(top)}" x2="{fx(bx)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(sw)}"/>')
        else:
            out.append(f'<line class="bar" x1="{fx(bx - 0.5 * S)}" y1="{fx(top)}" x2="{fx(bx - 0.5 * S)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(sw)}"/>')
            out.append(f'<line class="barf" x1="{fx(bx - 0.17 * S)}" y1="{fx(top)}" x2="{fx(bx - 0.17 * S)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(0.5 * S)}"/>')
    out.append("</svg>")
    return "".join(out)


def row_svg(clef, notes, ctx, w, S, labels=True, fs=13, topk=TOPK, botk=BOTK, hl=None, style="display:block", xpad=10, names=None, xmin=0.0):
    """A staff with several notes in a row and the name under each (reference pages, examples, cover). No barlines.
    names: label strings (default: letter + the sign drawn)."""
    top = topk * S
    lab_h = (fs + 9) if labels else 0
    h = top + 4 * S + botk * S + lab_h
    out = staff_open(w, h, S, top, ctx, style=style)
    out.append(clef_svg(clef, S, top))
    n = len(notes)
    x_start = 3 + 3.0 * S + xpad
    gap = (w - 6 - x_start) / n
    for i, nt in enumerate(notes):
        cx = x_start + gap * (i + 0.5)
        out.append(note_svg(clef, nt, cx, S, top))
        if labels:
            nm = names[i] if names else name_str(clef, nt[0], nt[1])
            gt, _ = name_g("rl", cx, h - 6, fs, nm, "#000")
            out.append(gt)
    out.append("</svg>")
    return "".join(out)


# ------------------------------------------------------------------ cells from worksheet data
def part_cells(clef_of_row, part):
    kind = part["kind"]
    cells = []
    for i, it in enumerate(part["items"], 1):
        clef = clef_of_row(i - 1)
        if kind in ("name", "sign", "other"):
            cells.append(dict(num=i, notes=[it]))
        elif kind == "draw":
            cells.append(dict(num=i, notes=[], letter=letter_of(clef, it[0]), acc=it[1], tag=tag_of(it[0])))
        elif kind == "spot":
            cells.append(dict(num=i, notes=[(it[0], it[1])], printed=it[2]))
        elif kind == "cancel":
            cells.append(dict(num=i, notes=[it[0], it[1]]))
        else:  # pair, half, same
            cells.append(dict(num=i, notes=list(it)))
    return cells


def part_rows(ws, part, S=S_WS):
    per = part["per"]
    cells = part_cells(lambda i: part["rowclef"][i // per], part)
    out = []
    for r in range(0, len(cells), per):
        out.append(cell_row_svg(part["rowclef"][r // per], cells[r:r + per], f"ws:{ws['id']}:{part['letter']}:{r // per}:{part['zone']}", S, zone=part["zone"]))
    return out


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
svg.ns { position: relative; z-index: 2; margin-bottom: 8pt; }
.top { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.2pt solid #000; padding-bottom: 6pt; }
.h { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .01em; line-height: 1; }
.top .t { font-size: 20pt; }
.top .t small { display: block; font-family: 'Oswald'; font-weight: 300; text-transform: none; font-size: 12pt; letter-spacing: 0; margin-top: 4pt; }
.tag { text-align: right; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag .lv.ak { background: ACCENT; color: #000; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 10.5pt; margin-top: 3pt; }
.name { display: flex; gap: 14pt; align-items: flex-end; font-size: 12pt; margin: 8pt 0 4pt; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.3in; }
.name span.sc { flex: 0 0 .5in; }
.part { font-size: 10.5pt; line-height: 1.28; margin: 7pt 0 3pt; }
.part b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; color: ACCTXT; margin-right: 4pt; }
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
.kc b { font-family: 'Oswald'; font-weight: 700; font-size: 13pt; color: ACCTXT; }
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
.steps b em { font-style: normal; color: ACCTXT; }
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
.lcard { border: 3px solid #000; border-radius: 12px; padding: 16px 14px 8px; background: #fff; width: 430px; }
.lcard .ct { font-family: 'Oswald'; font-weight: 700; font-size: 22px; text-transform: uppercase; line-height: 1.05; margin-bottom: 4px; white-space: nowrap; }
.lcard .ct b { color: ACCTXT; }
.lcard svg { display: block; width: 100%; height: auto; }
""".replace("ACCTXT", ACC_TXT).replace("ACCENT", ACCENT).replace("LIGHT", LIGHT)



EXTRA_CSS = """
.cl3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10pt; margin: 4pt 0 6pt; }
.cl3 .ex { border: 1.3pt solid #000; border-radius: 6pt; padding: 5pt 7pt 3pt; }
.cl3 .ex .rt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; }
.cl3 .ex p { font-size: 9.5pt; line-height: 1.25; margin: 1pt 0 0; }
.cl3 svg.ns { width: 100%; height: auto; margin-bottom: 0; }
.two svg.ns { width: 100%; height: auto; margin-bottom: 0; }
.refrow svg.ns { margin-bottom: 0; }
.stk svg.ns { width: 100%; height: auto; margin-bottom: 0; }
.stk { margin: 2pt 0 4pt; }
.tn p, .tn li { font-size: 10.5pt; line-height: 1.3; margin: 0 0 3pt; }
.tn h2 { margin: 8pt 0 3pt; }
.tn table { font-size: 9pt; margin: 6pt 0 2pt; }
.tn td, .tn th { padding: 2pt 6pt; }
"""


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}{EXTRA_CSS}{SQ_CSS}{COVER_CSS}</style></head><body>{"".join(pages)}</body></html>')


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'*{{box-sizing:border-box}}html,body{{margin:0;background:#fff}}{SQ_CSS}{COVER_CSS}</style></head><body>{body}</body></html>')


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"



ACC_CSS = """
.ac { font-family: 'Bravura'; font-size: 1.16em; font-weight: 400; line-height: 0; position: relative; display: inline-block; vertical-align: baseline; margin-left: .05em; }
.ac.s, .ac.n { top: -.35em; }
.ac.f { top: -.217em; }
.cl4 { display: grid; grid-template-columns: 1fr 1fr; gap: 10pt; margin: 4pt 0 6pt; }
.cl4 .ex { border: 1.3pt solid #000; border-radius: 6pt; padding: 5pt 8pt 4pt; }
.cl4 .ex .rt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; }
.cl4 .ex p { font-size: 10pt; line-height: 1.28; margin: 2pt 0 0; }
.cl4 svg.ns, .two svg.ns { width: 100%; height: auto; margin-bottom: 0; }
.kc b .ac { font-size: 1.1em; }
.three { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12pt; margin-top: 4pt; }
.three table { font-size: 10pt; }
.three td, .three th { padding: 3pt 6pt; }
.three h2 { margin: 6pt 0 3pt; }
.ref .refrow { margin: 2pt 0 4pt; }
.ref .refrow .rt { margin: 4pt 0 0; }
"""
EXTRA_CSS += ACC_CSS


def ac(a):
    cls = {"#": "s", "b": "f", "n": "n"}[a]
    return f'<span class="ac {cls}">&#x{ACC_GLYPH[a]:X};</span>'


def name_html(nm):
    return nm[0] + (ac(nm[1:]) if nm[1:] else "")


def ans_html(a):
    return name_html(a) if re.fullmatch(r"[A-G][#bn]?", a) else escape(a)


def rich(text):
    """Escape text; [#] [b] [n] become the Bravura sign glyphs."""
    t = escape(text)
    return t.replace("[#]", ac("#")).replace("[b]", ac("b")).replace("[n]", ac("n"))


# page numbers
P_COVER, P_TEACH, P_GUIDE, P_REF = 1, 2, 3, 4
P_WS0 = 5
P_KEY0 = P_WS0 + NWS      # 17
NKEY = 3
P_TERMS = P_KEY0 + NKEY   # 20
TOTAL_PAGES = P_TERMS


def ws_page_no(n):
    return P_WS0 + n - 1


KEY_LAYOUT = [[1, 2, 3, 4], [5, 6, 7], [8, 9, 10, 11, 12]]


def key_page_of(n):
    for i, grp in enumerate(KEY_LAYOUT):
        if n in grp:
            return P_KEY0 + i


def ws_tag(ws):
    return CLEF_TAG[frozenset(WS_CLEFS[ws["n"]])]


def ws_page(ws, watermark=False):
    n = ws["n"]
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    body = ""
    for part in ws["parts"]:
        pl = f'<b>Part {part["letter"]}</b>' if len(ws["parts"]) > 1 else '<b>Directions</b>'
        body += f'<div class="part">{pl}{rich(part["how"])}</div><div class="grid">{"".join(part_rows(ws, part))}</div>'
    return (f'<section class="page" data-ws="{ws["id"]}">{wm}'
            f'<div class="top"><div class="h t">Sharps, Flats, Naturals<small>{n}. {escape(ws["title"])}</small></div>'
            f'<div class="tag"><div class="lv">{ws_tag(ws)} · {n}</div><div class="ln">{escape(ws["skill"])}</div></div></div>'
            f'<div class="name">Name<span></span>Date<span class="d"></span>Score<span class="sc"></span></div>{body}'
            f'<div style="flex:1"></div>{foot(COPY, f"Answer key on page {key_page_of(n)} · Page {ws_page_no(n)}")}</section>')


# ------------------------------------------------------------------ answer keys
def cell_clef(part, i):
    return part["rowclef"][i // part["per"]]


def answer_of(part, i, it):
    """Answer text computed from the DATA (the check recomputes every one from the drawn pages)."""
    k, clef = part["kind"], cell_clef(part, i)
    if k == "name":
        return name_str(clef, it[0], it[1])
    if k == "sign":
        return {"#": "S", "b": "F", "n": "N"}[it[1]]
    if k == "cancel":
        ef = effs([it[0], it[1]])
        return name_str(clef, it[1][0], ef[1])
    if k == "spot":
        c = name_str(clef, it[0], it[1])
        return "OK" if it[2] == c else c
    if k == "pair":
        return "1" if semi_of(clef, it[0]) > semi_of(clef, it[1]) else "2"
    if k == "half":
        return str(semi_of(clef, it[1]) - semi_of(clef, it[0]))
    if k == "same":
        return "S" if semi_of(clef, it[0]) == semi_of(clef, it[1]) else "D"
    if k == "other":
        return other_spelling(clef, it)
    raise ValueError(k)


def part_answers(ws, part):
    return [(i + 1, answer_of(part, i, it)) for i, it in enumerate(part["items"])]


KEY_S = 3.9


def key_block(ws):
    wid = ws["id"]
    html = (f'<div class="kb"><div class="kt"><div>Worksheet {ws["n"]}<span> · {escape(ws["title"])}</span></div>'
            f'<span>page {ws_page_no(ws["n"])}</span></div>')
    for part in ws["parts"]:
        multi = len(ws["parts"]) > 1
        if part["kind"] == "draw":
            if multi:
                html += f'<div class="pt">Part {part["letter"]}: the notes to draw, with their names</div>'
            items, per = part["items"], 12 if len(part["items"]) == 12 else 10
            runs, cur = [], []                          # runs of one clef, then equal chunks of at most `per` notes
            for i in range(len(items)):
                if cur and cell_clef(part, i) != cell_clef(part, cur[0]):
                    runs.append(cur)
                    cur = []
                cur.append(i)
            runs.append(cur)
            groups = []
            for run in runs:
                nch = -(-len(run) // per)
                sz = -(-len(run) // nch)
                groups += [run[k:k + sz] for k in range(0, len(run), sz)]
            for gi, idx in enumerate(groups):
                cs = [dict(num=i + 1, notes=[items[i]], letter=letter_of(cell_clef(part, i), items[i][0]), acc=items[i][1]) for i in idx]
                html += cell_row_svg(cell_clef(part, idx[0]), cs, f"kd:{wid}:{part['letter']}:{gi}:key", KEY_S, zone="key")
        else:
            if multi:
                html += f'<div class="pt">Part {part["letter"]}</div>'
            cells = "".join(f'<div class="kc" data-ws="{wid}" data-part="{part["letter"]}" data-item="{i}" data-ans="{a}"><i>{i}</i><b>{ans_html(a)}</b></div>'
                            for i, a in part_answers(ws, part))
            html += f'<div class="kg">{cells}</div>'
    return html + "</div>"


def key_page(i, all_ws):
    blocks = "".join(key_block(all_ws[k]) for k in KEY_LAYOUT[i])
    return (f'<section class="page">'
            f'<div class="top"><div class="h t">Answer Key<small>Sharps, Flats, Naturals</small></div>'
            f'<div class="tag"><div class="lv ak">ANSWER KEY</div><div class="ln">Numbers match the cells, row by row</div></div></div>'
            f'{blocks}<div style="flex:1"></div>{foot(COPY, f"Answer key · Page {P_KEY0 + i}")}</section>')


# ------------------------------------------------------------------ teacher / student / reference pages
def teacher_page(all_ws):
    rows = ""
    for n in range(1, NWS + 1):
        rows += (f"<tr><td>{n}</td><td>{escape(WS_TITLE[n])}</td><td>{escape(WS_SKILL[n])}</td><td>{ws_tag(all_ws[n]).title().replace('+', '+')}</td><td>{ws_page_no(n)}</td></tr>")
    return (f'<section class="page doc tn"><div class="rule"><h1>Teacher Notes</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'{TITLE} · treble and bass clef · grades 4–8</div></div>'
            f'<h2>What this is</h2><p>{NWS} worksheets that teach students to read and name accidentals. A sharp{ac("#")} raises a note one half step, a flat{ac("b")} lowers it one half step, '
            f'and a natural{ac("n")} gives the plain note. Worksheets 1–2 take sharps and flats one at a time on the treble staff, worksheet 3 adds naturals and shows that a sign lasts to the end of its bar, '
            f'worksheet 4 mixes all three on the treble staff, and worksheets 5–6 repeat the work on the bass staff. Worksheets 7–9 draw named notes, catch mistakes, compare notes and count half steps. '
            f'Worksheets 10–12 teach enharmonics: two names for one sound, such as F{ac("#")} and G{ac("b")}. '
            f'Notes are quarter notes with letter names only (no octave numbers), at most one ledger line above or below the staff, and no key signatures or rests.</p>'
            f'<table><tr><th>#</th><th>Worksheet</th><th>Skill</th><th>Clef</th><th>Page</th></tr>{rows}</table>'
            f'<h2>How to use</h2><ul>'
            f'<li><b>Teach it first.</b> The student guide on page {P_GUIDE} shows one note with each sign, a bar that carries a sign through, enharmonic names and two worked examples; '
            f'the reference on page {P_REF} lists every half step from C to C on both staves, the enharmonic pairs and the half-step landmarks.</li>'
            f'<li><b>Practise.</b> Worksheets 1–6 are naming and drawing, 7–9 mix drawing, checking, comparing and counting, 10–12 are enharmonics. Each sheet fits one class period or a homework slot.</li>'
            f'<li><b>Check.</b> The answer keys are on pages {P_KEY0}–{P_TERMS - 1}; the draw-the-note keys show the notes on a staff.</li></ul>'
            f'<h2>Good to know</h2><ul>'
            f'<li>Each box is one bar. A sign is drawn just before its note, on the same line or space, and lasts to the end of that bar for notes on that line or space; a natural cancels it. '
            f'Worksheet 3 Part B practises exactly this.</li>'
            f'<li>Answers are a letter and its sign, such as F{ac("#")}, B{ac("b")} or E{ac("n")}. A natural sign names the plain note (E{ac("n")} sounds the same as E).</li>'
            f'<li>Worksheet 8 prints a name under each note in Part A, and {SPOT_WRONG} of the {SPOT_N} printed names are wrong.</li>'
            f'<li>In worksheets 10 and 11, six of the twelve pairs in Part A sound the same. A few pairs use the spellings E{ac("#")}, F{ac("b")}, B{ac("#")} and C{ac("b")}, which sound like F, E, C and B.</li></ul>'
            f'<p class="small">Supports National Core Arts Standards, Music, Anchor Standard 4 (notation reading) as a fluency skill. '
            f'No songs, lyrics or copyrighted characters are used.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TEACH}")}</section>')


def guide_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    four = row_svg("treble", [(1, ""), (1, "#"), (1, "b"), (1, "n")], "ex:four", 250, 6.0, labels=True, fs=15, topk=STK, botk=STK, xpad=14)
    carry = cell_row_svg("treble", [dict(num=1, notes=[(1, "#"), (1, ""), (1, "n")])], "ex:carry:0:none", 6.0, w=250, zone="none", numbers=False, topk=STK, botk=STK)
    enh = row_svg("treble", [(1, "#"), (2, "b"), (2, "#"), (3, "b")], "ex:enh", 250, 6.0, labels=True, fs=15, topk=STK, botk=STK, xpad=14)
    w1 = row_svg("treble", [(4, "b")], "ex:work1", 250, 6.0, labels=False, topk=STK, botk=STK, xpad=40)
    w2 = row_svg("bass", [(6, "#")], "ex:work2", 250, 6.0, labels=False, topk=STK, botk=STK, xpad=40)
    return (f'<section class="page doc">{wm}<div class="rule"><h1>Sharps, Flats and Naturals</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'A student guide to accidentals: one sign, one note, one half step</div></div>'
            f'<div class="steps"><div><b><em>{ac("#")}</em> Sharp</b>Raises the note one half step (a little higher).</div>'
            f'<div><b><em>{ac("b")}</em> Flat</b>Lowers the note one half step (a little lower).</div>'
            f'<div><b><em>{ac("n")}</em> Natural</b>Gives the plain note, with no sharp or flat.</div>'
            f'<div><b><em>1</em> Place</b>The sign goes just before its note, on the same line or space.</div></div>'
            f'<div class="cl4"><div class="ex"><div class="rt">One note, three signs</div>{four}'
            f'<p>The same F, then F sharp (higher), F flat (lower) and F natural (the plain F again). Say the letter, then the sign.</p></div>'
            f'<div class="ex"><div class="rt">A sign lasts to the end of the bar</div>{carry}'
            f'<p>Note 1 is F{ac("#")}. Note 2 has no sign but is on the same space in the same bar, so it is still F{ac("#")}. Note 3 has a natural, which cancels it: F{ac("n")}.</p></div></div>'
            f'<div class="cl4"><div class="ex"><div class="rt">Two names, one sound</div>{enh}'
            f'<p>F{ac("#")} and G{ac("b")} sound the same, and so do G{ac("#")} and A{ac("b")}. Notes with different names but the same sound are called <b>enharmonic</b>.</p></div>'
            f'<div class="ex"><div class="rt">Half steps</div><p style="font-size:10.5pt;line-height:1.35">A half step is the smallest step on the staff. '
            f'From E to F and from B to C it is one half step. Between the other neighbouring letters (C–D, D–E, F–G, G–A, A–B) it is two half steps, with a sharp or flat note in between. '
            f'A sharp or flat moves a note one half step.</p></div></div>'
            f'<h2>Two worked examples</h2><div class="two">'
            f'<div class="ex"><div class="rt">Name this note (treble clef)</div>{w1}'
            f'<p>1. Count the lines: it is on the middle line, <b>B</b>. 2. The sign is a flat. 3. Say it: <b>B{ac("b")}</b> (B flat).</p></div>'
            f'<div class="ex"><div class="rt">Name this note (bass clef)</div>{w2}'
            f'<p>1. Count the lines: it is on the fourth line, <b>F</b>. 2. The sign is a sharp. 3. Say it: <b>F{ac("#")}</b> (F sharp).</p></div></div>'
            f'<p><b>Watch out:</b> the sign belongs to the note after it. A flat or sharp does not change the letter you read from the line or space; it changes the sound by one half step. '
            f'Some notes have a different name for the same sound, such as E{ac("#")}, which sounds like F.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_GUIDE}")}</section>')


UP_CH = [(-2, ""), (-2, "#"), (-1, ""), (-1, "#"), (0, ""), (1, ""), (1, "#"), (2, ""), (2, "#"), (3, ""), (3, "#"), (4, ""), (5, "")]
DN_CH = [(5, ""), (4, ""), (4, "b"), (3, ""), (3, "b"), (2, ""), (2, "b"), (1, ""), (0, ""), (0, "b"), (-1, ""), (-1, "b"), (-2, "")]
BASS_OFF = 5      # bass C3 is step 3, treble C4 is step -2


def chrom_rows():
    bu = [(s + BASS_OFF, a) for s, a in UP_CH]
    bd = [(s + BASS_OFF, a) for s, a in DN_CH]
    return [("treble", UP_CH, "ref:tu"), ("treble", DN_CH, "ref:td"), ("bass", bu, "ref:bu"), ("bass", bd, "ref:bd")]


ENH_PAIRS = [("C#", "Db"), ("D#", "Eb"), ("F#", "Gb"), ("G#", "Ab"), ("A#", "Bb")]
SURPRISE = [("E#", "F"), ("Fb", "E"), ("B#", "C"), ("Cb", "B")]
LANDMARKS = [("C", "D", 2), ("D", "E", 2), ("E", "F", 1), ("F", "G", 2), ("G", "A", 2), ("A", "B", 2), ("B", "C", 1)]


def ref_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    cap = {"ref:tu": "Treble clef, going up: sharps", "ref:td": "Treble clef, going down: flats",
           "ref:bu": "Bass clef, going up: sharps", "ref:bd": "Bass clef, going down: flats"}
    rows = ""
    for clef, notes, ctx in chrom_rows():
        rows += f'<div class="refrow"><div class="rt">{cap[ctx]}<span>each note is one half step from the one before</span></div>{row_svg(clef, notes, ctx, 540, 4.8, labels=True, fs=12, topk=3.2, botk=3.2, xpad=6)}</div>'
    enh = "".join(f'<tr><td data-e="{a}|{b}">{name_html(a)} = {name_html(b)}</td></tr>' for a, b in ENH_PAIRS)
    sur = "".join(f'<tr><td data-e="{a}|{b}">{name_html(a)} sounds like {name_html(b)}</td></tr>' for a, b in SURPRISE)
    lm = "".join(f'<tr><td data-lm="{a}{b}{n}">{a} to {b}: {n} half step{"s" if n != 1 else ""}</td></tr>' for a, b, n in LANDMARKS)
    return (f'<section class="page doc ref">{wm}<div class="rule"><h1>Accidentals Reference</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'From C up to C and back on the treble and bass staff · the C below the treble staff and the C above the bass staff sit on ledger lines</div></div>'
            f'{rows}<div class="three"><div><h2>Same sound, two names</h2><table><tr><th>Five enharmonic pairs</th></tr>{enh}</table></div>'
            f'<div><h2>Surprise spellings</h2><table><tr><th>Four to know</th></tr>{sur}</table></div>'
            f'<div><h2>Half-step landmarks</h2><table><tr><th>Neighbouring letters</th></tr>{lm}</table></div></div>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_REF}")}</section>')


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
            f'<li>Notes, signs, layouts and answer keys: original work, {BRAND} by {STORE}.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TERMS}")}</section>')


# ------------------------------------------------------------------ cover + preview squares
COVER_CSS = """
.cover .blk { position: absolute; left: 0; right: 0; top: 400px; height: 516px; background: ACCENT; }
.cover .rbn { position: absolute; top: 24px; height: 52px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 34px;
              text-align: center; border-radius: 9px; line-height: 52px; white-space: nowrap; padding: 0 18px; }
.cover .ccard { position: absolute; background: #fff; border: 3px solid #000; border-radius: 14px; padding: 12px 14px 12px; text-align: center; }
.cover .ccard svg { display: block; width: 100%; height: auto; }
.cover .pill { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 26px; padding: 3px 12px 4px;
               border-radius: 6px; white-space: nowrap; line-height: 1.1; letter-spacing: .05em; }
.cover .cap { font-family: 'Oswald'; font-weight: 300; font-size: 24px; text-align: center; line-height: 1.1; white-space: nowrap; margin-top: 2px; }
.cover .eq { position: absolute; font-family: 'Oswald'; font-weight: 700; font-size: 84px; line-height: 1; }
.cover .mock { position: absolute; left: 800px; top: 700px; width: 150px; transform: rotate(3deg); border: 2px solid #000; box-shadow: 5px 5px 0 #000; background: #fff; z-index: 3; }
.cover .mock img { display: block; width: 100%; }
.cover .t1 { position: absolute; top: 90px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 128px; line-height: 1; letter-spacing: .01em; white-space: nowrap; }
.cover .t2 { position: absolute; top: 232px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 100px; line-height: 1; letter-spacing: .01em; white-space: nowrap; }
.cover .t3 { position: absolute; top: 346px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 500; font-size: 40px; line-height: 1; letter-spacing: .06em; white-space: nowrap; color: ACCTXT; }
""".replace("ACCTXT", ACC_TXT).replace("ACCENT", ACCENT)

COVER_ENH = ((1, "#"), (2, "b"))     # F sharp and G flat: one sound, two names


def cover_body(mock_src, all_ws):
    cards = ""
    cw3 = 292
    for i, (nt, word, sub) in enumerate([((1, "#"), "SHARP", "raises it a half step"), ((1, "b"), "FLAT", "lowers it a half step"),
                                         ((1, "n"), "NATURAL", "the plain note")]):
        svg = row_svg("treble", [nt], f"ex:cov-sign-{ACC_NAME[nt[1]]}", 260, 8.4, labels=True, fs=26, topk=STK, botk=STK, xpad=40)
        cards += (f'<div class="ccard chk" style="left:{40 + i * (cw3 + 22)}px;top:424px;width:{cw3}px;height:244px"><span class="pill chk">{word}</span>'
                  f'{svg}<div class="cap chk">{sub}</div></div>')
    enh = ""
    for j, nt in enumerate(COVER_ENH):
        svg = row_svg("treble", [nt], f"ex:cov-enh-{j}", 190, 8.0, labels=True, fs=26, topk=STK, botk=STK, xpad=32)
        enh += f'<div class="ccard chk" style="left:{40 + j * 292}px;top:696px;width:220px;height:204px">{svg}</div>'
    return (f'<div class="sq cover"><div class="blk chk" data-edge="1"></div>'
            f'<div class="rbn chk" style="left:40px;background:#000;color:#fff">NO PREP</div>'
            f'<div class="store chk" style="position:absolute;top:30px;left:0;right:0;margin:0 auto;width:max-content">{BRAND}</div>'
            f'<div class="rbn chk" style="right:40px;background:{ACCENT};color:#fff;border:3px solid #000;line-height:46px">ANSWER KEYS</div>'
            f'<div class="t1 chk">SHARPS, FLATS</div><div class="t2 chk">&amp; NATURALS</div><div class="t3 chk">NOTE NAMING WORKSHEETS</div>'
            f'{cards}{enh}'
            f'<div class="eq chk" style="left:270px;top:752px;width:54px;text-align:center;color:#fff">=</div>'
            f'<div class="cap chk" style="position:absolute;left:566px;top:730px;width:200px;text-align:left;font-size:34px;font-weight:700;font-family:Oswald;color:#fff;line-height:1.15">SAME SOUND,<br>TWO NAMES</div>'
            f'<img class="mock" src="{mock_src}">'
            f'<div class="band chk" data-edge="1">GRADES 4–8 <em>·</em> {NWS} WORKSHEETS <em>·</em> {TOTAL_PAGES} PAGES</div></div>')


INSIDE_ITEMS = [f"{NWS} worksheets: sharps, flats and naturals on the treble staff, the bass staff and both together",
                "Name notes, draw notes, carry a sign through the bar, spot the mistake, higher note, count half steps",
                "Enharmonics: same sound, two names (treble, bass and mixed review)",
                "Student guide with worked examples", "Reference: every half step from C to C on both staves", "Teacher notes",
                "Answer keys for every worksheet", "Terms of use and rating page"]


def cover_page(mock_src, all_ws):
    inside = "".join(f"<li>{x}</li>" for x in INSIDE_ITEMS)
    return (f'<section class="page pcover"><div class="sqwrap">{cover_body(mock_src, all_ws)}</div>'
            f'<div class="inside"><h3>Inside · {TOTAL_PAGES} pages</h3><ul>{inside}</ul></div></section>')


def shot(src, width, label=""):
    lab = f'<div class="lbl chk">{label}</div>' if label else ""
    return f'<div style="width:{width}px"><div class="shot chk"><img src="{src}"></div>{lab}</div>'


def preview_square_1(img):
    picks = [3, 7, 10]
    shots = "".join(shot(img[i], 284, f"{n} · {WS_TITLE[n].split(':')[0]}") for i, n in enumerate(picks))
    lv = [f'<div><b style="font-weight:700">{n}</b> · {escape(WS_TITLE[n])}</div>' for n in range(1, NWS + 1)]
    half = NWS // 2
    cols = (f'<div style="display:grid;grid-template-columns:auto auto;column-gap:30px;font-family:Oswald;font-weight:300;font-size:22px;line-height:1.3;white-space:nowrap">'
            f'<div>{"".join(lv[:half])}</div><div>{"".join(lv[half:])}</div></div>')
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:24px">{NWS} accidental worksheets</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:10px">Real student pages: sharps, flats, naturals and enharmonics</div>'
        f'<div style="display:flex;gap:38px;margin-top:26px">{shots}</div>'
        f'<div class="chk" style="margin-top:26px">{cols}</div>'
        f'<div class="band chk" data-edge="1">{NWS} worksheets <em>·</em> {TOTAL_PAGES} pages <em>·</em> grades 4–8</div></div>')


def preview_square_2(img):
    pair = "".join(shot(img[i], 430, lab) for i, lab in ((0, "Half-step reference"), (1, "Student guide")))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:24px">Two pages to keep handy</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:10px">One sign, one half step: treble and bass side by side</div>'
        f'<div style="display:flex;gap:56px;margin-top:30px">{pair}</div>'
        f'<div class="band chk" data-edge="1">Teacher notes <em>·</em> reference <em>·</em> answer keys</div></div>')


SAMPLE_WS = [1, 3, 5, 8, 9, 10]


def sample_svgs(all_ws, n, S=5.0, w=410.0):
    ws = all_ws[n]
    wid = ws["id"]
    out = ""
    for pi, part in enumerate(ws["parts"][:2]):
        cells = part_cells(lambda i, part=part: part["rowclef"][i // part["per"]], part)[:4]
        clef = part["rowclef"][0]
        if part["kind"] == "draw":
            cells = [dict(num=c["num"], notes=[part["items"][k]], letter=c["letter"], acc=c["acc"]) for k, c in enumerate(cells)]
            out += cell_row_svg(clef, cells, f"sm:{wid}:{pi}:0:key", S, w=w, zone="key", numbers=False)
        else:
            out += cell_row_svg(clef, cells, f"sm:{wid}:{pi}:0:none", S, w=w, zone="none", numbers=False)
    return out


# shorter card headings so every heading fits inside its card with padding (--check measures this)
PV_TITLE = {5: "Sharps and flats: bass staff", 8: "Spot the mistake; higher notes"}


def preview_square_3(all_ws):
    cards = []
    for n in SAMPLE_WS:
        cards.append(f'<div class="lcard chk"><div class="ct"><span class="chk"><b>{n}</b> · {escape(PV_TITLE.get(n, WS_TITLE[n]))}</span></div>{sample_svgs(all_ws, n)}</div>')
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:62px;margin-top:20px">{len(SAMPLE_WS)} of the {NWS} worksheets</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:8px">A bar from each part: signs, carry-through, half steps, enharmonics</div>'
        f'<div style="display:grid;grid-template-columns:430px 430px;gap:30px 20px;margin-top:26px;justify-content:center">{"".join(cards)}</div>'
        f'<div class="band chk" data-edge="1">Treble <em>·</em> bass <em>·</em> keys included</div></div>')


# ------------------------------------------------------------------ pages + listing files
def full_pages(all_ws):
    pages = [cover_page("mock.png", all_ws), teacher_page(all_ws), guide_page(), ref_page()]
    pages += [ws_page(all_ws[n]) for n in range(1, NWS + 1)]
    pages += [key_page(i, all_ws) for i in range(NKEY)]
    pages.append(terms_page())
    return pages


PREVIEW_PICKS = [("r", 0), ("w", 3), ("w", 7), ("w", 10)]


def preview_pages(all_ws):
    return [ref_page(True) if k == "r" else ws_page(all_ws[n], True) for k, n in PREVIEW_PICKS]


PAGE_LIST = [
    ("Cover", 1),
    ("Teacher notes with a worksheet guide", 1),
    ("Student guide: sharps, flats, naturals and enharmonics, with worked examples", 1),
    ("Reference: every half step from C to C on the treble and bass staff, enharmonic pairs, half-step landmarks", 1),
    ("Worksheets 1–6: name and draw sharps, flats and naturals on the treble and bass staff", 6),
    ("Worksheets 7–9: draw the note, spot the mistake, higher note, count the half steps", 3),
    ("Worksheets 10–12: enharmonics (same sound, two names) and mixed review", 3),
    ("Answer keys (draw-the-note keys show the notes)", NKEY),
    ("Terms of use, credits and rating page", 1),
]
assert sum(n for _, n in PAGE_LIST) == TOTAL_PAGES


def desc_text():
    ladder = "  ".join(f"{n}. {WS_TITLE[n]}" for n in range(1, NWS + 1))
    included = "\n".join(f"• {lab} ({n} page{'s' if n != 1 else ''})" for lab, n in PAGE_LIST)
    return f"""Your students can name every white-key note, then a sharp or flat turns them upside down? These accidentals worksheets teach what a sharp, a flat and a natural do, how a sign lasts through the bar, and how one sound can have two names (F sharp and G flat). Sharps, Flats and Naturals Note Naming Worksheets has {NWS} print-and-go worksheets on the treble and bass staff: students name notes, draw notes, carry a sign through the bar, spot mistakes, find the higher note, count half steps and match enharmonic names. Low-prep note naming practice for general music, band, orchestra and chorus, grades 4–8.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
{included}

THE {NWS} WORKSHEETS
{ladder}

HOW IT WORKS
Teach the three signs with the student guide (one note with each sign, a bar that carries a sign through, enharmonic names), hand out a worksheet, and check with the answer key. Each page has a name and date line and is built for one class period, a bell ringer, homework or a sub plan. The reference page shows every half step from C to C on both staves, five enharmonic pairs, four surprise spellings and the half-step landmarks.

GOOD TO KNOW
• A sharp raises a note one half step, a flat lowers it one half step and a natural gives the plain note.
• Each box is one bar: a sign lasts to the end of its bar for notes on the same line or space, and a natural cancels it.
• At most one ledger line above or below the staff. Letter names only (no octave numbers). All notes are quarter notes, with no key signatures or rests, so each page stays about one skill.
• Draw-the-note answer keys show the notes on a staff. Print in black and white.
• Students should already know the note names on the treble and bass staff. No songs, lyrics or copyrighted characters."""


def upload_md():
    included = "\n".join(f"• {lab} ({n} page{'s' if n != 1 else ''})" for lab, n in PAGE_LIST)
    return f"""# UPLOAD: {TITLE} (TpT 178)

These fields follow the order of TpT's "Add a resource" form. Evergreen item: list any time. Follow-on to note naming (the live Note Naming Speed Drills, 043, and Level 2, 164) and to the note reading worksheets (168, 177).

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

5, 6, 7, 8 (the form takes at most four; the cover and description say grades 4–8)

## 4. Subjects

- Music
- Instrumental Music

## 5. Resource type (tags)

- Worksheets
- Printables
- Activities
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
        "subjects": ["Music", "Instrumental Music"],
        "tags": ["Worksheets", "Printables", "Activities", "Homework"],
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


def build():
    os.makedirs(BUILD, exist_ok=True)
    for fn in os.listdir(BUILD):                      # no cached rasters: everything below is rebuilt from the current ACCENT
        if fn.endswith((".png", ".pdf", ".html")):
            os.remove(os.path.join(BUILD, fn))
    all_ws = make_all()
    full = write("resource.html", html_doc(full_pages(all_ws), TITLE))
    prev = write("preview.html", html_doc(preview_pages(all_ws), "Preview"))
    extra = write("extra.html", html_doc([guide_page(True)], "Extra"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}, {"html": extra, "pdf": os.path.join(BUILD, "extra.pdf")}])
    for i in range(1, 5):
        subprocess.run(["pdftoppm", "-png", "-r", "150", "-f", str(i), "-l", str(i), "-singlefile", PREVIEW_PDF, os.path.join(BUILD, f"pv{i}")], check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "150", "-singlefile", os.path.join(BUILD, "extra.pdf"), os.path.join(BUILD, "pvx")], check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(ws_page_no(4)), "-l", str(ws_page_no(4)), "-singlefile", PDF,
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





# ------------------------------------------------------------------ checks
NUM = r"(-?[\d.]+)"
RX_SVG = re.compile(r'<svg class="ns" data-ctx="([^"]*)" data-s="([\d.]+)"[^>]*viewBox="0 0 ([\d.]+) ([\d.]+)"[^>]*>(.*?)</svg>', re.S)
RX_SL = re.compile(rf'<line class="sl" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_CLEF = re.compile(rf'<text class="clef" x="{NUM}" y="{NUM}" font-family="Bravura" font-size="{NUM}"[^>]*>&#x([0-9A-F]+);</text>')
RX_NT = re.compile(r'<g class="nt"(?: data-item="(\w+)")?>(.*?)</g>', re.S)
RX_LED = re.compile(rf'<line class="led" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_HEAD = re.compile(rf'<text class="head" x="{NUM}" y="{NUM}" font-family="Bravura" font-size="{NUM}"[^>]*>&#x([0-9A-F]+);</text>')
RX_ACC = re.compile(rf'<text class="acc" x="{NUM}" y="{NUM}" font-family="Bravura" font-size="{NUM}" fill="[^"]*" data-acc="([#bn])">&#x([0-9A-F]+);</text>')
RX_STEM = re.compile(rf'<line class="stem" data-dir="(up|down)" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_BAR = re.compile(rf'<line class="bar" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_BARF = re.compile(rf'<line class="barf" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_NUMT = re.compile(rf'<text class="num" x="{NUM}" y="{NUM}"[^>]*font-size="{NUM}">(\d+)</text>')
RX_AL = re.compile(rf'<line class="al" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_AZ = re.compile(rf'<rect class="az" x="{NUM}" y="{NUM}" width="{NUM}" height="{NUM}" fill="#fff"/>')
RX_LAB = re.compile(r'<g class="(pl|dl|kl|rl)" data-name="([A-G][#bn]?)"(?: data-item="(\d+)")?(?: data-side="(\w+)")?>(.*?)</g>', re.S)
RX_NL = re.compile(rf'<text class="nl" x="{NUM}" y="{NUM}" font-family="Oswald" font-weight="(\d+)" font-size="{NUM}" fill="[^"]*">([A-G])</text>')
RX_NG = re.compile(rf'<text class="ng" x="{NUM}" y="{NUM}" font-family="Bravura" font-size="{NUM}" fill="[^"]*">&#x([0-9A-F]+);</text>')
RX_DS = re.compile(r'<text class="ds" x="' + NUM + '" y="' + NUM + r'"[^>]*font-size="' + NUM + r'"[^>]*>([A-Z ]+)</text>')

LINE_LETTERS = {"treble": "EGBDF", "bass": "GBDFA"}      # bottom to top
SPACE_LETTERS = {"treble": "FACE", "bass": "ACEG"}
ANCHOR = {"treble": ("G", 4), "bass": ("F", 3)}           # G clef -> G4, F clef -> F3
WANT_ANCHOR_STEP = {"treble": 2, "bass": 6}


def overlap(a, b, pad=0.0):
    return not (a[2] + pad <= b[0] or b[2] + pad <= a[0] or a[3] + pad <= b[1] or b[3] + pad <= a[1])


def anchor_dn(clef, step):
    letter, octave = ANCHOR[clef]
    return octave * 7 + LETTERS.index(letter) + (step - WANT_ANCHOR_STEP[clef])


def anchor_dn_from_clef(clef, off):
    letter, octave = ANCHOR[clef]
    return octave * 7 + LETTERS.index(letter) + off


def sem_dn(dn, eff):
    return (dn // 7) * 12 + SEMI[LETTERS[dn % 7]] + ACC_ST[eff]


def acc_box(ax, ay, S, acc):
    lo, hi = ACC_Y[acc]
    return (ax, ay - hi * S, ax + ACC_W[acc] * S, ay - lo * S)


def txt_box(x, y, fs, text):
    wd = 0.6 * fs * len(text)
    return (x - wd / 2, y - 0.8 * fs, x + wd / 2, y + 0.2 * fs)


def parse_label(m, ctx):
    """One drawn name (letter + Bravura sign). Returns (label dict, boxes, errors) recomputed from the drawn geometry."""
    cls, name, item, side, inner = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
    errs = []
    nl, ng = RX_NL.search(inner), RX_NG.search(inner)
    if not nl or nl.group(5) != name[0]:
        return None, [], [f"{ctx}: label {name}: letter text missing or different"]
    lx, ly, wt, fs = float(nl.group(1)), float(nl.group(2)), int(nl.group(3)), float(nl.group(4))
    boxes = [(lx, ly - CAP * fs, lx + LW[wt][name[0]] * fs, ly)]
    drawn_acc = ""
    if ng:
        gx, gy, gs, cp = float(ng.group(1)), float(ng.group(2)), float(ng.group(3)), int(ng.group(4), 16)
        drawn_acc = GLYPH_ACC.get(cp, "?")
        if drawn_acc == "?":
            errs.append(f"{ctx}: label {name}: unknown sign glyph")
        else:
            boxes.append(acc_box(gx, gy, gs / 4, drawn_acc))
            if gx < boxes[0][2] + 0.4:
                errs.append(f"{ctx}: label {name}: sign touches its letter")
    if drawn_acc != name[1:]:
        errs.append(f"{ctx}: label says {name} but draws sign '{drawn_acc}'")
    return dict(cls=cls, name=name, item=int(item) if item else None, side=side, boxes=boxes), boxes, errs


def parse_notes(svg_body, S, w, h, ctx):
    """Parse one rendered staff. Returns (notes, labels, errors, geo); every letter, octave and sign is recomputed from drawn geometry only."""
    errs = []
    lines = [float(m.group(2)) for m in RX_SL.finditer(svg_body)]
    if len(lines) != 5:
        return [], [], [f"{ctx}: {len(lines)} staff lines"], {}
    if any(abs((lines[i + 1] - lines[i]) - S) > 0.02 for i in range(4)):
        errs.append(f"{ctx}: staff line spacing is not {S}")
    bottom, top = max(lines), min(lines)
    cm = RX_CLEF.search(svg_body)
    if not cm:
        return [], [], [f"{ctx}: no clef"], {}
    clef = GLYPH_CLEF.get(int(cm.group(4), 16))
    if clef is None:
        return [], [], [f"{ctx}: unknown clef glyph"], {}
    cx0, cy = float(cm.group(1)), float(cm.group(2))
    anchor_step = round((bottom - cy) / (S / 2))
    if abs((bottom - cy) / (S / 2) - anchor_step) > 0.02 or anchor_step != WANT_ANCHOR_STEP[clef]:
        errs.append(f"{ctx}: {clef} clef is drawn on step {(bottom - cy) / (S / 2):.2f}, must be {WANT_ANCHOR_STEP[clef]}")
    clef_box = (cx0, cy - CLEF_UP[clef] * 4 * S / 1000, cx0 + CLEF_W[clef] * 4 * S / 1000, cy + CLEF_DN[clef] * 4 * S / 1000)
    if clef_box[1] < 0 or clef_box[3] > h or clef_box[0] < 0:
        errs.append(f"{ctx}: clef clipped by the drawing edge")
    parts = ctx.split(":")
    kind, zone = parts[0], parts[-1]
    cell_row = kind in ("ws", "kd") or ctx.startswith("ex:carry")
    want_nums = kind in ("ws", "kd")
    bars = sorted(float(m.group(1)) for m in RX_BAR.finditer(svg_body))
    barf = [float(m.group(1)) for m in RX_BARF.finditer(svg_body)]
    nums = [(float(m.group(1)), float(m.group(2)), float(m.group(3)), int(m.group(4))) for m in RX_NUMT.finditer(svg_body)]
    labs, labbox = [], []
    for m in RX_LAB.finditer(svg_body):
        lab, bxs, e = parse_label(m, ctx)
        errs += e
        if lab:
            labs.append(lab)
            labbox += [(lab["cls"], b) for b in bxs]
    for m in RX_DS.finditer(svg_body):
        labbox.append(("ds", txt_box(float(m.group(1)), float(m.group(2)), float(m.group(3)), m.group(4))))
    als = [tuple(float(m.group(i)) for i in range(1, 5)) for m in RX_AL.finditer(svg_body)]
    azs = [tuple(float(m.group(i)) for i in range(1, 5)) for m in RX_AZ.finditer(svg_body)]
    ncell = len(bars)
    if cell_row:
        if len(barf) != 1 or ncell < 1 or (want_nums and len(nums) != ncell) or (not want_nums and nums):
            errs.append(f"{ctx}: bars/final bar/numbers mismatch ({len(bars)}/{len(barf)}/{len(nums)})")
        if zone in ("ans", "spot") and (len(als) != ncell or len(azs) != ncell):
            errs.append(f"{ctx}: {len(als)} answer lines, {len(azs)} answer zones for {ncell} cells")
        if zone == "spot" and sum(1 for L in labs if L["cls"] == "pl") != ncell:
            errs.append(f"{ctx}: printed names missing")
        if zone == "draw" and (sum(1 for L in labs if L["cls"] == "dl") != ncell or len(RX_DS.findall(svg_body)) != ncell):
            errs.append(f"{ctx}: draw labels missing")
        if zone == "key" and sum(1 for L in labs if L["cls"] == "kl") != ncell:
            errs.append(f"{ctx}: key labels missing")
    notes = []
    nts = list(RX_NT.finditer(svg_body))
    if cell_row and zone in ("draw", "blank") and nts:
        errs.append(f"{ctx}: the empty student staff already contains notes")
    base = nums[0][3] if nums else 1
    notebox = []
    cellboxes = {}
    for nt in nts:
        b = nt.group(2)
        item = nt.group(1) or ""
        hm = RX_HEAD.search(b)
        if int(hm.group(4), 16) != HEAD_GLYPH:
            errs.append(f"{ctx}: notehead is not the filled quarter-note head")
        hx, hy = float(hm.group(1)), float(hm.group(2))
        if abs(float(hm.group(3)) - 4 * S) > 0.01:
            errs.append(f"{ctx}: notehead size")
        offf = (cy - hy) / (S / 2)
        if abs(offf - round(offf)) > 0.02:
            errs.append(f"{ctx}: notehead off the grid ({offf})")
        off = round(offf)
        dn = anchor_dn_from_clef(clef, off)
        letter = LETTERS[dn % 7]
        step = round((bottom - hy) / (S / 2))
        if 0 <= step <= 8:
            want = LINE_LETTERS[clef][step // 2] if step % 2 == 0 else SPACE_LETTERS[clef][step // 2]
            if want != letter:
                errs.append(f"{ctx}: staff-position strings say {want}, geometry says {letter}")
        hw = HEAD_W * S
        head_box = (hx, hy - 0.5 * S, hx + hw, hy + 0.5 * S)
        need = set(range(-2, step - 1, -2)) if step < 0 else set()
        if step > 8:
            need |= set(range(10, step + 1, 2))
        got, led_boxes = [], []
        for lm in RX_LED.finditer(b):
            x1, y1, x2, y2 = (float(lm.group(i)) for i in range(1, 5))
            if abs(y1 - y2) > 0.01:
                errs.append(f"{ctx}: tilted ledger line")
            if not (x1 <= hx - 0.2 * S and x2 >= hx + hw + 0.2 * S):
                errs.append(f"{ctx}: ledger line does not cover the notehead")
            if x2 - x1 > hw + 1.0 * S:
                errs.append(f"{ctx}: ledger line too long")
            if abs((x1 + x2) / 2 - (hx + hw / 2)) > 0.05:
                errs.append(f"{ctx}: ledger line not centred on its notehead")
            e = (bottom - y1) / (S / 2)
            got.append(round(e))
            if abs(e - round(e)) > 0.02:
                errs.append(f"{ctx}: ledger line off grid")
            led_boxes.append((x1, y1 - 0.08 * S, x2, y1 + 0.08 * S))
            if y1 < 0 or y1 > h:
                errs.append(f"{ctx}: ledger line outside the drawing")
        if sorted(got) != sorted(need):
            errs.append(f"{ctx}: ledger lines {sorted(got)} but note at step {step} needs {sorted(need)}")
        boxes = [head_box] + led_boxes
        acc = ""
        am = RX_ACC.search(b)
        if am:
            ax, ay, afs, adata, acp = float(am.group(1)), float(am.group(2)), float(am.group(3)), am.group(4), int(am.group(5), 16)
            acc = GLYPH_ACC.get(acp, "?")
            if acc != adata:
                errs.append(f"{ctx}: sign glyph U+{acp:X} does not match its data-acc {adata}")
            if acc == "?":
                errs.append(f"{ctx}: unknown sign glyph")
                acc = ""
            else:
                if abs(ay - hy) > 0.01:
                    errs.append(f"{ctx}: sign is not on the same line/space as its notehead")
                if abs(afs - 4 * S) > 0.01:
                    errs.append(f"{ctx}: sign size")
                ab = acc_box(ax, ay, S, acc)
                if ab[2] > hx - ACC_PAD + 1e-6:
                    errs.append(f"{ctx}: sign {acc} is closer than {ACC_PAD}pt to its notehead (or right of it)")
                for lb in led_boxes:
                    if overlap(ab, lb, ACC_PAD):
                        errs.append(f"{ctx}: sign {acc} is closer than {ACC_PAD}pt to its ledger line")
                if ab[1] < 0 or ab[3] > h or ab[0] < 0:
                    errs.append(f"{ctx}: sign clipped by the drawing edge")
                boxes.append(ab)
        sm = RX_STEM.search(b)
        if not sm:
            errs.append(f"{ctx}: note has no stem")
        else:
            d, x1, y1, x2, y2 = sm.group(1), *(float(sm.group(i)) for i in range(2, 6))
            want_dir = "up" if step < 4 else "down"
            if d != want_dir:
                errs.append(f"{ctx}: stem {d} at step {step}, should be {want_dir}")
            if abs(x1 - x2) > 0.01:
                errs.append(f"{ctx}: stem not vertical")
            mid_y = bottom - 4 * (S / 2)
            if d == "up":
                if not abs(x1 - (hx + hw)) <= 0.13 * S:
                    errs.append(f"{ctx}: up-stem not on the right edge of the head")
                length = y1 - y2
                if abs(y1 - (hy - 0.168 * S)) > 0.05:
                    errs.append(f"{ctx}: up-stem does not start at the head")
                if y2 > mid_y + 0.05:
                    errs.append(f"{ctx}: up-stem does not reach the middle line")
            else:
                if not abs(x1 - hx) <= 0.13 * S:
                    errs.append(f"{ctx}: down-stem not on the left edge of the head")
                length = y2 - y1
                if abs(y1 - (hy + 0.168 * S)) > 0.05:
                    errs.append(f"{ctx}: down-stem does not start at the head")
                if y2 < mid_y - 0.05:
                    errs.append(f"{ctx}: down-stem does not reach the middle line")
            if length < 3.5 * S - 0.05:
                errs.append(f"{ctx}: stem shorter than 3.5 spaces")
            if min(y1, y2) < 0 or max(y1, y2) > h:
                errs.append(f"{ctx}: stem leaves the drawing")
            boxes.append((min(x1, x2) - 0.07 * S, min(y1, y2), max(x1, x2) + 0.07 * S, max(y1, y2)))
        if hy - 0.6 * S < 0 or hy + 0.6 * S > h:
            errs.append(f"{ctx}: notehead clipped by the drawing edge")
        notebox += boxes
        if cell_row and item:
            cnum = int(re.match(r"\d+", item).group())
            cellboxes.setdefault(cnum, []).append((item, boxes))
            k = cnum - base
            if not 0 <= k < ncell:
                errs.append(f"{ctx}: item {item} beyond the cells")
            else:
                left_bar = (bars[k - 1] if k > 0 else clef_box[2])
                right_bar = bars[k]
                for bx in boxes:
                    if bx[2] > right_bar - PAD_PT:
                        errs.append(f"{ctx}: item {item} runs into (or is within {PAD_PT}pt of) the barline after it")
                    if bx[0] < left_bar + PAD_PT:
                        errs.append(f"{ctx}: item {item} is within {PAD_PT}pt of the barline or clef before it")
                if zone in ("ans", "spot") and k < len(als):
                    a, z = als[k], azs[k]
                    zb = (z[0], z[1], z[0] + z[2], z[1] + z[3])
                    for bx in boxes:
                        if overlap(zb, bx):
                            errs.append(f"{ctx}: answer zone {item} overlaps notation")
                    if not (zb[0] <= a[0] and zb[2] >= a[2] and zb[1] <= a[1] <= zb[3]):
                        errs.append(f"{ctx}: answer zone {item} does not cover its answer line")
                    if zb[3] > h + 0.01:
                        errs.append(f"{ctx}: answer zone {item} outside the drawing")
        notes.append({"clef": clef, "step": step, "letter": letter, "dn": dn, "acc": acc, "item": item, "nled": len(got), "hy": hy, "hx": hx, "boxes": boxes})
    for cnum, lst in cellboxes.items():          # signs and notes of different notes in one bar keep clear of each other
        for i in range(len(lst)):
            for j in range(i + 1, len(lst)):
                if any(overlap(a, c, PAD_PT) for a in lst[i][1] for c in lst[j][1]):
                    errs.append(f"{ctx}: notes {lst[i][0]} and {lst[j][0]} (with their signs) are closer than {PAD_PT}pt")
    glyphs = list(notebox) + [clef_box] + [(bx - 0.08 * S, top, bx + 0.08 * S, top + 4 * S) for bx in bars] + [(bx - 0.25 * S, top, bx + 0.25 * S, top + 4 * S) for bx in barf]
    for nx, ny, nfs, nval in nums:
        nb = (nx, ny - nfs * 0.8, nx + 0.62 * nfs * len(str(nval)), ny)
        for gx in glyphs:
            if overlap(nb, gx, PAD_PT):
                errs.append(f"{ctx}: cell number {nval} is closer than {PAD_PT}pt to a note, sign, clef or barline")
                break
    for lk, lb in labbox:
        for gx in notebox + [clef_box]:
            if overlap(lb, gx, PAD_PT):
                errs.append(f"{ctx}: label ({lk}) closer than {PAD_PT}pt to notation")
                break
        if lb[0] < 0 or lb[2] > w or lb[3] > h + 0.5:
            errs.append(f"{ctx}: label ({lk}) leaves the drawing")
    return notes, labs, errs, dict(h=h, S=S, boxes=notebox, w=w, top=top, bottom=bottom, clef=clef)


def verify_geometry_files(names):
    errs, nn = [], 0
    for fn in names:
        p = os.path.join(BUILD, fn)
        if not os.path.exists(p):
            errs.append(f"build/{fn} missing")
            continue
        for pm in RX_SVG.finditer(open(p).read()):
            ctx, S, w, h, body = pm.group(1), float(pm.group(2)), float(pm.group(3)), float(pm.group(4)), pm.group(5)
            notes, labs, e, geo = parse_notes(body, S, w, h, ctx)
            errs += e
            nn += len(notes)
            check_labels(f"{fn} {ctx}", notes, labs, errs)
    return errs, nn


def check_labels(ctx, notes, labs, errs):
    rl = [L for L in labs if L["cls"] == "rl"]
    if rl and (len(rl) != len(notes) or any(L["name"] != n_["letter"] + n_["acc"] for L, n_ in zip(rl, notes))):
        errs.append(f"{ctx}: labels disagree with geometry")


def partners(letter, acc, pc):
    """All simple spellings (letter + # or b) other than the drawn one that sound the same pitch class."""
    return [L + a for L in LETTERS for a in ("#", "b") if (SEMI[L] + ACC_ST[a]) % 12 == pc and L + a != letter + acc]


def verify_html():
    errs = []
    path = os.path.join(BUILD, "resource.html")
    if not os.path.exists(path):
        return ["build/resource.html missing: run gen.py first"], 0, 0, {}
    html = open(path).read()
    pages = html.split('<section class="page')[1:]
    if len(pages) != TOTAL_PAGES:
        errs.append(f"resource.html has {len(pages)} pages, expected {TOTAL_PAGES}")
    all_ws = make_all()
    obs = {}        # (wid, part, item number) -> {sub: note, lab_<cls>: label}
    clefs_on, signs_on = {}, {}
    kd = {}
    nnotes = 0
    ledmax = {"above": 0, "below": 0}
    ex = {}
    ref = {}
    ref_pages = pages[P_REF - 1] if len(pages) >= P_REF else ""
    for pm in RX_SVG.finditer(html):
        ctx, S, w, h, body = pm.group(1), float(pm.group(2)), float(pm.group(3)), float(pm.group(4)), pm.group(5)
        notes, labs, e, geo = parse_notes(body, S, w, h, ctx)
        errs += e
        nnotes += len(notes)
        kind = ctx.split(":")[0]
        check_labels(ctx, notes, labs, errs)
        for n_ in notes:
            if n_["letter"] != LETTERS[anchor_dn(n_["clef"], n_["step"]) % 7] or n_["dn"] != anchor_dn(n_["clef"], n_["step"]):
                errs.append(f"{ctx}: anchor naming disagrees")
        if kind == "ws":
            _, wid, pl, row, zone = ctx.split(":")
            clefs_on.setdefault(wid, set()).add(geo.get("clef"))
            part = [p_ for p_ in all_ws[int(wid[1:])]["parts"] if p_["letter"] == pl][0]
            if geo.get("clef") != part["rowclef"][int(row)]:
                errs.append(f"{ctx}: row is drawn in {geo.get('clef')} clef, data says {part['rowclef'][int(row)]}")
            for n_ in notes:
                if n_["acc"]:
                    signs_on.setdefault(wid, set()).add(n_["acc"])
                if n_["step"] > 8:
                    ledmax["above"] = max(ledmax["above"], n_["nled"])
                if n_["step"] < 0:
                    ledmax["below"] = max(ledmax["below"], n_["nled"])
                c = int(re.match(r"\d+", n_["item"]).group())
                sub = n_["item"][len(str(c)):]
                obs.setdefault((wid, pl, c), {})[sub] = n_
            for L in labs:
                if L["name"][1:]:
                    signs_on.setdefault(wid, set()).add(L["name"][1:])
                obs.setdefault((wid, pl, L["item"]), {})["lab_" + L["cls"]] = L
        elif kind == "kd":
            _, wid, pl, row, zone = ctx.split(":")
            for n_ in notes:
                c = int(n_["item"])
                kd.setdefault((wid, pl), {})[c] = n_
            for L in labs:
                kd.setdefault((wid, pl), {}).setdefault("labels", {})[L["item"]] = L
        elif kind == "ref":
            ref[ctx] = (notes, labs, geo)
        elif kind == "ex":
            ex[ctx] = (notes, labs, geo)
    # ---- reference page: every row is 13 notes, each one half step above (or below) the last
    for ctx, want_clef, up in (("ref:tu", "treble", True), ("ref:td", "treble", False), ("ref:bu", "bass", True), ("ref:bd", "bass", False)):
        if ctx not in ref:
            errs.append(f"reference page: row {ctx} missing")
            continue
        notes, labs, geo = ref[ctx]
        if geo.get("clef") != want_clef or len(notes) != 13:
            errs.append(f"{ctx}: expected 13 notes in {want_clef} clef")
            continue
        sem = [sem_dn(n_["dn"], n_["acc"]) for n_ in notes]
        d = [b - a for a, b in zip(sem, sem[1:])]
        if any(x != (1 if up else -1) for x in d):
            errs.append(f"{ctx}: notes are not one half step apart ({d})")
        if notes[0]["letter"] != "C" or notes[-1]["letter"] != "C" or abs(sem[-1] - sem[0]) != 12:
            errs.append(f"{ctx}: row must run from C to the next C")
        if {n_["acc"] for n_ in notes} - {"", "#" if up else "b"}:
            errs.append(f"{ctx}: wrong signs for a row going {'up' if up else 'down'}")
        if up and sorted(n_["step"] for n_ in notes) != [n_["step"] for n_ in notes]:
            errs.append(f"{ctx}: steps do not rise")
    for m in re.finditer(r'<td data-e="([A-G][#b]?)\|([A-G][#b]?)">', ref_pages):
        a, b = m.group(1), m.group(2)
        sa = SEMI[a[0]] + ACC_ST[a[1:]]
        sb = SEMI[b[0]] + ACC_ST[b[1:]]
        if sa % 12 != sb % 12:
            errs.append(f"reference table: {a} and {b} are not the same sound")
    if len(re.findall(r'data-e="', ref_pages)) != len(ENH_PAIRS) + len(SURPRISE):
        errs.append("reference page: enharmonic table counts differ")
    for m in re.finditer(r'<td data-lm="([A-G])([A-G])(\d)">', ref_pages):
        a, b, n_ = m.group(1), m.group(2), int(m.group(3))
        if (SEMI[b] - SEMI[a]) % 12 != n_:
            errs.append(f"reference landmark {a} to {b}: {n_} half steps is wrong")
    if len(re.findall(r'data-lm="', ref_pages)) != 7:
        errs.append("reference page: half-step landmarks must be 7")
    # ---- guide examples
    def need(ctx, f, msg):
        if ctx not in ex:
            errs.append(f"guide: example {ctx} missing")
        elif not f(ex[ctx]):
            errs.append(f"guide: {msg}")
    need("ex:four", lambda t: [(n_["step"], n_["acc"], n_["letter"]) for n_ in t[0]] == [(1, "", "F"), (1, "#", "F"), (1, "b", "F"), (1, "n", "F")] and t[2]["clef"] == "treble",
         "one-note-three-signs example is not F, F#, Fb, Fn")
    need("ex:carry:0:none", lambda t: [n_["letter"] + effs([(x["step"], x["acc"]) for x in t[0]])[i] for i, n_ in enumerate(t[0])] == ["F#", "F#", "Fn"]
         and [n_["acc"] for n_ in t[0]] == ["#", "", "n"], "carry example must read F sharp, F (still sharp), F natural")
    need("ex:enh", lambda t: len(t[0]) == 4 and sem_dn(t[0][0]["dn"], t[0][0]["acc"]) == sem_dn(t[0][1]["dn"], t[0][1]["acc"]) and
         sem_dn(t[0][2]["dn"], t[0][2]["acc"]) == sem_dn(t[0][3]["dn"], t[0][3]["acc"]) and [n_["letter"] + n_["acc"] for n_ in t[0]] == ["F#", "Gb", "G#", "Ab"],
         "enharmonic examples must be F#=Gb and G#=Ab at the same pitch")
    need("ex:work1", lambda t: len(t[0]) == 1 and (t[0][0]["step"], t[0][0]["letter"], t[0][0]["acc"], t[2]["clef"]) == (4, "B", "b", "treble"),
         "worked example 1 must be B flat on the middle line of the treble staff")
    need("ex:work2", lambda t: len(t[0]) == 1 and (t[0][0]["step"], t[0][0]["letter"], t[0][0]["acc"], t[2]["clef"]) == (6, "F", "#", "bass"),
         "worked example 2 must be F sharp on the fourth line of the bass staff")
    # ---- worksheets versus data, then keys versus the drawn pages
    expected_key = {}
    rowclef_geo = {}
    nsame_exotic = {}
    for n, ws in all_ws.items():
        wid = ws["id"]
        for part in ws["parts"]:
            pl, kind, items = part["letter"], part["kind"], part["items"]
            for i, it in enumerate(items, 1):
                o = obs.get((wid, pl, i))
                if o is None:
                    errs.append(f"{wid} part {pl} item {i}: not drawn")
                    continue
                clef = cell_clef(part, i - 1)
                if kind == "draw":
                    lab = o.get("lab_dl")
                    want = letter_of(clef, it[0]) + it[1]
                    if not lab or lab["name"] != want or lab["side"] != tag_of(it[0]):
                        errs.append(f"{wid} {pl}{i}: draw label differs from data")
                    expected_key[(wid, pl, i)] = ("draw", lab["name"] if lab else "?", lab["side"] if lab else "?")
                    continue
                subs = sorted(k for k in o if not k.startswith("lab_"))
                want_subs = [""] if kind in ("name", "sign", "other", "spot") else ["a", "b"]
                if subs != want_subs:
                    errs.append(f"{wid} {pl}{i}: expected notes {want_subs}, drawn {subs}")
                    continue
                dn_ = [o[s_] for s_ in subs]
                dat = {"name": [it], "sign": [it], "other": [it], "spot": [(it[0], it[1])], "cancel": list(it), "pair": list(it), "half": list(it), "same": list(it)}[kind]
                if [(x["step"], x["acc"]) for x in dn_] != dat:
                    errs.append(f"{wid} {pl}{i}: drawn notes differ from data")
                    continue
                ef = effs([(x["step"], x["acc"]) for x in dn_])
                sm = [sem_dn(x["dn"], e_) for x, e_ in zip(dn_, ef)]
                nm = [x["letter"] + e_ for x, e_ in zip(dn_, ef)]
                if kind == "name":
                    expected_key[(wid, pl, i)] = nm[0]
                    if not dn_[0]["acc"]:
                        errs.append(f"{wid} {pl}{i}: named note has no sign")
                elif kind == "sign":
                    expected_key[(wid, pl, i)] = {"#": "S", "b": "F", "n": "N"}.get(dn_[0]["acc"], "?")
                elif kind == "cancel":
                    if dn_[0]["step"] != dn_[1]["step"] or dn_[0]["acc"] not in ("#", "b") or dn_[1]["acc"] not in ("", "n"):
                        errs.append(f"{wid} {pl}{i}: cancel bar must be a sign then (no sign | natural) on the same step")
                    expected_key[(wid, pl, i)] = nm[1]
                elif kind == "spot":
                    lab = o.get("lab_pl")
                    if not lab:
                        errs.append(f"{wid} {pl}{i}: printed name missing")
                        continue
                    expected_key[(wid, pl, i)] = "OK" if lab["name"] == nm[0] else nm[0]
                elif kind == "pair":
                    if sm[0] == sm[1]:
                        errs.append(f"{wid} {pl}{i}: the two notes sound the same, no higher note")
                    expected_key[(wid, pl, i)] = "1" if sm[0] > sm[1] else "2"
                elif kind == "half":
                    if not 1 <= sm[1] - sm[0] <= 4:
                        errs.append(f"{wid} {pl}{i}: half-step count {sm[1] - sm[0]} outside 1-4")
                    expected_key[(wid, pl, i)] = str(sm[1] - sm[0])
                elif kind == "same":
                    expected_key[(wid, pl, i)] = "S" if sm[0] == sm[1] else "D"
                    if sm[0] == sm[1]:
                        if dn_[0]["step"] == dn_[1]["step"]:
                            errs.append(f"{wid} {pl}{i}: same-sound pair on one line or space")
                        if any(x in ("E#", "B#", "Fb", "Cb") for x in nm):
                            nsame_exotic[wid] = nsame_exotic.get(wid, 0) + 1
                elif kind == "other":
                    pc = sm[0] % 12
                    pr = partners(nm[0][0], dn_[0]["acc"], pc)
                    if len(pr) != 1 or dn_[0]["acc"] not in ("#", "b"):
                        errs.append(f"{wid} {pl}{i}: the other name is not unique ({pr})")
                        continue
                    expected_key[(wid, pl, i)] = pr[0]
            if kind == "draw":
                seen = {}                      # each (clef, letter, caption) must name exactly one step
                for c_ in CLEFS:
                    for s in STEPS:
                        seen.setdefault((c_, letter_of(c_, s), tag_of(s)), []).append(s)
                for i, it in enumerate(items):
                    if len(seen[(cell_clef(part, i), letter_of(cell_clef(part, i), it[0]), tag_of(it[0]))]) != 1:
                        errs.append(f"{wid}: draw label for step {it} is ambiguous")
                        break
                nacc = {a: sum(1 for _, a_ in items if a_ == a) for a in ("#", "b", "n")}
                if n in (4, 6, 7) and min(nacc.values()) < len(items) // 3 - 1:
                    errs.append(f"{wid}: draw items unbalanced {nacc}")
            if kind in ("name", "draw", "sign") and any(items[i][0] == items[i + 1][0] for i in range(len(items) - 1)):
                errs.append(f"{wid}: repeated neighbouring step")
            if kind == "spot":
                nw = sum(1 for i, it in enumerate(items) if it[2] != name_str(cell_clef(part, i), it[0], it[1]))
                if nw != SPOT_WRONG or f"{nw} of the {len(items)} printed names are wrong" not in html:
                    errs.append(f"{wid}: {nw} wrong names, teacher notes must say {SPOT_WRONG} of {SPOT_N}")
            if kind == "same":
                nsame = sum(1 for i, (a_, b_) in enumerate(items) if semi_of(cell_clef(part, i), a_) == semi_of(cell_clef(part, i), b_))
                if nsame != 6:
                    errs.append(f"{wid}: {nsame} same-sound pairs (want 6 of 12)")
    for w_ in ("W10", "W11"):
        if nsame_exotic.get(w_, 0) < 1:
            errs.append(f"{w_}: no E#, Fb, B# or Cb pair among the same-sound pairs (teacher notes claim some)")
    # ---- keys
    key = {}
    rx_kc = r'<div class="kc" data-ws="(\w+)" data-part="(\w)" data-item="(\d+)" data-ans="([^"]+)"><i>(\d+)</i><b>(.*?)</b></div>'
    for m in re.finditer(rx_kc, html):
        wid, pl, item, ans, si, shown = m.group(1), m.group(2), int(m.group(3)), m.group(4), int(m.group(5)), m.group(6)
        if (wid, pl, item) in key:
            errs.append(f"key: {wid}{pl} item {item} twice")
        txt = re.sub(r'<span class="ac \w">&#x([0-9A-F]+);</span>', lambda x: GLYPH_ACC[int(x.group(1), 16)], shown)
        if "<" in txt or si != item or txt != ans:
            errs.append(f"key: {wid}{pl} item {item} shows {txt}/{si}, data {ans}")
        key[(wid, pl, item)] = ans
    if html.count('class="kc"') != len(key):
        errs.append("key: unparsed key cells")
    nd = 0
    for k, v in expected_key.items():
        wid, pl, i = k
        if isinstance(v, tuple) and v[0] == "draw":
            nd += 1
            _, name, tag = v
            nt = kd.get((wid, pl), {}).get(i)
            lab = kd.get((wid, pl), {}).get("labels", {}).get(i)
            if not nt or not lab:
                errs.append(f"draw key {wid}{pl} item {i}: note or label missing")
                continue
            if nt["letter"] + nt["acc"] != name or tag_of(nt["step"]) != tag or lab["name"] != name:
                errs.append(f"draw key {wid}{pl} item {i}: key note reads {nt['letter'] + nt['acc']} ({tag_of(nt['step'])}), worksheet asks {name} ({tag})")
        elif key.get(k) != v:
            errs.append(f"key {k}: shows {key.get(k)}, drawn worksheet gives {v}")
    nonkey = len([1 for v in expected_key.values() if not isinstance(v, tuple)])
    if len(key) != nonkey:
        errs.append(f"key: {len(key)} text cells for {nonkey} text answers")
    for wid_pl, d in kd.items():
        if len([k for k in d if k != "labels"]) != sum(1 for k, v in expected_key.items() if isinstance(v, tuple) and k[:2] == wid_pl):
            errs.append(f"draw key {wid_pl}: wrong number of notes")
    # draw keys: clef of each key row equals the worksheet's row clef for those items
    facts = dict(clefs_on=clefs_on, signs_on=signs_on, ledmax=ledmax, html=html, pages=pages)
    return errs, nnotes, len(key) + nd, facts


WS_GROUPS = [("Worksheets 1–6: name and draw sharps, flats and naturals on the treble and bass staff", 6),
             ("Worksheets 7–9: draw the note, spot the mistake, higher note, count the half steps", 3),
             ("Worksheets 10–12: enharmonics (same sound, two names) and mixed review", 3)]


def verify_claims(facts):
    """Every countable claim in the pages, UPLOAD.md, tpt.json, cover and previews, tested against what is drawn."""
    errs = []
    clefs_on, signs_on, ledmax, html = facts["clefs_on"], facts["signs_on"], facts["ledmax"], facts["html"]
    n_ws = len(re.findall(r'<section class="page" data-ws="W\d+"', html))
    if n_ws != NWS:
        errs.append(f"claim: {n_ws} worksheet pages drawn, constants say {NWS}")
    for n in range(1, NWS + 1):
        wid = f"W{n}"
        if clefs_on.get(wid) != WS_CLEFS[n]:
            errs.append(f"claim: {wid} draws clefs {clefs_on.get(wid)}, header says {WS_CLEFS[n]}")
        if signs_on.get(wid) != WS_SIGNS[n]:
            errs.append(f"claim: {wid} shows signs {signs_on.get(wid)}, expected {WS_SIGNS[n]}")
    if ledmax != {"above": 1, "below": 1}:
        errs.append(f"claim: most ledger lines drawn are {ledmax}, claimed at most one above and one below")
    nkey = len(re.findall(r'<div class="lv ak">ANSWER KEY</div>', html))
    if nkey != NKEY:
        errs.append(f"claim: {nkey} answer key pages, claimed {NKEY}")
    pages = facts["pages"]
    key_pages = [i + 1 for i, p in enumerate(pages) if 'class="lv ak"' in p]
    if key_pages != list(range(P_KEY0, P_KEY0 + NKEY)):
        errs.append(f"claim: answer keys on pages {key_pages}, text says {P_KEY0}-{P_TERMS - 1}")
    ws_pages = [i + 1 for i, p in enumerate(pages) if 'data-ws="' in p[:40]]
    if ws_pages != list(range(P_WS0, P_WS0 + NWS)):
        errs.append(f"claim: worksheets on pages {ws_pages}")
    for n in range(1, NWS + 1):
        pg = pages[ws_page_no(n) - 1]
        if f'<div class="lv">{CLEF_TAG[frozenset(WS_CLEFS[n])]} · {n}</div>' not in pg:
            errs.append(f"worksheet {n}: header clef tag wrong")
        if f"Answer key on page {key_page_of(n)} · Page {ws_page_no(n)}" not in pg:
            errs.append(f"worksheet {n}: footer cross-reference wrong")
    t = pages[P_TEACH - 1]
    for need in (f"{NWS} worksheets", "Worksheets 1–2", "worksheet 3", "worksheet 4", "worksheets 5–6", "Worksheets 7–9", "Worksheets 10–12",
                 f"pages {P_KEY0}–{P_TERMS - 1}", f"page {P_GUIDE}", f"page {P_REF}", "six of the twelve pairs", "at most one ledger line"):
        if need not in t:
            errs.append(f"teacher notes: missing '{need}'")
    aw = make_all()
    for n in range(1, NWS + 1):
        if (f"<tr><td>{n}</td><td>{escape(WS_TITLE[n])}</td><td>{escape(WS_SKILL[n])}</td><td>{ws_tag(aw[n]).title()}</td><td>{ws_page_no(n)}</td></tr>") not in t:
            errs.append(f"teacher notes: row for worksheet {n} wrong")
    # ---- UPLOAD.md and tpt.json
    up = open(UPLOAD).read()
    desc = up.split("## 2. Description")[1].split("## 3.")[0]
    if f"has {NWS} print-and-go worksheets" not in desc:
        errs.append("UPLOAD.md: worksheet count claim missing or wrong")
    if f"({TOTAL_PAGES} pages, PDF" not in desc:
        errs.append("UPLOAD.md: page count claim missing or wrong")
    for need_ in ("At most one ledger line above or below the staff", "All notes are quarter notes", "a sign lasts to the end of its bar", "every half step from C to C on both staves",
                  "five enharmonic pairs, four surprise spellings"):
        if need_ not in desc:
            errs.append(f"UPLOAD.md: claim '{need_}' missing")
    for lab, n in PAGE_LIST:
        if f"{lab} ({n} page{'s' if n != 1 else ''})" not in desc:
            errs.append(f"UPLOAD.md: page list line '{lab}' wrong")
    pl_nums = dict(PAGE_LIST)
    for lab, n in WS_GROUPS:
        if pl_nums.get(lab) != n:
            errs.append(f"UPLOAD.md: group '{lab}' count differs")
    lo = 1
    for lab, n in WS_GROUPS:
        if not lab.startswith(f"Worksheets {lo}–{lo + n - 1}:"):
            errs.append(f"UPLOAD.md: group label '{lab}' does not match worksheets {lo}-{lo + n - 1}")
        lo += n
    if pl_nums["Answer keys (draw-the-note keys show the notes)"] != nkey:
        errs.append("UPLOAD.md: answer key count differs from the drawn pages")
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
        for m in re.finditer(r"(\d+) (?:accidental )?worksheets", text, re.I):
            if int(m.group(1)) != NWS:
                errs.append(f"{fn}: claims {m.group(1)} worksheets, product has {NWS}")
        if fn == "cover.html":
            for need_ in (f"{TOTAL_PAGES} PAGES", f"{NWS} WORKSHEETS", "GRADES 4–8", "SHARPS, FLATS", "NATURALS", "ANSWER KEYS", "NO PREP", "SAME SOUND"):
                if need_ not in text:
                    errs.append(f"cover: '{need_}' missing")
        if fn == "p3.html":
            m = re.search(r"(\d+) of the (\d+) worksheets", text)
            if not m or int(m.group(1)) != h.count('class="lcard') or int(m.group(2)) != NWS:
                errs.append("p3: headline counts differ from the cards shown")
        if fn == "p1.html":
            if h.count('class="shot') != 3 or f"{NWS} accidental worksheets" not in text:
                errs.append("p1: shot count or headline wrong")
    ch = open(os.path.join(BUILD, "cover.html")).read() if os.path.exists(os.path.join(BUILD, "cover.html")) else ""
    svgs = {pm.group(1): pm for pm in RX_SVG.finditer(ch)}
    for name in ("sharp", "flat", "natural"):
        pm = svgs.get(f"ex:cov-sign-{name}")
        if not pm:
            errs.append(f"cover: {name} card missing")
            continue
        nts, labs_, e_, geo = parse_notes(pm.group(5), float(pm.group(2)), float(pm.group(3)), float(pm.group(4)), f"ex:cov-sign-{name}")
        errs += e_
        if len(nts) != 1 or ACC_NAME.get(nts[0]["acc"]) != name or nts[0]["letter"] != "F" or geo["clef"] != "treble":
            errs.append(f"cover: the {name} card does not show F with a {name} in treble clef")
        if not re.search(rf'<span class="pill chk">{name.upper()}</span>\s*<svg class="ns" data-ctx="ex:cov-sign-{name}"', ch):
            errs.append(f"cover: caption pill for {name} does not sit with its staff")
    ens = []
    for j in range(2):
        pm = svgs.get(f"ex:cov-enh-{j}")
        if not pm:
            errs.append("cover: enharmonic pair missing")
            continue
        nts, _, e_, geo = parse_notes(pm.group(5), float(pm.group(2)), float(pm.group(3)), float(pm.group(4)), f"ex:cov-enh-{j}")
        errs += e_
        ens.append((nts[0]["letter"] + nts[0]["acc"], sem_dn(nts[0]["dn"], nts[0]["acc"])) if len(nts) == 1 else None)
    if len(ens) == 2 and (None in ens or ens[0][1] != ens[1][1] or ens[0][0] == ens[1][0]):
        errs.append(f"cover: the pair {ens} is not one sound with two names")
    return errs


def verify_preview_html():
    errs = []
    p = os.path.join(BUILD, "preview.html")
    if not os.path.exists(p):
        return ["build/preview.html missing"]
    html = open(p).read()
    if html.count('class="wm"') != 4:
        errs.append("preview.html: expected 4 watermarks")
    if "svg.ns { position: relative; z-index: 2;" not in html:
        errs.append("preview.html: notation is not layered above the watermark")
    if re.search(r"\.wm \{[^}]*z-index: ([2-9])", html):
        errs.append("preview.html: watermark is above the answer zones")
    if 'class="kc"' in html or 'class="kl"' in html or "ANSWER KEY" in html.upper().replace("ANSWER KEY ON PAGE", ""):
        errs.append("preview.html: contains an answer key")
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



PDF_FONTS_DEF = None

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
            if f"{d}. {WS_TITLE[d].upper()}" not in t:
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
        if not tt.startswith("Sharps, Flats"):
            errs.append("UPLOAD.md: title must lead with Sharps, Flats")
    for need in ("$4.50", f"{TOTAL_PAGES} pages"):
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
    if note_name_ok() is not True:
        errs.append("music model: " + str(note_name_ok()))
    e2, nn, nk, facts = verify_html()
    errs += e2
    if facts:
        errs += verify_claims(facts)
    e3, n3 = verify_geometry_files(["cover.html", "p3.html"])
    errs += e3
    errs += verify_preview_html()
    errs += verify_pages_layout()
    errs += verify_squares()
    errs += verify_files()
    if os.path.exists(os.path.join(HERE, "QA.md")):
        errs.append("QA.md exists: remove it before the builder check (the QA agent writes it afterwards)")
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        sys.exit(1)
    print(f"CHECK OK: {NWS} worksheets; {nn} rendered notes recomputed from staff geometry (letter, octave, sign glyph and sounding pitch) in treble and bass clef "
          f"(clef position, ledger lines, quarter-note heads, stems, cells, answer zones, >= {PAD_PT:g} pt clearance of every sign from its notehead, ledger line, the previous note, the barline and the clef, "
          f"and of numbers and labels from every glyph; +{n3} on cover/preview); {nk} key entries recomputed from the drawn worksheets (names with signs, sign identification, carry-through and natural-cancel names, "
          f"spot-the-mistake verdicts, higher notes, half-step counts, same-sound verdicts, enharmonic partners, drawn answer notes); claims (page, worksheet, clef, sign, ledger-line, key counts) "
          f"match the pages; pages inside margins; cover and previews: no overlaps, padding ok; "
          f"PDF {TOTAL_PAGES} Letter pages with the cover image, preview 4 (one watermark each, no key), fonts embedded; images 2000x2000; UPLOAD.md and tpt.json ok.")


def note_name_ok():
    if letter_of("treble", 0) != "E" or letter_of("treble", 4) != "B" or letter_of("bass", 0) != "G" or letter_of("bass", 6) != "F":
        return "bottom-line letters wrong"
    if semis("treble", 4, "#") != semis("treble", 5, ""):
        return "B#4 should sound as C5"
    if semis("treble", 1, "#") != semis("treble", 2, "b"):
        return "F#4 and Gb4 must sound the same"
    if CLEF_STEP != {"treble": 2, "bass": 6}:
        return "clef anchors wrong"
    return True


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
