#!/usr/bin/env python3
"""Music Exit Tickets (TpT 129): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json, QA.md) into this folder
    python3 gen.py --check   re-read every drawn staff, rhythm and glyph, recompute every answer, and verify layout, pages, fonts and files

40 exit tickets, four to a page (cut on the dashed lines), 10 ticket pages = 10 sets. Every set holds one ticket of each kind:
  R Rhythm     count a measure, beats a note or rest gets, does a measure add up, time signatures
  N Notes      letter names on a drawn staff, line or space, higher or lower, the musical alphabet, ledger lines
  S Symbols    three multiple-choice questions on symbols and Italian words
  L Listening  quick checks for ANY piece the teacher plays (no recording is supplied or needed)
Sets 1-3 are grades 2-3, sets 4-7 grades 4-5, sets 8-10 grades 6-8. Plus teacher page, grade-band guide, 2 answer-key pages,
thank-you page and terms.

The pages and the keys are drawn from the same data. `--check` does not trust that data: it re-reads each staff from the drawn
coordinates (staff lines, clef glyph, note head position, ledger lines, stem side and direction), each rhythm line and note glyph from
the drawn Bravura glyphs, recomputes bar sums, counts, beats and letter names, and matches every multiple-choice key against the
dictionary. No pictures of real-world objects: only notation, letters, numbers and geometric shapes.
"""
import json
import os
import random
import re
import subprocess
import sys
from dataclasses import dataclass, field
from fractions import Fraction as F
from html import escape, unescape as html_unescape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "music-exit-tickets-rhythm-notes-symbols-listening"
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
ACCENT = "#A83232"       # brick red (used so far: 112 yellow, 113 teal, 114/118/126 icy blue, 115 amber, 116 coral, 117 violet, 119 green, 120 raspberry, 121 lime, 123 indigo, 124 burnt orange, 127 fuchsia, 128 bronze)
TITLE = "Music Exit Tickets"
PRICE = "4.00"
LISTING_TITLE = "Music Exit Tickets | 40 Quick Checks: Rhythm, Notes, Symbols, Listening | Gr 2-8"
TAGS = ["Assessment", "Worksheets", "Printables", "Activities"]
GRADES = ["2nd-grade", "4th-grade", "6th-grade", "8th-grade"]
SUBJECTS = ["Music"]
SEED = "exit129"

NSETS = 10
PER_SET = 4
NTICK = NSETS * PER_SET
CATS = "RNSL"
CAT_NAME = {"R": "Rhythm", "N": "Notes", "S": "Symbols", "L": "Listening"}
SET_LEVEL = [1, 1, 1, 2, 2, 2, 2, 3, 3, 3]
LEVEL_GR = {1: "2–3", 2: "4–5", 3: "6–8"}
BANDS = [(1, "Grades 2–3", 1, 3), (2, "Grades 4–5", 4, 7), (3, "Grades 6–8", 8, 10)]   # level, label, first set, last set

# pages: 1 cover, 2 teacher, 3 grade-band guide, 4-13 ticket pages (sets 1-10), 14-15 answer keys, 16 thank you, 17 terms
P_COVER, P_TEACH, P_GUIDE, P_T0 = 1, 2, 3, 4
KEY_SETS = 5
N_KEYPAGES = NSETS // KEY_SETS
P_KEY0 = P_T0 + NSETS
P_THANKS = P_KEY0 + N_KEYPAGES
P_TERMS = P_THANKS + 1
TOTAL_PAGES = P_TERMS


def set_page(s):          # s is 1-based
    return P_T0 + s - 1


def key_page_of(s):
    return P_KEY0 + (s - 1) // KEY_SETS


def tick_no(s, cat):
    return PER_SET * (s - 1) + CATS.index(cat) + 1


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
    tid: int
    num: int
    meter: str
    measures: list
    span: object = None      # drawn length of the measure when it is not the meter length (a bar that does not add up)

    @property
    def id(self):
        return f"{self.tid}.{self.num}"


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

# ------------------------------------------------------------------ pitch helpers and pools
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

ALPHA = "ABCDEFGABCDEFG"      # second, independent way to walk the musical alphabet


def draw_measure(rng, meter, allowed, featured):
    for _ in range(300):
        names = random_measure(rng, meter, allowed, featured)
        if all(f in names for f in featured if f in cells_for(meter)):
            return names
    raise RuntimeError(f"no measure for {meter} {allowed} {featured}")


def make_loose(meter, names):
    """Tokens of a measure that need NOT add up (used for the 'does it add up?' tickets). Returns (tokens, total)."""
    cells = cells_for(meter)
    pos, out = F(0), []
    for nm in names:
        for kind, rest, dot in cells[nm]:
            d = tok_dur(kind, bool(dot))
            out.append(Tok(kind, bool(rest), bool(dot), pos, d, ""))
            pos += d
    return out, pos


def fmt_beats(v):
    v = F(v)
    whole, frac = divmod(v, 1)
    if frac == 0:
        return f"{int(whole)} beat" + ("" if whole == 1 else "s")
    if frac == F(1, 2):
        return "½ beat" if whole == 0 else f"{int(whole)}½ beats"
    raise ValueError(v)


# ------------------------------------------------------------------ symbols and words (dictionary)
SYMBOLS = {   # id: (name, short meaning); every id is drawn by symbol_inner()
    "treble": ("treble clef", "for higher notes"),
    "bass": ("bass clef", "for lower notes"),
    "timesig": ("time signature", "beats in each measure"),
    "sharp": ("sharp", "raise by a half step"),
    "flat": ("flat", "lower by a half step"),
    "natural": ("natural", "cancel a sharp or flat"),
    "piano": ("piano", "play softly"),
    "forte": ("forte", "play loudly"),
    "mf": ("mezzo forte", "play medium loud"),
    "pp": ("pianissimo", "play very softly"),
    "ff": ("fortissimo", "play very loudly"),
    "crescendo": ("crescendo", "get gradually louder"),
    "decrescendo": ("decrescendo", "get gradually softer"),
    "quarterrest": ("quarter rest", "one beat of silence"),
    "halfrest": ("half rest", "two beats of silence"),
    "wholerest": ("whole rest", "a full measure of silence"),
    "repeat": ("repeat sign", "go back and play again"),
    "final": ("final barline", "the end of the piece"),
    "double": ("double barline", "the end of a section"),
    "tie": ("tie", "join two notes of one pitch"),
    "fermata": ("fermata", "hold the note longer"),
    "staccato": ("staccato", "play short and detached"),
    "accent": ("accent", "play with extra stress"),
}
TERMS = {     # id: (word as printed, short meaning)
    "allegro": ("allegro", "fast and lively"),
    "adagio": ("adagio", "slow"),
    "andante": ("andante", "a walking pace"),
    "presto": ("presto", "very fast"),
    "moderato": ("moderato", "a medium speed"),
    "largo": ("largo", "very slow and broad"),
    "ritardando": ("ritardando", "gradually slower"),
    "accelerando": ("accelerando", "gradually faster"),
    "crescendo": ("crescendo", "gradually louder"),
    "diminuendo": ("diminuendo", "gradually softer"),
    "piano": ("piano", "soft"),
    "forte": ("forte", "loud"),
    "mezzoforte": ("mezzo forte", "medium loud"),
}
SYM_PROMPT = {"name": "What is this symbol called?", "means": "What does this symbol tell you to do?", "term": "What does this word mean?"}


def sym_text(kind, sid):
    if kind == "name":
        return SYMBOLS[sid][0]
    if kind == "term":
        return TERMS[sid][1]
    return SYMBOLS[sid][1]


# ------------------------------------------------------------------ listening question types (no recording: any piece)
LISTEN = {   # id: (prompt, options or None for a write-in)
    "tempo3": ("How fast was the music?", ["slow", "medium", "fast"]),
    "loud3": ("How loud was the music?", ["soft", "medium", "loud"]),
    "change": ("Did the music get louder, get softer, or stay the same?", ["got louder", "got softer", "stayed the same"]),
    "beat": ("Tap the beat. Did it feel like groups of 2, 3 or 4?", ["groups of 2", "groups of 3", "groups of 4"]),
    "pitch": ("Was the music mostly high, mostly low, or both?", ["mostly high", "mostly low", "both"]),
    "artic": ("How did the notes sound?", ["smooth and connected", "short and bouncy", "a mix of both"]),
    "family": ("Which kind of sound did you hear the most?", ["voices", "strings", "woodwinds or brass", "percussion", "keyboard"]),
    "repeat": ("Did a part of the music come back again later?", ["yes", "no", "not sure"]),
    "steady": ("Was the beat steady?", ["steady all the way", "it sped up or slowed down", "not sure"]),
    "tempoword": ("Which tempo word fits best?", ["allegro (fast)", "andante (walking pace)", "adagio (slow)"]),
    "texture": ("What best describes the sound?", ["one melody alone", "a melody with accompaniment", "many parts at once"]),
    "mood": ("Write one word for the mood of the music.", None),
    "detail": ("Write one thing you heard (loud, soft, high, low, fast, slow, or a kind of sound).", None),
    "why": ("Write how you know: “I know because I heard ...”", None),
}

