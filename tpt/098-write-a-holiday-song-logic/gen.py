#!/usr/bin/env python3
"""Logic Pro project kit: Write an AABA Song (TpT 098): the teacher resource, the intro deck and the listing files.

    python3 gen.py            build everything into this folder (also writes UPLOAD.md)
    python3 gen.py --lowres   same, but square images at scale 1 and small page shots (self-check only; --check rejects it)
    python3 gen.py --check    verify content and layout: the form (32 bars = 4 sections of 8 bars: A A B A; section starts in bars and seconds), the tempo math for 4/4 at 96 BPM (one beat = 60 / BPM s =
                              625 ms, one eighth = 312.5 ms, one bar = 240 / BPM s = 2.5 s, 8 bars = 20 s, 32 bars = 80 s; exact fractions, an independent decimal method and hand-typed expectations at six tempos;
                              the length table; bars from seconds), the ORIGINAL 32-bar model melody typed in C major (every bar adds to 8 eighths, every pitch is in the key, range, note counts per section, A2 = A3,
                              A1 and A2 share bars 1-4) and moved to G major by -5 semitones (a second, hand-typed G major A section is compared note for note), every note of both charts in its key, the
                              chord table (triads built by stacking thirds from each key's scale: I ii iii IV V vi in C and G, Roman numerals), the four progressions (every bar's beat-1 note, and every beat-3 note,
                              is a chord tone; every note that is not a chord tone starts off beats 1 and 3), the bridge contrast numbers (register, notes a bar, opening chord, ending on V), the worksheet and
                              answer-key arithmetic, piano-roll cells per bar counted in the drawings, the form map and register drawings counted against the data, Step N references, class badges against the
                              pacing page, drawings rendered alone on a transparent ground, the hero art, files, page and slide counts, fonts, fit and overlap, dead space, footer gap, black-box padding,
                              the edges of cover.png and the previews, banned strings, tpt.json and UPLOAD.md

An ORIGINAL Hudson Beat project (dmp2.ORIGINAL = True). Students write an original 32-bar AABA tune in Logic Pro: the form (four sections of eight bars), a chord progression in C or G major with Roman numerals,
a melody built on chord tones, and a bridge that contrasts. The kit prints ONE original model tune (written for this kit; no existing song, melody or lyric is used or quoted) as a piano-roll chart that
the teacher can play and students can modify. No audio and no words ship. The shared builder is ../_dmp2_common/dmp2.py (untouched).
"""
import json
import math
import os
import re
import subprocess
import sys
from fractions import Fraction
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "_dmp2_common"))
import dmp2 as D  # noqa: E402

ORIGINAL = True
SLUG = "aaba-song-writing"
TITLE = "Write an AABA Song"
ACCENT = "#2F7FB8"          # this product's single accent: the hero's icy blue (the art's #4FA3D9, measured at about #40A0D0) in a deeper shade of the same hue, so small labels read
ACC_LIGHT = "#DCEBF6"
PRICE = "9.00"
CLASSES = 3
GRADES_TEXT = "9–12"
GRADE_SLUGS = ["9th-grade", "10th-grade", "11th-grade", "12th-grade"]
TAGS = ["Winter", "Project-based Learning", "Projects", "Activities"]     # exact entries of tpt/TAG-OPTIONS.json, none a heading
SUBJECTS = ["Music", "Music Composition", "Computer Science - Technology"]     # all in SUBJECT-OPTIONS.json, none a heading
ANSWER_KEY = None
LISTING_TITLE = "Logic Pro Songwriting Project | AABA Form, Chords, Melody | High School"
DESC_START = "Songwriting project for high school music technology:"
DESC_MUST = ["AABA", "32-bar", "96 BPM", "625", "2.5 seconds", "80 seconds", "no audio", "Roman numeral", "bridge", "original", "answer keys"]
ZIP_DIR = "AABA Song - Hudson Beat"
ZIP_DATE = (2026, 11, 29, 12, 0, 0)
TYPE = "Original Project"
PROJ_LINE = "Music Technology | <i>Write an AABA Song at 96 BPM</i> | 3 class periods"
DECK_STRAP = "A, A, B, A in 32 bars"
REFLECT_ROW = "Plan &amp; Reflection"
# split so this file never contains them (the --check scan reads every file in this folder)
BANNED_EXTRA = ["Rud" + "olph", "Fro" + "sty", "Gri" + "nch", "Santa Claus " + "Is", "Jingle Bell " + "Rock", "Feliz " + "Navidad",
                "Mari" + "ah Carey", "Spoti" + "fy", "You" + "Tube", "Home " + "Alone", "Nin" + "tendo", "Ro" + "land",
                "Star " + "Wars", "Hans " + "Zimmer", "John " + "Williams", "Harry " + "Potter", "Pix" + "ar", "Lord of the " + "Rings",
                "Winter " + "Wonderland", "Let It " + "Snow", "Sleigh " + "Ride", "X" + "mas", "Times " + "Square", "Auld " + "Lang",
                "Ak" + "ai", "Ab" + "leton", "FL " + "Studio", "Sound" + "Cloud", "Tik" + "Tok", "Spl" + "ice", "Ser" + "um", "Ama" + "zon",
                "Hallm" + "ark", "Silent " + "Night", "Deck the " + "Halls", "Jingle " + "Bells", "Hallow" + "een"]

# ================================================================ page plan (teacher pages 2-11, student pages 12-29)
PLAN = ["cover", "howto", "overview", "setup", "pacing", "tn1", "tn2", "logicref", "example", "answers", "answers2",
        "timing", "form", "chords", "chart1", "chart2", "chart3", "chart4", "melody", "write", "bridge", "mix",
        "proj1", "proj2", "proj3", "rubric", "vocab", "present", "reflect", "terms"]


def pg(k):
    return PLAN.index(k) + 1



def rnd(x, nd):
    """Round half up (a 5 rounds up) to nd decimals, on exact fractions."""
    s = Fraction(10) ** nd
    return Fraction(math.floor(Fraction(x) * s + Fraction(1, 2)), 1) / s


def dec(x, nd):
    return f"{float(rnd(x, nd)):.{nd}f}".replace("-", "−")


def exact(x):
    """An exact decimal (the denominator has only the factors 2 and 5), with no trailing zeros: 3/20 -> 0.15."""
    x = Fraction(x)
    d = x.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    assert d == 1, f"{x} is not a terminating decimal"
    return f"{float(x):.10f}".rstrip("0").rstrip(".")


def fmt(x):
    x = float(x)
    x = round(x + 1e-9, 4)
    return f"{x:.0f}" if x == int(x) else f"{x:g}"


def fs(x):
    """A fraction as text: 4/3, or 1 for a whole number."""
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def sgn(n):
    return "0" if n == 0 else (f"+{n}" if n > 0 else f"−{-n}")

def padded(body, W, H, M=10):
    """Wrap a drawing's body with M units of clear padding on all four sides (wider than the thickest outer stroke), so no edge pixel is ever inked."""
    return f'<g transform="translate({M},{M})">{body}</g>', W + 2 * M, H + 2 * M



# ================================================================ the arithmetic (4/4; exact fractions; all verified in --check)
TEMPOS = (84, 90, 96, 100, 108, 120)        # the timing table's rows
EX_BPM = 96                                 # the project's tempo
LEN_TEMPOS = (90, 96, 120)                  # the length table's three tempos
LEN_BARS = (8, 16, 24, 32)
BEATS_BAR = 4
EIGHTHS_BAR = 8                             # eight columns a bar in every piano roll
SEC_BARS = 8                                # every section is eight bars
SONG_BARS = 32
FORM = [("A", "A1", 1, 8), ("A", "A2", 9, 16), ("B", "B", 17, 24), ("A", "A3", 25, 32)]     # (label, id, first bar, last bar)
N_SEC = len(FORM)


def spb(bpm):
    """Seconds per beat (a quarter note) = 60 / BPM."""
    return Fraction(60, bpm)


def bar_len(bpm):
    """Seconds per bar of 4/4 = 4 x 60 / BPM = 240 / BPM."""
    return BEATS_BAR * spb(bpm)


def eighth_len(bpm):
    """Seconds per eighth note = 30 / BPM."""
    return Fraction(30, bpm)


def bar_start(bpm, bar):
    """Seconds from the start of the song to the start of bar `bar` (bar 1 = 0)."""
    return (bar - 1) * bar_len(bpm)


def ms(x):
    """Seconds as a Fraction -> milliseconds as a Fraction."""
    return Fraction(x) * 1000


def bars_in(seconds, bpm):
    """Bars that fit in `seconds` at `bpm` = seconds x BPM / 240."""
    return Fraction(seconds) * bpm / 240


# ================================================================ pitches
NOTE_VALUES = (1, 2, 3, 4, 6, 8)             # lengths in eighth notes: 1 eighth, 2 quarter, 3 dotted quarter, 4 half, 6 dotted half, 8 whole
LEN_NAMES = {1: "e", 2: "q", 3: "dq", 4: "h", 6: "dh", 8: "w"}
LEN_WORDS = {1: "eighth", 2: "quarter", 3: "dotted quarter", 4: "half", 6: "dotted half", 8: "whole"}
_PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
BLACK_PC = {1, 3, 6, 8, 10}


def midi(p):
    acc = 0 if len(p) == 2 else (1 if p[1] == "#" else -1)
    return 12 * (int(p[-1]) + 1) + _PC[p[0]] + acc


