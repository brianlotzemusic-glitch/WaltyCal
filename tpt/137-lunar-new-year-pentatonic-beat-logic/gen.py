#!/usr/bin/env python3
"""Logic Pro project kit: Lunar New Year Pentatonic Beat, a January/February project on writing a pentatonic melody over a modern beat (TpT 137): the teacher resource, the intro deck and the listing files.

    python3 gen.py            build everything into this folder (also writes UPLOAD.md)
    python3 gen.py --lowres   same, but square images at scale 1 and small page shots (self-check only; --check rejects it)
    python3 gen.py --check    verify content and layout: the 16-step beat grid (kick on steps 1, 7, 11, snare on 5 and 13, hi-hat on every odd step, 13 hits a bar), seconds per beat, per sixteenth step, per bar
                              and per 16 bars at four tempos (exact fractions, an independent float method and hand-typed values), the form map (four 4-bar phrases at 100 BPM, 2.4 s a bar, 9.6 s a phrase,
                              38.4 s in all), the two pentatonic scales (spelled from semitone patterns, degrees, gaps of 2 and 3 semitones, no semitone neighbors, MIDI numbers), the practice scales, the model phrase
                              (every note in the five-note set, every bar adds up to 4 beats, no overlaps), the bass and pad notes under each home note, the pentatonic ladder, beat grid, piano-roll phrase and form map
                              recounted from the data, 'Step N' references, class badges, page references computed from the plan, drawings rendered alone on a transparent ground (no ink within 4 px of the edge),
                              the hero art, files, fonts, fit and overlap, dead space, footer gap, black-box padding, cover and preview edges, banned strings, tpt.json and UPLOAD.md

An ORIGINAL Hudson Beat project (dmp2.ORIGINAL = True, like 063 to 136). Students build a 16-bar piece in Logic Pro at 100 BPM: a modern beat on a 16-step grid (kick, snare, hi-hat), a bass on the home note,
a pad of open fifths and a melody they write themselves using only the five notes of a pentatonic scale. The melody has four 4-bar phrases: a CALL and an ANSWER with C as the home note, a TURN where the bass moves to A
(the same five notes, now an A minor pentatonic) and a HOME phrase that comes back to C. Students also write a short meaning card (one to three sentences) saying what the piece is about or for. Lunar New Year is the
occasion: the project describes it as celebrated by many cultures and countries, with dates that change each year, and claims no scale for any one culture. No audio ships; no existing song is named or reproduced.
The hero is the pre-made lantern-and-laptop art (art/hero.png). The shared builder is ../_dmp2_common/dmp2.py (untouched).
"""
import json
import math
import os
import re
import subprocess
import sys
from fractions import Fraction
from html import escape

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "_dmp2_common"))
import dmp2 as D  # noqa: E402

ORIGINAL = True
SLUG = "lunar-new-year-pentatonic-beat-logic-project"
TITLE = "Pentatonic Beat"
ACCENT = "#2F7FB8"          # this product's single accent: icy blue, a shade deeper than the hero art's blue so small labels read
ACC_LIGHT = "#DCEBF6"
PRICE = "8.00"
CLASSES = 3
GRADES_TEXT = "9–12"
GRADE_SLUGS = ["9th-grade", "10th-grade", "11th-grade", "12th-grade"]
TAGS = ["Lunar New Year", "Winter", "Project-based Learning", "Projects", "Career and Technical Education", "Activities"]     # exact entries of tpt/TAG-OPTIONS.json, none a heading
SUBJECTS = ["Music", "Music Composition", "Computer Science - Technology"]     # all in SUBJECT-OPTIONS.json, none a heading
ANSWER_KEY = None
LISTING_TITLE = "Logic Pro Pentatonic Melody Project | Write Over a Modern Beat | Gr 9-12"
DESC_START = "Pentatonic melody writing project for high school music technology:"
DESC_MUST = ["pentatonic", "100 BPM", "16 bars", "38.4 seconds", "Step Sequencer", "Piano Roll", "Lunar New Year", "many cultures", "meaning card", "no audio"]
ZIP_DIR = "Pentatonic Beat in Logic Pro - Hudson Beat"
ZIP_DATE = (2026, 12, 12, 12, 0, 0)
TYPE = "Original Project"
PROJ_LINE = "Music Technology | <i>A modern beat, a five-note scale and a melody you write</i> | 3 class periods"
DECK_STRAP = "A pentatonic melody project"
REFLECT_ROW = "Meaning Card &amp; Reflection"
# split so this file never contains them (the --check scan reads every file in this folder)
BANNED_EXTRA = ["Rud" + "olph", "Fro" + "sty", "Gri" + "nch", "Santa Claus " + "Is", "Jingle Bell " + "Rock", "Feliz " + "Navidad",
                "Mari" + "ah Carey", "Spoti" + "fy", "You" + "Tube", "Home " + "Alone", "Nin" + "tendo", "Ro" + "land",
                "Star " + "Wars", "Hans " + "Zimmer", "John " + "Williams", "Harry " + "Potter", "Pix" + "ar", "Lord of the " + "Rings",
                "Ak" + "ai", "Ab" + "leton", "FL " + "Studio", "Sound" + "Cloud", "Tik" + "Tok", "Spl" + "ice", "Ser" + "um", "Ama" + "zon",
                "Hallm" + "ark", "Day" + "tona", "Mas" + "sive", "Sylen" + "th", "Vit" + "al", "Dia" + "na", "Omni" + "sphere", "Auld " + "Lang", "Pro" + "phet",
                "Mini" + "moog", "Jun" + "o", "Ober" + "heim", "Pro " + "Tools", "Audi" + "tion", "Ban" + "dLab", "Pod" + "cast", "Ted" + "x", "TED " + "Talk", "Chat" + "GPT",
                "Ale" + "xa", "Si" + "ri", "Elvis" + " Presley", "Lo-fi " + "Girl", "Chill" + "hop", "Nuj" + "abes", "J " + "Dilla", "Lofi " + "Girl", "Fitb" + "it", "Apple " + "Watch",
                "Mari" + "o", "Ele" + "ven", "Pul" + "se Oximeter",
                "Zod" + "iac", "Dra" + "gon", "Red " + "Envelope", "Kung " + "Fu", "Mu" + "lan", "Konni" + "chiwa", "Ni " + "Hao"]

# ================================================================ page plan (cover, teacher pages 2-10, student pages 11-22, terms 23)
PLAN = ["cover", "howto", "overview", "context", "setup", "pacing", "tn1", "tn2", "logicref", "example",
        "beat", "scale", "melody", "form", "card", "proj1", "proj2", "proj3", "rubric", "vocab", "present", "reflect", "terms"]


def pg(k):
    return PLAN.index(k) + 1


# ================================================================ the music (every number is verified in --check)
F = Fraction
BPM = 100
BEATS_BAR = 4
STEPS_BEAT = 4                              # sixteenth-note steps in a beat
BAR_STEPS = BEATS_BAR * STEPS_BEAT          # 16
KICK = [0, 6, 10]                           # 0-based steps: steps 1, 7 and 11 (counts 1, 2&, 3&)
SNARE = [4, 12]                             # steps 5 and 13 (counts 2 and 4)
HAT = list(range(0, BAR_STEPS, 2))          # every odd step 1, 3, ... 15 (the eighth notes)
HITS = len(KICK) + len(SNARE) + len(HAT)    # 13
COUNTS16 = ["1", "e", "&", "a"] * BEATS_BAR
TOTAL_BARS = 16
TEMPOS = (60, 80, 100, 120)                 # the timing table's rows
LETTERS = "CDEFGAB"
NAT = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
PCNAME = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
MAJ_PENT = (0, 2, 4, 7, 9)                  # semitones above the home note: degrees 1 2 3 5 6
MIN_PENT = (0, 3, 5, 7, 10)                 # degrees 1 b3 4 5 b7
MAJ_DEG = ["1", "2", "3", "5", "6"]
MIN_DEG = ["1", "b3", "4", "5", "b7"]
# the form: (name, first bar, last bar, home note, job)
SECTIONS = [("CALL", 1, 4, "C", "asks a question"), ("ANSWER", 5, 8, "C", "answers it"), ("TURN", 9, 12, "A", "same five notes, new home"), ("HOME", 13, 16, "C", "comes back to C")]
HOME_PC = {"C": 0, "A": 9}
BASS = {"C": 48, "A": 45}                                  # bass notes as MIDI (Logic labels 60 as C3, so 48 is C2 and 45 is A1)
PAD = {"C": (60, 67), "A": (57, 64)}                       # open fifths: the home note and the note a fifth (7 semitones) above
MELODY_LOW = 72                                            # C4 in Logic
LANES = [("BEAT", [(1, 16)]), ("BASS", [(1, 16)]), ("PAD", [(5, 16)]), ("MELODY", [(1, 16)])]
# the model phrase (bars 1-4): (start beat, length in beats, MIDI note); beats counted from 0 at the start of bar 1
MODEL = [(F(0), F(1), 76), (F(1), F(1, 2), 79), (F(3, 2), F(1, 2), 81), (F(2), F(1), 79), (F(3), F(1), 76),
         (F(4), F(3, 2), 74), (F(11, 2), F(1, 2), 76), (F(6), F(1), 74),
         (F(8), F(1, 2), 72), (F(17, 2), F(1, 2), 74), (F(9), F(1), 76), (F(10), F(3, 2), 79), (F(23, 2), F(1, 2), 76),
         (F(12), F(2), 74)]
ROLL_RANGE = (72, 81)


def pc_name(m):
    return PCNAME[m % 12]


def pent_pcs(home_pc, kind):
    return [(home_pc + s) % 12 for s in (MAJ_PENT if kind == "maj" else MIN_PENT)]


def pent_names(home, kind):
    """The five note names, spelled from the home note and the semitone pattern (every scale in this kit uses natural-letter notes only)."""
    out = [pc_name(p) for p in pent_pcs(NAT[home], kind)]
    return out


C_SET = set(pent_pcs(0, "maj"))              # {0, 2, 4, 7, 9}: C D E G A
A_SET = set(pent_pcs(9, "min"))              # the same five pitch classes


def spb():
    return F(60, BPM)


def spb_at(bpm):
    return F(60, bpm)


def step_s(bpm):
    return spb_at(bpm) / STEPS_BEAT


def bar_len(bpm):
    return BEATS_BAR * spb_at(bpm)


def rnd(x, nd):
    s = F(10) ** nd
    return F(math.floor(F(x) * s + F(1, 2)), 1) / s


def dec(x, nd):
    return f"{float(rnd(x, nd)):.{nd}f}".replace("-", "−")


def fmt(x):
    x = float(x)
    x = round(x + 1e-9, 4)
    return f"{x:.0f}" if x == int(x) else f"{x:g}"


def padded(body, W, H, M=10):
    """Wrap a drawing's body with M units of clear padding on all four sides (wider than the thickest outer stroke), so no edge pixel is ever inked."""
    return f'<g transform="translate({M},{M})">{body}</g>', W + 2 * M, H + 2 * M


def home_of_bar(b):
    for _, a, z, home, _ in SECTIONS:
        if a <= b <= z:
            return home
    raise ValueError(b)


def bar_start(b):
    """Seconds from the start to the start of bar b (b may be 17: the end of bar 16); every bar lasts 240 / 100 = 2.4 s."""
    return (b - 1) * bar_len(BPM)


def span_s(a, b):
    return bar_start(b) - bar_start(a)


def piece_len():
    return bar_start(TOTAL_BARS + 1)


def beats_total():
    return TOTAL_BARS * BEATS_BAR


def sec_len(a, z):
    return (z - a + 1) * bar_len(BPM)


def note_label(m):
    """Letter name of a MIDI note and its Logic octave label (Logic shows MIDI 60 as C3)."""
    return f"{pc_name(m)}{m // 12 - 2}"


# ================================================================ the project text (original; students read these pages)
THEME = ("Lunar New Year is celebrated by many communities in many cultures and countries, among them Chinese New Year or the Spring Festival, Tết in Vietnam and Seollal in Korea. "
         "This project is a music project for that season, not a lesson in any one tradition: students write a melody for a fresh start using only five notes. "
         "A pentatonic scale has five notes to the octave. The major pentatonic from C is C D E G A, and the minor pentatonic from A is A C D E G: the same five notes with a different home note. "
         "Over a modern beat at 100 BPM, with a bass and a pad of open fifths, those five notes are easy to write with. The piece is 16 bars, 38.4 seconds. Students also write a short meaning card of one to three sentences.")
THEME_NOTE = ("Lunar New Year falls in late January or February and its date changes every year, because it follows a lunar calendar. Customs, foods, greetings and calendars differ between countries, regions and families, "
              "and this kit teaches no single tradition. Five-note scales are found in music traditions all over the world, each with its own tunings, instruments and ways of using the notes, so the kit never says a scale belongs to one culture, "
              "and writing a melody on five notes in Logic does not recreate any one tradition’s music. Students are never asked to speak for a culture or to share their own background. The meaning card (page @CARD) can be about a mood, a hope, "
              "a person or the music itself. The kit contains no recording and no existing tune or lyric: every chart, beat and sentence starter is original.")
OVERVIEW = ("Write a pentatonic melody in Logic Pro. Students program a modern beat on 16 sixteenth-note steps (kick on steps 1, 7 and 11, snare on 5 and 13, hi-hat on every odd step) at 100 BPM and choose five notes, C D E G A. "
            "They write four 4-bar phrases using only those notes: a call, an answer, a turn where the bass moves to A and the same five notes sound like A minor pentatonic, and a home phrase that ends on C. "
            "A bass on the home note and a pad of open fifths sit underneath. The form is 16 bars, 38.4 seconds. Students write a short meaning card, bounce and present. Nobody needs to read notation.")
GOALS = ["Program a modern beat on a sixteen-step grid, with the kick on steps 1, 7 and 11, the snare on 5 and 13 and the hi-hat on every odd step, and work out the seconds in a beat, a bar and 16 bars at 100 BPM",
         "Spell the major pentatonic (C D E G A, degrees 1 2 3 5 6) and the minor pentatonic (A C D E G, degrees 1 b3 4 5 b7), and explain how they use the same five notes",
         "Write four 4-bar phrases (call, answer, turn and home) using only the five notes, over a bass and a pad of open fifths",
         "Arrange 16 bars, 38.4 seconds, and write a short meaning card for the piece"]
VOCAB = [("Pentatonic scale", "A scale with five notes to the octave; penta means five"),
         ("Major pentatonic", "Five notes at 1, 2, 3, 5 and 6 of a major scale; from C they are C D E G A"),
         ("Minor pentatonic", "Five notes at 1, b3, 4, 5 and b7; from A they are A C D E G"),
         ("Home note", "The note a melody and its bass settle on; it names the scale, such as C or A"),
         ("Scale degree", "A note’s number in its scale, counted up from the home note, which is 1"),
         ("Phrase", "A musical sentence; here each phrase is four bars long"),
         ("Call and answer", "A phrase that asks followed by a phrase that replies, often with the same rhythm"),
         ("Sixteenth-note step", "A quarter of a beat: four steps make a beat and sixteen make a bar of 4/4")]
REQS = ["Program a one-bar beat on 16 steps at 100 BPM: kick on steps 1, 7 and 11, snare on steps 5 and 13, hi-hat on every odd step (page @BEAT)",
        "Choose your five notes, C D E G A, and check them against the pentatonic ladder (page @SCALE)",
        "Write four 4-bar phrases using only those five notes: call, answer, turn and home (page @MELODY)",
        "Add a bass on the home note (C in bars 1 to 8 and 13 to 16, A in bars 9 to 12) and, from bar 5, a pad of open fifths (page @SCALE)",
        "Arrange 16 bars, 38.4 seconds, check the section times and bounce your piece (page @FORM)",
        "Write your meaning card (page @CARD)",
        "Complete the reflection and present your piece (pages @PRESENT and @REFLECT)"]
FILE_NAME = "“Your Name – Pentatonic Beat”"
STEP_NAMES = ["Build the beat", "Choose your five notes", "Write the melody", "Add the bass and pad", "Layer the form", "Check, write and bounce", "Present &amp; get feedback"]
STEPS = ["<b>Build the beat</b> — Program a one-bar beat on 16 steps with a kick, a snare and a hi-hat, set the tempo to 100 BPM and loop it (page @BEAT)",
         "<b>Choose your five notes</b> — Find C D E G A on the Piano Roll and check them against the pentatonic ladder (page @SCALE; quick reference: page @LOGICREF)",
         "<b>Write the melody</b> — Write four 4-bar phrases, call, answer, turn and home, using only the five notes (page @MELODY)",
         "<b>Add the bass and pad</b> — Give the bass the home note of each section and add a pad of open fifths from bar 5 (page @SCALE)",
         "<b>Layer the form</b> — Copy the beat and bass through bar 16 and bring the pad in at bar 5, so the layers match the form map (page @FORM)",
         "<b>Check, write and bounce</b> — Check the section times and the levels, write your meaning card and bounce (pages @FORM and @CARD)",
         "<b>Present &amp; get feedback</b> — Write three questions for classmates. Play your piece, point out the call, answer, turn and home, "
         "and answer at least 2 of each classmate’s questions. Then reflect (page @REFLECT)."]
TIPS = ["Hum or sing your phrase before you click it in: if you can sing it, it is probably a good tune.",
        "Leave some silence. A phrase that rests between ideas is easier to follow than one that never stops.",
        "Repeat a rhythm, then change one note: that is how an answer can sound like the call.",
        "Change one thing at a time and listen after each change, so you know what it did."]
CHECK = ["Bounced .mp3 or .wav of your 16 bars, about 38.4 seconds long",
         "Zipped .logicx project file handed in",
         f"Files named correctly: {FILE_NAME}",
         "Meaning card done: one to three sentences",
         "Rubric self-score done (page @RUBRIC)",
         "I can name my five notes and say where my home note changes"]
RUBRIC_NOTE = "Each category is scored 1–5. Score yourself first; the final grade is the average of your score and your teacher’s."
LEVELS = [1, 2, 3, 4, 5]
RUBRIC = [
    ("Beat & Groove", ["No beat pattern", "A drum pattern, but the kick or snare are on the wrong steps", "Kick on steps 1, 7 and 11, snare on 5 and 13, hi-hat on odd steps, at 100 BPM",
                       "Correct, and the kick and snare are louder than the hi-hat", "Correct and balanced; you can give a step’s length in milliseconds"]),
    ("Pentatonic Melody", ["No melody", "A melody, but several notes are outside the five notes", "Every note is one of C D E G A, in four phrases",
                           "Correct notes with a clear shape: it rises, falls, repeats and rests", "Correct and memorable; you can name each degree and why the ending feels finished"]),
    ("Phrases & Form", ["No form", "Fewer than 16 bars, or the phrases are not clear", "16 bars, about 38.4 seconds, in four phrases: call, answer, turn, home",
                        "The answer echoes the call; the bass moves to A in bars 9 to 12 and back", "The turn and return are easy to hear, the last note is a long C, and 38.4 seconds is checked"]),
    ("Mix & Sound", ["Nothing can be heard clearly", "Parts are too loud or too quiet, or the mix clips", "All four parts can be heard; the master’s peaks stay below 0 dBFS",
                     "Clear levels, with the melody easy to follow and the bass under control", "A balanced mix, with sounds chosen on purpose for the mood"]),
    ("Meaning Card & Reflection", ["Card or reflection missing", "A card with a name only, or a thin reflection", "A card of one to three sentences and a completed reflection",
                                   "A specific card and a thoughtful reflection", "A card that ties the music to its meaning, and an insightful reflection"]),
]
RUBRIC_TOTAL = 25
RUBRIC_SHORT = ["Kick, snare and hi-hat on the right steps",
                "Only the five notes, with a clear shape",
                "Four phrases; the turn and the return heard",
                "A balanced mix that stays below 0 dBFS",
                "A fitting card and an insightful reflection"]
