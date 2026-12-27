#!/usr/bin/env python3
"""Music Centers Rotation Kit (TpT 176): build the resource and verify it.

    python3 gen.py            build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check    verify cards, keys, claims, layout, fonts, files

Grades 2-5. Six stations, eight task cards each (48 cards, 8 per page with cut lines):

    1 Rhythm        write the rhythm syllables of a 4/4 bar (cards 1-4); pick the bar that has exactly 4 beats (cards 5-8)
    2 Note names    treble staff: one note (1-4), three notes (5-6), four notes that spell a word (7-8)
    3 Symbols       a dynamic, repeat, fermata, staccato or tempo term with three meanings to choose from
    4 Composing     write a rhythm or a short melody that follows a rule (the key shows a model that follows the rule)
    5 Listening     response cards for one named public-domain piece (no audio included); cards 6-8 fit any piece
    6 Free choice   review: do any five of eight mixed cards

Plus teacher notes, a 6-group rotation chart with a timer guide, six station signs, a student reference page, six
recording sheets (one per station), a two-page answer key and terms.

Accuracy: notation is drawn to SVG with Bravura. --check parses the drawn SVG of every card, key sample and reference
staff back into note names, rhythm tokens and symbol codepoints from the geometry alone, and compares them with the
data, the recording sheets and the answer-key text in the PDF. It also tests the countable claims (stations, cards,
pages, grades, rotation chart, timing totals) and the clearance around time signatures, barlines and noteheads.
"""
import importlib.util
import json
import os
import random
import re
import subprocess
import sys
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(TPT, rel))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


N = _load("notation001", "001-halloween-color-by-note/notation.py")

FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "music-centers-rotation-kit"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#4A5B6D"      # slate (blue-grey): the covers 152-175 use greens, teals, blues, violets, fuchsia, reds, golds, browns; none is a slate grey
LIGHT = "#C3CFDC"       # light tint of the accent: dots on dark bands, text on the slate panel
TINT = "#E4E9EF"
TITLE = "Music Centers Rotation Kit"
LISTING_TITLE = "Music Centers Rotation Kit | 6 Stations, 48 Task Cards, Record Sheets | Gr 2-5"
PRICE = "6.00"
TAGS = ["Centers", "Task Cards", "Activities", "Printables", "Worksheets", "Games"]
SUBJECTS = ["Music"]
GRADES = ["2nd-grade", "3rd-grade", "4th-grade", "5th-grade"]

# ---------------------------------------------------------------- pages
P_COVER, P_TEACH, P_ROT, P_SIGNS, P_REF = 1, 2, 3, 4, 5
P_CARDS = [6, 7, 8, 9, 10, 11]          # one page per station, 8 cards each
P_REC = [12, 13, 14, 15, 16, 17]        # one recording sheet per station
P_KEY = [18, 19]
P_TERMS = 20
TOTAL_PAGES = P_TERMS
NSTATIONS = 6
CARDS_PER_STATION = 8
TOTAL_CARDS = NSTATIONS * CARDS_PER_STATION

STATIONS = [  # number, name, short (cover), what students do
    (1, "Rhythm", "RHYTHM", "Write rhythm syllables and find the full bar"),
    (2, "Note Names", "NOTES", "Name notes on the treble staff"),
    (3, "Symbols and Terms", "SYMBOLS", "Match symbols and terms to their meanings"),
    (4, "Composing", "COMPOSE", "Write a rhythm or a melody that follows a rule"),
    (5, "Listening", "LISTEN", "Respond to one piece of music"),
    (6, "Free Choice", "REVIEW", "Choose five review cards"),
]
PAGE_KEYS = {
    P_COVER: "ROTATION KIT", P_TEACH: "Teacher notes", P_ROT: "Rotation chart", P_SIGNS: "Station signs", P_REF: "Student Reference",
    P_KEY[0]: "Key 1", P_KEY[1]: "Key 2", P_TERMS: "Terms of Use",
}
for _i, _s in enumerate(STATIONS):
    PAGE_KEYS[P_CARDS[_i]] = f"Station {_s[0]} · {_s[1]} · cut on the dashed lines"
    PAGE_KEYS[P_REC[_i]] = f"Recording Sheet {_s[0]} · {_s[1]}"
PREVIEW_PICKS = [P_ROT, P_CARDS[0], P_CARDS[2], P_REC[1]]

# ---------------------------------------------------------------- content: rhythm
CELL = {"Q": (1, "Ta"), "E2": (1, "Ti-ti"), "H": (2, "Ta-a"), "QR": (1, "rest"), "W": (4, "Ta-a-a-a")}
CELL_NAME = {"Q": "quarter note", "E2": "pair of eighth notes", "H": "half note", "QR": "quarter rest", "W": "whole note"}
S1_SYL = [["Q", "Q", "H"], ["E2", "Q", "E2", "Q"], ["H", "Q", "QR"], ["Q", "E2", "QR", "Q"]]
S1_FULL = [  # (bar A, bar B, answer letter)
    (["Q", "E2", "H"], ["Q", "E2", "Q"], "A"),
    (["H", "H", "Q"], ["H", "Q", "Q"], "B"),
    (["E2", "E2", "E2", "E2"], ["E2", "E2", "E2", "Q", "Q"], "A"),
    (["Q", "QR", "Q"], ["Q", "QR", "H"], "B"),
]
S6_FULL = [(["Q", "Q", "QR"], ["Q", "Q", "QR", "Q"], "B"), (["H", "E2", "E2"], ["H", "E2", "E2", "Q"], "A")]
S6_SYL = [["H", "E2", "QR"], ["E2", "Q", "E2", "E2"]]


def beats(cells):
    return sum(CELL[c][0] for c in cells)


def syllables(cells):
    return " ".join(CELL[c][1] for c in cells)


# ---------------------------------------------------------------- content: notes
LETTERS = "CDEFGAB"
S2_SINGLE = ["G4", "D5", "A4", "E5"]
S2_TRIPLE = [["C5", "E4", "A4"], ["D5", "G4", "F5"]]
S2_WORDS = [["F4", "A4", "C5", "E5"], ["B4", "E5", "A4", "D5"]]    # FACE, BEAD
S6_SINGLE = [("F5", ["F", "D", "E"]), ("C4", ["D", "E", "C"])]


def pitch_from_step(step):
    k = LETTERS.index("E") + step
    return f"{LETTERS[k % 7]}{4 + k // 7}"


def staff_step(p):
    return (int(p[1:]) * 7 + LETTERS.index(p[0])) - (4 * 7 + LETTERS.index("E"))


# ---------------------------------------------------------------- content: symbols and terms
# the meaning of each drawn symbol, written independently of the cards (--check compares the two)
MEANING = {"f": "loud", "p": "soft", "mf": "medium loud", "cresc": "gradually louder", "decresc": "gradually softer",
           "repeat": "play the part again", "fermata": "hold it longer", "staccato": "short and detached",
           "Allegro": "fast", "ritardando": "gradually slower"}
S3_CARDS = [  # symbol id, options, correct index
    ("f", ["soft", "loud", "slow"], 1),
    ("p", ["soft", "fast", "loud"], 0),
    ("cresc", ["gradually softer", "gradually louder", "gradually slower"], 1),
    ("repeat", ["play the part again", "stop playing", "play very softly"], 0),
    ("fermata", ["play it short", "skip it", "hold it longer"], 2),
    ("staccato", ["short and detached", "long and smooth", "very loud"], 0),
    ("Allegro", ["slow", "fast", "soft"], 1),
    ("ritardando", ["gradually louder", "gradually slower", "play it again"], 1),
]
S6_SYM = [("mf", ["very loud", "medium loud", "stop"], 1), ("decresc", ["gradually louder", "hold it", "gradually softer"], 2)]
SYM_CP = {"f": 0xE522, "p": 0xE520, "mf": 0xE52D, "fermata": 0xE4C0, "repeat": 0xE041}
SYM_TEXT = {"Allegro", "ritardando"}

# ---------------------------------------------------------------- content: composing
# rule names are checked in --check by independent predicates over what is read back from the drawn model answer
S4_CARDS = [
    dict(kind="rhy", rule="r1", bars=[["Q", "E2", "Q", "Q"]],
         text="Write 1 bar of 4/4. Use quarter notes and at least one pair of eighth notes. Fill all 4 beats.",
         crit="1 bar, 4 beats, quarter notes and at least one pair of eighths"),
    dict(kind="rhy", rule="r2", bars=[["Q", "H", "Q"]],
         text="Write 1 bar of 4/4 with exactly one half note and two quarter notes, in any order.",
         crit="1 bar, 4 beats: one half note and two quarter notes in any order"),
    dict(kind="rhy", rule="r3", bars=[["Q", "QR", "E2", "Q"]],
         text="Write 1 bar of 4/4 with at least one quarter rest and one pair of eighth notes. Fill all 4 beats.",
         crit="1 bar, 4 beats, at least one quarter rest and one pair of eighths"),
    dict(kind="rhy", rule="r4", bars=[["Q", "E2", "H"], ["Q", "E2", "H"]],
         text="Write 2 bars of 4/4. Bar 2 must match bar 1. Use at least two different note or rest values.",
         crit="2 bars, 4 beats each, bar 2 the same as bar 1, at least two different values"),
    dict(kind="mel", rule="m1", pitches=["E4", "G4", "F4", "E4"], heads=["q"] * 4, bars=[4],
         text="Write 4 quarter notes (1 bar of 4/4) using only the notes E, F and G at the bottom of the staff.",
         crit="4 quarter notes, only E, F and G (E on the bottom line, F in the first space, G on the second line)"),
    dict(kind="mel", rule="m2", pitches=["E4", "F4", "G4", "A4"], heads=["q"] * 4, bars=[4],
         text="Write 4 quarter notes (1 bar of 4/4) that go up by step. Each note is the next letter name higher.",
         crit="4 quarter notes, each the next letter name higher (any starting note that fits the staff)"),
    dict(kind="mel", rule="m3", pitches=["C5", "A4", "B4"], heads=["q"] * 3, bars=[4], rest_after=True,
         text="Write the notes C, A, B in that order, then a quarter rest to finish the bar of 4/4.",
         crit="notes C, A, B in that order (any octave on the staff), then a quarter rest"),
    dict(kind="mel", rule="m4", pitches=["G4", "A4", "B4", "C5", "C5"], heads=["q", "q", "q", "q", "w"], bars=[4, 5],
         text="Write 2 bars of 4/4: bar 1 is four quarter notes, bar 2 is one whole note. Use any notes you like.",
         crit="bar 1 four quarter notes, bar 2 one whole note, any pitches"),
]

# ---------------------------------------------------------------- content: listening (one named public-domain piece)
PIECE = "In the Hall of the Mountain King"
COMPOSER = "Edvard Grieg"
PIECE_FACTS = "from Peer Gynt Suite No. 1, written in 1875 (Grieg died in 1907)"
S5_CARDS = [  # text, options (None = open response), correct index
    ("At the very start of the piece the music is:", ["quiet", "loud"], 0),
    ("At the very end of the piece the music is:", ["quiet", "loud"], 1),
    ("From the start to the end, the speed (tempo):", ["gets faster", "gets slower", "stays exactly the same"], 0),
    ("The main melody is heard:", ["only once", "again and again"], 1),
    ("As the piece goes on, more instruments play at the same time:", ["true", "false"], 0),
    ("Write one word that tells the mood of the music you heard.", None, None),
    ("Which part did you like best? Say why in a short sentence.", None, None),
    ("Write one thing you noticed about the music: loud or soft, fast or slow, high or low.", None, None),
]
S5_FACT = [  # why each keyed answer is defensible for the named piece (printed in the key)
    "Grieg marks the opening pianissimo (very soft): low strings and bassoons play the theme quietly.",
    "The piece ends fortissimo (very loud) with the full orchestra.",
    "The tempo speeds up steadily toward the end (the score builds from a march to a very fast finish).",
    "The same short theme returns again and again, each time with more instruments.",
    "Instruments are added little by little until the full orchestra plays.",
]


# ---------------------------------------------------------------- cards (data)
def make_cards():
    cards = []
    for i, cells in enumerate(S1_SYL, 1):
        cards.append(dict(st=1, n=i, kind="syl", bars=[cells], answer=syllables(cells)))
    for i, (a, b, ans) in enumerate(S1_FULL, 5):
        cards.append(dict(st=1, n=i, kind="full", bars=[a, b], answer=ans))
    for i, p in enumerate(S2_SINGLE, 1):
        cards.append(dict(st=2, n=i, kind="notes", pitches=[p], answer=p[0]))
    for i, ps in enumerate(S2_TRIPLE, 5):
        cards.append(dict(st=2, n=i, kind="notes", pitches=ps, answer=" ".join(p[0] for p in ps)))
    for i, ps in enumerate(S2_WORDS, 7):
        cards.append(dict(st=2, n=i, kind="word", pitches=ps, answer="".join(p[0] for p in ps)))
    for i, (sid, opts, ai) in enumerate(S3_CARDS, 1):
        cards.append(dict(st=3, n=i, kind="sym", sym=sid, opts=opts, ai=ai, answer="ABC"[ai] + " " + opts[ai]))
    for i, c in enumerate(S4_CARDS, 1):
        cards.append(dict(st=4, n=i, **c))
    for i, (text, opts, ai) in enumerate(S5_CARDS, 1):
        cards.append(dict(st=5, n=i, kind="listen", text=text, opts=opts, ai=ai,
                          answer=("ABC"[ai] + " " + opts[ai]) if opts else "Answers vary"))
    # station 6: two note cards, two full-bar cards, two symbol cards, two syllable cards (different items from stations 1-5)
    (p1, o1), (p2, o2) = S6_SINGLE
    cards.append(dict(st=6, n=1, kind="note3", pitches=[p1], opts=o1, ai=o1.index(p1[0]), answer=p1[0]))
    cards.append(dict(st=6, n=2, kind="note3", pitches=[p2], opts=o2, ai=o2.index(p2[0]), answer=p2[0]))
    for i, (a, b, ans) in enumerate(S6_FULL, 3):
        cards.append(dict(st=6, n=i, kind="full", bars=[a, b], answer=ans))
    for i, (sid, opts, ai) in enumerate(S6_SYM, 5):
        cards.append(dict(st=6, n=i, kind="sym", sym=sid, opts=opts, ai=ai, answer="ABC"[ai] + " " + opts[ai]))
    for i, cells in enumerate(S6_SYL, 7):
        cards.append(dict(st=6, n=i, kind="syl", bars=[cells], answer=syllables(cells)))
    return cards


CARDS = make_cards()


def card_of(st, n):
    return next(c for c in CARDS if c["st"] == st and c["n"] == n)


# ---------------------------------------------------------------- rotation chart and timing
GROUPS = "ABCDEF"


def rotation():
    """Round r (1-6), group g (A-F): station number. A Latin square: every group visits every station once, no station is shared in a round."""
    return [[(g + r) % NSTATIONS + 1 for g in range(NSTATIONS)] for r in range(NSTATIONS)]


ROT = rotation()
PLANS = [  # name, minutes at each station, rounds, moves between rounds (1 minute each), note
    ("One class period", 7, 6, "all six stations in one sitting"),
    ("Short period", 5, 6, "all six stations, quicker stations"),
    ("Two days", 10, 3, "rounds 1-3 one day, rounds 4-6 the next (time is per day)"),
]


def plan_total(mins, rounds):
    return mins * rounds + (rounds - 1)      # one minute to move between rounds


# ---------------------------------------------------------------- rhythm drawing
SPACE = 5.6
STEM_SW = 0.13
BEAM_T = 0.5
HEAD_W = 1.18
INK_TS = (0.08, 1.8)          # x extent of a time-signature digit (spaces)
CP_QH, CP_HH, CP_WH, CP_QR = 0xE0A4, 0xE0A3, 0xE0A2, 0xE4E5
CP_TS4 = 0xE084
REST_INK = (0.004, 1.08)


def fx(v):
    return f"{v:.2f}"


def gtext(cp, x, y, s, cls, fill="#000"):
    return f'<text class="{cls}" x="{fx(x)}" y="{fx(y)}" font-family="Bravura" font-size="{fx(4 * s)}" fill="{fill}">&#x{cp:X};</text>'


def svg_wrap(w, h, body, cls="ns", extra=""):
    return (f'<svg class="{cls}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}pt" height="{h}pt" '
            f'style="display:block;overflow:visible" {extra}>{body}</svg>')


