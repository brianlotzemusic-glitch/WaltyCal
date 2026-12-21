#!/usr/bin/env python3
"""BandLab project kit: Film Scoring in BandLab, music for a short silent scene (TpT 161): the teacher resource, the intro deck and the listing files.

    python3 gen.py            build everything into this folder (also writes UPLOAD.md)
    python3 gen.py --lowres   same, but square images at scale 1 and small page shots (self-check only; --check rejects it)
    python3 gen.py --check    verify content and layout: the scene card (seven segments, bars add up to 24, start and end seconds at 120 BPM, 2 s a bar, 48 s in all), the six hit points
                              (seconds to bar and beat, exact fractions, a float method and hand-typed values; every hit lands on a beat at 120 BPM), the tempo table (beat, bar, bars in 48 s and how many hit points land
                              on a beat at four tempos), the dialogue window (bars 20 and 21, 38 to 42 s), the example layer plan (counts per segment, silence, the dialogue window has the fewest layers, the climax the most),
                              the motif, the drawings recounted from the data, 'Step N' references, page references computed from the plan, class badges, drawings rendered alone on a transparent ground
                              (no ink within 4 px of the edge), the hero art, files, fonts, fit and overlap, dead space, footer gap, black-box padding, cover and preview edges, banned strings, tpt.json and UPLOAD.md

An ORIGINAL Hudson Beat project (dmp2.ORIGINAL = True), a port of the idea of 017 (music for visual media: spotting, hit points, mood, sync, a mix that leaves room for dialogue) for the free, web-based BandLab Studio.
Students score an invented 48-second silent scene, "The Package", given as a printed scene card (shots, times, hit points and one line of dialogue). They spot it, turn hit-point times into bars and beats,
plan cues and a layer plan with one motif, build the music from BandLab's loops and instruments, place the hit points, leave a dialogue window, mix, export a mixdown, present and reflect. BandLab's public pages do not
document a picture track, so the kit never needs one: a teacher may supply a short silent clip that is theirs or public domain and use the same sheets. No audio or video ships. The hero is the pre-made clapperboard
and headphones art (art/hero.png, unchanged). The shared builder is forked here as dmp2.py (the shared copy in ../_dmp2_common is untouched) so the kit can name another program and list grades 8-12.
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
SLUG = "film-scoring-bandlab-project"
TITLE = "Film Scoring"
ACCENT = "#475569"          # this product's single accent: cool slate (not used by the 12 latest covers, nor by 138 teal or 142 orange)
ACC_LIGHT = "#E2E8F0"
PRICE = "8.00"
CLASSES = 4
GRADES_TEXT = "8–12"
GRADES_OK = True            # dmp2.py (forked here) accepts this kit's grade list
GRADE_SLUGS = ["9th-grade", "10th-grade", "11th-grade", "12th-grade"]     # TpT takes at most four grades; the listing text says 8-12
TAGS = ["Project-based Learning", "Projects", "Unit Plans", "Career and Technical Education", "Activities", "Printables"]     # exact entries of tpt/TAG-OPTIONS.json, none a heading
SUBJECTS = ["Music", "Music Composition", "Computer Science - Technology"]     # all in SUBJECT-OPTIONS.json, none a heading
ANSWER_KEY = None
LISTING_TITLE = "BandLab Film Scoring Project | Music for Video, Hit Points, Mix | Gr 8-12"
DESC_START = "BandLab film scoring project for middle and high school music technology:"
DESC_MUST = ["48-second", "120 BPM", "24 bars", "hit point", "dialogue", "spotting", "motif", "free", "no audio", "no video"]
ZIP_DIR = "Film Scoring in BandLab - Hudson Beat"
ZIP_DATE = (2026, 12, 21, 12, 0, 0)
TYPE = "Original Project"
PROJ_LINE = "Music Technology | <i>Score a 48-second silent scene: spot it, find the hit points, build the music and leave room for the dialogue</i> | 4 class periods"
DECK_STRAP = "A film scoring project"
REFLECT_ROW = "Presentation &amp; Reflection"
TRADEMARK = ("BandLab is a trademark of its owner, named only to describe compatibility; this resource is not affiliated with or endorsed by BandLab. "
             "It contains no BandLab logos, screenshots or content.")
REF_NOTE = ("Written from BandLab’s public help pages and blog. BandLab changes its Studio from time to time and the web and phone apps differ, so check each step in your own Studio before you teach it. "
            "BandLab is named only to describe what the project needs; this resource is not affiliated with or endorsed by BandLab, and it shows no BandLab logo or screenshot.")
# split so this file never contains them (the --check scan reads every file in this folder)
BANNED_EXTRA = ["Rud" + "olph", "Fro" + "sty", "Gri" + "nch", "Santa Claus " + "Is", "Jingle Bell " + "Rock", "Feliz " + "Navidad",
                "Mari" + "ah Carey", "Spoti" + "fy", "You" + "Tube", "Nin" + "tendo", "Ro" + "land", "Ab" + "leton", "FL " + "Studio", "Sound" + "Cloud", "Tik" + "Tok",
                "Pro " + "Tools", "Chat" + "GPT", "Ale" + "xa", "Si" + "ri", "Garage" + "Band", "Logic" + " Pro", "Apple" + " Loops", "Billie" + " Jean", "Michael" + " Jackson",
                "Beat" + "les", "Dis" + "ney", "Bill" + "board", "Ben" + "sound", "Sound" + "trap", "Chrome" + "book", "Google" + " Drive", "Can" + "va", "Wik" + "ipedia",
                "Star " + "Wars", "Hans " + "Zimmer", "John " + "Williams", "Harry " + "Potter", "Pix" + "ar", "Mar" + "vel", "Ja" + "ws", "Lord of the " + "Rings", "Vi" + "meo", "Net" + "flix",
                "Imperial " + "March", "Pad" + "let", "Hit" + "chcock", "Psy" + "cho", "Spiel" + "berg", "Nol" + "an", "Taran" + "tino", "Da" + "vinci", "Premi" + "ere", "iMo" + "vie", "Final " + "Cut"]

# ================================================================ page plan (cover, teacher pages 2-9, student pages 10-21, terms 22)
PLAN = ["cover", "howto", "overview", "setup", "pacing", "tn1", "tn2", "logicref", "example",
        "scene", "spot", "hits", "plan", "build", "proj1", "proj2", "proj3", "rubric", "vocab", "present", "reflect", "terms"]


def pg(k):
    return PLAN.index(k) + 1


# ================================================================ the music (every number is verified in --check)
F = Fraction
BPM = 120                                   # the project's tempo
BEATS_BAR = 4
TOTAL_BARS = 24
TEMPOS = (90, 100, 120, 140)                # the tempo table's rows
# the scene card's segments: (name, letter, bars); the scene, the drawings and the worked example use them
FORM = [("Dawn", "A", 4), ("The Ride", "B", 6), ("The Horn", "C", 4), ("Stillness", "D", 2), ("The Door", "E", 3), ("Dialogue", "F", 2), ("Sunrise", "G", 3)]
SECTIONS = []
_b = 1
for _nm, _lt, _n in FORM:
    SECTIONS.append((_nm, _lt, _b, _b + _n - 1, _n))
    _b += _n
# the six hit points on the scene card: (number, seconds, what happens); the times were chosen so each lands on a beat at 120 BPM
HITS = [(1, 8, "The courier turns onto Main Street"), (2, 21, "The package slips off the bike"), (3, 24, "A truck horn blares"),
        (4, 28, "Tires stop; everything goes still"), (5, 38, "The shopkeeper speaks"), (6, 46, "The sun clears the roofs")]
DIALOGUE = (38, 42)                         # seconds: the shopkeeper’s line and the courier’s answer (bars 20 and 21)
TRACKS = [("P", "PAD"), ("R", "PULSE"), ("M", "MOTIF"), ("H", "HITS")]
# the worked example's layer plan: which layers play in each segment (D is silent; the dialogue window F has one soft layer)
EX_LAYERS = ["P", "PRM", "PRMH", "", "PM", "P", "PRMH"]
LETTER_NAME = {lt: nm for nm, lt, _ in FORM}
MOTIF = ["C", "D", "E", "G"]                # the courier’s motif: one note per beat, one bar
MOTIF_TENSE = ["C", "D", "E flat", "G"]         # the same motif with the third lowered, for the tense cue
TINT = "#A9B4C2"           # a light tint of the accent
GREY = "#D9D9D9"           # quiet blocks


def spb_at(bpm):
    return F(60, bpm)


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
    """Seconds from the start to the start of bar b (b may be 25: the end of bar 24); every bar lasts 240 / 120 = 2 s."""
    return (b - 1) * bar_len(BPM)


def piece_len():
    return bar_start(TOTAL_BARS + 1)


def beats_total():
    return TOTAL_BARS * BEATS_BAR


def layers_of(i):
    return len(EX_LAYERS[i])


def hit_pos(t, bpm=BPM):
    """A time in seconds as (bar, beat, beats after the start): bar = whole bars + 1; beat = the remaining beats + 1; exact fractions."""
    nb = F(t) / spb_at(bpm)
    whole = math.floor(nb)
    return whole // BEATS_BAR + 1, (nb - (whole // BEATS_BAR) * BEATS_BAR) + 1, nb


def on_beat(t, bpm):
    return (F(t) / spb_at(bpm)).denominator == 1


def hits_on_beat(bpm):
    return sum(1 for _, t, _ in HITS if on_beat(t, bpm))


def hit_bb(t):
    b, bt, _ = hit_pos(t)
    return f"{b}", fmt(bt)


# ================================================================ the project text (original; students read these pages)
OVERVIEW = ("Score a short silent scene in BandLab. Students read a printed scene card for an invented 48-second scene, “The Package”, and spot it: where the music starts, where it stops and what mood each part needs. "
            "They turn six hit-point times into bars and beats at 120 BPM, plan cues and a layer plan around one motif, build the music from BandLab’s loops and instruments, place the hit points, "
            "leave a quiet window for the dialogue, mix, export a mixdown, present it and reflect. Nobody needs to read notation.")
GOALS = ["Spot a scene: decide where music starts and stops and what mood each part needs",
         "Turn seconds into a bar and a beat: at 120 BPM a bar lasts 2 seconds, so 48 seconds is 24 bars",
         "Plan cues and layers so the music builds, stops, stays out of the way and resolves on the picture",
         "Build, place and mix the score, leave room for the dialogue, and explain your choices"]
VOCAB = [("Score", "Music written for a film, show or game; also, to write music to fit a picture"),
         ("Spotting", "Watching a scene and deciding where music starts, stops and what it does"),
         ("Cue", "One piece of the score, from where it starts to where it stops"),
         ("Hit point", "A moment on screen where the music lines up with the picture"),
         ("Sync", "Placing music so its events land on the picture’s moments"),
         ("Mood", "The feeling the music gives a scene: calm, hopeful, tense, joyful"),
         ("Motif", "A short tune, here four notes, that returns in new moods"),
         ("Dialogue-safe", "A mix that leaves room for speech: fewer, quieter layers")]
REQS = ["Read the scene card and spot it: music in and out, and a mood for each part (pages @SCENE and @SPOT)",
        "Work out each hit point’s bar and beat at 120 BPM (page @HITS)",
        "Plan at least six cues that add up to 24 bars, with a silent gap, a motif that returns three times and the fewest layers in the dialogue window (page @PLAN)",
        "Build the music in BandLab, with a sound for every hit point (page @BUILD)",
        "Place each hit point on its bar and beat and keep the dialogue window quiet (page @BUILD)",
        "Mix so every layer can be heard, and export a mixdown of 24 bars, about 48 seconds (page @BUILD)",
        "Present your score, give feedback and complete the reflection (pages @PRESENT and @REFLECT)"]
FILE_NAME = "“Your Name – Film Scoring”"
STEP_NAMES = ["Spot the scene", "Map time to bars", "Plan your cues", "Build your sounds", "Place and sync", "Mix and export", "Present &amp; get feedback"]
STEPS = ["<b>Spot the scene</b> — Read the scene card, then spot it: where music comes in and out, and each part’s mood (pages @SCENE and @SPOT)",
         "<b>Map time to bars</b> — At 120 BPM a bar lasts 2 seconds; turn each hit point’s time into a bar and a beat (page @HITS)",
         "<b>Plan your cues</b> — List your cues (they must total 24 bars), choose the layers in each and write your motif (page @PLAN)",
         "<b>Build your sounds</b> — In BandLab, set 120 BPM, add loops from the loop library and play or draw your motif (page @BUILD)",
         "<b>Place and sync</b> — Put each layer where your plan says, give every hit point a sound on its bar and beat, and leave the silence and the dialogue window (page @BUILD)",
         "<b>Mix and export</b> — Set volume and pan so every layer is heard and the dialogue window stays quiet, then export a mixdown of 24 bars (page @BUILD)",
         "<b>Present &amp; get feedback</b> — Write three questions for classmates. Play your score, point out each hit point, "
         "and answer at least 2 of each classmate’s questions. Then reflect (page @REFLECT)."]
TIPS = ["Watch the scene card with the sound off and say each moment out loud: if you can name it, you can score it.",
        "Silence is a choice. A gap before a big moment makes the moment bigger.",
        "Under speech, take layers away before you turn anything down.",
        "Rehearse one cue at a time with the Cycle bar, and ask a partner to read the dialogue line aloud over it."]
CHECK = ["Exported mixdown of your 24 bars, about 48 seconds long",
         "Your BandLab project saved in your account",
         f"Files named correctly: {FILE_NAME}",
         "Spotting, hit points and cue plan done on pages @SPOT, @HITS and @PLAN",
         "Rubric self-score done (page @RUBRIC)",
         "I can say what my score does at the horn and under the dialogue"]
RUBRIC_NOTE = "Each category is scored 1–5. Score yourself first; the final grade is the average of your score and your teacher’s."
LEVELS = [1, 2, 3, 4, 5]
RUBRIC = [
    ("Spotting & Mood", ["No spotting or cue plan", "Some parts have a mood, or the cues do not add up to 24 bars",
                         "A cue and a mood for every part of the scene, and the cues add up to 24 bars",
                         "Moods fit the picture and change where the story changes", "Moods fit and you can say why each cue starts and stops where it does"]),
    ("Sync & Hit Points", ["No hit point is placed", "Some hit points are placed, but several miss their bar or beat",
                           "All six hit points are placed on the bar and beat from the hit-point page",
                           "Correct, and each hit point is given a sound that fits what happens", "Correct and checked: you can give any hit point’s bar, beat and second from memory"]),
    ("Motif & Layers", ["No motif", "A motif, but it returns fewer than three times or sounds the same each time",
                        "The motif returns at least three times and the layers change from cue to cue",
                        "The motif changes with the mood, and the layers build into the climax", "The motif, the layers and the silence work together as one clear story"]),
    ("Mix & Dialogue Room", ["Nothing can be heard clearly", "Some layers are too loud or too quiet, or the dialogue window is as busy as the rest",
                             "Every layer can be heard, and the dialogue window has the fewest layers and is quiet",
                             "Clear levels, and a reader’s line can be heard over the music from start to end", "A balanced mix; a line read over it is clear and the music still helps the moment"]),
    ("Presentation & Reflection", ["Presentation or reflection missing", "A short presentation, or a thin reflection", "A presentation that points out each hit point, and a completed reflection",
                                   "A clear presentation, specific answers to classmates and a thoughtful reflection", "A confident presentation, thoughtful answers and an insightful reflection"]),
]
RUBRIC_TOTAL = 25
RUBRIC_SHORT = ["A mood and a cue for every part",
                "All six hit points on their bar and beat",
                "A motif that returns and changes",
                "Every layer heard, room for the dialogue",
                "A clear talk and an insightful reflection"]
RUBRIC_SLIDE_LINE = "Scored 1–5 · final grade = average of your score and mine, out of 25"
RUBRIC_ROW_PITCH = 0.86
RUBRIC_LINE_Y = 6.3

# ================================================================ teacher notes
VIDEO_NOTE = ("BandLab’s public help pages list video among the file types its Studio can import, but they do not describe a picture track to score against, so this kit never needs one: "
              "students score the printed scene card, working from seconds and bars, and play their mixdown while you read the scene aloud. "
              "If your version lets you add a video to a project, you may use it; if you would rather use a moving picture, give students a short silent clip that is yours to share "
              "(your own footage, or public-domain or Creative Commons Zero material), play it in a separate player beside the Studio, and have them fill in the same sheets for it.")
VIDEO_SHORT = ("BandLab’s public help does not describe a picture track, so the project never needs one: students score a printed scene card read aloud. "
               "If you prefer a moving picture, use a short silent clip that is yours to share; the setup page says how.")
TN_REINFORCES = ("Teaches music for visual media by making it audible and buildable. Students spot a scene, turn picture times into bars and beats, plan cues around a motif, place hit points, "
                 "make room for dialogue, and mix and export a 48-second score in BandLab.")
STRUGGLES = ["The music ignores the story: ask what happens at each hit point and what the music does there; use the spotting notes on page @SPOT and the scene card on page @SCENE.",
             "The hit points land late or early: work the bar and beat out together on page @HITS; at 120 BPM bar b starts at (b − 1) × 2 seconds, so 21 seconds is bar 11, beat 3.",
             "The dialogue is hard to hear: take layers away before turning anything down, keep the motif out of the window, and have a partner read the line over the music (page @BUILD).",
             "The export is the wrong length or has silence at the end: keep everything inside bars 1 to 24 and check the file against 48 seconds (page @BUILD)."]
VAR_EASY = ("Give students the example plan’s cue times from page " + str(pg("example")) + " and have them build and place only four hit points (2, 3, 4 and 6). "
            "If time is short, score the first 16 bars, 32 seconds, which ends with the stillness, and skip the dialogue window.")
VAR_HARD = ("Ask for a second version of the scene with a different mood, for example a comedy in which the horn is a joke, and a plan that explains what changes; "
            "or have students add volume automation for the dialogue dip and a fade at the end if their version has it (page " + str(pg("build")) + ").")
RESOURCES = [("Scene and spot pages (pages @SCENE and @SPOT)",
              "The scene card with its seven segments, six hit points and one line of dialogue, and a spotting sheet to mark music in and out and the mood of each part."),
             ("Hit-point page (page @HITS)",
              "Seconds per beat and per bar, how to turn a time into a bar and a beat, the scene’s six hit points at 120 BPM, and which tempos put them on a beat."),
             ("Plan page (page @PLAN)",
              "A blank cue and layer plan with the rules to check: 24 bars, a silent gap, a motif that returns, the fewest layers in the dialogue window."),
             ("Build page (page @BUILD)",
              "A blank 24-bar strip to mark hit points on, the build, place, mix and export steps in BandLab, and checklists."),
             ("BandLab quick reference and worked example (pages @LOGICREF and @EXAMPLE)",
              "Where to find each tool, hedged where versions differ, and an invented plan with its layer map, cue times and hit points.")]
TN_NOTE = ("A good opening: read the scene card aloud with no music and stop at each hit point. Ask what the audience should feel, and what they should not hear while the shopkeeper speaks. "
           "This resource includes no film clip, recording or song and names none.")
GRADING = ["The rubric: five categories, each scored 1–5, /25 (page @RUBRIC). Students score themselves first; the final grade is the "
           "average of their score and yours.",
           "Spotting & Mood (rubric row 1): compare the cue plan on page @PLAN with the scene card; every part has a cue and a mood and the cues add up to 24 bars.",
           "Sync & Hit Points (rubric row 2): play the mixdown while you read the scene aloud, and check the six hit points against the table on page @HITS.",
           "Motif & Layers (rubric row 3): listen for the motif at least three times in different moods, and compare the layers with the plan (page @PLAN).",
           "Mix & Dialogue Room (rubric row 4): read the dialogue line over the mixdown at 38 seconds and listen for clear levels and no crunch (page @BUILD).",
           "Presentation & Reflection (rubric row 5): the talk, the feedback questions and the Reflection page are the evidence (pages @PRESENT and @REFLECT)."]

SONG_NOTE = ("No audio, video, film clip, recording, lyrics, notation, loops, instruments, presets or BandLab project files are included, and no film, show, game or existing score is reproduced or named. "
             "The scene is an invented story told on paper; students make every sound in BandLab themselves. "
             "The scene card, the hit points, the dialogue lines, the motif and the worked example are original to this kit.")
VOICE_NOTE = ("Every scene, cue and plan in this kit is original and described by its features (what happens, when, and which layers play). Students use only the sounds and loops that BandLab provides, "
              "and they write their own music. They do not copy a film score, and no film or score is named in this kit.")
CREDITS = ["The scene card, hit points, dialogue lines, motif, planning pages, layer plan, checklists and worked example: original work, Hudson Beat. The numbers are computed in code and checked. "
           "No video, recording, notation of an existing score, loop, instrument, preset or BandLab project is included.",
           "The cover drawing is made in code and the pre-made art on the cover and deck is original to Hudson Beat. No audio, video, album art, screenshots, logos, presets or templates from other sources are included. No student work is included."]
LOGIC_INTRO = ("Where to find the tools this project uses in BandLab’s Studio. Demonstrate what your class needs on Classes 1 and 2 and then let students work. "
               "Names come from BandLab’s public help pages and blog; labels move between versions and between the web and the phone app, so check yours.")
LOGIC_REF = [("Open the Studio", "BandLab’s Studio runs in a web browser, so nothing is installed. Students usually sign in to a BandLab account (check what your school allows), then start a new project. "
              "Headphones are best. Some features can need a paid Membership on some accounts, so try each step with a student account."),
             ("Tempo and time signature", "Open the project’s tempo and metronome settings, if your version has them (on the web, the arrow beside the Metronome icon in the transport bar; on a phone, the Studio’s Settings icon), "
              "and enter 120 BPM. BandLab’s help also lists a Time Signature setting beside Key: set it to 4/4, if your version has it. BandLab may limit the tempo range, so check that your version accepts 120 BPM. "
              "This project keeps one tempo all the way through."),
             ("Add loops", "BandLab has a library of loops (called BandLab Sounds, with Loop Packs, in its help pages). In a project, open the loop library, if your version has it (for example BandLab Sounds or Browse Loops; the button’s name and place vary by version), "
              "and browse the Loop Packs, then add the loop you want; on the web you can also drag a loop from the library into the Studio. Loops usually follow your project’s tempo. Pick a soft pad, a pulse and a few short hits."),
             ("Play your motif", "Choose Add Track, then Virtual Instruments, and pick an instrument. Play the on-screen keyboard or a connected MIDI keyboard and record, or open the recorded region in the MIDI editor and draw the four notes on the grid. "
              "Its grid follows the project’s time signature. A Drum Machine track also works for pulses and hits, if your account has it. Tell students which instruments your accounts can use."),
             ("Name your tracks", "Use the three-dot menu beside each track in the track list (or in Mix View on a phone) and choose Rename, if your version has it. Names such as Pad, Pulse, Motif and Hits make the plan easy to follow."),
             ("Place regions on a bar and beat", "Drag a region so its left edge sits on the bar and beat from the hit-point page (page " + str(pg("hits")) + "), using the ruler; Snap to Grid, if your version has it (the G key on the web), keeps it on a beat. "
              "Copy and paste a region (Ctrl or Cmd with C and V on the web), or drag the Loop control at the top right of a region, if your version has it. To rehearse one cue, drag the Cycle bar on the ruler over it and turn Cycle on (the C key on the web)."),
             ("Slice, trim and label", "Move the playhead to the bar where a region should stop, right-click the region and choose Slice (on the web the S key does the same), if your version has it; on a phone tap the region and choose Slice. "
              "To name a region, right-click it and choose Rename Region, or click its name (BandLab’s web Studio only): name each hit-point region, for example “HP3 horn”. "
              "BandLab’s help does not describe markers, so this kit labels hit points by naming regions and on the printed strip."),
             ("Volume, pan and automation", "Each track has a volume fader and a pan knob: in the track header or in Mix View, depending on your version. Drag volume down before up. "
              "To lower the music under the dialogue, take layers away first. Volume automation is optional: the Automation button above the track headers, or the A key on the web, then Volume and breakpoints on the line, if your version has it. "
              "A region’s fade handles, if your version has them, can end a cue gently."),
             ("Save and export a mixdown", "Check the project has saved to your BandLab account before closing the tab. For an audio file, use the project menu at the top left of the Studio, then Download, then Mixdown As, and pick a format from the list "
              "(the formats vary, so tell students which one to choose). Keep everything within bars 1 to 24 and check the length of the file you get.")]
PRESENT_CHECK = [f"Files named {FILE_NAME}; the exported mixdown handed in",
                 "Reflection page done (page @REFLECT)", "Three questions for classmates written",
                 "Rubric self-score done (page @RUBRIC)"]
VOCAB_PROMPT = "Where it shows up in my score:"
TN1_EXTRA = (
    '<div class="box acc-b" style="margin-top:4pt"><span class="k">Where this kit helps with each struggle</span><ul style="margin:0">'
    '<li style="font-size:12.4pt;margin-bottom:4pt">Music that ignores the story: the spot page (page @SPOT) asks for a mood and a job for every part.</li>'
    '<li style="font-size:12.4pt;margin-bottom:4pt">Hit points in the wrong place: the hit-point page (page @HITS) gives every bar and beat.</li>'
    '<li style="font-size:12.4pt;margin-bottom:4pt">Dialogue hard to hear: the plan page (page @PLAN) has a rule for the dialogue window.</li>'
    '<li style="font-size:12.4pt;margin-bottom:0">The wrong length: the build page (page @BUILD) has the export checklist.</li></ul></div>')
TN1_SIZE = 12.6
PROJ_SIZE = 11.9
VOCAB_GAP = 5
LOGIC_SIZE = 8.3
PROJ1_EXTRA = ""
RUBRIC_EXTRA = ""

# ================================================================ the worked example: an invented plan
EX_WEAK = "I will make a big, loud, exciting song for the whole scene with lots of layers, and I will put a famous movie theme in it so everyone knows it is a film."
EX_STRONG = ("My score is at 120 BPM, so a beat is 0.5 seconds and a bar is 2 seconds, and the 48-second scene is 24 bars. I spotted seven cues. Dawn is bars 1 to 4 with a soft pad. The Ride starts at bar 5, 8 seconds, "
             "when the courier turns the corner, and the motif C D E G arrives with a pulse. At bar 11, beat 3, 21 seconds, a hit on the package, and at bar 13, 24 seconds, a big hit on the horn. "
             "At bar 15, 28 seconds, the music stops for two bars. The Door brings back the pad and a soft motif. In the dialogue window, bars 20 and 21, 38 to 42 seconds, only the pad plays, quietly, so every word can be heard. "
             "Sunrise brings every layer back at bar 22, and a last hit lands at bar 24, 46 seconds, as the sun clears the roofs.")
EX_QUESTIONS = ["Could you hear the horn hit land on the picture?",
                "Could you hear every word of the dialogue?",
                "Did the ending feel finished?"]
EX_NOTE = ("the pad never stops except in the silence, so the score holds together, and the dialogue window has the fewest layers, so a listener hears every word while the music still carries the mood")

# ================================================================ drawings (all in code except the hero; labels logged for the fit check)
GL = 170                   # width of the row-label column in the maps
BLOCK_FILL = {"A": GREY, "B": TINT, "C": ACCENT, "D": "#fff", "E": TINT, "F": GREY, "G": "#000"}
BLOCK_INK = {"A": "#000", "B": "#000", "C": "#fff", "D": "#000", "E": "#000", "F": "#000", "G": "#fff"}


def scene_body(W=1600, name="scene"):
    """The scene card map: seven segment blocks (letter and bars), the 24 bars numbered, the six hit points as numbered markers on their bar and beat, the dialogue window, and the seconds of every segment start."""
    out = []
    gw = W - GL - 12
    bw = gw / TOTAL_BARS
    y0, y1, y2, y3 = 6, 74, 172, 232
    # hit-point markers above the blocks: a stem down to the bar row at the hit's exact place
    for hn, t, _ in HITS:
        b, bt, nb = hit_pos(t)
        x = GL + float(nb) / BEATS_BAR * bw
        out.append(f'<line class="hl" x1="{x:.1f}" y1="{y0 + 40}" x2="{x:.1f}" y2="{y2 + 44}" stroke="#000" stroke-width="3" stroke-dasharray="7 5"/>')
        out.append(f'<circle class="hp" cx="{x:.1f}" cy="{y0 + 22}" r="22" fill="#fff" stroke="#000" stroke-width="3.5"/>')
        out.append(D.t_(x, y0 + 32, str(hn), 28, 700))
    dx0 = GL + DIALOGUE[0] / 2 * bw
    dx1 = GL + DIALOGUE[1] / 2 * bw
    for nm, lt, a, z, n in SECTIONS:
        x = GL + (a - 1) * bw
        w = n * bw
        out.append(f'<rect class="sec" x="{x + 2:.1f}" y="{y1}" width="{w - 4:.1f}" height="84" rx="10" fill="{BLOCK_FILL[lt]}" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(x + w / 2, y1 + 44, lt, 44, 700, fill_=BLOCK_INK[lt]))
        out.append(D.t_(x + w / 2, y1 + 72, str(n), 26, 600, "Source Sans 3", fill_=BLOCK_INK[lt]))
        D.lab(name + " blocks", lt, 44, w - 24)
    for b in range(1, TOTAL_BARS + 1):
        x = GL + (b - 1) * bw
        out.append(f'<rect class="bar" x="{x:.1f}" y="{y2}" width="{bw:.1f}" height="44" fill="{"#EDEDED" if ((b - 1) // 2) % 2 == 0 else "#fff"}" stroke="#000" stroke-width="{3 if b in (s[2] for s in SECTIONS) else .9}"/>')
        out.append(D.t_(x + bw / 2, y2 + 31, str(b), 22, 700))
    out.append(f'<rect x="{GL}" y="{y2}" width="{gw:.1f}" height="44" fill="none" stroke="#000" stroke-width="4"/>')
    out.append(f'<rect class="dlg" x="{dx0:.1f}" y="{y3 - 6}" width="{dx1 - dx0:.1f}" height="14" rx="6" fill="{ACCENT}" stroke="#000" stroke-width="2.5"/>')
    for lbl, yy in (("SHOT", y1 + 52), ("BAR", y2 + 31), ("TIME", y3 + 52), ("HIT", y0 + 32)):
        out.append(D.t_(GL - 16, yy, lbl, 28, 700, anchor="end"))
        D.lab(name + " lanes", "SHOT", 28, GL - 24)
    marks = [s[2] for s in SECTIONS] + [TOTAL_BARS + 1]
    for k, b in enumerate(marks):
        x = GL + (b - 1) * bw
        anchor = "start" if k == 0 else ("end" if k == len(marks) - 1 else "middle")
        s = f"{fmt(bar_start(b))} s"
        out.append(f'<line x1="{x:.1f}" y1="{y2 + 44}" x2="{x:.1f}" y2="{y3 + 20}" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(x, y3 + 52, s, 26, 700, anchor=anchor))
    cap = "Numbered circles are the hit points. The bar under the line is the dialogue window, 38 to 42 s. 24 bars × 2 s = 48 s at 120 BPM"
    out.append(D.t_(GL + gw / 2, y3 + 100, cap, 24, 600, "Source Sans 3"))
    D.lab(name + " cap", cap, 24, gw)
    return padded("".join(out), W, y3 + 112, 14)


def layers_body(W=1600, name="layers"):
    """The worked example's layer map: four layer rows over the 24 bars, the segment letters above and the layer count of each segment below."""
    out = []
    gw = W - GL - 12
    bw = gw / TOTAL_BARS
    rh = 54
    top = 70
    for nm, lt, a, z, n in SECTIONS:
        x = GL + (a - 1) * bw
        w = n * bw
        out.append(f'<rect x="{x + 2:.1f}" y="6" width="{w - 4:.1f}" height="50" rx="8" fill="{BLOCK_FILL[lt]}" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(x + w / 2, 42, lt, 36, 700, fill_=BLOCK_INK[lt]))
    for r, (tk, tn) in enumerate(TRACKS):
        yy = top + r * rh
        out.append(D.t_(GL - 16, yy + rh * 0.66, tn, 26, 700, anchor="end"))
        D.lab(name + " lanes", "MOTIF", 26, GL - 24)
        for b in range(TOTAL_BARS):
            x = GL + b * bw
            out.append(f'<rect x="{x:.1f}" y="{yy}" width="{bw:.1f}" height="{rh}" fill="{"#EDEDED" if (b // 2) % 2 == 0 else "#fff"}" stroke="#000" stroke-width=".9"/>')
        for i, (nm, lt, a, z, n) in enumerate(SECTIONS):
            if tk in EX_LAYERS[i]:
                x = GL + (a - 1) * bw
                out.append(f'<rect class="lay" x="{x + 3:.1f}" y="{yy + 7}" width="{n * bw - 6:.1f}" height="{rh - 14}" rx="8" fill="{ACCENT if tk == "M" else (TINT if tk == "R" else ("#555" if tk == "P" else "#000"))}" stroke="#000" stroke-width="3"/>')
    yb = top + 4 * rh
    out.append(f'<rect x="{GL}" y="{top}" width="{gw:.1f}" height="{4 * rh}" fill="none" stroke="#000" stroke-width="4"/>')
    out.append(D.t_(GL - 16, yb + 34, "LAYERS", 26, 700, anchor="end"))
    for i, (nm, lt, a, z, n) in enumerate(SECTIONS):
        x = GL + (a - 1) * bw + n * bw / 2
        out.append(D.t_(x, yb + 38, str(layers_of(i)), 34, 700))
    cap = "Layers playing in each segment: " + ", ".join(str(layers_of(i)) for i in range(len(SECTIONS))) + ". The dialogue window has one soft layer"
    out.append(D.t_(GL + gw / 2, yb + 92, cap, 26, 600, "Source Sans 3"))
    D.lab(name + " cap", cap, 26, gw)
    return padded("".join(out), W, yb + 106, 14)


HX, HY, HW, HH = 89, 346, 1228, 690          # the hero art's drawn area (its bounding box 129..1277 x 386..996 plus 40 clear on every side)


def hero_body():
    """The pre-made art (art/hero.png, unchanged). The viewBox is the drawn area of the 1400 x 1400 file plus 40 units of clear padding on every side, which --check proves from the file."""
    return (f'<image href="../art/hero.png" x="{-HX}" y="{-HY}" width="1400" height="1400"/>', HW, HH)


DRAWINGS = {"hero": hero_body, "scene": lambda: scene_body(1600, "scene deck"), "layers": lambda: layers_body(1600, "layers deck")}
DRAWING_PX = {"hero": 1340, "scene": 2000, "layers": 2000}
SIDE = {"scene": ["24 bars at 120 BPM last 48 seconds", "The horn hit lands at bar 13, 24 seconds"],
        "layers": ["Dialogue window: 1 layer. Climax: 4", "The pad plays except in the silence"]}
# extra drawings used on pages only, rendered alone on a transparent ground by --check as well
PAGE_DRAWINGS = {"scene-page": lambda: scene_body(1600, "scene page"), "ex-page": lambda: layers_body(1600, "ex page")}


def label_extras():
    for k, fn in PAGE_DRAWINGS.items():
        fn()


def fig(drawing, pct=100, mb=3):
    """A drawing at pct percent of the page width, centred."""
    return f'<div style="width:{pct}%;margin:0 auto {mb}pt">{D.body_svg(drawing)}</div>'



# ================================================================ intro deck: (class, kind, title, body, speaker notes)
SLIDES = [
    (1, "title", "Film Scoring", "A scoring project in BandLab",
     "Class 1, the first minute. No audio and no video are included in this deck. Open with the idea: a film is half picture and half sound, and today you become the composer. "
     "Students will score a short invented scene on a printed card, working in BandLab, a music program that runs in a web browser. By the end each student has a 48-second score with hit points on their bars and beats, "
     "a quiet window for the dialogue, a mix and an exported mixdown, and plays it for the class. Nobody needs to read music. BandLab is named only to describe the program this project needs; check each step in your own Studio before class."),
    (1, "listen", "Sound off, then on", "Think, then share|Teacher: read the scene card aloud, with no music. Pause at each hit point.|"
     "What should the audience feel here?|Where would you want silence?|Where must the words be clear?",
     f"Before class, read the scene card on page {pg('scene')} aloud once, slowly, without any music; pause at each of the six hit points. No picture or recording is included. "
     "Ask the three questions and write students’ words on the board: scared, relieved, a big bang at the horn, quiet when the shopkeeper talks. "
     "These are the first spotting notes; by the end of Class 1 each student writes them on the spot page."),
    (1, "bullets", "What is Film Scoring?", "Spot a scene: where music starts, stops and what it feels|Turn times into bars and beats|Plan cues and layers around one motif|Build, sync and mix it in BandLab",
     "The project in four lines. Every student spots the scene, works out the bar and beat of each hit point at 120 BPM, plans cues and layers with a four-note motif, "
     "builds the music from BandLab loops and instruments, places the hit points, leaves a quiet window for the dialogue, mixes, exports a mixdown and plays it for the class. "
     "No audio ships with this resource: students make every sound with BandLab's own loops and instruments."),
    (1, "days", "Four classes", "",
     "The shape of the project. Class 1: spot the scene and turn picture times into bars and beats. Class 2: plan the cues, the motif and the layers, then start building. "
     "Class 3: place the hit points, leave room for the dialogue, mix and export. Class 4: present, give feedback and reflect. The badge on this slide reads Classes 1 to 4 because it covers all four. "
     "With three periods, present in the last 15 minutes of Class 3; with two, see the pacing page. Hand out the scene and spot pages now."),
    (1, "bullets", "What a score does", "Sets the mood before anyone speaks|Lines up with the picture at hit points|Uses silence as well as sound|Stays out of the way of the dialogue",
     f"Class 1. Four jobs of a score. It tells the audience how to feel, before a word is said. It lines up with the picture at hit points, such as a door slam or a horn. "
     f"It uses silence, because a gap makes the next sound bigger. And it makes room for speech, so every word can be heard. Ask which of the four the class noticed when you read the scene card aloud. The scene page is page {pg('scene')}."),
    (1, "pic", "The scene card: The Package", "scene",
     f"Class 1. The scene is invented. It has seven segments: Dawn, the Ride, the Horn, Stillness, the Door, Dialogue and Sunrise, in 4, 6, 4, 2, 3, 2 and 3 bars. That adds up to 24 bars. At 120 BPM a bar lasts 2 seconds, so the segments start at "
     f"0, 8, 20, 28, 32, 38 and 42 seconds and the scene ends at 48 seconds. The numbered circles are the six hit points, at 8, 21, 24, 28, 38 and 46 seconds. The scene page is page {pg('scene')}."),
    (1, "bullets", "Time to bars and beats", "At 120 BPM a beat lasts 0.5 seconds|A bar of 4 beats lasts 2 seconds|24 bars last 48 seconds|21 seconds is bar 11, beat 3",
     f"Class 1. Beats per minute says how many beats fit in 60 seconds, so one beat lasts 60 divided by the BPM: 0.5 seconds at 120 BPM. A bar of four beats lasts 2 seconds, and 24 bars last 48 seconds. "
     f"To place a hit at 21 seconds: 21 divided by 0.5 is 42 beats; 42 beats is 10 whole bars and 2 beats, so it lands on bar 11, beat 3. Ask what 24 seconds is: 48 beats, bar 13, beat 1. The hit-point page is page {pg('hits')}."),
    (2, "steps", "Plan your cues", "List your cues in order, with their bars|Add the bar counts: they must total 24|Work out each start bar and start time|Choose the layers in every cue and write your motif|Check the rules at the bottom of the plan page",
     f"Class 2. Students fill in the plan page before they touch BandLab. The rules to check are: the cues add up to 24 bars, there is one silent gap, the motif returns at least three times, "
     f"the climax has the most layers, and the dialogue window has the fewest. A start time is the start bar minus 1, times 2 seconds. Walk the room and ask each student where their horn hit lands. The plan page is page {pg('plan')}."),
    (2, "pic", "The model layer map", "layers",
     f"Class 2. The layer map for the worked example. The pad plays everywhere except the silence. The Ride adds a pulse and the motif, the Horn adds the hits, the Stillness has none, the Door brings back the pad and a soft motif, "
     f"the dialogue window is the pad alone, and Sunrise brings every layer back. The layer counts are 1, 3, 4, 0, 2, 1 and 4. This is one invented plan; students make their own. The worked example is page {pg('example')}."),
    (2, "bullets", "One motif, many moods", "A motif is a short tune that returns|Same notes, new mood|Hopeful: calm, soft, higher|Tense: darker, shorter, lower",
     f"Class 2. A motif is a short tune that stands for a character or an idea. The model motif is four notes, one per beat, C D E G. It can return hopeful, as written and soft, and tense, with the E lowered to E flat, played low and short. "
     f"Students write their own four notes; any four will do if they use them at least three times and change the sound each time. The plan page is page {pg('plan')}."),
    (2, "steps", "Build in BandLab", "Set 120 BPM in the tempo settings, if your version has them|Add loops from the loop library: a pad, a pulse, a few hits|Play or draw your motif on a virtual instrument|Rename each track, if your version has it|Listen, then check the project is saved",
     f"Class 2. Demonstrate on the projector, using the names on BandLab's own help pages. The loop library is called BandLab Sounds, with Loop Packs; in a project, open the loop library, if your version has it (for example BandLab Sounds or Browse Loops; the button’s name and place vary by version), and on the web you can drag a loop in. "
     f"For the motif, choose Add Track, then Virtual Instruments, and play the on-screen keyboard or draw the notes in the MIDI editor. Tracks have a menu with Rename. Where your version differs, say what it does instead. The quick reference is page {pg('logicref')}."),
    (3, "steps", "Place the hit points", "Put each layer at the bar your plan says|Drag the hit’s region to its bar and beat|Rename each hit-point region, for example HP3 horn|Slice a region where a cue stops, to make the silence|Rehearse one cue at a time with the Cycle bar",
     f"Class 3. Demonstrate the placement. Drag the region so its left edge is on the bar and beat from the hit-point table; the Snap to Grid setting, if your version has it, keeps it on a beat. "
     f"To end a cue, put the playhead at its last bar, right-click the region and choose Slice (the S key on the web). Rename Region labels each hit point on the web Studio; BandLab's help does not describe markers. "
     f"On a phone, write the labels on the printed strip instead. The build page is page {pg('build')}."),
    (3, "bullets", "Make room for the dialogue", "Take layers away before you turn anything down|Keep the motif out of the dialogue window|A low, soft pad is enough|Have a partner read the line over your score",
     f"Class 3. A dialogue-safe mix leaves room for speech. The window is bars 20 and 21, 38 to 42 seconds. Take layers away first, because a full score turned down still crowds the voice; then keep what is left quiet, and keep the motif and any high, busy sound out. "
     f"Test it: a partner reads the line, You're early, then I hurried, over the music at 38 seconds. If a word is lost, take something away. The build page is page {pg('build')}."),
    (3, "bullets", "Mix and export", "Volume and pan: turn things down before up|The climax can be loud; the rest must not crunch|Export a mixdown of bars 1 to 24|Check the file is about 48 seconds",
     f"Class 3. Volume sets how loud each track is: turn the loud one down before turning the quiet one up, so there is room left. Pan moves a sound left or right. Listen on headphones. "
     f"The export is from the project menu at the top left of the Studio: Download, then Mixdown As, then a format from the list your version offers. A crunchy or crackly sound means something is too loud: turn it down and export again. The mix checks are on page {pg('build')}."),
    (3, "check", "What you turn in", "Exported mixdown, 24 bars, about 48 seconds|Your BandLab project saved in your account|Named: Your Name – Film Scoring|Spotting, hit points and cue plan done|Rubric self-score|Reflection page",
     "Class 3. The submission checklist, shortened to fit the slide. Show where students hand in the exported file. The file name is Your Name, then Film Scoring. Check the length before students export: "
     "the mixdown should run all 24 bars, which is 48 seconds at 120 BPM, and nothing should sit after bar 24."),
    (3, "rubric", "How it’s scored", "",
     "The rubric: five categories, each scored 1 to 5, for a total out of 25. Students score themselves first; the final grade is the average of their score and yours. "
     "The slide reads the 5 column of each category aloud. Hand out the rubric page so students can self-score before they present."),
    (4, "bullets", "Presentation day", "Play your score from the top|Point out each hit point as it lands|Say what the music does at the horn|Answer at least 2 of each classmate’s questions",
     "Class 4, presentations. Read the scene card aloud, a few words at each hit point, while the student plays the mixdown, so the class hears music and story together. Each student points out the hit points, says what the music does at the horn and under the dialogue, "
     "and answers questions. Students write three questions they want classmates to answer, and answer at least two of each classmate's. Keep each share to two or three minutes."),
    (4, "closer", "One last thing…", "Spot the scene.|Hit the points.|Make room for the words.|Say why you chose it.",
     "Close with a listening round: read the scene card over one student's score and ask the class where the horn landed and what they could not hear. Then return to the opening: the scene was silent, and now it has music. "
     "Ask a few students what they would change next. No audio or video is included in this resource; the music is the students' own."),
]
SL = {}
for _i, _s in enumerate(SLIDES, start=1):
    SL.setdefault(_s[0], [_i, _i])[1] = _i


def sl(c):
    return SL[c][0], SL[c][1]


PACING = [
    {"n": 1, "owner": "Spot the scene and turn picture times into bars and beats.",
     "do": f"Slides {sl(1)[0]}–{sl(1)[1]}: sound off then on, the project, what a score does, the scene card and time to bars and beats. Read the scene card aloud, then students spot it.",
     "slides": sl(1), "pages": ["scene", "spot", "hits", "proj1", "proj2", "proj3", "vocab"],
     "deck": "Sound off, then on · the scene card · bars and beats"},
    {"n": 2, "owner": "Plan the cues, the motif and the layers, then start building.",
     "do": f"Slides {sl(2)[0]}–{sl(2)[1]}: planning, the layer map, the motif and building in BandLab. Check each plan before students open BandLab.",
     "slides": sl(2), "pages": ["plan", "build", "proj2"], "deck": "Plan · layer map · motif · build"},
    {"n": 3, "owner": "Place the hit points, leave room for the dialogue, mix and export.",
     "do": f"Slides {sl(3)[0]}–{sl(3)[1]}: placing hit points, the dialogue window, mixing, what to turn in and the rubric. Students place, mix and export.",
     "slides": sl(3), "pages": ["build", "present", "rubric"], "deck": "Place · dialogue room · mix and export"},
    {"n": 4, "owner": "Present, give feedback and reflect.",
     "do": f"Slides {sl(4)[0]}–{sl(4)[1]}: presentation day and the wrap-up. Students play their scores while you read the scene aloud, and answer questions.",
     "slides": sl(4), "pages": ["present", "rubric"], "deck": "Presentations · reflection"},
]
PACING_EXTRA = (
    '<div class="cols" style="margin-top:4pt;gap:14pt"><div class="box acc-b"><span class="k">The one thing to do on Class 2</span>'
    '<p style="margin:0;font-size:11.4pt">Check every plan before students open BandLab: the cues add up to 24 bars, the dialogue window has the fewest layers, and each hit point has a sound. '
    'A good plan on paper saves most of Class 3.</p></div>'
    '<div class="box"><span class="k">With two, three or five periods</span><p style="margin:0;font-size:11.4pt"><b>Three:</b> do Classes 1 and 2 as written, place, mix and export in Class 3, and share in two-minute turns in the last 15 minutes. '
    '<b>Two:</b> Class 1 is spotting, bars and beats and the plan; Class 2 is building, the export and short shares. <b>Five:</b> add a period for a second version of the scene in a different mood.</p></div></div>')
PACING_SIZE = 11.8
TN2_SIZE = 9.6

SHOTS1 = [("pacing", "Pacing guide", "4 class periods, slide by slide"), ("scene", "The scene card", "seven segments, six hit points"), ("hits", "Bars and beats", "time to bar and beat"),
          ("build", "Build page", "24 bars, 48 seconds"), ("plan", "Plan your cues", "cues and layers"), ("spot", "Spot the scene", "mood and music in and out")]     # 120 dpi page shots: the cover mockup and thumbnails 2 and 3
SHOTS2 = [1, 6, 8, 12, 13, 16]
SHOTS3 = [("tn1", "Teacher notes"), ("example", "Worked example"), ("rubric", "Rubric"), ("plan", "Plan your cues"), ("build", "Build page"), ("spot", "Spot the scene")]     # 80 dpi page shots for thumbnail 4
PREVIEW_PICKS = ["pacing", "scene", "hits", "build"]

COVER_A = "A BandLab project for visual media"
COVER_C = "BandLab · hit points · 24 bars"
PDF_COVER = dict(a=24, b=56, c=17, art=6.0)
SQ_COVER = dict(a=30, b=140, c=24, art=500, gap=18)
SQ_B_LINES = ["Film", "Scoring"]
SQ_SUB = "4 class periods · 6 hit points · 24 bars"
SQ_HEADS = {1: ("Ready to teach Monday", 76, "Pacing, scene card, hit points and build pages and the /25 rubric in one PDF", 28),
            2: ("How it works", 80, "Three steps from a silent scene to a finished score", 28),
            3: ("Everything inside", 72, f"Teacher notes, rubric, worked example and a {len(SLIDES)}-slide deck", 28)}
SQ_BANDS = {1: "120 BPM <em>·</em> 24 bars <em>·</em> 48 seconds",
            2: "Spot <em>·</em> sync <em>·</em> mix",
            3: f"{len(PLAN)} pages <em>·</em> US Letter PDF <em>·</em> no audio or video included"}


CSS_CC = ("<style>table.cc td { text-align: center; padding: 2pt 3pt; font-size: 9.4pt; line-height: 1.15; } table.cc th { text-align: center; font-size: 9pt; } "
          "table.cc td.l { text-align: left; } table.cc tr.hi td { background: #e3eaf1; }</style>")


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
             ("Student pages", "scene", "reflect", "Scene card, spot, hit-point, plan and build pages, project sheet (3 pages), rubric, vocabulary, feedback planner, reflection page"),
             ("Intro deck (separate file)", None, None, f"{len(SLIDES)} slides, .pptx + PDF, speaker notes on every slide")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{('pages ' + str(D.IX(f)) + '–' + str(D.IX(l))) if f else 'deck'}</td>"
                  f"<td>{u}</td></tr>" for a, f, l, u in parts)
    inner = (f'<div class="cols"><div>'
             f'{D.H2("What this is", True)}'
             f'<p style="font-size:11.4pt;line-height:1.42">A {CLASSES}-class-period project on music for visual media for middle and high school music technology, written for BandLab’s Studio, which runs in a web browser. Every '
             f'student reads the card for an invented 48-second silent scene, spots it, turns six hit-point times into bars and beats at 120 BPM, plans cues around a four-note motif, '
             f'builds the music from BandLab loops and instruments, and places the hit points. A quiet dialogue window, a mix, an exported mixdown, a talk and a reflection finish it.</p>'
             f'{D.H2("Quick start")}<ol>'
             f'<li style="margin-bottom:3pt">Read the pacing guide (page {D.IX("pacing")}) and the teacher notes (pages {D.IX("tn1")}–{D.IX("tn2")}).</li>'
             f'<li style="margin-bottom:3pt">Read the setup page (page {D.IX("setup")}), try the steps on the BandLab quick reference (page {D.IX("logicref")}) in your own Studio, and look at the worked example (page {D.IX("example")}).</li>'
             f'<li style="margin-bottom:3pt">Look at the scene, spot, hit-point, plan and build pages (pages {D.IX("scene")}–{D.IX("build")}).</li>'
             f'<li style="margin-bottom:3pt">Print the student pages (pages {D.IX("scene")}–{D.IX("reflect")}), one set per student.</li>'
             f'<li>Open the intro deck and read the speaker notes for Class 1.</li></ol>'
             f'{D.H2("The intro deck")}'
             f'<p>Every slide has a class: {D.deck_class_line()}. The slide about the four classes carries the badge for all four. Every slide has speaker notes.</p>'
             f'<p class="small">Fonts: the deck uses Oswald and Source Sans 3 (free on Google Fonts, built into Google Slides). If PowerPoint or '
             f'Keynote shows a different font, install the two fonts or present the PDF copy, which shows the intended look.</p>'
             f'</div><div>'
             f'{D.H2("What’s inside", True)}<table class="t"><tr><th>Part</th><th>Pages</th><th>Use</th></tr>{trs}</table>'
             f'<div class="box acc-b" style="margin-top:6pt"><span class="k">No audio or video included</span><p style="margin:0;font-size:10.6pt;line-height:1.36">{D.fill(SONG_NOTE)}</p></div>'
             f'{D.H2("Make it fit your class")}<ul>'
             f'<li><b>Easier or harder:</b> see the variations on page {D.IX("tn1")}.</li>'
             f'<li><b>Pace:</b> page {D.IX("pacing")} (it also shows two, three and five periods).</li>'
             f'<li><b>Software:</b> BandLab’s Studio, on a computer with a web browser and headphones. Check the account and sharing rules at your school before Class 1.</li>'
             f'<li><b>Grading:</b> the rubric, /{RUBRIC_TOTAL}, the average of the student’s and your score (page {D.IX("rubric")}).</li></ul>'
             f'<div class="box" style="margin-top:6pt"><span class="k">In one sentence</span><p style="margin:0;font-size:12pt">Students learn that '
             f'a score is a plan of moods, silences and hit points, that a tempo turns picture times into bars and beats, and that taking layers away is how you make room for a voice.</p></div>'
             f'</div></div>')
    return D.page("How to use this resource", "START HERE", "Teacher", inner, n, key="howto")