RUBRIC_SLIDE_LINE = "Scored 1–5 · final grade = average of your score and mine, out of 25"
RUBRIC_ROW_PITCH = 0.86
RUBRIC_LINE_Y = 6.3

# ================================================================ teacher notes
TN_REINFORCES = ("Teaches melody writing and the arithmetic of a beat by making them audible. Students program a modern beat on a sixteen-step grid, work out what 100 BPM means in seconds, "
                 "choose the five notes of a pentatonic scale, write four phrases that call, answer, turn and come home, and hear the same five notes change character when the bass moves, all in Logic Pro. "
                 "A short meaning card gives the music something to be about.")
STRUGGLES = ["The melody sounds wrong in places: check that every note is one of C D E G A (MIDI 72, 74, 76, 79 and 81, or the same letters in another octave) and not F or B (page @SCALE).",
             "The melody wanders and has no shape: write the call first, then copy its rhythm for the answer and change one or two notes; leave rests (page @MELODY).",
             "The bass or pad sounds muddy or clashes: the bass plays only the home note, the pad only the home note and the note a fifth above it, and both stay softer than the melody (page @SCALE).",
             "The piece is the wrong length or the turn is missing: check the tempo is 100 BPM, the bass changes to A at bar 9 and back to C at bar 13, and the end of bar 16 reads about 38.4 seconds (page @FORM)."]
VAR_EASY = ("Keep the beat and the five notes, use a Session Player (Drummer for the beat and Bass Player for the bass, if your version has them), write only the call and the answer, and bounce 8 bars if time runs short: "
            "the first two phrases (page " + str(pg("form")) + ").")
VAR_HARD = ("Move the whole piece to G major pentatonic (G A B D E, home note G) and check every note again, or build the four phrases as Live Loops cells (if your version has them) and perform them in order, "
            "or add a second line above the melody on the same five notes. Quick Sampler (if your version has it) can turn a sound from Logic’s own library into the melody instrument (page " + str(pg("melody")) + ").")
RESOURCES = [("Beat page (page @BEAT)",
              "A 16-step beat grid, seconds per beat, step, bar and 16 bars at four tempos, practice questions with answers and a Logic Pro check."),
             ("Scale page (page @SCALE)",
              "The pentatonic ladder: C major and A minor pentatonic on one keyboard strip with degrees and gaps, practice scales, and the bass and pad notes with MIDI numbers."),
             ("Melody page (page @MELODY)",
              "A model phrase on a piano-roll chart, the four-phrase plan, rules for a good phrase and a blank grid for each student’s own call."),
             ("Form and card pages (pages @FORM and @CARD)",
              "A 16-bar map with section times in seconds, the layer plan and mix checks, and the meaning card with rules and sentence starters."),
             ("Context, worked example and Logic quick reference (pages @CONTEXT, @EXAMPLE and @LOGICREF)",
              "Facts about Lunar New Year and pentatonic scales, an invented plan with a card and the timings, and where to find each tool, hedged where versions differ.")]
TN_NOTE = ("A good listening day: play each piece and ask the class two questions. Which phrase sounded like a question and which like an answer? Could you hear the home note change in the turn? "
           "If a student is lost, count the bars together on the form map. This kit includes no recordings and reproduces no existing song.")
GRADING = ["The rubric: five categories, each scored 1–5, /25 (page @RUBRIC). Students score themselves first; the final grade is the "
           "average of their score and yours.",
           "Beat & Groove (rubric row 1): open the Step Sequencer or the Piano Roll and compare the steps and velocities with the grid (page @BEAT).",
           "Pentatonic Melody (rubric row 2): open the Piano Roll and check that every note is on one of the five rows; ask a student to name the degree of any note (pages @SCALE and @MELODY).",
           "Phrases & Form (rubric row 3): play the bounce and find the call, answer, turn and home; check 16 bars and about 38.4 seconds (page @FORM).",
           "Mix & Sound (rubric row 4): listen for the melody on top, the bass under control and no clipping (page @FORM).",
           "Meaning Card & Reflection (rubric row 5): the meaning card, the feedback questions and the Reflection page are the evidence (pages @CARD and @REFLECT)."]

SONG_NOTE = ("No audio, recordings, lyrics, notation, presets or Logic project files are included, and no existing song is reproduced. Students make every sound themselves. "
             "The charts, grids, form map, phrase plan, sentence starters and the worked example are original to this kit.")
VOICE_NOTE = ("Every chart and beat in this kit is original, and the scales themselves are general music theory. Students use only Logic’s own sounds, kits and instruments, "
              "and they write their own melody and card. They do not copy an existing song, melody or lyric, and no song is named in this kit.")
CREDITS = ["The beat, scale, melody, form and card pages, the charts, the checklists and the worked example: original work, Hudson Beat. "
           "The numbers are computed in code and checked. No recording, notation of an existing song, preset or published patch is included.",
           "The cover illustration is a pre-made drawing of a paper lantern and a laptop; the other drawings are made in code (the beat grid, the pentatonic ladder, the piano-roll phrase and the form map). "
           "No audio, video, album art, screenshots, presets or templates from other sources are included. No student work is included."]
LOGIC_INTRO = ("Where to find the tools Pentatonic Beat is likely to use. Demonstrate what your class needs on Classes 1 and 2 and then "
               "let students work. Names are from current Logic Pro versions; labels move between versions, so check yours.")
LOGIC_REF = [("Project and tempo", "File › New…, then a Software Instrument track. Set the project tempo in the control bar to 100 BPM and keep the time signature at 4/4. "
              "If your version has Smart Tempo, set the project’s tempo mode to Keep (if your version offers it), so nothing changes your tempo."),
             ("Drum Machine Designer and Step Sequencer", "Add a Software Instrument track and choose Drum Machine Designer (or a Drum Kit Designer kit) with a kick, a snare and a closed hi-hat. Open the Step Sequencer (if your version has it), "
              "set the step rate to 1/16 and the length to 16 steps, and click steps 1, 7 and 11 in the kick row, 5 and 13 in the snare row and every odd step in the hi-hat row. Drag a step’s bar to set its velocity."),
             ("The Piano Roll alternative", "No Step Sequencer? Double-click a MIDI region to open the Piano Roll, set the grid to 1/16 and draw the hits on the right rows of the drum kit. "
              "Or let Drummer (a Session Player, if your version has it) play a simple beat and compare it with the grid. MIDI parts follow the project tempo on their own."),
             ("Melody in the Piano Roll", "Add a Software Instrument track and pick a soft pluck or synth lead from the Library (Alchemy has many sounds, if your version has it). Create a 4-bar MIDI region, double-click it to open the Piano Roll, "
              "set the grid to 1/8 or 1/16 and draw notes only on the rows C, D, E, G and A. Logic shows MIDI note 60 as C3, so MIDI 72 is C4: count up from the labelled C keys."),
             ("Scale Quantize", "If your version has Scale Quantize in the Piano Roll, it can snap notes to a chosen scale; pick a pentatonic scale if the list offers one, otherwise choose the major scale of C and still draw only on the five rows. "
              "Treat it as a safety net, not a replacement for choosing your notes."),
             ("Bass and pad", "For the bass, draw one long note per bar on a bass instrument: C2 (MIDI 48) in bars 1 to 8 and 13 to 16, and A1 (MIDI 45) in bars 9 to 12; a Bass Player Session Player can follow the notes, if your version has it. "
              "For the pad, draw two notes held for each bar, C and G (60 and 67), then A and E (57 and 64) in bars 9 to 12, from bar 5 on."),
             ("Regions, copying and length", "Select a region and drag with the Option key held (or use Edit › Copy and Paste) to copy it along the timeline. Show time as well as bars in the display (its settings, if your version has them): "
              "bar 5 should read 9.6 seconds, bar 9 19.2 seconds, bar 13 28.8 seconds and the end of bar 16 about 38.4 seconds."),
             ("Automation (optional)", "Press A to show automation, choose a parameter such as Volume from the menu on the track’s lane, click the line to add points and drag them; "
              "set the track to Read to play it back. A low-pass filter on the pad (Alchemy has one, if your version has it) can open a little in bars 9 to 12."),
             ("Mix and bounce", "Open the Mixer (key command X, if your version has it) and keep the master’s peaks below 0 dBFS. "
              "Then File › Bounce › Project or Section (Command-B), MP3 or WAV, from bar 1 to the end of bar 16. In Finder, Control-click the .logicx and choose Compress.")]
PRESENT_CHECK = [f"Files named {FILE_NAME}; the .mp3 or .wav and the zipped .logicx handed in",
                 "Reflection page done (page @REFLECT)", "Three questions for classmates written",
                 "Rubric self-score done (page @RUBRIC)"]
VOCAB_PROMPT = "Where it shows up in my piece:"
TN1_EXTRA = (
    '<div class="box acc-b" style="margin-top:4pt"><span class="k">Where this kit helps with each struggle</span><ul style="margin:0">'
    '<li style="font-size:11.6pt;margin-bottom:3pt">Notes that sound wrong: the scale page (page @SCALE) shows the five notes with their MIDI numbers.</li>'
    '<li style="font-size:11.6pt;margin-bottom:3pt">A melody with no shape: the melody page (page @MELODY) has a model phrase and a blank grid.</li>'
    '<li style="font-size:11.6pt;margin-bottom:3pt">A muddy bass or pad: the scale page (page @SCALE) lists the exact bass and pad notes.</li>'
    '<li style="font-size:11.6pt;margin-bottom:0">The wrong length or no turn: the form page (page @FORM) gives every section’s start time.</li></ul></div>')
TN1_SIZE = 11.6
PROJ_SIZE = 10.9
VOCAB_GAP = 5
LOGIC_SIZE = 9.2
PROJ1_EXTRA = ""
RUBRIC_EXTRA = ('<div class="box acc-b" style="margin-top:4pt;padding:4pt 10pt"><span class="k">Evidence to look at</span>'
                '<p style="margin:0;font-size:9.2pt;line-height:1.3">Beat &amp; Groove: page @BEAT. Pentatonic Melody: pages @SCALE and @MELODY. Phrases &amp; Form: page @FORM. '
                'Mix &amp; Sound: pages @SCALE and @FORM. Meaning Card &amp; Reflection: pages @CARD, @PRESENT and @REFLECT.</p></div>')

# ================================================================ the worked example: an invented plan
EX_WEAK = "I will play lots of notes really fast so it sounds cool. I will copy a tune I know from a video."
EX_STRONG = (f"My piece is at 100 BPM, so a beat is 0.6 seconds and a bar is 2.4 seconds. The beat has the kick on steps 1, 7 and 11, the snare on 5 and 13 and the hi-hat on every odd step. "
             f"I use only the five notes C D E G A. The call starts on E, climbs to A and settles on D, which sounds unfinished. The answer keeps the rhythm and ends on C. "
             f"In bars 9 to 12 the bass moves to A, so the same five notes sound like A minor pentatonic (A C D E G). The last phrase ends on a long C. "
             f"The 16 bars last 16 × 2.4 = 38.4 seconds.")
EX_CARD = "My piece is about a fresh start: the melody climbs, turns and comes home to C. I wrote it thinking of people sitting down together. I chose a soft pluck because the night feels calm."
# the worked example's plan: (section, first bar, last bar, home note, first melody note, last melody note, the idea)
EX_PLAN = [("CALL", 1, 4, "C", "E", "D", "Climbs to A, then settles; the D at the end sounds unfinished"),
           ("ANSWER", 5, 8, "C", "E", "C", "Same rhythm as the call; ends on the home note"),
           ("TURN", 9, 12, "A", "A", "E", "Same five notes, but the bass is on A, so A feels like home"),
           ("HOME", 13, 16, "C", "G", "C", "Falls back to C and holds it for two beats")]
EX_QUESTIONS = ["Which phrase sounded like a question and which like an answer?",
                "Could you hear the home note change at bar 9?",
                "Did the last note feel finished?"]
EX_NOTE = ("the same five notes are used all the way through, the rhythm of the call comes back in the answer, and only the bass changes at bar 9, so a listener can follow the form")



