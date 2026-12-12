#!/usr/bin/env python3
"""Logic Pro project kit: Heartbeat, a February (Valentine's Day) project on tempo changes and automation, built on a heartbeat kick (TpT 131): the teacher resource, the intro deck and the listing files.

    python3 gen.py            build everything into this folder (also writes UPLOAD.md)
    python3 gen.py --lowres   same, but square images at scale 1 and small page shots (self-check only; --check rejects it)
    python3 gen.py --check    verify content and layout: the lub-dub grid (16 steps a bar, eight kick hits, lub louder than dub), seconds per beat, per sixteenth step, per bar and per four bars at four tempos (exact
                              fractions, an independent float method and hand-typed values), the tempo map (60, 80, 100, 120 and 60 BPM at bars 1, 5, 9, 13 and 17: section lengths and start times, 80 beats, 61.6 seconds),
                              the average tempo, the triads, pad voicings (MIDI numbers, pitch classes, voice leading) and bass roots, the three automation lanes (points on bar lines inside bars 1 to 21, their durations in
                              seconds from the tempo map), the form map and the piano-roll chart recounted from the data, 'Step N' references, class badges, page references computed from the plan, drawings rendered alone
                              on a transparent ground (no ink within 4 px of the edge), the hero art, files, fonts, fit and overlap, dead space, footer gap, black-box padding, cover and preview edges, banned strings,
                              tpt.json and UPLOAD.md

An ORIGINAL Hudson Beat project (dmp2.ORIGINAL = True, like 063 to 126). Students build a 20-bar piece in Logic Pro on a heartbeat kick: a lub-dub on sixteenth-note steps (the lub louder than the dub), one
heartbeat to the beat, so the tempo IS the heart rate. A tempo map of five sections (rest 60 BPM, walk 80, run 100, race 120, calm 60 BPM, four bars each) makes the same bars last different times (16, 12, 9.6, 8 and
16 seconds, 61.6 in all). A pad on a four-chord loop (C, Am, F, G), a bass and a soft tick follow, and three automation lanes (pad volume, filter cutoff, reverb send) shape the build and the calm. Students also write
a short dedication (one to three sentences) for a friend, a family member or the class on a printed card. No audio ships; no existing song is named or reproduced. The hero is the pre-made heart-and-kick-drum art
(art/hero.png). The shared builder is ../_dmp2_common/dmp2.py (untouched).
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
SLUG = "heartbeat-logic-project"
TITLE = "Heartbeat"
ACCENT = "#2F7FB8"          # this product's single accent: icy blue, a shade deeper than the hero art's blue so small labels read
ACC_LIGHT = "#DCEBF6"
PRICE = "8.00"
CLASSES = 3
GRADES_TEXT = "9–12"
GRADE_SLUGS = ["9th-grade", "10th-grade", "11th-grade", "12th-grade"]
TAGS = ["Valentine's Day", "Winter", "Project-based Learning", "Projects", "Career and Technical Education", "Activities"]     # exact entries of tpt/TAG-OPTIONS.json, none a heading
SUBJECTS = ["Music", "Music Composition", "Computer Science - Technology"]     # all in SUBJECT-OPTIONS.json, none a heading
ANSWER_KEY = None
LISTING_TITLE = "Logic Pro Tempo Changes & Automation Project | Heartbeat Kick Beat | Gr 9-12"
DESC_START = "Tempo changes and automation project for high school music technology:"
DESC_MUST = ["tempo changes", "automation", "heartbeat", "60 BPM", "120 BPM", "20 bars", "61.6 seconds", "Step Sequencer", "low-pass", "Valentine", "dedication", "no audio"]
ZIP_DIR = "Heartbeat in Logic Pro - Hudson Beat"
ZIP_DATE = (2026, 12, 11, 12, 0, 0)
TYPE = "Original Project"
PROJ_LINE = "Music Technology | <i>A heartbeat kick, five tempos and three automation lanes</i> | 3 class periods"
DECK_STRAP = "A tempo and automation project"
REFLECT_ROW = "Dedication &amp; Reflection"
# split so this file never contains them (the --check scan reads every file in this folder)
BANNED_EXTRA = ["Rud" + "olph", "Fro" + "sty", "Gri" + "nch", "Santa Claus " + "Is", "Jingle Bell " + "Rock", "Feliz " + "Navidad",
                "Mari" + "ah Carey", "Spoti" + "fy", "You" + "Tube", "Home " + "Alone", "Nin" + "tendo", "Ro" + "land",
                "Star " + "Wars", "Hans " + "Zimmer", "John " + "Williams", "Harry " + "Potter", "Pix" + "ar", "Lord of the " + "Rings",
                "Ak" + "ai", "Ab" + "leton", "FL " + "Studio", "Sound" + "Cloud", "Tik" + "Tok", "Spl" + "ice", "Ser" + "um", "Ama" + "zon",
                "Hallm" + "ark", "Day" + "tona", "Mas" + "sive", "Sylen" + "th", "Vit" + "al", "Dia" + "na", "Omni" + "sphere", "Auld " + "Lang", "Pro" + "phet",
                "Mini" + "moog", "Jun" + "o", "Ober" + "heim", "Pro " + "Tools", "Audi" + "tion", "Ban" + "dLab", "Pod" + "cast", "Ted" + "x", "TED " + "Talk", "Chat" + "GPT",
                "Ale" + "xa", "Si" + "ri", "Elvis" + " Presley", "Lo-fi " + "Girl", "Chill" + "hop", "Nuj" + "abes", "J " + "Dilla", "Lofi " + "Girl", "Fitb" + "it", "Apple " + "Watch",
                "Mari" + "o", "Ele" + "ven", "Pul" + "se Oximeter"]

# ================================================================ page plan (cover, teacher pages 2-9, student pages 10-22, terms 23)
PLAN = ["cover", "howto", "overview", "setup", "pacing", "tn1", "tn2", "logicref", "example",
        "heart", "tempo", "chords", "auto", "form", "card", "proj1", "proj2", "proj3", "rubric", "vocab", "present", "reflect", "terms"]


def pg(k):
    return PLAN.index(k) + 1


# ================================================================ the music (every number is verified in --check)
F = Fraction
BEATS_BAR = 4
STEPS_BEAT = 4                              # sixteenth-note steps in a beat
BAR_STEPS = BEATS_BAR * STEPS_BEAT          # 16
# the heartbeat: one lub-dub to every beat; the lub on the first step of the beat, the dub on the second, then silence for two steps
LUB_STEPS = [b * STEPS_BEAT for b in range(BEATS_BAR)]            # 0 4 8 12
DUB_STEPS = [b * STEPS_BEAT + 1 for b in range(BEATS_BAR)]        # 1 5 9 13
LUB_VEL, DUB_VEL = 100, 70
COUNTS16 = ["1", "e", "&", "a"] * BEATS_BAR
# the tempo map: (name, first bar, last bar, BPM, what the heart is doing)
SECTIONS = [("REST", 1, 4, 60, "resting"), ("WALK", 5, 8, 80, "walking"), ("RUN", 9, 12, 100, "running"), ("RACE", 13, 16, 120, "racing"), ("CALM", 17, 20, 60, "calming down")]
TOTAL_BARS = 20
TEMPOS = (60, 80, 100, 120)                 # the timing table's rows (the four tempos of the map)
WANT_NOTE = {60: "one beat a second", 80: "", 100: "", 120: "two beats a second"}
LETTERS = "CDEFGAB"
NAT = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
QUAL3 = {"": (0, 4, 7), "m": (0, 3, 7)}     # triads: semitones above the root
ROLE3 = ("root", "3rd", "5th")


def pc_of(name):
    acc = name[1:]
    return (NAT[name[0]] + acc.count("#") - acc.count("b")) % 12


def spell3(root, q):
    """Stack thirds by letter name (root, then every second letter), then give each letter the sharp or flat that puts it the right number of semitones above the root."""
    li, rpc = LETTERS.index(root[0]), pc_of(root)
    out = []
    for k, semi in enumerate(QUAL3[q]):
        L = LETTERS[(li + 2 * k) % 7]
        d = ((rpc + semi) % 12 - NAT[L] + 6) % 12 - 6
        out.append(L + ("#" * d if d > 0 else "b" * -d))
    return out


# the four-chord loop, one bar each: (numeral, root, quality); it plays once in every four-bar section
LOOP = [("I", "C", ""), ("vi", "A", "m"), ("IV", "F", ""), ("V", "G", "")]
SCALE_C = "C D E F G A B".split()
VOICE = {"I": [60, 64, 67], "vi": [60, 64, 69], "IV": [60, 65, 69], "V": [59, 62, 67]}      # pad voicings as MIDI notes (Logic labels 60 as C3)
BASS = {"I": 48, "vi": 45, "IV": 41, "V": 43}                                              # bass roots as MIDI notes
ROLL_RANGE = (57, 70)
BLACK_KEYS = {1, 3, 6, 8, 10}


def chord_name(num):
    for n, r, q in LOOP:
        if n == num:
            return r + q
    raise KeyError(num)


def chord_notes(num):
    for n, r, q in LOOP:
        if n == num:
            return spell3(r, q)
    raise KeyError(num)


def midi_name(m, num):
    """The spelled name of a MIDI note inside a chord of the loop (the note must be a chord tone)."""
    for nm in chord_notes(num):
        if pc_of(nm) == m % 12:
            return nm
    return "?"


def role_of(m, num):
    for i, nm in enumerate(chord_notes(num)):
        if pc_of(nm) == m % 12:
            return i
    return -1


def spb(bpm):
    return F(60, bpm)


def step_s(bpm):
    return spb(bpm) / STEPS_BEAT


def bar_len(bpm):
    return BEATS_BAR * spb(bpm)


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


def bpm_of_bar(b):
    for _, a, z, bpm, _ in SECTIONS:
        if a <= b <= z:
            return bpm
    raise ValueError(b)


def bar_start(b):
    """Seconds from the start to the start of bar b (b may be 21: the end of bar 20). Each bar lasts 240 / BPM at its own tempo."""
    return sum((bar_len(bpm_of_bar(k)) for k in range(1, b)), F(0))


def span_s(a, b):
    """Seconds from the start of bar a to the start of bar b."""
    return bar_start(b) - bar_start(a)


def piece_len():
    return bar_start(TOTAL_BARS + 1)


def beats_total():
    return TOTAL_BARS * BEATS_BAR


def avg_bpm():
    return F(beats_total() * 60) / piece_len()


def sec_len(a, z, bpm):
    return (z - a + 1) * bar_len(bpm)


# ---- the three automation lanes: (name, [(bar position, level 0-100)]); a position of 5 means the start of bar 5, 21 the end of bar 20
AUTO = [("PAD VOLUME", "Volume", [(1, 0), (5, 80), (17, 80), (21, 0)]),
        ("FILTER CUTOFF", "Cutoff", [(1, 15), (5, 15), (13, 100), (17, 100), (21, 15)]),
        ("REVERB SEND", "Send", [(1, 60), (9, 60), (13, 20), (17, 20), (21, 90)])]
# the moves worth timing: (lane index, first point index, what it does)
AUTO_MOVES = [(0, 0, "Pad fades in"), (1, 1, "Filter opens"), (2, 1, "Reverb drops"), (0, 2, "Pad fades out")]
# which sections each instrument lane plays in (lane name: bar spans)
LANES = [("HEART", [(1, 20)]), ("PAD", [(1, 20)]), ("BASS", [(5, 16)]), ("TICK", [(9, 16)])]
FORM_LANES = ["TEMPO"] + [n for n, _ in LANES]

# ================================================================ the project text (original; students read these pages)
THEME = ("A heartbeat is the oldest beat there is: a steady lub-dub that speeds up when you run and slows when you rest. Students build a piece on one in Logic Pro. The kick plays the heartbeat, one lub-dub to every beat, "
         "so the tempo in BPM is the heart rate: 60 BPM is 60 heartbeats a minute. A tempo map goes from rest (60 BPM) through a walk (80), a run (100) and a race (120) and back to calm (60), "
         "and three automation lanes shape the build and the calm. The piece is 20 bars, 61.6 seconds. Students also write a short dedication of one to three sentences on a printed card.")
THEME_NOTE = ("February brings Valentine’s Day, the occasion for this project, not its whole content: a heartbeat, a tempo map and automation work on any day. The dedication (page @CARD) can go to a friend, a family member, "
              "a teacher, a team or the whole class, and nobody is asked to write to a romantic partner or to share anything personal. Cards stay private unless the student chooses to share. "
              "The tempos are musical choices, not medical facts. The kit contains no recording and no copyrighted tune or lyric: every chart, groove and sentence starter is original.")
OVERVIEW = ("Build a heartbeat piece in Logic Pro. Students program a lub-dub kick on sixteenth-note steps, one heartbeat to every beat, with the lub louder than the dub. They draw a tempo map that moves from 60 to 80, 100, 120 and back to 60 BPM "
            "at bars 1, 5, 9, 13 and 17, and work out how many seconds each section lasts. A pad plays a four-chord loop (C, Am, F, G) with a bass, and three automation lanes (pad volume, filter cutoff, reverb send) build the excitement and then calm it. "
            "The form is 20 bars, 61.6 seconds. Students write a short dedication on a card, bounce and present. Nobody needs to read notation.")
GOALS = ["Program a heartbeat kick on a sixteenth-note grid, a lub on step 1 and a dub on step 2 of every beat, and explain why BPM is also a heart rate",
         "Build a tempo map with tempo changes (60, 80, 100, 120 and 60 BPM) and calculate seconds per beat, per bar and per section, such as 4 bars at 80 BPM = 12 seconds",
         "Draw automation for volume, filter cutoff and reverb send, and say how long each move lasts in seconds when the tempo changes underneath it",
         "Arrange 20 bars, 61.6 seconds, and write a short dedication for someone you care about"]
VOCAB = [("Tempo", "How fast the beat goes, in beats per minute (BPM); at 60 BPM a beat is one second"),
         ("Tempo change", "A new BPM that starts at a chosen bar, so the same bars last a different number of seconds"),
         ("Sixteenth-note step", "A quarter of a beat: four steps make a beat and sixteen make a bar of 4/4"),
         ("Velocity", "How hard a note is played, from 1 to 127; the lub is louder than the dub"),
         ("Automation", "A control moving over time as you drew or recorded it, such as a volume or a filter"),
         ("Automation point", "A dot on an automation line that sets a value at a bar position; lines join the dots"),
         ("Low-pass filter", "A filter that lets lows through and cuts highs; its cutoff is where the cutting starts"),
         ("Send", "How much of a track goes to a shared effect such as a reverb; more send is a more spacious sound")]
REQS = ["Program a one-bar heartbeat on 16 steps: a lub on steps 1, 5, 9 and 13 and a dub on steps 2, 6, 10 and 14, the lub louder (page @HEART)",
        "Draw a tempo map with five tempo changes: 60 BPM at bar 1, 80 at bar 5, 100 at bar 9, 120 at bar 13 and 60 at bar 17, and check the time at each (page @TEMPO)",
        "Play the loop C, Am, F, G on a pad, one chord a bar, with a bass that plays each root (page @CHORDS)",
        "Draw three automation lanes: pad volume, filter cutoff and reverb send, using the points on the automation page (page @AUTO)",
        "Arrange 20 bars, 61.6 seconds: the heartbeat all the way, the bass from bar 5 to 16, a soft tick from bar 9 to 16, and bounce your piece (page @FORM)",
        "Write your dedication on the card (page @CARD)",
        "Complete the reflection and present your piece (pages @PRESENT and @REFLECT)"]
FILE_NAME = "“Your Name – Heartbeat”"
STEP_NAMES = ["Build the heartbeat", "Set the tempo map", "Add the pad and bass", "Draw the automation", "Layer the form", "Check, write and bounce", "Present &amp; get feedback"]
STEPS = ["<b>Build the heartbeat</b> — Program a one-bar lub-dub on 16 steps with a louder lub and a softer dub, and loop it (page @HEART)",
         "<b>Set the tempo map</b> — Add tempo changes at bars 5, 9, 13 and 17 to make 60, 80, 100, 120 and 60 BPM, then check the time at each (page @TEMPO; quick reference: page @LOGICREF)",
         "<b>Add the pad and bass</b> — Play C, Am, F and G on a soft pad, one chord a bar, and give the bass each root (page @CHORDS)",
         "<b>Draw the automation</b> — Automate pad volume, filter cutoff and reverb send with the points on the plan (page @AUTO)",
         "<b>Layer the form</b> — Copy the four-bar loop through bar 20, add the bass from bar 5 to 16 and the tick from bar 9 to 16 (page @FORM)",
         "<b>Check, write and bounce</b> — Check the section times and the levels, write your dedication card and bounce (pages @FORM and @CARD)",
         "<b>Present &amp; get feedback</b> — Write three questions for classmates. Play your piece, point out the tempo changes and the automation, "
         "and answer at least 2 of each classmate’s questions. Then reflect (page @REFLECT)."]
TIPS = ["Count one lub-dub on every beat out loud while you tap the desk: it keeps the heartbeat even when the tempo changes.",
        "Keep the heartbeat strong and everything else softer: the kick is the heart and the other parts sit around it.",
        "Check the time at each section start before you automate anything, so you know the bars are in the right place.",
        "Change one thing at a time and listen after each change, so you know what it did."]
CHECK = ["Bounced .mp3 or .wav of your 20 bars, about 61.6 seconds long",
         "Zipped .logicx project file handed in",
         f"Files named correctly: {FILE_NAME}",
         "Dedication card done: one to three sentences",
         "Rubric self-score done (page @RUBRIC)",
         "I can say my five tempos and how long the piece lasts"]
RUBRIC_NOTE = "Each category is scored 1–5. Score yourself first; the final grade is the average of your score and your teacher’s."
LEVELS = [1, 2, 3, 4, 5]
RUBRIC = [
    ("Heartbeat & Rhythm", ["No heartbeat pattern", "A kick pattern, but the lub and dub are not on the right steps", "A lub-dub on steps 1, 2, 5, 6, 9, 10, 13 and 14 of the bar",
                            "The lub-dub is correct and the lub is louder than the dub", "Correct, even and well chosen, and you can say each step’s length in seconds"]),
    ("Tempo Map & Timing", ["No tempo changes", "Some tempos are missing or at the wrong bars", "60, 80, 100, 120 and 60 BPM at bars 1, 5, 9, 13 and 17",
                            "The map is correct and you can give each section’s length in seconds", "The map is correct, the 61.6 seconds is checked in Logic, and you can explain why the average tempo is not 84"]),
    ("Automation", ["No automation", "One lane, or points in the wrong place", "Pad volume, filter cutoff and reverb send are all drawn from the plan",
                    "All three lanes are smooth and you can say how long each move lasts", "The lanes shape the piece, and you can explain how the tempo changes their length in seconds"]),
    ("Form & Mix", ["No arrangement", "Fewer than 20 bars, or parts missing", "20 bars, about 61.6 seconds, with the heartbeat, pad, bass and tick in place",
                    "Correct form and clear levels, with the heartbeat easy to hear", "A balanced mix; every part can be heard; the ending feels finished"]),
    ("Dedication & Reflection", ["Card or reflection missing", "A card with a name only, or a thin reflection", "A dedication of one to three sentences and a completed reflection",
                                 "A warm, specific dedication and a thoughtful reflection", "A dedication that fits the mood of the music, and an insightful reflection"]),
]
RUBRIC_TOTAL = 25
RUBRIC_SHORT = ["A correct lub-dub with a louder lub",
                "Five tempos at the right bars; 61.6 seconds checked",
                "Three smooth lanes, timed in seconds",
                "A balanced mix and a finished ending",
                "A fitting dedication and an insightful reflection"]
RUBRIC_SLIDE_LINE = "Scored 1–5 · final grade = average of your score and mine, out of 25"
RUBRIC_ROW_PITCH = 0.86
RUBRIC_LINE_Y = 6.3

# ================================================================ teacher notes
TN_REINFORCES = ("Teaches tempo and automation by making them audible. Students program a heartbeat on a sixteenth-note grid, change the tempo across five sections and work out what every change does to the seconds, "
                 "then draw automation for volume, filter cutoff and reverb send and see how the tempo stretches or squeezes each move, all in Logic Pro. "
                 "A short dedication card gives the music a person to be for.")
STRUGGLES = ["The heartbeat sounds like a march or a drum roll: check that the lub is on step 1 and the dub on step 2 of every beat, and that steps 3 and 4 are empty (page @HEART).",
             "The tempo jumps are in the wrong place or the piece is the wrong length: check that the changes sit exactly on the first beat of bars 5, 9, 13 and 17 and add up the section times (page @TEMPO).",
             "The pad or bass sounds muddy or wrong: compare the notes with the voicing chart and keep the pad above the bass (page @CHORDS).",
             "The automation does nothing or jumps: check that the lane is showing the right parameter, that the track is in Read mode and that the points sit at the bars on the plan (page @AUTO)."]
VAR_EASY = ("Keep the heartbeat and the tempo map, use a Session Player (a Keyboard Player and a Bass Player) for the pad chords and the bass, automate only the pad volume, and bounce 12 bars if time runs short: "
            "rest, walk and run (page " + str(pg("form")) + ").")
VAR_HARD = ("Turn bars 9 to 12 into a ramp: the tempo rises smoothly from 100 BPM at bar 9 to 120 BPM at bar 13 instead of jumping. Those four bars then last between 8 and 9.6 seconds, never longer than at 100 BPM or shorter than at 120. "
            "Check the real time in Logic. Or add a fourth automation lane such as pan (page " + str(pg("auto")) + ").")
RESOURCES = [("Heartbeat and tempo pages (pages @HEART and @TEMPO)",
              "A 16-step lub-dub grid, seconds per beat, step, bar and section at four tempos, the tempo map with section start times, and a bar-view against seconds-view drawing."),
             ("Chords page (page @CHORDS)",
              "A piano-roll chart of the pad voicings for C, Am, F and G with MIDI numbers, how far each note moves and the bass notes."),
             ("Automation page (page @AUTO)",
              "Three automation lanes with their points, how long each move lasts in seconds, and Logic Pro steps hedged where versions differ."),
             ("Form and card pages (pages @FORM and @CARD)",
              "A 20-bar map with section times in seconds, the layer plan, and the dedication card with sentence starters and rules."),
             ("Worked example and Logic quick reference (pages @EXAMPLE and @LOGICREF)",
              "An invented plan with a dedication and the timings, and where to find each tool, hedged where versions differ.")]
TN_NOTE = ("A good listening day: play each piece and ask the class two questions. Where did the tempo change, and could you feel the heart speed up before you could say the number? Which automation move do you hear first? "
           "If a student is lost, count the bars together on the form map. This kit includes no recordings and reproduces no existing song.")
GRADING = ["The rubric: five categories, each scored 1–5, /25 (page @RUBRIC). Students score themselves first; the final grade is the "
           "average of their score and yours.",
           "Heartbeat & Rhythm (rubric row 1): open the Step Sequencer or the Piano Roll and compare the steps and velocities with the grid (page @HEART).",
           "Tempo Map & Timing (rubric row 2): open the tempo track, check the five tempos at bars 1, 5, 9, 13 and 17, and ask for the length of each section in seconds (page @TEMPO).",
           "Automation (rubric row 3): show the three lanes, play them in Read mode and compare the points with the plan; ask how long each move lasts (page @AUTO).",
           "Form & Mix (rubric row 4): play the bounce, check 20 bars and about 61.6 seconds, the layers and the levels (page @FORM).",
           "Dedication & Reflection (rubric row 5): the dedication card, the feedback questions and the Reflection page are the evidence (pages @CARD and @REFLECT)."]

SONG_NOTE = ("No audio, recordings, lyrics, notation, presets or Logic project files are included, and no existing song is reproduced. Students make every sound themselves. "
             "The charts, grids, tempo map, automation plan, sentence starters and the worked example are original to this kit.")
VOICE_NOTE = ("Every chart and groove in this kit is original, and the chords themselves are general music theory. Students use only Logic’s own sounds, kits and instruments, "
              "and they write their own dedication. They do not copy an existing song, melody or lyric, and no song is named in this kit.")
CREDITS = ["The heartbeat, tempo, chords, automation, form and card pages, the charts, the checklists and the worked example: original work, Hudson Beat. "
           "The numbers are computed in code and checked. No recording, notation of an existing song, preset or published patch is included.",
           "The cover illustration is a pre-made drawing of a heart and a bass drum; the other drawings are made in code (the heartbeat grid, the tempo map, the bar and seconds views, the piano-roll chart, the automation lanes and the form map). "
           "No audio, video, album art, screenshots, presets or templates from other sources are included. No student work is included."]
LOGIC_INTRO = ("Where to find the tools Heartbeat is likely to use. Demonstrate what your class needs on Classes 1 and 2 and then "
               "let students work. Names are from current Logic Pro versions; labels move between versions, so check yours.")
LOGIC_REF = [("Project and tempo", "File › New…, then a Software Instrument track. Set the project tempo in the control bar to 60 BPM and keep the time signature at 4/4. "
              "If your version has Smart Tempo, set the project’s tempo mode to Keep (if your version offers it), so nothing you do changes your tempo map."),
             ("Tempo track", "Open the Global Tracks (the Global Tracks button or the Track menu, if your version has it) and show the Tempo track. Click the tempo line at the start of bar 5 to add a point and set it to 80 BPM; then 100 at bar 9, 120 at bar 13 and 60 at bar 17. "
              "Some versions draw a slope between two points instead of a jump: if you see one, add the new tempo just before the bar line. The Tempo List, if your version has it, lets you type exact values."),
             ("Checking the time", "Set a ruler or the control bar to show time as well as bars (a ruler’s shortcut menu or the display’s settings, if your version has them). Bar 5 should read 16 seconds, bar 9 about 28 seconds, bar 13 about 37.6 seconds and bar 17 about 45.6 seconds; "
              "the end of bar 20 should read about 61.6 seconds."),
             ("Drum Machine Designer and Step Sequencer", "Add a Software Instrument track and choose Drum Machine Designer (or a Drum Kit Designer kit) with a deep, round kick. Open the Step Sequencer (if your version has it), set the step rate to 1/16 and the length to 16 steps, "
              "and click steps 1, 2, 5, 6, 9, 10, 13 and 14 in the kick row. Drag each step’s bar to set its velocity: about 100 for the lub and about 70 for the dub."),
             ("The Piano Roll alternative", "No Step Sequencer? Double-click a MIDI region to open the Piano Roll, set the grid to 1/16, draw one short kick note on each of the eight steps and lower the velocity of the dubs. "
              "Logic shows MIDI note 60 as C3. MIDI parts follow every tempo change on their own."),
             ("Pad and bass", "Add a Software Instrument track and pick a soft pad from the Library (Alchemy has pad sounds, if your version has it). In the Piano Roll, draw the notes from the chart, each four beats long. "
              "For the bass use a bass instrument or a Bass Player Session Player that follows the chords (if your version has it); keep it simple and soft."),
             ("Automation", "Press A to show automation (or use the Automation button in the toolbar), then choose a parameter from the menu on the track’s lane, such as Volume. Click the line to add a point and drag it to the level you want. "
              "Set the track’s automation mode to Read to play it back (Touch or Latch record your moves, if your version has them)."),
             ("Filter cutoff and reverb send", "For the cutoff, use the cutoff control of the pad’s own filter (Alchemy has one, if your version has it) or a plug-in with a low-pass or high-cut filter: pick its Cutoff in the same menu. "
              "For the reverb, click an empty Send slot on the pad’s channel strip and choose a bus (Logic can add a reverb on it, such as ChromaVerb or Space Designer, if your version has them), then automate that send."),
             ("Mix and bounce", "Open the Mixer (key command X, if your version has it) and keep the master’s peaks below 0 dBFS. Audio regions do not follow tempo changes on their own, so keep this project to software instruments. "
              "Then File › Bounce › Project or Section (Command-B), MP3 or WAV, from bar 1 to the end of bar 20. In Finder, Control-click the .logicx and choose Compress.")]
PRESENT_CHECK = [f"Files named {FILE_NAME}; the .mp3 or .wav and the zipped .logicx handed in",
                 "Reflection page done (page @REFLECT)", "Three questions for classmates written",
                 "Rubric self-score done (page @RUBRIC)"]
VOCAB_PROMPT = "Where it shows up in my piece:"
TN1_EXTRA = (
    '<div class="box acc-b" style="margin-top:4pt"><span class="k">Where this kit helps with each struggle</span><ul style="margin:0">'
    '<li style="font-size:11.6pt;margin-bottom:3pt">A heartbeat that sounds wrong: the heartbeat page (page @HEART) draws the 16 steps and gives each step’s length in seconds.</li>'
    '<li style="font-size:11.6pt;margin-bottom:3pt">Tempo changes in the wrong place: the tempo page (page @TEMPO) shows the map and every section’s start time.</li>'
    '<li style="font-size:11.6pt;margin-bottom:3pt">A muddy pad or bass: the chords page (page @CHORDS) charts every note and counts how far each one moves.</li>'
    '<li style="font-size:11.6pt;margin-bottom:0">Automation that does nothing: the automation page (page @AUTO) lists each lane’s points and how long each move lasts.</li></ul></div>')
TN1_SIZE = 11.6
PROJ_SIZE = 10.9
VOCAB_GAP = 5
LOGIC_SIZE = 9.6
PROJ1_EXTRA = ""
RUBRIC_EXTRA = ('<div class="box acc-b" style="margin-top:4pt;padding:4pt 10pt"><span class="k">Evidence to look at</span>'
                '<p style="margin:0;font-size:9.2pt;line-height:1.3">Heartbeat &amp; Rhythm: page @HEART. Tempo Map &amp; Timing: page @TEMPO. Automation: page @AUTO. '
                'Form &amp; Mix: pages @CHORDS and @FORM. Dedication &amp; Reflection: pages @CARD, @PRESENT and @REFLECT.</p></div>')

# ================================================================ the worked example: an invented plan
EX_WEAK = "I will make a fast song with a drum that gets faster. I will make it loud and copy a beat I like from the radio."
EX_STRONG = (f"My piece is a heartbeat in 4/4 that starts at 60 BPM, so a beat is 1 second and a bar is 4 seconds. The kick plays a lub on step 1 and a dub on step 2 of every beat, the lub at velocity 100 and the dub at 70. "
             f"Every four bars the tempo steps up: 80 BPM at bar 5 (a bar is 3 seconds), 100 at bar 9 (2.4 seconds) and 120 at bar 13 (2 seconds), then it drops back to 60 at bar 17. "
             f"So the sections last 16, 12, 9.6, 8 and 16 seconds, and the 20 bars last 61.6 seconds. A pad plays C, Am, F and G, one chord a bar. The filter cutoff opens over bars 5 to 12, "
             f"which takes 12 + 9.6 = 21.6 seconds, and the pad fades out over bars 17 to 20, 16 seconds.")
EX_CARD = "For my little brother, who waits for me after practice every day. This one is for the walks home. Thanks for being my favorite listener."
EX_QUESTIONS = ["Could you feel the heart speed up before the tempo reached 120?",
                "Which automation move did you notice first?",
                "Did the calm at the end feel like a rest?"]
EX_NOTE = ("the heartbeat stays the same pattern while the tempo moves, the automation follows the bars, and the loop repeats once in every section so a listener can follow it")



# ================================================================ drawings (all in code except the hero, labels logged for the fit check)
TINT = {60: ("#fff", "#000"), 80: (ACC_LIGHT, "#000"), 100: ("#9CC4E4", "#000"), 120: (ACCENT, "#fff")}      # section fill and text colour by tempo: the faster, the bluer


def beat_body(name="beat", W=1500):
    """One bar of the heartbeat on 16 sixteenth-note steps (1 e & a, four times): a lub on the first step of every beat and a dub on the second, then two empty steps; the velocity of every hit below."""
    out = []
    gl = 250
    gw = W - gl - 10
    cw = gw / BAR_STEPS
    top, rh = 52, 74
    vtop, vh = top + rh + 26, 110
    for beat in range(BEATS_BAR):
        out.append(D.t_(gl + (beat * 4 + 2) * cw, 34, f"beat {beat + 1}", 26, 700))
        D.lab(name + " beats", "beat 4", 26, 4 * cw - 20)
    out.append(D.t_(gl - 16, top + 48, "HEARTBEAT", 28, 700, anchor="end"))
    D.lab(name + " lanes", "HEARTBEAT", 28, gl - 24)
    for t in range(BAR_STEPS):
        x = gl + t * cw
        out.append(f'<rect x="{x:.1f}" y="{top}" width="{cw:.1f}" height="{rh}" fill="{"#EDEDED" if (t // 4) % 2 == 0 else "#fff"}" stroke="#000" stroke-width="{3 if t % 4 == 0 else .9}"/>')
        if t in LUB_STEPS:
            out.append(f'<rect class="lub" x="{x + 6:.1f}" y="{top + 8}" width="{cw - 12:.1f}" height="{rh - 16}" rx="8" fill="{ACCENT}" stroke="#000" stroke-width="3"/>')
            out.append(D.t_(x + cw / 2, top + 47, "lub", 25, 700, fill_="#fff"))
            D.lab(name + " hits", "lub", 25, cw - 22)
        elif t in DUB_STEPS:
            out.append(f'<rect class="dub" x="{x + 6:.1f}" y="{top + 8}" width="{cw - 12:.1f}" height="{rh - 16}" rx="8" fill="#000" stroke="#000" stroke-width="3"/>')
            out.append(D.t_(x + cw / 2, top + 47, "dub", 25, 700, fill_="#fff"))
            D.lab(name + " hits", "dub", 25, cw - 22)
    out.append(f'<rect x="{gl}" y="{top}" width="{gw:.1f}" height="{rh}" fill="none" stroke="#000" stroke-width="4"/>')
    # the velocity lane: bar height = velocity
    out.append(D.t_(gl - 16, vtop + vh * 0.5, "VELOCITY", 28, 700, anchor="end"))
    D.lab(name + " lanes", "VELOCITY", 28, gl - 24)
    out.append(f'<rect x="{gl}" y="{vtop}" width="{gw:.1f}" height="{vh}" fill="#fff" stroke="#000" stroke-width="3"/>')
    for t in range(BAR_STEPS):
        x = gl + t * cw
        if t in LUB_STEPS or t in DUB_STEPS:
            v = LUB_VEL if t in LUB_STEPS else DUB_VEL
            hh = v / 127 * (vh - 16)
            out.append(f'<rect class="vbar" x="{x + 16:.1f}" y="{vtop + vh - 6 - hh:.1f}" width="{cw - 32:.1f}" height="{hh:.1f}" rx="3" fill="{ACCENT if t in LUB_STEPS else "#000"}" stroke="#000" stroke-width="2.5"/>')
            out.append(D.t_(x + cw / 2, vtop + vh - 6 - hh + 27, str(v), 20, 700, "Oswald", fill_="#fff"))
            D.lab(name + " vel", "100", 20, cw - 36)
    for t in range(BAR_STEPS):
        out.append(D.t_(gl + (t + .5) * cw, vtop + vh + 34, COUNTS16[t], 28 if t % 4 == 0 else 24, 700 if t % 4 == 0 else 500, fill_="#000" if t % 4 == 0 else "#666"))
    cap = "One lub-dub to every beat: 8 hits a bar, and the lub is louder than the dub"
    out.append(D.t_(gl + gw / 2, vtop + vh + 80, cap, 26, 600, "Source Sans 3"))
    D.lab(name + " cap", cap, 26, gw)
    return padded("".join(out), W, vtop + vh + 94, 16)


def tempo_body(name="tempo", W=1500):
    """The tempo map: BPM against bars, a flat stretch for every section and a jump at bars 5, 9, 13 and 17, with the seconds at which each section starts."""
    out = []
    gl = 150
    gw = W - gl - 20
    bw = gw / TOTAL_BARS
    st, sh = 0, 46
    py0, ph = 78, 240               # plot top and height
    lo, hi = 40, 130

    def y_of(bpm):
        return py0 + ph * (hi - bpm) / (hi - lo)
    for nm, a, z, bpm, what in SECTIONS:
        x, w = gl + (a - 1) * bw, (z - a + 1) * bw
        out.append(f'<rect class="sec" x="{x + 2:.1f}" y="{st}" width="{w - 4:.1f}" height="{sh}" rx="10" fill="#000"/>')
        out.append(D.t_(x + w / 2, st + 33, nm, 26, 700, fill_="#fff"))
        D.lab(name + " sections", nm, 26, w - 20)
    for v in TEMPOS:
        y = y_of(v)
        out.append(f'<line x1="{gl}" y1="{y:.1f}" x2="{gl + gw:.1f}" y2="{y:.1f}" stroke="#999" stroke-width="1.4" stroke-dasharray="8 7"/>')
        out.append(D.t_(gl - 16, y + 9, str(v), 28, 700, anchor="end"))
        D.lab(name + " axis", "120", 28, gl - 24)
    out.append(D.t_(gl - 16, py0 - 14, "BPM", 22, 500, anchor="end", fill_="#555"))
    for k in range(TOTAL_BARS + 1):
        x = gl + k * bw
        major = k % 4 == 0
        out.append(f'<line x1="{x:.1f}" y1="{py0}" x2="{x:.1f}" y2="{py0 + ph + (8 if major else 0)}" stroke="{"#000" if major else "#ccc"}" stroke-width="{3 if major else 1.2}"/>')
    out.append(f'<rect x="{gl}" y="{py0}" width="{gw:.1f}" height="{ph}" fill="none" stroke="#000" stroke-width="3"/>')
    prev = None
    for nm, a, z, bpm, what in SECTIONS:
        x0, x1 = gl + (a - 1) * bw, gl + z * bw
        y = y_of(bpm)
        if prev is not None:
            out.append(f'<line class="jump" x1="{x0:.1f}" y1="{y_of(prev):.1f}" x2="{x0:.1f}" y2="{y:.1f}" stroke="{ACCENT}" stroke-width="7" stroke-linecap="round"/>')
        out.append(f'<line class="plat" x1="{x0 + 3:.1f}" y1="{y:.1f}" x2="{x1 - 3:.1f}" y2="{y:.1f}" stroke="{ACCENT}" stroke-width="12" stroke-linecap="round"/>')
        out.append(D.t_((x0 + x1) / 2, y - 18 if bpm != 120 else y + 46, f"{bpm} BPM", 30, 700, fill_="#000" if bpm != 120 else "#000"))
        D.lab(name + " plat", "120 BPM", 30, (z - a + 1) * bw - 24)
        prev = bpm
    # bar numbers and the seconds at which each section starts
    yb = py0 + ph + 34
    for k, (nm, a, z, bpm, what) in enumerate(SECTIONS):
        x = gl + (a - 1) * bw
        out.append(D.t_(x, yb, f"bar {a}", 24, 700))
        out.append(D.t_(x, yb + 32, f"{fmt(bar_start(a))} s", 26, 600, "Source Sans 3", fill_=ACCENT))
        D.lab(name + " starts", "bar 17", 24, 4 * bw - 20)
        D.lab(name + " starts", "45.6 s", 26, 4 * bw - 20)
    x = gl + TOTAL_BARS * bw
    out.append(D.t_(x - 4, yb, "end", 24, 700, anchor="end"))
    out.append(D.t_(x - 4, yb + 32, f"{fmt(piece_len())} s", 26, 600, "Source Sans 3", fill_=ACCENT, anchor="end"))
    cap = "A tempo change starts on the first beat of a bar and holds until the next one"
    out.append(D.t_(gl + gw / 2, yb + 82, cap, 26, 400, "Source Sans 3"))
    D.lab(name + " cap", cap, 26, gw)
    return padded("".join(out), W, yb + 96, 16)


def scale_body(name="scale", W=1500):
    """The same 20 bars twice: in bars (every bar the same width) and in seconds (a bar as wide as it lasts), coloured by tempo."""
    out = []
    gl = 210
    gw = W - gl - 14
    bw = gw / TOTAL_BARS
    sw = gw / float(piece_len())
    ry = [46, 156]
    rh = 84
    out.append(D.t_(gl - 18, ry[0] + 52, "IN BARS", 30, 700, anchor="end"))
    out.append(D.t_(gl - 18, ry[1] + 52, "IN SECONDS", 30, 700, anchor="end"))
    D.lab(name + " rows", "IN SECONDS", 30, gl - 24)
    for nm, a, z, bpm, what in SECTIONS:
        fill, txt = TINT[bpm]
        xb, wb = gl + (a - 1) * bw, (z - a + 1) * bw
        out.append(D.t_(xb + wb / 2, 30, f"{nm} · {bpm} BPM", 24, 700))
        D.lab(name + " heads", "RACE · 120 BPM", 24, wb - 12)
        for b in range(a, z + 1):
            out.append(f'<rect class="bbar" x="{gl + (b - 1) * bw + 1:.1f}" y="{ry[0]}" width="{bw - 2:.1f}" height="{rh}" fill="{fill}" stroke="#000" stroke-width="2.4"/>')
            out.append(D.t_(gl + (b - .5) * bw, ry[0] + 52, str(b), 22, 600, fill_=txt))
            x0 = gl + float(bar_start(b)) * sw
            wsec = float(bar_len(bpm)) * sw
            out.append(f'<rect class="sbar" x="{x0 + 1:.1f}" y="{ry[1]}" width="{wsec - 2:.1f}" height="{rh}" fill="{fill}" stroke="#000" stroke-width="2.4"/>')
            out.append(D.t_(x0 + wsec / 2, ry[1] + 52, str(b), 20 if bpm == 120 else 22, 600, fill_=txt))
        xs0 = gl + float(bar_start(a)) * sw
        xs1 = gl + float(bar_start(z + 1)) * sw
        out.append(f'<polygon points="{xb:.1f},{ry[0] + rh + 2} {xb + wb:.1f},{ry[0] + rh + 2} {xs1:.1f},{ry[1] - 2} {xs0:.1f},{ry[1] - 2}" fill="{ACC_LIGHT}" fill-opacity=".55" stroke="none"/>')
        out.append(D.t_((xs0 + xs1) / 2, ry[1] + rh + 40, f"{fmt(sec_len(a, z, bpm))} s", 28, 700))
        D.lab(name + " secs", "9.6 s", 28, float(sec_len(a, z, 120)) * sw - 16)
    # axis ticks at section boundaries in the seconds row
    for nm, a, z, bpm, what in SECTIONS:
        x = gl + float(bar_start(a)) * sw
        out.append(f'<line x1="{x:.1f}" y1="{ry[1] + rh}" x2="{x:.1f}" y2="{ry[1] + rh + 12}" stroke="#000" stroke-width="3"/>')
    out.append(f'<line x1="{gl + gw:.1f}" y1="{ry[1] + rh}" x2="{gl + gw:.1f}" y2="{ry[1] + rh + 12}" stroke="#000" stroke-width="3"/>')
    cap = f"Every bar is 4 beats. At 60 BPM it lasts 4 s; at 120 BPM it lasts 2 s. Total: {fmt(piece_len())} s"
    out.append(D.t_(gl + gw / 2, ry[1] + rh + 90, cap, 26, 400, "Source Sans 3"))
    D.lab(name + " cap", cap, 26, gw)
    return padded("".join(out), W, ry[1] + rh + 106, 16)


def roll_body(name="roll", W=1500):
    """A piano-roll chart of the four-bar loop: pitch rows, a column for every beat, the chord names on top and every pad note labelled with its letter.
    Roots are blue, thirds and fifths white. The note rectangles carry class 'pn' so --check can recount them."""
    out = []
    lo, hi = ROLL_RANGE
    T = len(LOOP) * BEATS_BAR
    gl, rh = 196, 26
    nr = hi - lo + 1
    gw = W - gl - 8
    px = gw / T
    band_h, num_h = 52, 34
    gy = band_h + num_h + 10
    gh = nr * rh
    scale_pcs = {pc_of(n) for n in SCALE_C}
    pcname = {pc_of(n): n for n in SCALE_C}
    for m in range(hi, lo - 1, -1):
        y = gy + (hi - m) * rh
        pc = m % 12
        fill = "#E3EFF8" if pc in scale_pcs else ("#EDEDED" if pc in BLACK_KEYS else "#fff")
        out.append(f'<rect x="{gl}" y="{y}" width="{gw:.1f}" height="{rh}" fill="{fill}" stroke="#bdbdbd" stroke-width="1"/>')
        if pc in scale_pcs:
            lbl = f"{pcname[pc]} {m}"
            out.append(D.t_(gl - 12, y + rh * 0.78, lbl, 20, 500, anchor="end"))
            D.lab(name + " rows", lbl, 20, gl - 18)
    for t in range(T + 1):
        x = gl + t * px
        if t % BEATS_BAR == 0:
            out.append(f'<line x1="{x:.1f}" y1="{gy - 6}" x2="{x:.1f}" y2="{gy + gh}" stroke="#000" stroke-width="3.4"/>')
        else:
            out.append(f'<line x1="{x:.1f}" y1="{gy}" x2="{x:.1f}" y2="{gy + gh}" stroke="#999" stroke-width="1.2"/>')
    out.append(f'<rect x="{gl}" y="{gy}" width="{gw:.1f}" height="{gh}" fill="none" stroke="#000" stroke-width="2.4"/>')
    for i, (num, root, q) in enumerate(LOOP):
        x = gl + i * BEATS_BAR * px
        w = BEATS_BAR * px
        fill = ACC_LIGHT if i % 2 == 0 else "#fff"
        out.append(f'<rect class="band" x="{x + 2:.1f}" y="2" width="{w - 4:.1f}" height="{band_h}" rx="8" fill="{fill}" stroke="#000" stroke-width="3"/>')
        out.append(f'<text x="{x + w / 2:.1f}" y="40" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="34" class="chordname">{chord_name(num)}</text>')
        out.append(D.t_(x + w / 2, band_h + num_h - 6, num, 22, 700, fill_="#000"))
        D.lab(name + " chords", "Am", 34, w - 24)
    for i, (num, root, q) in enumerate(LOOP):
        for m in VOICE[num]:
            x = gl + i * BEATS_BAR * px + 2
            y = gy + (hi - m) * rh + 3
            role = role_of(m, num)
            fill, txt = (ACCENT, "#fff") if role == 0 else ("#fff", "#000")
            out.append(f'<rect class="pn" x="{x:.1f}" y="{y}" width="{BEATS_BAR * px - 4:.1f}" height="{rh - 6}" rx="4" fill="{fill}" stroke="#000" stroke-width="3"/>')
            out.append(f'<text x="{x + 12:.1f}" y="{y + rh - 7}" font-family="Oswald" font-weight="700" font-size="19" fill="{txt}" class="pnl">{midi_name(m, num)}</text>')
    for t in range(T):
        out.append(D.t_(gl + (t + .5) * px, gy + gh + 28, str(t % BEATS_BAR + 1), 18, 700 if t % BEATS_BAR == 0 else 500, fill_="#000" if t % BEATS_BAR == 0 else "#555"))
    return padded("".join(out), W, gy + gh + 36, 16)


def auto_body(name="auto", W=1500):
    """The three automation lanes over the 20 bars: a box for each lane, its points joined by a line, and the section names above. A point at position p sits at the start of bar p (21 is the end of bar 20)."""
    out = []
    gl = 250
    gw = W - gl - 24
    bw = gw / TOTAL_BARS
    sh, top = 44, 60
    lh, lg = 100, 28

    def lane_y(r):
        return top + r * (lh + lg)
    for nm, a, z, bpm, what in SECTIONS:
        x, w = gl + (a - 1) * bw, (z - a + 1) * bw
        out.append(f'<rect class="sec" x="{x + 2:.1f}" y="0" width="{w - 4:.1f}" height="{sh}" rx="10" fill="#000"/>')
        out.append(D.t_(x + w / 2, 31, f"{nm} · {bpm}", 24, 700, fill_="#fff"))
        D.lab(name + " sections", "RACE · 120", 24, w - 16)
    for r, (ln, par, pts) in enumerate(AUTO):
        y = lane_y(r)
        out.append(f'<rect x="{gl}" y="{y}" width="{gw:.1f}" height="{lh}" fill="#fff" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(gl - 16, y + 46, ln, 28, 700, anchor="end"))
        out.append(D.t_(gl - 16, y + 78, f"parameter: {par}", 22, 400, "Source Sans 3", anchor="end", fill_="#444"))
        D.lab(name + " lanes", ln, 28, gl - 24)
        D.lab(name + " lanes", "parameter: Volume", 22, gl - 24)
        for k in range(1, TOTAL_BARS):
            x = gl + k * bw
            out.append(f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{y + lh}" stroke="{"#000" if k % 4 == 0 else "#ddd"}" stroke-width="{2.6 if k % 4 == 0 else 1}"/>')
        poly = " ".join(f"{gl + (p - 1) * bw:.1f},{y + 12 + (lh - 24) * (1 - v / 100):.1f}" for p, v in pts)
        out.append(f'<polyline class="line" points="{poly}" fill="none" stroke="{ACCENT}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>')
        for p, v in pts:
            out.append(f'<circle class="pt" cx="{gl + (p - 1) * bw:.1f}" cy="{y + 12 + (lh - 24) * (1 - v / 100):.1f}" r="10" fill="#fff" stroke="#000" stroke-width="4"/>')
    ya = lane_y(len(AUTO)) - lg + 24
    for nm, a, z, bpm, what in SECTIONS:
        x = gl + (a - 1) * bw
        out.append(f'<line x1="{x:.1f}" y1="{ya - 14}" x2="{x:.1f}" y2="{ya}" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(x, ya + 26, f"bar {a}", 22, 700))
        out.append(D.t_(x, ya + 54, f"{fmt(bar_start(a))} s", 24, 600, "Source Sans 3", fill_=ACCENT))
    x = gl + gw
    out.append(f'<line x1="{x:.1f}" y1="{ya - 14}" x2="{x:.1f}" y2="{ya}" stroke="#000" stroke-width="3"/>')
    out.append(D.t_(x, ya + 26, "end", 22, 700, anchor="end"))
    out.append(D.t_(x, ya + 54, f"{fmt(piece_len())} s", 24, 600, "Source Sans 3", fill_=ACCENT, anchor="end"))
    D.lab(name + " axis", "bar 17", 22, 4 * bw - 20)
    D.lab(name + " axis", "45.6 s", 24, 4 * bw - 20)
    return padded("".join(out), W, ya + 66, 16)


def map_body(W=1600, name="map"):
    """The 20-bar form map: the five sections, the tempo of every bar, the chord of every bar and the heart, pad, bass and tick lanes, with the seconds at each section start."""
    out = []
    gl = 230
    gw = W - gl - 12
    bw = gw / TOTAL_BARS
    sec_y, num_y, lane_y0, lh, lg = 0, 58, 74, 50, 8
    lanes = FORM_LANES[:1] + ["CHORDS"] + FORM_LANES[1:]
    for nm, a, z, bpm, what in SECTIONS:
        x = gl + (a - 1) * bw
        out.append(f'<rect class="sec" x="{x + 2:.1f}" y="{sec_y}" width="{(z - a + 1) * bw - 4:.1f}" height="44" rx="10" fill="#000"/>')
        out.append(D.t_(x + (z - a + 1) * bw / 2, sec_y + 33, nm, 30, 700, fill_="#fff"))
        D.lab(name + " sections", nm, 30, (z - a + 1) * bw - 20)
    for b in range(1, TOTAL_BARS + 1):
        out.append(D.t_(gl + (b - .5) * bw, num_y + 6, str(b), 20, 700, fill_="#333"))
    for r, ln in enumerate(lanes):
        y = lane_y0 + r * (lh + lg)
        out.append(D.t_(gl - 14, y + lh * 0.64, ln, 26, 700, anchor="end"))
        D.lab(name + " lanes", ln, 26, gl - 20)
        out.append(f'<rect x="{gl}" y="{y}" width="{gw:.1f}" height="{lh}" fill="#fff" stroke="#000" stroke-width="2"/>')
    nl = len(lanes)
    for k in (4, 8, 12, 16):
        x = gl + k * bw
        out.append(f'<line x1="{x:.1f}" y1="{num_y + 12}" x2="{x:.1f}" y2="{lane_y0 + nl * (lh + lg) - lg}" stroke="#000" stroke-width="3.4"/>')
    y = lane_y0
    for nm, a, z, bpm, what in SECTIONS:
        fill, txt = TINT[bpm]
        x = gl + (a - 1) * bw
        out.append(f'<rect class="tempo" x="{x + 2:.1f}" y="{y + 5}" width="{(z - a + 1) * bw - 4:.1f}" height="{lh - 10}" rx="8" fill="{fill}" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(x + (z - a + 1) * bw / 2, y + 33, f"{bpm} BPM", 26, 700, fill_=txt))
        D.lab(name + " tempo", "120 BPM", 26, (z - a + 1) * bw - 24)
    y = lane_y0 + (lh + lg)
    for b in range(1, TOTAL_BARS + 1):
        num, root, q = LOOP[(b - 1) % 4]
        x = gl + (b - 1) * bw
        out.append(f'<rect class="cbar" x="{x + 1.5:.1f}" y="{y + 4}" width="{bw - 3:.1f}" height="{lh - 8}" rx="4" fill="{ACC_LIGHT if (b - 1) % 2 == 0 else "#fff"}" stroke="#000" stroke-width="2"/>')
        out.append(D.t_(x + bw / 2, y + 33, root + q, 26, 700))
        D.lab(name + " chords", "Am", 26, bw - 8)
    for r, (ln, blocks) in enumerate(LANES):
        yy = lane_y0 + (r + 2) * (lh + lg)
        for a, b in blocks:
            out.append(f'<rect class="{ln.lower()}" x="{gl + (a - 1) * bw + 2:.1f}" y="{yy + 6}" width="{(b - a + 1) * bw - 4:.1f}" height="{lh - 12}" rx="8" fill="{ACCENT if ln == "HEART" else ACC_LIGHT}" stroke="#000" stroke-width="3"/>')
    ya = lane_y0 + nl * (lh + lg) + 4
    for k in (0, 4, 8, 12, 16, 20):
        x = gl + k * bw
        out.append(f'<line x1="{x:.1f}" y1="{ya - 12}" x2="{x:.1f}" y2="{ya}" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(min(max(x, gl + 24), gl + gw - 28), ya + 26, f"{fmt(bar_start(k + 1))} s", 24, 700))
    cap = f"{TOTAL_BARS} bars = {beats_total()} beats = {fmt(piece_len())} seconds; the chord loop plays once in every section"
    out.append(D.t_(gl + gw / 2, ya + 70, cap, 25, 400, "Source Sans 3"))
    D.lab(name + " cap", cap, 25, gw)
    return padded("".join(out), W, ya + 84, 16)


HX, HY, HW, HH = 392, 374, 648, 661          # the hero art's drawn area (its bounding box 432..1000 x 414..995 plus 40 clear on every side)


def hero_body():
    """The pre-made art (art/hero.png, unchanged). The viewBox is the drawn area of the 1400 x 1400 file plus 40 units of clear padding on every side, which --check proves from the file."""
    return (f'<image href="../art/hero.png" x="{-HX}" y="{-HY}" width="1400" height="1400"/>', HW, HH)


DRAWINGS = {"hero": hero_body, "beat": lambda: beat_body("beat deck", 1500), "tempo": lambda: tempo_body("tempo deck", 1500), "scale": lambda: scale_body("scale deck", 1500),
            "roll": lambda: roll_body("roll deck", 1500), "auto": lambda: auto_body("auto deck", 1500), "map": lambda: map_body(1600, "map deck")}
DRAWING_PX = {"hero": 1300, "beat": 2000, "tempo": 2000, "scale": 2000, "roll": 2000, "auto": 2000, "map": 2000}
SIDE = {"beat": ["One lub-dub to every beat", "Lub on step 1, dub on step 2"],
        "tempo": ["60, 80, 100, 120, then back to 60 BPM", "Changes at bars 5, 9, 13 and 17"],
        "scale": ["The same 20 bars in two views", "Slow bars are long; fast bars are short"],
        "roll": ["A soft pad on C, Am, F and G", "Blue roots, one chord a bar"],
        "auto": ["Three lanes follow the bars", "The tempo sets how long they last"],
        "map": ["20 bars at five tempos last 61.6 seconds", "The loop plays once in every section"]}
# extra drawings used on pages only, rendered alone on a transparent ground by --check as well
PAGE_DRAWINGS = {"beat-page": lambda: beat_body("beat page", 1500), "tempo-page": lambda: tempo_body("tempo page", 1500), "scale-page": lambda: scale_body("scale page", 1500),
                 "roll-page": lambda: roll_body("roll page", 1500), "auto-page": lambda: auto_body("auto page", 1500), "map-page": lambda: map_body(1600, "map page")}


def label_extras():
    for k, fn in PAGE_DRAWINGS.items():
        fn()


def fig(drawing, pct=100, mb=3):
    """A drawing at pct percent of the page width, centred."""
    return f'<div style="width:{pct}%;margin:0 auto {mb}pt">{D.body_svg(drawing)}</div>'


# ================================================================ intro deck: (class, kind, title, body, speaker notes)
SLIDES = [
    (1, "title", "Heartbeat", "A Valentine’s Day piece on a heartbeat kick",
     "Class 1, the first minute. No audio is included in this deck. Open with the idea: you will build a piece in Logic Pro on a heartbeat kick, change its tempo from rest to racing and back, "
     "shape it with automation and write a short dedication for someone you care about. February brings Valentine’s Day, and this is a project for friends, family and the class. "
     "Nobody needs to read music, and no existing song or recording is used."),
    (1, "listen", "Feel the pulse", "Think, then share|Teacher: tap a soft thump-thump on the desk about once a second, then faster, then faster again, then slowly back down. Nothing is played from a speaker.|"
     "What changed as the taps got faster?|What did the slow taps feel like?|When have you felt your own heartbeat speed up?",
     "Tap as the slide says and ask the three questions. Students will say excited, nervous, running, calm or tired; write their words on the board. Point out that the pulse itself stayed the same shape: only the spacing changed. "
     "By the end of Class 1 students will say exactly how much faster in beats per minute and how many seconds each stretch lasts."),
    (1, "bullets", "What is the Heartbeat project?", "A kick drum that plays a heartbeat, lub-dub|Five tempos: 60, 80, 100, 120, then back to 60|Three automation lanes: volume, filter, reverb|20 bars, 61.6 seconds, and a short dedication",
     "The project in four lines. Every student builds a 20-bar piece in Logic Pro on a heartbeat kick: a lub-dub on sixteenth-note steps with one heartbeat to every beat, so the tempo in BPM is the heart rate. "
     "A tempo map takes the piece from rest at 60 BPM to a walk at 80, a run at 100, a race at 120 and back to calm at 60, four bars each. A pad on the chords C, Am, F and G, a bass and a soft tick join in, and three automation lanes "
     "(pad volume, filter cutoff and reverb send) shape the build and the calm. The piece lasts 61.6 seconds. Students write a short dedication on a card. No audio ships: students make every sound."),
    (1, "days", "Three classes", "",
     "The shape of the project. Class 1: hear the idea, build the heartbeat and set the tempo map, with the time of every section worked out. Class 2: add the pad and the bass, then draw the three automation lanes. "
     "Class 3: layer the form, check the time, write the dedication card, bounce, present and reflect. The badge on this slide reads Classes 1 to 3 because it covers all three. With two classes, do the heartbeat and the tempo map in Class 1 "
     "and the chords, the automation and the arrangement in Class 2; with four, add a day for the dedication card and presentations. Hand out the heartbeat and tempo pages now."),
    (1, "pic", "A lub-dub on sixteen steps", "beat",
     f"Class 1. A bar of 4/4 has 16 sixteenth-note steps, counted 1 e & a, 2 e & a, 3 e & a, 4 e & a. The kick plays a lub on the first step of every beat (steps 1, 5, 9 and 13) and a dub on the second (steps 2, 6, 10 and 14); "
     f"the third and fourth steps of each beat stay empty. That is one heartbeat to every beat, so the tempo in BPM is the heart rate: 60 BPM is 60 heartbeats a minute. "
     f"The lub is louder, velocity about 100 against about 70 for the dub. The heartbeat page is page {pg('heart')}."),
    (1, "pic", "The tempo map", "tempo",
     f"Class 1. A tempo change starts a new BPM at the first beat of a bar and holds until the next change. REST is bars 1 to 4 at 60 BPM, WALK bars 5 to 8 at 80, RUN bars 9 to 12 at 100, RACE bars 13 to 16 at 120 and CALM bars 17 to 20 at 60. "
     f"A bar is 4 beats, so it lasts 240 divided by the BPM in seconds: 4 s, 3 s, 2.4 s, 2 s and 4 s. Four bars last 16, 12, 9.6, 8 and 16 seconds, so the sections start at 0, 16, 28, 37.6 and 45.6 seconds and the piece ends at 61.6 seconds. "
     f"The tempo page is page {pg('tempo')}."),
    (1, "pic", "Same bars, different seconds", "scale",
     f"Class 1. The same 20 bars drawn twice. In bars, every bar is the same width. In seconds, a bar is as wide as it lasts: slow bars are long and fast bars are short. The piece lasts 16 + 12 + 9.6 + 8 + 16 = 61.6 seconds. "
     f"Ask why the average tempo is not 84, the average of 60, 80, 100, 120 and 60. The answer: the piece spends more seconds at the slow tempos. The true average is 80 beats in 61.6 seconds, 80 × 60 ÷ 61.6, about 77.9 BPM. "
     f"The scale drawing is also on page {pg('tempo')}."),
    (1, "steps", "Build the heartbeat in Logic", "Add a Drum Machine Designer track with a deep kick|Open the Step Sequencer: 1/16 steps, 16 steps long|Click steps 1, 5, 9 and 13 for the lub|Click steps 2, 6, 10 and 14 for the dub|Set the lub near 100 and the dub near 70",
     f"Class 1. Demonstrate on the projector. Add a Software Instrument track with Drum Machine Designer (or a Drum Kit Designer kit) and choose a deep, round kick. Open the Step Sequencer, if your version has it, set the step rate to 1/16 and the length to 16 steps, "
     f"and click the lub and dub steps in the kick row. Each step has a velocity bar you can drag. If your version has no Step Sequencer, draw eight short notes in the Piano Roll on a 1/16 grid and lower the dubs. "
     f"MIDI parts follow tempo changes by themselves. The quick reference is page {pg('logicref')}."),
    (1, "steps", "Set the tempo map in Logic", "Show the Tempo track in the Global Tracks|Start at 60 BPM, then add 80 BPM at bar 5|Add 100 BPM at bar 9 and 120 BPM at bar 13|Return to 60 BPM at bar 17|Check the time: bar 13 should read about 37.6 s",
     f"Class 1. Demonstrate on the projector. Set the project tempo to 60 BPM, open the Global Tracks (the button or the Track menu, if your version has it) and show the Tempo track; click the tempo line at the start of bar 5 to add a point and set it to 80 BPM, "
     f"and so on. Some versions draw a slope between points rather than a jump: if so, add the new tempo just before the bar line, or type values in the Tempo List if your version has one. Show time as well as bars (a ruler’s shortcut menu or the display settings, if your version has them) and check the starts: "
     f"16 s, 28 s, 37.6 s and 45.6 s. Quick reference: page {pg('logicref')}."),
    (2, "pic", "Pad chords on the Piano Roll", "roll",
     f"Class 2. The chart shows the loop: four bars, one chord each, C, Am, F and G. Each column is a beat and each row a pitch. Roots are blue; thirds and fifths are white. C is C E G (MIDI 60 64 67), Am is C E A (60 64 69), F is C F A (60 65 69) and G is B D G (59 62 67). "
     f"Only a few notes move: from C to Am the G rises to A, and from Am to F the E rises to F. Logic labels MIDI note 60 as C3, so the C marked 60 is C3 in your Piano Roll. The bass plays the root of each chord below the pad: C 48, A 45, F 41 and G 43. "
     f"The chords page is page {pg('chords')}."),
    (2, "steps", "Add the pad and the bass", "Make a Software Instrument track with a soft pad|Draw each chord’s notes from the chart, four beats long|Copy the four-bar loop through bar 20|Add a soft bass that plays each root|Keep the heartbeat the loudest part",
     f"Class 2. Demonstrate the first chord on the projector. Create a MIDI region for bars 1 to 4, double-click it to open the Piano Roll, set the grid to a beat or a bar and draw the three notes of C from the chart on page {pg('chords')}, four beats long, then Am in bar 2, F in bar 3 and G in bar 4. "
     f"Copy the region to cover bars 5 to 20. A Keyboard Player or Bass Player Session Player can play the chords and the bass instead, if your version has them. The bass is on bars 5 to 16 only. Ask students to listen for the heart under everything."),
    (2, "pic", "Three automation lanes", "auto",
     f"Class 2. Automation moves a control while the piece plays. Pad volume rises from nothing over bars 1 to 4 and falls back to nothing over bars 17 to 20. The filter cutoff opens from bar 5 to bar 13 so the pad turns brighter as the heart speeds up, and closes again in the calm. "
     f"The reverb send stays at 60 until bar 9, drops to 20 by bar 13 for a close, dry racing sound, and rises to 90 over the calm. The levels are relative: Logic shows decibels or hertz, so match the shape rather than the number. The automation page is page {pg('auto')}."),
    (2, "steps", "Draw automation in Logic", "Press A to show automation on the pad track|Choose Volume, then click the line to add points|Choose the filter cutoff and draw its rise|Add a send to a reverb and automate it|Set the mode to Read and play it back",
     f"Class 2. Demonstrate on the projector. Press A (or use the Automation button, if your version has one) to show automation on the pad track, choose Volume from the parameter menu on the lane, click the line to add points and drag them to the levels on the plan. "
     f"For the cutoff, choose the filter’s Cutoff from the same menu; Alchemy’s own filter works, if your version has it. For the send, click a Send slot on the channel strip, choose a bus and automate it. Set the track’s mode to Read to play the lane back. The quick reference is page {pg('logicref')}."),
    (2, "bullets", "Automation follows bars, not seconds", "Filter opens over bars 5–12: 12 + 9.6 = 21.6 seconds|Pad fades in over bars 1–4: 16 seconds|Pad fades out over bars 17–20: 16 seconds|The faster the tempo, the shorter the move",
     f"Class 2. Automation points sit at bar positions, so the tempo map stretches or squeezes every move. The filter opens from the start of bar 5 to the start of bar 13: bars 5 to 8 at 80 BPM last 12 seconds and bars 9 to 12 at 100 BPM last 9.6 seconds, 21.6 seconds in all. "
     f"If the tempo stayed at 60 BPM the same eight bars would last 32 seconds. The pad fades in over 16 seconds and out over 16 seconds because both are at 60 BPM. The reverb drops over bars 9 to 12, 9.6 seconds. The page with the table is page {pg('auto')}."),
    (3, "pic", "Twenty bars, 61.6 seconds", "map",
     f"Class 3. The form map. The heartbeat and the pad play for all 20 bars. The bass joins at bar 5 and stops after bar 16. The soft tick plays from bar 9 to bar 16. In the calm (bars 17 to 20) only the heartbeat and the fading pad remain. "
     f"The tempo changes at bars 5, 9, 13 and 17, and the chord loop plays once in every four-bar section. Sections start at 0, 16, 28, 37.6 and 45.6 seconds and the piece ends at 61.6 seconds. Page {pg('form')} has the map and the times."),
    (3, "bullets", "The dedication card", "One to three sentences for someone you care about|A friend, a family member, a teacher or the class|Kind and specific; no private details|You choose whether to share it",
     f"Class 3. Each student writes a short dedication on the card on page {pg('card')}: one to three sentences for someone they care about. It can go to a friend, a family member, a teacher, a team or the whole class; nobody is asked to write to a romantic partner. "
     f"Ask for kind and specific rather than long, and for no last names or private details. Cards stay private unless the student chooses to share. The card is a printed page, not a recording, so no voices are recorded. "
     f"Let students name the bounce after the dedication if they like."),
    (3, "check", "What you turn in", "Bounced .mp3 or .wav, 20 bars, 61.6 seconds|Zipped .logicx project|Named: Your Name – Heartbeat|Dedication card, one to three sentences|Reflection page|Rubric self-score and three questions",
     "Class 3. The submission checklist, shortened to fit the slide. Show where students hand in. The file name is Your Name, then Heartbeat. Check the length before students bounce: "
     "the bounce should run all 20 bars, which is 61.6 seconds with the tempo map in place, and the pad should be silent by the end."),
    (3, "rubric", "How it’s scored", "",
     "The rubric: five categories, each scored 1 to 5, for a total out of 25. Students score themselves first; the final grade is the average of their score and yours. "
     "The slide reads the 5 column of each category aloud. Hand out the rubric page so students can self-score before they present."),
    (3, "bullets", "Presentation day", "Play your piece from the top|Point out each tempo change and automation lane|Your three questions for classmates|Answer at least 2 of each classmate’s questions",
     "Class 3, presentations. Each student plays the piece and points out where the tempo changes, which lane they hear first and why they chose their kick sound. Students write three "
     "questions they want classmates to answer, and answer at least two of each classmate's. Sharing the dedication is optional: a student may read it, show it or keep it private."),
    (3, "closer", "One last thing…", "Start slow.|Speed up with the beat.|Settle back down.|Say it to someone you care about.",
     "Close with a listening day: play a piece and ask the class where the heart was fastest and which automation move they heard first. Then return to the opening: the music was for someone. "
     "Ask a few students what they would like the person on their card to feel when they hear it. No audio is included in this resource; the music is the students' own."),
]
SL = {}
for _i, _s in enumerate(SLIDES, start=1):
    SL.setdefault(_s[0], [_i, _i])[1] = _i


def sl(c):
    return SL[c][0], SL[c][1]


PACING = [
    {"n": 1, "owner": "Hear the idea, build the heartbeat and set the tempo map.",
     "do": f"Slides {sl(1)[0]}–{sl(1)[1]}: the tap-the-pulse think-and-share, the project, the three classes, the lub-dub grid, the tempo map, the bars-against-seconds view and the Logic steps for both. Hand out the heartbeat and tempo pages. "
           "Before they leave, students have a looping lub-dub and five tempos at the right bars, and have checked the time at each section start.",
     "slides": sl(1), "pages": ["heart", "tempo", "proj1", "proj2", "proj3", "vocab"],
     "deck": "Heartbeat · tempo map · seconds"},
    {"n": 2, "owner": "Add the pad and the bass, then draw the three automation lanes.",
     "do": f"Slides {sl(2)[0]}–{sl(2)[1]}: the pad chart, entering the chords and the bass, the three lanes, drawing automation in Logic and why automation follows bars, not seconds. Walk the room with one question: "
           "how many seconds does your filter take to open?",
     "slides": sl(2), "pages": ["chords", "auto", "present"], "deck": "Pad and bass · automation"},
    {"n": 3, "owner": "Layer the form, check the time, write the dedication, bounce, present and reflect.",
     "do": f"Slides {sl(3)[0]}–{sl(3)[1]}: the form map, the dedication card, what to turn in, the rubric, presentation day and the wrap-up. Students layer the 20 bars, check the section times, write the card, bounce and present.",
     "slides": sl(3), "pages": ["form", "card", "rubric", "present", "reflect"], "deck": "Form · dedication · presentations"},
]
PACING_EXTRA = (
    '<div class="cols" style="margin-top:4pt;gap:14pt"><div class="box acc-b"><span class="k">The one thing to do on Class 1</span>'
    '<p style="margin:0;font-size:10.6pt">Make sure every student leaves with a looping lub-dub and a tempo track that reads 60, 80, 100, 120 and 60 BPM at bars 1, 5, 9, 13 and 17, so that Class 2 '
    'is all chords and automation. Play the piece through and ask where the heart is fastest.</p></div>'
    '<div class="box"><span class="k">With two or four periods</span><p style="margin:0;font-size:10.6pt"><b>Two classes:</b> Class 1 is the heartbeat, the tempo map and the pad; '
    'Class 2 is the bass, the automation, the dedication, the arrangement and short presentations. <b>Four classes:</b> keep Classes 1 and 2, then spend Class 3 on the form and the dedication card, and '
    'Class 4 on the mix, presentations and reflection.</p></div></div>')
PACING_SIZE = 10.6
TN2_SIZE = 9.6

SHOTS1 = [("pacing", "Pacing guide", "3 class periods, slide by slide"), ("heart", "The heartbeat", "16 steps, in seconds"), ("tempo", "The tempo map", "five tempos, 61.6 seconds"),
          ("chords", "Pad and bass", "every note charted"), ("auto", "Automation", "three lanes, timed"), ("form", "Form map", "20 bars, 61.6 seconds")]     # 120 dpi page shots: the cover mockup and thumbnails 2 and 3
SHOTS2 = [1, 5, 6, 10, 12, 15]
SHOTS3 = [("tn1", "Teacher notes"), ("example", "Worked example"), ("rubric", "Rubric"), ("card", "Dedication card"), ("auto", "Automation"), ("chords", "Pad and bass")]     # 80 dpi page shots for thumbnail 4
PREVIEW_PICKS = ["pacing", "heart", "tempo", "auto"]

COVER_A = "A Valentine’s Day Logic Pro project"
COVER_C = "Logic Pro · heartbeat kick · tempo changes · automation"
PDF_COVER = dict(a=24, b=64, c=17, art=6.2)
SQ_COVER = dict(a=34, b=150, c=24, art=500, gap=18)
SQ_B_LINES = ["Heartbeat"]
SQ_SUB = "3 class periods · tempo changes · automation"
SQ_HEADS = {1: ("Ready to teach Monday", 76, "Pacing, tempo and automation pages and the /25 rubric in one PDF", 28),
            2: ("How it works", 80, "Three steps from a lub-dub to a finished piece", 28),
            3: ("Everything inside", 72, f"Teacher notes, rubric, worked example and a {len(SLIDES)}-slide deck", 28)}
SQ_BANDS = {1: "60 to 120 BPM <em>·</em> 20 bars <em>·</em> 61.6 seconds",
            2: "Heartbeat <em>·</em> tempo map <em>·</em> automation",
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
    parts = [("Teacher pages", "howto", "example", "How to use, overview, setup, pacing, teacher notes, Logic quick reference, worked example"),
             ("Student pages", "heart", "reflect", "Heartbeat, tempo map, pad and bass, automation, form map, dedication card, "
              "project sheet (3 pages), rubric, vocabulary, feedback planner, reflection page"),
             ("Intro deck (separate file)", None, None, f"{len(SLIDES)} slides, .pptx + PDF, speaker notes on every slide")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{('pages ' + str(D.IX(f)) + '–' + str(D.IX(l))) if f else 'deck'}</td>"
                  f"<td>{u}</td></tr>" for a, f, l, u in parts)
    inner = (f'<div class="cols"><div>'
             f'{D.H2("What this is", True)}'
             f'<p style="font-size:11.4pt;line-height:1.42">A {CLASSES}-class-period Logic Pro project for high school music technology. Every '
             f'student builds a piece on a heartbeat kick: a lub-dub programmed on sixteenth-note steps, a tempo map that moves from 60 to 80, 100, 120 and back to 60 BPM, a pad and bass on the chords C, Am, F and G, '
             f'and three automation lanes for volume, filter cutoff and reverb send. They bounce 20 bars, 61.6 seconds, and write a short dedication on a card. It is an original Hudson Beat project.</p>'
             f'{D.H2("Quick start")}<ol>'
             f'<li style="margin-bottom:3pt">Read the pacing guide (page {D.IX("pacing")}) and the teacher notes (pages {D.IX("tn1")}–{D.IX("tn2")}).</li>'
             f'<li style="margin-bottom:3pt">Look at the setup page (page {D.IX("setup")}) and the worked example (page {D.IX("example")}).</li>'
             f'<li style="margin-bottom:3pt">Look at the heartbeat, tempo, chords, automation, form and card pages (pages {D.IX("heart")}–{D.IX("card")}).</li>'
             f'<li style="margin-bottom:3pt">Print the student pages (pages {D.IX("heart")}–{D.IX("reflect")}), one set per student.</li>'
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
             f'<li><b>Pace:</b> Class 1 the heartbeat and the tempo map; Class 2 the chords and the automation; Class 3 the form, the dedication and presentations (page {D.IX("pacing")}, which also shows two and four periods).</li>'
             f'<li><b>Occasion:</b> February brings Valentine’s Day; the project works any time (page {D.IX("overview")}).</li>'
             f'<li><b>Grading:</b> the rubric, /{RUBRIC_TOTAL}, the average of the student’s and your score (page {D.IX("rubric")}).</li></ul>'
             f'<div class="box" style="margin-top:6pt"><span class="k">In one sentence</span><p style="margin:0;font-size:12pt">Students learn that '
             f'a tempo is a number of seconds in disguise, that automation is a move drawn on the bars, and that a piece can speed up and settle down on one steady heartbeat.</p></div>'
             f'</div></div>')
    return D.page("How to use this resource", "START HERE", "Teacher", inner, n, key="howto")


def overview_page(n, wm=False):
    inner = (f'<div class="cols"><div>'
             f'<div class="box inv" style="margin-bottom:6pt"><span class="k">The project in one line</span><p style="margin:0;font-size:12pt">'
             f'<b>{TITLE}</b> · A tempo and automation project · Logic Pro<br>A heartbeat kick, five tempos from 60 to 120 BPM, three automation lanes, 20 bars and a dedication.</p></div>'
             f'{D.H2("What students make")}'
             f'<p style="font-size:11.2pt;line-height:1.42">A 61.6-second piece. A lub-dub kick plays one heartbeat to every beat; a tempo map steps the piece from 60 to 80, 100 and 120 BPM and back to 60 at bars 5, 9, 13 and 17; '
             f'a pad plays C, Am, F and G with a bass and a soft tick; and three automation lanes (pad volume, filter cutoff, reverb send) build the excitement and then calm it. '
             f'The form is five four-bar sections: rest, walk, run, race and calm. '
             f'Students hand in a bounced file and the zipped .logicx project, plus the dedication card and a reflection, then play the piece and take questions.</p>'
             f'{D.H2("What this project reinforces")}<p style="font-size:11.2pt;line-height:1.42">{TN_REINFORCES}</p>'
             f'{D.H2("Standards")}<p style="font-size:11.4pt">Supports the National Core Arts Standards for Music (Music Technology, high school): generating '
             f'and developing ideas (MU:Cr2.1), refining work (MU:Cr3.1), presenting work (MU:Pr6.1) and connecting music to personal experience (MU:Cn10.0).</p>'
             f'</div><div>'
             f'{D.H2("Goals", True)}<ul>' + "".join(f"<li style='font-size:11.2pt;line-height:1.4'>{g}</li>" for g in GOALS) + '</ul>'
             f'{D.H2("About the occasion and the music")}<div class="box acc-b" style="padding:5pt 9pt"><p style="margin:0 0 3pt;font-size:9.4pt;line-height:1.3">{THEME}</p>'
             f'<p style="margin:0;font-size:9.4pt;line-height:1.3">{D.fill(THEME_NOTE)}</p></div>'
             f'<div class="box" style="margin-top:6pt;padding:5pt 9pt"><span class="k">At a glance</span><p style="margin:0;font-size:10.2pt;line-height:1.38"><b>Grades</b> {GRADES_TEXT}, music technology or music production · '
             f'<b>Length</b> {CLASSES} class periods (two and four also shown) · <b>Software</b> Logic Pro · <b>You supply</b> Macs with Logic Pro and headphones; a MIDI keyboard is optional · '
             f'<b>Assessment</b> rubric, 5 categories scored 1–5, /{RUBRIC_TOTAL} (page {D.IX("rubric")})</p></div>'
             f'</div></div>')
    return D.page("Project overview", "OVERVIEW", "Heartbeat project", inner, n, key="overview")


def setup_page(n, wm=False):
    inner = (f'<style>.sb p, .sb li {{ font-size: 11.4pt; line-height: 1.42; margin-bottom: 5pt; }}</style><div class="cols"><div class="big sb">'
             f'{D.H2("You need", True)}<ul>'
             f'<li><b>A Mac with Logic Pro</b> for each student and <b>headphones</b> for everyone. A MIDI keyboard helps but is not needed: the notes are drawn in the Step Sequencer and the Piano Roll.</li>'
             f'<li><b>Logic’s own sounds:</b> a deep kick (in Drum Machine Designer or a Drum Kit Designer kit), a soft pad, a bass and a hi-hat or shaker for the tick. Nobody needs to read notation.</li>'
             f'<li><b>Software instruments only.</b> MIDI parts follow tempo changes on their own; audio regions do not unless they are set to follow the tempo, so this project uses no recorded audio.</li>'
             f'<li><b>A place to hand in</b> the .mp3 or .wav files, the zipped .logicx and the reflection.</li>'
             f'<li><b>Printed student pages</b>, one set each (pages {D.IX("heart")}–{D.IX("reflect")}), and a few spare dedication cards (page {D.IX("card")}).</li></ul>'
             f'{D.H2("Before Class 1")}'
             + "".join(D.chk(c, 13, "font-size:11.4pt;margin-bottom:7pt") for c in [
                 f"Read the heartbeat and tempo pages (pages {D.IX('heart')} and {D.IX('tempo')}) so you can answer ‘how long is bar 7?’ and ‘why is the average tempo not 84?’",
                 f"Open Logic and find the Tempo track, the Step Sequencer and the automation lanes (see page {D.IX('logicref')}).",
                 f"Check which controls your version shows: the Step Sequencer, how the tempo track draws a change (jump or slope) and Smart Tempo.",
                 f"Read the worked example (page {D.IX('example')}) and decide whether to show it before or after students write their cards."]) +
             f'</div><div class="big sb">'
             f'{D.H2("What to watch", True)}'
             f'<p style="font-size:11.2pt">Watch for a lub and dub on the wrong steps, tempo changes that are off the bar line, a piece that is not 61.6 seconds long, automation that is not in Read mode, a bass that fights the kick, and a mix that clips. {TN_NOTE}</p>'
             f'<div class="box acc-b" style="margin-top:2pt"><span class="k">The occasion and the dedication</span><p style="margin:0;font-size:10.2pt;line-height:1.38">{D.fill(THEME_NOTE)}</p></div>'
             f'{D.H2("Original music only")}'
             f'<div class="box"><p style="margin:0;font-size:10.2pt;line-height:1.38">{VOICE_NOTE}</p></div>'
             f'<div class="box" style="margin-top:6pt"><span class="k">Kind and private</span><p style="margin:0;font-size:10.2pt;line-height:1.38">Some students may not want to name anyone, or may find the occasion awkward. '
             f'Offer “the class”, a teacher, a team or a pet as the dedication, and let any student write a thank-you instead. Read the cards before anything is shared. Keep headphone volume at a comfortable level.</p></div>'
             f'</div></div>')
    return D.page("Setup and what to watch", "SETUP", "Teacher", inner, n, key="setup")



# ================================================================ the student pages
def heart_rows():
    rows = []
    for bpm in TEMPOS:
        rows.append(f"<tr><td><b>{bpm}</b></td><td>{bpm}</td><td>{dec(spb(bpm), 3)}</td><td>{fmt(float(step_s(bpm)) * 1000)}</td><td>{dec(bar_len(bpm), 3)}</td></tr>")
    return "".join(rows)


def heart_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 1: build the heartbeat. A heartbeat is a lub-dub: two close sounds, then a pause. Here one lub-dub fills every beat. A bar of 4/4 has 16 sixteenth-note steps, four to a beat: '
                'put the lub on the first step of each beat and the dub on the second, and leave the other two steps empty. That gives eight kick hits in a bar.', 10.2, 3) +
             fig(beat_body("beat page", 1500), 100, 4) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.35"><span class="k">The heartbeat at the four tempos of the project (seconds)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>BPM</th><th>Heart rate (a minute)</th><th>Beat (s)</th><th>Step (ms)</th><th>Bar (s)</th></tr>{heart_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">The step is the gap from the lub to the dub. It gets shorter as the tempo rises.</p></div>'
             f'<div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">The formulas</span>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32"><b>Beat</b> = 60 ÷ BPM s</p>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32"><b>Step</b> = beat ÷ 4</p>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32"><b>Bar</b> = 4 beats = 240 ÷ BPM s</p>'
             f'<p style="margin:0;font-size:9.4pt;line-height:1.32"><b>Heart rate</b> = BPM, because there is one heartbeat to every beat.</p></div></div>'
             f'<div class="box" style="margin-top:5pt;padding:5pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 2pt;font-size:9.8pt;line-height:1.34">'
             f'1. How long is one beat at 90 BPM? &nbsp; 2. How long is the gap from lub to dub at 120 BPM? &nbsp; 3. How many heartbeats are in one bar at 100 BPM, and how long does the bar last?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 0.667 s (60 ÷ 90). 2. 0.125 s = 125 ms (0.5 ÷ 4). 3. 4 heartbeats, in 2.4 s (240 ÷ 100).</p></div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:4pt 9pt"><span class="k">My heartbeat</span>'
             + blank_fl([("b", "Kick sound I chose:"), ("s", "2.6in"), ("b", "Lub velocity:"), ("s", "0.7in"), ("b", "Dub velocity:"), ("s", None)])
             + blank_fl([("b", "Steps with the lub:"), ("s", "1.8in"), ("b", "Steps with the dub:"), ("s", None)]) + '</div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Check my heartbeat</span>'
             + checks(["Steps 1, 2, 5, 6, 9, 10, 13 and 14 are on, and the other eight steps are empty.", "The lub is louder than the dub.",
                       "I can say why 60 BPM is 60 heartbeats a minute."]) + '</div>')
    return D.page("Heartbeat page · a lub-dub on sixteen steps", "STUDENT", "Class 1", inner, n, wm, name=True, key="heart")


def section_rows():
    rows = []
    for nm, a, z, bpm, what in SECTIONS:
        rows.append(f"<tr><td class='l'><b>{nm.title()}</b></td><td>{a}–{z}</td><td>{bpm}</td><td>{fmt(bar_len(bpm))}</td><td>{fmt(sec_len(a, z, bpm))}</td><td>{fmt(bar_start(a))}</td></tr>")
    rows.append(f"<tr class='hi'><td class='l'><b>Whole piece</b></td><td>1–{TOTAL_BARS}</td><td>–</td><td>–</td><td><b>{fmt(piece_len())}</b></td><td>–</td></tr>")
    return "".join(rows)


def tempo_page(n, wm=False):
    mine = "".join("<tr><td style='height:13pt'></td><td></td><td></td><td></td></tr>" for _ in range(3))
    inner = (CSS_CC +
             P_('Step 2: set the tempo map. A tempo change starts a new BPM at the first beat of a bar. A bar always has 4 beats, so it lasts 240 ÷ BPM seconds: the faster the tempo, the shorter the bar. '
                'Four bars at 60, 80, 100 and 120 BPM last 16, 12, 9.6 and 8 seconds.', 10.0, 2) +
             fig(tempo_body("tempo page", 1500), 100, 2) +
             fig(scale_body("scale page", 1500), 90, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.5"><span class="k">The tempo map in numbers (shaded: the whole piece)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Section</th><th>Bars</th><th>BPM</th><th>Bar (s)</th><th>Section (s)</th><th>Starts at (s)</th></tr>{section_rows()}</table></div>'
             f'<div class="box acc-b" style="padding:4pt 9pt;flex:1"><span class="k">Why not 84?</span><p style="margin:0;font-size:9.0pt;line-height:1.3">The average of the five tempos is 84, but the piece spends more seconds at the slow ones. '
             f'The true average is 80 beats in 61.6 s: 80 × 60 ÷ 61.6 = 77.9 BPM.</p></div></div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:4pt"><div class="box" style="padding:4pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 1pt;font-size:9.2pt;line-height:1.28">'
             f'1. How long is bar 7? 2. How long are bars 9 to 16? 3. When does bar 13 start?</p>'
             f'<p class="small" style="margin:0;font-size:8.4pt">Answers: 1. 3 s (240 ÷ 80). 2. 17.6 s (9.6 + 8). 3. 37.6 s (16 + 12 + 9.6).</p></div>'
             f'<div class="box acc-b" style="padding:3pt 9pt"><span class="k">What Logic reads</span>'
             + blank_fl([("b", "Bar 5:"), ("s", "0.5in"), ("b", "s  Bar 9:"), ("s", "0.5in"), ("b", "s"), ])
             + blank_fl([("b", "Bar 13:"), ("s", "0.5in"), ("b", "s  Bar 17:"), ("s", "0.5in"), ("b", "s"), ])
             + blank_fl([("b", "End of bar 20:"), ("s", "0.5in"), ("b", "s"), ]) + '</div></div>'
             f'<div class="box" style="margin-top:4pt;padding:3pt 9pt"><span class="k">Check my tempo map</span>'
             + checks(["The tempo changes sit on the first beat of bars 5, 9, 13 and 17.", "My times at the section starts match the table.", "I can say how long bars 5 to 8 last and why."], 9.2, 1) + '</div>')
    return D.page("Tempo page · five tempos and what they do to the seconds", "STUDENT", "Class 1", inner, n, wm, name=True, key="tempo")


def move_rows():
    rows = []
    prev = None
    for num, root, q in LOOP:
        v = VOICE[num]
        if prev is None:
            pv = VOICE[LOOP[-1][0]]
        else:
            pv = VOICE[prev]
        move = sum(abs(x - y) for x, y in zip(v, pv))
        rows.append(f"<tr><td><b>{num}</b></td><td class='l'><b>{root + q}</b></td><td>{' '.join(spell3(root, q))}</td><td>{' '.join(str(m) for m in v)}</td><td>{BASS[num]}</td><td>{move}</td></tr>")
        prev = num
    return "".join(rows)


def chords_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 3: add the pad and bass. The loop is four chords, C, Am, F and G, one bar each, and it plays once in every four-bar section. Each chord is a triad, three notes stacked in thirds. '
                'The pad voicings keep the notes close together so only a few move at each change.', 10.2, 3) +
             fig(roll_body("roll page", 1500), 100, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.6"><span class="k">The loop, note by note</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Numeral</th><th>Chord</th><th>Notes</th><th>Pad (MIDI)</th><th>Bass (MIDI)</th><th>Semitones moved</th></tr>{move_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Semitones moved: how far the pad notes travel in total from the chord before (C comes after G). Logic shows MIDI note 60 as C3.</p></div>'
             f'<div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">Keep the heart in front</span><p style="margin:0;font-size:9.4pt;line-height:1.32">The pad sits above MIDI 59 and the bass at 41–48. '
             f'Keep both soft and short of the kick’s level, so the heartbeat stays the loudest part.</p></div></div>'
             f'<div class="box" style="margin-top:5pt;padding:5pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 2pt;font-size:9.8pt;line-height:1.34">1. Spell Dm. 2. Spell Em. 3. How many semitones does the top note rise from C to Am?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. D F A. 2. E G B. 3. 2 semitones (G, MIDI 67, rises to A, MIDI 69).</p></div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:4pt 9pt"><span class="k">My sounds</span>'
             + blank_fl([("b", "Pad sound:"), ("s", "2.2in"), ("b", "Bass sound:"), ("s", None)])
             + blank_fl([("b", "Tick sound (a soft hi-hat or shaker):"), ("s", None)]) + '</div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Check my pad and bass</span>'
             + checks(["My pad plays C, Am, F, G, one chord a bar, and the loop repeats five times.", "My bass plays each root below the pad and is softer than the kick.",
                       "I can name the two chords that share the notes C and E (C and Am)."]) + '</div>')
    return D.page("Chords page · pad voicings and bass roots", "STUDENT", "Class 2", inner, n, wm, name=True, key="chords")


def auto_rows():
    rows = []
    for li, pi, what in AUTO_MOVES:
        ln, par, pts = AUTO[li]
        (p0, v0), (p1, v1) = pts[pi], pts[pi + 1]
        rows.append(f"<tr><td class='l'><b>{what}</b></td><td class='l'>{ln.title()}</td><td>{p0} to {p1}</td><td>{p1 - p0}</td><td><b>{fmt(span_s(p0, p1))}</b></td></tr>")
    return "".join(rows)


def auto_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 4: draw the automation. Automation moves a control for you while the piece plays: set points on a line and Logic draws the movement between them. Each lane below is one parameter. '
                'Points sit at bar positions (5 means the start of bar 5, 21 the end of bar 20), so when the tempo changes the same move takes a different number of seconds.', 10.2, 3) +
             fig(auto_body("auto page", 1500), 100, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.45"><span class="k">How long each move lasts</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Move</th><th>Lane</th><th>Positions</th><th>Bars</th><th>Seconds</th></tr>{auto_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">The filter’s 8 bars: 4 at 80 BPM (12 s) + 4 at 100 BPM (9.6 s).</p></div>'
             f'<div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">Why these moves</span><p style="margin:0;font-size:9.2pt;line-height:1.3">The pad fades in under the heart and out at the end. '
             f'The filter opens as the heart speeds up and closes in the calm. The reverb drops for the race, so it sounds close and tight, then returns for the calm.</p></div></div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div class="box" style="padding:5pt 9pt"><span class="k">How to draw it in Logic</span><ul style="margin:0">'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:1pt">Press A, then choose the parameter from the lane’s menu (Volume, Cutoff, Send).</li>'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:1pt">Click the line to add a point at each position and drag it to the level on the plan.</li>'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:0">Set the track to Read and play it back. Match the shape, not the number.</li></ul></div>'
             f'<div class="box" style="padding:4pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 1pt;font-size:9.4pt;line-height:1.3">'
             f'1. How long would the filter take to open if all 8 bars were at 60 BPM? 2. At 100 BPM? 3. How many beats are in the reverb drop?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 32 s (8 × 4). 2. 19.2 s (8 × 2.4). 3. 16 beats (4 bars × 4).</p></div></div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:4pt 9pt"><span class="k">My automation</span>'
             + blank_fl([("b", "Cutoff of my filter at the start:"), ("s", "1.4in"), ("b", "at its brightest:"), ("s", None)])
             + blank_fl([("b", "The send goes to a reverb called:"), ("s", None)]) + '</div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Check my automation</span>'
             + checks(["All three lanes have their points at the bars on the plan.", "The lanes are in Read mode and play back by themselves.",
                       "I can say how long my filter takes to open, in seconds."]) + '</div>')
    return D.page("Automation page · three lanes that follow the bars", "STUDENT", "Class 2", inner, n, wm, name=True, key="auto")


def what_plays(a, z):
    parts = [ln.title() for ln, blocks in LANES if any(x <= a and z <= y for x, y in blocks)]
    return ", ".join(parts)


def form_rows():
    rows = []
    for nm, a, z, bpm, what in SECTIONS:
        s0, s1 = bar_start(a), bar_start(z + 1)
        rows.append(f"<tr><td class='l'><b>{nm.title()}</b></td><td>{a}–{z}</td><td>{bpm}</td><td>{fmt(s0)} to {fmt(s1)}</td><td class='l'>{what_plays(a, z)}</td></tr>")
    return "".join(rows)


def form_page(n, wm=False):
    mine = "".join("<tr><td style='height:14pt'></td><td></td><td></td><td></td></tr>" for _ in range(4))
    inner = (CSS_CC +
             P_(f'Steps 5 and 6: layer the form and check the time. The heartbeat and the pad play for all 20 bars; the bass plays from bar 5 to 16 and the soft tick from bar 9 to 16. '
                f'20 bars = 80 beats = 16 + 12 + 9.6 + 8 + 16 = 61.6 seconds. Check the section starts in Logic before you bounce.', 10.2, 3) +
             f'<div style="margin:0 auto 3pt;width:94%">{D.body_svg(map_body(1600, "map page"))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.6"><span class="k">Where each section starts and ends</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Section</th><th>Bars</th><th>BPM</th><th>Seconds</th><th>What plays</th></tr>{form_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Start of bar b = the seconds of every bar before it, each 240 ÷ its BPM. Bar 5 starts at 16 s, bar 9 at 28 s, bar 13 at 37.6 s and bar 17 at 45.6 s.</p></div>'
             f'<div class="box" style="padding:4pt 9pt;flex:1"><span class="k">Try it (answers below)</span><p style="margin:0 0 1pt;font-size:9.4pt;line-height:1.3">1. When does the tick start? 2. How long do the bass and tick play together? 3. How long is the calm?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 28 s (the start of bar 9). 2. 17.6 s (bars 9 to 16: 9.6 + 8). 3. 16 s (bars 17 to 20 at 60 BPM).</p></div></div>'
             f'<span class="k" style="margin-top:5pt">My form (my kick sound: ____________)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:22%">Section</th><th>Bars</th><th>What plays</th><th>Starts at (s)</th></tr>{mine}</table>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">Mix</span>'
             + checks(["I can hear the heartbeat clearly in every section, and it is the loudest part.", "The master’s peaks stay below 0 dBFS.", "The pad has faded out by the end of bar 20."], 9.6) + '</div>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Bounce</span>'
             + checks(["The bounce runs bars 1–20, about 61.6 seconds.", "MP3 or WAV bounced, and the .logicx zipped.", f"Both files named {FILE_NAME}."], 9.6) + '</div></div>')
    return D.page("Form page · five sections, 20 bars, 61.6 seconds", "STUDENT", "Class 3", inner, n, wm, name=True, key="form")


STARTERS = ["This one is for ___, because ___.", "I wrote this for ___, who always ___.", "For my class: ___.", "Thank you, ___, for ___.", "When you hear this, I hope you think of ___."]


def card_page(n, wm=False):
    st = "".join(f"<li style='font-size:10.4pt;line-height:1.36;margin-bottom:2pt'>{s}</li>" for s in STARTERS)
    card = ('<div style="border:2.4pt solid #000;border-radius:14pt;padding:8pt 14pt 10pt;margin:3pt 0 5pt;background:#fff">'
            '<div style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:1.6pt solid #000;padding-bottom:3pt">'
            '<span style="font-family:Oswald;font-weight:700;font-size:15pt;letter-spacing:.06em">A DEDICATION</span>'
            '<span style="font-family:Oswald;font-weight:500;font-size:11pt;letter-spacing:.14em;text-transform:uppercase">Heartbeat</span></div>'
            + blank_fl([("b", "For:"), ("s", None)]) + blank_fl([("b", "From:"), ("s", None)]) +
            '<div class="fl" style="margin:12pt 0 0"><span></span></div><div class="fl" style="margin:12pt 0 0"><span></span></div><div class="fl" style="margin:12pt 0 0"><span></span></div><div class="fl" style="margin:12pt 0 0"><span></span></div>'
            '<div style="margin-top:10pt;border-top:1.6pt solid #000;padding-top:3pt;font-family:Oswald;font-weight:500;font-size:9.6pt;letter-spacing:.12em;text-transform:uppercase;display:flex;justify-content:space-between">'
            '<span>60 to 120 BPM</span><span>Five tempos</span><span>20 bars · 61.6 s</span></div></div>')
    inner = (CSS_CC +
             P_('Step 6, part 2: write your dedication. A heartbeat is a good thing to give to someone. Choose a person you care about, such as a friend, a family member, a teacher, a teammate or your whole class, and write one to three sentences for them on the card below.', 10.2, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">The rules</span><ul style="margin:0">'
             f'<li style="font-size:10.2pt;line-height:1.34;margin-bottom:2pt">One to three sentences, about 15 to 45 words.</li>'
             f'<li style="font-size:10.2pt;line-height:1.34;margin-bottom:2pt">Kind and specific: say one real thing, not just “you’re great”.</li>'
             f'<li style="font-size:10.2pt;line-height:1.34;margin-bottom:2pt">First names or a nickname only; no last names or private details.</li>'
             f'<li style="font-size:10.2pt;line-height:1.34;margin-bottom:0">It does not have to be romantic, and you choose whether to share it.</li></ul></div>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Sentence starters (pick one or write your own)</span><ul style="margin:0">{st}</ul></div></div>'
             f'<span class="k" style="margin-top:5pt">Draft: try your sentences here first</span>'
             + blank_fl([("b", "1."), ("s", None)]) + blank_fl([("b", "2."), ("s", None)]) + blank_fl([("b", "3."), ("s", None)]) +
             f'<span class="k" style="margin-top:6pt">The card: copy your best version (cut it out or hand it in with your bounce)</span>' + card +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box" style="padding:4pt 9pt"><span class="k">Tie it to the music</span><p style="margin:0;font-size:9.8pt;line-height:1.34">'
             f'Think about the shape you built: a heart that rests, speeds up and settles. Which word on your card matches the part you like best? You can also name your bounce after the person or the sentence.</p></div>'
             f'<div class="box acc-b" style="padding:4pt 9pt"><span class="k">Check my card</span>'
             + checks(["It has one to three sentences.", "It is kind and says one specific thing.", "It uses no last names or private details."], 9.4, 1) + '</div></div>')
    return D.page("Dedication card · a few sentences for someone you care about", "STUDENT", "Class 3", inner, n, wm, name=True, key="card")


# ================================================================ worked example (1 page)
def example_page(n, wm=False):
    qs = " ".join(f"{i + 1}. {q}" for i, q in enumerate(EX_QUESTIONS))
    rows = [("Heartbeat", "One lub-dub to every beat: lub on steps 1, 5, 9, 13 at velocity 100, dub on steps 2, 6, 10, 14 at velocity 70"),
            ("Tempo map", "60 BPM at bar 1, 80 at bar 5, 100 at bar 9, 120 at bar 13, 60 at bar 17; bars of 4, 3, 2.4, 2 and 4 seconds"),
            ("Times", "Sections of 16, 12, 9.6, 8 and 16 seconds; starts at 0, 16, 28, 37.6 and 45.6 s; the piece ends at 61.6 s"),
            ("Chords", "C (C E G), Am (A C E), F (F A C), G (G B D), one bar each; pad MIDI 60 64 67, 60 64 69, 60 65 69, 59 62 67; bass 48, 45, 41, 43"),
            ("Layers", "Heartbeat and pad bars 1–20, bass bars 5–16, soft tick bars 9–16"),
            ("Automation", "Pad volume up over bars 1–4 and down over bars 17–20; cutoff opens over bars 5–12; reverb send drops over bars 9–12 and returns over bars 17–20")]
    srows = "".join(f"<tr><td class='l'><b>{a}</b></td><td class='l'>{b}</td></tr>" for a, b in rows)
    inner = (CSS_CC +
             f'<p style="margin:0 0 5pt;font-size:10.4pt">An <b>invented plan on paper</b>: a student’s plan for a heartbeat piece and the card they wrote. No audio is included. Student projects will differ.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box"><span class="k">1 · A weak plan</span><p style="margin:0;font-size:10.4pt">{EX_WEAK}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.4pt">It has no tempos, bars, numbers or automation, and it copies a beat someone else made.</p></div>'
             f'<div class="box acc-b"><span class="k">2 · A clear plan</span><p style="margin:0;font-size:8.8pt;line-height:1.3">{EX_STRONG}</p></div></div>'
             f'{D.H2("3 · The settings and the parts")}'
             f'<table class="t cc" style="font-size:9.4pt"><tr><th style="width:18%">Part</th><th>The model’s choice</th></tr>{srows}</table>'
             f'{D.H2("4 · The student’s dedication card (invented)")}'
             f'<div style="border:2pt solid #000;border-radius:12pt;padding:8pt 14pt;margin:2pt 0 4pt"><p style="margin:0;font-size:11pt;line-height:1.4;font-family:\'Source Sans 3\';font-style:italic">{EX_CARD}</p></div>'
             f'<p style="margin:0;font-size:9.4pt;line-height:1.32">The card has three sentences, uses no last name, names a real moment (the walks home) and matches the mood of the music: steady and warm. The student keeps it private unless they choose to share it.</p>'
             f'<p style="margin:4pt 0 0;font-size:9.4pt;line-height:1.32"><b>5 · Feedback questions (invented):</b> {qs}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.4pt;line-height:1.32"><b>6 · Why these choices:</b> in this plan, {EX_NOTE}. Rest runs 0 to 16 s, walk 16 to 28 s, run 28 to 37.6 s, race 37.6 to 45.6 s and calm 45.6 to 61.6 s.</p>')
    return D.page("Worked example · the plan, the card and the timings", "EXAMPLE", "Teacher", inner, n, wm, ak=True, key="example")


PAGES = {"howto": howto_page, "overview": overview_page, "setup": setup_page, "example": example_page,
         "heart": heart_page, "tempo": tempo_page, "chords": chords_page, "auto": auto_page, "form": form_page, "card": card_page}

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
BADGE = {"heart": "Class 1", "tempo": "Class 1", "chords": "Class 2", "auto": "Class 2", "form": "Class 3", "card": "Class 3", "present": f"Classes {CLASSES - 1}–{CLASSES}"}
EXPECT_STEP = {"heart": {1}, "tempo": {2}, "chords": {3}, "auto": {4}, "form": {5, 6}, "card": {6}}
# hand-typed expectations, worked out on paper before the code
# BPM: beat (s), sixteenth step (ms), bar (s), four bars (s)
WANT_TEMPO = {60: ("1.000", "250", "4.000", "16.000"), 80: ("0.750", "187.5", "3.000", "12.000"), 100: ("0.600", "150", "2.400", "9.600"), 120: ("0.500", "125", "2.000", "8.000")}
WANT_MAP = [("REST", 1, 4, 60, "0", "16"), ("WALK", 5, 8, 80, "16", "12"), ("RUN", 9, 12, 100, "28", "9.6"), ("RACE", 13, 16, 120, "37.6", "8"), ("CALM", 17, 20, 60, "45.6", "16")]    # name, bars, BPM, start (s), length (s)
WANT_CHORDS = {"I": ("C", "C E G"), "vi": ("Am", "A C E"), "IV": ("F", "F A C"), "V": ("G", "G B D")}
WANT_EXTRA = {("D", "m"): "D F A", ("E", "m"): "E G B", ("G", ""): "G B D", ("A", ""): "A C# E", ("E", ""): "E G# B", ("B", "m"): "B D F#", ("Bb", ""): "Bb D F"}
WANT_MIDI = {"I": [60, 64, 67], "vi": [60, 64, 69], "IV": [60, 65, 69], "V": [59, 62, 67]}
WANT_BASS = {"I": 48, "vi": 45, "IV": 41, "V": 43}
WANT_MOVE = {"I": 3, "vi": 2, "IV": 1, "V": 6}               # semitones the pad notes travel from the chord before (G to C wraps round)
WANT_AUTO_SECS = {"Pad fades in": "16", "Filter opens": "21.6", "Reverb drops": "9.6", "Pad fades out": "16"}
NEGATIONS = ("not", "no ", "never", "nor ", "n’t", "without", "none")


def svg_count(svg, cls):
    return len(re.findall(rf'class="{cls}"', svg))


def verify_content():
    errs = []
    counts = dict(goals=(GOALS, 4), vocab=(VOCAB, 8), reqs=(REQS, 7), steps=(STEPS, 7), tips=(TIPS, 4), check=(CHECK, 6),
                  rubric=(RUBRIC, 5), struggles=(STRUGGLES, 4), resources=(RESOURCES, 5), slides=(SLIDES, 20), plan=(PLAN, 23),
                  logic=(LOGIC_REF, 9), sections=(SECTIONS, 5), steps_names=(STEP_NAMES, 7), starters=(STARTERS, 5), auto=(AUTO, 3))
    for nm, (lst, nexp) in counts.items():
        if len(lst) != nexp:
            errs.append(f"{nm}: {len(lst)} items, expected {nexp}")
    if RUBRIC_TOTAL != 25 or LEVELS != [1, 2, 3, 4, 5] or len(RUBRIC_SHORT) != 5 or len(RUBRIC) * max(LEVELS) != RUBRIC_TOTAL:
        errs.append("rubric is /25, levels 1-5")
    if FILE_NAME not in CHECK[2]:
        errs.append("file name format must be on the checklist")
    # ---- the heartbeat grid
    if LUB_STEPS != [0, 4, 8, 12] or DUB_STEPS != [1, 5, 9, 13] or set(LUB_STEPS) & set(DUB_STEPS) or BAR_STEPS != 16:
        errs.append("heartbeat: lub on steps 1, 5, 9, 13 and dub on steps 2, 6, 10, 14 of 16 (0-based 0 4 8 12 and 1 5 9 13)")
    for b in range(BEATS_BAR):
        beat = range(b * STEPS_BEAT, (b + 1) * STEPS_BEAT)
        if [s for s in beat if s in LUB_STEPS] != [b * 4] or [s for s in beat if s in DUB_STEPS] != [b * 4 + 1]:
            errs.append(f"heartbeat: beat {b + 1} must hold exactly one lub (step 1 of the beat) and one dub (step 2)")
    if len(LUB_STEPS) + len(DUB_STEPS) != 8 or BAR_STEPS - 8 != 8:
        errs.append("heartbeat: 8 hits and 8 empty steps in a bar")
    if not 1 <= DUB_VEL < LUB_VEL <= 127 or (LUB_VEL, DUB_VEL) != (100, 70):
        errs.append("heartbeat: lub velocity 100, dub 70 (lub louder)")
    if COUNTS16 != ["1", "e", "&", "a"] * 4:
        errs.append("sixteenth-note counting")
    # ---- the tempo table and the map: exact fractions, an independent float method and hand-typed values
    for bpm in TEMPOS:
        beat = 60 / bpm
        got = (dec(spb(bpm), 3), fmt(float(step_s(bpm)) * 1000), dec(bar_len(bpm), 3), dec(4 * bar_len(bpm), 3))
        flo = (dec(beat, 3), fmt(round(beat / 4 * 1000, 4)), dec(240 / bpm, 3), dec(960 / bpm, 3))
        if got != WANT_TEMPO[bpm] or flo != WANT_TEMPO[bpm]:
            errs.append(f"timing at {bpm} BPM: {got}, hand-typed {WANT_TEMPO[bpm]}")
    if [(n_, a, z, b) for n_, a, z, b, _ in SECTIONS] != [(n_, a, z, b) for n_, a, z, b, _, _ in WANT_MAP]:
        errs.append("tempo map: REST 1-4 at 60, WALK 5-8 at 80, RUN 9-12 at 100, RACE 13-16 at 120, CALM 17-20 at 60")
    if [bpm_of_bar(b) for b in (1, 4, 5, 8, 9, 12, 13, 16, 17, 20)] != [60, 60, 80, 80, 100, 100, 120, 120, 60, 60]:
        errs.append("tempo by bar")
    for nm, a, z, bpm, st, ln in WANT_MAP:
        if fmt(bar_start(a)) != st or fmt(sec_len(a, z, bpm)) != ln or fmt(span_s(a, z + 1)) != ln:
            errs.append(f"section {nm}: starts {fmt(bar_start(a))} s, lasts {fmt(sec_len(a, z, bpm))} s; hand-typed {st} and {ln}")
    flo_total = sum(16 * 60 / b for b in (60, 80, 100, 120, 60))
    if abs(float(piece_len()) - flo_total) > 1e-9 or fmt(piece_len()) != "61.6" or piece_len() != F(308, 5) or beats_total() != 80 or TOTAL_BARS != 20:
        errs.append("the piece: 20 bars = 80 beats = 16 + 12 + 9.6 + 8 + 16 = 61.6 seconds")
    if dec(avg_bpm(), 1) != "77.9" or F(sum((60, 80, 100, 120, 60)), 5) != 84:
        errs.append("average tempo: 80 beats in 61.6 s is 77.9 BPM, not the 84 of the plain average")
    if dec(bar_len(80), 1) != "3.0" or fmt(span_s(9, 17)) != "17.6" or fmt(bar_start(13)) != "37.6":
        errs.append("the tempo page 'Try it' answers")
    if dec(spb(90), 3) != "0.667" or fmt(float(step_s(120)) * 1000) != "125" or dec(bar_len(100), 1) != "2.4":
        errs.append("the heartbeat page 'Try it' answers")
    if fmt(span_s(9, 17)) != fmt(span_s(9, 13) + span_s(13, 17)) or fmt(span_s(9, 13)) != "9.6" or fmt(span_s(17, 21)) != "16":
        errs.append("the form page 'Try it' answers")
    # ---- the triads, voicings and bass
    for num, (nm, notes) in WANT_CHORDS.items():
        if chord_name(num) != nm or " ".join(chord_notes(num)) != notes:
            errs.append(f"chord {num}: {chord_name(num)} {' '.join(chord_notes(num))}, expected {nm} {notes}")
        r, q = next((r_, q_) for n_, r_, q_ in LOOP if n_ == num)
        pcs = [pc_of(x) for x in chord_notes(num)]
        if [(p - pcs[0]) % 12 for p in pcs] != list(QUAL3[q]):
            errs.append(f"{nm}: semitones above the root are not {QUAL3[q]}")
        if not all(x in SCALE_C for x in chord_notes(num)):
            errs.append(f"{nm}: every note must be in C major")
        v = VOICE[num]
        if v != WANT_MIDI[num] or v != sorted(set(v)) or sorted({m % 12 for m in v}) != sorted(set(pcs)):
            errs.append(f"voicing {nm}: {v}, hand-typed {WANT_MIDI[num]}, one of each chord tone")
        if min(v) < ROLL_RANGE[0] or max(v) > ROLL_RANGE[1]:
            errs.append(f"voicing {nm} is outside the chart rows")
        if BASS[num] != WANT_BASS[num] or BASS[num] % 12 != pc_of(r) or BASS[num] >= min(v):
            errs.append(f"bass of {nm} must be its root, below the pad")
    for (root, q), want in WANT_EXTRA.items():
        if " ".join(spell3(root, q)) != want:
            errs.append(f"spelling of {root}{q}: {' '.join(spell3(root, q))}, expected {want}")
    if [LOOP[i][0] for i in range(4)] != ["I", "vi", "IV", "V"] or [LOOP[i][1] for i in range(4)] != ["C", "A", "F", "G"]:
        errs.append("the loop is C, Am, F, G")
    for i, (num, _, _) in enumerate(LOOP):
        pv = VOICE[LOOP[i - 1][0]]
        mv = sum(abs(x - y) for x, y in zip(VOICE[num], pv))
        if mv != WANT_MOVE[num]:
            errs.append(f"pad motion into {chord_name(num)}: {mv} semitones, hand-typed {WANT_MOVE[num]}")
    if sum(WANT_MOVE.values()) != 12:
        errs.append("total pad motion around the loop")
    # ---- the automation lanes
    for ln, par, pts in AUTO:
        ps = [p for p, _ in pts]
        if ps != sorted(set(ps)) or ps[0] != 1 or ps[-1] != TOTAL_BARS + 1 or any(not 0 <= v <= 100 for _, v in pts):
            errs.append(f"automation lane {ln}: points must run from position 1 to 21 in order, levels 0 to 100")
    for li, pi, what in AUTO_MOVES:
        (p0, v0), (p1, v1) = AUTO[li][2][pi], AUTO[li][2][pi + 1]
        if fmt(span_s(p0, p1)) != WANT_AUTO_SECS[what]:
            errs.append(f"automation move '{what}': {fmt(span_s(p0, p1))} s, hand-typed {WANT_AUTO_SECS[what]}")
    if fmt(8 * bar_len(60)) != "32" or fmt(8 * bar_len(100)) != "19.2" or 4 * BEATS_BAR != 16:
        errs.append("the automation page 'Try it' answers")
    if [(n_, v) for n_, v in AUTO[0][2]][1:3] != [(5, 80), (17, 80)] or AUTO[1][2][2] != (13, 100) or AUTO[2][2][2] != (13, 20):
        errs.append("automation plan: pad 80 from bar 5 to 17, cutoff fully open at 13, reverb lowest at 13")
    # ---- the form: lanes against the section table
    rows = form_rows().split("</tr>")
    for i, (ln, blocks) in enumerate(LANES):
        want = [(a, z) for k, (nm_, a, z, b_, w_) in enumerate(SECTIONS) if ln.title() in rows[k]]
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
    if (svg_count(bsvg, "lub"), svg_count(bsvg, "dub"), svg_count(bsvg, "vbar")) != (4, 4, 8):
        errs.append("heartbeat drawing: 4 lub, 4 dub, 8 velocity bars")
    hs = [float(x) for x in re.findall(r'class="vbar" x="[\d.]+" y="[\d.]+" width="[\d.]+" height="([\d.]+)"', bsvg)]
    if len(hs) != 8 or abs(hs[0] / hs[1] - 100 / 70) > 0.01 or len({round(h, 2) for h in hs[0::2]}) != 1 or len({round(h, 2) for h in hs[1::2]}) != 1:
        errs.append("heartbeat drawing: velocity bars in the ratio 100 : 70")
    xs_l = sorted(float(x) for x in re.findall(r'class="lub" x="([\d.]+)"', bsvg))
    xs_d = sorted(float(x) for x in re.findall(r'class="dub" x="([\d.]+)"', bsvg))
    if len(xs_l) == 4 and len(xs_d) == 4 and any(abs((d - l) - (xs_l[1] - xs_l[0]) / 4) > 0.05 for l, d in zip(xs_l, xs_d)):
        errs.append("heartbeat drawing: each dub is one step after its lub")
    tsvg = D.body_svg(tempo_body("recount tempo"))
    if (svg_count(tsvg, "plat"), svg_count(tsvg, "jump"), svg_count(tsvg, "sec")) != (5, 4, 5):
        errs.append("tempo drawing: 5 plateaus, 4 jumps, 5 sections")
    ys = [float(y) for y in re.findall(r'class="plat" x1="[\d.]+" y1="([\d.]+)"', tsvg)]
    if len(ys) != 5 or ys[0] != ys[4] or not ys[0] > ys[1] > ys[2] > ys[3]:
        errs.append("tempo drawing: the plateaus rise 60, 80, 100, 120 and fall back to 60")
    else:
        step_ = (ys[0] - ys[1])
        if abs((ys[1] - ys[2]) - step_) > 0.25 or abs((ys[2] - ys[3]) - step_) > 0.25:
            errs.append("tempo drawing: the vertical scale must be even (20 BPM per step)")
    ssvg = D.body_svg(scale_body("recount scale"))
    if (svg_count(ssvg, "bbar"), svg_count(ssvg, "sbar")) != (20, 20):
        errs.append("scale drawing: 20 bars in each row")
    sw = [float(w) + 2 for w in re.findall(r'class="sbar" x="[\d.]+" y="[\d.]+" width="([\d.]+)"', ssvg)]
    bw_ = [float(w) + 2 for w in re.findall(r'class="bbar" x="[\d.]+" y="[\d.]+" width="([\d.]+)"', ssvg)]
    if len(sw) == 20 and len(bw_) == 20:
        if len({round(w, 2) for w in bw_}) != 1 or any(abs(sw[i] / sw[0] - (240 / bpm_of_bar(i + 1)) / 4) > 0.01 for i in range(20)):
            errs.append("scale drawing: bars row equal widths; seconds row widths in proportion to 240 / BPM")
    rsvg = D.body_svg(roll_body("recount roll"))
    if svg_count(rsvg, "pn") != 12 or svg_count(rsvg, "band") != 4:
        errs.append("piano-roll chart: 12 notes and 4 chord bands")
    if re.findall(r'class="pnl">(\w+)<', rsvg) != [midi_name(m, num) for num, _, _ in LOOP for m in VOICE[num]]:
        errs.append("piano-roll chart: every note labelled with its letter name")
    if re.findall(r'class="chordname">(\w+)<', rsvg) != ["C", "Am", "F", "G"]:
        errs.append("piano-roll chart: the chord of every bar")
    asvg = D.body_svg(auto_body("recount auto"))
    if (svg_count(asvg, "line"), svg_count(asvg, "pt"), svg_count(asvg, "sec")) != (3, sum(len(p) for _, _, p in AUTO), 5):
        errs.append("automation drawing: 3 lines, every point drawn, 5 sections")
    for (ln, par, pts), poly in zip(AUTO, re.findall(r'class="line" points="([^"]+)"', asvg)):
        coords = [tuple(float(c) for c in p.split(",")) for p in poly.split()]
        if len(coords) != len(pts):
            errs.append(f"automation drawing: lane {ln} has {len(coords)} points, plan has {len(pts)}")
            continue
        bwa = (1500 - 250 - 24) / TOTAL_BARS
        for (x, y), (p, v) in zip(coords, pts):
            if abs((x - 250) / bwa + 1 - p) > 0.01:
                errs.append(f"automation drawing: lane {ln} point at position {p} drawn at {(x - 250) / bwa + 1:.2f}")
        order = [v for _, v in pts]
        ydr = [y for _, y in coords]
        if any((order[i] < order[j]) != (ydr[i] > ydr[j]) for i in range(len(order)) for j in range(len(order)) if order[i] != order[j]):
            errs.append(f"automation drawing: lane {ln} heights do not follow the levels")
    msvg = D.body_svg(map_body(1600, "recount"))
    for cls, want in (("sec", 5), ("tempo", 5), ("cbar", 20), ("heart", 1), ("pad", 1), ("bass", 1), ("tick", 1)):
        if svg_count(msvg, cls) != want:
            errs.append(f"form map: {svg_count(msvg, cls)} '{cls}' shapes, expected {want}")
    for ln, blocks in LANES:
        got = []
        yy = [float(y) for y in re.findall(r'<rect class="%s" x="[\d.]+" y="([\d.]+)"' % ln.lower(), msvg)]
        for m_ in re.finditer(r'<rect class="%s" x="([\d.]+)" y="[\d.]+" width="([\d.]+)"' % ln.lower(), msvg):
            x_, w_ = float(m_.group(1)), float(m_.group(2))
            bwd = (1600 - 230 - 12) / TOTAL_BARS
            got.append((round((x_ - 2 - 230) / bwd) + 1, round((x_ - 2 - 230 + w_ + 4) / bwd)))
        if got != blocks or len(yy) != len(blocks):
            errs.append(f"form map: lane {ln} draws bars {got}, plan says {blocks}")
    # ---- the dedication card and the example
    sent = [s for s in re.split(r"(?<=[.!?])\s+", EX_CARD.strip()) if s]
    if not 1 <= len(sent) <= 3 or not 15 <= len(EX_CARD.split()) <= 45:
        errs.append("the example card: one to three sentences, 15 to 45 words")
    if any(len(s.split()) < 3 for s in STARTERS):
        errs.append("sentence starters")
    # ---- art
    hero = os.path.join(HERE, "art", "hero.png")
    if not os.path.exists(hero):
        errs.append("art/hero.png missing")
    else:
        x0, y0, x1, y1 = alpha_bbox(hero)
        if x0 - HX < 38 or y0 - HY < 38 or HX + HW - x1 < 38 or HY + HH - y1 < 38:
            errs.append(f"hero: drawn area {(x0, y0, x1, y1)} is not inside the viewBox with 38+ units of padding")
    if re.search(r"black history|february|valentine|winter|mlk|christmas|love", LISTING_TITLE, re.I):
        errs.append("LISTING_TITLE must not carry a seasonal word")
    if not LISTING_TITLE.startswith("Logic Pro") or len(LISTING_TITLE) > 80 or "Logic Pro" not in LISTING_TITLE[:30]:
        errs.append("LISTING_TITLE: 'Logic Pro' in the first 30 characters, 80 characters at most")
    return errs


def count_claim_errors(texts):
    """Every stated number of bars equals a bar count from the plan."""
    errs = []
    allowed_bars = {1, 2, 3, 4, 5, 6, 8, 9, 12, 13, 16, 17, 20, 21}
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
    for need in ("No audio, recordings, lyrics, notation, presets", "invented plan on paper", "lub-dub", "heartbeat", "Tempo track", "Step Sequencer", "Drum Machine Designer", "Piano Roll",
                 "60 BPM", "120 BPM", "61.6 seconds", "20 bars", "if your version", "Valentine", "dedication", "automation", "low-pass", "cutoff", "reverb", "Send", "Read",
                 "Keyboard Player", "Bass Player", "Smart Tempo", "Tempo List", "0 dBFS", "velocity", "sixteenth", "tempo change"):
        if need.lower() not in txt.lower().replace("- ", "-"):
            errs.append(f"PDF must say: '{need}'")
    if "What changed" in txt or "Kept as I wrote it" in txt or "my project menu" in txt or "my Digital Music Production" in txt:
        errs.append("ORIGINAL kit: no wording about changes to an owner's sheet")
    if GRADES_TEXT != "9–12" or "Grades 9–12" not in txt:
        errs.append("PDF: 'Grades 9–12'")
    for w in ("colour", "favour", "centre", "licence", "grey", "metre", "organis", "recognis", "practise", "analyse", "whilst", "crotchet", "quaver", "initialis"):
        if w in txt.lower().replace("greyscale", ""):
            errs.append(f"US spelling: '{w}' in the PDF")
    if re.search(r"\b(QA|inspector|gen\.py|--check)\b", txt + " " + alldeck):
        errs.append("internal QA wording in buyer-facing text")
    if re.search(r"\bAI\b|artificial intelligence|AI tools|AI-generated|handmade|hand-checked|classroom-tested", txt + " " + alldeck, re.I):
        errs.append("no AI wording and no handmade / hand-checked / classroom-tested claims anywhere")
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
    # ---- the heartbeat page
    rh = raw("heart")
    for bpm in TEMPOS:
        w = WANT_TEMPO[bpm]
        row = f"{bpm} {bpm} {w[0]} {w[1]} {w[2]}"
        if row not in rh:
            errs.append(f"heartbeat page: row '{row}' is not printed")
    need_all(rh, "heartbeat page", ("Step 1: build the heartbeat", "Beat = 60 ÷ BPM s", "Step = beat ÷ 4", "Bar = 4 beats = 240 ÷ BPM s", "Heart rate = BPM",
                                    "Answers: 1. 0.667 s (60 ÷ 90). 2. 0.125 s = 125 ms (0.5 ÷ 4). 3. 4 heartbeats, in 2.4 s (240 ÷ 100).",
                                    "HEARTBEAT", "VELOCITY", "lub", "dub", "My heartbeat", "Check my heartbeat"))
    # ---- the tempo page
    rt = raw("tempo")
    for nm, a, z, bpm, st, ln in WANT_MAP:
        row = f"{nm.title()} {a}–{z} {bpm} {fmt(bar_len(bpm))} {ln} {st}"
        if row not in rt:
            errs.append(f"tempo page: row '{row}' is not printed")
    need_all(rt, "tempo page", ("Step 2: set the tempo map", "240 ÷ BPM seconds", "16, 12, 9.6 and 8 seconds", "Whole piece 1–20", "61.6", "80 × 60 ÷ 61.6 = 77.9 BPM",
                                "Answers: 1. 3 s (240 ÷ 80). 2. 17.6 s (9.6 + 8). 3. 37.6 s (16 + 12 + 9.6).", "IN BARS", "IN SECONDS", "REST", "RACE", "CALM", "What Logic reads", "Check my tempo map"))
    # ---- the chords page
    rc = raw("chords")
    for num, (nm, notes_) in WANT_CHORDS.items():
        row = f"{num} {nm} {notes_} {' '.join(str(m) for m in WANT_MIDI[num])} {WANT_BASS[num]} {WANT_MOVE[num]}"
        if row not in rc:
            errs.append(f"chords page: row '{row}' is not printed")
    need_all(rc, "chords page", ("Step 3: add the pad and bass", "MIDI note 60 as C3", "Answers: 1. D F A. 2. E G B. 3. 2 semitones (G, MIDI 67, rises to A, MIDI 69).", "Keep the heart in front", "My sounds", "Check my pad and bass"))
    # ---- the automation page
    ra = raw("auto")
    for li, pi, what in AUTO_MOVES:
        ln, par, pts = AUTO[li]
        (p0, v0), (p1, v1) = pts[pi], pts[pi + 1]
        row = f"{what} {ln.title()} {p0} to {p1} {p1 - p0} {WANT_AUTO_SECS[what]}"
        if row not in ra:
            errs.append(f"automation page: row '{row}' is not printed")
    need_all(ra, "automation page", ("Step 4: draw the automation", "PAD VOLUME", "FILTER CUTOFF", "REVERB SEND", "parameter: Volume", "Press A", "Read",
                                      "Answers: 1. 32 s (8 × 4). 2. 19.2 s (8 × 2.4). 3. 16 beats (4 bars × 4).", "Why these moves", "My automation", "Check my automation"))
    # ---- the form page
    rf = raw("form")
    for nm, a, z, bpm, what in SECTIONS:
        s0, s1 = bar_start(a), bar_start(z + 1)
        row = f"{nm.title()} {a}–{z} {bpm} {fmt(s0)} to {fmt(s1)} {what_plays(a, z)}"
        if row not in rf:
            errs.append(f"form page: row '{row}' is not printed")
    need_all(rf, "form page", ("Steps 5 and 6: layer the form and check the time", "16 + 12 + 9.6 + 8 + 16 = 61.6 seconds", "80 beats", "Answers: 1. 28 s (the start of bar 9). 2. 17.6 s (bars 9 to 16: 9.6 + 8). 3. 16 s (bars 17 to 20 at 60 BPM).",
                               "HEART", "PAD", "BASS", "TICK", "TEMPO", "CHORDS", "0 dBFS", "Bounce", "My form"))
    # ---- the card page
    rd = raw("card")
    need_all(rd, "card page", ("Step 6, part 2: write your dedication", "The rules", "One to three sentences, about 15 to 45 words", "Sentence starters", "A DEDICATION", "Check my card", "no last names or private details"))
    for s_ in STARTERS:
        if s_ not in rd:
            errs.append(f"card page: starter '{s_}' is not printed")
    # ---- the worked example prints its numbers and its card
    rx = raw("example")
    need_all(rx, "worked example", ("16, 12, 9.6, 8 and 16 seconds", "61.6 seconds", "21.6 seconds", "an invented plan on paper", "copies a beat someone else made", "velocity 100", EX_CARD))
    up = open(os.path.join(HERE, "UPLOAD.md"), encoding="utf8").read()
    errs += step_ref_errors(up, "UPLOAD.md")
    errs += count_claim_errors([("UPLOAD.md", up)])
    if "Grades 9-12" not in up or "`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade`" not in up:
        errs.append("UPLOAD.md: grades 9-12 in the description and section 3")
    if "no audio" not in up.lower() or "Open questions" not in up or "Facts checked" not in up:
        errs.append("UPLOAD.md: must say no audio is included, record the facts checked and the open questions")
    if re.search(r"\bAI\b", up) or "AI tools" in up or re.search(r"handmade|hand-checked|classroom-tested", up, re.I):
        errs.append("UPLOAD.md: no AI wording and no handmade claims")
    for closing in ("Part of the Hudson Beat Logic Pro project series", "Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this", "Follow the Hudson Beat store for new music resources every week"):
        if closing not in up:
            errs.append(f"UPLOAD.md: closing line missing: {closing}")
    m = re.search(r"= 1 cover \+ (\d+) teacher \+ (\d+) student \+ 1 terms page", up)
    if not m or 2 + int(m.group(1)) + int(m.group(2)) != len(PLAN) + 0:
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
    return ("the lub-dub grid (16 steps a bar, lub on steps 1, 5, 9, 13 and dub on 2, 6, 10, 14, one heartbeat to every beat, velocities 100 and 70); seconds per beat, per sixteenth step, per bar and per four bars at four tempos (exact fractions, "
            "an independent float method and hand-typed values: 1 s, 0.75 s, 0.6 s and 0.5 s a beat); the tempo map (60, 80, 100, 120 and 60 BPM at bars 1, 5, 9, 13 and 17, sections of 16, 12, 9.6, 8 and 16 seconds starting at 0, 16, 28, 37.6 and 45.6, "
            "80 beats in 61.6 seconds, an average of 77.9 BPM against the plain average of 84); the triads C, Am, F and G spelled by stacked letters, the pad voicings as MIDI numbers against hand-typed values with their motion, the bass roots; "
            "the three automation lanes (points in order from position 1 to 21) and the length of each move in seconds from the tempo map; the heartbeat grid, tempo map, bars-against-seconds view, piano-roll chart, automation lanes and form map recounted from the data; "
            "the dedication example (one to three sentences); 'Step N' references, page references and class badges agree with the plan; every drawing renders alone on a transparent ground with no ink at its edges; the hero is the pre-made art whole inside "
            "its viewBox; footer gap and dark-box padding on pages and slides; edges of cover.png and previews clear; no audio, lyrics, existing tune or student work; only features of Logic Pro are named and version-specific controls are hedged; no AI wording; "
            "grades 9-12; tags and subjects are not headings; no 'what changed' page (ORIGINAL); outputs newer than gen.py.")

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
    n_student = (PLAN.index("reflect") + 1) - (PLAN.index("heart") + 1) + 1
    assert 2 + n_teacher + n_student == np_, "page-count list must total the PDF"
    nt = len(LISTING_TITLE)
    desc = (f"{DESC_START} students build a 20-bar piece in Logic Pro on a heartbeat kick and learn tempo changes and automation by hearing them. They program a lub-dub on sixteenth-note steps, one heartbeat to every beat, so the tempo in BPM is the heart rate; "
            f"they draw a tempo map that moves from 60 BPM (rest) to 80 (walk), 100 (run), 120 BPM (race) and back to 60 (calm), four bars each, and work out what every change does to the seconds. A pad plays a four-chord loop (C, Am, F, G) with a bass and a soft tick, "
            f"and three automation lanes (pad volume, filter cutoff with a low-pass filter, and reverb send) build the excitement and then calm it. The piece is 20 bars and 61.6 seconds. "
            f"Made for Valentine's Day month or any time of year: students also write a short dedication of one to three sentences for a friend, a family member or the class on a printed card, with no romantic pressure and nothing they have to share.\n\n"
            f"Every setting is backed by a number the student works out and a table checks: a beat at 60 BPM = 60 ÷ 60 = 1 second, a bar = 240 ÷ BPM, so four bars last 16, 12, 9.6, 8 and 16 seconds at the five tempos and the whole piece lasts 16 + 12 + 9.6 + 8 + 16 = 61.6 seconds. "
            f"The average tempo is 80 beats in 61.6 seconds, about 77.9 BPM, not the 84 of a plain average. Automation sits on bars, so the filter's 8-bar opening takes 12 + 9.6 = 21.6 seconds, where 8 bars at 60 BPM would take 32. "
            f"The project takes {CLASSES} class periods (the pacing guide also shows two and four) and is an original Hudson Beat project; the steps are written for Logic Pro (the Step Sequencer, the Tempo track, automation), while the ideas "
            f"(tempo, tempo changes, automation, filtering) carry over to GarageBand and other music software.\n\n"
            f"WHAT'S INCLUDED (ZIP: {np_}-page PDF = 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page, plus {ns}-slide intro deck as .pptx and PDF)\n"
            f"• Teacher pages: how to use, project overview, setup, a {CLASSES}-class pacing guide with the deck slides for each class, two pages of teacher notes (struggles, variations, resources, grading), a Logic quick reference and a worked example with a sample dedication ({n_teacher} pages)\n"
            f"• Student pages: a heartbeat page (the 16-step lub-dub grid with velocities, seconds per beat, step and bar at four tempos, practice questions with answers), a tempo page (the tempo map, a bars-against-seconds drawing, section lengths and start times), "
            f"a chords page (a piano-roll chart of the pad voicings, bass roots and how far each note moves), an automation page (three lanes with their points and how long each move lasts), a form page (a 20-bar map, section times, layer plan, mix and bounce checklists), "
            f"a dedication card with rules and sentence starters, the 3-page project sheet (overview, goals, vocabulary, requirements, steps, tips, submission checklist), the /{RUBRIC_TOTAL} rubric, a vocabulary page, a feedback planner and a reflection page ({n_student} pages)\n"
            f"• Teacher-presented intro deck, {ns} slides with speaker notes on every slide: a tap-the-pulse think-and-share, the lub-dub grid, the tempo map, bars against seconds, the Logic steps, the pad chart, the three automation lanes, the form, the dedication card, what to turn in and the rubric\n\n"
            f"THE THREE CLASS PERIODS\n"
            f"• Class 1: hear the idea; build the heartbeat on the Step Sequencer; set the tempo map and check the time at each section\n"
            f"• Class 2: pad and bass; draw the three automation lanes and time each move\n"
            f"• Class 3: layer the 20-bar form; the dedication card; check, bounce, present and reflect\n\n"
            f"WHAT STUDENTS LEARN\n"
            f"• Rhythm and tempo: a sixteenth-note grid, BPM as beats per minute and seconds per beat, bar and section\n"
            f"• Tempo changes: a tempo map and its arithmetic, and why the average tempo is not the plain average\n"
            f"• Automation: volume, filter cutoff and reverb send drawn as points on bars, and what the tempo does to their length\n"
            f"• Form and care: 20 bars at five tempos and a short, kind dedication for someone\n\n"
            f"GOOD TO KNOW\n"
            f"• There is no audio in this resource, no lyrics, no existing tune, no presets and no student work. Every chart and groove is original and students make every sound themselves\n"
            f"• Requires Logic Pro on a Mac; nobody has to read notation. Where a control may differ between versions, the pages say \"if your version has it\" and describe effects by what they do\n"
            f"• Rubric: 5 categories scored 1-5, /{RUBRIC_TOTAL}; the final grade is the average of the student's and the teacher's score\n"
            f"• Grades 9-12; music technology or music production classes\n"
            f"• The deck uses the free Oswald and Source Sans 3 fonts (built into Google Slides); install them for PowerPoint or Keynote, or present the PDF copy, which shows the intended look\n"
            f"• Every student page prints well in black and white\n\n"
            f"Logic Pro is a product of Apple Inc., named only to describe compatibility. This resource is not affiliated with Apple.\n\n"
            f"Part of the Hudson Beat Logic Pro project series\n"
            f"Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this\n"
            f"Follow the Hudson Beat store for new music resources every week")
    md = f"""# UPLOAD: Heartbeat, original Logic Pro project (TpT 131)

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
({nt} characters; the limit is 80.) "Logic Pro" opens the title (METADATA-GUIDE: in the first 30 characters). The title leaves out "Valentine" and other season words because TpT's Seasonal Titles notice blocked a holiday-named title once (see 027); the plain search phrases are "Tempo Changes", "Automation", "Heartbeat" and "Beat". The occasion stays in the tags, the description and the cover.