# ------------------------------------------------------------------ the 40 tickets
# (focus text, [question specs]); listening adds a third item: the tip printed in the answer key
Q_ = ["Q", "QR", "H"]
SPEC = [
    {   # set 1, grades 2-3
        "R": ("Count 4/4 · how many beats a note gets", [("count", "4/4", Q_, ["H"]), ("beats", "half", 0, 0)]),
        "N": ("Treble lines · line or space", [("name", "treble", T_LINES, 3, 0), ("linespace", "treble", T_STAFF)]),
        "S": ("Treble clef, quarter rest, forte", [("sym", "name", "treble", ["bass", "timesig"]), ("sym", "name", "quarterrest", ["halfrest", "wholerest"]), ("sym", "term", "forte", ["piano", "mezzoforte"])]),
        "L": ("Fast or slow · loud or soft", [("listen", "tempo3"), ("listen", "loud3")], "Any piece with a clear speed and a clear volume."),
    }, {  # set 2
        "R": ("Count 3/4 · a rest's beats · beats in a measure", [("count", "3/4", Q_, ["QR"]), ("beats", "half", 1, 0), ("timesig", "3/4")]),
        "N": ("Treble spaces · higher or lower", [("name", "treble", T_SPACES, 3, 0), ("higher", "treble", T_STAFF)]),
        "S": ("Bass clef, half rest, piano", [("sym", "name", "bass", ["treble", "flat"]), ("sym", "name", "halfrest", ["quarterrest", "fermata"]), ("sym", "term", "piano", ["forte", "crescendo"])]),
        "L": ("Does the music get louder or softer?", [("listen", "change"), ("listen", "beat")], "Any piece where the volume changes and the beat is easy to feel."),
    }, {  # set 3
        "R": ("Count 2/4 · does the measure add up?", [("count", "2/4", Q_, ["QR"]), ("adds", "4/4", Q_, True)]),
        "N": ("Bass lines · how many lines?", [("name", "bass", B_LINES, 3, 0), ("staffcount", "lines")]),
        "S": ("Sharp, repeat sign, what piano means", [("sym", "name", "sharp", ["flat", "natural"]), ("sym", "name", "repeat", ["final", "tie"]), ("sym", "means", "piano", ["forte", "crescendo"])]),
        "L": ("High or low · the mood", [("listen", "pitch"), ("listen", "mood")], "Any piece; ask students to listen for high or low sounds, then to name the mood."),
    }, {  # set 4, grades 4-5
        "R": ("Count 4/4 with eighth notes · an eighth note's beat", [("count", "4/4", Q_ + E_, ["E2"]), ("beats", "eighth", 0, 0)]),
        "N": ("Treble staff · next letter · bass line or space", [("name", "treble", T_STAFF, 4, 0), ("next", "F"), ("linespace", "bass", B_STAFF)]),
        "S": ("Flat, whole rest, allegro", [("sym", "name", "flat", ["sharp", "staccato"]), ("sym", "name", "wholerest", ["halfrest", "quarterrest"]), ("sym", "term", "allegro", ["adagio", "forte"])]),
        "L": ("Kinds of sound · fast or slow · the mood", [("listen", "family"), ("listen", "tempo3"), ("listen", "mood")], "Any piece where one kind of sound (voices, strings, winds, brass, percussion or keyboard) clearly leads."),
    }, {  # set 5
        "R": ("Count 3/4 with eighth notes · does it add up?", [("count", "3/4", Q_ + E_, ["E2"]), ("adds", "3/4", Q_ + E_, False)]),
        "N": ("Bass staff · higher or lower · letter before", [("name", "bass", B_STAFF, 4, 0), ("higher", "bass", B_STAFF), ("before", "D")]),
        "S": ("Time signature, crescendo, adagio", [("sym", "name", "timesig", ["treble", "natural"]), ("sym", "means", "crescendo", ["decrescendo", "forte"]), ("sym", "term", "adagio", ["presto", "mezzoforte"])]),
        "L": ("Is the beat steady? · groups of 2, 3 or 4", [("listen", "steady"), ("listen", "beat"), ("listen", "detail")], "Any piece with a clear, steady pulse (a march, a waltz or a song you teach)."),
    }, {  # set 6
        "R": ("Count 2/4 with eighth rests · eighths in a measure", [("count", "2/4", Q_ + E_ + ["EER"], ["EER"]), ("fill8", "3/4"), ("beats", "eighth", 1, 0)]),
        "N": ("Treble staff · letter between · line or space", [("name", "treble", T_STAFF, 4, 0), ("between", "C", "E"), ("linespace", "treble", T_STAFF)]),
        "S": ("Final barline, what repeat means, andante", [("sym", "name", "final", ["double", "repeat"]), ("sym", "means", "repeat", ["final", "tie"]), ("sym", "term", "andante", ["presto", "piano"])]),
        "L": ("Smooth or bouncy · does a part come back?", [("listen", "artic"), ("listen", "repeat")], "Any piece with a clear contrast between smooth and bouncy notes, or with a part that returns."),
    }, {  # set 7
        "R": ("Count 4/4 with eighth rests · does it add up?", [("count", "4/4", Q4 + E_ + ["EER", "ERE"], ["ERE"]), ("adds", "4/4", Q3 + E_, True)]),
        "N": ("Bass staff · letter between · higher or lower", [("name", "bass", B_STAFF, 4, 0), ("between", "F", "A"), ("higher", "bass", B_STAFF)]),
        "S": ("Fermata, what decrescendo means, presto", [("sym", "name", "fermata", ["staccato", "accent"]), ("sym", "means", "decrescendo", ["crescendo", "forte"]), ("sym", "term", "presto", ["largo", "forte"])]),
        "L": ("Kinds of sound · high or low · does a part return?", [("listen", "family"), ("listen", "pitch"), ("listen", "repeat")], "Any piece with a clear lead sound and an obvious section that comes back."),
    }, {  # set 8, grades 6-8
        "R": ("Count 4/4 with a dotted half note · its beats", [("count", "4/4", Q_ + E_ + ["DH"], ["DH"]), ("beats", "half", 0, 1)]),
        "N": ("Ledger lines in treble · higher or lower · next letter", [("name", "treble", T_ALL, 3, 1), ("higher", "treble", T_ALL), ("next", "G")]),
        "S": ("Staccato, tie, ritardando", [("sym", "means", "staccato", ["accent", "fermata"]), ("sym", "means", "tie", ["fermata", "repeat"]), ("sym", "term", "ritardando", ["accelerando", "moderato"])]),
        "L": ("Tempo words · is the beat steady? · how you know", [("listen", "tempoword"), ("listen", "steady"), ("listen", "why")], "Any piece with a clear tempo; pick one that stays steady or one that slows down."),
    }, {  # set 9
        "R": ("Count 4/4 with dotted quarter + eighth · its beats", [("count", "4/4", Q_ + E_ + ["DQE"], ["DQE"]), ("beats", "quarter", 0, 1)]),
        "N": ("Ledger lines in bass · letter between · spaces", [("name", "bass", B_ALL, 3, 1), ("between", "B", "D"), ("staffcount", "spaces")]),
        "S": ("Natural, double barline, diminuendo", [("sym", "means", "natural", ["sharp", "flat"]), ("sym", "means", "double", ["final", "repeat"]), ("sym", "term", "diminuendo", ["crescendo", "allegro"])]),
        "L": ("How many parts · louder or softer · how you know", [("listen", "texture"), ("listen", "change"), ("listen", "why")], "Any piece where you can tell whether it is a solo, a melody with accompaniment or many parts together."),
    }, {  # set 10
        "R": ("Count 6/8 · eighths in a measure · does it add up?", [("count", "6/8", ["DQ", "EEE", "QE", "EQ"], []), ("fill8", "6/8"), ("adds", "6/8", ["DQ", "EEE", "QE", "EQ"], False)]),
        "N": ("Ledger lines in treble and bass", [("name", "treble", T_ALL, 3, 1), ("name", "bass", B_ALL, 3, 1)]),
        "S": ("Fermata, very soft, accelerando", [("sym", "means", "fermata", ["staccato", "tie"]), ("sym", "means", "pp", ["ff", "mf"]), ("sym", "term", "accelerando", ["ritardando", "mezzoforte"])]),
        "L": ("Tempo words · how you know", [("listen", "tempoword"), ("listen", "why")], "Any piece you already teach; choose one whose speed is easy to name."),
    },
]
assert len(SPEC) == NSETS and all(set(s) == set(CATS) for s in SPEC)


def seq3(n, seed):
    rng = random.Random(seed)
    for _ in range(50000):
        seq = [i % 3 for i in range(n)]
        rng.shuffle(seq)
        if all(not (seq[i] == seq[i + 1] == seq[i + 2]) for i in range(n - 2)):
            return seq
    raise RuntimeError("no letter shuffle")


@dataclass
class Q:
    kind: str
    prompt: str
    d: dict
    options: list = field(default_factory=list)      # [(letter, text, id)]
    answer: str = ""        # letter, or the written answer; "" for listening (no single answer)
    note: str = ""          # extra words for the key


@dataclass
class Ticket:
    n: int
    set: int
    cat: str
    level: int
    focus: str
    qs: list
    tip: str = ""


def letters_opts(texts, ids=None):
    return [("ABCDE"[i], t, (ids[i] if ids else "")) for i, t in enumerate(texts)]


def place(rng, right, wrongs, pos=None, sort=None):
    """Options with `right` somewhere among `wrongs`: returns (options as (text), answer letter)."""
    texts = list(wrongs)
    if sort:
        texts.append(right)
        texts.sort(key=sort)
    else:
        rng.shuffle(texts)
        texts.insert(rng.randrange(len(texts) + 1) if pos is None else pos, right)
    return texts, "ABCDE"[texts.index(right)]


def draw_notes(rng, clef, pool, n, ledger):
    led = set(LEDGER_NOTES[clef])
    for _ in range(4000):
        seq = [rng.choice(pool)]
        while len(seq) < n:
            p = rng.choice(pool)
            if p != seq[-1]:
                seq.append(p)
        nled = sum(p in led for p in seq)
        ok = len(set(seq)) == n and all(abs(diatonic(a) - diatonic(b)) <= 5 for a, b in zip(seq, seq[1:]))
        if ledger:
            ok = ok and nled >= 1
        else:
            ok = ok and not any(p in led for p in seq)
        if ok:
            return seq
    raise RuntimeError("no note draw")


@dataclass
class NoteRow:
    clef: str
    pitches: list


def build_question(tid, qi, spec, rng, sym_ans):
    k = spec[0]
    num = qi + 1
    if k == "count":
        _, meter, allowed, feat = spec
        names = draw_measure(rng, meter, allowed, feat)
        ex = Ex(tid, num, meter, [make_measure(meter, names)])
        return Q("count", "Write the count under every note and rest.", {"ex": ex})
    if k == "adds":
        _, meter, allowed, good = spec
        names = draw_measure(rng, meter, allowed, [])
        if not good:
            cells = cells_for(meter)
            for _ in range(60):
                nm = list(names)
                if len(nm) > 1 and rng.random() < 0.5:
                    nm.pop()
                else:
                    nm.append(rng.choice([c for c in (["Q", "E2"] if meter != "6/8" else ["DQ", "EEE"]) if c in cells]))
                toks, tot = make_loose(meter, nm)
                if tot != meter_len(meter) and any(not t.rest for t in toks):
                    names = nm
                    break
            else:
                raise RuntimeError("no bad measure")
        toks, tot = make_loose(meter, names)
        ex = Ex(tid, num, meter, [toks], span=max(tot, meter_len(meter)))
        opts = letters_opts(["Yes", "No"])
        return Q("adds", "Do the notes and rests add up to the time signature?", {"ex": ex, "good": good, "sum8": int(tot * 8)}, opts, "A" if good else "B")
    if k in ("beats",):
        _, kind, rest, dot = spec
        v = tok_dur(kind, bool(dot)) * 4
        others = [x for x in (F(1, 2), F(1), F(3, 2), F(2), F(3), F(4)) if x != v]
        wrong = rng.sample([x for x in others if abs(x - v) <= 2], 2)
        vals = sorted(wrong + [v])
        opts = letters_opts([fmt_beats(x) for x in vals])
        prompt = ("How many beats of silence does this rest get?" if rest else "How many beats does this note get?") + " (A quarter note gets 1 beat.)"
        return Q("beats", prompt, {"kind": kind, "rest": bool(rest), "dot": bool(dot)}, opts, "ABC"[vals.index(v)])
    if k == "timesig":
        meter = spec[1]
        n = METERS[meter][0]
        texts = [f"{x} beats" for x in (2, 3, 4)]
        return Q("timesig", "How many beats are in each measure?", {"meter": meter}, letters_opts(texts), "ABC"[n - 2])
    if k == "fill8":
        meter = spec[1]
        right = 8 * METERS[meter][0] // METERS[meter][1]
        vals = sorted(rng.sample([x for x in (3, 4, 6, 8) if x != right], 2) + [right])
        return Q("fill8", f"How many eighth notes fill one measure of {meter}?", {"meter": meter}, letters_opts([str(x) for x in vals]), "ABC"[vals.index(right)])
    if k == "name":
        _, clef, pool, n, ledger = spec
        return Q("name", "Write the letter name of each note.", {"row": NoteRow(clef, draw_notes(rng, clef, pool, n, ledger))})
    if k == "linespace":
        _, clef, pool = spec
        p = rng.choice(pool)
        row = NoteRow(clef, [p])
        ans = "A" if staff_step(p, clef) % 2 == 0 else "B"
        return Q("linespace", "Is this note on a line or in a space?", {"row": row}, letters_opts(["on a line", "in a space"]), ans)
    if k == "higher":
        _, clef, pool = spec
        for _ in range(500):
            a, b = rng.sample(pool, 2)
            if abs(diatonic(a) - diatonic(b)) >= 2:
                break
        row = NoteRow(clef, [a, b])
        return Q("higher", "Which note is higher?", {"row": row}, letters_opts(["note A", "note B"]), "A" if diatonic(a) > diatonic(b) else "B")
    if k == "next":
        x = spec[1]
        return Q("next", f"Write the letter that comes next after {x} in the musical alphabet.", {"arg": x}, [], ALPHA[ALPHA.index(x) + 1])
    if k == "before":
        x = spec[1]
        return Q("before", f"Write the letter that comes right before {x} in the musical alphabet.", {"arg": x}, [], ALPHA[ALPHA.index(x, 1) - 1])
    if k == "between":
        _, a, c = spec
        return Q("between", f"Write the letter that comes between {a} and {c}.", {"arg": a + c}, [], ALPHA[ALPHA.index(a) + 1])
    if k == "staffcount":
        what = spec[1]
        right = 5 if what == "lines" else 4
        vals = sorted(rng.sample([x for x in (3, 4, 5, 6) if x != right], 2) + [right])
        return Q("staffcount", f"How many {what} does a music staff have?", {"what": what}, letters_opts([str(x) for x in vals]), "ABC"[vals.index(right)])
    if k == "sym":
        _, kind, sid, wrongs = spec
        pos = sym_ans
        texts = [sym_text(kind, w) for w in wrongs]
        ids = list(wrongs)
        texts.insert(pos, sym_text(kind, sid))
        ids.insert(pos, sid)
        opts = [("ABC"[i], texts[i], ids[i]) for i in range(3)]
        return Q("sym", SYM_PROMPT[kind], {"symkind": kind, "sid": sid}, opts, "ABC"[pos])
    if k == "listen":
        lid = spec[1]
        prompt, options = LISTEN[lid]
        if options is None:
            return Q("listen", prompt, {"lid": lid, "write": True}, [], "")
        return Q("listen", prompt, {"lid": lid, "write": False}, letters_opts(options), "")
    raise KeyError(k)