def overview_page(n, wm=False):
    inner = (f'<div class="cols"><div>'
             f'<div class="box inv" style="margin-bottom:6pt"><span class="k">The project in one line</span><p style="margin:0;font-size:12pt">'
             f'<b>{TITLE}</b> · a visual media project in BandLab<br>A 48-second scene at 120 BPM, six hit points and a dialogue window, scored in 24 bars.</p></div>'
             f'{D.H2("What students make")}'
             f'<p style="font-size:12.4pt;line-height:1.46">A 48-second score for “The Package”, an invented silent scene on a printed card. Students spot it, plan at least six cues that add up to exactly 24 bars with one silent gap, '
             f'write a four-note motif that returns at least three times, plan which layers (pad, pulse, motif, hits) play in each cue, build them from BandLab loops and instruments, '
             f'and place six hit points on their bars and beats. The dialogue window gets the fewest layers. Students hand in an exported mixdown and the reflection, then play the score while you read the scene aloud and take questions.</p>'
             f'{D.H2("What this project reinforces")}<p style="font-size:12.4pt;line-height:1.46">{TN_REINFORCES}</p>'
             f'{D.H2("Standards")}<p style="font-size:12.4pt">Supports the National Core Arts Standards for Music (Music Technology): generating '
             f'and developing ideas (MU:Cr2.1), refining work (MU:Cr3.1), presenting work (MU:Pr6.1) and analyzing what is heard (MU:Re7.2).</p>'
             f'</div><div>'
             f'{D.H2("Goals", True)}<ul>' + "".join(f"<li style='font-size:12.4pt;line-height:1.44'>{g}</li>" for g in GOALS) + '</ul>'
             f'{D.H2("About the software and the picture")}<div class="box acc-b" style="padding:5pt 9pt"><p style="margin:0;font-size:10.6pt;line-height:1.38">BandLab’s Studio is a music program that runs in a web browser. This project uses its loop library and virtual instruments for sounds, '
             f'the tempo settings, placing, copying and slicing regions, naming regions, track volume and pan, and the mixdown download. {VIDEO_SHORT}</p></div>'
             f'<div class="box" style="margin-top:6pt;padding:5pt 9pt"><span class="k">At a glance</span><p style="margin:0;font-size:11.2pt;line-height:1.4"><b>Grades</b> {GRADES_TEXT}, music technology, general music or music production · '
             f'<b>Length</b> {CLASSES} class periods (two, three and five also shown) · <b>Software</b> BandLab Studio · <b>You supply</b> computers with a web browser and headphones; no recording, picture or keyboard needed · '
             f'<b>Assessment</b> rubric, 5 categories scored 1–5, /{RUBRIC_TOTAL} (page {D.IX("rubric")})</p></div>'
             f'</div></div>')
    return D.page("Project overview", "OVERVIEW", "Film Scoring project", inner, n, key="overview")