## 2. Description

```
{desc}
```

## 3. Grades

9th, 10th, 11th, 12th (`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade` in tpt.json), as tpt/METADATA-GUIDE.md prescribes for every music-production item.

## 4. Subjects and tags

- Subjects in tpt.json: {"; ".join(SUBJECTS)} (all are in `tpt/SUBJECT-OPTIONS.json` and none is a heading)
- Tags in tpt.json: {", ".join(TAGS)} (six exact entries of `tpt/TAG-OPTIONS.json`, checked with `tools/tpt-validate.py`; the limit is 6). "Holiday" and "Seasonal" are headings and are not used; "Valentine's Day" and "Winter" are real entries.
- Formats: PDF (add PowerPoint or ZIP if TpT offers it)
- Answer key: left out of tpt.json (there is none; the practice answers are printed under each "Try it" box and the worked example is a model)

## 5. Resource type

- Projects
- Unit Plans
- PowerPoint Presentations

## 6. Standards (optional)

National Core Arts Standards, Music (Music Technology, high school): MU:Cr2.1, MU:Cr3.1, MU:Pr6.1, MU:Cn10.0. Tag only if it matches how the teacher uses it.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. Inside the $8-12 holiday Logic kit range, as the queue set it, for a kit with {np_} pages + {ns} slides, a 16-step heartbeat grid, a tempo map with section times, a bars-against-seconds drawing, piano-roll pad charts, an automation page and a 20-bar form map. List in January for Valentine's Day (14 February); build date 11 Dec 2026.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the {CLASSES}-class pacing guide, the heartbeat page, the tempo page and the automation page. "Number of pages or slides" is {np_ + ns} ({np_} pages + {ns} slides).

