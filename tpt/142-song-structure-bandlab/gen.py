#!/usr/bin/env python3
"""BandLab project kit: Beat From Nothing in BandLab, a drum programming unit (TpT 138): the teacher resource, the intro deck and the listing files.

    python3 gen.py            build everything into this folder (also writes UPLOAD.md)
    python3 gen.py --lowres   same, but square images at scale 1 and small page shots (self-check only; --check rejects it)
    python3 gen.py --check    verify content and layout: the 16-step grids (four patterns, hit counts, counts 1 e & a), seconds per beat, per step, per bar and per 16 bars at four tempos
                              (exact fractions, an independent float method and hand-typed values), the AABA form (four 4-bar sections at 96 BPM, 2.5 s a bar, 10 s a section, 40 s in all),
                              the worked example (A differs from the starter in at least two steps, B differs from A in one row), the drawings recounted from the data, 'Step N' references,
                              page references computed from the plan, class badges, drawings rendered alone on a transparent ground (no ink within 4 px of the edge), files, fonts, fit and overlap,
                              dead space, footer gap, black-box padding, cover and preview edges, banned strings, tpt.json and UPLOAD.md

An ORIGINAL Hudson Beat project (dmp2.ORIGINAL = True), a port of the idea of 008 (drum programming from nothing, AABA form, a first mix) for the free, web-based BandLab Studio. Students program a
one-bar beat on a 16-step grid in BandLab's Drum Machine, make an A groove and a B groove that differs by one change, arrange them A A B A over 16 bars at 96 BPM (40 seconds), mix with volume and pan,
export a mixdown, present and reflect. No audio ships and no existing song is named. The hero is a drum-grid drawing made in code. The shared builder is forked here as dmp2.py (the shared copy in
../_dmp2_common is untouched) so the kit can name another program, list grades 7-12 and skip the Logic-only wording.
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
sys.path.insert(0, HERE)
import dmp2 as D  # noqa: E402

ORIGINAL = True
DAW = "BandLab"
SLUG = "beat-from-nothing-bandlab-project"
TITLE = "Beat From Nothing"
ACCENT = "#0E7C86"          # this product's single accent: deep teal
ACC_LIGHT = "#D5EEF0"
PRICE = "8.00"
CLASSES = 4
GRADES_TEXT = "7–12"
GRADES_OK = True            # dmp2.py (forked here) accepts this kit's grade list
GRADE_SLUGS = ["7th-grade", "8th-grade", "9th-grade", "10th-grade"]     # TpT takes at most four grades; the listing text says 7-12
TAGS = ["Project-based Learning", "Projects", "Unit Plans", "Career and Technical Education", "Activities", "Printables"]     # exact entries of tpt/TAG-OPTIONS.json, none a heading
SUBJECTS = ["Music", "Music Composition", "Computer Science - Technology"]     # all in SUBJECT-OPTIONS.json, none a heading
ANSWER_KEY = None
LISTING_TITLE = "BandLab Beat Making Unit | Drum Machine Beat Project | Music Tech Gr 7-12"
DESC_START = "BandLab beat making unit for middle and high school music technology:"
DESC_MUST = ["16-step", "96 BPM", "AABA", "16 bars", "40 seconds", "Drum Machine", "free", "no audio"]
ZIP_DIR = "Beat From Nothing in BandLab - Hudson Beat"
ZIP_DATE = (2026, 12, 12, 12, 0, 0)
TYPE = "Original Project"
PROJ_LINE = "Music Technology | <i>Program a beat from nothing, change one thing, build it into AABA form</i> | 4 class periods"
DECK_STRAP = "A beat-programming unit"
REFLECT_ROW = "Presentation &amp; Reflection"
TRADEMARK = ("BandLab is a trademark of its owner, named only to describe compatibility; this resource is not affiliated with or endorsed by BandLab. "
             "It contains no BandLab logos, screenshots or content.")
REF_NOTE = ("Written from BandLab’s public help pages. BandLab changes its Studio from time to time and the web and phone apps differ, so check each step in your own Studio before you teach it. "
            "BandLab is named only to describe what the project needs; this resource is not affiliated with or endorsed by BandLab, and it shows no BandLab logo or screenshot.")
# split so this file never contains them (the --check scan reads every file in this folder)
BANNED_EXTRA = ["Rud" + "olph", "Fro" + "sty", "Gri" + "nch", "Santa Claus " + "Is", "Jingle Bell " + "Rock", "Feliz " + "Navidad",
                "Mari" + "ah Carey", "Spoti" + "fy", "You" + "Tube", "Nin" + "tendo", "Ro" + "land", "Ab" + "leton", "FL " + "Studio", "Sound" + "Cloud", "Tik" + "Tok",
                "Pro " + "Tools", "Chat" + "GPT", "Ale" + "xa", "Si" + "ri", "Garage" + "Band", "Logic" + " Pro", "Apple" + " Loops", "Billie" + " Jean", "Michael" + " Jackson",
                "Beat" + "les", "Dis" + "ney", "Bill" + "board", "Ben" + "sound", "Sound" + "trap", "Chrome" + "book", "Google" + " Drive", "Can" + "va", "Wik" + "ipedia"]

# ================================================================ page plan (cover, teacher pages 2-9, student pages 10-21, terms 22)
PLAN = ["cover", "howto", "overview", "setup", "pacing", "tn1", "tn2", "logicref", "example",
        "kit", "listen", "beat", "groove", "form", "proj1", "proj2", "proj3", "rubric", "vocab", "present", "reflect", "terms"]


def pg(k):
    return PLAN.index(k) + 1


# ================================================================ the music (every number is verified in --check)
F = Fraction
BPM = 96
BEATS_BAR = 4
STEPS_BEAT = 4                              # sixteenth-note steps in a beat
BAR_STEPS = BEATS_BAR * STEPS_BEAT          # 16
COUNTS16 = ["1", "e", "&", "a"] * BEATS_BAR
TOTAL_BARS = 16
TEMPOS = (60, 80, 96, 120)                  # the timing table's rows
ODD = list(range(1, BAR_STEPS, 2))          # steps 1 3 5 ... 15: the eighth notes
# the four named patterns: (name, kick steps, snare steps, hi-hat steps); steps are counted 1 to 16
PATTERNS = [("Backbeat", [1, 9], [5, 13], ODD),
            ("Four on the floor", [1, 5, 9, 13], [5, 13], [3, 7, 11, 15]),
            ("Syncopated kick", [1, 3, 11], [5, 13], ODD),
            ("Half-time", [1], [9], ODD)]
STARTER = PATTERNS[0]                       # built in Class 1 on page @KIT
LISTENING = PATTERNS[1:]                    # heard in Class 1 (page @LISTEN); the key is on page @BEAT
HITS = [len(k) + len(s) + len(h) for _, k, s, h in PATTERNS]       # 12 10 13 10
# the worked example: a student's A groove (two changes from the starter) and B groove (one change from A)
EX_A = ([1, 9, 11], [5, 13], ODD + [16])                           # kick added on step 11, hi-hat added on step 16
EX_B = ([1, 9, 11], [5, 13], list(range(1, BAR_STEPS + 1)))        # the hi-hat plays every step
# the form: four 4-bar sections, A A B A
SECTIONS = [("A", 1, 4, "the groove"), ("A", 5, 8, "the groove again"), ("B", 9, 12, "one change"), ("A", 13, 16, "the groove returns")]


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


def bar_start(b):
    """Seconds from the start to the start of bar b (b may be 17: the end of bar 16); every bar lasts 240 / 96 = 2.5 s."""
    return (b - 1) * bar_len(BPM)


def piece_len():
    return bar_start(TOTAL_BARS + 1)


def beats_total():
    return TOTAL_BARS * BEATS_BAR


def count_of(step):
    return COUNTS16[step - 1]


def beat_of(step):
    return (step - 1) // STEPS_BEAT + 1


# ================================================================ the project text (original; students read these pages)
OVERVIEW = ("Make a beat from nothing in BandLab. Students learn the parts of a drum beat, hear and map three patterns on a 16-step grid, then program a one-bar beat in BandLab’s Drum Machine and make it their own: "
            "an A groove, and a B groove that changes one thing. They arrange the form A A B A over 16 bars at 96 BPM, which lasts 40 seconds, mix it with volume and pan, "
            "export a mixdown, present it and reflect. Nobody needs to read notation, and no loops or ready-made grooves are used.")
GOALS = ["Name the kick, snare and hi-hat, say what each does, and program them on a 16-step grid in BandLab’s Drum Machine",
         "Count a bar as 1 e & a, 2 e & a, 3 e & a, 4 e & a, and work out the seconds in a beat, a step, a bar and 16 bars at 96 BPM",
         "Make an A groove and a B groove that changes one thing, and arrange them A A B A over 16 bars, 40 seconds",
         "Balance the drums with volume and pan, export a mixdown, and explain your choices to classmates"]
VOCAB = [("Kick drum", "The low, deep drum sound; it keeps the pulse"),
         ("Snare drum", "The sharp, cracking drum sound; it often marks beats 2 and 4"),
         ("Hi-hat", "The short, ticking cymbal sound that fills in the small steps"),
         ("Step", "One box on the grid; here a sixteenth note, a quarter of a beat"),
         ("Pattern", "A group of drum hits on the grid that lasts a set number of bars"),
         ("Tempo (BPM)", "The speed of the beat, in beats per minute; 96 BPM is 96 beats in 60 seconds"),
         ("Loop", "A short pattern that repeats again and again"),
         ("AABA form", "A plan of four sections: A, A again, a different B, and A returns")]
REQS = ["Program the starter beat (Backbeat) in BandLab’s Drum Machine at 96 BPM and count its hits (page @KIT)",
        "Hear three patterns and map them on 16-step grids (page @LISTEN)",
        "Build your A groove: a kick, a snare and a hi-hat, with at least two steps changed from the starter (page @GROOVE)",
        "Build your B groove: your A groove with one change (page @GROOVE)",
        "Arrange A A B A over 16 bars, 40 seconds (page @FORM)",
        "Balance the sounds with volume and pan, and export a mixdown (page @FORM)",
        "Complete the reflection and present your beat (pages @PRESENT and @REFLECT)"]
FILE_NAME = "“Your Name – Beat From Nothing”"
STEP_NAMES = ["Learn the kit and the grid", "Build the starter pattern", "Build your A groove", "Build your B groove", "Arrange A A B A", "Mix and export", "Present &amp; get feedback"]
STEPS = ["<b>Learn the kit and the grid</b> — Name the kick, snare and hi-hat, count a bar as 1 e &amp; a, 2 e &amp; a and so on, and map three patterns you hear (pages @KIT and @LISTEN)",
         "<b>Build the starter pattern</b> — In BandLab’s Drum Machine, set 96 BPM and program the Backbeat on 16 steps; then build the three patterns from the key (pages @KIT and @BEAT)",
         "<b>Build your A groove</b> — Change at least two steps of the starter and keep a kick, a snare and a hi-hat; plan it on the grid first (page @GROOVE)",
         "<b>Build your B groove</b> — Copy your A groove into a second pattern, or draw the same boxes again, and change exactly one thing about it (page @GROOVE)",
         "<b>Arrange A A B A</b> — Put your patterns on the track so A plays in bars 1–8, B in bars 9–12 and A again in bars 13–16: 16 bars, 40 seconds (page @FORM)",
         "<b>Mix and export</b> — Set volume and pan so every drum can be heard, then export a mixdown of the 16 bars (page @FORM)",
         "<b>Present &amp; get feedback</b> — Write three questions for classmates. Play your beat, point out the A and B sections, "
         "and answer at least 2 of each classmate’s questions. Then reflect (page @REFLECT)."]
TIPS = ["Say the count out loud as you click: 1 e & a, 2 e & a. If you can say it, you can place it.",
        "Start with the kick and snare, listen, and add the hi-hat last.",
        "Change one thing at a time and listen after each change, so you know what it did.",
        "Turn things down before you turn anything up, and keep a little room in the volume."]
CHECK = ["Exported mixdown of your 16 bars, about 40 seconds long",
         "Your BandLab project saved in your account",
         f"Files named correctly: {FILE_NAME}",
         "A groove and B groove planned on page @GROOVE",
         "Rubric self-score done (page @RUBRIC)",
         "I can say what changed between my A and my B"]
RUBRIC_NOTE = "Each category is scored 1–5. Score yourself first; the final grade is the average of your score and your teacher’s."
LEVELS = [1, 2, 3, 4, 5]
RUBRIC = [
    ("A Groove", ["No beat pattern", "A drum pattern, but it has no kick, snare or hi-hat, or it is not on 16 steps", "A kick, a snare and a hi-hat on the grid, at 96 BPM, with at least two steps changed from the starter",
                  "Correct, and the kick and snare land on beats you can name", "Correct and confident; you can say each hit’s count (1 e & a) and the length of a step in milliseconds"]),
    ("B Groove", ["No B section", "A B section, but it is the same as A or very different", "A B groove that changes exactly one thing from A",
                  "One clear change that you can point out and hear", "One clear change that makes A feel fresh when it returns; you explain why you chose it"]),
    ("Form & Time", ["No form", "Fewer than 16 bars, or the sections are unclear", "16 bars, 40 seconds, in the form A A B A",
                     "Correct form, and the sections start at 0, 10, 20 and 30 seconds", "Correct and checked: you can give any section’s start time and the number of beats"]),
    ("Mix & Sound", ["Nothing can be heard clearly", "Some drums are too loud or too quiet, or the sound is crunchy", "Every drum can be heard and nothing sounds crunchy or distorted",
                     "Clear levels, with the kick and snare strong and the hi-hat softer; pan used on purpose", "A balanced mix with sounds chosen on purpose for the mood"]),
    ("Presentation & Reflection", ["Presentation or reflection missing", "A short presentation, or a thin reflection", "A presentation that points out A and B, and a completed reflection",
                                   "A clear presentation, specific answers to classmates and a thoughtful reflection", "A confident presentation, thoughtful answers and an insightful reflection"]),
]
RUBRIC_TOTAL = 25
RUBRIC_SHORT = ["A kick, snare and hi-hat on the right steps",
                "One clear change in the B groove",
                "A A B A over 16 bars, 40 seconds",
                "Every drum heard, with nothing crunchy",
                "A clear talk and an insightful reflection"]
RUBRIC_SLIDE_LINE = "Scored 1–5 · final grade = average of your score and mine, out of 25"
RUBRIC_ROW_PITCH = 0.86
RUBRIC_LINE_Y = 6.3

# ================================================================ teacher notes
TN_REINFORCES = ("Teaches the building blocks of a beat by making them audible. Students name the kick, snare and hi-hat, count a bar in sixteenth-note steps, work out what 96 BPM means in seconds, "
                 "program their own groove in BandLab’s Drum Machine, change one thing to make a B section, and arrange the sections into A A B A. A first mixing lesson adds volume and pan.")
STRUGGLES = ["Hits land on the wrong steps: have the student say the count (1 e & a) while pointing at the grid, and compare with the key on page @BEAT. Grid step 5 is the “1” of beat 2 and grid step 13 the “1” of beat 4.",
             "The grid does not have 16 boxes in a bar: count the boxes in one bar before you teach (page @SETUP). If your Drum Machine shows another number, divide it by 4 to get the boxes in a beat and adjust the step numbers on the pages.",
             "The B groove changes too much, or nothing: the rule is exactly one thing, such as one row, one sound or one kick; use the planning grids on page @GROOVE to circle the change.",
             "The export is the wrong length or has silence at the end: BandLab exports the whole project, not a section, so keep everything within bars 1 to 16 and check the section starts on page @FORM."]
VAR_EASY = ("Keep the starter pattern as A, make B by switching off one row, and arrange A A B A (page " + str(pg("form")) + "). "
            "If time is short, use a shorter form, A B in 8 bars, and export that.")
VAR_HARD = ("Add a second Drum Machine track with a different kit, or try the Swing slider (it applies to every pattern in a Drum Machine) and explain how each choice changes the feel; "
            "or add a third pattern C and plan a longer form (page " + str(pg("groove")) + ").")
RESOURCES = [("Kit and listen pages (pages @KIT and @LISTEN)",
              "The parts of a beat, the 16-step grid, counts 1 e & a, three patterns to map by ear, and a starter pattern with its hit count."),
             ("Beat page (page @BEAT)",
              "Seconds per beat, step, bar and 16 bars at four tempos, the formulas, and the key to the three listening patterns."),
             ("Groove page (page @GROOVE)",
              "Blank 16-step grids to plan the A and B grooves, with a box to circle the one change."),
             ("Form page (page @FORM)",
              "The A A B A map with section times in seconds, practice questions, and mix and export checklists."),
             ("BandLab quick reference and worked example (pages @LOGICREF and @EXAMPLE)",
              "Where to find each tool, hedged where versions differ, and an invented plan with the answers to the listening patterns.")]
TN_NOTE = ("A good listening day: play each beat and ask the class two questions. Where is the snare, and what changes in the B section? "
           "If a student is lost, count the bars together on the form map. This resource includes no recordings and reproduces no existing song.")
GRADING = ["The rubric: five categories, each scored 1–5, /25 (page @RUBRIC). Students score themselves first; the final grade is the "
           "average of their score and yours.",
           "A Groove (rubric row 1): open the Drum Machine and compare the lit boxes with the plan on page @GROOVE.",
           "B Groove (rubric row 2): compare the two patterns box by box; exactly one thing should differ (page @GROOVE).",
           "Form & Time (rubric row 3): play the exported file and find A, A, B and A; check 16 bars and about 40 seconds (page @FORM).",
           "Mix & Sound (rubric row 4): listen for a strong kick and snare, a softer hi-hat and no crunch (page @FORM).",
           "Presentation & Reflection (rubric row 5): the talk, the feedback questions and the Reflection page are the evidence (pages @PRESENT and @REFLECT)."]

SONG_NOTE = ("No audio, recordings, lyrics, notation, drum kits, presets or BandLab project files are included, and no existing song is reproduced or named. Students make every sound themselves. "
             "The grids, patterns, form map and the worked example are original to this kit.")
VOICE_NOTE = ("Every pattern in this kit is original and described by its features (where the kick and snare fall). Students use only the sounds and drum kits that BandLab provides, "
              "and they program their own grooves. They do not copy an existing song, and no song is named in this kit.")
CREDITS = ["The grids, patterns, planning pages, form map, checklists and worked example: original work, Hudson Beat. The numbers are computed in code and checked. "
           "No recording, notation of an existing song, drum kit, preset or BandLab project is included.",
           "The cover drawing and the grids are made in code. No audio, video, album art, screenshots, logos, presets or templates from other sources are included. No student work is included."]
LOGIC_INTRO = ("Where to find the tools this project uses in BandLab’s Studio. Demonstrate what your class needs on Classes 1 and 2 and then let students work. "
               "Names come from BandLab’s public help pages; labels move between versions and between the web and the phone app, so check yours.")
LOGIC_REF = [("Open the Studio", "BandLab’s Studio runs in a web browser, so nothing is installed. Students usually sign in to a BandLab account (check what your school allows), then start a new project. "
              "Headphones are best. If your version asks, start from an empty project rather than a template."),
             ("Tempo and metronome", "In the Studio on the web, open the arrow beside the Metronome icon in the transport bar to find the metronome and tempo settings, and enter 96 BPM in the tempo box, if your version has it. "
              "On a phone the same settings are under the Studio’s Settings icon. BandLab may limit the tempo range, so check the range in your version; 96 BPM is well inside any usual range."),
             ("Add a Drum Machine track", "Choose Add Track, then Drum Machine. BandLab offers many drum kits: pick one with a clear kick, a snare and a closed hi-hat, and use the same kit for A and B so the one change is easy to hear. "
              "A kit may come with two ready-made patterns saved as A and B. This unit starts from nothing, so clear every lit box before students draw (if your version lets you), or draw in an empty letter, and do not use the ready-made patterns."),
             ("The pattern grid", "Pick a pattern with the A to H selector, then click empty boxes in the grid to switch hits on. Each row is a drum sound and the columns are steps in time. "
              "Click a lit box again to switch it off, if your version works that way. Before you teach, count the boxes in one bar and write the number on page " + str(pg("setup")) + "."),
             ("Pattern length and swing", "A pattern can be 1, 2 or 4 bars long (the Length setting). This project uses 1-bar patterns. The Swing slider adds groove and applies to every pattern in that Drum Machine, "
              "so leave it at zero while students match the grids, and offer it as an extra afterwards."),
             ("Put the pattern on the track", "Choose Add, or drag the pattern onto the track, to place it. Then make it four bars long by repeating it: copy the region, or stretch it if your version lets you. "
              "Use the ruler to check that A covers bars 1 to 8, B bars 9 to 12 and A bars 13 to 16."),
             ("Volume and pan", "Each track has controls for volume and pan: in the track header or the mixer, depending on your version. Drag volume down before up and keep the kick and snare strong and the hi-hat softer. "
              "Volume and pan changes over time (automation) are optional: the Automation button above the track headers, or the A key, if your version has it."),
             ("Save and export a mixdown", "Check the project has saved to your BandLab account before closing the tab. For an audio file, use the project menu at the top left of the Studio, then Download, then Mixdown As, and pick a format from the list "
              "(the formats vary, so tell students which one to choose). BandLab exports the whole project, not a section, so keep everything within bars 1 to 16."),
             ("Loops and sounds (optional)", "BandLab also has a library of loops and sounds, if your version has it. This project uses no loops, so the beat starts from nothing; "
              "if students ask what a loop is, play one from the library and compare it with a pattern they drew.")]
PRESENT_CHECK = [f"Files named {FILE_NAME}; the exported mixdown handed in",
                 "Reflection page done (page @REFLECT)", "Three questions for classmates written",
                 "Rubric self-score done (page @RUBRIC)"]
VOCAB_PROMPT = "Where it shows up in my beat:"
TN1_EXTRA = (
    '<div class="box acc-b" style="margin-top:4pt"><span class="k">Where this kit helps with each struggle</span><ul style="margin:0">'
    '<li style="font-size:12.4pt;margin-bottom:4pt">Hits on the wrong steps: the kit page (page @KIT) and the key on the beat page (page @BEAT) show every step with its count.</li>'
    '<li style="font-size:12.4pt;margin-bottom:4pt">A grid that is not 16 boxes: the setup page (page @SETUP) has a box to write your own count.</li>'
    '<li style="font-size:12.4pt;margin-bottom:4pt">A B groove that changes too much: the groove page (page @GROOVE) has a circle-the-change box.</li>'
    '<li style="font-size:12.4pt;margin-bottom:0">The wrong length: the form page (page @FORM) gives every section’s start time.</li></ul></div>')
TN1_SIZE = 12.6
PROJ_SIZE = 11.9
VOCAB_GAP = 5
LOGIC_SIZE = 9.6
PROJ1_EXTRA = ""
RUBRIC_EXTRA = ""

# ================================================================ the worked example: an invented plan
EX_WEAK = "I will make a really fast beat with lots of sounds. I will use a beat I know from a video and add a bunch of drums."
EX_STRONG = (f"My beat is at 96 BPM, so a beat is 0.625 seconds, a step is 0.15625 seconds and a bar is 2.5 seconds. "
             f"My A groove starts from the Backbeat: the kick is on steps 1, 9 and 11, the snare on 5 and 13, and the hi-hat on every odd step and on step 16. "
             f"My B groove changes one thing: the hi-hat plays on all 16 steps. The form is A A B A, four bars each, so B starts at 20 seconds and the 16 bars last 40 seconds. "
             f"I will keep the kick and snare louder than the hi-hat and pan the hi-hat a little to the right.")
EX_QUESTIONS = ["Which section did you like best, and why?",
                "Could you hear the one change in the B section?",
                "Did the beat feel finished when A came back?"]
EX_NOTE = ("A keeps the snare steps and most of the starter, so the groove stays familiar, and B changes only the hi-hat, so a listener can hear exactly what is different")


# ================================================================ drawings (all in code; labels logged for the fit check)
HAT_TINT = "#9ED3D8"       # a light tint of the accent for the hi-hat cells
GL = 200                   # width of the row-label column in the grids


def _rows(pat):
    _, k, s, h = pat if len(pat) == 4 else ("", *pat)
    return [("KICK", k, "kick", ACCENT), ("SNARE", s, "snare", "#000"), ("HI-HAT", h, "hat", HAT_TINT)]


def _cells(out, x0, y, cw, rh, rows):
    for r, (ln, steps, cls, fill) in enumerate(rows):
        yy = y + r * rh
        out.append(D.t_(x0 - 16, yy + rh * 0.66, ln, 28, 700, anchor="end"))
        D.lab(name_of.get("n", "grid") + " lanes", "HI-HAT", 28, x0 - 24)
        for t in range(BAR_STEPS):
            x = x0 + t * cw
            out.append(f'<rect x="{x:.1f}" y="{yy}" width="{cw:.1f}" height="{rh}" fill="{"#EDEDED" if (t // 4) % 2 == 0 else "#fff"}" stroke="#000" stroke-width="{3 if t % 4 == 0 else .9}"/>')
            if t + 1 in steps:
                out.append(f'<rect class="{cls}" x="{x + 7:.1f}" y="{yy + 8}" width="{cw - 14:.1f}" height="{rh - 16}" rx="8" fill="{fill}" stroke="#000" stroke-width="3"/>')
    out.append(f'<rect x="{x0}" y="{y}" width="{cw * BAR_STEPS:.1f}" height="{3 * rh}" fill="none" stroke="#000" stroke-width="4"/>')


name_of = {}


def _header(out, name, W, top=0):
    gw = W - GL - 10
    cw = gw / BAR_STEPS
    for beat in range(BEATS_BAR):
        out.append(D.t_(GL + (beat * 4 + 2) * cw, top + 26, f"beat {beat + 1}", 26, 700))
        D.lab(name + " beats", "beat 4", 26, 4 * cw - 20)
    for t in range(BAR_STEPS):
        out.append(D.t_(GL + (t + .5) * cw, top + 58, str(t + 1), 22, 600, fill_="#555"))
    return cw, gw


def _counts(out, cw, y, big=True):
    for t in range(BAR_STEPS):
        out.append(D.t_(GL + (t + .5) * cw, y, COUNTS16[t], 28 if (t % 4 == 0 and big) else 24, 700 if t % 4 == 0 else 500, fill_="#000" if t % 4 == 0 else "#666"))


def beat_body(name="beat", W=1500, pat=None):
    """One bar on 16 steps: three rows (kick, snare, hi-hat), the step numbers above and the count (1 e & a) below."""
    pat = pat or STARTER
    name_of["n"] = name
    out = []
    cw, gw = _header(out, name, W)
    top, rh = 74, 64
    _cells(out, GL, top, cw, rh, _rows(pat))
    yb = top + 3 * rh
    _counts(out, cw, yb + 36)
    cap = f"{pat[0]} · {len(pat[1]) + len(pat[2]) + len(pat[3])} hits in a bar: {len(pat[1])} kick{'s' if len(pat[1]) > 1 else ''}, {len(pat[2])} snare{'s' if len(pat[2]) > 1 else ''} and {len(pat[3])} hi-hats"
    out.append(D.t_(GL + gw / 2, yb + 84, cap, 26, 600, "Source Sans 3"))
    D.lab(name + " cap", cap, 26, gw)
    return padded("".join(out), W, yb + 98, 16)


def grids_body(name, items, W=1500, counts=True):
    """Several one-bar grids stacked under one header: items is a list of (title, (kick, snare, hat))."""
    name_of["n"] = name
    out = []
    cw, gw = _header(out, name, W)
    rh = 42
    y = 76
    for title, pat in items:
        out.append(D.t_(GL, y + 22, title, 28, 700, anchor="start"))
        D.lab(name + " title", title, 28, gw)
        _cells(out, GL, y + 34, cw, rh, _rows(pat))
        y += 34 + 3 * rh
        if counts:
            _counts(out, cw, y + 28, big=False)
            y += 44
        y += 22
    return padded("".join(out), W, y - 10, 16)


def patterns_body(name="patterns", W=1500):
    return grids_body(name, [(f"{n}  ·  {len(k) + len(s) + len(h)} hits", (k, s, h)) for n, k, s, h in LISTENING], W)


def example_body(name="example", W=1500):
    ha, hb = sum(len(x) for x in EX_A), sum(len(x) for x in EX_B)
    return grids_body(name, [(f"My A groove  ·  {ha} hits", EX_A), (f"My B groove (the hi-hat plays every step)  ·  {hb} hits", EX_B)], W)


def form_body(W=1600, name="form"):
    """The form map: four 4-bar sections A A B A, the 16 bars numbered, and the start time of each section in seconds."""
    out = []
    gl = 170
    gw = W - gl - 12
    bw = gw / TOTAL_BARS
    y1, y2, y3 = 10, 108, 168
    for nm, a, z, job in SECTIONS:
        x = gl + (a - 1) * bw
        w = (z - a + 1) * bw
        fill = ACCENT if nm == "A" else "#000"
        out.append(f'<rect class="sec" x="{x + 2:.1f}" y="{y1}" width="{w - 4:.1f}" height="84" rx="10" fill="{fill}" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(x + w / 2, y1 + 40, nm, 44, 700, fill_="#fff"))
        out.append(D.t_(x + w / 2, y1 + 70, job, 24, 500, "Source Sans 3", fill_="#fff"))
        D.lab(name + " jobs", job, 24, w - 24)
    for b in range(1, TOTAL_BARS + 1):
        x = gl + (b - 1) * bw
        out.append(f'<rect class="bar" x="{x:.1f}" y="{y2}" width="{bw:.1f}" height="44" fill="{"#EDEDED" if ((b - 1) // 4) % 2 == 0 else "#fff"}" stroke="#000" stroke-width="{3 if (b - 1) % 4 == 0 else .9}"/>')
        out.append(D.t_(x + bw / 2, y2 + 31, str(b), 26, 700))
    out.append(f'<rect x="{gl}" y="{y2}" width="{gw:.1f}" height="44" fill="none" stroke="#000" stroke-width="4"/>')
    for i, (lbl, yy) in enumerate((("FORM", y1 + 52), ("BAR", y2 + 31), ("TIME", y3 + 20))):
        out.append(D.t_(gl - 16, yy, lbl, 28, 700, anchor="end"))
        D.lab(name + " lanes", "FORM", 28, gl - 24)
    for k in range(5):
        x = gl + k * 4 * bw
        anchor = "start" if k == 0 else ("end" if k == 4 else "middle")
        s = f"{fmt(bar_start(4 * k + 1))} s"
        out.append(f'<line x1="{x:.1f}" y1="{y2 + 44}" x2="{x:.1f}" y2="{y3 - 6}" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(x, y3 + 22, s, 28, 700, anchor=anchor))
        D.lab(name + " times", s, 28, 4 * bw - 20)
    cap = f"16 bars = 64 beats = 16 × 2.5 s = 40 s at 96 BPM"
    out.append(D.t_(gl + gw / 2, y3 + 78, cap, 26, 600, "Source Sans 3"))
    D.lab(name + " cap", cap, 26, gw)
    return padded("".join(out), W, y3 + 92, 14)


def hero_body():
    """The hero: a drum-pad panel drawn in code, four rows of eight pads with beat dots above (no text, no instruments)."""
    W, H = 760, 520
    out = [f'<rect x="3" y="3" width="{W - 6}" height="{H - 6}" rx="40" fill="#fff" stroke="#000" stroke-width="8"/>']
    for i in range(4):
        out.append(f'<circle cx="{150 + i * 153.3:.1f}" cy="62" r="17" fill="{ACCENT if i == 0 else "#fff"}" stroke="#000" stroke-width="5"/>')
    pad, gap = 70, 16
    x0, y0 = (W - (8 * pad + 7 * gap)) / 2, 118
    rows = [([0, 4], ACCENT), ([2, 6], "#000"), ([0, 2, 4, 6], HAT_TINT), ([3, 7], "#fff")]
    for r, (on, fill) in enumerate(rows):
        for c in range(8):
            x, y = x0 + c * (pad + gap), y0 + r * (pad + gap)
            if c in on:
                out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{pad}" height="{pad}" rx="14" fill="{fill}" stroke="#000" stroke-width="5"/>')
            else:
                out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{pad}" height="{pad}" rx="14" fill="#F1F1F1" stroke="#000" stroke-width="2.5"/>')
    return padded("".join(out), W, H, 12)


DRAWINGS = {"hero": hero_body, "beat": lambda: beat_body("beat deck", 1500), "patterns": lambda: patterns_body("patterns deck", 1500), "form": lambda: form_body(1600, "form deck")}
DRAWING_PX = {"hero": 1300, "beat": 2000, "patterns": 2000, "form": 2000}
SIDE = {"beat": ["Backbeat: 12 hits in a bar", "Kick on 1 and 9, snare on 5 and 13"],
        "form": ["16 bars at 96 BPM last 40 seconds", "Sections start at 0, 10, 20 and 30 seconds"]}
# extra drawings used on pages only, rendered alone on a transparent ground by --check as well
PAGE_DRAWINGS = {"kit-page": lambda: beat_body("kit page", 1500), "beat-page": lambda: patterns_body("beat page", 1500),
                 "form-page": lambda: form_body(1600, "form page"), "ex-page": lambda: example_body("ex page", 1500)}


def label_extras():
    for k, fn in PAGE_DRAWINGS.items():
        fn()


def fig(drawing, pct=100, mb=3):
    """A drawing at pct percent of the page width, centred."""
    return f'<div style="width:{pct}%;margin:0 auto {mb}pt">{D.body_svg(drawing)}</div>'


# ================================================================ intro deck: (class, kind, title, body, speaker notes)
SLIDES = [
    (1, "title", "Beat From Nothing", "Drum programming in BandLab",
     "Class 1, the first minute. No audio is included in this deck. Open with the idea: you will build a beat from nothing in BandLab, a music program that runs in a web browser, with no loops and no ready-made grooves. "
     "By the end you will have a 16-bar beat in the form A A B A, and you will have mixed it and played it for the class. Nobody needs to read music. "
     "BandLab is named only to describe the program this project needs; check each step in your own Studio before class."),
    (1, "listen", "Count the beat", "Think, then share|Teacher: play your prepared pattern A twice, or clap it. No recording is played.|"
     "How many beats are in one bar?|Where do you hear the snare?|What one thing would you change?",
     "Before class, build the Backbeat in pattern A of a Drum Machine track (the steps are on the kit page and the starter pattern is on slide 6) and play it at 96 BPM. Ask the three questions. "
     "Students will say four beats, that the snare is on 2 and 4, and suggest adding or removing something; write their words on the board. "
     "By the end of Class 1 they will say the same things with the count, 1 e & a, and with step numbers on a grid."),
    (1, "bullets", "What is Beat From Nothing?", "Program a beat on a 16-step grid in BandLab|Make an A groove and a B groove with one change|Arrange A A B A: 16 bars, 40 seconds|Mix, export, present and reflect",
     "The project in four lines. Every student programs a one-bar beat in BandLab's Drum Machine, makes it their own as an A groove, makes a B groove by changing exactly one thing, arranges A A B A over 16 bars at 96 BPM, which lasts 40 seconds, "
     "balances the sounds with volume and pan, and exports a mixdown. Then they play it for the class and reflect. No audio ships with this resource: students make every sound, and no loops or ready-made grooves are used."),
    (1, "days", "Four classes", "",
     "The shape of the unit. Class 1: learn the kit and the grid, hear three patterns and build the starter pattern. Class 2: practice patterns, then plan and build your A groove. "
     "Class 3: make the B groove, arrange A A B A, mix and export. Class 4: present, give feedback and reflect. The badge on this slide reads Classes 1 to 4 because it covers all four. "
     "With three periods, present in the last 15 minutes of Class 3; with two, see the pacing page. Hand out the kit and listen pages now."),
    (1, "bullets", "The parts of a beat", "Kick: low and deep, it keeps the pulse|Snare: sharp, often on beats 2 and 4|Hi-hat: short and ticking, it fills the small steps|Together they make a groove",
     f"Class 1. Name the three sounds and say what each does. The kick is the low, deep drum that keeps the pulse, the snare is the sharp, cracking drum that often marks beats 2 and 4, and the hi-hat is the short, ticking sound that fills in the small steps. "
     f"Play each alone from your Drum Machine track if you can, then together. Ask where in a bar each one tends to fall. The kit page is page {pg('kit')}."),
    (1, "pic", "A bar on sixteen steps", "beat",
     f"Class 1. A bar of 4/4 has 16 steps, four to a beat, counted 1 e & a, 2 e & a, 3 e & a, 4 e & a. In the Backbeat the kick is on steps 1 and 9, which are beats 1 and 3, and the snare is on steps 5 and 13, which are beats 2 and 4. "
     f"The hi-hat is on every odd step, the eighth notes: eight hits. That is 2 + 2 + 8 = 12 hits in the bar. Each box is one sixteenth note. Count the boxes in your own Drum Machine first, because the pages assume 16 in a bar. The kit page is page {pg('kit')}."),
    (1, "bullets", "Bars, beats and seconds", "At 96 BPM a beat lasts 0.625 seconds|A bar of 4 beats lasts 2.5 seconds|A step lasts 0.15625 seconds, about 156 milliseconds|16 bars last 40 seconds",
     f"Class 1. Beats per minute, BPM, says how many beats fit in 60 seconds, so one beat lasts 60 divided by the BPM: 0.625 seconds at 96 BPM. A bar of four beats lasts 240 divided by the BPM, 2.5 seconds. "
     f"A step is a quarter of a beat, 0.15625 seconds or 156.25 milliseconds. Sixteen bars last 16 times 2.5, 40 seconds, and each four-bar section lasts 10 seconds. "
     f"Ask what 16 bars would last at 120 BPM: 32 seconds. The table is on page {pg('beat')}."),
    (1, "steps", "Build the Backbeat in BandLab", "Open the Studio, start a new project, set the tempo to 96 BPM|Choose Add Track, then Drum Machine; pick a kit and clear any ready-made hits|In pattern A click the kick on steps 1 and 9, the snare on 5 and 13|Click the hi-hat on every odd step: 1, 3, 5 up to 15|Add the pattern to the track, press play and count along",
     f"Class 1. Demonstrate on the projector, using the names on BandLab's own help pages: in the Studio, Add Track, then Drum Machine. A kit may come with two ready-made patterns saved as A and B; clear them, because this unit starts from nothing. Pick a pattern with the A to H selector and click empty boxes in the grid to draw it; "
     f"use Add or drag the pattern onto the track. The tempo and metronome settings are behind the arrow beside the Metronome icon on the web. Where your version differs, say what it does instead. "
     f"Remind students to count the boxes first and to leave the Swing slider at zero. The quick reference is page {pg('logicref')}."),
    (2, "pic", "Three patterns to know", "patterns",
     f"Class 2. The key to the three listening patterns from Class 1. Four on the floor puts the kick on every beat, steps 1, 5, 9 and 13, with the snare on 5 and 13 and the hi-hat on the off-beats, steps 3, 7, 11 and 15: 10 hits. "
     f"Syncopated kick has the kick on steps 1, 3 and 11, so one lands on the 'and' of beat 1 and one on the 'and' of beat 3, with the snare on 5 and 13 and the hi-hat on every odd step: 13 hits. "
     f"Half-time moves the snare to step 9, beat 3, with the kick on step 1 and the hi-hat on every odd step: 10 hits. Students build them in their own Drum Machine tracks. The beat page is page {pg('beat')}."),
    (2, "bullets", "Make it yours", "Start from the Backbeat and change at least two steps|Keep a kick, a snare and a hi-hat|Plan it on the groove page before you click|A loop is a short pattern that repeats",
     f"Class 2. The A groove is the student's own: they change at least two steps of the Backbeat and keep all three drums. Planning on paper first stops random clicking. "
     f"A loop is a short pattern that repeats again and again; in this project students make their own, and no loops from a library are used. Walk the room with one question: which step did you change, and what did it do to the feel? The groove page is page {pg('groove')}."),
    (2, "steps", "Build your A groove", "Plan your A groove on the grid on the groove page|Click it into pattern A of your Drum Machine track|Listen to it with the metronome and fix any step that sounds wrong|Copy A into pattern B, or draw it again there|Check that your project has saved",
     f"Class 2. Students work from the plan they wrote on page {pg('groove')}. They draw the A groove in pattern A, listen on a loop, and correct any step that sounds wrong by checking its count. "
     f"Copying the finished A groove into pattern B (draw the same boxes again if your version has no copy) gives them a starting point for Class 3. Remind everyone to check that the project has saved to their account before they close the tab. "
     f"The quick reference is page {pg('logicref')}."),
    (3, "pic", "A A B A: 16 bars", "form",
     f"Class 3. The form map. The A groove plays in bars 1 to 4 and again in bars 5 to 8, the B groove plays in bars 9 to 12, and A returns in bars 13 to 16. Every bar lasts 2.5 seconds, so the sections start at 0, 10, 20 and 30 seconds and the piece ends at 40 seconds. "
     f"16 bars is 64 beats. Page {pg('form')} has the map, the times and practice questions."),
    (3, "steps", "Make B and arrange", "In pattern B change exactly one thing about your A groove|Put pattern A on the track for bars 1 to 8, B for 9 to 12, A for 13 to 16|Check the ruler: bar 9 should start at 20 seconds|Listen to all 16 bars and fix any join between sections|Keep everything inside bars 1 to 16",
     f"Class 3. Demonstrate the arrangement. The change in B must be exactly one thing: a row switched off, a different sound, one kick moved, or the hi-hat on every step. Placing patterns uses Add or a drag onto the track, then repeating the region until it fills the bars; "
     f"use the ruler to check the starts. BandLab exports the whole project, not a section, so nothing should sit after bar 16. If your version shows time as well as bars, check that bar 9 starts at 20 seconds. The form page is page {pg('form')}."),
    (3, "bullets", "Mix: volume and pan", "Turn things down before you turn anything up|Keep the kick and snare strong and the hi-hat softer|Pan the hi-hat a little to one side|Export a mixdown of bars 1 to 16",
     f"Class 3. A first mixing lesson with two controls. Volume sets how loud each sound is: turn the loud one down before turning the quiet one up, so there is room left. Pan moves a sound left or right. "
     f"Listen on headphones and on speakers if you can. The export is from the project menu at the top left of the Studio: Download, then Mixdown As, then a format from the list your version offers; use the one you asked for. "
     f"A crunchy or crackly sound means something is too loud: turn it down and export again. The mix checks are on page {pg('form')}."),
    (3, "check", "What you turn in", "Exported mixdown, 16 bars, about 40 seconds|Your BandLab project saved in your account|Named: Your Name – Beat From Nothing|A and B grooves planned on the groove page|Rubric self-score|Reflection page",
     "Class 3. The submission checklist, shortened to fit the slide. Show where students hand in the exported file. The file name is Your Name, then Beat From Nothing. Check the length before students export: "
     "the mixdown should run all 16 bars, which is 40 seconds at 96 BPM, and nothing should sit after bar 16."),
    (3, "rubric", "How it’s scored", "",
     "The rubric: five categories, each scored 1 to 5, for a total out of 25. Students score themselves first; the final grade is the average of their score and yours. "
     "The slide reads the 5 column of each category aloud. Hand out the rubric page so students can self-score before they present."),
    (4, "bullets", "Presentation day", "Play your beat from the top|Point out the A and B sections|Say what changed in B|Answer at least 2 of each classmate’s questions",
     "Class 4, presentations. Each student plays the beat and points out the four sections, says the one change they made in B and why, and answers questions. Students write three "
     "questions they want classmates to answer, and answer at least two of each classmate's. Keep each share to two or three minutes; with a large class, share in groups and then pick a few for the whole room."),
    (4, "closer", "One last thing…", "Start from nothing.|Change one thing.|Bring it back.|Say why you chose it.",
     "Close with a listening round: play one beat and ask the class where the B section began and what changed. Then return to the opening: the beat started from nothing and now it has a form. "
     "Ask a few students what they would try next. No audio is included in this resource; the music is the students' own."),
]
SL = {}
for _i, _s in enumerate(SLIDES, start=1):
    SL.setdefault(_s[0], [_i, _i])[1] = _i


def sl(c):
    return SL[c][0], SL[c][1]


PACING = [
    {"n": 1, "owner": "Hear the idea, learn the kit and the grid, build the starter pattern and work out the seconds.",
     "do": f"Slides {sl(1)[0]}–{sl(1)[1]}: think-and-share, the project, the parts of a beat, the grid, seconds and the Backbeat in BandLab. Play your three prepared patterns for the listening page.",
     "slides": sl(1), "pages": ["kit", "listen", "beat", "proj1", "proj2", "proj3", "vocab"],
     "deck": "The kit · the grid · seconds"},
    {"n": 2, "owner": "Practice patterns, then plan and build the A groove.",
     "do": f"Slides {sl(2)[0]}–{sl(2)[1]}: the key, making it yours, building A. Check the listening page, then students build a pattern or two and plan A.",
     "slides": sl(2), "pages": ["beat", "groove", "proj2"], "deck": "Patterns · your A groove"},
    {"n": 3, "owner": "Make the B groove, arrange A A B A, mix and export.",
     "do": f"Slides {sl(3)[0]}–{sl(3)[1]}: the form map, making B, mixing, what to turn in, the rubric. Students make B, arrange, mix and export.",
     "slides": sl(3), "pages": ["groove", "form", "present", "rubric"], "deck": "B groove · form · mix and export"},
    {"n": 4, "owner": "Present, give feedback and reflect.",
     "do": f"Slides {sl(4)[0]}–{sl(4)[1]}: presentation day and the wrap-up. Students play their beats and answer questions.",
     "slides": sl(4), "pages": ["present", "rubric"], "deck": "Presentations · reflection"},
]
PACING_EXTRA = (
    '<div class="cols" style="margin-top:4pt;gap:14pt"><div class="box acc-b"><span class="k">The one thing to do on Class 1</span>'
    '<p style="margin:0;font-size:11.4pt">Make sure every student leaves with the Backbeat looping at 96 BPM and has counted the boxes in one bar of the grid, so that Class 2 '
    'is all about their own groove. Play the beat through and ask which step the snare is on.</p></div>'
    '<div class="box"><span class="k">With two, three or five periods</span><p style="margin:0;font-size:11.4pt"><b>Three:</b> do Classes 1 and 2 as written, make B, arrange and export in Class 3, and share in two-minute turns in the last 15 minutes. '
    '<b>Two:</b> Class 1 is the kit, the grid and the A groove; Class 2 is B, the arrangement, the export and short shares. <b>Five:</b> add a period for a second kit or the Swing slider as an extension.</p></div></div>')
PACING_SIZE = 11.8
TN2_SIZE = 9.6

SHOTS1 = [("pacing", "Pacing guide", "4 class periods, slide by slide"), ("kit", "The kit page", "parts of a beat, 16 steps"), ("beat", "Seconds", "beat, step, bar and 16 bars"),
          ("form", "Form map", "A A B A, 16 bars, 40 seconds"), ("groove", "Plan your grooves", "A and B on the grid"), ("listen", "Hear it, map it", "three patterns by ear")]     # 120 dpi page shots: the cover mockup and thumbnails 2 and 3
SHOTS2 = [1, 6, 9, 12, 13, 16]
SHOTS3 = [("tn1", "Teacher notes"), ("example", "Worked example"), ("rubric", "Rubric"), ("groove", "Plan your grooves"), ("form", "Form map"), ("listen", "Hear it, map it")]     # 80 dpi page shots for thumbnail 4
PREVIEW_PICKS = ["pacing", "kit", "beat", "form"]

COVER_A = "A BandLab beat-making unit"
COVER_C = "BandLab · drum machine · AABA form"
PDF_COVER = dict(a=24, b=56, c=17, art=6.0)
SQ_COVER = dict(a=32, b=136, c=24, art=500, gap=18)
SQ_B_LINES = ["Beat From", "Nothing"]
SQ_SUB = "4 class periods · 16 steps · AABA form"
SQ_HEADS = {1: ("Ready to teach Monday", 76, "Pacing, kit, beat and form pages and the /25 rubric in one PDF", 28),
            2: ("How it works", 80, "Three steps from nothing to a finished beat", 28),
            3: ("Everything inside", 72, f"Teacher notes, rubric, worked example and a {len(SLIDES)}-slide deck", 28)}
SQ_BANDS = {1: "96 BPM <em>·</em> 16 bars <em>·</em> 40 seconds",
            2: "Grid <em>·</em> groove <em>·</em> form",
            3: f"{len(PLAN)} pages <em>·</em> US Letter PDF <em>·</em> no audio included"}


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
    parts = [("Teacher pages", "howto", "example", "How to use, overview, setup, pacing, teacher notes, BandLab quick reference, worked example"),
             ("Student pages", "kit", "reflect", "Kit, listen, beat, groove and form pages, project sheet (3 pages), rubric, vocabulary, feedback planner, reflection page"),
             ("Intro deck (separate file)", None, None, f"{len(SLIDES)} slides, .pptx + PDF, speaker notes on every slide")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{('pages ' + str(D.IX(f)) + '–' + str(D.IX(l))) if f else 'deck'}</td>"
                  f"<td>{u}</td></tr>" for a, f, l, u in parts)
    inner = (f'<div class="cols"><div>'
             f'{D.H2("What this is", True)}'
             f'<p style="font-size:11.4pt;line-height:1.42">A {CLASSES}-class-period unit on drum programming for middle and high school music technology, written for BandLab’s Studio, which runs in a web browser. Every '
             f'student builds a beat from nothing: they learn the kick, snare and hi-hat, program a one-bar beat on a 16-step grid in the Drum Machine at 96 BPM, '
             f'make an A groove and a B groove that changes one thing, and arrange them A A B A over 16 bars, 40 seconds. A first mix with volume and pan, an exported mixdown, a short talk and a reflection finish the unit. '
             f'It is an original Hudson Beat unit.</p>'
             f'{D.H2("Quick start")}<ol>'
             f'<li style="margin-bottom:3pt">Read the pacing guide (page {D.IX("pacing")}) and the teacher notes (pages {D.IX("tn1")}–{D.IX("tn2")}).</li>'
             f'<li style="margin-bottom:3pt">Read the setup page (page {D.IX("setup")}), try the steps on the BandLab quick reference (page {D.IX("logicref")}) in your own Studio, and look at the worked example (page {D.IX("example")}).</li>'
             f'<li style="margin-bottom:3pt">Look at the kit, listen, beat, groove and form pages (pages {D.IX("kit")}–{D.IX("form")}).</li>'
             f'<li style="margin-bottom:3pt">Print the student pages (pages {D.IX("kit")}–{D.IX("reflect")}), one set per student.</li>'
             f'<li>Open the intro deck and read the speaker notes for Class 1.</li></ol>'
             f'{D.H2("The intro deck")}'
             f'<p>Every slide has a class: {D.deck_class_line()}. The slide about the four classes carries the badge for all four. Every slide has speaker notes.</p>'
             f'<p class="small">Fonts: the deck uses Oswald and Source Sans 3 (free on Google Fonts, built into Google Slides). If PowerPoint or '
             f'Keynote shows a different font, install the two fonts or present the PDF copy, which shows the intended look.</p>'
             f'</div><div>'
             f'{D.H2("What’s inside", True)}<table class="t"><tr><th>Part</th><th>Pages</th><th>Use</th></tr>{trs}</table>'
             f'<div class="box acc-b" style="margin-top:6pt"><span class="k">No audio included</span><p style="margin:0">{D.fill(SONG_NOTE)}</p></div>'
             f'{D.H2("Make it fit your class")}<ul>'
             f'<li><b>Easier or harder:</b> see the variations on page {D.IX("tn1")}.</li>'
             f'<li><b>Pace:</b> Class 1 the kit and the starter pattern; Class 2 the A groove; Class 3 the B groove, the form and the mix; Class 4 presentations (page {D.IX("pacing")}, which also shows two, three and five periods).</li>'
             f'<li><b>Software:</b> BandLab’s Studio, on a computer with a web browser and headphones. Check the account and sharing rules at your school before Class 1.</li>'
             f'<li><b>Grading:</b> the rubric, /{RUBRIC_TOTAL}, the average of the student’s and your score (page {D.IX("rubric")}).</li></ul>'
             f'<div class="box" style="margin-top:6pt"><span class="k">In one sentence</span><p style="margin:0;font-size:12pt">Students learn that '
             f'a tempo is a number of seconds in disguise, that a whole beat is a handful of boxes on a grid, and that changing exactly one thing is how a second section is born.</p></div>'
             f'</div></div>')
    return D.page("How to use this resource", "START HERE", "Teacher", inner, n, key="howto")


def overview_page(n, wm=False):
    inner = (f'<div class="cols"><div>'
             f'<div class="box inv" style="margin-bottom:6pt"><span class="k">The unit in one line</span><p style="margin:0;font-size:12pt">'
             f'<b>{TITLE}</b> · a drum programming unit in BandLab<br>A 16-step beat at 96 BPM, an A and a B groove, 16 bars in the form A A B A.</p></div>'
             f'{D.H2("What students make")}'
             f'<p style="font-size:12.4pt;line-height:1.46">A 40-second beat. A kick, a snare and a hi-hat play a one-bar groove on 16 steps; the groove is the student’s own, changed from a starter pattern in at least two steps. '
             f'A second pattern, the B groove, changes exactly one thing. The form is four 4-bar sections: A, A, B and A. '
             f'Students hand in an exported mixdown and the reflection, then play the beat and take questions.</p>'
             f'{D.H2("What this unit reinforces")}<p style="font-size:12.4pt;line-height:1.46">{TN_REINFORCES}</p>'
             f'{D.H2("Standards")}<p style="font-size:12.4pt">Supports the National Core Arts Standards for Music (Music Technology): generating '
             f'and developing ideas (MU:Cr2.1), refining work (MU:Cr3.1), presenting work (MU:Pr6.1) and analyzing what is heard (MU:Re7.2).</p>'
             f'</div><div>'
             f'{D.H2("Goals", True)}<ul>' + "".join(f"<li style='font-size:12.4pt;line-height:1.44'>{g}</li>" for g in GOALS) + '</ul>'
             f'{D.H2("About the software")}<div class="box acc-b" style="padding:5pt 9pt"><p style="margin:0;font-size:11.2pt;line-height:1.4">BandLab’s Studio is a music program that runs in a web browser. This unit uses its Drum Machine (a grid of boxes in which each row is a drum sound), '
             f'the tempo and metronome settings, the track volume and pan controls, and the mixdown download. It does not use loops, recording or any paid feature that this resource knows of; '
             f'check what your students’ accounts can use before Class 1.</p></div>'
             f'<div class="box" style="margin-top:6pt;padding:5pt 9pt"><span class="k">At a glance</span><p style="margin:0;font-size:11.4pt;line-height:1.42"><b>Grades</b> {GRADES_TEXT}, music technology, general music or music production · '
             f'<b>Length</b> {CLASSES} class periods (two, three and five also shown) · <b>Software</b> BandLab Studio · <b>You supply</b> computers with a web browser and headphones; no recording or keyboard needed · '
             f'<b>Assessment</b> rubric, 5 categories scored 1–5, /{RUBRIC_TOTAL} (page {D.IX("rubric")})</p></div>'
             f'</div></div>')
    return D.page("Unit overview", "OVERVIEW", "Beat From Nothing unit", inner, n, key="overview")


def setup_page(n, wm=False):
    inner = (f'<style>.sb p, .sb li {{ font-size: 11.6pt; line-height: 1.4; margin-bottom: 5pt; }}</style><div class="cols"><div class="big sb">'
             f'{D.H2("You need", True)}<ul>'
             f'<li><b>A computer with a web browser</b> for each student, a BandLab account for each student (check what your school allows) and <b>headphones</b> for everyone. No keyboard or microphone is needed: every sound is drawn on the grid.</li>'
             f'<li><b>BandLab’s own sounds:</b> a Drum Machine track with a kit that has a clear kick, a snare and a closed hi-hat. Nobody needs to read notation.</li>'
             f'<li><b>No loops, no ready-made patterns and no recording.</b> This unit uses only the Drum Machine with empty patterns, so the beat starts from nothing.</li>'
             f'<li><b>A place to hand in</b> the exported mixdown (the file and the reflection).</li>'
             f'<li><b>Printed student pages</b>, one set each (pages {D.IX("kit")}–{D.IX("reflect")}).</li></ul>'
             f'{D.H2("Before Class 1")}'
             + "".join(D.chk(c, 13, "font-size:11.6pt;margin-bottom:6pt") for c in [
                 f"Open the Studio and try each step on the BandLab quick reference (page {D.IX('logicref')}) in your own version.",
                 "Count the boxes across one bar of the Drum Machine grid. The pages assume 16 (see the box below).",
                 f"Build the three listening patterns in patterns A, B and C of one Drum Machine track, from the key on page {D.IX('beat')}, so you can play them for page {D.IX('listen')}.",
                 "Check the account, privacy and sharing rules with your school, and how students will hand in the exported file."]) +
             f'<div class="box acc-b" style="margin-top:6pt"><span class="k">My grid</span>'
             + blank_fl([("b", "Boxes in one bar of my grid:"), ("s", "0.7in"), ("b", "(16 expected)")]) +
             f'<p style="margin:0;font-size:10.4pt;line-height:1.36">If it is not 16, divide your number by 4 to get the boxes in a beat and change the step numbers on the pages to match.</p></div>'
             f'</div><div class="big sb">'
             f'{D.H2("What to watch", True)}'
             f'<p style="font-size:11.4pt">Watch for hits on the wrong steps, a B groove that changes more than one thing, a project that runs past bar 16, a hi-hat louder than the kick and snare, and a crunchy sound from turning everything up. {TN_NOTE}</p>'
             f'{D.H2("Original music only")}'
             f'<div class="box"><p style="margin:0;font-size:11.2pt;line-height:1.4">{VOICE_NOTE}</p></div>'
             f'<div class="box acc-b" style="margin-top:6pt"><span class="k">The software can change</span><p style="margin:0;font-size:11.2pt;line-height:1.4">The steps in this resource come from BandLab’s public help pages. '
             f'BandLab updates its Studio, and the web and phone versions differ, so every step is written with the name BandLab uses and, where a control may be somewhere else, with “if your version has it”. '
             f'Try the unit once yourself before you teach it.</p></div>'
             f'<div class="box" style="margin-top:6pt"><span class="k">Sharing and privacy</span><p style="margin:0;font-size:11.2pt;line-height:1.4">Students only need to hand you a file. '
             f'Check the account and sharing settings and your school’s rules before anyone posts anything online. Keep headphone volume at a comfortable level.</p></div>'
             f'</div></div>')
    return D.page("Setup and what to watch", "SETUP", "Teacher", inner, n, key="setup")


# ================================================================ the student pages
def beat_rows():
    rows = []
    for bpm in TEMPOS:
        cls = ' class="hi"' if bpm == BPM else ""
        rows.append(f"<tr{cls}><td><b>{bpm}</b></td><td>{dec(spb_at(bpm), 3)}</td><td>{fmt(float(step_s(bpm)) * 1000)}</td><td>{dec(bar_len(bpm), 3)}</td><td>{fmt(TOTAL_BARS * bar_len(bpm))}</td></tr>")
    return "".join(rows)


def kit_page(n, wm=False):
    parts = [("Kick", "low and deep, a “boom”", "keeps the pulse", "steps 1 and 9 (beats 1 and 3)"),
             ("Snare", "sharp, a “crack”", "marks the backbeat", "steps 5 and 13 (beats 2 and 4)"),
             ("Hi-hat", "short, a “tss”", "ticks the small steps", "every odd step, or every step")]
    prow = "".join(f"<tr><td class='l'><b>{a}</b></td><td class='l'>{b}</td><td class='l'>{c}</td><td class='l'>{d}</td></tr>" for a, b, c, d in parts)
    inner = (CSS_CC +
             P_('Step 1: learn the kit and the grid. A drum beat is built from a few sounds. Each sound gets a row on the grid, and a bar of 4/4 is 16 steps, four to a beat, counted 1 e &amp; a, 2 e &amp; a, 3 e &amp; a, 4 e &amp; a. '
                'Then Step 2: build the starter pattern, the Backbeat, in BandLab’s Drum Machine at 96 BPM.', 10.2, 3) +
             f'<span class="k">The three sounds</span><table class="t cc" style="margin-top:1pt"><tr><th>Drum</th><th>Sound</th><th>Job</th><th>A place to start</th></tr>{prow}</table>'
             f'<div style="height:5pt"></div>' +
             fig(beat_body("kit page", 1500), 100, 4) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box" style="padding:5pt 9pt;flex:1"><span class="k">How to count</span>'
             f'<p style="margin:0;font-size:9.6pt;line-height:1.34">Each beat is four steps: <b>1 e &amp; a</b>. The number is the beat, the &amp; is the middle of the beat and the e and a are in between. '
             f'The kick on step 9 is on count 3; the snare on step 5 is on count 2.</p></div>'
             f'<div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">Try it (answers below)</span><p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32">'
             f'1. How many steps are in one beat? 2. Which count is the snare on at step 13? 3. How many hi-hat hits are in the Backbeat?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 4 steps. 2. The count 4 (step 13 is the “1” of beat 4). 3. 8 hits (every odd step).</p></div></div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Count it (answers below)</span>'
             + blank_fl([("b", "Grid step 3 is the count"), ("s", "0.5in"), ("b", "step 7:"), ("s", "0.5in"), ("b", "step 10:"), ("s", "0.5in"), ("b", "step 16:"), ("s", None)]) +
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: step 3 is the &amp;, step 7 is the &amp;, step 10 is the e and step 16 is the a.</p></div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:4pt 9pt"><span class="k">My starter pattern</span>'
             + blank_fl([("b", "Drum kit I chose:"), ("s", "2.6in"), ("b", "Tempo:"), ("s", "0.8in"), ("b", "BPM")])
             + blank_fl([("b", "Boxes I counted in one bar:"), ("s", "0.8in"), ("b", "Hits in my Backbeat:"), ("s", None)]) + '</div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Check my Backbeat</span>'
             + checks(["The kick is on steps 1 and 9, the snare on 5 and 13, and the hi-hat on every odd step.", "I cleared any ready-made hits first, so every hit is mine.", "The tempo is 96 BPM and the pattern loops without a gap.",
                       "I can say the count for every kick and snare hit."], 9.4, 1) + '</div>')
    return D.page("Kit page · the parts of a beat and the 16-step grid", "STUDENT", "Class 1", inner, n, wm, name=True, key="kit")


def blank_grid(rows=("KICK", "SNARE", "HI-HAT"), h=25):
    head = ("<tr><th style='width:0.62in'></th>" + "".join(f"<th style='padding:1pt 0;font-size:7.6pt;border-left:{'1.8pt solid #000' if i % 4 == 0 else '0.5pt solid #999'}'>{i + 1}</th>" for i in range(BAR_STEPS)) + "</tr>")
    body = ""
    for nm in rows:
        cells = "".join(f"<td style='height:{h}pt;padding:0;border-left:{'1.8pt solid #000' if i % 4 == 0 else '0.5pt solid #999'}'></td>" for i in range(BAR_STEPS))
        body += f"<tr><td style='font-family:Oswald;font-weight:700;font-size:8.6pt;padding:0 2pt'>{nm}</td>{cells}</tr>"
    cnt = ("<tr><td></td>" + "".join(f"<td style='padding:0;text-align:center;font-size:7.4pt;color:#444;border-left:{'1.8pt solid #000' if i % 4 == 0 else '0.5pt solid #999'}'>{COUNTS16[i]}</td>" for i in range(BAR_STEPS)) + "</tr>")
    return f'<table class="t" style="margin-top:1pt;table-layout:fixed;width:100%">{head}{body}{cnt}</table>'


def listen_page(n, wm=False):
    blocks = ""
    for i in range(3):
        blocks += (f'<div style="margin-bottom:5pt"><div class="fl" style="margin:2pt 0 1pt;font-size:10.4pt"><b style="font-family:Oswald;font-size:12pt">PATTERN {i + 1}</b>'
                   f'<b>&nbsp; Hits I counted:</b><span style="flex:0 0 0.7in"></span><b>The snare is on counts:</b><span></span></div>{blank_grid()}</div>')
    inner = (CSS_CC +
             P_('Step 1, part 2: hear it and map it. Your teacher plays three patterns, each for one bar of 16 steps, over and over. For each one, listen for the kick, the snare and the hi-hat and mark an X in the box for every hit you hear. '
                'Say the count under your breath: 1 e &amp; a, 2 e &amp; a. Replay as many times as you need, then compare with a partner.', 10.2, 4) +
             blocks +
             f'<div class="box acc-b" style="margin-top:4pt;padding:4pt 9pt"><span class="k">What I noticed</span>'
             + blank_fl([("b", "The pattern with the most hits was:"), ("s", None)]) + blank_fl([("b", "One thing that was the same in all three:"), ("s", None)]) + '</div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Check my map</span>'
             + checks(["I marked the kick, snare and hi-hat in every pattern.", "I counted the hits in each pattern.", "I checked my map against the key on page @BEAT when my teacher handed it out."], 9.4, 1) + '</div>')
    return D.page("Listen page · hear it, map it", "STUDENT", "Class 1", D.fill(inner), n, wm, name=True, key="listen")


def beat_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 2, part 2: build the three patterns from the key below in your Drum Machine, one pattern at a time, so you can hear how each one feels. The key is also the answer to the listening page. '
                'Then work out how long a step, a beat and a bar last at your tempo.', 10.0, 3) +
             fig(patterns_body("beat page", 1500), 94, 2) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.35"><span class="k">The beat at four tempos (seconds; this project: 96 BPM, shaded)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>BPM</th><th>Beat (s)</th><th>Step (ms)</th><th>Bar (s)</th><th>16 bars (s)</th></tr>{beat_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">A step is a quarter of a beat. It gets shorter as the tempo rises.</p></div>'
             f'<div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">The formulas</span>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32"><b>Beat</b> = 60 ÷ BPM s</p>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32"><b>Step</b> = beat ÷ 4</p>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32"><b>Bar</b> = 4 beats = 240 ÷ BPM s</p>'
             f'<p style="margin:0;font-size:9.4pt;line-height:1.32"><b>16 bars</b> = 16 × bar</p></div></div>'
             f'<div class="box" style="margin-top:5pt;padding:5pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 2pt;font-size:9.8pt;line-height:1.34">'
             f'1. How long is one beat at 90 BPM? &nbsp; 2. How long is it from the kick on step 1 to the snare on step 5 at 96 BPM? &nbsp; 3. How many hits are in the Syncopated kick pattern?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 0.667 s (60 ÷ 90). 2. 0.625 s (4 steps × 0.15625 s, one beat). 3. 13 hits (3 kick + 2 snare + 8 hi-hat).</p></div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:4pt 9pt"><span class="k">My patterns</span>'
             + blank_fl([("b", "The pattern I liked best:"), ("s", "2.4in"), ("b", "Why:"), ("s", None)]) + '</div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Check my patterns</span>'
             + checks(["I built at least two of the three patterns and they match the key.", "I can say how long a step lasts at 96 BPM, in milliseconds."], 9.4, 1) + '</div>')
    return D.page("Beat page · the key and the seconds", "STUDENT", "Classes 1–2", inner, n, wm, name=True, key="beat")


def groove_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 3: build your A groove. Start from the Backbeat (kick on steps 1 and 9, snare on 5 and 13, hi-hat on every odd step) and change at least two steps. Keep a kick, a snare and a hi-hat. '
                'Plan it here, then click it into pattern A of your Drum Machine.', 10.0, 3) +
             f'<span class="k" style="margin-top:2pt">My A groove: write X in a box for every hit</span>' + blank_grid(h=30) +
             f'<div class="box acc-b" style="margin-top:4pt;padding:4pt 9pt"><span class="k">What I changed from the Backbeat</span>'
             + blank_fl([("b", "Change 1:"), ("s", None)]) + blank_fl([("b", "Change 2:"), ("s", None)]) + '</div>'
             f'{P_("Step 4: build your B groove. Copy your A groove into pattern B (or draw the same boxes again), then change <b>exactly one thing</b>: switch a row off, move one kick, add or remove one sound, or change the hi-hat. Everything else stays the same.", 10.0, 3, "margin-top:6pt")}'
             f'<span class="k" style="margin-top:2pt">My B groove: write X in a box for every hit, and circle the one change</span>' + blank_grid(h=30) +
             f'<div class="box acc-b" style="margin-top:4pt;padding:4pt 9pt"><span class="k">The one thing I changed</span>'
             + blank_fl([("b", "In B, I changed:"), ("s", None)]) + blank_fl([("b", "It sounds different because:"), ("s", None)]) + '</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div class="box" style="padding:4pt 9pt"><span class="k">My sounds</span>'
             + blank_fl([("b", "Drum kit:"), ("s", None)]) + blank_fl([("b", "Tempo:"), ("s", "0.7in"), ("b", "BPM")]) + '</div>'
             f'<div class="box" style="padding:4pt 9pt"><span class="k">Check my grooves</span>'
             + checks(["A has a kick, a snare and a hi-hat, and at least 2 steps changed.", "B changes exactly one thing from A."], 9.4, 1) + '</div></div>')
    return D.page("Groove page · plan your A and B grooves", "STUDENT", "Classes 2–3", inner, n, wm, name=True, key="groove")


def form_rows():
    rows = []
    for nm, a, z, job in SECTIONS:
        s0, s1 = bar_start(a), bar_start(z + 1)
        rows.append(f"<tr><td class='l'><b>{nm}</b></td><td>{a}–{z}</td><td>{fmt(s0)} to {fmt(s1)}</td><td class='l'>Pattern {nm}: {job}</td></tr>")
    return "".join(rows)


def form_page(n, wm=False):
    mine = "".join("<tr><td style='height:27pt'></td><td></td><td></td><td></td></tr>" for _ in range(4))
    inner = (CSS_CC +
             P_('Step 5: arrange A A B A. Your A groove plays in bars 1 to 4 and again in bars 5 to 8, your B groove in bars 9 to 12, and A returns in bars 13 to 16. '
                '16 bars = 64 beats = 16 × 2.5 = 40 seconds. Check the section starts in your Studio before you export.', 10.2, 3) +
             f'<div style="margin:0 auto 3pt;width:94%">{D.body_svg(form_body(1600, "form page"))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.6"><span class="k">Where each section starts and ends</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Section</th><th>Bars</th><th>Seconds</th><th>What plays</th></tr>{form_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Start of bar b = (b − 1) × 2.5 s. Bar 5 starts at 10 s, bar 9 at 20 s and bar 13 at 30 s.</p></div>'
             f'<div class="box" style="padding:4pt 9pt;flex:1"><span class="k">Try it (answers below)</span><p style="margin:0 0 1pt;font-size:9.4pt;line-height:1.3">1. When does the B section start? 2. How long do bars 13 to 16 last? 3. How many beats are in the whole piece?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 20 s (the start of bar 9). 2. 10 s (4 × 2.5). 3. 64 beats (16 bars × 4).</p></div></div>'
             f'<span class="k" style="margin-top:5pt">My form (my drum kit: ____________)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:22%">Section</th><th>Bars</th><th>Pattern (A or B)</th><th>Starts at (s)</th></tr>{mine}</table>'
             f'{P_("Step 6: mix and export. Balance the sounds, then export a mixdown of bars 1 to 16.", 10.2, 3, "margin-top:5pt")}'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">Mix</span>'
             + checks(["I can hear the kick, snare and hi-hat in every section.", "The kick and snare are stronger than the hi-hat, and nothing sounds crunchy.", "I turned things down before turning anything up."], 9.6) + '</div>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Export</span>'
             + checks(["Nothing sits after bar 16, so the mixdown is about 40 seconds.", "My project is saved in my account.", f"The file is named {FILE_NAME}."], 9.6) + '</div></div>')
    return D.page("Form page · A A B A, 16 bars, 40 seconds", "STUDENT", "Class 3", inner, n, wm, name=True, key="form")


# ================================================================ worked example (1 page)
def example_page(n, wm=False):
    qs = " ".join(f"{i + 1}. {q}" for i, q in enumerate(EX_QUESTIONS))
    key_rows = "".join(f"<tr><td class='l'><b>{i + 1}. {nm}</b></td><td>{', '.join(map(str, k))}</td><td>{', '.join(map(str, s))}</td><td>{', '.join(map(str, h))}</td><td>{len(k) + len(s) + len(h)}</td></tr>"
                       for i, (nm, k, s, h) in enumerate(LISTENING))
    tm = "".join(f"<tr><td class='l'><b>{nm}</b></td><td>{a}–{z}</td><td>{fmt(bar_start(a))}</td><td>{fmt(bar_start(z + 1))}</td></tr>" for nm, a, z, job in SECTIONS)
    inner = (CSS_CC +
             f'<p style="margin:0 0 5pt;font-size:10.4pt">An <b>invented plan on paper</b>: a student’s plan for the unit and the answers to the listening page. No audio is included. Student projects will differ.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box"><span class="k">1 · A weak plan</span><p style="margin:0;font-size:10.4pt">{EX_WEAK}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.4pt">It has no tempo, steps or numbers, and it copies a beat someone else made.</p></div>'
             f'<div class="box acc-b"><span class="k">2 · A clear plan</span><p style="margin:0;font-size:8.8pt;line-height:1.3">{EX_STRONG}</p></div></div>'
             f'{D.H2("3 · The two grooves")}'
             f'<div style="width:96%;margin:0 auto">{D.body_svg(example_body("ex page", 1500))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:3pt"><div style="flex:1.3">{D.H2("4 · The sections")}'
             f'<table class="t cc" style="font-size:9.2pt"><tr><th>Section</th><th>Bars</th><th>Starts (s)</th><th>Ends (s)</th></tr>{tm}</table></div>'
             f'<div style="flex:1.7">{D.H2("5 · Key to the listening page (steps)")}'
             f'<table class="t cc" style="font-size:9.0pt"><tr><th>Pattern</th><th>Kick</th><th>Snare</th><th>Hi-hat</th><th>Hits</th></tr>{key_rows}</table></div></div>'
             f'<p style="margin:4pt 0 0;font-size:9.4pt;line-height:1.32"><b>6 · Feedback questions (invented):</b> {qs}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.4pt;line-height:1.32"><b>7 · Why these choices:</b> in this plan, {EX_NOTE}.</p>')
    return D.page("Worked example · the plan, the grooves and the key", "EXAMPLE", "Teacher", inner, n, wm, ak=True, key="example")


PAGES = {"howto": howto_page, "overview": overview_page, "setup": setup_page, "example": example_page,
         "kit": kit_page, "listen": listen_page, "beat": beat_page, "groove": groove_page, "form": form_page}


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
    allk = {**DRAWINGS, **PAGE_DRAWINGS}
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


def svg_count(svg, cls):
    return len(re.findall(rf'class="{cls}"', svg))





# ================================================================ the checks
BADGE = {"kit": "Class 1", "listen": "Class 1", "beat": "Classes 1–2", "groove": "Classes 2–3", "form": "Class 3", "present": f"Classes {CLASSES - 1}–{CLASSES}"}
EXPECT_STEP = {"kit": {1, 2}, "listen": {1}, "beat": {2}, "groove": {3, 4}, "form": {5, 6}}
# hand-typed expectations, worked out on paper before the code
# BPM: beat (s), sixteenth step (ms), bar (s), 16 bars (s)
WANT_TEMPO = {60: ("1.000", "250", "4.000", "64"), 80: ("0.750", "187.5", "3.000", "48"), 96: ("0.625", "156.25", "2.500", "40"), 120: ("0.500", "125", "2.000", "32")}
WANT_MAP = [("A", 1, 4, "0", "10"), ("A", 5, 8, "10", "10"), ("B", 9, 12, "20", "10"), ("A", 13, 16, "30", "10")]    # name, bars, start (s), length (s)
WANT_PATTERNS = [("Backbeat", [1, 9], [5, 13], [1, 3, 5, 7, 9, 11, 13, 15], 12),
                 ("Four on the floor", [1, 5, 9, 13], [5, 13], [3, 7, 11, 15], 10),
                 ("Syncopated kick", [1, 3, 11], [5, 13], [1, 3, 5, 7, 9, 11, 13, 15], 13),
                 ("Half-time", [1], [9], [1, 3, 5, 7, 9, 11, 13, 15], 10)]
WANT_COUNTS = {"Backbeat": (["1", "1"], [2, 4], [1, 3]), "Syncopated kick": (["1", "&", "&"], [1, 1, 3], None)}    # kick counts and snare beats, spelled out by hand
NEGATIONS = ("not", "no ", "never", "nor ", "n’t", "without", "none")


def svg_count(svg, cls):
    return len(re.findall(rf'class="{cls}"', svg))


def cell_steps(svg, cls, cw):
    return [round((float(x) - 7 - GL) / cw) + 1 for x in re.findall(rf'class="{cls}" x="([\d.]+)"', svg)]


def verify_content():
    errs = []
    counts = dict(goals=(GOALS, 4), vocab=(VOCAB, 8), reqs=(REQS, 7), steps=(STEPS, 7), tips=(TIPS, 4), check=(CHECK, 6),
                  rubric=(RUBRIC, 5), struggles=(STRUGGLES, 4), resources=(RESOURCES, 5), slides=(SLIDES, 18), plan=(PLAN, 22),
                  logic=(LOGIC_REF, 9), sections=(SECTIONS, 4), steps_names=(STEP_NAMES, 7), patterns=(PATTERNS, 4), pacing=(PACING, 4))
    for nm, (lst, nexp) in counts.items():
        if len(lst) != nexp:
            errs.append(f"{nm}: {len(lst)} items, expected {nexp}")
    if RUBRIC_TOTAL != 25 or LEVELS != [1, 2, 3, 4, 5] or len(RUBRIC_SHORT) != 5 or len(RUBRIC) * max(LEVELS) != RUBRIC_TOTAL:
        errs.append("rubric is /25, levels 1-5")
    if FILE_NAME not in CHECK[2]:
        errs.append("file name format must be on the checklist")
    # ---- the patterns, against hand-typed steps and hit counts
    if BAR_STEPS != 16 or COUNTS16 != ["1", "e", "&", "a"] * 4:
        errs.append("a bar is 16 steps counted 1 e & a, four times")
    for (nm, k, s, h), (wn, wk, ws, wh, whits) in zip(PATTERNS, WANT_PATTERNS):
        if (nm, k, s, h) != (wn, wk, ws, wh):
            errs.append(f"pattern {nm}: steps differ from the hand-typed {wn} {wk} {ws} {wh}")
        if len(k) + len(s) + len(h) != whits:
            errs.append(f"pattern {nm}: {len(k) + len(s) + len(h)} hits, hand-typed {whits}")
        for row in (k, s, h):
            if row != sorted(set(row)) or not row or not all(1 <= x <= BAR_STEPS for x in row):
                errs.append(f"pattern {nm}: steps must be unique, in order and inside 1-16")
    if HITS != [12, 10, 13, 10]:
        errs.append("hits per pattern: 12, 10, 13, 10")
    st = PATTERNS[0]
    if [count_of(x) for x in st[1]] != ["1", "1"] or [beat_of(x) for x in st[1]] != [1, 3] or [beat_of(x) for x in st[2]] != [2, 4] or [count_of(x) for x in st[2]] != ["1", "1"]:
        errs.append("Backbeat: the kick is on counts 1 of beats 1 and 3; the snare on counts 1 of beats 2 and 4")
    sk = PATTERNS[2]
    if [count_of(x) for x in sk[1]] != ["1", "&", "&"] or [beat_of(x) for x in sk[1]] != [1, 1, 3]:
        errs.append("Syncopated kick: kick on the 1 and the & of beat 1 and the & of beat 3")
    if [beat_of(x) for x in PATTERNS[1][1]] != [1, 2, 3, 4] or any(count_of(x) != "&" for x in PATTERNS[1][3]):
        errs.append("Four on the floor: the kick on every beat and the hi-hat on the &s")
    if [beat_of(x) for x in PATTERNS[3][2]] != [3] or count_of(9) != "1":
        errs.append("Half-time: the snare on beat 3")
    if STARTER is not PATTERNS[0] or LISTENING != PATTERNS[1:]:
        errs.append("the starter is the Backbeat; the listening patterns are the other three")
    # ---- the worked example: A is two or more steps from the starter, B is one row from A
    def cells(p):
        return {("k", x) for x in p[0]} | {("s", x) for x in p[1]} | {("h", x) for x in p[2]}
    a_cells, b_cells, s_cells = cells(EX_A), cells(EX_B), cells(STARTER[1:])
    if len(a_cells ^ s_cells) < 2 or not EX_A[0] or not EX_A[1] or not EX_A[2]:
        errs.append("worked example: A has all three drums and differs from the starter in at least two steps")
    if {r for r, _ in (a_cells ^ b_cells)} != {"h"} or EX_A[:2] != EX_B[:2] or EX_B[2] != list(range(1, 17)):
        errs.append("worked example: B differs from A in the hi-hat row only (and plays every step)")
    if sum(len(x) for x in EX_A) != 14 or sum(len(x) for x in EX_B) != 21:
        errs.append("worked example: A has 14 hits and B has 21 hits")
    # ---- the tempo table and the form: exact fractions, an independent float method and hand-typed values
    for bpm in TEMPOS:
        beat = 60 / bpm
        got = (dec(spb_at(bpm), 3), fmt(float(step_s(bpm)) * 1000), dec(bar_len(bpm), 3), fmt(TOTAL_BARS * bar_len(bpm)))
        flo = (dec(beat, 3), fmt(round(beat / 4 * 1000, 4)), dec(240 / bpm, 3), fmt(round(16 * 240 / bpm, 4)))
        if got != WANT_TEMPO[bpm] or flo != WANT_TEMPO[bpm]:
            errs.append(f"timing at {bpm} BPM: {got}, hand-typed {WANT_TEMPO[bpm]}")
    if BPM != 96 or TOTAL_BARS != 16 or beats_total() != 64 or BEATS_BAR * STEPS_BEAT != 16:
        errs.append("the piece is 96 BPM, 16 bars, 64 beats")
    if [(n_, a, z) for n_, a, z, _ in SECTIONS] != [(n_, a, z) for n_, a, z, _, _ in WANT_MAP]:
        errs.append("form: A 1-4, A 5-8, B 9-12, A 13-16")
    if "".join(n_ for n_, _, _, _ in SECTIONS) != "AABA":
        errs.append("the form is A A B A")
    for nm, a, z, st_, ln in WANT_MAP:
        if fmt(bar_start(a)) != st_ or fmt(bar_start(z + 1) - bar_start(a)) != ln:
            errs.append(f"section {nm} bars {a}-{z}: starts {fmt(bar_start(a))} s, lasts {fmt(bar_start(z + 1) - bar_start(a))} s; hand-typed {st_} and {ln}")
    if fmt(piece_len()) != "40" or piece_len() != F(40) or abs(float(piece_len()) - 16 * 240 / 96) > 1e-9:
        errs.append("the piece: 16 bars = 64 beats = 16 x 2.5 = 40 seconds")
    if dec(spb_at(90), 3) != "0.667" or fmt(4 * float(step_s(96))) != "0.625" or HITS[2] != 13:
        errs.append("the beat page 'Try it' answers")
    if fmt(bar_start(9)) != "20" or fmt(4 * bar_len(96)) != "10" or beats_total() != 64:
        errs.append("the form page 'Try it' answers")
    if beat_of(13) != 4 or count_of(13) != "1" or len(STARTER[3]) != 8 or BAR_STEPS // STEPS_BEAT != 4:
        errs.append("the kit page 'Try it' answers")
    if (COUNTS16[2], COUNTS16[6], COUNTS16[9], COUNTS16[15]) != ("&", "&", "e", "a"):
        errs.append("the kit page 'Count it' answers: step 3 &, step 7 &, step 10 e, step 16 a")
    if fmt(TOTAL_BARS * bar_len(120)) != "32":
        errs.append("the slide note: 16 bars at 120 BPM last 32 seconds")
    # ---- drawings recounted from the data
    cw = (1500 - GL - 10) / BAR_STEPS
    bsvg = D.body_svg(beat_body("recount beat"))
    if (svg_count(bsvg, "kick"), svg_count(bsvg, "snare"), svg_count(bsvg, "hat")) != (2, 2, 8):
        errs.append("beat drawing: 2 kick, 2 snare, 8 hi-hat")
    for cls, steps in (("kick", STARTER[1]), ("snare", STARTER[2]), ("hat", STARTER[3])):
        if cell_steps(bsvg, cls, cw) != steps:
            errs.append(f"beat drawing: {cls} cells at steps {cell_steps(bsvg, cls, cw)}, data says {steps}")
    psvg = D.body_svg(patterns_body("recount patterns"))
    for cls, idx in (("kick", 1), ("snare", 2), ("hat", 3)):
        want = [x for p in LISTENING for x in p[idx]]
        if cell_steps(psvg, cls, cw) != want:
            errs.append(f"patterns drawing: {cls} cells at {cell_steps(psvg, cls, cw)}, data says {want}")
    esvg = D.body_svg(example_body("recount example"))
    for cls, idx in (("kick", 0), ("snare", 1), ("hat", 2)):
        want = EX_A[idx] + EX_B[idx]
        if cell_steps(esvg, cls, cw) != want:
            errs.append(f"example drawing: {cls} cells at {cell_steps(esvg, cls, cw)}, data says {want}")
    fsvg = D.body_svg(form_body(1600, "recount form"))
    bw = (1600 - 170 - 12) / TOTAL_BARS
    if svg_count(fsvg, "sec") != 4 or svg_count(fsvg, "bar") != 16:
        errs.append("form map: 4 section blocks and 16 bar cells")
    secx = [round((float(x) - 2 - 170) / bw) + 1 for x in re.findall(r'class="sec" x="([\d.]+)"', fsvg)]
    if secx != [1, 5, 9, 13]:
        errs.append(f"form map: sections start at bars {secx}")
    if re.findall(r'class="sec"[^>]*/><text[^>]*>([AB])</text>', fsvg) != list("AABA"):
        errs.append("form map: the section letters are A A B A")
    if re.findall(r">(\d+ s)<", fsvg) != ["0 s", "10 s", "20 s", "30 s", "40 s"]:
        errs.append("form map: the time marks are 0, 10, 20, 30 and 40 seconds")
    # ---- the title and the metadata
    if re.search(r"january|february|christmas|halloween|winter|spring|summer|fall|autumn|valentine|thanksgiving", LISTING_TITLE, re.I):
        errs.append("LISTING_TITLE must not carry a season word")
    if "BandLab" not in LISTING_TITLE[:30] or len(LISTING_TITLE) > 80:
        errs.append("LISTING_TITLE: 'BandLab' in the first 30 characters, 80 characters at most")
    if len(GRADE_SLUGS) > 4 or GRADES_TEXT != "7–12":
        errs.append("grades: at most four slugs; the text says 7–12")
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
    for need in ("No audio, recordings, lyrics, notation, drum kits", "invented plan on paper", "Drum Machine", "Add Track", "Mixdown As", "Metronome", "96 BPM", "40 seconds", "16 bars", "if your version",
                 "A A B A", "AABA", "1 e & a", "Swing", "volume", "pan", "Backbeat", "Four on the floor", "Syncopated kick", "Half-time", "0.625", "156.25", "2.5", "BandLab"):
        if need.lower() not in txt.lower().replace("- ", "-") and need.lower() not in alldeck.lower():
            errs.append(f"PDF must say: '{need}'")
    for need in ("Drum Machine", "96 BPM", "40 seconds", "No audio", "A A B A", "BandLab"):
        if need.lower() not in alldeck.lower():
            errs.append(f"the deck must say: '{need}'")
    if "What changed" in txt or "Kept as I wrote it" in txt or "my project menu" in txt or "my Digital Music Production" in txt:
        errs.append("ORIGINAL kit: no wording about changes to an owner's sheet")
    if GRADES_TEXT != "7–12" or "Grades 7–12" not in txt:
        errs.append("PDF: 'Grades 7–12'")
    for w in ("colour", "favour", "centre", "licence", "grey", "metre", "organis", "recognis", "practise", "analyse", "whilst", "crotchet", "quaver", "initialis", "neighbour"):
        if w in txt.lower().replace("greyscale", ""):
            errs.append(f"US spelling: '{w}' in the PDF")
    if re.search(r"\b(QA|inspector|gen\.py|--check)\b", txt + " " + alldeck):
        errs.append("internal QA wording in buyer-facing text")
    if re.search(r"\bAI\b|artificial intelligence|AI tools|AI-generated|handmade|hand-checked|classroom-tested", txt + " " + alldeck, re.I):
        errs.append("no AI wording and no handmade / hand-checked / classroom-tested claims anywhere")
    low = (txt + " " + alldeck).lower()
    for bad in ("logic" + " pro", "garage" + "band", "logo", "screenshot"):
        for m in re.finditer(bad, low):
            ctx = low[max(0, m.start() - 40): m.end() + 40]
            if bad in ("logo", "screenshot") and ("no bandlab" in ctx or "no audio" in ctx or "shows no" in ctx or "logos, screenshots" in ctx or "no logos" in ctx or "logo or screenshot" in ctx or "no screenshots" in ctx or "logos," in ctx):
                continue
            errs.append(f"wording: '{bad}' in '{ctx.strip()}'")
    for bad in ("official", "endorses", "partnered", "approved by bandlab", "free for schools", "free for all"):
        if bad in low:
            errs.append(f"unverifiable claim: '{bad}'")
    for m in re.finditer(r"endorse", low):
        ctx = low[max(0, m.start() - 30): m.end() + 10]
        if "not affiliated with or endorsed" not in low[max(0, m.start() - 40): m.end() + 10]:
            errs.append(f"endorsement wording: '{ctx}'")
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
    rk = raw("kit")
    need_all(rk, "kit page", ("Step 1: learn the kit and the grid", "KICK", "SNARE", "HI-HAT", "Backbeat · 12 hits in a bar", "How to count", "Answers: 1. 4 steps. 2. The count 4 (step 13 is the “1” of beat 4). 3. 8 hits (every odd step).",
                              "Count it", "Answers: step 3 is the &, step 7 is the &, step 10 is the e and step 16 is the a.", "My starter pattern", "Check my Backbeat", "96 BPM"))
    rl = raw("listen")
    need_all(rl, "listen page", ("Step 1, part 2: hear it and map it", "PATTERN 1", "PATTERN 2", "PATTERN 3", "KICK", "SNARE", "HI-HAT", "Check my map", "What I noticed"))
    rb = raw("beat")
    for bpm in TEMPOS:
        w = WANT_TEMPO[bpm]
        row = f"{bpm} {w[0]} {w[1]} {w[2]} {w[3]}"
        if row not in rb:
            errs.append(f"beat page: row '{row}' is not printed")
    need_all(rb, "beat page", ("Step 2, part 2: build the three patterns", "Beat = 60 ÷ BPM s", "Step = beat ÷ 4", "Bar = 4 beats = 240 ÷ BPM s", "16 bars = 16 × bar",
                               "Answers: 1. 0.667 s (60 ÷ 90). 2. 0.625 s (4 steps × 0.15625 s, one beat). 3. 13 hits (3 kick + 2 snare + 8 hi-hat).",
                               "Four on the floor", "Syncopated kick", "Half-time", "10 hits", "13 hits", "My patterns", "Check my patterns"))
    rg = raw("groove")
    need_all(rg, "groove page", ("Step 3: build your A groove", "Step 4: build your B groove", "exactly one thing", "What I changed from the Backbeat", "The one thing I changed", "Check my grooves"))
    rf = raw("form")
    for nm, a, z, job in SECTIONS:
        s0, s1 = bar_start(a), bar_start(z + 1)
        row = f"{nm} {a}–{z} {fmt(s0)} to {fmt(s1)} Pattern {nm}: {job}"
        if row not in rf:
            errs.append(f"form page: row '{row}' is not printed")
    need_all(rf, "form page", ("Step 5: arrange A A B A", "Step 6: mix and export", "16 bars = 64 beats = 16 × 2.5 = 40 seconds", "Answers: 1. 20 s (the start of bar 9). 2. 10 s (4 × 2.5). 3. 64 beats (16 bars × 4).",
                               "FORM", "TIME", "Mix", "Export", "My form"))
    rx = raw("example")
    need_all(rx, "worked example", ("an invented plan on paper", "0.625 seconds", "2.5 seconds", "40 seconds", "copies a beat someone else made", "My A groove", "My B groove", "14 hits", "21 hits"))
    for i, (nm, k, s, h) in enumerate(LISTENING):
        row = f"{i + 1}. {nm} {', '.join(map(str, k))} {', '.join(map(str, s))} {', '.join(map(str, h))} {len(k) + len(s) + len(h)}"
        if row not in rx:
            errs.append(f"worked example: key row '{row}' is not printed")
    rr = raw("logicref")
    need_all(rr, "BandLab quick reference", ("Add Track", "Drum Machine", "Metronome", "tempo range", "Swing slider", "Mixdown As", "Download", "A to H", "1, 2 or 4 bars", "if your version"))
    up = open(os.path.join(HERE, "UPLOAD.md"), encoding="utf8").read()
    errs += step_ref_errors(up, "UPLOAD.md")
    errs += count_claim_errors([("UPLOAD.md", up)])
    if "Grades 7-12" not in up or "`7th-grade`, `8th-grade`, `9th-grade`, `10th-grade`" not in up:
        errs.append("UPLOAD.md: grades 7-12 in the description and the four grade slugs in section 3")
    if "no audio" not in up.lower() or "Open questions" not in up or "Sources" not in up:
        errs.append("UPLOAD.md: must say no audio is included, point to the sources and list the open questions")
    if re.search(r"\bAI\b", up) or "AI tools" in up or re.search(r"handmade|hand-checked|classroom-tested", up, re.I):
        errs.append("UPLOAD.md: no AI wording and no handmade claims")
    for closing in ("Part of the Hudson Beat BandLab project series", "Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this", "Follow the Hudson Beat store for new music resources every week"):
        if closing not in up:
            errs.append(f"UPLOAD.md: closing line missing: {closing}")
    m = re.search(r"= 1 cover \+ (\d+) teacher \+ (\d+) student \+ 1 terms page", up)
    if not m or 2 + int(m.group(1)) + int(m.group(2)) != len(PLAN):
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
    if not os.path.exists(os.path.join(HERE, "QA.md")) or "## Sources" not in open(os.path.join(HERE, "QA.md"), encoding="utf8").read():
        errs.append("QA.md with a '## Sources' heading is required (BandLab features and their help pages)")
    return errs


def check_summary():
    return ("the four 16-step patterns (hand-typed steps, hit counts 12, 10, 13 and 10, counts 1 e & a and beats of the kick and snare); seconds per beat, per sixteenth step, per bar and per 16 bars at four tempos "
            "(exact fractions, an independent float method and hand-typed values: 0.625 s a beat, 156.25 ms a step and 2.5 s a bar at 96 BPM); the form (A A B A, four 4-bar sections starting at 0, 10, 20 and 30 seconds, 64 beats in 40 seconds); "
            "the worked example (A differs from the starter in at least two steps, B differs from A in the hi-hat row only); the grids and the form map recounted from the data; 'Step N' references, page references and class badges agree "
            "with the plan; every drawing renders alone on a transparent ground with no ink at its edges; footer gap and dark-box padding on pages and slides; edges of cover.png and previews clear; "
            "no audio, lyrics, existing tune or student work; BandLab named only as a compatibility word, with no logo, screenshot or endorsement claim and every feature hedged where unverified; QA.md has the sources; "
            "no AI wording; grades 7-12 text with four grade slugs; tags and subjects are not headings; no 'what changed' page (ORIGINAL); outputs newer than gen.py.")

def vocab8_page(n, wm=False):
    cells = "".join(
        f'<div class="box" style="padding:8pt 9pt 6pt"><p style="margin:0 0 2pt;font-size:11.2pt;line-height:1.3"><b style="font-family:Oswald;font-size:12.5pt;'
        f'text-transform:uppercase;letter-spacing:.02em">{a}</b> — {b}</p>'
        f'<div class="fl" style="margin:21pt 0 19pt"><b>In my own words:</b><span></span></div>'
        f'<div class="fl" style="margin:0 0 12pt"><b>{VOCAB_PROMPT}</b><span></span></div></div>' for a, b in VOCAB)
    inner = (f'<p style="font-size:11.4pt;margin:0 0 7pt">The eight words from your project sheet, with definitions. Rewrite each in your '
             f'own words, then show where it happens in your own piece.</p><div style="display:grid;grid-template-columns:1fr 1fr;gap:12pt">{cells}</div>')
    return D.page("Key vocabulary", "STUDENT", "Vocabulary", inner, n, wm, name=True, key="vocab")


PAGES["vocab"] = vocab8_page


def proj2_roomy(n, wm=False):
    """The shared requirements-and-steps page at a larger size, so the page does not end with a wide blank band (the shared builder stays untouched)."""
    global PROJ_SIZE
    old = PROJ_SIZE
    PROJ_SIZE = 12.7
    try:
        return D.proj2_page(n, wm)
    finally:
        PROJ_SIZE = old


PAGES["proj2"] = proj2_roomy










# ================================================================ UPLOAD.md, written by gen.py so every number matches the build
def write_upload():
    np_, ns = len(PLAN), len(SLIDES)
    n_teacher = (PLAN.index("example") + 1) - 1
    n_student = (PLAN.index("reflect") + 1) - (PLAN.index("kit") + 1) + 1
    assert 2 + n_teacher + n_student == np_, "page-count list must total the PDF"
    nt = len(LISTING_TITLE)
    desc = (f"{DESC_START} students program a drum beat from nothing in BandLab’s free web-based Studio, with no loops and no ready-made grooves. In this {CLASSES}-class-period unit they learn the kick, snare and hi-hat, "
            f"the 16-step grid and the count 1 e & a, then build an A groove in BandLab’s Drum Machine, change exactly one thing to make a B groove, and arrange them in AABA form over 16 bars at 96 BPM, which lasts 40 seconds. "
            f"A first mix with volume and pan and an exported mixdown finish the project, and a short talk and a reflection close the unit.\n\n"
            f"Short on a tech unit that runs in a browser? Everything students need is the Studio, headphones and the printed pages. There is no audio in this resource, no loops and no song to license: students hear three original patterns, map them on a 16-step grid, "
            f"program the Backbeat, change at least two steps to make their own A groove and exactly one thing to make B, and plan every hit on paper before they click.\n\n"
            f"Every number is worked out and checked: a beat at 96 BPM is 60 ÷ 96 = 0.625 seconds, a step is 0.15625 seconds, a bar is 2.5 seconds, four bars last 10 seconds and 16 bars last 40 seconds, so the sections start at 0, 10, 20 and 30 seconds. "
            f"The steps are written for BandLab’s Studio (Add Track and the Drum Machine, patterns A to H, the tempo and metronome settings, volume and pan, and the Download and Mixdown As menu); "
            f"where a control may sit somewhere else in your version, the pages say “if your version has it”. The music ideas (a 16-step grid, a backbeat, AABA form) carry over to other music software.\n\n"
            f"WHAT'S INCLUDED (ZIP: {np_}-page PDF = 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page, plus {ns}-slide intro deck as .pptx and PDF)\n"
            f"• Teacher pages: how to use, unit overview, setup (with a box to write your own grid count), a {CLASSES}-class pacing guide with the deck slides for each class, two pages of teacher notes (struggles, variations, resources, grading), a BandLab quick reference and a worked example with the key to the listening page ({n_teacher} pages)\n"
            f"• Student pages: a kit page (the parts of a beat, the 16-step grid, the Backbeat), a listen page (three blank grids to map by ear), a beat page (the key, seconds per beat, step, bar and 16 bars at four tempos, practice questions with answers), "
            f"a groove page (blank grids to plan the A and B grooves), a form page (the AABA map, section times, mix and export checklists), the 3-page project sheet (overview, goals, vocabulary, requirements, steps, tips, submission checklist), "
            f"the /{RUBRIC_TOTAL} rubric, a vocabulary page, a feedback planner and a reflection page ({n_student} pages)\n"
            f"• Teacher-presented intro deck, {ns} slides with speaker notes on every slide: a think-and-share, the parts of a beat, the 16-step grid, beats and seconds, the BandLab steps, the three patterns, the AABA form, mixing, what to turn in and the rubric\n\n"
            f"THE FOUR CLASS PERIODS\n"
            f"• Class 1: learn the kit and the grid, hear and map three patterns, build the Backbeat in the Drum Machine and work out the seconds\n"
            f"• Class 2: build the practice patterns, plan and build your A groove\n"
            f"• Class 3: make the B groove, arrange A A B A, mix with volume and pan, export a mixdown\n"
            f"• Class 4: present, give feedback and reflect\n\n"
            f"WHAT STUDENTS LEARN\n"
            f"• Rhythm and tempo: a sixteenth-note grid, counting 1 e & a, and BPM as seconds per beat, step, bar and 16 bars\n"
            f"• Beat design: what a kick, snare and hi-hat do, and how moving one hit changes the feel\n"
            f"• Form: A, A, B and A, and why a B section works best when it changes only one thing\n"
            f"• A first mix: volume before pan, turning things down before turning anything up\n\n"
            f"GOOD TO KNOW\n"
            f"• There is no audio in this resource, no loops, no drum kits, no lyrics, no existing song, no BandLab project files and no student work. Every pattern is original and students make every sound themselves\n"
            f"• Needs BandLab’s Studio in a web browser, a BandLab account for each student (check what your school allows) and headphones; nobody has to read notation. Features are written from BandLab’s public help pages and the pages ask you to try each step in your own version first\n"
            f"• Rubric: 5 categories scored 1-5, /{RUBRIC_TOTAL}; the final grade is the average of the student's and the teacher's score\n"
            f"• Grades 7-12; 4 class periods; music technology, general music and music production classes\n"
            f"• The deck uses the free Oswald and Source Sans 3 fonts (built into Google Slides); install them for PowerPoint or Keynote, or present the PDF copy, which shows the intended look\n"
            f"• Every student page prints well in black and white\n\n"
            f"BandLab is a trademark of its owner, named only to describe compatibility. This resource is not affiliated with or endorsed by BandLab, and it contains no BandLab logos or screenshots.\n\n"
            f"Part of the Hudson Beat BandLab project series\n"
            f"Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this\n"
            f"Follow the Hudson Beat store for new music resources every week")
    md = f"""# UPLOAD: Beat From Nothing in BandLab, original drum programming unit (TpT 138)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`. This file is written by `gen.py`; edit the text there.