def setup_page(n, wm=False):
    inner = (f'<style>.sb p, .sb li {{ font-size: 11.4pt; line-height: 1.38; margin-bottom: 4pt; }}</style><div class="cols"><div class="big sb">'
             f'{D.H2("You need", True)}<ul>'
             f'<li><b>A computer with a web browser</b> for each student, a BandLab account for each student (check what your school allows) and <b>headphones</b> for everyone. No microphone is needed.</li>'
             f'<li><b>BandLab’s own sounds:</b> loops from its loop library and a virtual instrument for the motif; a Drum Machine track also works if your account has it. Nobody needs to read notation.</li>'
             f'<li><b>The scene card</b> (page {D.IX("scene")}) and you reading it aloud. This kit includes no picture. If you prefer a moving picture, use a short silent clip that is yours to share.</li>'
             f'<li><b>A place to hand in</b> the exported mixdown (the file and the reflection).</li>'
             f'<li><b>Printed student pages</b>, one set each (pages {D.IX("scene")}–{D.IX("reflect")}).</li></ul>'
             f'{D.H2("Before Class 1")}'
             + "".join(D.chk(c, 13, "font-size:11.4pt;margin-bottom:5pt") for c in [
                 f"Open the Studio and try each step on the BandLab quick reference (page {D.IX('logicref')}) in your own version.",
                 "Type 120 into the tempo settings and check that your version accepts it (see the box below).",
                 f"Read the scene card (page {D.IX('scene')}) aloud once, with a clock, and pause at each hit point.",
                 "Check the account, privacy and sharing rules with your school, and how students will hand in the exported file."]) +
             f'<div class="box acc-b" style="margin-top:5pt"><span class="k">My tempo check</span>'
             + blank_fl([("b", "Tempo shown after I type 120:"), ("s", "0.7in"), ("b", "BPM")]) +
             f'<p style="margin:0;font-size:10.2pt;line-height:1.34">If your version will not take 120, pick the nearest tempo it offers and use the hit-point page (page {D.IX("hits")}) to work out new bars and beats.</p></div>'
             f'</div><div class="big sb">'
             f'{D.H2("What to watch", True)}'
             f'<p style="font-size:11.2pt">Watch for cues that do not add up to 24 bars, hit points that land on the wrong bar or beat, a dialogue window that is as busy as the rest, a motif that sounds the same each time, a project that runs past bar 24, and a crunchy sound from turning everything up. {TN_NOTE}</p>'
             f'{D.H2("The picture")}'
             f'<div class="box"><p style="margin:0;font-size:10.2pt;line-height:1.36">{VIDEO_NOTE}</p></div>'
             f'<div class="box acc-b" style="margin-top:5pt"><span class="k">The software can change</span><p style="margin:0;font-size:10.4pt;line-height:1.36">The steps in this resource come from BandLab’s public help pages and blog. '
             f'BandLab updates its Studio, and the web and phone versions differ, so every step is written with the name BandLab uses and, where a control may be somewhere else, with “if your version has it”. '
             f'Try the project once yourself before you teach it.</p></div>'
             f'<div class="box" style="margin-top:5pt"><span class="k">Original music only</span><p style="margin:0;font-size:10.2pt;line-height:1.34">{VOICE_NOTE}</p></div>'
             f'</div></div>')
    return D.page("Setup and what to watch", "SETUP", "Teacher", inner, n, key="setup")