# ================================================================ drawings (all in code except the hero, labels logged for the fit check)
def beat_body(name="beat", W=1500):
    """One bar of the beat on 16 sixteenth-note steps: three rows (kick, snare, hi-hat), the step numbers above and the count (1 e & a) below."""
    out = []
    gl = 200
    gw = W - gl - 10
    cw = gw / BAR_STEPS
    top, rh = 84, 64
    rows = [("KICK", KICK, "kick", ACCENT), ("SNARE", SNARE, "snare", "#000"), ("HI-HAT", HAT, "hat", "#9CC4E4")]
    for beat in range(BEATS_BAR):
        out.append(D.t_(gl + (beat * 4 + 2) * cw, 32, f"beat {beat + 1}", 26, 700))
        D.lab(name + " beats", "beat 4", 26, 4 * cw - 20)
    for t in range(BAR_STEPS):
        out.append(D.t_(gl + (t + .5) * cw, top - 12, str(t + 1), 22, 600, fill_="#555"))
    for r, (ln, steps, cls, fill) in enumerate(rows):
        y = top + r * rh
        out.append(D.t_(gl - 16, y + 42, ln, 28, 700, anchor="end"))
        D.lab(name + " lanes", "HI-HAT", 28, gl - 24)
        for t in range(BAR_STEPS):
            x = gl + t * cw
            out.append(f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{rh}" fill="{"#EDEDED" if (t // 4) % 2 == 0 else "#fff"}" stroke="#000" stroke-width="{3 if t % 4 == 0 else .9}"/>')
            if t in steps:
                out.append(f'<rect class="{cls}" x="{x + 7:.1f}" y="{y + 9}" width="{cw - 14:.1f}" height="{rh - 18}" rx="8" fill="{fill}" stroke="#000" stroke-width="3"/>')
    out.append(f'<rect x="{gl}" y="{top}" width="{gw:.1f}" height="{3 * rh}" fill="none" stroke="#000" stroke-width="4"/>')
    yb = top + 3 * rh
    for t in range(BAR_STEPS):
        out.append(D.t_(gl + (t + .5) * cw, yb + 34, COUNTS16[t], 28 if t % 4 == 0 else 24, 700 if t % 4 == 0 else 500, fill_="#000" if t % 4 == 0 else "#666"))
    cap = f"{HITS} hits in a bar: {len(KICK)} kicks, {len(SNARE)} snares and {len(HAT)} hi-hats"
    out.append(D.t_(gl + gw / 2, yb + 80, cap, 26, 600, "Source Sans 3"))
    D.lab(name + " cap", cap, 26, gw)
    return padded("".join(out), W, yb + 94, 16)


def scale_body(name="scale", W=1500):
    """The pentatonic ladder: two octaves of a keyboard strip, C major pentatonic from C (degrees 1 2 3 5 6) and A minor pentatonic from A (1 b3 4 5 b7) on the same highlighted keys,
    with the gap in semitones between neighboring notes."""
    out = []
    gl = 210
    gw = W - gl - 12
    N = 25
    cw = gw / N
    rows = [("C MAJOR", "C", "maj", 0, MAJ_DEG, 48), ("A MINOR", "A", "min", 9, MIN_DEG, 208)]
    sh = 60
    for label, home, kind, start, degs, top in rows:
        pcs = set(pent_pcs(NAT[home], kind))
        out.append(D.t_(gl - 16, top + 26, label, 26, 700, anchor="end"))
        out.append(D.t_(gl - 16, top + 54, "PENTATONIC", 26, 700, anchor="end"))
        D.lab(name + " rows", "PENTATONIC", 26, gl - 24)
        for i in range(N):
            pc = i % 12
            x = gl + i * cw
            natural = pc in NAT.values()
            if natural:
                out.append(D.t_(x + cw / 2, top - 8, PCNAME[pc], 22, 600, fill_="#333"))
            fill = ACC_LIGHT if pc in pcs else ("#fff" if natural else "#2b2b2b")
            out.append(f'<rect class="key" x="{x:.1f}" y="{top}" width="{cw:.1f}" height="{sh}" fill="{fill}" stroke="#000" stroke-width="1.6"/>')
        offs = list(MAJ_PENT if kind == "maj" else MIN_PENT)
        pos = [start + o for o in offs] + [start + 12]
        for j, p in enumerate(pos):
            x = gl + p * cw
            home_cell = j in (0, 5)
            lbl = degs[j] if j < 5 else degs[0]
            out.append(f'<rect class="deg" x="{x + 3:.1f}" y="{top + 6}" width="{cw - 6:.1f}" height="{sh - 12}" rx="8" fill="{ACCENT if home_cell else "#fff"}" stroke="#000" stroke-width="3"/>')
            out.append(f'<text class="degl" x="{x + cw / 2:.1f}" y="{top + 41}" font-family="Oswald" font-weight="700" font-size="27" text-anchor="middle" fill="{"#fff" if home_cell else "#000"}">{lbl}</text>')
            D.lab(name + " degs", "b7", 27, cw - 14)
        yb = top + sh + 28
        for j in range(5):
            a, b = pos[j], pos[j + 1]
            xa, xb = gl + (a + .5) * cw, gl + (b + .5) * cw
            out.append(f'<line x1="{xa:.1f}" y1="{yb}" x2="{xb:.1f}" y2="{yb}" stroke="#000" stroke-width="2.4"/>')
            out.append(f'<line x1="{xa:.1f}" y1="{yb - 8}" x2="{xa:.1f}" y2="{yb + 8}" stroke="#000" stroke-width="2.4"/>')
            out.append(f'<line x1="{xb:.1f}" y1="{yb - 8}" x2="{xb:.1f}" y2="{yb + 8}" stroke="#000" stroke-width="2.4"/>')
            mx = (xa + xb) / 2
            out.append(f'<rect class="gap" x="{mx - 19:.1f}" y="{yb - 16}" width="38" height="32" rx="8" fill="#fff" stroke="#000" stroke-width="2.4"/>')
            out.append(f'<text class="gapl" x="{mx:.1f}" y="{yb + 8}" font-family="Oswald" font-weight="700" font-size="22" text-anchor="middle">{b - a}</text>')
    out.append(f'<rect x="{gl}" y="48" width="{gw:.1f}" height="{sh}" fill="none" stroke="#000" stroke-width="3"/>')
    out.append(f'<rect x="{gl}" y="208" width="{gw:.1f}" height="{sh}" fill="none" stroke="#000" stroke-width="3"/>')
    cap = "The same five keys, two home notes. The numbers are the gaps in semitones."
    out.append(D.t_(gl + gw / 2, 352, cap, 26, 600, "Source Sans 3"))
    D.lab(name + " cap", cap, 26, gw)
    return padded("".join(out), W, 372, 16)


def roll_body(name="roll", W=1500):
    """A piano-roll chart of the model phrase (bars 1 to 4): pitch rows from C4 (MIDI 72) to A4 (81), a column for every beat, every note labelled with its letter.
    Home-note C notes are blue. The note rectangles carry class 'pn' so --check can recount them."""
    out = []
    lo, hi = ROLL_RANGE
    T = 4 * BEATS_BAR
    gl, rh = 150, 34
    nr = hi - lo + 1
    gw = W - gl - 8
    px = gw / T
    band_h, num_h = 46, 30
    gy = band_h + num_h + 8
    gh = nr * rh
    for m in range(hi, lo - 1, -1):
        y = gy + (hi - m) * rh
        pc = m % 12
        natural = pc in NAT.values()
        pent = pc in C_SET
        fill = "#E3EFF8" if pent else ("#fff" if natural else "#EDEDED")
        out.append(f'<rect x="{gl}" y="{y}" width="{gw:.1f}" height="{rh}" fill="{fill}" stroke="#bdbdbd" stroke-width="1"/>')
        if pent:
            lbl = f"{note_label(m)} {m}"
            out.append(D.t_(gl - 12, y + rh * 0.72, lbl, 21, 600, anchor="end"))
            D.lab(name + " rows", "C4 72", 21, gl - 18)
        elif natural:
            out.append(D.t_(gl - 12, y + rh * 0.72, f"{note_label(m)} {m} skip", 19, 400, "Source Sans 3", anchor="end", fill_="#777"))
            D.lab(name + " rows", "F4 77 skip", 19, gl - 18)
    for t in range(T + 1):
        x = gl + t * px
        if t % BEATS_BAR == 0:
            out.append(f'<line x1="{x:.1f}" y1="{gy - 6}" x2="{x:.1f}" y2="{gy + gh}" stroke="#000" stroke-width="3.4"/>')
        else:
            out.append(f'<line x1="{x:.1f}" y1="{gy}" x2="{x:.1f}" y2="{gy + gh}" stroke="#999" stroke-width="1.2"/>')
    out.append(f'<rect x="{gl}" y="{gy}" width="{gw:.1f}" height="{gh}" fill="none" stroke="#000" stroke-width="2.4"/>')
    out.append(f'<rect class="band" x="{gl + 2}" y="2" width="{gw - 4:.1f}" height="{band_h - 4}" rx="10" fill="#000"/>')
    band = "CALL · bars 1 to 4 · home note C"
    out.append(D.t_(gl + gw / 2, 34, band, 28, 700, fill_="#fff"))
    D.lab(name + " band", band, 28, gw - 20)
    for b in range(4):
        out.append(D.t_(gl + (b * BEATS_BAR + BEATS_BAR / 2) * px, band_h + num_h - 4, f"bar {b + 1}", 22, 700))
    for s, d, m in MODEL:
        x = gl + float(s) * px + 2
        w = float(d) * px - 4
        y = gy + (hi - m) * rh + 4
        home = m % 12 == 0
        out.append(f'<rect class="pn" x="{x:.1f}" y="{y}" width="{w:.1f}" height="{rh - 8}" rx="5" fill="{ACCENT if home else "#fff"}" stroke="#000" stroke-width="3"/>')
        out.append(f'<text x="{x + w / 2:.1f}" y="{y + rh - 14}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="19" fill="{"#fff" if home else "#000"}" class="pnl">{pc_name(m)}</text>')
    for t in range(T):
        out.append(D.t_(gl + (t + .5) * px, gy + gh + 28, str(t % BEATS_BAR + 1), 20, 700 if t % BEATS_BAR == 0 else 500, fill_="#000" if t % BEATS_BAR == 0 else "#555"))
    return padded("".join(out), W, gy + gh + 36, 16)


def map_body(W=1600, name="map"):
    """The 16-bar form map: the four sections, the bar numbers, the beat, bass, pad and melody lanes, and the seconds at each section start."""
    out = []
    gl = 200
    gw = W - gl - 12
    bw = gw / TOTAL_BARS
    sec_y, num_y, lane_y0, lh, lg = 0, 58, 74, 54, 8
    lanes = [ln for ln, _ in LANES]
    for nm, a, z, home, job in SECTIONS:
        x = gl + (a - 1) * bw
        out.append(f'<rect class="sec" x="{x + 2:.1f}" y="{sec_y}" width="{(z - a + 1) * bw - 4:.1f}" height="44" rx="10" fill="#000"/>')
        out.append(D.t_(x + (z - a + 1) * bw / 2, sec_y + 33, nm, 30, 700, fill_="#fff"))
        D.lab(name + " sections", "ANSWER", 30, (z - a + 1) * bw - 20)
    for b in range(1, TOTAL_BARS + 1):
        out.append(D.t_(gl + (b - .5) * bw, num_y + 6, str(b), 20, 700, fill_="#333"))
    for r, ln in enumerate(lanes):
        y = lane_y0 + r * (lh + lg)
        out.append(D.t_(gl - 14, y + lh * 0.64, ln, 26, 700, anchor="end"))
        D.lab(name + " lanes", "MELODY", 26, gl - 20)
        out.append(f'<rect x="{gl}" y="{y}" width="{gw:.1f}" height="{lh}" fill="#fff" stroke="#000" stroke-width="2"/>')
    nl = len(lanes)
    for k in (4, 8, 12):
        x = gl + k * bw
        out.append(f'<line x1="{x:.1f}" y1="{num_y + 12}" x2="{x:.1f}" y2="{lane_y0 + nl * (lh + lg) - lg}" stroke="#000" stroke-width="3.4"/>')
    for r, (ln, blocks) in enumerate(LANES):
        yy = lane_y0 + r * (lh + lg)
        if ln == "BEAT":
            for a, b in blocks:
                out.append(f'<rect class="beat" x="{gl + (a - 1) * bw + 2:.1f}" y="{yy + 6}" width="{(b - a + 1) * bw - 4:.1f}" height="{lh - 12}" rx="8" fill="#000" stroke="#000" stroke-width="3"/>')
        elif ln == "BASS":
            for b in range(1, TOTAL_BARS + 1):
                home = home_of_bar(b)
                x = gl + (b - 1) * bw
                out.append(f'<rect class="bbar" x="{x + 1.5:.1f}" y="{yy + 5}" width="{bw - 3:.1f}" height="{lh - 10}" rx="4" fill="{ACC_LIGHT if home == "A" else "#fff"}" stroke="#000" stroke-width="2.4"/>')
                out.append(D.t_(x + bw / 2, yy + 36, home, 26, 700))
        elif ln == "PAD":
            for b in range(blocks[0][0], blocks[0][1] + 1):
                home = home_of_bar(b)
                lo, hi = PAD[home]
                x = gl + (b - 1) * bw
                out.append(f'<rect class="pbar" x="{x + 1.5:.1f}" y="{yy + 5}" width="{bw - 3:.1f}" height="{lh - 10}" rx="4" fill="{ACC_LIGHT if home == "A" else "#fff"}" stroke="#000" stroke-width="2.4"/>')
                out.append(D.t_(x + bw / 2, yy + 35, f"{pc_name(lo)}+{pc_name(hi)}", 22, 700))
                D.lab(name + " pad", "C+G", 22, bw - 10)
        else:
            for nm, a, z, home, job in SECTIONS:
                out.append(f'<rect class="mel" x="{gl + (a - 1) * bw + 2:.1f}" y="{yy + 6}" width="{(z - a + 1) * bw - 4:.1f}" height="{lh - 12}" rx="8" fill="{ACCENT}" stroke="#000" stroke-width="3"/>')
    ya = lane_y0 + nl * (lh + lg) + 4
    for k in (0, 4, 8, 12, 16):
        x = gl + k * bw
        out.append(f'<line x1="{x:.1f}" y1="{ya - 12}" x2="{x:.1f}" y2="{ya}" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(min(max(x, gl + 24), gl + gw - 28), ya + 26, f"{fmt(bar_start(k + 1))} s", 24, 700))
    cap = f"{TOTAL_BARS} bars = {beats_total()} beats = {fmt(piece_len())} seconds at {BPM} BPM"
    out.append(D.t_(gl + gw / 2, ya + 70, cap, 25, 400, "Source Sans 3"))
    D.lab(name + " cap", cap, 25, gw)
    return padded("".join(out), W, ya + 84, 16)


HX, HY, HW, HH = 345, 356, 737, 685          # the hero art's drawn area (its bounding box 385..1042 x 396..1001 plus 40 clear on every side)


def hero_body():
    """The pre-made art (art/hero.png, unchanged). The viewBox is the drawn area of the 1400 x 1400 file plus 40 units of clear padding on every side, which --check proves from the file."""
    return (f'<image href="../art/hero.png" x="{-HX}" y="{-HY}" width="1400" height="1400"/>', HW, HH)


DRAWINGS = {"hero": hero_body, "beat": lambda: beat_body("beat deck", 1500), "scale": lambda: scale_body("scale deck", 1500),
            "roll": lambda: roll_body("roll deck", 1500), "map": lambda: map_body(1600, "map deck")}
DRAWING_PX = {"hero": 1300, "beat": 2000, "scale": 2000, "roll": 2000, "map": 2000}
SIDE = {"beat": ["A modern beat on sixteen steps", "Kick, snare and hi-hat"],
        "scale": ["Five notes, two home notes", "The same keys, C or A as home"],
        "roll": ["A model phrase, bars 1 to 4", "Only C D E G A; ends on D"],
        "map": ["16 bars at 100 BPM last 38.4 seconds", "Four phrases: call, answer, turn, home"]}
# extra drawings used on pages only, rendered alone on a transparent ground by --check as well
PAGE_DRAWINGS = {"beat-page": lambda: beat_body("beat page", 1500), "scale-page": lambda: scale_body("scale page", 1500),
                 "roll-page": lambda: roll_body("roll page", 1500), "map-page": lambda: map_body(1600, "map page")}


def label_extras():
    for k, fn in PAGE_DRAWINGS.items():
        fn()


def fig(drawing, pct=100, mb=3):
    """A drawing at pct percent of the page width, centred."""
    return f'<div style="width:{pct}%;margin:0 auto {mb}pt">{D.body_svg(drawing)}</div>'


# ================================================================ intro deck: (class, kind, title, body, speaker notes)
SLIDES = [
    (1, "title", "Pentatonic Beat", "A Lunar New Year piece on five notes",
     "Class 1, the first minute. No audio is included in this deck. Open with the idea: you will write a melody in Logic Pro using only five notes, over a modern beat you build yourself, "
     "and give it a meaning. Lunar New Year is celebrated by many communities in many countries, and this is a music project for that season, not a lesson in any one tradition. "
     "Nobody needs to read music, and no existing song or recording is used."),
    (1, "listen", "Five notes, one home", "Think, then share|Teacher: play C D E G A slowly, up and down, on a keyboard or in Logic. No recording is played.|"
     "Which note feels like home?|What do you notice about the gaps between the notes?|What mood does it suggest to you?",
     "Play the five notes slowly as the slide says and ask the three questions. Students will say C feels like home, or that the notes sound calm, open or bright; write their words on the board. "
     "Then play the white keys F and B and ask what changed: the two missing notes are the ones that sit a semitone from a neighbour. By the end of Class 1 students will name the five notes and say why they fit together."),
    (1, "bullets", "What is the Pentatonic Beat project?", "A modern beat: kick, snare and hi-hat on 16 steps|Five notes only: C D E G A|Four 4-bar phrases: call, answer, turn, home|16 bars, 38.4 seconds, and a short meaning card",
     "The project in four lines. Every student builds a 16-bar piece in Logic Pro at 100 BPM: a beat on sixteenth-note steps, a bass on the home note, a pad of open fifths from bar 5, and a melody they write themselves using only "
     "the five notes of a pentatonic scale. The melody is four phrases of four bars: a call, an answer, a turn where the bass moves to A, and a home phrase that ends on C. The piece lasts 38.4 seconds. "
     "Students write a short meaning card saying what the piece is about or for. No audio ships: students make every sound."),
    (1, "days", "Three classes", "",
     "The shape of the project. Class 1: hear the idea, learn about the scales, build the beat and work out the seconds. Class 2: write the melody, add the bass and the pad. "
     "Class 3: layer the form, check the time, write the meaning card, bounce, present and reflect. The badge on this slide reads Classes 1 to 3 because it covers all three. With two classes, do the beat and the five notes in Class 1 "
     "and the melody, the bass, the arrangement and a short presentation in Class 2; with four, add a day for the meaning card and presentations. Hand out the beat and scale pages now."),
    (1, "bullets", "About Lunar New Year", "Celebrated by many cultures and countries|Chinese New Year, Tết (Vietnam), Seollal (Korea)|The date changes: late January or February|Customs differ: this project is about the music",
     f"Class 1. Keep this short and accurate. Lunar New Year marks the start of a new year in lunar calendars and is celebrated by many communities in many countries, for example as Chinese New Year or the Spring Festival, Tết in Vietnam and Seollal in Korea. "
     f"The date follows a lunar calendar, changes every year and falls in late January or February; check a current calendar. Customs, foods and greetings differ between countries, regions and families, so do not generalize, and never ask a student to speak for a culture. "
     f"More facts are on page {pg('context')}."),
    (1, "pic", "The pentatonic ladder", "scale",
     f"Class 1. Penta means five: a pentatonic scale has five notes to the octave. The top strip is C major pentatonic: C D E G A, which are degrees 1, 2, 3, 5 and 6 of the C major scale, with gaps of 2, 2, 3, 2 and 3 semitones up to the next C. "
     f"The bottom strip is A minor pentatonic: A C D E G, degrees 1, b3, 4, 5 and b7, with gaps of 3, 2, 2, 3 and 2. Both strips use the same five keys, so the only difference is which note is home. "
     f"Neither scale has two notes a semitone apart, which is why they are easy to write with. The scale page is page {pg('scale')}."),
    (1, "bullets", "Major and minor pentatonic", "Major pentatonic from C: C D E G A (1 2 3 5 6)|Minor pentatonic from A: A C D E G (1 b3 4 5 b7)|The same five notes with a different home note|Five-note scales are found in music worldwide",
     "Class 1. Spell both scales aloud. Major pentatonic is the major scale without its 4th and 7th: from C that is C D E G A. Minor pentatonic is 1, b3, 4, 5 and b7: from A that is A C D E G. They share the same five notes, "
     "which is the idea of the project: the bass decides which one sounds like home. Say that five-note scales are used in music traditions all over the world, with different tunings, instruments and ways of using the notes, "
     "and that writing five notes in Logic does not recreate any one tradition's music. No single culture owns a scale."),
    (1, "pic", "A modern beat on sixteen steps", "beat",
     f"Class 1. A bar of 4/4 has 16 sixteenth-note steps, counted 1 e & a, 2 e & a, 3 e & a, 4 e & a. The kick plays on steps 1, 7 and 11, which are the counts 1, 2 & and 3 &. "
     f"The snare plays on steps 5 and 13, the counts 2 and 4. The hi-hat plays on every odd step, the eighth notes: eight hits. That is 3 + 2 + 8 = 13 hits in a bar. "
     f"The kick and snare are louder than the hi-hat. The beat page is page {pg('beat')}."),
    (1, "bullets", "Bars, beats and seconds", "At 100 BPM a beat lasts 0.6 seconds|A bar of 4 beats lasts 2.4 seconds|A step, a quarter of a beat, lasts 0.15 seconds|16 bars last 38.4 seconds",
     f"Class 1. Beats per minute, BPM, says how many beats fit in 60 seconds, so one beat lasts 60 divided by the BPM: 0.6 seconds at 100 BPM. A bar of four beats lasts 240 divided by the BPM, 2.4 seconds. "
     f"A sixteenth-note step is a quarter of a beat, 0.15 seconds or 150 milliseconds. Sixteen bars last 16 times 2.4, 38.4 seconds, and each four-bar phrase lasts 9.6 seconds. "
     f"Ask what 16 bars would last at 120 BPM: 32 seconds. The table is on page {pg('beat')}."),
    (1, "steps", "Build the beat in Logic", "Add a Drum Machine Designer track with a kick, a snare and a hi-hat|Open the Step Sequencer: 1/16 steps, 16 steps long|Kick on steps 1, 7 and 11; snare on steps 5 and 13|Hi-hat on every odd step; set the tempo to 100 BPM|Make the kick and snare louder than the hi-hat",
     f"Class 1. Demonstrate on the projector. Add a Software Instrument track with Drum Machine Designer (or a Drum Kit Designer kit) and choose a kick, a snare and a closed hi-hat. Open the Step Sequencer, if your version has it, set the step rate to 1/16 and the length to 16 steps, "
     f"and click the steps in each row. Each step has a velocity bar you can drag. If your version has no Step Sequencer, draw the hits in the Piano Roll on a 1/16 grid. MIDI parts follow the project tempo by themselves. The quick reference is page {pg('logicref')}."),
    (2, "pic", "A model phrase in the Piano Roll", "roll",
     f"Class 2. The chart shows an invented call, bars 1 to 4, written only on the five rows C, D, E, G and A. Each column is a beat and each row a pitch; the home note C is blue. Bar 1 climbs E G A and falls G E; bar 2 holds D, touches E and returns to D and rests; "
     f"bar 3 climbs C D E G and drops back to E; bar 4 holds D for two beats and stops. Ending on D, the 2nd degree, sounds unfinished, which is what a call should do. The four bars last 9.6 seconds. Logic labels MIDI note 60 as C3, so the C marked 72 is C4. "
     f"The melody page is page {pg('melody')}."),
    (2, "steps", "Write the melody in Logic", "Make a Software Instrument track with a soft pluck or synth|Open the Piano Roll on a 4-bar region|Click only on the rows C D E G A (C4 is MIDI 72)|Use Scale Quantize if your version has it|Write the call, copy its rhythm, change the answer",
     f"Class 2. Demonstrate on the projector. Create a 4-bar MIDI region on a Software Instrument track with a soft pluck or synth lead, double-click it to open the Piano Roll and set the grid to 1/8 or 1/16. Draw notes only on the rows for C, D, E, G and A. "
     f"If your version has Scale Quantize in the Piano Roll, it can snap notes to a scale; treat it as a safety net. Copy the call's rhythm into the answer and change one or two notes. The quick reference is page {pg('logicref')}."),
    (2, "bullets", "Shape a phrase", "Start on a beat and leave some silence|Repeat a rhythm, then change one note|Ending on D feels open; ending on C feels finished|Keep every note inside the five",
     f"Class 2. Four habits for a good phrase. Rests give the listener time to hear the idea. Repeating a rhythm and changing one note makes an answer that sounds related to the call. The degree of the last note matters: in C major pentatonic, "
     f"D, the 2nd degree, sounds open, and C, the home note, sounds finished; E and G sit between them. And every melody note stays on the five rows. The phrase plan is on page {pg('melody')}."),
    (2, "steps", "Add the bass and the pad", "Bass: one long note a bar, C in bars 1–8 and 13–16|Bass: A in bars 9–12, the turn|Pad from bar 5: C and G, then A and E in bars 9–12|Copy regions through bar 16|Keep the bass and pad softer than the melody",
     f"Class 2. Demonstrate the first bars on the projector. The bass plays only the home note: C2, MIDI 48, in bars 1 to 8 and 13 to 16, and A1, MIDI 45, in bars 9 to 12. The pad plays open fifths, two notes a fifth apart with no third, "
     f"so it fits both the major and the minor pentatonic: C and G (MIDI 60 and 67), then A and E (57 and 64) in bars 9 to 12, from bar 5 on. A Bass Player Session Player can follow the notes, if your version has it. The notes are on page {pg('scale')}."),
    (3, "pic", "Sixteen bars, 38.4 seconds", "map",
     f"Class 3. The form map. The beat, the bass and the melody play for all 16 bars; the pad joins at bar 5. The four sections are the call in bars 1 to 4, the answer in bars 5 to 8, the turn in bars 9 to 12, where the bass moves to A, "
     f"and the home phrase in bars 13 to 16, where the bass returns to C. Every bar lasts 2.4 seconds, so the sections start at 0, 9.6, 19.2 and 28.8 seconds and the piece ends at 38.4 seconds. Page {pg('form')} has the map and the times."),
    (3, "bullets", "The meaning card", "One to three sentences about your piece|A mood, a hope, a person or the music itself|Specific and kind; no private details|You choose whether to share it",
     f"Class 3. Each student writes a short meaning card on page {pg('card')}: one to three sentences saying what the piece is about or for. It can be about a mood, a hope for the new year, a person, a gathering or the music itself. "
     f"Nobody is asked to share their own background or to speak for a culture. If a student mentions a Lunar New Year custom, ask them to check it with a reliable source or someone who celebrates, and to describe it rather than generalize. "
     f"Cards stay private unless the student chooses to share. The card is a printed page, not a recording."),
    (3, "check", "What you turn in", "Bounced .mp3 or .wav, 16 bars, 38.4 seconds|Zipped .logicx project|Named: Your Name – Pentatonic Beat|Meaning card, one to three sentences|Reflection page|Rubric self-score and three questions",
     "Class 3. The submission checklist, shortened to fit the slide. Show where students hand in. The file name is Your Name, then Pentatonic Beat. Check the length before students bounce: "
     "the bounce should run all 16 bars, which is 38.4 seconds at 100 BPM, and the last note should have time to ring out."),
    (3, "rubric", "How it’s scored", "",
     "The rubric: five categories, each scored 1 to 5, for a total out of 25. Students score themselves first; the final grade is the average of their score and yours. "
     "The slide reads the 5 column of each category aloud. Hand out the rubric page so students can self-score before they present."),
    (3, "bullets", "Presentation day", "Play your piece from the top|Point out the call, answer, turn and home|Your three questions for classmates|Answer at least 2 of each classmate’s questions",
     "Class 3, presentations. Each student plays the piece and points out the four phrases, where the bass moves to A and why they chose their sounds. Students write three "
     "questions they want classmates to answer, and answer at least two of each classmate's. Sharing the meaning card is optional: a student may read it, show it or keep it private."),
    (3, "closer", "One last thing…", "Five notes.|One home.|Come back to it.|Say what it means to you.",
     "Close with a listening day: play a piece and ask the class where the turn was and whether the last note felt finished. Then return to the opening: the music was about something. "
     "Ask a few students what they would like a listener to feel at the end. No audio is included in this resource; the music is the students' own."),
]
SL = {}
for _i, _s in enumerate(SLIDES, start=1):
    SL.setdefault(_s[0], [_i, _i])[1] = _i


def sl(c):
    return SL[c][0], SL[c][1]


PACING = [
    {"n": 1, "owner": "Hear the idea, learn the five notes, build the beat and work out the seconds.",
     "do": f"Slides {sl(1)[0]}–{sl(1)[1]}: the five-note think-and-share, the project, the three classes, a short and accurate note on Lunar New Year, the pentatonic ladder, the beat grid, beats and seconds and the Logic steps. "
           "Hand out the beat and scale pages. Before they leave, students have a looping beat at 100 BPM and have named their five notes.",
     "slides": sl(1), "pages": ["beat", "scale", "proj1", "proj2", "proj3", "vocab"],
     "deck": "Five notes · the beat · seconds"},
    {"n": 2, "owner": "Write the melody, then add the bass and the pad.",
     "do": f"Slides {sl(2)[0]}–{sl(2)[1]}: the model phrase, writing the melody in the Piano Roll, shaping a phrase, and the bass and pad. Walk the room with one question: "
           "which of your five notes does your phrase end on, and does it sound finished?",
     "slides": sl(2), "pages": ["scale", "melody", "present"], "deck": "Melody · bass and pad"},
    {"n": 3, "owner": "Layer the form, check the time, write the meaning card, bounce, present and reflect.",
     "do": f"Slides {sl(3)[0]}–{sl(3)[1]}: the form map, the meaning card, what to turn in, the rubric, presentation day and the wrap-up. Students layer the 16 bars, check the section times, write the card, bounce and present.",
     "slides": sl(3), "pages": ["form", "card", "rubric", "present", "reflect"], "deck": "Form · meaning card · presentations"},
]
PACING_EXTRA = (
    '<div class="cols" style="margin-top:4pt;gap:14pt"><div class="box acc-b"><span class="k">The one thing to do on Class 1</span>'
    '<p style="margin:0;font-size:10.6pt">Make sure every student leaves with a looping beat at 100 BPM and a written list of their five notes, C D E G A, so that Class 2 '
    'is all melody and bass. Play the beat through and ask which step the snare is on.</p></div>'
    '<div class="box"><span class="k">With two or four periods</span><p style="margin:0;font-size:10.6pt"><b>Two classes:</b> Class 1 is the five notes, the beat and the call; '
    'Class 2 is the other three phrases, the bass, the pad, the meaning card and short presentations. <b>Four classes:</b> keep Classes 1 and 2, then spend Class 3 on the form and the meaning card, and '
    'Class 4 on the mix, presentations and reflection.</p></div></div>')
PACING_SIZE = 10.6
TN2_SIZE = 9.6

SHOTS1 = [("pacing", "Pacing guide", "3 class periods, slide by slide"), ("beat", "The beat", "16 steps, in seconds"), ("scale", "Five notes", "two scales, one ladder"),
          ("melody", "The melody", "a model phrase and a plan"), ("form", "Form map", "16 bars, 38.4 seconds"), ("card", "Meaning card", "a few sentences")]     # 120 dpi page shots: the cover mockup and thumbnails 2 and 3
SHOTS2 = [1, 5, 6, 10, 12, 15]
SHOTS3 = [("tn1", "Teacher notes"), ("example", "Worked example"), ("rubric", "Rubric"), ("card", "Meaning card"), ("form", "Form map"), ("melody", "The melody")]     # 80 dpi page shots for thumbnail 4
PREVIEW_PICKS = ["pacing", "beat", "scale", "melody"]

COVER_A = "A Lunar New Year Logic Pro project"
COVER_C = "Logic Pro · pentatonic melody · modern beat"
PDF_COVER = dict(a=24, b=64, c=17, art=6.2)
SQ_COVER = dict(a=32, b=136, c=24, art=500, gap=18)
SQ_B_LINES = ["Pentatonic", "Beat"]
SQ_SUB = "3 class periods · five notes · modern beat"
SQ_HEADS = {1: ("Ready to teach Monday", 76, "Pacing, beat and scale pages and the /25 rubric in one PDF", 28),
            2: ("How it works", 80, "Three steps from a beat to a finished piece", 28),
            3: ("Everything inside", 72, f"Teacher notes, rubric, worked example and a {len(SLIDES)}-slide deck", 28)}
SQ_BANDS = {1: "100 BPM <em>·</em> 16 bars <em>·</em> 38.4 seconds",
            2: "Beat <em>·</em> five notes <em>·</em> melody",
            3: f"{len(PLAN)} pages <em>·</em> US Letter PDF <em>·</em> no audio included"}

# ================================================================ small page helpers
CSS_CC = ("<style>table.cc td { text-align: center; padding: 2pt 3pt; font-size: 9.4pt; line-height: 1.15; } table.cc th { text-align: center; font-size: 9pt; } "
          "table.cc td.l { text-align: left; } table.cc tr.hi td { background: #e3eef8; }</style>")


def P_(text, size=10.2, mb=3, extra=""):
    return f'<p style="margin:0 0 {mb}pt;font-size:{size}pt;line-height:1.36;{extra}">{text}</p>'


def blank_fl(parts):
    """A fill-in line: parts is a list of ('b', text) labels and ('s', width or None) blanks."""
    out = []
    for kind, v in parts:
        if kind == "b":
            out.append(f"<b>{v}</b>")
        else:
            out.append(f'<span style="flex:0 0 {v}"></span>' if v else "<span></span>")
    return f'<div class="fl" style="margin:3pt 0 3pt;font-size:10pt">{"".join(out)}</div>'


def checks(items, size=9.8, mb=2):
    return "".join(D.chk(c, 11, f"font-size:{size}pt;line-height:1.28;margin-bottom:{mb}pt") for c in items)



# ================================================================ the teacher pages
def howto_page(n, wm=False):
    parts = [("Teacher pages", "howto", "example", "How to use, overview, context, setup, pacing, teacher notes, Logic quick reference, worked example"),
             ("Student pages", "beat", "reflect", "Beat, five notes, melody, form map, meaning card, "
              "project sheet (3 pages), rubric, vocabulary, feedback planner, reflection page"),
             ("Intro deck (separate file)", None, None, f"{len(SLIDES)} slides, .pptx + PDF, speaker notes on every slide")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{('pages ' + str(D.IX(f)) + '–' + str(D.IX(l))) if f else 'deck'}</td>"
                  f"<td>{u}</td></tr>" for a, f, l, u in parts)
    inner = (f'<div class="cols"><div>'
             f'{D.H2("What this is", True)}'
             f'<p style="font-size:11.4pt;line-height:1.42">A {CLASSES}-class-period Logic Pro project for high school music technology. Every '
             f'student builds a piece at 100 BPM: a modern beat programmed on sixteen-note steps, a bass and a pad of open fifths, and a melody they write using only the five notes C D E G A. '
             f'The melody has four 4-bar phrases, a call, an answer, a turn where the bass moves to A and the same five notes sound like A minor pentatonic, and a home phrase. '
             f'They bounce 16 bars, 38.4 seconds, and write a short meaning card. Lunar New Year is the season; it is an original Hudson Beat project.</p>'
             f'{D.H2("Quick start")}<ol>'
             f'<li style="margin-bottom:3pt">Read the pacing guide (page {D.IX("pacing")}) and the teacher notes (pages {D.IX("tn1")}–{D.IX("tn2")}).</li>'
             f'<li style="margin-bottom:3pt">Read the context page (page {D.IX("context")}), the setup page (page {D.IX("setup")}) and the worked example (page {D.IX("example")}).</li>'
             f'<li style="margin-bottom:3pt">Look at the beat, scale, melody, form and card pages (pages {D.IX("beat")}–{D.IX("card")}).</li>'
             f'<li style="margin-bottom:3pt">Print the student pages (pages {D.IX("beat")}–{D.IX("reflect")}), one set per student.</li>'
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
             f'<li><b>Pace:</b> Class 1 the beat and the five notes; Class 2 the melody, bass and pad; Class 3 the form, the meaning card and presentations (page {D.IX("pacing")}, which also shows two and four periods).</li>'
             f'<li><b>Season:</b> Lunar New Year falls in late January or February and its date changes every year; the project works any time (page {D.IX("context")}).</li>'
             f'<li><b>Grading:</b> the rubric, /{RUBRIC_TOTAL}, the average of the student’s and your score (page {D.IX("rubric")}).</li></ul>'
             f'<div class="box" style="margin-top:6pt"><span class="k">In one sentence</span><p style="margin:0;font-size:12pt">Students learn that '
             f'a tempo is a number of seconds in disguise, that five well-chosen notes are enough for a tune, and that the same five notes can sound like two different scales when the bass moves.</p></div>'
             f'</div></div>')
    return D.page("How to use this resource", "START HERE", "Teacher", inner, n, key="howto")


def overview_page(n, wm=False):
    inner = (f'<div class="cols"><div>'
             f'<div class="box inv" style="margin-bottom:6pt"><span class="k">The project in one line</span><p style="margin:0;font-size:12pt">'
             f'<b>{TITLE}</b> · A pentatonic melody project · Logic Pro<br>A modern beat at 100 BPM, five notes, four phrases, 16 bars and a meaning card.</p></div>'
             f'{D.H2("What students make")}'
             f'<p style="font-size:11.2pt;line-height:1.42">A 38.4-second piece. A kick, snare and hi-hat play a 16-step beat; a bass plays the home note, C and then A in bars 9 to 12; a pad of open fifths joins at bar 5; '
             f'and a melody the student writes uses only the five notes C D E G A. '
             f'The form is four 4-bar phrases: call, answer, turn and home. '
             f'Students hand in a bounced file and the zipped .logicx project, plus the meaning card and a reflection, then play the piece and take questions.</p>'
             f'{D.H2("What this project reinforces")}<p style="font-size:11.2pt;line-height:1.42">{TN_REINFORCES}</p>'
             f'{D.H2("Standards")}<p style="font-size:11.4pt">Supports the National Core Arts Standards for Music (Music Technology, high school): generating '
             f'and developing ideas (MU:Cr2.1), refining work (MU:Cr3.1), presenting work (MU:Pr6.1) and connecting music to personal experience (MU:Cn10.0).</p>'
             f'</div><div>'
             f'{D.H2("Goals", True)}<ul>' + "".join(f"<li style='font-size:11.2pt;line-height:1.4'>{g}</li>" for g in GOALS) + '</ul>'
             f'{D.H2("About the season and the music")}<div class="box acc-b" style="padding:5pt 9pt"><p style="margin:0;font-size:9.4pt;line-height:1.3">{D.fill(THEME)}</p></div>'
             f'<div class="box" style="margin-top:6pt;padding:5pt 9pt"><span class="k">At a glance</span><p style="margin:0;font-size:10.2pt;line-height:1.38"><b>Grades</b> {GRADES_TEXT}, music technology or music production · '
             f'<b>Length</b> {CLASSES} class periods (two and four also shown) · <b>Software</b> Logic Pro · <b>You supply</b> Macs with Logic Pro and headphones; a MIDI keyboard is optional · '
             f'<b>Assessment</b> rubric, 5 categories scored 1–5, /{RUBRIC_TOTAL} (page {D.IX("rubric")})</p></div>'
             f'</div></div>')
    return D.page("Project overview", "OVERVIEW", "Pentatonic Beat project", inner, n, key="overview")


def context_page(n, wm=False):
    li = lambda t: f"<li style='font-size:11.6pt;line-height:1.42;margin-bottom:6pt'>{t}</li>"
    inner = (f'<div class="cols"><div>'
             f'{D.H2("About Lunar New Year", True)}<ul>'
             + li("Lunar New Year marks the start of a new year in lunar calendars. It is celebrated by many communities in many cultures and countries: for example as Chinese New Year or the Spring Festival, as Tết in Vietnam and as Seollal in Korea, and by families and communities around the world.")
             + li("The date follows a lunar calendar, so it changes every year and falls in late January or February. Check a current calendar for the year you are teaching.")
             + li("Customs, foods, greetings and calendars differ between countries, regions and families. For many families it is a time to gather and to mark a fresh start.")
             + li("This kit does not teach customs. It is a music project for the season: the cover shows a paper lantern and a laptop, and the pages use no characters, costumes or stereotypes.")
             + f'</ul>{D.H2("Talking about it respectfully")}<div class="box acc-b" style="padding:5pt 9pt"><ul style="margin:0">'
             + li("Say ‘many cultures and countries’ and use the names communities use for themselves.")
             + li("Invite students to share what they know, and never ask a student to speak for a culture or to share their own background.")
             + li("If a student shares a custom, thank them and let them say it in their own words. If you are unsure of a fact, check a reliable source before you teach it.")
             + f'</ul></div></div><div>'
             f'{D.H2("About five-note scales", True)}<ul>'
             + li("A pentatonic scale has five notes to the octave (penta means five).")
             + li("<b>Major pentatonic</b> from C: C D E G A, which are degrees 1, 2, 3, 5 and 6. It is the C major scale without its 4th and 7th, F and B.")
             + li("<b>Minor pentatonic</b> from A: A C D E G, which are degrees 1, b3, 4, 5 and b7. It has the same five notes as C major pentatonic, with A as the home note.")
             + li("The gaps between neighboring notes are 2 or 3 semitones, never 1, so no two notes of either scale clash by a semitone. The five black keys of a piano are another pentatonic set.")
             + f'</ul><div class="box" style="margin-top:4pt;padding:5pt 9pt"><span class="k">Five notes, many traditions</span>'
             f'<p style="margin:0;font-size:11pt;line-height:1.4">Five-note scales are found in music traditions all over the world, in folk, religious and popular music, each with its own tunings, instruments, ornaments and ways of using the notes. '
             f'No single culture owns a scale, and writing a melody on five notes in Logic does not recreate any one tradition’s music. The project teaches the scale as music theory; '
             f'a student who wants to learn how a particular tradition uses its scales can start with a recording and a source from that tradition.</p></div>'
             f'<div class="box" style="margin-top:6pt;padding:5pt 9pt"><span class="k">Facts used in this kit</span>'
             f'<p style="margin:0;font-size:11pt;line-height:1.4">Lunar New Year is celebrated in many countries and cultures; its date changes each year and falls in late January or February; Tết is the Vietnamese New Year and Seollal the Korean one. '
             f'C major pentatonic is C D E G A; A minor pentatonic is A C D E G.</p></div></div></div>')
    return D.page("Context · Lunar New Year and five-note scales", "CONTEXT", "Teacher", inner, n, key="context")


def setup_page(n, wm=False):
    inner = (f'<style>.sb p, .sb li {{ font-size: 10.6pt; line-height: 1.38; margin-bottom: 4pt; }}</style><div class="cols"><div class="big sb">'
             f'{D.H2("You need", True)}<ul>'
             f'<li><b>A Mac with Logic Pro</b> for each student and <b>headphones</b> for everyone. A MIDI keyboard helps but is not needed: the beat and the notes are drawn in the Step Sequencer and the Piano Roll.</li>'
             f'<li><b>Logic’s own sounds:</b> a kick, a snare and a closed hi-hat (in Drum Machine Designer or a Drum Kit Designer kit), a soft pluck or synth for the melody, a bass and a soft pad. Nobody needs to read notation.</li>'
             f'<li><b>Software instruments only.</b> MIDI parts follow the project tempo on their own, so this project uses no recorded audio.</li>'
             f'<li><b>A place to hand in</b> the .mp3 or .wav files, the zipped .logicx and the reflection.</li>'
             f'<li><b>Printed student pages</b>, one set each (pages {D.IX("beat")}–{D.IX("reflect")}), and a few spare meaning cards (page {D.IX("card")}).</li></ul>'
             f'{D.H2("Before Class 1")}'
             + "".join(D.chk(c, 13, "font-size:10.6pt;margin-bottom:5pt") for c in [
                 f"Read the beat and scale pages (pages {D.IX('beat')} and {D.IX('scale')}) so you can answer ‘how long is a step?’ and ‘which five notes?’",
                 f"Open Logic and find the Step Sequencer, the Piano Roll and the bass and pad instruments (see page {D.IX('logicref')}).",
                 f"Check which controls your version shows: the Step Sequencer, Scale Quantize and Drummer.",
                 f"Read the context page (page {D.IX('context')}) and the worked example (page {D.IX('example')})."]) +
             f'</div><div class="big sb">'
             f'{D.H2("What to watch", True)}'
             f'<p style="font-size:10.4pt">Watch for kick or snare on the wrong steps, melody notes that are not C, D, E, G or A, a bass that is not on the home note, a piece that is not 38.4 seconds long, and a mix that clips. {TN_NOTE}</p>'
             f'<div class="box acc-b" style="margin-top:2pt"><span class="k">The season and the card</span><p style="margin:0;font-size:10.2pt;line-height:1.38">{D.fill(THEME_NOTE)}</p></div>'
             f'{D.H2("Original music only")}'
             f'<div class="box"><p style="margin:0;font-size:10.2pt;line-height:1.38">{VOICE_NOTE}</p></div>'
             f'<div class="box" style="margin-top:6pt"><span class="k">Kind and private</span><p style="margin:0;font-size:10.2pt;line-height:1.38">Some students may not want to write about a holiday or a person. '
             f'Offer a mood, the music itself or the class as the subject of the card, and let any student write about a fresh start instead. Read the cards before anything is shared. Keep headphone volume at a comfortable level.</p></div>'
             f'</div></div>')
    return D.page("Setup and what to watch", "SETUP", "Teacher", inner, n, key="setup")


# ================================================================ the student pages
def beat_rows():
    rows = []
    for bpm in TEMPOS:
        cls = ' class="hi"' if bpm == BPM else ""
        rows.append(f"<tr{cls}><td><b>{bpm}</b></td><td>{dec(spb_at(bpm), 3)}</td><td>{fmt(float(step_s(bpm)) * 1000)}</td><td>{dec(bar_len(bpm), 3)}</td><td>{fmt(TOTAL_BARS * bar_len(bpm))}</td></tr>")
    return "".join(rows)


def beat_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 1: build the beat. A bar of 4/4 has 16 sixteenth-note steps, four to a beat. Put the kick on steps 1, 7 and 11, the snare on steps 5 and 13, and the hi-hat on every odd step. '
                'That gives 13 hits in a bar. Loop it at 100 BPM and make the kick and snare louder than the hi-hat.', 10.2, 3) +
             fig(beat_body("beat page", 1500), 100, 4) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.35"><span class="k">The beat at four tempos (seconds; this project: 100 BPM, shaded)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>BPM</th><th>Beat (s)</th><th>Step (ms)</th><th>Bar (s)</th><th>16 bars (s)</th></tr>{beat_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">The step is a quarter of a beat. It gets shorter as the tempo rises.</p></div>'
             f'<div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">The formulas</span>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32"><b>Beat</b> = 60 ÷ BPM s</p>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32"><b>Step</b> = beat ÷ 4</p>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32"><b>Bar</b> = 4 beats = 240 ÷ BPM s</p>'
             f'<p style="margin:0;font-size:9.4pt;line-height:1.32"><b>16 bars</b> = 16 × bar</p></div></div>'
             f'<div class="box" style="margin-top:5pt;padding:5pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 2pt;font-size:9.8pt;line-height:1.34">'
             f'1. How long is one beat at 90 BPM? &nbsp; 2. How long is it from the kick on step 7 to the snare on step 13 at 100 BPM? &nbsp; 3. How many drum hits are in one bar?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 0.667 s (60 ÷ 90). 2. 0.9 s (6 steps × 0.15 s). 3. 13 hits (3 kick + 2 snare + 8 hi-hat).</p></div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:4pt 9pt"><span class="k">My beat</span>'
             + blank_fl([("b", "Kick sound I chose:"), ("s", "2.4in"), ("b", "Snare sound:"), ("s", None)])
             + blank_fl([("b", "Hi-hat sound:"), ("s", "2.4in"), ("b", "Tempo:"), ("s", "0.8in"), ("b", "BPM")]) + '</div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Check my beat</span>'
             + checks(["The kick is on steps 1, 7 and 11, the snare on 5 and 13, and the hi-hat on every odd step.", "The kick and snare are louder than the hi-hat.",
                       "I can say how long one step lasts at 100 BPM, in milliseconds."]) + '</div>')
    return D.page("Beat page · a modern beat on sixteen steps", "STUDENT", "Class 1", inner, n, wm, name=True, key="beat")


def scale_rows():
    rows = []
    for home, kind, label, degs in (("C", "maj", "C major pentatonic", MAJ_DEG), ("A", "min", "A minor pentatonic", MIN_DEG)):
        offs = MAJ_PENT if kind == "maj" else MIN_PENT
        notes = pent_names(home, kind)
        gaps = [b - a for a, b in zip(offs, list(offs[1:]) + [12])]
        base = 72 if home == "C" else 69
        midi = [base + o for o in offs]
        rows.append(f"<tr><td class='l'><b>{label}</b></td><td>{' '.join(notes)}</td><td>{' '.join(degs)}</td><td>{' '.join(str(g) for g in gaps)}</td><td>{' '.join(str(m) for m in midi)}</td></tr>")
    return "".join(rows)


def under_rows():
    rows = []
    for home, bars in (("C", "1–8, 13–16"), ("A", "9–12")):
        lo, hi = PAD[home]
        rows.append(f"<tr><td><b>{home}</b></td><td>{bars}</td><td>{note_label(BASS[home])} {BASS[home]}</td><td>{note_label(lo)} {lo} + {note_label(hi)} {hi}</td></tr>")
    return "".join(rows)


def scale_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 2: choose your five notes. A pentatonic scale has five notes to the octave. From C they are C D E G A (degrees 1 2 3 5 6); from A they are A C D E G (degrees 1 b3 4 5 b7). '
                'They are the same five keys, so the bass decides which one is home. The gaps are 2 or 3 semitones, never 1, so no two notes clash. Use only these notes in your melody.', 10.0, 3) +
             fig(scale_body("scale page", 1500), 100, 3) +
             f'<span class="k">The two scales, note by note (MIDI numbers; Logic labels 60 as C3)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Scale</th><th>Notes</th><th>Degrees</th><th>Gaps (semitones)</th><th>MIDI</th></tr>{scale_rows()}</table>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div style="flex:1.5"><span class="k">Under the melody: the bass and a pad of open fifths</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Home</th><th>Bars</th><th>Bass (MIDI)</th><th>Pad from bar 5 (MIDI)</th></tr>{under_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Step 4: add the bass and pad. A fifth is 7 semitones; with no third in the pad, both scales fit.</p></div>'
             f'<div class="box acc-b" style="padding:4pt 9pt;flex:1"><span class="k">Keep the melody in front</span><p style="margin:0;font-size:9.2pt;line-height:1.3">The bass sits below MIDI 49 and the pad at 57 to 67. '
             f'Keep both softer than the melody and the kick.</p></div></div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 1pt;font-size:9.6pt;line-height:1.32">'
             f'1. Spell the major pentatonic that starts on G. 2. Spell the minor pentatonic that starts on E. 3. Which major pentatonic uses the same five notes as E minor pentatonic?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. G A B D E. 2. E G A B D. 3. G major pentatonic (G A B D E).</p></div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:4pt 9pt"><span class="k">My sounds</span>'
             + blank_fl([("b", "Melody sound:"), ("s", "2.2in"), ("b", "Bass sound:"), ("s", None)])
             + blank_fl([("b", "Pad sound:"), ("s", None)]) + '</div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Check my notes</span>'
             + checks(["I can name my five notes, C D E G A, and their degrees.", "My bass plays the home note, C in bars 1 to 8 and 13 to 16 and A in bars 9 to 12.",
                       "My pad plays C and G, then A and E, from bar 5."], 9.4, 1) + '</div>')
    return D.page("Scale page · five notes and the notes under them", "STUDENT", "Classes 1–2", inner, n, wm, name=True, key="scale")