**Files to attach**
- Resource (digital download): `{SLUG}.zip`. It holds three files in a folder "{ZIP_DIR}":
  - `{SLUG}.pdf`: the teacher and student resource, {np_} pages, US Letter portrait.
  - `{SLUG}-intro-deck.pptx`: the teacher-presented intro deck, {ns} slides (16:9), speaker notes and a Class badge on every slide (the four-classes slide carries "Classes 1-4").
  - `{SLUG}-intro-deck.pdf`: a PDF copy of the deck, {ns} pages.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages.

TpT takes one product file, so the PDF, the .pptx and the deck PDF go up together as the ZIP (`files.product` in tpt.json; `zip_contents` lists what is inside). **No audio, video, lyrics, existing songs, recordings, drum kits, presets, logos, screenshots, student work or BandLab project files are in the ZIP.**

**Page count, adding up to the PDF:** 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page = {np_} pages; plus {ns} slides = {np_ + ns} for TpT's "Number of pages or slides".

## 1. Title

```
{LISTING_TITLE}
```
({nt} characters; the limit is 80.) "BandLab" opens the title (within the first 30 characters), as a compatibility word only; the plain search phrases follow ("Beat Making", "Drum Machine", "Music Tech"). No season word.

## 2. Description

```
{desc}
```