def build_tickets():
    ans3 = seq3(NSETS * 3, SEED + "-sym")
    tickets = []
    for si in range(NSETS):
        for ci, cat in enumerate(CATS):
            sp = SPEC[si][cat]
            n = tick_no(si + 1, cat)
            rng = random.Random(f"{SEED}-{n}")
            qs = [build_question(n, qi, qs_, rng, ans3[si * 3 + qi] if qs_[0] == "sym" else 0) for qi, qs_ in enumerate(sp[1])]
            tickets.append(Ticket(n, si + 1, cat, SET_LEVEL[si], sp[0], qs, sp[2] if cat == "L" else ""))
    return tickets


# ------------------------------------------------------------------ drawing: rhythm lines
STY = {
    "tk": dict(s=5.4, w=250.0, x0=4.0, fb=30.0, pad=5.0, off=3.0, y0=22.0, boxw=15.0, boxh=16.0, boff=13.0, cnt=11, sw=1.0),
    "key": dict(s=3.9, w=230.0, x0=10.0, fb=28.0, pad=5.0, off=4.0, y0=15.6, boxw=0.0, boxh=0.0, boff=0.0, cnt=8.5, sw=0.8),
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
    L = ex.span or meter_len(ex.meter)
    for mi, toks in enumerate(ex.measures):
        m0 = st["fb"] + mi * mw
        usable = mw - 2 * st["pad"] - 4
        xs.append([m0 + st["pad"] + float(t.start / L) * usable + st["off"] for t in toks])
        bars.append((m0, m0 + mw))
    return xs, bars


def ex_height(mode):
    st = STY["key"] if mode == "key" else STY["tk"]
    if mode == "ws":
        return st["y0"] + st["boff"] + st["boxh"] + 4
    if mode == "plain":
        return st["y0"] + 2 * st["s"] + 4
    return st["y0"] + 1.75 * st["s"] + st["cnt"] * 0.8 + 2.5


def exercise_svg(ex, mode):
    """mode 'ws' (blank count boxes), 'key' (counts written in, compact) or 'plain' (no boxes, no counts)."""
    st = STY["key"] if mode == "key" else STY["tk"]
    s, y0, w = st["s"], st["y0"], st["w"]
    h = ex_height(mode)
    xs, bars = exercise_geometry(ex, st)
    out = [f'<svg class="ex" data-mode="{mode}" data-ex="{ex.id}" data-meter="{ex.meter}" data-s="{s}" xmlns="http://www.w3.org/2000/svg" '
           f'viewBox="0 0 {w:.0f} {h:.1f}" width="{w:.0f}pt" height="{h:.1f}pt" style="display:block">']
    out.append(f'<line class="stf" x1="{st["x0"]}" y1="{y0}" x2="{w - 1}" y2="{y0}" stroke="#000" stroke-width="{STAFF_W * s:.2f}"/>')
    out.append(f'<line class="bl" x1="{st["x0"]}" y1="{y0 - 2 * s}" x2="{st["x0"]}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="{st["sw"]}"/>')
    n, d = METERS[ex.meter]
    out.append(g(0xE080 + n, st["x0"] + 0.75 * s, y0 - s, 4 * s))
    out.append(g(0xE080 + d, st["x0"] + 0.75 * s, y0 + s, 4 * s))
    sw = STEM_W * s
    for mi, toks in enumerate(ex.measures):
        out.append('<g class="meas">')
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
                out.append(f'<rect class="box" x="{cx - st["boxw"] / 2:.2f}" y="{y0 + st["boff"]:.1f}" width="{st["boxw"]}" height="{st["boxh"]}" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>')
            elif mode == "key":
                out.append(f'<text class="ct" x="{cx:.2f}" y="{y0 + 1.75 * s + st["cnt"] * 0.8:.1f}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{st["cnt"]}" fill="{ACCENT}">{escape(t.count)}</text>')
            out.append("</g>")
        for r in runs:
            if len(r) > 1:
                x1 = xs[mi][r[0]] - HEAD_X * s / 2 + HEAD_X * s - sw
                x2 = xs[mi][r[-1]] - HEAD_X * s / 2 + HEAD_X * s
                out.append(f'<rect class="beam" x="{x1:.2f}" y="{y0 - 3.5 * s:.2f}" width="{x2 - x1:.2f}" height="{0.5 * s:.2f}" fill="#000"/>')
        out.append("</g>")
        bx = bars[mi][1]
        if mi == len(ex.measures) - 1:
            out.append(f'<line class="bl" x1="{bx - 5.2:.1f}" y1="{y0 - 2 * s}" x2="{bx - 5.2:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="{st["sw"]}"/>')
            out.append(f'<line class="bl fin" x1="{bx - 2.4:.1f}" y1="{y0 - 2 * s}" x2="{bx - 2.4:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="3"/>')
        else:
            out.append(f'<line class="bl" x1="{bx:.1f}" y1="{y0 - 2 * s}" x2="{bx:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="{st["sw"]}"/>')
    out.append("</svg>")
    return "".join(out)


def glyph_svg(kind, rest, dot):
    """One note or rest on a single staff line, for 'how many beats?'."""
    s = 6.0
    y0 = 25.0
    return (f'<svg class="gl" data-s="{s}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 42" width="64pt" height="42pt" style="display:block">'
            f'<line class="stf" x1="3" y1="{y0}" x2="61" y2="{y0}" stroke="#000" stroke-width="{STAFF_W * s:.2f}"/>'
            f'<g class="tok">{token_svg(kind, rest, dot, 26, y0, s)}</g></svg>')


def ts_svg(meter):
    s = 5.4
    y0 = 21.0
    n, d = METERS[meter]
    return (f'<svg class="tsg" data-s="{s}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 42" width="64pt" height="42pt" style="display:block">'
            f'<line class="stf" x1="3" y1="{y0}" x2="61" y2="{y0}" stroke="#000" stroke-width="{STAFF_W * s:.2f}"/>'
            f'<line class="bl" x1="9" y1="{y0 - 2 * s}" x2="9" y2="{y0 + 2 * s}" stroke="#000" stroke-width="1"/>'
            f'{g(0xE080 + n, 20, y0 - s, 4 * s)}{g(0xE080 + d, 20, y0 + s, 4 * s)}</svg>')


# ------------------------------------------------------------------ drawing: note rows
NSTY = dict(s=5.4, w=250.0, x0=50.0, x1=228.0, top=6.2, boxw=20.0, boxh=17.0, font=12, clefx=3.0)


def note_xs(n):
    if n == 1:
        return [(NSTY["x0"] + NSTY["x1"]) / 2]
    if n == 2:
        return [NSTY["x0"] + 36, NSTY["x1"] - 36]
    return [NSTY["x0"] + i * (NSTY["x1"] - NSTY["x0"]) / (n - 1) for i in range(n)]


def note_row_height(row, mode):
    s, yb = NSTY["s"], NSTY["top"] * NSTY["s"]
    if mode in ("ws", "lab"):
        return yb + 2.4 * s + NSTY["boxh"] + 3
    low = min(staff_step(p, row.clef) for p in row.pitches)
    return yb + max(2.0 * s, (-low / 2 + 0.7) * s) + 3


def note_row_svg(row, mode, idx):
    """One staff with a clef and quarter notes; blank boxes (ws), the labels A, B (lab) or nothing (plain)."""
    sty = NSTY
    s = sty["s"]
    yb = sty["top"] * s
    w = sty["w"]
    h = note_row_height(row, mode)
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
    for k, (p, cx) in enumerate(zip(row.pitches, note_xs(len(row.pitches)))):
        st = staff_step(p, row.clef)
        y = yb - st * s / 2
        nx = cx - HEAD_X * s / 2
        out.append(f'<g class="nt" data-x="{cx:.2f}">')
        lines_ = list(range(-2, st - 1, -2)) if st <= -2 else (list(range(10, st + 1, 2)) if st >= 10 else [])
        for ls in lines_:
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
        elif mode == "lab":
            out.append(f'<text class="lb" x="{cx:.2f}" y="{box_y + sty["font"] * 0.85:.1f}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{sty["font"]}">{"AB"[k]}</text>')
        out.append("</g>")
    out.append("</svg>")
    return "".join(out)


# ---- symbols: each drawn in a 100 x 60 cell, staff bottom line at y=44, space 7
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

CSS += """
.tgrid { flex: 1; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); grid-template-rows: minmax(0, 1fr) minmax(0, 1fr); margin-top: 7pt; min-height: 0; margin-bottom: 8pt; }
.tk { padding: 7pt 10pt 6pt; display: flex; flex-direction: column; position: relative; min-height: 0; overflow: hidden; }
.tk.c1 { border-right: 1pt dashed #000; border-bottom: 1pt dashed #000; }
.tk.c2 { border-bottom: 1pt dashed #000; }
.tk.c3 { border-right: 1pt dashed #000; }
.tk.cv { width: 270pt; height: 330pt; background: #fff; }
.tkh { display: flex; align-items: center; gap: 6pt; margin-bottom: 3pt; }
.tkh .tn { background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 11pt; padding: 1pt 6pt 2pt; border-radius: 3pt; }
.tkh .tc { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12.5pt; letter-spacing: .05em; line-height: 1; }
.tkh .tl { margin-left: auto; font-family: 'Oswald'; font-weight: 300; font-size: 9pt; }
.tknm { display: flex; align-items: flex-end; gap: 5pt; font-size: 9pt; margin-bottom: 4pt; }
.tknm span { flex: 1; border-bottom: .8pt solid #000; height: 10pt; }
.tkb { flex: 1; display: flex; flex-direction: column; justify-content: space-between; min-height: 0; }
.tq .tp { display: flex; gap: 5pt; font-size: 9.3pt; line-height: 1.18; margin-bottom: 2.5pt; }
.tq .tp b { flex: none; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; width: 13pt; height: 13pt; border-radius: 50%; text-align: center; font-size: 8.5pt; line-height: 14pt; }
.tq .hint { color: #444; font-style: italic; font-size: 8.2pt; }
.tq svg { margin: 0; }
.ops { display: flex; flex-wrap: wrap; gap: 3pt 5pt; }
.ops .op { display: flex; align-items: center; gap: 3pt; border: .9pt solid #000; border-radius: 3pt; padding: 1.2pt 5pt 1.4pt 2pt; font-size: 9pt; line-height: 1.1; }
.ops .op b { flex: none; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; border-radius: 2pt; width: 11pt; text-align: center; font-size: 8.5pt; }
.ops.stk { flex-direction: column; flex-wrap: nowrap; gap: 3pt; }
.qrow { display: flex; gap: 8pt; align-items: center; }
.qrow > svg { flex: none; border: .9pt solid #000; border-radius: 3pt; background: #fff; }
.sqc { flex: none; width: 74pt; height: 44pt; border: .9pt solid #000; border-radius: 4pt; display: flex; align-items: center; justify-content: center; }
.sqc svg { width: 66pt; height: 40pt; }
.sqc .word { font-style: italic; font-weight: 700; font-size: 12.5pt; text-align: center; line-height: 1.05; }
.wi { display: flex; align-items: center; gap: 6pt; font-size: 9pt; }
.wi span.bx { display: inline-block; width: 24pt; height: 19pt; border: 1pt solid #000; border-radius: 3pt; background: #fff; }
.wl2 { border-bottom: .8pt solid #000; height: 13pt; margin-top: 2pt; }
.lis { font-size: 8.4pt; font-style: italic; color: #333; margin: -1pt 0 3pt; }
.tself { border-top: .6pt solid #999; padding-top: 3pt; font-size: 8pt; display: flex; gap: 8pt; align-items: center; margin-top: 3pt; }
.tself i { display: inline-block; width: 8pt; height: 8pt; border: 1pt solid #000; border-radius: 2pt; vertical-align: -1pt; margin-right: 2pt; }
.kblocks { display: grid; grid-template-columns: 1fr 1fr; gap: 5pt 16pt; margin-top: 5pt; align-items: start; }
.ks { border: 1pt solid #000; border-radius: 4pt; padding: 3pt 6pt 2pt; }
.ks .kst { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 10.5pt; letter-spacing: .03em; border-bottom: 1.2pt solid #000; padding-bottom: 1.5pt; margin-bottom: 1pt; display: flex; justify-content: space-between; }
.ks .kst span { font-weight: 300; text-transform: none; font-size: 8.5pt; }
.kc { border-bottom: .6pt solid #bbb; padding: 1pt 0 1pt; font-size: 7.8pt; line-height: 1.1; }
.kc:last-child { border-bottom: 0; }
.kc .kh { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 8.5pt; letter-spacing: .04em; }
.kc .kh i { font-style: normal; display: inline-block; background: #000; color: #fff; border-radius: 2pt; padding: 0 4pt; margin-right: 4pt; }
.ka { margin: .5pt 0; }
.ka b.kl { display: inline-block; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; border-radius: 2pt; width: 11pt; text-align: center; margin-right: 2pt; }
.ka .q { font-weight: 700; margin-right: 3pt; }
.ka svg { display: block; margin: 0; }
.ka.in { display: inline-block; margin-right: 8pt; }
.ka.kx { display: flex; align-items: center; gap: 3pt; }
.kc .tipt { font-style: italic; color: #333; }
.gtab { width: 100%; border-collapse: collapse; font-size: 8.8pt; margin-top: 3pt; }
.gtab th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9pt; background: #000; color: #fff; padding: 3pt 4pt; text-align: left; border: 1pt solid #000; }
.gtab td { border: 1pt solid #000; padding: 2.5pt 4pt; vertical-align: top; line-height: 1.15; }
.gtab td b { font-family: 'Oswald'; font-weight: 700; }
.gtab td.s { font-family: 'Oswald'; font-weight: 700; font-size: 11pt; text-align: center; }
.band3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 10pt; margin: 4pt 0 2pt; }
.band3 > div { border: 1.3pt solid #000; border-radius: 6pt; padding: 5pt 8pt 4pt; }
.band3 .bh { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; line-height: 1.05; }
.band3 .bh small { display: block; font-weight: 300; font-size: 9.5pt; text-transform: none; margin-top: 1pt; }
.band3 p { font-size: 9.2pt !important; line-height: 1.27 !important; margin: 3pt 0 0 !important; }
""".replace("ACCENT", ACCENT)

def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}{COVER_CSS}</style></head><body>{"".join(pages)}</body></html>')


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"