def pname(m):
    return NAMES[m % 12] + str(m // 12 - 1)


KEYS = ("C", "G")
KEY_NAMES = {"C": "C major", "G": "G major"}
TONIC_PC = {"C": 0, "G": 7}
MAJOR_STEPS = (2, 2, 1, 2, 2, 2, 1)
SCALE_NAMES = {"C": ["C", "D", "E", "F", "G", "A", "B"], "G": ["G", "A", "B", "C", "D", "E", "F#"]}
KEY_SHIFT = {"C": 0, "G": -5}                # G major is C major moved down 5 semitones (a perfect fourth)


def scale_pcs(key):
    out, pc = [], TONIC_PC[key]
    for s in MAJOR_STEPS:
        out.append(pc % 12)
        pc += s
    return out


# ================================================================ the ORIGINAL model tune (written for this kit): 32 bars of 4/4, eight eighth-note columns a bar. Each note: (pitch, length in eighths).
SEC_A1 = [
    [('E4', 2), ('G4', 2), ('C5', 3), ('B4', 1)],
    [('A4', 3), ('G4', 1), ('E4', 4)],
    [('F4', 2), ('A4', 2), ('C5', 2), ('A4', 2)],
    [('D5', 3), ('B4', 1), ('G4', 4)],
    [('E4', 2), ('G4', 2), ('C5', 3), ('D5', 1)],
    [('A4', 3), ('G4', 1), ('E4', 2), ('C5', 2)],
    [('D5', 2), ('C5', 2), ('A4', 4)],
    [('G4', 2), ('B4', 2), ('D5', 4)],
]
SEC_A2 = SEC_A1[:4] + [
    [('E4', 2), ('G4', 2), ('C5', 4)],
    [('F4', 2), ('A4', 2), ('C5', 3), ('A4', 1)],
    [('D5', 3), ('B4', 1), ('G4', 2), ('B4', 2)],
    [('C5', 8)],
]
SEC_B = [
    [('A4', 2), ('C5', 2), ('F5', 4)],
    [('F5', 3), ('E5', 1), ('C5', 4)],
    [('G5', 2), ('E5', 2), ('B4', 4)],
    [('E5', 3), ('D5', 1), ('C5', 4)],
    [('F5', 2), ('D5', 2), ('A4', 4)],
    [('A4', 3), ('D5', 1), ('F5', 4)],
    [('G5', 4), ('D5', 2), ('B4', 2)],
    [('D5', 4), ('B4', 4)],
]
SEC_A3 = [list(b) for b in SEC_A2]           # the last A is the second A again (copy the region)
SECTIONS_C = {"A1": SEC_A1, "A2": SEC_A2, "B": SEC_B, "A3": SEC_A3}
SEC_IDS = [f[1] for f in FORM]
CHART_C = [bar for sid in SEC_IDS for bar in SECTIONS_C[sid]]


def transpose_pitch(p, semis):
    return pname(midi(p) + semis)


def transpose_chart(chart, semis):
    return [[(transpose_pitch(p, semis), d) for p, d in bar] for bar in chart]


CHART_G = transpose_chart(CHART_C, KEY_SHIFT["G"])
CHARTS = {"C": CHART_C, "G": CHART_G}
# an independent, hand-typed G major version of the A1 section (typed from the C chart by moving each note down five semitones, not by running the function above)
TYPED_G_A1 = [
    [('B3', 2), ('D4', 2), ('G4', 3), ('F#4', 1)],
    [('E4', 3), ('D4', 1), ('B3', 4)],
    [('C4', 2), ('E4', 2), ('G4', 2), ('E4', 2)],
    [('A4', 3), ('F#4', 1), ('D4', 4)],
    [('B3', 2), ('D4', 2), ('G4', 3), ('A4', 1)],
    [('E4', 3), ('D4', 1), ('B3', 2), ('G4', 2)],
    [('A4', 2), ('G4', 2), ('E4', 4)],
    [('D4', 2), ('F#4', 2), ('A4', 4)],
]


def chart_notes(chart):
    """[(pitch, start, length)] over the 32 bars, in eighths from the start of bar 1."""
    out, t = [], 0
    for bar in chart:
        for p, d in bar:
            out.append((p, t, d))
            t += d
    return out


def sec_bars(chart, sid):
    a, b = [(x, y) for _, i, x, y in FORM if i == sid][0]
    return chart[a - 1:b]


def note_count(chart=None, sid=None):
    ch = CHART_C if chart is None else chart
    if sid:
        ch = sec_bars(ch, sid)
    return sum(len(b) for b in ch)


def bar_text(bar):
    return " · ".join(f"{p} {LEN_NAMES[d]}" for p, d in bar)


def first_note(chart, bar):
    return chart[bar - 1][0][0]


def beat3_note(chart, bar):
    """The note that STARTS on beat 3 (eighth column 4) of bar `bar`, or None when a longer note is held across it."""
    t = 0
    for p, d in chart[bar - 1]:
        if t == 4:
            return p
        t += d
    return None


# ================================================================ chords: triads built by stacking thirds from each key's scale; Roman numerals
DEG = {"I": 0, "ii": 1, "iii": 2, "IV": 3, "V": 4, "vi": 5}
ROMANS = ["I", "ii", "iii", "IV", "V", "vi"]
PROG = {"A1": ["I", "vi", "IV", "V", "I", "vi", "ii", "V"],
        "A2": ["I", "vi", "IV", "V", "I", "IV", "V", "I"],
        "B": ["IV", "IV", "iii", "vi", "ii", "ii", "V", "V"]}
PROG["A3"] = list(PROG["A2"])
CHORDS = [r for sid in SEC_IDS for r in PROG[sid]]          # one chord a bar, 32 romans
# phrase templates (four bars each) students can choose from; "open" ends on V, "close" ends on I
PHRASES = [("P1", "Opens the A section (the model)", ["I", "vi", "IV", "V"]), ("P2", "Opens the A section", ["I", "V", "vi", "IV"]),
           ("P3", "Opens the A section, minor feel", ["vi", "IV", "I", "V"]),
           ("Q1", "Bars 5-8 of the first A: open", ["I", "vi", "ii", "V"]), ("Q2", "Bars 5-8 of the first A: open", ["I", "IV", "ii", "V"]),
           ("R1", "Bars 5-8 of the 2nd and 3rd A: close (the model)", ["I", "IV", "V", "I"]), ("R2", "Bars 5-8 of the 2nd and 3rd A: close", ["IV", "ii", "V", "I"])]
BRIDGES = [("B1", "Starts on IV, passes through iii (the model)", PROG["B"]), ("B2", "Starts on the minor chord vi", ["vi", "vi", "IV", "IV", "ii", "ii", "V", "V"]),
           ("B3", "Starts on IV and moves on every bar", ["IV", "V", "iii", "vi", "ii", "V", "V", "V"])]
TRIAD_STEPS = (0, 2, 4)                       # scale degrees stacked: root, third, fifth


def triad_pcs(key, roman):
    sc, d = scale_pcs(key), DEG[roman]
    return [sc[(d + s) % 7] for s in TRIAD_STEPS]


def triad_letters(key, roman):
    sc, d = SCALE_NAMES[key], DEG[roman]
    return [sc[(d + s) % 7] for s in TRIAD_STEPS]


def triad_quality(key, roman):
    p = triad_pcs(key, roman)
    a, b = (p[1] - p[0]) % 12, (p[2] - p[1]) % 12
    return {(4, 3): "major", (3, 4): "minor", (3, 3): "diminished"}[(a, b)]


def chord_name(key, roman):
    return triad_letters(key, roman)[0] + {"major": "", "minor": "m", "diminished": "dim"}[triad_quality(key, roman)]


def roman_case_ok(key, roman):
    """A Roman numeral is upper case for a major chord and lower case for a minor one."""
    return (triad_quality(key, roman) == "major") == roman.isupper()


def pc_of(p):
    return midi(p) % 12


def bar_roman(bar):
    return CHORDS[bar - 1]


def passing_notes(chart, key, bar):
    """(pitch, start) of the notes of the bar that are not tones of the bar's chord."""
    out, t = [], 0
    ps = triad_pcs(key, bar_roman(bar))
    for p, d in chart[bar - 1]:
        if pc_of(p) not in ps:
            out.append((p, t))
        t += d
    return out


def all_passing(chart, key):
    return [(b, p, t) for b in range(1, SONG_BARS + 1) for p, t in passing_notes(chart, key, b)]


def sec_stats(chart, sid):
    ch = sec_bars(chart, sid)
    ms_ = [midi(p) for bar in ch for p, _ in bar]
    highs = [max(midi(p) for p, _ in bar) for bar in ch]
    return dict(notes=len(ms_), low=min(ms_), high=max(ms_), mean_high=Fraction(sum(highs), len(highs)), per_bar=Fraction(len(ms_), len(ch)))


def bar_highs(chart):
    return [max(midi(p) for p, _ in bar) for bar in chart]


# ================================================================ worksheets (every answer is computed; the answer pages print them)
RHYTHMS = [[2, 2, 2, 2], [3, 1, 2, 2], [2, 2, 3, 1], [3, 1, 4], [4, 4], [2, 2, 4], [8]]          # bar rhythms (eighths) the write page offers: each adds to 8
RHYTHM_TRY = [[2, 2, 3, 1], [3, 1, 2, 3], [4, 2, 2], [2, 2, 2, 1]]                              # the write page's "does it add up?" worksheet
TRY_TIMING = [("one bar at 120 BPM (seconds)", lambda: bar_len(120)), ("32 bars at 120 BPM (seconds)", lambda: SONG_BARS * bar_len(120)),
              ("24 bars at 96 BPM (seconds)", lambda: 24 * bar_len(96))]
TRY_BARS = [(40, 120), (60, 96)]               # (seconds, BPM): how many bars?
TRANS_TRY = ["E4", "G4", "C5", "B4", "A4", "F4"]                      # moved from C major to G major
CHORD_TRY = ["I", "ii", "iii", "IV", "V", "vi"]                       # stacked in G major


# ================================================================ the project text (original; students read these pages)
THEME = ("A holiday song can be about anything a class shares at the end of the year: snow, lights, a long night, a table full of people, a new beginning. "
         "Students pick a mood and a title of their own and write the music; there are no words to copy and no existing song to rework, so the tune is theirs.")
BUILD_NOTE = ("The skills here are the ones every songwriter uses: a form that is planned, a tempo that is worked out, chords with numbers that move to any key, a melody built on chord tones, "
              "and a bridge that gives the song a place to go. They carry over to film cues, game music and pop writing.")
KEY_NOTE = ("The model tune is printed in two keys: C major, which has no sharps or flats and is easy to read in the Piano Roll, and G major, which has one sharp (F#). "
            "G major is C major moved down 5 semitones, so every note and every chord moves by the same amount. Students may write in either key.")
MODEL_NOTE = ("The model tune was written for this kit. It is an example to play, take apart and change, not a template to copy: students write their own A section and their own bridge. "
              "It was not taken from any existing song, and no words are included.")
OVERVIEW = ("Write an original 32-bar song in Logic Pro in AABA form: four sections of eight bars, in which the A section comes back after a contrasting bridge. Students work out a tempo of 96 BPM with timing math, "
            "plan the form on a map, choose chord progressions in C major or G major with Roman numerals, learn a model melody from a note chart, write an A section on chord tones, write a bridge that contrasts, "
            "and put the four sections together into 32 bars. Nobody needs to read notation: the chart is a piano-roll picture with note names.")
GOALS = ["Plan a song with timing math: one beat = 60 ÷ BPM seconds (625 ms at 96 BPM), one bar = 240 ÷ BPM seconds (2.5 s) and 32 bars = 7680 ÷ BPM seconds (80 s)",
         "Explain AABA form (four 8-bar sections) and draw it on a form map with section starts in bars and seconds",
         "Build chord progressions with Roman numerals in C major and G major, and write a melody whose strong beats are chord tones",
         "Write a bridge that contrasts with the A section, then put 32 bars together in Logic Pro and mix them"]
VOCAB = [("Form", "The plan of a song: which sections it has, how long each one is and in what order they come"),
         ("AABA", "A 32-bar song form: a section of 8 bars, the same section again, a contrasting bridge, and the first section once more"),
         ("Bridge", "The B section of AABA: eight bars that contrast with the A section, often with new chords and a higher melody, then lead back to A"),
         ("Chord progression", "A series of chords, one after another, that supports a melody"),
         ("Roman numeral", "A chord named by its place in the scale: I is built on the first note, V on the fifth; upper case is major, lower case is minor"),
         ("Chord tone", "A melody note that is one of the notes of the chord sounding under it"),
         ("Transposition", "Moving every note and chord of a piece up or down by the same interval, which changes the key but not the tune"),
         ("Tempo (BPM)", "How fast the beat goes, in beats per minute: a tempo of 96 BPM has 96 beats every minute")]
REQS = ["Choose 96 BPM (or another tempo from 84 to 120) and fill in the timing page: one bar = 240 ÷ BPM s (page @TIMING)",
        "Draw the AABA form map with the four sections, their bars and their start times in seconds (page @FORM)",
        "Choose C major or G major and pick chord progressions for the A section and the bridge from the Roman numeral templates (page @CHORDS)",
        "Learn the model tune from the note chart, enter part of it in Logic Pro and find the chord tones (pages @CHART1–@CHART4 and @MELODY)",
        "Write your own 8-bar A section on chord tones, with every bar adding to 8 eighth notes (page @WRITE)",
        "Write a bridge that contrasts, put A A B A together in Logic Pro, mix and check the list (pages @BRIDGE and @MIX)",
        "Present your song and reflect on your choices (pages @PRESENT and @REFLECT)"]
FILE_NAME = "“Your Name – AABA Song”"
STEP_NAMES = ["Plan the tempo and form", "Choose the key and chords", "Learn the model tune", "Write the A section", "Write the bridge", "Put it together and mix", "Present &amp; get feedback"]
STEPS = ["<b>Plan the tempo and form</b> — Use the timing page (page @TIMING) to work out how long a beat, a bar and 32 bars last at 96 BPM, then draw the form map (page @FORM)",
         "<b>Choose the key and chords</b> — Pick C major or G major and choose chord progressions with Roman numerals for your A section and bridge (page @CHORDS; quick reference: page @LOGICREF)",
         "<b>Learn the model tune</b> — Read the note chart (pages @CHART1–@CHART4), enter a few bars in the Piano Roll and find the chord tones on beats 1 and 3 (page @MELODY)",
         "<b>Write the A section</b> — Write eight bars on chord tones, with rhythms that add to 8 eighth notes a bar, then give the second A a closing ending (page @WRITE)",
         "<b>Write the bridge</b> — Write eight bars that contrast with the A section: new chords, a higher melody and a different rhythm, ending on V (page @BRIDGE)",
         "<b>Put it together and mix</b> — Copy the A section to bars 1, 9 and 25, put the bridge at bar 17, mix with the checklist and bounce 32 bars (page @MIX)",
         "<b>Present &amp; get feedback</b> — Write three questions you want classmates to answer about your song. Play it, point out where each section starts and what makes the bridge different, "
         "and answer at least 2 of each classmate’s questions. Then reflect (page @REFLECT)."]
TIPS = ["Work out the tempo first: the length of a bar tells you how long every section and the whole song will be.",
        "Write the notes that fall on beat 1 first, from the chord’s three notes. Then fill in the notes in between.",
        "Play each section on its own before you copy it. If the bridge feels like more of the same, raise the melody or change the chords.",
        "Save a new version of your project at the end of each class, so you can always go back."]
CHECK = ["Bounced .mp3 or .wav of your song, 32 bars long",
         "Zipped .logicx project file handed in",
         f"Files named correctly: {FILE_NAME}",
         "Timing page, form map, chord choices and the written A section and bridge handed in",
         "Rubric self-score done (page @RUBRIC)",
         "I can say my tempo, how long my song lasts and where each section starts"]
RUBRIC_NOTE = "Each category is scored 1–5. Score yourself first; the final grade is the average of your score and your teacher’s."
LEVELS = [1, 2, 3, 4, 5]
RUBRIC = [
    ("Form & Timing", ["No tempo or form", "A tempo is chosen but the timing math or the form is missing or wrong", "Tempo set at about 96 BPM and a form map with some correct bars or times",
                       "Correct timing values and a form map of four 8-bar sections with correct start times", "All timing correct, plus a form map and a bounce of exactly 32 bars that match"]),
    ("Chords & Key", ["No chords", "Chords play but they stay in no clear key", "A progression in one key with some wrong or missing bars",
                      "Roman numeral chords in C or G major, one a bar, with names that match the key", "Chords that change in the second A and the bridge, every one correct in the key"]),
    ("Melody", ["No melody", "A melody that does not fit the chords or the bar length", "An 8-bar A section with some bars that do not add to 8 eighths or miss chord tones",
                "An original A section: every bar adds to 8 eighths, with a chord tone on beat 1", "Chord tones on beats 1 and 3, a clear idea that returns and a closing ending in the second A"]),
    ("Bridge & Contrast", ["No bridge", "A bridge that sounds like the A section", "A bridge with one contrast, such as new chords or a higher melody",
                           "A bridge with new chords, a higher melody or a different rhythm, ending on V", "Two or more contrasts, and a return to A that feels earned"]),
    ("Plan & Reflection", ["Plans, presentation or reflection missing", "Thin plan; little to say about choices", "Plan and reflection complete, with basic detail",
                           "Correct timing, chords and form map; thoughtful reflection", "Insightful reflection and a polished presentation"]),
]
RUBRIC_TOTAL = 25
RUBRIC_SHORT = ["Correct timing and a 32-bar AABA form",
                "Roman numeral chords correct in the key",
                "An original A section on chord tones",
                "A bridge that contrasts and leads back",
                "Insightful reflection and a polished presentation"]
RUBRIC_SLIDE_LINE = "Scored 1–5 · final grade = average of your score and mine, out of 25"
RUBRIC_ROW_PITCH = 0.86
RUBRIC_LINE_Y = 6.3

TN_REINFORCES = ("Teaches how a song is built and why it holds together. Students work out a tempo with arithmetic, plan an AABA form, choose Roman numeral chords in two keys, write a melody on chord tones "
                 "and a bridge that contrasts, and put 32 bars together in Logic Pro.")
STRUGGLES = ["The song feels too short or too long: check the project tempo and the number of bars, then compare with the timing page (page @TIMING). At 96 BPM, 32 bars should last 80 seconds.",
             "A melody note sounds wrong against its chord: check the chord’s three notes (page @CHORDS) and make beat 1 a chord tone; notes between the beats can be anything in the key (page @MELODY).",
             "The melody is stuck on a few notes: use the rhythm patterns and the note-choosing steps (page @WRITE) and move by step, then by a skip, so the line has a shape.",
             "The bridge sounds like more A: change at least two things at once, the chords, the register or the rhythm, and end on V so the return of A feels like arriving home (page @BRIDGE)."]
VAR_EASY = ("Keep one key (C major), use the model A section as written and change only its last bar and the notes of the bridge, or write the A section on beat-1 chord tones only "
            "and let the Piano Roll’s grid do the rest (page " + str(pg("write")) + ").")
VAR_HARD = ("Write a second bridge from a different template and compare the two (page " + str(pg("bridge")) + "). Or move the finished song to G major by transposition and check every note against the key. "
            "Students who want words may add their own original, secular words; none are supplied.")
RESOURCES = [("Timing page (page @TIMING)",
              "Milliseconds per beat and per eighth note and seconds per bar at six tempos, the length of 8, 16, 24 and 32 bars at three tempos, and the way back from seconds to bars."),
             ("Form map and chords (pages @FORM and @CHORDS)",
              "The AABA form lesson, a form map with bars and times, a worksheet, a chord table in C and G with Roman numerals, and chord templates for the A section and the bridge."),
             ("The model tune (pages @CHART1–@CHART4 and @MELODY)",
              "A piano-roll chart of all 32 bars in C major, a table of every bar in two keys, a transposition worksheet and a study of how the tune is built."),
             ("Writing pages (pages @WRITE and @BRIDGE)",
              "Rhythm patterns that add to 8 eighths, a bar-by-bar planning table for the A section, and a bridge page with contrast tools and templates."),
             ("Answer keys, worked example and checklist (pages @EXAMPLE–@ANSWERS2 and @MIX)",
              "Every worksheet answer, computed; a model plan at 96 BPM; a mix and bounce checklist. A model, not a template.")]
TN_NOTE = ("A good listening day: play each song and ask the class two questions. Where did the bridge start, and what changed? "
           "Could you tell the A sections were the same song coming back? This kit includes no recordings and names no existing songs.")
GRADING = ["The rubric: five categories, each scored 1–5, /25 (page @RUBRIC). Students score themselves first; the final grade is the "
           "average of their score and yours.",
           "Form & Timing (rubric row 1): check the timing page and the form map, and play the bounce to see that it lasts 32 bars (pages @TIMING and @FORM).",
           "Chords & Key (rubric row 2): check the chord names against the key and the Roman numerals (page @CHORDS and the answer keys, pages @ANSWERS and @ANSWERS2).",
           "Melody (rubric row 3): count the eighth notes in each bar and check each beat-1 note against its chord (pages @WRITE and @ANSWERS2).",
           "Bridge & Contrast (rubric row 4): listen for the change at bar 17 and ask which two things changed (page @BRIDGE).",
           "Plan & Reflection (rubric row 5): the timing page, the feedback questions and the Reflection page (page @REFLECT) are the evidence."]
PACING = [
    {"n": 1, "owner": "Hear the idea, learn the AABA form, work out the tempo and choose the chords.",
     "do": "Slides 1–7: the think-and-share, the project, the three classes, the AABA form, the timing math and chords with numbers. Hand out the timing page, the form page and the chord page. "
           "Before they leave, students have a tempo, a form map and a chord progression chosen.",
     "slides": (1, 7), "pages": ["timing", "form", "chords", "proj1", "proj2", "proj3", "vocab"],
     "deck": "AABA form · tempo math · chords with numbers"},
    {"n": 2, "owner": "Read the model tune, enter it, find the chord tones, move it to G major and write the A section.",
     "do": "Slides 8–12: the tune on a piano roll, chord tones on strong beats, entering the tune in Logic, moving to another key and writing your A section. Play the model tune, then ask where beat 1 lands on the chord. "
           "Walk the room with one question: which notes of your chord can go on beat 1?",
     "slides": (8, 12), "pages": ["chart1", "chart2", "chart3", "chart4", "melody", "write", "present"], "deck": "The model tune · chord tones · a new key · your A section"},
    {"n": 3, "owner": "Write the bridge, put A A B A together, mix, bounce, present and reflect.",
     "do": "Slides 13–18: how a bridge contrasts, bridge tools, putting 32 bars together in Logic, what to turn in, the rubric and presentation day. Students finish the A section, write the bridge, copy and arrange, mix, bounce and present.",
     "slides": (13, 18), "pages": ["write", "bridge", "mix", "rubric", "present", "reflect"], "deck": "The bridge · put it together · mix · presentations"},
]
PACING_EXTRA = (
    '<div class="cols" style="margin-top:4pt;gap:14pt"><div class="box acc-b"><span class="k">The one thing to do on Class 1</span>'
    '<p style="margin:0;font-size:10.6pt">Make sure every student leaves with a tempo, a form map and a chord progression chosen from the templates, so that Class 2 '
    'is all melody. Play the first eight bars of the model tune on a plain piano sound before they go.</p></div>'
    '<div class="box"><span class="k">With two or four periods</span><p style="margin:0;font-size:10.6pt"><b>Two classes:</b> Class 1 is the tempo, the form and the chords; '
    'Class 2 is the A section, the bridge, the mix and short presentations. <b>Four classes:</b> keep Classes 1 and 2, then spend Class 3 on the bridge and Class 4 '
    'on the mix, presentations and reflection.</p></div></div>')
PACING_SIZE = 10.6
TN2_SIZE = 9.6

SONG_NOTE = ("No audio, recordings or words are included, and no existing song, artist or album is named. Students make every "
             "sound themselves. The model tune is the only music printed: it is original and was written for this kit.")
VOICE_NOTE = ("Students write their OWN song. They do not copy a song they know or the model tune, and they do not sample recordings, videos or games. The model tune is there to learn from: "
              "if a student changes it, the result is still built on the model, so the rubric rewards the student’s own A section and bridge.")
CREDITS = ["The timing page, the form map, the chord tables, the note charts, the model tune, the worksheets, the answer keys, the checklists and the worked example: original work, Hudson Beat. "
           "No existing melody, chord chart, lyric or published edition is used or quoted.",
           "The cover illustration was made with digital and AI tools. No audio, video, album art, screenshots, presets, templates, links or "
           "chart data from other sources are included. No student work is included."]
LOGIC_INTRO = ("Where to find the tools a songwriting project is likely to use. Demonstrate what your class needs on Classes 1 and 2 and then "
               "let students work. Names are from current Logic Pro versions; labels move between versions, so check yours.")
LOGIC_REF = [("Project and tempo", "File › New…, then a Software Instrument track. Set the project tempo in the control bar to 96 BPM (or your tempo) and keep the time signature at 4/4. "
              "Time one bar against a clock: at 96 BPM it should last 2.5 s, and four beats at 625 ms each. If your version shows a metronome, turn it on while students play."),
             ("Enter the tune", "Select the region and look for the Piano Roll (a tab or button in the editor area). Draw the notes from the chart on pages " + str(pg("chart1")) + "–" + str(pg("chart4")) + ". "
              "The chart’s grid is eighth notes, eight columns a bar: look for a Division or Snap setting (if your version has one) and choose 1/8 note. Logic’s middle C is named C3 by default, so subtract one from the octave numbers on the chart."),
             ("Chords", "Play a piano or pad sound on one chord a bar from the chord table (page " + str(pg("chords")) + "), or draw the chord’s three notes in the Piano Roll. "
              "To see the chords written out, look for a Chord Track in the global tracks (if your version has it) and type each bar’s chord name there."),
             ("Mark the form", "Name the four sections A, A, B and A: look for the Marker or Arrangement track in the global tracks (if your version has one) and add a marker at bars 1, 9, 17 and 25. "
              "If not, name each region A1, A2, B or A3 by hand."),
             ("Copy a section", "Select the region and copy it to bar 9 or bar 25 (hold Option while dragging, or use Command-C and Command-V, as in most Mac software). "
              "Edit the copy instead of retyping it: the second A shares bars 1–4 with the first A, then gets its closing ending."),
             ("Move to another key", "Look for a Transpose setting in the region’s settings (if your version has it) and set −5 to move a C major region to G major, or select the notes in the Piano Roll and move them down 5 semitones. "
              "Then check the result against the chart on page " + str(pg("chart3")) + "."),
             ("Backing parts", "Add Software Instrument tracks for the chords and a bass: the chord on beat 1 of each bar and its root on the bass. Session Players, such as Drummer and Bass Player (if your version has them), "
              "can play along with a chord progression. Keep every part inside the 32 bars."),
             ("Mixer and bounce", "Open the Mixer (the key command is X by default, if your version has it) and set levels and pan. Keep the master peak below 0 dBFS with room to spare. Then File › Bounce › Project or Section (Command-B), MP3 or WAV, "
              "from bar 1 to the end of bar 32: at 96 BPM that is 80 seconds (page " + str(pg("timing")) + "). In Finder, Control-click the .logicx and choose Compress.")]
PRESENT_CHECK = [f"Files named {FILE_NAME}; the .mp3 or .wav and the zipped .logicx handed in",
                 "Reflection page done (page @REFLECT)", "Three questions for classmates written",
                 "Rubric self-score done (page @RUBRIC)"]
VOCAB_PROMPT = "Where it shows up in my song:"
TN1_EXTRA = (
    '<div class="box acc-b" style="margin-top:4pt"><span class="k">Where this kit helps with each struggle</span><ul style="margin:0">'
    '<li style="font-size:12.8pt;margin-bottom:3pt">A song of the wrong length: the timing page (page @TIMING) gives the length of a beat, a bar and 32 bars at six tempos, and the quick reference (page @LOGICREF) says what to check.</li>'
    '<li style="font-size:12.8pt;margin-bottom:3pt">A wrong note: the chord table and the study of the model tune (pages @CHORDS and @MELODY) show which notes belong to each chord.</li>'
    '<li style="font-size:12.8pt;margin-bottom:3pt">A melody with no shape: the writing page (page @WRITE) gives rhythm patterns and a bar-by-bar plan.</li>'
    '<li style="font-size:12.8pt;margin-bottom:0">A bridge that sounds like A: the bridge page (page @BRIDGE) shows the contrast tools, and the worked example (page @EXAMPLE) shows a full set of choices.</li></ul></div>')
TN1_SIZE = 12.8
PROJ_SIZE = 10.9
VOCAB_GAP = 5
LOGIC_SIZE = 10.2
PROJ1_EXTRA = ""
RUBRIC_EXTRA = ""

# ================================================================ the worked example: an invented plan at 96 BPM (the model tune)
EX_BAR_S = bar_len(EX_BPM)                  # 2.5 s
EX_WEAK = "I will write a happy song with a piano and a beat, and it will sound like a holiday."
EX_QUESTIONS = ["Could you tell where the bridge started?",
                "Which two things changed in the bridge?",
                "Did the last A feel like coming home?"]


# ---- numbers the text quotes, all computed from the data above
STATS = {sid: sec_stats(CHART_C, sid) for sid in SEC_IDS}
N_NOTES = note_count()                                                       # all 32 bars
N_G = note_count(CHART_G)
HIGHS = bar_highs(CHART_C)
LOW_C, HIGH_C = min(midi(p) for p, _, _ in chart_notes(CHART_C)), max(midi(p) for p, _, _ in chart_notes(CHART_C))
LOW_G, HIGH_G = min(midi(p) for p, _, _ in chart_notes(CHART_G)), max(midi(p) for p, _, _ in chart_notes(CHART_G))
B3_NOTES = [(b, beat3_note(CHART_C, b)) for b in range(1, SONG_BARS + 1) if beat3_note(CHART_C, b)]
B3_CT = [b for b, p in B3_NOTES if pc_of(p) in triad_pcs("C", bar_roman(b))]
PASS_C = all_passing(CHART_C, "C")
PASS_WORD = {11: "eleven"}[len(PASS_C)]
PASS_WORD = {11: "eleven"}[len(PASS_C)]
ROMAN_COUNT = {r: CHORDS.count(r) for r in ROMANS}
BRIDGE_LIFT = STATS["B"]["mean_high"] - STATS["A1"]["mean_high"]             # semitones higher, on average, than the first A
EX_STRONG = (f"My song is in 4/4 at {EX_BPM} BPM in C major, in AABA form. One beat lasts 60 ÷ {EX_BPM} = 0.625 seconds, one bar lasts 240 ÷ {EX_BPM} = 2.5 seconds and 32 bars last {exact(SONG_BARS * EX_BAR_S)} seconds. "
             f"The sections are A in bars 1 to 8, A in bars 9 to 16, B in bars 17 to 24 and A in bars 25 to 32, which start at 0, 20, 40 and 60 seconds. "
             f"The A section uses I vi IV V and then I vi ii V, which are C, Am, F, G, C, Am, Dm and G, one chord a bar; the second A ends with I IV V I. "
             f"The bridge starts on IV, passes through iii and ends on V. The melody has {N_NOTES} notes, with a chord tone on beat 1 of all 32 bars. "
             f"The bridge reaches G5, higher than the A section’s top note of D5, and it has {STATS['B']['notes']} notes against the first A’s {STATS['A1']['notes']}, so it moves more slowly.")


# ================================================================ drawings (all in code, labels logged for the fit check)
def roll_body(notes, nsteps, bar_len_, beat, lo, hi, W=1100, row_h=24, first_bar=0, chords=None, name="roll", key_w=80, head=30, fs_note=None):
    """A piano roll: rows are pitches lo..hi (MIDI numbers, black-key rows gray), columns are eighth notes, bars in bold, beats in gray.
    notes = [(pitch name, start, length)]; chords = [(start, length, name)]. Returns (svg body, w, h)."""
    cw = (W - key_w - 4) / nsteps
    rows = hi - lo + 1
    gh = rows * row_h
    x0 = key_w
    out = []
    for r in range(rows):
        m = hi - r
        y = head + r * row_h
        black = m % 12 in BLACK_PC
        out.append(f'<rect x="{x0}" y="{y}" width="{nsteps * cw:.1f}" height="{row_h}" fill="{"#e3e3e3" if black else "#fff"}" stroke="#bdbdbd" stroke-width="0.6"/>')
        out.append(f'<rect x="0" y="{y}" width="{key_w}" height="{row_h}" fill="#fff" stroke="#000" stroke-width="1"/>')
        nm = pname(m)
        fsz = min(15, row_h - 5)
        if black:
            out.append(f'<rect x="0" y="{y + 1}" width="{key_w * 0.5:.1f}" height="{row_h - 2}" fill="#000"/>')
        elif row_h >= 14:
            out.append(D.t_(key_w - 8, y + row_h / 2 + fsz * .35, nm, fsz, 500, anchor="end", fill_=ACCENT if m % 12 == 0 else "#000"))
            D.lab(name + " keys", nm, fsz, key_w - 14)
    for s in range(nsteps + 1):
        x = x0 + s * cw
        if s % bar_len_ == 0:
            out.append(f'<line x1="{x:.1f}" y1="{head - 4}" x2="{x:.1f}" y2="{head + gh}" stroke="#000" stroke-width="3"/>')
        elif s % beat == 0:
            out.append(f'<line x1="{x:.1f}" y1="{head}" x2="{x:.1f}" y2="{head + gh}" stroke="#7a7a7a" stroke-width="1.1"/>')
        else:
            out.append(f'<line x1="{x:.1f}" y1="{head}" x2="{x:.1f}" y2="{head + gh}" stroke="#c4c4c4" stroke-width=".8"/>')
    for b in range(nsteps // bar_len_):
        lbl = str(first_bar + b)
        out.append(D.t_(x0 + (b + .5) * bar_len_ * cw, head - 9, lbl, 18, 700))
        D.lab(name + " bars", lbl, 18, bar_len_ * cw - 6)
    fs = fs_note or min(row_h - 9, 16)
    for p, s, d in notes:
        r = hi - midi(p)
        assert 0 <= r < rows, (p, lo, hi)
        x, y, w, h = x0 + s * cw + 1.2, head + r * row_h + 2.5, d * cw - 2.4, row_h - 5
        out.append(f'<rect class="note" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="4" fill="#000"/>')
        txt = p[:-1]
        if fs >= 9 and w >= D.text_w(txt, fs) + 8:
            out.append(D.t_(x + w / 2, y + h / 2 + fs * .35, txt, fs, 700, fill_="#fff"))
            D.lab(name + " notes", txt, fs, w - 6)
    out.append(f'<rect x="{x0}" y="{head}" width="{nsteps * cw:.1f}" height="{gh}" fill="none" stroke="#000" stroke-width="2"/>')
    H = head + gh + 8
    if chords:
        yc = head + gh + 10
        out.append(D.t_(key_w - 8, yc + 24, "CHORDS", 14, 700, anchor="end", fill_=ACCENT))
        D.lab(name + " keys", "CHORDS", 14, key_w - 14)
        for s, d, ch in chords:
            out.append(f'<rect class="chordbox" x="{x0 + s * cw + 2:.1f}" y="{yc}" width="{d * cw - 4:.1f}" height="34" rx="6" fill="{ACC_LIGHT}" stroke="{ACCENT}" stroke-width="2"/>')
            fz = 20 if D.text_w(ch, 20) <= d * cw - 14 else 16
            out.append(D.t_(x0 + (s + d / 2) * cw, yc + 24, ch, fz, 700))
            D.lab(name + " chords", ch, fz, d * cw - 8)
        H = yc + 44
    return padded("".join(out), W, H, 8)


ROLL_RANGE = {"C": (midi("E4"), midi("G5")), "G": (midi("B3"), midi("D5"))}      # 16 rows each: the rows each key's chart needs


def bar_chords(key, a, b):
    """[(start eighth, length, label)] for bars a..b-1: one chord a bar, e.g. 'Am (vi)'."""
    return [((i - a) * EIGHTHS_BAR, EIGHTHS_BAR, f"{chord_name(key, bar_roman(i))} ({bar_roman(i)})") for i in range(a, b)]


def tune_roll(key, a, b, W=1100, name=None, row_h=20):
    """Tune bars a..b-1 (1 = the first bar) in `key` as a piano roll: 8 eighth-note columns a bar, bold bar lines, gray lines on the four beats, the chord of each bar under the roll."""
    nts = [(p, s - (a - 1) * EIGHTHS_BAR, d) for p, s, d in chart_notes(CHARTS[key]) if (a - 1) * EIGHTHS_BAR <= s < (b - 1) * EIGHTHS_BAR]
    lo, hi = ROLL_RANGE[key]
    return roll_body(nts, (b - a) * EIGHTHS_BAR, EIGHTHS_BAR, 2, lo, hi, W, row_h, a, bar_chords(key, a, b), name or f"roll {key} {a}-{b}")


def roll_all(W=1600, name="roll deck"):
    return tune_roll("C", 1, 9, W, name, 18)


HX, HY, HW, HH = -24, -24, 1448, 1448


def hero_body():
    """The pre-made art (art/hero.png, used whole and unchanged). The viewBox is the whole 1400 x 1400 file plus 24 units of clear padding on every side, which --check proves from the file."""
    return (f'<image href="../art/hero.png" x="{-HX}" y="{-HY}" width="1400" height="1400"/>', HW, HH)


def fmt_s(x):
    x = Fraction(x)
    return str(int(x)) if x.denominator == 1 else dec(x, 2)


def form_body(W=1600, name="form", key="C"):
    """The AABA form map: four section bars (class "sec"), bar numbers, one cell a bar with its Roman numeral (class "rn") and its chord in `key` (class "cn"), and the start time of each section in seconds."""
    gx = 150
    pw = W - gx - 30
    bw = pw / SONG_BARS
    out = []
    for lbl, sid, a, b in FORM:
        x0 = gx + (a - 1) * bw
        out.append(f'<rect class="sec" x="{x0 + 2:.1f}" y="12" width="{(b - a + 1) * bw - 4:.1f}" height="56" rx="9" fill="{ACCENT if lbl == "B" else "#000"}"/>')
        t = f"{lbl} · BARS {a}–{b}"
        out.append(D.t_(x0 + (b - a + 1) * bw / 2, 50, t, 26, 700, fill_="#fff"))
        D.lab(name + " sections", t, 26, (b - a + 1) * bw - 14)
    out.append(D.t_(gx - 14, 100, "BAR", 22, 700, anchor="end", fill_=ACCENT))
    for b in range(1, SONG_BARS + 1):
        out.append(D.t_(gx + (b - 0.5) * bw, 100, str(b), 20, 700))
    y0, h = 116, 84
    out.append(D.t_(gx - 14, y0 + 36, "CHORD", 22, 700, anchor="end", fill_=ACCENT))
    out.append(D.t_(gx - 14, y0 + 68, f"IN {key}", 22, 700, anchor="end", fill_=ACCENT))
    D.lab(name + " rows", f"IN {key}", 22, gx - 24)
    for b in range(1, SONG_BARS + 1):
        rn = bar_roman(b)
        out.append(f'<rect class="cell" x="{gx + (b - 1) * bw + 1.5:.1f}" y="{y0}" width="{bw - 3:.1f}" height="{h}" rx="6" fill="{ACC_LIGHT if rn in ("I",) else "#fff"}" stroke="#000" stroke-width="2.5"/>')
        out.append(D.t_(gx + (b - 0.5) * bw, y0 + 36, rn, 24, 700, extra='class="rn"'))
        out.append(D.t_(gx + (b - 0.5) * bw, y0 + 68, chord_name(key, rn), 21, 500, "Source Sans 3", extra='class="cn"'))
        D.lab(name + " cells", "Bm", 21, bw - 8)
    bounds = [a for _, _, a, _ in FORM] + [SONG_BARS + 1]
    for k, bar in enumerate(bounds):
        x = gx + (bar - 1) * bw
        out.append(f'<line x1="{x:.1f}" y1="76" x2="{x:.1f}" y2="{y0 + h + 10}" stroke="#000" stroke-width="3" stroke-dasharray="9 7"/>')
        s = bar_start(EX_BPM, bar)
        out.append(D.t_(x, y0 + h + 48, fmt_s(s), 26, 700, anchor="start" if k == 0 else ("end" if k == len(bounds) - 1 else "middle"), extra='class="secs"'))
    out.append(D.t_(gx - 14, y0 + h + 48, "SECONDS", 22, 700, anchor="end", fill_=ACCENT))
    D.lab(name + " rows", "SECONDS", 22, gx - 24)
    cap = f"{SONG_BARS} bars at {EX_BPM} BPM = {fmt_s(SONG_BARS * EX_BAR_S)} seconds: {N_SEC} sections of {SEC_BARS} bars, {fmt_s(SEC_BARS * EX_BAR_S)} seconds each."
    out.append(D.t_(gx + pw / 2, y0 + h + 100, cap, 24, 700, "Source Sans 3"))
    D.lab(name + " cap", cap, 24, pw)
    return padded("".join(out), W, y0 + h + 116, 16)


def contour_body(W=1500, name="contour"):
    """The register map: the highest note of each of the 32 bars (one column a bar, class "col", labeled with its note name, class "cl"). The bridge (bars 17-24) is drawn in the accent color."""
    gx, gy0, gy1 = 150, 60, 380
    pw = W - gx - 40
    bw = pw / SONG_BARS
    lo, hi = 64, 81
    ys = lambda m: gy1 - (m - lo) / (hi - lo) * (gy1 - gy0)
    out = []
    for m in (midi("A4"), midi("C5"), midi("E5"), midi("G5")):
        out.append(f'<line x1="{gx}" y1="{ys(m):.1f}" x2="{gx + pw}" y2="{ys(m):.1f}" stroke="#ccc" stroke-width="2"/>')
        out.append(D.t_(gx - 14, ys(m) + 8, pname(m)[:-1] + pname(m)[-1], 26, 700, anchor="end"))
        D.lab(name + " yticks", "G5", 26, gx - 24)
    for b in range(1, SONG_BARS + 1):
        h = HIGHS[b - 1]
        isb = FORM[2][2] <= b <= FORM[2][3]
        x = gx + (b - 1) * bw
        out.append(f'<rect class="col" x="{x + 3:.1f}" y="{ys(h):.1f}" width="{bw - 6:.1f}" height="{gy1 - ys(h):.1f}" fill="{ACCENT if isb else "#d9d9d9"}" stroke="#000" stroke-width="2.5"/>')
        out.append(D.t_(x + bw / 2, ys(h) - 9, pname(h)[:-1], 17, 700, extra='class="cl"'))
        D.lab(name + " cl", "F#", 17, bw - 4)
        out.append(D.t_(x + bw / 2, gy1 + 26, str(b), 17, 500))
    out.append(f'<rect x="{gx}" y="{gy0}" width="{pw}" height="{gy1 - gy0}" fill="none" stroke="#000" stroke-width="4"/>')
    for lbl, sid, a, b in FORM:
        x0 = gx + (a - 1) * bw
        out.append(f'<rect x="{x0 + 3:.1f}" y="{gy1 + 40}" width="{(b - a + 1) * bw - 6:.1f}" height="38" rx="8" fill="{ACCENT if lbl == "B" else "#000"}"/>')
        out.append(D.t_(x0 + (b - a + 1) * bw / 2, gy1 + 67, f"{lbl} · BARS {a}–{b}", 21, 700, fill_="#fff"))
        D.lab(name + " sections", f"{lbl} · BARS {a}–{b}", 21, (b - a + 1) * bw - 14)
    out.append(D.t_(56, (gy0 + gy1) / 2, "HIGHEST NOTE IN THE BAR", 24, 700, extra=f'transform="rotate(-90 56 {(gy0 + gy1) / 2})"'))
    D.lab(name + " yaxis", "HIGHEST NOTE IN THE BAR", 24, gy1 - gy0)
    cap = f"The bridge’s top notes average {dec(BRIDGE_LIFT, 1)} semitones higher than the first A’s. Each column is one bar."
    out.append(D.t_(gx + pw / 2, gy1 + 122, cap, 25, 700, "Source Sans 3"))
    D.lab(name + " cap", cap, 25, pw)
    return padded("".join(out), W, gy1 + 140, 16)


DRAWINGS = {"hero": hero_body, "form": lambda: form_body(1600, "form deck"), "roll": roll_all, "contour": lambda: contour_body(1500, "contour deck")}
DRAWING_PX = {"hero": 1340, "form": 2000, "roll": 2000, "contour": 1800}
SIDE = {"form": [f"{N_SEC} sections of {SEC_BARS} bars: {SONG_BARS} bars", f"At {EX_BPM} BPM the song lasts {fmt_s(SONG_BARS * EX_BAR_S)} seconds"],
        "roll": [f"The A section: {SEC_BARS} bars, {STATS['A1']['notes']} notes", "Bold lines are bars, gray lines are beats"],
        "contour": ["The bridge sits higher than the A sections", "The top note of each bar, all 32 bars"]}
# extra drawings used on pages only, rendered alone on a transparent ground by --check as well
PAGE_DRAWINGS = {"roll-1": lambda: tune_roll("C", 1, 9, 1100, "roll page 1", 24), "roll-2": lambda: tune_roll("C", 9, 17, 1100, "roll page 2", 24),
                 "roll-3": lambda: tune_roll("C", 17, 25, 1100, "roll page 3", 24), "roll-4": lambda: tune_roll("C", 25, 33, 1100, "roll page 4", 24),
                 "roll-g1": lambda: tune_roll("G", 1, 9, 1100, "roll page g1", 18), "form-page": lambda: form_body(1600, "form page"),
                 "form-g": lambda: form_body(1600, "form page g", "G"), "contour-page": lambda: contour_body(1500, "contour page")}


def label_extras():
    for k, fn in PAGE_DRAWINGS.items():
        fn()


# ================================================================ intro deck: (class, kind, title, body, speaker notes)
SLIDES = [
    (1, "title", "Write an AABA Song", "Form, chords and melody in Logic Pro",
     "Class 1, the first minute. No audio is included in this deck. Open with the idea: you will write an original 32-bar song in AABA form at about 96 BPM. The first tune comes twice, "
     "a bridge brings something different, and the first tune returns. Nobody needs to read music, and no existing song is used or reworked."),
    (1, "listen", "Hear the shape", "Think, then share|Teacher: read aloud, no audio plays. A song starts with a tune. The tune plays again. Then a different part comes, and then the tune returns like coming home.|Why does the first tune feel good the second time?|What makes the different part sound different?|"
     "How long would a song like this last at a steady tempo?",
     "Read the scene aloud slowly and ask the three questions. Take a few answers. Nothing is played from a speaker. Students will say words like again, different or home. Write them on the board. "
     "The project turns each idea into a tool with a number attached: a form, a tempo, Roman numeral chords, chord tones and a bridge."),
    (1, "bullets", "What will you write?", "An original 32-bar song in AABA form|A chord progression with Roman numerals|A melody that sits on chord tones|A bridge that contrasts and leads back",
     "The project in four lines. Every student writes an original tune in Logic Pro. They work out the tempo with arithmetic, plan the form on a map, choose chords with Roman numerals in C major or G major, "
     "write an A section on chord tones and a bridge that contrasts, and put 32 bars together. A model tune is printed so you can play it and students can take it apart. No audio ships: students make every sound."),
    (1, "days", "Three classes", "",
     "The shape of the project. Class 1: hook, the AABA form, the timing math and chords with numbers. Class 2: the model tune, chord tones, a new key and the A section. Class 3: the bridge, putting 32 bars together, "
     "mix, bounce, present and reflect. The badge on this slide reads Classes 1 to 3 because it covers all three. With two classes, do the tempo, form and chords in Class 1 and the rest in Class 2; "
     "with four, add a day for the bridge. Hand out the timing page and the form page now."),
    (1, "pic", "AABA: four sections of eight bars", "form",
     f"Class 1, the key idea. The form map shows 32 bars in four sections of 8 bars: A in bars 1 to 8, A again in bars 9 to 16, a contrasting B, the bridge, in bars 17 to 24, and A once more in bars 25 to 32. "
     f"At 96 BPM each section lasts 20 seconds, and the sections start at 0, 20, 40 and 60 seconds. The row of cells under the bars shows the chord of each bar as a Roman numeral and, here, as a chord in C major. "
     f"The form page is page {pg('form')}."),
    (1, "bullets", "The math: 96 BPM", "One beat lasts 60 ÷ 96 = 0.625 s (625 ms)|One bar lasts 4 × 0.625 = 2.5 s|Eight bars last 20 s; 32 bars last 80 s|Bars = seconds × BPM ÷ 240",
     f"Class 1, the timing idea. A bar of 4/4 has four beats, so one bar lasts 240 divided by the tempo: at 96 BPM that is 2.5 seconds. Eight bars last 20 seconds and 32 bars last 80 seconds. "
     f"To go the other way, bars equal seconds times BPM divided by 240: a 60-second song at 96 BPM has 24 bars. The timing page is page {pg('timing')}."),
    (1, "bullets", "Chords have numbers", "I, ii, iii, IV, V and vi sit on the scale|In C major: C, Dm, Em, F, G, Am|In G major: G, Am, Bm, C, D, Em|Upper case is major, lower case is minor",
     f"Class 1. A chord is built by stacking thirds on a note of the scale, so it has three notes. Naming the chord by its place in the scale, with a Roman numeral, lets one progression work in every key: "
     f"I vi IV V is C, Am, F, G in C major and G, Em, C, D in G major. The chord page is page {pg('chords')}, with templates for the A section and the bridge."),
    (2, "pic", "The model tune on a roll", "roll",
     f"Class 2. The first eight bars of the model tune in C major as a piano-roll picture: {STATS['A1']['notes']} notes, with bold lines for bars and gray lines for beats, and the chord of each bar underneath. "
     f"Each bar has 8 columns, one for each eighth note. The notes run from E4 up to D5; Logic names middle C as C3, so subtract one from the octave numbers. The tune is original and was written for this kit. "
     f"The chart pages are pages {pg('chart1')} to {pg('chart4')}."),
    (2, "bullets", "Chord tones on the strong beats", "A chord has three notes, stacked in thirds|Beat 1 of all 32 bars is a chord tone|Notes between the beats can pass through|"
     f"{len(B3_NOTES)} bars start a note on beat 3: all {len(B3_CT)} are chord tones",
     f"Class 2. Play the first bar on a plain piano sound over its chord and ask which notes sound at rest. The notes of the chord do. In the model tune the note on beat 1 is a chord tone in all 32 bars, "
     f"and so is the note on beat 3 in {len(B3_CT)} of the {len(B3_NOTES)} bars where a note starts on it. The notes that are not chord tones, {len(PASS_C)} in all, start off beats 1 and 3, so they pass through. The study page is page {pg('melody')}."),
    (2, "steps", "Enter a section in Logic", "Set the tempo to 96 BPM in 4/4|Open the Piano Roll and set the grid to 1/8 note|Draw bar 1, then bar 2, from the chart|Copy the region to bar 9 and edit its ending|"
     "Name each section: A1, A2, B, A3",
     f"Class 2. Demonstrate on the projector. Set the project tempo in the control bar and keep 4/4. Select a region and look for the Piano Roll; set its grid division to 1/8 note, if your version has that setting, "
     f"so each of the eight columns of a bar is one grid step. Draw bar 1 from the chart, then bar 2. Copy the region to bar 9 and edit it. Look for markers in the global tracks, if your version has them. "
     f"Menu names move between versions; the quick reference on page {pg('logicref')} hedges where they do."),
    (2, "bullets", "Another key: G major", "G major is C major moved down 5 semitones|Every note and every chord moves by 5|The chord names change: C becomes G, Am becomes Em|G major has one sharp: F#",
     f"Class 2. Transposition moves everything by the same interval. C to G is down 5 semitones, so E4 becomes B3 and B4 becomes F#4; the Roman numerals do not change, which is why they are useful. "
     f"Students move six notes by hand on the transposition worksheet on page {pg('chart4')}. In Logic, look for a Transpose setting on the region, if your version has one, or move the notes in the Piano Roll."),
    (2, "bullets", "Write your A section", "Pick a four-bar chord phrase from the templates|Put a chord tone on beat 1 of every bar|Choose rhythms that add to 8 eighths|Give the second A a closing ending",
     f"Class 2. Students now write. They choose a phrase from the chord page, then for each bar pick a note from the chord for beat 1 and a rhythm from the list of patterns that add to 8 eighth notes. "
     f"Walk the room with one question: which notes of your chord can go on beat 1? The second A shares its first four bars with the first A and then closes on I. The writing page is page {pg('write')}."),
    (3, "pic", "The bridge sits higher", "contour",
     f"Class 3. The highest note of each bar in the model tune. The top note of each A bar stays between A4 and D5; the bridge, in the accent color, reaches F5 or G5 in six of its eight bars. On average its top notes are {dec(BRIDGE_LIFT, 1)} semitones higher "
     f"than the first A's. The bridge also has {STATS['B']['notes']} notes against the first A's {STATS['A1']['notes']}, so it moves more slowly. Higher and slower are two of the contrast tools. The bridge page is page {pg('bridge')}."),
    (3, "bullets", "Bridge tools", "New chords: start on IV or vi, not on I|A higher melody: aim for the top of your range|A new rhythm: longer notes or a new pattern|End on V so the last A feels like home",
     f"Class 3. A bridge earns its name by taking the listener somewhere else. Ask students to change at least two things at once: the chords, the register or the rhythm. The model bridge starts on IV and passes through iii, climbs to G5 "
     f"and uses longer notes. Ending the bridge on V, the chord that wants to go home, makes the return of A feel like arriving. Templates for three bridges are on page {pg('bridge')}."),
    (3, "steps", "Put it together in Logic", "Check every bar of your A section: 8 eighths|Copy it to bars 9 and 25 and close the copies|Write the bridge at bar 17|Add chords and a bass, all 32 bars long|"
     "Mix, then bounce bar 1 to the end of bar 32",
     f"Class 3. Demonstrate on the projector. Students copy the finished A section to bars 9 and 25, give each copy its closing ending, write the bridge at bar 17, add a chord part and a bass, and mix with the checklist on page {pg('mix')}. "
     f"The bounce runs from bar 1 to the end of bar 32: at 96 BPM that is 80 seconds. Tell students to check the length of the bounce before they hand it in."),
    (3, "check", "What you turn in", "Bounced .mp3 or .wav, 32 bars|Zipped .logicx project|Named: Your Name – AABA Song|Timing page, form map and chord choices|Written A section and bridge|Rubric self-score and three questions",
     "Class 3. The submission checklist, shortened to fit the slide. Show where students hand in. The file name is Your Name, then AABA Song. Check the length before students bounce: "
     "the bounce should run all 32 bars, which is 80 seconds at 96 BPM; the timing page shows how many seconds that is at other tempos."),
    (3, "rubric", "How it’s scored", "",
     "The rubric: five categories, each scored 1 to 5, for a total out of 25. Students score themselves first; the final grade is the average of their score and yours. "
     "The slide reads the 5 column of each category aloud. Hand out the rubric page so students can self-score before they present."),
    (3, "closer", "One last thing…", "Plan the form.|Chord tone on beat 1.|Make the bridge new.|Then bring A home.",
     "Close with presentation day: each student plays the song and points out where each section starts and what changed in the bridge, with their bar numbers, then takes questions. Ask the class which choice did the most to make the last A feel like coming home. "
     "No audio is included in this resource; the sounds are the students' own."),
]
SHOTS1 = [("pacing", "Pacing guide", "3 class periods, slide by slide"), ("chart1", "Melody chart", "32 bars on a piano roll"),
          ("form", "Form page", "the AABA map and a worksheet")]
SHOTS2 = [1, 5, 8, 10, 13, 15]
SHOTS3 = [("timing", "Timing math"), ("form", "Form map"), ("chords", "Chord table"), ("chart1", "Melody chart"), ("melody", "Chord tones"), ("bridge", "The bridge"),
          ("write", "Write it"), ("mix", "Checklist")]
PREVIEW_PICKS = ["pacing", "form", "chart1", "bridge"]

COVER_A = "Form, chords, melody · 32 bars"
COVER_C = "Logic Pro · AABA · Chords · Melody · Bridge"
PDF_COVER = dict(a=26, b=42, c=15, art=5.0)
SQ_COVER = dict(a=36, b=140, c=27, art=470, gap=20)
SQ_B_LINES = ["Write an", "AABA Song"]
SQ_SUB = "3 class periods · an original 32-bar tune at 96 BPM"
SQ_HEADS = {1: ("Ready to teach Monday", 76, "Pacing, form map, melody chart and the /25 rubric in one PDF", 28),
            2: ("Intro deck included", 76, f"{len(SLIDES)} editable slides (.pptx + PDF) with speaker notes on every slide", 28),
            3: ("Everything inside", 72, "Timing math, form map, chords, melody chart, bridge and answer keys", 28)}
SQ_BANDS = {1: "AABA <em>·</em> chords <em>·</em> melody <em>·</em> bridge",
            2: "Form map <em>·</em> melody chart <em>·</em> bridge",
            3: f"{len(PLAN)} pages <em>·</em> US Letter PDF <em>·</em> no audio included"}


# ================================================================ small page helpers
CSS_CC = ("<style>table.cc td { text-align: center; padding: 2pt 3pt; font-size: 9.4pt; line-height: 1.15; } table.cc th { text-align: center; font-size: 9pt; } "
          "table.cc td.l { text-align: left; } table.cc tr.hi td { background: #eef5fb; }</style>")


def qline(text, w="0.8in"):
    return f'<div style="margin:3pt 0;font-size:10pt;line-height:1.3">{text} <span style="display:inline-block;width:{w};border-bottom:0.8pt solid #000"></span></div>'


def qline(text, w="0.8in"):
    return f'<div style="margin:3pt 0;font-size:10pt;line-height:1.3">{text} <span style="display:inline-block;width:{w};border-bottom:0.8pt solid #000"></span></div>'


def minus(s):
    return str(s).replace("-", "−")


def howto_page(n, wm=False):
    parts = [("Teacher pages", "howto", "answers2", "How to use, overview, setup, pacing, teacher notes, Logic quick reference, worked example, answer keys (2 pages)"),
             ("Student pages", "timing", "reflect", "Timing page, form page, chord page, note chart (4 pages), the model tune, writing page, bridge page, checklist, "
              "project sheet (3 pages), rubric, vocabulary, feedback planner, reflection page"),
             ("Intro deck (separate file)", None, None, f"{len(SLIDES)} slides, .pptx + PDF, speaker notes on every slide")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{('pages ' + str(D.IX(f)) + '–' + str(D.IX(l))) if f else 'deck'}</td>"
                  f"<td>{u}</td></tr>" for a, f, l, u in parts)
    inner = (f'<div class="cols"><div>'
             f'{D.H2("What this is", True)}'
             f'<p style="font-size:12pt;line-height:1.45">A {CLASSES}-class-period songwriting project for high school music technology. Every '
             f'student writes an original 32-bar song in AABA form at about 96 BPM: they work out the timing, plan the form, choose Roman numeral chords in C or G major, write an A section on chord tones, '
             f'write a bridge that contrasts, and put the four sections together and mix them in Logic Pro. A model tune is printed so you can play it and students can take it apart. It is an original Hudson Beat project.</p>'
             f'{D.H2("Quick start")}<ol>'
             f'<li style="margin-bottom:5pt">Read the pacing guide (page {D.IX("pacing")}) and the teacher notes (pages {D.IX("tn1")}–{D.IX("tn2")}).</li>'
             f'<li style="margin-bottom:5pt">Look at the timing, form and chord pages (pages {D.IX("timing")}–{D.IX("chords")}), the note chart and the study of the model tune (pages {D.IX("chart1")}–{D.IX("melody")}) and the setup (page {D.IX("setup")}).</li>'
             f'<li style="margin-bottom:5pt">Print the student pages (pages {D.IX("timing")}–{D.IX("reflect")}), one set per student, and keep the answer keys (pages {D.IX("answers")}–{D.IX("answers2")}).</li>'
             f'<li>Open the intro deck and read the speaker notes for Class 1.</li></ol>'
             f'{D.H2("The intro deck")}'
             f'<p>Every slide has a class: {D.deck_class_line()}. The slide about the three classes carries the badge for all three. Every slide has speaker notes.</p>'
             f'<p class="small">Fonts: the deck uses Oswald and Source Sans 3 (free on Google Fonts, built into Google Slides). If PowerPoint or '
             f'Keynote shows a different font, install the two fonts or present the PDF copy, which shows the intended look.</p>'
             f'</div><div>'
             f'{D.H2("What’s inside", True)}<table class="t"><tr><th>Part</th><th>Pages</th><th>Use</th></tr>{trs}</table>'
             f'<div class="box acc-b" style="margin-top:6pt"><span class="k">No audio included</span><p style="margin:0">{D.fill(SONG_NOTE)}</p></div>'
             f'{D.H2("Make it fit your class")}<ul>'
             f'<li><b>Easier or harder:</b> see the variations on page {D.IX("tn1")}.</li>'
             f'<li><b>Pace:</b> Class 1 tempo, form and chords; Class 2 the model tune, chord tones and the A section; Class 3 the bridge, the mix and presentations (page {D.IX("pacing")}, which also shows two and four periods).</li>'
             f'<li><b>Grading:</b> the rubric, /{RUBRIC_TOTAL}, the average of the student’s and your score (page {D.IX("rubric")}).</li></ul>'
             f'<div class="box" style="margin-top:6pt"><span class="k">In one sentence</span><p style="margin:0;font-size:12pt">Students learn that '
             f'a song is planned: a tempo that sets the length of a bar, a form that says what comes when, chords with numbers that fit any key, and a bridge that gives the first tune somewhere to come home from.</p></div>'
             f'<p class="small" style="margin-top:6pt">Logic Pro is a product of Apple Inc. This resource is not affiliated with Apple.</p>'
             f'</div></div>')
    return D.page("How to use this resource", "START HERE", "Teacher", inner, n, key="howto")


def overview_page(n, wm=False):
    inner = (f'<div class="cols"><div>'
             f'<div class="box inv" style="margin-bottom:6pt"><span class="k">The project in one line</span><p style="margin:0;font-size:12pt">'
             f'<b>{TITLE}</b> · Form, chords and melody · Logic Pro<br>An original 32-bar song in A A B A form at 96 BPM.</p></div>'
             f'{D.H2("What students make")}'
             f'<p style="font-size:12.5pt;line-height:1.48">An original 32-bar song built in Logic Pro: four sections of eight bars in A A B A order, one chord a bar in C major or G major named with Roman numerals, '
             f'an A section whose strong beats are chord tones, and a bridge that contrasts with new chords, a higher melody or a different rhythm and ends on V. '
             f'The model tune on pages {D.IX("chart1")}–{D.IX("chart4")} shows every note. '
             f'Students hand in a bounced file and the zipped .logicx project, plus their plans and a reflection, then play the song and take questions.</p>'
             f'{D.H2("What this project reinforces")}<p style="font-size:12.3pt;line-height:1.48">{TN_REINFORCES}</p>'
             f'{D.H2("Standards")}<p style="font-size:12pt">Supports the National Core Arts Standards for Music (Music Technology, high school): generating '
             f'and developing ideas (MU:Cr1.1, MU:Cr2.1), presenting work (MU:Pr6.1) and responding to it (MU:Re7.2).</p>'
             f'</div><div>'
             f'{D.H2("Goals", True)}<ul>' + "".join(f"<li style='font-size:12.3pt;line-height:1.44'>{g}</li>" for g in GOALS) + '</ul>'
             f'{D.H2("About the tune and the theme")}<div class="box acc-b" style="padding:5pt 9pt"><p style="margin:0 0 3pt;font-size:11pt;line-height:1.38">{MODEL_NOTE}</p>'
             f'<p style="margin:0;font-size:11pt;line-height:1.38">{THEME}</p></div>'
             f'<div class="box" style="margin-top:6pt;padding:5pt 9pt"><span class="k">At a glance</span><p style="margin:0;font-size:10.4pt;line-height:1.36"><b>Grades</b> {GRADES_TEXT}, music technology or music production · '
             f'<b>Length</b> {CLASSES} class periods (two and four also shown) · <b>Software</b> Logic Pro · <b>You supply</b> Macs with Logic Pro, headphones and a place to hand in files · '
             f'<b>Assessment</b> rubric, 5 categories scored 1–5, /{RUBRIC_TOTAL} (page {D.IX("rubric")})</p></div>'
             f'</div></div>')
    return D.page("Project overview", "OVERVIEW", "Songwriting project", inner, n, key="overview")


def setup_page(n, wm=False):
    inner = (f'<style>.sb p, .sb li {{ font-size: 12.4pt; line-height: 1.46; margin-bottom: 5pt; }}</style><div class="cols"><div class="big sb">'
             f'{D.H2("You need", True)}<ul>'
             f'<li><b>A Mac with Logic Pro</b> for each student, and <b>headphones</b>. Speakers help for the listening day, because the return of the A section is easiest to judge with the whole class listening.</li>'
             f'<li><b>Synth sounds</b>: the ones that come with Logic Pro are enough (a piano or a soft synth for the tune, a pad or piano for the chords and a bass). A keyboard or pad controller helps but is not required.</li>'
             f'<li><b>The note chart</b> on pages {D.IX("chart1")}–{D.IX("chart4")}: it prints every note of the model tune, so no score is needed.</li>'
             f'<li><b>A place to hand in</b> the .mp3 or .wav files, the zipped .logicx and the reflection.</li>'
             f'<li><b>Printed student pages</b>, one set each (pages {D.IX("timing")}–{D.IX("reflect")}).</li></ul>'
             f'{D.H2("Before Class 1")}'
             + "".join(D.chk(c, 13, "font-size:12.4pt;margin-bottom:8pt") for c in [
                 f"Read the timing page (page {D.IX('timing')}) so you can answer ‘how long is one bar at 96 BPM?’ and ‘how long is a 32-bar song?’",
                 f"Open Logic Pro on a student computer, set the time signature to 4/4 and the tempo to 96 and time one bar against a clock (page {D.IX('logicref')}).",
                 f"Check which tools your version has: the Piano Roll, the Chord Track, the Marker track and a Transpose setting (see page {D.IX('logicref')}).",
                 f"Read the worked example and the answer keys (pages {D.IX('example')}–{D.IX('answers2')})."]) +
             f'</div><div class="big sb">'
             f'{D.H2("What to watch", True)}'
             f'<p style="font-size:12.2pt">Watch for a bar that does not add up to 8 eighth notes, a melody in the wrong octave, a bridge that sounds like the A section, a copied section that was never edited, and a bounce that is not 32 bars. {TN_NOTE}</p>'
             f'<div class="box acc-b" style="margin-top:2pt"><span class="k">Key and meter</span><p style="margin:0;font-size:11.4pt;line-height:1.42">{KEY_NOTE}</p></div>'
             f'{D.H2("Their own work only")}'
             f'<div class="box"><p style="margin:0;font-size:11.4pt;line-height:1.42">{VOICE_NOTE}</p></div>'
             f'<div class="box" style="margin-top:6pt"><span class="k">Listening</span><p style="margin:0;font-size:11.4pt;line-height:1.42">Keep headphone volume at a comfortable level, and take a break now and then.</p></div>'
             f'</div></div>')
    return D.page("Setup and what to watch", "SETUP", "Teacher", inner, n, key="setup")


# ================================================================ the student pages
def tempo_rows():
    rows = []
    for bpm in TEMPOS:
        hi = ' class="hi"' if bpm == EX_BPM else ''
        b, e = ("<b>", "</b>") if bpm == EX_BPM else ("", "")
        rows.append(f"<tr{hi}><td>{b}{bpm}{e}</td><td>{dec(ms(spb(bpm)), 2)}</td><td>{b}{dec(ms(eighth_len(bpm)), 2)}{e}</td><td>{dec(bar_len(bpm), 3)}</td>"
                    f"<td>{dec(SEC_BARS * bar_len(bpm), 3)}</td><td>{dec(SONG_BARS * bar_len(bpm), 3)}</td></tr>")
    return "".join(rows)


def len_rows():
    return "".join(f"<tr><td><b>{t}</b></td>" + "".join(f"<td>{dec(nb * bar_len(t), 3)}</td>" for nb in LEN_BARS) + "</tr>" for t in LEN_TEMPOS)


def timing_page(n, wm=False):
    tries = "".join(qline(f"<b>{i + 1}.</b> {lbl}:", "0.7in") for i, (lbl, _) in enumerate(TRY_TIMING))
    tries += "".join(qline(f"<b>{len(TRY_TIMING) + i + 1}.</b> How many bars fit in {s} seconds at {b} BPM?", "0.5in") for i, (s, b) in enumerate(TRY_BARS))
    tries = f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:0 16pt">{tries}</div>'
    inner = (CSS_CC +
             f'<p style="margin:0 0 4pt;font-size:10.2pt;line-height:1.36">Step 1: plan the tempo and form. A bar of 4/4 has four beats, and BPM counts the beats in a minute, so every length in your song comes from one number. '
             f'A common range for a song like this is about 84 to 120 BPM; the model tune uses {EX_BPM}. Every number below is computed, so you can check your own arithmetic against it.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:5pt 9pt;flex:1.15"><span class="k">The formulas (4/4)</span>'
             f'<p style="margin:0 0 2pt;font-size:9.8pt"><b>Seconds per beat</b> = 60 ÷ BPM (× 1000 for milliseconds)</p><p style="margin:0 0 2pt;font-size:9.8pt"><b>Seconds per eighth note</b> = 30 ÷ BPM (a beat holds two)</p>'
             f'<p style="margin:0 0 2pt;font-size:9.8pt"><b>Seconds per bar</b> = 4 × 60 ÷ BPM = 240 ÷ BPM</p>'
             f'<p style="margin:0 0 2pt;font-size:9.8pt"><b>A song of b bars</b> lasts b × 240 ÷ BPM seconds; 32 bars last 7680 ÷ BPM</p>'
             f'<p style="margin:0;font-size:9.8pt"><b>At 96 BPM:</b> 60 ÷ 96 = 0.625 s = 625 ms per beat; 30 ÷ 96 = 0.3125 s per eighth; 240 ÷ 96 = 2.5 s per bar; 7680 ÷ 96 = 80 s for 32 bars.</p></div>'
             f'<div class="box" style="padding:5pt 9pt;flex:1"><span class="k">Check your tempo in Logic</span><p style="margin:0;font-size:9.2pt;line-height:1.32">Set the tempo in the control bar and keep 4/4. Then time one bar against a clock: at {EX_BPM} BPM it should last about 2.5 s. '
             f'Rounding: milliseconds to 2 decimals and seconds to 3; a 5 rounds up.</p></div></div>'
             f'<span class="k" style="margin-top:5pt">How long is a beat, an eighth note, a bar and a section?</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>BPM</th><th>Milliseconds per beat</th><th>Milliseconds per eighth</th><th>Seconds per bar</th><th>8 bars, one section (s)</th><th>32 bars, the song (s)</th></tr>{tempo_rows()}</table>'
             f'<p class="small" style="margin:0 0 2pt;font-size:8.6pt">The shaded row is this project. The song is {SONG_BARS} bars and each section is {SEC_BARS} bars: 32 × 240 ÷ BPM = 7680 ÷ BPM seconds, which is 80.000 seconds at 96 BPM. A slower tempo makes the same bars longer.</p>'
             f'<span class="k" style="margin-top:3pt">How long is my song? (lengths in seconds at three tempos)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>BPM</th>' + "".join(f"<th>{nb} bars</th>" for nb in LEN_BARS) + f'</tr>{len_rows()}</table>'
             f'<p class="small" style="margin:0 0 3pt;font-size:8.6pt">At 120 BPM a bar is exactly 2 s, at 96 BPM it is 2.5 s and at 90 BPM it is 2.667 s.</p>'
             f'<p style="margin:0 0 3pt;font-size:9.8pt;line-height:1.32"><b>Going the other way:</b> bars = seconds × BPM ÷ 240. Check: 80 seconds at 96 BPM is 80 × 96 ÷ 240 = 32 bars.</p>'
             f'<div class="box" style="margin-top:3pt;padding:4pt 9pt"><span class="k">Try it (the answers are on page {D.IX("answers")})</span>{tries}</div>'
             f'<div class="box acc-b" style="margin-top:4pt;padding:4pt 9pt"><span class="k">My plan</span>'
             f'<div class="fl" style="margin:3pt 0 3pt;font-size:10pt"><b>Tempo:</b><span></span><b>BPM</b><b style="margin-left:8pt">One bar = 240 ÷ BPM =</b><span></span><b>s</b></div>'
             f'<div class="fl" style="margin:0;font-size:10pt"><b>One section (8 bars) =</b><span></span><b>s</b><b style="margin-left:8pt">My 32 bars last</b><span></span><b>s</b></div></div>')
    return D.page("Timing page", "STUDENT", "Class 1", inner, n, wm, name=True, key="timing")


def sec_rows():
    jobs = {"A1": "The tune, ending open on V", "A2": "The tune again, ending closed on I", "B": "The bridge: something different, ending on V", "A3": "The tune returns, closing on I"}
    rows = []
    for lbl, sid, a, b in FORM:
        rows.append(f"<tr><td><b>{lbl}</b> ({sid})</td><td class='l'>{jobs[sid]}</td><td>{a}–{b}</td><td>{fmt_s(bar_start(EX_BPM, a))}</td><td>{fmt_s(bar_start(EX_BPM, b + 1))}</td></tr>")
    return "".join(rows)


def form_quiz():
    """The form worksheet: (question, answer text, value or None)."""
    sec_b = [f for f in FORM if f[0] == "B"][0]
    a_bars = sum(b - a + 1 for lbl, _, a, b in FORM if lbl == "A")
    return [("How many bars are in each section?", str(SEC_BARS)),
            ("In which bar does the bridge start?", str(sec_b[2])),
            (f"At {EX_BPM} BPM, how many seconds into the song does the bridge start?", fmt_s(bar_start(EX_BPM, sec_b[2]))),
            ("How many bars of the song are A material?", str(a_bars)),
            ("At 120 BPM, how many seconds does the whole song last?", fmt_s(SONG_BARS * bar_len(120))),
            ("In which bar does the last A begin?", str(FORM[3][2]))]


def form_page(n, wm=False):
    quiz = "".join(qline(f"<b>{i + 1}.</b> {q}", "0.5in") for i, (q, _) in enumerate(form_quiz()))
    inner = (CSS_CC +
             f'<p style="margin:0 0 3pt;font-size:10.2pt;line-height:1.36">Step 1: plan the tempo and form. A song’s <b>form</b> is its plan. In <b>AABA</b> form a song has {SONG_BARS} bars in {N_SEC} sections of {SEC_BARS} bars: '
             f'an A section, the A section again, a <b>bridge</b> (B) that sounds different, and the A section once more. The listener hears the tune twice, goes somewhere else, and comes home.</p>'
             f'<div style="margin:2pt 0 3pt">{D.body_svg(form_body(1600, "form page"))}</div>'
             f'<span class="k" style="margin-top:2pt">The four sections at {EX_BPM} BPM</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Section</th><th>Its job</th><th>Bars</th><th>Starts (s)</th><th>Ends (s)</th></tr>{sec_rows()}</table>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:4pt"><div class="box acc-b" style="padding:4pt 9pt;flex:1"><span class="k">What stays the same, what changes</span>'
             f'<p style="margin:0 0 2pt;font-size:9.6pt;line-height:1.32">The three A sections share the same tune and the same first four bars of chords. The first A ends <b>open</b>, on V, which asks for more; '
             f'the second and third A end <b>closed</b>, on I, which feels finished. The bridge is the only section that is not A: it changes the chords, the register or the rhythm and ends on V so the last A comes back like arriving home.</p></div>'
             f'<div class="box" style="padding:4pt 9pt;flex:1"><span class="k">Try it (answers on page {D.IX("answers")})</span>{quiz}</div></div>'
             f'<div class="box" style="margin-top:4pt;padding:4pt 9pt"><span class="k">My form map (my tempo: ________ BPM, one bar = ________ s)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Section</th><th>Bars</th><th>Starts at (s)</th><th>Ends at (s)</th><th>My plan for it</th></tr>'
             + "".join(f"<tr><td style='height:17pt'><b>{lbl}</b></td><td>{a}–{b}</td><td></td><td></td><td></td></tr>" for lbl, _, a, b in FORM) + '</table></div>')
    return D.page("The AABA form", "STUDENT", "Class 1", inner, n, wm, name=True, key="form")


def tone_rows():
    rows = []
    for r in ROMANS:
        cells = ""
        for key in KEYS:
            cells += f"<td><b>{chord_name(key, r)}</b> · {' '.join(triad_letters(key, r))}</td>"
        rows.append(f"<tr><td><b>{r}</b></td><td>{DEG[r] + 1}</td><td>{triad_quality('C', r)}</td>{cells}</tr>")
    return "".join(rows)


def phrase_rows():
    rows = []
    for nm, use, rs in PHRASES:
        rows.append(f"<tr><td><b>{nm}</b></td><td class='l'>{use}</td><td>{' '.join(rs)}</td><td>{' '.join(chord_name('C', r) for r in rs)}</td><td>{' '.join(chord_name('G', r) for r in rs)}</td></tr>")
    return "".join(rows)


def chords_page(n, wm=False):
    stack = "".join(f'<div class="fl" style="margin:2pt 0;font-size:10pt"><b>{r} in G major:</b><span style="flex:0 0 1.2in"></span></div>' for r in CHORD_TRY)
    inner = (CSS_CC +
             f'<p style="margin:0 0 3pt;font-size:10.2pt;line-height:1.36">Step 2: choose the key and chords. A <b>chord</b> is built by stacking thirds on a note of the scale: the root, the note two scale steps up and the note four steps up, so it has three notes. '
             f'A <b>Roman numeral</b> names the chord by the number of its root in the scale (I is built on the first note, V on the fifth). Upper case means major and lower case means minor. '
             f'Because the numbers do not change, one progression works in every key.</p>'
             f'<span class="k" style="margin-top:2pt">The six chords in C major and in G major</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Roman numeral</th><th>Scale step</th><th>Quality</th><th>C major: chord · notes</th><th>G major: chord · notes</th></tr>{tone_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 3pt;font-size:8.6pt">C major has no sharps or flats. G major has one sharp, F#, so the iii chord in G major is Bm (B D F#). The seventh chord of the scale is left out of this project.</p>'
             f'<span class="k" style="margin-top:2pt">Four-bar chord phrases to choose from (one chord a bar)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Phrase</th><th>Use</th><th>Roman numerals</th><th>In C major</th><th>In G major</th></tr>{phrase_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 3pt;font-size:8.6pt">An A section is eight bars: one of P1–P3 for bars 1–4, then Q1 or Q2 for bars 5–8 in the first A (open, ending on V) and R1 or R2 for bars 5–8 in the second and third A (closed, ending on I). '
             f'The model tune uses P1, then Q1 in the first A and R1 in the others.</p>'
             f'<div class="box acc-b" style="padding:4pt 9pt"><span class="k">The model tune’s 32 chords</span><p style="margin:0;font-size:9.6pt;line-height:1.32">'
             + ", ".join(f"{r} × {ROMAN_COUNT[r]}" for r in ROMANS) + f" = {sum(ROMAN_COUNT.values())} bars. I and V come most often; iii comes once, in the bridge.</p></div>"
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:4pt"><div class="box" style="padding:4pt 9pt;flex:1"><span class="k">Try it: stack thirds (answers on page {D.IX("answers")})</span>'
             f'<p style="margin:0 0 2pt;font-size:9.2pt;line-height:1.3">Use the G major scale G A B C D E F#. Write the chord’s name and its three notes.</p>{stack}</div>'
             f'<div class="box acc-b" style="padding:4pt 9pt;flex:1"><span class="k">My key and progressions</span>'
             f'<div class="fl" style="margin:3pt 0;font-size:10pt"><b>Key:</b><span style="flex:0 0 0.8in"></span><b>A, bars 1–4:</b><span></span></div>'
             f'<div class="fl" style="margin:3pt 0;font-size:10pt"><b>First A, bars 5–8:</b><span></span></div>'
             f'<div class="fl" style="margin:3pt 0;font-size:10pt"><b>Closed A, bars 5–8:</b><span></span></div>'
             f'<div class="fl" style="margin:3pt 0;font-size:10pt"><b>Bridge (bars 17–24):</b><span></span></div>'
             f'<div class="fl" style="margin:3pt 0 0;font-size:10pt"><b>The chord names:</b><span></span></div></div></div>')
    return D.page("Chords with Roman numerals", "STUDENT", "Class 1", inner, n, wm, name=True, key="chords")


def roll_html(names):
    return "".join(f'<div style="margin:0 0 3pt">{D.body_svg(PAGE_DRAWINGS[k]())}</div>' for k in names)


def val_rows():
    return "".join(f"<td>{dec(ms(d * eighth_len(EX_BPM)), 2)}</td>" for d in NOTE_VALUES)


def chart1_page(n, wm=False):
    inner = (f'<p style="margin:0 0 3pt;font-size:10.2pt;line-height:1.34"><b>The model tune</b>, part 1 of 4: bars 1–8 (the first A) and bars 9–16 (the second A) in C major · original, written for this kit · '
             f'4/4 · {SONG_BARS} bars · {N_NOTES} notes in all</p>'
             + roll_html(["roll-1", "roll-2"]) +
             f'<div class="box acc-b" style="margin-top:3pt;padding:4pt 10pt"><span class="k">About this chart</span><p style="margin:0;font-size:9.6pt;line-height:1.32">'
             f'Step 3: learn the model tune. Each bar has 8 columns, one for each eighth note, so a bar is 4/4: four beats of two columns. Bold lines are bars and gray lines are beats. '
             f'Pitch names run down the left; middle C is C4 here, but Logic calls it C3, so subtract one from the octave numbers when you read your Piano Roll. '
             f'The chord of each bar sits under the roll. Bars 9–12 are the same as bars 1–4; the second A gets a new ending in bars 13–16. Page {D.IX("chart3")} lists every bar in C major and in G major.</p></div>')
    return D.page("The model tune, part 1 of 4 · the two A sections", "STUDENT", "Class 2", inner, n, wm, name=True, key="chart1")


def chart2_page(n, wm=False):
    inner = (f'<p style="margin:0 0 3pt;font-size:10.2pt;line-height:1.34"><b>The model tune</b>, part 2 of 4: bars 17–24 (the bridge) and bars 25–32 (the last A) in C major.</p>'
             + roll_html(["roll-3", "roll-4"]) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:3pt"><div class="box acc-b" style="padding:4pt 10pt;flex:1"><span class="k">The bridge</span><p style="margin:0;font-size:9.6pt;line-height:1.32">'
             f'Step 3: learn the model tune. The bridge starts on IV, not I, passes through iii and ends on V. Its notes are higher (the top note is G5) and longer, with {STATS["B"]["notes"]} notes in eight bars against {STATS["A1"]["notes"]} in the first A.</p></div>'
             f'<div class="box" style="padding:4pt 10pt;flex:1"><span class="k">The last A</span><p style="margin:0;font-size:9.6pt;line-height:1.32">'
             f'Bars 25–32 are bars 9–16 again, note for note. In Logic, copy that region and move it to bar 25. The tune comes home on a long C in bar 32.</p></div></div>')
    return D.page("The model tune, part 2 of 4 · the bridge and the last A", "STUDENT", "Class 2", inner, n, wm, name=True, key="chart2")


def key_table_rows(a, b, pad="3.6pt"):
    rows = ""
    for i in range(a, b + 1):
        r = bar_roman(i)
        rows += (f"<tr><td style='width:6%'><b>{i}</b></td><td style='width:15%;white-space:nowrap'>{r} · {chord_name('C', r)} · {chord_name('G', r)}</td>"
                 f"<td class='l'>{bar_text(CHART_C[i - 1])}</td><td class='l'>{bar_text(CHART_G[i - 1])}</td></tr>")
    return (f'<style>table.tt td, table.tt th {{ padding: {pad} 5pt; }}</style><table class="t tt" style="font-size:9.6pt;line-height:1.22;margin:3pt 0 5pt">'
            f'<tr><th>Bar</th><th>Chord: I · C · G</th><th>C major</th><th>G major</th></tr>{rows}</table>')


def chart3_page(n, wm=False):
    inner = (CSS_CC +
             f'<p style="margin:0 0 3pt;font-size:10.2pt;line-height:1.34"><b>The model tune</b>, part 3 of 4: bars 1–16 in two keys. Each entry is a pitch and a length: e = eighth, q = quarter, dq = dotted quarter, h = half, dh = dotted half, w = whole. '
             f'A bar always adds to 8 eighths.</p>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Note length</th>' + "".join(f"<th>{LEN_WORDS[d]} ({LEN_NAMES[d]})</th>" for d in NOTE_VALUES) + '</tr>'
             f'<tr><td><b>Eighths</b></td>' + "".join(f"<td>{d}</td>" for d in NOTE_VALUES) + '</tr>'
             f'<tr class="hi"><td><b>Milliseconds at {EX_BPM}</b></td>{val_rows()}</tr></table>'
             f'<p class="small" style="margin:1pt 0 2pt;font-size:8.6pt">Length = eighths × 30 ÷ BPM × 1000 ms: a bar of 8 eighths lasts 8 × 312.50 = 2500.00 ms, which is 2.5 s.</p>'
             + key_table_rows(1, 16, "5.2pt") +
             f'<div class="box acc-b" style="margin-top:4pt;padding:5pt 10pt"><span class="k">How to use these tables</span>'
             + "".join(D.chk(c, 11, "font-size:10pt;line-height:1.3;margin-bottom:3pt") for c in [
                 "I added the lengths of one bar and got 8 eighths.", "I found the chord of the bar and checked the beat-1 note against it.", "I entered one bar in the Piano Roll and played it with its chord."]) + '</div>')
    return D.page("The model tune, part 3 of 4 · bars 1–16 in two keys", "STUDENT", "Class 2", inner, n, wm, name=True, key="chart3")


def trans_rows():
    return "".join(f"<tr><td><b>{p}</b></td><td>{midi(p)}</td><td style='width:1.2in'></td><td style='width:1.2in'></td></tr>" for p in TRANS_TRY)


def chart4_page(n, wm=False):
    inner = (CSS_CC +
             f'<p style="margin:0 0 3pt;font-size:10.2pt;line-height:1.34"><b>The model tune</b>, part 4 of 4: bars 17–32 in two keys.</p>'
             + key_table_rows(17, 32, "4.4pt") +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:5pt 10pt;flex:1.1"><span class="k">Moving between keys</span><p style="margin:0;font-size:9.8pt;line-height:1.34">'
             f'Step 3: learn the model tune. G major is C major moved down 5 semitones: every note in the G major column is five semitones lower than the one beside it, and every chord name changes the same way (C becomes G, Am becomes Em). '
             f'The Roman numerals stay the same. To change key in Logic, look for a Transpose setting on the region (if your version has one) and move it by −5.</p></div>'
             f'<div class="box" style="padding:5pt 10pt;flex:1"><span class="k">Try it: move six notes down 5 (answers on page {D.IX("answers2")})</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>C major note</th><th>Number (C4 = 60)</th><th>Number − 5</th><th>G major note</th></tr>{trans_rows()}</table></div></div>')
    return D.page("The model tune, part 4 of 4 · bars 17–32 and a new key", "STUDENT", "Class 2", inner, n, wm, name=True, key="chart4")


def stats_rows():
    rows = []
    for lbl, sid, a, b in FORM:
        s = STATS[sid]
        rows.append(f"<tr><td><b>{lbl}</b> ({sid})</td><td>{a}–{b}</td><td>{s['notes']}</td><td>{pname(s['low'])}</td><td>{pname(s['high'])}</td><td>{bar_roman(a)}</td><td>{bar_roman(b)}</td></tr>")
    return "".join(rows)


def melody_rows():
    rows = []
    for b in range(1, SEC_BARS + 1):
        r = bar_roman(b)
        b3 = beat3_note(CHART_C, b)
        ok1 = pc_of(first_note(CHART_C, b)) in triad_pcs("C", r)
        ok3 = "held" if b3 is None else ("yes" if pc_of(b3) in triad_pcs("C", r) else "no")
        rows.append(f"<tr><td><b>{b}</b></td><td>{r} · {chord_name('C', r)}</td><td>{' '.join(triad_letters('C', r))}</td><td>{first_note(CHART_C, b)[:-1]}</td><td>{'yes' if ok1 else 'no'}</td><td>{b3[:-1] if b3 else '–'}</td><td>{ok3}</td></tr>")
    return "".join(rows)


def melody_quiz():
    st = STATS
    return [("Which note is on beat 1 of bar 1, and is it a tone of the C chord?", f"{first_note(CHART_C, 1)} (E): yes, C E G"),
            ("What is the highest note of the first A, and of the bridge?", f"{pname(st['A1']['high'])} and {pname(st['B']['high'])}"),
            ("How many notes does the bridge have?", str(st["B"]["notes"])),
            ("Which bars of the second A repeat bars of the first A?", "bars 9–12 repeat bars 1–4"),
            ("What is the bridge’s last chord, and what does it lead to?", "V; it leads home to I in bar 25")]


def melody_page(n, wm=False):
    quiz = "".join(qline(f"<b>{i + 1}.</b> {q}", "0.9in") for i, (q, _) in enumerate(melody_quiz()))
    inner = (CSS_CC + '<style>table.mm td, table.mm th { padding: 4.2pt 3pt; font-size: 10.2pt; }</style>' +
             f'<p style="margin:0 0 4pt;font-size:10.8pt;line-height:1.38">Step 3: learn the model tune. Why does it sound settled? Most of its strong beats are <b>chord tones</b>: notes of the chord sounding under them. '
             f'The strong beats of a bar of 4/4 are beat 1 and beat 3, which are columns 1 and 5 of the eight in each bar. Look at the first A, bar by bar.</p>'
             f'<table class="t cc mm" style="margin-top:1pt"><tr><th>Bar</th><th>Chord</th><th>Chord tones</th><th>Beat 1 note</th><th>Chord tone?</th><th>Beat 3 note</th><th>Chord tone?</th></tr>{melody_rows()}</table>'
             f'<p class="small" style="margin:2pt 0 5pt;font-size:10pt;line-height:1.36">The same check on all {SONG_BARS} bars: the note on beat 1 is a chord tone in {SONG_BARS} of {SONG_BARS} bars, and a note starts on beat 3 in {len(B3_NOTES)} bars, '
             f'{len(B3_CT)} of them chord tones. The {PASS_WORD} notes that are not chord tones all start off beats 1 and 3, so they pass through on the way to the next chord tone.</p>'
             f'<span class="k" style="margin-top:2pt">The four sections compared</span>'
             f'<table class="t cc mm" style="margin-top:1pt"><tr><th>Section</th><th>Bars</th><th>Notes</th><th>Lowest</th><th>Highest</th><th>First chord</th><th>Last chord</th></tr>{stats_rows()}</table>'
             f'<p class="small" style="margin:2pt 0 5pt;font-size:10pt;line-height:1.36">The two A sections end differently: the first on V (open) and the second on I (closed). The bridge starts on a new chord, climbs to G5 and ends on V. '
             f'{N_NOTES} notes in all: {" + ".join(str(STATS[s]["notes"]) for s in SEC_IDS)}.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:4pt 9pt;flex:1"><span class="k">Three ideas to steal (not the notes)</span>'
             f'<p style="margin:0 0 2pt;font-size:10pt;line-height:1.34"><b>Motif:</b> bars 1 and 5 share a rhythm (two quarters, a dotted quarter and an eighth) and a shape, with a new last note. '
             f'<b>Sequence:</b> the shape moves up in the bridge. <b>Long ending:</b> a whole note on the tonic in bar 16 and bar 32.</p></div>'
             f'<div class="box" style="padding:4pt 9pt;flex:1"><span class="k">Try it (answers on page {D.IX("answers2")})</span>{quiz}</div></div>')
    return D.page("How the model tune works", "STUDENT", "Class 2", inner, n, wm, name=True, key="melody")


def rhythm_try_rows():
    return "".join(f'<div class="fl" style="margin:3pt 0;font-size:10.4pt"><b>{i + 1}.</b> {" + ".join(str(x) for x in r)} = <span style="flex:0 0 0.5in"></span><b>Adds to 8?</b><span style="flex:0 0 0.5in"></span></div>' for i, r in enumerate(RHYTHM_TRY))


def rhythm_rows():
    return "".join(f"<tr><td><b>R{i + 1}</b></td><td>{' + '.join(str(x) for x in r)}</td><td class='l'>{' · '.join(LEN_NAMES[x] for x in r)}</td><td>{sum(r)}</td></tr>" for i, r in enumerate(RHYTHMS))


def write_page(n, wm=False):
    mine = "".join(f"<tr><td style='height:27pt'><b>{i + 1}</b></td><td></td><td></td><td></td><td></td><td></td></tr>" for i in range(SEC_BARS))
    inner = (CSS_CC +
             f'<p style="margin:0 0 4pt;font-size:10.6pt;line-height:1.4">Step 4: write the A section. You write eight bars, and the second and third A use the same first four bars. Work in this order: the chord, then the beat-1 note, then the rhythm, then the notes between.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:4pt 9pt;flex:1.1"><span class="k">Five steps for each bar</span><ol style="margin:0 0 0 12pt;padding:0">'
             f'<li style="font-size:9.6pt;line-height:1.32">Write the bar’s chord from your phrase (page {D.IX("chords")}) and its three notes.</li>'
             f'<li style="font-size:9.6pt;line-height:1.32">Choose a rhythm from the list; it must add to 8 eighths.</li>'
             f'<li style="font-size:9.6pt;line-height:1.32">Put a chord tone on beat 1. Try for a chord tone on beat 3 too.</li>'
             f'<li style="font-size:9.6pt;line-height:1.32">Fill the other notes with steps or small skips inside the key; they may pass through.</li>'
             f'<li style="font-size:9.6pt;line-height:1.32">Play the bar in Logic and listen to it with its chord.</li></ol></div>'
             f'<div style="flex:1"><span class="k" style="margin-top:0">Rhythm patterns (in eighths)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Name</th><th>Eighths</th><th>Lengths</th><th>Sum</th></tr>{rhythm_rows()}</table></div></div>'
             f'<span class="k" style="margin-top:4pt">My A section (key: ________ , tempo: ________ BPM)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Bar</th><th>Chord</th><th>Rhythm (R1–R7)</th><th>Beat 1 note</th><th>Beat 3 note</th><th>The other notes</th></tr>'
             + mine.replace("<td></td><td></td><td></td><td></td><td></td>", "<td></td><td></td><td></td><td></td><td></td>").replace("<tr><td style='height:17pt'></td>", "<tr><td style='height:17pt'></td>") + '</table>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:4pt"><div class="box" style="padding:4pt 9pt;flex:1"><span class="k">Does it add up? (answers on page {D.IX("answers2")})</span>{rhythm_try_rows()}</div>'
             f'<div class="box acc-b" style="padding:4pt 9pt;flex:1"><span class="k">The second A</span><p style="margin:0;font-size:9.4pt;line-height:1.32">Copy bars 1–4 and change bars 5–8 to a closing phrase (R1 or R2 on the chord page) that ends on I. '
             f'Then the last A is a copy of the second A, so in all you write {SEC_BARS} bars for the first A, 4 bars of closing ending and {SEC_BARS} bars for the bridge.</p></div></div>')
    return D.page("Write your A section", "STUDENT", "Classes 2–3", inner, n, wm, name=True, key="write")


def bridge_rows():
    rows = []
    for nm, use, rs in BRIDGES:
        rows.append(f"<tr><td><b>{nm}</b></td><td class='l'>{use}</td><td>{' '.join(rs)}</td><td>{' '.join(chord_name('C', r) for r in rs)}</td><td>{' '.join(chord_name('G', r) for r in rs)}</td></tr>")
    return "".join(rows)


def compare_rows():
    a, b = STATS["A1"], STATS["B"]
    a2 = STATS["A2"]
    return (f"<tr><td class='l'>Notes in the section</td><td>{a['notes']}</td><td>{b['notes']}</td></tr>"
            f"<tr><td class='l'>Notes a bar (average)</td><td>{dec(a['per_bar'], 2)}</td><td>{dec(b['per_bar'], 2)}</td></tr>"
            f"<tr><td class='l'>Highest note</td><td>{pname(a['high'])}</td><td>{pname(b['high'])}</td></tr>"
            f"<tr><td class='l'>Lowest note</td><td>{pname(a['low'])}</td><td>{pname(b['low'])}</td></tr>"
            f"<tr><td class='l'>Top note of a bar (average, MIDI number)</td><td>{dec(a['mean_high'], 2)}</td><td>{dec(b['mean_high'], 2)}</td></tr>"
            f"<tr><td class='l'>First chord and last chord</td><td>{bar_roman(1)} … {bar_roman(8)}</td><td>{bar_roman(17)} … {bar_roman(24)}</td></tr>")


def bridge_page(n, wm=False):
    mine = "".join("<tr><td style='height:17pt'></td><td></td><td></td><td></td><td></td></tr>" for _ in range(SEC_BARS))
    inner = (CSS_CC +
             f'<p style="margin:0 0 3pt;font-size:10.2pt;line-height:1.36">Step 5: write the bridge. The bridge is the B section: bars 17–24. After two A sections the listener knows your tune, so the bridge has to go somewhere new, '
             f'then lead back. Change at least two of the four things below, and end on V.</p>'
             f'<div class="cols" style="gap:9pt;align-items:flex-start"><div class="box acc-b" style="padding:4pt 9pt;flex:1"><span class="k">1 · New chords</span><p style="margin:0;font-size:9.2pt;line-height:1.3">Start on IV or vi, not I, and use a chord the A section never uses (the model uses iii).</p></div>'
             f'<div class="box" style="padding:4pt 9pt;flex:1"><span class="k">2 · A higher melody</span><p style="margin:0;font-size:9.2pt;line-height:1.3">Aim for the top of your range. The model’s bridge reaches G5, three notes above its A sections’ top.</p></div>'
             f'<div class="box" style="padding:4pt 9pt;flex:1"><span class="k">3 · A new rhythm</span><p style="margin:0;font-size:9.2pt;line-height:1.3">Use longer notes or a pattern the A section does not use: the model has {STATS["B"]["notes"]} notes in the bridge and {STATS["A1"]["notes"]} in the first A.</p></div>'
             f'<div class="box acc-b" style="padding:4pt 9pt;flex:1"><span class="k">4 · End on V</span><p style="margin:0;font-size:9.2pt;line-height:1.3">V wants to go home to I, so the last A feels like arriving.</p></div></div>'
             f'<div style="margin:3pt auto 2pt;width:80%">{D.body_svg(contour_body(1500, "contour page"))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1"><span class="k" style="margin-top:2pt">The first A and the bridge compared</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Measure</th><th>First A (bars 1–8)</th><th>Bridge (bars 17–24)</th></tr>{compare_rows()}</table></div>'
             f'<div style="flex:1.2"><span class="k" style="margin-top:2pt">Bridge chord templates (one chord a bar)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Name</th><th>Start</th><th>Roman numerals</th><th>In C</th><th>In G</th></tr>{bridge_rows()}</table></div></div>'
             f'<span class="k" style="margin-top:4pt">My bridge (key: ________ )</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Bar</th><th>Chord</th><th>Rhythm</th><th>Beat 1 note</th><th>Other notes</th></tr>'
             + "".join(f"<tr><td style='height:14pt'><b>{17 + i}</b></td><td></td><td></td><td></td><td></td></tr>" for i in range(SEC_BARS)) + '</table>'
             f'<div class="fl" style="margin:4pt 0 0;font-size:10pt"><b>My two contrasts:</b><span></span></div>')
    return D.page("Write the bridge", "STUDENT", "Class 3", inner, n, wm, name=True, key="bridge")


def mix_page(n, wm=False):
    def box(title, items, acc=False):
        return (f'<div class="box{" acc-b" if acc else ""}" style="padding:5pt 9pt"><span class="k">{title}</span>'
                + "".join(D.chk(c, 11, "font-size:10pt;line-height:1.3;margin-bottom:3pt") for c in items) + '</div>')
    inner = (f'<p style="margin:0 0 5pt;font-size:10.2pt;line-height:1.36">Step 6: put it together and mix. Copy your A section to bars 1, 9 and 25, write the second A’s closing ending, put the bridge at bar 17, then add chords and a bass. '
             f'Work through the boxes with headphones at a low volume, then check each one off.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div>'
             + box("Form and timing", [f"My song is {SONG_BARS} bars: A in bars 1–8, A in 9–16, B in 17–24 and A in 25–32.", "My project tempo matches my timing page, and one bar matches my clock check.",
                                       f"My bounce runs from bar 1 to the end of bar 32 (at 96 BPM, 80 s; see page {pg('timing')})."], True)
             + '<div style="height:6pt"></div>'
             + box("Chords and melody", ["Every chord is in my key and matches my Roman numerals.", "Every bar of my melody adds to 8 eighths.", "Beat 1 of every bar is a chord tone."])
             + '</div><div>'
             + box("The bridge", ["I can name two things that change in the bridge.", "The bridge ends on V.", "The last A comes back like arriving home."], True)
             + '<div style="height:6pt"></div>'
             + box("Mix", ["I can hear the melody, the chords and the bass.", "The master meter stays below 0 dBFS with plenty of room to spare.", "No part ends after bar 32 or starts late."])
             + '</div></div>'
             f'<div class="box" style="margin-top:6pt;padding:5pt 9pt"><span class="k">The listening test</span><p style="margin:0 0 3pt;font-size:10pt;line-height:1.36">Play the whole song with your eyes closed and '
             f'rate each part from 1 (weak) to 5 (very strong). Can you hear where each section starts? Is the bridge different? Does the last A feel like home? Write what you hear:</p>'
             f'<div class="fl" style="margin:2pt 0;font-size:10pt"><b>Sections:</b><span></span><b>Bridge:</b><span></span><b>Last A:</b><span></span></div></div>'
             f'<div class="box acc-b" style="margin-top:6pt;padding:5pt 9pt"><span class="k">Bounce</span>'
             + "".join(D.chk(c, 11, "font-size:10pt;margin-bottom:3pt") for c in [
                 "The bounce starts at bar 1 and ends at the end of bar 32.",
                 "MP3 or WAV bounced, and the .logicx project zipped.", f"Both files named {FILE_NAME}."]) + '</div>'
             f'<span class="k" style="margin-top:6pt">What I changed after the listening test</span>' + D.lines(7, 24))
    return D.page("Put it together: checklist", "STUDENT", "Class 3", inner, n, wm, name=True, key="mix")


# ================================================================ teacher pages: worked example and answer keys
def ex_prog_rows():
    return "".join(f"<tr><td><b>{lbl}</b></td><td>{a}–{b}</td><td>{' '.join(PROG[sid])}</td><td>{' '.join(chord_name('C', r) for r in PROG[sid])}</td></tr>" for lbl, sid, a, b in FORM)


def ex_len_rows():
    return "".join(f"<tr><td><b>{t}</b></td><td>{dec(bar_len(t), 3)}</td><td>{dec(SEC_BARS * bar_len(t), 3)}</td><td>{dec(SONG_BARS * bar_len(t), 3)}</td></tr>" for t in LEN_TEMPOS)


def example_page(n, wm=False):
    qs = " ".join(f"{i + 1}. {q}" for i, q in enumerate(EX_QUESTIONS))
    inner = (f'<style>table.ec td {{ text-align: center; }}</style>'
             f'<p style="margin:0 0 4pt;font-size:10pt">An <b>invented plan on paper</b>: a song at {EX_BPM} BPM, built from the model tune. No audio is included. '
             f'Student projects will differ.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box"><span class="k">1 · A weak plan</span><p style="margin:0;font-size:10.2pt">{EX_WEAK}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.2pt">It names no tempo, no key, no form, no chords and no bridge.</p></div>'
             f'<div class="box acc-b"><span class="k">2 · A clear plan</span><p style="margin:0;font-size:8.2pt;line-height:1.26">{EX_STRONG}</p></div></div>'
             f'{D.H2("3 · The form map")}'
             f'<div style="margin:1pt auto 3pt;width:92%">{D.body_svg(form_body(1600, "form page"))}</div>'
             f'{D.H2("4 · The chords, section by section (C major)")}'
             f'<table class="t ec" style="font-size:8.8pt;line-height:1.14"><tr><th>Section</th><th>Bars</th><th>Roman numerals</th><th>Chords in C major</th></tr>{ex_prog_rows()}</table>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:4pt"><div style="flex:0 0 3.3in"><table class="t ec" style="font-size:8.8pt;line-height:1.14"><tr><th>BPM</th><th>One bar (s)</th><th>8 bars (s)</th><th>32 bars (s)</th></tr>{ex_len_rows()}</table></div>'
             f'<div style="flex:1"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">What to point out</span><p style="margin:0;font-size:9.4pt;line-height:1.34">The A sections share their first four bars of chords. '
             f'The first A ends on V and the second on I. The bridge starts on IV, so the listener hears new harmony at bar 17, and it ends on V so bar 25 feels like arriving.</p></div>'
             f'<div class="box" style="padding:5pt 9pt;margin-top:4pt"><span class="k">5 · Three feedback questions (invented)</span><p style="margin:0;font-size:9.4pt;line-height:1.32">{qs}</p></div></div></div>')
    return D.page("Worked example · a plan at 96 BPM", "EXAMPLE", "Teacher", inner, n, wm, ak=True, key="example")


AA_CSS = '<style>table.aa td, table.aa th { padding: 5pt 7pt; font-size: 10.6pt; } p.small { font-size: 9.6pt !important; line-height: 1.36; }</style>'


def answers_page(n, wm=False):
    t1 = "".join(f"<tr><td class='l'>{i + 1}. {lbl}</td><td><b>{dec(fn(), 3)}</b></td></tr>" for i, (lbl, fn) in enumerate(TRY_TIMING))
    t1 += "".join(f"<tr><td class='l'>{len(TRY_TIMING) + i + 1}. Bars in {s} seconds at {b} BPM = {s} × {b} ÷ 240</td><td><b>{fmt_s(bars_in(s, b))}</b></td></tr>" for i, (s, b) in enumerate(TRY_BARS))
    t2 = "".join(f"<tr><td class='l'>{i + 1}. {q}</td><td><b>{a}</b></td></tr>" for i, (q, a) in enumerate(form_quiz()))
    t3 = "".join(f"<tr><td><b>{r}</b></td><td>{chord_name('G', r)}</td><td>{' '.join(triad_letters('G', r))}</td><td>{triad_quality('G', r)}</td></tr>" for r in CHORD_TRY)
    inner = (CSS_CC + AA_CSS +
             f'<p style="margin:0 0 4pt;font-size:10pt">Answer keys, part 1 of 2: the timing, form and chord worksheets. Every answer is computed from the same numbers as the student pages.</p>'
             f'<span class="k" style="margin-top:2pt">Timing page (page {D.IX("timing")}): Try it</span>'
             f'<table class="t cc aa" style="margin-top:1pt"><tr><th>Question</th><th>Answer</th></tr>{t1}</table>'
             f'<p class="small" style="margin:1pt 0 3pt;font-size:8.8pt">Seconds per bar at 120 BPM = 240 ÷ 120 = 2; 32 bars = 32 × 2 = 64; 24 bars at 96 BPM = 24 × 2.5 = 60. Bars from seconds: 40 × 120 ÷ 240 = 20 and 60 × 96 ÷ 240 = 24.</p>'
             f'<span class="k" style="margin-top:3pt">Form page (page {D.IX("form")}): Try it</span>'
             f'<table class="t cc aa" style="margin-top:1pt"><tr><th>Question</th><th>Answer</th></tr>{t2}</table>'
             f'<p class="small" style="margin:1pt 0 3pt;font-size:8.8pt">My form map, at any tempo: the sections start at bars 1, 9, 17 and 25 and end at the end of bars 8, 16, 24 and 32; each section lasts 8 × 240 ÷ BPM seconds. At 96 BPM they start at 0, 20, 40 and 60 s and the song ends at 80 s.</p>'
             f'<span class="k" style="margin-top:3pt">Chord page (page {D.IX("chords")}): stack thirds in G major (G A B C D E F#)</span>'
             f'<table class="t cc aa" style="margin-top:1pt"><tr><th>Roman numeral</th><th>Chord</th><th>Notes (root, third, fifth)</th><th>Quality</th></tr>{t3}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.8pt">Each chord takes every other note of the scale from its root. The iii chord is B D F#, which is why it has a sharp. Em is the vi chord in G major, and Am is the vi chord in C major.</p>')
    return D.page("Answer keys · part 1 of 2", "ANSWER KEY", "Teacher", inner, n, wm, ak=True, key="answers")


def answers2_page(n, wm=False):
    q = "".join(f"<tr><td class='l'>{i + 1}. {a}</td><td class='l'><b>{b}</b></td></tr>" for i, (a, b) in enumerate(melody_quiz()))
    tr = "".join(f"<tr><td><b>{p}</b></td><td>{midi(p)}</td><td>{midi(p) + KEY_SHIFT['G']}</td><td><b>{transpose_pitch(p, KEY_SHIFT['G'])}</b></td></tr>" for p in TRANS_TRY)
    rh = "".join(f"<tr><td class='l'>{i + 1}. {' + '.join(str(x) for x in r)}</td><td>{sum(r)}</td><td><b>{'yes' if sum(r) == EIGHTHS_BAR else ('no: ' + str(abs(EIGHTHS_BAR - sum(r))) + (' too many' if sum(r) > EIGHTHS_BAR else ' short'))}</b></td></tr>" for i, r in enumerate(RHYTHM_TRY))
    inner = (CSS_CC + AA_CSS +
             f'<p style="margin:0 0 4pt;font-size:10pt">Answer keys, part 2 of 2: the model tune, the key change and the rhythm sums, then a quick way to check a student’s song.</p>'
             f'<span class="k" style="margin-top:2pt">The model tune (page {D.IX("melody")}): Try it</span>'
             f'<table class="t cc aa" style="margin-top:1pt"><tr><th>Question</th><th>Answer</th></tr>{q}</table>'
             f'<span class="k" style="margin-top:4pt">Moving down 5 semitones (page {D.IX("chart4")}): Try it</span>'
             f'<table class="t cc aa" style="margin-top:1pt"><tr><th>C major note</th><th>Number (C4 = 60)</th><th>Number − 5</th><th>G major note</th></tr>{tr}</table>'
             f'<span class="k" style="margin-top:4pt">Does it add up? (page {D.IX("write")})</span>'
             f'<table class="t cc aa" style="margin-top:1pt"><tr><th>Bar rhythm (eighths)</th><th>Sum</th><th>Adds to 8?</th></tr>{rh}</table>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:5pt 9pt"><span class="k">A quick check of a student’s song</span><ol style="margin:0 0 0 12pt;padding:0">'
             f'<li style="font-size:9.8pt;line-height:1.34">Count the bars: A at 1–8, A at 9–16, B at 17–24 and A at 25–32. The bounce should last 32 × 240 ÷ BPM seconds, which is 80 s at 96 BPM.</li>'
             f'<li style="font-size:9.8pt;line-height:1.34">Add the lengths in a bar of the written melody: they must make 8 eighths.</li>'
             f'<li style="font-size:9.8pt;line-height:1.34">Compare the beat-1 note of each bar with the three notes of its chord.</li>'
             f'<li style="font-size:9.8pt;line-height:1.34">Listen for the first A ending on V and the second A ending on I, and ask which two things changed in the bridge.</li></ol></div>')
    return D.page("Answer keys · part 2 of 2", "ANSWER KEY", "Teacher", inner, n, wm, ak=True, key="answers2")


PAGES = {"howto": howto_page, "overview": overview_page, "setup": setup_page, "example": example_page, "answers": answers_page, "answers2": answers2_page,
         "timing": timing_page, "form": form_page, "chords": chords_page, "chart1": chart1_page, "chart2": chart2_page, "chart3": chart3_page, "chart4": chart4_page,
         "melody": melody_page, "write": write_page, "bridge": bridge_page, "mix": mix_page}


def vocab8_page(n, wm=False):
    cells = "".join(
        f'<div class="box" style="padding:6pt 8pt 4pt"><p style="margin:0 0 2pt;font-size:10.8pt;line-height:1.3"><b style="font-family:Oswald;font-size:12.5pt;'
        f'text-transform:uppercase;letter-spacing:.02em">{a}</b> — {b}</p>'
        f'<div class="fl" style="margin:17pt 0 15pt"><b>In my own words:</b><span></span></div>'
        f'<div class="fl" style="margin:0 0 8pt"><b>{VOCAB_PROMPT}</b><span></span></div></div>' for a, b in VOCAB)
    inner = (f'<p style="font-size:11.4pt;margin:0 0 7pt">The eight words from your project sheet, with definitions. Rewrite each in your '
             f'own words, then show where it happens in your own project.</p><div style="display:grid;grid-template-columns:1fr 1fr;gap:8pt">{cells}</div>')
    return D.page("Key vocabulary", "STUDENT", "Vocabulary", inner, n, wm, name=True, key="vocab")


PAGES["vocab"] = vocab8_page


def proj2_roomy(n, wm=False):
    """The shared requirements-and-steps page at a larger size, so the page does not end with a wide blank band (the shared builder stays untouched)."""
    global PROJ_SIZE
    old = PROJ_SIZE
    PROJ_SIZE = 11.3
    try:
        return D.proj2_page(n, wm)
    finally:
        PROJ_SIZE = old


PAGES["proj2"] = proj2_roomy

def alpha_bbox(path):
    from PIL import Image
    import numpy as np
    a = np.array(Image.open(path).convert("RGBA"))[..., 3]
    ys, xs = np.where(a > 10)
    return xs.min(), ys.min(), xs.max(), ys.max()


DANGLING = {"a", "an", "the", "of", "to", "at", "in", "on", "for", "and", "or", "with", "your", "each", "every", "their", "its", "from", "by",
            "as", "is", "are", "that", "than", "but", "my", "then", "this", "these", "those", "into", "than", "so"}


def truncated(b):
    """A bullet that ends mid-sentence: ends in a possessive 's, a dangling article, preposition or conjunction, or a comma or colon."""
    last = re.sub(r"[^\w’']", "", b.split()[-1]).lower()
    if b.endswith("& a"):          # the count 1 e & a ends in the letter a
        return False
    return b.endswith(("’s", "'s", ",", ":", "…")) or last in DANGLING



TRANSPARENT_JS = r"""
const { chromium } = require('playwright');
const url = require('url');
const fs = require('fs');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch();
  for (const j of jobs) {
    const page = await browser.newPage({ viewport: { width: j.width, height: j.height } });
    await page.goto(url.pathToFileURL(j.html).href, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: j.png, omitBackground: true, clip: { x: 0, y: 0, width: j.width, height: j.height } });
    await page.close();
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
"""
def drawing_edge_errors():
    """Rendered-pixel check: every reusable drawing, rendered alone on a TRANSPARENT ground at the size it is used, has no inked pixel
    (alpha above 8) within 4 px of any of its four edges, and is not empty."""
    from PIL import Image
    import numpy as np
    import json
    errs = []
    bd = D.build_dir()
    jobs = []
    allk = {**{k: v for k, v in DRAWINGS.items() if k != "hero"}, **PAGE_DRAWINGS}
    for k, fn in allk.items():
        svg = D.body_svg(fn())
        vw, vh = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg).groups())
        w = 1400
        h = int(round(w * vh / vw)) + 2
        html = (f'<!doctype html><html><head><meta charset="utf-8"><style>{D.font_css()}html,body{{margin:0;background:transparent}}</style></head>'
                f'<body><div style="width:{w}px;height:{h}px;overflow:hidden;background:transparent">{svg}</div></body></html>')
        hp = D.write(f"tr-{k}.html", html)
        jobs.append({"html": hp, "png": os.path.join(bd, f"tr-{k}.png"), "width": w, "height": h})
    jp = D.write("tr-jobs.json", json.dumps(jobs))
    js = D.write("tr.js", TRANSPARENT_JS)
    subprocess.run(["node", js, jp], check=True, env=D.node_env())
    for j in jobs:
        k = os.path.basename(j["png"])[3:-4]
        a = np.array(Image.open(j["png"]).convert("RGBA"))[..., 3]
        if (a > 8).sum() == 0:
            errs.append(f"drawing '{k}' rendered empty on a transparent ground")
            continue
        e = 4
        for side, strip in (("top", a[:e, :]), ("bottom", a[-e - 2:-2, :]), ("left", a[:, :e]), ("right", a[:, -e:])):
            if strip.max() > 8:
                errs.append(f"drawing '{k}' has ink within {e}px of its {side} edge when rendered alone on a transparent ground (clipped art)")
    return errs
