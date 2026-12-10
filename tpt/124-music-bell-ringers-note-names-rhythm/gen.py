#!/usr/bin/env python3
"""Music Bell-Ringers, Note Names and Rhythm (TpT 124): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json, QA.md) into this folder
    python3 gen.py --check   re-read every drawn staff and rhythm line, recompute every answer, and verify layout, pages, fonts and files

30 daily bell-ringer pages (one per page, about 5 minutes each), three parts:
  A  Name the Notes       seven notes on a treble or bass staff, write the letter name under each
  B  Count the Rhythm     two one-line rhythms, write the count under every note and rest (4/4, 3/4, 2/4; 6/8 in week 3)
  C  Music Symbol Check   one multiple-choice question: a music symbol or a vocabulary word
Difficulty rises in three weeks of ten days: days 1-10 notes inside the staff, quarter / half / whole notes and rests;
days 11-20 eighth pairs, eighth rests, more meters; days 21-30 ledger lines, dotted notes, simple 6/8.
Plus teacher page, student tracker, 4 answer-key pages (all 30 keys), thank-you page and terms.

The pages and the keys are drawn from the same data. `--check` does not trust that data: it re-reads each staff from the drawn
coordinates (staff lines, clef glyph, note head position, ledger lines, stem side and direction), recomputes every letter name by a walk up
the musical alphabet, re-reads every rhythm line from the drawn glyphs (note and rest glyphs, dots, beams, time signature digits, barlines) and
recomputes bar sums and counts, and matches every multiple-choice key against the dictionary. No pictures of real-world objects: only notation,
letters, numbers and geometric shapes.
"""
import json
import os
import random
import re
import subprocess
import sys
from dataclasses import dataclass
from fractions import Fraction as F
from html import escape, unescape as html_unescape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "music-bell-ringers-note-names-rhythm"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")
QA_MD = os.path.join(HERE, "QA.md")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#C4561A"       # burnt orange (112 yellow, 113 teal, 114/118 icy blue, 115 amber, 116 coral, 117 violet, 119 green, 120 raspberry, 121 lime, 123 indigo)
TITLE = "Music Bell-Ringers"
PRICE = "5.00"
LISTING_TITLE = "Music Bell Ringers | Note Names and Rhythm Warm-Ups | No Prep | Gr 3-8"
TAGS = ["Bell Ringers", "Worksheets", "Printables", "Activities", "Assessment"]
GRADES = ["3rd-grade", "5th-grade", "6th-grade", "8th-grade"]
SUBJECTS = ["Music"]
SEED = "bell124"
NDAYS = 30
NNOTES = 7           # notes per note row
RH_LINES = 2         # rhythm lines per day
SCORE_A, SCORE_B, SCORE_C = NNOTES, RH_LINES, 1
SCORE_TOTAL = SCORE_A + SCORE_B + SCORE_C

# ------------------------------------------------------------------ music model
# ------------------------------------------------------------------ music model
KIND_DUR = {"whole": F(1), "half": F(1, 2), "quarter": F(1, 4), "eighth": F(1, 8)}
KIND_NAME = {"whole": "whole", "half": "half", "quarter": "quarter", "eighth": "eighth"}
HEAD_W = {"whole": 1.688, "half": 1.18, "quarter": 1.18, "eighth": 1.18}
REST_W = {"whole": 1.128, "half": 1.128, "quarter": 1.08, "eighth": 0.988}
NOTE_GLYPH = {"whole": 0xE1D2, "half": 0xE1D3, "quarter": 0xE1D5, "eighth": 0xE1D7}
REST_GLYPH = {"whole": 0xE4E3, "half": 0xE4E4, "quarter": 0xE4E5, "eighth": 0xE4E6}
HEAD_GLYPH = {"whole": 0xE0A2, "half": 0xE0A3, "quarter": 0xE0A4, "eighth": 0xE0A4}
DOT_GLYPH = 0xE1E7
METERS = {"4/4": (4, 4), "3/4": (3, 4), "2/4": (2, 4), "6/8": (6, 8)}


@dataclass
class Tok:
    kind: str
    rest: bool
    dot: bool
    start: F      # start inside the measure, fraction of a whole note
    dur: F
    count: str = ""


@dataclass
class Ex:
    page: int
    num: int
    meter: str
    measures: list   # list of list[Tok]

    @property
    def id(self):
        return f"{self.page}.{self.num}"


def meter_len(meter):
    n, d = METERS[meter]
    return F(n, d)


def tok_dur(kind, dot):
    return KIND_DUR[kind] * (F(3, 2) if dot else 1)


def count_label(meter, start):
    """Count written under a token that starts `start` (fraction of a whole note) into the measure."""
    if meter == "6/8":
        e = start * 8
        assert e.denominator == 1, f"6/8 start {start}"
        return str(int(e) + 1)
    b = start * 4
    if b.denominator == 1:
        return str(int(b) + 1)
    assert b % 1 == F(1, 2), f"simple-meter start {start}"
    return "&"


# cells: name -> list of (kind, rest, dot); a cell is a one- or two-beat group that is legal to start on a beat
SIMPLE_CELLS = {
    "Q": [("quarter", 0, 0)], "QR": [("quarter", 1, 0)],
    "H": [("half", 0, 0)], "HR": [("half", 1, 0)],
    "W": [("whole", 0, 0)], "WR": [("whole", 1, 0)],
    "DH": [("half", 0, 1)],
    "E2": [("eighth", 0, 0), ("eighth", 0, 0)],
    "EER": [("eighth", 0, 0), ("eighth", 1, 0)],
    "ERE": [("eighth", 1, 0), ("eighth", 0, 0)],
    "DQE": [("quarter", 0, 1), ("eighth", 0, 0)],
}
COMPOUND_CELLS = {   # 6/8: a "beat" is a dotted quarter (3 eighths)
    "DQ": [("quarter", 0, 1)],
    "EEE": [("eighth", 0, 0)] * 3,
    "QE": [("quarter", 0, 0), ("eighth", 0, 0)],
    "EQ": [("eighth", 0, 0), ("quarter", 0, 0)],
    "QRER": [("quarter", 1, 0), ("eighth", 1, 0)],
    "EEER": [("eighth", 0, 0), ("eighth", 0, 0), ("eighth", 1, 0)],
    "DH": [("half", 0, 1)],
}


def cell_span(cells, name):
    return sum(tok_dur(k, d) for k, _, d in cells[name])


def cell_ok(meter, name, idx):
    """Is it legal to start this cell on beat `idx` (0-based, in beats of the meter)?"""
    if meter == "6/8":
        return idx == 0 if name == "DH" else True
    if name in ("H", "HR"):
        return idx in {"4/4": (0, 2), "3/4": (0, 1), "2/4": (0,)}[meter]
    if name in ("W", "WR"):
        return meter == "4/4" and idx == 0
    if name == "DH":
        return idx in {"4/4": (0, 1), "3/4": (0,), "2/4": ()}[meter]
    return True


def beats_per_measure(meter):
    return {"4/4": 4, "3/4": 3, "2/4": 2, "6/8": 2}[meter]


def beat_len(meter):
    return F(3, 8) if meter == "6/8" else F(1, 4)


def cells_for(meter):
    return COMPOUND_CELLS if meter == "6/8" else SIMPLE_CELLS


def make_measure(meter, names):
    """Build the tokens of one measure from cell names; asserts it fills the measure exactly."""
    cells = cells_for(meter)
    pos = F(0)
    out = []
    for nm in names:
        for kind, rest, dot in cells[nm]:
            d = tok_dur(kind, bool(dot))
            out.append(Tok(kind, bool(rest), bool(dot), pos, d, count_label(meter, pos)))
            pos += d
    assert pos == meter_len(meter), (meter, names, pos)
    return out


def random_measure(rng, meter, allowed, featured):
    cells = cells_for(meter)
    names = [n for n in allowed if n in cells]
    nbeats = beats_per_measure(meter)
    bl = beat_len(meter)
    for _ in range(200):
        idx, picked = F(0), []
        while idx < nbeats:
            opts = [n for n in names if cell_span(cells, n) / bl <= nbeats - idx and cell_ok(meter, n, int(idx))]
            if not opts:
                break
            w = [3 if n in featured else 1 for n in opts]
            n = rng.choices(opts, w)[0]
            picked.append(n)
            idx += cell_span(cells, n) / bl
        if idx == nbeats and (picked == ["WR"] or any(not t[1] for n in picked for t in cells[n])):
            return picked
    raise RuntimeError(f"cannot fill {meter} from {allowed}")




# ------------------------------------------------------------------ the 30 days
LETTERS = "CDEFGAB"
CLEF_BOTTOM = {"treble": "E4", "bass": "G2"}
CLEF_GLYPH = {"treble": 0xE050, "bass": 0xE062}
GLYPH_CLEF = {v: k for k, v in CLEF_GLYPH.items()}


def diatonic(p):
    return int(p[1:]) * 7 + LETTERS.index(p[0])


def staff_step(p, clef):
    """Half-spaces above the bottom staff line (0 = bottom line, 8 = top line, -2 and 10 = first ledger lines)."""
    return diatonic(p) - diatonic(CLEF_BOTTOM[clef])


def pitch_from_step(step, clef):
    d = diatonic(CLEF_BOTTOM[clef]) + step
    return f"{LETTERS[d % 7]}{d // 7}"


def ledger_count(step):
    """Number of ledger lines a note at this step needs (0 inside the staff)."""
    if step <= -2:
        return (-step) // 2
    if step >= 10:
        return (step - 8) // 2
    return 0


# pools (all inside the staff unless noted)
T_LINES = ["E4", "G4", "B4", "D5", "F5"]
T_SPACES = ["F4", "A4", "C5", "E5"]
T_STAFF = ["E4", "F4", "G4", "A4", "B4", "C5", "D5", "E5", "F5"]
T_ALL = ["C4", "D4"] + T_STAFF + ["G5", "A5"]                  # one ledger line below (C4) and above (A5)
B_LINES = ["G2", "B2", "D3", "F3", "A3"]
B_SPACES = ["A2", "C3", "E3", "G3"]
B_STAFF = ["G2", "A2", "B2", "C3", "D3", "E3", "F3", "G3", "A3"]
B_ALL = ["E2", "F2"] + B_STAFF + ["B3", "C4"]
LEDGER_NOTES = {"treble": ["C4", "A5"], "bass": ["E2", "C4"]}