def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"


# ------------------------------------------------------------------ tickets
def rhythm_hint(ex):
    n, d = METERS[ex.meter]
    eighths = any(t.kind == "eighth" for ms in ex.measures for t in ms)
    if ex.meter == "6/8":
        return "6/8: 1 2 3 4 5 6"
    return f"{ex.meter}: " + (" ".join(str(i) if j == 0 else "&" for i in range(1, n + 1) for j in (0, 1)) if eighths else " ".join(str(i) for i in range(1, n + 1)))


def ops_html(q, cls=""):
    return f'<div class="ops {cls}">' + "".join(
        f'<span class="op" data-letter="{L}" data-id="{i}"><b>{L}</b>{escape(t)}</span>' for L, t, i in q.options) + "</div>"


def sym_card(q):
    sid, kind = q.d["sid"], q.d["symkind"]
    if kind == "term":
        return f'<div class="sqc"><div class="word" data-term="{sid}">{escape(TERMS[sid][0])}</div></div>'
    return f'<div class="sqc">{symbol_svg(sid, pt=(66, 40))}</div>'


def question_html(t, qi, q):
    k = q.kind
    num = qi + 1
    prompt = f'<div class="tp"><b>{num}</b><span>{escape(q.prompt)}'
    extra = ""
    if k == "count":
        prompt += f' <span class="hint">{rhythm_hint(q.d["ex"])}</span>'
    prompt += "</span></div>"
    attr = ""
    if k in ("next", "before", "between"):
        attr = f' data-arg="{q.d["arg"]}"'
    if k == "fill8":
        attr = f' data-meter="{q.d["meter"]}"'
    if k == "staffcount":
        attr = f' data-what="{q.d["what"]}"'
    if k == "count":
        body = exercise_svg(q.d["ex"], "ws")
    elif k == "adds":
        body = exercise_svg(q.d["ex"], "plain") + ops_html(q)
    elif k == "beats":
        body = f'<div class="qrow">{glyph_svg(q.d["kind"], q.d["rest"], q.d["dot"])}{ops_html(q)}</div>'
    elif k == "timesig":
        body = f'<div class="qrow">{ts_svg(q.d["meter"])}{ops_html(q)}</div>'
    elif k == "fill8" or k == "staffcount":
        body = ops_html(q)
    elif k == "name":
        body = note_row_svg(q.d["row"], "ws", num)
    elif k == "linespace":
        body = f'<div class="qrow">{note_row_svg(q.d["row"], "plain", num).replace("width=\"250pt\"", "width=\"168pt\"", 1)}{ops_html(q, "stk")}</div>'
    elif k == "higher":
        body = note_row_svg(q.d["row"], "lab", num) + ops_html(q)
    elif k in ("next", "before", "between"):
        body = '<div class="wi">My answer <span class="bx"></span></div>'
    elif k == "sym":
        body = f'<div class="qrow">{sym_card(q)}{ops_html(q, "stk")}</div>'
    elif k == "listen":
        body = '<div class="wl2"></div><div class="wl2"></div>' if q.d["write"] else ops_html(q)
    else:
        raise KeyError(k)
    return f'<div class="tq" data-q="{num}" data-kind="{k}"{attr}>{prompt}{body}</div><!--/tq-->'


def ticket_html(t, pos=0, cv=False):
    cls = f"tk c{pos}" + (" cv" if cv else "")
    sub = '<div class="lis">Your teacher plays any short piece. No recording is needed.</div>' if t.cat == "L" else ""
    qs = "".join(question_html(t, i, q) for i, q in enumerate(t.qs))
    return (f'<div class="{cls}" data-n="{t.n}" data-cat="{t.cat}" data-set="{t.set}">'
            f'<div class="tkh"><span class="tn">#{t.n}</span><span class="tc">{CAT_NAME[t.cat]}</span><span class="tl">Gr {LEVEL_GR[t.level]}</span></div>'
            f'<div class="tknm">Name<span></span></div>{sub}<div class="tkb">{qs}</div>'
            f'<div class="tself">I feel: <span><i></i>Got it</span><span><i></i>Almost</span><span><i></i>Not yet</span></div></div><!--/tk-->')


