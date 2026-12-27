#!/usr/bin/env python3
"""Alto Clef Note Reading Worksheets for Viola (TpT 177): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify notes, answer keys, notation geometry, layout, clipping, claims, pages, fonts and files

Structure copied from tpt/168-ledger-lines-note-reading-worksheets/gen.py (notation model, staff-row drawing, geometry checker).
Model: a note is a staff step in a clef. Step 0 is the bottom staff line, +1 per line/space upward (lines are even, spaces odd;
ledger lines are the even steps below 0 or above 8). The generator names a note from the clef's bottom-line pitch (alto F3, treble E4,
bass G2). `--check` does not trust that: it parses the rendered HTML and recomputes every note's letter AND octave from the drawn
geometry alone (the clef glyph's own anchor pitch: C4 for the C clef on the middle line, G4 for the G clef, F3 for the F clef),
verifies clef position, ledger lines, stems, cells, answer zones, label clearances (>= 8 px at 250 dpi from any glyph), then recomputes
every answer-key entry from the DRAWN worksheets (letters, ledger-line counts, secret words, spot-the-mistake verdicts, higher-note
pairs, same-pitch verdicts, the odd clef out, notes drawn in the draw-the-note keys) and compares it with the key. It also tests every
countable claim in UPLOAD.md, tpt.json, the cover and the previews against the rendered pages. Nothing is cached: all rasters are
rebuilt from the current ACCENT on every run.
Rendering: Playwright + Chromium (HTML/SVG -> PDF/PNG) with the OFL fonts in ../fonts. Bravura draws the notation.
"""
import json
import os
import random
import re
import subprocess
import sys
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "alto-clef-note-reading-worksheets-viola"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#C8AE72"   # warm sand: not used by the covers 165-176 (cerulean, forest, grass, fuchsia, teal, wave blue, indigo, coffee, marigold orange, dusty rose, sunflower yellow, slate); a pale khaki, lighter and greyer than yellow 175 and orange 173
ACC_TXT = "#7A5F22"  # dark shade of the same sand: the accent for text on white (sand itself is too pale to read)
LIGHT = "#E6D5A8"    # light tint of the accent for dots on the black band
TITLE = "Alto Clef Note Reading Worksheets for Viola"
UPLOAD_TITLE = "Alto Clef Note Reading Worksheets for Viola | Ledger Lines, Words | Gr 5-9"
PRICE = "4.50"

# ------------------------------------------------------------------ music model
LETTERS = "CDEFGAB"
CLEFS = ["alto", "treble", "bass"]
CLEF_PREFIX = {"alto": "A", "treble": "T", "bass": "B"}
CLEF_LABEL = {"alto": "Alto clef", "treble": "Treble clef", "bass": "Bass clef"}
BOTTOM_LINE = {"alto": ("F", 3), "treble": ("E", 4), "bass": ("G", 2)}
CLEF_GLYPH = {"alto": 0xE05C, "treble": 0xE050, "bass": 0xE062}
CLEF_STEP = {"alto": 4, "treble": 2, "bass": 6}          # staff step the clef glyph's origin sits on (alto: the middle line)
CLEF_W = {"alto": 699, "treble": 671, "bass": 684}        # glyph advance, Bravura units (1000 = 4 spaces)
CLEF_UP = {"alto": 506, "treble": 1098, "bass": 262}      # glyph extent above / below its origin, Bravura units
CLEF_DN = {"alto": 506, "treble": 658, "bass": 635}
GLYPH_CLEF = {v: k for k, v in CLEF_GLYPH.items()}
HEAD_GLYPH = 0xE0A4                                        # Bravura quarter-note (filled) notehead
HEAD_W = 1.18
TOPK, BOTK = 3.9, 3.6
STK = 3.9                                                  # top and bottom padding (in spaces) of a staff inside a stack
S_WS = 5.6
COLS = 6
W = 540.0
PAD_PT = 3.0                                               # >= 8 px at 250 dpi is 2.3 pt; we keep 3 pt from any glyph
BASE_DN = {c: o * 7 + LETTERS.index(l) for c, (l, o) in BOTTOM_LINE.items()}   # diatonic number of the bottom line
IN_STAFF = list(range(0, 9))
LINES = [0, 2, 4, 6, 8]
SPACES = [1, 3, 5, 7]
ABOVE = list(range(9, 15))          # the space above the top line .. the third ledger line above
BELOW = list(range(-1, -7, -1))
LED12 = sorted(BELOW + ABOVE)
ALL21 = list(range(-6, 15))
NWS = 12
NSINGLE = 9                         # worksheets 1-9: one clef (alto); 10-12: clefs side by side


def note_name(clef, step):
    dn = BASE_DN[clef] + step
    return LETTERS[dn % 7], dn // 7


def letter_of(clef, step):
    return note_name(clef, step)[0]


def pitch_dn(clef, step):
    return BASE_DN[clef] + step


def step_in(clef, dn):
    return dn - BASE_DN[clef]


def n_ledger(step):
    if step < 0:
        return (-step) // 2
    if step > 8:
        return (step - 8) // 2
    return 0


def side_of(step):
    return "above" if step > 8 else "below" if step < 0 else "in"


def tag_of(step):
    """The caption under a draw-the-note box. (letter, tag) names exactly one step in -6..14."""
    if step > 8:
        return "above"
    if step < 0:
        return "below"
    return "line" if step % 2 == 0 else "space"


TAG_TEXT = {"above": "ABOVE THE STAFF", "below": "BELOW THE STAFF", "line": "ON A STAFF LINE", "space": "IN A STAFF SPACE"}


def ledger_table():
    out = {}
    for c in CLEFS:
        out[c] = ([letter_of(c, -2 * k) for k in (1, 2, 3)], [letter_of(c, 8 + 2 * k) for k in (1, 2, 3)])
    return out


# ------------------------------------------------------------------ the 12 worksheets
WS_TITLE = {1: "Lines of the alto staff", 2: "Spaces of the alto staff", 3: "Lines and spaces mixed",
            4: "Notes above the staff", 5: "Notes below the staff", 6: "Above and below: count the ledger lines",
            7: "Draw the note", 8: "Secret words", 9: "Spot the mistake",
            10: "Alto and treble side by side", 11: "Alto and bass side by side", 12: "Alto, treble and bass together"}
WS_SKILL = {1: "Name notes on the five lines.", 2: "Name notes in the four spaces.", 3: "Name notes on lines and in spaces.",
            4: "Name ledger-line notes above the staff.", 5: "Name ledger-line notes below the staff.",
            6: "Name notes and count their ledger lines.", 7: "Draw notes in, above and below the staff.",
            8: "Read notes to spell words.", 9: "Check names; compare note heights.",
            10: "Same pitch in alto and treble clef.", 11: "Same pitch in alto and bass clef.",
            12: "Same pitch in all three clefs."}
WS_STACK = {10: ["alto", "treble"], 11: ["alto", "bass"], 12: ["alto", "treble", "bass"]}
WORDS = ["BADGE", "FACADE", "DECAF", "BEGGED", "CAGED", "FADED"]