Q1 = ["Q", "QR"]
Q2 = Q1 + ["H"]
Q3 = Q2 + ["HR"]
Q4 = Q3 + ["W", "WR"]
E_ = ["E2"]
# day: (clef, pool, meters, rhythm cells, featured cells, focus text)
DAYS = [
    # ---- week 1: inside the staff, quarter / half / whole
    ("treble", T_LINES, ["4/4"], Q1, ["QR"], "Treble lines · quarter notes and rests"),
    ("treble", T_SPACES, ["4/4"], Q2, ["H"], "Treble spaces · half notes"),
    ("treble", T_STAFF, ["4/4"], Q2, ["H"], "Treble staff · half notes"),
    ("bass", B_LINES, ["4/4"], Q2, ["QR"], "Bass lines · quarter rests and half notes"),
    ("bass", B_SPACES, ["3/4"], Q2, ["H"], "Bass spaces · 3/4 time"),
    ("bass", B_STAFF, ["3/4"], Q2, ["H"], "Bass staff · 3/4 time"),
    ("treble", T_STAFF, ["2/4"], Q2, ["H", "QR"], "Treble staff · 2/4 time"),
    ("bass", B_STAFF, ["4/4"], Q3 + ["W"], ["W"], "Bass staff · whole notes"),
    ("treble", T_STAFF, ["4/4", "3/4"], Q4, ["HR", "WR"], "Treble staff · half and whole rests"),
    ("bass", B_STAFF, ["4/4", "3/4"], Q4, ["HR", "WR"], "Bass staff · week 1 review"),
    # ---- week 2: eighth pairs and eighth rests
    ("treble", T_STAFF, ["4/4"], Q2 + E_, ["E2"], "Treble staff · eighth-note pairs"),
    ("bass", B_STAFF, ["3/4"], Q2 + E_, ["E2"], "Bass staff · eighth pairs in 3/4"),
    ("treble", T_STAFF, ["2/4"], Q2 + E_, ["E2"], "Treble staff · eighth pairs in 2/4"),
    ("bass", B_STAFF, ["4/4"], Q3 + E_, ["E2", "HR"], "Bass staff · eighth pairs and half rests"),
    ("treble", T_STAFF, ["3/4", "4/4"], Q2 + E_, ["E2"], "Treble staff · eighth pairs, 3/4 and 4/4"),
    ("bass", B_STAFF, ["4/4"], Q4 + E_, ["E2", "W"], "Bass staff · eighth pairs and whole notes"),
    ("treble", T_STAFF, ["4/4", "2/4"], Q3 + E_ + ["EER"], ["EER"], "Treble staff · the eighth rest"),
    ("bass", B_STAFF, ["2/4", "3/4"], Q2 + E_ + ["EER", "ERE"], ["EER", "ERE"], "Bass staff · eighth rests"),
    ("treble", T_STAFF, ["3/4", "4/4"], Q3 + E_ + ["EER", "ERE"], ["ERE"], "Treble staff · eighth rests in 3/4 and 4/4"),
    ("bass", B_STAFF, ["4/4", "2/4"], Q4 + E_ + ["EER", "ERE"], ["EER", "W"], "Bass staff · week 2 review"),
    # ---- week 3: ledger lines, dotted notes, simple 6/8
    ("treble", T_ALL, ["4/4"], Q3 + E_, ["E2"], "Treble clef with ledger lines (middle C and A)"),
    ("bass", B_ALL, ["4/4"], Q3 + E_, ["E2"], "Bass clef with ledger lines (E and middle C)"),
    ("treble", T_ALL, ["3/4"], Q2 + E_ + ["DH"], ["DH"], "Treble ledger lines · dotted half notes in 3/4"),
    ("bass", B_ALL, ["4/4"], Q3 + E_ + ["DH"], ["DH"], "Bass ledger lines · dotted half notes in 4/4"),
    ("treble", T_ALL, ["4/4"], Q2 + E_ + ["DQE"], ["DQE"], "Treble ledger lines · dotted quarter and eighth"),
    ("bass", B_ALL, ["2/4", "4/4"], Q2 + E_ + ["DQE"], ["DQE"], "Bass ledger lines · dotted quarter and eighth"),
    ("treble", T_ALL, ["6/8"], ["DQ", "EEE"], ["DQ", "EEE"], "Treble ledger lines · first steps in 6/8"),
    ("bass", B_ALL, ["6/8"], ["DQ", "EEE", "QE", "EQ"], ["QE", "EQ"], "Bass ledger lines · 6/8 with quarters and eighths"),
    ("treble", T_ALL, ["6/8", "4/4"], ["Q", "QR", "H", "E2", "DQE", "DQ", "EEE", "QE", "EQ"], ["DQE", "EQ"], "Treble clef · 4/4 and 6/8 mixed"),
    ("bass", B_ALL, ["4/4", "6/8"], ["Q", "QR", "H", "HR", "DH", "E2", "EER", "DQE", "DQ", "EEE", "QE", "EQ"], ["DH", "DQE", "EQ"], "Bass clef · week 3 challenge"),
]
assert len(DAYS) == NDAYS
WEEK_OF = [i // 10 + 1 for i in range(NDAYS)]
LEDGER_FROM = 20      # 0-based index of day 21: the first day with ledger-line notes


def measures_per_line(meter):
    return 2 if meter in ("4/4", "6/8") else 3


# ---- A: note names
@dataclass
class NoteRow:
    clef: str
    pitches: list


def build_notes(di, rng):
    clef, pool = DAYS[di][0], DAYS[di][1]
    led = set(LEDGER_NOTES[clef])
    for _ in range(3000):
        seq = [rng.choice(pool)]
        while len(seq) < NNOTES:
            p = rng.choice(pool)
            if p != seq[-1]:
                seq.append(p)
        nled = sum(p in led for p in seq)
        ok = len(set(seq)) >= min(5, len(pool)) and all(abs(diatonic(a) - diatonic(b)) <= 5 for a, b in zip(seq, seq[1:]))
        if di >= LEDGER_FROM:
            ok = ok and 2 <= nled <= 3 and len(set(seq)) >= 6
        if ok:
            return NoteRow(clef, seq)
    raise RuntimeError(f"day {di + 1}: no note draw")


# ---- B: rhythm lines
@dataclass
class Ex:
    day: int
    num: int
    meter: str
    measures: list

    @property
    def id(self):
        return f"{self.day}.{self.num}"


def build_rhythm(di, rng):
    meters, allowed, featured = DAYS[di][2:5]
    for attempt in range(600):
        exs, seen = [], set()
        for n in range(RH_LINES):
            meter = meters[n % len(meters)]
            ms = []
            for _ in range(measures_per_line(meter)):
                for _ in range(30):
                    names = random_measure(rng, meter, allowed, featured)
                    if (meter, tuple(names)) not in seen:
                        break
                seen.add((meter, tuple(names)))
                ms.append(names)
            exs.append((meter, ms))
        used = [nm for _, ms in exs for names in ms for nm in names]
        cover_all = all(used.count(f) >= 1 for f in featured if any(f in cells_for(m) for m in meters))
        if cover_all and exs[0] != exs[1]:
            return [Ex(di + 1, n + 1, m, [make_measure(m, names) for names in ms]) for n, (m, ms) in enumerate(exs)]
    raise RuntimeError(f"day {di + 1}: no rhythm draw")


# ---- C: one symbol or vocabulary question
SYMBOLS = {   # id: (name, what it tells you to do); every id here is drawn by symbol_inner()
    "treble": ("treble clef", "Marks the G line; used for higher notes"),
    "bass": ("bass clef", "Marks the F line; used for lower notes"),
    "timesig": ("time signature", "Shows the beats in each measure"),
    "sharp": ("sharp", "Raise the note by a half step"),
    "flat": ("flat", "Lower the note by a half step"),
    "natural": ("natural", "Cancel a sharp or a flat"),
    "piano": ("piano", "Play softly"),
    "forte": ("forte", "Play loudly"),
    "mf": ("mezzo forte", "Play medium loud"),
    "pp": ("pianissimo", "Play very softly"),
    "ff": ("fortissimo", "Play very loudly"),
    "crescendo": ("crescendo", "Get gradually louder"),
    "decrescendo": ("decrescendo", "Get gradually softer"),
    "quarterrest": ("quarter rest", "One beat of silence"),
    "halfrest": ("half rest", "Two beats of silence"),
    "wholerest": ("whole rest", "A whole measure of silence"),
    "repeat": ("repeat sign", "Go back and play again"),
    "final": ("final barline", "The end of the piece"),
    "double": ("double barline", "The end of a section"),
    "tie": ("tie", "Join two notes of the same pitch into one"),
    "fermata": ("fermata", "Hold the note longer than written"),
    "staccato": ("staccato", "Play short and detached"),
    "accent": ("accent", "Play the note with extra stress"),
}
TERMS = {     # id: (word as printed, meaning)
    "allegro": ("allegro", "Fast and lively"),
    "adagio": ("adagio", "Slow"),
    "andante": ("andante", "A walking pace"),
    "presto": ("presto", "Very fast"),
    "moderato": ("moderato", "A medium speed"),
    "largo": ("largo", "Very slow and broad"),
    "ritardando": ("ritardando", "Gradually slower"),
    "accelerando": ("accelerando", "Gradually faster"),
    "crescendo": ("crescendo", "Gradually louder"),
    "diminuendo": ("diminuendo", "Gradually softer"),
    "piano": ("piano", "Soft"),
    "forte": ("forte", "Loud"),
    "mezzoforte": ("mezzo forte", "Medium loud"),
}
# day: (kind, shown id, three wrong ids)    name = symbol -> its name, term = word -> its meaning, means = symbol -> what it tells you to do
QS = [
    ("name", "treble", ["bass", "timesig", "sharp"]), ("name", "bass", ["treble", "flat", "natural"]),
    ("name", "piano", ["forte", "mf", "crescendo"]), ("name", "forte", ["piano", "mf", "decrescendo"]),
    ("name", "quarterrest", ["halfrest", "wholerest", "tie"]), ("name", "halfrest", ["quarterrest", "wholerest", "fermata"]),
    ("name", "repeat", ["final", "double", "tie"]), ("name", "final", ["double", "repeat", "timesig"]),
    ("name", "sharp", ["flat", "natural", "accent"]), ("name", "flat", ["sharp", "natural", "staccato"]),
    ("term", "allegro", ["adagio", "forte", "ritardando"]), ("term", "adagio", ["presto", "mezzoforte", "crescendo"]),
    ("term", "andante", ["presto", "piano", "diminuendo"]), ("term", "presto", ["largo", "forte", "ritardando"]),
    ("term", "moderato", ["adagio", "crescendo", "piano"]), ("term", "ritardando", ["accelerando", "forte", "moderato"]),
    ("term", "crescendo", ["diminuendo", "ritardando", "presto"]), ("term", "diminuendo", ["crescendo", "allegro", "mezzoforte"]),
    ("term", "mezzoforte", ["piano", "adagio", "crescendo"]), ("term", "accelerando", ["ritardando", "mezzoforte", "largo"]),
    ("means", "staccato", ["accent", "fermata", "tie"]), ("means", "accent", ["staccato", "crescendo", "fermata"]),
    ("means", "tie", ["fermata", "repeat", "staccato"]), ("means", "fermata", ["staccato", "tie", "accent"]),
    ("means", "wholerest", ["halfrest", "quarterrest", "fermata"]), ("means", "pp", ["ff", "mf", "decrescendo"]),
    ("means", "ff", ["pp", "piano", "crescendo"]), ("means", "natural", ["sharp", "flat", "repeat"]),
    ("means", "repeat", ["final", "double", "tie"]), ("means", "double", ["final", "repeat", "natural"]),
]
assert len(QS) == NDAYS
Q_PROMPT = {"name": "What is this symbol called?", "term": "What does this word mean?", "means": "What does this symbol tell you to do?"}
Q_HEAD = {"name": "Symbol Check", "term": "Word Check", "means": "Symbol Check"}


def q_text(kind, sid):
    """The text of an option for id `sid` under question kind: the dictionary answer."""
    if kind == "name":
        return SYMBOLS[sid][0]
    if kind == "term":
        return TERMS[sid][1]
    return SYMBOLS[sid][1]


@dataclass
class Question:
    kind: str
    shown: str
    options: list      # (letter, id) in A..D order
    answer: str        # letter

    def text(self, letter):
        return q_text(self.kind, dict(self.options)[letter])


def answer_letters():
    rng = random.Random(SEED + "-letters")
    for _ in range(50000):
        seq = list("ABCD" * 8)[:NDAYS]
        rng.shuffle(seq)
        if all(not (seq[i] == seq[i + 1] == seq[i + 2]) for i in range(NDAYS - 2)) and all(seq[i] != seq[i + 1] for i in range(NDAYS - 1)):
            return seq
    raise RuntimeError("no answer-letter shuffle")


ANS_LETTERS = answer_letters()


def build_question(di, rng):
    kind, shown, wrong = QS[di]
    ids = wrong[:]
    rng.shuffle(ids)
    pos = "ABCD".index(ANS_LETTERS[di])
    ids.insert(pos, shown)
    return Question(kind, shown, [("ABCD"[i], x) for i, x in enumerate(ids)], ANS_LETTERS[di])


@dataclass
class Day:
    n: int
    notes: NoteRow
    rhythm: list
    q: Question


def make_days():
    days = []
    for di in range(NDAYS):
        rng = random.Random(f"{SEED}-{di}")
        days.append(Day(di + 1, build_notes(di, rng), build_rhythm(di, rng), build_question(di, rng)))
    return days


# ------------------------------------------------------------------ drawing: rhythm lines
STY = {
    "ws": dict(s=8.0, w=540.0, x0=22.0, fb=50.0, pad=9.0, off=6.0, y0=35.0, boxw=17.0, boxh=18.0, num=15, cnt=15, sw=1.1),
    "key": dict(s=4.2, w=262.0, x0=13.0, fb=29.0, pad=5.0, off=4.0, y0=17.0, boxw=0.0, boxh=0.0, num=8, cnt=8.5, sw=0.8),
}
HEAD_X = 1.18        # notehead width in staff spaces (Bravura noteheadBlack)
STEM_W, STAFF_W, LEDGER_W = 0.13, 0.16, 0.2


def g(cp, x, y, size, fill="#000"):
    return f'<text x="{x:.2f}" y="{y:.2f}" font-family="Bravura" font-size="{size:.2f}" fill="{fill}">&#x{cp:X};</text>'


def token_svg(kind, rest, dot, cx, y, s, flagged=True, fill="#000"):
    """One note or rest centred on x=cx on the line y. Returns svg (no beam)."""
    size = 4 * s
    if rest:
        w = REST_W[kind] * s
        out = g(REST_GLYPH[kind], cx - w / 2, y, size, fill)
        if dot:
            out += g(DOT_GLYPH, cx + w / 2 + 0.3 * s, y - 0.5 * s, size, fill)
        return out
    hw = HEAD_W[kind] * s
    left = cx - hw / 2
    out = g(NOTE_GLYPH[kind], left, y, size, fill)
    if dot:
        out += g(DOT_GLYPH, left + hw + 0.35 * s, y - 0.5 * s, size, fill)
    return out


def beam_groups(meter, toks):
    """Runs of consecutive eighth notes (no rests between) inside one beat group, as lists of token indices."""
    bl = beat_len(meter)
    runs, cur = [], []
    for i, t in enumerate(toks):
        if t.kind == "eighth" and not t.rest and not t.dot:
            if cur and int(toks[cur[-1]].start / bl) != int(t.start / bl):
                runs.append(cur)
                cur = []
            cur.append(i)
        else:
            if cur:
                runs.append(cur)
            cur = []
    if cur:
        runs.append(cur)
    return runs


def exercise_geometry(ex, st):
    """x centre of every token + measure x ranges. Shared by the drawing and the layout check."""
    nm = len(ex.measures)
    mw = (st["w"] - st["fb"]) / nm
    xs, bars = [], []
    L = meter_len(ex.meter)
    for mi, toks in enumerate(ex.measures):
        m0 = st["fb"] + mi * mw
        usable = mw - 2 * st["pad"] - 4
        xs.append([m0 + st["pad"] + float(t.start / L) * usable + st["off"] for t in toks])
        bars.append((m0, m0 + mw))
    return xs, bars


def ex_height(mode, sty_name=None):
    st = STY[sty_name or mode]
    return st["y0"] + (st["boxh"] + 21 if mode == "ws" else 1.75 * st["s"] + st["cnt"] * 0.8 + 2.5)


def exercise_svg(ex, mode, sty_name=None):
    """mode 'ws' (blank count boxes) or 'key' (counts written in, compact); sty_name picks the size (the cover draws key mode at worksheet size)."""
    st = STY[sty_name or mode]
    s, y0, w = st["s"], st["y0"], st["w"]
    h = ex_height(mode, sty_name)
    xs, bars = exercise_geometry(ex, st)
    out = [f'<svg class="ex" data-mode="{mode}" data-ex="{ex.id}" data-meter="{ex.meter}" data-s="{s}" xmlns="http://www.w3.org/2000/svg" '
           f'viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}pt" height="{h:.0f}pt" style="display:block">']
    out.append(f'<text class="xn" x="0" y="{y0 + 5:.1f}" font-family="Oswald" font-weight="700" font-size="{st["num"]}">{ex.num}</text>')
    out.append(f'<line class="stf" x1="{st["x0"]}" y1="{y0}" x2="{w - 1}" y2="{y0}" stroke="#000" stroke-width="{STAFF_W * s:.2f}"/>')
    out.append(f'<line class="bl" x1="{st["x0"]}" y1="{y0 - 2 * s}" x2="{st["x0"]}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="{st["sw"]}"/>')
    n, d = METERS[ex.meter]
    out.append(g(0xE080 + n, st["x0"] + 0.75 * s, y0 - s, 4 * s))
    out.append(g(0xE080 + d, st["x0"] + 0.75 * s, y0 + s, 4 * s))
    sw = STEM_W * s
    for mi, toks in enumerate(ex.measures):
        out.append(f'<g class="meas">')
        runs = beam_groups(ex.meter, toks)
        beamed = {i for r in runs if len(r) > 1 for i in r}
        for i, t in enumerate(toks):
            cx = xs[mi][i]
            out.append(f'<g class="tok" data-count="{t.count}" data-x="{cx:.2f}">')
            if i in beamed:
                left = cx - HEAD_X * s / 2
                out.append(g(HEAD_GLYPH["eighth"], left, y0, 4 * s))
                sx = left + HEAD_X * s - sw / 2
                out.append(f'<line class="stem" x1="{sx:.2f}" y1="{y0 - 0.168 * s:.2f}" x2="{sx:.2f}" y2="{y0 - 3.5 * s:.2f}" stroke="#000" stroke-width="{sw:.2f}"/>')
            else:
                out.append(token_svg(t.kind, t.rest, t.dot, cx, y0, s))
            if mode == "ws":
                out.append(f'<rect class="box" x="{cx - st["boxw"] / 2:.2f}" y="{y0 + 17:.1f}" width="{st["boxw"]}" height="{st["boxh"]}" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>')
            else:
                out.append(f'<text class="ct" x="{cx:.2f}" y="{y0 + 1.75 * s + st["cnt"] * 0.8:.1f}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{st["cnt"]}" fill="{ACCENT}">{escape(t.count)}</text>')
            out.append("</g>")
        for r in runs:
            if len(r) > 1:
                x1 = xs[mi][r[0]] - HEAD_X * s / 2 + HEAD_X * s - sw
                x2 = xs[mi][r[-1]] - HEAD_X * s / 2 + HEAD_X * s
                out.append(f'<rect class="beam" x="{x1:.2f}" y="{y0 - 3.5 * s:.2f}" width="{x2 - x1:.2f}" height="{0.5 * s:.2f}" fill="#000"/>')
        out.append("</g>")
        bx = bars[mi][1]
        last = mi == len(ex.measures) - 1
        if last:
            out.append(f'<line class="bl" x1="{bx - 5.2:.1f}" y1="{y0 - 2 * s}" x2="{bx - 5.2:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="{st["sw"]}"/>')
            out.append(f'<line class="bl fin" x1="{bx - 2.4:.1f}" y1="{y0 - 2 * s}" x2="{bx - 2.4:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="3"/>')
        else:
            out.append(f'<line class="bl" x1="{bx:.1f}" y1="{y0 - 2 * s}" x2="{bx:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="{st["sw"]}"/>')
    out.append("</svg>")
    return "".join(out)


# ------------------------------------------------------------------ drawing: note rows
NSTY = {
    "ws": dict(s=8.0, w=540.0, x0=86.0, x1=508.0, top=5.6, boxw=28.0, boxh=22.0, font=17, clefx=6.0),
    "key": dict(s=4.2, w=262.0, x0=50.0, x1=244.0, top=5.45, boxw=0.0, boxh=0.0, font=9.5, clefx=4.0),
}


def note_xs(n, sty):
    return [sty["x0"] + i * (sty["x1"] - sty["x0"]) / (n - 1) for i in range(n)]


def note_row_height(mode):
    sty = NSTY[mode]
    s = sty["s"]
    return sty["top"] * s + (2.4 * s + sty["boxh"] + 3 if mode == "ws" else 1.63 * s + 9 + 2.5)


def note_row_svg(row, mode, idx, sty_name=None, accent_fill=None):
    """One staff with a clef and quarter notes; blank boxes (ws) or the letters written in (key)."""
    sty = NSTY[sty_name or mode]
    s = sty["s"]
    yb = sty["top"] * s
    w = sty["w"]
    compact = sty is NSTY["key"]
    h = sty["top"] * s + (1.63 * s + 9 + 2.5 if compact else 2.4 * s + (sty["boxh"] if mode == "ws" else 20.0) + 3)
    box_y = yb + 2.4 * s
    out = [f'<svg class="nr" data-mode="{mode}" data-row="{idx}" data-s="{s}" '
           f'xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.1f}" width="{w:.0f}pt" height="{h:.1f}pt" style="display:block">']
    for i in range(5):
        y = yb - i * s
        out.append(f'<line class="sl" x1="0" y1="{y:.2f}" x2="{w - 1:.0f}" y2="{y:.2f}" stroke="#000" stroke-width="{STAFF_W * s:.2f}"/>')
    out.append(f'<line class="sb" x1="0.6" y1="{yb - 4 * s:.2f}" x2="0.6" y2="{yb:.2f}" stroke="#000" stroke-width="{0.14 * s:.2f}"/>')
    if row.clef == "treble":
        out.append(g(0xE050, sty["clefx"], yb - s, 4 * s))
    else:
        out.append(g(0xE062, sty["clefx"], yb - 3 * s, 4 * s))
    sw = STEM_W * s
    for p, cx in zip(row.pitches, note_xs(len(row.pitches), sty)):
        st = staff_step(p, row.clef)
        y = yb - st * s / 2
        nx = cx - HEAD_X * s / 2
        out.append(f'<g class="nt" data-x="{cx:.2f}">')
        lines = list(range(-2, st - 1, -2)) if st <= -2 else (list(range(10, st + 1, 2)) if st >= 10 else [])
        for ls in lines:
            ly = yb - ls * s / 2
            out.append(f'<line class="led" x1="{nx - 0.4 * s:.2f}" y1="{ly:.2f}" x2="{nx + 1.58 * s:.2f}" y2="{ly:.2f}" stroke="#000" stroke-width="{LEDGER_W * s:.2f}"/>')
        out.append(g(0xE0A4, nx, y, 4 * s))
        if st < 4:
            x = nx + HEAD_X * s - sw / 2
            out.append(f'<line class="stem" x1="{x:.2f}" y1="{y - 0.168 * s:.2f}" x2="{x:.2f}" y2="{y - 3.5 * s:.2f}" stroke="#000" stroke-width="{sw:.2f}"/>')
        else:
            x = nx + sw / 2
            out.append(f'<line class="stem" x1="{x:.2f}" y1="{y + 0.168 * s:.2f}" x2="{x:.2f}" y2="{y + 3.5 * s:.2f}" stroke="#000" stroke-width="{sw:.2f}"/>')
        if mode == "ws":
            out.append(f'<rect class="box" x="{cx - sty["boxw"] / 2:.2f}" y="{box_y:.1f}" width="{sty["boxw"]}" height="{sty["boxh"]}" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>')
        else:
            out.append(f'<text class="wl" x="{cx:.2f}" y="{(yb + 1.63 * s + 9) if compact else (box_y + sty["font"] * 0.8):.1f}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{sty["font"]}" fill="{accent_fill or ACCENT}">{p[0]}</text>')
        out.append("</g>")
    out.append("</svg>")
    return "".join(out)


# ---- symbols: each drawn in a 100 x 60 cell, staff bottom line at y=44, space 7 (same size as the worksheets)
SY_YB, SY_S = 44.0, 7.0


def _staff(x0=4, x1=96):
    return "".join(f'<line x1="{x0}" y1="{SY_YB - i * SY_S:.1f}" x2="{x1}" y2="{SY_YB - i * SY_S:.1f}" stroke="#000" stroke-width="1.1"/>' for i in range(5))


def _note(cx, step, stem_up_=True, head=0xE0A4):
    y = SY_YB - step * SY_S / 2
    nx = cx - 1.18 * SY_S / 2
    sw = 0.13 * SY_S
    out = g(head, nx, y, 4 * SY_S)
    if stem_up_:
        x = nx + 1.18 * SY_S - sw / 2
        out += f'<line x1="{x:.2f}" y1="{y - 0.168 * SY_S:.2f}" x2="{x:.2f}" y2="{y - 3.5 * SY_S:.2f}" stroke="#000" stroke-width="{sw:.2f}"/>'
    else:
        x = nx + sw / 2
        out += f'<line x1="{x:.2f}" y1="{y + 0.168 * SY_S:.2f}" x2="{x:.2f}" y2="{y + 3.5 * SY_S:.2f}" stroke="#000" stroke-width="{sw:.2f}"/>'
    return out, y


def _gt(cp, x, y, size, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Bravura" font-size="{size}" fill="#000">{cp}</text>'


def symbol_inner(sid):
    yb, s = SY_YB, SY_S
    mid = yb - 2 * s
    if sid == "treble":
        return _staff() + g(0xE050, 38, yb - s, 4 * s)
    if sid == "bass":
        return _staff() + g(0xE062, 38, yb - 3 * s, 4 * s)
    if sid == "quarterrest":
        return _staff() + g(0xE4E5, 44, mid, 4 * s)
    if sid == "halfrest":
        return _staff() + g(0xE4E4, 43, mid, 4 * s)
    if sid == "wholerest":
        return _staff() + g(0xE4E3, 43, yb - 3 * s, 4 * s)
    if sid == "sharp":
        return _staff() + g(0xE262, 43, mid, 4 * s)
    if sid == "flat":
        return _staff() + g(0xE260, 43, mid, 4 * s)
    if sid == "natural":
        return _staff() + g(0xE261, 43, mid, 4 * s)
    if sid == "timesig":
        return _staff() + g(0xE083, 40, yb - 3 * s, 4 * s) + g(0xE084, 40, yb - s, 4 * s)
    if sid == "repeat":
        return _staff() + g(0xE040, 40, yb, 4 * s)
    if sid == "final":
        return (_staff() + f'<line x1="62" y1="{yb - 4 * s}" x2="62" y2="{yb}" stroke="#000" stroke-width="1.2"/>'
                f'<line x1="68.5" y1="{yb - 4 * s}" x2="68.5" y2="{yb}" stroke="#000" stroke-width="4"/>')
    if sid == "double":
        return (_staff() + f'<line x1="62" y1="{yb - 4 * s}" x2="62" y2="{yb}" stroke="#000" stroke-width="1.2"/>'
                f'<line x1="67" y1="{yb - 4 * s}" x2="67" y2="{yb}" stroke="#000" stroke-width="1.2"/>')
    if sid == "fermata":
        n, y = _note(46, 4, False)
        return _staff() + n + g(0xE4C0, 46.2, yb - 4 * s - 5, 4 * s)
    if sid == "staccato":
        n, y = _note(46, 2, True)
        return _staff() + n + g(0xE4A3, 47.5, y + 1.5 * s + 4, 4 * s)
    if sid == "accent":
        n, y = _note(46, 2, True)
        return _staff() + n + g(0xE4A1, 47, y + 1.5 * s + 4, 4 * s)
    if sid == "tie":
        a, ya = _note(30, 3, True)
        b, yb2 = _note(70, 3, True)
        arc = (f'<path d="M 32 {ya + 5:.1f} Q 50 {ya + 18:.1f} 68 {yb2 + 5:.1f} Q 50 {ya + 15:.1f} 32 {ya + 5:.1f} Z" fill="#000"/>')
        return _staff() + a + b + arc
    if sid == "forte":
        return _gt("&#xE522;", 50, 40, 32)
    if sid == "piano":
        return _gt("&#xE520;", 50, 40, 32)
    if sid == "pp":
        return _gt("&#xE52B;", 50, 40, 32)
    if sid == "ff":
        return _gt("&#xE52F;", 50, 40, 32)
    if sid == "mf":
        return _gt("&#xE52D;", 50, 40, 32)
    if sid == "crescendo":
        return ('<path d="M 18 30 L 82 18 M 18 30 L 82 42" stroke="#000" stroke-width="2" fill="none" stroke-linecap="round"/>')
    if sid == "decrescendo":
        return ('<path d="M 18 18 L 82 30 M 18 42 L 82 30" stroke="#000" stroke-width="2" fill="none" stroke-linecap="round"/>')
    raise KeyError(sid)


def symbol_svg(sid, w=100, h=60, pt=None):
    size = f'width="{pt[0]}pt" height="{pt[1]}pt"' if pt else f'width="{w}pt" height="{h}pt"'
    return (f'<svg class="sym" data-sym="{sid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 60" {size} style="display:block">'
            f'{symbol_inner(sid)}</svg>')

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



# ------------------------------------------------------------------ page chrome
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
.tag .lv.ak { background: ACCENT; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.name { display: flex; gap: 18pt; font-size: 12pt; margin: 9pt 0 5pt; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.6in; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: 1pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.sec { margin-top: 4pt; }
.sh { display: flex; align-items: center; gap: 7pt; border-bottom: 1pt solid #000; padding-bottom: 2pt; margin-bottom: 6pt; }
.sh .h { font-size: 15pt; letter-spacing: .03em; }
.sh .h i { font-style: normal; display: inline-block; background: ACCENT; color: #fff; border-radius: 3pt; width: 17pt; text-align: center; margin-right: 6pt; font-size: 13pt; padding: 1pt 0 2pt; }
.sh .si { font-size: 10.5pt; font-style: italic; margin-left: auto; text-align: right; }
.body { flex: 1; display: flex; flex-direction: column; justify-content: space-between; padding-bottom: 12pt; }
.rhs svg, .nrs svg { margin: 0 0 3pt; }
.qwrap { display: flex; gap: 14pt; align-items: stretch; }
.qcard { flex: 0 0 196pt; border: 1.3pt solid #000; border-radius: 6pt; display: flex; align-items: center; justify-content: center; padding: 4pt; min-height: 112pt; }
.qcard svg { width: 100%; height: auto; }
.qcard .word { font-family: 'Source Sans 3'; font-style: italic; font-weight: 700; font-size: 31pt; text-align: center; line-height: 1.05; }
.qopts { flex: 1; display: flex; flex-direction: column; justify-content: space-between; }
.qgrid { display: grid; grid-template-columns: 1fr 1fr; gap: 5pt 7pt; }
.qo { display: flex; align-items: center; gap: 6pt; border: 1pt solid #000; border-radius: 5pt; padding: 5pt 6pt; font-size: 11.5pt; line-height: 1.15; min-height: 33pt; }
.qo b { flex: none; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; border-radius: 3pt; width: 16pt; text-align: center; font-size: 11pt; }
.qans { display: flex; align-items: center; gap: 8pt; justify-content: flex-end; font-size: 11.5pt; font-weight: 600; margin-top: 6pt; }
.qans span { display: inline-block; width: 34pt; height: 22pt; border: 1.2pt solid #000; border-radius: 4pt; }
.score { display: flex; align-items: center; justify-content: space-between; border: 1.3pt dashed #000; border-radius: 6pt; padding: 6pt 10pt; font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 11pt; letter-spacing: .03em; margin-top: 6pt; }
.score .sb { display: inline-block; width: 28pt; height: 17pt; border: 1pt solid #000; border-radius: 3pt; vertical-align: middle; margin: 0 3pt 0 5pt; background: #fff; }
.score .tt { font-weight: 700; }
.score small { font-weight: 300; text-transform: none; font-size: 10pt; letter-spacing: 0; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13.5pt; margin: 11pt 0 4pt; letter-spacing: .02em; }
.doc h2 .acc { color: ACCENT; }
.doc p, .doc li { font-size: 10.5pt; line-height: 1.36; margin: 0 0 4.5pt; }
.doc ul { margin: 0 0 4pt; padding-left: 16pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 8pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 10pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 3pt 6pt; text-align: left; vertical-align: top; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; }
.cols { display: flex; gap: 22pt; }
.cols > div { flex: 1; min-width: 0; }
.small { font-size: 9pt !important; color: #333; }
.steps { counter-reset: st; margin: 0 0 4pt; padding: 0; list-style: none; }
.steps li { counter-increment: st; position: relative; padding-left: 28pt; margin-bottom: 6pt; }
.steps li::before { content: counter(st); position: absolute; left: 0; top: 0; width: 20pt; height: 20pt; background: #000; color: #fff; border-radius: 50%;
                    font-family: 'Oswald'; font-weight: 700; text-align: center; line-height: 21pt; font-size: 11pt; }
.trk { display: flex; gap: 18pt; }
.trk table { flex: 1; border-collapse: collapse; font-size: 10pt; }
.trk th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9pt; background: #000; color: #fff; border: 1pt solid #000; padding: 3pt 2pt; text-align: center; }
.trk td { border: 1pt solid #000; height: 28pt; text-align: center; padding: 0; }
.trk td.d { font-family: 'Oswald'; font-weight: 700; width: 30pt; font-size: 12pt; }
.trk td.date { width: 60pt; }
.trk td.t { background: #f1f1f1; }
.kgrid { display: grid; grid-template-columns: 262pt 262pt; gap: 5pt 16pt; margin-top: 6pt; }
.kd { border-bottom: .6pt solid #bbb; padding-bottom: 1.5pt; }
.kd .kt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; border-bottom: 1pt solid #000; padding-bottom: 1.5pt; margin-bottom: 2pt; display: flex; justify-content: space-between; }
.kd .kt span { font-weight: 300; text-transform: none; font-size: 9pt; }
.kd svg { display: block; }
.kq { display: flex; align-items: center; gap: 6pt; margin-top: 3pt; font-size: 9pt; line-height: 1.1; min-height: 21pt; }
.kq svg { width: 34pt; height: auto; flex: none; border: .8pt solid #999; border-radius: 3pt; }
.kq .kw { flex: none; font-style: italic; font-weight: 700; font-size: 11pt; }
.kq b.kl { flex: none; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; border-radius: 3pt; width: 15pt; text-align: center; font-size: 10.5pt; }
""".replace("ACCENT", ACCENT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}{COVER_CSS}</style></head><body>{"".join(pages)}</body></html>')


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"

# page numbers: 1 cover, 2 teacher, 3 tracker, 4-33 the 30 days, 34-37 answer keys, 38 thank you, 39 terms
P_COVER, P_TEACH, P_TRACK, P_WS0 = 1, 2, 3, 4
KEY_PER = 8
N_KEYPAGES = -(-NDAYS // KEY_PER)
P_KEY0 = P_WS0 + NDAYS
P_THANKS = P_KEY0 + N_KEYPAGES
P_TERMS = P_THANKS + 1
TOTAL_PAGES = P_TERMS


def ws_page_no(di):
    return P_WS0 + di


def key_page_no(di):
    return P_KEY0 + di // KEY_PER


def sec_head(letter, name, hint):
    return f'<div class="sh"><div class="h"><i>{letter}</i>{name}</div><div class="si">{escape(hint)}</div></div>'


def rhythm_hint(day, di):
    meters = list(dict.fromkeys(e.meter for e in day.rhythm))
    eighths = any(t.kind == "eighth" for e in day.rhythm for ms in e.measures for t in ms)
    bits = []
    for m in meters:
        if m == "6/8":
            bits.append("6/8: 1 2 3 4 5 6")
        else:
            n = METERS[m][0]
            bits.append(f"{m}: " + (" ".join(str(i) if j == 0 else "&" for i in range(1, n + 1) for j in (0, 1)) if eighths else " ".join(str(i) for i in range(1, n + 1))))
    return "Write the count under every note and rest.  " + " · ".join(bits)


def question_html(q, mode):
    """Question card for the worksheet (mode ws) or the compact key line (mode key)."""
    if mode == "ws":
        if q.kind == "term":
            card = f'<div class="word" data-term="{q.shown}">{escape(TERMS[q.shown][0])}</div>'
        else:
            card = symbol_svg(q.shown, pt=None).replace('width="100pt" height="60pt"', 'width="170pt" height="102pt"')
        opts = "".join(f'<div class="qo" data-letter="{L}" data-id="{i}"><b>{L}</b><span>{escape(q_text(q.kind, i))}</span></div>' for L, i in q.options)
        return (f'<div class="qwrap" data-kind="{q.kind}"><div class="qcard">{card}</div><div class="qopts"><div class="qgrid">{opts}</div>'
                f'<div class="qans">My answer <span></span></div></div></div>')
    if q.kind == "term":
        shown = f'<div class="kw" data-term="{q.shown}">{escape(TERMS[q.shown][0])}</div>'
    else:
        shown = symbol_svg(q.shown)
    return (f'<div class="kq" data-kind="{q.kind}" data-letter="{q.answer}">{shown}<b class="kl">{q.answer}</b>'
            f'<span>{escape(q.text(q.answer))}</span></div>')


def worksheet_page(di, days, watermark=False):
    day = days[di]
    clef, pool, meters, allowed, featured, focus = DAYS[di]
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    notes = note_row_svg(day.notes, "ws", 1)
    rhythm = "".join(exercise_svg(e, "ws") for e in day.rhythm)
    q = day.q
    score = (f'<div class="score"><span>Check with the key:</span><span>A<i class="sb"></i>/ {SCORE_A}</span><span>B<i class="sb"></i>/ {SCORE_B}</span>'
             f'<span>C<i class="sb"></i>/ {SCORE_C}</span><span class="tt">Total<i class="sb"></i>/ {SCORE_TOTAL}</span></div>')
    return (f'<section class="page" data-day="{day.n}">{wm}'
            f'<div class="top"><div class="h t">Music Bell-Ringer<small>Day {day.n} · {escape(focus)}</small></div>'
            f'<div class="tag"><div class="lv">DAY {day.n}</div><div class="ln">Week {WEEK_OF[di]} · about 5 minutes</div></div></div>'
            f'<div class="name">Name<span></span>Date<span class="d"></span></div>'
            f'<div class="body">'
            f'<div class="sec">{sec_head("A", "Name the Notes", "Write the letter name of each note in its box.")}<div class="nrs">{notes}</div></div>'
            f'<div class="sec">{sec_head("B", "Count the Rhythm", rhythm_hint(day, di))}<div class="rhs">{rhythm}</div></div>'
            f'<div class="sec">{sec_head("C", Q_HEAD[q.kind], Q_PROMPT[q.kind])}{question_html(q, "ws")}</div>'
            f'{score}</div>{foot(COPY, f"Answer key on page {key_page_no(di)} · Page {ws_page_no(di)}")}</section>')


def key_day(di, days):
    day = days[di]
    notes = note_row_svg(day.notes, "key", 1)
    rhythm = "".join(exercise_svg(e, "key") for e in day.rhythm)
    return (f'<div class="kd" data-day="{day.n}"><div class="kt"><div>Day {day.n}</div><span>page {ws_page_no(di)}</span></div>'
            f'{notes}{rhythm}{question_html(day.q, "key")}</div>')


def key_page(kp, days, watermark=False):
    pis = list(range(kp * KEY_PER, min(NDAYS, (kp + 1) * KEY_PER)))
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    return (f'<section class="page" data-key="{kp + 1}">{wm}'
            f'<div class="top"><div class="h t">Answer Key<small>Days {pis[0] + 1} to {pis[-1] + 1}</small></div>'
            f'<div class="tag"><div class="lv ak">ANSWER KEY</div><div class="ln">Letters, counts and the answer to part C</div></div></div>'
            f'<div class="kgrid">{"".join(key_day(di, days) for di in pis)}</div>'
            f'<div style="flex:1"></div>{foot(COPY, f"Answer key · Page {P_KEY0 + kp}")}</section>')


# ------------------------------------------------------------------ teacher, tracker, thanks, terms
WEEK_TEXT = [
    ("Days 1-10", "Easy", "Notes inside the staff: treble and bass lines and spaces. Quarter, half and whole notes and rests in 4/4, 3/4 and 2/4."),
    ("Days 11-20", "Medium", "Eighth-note pairs and eighth rests. Every meter mixed; treble and bass staff notes in any order."),
    ("Days 21-30", "Harder", "One ledger line above and below the staff, dotted half notes, dotted quarter plus eighth, and simple 6/8 (counted 1 to 6)."),
]


def teacher_page():
    wk = "".join(f'<tr><td style="white-space:nowrap"><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>' for a, b, c in WEEK_TEXT)
    return (f'<section class="page doc"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">{TITLE}: Note Names and Rhythm · 30 daily warm-ups · grades 3-8</div></div>'
            f'<div class="cols"><div>'
            f'<h2>A bell-ringer in 5 minutes</h2><ol class="steps">'
            f'<li><b>Before the bell.</b> Put the day\'s page on the projector, hand it out at the door, or have students open their notebooks. Nothing to cut, set up or sharpen: students need a pencil.</li>'
            f'<li><b>Minutes 0 to 4.</b> Students work alone and in silence: A (seven note names), B (two rhythm lines), C (one question). Early finishers check their counts by clapping softly.</li>'
            f'<li><b>Minute 5.</b> Reveal the answers: show the key on the projector, read them aloud, or let partners swap and check. Students write their score in the strip at the bottom of the page.</li></ol>'
            f'<h2>Three ways to use it</h2><ul>'
            f'<li><b>Projector.</b> Display the page and have students copy the answers into a notebook, or answer aloud together.</li>'
            f'<li><b>Print.</b> One page a day, single-sided. Keep the 30 pages in a folder in day order; the key is 4 pages.</li>'
            f'<li><b>Student notebook.</b> Students write the day number and answers (A: 7 letters, B: counts, C: the letter) in a music notebook, so there is nothing to print or collect.</li></ul>'
            f'<h2>Scoring</h2><p>Each page is out of {SCORE_TOTAL}: A is {SCORE_A} (one per note), B is {SCORE_B} (one per rhythm line, all counts right), C is {SCORE_C}. '
            f'Students write the score at the bottom and in the tracker on page {P_TRACK}.</p>'
            f'</div><div>'
            f'<h2>Three weeks, rising difficulty</h2><table style="font-size:9.5pt"><tr><th>Days</th><th>Level</th><th>What is new</th></tr>{wk}</table>'
            f'<h2>How to count (part B)</h2><ul>'
            f'<li>Write the count under every note and rest, where it begins. A half note on 1 gets a 1; the 2 is held, so nothing is written for it.</li>'
            f'<li>Eighth notes: 1 &amp; 2 &amp; 3 &amp; 4 &amp;. The &amp; is the half beat.</li>'
            f'<li>6/8 (week 3 only): count six eighths, 1 2 3 4 5 6. A dotted quarter gets one count and lasts three (it begins on 1 or 4).</li></ul>'
            f'<h2>Part C: symbols and words</h2><p>Days 1-10 name a symbol (clefs, dynamics, rests, repeat and barlines, accidentals). Days 11-20 ask what an Italian word means (tempo and dynamics). '
            f'Days 21-30 ask what a symbol tells you to do. Each question has four choices and one right answer.</p>'
            f'<h2>Standards</h2><p>Practises reading and identifying notation: pitch names, rhythm and meter, and music symbols and terms. Supports the National Core Arts Standards for Music '
            f'(MU:Pr4.2, MU:Re7.1), grades 3-8. A short daily practice, not a full curriculum. No songs, lyrics or copyrighted characters are used.</p>'
            f'</div></div>{foot(COPY, "Page 2")}</section>')


def tracker_page():
    def rows(a, b):
        return "".join(f'<tr><td class="d">{d}</td><td class="date"></td><td></td><td></td><td></td><td class="t"></td></tr>' for d in range(a, b + 1))
    head = f'<tr><th>Day</th><th>Date</th><th>A /{SCORE_A}</th><th>B /{SCORE_B}</th><th>C /{SCORE_C}</th><th>Total /{SCORE_TOTAL}</th></tr>'
    return (f'<section class="page doc"><div class="rule"><h1>My Bell-Ringer Tracker</h1>'
            f'<div class="l" style="font-size:13pt">Write your score after you check with the answer key.</div></div>'
            f'<div class="name" style="margin-top:2pt">Name<span></span>Class<span class="d"></span></div>'
            f'<div class="trk"><table>{head}{rows(1, 15)}</table><table>{head}{rows(16, 30)}</table></div>'
            f'<h2>Week totals</h2>'
            f'<div class="score" style="margin-top:0"><span>Week 1 (days 1-10)<i class="sb"></i>/ {10 * SCORE_TOTAL}</span><span>Week 2 (days 11-20)<i class="sb"></i>/ {10 * SCORE_TOTAL}</span>'
            f'<span>Week 3 (days 21-30)<i class="sb"></i>/ {10 * SCORE_TOTAL}</span></div>'
            f'<p style="margin-top:8pt">One thing I got better at: <span style="display:inline-block;border-bottom:1pt solid #000;width:5.2in"></span></p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TRACK}")}</section>')


def thanks_page():
    return (f'<section class="page doc"><div class="rule"><h1>Thank You!</h1>'
            f'<div class="l" style="font-size:13pt">Please rate this resource</div></div>'
            f'<p style="font-size:13pt;line-height:1.45;margin-top:12pt">Thank you for choosing {TITLE}: Note Names and Rhythm. I hope the 30 warm-ups give your class a calm, focused start.</p>'
            f'<h2>Please leave a rating</h2><ul style="font-size:13pt">'
            f'<li style="font-size:12pt">Go to your <b>My Purchases</b> page on Teachers Pay Teachers and leave a rating. You earn TpT credits for feedback, and it helps other teachers find this resource.</li>'
            f'<li style="font-size:12pt">If something looks wrong, ask in the store\'s Q&amp;A tab and I will fix it.</li></ul>'
            f'<h2>More from {BRAND}</h2><p style="font-size:12pt">Follow the {BRAND} store for new music resources every week.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_THANKS}")}</section>')


def terms_page():
    return (f'<section class="page doc"><div class="rule"><h1>Terms of Use</h1>'
            f'<div class="l" style="font-size:13pt">Thank you for your purchase!</div></div>'
            f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use this resource with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Use the pages with your own students when you have a substitute teacher.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. '
            f'Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public website, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>Warm-up pages, layouts and answer keys: original work, {BRAND} by {STORE}.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TERMS}")}</section>')


def full_pages(days):
    pages = [cover_page(), teacher_page(), tracker_page()]
    pages += [worksheet_page(di, days) for di in range(NDAYS)]
    pages += [key_page(kp, days) for kp in range(N_KEYPAGES)]
    pages += [thanks_page(), terms_page()]
    return pages


PREVIEW_PICKS = [("ws", 0), ("ws", 14), ("ws", 26), ("key", 1)]   # 0-based day / key page; shown in this order


def preview_pages(days):
    return [worksheet_page(i, days, True) if k == "ws" else key_page(i, days, True) for k, i in PREVIEW_PICKS]


# ------------------------------------------------------------------ cover (PDF page and 2000 px square)
COVER_CSS = """
.cvr { width: 1000px; position: relative; display: flex; flex-direction: column; align-items: center; background: #fff; overflow: hidden; }
.cvr .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 32px; }
.cvr .panel { width: 100%; background: ACCENT; border-top: 3px solid #000; border-bottom: 3px solid #000; position: relative; display: flex; align-items: center; justify-content: center; margin-top: 22px; }
.cvr .inner { width: 928px; display: flex; gap: 26px; }
.cvr .card.fl { flex: 1; display: flex; flex-direction: column; justify-content: center; }
.cvr .col { display: flex; flex-direction: column; gap: 20px; }
.cvr .card { background: #fff; border: 3px solid #000; border-radius: 14px; padding: 12px 16px 12px; box-shadow: 0 3px 0 rgba(0,0,0,.35); }
.cvr .card .ch { display: flex; align-items: center; gap: 10px; margin-bottom: 4px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; letter-spacing: .03em; }
.cvr .card .ch i { font-style: normal; background: #000; color: #fff; border-radius: 50%; width: 30px; height: 30px; line-height: 31px; text-align: center; font-size: 19px; }
.cvr .card svg { width: 100%; height: auto; display: block; }
.cvr .qo2 { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; margin-top: 8px; }
.cvr .qo2 div { border: 2px solid #000; border-radius: 7px; padding: 5px 7px; font-size: 18px; line-height: 1.1; display: flex; gap: 6px; align-items: center; font-weight: 600; }
.cvr .qo2 b { background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; border-radius: 3px; width: 20px; text-align: center; font-size: 15px; flex: none; }
.cvr .pill { background: #000; color: #fff; border-radius: 14px; text-align: center; padding: 12px 10px 14px; }
.cvr .pill .p1 { font-family: 'Oswald'; font-weight: 700; font-size: 48px; line-height: 1; letter-spacing: .03em; }
.cvr .pill .p2 { font-family: 'Oswald'; font-weight: 500; font-size: 21px; letter-spacing: .12em; text-transform: uppercase; margin-top: 4px; }
.cvr .rib { position: absolute; bottom: -26px; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 34px; letter-spacing: .03em; padding: 7px 18px 9px; z-index: 3; white-space: nowrap; }
.cvr .ttl { text-align: center; width: 100%; }
.cvr .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; white-space: nowrap; }
.cvr .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.cvr .band { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; position: absolute; left: 0; bottom: 0; }
.cvr .band em { font-style: normal; color: ACCENT; }
""".replace("ACCENT", ACCENT)

COVER_NOTES = NoteRow("treble", ["E4", "G4", "B4", "D5", "F5", "A4", "C5"])
COVER_EX = Ex(0, 1, "4/4", [make_measure("4/4", ["Q", "E2", "H"]), make_measure("4/4", ["QR", "Q", "E2", "Q"])])


def cover_inner(h):
    ph = 500 if h <= 1000 else 650
    ih = 380 if h <= 1000 else 500
    notes = note_row_svg(COVER_NOTES, "key", 1, sty_name="ws")
    ex = exercise_svg(COVER_EX, "key", "ws")
    ex2 = ""
    opts = [("A", "piano"), ("B", "forte"), ("C", "mezzo forte"), ("D", "crescendo")]
    qo = "".join(f'<div><b>{a}</b>{b}</div>' for a, b in opts)
    return (f'<div class="cvr" style="height:{h}px"><div class="store">{BRAND}</div>'
            f'<div class="panel" style="height:{ph}px"><div class="inner" style="height:{ih}px">'
            f'<div class="col" style="width:528px"><div class="card fl" style="transform:rotate(-1.2deg)"><div class="ch"><i>A</i>Name the notes</div>{notes}</div>'
            f'<div class="card fl" style="transform:rotate(.8deg)"><div class="ch"><i>B</i>Count the rhythm</div>{ex}{ex2}</div></div>'
            f'<div class="col" style="width:374px"><div class="card" style="transform:rotate(1.2deg)"><div class="ch"><i>C</i>Symbol check</div>'
            f'<div style="width:150px;margin:0 auto">{symbol_svg("forte").replace('font-size="32"', 'font-size="48"').replace('y="40"', 'y="42"')}</div><div class="qo2">{qo}</div></div>'
            f'<div class="pill" style="transform:rotate(-.8deg)"><div class="p1">30 DAYS</div><div class="p2">Easy to harder in 3 weeks</div></div></div>'
            f'</div>'
            f'<div class="rib" style="left:34px;transform:rotate(-2deg)">30 daily pages</div>'
            f'<div class="rib" style="right:34px;transform:rotate(1.5deg)">Answer keys included</div></div>'
            f'<div class="ttl" style="margin-top:{70 if h <= 1000 else 96}px">'
            f'<div class="hd" style="font-size:106px">Music Bell-Ringers</div>'
            f'<div class="hd" style="font-size:50px;margin-top:14px">Note names and rhythm · Grades 3–8</div>'
            f'<div class="sub" style="font-size:30px;margin-top:12px">30 no-prep daily warm-ups · 5 minutes each</div></div>'
            f'<div class="band">Note names <em>·</em> rhythm <em>·</em> music symbols <em>·</em> 5 minutes a day</div></div>')


def cover_page():
    return f'<section class="page" style="padding:0"><div style="zoom:.816;width:1000px">{cover_inner(1294)}</div></section>'


# ------------------------------------------------------------------ square images
SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 32px; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; white-space: nowrap; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; }
.sq .band em { font-style: normal; color: ACCENT; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; overflow: hidden; }
.shot img { display: block; width: 100%; }
.swm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 18px; line-height: 1.1; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 18px; margin-top: 3px; }
.rib2 { background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .03em; padding: 7px 18px 9px; white-space: nowrap; }
.callout { border: 3px solid #000; border-radius: 14px; background: #fff; padding: 12px 16px 14px; }
.callout .ch { display: flex; align-items: center; gap: 10px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 26px; line-height: 1.05; }
.callout .ch i { font-style: normal; background: ACCENT; color: #fff; border-radius: 50%; width: 38px; height: 38px; line-height: 39px; text-align: center; font-size: 23px; flex: none; }
.callout .cd { font-family: 'Oswald'; font-weight: 300; font-size: 21px; margin-top: 5px; line-height: 1.15; }
.step { display: flex; align-items: center; gap: 22px; width: 900px; }
.step .num { flex: none; width: 66px; height: 66px; border-radius: 50%; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 40px; line-height: 68px; text-align: center; }
.step .txt { flex: none; width: 240px; }
.step .txt b { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 28px; line-height: 1.05; }
.step .txt span { display: block; font-family: 'Oswald'; font-weight: 300; font-size: 21px; line-height: 1.15; margin-top: 5px; }
.step .art { flex: 1; border: 2px solid #000; border-radius: 8px; background: #fff; padding: 14px 16px; box-shadow: 6px 6px 0 #000; }
.step .art svg { width: 100%; height: auto; display: block; }
.wk { border: 3px solid #000; border-radius: 14px; padding: 12px 14px 14px; background: #fff; }
.wk .wn { font-family: 'Oswald'; font-weight: 700; font-size: 20px; letter-spacing: .08em; color: ACCENT; }
.wk .wt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30px; line-height: 1.05; }
.wk .wd { font-family: 'Oswald'; font-weight: 300; font-size: 22px; line-height: 1.2; margin-top: 5px; }
""".replace("ACCENT", ACCENT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}{CSS}{COVER_CSS}'
            f'html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{body}</body></html>')


def cover_square():
    return sq_doc(cover_inner(1000))


def preview_square_1(img):
    calls = [("A", "Name the notes", f"{NNOTES} notes on a treble or bass staff"),
             ("B", "Count the rhythm", f"{RH_LINES} one-line rhythms, count under every note and rest"),
             ("C", "Symbol check", "1 question: a symbol or a vocabulary word"),
             ("✓", "Answer keys", "All 30 days, 4 pages, plus a score strip and tracker")]
    cs = "".join(f'<div class="callout"><div class="ch"><i>{a}</i>{b}</div><div class="cd">{c}</div></div>' for a, b, c in calls)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:20px">One page, 5 minutes</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Three quick parts, no prep</div>'
        f'<div style="display:flex;gap:40px;margin-top:28px;width:920px;align-items:flex-start">'
        f'<div class="shot" style="width:500px;flex:none"><img src="{img}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div style="flex:1;display:flex;flex-direction:column;gap:16px;padding-top:6px"><div class="rib2" style="font-size:30px;align-self:flex-start;transform:rotate(-1.5deg)">30 daily pages + keys</div>{cs}</div></div>'
        f'<div class="band">30 daily pages <em>·</em> grades 3–8 <em>·</em> no prep</div></div>')


def preview_square_2(days):
    d = days[14]
    nrow = note_row_svg(d.notes, "ws", 1)
    rh = exercise_svg(d.rhythm[0], "ws")
    kn = note_row_svg(d.notes, "key", 1) + exercise_svg(d.rhythm[0], "key") + exercise_svg(d.rhythm[1], "key")
    steps = [("1", "Hand out or project", "One page a day. Students need only a pencil.", nrow),
             ("2", "Students work 5 minutes", "Letters, counts and one question.", rh),
             ("3", "Check with the key", "Answers for all 30 days on 4 key pages.", kn)]
    rows = "".join(f'<div class="step"><div class="num">{a}</div><div class="txt"><b>{b}</b><span>{c}</span></div><div class="art">{svg}</div></div>' for a, b, c, svg in steps)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:20px">How it works</div>'
        f'<div style="display:flex;flex-direction:column;gap:64px;margin-top:60px;align-items:center">{rows}</div>'
        f'<div class="band">No prep <em>·</em> 5 minutes <em>·</em> answer keys included</div></div>')


def preview_square_3(imgs):
    labs = [("Teacher page", "5-minute routine"), ("Tracker", "student score page"), ("Day 27", "week 3: ledger lines, 6/8"), ("Answer keys", "4 pages, all 30 days")]
    tiles = "".join(f'<div style="width:196px"><div class="shot"><img src="{src}"><div class="swm" style="font-size:44px">PREVIEW</div></div>'
                    f'<div class="lbl" style="font-size:20px">{a}<span style="font-size:16px">{b}</span></div></div>' for src, (a, b) in zip(imgs, labs))
    wk = "".join(f'<div class="wk" style="width:288px"><div class="wn">WEEK {i + 1} · {a.upper()}</div><div class="wt">{b}</div><div class="wd">{escape(c)}</div></div>'
                 for i, (a, b, c) in enumerate(WEEK_TEXT))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:62px;margin-top:20px">What is inside</div>'
        f'<div style="display:flex;gap:34px;margin-top:50px;align-items:flex-start;justify-content:center">{tiles}</div>'
        f'<div class="hd" style="font-size:44px;margin-top:70px">Three weeks, rising difficulty</div>'
        f'<div style="display:flex;gap:20px;margin-top:34px;justify-content:center">{wk}</div>'
        f'<div class="band">{TOTAL_PAGES} pages <em>·</em> 30 days <em>·</em> tracker <em>·</em> keys</div></div>')


# ------------------------------------------------------------------ listing files
def tpt_json():
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS, "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


INCLUDED = [("Cover page", 1), ("Teacher page: a bell-ringer in 5 minutes, three ways to use it, scoring and counting guide", 1),
            ("Student tracker and score page", 1), ("30 daily bell-ringer pages (A name the notes, B count the rhythm, C symbol or vocabulary check)", NDAYS),
            ("Answer keys for all 30 days, with the letters and counts written in", N_KEYPAGES), ("Thank-you and please-rate page", 1), ("Terms of use", 1)]
assert sum(n for _, n in INCLUDED) == TOTAL_PAGES


def description():
    inc = "\n".join(f"• {t} ({n} page{'s' if n != 1 else ''})" for t, n in INCLUDED)
    return f"""Need a bell-ringer that gets students working the moment they walk in, with no prep and nothing to cut out? These 30 daily warm-up pages give grade 3-8 music students five minutes of focused practice on note names, rhythm counting and music symbols, with answer keys and a score tracker, so the class settles quickly and you can take attendance.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
{inc}

EACH DAY HAS THREE PARTS
• A, Name the Notes: seven notes on a drawn treble or bass staff; students write the letter name under each (inside the staff, and one ledger line above and below in week 3)
• B, Count the Rhythm: two one-line rhythms; students write the count under every note and rest (4/4, 3/4 and 2/4; simple 6/8 in week 3)
• C, Symbol or Word Check: one multiple-choice question on a music symbol or term, such as clefs, dynamics, tempo words, rests, repeat signs and barlines

THREE WEEKS, RISING DIFFICULTY
• Days 1-10 (easy): notes inside the staff, quarter, half and whole notes and rests
• Days 11-20 (medium): eighth-note pairs and eighth rests, every meter mixed
• Days 21-30 (harder): ledger lines, dotted half notes, dotted quarter plus eighth, simple 6/8

HOW IT WORKS
Hand out a page at the door or put it on the projector. Students work alone for about four minutes, then you reveal the answers from the key (or let partners check) and they write their score at the bottom. The teacher page explains a five-minute routine and three ways to use the pages: projector, print, or a student notebook. Every staff, note and rest is drawn in standard notation, and every key is built from the same data as its page.

• Grades 3-8: general music, band, orchestra and choir
• Evergreen: works any time of the year, no seasonal theme
• Prints well in black and white
• No songs, lyrics or copyrighted characters

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.
"""


def upload_md():
    return f"""# UPLOAD: Music Bell-Ringers, Note Names and Rhythm (TpT 124)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`.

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
{description()}
```

## 3. Grades

3rd, 5th, 6th, 8th (`3rd-grade`, `5th-grade`, `6th-grade`, `8th-grade` in tpt.json; TpT allows four grade entries, so 4th and 7th are covered by the range in the text).

## 4. Subjects and tags

- Subject: Music
- Tags: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Resource type

- Worksheets
- Printables
- Activities

(`tools/tpt.js` does not set resource type; pick these by hand if TpT asks.)

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Pr4.2 (reading and identifying elements of notation), MU:Re7.1, grades 3-8. Leave blank if unsure.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. The {TOTAL_PAGES}-page single sits inside the $4.50-6.50 classroom-single band (queue price $5.00).

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): day 1 (week 1), day 15 (week 2), day 27 (week 3) and answer-key page 2.

## 9. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Run `node tools/tpt.js publish tpt/124-music-bell-ringers-note-names-rhythm --dry-run` first to confirm the tags and the "Other Digital Goods - No Physical Media" tax code.
- [ ] No "Part of the ... Bundle" line: no bundle exists. Add a bundle line only when one does.
"""


def qa_md(days):
    rows = []
    for di, d in enumerate(days):
        clef, pool, meters, allowed, featured, focus = DAYS[di]
        q = d.q
        shown = TERMS[q.shown][0] if q.kind == "term" else SYMBOLS[q.shown][0]
        rows.append(f"| {d.n} | {WEEK_OF[di]} | {clef}: {' '.join(d.notes.pitches)} | {', '.join(dict.fromkeys(e.meter for e in d.rhythm))} | "
                    f"{q.kind}: {shown} | {q.answer} ({q.text(q.answer)}) |")
    table = "\n".join(rows)
    return f"""# QA: 124 Music Bell-Ringers, Note Names and Rhythm (facts and sources)

Facts note written by `gen.py` on every build: what the product contains and where each convention comes from.

## Facts about the content
- 30 daily pages, 39 PDF pages: cover, teacher page, tracker, 30 days, 4 answer-key pages (8, 8, 8 and 6 days), thank-you page, terms page.
- Each day: 7 notes on one staff (treble on 15 days, bass on 15), 2 rhythm lines, 1 multiple-choice question. Score per day: 7 + 2 + 1 = 10.
- Weeks: days 1-10 notes inside the staff and quarter, half and whole notes and rests; days 11-20 eighth pairs and eighth rests; days 21-30 one ledger line above and below, dotted half, dotted quarter plus eighth, simple 6/8.
- Note ranges: treble C4 to A5 (C4 and A5 on one ledger line), bass E2 to C4 (E2 and C4 on one ledger line); no note needs two ledger lines. Days 21-30 each contain 2 or 3 ledger-line notes.
- Meters: 4/4, 3/4, 2/4; 6/8 only on days 27-30, counted 1 to 6 (a dotted quarter gets one count, on 1 or 4).
- Everything is drawn in code (Bravura glyphs, SVG lines); no pictures of real-world objects, no songs or lyrics.

## Conventions used (source: standard notation references)
- Stem direction: stems down on or above the middle line, up below it; stem on the right of the head going up, on the left going down. Source: Elaine Gould, Behind Bars (Faber Music, 2011), stem direction chapter.
- Treble clef G clef on the second line (G4); bass clef dots around the F line (F3). Source: Behind Bars, clefs chapter.
- Ledger lines for C4 (below the treble staff) and A5 (above); E2 and C4 for bass. Source: Behind Bars, staff and ledger lines.
- Beaming: eighth notes beamed within a beat (a dotted quarter in 6/8). Counting 1 & 2 & in simple meters and 1 2 3 4 5 6 in 6/8. Source: Behind Bars, rhythm and beaming; The Oxford Dictionary of Music, entries "Time signature" and "Compound time".
- Terms (allegro, adagio, andante, presto, moderato, largo, ritardando, accelerando, crescendo, diminuendo, piano, forte, mezzo forte, pianissimo, fortissimo, fermata, staccato, accent, tie, natural, sharp, flat, repeat sign, double and final barline): meanings as in The Oxford Dictionary of Music and Grove Music Online. These references were not opened on this machine; the meanings are standard and were written from general knowledge, so a reviewer should confirm any term in doubt.

## Day by day (the data the pages and keys are built from)
| Day | Week | Notes | Meters | Part C question | Part C answer |
|---|---|---|---|---|---|
{table}

## Checks run by `gen.py --check`
- Staff re-read from the drawing: five staff lines, clef glyph, note head position, ledger lines, stem side and direction, then letter names recomputed by a walk up the alphabet from the bottom line.
- Rhythm re-read from the drawn glyphs: note and rest glyphs, dots, beams, time signature digits, barlines; every bar adds up and every count is recomputed.
- Part C: every option set has 4 different texts and the key letter points at the dictionary answer for the drawn symbol or word.
- Layout: no overlaps between heads, rests, dots and barlines; images 2000x2000 with clear edges; cover ribbons clear of the title; fonts embedded.
"""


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


def pdf_png(src, page, name, dpi):
    subprocess.run(["pdftoppm", "-png", "-r", str(dpi), "-f", str(page), "-l", str(page), "-singlefile", src, os.path.join(BUILD, name)], check=True)


def build():
    os.makedirs(BUILD, exist_ok=True)
    days = make_days()
    problems = verify_data(days)
    if problems:
        print("\n".join(problems))
        sys.exit("data check failed; not rendering")
    full = write("resource.html", html_doc(full_pages(days), TITLE))
    prev = write("preview.html", html_doc(preview_pages(days), "Preview"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}])
    pdf_png(PDF, ws_page_no(14), "s_day15", 120)
    pdf_png(PDF, P_TEACH, "t_teacher", 90)
    pdf_png(PDF, P_TRACK, "t_track", 90)
    pdf_png(PDF, ws_page_no(26), "t_day27", 90)
    pdf_png(PDF, P_KEY0 + 1, "t_key", 90)
    sq = [write("cover.html", cover_square()), write("p1.html", preview_square_1("s_day15.png")),
          write("p2.html", preview_square_2(days)),
          write("p3.html", preview_square_3(["t_teacher.png", "t_track.png", "t_day27.png", "t_key.png"]))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(), f, indent=2, ensure_ascii=False)
        f.write("\n")
    with open(QA_MD, "w") as f:
        f.write(qa_md(days))
    print(f"built {PDF} ({TOTAL_PAGES} pages), {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json, QA.md")


# ------------------------------------------------------------------ checks
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont

_BR = TTFont(os.path.join(FONTS, "bravura.woff2"))
_GS = _BR.getGlyphSet()
_CM = _BR.getBestCmap()
_UPM = _BR["head"].unitsPerEm
DUR8 = {"whole": 8, "half": 4, "quarter": 2, "eighth": 1}
BAR8 = {"4/4": 8, "3/4": 6, "2/4": 4, "6/8": 6}
REST_CP = {0xE4E3: ("whole", 8), 0xE4E4: ("half", 4), 0xE4E5: ("quarter", 2), 0xE4E6: ("eighth", 1)}
NOTE_CP = {0xE1D2: ("whole", 8), 0xE1D3: ("half", 4), 0xE1D5: ("quarter", 2), 0xE1D7: ("eighth", 1)}


def gbox(cp, x, y, size):
    bp = BoundsPen(_GS)
    _GS[_CM[cp]].draw(bp)
    x0, y0, x1, y1 = bp.bounds
    k = size / _UPM
    return (x + x0 * k, y - y1 * k, x + x1 * k, y - y0 * k)


GLYPH_RE = re.compile(r'<text x="([\d.-]+)" y="([\d.-]+)" font-family="Bravura" font-size="([\d.]+)" fill="[^"]*">&#x([0-9A-F]+);</text>')
LINE_RE = re.compile(r'<line class="(\w+(?: \w+)?)" x1="([\d.-]+)" y1="([\d.-]+)" x2="([\d.-]+)" y2="([\d.-]+)" stroke="#000" stroke-width="([\d.]+)"/>')
BEAM_RE = re.compile(r'<rect class="beam" x="([\d.-]+)" y="([\d.-]+)" width="([\d.-]+)" height="([\d.-]+)"')


def glyphs(chunk):
    return [(float(x), float(y), float(sz), int(cp, 16)) for x, y, sz, cp in GLYPH_RE.findall(chunk)]


def lines(chunk, cls=None):
    return [(c, *map(float, rest)) for c, *rest in LINE_RE.findall(chunk) if cls is None or c.split()[0] == cls]


def boxes_overlap(a, b, gap):
    return not (a[2] + gap <= b[0] or b[2] + gap <= a[0] or a[3] + gap <= b[1] or b[3] + gap <= a[1])


def verify_data(days):
    """Checks on the in-memory data: structure, pools, ranges, bar sums, counts (second method), questions, answer letters."""
    errs = []
    if len(days) != NDAYS:
        errs.append(f"{len(days)} days")
    for di, day in enumerate(days):
        clef, pool, meters, allowed, featured, focus = DAYS[di]
        row = day.notes
        if row.clef != clef or len(row.pitches) != NNOTES or any(p not in pool for p in row.pitches):
            errs.append(f"day {day.n}: note row does not match its pool")
        steps = [staff_step(p, clef) for p in row.pitches]
        if any(abs(a - b) > 5 for a, b in zip(steps, steps[1:])):
            errs.append(f"day {day.n}: leap of more than a 6th between neighbouring notes")
        if any(a == b for a, b in zip(row.pitches, row.pitches[1:])):
            errs.append(f"day {day.n}: repeated neighbouring note")
        if max(ledger_count(s) for s in steps) > 1:
            errs.append(f"day {day.n}: more than one ledger line")
        led = sum(ledger_count(s) > 0 for s in steps)
        if di < LEDGER_FROM and (led or min(steps) < 0 or max(steps) > 8):
            errs.append(f"day {day.n}: week 1-2 note outside the staff")
        if di >= LEDGER_FROM and not 2 <= led <= 3:
            errs.append(f"day {day.n}: {led} ledger-line notes, expected 2 or 3")
        if len(set(row.pitches)) < min(5, len(pool)):
            errs.append(f"day {day.n}: too few different pitches")
        if len(day.rhythm) != RH_LINES:
            errs.append(f"day {day.n}: {len(day.rhythm)} rhythm lines")
        for ex in day.rhythm:
            L = meter_len(ex.meter)
            if ex.meter not in meters:
                errs.append(f"{ex.id}: meter {ex.meter} not in the day's spec")
            if ex.meter == "6/8" and di < 26:
                errs.append(f"{ex.id}: 6/8 before day 27")
            for mi, toks in enumerate(ex.measures):
                if sum(t.dur for t in toks) != L:
                    errs.append(f"{ex.id} m{mi + 1}: durations add to {sum(t.dur for t in toks)}, meter is {L}")
                e = 0
                for ti, t in enumerate(toks):
                    d8 = DUR8[t.kind] * (3 if t.dot else 2) // 2
                    if t.dot and DUR8[t.kind] % 2:
                        errs.append(f"{ex.id}: dotted eighth not allowed")
                    want = str(e + 1) if ex.meter == "6/8" else (str(e // 2 + 1) if e % 2 == 0 else "&")
                    if t.count != want:
                        errs.append(f"{ex.id} m{mi + 1} t{ti + 1}: count {t.count!r}, expected {want!r}")
                    e += d8
                if e != BAR8[ex.meter]:
                    errs.append(f"{ex.id} m{mi + 1}: {e}/8 in the bar, meter {ex.meter}")
                if all(t.rest for t in toks) and not (len(toks) == 1 and toks[0].kind == "whole"):
                    errs.append(f"{ex.id} m{mi + 1}: a measure of only rests")
                if any(t.dot for t in toks) and di < LEDGER_FROM:
                    errs.append(f"{ex.id}: dotted note before week 3")
                if any(t.kind == "eighth" for t in toks) and di < 10:
                    errs.append(f"{ex.id}: eighth note in week 1")
        kinds = {(t.kind, t.rest, t.dot) for ex in day.rhythm for ms in ex.measures for t in ms}
        for f_ in featured:
            cells = SIMPLE_CELLS if f_ in SIMPLE_CELLS else COMPOUND_CELLS
            need = {(k, bool(r), bool(d)) for k, r, d in cells[f_]}
            if any(f_ in cells_for(m) for m in meters) and not need <= kinds:
                errs.append(f"day {day.n}: featured rhythm {f_} missing")
        # question
        q = day.q
        kind, shown, wrong = QS[di]
        texts = [q.text(L) for L, _ in q.options]
        if len(set(texts)) != 4 or [L for L, _ in q.options] != list("ABCD"):
            errs.append(f"day {day.n}: options are not 4 different texts")
        if texts.count(q_text(kind, shown)) != 1 or q.text(q.answer) != q_text(kind, shown):
            errs.append(f"day {day.n}: answer letter does not point at the right text")
        if len({i for _, i in q.options}) != 4:
            errs.append(f"day {day.n}: repeated option id")
        if kind == "term" and any(i not in TERMS for _, i in q.options) or kind != "term" and any(i not in SYMBOLS for _, i in q.options):
            errs.append(f"day {day.n}: option id outside its dictionary")
    cnt = {L: ANS_LETTERS.count(L) for L in "ABCD"}
    if max(cnt.values()) - min(cnt.values()) > 1:
        errs.append(f"answer letters unbalanced: {cnt}")
    if len({(QS[i][0], QS[i][1]) for i in range(NDAYS)}) != NDAYS:
        errs.append("a question repeats")
    if len({d.notes.pitches[0] + "".join(d.notes.pitches) for d in days}) != NDAYS:
        errs.append("two days share the same note row")
    return errs


def svg_blocks(html, cls):
    return [m.group(0) for m in re.finditer(r'<svg class="%s" .*?</svg>' % cls, html, re.S)]


def read_note_row(blk):
    """Re-read a note-row svg from its drawing alone. Returns (errors, mode, clef, [(pitch, written_letter)])."""
    errs = []
    mode = re.search(r'data-mode="(\w+)"', blk).group(1)
    sl = sorted(float(y) for c, x1, y, x2, y2, w in lines(blk, "sl"))
    if len(sl) != 5:
        errs.append(f"{len(sl)} staff lines")
        return errs, mode, None, []
    gaps = [round(b - a, 3) for a, b in zip(sl, sl[1:])]
    if max(gaps) - min(gaps) > 0.01:
        errs.append(f"staff lines not evenly spaced {gaps}")
    s, yb = gaps[0], sl[-1]
    gl = glyphs(blk)
    clefs = [g_ for g_ in gl if g_[3] in GLYPH_CLEF]
    if len(clefs) != 1:
        errs.append("no single clef glyph")
        return errs, mode, None, []
    cx, cy, csz, ccp = clefs[0]
    clef = GLYPH_CLEF[ccp]
    # clef sits on its line: G clef origin on line 2 (y = yb - s), F clef origin on line 4 (y = yb - 3s)
    want_y = yb - s if clef == "treble" else yb - 3 * s
    if abs(cy - want_y) > 0.02 or abs(csz - 4 * s) > 0.02:
        errs.append(f"{clef} clef not on its line")
    notes = []
    for chunk in blk.split('<g class="nt"')[1:]:
        heads = [g_ for g_ in glyphs(chunk) if g_[3] == 0xE0A4]
        if len(heads) != 1:
            errs.append("a note without exactly one head")
            continue
        hx, hy, hsz, _ = heads[0]
        half = (yb - hy) / (s / 2)
        if abs(half - round(half)) > 0.02:
            errs.append(f"note head off the lines and spaces ({half:.2f})")
        step = round(half)
        d = diatonic(CLEF_BOTTOM[clef]) + step
        pitch = f"{LETTERS[d % 7]}{d // 7}"
        # ledger lines
        led = sorted(round((yb - float(y1)) / (s / 2)) for c, x1, y1, x2, y2, w in lines(chunk, "led"))
        want_led = sorted(range(-2, step - 1, -2)) if step <= -2 else (list(range(10, step + 1, 2)) if step >= 10 else [])
        if led != want_led:
            errs.append(f"{pitch}: ledger lines {led}, expected {want_led}")
        for c, x1, y1, x2, y2, w in lines(chunk, "led"):
            if not (float(x1) < hx - 0.2 * s and float(x2) > hx + 1.18 * s + 0.2 * s):
                errs.append(f"{pitch}: ledger line does not extend past the head")
        # stem: down on or above the middle line (step >= 4), up below; right edge going up, left edge going down
        st = lines(chunk, "stem")
        if len(st) != 1:
            errs.append(f"{pitch}: {len(st)} stems")
        else:
            _, sx1, sy1, sx2, sy2, sw_ = st[0]
            up = sy2 < sy1
            if up != (step < 4):
                errs.append(f"{pitch}: stem direction wrong (step {step})")
            if up and abs(sx1 + sw_ / 2 - (hx + 1.18 * s)) > 0.05:
                errs.append(f"{pitch}: up-stem not on the right edge of the head")
            if not up and abs(sx1 - sw_ / 2 - hx) > 0.05:
                errs.append(f"{pitch}: down-stem not on the left edge of the head")
            if abs(abs(sy2 - sy1) - 3.332 * s) > 0.3 * s:
                errs.append(f"{pitch}: stem length {abs(sy2 - sy1) / s:.2f} spaces")
        wr = re.search(r'class="wl"[^>]*>(\w)</text>', chunk)
        notes.append((pitch, wr.group(1) if wr else None, hx, hy))
    return errs, mode, clef, notes


def read_rhythm(blk):
    """Re-read a rhythm svg from its glyphs. Returns (errors, mode, meter, measures[[(kind,rest,dot,count_written_or_None,x)]], barxs)."""
    errs = []
    mode = re.search(r'data-mode="(\w+)"', blk).group(1)
    s = float(re.search(r'data-s="([\d.]+)"', blk).group(1))
    stf = lines(blk, "stf")
    y0 = float(stf[0][2])
    head = blk.split('<g class="meas">')[0]
    ts = [g_ for g_ in glyphs(head) if 0xE080 <= g_[3] <= 0xE089]
    if len(ts) != 2 or abs(ts[0][1] - (y0 - s)) > 0.02 or abs(ts[1][1] - (y0 + s)) > 0.02:
        errs.append("time signature digits missing or misplaced")
        return errs, mode, None, [], []
    meter = f"{ts[0][3] - 0xE080}/{ts[1][3] - 0xE080}"
    bars = sorted(float(x1) for c, x1, y1, x2, y2, w in lines(blk, "bl") if "fin" not in c)[1:-1]     # drop the opening barline and the thin line of the final double bar
    fin = [float(x1) for c, x1, y1, x2, y2, w in lines(blk, "bl") if "fin" in c]
    measures = []
    for chunk in blk.split('<g class="meas">')[1:]:
        chunk = chunk.split("</g></g>")[0] if False else chunk
        beams = [(float(a), float(b), float(c)) for a, b, c, d in BEAM_RE.findall(chunk)]
        toks = []
        for tk in chunk.split('<g class="tok"')[1:]:
            tk = tk.split('</g>')[0]
            cx = float(re.search(r'data-x="([\d.]+)"', tk).group(1))
            gl = glyphs(tk)
            dot = any(g_[3] == 0xE1E7 for g_ in gl)
            main = [g_ for g_ in gl if g_[3] != 0xE1E7]
            if len(main) != 1:
                errs.append("token with other than one main glyph")
                continue
            gx, gy, gsz, cp = main[0]
            if abs(gy - y0) > 0.02 or abs(gsz - 4 * s) > 0.02:
                errs.append("glyph not on the line / wrong size")
            if cp in REST_CP:
                kind, e8 = REST_CP[cp]
                rest = True
            elif cp in NOTE_CP:
                kind, e8 = NOTE_CP[cp]
                rest = False
            elif cp == 0xE0A4:           # a beamed eighth: black head, stem, and a beam over its stem
                kind, e8, rest = "eighth", 1, False
                stem = lines(tk, "stem")
                if len(stem) != 1 or not any(bx - 0.3 <= float(stem[0][1]) <= bx + bw + 0.3 for bx, by, bw in beams):
                    errs.append("beamed eighth without a stem under a beam")
            else:
                errs.append(f"unknown glyph {cp:X}")
                continue
            if cp == 0xE1D3 or cp == 0xE1D5 or cp == 0xE1D7:
                pass
            if rest and cp == 0xE4E3 and False:
                pass
            hw = _head_w(cp, gsz)
            if abs((gx + hw / 2) - cx) > 0.6 and cp not in REST_CP:
                errs.append(f"note glyph not centred on its x ({gx + hw / 2:.1f} vs {cx:.1f})")
            if dot:
                e8x2 = e8 * 3
                assert e8x2 % 2 == 0
                e8 = e8x2 // 2
            wc = re.search(r'class="ct"[^>]*>([^<]+)</text>', tk)
            hasbox = 'class="box"' in tk
            if mode == "key" and not wc:
                errs.append("key token without a written count")
            if mode == "ws" and not hasbox:
                errs.append("worksheet token without a count box")
            toks.append((kind, rest, dot, html_unescape(wc.group(1)) if wc else None, cx, e8))
        measures.append(toks)
    return errs, mode, meter, measures, (bars, fin)


def _head_w(cp, size):
    b = gbox(cp, 0, 0, size)
    return HEAD_X * size / 4 if cp in (0xE1D5, 0xE1D3, 0xE1D7, 0xE0A4) else (b[2] - b[0])


def verify_geometry_svg(blk, kind):
    """Glyph boxes of different tokens must keep a gap; nothing may touch a barline; each barline gap checked."""
    errs = []
    st = STY["ws"] if 'data-mode="ws"' in blk else STY["key"]
    gap = 1.6 if st is STY["ws"] else 1.0
    items = []   # (group, box)
    if kind == "ex":
        for gi, chunk in enumerate(blk.split('<g class="tok"')[1:]):
            chunk = chunk.split("</g>")[0]
            for x, y, sz, cp in glyphs(chunk):
                items.append((f"t{gi}", gbox(cp, x, y, sz)))
            for c, x1, y1, x2, y2, w in lines(chunk, "stem"):
                items.append((f"t{gi}", (float(x1) - float(w) / 2, min(float(y1), float(y2)), float(x1) + float(w) / 2, max(float(y1), float(y2)))))
        head = blk.split('<g class="meas">')[0]
        for x, y, sz, cp in glyphs(head):
            items.append(("ts", gbox(cp, x, y, sz)))
        bar_x = [(float(x1), float(w)) for c, x1, y1, x2, y2, w in lines(blk, "bl")]
        beams = [(float(a), float(b), float(c), float(d)) for a, b, c, d in BEAM_RE.findall(blk)]
    else:
        for gi, chunk in enumerate(blk.split('<g class="nt"')[1:]):
            chunk = chunk.split("</g>")[0]
            for x, y, sz, cp in glyphs(chunk):
                items.append((f"n{gi}", gbox(cp, x, y, sz)))
            for c, x1, y1, x2, y2, w in lines(chunk, "stem") + lines(chunk, "led"):
                items.append((f"n{gi}", (min(float(x1), float(x2)) - float(w) / 2, min(float(y1), float(y2)) - float(w) / 2,
                                         max(float(x1), float(x2)) + float(w) / 2, max(float(y1), float(y2)) + float(w) / 2)))
        for x, y, sz, cp in glyphs(blk.split('<g class="nt"')[0]):
            items.append(("clef", gbox(cp, x, y, sz)))
        bar_x = []
        beams = []
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i][0] != items[j][0] and boxes_overlap(items[i][1], items[j][1], gap):
                errs.append(f"{items[i][0]} and {items[j][0]} closer than {gap}pt")
    for (bx, bw) in bar_x:
        for grp, b in items:
            if b[0] - bw / 2 - gap < bx < b[2] + bw / 2 + gap and not grp == "ts" and (b[3] > 0):
                # barline spans the staff; any glyph in its x range that is vertically near the staff would touch it
                errs.append(f"{grp} touches a barline at x={bx:.1f}")
    for (b0, by, bw, bh) in beams:
        for (bx, w) in bar_x:
            if b0 - w / 2 - gap < bx < b0 + bw + w / 2 + gap:
                errs.append("beam touches a barline")
    return errs


def verify_html(days):
    errs = []
    p = os.path.join(BUILD, "resource.html")
    if not os.path.exists(p):
        return ["build/resource.html missing: run gen.py first"], {}
    html = open(p).read()
    html = html[html.index('data-day="1"'):]
    st = {"letters": 0, "tokens": 0, "notes": 0, "rests": 0, "q": 0, "bars": 0, "geom": 0}
    # --- A: note names recomputed from the drawn note heads
    rows = [read_note_row(b) for b in svg_blocks(html, "nr")]
    ws = [r for r in rows if r[1] == "ws"]
    ky = [r for r in rows if r[1] == "key"]
    if len(ws) != NDAYS or len(ky) != NDAYS:
        errs.append(f"html has {len(ws)} worksheet and {len(ky)} key note rows, expected {NDAYS}")
    for i, d in enumerate(days):
        if i >= len(ws) or i >= len(ky):
            break
        for kind, r in (("worksheet", ws[i]), ("key", ky[i])):
            for e in r[0]:
                errs.append(f"day {d.n} {kind} note row: {e}")
            if r[2] != d.notes.clef:
                errs.append(f"day {d.n} {kind}: clef {r[2]} but data says {d.notes.clef}")
            if [n[0] for n in r[3]] != d.notes.pitches:
                errs.append(f"day {d.n} {kind}: pitches read from the drawing {[n[0] for n in r[3]]} differ from the data {d.notes.pitches}")
            for pitch, written, hx, hy in r[3]:
                st["letters"] += 1
                if kind == "key" and written != pitch[0]:
                    errs.append(f"day {d.n}: key writes {written} under a note that is {pitch}")
            xs = [n[2] for n in r[3]]
            if any(b - a < (60.0 if kind == "worksheet" else 30.0) for a, b in zip(xs, xs[1:])):
                errs.append(f"day {d.n} {kind}: note heads too close together")
    for b in svg_blocks(html, "nr"):
        errs += [f"note row: {e}" for e in verify_geometry_svg(b, "nr")]
        st["geom"] += 1
    # --- B: rhythm lines re-read from the glyphs
    exs = [(b, read_rhythm(b)) for b in svg_blocks(html, "ex")]
    wsx = [x for x in exs if x[1][1] == "ws"]
    kyx = [x for x in exs if x[1][1] == "key"]
    if len(wsx) != NDAYS * RH_LINES or len(kyx) != NDAYS * RH_LINES:
        errs.append(f"html has {len(wsx)} worksheet and {len(kyx)} key rhythm lines, expected {NDAYS * RH_LINES} each")
    flat = [(d, e) for d in days for e in d.rhythm]
    for k, (d, e) in enumerate(flat):
        if k >= len(wsx) or k >= len(kyx):
            break
        for kind, (blk, r) in (("worksheet", wsx[k]), ("key", kyx[k])):
            for er in r[0]:
                errs.append(f"{e.id} {kind}: {er}")
            _, mode, meter, measures, (bars, fin) = r
            if meter != e.meter:
                errs.append(f"{e.id} {kind}: time signature read as {meter}, data says {e.meter}")
                continue
            if len(measures) != len(e.measures) or len(bars) != len(e.measures) - 1 or len(fin) != 1:
                errs.append(f"{e.id} {kind}: wrong number of bars/barlines")
                continue
            edges = [None] + bars
            for mi, toks in enumerate(measures):
                tot, run = 0, 0
                for ti, (knd, rest, dot, wc, cx, e8) in enumerate(toks):
                    st["tokens"] += 1
                    st["rests"] += rest
                    st["notes"] += 1 - rest
                    want = str(run + 1) if meter == "6/8" else (str(run // 2 + 1) if run % 2 == 0 else "&")
                    if wc is not None and wc != want:
                        errs.append(f"{e.id} {kind} m{mi + 1}: written count {wc!r}, drawn glyph starts at eighth {run}: expected {want!r}")
                    dt = e.measures[mi][ti]
                    if (knd, rest, dot) != (dt.kind, dt.rest, dt.dot):
                        errs.append(f"{e.id} {kind} m{mi + 1} t{ti + 1}: drawn {knd}/{rest}/{dot}, data {dt.kind}/{dt.rest}/{dt.dot}")
                    run += e8
                    if mi > 0 and cx < bars[mi - 1]:
                        errs.append(f"{e.id}: token left of its barline")
                    if mi < len(bars) and cx > bars[mi]:
                        errs.append(f"{e.id}: token right of its barline")
                if run != BAR8[meter]:
                    errs.append(f"{e.id} {kind} m{mi + 1}: drawn glyphs add to {run} eighths in {meter}")
                st["bars"] += 1
            xs = [t[4] for m in measures for t in m]
            mind = (STY["ws"]["boxw"] + 2) if kind == "worksheet" else 9.0
            if any(b - a < mind for a, b in zip(xs, xs[1:])):
                errs.append(f"{e.id} {kind}: tokens/count labels too close ({min(b - a for a, b in zip(xs, xs[1:])):.1f}pt)")
        if [[(t[0], t[1], t[2]) for t in m] for m in wsx[k][1][3]] != [[(t[0], t[1], t[2]) for t in m] for m in kyx[k][1][3]]:
            errs.append(f"{e.id}: worksheet and key rhythm differ")
    for blk, _ in exs:
        errs += [f"rhythm: {e}" for e in verify_geometry_svg(blk, "ex")]
        st["geom"] += 1
    # --- C: the question: worksheet options vs key vs dictionary
    wsq = re.findall(r'<div class="qwrap" data-kind="(\w+)"><div class="qcard">(.*?)</div><div class="qopts"><div class="qgrid">(.*?)</div><div class="qans">', html, re.S)
    kq = re.findall(r'<div class="kq" data-kind="(\w+)" data-letter="(\w)">(.*?)<b class="kl">(\w)</b><span>([^<]*)</span></div>', html, re.S)
    if len(wsq) != NDAYS or len(kq) != NDAYS:
        errs.append(f"html has {len(wsq)} worksheet and {len(kq)} key questions, expected {NDAYS}")
    from html import unescape
    for i, d in enumerate(days):
        if i >= len(wsq) or i >= len(kq):
            break
        kind, card, opts = wsq[i]
        shown = (re.search(r'data-sym="(\w+)"', card) or re.search(r'data-term="(\w+)"', card)).group(1)
        options = re.findall(r'<div class="qo" data-letter="(\w)" data-id="(\w+)"><b>\w</b><span>([^<]*)</span></div>', opts)
        want = q_text(kind, shown)
        if kind != d.q.kind or shown != d.q.shown:
            errs.append(f"day {d.n}: drawn question differs from the data")
        if [o[0] for o in options] != list("ABCD") or len({unescape(o[2]) for o in options}) != 4:
            errs.append(f"day {d.n}: options are not four different A-D choices")
        right = [o[0] for o in options if unescape(o[2]) == want]
        if len(right) != 1:
            errs.append(f"day {d.n}: {len(right)} options equal the dictionary answer {want!r}")
        kk, kl, kshown, kl2, ktext = kq[i]
        kshown_id = (re.search(r'data-sym="(\w+)"', kshown) or re.search(r'data-term="(\w+)"', kshown)).group(1)
        if kk != kind or kshown_id != shown or kl != kl2 or right != [kl] or unescape(ktext) != want:
            errs.append(f"day {d.n}: key says {kl2} / {ktext!r}, dictionary answer is {right} / {want!r}")
        if kind == "term" and shown not in TERMS or kind != "term" and shown not in SYMBOLS:
            errs.append(f"day {d.n}: shown id unknown")
        st["q"] += 1
    return errs, st


OVERFLOW_JS = """
const { chromium } = require('playwright'); const url = require('url');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const res = await p.evaluate(() => [...document.querySelectorAll('section.page')].map((s, i) => {
    const r = s.getBoundingClientRect(); let worst = 0, wide = 0;
    for (const c of s.querySelectorAll('*')) {
      if (c.closest('.wm')) continue;
      const q = c.getBoundingClientRect(); if (q.width === 0 && q.height === 0) continue;
      worst = Math.max(worst, q.bottom - r.bottom); wide = Math.max(wide, q.right - r.right, r.left - q.left);
    }
    return [i + 1, worst, wide];
  }));
  console.log(JSON.stringify(res)); await b.close();
})();
"""

SQ_JS = """
const { chromium } = require('playwright'); const url = require('url');
(async () => {
  const b = await chromium.launch(); const out = {};
  for (const f of process.argv.slice(2)) {
    const p = await b.newPage({ viewport: { width: 1000, height: 1000 } });
    await p.goto(url.pathToFileURL(f).href, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    out[f] = await p.evaluate(() => {
      const errs = []; const M = 26;
      const rc = e => e.getBoundingClientRect();
      const named = ['.shot', '.rib', '.rib2', '.callout', '.step', '.card', '.pill', '.wk', '.hd', '.sub', '.store', '.lbl'];
      for (const sel of named) for (const e of document.querySelectorAll(sel)) {
        let r = rc(e); if (r.width === 0) continue;
        if (['.hd', '.sub', '.store', '.lbl'].includes(sel)) { const rg = document.createRange(); rg.selectNodeContents(e); r = rg.getBoundingClientRect(); }
        if (r.left < M - 0.5 || r.right > 1000 - M + 0.5 || r.top < 18) errs.push(sel + ' too near an image edge: ' + [r.left, r.top, r.right, r.bottom].map(Math.round));
        if (e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).overflow !== 'visible') errs.push(sel + ' text wider than its box');
      }
      const band = document.querySelector('.band'); const bt = band ? rc(band).top : 1000;
      for (const sel of named) for (const e of document.querySelectorAll(sel)) { const r = rc(e); if (r.width && r.bottom > bt - 22) errs.push(sel + ' within 22px of the band: ' + Math.round(r.bottom) + ' vs ' + Math.round(bt)); }
      for (const box of document.querySelectorAll('.card, .callout, .wk, .pill, .art, .shot')) {
        const br = rc(box);
        for (const c of box.querySelectorAll('*')) { if (c.closest('.swm') || c.classList.contains('swm') || (c.closest('svg') && c.tagName.toLowerCase() !== 'svg')) continue; const r = rc(c); if (!r.width) continue;
          if (r.left < br.left - 2 || r.right > br.right + 2 || r.top < br.top - 2 || r.bottom > br.bottom + 2) { errs.push('content pokes out of its box: ' + c.tagName + ' ' + (c.className.baseVal !== undefined ? c.className.baseVal : c.className)); break; } }
      }
      const ribs = [...document.querySelectorAll('.rib')].map(rc); const ttl = document.querySelector('.ttl');
      if (ribs.length && ttl) { const gap = rc(ttl.querySelector('.hd')).top - Math.max(...ribs.map(r => r.bottom)); if (gap < 40) errs.push('banner only ' + Math.round(gap) + 'px above the title text'); }
      const cards = [...document.querySelectorAll('.cvr .card, .cvr .pill')].map(rc);
      for (let i = 0; i < cards.length; i++) for (let j = i + 1; j < cards.length; j++) { const a = cards[i], c = cards[j]; if (!(a.right <= c.left || c.right <= a.left || a.bottom <= c.top || c.bottom <= a.top)) errs.push('two cover cards overlap'); }
      return errs;
    });
  }
  console.log(JSON.stringify(out)); await b.close();
})();
"""


def run_node(js_name, js, args):
    path = os.path.join(BUILD, js_name)
    open(path, "w").write(js)
    out = subprocess.run(["node", path, *args], capture_output=True, text=True, env=node_env())
    if out.returncode:
        raise RuntimeError(f"{js_name} failed: {out.stderr[-300:]}")
    return json.loads(out.stdout.strip().splitlines()[-1])


def overflow_check():
    res = run_node("overflow.js", OVERFLOW_JS, [os.path.join(BUILD, "resource.html")])
    errs = []
    for n, worst, wide in res:
        if n > 1 and (worst > 0.5 or wide > 0.5):
            errs.append(f"PDF page {n}: content runs {worst:.1f}px past the bottom / {wide:.1f}px past a side")
    return errs, len(res)


def square_check():
    files = [os.path.join(BUILD, f) for f in ("cover.html", "p1.html", "p2.html", "p3.html")]
    res = run_node("sq.js", SQ_JS, files)
    return [f"{os.path.basename(f)}: {e}" for f, es in res.items() for e in es]


def load_json(name):
    return json.load(open(os.path.join(TPT, name)))


BLANK_OK = {P_THANKS, P_TERMS, P_KEY0 + N_KEYPAGES - 1}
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
            while rowdark[rule - 1] > 0.5 * W:
                rule -= 1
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
        if best > 0.16 * H and (i + 1) not in BLANK_OK:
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


def verify_files():
    errs = []
    from pypdf import PdfReader
    from PIL import Image
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON, QA_MD, os.path.join(TPT, "STYLE.md"), RENDER_JS]:
        if not os.path.exists(p):
            errs.append(f"missing {os.path.relpath(p, TPT)}")
    if errs:
        return errs
    for path, want_pages in ((PDF, TOTAL_PAGES), (PREVIEW_PDF, 4)):
        rd = PdfReader(path)
        if len(rd.pages) != want_pages:
            errs.append(f"{os.path.basename(path)}: {len(rd.pages)} pages, expected {want_pages}")
        for i, pg in enumerate(rd.pages):
            w, h = float(pg.mediabox.width), float(pg.mediabox.height)
            if abs(w - 612) > 1 or abs(h - 792) > 1:
                errs.append(f"{os.path.basename(path)} p{i + 1}: {w:.0f}x{h:.0f}pt, not US Letter")
        fonts = pdf_fonts(path)
        for name, emb in fonts:
            if emb != "yes":
                errs.append(f"{os.path.basename(path)}: font {name} not embedded")
        names = " ".join(n for n, _ in fonts)
        for fam in ("Bravura", "Oswald", "SourceSans3"):
            if fam.lower() not in names.lower().replace(" ", ""):
                errs.append(f"{os.path.basename(path)}: {fam} not found in PDF fonts")
    rd = PdfReader(PDF)
    for i, pg in enumerate(rd.pages):
        t = pg.extract_text() or ""
        if len(t.strip()) < 40:
            errs.append(f"PDF page {i + 1} looks blank")
        n = i + 1
        if P_WS0 <= n < P_KEY0 and f"DAY {n - P_WS0 + 1}" not in t.upper().replace("\n", " "):
            errs.append(f"PDF page {n}: day heading missing")
        if P_KEY0 <= n < P_THANKS and "ANSWER KEY" not in t.upper():
            errs.append(f"PDF page {n}: answer key heading missing")
        if "PREVIEW" in t:
            errs.append(f"PDF page {n}: carries a PREVIEW watermark")
    prev_html = open(os.path.join(BUILD, "preview.html")).read()
    full_html = open(os.path.join(BUILD, "resource.html")).read()
    if prev_html.count('class="wm"') != 4:
        errs.append(f"preview.html has {prev_html.count('class=\"wm\"')} watermark elements, expected 4")
    if full_html.count('class="wm"') != 0:
        errs.append("resource.html carries a watermark")
    for i, pg in enumerate(PdfReader(PREVIEW_PDF).pages):
        t = pg.extract_text() or ""
        if t.count("PREVIEW") != 1:
            errs.append(f"preview PDF page {i + 1}: PREVIEW appears {t.count('PREVIEW')} times, expected once")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        if Image.open(p).size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000")
    for h in ("p1.html", "p3.html"):
        if "swm" not in open(os.path.join(BUILD, h)).read():
            errs.append(f"{h}: page shots carry no watermark")
    # listing
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m or m.group(1).strip() != LISTING_TITLE or len(LISTING_TITLE) > 80:
        errs.append("UPLOAD.md: title block missing, differs from LISTING_TITLE or longer than 80")
    d = re.search(r"^## 2\. Description\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not d:
        errs.append("UPLOAD.md: description block not found")
    else:
        desc = d.group(1)
        if f"({TOTAL_PAGES} pages" not in desc:
            errs.append("UPLOAD.md: description page count does not match the PDF")
        tot = sum(int(x) for x in re.findall(r"\((\d+) pages?\)", desc))
        if tot != TOTAL_PAGES:
            errs.append(f"UPLOAD.md: included page counts add to {tot}, PDF has {TOTAL_PAGES}")
        if "Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this." not in desc or \
                "Follow the Hudson Beat store for new music resources every week." not in desc:
            errs.append("UPLOAD.md: standard closing lines missing")
        if "bundle" in desc.lower():
            errs.append("UPLOAD.md: bundle claim present but no bundle exists")
        if not desc.lower().startswith("need a bell-ringer"):
            errs.append("UPLOAD.md: description should open with the teacher's problem")
        for need in ("30 daily warm-up pages", "answer keys", "ledger lines", "6/8", "projector", "notebook"):
            if need not in desc:
                errs.append(f"UPLOAD.md: description misses '{need}'")
    for need in (f"${PRICE}", f"{TOTAL_PAGES} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    tj = json.load(open(TPT_JSON))
    tags, subs = set(load_json("TAG-OPTIONS.json")["options"]), set(load_json("SUBJECT-OPTIONS.json"))
    if not 1 <= len(tj["tags"]) <= 6 or any(t not in tags for t in tj["tags"]):
        errs.append(f"tpt.json tags invalid: {tj['tags']}")
    if not 1 <= len(tj["subjects"]) <= 3 or any(s not in subs for s in tj["subjects"]):
        errs.append(f"tpt.json subjects invalid: {tj['subjects']}")
    if not 1 <= len(tj["grades"]) <= 4:
        errs.append("tpt.json grades must be 1-4")
    if tj.get("pages") != TOTAL_PAGES or tj["price"] != PRICE or tj["license_price"] != PRICE:
        errs.append("tpt.json pages or price mismatch")
    for slot, fn in tj["files"].items():
        if not os.path.exists(os.path.join(HERE, fn)):
            errs.append(f"tpt.json file {slot}: {fn} missing")
    # QA.md is a facts note only
    qa = open(QA_MD).read()
    if re.search(r"verdict|APPROVED|REJECTED", qa, re.I):
        errs.append("QA.md must not carry a verdict")
    if "Source:" not in qa:
        errs.append("QA.md: sources missing")
    for f in ("release", "uploaded"):
        if os.path.exists(os.path.join(HERE, f)):
            errs.append(f"{f} exists: not written by the builder")
    # wording
    alltext = " ".join((pg.extract_text() or "") for pg in PdfReader(PDF).pages) + " " + up + " " + qa
    for pat in (r"\bAI\b", r"artificial", r"digital and", r"help of", r"hand-?checked", r"handmade", r"classroom-?tested"):
        mm = re.search(pat, alltext, 0 if pat == r"\bAI\b" else re.I)
        if mm:
            errs.append(f"forbidden wording {mm.group(0)!r} found")
    low = alltext.lower()
    for word in ("christmas", "hanukkah", "santa", "winter", "snow", "december"):
        if word in low:
            errs.append(f"text mentions '{word}' (must be evergreen)")
    return errs


def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(line.split()[0], line.split()[-5]) for line in out]


def check():
    days = make_days()
    errs = verify_data(days)
    e2, st = verify_html(days)
    errs += e2
    errs += verify_files()
    oe, npg = overflow_check()
    errs += oe
    errs += square_check()
    errs += footer_errors(PDF)
    errs += raster_errors(PDF, "PDF")
    errs += raster_errors(PREVIEW_PDF, "preview PDF")
    for p, lab in [(COVER_PNG, "cover.png")] + [(q, os.path.basename(q)) for q in PREVIEW_PNGS]:
        errs += edge_errors(p, lab)
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        sys.exit(1)
    print(f"CHECK OK: {NDAYS} days; {st['letters'] // 2} note letters per side re-read from the drawn staves (five staff lines, clef glyph on its line, head position, ledger lines, stem side and direction) "
          f"and matched on worksheet and key; {NDAYS * RH_LINES} rhythm lines re-read from the glyphs ({st['tokens'] // 2} tokens: {st['notes'] // 2} notes, {st['rests'] // 2} rests; time signature digits, dots, beams, barlines), "
          f"every bar adds up and every written count recomputed; {st['q']} part-C questions matched against the dictionary (4 different options, one right, key letter and text); "
          f"{st['geom']} drawings checked for glyph gaps and barline clearance; no page overflows ({npg} pages), footer and margins; PDF {TOTAL_PAGES} Letter pages, preview 4 with one watermark each, fonts embedded; "
          f"images 2000x2000 with clear edges, banners clear of the title, shots inside their frames; UPLOAD.md page counts add up; QA.md facts only; no AI wording; tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