def class_set(badge):
    m = re.fullmatch(r"Class(?:es)? (\d)(?:–(\d))?", badge)
    if not m:
        return None
    return set(range(int(m.group(1)), int(m.group(2) or m.group(1)) + 1))
def badge_errors(flat):
    """Every page badge that names classes agrees with the pacing page's student-page lists, and is printed on the page."""
    errs = []
    for k, bd in BADGE.items():
        want = class_set(bd)
        have = {d["n"] for d in PACING if k in d["pages"]}
        if want != have:
            errs.append(f"class badge of page {pg(k)} ({k}) says '{bd}' but the pacing page lists it in classes {sorted(have)}")
        if bd not in flat[D.IX(k) - 1]:
            errs.append(f"page {pg(k)} ({k}): badge '{bd}' is not printed on it")
    for d in PACING:
        for k in d["pages"]:
            if k not in BADGE and k not in ("proj1", "proj2", "proj3", "vocab", "rubric", "reflect"):
                errs.append(f"class {d['n']} lists page '{k}', which has no class badge")
    return errs
STEP_REF = re.compile(r"\bStep (\d+)\b(?:: ([A-Za-z][A-Za-z &;]*))?")


def step_ref_errors(text, where):
    """Every capital 'Step N' is one of the project sheet's steps (1..7); when it is followed by a name ('Step 4: swing it') the name is that step's.
    A lower-case 'step N' that is not a grid step ('grid step 6') can only be the last step (the feedback planner says 'step 7')."""
    errs = []
    text = re.sub(r"\s+", " ", text)
    names = [re.sub(r"&amp;", "&", n).lower() for n in STEP_NAMES]
    for m in STEP_REF.finditer(text):
        n = int(m.group(1))
        if not 1 <= n <= len(STEPS):
            errs.append(f"{where}: 'Step {n}' is not a step on the project sheet (1 to {len(STEPS)})")
            continue
        nm = (m.group(2) or "").strip().lower().replace("&amp;", "&")
        if nm and not names[n - 1].startswith(nm.rstrip(".")) and not nm.startswith(names[n - 1]):
            errs.append(f"{where}: 'Step {n}: {nm}' does not match the project sheet's Step {n} ({names[n - 1]})")
    for m in re.finditer(r"(?<!grid )(?<![A-Za-z-])steps? (\d+)\b(?! of )", text):
        if int(m.group(1)) != len(STEPS) and "Step Sequencer" not in m.group(0):
            errs.append(f"{where}: '{m.group(0)}' is not a grid step (needs 'grid') and not the last project step")
    return errs