def rhythm_body(bars, W, H, s=SPACE, ts=True, blank=False, fill="#000", lng=4):
    """A one-line rhythm staff with 4/4 at the left, one or more bars and a barline after each. Returns svg body text."""
    ly = H / 2
    sw = STEM_SW * s
    out = [f'<line class="sl" x1="2" y1="{fx(ly)}" x2="{fx(W - 2)}" y2="{fx(ly)}" stroke="#000" stroke-width="{fx(0.16 * s)}"/>']
    x_ts = 5.0
    if ts:
        out.append(gtext(0xE080 + 4, x_ts - INK_TS[0] * s, ly - s, s, "ts"))
        out.append(gtext(CP_TS4, x_ts - INK_TS[0] * s, ly + s, s, "ts"))
    xs = x_ts + INK_TS[1] * s + 10 if ts else 8.0
    xe = W - 3.0
    nb = len(bars)
    bw = (xe - xs) / nb
    longest = max(lng, max((beats(b) for b in bars if b), default=4))
    unit = (bw - 12.0) / longest
    for bi, cells in enumerate(bars):
        bx = xs + bi * bw
        b = 0.0
        for c in cells:
            d = CELL[c][0]
            x0 = bx + 4.0 + b * unit + 0.18 * unit
            if c == "Q":
                out += _qnote(x0, ly, s, sw, fill)
            elif c == "H":
                out.append(gtext(CP_HH, x0, ly, s, "nh", fill))
                out.append(_stem(x0, ly, s, sw, fill))
            elif c == "W":
                out.append(gtext(CP_WH, x0, ly, s, "nh", fill))
            elif c == "QR":
                out.append(gtext(CP_QR, x0 - REST_INK[0] * s, ly, s, "rest", fill))
            elif c == "E2":
                x1 = x0 + 0.5 * unit
                out.append(gtext(CP_QH, x0, ly, s, "nh", fill))
                out.append(gtext(CP_QH, x1, ly, s, "nh", fill))
                sa, sb = x0 + HEAD_W * s - sw / 2, x1 + HEAD_W * s - sw / 2
                out.append(_stem_at(sa, ly, s, sw, fill))
                out.append(_stem_at(sb, ly, s, sw, fill))
                out.append(f'<rect class="beam" x="{fx(sa - sw / 2)}" y="{fx(ly - 3.5 * s)}" width="{fx(sb - sa + sw)}" height="{fx(BEAM_T * s)}" fill="{fill}"/>')
            b += d
        xb = bx + bw - 1.0 if bi < nb - 1 else xe
        out.append(f'<line class="bl" x1="{fx(xb)}" y1="{fx(ly - 1.6 * s)}" x2="{fx(xb)}" y2="{fx(ly + 1.6 * s)}" stroke="#000" '
                   f'stroke-width="{fx(0.16 * s if bi < nb - 1 else 0.3 * s)}"/>')
    return "".join(out)


def _stem_at(x, ly, s, sw, fill):
    return f'<line class="stem" x1="{fx(x)}" y1="{fx(ly - 0.168 * s)}" x2="{fx(x)}" y2="{fx(ly - 3.5 * s)}" stroke="{fill}" stroke-width="{fx(sw)}"/>'


def _stem(x0, ly, s, sw, fill):
    return _stem_at(x0 + HEAD_W * s - sw / 2, ly, s, sw, fill)


def _qnote(x0, ly, s, sw, fill):
    return [gtext(CP_QH, x0, ly, s, "nh", fill), _stem(x0, ly, s, sw, fill)]


def rhythm_svg(bars, W=240, H=44, s=SPACE, extra="", lng=4):
    return svg_wrap(W, H, rhythm_body(bars, W, H, s, lng=lng), cls="rs", extra=extra)


BAR_RE = {
    "head": re.compile(r'<text class="nh" x="([-\d.]+)" y="([-\d.]+)" font-family="Bravura" font-size="[\d.]+" fill="[^"]+">&#x(E0A4|E0A3|E0A2);</text>'),
    "rest": re.compile(r'<text class="rest" x="([-\d.]+)" y="([-\d.]+)" font-family="Bravura" font-size="[\d.]+" fill="[^"]+">&#xE4E5;</text>'),
    "stem": re.compile(r'<line class="stem" x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)" stroke="[^"]+" stroke-width="([\d.]+)"/>'),
    "beam": re.compile(r'<rect class="beam" x="([-\d.]+)" y="([-\d.]+)" width="([\d.]+)" height="([\d.]+)" fill="[^"]+"/>'),
    "bl": re.compile(r'<line class="bl" x1="([-\d.]+)" y1="([-\d.]+)" x2="[-\d.]+" y2="([-\d.]+)" stroke="#000" stroke-width="([\d.]+)"/>'),
    "ts": re.compile(r'<text class="ts" x="([-\d.]+)" y="([-\d.]+)" font-family="Bravura" font-size="[\d.]+" fill="[^"]+">&#x(E08\d);</text>'),
    "sl": re.compile(r'<line class="sl" x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="[-\d.]+"'),
}


def read_rhythm(svg, s=SPACE, want_ts=True):
    """Parse a rhythm svg back into bars of tokens (Q, E2, H, W, QR) using only the drawn geometry. Returns (bars, errors, boxes)."""
    errs = []
    sl = BAR_RE["sl"].findall(svg)
    if len(sl) != 1:
        return None, [f"{len(sl)} staff lines"], []
    ly = float(sl[0][1])
    sw = STEM_SW * s
    heads = sorted((float(x), float(y), g) for x, y, g in BAR_RE["head"].findall(svg))
    rests = sorted((float(x), float(y)) for x, y in BAR_RE["rest"].findall(svg))
    stems = [(float(a), float(b), float(c), float(d), float(w)) for a, b, c, d, w in BAR_RE["stem"].findall(svg)]
    beams = [(float(x), float(y), float(w), float(h)) for x, y, w, h in BAR_RE["beam"].findall(svg)]
    bls = sorted(float(x) for x, _, _, _ in BAR_RE["bl"].findall(svg))
    tss = BAR_RE["ts"].findall(svg)
    boxes = []     # (name, x0, y0, x1, y1) of everything that must keep clear
    if want_ts:
        if len(tss) != 2:
            errs.append(f"{len(tss)} time-signature digits")
        else:
            (xa, ya, ga), (xb, yb, gb) = sorted(tss, key=lambda t: float(t[1]))
            if ga != "E084" or gb != "E084":
                errs.append("time signature is not 4/4")
            if abs(float(ya) - (ly - s)) > 0.05 or abs(float(yb) - (ly + s)) > 0.05:
                errs.append("time-signature digits are not stacked on the staff line")
            for x, y, g in tss:
                boxes.append(("ts", float(x) + 0.08 * s, float(y) - s, float(x) + 1.8 * s, float(y) + s))
    elif tss:
        errs.append("unexpected time signature")
    if not bls:
        errs.append("no barline")
    items = []        # (x, token, ink x0, ink x1)
    used_stems = set()
    for hx, hy, g in heads:
        if abs(hy - ly) > 0.05:
            errs.append(f"notehead at y={hy} is off the line")
        hw = (1.688 if g == "E0A2" else 1.18) * s
        boxes.append(("head", hx, hy - 0.5 * s, hx + hw, hy + 0.5 * s))
        mine = [i for i, st in enumerate(stems) if hx - 0.3 < st[0] < hx + hw + 0.3]
        if g == "E0A2":
            if mine:
                errs.append("a whole note has a stem")
            items.append((hx, "W", hx, hx + hw))
            continue
        if len(mine) != 1:
            errs.append(f"notehead at x={hx}: {len(mine)} stems")
            continue
        i = mine[0]
        used_stems.add(i)
        st = stems[i]
        if abs(st[0] - (hx + hw - sw / 2)) > 0.15 * s:
            errs.append("stem is not on the right edge of the head")
        if not (st[3] < st[1] - 3.0 * s):
            errs.append("stem points the wrong way (stems go up on a one-line staff)")
        if abs(st[3] - (hy - 3.5 * s)) > 0.1 * s:
            errs.append("stem length off")
        inbeam = [b for b in beams if b[0] - 0.01 <= st[0] - sw / 2 + 0.02 and st[0] + sw / 2 - 0.02 <= b[0] + b[2] + 0.01]
        if g == "E0A3":
            items.append((hx, "H", hx, hx + hw))
        elif inbeam:
            items.append((hx, "e", hx, hx + hw))
        else:
            items.append((hx, "Q", hx, hx + hw))
    for rx, ry in rests:
        if abs(ry - ly) > 0.05:
            errs.append("rest is not centred on the line")
        x0 = rx + REST_INK[0] * s
        boxes.append(("rest", x0, ly - 1.5 * s, rx + REST_INK[1] * s, ly + 1.5 * s))
        items.append((rx, "QR", x0, rx + REST_INK[1] * s))
    if len(used_stems) != len(stems):
        errs.append("a stem without a notehead")
    for bx, by, bw, bh in beams:
        covered = [i for i, st in enumerate(stems) if bx - 0.01 <= st[0] - sw / 2 + 0.02 and st[0] + sw / 2 - 0.02 <= bx + bw + 0.01]
        if len(covered) != 2:
            errs.append(f"a beam covers {len(covered)} stems (needs 2)")
    for x in bls:
        boxes.append(("bl", x - 0.1 * s, ly - 1.6 * s, x + 0.1 * s, ly + 1.6 * s))
    items.sort()
    bars = []
    cur = []
    bi = 0
    k = 0
    while k < len(items):
        x, tok, _, _ = items[k]
        while bi < len(bls) - 1 and x > bls[bi]:
            bars.append(cur)
            cur = []
            bi += 1
        if tok == "e":
            if k + 1 >= len(items) or items[k + 1][1] != "e":
                errs.append("a single eighth note without a partner")
                k += 1
                continue
            cur.append("E2")
            k += 2
            continue
        cur.append(tok)
        k += 1
    bars.append(cur)
    while len(bars) < len(bls):
        bars.append([])
    if len(bars) != len(bls):
        errs.append(f"{len(bars)} bars but {len(bls)} barlines")
    # clearance: nothing within 3 pt of anything else (time signature, noteheads, rests, barlines)
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            if a[0] == b[0] == "ts":
                continue
            gx = max(a[1] - b[3], b[1] - a[3])
            gy = max(a[2] - b[4], b[2] - a[4])
            if gx < CLEAR and gy < CLEAR:
                errs.append(f"{a[0]} and {b[0]} are only {max(gx, gy):.1f} pt apart")
    return bars, errs, boxes


CLEAR = 3.0     # points; the brief asks for at least 8 px at 250 dpi (2.3 pt)


# ---------------------------------------------------------------- staff drawing (note names): after item 149, with per-note heads and bars
S_CARD = 7.0


def staff_svg(pitches, x0, yb, s, length, heads=None, start=4.1, labels=None, label_fill=ACCENT, numbers=False, bars=(), rest_after=False, ts=False):
    out = []
    for i in range(5):
        y = yb - i * s
        out.append(f'<line x1="{x0:.2f}" y1="{y:.2f}" x2="{x0 + length:.2f}" y2="{y:.2f}" stroke="#000" stroke-width="{N.STAFF_W * s:.2f}"/>')
    out.append(N.glyph("gClef", x0 + 0.25 * s, yb - s, s))
    area0 = x0 + start * s
    if ts:
        out.append(f'<text class="ts" x="{x0 + 3.7 * s:.2f}" y="{yb - 3 * s:.2f}" font-family="Bravura" font-size="{4 * s:.2f}" fill="#000">&#xE084;</text>')
        out.append(f'<text class="ts" x="{x0 + 3.7 * s:.2f}" y="{yb - s:.2f}" font-family="Bravura" font-size="{4 * s:.2f}" fill="#000">&#xE084;</text>')
        area0 += 2.6 * s
    nn = len(pitches) + (1 if rest_after else 0)
    area = x0 + length - area0 - 0.6 * s
    gap = area / max(1, nn)
    xs = []
    heads = heads or ["q"] * len(pitches)
    for i, p in enumerate(pitches):
        h = "whole" if heads[i] == "w" else "quarter"
        hw = N.GLYPH["noteheadWhole" if h == "whole" else "noteheadBlack"][2][0] * s
        cx = area0 + gap * (i + 0.5)
        out.append(N.note_svg(p, "treble", cx - hw / 2, yb, s, h))
        xs.append(cx)
        if labels is not None:
            out.append(f'<text x="{cx:.2f}" y="{yb + 4.6 * s:.2f}" font-family="Oswald" font-weight="700" font-size="{2.1 * s:.2f}" '
                       f'text-anchor="middle" fill="{label_fill}">{labels[i]}</text>')
        if numbers:
            out.append(f'<text x="{cx:.2f}" y="{yb + 4.3 * s:.2f}" font-family="Oswald" font-weight="500" font-size="{1.55 * s:.2f}" '
                       f'text-anchor="middle" fill="#666">{i + 1}</text>')
    if rest_after:
        cx = area0 + gap * (len(pitches) + 0.5)
        out.append(f'<text class="rest" x="{cx - 0.54 * s:.2f}" y="{yb - 2 * s:.2f}" font-family="Bravura" font-size="{4 * s:.2f}" fill="#000">&#xE4E5;</text>')
    # barlines after the notes whose index is listed in bars (a bar ends after that many notes); the last one is final
    for k, nb in enumerate(bars):
        if nb >= len(pitches) + (1 if rest_after else 0):
            bx = x0 + length - 0.3 * s
            w = 0.3 * s
        else:
            idx = nb - 1
            right = xs[idx + 1] if idx + 1 < len(xs) else xs[idx] + gap
            bx = (xs[idx] + right) / 2
            w = 0.16 * s
        out.append(f'<line class="bar" x1="{bx:.2f}" y1="{yb - 4 * s:.2f}" x2="{bx:.2f}" y2="{yb:.2f}" stroke="#000" stroke-width="{w:.2f}"/>')
    return "".join(out), xs


def read_staff(svgtxt, s):
    """Parse a treble staff back into (pitches, heads, has_rest, bars_after, errors) from the drawn geometry."""
    errs = []
    lines = [(float(a), float(b), float(c), float(d), w) for a, b, c, d, w in
             re.findall(r'<line x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)" stroke="#000" stroke-width="([\d.]+)"/>', svgtxt)]
    staff = sorted({round(l[1], 2) for l in lines if l[4] == f"{N.STAFF_W * s:.2f}" and abs(l[1] - l[3]) < 0.01})
    if len(staff) != 5:
        return None, None, False, [], [f"found {len(staff)} staff lines"]
    gaps = [staff[i + 1] - staff[i] for i in range(4)]
    sp = sum(gaps) / 4
    if max(gaps) - min(gaps) > 0.05:
        errs.append("staff lines unevenly spaced")
    yb = staff[-1]
    clefs = re.findall(r'<text x="([-\d.]+)" y="([-\d.]+)" font-family="Bravura" font-size="([\d.]+)" fill="[^"]+">&#xE050;</text>', svgtxt)
    if len(clefs) != 1 or abs(float(clefs[0][1]) - (yb - sp)) > 0.05:
        errs.append("treble clef is not sitting on the G line (line 2)")
    elif abs(float(clefs[0][2]) - 4 * sp) > 0.05:
        errs.append("treble clef is the wrong size")
    if any(g in svgtxt for g in ("&#xE062;", "&#xE05C;")):
        errs.append("a non-treble clef is drawn")
    heads = sorted((float(x), float(y), g) for x, y, g in
                   re.findall(r'<text x="([-\d.]+)" y="([-\d.]+)" font-family="Bravura" font-size="[\d.]+" fill="[^"]+">&#x(E0A4|E0A2);</text>', svgtxt))
    ledgers = [l for l in lines if l[4] == f"{N.LEDGER_W * s:.2f}"]
    stems = [l for l in lines if l[4] == f"{N.STEM_W * s:.2f}"]
    pitches, kinds = [], []
    for hx, hy, g in heads:
        st = (yb - hy) / (sp / 2)
        if abs(st - round(st)) > 0.02:
            errs.append(f"notehead at y={hy} is between a line and a space")
        st = round(st)
        p = pitch_from_step(st)
        pitches.append(p)
        kinds.append("q" if g == "E0A4" else "w")
        hw = (1.18 if g == "E0A4" else 1.688) * sp
        mine = sorted(round((yb - l[1]) / (sp / 2)) for l in ledgers if l[0] < hx + hw / 2 < l[2])
        want = sorted(list(range(-2, st - 1, -2)) if st <= -2 else list(range(10, st + 1, 2)) if st >= 10 else [])
        if mine != want:
            errs.append(f"{p}: ledger lines at steps {mine}, should be {want}")
        if g == "E0A4":
            st_lines = [l for l in stems if hx - 0.3 < l[0] < hx + hw + 0.3]
            if len(st_lines) != 1:
                errs.append(f"{p}: {len(st_lines)} stems")
            else:
                l = st_lines[0]
                up = min(l[1], l[3]) < hy - sp
                if up != (st < 4):
                    errs.append(f"{p}: stem {'up' if up else 'down'} on the wrong side of the middle line")
                if (up and abs(l[0] - (hx + hw)) > 0.15 * sp) or ((not up) and abs(l[0] - hx) > 0.15 * sp):
                    errs.append(f"{p}: stem on the wrong side of the notehead")
        elif any(hx - 0.3 < l[0] < hx + hw + 0.3 for l in stems):
            errs.append(f"{p}: a whole note has a stem")
    rest = bool(re.search(r'class="rest"[^>]*>&#xE4E5;', svgtxt))
    bars = []
    xs = [h[0] for h in heads]
    for m in re.finditer(r'<line class="bar" x1="([-\d.]+)" y1="([-\d.]+)" x2="[-\d.]+" y2="([-\d.]+)"', svgtxt):
        bx = float(m.group(1))
        bars.append(sum(1 for x in xs if x < bx) + (1 if rest and not [1 for x in xs if x > bx] else 0))
        if abs(float(m.group(3)) - float(m.group(2)) - 4 * sp) > 0.05:
            errs.append("barline is not four spaces tall")
    return pitches, kinds, rest, bars, errs