def phrase_rows():
    ends = {"CALL": "D or E (open)", "ANSWER": "C (finished)", "TURN": "E or A", "HOME": "C, held 2 beats or more"}
    return "".join(f"<tr><td class='l'><b>{nm}</b></td><td>{a}–{z}</td><td>{home}</td><td class='l'>{job}</td><td class='l'>{ends[nm]}</td></tr>" for nm, a, z, home, job in SECTIONS)


def melody_grid():
    names = ["A", "G", "E", "D", "C"]
    head = "<tr><th style='width:0.45in'></th>" + "".join(f"<th style='padding:1pt 0;font-size:8pt;border-left:{'1.8pt solid #000' if i % 4 == 0 else '0.5pt solid #999'}'>{i + 1}</th>" for i in range(16)) + "</tr>"
    rows = ""
    for nm in names:
        cells = "".join(f"<td style='height:22pt;padding:0;border-left:{'1.8pt solid #000' if i % 4 == 0 else '0.5pt solid #999'}'></td>" for i in range(16))
        rows += f"<tr><td style='text-align:center;font-family:Oswald;font-weight:700;font-size:10pt;padding:0'>{nm}</td>{cells}</tr>"
    return f'<table class="t" style="margin-top:1pt;table-layout:fixed;width:100%">{head}{rows}</table>'