def edge_errors(path, label):
    """Rendered-pixel check: no art touching the image edges. The top rows and the left and right columns above the black band are
    white; the black band, if any, runs to the bottom edge; the blank strip above the band is no taller than 10% of the image."""
    from PIL import Image
    import numpy as np
    errs = []
    g = np.array(Image.open(path).convert("L"))
    h, w = g.shape
    dark = (g < 60).mean(axis=1)
    top = h
    while top > 0 and dark[top - 1] > 0.6:
        top -= 1
    if top == h:
        errs.append(f"{label}: no black band along the bottom edge")
        top = h - 1
    edge = max(6, w // 250)
    if g[:edge, :].min() < 215:
        errs.append(f"{label}: something touches the top edge")
    if g[:top - 4, :edge].min() < 215 or g[:top - 4, w - edge:].min() < 215:
        errs.append(f"{label}: something touches the left or right edge")
    rows = (g[:top, edge:w - edge].min(axis=1) > 225)
    run = 0
    y = top - 1
    while y >= 0 and rows[y]:
        run += 1
        y -= 1
    if run > 0.1 * h:
        errs.append(f"{label}: a blank band of {run}px sits above the black band (more than 10% of the image)")
    # art must keep clear of the band too: the last inked row above the band sits at least 8 px above it
    inked = np.where(g[:top - 2, edge:w - edge].min(axis=1) < 200)[0]
    if len(inked) and top - 1 - inked.max() < 8 and top != h - 1:
        errs.append(f"{label}: art touches the black band")
    return errs

def deck_art_transparent():
    """Deck art as PNGs with a transparent background (the slides are white, and a JPEG-recompressed white box would show as an off-white
    rectangle): every drawing in DRAWINGS rendered with the brand fonts at its own aspect ratio, nothing behind it."""
    import json
    bd = D.build_dir()
    jobs, out = [], {}
    for k, fn in DRAWINGS.items():
        w = DRAWING_PX.get(k, 2000)
        svg = D.body_svg(fn())
        vw, vh = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg).groups())
        h = int(round(w * vh / vw)) + 2
        html = (f'<!doctype html><html><head><meta charset="utf-8"><style>{D.font_css()}html,body{{margin:0;background:transparent}}</style></head>'
                f'<body><div style="width:{w}px;height:{h}px;overflow:hidden;background:transparent">{svg}</div></body></html>')
        hp = D.write(f"deck-{k}.html", html)
        p = os.path.join(bd, f"deck-{k}.png")
        jobs.append({"html": hp, "png": p, "width": w, "height": h})
        out[k] = (p, (w, h))
    jp = D.write("deck-jobs.json", json.dumps(jobs))
    js = D.write("tr.js", TRANSPARENT_JS)
    subprocess.run(["node", js, jp], check=True, env=D.node_env())
    return [], out