# ---------------------------------------------------------------- symbols (drawn)
def sym_body(sid, W, H, s=11.0):
    cx, cy = W / 2, H / 2
    if sid in ("f", "p", "mf"):
        cp = SYM_CP[sid]
        box = {"f": (-0.564, -0.608, 1.456, 1.776), "p": (-0.356, -0.568, 1.464, 1.096), "mf": (-0.08, -0.66, 3.272, 1.724)}[sid]
        ox = cx - (box[0] + box[2]) / 2 * s
        oy = cy + (box[1] + box[3]) / 2 * s
        return gtext(cp, ox, oy, s, "sym")
    if sid == "fermata":
        ox = cx - (0.012 + 2.42) / 2 * s
        oy = cy + (-0.012 + 1.322) / 2 * s
        return gtext(SYM_CP[sid], ox, oy, s, "sym")
    if sid in ("cresc", "decresc"):
        x0, x1 = cx - min(62, W * 0.36), cx + min(62, W * 0.36)
        hh = min(15, H * 0.3)
        if sid == "cresc":
            a = [(x0, cy), (x1, cy - hh), (x1, cy + hh)]
            return (f'<line class="hp" x1="{fx(a[0][0])}" y1="{fx(a[0][1])}" x2="{fx(a[1][0])}" y2="{fx(a[1][1])}" stroke="#000" stroke-width="2.4"/>'
                    f'<line class="hp" x1="{fx(a[0][0])}" y1="{fx(a[0][1])}" x2="{fx(a[2][0])}" y2="{fx(a[2][1])}" stroke="#000" stroke-width="2.4"/>')
        a = [(x1, cy), (x0, cy - hh), (x0, cy + hh)]
        return (f'<line class="hp" x1="{fx(a[0][0])}" y1="{fx(a[0][1])}" x2="{fx(a[1][0])}" y2="{fx(a[1][1])}" stroke="#000" stroke-width="2.4"/>'
                f'<line class="hp" x1="{fx(a[0][0])}" y1="{fx(a[0][1])}" x2="{fx(a[2][0])}" y2="{fx(a[2][1])}" stroke="#000" stroke-width="2.4"/>')
    if sid == "repeat":
        sp = min(8.0, H / 5.0)
        yb = cy + 2 * sp
        hl = min(56, W * 0.4)
        out = [f'<line x1="{fx(cx - hl)}" y1="{fx(yb - i * sp)}" x2="{fx(cx + hl)}" y2="{fx(yb - i * sp)}" stroke="#000" stroke-width="{fx(0.16 * sp)}"/>' for i in range(5)]
        ox = cx - (0.004 + 1.468) / 2 * sp
        out.append(gtext(SYM_CP["repeat"], ox, yb, sp, "sym"))
        return "".join(out)
    if sid == "staccato":
        s2 = min(7.0, H / 7.5)
        ly = cy - 0.55 * s2
        sw = N.STEM_W * s2
        hx = cx - HEAD_W * s2 / 2
        return (f'<line x1="{fx(cx - min(40, W * 0.3))}" y1="{fx(ly)}" x2="{fx(cx + min(40, W * 0.3))}" y2="{fx(ly)}" stroke="#000" stroke-width="{fx(0.16 * s2)}"/>'
                + gtext(CP_QH, hx, ly, s2, "sym")
                + _stem_at(hx + HEAD_W * s2 - sw / 2, ly, s2, sw, "#000")
                + gtext(0xE4A3, cx - 0.168 * s2, ly + 1.2 * s2, s2, "sym"))
    if sid in SYM_TEXT:
        return (f'<text class="sym" x="{fx(cx)}" y="{fx(cy + 11)}" text-anchor="middle" font-family="Source Sans 3" font-style="italic" '
                f'font-weight="400" font-size="{fx(min(34, W / (len(sid) * 0.5)))}" fill="#000">{escape(sid)}</text>')
    raise ValueError(sid)


def read_symbol(svg):
    """Which symbol is drawn: identified from the glyph codepoint or the geometry only."""
    cps = re.findall(r'<text class="sym"[^>]*font-family="Bravura"[^>]*>&#x([0-9A-F]+);</text>', svg)
    hp = re.findall(r'<line class="hp" x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)"', svg)
    words = re.findall(r'<text class="sym"[^>]*font-family="Source Sans 3"[^>]*>([^<]+)</text>', svg)
    if hp:
        if len(hp) != 2 or (hp[0][0], hp[0][1]) != (hp[1][0], hp[1][1]):
            return None
        x0, y0, xa, ya = map(float, hp[0])
        xb, yb = float(hp[1][2]), float(hp[1][3])
        # the lines share a start point; if that point is the left end the hairpin opens to the right (crescendo)
        return "cresc" if xa > x0 and xb > x0 else "decresc" if xa < x0 and xb < x0 else None
    if words:
        return words[0].replace("&#x27;", "'")
    codes = {f"{v:X}": k for k, v in SYM_CP.items()}
    if cps and cps[0] in codes:
        return codes[cps[0]]
    if "E4A3" in cps and "E0A4" in cps:
        return "staccato"
    return None