def spread(rng, values, count, cols=COLS, extra=lambda lst: True):
    """`count` items covering `values` evenly; no equal neighbours, no equal item directly above (cols earlier)."""
    for _ in range(20000):
        lst = list(values) * (count // len(values)) + rng.sample(list(values), count % len(values))
        rng.shuffle(lst)
        if any(lst[i] == lst[i + 1] for i in range(count - 1)):
            continue
        if any(lst[i] == lst[i + cols] for i in range(count - cols)):
            continue
        if extra(lst):
            return lst
    raise RuntimeError("no spread")


def build_words(rng):
    for _ in range(4000):
        items = []
        for wd in WORDS:
            steps = []
            for ch in wd:
                opts = [s for s in ALL21 if letter_of("alto", s) == ch and (not steps or s != steps[-1])]
                ledg = [s for s in opts if s < 0 or s > 8]
                steps.append(rng.choice(ledg) if ledg and rng.random() < 0.6 else rng.choice(opts))
            items.append((wd, steps))
        allsteps = [s for _, st in items for s in st]
        n_led = sum(1 for s in allsteps if s < 0 or s > 8)
        if n_led >= 0.5 * len(allsteps) and any(s <= -4 for s in allsteps) and any(s >= 12 for s in allsteps):
            return items
    raise RuntimeError("words")


def other_target(other, s):
    """Step in `other` clef that sounds the same as alto step s."""
    return step_in(other, pitch_dn("alto", s))


def build_same(rng, other):
    """12 columns (alto note, other-clef note): six sound the same, six do not. Returns [(alto_step, other_step)]."""
    lo, hi = (0, 14) if other == "treble" else (-6, 8)
    for _ in range(20000):
        flags = [True] * 6 + [False] * 6
        rng.shuffle(flags)
        if any(flags[i] == flags[i + 1] == flags[i + 2] for i in range(10)):
            continue
        items, kinds, ok = [], [], True
        for fl in flags:
            s = rng.randint(lo, hi)
            if items and items[-1][0] == s:
                ok = False
                break
            same = other_target(other, s)
            if fl:
                t, kd = same, "same"
            else:
                kd = rng.choice(["octave", "octave", "near", "near", "pos", "pos"])
                d = {"octave": rng.choice([-7, 7]), "near": rng.choice([-2, -1, 1, 2]), "pos": s - same}[kd]
                t = same + d
            if not -6 <= t <= 14 or (not fl and t == same):
                ok = False
                break
            items.append((s, t))
            kinds.append(kd)
        if not ok:
            continue
        diff = [k for k in kinds if k != "same"]
        if diff.count("octave") >= 2 and diff.count("pos") >= 2 and diff.count("near") >= 1:
            return items
    raise RuntimeError("same")


def build_copy(rng, other):
    lo, hi = (0, 14) if other == "treble" else (-6, 8)
    return spread(rng, list(range(lo, hi + 1)), 12, extra=lambda l: any(n_ledger(other_target(other, s)) for s in l))


def build_trio(rng):
    """12 columns: one alto step (0..8); the same pitch is drawn in the treble and bass staves."""
    return spread(rng, IN_STAFF, 12)


def build_odd(rng):
    """6 columns: three staves, two sound the same, one differs. Returns [(steps dict, odd clef)]."""
    odd = ["alto", "alto", "treble", "treble", "bass", "bass"]
    for _ in range(20000):
        rng.shuffle(odd)
        if any(odd[i] == odd[i + 1] == odd[i + 2] for i in range(4)):
            continue
        items, ok = [], True
        for oc in odd:
            s = rng.randint(0, 8)
            steps = {c: other_target(c, s) if c != "alto" else s for c in CLEFS}
            d = rng.choice([-7, -2, -1, 1, 2, 7])
            steps[oc] += d
            if not all(-6 <= v <= 14 for v in steps.values()):
                ok = False
                break
            dns = [pitch_dn(c, steps[c]) for c in CLEFS]
            if sorted(dns)[0] == sorted(dns)[2] or len(set(dns)) != 2:
                ok = False
                break
            items.append((steps, oc))
        if ok and len({tuple(it[0].values()) for it in items}) == 6:
            return items
    raise RuntimeError("odd")


def build_ws(n):
    rng = random.Random(f"alto177-{n}")
    wid = f"W{n}"
    parts = []
    if n in (1, 2, 3, 4, 5):
        vals = {1: LINES, 2: SPACES, 3: IN_STAFF, 4: ABOVE, 5: BELOW}[n]
        where = {1: "on the five staff lines", 2: "in the four staff spaces", 3: "on the lines and in the spaces",
                 4: "above the staff", 5: "below the staff"}[n]
        hint = {1: "Find the middle line first: it is middle C.", 2: "Count from a line you know: the lines are F A C E G from the bottom.",
                3: "Middle C is on the middle line. Count up and down from it.",
                4: "Count up from the top line (G), one letter at a time.", 5: "Count down from the bottom line (F), one letter at a time."}[n]
        parts.append(dict(letter="A", kind="name", items=spread(rng, vals, 24), zone="ans",
                          how=f"Write the letter name under each note. The notes are {where}. {hint}"))
        parts.append(dict(letter="B", kind="draw", items=spread(rng, vals, 12), zone="draw",
                          how="Draw the note named in each box, in the place the box says. " +
                              ("Add its ledger lines, and no more than you need. " if n in (4, 5) else "") + "Use a whole note or a quarter note."))
    elif n == 6:
        parts.append(dict(letter="A", kind="name", items=spread(rng, LED12, 24), zone="ans",
                          how="Write the letter name under each note."))
        parts.append(dict(letter="B", kind="count", items=rng.sample(LED12, 12), zone="ans",
                          how="Count the ledger lines the note needs and write the number (0, 1, 2 or 3). A note just above or below the staff needs 0."))
    elif n == 7:
        parts.append(dict(letter="A", kind="draw", items=spread(rng, ALL21, 30), zone="draw",
                          how="Draw the note named in each box, in the place the box says. Add the ledger lines it needs. Use a whole note or a quarter note."))
    elif n == 8:
        parts.append(dict(letter="A", kind="word", items=build_words(rng), zone="ans",
                          how="Write the letter name under each note, then read the letters left to right to find the secret word."))
    elif n == 9:
        items = spread(rng, ALL21, 18)
        for _ in range(500):
            wrong = set(rng.sample(range(18), 8))
            if sum(1 for i in wrong if items[i] > 8) >= 2 and sum(1 for i in wrong if items[i] < 0) >= 2 and sum(1 for i in wrong if 0 <= items[i] <= 8) >= 2:
                break
        sp = []
        for i, s in enumerate(items):
            t = letter_of("alto", s)
            if i in wrong:
                d = rng.choice([-1, 1] if rng.random() < 0.7 else [-2, 2])
                sp.append((s, letter_of("alto", s + d)))
            else:
                sp.append((s, t))
        parts.append(dict(letter="A", kind="spot", items=sp, zone="spot",
                          how="A name is printed under each note. If it is right, write OK on the line. If it is wrong, write the correct letter."))
        pairs = []
        while len(pairs) < 12:
            a, b = rng.sample(ALL21, 2)
            if abs(a - b) > 4 or (0 <= a <= 8 and 0 <= b <= 8):
                continue
            if (a, b) in pairs or (b, a) in pairs:
                continue
            pairs.append((a, b))
        parts.append(dict(letter="B", kind="pair", items=pairs, zone="ans",
                          how="Which note is higher in each pair? Write 1 for the first note or 2 for the second."))
    elif n in (10, 11):
        other = "treble" if n == 10 else "bass"
        parts.append(dict(letter="A", kind="same", items=build_same(rng, other), clefs=["alto", other], zone="ans",
                          how=f"The top note is in alto clef, the bottom note in {other} clef. Write S if they are the same pitch (the same sound, "
                              f"same letter and same octave). Write D if they are different."))
        parts.append(dict(letter="B", kind="copy", items=build_copy(rng, other), clefs=["alto", other], zone="blank",
                          how=f"Draw the same pitch on the {other} clef staff below each alto clef note. Add ledger lines where you need them."))
    else:
        parts.append(dict(letter="A", kind="trio", items=build_trio(rng), clefs=list(CLEFS), zone="ans",
                          how="All three notes in a column are the same pitch. Write the letter name under the column."))
        parts.append(dict(letter="B", kind="odd", items=build_odd(rng), clefs=list(CLEFS), zone="ans",
                          how="Two notes in each column are the same pitch and one is different. Write A, T or B for the clef whose note is the odd one out "
                              "(A = alto, T = treble, B = bass)."))
    return dict(id=wid, n=n, title=WS_TITLE[n], skill=WS_SKILL[n], parts=parts, stack=WS_STACK.get(n))


def make_all():
    return {n: build_ws(n) for n in range(1, NWS + 1)}



# ------------------------------------------------------------------ notation drawing
def fx(v):
    return f"{v:.2f}"


def g(cp, x, y, size, cls="", fill="#000", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{fx(x)}" y="{fx(y)}" font-family="Bravura" font-size="{fx(size)}" fill="{fill}"{extra}>&#x{cp:X};</text>'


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


def note_svg(clef, step, cx, S, top, item=None, fill="#000"):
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


def cell_row_svg(clef, cells, ctx, S=S_WS, w=W, zone="ans", numbers=True, cw=None, word_line=False, topk=TOPK, botk=BOTK, style="display:block"):
    """One staff row. cells: list of dict(num=int, notes=[steps], letter=..., tag=..., printed=...). Every cell has its own bar."""
    top = topk * S
    yb = top + 4 * S + botk * S
    h = yb + ZONE_H[zone] * S
    n = len(cells)
    x_start = 3 + 3.0 * S + 6
    if cw is None:
        cw = (w - 2 - x_start) / n
    x_end = x_start + cw * n
    out = staff_open(w, h, S, top, ctx, x1=x_end if word_line else None, style=style)
    out.append(clef_svg(clef, S, top))
    final = x_end if word_line else w - 2
    cw_used = (final - x_start) / n
    for k, c in enumerate(cells):
        cl = x_start + k * cw_used
        pos = [0.58] if len(c["notes"]) <= 1 else [0.30, 0.68]
        mid = cl + 0.5 * cw_used
        num = c["num"]
        if zone in ("ans", "spot"):
            zh = 2.6 if zone == "ans" else 4.2
            out.append(f'<rect class="az" x="{fx(mid - 4.4 * S)}" y="{fx(yb + 0.1 * S)}" width="{fx(8.8 * S)}" height="{fx(zh * S)}" fill="#fff"/>')
            ly = yb + (1.9 if zone == "ans" else 3.9) * S
            if zone == "spot":
                out.append(f'<text class="pl" data-item="{num}" data-letter="{c["printed"]}" x="{fx(mid)}" y="{fx(yb + 2.15 * S)}" text-anchor="middle" '
                           f'font-family="Oswald" font-weight="700" font-size="{fx(2.3 * S)}">{c["printed"]}</text>')
            out.append(f'<line class="al" x1="{fx(mid - 3.8 * S)}" y1="{fx(ly)}" x2="{fx(mid + 3.8 * S)}" y2="{fx(ly)}" '
                       f'stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
        elif zone == "draw":
            out.append(f'<text class="dl" data-item="{num}" data-letter="{c["letter"]}" data-side="{c["tag"]}" x="{fx(mid)}" y="{fx(yb + 2.3 * S)}" '
                       f'text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{fx(2.4 * S)}">{c["letter"]}</text>')
            out.append(f'<text class="ds" x="{fx(mid)}" y="{fx(yb + 3.75 * S)}" text-anchor="middle" font-family="Oswald" font-weight="500" '
                       f'font-size="{fx(1.4 * S)}" letter-spacing=".05em">{TAG_TEXT[c["tag"]]}</text>')
        elif zone == "key":
            out.append(f'<text class="kl" data-item="{num}" data-letter="{c["letter"]}" x="{fx(mid)}" y="{fx(yb + 2.6 * S)}" text-anchor="middle" '
                       f'font-family="Oswald" font-weight="700" font-size="{fx(2.2 * S)}" fill="{ACC_TXT}">{c["letter"]}</text>')
        for j, st in enumerate(c["notes"]):
            sub = "" if len(c["notes"]) == 1 else "ab"[j]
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
    if word_line:
        wx0 = x_end + 16
        ly = yb + 1.9 * S
        out.append(f'<text class="wlab" x="{fx(wx0)}" y="{fx(ly - 4)}" font-family="Oswald" font-weight="500" font-size="{fx(1.6 * S)}" letter-spacing=".08em">SECRET WORD</text>')
        out.append(f'<line class="wl" x1="{fx(wx0)}" y1="{fx(ly)}" x2="{fx(w - 6)}" y2="{fx(ly)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
    out.append("</svg>")
    return "".join(out)


def stack_svg(kind, wid, pl, row, clefs, cells_by_clef, S, last_zone, w=W, bottom_margin="8pt"):
    """Staves of different clefs stacked, column for column (same pitch in the same column). Numbers sit on the top staff only."""
    out = []
    for ci, clef in enumerate(clefs):
        last = ci == len(clefs) - 1
        zone = last_zone if last else "none"
        style = "display:block;margin-bottom:" + (bottom_margin if last else "0")
        out.append(cell_row_svg(clef, cells_by_clef[ci], f"{kind}:{wid}:{pl}:{row}:{ci}:{zone}", S, w=w, zone=zone,
                                numbers=(ci == 0), topk=STK, botk=STK, style=style))
    return "".join(out)


def label_svg(name, cx, y, col="#000", fs=13):
    return (f'<text class="rl" x="{fx(cx)}" y="{fx(y)}" text-anchor="middle" font-family="Oswald" font-weight="700" '
            f'font-size="{fs}" fill="{col}">{name}</text>')


def row_svg(clef, steps, ctx, w, S, labels=True, ledcolor=True, fs=13, topk=TOPK, botk=BOTK, hl=None, style="display:block", xpad=10):
    """A staff with several notes in a row and the letter name under each (reference pages, examples, cover). hl: index to highlight."""
    top = topk * S
    lab_h = (fs + 9) if labels else 0
    h = top + 4 * S + botk * S + lab_h
    out = staff_open(w, h, S, top, ctx, style=style)
    out.append(clef_svg(clef, S, top))
    n = len(steps)
    x_start = 3 + 3.0 * S + xpad
    gap = (w - 6 - x_start) / n
    for i, step in enumerate(steps):
        cx = x_start + gap * (i + 0.5)
        out.append(note_svg(clef, step, cx, S, top))
        if labels:
            col = ACC_TXT if (ledcolor and (step < 0 or step > 8)) else "#000"
            out.append(label_svg(letter_of(clef, step), cx, h - 6, col, fs))
    out.append("</svg>")
    return "".join(out)


# ------------------------------------------------------------------ cells from worksheet data
def part_cells(ws, part):
    kind = part["kind"]
    cells = []
    for i, it in enumerate(part["items"], 1):
        if kind in ("name", "count"):
            cells.append(dict(num=i, notes=[it]))
        elif kind == "draw":
            cells.append(dict(num=i, notes=[], letter=letter_of("alto", it), tag=tag_of(it)))
        elif kind == "word":
            cells.append(dict(num=i, notes=it[1]))
        elif kind == "spot":
            cells.append(dict(num=i, notes=[it[0]], printed=it[1]))
        elif kind == "pair":
            cells.append(dict(num=i, notes=list(it)))
    return cells


def stack_cells(part, i0, i1, with_answer=False):
    """Cells per clef (list of lists) for items i0..i1-1 of a stacked part."""
    kind = part["kind"]
    clefs = part["clefs"]
    by = [[] for _ in clefs]
    for i in range(i0, i1):
        it = part["items"][i]
        for ci, c in enumerate(clefs):
            if kind == "same":
                st = [it[0] if ci == 0 else it[1]]
            elif kind == "copy":
                st = [it] if ci == 0 else ([other_target(c, it)] if with_answer else [])
            elif kind == "trio":
                st = [it if ci == 0 else other_target(c, it)]
            else:  # odd
                st = [it[0][c]]
            cell = dict(num=i + 1, notes=st)
            if with_answer and ci == len(clefs) - 1:
                cell["letter"] = letter_of(c, st[0])
            by[ci].append(cell)
    return by


STACK_S = {10: 5.0, 11: 5.0, 12: 4.5}
STACK_PER = 6


def part_rows(ws, part, S=S_WS):
    """The student rows of a part, as svg strings."""
    kind = part["kind"]
    out = []
    wid = ws["id"]
    if kind == "word":
        for r, (wd, steps) in enumerate(part["items"]):
            c = [dict(num=k + 1, notes=[s]) for k, s in enumerate(steps)]
            out.append(cell_row_svg("alto", c, f"ws:{wid}:{part['letter']}:{r}:ans", S, zone="ans", cw=word_cw(S), word_line=True, w=W))
        return out
    if kind in ("same", "copy", "trio", "odd"):
        sS = STACK_S[ws["n"]]
        n = len(part["items"])
        for r in range(0, n, STACK_PER):
            out.append(stack_svg("sx", wid, part["letter"], r // STACK_PER, part["clefs"], stack_cells(part, r, min(n, r + STACK_PER)), sS,
                                 part["zone"], bottom_margin="10pt"))
        return out
    cells = part_cells(ws, part)
    for r in range(0, len(cells), COLS):
        out.append(cell_row_svg("alto", cells[r:r + COLS], f"ws:{wid}:{part['letter']}:{r // COLS}:{part['zone']}", S, zone=part["zone"]))
    return out


def word_cw(S):
    return 9.6 * S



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
.lcard { border: 3px solid #000; border-radius: 12px; padding: 10px 14px 8px; background: #fff; width: 430px; }
.lcard .ct { font-family: 'Oswald'; font-weight: 700; font-size: 24px; text-transform: uppercase; line-height: 1.05; margin-bottom: 4px; white-space: nowrap; }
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

# page numbers
P_COVER, P_TEACH, P_GUIDE, P_REF = 1, 2, 3, 4
P_WS0 = 5
P_KEY0 = P_WS0 + NWS      # 17
NKEY = 3
P_TERMS = P_KEY0 + NKEY   # 20
TOTAL_PAGES = P_TERMS


def ws_page_no(n):
    return P_WS0 + n - 1


KEY_LAYOUT = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]


def key_page_of(n):
    for i, grp in enumerate(KEY_LAYOUT):
        if n in grp:
            return P_KEY0 + i


def ws_tag(ws):
    n = ws["n"]
    return {10: "ALTO + TREBLE", 11: "ALTO + BASS", 12: "ALTO · TREBLE · BASS"}.get(n, "ALTO CLEF")


def ws_page(ws, watermark=False):
    n = ws["n"]
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    body = ""
    for part in ws["parts"]:
        pl = f'<b>Part {part["letter"]}</b>' if len(ws["parts"]) > 1 else '<b>Directions</b>'
        body += f'<div class="part">{pl}{escape(part["how"])}</div><div class="grid">{"".join(part_rows(ws, part))}</div>'
    return (f'<section class="page" data-ws="{ws["id"]}">{wm}'
            f'<div class="top"><div class="h t">Alto Clef · Note Reading<small>{n}. {escape(ws["title"])}</small></div>'
            f'<div class="tag"><div class="lv">{ws_tag(ws)} · {n}</div><div class="ln">{escape(ws["skill"])}</div></div></div>'
            f'<div class="name">Name<span></span>Date<span class="d"></span>Score<span class="sc"></span></div>{body}'
            f'<div style="flex:1"></div>{foot(COPY, f"Answer key on page {key_page_of(n)} · Page {ws_page_no(n)}")}</section>')


# ------------------------------------------------------------------ answer keys
def part_answers(ws, part):
    """(item number, answer text) for every text key cell computed from the DATA (the check recomputes them from the drawn pages)."""
    out = []
    for i, it in enumerate(part["items"], 1):
        k = part["kind"]
        if k == "name":
            out.append((i, letter_of("alto", it)))
        elif k == "count":
            out.append((i, str(n_ledger(it))))
        elif k == "word":
            out.append((i, "".join(letter_of("alto", s) for s in it[1])))
        elif k == "spot":
            t = letter_of("alto", it[0])
            out.append((i, "OK" if it[1] == t else t))
        elif k == "pair":
            out.append((i, "1" if it[0] > it[1] else "2"))
        elif k == "same":
            out.append((i, "S" if pitch_dn(part["clefs"][0], it[0]) == pitch_dn(part["clefs"][1], it[1]) else "D"))
        elif k == "trio":
            out.append((i, letter_of("alto", it)))
        elif k == "odd":
            out.append((i, {"alto": "A", "treble": "T", "bass": "B"}[it[1]]))
    return out


KEY_S = 3.9


def key_block(ws):
    wid = ws["id"]
    html = (f'<div class="kb"><div class="kt"><div>Worksheet {ws["n"]}<span> · {escape(ws["title"])}</span></div>'
            f'<span>page {ws_page_no(ws["n"])}</span></div>')
    for part in ws["parts"]:
        multi = len(ws["parts"]) > 1
        if part["kind"] == "draw":
            if multi:
                html += f'<div class="pt">Part {part["letter"]}: the notes to draw, with their letters</div>'
            items = part["items"]
            per = 12 if len(items) == 12 else 10
            for r in range(0, len(items), per):
                cs = [dict(num=i + 1, notes=[items[i]], letter=letter_of("alto", items[i])) for i in range(r, min(len(items), r + per))]
                html += cell_row_svg("alto", cs, f"kd:{wid}:{part['letter']}:{r // per}:key", KEY_S, zone="key")
        elif part["kind"] == "copy":
            html += f'<div class="pt">Part {part["letter"]}: the {part["clefs"][1]} clef notes to draw (alto notes as printed), with their letters</div>'
            n = len(part["items"])
            html += stack_svg("kx", wid, part["letter"], 0, part["clefs"], stack_cells(part, 0, n, with_answer=True), KEY_S, "key", bottom_margin="2pt")
        else:
            if multi:
                html += f'<div class="pt">Part {part["letter"]}</div>'
            cls = "kg w3" if part["kind"] == "word" else "kg"
            cells = "".join(f'<div class="kc" data-ws="{wid}" data-part="{part["letter"]}" data-item="{i}" data-ans="{a}"><i>{i}</i><b>{a}</b></div>'
                            for i, a in part_answers(ws, part))
            html += f'<div class="{cls}">{cells}</div>'
    return html + "</div>"


def key_page(i, all_ws):
    blocks = "".join(key_block(all_ws[k]) for k in KEY_LAYOUT[i])
    return (f'<section class="page">'
            f'<div class="top"><div class="h t">Answer Key<small>Alto Clef · Note Reading</small></div>'
            f'<div class="tag"><div class="lv ak">ANSWER KEY</div><div class="ln">Numbers match the cells, row by row</div></div></div>'
            f'{blocks}<div style="flex:1"></div>{foot(COPY, f"Answer key · Page {P_KEY0 + i}")}</section>')


# ------------------------------------------------------------------ teacher / student / reference pages
def teacher_page():
    sp = build_ws(9)["parts"][0]["items"]
    N_SPOT, N_WRONG = len(sp), sum(1 for s_, p_ in sp if p_ != letter_of("alto", s_))
    rows = ""
    for n in range(1, NWS + 1):
        rows += (f"<tr><td>{n}</td><td>{escape(WS_TITLE[n])}</td><td>{escape(WS_SKILL[n])}</td><td>{ws_page_no(n)}</td></tr>")
    return (f'<section class="page doc tn"><div class="rule"><h1>Teacher Notes</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'{TITLE} · alto, treble and bass clef · grades 5–9</div></div>'
            f'<h2>What this is</h2><p>{NWS} worksheets that teach students to read alto clef, the clef violas read. Worksheets 1–{NSINGLE} are in alto clef alone: '
            f'lines, spaces, ledger-line notes above and below the staff (up to three ledger lines), drawing notes, secret words and spotting mistakes. '
            f'Worksheets {NSINGLE + 1}–{NWS} put alto clef side by side with treble and bass clef, so students see the same pitch written three ways. '
            f'Alto clef is a C clef centred on the middle line, so the middle line is middle C; the bottom line is F and the top line is G. '
            f'Letter names only (no octave numbers). All notes are quarter notes, with no sharps, flats, rests or rhythms.</p>'
            f'<table><tr><th>#</th><th>Worksheet</th><th>Skill</th><th>Page</th></tr>{rows}</table>'
            f'<h2>How to use</h2><ul>'
            f'<li><b>Teach it first.</b> The student guide on page {P_GUIDE} has worked examples; the reference on page {P_REF} shows every alto note from three ledger lines below to three above, '
            f'and the same pitches in treble and bass clef.</li>'
            f'<li><b>Practise.</b> Worksheets 1–3 stay inside the staff, 4–6 add ledger lines, 7–9 mix drawing, words and checking, and {NSINGLE + 1}–{NWS} compare clefs. '
            f'Each sheet fits one class period or a homework slot.</li>'
            f'<li><b>Check.</b> The answer keys are on pages {P_KEY0}–{P_TERMS - 1}; the draw-the-note keys show the notes on a staff.</li></ul>'
            f'<h2>Good to know</h2><ul>'
            f'<li>Each note has its own bar, so every cell is a separate question. Notes on or above the middle line have stems down; below it, stems up.</li>'
            f'<li>Same pitch means the same sound: the same letter in the same octave. Middle C is on the middle line of the alto staff, '
            f'the first ledger line below the treble staff and the first ledger line above the bass staff.</li>'
            f'<li>Secret words use only the letters A to G. Worksheet 9 prints a name under each note in Part A and {N_WRONG} of the {N_SPOT} printed names are wrong.</li></ul>'
            f'<p class="small">Supports National Core Arts Standards, Music, Anchor Standard 4 (notation reading) as a fluency skill. '
            f'No songs, lyrics or copyrighted characters are used.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TEACH}")}</section>')


def count_path(clef, step_to):
    """Letters from the nearest staff line to the target step, as 'F (line), G (space), A (ledger line) ...'."""
    seq = list(range(8, step_to + 1)) if step_to > 8 else list(range(0, step_to - 1, -1))
    parts = []
    for s in seq:
        L = letter_of(clef, s)
        if 0 <= s <= 8:
            kind = "line" if s % 2 == 0 else "space"
        else:
            kind = "ledger line" if s % 2 == 0 else "space"
        parts.append(f"<b>{L}</b> ({kind})")
    return ", ".join(parts), seq


def mc_card(clef, S=6.0):
    """One-note staff holding middle C in the given clef (the same pitch in all three cards)."""
    step = step_in(clef, pitch_dn("alto", 4))
    return row_svg(clef, [step], f"ex:mc-{clef}", 150, S, labels=True, fs=15, topk=STK, botk=STK, xpad=18), step


def mc_cards(extra=True):
    html = ""
    for c in CLEFS:
        svg, step = mc_card(c)
        nl = n_ledger(step)
        where = "on the middle line" if nl == 0 and 0 <= step <= 8 else f"on the first ledger line {side_of(step)} the staff"
        html += f'<div class="ex"><div class="rt">{CLEF_LABEL[c]}</div>{svg}<p>Middle C is {where}.</p></div>'
    return html


def guide_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    a_txt, a_seq = count_path("alto", 12)
    b_txt, b_seq = count_path("alto", -4)
    a_row = row_svg("alto", a_seq, "ex:alto-up", 250, 5.8, labels=True)
    b_row = row_svg("alto", b_seq, "ex:alto-down", 250, 5.8, labels=True)
    staff9 = row_svg("alto", IN_STAFF, "ex:alto-staff", 540, 5.2, labels=True, ledcolor=False, fs=12)
    t = ledger_table()
    trip = lambda x: " ".join(x)
    return (f'<section class="page doc">{wm}<div class="rule"><h1>How to Read Alto Clef</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'A student guide: middle C is the middle line</div></div>'
            f'<div class="steps"><div><b><em>1</em> Clef</b>The alto clef is centred on the middle line. That line is middle C.</div>'
            f'<div><b><em>2</em> Anchor</b>Lines from the bottom: F A C E G. Spaces: G B D F.</div>'
            f'<div><b><em>3</em> Count</b>Start at a line you know. Say one letter for each line or space.</div>'
            f'<div><b><em>4</em> Check</b>Is it above or below the middle line? Does the letter make sense?</div></div>'
            f'<h2>The alto staff</h2><div class="refrow">{staff9}</div>'
            f'<h2>Ledger lines: two worked examples</h2><div class="two">'
            f'<div class="ex"><div class="rt">Second ledger line above</div>{a_row}'
            f'<p>Count up from the top line: {a_txt}. The note is <b>{letter_of("alto", 12)}</b>.</p></div>'
            f'<div class="ex"><div class="rt">Second ledger line below</div>{b_row}'
            f'<p>Count down from the bottom line: {b_txt}. The note is <b>{letter_of("alto", -4)}</b>.</p></div></div>'
            f'<h2>Middle C in three clefs, side by side</h2><div class="cl3">{mc_cards()}</div>'
            f'<p><b>Watch out:</b> alto clef ledger lines are above the staff {trip(t["alto"][1])} and below {trip(t["alto"][0])}; do not borrow the letters from treble or bass clef. '
            f'A note just above the top line is in a space and needs no ledger line.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_GUIDE}")}</section>')


REF_STEPS = ALL21
CMP_STEPS = IN_STAFF


def cmp_stack(S=4.7, w=540):
    """Alto staff steps 0..8 with the same pitches in treble and bass, column for column; letters under the bottom staff."""
    out = []
    for ci, c in enumerate(CLEFS):
        steps = [step_in(c, pitch_dn("alto", s)) for s in CMP_STEPS]
        last = ci == 2
        out.append(row_svg(c, steps, f"rx:{ci}", w, S, labels=last, ledcolor=last, fs=14, topk=STK, botk=STK,
                           style="display:block;margin-bottom:" + ("0" if last else "0")))
    return "".join(out)


def ref_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    t = ledger_table()
    trs = "".join(f'<tr><td>{CLEF_LABEL[c]}</td>' + "".join(f'<td data-clef="{c}" data-led="b{k + 1}">{t[c][0][k]}</td>' for k in range(3)) +
                  "".join(f'<td data-clef="{c}" data-led="a{k + 1}">{t[c][1][k]}</td>' for k in range(3)) + '</tr>' for c in CLEFS)
    return (f'<section class="page doc">{wm}<div class="rule"><h1>Alto Clef Reference</h1><div style="font-family:Oswald;font-weight:300;font-size:13pt">'
            f'Every note from three ledger lines below to three above · brown letters are outside the staff</div></div>'
            f'<div class="refrow"><div class="rt">Alto clef<span>middle C is the middle line</span></div>'
            f'{row_svg("alto", REF_STEPS, "ref:alto", 540, 5.6, labels=True)}</div>'
            f'<div class="refrow"><div class="rt">Same pitches, three clefs<span>alto on top, treble in the middle, bass at the bottom: each column is one sound</span></div>'
            f'<div class="stk">{cmp_stack()}</div></div>'
            f'<h2>Notes on the ledger lines (Below 1 = first ledger line below the staff)</h2>'
            f'<table><tr><th>Clef</th><th>Below 1</th><th>Below 2</th><th>Below 3</th><th>Above 1</th><th>Above 2</th><th>Above 3</th></tr>{trs}</table>'
            f'<h2>Number of ledger lines</h2>'
            f'<table><tr><th>Where the note is</th><th>Ledger lines needed</th></tr>'
            f'<tr><td>Inside the staff, or in the space just above or below it</td><td>0</td></tr>'
            f'<tr><td>On the first ledger line, or in the space beyond it</td><td>1</td></tr>'
            f'<tr><td>On the second ledger line, or in the space beyond it</td><td>2</td></tr>'
            f'<tr><td>On the third ledger line</td><td>3</td></tr></table>'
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
            f'<li>Notes, layouts and answer keys: original work, {BRAND} by {STORE}.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TERMS}")}</section>')



# ------------------------------------------------------------------ cover + preview squares
COVER_CSS = """
.cover .blk { position: absolute; left: 0; right: 0; top: 626px; height: 290px; background: ACCENT; }
.cover .rbn { position: absolute; top: 24px; height: 52px; width: 262px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 34px;
              text-align: center; border-radius: 9px; line-height: 52px; white-space: nowrap; }
.cover .ccard, .cover .strip { position: absolute; background: #fff; border: 3px solid #000; border-radius: 14px; }
.cover .ccard { top: 90px; width: 290px; height: 318px; padding: 12px 13px 8px; }
.cover .ccard svg, .cover .strip svg { display: block; width: 100%; height: auto; }
.cover .pill { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 25px; padding: 3px 12px 4px;
               border-radius: 6px; white-space: nowrap; line-height: 1.1; letter-spacing: .03em; }
.cover .cap { font-family: 'Oswald'; font-weight: 300; font-size: 25px; text-align: center; line-height: 1.1; white-space: nowrap; margin-top: 2px; }
.cover .cap b { display: block; font-weight: 700; font-size: 28px; margin-bottom: 2px; letter-spacing: .02em; }
.cover .strip { left: 40px; top: 422px; width: 716px; height: 214px; display: flex; align-items: center; padding: 8px 14px; gap: 10px; }
.cover .strip .sw { flex: 0 0 168px; text-align: center; font-family: 'Oswald'; white-space: nowrap; }
.cover .strip .sw .pill { font-size: 25px; }
.cover .strip .sw .wd { font-weight: 700; font-size: 50px; letter-spacing: .06em; margin-top: 10px; line-height: 1; }
.cover .strip .sw .wc { font-weight: 300; font-size: 25px; margin-top: 8px; line-height: 1.1; }
.cover .strip .sv { flex: 1 1 auto; }
.cover .mock { position: absolute; left: 782px; top: 424px; width: 176px; transform: rotate(3deg); border: 2px solid #000; box-shadow: 5px 5px 0 #000; background: #fff; z-index: 3; }
.cover .mock img { display: block; width: 100%; }
.cover .t1 { position: absolute; top: 664px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 124px; line-height: 1; letter-spacing: .01em; white-space: nowrap; }
.cover .t2 { position: absolute; top: 804px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 60px; line-height: 1; letter-spacing: .01em; white-space: nowrap; }
""".replace("ACCTXT", ACC_TXT).replace("ACCENT", ACCENT)

COVER_WORD = 0     # index of the secret word shown on the cover (worksheet 8, word row 1)


def cover_word(all_ws):
    wd, steps = all_ws[8]["parts"][0]["items"][COVER_WORD]
    return wd, steps


def cover_body(mock_src, all_ws):
    cards = ""
    for ci, c in enumerate(CLEFS):
        step = step_in(c, pitch_dn("alto", 4))
        svg = row_svg(c, [step], f"ex:cov-mc-{c}", 170, 10.6, labels=False, topk=STK, botk=STK, xpad=24)
        nl = n_ledger(step)
        where = "on the middle line" if 0 <= step <= 8 else f"{nl} ledger line {side_of(step)}"
        cards += (f'<div class="ccard chk" style="left:{40 + ci * 315}px"><span class="pill chk">{c.upper()}</span>'
                  f'{svg}<div class="cap chk"><b>MIDDLE C</b>{where}</div></div>')
    wd, steps = cover_word(all_ws)
    sv = row_svg("alto", steps, "ex:cov-word", 330, 8.2, labels=True, fs=16, topk=STK, botk=STK)
    strip = (f'<div class="strip chk"><div class="sv">{sv}</div><div class="sw"><span class="pill">SECRET WORD</span>'
             f'<div class="wd">{wd}</div><div class="wc">spelled by {len(wd)} notes</div></div></div>')
    return (f'<div class="sq cover"><div class="blk chk" data-edge="1"></div>'
            f'<div class="rbn chk" style="left:40px;background:#000;color:#fff">NO PREP</div>'
            f'<div class="store chk" style="position:absolute;top:30px;left:0;right:0;margin:0 auto;width:max-content">{BRAND}</div>'
            f'<div class="rbn chk" style="right:40px;background:{ACCENT};color:#000;border:3px solid #000;line-height:46px">FOR VIOLA</div>'
            f'{cards}{strip}<img class="mock" src="{mock_src}">'
            f'<div class="t1 chk">ALTO CLEF</div><div class="t2 chk">NOTE READING WORKSHEETS</div>'
            f'<div class="band chk" data-edge="1">GRADES 5–9 <em>·</em> {TOTAL_PAGES} PAGES <em>·</em> ANSWER KEYS</div></div>')


INSIDE_ITEMS = [f"{NWS} worksheets: {NSINGLE} in alto clef, {NWS - NSINGLE} with treble and bass clef side by side",
                "Lines, spaces and ledger lines (up to 3 above and 3 below the staff)",
                "Name, count, draw, spell secret words, spot the mistake, same pitch", "Student guide with worked examples",
                "Alto clef reference with the same pitches in treble and bass", "Teacher notes", "Answer keys for every worksheet", "Terms of use and rating page"]


def cover_page(mock_src, all_ws):
    inside = "".join(f"<li>{x}</li>" for x in INSIDE_ITEMS)
    return (f'<section class="page pcover"><div class="sqwrap">{cover_body(mock_src, all_ws)}</div>'
            f'<div class="inside"><h3>Inside · {TOTAL_PAGES} pages</h3><ul>{inside}</ul></div></section>')


def shot(src, width, label=""):
    lab = f'<div class="lbl chk">{label}</div>' if label else ""
    return f'<div style="width:{width}px"><div class="shot chk"><img src="{src}"></div>{lab}</div>'


def preview_square_1(img):
    picks = [4, 8, 11]
    shots = "".join(shot(img[i], 284, f"{n} · {WS_TITLE[n].split(':')[0].replace(' side by side', '')}") for i, n in enumerate(picks))
    lv = "".join(f'<div><b style="font-weight:700">{n}</b> · {escape(WS_TITLE[n].split(":")[0])}</div>' for n in range(1, NWS + 1))
    half = NWS // 2
    cols = (f'<div style="display:grid;grid-template-columns:auto auto;column-gap:36px;font-family:Oswald;font-weight:300;font-size:22px;line-height:1.3;white-space:nowrap">'
            f'<div>{"".join(lv.split("</div>")[i] + "</div>" for i in range(half))}</div>'
            f'<div>{"".join(lv.split("</div>")[i] + "</div>" for i in range(half, NWS))}</div></div>')
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:24px">{NWS} alto clef worksheets</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:10px">Real student pages: ledger lines, secret words, three clefs</div>'
        f'<div style="display:flex;gap:38px;margin-top:26px">{shots}</div>'
        f'<div class="chk" style="margin-top:26px">{cols}</div>'
        f'<div class="band chk" data-edge="1">{NWS} worksheets <em>·</em> {TOTAL_PAGES} pages <em>·</em> grades 5–9</div></div>')


def preview_square_2(img):
    pair = "".join(shot(img[i], 430, lab) for i, lab in ((0, "Alto clef reference"), (1, "Student guide")))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:24px">Two pages to keep handy</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:10px">Middle C is the middle line: alto, treble and bass side by side</div>'
        f'<div style="display:flex;gap:56px;margin-top:30px">{pair}</div>'
        f'<div class="band chk" data-edge="1">Teacher notes <em>·</em> reference <em>·</em> answer keys</div></div>')


SAMPLE_WS = [1, 4, 7, 8, 10, 12]


def sample_svgs(all_ws, n, S=5.0, w=410.0):
    ws = all_ws[n]
    wid = ws["id"]
    out = ""
    if n in WS_STACK:
        part = ws["parts"][0]
        k = 4 if n != 12 else 4
        sS = S if n != 12 else 4.2
        out = stack_svg("sm", wid, "A", 0, part["clefs"], [c[:k] for c in stack_cells(part, 0, k)], sS, "none", w=w, bottom_margin="0")
        return out
    p0 = ws["parts"][0]
    if p0["kind"] == "word":
        for r in range(2):
            steps = p0["items"][r][1]
            cells = [dict(num=k + 1, notes=[s]) for k, s in enumerate(steps)]
            out += cell_row_svg("alto", cells, f"sm:{wid}:{r}", S, w=w, zone="none", numbers=False)
        return out
    if p0["kind"] == "draw":
        cells = [dict(num=k + 1, notes=[s], letter=letter_of("alto", s)) for k, s in enumerate(p0["items"][:6])]
        return cell_row_svg("alto", cells, f"sm:{wid}:0", S, w=w, zone="key", numbers=False)
    cells = part_cells(ws, p0)[:6]
    out = cell_row_svg("alto", cells, f"sm:{wid}:0", S, w=w, zone="none", numbers=False)
    p1 = ws["parts"][1] if len(ws["parts"]) > 1 else None
    if p1 and p1["kind"] == "draw":
        cells = [dict(num=k + 1, notes=[s], letter=letter_of("alto", s)) for k, s in enumerate(p1["items"][:6])]
        out += cell_row_svg("alto", cells, f"sm:{wid}:1", S, w=w, zone="key", numbers=False)
    return out


def preview_square_3(all_ws):
    cards = []
    for n in SAMPLE_WS:
        cards.append(f'<div class="lcard chk"><div class="ct"><b>{n}</b> · {escape(WS_TITLE[n].split(":")[0])}</div>{sample_svgs(all_ws, n)}</div>')
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:62px;margin-top:20px">{len(SAMPLE_WS)} of the {NWS} worksheets</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:8px">A row from each: lines, ledger lines, draw, words, side by side</div>'
        f'<div style="display:grid;grid-template-columns:430px 430px;gap:34px 20px;margin-top:30px;justify-content:center">{"".join(cards)}</div>'
        f'<div class="band chk" data-edge="1">Alto <em>·</em> treble <em>·</em> bass <em>·</em> keys included</div></div>')


# ------------------------------------------------------------------ pages + listing files
def full_pages(all_ws):
    pages = [cover_page("mock.png", all_ws), teacher_page(), guide_page(), ref_page()]
    pages += [ws_page(all_ws[n]) for n in range(1, NWS + 1)]
    pages += [key_page(i, all_ws) for i in range(NKEY)]
    pages.append(terms_page())
    return pages


PREVIEW_PICKS = [("r", 0), ("w", 4), ("w", 8), ("w", 11)]


def preview_pages(all_ws):
    return [ref_page(True) if k == "r" else ws_page(all_ws[n], True) for k, n in PREVIEW_PICKS]


PAGE_LIST = [
    ("Cover", 1),
    ("Teacher notes with a worksheet guide", 1),
    ("Student guide: how to read alto clef, with worked examples", 1),
    ("Alto clef reference, with the same pitches in treble and bass clef", 1),
    (f"Alto clef worksheets 1–{NSINGLE}", NSINGLE),
    (f"Side-by-side clef worksheets {NSINGLE + 1}–{NWS} (alto with treble, alto with bass, all three)", NWS - NSINGLE),
    ("Answer keys (draw-the-note keys show the notes)", NKEY),
    ("Terms of use, credits and rating page", 1),
]
assert sum(n for _, n in PAGE_LIST) == TOTAL_PAGES


def desc_text():
    ladder = "  ".join(f"{n}. {WS_TITLE[n]}" for n in range(1, NWS + 1))
    included = "\n".join(f"• {lab} ({n} page{'s' if n != 1 else ''})" for lab, n in PAGE_LIST)
    return f"""Your violists read treble clef, then freeze when they meet alto clef? These alto clef worksheets teach middle C on the middle line, the lines and spaces, and ledger-line notes above and below the staff, then put alto, treble and bass clef side by side so they see the same pitch written three ways. Alto Clef Note Reading Worksheets for Viola has {NWS} print-and-go worksheets: students name notes, count ledger lines, draw notes, decode secret words, catch mistakes and compare clefs. Low-prep practice for viola and orchestra, general music and band, grades 5–9.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
{included}

THE {NWS} WORKSHEETS
{ladder}

HOW IT WORKS
Teach the counting method with the student guide (middle C is the middle line; two worked ledger-line examples), hand out a worksheet, and check with the answer key. Each page has a name and date line and is built for one class period, a bell ringer, homework or a sub plan. The reference page shows every alto note from three ledger lines below to three above, and the same pitches in treble and bass clef.

GOOD TO KNOW
• Alto clef (the clef violas read): the middle line is middle C, the bottom line is F and the top line is G.
• Ledger lines: up to three above and up to three below the staff.
• Letter names only (no octave numbers). All notes are quarter notes, with no sharps, flats, rests or rhythms, so each page stays about one skill.
• Draw-the-note answer keys show the notes on a staff. Print in black and white.
• Students should already know the letters A to G. No songs, lyrics or copyrighted characters."""


def upload_md():
    included = "\n".join(f"• {lab} ({n} page{'s' if n != 1 else ''})" for lab, n in PAGE_LIST)
    return f"""# UPLOAD: {TITLE} (TpT 177)

These fields follow the order of TpT's "Add a resource" form. Evergreen item: list any time. Follow-on to note naming (the live Note Naming Speed Drills, 043, and Level 2, 164) and to Ledger Lines Note Reading Worksheets (168).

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

6, 7, 8, 9 (the form takes at most four; the cover and description say grades 5–9)

## 4. Subjects

- Music
- Instrumental Music

## 5. Resource type (tags)

- Worksheets
- Printables
- Activities
- Bell Ringers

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
        "tags": ["Worksheets", "Printables", "Activities", "Bell Ringers"],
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
    subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(ws_page_no(10)), "-l", str(ws_page_no(10)), "-singlefile", PDF,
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
RX_STEM = re.compile(rf'<line class="stem" data-dir="(up|down)" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_BAR = re.compile(rf'<line class="bar" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_BARF = re.compile(rf'<line class="barf" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_NUMT = re.compile(rf'<text class="num" x="{NUM}" y="{NUM}"[^>]*font-size="{NUM}">(\d+)</text>')
RX_AL = re.compile(rf'<line class="al" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_AZ = re.compile(rf'<rect class="az" x="{NUM}" y="{NUM}" width="{NUM}" height="{NUM}" fill="#fff"/>')
RX_LAB = re.compile(r'<text class="(pl|dl|kl)" data-item="(\d+)" data-letter="([A-G])"(?: data-side="(\w+)")? x="' + NUM + '" y="' + NUM +
                    r'"[^>]*font-size="' + NUM + r'"[^>]*>([A-G])</text>')
RX_DS = re.compile(r'<text class="ds" x="' + NUM + '" y="' + NUM + r'"[^>]*font-size="' + NUM + r'"[^>]*>([A-Z ]+)</text>')
RX_RL = re.compile(r'<text class="rl" [^>]*>([A-G])</text>')
RX_WL = re.compile(rf'<line class="wl" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')

LINE_LETTERS = {"alto": "FACEG", "treble": "EGBDF", "bass": "GBDFA"}      # bottom to top
SPACE_LETTERS = {"alto": "GBDF", "treble": "FACE", "bass": "ACEG"}
ANCHOR = {"alto": ("C", 4), "treble": ("G", 4), "bass": ("F", 3)}         # C clef -> C4 (middle line), G clef -> G4, F clef -> F3
WANT_ANCHOR_STEP = {"alto": 4, "treble": 2, "bass": 6}
STACK_KINDS = ("sx", "kx")


def overlap(a, b, pad=0.0):
    return not (a[2] + pad <= b[0] or b[2] + pad <= a[0] or a[3] + pad <= b[1] or b[3] + pad <= a[1])


def anchor_dn(clef, step):
    letter, octave = ANCHOR[clef]
    return octave * 7 + LETTERS.index(letter) + (step - WANT_ANCHOR_STEP[clef])


def anchor_name(clef, step):
    return LETTERS[anchor_dn(clef, step) % 7]


def txt_box(x, y, fs, text, tracking=0.0):
    wd = 0.6 * fs * len(text) + tracking * fs * len(text)
    return (x - wd / 2, y - 0.8 * fs, x + wd / 2, y + 0.2 * fs)


def parse_notes(svg_body, S, w, h, ctx):
    """Parse one rendered staff. Returns (notes, labs, errors, geo); every name AND octave is recomputed from drawn geometry only."""
    errs = []
    lines = [float(m.group(2)) for m in RX_SL.finditer(svg_body)]
    if len(lines) != 5:
        return [], [], [f"{ctx}: {len(lines)} staff lines"], {}
    if any(abs((lines[i + 1] - lines[i]) - S) > 0.02 for i in range(4)):
        errs.append(f"{ctx}: staff line spacing is not {S}")
    bottom = max(lines)
    top = min(lines)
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
    ci = int(parts[4]) if kind in STACK_KINDS else 0
    cell_row = kind in ("ws", "kd", "sx", "kx")
    want_nums = cell_row and not (kind in STACK_KINDS and ci > 0)
    bars = sorted(float(m.group(1)) for m in RX_BAR.finditer(svg_body))
    barf = [float(m.group(1)) for m in RX_BARF.finditer(svg_body)]
    nums = [(float(m.group(1)), float(m.group(2)), float(m.group(3)), int(m.group(4))) for m in RX_NUMT.finditer(svg_body)]
    labs, labbox = [], []
    for m in RX_LAB.finditer(svg_body):
        lx, ly, lfs = float(m.group(5)), float(m.group(6)), float(m.group(7))
        labs.append((m.group(1), int(m.group(2)), m.group(3), m.group(4), m.group(8)))
        labbox.append((m.group(1), txt_box(lx, ly, lfs, m.group(8))))
    for m in RX_DS.finditer(svg_body):
        labbox.append(("ds", txt_box(float(m.group(1)), float(m.group(2)), float(m.group(3)), m.group(4), 0.05)))
    als = [tuple(float(m.group(i)) for i in range(1, 5)) for m in RX_AL.finditer(svg_body)]
    azs = [tuple(float(m.group(i)) for i in range(1, 5)) for m in RX_AZ.finditer(svg_body)]
    ncell = len(bars)
    if cell_row:
        if len(barf) != 1 or ncell < 1 or (want_nums and len(nums) != ncell) or (not want_nums and nums):
            errs.append(f"{ctx}: bars/final bar/numbers mismatch ({len(bars)}/{len(barf)}/{len(nums)})")
        if zone in ("ans", "spot") and (len(als) != ncell or len(azs) != ncell):
            errs.append(f"{ctx}: {len(als)} answer lines, {len(azs)} answer zones for {ncell} cells")
        if zone == "spot" and sum(1 for L in labs if L[0] == "pl") != ncell:
            errs.append(f"{ctx}: printed names missing")
        if zone == "draw" and (sum(1 for L in labs if L[0] == "dl") != ncell or len(RX_DS.findall(svg_body)) != ncell):
            errs.append(f"{ctx}: draw labels missing")
        if zone == "key" and sum(1 for L in labs if L[0] == "kl") != ncell:
            errs.append(f"{ctx}: key labels missing")
        for L in labs:
            if L[2] != L[4]:
                errs.append(f"{ctx}: label text {L[4]} differs from data-letter {L[2]}")
    notes, allboxes = [], []
    nts = list(RX_NT.finditer(svg_body))
    if cell_row and zone in ("draw", "blank") and nts:
        errs.append(f"{ctx}: the empty student staff already contains notes")
    base = nums[0][3] if nums else (int(parts[3]) * STACK_PER + 1 if kind == "sx" else 1)
    notebox = []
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
            k = cnum - base
            if not 0 <= k < ncell:
                errs.append(f"{ctx}: item {item} beyond the cells")
            else:
                left_bar = (bars[k - 1] if k > 0 else clef_box[2])
                right_bar = bars[k]
                for bx in boxes:
                    if bx[2] > right_bar - 0.3 * S:
                        errs.append(f"{ctx}: item {item} runs into the barline after it")
                    if bx[0] < left_bar + 0.2 * S:
                        errs.append(f"{ctx}: item {item} runs into the barline or clef before it")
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
        notes.append({"clef": clef, "step": step, "letter": letter, "dn": dn, "item": item, "nled": len(got), "hy": hy, "hx": hx, "boxes": boxes})
    # ---- clearance (>= PAD_PT, i.e. >= 8 px at 250 dpi) between numbers/labels and every glyph: notes, ledger lines, stems, clef, barlines
    glyphs = list(notebox) + [clef_box] + [(bx - 0.08 * S, top, bx + 0.08 * S, top + 4 * S) for bx in bars] + [(bx - 0.25 * S, top, bx + 0.25 * S, top + 4 * S) for bx in barf]
    for nx, ny, nfs, nval in nums:
        nb = (nx, ny - nfs * 0.8, nx + 0.62 * nfs * len(str(nval)), ny)
        for gx in glyphs:
            if overlap(nb, gx, PAD_PT):
                errs.append(f"{ctx}: cell number {nval} is closer than {PAD_PT}pt to a note, clef or barline")
                break
    for lk, lb in labbox:
        for gx in notebox + [clef_box]:
            if overlap(lb, gx, PAD_PT):
                errs.append(f"{ctx}: label ({lk}) closer than {PAD_PT}pt to notation")
                break
    for L in labbox:
        if L[1][0] < 0 or L[1][2] > w or L[1][3] > h + 0.5:
            errs.append(f"{ctx}: label ({L[0]}) leaves the drawing")
    return notes, labs, errs, dict(h=h, S=S, boxes=notebox, w=w, top=top, bottom=bottom, clef=clef)


def anchor_dn_from_clef(clef, off):
    letter, octave = ANCHOR[clef]
    return octave * 7 + LETTERS.index(letter) + off


def verify_geometry_files(names):
    errs, nn = [], 0
    mc = {}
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
            if ctx.startswith("ex:"):
                rl = RX_RL.findall(body)
                if rl and (len(rl) != len(notes) or any(a != n_["letter"] for a, n_ in zip(rl, notes))):
                    errs.append(f"{fn} {ctx}: labels disagree with geometry")
            if ctx.startswith("ex:cov-mc-"):
                mc[ctx] = notes
    return errs, nn, mc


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
    obs = {}        # (wid, part, item number) -> {sub: note}
    obs_sx = {}     # (wid, part, item number) -> {ci: note or None}
    clefs_on = {}   # wid -> set of clefs drawn on its page
    kd = {}
    kx = {}
    groups = {}     # (kind, wid, pl, row) -> [(ci, geo, notes)]
    nnotes = 0
    ledmax = {"above": 0, "below": 0}
    for pm in RX_SVG.finditer(html):
        ctx, S, w, h, body = pm.group(1), float(pm.group(2)), float(pm.group(3)), float(pm.group(4)), pm.group(5)
        notes, labs, e, geo = parse_notes(body, S, w, h, ctx)
        errs += e
        nnotes += len(notes)
        kind = ctx.split(":")[0]
        if kind in ("ws", "sx"):
            wid = ctx.split(":")[1]
            clefs_on.setdefault(wid, set()).add(geo.get("clef"))
            for n_ in notes:
                if n_["step"] > 8:
                    ledmax["above"] = max(ledmax["above"], n_["nled"])
                if n_["step"] < 0:
                    ledmax["below"] = max(ledmax["below"], n_["nled"])
                if n_["letter"] != anchor_name(n_["clef"], n_["step"]) or n_["dn"] != anchor_dn(n_["clef"], n_["step"]):
                    errs.append(f"{ctx}: anchor naming disagrees")
        if kind == "ws":
            _, wid, pl, row, zone = ctx.split(":")
            if geo.get("clef") != "alto":
                errs.append(f"{ctx}: worksheet {wid} must be drawn in alto clef")
            if wid == "W8":
                obs[(wid, pl, "word", int(row) + 1)] = list(notes)
                if not RX_WL.search(body):
                    errs.append(f"{ctx}: no secret-word line")
                continue
            for n_ in notes:
                c = int(re.match(r"\d+", n_["item"]).group())
                sub = n_["item"][len(str(c)):]
                obs.setdefault((wid, pl, c), {})[sub] = n_
            for L in labs:
                obs.setdefault((wid, pl, L[1]), {})["lab_" + L[0]] = L
        elif kind == "sx":
            _, wid, pl, row, ci, zone = ctx.split(":")
            groups.setdefault((kind, wid, pl, row), []).append((int(ci), geo, notes))
            for n_ in notes:
                c = int(n_["item"])
                obs_sx.setdefault((wid, pl, c), {})[int(ci)] = n_
            exp_clef = WS_STACK[int(wid[1:])][int(ci)]
            if geo.get("clef") != exp_clef:
                errs.append(f"{ctx}: staff {ci} of worksheet {wid} must be {exp_clef} clef")
        elif kind == "kd":
            _, wid, pl, row, zone = ctx.split(":")
            for n_ in notes:
                kd.setdefault((wid, pl), {})[(int(row), int(n_["item"]))] = n_
            for L in labs:
                kd.setdefault((wid, pl), {}).setdefault("labels", {})[(int(row), L[1])] = L
        elif kind == "kx":
            _, wid, pl, row, ci, zone = ctx.split(":")
            groups.setdefault((kind, wid, pl, row), []).append((int(ci), geo, notes))
            for n_ in notes:
                kx.setdefault((wid, pl), {}).setdefault(int(n_["item"]), {})[int(ci)] = n_
            for L in labs:
                kx.setdefault((wid, pl), {}).setdefault("labels", {})[L[1]] = L
        elif kind == "ref":
            rl = RX_RL.findall(body)
            if len(rl) != len(notes) or any(a != n_["letter"] for a, n_ in zip(rl, notes)):
                errs.append(f"{ctx}: labels disagree with geometry")
            if [n_["step"] for n_ in notes] != REF_STEPS or geo.get("clef") != "alto":
                errs.append(f"{ctx}: reference notes are not alto steps {REF_STEPS[0]}..{REF_STEPS[-1]}")
            if not any(n_["step"] == 4 and n_["letter"] == "C" and n_["dn"] == 28 for n_ in notes):
                errs.append(f"{ctx}: middle C (C4) should be on the middle line")
        elif kind == "rx":
            groups.setdefault(("rx", "ref", "A", "0"), []).append((int(ctx.split(":")[1]), geo, notes))
        elif kind == "ex":
            rl = RX_RL.findall(body)
            if rl and (len(rl) != len(notes) or any(a != n_["letter"] for a, n_ in zip(rl, notes))):
                errs.append(f"{ctx}: labels disagree with geometry")
            if ctx.startswith("ex:mc-"):
                if len(notes) != 1 or notes[0]["dn"] != 28 or notes[0]["letter"] != "C":
                    errs.append(f"{ctx}: guide example is not middle C (C4)")
    # ---- reference stack: each column is one pitch in all three clefs, and the bottom staff is labelled
    rx = {ci: n_ for ci, _, n_ in groups.get(("rx", "ref", "A", "0"), [])}
    if sorted(rx) != [0, 1, 2]:
        errs.append("reference page: the three-clef comparison is missing a staff")
    else:
        for col in range(len(CMP_STEPS)):
            dns = {rx[i][col]["dn"] for i in range(3)}
            if len(dns) != 1:
                errs.append(f"reference comparison column {col + 1}: the three clefs show different pitches {dns}")
        if [rx[0][i]["step"] for i in range(len(CMP_STEPS))] != CMP_STEPS:
            errs.append("reference comparison: alto staff is not steps 0..8")
        mcs = [rx[i][4] for i in range(3)]
        if [(m["clef"], m["nled"]) for m in mcs] != [("alto", 0), ("treble", 1), ("bass", 1)] or any(m["dn"] != 28 for m in mcs):
            errs.append("reference comparison: middle C is not on the middle line / first ledger line below treble / first ledger line above bass")
    # ---- clearance between stacked staves (>= PAD_PT between glyphs of adjacent staves in the same column range)
    for key, lst in groups.items():
        if key[0] not in ("sx", "kx", "rx"):
            continue
        lst.sort(key=lambda t: t[0])
        off = 0.0
        placed = []
        for ci, geo, notes in lst:
            placed.append([(b[0], b[1] + off, b[2], b[3] + off) for b in geo["boxes"]] + [(2.0, off + geo["top"], geo["w"] - 2, off + geo["bottom"])])
            off += geo["h"]
        for i in range(len(placed) - 1):
            for a in placed[i]:
                for b in placed[i + 1]:
                    if overlap(a, b, PAD_PT):
                        errs.append(f"stack {key}: glyphs of staves {i} and {i + 1} closer than {PAD_PT}pt")
                        break
                else:
                    continue
                break
    for m in re.finditer(r'<td data-clef="(\w+)" data-led="([ab])(\d)">([A-G])</td>', html):
        c, side, k, val = m.group(1), m.group(2), int(m.group(3)), m.group(4)
        step = -2 * k if side == "b" else 8 + 2 * k
        if anchor_name(c, step) != val:
            errs.append(f"ledger table {c} {side}{k}: shows {val}, geometry says {anchor_name(c, step)}")
    if len(re.findall(r'data-led="', html)) != 18:
        errs.append("ledger table does not hold 18 cells")
    # ---- worksheets vs data, then keys vs the drawn pages
    expected_key = {}
    for n, ws in all_ws.items():
        wid = ws["id"]
        for part in ws["parts"]:
            pl, kind, items = part["letter"], part["kind"], part["items"]
            if kind == "word":
                for r, (wd, steps) in enumerate(items, 1):
                    ns = obs.get((wid, pl, "word", r), [])
                    if len(ns) != len(wd):
                        errs.append(f"{wid} word {r}: {len(ns)} notes for {wd}")
                        continue
                    spelled = "".join(x["letter"] for x in sorted(ns, key=lambda x: int(x["item"])))
                    if spelled != wd:
                        errs.append(f"{wid} word {r}: notes spell {spelled}, data says {wd}")
                    if [x["step"] for x in sorted(ns, key=lambda x: int(x["item"]))] != steps:
                        errs.append(f"{wid} word {r}: drawn steps differ from data")
                    expected_key[(wid, pl, r)] = spelled
                allw = [x for r in range(1, len(items) + 1) for x in obs.get((wid, pl, "word", r), [])]
                led = sum(1 for x in allw if x["step"] < 0 or x["step"] > 8)
                if led < 0.5 * len(allw):
                    errs.append(f"{wid}: only {led}/{len(allw)} ledger-zone notes in the words")
                continue
            for i, it in enumerate(items, 1):
                if kind in ("same", "copy", "trio", "odd"):
                    o = obs_sx.get((wid, pl, i), {})
                    clefs = part["clefs"]
                    if kind == "same":
                        na, nb = o.get(0), o.get(1)
                        if not na or not nb or (na["step"], nb["step"]) != tuple(it) or na["clef"] != clefs[0] or nb["clef"] != clefs[1]:
                            errs.append(f"{wid} {pl}{i}: pair differs from data")
                            continue
                        expected_key[(wid, pl, i)] = "S" if na["dn"] == nb["dn"] else "D"
                    elif kind == "copy":
                        na = o.get(0)
                        if not na or na["step"] != it or 1 in o:
                            errs.append(f"{wid} {pl}{i}: alto note differs from data or the target staff is not empty")
                            continue
                        expected_key[(wid, pl, i)] = ("copy", na["dn"], clefs[1])
                    elif kind == "trio":
                        if sorted(o) != [0, 1, 2]:
                            errs.append(f"{wid} {pl}{i}: not drawn in three clefs")
                            continue
                        dns = {o[c_]["dn"] for c_ in o}
                        if len(dns) != 1 or [o[c_]["clef"] for c_ in range(3)] != list(CLEFS):
                            errs.append(f"{wid} {pl}{i}: the three notes are not one pitch (or clefs out of order): {dns}")
                            continue
                        expected_key[(wid, pl, i)] = o[0]["letter"]
                    else:
                        if sorted(o) != [0, 1, 2]:
                            errs.append(f"{wid} {pl}{i}: not drawn in three clefs")
                            continue
                        dns = [o[c_]["dn"] for c_ in range(3)]
                        if len(set(dns)) != 2:
                            errs.append(f"{wid} {pl}{i}: not exactly two equal pitches: {dns}")
                            continue
                        odd = [c_ for c_ in range(3) if dns.count(dns[c_]) == 1][0]
                        expected_key[(wid, pl, i)] = "ATB"[odd]
                    continue
                o = obs.get((wid, pl, i))
                if o is None:
                    errs.append(f"{wid} part {pl} item {i}: not drawn")
                    continue
                if kind in ("name", "count"):
                    nt = o.get("")
                    if not nt or nt["step"] != it:
                        errs.append(f"{wid} {pl}{i}: drawn step differs from data")
                        continue
                    expected_key[(wid, pl, i)] = nt["letter"] if kind == "name" else str(nt["nled"])
                    if kind == "name" and nt["letter"] != letter_of("alto", it):
                        errs.append(f"{wid} {pl}{i}: drawn note reads {nt['letter']}, data says {letter_of('alto', it)}")
                elif kind == "draw":
                    lab = o.get("lab_dl")
                    if not lab or lab[2] != letter_of("alto", it) or lab[3] != tag_of(it):
                        errs.append(f"{wid} {pl}{i}: draw label differs from data")
                    expected_key[(wid, pl, i)] = ("draw", lab[2] if lab else "?", lab[3] if lab else "?")
                elif kind == "spot":
                    nt, lab = o.get(""), o.get("lab_pl")
                    if not nt or not lab:
                        errs.append(f"{wid} {pl}{i}: missing note or printed name")
                        continue
                    expected_key[(wid, pl, i)] = "OK" if lab[2] == nt["letter"] else nt["letter"]
                elif kind == "pair":
                    na, nb = o.get("a"), o.get("b")
                    if not na or not nb or (na["step"], nb["step"]) != tuple(it) or na["step"] == nb["step"]:
                        errs.append(f"{wid} {pl}{i}: pair differs from data")
                        continue
                    expected_key[(wid, pl, i)] = "1" if na["hy"] < nb["hy"] else "2"     # smaller y = higher on the page
            allst = []
            if kind in ("name", "draw", "count"):
                allst = list(items)
            if kind in ("name", "draw") and n in (1, 2, 3, 4, 5):
                want = {1: LINES, 2: SPACES, 3: IN_STAFF, 4: ABOVE, 5: BELOW}[n]
                if set(allst) != set(want):
                    errs.append(f"{wid}: steps must cover exactly {want}")
            if kind in ("name", "draw", "count") and n == 6 and set(allst) != set(LED12):
                errs.append(f"{wid}: steps do not cover all 12 ledger-zone positions")
            if kind == "draw" and n == 7 and set(allst) != set(ALL21):
                errs.append(f"{wid}: worksheet 7 must cover all 21 positions")
            if kind in ("name", "draw") and any(items[i] == items[i + 1] for i in range(len(items) - 1)):
                errs.append(f"{wid}: repeated neighbouring note")
            if kind == "draw":
                seen = {}                      # each (letter, caption) must name exactly one step
                for s in ALL21:
                    seen.setdefault((letter_of("alto", s), tag_of(s)), []).append(s)
                for it in items:
                    if len(seen[(letter_of("alto", it), tag_of(it))]) != 1:
                        errs.append(f"{wid}: draw label for step {it} is ambiguous")
                        break
            if kind == "spot":
                nw = sum(1 for s, p in items if p != letter_of("alto", s))
                if nw != 8 or f"{nw} of the {len(items)} printed names are wrong" not in html:
                    errs.append(f"{wid}: {nw} wrong names, teacher notes must say 8 of 18")
            if kind == "same":
                nsame = sum(1 for a_, b_ in items if pitch_dn(part["clefs"][0], a_) == pitch_dn(part["clefs"][1], b_))
                if nsame != 6:
                    errs.append(f"{wid}: {nsame} same-pitch pairs (want 6 of 12)")
    # ---- keys
    key = {}
    rx_kc = r'<div class="kc" data-ws="(\w+)" data-part="(\w)" data-item="(\d+)" data-ans="(\w+)"><i>(\d+)</i><b>(\w+)</b></div>'
    for m in re.finditer(rx_kc, html):
        wid, pl, item, ans, si, shown = m.group(1), m.group(2), int(m.group(3)), m.group(4), int(m.group(5)), m.group(6)
        if (wid, pl, item) in key:
            errs.append(f"key: {wid}{pl} item {item} twice")
        if si != item or shown != ans:
            errs.append(f"key: {wid}{pl} item {item} shows {shown}/{si}, data {ans}")
        key[(wid, pl, item)] = ans
    if html.count('class="kc"') != len(key):
        errs.append("key: unparsed key cells")
    nd = 0
    for k, v in expected_key.items():
        wid, pl, i = k
        part = [p_ for p_ in all_ws[int(wid[1:])]["parts"] if p_["letter"] == pl][0]
        if isinstance(v, tuple) and v[0] == "draw":
            nd += 1
            _, letter, tag = v
            per = 12 if len(part["items"]) == 12 else 10
            row = (i - 1) // per
            nt = kd.get((wid, pl), {}).get((row, i))
            lab = kd.get((wid, pl), {}).get("labels", {}).get((row, i))
            if not nt or not lab:
                errs.append(f"draw key {wid}{pl} item {i}: note or label missing")
                continue
            if nt["letter"] != letter or tag_of(nt["step"]) != tag or lab[2] != letter:
                errs.append(f"draw key {wid}{pl} item {i}: key note reads {nt['letter']} ({tag_of(nt['step'])}), worksheet asks {letter} ({tag})")
        elif isinstance(v, tuple) and v[0] == "copy":
            nd += 1
            _, dn_alto, target = v
            o = kx.get((wid, pl), {}).get(i, {})
            lab = kx.get((wid, pl), {}).get("labels", {}).get(i)
            na, nb = o.get(0), o.get(1)
            if not na or not nb or not lab:
                errs.append(f"copy key {wid}{pl} item {i}: note or label missing")
                continue
            if na["dn"] != dn_alto or nb["dn"] != dn_alto or nb["clef"] != target or lab[2] != nb["letter"]:
                errs.append(f"copy key {wid}{pl} item {i}: key notes do not show the printed alto pitch in {target} clef")
        else:
            if key.get(k) != v:
                errs.append(f"key {k}: shows {key.get(k)}, drawn worksheet gives {v}")
    nonkey = len([1 for v in expected_key.values() if not isinstance(v, tuple)])
    if len(key) != nonkey:
        errs.append(f"key: {len(key)} text cells for {nonkey} text answers")
    for wid_pl, d in kd.items():
        if len([k for k in d if k != "labels"]) != sum(1 for k, v in expected_key.items() if isinstance(v, tuple) and v[0] == "draw" and k[:2] == wid_pl):
            errs.append(f"draw key {wid_pl}: wrong number of notes")
    for wid_pl, d in kx.items():
        if len([k for k in d if k != "labels"]) != sum(1 for k, v in expected_key.items() if isinstance(v, tuple) and v[0] == "copy" and k[:2] == wid_pl):
            errs.append(f"copy key {wid_pl}: wrong number of columns")
    facts = dict(clefs_on=clefs_on, ledmax=ledmax, html=html, pages=pages)
    return errs, nnotes, len(key) + nd, facts


def verify_claims(facts):
    """Every countable claim in the pages, UPLOAD.md, tpt.json, cover and previews, tested against what is drawn."""
    errs = []
    clefs_on, ledmax, html = facts["clefs_on"], facts["ledmax"], facts["html"]
    n_ws = len(re.findall(r'<section class="page" data-ws="W\d+"', html))
    if n_ws != NWS:
        errs.append(f"claim: {n_ws} worksheet pages drawn, constants say {NWS}")
    single = [w for w, c in clefs_on.items() if c == {"alto"}]
    stacked = {w: c for w, c in clefs_on.items() if len(c) > 1}
    if len(single) != NSINGLE:
        errs.append(f"claim: {len(single)} worksheets are in alto clef alone, claimed {NSINGLE}")
    if len(stacked) != NWS - NSINGLE:
        errs.append(f"claim: {len(stacked)} side-by-side worksheets, claimed {NWS - NSINGLE}")
    want = {"W10": {"alto", "treble"}, "W11": {"alto", "bass"}, "W12": {"alto", "treble", "bass"}}
    for w_, c_ in want.items():
        if clefs_on.get(w_) != c_:
            errs.append(f"claim: {w_} shows clefs {clefs_on.get(w_)}, expected {c_}")
    if ledmax != {"above": 3, "below": 3}:
        errs.append(f"claim: most ledger lines drawn are {ledmax}, claimed up to three above and three below")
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
    t = pages[P_TEACH - 1]
    for need in (f"{NWS} worksheets", f"Worksheets 1–{NSINGLE}", f"{NSINGLE + 1}–{NWS}", f"pages {P_KEY0}–{P_TERMS - 1}", f"page {P_GUIDE}", f"page {P_REF}"):
        if need not in t:
            errs.append(f"teacher notes: missing '{need}'")
    for n in range(1, NWS + 1):
        if f"<td>{n}</td><td>{escape(WS_TITLE[n])}</td><td>{escape(WS_SKILL[n])}</td><td>{ws_page_no(n)}</td>" not in t:
            errs.append(f"teacher notes: row for worksheet {n} wrong")
    for n in range(1, NWS + 1):
        if f"Answer key on page {key_page_of(n)} · Page {ws_page_no(n)}" not in pages[ws_page_no(n) - 1]:
            errs.append(f"worksheet {n}: footer cross-reference wrong")
    # ---- UPLOAD.md and tpt.json
    up = open(UPLOAD).read()
    desc = up.split("## 2. Description")[1].split("## 3.")[0]
    if f"has {NWS} print-and-go worksheets" not in desc:
        errs.append("UPLOAD.md: worksheet count claim missing or wrong")
    if f"({TOTAL_PAGES} pages, PDF" not in desc:
        errs.append("UPLOAD.md: page count claim missing or wrong")
    for need in ("up to three above and up to three below", "middle line is middle C", "the bottom line is F and the top line is G", "All notes are quarter notes"):
        if need not in desc:
            errs.append(f"UPLOAD.md: claim '{need}' missing")
    for lab, n in PAGE_LIST:
        if f"{lab} ({n} page{'s' if n != 1 else ''})" not in desc:
            errs.append(f"UPLOAD.md: page list line '{lab}' wrong")
    # counts in the page list against what is drawn
    cnt = {"alto": len(single), "side": len(stacked), "keys": nkey}
    pl_nums = {lab: n for lab, n in PAGE_LIST}
    if pl_nums[f"Alto clef worksheets 1–{NSINGLE}"] != cnt["alto"] or pl_nums[[k for k in pl_nums if k.startswith("Side-by-side")][0]] != cnt["side"]:
        errs.append("UPLOAD.md: worksheet counts in the page list differ from the drawn pages")
    if pl_nums["Answer keys (draw-the-note keys show the notes)"] != cnt["keys"]:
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
        for m in re.finditer(r"(\d+) (?:alto clef )?worksheets", text):
            if int(m.group(1)) != NWS:
                errs.append(f"{fn}: claims {m.group(1)} worksheets, product has {NWS}")
        if fn == "cover.html":
            if f"{TOTAL_PAGES} PAGES" not in text:
                errs.append("cover: page count missing")
            if "FOR VIOLA" not in text or "ALTO CLEF" not in text:
                errs.append("cover: title words missing")
        if fn == "p3.html":
            m = re.search(r"(\d+) of the (\d+) worksheets", text)
            if not m or int(m.group(1)) != h.count('class="lcard') or int(m.group(2)) != NWS:
                errs.append("p3: headline counts differ from the cards shown")
        if fn == "p1.html":
            if h.count('class="shot') != 3 or f"{NWS} alto clef worksheets" not in text:
                errs.append("p1: shot count or headline wrong")
    # cover: caption counts and the word versus drawn notes
    ch = open(os.path.join(BUILD, "cover.html")).read() if os.path.exists(os.path.join(BUILD, "cover.html")) else ""
    wd = re.search(r'<div class="wd">([A-G]+)</div>', ch)
    cw = re.search(r"spelled by (\d+) notes", ch)
    svgs = {pm.group(1): pm for pm in RX_SVG.finditer(ch)}
    if "ex:cov-word" not in svgs or not wd or not cw:
        errs.append("cover: secret word strip missing")
    else:
        pm = svgs["ex:cov-word"]
        nts, _, _, _ = parse_notes(pm.group(5), float(pm.group(2)), float(pm.group(3)), float(pm.group(4)), "ex:cov-word")
        if "".join(n_["letter"] for n_ in nts) != wd.group(1) or len(nts) != int(cw.group(1)):
            errs.append("cover: word, note count and drawn notes disagree")
        if sum(1 for n_ in nts if n_["nled"]) < 3:
            errs.append("cover: the word strip shows fewer than 3 ledger-line notes")
    for clef in CLEFS:
        pm = svgs.get(f"ex:cov-mc-{clef}")
        if not pm:
            errs.append(f"cover: {clef} middle C card missing")
            continue
        nts, _, _, _ = parse_notes(pm.group(5), float(pm.group(2)), float(pm.group(3)), float(pm.group(4)), f"ex:cov-mc-{clef}")
        if len(nts) != 1 or nts[0]["dn"] != 28 or nts[0]["letter"] != "C":
            errs.append(f"cover: {clef} card is not middle C (C4)")
            continue
        nl = nts[0]["nled"]
        cap = "on the middle line" if nts[0]["step"] == 4 else f"{nl} ledger line {side_of(nts[0]['step'])}"
        if f"</b>{cap}</div>" not in ch:
            errs.append(f"cover: caption for {clef} should read '{cap}'")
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
            others = [c["r"] for c in chk if not c["edge"] and (c["cls"].startswith(("ccard", "strip", "t1", "t2", "rbn", "store")) or " ccard" in c["cls"] or " strip" in c["cls"])]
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
        if not tt.startswith("Alto Clef Note Reading Worksheets for Viola"):
            errs.append("UPLOAD.md: title must lead with Alto Clef Note Reading Worksheets for Viola")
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
    if note_name("alto", 4) != ("C", 4) or note_name("alto", 0) != ("F", 3) or note_name("alto", 8) != ("G", 4):
        errs.append("alto staff: middle line must be C4, bottom line F3, top line G4")
    if note_name("treble", -2) != ("C", 4) or note_name("bass", 10) != ("C", 4):
        errs.append("middle C misplaced on the ledger lines")
    if [letter_of("alto", s) for s in (10, 12, 14)] != list("BDF") or [letter_of("alto", s) for s in (-2, -4, -6)] != list("DBG"):
        errs.append("alto ledger-line landmarks wrong")
    if CLEF_STEP["alto"] != 4:
        errs.append("alto clef must be centred on the middle line")
    e2, nn, nk, facts = verify_html()
    errs += e2
    if facts:
        errs += verify_claims(facts)
    e3, n3, mc = verify_geometry_files(["cover.html", "p3.html"])
    errs += e3
    errs += verify_preview_html()
    errs += verify_pages_layout()
    errs += verify_squares()
    errs += verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        sys.exit(1)
    print(f"CHECK OK: {NWS} worksheets; {nn} rendered notes recomputed from staff geometry (letter and octave) in alto, treble and bass clef "
          f"(clef position, ledger line count/length/centring, quarter-note heads, stems, cells, answer zones, >= {PAD_PT:g} pt clearance of numbers and labels from every glyph, "
          f"stacked-staff clearance; +{n3} on cover/preview); {nk} key entries recomputed from the drawn worksheets (letters, ledger-line counts, words, "
          f"spot-the-mistake verdicts, higher notes, same-pitch verdicts, odd clef out, drawn answer notes); claims (page, worksheet, clef, ledger-line, key counts) "
          f"match the pages; pages inside margins; cover and previews: no overlaps, padding ok; "
          f"PDF {TOTAL_PAGES} Letter pages, preview 4 (one watermark each, no key), fonts embedded; images 2000x2000; UPLOAD.md and tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