# ---- footer clearance: nothing in a page's content area may sit on the footer rule (shared dmp2.py stays untouched; patched here only)
FOOT_GAP = 8        # --check: smallest allowed gap (CSS px at the render scale, 96 per inch) between any content box and the footer rule
D.CSS += ".main { padding-bottom: 10px; }\n"       # reserves 10 px above the footer rule on every page; ruled lines and boxes end before it
GAP_JS = r"""
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.emulateMedia({ media: 'print' });
  const res = await page.evaluate(() => [...document.querySelectorAll('section.page')].map((s, i) => {
    const f = s.querySelector('.foot'), m = s.querySelector('.main');
    let gap = null, who = '';
    if (f && m) {
      const rule = f.getBoundingClientRect().top;
      let maxb = -1e9;
      m.querySelectorAll('*').forEach(el => {
        if (el.closest('svg') && el.tagName.toLowerCase() !== 'svg') return;
        const r = el.getBoundingClientRect();
        if (r.width && r.height && r.bottom > maxb) { maxb = r.bottom; who = el.tagName + '.' + el.className; }
      });
      gap = rule - maxb;
    }
    return { page: i + 1, key: s.dataset.key, gap: gap, who: who };
  }));
  require('fs').writeFileSync(process.argv[3], JSON.stringify(res));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
"""