# ================================================================ the student pages
def tempo_rows():
    rows = []
    for bpm in TEMPOS:
        cls = ' class="hi"' if bpm == BPM else ""
        rows.append(f"<tr{cls}><td><b>{bpm}</b></td><td>{dec(spb_at(bpm), 3)}</td><td>{dec(bar_len(bpm), 3)}</td><td>{fmt(F(48) / bar_len(bpm))}</td><td>{hits_on_beat(bpm)}</td></tr>")
    return "".join(rows)


SEG_TEXT = {"A": "An empty street at first light. A street lamp clicks off. Far away, a courier on a bike appears.",
            "B": "At 8 s (hit 1) the courier turns onto Main Street. Shops open, the light grows and the bike speeds up.",
            "C": "At 21 s (hit 2) a package slips off the bike. At 24 s (hit 3) a truck horn blares and the courier swerves.",
            "D": "At 28 s (hit 4) the tires stop. Dust hangs in the air. Nobody moves.",
            "E": "The courier picks up the package and walks to a shop door.",
            "F": "At 38 s (hit 5) the shopkeeper opens the door. “You’re early.” “I hurried.” Every word must be heard.",
            "G": "The courier smiles. At 46 s (hit 6) the sun clears the roofs."}


def seg_rows():
    return "".join(f"<tr><td class='l'><b>{lt}</b> {nm}</td><td>{nb}</td><td>{a}–{z}</td><td>{fmt(bar_start(a))}</td><td>{fmt(bar_start(z + 1))}</td><td class='l'>{SEG_TEXT[lt]}</td></tr>"
                   for nm, lt, a, z, nb in SECTIONS)