## 9. Before you click publish

- [ ] **Needs QA approval first.** This is a new kit (not yet on TpT); the Manager releases it only after a QA `**Verdict: APPROVED**`. Season rule: a February kit (Valentine's Day, 14 February); list it in the 2-8 week window before the holiday, in January.
- [ ] Cover and previews show "HUDSON BEAT" in type; PDF footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] No school name, logo, student names or work, audio, video, lyrics, recording or Logic session anywhere (`gen.py --check` scans every output and every file in this folder).
- [ ] **No copyrighted music.** Every chart, pad voicing and groove is original to this kit (the chords are general music theory); no song is named and no lyric appears. QA.md lists the sources of the theory facts.
- [ ] **Art.** The cover, the deck and the PDF cover use the pre-made heart-and-bass-drum art (`art/hero.png`, unchanged, cropped to its drawn area; logged in the art usage list). The other drawings are made in code (the heartbeat grid, the tempo map, the bars and seconds views, the piano-roll chart, the automation lanes and the form map): no people, animals or instruments are drawn by hand.
- [ ] **Numbers checked (all recomputed in `gen.py --check`).** Beat = 60 / BPM, bar = 240 / BPM, sixteenth step = beat / 4: at 60, 80, 100 and 120 BPM a bar is 4, 3, 2.4 and 2 s. Sections of four bars last 16, 12, 9.6, 8 and 16 s, start at 0, 16, 28, 37.6 and 45.6 s and total 61.6 s (80 beats, 77.9 BPM on average). The triads are spelled by stacked letter names and checked by semitone counts; every pad voicing's MIDI notes and motion are listed. The automation moves last 16, 21.6, 9.6 and 16 s from the tempo map.
- [ ] **Facts checked.** The music-theory facts (triads, the sixteenth-note grid, beats per minute, seconds per beat, automation as points joined by lines) and the Logic features named are listed in QA.md. The heart-rate wording is musical, not medical: the pages call the tempos choices named for how a heart feels.
- [ ] **Original project.** Built with `ORIGINAL = True` in `tpt/_dmp2_common/dmp2.py` (like 031 to 126): no "what changed" page and no disclosure line. The reflection page is the shared Reflection element, scored in the rubric's "Dedication & Reflection" row. `dmp2.py` is unchanged.
- [ ] **Logic Pro names to confirm on a Mac with a current Logic.** Software Instrument tracks, Drum Machine Designer and the Step Sequencer (hedged, with a Piano Roll alternative), the Tempo track in the Global Tracks and how it draws a change (jump or slope, hedged), the Tempo List (hedged), Smart Tempo's Keep mode (hedged), the time display (hedged), the Piano Roll, Alchemy's filter (hedged), the Keyboard Player and Bass Player Session Players (hedged), automation (key A, the parameter menu, Read mode), Send slots and a reverb on a bus (hedged), the Mixer and Bounce.
- [ ] **Open questions for the owner:** (1) **Title.** The title has no season word on purpose; the cover carries "A Valentine's Day Logic Pro project". (2) **Dedication.** The dedication card is a printed page, not a recording, and is written for a friend, a family member or the class; the owner may want a different tone. (3) **Price.** $8.00 as the queue set it. (4) **Hero art.** The drum in the pre-made art is a real object; the owner may want to look at it.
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
        f'<div style="position:absolute;left:44px;right:44px;top:636px;height:282px;background:{ACCENT};border-radius:18px"></div>'
        # the hero art, whole, overlapping the block's top edge
        f'<div style="position:absolute;left:40px;top:46px;width:540px">{D.body_svg(hero_body())}</div>'
        # a real page, slightly rotated, fully on the white ground
        f'<div class="shot" style="position:absolute;left:640px;top:54px;width:250px;transform:rotate(3deg);box-shadow:5px 5px 0 rgba(0,0,0,.35)"><img src="tempo.png"></div>'
        # two callout ribbons, clear of the page above and at least 40 px clear of the title block below
        f'<div class="rib" style="right:52px;top:412px;font-size:28px;transform:rotate(-3deg)">{len(SLIDES)}-slide deck included</div>'
        f'<div class="rib" style="right:52px;top:460px;font-size:28px;background:{ACCENT};border:3px solid #000;transform:rotate(-3deg)">{CLASSES} class periods</div>'
        # the title block, white on the colour block
        f'<div style="position:absolute;left:44px;right:44px;top:652px;text-align:center;color:#fff">'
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
    steps = [("1", "Build the heartbeat", "heart.png", "A lub-dub on 16 steps, in seconds"),
             ("2", "Change the tempo", "tempo.png", "Five tempos, 61.6 seconds"),
             ("3", "Automate it", "auto.png", "Three lanes, each one timed")]
    cols = ""
    for i, (n, t, img, cap) in enumerate(steps):
        x = 30 + i * 322
        cols += (f'<div style="position:absolute;left:{x}px;top:252px;width:298px">'
                 f'<div style="display:flex;gap:12px;align-items:center;height:84px"><div class="stepn">{n}</div><div class="hd" style="font-size:27px;text-align:left;white-space:normal;line-height:1.02">{t}</div></div>'
                 f'<div class="shot" style="margin-top:20px;margin-right:10px"><img src="{img}"><div class="swm" style="font-size:40px">PREVIEW</div></div>'
                 f'<div class="sub" style="font-size:27px;margin-top:24px;line-height:1.15;white-space:normal;font-weight:400">{cap}</div></div>')
    call = (f'<div style="position:absolute;left:44px;right:44px;top:830px;background:{ACCENT};border:3px solid #000;border-radius:14px;color:#fff;text-align:center;padding:10px 0 12px">'
            f'<div class="hd" style="font-size:34px">Also: pad chart, form map, card and {len(SLIDES)} slides</div></div>')
    inner = f'<div style="position:absolute;left:0;right:0;top:64px;text-align:center">{D.sq_head(2)}</div>' + cols + call
    return _sq2(inner, SQ_BANDS[2])


def preview2_3(imgs):
    """Thumbnail 4: what is included: three pages side by side, each whole, and a deck slide with the list."""
    items = ("Heartbeat grid and tempo map", "Three automation lanes, timed", f"{len(SLIDES)}-slide intro deck, .pptx + PDF", "No audio files")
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
