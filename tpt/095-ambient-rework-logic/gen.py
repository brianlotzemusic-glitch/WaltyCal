#!/usr/bin/env python3
"""Logic Pro project kit: Silent Night Ambient (TpT 095): the teacher resource, the intro deck and the listing files.

    python3 gen.py            build everything into this folder (also writes UPLOAD.md)
    python3 gen.py --lowres   same, but square images at scale 1 and small page shots (self-check only; --check rejects it)
    python3 gen.py --check    verify content and layout: the tempo math for 6/8 counted in two (a dotted quarter note = 60 / BPM s; one bar = 2 x 60 / BPM = 120 / BPM s = 1.818 s at 66 BPM;
                              exact fractions and an independent decimal method; the 12-bar tune and the 16-bar piece at six and three tempos), the melody chart (12 bars of 6/8, 46 notes, typed in C major and
                              in B-flat major, every note compared with TWO independent public-domain scores whose notes are stored below as typed (a LilyPond score of the contemporary 6/8 version in D
                              major and the soprano line of a 6/8 hymn setting in B-flat major), transposition checks (+2 / -2 / +4 semitones), bar sums (12 sixteenths a bar), the 3/4 alternative
                              checked against a third score), the chord table (C, F and G chords under the tune: every bar's downbeat note is a chord tone, in both keys), the reverb numbers (decay
                              time in bars, tail added to the bounce), the slow sidechain numbers (one breath a bar; gain reduction from the stated threshold and ratio; release times), the 16-bar layer
                              map (5 layers, 3 sections, bars per layer, layers per bar, counted again in the drawing), the swell (automation points and slopes), Step N references, class badges against the
                              pacing page, count-vs-drawing, drawings rendered alone on a transparent ground, the hero art, files, page and slide counts, fonts, fit and overlap, dead space, footer gap,
                              black-box padding, the edges of cover.png and the previews, banned strings, tpt.json and UPLOAD.md

An ORIGINAL Hudson Beat project (dmp2.ORIGINAL = True). Students make a slow ambient rework of ONE traditional winter song (Silent Night, melody by Franz Xaver Gruber, 1818): about 66 BPM counted in
two, long pads, heavy reverb, a slow sidechain "breath" once a bar, a layer map and a volume swell. No audio and no words ship; the melody chart is included because it was checked against two scores.
The shared builder is ../_dmp2_common/dmp2.py (untouched).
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
SLUG = "silent-night-ambient"
TITLE = "Ambient Rework"
ACCENT = "#2F7FB8"          # this product's single accent: the hero's icy blue (the art's #4FA3D9) in a deeper shade of the same hue, so small labels read
ACC_LIGHT = "#DCEBF6"
PRICE = "8.00"
CLASSES = 3
GRADES_TEXT = "9–12"
GRADE_SLUGS = ["9th-grade", "10th-grade", "11th-grade", "12th-grade"]
TAGS = ["Winter", "Project-based Learning", "Projects", "Activities"]     # exact entries of tpt/TAG-OPTIONS.json, none a heading
SUBJECTS = ["Music", "Music Composition", "Computer Science - Technology"]     # all in SUBJECT-OPTIONS.json, none a heading
ANSWER_KEY = None
LISTING_TITLE = "Logic Pro Ambient Rework | Pads, Reverb, Sidechain, Slow Tempo | High School"
DESC_START = "Ambient rework project for high school music technology:"
DESC_MUST = ["Silent Night", "ambient", "pad", "reverb", "sidechain", "66 BPM", "1.818", "no audio", "1818", "melody chart"]
ZIP_DIR = "Silent Night Ambient - Hudson Beat"
ZIP_DATE = (2026, 11, 29, 12, 0, 0)
TYPE = "Original Project"
PROJ_LINE = "Music Technology | <i>Silent Night Ambient at 66 BPM</i> | 3 class periods"
DECK_STRAP = "Slow pads, long reverb"
REFLECT_ROW = "Plan &amp; Reflection"
# split so this file never contains them (the --check scan reads every file in this folder)
BANNED_EXTRA = ["Rud" + "olph", "Fro" + "sty", "Gri" + "nch", "Santa Claus " + "Is", "Jingle Bell " + "Rock", "Feliz " + "Navidad",
                "Mari" + "ah Carey", "Spoti" + "fy", "You" + "Tube", "Home " + "Alone", "Nin" + "tendo", "Ro" + "land",
                "Star " + "Wars", "Hans " + "Zimmer", "John " + "Williams", "Harry " + "Potter", "Pix" + "ar", "Lord of the " + "Rings",
                "Winter " + "Wonderland", "Let It " + "Snow", "Sleigh " + "Ride", "X" + "mas", "Times " + "Square", "Auld " + "Lang",
                "Ak" + "ai", "Ab" + "leton", "FL " + "Studio", "Sound" + "Cloud", "Tik" + "Tok", "Spl" + "ice", "Ser" + "um", "Ama" + "zon",
                "Hallm" + "ark", "Bri" + "an Eno", "Mu" + "sic for Airports", "Hallow" + "een"]

# ================================================================ page plan (teacher pages 2-10, student pages 11-27)
PLAN = ["cover", "howto", "overview", "setup", "pacing", "tn1", "tn2", "logicref", "example", "example2", "timing", "tune", "chart1", "chart2", "pads", "reverb", "sidechain",
        "layers", "swell", "mix", "proj1", "proj2", "proj3", "rubric", "vocab", "present", "reflect", "terms"]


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


# ================================================================ the arithmetic (6/8 counted in two; exact fractions; all verified in --check)
# "BPM" in this kit counts the DOTTED QUARTER NOTE (three eighth notes): a 6/8 bar holds two of them.
TEMPOS = (54, 60, 63, 66, 69, 72)           # the timing table's rows (dotted quarter notes a minute)
EX_BPM = 66                                 # the project's tempo
LEN_TEMPOS = (60, 66, 70)                   # the length table's three tempos
LEN_BARS = (4, 8, 12, 16)
PULSES_BAR = 2                              # a 6/8 bar is two dotted-quarter pulses
EIGHTHS_BAR = 6
SIXTEENTHS_BAR = 12
TUNE_BARS = 12                              # the melody
PIECE_BARS = 16                             # the model piece: 2 + 12 + 2
DECAYS = (3, 4, 5, 6)                       # the kit's own suggestion for a "long" reverb decay, in seconds
EX_DECAY = 4
EX_PREDELAY_MS = 80
THRESH_DB = -20                             # this kit's own example threshold (dB)
RATIO = 4                                   # 4:1 is the ratio in the source's worked example
TRIG_LEVELS = (-20, -16, -12, -8, -4, 0)    # the trigger's level at the side chain (dB)


def spb(bpm):
    """Seconds per dotted-quarter pulse = 60 / BPM."""
    return Fraction(60, bpm)


def bar_len(bpm):
    """Seconds per bar of 6/8 counted in two = 2 x 60 / BPM = 120 / BPM."""
    return PULSES_BAR * spb(bpm)


def eighth_len(bpm):
    """Seconds per eighth note = 20 / BPM (a dotted quarter holds three eighths)."""
    return Fraction(20, bpm)


def six_len(bpm):
    """Seconds per sixteenth note = 10 / BPM."""
    return Fraction(10, bpm)


def bar_start(bpm, bar):
    """Seconds from the start of the piece to the start of bar `bar` (bar 1 = 0)."""
    return (bar - 1) * bar_len(bpm)


def quarter_bpm(dq_bpm):
    """If a tempo field counts quarter notes: a dotted quarter lasts 1.5 quarters, so dotted-quarter BPM x 3/2."""
    return Fraction(dq_bpm) * 3 / 2


# ================================================================ the melody: stored in C major and in B-flat major, checked against two public-domain scores
# Lengths are in sixteenth notes (a 6/8 bar = 12): 1 = sixteenth, 2 = eighth, 3 = dotted eighth, 4 = quarter, 6 = dotted quarter, 12 = dotted half.
NOTE_VALUES = (1, 2, 3, 4, 6, 12)
LEN_NAMES = {1: "16th", 2: "eighth", 3: "dotted eighth", 4: "quarter", 6: "dotted quarter", 12: "dotted half"}
_PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
FLATS = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]
BLACK_PC = {1, 3, 6, 8, 10}


def midi(p):
    acc = 0 if len(p) == 2 else (1 if p[1] == "#" else -1)
    return 12 * (int(p[-1]) + 1) + _PC[p[0]] + acc


def pname(m, flat=False):
    return (FLATS if flat else NAMES)[m % 12] + str(m // 12 - 1)


CHART_C = [
    [('G4', 3), ('A4', 1), ('G4', 2), ('E4', 6)],
    [('G4', 3), ('A4', 1), ('G4', 2), ('E4', 6)],
    [('D5', 4), ('D5', 2), ('B4', 6)],
    [('C5', 4), ('C5', 2), ('G4', 6)],
    [('A4', 4), ('A4', 2), ('C5', 3), ('B4', 1), ('A4', 2)],
    [('G4', 3), ('A4', 1), ('G4', 2), ('E4', 6)],
    [('A4', 4), ('A4', 2), ('C5', 3), ('B4', 1), ('A4', 2)],
    [('G4', 3), ('A4', 1), ('G4', 2), ('E4', 6)],
    [('D5', 4), ('D5', 2), ('F5', 3), ('D5', 1), ('B4', 2)],
    [('C5', 6), ('E5', 6)],
    [('C5', 3), ('G4', 1), ('E4', 2), ('G4', 3), ('F4', 1), ('D4', 2)],
    [('C4', 12)],
]
CHART_BB = [
    [('F4', 3), ('G4', 1), ('F4', 2), ('D4', 6)],
    [('F4', 3), ('G4', 1), ('F4', 2), ('D4', 6)],
    [('C5', 4), ('C5', 2), ('A4', 6)],
    [('Bb4', 4), ('Bb4', 2), ('F4', 6)],
    [('G4', 4), ('G4', 2), ('Bb4', 3), ('A4', 1), ('G4', 2)],
    [('F4', 3), ('G4', 1), ('F4', 2), ('D4', 6)],
    [('G4', 4), ('G4', 2), ('Bb4', 3), ('A4', 1), ('G4', 2)],
    [('F4', 3), ('G4', 1), ('F4', 2), ('D4', 6)],
    [('C5', 4), ('C5', 2), ('Eb5', 3), ('C5', 1), ('A4', 2)],
    [('Bb4', 6), ('D5', 6)],
    [('Bb4', 3), ('F4', 1), ('D4', 2), ('F4', 3), ('Eb4', 1), ('C4', 2)],
    [('Bb3', 12)],
]
CHARTS = {"C": CHART_C, "BB": CHART_BB}
KEY_NAMES = {"C": "C major", "BB": "B-flat major"}
SHIFT_BB = -2       # B-flat major is C major moved down 2 semitones

# Source A, typed as printed: the LilyPond text of the "Contemporary" 6/8 version engraved on the English Wikipedia article "Silent Night" (written in C with \relative c'' and
# \transpose c d, so it sounds in D major). Only notes and lengths are used (no words).
SRC_A_LY = ("g8. [(a16)] g8 e4. | g8. [a16] g8 e4. | d'4 d8 b4. | c4 c8 g4. | a4 a8 c8. [b16] a8 | g8. [a16] g8 e4. | "
            "a4 a8 c8. [b16] a8 | g8. [a16] g8 e4. | d'4 d8 f8.-> [d16] b8 | c4. (e4) r8 | c8. [(g16)] e8 g8. [f16] d8 | c4.~ c4 r8")
SRC_A_REL = 35      # \relative c'' : c'' is the 35th diatonic step from C0 (7 per octave); the version sounds a major second higher (\transpose c d)
SRC_A_SHIFT = 2
# Source B, typed as printed: the soprano line of the 6/8 hymn setting in B-flat major on Mutopia (typeset by Steve Dunlop from cyberhymnal.org, public domain), absolute pitches.
SRC_B_LY = ("f'8. g'16 f'8 d'4. f'8. g'16 f'8 d'4. c''4 c''8 a'4. bes'4 bes'8 f'4. g'4 g'8 bes'8. a'16 g'8 f'8. g'16 f'8 d'4. g'4 g'8 bes'8. a'16 g'8 f'8. g'16 f'8 d'4. "
            "c''4 c''8 ees''8. c''16 a'8 bes'4. d'' bes'8. f'16 d'8 f'8. ees'16 c'8 bes2.")
# Source C, typed as printed: the melody of a 3/4 guitar transcription in G major on Mutopia (from an old manuscript image), \relative c''. Used only to show the 3/4 alternative.
SRC_C_LY = ("d4. e8 d4 | b2. | d4. e8 d4 | b2. | a'2 a4 | fis2. | g2 g4 | d2. | e2 e4 | g4. fis8 e4 | d4. e8 d4 | b2. | e2 e4 | g4. fis8 e4 | d4. e8 d4 | b2. | "
            "a'2 a4 | c4. a8 fis4 | g2 g4 | b2. | g4 d4 b4 | d4. c8 a4")
LY_STEP = {"c": 0, "d": 1, "e": 2, "f": 3, "g": 4, "a": 5, "b": 6}
LY_SEMI = [0, 2, 4, 5, 7, 9, 11]
LY_ACC = {"": 0, "is": 1, "es": -1, "s": -1}


def parse_ly(src, rel=None, shift=0):
    """LilyPond note text -> [(MIDI number, start, length in sixteenths)]. `rel` = the diatonic index of the \\relative reference pitch (None = absolute pitches, c' = 28).
    Rests advance time; a tie (~) joins the next note of the same pitch; slurs, beams, accents and bar lines are ignored; `shift` moves every pitch (semitones)."""
    out, t, prev, dur, dotted, tie = [], 0, rel, None, False, False
    src = re.sub(r'\^"[^"]*"', "", src).replace("->", " ")
    src = re.sub(r"[|\[\]()]", " ", src).replace("~", " ~ ")
    for tok in src.split():
        if tok == "~":
            tie = True
            continue
        m = re.fullmatch(r"([a-g]|r)(is|es|s|)([',]*)(\d*)(\.?)", tok)
        if not m:
            raise ValueError(f"cannot read LilyPond token {tok!r}")
        ltr, acc, marks, d, dot = m.groups()
        if d:
            dur, dotted = int(d), bool(dot)
        length = {1: 16, 2: 8, 4: 4, 8: 2, 16: 1}[dur]
        if dotted:
            length = length * 3 // 2
        if ltr == "r":
            t += length
            continue
        deg = LY_STEP[ltr]
        if rel is not None:
            base = (prev // 7) * 7 + deg
            idx = min([base - 7, base, base + 7], key=lambda c: (abs(c - prev), c)) + 7 * (marks.count("'") - marks.count(","))
            prev = idx
        else:
            idx = 7 * (3 + marks.count("'") - marks.count(",")) + deg
        o, dg = divmod(idx, 7)
        mid = 12 * (o + 1) + LY_SEMI[dg] + LY_ACC[acc] + shift
        if tie and out and out[-1][0] == mid:
            out[-1] = (mid, out[-1][1], out[-1][2] + length)
        else:
            out.append((mid, t, length))
        tie = False
        t += length
    return out


def chart_notes(chart):
    """[(pitch, start, length)] over the 12 bars, in sixteenths from the start of bar 1."""
    out, t = [], 0
    for bar in chart:
        for p, d in bar:
            out.append((p, t, d))
            t += d
    return out


def note_count():
    return sum(len(b) for b in CHART_C)


def bar_text(bar):
    return " · ".join(f"{p} {LEN_NAMES[d]}" for p, d in bar)


def downbeat(chart, bar):
    """The melody note on beat 1 of tune bar `bar` (1 to 12)."""
    return chart[bar - 1][0][0]


def pc_of(p):
    return midi(p) % 12


# ================================================================ chords: simple triads under the tune, one a bar (checked in code)
CHORDS_C = ["C", "C", "G", "C", "F", "C", "F", "C", "G", "C", "C", "C"]
ROOT_PC_C = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
TRIAD = (0, 4, 7)                                  # major triad: root, major third, perfect fifth
KEY_LETTERS = {"C": {0: "C", 2: "D", 4: "E", 5: "F", 7: "G", 9: "A", 11: "B"}, "BB": {10: "Bb", 0: "C", 2: "D", 3: "Eb", 5: "F", 7: "G", 9: "A"}}


def chord_pcs(name, key):
    """Pitch classes of a major triad whose root is the C-major letter `name`, moved into `key` (C: 0 semitones, B-flat: -2)."""
    shift = 0 if key == "C" else SHIFT_BB
    root = (ROOT_PC_C[name] + shift) % 12
    return [(root + i) % 12 for i in TRIAD]


def chord_letters(name, key):
    return [KEY_LETTERS[key][pc] for pc in chord_pcs(name, key)]


def chord_name(name, key):
    return chord_letters(name, key)[0]


def roman(name):
    return {"C": "I", "F": "IV", "G": "V"}[name]


def bar_pcs(chart, bar):
    out = []
    for p, _ in chart[bar - 1]:
        if pc_of(p) not in out:
            out.append(pc_of(p))
    return out


def passing(bar, key):
    """Melody notes of the bar that are not tones of its chord, as letter names."""
    ps = set(chord_pcs(CHORDS_C[bar - 1], key))
    return [KEY_LETTERS[key][pc] for pc in bar_pcs(CHARTS[key], bar) if pc not in ps]


# ================================================================ the five layers and the 16-bar layer map
SOUNDS = [("MELODY PAD", "rolltune", "MELODY", "A soft pad sound with a slow attack (Alchemy, Retro Synth or ES2, if your version has them)", "The tune from the chart, one note after another"),
          ("CHORD PAD", "rollpad", "HARMONY", "A second, airier pad sound, layered with a warm one", "The chord of the bar, held for the whole bar"),
          ("SUB BASS", "rollbass", "BASS", "A low, plain synth tone", "The chord’s root note, held for the whole bar"),
          ("TEXTURE", "noise", "TEXTURE", "Filtered noise or a soft wind-like sound from a synth", "A steady wash under everything: no notes to play"),
          ("BELL", "bell", "ACCENT", "A bell or a soft pluck", "A high note from the tune, now and then, to ring into the reverb")]
NSND = len(SOUNDS)
LAYERS = [s[0] for s in SOUNDS]
ARR_ROWS = [("MELODY PAD", [(3, 14)]), ("CHORD PAD", [(1, 16)]), ("SUB BASS", [(3, 16)]), ("TEXTURE", [(1, 16)]), ("BELL", [(7, 14)])]
ARR_SECTIONS = [("INTRO", 1, 2), ("THE TUNE", 3, 14), ("OUTRO", 15, 16)]
ARR_LAYERS = [r for r, _ in ARR_ROWS]
DUCKED = ["MELODY PAD", "CHORD PAD", "SUB BASS"]       # the layers the breathing is set on


def spans_text(spans):
    return ", ".join(f"{a}–{b}" if a != b else str(a) for a, b in spans)


def bars_of(nm):
    return [b for r, spans in ARR_ROWS if r == nm for a, c in spans for b in range(a, c + 1)]


def layers_in_bar(b):
    return [r for r, _ in ARR_ROWS if b in bars_of(r)]


# the swell: automation points on the chord pad's volume (bar, dB); bar 17 means the end of bar 16
SWELL = [(1, -24), (3, -8), (15, -8), (17, -30)]


def ms(x):
    """Seconds as a Fraction -> milliseconds as a Fraction."""
    return Fraction(x) * 1000


def gain_reduction(level_db, thresh=THRESH_DB, ratio=RATIO):
    """Gain reduction (dB) applied to a ducked track when the side-chain signal is at level_db: 0 below the threshold, then (level - threshold) x (1 - 1/ratio).
    With a 4:1 ratio, a side-chain signal 4 dB over the threshold is brought to 1 dB over it, which is 3 dB of gain reduction (English Wikipedia, Dynamic range compression)."""
    over = Fraction(level_db) - thresh
    return Fraction(0) if over <= 0 else over * (1 - Fraction(1, ratio))



def exact_dec(x, nd=2):
    return dec(x, nd)


# ================================================================ the project text (original; students read these pages)
SONG_FACTS = ("“Silent Night” is a traditional winter song. Its melody was composed by Franz Xaver Gruber (1787–1863) in 1818, for words that Joseph Mohr had written in 1816, and it was in print by the "
              "early 1830s. The melody is far older than any copyright, so it is in the public domain. This kit uses the melody only: no words, no recordings and no existing arrangement.")
THEME = ("An ambient piece keeps a melody and slows everything around it down: long pads that swell instead of starting, a reverb that rings for seconds, and a gentle sidechain “breath” once a bar. "
         "Students make every sound themselves, so there is no existing recording anywhere in the project.")
BUILD_NOTE = ("The skills here are the ones every slow, atmospheric track needs: a tempo that is worked out, a melody entered from a chart, pad sounds that sit on simple chords, a reverb set by time, "
              "a sidechain that moves the sound like breathing, and a layer map with a volume swell. They carry over to film scoring, game music and meditation apps.")
KEY_NOTE = ("The chart is printed in two keys: C major, which is easy to read in the Piano Roll, and B-flat major, the key of a hymn setting that was checked. The scores checked also show D major. "
            "Most scores of this melody are in 6/8, which is what this kit uses. Some hymnals print it in 3/4, with every 6/8 bar written as two bars and the note values doubled: the pitches are the same, so a 3/4 score can be used instead.")
OVERVIEW = ("Make a slow ambient rework of one traditional winter song in Logic Pro. Students work out a tempo of 66 BPM, counted in two in 6/8, with timing math, enter the 12-bar melody from a verified note chart, "
            "build pads on simple chords, add a long reverb, set up sidechain compression so the pads breathe once a bar, and plan a 16-bar piece on a layer map with a volume swell. "
            "Nobody needs to read notation: the chart is a piano-roll picture with note names.")
GOALS = ["Plan the track with timing math: counted in two, one pulse = 60 ÷ BPM seconds (909.09 ms at 66 BPM) and one 6/8 bar = 120 ÷ BPM seconds (1.818 s)",
         "Enter a 12-bar melody from a verified chart, in C major or B-flat major, and put simple chords and layered pad sounds under it",
         "Set a long reverb by its decay time, pre-delay and wet/dry balance, and work out how many bars the tail lasts",
         "Set up a slow sidechain breath once a bar, then build a 16-bar layer map with a volume swell and mix it"]
VOCAB = [("Ambient", "A style of music that puts tone and atmosphere ahead of beat and structure, often calm, with sustained sounds"),
         ("Pad", "A soft, sustained synth sound that fills the background, often with a slow attack so it swells in"),
         ("Reverb", "The sound of a space: reflections that build up and fade after a sound stops"),
         ("Decay", "The reverb’s decay time: how long it takes the reverb to fade out, often measured until it is 60 dB quieter"),
         ("Pre-delay", "A short gap between the dry sound and the start of its reverb, in milliseconds"),
         ("Sidechain", "A compressor input that lets one sound, here a silent trigger, control how much another sound is turned down"),
         ("Swell", "A gradual rise in volume, often drawn with automation, that makes a sound grow in"),
         ("Drone", "A sustained note or chord that holds under the music, here the sub bass and the pads")]
REQS = ["Choose 66 BPM (or another tempo from 60 to 70) and fill in the timing page: one bar = 120 ÷ BPM s (page @TIMING)",
        "Prepare the song and enter the 12-bar melody from the chart, in C major or B-flat major (pages @TUNE, @CHART1 and @CHART2)",
        "Put one simple chord under each bar and play it on two layered pad sounds, with a sub bass on the root (page @PADS)",
        "Add a long reverb with a decay of 3 to 6 seconds, set the pre-delay and the wet/dry balance (page @REVERB)",
        "Set up the sidechain so the pads and sub bass breathe once a bar, from a silent trigger, and write down your release time (page @SIDECHAIN)",
        "Plan a 16-bar piece on the layer map, draw a volume swell, mix with the checklist and bounce with the reverb tail (pages @LAYERS, @SWELL and @MIX)",
        "Present your piece and reflect on your choices (pages @PRESENT and @REFLECT)"]
FILE_NAME = "“Your Name – Ambient Rework”"
STEP_NAMES = ["Plan the tempo", "Enter the melody", "Build the pads", "Add the reverb", "Set up the breathing", "Layer, swell and mix", "Present &amp; get feedback"]
STEPS = ["<b>Plan the tempo</b> — Use the timing page (page @TIMING) to work out how long one pulse, one eighth note and one 6/8 bar last at 66 BPM, and set the project tempo",
         "<b>Enter the melody</b> — Read the song facts (page @TUNE), then enter the 12-bar melody from the chart in C major or B-flat major (pages @CHART1 and @CHART2)",
         "<b>Build the pads</b> — Play one chord a bar under the melody on two layered pad sounds, with the chord’s root on a sub bass (page @PADS; quick reference: page @LOGICREF)",
         "<b>Add the reverb</b> — Put a long reverb on the pads and bells, set its decay, pre-delay and wet/dry balance, and work out how many bars the tail lasts (page @REVERB)",
         "<b>Set up the breathing</b> — Duck the pads and sub bass with a compressor whose side chain listens to a silent trigger that plays once a bar, and time the release (page @SIDECHAIN)",
         "<b>Layer, swell and mix</b> — Fill in the 16-bar layer map (page @LAYERS), draw a volume swell with automation (page @SWELL), mix with the checklist (page @MIX) and bounce",
         "<b>Present &amp; get feedback</b> — Write three questions you want classmates to answer about your piece. Play it, point out the swell, the breath and the reverb tail as they arrive, "
         "and answer at least 2 of each classmate’s questions. Then reflect (page @REFLECT)."]
TIPS = ["Work out the tempo first: the bar length sets the breath, the reverb tail in bars and the length of the piece.",
        "Solo the trigger and a pad together while you set the sidechain: you should hear the pad dip once a bar, and not hear the trigger itself.",
        "Turn the reverb up until you can hear it, then back it down a little: a long tail needs space, so leave rests.",
        "Save a new version of your project at the end of each class, so you can always go back."]
CHECK = ["Bounced .mp3 or .wav of your piece, 16 bars long plus the reverb tail",
         "Zipped .logicx project file handed in",
         f"Files named correctly: {FILE_NAME}",
         "Timing page, melody check and layer map handed in",
         "Rubric self-score done (page @RUBRIC)",
         "I can say my tempo, how long one bar lasts, my reverb decay and where each section starts"]
RUBRIC_NOTE = "Each category is scored 1–5. Score yourself first; the final grade is the average of your score and your teacher’s."
LEVELS = [1, 2, 3, 4, 5]
RUBRIC = [
    ("Tempo & Melody", ["No tempo or melody", "A tempo is chosen but the math is missing or wrong", "Tempo set at about 66 BPM with some correct timing values and part of the melody",
                        "Correct pulse, eighth-note and bar lengths and the whole 12-bar melody entered from the chart", "All timing correct, plus section starts in seconds and a melody that matches the chart exactly"]),
    ("Pads & Chords", ["No pads", "Pads play, but they do not follow the chords", "One chord a bar on a pad, with some wrong or missing bars",
                       "One chord a bar on two layered pad sounds, with a sub bass on the roots", "A warm, slow pad with a swell in each chord and chords that fit the melody’s downbeats"]),
    ("Reverb & Breathing", ["No reverb or sidechain", "A reverb is added but it is hardly heard, or the sidechain does nothing", "A long reverb and a sidechain, but the release is not timed to the bar",
                            "A decay of 3 to 6 seconds with a set pre-delay, and pads that dip once a bar with a timed release", "A reverb and breath that sound like one space, compared at two release times"]),
    ("Layers & Mix", ["No layer plan or mix", "Layers play together all the time, with no plan", "A layer map with some sections, but an unclear mix or clipping",
                      "A 16-bar layer map with five layers, a volume swell, balanced levels and no clipping", "Layers that enter and leave on purpose, a swell that lands and a bounce that keeps the whole tail"]),
    ("Plan & Reflection", ["Plans, presentation or reflection missing", "Thin plan; little to say about choices", "Plan and reflection complete, with basic detail",
                           "Correct timing math, melody check and layer map; thoughtful reflection", "Insightful reflection and a polished presentation"]),
]
RUBRIC_TOTAL = 25
RUBRIC_SHORT = ["Correct timing math and the whole melody",
                "Layered pads on chords that fit the melody",
                "A long reverb and a timed sidechain breath",
                "A layer map, a swell and a balanced mix",
                "Insightful reflection and a polished presentation"]
RUBRIC_SLIDE_LINE = "Scored 1–5 · final grade = average of your score and mine, out of 25"
RUBRIC_ROW_PITCH = 0.86
RUBRIC_LINE_Y = 6.3

TN_REINFORCES = ("Teaches how a slow, atmospheric track is built and why it sounds the way it does. Students work out a tempo with arithmetic, enter a verified melody, put layered pad sounds on simple chords, "
                 "set a long reverb by its decay time, use sidechain compression as a slow breath, and plan layers and a volume swell, all in Logic Pro.")
STRUGGLES = ["The tempo feels twice as fast or slow as planned: your version’s tempo field may count quarter notes, not dotted quarters. Multiply the dotted-quarter tempo by 3/2 and check one bar against a clock (page @TIMING).",
             "The melody sounds wrong: check the key, the octave (Logic’s middle C is C3) and each bar against the chart, one bar at a time (pages @CHART1 and @CHART2).",
             "The reverb turns everything to mush: lower the wet amount or shorten the decay, and leave rests; compare the tail in bars with the notes (page @REVERB).",
             "The sidechain does nothing: the compressor’s side chain must listen to the trigger track, and the threshold must be low enough for the trigger to push the level over it (page @SIDECHAIN)."]
VAR_EASY = ("Keep one key (C major), use the chords on page " + str(pg("pads")) + " as written, play only the pads and the sub bass, and skip the bells and the texture.")
VAR_HARD = ("Compare two release times by ear and write which sounds better (page " + str(pg("sidechain")) + "). Or play the tune twice in a row, which makes a 28-bar piece "
            "(2 bars of intro, 24 bars of tune and 2 bars of outro), and work out its length at 66 BPM.")
RESOURCES = [("Timing page (page @TIMING)",
              "Milliseconds per pulse and per eighth note and seconds per bar at six tempos, the length of 4, 8, 12 and 16 bars at three tempos and the way back from seconds to bars."),
             ("The song and the melody chart (pages @TUNE–@CHART2)",
              "Song facts, a key and meter note, a piano-roll chart of the 12-bar melody in two keys with a table of every bar, and a checklist for entering it."),
             ("Pads and chords (page @PADS)",
              "A chord table for C and B-flat with a downbeat check, a layered-pad guide and a sub bass line."),
             ("Reverb and the slow sidechain (pages @REVERB and @SIDECHAIN)",
              "A decay graph with pre-delay, the tail in bars, a gain-reduction curve, a breathing graph at 66 BPM, release times and a signal chain."),
             ("Layer map, swell, mix and worked example (pages @LAYERS, @SWELL, @MIX and @EXAMPLE–@EXAMPLE2)",
              "A 16-bar layer map, a volume swell with times, a mix checklist, and an invented piece at 66 BPM. A model, not a template.")]
TN_NOTE = ("A good listening day: play each piece and ask the class two questions. Where did the swell begin, and where did the reverb tail end? "
           "Can you hear the pads dip once a bar? If a layer is hard to hear, find it on the layer map together. This kit includes no recordings and names no existing pieces.")
GRADING = ["The rubric: five categories, each scored 1–5, /25 (page @RUBRIC). Students score themselves first; the final grade is the "
           "average of their score and yours.",
           "Tempo & Melody (rubric row 1): check the timing page and compare the melody with the chart, bar by bar (pages @TIMING, @CHART1 and @CHART2).",
           "Pads & Chords (rubric row 2): listen for one chord a bar and check each downbeat against the chord table (page @PADS).",
           "Reverb & Breathing (rubric row 3): ask for the decay, the pre-delay and the release time and why; solo the trigger and a pad and listen for the dip (pages @REVERB and @SIDECHAIN).",
           "Layers & Mix (rubric row 4): play the whole piece and find the swell and each layer’s entrance on the layer map; check the mix checklist (pages @LAYERS, @SWELL and @MIX).",
           "Plan & Reflection (rubric row 5): the timing page, the feedback questions and the Reflection page (page @REFLECT) are the evidence."]
PACING = [
    {"n": 1, "owner": "Hear the idea, work out the tempo, and enter the melody.",
     "do": "Slides 1–8: the think-and-share, the project, the three classes, what ambient music is, the timing math, the melody on a roll and the song. Hand out the timing page, the song page and the chart. "
           "Before they leave, students have a tempo set and the 12-bar melody entered, at least in part.",
     "slides": (1, 8), "pages": ["timing", "tune", "chart1", "chart2", "proj1", "proj2", "proj3", "vocab"],
     "deck": "Slow tempo math · the melody · the song"},
    {"n": 2, "owner": "Add the pads and chords, then the reverb and the breath.",
     "do": "Slides 9–14: pads and chords, the reverb decay, setting the reverb in Logic, the breathing graph, ratio and threshold, and the sidechain steps. Demonstrate one chord on two layered pads, then the reverb, then the side chain: "
           "solo the trigger and a pad and listen for the dip. Walk the room with one question: how many bars does your reverb tail last?",
     "slides": (9, 14), "pages": ["pads", "reverb", "sidechain", "present"], "deck": "Pads and chords · reverb · the breath"},
    {"n": 3, "owner": "Plan the layers, draw the swell, mix, bounce, present and reflect.",
     "do": "Slides 15–20: the layer map, the volume swell, the mix, what to turn in, the rubric and presentation day. Students fill in the layer map, automate the swell, mix, bounce and present.",
     "slides": (15, 20), "pages": ["layers", "swell", "mix", "rubric", "present", "reflect"], "deck": "Layer map · swell · mix · presentations"},
]
PACING_EXTRA = (
    '<div class="cols" style="margin-top:4pt;gap:14pt"><div class="box acc-b"><span class="k">The one thing to do on Class 1</span>'
    '<p style="margin:0;font-size:10.6pt">Make sure every student leaves with the project tempo set and the melody entered in one key, so that Class 2 '
    'is all pads, reverb and sidechain. Listen to the melody on a plain piano sound before they go.</p></div>'
    '<div class="box"><span class="k">With two or four periods</span><p style="margin:0;font-size:10.6pt"><b>Two classes:</b> Class 1 is the tempo, the song and the melody; '
    'Class 2 is the pads, the reverb, the sidechain, the layer map, the mix and short presentations. <b>Four classes:</b> keep Classes 1 and 2, then spend Class 3 on the layer map, swell and mix, and '
    'Class 4 on presentations and reflection.</p></div></div>')
PACING_SIZE = 10.6
TN2_SIZE = 9.6

SONG_NOTE = ("No audio, recordings or words are included, and no existing arrangement, artist or album is named. Students make every "
             "sound themselves. The melody chart is the only music printed: it was checked note by note against two public-domain scores.")
VOICE_NOTE = ("Students make their OWN piece. They do not sample recordings, videos or games, and they do not copy anyone else’s arrangement. The only borrowed material is the public-domain melody, "
              "which students enter from the chart.")
CREDITS = ["The timing page, the chart drawings, the chord table, the reverb and sidechain graphs, the layer map, the checklists and the worked example: original work, Hudson Beat. "
           "The melody is a public-domain tune; the chart was typed for this kit and checked against two public-domain scores. No words, recordings or published editions are included.",
           "The cover illustration was made with digital and AI tools. No audio, video, album art, screenshots, presets, templates, links or "
           "chart data from other sources are included. No student work is included. The reverb and compressor guidance is general practice, "
           "given as starting points to set by ear."]
LOGIC_INTRO = ("Where to find the tools an ambient rework is likely to use. Demonstrate what your class needs on Classes 1 and 2 and then "
               "let students work. Names are from current Logic Pro versions; labels move between versions, so check yours.")
LOGIC_REF = [("Project and tempo", "File › New…, then a Software Instrument track. Set the project tempo in the control bar and the time signature to 6/8. This kit counts the dotted quarter note: 66 BPM means 66 dotted quarters a minute, "
              "two to a bar. Check which note your version’s tempo field counts: if it counts quarter notes, type 99 (66 × 3/2). Then time one bar against a clock: it should last about 1.82 s."),
             ("Enter the melody", "Play the melody from a keyboard or draw it in the Piano Roll from the chart on pages " + str(pg("chart1")) + " and " + str(pg("chart2")) + ". Logic’s middle C is named C3 by default, so subtract one from the octave numbers on the chart. "
              "Look for a transpose option on the region (if your version has one) to move the tune between keys."),
             ("Pads", "Add Software Instrument tracks with pad sounds; Alchemy, Retro Synth and ES2 (each if your version has them) are good places to look for slow-attack pads. Layer two pads on one chord: one warm and low, one airy and high. "
              "Draw one chord a bar in the Piano Roll, and the chord’s root on a low bass sound."),
             ("Texture and bells", "For the texture, look for a noise or wind-like sound in a synth (if your version has one) and hold one long note. For the bell, choose a bell or pluck sound and play single high notes from the tune."),
             ("Reverb", "Put a reverb on an auxiliary channel and turn up each layer’s send knob, or insert it on a track and use its mix control. ChromaVerb and Space Designer (if your version has them) are reverbs; look for controls "
              "named something like decay or reverb time, pre-delay and wet/dry or mix. Names and scales differ between plug-ins, so listen."),
             ("Sidechain compression", "Make a trigger track with one short note on the first beat of every bar, and keep it out of the mix: for example, turn its output down, if your version lets it still feed the side chain. "
              "Insert a Compressor plug-in on the pad and sub bass tracks, look for a Side Chain menu in the plug-in window (if your version has it) and choose the trigger track. "
              "Set the ratio, lower the threshold until the gain-reduction meter dips once a bar and set the release by ear, starting near one pulse (909.09 ms at 66 BPM)."),
             ("Automation and the swell", "Show the track’s automation (look for an Automation menu or button, if your version has one) and choose the volume parameter. Add points at the bars on page " + str(pg("swell")) + " and drag them to the dB values, "
              "or draw the line. Use the pad’s volume, not the master."),
             ("Mixer and bounce", "Open the Mixer (the key command is X by default, if your version has it) and set levels and pan. Keep the master peak below 0 dBFS with room to spare. Then File › Bounce › Project or Section (Command-B), MP3 or WAV, "
              "and make the bounce long enough to include the reverb tail (page " + str(pg("reverb")) + "). In Finder, Control-click the .logicx and choose Compress.")]
PRESENT_CHECK = [f"Files named {FILE_NAME}; the .mp3 or .wav and the zipped .logicx handed in",
                 "Reflection page done (page @REFLECT)", "Three questions for classmates written",
                 "Rubric self-score done (page @RUBRIC)"]
VOCAB_PROMPT = "Where it shows up in my piece:"
TN1_EXTRA = (
    '<div class="box acc-b" style="margin-top:4pt"><span class="k">Where this kit helps with each struggle</span><ul style="margin:0">'
    '<li style="font-size:12.8pt;margin-bottom:3pt">A tempo that feels wrong: the timing page (page @TIMING) gives the length of a pulse, an eighth note and a bar at six tempos, and the quick reference (page @LOGICREF) says what to check.</li>'
    '<li style="font-size:12.8pt;margin-bottom:3pt">A wrong note: the chart (pages @CHART1 and @CHART2) lists every bar in two keys.</li>'
    '<li style="font-size:12.8pt;margin-bottom:3pt">A muddy reverb: the reverb page (page @REVERB) shows the tail in bars at each decay time.</li>'
    '<li style="font-size:12.8pt;margin-bottom:0">A sidechain that does nothing: the signal chain and the breathing graph (page @SIDECHAIN) show the path, and the worked example (pages @EXAMPLE–@EXAMPLE2) shows a full set of choices.</li></ul></div>')
TN1_SIZE = 12.8
PROJ_SIZE = 10.9
VOCAB_GAP = 5
LOGIC_SIZE = 10.4
PROJ1_EXTRA = ""
RUBRIC_EXTRA = ""
_RUBRIC_EXTRA_OLD = ('<div class="box acc-b" style="margin-top:6pt;padding:5pt 10pt"><span class="k">Evidence to look at</span>'
                '<p style="margin:0;font-size:9.6pt;line-height:1.35">Tempo &amp; Melody: pages @TIMING, @CHART1 and @CHART2. Pads &amp; Chords: page @PADS. '
                'Reverb &amp; Breathing: pages @REVERB and @SIDECHAIN. Layers &amp; Mix: pages @LAYERS, @SWELL and @MIX. Plan &amp; Reflection: pages @TIMING, @PRESENT and @REFLECT.</p></div>')

# ================================================================ the worked example: an invented piece at 66 BPM
EX_BAR_S = bar_len(EX_BPM)                  # 1.8181... s
EX_WEAK = "I will play the tune slowly with a pad and a lot of reverb, and it will sound calm."
EX_STRONG = ("My piece is in 6/8 at 66 BPM, counted in two, in C major. One pulse lasts 60 ÷ 66 = 0.909 seconds and one bar lasts 120 ÷ 66 = 1.818 seconds, so 16 bars last 29.09 seconds. "
             "The melody has 12 bars and 46 notes, and the chords are C, C, G, C, F, C, F, C, G, C, C and C, one a bar. Two layered pads play the chords, with a sub bass on the roots. "
             "The reverb has a decay of 4 seconds, which is 2.2 bars, so I bounce 29.09 + 4 = 33.09 seconds. A silent trigger plays once a bar, so the pads breathe once every 1.818 seconds, with a release of 909.09 ms. "
             "My layer map has 5 layers in 3 sections: an intro in bars 1 to 2, the tune in bars 3 to 14 and an outro in bars 15 to 16. The chord pad swells from −24 dB to −8 dB over bars 1 to 3 and fades out over bars 15 to 17.")
EX_QUESTIONS = ["Could you hear the pads dip once a bar?",
                "Where did the swell begin, and where did the reverb tail end?",
                "Which layer did you notice first when the bells came in?"]
EX_NOTE = ("the sub bass and the pad hold the same notes, so the sound stays steady; the bells enter late, so the second half feels fuller; "
           "the outro keeps the chord pad and the texture, so the reverb tail has room to ring out")


# ================================================================ drawings (all in code, labels logged for the fit check)
def icon(kind, x, y, s=1.0):
    """A 64 x 64 line icon, drawn at (x, y) scaled by s. Strokes are 4 units; every shape stays at least 3 units inside the 64 x 64 box."""
    k = f'<g transform="translate({x:.1f},{y:.1f}) scale({s})" fill="#fff" stroke="#000" stroke-width="4" stroke-linejoin="round" stroke-linecap="round">'
    if kind == "drum":
        k += (f'<path d="M10 18 V44 A22 9 0 0 0 54 44 V18"/><ellipse cx="32" cy="18" rx="22" ry="9" fill="{ACC_LIGHT}"/>'
              f'<line x1="32" y1="27" x2="32" y2="44" stroke-width="3"/>')
    elif kind == "clap":
        k += (f'<ellipse cx="24" cy="40" rx="9" ry="17" transform="rotate(30 24 40)" fill="{ACC_LIGHT}"/><ellipse cx="40" cy="40" rx="9" ry="17" transform="rotate(-30 40 40)"/>'
              f'<line x1="32" y1="6" x2="32" y2="13" stroke-width="3"/><line x1="14" y1="11" x2="19" y2="17" stroke-width="3"/><line x1="50" y1="11" x2="45" y2="17" stroke-width="3"/>')
    elif kind == "hats":
        k += (f'<ellipse cx="32" cy="20" rx="24" ry="6"/><ellipse cx="32" cy="31" rx="24" ry="6" fill="{ACC_LIGHT}"/>'
              f'<line x1="32" y1="37" x2="32" y2="57"/><line x1="20" y1="57" x2="44" y2="57"/>')
    elif kind in ("rollbass", "rollpad", "rolltune"):
        k += '<rect x="5" y="13" width="54" height="38" rx="5"/>'
        bars = {"rollbass": [(12, 42, 24), (30, 42, 14), (48, 34, 8)], "rollpad": [(12, 24, 40), (12, 32, 40), (12, 40, 40)],
                "rolltune": [(12, 40, 8), (24, 32, 8), (36, 24, 8), (48, 32, 6)]}[kind]
        for bx, by, bl in bars:
            k += f'<line x1="{bx}" y1="{by}" x2="{bx + bl}" y2="{by}" stroke="{ACCENT}" stroke-width="6"/>'
    elif kind == "noise":
        k += (f'<rect x="5" y="13" width="54" height="38" rx="5"/><polyline points="10,32 16,22 22,40 28,18 34,44 40,24 46,38 54,30" fill="none" stroke="{ACCENT}" stroke-width="4"/>')
    elif kind == "bell":
        k += (f'<path d="M14 44 C14 20 20 12 32 12 C44 12 50 20 50 44 Z" fill="{ACC_LIGHT}"/><line x1="10" y1="44" x2="54" y2="44"/><circle cx="32" cy="52" r="5"/>')
    elif kind == "send":
        k += (f'<circle cx="14" cy="32" r="8" fill="{ACC_LIGHT}"/><line x1="24" y1="32" x2="50" y2="32"/><polyline points="42,24 50,32 42,40"/>')
    elif kind == "comp":
        k += (f'<rect x="5" y="10" width="54" height="44" rx="6"/><circle cx="22" cy="32" r="9" fill="{ACC_LIGHT}"/><line x1="22" y1="32" x2="27" y2="27" stroke-width="3"/>'
              f'<line x1="40" y1="20" x2="40" y2="44" stroke-width="3"/><line x1="48" y1="20" x2="48" y2="44" stroke-width="3"/><line x1="40" y1="30" x2="48" y2="30" stroke-width="3"/>')
    elif kind == "dip":
        k += (f'<polyline points="8,18 24,18 26,48 56,18" fill="none"/><line x1="8" y1="54" x2="56" y2="54" stroke-width="3"/>')
    elif kind == "speaker":
        k += (f'<rect x="14" y="6" width="36" height="52" rx="5"/><circle cx="32" cy="20" r="5" fill="{ACC_LIGHT}"/><circle cx="32" cy="41" r="10" fill="{ACC_LIGHT}"/>')
    else:
        raise ValueError(kind)
    return k + "</g>"



ICON_KINDS = ("drum", "rollbass", "rollpad", "rolltune", "noise", "bell", "send", "comp", "dip", "speaker")

def roll_body(notes, nsteps, bar_len, beat, lo, hi, W=1100, row_h=24, first_bar=0, chords=None, name="roll", key_w=80, head=30, fs_note=None):
    """A piano roll: rows are pitches lo..hi (MIDI numbers, black-key rows gray), columns are sixteenth notes, bars in bold, beats in gray.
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
        if s % bar_len == 0:
            out.append(f'<line x1="{x:.1f}" y1="{head - 4}" x2="{x:.1f}" y2="{head + gh}" stroke="#000" stroke-width="3"/>')
        elif s % beat == 0:
            out.append(f'<line x1="{x:.1f}" y1="{head}" x2="{x:.1f}" y2="{head + gh}" stroke="#7a7a7a" stroke-width="1.1"/>')
        else:
            out.append(f'<line x1="{x:.1f}" y1="{head}" x2="{x:.1f}" y2="{head + gh}" stroke="#c4c4c4" stroke-width=".8"/>')
    for b in range(nsteps // bar_len):
        lbl = "pickup" if first_bar + b == 0 else str(first_bar + b)
        out.append(D.t_(x0 + (b + .5) * bar_len * cw, head - 9, lbl, 18, 700))
        D.lab(name + " bars", lbl, 18, bar_len * cw - 6)
    fs = fs_note or min(row_h - 9, 16)
    for p, s, d in notes:
        r = hi - midi(p)
        assert 0 <= r < rows, (p, lo, hi)
        x, y, w, h = x0 + s * cw + 1.2, head + r * row_h + 2.5, d * cw - 2.4, row_h - 5
        out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="4" fill="#000"/>')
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
            out.append(f'<rect x="{x0 + s * cw + 2:.1f}" y="{yc}" width="{d * cw - 4:.1f}" height="34" rx="6" fill="{ACC_LIGHT}" stroke="{ACCENT}" stroke-width="2"/>')
            fz = 20 if D.text_w(ch, 20) <= d * cw - 14 else 16
            out.append(D.t_(x0 + (s + d / 2) * cw, yc + 24, ch, fz, 700))
            D.lab(name + " chords", ch, fz, d * cw - 8)
        H = yc + 44
    return padded("".join(out), W, H, 8)



ROLL_RANGE = {"C": (midi("C4"), midi("F5")), "BB": (midi("Bb3"), midi("Eb5"))}      # 18 rows each: the rows each key's chart needs


def tune_roll(key, a, b, W=1100, name=None, row_h=20):
    """Tune bars a..b-1 (1 = the first bar) in `key` as a piano roll: 12 sixteenth-note columns a bar, bold bar lines, gray lines on the two dotted-quarter pulses."""
    nts = [(p, s - (a - 1) * 12, d) for p, s, d in chart_notes(CHARTS[key]) if (a - 1) * 12 <= s < (b - 1) * 12]
    lo, hi = ROLL_RANGE[key]
    return roll_body(nts, (b - a) * 12, 12, 6, lo, hi, W, row_h, a, None, name or f"roll {key} {a}-{b}")


def roll_all(W=1600, name="roll deck"):
    return tune_roll("C", 1, 13, W, name, 18)


def hero_body():
    """The pre-made art (art/hero.png, used whole and unchanged). The viewBox is the whole 1400 x 1400 file plus 24 units of clear padding on every side, which --check proves from the file."""
    return (f'<image href="../art/hero.png" x="{-HX}" y="{-HY}" width="1400" height="1400"/>', HW, HH)


HX, HY, HW, HH = -24, -24, 1448, 1448


def layers_body(W=1600, name="layers"):
    """The 16-bar layer map at 66 BPM: three sections, five layers (one row each), bar numbers along the top, the number of layers sounding in each bar and seconds along the bottom."""
    gx = 200
    pw = W - gx - 34
    bw = pw / PIECE_BARS
    rh, gap = 50, 8
    top = 130
    band = {"MELODY PAD": "#555", "CHORD PAD": ACC_LIGHT, "SUB BASS": ACCENT, "TEXTURE": "#d9d9d9", "BELL": "#fff"}
    out = []
    for nm, a, b in ARR_SECTIONS:
        x0 = gx + (a - 1) * bw
        out.append(f'<rect class="sec" x="{x0 + 2:.1f}" y="12" width="{(b - a + 1) * bw - 4:.1f}" height="44" rx="8" fill="{ACCENT if nm == "THE TUNE" else "#000"}"/>')
        lbl = f"{nm} {a}–{b}"
        out.append(D.t_(x0 + (b - a + 1) * bw / 2, 42, lbl, 21, 700, fill_="#fff"))
        D.lab(name + " sections", lbl, 21, (b - a + 1) * bw - 12)
    for b in range(1, PIECE_BARS + 1):
        out.append(D.t_(gx + (b - 0.5) * bw, 98, str(b), 22, 700))
    out.append(D.t_(gx - 14, 98, "BAR", 22, 700, anchor="end", fill_=ACCENT))
    for r, (nm, spans) in enumerate(ARR_ROWS):
        y = top + r * (rh + gap)
        out.append(f'<rect class="lane" x="{gx}" y="{y}" width="{pw}" height="{rh}" fill="#fff" stroke="#bbb" stroke-width="2"/>')
        out.append(D.t_(gx - 14, y + rh / 2 + 8, nm, 22, 700, anchor="end"))
        D.lab(name + " rows", "MELODY PAD", 22, gx - 24)
        for a, b in spans:
            out.append(f'<rect class="block" x="{gx + (a - 1) * bw + 2:.1f}" y="{y + 5}" width="{(b - a + 1) * bw - 4:.1f}" height="{rh - 10}" rx="7" fill="{band[nm]}" stroke="#000" stroke-width="3"/>')
    bot = top + len(ARR_ROWS) * (rh + gap) - gap
    cy = bot + 30
    out.append(D.t_(gx - 14, cy + 36, "LAYERS", 22, 700, anchor="end", fill_=ACCENT))
    for b in range(1, PIECE_BARS + 1):
        out.append(D.t_(gx + (b - 0.5) * bw, cy + 34, str(len(layers_in_bar(b))), 22, 700, extra='class="cnt"'))
    bounds = [a for _, a, _ in ARR_SECTIONS] + [PIECE_BARS + 1]
    for k, bar in enumerate(bounds):
        x = gx + (bar - 1) * bw
        out.append(f'<line x1="{x:.1f}" y1="{top - 8}" x2="{x:.1f}" y2="{bot + 12}" stroke="#000" stroke-width="3" stroke-dasharray="9 7"/>')
        s = bar_start(EX_BPM, bar)
        out.append(D.t_(x, cy + 86, "0" if s == 0 else dec(s, 2), 24, 700, anchor="start" if k == 0 else ("end" if k == len(bounds) - 1 else "middle"), extra='class="secs"'))
    out.append(D.t_(gx - 14, cy + 86, "SECONDS", 22, 700, anchor="end", fill_=ACCENT))
    D.lab(name + " rows", "SECONDS", 22, gx - 24)
    cap = f"{PIECE_BARS} bars at {EX_BPM} BPM = {dec(PIECE_BARS * EX_BAR_S, 2)} seconds, with {len(ARR_ROWS)} layers. The number row shows how many layers sound in each bar."
    out.append(D.t_(gx + pw / 2, cy + 134, cap, 23, 700, "Source Sans 3"))
    D.lab(name + " cap", cap, 23, pw)
    return padded("".join(out), W, cy + 150, 16)


CHAIN_STAGES = [("TRIGGER TRACK", "drum", "one note a bar"), ("SIDE CHAIN", "send", "sends its level"), ("COMPRESSOR", "comp", "on pads, sub bass"),
                ("LEVEL DIPS", "dip", "once a bar"), ("MIX", "speaker", "the pads breathe")]


def chain_body(W=1620, name="chain"):
    """The sidechain signal chain from the kick to the mix: five stages (class "stage") joined by four arrows (class "arrow")."""
    stages = CHAIN_STAGES
    sw, sh, gap = 240, 214, 90
    out = []
    for i, (lbl, ic, sub) in enumerate(stages):
        x = 10 + i * (sw + gap)
        out.append(f'<rect class="stage" x="{x}" y="14" width="{sw}" height="{sh}" rx="14" fill="#fff" stroke="#000" stroke-width="4"/>')
        out.append(f'<circle cx="{x + 26}" cy="40" r="19" fill="#000"/>')
        out.append(D.t_(x + 26, 49, str(i + 1), 26, 700, fill_="#fff"))
        out.append(icon(ic, x + sw / 2 - 40, 46, 1.25))
        out.append(D.t_(x + sw / 2, 164, lbl, 28, 700))
        D.lab(name + " stages", lbl, 28, sw - 20)
        out.append(D.t_(x + sw / 2, 202, sub, 23, 500, "Source Sans 3", fill_=ACCENT))
        D.lab(name + " subs", sub, 23, sw - 20)
        if i < len(stages) - 1:
            ax = x + sw + 12
            out.append(f'<g class="arrow"><line x1="{ax}" y1="{14 + sh / 2}" x2="{ax + gap - 34}" y2="{14 + sh / 2}" stroke="#000" stroke-width="5" stroke-linecap="round"/>'
                       f'<polyline points="{ax + gap - 50},{14 + sh / 2 - 14} {ax + gap - 30},{14 + sh / 2} {ax + gap - 50},{14 + sh / 2 + 14}" fill="none" stroke="#000" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>')
    wtot = 10 + len(stages) * sw + (len(stages) - 1) * gap + 10
    cap = f"From the trigger to the mix in {len(stages)} stages: the trigger is silent, the pads and sub bass are turned down."
    out.append(D.t_(wtot / 2, 14 + sh + 48, cap, 25, 700, "Source Sans 3"))
    D.lab(name + " cap", cap, 25, wtot - 40)
    return padded("".join(out), wtot, 14 + sh + 66, 16)


REL_PULSES = Fraction(1)               # the example release is one pulse = half a bar


def breath_body(W=1500, name="breath"):
    """Two bars at 66 BPM drawn in time: a silent trigger on the first beat of each bar (class "trig") and the pad level, which dips at each trigger (class "dip") and rises in a straight line over
    the release time (the example release is one pulse, half a bar). A schematic: a real compressor's recovery curve is rounder."""
    gx = 200
    pw = W - gx - 50
    nbar = 2
    tot_ms = ms(EX_BAR_S) * nbar
    px = lambda t_ms: gx + float(Fraction(t_ms) / tot_ms) * pw
    top_y, low_y, trig_y = 210, 330, 92
    out = []
    out.append(f'<rect x="{gx}" y="52" width="{pw}" height="{low_y + 40 - 52}" fill="none" stroke="#000" stroke-width="4"/>')
    for k in range(nbar * PULSES_BAR + 1):
        x = px(ms(k * spb(EX_BPM)))
        if 0 < k < nbar * PULSES_BAR:
            out.append(f'<line x1="{x:.1f}" y1="52" x2="{x:.1f}" y2="{low_y + 40}" stroke="{"#777" if k % PULSES_BAR == 0 else "#ddd"}" stroke-width="{3 if k % PULSES_BAR == 0 else 1.5}"/>')
    out.append(D.t_(gx - 14, trig_y + 8, "TRIGGER", 24, 700, anchor="end"))
    out.append(D.t_(gx - 14, top_y + 8, "PAD", 24, 700, anchor="end"))
    out.append(D.t_(gx - 14, top_y + 36, "LEVEL", 24, 700, anchor="end"))
    D.lab(name + " rows", "TRIGGER", 24, gx - 24)
    rel = ms(REL_PULSES * spb(EX_BPM))
    for b in range(nbar):
        t0 = ms(b * EX_BAR_S)
        x0, x1 = px(t0), px(t0 + rel)
        out.append(f'<circle class="trig" cx="{x0 + 18:.1f}" cy="{trig_y}" r="16" fill="#fff" stroke="#000" stroke-width="4"/>')
        out.append(f'<polyline class="dip" points="{x0 + 3:.1f},{top_y} {x0 + 6:.1f},{low_y} {x1:.1f},{top_y}" fill="{ACC_LIGHT}" stroke="{ACCENT}" stroke-width="6" stroke-linejoin="round"/>')
        lbl = f"bar {b + 1}"
        out.append(D.t_(x0 + 12, low_y + 72, lbl, 22, 700, anchor="start"))
        D.lab(name + " steps", "bar 2", 22, 150)
        t_lbl = "0 ms" if t0 == 0 else f"{dec(t0, 2)} ms"
        out.append(D.t_(x0 + 12, low_y + 100, t_lbl, 22, 500, "Source Sans 3", anchor="start", fill_="#222"))
        D.lab(name + " times", "1818.18 ms", 22, 150)
    out.append(f'<line x1="{gx}" y1="{top_y}" x2="{gx + pw}" y2="{top_y}" stroke="#bbb" stroke-width="2" stroke-dasharray="6 6"/>')
    x0, x1 = px(0), px(rel)
    out.append(f'<line x1="{x0 + 6:.1f}" y1="{low_y + 24}" x2="{x1:.1f}" y2="{low_y + 24}" stroke="#000" stroke-width="4"/>')
    out.append(f'<polyline points="{x0 + 18:.1f},{low_y + 14} {x0 + 6:.1f},{low_y + 24} {x0 + 18:.1f},{low_y + 34}" fill="none" stroke="#000" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    out.append(f'<polyline points="{x1 - 12:.1f},{low_y + 14} {x1:.1f},{low_y + 24} {x1 - 12:.1f},{low_y + 34}" fill="none" stroke="#000" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    rl = f"release {dec(rel, 2)} ms"
    out.append(D.t_((x0 + x1) / 2 + 40, low_y + 6, rl, 24, 700, "Oswald", fill_="#000", extra='paint-order="stroke" stroke="#fff" stroke-width="7"'))
    D.lab(name + " rel", rl, 24, float(x1 - x0) - 60)
    cap = f"One bar = {dec(ms(EX_BAR_S), 2)} ms = 2 pulses. The pad dips once a bar and returns over the release (a schematic)."
    out.append(D.t_(gx + pw / 2, low_y + 140, cap, 23, 700, "Source Sans 3"))
    D.lab(name + " cap", cap, 23, pw)
    return padded("".join(out), W, low_y + 158, 16)


def reverb_body(W=1500, name="reverb"):
    """Reverb decay: level (0 to -60 dB) against the time after the sound stops (0 to 6 s). One straight line (class "decay") for each of the four decay times 3, 4, 5 and 6 s, each reaching -60 dB at
    its decay time (a straight line is the usual simplification), a thin band for the 80 ms pre-delay and a row that converts seconds to bars at 66 BPM."""
    gx, gy0, gy1 = 210, 70, 400
    pw = W - gx - 70
    xs = lambda t: gx + float(t) / 6 * pw
    ys = lambda db: gy0 + (-float(db)) / 60 * (gy1 - gy0)
    out = []
    for db in range(0, -61, -20):
        out.append(f'<line x1="{gx}" y1="{ys(db):.1f}" x2="{gx + pw}" y2="{ys(db):.1f}" stroke="#ccc" stroke-width="2"/>')
        out.append(D.t_(gx - 14, ys(db) + 8, str(db).replace("-", "−"), 30, 700, anchor="end"))
    for t in range(0, 7):
        out.append(f'<line x1="{xs(t):.1f}" y1="{gy0}" x2="{xs(t):.1f}" y2="{gy1}" stroke="#ccc" stroke-width="2"/>')
        out.append(D.t_(xs(t), gy1 + 36, str(t), 30, 700))
    pd = Fraction(EX_PREDELAY_MS, 1000)
    out.append(f'<rect class="predelay" x="{xs(0):.1f}" y="{gy0}" width="{xs(pd) - xs(0):.1f}" height="{gy1 - gy0}" fill="{ACC_LIGHT}" stroke="{ACCENT}" stroke-width="2"/>')
    out.append(f'<rect x="{gx}" y="{gy0}" width="{pw}" height="{gy1 - gy0}" fill="none" stroke="#000" stroke-width="4"/>')
    styles = {3: "", 4: "", 5: "", 6: ""}
    shade = {3: "#999", 4: ACCENT, 5: "#555", 6: "#000"}
    for d in DECAYS:
        out.append(f'<line class="decay" x1="{xs(pd):.1f}" y1="{ys(0):.1f}" x2="{xs(d):.1f}" y2="{ys(-60):.1f}" stroke="{shade[d]}" stroke-width="{7 if d == EX_DECAY else 5}" stroke-linecap="round"'
                   f'{"" if d != 5 else " stroke-dasharray=\"16 9\""}/>')
        out.append(f'<circle cx="{xs(d):.1f}" cy="{ys(-60) - 3:.1f}" r="8" fill="{shade[d]}"/>')
    pl = f"pre-delay {EX_PREDELAY_MS} ms"
    out.append(D.t_(xs(0) + 34, gy0 - 18, pl, 28, 700, anchor="start", fill_=ACCENT))
    out.append(f'<line x1="{(xs(0) + xs(pd)) / 2:.1f}" y1="{gy0 - 30}" x2="{(xs(0) + xs(pd)) / 2:.1f}" y2="{gy0}" stroke="{ACCENT}" stroke-width="3"/>')
    D.lab(name + " pre", pl, 28, 260)
    lx, ly = gx + pw - 340, gy0 + 20
    out.append(f'<rect class="legend" x="{lx}" y="{ly}" width="320" height="{len(DECAYS) * 34 + 16}" rx="8" fill="#fff" stroke="#000" stroke-width="3"/>')
    for i, d in enumerate(DECAYS):
        yy = ly + 28 + i * 34
        out.append(f'<line x1="{lx + 16}" y1="{yy}" x2="{lx + 76}" y2="{yy}" stroke="{shade[d]}" stroke-width="{7 if d == EX_DECAY else 5}" stroke-linecap="round"{"" if d != 5 else " stroke-dasharray=\"16 9\""}/>')
        t = f"decay {d} s" + (" (example)" if d == EX_DECAY else "")
        out.append(D.t_(lx + 92, yy + 8, t, 24, 700, anchor="start"))
        D.lab(name + " legend", "decay 4 s (example)", 24, 215)
    for k in (1, 2, 3):
        out.append(D.t_(xs(k * EX_BAR_S), gy1 + 80, f"{k} bar" + ("s" if k > 1 else ""), 24, 700, fill_=ACCENT, extra='class="barmark"'))
        out.append(f'<line x1="{xs(k * EX_BAR_S):.1f}" y1="{gy1 + 46}" x2="{xs(k * EX_BAR_S):.1f}" y2="{gy1 + 54}" stroke="{ACCENT}" stroke-width="4"/>')
    out.append(D.t_(gx - 14, gy1 + 80, "BARS", 24, 700, anchor="end", fill_=ACCENT))
    out.append(D.t_(gx + pw / 2, gy1 + 122, "TIME AFTER THE SOUND STOPS (seconds)", 30, 700))
    D.lab(name + " xaxis", "TIME AFTER THE SOUND STOPS (seconds)", 30, pw)
    out.append(D.t_(56, (gy0 + gy1) / 2, "REVERB LEVEL (dB)", 30, 700, extra=f'transform="rotate(-90 56 {(gy0 + gy1) / 2})"'))
    D.lab(name + " yaxis", "REVERB LEVEL (dB)", 30, gy1 - gy0)
    cap = "Decay time = how long the reverb takes to fall 60 dB. Bars are at 66 BPM. Example values, not defaults."
    out.append(D.t_(gx + pw / 2, gy1 + 166, cap, 27, 700, "Source Sans 3"))
    D.lab(name + " cap", cap, 27, pw + 60)
    return padded("".join(out), W, gy1 + 184, 16)


def swell_body(W=1500, name="swell"):
    """The chord pad's volume automation over the 16-bar piece: four breakpoints (class "pt") joined by one line (class "line"), the bars along the bottom with seconds under them."""
    gx, gy0, gy1 = 210, 100, 400
    pw = W - gx - 70
    xs = lambda bar: gx + (bar - 1) / PIECE_BARS * pw
    ys = lambda db: gy0 + (-float(db)) / 40 * (gy1 - gy0)
    out = []
    for nm, a, b in ARR_SECTIONS:
        x0 = xs(a)
        out.append(f'<rect class="sec" x="{x0 + 2:.1f}" y="12" width="{xs(b + 1) - x0 - 4:.1f}" height="44" rx="8" fill="{ACCENT if nm == "THE TUNE" else "#000"}"/>')
        lbl = f"{nm} {a}–{b}"
        out.append(D.t_((x0 + xs(b + 1)) / 2, 42, lbl, 21, 700, fill_="#fff"))
        D.lab(name + " sections", lbl, 21, xs(b + 1) - x0 - 12)
    for db in range(0, -41, -10):
        out.append(f'<line x1="{gx}" y1="{ys(db):.1f}" x2="{gx + pw}" y2="{ys(db):.1f}" stroke="#ccc" stroke-width="2"/>')
        out.append(D.t_(gx - 14, ys(db) + 8, str(db).replace("-", "−"), 30, 700, anchor="end"))
    out.append(f'<rect x="{gx}" y="{gy0}" width="{pw}" height="{gy1 - gy0}" fill="none" stroke="#000" stroke-width="4"/>')
    pts = " ".join(f"{xs(b):.1f},{ys(db):.1f}" for b, db in SWELL)
    out.append(f'<polyline class="line" points="{pts}" fill="none" stroke="{ACCENT}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>')
    for i, (b, db) in enumerate(SWELL):
        out.append(f'<circle class="pt" cx="{xs(b):.1f}" cy="{ys(db):.1f}" r="11" fill="#fff" stroke="#000" stroke-width="4"/>')
        lab = f"{db} dB".replace("-", "−")
        if i == 0:
            lx, ly, la = xs(b) + 20, ys(db) + 30, "start"
        elif i == len(SWELL) - 1:
            lx, ly, la = xs(b) - 12, ys(db) + 46, "end"
        else:
            lx, ly, la = xs(b), ys(db) - 24, "middle"
        out.append(D.t_(lx, ly, lab, 28, 700, anchor=la, extra='class="ptl" paint-order="stroke" stroke="#fff" stroke-width="8" stroke-linejoin="round"'))
        D.lab(name + " pts", "−24 dB", 28, 120)
        bl = f"bar {b}"
        a2 = "start" if i == 0 else ("end" if i == len(SWELL) - 1 else "middle")
        out.append(D.t_(xs(b), gy1 + 38, bl, 28, 700, anchor=a2))
        out.append(D.t_(xs(b), gy1 + 74, ("0" if bar_start(EX_BPM, b) == 0 else dec(bar_start(EX_BPM, b), 2)) + " s", 26, 500, "Source Sans 3", anchor=a2, fill_="#222", extra='class="secs"'))
    hold = "hold at −8 dB"
    out.append(D.t_((xs(3) + xs(15)) / 2, ys(-8) + 58, hold, 28, 700, fill_=ACCENT))
    D.lab(name + " hold", hold, 28, xs(15) - xs(3) - 40)
    out.append(D.t_(56, (gy0 + gy1) / 2, "PAD VOLUME (dB)", 30, 700, extra=f'transform="rotate(-90 56 {(gy0 + gy1) / 2})"'))
    D.lab(name + " yaxis", "PAD VOLUME (dB)", 30, gy1 - gy0)
    cap = "Automation points at the start of bars 1, 3, 15 and 17 (the end of bar 16). Example values for the pad’s volume."
    out.append(D.t_(gx + pw / 2, gy1 + 122, cap, 26, 700, "Source Sans 3"))
    D.lab(name + " cap", cap, 26, pw + 60)
    return padded("".join(out), W, gy1 + 140, 16)


DRAWINGS = {"hero": hero_body, "roll": roll_all, "chain": lambda: chain_body(1620, "chain deck"), "breath": lambda: breath_body(1500, "breath deck"),
            "curve": lambda: curve_body(1500, "curve deck"), "reverb": lambda: reverb_body(1500, "reverb deck"), "layers": lambda: layers_body(1600, "layers deck"),
            "swell": lambda: swell_body(1500, "swell deck")}
DRAWING_PX = {"hero": 1340, "roll": 2000, "chain": 2000, "breath": 1800, "curve": 1800, "reverb": 1800, "layers": 2000, "swell": 1800}
SIDE = {"roll": ["12 bars of 6/8, 46 notes", "Bold lines are bars, gray lines are pulses"],
        "reverb": ["The decay is the time to fall 60 dB", "Four decay times, in seconds and bars"],
        "breath": ["The pad dips once a bar", "Release: one pulse, 909.09 ms"],
        "curve": ["4:1 turns 4 dB over into 3 dB down", "Example settings, not defaults"],
        "chain": ["A silent trigger sends its level", "The compressor turns the pads down"],
        "layers": ["5 layers, 3 sections", "16 bars at 66 BPM are 29.09 seconds"],
        "swell": ["The chord pad swells in and fades out", "Four automation points"]}
# extra drawings used on pages only, rendered alone on a transparent ground by --check as well
PAGE_DRAWINGS = {"roll-1": lambda: tune_roll("C", 1, 7, 1100, "roll page 1", 20), "roll-2": lambda: tune_roll("C", 7, 13, 1100, "roll page 2", 20),
                 "chain-page": lambda: chain_body(1620, "chain page"), "breath-page": lambda: breath_body(1500, "breath page"), "curve-page": lambda: curve_body(1500, "curve page"),
                 "reverb-page": lambda: reverb_body(1500, "reverb page"), "layers-page": lambda: layers_body(1600, "layers page"), "swell-page": lambda: swell_body(1500, "swell page")}


def label_extras():
    for k, fn in PAGE_DRAWINGS.items():
        fn()
def ptl_pos(db, xs, ys, frame_r):
    """Where the data label of the dot at kick level db sits: above the dot, except the dot on the threshold line (upper left) and the dot on the frame's right edge (the 15), whose label goes below and to the left so its halo stays clear of the frame and the curve."""
    x, y = xs(db), ys(gain_reduction(db))
    if x > frame_r - 40:
        return x - 16, y + 62, "end"
    if db == THRESH_DB:          # the dot on the dashed threshold line: label to its upper left, clear of the line
        return x - 18, y - 22, "end"
    if gain_reduction(db) >= 10:  # a two-digit label would run into the rising curve on its right: shift it left
        return x + 8, y - 22, "end"
    return x, y - 22, "middle"


def curve_body(W=1500, name="curve"):
    """The gain-reduction curve for the stated threshold and ratio: the kick's level at the side chain (-40 to 0 dB) against the gain reduction on a ducked track (0 to 16 dB),
    plotted from gain_reduction(). The polyline is the line; every dot (class "pt") is one level of the table, labeled with its gain reduction."""
    gx, gy0, gy1 = 210, 70, 400
    pw = W - gx - 70
    xs = lambda db: gx + (db + 40) / 40 * pw
    ys = lambda gr: gy1 - float(gr) / 16 * (gy1 - gy0)
    out = []
    for db in range(-40, 1, 10):
        out.append(f'<line x1="{xs(db):.1f}" y1="{gy0}" x2="{xs(db):.1f}" y2="{gy1}" stroke="#ccc" stroke-width="2"/>')
        out.append(D.t_(xs(db), gy1 + 36, str(db).replace("-", "−"), 30, 700))
    for gr in range(0, 17, 4):
        out.append(f'<line x1="{gx}" y1="{ys(gr):.1f}" x2="{gx + pw}" y2="{ys(gr):.1f}" stroke="#ccc" stroke-width="2"/>')
        out.append(D.t_(gx - 14, ys(gr) + 8, str(gr), 30, 700, anchor="end"))
    out.append(f'<rect x="{gx}" y="{gy0}" width="{pw}" height="{gy1 - gy0}" fill="none" stroke="#000" stroke-width="4"/>')
    out.append(f'<line x1="{xs(THRESH_DB):.1f}" y1="{gy0}" x2="{xs(THRESH_DB):.1f}" y2="{gy1}" stroke="{ACCENT}" stroke-width="4" stroke-dasharray="10 7"/>')
    lbl = f"threshold {THRESH_DB} dB".replace("-", "−")
    out.append(D.t_(xs(THRESH_DB) - 12, gy0 + 28, lbl, 30, 700, anchor="end", fill_=ACCENT))
    D.lab(name + " thr", lbl, 30, xs(THRESH_DB) - gx - 20)
    pts = " ".join(f"{xs(db):.1f},{ys(gain_reduction(db)):.1f}" for db in (-40, THRESH_DB, 0))
    out.append(f'<polyline class="line" points="{pts}" fill="none" stroke="#000" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>')
    for db in TRIG_LEVELS:
        g = gain_reduction(db)
        out.append(f'<circle class="pt" cx="{xs(db):.1f}" cy="{ys(g):.1f}" r="11" fill="{ACCENT}" stroke="#000" stroke-width="3.5"/>')
        lx, ly, la = ptl_pos(db, xs, ys, gx + pw)
        out.append(D.t_(lx, ly, exact(g), 30, 700, anchor=la, extra='class="ptl" paint-order="stroke" stroke="#fff" stroke-width="8" stroke-linejoin="round"'))
    ratio_txt = f"ratio {RATIO}:1"
    out.append(D.t_(xs(-30), ys(10), ratio_txt, 36, 700, fill_=ACCENT))
    D.lab(name + " ratio", ratio_txt, 36, 260)
    out.append(D.t_(gx + pw / 2, gy1 + 82, "TRIGGER LEVEL AT THE SIDE CHAIN (dB)", 30, 700))
    D.lab(name + " xaxis", "TRIGGER LEVEL AT THE SIDE CHAIN (dB)", 30, pw)
    out.append(D.t_(56, (gy0 + gy1) / 2, "GAIN REDUCTION (dB)", 30, 700, extra=f'transform="rotate(-90 56 {(gy0 + gy1) / 2})"'))
    D.lab(name + " yaxis", "GAIN REDUCTION (dB)", 30, gy1 - gy0)
    cap = f"Example settings: 4:1 turns 4 dB over the threshold into 3 dB down. Not Logic’s defaults."
    out.append(D.t_(gx + pw / 2, gy1 + 128, cap, 27, 700, "Source Sans 3"))
    D.lab(name + " cap", cap, 27, pw + 60)
    return padded("".join(out), W, gy1 + 146, 16)


# ================================================================ intro deck: (class, kind, title, body, speaker notes)
SLIDES = [
    (1, "title", "Silent Night Ambient", "Slow pads, long reverb",
     "Class 1, the first minute. No audio is included in this deck. Open with the idea: you will make a slow ambient rework of one traditional winter song at about 66 BPM. Long pads swell in, a reverb rings for seconds, "
     "and the whole sound breathes once a bar. Nobody needs to read music, and no existing recording or arrangement is used."),
    (1, "listen", "Hear the piece", "Think, then share|Teacher: read aloud, no audio plays. A soft pad swells in so slowly that nobody can say when it began. One bell note rings on and on, fading over several seconds. "
     "Underneath, the whole sound seems to breathe.|What would you call a sound that is slow and long?|Where would a bell note go so that it can ring?|What makes a quiet room feel calm?",
     "Read the scene aloud slowly and ask the three questions. Take a few answers. Nothing is played from a speaker. Students will say words like slow, soft or spacious. Write them on the board. "
     "The project turns each idea into a tool with a number attached: a tempo, a chart, a pad, a reverb decay and a sidechain."),
    (1, "bullets", "What is the Ambient Rework?", "Rework one traditional winter song|Work out the tempo: 66 BPM in 6/8|Enter the melody from a chart|Add pads, a long reverb and a slow breath",
     "The project in four lines. Every student reworks one public-domain melody in Logic Pro. They work out the tempo with arithmetic, enter a 12-bar melody from a verified chart, put layered pad sounds on simple chords, "
     "add a long reverb, set up sidechain compression so the pads breathe once a bar, and plan a 16-bar piece with a volume swell. No audio ships: students make every sound."),
    (1, "days", "Three classes", "",
     "The shape of the project. Class 1: hook, what ambient music is, the timing math, the melody and the song. Class 2: pads and chords, the reverb and the sidechain breath. Class 3: the layer map, the swell, "
     "mix, bounce, present and reflect. The badge on this slide reads Classes 1 to 3 because it covers all three. With two classes, do the tempo, song and melody in Class 1 and the rest in Class 2; "
     "with four, add a day for presentations. Hand out the timing page and the song page now."),
    (1, "bullets", "What is ambient music?", "Tone and atmosphere come before beat|Sounds are sustained, often for a long time|A drone holds one note underneath|It is often calm, with a lot of space",
     "Class 1. Ambient music is a genre that emphasizes tone and atmosphere over traditional musical structure or rhythm. It is often peaceful sounding, and it uses textural layers of sound that can reward both passive and active listening. "
     "Some works use sustained or repeated notes, as in drone music, which emphasizes sustained sounds. Ask the class what they would hold under a slow melody. Hold that thought for Class 2."),
    (1, "bullets", "The math: 66 BPM", "In 6/8 counted in two, a dotted quarter gets 66|One pulse lasts 60 ÷ 66 = 0.909 s (909.09 ms)|One bar lasts 2 × 60 ÷ 66 = 1.818 s|16 bars last 29.09 s",
     f"Class 1, the key idea. A 6/8 bar holds six eighth notes, felt as two groups of three, so it has two dotted-quarter pulses. In this kit the BPM counts the dotted quarter note. One pulse lasts 60 divided by the tempo, "
     f"one eighth note lasts 20 divided by the tempo and one bar lasts 120 divided by the tempo: at 66 BPM that is 909.09 milliseconds, 303.03 milliseconds and 1.818 seconds. A 16-bar piece lasts 29.09 seconds. "
     f"If your version's tempo field counts quarter notes, type 99, which is 66 times 3 over 2. The timing page is page {pg('timing')}."),
    (1, "pic", "The melody on a roll", "roll",
     f"Class 1. The 12-bar melody in C major as a piano-roll picture: 46 notes, with bold lines for bars and gray lines for the two pulses of each bar. Each bar has 12 sixteenth-note columns. The notes run from C4 up to F5; "
     f"Logic names middle C as C3, so subtract one from the octave numbers. The chart was typed in C major and in B-flat major and checked note by note against two public-domain scores. "
     f"The two chart pages are pages {pg('chart1')} and {pg('chart2')}."),
    (1, "bullets", "Prepare the song", "The melody is public domain; its words are not used|Composed in 1818; in print by the early 1830s|Most scores are in 6/8; some hymnals use 3/4|Enter it in C major or B-flat major",
     f"Class 1. The song is a traditional winter song. Its melody was composed by Franz Xaver Gruber in 1818, for words written in 1816, and it was in print by the early 1830s; it is far older than any copyright. This kit uses the melody only. "
     f"The scores we checked are in 6/8; some hymnals print the same pitches in 3/4, with every bar written as two. Students pick a key and enter the tune. The song page is page {pg('tune')}."),
    (2, "bullets", "Pads and chords", "One chord a bar: C, F and G in C major|Play two pad sounds together on each chord|The sub bass holds the chord’s root|Check each bar’s first melody note against its chord",
     f"Class 2. One simple chord under each bar of the tune: C, C, G, C, F, C, F, C, G, C, C and C in C major, which are the I, IV and V chords. Each chord is built from the scale by stacking thirds. A pad sound with a slow attack plays the chord for the whole bar, "
     f"and a second, airier pad sits on top. The sub bass holds the root. Students check that the melody note on beat 1 of each bar is one of the chord's three notes; it is, in every bar. The chord page is page {pg('pads')}."),
    (2, "pic", "Reverb: decay and pre-delay", "reverb",
     f"Class 2. Reverb is the sound of a space: reflections that build up and then fade after a sound stops. The reverb time, or decay time, is how long it takes the sound to fall by 60 decibels. "
     f"The graph shows four decay times, 3, 4, 5 and 6 seconds, which this kit suggests as a long decay. At 66 BPM a bar is 1.818 seconds, so a 4-second tail lasts 2.2 bars. Pre-delay is a short gap before the reverb begins; the example is 80 milliseconds. "
     f"The reverb page is page {pg('reverb')}."),
    (2, "steps", "Add the reverb in Logic", "Put a reverb on an auxiliary channel, or insert it on a track|Look for decay, pre-delay and wet/dry, if your version has them|Start with a decay of 3 to 6 seconds|"
     "Turn it up until you hear it, then back it down a little|Work out how many bars the tail lasts",
     f"Class 2. Demonstrate on the projector. A reverb on an auxiliary channel is shared by several tracks, each with its own send knob; a reverb inserted on one track has its own wet/dry control. ChromaVerb and Space Designer are reverbs in current Logic Pro versions "
     f"(if your version has them). Control names and scales differ between plug-ins, so listen. Then divide the decay by 1.818 to get the tail in bars. The quick reference is page {pg('logicref')}."),
    (2, "pic", "The breath in time", "breath",
     f"Class 2. Two bars at 66 BPM drawn in time. A silent trigger plays once on the first beat of each bar, at 0 and 1818.18 milliseconds. At each trigger the pad level dips and then rises over the release time; the example release is one pulse, 909.09 milliseconds, "
     f"so the pad is back at full level halfway through the bar. That is one breath a bar. This is a schematic: a real compressor recovers on a curve, and there is no industry standard for what the time numbers mean, so students set the release by ear. The page is page {pg('sidechain')}."),
    (2, "pic", "Ratio and threshold", "curve",
     f"Class 2. The gain-reduction curve for this kit's example settings: a threshold of minus 20 dB and a ratio of 4:1. Below the threshold nothing happens. Above it, every 4 dB over is turned down by 3 dB, which is the ratio worked example. "
     f"A trigger at 0 dB is 20 dB over the threshold, so it turns the pad down by 15 dB. The six plotted points are 0, 3, 6, 9, 12 and 15 dB. These are the kit's own example values, not Logic's defaults: in Logic students lower the threshold until the meter dips once a bar. The page is page {pg('sidechain')}."),
    (2, "steps", "Set up the sidechain in Logic", "Make a trigger track with one note on beat 1 of every bar|Keep it silent, if your version lets it feed the side chain|"
     "Insert a Compressor on the pad and sub bass tracks|Pick the trigger in the Side Chain menu, if there is one|Lower the threshold until the meter dips once a bar",
     f"Class 2. Demonstrate on the projector. Make a trigger track with one short note on beat 1 of every bar. Some setups let a track feed the side chain while keeping it out of what you hear, for example by turning its output down; check by listening, "
     f"because you should hear the pad dip and not hear the trigger. Insert a Compressor plug-in on the pad, look for a Side Chain menu (if your version has it) and choose the trigger. Start the release near one pulse, 909.09 milliseconds, then decide by ear. "
     f"Menu names move between versions; the quick reference on page {pg('logicref')} hedges where they do."),
    (3, "pic", "The layer map", "layers",
     f"Class 3. A 16-bar piece at 66 BPM: an intro in bars 1 to 2, the tune in bars 3 to 14 and an outro in bars 15 to 16. There are 5 layers: melody pad, chord pad, sub bass, texture and bell. "
     f"The number row shows how many layers sound in each bar: 2 in bars 1 to 2, 4 in bars 3 to 6, 5 in bars 7 to 14 and 3 in bars 15 to 16. 16 bars of 1.818 seconds are 29.09 seconds, and the sections start at 0, 3.64, 25.45 and end at 29.09 seconds. The layer map is page {pg('layers')}."),
    (3, "pic", "The volume swell", "swell",
     f"Class 3. The chord pad's volume drawn as automation: four points at the start of bars 1, 3, 15 and 17, which is the end of bar 16. It swells from minus 24 dB to minus 8 dB over bars 1 and 2, which last 3.64 seconds, "
     f"a rise of 4.4 dB a second. It holds through the tune, then fades to minus 30 dB over the last 3.64 seconds, 6.05 dB a second. These are example values for the pad's volume. The swell page is page {pg('swell')}."),
    (3, "bullets", "Mix: start with the pads", "Set the chord pad and the sub bass first|Bring in the melody pad, then the texture and the bell|Leave the master below 0 dBFS with room to spare|Bounce long enough to keep the whole reverb tail",
     f"Class 3. Set the chord pad and the sub bass first because they carry the sound, then bring in the melody pad, the texture and the bell. The reverb should give the piece space without hiding the melody: if it does, lower the wet amount or shorten the decay. "
     f"Leave plenty of headroom on the master and keep the peak below 0 dBFS. The bounce must run past bar 16 by the reverb decay: 29.09 plus 4 is 33.09 seconds. The mix checklist is on page {pg('mix')}."),
    (3, "check", "What you turn in", "Bounced .mp3 or .wav, 16 bars plus the tail|Zipped .logicx project|Named: Your Name – Ambient Rework|Timing page, melody check and layer map|Reflection page|Rubric self-score and three questions",
     "Class 3. The submission checklist, shortened to fit the slide. Show where students hand in. The file name is Your Name, then Ambient Rework. Check the length before students bounce: "
     "the bounce should run all 16 bars, which is 29.09 seconds at 66 BPM, plus the reverb tail; the timing page shows how many seconds that is at other tempos."),
    (3, "rubric", "How it’s scored", "",
     "The rubric: five categories, each scored 1 to 5, for a total out of 25. Students score themselves first; the final grade is the average of their score and yours. "
     "The slide reads the 5 column of each category aloud. Hand out the rubric page so students can self-score before they present."),
    (3, "closer", "One last thing…", "Work out the tempo.|Let the pads swell slowly.|Give the reverb room to ring.|Then let the breath carry it.",
     "Close with presentation day: each student plays the piece and points out the swell, the breath and the end of the reverb tail as they arrive, with their bar numbers, then takes questions. Ask the class which choice did the most for the calm of the piece. "
     "No audio is included in this resource; the sounds are the students' own."),
]
SHOTS1 = [("pacing", "Pacing guide", "3 class periods, slide by slide"), ("chart1", "Melody chart", "12 bars of 6/8 in two keys"),
          ("reverb", "Reverb page", "decay, pre-delay, tail in bars")]
SHOTS2 = [1, 7, 10, 12, 15, 16]
SHOTS3 = [("timing", "Timing math"), ("chart1", "Melody chart"), ("pads", "Chord table"), ("reverb", "Reverb"), ("sidechain", "Sidechain"), ("layers", "Layer map"),
          ("swell", "Swell"), ("mix", "Mix")]
PREVIEW_PICKS = ["pacing", "chart1", "reverb", "layers"]

COVER_A = "Pads, reverb, slow sidechain"
COVER_C = "Logic Pro · 66 BPM · Pads · Reverb · Sidechain"
PDF_COVER = dict(a=26, b=42, c=15, art=5.0)
SQ_COVER = dict(a=36, b=140, c=27, art=470, gap=20)
SQ_B_LINES = ["Ambient", "Rework"]
SQ_SUB = "3 class periods · one traditional winter song at 66 BPM"
SQ_HEADS = {1: ("Ready to teach Monday", 76, "Pacing, melody chart, reverb page and the /25 rubric in one PDF", 28),
            2: ("Intro deck included", 76, f"{len(SLIDES)} editable slides (.pptx + PDF) with speaker notes on every slide", 28),
            3: ("Everything inside", 72, "Timing math, melody chart, chords, reverb, sidechain and layer map", 28)}
SQ_BANDS = {1: "66 BPM <em>·</em> pads <em>·</em> reverb <em>·</em> sidechain",
            2: "Melody chart <em>·</em> reverb <em>·</em> layer map",
            3: f"{len(PLAN)} pages <em>·</em> US Letter PDF <em>·</em> no audio included"}


# ================================================================ small page helpers
CSS_CC = ("<style>table.cc td { text-align: center; padding: 2pt 3pt; font-size: 9.4pt; line-height: 1.15; } table.cc th { text-align: center; font-size: 9pt; } "
          "table.cc td.l { text-align: left; } table.cc tr.hi td { background: #eef5fb; }</style>")


def howto_page(n, wm=False):
    parts = [("Teacher pages", "howto", "example2", "How to use, overview, setup, pacing, teacher notes, Logic quick reference, worked example (2 pages)"),
             ("Student pages", "timing", "reflect", "Timing page, the song, melody chart (2 pages), pads and chords, reverb, sidechain, layer map, swell, mix checklist, "
              "project sheet (3 pages), rubric, vocabulary, feedback planner, reflection page"),
             ("Intro deck (separate file)", None, None, f"{len(SLIDES)} slides, .pptx + PDF, speaker notes on every slide")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{('pages ' + str(D.IX(f)) + '–' + str(D.IX(l))) if f else 'deck'}</td>"
                  f"<td>{u}</td></tr>" for a, f, l, u in parts)
    inner = (f'<div class="cols"><div>'
             f'{D.H2("What this is", True)}'
             f'<p style="font-size:12pt;line-height:1.45">A {CLASSES}-class-period ambient project for high school music technology. Every '
             f'student makes a slow rework of one traditional winter song at about 66 BPM: they work out the timing, enter a 12-bar melody from a verified chart, put layered pads on simple chords, '
             f'add a long reverb, set up a sidechain so the pads breathe once a bar, and plan and mix a 16-bar piece with a volume swell. Students plan with simple arithmetic, present the result and reflect on it. It is an original Hudson Beat project.</p>'
             f'{D.H2("Quick start")}<ol>'
             f'<li style="margin-bottom:5pt">Read the pacing guide (page {D.IX("pacing")}) and the teacher notes (pages {D.IX("tn1")}–{D.IX("tn2")}).</li>'
             f'<li style="margin-bottom:5pt">Look at the timing page, the song and chart pages, the pads, reverb and sidechain pages (pages {D.IX("timing")}–{D.IX("sidechain")}) and the setup (page {D.IX("setup")}).</li>'
             f'<li style="margin-bottom:5pt">Print the student pages (pages {D.IX("timing")}–{D.IX("reflect")}), one set per student.</li>'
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
             f'<li><b>Pace:</b> Class 1 tempo, song and melody; Class 2 pads, reverb and sidechain; Class 3 layer map, swell, mix and presentations (page {D.IX("pacing")}, which also shows two and four periods).</li>'
             f'<li><b>Grading:</b> the rubric, /{RUBRIC_TOTAL}, the average of the student’s and your score (page {D.IX("rubric")}).</li></ul>'
             f'<div class="box" style="margin-top:6pt"><span class="k">In one sentence</span><p style="margin:0;font-size:12pt">Students learn that '
             f'a calm, spacious track is planned: a tempo that sets the length of a bar, pads on chords that fit the melody, a reverb set by time, and a sound that moves once a bar.</p></div>'
             f'<p class="small" style="margin-top:6pt">Logic Pro is a product of Apple Inc. This resource is not affiliated with Apple.</p>'
             f'</div></div>')
    return D.page("How to use this resource", "START HERE", "Teacher", inner, n, key="howto")


def overview_page(n, wm=False):
    inner = (f'<div class="cols"><div>'
             f'<div class="box inv" style="margin-bottom:6pt"><span class="k">The project in one line</span><p style="margin:0;font-size:12pt">'
             f'<b>{TITLE}</b> · Pads, reverb and a slow sidechain · Logic Pro<br>One traditional winter song, slowed down to 66 BPM.</p></div>'
             f'{D.H2("What students make")}'
             f'<p style="font-size:12.5pt;line-height:1.48">A 16-bar ambient piece built in Logic Pro around a 12-bar melody. Two layered pad sounds play one simple chord a bar, a sub bass holds the roots, a long reverb rings for 3 to 6 seconds '
             f'and a compressor with a side chain turns the pads down once a bar, so the sound breathes. Five layers come and go on a layer map, and the chord pad swells in and fades out with automation. '
             f'Students hand in a bounced file and the zipped .logicx project, plus their plans and a reflection, then play the piece and take questions.</p>'
             f'{D.H2("What this project reinforces")}<p style="font-size:12.3pt;line-height:1.48">{TN_REINFORCES}</p>'
             f'{D.H2("Standards")}<p style="font-size:12pt">Supports the National Core Arts Standards for Music (Music Technology, high school): generating '
             f'and developing ideas (MU:Cr1.1, MU:Cr2.1), presenting work (MU:Pr6.1) and responding to it (MU:Re7.2).</p>'
             f'</div><div>'
             f'{D.H2("Goals", True)}<ul>' + "".join(f"<li style='font-size:12.3pt;line-height:1.44'>{g}</li>" for g in GOALS) + '</ul>'
             f'{D.H2("About the song and the theme")}<div class="box acc-b" style="padding:5pt 9pt"><p style="margin:0 0 3pt;font-size:11pt;line-height:1.38">{SONG_FACTS}</p>'
             f'<p style="margin:0;font-size:11pt;line-height:1.38">{THEME}</p></div>'
             f'<div class="box" style="margin-top:6pt;padding:5pt 9pt"><span class="k">At a glance</span><p style="margin:0;font-size:10.4pt;line-height:1.36"><b>Grades</b> {GRADES_TEXT}, music technology or music production · '
             f'<b>Length</b> {CLASSES} class periods (two and four also shown) · <b>Software</b> Logic Pro · <b>You supply</b> Macs with Logic Pro, headphones and a place to hand in files · '
             f'<b>Assessment</b> rubric, 5 categories scored 1–5, /{RUBRIC_TOTAL} (page {D.IX("rubric")})</p></div>'
             f'</div></div>')
    return D.page("Project overview", "OVERVIEW", "Ambient rework project", inner, n, key="overview")


def setup_page(n, wm=False):
    inner = (f'<style>.sb p, .sb li {{ font-size: 12.4pt; line-height: 1.46; margin-bottom: 5pt; }}</style><div class="cols"><div class="big sb">'
             f'{D.H2("You need", True)}<ul>'
             f'<li><b>A Mac with Logic Pro</b> for each student, and <b>headphones</b>. Speakers help for the listening day, because a long reverb and a slow pad are easiest to judge in a quiet room.</li>'
             f'<li><b>Synth sounds</b>: the ones that come with Logic Pro are enough (a pad or two, a low bass, a noise or wind sound and a bell or pluck). A keyboard or pad controller helps but is not required.</li>'
             f'<li><b>The melody chart</b> on pages {D.IX("chart1")} and {D.IX("chart2")}: it prints every note, so no score is needed.</li>'
             f'<li><b>A place to hand in</b> the .mp3 or .wav files, the zipped .logicx and the reflection.</li>'
             f'<li><b>Printed student pages</b>, one set each (pages {D.IX("timing")}–{D.IX("reflect")}).</li></ul>'
             f'{D.H2("Before Class 1")}'
             + "".join(D.chk(c, 13, "font-size:12.4pt;margin-bottom:8pt") for c in [
                 f"Read the timing page (page {D.IX('timing')}) so you can answer ‘how long is one bar at 66 BPM?’ and ‘how long is a 16-bar piece?’",
                 f"Open Logic Pro on a student computer, set the time signature to 6/8 and the tempo to 66 (or 99 if the field counts quarter notes) and time one bar against a clock (page {D.IX('logicref')}).",
                 f"Check which tools your version has: Alchemy, Retro Synth or ES2, ChromaVerb or Space Designer, and the Compressor’s Side Chain menu (see page {D.IX('logicref')}).",
                 f"Read the worked example (pages {D.IX('example')}–{D.IX('example2')})."]) +
             f'</div><div class="big sb">'
             f'{D.H2("What to watch", True)}'
             f'<p style="font-size:12.2pt">Watch for a tempo that is twice as fast as planned because the field counts the wrong note, a melody in the wrong octave, a reverb so wet that the tune disappears, a sidechain whose source is not set to the trigger track, and a bounce that cuts off the reverb tail. {TN_NOTE}</p>'
             f'<div class="box acc-b" style="margin-top:2pt"><span class="k">Key and meter</span><p style="margin:0;font-size:11.4pt;line-height:1.42">{KEY_NOTE}</p></div>'
             f'{D.H2("Their own work only")}'
             f'<div class="box"><p style="margin:0;font-size:11.4pt;line-height:1.42">{VOICE_NOTE}</p></div>'
             f'<div class="box" style="margin-top:6pt"><span class="k">Listening</span><p style="margin:0;font-size:11.4pt;line-height:1.42">Slow, soft sounds can still hide loud low notes. Keep headphone volume at a comfortable level, and take a break now and then.</p></div>'
             f'</div></div>')
    return D.page("Setup and what to watch", "SETUP", "Teacher", inner, n, key="setup")


# ================================================================ the student pages
def tempo_rows():
    rows = []
    for bpm in TEMPOS:
        hi = ' class="hi"' if bpm == EX_BPM else ''
        b, e = ("<b>", "</b>") if bpm == EX_BPM else ("", "")
        rows.append(f"<tr{hi}><td>{b}{bpm}{e}</td><td>{dec(ms(spb(bpm)), 2)}</td><td>{b}{dec(ms(eighth_len(bpm)), 2)}{e}</td><td>{dec(bar_len(bpm), 3)}</td>"
                    f"<td>{dec(TUNE_BARS * bar_len(bpm), 3)}</td><td>{dec(PIECE_BARS * bar_len(bpm), 3)}</td></tr>")
    return "".join(rows)


def len_rows():
    return "".join(f"<tr><td><b>{t}</b></td>" + "".join(f"<td>{dec(nb * bar_len(t), 3)}</td>" for nb in LEN_BARS) + "</tr>" for t in LEN_TEMPOS)


def timing_page(n, wm=False):
    inner = (CSS_CC +
             f'<p style="margin:0 0 4pt;font-size:10.2pt;line-height:1.36">Step 1: plan the tempo. A 6/8 bar holds six eighth notes, felt as two groups of three: two dotted-quarter pulses. We count in two, so in this kit '
             f'<b>BPM counts the dotted quarter note</b>, and 66 BPM means 66 dotted quarters a minute. The slow range for ambient work is about 60 to 70. Every number below is computed, so you can check your own arithmetic against it.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:5pt 9pt;flex:1.15"><span class="k">The formulas (6/8, counted in two)</span>'
             f'<p style="margin:0 0 2pt;font-size:9.8pt"><b>Seconds per pulse</b> = 60 ÷ BPM (× 1000 for milliseconds)</p><p style="margin:0 0 2pt;font-size:9.8pt"><b>Seconds per eighth note</b> = 20 ÷ BPM (a pulse holds three)</p>'
             f'<p style="margin:0 0 2pt;font-size:9.8pt"><b>Seconds per bar</b> = 2 × 60 ÷ BPM = 120 ÷ BPM</p>'
             f'<p style="margin:0 0 2pt;font-size:9.8pt"><b>A piece of b bars</b> lasts b × 120 ÷ BPM seconds</p>'
             f'<p style="margin:0;font-size:9.8pt"><b>At 66 BPM:</b> 60 ÷ 66 = 0.90909 s = 909.09 ms per pulse; 20 ÷ 66 = 0.30303 s per eighth; 120 ÷ 66 = 1.818 s per bar.</p></div>'
             f'<div class="box" style="padding:5pt 9pt;flex:1"><span class="k">Which note does my tempo field count?</span><p style="margin:0;font-size:9.2pt;line-height:1.32">A dotted quarter lasts as long as 1.5 quarters, so a tempo counted in quarter notes is 3/2 of the dotted-quarter tempo: '
             f'66 × 3/2 = 99. Your version’s tempo field may count either one: set it, then time one bar against a clock. At 66 BPM one bar should last about 1.82 s. Rounding: milliseconds to 2 decimals and seconds to 3; a 5 rounds up.</p></div></div>'
             f'<span class="k" style="margin-top:5pt">How long is a pulse, an eighth note, a bar and a section?</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>BPM</th><th>Milliseconds per pulse</th><th>Milliseconds per eighth</th><th>Seconds per bar</th><th>12 bars, the tune (s)</th><th>16 bars, the piece (s)</th></tr>{tempo_rows()}</table>'
             f'<p class="small" style="margin:0 0 2pt;font-size:8.6pt">The shaded row is this project. The tune is 12 bars and the model piece is 16 bars: 16 × 120 ÷ BPM = 1920 ÷ BPM seconds, which is 29.091 seconds at 66 BPM. A slower tempo makes the same bars longer.</p>'
             f'<span class="k" style="margin-top:3pt">How long is my piece? (lengths in seconds at three tempos)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>BPM</th>' + "".join(f"<th>{nb} bars</th>" for nb in LEN_BARS) + f'</tr>{len_rows()}</table>'
             f'<p class="small" style="margin:0 0 3pt;font-size:8.6pt">At 60 BPM a bar is exactly 2 s, at 66 BPM it is 1.818 s and at 70 BPM it is 1.714 s.</p>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Going the other way: how many bars fit in a time?</span>'
             f'<p style="margin:0 0 2pt;font-size:9.8pt;line-height:1.32">Bars = seconds × BPM ÷ 120. Check: 21.818 seconds at 66 BPM is 21.818 × 66 ÷ 120 = 12 bars. '
             f'Try it: 16 seconds at 60 BPM = 16 × 60 ÷ 120 = 8 bars, and 24 seconds at 60 BPM = 24 × 60 ÷ 120 = 12 bars.</p>'
             f'<div class="fl" style="margin:3pt 0 0;font-size:10pt"><b>My time:</b><span style="flex:0 0 0.8in"></span><b>s at</b><span style="flex:0 0 0.8in"></span><b>BPM = time × BPM ÷ 120 =</b><span></span><b>bars</b></div></div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:5pt 9pt"><span class="k">My plan</span>'
             f'<div class="fl" style="margin:3pt 0 3pt;font-size:10pt"><b>Tempo:</b><span></span><b>BPM</b><b style="margin-left:8pt">One pulse = 60 ÷ BPM =</b><span></span><b>s</b></div>'
             f'<div class="fl" style="margin:0 0 3pt;font-size:10pt"><b>One eighth = 20 ÷ BPM =</b><span></span><b>s</b><b style="margin-left:8pt">One bar = 120 ÷ BPM =</b><span></span><b>s</b></div>'
             f'<div class="fl" style="margin:0;font-size:10pt"><b>My 12 bars last</b><span style="flex:0 0 0.8in"></span><b>s</b><b style="margin-left:8pt">My 16 bars last</b><span style="flex:0 0 0.8in"></span><b>s</b></div></div>')
    return D.page("Timing page", "STUDENT", "Class 1", inner, n, wm, name=True, key="timing")


def range_rows():
    rows = []
    for key in ("C", "BB"):
        ns = [midi(p) for b in CHARTS[key] for p, _ in b]
        flat = key == "BB"
        rows.append(f"<tr><td><b>{KEY_NAMES[key]}</b></td><td>{pname(min(ns), flat)}</td><td>{pname(max(ns), flat)}</td><td>{note_count()}</td><td>{TUNE_BARS}</td></tr>")
    return "".join(rows)


def tune_page(n, wm=False):
    inner = (CSS_CC +
             f'<p style="margin:0 0 4pt;font-size:10.2pt;line-height:1.36">Step 2: enter the melody. An ambient piece keeps the tune and changes the sound around it. Before you enter a single note, find out what you are keeping.</p>'
             f'<div class="box acc-b" style="padding:5pt 9pt"><span class="k">The song</span><p style="margin:0;font-size:10.2pt;line-height:1.36">{SONG_FACTS}</p></div>'
             f'<div class="box" style="padding:5pt 9pt;margin-top:5pt"><span class="k">Key and meter</span><p style="margin:0;font-size:10.2pt;line-height:1.36">{KEY_NOTE}</p></div>'
             f'<span class="k" style="margin-top:5pt">6/8 or 3/4: the same notes, written two ways</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Version</th><th>Bars in the tune</th><th>One bar holds</th><th>The tempo counts</th><th>Used in this kit</th></tr>'
             f'<tr class="hi"><td><b>6/8</b></td><td>{TUNE_BARS}</td><td>6 eighth notes (2 pulses)</td><td>the dotted quarter</td><td>yes: the chart</td></tr>'
             f'<tr><td><b>3/4</b></td><td>{2 * TUNE_BARS}</td><td>3 quarter notes</td><td>the quarter</td><td>no: the alternative</td></tr></table>'
             f'<p class="small" style="margin:1pt 0 3pt;font-size:8.6pt">In 3/4 every 6/8 bar becomes two bars and every note value is doubled, so the pitches and the order of the notes do not change. '
             f'If you use a 3/4 score, bar 1 of the chart is bars 1 and 2 of the score.</p>'
             f'<span class="k" style="margin-top:3pt">The chart at a glance</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Key</th><th>Lowest note</th><th>Highest note</th><th>Notes</th><th>Bars</th></tr>{range_rows()}</table>'
             f'<span class="k" style="margin-top:5pt">How long is each note value at {EX_BPM} BPM?</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Note value</th>' + "".join(f"<th>{LEN_NAMES[d]}</th>" for d in NOTE_VALUES) + '</tr>'
             f'<tr><td><b>Sixteenths</b></td>' + "".join(f"<td>{d}</td>" for d in NOTE_VALUES) + '</tr>'
             f'<tr class="hi"><td><b>Milliseconds</b></td>' + "".join(f"<td>{dec(ms(d * six_len(EX_BPM)), 2)}</td>" for d in NOTE_VALUES) + '</tr></table>'
             f'<p class="small" style="margin:1pt 0 3pt;font-size:8.6pt">Length = sixteenths × 10 ÷ BPM × 1000 ms. A bar of 12 sixteenths lasts 12 × 151.52 = 1818.18 ms; a dotted quarter is one pulse.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">Get the melody into Logic Pro</span>'
             + "".join(D.chk(c, 11, "font-size:9.6pt;line-height:1.28;margin-bottom:2pt") for c in [
                 f"I chose a key and read its chart (pages {D.IX('chart1')} and {D.IX('chart2')}).",
                 "I played the melody once at a slow tempo to learn it.",
                 "I entered it on a Software Instrument track, one bar at a time.",
                 "I checked the octave: Logic’s middle C is C3 by default."]) + '</div>'
             f'<div class="box" style="padding:5pt 9pt;flex:1"><span class="k">Why not copy a recording?</span><p style="margin:0;font-size:9.8pt;line-height:1.34">A recording of a song has its own copyright, even when the song itself is old. '
             f'That is why this project gives you the melody as a chart and asks you to make every other sound from scratch.</p></div></div>'
             f'<div class="fl" style="margin:6pt 0 0;font-size:10pt"><b>My key:</b><span style="flex:0 0 1in"></span><b>My tempo:</b><span style="flex:0 0 0.8in"></span><b>BPM</b></div>')
    return D.page("The song and the melody", "STUDENT", "Class 1", inner, n, wm, name=True, key="tune")


def roll_html(names):
    return "".join(f'<div style="margin:0 0 3pt">{D.body_svg(PAGE_DRAWINGS[k]())}</div>' for k in names)


def key_table_rows(a, b):
    rows = ""
    for i in range(a, b + 1):
        rows += (f"<tr><td style='width:7%'><b>{i}</b></td><td class='l'>{bar_text(CHART_C[i - 1])}</td><td class='l'>{bar_text(CHART_BB[i - 1])}</td></tr>")
    return (f'<style>table.tt td, table.tt th {{ padding: 4.4pt 6pt; }}</style><table class="t tt" style="font-size:10.4pt;line-height:1.25;margin:4pt 0 6pt">'
            f'<tr><th>Bar</th><th>C major</th><th>B-flat major</th></tr>{rows}</table>')


def chart1_page(n, wm=False):
    inner = (f'<p style="margin:0 0 3pt;font-size:10.2pt;line-height:1.34"><b>Silent Night</b>, melody part 1 of 2: bars 1–6 and 7–12 in C major · traditional winter song, public-domain melody (1818) · '
             f'6/8 · {TUNE_BARS} bars · {note_count()} notes in all</p>'
             + roll_html(["roll-1", "roll-2"]) +
             f'<div class="box acc-b" style="margin-top:3pt;padding:4pt 10pt"><span class="k">About this chart</span><p style="margin:0;font-size:9.6pt;line-height:1.32">'
             f'Step 2: enter the melody. Each bar has 12 columns, one for each sixteenth note, so a bar is 6/8: six eighth notes in two groups of three. Bold lines are bars and gray lines are the two pulses of each bar. '
             f'A dotted quarter is three eighth notes, one whole pulse. Pitch names run down the left; middle C is C4 here, but Logic calls it C3, so subtract one from the octave numbers when you read your Piano Roll. '
             f'Bars 1, 2, 6 and 8 are the same, and so are bars 5 and 7, so you can copy a region and edit it. Page {D.IX("chart2")} lists every bar in C major and in B-flat major.</p></div>')
    return D.page("Melody chart 1 of 2 · C major", "STUDENT", "Class 1", inner, n, wm, name=True, key="chart1")


def chart2_page(n, wm=False):
    inner = (f'<p style="margin:0 0 3pt;font-size:10.2pt;line-height:1.34"><b>Silent Night</b>, melody part 2 of 2: every bar in two keys. Each entry is a pitch and its length; '
             f'the 3 in “G4 dotted eighth” means one dotted eighth is three sixteenths long.</p>'
             + key_table_rows(1, 12) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:6pt 11pt;flex:1"><span class="k">Moving between keys</span><p style="margin:0;font-size:10.6pt;line-height:1.36">'
             f'Step 2: enter the melody. B-flat major is C major moved down 2 semitones: every note in the right column is two semitones lower than the one beside it. To change key in Logic, look for a transpose option on the region (if your version has one) and move it by 2.</p></div>'
             f'<div class="box" style="padding:6pt 11pt;flex:1"><span class="k">Where the notes come from</span><p style="margin:0;font-size:10.6pt;line-height:1.36">'
             f'The notes were typed in both keys and checked note by note, pitch and length, against two public-domain 6/8 scores: a contemporary version in D major and a hymn setting in B-flat major. '
             f'All {note_count()} pitches agree. The two scores differ only in how long the last note of bar 10 and the last note of bar 12 are held; this chart uses the longer, hymn-setting lengths.</p></div></div>'
             f'<div class="box" style="margin-top:4pt;padding:6pt 11pt"><span class="k">The 3/4 alternative</span><p style="margin:0;font-size:10.6pt;line-height:1.36">'
             f'A third public-domain score, a guitar version in 3/4, has the same pitches in the same order, with every bar doubled (its bar 10 holds a repeated note where the 6/8 scores hold one longer note). '
             f'This kit charts the 6/8 version only. Other editions vary some rhythms; this chart follows the plain 6/8 version.</p></div>')
    return D.page("Melody chart 2 of 2 · both keys", "STUDENT", "Class 1", inner, n, wm, name=True, key="chart2")


def chord_rows():
    rows = []
    for i in range(1, TUNE_BARS + 1):
        ch = CHORDS_C[i - 1]
        ps = passing(i, "C")
        rows.append(f"<tr><td><b>{i}</b></td><td>{downbeat(CHART_C, i)[:-1]}</td><td><b>{ch}</b> ({roman(ch)})</td><td>{' '.join(chord_letters(ch, 'C'))}</td>"
                    f"<td>{chord_name(ch, 'BB')} · {' '.join(chord_letters(ch, 'BB'))}</td><td>{'yes' if pc_of(downbeat(CHART_C, i)) in chord_pcs(ch, 'C') else 'no'}</td><td>{' '.join(ps) if ps else 'none'}</td></tr>")
    return "".join(rows)


def pads_page(n, wm=False):
    inner = (CSS_CC + '<style>table.cc td { padding: 3.4pt 3pt; font-size: 10pt; }</style>' +
             f'<p style="margin:0 0 3pt;font-size:10.2pt;line-height:1.36">Step 3: build the pads. A pad is a soft, sustained sound that fills the background. Under each bar of the melody put one simple chord and hold it for the whole bar. '
             f'The chords here are the I, IV and V chords of the key: C, F and G in C major. Each is built by stacking thirds in the scale. The check column proves that the melody note on beat 1 of every bar is one of the chord’s three notes.</p>'
             f'<span class="k" style="margin-top:2pt">One chord a bar under the 12-bar melody (C major, with the B-flat major chord beside it)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Bar</th><th>Melody on beat 1</th><th>Chord in C</th><th>Chord tones</th><th>Chord in B-flat · tones</th><th>Beat 1 is a chord tone?</th><th>Other melody notes in the bar</th></tr>{chord_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 3pt;font-size:9.4pt">The “other melody notes” are passing notes that are not chord tones; they are fine, because they move on. The chords are a starting point: your ear decides. '
             f'There are {CHORDS_C.count("C")} C chords, {CHORDS_C.count("F")} F chords and {CHORDS_C.count("G")} G chords in the {TUNE_BARS} bars.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:4pt 9pt;flex:1"><span class="k">Layering two pads</span>'
             f'<p style="margin:0 0 2pt;font-size:10.6pt;line-height:1.36">Play the same chord on two pad sounds at once: a warm, low pad and an airy, high pad. Look for a pad with a slow attack (Alchemy, Retro Synth or ES2, if your version has them), so each chord swells in instead of starting at once. '
             f'Hold each chord for the whole bar and let it overlap the next.</p>'
             f'<p style="margin:0;font-size:10.6pt;line-height:1.36">Put the melody on a third pad sound or a softer one, so it sits above the chords.</p></div>'
             f'<div class="box" style="padding:4pt 9pt;flex:1"><span class="k">Sub bass and drone</span>'
             f'<p style="margin:0 0 2pt;font-size:10.6pt;line-height:1.36">Play the root of each chord, one note a bar, on a low, plain synth tone. Where the chord does not change (bars 1–2, 10–12), the root stays put: a drone.</p>'
             f'<p style="margin:0;font-size:10.6pt;line-height:1.36">Check: solo the sub bass and the chord pad. Do their notes fit?</p></div></div>'
             f'<span class="k" style="margin-top:5pt">The sub bass roots, bar by bar</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Bar</th>' + "".join(f"<th>{i}</th>" for i in range(1, TUNE_BARS + 1)) + '</tr>'
             f'<tr><td><b>C major</b></td>' + "".join(f"<td>{chord_name(c, 'C')}</td>" for c in CHORDS_C) + '</tr>'
             f'<tr><td><b>B-flat</b></td>' + "".join(f"<td>{chord_name(c, 'BB')}</td>" for c in CHORDS_C) + '</tr></table>'
             f'<div class="fl" style="margin:6pt 0 0;font-size:10pt"><b>My pad sounds:</b><span></span><b>My bass sound:</b><span></span></div>')
    return D.page("Pads, chords and the sub bass", "STUDENT", "Class 2", inner, n, wm, name=True, key="pads")


def decay_rows():
    return "".join(f"<tr><td><b>{d}</b></td><td>{dec(Fraction(d) / EX_BAR_S, 2)}</td><td>{dec(PIECE_BARS * EX_BAR_S + d, 2)}</td></tr>" for d in DECAYS)


def reverb_page(n, wm=False):
    inner = (CSS_CC +
             f'<p style="margin:0 0 3pt;font-size:10.2pt;line-height:1.36">Step 4: add the reverb. Reverb is the sound of a space: reflections that build up and then fade after a sound stops. '
             f'In an ambient piece the reverb is part of the instrument, so you set it by time, not by guess.</p>'
             f'<div class="cols" style="gap:9pt;align-items:flex-start"><div class="box acc-b" style="padding:4pt 9pt;flex:1"><span class="k">Decay time</span><p style="margin:0;font-size:9.4pt;line-height:1.3">How long the reverb takes to fade out, measured as the time it takes to fall 60 dB. A “long” decay for this kit is 3 to 6 seconds (the kit’s own suggestion).</p></div>'
             f'<div class="box" style="padding:4pt 9pt;flex:1"><span class="k">Pre-delay</span><p style="margin:0;font-size:9.4pt;line-height:1.3">A short gap between the dry sound and the start of its reverb, in milliseconds. A little pre-delay keeps a note clear before the wash begins. The example is {EX_PREDELAY_MS} ms.</p></div>'
             f'<div class="box" style="padding:4pt 9pt;flex:1"><span class="k">Wet/dry</span><p style="margin:0;font-size:9.4pt;line-height:1.3">The balance between the dry sound and the reverb. Wet is the reverb; dry is the original. More wet means a bigger space and a blurrier note.</p></div></div>'
             f'<div style="margin:4pt 0 2pt">{D.body_svg(reverb_body(1500, "reverb page"))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1"><span class="k" style="margin-top:2pt">How long is the tail at {EX_BPM} BPM?</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Decay (s)</th><th>Tail in bars (÷ 1.818 s)</th><th>Bounce for 16 bars (s)</th></tr>{decay_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Tail in bars = decay ÷ 120 × 66 = decay ÷ 1.818. The bounce must run past bar 16 by the decay: 29.09 + 4 = 33.09 s.</p></div>'
             f'<div class="box acc-b" style="padding:4pt 9pt;flex:1.2"><span class="k">Starting points to set by ear</span>'
             f'<p style="margin:0 0 2pt;font-size:9.2pt;line-height:1.3">Put the reverb on the pads and the bell, and keep the sub bass mostly dry. Start with a decay of 4 seconds and the wet amount low, turn it up until you hear it, then back it down a little. '
             f'Leave rests so the tail has room, and listen for notes that run into the next bar.</p>'
             f'<p style="margin:0;font-size:9.2pt;line-height:1.3">Control names and scales differ between reverb plug-ins, so the numbers here are starting points, not Logic’s defaults.</p></div></div>'
             f'<div class="box" style="margin-top:5pt;padding:5pt 9pt"><span class="k">Try it</span><p style="margin:0 0 2pt;font-size:10pt;line-height:1.34">A reverb decays for 5 s at 66 BPM. Tail in bars = 5 ÷ 1.818 = 2.75 bars. '
             f'The piece is 16 bars (29.09 s), so the bounce is 29.09 + 5 = 34.09 s. Now work out your own: decay ______ s ÷ 1.818 = ______ bars; bounce = 29.09 + ______ = ______ s.</p></div>'
             f'<div class="fl" style="margin:5pt 0 0;font-size:10pt"><b>My decay:</b><span style="flex:0 0 0.7in"></span><b>s = </b><span style="flex:0 0 0.7in"></span><b>bars. My pre-delay:</b><span style="flex:0 0 0.7in"></span><b>ms.</b></div>')
    return D.page("Reverb: decay, pre-delay and wet/dry", "STUDENT", "Class 2", inner, n, wm, name=True, key="reverb")


def gr_rows():
    return "".join(f"<tr><td><b>{str(L).replace('-', '−')}</b></td><td>{str(L - THRESH_DB).replace('-', '−') if L > THRESH_DB else '0'}</td><td><b>{exact(gain_reduction(L))}</b></td></tr>" for L in TRIG_LEVELS)


REL_OPTS = [("1 eighth note", Fraction(1, 6), ms(eighth_len(EX_BPM))), ("1 pulse (half a bar)", Fraction(1, 2), ms(spb(EX_BPM))), ("2 pulses (1 bar)", Fraction(1), ms(bar_len(EX_BPM)))]


def rel_rows():
    return "".join(f"<tr><td><b>{nm}</b></td><td>{fs(fr)} bar</td><td>{dec(t, 2)}</td></tr>" for nm, fr, t in REL_OPTS)


def sidechain_page(n, wm=False):
    inner = (CSS_CC +
             f'<p style="margin:0 0 3pt;font-size:10.2pt;line-height:1.36">Step 5: set up the breathing. A compressor with a side chain input controls the gain of one signal from the level of another. '
             f'Here a silent trigger plays one note on beat 1 of every bar and the pads and sub bass are turned down for a moment each time, then swell back: a slow breath, one a bar, which is 33 breaths a minute at 66 BPM.</p>'
             f'<div style="margin:0 auto 3pt;width:56%">{D.body_svg(chain_body(1620, "chain page"))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.4">{D.body_svg(curve_body(1500, "curve page"))}</div>'
             f'<div style="flex:1"><span class="k" style="margin-top:2pt">Gain reduction (example settings)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Trigger level (dB)</th><th>dB over threshold</th><th>Gain reduction (dB)</th></tr>{gr_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Gain reduction = (level − threshold) × (1 − 1 ÷ ratio) = (level + 20) × 3/4. With a ratio of 4:1, 4 dB over the threshold is turned down by 3 dB. '
             f'These are the kit’s example settings, not Logic’s defaults.</p></div></div>'
             f'<span class="k" style="margin-top:3pt">The breath in time (two bars at 66 BPM)</span>'
             f'<div style="margin:1pt auto 2pt;width:78%">{D.body_svg(breath_body(1500, "breath page"))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1"><span class="k" style="margin-top:2pt">Release times at 66 BPM</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Release</th><th>Part of a bar</th><th>Milliseconds</th></tr>{rel_rows()}</table></div>'
             f'<div class="box acc-b" style="padding:4pt 9pt;flex:1.2"><span class="k">Starting points to set by ear</span>'
             f'<p style="margin:0 0 2pt;font-size:9.2pt;line-height:1.3"><b>Attack:</b> fast but not instant, so the dip is smooth. <b>Release:</b> start near one pulse, 909.09 ms, so the pad is back halfway through the bar; try a full bar for a breath that never rests. '
             f'<b>Ratio and threshold:</b> start at 4:1 and lower the threshold until the meter dips once a bar. Keep the trigger silent: you should hear the pad dip, not the trigger.</p>'
             f'<p style="margin:0;font-size:9.2pt;line-height:1.3">There is no industry standard for what attack and release numbers mean, so the same number can sound different in two compressors. Listen, then decide.</p></div></div>'
             f'<div class="fl" style="margin:4pt 0 0;font-size:10pt"><b>My ratio:</b><span style="flex:0 0 0.6in"></span><b>Threshold:</b><span style="flex:0 0 0.6in"></span><b>Attack:</b><span style="flex:0 0 0.6in"></span><b>Release (ms):</b><span style="flex:0 0 0.6in"></span></div>')
    return D.page("Sidechain: the slow breath", "STUDENT", "Class 2", inner, n, wm, name=True, key="sidechain")


def sec_rows():
    rows = []
    for nm, a, b in ARR_SECTIONS:
        layers = [r for r, spans in ARR_ROWS if any(x <= b and a <= y for x, y in spans)]
        rows.append(f"<tr><td><b>{nm.title()}</b></td><td>{a}–{b}</td><td>{dec(bar_start(EX_BPM, a), 2)}</td><td>{dec(bar_start(EX_BPM, b + 1), 2)}</td>"
                    f"<td class='l'>{', '.join(x.lower() for x in layers)}</td></tr>")
    return "".join(rows)


def source_rows():
    return "".join(f"<tr><td><b>{nm}</b></td><td class='l'>{use}</td><td class='l'>{how}</td></tr>" for nm, _, _, use, how in SOUNDS)


def layers_page(n, wm=False):
    mine = "".join("<tr><td style='height:17pt'></td><td></td><td></td><td></td></tr>" for _ in range(3))
    inner = (CSS_CC +
             f'<p style="margin:0 0 3pt;font-size:10.2pt;line-height:1.36">Step 6: layer, swell and mix. A layer map shows which sounds play in which bars. This model piece is {PIECE_BARS} bars with {len(ARR_SECTIONS)} sections: a 2-bar intro, the 12-bar tune and a 2-bar outro. '
             f'It has {len(ARR_ROWS)} layers. The layers come in one by one, so the sound grows, and leave in the outro, so the reverb tail has room to ring.</p>'
             f'<div style="margin:0 auto 3pt;width:88%">{D.body_svg(layers_body(1600, "layers page"))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.6"><span class="k" style="margin-top:2pt">The sections at {EX_BPM} BPM</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Section</th><th>Bars</th><th>Starts (s)</th><th>Ends (s)</th><th>Layers that play</th></tr>{sec_rows()}</table></div>'
             f'<div style="flex:1"><span class="k" style="margin-top:2pt">Bars each layer plays</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Layer</th><th>Bars</th></tr>'
             + "".join(f"<tr><td class='l'>{r.title()}</td><td>{len(bars_of(r))}</td></tr>" for r in ARR_LAYERS) + '</table></div></div>'
             f'<p class="small" style="margin:1pt 0 2pt;font-size:8.6pt">The layers play {sum(len(bars_of(r)) for r in ARR_LAYERS)} bars in all: {" + ".join(str(len(bars_of(r))) for r in ARR_LAYERS)}. The number row on the map adds to the same {sum(len(layers_in_bar(b)) for b in range(1, PIECE_BARS + 1))}. '
             f'Length = bars × 120 ÷ BPM: at {EX_BPM} BPM, {PIECE_BARS} bars × 1.818 s = {dec(PIECE_BARS * EX_BAR_S, 2)} s.</p>'
             f'<span class="k" style="margin-top:2pt">What each layer uses and plays</span>'
             f'<table class="t cc" style="margin-top:1pt;font-size:8.8pt"><tr><th>Layer</th><th>What to use</th><th>What it plays</th></tr>{source_rows()}</table>'
             f'<span class="k" style="margin-top:4pt">My layer map (my tempo: ________ BPM)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Section</th><th>Bars</th><th>Starts at (s)</th><th>Layers that play</th></tr>{mine}</table>')
    return D.page("Layer map", "STUDENT", "Class 3", inner, n, wm, name=True, key="layers")


def swell_rows():
    rows = []
    for (b0, d0), (b1, d1) in zip(SWELL, SWELL[1:]):
        t0, t1 = bar_start(EX_BPM, b0), bar_start(EX_BPM, b1)
        slope = Fraction(d1 - d0) / (t1 - t0)
        rows.append(f"<tr><td><b>{b0} to {b1}</b></td><td>{dec(t0, 2)} to {dec(t1, 2)}</td><td>{str(d0).replace('-', '−')} to {str(d1).replace('-', '−')}</td><td>{dec(t1 - t0, 2)}</td>"
                    f"<td>{('+' if slope > 0 else '−') if slope else ''}{dec(abs(slope), 2)}</td></tr>")
    return "".join(rows)


def swell_page(n, wm=False):
    inner = (CSS_CC +
             f'<p style="margin:0 0 3pt;font-size:10.2pt;line-height:1.36">Step 6: layer, swell and mix, continued. A swell is a gradual rise in volume. Automation records the volume as a line of points, so a pad can grow in and fade out without anyone touching a fader. '
             f'The graph shows the chord pad’s volume across the {PIECE_BARS}-bar piece; the points sit at bar lines, so the times come straight from the timing page.</p>'
             f'<div style="margin:0 0 3pt">{D.body_svg(swell_body(1500, "swell page"))}</div>'
             f'<span class="k" style="margin-top:2pt">The four automation points: what changes between them</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Between bars</th><th>Time (s)</th><th>Level (dB)</th><th>Length (s)</th><th>Change (dB a second)</th></tr>{swell_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 3pt;font-size:8.6pt">Change = (second level − first level) ÷ (time between the points). Swell in: 16 dB over 3.64 s = 4.4 dB a second. Fade out: 22 dB over 3.64 s = 6.05 dB a second. The pad holds at −8 dB between bars 3 and 15, so the change is 0.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:4pt 9pt;flex:1"><span class="k">Drawing the swell in Logic</span>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32">Show the track’s automation (look for an Automation menu or button in your version) and choose the volume parameter. Add a point at each bar line in the table and drag it to its dB value, or draw the line freehand. '
             f'Use the chord pad’s own volume, not the master, so the other layers stay put.</p></div>'
             f'<div class="box" style="padding:4pt 9pt;flex:1"><span class="k">Why swell?</span>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32">A pad that starts at full volume sounds like a switch. A pad that swells over two bars sounds like it was always there. The slow fade lets the reverb tail ring out into the quiet.</p></div></div>'
             f'<span class="k" style="margin-top:4pt">My swell</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Automation point at bar</th><th>Time (s)</th><th>Level (dB)</th></tr>'
             + "".join("<tr><td style='height:19pt'></td><td></td><td></td></tr>" for _ in range(4)) + '</table>')
    return D.page("The volume swell", "STUDENT", "Class 3", inner, n, wm, name=True, key="swell")


def mix_page(n, wm=False):
    def box(title, items, acc=False):
        return (f'<div class="box{" acc-b" if acc else ""}" style="padding:5pt 9pt"><span class="k">{title}</span>'
                + "".join(D.chk(c, 11, "font-size:10pt;line-height:1.3;margin-bottom:3pt") for c in items) + '</div>')
    inner = (f'<p style="margin:0 0 5pt;font-size:10.2pt;line-height:1.36">Step 6: layer, swell and mix, continued. A mix makes every layer clear without losing the calm. Work through the boxes with headphones at a low volume, '
             f'then check each one off. Make small moves and listen after each one.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div>'
             + box("Pads and sub bass first", ["I set the chord pad and the sub bass levels before anything else.", "The pads and the sub bass breathe once a bar (sidechain) and come back before the next bar.",
                                              "I can hear the chord change in each bar."], True)
             + '<div style="height:6pt"></div>'
             + box("Levels", ["I can hear every layer, and I make a loud layer quieter before I make a quiet layer louder.",
                              "The master meter stays below 0 dBFS with plenty of room to spare.",
                              "I listened at a normal volume, not only loud."])
             + '</div><div>'
             + box("Space", ["I can find every layer on my layer map by listening.", "The reverb gives the tune space without hiding it.",
                             "The swell and the fade-out are smooth, with no jumps."], True)
             + '<div style="height:6pt"></div>'
             + box("Feel", ["The breath sounds like breathing, not pumping too much or too little.", "No layer clicks or starts late.",
                            "When I mute the sidechain, I can tell the difference."])
             + '</div></div>'
             f'<div class="box" style="margin-top:6pt;padding:5pt 9pt"><span class="k">The listening test</span><p style="margin:0 0 3pt;font-size:10pt;line-height:1.36">Play the whole piece with your eyes closed and '
             f'rate each part from 1 (weak) to 5 (very strong). Can you hear the swell? Does the reverb tail ring out? Does the melody stay clear? Write what you hear:</p>'
             f'<div class="fl" style="margin:2pt 0;font-size:10pt"><b>Swell:</b><span></span><b>Reverb:</b><span></span><b>Melody:</b><span></span></div></div>'
             f'<div class="box acc-b" style="margin-top:6pt;padding:5pt 9pt"><span class="k">Bounce</span>'
             + "".join(D.chk(c, 11, "font-size:10pt;margin-bottom:3pt") for c in [
                 "The bounce starts at bar 1 and runs past bar 16 by my reverb decay (16 bars plus the tail; check the seconds on page " + str(pg("timing")) + " and page " + str(pg("reverb")) + ").",
                 "MP3 or WAV bounced, and the .logicx project zipped.", f"Both files named {FILE_NAME}."]) + '</div>'
             f'<span class="k" style="margin-top:6pt">What I changed after the listening test</span>' + D.lines(7, 24))
    return D.page("Mix checklist", "STUDENT", "Class 3", inner, n, wm, name=True, key="mix")


# ================================================================ worked example (2 pages)
def ex_snd_rows():
    return "".join(f"<tr><td><b>{nm.title()}</b></td><td>{role.title()}</td><td>{'Ducked' if nm in DUCKED else 'Not ducked'}</td><td>{len(bars_of(nm))}</td></tr>" for nm, _, role, _, _ in SOUNDS)


def ex_layer_rows():
    return "".join(f"<tr><td><b>{nm.title()}</b></td><td>{spans_text(spans)}</td><td>{len(bars_of(nm))}</td></tr>" for nm, spans in ARR_ROWS)


def ex_len_rows():
    return "".join(f"<tr><td><b>{t}</b></td><td>{dec(bar_len(t), 3)}</td><td>{dec(TUNE_BARS * bar_len(t), 3)}</td><td>{dec(PIECE_BARS * bar_len(t), 3)}</td></tr>" for t in LEN_TEMPOS)


def ex_chord_rows():
    return "".join(f"<tr><td><b>{i + 1}</b></td><td>{downbeat(CHART_C, i + 1)[:-1]}</td><td>{CHORDS_C[i]}</td></tr>" for i in range(TUNE_BARS))


def example_page(n, wm=False):
    inner = (f'<style>table.ec td {{ text-align: center; }}</style>'
             f'<p style="margin:0 0 4pt;font-size:10pt">An <b>invented plan on paper</b>: an ambient rework at {EX_BPM} BPM built from {NSND} layers. No audio is included. '
             f'Student projects will differ. Page 1 of 2: the plan, the layers and the chords.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box"><span class="k">1 · A weak plan</span><p style="margin:0;font-size:10.2pt">{EX_WEAK}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.2pt">It names no tempo, no key, no chords, no reverb time, no sidechain and no layers.</p></div>'
             f'<div class="box acc-b"><span class="k">2 · A clear plan</span><p style="margin:0;font-size:8.2pt;line-height:1.26">{EX_STRONG}</p></div></div>'
             f'{D.H2("3 · The layers and their jobs")}'
             f'<table class="t ec" style="font-size:8.8pt;line-height:1.14"><tr><th>Layer</th><th>Role</th><th>Sidechain</th><th>Bars it plays</th></tr>{ex_snd_rows()}</table>'
             f'<p style="margin:2pt 0 0;font-size:8.8pt;line-height:1.3">The {NSND} layers play {sum(len(bars_of(l)) for l in LAYERS)} bars in all ({" + ".join(str(len(bars_of(l))) for l in LAYERS)}). '
             f'The sidechain is set on three of them, the two pads and the sub bass, which hold the sound; the texture and the bell are left alone.</p>'
             f'{D.H2("4 · The chords under the 12-bar melody (C major)")}'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:0 0 3.0in"><table class="t ec" style="font-size:8.6pt;line-height:1.08"><tr><th>Bar</th><th>Melody on beat 1</th><th>Chord</th></tr>{ex_chord_rows()}</table></div>'
             f'<div style="flex:1"><p style="margin:0 0 4pt;font-size:9.6pt;line-height:1.34">One chord a bar: {", ".join(CHORDS_C)}. Every beat-1 note is one of its chord’s three notes. The two pads play each chord for the whole bar and the sub bass holds the root: '
             f'C, C, G, C, F, C, F, C, G, C, C and C. The melody has {note_count()} notes in {TUNE_BARS} bars, from C4 up to F5. The student checked the downbeats and kept the chords.</p>'
             f'<div class="box acc-b" style="padding:5pt 9pt;margin-bottom:5pt"><span class="k">Checking three bars</span><p style="margin:0;font-size:9.4pt;line-height:1.34">Bar 3: the melody is D, D, B over a G chord (G, B, D), so every note is a chord tone. '
             f'Bar 5: A, A, C, B, A over an F chord (F, A, C); B is the only passing note. Bar 11: C, G, E, G, F, D over a C chord (C, E, G); F and D are passing notes. Bar 12: one long C over a C chord.</p></div>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">What to listen for</span><p style="margin:0;font-size:9.4pt;line-height:1.34">Play the melody on a plain piano sound over the chord pad. A chord tone sounds at rest; a passing note sounds as if it is on its way somewhere.</p></div></div></div>')
    return D.page("Worked example · the plan, the layers and the chords", "EXAMPLE", "Teacher", inner, n, wm, ak=True, key="example")


def example2_page(n, wm=False):
    qs = " ".join(f"{i + 1}. {q}" for i, q in enumerate(EX_QUESTIONS))
    inner = (f'{D.H2("5 · The reverb", True)}'
             f'<p style="margin:0;font-size:9.6pt;line-height:1.34">The reverb is on the pads and the bell, with a decay of {EX_DECAY} seconds and a pre-delay of {EX_PREDELAY_MS} ms. At {EX_BPM} BPM a bar lasts 1.818 s, so the tail lasts {EX_DECAY} ÷ 1.818 = {dec(Fraction(EX_DECAY) / EX_BAR_S, 2)} bars. '
             f'The piece is {dec(PIECE_BARS * EX_BAR_S, 2)} s long, so the bounce runs {dec(PIECE_BARS * EX_BAR_S, 2)} + {EX_DECAY} = {dec(PIECE_BARS * EX_BAR_S + EX_DECAY, 2)} s.</p>'
             f'{D.H2("6 · The slow sidechain")}'
             f'<p style="margin:0;font-size:9.6pt;line-height:1.34">A silent trigger plays one note on beat 1 of every bar, so the pads and the sub bass breathe once every 1.818 s, which is 33 breaths a minute. Ratio {RATIO}:1, a threshold chosen so the meter dips once a bar, a fairly fast attack and a release of one pulse, {dec(ms(spb(EX_BPM)), 2)} ms. '
             f'With the example settings a trigger at 0 dB turns the pads down by {exact(gain_reduction(0))} dB. The student also tried a release of one bar ({dec(ms(bar_len(EX_BPM)), 2)} ms) and chose the shorter one.</p>'
             f'{D.H2("7 · The timing at three tempos")}'
             f'<table class="t ec" style="font-size:8.8pt;line-height:1.14"><tr><th>BPM</th><th>One bar (s)</th><th>12-bar tune (s)</th><th>16-bar piece (s)</th></tr>{ex_len_rows()}</table>'
             f'{D.H2("8 · The 16-bar layer map")}'
             f'<div style="margin:1pt auto 3pt;width:52%">{D.body_svg(layers_body(1600, "layers page"))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:0 0 3.0in"><table class="t ec" style="font-size:8.8pt;line-height:1.14"><tr><th>Layer</th><th>Bars it plays</th><th>Bars</th></tr>{ex_layer_rows()}</table></div>'
             f'<p style="margin:0;font-size:9pt;line-height:1.32">{PIECE_BARS} bars × {dec(EX_BAR_S, 3)} s = {dec(PIECE_BARS * EX_BAR_S, 2)} s. The intro starts at {dec(bar_start(EX_BPM, 1), 0)} s, the tune at {dec(bar_start(EX_BPM, 3), 2)} s and the outro at {dec(bar_start(EX_BPM, 15), 2)} s. '
             f'The layers play {sum(len(bars_of(r)) for r in ARR_LAYERS)} bars in all.</p></div>'
             f'{D.H2("9 · The swell")}'
             f'<p style="margin:0;font-size:9.6pt;line-height:1.34">The chord pad swells from −24 dB to −8 dB over bars 1 to 3 ({dec(bar_start(EX_BPM, 3), 2)} s, 4.4 dB a second), holds, and fades to −30 dB over bars 15 to 17 (6.05 dB a second).</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div class="box"><span class="k">10 · Three feedback questions (invented)</span><p style="margin:0;font-size:9.6pt;line-height:1.32">{qs}</p></div>'
             f'<div class="box acc-b"><span class="k">11 · Moments to point out in class</span><ul style="margin:0">'
             f'<li style="font-size:9.6pt;margin-bottom:2pt">In the tune, solo the trigger and a pad and listen for the dip: that is the sidechain.</li>'
             f'<li style="font-size:9.6pt;margin-bottom:0">At {EX_BPM} BPM a bar is 1.818 s, so the class can count bars and hear the tail ring out after 29.09 seconds.</li></ul></div></div>')
    return D.page("Worked example · the reverb, the breath and the layers", "EXAMPLE", "Teacher", inner, n, wm, ak=True, key="example2")


PAGES = {"howto": howto_page, "overview": overview_page, "setup": setup_page, "example": example_page, "example2": example2_page,
         "timing": timing_page, "tune": tune_page, "chart1": chart1_page, "chart2": chart2_page, "pads": pads_page, "reverb": reverb_page, "sidechain": sidechain_page,
         "layers": layers_page, "swell": swell_page, "mix": mix_page}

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

def layer_count_errors(flat, stext, notes):
    """Every stated layer count (PDF, deck, notes, UPLOAD.md, source strings) equals the number of rows in the arrangement drawing."""
    errs = []
    n = len(ARR_LAYERS)
    texts = [("PDF", " ".join(flat)), ("deck", " ".join(stext)), ("deck notes", " ".join(notes)), ("source", OVERVIEW + " " + " ".join(s[2] for s in SLIDES))]
    up = os.path.join(HERE, "UPLOAD.md")
    if os.path.exists(up):
        texts.append(("UPLOAD.md", open(up, encoding="utf8").read()))
    for label, t in texts:
        for m in re.finditer(r"\b(\d+|one|two|three|four|five|six|seven)\s+layers\b", t, re.I):
            w = m.group(1).lower()
            if (int(w) if w.isdigit() else NUM_WORDS[w]) != n:
                errs.append(f"{label}: '{m.group(0)}' but the arrangement drawing has {n} layers ({', '.join(ARR_LAYERS)})")
    if not any(re.search(rf"\b{n}\s+layers\b", t, re.I) for _, t in texts[:2]):
        errs.append(f"the layer count ({n}) is not stated in the PDF or the deck")
    return errs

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



BADGE = {"timing": "Class 1", "tune": "Class 1", "chart1": "Class 1", "chart2": "Class 1", "pads": "Class 2", "reverb": "Class 2", "sidechain": "Class 2",
         "layers": "Class 3", "swell": "Class 3", "mix": "Class 3", "present": f"Classes {CLASSES - 1}–{CLASSES}"}

FORBIDDEN_WORDS = ("cham" + "pagne", "toast", "cheers", "wine", "beer", "cocktail", "alcohol", "bub" + "bly", "church", "prayer", "pray ", "blessing", "holy", "sacred",
                   "religio", "god ", "santa", "christmas", "hanukkah", "chanukah", "kwanzaa", "sleigh", "reindeer", "ornament", "elf ", "elves", "sale", "shopping", "buy ", "lyrics are",
                   "priest", "virgin", "infant", "heavenly", "jesus", "savior", "saviour", "mother and child", "all is calm", "all is bright", "sleep in")
EXPECT_STEP = {"timing": {1}, "tune": {2}, "chart1": {2}, "chart2": {2}, "pads": {3}, "reverb": {4}, "sidechain": {5}, "layers": {6}, "swell": {6}, "mix": {6}}
# the table rows the timing page prints (BPM: ms per pulse, ms per eighth, s per bar, 12 bars, 16 bars), worked out by hand
WANT_TEMPO = {54: ("1111.11", "370.37", "2.222", "26.667", "35.556"), 60: ("1000.00", "333.33", "2.000", "24.000", "32.000"), 63: ("952.38", "317.46", "1.905", "22.857", "30.476"),
              66: ("909.09", "303.03", "1.818", "21.818", "29.091"), 69: ("869.57", "289.86", "1.739", "20.870", "27.826"), 72: ("833.33", "277.78", "1.667", "20.000", "26.667")}
WANT_LEN = {60: ["8.000", "16.000", "24.000", "32.000"], 66: ["7.273", "14.545", "21.818", "29.091"], 70: ["6.857", "13.714", "20.571", "27.429"]}
PER_BAR = [2] * 2 + [4] * 4 + [5] * 8 + [3] * 2
SLIDE_PAGE_REFS = ((5, "timing"), (6, "chart1"), (6, "chart2"), (7, "tune"), (8, "pads"), (9, "reverb"), (10, "logicref"), (11, "sidechain"), (12, "sidechain"), (13, "logicref"),
                   (14, "layers"), (15, "swell"), (16, "mix"))       # (index into SLIDES, page the speaker notes must name)


def svg_count(svg, cls):
    return len(re.findall(rf'class="{cls}"', svg))


def verify_content():
    errs = []
    counts = dict(goals=(GOALS, 4), vocab=(VOCAB, 8), reqs=(REQS, 7), steps=(STEPS, 7), tips=(TIPS, 4), check=(CHECK, 6),
                  rubric=(RUBRIC, 5), struggles=(STRUGGLES, 4), resources=(RESOURCES, 5), slides=(SLIDES, 20), plan=(PLAN, 28),
                  logic=(LOGIC_REF, 8), sounds=(SOUNDS, 5), arrange=(ARR_ROWS, 5), sections=(ARR_SECTIONS, 3), tunebars=(CHART_C, 12), bbbars=(CHART_BB, 12))
    for nm, (lst, nexp) in counts.items():
        if len(lst) != nexp:
            errs.append(f"{nm}: {len(lst)} items, expected {nexp}")
    if RUBRIC_TOTAL != 25 or LEVELS != [1, 2, 3, 4, 5] or len(RUBRIC_SHORT) != 5:
        errs.append("rubric is /25, levels 1-5")
    if FILE_NAME not in CHECK[2]:
        errs.append("file name format must be on the checklist")
    if [w for w, _ in VOCAB] != ["Ambient", "Pad", "Reverb", "Decay", "Pre-delay", "Sidechain", "Swell", "Drone"]:
        errs.append("vocabulary: ambient, pad, reverb, decay, pre-delay, sidechain, swell, drone")
    if set(TAGS) & {"Holiday", "Student Practice", "Theme", "Seasonal"} or "Performing Arts" in SUBJECTS:
        errs.append("tags and subjects must not be headings")
    if len(LISTING_TITLE) > 80 or "Logic Pro" not in LISTING_TITLE[:30]:
        errs.append("listing title: at most 80 characters, 'Logic Pro' in the first 30")
    for w in ("new year", "winter", "holiday", "christmas", "hanukkah", "chanukah", "sleigh", "carol", "snow", "eve ", "bells", "gift", "wrap", "silent night", "silent", "night"):
        if w in LISTING_TITLE.lower():
            errs.append(f"the listing title must not hold the seasonal word or song name {w}")
    if len(STEP_NAMES) != len(STEPS) or any(not s.startswith(f"<b>{nm}</b>") for s, nm in zip(STEPS, STEP_NAMES)):
        errs.append("STEPS must start with the bold names in STEP_NAMES (the pages cite them)")
    # ---- the tempo arithmetic for 6/8 counted in two, by hand first
    if [spb(b) for b in (60, 66, 120)] != [Fraction(1), Fraction(10, 11), Fraction(1, 2)] or float(ms(spb(66))) != 60000 / 66:
        errs.append("seconds per dotted-quarter pulse = 60 / BPM: 1 at 60, 10/11 at 66")
    if bar_len(60) != 2 or bar_len(66) != Fraction(20, 11) or bar_len(70) != Fraction(12, 7) or abs(float(bar_len(66)) - 1.8181818181818183) > 1e-12:
        errs.append("a 6/8 bar counted in two = 2 x 60 / BPM = 120 / BPM: 2 s at 60, 20/11 s at 66, 12/7 s at 70")
    if eighth_len(66) != Fraction(10, 33) or six_len(66) != Fraction(5, 33) or eighth_len(60) != Fraction(1, 3) or 3 * eighth_len(66) != spb(66) or 6 * eighth_len(66) != bar_len(66) or 12 * six_len(66) != bar_len(66):
        errs.append("a pulse is 3 eighths or 9... : one eighth = 20 / BPM, one sixteenth = 10 / BPM; a bar = 6 eighths = 12 sixteenths = 2 pulses")
    if quarter_bpm(66) != 99 or quarter_bpm(60) != 90 or quarter_bpm(66) * Fraction(2, 3) != 66:
        errs.append("a tempo field that counts quarter notes: dotted-quarter BPM x 3/2 (66 -> 99)")
    if (PULSES_BAR, EIGHTHS_BAR, SIXTEENTHS_BAR) != (2, 6, 12):
        errs.append("6/8: 2 pulses, 6 eighths, 12 sixteenths a bar")
    from decimal import Decimal, ROUND_HALF_UP
    f_ = lambda x, nd: str(Decimal(x).quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP))
    for b in TEMPOS:
        got = (dec(ms(spb(b)), 2), dec(ms(eighth_len(b)), 2), dec(bar_len(b), 3), dec(TUNE_BARS * bar_len(b), 3), dec(PIECE_BARS * bar_len(b), 3))
        if got != WANT_TEMPO[b]:
            errs.append(f"timing row at {b} BPM is {got}, expected {WANT_TEMPO[b]}")
        if bar_len(b) != PULSES_BAR * spb(b) or abs(float(bar_len(b)) - 120.0 / b) > 1e-12 or PIECE_BARS * bar_len(b) != Fraction(1920, b) or TUNE_BARS * bar_len(b) != Fraction(1440, b):
            errs.append(f"bar = 120 / BPM, 12 bars = 1440 / BPM and 16 bars = 1920 / BPM at {b} BPM")
        if (f_(Decimal(60000) / Decimal(b), 2), f_(Decimal(20000) / Decimal(b), 2), f_(Decimal(120) / Decimal(b), 3), f_(Decimal(1440) / Decimal(b), 3), f_(Decimal(1920) / Decimal(b), 3)) != WANT_TEMPO[b]:
            errs.append(f"independent decimal method disagrees at {b} BPM")
    for t in LEN_TEMPOS:
        if [dec(nb * bar_len(t), 3) for nb in LEN_BARS] != WANT_LEN[t] or any(abs(float(nb * bar_len(t)) - nb * 120.0 / t) > 1e-9 for nb in LEN_BARS):
            errs.append(f"lengths of 4, 8, 12 and 16 bars at {t} BPM")
        for nb in LEN_BARS:
            if Fraction(nb * bar_len(t)) * t / 120 != nb:
                errs.append(f"seconds x BPM / 120 gives the bars back at {t} BPM")
    if rnd(Fraction(5, 2), 0) != 3 or dec(Fraction(60, 66), 5) != "0.90909" or dec(ms(spb(66)), 2) != "909.09" or dec(PIECE_BARS * bar_len(66), 2) != "29.09":
        errs.append("66 BPM: 60/66 = 0.90909 s = 909.09 ms; 16 bars = 29.09 s")
    if Fraction(EX_DECAY) / bar_len(66) != Fraction(22, 10) or [dec(Fraction(d) / bar_len(66), 2) for d in DECAYS] != ["1.65", "2.20", "2.75", "3.30"] or dec(PIECE_BARS * bar_len(66) + EX_DECAY, 2) != "33.09":
        errs.append("a 4 s tail is 2.2 bars at 66 BPM; tails of 3, 4, 5 and 6 s are 1.65, 2.2, 2.75 and 3.3 bars; the bounce is 29.09 + 4 = 33.09 s")
    if Fraction(66, 2) != 33 or ms(bar_len(66)) != Fraction(20000, 11):
        errs.append("one breath a bar = 33 breaths a minute at 66 BPM; the breath period is 1818.18 ms")
    if not 60 <= EX_BPM <= 70 or min(TEMPOS) < 50 or max(TEMPOS) > 75:
        errs.append("the project tempo is about 60-70 BPM")
    # ---- the sidechain numbers
    if [gain_reduction(L) for L in TRIG_LEVELS] != [0, 3, 6, 9, 12, 15] or gain_reduction(-16) != 3 or gain_reduction(-30) != 0 or RATIO != 4 or THRESH_DB != -20:
        errs.append("gain reduction at -20, -16, -12, -8, -4, 0 dB with a -20 dB threshold and 4:1 = 0, 3, 6, 9, 12, 15 dB (4 dB over at 4:1 is 3 dB down)")
    if [dec(t, 2) for _, _, t in REL_OPTS] != ["303.03", "909.09", "1818.18"] or [fr for _, fr, _ in REL_OPTS] != [Fraction(1, 6), Fraction(1, 2), Fraction(1)] or \
       any(t != fr * ms(bar_len(EX_BPM)) for _, fr, t in REL_OPTS):
        errs.append("release times at 66 BPM: 1 eighth = 303.03 ms = 1/6 bar, 1 pulse = 909.09 ms = 1/2 bar, 1 bar = 1818.18 ms")
    # ---- the swell: automation points and slopes
    if SWELL != [(1, -24), (3, -8), (15, -8), (17, -30)] or [dec(bar_start(EX_BPM, b), 2) for b, _ in SWELL] != ["0.00", "3.64", "25.45", "29.09"]:
        errs.append("swell points: bars 1, 3, 15, 17 at 0, 3.64, 25.45 and 29.09 s")
    sl = [Fraction(d1 - d0) / (bar_start(EX_BPM, b1) - bar_start(EX_BPM, b0)) for (b0, d0), (b1, d1) in zip(SWELL, SWELL[1:])]
    if [dec(x, 2) for x in sl] != ["4.40", "0.00", "-6.05".replace("-", "−")] or sl[0] != Fraction(16) / (2 * bar_len(66)) or sl[2] != Fraction(-22) / (2 * bar_len(66)):
        errs.append("swell slopes: +4.4 dB a second in, 0 on the hold and -6.05 dB a second out")
    if SWELL[-1][0] != PIECE_BARS + 1 or SWELL[1][0] != ARR_SECTIONS[1][1] or SWELL[2][0] != ARR_SECTIONS[2][1]:
        errs.append("the swell points sit on the section starts (bars 3 and 15) and at the end of bar 16")
    # ---- the melody chart: stored in two keys, checked against two scores
    for k, ch in CHARTS.items():
        if len(ch) != TUNE_BARS or any(sum(d for _, d in bar) != SIXTEENTHS_BAR for bar in ch):
            errs.append(f"chart in {k}: 12 bars of 12 sixteenths (6/8)")
        if any(d not in LEN_NAMES for bar in ch for _, d in bar):
            errs.append(f"chart in {k}: a length without a name")
    cn, bn = chart_notes(CHART_C), chart_notes(CHART_BB)
    if len(cn) != 46 or note_count() != 46 or sum(len(b) for b in CHART_BB) != 46 or cn[-1][1] + cn[-1][2] != TUNE_BARS * SIXTEENTHS_BAR:
        errs.append("the chart holds 46 notes in 12 bars (144 sixteenths)")
    if [midi(a[0]) - midi(b[0]) for a, b in zip(cn, bn)] != [2] * 46 or [(a[1], a[2]) for a in cn] != [(b[1], b[2]) for b in bn]:
        errs.append("B-flat major must be C major moved down 2 semitones, with the same starts and lengths")
    sa = parse_ly(SRC_A_LY, rel=SRC_A_REL, shift=SRC_A_SHIFT)
    sb = parse_ly(SRC_B_LY)
    sc = parse_ly(SRC_C_LY, rel=SRC_A_REL)
    if len(sa) != 46 or len(sb) != 46:
        errs.append(f"the two sources must hold 46 notes each, not {len(sa)} and {len(sb)}")
    else:
        if [x[0] - SRC_A_SHIFT for x in sa] != [midi(p) for p, _, _ in cn]:
            errs.append("source A (D major, 6/8) does not match the C major chart note for note (moved down 2 semitones)")
        if [x[0] for x in sb] != [midi(p) for p, _, _ in bn]:
            errs.append("source B (B-flat major, 6/8) does not match the B-flat major chart note for note")
        if [x[0] - 4 for x in sa] != [x[0] for x in sb]:
            errs.append("the two sources must differ by exactly 4 semitones (D major vs B-flat major), note for note")
        if [x[1] for x in sa] != [x[1] for x in sb] or [x[1] for x in sb] != [s for _, s, _ in bn]:
            errs.append("the note starts (in sixteenths) of the two sources and the chart must agree")
        diff = [i for i in range(46) if sa[i][2] != sb[i][2]]
        if diff != [38, 45] or any(sb[i][2] != bn[i][2] for i in range(46)):
            errs.append(f"the sources must differ only in the lengths of notes 39 (bar 10) and 46 (bar 12), and the chart follows source B: differences at {diff}")
        if (sa[38][2], sb[38][2], sa[45][2], sb[45][2]) != (4, 6, 10, 12):
            errs.append("bar 10 second note: 4 in source A and 6 in source B; bar 12: 10 and 12 sixteenths")
    collapsed = [x[0] for i, x in enumerate(sc) if not (i == 38 and x[0] == sc[37][0])]
    if len(sc) != 46 or collapsed != [midi(p) + 7 for p, _, _ in cn][:45]:
        errs.append("source C (3/4, G major) must have the chart's pitches +7 semitones, with one repeated note in place of the long note of bar 10 and no final note")
    low, high = min(midi(p) for p, _, _ in cn), max(midi(p) for p, _, _ in cn)
    if (pname(low), pname(high)) != ("C4", "F5") or (pname(min(midi(p) for p, _, _ in bn), True), pname(max(midi(p) for p, _, _ in bn), True)) != ("Bb3", "Eb5"):
        errs.append("chart range: C4 to F5 in C major, Bb3 to Eb5 in B-flat major")
    if [downbeat(CHART_C, i) for i in range(1, 13)] != ["G4", "G4", "D5", "C5", "A4", "G4", "A4", "G4", "D5", "C5", "C5", "C4"]:
        errs.append("melody notes on beat 1 of bars 1-12")
    if sum(len(bar) for bar in CHART_C[:2]) != 8 or CHART_C[0] != CHART_C[1] or CHART_C[1] != CHART_C[5] or CHART_C[5] != CHART_C[7] or CHART_C[4] != CHART_C[6]:
        errs.append("bars 1, 2, 6 and 8 are alike; bars 5 and 7 are alike (the chart page says so)")
    if [(p, d) for p, d in CHART_C[11]] != [("C4", 12)] or [(p, d) for p, d in CHART_BB[11]] != [("Bb3", 12)]:
        errs.append("bar 12 is one long final note")
    # ---- the chords: stacking thirds, and every downbeat is a chord tone, in both keys
    if len(CHORDS_C) != TUNE_BARS or CHORDS_C != ["C", "C", "G", "C", "F", "C", "F", "C", "G", "C", "C", "C"] or (CHORDS_C.count("C"), CHORDS_C.count("F"), CHORDS_C.count("G")) != (8, 2, 2):
        errs.append("chords: C C G C F C F C G C C C (8 C, 2 F, 2 G)")
    for key in ("C", "BB"):
        for i in range(1, TUNE_BARS + 1):
            ch = CHORDS_C[i - 1]
            ps = chord_pcs(ch, key)
            if pc_of(downbeat(CHARTS[key], i)) not in ps:
                errs.append(f"bar {i} in {key}: the downbeat {downbeat(CHARTS[key], i)} is not a tone of chord {ch}")
            if ps != [(ps[0] + x) % 12 for x in (0, 4, 7)] or (ps[1] - ps[0]) % 12 != 4 or (ps[2] - ps[1]) % 12 != 3:
                errs.append(f"{ch} in {key} is not a major triad (a major third and a minor third)")
    if [chord_letters(c, "C") for c in ("C", "F", "G")] != [["C", "E", "G"], ["F", "A", "C"], ["G", "B", "D"]] or [chord_letters(c, "BB") for c in ("C", "F", "G")] != [["Bb", "D", "F"], ["Eb", "G", "Bb"], ["F", "A", "C"]]:
        errs.append("chord tones: C E G, F A C, G B D in C major; Bb D F, Eb G Bb, F A C in B-flat major")
    if [passing(i, "C") for i in (1, 5, 9, 11)] != [["A"], ["B"], ["F"], ["F", "D"]] or [passing(i, "BB") for i in (1, 9, 11)] != [["G"], ["Eb"], ["Eb", "C"]]:
        errs.append("passing notes (melody notes outside the chord) in bars 1, 5, 9 and 11")
    # ---- the layers and the layer map
    if LAYERS != ["MELODY PAD", "CHORD PAD", "SUB BASS", "TEXTURE", "BELL"] or set(ARR_LAYERS) != set(LAYERS) or DUCKED != ["MELODY PAD", "CHORD PAD", "SUB BASS"]:
        errs.append("the five layers: melody pad, chord pad, sub bass, texture, bell; the breath is set on the pads and the sub bass")
    for nm, spans in ARR_ROWS:
        last = 0
        for a, b in spans:
            if not (1 <= a <= b <= PIECE_BARS) or a <= last:
                errs.append(f"layer {nm}: bars {a}-{b} outside 1-{PIECE_BARS} or out of order")
            last = b
    if ARR_SECTIONS != [("INTRO", 1, 2), ("THE TUNE", 3, 14), ("OUTRO", 15, 16)] or ARR_SECTIONS[1][2] - ARR_SECTIONS[1][1] + 1 != TUNE_BARS or ARR_SECTIONS[-1][2] != PIECE_BARS:
        errs.append("sections: intro bars 1-2, the 12-bar tune in bars 3-14, outro bars 15-16 (16 in all)")
    per_bar = [len(layers_in_bar(b)) for b in range(1, PIECE_BARS + 1)]
    if per_bar != PER_BAR or sum(per_bar) != 66 or [len(bars_of(r)) for r in ARR_LAYERS] != [12, 16, 14, 16, 8] or sum(len(bars_of(r)) for r in ARR_LAYERS) != 66:
        errs.append("layers sounding per bar 2 x2, 4 x4, 5 x8, 3 x2 = 66 layer-bars = 12 + 16 + 14 + 16 + 8")
    if [exact(0) if False else dec(bar_start(EX_BPM, a), 2) for _, a, _ in ARR_SECTIONS] != ["0.00", "3.64", "25.45"] or dec(bar_start(EX_BPM, PIECE_BARS + 1), 2) != "29.09":
        errs.append("section starts at 66 BPM: 0, 3.64, 25.45 s; the end at 29.09 s")
    am = layers_body(1600, "a check")[0]
    if svg_count(am, "block") != sum(len(s) for _, s in ARR_ROWS) or svg_count(am, "cnt") != PIECE_BARS or svg_count(am, "sec") != 3 or svg_count(am, "lane") != 5:
        errs.append(f"the layer map drawing must hold {sum(len(s) for _, s in ARR_ROWS)} blocks, {PIECE_BARS} layer counts, 3 section bars and 5 lanes")
    drawn = [int(x) for x in re.findall(r'class="cnt"[^>]*>(\d+)<', am)]
    if drawn != per_bar:
        errs.append(f"the drawn layer counts {drawn} do not match the data {per_bar}")
    if len(re.findall(r">(?:MELODY PAD|CHORD PAD|SUB BASS|TEXTURE|BELL)<", am)) != 5:
        errs.append("the layer map drawing must name 5 layers")
    secs_drawn = re.findall(r">(?:INTRO|THE TUNE|OUTRO) (\d+)–(\d+)<", am)
    if [(int(a), int(b)) for a, b in secs_drawn] != [(a, b) for _, a, b in ARR_SECTIONS]:
        errs.append("the drawn section bars do not match the data")
    secs_s = re.findall(r'class="secs"[^>]*>([\d.]+)<', am)
    if secs_s != ["0", "3.64", "25.45", "29.09"]:
        errs.append(f"the drawn section seconds {secs_s} do not match 0, 3.64, 25.45 and 29.09")
    # ---- the drawings
    sw = swell_body(1500, "sw check")[0]
    if svg_count(sw, "pt") != 4 or svg_count(sw, "line") != 1 or [int(x.replace("−", "-")) for x in re.findall(r'class="ptl"[^>]*>(−?\d+) dB<', sw)] != [d for _, d in SWELL]:
        errs.append("the swell drawing must plot 4 points labeled -24, -8, -8 and -30 dB and one line")
    m = re.search(r'class="line" points="([^"]+)"', sw)
    spts = [tuple(map(float, p.split(","))) for p in m.group(1).split()] if m else []
    gx_, gy0_, gy1_ = 210, 100, 400
    pw_ = 1500 - gx_ - 70
    exp = [(gx_ + (b - 1) / PIECE_BARS * pw_, gy0_ + (-d) / 40 * (gy1_ - gy0_)) for b, d in SWELL]
    if len(spts) != 4 or any(abs(a - e[0]) > 0.06 or abs(b - e[1]) > 0.06 for (a, b), e in zip(spts, exp)):
        errs.append("the swell line must run through the four automation points")
    if re.findall(r">bar (\d+)<", sw) != ["1", "3", "15", "17"] or re.findall(r'class="secs"[^>]*>([\d.]+) s<', sw) != ["0", "3.64", "25.45", "29.09"]:
        errs.append("the swell drawing must label bars 1, 3, 15, 17 and 0, 3.64, 25.45, 29.09 s")
    rv = reverb_body(1500, "rv check")[0]
    gx2, gy02, gy12 = 210, 70, 400
    pw2 = 1500 - gx2 - 70
    dec_lines = re.findall(r'class="decay" x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"', rv)
    if len(dec_lines) != 4 or [round((float(l[2]) - gx2) / pw2 * 6, 2) for l in dec_lines] != [3.0, 4.0, 5.0, 6.0] or any(abs(float(l[3]) - gy12) > 0.06 or abs(float(l[1]) - gy02) > 0.06 for l in dec_lines):
        errs.append("the reverb drawing must hold 4 decay lines from 0 dB to -60 dB ending at 3, 4, 5 and 6 s")
    if svg_count(rv, "predelay") != 1 or svg_count(rv, "barmark") != 3 or re.findall(r">(\d) bars?<", rv) != ["1", "2", "3"]:
        errs.append("the reverb drawing must hold a pre-delay band and bar marks at 1, 2 and 3 bars")
    wpd = float(re.search(r'class="predelay" x="[\d.]+" y="[\d.]+" width="([\d.]+)"', rv).group(1))
    if abs(wpd - EX_PREDELAY_MS / 1000 / 6 * pw2) > 0.06:
        errs.append("the pre-delay band must be 80 ms wide on the 6 s axis")
    bars_x = [float(x) for x in re.findall(r'<line x1="([\d.]+)" y1="446" x2="[\d.]+" y2="454"', rv)]
    if [round((x - gx2) / pw2 * 6 / float(EX_BAR_S), 2) for x in bars_x] != [1.0, 2.0, 3.0]:
        errs.append("the bar marks of the reverb drawing must sit at 1, 2 and 3 bars of 1.818 s")
    bd = breath_body(1500, "bd check")[0]
    if svg_count(bd, "trig") != 2 or svg_count(bd, "dip") != 2 or re.findall(r">bar (\d)<", bd) != ["1", "2"] or re.findall(r">(0|1818\.18) ms<", bd) != ["0", "1818.18"] or \
       "release 909.09 ms" not in bd or "One bar = 1818.18 ms = 2 pulses" not in bd:
        errs.append("the breathing drawing must hold 2 triggers (bars 1 and 2 at 0 and 1818.18 ms), 2 dips, a release of 909.09 ms and a bar of 1818.18 ms")
    cb = chain_body(1620, "c check")[0]
    if svg_count(cb, "stage") != 5 or svg_count(cb, "arrow") != 4 or re.findall(r">(TRIGGER TRACK|SIDE CHAIN|COMPRESSOR|LEVEL DIPS|MIX)<", cb) != ["TRIGGER TRACK", "SIDE CHAIN", "COMPRESSOR", "LEVEL DIPS", "MIX"]:
        errs.append("the signal chain drawing must hold 5 stages (trigger track, side chain, compressor, level dips, mix) and 4 arrows")
    cu = curve_body(1500, "cu check")[0]
    if [int(x) for x in re.findall(r'class="ptl"[^>]*>(\d+)<', cu)] != [0, 3, 6, 9, 12, 15] or svg_count(cu, "pt") != 6 or svg_count(cu, "line") != 1:
        errs.append("the gain-reduction curve must plot 6 points labeled 0, 3, 6, 9, 12 and 15 dB and one line")
    m = re.search(r'class="line" points="([^"]+)"', cu)
    pts = [tuple(map(float, p.split(","))) for p in m.group(1).split()] if m else []
    gy0, gy1 = 70, 400
    ysf = lambda gr: gy1 - float(gr) / 16 * (gy1 - gy0)
    if len(pts) != 3 or abs(pts[0][1] - ysf(0)) > 0.06 or abs(pts[1][1] - ysf(0)) > 0.06 or abs(pts[2][1] - ysf(gain_reduction(0))) > 0.06:
        errs.append("the gain-reduction line must run flat to the threshold and end at 15 dB for a 0 dB trigger")
    # no data label's box (text plus its halo) may come within 6 px of the plot frame, the dashed threshold line or the curve
    fx0, fy0, fx1, fy1 = 210, 70, 210 + (1500 - 210 - 70), 400
    thr_x = fx0 + (THRESH_DB + 40) / 40 * (fx1 - fx0)
    segs = [(fx0 + (a + 40) / 40 * (fx1 - fx0), ysf(gain_reduction(a)), fx0 + (b + 40) / 40 * (fx1 - fx0), ysf(gain_reduction(b))) for a, b in ((-40, THRESH_DB), (THRESH_DB, 0))]

    def seg_gap(bx0, by0, bx1, by1, sg):
        n = 400
        return min(max(bx0 - px_, 0, px_ - bx1) ** 2 + max(by0 - py_, 0, py_ - by1) ** 2
                   for px_, py_ in ((sg[0] + (sg[2] - sg[0]) * i / n, sg[1] + (sg[3] - sg[1]) * i / n) for i in range(n + 1))) ** 0.5
    for tm in re.finditer(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*text-anchor="(\w+)"[^>]*class="ptl"[^>]*>(\d+)<', cu):
        lx, ly, la, txt = float(tm.group(1)), float(tm.group(2)), tm.group(3), tm.group(4)
        w = 0.52 * 30 * len(txt)
        bx0 = lx - (w if la == "end" else w / 2 if la == "middle" else 0) - 4
        bx1 = bx0 + w + 8
        by0, by1 = ly - 24 - 4, ly + 2 + 4
        if by0 - fy0 < 6 or fx1 - bx1 < 6 or fy1 - by1 < 6 or bx0 - fx0 < 6:
            errs.append(f"gain-curve label {txt} comes within 6 px of (or crosses) the plot frame")
        if max(bx0 - thr_x, thr_x - bx1) < 6:
            errs.append(f"gain-curve label {txt} comes within 6 px of the dashed threshold line")
        if any(seg_gap(bx0, by0, bx1, by1, sg) < 6 for sg in segs):
            errs.append(f"gain-curve label {txt} touches the curve")
    # swell labels: no label box within 6 px of the frame or of the automation line
    sgs = [(a[0], a[1], b[0], b[1]) for a, b in zip(exp, exp[1:])]
    for tm in re.finditer(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*text-anchor="(\w+)"[^>]*class="ptl"[^>]*>(−?\d+) dB<', sw):
        lx, ly, la, txt = float(tm.group(1)), float(tm.group(2)), tm.group(3), tm.group(4) + " dB"
        w = D.text_w(txt, 28)
        bx0 = lx - (w if la == "end" else w / 2 if la == "middle" else 0) - 4
        bx1 = bx0 + w + 8
        by0, by1 = ly - 24 - 4, ly + 4 + 4
        if by0 - gy0_ < 6 or (gx_ + pw_) - bx1 < 6 or gy1_ - by1 < 6 or bx0 - gx_ < 6:
            errs.append(f"swell label {txt} comes within 6 px of (or crosses) the plot frame")
        if any(seg_gap(bx0, by0, bx1, by1, sg) < 6 + 3.5 for sg in sgs):
            errs.append(f"swell label {txt} touches the automation line")
        for gdb in range(0, -41, -10):
            gyy = gy0_ + (-gdb) / 40 * (gy1_ - gy0_)
            if by0 - 3 < gyy < by1 + 3:
                errs.append(f"swell label {txt} sits on the {gdb} dB gridline")
    # reverb: the pre-delay label and the legend keep clear of the lines and the frame
    rl_lines = [(float(l[0]), float(l[1]), float(l[2]), float(l[3])) for l in dec_lines]
    for tm in re.finditer(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*>pre-delay 80 ms<', rv):
        lx, ly = float(tm.group(1)), float(tm.group(2))
        bx0, bx1 = lx - 4, lx + D.text_w("pre-delay 80 ms", 28) + 4
        by0, by1 = ly - 30, ly + 8
        if by1 > gy02 - 6 or by0 < 8:
            errs.append("the pre-delay label touches the frame or a decay line")
    lg = re.search(r'class="legend" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', rv)
    if lg:
        lx, ly, lw, lh = map(float, lg.groups())
        if any(seg_gap(lx, ly, lx + lw, ly + lh, sg) < 8 for sg in rl_lines) or ly - gy02 < 6 or (gx2 + pw2) - (lx + lw) < 6:
            errs.append("the reverb legend touches a decay line or the frame")
    else:
        errs.append("the reverb drawing needs its legend")
    for k in ICON_KINDS:
        if len(icon(k, 0, 0)) < 80:
            errs.append(f"icon {k} is empty")
    # ---- Logic wording: newer tools are hedged
    for nm, txt in LOGIC_REF:
        if any(w in txt for w in ("Alchemy", "Retro Synth", "ES2", "ChromaVerb", "Space Designer", "Side Chain menu", "transpose option", "key command", "Automation menu")) and \
           "if your version" not in txt.lower():
            errs.append(f"Logic reference '{nm}' must hedge a newer or version-specific tool with 'if your version'")
    joined = " ".join(t for _, t in LOGIC_REF)
    for w in ("Piano Roll", "Compressor", "Side Chain", "release", "threshold", "ratio", "Alchemy", "ES2", "ChromaVerb", "Space Designer", "decay", "pre-delay", "wet/dry", "automation", "Mixer", "Bounce", "0 dBFS", "6/8", "909.09", "66 BPM", "99"):
        if w.lower() not in joined.lower():
            errs.append(f"the Logic quick reference must name {w}")
    # ---- the worked example
    for need in ("6/8 at 66 BPM", "60 ÷ 66 = 0.909 seconds", "120 ÷ 66 = 1.818 seconds", "29.09 seconds", "12 bars and 46 notes", "decay of 4 seconds, which is 2.2 bars", "29.09 + 4 = 33.09 seconds", "909.09 ms",
                 "5 layers in 3 sections", "bars 1 to 2", "bars 3 to 14", "bars 15 to 16", "−24 dB to −8 dB"):
        if need not in EX_STRONG:
            errs.append(f"the clear plan must say '{need}'")
    # ---- no forbidden themes in any text a buyer reads
    allt = " ".join([SONG_FACTS, THEME, BUILD_NOTE, KEY_NOTE, OVERVIEW, " ".join(GOALS), " ".join(f"{a} {b}" for a, b in VOCAB), " ".join(REQS), " ".join(STEPS), " ".join(TIPS), " ".join(CHECK),
                     " ".join(d for _, ds in RUBRIC for d in ds), TN_REINFORCES, " ".join(STRUGGLES), VAR_EASY, VAR_HARD, " ".join(f"{a} {b}" for a, b in RESOURCES), TN_NOTE,
                     " ".join(GRADING), " ".join(d["do"] for d in PACING), SONG_NOTE, VOICE_NOTE, " ".join(t for _, t in LOGIC_REF), EX_STRONG, EX_NOTE, " ".join(EX_QUESTIONS),
                     " ".join(f"{s[0]} {s[3]} {s[4]}" for s in SOUNDS), " ".join(" ".join((s[2], s[3], s[4])) for s in SLIDES)]).lower()
    for w in FORBIDDEN_WORDS:
        if re.search(rf"\b{re.escape(w.strip())}\b", allt):
            errs.append(f"no alcohol, religious, shopping or holiday wording and no lines of the song's words in a secular kit: '{w.strip()}'")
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
        if f"page {pg(need)}" not in SLIDES[key][4] and f"pages {pg(need)}" not in SLIDES[key][4] and f"and {pg(need)}" not in SLIDES[key][4]:
            errs.append(f"slide {key + 1} notes must name page {pg(need)} ({need})")
    for i, s in enumerate(SLIDES, start=1):
        errs += step_ref_errors(" ".join((s[2], s[3], s[4])), f"slide {i}")
    if [s[0] for s in SLIDES] != [1] * 8 + [2] * 6 + [3] * 6 or SLIDES[3][1] != "days":
        errs.append("deck classes: slides 1-8 Class 1, 9-14 Class 2, 15-20 Class 3; slide 4 is the 'days' slide (it gets the Classes 1-3 badge)")
    if [d["slides"] for d in PACING] != [(1, 8), (9, 14), (15, 20)]:
        errs.append("pacing slide slots 1-8, 9-14, 15-20")
    # ---- the hero art, used whole: the viewBox is the 1400 px file plus 24 units of padding; the art's own pixels keep at least 40 units from every edge
    hp = os.path.join(HERE, "art", "hero.png")
    if not os.path.exists(hp):
        errs.append("art/hero.png is missing")
    else:
        x0, y0, x1, y1 = alpha_bbox(hp)
        if min(x0 - HX, y0 - HY, HX + HW - 1 - x1, HY + HH - 1 - y1) < 40 or (HX, HY, HW, HH) != (-24, -24, 1448, 1448):
            errs.append(f"hero art {x0, y0, x1, y1} is closer than 40 units to the viewBox {HX, HY, HX + HW, HY + HH}")
        if open(hp, "rb").read() != open(os.path.join(os.path.dirname(HERE), "_art", "next", "silent-night-ambient", "hero.png"), "rb").read() if os.path.exists(os.path.join(os.path.dirname(HERE), "_art", "next", "silent-night-ambient", "hero.png")) else False:
            errs.append("art/hero.png must be the unchanged pre-made art")
    if "--check" in sys.argv:
        errs += drawing_edge_errors() + footer_gap_errors()
    return errs


def count_claim_errors(texts):
    """Every stated number of bars, notes, sections, layers, stages or breaths equals the drawings and the data."""
    errs = []
    allowed_bars = {0, 1, 2, 3, 4, 8, 12, 14, 15, 16, 24, 28, 66}     # 0: a table cell next to the word 'bars'; 24 and 28: the 3/4 bar count and the two-pass variation
    for label, t in texts:
        for m in re.finditer(r"(?<![\d.–])\b(\d+) bars\b", t):
            if int(m.group(1)) not in allowed_bars:
                errs.append(f"{label}: {t[max(0, m.start() - 30):m.end()]!r} is not a bar count from the plan")
        for m in re.finditer(r"\b(\d+)-bar\b", t):
            if int(m.group(1)) not in allowed_bars:
                errs.append(f"{label}: '{m.group(0)}' is not a bar count from the plan")
        for m in re.finditer(r"\b(\d+) notes\b", t):
            if int(m.group(1)) != 46:
                errs.append(f"{label}: '{m.group(0)}' but the melody has 46 notes")
        for m in re.finditer(r"\b(\d+) sections\b", t):
            if int(m.group(1)) != len(ARR_SECTIONS):
                errs.append(f"{label}: '{m.group(0)}' but the form has {len(ARR_SECTIONS)} sections")
        for m in re.finditer(r"\b(\d+) stages\b", t):
            if int(m.group(1)) != 5:
                errs.append(f"{label}: '{m.group(0)}' but the signal chain has 5 stages")
        for m in re.finditer(r"\b(\d+) breaths\b", t):
            if int(m.group(1)) != 33:
                errs.append(f"{label}: '{m.group(0)}' but one breath a bar at 66 BPM is 33 a minute")
    return errs


C1_BANNED = r"\bsidechain\b|\bside chain\b|\bcompressor\b|\bchords?\b|\bpads?\b|\breverb\b|\bdecay\b|\blayers?\b|\bswell\b|\bautomation\b|\bmix(ing)?\b|\bduck(s|ed|ing)?\b|\bbreath\b|\bbass\b"
C2_BANNED = r"\blayers?\b|\bswell\b|\bautomation\b|\bmix(ing)?\b|\bbounce\b|\bintro\b|\boutro\b|\barrange(ment|d)?\b|\bhigh-pass\b|\bEQ\b"


def class_step_errors():
    """A deck slide badged Class 2 does not name the layer map, swell, automation, mix or bounce (the pacing table puts them in Class 3), and a Class 1 slide does not teach the
    pads, reverb or sidechain (Class 2) or the layer map and swell (Class 3). Title, bullet 3, 'listen' and 'days' slides may preview the whole project."""
    errs = []
    for i, s in enumerate(SLIDES, start=1):
        shown = " ".join((s[2], s[3] if s[1] != "pic" else ""))
        if s[0] == 2 and re.search(C2_BANNED, shown, re.I):
            errs.append(f"deck slide {i} is badged Class 2 but names layer, swell or mix content, which the pacing page assigns to Class 3")
        if s[0] == 1 and re.search(C1_BANNED, shown, re.I) and s[1] not in ("title", "days", "listen") and i != 3:
            errs.append(f"deck slide {i} is badged Class 1 but teaches Class 2 or 3 content")
    return errs


def verify_outputs(flat, stext, notes):
    errs = []
    alldeck = " ".join(stext + notes)
    txt = " ".join(flat)
    if "No audio" not in notes[0]:
        errs.append("deck slide 1 notes must say 'No audio'")
    for need in ("No audio, recordings or words", "invented plan on paper", "ambient", "pad", "reverb", "sidechain", "side chain", "decay", "pre-delay", "wet/dry", "sub bass", "drone", "swell", "automation",
                 "release", "ratio", "threshold", "attack", "909.09", "1.818", "66 BPM", "Silent Night", "Franz Xaver Gruber", "1818", "1816", "early 1830s", "public domain", "6/8", "3/4", "B-flat",
                 "if your version", "ChromaVerb", "Space Designer", "Compressor", "0 dBFS", "60 ÷ BPM", "20 ÷ BPM", "120 ÷ BPM", "layer map", "intro", "outro", "starting points", "not Logic’s defaults", "schematic",
                 "C major", "3 to 6 seconds", "dotted quarter", "counted in two",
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
            errs.append(f"no alcohol, religious, shopping or holiday-specific wording or song lines in this product ({w.strip()})")
    for w in ("colour", "favour", "centre", "licence", "grey", "metre", "organis", "recognis", "practise", "analyse", "whilst", "milli-second", "colourful", "equalis", "crotchet"):
        if w in txt.lower().replace("greyscale", ""):
            errs.append(f"US spelling: '{w}' in the PDF")
    if re.search(r"\b(QA|inspector|gen\.py|--check)\b", txt + " " + alldeck):
        errs.append("internal QA wording in buyer-facing text")
    for w in (" Hz", "kHz", "−12 to −6", "−6 dBFS"):
        if w in txt or w in alldeck:
            errs.append(f"no frequency or level numbers without a source: '{w}'")
    if re.search(r"\b(stille nacht|heilige|schlaf|round yon|tender and mild|holy infant)\b", (txt + " " + alldeck).lower()):
        errs.append("no words of the song anywhere beyond the title")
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
    errs += layer_count_errors(flat, stext, notes)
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
    for need in ("Seconds per pulse = 60 ÷ BPM", "Seconds per eighth note = 20 ÷ BPM", "Seconds per bar = 2 × 60 ÷ BPM = 120 ÷ BPM", "60 ÷ 66 = 0.90909 s = 909.09 ms per pulse", "120 ÷ 66 = 1.818 s per bar",
                 "Step 1: plan the tempo", "BPM counts the dotted quarter note", "66 × 3/2 = 99", "5 rounds up", "1920 ÷ BPM", "29.091 seconds at 66 BPM", "21.818 × 66 ÷ 120 = 12 bars"):
        if need.lower() not in rc.lower():
            errs.append(f"timing page must say '{need}'")
    rs = raw("tune")
    for need in ("Step 2: enter the melody", "Franz Xaver Gruber", "1818", "1816", "early 1830s", "public domain", "6/8", "3/4", "24", "B-flat major", "C4", "F5", "Bb3", "Eb5", "46", "Why not copy a recording?", "middle C is C3"):
        if need.lower() not in rs.lower():
            errs.append(f"song page must say '{need}'")
    r1, r2 = raw("chart1"), raw("chart2")
    for need in ("Step 2: enter the melody", "46 notes", "12 columns", "subtract one from the octave"):
        if need.lower() not in r1.lower():
            errs.append(f"chart page 1 must say '{need}'")
    # ---- the piano-roll pictures: cells per bar counted in the drawing must equal the number the text states
    said = {int(n) for n in re.findall(r"(\d+) (?:sixteenth-note )?columns", raw("chart1") + " " + alldeck)}
    if said != {SIXTEENTHS_BAR}:
        errs.append(f"the text states {sorted(said)} columns a bar, the data has {SIXTEENTHS_BAR}")
    for rk, ra, rb in (("C", 1, 7), ("C", 7, 13), ("BB", 1, 7), ("BB", 7, 13), ("C", 1, 13)):
        rsvg = tune_roll(rk, ra, rb, 1600 if rb - ra == 12 else 1100, "roll cells check", 18 if rb - ra == 12 else 20)[0]
        xs = sorted({round(float(m_.group(1)), 1) for m_ in re.finditer(r'<line x1="([\d.]+)" y1="[\d.]+" x2="\1" ', rsvg)})
        if len(xs) - 1 != (rb - ra) * SIXTEENTHS_BAR:
            errs.append(f"piano roll {rk} bars {ra}-{rb}: the drawing has {(len(xs) - 1) / (rb - ra):g} cells a bar, the text says {SIXTEENTHS_BAR}")
        if any(q - p < 8 for p, q in zip(xs, xs[1:])):
            errs.append("piano roll: cell columns closer than 8 units")
    for i in range(1, TUNE_BARS + 1):
        for key, nm in (("C", CHART_C), ("BB", CHART_BB)):
            if bar_text(nm[i - 1]) not in r2:
                errs.append(f"chart page 2: bar {i} in {key} ('{bar_text(nm[i - 1])}') is not printed")
    for need in ("Step 2: enter the melody", "moved down 2 semitones", "two public-domain 6/8 scores", "All 46 pitches agree", "3/4 alternative", "A third public-domain score"):
        if need.lower() not in r2.lower():
            errs.append(f"chart page 2 must say '{need}'")
    for d in NOTE_VALUES:
        pass
    if [dec(ms(d * six_len(EX_BPM)), 2) for d in NOTE_VALUES] != ["151.52", "303.03", "454.55", "606.06", "909.09", "1818.18"] or 12 * six_len(66) != bar_len(66) or 6 * six_len(66) != spb(66):
        errs.append("note values at 66 BPM: 16th 151.52, eighth 303.03, dotted eighth 454.55, quarter 606.06, dotted quarter 909.09, dotted half 1818.18 ms")
    if "Milliseconds 151.52 303.03 454.55 606.06 909.09 1818.18" not in rs:
        errs.append("song page: the note-value row is not printed")
    if f"C major {' '.join(chord_name(c, 'C') for c in CHORDS_C)} B-flat {' '.join(chord_name(c, 'BB') for c in CHORDS_C)}" not in raw("pads"):
        errs.append("pads page: the sub bass roots are not printed")
    rpd = raw("pads")
    for i in range(1, TUNE_BARS + 1):
        ch = CHORDS_C[i - 1]
        row = f"{i} {downbeat(CHART_C, i)[:-1]} {ch} ({roman(ch)}) {' '.join(chord_letters(ch, 'C'))} {chord_name(ch, 'BB')} · {' '.join(chord_letters(ch, 'BB'))} yes"
        if row not in rpd:
            errs.append(f"pads page: chord row '{row}' is not printed")
    for need in ("Step 3: build the pads", "8 C chords, 2 F chords and 2 G chords", "Layering two pads", "Sub bass and drone"):
        if need.lower() not in rpd.lower():
            errs.append(f"pads page must say '{need}'")
    rrv = raw("reverb")
    for d in DECAYS:
        row = f"{d} {dec(Fraction(d) / EX_BAR_S, 2)} {dec(PIECE_BARS * EX_BAR_S + d, 2)}"
        if row not in rrv:
            errs.append(f"reverb page: decay row '{row}' is not printed")
    for need in ("Step 4: add the reverb", "Decay time", "Pre-delay", "Wet/dry", "60 dB", "3 to 6 seconds", "29.09 + 4 = 33.09 s", "TIME AFTER THE SOUND STOPS", "pre-delay 80 ms", "decay 4 s (example)", "not Logic’s defaults"):
        if need.lower() not in rrv.lower():
            errs.append(f"reverb page must say '{need}'")
    rsc = raw("sidechain")
    for L in TRIG_LEVELS:
        over = str(L - THRESH_DB).replace("-", "−") if L > THRESH_DB else "0"
        row = f"{str(L).replace('-', '−')} {over} {exact(gain_reduction(L))}"
        if row not in rsc:
            errs.append(f"sidechain page: gain-reduction row '{row}' is not printed")
    for nm, fr, t in REL_OPTS:
        row = f"{nm} {fs(fr)} bar {dec(t, 2)}"
        if row not in rsc:
            errs.append(f"sidechain page: release row '{row}' is not printed")
    for need in ("Step 5: set up the breathing", "side chain input", "33 breaths a minute", "4 dB over the threshold is turned down by 3 dB", "(level + 20) × 3/4", "not Logic’s defaults", "no industry standard", "909.09 ms", "schematic",
                 "release 909.09 ms", "GAIN REDUCTION", "TRIGGER LEVEL AT THE SIDE CHAIN", "threshold −20 dB", "ratio 4:1", "TRIGGER TRACK", "COMPRESSOR", "LEVEL DIPS", "From the trigger to the mix in 5 stages", "silent"):
        if need.lower() not in rsc.lower():
            errs.append(f"sidechain page must say '{need}'")
    ra = raw("layers")
    for nm, a, b in ARR_SECTIONS:
        layers = [r for r, spans in ARR_ROWS if any(x <= b and a <= y for x, y in spans)]
        row = f"{nm.title()} {a}–{b} {dec(bar_start(EX_BPM, a), 2)} {dec(bar_start(EX_BPM, b + 1), 2)} {', '.join(x.lower() for x in layers)}"
        if row not in ra:
            errs.append(f"layer page: section row '{row}' is not printed")
    for need in ("Step 6: layer, swell and mix", "5 layers", "3 sections", "66 bars in all: 12 + 16 + 14 + 16 + 8", "16 bars × 1.818 s = 29.09 s", "INTRO 1–2", "OUTRO 15–16", "SECONDS", "LAYERS", "My layer map"):
        if need.lower() not in ra.lower():
            errs.append(f"layer page must say '{need}'")
    rsw = raw("swell")
    for need in ("Step 6: layer, swell and mix, continued", "4.4 dB a second", "6.05 dB a second", "−24 dB", "−8 dB", "−30 dB", "29.09 s", "bar 15", "My swell", "PAD VOLUME"):
        if need.lower() not in rsw.lower():
            errs.append(f"swell page must say '{need}'")
    for row in ("1 to 3 0.00 to 3.64 −24 to −8 3.64 +4.40", "3 to 15 3.64 to 25.45 −8 to −8 21.82 0.00", "15 to 17 25.45 to 29.09 −8 to −30 3.64 −6.05"):
        if row not in rsw:
            errs.append(f"swell page: row '{row}' is not printed")
    rx = raw("mix")
    for need in ("Step 6: layer, swell and mix, continued", "0 dBFS", "sidechain", "small moves", "plenty of room to spare", "Pads and sub bass first", "reverb decay"):
        if need.lower() not in rx.lower():
            errs.append(f"mix page must say '{need}'")
    re1 = raw("example") + " " + raw("example2")
    for t in LEN_TEMPOS:
        row = f"{t} {dec(bar_len(t), 3)} {dec(TUNE_BARS * bar_len(t), 3)} {dec(PIECE_BARS * bar_len(t), 3)}"
        if row not in re1:
            errs.append(f"worked example: timing row '{row}' is not printed")
    for nm, spans in ARR_ROWS:
        row = f"{nm.title()} {spans_text(spans)} {len(bars_of(nm))}"
        if row not in re1:
            errs.append(f"worked example: layer row '{row}' is not printed")
    for i in range(TUNE_BARS):
        row = f"{i + 1} {downbeat(CHART_C, i + 1)[:-1]} {CHORDS_C[i]}"
        if row not in re1:
            errs.append(f"worked example: chord row '{row}' is not printed")
    for need in ("60 ÷ 66 = 0.909", "120 ÷ 66 = 1.818", "29.09 + 4 = 33.09 s", "2.2 bars", "33 breaths a minute", "15 dB", "909.09 ms", "1818.18 ms", "16 bars × 1.818 s = 29.09 s", "66 bars in all", "4.4 dB a second", "6.05 dB a second"):
        if need.lower() not in re1.lower():
            errs.append(f"worked example must say '{need}'")
    up = open(os.path.join(HERE, "UPLOAD.md"), encoding="utf8").read()
    errs += step_ref_errors(up, "UPLOAD.md")
    errs += count_claim_errors([("UPLOAD.md", up)])
    if "Grades 9-12" not in up or "`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade`" not in up:
        errs.append("UPLOAD.md: grades 9-12 in the description and section 3")
    if "no audio" not in up.lower() or "Open questions" not in up or "Timing numbers" not in up or "Sources and credits" not in up:
        errs.append("UPLOAD.md: must say no audio is included, record the timing numbers checked, the sources and the open questions")
    for need in ("Silent Night", "Mutopia", "Wikipedia", "IMSLP", "Hymnary", "Library of Congress", "could not", "not from any source", "1816", "1818", "1832", "1833", "Reverberation", "Ambient music", "Dynamic range compression",
                 "403", "46 notes", "two independent", "public domain"):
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
    for brand in ("Wikipedia", "Wikimedia", "Apple Support", "CPDL", "Mutopia", "IMSLP", "Hymnary"):
        if brand in alldeck or brand in txt:
            errs.append(f"buyer-facing pages and slides must not name a source site or brand ({brand}); sources are listed in UPLOAD.md")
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
    return ("seconds per dotted-quarter pulse = 60 / BPM (909.09 ms at 66), per eighth note = 20 / BPM and per 6/8 bar counted in two = 120 / BPM (1.818 s) recomputed exactly (fractions), by an independent decimal method and by hand-typed "
            "expectations at six tempos; 12-bar and 16-bar lengths (1440 and 1920 / BPM) and the length table for 4, 8, 12 and 16 bars at three tempos; a tempo field that counts quarter notes (x 3/2); "
            "the 46-note melody chart in C major and B-flat major compared note by note (pitch, start and length) with two public-domain scores (D major and B-flat major, 6/8), transposition checks, bar sums of 12 sixteenths and a third 3/4 score "
            "for the alternative; the chord table (C, F and G chords by stacking thirds, every downbeat a chord tone, in both keys); the reverb numbers (tails of 3 to 6 s in bars, bounce = piece + decay) plotted in the decay drawing; the sidechain numbers "
            "(gain reduction at six levels = 0, 3, 6, 9, 12, 15 dB; release times as fractions of a bar; two triggers at 0 and 1818.18 ms) plotted in the curve and breathing drawings; the 16-bar layer map (5 layers, 3 sections, starts at 0, 3.64, 25.45 s, "
            "bars per layer 12 + 16 + 14 + 16 + 8 = 66, layers per bar) counted again in the drawing; the swell (4 points, slopes +4.4, 0 and -6.05 dB a second); every 'Step N' agrees with the project sheet on pages, slides, notes and UPLOAD.md; "
            "class badges agree with the pacing page, and the deck's 'three classes' slide carries Classes 1-3; Class 1 and 2 slides teach no later-class content; every stated bar, note, section, layer and stage count equals the drawing or the data; "
            "every drawing renders alone on a transparent ground with no ink at its edges and no label on a frame, line or curve; hero art used whole inside its viewBox; rendered-DOM footer gap on every page and deck slide, and clear space under text in "
            "dark boxes on pages and slides; no truncated slide bullets; edges of cover.png and previews clear; no audio, words of the song, existing recordings, alcohol, religious wording, frequency numbers or student work; "
            "no source site named on a buyer page; grades 9-12; tags and subjects are not headings; no 'what changed' page (ORIGINAL).")


# ================================================================ UPLOAD.md (written by gen.py so every number matches the build)
def write_upload():
    np_, ns = len(PLAN), len(SLIDES)
    n_teacher = (PLAN.index("example2") + 1) - 1
    n_student = (PLAN.index("reflect") + 1) - (PLAN.index("timing") + 1) + 1
    assert 2 + n_teacher + n_student == np_, "page-count list must total the PDF"
    nt = len(LISTING_TITLE)
    desc = (f"{DESC_START} students make a slow ambient rework of one traditional winter song (Silent Night, melody by Franz Xaver Gruber, 1818, public domain) in Logic Pro at 66 BPM, counted in two in 6/8. "
            f"They work out the timing with simple arithmetic, enter a 12-bar melody from a verified melody chart (in C major and B-flat major), put simple chords under it on layered pad sounds, "
            f"add a long reverb (decay, pre-delay and wet/dry), set up sidechain compression from a silent trigger so the pads breathe once a bar, and plan a 16-bar piece on a layer map with a volume swell. "
            f"Math runs through every step: one pulse at 66 BPM = 60 ÷ 66 = 0.909 seconds = 909.09 ms, one 6/8 bar = 2 × 60 ÷ 66 = 1.818 seconds, 16 bars = 29.09 seconds; a 4-second reverb tail lasts 2.2 bars, so the bounce runs 33.09 seconds; "
            f"the sidechain release is timed to the bar. The gain-reduction curve, the breathing graph, the reverb decay graph and the swell are drawn from stated example settings (a 4:1 ratio, a -20 dB threshold, a decay of 3 to 6 seconds) and labeled as examples, not Logic defaults. "
            f"Where Logic Pro tools differ between versions (Alchemy, Retro Synth, ES2, ChromaVerb, Space Designer, the Compressor's Side Chain menu), the steps say \"if your version has it\" and invent no menu paths. "
            f"This Ambient Rework takes {CLASSES} class periods (the pacing guide also shows two and four) and is an original Hudson Beat project; the ideas carry over to GarageBand and other music software.\n\n"
            f"WHAT'S INCLUDED (ZIP: {np_}-page PDF = 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page, plus {ns}-slide intro deck as .pptx and PDF)\n"
            f"• Teacher pages: how to use, project overview, setup, a {CLASSES}-class pacing guide with the deck slides for each class, "
            f"two pages of teacher notes (struggles, variations, resources, grading), a Logic quick reference and a two-page worked example (an invented piece at 66 BPM: "
            f"5 layers and their jobs, the chords under the melody, the reverb tail in bars, the sidechain numbers, timing at three tempos, a 16-bar layer map of 5 layers = 29.09 seconds and the swell) ({n_teacher} pages)\n"
            f"• Student pages: a timing page (milliseconds per pulse and per eighth note and seconds per bar at six tempos, 12-bar and 16-bar lengths, and a length table at three tempos), a song page (facts, 6/8 and 3/4, a checklist for entering the melody), "
            f"a melody chart in two pages (piano-roll pictures of all 12 bars and 46 notes in C major, plus a table of every bar in C major and B-flat major), a pads page (a chord table with a downbeat check in two keys, layering two pads, a sub bass), "
            f"a reverb page (decay, pre-delay and wet/dry, a decay graph, the tail in bars), a sidechain page (a signal chain, a gain-reduction curve, a breathing graph at 66 BPM and release times), a layer map with tables, a swell page, a mix checklist, "
            f"the 3-page project sheet (overview, goals, vocabulary, requirements, steps, tips, submission checklist), the /{RUBRIC_TOTAL} rubric, a vocabulary page (ambient, pad, reverb, decay, pre-delay, sidechain, swell, drone), a feedback planner and a reflection page ({n_student} pages)\n"
            f"• Teacher-presented intro deck, {ns} slides with speaker notes on every slide: a think-and-share hook, what the project is, what ambient music is, the timing math, the melody on a roll, the song, pads and chords, the reverb in two slides, "
            f"the sidechain in three slides, the layer map, the swell, the mix, what to turn in and the rubric\n\n"
            f"THE THREE CLASS PERIODS\n"
            f"• Class 1: hook; what ambient music is; the timing math and a tempo of 66 BPM; prepare the song; enter the melody from the chart\n"
            f"• Class 2: add the chords and pads; set the reverb; set up the sidechain breath and time the release\n"
            f"• Class 3: layer map, swell, mix, bounce with the reverb tail, present and reflect\n\n"
            f"WHAT STUDENTS LEARN\n"
            f"• Timing math: seconds per 6/8 bar counted in two = 120 ÷ BPM; seconds per pulse = 60 ÷ BPM; 16 bars = 1920 ÷ BPM seconds; the reverb tail in bars = decay ÷ bar length\n"
            f"• Melody and harmony: a 12-bar melody entered from a chart in two keys, I-IV-V chords built by stacking thirds, checking each downbeat against its chord\n"
            f"• Sound design and mixing: layered pads, reverb decay, pre-delay and wet/dry, sidechain compression (ratio, threshold, attack, release) as a slow breath, volume automation and headroom\n\n"
            f"GOOD TO KNOW\n"
            f"• There is no audio in this resource, no words of the song and no student work. The only music printed is the melody chart, which was checked note by note against two independent public-domain scores. Students make every sound themselves\n"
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
    md = f"""# UPLOAD: Silent Night Ambient, original Logic Pro project (TpT 095)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`. This file is written by `gen.py`; edit the text there.

**Files to attach**
- Resource (digital download): `{SLUG}.zip`. It holds three files in a folder "{ZIP_DIR}":
  - `{SLUG}.pdf`: the teacher and student resource, {np_} pages, US Letter portrait.
  - `{SLUG}-intro-deck.pptx`: the teacher-presented intro deck, {ns} slides (16:9), speaker notes and a Class badge on every slide (the three-classes slide carries "Classes 1-3").
  - `{SLUG}-intro-deck.pdf`: a PDF copy of the deck, {ns} pages.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages.

TpT takes one product file, so the PDF, the .pptx and the deck PDF go up together as the ZIP (`files.product` in tpt.json; `zip_contents` lists what is inside). **No audio, video, words of the song, recordings, presets, screenshots, student work or Logic sessions are in the ZIP.** The only music printed is the 12-bar melody chart (46 notes).

**Page count, adding up to the PDF:** 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page = {np_} pages; plus {ns} slides = {np_ + ns} for TpT's "Number of pages or slides".

## 1. Title

```
{LISTING_TITLE}
```
({nt} characters; the limit is 80.) The title leaves out Winter, Holiday, Christmas, Carol and the song's name because TpT's Seasonal Titles notice blocked a holiday-named title on 027 (see 080, 083, 087, 090 and 092 for the working format); "Ambient Rework", "Pads", "Reverb", "Sidechain" and "Slow Tempo" are the plain search phrases. "Logic Pro" is in the first 30 characters as a compatibility word.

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
- Answer key: left out of tpt.json (there is none; the worked example is a model)

## 5. Resource type

- Projects
- Unit Plans
- PowerPoint Presentations

## 6. Standards (optional)

National Core Arts Standards, Music (Music Technology, high school): MU:Cr1.1, MU:Cr2.1, MU:Pr6.1, MU:Re7.2. Tag only if it matches how the teacher uses it.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. The price the queue set, at the low end of the $8-12 holiday Logic kit range, for a kit with {np_} pages + {ns} slides, a timing page, a song page, a verified two-key melody chart, a chord page, reverb and sidechain pages, a 16-bar layer map, a swell page, a mix checklist and a two-page worked example, listed for winter.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the {CLASSES}-class pacing guide, the melody chart, the reverb page and the layer map. "Number of pages or slides" is {np_ + ns} ({np_} pages + {ns} slides).

## 9. Sources and credits

Fetched on 28-29 Nov 2026 (English Wikipedia through its raw-text interface, IMSLP and Mutopia pages and files, Hymnary.org) unless a line says "could not". Each fact below says which source it came from; anything marked "not from any source" is an example value or a choice made for this kit.

- **The song: dates and public-domain status.** English Wikipedia, "Silent Night": the song is "composed in 1818 by Franz Xaver Gruber to lyrics by Joseph Mohr in Oberndorf bei Salzburg, Austria"; Mohr "had written the poem ... in 1816 at Mariapfarr"; first performed on 24 December 1818 (the kit says "composed in 1818" and does not give the day); "The first edition was published by Friese in 1833"; the article is in "Category:Public domain music". English Wikipedia, "Franz Xaver Gruber": born 25 November 1787, died 7 June 1863 (the kit prints 1787-1863). English Wikipedia, "Joseph Mohr": born 11 December 1792; "in 1816 ... penned the words to Silent Night in Mariapfarr". IMSLP's page for the piece lists the composition year as 1818, the librettist Joseph Mohr (1792-1848) and a first publication in 1832 ("Vier Aechter Tyroler-Lieder", No. 4); IMSLP and English Wikipedia therefore **disagree on the first publication (1832 against 1833)**, so the kit says only "in print by the early 1830s". Hymnary.org (tune STILLE NACHT): "Composer: Franz Xaver Gruber (1818)", "Key: B-flat Major", "Copyright: Public Domain". A melody composed in 1818 and published in the early 1830s is far older than the 1930 cutoff and in the public domain; the kit prints no words of the song (the words and every translation are left out) and calls it "a traditional winter song". **Library of Congress: could not** fetch (loc.gov returned HTTP 403, Cloudflare's challenge page), so no Library of Congress date is quoted.
- **The melody chart: two independent scores, every note checked.** The chart (12 bars of 6/8, 46 notes) was typed in C major and in B-flat major and compared, pitch, start and length, with: **(A)** the LilyPond text of the "Contemporary" 6/8 version engraved on the English Wikipedia article "Silent Night" (written as `\\transpose c d`, so it sounds in D major; the article's "First edition" 1833 score has the same pitches), and **(B)** the soprano line of the 6/8 hymn setting "Stille Nacht (hymntune)" in B-flat major on the Mutopia Project (typeset by Steve Dunlop from cyberhymnal.org, "Public Domain"; its source comment says "crosschecked against other sources"). Both scores are stored as typed in `gen.py` and parsed in code. All 46 pitches agree (A is the chart moved up 2 semitones, B the chart moved down 2, so A and B differ by exactly 4 semitones), every start agrees, and 44 of 46 lengths agree. The sources differ in two held lengths: the last note of bar 10 is a quarter note then a rest in A (4 sixteenths) and a dotted quarter in B (6), and the last note of bar 12 is a dotted quarter tied to a quarter in A (10 sixteenths before a rest) and a dotted half in B (12); the chart follows B. The charts are not copied from either score: they were typed from the notes and checked against them, in two keys, as piano-roll pictures. The two scores are independent of each other (different editors, different keys and different sources); both are public domain as a tune. The 1818 manuscript version (the Mutopia "Stille Nacht" voice and guitar edition and the Wikipedia "Original melody") differs in ornaments and in two bars and is **not charted**.
- **Meter: 6/8 and 3/4.** Sources A and B and the Mutopia 1818-manuscript edition are in 6/8. **(C)** The Mutopia guitar transcription "Stille Nacht / Silent Night" (a CC BY-SA 2.0 edition, used here only as a check, nothing copied) is in 3/4 in G major, and a page scan on Hymnary.org shows the same tune in 3/4 in B-flat major (read by eye; only its first 8 bars are on the page). In code, score C has the chart's pitches moved up 7 semitones for every one of its notes except one repeated note where the 6/8 scores hold one longer note (bar 10), and it has no final note, so the kit states that a 3/4 score has the same pitches with every bar doubled and charts **6/8 only**, naming 3/4 as the alternative. Where the other version is "usual" is not claimed.
- **Ambient music and drone.** English Wikipedia, "Ambient music": "a genre of music that emphasizes tone and atmosphere over traditional musical structure or rhythm", "textural layers of sound", "sustained or repeated notes, as in drone music". English Wikipedia, "Drone music": a genre that "emphasizes the use of sustained sounds, notes, or tone clusters called drones". The kit's definitions of ambient and drone follow these.
- **Reverb.** English Wikipedia, "Reverberation": "Reverberation time is usually stated as a decay time and is measured in seconds"; "Decay time is the time it takes the signal to diminish 60 dB below the original sound"; T60 "is defined as the time it takes for the sound pressure level to reduce by 60 dB". The kit's decay definition follows this. **The kit's own definitions, not from any source:** pre-delay (a short gap between the dry sound and the start of its reverb) and wet/dry (the balance between the dry sound and the reverb). **Not from any source:** "a long decay is 3 to 6 seconds" (the kit's own suggestion), the 4 s example decay, the 80 ms example pre-delay, the use of a straight line for the decay in the graph (a simplification) and every starting point to set by ear.
- **Sidechain compression.** English Wikipedia, "Dynamic range compression": "A compressor with a side-chain input controls gain from main input to output based on the level of the signal at the side-chain input" (fetched for kit 092 and read again for this kit); "a ratio of 4:1 means that if input level is 4 dB over the threshold, the output signal level is reduced to 1 dB over the threshold. The gain and output level has been reduced by 3 dB"; attack is when the compressor is decreasing gain and release when it is increasing gain; "There is no industry standard for the exact meaning of these time parameters". The gain-reduction formula (level - threshold) x (1 - 1 / ratio) follows from the 4:1 example. **Not from any source:** the use of a silent trigger that plays once a bar, the example threshold of -20 dB, the 0 to 15 dB table, the release of one pulse and the "breath" metaphor (33 breaths a minute at 66 BPM is just 66 / 2). The breathing graph is a schematic (straight-line recovery).
- **6/8, tempo and dotted notes.** English Wikipedia, "Time signature": in compound meter "the note values specified by the bottom number are grouped into threes, and the upper number is a multiple of 3, such as 6, 9, or 12", the lower number most commonly an 8. English Wikipedia, "Dotted note": a dotted note lasts 1.5 times as long as the undotted note (so a dotted quarter lasts as long as three eighths or 1.5 quarters). **Counted in two, with the BPM counting the dotted quarter note, is the kit's own definition**, stated on the timing page: one pulse = 60 / BPM s, one eighth note = 20 / BPM s, one sixteenth = 10 / BPM s, one bar = 2 pulses = 120 / BPM s; 66 BPM: 909.09 ms per pulse (60 / 66 = 0.909090...), 303.03 ms per eighth, 1.818 s per bar (20/11 s), 21.818 s for 12 bars, 29.091 s for 16 bars; a quarter-note tempo field would read 99 (66 x 3/2). **Which note Logic Pro's tempo field counts in 6/8 could not be read** (see the Logic Pro line), so the pages tell students to check and time one bar against a clock. All tables are arithmetic computed in `gen.py --check` exactly with fractions and with an independent decimal method.
- **Logic Pro.** Apple's Logic Pro User Guide pages were not fetched again for this kit (the side chain page fetched for kit 092 returned only its table of contents), so I **could not** read how Logic words the Side Chain menu, the Compressor controls, ChromaVerb, Space Designer, Alchemy, Retro Synth, ES2 or the automation controls. The kit therefore names the tools from memory of the product, says "if your version has it", and invents no menu paths or key commands, except File > Bounce > Project or Section (Command-B), the Mixer key command (X) and "Compress in Finder", carried over from kits 083, 087, 090 and 092 (confirmed there on Apple Support search results; not re-fetched). Whether a track can be kept out of the mix and still feed the side chain depends on the version and is hedged ("if your version lets it").
- **Level: 0 dBFS and headroom.** English Wikipedia, "DBFS" (read for kit 090, 27 Nov 2026; not re-fetched): "The level of 0 dBFS is assigned to the maximum possible digital level". The kit says "keep the master peak below 0 dBFS with room to spare" and prints no target peak level.
- **Example values (not from any source).** The chords under the melody (C, C, G, C, F, C, F, C, G, C, C, C: the kit's choice, each beat-1 melody note checked in code to be a chord tone), the layers and their bars, the swell points (-24, -8, -8, -30 dB) and slopes, the invented example piece and every invented time are example values chosen for this kit and labeled as examples.
- **No recordings, no brands.** No recordings, arrangements, artists or albums are named. The kit uses no film, game or pop-music reference.
- **Art:** the cover, previews and deck use the pre-made hero art for this item (`art/hero.png`: a crescent moon, a snowy pine, a laptop with a soft waveform, snow-capped monitors, a pad controller and headphones, no text), copied whole and unchanged from `tpt/_art/next/silent-night-ambient/hero.png` (that folder and its INDEX line are removed; logged in `tpt/_art/USAGE.md`). The accent {ACCENT} is a deeper shade of the art's own icy blue (#4FA3D9). Everything else, including every number, table, the melody chart, icons, chord table, gain curve, breathing graph, reverb graph, layer map and swell, is drawn or printed in code.
- **Fonts:** Oswald and Source Sans 3 (SIL OFL 1.1). Logic Pro is named only to describe compatibility.

## 10. Before you click publish

- [ ] **Needs QA approval first.** This is a new kit (not yet on TpT); the Manager releases it only after a QA `**Verdict: APPROVED**`. Season rule: listing no sooner than the 2-8 week window before winter allows.
- [ ] Cover and previews show "HUDSON BEAT" in type; PDF footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] No school name, logo, student names or work, audio, video, words of the song, recording name or Logic session anywhere (`gen.py --check` scans every output and every file in this folder).
- [ ] **Secular and inclusive.** The song is described as a traditional winter song with one factual sentence of history; no religious content, no alcohol imagery, no brands other than Logic Pro, no words of the song. `gen.py --check` fails on alcohol, religious and shopping words and on lines of the song's words.
- [ ] **Timing numbers (all recomputed in `gen.py --check`, exactly with fractions, with an independent decimal method and against hand-typed expectations).** BPM counts the dotted quarter note. Seconds per pulse = 60 / BPM; per eighth = 20 / BPM; per sixteenth = 10 / BPM; per bar of 6/8 = 2 pulses = 120 / BPM; 12 bars = 1440 / BPM; 16 bars = 1920 / BPM. At 66 BPM: 909.09 ms per pulse, 303.03 ms per eighth, 151.52 ms per sixteenth, 1.818 s per bar, 21.818 s per 12 bars, 29.091 s per 16 bars. Lengths of 4 / 8 / 12 / 16 bars: 8 / 16 / 24 / 32 s at 60 BPM, 7.273 / 14.545 / 21.818 / 29.091 s at 66 BPM and 6.857 / 13.714 / 20.571 / 27.429 s at 70 BPM. Rounding: milliseconds to 2 decimals, seconds to 3, half up. Reverb tails at 66 BPM: 3, 4, 5, 6 s = 1.65, 2.2, 2.75, 3.3 bars; the bounce of the 16-bar piece with a 4 s decay = 29.09 + 4 = 33.09 s. Section starts: 0, 3.64, 25.45 s; the piece ends at 29.09 s. One breath a bar = 33 a minute at 66 BPM.
- [ ] **Melody and chord numbers.** 12 bars, 12 sixteenths a bar (6/8), 46 notes in each key; C major range C4 to F5, B-flat major range Bb3 to Eb5; B-flat = C major moved down 2 semitones (46 of 46); the two scores agree with the chart on 46 of 46 pitches and starts and 44 of 46 lengths (the two differences are listed above). Chords per bar C C G C F C F C G C C C = 8 C, 2 F, 2 G; every beat-1 melody note is a chord tone in both keys; passing notes in bar 1 (A), bar 5 (B), bar 9 (F) and bar 11 (F, D).
- [ ] **Sidechain, swell and layer numbers.** Gain reduction (level - (-20)) x 3/4 dB for a trigger at -20, -16, -12, -8, -4 and 0 dB = 0, 3, 6, 9, 12 and 15 dB; release 1 eighth = 303.03 ms = 1/6 bar, 1 pulse = 909.09 ms = 1/2 bar, 1 bar = 1818.18 ms; two triggers in the breathing drawing at 0 and 1818.18 ms. Swell: bars 1, 3, 15 and 17 at 0, 3.64, 25.45 and 29.09 s, -24, -8, -8 and -30 dB; +4.4 dB a second in, 0 on the hold and -6.05 dB a second out. Layer map: 16 bars, 3 sections (2, 12 and 2 bars), 5 layers; bars per layer 12, 16, 14, 16, 8 = 66; layers sounding per bar 2 (bars 1-2), 4 (3-6), 5 (7-14), 3 (15-16) = 66. Signal chain: 5 stages, 4 arrows.
- [ ] **Original project.** Built with `ORIGINAL = True` in `tpt/_dmp2_common/dmp2.py` (like 031, 036, 053, 057, 061, 063, 067, 070, 076, 080, 083, 087, 090 and 092): no "what changed" page and the new disclosure line. The reflection page is the shared Reflection element, scored in the rubric's "Plan & Reflection" row. `dmp2.py` is unchanged.
- [ ] **Logic Pro names to confirm on a Mac with a current Logic.** Alchemy, Retro Synth and ES2 (hedged), ChromaVerb and Space Designer (hedged), the Compressor's Side Chain menu (hedged), keeping the trigger out of the mix while it feeds the side chain (hedged), automation (hedged), the tempo field's note value in 6/8 (the pages tell students to test with a clock), a transpose option on the region (hedged), the Piano Roll, the Mixer (X), Bounce (Command-B) and Compress in Finder.
- [ ] **Open questions for the owner:** (1) **First publication date.** IMSLP says 1832 and English Wikipedia 1833; the kit says "in print by the early 1830s". (2) **Library of Congress** could not be fetched (HTTP 403), so no LoC date or catalog record is cited. (3) **Hymnary.org and IMSLP score files** are behind bot checks (HTTP 403 / a bot-check page), so only Hymnary's page scan (first 8 bars, read by eye) and the Mutopia and Wikipedia scores were usable; the two scores used for the chart are the Wikipedia and Mutopia ones. (4) **Meter.** The chart is 6/8; 3/4 is stated as the alternative with a code check against the Mutopia guitar edition; which is "usual" is not claimed. (5) **Logic tempo field.** Which note the field counts in 6/8 was not verified; the pages say to check and time a bar. (6) **Title.** No Winter, Holiday, Christmas, Carol or song name in the title because of TpT's seasonal-title notice (see 1). (7) **Price.** $8.00, as queued. (8) **Classes.** Three periods; Class 2 holds the chords, reverb and sidechain, so the pacing page shows how to use two or four.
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