def scene_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 1: spot the scene. Your teacher reads the card aloud. “The Package” is an <b>invented, silent scene</b> of 48 seconds: no music, no sound effects and no picture are included. '
                'You will score it. The map shows its seven segments over 24 bars, with the six hit points as numbered circles.', 10.2, 3) +
             f'<span class="k">The scene map: 24 bars, 48 seconds at 120 BPM</span>' +
             fig(scene_body(1600, "scene page"), 100, 4) +
             f'<span class="k">The seven segments</span><table class="t cc" style="margin-top:1pt;table-layout:fixed;width:100%"><tr><th style="width:15%">Segment</th><th style="width:6%">Bars</th><th style="width:10%">Bar numbers</th>'
             f'<th style="width:8%">Starts (s)</th><th style="width:8%">Ends (s)</th><th>What happens (no sound is described)</th></tr>{seg_rows()}</table>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">Try it (answers below)</span>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32">1. How many bars is The Ride? 2. Which segment holds the dialogue? 3. Which segment starts at 28 seconds?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 6 bars (bars 5 to 10). 2. F, Dialogue (bars 20 and 21). 3. D, Stillness (bar 15).</p></div>'
             f'<div class="box" style="padding:5pt 9pt;flex:1"><span class="k">If your teacher gives you a clip</span><p style="margin:0;font-size:9.4pt;line-height:1.32">'
             f'Use the same pages for it: list its shots on the spot page and its hit points on the hit-point page.</p></div></div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Check my understanding</span>'
             + checks(["I can say what happens in each segment and when it starts.", "I can point to the six hit points on the map.",
                       "I know where the words are, and that the music must leave room for them."], 9.4, 1) + '</div>')
    return D.page("Scene card · The Package", "STUDENT", "Class 1", inner, n, wm, name=True, key="scene")


def spot_rows():
    cells = "".join(f"<tr><td class='l' style='height:25pt'><b>{lt}</b> {nm}</td><td>{a}–{z}</td><td></td><td></td><td></td></tr>" for nm, lt, a, z, nb in SECTIONS)
    return (f'<table class="t cc" style="margin-top:1pt;table-layout:fixed;width:100%"><tr><th style="width:17%">Segment</th><th style="width:9%">Bars</th><th style="width:15%">Music: in, out or silent</th>'
            f'<th style="width:14%">Mood (one word)</th><th>What the music should do here</th></tr>{cells}</table>')


def spot_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 1, part 2: spot it. Spotting means deciding, before you write a note, where music comes in, where it goes out and what it should do. '
                'Listen to the card being read again and fill in a row for each segment. Compare with a partner: you may disagree, and that is fine if you can say why.', 10.2, 4) +
             f'<span class="k">My spotting notes</span>' + spot_rows() +
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div class="box acc-b" style="padding:4pt 9pt;flex:1.1"><span class="k">A bank of moods</span>'
             f'<p style="margin:0;font-size:9.6pt;line-height:1.4">calm · hopeful · warm · curious · tense · alarmed · held breath · gentle · relieved · joyful · mysterious · sad</p>'
             f'<span class="k" style="margin-top:3pt">Tools you can change</span><p style="margin:0;font-size:9.6pt;line-height:1.4">how many layers play · high or low notes · short or long notes · soft or loud · silence</p></div>'
             f'<div class="box" style="padding:4pt 9pt;flex:1"><span class="k">Silence and speech</span>'
             + blank_fl([("b", "I want silence at:"), ("s", None)]) + blank_fl([("b", "because:"), ("s", None)]) + blank_fl([("b", "The words must be clear at:"), ("s", None)]) + '</div></div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">The big moment</span>'
             + blank_fl([("b", "The biggest moment of the scene is hit point:"), ("s", "0.6in"), ("b", "and the music should:"), ("s", None)]) + blank_fl([("b", "The quietest part is segment:"), ("s", "0.6in"), ("b", "because:"), ("s", None)]) + '</div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Check my spotting</span>'
             + checks(["Every segment has a mood and a job.", "I marked where music is out, and where it must stay quiet.", "My mood changes where the story changes."], 9.4, 1) + '</div>')
    return D.page("Spot page · where does the music go?", "STUDENT", "Class 1", D.fill(inner), n, wm, name=True, key="spot")


def hit_rows():
    rows = []
    for hn, t, what in HITS:
        b, bt = hit_bb(t)
        rows.append(f"<tr><td><b>{hn}</b></td><td>{t}</td><td>{fmt(F(t) / spb_at(BPM))}</td><td>{b}</td><td>{bt}</td><td class='l'>{what}</td></tr>")
    return "".join(rows)


def hits_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 2: map time to bars. A hit point is given in seconds, but the Studio’s ruler counts bars and beats. At 120 BPM a beat lasts 0.5 seconds, so divide the seconds by 0.5 to get beats since the start, '
                'then count 4 beats to a bar.', 10.0, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">The method</span>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32"><b>Beat</b> = 60 ÷ BPM s &nbsp;·&nbsp; <b>Bar</b> = 4 beats = 240 ÷ BPM s</p>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32"><b>Beats since the start</b> = seconds ÷ beat</p>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32"><b>Bar</b> = whole bars + 1 &nbsp;·&nbsp; <b>Beat</b> = the beats left over + 1</p>'
             f'<p style="margin:0;font-size:9.4pt;line-height:1.32">Example: 21 s ÷ 0.5 = 42 beats = 10 bars and 2 beats, so bar 11, beat 3.</p></div>'
             f'<div class="box" style="padding:5pt 9pt;flex:1"><span class="k">Try it (answers below)</span><p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32">'
             f'1. At 120 BPM, where does a hit at 31 s land? 2. How long is a bar at 100 BPM? 3. At 100 BPM, how many bars is the 48-second scene?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. Bar 16, beat 3 (62 beats). 2. 2.4 s (240 ÷ 100). 3. 20 bars (48 ÷ 2.4).</p></div></div>'
             f'<span class="k" style="margin-top:5pt">The six hit points at 120 BPM</span>'
             f'<table class="t cc" style="margin-top:1pt;table-layout:fixed;width:100%"><tr><th style="width:6%">Hit</th><th style="width:10%">Second</th><th style="width:15%">Beats (s ÷ 0.5)</th><th style="width:8%">Bar</th><th style="width:8%">Beat</th><th>What happens</th></tr>{hit_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Every hit point lands exactly on a beat at 120 BPM. The dialogue window runs from bar 20 to the end of bar 21: 38 to 42 seconds.</p>'
             f'<span class="k" style="margin-top:5pt">The scene at four tempos (this project: 120 BPM, shaded)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>BPM</th><th>Beat (s)</th><th>Bar (s)</th><th>Bars in 48 s</th><th>Hit points on a beat (of 6)</th></tr>{tempo_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">At 120 BPM all six land on a beat. At other tempos some fall between beats, which is why this project uses 120.</p>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:4pt 9pt"><span class="k">My own hit points (a clip from your teacher, or a change of tempo)</span>'
             f'<table class="t cc" style="margin-top:1pt;table-layout:fixed;width:100%"><tr><th>Hit</th><th>Second</th><th>Beats</th><th>Bar</th><th>Beat</th></tr>'
             + "".join("<tr><td style='height:15pt'></td><td></td><td></td><td></td><td></td></tr>" for _ in range(2)) + '</table></div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Check my timing</span>'
             + checks(["I can turn any time in seconds into a bar and a beat.", "I can say why 120 BPM puts every hit on a beat."], 9.4, 1) + '</div>')
    return D.page("Hit-point page · bars, beats and seconds", "STUDENT", "Class 1", inner, n, wm, name=True, key="hits")


def blank_plan(rows=8):
    head = ("<tr><th style='width:4%'>#</th><th style='width:20%'>Cue name</th><th style='width:7%'>Bars</th><th style='width:9%'>Start bar</th><th style='width:9%'>Start (s)</th>"
            "<th>Layer 1<br>name:</th><th>Layer 2<br>name:</th><th>Layer 3<br>name:</th><th>Layer 4<br>name:</th></tr>")
    body = "".join(f"<tr><td style='height:22pt;text-align:center'>{i + 1}</td>" + "<td></td>" * 8 + "</tr>" for i in range(rows))
    return f'<table class="t cc" style="margin-top:1pt;table-layout:fixed;width:100%">{head}{body}</table>'


def plan_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 3: plan your cues. A <b>cue</b> is one piece of the score. List your cues in order and give each a bar count. Work out its start bar and its start time in seconds (page @HITS), then tick which layers play in it. '
                'Name your layers in the column heads, for example Pad, Pulse, Motif and Hits. A silent gap is a cue with no layers.', 10.0, 3) +
             f'<span class="k" style="margin-top:2pt">My cue and layer plan</span>' + blank_plan(8) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div class="box acc-b" style="padding:4pt 9pt;flex:1.1"><span class="k">My motif: four notes, one per beat</span>'
             + blank_fl([("b", "Hopeful notes:"), ("s", "0.5in"), ("s", "0.5in"), ("s", "0.5in"), ("s", None)]) + blank_fl([("b", "Tense version (change one note, or the register):"), ("s", None)])
             + '<p class="small" style="margin:0;font-size:8.6pt">Idea: C D E G, and a tense version with the E lowered to E flat. Use your own four notes if you like.</p></div>'
             f'<div class="box" style="padding:4pt 9pt;flex:1"><span class="k">Add it up</span>'
             + blank_fl([("b", "My bars add up to:"), ("s", "0.6in"), ("b", "(24 needed)")]) + blank_fl([("b", "My last cue ends at second:"), ("s", "0.6in"), ("b", "(48 at 120 BPM)")])
             + blank_fl([("b", "Layers: climax"), ("s", "0.4in"), ("b", "dialogue"), ("s", None)]) + '</div></div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">The plan rules</span>'
             + checks(["The bars add up to 24 and the last cue ends at bar 24.", "There is one silent gap, where the music stops on a hit point.",
                       "The motif returns at least three times, and sounds different each time.", "The climax has the most layers.",
                       "The dialogue window (bars 20 and 21) has the fewest layers, and the motif is out of it.", "Every hit point has a sound planned for it."], 9.4, 1) + '</div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:4pt 9pt"><span class="k">One thing I want a listener to notice</span>'
             + blank_fl([("b", "I want them to hear:"), ("s", None)]) + blank_fl([("b", "It happens at bar:"), ("s", "0.6in"), ("b", "which is second:"), ("s", None)]) + '</div>')
    return D.page("Plan page · your cues, motif and layers", "STUDENT", "Class 2", D.fill(inner), n, wm, name=True, key="plan")


def blank_strip():
    """Two rows of 12 bars (1-12 and 13-24), each with a tall empty cell above the bar numbers to write the cue name in and a short row for hit-point numbers."""
    def row(a):
        def bd(i):
            return '1.8pt solid #000' if i % 4 == 0 else '0.5pt solid #999'
        cells = "".join(f"<td style='padding:0;height:32pt;border-left:{bd(i)}'></td>" for i in range(12))
        hits = "".join(f"<td style='padding:0;height:15pt;border-left:{bd(i)}'></td>" for i in range(12))
        nums = "".join(f"<td style='padding:0;text-align:center;font-size:8pt;font-weight:700;border-left:{bd(i)}'>{a + i}</td>" for i in range(12))
        lab = "font-family:Oswald;font-weight:700;font-size:8pt;width:0.5in"
        return (f"<tr><td style='{lab}'>CUE</td>{cells}</tr><tr><td style='{lab}'>HIT</td>{hits}</tr><tr><td style='{lab}'>BAR</td>{nums}</tr>")
    return f'<table class="t" style="margin-top:1pt;table-layout:fixed;width:100%">{row(1)}<tr><td colspan="13" style="height:5pt;border:0"></td></tr>{row(13)}</table>'


def build_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 4: build your sounds. In BandLab set 120 BPM, then add a few layers: loops from the loop library and your motif on a virtual instrument. Rename each track. '
                'Step 5: place and sync. Put each layer where your plan says and give every hit point a sound on its bar and beat. Leave the silence and the dialogue window. Then Step 6: mix and export.', 10.4, 4) +
             f'<span class="k" style="margin-top:2pt">My 24 bars: write each cue’s name above its bars and the hit-point numbers on their bars</span>' + blank_strip() +
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">Build</span>'
             + checks(["My project is at 120 BPM (or the tempo my plan used).", "I have a pad, a pulse, my motif and some hits.", "I renamed my tracks.", "I used no loop, sound or tune that belongs to someone else’s film."], 10.2) + '</div>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Place and sync</span>'
             + checks(["Each layer plays only where my plan says.", "Each hit point is on its bar and beat from page @HITS.", "The silent gap is silent.", "I named each hit-point region, or wrote it on the strip above."], 10.2) + '</div></div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 1pt;font-size:9.4pt;line-height:1.3">'
             f'1. At 120 BPM, which bar and beat is a hit at 14 s? 2. How many beats are in the whole scene? 3. At what seconds do the dialogue window’s bars start and end?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. Bar 8, beat 1 (28 beats). 2. 96 beats (24 bars × 4). 3. It starts at 38 s (bar 20) and ends at 42 s, where bar 22 starts.</p></div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">Dialogue test and mix</span>'
             + checks(["A partner read “You’re early. I hurried.” over my score from 38 s and I heard every word.", "I took layers away before I turned anything down.", "I can hear every layer in every cue and nothing sounds crunchy."], 10.2) + '</div>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Export</span>'
             + checks(["Nothing sits after bar 24, so the mixdown is about 48 seconds.", "My project is saved in my account.", f"The file is named {FILE_NAME}."], 10.2) + '</div></div>')
    return D.page("Build page · build, place, mix and export", "STUDENT", "Classes 2–3", D.fill(inner), n, wm, name=True, key="build")