def footer_gap_errors():
    """Rendered-DOM check: on every page of the product PDF and of the preview PDF, the lowest content box, ruled line or text block is at
    least FOOT_GAP px above the footer rule (the cover has no footer and is skipped)."""
    errs = []
    js = D.write("gap.js", GAP_JS)
    for name, label in (("resource.html", "PDF"), ("preview.html", "PREVIEW")):
        html = os.path.join(D.build_dir(), name)
        if not os.path.exists(html):
            errs.append(f"{name} missing: run python3 gen.py before --check")
            continue
        out = os.path.join(D.build_dir(), "gap-" + name + ".json")
        subprocess.run(["node", js, html, out], check=True, env=D.node_env())
        for o in json.load(open(out)):
            if o["gap"] is not None and o["gap"] < FOOT_GAP:
                errs.append(f"{label} page {o['page']} ({o['key']}): content ({o['who']}) ends {o['gap']:.1f}px above the footer rule (< {FOOT_GAP}px)")
    return errs
DECK_BOX_PAD_IN = 16 / 96        # --check: least padding below the last text line in any black box on a deck slide (16 px at the 1280 px slide scale)
NUM_WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7}

def dark_box_errors():
    """Rendered check on the deck PDF: for every black box (filled rectangle taller than 0.5 in) on every slide, the lowest text line inside it ends at least
    DECK_BOX_PAD_IN above the box's bottom edge (and no line crosses the edge)."""
    errs = []
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.enum.shapes import MSO_SHAPE
    prs = Presentation(D.P(f"{SLUG}-intro-deck.pptx"))
    pdf = D.P(f"{SLUG}-intro-deck.pdf")
    xml = subprocess.run(["pdftotext", "-bbox", pdf, "-"], capture_output=True, text=True, check=True).stdout
    pages = xml.split("<page ")[1:]
    if len(pages) != len(prs.slides):
        return [f"deck PDF has {len(pages)} pages but the deck has {len(prs.slides)} slides"]
    for i, (sl, pg_xml) in enumerate(zip(prs.slides, pages), start=1):
        words = [(float(a) / 72, float(b) / 72, float(c) / 72, float(d) / 72) for a, b, c, d in re.findall(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)"', pg_xml)]
        for sh in sl.shapes:
            try:
                dark = sh.fill.type == 1 and sh.fill.fore_color.rgb == RGBColor(0, 0, 0)
            except Exception:
                continue
            x0, y0, w, h = (sh.left / 914400, sh.top / 914400, sh.width / 914400, sh.height / 914400)
            if not dark or h < 0.5 or sh.auto_shape_type not in (MSO_SHAPE.RECTANGLE, MSO_SHAPE.ROUNDED_RECTANGLE):    # step-number circles are not boxes
                continue
            bottom = y0 + h
            ins = [wd for wd in words if x0 <= (wd[0] + wd[2]) / 2 <= x0 + w and wd[3] > y0 and wd[1] < bottom]
            if ins and max(wd[3] for wd in ins) > bottom - DECK_BOX_PAD_IN:
                errs.append(f"deck slide {i}: text in the black box at y {y0:.2f} in ends {max(wd[3] for wd in ins):.2f} in, within {DECK_BOX_PAD_IN * 96:.0f} px of the box bottom {bottom:.2f} in")
    return errs


def dark_box_page_errors():
    """Rendered-DOM check on the product and preview PDFs: text inside a dark (black or very dark) box on a page stays at least 8 px above the box's bottom edge."""
    errs = []
    js = D.write("dark.js", r"""
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.emulateMedia({ media: 'print' });
  const res = await page.evaluate(() => {
    const out = [];
    document.querySelectorAll('section.page').forEach((s, i) => {
      s.querySelectorAll('*').forEach(el => {
        const cs = getComputedStyle(el);
        const m = cs.backgroundColor.match(/rgba?\((\d+), (\d+), (\d+)(?:, ([\d.]+))?\)/);
        if (!m || (m[4] !== undefined && parseFloat(m[4]) < 0.5)) return;
        if (['TH', 'TD', 'TR', 'TABLE'].includes(el.tagName) || /\blv\b/.test(el.className)) return;
        if (+m[1] > 60 || +m[2] > 60 || +m[3] > 60) return;
        const r = el.getBoundingClientRect();
        if (r.height < 20 || r.width < 60) return;
        let low = -1e9;
        const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
        let n;
        while ((n = w.nextNode())) {
          if (!n.textContent.trim()) continue;
          const rg = document.createRange(); rg.selectNodeContents(n);
          Array.from(rg.getClientRects()).forEach(q => { if (q.bottom > low) low = q.bottom; });
        }
        if (low > -1e8) out.push({ page: i + 1, key: s.dataset.key, gap: r.bottom - low, cls: el.className });
      });
    });
    return out;
  });
  require('fs').writeFileSync(process.argv[3], JSON.stringify(res));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
""")
    for name, label in (("resource.html", "PDF"), ("preview.html", "PREVIEW")):
        html = os.path.join(D.build_dir(), name)
        if not os.path.exists(html):
            continue
        out = os.path.join(D.build_dir(), "dark-" + name + ".json")
        subprocess.run(["node", js, html, out], check=True, env=D.node_env())
        for o in json.load(open(out)):
            if o["gap"] < FOOT_GAP:
                errs.append(f"{label} page {o['page']} ({o['key']}): text in a dark box ({o['cls']}) ends {o['gap']:.1f}px above the box bottom (< {FOOT_GAP}px)")
    return errs



BADGE = {"timing": "Class 1", "form": "Class 1", "chords": "Class 1", "chart1": "Class 2", "chart2": "Class 2", "chart3": "Class 2", "chart4": "Class 2", "melody": "Class 2",
         "write": "Classes 2–3", "bridge": "Class 3", "mix": "Class 3", "present": f"Classes {CLASSES - 1}–{CLASSES}"}

FORBIDDEN_WORDS = ("cham" + "pagne", "toast", "cheers", "wine", "beer", "cocktail", "alcohol", "bub" + "bly", "church", "prayer", "pray ", "blessing", "holy", "sacred",
                   "religio", "god ", "santa", "christmas", "hanukkah", "chanukah", "kwanzaa", "sleigh", "reindeer", "ornament", "elf ", "elves", "sale", "shopping", "buy ", "lyrics are",
                   "priest", "virgin", "infant", "heavenly", "jesus", "savior", "saviour", "mother and child", "all is calm", "all is bright", "sleep in")
EXPECT_STEP = {"timing": {1}, "form": {1}, "chords": {2}, "chart1": {3}, "chart2": {3}, "chart3": set(), "chart4": {3}, "melody": {3}, "write": {4}, "bridge": {5}, "mix": {6}}
# the table rows the timing page prints (BPM: ms per beat, ms per eighth, s per bar, 8 bars, 32 bars), worked out by hand
WANT_TEMPO = {84: ("714.29", "357.14", "2.857", "22.857", "91.429"), 90: ("666.67", "333.33", "2.667", "21.333", "85.333"), 96: ("625.00", "312.50", "2.500", "20.000", "80.000"),
              100: ("600.00", "300.00", "2.400", "19.200", "76.800"), 108: ("555.56", "277.78", "2.222", "17.778", "71.111"), 120: ("500.00", "250.00", "2.000", "16.000", "64.000")}
WANT_LEN = {90: ["21.333", "42.667", "64.000", "85.333"], 96: ["20.000", "40.000", "60.000", "80.000"], 120: ["16.000", "32.000", "48.000", "64.000"]}
# hand-typed expectations for the model tune
WANT_FIRST = {"A1": ["E4", "A4", "F4", "D5", "E4", "A4", "D5", "G4"], "A2": ["E4", "A4", "F4", "D5", "E4", "F4", "D5", "C5"], "B": ["A4", "F5", "G5", "E5", "F5", "A4", "G5", "D5"]}
WANT_HIGHS = {"A1": [72, 69, 72, 74, 74, 72, 74, 74], "A2": [72, 69, 72, 74, 72, 72, 74, 72], "B": [77, 77, 79, 76, 77, 77, 79, 74]}
WANT_TONES = {"C": {"I": ["C", "E", "G"], "ii": ["D", "F", "A"], "iii": ["E", "G", "B"], "IV": ["F", "A", "C"], "V": ["G", "B", "D"], "vi": ["A", "C", "E"]},
              "G": {"I": ["G", "B", "D"], "ii": ["A", "C", "E"], "iii": ["B", "D", "F#"], "IV": ["C", "E", "G"], "V": ["D", "F#", "A"], "vi": ["E", "G", "B"]}}
WANT_NAMES = {"C": ["C", "Dm", "Em", "F", "G", "Am"], "G": ["G", "Am", "Bm", "C", "D", "Em"]}
SLIDE_PAGE_REFS = ((4, "form"), (5, "timing"), (6, "chords"), (7, "chart1"), (7, "chart4"), (8, "melody"), (9, "logicref"), (10, "chart4"), (11, "write"), (12, "bridge"), (13, "bridge"), (14, "mix"))
# (index into SLIDES, page the speaker notes must name)


def svg_count(svg, cls):
    return len(re.findall(rf'class="{cls}"', svg))


def verify_content():
    errs = []
    counts = dict(goals=(GOALS, 4), vocab=(VOCAB, 8), reqs=(REQS, 7), steps=(STEPS, 7), tips=(TIPS, 4), check=(CHECK, 6),
                  rubric=(RUBRIC, 5), struggles=(STRUGGLES, 4), resources=(RESOURCES, 5), slides=(SLIDES, 18), plan=(PLAN, 30),
                  logic=(LOGIC_REF, 8), sections=(FORM, 4), chartC=(CHART_C, 32), chartG=(CHART_G, 32), phrases=(PHRASES, 7), bridges=(BRIDGES, 3))
    for nm, (lst, nexp) in counts.items():
        if len(lst) != nexp:
            errs.append(f"{nm}: {len(lst)} items, expected {nexp}")
    if RUBRIC_TOTAL != 25 or LEVELS != [1, 2, 3, 4, 5] or len(RUBRIC_SHORT) != 5:
        errs.append("rubric is /25, levels 1-5")
    if FILE_NAME not in CHECK[2]:
        errs.append("file name format must be on the checklist")
    if [w for w, _ in VOCAB] != ["Form", "AABA", "Bridge", "Chord progression", "Roman numeral", "Chord tone", "Transposition", "Tempo (BPM)"]:
        errs.append("vocabulary: form, AABA, bridge, chord progression, Roman numeral, chord tone, transposition, tempo")
    if set(TAGS) & {"Holiday", "Student Practice", "Theme", "Seasonal"} or "Performing Arts" in SUBJECTS:
        errs.append("tags and subjects must not be headings")
    if len(LISTING_TITLE) > 80 or "Logic Pro" not in LISTING_TITLE[:30]:
        errs.append("listing title: at most 80 characters, 'Logic Pro' in the first 30")
    for w in ("new year", "winter", "holiday", "christmas", "hanukkah", "chanukah", "sleigh", "carol", "snow", "eve ", "bells", "gift", "wrap", "season", "festive", "jolly", "night"):
        if w in LISTING_TITLE.lower():
            errs.append(f"the listing title must not hold the seasonal word {w}")
    if PRICE != "9.00":
        errs.append("price $9.00")
    if len(STEP_NAMES) != len(STEPS) or any(not s.startswith(f"<b>{nm}</b>") for s, nm in zip(STEPS, STEP_NAMES)):
        errs.append("STEPS must start with the bold names in STEP_NAMES (the pages cite them)")
    # ---- the tempo arithmetic for 4/4, by hand first
    if [spb(b) for b in (60, 96, 120)] != [Fraction(1), Fraction(5, 8), Fraction(1, 2)] or float(ms(spb(96))) != 625.0:
        errs.append("seconds per beat = 60 / BPM: 1 at 60, 5/8 at 96 (625 ms), 1/2 at 120")
    if bar_len(96) != Fraction(5, 2) or bar_len(120) != 2 or bar_len(90) != Fraction(8, 3) or abs(float(bar_len(90)) - 2.6666666666666665) > 1e-12:
        errs.append("a bar of 4/4 = 4 x 60 / BPM = 240 / BPM: 2.5 s at 96, 2 s at 120, 8/3 s at 90")
    if eighth_len(96) != Fraction(5, 16) or 2 * eighth_len(96) != spb(96) or EIGHTHS_BAR * eighth_len(96) != bar_len(96) or ms(eighth_len(96)) != Fraction(625, 2):
        errs.append("one eighth = 30 / BPM (312.5 ms at 96 BPM); a beat holds 2 eighths and a bar holds 8")
    if (BEATS_BAR, EIGHTHS_BAR, SEC_BARS, SONG_BARS, N_SEC) != (4, 8, 8, 32, 4) or SEC_BARS * N_SEC != SONG_BARS:
        errs.append("4 beats and 8 eighths a bar; 4 sections of 8 bars = 32 bars")
    from decimal import Decimal, ROUND_HALF_UP
    f_ = lambda x, nd: str(Decimal(x).quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP))
    for b in TEMPOS:
        got = (dec(ms(spb(b)), 2), dec(ms(eighth_len(b)), 2), dec(bar_len(b), 3), dec(SEC_BARS * bar_len(b), 3), dec(SONG_BARS * bar_len(b), 3))
        if got != WANT_TEMPO[b]:
            errs.append(f"timing row at {b} BPM is {got}, expected {WANT_TEMPO[b]}")
        if bar_len(b) != BEATS_BAR * spb(b) or abs(float(bar_len(b)) - 240.0 / b) > 1e-12 or SONG_BARS * bar_len(b) != Fraction(7680, b) or SEC_BARS * bar_len(b) != Fraction(1920, b):
            errs.append(f"bar = 240 / BPM, 8 bars = 1920 / BPM and 32 bars = 7680 / BPM at {b} BPM")
        if (f_(Decimal(60000) / Decimal(b), 2), f_(Decimal(30000) / Decimal(b), 2), f_(Decimal(240) / Decimal(b), 3), f_(Decimal(1920) / Decimal(b), 3), f_(Decimal(7680) / Decimal(b), 3)) != WANT_TEMPO[b]:
            errs.append(f"independent decimal method disagrees at {b} BPM")
    for t in LEN_TEMPOS:
        if [dec(nb * bar_len(t), 3) for nb in LEN_BARS] != WANT_LEN[t] or any(abs(float(nb * bar_len(t)) - nb * 240.0 / t) > 1e-9 for nb in LEN_BARS):
            errs.append(f"lengths of 8, 16, 24 and 32 bars at {t} BPM")
        for nb in LEN_BARS:
            if bars_in(nb * bar_len(t), t) != nb:
                errs.append(f"seconds x BPM / 240 gives the bars back at {t} BPM")
    if rnd(Fraction(5, 2), 0) != 3 or dec(Fraction(60, 96), 5) != "0.62500" or dec(ms(spb(96)), 2) != "625.00" or dec(SONG_BARS * bar_len(96), 2) != "80.00":
        errs.append("96 BPM: 60/96 = 0.625 s = 625 ms; 32 bars = 80 s")
    if [fmt_s(bar_start(96, b)) for b in (1, 9, 17, 25, 33)] != ["0", "20", "40", "60", "80"] or [fmt_s(bar_start(120, b)) for b in (1, 9, 17, 25, 33)] != ["0", "16", "32", "48", "64"]:
        errs.append("section starts at 96 BPM: 0, 20, 40, 60 s and the end at 80 s")
    if [dec(ms(d * eighth_len(EX_BPM)), 2) for d in NOTE_VALUES] != ["312.50", "625.00", "937.50", "1250.00", "1875.00", "2500.00"] or 8 * eighth_len(96) != bar_len(96):
        errs.append("note values at 96 BPM: eighth 312.50, quarter 625.00, dotted quarter 937.50, half 1250.00, dotted half 1875.00, whole 2500.00 ms")
    if [fn() for _, fn in TRY_TIMING] != [2, 64, 60] or [bars_in(s, b) for s, b in TRY_BARS] != [20, 24] or [a for _, a in form_quiz()] != ["8", "17", "40", "24", "64", "25"]:
        errs.append("worksheet answers: 2 s, 64 s, 60 s; 20 and 24 bars; 8, 17, 40, 24, 64, 25")
    if not 84 <= EX_BPM <= 120 or min(TEMPOS) < 80 or max(TEMPOS) > 125:
        errs.append("the project tempo is about 84-120 BPM")
    # ---- the keys
    for k in KEYS:
        pcs = scale_pcs(k)
        if pcs != [(_PC[nm[0]] + (1 if "#" in nm else 0)) % 12 for nm in SCALE_NAMES[k]] or sorted(pcs) != sorted(set(pcs)) or len(pcs) != 7:
            errs.append(f"scale of {k}: spelling and semitone pattern disagree")
    if scale_pcs("C") != [0, 2, 4, 5, 7, 9, 11] or scale_pcs("G") != [7, 9, 11, 0, 2, 4, 6] or KEY_SHIFT["G"] != -5 or (TONIC_PC["G"] - TONIC_PC["C"]) % 12 != 7:
        errs.append("C major = C D E F G A B; G major = G A B C D E F# (one sharp); G is C moved down 5 semitones (up 7)")
    # ---- the model tune: bars add up, every pitch in its key, sections, transposition
    for k, ch in CHARTS.items():
        if len(ch) != SONG_BARS or any(sum(d for _, d in bar) != EIGHTHS_BAR for bar in ch):
            errs.append(f"chart in {k}: 32 bars of 8 eighths")
        if any(d not in LEN_NAMES for bar in ch for _, d in bar):
            errs.append(f"chart in {k}: a length without a name")
        bad = [p for p, _, _ in chart_notes(ch) if pc_of(p) not in scale_pcs(k)]
        if bad:
            errs.append(f"chart in {k}: notes out of key {sorted(set(bad))}")
        if any(not re.fullmatch(r"[A-G]#?\d", p) for p, _, _ in chart_notes(ch)):
            errs.append(f"chart in {k}: a pitch name is not a letter, an optional # and an octave")
    cn, gn = chart_notes(CHART_C), chart_notes(CHART_G)
    if [midi(a[0]) - midi(b[0]) for a, b in zip(cn, gn)] != [5] * len(cn) or [(a[1], a[2]) for a in cn] != [(b[1], b[2]) for b in gn] or len(cn) != len(gn):
        errs.append("G major must be C major moved down 5 semitones, with the same starts and lengths")
    if CHART_G[:8] != TYPED_G_A1:
        errs.append("the hand-typed G major A section does not match the transposed chart")
    if SEC_A2[:4] != SEC_A1[:4] or SEC_A3 != SEC_A2 or SEC_A2[4:] == SEC_A1[4:] or SEC_B in (SEC_A1, SEC_A2):
        errs.append("A2 shares bars 1-4 with A1 and has its own ending; A3 is A2; the bridge is different")
    if [STATS[s]["notes"] for s in SEC_IDS] != [28, 26, 23, 26] or N_NOTES != 103 or N_G != 103 or len(cn) != 103:
        errs.append("note counts: 28 + 26 + 23 + 26 = 103 notes in each key")
    for sid in ("A1", "A2", "B"):
        if [first_note(CHART_C, a) for a in range([f[2] for f in FORM if f[1] == sid][0], [f[3] for f in FORM if f[1] == sid][0] + 1)] != WANT_FIRST[sid]:
            errs.append(f"beat-1 notes of section {sid}")
        if bar_highs(sec_bars(CHART_C, sid)) != WANT_HIGHS[sid]:
            errs.append(f"highest note of each bar in section {sid}")
    if pname(LOW_C) != "E4" or pname(HIGH_C) != "G5" or pname(LOW_G) != "B3" or pname(HIGH_G) != "D5" or (HIGH_C - LOW_C, HIGH_G - LOW_G) != (15, 15):
        errs.append("range: E4 to G5 in C major, B3 to D5 in G major (15 semitones)")
    if (ROLL_RANGE["C"][1] - ROLL_RANGE["C"][0] + 1, ROLL_RANGE["G"][1] - ROLL_RANGE["G"][0] + 1) != (16, 16) or ROLL_RANGE["C"] != (LOW_C, HIGH_C) or ROLL_RANGE["G"] != (LOW_G, HIGH_G):
        errs.append("the roll rows are exactly the range of the chart in each key")
    if [pname(max(midi(p) for p, _ in sec_bars(CHART_C, "A1")[i])) for i in (0, 3)] != ["C5", "D5"]:
        errs.append("bar highs of the first A")
    if CHART_C[15] != [("C5", 8)] or CHART_C[31] != [("C5", 8)]:
        errs.append("bars 16 and 32 are one long C5")
    # ---- chords: stacking thirds, Roman numerals, upper/lower case, chord tones on the strong beats
    for k in KEYS:
        for r in ROMANS:
            if triad_letters(k, r) != WANT_TONES[k][r]:
                errs.append(f"chord tones of {r} in {k}: {triad_letters(k, r)}")
            ps = triad_pcs(k, r)
            if [(_PC[nm[0]] + (1 if "#" in nm else 0)) % 12 for nm in triad_letters(k, r)] != ps:
                errs.append(f"{r} in {k}: letters and pitch classes disagree")
            if not roman_case_ok(k, r):
                errs.append(f"{r} in {k}: upper case must mean major and lower case minor")
        if [chord_name(k, r) for r in ROMANS] != WANT_NAMES[k]:
            errs.append(f"chord names in {k}: {[chord_name(k, r) for r in ROMANS]}")
    if [triad_quality("C", r) for r in ROMANS] != ["major", "minor", "minor", "major", "major", "minor"]:
        errs.append("qualities I ii iii IV V vi: major, minor, minor, major, major, minor")
    if any(len(v) != 8 for v in PROG.values()) or len(CHORDS) != SONG_BARS or PROG["A1"][:4] != PROG["A2"][:4] or PROG["A1"][-1] != "V" or PROG["A2"][-1] != "I" or PROG["B"][0] != "IV" or PROG["B"][-1] != "V" or PROG["A3"] != PROG["A2"]:
        errs.append("progressions: A1 and A2 share bars 1-4; A1 ends on V, A2 and A3 on I; the bridge starts on IV and ends on V")
    if ROMAN_COUNT != {"I": 8, "ii": 3, "iii": 1, "IV": 7, "V": 8, "vi": 5} or sum(ROMAN_COUNT.values()) != SONG_BARS or PROG["A1"] != ["I", "vi", "IV", "V", "I", "vi", "ii", "V"]:
        errs.append("the model's chords: I 8, ii 3, iii 1, IV 7, V 8, vi 5 = 32")
    for nm, _, rs in PHRASES:
        if len(rs) != 4 or any(r not in DEG for r in rs):
            errs.append(f"phrase {nm}: four Roman numerals from the table")
        if nm.startswith("Q") and rs[-1] != "V" or nm.startswith("R") and rs[-1] != "I":
            errs.append(f"phrase {nm}: open phrases end on V, closed ones on I")
    if PHRASES[0][2] != PROG["A1"][:4] or PHRASES[3][2] != PROG["A1"][4:] or PHRASES[5][2] != PROG["A2"][4:]:
        errs.append("the model's phrases are P1, Q1 and R1")
    for nm, _, rs in BRIDGES:
        if len(rs) != 8 or rs[-1] != "V" or rs[0] == "I" or any(r not in DEG for r in rs):
            errs.append(f"bridge template {nm}: eight Roman numerals, not starting on I, ending on V")
    if BRIDGES[0][2] != PROG["B"]:
        errs.append("bridge template B1 is the model's bridge")
    for key in KEYS:
        ch = CHARTS[key]
        for b in range(1, SONG_BARS + 1):
            ps = triad_pcs(key, bar_roman(b))
            if pc_of(first_note(ch, b)) not in ps:
                errs.append(f"bar {b} in {key}: the beat-1 note {first_note(ch, b)} is not a tone of its chord {bar_roman(b)}")
            b3 = beat3_note(ch, b)
            if b3 and pc_of(b3) not in ps:
                errs.append(f"bar {b} in {key}: the beat-3 note {b3} is not a chord tone")
        if all_passing(ch, key) != all_passing(CHART_C, "C") and key == "C":
            errs.append("passing notes")
    if [(b, t) for b, _, t in PASS_C if t in (0, 4)]:
        errs.append("every note that is not a chord tone must start off beats 1 and 3")
    if (len(B3_NOTES), len(B3_CT), len(PASS_C)) != (30, 30, 11) or [b for b, _, _ in PASS_C] != [1, 2, 5, 6, 7, 9, 10, 18, 20, 25, 26]:
        errs.append(f"strong-beat counts: beat 3 starts a note in {len(B3_NOTES)} bars, {len(B3_CT)} chord tones; {len(PASS_C)} passing notes in bars {[b for b, _, _ in PASS_C]}")
    # ---- the bridge contrasts: numbers the text quotes
    a, b_ = STATS["A1"], STATS["B"]
    if (pname(a["high"]), pname(b_["high"]), pname(a["low"]), pname(b_["low"])) != ("D5", "G5", "E4", "A4") or a["mean_high"] != Fraction(581, 8) or b_["mean_high"] != 77 or dec(BRIDGE_LIFT, 1) != "4.4":
        errs.append("bridge numbers: highest D5 vs G5, lowest E4 vs A4, top notes average 72.625 vs 77 (4.4 semitones higher)")
    if dec(a["per_bar"], 2) != "3.50" or dec(b_["per_bar"], 2) != "2.88" or bar_roman(17) != "IV" or bar_roman(24) != "V" or bar_roman(1) != "I":
        errs.append("notes a bar: 3.50 in the first A and 2.88 in the bridge; the bridge starts on IV and ends on V")
    if [h for h in HIGHS[:16] + HIGHS[24:]] and (min(HIGHS[:16] + HIGHS[24:]), max(HIGHS[:16] + HIGHS[24:])) != (69, 74) or sum(1 for h in WANT_HIGHS["B"] if h >= 77) != 6:
        errs.append("the A sections' top notes stay between A4 and D5; six of the bridge's eight bars reach F5 or G5")
    # ---- worksheets
    if [(sum(r), sum(r) == EIGHTHS_BAR) for r in RHYTHM_TRY] != [(8, True), (9, False), (8, True), (7, False)] or any(sum(r) != EIGHTHS_BAR for r in RHYTHMS):
        errs.append("rhythm worksheet: 8 yes, 9 no, 8 yes, 7 no; every offered pattern adds to 8")
    if [transpose_pitch(p, -5) for p in TRANS_TRY] != ["B3", "D4", "G4", "F#4", "E4", "C4"]:
        errs.append("transposition worksheet: E4 G4 C5 B4 A4 F4 down 5 = B3 D4 G4 F#4 E4 C4")
    if [(chord_name("G", r), "".join(triad_letters("G", r))) for r in CHORD_TRY] != [("G", "GBD"), ("Am", "ACE"), ("Bm", "BDF#"), ("C", "CEG"), ("D", "DF#A"), ("Em", "EGB")]:
        errs.append("chord worksheet in G major")
    # ---- the drawings
    fm = form_body(1600, "f check")[0]
    if svg_count(fm, "sec") != 4 or svg_count(fm, "cell") != 32 or re.findall(r'class="rn"[^>]*>([IVXivx]+)<', fm) != CHORDS or re.findall(r'class="cn"[^>]*>([A-Gdim#m]+)<', fm) != [chord_name("C", r) for r in CHORDS]:
        errs.append("the form map must hold 4 sections and 32 cells with the data's Roman numerals and chord names")
    if re.findall(r'class="secs"[^>]*>([\d.]+)<', fm) != ["0", "20", "40", "60", "80"] or [(int(x), int(y)) for x, y in re.findall(r">[AB] · BARS (\d+)–(\d+)<", fm)] != [(f[2], f[3]) for f in FORM]:
        errs.append("the form map must print the section bars and the start times 0, 20, 40, 60 and 80")
    fg = form_body(1600, "fg check", "G")[0]
    if re.findall(r'class="cn"[^>]*>([A-Gdim#m]+)<', fg) != [chord_name("G", r) for r in CHORDS]:
        errs.append("the G major form map must name the chords in G major")
    ct = contour_body(1500, "c check")[0]
    if svg_count(ct, "col") != 32 or re.findall(r'class="cl"[^>]*>([A-G]#?)<', ct) != [pname(h)[:-1] for h in HIGHS]:
        errs.append("the register drawing must hold 32 columns labeled with each bar's top note")
    gy0_, gy1_ = 60, 380
    cols = re.findall(r'class="col" x="[\d.]+" y="([\d.]+)" width="[\d.]+" height="([\d.]+)"', ct)
    if len(cols) != 32 or any(abs((gy1_ - float(y)) - float(hh)) > 0.06 or abs(float(hh) - (h - 64) / (81 - 64) * (gy1_ - gy0_)) > 0.06 for (y, hh), h in zip(cols, HIGHS)):
        errs.append("every column of the register drawing must be as tall as its bar's top note")
    for key, a_, b_x, nm in (("C", 1, 9, "roll-1"), ("C", 9, 17, "roll-2"), ("C", 17, 25, "roll-3"), ("C", 25, 33, "roll-4"), ("G", 1, 9, "roll-g1")):
        rsvg = tune_roll(key, a_, b_x, 1100, "roll cells check", 20)[0]
        n_expected = sum(len(bar) for bar in CHARTS[key][a_ - 1:b_x - 1])
        if svg_count(rsvg, "note") != n_expected or svg_count(rsvg, "chordbox") != 8:
            errs.append(f"{nm}: the drawing must hold {n_expected} notes and 8 chord boxes")
        xs = sorted({round(float(m_.group(1)), 1) for m_ in re.finditer(r'<line x1="([\d.]+)" y1="[\d.]+" x2="\1" ', rsvg)})
        if len(xs) - 1 != 8 * EIGHTHS_BAR or any(q - p < 8 for p, q in zip(xs, xs[1:])):
            errs.append(f"{nm}: the drawing has {len(xs) - 1} cells for 8 bars; the text says {EIGHTHS_BAR} a bar, and cells must be 8 units wide or more")
    # ---- Logic wording: newer tools are hedged
    for nm, txt in LOGIC_REF:
        if any(w in txt for w in ("Chord Track", "Marker", "Transpose", "Session Players", "key command", "Division or Snap")) and "if your version" not in txt.lower():
            errs.append(f"Logic reference '{nm}' must hedge a newer or version-specific tool with 'if your version'")
    joined = " ".join(t for _, t in LOGIC_REF)
    for w in ("Piano Roll", "Chord Track", "Marker", "Transpose", "Mixer", "Bounce", "0 dBFS", "4/4", "96 BPM", "2.5 s", "80 seconds", "Software Instrument", "region’s settings", "1/8 note"):
        if w.lower() not in joined.lower():
            errs.append(f"the Logic quick reference must name {w}")
    # ---- the worked example
    for need in ("4/4 at 96 BPM in C major", "AABA form", "60 ÷ 96 = 0.625 seconds", "240 ÷ 96 = 2.5 seconds", "32 bars last 80 seconds", "0, 20, 40 and 60 seconds", "I vi IV V and then I vi ii V",
                 "103 notes", "chord tone on beat 1 of all 32 bars", "G5", "D5"):
        if need not in EX_STRONG:
            errs.append(f"the clear plan must say '{need}'")
    # ---- no forbidden themes in any text a buyer reads
    allt = " ".join([THEME, BUILD_NOTE, KEY_NOTE, MODEL_NOTE, OVERVIEW, " ".join(GOALS), " ".join(f"{a} {b}" for a, b in VOCAB), " ".join(REQS), " ".join(STEPS), " ".join(TIPS), " ".join(CHECK),
                     " ".join(d for _, ds in RUBRIC for d in ds), TN_REINFORCES, " ".join(STRUGGLES), VAR_EASY, VAR_HARD, " ".join(f"{a} {b}" for a, b in RESOURCES), TN_NOTE,
                     " ".join(GRADING), " ".join(d["do"] for d in PACING), SONG_NOTE, VOICE_NOTE, " ".join(t for _, t in LOGIC_REF), EX_STRONG, EX_WEAK, " ".join(EX_QUESTIONS),
                     " ".join(" ".join((s[2], s[3], s[4])) for s in SLIDES)]).lower()
    for w in FORBIDDEN_WORDS:
        if re.search(rf"\b{re.escape(w.strip())}\b", allt):
            errs.append(f"no alcohol, religious, shopping or specific-holiday wording in a secular kit: '{w.strip()}'")
    for w in ("colour", "favour", "centre", "licence", "grey", "metre ", "organis", "recognis", "practise", "analyse", "whilst", "milli-second", "equalis", "normalis", "behaviour", "sulph", "crotchet", "quaver", "sceptic", "tyre"):
        if w in allt:
            errs.append(f"US spelling: '{w}'")
    for w in ("qa ", "inspector", "verified by", "--check", "gen.py"):
        if w in allt.replace("verified before", ""):
            errs.append(f"internal wording in buyer-facing text: '{w}'")
    for w in ("wikipedia", "imslp", "wikimedia", "apple support", "commons", "cpdl", "mutopia", "hymnary", "cyberhymnal"):
        if w in allt:
            errs.append(f"buyer-facing text must not name a source ({w})")
    for w in (" hz", "khz", "-12 to -6", "−12 to −6", "−6 dbfs", "-6 dbfs"):
        if w in allt:
            errs.append(f"no frequency or level numbers in a kit that has no source for them: '{w}'")
    # ---- slides
    for i, s in enumerate(SLIDES, start=1):
        for b in [x.strip() for x in s[3].split("|") if x.strip()] if s[1] != "pic" else []:
            if truncated(b):
                errs.append(f"slide {i} bullet looks truncated: '{b}'")
        if s[1] == "listen" and len([x for x in s[3].split("|") if x]) != 5:
            errs.append(f"slide {i} (listen): head, teacher line and three questions")
    for k, lines in SIDE.items():
        for b in lines:
            if truncated(b) or b.endswith(".") or len(b) > 46:
                errs.append(f"side line for '{k}' looks truncated or has a stop or is too long: '{b}'")
    for i, s in enumerate(SLIDES, start=1):
        for m in re.finditer(r"\bpages? (\d+)\b", s[4]):
            if int(m.group(1)) not in {pg(k) for k in PLAN}:
                errs.append(f"slide {i} notes name page {m.group(1)}, which does not exist")
    for key, need in SLIDE_PAGE_REFS:
        t = SLIDES[key][4]
        if f"page {pg(need)}" not in t and f"pages {pg(need)}" not in t and f"and {pg(need)}" not in t and f"to {pg(need)}" not in t:
            errs.append(f"slide {key + 1} notes must name page {pg(need)} ({need})")
    for i, s in enumerate(SLIDES, start=1):
        errs += step_ref_errors(" ".join((s[2], s[3], s[4])), f"slide {i}")
    if [s[0] for s in SLIDES] != [1] * 7 + [2] * 5 + [3] * 6 or SLIDES[3][1] != "days":
        errs.append("deck classes: slides 1-7 Class 1, 8-12 Class 2, 13-18 Class 3; slide 4 is the 'days' slide (it gets the Classes 1-3 badge)")
    if [d["slides"] for d in PACING] != [(1, 7), (8, 12), (13, 18)]:
        errs.append("pacing slide slots 1-7, 8-12, 13-18")
    # ---- the hero art, used whole: the viewBox is the 1400 px file plus 24 units of padding; the art's own pixels keep at least 40 units from every edge
    hp = os.path.join(HERE, "art", "hero.png")
    if not os.path.exists(hp):
        errs.append("art/hero.png is missing")
    else:
        x0, y0, x1, y1 = alpha_bbox(hp)
        if min(x0 - HX, y0 - HY, HX + HW - 1 - x1, HY + HH - 1 - y1) < 40 or (HX, HY, HW, HH) != (-24, -24, 1448, 1448):
            errs.append(f"hero art {x0, y0, x1, y1} is closer than 40 units to the viewBox {HX, HY, HX + HW, HY + HH}")
    if "--check" in sys.argv:
        errs += drawing_edge_errors() + footer_gap_errors()
    return errs