def melody_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 3: write the melody. Write four 4-bar phrases using only C, D, E, G and A: a call, an answer, a turn and a home phrase. The chart shows a model call, invented for this kit. '
                'Each column is a beat and each row a pitch; the home note C is blue. Do not copy it: write your own.', 10.0, 3) +
             fig(roll_body("roll page", 1500), 100, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.5"><span class="k">The four phrases</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Phrase</th><th>Bars</th><th>Home</th><th>Its job</th><th>Try ending on</th></tr>{phrase_rows()}</table></div>'
             f'<div class="box acc-b" style="padding:4pt 9pt;flex:1"><span class="k">A good phrase</span><ul style="margin:0">'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:1pt">Start on a beat; leave some silence.</li>'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:1pt">Repeat a rhythm, then change one note.</li>'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:0">Mix steps with a leap or two.</li></ul></div></div>'
             f'<span class="k" style="margin-top:4pt">My call, bars 1 to 4: one square is a beat; fill the squares a note lasts</span>' + melody_grid() +
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:4pt"><div class="box" style="padding:4pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 1pt;font-size:9.2pt;line-height:1.28">'
             f'1. How many notes are in bar 1 of the model? 2. Which note ends it, and what degree is it? 3. How long do the four bars last?</p>'
             f'<p class="small" style="margin:0;font-size:8.4pt">Answers: 1. 5 notes (E G A G E). 2. D, degree 2. 3. 9.6 s (4 × 2.4).</p></div>'
             f'<div class="box" style="padding:4pt 9pt"><span class="k">Check my melody</span>'
             + checks(["Every note is C, D, E, G or A.", "Each phrase is four bars and the last ends on C.", "My answer reuses the rhythm of my call."], 9.2, 1) + '</div></div>')
    return D.page("Melody page · four phrases on five notes", "STUDENT", "Class 2", inner, n, wm, name=True, key="melody")


def what_plays(a, z):
    parts = [ln.title() for ln, blocks in LANES if any(x <= a and z <= y for x, y in blocks)]
    return ", ".join(parts)


def form_rows():
    rows = []
    for nm, a, z, home, job in SECTIONS:
        s0, s1 = bar_start(a), bar_start(z + 1)
        rows.append(f"<tr><td class='l'><b>{nm.title()}</b></td><td>{a}–{z}</td><td>{home}</td><td>{fmt(s0)} to {fmt(s1)}</td><td class='l'>{what_plays(a, z)}</td></tr>")
    return "".join(rows)


def form_page(n, wm=False):
    mine = "".join("<tr><td style='height:20pt'></td><td></td><td></td><td></td></tr>" for _ in range(4))
    inner = (CSS_CC +
             P_(f'Steps 5 and 6: layer the form and check the time. The beat, the bass and the melody play for all 16 bars; the pad joins at bar 5. '
                f'16 bars = 64 beats = 16 × 2.4 = 38.4 seconds. Check the section starts in Logic before you bounce.', 10.2, 3) +
             f'<div style="margin:0 auto 3pt;width:94%">{D.body_svg(map_body(1600, "map page"))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.6"><span class="k">Where each section starts and ends</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Section</th><th>Bars</th><th>Home</th><th>Seconds</th><th>What plays</th></tr>{form_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Start of bar b = (b − 1) × 2.4 s. Bar 5 starts at 9.6 s, bar 9 at 19.2 s and bar 13 at 28.8 s.</p></div>'
             f'<div class="box" style="padding:4pt 9pt;flex:1"><span class="k">Try it (answers below)</span><p style="margin:0 0 1pt;font-size:9.4pt;line-height:1.3">1. When does the turn start? 2. How long do bars 9 to 12 last? 3. How many beats are in the whole piece?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 19.2 s (the start of bar 9). 2. 9.6 s (4 × 2.4). 3. 64 beats (16 bars × 4).</p></div></div>'
             f'<span class="k" style="margin-top:5pt">My form (my melody sound: ____________)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:22%">Phrase</th><th>Bars</th><th>It ends on</th><th>Starts at (s)</th></tr>{mine}</table>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">Mix</span>'
             + checks(["I can hear the melody clearly in every section, and the bass is under control.", "The master’s peaks stay below 0 dBFS.", "The last note rings out before bar 16 ends."], 9.6) + '</div>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Bounce</span>'
             + checks(["The bounce runs bars 1–16, about 38.4 seconds.", "MP3 or WAV bounced, and the .logicx zipped.", f"Both files named {FILE_NAME}."], 9.6) + '</div></div>')
    return D.page("Form page · four phrases, 16 bars, 38.4 seconds", "STUDENT", "Class 3", inner, n, wm, name=True, key="form")


STARTERS = ["My piece sounds like ___ because ___.", "I chose ___ for the melody because ___.", "The turn in the middle makes me think of ___.", "This piece is for ___.", "I hope a listener hears ___."]