## 3. Grades

7th, 8th, 9th, 10th (`7th-grade`, `8th-grade`, `9th-grade`, `10th-grade` in tpt.json). TpT allows four grade levels and the unit is written for grades 7-12, so the four lowest levels are listed and the description and cover say "Grades 7-12".

## 4. Subjects and tags

- Subjects in tpt.json: {"; ".join(SUBJECTS)} (all are in `tpt/SUBJECT-OPTIONS.json` and none is a heading)
- Tags in tpt.json: {", ".join(TAGS)} (six exact entries of `tpt/TAG-OPTIONS.json`, checked with `tools/tpt-validate.py`; the limit is 6).
- Formats: PDF (add PowerPoint or ZIP if TpT offers it)
- Answer key: left out of tpt.json (the practice answers are printed under each "Try it" box and the key to the listening page is on the beat page and the worked example)

## 5. Resource type

- Unit Plans
- Projects
- PowerPoint Presentations

## 6. Standards (optional)

National Core Arts Standards, Music (Music Technology): MU:Cr2.1, MU:Cr3.1, MU:Pr6.1, MU:Re7.2. Tag only if it matches how the teacher uses it.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. Set by the queue ($8, evergreen) for a unit with {np_} pages + {ns} slides, three original patterns with a key, a 16-step grid on every relevant page, and an AABA form map.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the {CLASSES}-class pacing guide, the kit page, the beat page and the form page. "Number of pages or slides" is {np_ + ns} ({np_} pages + {ns} slides).