def count_claim_errors(texts):
    """Every stated number of bars, notes, sections or columns equals the drawings and the data."""
    errs = []
    allowed_bars = {0, 1, 2, 3, 4, 8, 12, 16, 24, 30, 32}     # 0: a table cell next to the word 'bars'
    allowed_notes = {STATS[s]["notes"] for s in SEC_IDS} | {N_NOTES}
    for label, t in texts:
        for m in re.finditer(r"(?<![\d.–])\b(\d+) bars\b", t):
            if int(m.group(1)) not in allowed_bars:
                errs.append(f"{label}: {t[max(0, m.start() - 30):m.end()]!r} is not a bar count from the plan")
        for m in re.finditer(r"\b(\d+)-bar\b", t):
            if int(m.group(1)) not in allowed_bars:
                errs.append(f"{label}: '{m.group(0)}' is not a bar count from the plan")
        for m in re.finditer(r"\b(\d+) notes\b", t):
            if int(m.group(1)) not in allowed_notes | {3}:
                errs.append(f"{label}: '{m.group(0)}' is not a note count of the melody ({sorted(allowed_notes)})")
        for m in re.finditer(r"\b(\d+) sections\b", t):
            if int(m.group(1)) != N_SEC:
                errs.append(f"{label}: '{m.group(0)}' but the form has {N_SEC} sections")
        for m in re.finditer(r"\b(\d+) (?:eighth-note )?columns\b", t):
            if int(m.group(1)) != EIGHTHS_BAR:
                errs.append(f"{label}: '{m.group(0)}' but a bar has {EIGHTHS_BAR} columns")
    return errs


C1_BANNED = r"\bpiano roll\b|\btranspos|\bbounce\b|\bmix(ing)?\b|\bmarkers?\b|\bregion\b"
C2_BANNED = r"\bbounce\b|\bmix(ing)?\b|\bbridge\b"


def class_step_errors():
    """A deck slide badged Class 1 does not teach the Piano Roll, transposition, the mix or the bounce (Classes 2 and 3), and a Class 2 slide does not teach the bridge, the mix or the bounce (Class 3).
    Title, bullet 3, 'listen' and 'days' slides may preview the whole project."""
    errs = []
    for i, s in enumerate(SLIDES, start=1):
        shown = " ".join((s[2], s[3] if s[1] != "pic" else ""))
        if s[0] == 2 and re.search(C2_BANNED, shown, re.I):
            errs.append(f"deck slide {i} is badged Class 2 but names bridge, mix or bounce content, which the pacing page assigns to Class 3")
        if s[0] == 1 and re.search(C1_BANNED, shown, re.I) and s[1] not in ("title", "days", "listen") and i != 3:
            errs.append(f"deck slide {i} is badged Class 1 but teaches Class 2 or 3 content")
    return errs


def verify_outputs(flat, stext, notes):
    errs = []
    alldeck = " ".join(stext + notes)
    txt = " ".join(flat)
    if "No audio" not in notes[0]:
        errs.append("deck slide 1 notes must say 'No audio'")
    for need in ("No audio, recordings or words", "invented plan on paper", "AABA", "bridge", "Roman numeral", "chord tone", "transposition", "Transpose", "form map", "model tune", "original",
                 "625", "2.5 s", "80 seconds", "96 BPM", "240 ÷ BPM", "60 ÷ BPM", "30 ÷ BPM", "if your version", "Chord Track", "0 dBFS", "C major", "G major", "F#", "5 semitones", "eighth", "beat 1",
                 "Created with the help of digital and AI tools. Notation and answer keys are verified before release."):
        if need.lower() not in txt.lower().replace("- ", "-"):
            errs.append(f"PDF must say: '{need}'")
    if "What changed" in txt or "Kept as I wrote it" in txt or "my project menu" in txt or "my Digital Music Production" in txt:
        errs.append("ORIGINAL kit: no wording about changes to an owner's sheet")
    if "checked by hand" in txt or "handmade" in txt.lower() or "classroom-tested" in txt.lower() or "hand-checked" in txt.lower():
        errs.append("never claim hand checks or classroom testing for a new product")
    if GRADES_TEXT != "9–12" or "Grades 9–12" not in txt:
        errs.append("PDF: 'Grades 9–12'")
    for w in FORBIDDEN_WORDS:
        if re.search(rf"\b{re.escape(w.strip())}\b", (txt + " " + alldeck).lower()):
            errs.append(f"no alcohol, religious, shopping or specific-holiday wording in this product ({w.strip()})")
    for w in ("colour", "favour", "centre", "licence", "grey", "metre", "organis", "recognis", "practise", "analyse", "whilst", "milli-second", "colourful", "equalis", "crotchet"):
        if w in txt.lower().replace("greyscale", ""):
            errs.append(f"US spelling: '{w}' in the PDF")
    if re.search(r"\b(QA|inspector|gen\.py|--check)\b", txt + " " + alldeck):
        errs.append("internal QA wording in buyer-facing text")
    for w in (" Hz", "kHz", "−12 to −6", "−6 dBFS"):
        if w in txt or w in alldeck:
            errs.append(f"no frequency or level numbers without a source: '{w}'")
    # ---- Step N on every page, in the deck PDF text, the deck notes and UPLOAD.md agrees with the project sheet
    for k in PLAN:
        t = flat[D.IX(k) - 1]
        errs += step_ref_errors(t, f"page {D.IX(k)} ({k})")
        found = {int(m.group(1)) for m in re.finditer(r"\bStep (\d+)\b", t)}
        if k in EXPECT_STEP and found != EXPECT_STEP[k]:
            errs.append(f"page {D.IX(k)} ({k}) should cite Step {sorted(EXPECT_STEP[k])}, cites {sorted(found)}")
        if k not in EXPECT_STEP and found:
            errs.append(f"page {D.IX(k)} ({k}) cites Step {sorted(found)} unexpectedly")
    errs += step_ref_errors(" ".join(stext), "deck slides")
    errs += count_claim_errors([("PDF", txt), ("deck", " ".join(stext)), ("deck notes", " ".join(notes))])
    errs += class_step_errors()
    errs += dark_box_errors()
    errs += dark_box_page_errors()
    errs += badge_errors(flat)
    import subprocess as sp

    def raw(key):
        return re.sub(r"\s+", " ", sp.run(["pdftotext", "-raw", "-f", str(D.IX(key)), "-l", str(D.IX(key)), D.files()["pdf"], "-"],
                                          capture_output=True, text=True, check=True).stdout).replace("- ", "-")
    rc = raw("timing")
    for bpm in TEMPOS:
        row = f"{bpm} " + " ".join(WANT_TEMPO[bpm])
        if row not in rc:
            errs.append(f"timing page: row '{row}' is not printed")
    for t in LEN_TEMPOS:
        row = f"{t} " + " ".join(WANT_LEN[t])
        if row not in rc:
            errs.append(f"timing page: length row '{row}' is not printed")
    for need in ("Seconds per beat = 60 ÷ BPM", "Seconds per eighth note = 30 ÷ BPM", "Seconds per bar = 4 × 60 ÷ BPM = 240 ÷ BPM", "60 ÷ 96 = 0.625 s = 625 ms per beat", "240 ÷ 96 = 2.5 s per bar",
                 "Step 1: plan the tempo and form", "5 rounds up", "7680 ÷ BPM", "80.000 seconds at 96 BPM", "80 × 96 ÷ 240 = 32 bars", "Try it"):
        if need.lower() not in rc.lower():
            errs.append(f"timing page must say '{need}'")
    for lbl, fn in TRY_TIMING:
        if lbl.split(" (")[0] not in rc:
            errs.append(f"timing page: worksheet item '{lbl}' is not printed")
    rf = raw("form")
    for lbl, sid, a, b in FORM:
        if f"{lbl} ({sid})" not in rf or f"{a}–{b} {fmt_s(bar_start(EX_BPM, a))} {fmt_s(bar_start(EX_BPM, b + 1))}" not in rf:
            errs.append(f"form page: the row of section {sid} is not printed")
    for need in ("Step 1: plan the tempo and form", "AABA", "bridge", "open", "closed", "32 bars in 4 sections of 8 bars", "BARS 1–8", "BARS 17–24", "SECONDS", "Try it", "My form map", "80 seconds"):
        if need.lower() not in rf.lower():
            errs.append(f"form page must say '{need}'")
    for q, _ in form_quiz():
        if q not in rf:
            errs.append(f"form page: worksheet question '{q}' is not printed")
    rch = raw("chords")
    for r in ROMANS:
        for key in KEYS:
            cell = f"{chord_name(key, r)} · {' '.join(triad_letters(key, r))}"
            if cell not in rch:
                errs.append(f"chord page: '{cell}' is not printed")
    for nm, use, rs in PHRASES:
        row = f"{nm} {use} {' '.join(rs)} {' '.join(chord_name('C', r) for r in rs)} {' '.join(chord_name('G', r) for r in rs)}"
        if row not in rch:
            errs.append(f"chord page: phrase row '{row}' is not printed")
    for need in ("Step 2: choose the key and chords", "stacking thirds", "Roman numeral", "Upper case means major", "G major has one sharp, F#", "I × 8, ii × 3, iii × 1, IV × 7, V × 8, vi × 5 = 32 bars",
                 "Try it: stack thirds", "My key and progressions"):
        if need.lower() not in rch.lower():
            errs.append(f"chord page must say '{need}'")
    r1, r2 = raw("chart1"), raw("chart2")
    for need in ("Step 3: learn the model tune", "103 notes", "8 columns", "subtract one from the octave", "Bars 9–12 are the same as bars 1–4"):
        if need.lower() not in r1.lower():
            errs.append(f"chart page 1 must say '{need}'")
    for need in ("Step 3: learn the model tune", "bars 9–16 again, note for note", "G5", f"{STATS['B']['notes']} notes in eight bars against {STATS['A1']['notes']}"):
        if need.lower() not in r2.lower():
            errs.append(f"chart page 2 must say '{need}'")
    said = {int(n) for n in re.findall(r"(\d+) (?:eighth-note )?columns", r1 + " " + alldeck)}
    if said != {EIGHTHS_BAR}:
        errs.append(f"the text states {sorted(said)} columns a bar, the data has {EIGHTHS_BAR}")
    r3, r4 = raw("chart3"), raw("chart4")
    for i in range(1, SONG_BARS + 1):
        page = r3 if i <= 16 else r4
        for key, ch in (("C", CHART_C), ("G", CHART_G)):
            if bar_text(ch[i - 1]) not in page:
                errs.append(f"chart pages 3-4: bar {i} in {key} ('{bar_text(ch[i - 1])}') is not printed")
        r = bar_roman(i)
        if f"{r} · {chord_name('C', r)} · {chord_name('G', r)}" not in page:
            errs.append(f"chart pages 3-4: bar {i}'s chord is not printed")
    for need in ("Milliseconds at 96 312.50 625.00 937.50 1250.00 1875.00 2500.00", "8 × 312.50 = 2500.00 ms"):
        if need not in r3:
            errs.append(f"chart page 3 must say '{need}'")
    for need in ("moved down 5 semitones", "Transpose setting", "Roman numerals stay the same", "Try it: move six notes down 5"):
        if need.lower() not in r4.lower():
            errs.append(f"chart page 4 must say '{need}'")
    for p in TRANS_TRY:
        if f"{p} {midi(p)}" not in r4:
            errs.append(f"chart page 4: transposition row {p} is not printed")
    rm = raw("melody")
    for b in range(1, SEC_BARS + 1):
        r = bar_roman(b)
        b3 = beat3_note(CHART_C, b)
        ok3 = "held" if b3 is None else ("yes" if pc_of(b3) in triad_pcs("C", r) else "no")
        row = f"{b} {r} · {chord_name('C', r)} {' '.join(triad_letters('C', r))} {first_note(CHART_C, b)[:-1]} yes {b3[:-1] if b3 else '–'} {ok3}"
        if row not in rm:
            errs.append(f"melody page: row '{row}' is not printed")
    for lbl, sid, a, b in FORM:
        s = STATS[sid]
        row = f"{lbl} ({sid}) {a}–{b} {s['notes']} {pname(s['low'])} {pname(s['high'])} {bar_roman(a)} {bar_roman(b)}"
        if row not in rm:
            errs.append(f"melody page: section row '{row}' is not printed")
    for need in ("Step 3: learn the model tune", "chord tones", f"{SONG_BARS} of {SONG_BARS} bars", f"{len(B3_NOTES)} bars, {len(B3_CT)} of them chord tones", f"The {PASS_WORD} notes that are not chord tones all start off beats 1 and 3",
                 "103 notes in all: 28 + 26 + 23 + 26", "Motif", "Sequence", "Try it"):
        if need.lower() not in rm.lower():
            errs.append(f"melody page must say '{need}'")
    rw = raw("write")
    for i, r in enumerate(RHYTHMS):
        row = f"R{i + 1} {' + '.join(str(x) for x in r)} {' · '.join(LEN_NAMES[x] for x in r)} {sum(r)}"
        if row not in rw:
            errs.append(f"write page: rhythm row '{row}' is not printed")
    for need in ("Step 4: write the A section", "My A section", "Does it add up?", "must add to 8 eighths", "The second A"):
        if need.lower() not in rw.lower():
            errs.append(f"write page must say '{need}'")
    rb = raw("bridge")
    for nm, use, rs in BRIDGES:
        row = f"{nm} {use} {' '.join(rs)} {' '.join(chord_name('C', r) for r in rs)} {' '.join(chord_name('G', r) for r in rs)}"
        if row not in rb:
            errs.append(f"bridge page: template row '{row}' is not printed")
    a, b_ = STATS["A1"], STATS["B"]
    for row in (f"Notes in the section {a['notes']} {b_['notes']}", f"Notes a bar (average) {dec(a['per_bar'], 2)} {dec(b_['per_bar'], 2)}", f"Highest note {pname(a['high'])} {pname(b_['high'])}",
                f"Lowest note {pname(a['low'])} {pname(b_['low'])}", f"{dec(a['mean_high'], 2)} {dec(b_['mean_high'], 2)}"):
        if row not in rb:
            errs.append(f"bridge page: comparison row '{row}' is not printed")
    for need in ("Step 5: write the bridge", "New chords", "A higher melody", "A new rhythm", "End on V", "HIGHEST NOTE IN THE BAR", f"{dec(BRIDGE_LIFT, 1)} semitones higher", "My bridge", "two contrasts"):
        if need.lower() not in rb.lower():
            errs.append(f"bridge page must say '{need}'")
    rx = raw("mix")
    for need in ("Step 6: put it together and mix", "0 dBFS", "32 bars", "80 s", "plenty of room to spare", "The bridge", "Form and timing", "The listening test"):
        if need.lower() not in rx.lower():
            errs.append(f"mix page must say '{need}'")
    re1 = raw("example")
    for t in LEN_TEMPOS:
        row = f"{t} {dec(bar_len(t), 3)} {dec(SEC_BARS * bar_len(t), 3)} {dec(SONG_BARS * bar_len(t), 3)}"
        if row not in re1:
            errs.append(f"worked example: timing row '{row}' is not printed")
    for lbl, sid, a_, b2 in FORM:
        row = f"{lbl} {a_}–{b2} {' '.join(PROG[sid])} {' '.join(chord_name('C', r) for r in PROG[sid])}"
        if row not in re1:
            errs.append(f"worked example: chord row '{row}' is not printed")
    for need in ("60 ÷ 96 = 0.625", "240 ÷ 96 = 2.5", "32 bars last 80 seconds", "0, 20, 40 and 60 seconds", "103 notes", "BARS 17–24"):
        if need.lower() not in re1.lower():
            errs.append(f"worked example must say '{need}'")
    ra, ra2 = raw("answers"), raw("answers2")
    for need in ("Answer keys, part 1 of 2", "Bars in 40 seconds at 120 BPM = 40 × 120 ÷ 240 20", "Bars in 60 seconds at 96 BPM = 60 × 96 ÷ 240 24", "one bar at 120 BPM (seconds) 2.000", "32 bars at 120 BPM (seconds) 64.000",
                 "24 bars at 96 BPM (seconds) 60.000", "iii Bm B D F# minor", "I G G B D major", "V D D F# A major", "vi Em E G B minor", "0, 20, 40 and 60 s"):
        if need.lower() not in ra.lower():
            errs.append(f"answer key 1 must say '{need}'")
    for i, (q, a_) in enumerate(form_quiz()):
        if f"{i + 1}. {q} {a_}" not in ra:
            errs.append(f"answer key 1: form answer {i + 1} ('{a_}') is not printed")
    for i, (q, a_) in enumerate(melody_quiz()):
        if f"{i + 1}. {q} {a_}" not in ra2:
            errs.append(f"answer key 2: melody answer {i + 1} ('{a_}') is not printed")
    for p in TRANS_TRY:
        if f"{p} {midi(p)} {midi(p) - 5} {transpose_pitch(p, -5)}" not in ra2:
            errs.append(f"answer key 2: transposition row {p} is not printed")
    for need in ("Answer keys, part 2 of 2", "1. 2 + 2 + 3 + 1 8 yes", "2. 3 + 1 + 2 + 3 9 no: 1 too many", "3. 4 + 2 + 2 8 yes", "4. 2 + 2 + 2 + 1 7 no: 1 short", "A quick check of a student’s song"):
        if need.lower() not in ra2.lower():
            errs.append(f"answer key 2 must say '{need}'")
    up = open(os.path.join(HERE, "UPLOAD.md"), encoding="utf8").read()
    errs += step_ref_errors(up, "UPLOAD.md")
    errs += count_claim_errors([("UPLOAD.md", up)])
    if "Grades 9-12" not in up or "`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade`" not in up:
        errs.append("UPLOAD.md: grades 9-12 in the description and section 3")
    if "no audio" not in up.lower() or "Open questions" not in up or "Timing numbers" not in up or "Sources and credits" not in up:
        errs.append("UPLOAD.md: must say no audio is included, record the timing numbers checked, the sources and the open questions")
    for need in ("original", "no existing", "103 notes", "not from any source", "could not", "Logic Pro User Guide", "G major", "5 semitones"):
        if need not in up:
            errs.append(f"UPLOAD.md sources and credits must name: {need}")
    m = re.search(r"= 1 cover \+ (\d+) teacher \+ (\d+) student \+ 1 terms page", up)
    if not m or 2 + int(m.group(1)) + int(m.group(2)) != len(PLAN):
        errs.append("UPLOAD.md: teacher and student page counts must match the plan")
    m3 = re.search(r"plus (\d+) slides = (\d+) for TpT", up)
    if not m3 or int(m3.group(1)) != len(SLIDES) or int(m3.group(2)) != len(PLAN) + len(SLIDES):
        errs.append("UPLOAD.md: slides and the total for TpT must match the deck and the PDF")
    for t in TAGS:
        if t not in up:
            errs.append(f"UPLOAD.md: tag {t} missing")
    for c in range(1, CLASSES + 1):
        if f"Class {c}:" not in up:
            errs.append(f"UPLOAD.md: the class list must name Class {c}")
    for banned in ["Billie", "Beatles", "Skrillex", "Disney", "Radiohead", "Billboard", "Ro" + "land", "Bensound", "Able" + "ton "]:
        if banned in alldeck or banned in txt:
            errs.append(f"must not name artists, albums, songs, sites, services or other brands ({banned})")
    from pptx import Presentation
    prs = Presentation(D.files()["deck"])
    for i, s in enumerate(prs.slides, start=1):
        for sh in s.shapes:
            if sh.has_text_frame and sh.shape_type == 17:
                r = sh.text_frame.paragraphs[0].runs
                if r and r[0].font.name == "Source Sans 3" and r[0].font.size and r[0].font.size.pt >= 22:
                    for p in sh.text_frame.paragraphs:
                        if p.text.strip() and truncated(p.text.strip().rstrip(".")) and not p.text.strip().endswith((".", "?")):
                            errs.append(f"deck slide {i}: text '{p.text.strip()}' looks truncated (dangling last word)")
    for i, s in enumerate(prs.slides, start=1):
        badges = [sh.text_frame.text.strip() for sh in s.shapes if sh.has_text_frame and abs(sh.left / 914400 - 11.18) < 0.01 and abs(sh.top / 914400 - 0.3) < 0.01 and sh.text_frame.text.strip()]
        want = f"CLASSES 1–{CLASSES}" if SLIDES[i - 1][1] == "days" else f"CLASS {SLIDES[i - 1][0]}"
        if SLIDES[i - 1][1] == "title":
            continue
        if badges != [want]:
            errs.append(f"deck slide {i}: class badge {badges}, expected {want}")
    for i, s in enumerate(prs.slides, start=1):
        rule = min((sh.top for sh in s.shapes if sh.top / 914400 > 6.9 and sh.height / 914400 < 0.05), default=None)
        if rule is None:
            continue
        for sh in s.shapes:
            if sh.top < rule and (rule - (sh.top + sh.height)) / 914400 * 96 < FOOT_GAP and sh.top / 914400 < 6.9:
                errs.append(f"deck slide {i}: a shape ends {(rule - (sh.top + sh.height)) / 914400 * 96:.1f}px above the footer rule (< {FOOT_GAP}px)")
    from PIL import Image
    for k in DRAWINGS:
        im = Image.open(os.path.join(D.build_dir(), f"deck-{k}.png"))
        if im.mode != "RGBA" or im.getpixel((1, 1))[3] != 0 or im.getpixel((im.width - 2, im.height - 2))[3] != 0:
            errs.append(f"deck art '{k}' must be a PNG with a transparent background (no box on the slide)")
    F = D.files()
    for p in [F["cover"], *F["pv"]]:
        errs += edge_errors(p, os.path.basename(p))
    return errs