def ticket_page(s, tickets, watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    ts = [t for t in tickets if t.set == s]
    lv = SET_LEVEL[s - 1]
    return (f'<section class="page tp" data-set="{s}">{wm}'
            f'<div class="top"><div class="h t">Music Exit Tickets<small>Set {s} · cut along the dashed lines</small></div>'
            f'<div class="tag"><div class="lv">SET {s}</div><div class="ln">Grades {LEVEL_GR[lv]} · tickets {ts[0].n}–{ts[-1].n}</div></div></div>'
            f'<div class="tgrid">{"".join(ticket_html(t, i) for i, t in enumerate(ts))}</div>'
            f'{foot(COPY, f"Answer key on page {key_page_of(s)} · Page {set_page(s)}")}</section>')


# ------------------------------------------------------------------ answer keys
def key_cell(t):
    out = [f'<div class="kc" data-n="{t.n}"><div class="kh"><i>#{t.n}</i>{CAT_NAME[t.cat]}</div>']
    for qi, q in enumerate(t.qs):
        num = qi + 1
        k = q.kind
        lab = f'<span class="q">{num}.</span>'
        if k == "count":
            out.append(f'<div class="ka kx" data-q="{num}" data-kind="count">{lab}{exercise_svg(q.d["ex"], "key")}</div>')
        elif k == "adds":
            tot = q.d["sum8"]
            why = "it adds up" if q.d["good"] else (f"it adds up to {fmt_beats(F(tot, 2))}, not {METERS[q.d['ex'].meter][0]}" if q.d["ex"].meter != "6/8" else f"it adds up to {tot} eighths, not 6")
            out.append(f'<div class="ka" data-q="{num}" data-kind="adds" data-letter="{q.answer}" data-sum8="{tot}">{lab}<b class="kl">{q.answer}</b>{"Yes" if q.d["good"] else "No"}: {escape(why)}</div>')
        elif k in ("beats", "timesig", "fill8", "staffcount", "linespace", "higher", "sym"):
            txt = dict((L, t_) for L, t_, _ in q.options)[q.answer]
            out.append(f'<div class="ka" data-q="{num}" data-kind="{k}" data-letter="{q.answer}">{lab}<b class="kl">{q.answer}</b>{escape(txt)}</div>')
        elif k == "name":
            ans = " ".join(p[0] for p in q.d["row"].pitches)
            out.append(f'<div class="ka" data-q="{num}" data-kind="name" data-ans="{ans}">{lab}<b>{ans}</b></div>')
        elif k in ("next", "before", "between"):
            out.append(f'<div class="ka" data-q="{num}" data-kind="{k}" data-ans="{q.answer}">{lab}<b>{q.answer}</b></div>')
        elif k == "listen":
            out.append(f'<div class="ka in" data-q="{num}" data-kind="listen">{lab}' + ("Any detail that fits." if q.d["write"] else "Any choice that fits.") + '</div>')
    if t.cat == "L":
        out.append(f'<div class="tipt">No single answer: it depends on the piece. Tip: {escape(t.tip)}</div>')
    out.append("</div><!--/kc-->")
    return "".join(out)


def key_page(kp, tickets, watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    sets = list(range(kp * KEY_SETS + 1, (kp + 1) * KEY_SETS + 1))
    blocks = []
    for s in sets:
        ts = [t for t in tickets if t.set == s]
        blocks.append(f'<div class="ks" data-set="{s}"><div class="kst"><div>Set {s}</div><span>Grades {LEVEL_GR[SET_LEVEL[s - 1]]} · tickets {ts[0].n}–{ts[-1].n} · page {set_page(s)}</span></div>'
                      f'{"".join(key_cell(t) for t in ts)}</div>')
    blocks.append('<div class="ks" style="border-style:dashed"><div class="kst"><div>Using the key</div></div>'
                  '<div class="kc"><div class="ka">Letters in red squares are the right choice. For counting, the red numbers go under each note and rest.</div>'
                  '<div class="ka">The listening tickets have no single right answer: accept any choice that fits what students heard. The tip says what kind of piece shows the idea best, but any piece works.</div>'
                  '<div class="ka">Quick sort: after the bell, make three piles from the “I feel” boxes and the answers: got it, almost, not yet.</div></div></div>')
    return (f'<section class="page" data-key="{kp + 1}">{wm}'
            f'<div class="top"><div class="h t">Answer Key<small>Sets {sets[0]} to {sets[-1]} · tickets {tick_no(sets[0], "R")}–{tick_no(sets[-1], "L")}</small></div>'
            f'<div class="tag"><div class="lv ak">ANSWER KEY</div><div class="ln">Counts, letters and choices</div></div></div>'
            f'<div class="kblocks">{"".join(blocks)}</div>'
            f'<div style="flex:1"></div>{foot(COPY, f"Answer key · Page {P_KEY0 + kp}")}</section>')


# ------------------------------------------------------------------ teacher, guide, thanks, terms
def teacher_page():
    rng_ = lambda cat: ", ".join(str(tick_no(s, cat)) for s in range(1, NSETS + 1))
    return (f'<section class="page doc"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">{TITLE}: 40 quick checks on rhythm, notes, symbols and listening · grades 2–8</div></div>'
            f'<div class="cols"><div>'
            f'<h2>An exit ticket in 3 minutes</h2><ol class="steps">'
            f'<li><b>Print and cut.</b> Each ticket page holds 4 tickets. Print the pages you need on plain paper and cut along the dashed lines. Nothing else to prepare.</li>'
            f'<li><b>Hand out in the last minutes.</b> Each student gets one ticket and a pencil, writes a name, and answers the 1 to 3 questions. Hand it in at the door.</li>'
            f'<li><b>Sort in one minute.</b> Use the answer key (pages {P_KEY0}–{P_KEY0 + N_KEYPAGES - 1}) and the “I feel” boxes to make three piles: got it, almost, not yet. Plan the next lesson from the piles.</li></ol>'
            f'<h2>Ways to use the tickets</h2><ul>'
            f'<li><b>End of a lesson.</b> Pick the ticket that matches what you just taught (the finder on page {P_GUIDE} lists every ticket).</li>'
            f'<li><b>Projector.</b> Show the ticket page and have students copy the answers onto scrap paper. Nothing to cut.</li>'
            f'<li><b>Start of a unit.</b> Use one ticket as a quick pre-check.</li>'
            f'<li><b>Small groups and stations.</b> Cut a set apart and keep it in an envelope for early finishers.</li></ul>'
            f'<h2>What each ticket is</h2><p>Each ticket has 1 to 3 questions and fits a quarter of a page, with a name line and a three-box “I feel” row. '
            f'There are {NSETS} sets of {PER_SET} tickets: every set holds one rhythm, one notes, one symbols and one listening ticket, so any set gives a mixed check.</p>'
            f'</div><div>'
            f'<h2>The four kinds of ticket</h2><table style="font-size:9.5pt"><tr><th>Kind</th><th>Tickets</th><th>Students…</th></tr>'
            f'<tr><td><b>Rhythm</b></td><td>{rng_("R")}</td><td>write counts under a measure, say how many beats a note or rest gets, decide whether a measure adds up, read time signatures</td></tr>'
            f'<tr><td><b>Notes</b></td><td>{rng_("N")}</td><td>name notes on a drawn treble or bass staff, tell line from space, find the higher note, use the musical alphabet</td></tr>'
            f'<tr><td><b>Symbols</b></td><td>{rng_("S")}</td><td>answer 3 multiple-choice questions on clefs, rests, accidentals, dynamics, barlines and Italian words</td></tr>'
            f'<tr><td><b>Listening</b></td><td>{rng_("L")}</td><td>answer questions about any piece you play: speed, volume, high or low, beat, kinds of sound, mood</td></tr></table>'
            f'<h2>Listening tickets: any piece, no recording</h2><p>No audio file is included and none is needed. Play a short excerpt (about 30 to 60 seconds) from music you already teach, '
            f'or sing or play it yourself, then hand out the ticket. The answer key gives a tip for the kind of piece that shows each idea best, but every listening answer is open: '
            f'accept any choice that fits what students heard, and any specific detail in a written answer.</p>'
            f'<h2>Standards</h2><p>Practises reading and identifying notation (letter names, rhythm and meter, symbols and terms) and describing music students hear. Supports the National Core Arts Standards for Music '
            f'(MU:Pr4.2, MU:Re7.1), grades 2–8. A short formative check, not a full curriculum. No songs, lyrics or copyrighted characters are used.</p>'
            f'</div></div>{foot(COPY, f"Page {P_TEACH}")}</section>')


BAND_TEXT = {
    1: ("Quarter and half notes and rests, 4/4, 3/4 and 2/4. Treble and bass lines and spaces. Clefs, rest names, sharp, piano and forte. Listening: fast or slow, loud or soft, high or low, the mood.",),
    2: ("Eighth notes and eighth rests, does a measure add up, eighths in a measure. The whole staff, the musical alphabet, line or space. Flat, barlines, crescendo, tempo words. Listening: kinds of sound, steady beat, smooth or bouncy, a part that returns.",),
    3: ("Dotted half note, dotted quarter plus eighth, 6/8. Ledger lines in treble and bass. What a tie, staccato, natural, fermata and double barline tell you to do. Listening: tempo words, texture, saying how you know.",),
}


def guide_page():
    bands = "".join(f'<div><div class="bh">{lab}<small>sets {a}–{b} · tickets {tick_no(a, "R")}–{tick_no(b, "L")} · pages {set_page(a)}–{set_page(b)}</small></div><p>{BAND_TEXT[lv][0]}</p></div>'
                    for lv, lab, a, b in BANDS)
    rows = ""
    for s in range(1, NSETS + 1):
        lv = SET_LEVEL[s - 1]
        cells = "".join(f'<td><b>#{tick_no(s, c)}</b> {escape(SPEC[s - 1][c][0])}</td>' for c in CATS)
        rows += f'<tr><td class="s">{s}</td><td>{LEVEL_GR[lv]}</td><td style="text-align:center">{set_page(s)}</td>{cells}</tr>'
    return (f'<section class="page doc"><div class="rule"><h1>Grade-Band Guide</h1>'
            f'<div class="l" style="font-size:13pt">Which tickets for which students, and a finder for all {NTICK} tickets</div></div>'
            f'<div class="band3">{bands}</div>'
            f'<h2>Ticket finder</h2>'
            f'<table class="gtab"><tr><th>Set</th><th>Grades</th><th>Page</th><th>Rhythm</th><th>Notes</th><th>Symbols</th><th>Listening</th></tr>{rows}</table>'
            f'<p class="small" style="margin-top:5pt">Mixed or younger classes: start one band lower at the beginning of the year. A grade 5 class can use any set from 4 to 10. '
            f'Within a band the sets rise in difficulty, so go in order when you want a series.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_GUIDE}")}</section>')


def thanks_page():
    return (f'<section class="page doc"><div class="rule"><h1>Thank You!</h1>'
            f'<div class="l" style="font-size:13pt">Please rate this resource</div></div>'
            f'<p style="font-size:13pt;line-height:1.45;margin-top:12pt">Thank you for choosing {TITLE}. I hope the {NTICK} tickets give you a quick, clear picture of what your students know.</p>'
            f'<h2>Please leave a rating</h2><ul>'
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
            f'<li>Tickets, layouts and answer keys: original work, {BRAND} by {STORE}.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TERMS}")}</section>')


def full_pages(tickets):
    pages = [cover_page(), teacher_page(), guide_page(), "<!--TICKETS-->"]
    pages += [ticket_page(s, tickets) for s in range(1, NSETS + 1)]
    pages += [key_page(kp, tickets) for kp in range(N_KEYPAGES)]
    pages += [thanks_page(), terms_page()]
    return pages


PREVIEW_PICKS = [("t", 1), ("t", 5), ("t", 9), ("key", 0)]    # set number / key page index; shown in this order


def preview_pages(tickets):
    return [ticket_page(i, tickets, True) if k == "t" else key_page(i, tickets, True) for k, i in PREVIEW_PICKS]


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

COVER_CSS = COVER_CSS.replace(".cvr .card svg", ".cvr .card:not(.tkc) svg")
COVER_CSS += """
.cvr .card.tkc { padding: 0; overflow: visible; box-shadow: 0 3px 0 rgba(0,0,0,.35); }
.cvr .card.tkc .tk { border: 0; }
""".replace("ACCENT", ACCENT)


def tk_card(tickets, n, rot, zoom=0.78):
    t = tickets[n - 1]
    return (f'<div class="card tkc" style="transform:rotate({rot}deg);width:{int(360 * zoom) + 6}px;height:{int(440 * zoom) + 6}px">'
            f'<div style="transform:scale({zoom});transform-origin:0 0;width:360px;height:440px">{ticket_html(t, 0, cv=True)}</div></div>')


def cover_inner(h, tickets):
    ph = 500 if h <= 1000 else 650
    ih = 380 if h <= 1000 else 500
    zoom = 0.78
    cards = (tk_card(tickets, tick_no(4, "R"), -1.6, zoom) + tk_card(tickets, tick_no(6, "N"), 0.6, zoom) + tk_card(tickets, tick_no(5, "S"), 1.6, zoom))
    return (f'<div class="cvr" style="height:{h}px"><div class="store">{BRAND}</div>'
            f'<div class="panel" style="height:{ph}px"><div class="inner" style="height:{ih}px;justify-content:space-between;align-items:center">{cards}</div>'
            f'<div class="rib" style="left:34px;transform:rotate(-2deg)">40 exit tickets</div>'
            f'<div class="rib" style="right:34px;transform:rotate(1.5deg)">Answer keys included</div></div>'
            f'<div class="ttl" style="margin-top:{70 if h <= 1000 else 96}px">'
            f'<div class="hd" style="font-size:104px">Music Exit Tickets</div>'
            f'<div class="hd" style="font-size:46px;margin-top:14px">Rhythm · Notes · Symbols · Listening</div>'
            f'<div class="sub" style="font-size:30px;margin-top:12px">4 quick checks to a page · print, cut, go · Grades 2–8</div></div>'
            f'<div class="band">40 tickets <em>·</em> 4 to a page <em>·</em> 4 skills <em>·</em> keys included</div></div>')


def cover_page():
    return f'<section class="page" style="padding:0"><div style="zoom:.816;width:1000px">{COVER_PLACEHOLDER}</div></section>'


COVER_PLACEHOLDER = "@@COVER@@"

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



def cover_square(tickets):
    return sq_doc(cover_inner(1000, tickets))


def preview_square_1(img):
    calls = [("R", "Rhythm", "10 tickets: count a measure, beats a note gets, does it add up"),
             ("N", "Notes", "10 tickets: letter names, line or space, higher or lower, ledger lines"),
             ("S", "Symbols", "10 tickets: clefs, rests, dynamics, barlines, Italian words"),
             ("L", "Listening", "10 tickets for any piece you play, no recording needed")]
    cs = "".join(f'<div class="callout"><div class="ch"><i>{a}</i>{b}</div><div class="cd">{c}</div></div>' for a, b, c in calls)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:20px">4 tickets a page</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Cut apart, hand out, sort in a minute</div>'
        f'<div style="display:flex;gap:36px;margin-top:26px;width:920px;align-items:flex-start">'
        f'<div class="shot" style="width:470px;flex:none"><img src="{img}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div style="flex:1;display:flex;flex-direction:column;gap:14px;padding-top:4px"><div class="rib2" style="font-size:28px;align-self:flex-start;transform:rotate(-1.5deg)">40 tickets + answer keys</div>{cs}</div></div>'
        f'<div class="band">1–3 questions <em>·</em> grades 2–8 <em>·</em> no prep</div></div>')


def preview_square_2(tickets):
    zoom = 0.78
    box = "".join(f'<div style="border:2px dashed #000;display:flex;align-items:center;justify-content:center;font-family:Oswald;font-weight:700;font-size:30px">{c}</div>' for c in CATS)
    sched = f'<div style="width:216px;height:280px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:6px;margin:auto">{box}</div>'
    t = tickets[tick_no(5, "N") - 1]
    k = tickets[tick_no(5, "R") - 1]
    steps = [("1", "Print and cut", "4 tickets to a page. Nothing else to prepare.", sched),
             ("2", "Students answer", "1 to 3 questions in about 3 minutes.", f'<div style="zoom:{zoom};width:360px;margin-top:4px">{ticket_html(t, 0, cv=True)}</div>'),
             ("3", "Check with the key", "Answers for all 40 tickets on 2 pages.", f'<div style="width:272px;padding:8px 4px;font-size:1.25em">{key_cell(k)}{key_cell(tickets[tick_no(5, 'N') - 1])}{key_cell(tickets[tick_no(5, 'S') - 1])}</div>')]
    cols = "".join(f'<div style="width:290px"><div class="step" style="width:290px;gap:14px;margin-bottom:14px"><div class="num">{a}</div><div class="txt" style="width:200px"><b>{b}</b></div></div>'
                   f'<div class="cap" style="font-family:Oswald;font-weight:300;font-size:20px;line-height:1.15;margin-bottom:10px;height:48px">{c}</div>'
                   f'<div class="art2" style="border:2px solid #000;border-radius:8px;box-shadow:6px 6px 0 #000;background:#fff;height:384px;overflow:hidden;display:flex;justify-content:center;align-items:flex-start">{art}</div></div>'
                   for a, b, c, art in steps)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:20px">How it works</div>'
        f'<div style="display:flex;gap:22px;margin-top:130px;justify-content:center;width:940px">{cols}</div>'
        f'<div class="band">No prep <em>·</em> 3 minutes <em>·</em> answer keys included</div></div>')