## 9. Before you click publish

- [ ] **Needs QA approval first.** This is a new unit (not yet on TpT); the Manager releases it only after a QA `**Verdict: APPROVED**`. Evergreen: no season rule.
- [ ] Cover and previews show "HUDSON BEAT" in type; PDF footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] No school name, logo, student names or work, audio, video, lyrics, recording, BandLab logo, BandLab screenshot or project file anywhere (`gen.py --check` scans every output and every file in this folder). BandLab is named only as a compatibility word and the terms page and the quick reference say it is not affiliated with or endorsed by BandLab.
- [ ] **Every BandLab feature is sourced.** QA.md has a "Sources" section listing each feature named (Add Track and Drum Machine, patterns A to H, clicking boxes in the grid, 1/2/4-bar patterns, the Swing slider, Add, drum kits, the metronome and tempo arrow, automation, Download and Mixdown As) with the public BandLab help page that confirms it. Anything the pages could not confirm (the number of boxes in a bar, the exact place of the volume and pan controls, how to copy or extend a region) is written as an action with "if your version has it" or as a teacher check.
- [ ] **Numbers checked (all recomputed in `gen.py --check`).** Beat = 60 / BPM, bar = 240 / BPM, step = beat / 4: at 96 BPM a beat is 0.625 s, a step 0.15625 s (156.25 ms) and a bar 2.5 s. Four-bar sections last 10 s and start at 0, 10, 20 and 30 s; 16 bars = 64 beats = 40 s. The Backbeat has 12 hits, Four on the floor 10, Syncopated kick 13 and Half-time 10; the worked example's A groove has 14 hits and its B groove 21.
- [ ] **Original project.** Built with `ORIGINAL = True` in this folder's copy of the builder (`dmp2.py`, forked from `tpt/_dmp2_common/dmp2.py` so the kit can say BandLab and list grades 7-12; the shared copy is untouched): no "what changed" page and no disclosure line. The reflection page is the shared Reflection element, scored in the rubric's "Presentation & Reflection" row.
- [ ] **Open questions for the owner:** (1) **Grades.** TpT allows four, so tpt.json lists 7th-10th while the text says 7-12; say if you want 9th-12th instead. (2) **Series line.** The closing line says "Part of the Hudson Beat BandLab project series"; the BandLab Music Production Bundle is queued but not built, so no bundle is promised. (3) **Free account.** The description says BandLab's Studio is free and needs an account for each student; confirm that matches your own school's BandLab setup. (4) **Grid count.** BandLab's help pages do not state how many boxes a 1-bar pattern shows; the pages assume 16 and give the teacher a box to write the real number.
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
        f'<div style="position:absolute;left:60px;top:92px;width:500px">{D.body_svg(hero_body())}</div>'
        # a real page, slightly rotated, fully on the white ground
        f'<div class="shot" style="position:absolute;left:640px;top:70px;width:250px;transform:rotate(3deg);box-shadow:5px 5px 0 rgba(0,0,0,.35)"><img src="kit.png"></div>'
        # two callout ribbons, clear of the page above and at least 40 px clear of the title block below
        f'<div class="rib" style="right:52px;top:412px;font-size:28px;transform:rotate(-3deg)">{len(SLIDES)}-slide deck included</div>'
        f'<div class="rib" style="right:52px;top:460px;font-size:28px;background:{ACCENT};border:3px solid #000;transform:rotate(-3deg)">{CLASSES} class periods</div>'
        # the title block, white on the colour block
        f'<div style="position:absolute;left:44px;right:44px;top:566px;text-align:center;color:#fff">'
        f'<div class="hd" style="font-size:{s["a"]}px">{COVER_A}</div>'
        + "".join(f'<div class="hd" style="font-size:{s["b"]}px;margin-top:2px">{escape(x)}</div>' for x in SQ_B_LINES) +
        f'<div style="font-family:Oswald;font-weight:500;letter-spacing:.2em;font-size:19px;margin-top:14px;text-transform:uppercase">Hudson Beat <span style="opacity:.7">·</span> BandLab project series</div></div>')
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
    steps = [("1", "Learn the grid", "kit.png", "Sixteen steps, three sounds"),
             ("2", "Plan A and B", "groove.png", "Change exactly one thing"),
             ("3", "Arrange A A B A", "form.png", "16 bars, 40 seconds")]
    cols = ""
    for i, (n, t, img, cap) in enumerate(steps):
        x = 30 + i * 322
        cols += (f'<div style="position:absolute;left:{x}px;top:252px;width:298px">'
                 f'<div style="display:flex;gap:12px;align-items:center;height:84px"><div class="stepn">{n}</div><div class="hd" style="font-size:27px;text-align:left;white-space:normal;line-height:1.02">{t}</div></div>'
                 f'<div class="shot" style="margin-top:20px;margin-right:10px"><img src="{img}"><div class="swm" style="font-size:40px">PREVIEW</div></div>'
                 f'<div class="sub" style="font-size:27px;margin-top:24px;line-height:1.15;white-space:normal;font-weight:400">{cap}</div></div>')
    call = (f'<div style="position:absolute;left:44px;right:44px;top:830px;background:{ACCENT};border:3px solid #000;border-radius:14px;color:#fff;text-align:center;padding:10px 0 12px">'
            f'<div class="hd" style="font-size:34px">Also: listening page, rubric and {len(SLIDES)} slides</div></div>')
    inner = f'<div style="position:absolute;left:0;right:0;top:64px;text-align:center">{D.sq_head(2)}</div>' + cols + call
    return _sq2(inner, SQ_BANDS[2])