# ---------------------------------------------------------------- html scaffolding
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
.cg { flex: 1; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: repeat(4, 1fr); margin-top: 8pt; border-top: .9pt dashed #444; border-left: .9pt dashed #444; min-height: 0; }
.card { border-right: .9pt dashed #444; border-bottom: .9pt dashed #444; padding: 7pt 9pt 6pt; position: relative; display: flex; flex-direction: column; min-height: 0; overflow: hidden; }
.card .row { display: flex; justify-content: space-between; align-items: center; }
.card .cn { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 13pt; padding: 1pt 8pt 2pt; border-radius: 4pt; letter-spacing: .03em; }
.card .bd { font-family: 'Oswald'; font-weight: 500; font-size: 9pt; letter-spacing: .14em; color: ACCENT; text-transform: uppercase; }
.card .stf { flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; min-height: 0; gap: 3pt; }
.card .brow { display: flex; align-items: center; gap: 9pt; }
.card .brow .lt { flex: 0 0 15pt; width: 15pt; height: 15pt; border-radius: 50%; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 10.5pt; text-align: center; line-height: 16pt; }
.card .ask { display: flex; align-items: center; justify-content: center; gap: 7pt; font-size: 10pt; font-weight: 600; text-align: center; line-height: 1.18; }
.card .opts { display: flex; flex-direction: column; gap: 2pt; align-items: flex-start; align-self: center; }
.card .opts.row3 { flex-direction: row; gap: 8pt; }
.card .op { display: flex; align-items: center; gap: 6pt; font-size: 10pt; line-height: 1.1; }
.card .op b { flex: 0 0 13pt; width: 13pt; height: 13pt; border: 1.3pt solid #000; border-radius: 50%; font-family: 'Oswald'; font-weight: 700; font-size: 8.5pt; text-align: center; line-height: 11.5pt; }
.card .ch { display: inline-block; min-width: 27pt; text-align: center; border: 1.5pt solid #000; border-radius: 14pt; font-family: 'Oswald'; font-weight: 700; font-size: 14pt; padding: 1pt 6pt 2pt; line-height: 1.15; }
.card .lq { font-size: 11.5pt; line-height: 1.25; font-weight: 600; margin-top: 5pt; }
.card .hint { font-size: 8.3pt; color: #444; text-align: center; line-height: 1.2; }
/* record sheets */
.rg { flex: 1; display: grid; grid-template-columns: 1fr; grid-template-rows: repeat(8, 1fr); row-gap: 6pt; margin-top: 8pt; min-height: 0; }
.rr { border: 1.4pt solid #000; border-radius: 8pt; display: flex; align-items: center; gap: 12pt; padding: 0 12pt; min-height: 0; }
.rr .cn { flex: 0 0 auto; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 1pt 9pt 2pt; border-radius: 4pt; }
.rr .ab { display: flex; gap: 9pt; flex: 1; justify-content: flex-start; align-items: center; }
.rr .ab span.bx { width: 34pt; height: 34pt; border: 1.4pt solid #000; border-radius: 6pt; }
.rr .ab span.wl { flex: 1; border-bottom: 1.2pt solid #000; height: 20pt; }
.rr .circ { display: flex; gap: 22pt; align-items: center; flex: 1; justify-content: flex-start; }
.rr .circ span { width: 30pt; height: 30pt; border: 1.5pt solid #000; border-radius: 50%; font-family: 'Oswald'; font-weight: 700; font-size: 14pt; text-align: center; line-height: 28pt; }
.rr .hint { font-size: 8.5pt; color: #444; margin-left: auto; text-align: right; line-height: 1.2; flex: 0 0 auto; }
.rr .blank { flex: 1; display: flex; align-items: center; }
.score { display: flex; gap: 22pt; font-family: 'Oswald'; font-weight: 500; font-size: 12pt; margin: 8pt 0 0; letter-spacing: .04em; text-transform: uppercase; align-items: flex-end; }
.score span.ln { flex: 0 0 .7in; border-bottom: 1pt solid #000; height: 14pt; }
/* answer keys */
.keyt { border-collapse: collapse; width: 100%; table-layout: fixed; margin-bottom: 9pt; }
.keyt th { font-family: 'Oswald'; font-weight: 700; background: #000; color: #fff; text-transform: uppercase; font-size: 11.5pt; padding: 3pt 6pt; letter-spacing: .05em; text-align: left; }
.keyt th small { font-weight: 300; text-transform: none; letter-spacing: 0; font-size: 9.5pt; margin-left: 6pt; }
.keyt td { border-bottom: .8pt solid #bbb; padding: 2.6pt 6pt; font-size: 10.2pt; vertical-align: middle; }
.keyt td.c { font-family: 'Oswald'; font-weight: 700; width: 24pt; }
.keyt td.a { font-family: 'Oswald'; font-weight: 700; color: ACCENT; font-size: 11.5pt; letter-spacing: .04em; }
.keyt td.m { font-size: 9.2pt; }
.kcols { display: flex; gap: 14pt; margin-top: 6pt; }
.kcols > div { flex: 1; min-width: 0; }
/* rotation, signs */
.rot { border-collapse: collapse; width: 100%; margin: 4pt 0 6pt; }
.rot th, .rot td { border: 1.2pt solid #000; text-align: center; padding: 4pt 2pt; font-family: 'Oswald'; font-size: 13pt; }
.rot th { background: #000; color: #fff; font-weight: 700; letter-spacing: .05em; }
.rot td.r { background: TINT; font-weight: 700; width: 70pt; }
.rot td { font-weight: 700; }
.signs { flex: 1; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: repeat(3, 1fr); gap: 9pt; margin-top: 8pt; min-height: 0; }
.sign { border: 1.6pt dashed #444; border-radius: 6pt; padding: 7pt 10pt; display: flex; gap: 10pt; min-height: 0; overflow: hidden; }
.sign .big { flex: 0 0 52pt; height: 52pt; border-radius: 50%; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 34pt; text-align: center; line-height: 54pt; }
.sign .nm { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 20pt; line-height: 1.05; letter-spacing: .02em; }
.sign p { font-size: 12pt !important; line-height: 1.28 !important; margin: 5pt 0 0 !important; }
.sign .need { font-size: 10pt !important; color: #333; font-style: italic; }
.refrow { display: flex; align-items: center; gap: 12pt; margin: 0 0 3pt; }
.cover { padding: 0; }
.cover .ctop { width: 8.5in; }
.cover .ctitle { padding: 0 0.55in; margin-top: 0.1in; }
.cover .ctitle .a1, .cover .ctitle .a2 { font-family: 'Oswald'; font-weight: 700; line-height: .95; letter-spacing: .01em; text-transform: uppercase; white-space: nowrap; }
.cover .ctitle .a1 { font-size: 49pt; margin-top: 22pt; }
.cover .ctitle .a2 { font-size: 73.4pt; }
.cover .ctitle .c { font-family: 'Oswald'; font-weight: 300; font-size: 17pt; margin-top: 8pt; }
.cover .cbadge { position: absolute; right: 0.27in; top: 4.66in; width: 1.5in; height: 1.5in; border-radius: 50%; background: ACCENT; color: #fff; text-align: center;
                 font-family: 'Oswald'; display: flex; flex-direction: column; align-items: center; justify-content: center; }
.cover .cbadge .g { font-weight: 500; font-size: 11pt; letter-spacing: .14em; }
.cover .cbadge .n { font-weight: 700; font-size: 40pt; line-height: 1; }
.cover .cbadge .p { font-weight: 300; font-size: 12pt; letter-spacing: .08em; }
.cover .cstrip { position: absolute; left: 0; right: 0; bottom: 0; height: 0.17in; background: ACCENT; }
""".replace("ACCENT", ACCENT).replace("TINT", TINT)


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


# ---------------------------------------------------------------- cards (html)
CARD_W = 246


def opts_html(opts, row=False):
    return (f'<div class="opts{" row3" if row else ""}">'
            + "".join(f'<div class="op"><b>{"ABC"[i]}</b><span>{escape(o)}</span></div>' for i, o in enumerate(opts)) + '</div>')


def card_inner(c):
    k = c["kind"]
    if k == "syl":
        sv = rhythm_svg(c["bars"], CARD_W, 44, extra=f'data-card="{c["st"]}.{c["n"]}"')
        ask = ('<div class="ask">Write the rhythm syllables, left to right.</div>'
               '<div class="hint">Ta = quarter note · Ti-ti = two eighths · Ta-a = half note · rest = quarter rest</div>')
        return f'<div class="stf">{sv}</div>{ask}'
    if k == "full":
        rows = ""
        for lt, bar in zip("AB", c["bars"]):
            sv = rhythm_svg([bar], CARD_W - 28, 44, extra=f'data-card="{c["st"]}.{c["n"]}{lt}"', lng=max(beats(b) for b in c["bars"]))
            rows += f'<div class="brow"><span class="lt">{lt}</span>{sv}</div>'
        return f'<div class="stf">{rows}</div><div class="ask">Which bar has exactly 4 beats?<span class="ch">A</span>or<span class="ch">B</span></div>'
    if k in ("notes", "word", "note3"):
        s = S_CARD
        body, _ = staff_svg(c["pitches"], 1, 44, s, CARD_W - 2, numbers=(k == "notes" and len(c["pitches"]) > 1))
        sv = svg_wrap(CARD_W, 66, body, extra=f'data-card="{c["st"]}.{c["n"]}" data-s="{s}"')
        if k == "notes":
            m = len(c["pitches"])
            ask = '<div class="ask">Write the note name.</div>' if m == 1 else f'<div class="ask">Write the {m} note names, left to right.</div>'
        elif k == "word":
            ask = '<div class="ask">The 4 notes spell a word. Write the word.</div>'
        else:
            ask = '<div class="ask"><span>Which note name?</span>' + "".join(f'<span class="ch">{x}</span>' for x in c["opts"]) + '</div>'
        return f'<div class="stf">{sv}</div>{ask}'
    if k == "sym":
        sv = svg_wrap(CARD_W - 14, 56, sym_body(c["sym"], CARD_W - 14, 56), cls="ys", extra=f'data-card="{c["st"]}.{c["n"]}"')
        return f'<div class="stf">{sv}</div>{opts_html(c["opts"])}'
    if k == "rhy":
        return f'<div class="lq">{escape(c["text"])}</div><div class="hint" style="margin-top:4pt;text-align:left">Write it on your recording sheet.</div>'
    if k == "mel":
        return f'<div class="lq">{escape(c["text"])}</div><div class="hint" style="margin-top:4pt;text-align:left">Write it on your recording sheet.</div>'
    if k == "listen":
        if c["opts"]:
            return f'<div class="lq">{escape(c["text"])}</div><div style="flex:1;display:flex;align-items:center">{opts_html(c["opts"])}</div>'
        return f'<div class="lq">{escape(c["text"])}</div><div class="hint" style="margin-top:4pt;text-align:left">Write on your recording sheet.</div>'
    raise ValueError(k)


def card_html(c):
    tag = STATIONS[c["st"] - 1][2]
    return (f'<div class="card" data-st="{c["st"]}" data-n="{c["n"]}"><div class="row"><span class="cn">{c["n"]}</span><span class="bd">{tag}</span></div>'
            f'{card_inner(c)}</div><!--/card-->')


def cards_page(i, wm=False):
    st = STATIONS[i]
    cs = [c for c in CARDS if c["st"] == st[0]]
    sub = f"Station {st[0]} · {st[1]} · cut on the dashed lines"
    body = (top(sub, f"Station {st[0]}", st[3])
            + '<div class="main"><div class="cg">' + "".join(card_html(c) for c in cs) + '</div></div>'
            + pgfoot(P_CARDS[i], f"Recording sheet on page {P_REC[i]} · Key on page {key_page_of(st[0])} · "))
    return page(body, wm)


def key_page_of(st):
    return P_KEY[0] if st in (1, 2, 3, 6) else P_KEY[1]


# ---------------------------------------------------------------- recording sheets
def blank_rhythm(nbars):
    W = 150 * nbars + 40
    return svg_wrap(W, 44, rhythm_body([[]] * nbars, W, 44), cls="bk", extra='data-blank="rhythm"')


def blank_treble(nbars):
    s = 6.0
    W = 140 * nbars + 40
    out = []
    yb = 36
    for i in range(5):
        out.append(f'<line x1="2" y1="{yb - i * s}" x2="{W - 2}" y2="{yb - i * s}" stroke="#000" stroke-width="{0.16 * s:.2f}"/>')
    out.append(N.glyph("gClef", 2 + 0.25 * s, yb - s, s))
    out.append(f'<text x="{2 + 4.0 * s:.2f}" y="{yb - 3 * s:.2f}" font-family="Bravura" font-size="{4 * s:.2f}" fill="#000">&#xE084;</text>')
    out.append(f'<text x="{2 + 4.0 * s:.2f}" y="{yb - s:.2f}" font-family="Bravura" font-size="{4 * s:.2f}" fill="#000">&#xE084;</text>')
    xs = 2 + 7.0 * s
    bw = (W - 3 - xs) / nbars
    for b in range(nbars):
        x = xs + (b + 1) * bw
        last = b == nbars - 1
        out.append(f'<line x1="{x - (0.3 * s if last else 0):.2f}" y1="{yb - 4 * s}" x2="{x - (0.3 * s if last else 0):.2f}" y2="{yb}" stroke="#000" stroke-width="{(0.3 if last else 0.16) * s:.2f}"/>')
    return svg_wrap(W, 44, "".join(out), cls="bk", extra='data-blank="treble"')


def record_rows(st):
    rows = []
    cs = [c for c in CARDS if c["st"] == st]
    for c in cs:
        n, k = c["n"], c["kind"]
        cn = f'<span class="cn">{n}</span>'
        if k in ("syl",):
            mid = '<span class="ab"><span class="wl"></span></span>'
            hint = "write the<br>syllables"
        elif k == "full":
            mid = '<span class="circ"><span>A</span><span>B</span></span>'
            hint = "circle the bar<br>with 4 beats"
        elif k in ("notes", "word"):
            m = len(c["pitches"])
            mid = '<span class="ab">' + '<span class="bx"></span>' * m + '</span>'
            hint = "write the<br>letter" if m == 1 else f"write {m}<br>letters"
        elif k == "sym":
            mid = '<span class="circ"><span>A</span><span>B</span><span>C</span></span>'
            hint = "circle the<br>answer"
        elif k == "note3":  # same circled note letters as on the card
            mid = '<span class="circ">' + "".join(f"<span>{o}</span>" for o in c["opts"]) + '</span>'
            hint = "circle the<br>note name"
        elif k == "rhy":
            nb = len(c["bars"])
            mid = f'<span class="blank">{blank_rhythm(nb)}</span>'
            hint = "write your<br>rhythm"
        elif k == "mel":
            nb = len(c["bars"])
            mid = f'<span class="blank">{blank_treble(nb)}</span>'
            hint = "write your<br>notes"
        elif k == "listen":
            if c["opts"]:
                mid = '<span class="circ">' + "".join(f"<span>{'ABC'[i]}</span>" for i in range(len(c["opts"]))) + '</span>'
                hint = "circle the<br>answer"
            else:
                mid = '<span class="ab"><span class="wl"></span></span>'
                hint = "write your<br>answer"
        else:
            raise ValueError(k)
        if st == 6 and k in ("syl",):
            hint = "write the<br>syllables"
        if st == 6 and k == "full":
            hint = "circle the bar<br>with 4 beats"
        rows.append(f'<div class="rr" data-st="{st}" data-n="{n}" data-k="{k}">{cn}{mid}<span class="hint">{hint}</span></div>')
    return rows


def record_page(i, wm=False):
    st = STATIONS[i]
    extra = ""
    if st[0] == 6:
        extra = '<div class="score"><span>Do any 5 cards. Cross out the 3 you skip.</span></div>'
    elif st[0] == 5:
        extra = f'<div class="score"><span>Piece: {escape(PIECE)} by {escape(COMPOSER)}</span></div>'
    else:
        extra = '<div class="score"><span>My score</span><span class="ln"></span><span>/ 8</span></div>'
    body = (top(f"Recording Sheet {st[0]} · {st[1]}", f"Station {st[0]}", "One sheet per student")
            + NAME + extra
            + f'<div class="main"><div class="rg">{"".join(record_rows(st[0]))}</div></div>'
            + pgfoot(P_REC[i], f"Answer key on page {key_page_of(st[0])} · "))
    return page(body, wm)


# ---------------------------------------------------------------- reference page
def ref_rhythm_svg(cells, W=150):
    return rhythm_svg([cells], W, 44, extra='data-ref="rhy"')


REF_S = 4.6


def ref_page(wm=False):
    s = 7.0
    full, _ = staff_svg(["E4", "F4", "G4", "A4", "B4", "C5", "D5", "E5", "F5"], 1, 36, s, 520, heads=["w"] * 9, start=4.4,
                        labels=list("EFGABCDEF"))
    vals = [("Quarter note", "1 beat", "Ta", ["Q"]), ("Two eighth notes", "1 beat", "Ti-ti", ["E2"]), ("Half note", "2 beats", "Ta-a", ["H"]),
            ("Whole note", "4 beats", "Ta-a-a-a", ["W"]), ("Quarter rest", "1 beat of silence", "rest", ["QR"])]
    rows = ""
    for nm, bt, sy, cells in vals:
        sv = svg_wrap(110, 32, rhythm_body([cells], 110, 32, s=REF_S, ts=False), cls="rs", extra='data-ref="rhy"')
        rows += f'<tr><td style="width:122pt">{sv}</td><td><b>{nm}</b></td><td>{bt}</td><td><b>{sy}</b></td></tr>'
    syms = [("f", "forte (f)", "loud"), ("p", "piano (p)", "soft"), ("mf", "mezzo forte (mf)", "medium loud"),
            ("cresc", "crescendo", "gradually louder"), ("decresc", "decrescendo", "gradually softer"),
            ("repeat", "repeat sign", "play the part again"), ("fermata", "fermata", "hold it longer"),
            ("staccato", "staccato dot", "short and detached"), ("Allegro", "Allegro", "fast"), ("ritardando", "ritardando (rit.)", "gradually slower")]

    def srow(sid, nm, mn):
        return (f'<tr><td style="width:78pt;padding:1pt 3pt">{svg_wrap(72, 32, sym_body(sid, 72, 32, 5.5), cls="ys", extra="data-refsym=1")}</td>'
                f'<td><b>{escape(nm)}</b><br>{escape(mn)}</td></tr>')
    left = "".join(srow(*x) for x in syms[:5])
    right = "".join(srow(*x) for x in syms[5:])
    body = (top("Student Reference · rhythm, note names and symbols", "Reference", "Keep it at your station")
            + '<div class="doc main">'
            + '<h2 style="margin-top:8pt">Rhythm <span class="acc">·</span> 4/4 means 4 beats in every bar</h2>'
            + f'<table style="table-layout:auto"><tr><th>Looks like</th><th>Name</th><th>Counts</th><th>Say</th></tr>{rows}</table>'
            + '<h2>Treble staff <span class="acc">·</span> the notes in these cards</h2>'
            + svg_wrap(522, 70, full, extra='data-ref="treble" data-s="7.0"')
            + '<p class="small">Lines, bottom to top: E G B D F. Spaces, bottom to top: F A C E. Middle C sits on a short line below the staff (it appears once, on a review card).</p>'
            + '<h2>Symbols and terms</h2>'
            + f'<div class="cols"><div><table style="table-layout:auto"><tr><th>Symbol</th><th>Meaning</th></tr>{left}</table></div>'
            + f'<div><table style="table-layout:auto"><tr><th>Symbol</th><th>Meaning</th></tr>{right}</table></div></div>'
            + '</div>' + pgfoot(P_REF))
    return page(body, wm, "page doc")


# ---------------------------------------------------------------- teacher, rotation, signs
def teacher_page(wm=False):
    body = (top("Teacher notes", "Teacher", "Read me first")
            + '<div class="doc main"><h2 style="margin-top:10pt">What this is</h2>'
            f'<p>A music center kit for grades 2–5: <b>{NSTATIONS} stations</b>, each with <b>{CARDS_PER_STATION} printable task cards</b> ({TOTAL_CARDS} cards in all), '
            'a recording sheet for every station, a rotation chart for six groups, station signs, and answer keys. '
            'Students rotate in groups of 3–5, so a class of up to about 30 can work at once.</p>'
            '<table><tr><th>Station</th><th>What students do</th><th>Skills</th></tr>'
            '<tr><td><b>1 Rhythm</b></td><td>Write rhythm syllables for a 4/4 bar; pick the bar with exactly 4 beats</td><td>Quarter, eighth and half notes and quarter rests (whole note on the reference page)</td></tr>'
            '<tr><td><b>2 Note Names</b></td><td>Name one, three or four notes on the treble staff</td><td>Lines and spaces, E4 to F5</td></tr>'
            '<tr><td><b>3 Symbols and Terms</b></td><td>Pick the meaning of a symbol or term</td><td>Dynamics, repeat, fermata, staccato, Allegro, ritardando</td></tr>'
            '<tr><td><b>4 Composing</b></td><td>Write a rhythm or melody that follows a rule</td><td>Beats in a bar, steps, note names</td></tr>'
            f'<tr><td><b>5 Listening</b></td><td>Answer questions about one piece: {escape(PIECE)}</td><td>Dynamics, tempo, repetition, texture</td></tr>'
            '<tr><td><b>6 Free Choice</b></td><td>Do any five of eight mixed review cards</td><td>Review of stations 1–3</td></tr></table>'
            '<h2>Before the lesson <span class="acc">·</span> prep is needed</h2><ul>'
            f'<li><b>Print</b> pages {P_ROT}–{P_REF} (chart, signs, reference), the cards on pages {P_CARDS[0]}–{P_CARDS[-1]}, and one recording sheet per student per station (pages {P_REC[0]}–{P_REC[-1]}). Print the answer keys (pages {P_KEY[0]}–{P_KEY[-1]}) for yourself.</li>'
            f'<li><b>Cut</b> the {TOTAL_CARDS} cards on the dashed lines (8 per page). Plan about 15–20 minutes for cutting and sorting, once.</li>'
            '<li><b>Sort</b> each station’s 8 cards into its own envelope, bag or folder, and put the station sign on the table. '
            'Laminating is optional; it helps if you will use the cards again.</li>'
            '<li><b>Pencils</b> are the only supplies for stations 1–4 and 6.</li></ul>'
            '<h2>Station 5 · listening</h2>'
            f'<p>The cards name <b>{escape(PIECE)}</b> by {escape(COMPOSER)} ({escape(PIECE_FACTS)}), which is in the public domain. <b>No audio is included.</b> '
            'Choose one way to run the station:</p><ul>'
            '<li><b>Recording (needs a device):</b> play any recording of the piece at the station, with a speaker or headphones, and let students listen as often as time allows. Check the license of any recording you use. All eight cards work.</li>'
            '<li><b>No technology:</b> perform or sing a short tune for the group yourself at the start of the round, or have a student do it, and use cards 6–8 only (they fit any music). Cards 1–5 are about the Grieg piece and need a recording.</li></ul>'
            f'<p class="small">Skills: the Responding strand of the National Core Arts Standards for music (for example MU:Re7.1) for station 5 and the Performing and Creating strands for the others; '
            f'please match the skills to your own curriculum. No songs, lyrics or copyrighted characters are used. Rotation chart and timing: page {P_ROT}.</p>'
            '</div>' + pgfoot(P_TEACH))
    return page(body, wm, "page doc")


def rotation_page(wm=False):
    head = "".join(f"<th>Group {g}</th>" for g in GROUPS)
    rows = "".join(f'<tr><td class="r">Round {r + 1}</td>' + "".join(f"<td>{ROT[r][g]}</td>" for g in range(NSTATIONS)) + "</tr>" for r in range(NSTATIONS))
    plans = "".join(f"<tr><td><b>{n}</b></td><td>{m} min</td><td>{rd}</td><td>{plan_total(m, rd)} min</td><td>{note}</td></tr>" for n, m, rd, note in PLANS)
    body = (top("Rotation chart and timer guide", "Rotation", f"{NSTATIONS} groups · {NSTATIONS} stations")
            + '<div class="doc main"><h2 style="margin-top:10pt">Rotation chart <span class="acc">·</span> the number is the station</h2>'
            f'<table class="rot"><tr><th></th>{head}</tr>{rows}</table>'
            '<p>Divide the class into six groups of 3–5 students and label each group A to F. In round 1, each group starts at the station shown. '
            'When time is up, every group moves to the station in the next row. Over six rounds, every group visits every station once, and no two groups are ever at the same station.</p>'
            '<h2>Timer guide <span class="acc">·</span> use any timer, bell or chime</h2>'
            f'<table><tr><th>Plan</th><th>At each station</th><th>Rounds</th><th>Time needed</th><th>Notes</th></tr>{plans}</table>'
            '<p class="small">Total = minutes at stations plus one minute to move between rounds. Cards run in number order at each station; a group that finishes early can start on the next card on the recording sheet’s back or do the review cards.</p>'
            '<div class="cols"><div class="box"><h2>Running the rotation</h2><ul style="margin:0">'
            '<li>Hand out one recording sheet per student for the stations they will visit. Students write the card numbers they do on that station’s sheet.</li>'
            '<li>Post the chart where everyone can see it.</li>'
            '<li>Call the move, then wait for every group to be seated before the next round starts.</li></ul></div>'
            '<div class="box"><h2>If your class is different</h2><ul style="margin:0">'
            '<li>Fewer than six groups: make the groups of 5 or 6 and run two copies of the kit side by side, or leave out station 5 or 6 and use the first rounds of the chart.</li>'
            '<li>Two days: use the “Two days” plan and keep each group’s sheets in a folder.</li></ul></div></div>'
            '</div>' + pgfoot(P_ROT))
    return page(body, wm, "page doc")


SIGN_TEXT = [
    ("Clap each bar and say the syllables. Write the syllables for cards 1–4, then circle the bar with 4 beats on cards 5–8.", "Cards 1–8 · recording sheet 1 · pencil"),
    ("Read each staff. Write the letter name of every note. On cards 7–8 the four letters spell a word.", "Cards 1–8 · recording sheet 2 · pencil"),
    ("Read each symbol or term. Circle the letter of its meaning on your sheet.", "Cards 1–8 · recording sheet 3 · pencil"),
    ("Read the rule on each card. Write your own rhythm or melody on your sheet. Check that it follows the rule.", "Cards 1–8 · recording sheet 4 · pencil"),
    (f"Listen to {PIECE}. Answer the questions on the cards on your sheet.", "Cards 1–8 · recording sheet 5 · pencil · a way to play the piece (not included)"),
    ("Pick any 5 cards. Do each one and write the answers on your sheet. Cross out the 3 cards you skip.", "Cards 1–8 · recording sheet 6 · pencil"),
]


def signs_page(wm=False):
    cells = "".join(f'<div class="sign" data-sign="{s[0]}"><div class="big">{s[0]}</div><div><div class="nm">{escape(s[1])}</div>'
                    f'<p>{escape(SIGN_TEXT[i][0])}</p><p class="need">{escape(SIGN_TEXT[i][1])}</p></div></div>' for i, s in enumerate(STATIONS))
    body = (top("Station signs · cut out and put one on each table", "Signs", f"{NSTATIONS} stations")
            + f'<div class="main"><div class="signs">{cells}</div></div>' + pgfoot(P_SIGNS))
    return page(body, wm)


# ---------------------------------------------------------------- answer keys
def key_rows(st):
    return [c for c in CARDS if c["st"] == st]


def sample_svg(c):
    if c["kind"] == "rhy":
        W = 130 * len(c["bars"]) + 40
        return rhythm_svg(c["bars"], W, 44, extra=f'data-sample="{c["n"]}"')
    s = 6.0
    body, _ = staff_svg(c["pitches"], 1, 36, s, 190 if len(c["pitches"]) < 5 else 240, heads=c["heads"], start=4.1, bars=c["bars"], rest_after=c.get("rest_after", False), ts=True)
    return svg_wrap(244, 44, body, extra=f'data-sample="{c["n"]}" data-s="{s}"')


def key_table(st):
    name = STATIONS[st - 1]
    if st == 4:
        rows = "".join(f'<tr><td class="c">{c["n"]}</td><td class="m">{escape(c["crit"])}</td><td>{sample_svg(c)}</td></tr>' for c in key_rows(4))
        return ('<table class="keyt"><colgroup><col style="width:26pt"><col style="width:196pt"><col></colgroup>'
                f'<tr><th colspan="3">Station 4 · Composing<small>accept any answer that follows the rule; a model answer is shown</small></th></tr>{rows}</table>')
    if st == 5:
        rows = ""
        for c in key_rows(5):
            rows += f'<tr><td class="c">{c["n"]}</td><td class="a">{c["answer"] if c["opts"] else "Answers vary"}</td></tr>'
        return (f'<table class="keyt"><colgroup><col style="width:26pt"><col></colgroup>'
                f'<tr><th colspan="2">Station 5 · Listening<small>{escape(PIECE)}</small></th></tr>{rows}</table>')
    rows = "".join(f'<tr><td class="c">{c["n"]}</td><td class="a">{escape(c["answer"])}</td></tr>' for c in key_rows(st))
    sub = {1: "cards 1–4 syllables, 5–8 which bar", 2: "letters, left to right", 3: "letter and meaning", 6: "circled answer"}[st]
    return f'<table class="keyt"><colgroup><col style="width:26pt"><col></colgroup><tr><th colspan="2">Station {st} · {escape(name[1])}<small>{sub}</small></th></tr>{rows}</table>'


def key_pages(wm=False):
    p1 = (top("Answer key · stations 1, 2, 3 and 6", "Key 1", "Stations 1, 2, 3 and 6", ak=True)
          + '<div class="doc main"><div class="kcols"><div>' + key_table(1) + key_table(2) + '</div><div>' + key_table(3) + key_table(6) + '</div></div>'
          '<p class="small">Station 1, cards 1–4: the syllables are Ta (quarter note), Ti-ti (a pair of eighth notes), Ta-a (half note) and “rest” (quarter rest). '
          'Cards 5–8: the bar with the circled letter has exactly 4 beats; the other bar has 3 or 5. Station 2: the letters are the note names, left to right; cards 7 and 8 spell FACE and BEAD. '
          'Station 6: the same rules apply to the matching cards.</p></div>' + pgfoot(P_KEY[0]))
    facts = "".join(f"<li>{escape(t)}</li>" for t in S5_FACT)
    p2 = (top("Answer key · stations 4 and 5", "Key 2", "Stations 4 and 5", ak=True)
          + '<div class="doc main">' + key_table(4)
          + '<div class="kcols"><div style="flex:0 0 46%">' + key_table(5) + '</div><div><p class="small" style="margin:6pt 0 2pt"><b>Why these answers hold for the Grieg piece</b></p>'
          f'<ul class="small" style="margin:0 0 5pt;padding-left:13pt">{facts}</ul>'
          '<p class="small">Cards 6–8 are open: accept any answer a student can support. If you choose a different piece, accept any answer a student can support on every card.</p></div></div></div>'
          + pgfoot(P_KEY[1]))
    return [page(p1, wm, "page doc"), page(p2, wm, "page doc")]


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
            f'<h2>Thank you and please rate this resource</h2><p>If these stations helped your students, please leave a rating on Teachers Pay Teachers: you earn TpT credits for feedback, and it helps other teachers find this resource. '
            f'Follow the {BRAND} store for new music resources.</p>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. If something looks wrong, let me know there and I will fix it.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>The cards, staves, recording sheets, answer keys and cover art: original work, {BRAND} by {STORE}.</li>'
            f'<li>Station 5 names {escape(PIECE)} by {escape(COMPOSER)}, a public-domain composition; no recording is included.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<h2>What is in this file</h2><p>Page 1 cover, page {P_TEACH} teacher notes, page {P_ROT} rotation chart and timer guide, page {P_SIGNS} station signs, page {P_REF} student reference, '
            f'pages {P_CARDS[0]}–{P_CARDS[-1]} the {TOTAL_CARDS} task cards, pages {P_REC[0]}–{P_REC[-1]} recording sheets, pages {P_KEY[0]}–{P_KEY[-1]} answer keys, and page {P_TERMS} these terms.</p>'
            + '</div>' + pgfoot(P_TERMS))
    return page(body, wm, "page doc")


# ---------------------------------------------------------------- cover art: the rotation ring (drawn in code)
import math

RING_W, RING_H = 1000, 620
RING_C = (500.0, 318.0)
RING_R = 214.0
DISC_R = 80.0


def disc_pos(k):      # k = 0..5, station k+1; station 1 upper left, clockwise
    ang = math.radians(-120 + 60 * k)
    return RING_C[0] + RING_R * math.cos(ang), RING_C[1] + RING_R * math.sin(ang)


def disc_art(k, cx, cy):
    s = 6.4
    out = []
    if k == 0:       # rhythm: a quarter note and a beamed pair on one line
        ly = cy - 8
        sw = N.STEM_W * s
        out.append(f'<line x1="{fx(cx - 42)}" y1="{fx(ly)}" x2="{fx(cx + 42)}" y2="{fx(ly)}" stroke="#000" stroke-width="{fx(0.16 * s)}"/>')
        x0 = cx - 33
        out.append(gtext(CP_QH, x0, ly, s, "cg") + _stem(x0, ly, s, sw, "#000"))
        xa, xb = cx - 2, cx + 20
        out.append(gtext(CP_QH, xa, ly, s, "cg") + gtext(CP_QH, xb, ly, s, "cg"))
        sa, sb = xa + HEAD_W * s - sw / 2, xb + HEAD_W * s - sw / 2
        out.append(_stem_at(sa, ly, s, sw, "#000") + _stem_at(sb, ly, s, sw, "#000"))
        out.append(f'<rect x="{fx(sa - sw / 2)}" y="{fx(ly - 3.5 * s)}" width="{fx(sb - sa + sw)}" height="{fx(BEAM_T * s)}" fill="#000"/>')
    elif k == 1:     # note names: clef and a note
        yb = cy + 8
        for i in range(5):
            out.append(f'<line x1="{fx(cx - 42)}" y1="{fx(yb - i * s)}" x2="{fx(cx + 42)}" y2="{fx(yb - i * s)}" stroke="#000" stroke-width="{fx(N.STAFF_W * s)}"/>')
        out.append(N.glyph("gClef", cx - 40, yb - s, s))
        out.append(N.note_svg("D5", "treble", cx + 12, yb, s, "quarter"))
    elif k == 2:     # symbols: forte
        sf = 11.5
        ox = cx - (-0.564 + 1.456) / 2 * sf
        oy = cy - 8 + (-0.608 + 1.776) / 2 * sf
        out.append(gtext(0xE522, ox, oy, sf, "cg"))
    elif k == 3:     # composing: a short rising melody on a staff with no clef
        yb = cy + 8
        for i in range(5):
            out.append(f'<line x1="{fx(cx - 42)}" y1="{fx(yb - i * s)}" x2="{fx(cx + 42)}" y2="{fx(yb - i * s)}" stroke="#000" stroke-width="{fx(N.STAFF_W * s)}"/>')
        for j, p in enumerate(["E4", "G4", "B4"]):
            out.append(N.note_svg(p, "treble", cx - 32 + j * 25, yb, s, "quarter"))
    elif k == 4:     # listening: three sound-wave arcs
        for j, r in enumerate((11, 22, 33)):
            a = math.radians(48)
            x1, y1 = cx - 14 + r * math.cos(-a), cy - 10 + r * math.sin(-a)
            x2, y2 = cx - 14 + r * math.cos(a), cy - 10 + r * math.sin(a)
            out.append(f'<path d="M {fx(x1)} {fx(y1)} A {r} {r} 0 0 1 {fx(x2)} {fx(y2)}" fill="none" stroke="#000" stroke-width="5" stroke-linecap="round"/>')
        out.append(f'<circle cx="{fx(cx - 28)}" cy="{fx(cy - 10)}" r="5.5" fill="#000"/>')
    else:            # free choice: a check mark
        out.append(f'<polyline points="{fx(cx - 26)},{fx(cy - 6)} {fx(cx - 8)},{fx(cy + 12)} {fx(cx + 28)},{fx(cy - 28)}" fill="none" stroke="#000" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(out)


ARROW_HL, ARROW_HW, ARROW_SW = 17.0, 15.0, 9.0
BADGE_OFF, BADGE_R = 59.0, 26.0        # badge centre offset from the disc centre; radius incl. its white ring
ARROW_MARGIN = 6.0                      # design clearance in svg units (1 unit = 2 px on the 2000 px cover)
ARROW_MIN_CLEAR = 4.0                   # --check: >= 8 px at 2000 px


def _pol(r, ang_deg):
    return (RING_C[0] + r * math.cos(math.radians(ang_deg)), RING_C[1] + r * math.sin(math.radians(ang_deg)))


def keepouts():
    """(name, cx, cy, radius) of everything an arrow must stay clear of: discs, their badges (with ring) and the hub."""
    out = [("hub", RING_C[0], RING_C[1], 104 + 2.5)]
    for k in range(6):
        cx, cy = disc_pos(k)
        out.append((f"disc {k + 1}", cx, cy, DISC_R + 2.5))
        out.append((f"badge {k + 1}", cx - BADGE_OFF, cy - BADGE_OFF, BADGE_R))
    return out


def _clear(pts, ko):
    return min(math.hypot(x - cx, y - cy) - rad for x, y in pts for _, cx, cy, rad in ko)


def arrow_geom(k):
    """Radius and start/end angle of arrow k (station k+1 -> k+2): the longest arc, over a few radii, whose drawn
    outline (shaft and head) keeps ARROW_MARGIN from every disc, badge and the hub. Computed, not hand-placed."""
    ko = keepouts()
    lo, hi = -120 + 60 * k, -120 + 60 * (k + 1)
    step = 0.25
    n = int((hi - lo) / step)
    best = None
    for r in [RING_R + d for d in range(-8, 41, 2)]:
        d = ARROW_HL / r * 180 / math.pi
        shaft = []
        for i in range(n + 1):
            ang = lo + i * step
            pts = [_pol(r + o, ang) for o in (-ARROW_SW / 2, 0, ARROW_SW / 2)]
            shaft.append(_clear(pts, ko) >= ARROW_MARGIN)
        for j in range(n + 1):
            a1 = lo + j * step
            if a1 - d < lo:
                continue
            tip, bl, br = _pol(r, a1), _pol(r - ARROW_HW, a1 - d), _pol(r + ARROW_HW, a1 - d)
            hp = [(p[0] + (q[0] - p[0]) * t / 10, p[1] + (q[1] - p[1]) * t / 10) for p, q in ((tip, bl), (tip, br), (bl, br)) for t in range(11)]
            if _clear(hp, ko) < ARROW_MARGIN:
                continue
            i = j - int(math.ceil(d / step))
            if i < 0 or not shaft[i]:
                continue
            while i > 0 and shaft[i - 1]:
                i -= 1
            if not all(shaft[i:j - int(math.ceil(d / step)) + 1]):
                continue
            ln = math.radians(a1 - (lo + i * step)) * r
            cand = (round(ln - abs(r - RING_R) * 0.5, 2), r, lo + i * step, a1)
            if best is None or cand > best:
                best = cand
    _, r, a0, a1 = best
    return r, a0, a1


def arrow_outline(k):
    """Sample points on the drawn outline of arrow k (shaft edges, tail, head triangle), for clearance tests."""
    r, a0, a1 = arrow_geom(k)
    return arrow_outline_from(r, a0, a1)


def arrow_outline_from(r, a0, a1):
    d = ARROW_HL / r * 180 / math.pi
    pts = []
    n = 60
    for i in range(n + 1):
        ang = a0 + (a1 - d - a0) * i / n
        for rr in (r - ARROW_SW / 2, r + ARROW_SW / 2):
            pts.append(_pol(rr, ang))
    for rr in [r - ARROW_SW / 2 + ARROW_SW * j / 8 for j in range(9)]:
        pts.append(_pol(rr, a0))
    tip = _pol(r, a1)
    bl, br = _pol(r - ARROW_HW, a1 - d), _pol(r + ARROW_HW, a1 - d)
    for p, q in ((tip, bl), (tip, br), (bl, br)):
        for j in range(21):
            pts.append((p[0] + (q[0] - p[0]) * j / 20, p[1] + (q[1] - p[1]) * j / 20))
    return pts


def ring_svg(w=RING_W, h=RING_H, store=True, ribbons=True):
    o = [f'<rect x="0" y="0" width="{RING_W}" height="{RING_H}" fill="{ACCENT}"/>']
    if store:
        o.append(f'<text class="store" x="44" y="52" font-family="Oswald" font-weight="500" font-size="23" letter-spacing="7" fill="#fff">HUDSON BEAT</text>')
    cx0, cy0 = RING_C
    # arrows: clockwise arcs between neighbouring discs, computed from the disc and badge positions
    for k in range(6):
        r, a0, a1 = arrow_geom(k)
        p0 = _pol(r, a0)
        p1 = _pol(r, a1)
        ps = _pol(r, a1 - ARROW_HL / r * 180 / math.pi)       # shaft ends where the head begins
        o.append(f'<path class="arc" d="M {fx(p0[0])} {fx(p0[1])} A {fx(r)} {fx(r)} 0 0 1 {fx(ps[0])} {fx(ps[1])}" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="butt"/>')
        t = math.radians(a1 + 90)      # tangent direction
        nx, ny = math.cos(math.radians(a1)), math.sin(math.radians(a1))
        tx, ty = math.cos(t), math.sin(t)
        bx, by = p1[0] - tx * ARROW_HL, p1[1] - ty * ARROW_HL
        o.append(f'<polygon class="arc" points="{fx(p1[0])},{fx(p1[1])} {fx(bx + nx * ARROW_HW)},{fx(by + ny * ARROW_HW)} {fx(bx - nx * ARROW_HW)},{fx(by - ny * ARROW_HW)}" fill="#fff"/>')
    for k in range(6):
        cx, cy = disc_pos(k)
        o.append(f'<g class="disc" data-k="{k + 1}"><circle class="dc" cx="{fx(cx)}" cy="{fx(cy)}" r="{DISC_R}" fill="#fff" stroke="#000" stroke-width="5"/>')
        o.append(disc_art(k, cx, cy))
        o.append(f'<text class="dl" x="{fx(cx)}" y="{fx(cy + 57)}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="20" letter-spacing="1.2" fill="#000">{STATIONS[k][2]}</text>')
        bx, by = cx - 59, cy - 59
        o.append(f'<circle class="bdg" cx="{fx(bx)}" cy="{fx(by)}" r="24" fill="#000" stroke="#fff" stroke-width="4"/>')
        o.append(f'<text x="{fx(bx)}" y="{fx(by + 11)}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="32" fill="#fff">{k + 1}</text></g>')
    o.append(f'<circle class="hub" cx="{fx(cx0)}" cy="{fx(cy0)}" r="104" fill="#fff" stroke="#000" stroke-width="5"/>')
    o.append(f'<text x="{fx(cx0)}" y="{fx(cy0 + 24)}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="104" fill="{ACCENT}">6</text>')
    o.append(f'<text x="{fx(cx0)}" y="{fx(cy0 + 62)}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="25" letter-spacing="3" fill="#000">STATIONS</text>')
    if ribbons:
        o.append(f'<g class="rib" transform="rotate(-5 140 134)"><rect x="26" y="108" width="236" height="52" fill="#000"/>'
                 f'<text x="144" y="145" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="31" letter-spacing="1.5" fill="#fff">48 TASK CARDS</text></g>')
        o.append(f'<g class="rib" transform="rotate(4 140 556)"><rect x="22" y="530" width="236" height="52" fill="#000"/>'
                 f'<text x="140" y="567" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="31" letter-spacing="1.5" fill="#fff">KEYS INCLUDED</text></g>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {RING_W} {RING_H}" width="{w}" height="{h}" style="display:block">{"".join(o)}</svg>')


def cover_page():
    return (f'<section class="page cover"><div class="ctop">{ring_svg(w="8.5in", h="5.27in")}</div>'
            f'<div class="ctitle"><div class="a1">Music Centers</div><div class="a2">Rotation Kit</div>'
            f'<div class="c">{NSTATIONS} stations · recording sheets · rotation chart · answer keys</div></div>'
            f'<div class="cbadge"><span class="g">GRADES</span><span class="n">2–5</span><span class="p">{TOTAL_PAGES} PAGES</span></div>'
            f'<div class="cstrip"></div></section>')


PAGE_FUNCS = {P_COVER: lambda wm: cover_page(), P_TEACH: teacher_page, P_ROT: rotation_page, P_SIGNS: signs_page, P_REF: ref_page,
              P_TERMS: terms_page}
for _i, _p in enumerate(P_CARDS):
    PAGE_FUNCS[_p] = (lambda i: lambda wm: cards_page(i, wm))(_i)
for _i, _p in enumerate(P_REC):
    PAGE_FUNCS[_p] = (lambda i: lambda wm: record_page(i, wm))(_i)
PAGE_FUNCS[P_KEY[0]] = lambda wm: key_pages(wm)[0]
PAGE_FUNCS[P_KEY[1]] = lambda wm: key_pages(wm)[1]


def full_pages(wm=False):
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
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 21px; text-align: center; margin-top: 14px; line-height: 1.05; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 18px; margin-top: 2px; }
.stepc { display: flex; flex-direction: column; align-items: center; width: 290px; }
.stepc .num { width: 56px; height: 56px; border-radius: 50%; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 34px; text-align: center; line-height: 58px; margin-bottom: 10px; border: 2px solid #000; }
.stepc .cap { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 24px; margin-top: 16px; text-align: center; }
.stepc .cap span { display: block; font-weight: 300; text-transform: none; font-size: 19px; margin-top: 2px; }
.crop { width: 290px; height: 420px; overflow: hidden; background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; }
.crop img { position: absolute; display: block; }
.cov { position: absolute; left: 0; top: 16px; width: 1000px; height: 620px; }
.hd2 { position: absolute; left: 46px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 120px; line-height: .95; letter-spacing: .01em; white-space: nowrap; }
.sb { position: absolute; left: 48px; font-family: 'Oswald'; font-weight: 300; font-size: 30px; white-space: nowrap; }
.badge { border: 7px solid #fff; position: absolute; width: 176px; height: 176px; border-radius: 50%; background: ACCENT; color: #fff; text-align: center; display: flex; flex-direction: column; align-items: center; justify-content: center; font-family: 'Oswald'; }
.badge .g { font-weight: 500; font-size: 22px; letter-spacing: .16em; }
.badge .n { font-weight: 700; font-size: 70px; line-height: 1; }
.badge .p { font-weight: 300; font-size: 22px; letter-spacing: .08em; }
.strip { position: absolute; left: 0; right: 0; height: 18px; background: ACCENT; }
""".replace("ACCENT", ACCENT).replace("LIGHTC", LIGHT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'html,body{{margin:0;background:#fff;font-family:"Source Sans 3",sans-serif}}{SQ_CSS}</style></head><body>'
            '<div style="position:absolute;opacity:0"><span style="font-family:\'Source Sans 3\';font-weight:700">x</span><span style="font-family:\'Source Sans 3\';font-style:italic">x</span>'
            '<span style="font-family:\'Source Sans 3\';font-weight:600">x</span><span style="font-family:Bravura">&#xE0A4;</span></div>'
            f'{body}</body></html>')


def cover_square():
    ring = ring_svg(w=1000, h=620)
    return sq_doc(
        '<div class="sq" style="display:block">'
        f'<div class="cov">{ring}</div>'
        '<div class="hd2" style="top:664px;font-size:80px">Music Centers</div>'
        '<div class="hd2" style="top:758px">Rotation Kit</div>'
        '<div class="sb" style="top:890px">6 stations · recording sheets · rotation chart · keys</div>'
        f'<div class="badge" style="right:32px;top:564px"><span class="g">GRADES</span><span class="n">2–5</span><span class="p">{TOTAL_PAGES} PAGES</span></div>'
        '<div class="strip" style="bottom:0"></div></div>')


def shots_row(imgs, caps, width=290, gap=26):
    cols = "".join(
        f'<div style="width:{width}px;display:flex;flex-direction:column;align-items:center"><div class="shot"><img src="{imgs[i]}"></div>'
        f'<div class="lbl">{caps[i][0]}<span>{caps[i][1]}</span></div></div>' for i in range(len(imgs)))
    return f'<div style="display:flex;gap:{gap}px;align-items:flex-start;justify-content:center">{cols}</div>'


def preview_square_1(imgs):
    caps = [(f"{s[0]} {s[1]}", f"{CARDS_PER_STATION} cards") for s in STATIONS]
    tiles = "".join(
        f'<div style="width:236px;display:flex;flex-direction:column;align-items:center"><div class="shot"><img src="{imgs[i]}"></div>'
        f'<div class="lbl">{caps[i][0]}<span>{caps[i][1]}</span></div></div>' for i in range(6))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:76px;margin-top:22px">{TOTAL_CARDS} cards at {NSTATIONS} stations</div>'
        f'<div style="flex:1;display:flex;flex-wrap:wrap;gap:12px 26px;justify-content:center;align-content:center;padding:6px 40px 62px">{tiles}</div>'
        f'<div class="band">Cut on the dashed lines <em>·</em> {CARDS_PER_STATION} cards a page <em>·</em> sort into {NSTATIONS} sets</div></div>')


def crop_box(img, scale_w, ox, oy):
    return f'<div class="crop"><img src="{img}" style="width:{scale_w}px;left:{-ox}px;top:{-oy}px"></div>'


def preview_square_2(crops):
    caps = [("Post the chart", "Six groups, six rounds"), ("Work the cards", "Pencil and recording sheet"), ("Move to the next station", "On your timer signal")]
    cols = "".join(f'<div class="stepc"><div class="num">{i + 1}</div>{crops[i]}<div class="cap">{caps[i][0]}<span>{caps[i][1]}</span></div></div>' for i in range(3))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:72px;margin-top:24px">How the rotation works</div>'
        f'<div class="sub" style="font-size:29px;margin-top:10px">Chart and timer guide are on page {P_ROT}</div>'
        f'<div style="flex:1;display:flex;gap:28px;align-items:center;justify-content:center;padding-bottom:62px">{cols}</div>'
        f'<div class="band">{NSTATIONS} groups <em>·</em> {NSTATIONS} stations <em>·</em> every group at every station</div></div>')


def preview_square_3(imgs):
    caps = [("Station signs", f"One for each of {NSTATIONS} tables"), ("Recording sheet", "One for every station"), ("Student reference", "Rhythm, notes and symbols")]
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:70px;margin-top:26px">Signs, sheets and reference</div>'
        f'<div class="sub" style="font-size:28px;margin-top:10px">Answer keys are included for all {NSTATIONS} stations</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:40px;padding-top:0">{shots_row(imgs, caps, 314, 12)}<div class="sub" style="font-size:30px;margin-top:34px">Plus teacher notes, a rotation chart, {TOTAL_CARDS} task cards and {len(P_KEY)} answer key pages</div></div>'
        f'<div class="band">{TOTAL_PAGES} pages <em>·</em> grades 2–5 <em>·</em> teacher notes and terms</div></div>')


# ---------------------------------------------------------------- listing files
def upload_desc():
    return f"""Short on center ideas that run themselves? This kit gives grades 2–5 six music stations in one rotation: rhythm, note names, symbols and terms, composing, listening and a free-choice review. Every station has eight printable task cards and a recording sheet, and the rotation chart and timer guide keep six groups moving.

The stations are pencil and paper (station 5 needs a way to play one piece of music, or you can run it live). You print, cut and sort the cards once, then the kit works as a full class rotation or as separate centers. Plan about 15–20 minutes to cut and sort.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
• Cover (1 page)
• Teacher notes with set-up and station 5 options (1 page)
• Rotation chart for 6 groups and timer guide (1 page)
• 6 station signs (1 page)
• Student reference: rhythm values, treble staff, symbols and terms (1 page)
• 48 task cards, 8 per station, 8 per page with cut lines (6 pages)
• 6 recording sheets, one per station (6 pages)
• Answer keys with models for the composing cards (2 pages)
• Terms of use and credits (1 page)

THE SIX STATIONS
1. Rhythm: write rhythm syllables for 4/4 bars (quarter, eighth and half notes and quarter rests on the cards; the whole note is on the reference page) and pick the bar with exactly 4 beats.
2. Note names: name notes on the treble staff, E4 to F5, including words spelled with notes.
3. Symbols and terms: forte, piano, crescendo, repeat sign, fermata, staccato, Allegro and ritardando.
4. Composing: write a rhythm or short melody that follows a rule; the key shows a model for each.
5. Listening: eight response cards for {PIECE} by {COMPOSER} (public domain). No audio is included; you choose a recording, or use cards 6–8 with a tune you perform yourself.
6. Free choice: eight mixed review cards; students do any five.

HOW IT WORKS
Divide the class into six groups of 3–5. Each group starts at a different station and moves when your timer sounds, following the chart on page {P_ROT}. Three timing plans are included (all six stations in one period, a shorter version, or two days). Students record their answers on the station's recording sheet, and you check with the key.

• Grades 2–5
• 6 stations, 48 task cards, 6 recording sheets, answer keys
• Prints well in black and white

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this. Follow the Hudson Beat store for new music resources every week."""


def upload_md():
    desc = upload_desc()
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 176)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`.

**Evergreen.** Not tied to a season; build any time. This is a stations kit: six stations of eight cards each, a recording sheet per station and a rotation chart. It does not duplicate the single-skill task card sets (006, 149, 162) or the worksheet packs.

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

2nd, 3rd, 4th, 5th (`2nd-grade` ... `5th-grade` in tpt.json).

## 4. Subjects and tags

- Subjects: {", ".join(SUBJECTS)}
- Tags: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Page count by section (totals {TOTAL_PAGES})

- Cover: 1
- Teacher notes: 1
- Rotation chart and timer guide: 1
- Station signs: 1
- Student reference: 1
- Task cards: 6
- Recording sheets: 6
- Answer keys: 2
- Terms of use and credits: 1
- Total: {TOTAL_PAGES}

## 6. Standards

None cited by code. The teacher notes name the Responding, Performing and Creating strands of the National Core Arts Standards for music (for example MU:Re7.1) and ask teachers to match the skills to their own curriculum.

## 7. Price

**${PRICE}** (paid; {TOTAL_PAGES} pages, 20-page tier).

## 8. Preview

Paid. Preview PDF: rotation chart, a station 1 card page, a station 3 card page and the station 2 recording sheet, all watermarked. The answer keys are not in the preview.

## 9. Before you click publish

- [ ] Nothing seasonal; evergreen.
- The listing does not say nothing needs preparing: the teacher prints, cuts and sorts the cards. Station 5 needs a way to play the named piece (not included) unless the teacher uses the no-technology option.
- All notation is drawn in code and read back by `gen.py --check`; answer keys are computed from the same data.
- Cover art is a ring of the six stations drawn in code (no library picture).
- Open owner question: logo beside HUDSON BEAT (see tpt/STYLE.md).
"""


def tpt_json():
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS, "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png", "thumb2": "preview-1.png",
                  "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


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


CROPS = {  # preview 2: (page, scaled width, x offset, y offset) in 130-dpi page pixels
    "rot": (P_ROT, 640, 30, 120),
    "card": (P_CARDS[0], 640, 20, 150),
    "rec": (P_REC[0], 560, 34, 72),
}


def build():
    from pypdf import PdfReader, PdfWriter
    os.makedirs(BUILD, exist_ok=True)
    full = write("resource.html", html_doc(full_pages(False), TITLE))
    wmh = write("watermarked.html", html_doc(full_pages(True), "Watermarked"))
    render([{"html": full, "pdf": PDF}, {"html": wmh, "pdf": os.path.join(BUILD, "watermarked.pdf")}])
    rd = PdfReader(os.path.join(BUILD, "watermarked.pdf"))
    w = PdfWriter()
    for p in PREVIEW_PICKS:
        w.add_page(rd.pages[p - 1])
    with open(PREVIEW_PDF, "wb") as f:
        w.write(f)
    need = set(P_CARDS) | {P_ROT, P_SIGNS, P_REF, P_REC[0], P_REC[3]}
    for p in sorted(need):
        subprocess.run(["pdftoppm", "-png", "-r", "130", "-f", str(p), "-l", str(p), "-singlefile",
                        os.path.join(BUILD, "watermarked.pdf"), os.path.join(BUILD, f"pg{p}")], check=True)
    crops = [crop_box(f"pg{CROPS[k][0]}.png", CROPS[k][1], CROPS[k][2], CROPS[k][3]) for k in ("rot", "card", "rec")]
    sq = [write("cover.html", cover_square()),
          write("p1.html", preview_square_1([f"pg{p}.png" for p in P_CARDS])),
          write("p2.html", preview_square_2(crops)),
          write("p3.html", preview_square_3([f"pg{P_SIGNS}.png", f"pg{P_REC[3]}.png", f"pg{P_REF}.png"]))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(), f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")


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
        if (pg.classList.contains('cover')) return;
        pg.querySelectorAll('*').forEach(el => {
          if (ft && ft.contains(el)) return;
          if (el.closest('.wm') || el.classList.contains('wm')) return;
          if (el.closest('svg') && !el.matches('svg')) return;
          const r = el.getBoundingClientRect();
          if (r.height === 0 || r.width === 0) return;
          if (r.bottom > ftop - 3) res.push(`page ${i + 1}: ${el.tagName}.${el.className && el.className.baseVal !== undefined ? el.className.baseVal : el.className} bottom is ${(r.bottom - ftop).toFixed(1)}px vs the footer rule (needs <= -3)`);
          if (r.right > pr.right - 0.35 * 96 + 0.5 || r.left < pr.left + 0.35 * 96 - 0.5) res.push(`page ${i + 1}: ${el.tagName}.${el.className && el.className.baseVal !== undefined ? el.className.baseVal : el.className} too close to the page edge`);
        });
        pg.querySelectorAll('.card').forEach(cd => {
          const cr = cd.getBoundingClientRect();
          cd.querySelectorAll('*').forEach(e => {
            if (e.closest('svg') && !e.matches('svg')) return;
            const r = e.getBoundingClientRect();
            if (r.height === 0) return;
            if (r.bottom > cr.bottom - 3 || r.top < cr.top || r.right > cr.right - 2 || r.left < cr.left) res.push(`page ${i + 1}: card ${cd.dataset.n}: ${e.tagName}.${e.className} leaves the card`);
          });
          const row = cd.querySelector('.row'), stf = cd.querySelector('.stf'), ask = cd.querySelector('.ask, .opts');
          if (stf && row && stf.firstElementChild && stf.firstElementChild.getBoundingClientRect().top < row.getBoundingClientRect().bottom + 2) res.push(`page ${i + 1}: card ${cd.dataset.n}: picture touches the number row`);
          if (stf && ask && stf.lastElementChild && stf.lastElementChild.getBoundingClientRect().bottom > ask.getBoundingClientRect().top - 2) res.push(`page ${i + 1}: card ${cd.dataset.n}: picture touches the prompt`);
          cd.querySelectorAll('.brow').forEach(br => {
            const lt = br.querySelector('.lt').getBoundingClientRect(), sv = br.querySelector('svg').getBoundingClientRect();
            if (sv.left - lt.right < 8) res.push(`page ${i + 1}: card ${cd.dataset.n}: bar letter is within 8px of the bar`);
          });
        });
        pg.querySelectorAll('td, th').forEach(td => {
          if (td.scrollWidth > td.clientWidth + 1) res.push(`page ${i + 1}: text overflows a table cell: "${td.innerText.trim().slice(0, 30)}"`);
        });
        pg.querySelectorAll('.rr').forEach(rr => {
          const q = rr.getBoundingClientRect();
          rr.querySelectorAll('*').forEach(e => { if (e.closest('svg') && !e.matches('svg')) return; const r = e.getBoundingClientRect(); if (r.height === 0) return; if (r.right > q.right - 3 || r.bottom > q.bottom || r.top < q.top) res.push(`page ${i + 1}: record row ${rr.dataset.n}: ${e.tagName}.${e.className} leaves the row`); });
        });
        pg.querySelectorAll('.sign').forEach(sg => {
          const q = sg.getBoundingClientRect();
          if (sg.scrollHeight > sg.clientHeight + 1) res.push(`page ${i + 1}: sign ${sg.dataset.sign} text overflows`);
        });
        pg.querySelectorAll('.keyt td svg').forEach(sv => {
          const td = sv.closest('td').getBoundingClientRect(), r = sv.getBoundingClientRect();
          if (r.right > td.right - 2) res.push(`page ${i + 1}: key sample wider than its cell`);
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
    const q = s => [...document.querySelectorAll(s)].map(e => [e, e.getBoundingClientRect()]);
    const hit = (a, b, pad) => !(a.right + pad <= b.left || b.right + pad <= a.left || a.bottom + pad <= b.top || b.bottom + pad <= a.top);
    const band = document.querySelector('.band');
    const bandTop = band ? band.getBoundingClientRect().top : 1000;
    const isCover = !!document.querySelector('.cov');
    const items = q('.rib, .shot, .hd, .sub, .store, .stepc, .lbl, .hd2, .sb, .badge, .crop');
    items.forEach(([e, r]) => {
      if (r.left < 14 || r.right > 986) out.push((e.className.baseVal !== undefined ? e.className.baseVal : e.className) + ' too close to a side edge');
      if (e.scrollWidth > e.clientWidth + 1 && e.matches('.hd,.sub,.hd2,.sb')) out.push('text clipped: ' + e.innerText);
      if (!isCover && r.bottom > bandTop - 6) out.push((e.className || e.tagName) + ' touches the bottom band');
    });
    if (isCover) {
      const t = q('.hd2, .sb');
      for (let i = 0; i < t.length; i++) for (let j = i + 1; j < t.length; j++) if (hit(t[i][1], t[j][1], 8)) out.push('cover text blocks touch: ' + t[i][0].className + ' / ' + t[j][0].className);
      const h = Math.max(...q('.hd2').map(([e]) => parseFloat(getComputedStyle(e).fontSize)));
      if (h < 120) out.push('big title line is under 12% of the height');
      const ribs = q('.rib'), discs = q('.disc'), badges = q('.bdg'), hub = q('.hub');
      ribs.forEach(([e, r]) => discs.forEach(([d, dr]) => { if (hit(r, dr, 10)) out.push('a ribbon is within 10px of a station disc'); }));
      const bg = q('.badge')[0][1];
      discs.forEach(([d, dr]) => { if (hit(bg, dr, 10)) out.push('the badge is within 10px of a disc'); });
      ribs.forEach(([d, dr]) => { if (hit(bg, dr, 10)) out.push('the badge is within 10px of a ribbon'); });
      q('.hd2, .sb').forEach(([e, r]) => { if (hit(bg, r, 8)) out.push('the badge touches the title'); });
      for (let i = 0; i < ribs.length; i++) for (let j = i + 1; j < ribs.length; j++) if (hit(ribs[i][1], ribs[j][1], 6)) out.push('ribbons touch');
      for (let i = 0; i < discs.length; i++) for (let j = i + 1; j < discs.length; j++) if (hit(discs[i][1], discs[j][1], 0)) { /* group boxes can overlap by the badge; circles are checked below */ }
      const st = q('.store')[0][1];
      discs.forEach(([d, dr]) => { if (hit(st, dr, 8)) out.push('the store line touches a disc'); });
      ribs.forEach(([e, r]) => { if (hit(st, r, 8)) out.push('the store line touches a ribbon'); });
      const strip = document.querySelector('.strip').getBoundingClientRect();
      q('.hd2, .sb, .badge').forEach(([e, r]) => { if (r.bottom > strip.top - 10) out.push('text near the bottom strip'); });
      const panel = document.querySelector('.cov').getBoundingClientRect();
      q('.hd2').forEach(([e, r]) => { if (r.top < panel.bottom) out.push('title overlaps the colour panel'); });
    } else {
      const heads = [...document.querySelectorAll('.hd')];
      for (let i = 0; i < heads.length; i++) for (let j = i + 1; j < heads.length; j++) { const a = heads[i].getBoundingClientRect(), c = heads[j].getBoundingClientRect(); if (!(a.bottom <= c.top + 2 || c.bottom <= a.top + 2)) out.push('title lines overlap'); }
    }
    return out;
  });
  console.log(JSON.stringify(r));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
"""


def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(p.split()[0], p.split()[-5]) for p in out]


CARD_RE = re.compile(r'<div class="card" data-st="(\d+)" data-n="(\d+)">(.*?)<!--/card-->', re.S)
SVG_ANY = re.compile(r'<svg class="(?:ns|rs|ys|bk)".*?</svg>', re.S)


def verify_data():
    errs = []
    if len(STATIONS) != NSTATIONS:
        errs.append("station count")
    if len(CARDS) != TOTAL_CARDS:
        errs.append(f"{len(CARDS)} cards, expected {TOTAL_CARDS}")
    for st in range(1, NSTATIONS + 1):
        ns = sorted(c["n"] for c in CARDS if c["st"] == st)
        if ns != list(range(1, CARDS_PER_STATION + 1)):
            errs.append(f"station {st}: cards numbered {ns}")
    # rhythm items
    for c in CARDS:
        if c["kind"] == "syl":
            if beats(c["bars"][0]) != 4:
                errs.append(f"station {c['st']} card {c['n']}: bar has {beats(c['bars'][0])} beats, needs 4")
            if c["answer"] != " ".join(CELL[x][1] for x in c["bars"][0]):
                errs.append(f"station {c['st']} card {c['n']}: answer is not the syllables")
        if c["kind"] == "full":
            a, b = c["bars"]
            tot = [beats(a), beats(b)]
            if sorted(tot).count(4) != 1 or c["answer"] != "AB"[tot.index(4)]:
                errs.append(f"station {c['st']} card {c['n']}: bars have {tot} beats; exactly one must have 4 and the answer must name it")
            if abs(tot[0] - tot[1]) != 1:
                errs.append(f"station {c['st']} card {c['n']}: the wrong bar should be only one beat off (3 or 5)")
    # answer letters must be spread out
    full_ans = [c["answer"] for c in CARDS if c["kind"] == "full"]
    if len(set(full_ans)) != 2:
        errs.append("full-bar answers are all the same letter")
    # symbols: options unique, correct option equals the independent meaning, correct letter spread
    for c in CARDS:
        if c["kind"] in ("sym", "note3", "listen") and c.get("opts"):
            if len(set(c["opts"])) != len(c["opts"]):
                errs.append(f"station {c['st']} card {c['n']}: duplicate options")
            if not 0 <= c["ai"] < len(c["opts"]):
                errs.append(f"station {c['st']} card {c['n']}: bad answer index")
        if c["kind"] == "sym":
            if c["opts"][c["ai"]] != MEANING[c["sym"]]:
                errs.append(f"station {c['st']} card {c['n']}: {c['sym']} means '{MEANING[c['sym']]}' but the key says '{c['opts'][c['ai']]}'")
            for j, o in enumerate(c["opts"]):
                if j != c["ai"] and o in MEANING.values() and o == MEANING[c["sym"]]:
                    errs.append("a wrong option equals the right meaning")
    syms = [c["ai"] for c in CARDS if c["kind"] == "sym" and c["st"] == 3]
    if max(syms.count(i) for i in range(3)) > 4:
        errs.append(f"station 3 answer spots uneven: {[syms.count(i) for i in range(3)]}")
    if len({c["sym"] for c in CARDS if c["kind"] == "sym"}) != len([c for c in CARDS if c["kind"] == "sym"]):
        errs.append("a symbol card is repeated")
    # note names
    for c in CARDS:
        if c["kind"] in ("notes", "word", "note3"):
            for p in c["pitches"]:
                if not 0 <= staff_step(p) <= 8 and not (c["st"] == 6 and p == "C4"):
                    errs.append(f"station {c['st']} card {c['n']}: {p} is outside the staff")
            if c["kind"] == "word" and len(c["pitches"]) != 4:
                errs.append("a word card needs 4 notes")
            if c["kind"] == "notes" and c["n"] >= 5 and len(c["pitches"]) != 3:
                errs.append("cards 5-6 of station 2 need 3 notes")
            if c["kind"] == "note3":
                if c["opts"].count(c["pitches"][0][0]) != 1 or len(c["opts"]) != 3:
                    errs.append(f"station 6 card {c['n']}: choices {c['opts']} do not hold the answer once")
    words = {"".join(p[0] for p in c["pitches"]) for c in CARDS if c["kind"] == "word"}
    if words != {"FACE", "BEAD"}:
        errs.append(f"station 2 words are {words}")
    # listening
    k5 = [c for c in CARDS if c["st"] == 5]
    if sum(1 for c in k5 if c["opts"]) != len(S5_FACT):
        errs.append("station 5: every keyed card needs a printed reason")
    # rotation chart: a Latin square
    for r in range(NSTATIONS):
        if sorted(ROT[r]) != list(range(1, NSTATIONS + 1)):
            errs.append(f"rotation round {r + 1}: stations {ROT[r]} are not 1-6 once each")
    for g in range(NSTATIONS):
        if sorted(ROT[r][g] for r in range(NSTATIONS)) != list(range(1, NSTATIONS + 1)):
            errs.append(f"rotation group {GROUPS[g]} does not visit every station once")
    for r in range(NSTATIONS - 1):
        for g in range(NSTATIONS):
            if ROT[r + 1][g] == ROT[r][g]:
                errs.append("a group stays at the same station between rounds")
    for n, m, rd, _ in PLANS:
        if plan_total(m, rd) != m * rd + rd - 1:
            errs.append("plan total")
    if [plan_total(m, rd) for n, m, rd, _ in PLANS] != [47, 35, 32]:
        errs.append(f"timing totals {[plan_total(m, rd) for n, m, rd, _ in PLANS]} differ from the ones the notes rely on")
    if len(S4_CARDS) != 8:
        errs.append("composing cards")
    return errs


def parse_rhy(svg_text):
    bars, e, boxes = read_rhythm(svg_text, SPACE, want_ts=True)
    return bars, e


def verify_html():
    errs = []
    html = open(os.path.join(BUILD, "resource.html")).read()
    found = {}
    for st, n, blk in CARD_RE.findall(html):
        st, n = int(st), int(n)
        c = card_of(st, n)
        svs = SVG_ANY.findall(blk)
        k = c["kind"]
        tag = f"station {st} card {n}"
        if f'<span class="cn">{n}</span>' not in blk:
            errs.append(f"{tag}: number badge missing")
        if k in ("syl", "full"):
            want = 1 if k == "syl" else 2
            if len(svs) != want:
                errs.append(f"{tag}: {len(svs)} bars drawn, expected {want}")
                continue
            drawn = []
            for sv in svs:
                bars, e, _ = read_rhythm(sv, SPACE, True)
                errs += [f"{tag}: {x}" for x in e]
                drawn.append(bars[0] if bars and len(bars) == 1 else None)
            if drawn != c["bars"]:
                errs.append(f"{tag}: drawn {drawn} but data says {c['bars']}")
            if k == "syl":
                found[(st, n)] = syllables(drawn[0]) if drawn[0] else None
            else:
                tot = [beats(b) if b else None for b in drawn]
                if sorted(tot).count(4) != 1:
                    errs.append(f"{tag}: drawn bars have {tot} beats")
                else:
                    found[(st, n)] = "AB"[tot.index(4)]
                if re.findall(r'<span class="lt">([AB])</span>', blk) != ["A", "B"]:
                    errs.append(f"{tag}: bar letters")
        elif k in ("notes", "word", "note3"):
            if len(svs) != 1:
                errs.append(f"{tag}: {len(svs)} staves")
                continue
            ps, kinds, rest, bars, e = read_staff(svs[0], S_CARD)
            errs += [f"{tag}: {x}" for x in e]
            if ps != c["pitches"]:
                errs.append(f"{tag}: drawn {ps} but data says {c['pitches']}")
            letters = "".join(p[0] for p in ps or [])
            if k == "notes":
                found[(st, n)] = " ".join(p[0] for p in ps or [])
            elif k == "word":
                found[(st, n)] = letters
            else:
                ch = re.findall(r'<span class="ch">([A-G])</span>', blk)
                if ch != c["opts"] or ch.count(letters) != 1:
                    errs.append(f"{tag}: printed choices {ch} do not hold the drawn note {letters} once")
                found[(st, n)] = letters if letters in ch else None
            if k != "note3" and re.findall(r'<span class="ch">', blk):
                errs.append(f"{tag}: shows choices")
        elif k == "sym":
            if len(svs) != 1:
                errs.append(f"{tag}: {len(svs)} symbol drawings")
                continue
            sid = read_symbol(svs[0])
            if sid != c["sym"]:
                errs.append(f"{tag}: drawn symbol reads as {sid}, data says {c['sym']}")
            printed = re.findall(r'<div class="op"><b>([ABC])</b><span>([^<]+)</span></div>', blk)
            if [t for _, t in printed] != [escape(o) for o in c["opts"]] or [l for l, _ in printed] != list("ABC"[:len(c["opts"])]):
                errs.append(f"{tag}: printed options differ from the data")
            meaning = MEANING.get(sid or "", None)
            hits = [l for l, t in printed if t == meaning]
            found[(st, n)] = f"{hits[0]} {meaning}" if len(hits) == 1 else None
            if len(hits) != 1:
                errs.append(f"{tag}: the meaning '{meaning}' appears {len(hits)} times among the options")
        elif k in ("rhy", "mel"):
            if svs:
                errs.append(f"{tag}: composing card should have no drawing")
            if escape(c["text"]) not in blk:
                errs.append(f"{tag}: card text missing")
        elif k == "listen":
            if escape(c["text"]) not in blk:
                errs.append(f"{tag}: card text missing")
            printed = re.findall(r'<div class="op"><b>([ABC])</b><span>([^<]+)</span></div>', blk)
            if c["opts"]:
                if [t for _, t in printed] != c["opts"]:
                    errs.append(f"{tag}: printed options differ from the data")
                found[(st, n)] = "ABC"[c["ai"]] + " " + c["opts"][c["ai"]]
            elif printed:
                errs.append(f"{tag}: open card shows options")
    if len(CARD_RE.findall(html)) != TOTAL_CARDS:
        errs.append(f"{len(CARD_RE.findall(html))} cards in the html, expected {TOTAL_CARDS}")
    # key vs drawn
    for c in CARDS:
        key = (c["st"], c["n"])
        if key in found and found[key] != c["answer"]:
            errs.append(f"station {c['st']} card {c['n']}: key says '{c['answer']}' but the drawn card reads '{found[key]}'")
    # recording sheets: one row per card, matching boxes
    rows = re.findall(r'<div class="rr" data-st="(\d+)" data-n="(\d+)" data-k="(\w+)">(.*?)</div>', html, re.S)
    if len(rows) != TOTAL_CARDS:
        errs.append(f"{len(rows)} recording rows, expected {TOTAL_CARDS}")
    cardblk = {(int(a), int(b)): blk for a, b, blk in CARD_RE.findall(html)}
    for st, n, k, inner in rows:
        c = card_of(int(st), int(n))
        # generic: whatever the student circles on the card (option letters, A/B bar letters, note letters) is exactly what the sheet row offers
        blk = cardblk.get((int(st), int(n)), "")
        card_labels = re.findall(r'<div class="op"><b>([ABC])</b>', blk) or re.findall(r'<span class="ch">([A-G])</span>', blk)
        sheet_labels = re.findall(r'<span>([A-G])</span>', inner) if 'class="circ"' in inner else []
        if card_labels != sheet_labels:
            errs.append(f"recording row {st}.{n}: card offers {card_labels or 'nothing to circle'} but the sheet row offers {sheet_labels or 'nothing to circle'}")
        if c["kind"] != k:
            errs.append(f"recording row {st}.{n}: kind {k} vs card {c['kind']}")
        if k in ("notes", "word"):
            if inner.count('class="bx"') != len(c["pitches"]):
                errs.append(f"recording row {st}.{n}: boxes do not match the notes")
        if k == "note3":
            # the bubbles on the sheet must be the very note letters circled on the card
            letters = re.findall(r'<span>([A-G])</span>', inner)
            if letters != c["opts"]:
                errs.append(f"recording row {st}.{n}: sheet bubbles {letters} differ from the card's circled note letters {c['opts']}")
        elif k in ("sym",) or (k == "listen" and c["opts"]):
            letters = re.findall(r'<span>([ABC])</span>', inner)
            if letters != list("ABC"[:len(c["opts"])]):
                errs.append(f"recording row {st}.{n}: answer circles {letters}")
        if k == "full" and re.findall(r'<span>([AB])</span>', inner) != ["A", "B"]:
            errs.append(f"recording row {st}.{n}: A/B circles")
        if k in ("rhy", "mel"):
            nb = len(c["bars"])
            want = c["bars"] if k == "rhy" else None
            m = re.search(r'<svg class="bk".*?</svg>', inner, re.S)
            if not m:
                errs.append(f"recording row {st}.{n}: no blank staff")
            elif k == "rhy":
                bars, e, _ = read_rhythm(m.group(0), SPACE, True)
                errs += [f"recording row {st}.{n}: {x}" for x in e if "no barline" not in x]
                if bars is None or len(bars) != nb or any(b for b in bars):
                    errs.append(f"recording row {st}.{n}: blank staff should hold {nb} empty bars")
            else:
                nbl = len(re.findall(r'<line x1="[-\d.]+" y1="[-\d.]+" x2="[-\d.]+" y2="[-\d.]+" stroke="#000" stroke-width="[\d.]+"/>', m.group(0))) - 5
                if nbl != len(c["bars"]):
                    errs.append(f"recording row {st}.{n}: blank treble staff has {nbl} barlines, needs {len(c['bars'])}")
    # composing model answers: read back and tested against the rules
    samples = re.findall(r'<svg class="(?:rs|ns)"[^>]*data-sample="(\d+)"[^>]*>(.*?)</svg>', html, re.S)
    got = {}
    for n, blk in samples:
        got[int(n)] = blk
    if sorted(got) != list(range(1, 9)):
        errs.append(f"composing samples found for cards {sorted(got)}")
    for n, blk in got.items():
        c = card_of(4, n)
        full_svg = f'<svg class="x">{blk}</svg>'
        r = c["rule"]
        if c["kind"] == "rhy":
            bars, e, _ = read_rhythm(full_svg, SPACE, True)
            errs += [f"composing sample {n}: {x}" for x in e]
            if bars is None:
                continue
            if any(beats(b) != 4 for b in bars):
                errs.append(f"composing sample {n}: a bar does not have 4 beats: {bars}")
            flat = [t for b in bars for t in b]
            ok = {"r1": len(bars) == 1 and set(flat) <= {"Q", "E2"} and "E2" in flat and "Q" in flat,
                  "r2": len(bars) == 1 and sorted(flat) == ["H", "Q", "Q"],
                  "r3": len(bars) == 1 and "QR" in flat and "E2" in flat,
                  "r4": len(bars) == 2 and bars[0] == bars[1] and len(set(bars[0])) >= 2}[r]
            if not ok:
                errs.append(f"composing sample {n} does not follow its rule ({r}): {bars}")
        else:
            ps, kinds, rest, bars, e = read_staff(full_svg, 6.0)
            errs += [f"composing sample {n}: {x}" for x in e]
            if ps is None:
                continue
            d = [N.diatonic(p) for p in ps]
            ok = {"m1": len(ps) == 4 and kinds == ["q"] * 4 and all(p in ("E4", "F4", "G4") for p in ps) and bars == [4],
                  "m2": len(ps) == 4 and kinds == ["q"] * 4 and all(d[i + 1] - d[i] == 1 for i in range(3)) and bars == [4],
                  "m3": [p[0] for p in ps] == ["C", "A", "B"] and kinds == ["q"] * 3 and rest and bars == [4],
                  "m4": len(ps) == 5 and kinds == ["q", "q", "q", "q", "w"] and bars == [4, 5]}[r]
            if not ok:
                errs.append(f"composing sample {n} does not follow its rule ({r}): {ps} {kinds} rest={rest} bars={bars}")
    # reference page
    refs = re.findall(r'<svg class="rs"[^>]*data-ref="rhy"[^>]*>(.*?)</svg>', html, re.S)
    want_ref = [["Q"], ["E2"], ["H"], ["W"], ["QR"]]
    if len(refs) != 5:
        errs.append(f"reference rhythm drawings: {len(refs)}")
    for blk, w in zip(refs, want_ref):
        bars, e, _ = read_rhythm(f'<svg class="x">{blk}</svg>', REF_S, False)
        errs += [f"reference rhythm {w}: {x}" for x in e if "no barline" not in x]
        if bars != [w]:
            errs.append(f"reference rhythm drawn {bars}, expected {[w]}")
    tr = re.findall(r'<svg class="ns"[^>]*data-ref="treble"[^>]*>(.*?)</svg>', html, re.S)
    if len(tr) != 1:
        errs.append("reference treble staff missing")
    else:
        ps, kinds, rest, bars, e = read_staff(f'<svg class="x">{tr[0]}</svg>', 7.0)
        errs += [f"reference staff: {x}" for x in e]
        if ps != ["E4", "F4", "G4", "A4", "B4", "C5", "D5", "E5", "F5"] or set(kinds or []) != {"w"}:
            errs.append(f"reference staff drawn {ps}")
        labs = re.findall(r'font-weight="700" font-size="[\d.]+" text-anchor="middle" fill="[^"]+">([A-G])</text>', tr[0])
        if labs != [p[0] for p in ps or []]:
            errs.append(f"reference staff labels {labs}")
    rs = re.findall(r'<svg class="ys"[^>]*data-refsym=1[^>]*>(.*?)</svg>', html, re.S)
    want_sym = ["f", "p", "mf", "cresc", "decresc", "repeat", "fermata", "staccato", "Allegro", "ritardando"]
    got_sym = [read_symbol(f'<svg class="x">{b}</svg>') for b in rs]
    if got_sym != want_sym:
        errs.append(f"reference symbols drawn {got_sym}, expected {want_sym}")
    # rhythm claim: the note values drawn on station 1 and 6 rhythm cards (teacher page, UPLOAD.md)
    used = set()
    for st, n, blk in CARD_RE.findall(html):
        if card_of(int(st), int(n))["kind"] in ("syl", "full"):
            for sv in SVG_ANY.findall(blk):
                bars, e, _ = read_rhythm(sv, SPACE, True)
                for b in bars or []:
                    used.update(b)
    if used != {"Q", "E2", "H", "QR"}:
        errs.append(f"rhythm cards draw {sorted(used)}; the teacher page and UPLOAD.md say quarter, eighth, half notes and quarter rests only (whole note on the reference page)")
    for name, txt in (("teacher page", teacher_page()), ("UPLOAD.md", upload_md())):
        if "whole" in re.sub(r"<[^>]+>", " ", txt).lower().replace("a whole school", "") and "reference page" not in txt:
            errs.append(f"{name} mentions a whole note without saying it is on the reference page")
    # cover arrows: re-read from the drawn svg; tip and tail >= ARROW_MIN_CLEAR (8 px at 2000) from every badge ring, disc and the hub
    ring = ring_svg()
    arcs = re.findall(r'<path class="arc" d="M ([\d.\-]+) ([\d.\-]+) A ([\d.]+) [\d.]+ 0 0 1 ([\d.\-]+) ([\d.\-]+)"', ring)
    polys = re.findall(r'<polygon class="arc" points="([^"]+)"', ring)
    bdg = [(float(x), float(y), float(r) + 2.0) for x, y, r in re.findall(r'class="bdg" cx="([\d.\-]+)" cy="([\d.\-]+)" r="([\d.]+)"', ring)]
    dcs = [(float(x), float(y), float(r) + 2.5) for x, y, r in re.findall(r'class="dc" cx="([\d.\-]+)" cy="([\d.\-]+)" r="([\d.]+)"', ring)]
    hub = [(RING_C[0], RING_C[1], 104 + 2.5)]
    if len(arcs) != 6 or len(polys) != 6 or len(bdg) != 6 or len(dcs) != 6:
        errs.append(f"cover ring: {len(arcs)} arrow shafts, {len(polys)} heads, {len(bdg)} badges, {len(dcs)} discs")
    else:
        for k in range(6):
            x0, y0, rr, x1, y1 = map(float, arcs[k])
            tri = [tuple(map(float, p.split(","))) for p in polys[k].split()]
            a_s = math.atan2(y0 - RING_C[1], x0 - RING_C[0]); a_e = math.atan2(y1 - RING_C[1], x1 - RING_C[0])
            da = (a_e - a_s) % (2 * math.pi)
            pts = [(RING_C[0] + rr * math.cos(a_s + da * i / 80) + o * math.cos(a_s + da * i / 80), RING_C[1] + rr * math.sin(a_s + da * i / 80) + o * math.sin(a_s + da * i / 80))
                   for i in range(81) for o in (-4.5, 0, 4.5)]
            for j in range(3):
                p, q = tri[j], tri[(j + 1) % 3]
                pts += [(p[0] + (q[0] - p[0]) * t / 40, p[1] + (q[1] - p[1]) * t / 40) for t in range(41)]
            pts += [(x0 + o * math.cos(a_s), y0 + o * math.sin(a_s)) for o in (-4.5, 4.5)]
            for nm, grp in (("badge", bdg), ("disc", dcs), ("hub", hub)):
                m = min(math.hypot(x - cx, y - cy) - rad for x, y in pts for cx, cy, rad in grp)
                if m < ARROW_MIN_CLEAR:
                    errs.append(f"cover arrow {k + 1}->{k % 6 + 2 if k < 5 else 1}: {m * 2:.1f} px from a {nm} ring at 2000 px (need >= {ARROW_MIN_CLEAR * 2:.0f})")
            if math.hypot(tri[0][0] - x0, tri[0][1] - y0) < 30:
                errs.append(f"cover arrow {k + 1}: shorter than 30 units")
    nums = re.findall(r'<g class="disc" data-k="(\d)">', ring)
    labs = re.findall(r'class="dl"[^>]*>([A-Z]+)</text>', ring)
    if nums != list("123456") or labs != [s[2] for s in STATIONS]:
        errs.append(f"cover ring discs {nums} {labs}")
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
        out += [f"{n}: {x}" for x in json.loads(r.stdout.strip().splitlines()[-1])]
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
    return errs


def glob_titles():
    out = []
    for d in sorted(os.listdir(TPT)):
        p = os.path.join(TPT, d, "UPLOAD.md")
        if os.path.exists(p) and not d.startswith("176"):
            m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", open(p).read(), re.M | re.S)
            if m:
                out.append(m.group(1).strip())
    return out


BANNED = ("no prep", "no-prep", "noprep", "print and go", "print-and-go", "print & go", "ready to go", "zero prep", "no cutting", "no setup", "no set-up")


def verify_files(found):
    errs = []
    from pypdf import PdfReader
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON, os.path.join(TPT, "STYLE.md"), RENDER_JS]:
        if not os.path.exists(p):
            errs.append(f"missing {os.path.relpath(p, TPT)}")
    if errs:
        return errs
    if os.path.exists(os.path.join(HERE, "QA.md")):
        errs.append("QA.md exists in the folder (the QA reviewer writes it, not the builder)")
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
    # answer keys in the PDF text equal what the drawn cards read as
    for kp, sts in ((P_KEY[0], (1, 2, 3, 6)), (P_KEY[1], (5,))):
        t = texts[kp - 1]
        for st in sts:
            for c in CARDS:
                if c["st"] != st or c["kind"] == "listen" and not c["opts"]:
                    continue
                want = found.get((c["st"], c["n"]))
                if want is None:
                    errs.append(f"no drawn reading for station {st} card {c['n']}")
                    continue
                if want not in t:
                    errs.append(f"key page {kp}: '{want}' (station {st} card {c['n']}) not found in the text")
    # per-station key: parse each table in order
    for kp, st_list in ((P_KEY[0], (1, 2, 3, 6)), (P_KEY[1], (5,))):
        t = texts[kp - 1]
        for st in st_list:
            ix = t.lower().find(f"station {st} ·")
            seg = t[ix:] if ix >= 0 else ""
            cs = [c for c in CARDS if c["st"] == st]
            pos = 0
            for c in cs:
                want = (c["answer"] if not (c["kind"] == "listen" and not c["opts"]) else "Answers vary")
                m = re.search(rf"(?<!\d){c['n']} {re.escape(want)}", seg[pos:])
                if not m:
                    errs.append(f"key page {kp} station {st}: row '{c['n']} {want}' not found in order")
                    break
                pos += m.end()
    if "station 4" not in texts[P_KEY[1] - 1].lower():
        errs.append("key 2 lacks station 4")
    # cards in the PDF text: every card number on its page
    for i, pg in enumerate(P_CARDS):
        t = texts[pg - 1]
        if f"Station {i + 1} · {STATIONS[i][1]} · cut on the dashed lines".lower() not in t.lower():
            errs.append(f"card page {pg}: wrong station title")
        for n in range(1, 9):
            if not re.search(rf"(?<!\d){n}(?!\d)", t):
                errs.append(f"card page {pg}: number {n} not found")
    for i in range(NSTATIONS):
        t = texts[P_REC[i] - 1]
        for n in range(1, 9):
            if not re.search(rf"(?<!\d){n}(?!\d)", t):
                errs.append(f"recording sheet {i + 1}: row {n} missing in the PDF text")
    prd = PdfReader(PREVIEW_PDF)
    for i, p in enumerate(PREVIEW_PICKS):
        t = norm(prd.pages[i].extract_text())
        if t.count("PREVIEW") != 1:
            errs.append(f"preview PDF page {i + 1}: expected exactly one PREVIEW watermark")
        if PAGE_KEYS[p].lower() not in t.lower():
            errs.append(f"preview PDF page {i + 1} should be '{PAGE_KEYS[p]}'")
        if "answer key" in t.lower() and PAGE_KEYS[p] != "Answer Key":
            if p in P_KEY:
                errs.append("the preview PDF contains an answer key page")
    if any(p in P_KEY for p in PREVIEW_PICKS):
        errs.append("a preview page is an answer key")
    for n in ("p1.html", "p2.html", "p3.html", "cover.html"):
        h = open(os.path.join(BUILD, n)).read()
        if "PREVIEW" in h or 'class="wm"' in h:
            errs.append(f"{n}: has its own watermark text (the page shots already carry one)")
        if n.startswith("p") and re.search(rf'pg({P_KEY[0]}|{P_KEY[1]})\.png', h):
            errs.append(f"{n}: shows an answer key page")
    errs += verify_images()
    errs += verify_cover_dom()
    # countable claims
    first = texts[0].lower()
    first = re.sub(r"\s+", "", first)
    for need in (f"{TOTAL_PAGES}pages", "grades2–5", "6stations"):
        if need not in first:
            errs.append(f"cover text lacks '{need}'")
    ring = ring_svg()
    if "48 TASK CARDS" not in ring or TOTAL_CARDS != 48:
        errs.append("cover ribbon '48 TASK CARDS' disagrees with the card count")
    if "KEYS INCLUDED" not in ring or len(P_KEY) < 1:
        errs.append("cover ribbon keys")
    if NSTATIONS != 6 or ">6<" not in ring.replace(" ", ""):
        errs.append("cover hub station count")
    csq = open(os.path.join(BUILD, "cover.html")).read()
    if f"{TOTAL_PAGES} PAGES" not in csq or "2–5" not in csq:
        errs.append("square cover page count or grades")
    t1 = texts[P_TEACH - 1]
    for need in (f"{NSTATIONS} stations", f"{CARDS_PER_STATION} printable task cards", f"{TOTAL_CARDS} cards in all", f"pages {P_CARDS[0]}–{P_CARDS[-1]}",
                 f"pages {P_REC[0]}–{P_REC[-1]}", f"pages {P_KEY[0]}–{P_KEY[-1]}", f"page {P_ROT}", "prep is needed", "No audio is included", "No technology", "grades 2–5"):
        if need.lower() not in t1.lower():
            errs.append(f"teacher notes: missing '{need}'")
    tt = texts[-1]
    for need in (f"page {P_TEACH}", f"page {P_ROT}", f"page {P_SIGNS}", f"page {P_REF}", f"pages {P_CARDS[0]}–{P_CARDS[-1]}", f"pages {P_REC[0]}–{P_REC[-1]}",
                 f"pages {P_KEY[0]}–{P_KEY[-1]}", f"page {P_TERMS}", "rating"):
        if need not in tt:
            errs.append(f"terms page: missing '{need}'")
    rot = texts[P_ROT - 1]
    for n, m, rd_, _ in PLANS:
        if f"{plan_total(m, rd_)} min" not in rot:
            errs.append(f"rotation page: missing total for '{n}'")
    for r in range(NSTATIONS):
        if f"Round {r + 1} " + " ".join(str(x) for x in ROT[r]) not in rot:
            errs.append(f"rotation page: row of round {r + 1} does not read {ROT[r]}")
    sg = texts[P_SIGNS - 1]
    for s in STATIONS:
        if s[1].lower() not in sg.lower():
            errs.append(f"signs page: station {s[0]} name missing")
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    else:
        title = m.group(1).strip()
        if len(title) > 80:
            errs.append(f"UPLOAD.md: title is {len(title)} chars")
        if title != LISTING_TITLE:
            errs.append("UPLOAD.md title differs from LISTING_TITLE")
        if re.search(r"winter|snow|holiday|christmas|lunar", title, re.I):
            errs.append("UPLOAD.md: seasonal word in the title")
        if "6 Stations" not in title or "48 Task Cards" not in title or "Gr 2-5" not in title:
            errs.append("title claims disagree with the product")
        for d in glob_titles():
            if d == title:
                errs.append("title duplicates an existing product's title")
    for need in (f"${PRICE}", f"{TOTAL_PAGES} pages", "Total: " + str(TOTAL_PAGES), "Please leave a rating", "Follow the Hudson Beat store"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    sec = up.split("## 5. Page count by section")[1].split("##")[0]
    nums = [int(x) for x in re.findall(r"^- (?!Total)[^\n]*: (\d+)$", sec, re.M)]
    if sum(nums) != TOTAL_PAGES:
        errs.append(f"UPLOAD.md page list sums to {sum(nums)}, PDF has {TOTAL_PAGES}")
    want_sec = {"Cover": 1, "Teacher notes": 1, "Rotation chart and timer guide": 1, "Station signs": 1, "Student reference": 1, "Task cards": NSTATIONS,
                "Recording sheets": NSTATIONS, "Answer keys": len(P_KEY), "Terms of use and credits": 1}
    for k, v in want_sec.items():
        if f"- {k}: {v}\n" not in sec:
            errs.append(f"UPLOAD.md section '{k}' is not {v}")
    desc = up.split("## 2. Description")[1].split("## 3.")[0]
    dn = [int(x) for x in re.findall(r"\((\d+) pages?\)\s*$", desc, re.M)]
    if sum(dn) != TOTAL_PAGES:
        errs.append(f"UPLOAD.md description page list sums to {sum(dn)}, PDF has {TOTAL_PAGES}")
    for need in ("six music stations", "eight printable task cards", "48 task cards", "6 recording sheets", "6 station signs", "Grades 2–5", "No audio is included", "Plan about 15–20 minutes",
                 f"page {P_ROT}", "six groups of 3–5"):
        if need not in desc:
            errs.append(f"UPLOAD.md description lacks '{need}'")
    for i, t in enumerate(list(texts) + [up]):
        low = t.lower()
        for b in BANNED:
            if b in low:
                errs.append(f"text {i + 1}: prep claim '{b}' (the teacher has to print and cut)")
        if re.search(r"\bno tech|no-tech|without technology|no device", low) and i != len(texts):
            if i + 1 not in (P_TEACH,):
                errs.append(f"text {i + 1}: a no-technology claim outside the teacher page")
    # "no technology" only appears next to station 5 / its caveat
    if "No technology" in t1 and "needs a device" not in t1.lower() and "(needs a device)" not in t1:
        errs.append("teacher notes: the recording option does not say it needs a device")
    if "station 5 needs a way to play" not in desc:
        errs.append("UPLOAD.md description must say station 5 needs a way to play the piece")
    tj = json.load(open(TPT_JSON))
    tags = set(json.load(open(os.path.join(TPT, "TAG-OPTIONS.json")))["options"])
    subs = set(json.load(open(os.path.join(TPT, "SUBJECT-OPTIONS.json"))))
    if any(t not in tags for t in tj["tags"]) or any(s not in subs for s in tj["subjects"]):
        errs.append("tpt.json tags or subjects invalid")
    if tj.get("pages") != TOTAL_PAGES or tj["price"] != PRICE or not 1 <= len(tj["grades"]) <= 4 or "answer_key" not in tj:
        errs.append("tpt.json pages, price, grades or answer_key mismatch")
    if sorted(tj["grades"]) != sorted(GRADES) or GRADES != ["2nd-grade", "3rd-grade", "4th-grade", "5th-grade"]:
        errs.append("tpt.json grades are not 2-5")
    vis = lambda h: re.sub(r"<[^>]+>", " ", re.sub(r"<style.*?</style>", " ", h, flags=re.S))
    everything = list(texts) + [up] + [vis(open(os.path.join(BUILD, n)).read()) for n in ("p1.html", "p2.html", "p3.html", "cover.html")]
    for i, t in enumerate(everything):
        low = " " + t.lower() + " "
        for bad in ("colour", "centre", "favourite", "practise", "organise", "grey"):
            if bad in low:
                errs.append(f"text {i + 1}: non-US spelling '{bad}'")
        for bad in ("recomputed", "verified by", "handmade", "hand-checked", "classroom-tested", "artificial", " ai ", "generated by", "winter", "christmas", "snow"):
            if bad in low:
                errs.append(f"text {i + 1}: avoid '{bad}'")
    # slate must not be near an accent used by the 12 highest-numbered other products
    def hue(h):
        import colorsys
        r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
        return colorsys.rgb_to_hsv(r, g, b)
    mine = hue(ACCENT)
    for d in sorted(os.listdir(TPT))[-40:]:
        gp = os.path.join(TPT, d, "gen.py")
        if not (os.path.exists(gp) and re.match(r"1[6-7]\d-", d) and not d.startswith("176") and int(d[:3]) >= 164):
            continue
        mm = re.search(r'^ACCENT = "(#[0-9A-Fa-f]{6})"', open(gp).read(), re.M)
        if mm:
            o = hue(mm.group(1))
            dh = min(abs(o[0] - mine[0]), 1 - abs(o[0] - mine[0])) * 360
            if o[1] > 0.25 and dh < 25 and abs(o[2] - mine[2]) < 0.25:
                errs.append(f"accent {ACCENT} is close to {d}'s {mm.group(1)}")
    return errs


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
    print(f"CHECK OK: {TOTAL_CARDS} cards at {NSTATIONS} stations read back from the drawn SVG (rhythm tokens and beats per bar, staff pitches, symbol codepoints) "
          f"and equal to the data, the recording-sheet rows and the answer-key text in the PDF; composing models satisfy their rules; rotation chart is a Latin square and "
          f"timing totals {[plan_total(m, r) for _, m, r, _ in PLANS]}; clearance >= {CLEAR} pt around time signatures, barlines and noteheads; "
          f"{TOTAL_PAGES} Letter pages, preview 4 (one watermark each, no key); fonts embedded; images 2000x2000; no 'no prep' claims; UPLOAD.md and tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