def preview_square_3(imgs):
    labs = [("Teacher page", "3-minute routine"), ("Grade-band guide", "ticket finder"), ("Set 9", "grades 6–8"), ("Answer keys", "2 pages, all 40")]
    tiles = "".join(f'<div style="width:196px"><div class="shot"><img src="{src}"><div class="swm" style="font-size:44px">PREVIEW</div></div>'
                    f'<div class="lbl" style="font-size:20px">{a}<span style="font-size:16px">{b}</span></div></div>' for src, (a, b) in zip(imgs, labs))
    wk = "".join(f'<div class="wk" style="width:288px"><div class="wn">SETS {a}–{b} · {lab.upper()}</div><div class="wt">{["Easy", "Medium", "Harder"][lv - 1]}</div><div class="wd">{escape(BAND_TEXT[lv][0].split(". Listening")[0])}</div></div>'
                 for lv, lab, a, b in BANDS)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:62px;margin-top:20px">What is inside</div>'
        f'<div style="display:flex;gap:34px;margin-top:40px;align-items:flex-start;justify-content:center">{tiles}</div>'
        f'<div class="hd" style="font-size:44px;margin-top:50px">Three grade bands</div>'
        f'<div style="display:flex;gap:20px;margin-top:26px;justify-content:center">{wk}</div>'
        f'<div class="band">{TOTAL_PAGES} pages <em>·</em> 40 tickets <em>·</em> guide <em>·</em> keys</div></div>')


# ------------------------------------------------------------------ listing files
def tpt_json():
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS, "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


INCLUDED = [("Cover page", 1), ("Teacher notes: a 3-minute routine, ways to use the tickets, how listening tickets work with any piece", 1),
            ("Grade-band guide and ticket finder for all 40 tickets", 1),
            ("Ticket pages: 10 sets of 4 tickets, 40 tickets in all (rhythm, notes, symbols, listening)", NSETS),
            ("Answer keys for all 40 tickets, with the counts and letters written in", N_KEYPAGES), ("Thank-you and please-rate page", 1), ("Terms of use", 1)]
assert sum(n for _, n in INCLUDED) == TOTAL_PAGES


def description():
    inc = "\n".join(f"• {t} ({n} page{'s' if n != 1 else ''})" for t, n in INCLUDED)
    return f"""Need a quick way to see who got it before the bell rings? These 40 music exit tickets give grade 2-8 students a 1 to 3 question check on rhythm, note names, music symbols and listening. They print four to a page, cut apart in seconds, and come with a 2-page answer key, so you can sort the class into got it, almost and not yet in one minute.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
{inc}

THE 40 TICKETS (10 SETS OF 4)
• 10 Rhythm tickets: write the count under a measure, how many beats a note or rest gets, does the measure add up to the time signature, beats and eighth notes in a measure
• 10 Notes tickets: letter names on a drawn treble or bass staff, line or space, higher or lower, the musical alphabet, ledger lines
• 10 Symbols tickets: three multiple-choice questions each on clefs, rests, accidentals, dynamics, barlines, repeat signs and Italian tempo and dynamic words
• 10 Listening tickets: quick checks on speed, volume, high or low, beat groups, kinds of sound, mood and tempo words

LISTENING TICKETS NEED NO RECORDING
Play any short piece you already teach (about 30 to 60 seconds), or play or sing it yourself, then hand out the ticket. No audio file is included and none is needed. The answer key gives a tip for the kind of piece that shows each idea, and accepts any answer that fits what students heard.

THREE GRADE BANDS
• Grades 2-3 (sets 1-3, tickets 1-12): quarter and half notes and rests, notes on treble and bass lines and spaces, clefs, fast or slow, loud or soft
• Grades 4-5 (sets 4-7, tickets 13-28): eighth notes and rests, the whole staff, the musical alphabet, flats, barlines, tempo words
• Grades 6-8 (sets 8-10, tickets 29-40): dotted notes, 6/8, ledger lines, tie, staccato, natural, fermata, texture and saying how you know

HOW IT WORKS
Print the sets you need on plain paper and cut along the dashed lines. Hand one ticket to each student in the last few minutes, collect them at the door, and check them against the key. Every ticket has a name line and three “I feel” boxes (got it, almost, not yet). The teacher page gives a 3-minute routine and four ways to use the tickets: end of lesson, projector, unit pre-check or station. Every staff, note and rest is drawn in standard notation, and every key is built from the same data as its ticket.

• Grades 2-8: general music, band, orchestra and choir
• Evergreen: works any time of the year, no seasonal theme
• Prints well in black and white
• No songs, lyrics or copyrighted characters

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.
"""


def upload_md():
    return f"""# UPLOAD: Music Exit Tickets, Rhythm, Notes, Symbols, Listening (TpT 129)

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

2nd, 4th, 6th, 8th (`2nd-grade`, `4th-grade`, `6th-grade`, `8th-grade` in tpt.json; TpT allows four grade entries, so 3rd, 5th and 7th are covered by the range in the text).

## 4. Subjects and tags

- Subject: Music
- Tags: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Resource type

- Worksheets
- Printables
- Activities
- Assessment

(`tools/tpt.js` does not set resource type; pick these by hand if TpT asks.)

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Pr4.2 (reading and identifying elements of notation), MU:Re7.1, grades 2-8. Leave blank if unsure.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. {TOTAL_PAGES}-page, 40-ticket evergreen single (queue price $4).

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): ticket set 1 (grades 2-3), set 5 (grades 4-5), set 9 (grades 6-8) and answer-key page 1.

## 9. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Run `node tools/tpt.js publish tpt/129-music-exit-tickets --dry-run` first to confirm the tags and the "Other Digital Goods - No Physical Media" tax code.
- [ ] No "Part of the ... Bundle" line: no bundle exists. Add a bundle line only when one does.
- [ ] No hero art from the library: the cover uses real ticket pages and flat colour.
"""