def preview2_3(imgs):
    """Thumbnail 4: what is included: three pages side by side, each whole, and a deck slide with the list."""
    items = ("Kit, listen, beat and groove pages", "Form map and worked example", f"{len(SLIDES)}-slide intro deck, .pptx + PDF", "No audio files")
    lst = "".join(f'<div style="margin-bottom:14px;display:flex;gap:12px"><span style="color:{ACCENT}">■</span><span>{t}</span></div>' for t in items)
    pages = ("tn1", "Teacher notes"), ("example", "Worked example"), ("rubric", "Rubric")
    row = "".join(_shot(f"{k}.png", f"left:{44 + i * 316}px;top:224px;width:286px", 44) +
                  f'<div class="hd" style="position:absolute;left:{44 + i * 316}px;top:614px;width:286px;font-size:24px;text-align:center">{lbl}</div>' for i, (k, lbl) in enumerate(pages))
    inner = (f'<div style="position:absolute;left:0;right:0;top:56px;text-align:center">{D.sq_head(3)}</div>' + row
             + _shot("slide16.png", "left:44px;top:672px;width:400px", 44)
             + f'<div style="position:absolute;left:482px;top:676px;width:480px;font-family:Oswald;font-weight:500;text-transform:uppercase;font-size:25px;line-height:1.12;letter-spacing:.03em">{lst}</div>')
    return _sq2(inner, SQ_BANDS[3])


D.cover_square, D.preview_square_1, D.preview_square_2, D.preview_square_3 = cover2, preview2_1, preview2_2, preview2_3


if __name__ == "__main__":
    if "--check" not in sys.argv:
        write_upload()
        D.deck_art = deck_art_transparent
    D.main(sys.modules[__name__])