def check_summary():
    return ("seconds per beat = 60 / BPM (625 ms at 96), per eighth note = 30 / BPM and per bar of 4/4 = 240 / BPM (2.5 s) recomputed exactly (fractions), by an independent decimal method and by hand-typed "
            "expectations at six tempos; 8-bar and 32-bar lengths (1920 and 7680 / BPM), the length table for 8, 16, 24 and 32 bars at three tempos, bars from seconds (x BPM / 240) and the worksheet answers; "
            "the AABA form (4 sections x 8 bars = 32, starts at 0, 20, 40, 60 s) counted again in the form map; the 103-note original model tune in C major and G major (every bar adds to 8 eighths, every pitch in its key, "
            "G major = C major moved down 5 semitones note for note and against a hand-typed G major A section, A2 shares bars 1-4 with A1, A3 = A2, ranges, note counts per section); the chord table (triads stacked from each key's scale, Roman numerals, "
            "case = quality, I 8 ii 3 iii 1 IV 7 V 8 vi 5), every beat-1 note a chord tone in both keys and every beat-3 note too, non-chord notes only off beats 1 and 3; the bridge contrast numbers (register, notes a bar, first and last chord) "
            "counted again in the register drawing; piano-roll cells per bar counted in each roll; every 'Step N' agrees with the project sheet on pages, slides, notes and UPLOAD.md; class badges agree with the pacing page, "
            "and the deck's 'three classes' slide carries Classes 1-3; Class 1 and 2 slides teach no later-class content; every stated bar, note, section and column count equals the drawing or the data; "
            "every drawing renders alone on a transparent ground with no ink at its edges; hero art used whole inside its viewBox; rendered-DOM footer gap on every page and deck slide, and clear space under text in "
            "dark boxes on pages and slides; no truncated slide bullets; edges of cover.png and previews clear; no audio, words, existing songs, alcohol, religious wording, frequency numbers or student work; "
            "no source site named on a buyer page; grades 9-12; tags and subjects are not headings; no 'what changed' page (ORIGINAL).")


# ================================================================ UPLOAD.md (written by gen.py so every number matches the build)
def write_upload():
    np_, ns = len(PLAN), len(SLIDES)
    n_teacher = (PLAN.index("answers2") + 1) - 1
    n_student = (PLAN.index("reflect") + 1) - (PLAN.index("timing") + 1) + 1
    assert 2 + n_teacher + n_student == np_, "page-count list must total the PDF"
    nt = len(LISTING_TITLE)
    desc = (f"{DESC_START} students write an original 32-bar song in AABA form in Logic Pro: four sections of eight bars, an A section, the A section again, a contrasting bridge, and the A section once more. "
            f"They work out the timing with simple arithmetic, plan the form on a form map, choose chord progressions with Roman numerals in C major and G major, learn a model melody from a piano-roll note chart, "
            f"write their own A section on chord tones, write a bridge that contrasts, and put 32 bars together and mix them. "
            f"Math runs through every step: one beat at 96 BPM = 60 ÷ 96 = 0.625 seconds = 625 ms, one bar of 4/4 = 240 ÷ 96 = 2.5 seconds, 8 bars = 20 seconds and 32 bars = 80 seconds; the sections start at 0, 20, 40 and 60 seconds; "
            f"G major is C major moved down 5 semitones. The model tune is original, written for this kit: {N_NOTES} notes in 32 bars, typed in both keys and checked so that every note is in its key and beat 1 of every bar is a chord tone. "
            f"Teachers can play it and students can modify it, but students write their own A section and bridge. Every worksheet has computed answer keys. "
            f"Where Logic Pro tools differ between versions (the Piano Roll's grid setting, the Chord Track, the Marker track, a Transpose setting, Session Players), the steps say \"if your version has it\" and invent no menu paths. "
            f"This AABA song project takes {CLASSES} class periods (the pacing guide also shows two and four) and is an original Hudson Beat project; the ideas carry over to GarageBand and other music software.\n\n"
            f"WHAT'S INCLUDED (ZIP: {np_}-page PDF = 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page, plus {ns}-slide intro deck as .pptx and PDF)\n"
            f"• Teacher pages: how to use, project overview, setup, a {CLASSES}-class pacing guide with the deck slides for each class, "
            f"two pages of teacher notes (struggles, variations, resources, grading), a Logic quick reference, a worked example (an invented plan at 96 BPM with the form map and the chords) and two pages of answer keys ({n_teacher} pages)\n"
            f"• Student pages: a timing page (milliseconds per beat and per eighth note and seconds per bar at six tempos, 8-bar and 32-bar lengths, a length table at three tempos and a worksheet), an AABA form page with a form map and a worksheet, "
            f"a chord page (six chords in two keys with Roman numerals, seven four-bar chord phrases and a stack-the-thirds worksheet), the model tune in four pages (piano-roll pictures of all 32 bars in C major with the chord of each bar, "
            f"and tables of every bar in C major and G major), a page that takes the tune apart (chord tones on strong beats, the four sections compared) with a worksheet, a transposition worksheet, "
            f"a writing page (rhythm patterns that add to 8 eighths and a bar-by-bar plan), a bridge page (contrast tools, a register drawing, three bridge chord templates and a plan), a put-it-together checklist, "
            f"the 3-page project sheet (overview, goals, vocabulary, requirements, steps, tips, submission checklist), the /{RUBRIC_TOTAL} rubric, a vocabulary page (form, AABA, bridge, chord progression, Roman numeral, chord tone, transposition, tempo), "
            f"a feedback planner and a reflection page ({n_student} pages)\n"
            f"• Teacher-presented intro deck, {ns} slides with speaker notes on every slide: a think-and-share hook, what the project is, the AABA form, the timing math, chords with numbers, the model tune on a roll, chord tones, "
            f"entering a section in Logic, another key, writing the A section, the bridge in two slides, putting 32 bars together, what to turn in and the rubric\n\n"
            f"THE THREE CLASS PERIODS\n"
            f"• Class 1: hook; the AABA form; the timing math and a tempo of 96 BPM; chords with Roman numerals\n"
            f"• Class 2: read the model tune; enter it in Logic Pro; chord tones on strong beats; move it to G major; write the A section\n"
            f"• Class 3: write the bridge; put A A B A together; mix; bounce 32 bars; present and reflect\n\n"
            f"WHAT STUDENTS LEARN\n"
            f"• Timing math: seconds per bar of 4/4 = 240 ÷ BPM; seconds per beat = 60 ÷ BPM; 32 bars = 7680 ÷ BPM seconds; bars = seconds × BPM ÷ 240\n"
            f"• Form and harmony: AABA, open and closed endings, chords built by stacking thirds, Roman numerals that work in any key, and transposition by a fixed number of semitones\n"
            f"• Melody and contrast: chord tones on beats 1 and 3, bars that add to 8 eighth notes, and a bridge that changes the chords, the register or the rhythm and ends on V\n\n"
            f"GOOD TO KNOW\n"
            f"• There is no audio in this resource, no words and no student work. The only music printed is the original model tune. Students make every sound themselves\n"
            f"• Requires Logic Pro on a Mac; nobody has to read notation. Where a control may differ between versions, the pages say \"if your version has it\" and describe controls generically\n"
            f"• Rubric: 5 categories scored 1-5, /{RUBRIC_TOTAL}; the final grade is the average of the student's and the teacher's score\n"
            f"• Grades 9-12; music technology or music production classes\n"
            f"• The deck uses the free Oswald and Source Sans 3 fonts (built into Google Slides); install them for PowerPoint or Keynote, or present "
            f"the PDF copy, which shows the intended look\n"
            f"• Every student page prints well in black and white\n\n"
            f"Logic Pro is a product of Apple Inc., named only to describe compatibility. This resource is not affiliated with Apple.\n\n"
            f"Part of the Hudson Beat Logic Pro project series\n"
            f"Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this\n"
            f"Follow the Hudson Beat store for new music resources every week\n\n"
            f"{D.DISCLOSURE_NEW}")
    md = f"""# UPLOAD: Write an AABA Song, original Logic Pro project (TpT 098)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`. This file is written by `gen.py`; edit the text there.

**Files to attach**
- Resource (digital download): `{SLUG}.zip`. It holds three files in a folder "{ZIP_DIR}":
  - `{SLUG}.pdf`: the teacher and student resource, {np_} pages, US Letter portrait.
  - `{SLUG}-intro-deck.pptx`: the teacher-presented intro deck, {ns} slides (16:9), speaker notes and a Class badge on every slide (the three-classes slide carries "Classes 1-3").
  - `{SLUG}-intro-deck.pdf`: a PDF copy of the deck, {ns} pages.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages.

TpT takes one product file, so the PDF, the .pptx and the deck PDF go up together as the ZIP (`files.product` in tpt.json; `zip_contents` lists what is inside). **No audio, video, words, recordings, presets, screenshots, student work or Logic sessions are in the ZIP.** The only music printed is the original 32-bar model tune ({N_NOTES} notes).

**Page count, adding up to the PDF:** 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page = {np_} pages; plus {ns} slides = {np_ + ns} for TpT's "Number of pages or slides".

## 1. Title

```
{LISTING_TITLE}
```
({nt} characters; the limit is 80.) The title leaves out Winter, Holiday, Christmas and Carol because TpT's Seasonal Titles notice blocked a holiday-named title on 027 (see 080, 083, 087, 090, 092 and 095 for the working format); "Songwriting Project", "AABA Form", "Chords" and "Melody" are the plain search phrases. "Logic Pro" is in the first 30 characters as a compatibility word.

## 2. Description

```
{desc}
```

## 3. Grades

9th, 10th, 11th, 12th (`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade` in tpt.json), as tpt/METADATA-GUIDE.md prescribes for every music-production item.

## 4. Subjects and tags

- Subjects in tpt.json: {"; ".join(SUBJECTS)} (all are in `tpt/SUBJECT-OPTIONS.json` and none is a heading)
- Tags in tpt.json: {", ".join(TAGS)} (four exact entries of `tpt/TAG-OPTIONS.json`, checked with `tools/tpt-validate.py`; the limit is 6). "Holiday" and "Student Practice" are headings and are not used; "Winter" is a real entry. "Christmas-Chanukah-Kwanzaa" is also a real entry but is left out because the kit is secular.
- Formats: PDF (add PowerPoint or ZIP if TpT offers it)
- Answer key: left out of tpt.json (the answer keys are inside the PDF, pages {pg('answers')}-{pg('answers2')}, and the worked example is a model)

## 5. Resource type

- Projects
- Unit Plans
- PowerPoint Presentations

## 6. Standards (optional)

National Core Arts Standards, Music (Music Technology, high school): MU:Cr1.1, MU:Cr2.1, MU:Pr6.1, MU:Re7.2. Tag only if it matches how the teacher uses it.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. The price the queue set, in the $8-12 holiday Logic kit range, for a kit with {np_} pages + {ns} slides, a timing page, a form page, a chord page, a four-page model tune in two keys, worksheets with answer keys, a writing page, a bridge page, a checklist and a worked example, listed for winter.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the {CLASSES}-class pacing guide, the form page, the first melody chart page and the bridge page. "Number of pages or slides" is {np_ + ns} ({np_} pages + {ns} slides).

## 9. Sources and credits

No web pages were fetched for this kit. The music is original, so there is no source to credit for it; the rest is general music theory and arithmetic, and every number is computed in `gen.py`.

- **The model tune: original.** It was composed for this kit as {N_NOTES} notes in 32 bars of 4/4 in C major (A1 28 notes, A2 26, bridge 23, A3 26), then moved down 5 semitones to G major by code and compared with a second, hand-typed G major version of the first A section. It is **not taken from any existing song**, and no existing melody, chord chart, lyric or edition is quoted. **Could not do:** a search of existing melodies for an accidental resemblance (no melody-matching tool or database was available), so the check is limited to the builder's own knowledge that it is not a known tune; see the open questions. No words are included. A simple four-chord progression such as I vi IV V is common property of music theory and is not claimed as original.
- **AABA form.** Described in general terms as a common 32-bar song form (four sections of eight bars, the first section returning after a contrasting bridge). The kit names no song, artist or album as an example. **Not from any source** (the claim that the form is common is general knowledge and is stated without a number).
- **Chords and Roman numerals.** Standard theory: triads built by stacking thirds on the notes of the major scale, upper case for major chords and lower case for minor ones. Computed in `gen.py --check` from each key's scale: I ii iii IV V vi in C major (C Dm Em F G Am) and G major (G Am Bm C D Em). The seventh degree (a diminished chord) is left out.
- **Transposition.** G major is C major moved down 5 semitones (up 7): E4 to B3, B4 to F#4 and so on; the code checks every note and start time.
- **Timing.** One beat = 60 / BPM s, one eighth = 30 / BPM s, one bar of 4/4 = 240 / BPM s; at 96 BPM: 625 ms, 312.5 ms, 2.5 s, 20 s for 8 bars, 80 s for 32 bars. Arithmetic, recomputed exactly and by an independent decimal method.
- **Logic Pro.** Apple's Logic Pro User Guide pages were not fetched for this kit, so I **could not** read how Logic words the Piano Roll's grid division, the Chord Track, the Marker track, the Transpose setting in the region's settings, Session Players (Drummer and Bass Player) or the Mixer. The kit therefore names the tools from memory of the product, says "if your version has it", and invents no menu paths or key commands, except File > Bounce > Project or Section (Command-B), the Mixer key command (X) and "Compress in Finder", carried over from earlier kits (083, 087, 090, 092 and 095; not re-fetched). Option-drag to copy a region is stated as a common Mac gesture.
- **Level: 0 dBFS and headroom.** The kit says "keep the master peak below 0 dBFS with room to spare" and prints no target peak level.
- **Example values (not from any source).** The 96 BPM tempo, the chord phrases and the bridge templates, the rhythm patterns, the invented example plan and its feedback questions are choices made for this kit and labeled as examples.
- **No recordings, no brands.** No recordings, arrangements, artists or albums are named. The kit uses no film, game or pop-music reference.
- **Art:** the cover, previews and deck use the pre-made hero art for this item (`art/hero.png`: a laptop with a waveform, a monitor, headphones, a keyboard controller with blank keys, a notebook and pencil and a holly sprig, no text), copied whole and unchanged from `tpt/_art/next/write-a-holiday-song/hero.png` (that folder and its INDEX line are removed; logged in `tpt/_art/USAGE.md`). The accent {ACCENT} is a deeper shade of the art's own icy blue (#4FA3D9; measured about #40A0D0). Everything else, including every number, table, the note chart, the form map, the register drawing and the chord tables, is drawn or printed in code.
- **Fonts:** Oswald and Source Sans 3 (SIL OFL 1.1). Logic Pro is named only to describe compatibility.

## 10. Before you click publish

- [ ] **Needs QA approval first.** This is a new kit (not yet on TpT); the Manager releases it only after a QA `**Verdict: APPROVED**`. Season rule: listing no sooner than the 2-8 week window before winter allows.
- [ ] Cover and previews show "HUDSON BEAT" in type; PDF footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] No school name, logo, student names or work, audio, video, words, recording name or Logic session anywhere (`gen.py --check` scans every output and every file in this folder).
- [ ] **Secular and inclusive.** The theme is described as anything a class shares at the end of the year (snow, lights, a long night, a table full of people, a new beginning); no religious content, no alcohol imagery, no named holiday figures, no brands other than Logic Pro, no words. `gen.py --check` fails on alcohol, religious, shopping and named-holiday words. The hero art includes a holly sprig; it carries no text.
- [ ] **Timing numbers (all recomputed in `gen.py --check`, exactly with fractions, with an independent decimal method and against hand-typed expectations).** Seconds per beat = 60 / BPM; per eighth = 30 / BPM; per bar = 240 / BPM; 8 bars = 1920 / BPM; 32 bars = 7680 / BPM. At 96 BPM: 625 ms per beat, 312.5 ms per eighth, 2.5 s per bar, 20 s per 8 bars, 80 s per 32 bars. Lengths of 8 / 16 / 24 / 32 bars: 21.333 / 42.667 / 64.000 / 85.333 s at 90 BPM, 20 / 40 / 60 / 80 s at 96 BPM and 16 / 32 / 48 / 64 s at 120 BPM. Rounding: milliseconds to 2 decimals, seconds to 3, half up. Section starts at 96 BPM: 0, 20, 40, 60 s; the song ends at 80 s. Worksheet answers: 2 s, 64 s and 60 s; 20 and 24 bars.
- [ ] **Melody and chord numbers.** 32 bars, 8 eighths a bar, {N_NOTES} notes in each key (28 + 26 + 23 + 26); C major range E4 to G5, G major range B3 to D5; every pitch in its key; G major = C major moved down 5 semitones ({N_NOTES} of {N_NOTES}); A2 shares bars 1-4 with A1; A3 = A2. Chords per bar: A1 I vi IV V I vi ii V, A2 and A3 I vi IV V I IV V I, bridge IV IV iii vi ii ii V V: I 8, ii 3, iii 1, IV 7, V 8, vi 5 = 32. Beat 1 of every bar is a chord tone in both keys ({SONG_BARS} of {SONG_BARS}); a note starts on beat 3 in {len(B3_NOTES)} bars and all {len(B3_CT)} are chord tones; the {PASS_WORD} notes that are not chord tones all start off beats 1 and 3. Bridge: top note G5 against D5, lowest note A4 against E4, {STATS['B']['notes']} notes against {STATS['A1']['notes']}, top notes {dec(BRIDGE_LIFT, 1)} semitones higher on average, starts on IV and ends on V.
- [ ] **Original project.** Built with `ORIGINAL = True` in `tpt/_dmp2_common/dmp2.py` (like 031, 036, 053, 057, 061, 063, 067, 070, 076, 080, 083, 087, 090, 092 and 095): no "what changed" page and the new disclosure line. The reflection page is the shared Reflection element, scored in the rubric's "Plan & Reflection" row. `dmp2.py` is unchanged.
- [ ] **Logic Pro names to confirm on a Mac with a current Logic.** The Piano Roll's grid division (1/8 note), the Chord Track (hedged), the Marker or Arrangement track (hedged), the Transpose setting in the region's settings (hedged), Session Players (hedged), the Mixer (X), Bounce (Command-B) and Compress in Finder.
- [ ] **Open questions for the owner:** (1) **Originality of the tune.** It was written for this kit and not checked against a melody database; if the owner wants more assurance, play it past a trusted musician or run it through a melody-search tool before release. (2) **Logic menus** were not read from Apple's guide (see section 9). (3) **Tempo.** 96 BPM is the kit's choice; the timing page covers 84-120. (4) **Title.** No Winter, Holiday, Christmas or Carol in the title because of TpT's seasonal-title notice (see 1). (5) **Hero art.** The holly sprig in the art is the only seasonal object; it is small and unlabeled. (6) **Price.** $9.00, as queued. (7) **Classes.** Three periods; Class 2 holds the model tune and the A section, so the pacing page shows how to use two or four.
"""
    with open(os.path.join(HERE, "UPLOAD.md"), "w", encoding="utf8") as f:
        f.write(md)

def thank_you_terms(n, wm=False):
    """The shared terms page plus a thank-you and rating note above the disclosure line (the shared builder stays untouched)."""
    html = D.terms_page(n, wm)
    note = ('<div class="box acc-b" style="margin:4pt 0 6pt;padding:6pt 10pt"><span class="k">Thank you, and please rate this resource</span>'
            '<p style="margin:0;font-size:10.4pt;line-height:1.38">Thank you for choosing this project for your students. If you leave a rating on Teachers Pay Teachers you earn TpT credits for feedback, '
            'and it helps other teachers find the resource. Follow the Hudson Beat store for new music resources every week.</p></div>')
    marker = f'<p class="small">{D.DISCLOSURE}</p>'
    assert marker in html, "terms page marker not found"
    return html.replace(marker, note + marker)


PAGES["terms"] = thank_you_terms


# the deck's "three classes" slide covers all classes, so its badge reads Classes 1-3 (applied after the shared deck builder runs; the shared builder stays untouched)
_orig_build_deck = D.build_deck


def _build_deck_with_true_badges(img):
    _orig_build_deck(img)
    from pptx import Presentation
    path = D.P(f"{SLUG}-intro-deck.pptx")
    prs = Presentation(path)
    for i, s in enumerate(prs.slides, start=1):
        if SLIDES[i - 1][1] != "days":
            continue
        done = 0
        for sh in s.shapes:
            if sh.has_text_frame and abs(sh.left / 914400 - 11.18) < 0.01 and abs(sh.top / 914400 - 0.3) < 0.01 and sh.text_frame.text.strip().upper().startswith("CLASS"):
                sh.text_frame.paragraphs[0].runs[0].text = f"CLASSES 1–{CLASSES}"
                done += 1
        assert done == 1, f"slide {i}: class badge not found"
    prs.save(path)


D.build_deck = _build_deck_with_true_badges

# the "listen" slide's black box: the shared builder leaves an empty subtitle line between the heading and the teacher line and sets the teacher line on the box's bottom edge.
# Re-lay it out here (the shared builder stays untouched): heading, a tight gap, the body, then DECK_BOX_PAD_IN of padding below the last line.
_build_deck_shared = D.build_deck


def _build_deck_with_listen_box(img):
    _build_deck_shared(img)
    from pptx import Presentation
    from pptx.util import Inches
    path = D.P(f"{SLUG}-intro-deck.pptx")
    prs = Presentation(path)
    for i, s in enumerate(prs.slides, start=1):
        if SLIDES[i - 1][1] != "listen":
            continue
        shapes = list(s.shapes)
        box = [sh for sh in shapes if abs(sh.left / 914400 - 0.6) < 0.01 and abs(sh.top / 914400 - 2.0) < 0.01 and abs(sh.height / 914400 - 2.0) < 0.01]
        sub = [sh for sh in shapes if sh.has_text_frame and abs(sh.top / 914400 - 2.82) < 0.01 and not sh.text_frame.text.strip()]
        body = [sh for sh in shapes if sh.has_text_frame and abs(sh.top / 914400 - 3.38) < 0.01 and sh.text_frame.text.strip()]
        assert len(box) == 1 and len(sub) == 1 and len(body) == 1, f"slide {i}: listen box shapes not found"
        sub[0]._element.getparent().remove(sub[0]._element)
        body[0].top, body[0].height = Inches(2.78), Inches(0.62)       # two 18 pt lines, straight under the heading
        box[0].height = Inches(1.75)                                   # box bottom 3.75 in; last line ends near 3.4 in
    prs.save(path)


D.build_deck = _build_deck_with_listen_box


if __name__ == "__main__":
    if "--check" not in sys.argv:
        write_upload()
        D.deck_art = deck_art_transparent
    D.main(sys.modules[__name__])