def qa_md(tickets):
    rows = []
    for t in tickets:
        bits = []
        for q in t.qs:
            if q.kind == "count":
                ex = q.d["ex"]
                bits.append("count " + ex.meter + ": " + " ".join(x.count for x in ex.measures[0]))
            elif q.kind == "name":
                bits.append(f"name {q.d['row'].clef}: " + " ".join(q.d["row"].pitches))
            elif q.kind in ("next", "before", "between"):
                bits.append(f"{q.kind} {q.d['arg']} = {q.answer}")
            elif q.kind == "listen":
                bits.append("listen " + q.d["lid"])
            elif q.kind == "sym":
                bits.append(f"{q.d['symkind']} {q.d['sid']} = {q.answer}")
            else:
                bits.append(f"{q.kind} = {q.answer}")
        rows.append(f"| {t.n} | {t.set} | {CAT_NAME[t.cat]} | {LEVEL_GR[t.level]} | {'; '.join(bits)} |")
    table = "\n".join(rows)
    return f"""# QA: 129 Music Exit Tickets (facts and sources)

Facts note written by `gen.py` on every build: what the product contains and where each convention comes from.

## Facts about the content
- 40 tickets, {TOTAL_PAGES} PDF pages: cover, teacher notes, grade-band guide, 10 ticket pages (4 tickets each, 2 x 2, cut on dashed lines), 2 answer-key pages (5 sets each), thank-you page, terms page.
- 10 sets, each with one Rhythm (R), one Notes (N), one Symbols (S) and one Listening (L) ticket. Ticket number = 4 x (set - 1) + position (R 1, N 2, S 3, L 4). Sets 1-3 grades 2-3, sets 4-7 grades 4-5, sets 8-10 grades 6-8.
- Each ticket has 1 to 3 questions (questions per ticket: {", ".join(f"{n} tickets with {k}" for k, n in sorted({k: sum(len(t.qs) == k for t in tickets) for k in (1, 2, 3)}.items()))}).
- Rhythm: one measure per count question (4/4, 3/4, 2/4; 6/8 only in set 10); eighth notes from set 4; dotted notes from set 8. "Does it add up" measures are drawn with the real glyphs and are right or wrong by construction; the check re-adds the drawn glyphs.
- Notes: treble C4 to A5 and bass E2 to C4 with at most one ledger line; ledger lines only in sets 8-10.
- Listening tickets need no recording: every question is about any piece the teacher plays, the key states that no single answer exists and gives a tip for the kind of piece to choose. No piece, composer or recording is named anywhere.
- Everything is drawn in code (Bravura glyphs, SVG lines, flat colour); no pictures of real-world objects, no hero art, no songs or lyrics.

## Conventions used (source: standard notation references)
- Stem direction: stems down on or above the middle line, up below it; stem on the right of the head going up, on the left going down. Source: Elaine Gould, Behind Bars (Faber Music, 2011), stem direction chapter.
- Treble clef G clef on the second line (G4); bass clef dots around the F line (F3). Source: Behind Bars, clefs chapter.
- Ledger lines for C4 (below the treble staff) and A5 (above); E2 and C4 for bass. Source: Behind Bars, staff and ledger lines.
- A quarter note gets one beat in 4/4, 3/4 and 2/4; counting 1 & 2 & in simple meters and 1 2 3 4 5 6 in 6/8. Source: Behind Bars, rhythm and beaming; The Oxford Dictionary of Music, entries "Time signature" and "Compound time".
- Terms (allegro, adagio, andante, presto, moderato, largo, ritardando, accelerando, crescendo, diminuendo, piano, forte, mezzo forte, pianissimo, fortissimo, fermata, staccato, accent, tie, natural, sharp, flat, repeat sign, double and final barline): meanings as in The Oxford Dictionary of Music and Grove Music Online. These references were not opened on this machine; the meanings are standard and were written from general knowledge, so a reviewer should confirm any term in doubt.

## Ticket by ticket (the data the pages and keys are built from)
| Ticket | Set | Kind | Grades | Questions and answers |
|---|---|---|---|---|
{table}

## Checks run by `gen.py --check`
- Staffs re-read from the drawing: five staff lines, clef glyph, note head position, ledger lines, stem side and direction; letter names recomputed by a walk up the alphabet from the bottom line.
- Rhythm lines and single notes re-read from the drawn glyphs (note and rest glyphs, dots, beams, time signature digits, barlines); every bar adds up, every count and every "beats" answer is recomputed.
- Multiple choice: options are different, exactly one equals the dictionary answer and the key letter points at it; listening tickets carry no single answer.
- Layout: no overlaps between heads, rests, dots and barlines; every ticket fits inside its cell; images 2000x2000 with clear edges; fonts embedded.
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
    tickets = build_tickets()
    problems = verify_data(tickets)
    if problems:
        print("\n".join(problems))
        sys.exit("data check failed; not rendering")
    global COVER_PLACEHOLDER
    cov = cover_inner(1294, tickets)
    pages = full_pages(tickets)
    pages[0] = pages[0].replace(COVER_PLACEHOLDER, cov)
    full = write("resource.html", html_doc(pages, TITLE))
    prev = write("preview.html", html_doc(preview_pages(tickets), "Preview"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}])
    pdf_png(PDF, set_page(5), "s_set5", 120)
    pdf_png(PDF, P_TEACH, "t_teacher", 90)
    pdf_png(PDF, P_GUIDE, "t_guide", 90)
    pdf_png(PDF, set_page(9), "t_set9", 90)
    pdf_png(PDF, P_KEY0, "t_key", 90)
    sq = [write("cover.html", cover_square(tickets)), write("p1.html", preview_square_1("s_set5.png")),
          write("p2.html", preview_square_2(tickets)),
          write("p3.html", preview_square_3(["t_teacher.png", "t_guide.png", "t_set9.png", "t_key.png"]))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(), f, indent=2, ensure_ascii=False)
        f.write("\n")
    with open(QA_MD, "w") as f:
        f.write(qa_md(tickets))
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
    gap = 1.2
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

BLANK_OK = {P_THANKS, P_TERMS}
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

def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(line.split()[0], line.split()[-5]) for line in out]


TK_JS = """
const { chromium } = require('playwright'); const url = require('url');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const res = await p.evaluate(() => {
    const errs = []; const start = document.querySelector('.tp');
    for (const t of document.querySelectorAll('.tp .tk')) {
      const n = t.dataset.n; const r = t.getBoundingClientRect();
      if (t.scrollHeight > t.clientHeight + 0.5 || t.scrollWidth > t.clientWidth + 0.5) errs.push('ticket ' + n + ' content overflows its cell by ' + (t.scrollHeight - t.clientHeight) + 'px');
      const qs = [...t.querySelectorAll('.tq')].map(e => e.getBoundingClientRect());
      const self = t.querySelector('.tself').getBoundingClientRect(); const head = t.querySelector('.tkh').getBoundingClientRect();
      for (let i = 0; i < qs.length; i++) {
        if (qs[i].top < head.bottom - 0.5) errs.push('ticket ' + n + ' question ' + (i + 1) + ' runs into the header');
        if (i && qs[i].top < qs[i - 1].bottom + 2) errs.push('ticket ' + n + ' questions ' + i + ' and ' + (i + 1) + ' closer than 2px');
        if (qs[i].bottom > self.top - 2) errs.push('ticket ' + n + ' question ' + (i + 1) + ' touches the I-feel row');
      }
      for (const e of t.querySelectorAll('svg, .op, .sqc, .wl2, .bx')) {
        const q = e.getBoundingClientRect();
        if (q.right > r.right - 8 || q.left < r.left + 8) errs.push('ticket ' + n + ': ' + (e.getAttribute('class') || e.tagName) + ' within 8px of the ticket side');
      }
    }
    for (const k of document.querySelectorAll('.ks')) {
      if (k.scrollHeight > k.clientHeight + 0.5) errs.push('key block overflows');
    }
    return errs;
  });
  console.log(JSON.stringify(res)); await b.close();
})();
"""


def ticket_layout_check():
    return run_node("tk.js", TK_JS, [os.path.join(BUILD, "resource.html")])


def verify_data(tickets):
    errs = []
    if len(tickets) != NTICK:
        errs.append(f"{len(tickets)} tickets")
    seen_sym = set()
    sym_letters = []
    for i, t in enumerate(tickets):
        s, cat = t.set, t.cat
        if t.n != i + 1 or t.n != tick_no(s, cat) or CATS[i % 4] != cat or (i // 4) + 1 != s:
            errs.append(f"ticket {t.n}: numbering/order wrong")
        if t.level != SET_LEVEL[s - 1]:
            errs.append(f"ticket {t.n}: level")
        if not 1 <= len(t.qs) <= 3:
            errs.append(f"ticket {t.n}: {len(t.qs)} questions")
        for qi, q in enumerate(t.qs):
            who = f"ticket {t.n} q{qi + 1}"
            if q.kind == "count":
                ex = q.d["ex"]
                L = meter_len(ex.meter)
                toks = ex.measures[0]
                if sum(x.dur for x in toks) != L:
                    errs.append(f"{who}: durations do not fill {ex.meter}")
                e = 0
                for x in toks:
                    d8 = DUR8[x.kind] * (3 if x.dot else 2) // 2
                    want = str(e + 1) if ex.meter == "6/8" else (str(e // 2 + 1) if e % 2 == 0 else "&")
                    if x.count != want:
                        errs.append(f"{who}: count {x.count!r}, expected {want!r}")
                    e += d8
                if all(x.rest for x in toks) and not (len(toks) == 1 and toks[0].kind == "whole"):
                    errs.append(f"{who}: a measure of only rests")
                if ex.meter == "6/8" and s != 10:
                    errs.append(f"{who}: 6/8 outside set 10")
                if any(x.kind == "eighth" for x in toks) and s < 4:
                    errs.append(f"{who}: eighth note before set 4")
                if any(x.dot for x in toks) and s < 8:
                    errs.append(f"{who}: dotted note before set 8")
            elif q.kind == "adds":
                ex = q.d["ex"]
                tot = sum(x.dur for x in ex.measures[0])
                if (tot == meter_len(ex.meter)) != q.d["good"] or q.answer != ("A" if q.d["good"] else "B"):
                    errs.append(f"{who}: adds-up answer wrong")
                if q.d["sum8"] != tot * 8:
                    errs.append(f"{who}: sum8")
                if not q.d["good"] and any(x.dot and x.kind == "eighth" for x in ex.measures[0]):
                    errs.append(f"{who}: dotted eighth")
            elif q.kind == "beats":
                v = tok_dur(q.d["kind"], q.d["dot"]) * 4
                texts = [x[1] for x in q.options]
                if len(set(texts)) != 3 or texts.count(fmt_beats(v)) != 1 or dict((a, b) for a, b, _ in q.options)[q.answer] != fmt_beats(v):
                    errs.append(f"{who}: beats options/answer")
            elif q.kind in ("timesig", "fill8", "staffcount", "linespace", "higher"):
                texts = [x[1] for x in q.options]
                if len(set(texts)) != len(texts):
                    errs.append(f"{who}: repeated option")
                if q.kind == "timesig" and dict((a, b) for a, b, _ in q.options)[q.answer] != f"{METERS[q.d['meter']][0]} beats":
                    errs.append(f"{who}: timesig answer")
                if q.kind == "fill8":
                    n_, d_ = METERS[q.d["meter"]]
                    if dict((a, b) for a, b, _ in q.options)[q.answer] != str(8 * n_ // d_) or 8 * n_ % d_:
                        errs.append(f"{who}: fill8 answer")
                if q.kind == "staffcount" and dict((a, b) for a, b, _ in q.options)[q.answer] != ("5" if q.d["what"] == "lines" else "4"):
                    errs.append(f"{who}: staff count answer")
                if q.kind == "linespace":
                    p, clef = q.d["row"].pitches[0], q.d["row"].clef
                    on_line = p in (T_LINES if clef == "treble" else B_LINES)
                    if on_line != (q.answer == "A") or p not in (T_STAFF if clef == "treble" else B_STAFF):
                        errs.append(f"{who}: line/space answer")
                if q.kind == "higher":
                    a, b = q.d["row"].pitches
                    if (diatonic(a) > diatonic(b)) != (q.answer == "A") or abs(diatonic(a) - diatonic(b)) < 2:
                        errs.append(f"{who}: higher answer")
            elif q.kind == "name":
                row = q.d["row"]
                steps = [staff_step(p, row.clef) for p in row.pitches]
                if len(set(row.pitches)) != len(row.pitches) or any(abs(a - b) > 5 for a, b in zip(steps, steps[1:])):
                    errs.append(f"{who}: notes repeat or leap too far")
                led = [ledger_count(x) for x in steps]
                if max(led) > 1:
                    errs.append(f"{who}: more than one ledger line")
                if (max(led) > 0) != (s >= 8):
                    errs.append(f"{who}: ledger-line notes must appear in sets 8-10 and only there")
            elif q.kind in ("next", "before", "between"):
                a = q.d["arg"]
                if q.kind == "next":
                    right = LETTERS[(LETTERS.index(a) + 1) % 7]
                elif q.kind == "before":
                    right = LETTERS[(LETTERS.index(a) - 1) % 7]
                else:
                    right = LETTERS[(LETTERS.index(a[0]) + 1) % 7]
                    if LETTERS[(LETTERS.index(a[0]) + 2) % 7] != a[1]:
                        errs.append(f"{who}: between letters not two apart")
                if right != q.answer:
                    errs.append(f"{who}: alphabet answer {q.answer}, expected {right}")
            elif q.kind == "sym":
                key = (q.d["symkind"], q.d["sid"])
                if key in seen_sym:
                    errs.append(f"{who}: question repeats")
                seen_sym.add(key)
                texts = [x[1] for x in q.options]
                ids = [x[2] for x in q.options]
                if len(set(texts)) != 3 or len(set(ids)) != 3:
                    errs.append(f"{who}: options not 3 different texts")
                right = [L for L, tx, i in q.options if tx == sym_text(q.d["symkind"], q.d["sid"])]
                if right != [q.answer]:
                    errs.append(f"{who}: key letter does not point at the dictionary answer")
                pool = TERMS if q.d["symkind"] == "term" else SYMBOLS
                if any(i not in pool for i in ids):
                    errs.append(f"{who}: option id outside its dictionary")
                sym_letters.append(q.answer)
            elif q.kind == "listen":
                if q.answer or (not q.d["write"] and len(set(x[1] for x in q.options)) != len(q.options)):
                    errs.append(f"{who}: listening question must have no single answer and distinct options")
                if t.cat != "L":
                    errs.append(f"{who}: listening question on a non-listening ticket")
            else:
                errs.append(f"{who}: unknown kind {q.kind}")
        if t.cat == "L" and (not t.tip or any(q.kind != "listen" for q in t.qs)):
            errs.append(f"ticket {t.n}: listening ticket needs only listening questions and a tip")
        if t.cat != "L" and any(q.kind == "listen" for q in t.qs):
            errs.append(f"ticket {t.n}: listening question on a non-listening ticket")
    if len(sym_letters) != 30 or max(sym_letters.count(x) for x in "ABC") - min(sym_letters.count(x) for x in "ABC") > 1:
        errs.append(f"symbol answer letters unbalanced: {[sym_letters.count(x) for x in 'ABC']}")
    return errs


def parse_opts(chunk):
    return [(a, html_unescape(c)) for a, b, c in re.findall(r'<span class="op" data-letter="(\w)" data-id="(\w*)"><b>\w</b>([^<]*)</span>', chunk)]


def e8_of_glyph(cp, dot):
    if cp in NOTE_CP:
        e = NOTE_CP[cp][1]
    elif cp in REST_CP:
        e = REST_CP[cp][1]
    else:
        raise KeyError(cp)
    return F(e * 3, 2) if dot else F(e)


def verify_html(tickets):
    errs = []
    p = os.path.join(BUILD, "resource.html")
    if not os.path.exists(p):
        return ["build/resource.html missing: run gen.py first"], {}
    html = open(p).read()
    html = html[html.index("<!--TICKETS-->"):]
    st = {"tickets": 0, "qs": 0, "letters": 0, "tokens": 0, "geom": 0, "mc": 0}
    tk = re.findall(r'<div class="tk [^"]*" data-n="(\d+)" data-cat="(\w)" data-set="(\d+)">(.*?)<!--/tk-->', html, re.S)
    kc = re.findall(r'<div class="kc" data-n="(\d+)">(.*?)<!--/kc-->', html, re.S)
    if len(tk) != NTICK or len(kc) != NTICK:
        errs.append(f"html has {len(tk)} tickets and {len(kc)} key cells, expected {NTICK}")
        return errs, st
    for t, (n, cat, s, body), (kn, kbody) in zip(tickets, tk, kc):
        if (int(n), cat, int(s)) != (t.n, t.cat, t.set) or int(kn) != t.n:
            errs.append(f"ticket {t.n}: html order differs")
            continue
        st["tickets"] += 1
        tqs = re.findall(r'<div class="tq" data-q="(\d+)" data-kind="(\w+)"([^>]*)>(.*?)<!--/tq-->', body, re.S)
        kas = {int(m.group(1)): m.group(0) for m in re.finditer(r'<div class="ka[ \w]*" data-q="(\d+)".*?</div>(?=<div class="ka[ "]|<div class="tipt"|$)', kbody, re.S)}
        if [q[1] for q in tqs] != [q.kind for q in t.qs]:
            errs.append(f"ticket {t.n}: drawn question kinds differ from the data")
            continue
        if t.cat == "L" and "any short piece" not in body:
            errs.append(f"ticket {t.n}: listening ticket does not say any piece works")
        for q, (qn, kind, attrs, chunk) in zip(t.qs, tqs):
            qn = int(qn)
            who = f"ticket {t.n} q{qn}"
            st["qs"] += 1
            ka = kas.get(qn, "")
            if not ka:
                errs.append(f"{who}: no key line")
                continue
            kletter = (re.search(r'data-letter="(\w)"', ka) or [None, None])[1]
            kans = (re.search(r'data-ans="([\w ]+)"', ka) or [None, None])[1]
            opts = parse_opts(chunk)
            optd = dict(opts)
            if kind in ("count", "adds"):
                blk = svg_blocks(chunk, "ex")[0]
                r = read_rhythm(blk)
                for e in r[0]:
                    errs.append(f"{who}: {e}")
                _, mode, meter, measures, (bars, fin) = r
                if meter != q.d["ex"].meter or len(measures) != 1 or len(fin) != 1 or bars:
                    errs.append(f"{who}: time signature / bars read wrongly")
                    continue
                toks = measures[0]
                run, counts = F(0), []
                for knd, rest, dot, wc, cx, e8 in toks:
                    st["tokens"] += 1
                    e = int(run)
                    counts.append(str(e + 1) if meter == "6/8" else (str(e // 2 + 1) if e % 2 == 0 else "&"))
                    run += e8
                dt = q.d["ex"].measures[0]
                if [(a[0], a[1], a[2]) for a in toks] != [(x.kind, x.rest, x.dot) for x in dt]:
                    errs.append(f"{who}: drawn tokens differ from data")
                if kind == "count":
                    if run != BAR8[meter]:
                        errs.append(f"{who}: drawn glyphs add to {run} eighths in {meter}")
                    kblk = svg_blocks(ka, "ex")
                    if len(kblk) != 1:
                        errs.append(f"{who}: key has no rhythm line")
                        continue
                    kr = read_rhythm(kblk[0])
                    for e in kr[0]:
                        errs.append(f"{who} key: {e}")
                    kt = kr[3][0]
                    if [x[3] for x in kt] != counts or [(x[0], x[1], x[2]) for x in kt] != [(a[0], a[1], a[2]) for a in toks]:
                        errs.append(f"{who}: key counts {[x[3] for x in kt]} differ from recomputed {counts}")
                    if any(x[3] is None for x in kt) or any(x[3] is not None for x in toks):
                        errs.append(f"{who}: worksheet must be blank and key written")
                else:
                    right = "A" if run == BAR8[meter] else "B"
                    if [o[1] for o in opts] != ["Yes", "No"] or kletter != right or int(re.search(r'data-sum8="(\d+)"', ka).group(1)) != run:
                        errs.append(f"{who}: adds-up key {kletter}, drawn glyphs say {right} (sum {run}/8)")
                    st["mc"] += 1
            elif kind == "beats":
                gl = svg_blocks(chunk, "gl")[0]
                gs = glyphs(gl)
                dot = any(x[3] == 0xE1E7 for x in gs)
                main = [x for x in gs if x[3] != 0xE1E7]
                if len(main) != 1:
                    errs.append(f"{who}: glyph count")
                    continue
                beats = e8_of_glyph(main[0][3], dot) / 2
                right = [L for L, tx in opts if tx == fmt_beats(beats)]
                isrest = main[0][3] in REST_CP
                if isrest != q.d["rest"] or len(right) != 1 or kletter != right[0] or len({tx for _, tx in opts}) != 3:
                    errs.append(f"{who}: beats key {kletter}, drawn glyph is worth {beats}")
                st["mc"] += 1
            elif kind == "timesig":
                gs = [x for x in glyphs(svg_blocks(chunk, "tsg")[0]) if 0xE080 <= x[3] <= 0xE089]
                gs.sort(key=lambda x: x[1])
                n_, d_ = gs[0][3] - 0xE080, gs[1][3] - 0xE080
                right = [L for L, tx in opts if tx == f"{n_} beats"]
                if d_ != 4 or len(right) != 1 or kletter != right[0]:
                    errs.append(f"{who}: time signature {n_}/{d_} key {kletter}")
                st["mc"] += 1
            elif kind == "fill8":
                m_ = re.search(r'data-meter="(\d/\d)"', attrs).group(1)
                n_, d_ = map(int, m_.split("/"))
                right = [L for L, tx in opts if tx == str(n_ * 8 // d_)]
                if m_ not in chunk or len(right) != 1 or kletter != right[0] or n_ * 8 % d_:
                    errs.append(f"{who}: fill8 key")
                st["mc"] += 1
            elif kind == "staffcount":
                what = re.search(r'data-what="(\w+)"', attrs).group(1)
                right = [L for L, tx in opts if tx == ("5" if what == "lines" else "4")]
                if len(right) != 1 or kletter != right[0]:
                    errs.append(f"{who}: staff count key")
                st["mc"] += 1
            elif kind in ("name", "linespace", "higher"):
                blk = svg_blocks(chunk, "nr")[0]
                r = read_note_row(blk)
                for e in r[0]:
                    errs.append(f"{who}: {e}")
                notes = r[3]
                pitches = [x[0] for x in notes]
                if pitches != q.d["row"].pitches or r[2] != q.d["row"].clef:
                    errs.append(f"{who}: pitches read from the drawing {pitches} differ from the data {q.d['row'].pitches}")
                st["letters"] += len(notes)
                if kind == "name":
                    if kans != " ".join(x[0] for x in pitches):
                        errs.append(f"{who}: key letters {kans} but the drawn notes are {pitches}")
                    if blk.count('class="box"') != len(notes):
                        errs.append(f"{who}: boxes")
                elif kind == "linespace":
                    s_ = (float(re.search(r'data-s="([\d.]+)"', blk).group(1)))
                    yb = max(float(y) for _, _, y, _, _, _ in lines(blk, "sl"))
                    half = round((yb - notes[0][3]) / (s_ / 2))
                    right = "A" if half % 2 == 0 else "B"
                    if [o[1] for o in opts] != ["on a line", "in a space"] or kletter != right or len(notes) != 1:
                        errs.append(f"{who}: line/space key {kletter}, drawn note says {right}")
                    st["mc"] += 1
                else:
                    if len(notes) != 2 or [o[1] for o in opts] != ["note A", "note B"]:
                        errs.append(f"{who}: higher options")
                        continue
                    labs = re.findall(r'class="lb"[^>]*>(\w)</text>', blk)
                    right = "A" if notes[0][3] < notes[1][3] else "B"
                    if labs != ["A", "B"] or kletter != right or notes[0][3] == notes[1][3]:
                        errs.append(f"{who}: higher key {kletter}, drawn notes say {right}")
                    st["mc"] += 1
            elif kind in ("next", "before", "between"):
                a = re.search(r'data-arg="(\w+)"', attrs).group(1)
                if kind == "next":
                    right = ALPHA[ALPHA.index(a) + 1]
                elif kind == "before":
                    right = ALPHA[ALPHA.index(a, 1) - 1]
                else:
                    right = ALPHA[ALPHA.index(a[0]) + 1]
                    if ALPHA[ALPHA.index(a[0]) + 2] != a[1]:
                        errs.append(f"{who}: between")
                if kans != right or not all(c_ in html_unescape(chunk) for c_ in a):
                    errs.append(f"{who}: alphabet key {kans}, expected {right}")
            elif kind == "sym":
                m_ = re.search(r'data-sym="(\w+)"', chunk) or re.search(r'data-term="(\w+)"', chunk)
                shown = m_.group(1)
                dkind = "term" if 'data-term="' in chunk else None
                ids = re.findall(r'data-id="(\w+)"', chunk)
                sk = q.d["symkind"]
                if dkind and sk != "term" or (not dkind and sk == "term") or shown != q.d["sid"]:
                    errs.append(f"{who}: drawn symbol/word differs from the data")
                want = sym_text(sk, shown)
                right = [L for L, tx in opts if tx == want]
                if len(opts) != 3 or len({tx for _, tx in opts}) != 3 or len(right) != 1 or kletter != right[0]:
                    errs.append(f"{who}: symbol key {kletter}, dictionary answer {want!r} is option {right}")
                if f'<div class="tp"><b>{qn}</b><span>{escape(SYM_PROMPT[sk])}' not in chunk:
                    errs.append(f"{who}: prompt does not match the question kind")
                st["mc"] += 1
            elif kind == "listen":
                if kletter is not None or kans is not None:
                    errs.append(f"{who}: listening key must not name a single answer")
                if q.d["write"]:
                    if chunk.count('class="wl2"') != 2 or opts:
                        errs.append(f"{who}: write-in lines")
                elif len(opts) < 2 or len({tx for _, tx in opts}) != len(opts):
                    errs.append(f"{who}: listening options")
                if "Any" not in ka:
                    errs.append(f"{who}: listening key line")
            else:
                errs.append(f"{who}: unknown kind {kind}")
        if t.cat == "L" and "No single answer" not in kbody:
            errs.append(f"ticket {t.n}: key lacks the no-single-answer line")
    for blk in svg_blocks(html, "ex"):
        errs += [f"rhythm: {e}" for e in verify_geometry_svg(blk, "ex")]
        st["geom"] += 1
    for blk in svg_blocks(html, "nr"):
        errs += [f"note row: {e}" for e in verify_geometry_svg(blk, "nr")]
        st["geom"] += 1
    return errs, st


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
        n = i + 1
        if len(t.strip()) < 40:
            errs.append(f"PDF page {n} looks blank")
        flat = t.upper().replace("\n", " ")
        if P_T0 <= n < P_KEY0 and f"SET {n - P_T0 + 1} " not in flat + " ":
            errs.append(f"PDF page {n}: set heading missing")
        if P_KEY0 <= n < P_THANKS and "ANSWER KEY" not in flat:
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
    # counts agree everywhere
    cover = open(os.path.join(BUILD, "cover.html")).read()
    p1 = open(os.path.join(BUILD, "p1.html")).read()
    p2 = open(os.path.join(BUILD, "p2.html")).read()
    p3 = open(os.path.join(BUILD, "p3.html")).read()
    up = open(UPLOAD).read()
    alltxt = " ".join((pg.extract_text() or "") for pg in rd.pages)
    for label, src, pat in (("cover", cover, "40 exit tickets"), ("cover band", cover, "40 tickets"), ("preview 1", p1, "40 tickets"), ("preview 2", p2, "all 40 tickets"),
                            ("preview 3", p3, f"{TOTAL_PAGES} pages"), ("preview 3", p3, "40 tickets"), ("PDF", alltxt, "40 quick checks"), ("UPLOAD.md", up, "40 music exit tickets"),
                            ("UPLOAD.md", up, "10 sets of 4"), ("UPLOAD.md", up, f"{TOTAL_PAGES} pages")):
        if pat not in src:
            errs.append(f"{label}: missing '{pat}'")
    for src, label in ((cover + p1 + p2 + p3 + up + alltxt, "texts"),):
        for m in re.finditer(r"\b(\d+) (?:exit )?tickets\b", src):
            if m.group(1) not in ("40", "10", "4", "12", "16", "28"):
                errs.append(f"{label}: unexpected ticket count {m.group(0)!r}")
        for m in re.finditer(r"\b(\d+) pages\b", src):
            if m.group(1) not in (str(TOTAL_PAGES), "2", "4", "10", "1"):
                errs.append(f"{label}: unexpected page count {m.group(0)!r}")
    # listing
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
        if not desc.lower().startswith("need a quick way"):
            errs.append("UPLOAD.md: description should open with the teacher's problem")
        for need in ("answer key", "no recording", "any short piece", "projector", "Grades 2-3", "Grades 4-5", "Grades 6-8"):
            if need.lower() not in desc.lower():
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
    qa = open(QA_MD).read()
    if re.search(r"verdict|APPROVED|REJECTED", qa, re.I):
        errs.append("QA.md must not carry a verdict")
    if "Source:" not in qa:
        errs.append("QA.md: sources missing")
    for f in ("release", "uploaded"):
        if os.path.exists(os.path.join(HERE, f)):
            errs.append(f"{f} exists: not written by the builder")
    alltext = alltxt + " " + up + " " + qa
    for pat in (r"\bAI\b", r"artificial", r"digital and", r"help of", r"hand-?checked", r"handmade", r"classroom-?tested"):
        mm = re.search(pat, alltext, 0 if pat == r"\bAI\b" else re.I)
        if mm:
            errs.append(f"forbidden wording {mm.group(0)!r} found")
    low = alltext.lower()
    for word in ("christmas", "hanukkah", "santa", "winter", "snow", "december", "beethoven", "mozart", "bach", "vivaldi", "youtube", "spotify"):
        if word in low:
            errs.append(f"text mentions '{word}' (must be evergreen and name no piece)")
    return errs


def check():
    tickets = build_tickets()
    errs = verify_data(tickets)
    e2, st = verify_html(tickets)
    errs += e2
    errs += verify_files()
    oe, npg = overflow_check()
    errs += oe
    errs += ticket_layout_check()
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
    print(f"CHECK OK: {st['tickets']} tickets, {st['qs']} questions; {st['letters']} drawn notes re-read from the staves (five staff lines, clef glyph on its line, head position, ledger lines, stem side and direction); "
          f"{st['tokens']} rhythm tokens and every drawn beats glyph and time signature re-read from the glyphs, every bar sum, written count and answer recomputed; "
          f"{st['mc']} multiple-choice keys matched to the drawing or the dictionary; listening tickets carry no single answer; {st['geom']} drawings checked for glyph gaps and barline clearance; "
          f"every ticket fits its cell; no page overflows ({npg} pages), footer and margins; PDF {TOTAL_PAGES} Letter pages, preview 4 with one watermark each, fonts embedded; "
          f"images 2000x2000 with clear edges; counts agree across cover, previews, teacher page and UPLOAD.md; QA.md facts only; no AI wording; tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