# ================================================================ worked example (1 page)
def example_page(n, wm=False):
    qs = " ".join(f"{i + 1}. {q}" for i, q in enumerate(EX_QUESTIONS))
    tm = "".join(f"<tr><td class='l'><b>{lt}</b> {nm}</td><td>{a}–{z}</td><td>{nb}</td><td>{fmt(bar_start(a))}</td><td>{layers_of(i)}</td></tr>" for i, (nm, lt, a, z, nb) in enumerate(SECTIONS))
    inner = (CSS_CC +
             f'<p style="margin:0 0 5pt;font-size:10.4pt">An <b>invented plan on paper</b>: a student’s plan for the project, with its layer map. No audio is included. Student projects will differ.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box"><span class="k">1 · A weak plan</span><p style="margin:0;font-size:10.4pt">{EX_WEAK}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.4pt">It has no spotting, hit points or silence, it will crowd the dialogue, and it copies someone else’s music.</p></div>'
             f'<div class="box acc-b"><span class="k">2 · A clear plan</span><p style="margin:0;font-size:8.4pt;line-height:1.28">{EX_STRONG}</p></div></div>'
             f'{D.H2("3 · The layer map")}'
             f'<div style="width:96%;margin:0 auto">{D.body_svg(layers_body(1600, "ex page"))}</div>'
             f'{D.H2("4 · The cues")}'
             f'<table class="t cc" style="font-size:8.8pt"><tr><th>Cue</th><th>Bar numbers</th><th>Bars</th><th>Starts (s)</th><th>Layers</th></tr>{tm}</table>'
             f'<p style="margin:4pt 0 0;font-size:9.4pt;line-height:1.32"><b>5 · Feedback questions (invented):</b> {qs}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.4pt;line-height:1.32"><b>6 · Why these choices:</b> in this plan, {EX_NOTE}.</p>')
    return D.page("Worked example · the plan, the layer map and the times", "EXAMPLE", "Teacher", inner, n, wm, ak=True, key="example")


PAGES = {"howto": howto_page, "overview": overview_page, "setup": setup_page, "example": example_page,
         "scene": scene_page, "spot": spot_page, "hits": hits_page, "plan": plan_page, "build": build_page}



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
BADGE = {"scene": "Class 1", "spot": "Class 1", "hits": "Class 1", "plan": "Class 2", "build": "Classes 2–3", "present": f"Classes {CLASSES - 1}–{CLASSES}"}
EXPECT_STEP = {"scene": {1}, "spot": {1}, "hits": {2}, "plan": {3}, "build": {4, 5, 6}}
# hand-typed expectations, worked out on paper before the code
# BPM: beat (s), bar (s), bars in 48 s, hit points on a beat
WANT_TEMPO = {90: ("0.667", "2.667", "18", "5"), 100: ("0.600", "2.400", "20", "2"), 120: ("0.500", "2.000", "24", "6"), 140: ("0.429", "1.714", "28", "2")}
# letter, bars, first bar, last bar, start (s)
WANT_FORM = [("A", 4, 1, 4, "0"), ("B", 6, 5, 10, "8"), ("C", 4, 11, 14, "20"), ("D", 2, 15, 16, "28"), ("E", 3, 17, 19, "32"), ("F", 2, 20, 21, "38"), ("G", 3, 22, 24, "42")]
# hit: second, beats since the start, bar, beat
WANT_HITS = [(1, 8, 16, 5, 1), (2, 21, 42, 11, 3), (3, 24, 48, 13, 1), (4, 28, 56, 15, 1), (5, 38, 76, 20, 1), (6, 46, 92, 24, 1)]
WANT_LAYER_COUNTS = [1, 3, 4, 0, 2, 1, 4]
NEGATIONS = ("not", "no ", "never", "nor ", "n’t", "without", "none")


def svg_count(svg, cls):
    return len(re.findall(rf'class="{cls}"', svg))