def card_page(n, wm=False):
    st = "".join(f"<li style='font-size:10.4pt;line-height:1.36;margin-bottom:2pt'>{s}</li>" for s in STARTERS)
    card = ('<div style="border:2.4pt solid #000;border-radius:14pt;padding:8pt 14pt 10pt;margin:3pt 0 5pt;background:#fff">'
            '<div style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:1.6pt solid #000;padding-bottom:3pt">'
            '<span style="font-family:Oswald;font-weight:700;font-size:15pt;letter-spacing:.06em">A MEANING CARD</span>'
            '<span style="font-family:Oswald;font-weight:500;font-size:11pt;letter-spacing:.14em;text-transform:uppercase">Pentatonic Beat</span></div>'
            + blank_fl([("b", "My piece is about or for:"), ("s", None)]) + blank_fl([("b", "A mood word:"), ("s", "2.2in"), ("b", "By:"), ("s", None)]) +
            '<div class="fl" style="margin:12pt 0 0"><span></span></div><div class="fl" style="margin:12pt 0 0"><span></span></div><div class="fl" style="margin:12pt 0 0"><span></span></div><div class="fl" style="margin:12pt 0 0"><span></span></div>'
            '<div style="margin-top:10pt;border-top:1.6pt solid #000;padding-top:3pt;font-family:Oswald;font-weight:500;font-size:9.6pt;letter-spacing:.12em;text-transform:uppercase;display:flex;justify-content:space-between">'
            '<span>100 BPM</span><span>Five notes</span><span>16 bars · 38.4 s</span></div></div>')
    inner = (CSS_CC +
             P_('Step 6, part 2: write your meaning card. Every piece of music is about something, even if it is only a mood. Say what yours is about or for, in one to three sentences: a feeling, a hope for the new year, '
                'a person, a gathering or the way the music is built.', 10.2, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">The rules</span><ul style="margin:0">'
             f'<li style="font-size:10.2pt;line-height:1.34;margin-bottom:2pt">One to three sentences, about 15 to 45 words.</li>'
             f'<li style="font-size:10.2pt;line-height:1.34;margin-bottom:2pt">Say one specific thing about the music, such as a note, a phrase or the turn.</li>'
             f'<li style="font-size:10.2pt;line-height:1.34;margin-bottom:2pt">First names or a nickname only; no last names or private details.</li>'
             f'<li style="font-size:10.2pt;line-height:1.34;margin-bottom:0">You do not have to write about your own background, and you choose whether to share it.</li></ul></div>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Sentence starters (pick one or write your own)</span><ul style="margin:0">{st}</ul></div></div>'
             f'<span class="k" style="margin-top:5pt">Draft: try your sentences here first</span>'
             + blank_fl([("b", "1."), ("s", None)]) + blank_fl([("b", "2."), ("s", None)]) + blank_fl([("b", "3."), ("s", None)]) +
             f'<span class="k" style="margin-top:6pt">The card: copy your best version (cut it out or hand it in with your bounce)</span>' + card +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box" style="padding:4pt 9pt"><span class="k">If you mention Lunar New Year</span><p style="margin:0;font-size:9.8pt;line-height:1.34">'
             f'It is celebrated by many cultures and countries, and customs differ. Describe what you know or what someone told you rather than saying what everyone does, and check any fact with a reliable source or a person who celebrates.</p></div>'
             f'<div class="box acc-b" style="padding:4pt 9pt"><span class="k">Check my card</span>'
             + checks(["It has one to three sentences.", "It says one specific thing about the music.", "It uses no last names or private details."], 9.4, 1) + '</div></div>')
    return D.page("Meaning card · a few sentences about your piece", "STUDENT", "Class 3", inner, n, wm, name=True, key="card")


# ================================================================ worked example (1 page)
def example_page(n, wm=False):
    qs = " ".join(f"{i + 1}. {q}" for i, q in enumerate(EX_QUESTIONS))
    rows = [("Beat", "Kick on steps 1, 7 and 11, snare on 5 and 13, hi-hat on every odd step, the kick and snare louder than the hi-hat; 100 BPM"),
            ("Times", "A beat is 0.6 s, a step 0.15 s, a bar 2.4 s; the phrases start at 0, 9.6, 19.2 and 28.8 s and the piece ends at 38.4 s"),
            ("Notes", "Only C D E G A (MIDI 72 74 76 79 81 for the melody; A minor from A, 69 72 74 76 79)"),
            ("Under it", "Bass C2 (48) in bars 1–8 and 13–16, A1 (45) in bars 9–12; pad C+G (60, 67) and A+E (57, 64) from bar 5")]
    srows = "".join(f"<tr><td class='l'><b>{a}</b></td><td class='l'>{b}</td></tr>" for a, b in rows)
    prow = "".join(f"<tr><td class='l'><b>{nm.title()}</b></td><td>{a}–{z}</td><td>{home}</td><td>{s}</td><td>{e}</td><td class='l'>{idea}</td></tr>" for nm, a, z, home, s, e, idea in EX_PLAN)
    inner = (CSS_CC +
             f'<p style="margin:0 0 5pt;font-size:10.4pt">An <b>invented plan on paper</b>: a student’s plan for a pentatonic piece and the card they wrote. No audio is included. Student projects will differ.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box"><span class="k">1 · A weak plan</span><p style="margin:0;font-size:10.4pt">{EX_WEAK}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.4pt">It has no tempo, notes, bars or numbers, and it copies a tune someone else made.</p></div>'
             f'<div class="box acc-b"><span class="k">2 · A clear plan</span><p style="margin:0;font-size:8.8pt;line-height:1.3">{EX_STRONG}</p></div></div>'
             f'{D.H2("3 · The settings")}'
             f'<table class="t cc" style="font-size:9.4pt"><tr><th style="width:14%">Part</th><th>The model’s choice</th></tr>{srows}</table>'
             f'{D.H2("4 · The four phrases")}'
             f'<table class="t cc" style="font-size:9.4pt"><tr><th>Phrase</th><th>Bars</th><th>Home</th><th>Starts on</th><th>Ends on</th><th>The idea</th></tr>{prow}</table>'
             f'{D.H2("5 · The student’s meaning card (invented)")}'
             f'<div style="border:2pt solid #000;border-radius:12pt;padding:8pt 14pt;margin:2pt 0 4pt"><p style="margin:0;font-size:11pt;line-height:1.4;font-family:\'Source Sans 3\';font-style:italic">{EX_CARD}</p></div>'
             f'<p style="margin:0;font-size:9.4pt;line-height:1.32">The card has three sentences, uses no names, says specific things about the music (the climb, the turn, the home note) and matches its calm mood. The student keeps it private unless they choose to share it.</p>'
             f'<p style="margin:4pt 0 0;font-size:9.4pt;line-height:1.32"><b>6 · Feedback questions (invented):</b> {qs}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.4pt;line-height:1.32"><b>7 · Why these choices:</b> in this plan, {EX_NOTE}.</p>')
    return D.page("Worked example · the plan, the card and the timings", "EXAMPLE", "Teacher", inner, n, wm, ak=True, key="example")


PAGES = {"howto": howto_page, "overview": overview_page, "context": context_page, "setup": setup_page, "example": example_page,
         "beat": beat_page, "scale": scale_page, "melody": melody_page, "form": form_page, "card": card_page}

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
    if b.endswith("& a") or re.search(r"\b[C-G] A$", b):          # the count 1 e & a, or a note name, ends in the letter a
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











# ================================================================ the checks
BADGE = {"beat": "Class 1", "scale": "Classes 1–2", "melody": "Class 2", "form": "Class 3", "card": "Class 3", "present": f"Classes {CLASSES - 1}–{CLASSES}"}
EXPECT_STEP = {"beat": {1}, "scale": {2, 4}, "melody": {3}, "form": {5, 6}, "card": {6}}
# hand-typed expectations, worked out on paper before the code
# BPM: beat (s), sixteenth step (ms), bar (s), 16 bars (s)
WANT_TEMPO = {60: ("1.000", "250", "4.000", "64"), 80: ("0.750", "187.5", "3.000", "48"), 100: ("0.600", "150", "2.400", "38.4"), 120: ("0.500", "125", "2.000", "32")}
WANT_MAP = [("CALL", 1, 4, "C", "0", "9.6"), ("ANSWER", 5, 8, "C", "9.6", "9.6"), ("TURN", 9, 12, "A", "19.2", "9.6"), ("HOME", 13, 16, "C", "28.8", "9.6")]    # name, bars, home, start (s), length (s)
WANT_PENT = {("C", "maj"): "C D E G A", ("A", "min"): "A C D E G", ("G", "maj"): "G A B D E", ("E", "min"): "E G A B D", ("F", "maj"): "F G A C D", ("D", "min"): "D F G A C"}
NEGATIONS = ("not", "no ", "never", "nor ", "n’t", "without", "none")
BAD_PHRASES = ["Chinese scale", "Asian scale", "oriental", "exotic", "mystical", "mysterious East", "ancient Chinese", "the Chinese pentatonic", "Chinese pentatonic scale"]


def svg_count(svg, cls):
    return len(re.findall(rf'class="{cls}"', svg))


def verify_content():
    errs = []
    counts = dict(goals=(GOALS, 4), vocab=(VOCAB, 8), reqs=(REQS, 7), steps=(STEPS, 7), tips=(TIPS, 4), check=(CHECK, 6),
                  rubric=(RUBRIC, 5), struggles=(STRUGGLES, 4), resources=(RESOURCES, 5), slides=(SLIDES, 20), plan=(PLAN, 23),
                  logic=(LOGIC_REF, 9), sections=(SECTIONS, 4), steps_names=(STEP_NAMES, 7), starters=(STARTERS, 5), lanes=(LANES, 4))
    for nm, (lst, nexp) in counts.items():
        if len(lst) != nexp:
            errs.append(f"{nm}: {len(lst)} items, expected {nexp}")
    if RUBRIC_TOTAL != 25 or LEVELS != [1, 2, 3, 4, 5] or len(RUBRIC_SHORT) != 5 or len(RUBRIC) * max(LEVELS) != RUBRIC_TOTAL:
        errs.append("rubric is /25, levels 1-5")
    if FILE_NAME not in CHECK[2]:
        errs.append("file name format must be on the checklist")
    # ---- the beat grid
    if KICK != [0, 6, 10] or SNARE != [4, 12] or HAT != [0, 2, 4, 6, 8, 10, 12, 14] or BAR_STEPS != 16:
        errs.append("beat: kick on steps 1, 7, 11; snare on 5 and 13; hi-hat on every odd step of 16 (0-based 0 6 10 / 4 12 / 0 2 ... 14)")
    if set(KICK) & set(SNARE) or HITS != 13 or len(KICK) + len(SNARE) + len(HAT) != 3 + 2 + 8:
        errs.append("beat: kick and snare never share a step; 13 hits a bar")
    if [COUNTS16[s] for s in KICK] != ["1", "&", "&"]:
        errs.append("beat: the kick falls on the counts 1, 2 & and 3 &")
    if [s // 4 + 1 for s in SNARE] != [2, 4] or any(s % 4 for s in SNARE):
        errs.append("beat: the snare is on beats 2 and 4")
    if [s // 4 + 1 for s in KICK] != [1, 2, 3] or [s % 4 for s in KICK] != [0, 2, 2]:
        errs.append("beat: kick on beat 1, the 'and' of 2 and the 'and' of 3")
    if COUNTS16 != ["1", "e", "&", "a"] * 4:
        errs.append("sixteenth-note counting")
    # ---- the tempo table and the form: exact fractions, an independent float method and hand-typed values
    for bpm in TEMPOS:
        beat = 60 / bpm
        got = (dec(spb_at(bpm), 3), fmt(float(step_s(bpm)) * 1000), dec(bar_len(bpm), 3), fmt(TOTAL_BARS * bar_len(bpm)))
        flo = (dec(beat, 3), fmt(round(beat / 4 * 1000, 4)), dec(240 / bpm, 3), fmt(round(16 * 240 / bpm, 4)))
        if got != WANT_TEMPO[bpm] or flo != WANT_TEMPO[bpm]:
            errs.append(f"timing at {bpm} BPM: {got}, hand-typed {WANT_TEMPO[bpm]}")
    if BPM != 100 or TOTAL_BARS != 16 or beats_total() != 64:
        errs.append("the piece is 100 BPM, 16 bars, 64 beats")
    if [(n_, a, z, h) for n_, a, z, h, _ in SECTIONS] != [(n_, a, z, h) for n_, a, z, h, _, _ in WANT_MAP]:
        errs.append("form: CALL 1-4 (C), ANSWER 5-8 (C), TURN 9-12 (A), HOME 13-16 (C)")
    if [home_of_bar(b) for b in (1, 4, 5, 8, 9, 12, 13, 16)] != ["C", "C", "C", "C", "A", "A", "C", "C"]:
        errs.append("home note by bar")
    for nm, a, z, home, st, ln in WANT_MAP:
        if fmt(bar_start(a)) != st or fmt(sec_len(a, z)) != ln or fmt(span_s(a, z + 1)) != ln:
            errs.append(f"section {nm}: starts {fmt(bar_start(a))} s, lasts {fmt(sec_len(a, z))} s; hand-typed {st} and {ln}")
    if abs(float(piece_len()) - 16 * 240 / 100) > 1e-9 or fmt(piece_len()) != "38.4" or piece_len() != F(192, 5):
        errs.append("the piece: 16 bars = 64 beats = 16 x 2.4 = 38.4 seconds")
    if dec(spb_at(90), 3) != "0.667" or fmt(6 * float(step_s(100))) != "0.9" or HITS != 13:
        errs.append("the beat page 'Try it' answers")
    if fmt(span_s(9, 13)) != "9.6" or fmt(bar_start(9)) != "19.2" or beats_total() != 64:
        errs.append("the form page 'Try it' answers")
    if fmt(bar_len(100) * 4) != "9.6":
        errs.append("the melody page 'Try it' answer: four bars last 9.6 s")
    # ---- the pentatonic scales
    maj_scale, min_scale = (0, 2, 4, 5, 7, 9, 11), (0, 2, 3, 5, 7, 8, 10)         # major and natural minor semitone patterns
    if MAJ_PENT != tuple(maj_scale[i] for i in (0, 1, 2, 4, 5)) or MIN_PENT != tuple(min_scale[i] for i in (0, 2, 3, 4, 6)):
        errs.append("pentatonic patterns: major = degrees 1 2 3 5 6 of the major scale, minor = degrees 1 b3 4 5 b7 of natural minor")
    maj_gaps = [b - a for a, b in zip(MAJ_PENT, list(MAJ_PENT[1:]) + [12])]
    min_gaps = [b - a for a, b in zip(MIN_PENT, list(MIN_PENT[1:]) + [12])]
    if maj_gaps != [2, 2, 3, 2, 3] or min_gaps != [3, 2, 2, 3, 2] or min_gaps != maj_gaps[4:] + maj_gaps[:4]:
        errs.append(f"pentatonic gaps: {maj_gaps} and {min_gaps}")
    if MAJ_DEG != ["1", "2", "3", "5", "6"] or MIN_DEG != ["1", "b3", "4", "5", "b7"]:
        errs.append("pentatonic degree labels")
    for (home, kind), want in WANT_PENT.items():
        got = " ".join(pent_names(home, kind))
        if got != want:
            errs.append(f"spelling of {home} {kind} pentatonic: {got}, expected {want}")
        if any("#" in x for x in got.split()):
            errs.append(f"{home} {kind}: this kit uses natural-letter scales only")
    if C_SET != A_SET or C_SET != {0, 2, 4, 7, 9}:
        errs.append("C major pentatonic and A minor pentatonic share the pitch classes C D E G A")
    for st in (C_SET, set(pent_pcs(7, "maj")), set(pent_pcs(4, "min"))):
        for a in st:
            for b in st:
                if a != b and min((a - b) % 12, (b - a) % 12) < 2:
                    errs.append("a pentatonic scale must have no two notes a semitone apart")
    if set(pent_pcs(4, "min")) != set(pent_pcs(7, "maj")):
        errs.append("E minor pentatonic has the same notes as G major pentatonic")
    maj_midi = [72 + o for o in MAJ_PENT]
    min_midi = [69 + o for o in MIN_PENT]
    if maj_midi != [72, 74, 76, 79, 81] or min_midi != [69, 72, 74, 76, 79]:
        errs.append("scale MIDI numbers")
    if [pc_name(m) for m in maj_midi] != ["C", "D", "E", "G", "A"] or [pc_name(m) for m in min_midi] != ["A", "C", "D", "E", "G"]:
        errs.append("scale MIDI numbers do not spell the scales")
    if note_label(60) != "C3" or note_label(72) != "C4" or note_label(48) != "C2" or note_label(45) != "A1" or note_label(57) != "A2" or note_label(64) != "E3":
        errs.append("Logic octave labels (MIDI 60 is C3)")
    # ---- bass and pad
    for home, hp in HOME_PC.items():
        lo, hi = PAD[home]
        if BASS[home] % 12 != hp or lo % 12 != hp or hi - lo != 7 or hi % 12 not in C_SET or BASS[home] >= lo:
            errs.append(f"home {home}: bass on the home note below the pad; pad = home note and the note a fifth (7 semitones) above, inside the five-note set")
    if BASS != {"C": 48, "A": 45} or PAD != {"C": (60, 67), "A": (57, 64)}:
        errs.append("bass and pad MIDI numbers (hand-typed: C2 48, A1 45; C+G 60 67; A+E 57 64)")
    # ---- the model phrase
    ends = [s + d for s, d, _ in MODEL]
    if [s for s, _, _ in MODEL] != sorted(s for s, _, _ in MODEL) or any(ends[i] > MODEL[i + 1][0] for i in range(len(MODEL) - 1)):
        errs.append("model phrase: notes in order and none overlapping")
    for s, d, m in MODEL:
        if m % 12 not in C_SET or not ROLL_RANGE[0] <= m <= ROLL_RANGE[1]:
            errs.append(f"model phrase: MIDI {m} is not one of C D E G A in the chart's range")
        if int(s // BEATS_BAR) != int((s + d - F(1, 1000)) // BEATS_BAR):
            errs.append(f"model phrase: the note at beat {s} crosses a bar line")
    per_bar = [sum(d for s, d, _ in MODEL if int(s // BEATS_BAR) == b) for b in range(4)]
    if per_bar != [4, 3, 4, 2] or [sum(1 for s, _, _ in MODEL if int(s // BEATS_BAR) == b) for b in range(4)] != [5, 3, 5, 1] or len(MODEL) != 14:
        errs.append(f"model phrase: note lengths per bar {per_bar}, expected 4, 3, 4 and 2 beats (and 5, 3, 5, 1 notes)")
    if MODEL[0][2] != 76 or MODEL[-1][2] != 74 or MODEL[-1][1] != 2:
        errs.append("model phrase: starts on E (76), ends on a two-beat D (74)")
    if (MODEL[-1][2] - 72) % 12 != 2:
        errs.append("model phrase: D is degree 2 of C major pentatonic")
    # ---- the form: lanes against the section table
    rows = form_rows().split("</tr>")
    for ln, blocks in LANES:
        want = [(a, z) for k, (nm_, a, z, h_, j_) in enumerate(SECTIONS) if ln.title() in rows[k]]
        merged = []
        for a, z in want:
            if merged and merged[-1][1] + 1 == a:
                merged[-1] = (merged[-1][0], z)
            else:
                merged.append((a, z))
        if merged != blocks:
            errs.append(f"form lane {ln}: LANES say {blocks}, the section table says {merged}")
    # ---- drawings recounted from the data
    bsvg = D.body_svg(beat_body("recount beat"))
    if (svg_count(bsvg, "kick"), svg_count(bsvg, "snare"), svg_count(bsvg, "hat")) != (3, 2, 8):
        errs.append("beat drawing: 3 kick, 2 snare, 8 hi-hat")
    bgw = (1500 - 200 - 10) / BAR_STEPS
    for cls, steps in (("kick", KICK), ("snare", SNARE), ("hat", HAT)):
        xs = [round((float(x) - 7 - 200) / bgw) for x in re.findall(rf'class="{cls}" x="([\d.]+)"', bsvg)]
        if xs != steps:
            errs.append(f"beat drawing: {cls} cells at steps {xs}, data says {steps}")
    ssvg = D.body_svg(scale_body("recount scale"))
    cw = (1500 - 210 - 12) / 25
    if svg_count(ssvg, "key") != 50 or svg_count(ssvg, "deg") != 12 or svg_count(ssvg, "gap") != 10:
        errs.append("scale drawing: 50 key cells, 12 degree cells, 10 gaps")
    degx = [round((float(x) - 3 - 210) / cw) for x in re.findall(r'class="deg" x="([\d.]+)"', ssvg)]
    if degx != [0, 2, 4, 7, 9, 12, 9, 12, 14, 16, 19, 21]:
        errs.append(f"scale drawing: degree cells at {degx}")
    if re.findall(r'class="degl"[^>]*>([^<]+)<', ssvg) != ["1", "2", "3", "5", "6", "1", "1", "b3", "4", "5", "b7", "1"]:
        errs.append("scale drawing: degree labels")
    if [int(x) for x in re.findall(r'class="gapl"[^>]*>(\d+)<', ssvg)] != maj_gaps + min_gaps:
        errs.append("scale drawing: gap numbers")
    lit = [i % 12 for i, f in enumerate(re.findall(r'class="key" x="[\d.]+" y="48" width="[\d.]+" height="[\d.]+" fill="([^"]+)"', ssvg)) if f == ACC_LIGHT]
    if sorted(set(lit)) != sorted(C_SET):
        errs.append("scale drawing: the highlighted keys are C D E G A")
    rsvg = D.body_svg(roll_body("recount roll"))
    if svg_count(rsvg, "pn") != 14 or svg_count(rsvg, "band") != 1:
        errs.append("piano-roll chart: 14 notes and the phrase band")
    if re.findall(r'class="pnl">(\w+)<', rsvg) != [pc_name(m) for _, _, m in MODEL]:
        errs.append("piano-roll chart: every note labelled with its letter")
    rpx = (1500 - 150 - 8) / 16
    pns = [(float(x), float(y), float(w)) for x, y, w in re.findall(r'class="pn" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"', rsvg)]
    for (x, y, w), (s_, d_, m_) in zip(pns, MODEL):
        if abs((x - 2 - 150) / rpx - float(s_)) > 0.02 or abs((w + 4) / rpx - float(d_)) > 0.02:
            errs.append(f"piano-roll chart: the note at beat {s_} is drawn at the wrong place or length")
        gy_ = 46 + 30 + 8
        if abs((y - 4 - gy_) / 34 - (ROLL_RANGE[1] - m_)) > 0.02:
            errs.append(f"piano-roll chart: the note MIDI {m_} at beat {s_} is drawn on the wrong row")
    msvg = D.body_svg(map_body(1600, "recount"))
    for cls, want in (("sec", 4), ("beat", 1), ("bbar", 16), ("pbar", 12), ("mel", 4)):
        if svg_count(msvg, cls) != want:
            errs.append(f"form map: {svg_count(msvg, cls)} '{cls}' shapes, expected {want}")
    if re.findall(r'class="bbar"[^>]*/><text[^>]*>([A-Z])</text>', msvg) != [home_of_bar(b) for b in range(1, 17)]:
        errs.append("form map: the bass note of every bar")
    if re.findall(r'class="pbar"[^>]*/><text[^>]*>([^<]+)</text>', msvg) != [f"{pc_name(PAD[home_of_bar(b)][0])}+{pc_name(PAD[home_of_bar(b)][1])}" for b in range(5, 17)]:
        errs.append("form map: the pad notes of every bar from bar 5")
    for ln, blocks in LANES:
        cls = {"BEAT": "beat", "MELODY": "mel"}.get(ln)
        if cls is None:
            continue
        got = []
        bwd = (1600 - 200 - 12) / TOTAL_BARS
        for x_, w_ in re.findall(r'<rect class="%s" x="([\d.]+)" y="[\d.]+" width="([\d.]+)"' % cls, msvg):
            got.append((round((float(x_) - 2 - 200) / bwd) + 1, round((float(x_) - 2 - 200 + float(w_) + 4) / bwd)))
        want = blocks if ln == "BEAT" else [(a, z) for _, a, z, _, _ in SECTIONS]
        if got != want:
            errs.append(f"form map: lane {ln} draws bars {got}, plan says {want}")
    # ---- the meaning card and the example
    sent = [s for s in re.split(r"(?<=[.!?])\s+", EX_CARD.strip()) if s]
    if not 1 <= len(sent) <= 3 or not 15 <= len(EX_CARD.split()) <= 45:
        errs.append("the example card: one to three sentences, 15 to 45 words")
    if any(len(s.split()) < 3 for s in STARTERS):
        errs.append("sentence starters")
    if [(nm, a, z, h) for nm, a, z, h, _, _, _ in EX_PLAN] != [(nm, a, z, h) for nm, a, z, h, _ in SECTIONS]:
        errs.append("worked example: the four phrases match the form")
    for nm, a, z, h, s, e, idea in EX_PLAN:
        if s not in "CDEGA" or e not in "CDEGA":
            errs.append(f"worked example: {nm} starts on {s} and ends on {e}; both must be in C D E G A")
    ex = {nm: (s, e) for nm, a, z, h, s, e, _ in EX_PLAN}
    if ex["ANSWER"][1] != "C" or ex["HOME"][1] != "C" or ex["CALL"] != (pc_name(MODEL[0][2]), pc_name(MODEL[-1][2])) or ex["CALL"][1] != "D":
        errs.append("worked example: the call is the model phrase (E to D), the answer and the home phrase end on C")
    # ---- art
    hero = os.path.join(HERE, "art", "hero.png")
    if not os.path.exists(hero):
        errs.append("art/hero.png missing")
    else:
        x0, y0, x1, y1 = alpha_bbox(hero)
        if x0 - HX < 38 or y0 - HY < 38 or HX + HW - x1 < 38 or HY + HH - y1 < 38:
            errs.append(f"hero: drawn area {(x0, y0, x1, y1)} is not inside the viewBox with 38+ units of padding")
    if re.search(r"black history|february|january|valentine|winter|lunar|new year|mlk|christmas|love", LISTING_TITLE, re.I):
        errs.append("LISTING_TITLE must not carry a seasonal word")
    if not LISTING_TITLE.startswith("Logic Pro") or len(LISTING_TITLE) > 80 or "Logic Pro" not in LISTING_TITLE[:30]:
        errs.append("LISTING_TITLE: 'Logic Pro' in the first 30 characters, 80 characters at most")
    return errs


def count_claim_errors(texts):
    """Every stated number of bars equals a bar count from the plan."""
    errs = []
    allowed_bars = {1, 2, 3, 4, 5, 6, 8, 9, 12, 13, 16, 17}
    for label, t in texts:
        for m in re.finditer(r"(?<![\d.–])\b(\d+) bars\b", t):
            if int(m.group(1)) not in allowed_bars:
                errs.append(f"{label}: '{m.group(0)}' is not a bar count from the plan")
    return errs


def verify_outputs(flat, stext, notes):
    errs = []
    alldeck = " ".join(stext + notes)
    txt = " ".join(flat)
    if "No audio" not in notes[0]:
        errs.append("deck slide 1 notes must say 'No audio'")
    for need in ("No audio, recordings, lyrics, notation, presets", "invented plan on paper", "pentatonic", "Tết", "Seollal", "Chinese New Year", "many cultures", "late January or February", "Step Sequencer",
                 "Drum Machine Designer", "Piano Roll", "Scale Quantize", "100 BPM", "38.4 seconds", "16 bars", "if your version", "Lunar New Year", "meaning card", "C D E G A", "A C D E G",
                 "0 dBFS", "velocity", "sixteenth", "Bass Player", "Smart Tempo", "Live Loops", "Quick Sampler", "Drummer"):
        if need.lower() not in txt.lower().replace("- ", "-") and need.lower() not in alldeck.lower():
            errs.append(f"PDF must say: '{need}'")
    for need in ("many cultures", "Tết", "Seollal", "late January or February", "C D E G A", "A C D E G", "No audio"):
        if need.lower() not in alldeck.lower():
            errs.append(f"the deck must say: '{need}'")
    if "What changed" in txt or "Kept as I wrote it" in txt or "my project menu" in txt or "my Digital Music Production" in txt:
        errs.append("ORIGINAL kit: no wording about changes to an owner's sheet")
    if GRADES_TEXT != "9–12" or "Grades 9–12" not in txt:
        errs.append("PDF: 'Grades 9–12'")
    for w in ("colour", "favour", "centre", "licence", "grey", "metre", "organis", "recognis", "practise", "analyse", "whilst", "crotchet", "quaver", "initialis", "neighbour"):
        if w in txt.lower().replace("greyscale", ""):
            errs.append(f"US spelling: '{w}' in the PDF")
    if re.search(r"\b(QA|inspector|gen\.py|--check)\b", txt + " " + alldeck):
        errs.append("internal QA wording in buyer-facing text")
    if re.search(r"\bAI\b|artificial intelligence|AI tools|AI-generated|handmade|hand-checked|classroom-tested", txt + " " + alldeck, re.I):
        errs.append("no AI wording and no handmade / hand-checked / classroom-tested claims anywhere")
    for bp in BAD_PHRASES:
        if bp.lower() in (txt + " " + alldeck).lower():
            errs.append(f"respectful wording: '{bp}' must not appear")
    if re.search(r"belongs? to (the )?(chinese|china|asian|asia|korea|vietnam)", (txt + " " + alldeck).lower()):
        errs.append("no scale belongs to one culture")
    for k in PLAN:
        t = flat[D.IX(k) - 1]
        errs += step_ref_errors(t, f"page {D.IX(k)} ({k})")
        found = {int(m.group(1)) for m in re.finditer(r"\bSteps? (\d+)\b", t)} | {int(x) for m in re.finditer(r"\bSteps (\d+) and (\d+)\b", t) for x in m.groups()}
        if k in EXPECT_STEP and not EXPECT_STEP[k] <= found:
            errs.append(f"page {D.IX(k)} ({k}) should cite Step {sorted(EXPECT_STEP[k])}, cites {sorted(found)}")
        if k not in EXPECT_STEP and found:
            errs.append(f"page {D.IX(k)} ({k}) cites Step {sorted(found)} unexpectedly")
    errs += step_ref_errors(" ".join(stext), "deck slides")
    errs += count_claim_errors([("PDF", txt), ("deck", " ".join(stext)), ("deck notes", " ".join(notes))])
    errs += dark_box_errors()
    errs += dark_box_page_errors()
    errs += drawing_edge_errors()
    errs += footer_gap_errors()
    errs += badge_errors(flat)
    import subprocess as sp

    def raw(key):
        return re.sub(r"\s+", " ", sp.run(["pdftotext", "-raw", "-f", str(D.IX(key)), "-l", str(D.IX(key)), D.files()["pdf"], "-"],
                                          capture_output=True, text=True, check=True).stdout).replace("- ", "-")

    def need_all(rtxt, label, needs):
        for need in needs:
            if need.lower() not in rtxt.lower():
                errs.append(f"{label} must say '{need}'")
    # ---- the beat page
    rh = raw("beat")
    for bpm in TEMPOS:
        w = WANT_TEMPO[bpm]
        row = f"{bpm} {w[0]} {w[1]} {w[2]} {w[3]}"
        if row not in rh:
            errs.append(f"beat page: row '{row}' is not printed")
    need_all(rh, "beat page", ("Step 1: build the beat", "Beat = 60 ÷ BPM s", "Step = beat ÷ 4", "Bar = 4 beats = 240 ÷ BPM s", "16 bars = 16 × bar",
                               "Answers: 1. 0.667 s (60 ÷ 90). 2. 0.9 s (6 steps × 0.15 s). 3. 13 hits (3 kick + 2 snare + 8 hi-hat).",
                               "KICK", "SNARE", "HI-HAT", "13 hits in a bar", "My beat", "Check my beat"))
    # ---- the scale page
    rs = raw("scale")
    for home, kind, label, degs in (("C", "maj", "C major pentatonic", MAJ_DEG), ("A", "min", "A minor pentatonic", MIN_DEG)):
        offs = MAJ_PENT if kind == "maj" else MIN_PENT
        gaps = [b - a for a, b in zip(offs, list(offs[1:]) + [12])]
        base = 72 if home == "C" else 69
        row = f"{label} {' '.join(pent_names(home, kind))} {' '.join(degs)} {' '.join(str(g) for g in gaps)} {' '.join(str(base + o) for o in offs)}"
        if row not in rs:
            errs.append(f"scale page: row '{row}' is not printed")
    for home, bars in (("C", "1–8, 13–16"), ("A", "9–12")):
        lo, hi = PAD[home]
        row = f"{home} {bars} {note_label(BASS[home])} {BASS[home]} {note_label(lo)} {lo} + {note_label(hi)} {hi}"
        if row not in rs:
            errs.append(f"scale page: row '{row}' is not printed")
    need_all(rs, "scale page", ("Step 2: choose your five notes", "Step 4: add the bass and pad", "C MAJOR", "A MINOR", "PENTATONIC", "Logic labels 60 as C3", "A fifth is 7 semitones",
                                "Answers: 1. G A B D E. 2. E G A B D. 3. G major pentatonic (G A B D E).", "My sounds", "Check my notes"))
    # ---- the melody page
    rm = raw("melody")
    for nm, a, z, home, job in SECTIONS:
        if f"{nm} {a}–{z} {home} {job}" not in rm:
            errs.append(f"melody page: phrase row '{nm} {a}–{z} {home} {job}' is not printed")
    need_all(rm, "melody page", ("Step 3: write the melody", "CALL · bars 1 to 4 · home note C", "Answers: 1. 5 notes (E G A G E). 2. D, degree 2. 3. 9.6 s (4 × 2.4).", "My call, bars 1 to 4", "Check my melody", "invented for this kit"))
    # ---- the form page
    rf = raw("form")
    for nm, a, z, home, job in SECTIONS:
        s0, s1 = bar_start(a), bar_start(z + 1)
        row = f"{nm.title()} {a}–{z} {home} {fmt(s0)} to {fmt(s1)} {what_plays(a, z)}"
        if row not in rf:
            errs.append(f"form page: row '{row}' is not printed")
    need_all(rf, "form page", ("Steps 5 and 6: layer the form and check the time", "16 bars = 64 beats = 16 × 2.4 = 38.4 seconds", "Answers: 1. 19.2 s (the start of bar 9). 2. 9.6 s (4 × 2.4). 3. 64 beats (16 bars × 4).",
                               "BEAT", "BASS", "PAD", "MELODY", "0 dBFS", "Bounce", "My form"))
    # ---- the card page
    rd = raw("card")
    need_all(rd, "card page", ("Step 6, part 2: write your meaning card", "The rules", "One to three sentences, about 15 to 45 words", "Sentence starters", "A MEANING CARD", "Check my card", "no last names or private details",
                               "many cultures and countries"))
    for s_ in STARTERS:
        if s_ not in rd:
            errs.append(f"card page: starter '{s_}' is not printed")
    # ---- the context page and the worked example print their facts
    rc = raw("context")
    need_all(rc, "context page", ("Chinese New Year", "Spring Festival", "Tết in Vietnam", "Seollal in Korea", "many cultures and countries", "late January or February", "Major pentatonic", "Minor pentatonic",
                                  "C D E G A", "A C D E G", "No single culture owns a scale", "never ask a student to speak for a culture"))
    rx = raw("example")
    need_all(rx, "worked example", ("38.4 seconds", "0.6 seconds", "2.4 seconds", "an invented plan on paper", "copies a tune someone else made", EX_CARD, "A minor pentatonic"))
    up = open(os.path.join(HERE, "UPLOAD.md"), encoding="utf8").read()
    errs += step_ref_errors(up, "UPLOAD.md")
    errs += count_claim_errors([("UPLOAD.md", up)])
    if "Grades 9-12" not in up or "`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade`" not in up:
        errs.append("UPLOAD.md: grades 9-12 in the description and section 3")
    if "no audio" not in up.lower() or "Open questions" not in up or "Facts checked" not in up:
        errs.append("UPLOAD.md: must say no audio is included, record the facts checked and the open questions")
    if re.search(r"\bAI\b", up) or "AI tools" in up or re.search(r"handmade|hand-checked|classroom-tested", up, re.I):
        errs.append("UPLOAD.md: no AI wording and no handmade claims")
    for bp in BAD_PHRASES:
        if bp.lower() in up.lower():
            errs.append(f"UPLOAD.md: respectful wording: '{bp}' must not appear")
    for closing in ("Part of the Hudson Beat Logic Pro project series", "Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this", "Follow the Hudson Beat store for new music resources every week"):
        if closing not in up:
            errs.append(f"UPLOAD.md: closing line missing: {closing}")
    m = re.search(r"= 1 cover \+ (\d+) teacher \+ (\d+) student \+ 1 terms page", up)
    if not m or 2 + int(m.group(1)) + int(m.group(2)) != len(PLAN) + 0:
        errs.append("UPLOAD.md: teacher and student page counts must match the plan")
    m3 = re.search(r"plus (\d+) slides = (\d+) for TpT", up)
    if not m3 or int(m3.group(1)) != len(SLIDES) or int(m3.group(2)) != len(PLAN) + len(SLIDES):
        errs.append("UPLOAD.md: slides and the total for TpT must match the deck and the PDF")
    bl = re.findall(r"^• (Teacher pages|Student pages): .*\((\d+) pages\)$", up, re.M)
    if len(bl) != 2 or sum(int(c) for _, c in bl) + 2 != len(PLAN):
        errs.append("UPLOAD.md: the page counts in the 'what's included' bullets must add up to the PDF (with the cover and terms page)")
    for t in TAGS:
        if t not in up:
            errs.append(f"UPLOAD.md: tag {t} missing")
    for c in range(1, CLASSES + 1):
        if f"Class {c}:" not in up:
            errs.append(f"UPLOAD.md: the class list must name Class {c}")
    for banned in ["Billie", "Beatles", "Disney", "Radiohead", "Billboard", "Bensound"]:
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
    F_ = D.files()
    for p in [F_["cover"], *F_["pv"]]:
        errs += edge_errors(p, os.path.basename(p))
    gen_m = os.path.getmtime(os.path.join(HERE, "gen.py"))
    for p in [F_["pdf"], F_["deck"], F_["deck_pdf"], F_["zip"], F_["preview"], F_["cover"], *F_["pv"], F_["upload"], F_["tpt"]]:
        if os.path.getmtime(p) < gen_m:
            errs.append(f"{os.path.basename(p)} is older than gen.py: rebuild")
    return errs


def check_summary():
    return ("the 16-step beat grid (kick on steps 1, 7, 11, snare on 5 and 13, hi-hat on every odd step, 13 hits a bar; the kick on the counts 1, 2 & and 3 &); seconds per beat, per sixteenth step, per bar and per 16 bars at four tempos "
            "(exact fractions, an independent float method and hand-typed values: 0.6 s a beat and 2.4 s a bar at 100 BPM); the form (four 4-bar phrases starting at 0, 9.6, 19.2 and 28.8 seconds, 64 beats in 38.4 seconds); "
            "the major and minor pentatonic scales spelled from the semitone patterns and from the major and natural minor scales (C D E G A, A C D E G, the gaps 2 2 3 2 3 and 3 2 2 3 2, the same five pitch classes, no semitone neighbors, G A B D E and E G A B D for the practice questions), "
            "their MIDI numbers and Logic octave labels (60 is C3); the bass and pad notes (C2 48 and A1 45; C+G 60 67 and A+E 57 64: home note, a fifth above, inside the five-note set); the model phrase (14 notes, all in the set, no overlaps, no note across a bar line, "
            "4, 3, 4 and 2 beats of notes in its four bars, ending on D); the pentatonic ladder, beat grid, piano-roll phrase and form map recounted from the data; the meaning-card example (one to three sentences); 'Step N' references, page references and class badges agree "
            "with the plan; every drawing renders alone on a transparent ground with no ink at its edges; the hero is the pre-made art whole inside its viewBox; footer gap and dark-box padding on pages and slides; edges of cover.png and previews clear; "
            "no audio, lyrics, existing tune or student work; Lunar New Year named as celebrated by many cultures and countries with a hedged date and no scale claimed for one culture; only features of Logic Pro are named and version-specific controls are hedged; "
            "no AI wording; grades 9-12; tags and subjects are not headings; no 'what changed' page (ORIGINAL); outputs newer than gen.py.")

def vocab8_page(n, wm=False):
    cells = "".join(
        f'<div class="box" style="padding:6pt 8pt 4pt"><p style="margin:0 0 2pt;font-size:10.4pt;line-height:1.3"><b style="font-family:Oswald;font-size:12.5pt;'
        f'text-transform:uppercase;letter-spacing:.02em">{a}</b> — {b}</p>'
        f'<div class="fl" style="margin:15pt 0 13pt"><b>In my own words:</b><span></span></div>'
        f'<div class="fl" style="margin:0 0 8pt"><b>{VOCAB_PROMPT}</b><span></span></div></div>' for a, b in VOCAB)
    inner = (f'<p style="font-size:11.4pt;margin:0 0 7pt">The eight words from your project sheet, with definitions. Rewrite each in your '
             f'own words, then show where it happens in your own piece.</p><div style="display:grid;grid-template-columns:1fr 1fr;gap:8pt">{cells}</div>')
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







# ================================================================ UPLOAD.md, written by gen.py so every number matches the build
def write_upload():
    np_, ns = len(PLAN), len(SLIDES)
    n_teacher = (PLAN.index("example") + 1) - 1
    n_student = (PLAN.index("reflect") + 1) - (PLAN.index("beat") + 1) + 1
    assert 2 + n_teacher + n_student == np_, "page-count list must total the PDF"
    nt = len(LISTING_TITLE)
    desc = (f"{DESC_START} students build a 16-bar piece in Logic Pro at 100 BPM and write a pentatonic melody over a modern beat, using only five notes. They program a beat on 16 sixteenth-note steps (kick on steps 1, 7 and 11, snare on 5 and 13, hi-hat on every odd step), "
            f"choose the five notes of the major pentatonic (C D E G A) and write four 4-bar phrases: a call, an answer, a turn where the bass moves to A and the same five notes sound like the minor pentatonic (A C D E G), and a home phrase that ends on C. "
            f"A bass and a pad of open fifths sit underneath. The piece is 16 bars and 38.4 seconds.\n\n"
            f"Made for Lunar New Year season and any time of year. Lunar New Year is celebrated by many cultures and countries (for example Chinese New Year, Tết in Vietnam and Seollal in Korea); it falls in late January or February and its date changes every year. "
            f"This is a music project for the season, not a lesson in any one tradition: a teacher context page gives checkable facts and notes on talking about it respectfully, and the kit never says a scale belongs to one culture, because five-note scales are found in music all over the world. "
            f"Students also write a short meaning card of one to three sentences about their piece, with nothing they have to share.\n\n"
            f"Every setting is backed by a number the student works out and a table checks: a beat at 100 BPM = 60 ÷ 100 = 0.6 seconds, a bar = 240 ÷ 100 = 2.4 seconds, so four bars last 9.6 seconds and the 16 bars last 38.4 seconds. "
            f"The major pentatonic is degrees 1, 2, 3, 5 and 6 of the major scale (C D E G A) and the minor pentatonic is degrees 1, b3, 4, 5 and b7 (A C D E G): the same five notes with a different home note, and no two of them a semitone apart. "
            f"The project takes {CLASSES} class periods (the pacing guide also shows two and four) and is an original Hudson Beat project; the steps are written for Logic Pro (the Step Sequencer, the Piano Roll, Scale Quantize), while the ideas "
            f"(a sixteen-step beat, a pentatonic scale, phrases) carry over to GarageBand and other music software.\n\n"
            f"WHAT'S INCLUDED (ZIP: {np_}-page PDF = 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page, plus {ns}-slide intro deck as .pptx and PDF)\n"
            f"• Teacher pages: how to use, project overview, a context page (Lunar New Year and five-note scales, with checkable facts), setup, a {CLASSES}-class pacing guide with the deck slides for each class, two pages of teacher notes (struggles, variations, resources, grading), a Logic quick reference and a worked example with a sample card ({n_teacher} pages)\n"
            f"• Student pages: a beat page (the 16-step grid, seconds per beat, step, bar and 16 bars at four tempos, practice questions with answers), a scale page (the pentatonic ladder, both scales with degrees, gaps and MIDI numbers, the bass and pad notes), "
            f"a melody page (a model phrase on a piano-roll chart, the four-phrase plan and a blank grid), a form page (a 16-bar map, section times, mix and bounce checklists), "
            f"a meaning card with rules and sentence starters, the 3-page project sheet (overview, goals, vocabulary, requirements, steps, tips, submission checklist), the /{RUBRIC_TOTAL} rubric, a vocabulary page, a feedback planner and a reflection page ({n_student} pages)\n"
            f"• Teacher-presented intro deck, {ns} slides with speaker notes on every slide: a five-note think-and-share, a note on Lunar New Year, the pentatonic ladder, the beat grid, beats and seconds, the Logic steps, the model phrase, the form, the meaning card, what to turn in and the rubric\n\n"
            f"THE THREE CLASS PERIODS\n"
            f"• Class 1: hear the idea; learn the two scales; build the beat on the Step Sequencer and work out the seconds\n"
            f"• Class 2: write the melody in the Piano Roll; add the bass and the pad\n"
            f"• Class 3: layer the 16-bar form; the meaning card; check, bounce, present and reflect\n\n"
            f"WHAT STUDENTS LEARN\n"
            f"• Rhythm and tempo: a sixteenth-note grid, BPM as beats per minute and seconds per beat, bar and 16 bars\n"
            f"• Scales: the major and minor pentatonic, scale degrees, and why the same five notes can have two home notes\n"
            f"• Melody writing: call and answer, repetition, rests and phrase endings, using only five notes\n"
            f"• Form and meaning: four 4-bar phrases and a short card saying what the piece is about\n\n"
            f"GOOD TO KNOW\n"
            f"• There is no audio in this resource, no lyrics, no existing tune, no presets and no student work. Every chart and beat is original and students make every sound themselves\n"
            f"• Requires Logic Pro on a Mac; nobody has to read notation. Where a control may differ between versions, the pages say \"if your version has it\" and describe effects by what they do\n"
            f"• Rubric: 5 categories scored 1-5, /{RUBRIC_TOTAL}; the final grade is the average of the student's and the teacher's score\n"
            f"• Grades 9-12; music technology or music production classes\n"
            f"• The deck uses the free Oswald and Source Sans 3 fonts (built into Google Slides); install them for PowerPoint or Keynote, or present the PDF copy, which shows the intended look\n"
            f"• Every student page prints well in black and white\n\n"
            f"Logic Pro is a product of Apple Inc., named only to describe compatibility. This resource is not affiliated with Apple.\n\n"
            f"Part of the Hudson Beat Logic Pro project series\n"
            f"Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this\n"
            f"Follow the Hudson Beat store for new music resources every week")
    md = f"""# UPLOAD: Lunar New Year Pentatonic Beat, original Logic Pro project (TpT 137)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`. This file is written by `gen.py`; edit the text there.

**Files to attach**
- Resource (digital download): `{SLUG}.zip`. It holds three files in a folder "{ZIP_DIR}":
  - `{SLUG}.pdf`: the teacher and student resource, {np_} pages, US Letter portrait.
  - `{SLUG}-intro-deck.pptx`: the teacher-presented intro deck, {ns} slides (16:9), speaker notes and a Class badge on every slide (the three-classes slide carries "Classes 1-3").
  - `{SLUG}-intro-deck.pdf`: a PDF copy of the deck, {ns} pages.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages.

TpT takes one product file, so the PDF, the .pptx and the deck PDF go up together as the ZIP (`files.product` in tpt.json; `zip_contents` lists what is inside). **No audio, video, lyrics, existing tunes, recordings, presets, screenshots, student work or Logic sessions are in the ZIP.**

**Page count, adding up to the PDF:** 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page = {np_} pages; plus {ns} slides = {np_ + ns} for TpT's "Number of pages or slides".

## 1. Title

```
{LISTING_TITLE}
```
({nt} characters; the limit is 80.) "Logic Pro" opens the title (METADATA-GUIDE: in the first 30 characters). The title leaves out "Lunar New Year" because TpT's Seasonal Titles notice blocked a holiday-named title once (see 027); the plain search phrases are "Pentatonic", "Melody" and "Modern Beat". The occasion stays in the tags, the description and the cover.

## 2. Description

```
{desc}
```

## 3. Grades

9th, 10th, 11th, 12th (`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade` in tpt.json), as tpt/METADATA-GUIDE.md prescribes for every music-production item.

## 4. Subjects and tags

- Subjects in tpt.json: {"; ".join(SUBJECTS)} (all are in `tpt/SUBJECT-OPTIONS.json` and none is a heading)
- Tags in tpt.json: {", ".join(TAGS)} (six exact entries of `tpt/TAG-OPTIONS.json`, checked with `tools/tpt-validate.py`; the limit is 6). "Holiday" and "Seasonal" are headings and are not used; "Lunar New Year" and "Winter" are real entries.
- Formats: PDF (add PowerPoint or ZIP if TpT offers it)
- Answer key: left out of tpt.json (there is none; the practice answers are printed under each "Try it" box and the worked example is a model)

## 5. Resource type

- Projects
- Unit Plans
- PowerPoint Presentations

## 6. Standards (optional)

National Core Arts Standards, Music (Music Technology, high school): MU:Cr2.1, MU:Cr3.1, MU:Pr6.1, MU:Cn10.0. Tag only if it matches how the teacher uses it.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. Inside the $8-12 holiday Logic kit range, as the queue set it, for a kit with {np_} pages + {ns} slides, a 16-step beat grid, a pentatonic ladder, a model phrase on a piano-roll chart and a 16-bar form map. List in late January for Lunar New Year (the date changes every year; in 2027 it falls in early February, so confirm on a current calendar); build date 12 Dec 2026.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the {CLASSES}-class pacing guide, the beat page, the scale page and the melody page. "Number of pages or slides" is {np_ + ns} ({np_} pages + {ns} slides).

## 9. Before you click publish

- [ ] **Needs QA approval first.** This is a new kit (not yet on TpT); the Manager releases it only after a QA `**Verdict: APPROVED**`. Season rule: a late-January kit (Lunar New Year); list it in the 2-8 week window before the holiday.
- [ ] Cover and previews show "HUDSON BEAT" in type; PDF footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] No school name, logo, student names or work, audio, video, lyrics, recording or Logic session anywhere (`gen.py --check` scans every output and every file in this folder).
- [ ] **No copyrighted music.** Every chart, beat and phrase is original to this kit (the scales are general music theory); no song is named and no lyric appears.
- [ ] **Art.** The cover, the deck and the PDF cover use the pre-made lantern-and-laptop art (`art/hero.png`, unchanged, cropped to its drawn area; logged in the art usage list). The other drawings are made in code (the beat grid, the pentatonic ladder, the piano-roll phrase and the form map): no people, animals or instruments are drawn by hand.
- [ ] **Numbers checked (all recomputed in `gen.py --check`).** Beat = 60 / BPM, bar = 240 / BPM, sixteenth step = beat / 4: at 100 BPM a beat is 0.6 s, a step 0.15 s and a bar 2.4 s. Four-bar phrases last 9.6 s, start at 0, 9.6, 19.2 and 28.8 s and total 38.4 s (64 beats). C major pentatonic is C D E G A (gaps 2 2 3 2 3) and A minor pentatonic is A C D E G (gaps 3 2 2 3 2), the same five pitch classes; every MIDI number (melody 72 74 76 79 81, bass 48 and 45, pad 60 67 and 57 64) is listed and the model phrase is checked note by note.
- [ ] **Facts checked.** Lunar New Year: celebrated by many cultures and countries (Chinese New Year or the Spring Festival, Tết in Vietnam and Seollal in Korea are named as examples), follows a lunar calendar, falls in late January or February and changes date each year; the kit teaches no customs and claims no scale for one culture. Music theory: pentatonic means five notes to the octave; major pentatonic is degrees 1 2 3 5 6, minor pentatonic is 1 b3 4 5 b7, and from C and A they use the same five notes; no two notes are a semitone apart; an open fifth is 7 semitones with no third. Logic features named: Software Instrument tracks, Drum Machine Designer and the Step Sequencer (hedged, with a Piano Roll alternative), Drummer and Bass Player Session Players (hedged), the Piano Roll, Scale Quantize (hedged), Alchemy (hedged), Quick Sampler and Live Loops (hedged, as extensions), automation, Smart Tempo's Keep mode (hedged), the Mixer and Bounce.
- [ ] **Original project.** Built with `ORIGINAL = True` in `tpt/_dmp2_common/dmp2.py` (like 031 to 136): no "what changed" page and no disclosure line. The reflection page is the shared Reflection element, scored in the rubric's "Meaning Card & Reflection" row. `dmp2.py` is unchanged.
- [ ] **Logic Pro names to confirm on a Mac with a current Logic.** Drum Machine Designer and the Step Sequencer (hedged, with a Piano Roll alternative), the Piano Roll's grid and Scale Quantize (hedged), the Library's pluck and pad sounds and Alchemy (hedged), Session Players (hedged), the time display (hedged), automation (key A, Read mode), the Mixer and Bounce.
- [ ] **Open questions for the owner:** (1) **Title.** The title has no season word on purpose; the cover carries "A Lunar New Year Logic Pro project" and the tags include "Lunar New Year". (2) **Cultural content.** The context page and the wording were written to be accurate and respectful (many cultures, hedged date, no scale claimed for one culture); the owner may want someone who celebrates Lunar New Year to read page {pg('context')}. (3) **Meaning card.** It is a printed page, not a recording, and can be about a mood, a person or the music; the owner may want a different tone. (4) **Price.** $8.00 as the queue set it. (5) **Hero art.** A paper lantern and a laptop; the owner may want to look at it.
"""
    with open(os.path.join(HERE, "UPLOAD.md"), "w", encoding="utf8") as f:
        f.write(md)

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



# ================================================================ Cover 2.0 (STYLE.md 3b): the cover and thumbnails 2-4 (the shared builder stays untouched; its square-image functions are replaced here)
def _sq2(inner, band):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{D.font_css()}html,body{{margin:0;background:#fff}}{D.SQ_CSS.replace("ACCENT", ACCENT)}'
            f'.rib {{ position:absolute; background:#000; color:#fff; font-family:Oswald; font-weight:700; text-transform:uppercase; letter-spacing:.04em; white-space:nowrap; padding:6px 22px 8px; }}'
            f'.stepn {{ width:58px; height:58px; border-radius:50%; background:{ACCENT}; color:#fff; font-family:Oswald; font-weight:700; font-size:38px; line-height:58px; text-align:center; flex:0 0 auto; }}'
            f'</style></head><body><div class="sq"><div class="store">{D.BRAND}</div>{inner}<div class="band">{band}</div></div></body></html>')


def cover2():
    band = D.sq_band().replace(" · ", " <em>·</em> ")
    s = SQ_COVER
    inner = (
        # the colour block behind the title
        f'<div style="position:absolute;left:44px;right:44px;top:548px;height:372px;background:{ACCENT};border-radius:18px"></div>'
        # the hero art, whole, overlapping the block's top edge
        f'<div style="position:absolute;left:64px;top:44px;width:490px">{D.body_svg(hero_body())}</div>'
        # a real page, slightly rotated, fully on the white ground
        f'<div class="shot" style="position:absolute;left:640px;top:54px;width:250px;transform:rotate(3deg);box-shadow:5px 5px 0 rgba(0,0,0,.35)"><img src="beat.png"></div>'
        # two callout ribbons, clear of the page above and at least 40 px clear of the title block below
        f'<div class="rib" style="right:52px;top:412px;font-size:28px;transform:rotate(-3deg)">{len(SLIDES)}-slide deck included</div>'
        f'<div class="rib" style="right:52px;top:460px;font-size:28px;background:{ACCENT};border:3px solid #000;transform:rotate(-3deg)">{CLASSES} class periods</div>'
        # the title block, white on the colour block
        f'<div style="position:absolute;left:44px;right:44px;top:566px;text-align:center;color:#fff">'
        f'<div class="hd" style="font-size:{s["a"]}px">{COVER_A}</div>'
        + "".join(f'<div class="hd" style="font-size:{s["b"]}px;margin-top:2px">{escape(x)}</div>' for x in SQ_B_LINES) +
        f'<div style="font-family:Oswald;font-weight:500;letter-spacing:.2em;font-size:19px;margin-top:14px;text-transform:uppercase">Hudson Beat <span style="opacity:.7">·</span> Logic Pro project series</div></div>')
    return _sq2(inner, band)


def _shot(src, style, wm=60):
    return f'<div class="shot" style="position:absolute;{style}"><img src="{src}"><div class="swm" style="font-size:{wm}px">PREVIEW</div></div>'


def preview2_1(img):
    """Thumbnail 2: the real pacing page at full size and a callout about the count."""
    inner = (f'<div style="position:absolute;left:0;right:0;top:64px;text-align:center">{D.sq_head(1)}</div>'
             + _shot("pacing.png", "left:70px;top:222px;width:490px;transform:rotate(-2deg)", 80) +
             f'<div style="position:absolute;left:612px;top:236px;width:332px;background:{ACCENT};border:3px solid #000;border-radius:14px;color:#fff;text-align:center;padding:16px 0 20px">'
             f'<div class="hd" style="font-size:80px">{len(PLAN)} pages</div><div class="hd" style="font-size:50px;margin-top:4px">+ {len(SLIDES)} slides</div>'
             f'<div class="sub" style="font-size:30px;margin-top:8px">{CLASSES} class periods</div></div>'
             f'<div style="position:absolute;left:612px;top:560px;width:340px;font-family:Oswald;font-weight:500;text-transform:uppercase;font-size:26px;line-height:1.2;letter-spacing:.03em">'
             + "".join(f'<div style="margin-bottom:16px;display:flex;gap:12px"><span style="color:{ACCENT}">■</span><span>{t}</span></div>' for t in
                       ("Pacing guide, slide by slide", "Worked example", f"/{RUBRIC_TOTAL} rubric and feedback planner", "Vocabulary and reflection")) + '</div>')
    return _sq2(inner, SQ_BANDS[1])


def preview2_2(slides):
    """Thumbnail 3: how it works, three numbered steps with a page crop each."""
    steps = [("1", "Build the beat", "beat.png", "Sixteen steps, in seconds"),
             ("2", "Choose five notes", "scale.png", "Two scales, one ladder"),
             ("3", "Write the melody", "melody.png", "Four phrases, 38.4 seconds")]
    cols = ""
    for i, (n, t, img, cap) in enumerate(steps):
        x = 30 + i * 322
        cols += (f'<div style="position:absolute;left:{x}px;top:252px;width:298px">'
                 f'<div style="display:flex;gap:12px;align-items:center;height:84px"><div class="stepn">{n}</div><div class="hd" style="font-size:27px;text-align:left;white-space:normal;line-height:1.02">{t}</div></div>'
                 f'<div class="shot" style="margin-top:20px;margin-right:10px"><img src="{img}"><div class="swm" style="font-size:40px">PREVIEW</div></div>'
                 f'<div class="sub" style="font-size:27px;margin-top:24px;line-height:1.15;white-space:normal;font-weight:400">{cap}</div></div>')
    call = (f'<div style="position:absolute;left:44px;right:44px;top:830px;background:{ACCENT};border:3px solid #000;border-radius:14px;color:#fff;text-align:center;padding:10px 0 12px">'
            f'<div class="hd" style="font-size:34px">Also: form map, meaning card and {len(SLIDES)} slides</div></div>')
    inner = f'<div style="position:absolute;left:0;right:0;top:64px;text-align:center">{D.sq_head(2)}</div>' + cols + call
    return _sq2(inner, SQ_BANDS[2])


def preview2_3(imgs):
    """Thumbnail 4: what is included: three pages side by side, each whole, and a deck slide with the list."""
    items = ("Beat grid and pentatonic ladder", "Model phrase and form map", f"{len(SLIDES)}-slide intro deck, .pptx + PDF", "No audio files")
    lst = "".join(f'<div style="margin-bottom:14px;display:flex;gap:12px"><span style="color:{ACCENT}">■</span><span>{t}</span></div>' for t in items)
    pages = ("tn1", "Teacher notes"), ("example", "Worked example"), ("rubric", "Rubric")
    row = "".join(_shot(f"{k}.png", f"left:{44 + i * 316}px;top:224px;width:286px", 44) +
                  f'<div class="hd" style="position:absolute;left:{44 + i * 316}px;top:614px;width:286px;font-size:24px;text-align:center">{lbl}</div>' for i, (k, lbl) in enumerate(pages))
    inner = (f'<div style="position:absolute;left:0;right:0;top:56px;text-align:center">{D.sq_head(3)}</div>' + row
             + _shot("slide15.png", "left:44px;top:672px;width:400px", 44)
             + f'<div style="position:absolute;left:482px;top:676px;width:480px;font-family:Oswald;font-weight:500;text-transform:uppercase;font-size:25px;line-height:1.12;letter-spacing:.03em">{lst}</div>')
    return _sq2(inner, SQ_BANDS[3])


D.cover_square, D.preview_square_1, D.preview_square_2, D.preview_square_3 = cover2, preview2_1, preview2_2, preview2_3


if __name__ == "__main__":
    if "--check" not in sys.argv:
        write_upload()
        D.deck_art = deck_art_transparent
    D.main(sys.modules[__name__])