def verify_content():
    errs = []
    counts = dict(goals=(GOALS, 4), vocab=(VOCAB, 8), reqs=(REQS, 7), steps=(STEPS, 7), tips=(TIPS, 4), check=(CHECK, 6),
                  rubric=(RUBRIC, 5), struggles=(STRUGGLES, 4), resources=(RESOURCES, 5), slides=(SLIDES, 18), plan=(PLAN, 22),
                  logic=(LOGIC_REF, 9), sections=(SECTIONS, 7), steps_names=(STEP_NAMES, 7), form=(FORM, 7), pacing=(PACING, 4), hits=(HITS, 6))
    for nm, (lst, nexp) in counts.items():
        if len(lst) != nexp:
            errs.append(f"{nm}: {len(lst)} items, expected {nexp}")
    if RUBRIC_TOTAL != 25 or LEVELS != [1, 2, 3, 4, 5] or len(RUBRIC_SHORT) != 5 or len(RUBRIC) * max(LEVELS) != RUBRIC_TOTAL:
        errs.append("rubric is /25, levels 1-5")
    if FILE_NAME not in CHECK[2]:
        errs.append("file name format must be on the checklist")
    # ---- the scene card's segments, against hand-typed bars, starts and seconds
    if [(lt, n_, a, z, fmt(bar_start(a))) for _, lt, a, z, n_ in SECTIONS] != [(lt, n_, a, z, s) for lt, n_, a, z, s in WANT_FORM]:
        errs.append("the scene card: letters, bars, first and last bar and start seconds differ from the hand-typed table")
    if sum(n_ for _, _, n_ in FORM) != 24 or SECTIONS[-1][3] != 24 or SECTIONS[0][2] != 1:
        errs.append("the scene card adds up to 24 bars, bar 1 to bar 24")
    for (nm, lt, a, z, n_), nxt in zip(SECTIONS, SECTIONS[1:] + [None]):
        if z - a + 1 != n_ or (nxt and nxt[2] != z + 1):
            errs.append(f"segment {nm} at bar {a}: segments must follow each other with no gap")
    if [lt for _, lt, _ in FORM] != list("ABCDEFG") or set(SEG_TEXT) != set("ABCDEFG"):
        errs.append("the segments are A to G, each with a description")
    # ---- the hit points: exact fractions, an independent float method and hand-typed values
    for (hn, t, what), (wn, wt, wb, wbar, wbeat) in zip(HITS, WANT_HITS):
        b, bt, nb = hit_pos(t)
        flo_beats = t / 0.5
        flo_bar = int(flo_beats // 4) + 1
        flo_beat = flo_beats - (flo_bar - 1) * 4 + 1
        if (hn, t, int(nb), b, bt) != (wn, wt, wb, wbar, wbeat) or nb != int(nb) or (flo_bar, flo_beat) != (wbar, wbeat):
            errs.append(f"hit point {hn} at {t} s: bar {b} beat {bt} ({nb} beats), hand-typed bar {wbar} beat {wbeat} ({wb} beats)")
        sec = [s for s in SECTIONS if s[2] <= wbar <= s[3]][0]
        if not (bar_start(sec[2]) <= t < bar_start(sec[3] + 1)):
            errs.append(f"hit point {hn}: second {t} is not inside its segment")
    if [h[0] for h in HITS] != [1, 2, 3, 4, 5, 6] or [h[1] for h in HITS] != sorted(h[1] for h in HITS):
        errs.append("hit points are numbered 1 to 6 in time order")
    if hit_bb(14) != ("8", "1") or hit_bb(31) != ("16", "3") or hit_bb(21) != ("11", "3") or hit_bb(24) != ("13", "1"):
        errs.append("the 'Try it' hit points: 14 s is bar 8 beat 1, 31 s is bar 16 beat 3, 21 s is bar 11 beat 3, 24 s is bar 13 beat 1")
    if DIALOGUE != (38, 42) or SECTIONS[5][1] != "F" or (bar_start(SECTIONS[5][2]), bar_start(SECTIONS[5][3] + 1)) != (38, 42) or (SECTIONS[5][2], SECTIONS[5][3]) != (20, 21):
        errs.append("the dialogue window is segment F, bars 20 and 21, 38 to 42 seconds")
    if hit_bb(HITS[4][1]) != ("20", "1"):
        errs.append("hit point 5 starts the dialogue at bar 20, beat 1")
    # ---- the layer plan of the worked example
    if [layers_of(i) for i in range(7)] != WANT_LAYER_COUNTS or sum(layers_of(i) * SECTIONS[i][4] for i in range(7)) != 58:
        errs.append("the layer plan: counts 1 3 4 0 2 1 4, 58 layer-bars")
    if EX_LAYERS[3] != "" or SECTIONS[3][1] != "D" or hit_bb(HITS[3][1]) != ("15", "1"):
        errs.append("the stillness (segment D) is silent and starts at hit point 4, bar 15")
    nz = [layers_of(i) for i in range(7) if layers_of(i) > 0]
    if layers_of(5) != min(nz) or layers_of(2) != max(layers_of(i) for i in range(7)) or layers_of(6) != max(layers_of(i) for i in range(7)):
        errs.append("the dialogue window has the fewest layers (not counting the silence); the horn and the sunrise have the most")
    if "M" in EX_LAYERS[5] or any(not set(s_) <= set("PRMH") for s_ in EX_LAYERS) or len(EX_LAYERS) != len(SECTIONS):
        errs.append("EX_LAYERS: one string of P R M H per segment; no motif in the dialogue window")
    if sum(1 for s_ in EX_LAYERS if "M" in s_) < 3:
        errs.append("the motif returns at least three times")
    if "H" not in EX_LAYERS[2] or "H" not in EX_LAYERS[6]:
        errs.append("hits play at the horn (hit points 2 and 3) and at the sunrise (hit point 6)")
    # ---- the motif
    if len(MOTIF) != 4 or len(MOTIF_TENSE) != 4 or MOTIF[:2] != MOTIF_TENSE[:2] or MOTIF[3] != MOTIF_TENSE[3] or MOTIF_TENSE[2] != "E flat" or MOTIF != ["C", "D", "E", "G"]:
        errs.append("the motif is C D E G, and the tense version lowers only the third note to E flat")
    # ---- the tempo table and the timing: exact fractions, an independent float method and hand-typed values
    for bpm in TEMPOS:
        beat = 60 / bpm
        got = (dec(spb_at(bpm), 3), dec(bar_len(bpm), 3), fmt(F(48) / bar_len(bpm)), str(hits_on_beat(bpm)))
        n_flo = sum(1 for _, t, _ in HITS if abs(t / beat - round(t / beat)) < 1e-9)
        flo = (dec(beat, 3), dec(240 / bpm, 3), fmt(round(48 / (240 / bpm), 4)), str(n_flo))
        if got != WANT_TEMPO[bpm] or flo != WANT_TEMPO[bpm]:
            errs.append(f"timing at {bpm} BPM: {got}, hand-typed {WANT_TEMPO[bpm]}")
    if BPM != 120 or TOTAL_BARS != 24 or beats_total() != 96 or bar_len(BPM) != 2:
        errs.append("the piece is 120 BPM, 24 bars, 96 beats, 2 s a bar")
    if fmt(piece_len()) != "48" or piece_len() != F(48) or abs(float(piece_len()) - 24 * 240 / 120) > 1e-9:
        errs.append("the piece: 24 bars = 96 beats = 24 x 2 = 48 seconds")
    if dec(bar_len(100), 1) != "2.4" or fmt(F(48) / bar_len(100)) != "20":
        errs.append("the hit-point page 'Try it' answers: 2.4 s a bar and 20 bars at 100 BPM")
    if beats_total() != 96 or bar_start(20) != 38 or bar_start(22) != 42:
        errs.append("the build page 'Try it' answers: 96 beats; the dialogue window is 38 s to 42 s")
    if SECTIONS[1][4] != 6 or (SECTIONS[1][2], SECTIONS[1][3]) != (5, 10) or SECTIONS[3][1] != "D" or fmt(bar_start(SECTIONS[3][2])) != "28" or SECTIONS[3][2] != 15:
        errs.append("the scene page 'Try it' answers: The Ride is 6 bars (5 to 10), F is Dialogue (20 and 21), D starts at 28 s, bar 15")
    if fmt(F(24) / spb_at(BPM)) != "48" or hit_bb(24)[0] != "13":
        errs.append("the slide notes: 24 seconds is 48 beats, bar 13, beat 1")
    # ---- drawings recounted from the data
    ssvg = D.body_svg(scene_body(1600, "recount scene"))
    bw = (1600 - GL - 12) / TOTAL_BARS
    if svg_count(ssvg, "sec") != 7 or svg_count(ssvg, "bar") != 24 or svg_count(ssvg, "hp") != 6 or svg_count(ssvg, "hl") != 6 or svg_count(ssvg, "dlg") != 1:
        errs.append("scene map: 7 segment blocks, 24 bar cells, 6 hit-point circles with 6 stems and 1 dialogue bar")
    secx = [round((float(x) - 2 - GL) / bw) + 1 for x in re.findall(r'class="sec" x="([\d.]+)"', ssvg)]
    secw = [round((float(w) + 4) / bw) for w in re.findall(r'class="sec" x="[\d.]+" y="\d+" width="([\d.]+)"', ssvg)]
    if secx != [a for _, _, a, _, _ in SECTIONS] or secw != [n_ for _, _, _, _, n_ in SECTIONS]:
        errs.append(f"scene map: segments start at bars {secx} with widths {secw}")
    if re.findall(r'class="sec"[^>]*/><text[^>]*>([A-Z])</text>', ssvg) != [lt for _, lt, _, _, _ in SECTIONS]:
        errs.append("scene map: the segment letters are A B C D E F G")
    if re.findall(r">(\d+ s)<", ssvg) != ["0 s", "8 s", "20 s", "28 s", "32 s", "38 s", "42 s", "48 s"]:
        errs.append("scene map: the time marks are 0, 8, 20, 28, 32, 38, 42 and 48 seconds")
    hx = [float(x) for x in re.findall(r'class="hp" cx="([\d.]+)"', ssvg)]
    want_x = [GL + float(hit_pos(t)[2]) / 4 * bw for _, t, _ in HITS]
    if any(abs(a - b) > 0.2 for a, b in zip(hx, want_x)) or len(hx) != 6:
        errs.append(f"scene map: the hit-point circles are at x {hx}, expected {want_x}")
    dx = re.search(r'class="dlg" x="([\d.]+)" y="[\d.]+" width="([\d.]+)"', ssvg)
    if not dx or abs((float(dx.group(1)) - GL) / bw - 19) > 0.01 or abs(float(dx.group(2)) / bw - 2) > 0.01:
        errs.append("scene map: the dialogue bar spans bars 20 and 21 (starts after 19 bars, 2 bars wide)")
    lsvg = D.body_svg(layers_body(1600, "recount layers"))
    got = {}
    for x, y, w in re.findall(r'class="lay" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"', lsvg):
        r = round((float(y) - 7 - 70) / 54)
        got.setdefault("PRMH"[r], []).append((round((float(x) - 3 - GL) / bw) + 1, round((float(w) + 6) / bw)))
    want = {tk: [(SECTIONS[i][2], SECTIONS[i][4]) for i in range(7) if tk in EX_LAYERS[i]] for tk, _ in TRACKS}
    if got != want:
        errs.append(f"layer map drawing differs from EX_LAYERS: {got} vs {want}")
    if re.findall(r">(\d)<", lsvg)[-7:] != [str(c) for c in WANT_LAYER_COUNTS]:
        errs.append("layer map: the layer counts under the segments")
    # ---- the title and the metadata
    if re.search(r"january|february|christmas|halloween|winter|spring|summer|fall|autumn|valentine|thanksgiving", LISTING_TITLE, re.I):
        errs.append("LISTING_TITLE must not carry a season word")
    if "BandLab" not in LISTING_TITLE[:30] or len(LISTING_TITLE) > 80:
        errs.append("LISTING_TITLE: 'BandLab' in the first 30 characters, 80 characters at most")
    if len(GRADE_SLUGS) > 4 or GRADE_SLUGS != ["9th-grade", "10th-grade", "11th-grade", "12th-grade"] or GRADES_TEXT != "8–12" or "8" not in LISTING_TITLE:
        errs.append("grades: four boxes 9th-12th; the text says 8–12 and the title says 8")
    # ---- art
    hero = os.path.join(HERE, "art", "hero.png")
    if not os.path.exists(hero):
        errs.append("art/hero.png missing")
    else:
        x0, y0, x1, y1 = alpha_bbox(hero)
        if x0 - HX < 38 or y0 - HY < 38 or HX + HW - x1 < 38 or HY + HH - y1 < 38:
            errs.append(f"hero: drawn area {(x0, y0, x1, y1)} is not inside the viewBox with 38+ units of padding")
        import hashlib
        if hashlib.sha256(open(hero, "rb").read()).hexdigest()[:12] != HERO_SHA:
            errs.append("art/hero.png was changed: it must be the art session's file, unmodified")
    return errs


HERO_SHA = "07fa66d77dc1"


def count_claim_errors(texts):
    """Every stated number of bars equals a bar count from the plan."""
    errs = []
    allowed_bars = {1, 2, 3, 4, 6, 8, 10, 16, 18, 20, 24, 28}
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
    for need in ("No audio, video, film clip, recording", "invented plan on paper", "loop library", "Slice", "Rename Region", "Mixdown As", "Metronome", "120 BPM", "48 seconds", "24 bars", "if your version",
                 "hit point", "dialogue", "motif", "silence", "0.5", "scene card", "BandLab", "Virtual Instruments", "markers"):
        if need.lower() not in txt.lower().replace("- ", "-") and need.lower() not in alldeck.lower():
            errs.append(f"PDF must say: '{need}'")
    for need in ("120 BPM", "48 seconds", "No audio", "hit point", "BandLab", "Rename Region", "Slice", "dialogue", "motif"):
        if need.lower() not in alldeck.lower():
            errs.append(f"the deck must say: '{need}'")
    if "What changed" in txt or "Kept as I wrote it" in txt or "my project menu" in txt or "my Digital Music Production" in txt:
        errs.append("ORIGINAL kit: no wording about changes to an owner's sheet")
    if GRADES_TEXT != "8–12" or "Grades 8–12" not in txt:
        errs.append("PDF: 'Grades 8–12'")
    for w in ("colour", "favour", "centre", "licence", "grey", "metre", "organis", "recognis", "practise", "analyse", "whilst", "crotchet", "quaver", "initialis", "neighbour", "labelled", "labelling", "tyre"):
        if w in txt.lower().replace("greyscale", ""):
            errs.append(f"US spelling: '{w}' in the PDF")
    if re.search(r"\b(QA|inspector|gen\.py|--check)\b", txt + " " + alldeck):
        errs.append("internal QA wording in buyer-facing text")
    if re.search(r"\bAI\b|artificial intelligence|AI tools|AI-generated|handmade|hand-checked|classroom-tested|generated", txt + " " + alldeck, re.I):
        errs.append("no AI wording, no 'generated', and no handmade / hand-checked / classroom-tested claims anywhere")
    low = (txt + " " + alldeck).lower()
    for bad in ("logic" + " pro", "garage" + "band", "logo", "screenshot"):
        for m in re.finditer(bad, low):
            ctx = low[max(0, m.start() - 40): m.end() + 40]
            if bad in ("logo", "screenshot") and ("no bandlab" in ctx or "no audio" in ctx or "shows no" in ctx or "logos, screenshots" in ctx or "no logos" in ctx or "logo or screenshot" in ctx or "no screenshots" in ctx or "logos," in ctx):
                continue
            errs.append(f"wording: '{bad}' in '{ctx.strip()}'")
    for bad in ("official", "endorses", "partnered", "approved by bandlab", "free for schools", "free for all", "royalty-free", "royalty free", "you" + "tube", "holly" + "wood"):
        if bad in low:
            errs.append(f"unverifiable claim: '{bad}'")
    for m in re.finditer(r"endorse", low):
        ctx = low[max(0, m.start() - 30): m.end() + 10]
        if "not affiliated with or endorsed" not in low[max(0, m.start() - 40): m.end() + 10]:
            errs.append(f"endorsement wording: '{ctx}'")
    # never a numeric limit of the Studio itself (tempo range, track count, region count)
    for m in re.finditer(r"(\d+)\s*(?:to|-|–)\s*(\d+)\s*bpm|up to \d+ tracks|\d+ tracks (?:max|at most)|maximum of \d+|limit of \d+|\d+ pads", low):
        errs.append(f"numeric limit stated: '{m.group(0)}'")
    # BandLab features never claimed unconfirmed: a video track, markers, tempo changes, a time-signature change mid-song
    for m in re.finditer(r"video track|import(?:ing)? (?:a )?video|add(?:ing)? a marker|marker track|tempo (?:map|change)s? in|session player|chord track|step sequencer", low):
        ctx = low[max(0, m.start() - 70): m.end() + 40]
        if not any(w in ctx for w in NEGATIONS + ("if your version", "does not describe", "do not describe")):
            errs.append(f"unconfirmed BandLab feature named without a hedge: '{ctx.strip()}'")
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
    rk = raw("scene")
    need_all(rk, "scene page", ("Step 1: spot the scene", "invented, silent scene", "The seven segments", "What happens (no sound is described)", "If your teacher gives you a clip",
                                "Answers: 1. 6 bars (bars 5 to 10). 2. F, Dialogue (bars 20 and 21). 3. D, Stillness (bar 15).", "Check my understanding",
                                "24 bars × 2 s = 48 s at 120 BPM"))
    for nm, lt, a, z, nb in SECTIONS:
        row = f"{lt} {nm} {nb} {a}–{z} {fmt(bar_start(a))} {fmt(bar_start(z + 1))}"
        if row not in rk:
            errs.append(f"scene page: segment row '{row}' is not printed")
    rs = raw("spot")
    need_all(rs, "spot page", ("Step 1, part 2: spot it", "My spotting notes", "A bank of moods", "Silence and speech", "The big moment", "Check my spotting", "Mood (one word)"))
    rb = raw("hits")
    for bpm in TEMPOS:
        w = WANT_TEMPO[bpm]
        row = f"{bpm} {w[0]} {w[1]} {w[2]} {w[3]}"
        if row not in rb:
            errs.append(f"hit-point page: tempo row '{row}' is not printed")
    for (hn, t, what), (wn, wt, wb, wbar, wbeat) in zip(HITS, WANT_HITS):
        row = f"{hn} {t} {wb} {wbar} {wbeat} {what}"
        if row not in rb:
            errs.append(f"hit-point page: hit row '{row}' is not printed")
    need_all(rb, "hit-point page", ("Step 2: map time to bars", "Beat = 60 ÷ BPM s", "Bar = 4 beats = 240 ÷ BPM s", "Beats since the start = seconds ÷ beat", "21 s ÷ 0.5 = 42 beats = 10 bars and 2 beats, so bar 11, beat 3",
                                    "Answers: 1. Bar 16, beat 3 (62 beats). 2. 2.4 s (240 ÷ 100). 3. 20 bars (48 ÷ 2.4).", "Every hit point lands exactly on a beat at 120 BPM", "My own hit points", "Check my timing"))
    rg = raw("plan")
    need_all(rg, "plan page", ("Step 3: plan your cues", "My cue and layer plan", "My motif", "Add it up", "(24 needed)", "The plan rules", "returns at least three times", "fewest layers", "One thing I want a listener to notice"))
    rf = raw("build")
    need_all(rf, "build page", ("Step 4: build your sounds", "Step 5: place and sync", "Step 6: mix and export", "write each cue’s name above its bars", "Build", "Place and sync", "Dialogue test and mix", "Export",
                                "Answers: 1. Bar 8, beat 1 (28 beats). 2. 96 beats (24 bars × 4). 3. It starts at 38 s (bar 20) and ends at 42 s, where bar 22 starts."))
    rx = raw("example")
    need_all(rx, "worked example", ("an invented plan on paper", "0.5 seconds", "2 seconds", "bar 11, beat 3, 21 seconds", "bar 13, 24 seconds", "bar 15, 28 seconds", "bars 20 and 21, 38 to 42 seconds", "bar 24, 46 seconds",
                                    "copies someone else’s music", "The layer map", "Layers playing in each segment: 1, 3, 4, 0, 2, 1, 4"))
    for i, (nm, lt, a, z, nb) in enumerate(SECTIONS):
        row = f"{lt} {nm} {a}–{z} {nb} {fmt(bar_start(a))} {layers_of(i)}"
        if row not in rx:
            errs.append(f"worked example: cue row '{row}' is not printed")
    rr = raw("logicref")
    need_all(rr, "BandLab quick reference", ("loop library", "Virtual Instruments", "Metronome", "tempo range", "Slice", "Rename Region", "Copy", "Mixdown As", "Download", "Snap to Grid", "Time Signature", "markers", "if your version"))
    up = open(os.path.join(HERE, "UPLOAD.md"), encoding="utf8").read()
    errs += step_ref_errors(up, "UPLOAD.md")
    errs += count_claim_errors([("UPLOAD.md", up)])
    if "Grades 8-12" not in up or "`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade`" not in up:
        errs.append("UPLOAD.md: grades 8-12 in the description and the four grade slugs in section 3")
    if "no audio" not in up.lower() or "Open questions" not in up or "SOURCES.md" not in up:
        errs.append("UPLOAD.md: must say no audio is included, point to SOURCES.md and list the open questions")
    if re.search(r"\bAI\b", up) or "AI tools" in up or re.search(r"handmade|hand-checked|classroom-tested|generated", up, re.I):
        errs.append("UPLOAD.md: no AI wording, no 'generated' and no handmade claims")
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
    for d_ in DESC_MUST:
        if d_.lower() not in up.lower():
            errs.append(f"UPLOAD.md: description must say '{d_}'")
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
    src = os.path.join(HERE, "SOURCES.md")
    if not os.path.exists(src):
        errs.append("SOURCES.md is required (BandLab features and their help pages)")
    else:
        stxt = open(src, encoding="utf8").read()
        if "| Feature as written in the kit |" not in stxt or stxt.count("\n|") < 12:
            errs.append("SOURCES.md: needs the feature / page consulted / what it confirms table")
    for gone in ("QA.md",):
        pass
    errs += hero_layout_errors()
    return errs


def hero_layout_errors():
    """Cover and thumbnails: the mini mock-ups never overlap the hero (checked from the built HTML boxes)."""
    errs = []
    js = D.write("hero.js", r"""
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1000, height: 1000 } });
  await page.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  const res = await page.evaluate(() => {
    const hero = document.querySelector('[data-hero]');
    if (!hero) return { hero: null };
    const h = hero.getBoundingClientRect();
    const out = [];
    document.querySelectorAll('.shot, .rib').forEach(el => {
      const r = el.getBoundingClientRect();
      const ox = Math.min(h.right, r.right) - Math.max(h.left, r.left), oy = Math.min(h.bottom, r.bottom) - Math.max(h.top, r.top);
      if (ox > 0 && oy > 0) out.push(el.className + ' overlaps the hero by ' + Math.round(ox) + 'x' + Math.round(oy));
    });
    return { hero: [h.left, h.top, h.right, h.bottom], out };
  });
  require('fs').writeFileSync(process.argv[3], JSON.stringify(res));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
""")
    html = os.path.join(D.build_dir(), "cover.html")
    if not os.path.exists(html):
        return ["build/cover.html missing: run python3 gen.py first"]
    out = os.path.join(D.build_dir(), "hero-boxes.json")
    subprocess.run(["node", js, html, out], check=True, env=D.node_env())
    r = json.load(open(out))
    if not r.get("hero"):
        errs.append("cover: the hero art is not marked data-hero")
    for o in r.get("out", []):
        errs.append("cover: " + o)
    return errs


def check_summary():
    return ("the scene card (seven segments, hand-typed bars, first and last bars and start seconds; 24 bars = 96 beats = 48 s at 120 BPM, 2 s a bar); the six hit points (seconds to beats, bar and beat by exact fractions, "
            "an independent float method and hand-typed values; each inside its segment; all on a beat at 120 BPM); the dialogue window (bars 20 and 21, 38 to 42 s); seconds per beat and per bar, bars in 48 s and hit points on a beat at four tempos "
            "(exact fractions, an independent float method and hand-typed values); the worked example's layer plan (counts 1, 3, 4, 0, 2, 1, 4; silence in segment D; the fewest layers in the dialogue window; the motif at least three times); "
            "the motif C D E G and its tense version; the scene map and layer map recounted from the data; 'Step N' references, page references and class badges agree with the plan; every drawing renders alone on a transparent ground with no ink at its edges; "
            "the hero art is the art session's file, unchanged, with clear padding, and no mock-up overlaps it; footer gap and dark-box padding on pages and slides; edges of cover.png and previews clear; "
            "no audio, video, film clip, lyrics, existing score or student work; BandLab named only as a compatibility word, with no logo, screenshot or endorsement claim, no numeric Studio limit, and no unconfirmed feature (video track, markers) named without a hedge; "
            "SOURCES.md has the table; no AI wording and no 'generated'; grades 8-12 text with four grade slugs 9th-12th; tags and subjects are not headings; no 'what changed' page (ORIGINAL); outputs newer than gen.py.")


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
    PROJ_SIZE = 12.0
    try:
        return D.proj2_page(n, wm)
    finally:
        PROJ_SIZE = old


PAGES["proj2"] = proj2_roomy




















# ================================================================ UPLOAD.md, written by gen.py so every number matches the build
def write_upload():
    np_, ns = len(PLAN), len(SLIDES)
    n_teacher = (PLAN.index("example") + 1) - 1
    n_student = (PLAN.index("reflect") + 1) - (PLAN.index("scene") + 1) + 1
    assert 2 + n_teacher + n_student == np_, "page-count list must total the PDF"
    nt = len(LISTING_TITLE)
    desc = (f"{DESC_START} students score a 48-second silent scene in BandLab’s free web-based Studio, working from an original scene card, “The Package”. In this {CLASSES}-class-period project they do the spotting (where the music comes in, "
            f"goes out and what mood it needs), turn six hit-point times into bars and beats at 120 BPM, plan cues and a layer plan around a four-note motif, build the music from BandLab’s loops and instruments, place every hit point, "
            f"and leave a quiet window for the dialogue. A first mix and an exported mixdown finish the project, and a short talk and a reflection close it.\n\n"
            f"Short on a tech project that runs in a browser? Everything students need is the Studio, headphones and the printed pages. There is no audio and no video in this resource and no film to license: you read the scene card aloud, "
            f"and students spot it, plan every cue on paper, and then make every sound themselves. BandLab’s public help pages do not describe a picture track, so the project never needs one; if you want a moving picture, "
            f"use a short silent clip that is yours to share and the same sheets.\n\n"
            f"Every number is worked out and checked: a beat at 120 BPM is 60 ÷ 120 = 0.5 seconds, a bar is 2 seconds, so the scene is 24 bars, and the six hit points land on bars and beats such as 21 seconds = bar 11, beat 3 and 24 seconds = bar 13, beat 1. "
            f"A tempo table shows why 120 BPM puts every hit point on a beat and other tempos do not. The steps are written for BandLab’s Studio (the loop library, virtual instruments and the MIDI editor, the tempo settings, placing, copying and slicing regions, renaming regions, volume, pan and optional automation, "
            f"and the Download and Mixdown As menu); where a control may sit somewhere else in your version, the pages say “if your version has it”. The music ideas (spotting, hit points, mood, a motif, room for dialogue) carry over to other music software.\n\n"
            f"WHAT'S INCLUDED (ZIP: {np_}-page PDF = 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page, plus {ns}-slide intro deck as .pptx and PDF)\n"
            f"• Teacher pages: how to use, project overview, setup (with a tempo check box and a note on the picture), a {CLASSES}-class pacing guide with the deck slides for each class, two pages of teacher notes (struggles, variations, resources, grading), a BandLab quick reference and a worked example with its layer map, cue times and hit points ({n_teacher} pages)\n"
            f"• Student pages: a scene card (the seven segments and six hit points on a 24-bar map), a spot page (mood and music in and out for every segment), a hit-point page (time to bar and beat, a tempo table, practice questions with answers), "
            f"a plan page (a blank cue and layer plan, the motif and the rules to check), a build page (a blank 24-bar strip, build, place, dialogue test, mix and export checklists), the 3-page project sheet (overview, goals, vocabulary, requirements, steps, tips, submission checklist), "
            f"the /{RUBRIC_TOTAL} rubric, a vocabulary page, a feedback planner and a reflection page ({n_student} pages)\n"
            f"• Teacher-presented intro deck, {ns} slides with speaker notes on every slide: sound off then on, what a score does, the scene card, bars and beats, planning, the motif, the BandLab steps, placing hit points, room for dialogue, mixing, what to turn in and the rubric\n\n"
            f"THE FOUR CLASS PERIODS\n"
            f"• Class 1: spot the scene and turn picture times into bars and beats\n"
            f"• Class 2: plan the cues, the motif and the layers, then start building in BandLab\n"
            f"• Class 3: place the hit points, leave room for the dialogue, mix and export a mixdown\n"
            f"• Class 4: present, give feedback and reflect\n\n"
            f"WHAT STUDENTS LEARN\n"
            f"• Spotting and mood: where music starts and stops, and what it should do for the story\n"
            f"• Sync: turning seconds into bars and beats, and placing a hit point on the right beat\n"
            f"• A motif and layers: one short tune in new moods, and building to a climax and back\n"
            f"• A dialogue-safe mix: take layers away before turning anything down, and test with a line read aloud\n\n"
            f"GOOD TO KNOW\n"
            f"• There is no audio, no video, no film clip, no loops, no instruments, no lyrics, no existing score, no BandLab project files and no student work. The scene, the dialogue and the motif are original and students make every sound themselves\n"
            f"• Needs BandLab’s Studio in a web browser, a BandLab account for each student (check what your school allows) and headphones; nobody has to read notation. Features are written from BandLab’s public help pages and blog and the pages ask you to try each step in your own version first; some features can need a paid Membership on some accounts, so check what your students can use\n"
            f"• Rubric: 5 categories scored 1-5, /{RUBRIC_TOTAL}; the final grade is the average of the student's and the teacher's score\n"
            f"• Grades 8-12; 4 class periods; music technology, general music and music production classes\n"
            f"• The deck uses the free Oswald and Source Sans 3 fonts (built into Google Slides); install them for PowerPoint or Keynote, or present the PDF copy, which shows the intended look\n"
            f"• Every student page prints well in black and white\n\n"
            f"BandLab is a trademark of its owner, named only to describe compatibility. This resource is not affiliated with or endorsed by BandLab, and it contains no BandLab logos or screenshots.\n\n"
            f"Part of the Hudson Beat BandLab project series\n"
            f"Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this\n"
            f"Follow the Hudson Beat store for new music resources every week")
    md = f"""# UPLOAD: Film Scoring in BandLab, original music for visual media project (TpT 161)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`. This file is written by `gen.py`; edit the text there.

**Files to attach**
- Resource (digital download): `{SLUG}.zip`. It holds three files in a folder "{ZIP_DIR}":
  - `{SLUG}.pdf`: the teacher and student resource, {np_} pages, US Letter portrait.
  - `{SLUG}-intro-deck.pptx`: the teacher-presented intro deck, {ns} slides (16:9), speaker notes and a Class badge on every slide (the four-classes slide carries "Classes 1-4").
  - `{SLUG}-intro-deck.pdf`: a PDF copy of the deck, {ns} pages.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages.

TpT takes one product file, so the PDF, the .pptx and the deck PDF go up together as the ZIP (`files.product` in tpt.json; `zip_contents` lists what is inside). **No audio, video, film clips, lyrics, existing scores, recordings, loops, instruments, presets, logos, screenshots, student work or BandLab project files are in the ZIP.** The ZIP is small, so it is committed like 138 (no `build-product.py` needed).

**Page count, adding up to the PDF:** 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page = {np_} pages; plus {ns} slides = {np_ + ns} for TpT's "Number of pages or slides".

## 1. Title

```
{LISTING_TITLE}
```
({nt} characters; the limit is 80.) "BandLab" opens the title (within the first 30 characters), as a compatibility word only; the plain search phrases follow ("Film Scoring", "Music for Video", "Hit Points", "Mix"). The 8 in "Gr 8-12" is in the title because the four grade boxes are 9th-12th. No season word.

## 2. Description

```
{desc}
```

## 3. Grades

9th, 10th, 11th, 12th (`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade` in tpt.json). TpT allows four grade levels and the project is written for grades 8-12 (the queue line), so the four highest levels are boxed and the title, description and cover say "Grades 8-12".

## 4. Subjects and tags

- Subjects in tpt.json: {"; ".join(SUBJECTS)} (all are in `tpt/SUBJECT-OPTIONS.json` and none is a heading)
- Tags in tpt.json: {", ".join(TAGS)} (six exact entries of `tpt/TAG-OPTIONS.json`, checked with `tools/tpt-validate.py`; the limit is 6).
- Formats: PDF (add PowerPoint or ZIP if TpT offers it)
- Answer key: left out of tpt.json (the practice answers are printed under each "Try it" box and the worked example gives the cue start times and the layer counts)

## 5. Resource type

- Unit Plans
- Projects
- PowerPoint Presentations

## 6. Standards (optional)

National Core Arts Standards, Music (Music Technology): MU:Cr2.1, MU:Cr3.1, MU:Pr6.1, MU:Re7.2. Tag only if it matches how the teacher uses it.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. Set by the queue ($8, evergreen) for a project with {np_} pages + {ns} slides, a scene card with a 24-bar map and six computed hit points, a tempo table, a layer plan and a worked example.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the {CLASSES}-class pacing guide, the scene card, the hit-point page and the build page. "Number of pages or slides" is {np_ + ns} ({np_} pages + {ns} slides).

## 9. Before you click publish

- [ ] **Needs QA approval first.** This is a new project (not yet on TpT); the Manager releases it only after a QA `**Verdict: APPROVED**`. Evergreen: no season rule.
- [ ] Cover and previews show "HUDSON BEAT" in type; PDF footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] No school name, logo, student names or work, audio, video, film clip, lyrics, recording, BandLab logo, BandLab screenshot or project file anywhere (`gen.py --check` scans every output and every file in this folder). BandLab is named only as a compatibility word and the terms page and the quick reference say it is not affiliated with or endorsed by BandLab. The scene, its dialogue lines and the motif are original; no film, show, game or score is named.
- [ ] **Every BandLab feature is sourced or hedged.** SOURCES.md lists each feature named (the tempo and metronome settings, the Time Signature setting, the loop library (BandLab Sounds, Loop Packs, Browse Loops), Virtual Instruments and the MIDI editor, the Drum Machine, Snap to Grid, copying and looping regions, the Cycle bar, Slice, Rename Region, volume, pan, automation, fades, Download and Mixdown As) with the BandLab page consulted and what it confirms, in the format of 148's SOURCES.md. Section markers and a video track were searched for and not confirmed, so neither is claimed: hit points are labeled by renaming regions (web) and on the printed strip, and the picture is a scene card read aloud.
- [ ] **Numbers checked (all recomputed in `gen.py --check`).** Beat = 60 / BPM, bar = 240 / BPM: at 120 BPM a beat is 0.5 s and a bar 2 s. The scene is 4 + 6 + 4 + 2 + 3 + 2 + 3 = 24 bars = 96 beats = 48 s, with segments starting at 0, 8, 20, 28, 32, 38 and 42 s. The hit points are at 8, 21, 24, 28, 38 and 46 s = bar 5 beat 1, bar 11 beat 3, bar 13 beat 1, bar 15 beat 1, bar 20 beat 1 and bar 24 beat 1. The tempo table (90, 100, 120, 140 BPM) gives 18, 20, 24 and 28 bars and 5, 2, 6 and 2 hit points on a beat. The example layer counts are 1, 3, 4, 0, 2, 1, 4.
- [ ] **Original project.** Built with `ORIGINAL = True` in this folder's copy of the builder (`dmp2.py`, copied from the BandLab sibling 142 so the kit can say BandLab and list grades 8-12; the shared copy is untouched): no "what changed" page and no disclosure line. The reflection page is the shared Reflection element, scored in the rubric's "Presentation & Reflection" row. The pedagogy follows the Logic original 017 (spotting, hit points, mood, sync, mix), rebuilt for BandLab features only; no step from another program appears.
- [ ] **Art.** The hero is the art session's clapperboard-and-headphones file (`tpt/_art/next/film-scoring-in-bandlab/hero.png`, variant 2), copied unchanged to `art/hero.png` and logged in `tpt/_art/USAGE.md`; the cover and the deck show its whole drawn area, and `gen.py --check` proves the file is unmodified and that no mock-up overlaps it.
- [ ] **Open questions for the owner:** (1) **Grades.** TpT allows four boxes, so tpt.json lists 9th-12th (as the brief says) while the title and text say 8-12; say if you want 8th boxed instead of 12th. (2) **No video track.** BandLab's help does not document a picture track, so students score a printed scene card read aloud; say if you want a live check of the Studio for video import before listing. (3) **Free account.** The description says BandLab's Studio is free and needs an account for each student; one source suggested that the Drum Machine and the Sampler need a paid Membership, so the kit makes both optional and says some features can need a Membership on some accounts; please confirm against a student account. (4) **Markers.** Not confirmed in BandLab's help, so hit points are labeled with Rename Region (web Studio) and on the printed strip. (5) **Series line.** The closing line says "Part of the Hudson Beat BandLab project series"; no bundle is promised.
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
    """Cover: a full-width slate block with a left-aligned title at the bottom; the hero art (whole, unmodified) top right; a page mock-up top left and two ribbons, all clear of the hero."""
    band = D.sq_band().replace(" · ", " <em>·</em> ")
    s = SQ_COVER
    inner = (
        # the colour block behind the title, edge to edge
        f'<div style="position:absolute;left:26px;right:26px;top:604px;height:312px;background:{ACCENT}"></div>'
        # the hero art, whole, on the white ground
        f'<div data-hero="1" style="position:absolute;left:340px;top:92px;width:630px">{D.body_svg(hero_body())}</div>'
        # a real page, slightly rotated, fully on the white ground and clear of the hero
        f'<div class="shot" style="position:absolute;left:52px;top:86px;width:236px;transform:rotate(-3deg);box-shadow:5px 5px 0 rgba(0,0,0,.35)"><img src="scene.png"></div>'
        # two callout ribbons, clear of the hero above and at least 40 px clear of the title block below
        f'<div class="rib" style="left:52px;top:478px;font-size:27px;transform:rotate(-2deg)">{len(SLIDES)}-slide deck included</div>'
        f'<div class="rib" style="left:52px;top:524px;font-size:27px;background:{ACCENT};border:3px solid #000;transform:rotate(-2deg)">{CLASSES} class periods</div>'
        # the title block, white on the colour block, left-aligned
        f'<div style="position:absolute;left:62px;right:50px;top:622px;text-align:left;color:#fff">'
        f'<div class="hd" style="font-size:{s["a"]}px;text-align:left;letter-spacing:.06em">{COVER_A}</div>'
        f'<div class="hd" style="font-size:{s["b"]}px;margin-top:6px;text-align:left">Film Scoring</div>'
        f'<div class="sub" style="font-size:{s["c"] + 6}px;text-align:left;margin-top:10px">Spot it · hit points · room for dialogue</div>'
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
    steps = [("1", "Spot the scene", "spot.png", "Mood, music in and out"),
             ("2", "Find the hit points", "hits.png", "Seconds to bars and beats"),
             ("3", "Build and mix", "build.png", "24 bars, 48 seconds")]
    cols = ""
    for i, (n, t, img, cap) in enumerate(steps):
        x = 30 + i * 322
        cols += (f'<div style="position:absolute;left:{x}px;top:252px;width:298px">'
                 f'<div style="display:flex;gap:12px;align-items:center;height:84px"><div class="stepn">{n}</div><div class="hd" style="font-size:27px;text-align:left;white-space:normal;line-height:1.02">{t}</div></div>'
                 f'<div class="shot" style="margin-top:20px;margin-right:10px"><img src="{img}"><div class="swm" style="font-size:40px">PREVIEW</div></div>'
                 f'<div class="sub" style="font-size:27px;margin-top:24px;line-height:1.15;white-space:normal;font-weight:400">{cap}</div></div>')
    call = (f'<div style="position:absolute;left:44px;right:44px;top:830px;background:{ACCENT};border:3px solid #000;border-radius:14px;color:#fff;text-align:center;padding:10px 0 12px">'
            f'<div class="hd" style="font-size:34px">Also: scene card, rubric and {len(SLIDES)} slides</div></div>')
    inner = f'<div style="position:absolute;left:0;right:0;top:64px;text-align:center">{D.sq_head(2)}</div>' + cols + call
    return _sq2(inner, SQ_BANDS[2])


def preview2_3(imgs):
    """Thumbnail 4: what is included: three pages side by side, each whole, and a deck slide with the list."""
    items = ("Scene, spot, hit-point, plan and build pages", "Scene map and worked example", f"{len(SLIDES)}-slide intro deck, .pptx + PDF", "No audio or video files")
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
