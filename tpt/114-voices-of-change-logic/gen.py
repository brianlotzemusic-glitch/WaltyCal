#!/usr/bin/env python3
"""Logic Pro project kit: Voices of Change, spoken word over a music bed (TpT 114): the teacher resource, the intro deck and the listing files.

    python3 gen.py            build everything into this folder (also writes UPLOAD.md)
    python3 gen.py --lowres   same, but square images at scale 1 and small page shots (self-check only; --check rejects it)
    python3 gen.py --check    verify content and layout: the timing table (beat, bar, 20 bars, the 16-bar voice window and the words that fit at 125 words per minute at five tempos, exact fractions against hand-typed
                              values), the pace tables (seconds, bars and words at five speaking speeds), the worked example (84 words in five phrases counted from the text, the timeline in seconds and bars, five
                              phrases that fit the 48-second voice window), decibels to amplitude (10^(dB/20)) at six levels, the high-pass filter at five frequencies (12 dB per octave), the compressor's
                              output and gain reduction at five input levels for 4:1 and 2:1 (threshold -18 dB), the ducking levels (bed -12 dB to -18 dB, half the amplitude), the note lengths for the release
                              time, the 20-bar map recounted in its drawing (3 sections, 2 + 16 + 2 bars, five voice phrases), 'Step N' references, class badges, page references computed from the plan, drawings
                              rendered alone on a transparent ground (no ink within 4 px of the edge), the hero art used whole, files, fonts, fit and overlap, dead space, footer gap, black-box padding, cover and
                              preview edges, banned strings, tpt.json and UPLOAD.md

An ORIGINAL Hudson Beat project (dmp2.ORIGINAL = True, like 063 to 105). Students write or choose about 100 words (their own words or a public-domain text first published in 1930 or earlier), record them
as spoken word in Logic Pro, clean the voice with EQ and a compressor, build a music bed and duck it under the voice (side chain or automation), then mix and bounce a 60-second piece at 80 BPM. No audio ships.
No speech, song or recording is named or quoted; no speech by Dr. King is used (those speeches are protected by copyright). The hero is the pre-made microphone art from tpt/_art/library (art/hero.png).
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

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "_dmp2_common"))
import dmp2 as D  # noqa: E402

ORIGINAL = True
SLUG = "voices-of-change-spoken-word"
TITLE = "Voices of Change"
ACCENT = "#2F7FB8"          # this product's single accent: icy blue, a shade deeper than the hero art's blue so small labels read
ACC_LIGHT = "#DCEBF6"
PRICE = "8.00"
CLASSES = 3
GRADES_TEXT = "9–12"
GRADE_SLUGS = ["9th-grade", "10th-grade", "11th-grade", "12th-grade"]
TAGS = ["Martin Luther King Day", "Winter", "Project-based Learning", "Projects", "Career and Technical Education", "Activities"]     # exact entries of tpt/TAG-OPTIONS.json, none a heading
SUBJECTS = ["Music", "Music Composition", "Computer Science - Technology"]     # all in SUBJECT-OPTIONS.json, none a heading
ANSWER_KEY = None
LISTING_TITLE = "Logic Pro Spoken Word Project | Voice, EQ, Compressor & Ducking | Gr 9-12"
DESC_START = "Spoken word project for high school music technology:"
DESC_MUST = ["Voices of Change", "spoken word", "public domain", "1930 or earlier", "own words", "high-pass", "compressor", "side chain", "ducking", "80 BPM", "20 bars", "60 seconds", "no audio"]
ZIP_DIR = "Voices of Change - Hudson Beat"
ZIP_DATE = (2026, 12, 5, 12, 0, 0)
TYPE = "Original Project"
PROJ_LINE = "Music Technology | <i>Spoken word over a music bed, 20 bars at 80 BPM</i> | 3 class periods"
DECK_STRAP = "Spoken word over a music bed"
REFLECT_ROW = "Plan &amp; Reflection"
# split so this file never contains them (the --check scan reads every file in this folder)
BANNED_EXTRA = ["Rud" + "olph", "Fro" + "sty", "Gri" + "nch", "Santa Claus " + "Is", "Jingle Bell " + "Rock", "Feliz " + "Navidad",
                "Mari" + "ah Carey", "Spoti" + "fy", "You" + "Tube", "Home " + "Alone", "Nin" + "tendo", "Ro" + "land",
                "Star " + "Wars", "Hans " + "Zimmer", "John " + "Williams", "Harry " + "Potter", "Pix" + "ar", "Lord of the " + "Rings",
                "Ak" + "ai", "Ab" + "leton", "FL " + "Studio", "Sound" + "Cloud", "Tik" + "Tok", "Spl" + "ice", "Ser" + "um", "Ama" + "zon",
                "Hallm" + "ark", "Day" + "tona", "Mas" + "sive", "Sylen" + "th", "Vit" + "al", "Dia" + "na", "Omni" + "sphere", "Auld " + "Lang", "Pro" + "phet",
                "Mini" + "moog", "Jun" + "o", "Ober" + "heim", "I have a " + "dream", "Bir" + "mingham", "Lorraine " + "Motel", "Pro " + "Tools", "Audi" + "tion", "Ban" + "dLab",
                "Pod" + "cast", "Ted" + "x", "TED " + "Talk", "Obam" + "a", "Chat" + "GPT", "Ale" + "xa", "Si" + "ri"]

# ================================================================ page plan (cover, teacher pages 2-9, student pages 10-23, terms 24)
PLAN = ["cover", "howto", "overview", "setup", "pacing", "tn1", "tn2", "logicref", "example", "example2",
        "text", "pace", "record", "voicefx", "comp", "bed", "duck", "proj1", "proj2", "proj3", "rubric", "vocab", "present", "reflect", "terms"]


def pg(k):
    return PLAN.index(k) + 1


# ================================================================ the arithmetic (exact fractions; every number is verified in --check)
BPM = 80                                    # the project's tempo
TEMPOS = (60, 70, 80, 90, 100)              # the timing table's rows
BEATS_BAR = 4
BARS = 20                                   # the piece is 20 bars long: 60 seconds at 80 BPM
INTRO_BARS = 2                              # bars 1-2: the bed alone
VOICE_FROM, VOICE_TO = 3, 18                # the voice window: bars 3-18, 16 bars
OUTRO_FROM, OUTRO_TO = 19, 20               # bars 19-20: the bed alone, fading out
WPM = 125                                   # the model speaking speed: words per minute
WPM_ROWS = (100, 115, 125, 140, 150)
F = Fraction


def spb(bpm):
    """Seconds per beat = 60 / BPM."""
    return F(60, bpm)


def bar_len(bpm):
    """Seconds per bar of 4/4 = 240 / BPM."""
    return BEATS_BAR * spb(bpm)


def piece_len(bpm):
    """Seconds for the 20 bars = 4800 / BPM."""
    return BARS * bar_len(bpm)


def window_len(bpm):
    """Seconds of the 16-bar voice window = 3840 / BPM."""
    return (VOICE_TO - VOICE_FROM + 1) * bar_len(bpm)


def voice_start(bpm):
    return (VOICE_FROM - 1) * bar_len(bpm)


def words_fit(bpm, wpm=WPM):
    """Whole words that fit the voice window at wpm words per minute."""
    return math.floor(window_len(bpm) * wpm / 60)


def speak_secs(words, wpm=WPM):
    """Seconds to say `words` words at `wpm` words per minute = words x 60 / wpm."""
    return F(words) * 60 / wpm


def rnd(x, nd):
    """Round half up (a 5 rounds up) to nd decimals, on exact fractions."""
    s = F(10) ** nd
    return F(math.floor(F(x) * s + F(1, 2)), 1) / s


def dec(x, nd):
    return f"{float(rnd(x, nd)):.{nd}f}".replace("-", "−")


def fmt(x):
    x = float(x)
    x = round(x + 1e-9, 4)
    return f"{x:.0f}" if x == int(x) else f"{x:g}"


def secs(x):
    """Seconds to 3 decimals without trailing zeros but never fewer than 1 decimal."""
    v = rnd(F(x), 3)
    s = f"{float(v):.3f}".rstrip("0")
    return s + "0" if s.endswith(".") else s


def padded(body, W, H, M=10):
    """Wrap a drawing's body with M units of clear padding on all four sides (wider than the thickest outer stroke), so no edge pixel is ever inked."""
    return f'<g transform="translate({M},{M})">{body}</g>', W + 2 * M, H + 2 * M


# ---- decibels: amplitude ratio = 10^(dB / 20)
DB_ROWS = (0, -3, -6, -12, -18, -24)


def amp(db):
    return 10 ** (db / 20)


# ---- the high-pass filter: an example 2-pole high-pass at 80 Hz, magnitude 1 / sqrt(1 + (fc / f)^4), i.e. 12 dB per octave below the cutoff
HP_FC = 80
HP_ROWS = (20, 40, 80, 160, 320)


def hp_db(f, fc=HP_FC):
    return -10 * math.log10(1 + (fc / f) ** 4)


# ---- the compressor: threshold -18 dB; above it the output rises 1 dB for every `ratio` dB in
COMP_T = -18
COMP_IN = (-18, -14, -10, -6, -2)


def comp_out(x, ratio, t=COMP_T):
    return x if x <= t else t + (x - t) / ratio


def comp_gr(x, ratio, t=COMP_T):
    return x - comp_out(x, ratio, t)


# ---- the levels of the model mix (dB; the peaks of each track)
VOICE_PEAK = -6                  # the voice's peaks on its meter
BED_ALONE = -12                  # the bed's level in the intro and the outro
DUCK_DB = 6                      # the bed goes down by 6 dB while the voice speaks
BED_UNDER = BED_ALONE - DUCK_DB  # -18 dB
CEILING = -1                     # the master's peaks stay below -1 dBFS


# ---- the note lengths: the ducking release time
NOTE_VALUES = [("Quarter note (1 beat)", F(1)), ("Eighth note", F(1, 2)), ("Sixteenth note", F(1, 4))]

# ---- the worked example: an invented student text (the student's own words), five phrases, spoken at 125 words per minute with a 2-beat pause between phrases
EX_PHRASES = [
    "Every morning I watch my neighbors hurry across a wide street built for speed, not for people.",
    "A street is a choice, and choices can change when enough of us decide to speak up.",
    "So I wrote down what I see, I asked my friends what they see, and we counted.",
    "Counting is how one small voice becomes a bigger one, because numbers are hard to ignore.",
    "Change starts when one person says it out loud, and then the next one says it too.",
]
EX_COUNTS = [len(p.split()) for p in EX_PHRASES]
EX_WORDS = sum(EX_COUNTS)                               # 84
PAUSE_BEATS = 2                                         # between phrases
PAUSE_S = PAUSE_BEATS * spb(BPM)                        # 1.5 s


def ex_timeline(bpm=BPM, wpm=WPM):
    """[(start s, end s)] of each phrase: the first starts at the top of the voice window, each next one after a pause of 2 beats."""
    t = voice_start(bpm)
    out = []
    for i, w in enumerate(EX_COUNTS):
        out.append((t, t + speak_secs(w, wpm)))
        t = out[-1][1] + PAUSE_BEATS * spb(bpm)
    return out


EX_TIME = ex_timeline()
EX_END = EX_TIME[-1][1]                                 # 52.32 s
SECTIONS = [("INTRO", 1, 2), ("VOICE", 3, 18), ("OUTRO", 19, 20)]
LANES = [("KEYS", 1, 20), ("DRUMS", 3, 20), ("VOICE", 3, 18), ("BED LEVEL", 1, 20)]

# ================================================================ public-domain texts (first published in 1930 or earlier; QA.md lists each year and source)
PD_TEXTS = [("Thomas Jefferson and others", "Declaration of Independence", "1776", "Opening paragraphs"),
            ("Elizabeth Cady Stanton and others", "Declaration of Sentiments", "1848", "Seneca Falls; a short passage"),
            ("Frederick Douglass", "“What to the Slave Is the Fourth of July?”", "1852", "A speech; one short passage"),
            ("Walt Whitman", "“I Hear America Singing”", "1860", "A short poem, from Leaves of Grass"),
            ("Abraham Lincoln", "Gettysburg Address", "1863", "Five versions: say which you used"),
            ("Abraham Lincoln", "Second Inaugural Address", "1865", "A speech; one short passage"),
            ("Emma Lazarus", "“The New Colossus”", "1883", "A sonnet of 14 lines"),
            ("Paul Laurence Dunbar", "“Sympathy”", "1899", "A poem, from Lyrics of the Hearthside"),
            ("W. E. B. Du Bois", "The Souls of Black Folk", "1903", "A book; one short passage")]

# ================================================================ the project text (original; students read these pages)
THEME = ("Spoken word is language performed out loud: the words matter, and so do the pace, the pauses and the sound of the voice. Students choose about 100 words, either their own words or a text that is in the public domain "
         "(first published in 1930 or earlier), and record them in Logic Pro. They shape the voice with a high-pass filter and a compressor, build a music bed that stays out of the way, and duck the bed under the voice "
         "so every word can be heard. The result is a 60-second piece at 80 BPM. Students make every sound themselves, so no existing recording is used anywhere in the project.")
THEME_NOTE = ("Martin Luther King Jr. Day, the third Monday in January, is the occasion for this project, not its content. The skills are the same on any day and for any voice. "
              "Dr. King’s speeches are protected by copyright, so this kit does not use or quote them; students speak in their own words or use a public-domain text (page @TEXT). "
              "Nobody is asked to share a personal story, and a student who would rather not record their own words can use a public-domain text. This kit is not affiliated with any organization or estate.")
OVERVIEW = ("Record spoken word in Logic Pro and put it over a music bed. Students choose about 100 words, their own or from a public-domain text, work out how long they take to say at their own speaking speed, "
            "record several takes and comp the best phrases together. They set a high-pass filter and a compressor on the voice and write down the numbers. Then they build a simple music bed with Session Players or Apple Loops "
            "that come with Logic, and duck it under the voice with a side chain on a compressor (or with volume automation), mix, and bounce a piece of 20 bars at 80 BPM that lasts 60 seconds: "
            "two bars of bed, 16 bars of voice over bed, and two bars of bed fading out. Nobody needs to read music.")
GOALS = ["Choose or write about 100 words, own or public domain, and work out how many seconds and bars they take at a chosen speaking speed",
         "Record several takes of the voice in Logic Pro, comp the best phrases together and trim the edges",
         "Clean the voice with a high-pass filter and a compressor, and say what each one does in decibels and hertz",
         "Build a music bed that leaves room for the voice, duck it under the voice by about 6 dB, and bounce a 20-bar piece that is 60 seconds long at 80 BPM"]
VOCAB = [("Spoken word", "Words performed out loud, with pace, pauses and tone as part of the art"),
         ("Public domain", "A text whose copyright has ended, so anyone may use it; in the U.S. that means first published in 1930 or earlier"),
         ("Words per minute", "How many words a speaker says in a minute; seconds = words × 60 ÷ words per minute"),
         ("Comping", "Choosing the best parts of several takes and joining them into one performance"),
         ("High-pass filter", "A filter that turns down the lows below its cutoff, such as rumble under 80 Hz"),
         ("Compressor", "Turns down the loudest parts above a threshold, so the voice stays at a more even level"),
         ("Ducking", "Lowering the music while the voice speaks, often by a side chain on a compressor, and letting it rise again in the pauses"),
         ("Decibel (dB)", "A unit for level: every 6 dB is about half or double the amplitude")]
REQS = ["Set the project tempo to 80 BPM and fill in the timing page: one bar = 240 ÷ BPM s, 20 bars = 60 s (page @PACE)",
        "Choose about 100 words: your own words, or a public-domain text first published in 1930 or earlier, with its author, title and year (page @TEXT)",
        "Work out your speaking speed and how many seconds and bars your words take, with pauses (page @PACE)",
        "Record the voice in Logic Pro, keep the peaks below 0 dBFS and comp your best takes (page @RECORD)",
        "Set a high-pass filter and a compressor on the voice and write the numbers down (pages @VOICEFX and @COMP)",
        "Build a music bed, then duck it under the voice and mix a 20-bar piece (pages @BED and @DUCK)",
        "Present your piece and reflect on your choices (pages @PRESENT and @REFLECT)"]
FILE_NAME = "“Your Name – Voices of Change”"
STEP_NAMES = ["Choose your words", "Time your words", "Record the voice", "Clean up the voice", "Build the music bed", "Duck, mix and bounce", "Present &amp; get feedback"]
STEPS = ["<b>Choose your words</b> — Write about 100 words of your own, or pick a public-domain text first published in 1930 or earlier, and note its author, title and year (page @TEXT)",
         "<b>Time your words</b> — Read your words aloud with a timer, work out your words per minute and check that they fit the 16-bar voice window at 80 BPM (page @PACE)",
         "<b>Record the voice</b> — Set up an audio track, check your levels, record several takes and comp the best phrases together (page @RECORD; quick reference: page @LOGICREF)",
         "<b>Clean up the voice</b> — Set a high-pass filter and a compressor on the voice and write down the numbers you chose (pages @VOICEFX and @COMP)",
         "<b>Build the music bed</b> — Build a simple bed in Logic that leaves room for the voice and plan your 20 bars (page @BED)",
         "<b>Duck, mix and bounce</b> — Duck the bed under the voice, set the levels, check them with the checklist (page @DUCK) and bounce",
         "<b>Present &amp; get feedback</b> — Write three questions you want classmates to answer about your piece. Play it, point out the pauses and the ducking, "
         "and answer at least 2 of each classmate’s questions. Then reflect (page @REFLECT)."]
TIPS = ["Read your words aloud three times before you record, and mark where you breathe.",
        "Record a few seconds of the room first, so you can hear any hum or noise before you start.",
        "Change one setting at a time and listen after each change, so you know what it did.",
        "Keep the music bed simple: the voice is the main part, and the bed is there to support it."]
CHECK = ["Bounced .mp3 or .wav of your 20 bars, 60 seconds long at 80 BPM",
         "Zipped .logicx project file handed in",
         f"Files named correctly: {FILE_NAME}",
         "Your words, with the author, title and year if they are not your own, handed in",
         "Rubric self-score done (page @RUBRIC)",
         "I can say my tempo, my words per minute and how long my voice lasts"]
RUBRIC_NOTE = "Each category is scored 1–5. Score yourself first; the final grade is the average of your score and your teacher’s."
LEVELS = [1, 2, 3, 4, 5]
RUBRIC = [
    ("Words & Delivery", ["No words chosen", "Words chosen, but the source or the length is unclear", "About 100 words, own or public domain, at a steady pace",
                          "About 100 words, source named, pace and pauses fit the window", "Words and delivery that clearly work together, with purposeful pauses"]),
    ("Recording & Editing", ["No recording", "One take with noise or clipping", "A clean recording, trimmed",
                             "Takes comped into one clear performance; peaks below 0 dBFS", "A natural performance with clean edits and no clicks"]),
    ("EQ & Compression", ["No processing", "Filter or compressor used, settings not written down", "A high-pass filter and a compressor on the voice, with some numbers",
                          "Cutoff, threshold and ratio written down; the voice is even", "Settings that clearly fit the voice, explained with decibels and hertz"]),
    ("Music Bed & Ducking", ["No music bed", "A bed with no ducking, so the words are hard to hear", "A bed that sits under the voice most of the time",
                             "Bed ducked about 6 dB, with a fade-out; every word easy to hear", "A balanced mix in which the bed supports the voice and the ducking is smooth"]),
    ("Plan & Reflection", ["Plans, presentation or reflection missing", "Thin plan; little to say about choices", "Plan and reflection complete, with basic detail",
                           "Complete timing page and planning; thoughtful reflection", "Insightful reflection and a polished presentation"]),
]
RUBRIC_TOTAL = 25
RUBRIC_SHORT = ["Words and delivery that work together",
                "A natural, clean recording",
                "Settings that fit the voice",
                "A bed that supports the voice",
                "Insightful reflection and a polished presentation"]
RUBRIC_SLIDE_LINE = "Scored 1–5 · final grade = average of your score and mine, out of 25"
RUBRIC_ROW_PITCH = 0.86
RUBRIC_LINE_Y = 6.3

TN_REINFORCES = ("Teaches how to record, clean and mix a voice. Students choose about 100 words, time them, record several takes and comp them, shape the voice with a high-pass filter and a compressor, "
                 "build a music bed and duck it under the voice, all in Logic Pro, and they back every choice with a number: words per minute, seconds, decibels, hertz or a ratio.")
STRUGGLES = ["The voice is too quiet or distorted: check the input level while speaking, aim for peaks around −12 to −6 dB and keep them below 0 dBFS (pages @RECORD and @LOGICREF).",
             "The words do not fit the piece: recount the words, say them aloud with a timer and compare with the table (page @PACE).",
             "The voice sounds thin, boomy or harsh: check the high-pass cutoff and listen with and without the compressor before changing anything else (pages @VOICEFX and @COMP).",
             "The music covers the words: lower the bed first, then duck it by about 6 dB while the voice speaks, and check the pauses (pages @BED and @DUCK)."]
VAR_EASY = ("Use a shorter text of about 60 words and write 12 bars, copy the settings from the worked example on page " + str(pg("example2")) + " and change one control on each, and duck the bed with volume automation instead of a side chain.")
VAR_HARD = ("Add a second voice or a second text, for example a call and response, give it its own track and its own ducking, or change the tempo and work out the new bar, piece and voice-window times "
            "(page " + str(pg("pace")) + ").")
RESOURCES = [("Text and pace pages (pages @TEXT and @PACE)",
              "Rules for choosing words, nine public-domain texts with year and where to find them, the timing at five tempos and the seconds, bars and words at five speaking speeds."),
             ("Record and voice pages (pages @RECORD, @VOICEFX and @COMP)",
              "The signal chain, a decibel table, a recording checklist, a high-pass curve, a compressor curve and tables of the numbers."),
             ("Music bed and ducking pages (pages @BED and @DUCK)",
              "A 20-bar map with a bed, a voice window and a fade-out, a level plan in decibels, steps for a side chain and for volume automation, and mix and bounce checklists."),
             ("Worked example (pages @EXAMPLE and @EXAMPLE2)",
              "An invented plan with 84 words in five phrases, the timeline in seconds and bars, the settings and the levels. A model, not a template."),
             ("Logic quick reference (page @LOGICREF)",
              "Where to find each tool, written for current Logic Pro versions and hedged where controls differ.")]
TN_NOTE = ("A good listening day: play each piece and ask the class two questions. Could you hear every word? Where did the music come back up? "
           "If a word is lost, find it on the 20-bar map together. This kit includes no recordings and names no existing speech, song or artist.")
GRADING = ["The rubric: five categories, each scored 1–5, /25 (page @RUBRIC). Students score themselves first; the final grade is the "
           "average of their score and yours.",
           "Words & Delivery (rubric row 1): read the words and the source line, and compare the timing page with the bounced piece (pages @TEXT and @PACE).",
           "Recording & Editing (rubric row 2): listen to the voice alone for noise, clipping and clicks, and check the takes (page @RECORD).",
           "EQ & Compression (rubric row 3): check the high-pass cutoff, the threshold and the ratio on the settings tables against Logic (pages @VOICEFX and @COMP).",
           "Music Bed & Ducking (rubric row 4): play the whole piece and find the voice window, the ducking and the fade-out on the map (pages @BED and @DUCK).",
           "Plan & Reflection (rubric row 5): the timing page, the feedback questions and the Reflection page (page @REFLECT) are the evidence."]
PACING = [
    {"n": 1, "owner": "Hear the idea, choose the words, time them and record the voice.",
     "do": "Slides 1–8: the think-and-share, the project, the three classes, choosing words, the pace math, the signal chain and recording in Logic. Hand out the text, pace and record pages. "
           "Before they leave, students have their words chosen, a words-per-minute figure and at least one take recorded.",
     "slides": (1, 8), "pages": ["text", "pace", "record", "proj1", "proj2", "proj3", "vocab"],
     "deck": "Words · pace · record"},
    {"n": 2, "owner": "Comp the takes, clean the voice with EQ and a compressor, and build the music bed.",
     "do": "Slides 9–13: comping, EQ, the compressor, the music bed and the voice chain. Demonstrate the high-pass filter on a voice, then walk the room with one question: "
           "what cutoff did you choose, in hertz, and why?",
     "slides": (9, 13), "pages": ["voicefx", "comp", "bed", "present"], "deck": "Comping · EQ · compressor · music bed"},
    {"n": 3, "owner": "Duck the bed, mix, bounce, present and reflect.",
     "do": "Slides 14–20: the 20-bar map, ducking, the final mix, what to turn in, the rubric, presentation day and the wrap-up. Students duck, mix, bounce and present.",
     "slides": (14, 20), "pages": ["duck", "rubric", "present", "reflect"], "deck": "Ducking · mix · presentations"},
]
PACING_EXTRA = (
    '<div class="cols" style="margin-top:4pt;gap:14pt"><div class="box acc-b"><span class="k">The one thing to do on Class 1</span>'
    '<p style="margin:0;font-size:10.6pt">Make sure every student leaves with about 100 words chosen, a words-per-minute figure and one clean take recorded, so that Class 2 '
    'is all comping, EQ, compression and the music bed. Listen to each student’s take, or look at the waveform, before they go.</p></div>'
    '<div class="box"><span class="k">With two or four periods</span><p style="margin:0;font-size:10.6pt"><b>Two classes:</b> Class 1 is the words, the timing and the recording; '
    'Class 2 is the voice, the bed, the ducking, the mix and short presentations. <b>Four classes:</b> keep Classes 1 and 2, then spend Class 3 on ducking, the mix and the bounce, and '
    'Class 4 on presentations and reflection.</p></div></div>')
PACING_SIZE = 10.6
TN2_SIZE = 9.6

SONG_NOTE = ("No audio, recordings, lyrics, notation, presets or Logic project files are included, and no existing speech, piece, artist or album is named or quoted. Students make every "
             "sound themselves. The texts are the students’ own or in the public domain, and the settings and the piece are original to this kit.")
VOICE_NOTE = ("Students use their OWN words or a public-domain text first published in 1930 or earlier, with the author, title and year noted. They do not use song lyrics, a speech or poem from after 1930, "
              "any speech by Dr. King, or a recording of anyone else. Their bed is built from Logic’s own Session Players or Apple Loops, or from their own notes.")
CREDITS = ["The text and pace pages, the record, voice and music-bed pages, the 20-bar map, the checklists and the worked example: original work, Hudson Beat. "
           "The numbers are computed in code and checked. The worked example’s words are invented for this kit. No recording, notation, preset or published patch is included.",
           "The cover illustration is a pre-made drawing of a studio microphone with a shock mount and a pop filter; the other drawings are made in code (frequency and level curves, a signal chain and a 20-bar map). "
           "No audio, video, album art, screenshots, presets, templates or chart data from other sources are included. No student work is included. The mixing guidance is general practice, "
           "given as starting points to set by ear. The public-domain texts named on page " + str(pg("text")) + " are listed with their first-publication years; the texts themselves are not reproduced in this kit."]
LOGIC_INTRO = ("Where to find the tools Voices of Change is likely to use. Demonstrate what your class needs on Classes 1 and 2 and then "
               "let students work. Names are from current Logic Pro versions; labels move between versions, so check yours.")
LOGIC_REF = [("Project and tempo", "File › New…, then an Audio track. Set the project tempo in the control bar to 80 BPM and keep the time signature at 4/4."),
             ("Audio track and recording", "Click the + button above the track list and choose Audio, then set the track’s Input to the microphone. Click the track’s Record Enable button (R) and use headphones. "
              "Speak at your normal volume and watch the level meter: aim for peaks around −12 to −6 dB and never reach 0 dBFS. Turn on the metronome and a count-in, if your control bar shows them."),
             ("Takes and comping", "Turn on Cycle mode over the bars you want, record several passes and open the take folder that appears. Swipe across the best phrase of each take (Quick Swipe Comping, if your version has it) "
              "to build one performance, then flatten it, if your version offers that."),
             ("Edit: trim and fades", "Split a region at the playhead (Command-T by default), drag the region edges to trim breaths and noise, and drag the fade handle at a region’s corner for a short fade so edits do not click."),
             ("Channel EQ", "Click the EQ slot at the top of the channel strip to open Channel EQ. The lowest band can act as a high-pass filter: set its frequency to about 80 Hz. "
              "To brighten a voice a little, raise a band around 3 kHz by 1 to 3 dB. Use the analyzer, if your version has one, to see the voice."),
             ("Compressor and de-esser", "Insert Compressor in an Audio FX slot (look under Dynamics). Set the Threshold and the Ratio and watch the gain reduction meter; add makeup gain, or use Auto Gain if it is shown. "
              "If s sounds are harsh, try DeEsser 2 (if your version has it) after the compressor."),
             ("The music bed", "Add a Software Instrument track and a Session Player (Keyboard Player or Drummer, if your version has Session Players), or open the Loop Browser (the key command is Y, if your version has it) "
              "and use Apple Loops that come with Logic. Keep the bed simple, with plenty of room for the voice."),
             ("Ducking with a side chain", "Insert Compressor on the music bed track. In the plug-in window’s Side Chain menu, choose the voice track as the source. When the voice is louder than the threshold, the compressor turns the bed down. "
              "Set the threshold and ratio until the gain reduction meter shows about 6 dB while the voice speaks. No side chain? Draw volume automation on the bed instead (the key command is A to show automation, if your version has it)."),
             ("Mix, loudness and bounce", "Open the Mixer (the key command is X by default, if your version has it). Insert Loudness Meter on the main output, if your version has it, and keep the master’s peaks below 0 dBFS with room to spare. "
              "Then File › Bounce › Project or Section (Command-B), MP3 or WAV. In Finder, Control-click the .logicx and choose Compress.")]
PRESENT_CHECK = [f"Files named {FILE_NAME}; the .mp3 or .wav and the zipped .logicx handed in",
                 "Reflection page done (page @REFLECT)", "Three questions for classmates written",
                 "Rubric self-score done (page @RUBRIC)"]
VOCAB_PROMPT = "Where it shows up in my piece:"
TN1_EXTRA = (
    '<div class="box acc-b" style="margin-top:4pt"><span class="k">Where this kit helps with each struggle</span><ul style="margin:0">'
    '<li style="font-size:12pt;margin-bottom:3pt">A quiet or distorted voice: the record page (page @RECORD) has a decibel table and a recording checklist, and the quick reference (page @LOGICREF) says what to check first.</li>'
    '<li style="font-size:12pt;margin-bottom:3pt">Words that do not fit: the pace page (page @PACE) gives the seconds, the bars and the words that fit at five tempos and five speeds.</li>'
    '<li style="font-size:12pt;margin-bottom:3pt">A voice that sounds thin or harsh: the voice pages (pages @VOICEFX and @COMP) draw the high-pass curve and the compressor curve and give the numbers.</li>'
    '<li style="font-size:12pt;margin-bottom:0">A bed that hides the words: the music bed page (page @BED) and the ducking page (page @DUCK) give the levels in decibels and the steps.</li></ul></div>')
TN1_SIZE = 12.0
PROJ_SIZE = 10.9
VOCAB_GAP = 5
LOGIC_SIZE = 9.2
PROJ1_EXTRA = ""
RUBRIC_EXTRA = ('<div class="box acc-b" style="margin-top:4pt;padding:4pt 10pt"><span class="k">Evidence to look at</span>'
                '<p style="margin:0;font-size:9.2pt;line-height:1.3">Words &amp; Delivery: pages @TEXT and @PACE. Recording &amp; Editing: page @RECORD. EQ &amp; Compression: pages @VOICEFX and @COMP. '
                'Music Bed &amp; Ducking: pages @BED and @DUCK. Plan &amp; Reflection: pages @PACE, @PRESENT and @REFLECT.</p></div>')

# ================================================================ the worked example: an invented plan at 80 BPM
EX_WEAK = "I will say a poem over some music and make it sound good. I will use a song I like for the music."
EX_STRONG = (f"My piece is in 4/4 at 80 BPM. One bar lasts 240 ÷ 80 = 3 seconds, so 20 bars last 4800 ÷ 80 = 60 seconds and the 16 voice bars last 48 seconds. "
             f"My own text has {EX_WORDS} words in five phrases. At 125 words per minute it takes {EX_WORDS} × 60 ÷ 125 = {fmt(speak_secs(EX_WORDS))} s, and four pauses of 2 beats (1.5 s each) add 6 s, so my voice ends at "
             f"{fmt(EX_END)} s, before bar 19 begins at 54 s. I will cut the voice with a high-pass filter at 80 Hz and a compressor with a threshold of −18 dB and a ratio of 4:1. "
             f"My bed is a keys part and a soft drum pattern at −12 dB, ducked by 6 dB to −18 dB while I speak, and it fades out over bars 19 and 20.")
EX_QUESTIONS = ["Could you hear every word, and which one was hardest to hear?",
                "Where did the music come back up, and did that feel natural?",
                "Did the pauses help the words land, or were they too long?"]
EX_NOTE = ("the high-pass filter takes away rumble below the voice, the compressor keeps the quiet words from disappearing, "
           "the bed is simple, and it comes back up in the pauses so the piece keeps moving")

def wave_pts(kind, x, y, w, h, cycles):
    """Points of a polyline: `cycles` cycles of a sine, triangle, sawtooth or square wave in a box of width w, centred on y, h tall peak to peak."""
    a = h / 2
    pts = []

    def P(u, v):
        pts.append(f"{x + u / cycles * w:.1f},{y - v * a:.1f}")
    for c in range(cycles):
        if kind == "sine":
            for i in range(41):
                P(c + i / 40, math.sin(2 * math.pi * i / 40))
        elif kind == "triangle":
            for u, v in ((0, 0), (.25, 1), (.75, -1), (1, 0)):
                P(c + u, v)
        elif kind == "saw":
            for u, v in ((0, 0), (.5, 1), (.5, -1), (1, 0)):
                P(c + u, v)
        elif kind == "square":
            for u, v in ((0, 1), (.5, 1), (.5, -1), (1, -1), (1, 1)):
                P(c + u, v)
        else:
            raise ValueError(kind)
    return " ".join(pts)


def arrow(x1, y1, x2, y2, sw=6, head=16, col="#000"):
    """A line with a filled head at (x2, y2); the head is drawn inside the end of the line."""
    ang = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - head * math.cos(ang), y2 - head * math.sin(ang)
    px, py = -math.sin(ang) * head * 0.55, math.cos(ang) * head * 0.55
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{col}"/>')





# ================================================================ drawings (all in code except the hero, labels logged for the fit check)
def glyph(kind, cx, cy, w=200, h=70):
    """A small drawing inside a stage box, centred on (cx, cy): a wave, a high-pass curve, a compressor line, two bed blocks or three level bars."""
    x0, y0 = cx - w / 2, cy - h / 2
    st = 'fill="none" stroke="#000" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
    if kind == "sine":
        return f'<polyline points="{wave_pts("sine", x0, cy, w, h, 3)}" {st}/>'
    if kind == "hp":
        pts = []
        for i in range(0, 41):
            f = 10 ** (1.3 + 3.0 * i / 40)
            pts.append(f"{x0 + w * i / 40:.1f},{y0 + h * (-max(hp_db(f), -30) / 30) * 0.9:.1f}")
        return f'<polyline points="{" ".join(pts)}" {st}/>'
    if kind == "comp":
        pts = [(0, 1), (.45, .45), (1, .22)]
        return f'<polyline points="{" ".join(f"{x0 + u * w:.1f},{y0 + v * h:.1f}" for u, v in pts)}" {st}/>'
    if kind == "bed":
        fst = st.replace('fill="none"', f'fill="{ACC_LIGHT}"')
        return (f'<rect x="{x0:.1f}" y="{cy - 4:.1f}" width="{w * .46:.1f}" height="{h * .5:.1f}" rx="6" {fst}/>'
                f'<rect x="{x0 + w * .54:.1f}" y="{cy - 4:.1f}" width="{w * .46:.1f}" height="{h * .5:.1f}" rx="6" {fst}/>')
    if kind == "bars":
        s = ""
        for k, v in enumerate((.5, .85, .65)):
            bw_ = w / 4
            s += f'<rect x="{x0 + k * bw_ * 1.5:.1f}" y="{cy + h / 2 - v * h:.1f}" width="{bw_:.1f}" height="{v * h:.1f}" rx="4" fill="{ACC_LIGHT}" stroke="#000" stroke-width="5"/>'
        return s
    raise ValueError(kind)


def chain_body(W=1560, name="chain"):
    """The signal chain: the voice on top (microphone, audio track, channel EQ, compressor) and the music bed below (source, track, compressor with the side chain), both into the mix."""
    out = []
    bw, gap = 270, 52
    top_y, top_h = 20, 190
    bot_y, bot_h = 330, 190

    def box(i, y, h, hd, gl, sub, fill_):
        x = i * (bw + gap)
        out.append(f'<rect class="stage" x="{x}" y="{y}" width="{bw}" height="{h}" rx="18" fill="{fill_}" stroke="#000" stroke-width="5"/>')
        out.append(D.t_(x + bw / 2, y + 52, hd, 33))
        D.lab(name + " heads", hd, 33, bw - 30)
        if gl:
            out.append(glyph(gl, x + bw / 2, y + 100, 150, 44))
        for k, s in enumerate(sub):
            out.append(D.t_(x + bw / 2, y + 148 + k * 28, s, 23, 600, "Source Sans 3"))
            D.lab(name + " subs", s, 23, bw - 30)
        return x
    voice = [("MICROPHONE", None, ["your voice", "in a quiet room"]), ("AUDIO TRACK", "sine", ["record and comp", "the takes"]),
             ("CHANNEL EQ", "hp", ["high-pass filter", "at about 80 Hz"]), ("COMPRESSOR", "comp", ["evens out loud", "and quiet words"])]
    for i, (hd, gl, sub) in enumerate(voice):
        box(i, top_y, top_h, hd, gl, sub, ACC_LIGHT if i % 2 == 0 else "#fff")
        if i < 3:
            out.append(arrow(i * (bw + gap) + bw + 8, top_y + top_h / 2, (i + 1) * (bw + gap) - 8, top_y + top_h / 2))
    bed = [(1, "BED SOURCE", "bed", ["Session Player or", "Apple Loops"]), (2, "MUSIC BED", "bars", ["a simple track at", "about −12 dB"]), (3, "COMPRESSOR", "comp", ["side chain: ducks", "the bed by 6 dB"])]
    for i, hd, gl, sub in bed:
        box(i, bot_y, bot_h, hd, gl, sub, "#fff" if i != 3 else ACC_LIGHT)
        if i < 3:
            out.append(arrow(i * (bw + gap) + bw + 8, bot_y + bot_h / 2, (i + 1) * (bw + gap) - 8, bot_y + bot_h / 2))
    # the mix
    mx = 4 * (bw + gap)
    mh = bot_y + bot_h - top_y
    out.append(f'<rect class="stage" x="{mx}" y="{top_y}" width="{bw}" height="{mh}" rx="18" fill="#000" stroke="#000" stroke-width="5"/>')
    out.append(D.t_(mx + bw / 2, top_y + mh / 2 - 6, "MIX", 46, 700, "Oswald", fill_="#fff"))
    for k, s in enumerate(["levels, fade-out,", "peaks below −1 dBFS"]):
        out.append(D.t_(mx + bw / 2, top_y + mh / 2 + 36 + k * 30, s, 23, 600, "Source Sans 3", fill_="#fff"))
        D.lab(name + " subs", s, 23, bw - 30)
    out.append(arrow(3 * (bw + gap) + bw + 8, top_y + top_h / 2, mx - 8, top_y + top_h / 2))
    out.append(arrow(3 * (bw + gap) + bw + 8, bot_y + bot_h / 2, mx - 8, bot_y + bot_h / 2))
    # the side chain: the voice's compressor listens down to the bed's compressor
    cx = 3 * (bw + gap) + bw / 2
    out.append(arrow(cx, top_y + top_h + 6, cx, bot_y - 8, 6, 18, ACCENT))
    sc = "SIDE CHAIN: the voice tells the bed when to duck"
    out.append(D.t_(cx - 20, (top_y + top_h + bot_y) / 2 + 9, sc, 26, 700, "Oswald", anchor="end", fill_=ACCENT))
    D.lab(name + " sidechain", sc, 26, 700)
    return padded("".join(out), W, bot_y + bot_h + 4, 16)


def eq_body(W=1500, name="eq"):
    """A voice EQ on a log frequency axis (20 Hz to 20 kHz): an example 2-pole high-pass at 80 Hz (12 dB per octave) plus a gentle bell of +3 dB near 3 kHz; rough zones are shaded."""
    out = []
    x0, y0, w, h = 150, 70, 1240, 400
    top_db, bot_db = 12, -30

    def X(f):
        return x0 + w * (math.log10(f) - math.log10(20)) / 3

    def Y(db):
        return y0 + h * (top_db - db) / (top_db - bot_db)
    for f_lo, f_hi, lbl, ly_, col in ((85, 255, "VOICE BODY", 62, "#eef4fa"), (2000, 5000, "PRESENCE", 62, ACC_LIGHT), (5000, 8000, "SIBILANCE", 102, "#eef4fa")):
        out.append(f'<rect class="zone" x="{X(f_lo):.1f}" y="{y0}" width="{X(f_hi) - X(f_lo):.1f}" height="{h}" fill="{col}"/>')
    for db in (0, -12, -24):
        out.append(f'<line x1="{x0}" y1="{Y(db):.1f}" x2="{x0 + w}" y2="{Y(db):.1f}" stroke="{"#000" if db == 0 else "#bbb"}" stroke-width="{3 if db == 0 else 2}"/>')
        out.append(D.t_(x0 - 14, Y(db) + 9, f"{db} dB".replace("-", "−"), 26, 600, "Source Sans 3", anchor="end"))
    for f_, lbl in ((100, "100 Hz"), (1000, "1,000 Hz"), (10000, "10,000 Hz")):
        out.append(f'<line x1="{X(f_):.1f}" y1="{y0}" x2="{X(f_):.1f}" y2="{y0 + h}" stroke="#ddd" stroke-width="2"/>')
        out.append(D.t_(X(f_), y0 + h + 40, lbl, 26, 600, "Source Sans 3"))
    out.append(D.t_(X(170), y0 - 14, "VOICE BODY", 26, 700, "Oswald"))
    out.append(D.t_(X(3162), y0 - 14, "PRESENCE", 26, 700, "Oswald"))
    out.append(D.t_(X(5000) + 14, y0 - 14, "SIBILANCE", 26, 700, "Oswald", anchor="start"))
    D.lab(name + " zones", "VOICE BODY", 26, X(255) - X(85) - 6)
    D.lab(name + " zones", "PRESENCE", 26, X(5000) - X(2000) - 6)
    D.lab(name + " zones", "SIBILANCE", 26, X(20000) - X(5000) - 20)
    pts = []
    for i in range(0, 241):
        f = 20 * 10 ** (3 * i / 240)
        bell = 3 * math.exp(-(math.log(f / 3000) ** 2) / (2 * 0.45 ** 2))
        db = max(hp_db(f) + bell, bot_db + 2)
        pts.append(f"{X(f):.1f},{Y(db):.1f}")
    out.append(f'<polyline class="curve" points="{" ".join(pts)}" fill="none" stroke="#000" stroke-width="8" stroke-linejoin="round"/>')
    out.append(f'<line x1="{X(HP_FC):.1f}" y1="{y0 - 6}" x2="{X(HP_FC):.1f}" y2="{y0 + h}" stroke="{ACCENT}" stroke-width="4" stroke-dasharray="10 8"/>')
    out.append(f'<circle cx="{X(HP_FC):.1f}" cy="{Y(hp_db(HP_FC)):.1f}" r="12" fill="#fff" stroke="#000" stroke-width="5"/>')
    out.append(D.t_(X(HP_FC) + 16, y0 + h - 16, "80 Hz HIGH-PASS", 28, 700, "Oswald", anchor="start", fill_=ACCENT))
    D.lab(name + " in-plot", "80 Hz HIGH-PASS", 28, 300)
    out.append(D.t_(X(HP_FC) - 18, Y(-25), "TURNED DOWN", 28, 700, "Oswald", anchor="end"))
    out.append(D.t_(X(HP_FC) + 26, Y(-8), "−3 dB at 80 Hz", 25, 600, "Source Sans 3", anchor="start"))
    D.lab(name + " in-plot", "−3 dB at 80 Hz", 25, 220)
    out.append(D.t_(X(3000), Y(3) - 38, "+3 dB near 3 kHz", 25, 600, "Source Sans 3", anchor="middle", fill_=ACCENT))
    D.lab(name + " in-plot", "+3 dB near 3 kHz", 25, 300)
    cap = "An example: high-pass at 80 Hz (12 dB per octave) and a gentle lift near 3 kHz. The shaded zones are rough guides."
    out.append(D.t_(x0 + w / 2, y0 + h + 92, cap, 25, 600, "Source Sans 3"))
    D.lab(name + " cap", cap, 25, 1300)
    return padded("".join(out), x0 + w + 6, y0 + h + 110, 16)


def comp_body(W=1500, name="comp"):
    """The compressor's input-output line: threshold -18 dB; below it output = input, above it 4:1 (and 2:1 in grey); the model's -6 dB peak comes out at -15 dB."""
    out = []
    x0, y0, w, h = 190, 30, 620, 460
    lo, hi = -40, 0

    def X(db):
        return x0 + w * (db - lo) / (hi - lo)

    def Y(db):
        return y0 + h * (hi - db) / (hi - lo)
    for db in (-40, -30, -20, -10, 0):
        out.append(f'<line x1="{X(db):.1f}" y1="{y0}" x2="{X(db):.1f}" y2="{y0 + h}" stroke="#ddd" stroke-width="2"/>')
        out.append(f'<line x1="{x0}" y1="{Y(db):.1f}" x2="{x0 + w}" y2="{Y(db):.1f}" stroke="#ddd" stroke-width="2"/>')
        out.append(D.t_(X(db), y0 + h + 38, f"{db}".replace("-", "−"), 24, 600, "Source Sans 3"))
        out.append(D.t_(x0 - 12, Y(db) + 8, f"{db}".replace("-", "−"), 24, 600, "Source Sans 3", anchor="end"))
    out.append(D.t_(x0 + w / 2, y0 + h + 82, "INPUT (dB)", 26, 700, "Oswald"))
    out.append(D.t_(26, y0 + h / 2, "OUT (dB)", 26, 700, "Oswald", extra=f'transform="rotate(-90 26 {y0 + h / 2})"'))
    out.append(f'<line x1="{X(lo)}" y1="{Y(lo)}" x2="{X(hi)}" y2="{Y(hi)}" stroke="#999" stroke-width="3" stroke-dasharray="10 8"/>')
    for ratio, col, sw in ((2, "#888", 6), (4, "#000", 9)):
        pts = [(lo, lo), (COMP_T, COMP_T), (hi, comp_out(hi, ratio))]
        out.append(f'<polyline class="curve" points="{" ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in pts)}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round"/>')
    out.append(f'<line x1="{X(COMP_T):.1f}" y1="{y0}" x2="{X(COMP_T):.1f}" y2="{y0 + h}" stroke="{ACCENT}" stroke-width="4" stroke-dasharray="10 8"/>')
    out.append(f'<circle cx="{X(-6):.1f}" cy="{Y(comp_out(-6, 4)):.1f}" r="13" fill="{ACCENT}" stroke="#000" stroke-width="5"/>')
    tx = 900
    out.append(D.t_(tx, 70, "THRESHOLD −18 dB", 34, 700, "Oswald", anchor="start", fill_=ACCENT))
    D.lab(name + " side", "THRESHOLD −18 dB", 34, 560)
    notes = [("Below it: nothing changes.", 600), ("Above it, at 4:1: every 4 dB in", 600), ("gives only 1 dB out.", 600), ("", 0),
             ("The dot: a −6 dB peak is 12 dB", 600), ("over the threshold, so it comes out", 600), ("3 dB over: at −15 dB.", 600), ("That is 9 dB of gain reduction.", 700), ("", 0),
             ("Gray line: 2:1, a lighter squeeze.", 600), ("Dashed line: no compression (1:1).", 600)]
    y = 130
    for s, wgt in notes:
        if s:
            out.append(D.t_(tx, y, s, 28, wgt, "Source Sans 3", anchor="start"))
            D.lab(name + " side", s, 28, 580)
        y += 38
    return padded("".join(out), W, y0 + h + 100, 16)


def phrase_bars(bpm=BPM):
    """[(start, end)] of each example phrase in 0-based bar positions."""
    return [(a / bar_len(bpm), b / bar_len(bpm)) for a, b in EX_TIME]


def level_points(bpm=BPM):
    """The model bed level over time as (bar position, dB): -12 dB, down to -18 dB over 0.3 s at each phrase, back up over 0.3 s in each pause, then a fade-out over bars 19-20."""
    ramp = F(3, 10)
    pts = [(F(0), BED_ALONE)]
    for a, b in EX_TIME:
        pts += [(a, BED_ALONE), (a + ramp, BED_UNDER), (b, BED_UNDER), (b + ramp, BED_ALONE)]
    pts += [((OUTRO_FROM - 1) * bar_len(bpm), BED_ALONE), (piece_len(bpm), -24)]
    return [(float(t / bar_len(bpm)), db) for t, db in pts]


def map_body(W=1600, name="map"):
    """The 20-bar map: bar numbers, three sections, a keys lane, a drums lane, the voice phrases of the worked example and the bed's level (-12 dB, -18 dB under the voice, a fade-out)."""
    out = []
    lx, w = 270, 1290
    bw = w / BARS

    def X(bar_pos):                              # bar_pos 0-based, in bars
        return lx + bar_pos * bw
    for b in range(BARS):
        out.append(D.t_(X(b) + bw / 2, 52, str(b + 1), 25, 700, "Oswald"))
    fills = {"INTRO": ("#000", "#fff"), "VOICE": (ACC_LIGHT, "#000"), "OUTRO": (ACCENT, "#fff")}
    names = {"INTRO": "INTRO", "VOICE": "VOICE · 6 s TO 54 s", "OUTRO": "OUTRO"}
    for nm, a, b in SECTIONS:
        fl, tc = fills[nm]
        out.append(f'<rect class="sect" x="{X(a - 1) + 2:.1f}" y="72" width="{(b - a + 1) * bw - 4:.1f}" height="46" rx="8" fill="{fl}" stroke="#000" stroke-width="3.5"/>')
        out.append(D.t_(X(a - 1) + (b - a + 1) * bw / 2, 105, names[nm], 25, 700, "Oswald", fill_=tc))
        D.lab(name + " sects", names[nm], 25, (b - a + 1) * bw - 16)
    lane_y = {"KEYS": 142, "DRUMS": 216, "VOICE": 290, "BED LEVEL": 372}
    lane_h = {"KEYS": 60, "DRUMS": 60, "VOICE": 66, "BED LEVEL": 132}
    for ln, _, _ in LANES:
        y, lh = lane_y[ln], lane_h[ln]
        out.append(f'<rect x="{lx}" y="{y}" width="{w}" height="{lh}" fill="#f6f6f6" stroke="#bbb" stroke-width="2"/>')
        out.append(D.t_(20, y + (lh + 18) / 2 - 2, ln, 27, 700, "Oswald", anchor="start"))
        D.lab(name + " lanes", ln, 27, lx - 40)
    bottom = lane_y["BED LEVEL"] + lane_h["BED LEVEL"]
    for b in range(BARS + 1):
        out.append(f'<line x1="{X(b):.1f}" y1="122" x2="{X(b):.1f}" y2="{bottom}" stroke="#ddd" stroke-width="2"/>')
    # keys: ten blocks of two bars; drums: one block per bar from bar 3
    for k in range(10):
        out.append(f'<rect class="keysblk" x="{X(2 * k) + 4:.1f}" y="{lane_y["KEYS"] + 8}" width="{2 * bw - 8:.1f}" height="44" rx="8" fill="{ACC_LIGHT}" stroke="#000" stroke-width="3.5"/>')
    for b in range(2, BARS):
        out.append(f'<rect class="drumbar" x="{X(b) + 3:.1f}" y="{lane_y["DRUMS"] + 10}" width="{bw - 6:.1f}" height="40" rx="6" fill="#fff" stroke="#000" stroke-width="3"/>')
    # voice phrases (the worked example), with the word counts
    for k, ((a, b), cnt) in enumerate(zip(phrase_bars(), EX_COUNTS)):
        a, b = float(a), float(b)
        out.append(f'<rect class="phrase" x="{X(a):.1f}" y="{lane_y["VOICE"] + 10}" width="{(b - a) * bw:.1f}" height="46" rx="8" fill="#000" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(X((a + b) / 2), lane_y["VOICE"] + 42, f"{cnt} words", 24, 600, "Source Sans 3", fill_="#fff"))
        D.lab(name + " phrase", f"{cnt} words", 24, (b - a) * bw - 10)
    # the bed level: gridlines at -12 dB and -18 dB, the level line, the fade-out
    ly0, lh0 = lane_y["BED LEVEL"], lane_h["BED LEVEL"]

    def LY(db):
        return ly0 + lh0 * (-6 - db) / 18
    for db in (-12, -18):
        out.append(f'<line x1="{lx}" y1="{LY(db):.1f}" x2="{lx + w}" y2="{LY(db):.1f}" stroke="#bbb" stroke-width="2" stroke-dasharray="8 8"/>')
    pts = level_points()
    out.append(f'<polyline class="levelline" points="{" ".join(f"{X(t):.1f},{LY(db):.1f}" for t, db in pts)}" fill="none" stroke="{ACCENT}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>')
    out.append(D.t_(X(0) + 10, LY(BED_ALONE) - 10, "−12 dB", 25, 700, "Oswald", anchor="start"))
    D.lab(name + " levels", "−12 dB", 25, 2 * bw - 20)
    out.append(D.t_(X(2.1), LY(BED_UNDER) + 30, "−18 dB under the voice", 25, 700, "Oswald", anchor="start"))
    D.lab(name + " levels", "−18 dB under the voice", 25, 4 * bw)
    out.append(D.t_(X(20) - 8, LY(BED_ALONE) - 12, "FADE OUT", 25, 700, "Oswald", anchor="end"))
    D.lab(name + " levels", "FADE OUT", 25, 2 * bw - 20)
    # seconds under the bars
    sy = bottom + 52
    for b in (0, 4, 8, 12, 16, 20):
        x = X(b)
        out.append(f'<line x1="{x:.1f}" y1="{sy - 34}" x2="{x:.1f}" y2="{sy - 20}" stroke="#000" stroke-width="4"/>')
        t_ = fmt(F(b) * bar_len(BPM))
        out.append(D.t_(min(max(x, lx + 30), lx + w - 30), sy + 4, f"{t_} s", 25, 600, "Source Sans 3"))
    cap = "At 80 BPM a bar is 3 seconds: 20 bars last 60 seconds. The bed ducks 6 dB under the voice and rises in the pauses."
    out.append(D.t_(lx + w / 2, sy + 50, cap, 24, 600, "Source Sans 3"))
    D.lab(name + " cap", cap, 24, w)
    return padded("".join(out), lx + w + 6, sy + 68, 16)


HX, HY, HW, HH = -40, -40, 1480, 1480


def hero_body():
    """The pre-made art (art/hero.png, used whole and unchanged). The viewBox is the whole 1400 x 1400 file plus 40 units of clear padding on every side, which --check proves from the file."""
    return (f'<image href="../art/hero.png" x="{-HX}" y="{-HY}" width="1400" height="1400"/>', HW, HH)


DRAWINGS = {"hero": hero_body, "chain": lambda: chain_body(1560, "chain deck"), "eq": lambda: eq_body(1500, "eq deck"), "comp": lambda: comp_body(1500, "comp deck"), "map": lambda: map_body(1600, "map deck")}
DRAWING_PX = {"hero": 1340, "chain": 2000, "eq": 2000, "comp": 2000, "map": 2000}
SIDE = {"chain": ["The voice and the bed both reach the mix", "A side chain lets the voice duck the bed"],
        "eq": ["A high-pass at 80 Hz turns the rumble down", "A little lift near 3 kHz adds clarity"],
        "comp": ["Above −18 dB, 4 dB in gives 1 dB out", "A −6 dB peak comes out at −15 dB"],
        "map": ["20 bars at 80 BPM last 60 seconds", "The bed ducks 6 dB under the voice"]}
# extra drawings used on pages only, rendered alone on a transparent ground by --check as well
PAGE_DRAWINGS = {"chain-page": lambda: chain_body(1560, "chain page"), "eq-page": lambda: eq_body(1500, "eq page"), "comp-page": lambda: comp_body(1500, "comp page"), "map-page": lambda: map_body(1600, "map page")}


def label_extras():
    for k, fn in PAGE_DRAWINGS.items():
        fn()



# ================================================================ intro deck: (class, kind, title, body, speaker notes)
SLIDES = [
    (1, "title", "Voices of Change", "Spoken word over a music bed",
     "Class 1, the first minute. No audio is included in this deck. Open with the idea: you will record a short piece of spoken word, clean the voice up, put it over a music bed and mix it so that every word can be heard. "
     "The words are your own or come from a text in the public domain. Martin Luther King Jr. Day is the occasion for the project, not its content. Nobody needs to read music, and no existing recording or speech is used."),
    (1, "listen", "Hear a voice", "Think, then share|Teacher: read aloud, no audio plays. “We can fix this street, and we can start today.” Say it fast and flat, then slowly, with a pause after the comma.|"
     "What changed between the two readings?|Where would you pause, and why?|Which words would you say louder, and which softer?",
     "Read the line twice, as the slide says, and ask the three questions. Take a few answers. Nothing is played from a speaker. Students will say things like slower, clearer or more serious. Write their words on the board. "
     "The project turns each word into a choice with a number attached: how many words, how many seconds, how loud and how much music."),
    (1, "bullets", "What is Voices of Change?", "Choose about 100 words: your own or public domain|Record them as spoken word in Logic Pro|Clean the voice with EQ and a compressor|Put it over a music bed and duck the bed",
     "The project in four lines. Every student chooses about 100 words, their own or from a public-domain text, records them in Logic Pro and cleans the voice with a high-pass filter and a compressor. "
     "They then build a simple music bed and duck it under the voice, so that the music gets quieter while the voice speaks. The piece is 20 bars at 80 BPM and lasts 60 seconds. No audio ships: students make every sound."),
    (1, "days", "Three classes", "",
     "The shape of the project. Class 1: hook, choosing the words, the pace math and recording the voice. Class 2: comping the takes, EQ, the compressor and the music bed. "
     "Class 3: the 20-bar map, ducking, the mix, presentations and reflection. The badge on this slide reads Classes 1 to 3 because it covers all three. With two classes, do the words, the timing and the recording in Class 1 and the rest in Class 2; "
     "with four, add a day for presentations. Hand out the pace page now."),
    (1, "bullets", "Choose your words", "Your own words, or a public-domain text|Public domain here: first published in 1930 or earlier|Not Dr. King’s speeches: they are under copyright|Write down the author, title and year of any text",
     f"Class 1. Two paths. Path A is your own words, about 100 of them, on something you care about and are comfortable sharing. Path B is a public-domain text: in the U.S. that means first published in 1930 or earlier. "
     f"Martin Luther King Jr. Day is the occasion, but Dr. King’s speeches are protected by copyright, so this project does not use or quote them. Students may speak about the day, or about anything else, in their own words. "
     f"The text page, page {pg('text')}, lists nine public-domain texts with their first-publication years and the rules."),
    (1, "bullets", "Words, pace and bars", "Seconds = words × 60 ÷ words per minute|100 words at 125 words per minute = 48 seconds|At 80 BPM one bar is 3 seconds|The 16-bar voice window lasts 48 seconds",
     f"Class 1. The pace math. At 125 words per minute, 100 words take 100 × 60 ÷ 125 = 48 seconds. At 80 BPM a beat is 0.75 s and a bar is 240 ÷ 80 = 3 seconds, so the 16 bars of voice last 48 seconds, and 20 bars last 60 seconds. "
     f"Students time themselves reading aloud and work out their own words per minute. Pauses take time too: a pause of 2 beats is 1.5 seconds. The pace page is page {pg('pace')}."),
    (1, "pic", "From microphone to mix", "chain",
     f"Class 1. The whole chain on one slide. The voice goes from the microphone to an audio track, through an EQ with a high-pass filter and a compressor, and on to the mix. The music bed has its own track, and a compressor on it listens to the voice "
     f"through a side chain, so the bed ducks while the voice speaks. This class covers the top row up to the audio track; the rest is Classes 2 and 3. The record page is page {pg('record')}."),
    (1, "steps", "Record in Logic", "Add an Audio track and choose your microphone input|Turn on Record Enable and watch the level meter|Aim for peaks around −12 to −6 dB, never 0 dBFS|Use Cycle mode to record several takes|Wear headphones so the bed never reaches the microphone",
     f"Class 1. Demonstrate on the projector. Click the + button above the track list and choose Audio, then pick the microphone as the track’s input. Turn on Record Enable and speak at your normal volume: the peaks should sit around −12 to −6 dB and never reach 0 dBFS, "
     f"where the sound clips. A decibel table is on the record page. Cycle mode records several passes, which Class 2 will comp. Labels and controls move between versions, so the quick reference on page {pg('logicref')} hedges where versions differ."),
    (2, "bullets", "Comp and trim the takes", "Swipe the best phrase of each take in the take folder|Trim breaths and noise at the edges|Add short fades so edits do not click|Solo the voice and listen for noise and clicks",
     f"Class 2. Comping means choosing the best parts of several takes and joining them into one performance. In Logic, record with Cycle mode, open the take folder and swipe across the best phrase of each take (Quick Swipe Comping, if your version has it). "
     f"Then trim the edges, remove loud breaths if they distract and add very short fades. Solo the voice and listen for noise and clicks. The quick reference is page {pg('logicref')}."),
    (2, "pic", "EQ: clear the voice", "eq",
     f"Class 2. A high-pass filter turns down the lows below its cutoff, such as rumble and thumps from handling the microphone. This example has a cutoff of 80 Hz and a slope of 12 dB per octave: at the cutoff the level is 3 dB down, one octave lower, at 40 Hz, it is 12.3 dB down, and two octaves lower, at 20 Hz, it is 24.1 dB down. "
     f"A gentle lift of 1 to 3 dB near 3 kHz can add clarity. The shaded zones are rough guides, and every voice is different, so set it by ear. The voice page is page {pg('voicefx')}."),
    (2, "pic", "Compressor: even it out", "comp",
     f"Class 2. A compressor turns down the loudest parts. Below the threshold, here −18 dB, nothing changes. Above it, with a ratio of 4:1, every 4 dB of input gives only 1 dB of output. "
     f"A peak at −6 dB is 12 dB over the threshold, so it comes out 3 dB over: at −15 dB. That is 9 dB of gain reduction, and the gain reduction meter shows it. Makeup gain then raises the whole voice again. A ratio of 2:1 is a lighter squeeze. The compressor page is page {pg('comp')}."),
    (2, "bullets", "Build the music bed", "Use a Session Player or Apple Loops that come with Logic|Keep it simple: keys and a soft drum pattern|Set the bed so its peaks sit near −12 dB|Leave room for the voice: no busy melody",
     f"Class 2. The bed is there to support the voice. Use a Session Player (Keyboard Player or Drummer, if your version has Session Players) or Apple Loops from the Loop Browser, or play your own notes. Keep it simple, slow and steady at 80 BPM. "
     f"Set the bed so its peaks sit near −12 dB; ducking will lower it a further 6 dB under the voice. The music bed page is page {pg('bed')}."),
    (2, "steps", "Build the voice chain", "Open Channel EQ and set the high-pass to about 80 Hz|Add 1 to 3 dB near 3 kHz if the voice is dull|Insert Compressor: threshold −18 dB, ratio 4:1|Watch the gain reduction meter on the loud words|Write your numbers on the voice page",
     f"Class 2. Demonstrate on the projector. Click the EQ slot to open Channel EQ and set the lowest band as a high-pass filter at about 80 Hz. If the voice is dull, raise a band near 3 kHz a little. Then insert Compressor and set the threshold and the ratio; start at 4:1 and listen, "
     f"and try 2:1 if it sounds squashed. If s sounds are harsh, DeEsser 2 is an option, if your version has it. Every number goes on the voice pages, page {pg('voicefx')} for the EQ and page {pg('comp')} for the compressor."),
    (3, "pic", "Twenty bars, sixty seconds", "map",
     f"Class 3. A 20-bar plan at 80 BPM, 3 seconds a bar, 60 seconds in all. Bars 1 and 2 are the intro: the bed alone. Bars 3 to 18 are the voice window, 6 s to 54 s, 48 seconds. Bars 19 and 20 are the outro: the bed alone, fading out. "
     f"The black blocks are the five phrases of the worked example, 84 words in all, with a pause of 2 beats between them. The line at the bottom is the bed’s level: −12 dB, down to −18 dB under the voice. The map is on page {pg('bed')}."),
    (3, "bullets", "Ducking: make room", "Compressor on the bed, side chain from the voice|Lower the bed about 6 dB while the voice speaks|No side chain? Draw volume automation instead|Let the bed rise again in the pauses",
     f"Class 3. Ducking lowers the music while someone speaks. In Logic, insert Compressor on the bed track and choose the voice track in its Side Chain menu. When the voice goes over the threshold, the compressor turns the bed down. Set the threshold and the ratio until the gain reduction meter shows about 6 dB "
     f"while the voice speaks: that takes the bed from −12 dB to −18 dB, half the amplitude. The release time, about 300 ms, sets how fast the bed comes back in the pauses. If your setup has no side chain, draw volume automation instead. The ducking page is page {pg('duck')}."),
    (3, "bullets", "The final mix", "Voice −6 dB, bed −12 dB, and −18 dB under the voice|Fade the bed out over the last two bars|Keep the master’s peaks below 0 dBFS, aiming for −1 dB|Listen on headphones and on speakers",
     f"Class 3. Set the voice first, then the bed. The model levels: the voice peaks near −6 dB, the bed sits at −12 dB on its own and −18 dB under the voice, so the voice is 12 dB above the bed, about four times the amplitude. The master’s peaks stay below 0 dBFS, and aiming for −1 dB leaves room. "
     f"If your teacher sets a loudness target, check it with the Loudness Meter. The mix checklist is on page {pg('duck')}, and the quick reference is page {pg('logicref')}."),
    (3, "check", "What you turn in", "Bounced .mp3 or .wav, 20 bars, 60 seconds|Zipped .logicx project|Named: Your Name – Voices of Change|Your words, with author, title and year if not yours|Reflection page|Rubric self-score and three questions",
     "Class 3. The submission checklist, shortened to fit the slide. Show where students hand in. The file name is Your Name, then Voices of Change. Check the length before students bounce: "
     "the bounce should run all 20 bars, which is 60 seconds at 80 BPM; the pace page shows how long it is at other tempos."),
    (3, "rubric", "How it’s scored", "",
     "The rubric: five categories, each scored 1 to 5, for a total out of 25. Students score themselves first; the final grade is the average of their score and yours. "
     "The slide reads the 5 column of each category aloud. Hand out the rubric page so students can self-score before they present."),
    (3, "bullets", "Presentation day", "Play your piece from the top|Point out the pauses and the ducking|Your three questions for classmates|Answer at least 2 of each classmate’s questions",
     "Class 3, presentations. Each student plays the piece and points out where the voice enters, where the music ducks and comes back up in the pauses, and where the fade-out starts, with the bar number. Students write three "
     "questions they want classmates to answer, and answer at least two of each classmate's. Ask the class which words were easiest to hear and which were hardest."),
    (3, "closer", "One last thing…", "Choose your words.|Time them.|Make room for them.|Then let them be heard.",
     "Close with the listening day: play a piece and ask the class whether they could hear every word and where the music came back up. A voice that is easy to understand is a voice that was planned. "
     "Ask a few students which setting did the most for their voice. No audio is included in this resource; the voices are the students' own."),
]
SHOTS1 = [("pacing", "Pacing guide", "3 class periods, slide by slide"), ("pace", "Pace math", "words, seconds and bars"), ("voicefx", "EQ", "a high-pass at 80 Hz"),
          ("bed", "Music bed", "the 20-bar map"), ("duck", "Ducking", "bed at −12 dB, −18 dB under the voice")]     # 120 dpi page shots: the cover mockup and thumbnails 2 and 3
SHOTS2 = [1, 7, 10, 11, 14, 15]
SHOTS3 = [("tn1", "Teacher notes"), ("example", "Worked example"), ("rubric", "Rubric"), ("text", "Choose words"), ("record", "Record"), ("comp", "Compressor")]     # 80 dpi page shots for thumbnail 4
PREVIEW_PICKS = ["pacing", "pace", "voicefx", "duck"]

COVER_A = "Spoken word over a music bed"
COVER_C = "Logic Pro · record · EQ · compress · duck"
PDF_COVER = dict(a=30, b=54, c=17, art=5.2)
SQ_COVER = dict(a=38, b=136, c=26, art=500, gap=18)
SQ_B_LINES = ["Voices of", "Change"]
SQ_SUB = "3 class periods · record, mix and duck 60 seconds"
SQ_HEADS = {1: ("Ready to teach Monday", 76, "Pacing, timing page, 20-bar map and the /25 rubric in one PDF", 28),
            2: ("How it works", 80, "Three steps from your words to the mix", 28),
            3: ("Everything inside", 72, f"Teacher notes, rubric, worked example and a {len(SLIDES)}-slide deck", 28)}
SQ_BANDS = {1: "80 BPM <em>·</em> 20 bars <em>·</em> 60 seconds",
            2: "Words <em>·</em> record <em>·</em> EQ <em>·</em> ducking",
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


def fig(drawing, pct=100, mb=3):
    """A drawing at pct percent of the page width, centred."""
    return f'<div style="width:{pct}%;margin:0 auto {mb}pt">{D.body_svg(drawing)}</div>'


def howto_page(n, wm=False):
    parts = [("Teacher pages", "howto", "example2", "How to use, overview, setup, pacing, teacher notes, Logic quick reference, worked example (2 pages)"),
             ("Student pages", "text", "reflect", "Text, pace, record, voice and music-bed pages, ducking and mix page, "
              "project sheet (3 pages), rubric, vocabulary, feedback planner, reflection page"),
             ("Intro deck (separate file)", None, None, f"{len(SLIDES)} slides, .pptx + PDF, speaker notes on every slide")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{('pages ' + str(D.IX(f)) + '–' + str(D.IX(l))) if f else 'deck'}</td>"
                  f"<td>{u}</td></tr>" for a, f, l, u in parts)
    inner = (f'<div class="cols"><div>'
             f'{D.H2("What this is", True)}'
             f'<p style="font-size:12pt;line-height:1.45">A {CLASSES}-class-period spoken word project for high school music technology. Every '
             f'student chooses about 100 words, their own or from a public-domain text, and records them in Logic Pro. They shape the voice with a high-pass filter and a compressor, work out the numbers behind each choice, '
             f'build a simple music bed and duck it under the voice, then mix and bounce a 60-second piece at 80 BPM. Students present the result and reflect on it. It is an original Hudson Beat project.</p>'
             f'{D.H2("Quick start")}<ol>'
             f'<li style="margin-bottom:5pt">Read the pacing guide (page {D.IX("pacing")}) and the teacher notes (pages {D.IX("tn1")}–{D.IX("tn2")}).</li>'
             f'<li style="margin-bottom:5pt">Look at the setup page (page {D.IX("setup")}) and the worked example (pages {D.IX("example")}–{D.IX("example2")}).</li>'
             f'<li style="margin-bottom:5pt">Look at the text, pace, record, voice, music bed and ducking pages (pages {D.IX("text")}–{D.IX("duck")}).</li>'
             f'<li style="margin-bottom:5pt">Print the student pages (pages {D.IX("text")}–{D.IX("reflect")}), one set per student.</li>'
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
             f'<li><b>Pace:</b> Class 1 words, timing and recording; Class 2 comping, EQ, compressor and the music bed; Class 3 ducking, the mix and presentations (page {D.IX("pacing")}, which also shows two and four periods).</li>'
             f'<li><b>Occasion:</b> Martin Luther King Jr. Day is the occasion, not the content; any voice and any day work (page {D.IX("setup")}).</li>'
             f'<li><b>Words:</b> students use their own words or a public-domain text, never a speech or lyrics from after 1930 (page {D.IX("text")}).</li>'
             f'<li><b>Grading:</b> the rubric, /{RUBRIC_TOTAL}, the average of the student’s and your score (page {D.IX("rubric")}).</li></ul>'
             f'<div class="box" style="margin-top:6pt"><span class="k">In one sentence</span><p style="margin:0;font-size:12pt">Students learn that '
             f'a voice is shaped and mixed on purpose: words that fit the time, a clean recording and music that makes room.</p></div>'
             f'</div></div>')
    return D.page("How to use this resource", "START HERE", "Teacher", inner, n, key="howto")


def overview_page(n, wm=False):
    inner = (f'<div class="cols"><div>'
             f'<div class="box inv" style="margin-bottom:6pt"><span class="k">The project in one line</span><p style="margin:0;font-size:12pt">'
             f'<b>{TITLE}</b> · Spoken word over a music bed · Logic Pro<br>About 100 words, a clean voice and a ducked bed: 20 bars at 80 BPM.</p></div>'
             f'{D.H2("What students make")}'
             f'<p style="font-size:11.2pt;line-height:1.42">A 60-second piece of spoken word. The words are about 100 long, the student’s own or from a public-domain text; the voice is recorded in several takes and comped, '
             f'cleaned with a high-pass filter at about 80 Hz and a compressor, and laid over a simple music bed from Session Players or Apple Loops. The bed ducks about 6 dB (from −12 dB to −18 dB) while the voice speaks and fades out at the end. '
             f'The piece is 20 bars at 80 BPM: two bars of bed, 16 bars of voice over bed (6 s to 54 s) and two bars of bed fading out. '
             f'Students hand in a bounced file and the zipped .logicx project, plus their words and a reflection, then play the piece and take questions.</p>'
             f'{D.H2("What this project reinforces")}<p style="font-size:11.2pt;line-height:1.42">{TN_REINFORCES}</p>'
             f'{D.H2("Standards")}<p style="font-size:11.4pt">Supports the National Core Arts Standards for Music (Music Technology, high school): generating '
             f'and developing ideas (MU:Cr2.1), refining work (MU:Cr3.1), presenting work (MU:Pr6.1) and responding to it (MU:Re7.2).</p>'
             f'</div><div>'
             f'{D.H2("Goals", True)}<ul>' + "".join(f"<li style='font-size:11.2pt;line-height:1.4'>{g}</li>" for g in GOALS) + '</ul>'
             f'{D.H2("About the occasion and the words")}<div class="box acc-b" style="padding:5pt 9pt"><p style="margin:0 0 3pt;font-size:9.4pt;line-height:1.3">{THEME}</p>'
             f'<p style="margin:0;font-size:9.4pt;line-height:1.3">{D.fill(THEME_NOTE)}</p></div>'
             f'<div class="box" style="margin-top:6pt;padding:5pt 9pt"><span class="k">At a glance</span><p style="margin:0;font-size:10.2pt;line-height:1.38"><b>Grades</b> {GRADES_TEXT}, music technology or music production · '
             f'<b>Length</b> {CLASSES} class periods (two and four also shown) · <b>Software</b> Logic Pro, with Session Players or Apple Loops for the bed · <b>You supply</b> Macs with Logic Pro, a microphone for each recording station, headphones and a quiet corner · '
             f'<b>Assessment</b> rubric, 5 categories scored 1–5, /{RUBRIC_TOTAL} (page {D.IX("rubric")})</p></div>'
             f'</div></div>')
    return D.page("Project overview", "OVERVIEW", "Spoken word project", inner, n, key="overview")


def setup_page(n, wm=False):
    inner = (f'<style>.sb p, .sb li {{ font-size: 11.4pt; line-height: 1.42; margin-bottom: 5pt; }}</style><div class="cols"><div class="big sb">'
             f'{D.H2("You need", True)}<ul>'
             f'<li><b>A Mac with Logic Pro</b> for each student, a <b>microphone</b> at one or more recording stations (a USB microphone or the one built in; a pop filter helps) and <b>headphones</b> for everyone.</li>'
             f'<li><b>A quiet place to record:</b> a practice room, a corner with soft things around it, or the room after the others have left. Students can take turns, so one or two stations are enough.</li>'
             f'<li><b>A bed from Logic:</b> Session Players or Apple Loops that come with Logic Pro, or a few notes students play. Nobody needs to read music.</li>'
             f'<li><b>A place to hand in</b> the .mp3 or .wav files, the zipped .logicx and the reflection.</li>'
             f'<li><b>Printed student pages</b>, one set each (pages {D.IX("text")}–{D.IX("reflect")}).</li></ul>'
             f'{D.H2("Before Class 1")}'
             + "".join(D.chk(c, 13, "font-size:11.4pt;margin-bottom:7pt") for c in [
                 f"Read the pace page (page {D.IX('pace')}) so you can answer ‘how long is one bar at 80 BPM?’ and ‘how many words fit?’",
                 f"Test one recording station: choose the input, speak, and check the meter (see page {D.IX('logicref')}).",
                 f"Check which controls your version shows: Channel EQ, Compressor with its Side Chain menu, Session Players and the automation view.",
                 f"Read the worked example (pages {D.IX('example')}–{D.IX('example2')}) and decide whether to show it before or after students record."]) +
             f'</div><div class="big sb">'
             f'{D.H2("What to watch", True)}'
             f'<p style="font-size:11.2pt">Watch for a voice that is too quiet or clips, a text that is longer than the voice window, a text that is not in the public domain, a high-pass cutoff so high that the voice sounds thin, a bed so loud that it hides the words, and a mix so loud that it clips. {TN_NOTE}</p>'
             f'<div class="box acc-b" style="margin-top:2pt"><span class="k">The occasion and the words</span><p style="margin:0;font-size:10.2pt;line-height:1.38">{D.fill(THEME_NOTE)}</p></div>'
             f'{D.H2("Their own words only")}'
             f'<div class="box"><p style="margin:0;font-size:10.2pt;line-height:1.38">{VOICE_NOTE}</p></div>'
             f'<div class="box" style="margin-top:6pt"><span class="k">Voices and listening</span><p style="margin:0;font-size:10.2pt;line-height:1.38">Students should not have to share anything personal: a public-domain text is always an option. '
             f'Nobody records or shares another person’s voice without that person’s permission. Keep headphone volume at a comfortable level, and take breaks from long listening.</p></div>'
             f'</div></div>')
    return D.page("Setup and what to watch", "SETUP", "Teacher", inner, n, key="setup")


# ================================================================ the student pages
def tempo_rows():
    rows = []
    for bpm in TEMPOS:
        hi = ' class="hi"' if bpm == BPM else ''
        b, e = ("<b>", "</b>") if bpm == BPM else ("", "")
        rows.append(f"<tr{hi}><td>{b}{bpm}{e}</td><td>{dec(spb(bpm), 3)}</td><td>{dec(bar_len(bpm), 3)}</td><td>{b}{dec(piece_len(bpm), 3)}{e}</td>"
                    f"<td>{dec(window_len(bpm), 3)}</td><td>{b}{words_fit(bpm)}{e}</td></tr>")
    return "".join(rows)


def wpm_rows():
    rows = []
    for w in WPM_ROWS:
        hi = ' class="hi"' if w == WPM else ''
        s = speak_secs(100, w)
        rows.append(f"<tr{hi}><td>{w}</td><td>{dec(s, 3)}</td><td>{dec(s / bar_len(BPM), 3)}</td><td>{fmt(F(48) * w / 60)}</td></tr>")
    return "".join(rows)


def pd_rows():
    return "".join(f"<tr><td class='l'><b>{a}</b></td><td class='l'>{t}</td><td><b>{y}</b></td><td class='l'>{note}</td></tr>" for a, t, y, note in PD_TEXTS)


def text_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 1: choose your words. Spoken word is about 100 words said out loud. Write your own, or use a text in the public domain, and pick words you are comfortable saying in front of the class.', 10.2, 4) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">Path A · your own words</span><ul style="margin:0">'
             f'<li style="font-size:9.8pt;line-height:1.3;margin-bottom:1pt">About 100 words: 80 to 100 fit the voice window at 125 words per minute.</li>'
             f'<li style="font-size:9.8pt;line-height:1.3;margin-bottom:1pt">Try a change you want to see, a promise, a thank-you or a person you admire.</li>'
             f'<li style="font-size:9.8pt;line-height:1.3;margin-bottom:1pt">Keep it school-appropriate, with no classmates’ names or private details.</li>'
             f'<li style="font-size:9.8pt;line-height:1.3;margin-bottom:0">Read it aloud: if it does not sound like you, change it.</li></ul></div>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Path B · a public-domain text</span><ul style="margin:0">'
             f'<li style="font-size:9.8pt;line-height:1.3;margin-bottom:1pt">First published in <b>1930 or earlier</b>; check the year on the source.</li>'
             f'<li style="font-size:9.8pt;line-height:1.3;margin-bottom:1pt">Use the original-era text: newer translations, notes and recordings can have their own copyright.</li>'
             f'<li style="font-size:9.8pt;line-height:1.3;margin-bottom:1pt">Choose about 100 words and end on a full stop.</li>'
             f'<li style="font-size:9.8pt;line-height:1.3;margin-bottom:0">Write down the author, title, year and source.</li></ul></div></div>'
             f'<span class="k" style="margin-top:5pt">Nine public-domain texts to start from</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:27%">Author</th><th style="width:30%">Title</th><th style="width:11%">First published</th><th>Note</th></tr>{pd_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 3pt;font-size:8.6pt">The texts are not reproduced here. Find one at the Library of Congress, the National Archives or Project Gutenberg, and check its year. '
             f'Your teacher can approve other texts first published in 1930 or earlier.</p>'
             f'<div class="box" style="padding:4pt 9pt;border-color:#000"><span class="k">Not allowed</span><p style="margin:0;font-size:9.6pt;line-height:1.3">Any speech by Dr. King (his speeches are protected by copyright), song lyrics, texts first published after 1930, '
             f'quotes from recent writers, and recordings of anyone else. Not sure about the year? Ask first.</p></div>'
             f'<span class="k" style="margin-top:4pt">My words</span>'
             + blank_fl([("b", "My words are:"), ("s", "0.18in"), ("b", "my own"), ("s", "0.18in"), ("b", "public domain"), ("s", None)])
             + blank_fl([("b", "Author:"), ("s", None), ("b", "Year first published:"), ("s", "1.0in")])
             + blank_fl([("b", "Title and where I found it:"), ("s", None)])
             + blank_fl([("b", "Word count:"), ("s", "0.9in"), ("b", "My first line:"), ("s", None)])
             + f'<div class="box acc-b" style="margin-top:4pt;padding:4pt 9pt"><span class="k">Check my words</span>'
             + "".join(D.chk(c, 11, "font-size:9.8pt;line-height:1.28;margin-bottom:2pt") for c in [
                 "They are my own words, or a text first published in 1930 or earlier with its author, title and year written down.",
                 "They run about 100 words, and I counted them.", "I am comfortable saying every line out loud."]) + '</div>')
    return D.page("Text page · choose your words", "STUDENT", "Class 1", inner, n, wm, name=True, key="text")


def pace_page(n, wm=False):
    nv = "".join(f"<tr><td class='l'><b>{a}</b></td><td>{dec(b * spb(BPM), 3)}</td></tr>" for a, b in NOTE_VALUES)
    inner = (CSS_CC +
             P_(f'Step 2: time your words. In 4/4 there are 4 beats in a bar, and a beat lasts 60 ÷ BPM seconds. The voice needs a window of 16 bars, from bar 3 to bar 18. Every number below is computed, so you can check yours against it.', 10.2, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:5pt 9pt;flex:1.2"><span class="k">The formulas (4/4)</span>'
             f'<p style="margin:0 0 2pt;font-size:9.6pt"><b>Seconds per beat</b> = 60 ÷ BPM · <b>Seconds per bar</b> = 4 × 60 ÷ BPM = 240 ÷ BPM</p>'
             f'<p style="margin:0 0 2pt;font-size:9.6pt"><b>Seconds for 20 bars</b> = 20 × 240 ÷ BPM = 4800 ÷ BPM · <b>16 voice bars</b> = 3840 ÷ BPM</p>'
             f'<p style="margin:0 0 2pt;font-size:9.6pt"><b>Seconds to say your words</b> = words × 60 ÷ words per minute</p>'
             f'<p style="margin:0 0 2pt;font-size:9.6pt"><b>Words per minute</b> = words × 60 ÷ seconds (time yourself reading aloud)</p>'
             f'<p style="margin:0;font-size:9.6pt"><b>At 80 BPM:</b> a beat is 0.75 s, a bar is 3 s, 20 bars are 60 s and the voice window runs from 6 s (after 2 bars) to 54 s: 48 s.</p></div>'
             f'<div class="box" style="padding:5pt 9pt;flex:.8"><span class="k">Rounding rules</span><p style="margin:0;font-size:9.2pt;line-height:1.32">Seconds to 3 decimals; '
             f'a 5 rounds up. So 60 ÷ 70 = 0.857… s. Words that fit are whole words, rounded down. The 80 BPM numbers (0.75 s, 3 s, 60 s, 48 s) are exact.</p></div></div>'
             f'<span class="k" style="margin-top:5pt">How long is a beat, a bar, the piece and the voice window? (the shaded row is this project)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>BPM</th><th>Seconds per beat</th><th>Seconds per bar</th><th>20 bars (s)</th><th>Voice window, 16 bars (s)</th><th>Words that fit</th></tr>{tempo_rows()}</table>'
             f'<span class="k" style="margin-top:3pt">How long do 100 words take at different speaking speeds? (at 80 BPM)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Words per minute</th><th>Seconds for 100 words</th><th>Bars for 100 words</th><th>Words in the 48 s window</th></tr>{wpm_rows()}</table>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:4pt"><div style="flex:1"><span class="k">Pauses at 80 BPM (seconds)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Pause</th><th>Seconds</th></tr>{nv}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">A pause of 2 beats is 1.5 s. Every pause uses up time from the window, so count them.</p></div>'
             f'<div class="box" style="padding:5pt 9pt;flex:1.3"><span class="k">Try it (answers in the line below)</span>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32">1. How many seconds do 90 words take at 120 words per minute? 2. What is the speed if you say 150 words in 60 seconds? 3. How many bars at 80 BPM is 45 seconds? 4. How long are 6 pauses of 2 beats?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 45 s (90 × 60 ÷ 120). 2. 150 words per minute (150 × 60 ÷ 60). 3. 15 bars (45 ÷ 3). 4. 9 s (6 × 1.5).</p></div></div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:5pt 9pt"><span class="k">My plan</span>'
             f'<div class="fl" style="margin:3pt 0 3pt;font-size:10pt"><b>My words:</b><span></span><b>Time to read them aloud:</b><span></span><b>s</b><b style="margin-left:8pt">My speed =</b><span></span><b>words per minute</b></div>'
             f'<div class="fl" style="margin:0 0 3pt;font-size:10pt"><b>Seconds to say them:</b><span></span><b>Pauses:</b><span style="flex:0 0 0.5in"></span><b>× 1.5 s =</b><span></span><b>s</b></div>'
             f'<div class="fl" style="margin:0;font-size:10pt"><b>Total voice time:</b><span></span><b>s. It fits the 48 s window:</b><span style="flex:0 0 0.4in"></span><b>yes</b><span style="flex:0 0 0.3in"></span><b>no, so I will cut</b><span></span><b>words</b></div></div>')
    return D.page("Pace page · time your words", "STUDENT", "Class 1", inner, n, wm, name=True, key="pace")


def db_rows():
    notes = {0: "Full scale. Louder than this clips.", -3: "A little quieter", -6: "About half the amplitude", -12: "About a quarter", -18: "About an eighth", -24: "About a sixteenth"}
    return "".join(f"<tr{' class=\"hi\"' if db in (-6, -12, -18) else ''}><td><b>{('0' if db == 0 else str(db).replace('-', '−'))} dB</b></td><td>{dec(F(amp(db)).limit_denominator(10 ** 9), 3)}</td><td class='l'>{notes[db]}</td></tr>" for db in DB_ROWS)


def record_page(n, wm=False):
    mine = "".join("<tr><td style='height:19pt'></td><td></td><td></td><td></td></tr>" for _ in range(4))
    inner = (CSS_CC +
             P_('Step 3: record the voice. The voice goes from the microphone to an audio track and then through the tools of the next pages. A clean recording is the most important part: no setting can fully fix a noisy or clipped take.', 10.2, 3) +
             fig(chain_body(1560, "chain page"), 100) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1"><span class="k" style="margin-top:2pt">Decibels and amplitude</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Level</th><th>Amplitude</th><th>In words</th></tr>{db_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Amplitude = 10^(dB ÷ 20), to 3 decimals. Every 6 dB is about half or double. The shaded rows are the model levels (page {pg("duck")}).</p></div>'
             f'<div class="box acc-b" style="padding:5pt 9pt;flex:1.1"><span class="k">Before you record</span><ul style="margin:0">'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:1pt">Quiet room, soft things around you, headphones on.</li>'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:1pt">Start with the microphone about 15 cm (6 in) from your mouth, a little to the side; use a pop filter if you have one.</li>'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:1pt">Record 5 seconds of the silent room, then speak at your performance volume.</li>'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:1pt">Peaks around −12 to −6 dB; never 0 dBFS.</li>'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:0">Record at least three takes of the whole text.</li></ul></div></div>'
             f'<span class="k" style="margin-top:4pt">My recording log</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:12%">Take</th><th>Which part (bars)</th><th>Loudest peak (dB)</th><th>What I will keep or fix</th></tr>{mine}</table>'
             f'<div class="box" style="margin-top:4pt;padding:4pt 9pt"><span class="k">Check my recording</span>'
             + "".join(D.chk(c, 11, "font-size:9.8pt;line-height:1.28;margin-bottom:2pt") for c in [
                 "My peaks stay below 0 dBFS, and I checked the meter while speaking.",
                 "I can hear no hum, clicks or room noise on the voice alone.",
                 "I recorded all of my words at least three times, and I named the takes."]) + '</div>')
    return D.page("Record page · the signal chain and your levels", "STUDENT", "Class 1", inner, n, wm, name=True, key="record")


def hp_rows():
    return "".join(f"<tr{' class=\"hi\"' if f == HP_FC else ''}><td><b>{f} Hz</b></td><td>{fmt(F(f, HP_FC))} × cutoff</td><td><b>{dec(F(hp_db(f)).limit_denominator(10 ** 9), 2)} dB</b></td></tr>" for f in HP_ROWS)


def comp_rows():
    rows = []
    for x in COMP_IN:
        o4, o2 = comp_out(x, 4), comp_out(x, 2)
        over = x - COMP_T
        cell = lambda v: str(fmt(v)).replace("-", "−")
        rows.append(f"<tr><td><b>{cell(x)}</b></td><td>{cell(over)}</td><td>{cell(o4)}</td><td><b>{cell(comp_gr(x, 4))}</b></td><td>{cell(o2)}</td><td><b>{cell(comp_gr(x, 2))}</b></td></tr>")
    return "".join(rows)


OCT_Q = [(80, 320), (40, 80), (3000, 6000), (20, 80)]


def oct_text(a, b):
    o = math.log2(b / a)
    return f"{a} Hz to {b} Hz: {fmt(abs(o))} octave{'s' if abs(o) != 1 else ''} {'up' if o > 0 else 'down'}"


def voicefx_page(n, wm=False):
    mine = "".join(f"<tr><td class='l' style='height:21pt'><b>{a}</b></td><td></td><td></td></tr>" for a in ("High-pass cutoff (Hz)", "Lift near 3 kHz (dB, or none)", "Anything I turned down (Hz and dB)"))
    inner = (CSS_CC +
             P_('Step 4: clean up the voice. A high-pass filter turns down the lows below its cutoff, where a voice has little to say but a room has rumble. A little lift where the voice has presence can add clarity. '
                'Both are starting points: set them by ear with Channel EQ, and write down what you chose.', 10.2, 3) +
             fig(eq_body(1500, "eq page"), 70, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1"><span class="k" style="margin-top:2pt">How much is turned down (an 80 Hz high-pass)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Frequency</th><th>Distance</th><th>Level</th></tr>{hp_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Level = −10 × log10(1 + (80 ÷ f)^4) dB, a 2-pole high-pass: 12 dB per octave. Rounded to 2 decimals; a 5 rounds up.</p></div>'
             f'<div style="flex:1"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">Rough zones (every voice differs)</span>'
             f'<p style="margin:0 0 2pt;font-size:9.6pt;line-height:1.32"><b>Body:</b> about 85 to 255 Hz, so a cutoff of 80 Hz leaves it alone.</p>'
             f'<p style="margin:0 0 2pt;font-size:9.6pt;line-height:1.32"><b>Presence:</b> about 2 to 5 kHz; a small lift adds clarity.</p>'
             f'<p style="margin:0;font-size:9.6pt;line-height:1.32"><b>Sibilance:</b> about 5 to 8 kHz; harsh s sounds live here, and a de-esser (if your version has one) can tame them.</p></div></div></div>'
             f'<div class="box" style="padding:5pt 9pt;margin-top:5pt"><span class="k">Try it: how many octaves?</span>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32">Octaves from f1 to f2 = log2(f2 ÷ f1). 1. From 80 Hz up to 320 Hz. 2. From 40 Hz up to 80 Hz. 3. From 3000 Hz up to 6000 Hz. 4. From 20 Hz up to 80 Hz.</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 2 octaves (80, 160, 320). 2. 1 octave. 3. 1 octave. 4. 2 octaves (log2 4 = 2): so 20 Hz is 24.10 dB down, as the table shows.</p></div>'
             f'<span class="k" style="margin-top:5pt">My EQ settings</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:38%">Setting</th><th>My choice</th><th>Why</th></tr>{mine}</table>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Check my EQ</span>'
             + "".join(D.chk(c, 11, "font-size:9.8pt;line-height:1.28;margin-bottom:2pt") for c in [
                 "I listened to the voice alone with the EQ on and off, and the rumble is gone.",
                 "My voice still sounds like me: not thin, not boomy.",
                 "I wrote my cutoff and any lift on the settings table."]) + '</div>')
    return D.page("Voice page · EQ", "STUDENT", "Class 2", inner, n, wm, name=True, key="voicefx")


def compress_page(n, wm=False):
    mine = "".join(f"<tr><td class='l' style='height:21pt'><b>{a}</b></td><td></td><td></td></tr>" for a in ("Threshold (dB)", "Ratio", "Makeup gain (dB)", "De-esser (yes or no)"))
    inner = (CSS_CC +
             P_('Step 4, continued: compress the voice. A compressor turns down the loudest parts above its threshold, so quiet words are not lost. '
                'The ratio says how much: at 4:1 every 4 dB over the threshold becomes 1 dB.', 10.2, 3) +
             fig(comp_body(1500, "comp page"), 70, 3) +
             f'<span class="k" style="margin-top:2pt">The compressor, with a threshold of −18 dB (all in dB)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Input</th><th>Over the threshold</th><th>Output at 4:1</th><th>Gain reduction at 4:1</th><th>Output at 2:1</th><th>Gain reduction at 2:1</th></tr>{comp_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 3pt;font-size:8.6pt">Above the threshold: output = threshold + (input − threshold) ÷ ratio, and gain reduction = input − output. Below it nothing changes. '
             f'A −6 dB peak at 4:1 comes out at −15 dB: 9 dB of gain reduction, so +9 dB of makeup gain puts the peak back at −6 dB.</p>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Try it (answers in the line below)</span>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32">1. At 4:1 with a −18 dB threshold, what comes out when −10 dB goes in? 2. How much gain reduction does a −2 dB input get at 2:1? 3. What comes out at 2:1 for −6 dB in? 4. A peak 12 dB over the threshold comes out 3 dB over: what is the ratio?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. −16 dB. 2. 8 dB. 3. −12 dB. 4. 4:1 (12 ÷ 3 = 4).</p></div>'
             f'<span class="k" style="margin-top:5pt">My compressor settings</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:38%">Setting</th><th>My choice</th><th>Why</th></tr>{mine}</table>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Check my compressor</span>'
             + "".join(D.chk(c, 11, "font-size:9.8pt;line-height:1.28;margin-bottom:2pt") for c in [
                 "The gain reduction meter moves on the loud words and falls back on the quiet ones.",
                 "With the compressor on, quiet words are easier to hear and nothing sounds squashed.",
                 "My threshold, ratio and makeup gain are written on the settings table."]) + '</div>')
    return D.page("Voice page · compressor", "STUDENT", "Class 2", inner, n, wm, name=True, key="comp")


def lanes_rows():
    return "".join(f"<tr><td class='l'><b>{ln.title()}</b></td><td>{a}–{b}</td><td>{b - a + 1}</td><td>{fmt((a - 1) * bar_len(BPM))} to {fmt(b * bar_len(BPM))}</td></tr>"
                   for ln, a, b in LANES if ln != "BED LEVEL")


def bed_page(n, wm=False):
    mine = "".join("<tr><td style='height:19pt'></td><td></td><td></td><td></td></tr>" for _ in range(3))
    inner = (CSS_CC +
             P_(f'Step 5: build the music bed. At {BPM} BPM a bar lasts 3 seconds, so 20 bars last 60 seconds. The piece has three sections: two bars of intro, 16 bars for the voice and two bars of outro. '
                f'The bed is there to support the voice: simple, steady and quiet enough to leave room for every word.', 10.2, 3) +
             f'<div style="margin:0 0 3pt">{D.body_svg(map_body(1600, "map page"))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1"><span class="k" style="margin-top:2pt">Bars each lane plays</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Lane</th><th>Bars</th><th>Count</th><th>Seconds</th></tr>{lanes_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Start of bar b = (b − 1) × 3 s. The map shows the worked example’s five phrases (page {pg("example")}); yours will differ.</p></div>'
             f'<div class="box acc-b" style="padding:5pt 9pt;flex:1.2"><span class="k">What makes a good bed</span><ul style="margin:0">'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:1pt">Two or three parts at most, such as keys and a soft drum pattern.</li>'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:1pt">Chords or a pattern that repeat, with no busy melody that competes with the words.</li>'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:1pt">Use a Session Player or Apple Loops that come with Logic, or notes you play yourself.</li>'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:0">Set the bed so its peaks are near −12 dB; ducking will take it 6 dB lower under the voice.</li></ul></div></div>'
             f'<p class="small" style="margin:3pt 0 2pt;font-size:8.6pt">The voice window is bars 3–18: it starts at (3 − 1) × 3 = 6 s and ends at 18 × 3 = 54 s. The bed alone plays in bars 1–2 (0 to 6 s) and bars 19–20 (54 to 60 s).</p>'
             f'<span class="k" style="margin-top:3pt">My 20 bars (my tempo: ________ BPM, 20 bars: ________ s)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:20%">Section</th><th>Bars</th><th>What plays</th><th>Starts at (s)</th></tr>{mine}</table>'
             f'<div class="box acc-b" style="margin-top:4pt;padding:4pt 9pt"><span class="k">Check my bed</span>'
             + "".join(D.chk(c, 11, "font-size:9.8pt;line-height:1.28;margin-bottom:2pt") for c in [
                 "I can say where my voice starts and ends, in bars and in seconds.",
                 "Every part of my bed came with Logic or is my own playing, and I can name each one.",
                 "My bed is simple enough that I can still hear every word over it."]) + '</div>')
    return D.page("Music bed page · the 20-bar map", "STUDENT", "Class 2", inner, n, wm, name=True, key="bed")


def level_rows():
    rows = [("Voice", VOICE_PEAK, "peaks"), ("Bed on its own (intro, outro)", BED_ALONE, "peaks"), ("Bed under the voice", BED_UNDER, "peaks")]
    return "".join(f"<tr><td class='l'><b>{a}</b></td><td>{str(db).replace('-', '−')} dB</td><td>{dec(F(amp(db)).limit_denominator(10 ** 9), 3)}</td></tr>" for a, db, _ in rows) + \
        f"<tr><td class='l'><b>Master, all together</b></td><td>below {str(CEILING).replace('-', '−')} dBFS</td><td>below {dec(F(amp(CEILING)).limit_denominator(10 ** 9), 3)}</td></tr>"


def rel_rows():
    return "".join(f"<tr><td class='l'><b>{a}</b></td><td>{fmt(b * spb(BPM) * 1000)} ms</td></tr>" for a, b in NOTE_VALUES)


def duck_page(n, wm=False):
    def box(title, items, acc=False):
        return (f'<div class="box{" acc-b" if acc else ""}" style="padding:5pt 9pt"><span class="k">{title}</span>'
                + "".join(D.chk(c, 11, "font-size:9.6pt;line-height:1.28;margin-bottom:2pt") for c in items) + '</div>')
    inner = (CSS_CC +
             P_('Step 6: duck, mix and bounce. Ducking lowers the music while someone speaks and lets it rise again in the pauses. It is how the bed makes room for every word. '
                'There are two ways to do it: a side chain on a compressor, or volume automation you draw yourself. Settings are starting points; set them by ear.', 10.2, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">Way 1 · side chain</span>'
             f'<ol style="margin:0;padding-left:14pt;font-size:9.4pt;line-height:1.3"><li>Insert Compressor on the music bed track.</li><li>In its Side Chain menu, choose the voice track as the source.</li>'
             f'<li>Lower the threshold until the compressor reacts to the voice; try a ratio of 4:1 or higher, an attack of about 10 ms and a release of about 300 ms.</li>'
             f'<li>Watch the gain reduction meter: it should show about 6 dB while the voice speaks, and fall back in the pauses.</li></ol></div>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Way 2 · volume automation</span>'
             f'<ol style="margin:0;padding-left:14pt;font-size:9.4pt;line-height:1.3"><li>Show the automation view on the bed track and choose Volume.</li>'
             f'<li>At the start of each phrase, draw the bed down by 6 dB, from −12 dB to −18 dB.</li><li>Draw it back up in each pause, and keep it up after the last phrase.</li>'
             f'<li>Fade it out over bars 19 and 20, from 54 s to 60 s.</li></ol></div></div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:4pt"><div style="flex:1.25"><span class="k">The model level plan</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Track</th><th>Level</th><th>Amplitude</th></tr>{level_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Ducking 6 dB takes the bed from −12 dB to −18 dB: 0.126 ÷ 0.251 = 0.5 (rounded), half the amplitude. The voice’s peaks sit 12 dB above the bed under them: 10^(12 ÷ 20) is about 4 times.</p></div>'
             f'<div style="flex:1"><span class="k">Release time at 80 BPM</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Length</th><th>Milliseconds</th></tr>{rel_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">A release of 300 ms is 300 ÷ 750 = 0.4 of a beat. Longer is smoother; shorter is more pumping.</p></div></div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div>'
             + box("Voice first", ["I set the voice level first, then the bed.", "Every word can be heard on headphones and on speakers.", "The bed comes back up in the pauses and does not pump."], True)
             + '</div><div>'
             + box("Levels", ["Voice peaks near −6 dB, bed near −12 dB, and about −18 dB under the voice.", "The master’s peaks stay below 0 dBFS; I aimed for −1 dB.", "If my teacher set a loudness target, I checked the Loudness Meter."])
             + '</div></div>'
             f'<div class="box" style="margin-top:5pt;padding:5pt 9pt"><span class="k">The listening test</span><p style="margin:0 0 3pt;font-size:10pt;line-height:1.36">Play the whole piece with your eyes closed and '
             f'rate each part from 1 (weak) to 5 (very strong). Can you hear every word? Does the music duck when you speak and come back in the pauses? Does the fade-out feel finished? Write what you hear:</p>'
             f'<div class="fl" style="margin:2pt 0;font-size:10pt"><b>Words:</b><span></span><b>Ducking:</b><span></span><b>Pauses:</b><span></span><b>Fade-out:</b><span></span></div></div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:5pt 9pt"><span class="k">Bounce</span>'
             + "".join(D.chk(c, 11, "font-size:9.8pt;margin-bottom:2pt") for c in [
                 "The bounce starts at bar 1 and ends at the planned length (20 bars; check the seconds for my tempo on page " + str(pg("pace")) + ").",
                 "MP3 or WAV bounced, and the .logicx project zipped.", f"Both files named {FILE_NAME}."]) + '</div>'
             )
    return D.page("Ducking page · mix and bounce", "STUDENT", "Class 3", inner, n, wm, name=True, key="duck")


# ================================================================ worked example (2 pages)
def ex_phrase_rows():
    rows = []
    for k, ((a, b), c) in enumerate(zip(EX_TIME, EX_COUNTS), start=1):
        rows.append(f"<tr><td><b>{k}</b></td><td>{c}</td><td>{dec(speak_secs(c), 2)}</td><td>{dec(a, 2)}</td><td>{dec(b, 2)}</td></tr>")
    return "".join(rows)


def example_page(n, wm=False):
    qs = " ".join(f"{i + 1}. {q}" for i, q in enumerate(EX_QUESTIONS))
    phr = " ".join(f"<b>{k}</b> {t}" for k, t in enumerate(EX_PHRASES, start=1))
    inner = (CSS_CC +
             f'<p style="margin:0 0 5pt;font-size:10.4pt">An <b>invented plan on paper</b>: a student’s own words and a 60-second piece at {BPM} BPM. No audio is included. '
             f'Student projects will differ. Page 1 of 2: the plan, the words and the numbers.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box"><span class="k">1 · A weak plan</span><p style="margin:0;font-size:10.4pt">{EX_WEAK}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.4pt">It has no words, no tempo, no numbers and no plan for the music, and it uses a song someone else made.</p></div>'
             f'<div class="box acc-b"><span class="k">2 · A clear plan</span><p style="margin:0;font-size:8.8pt;line-height:1.3">{EX_STRONG}</p></div></div>'
             f'{D.H2("3 · The words (the student’s own, invented for this kit)")}'
             f'<div class="box" style="padding:5pt 9pt"><p style="margin:0;font-size:9.8pt;line-height:1.38">{phr}</p></div>'
             f'{D.H2("4 · The timeline in seconds")}'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.4"><table class="t cc" style="font-size:9.4pt"><tr><th>Phrase</th><th>Words</th><th>Say time (s)</th><th>Starts (s)</th><th>Ends (s)</th></tr>{ex_phrase_rows()}</table></div>'
             f'<p style="margin:0;flex:1.6;font-size:9.6pt;line-height:1.34">At {WPM} words per minute each word takes 60 ÷ 125 = 0.48 s, so {EX_WORDS} words take {fmt(speak_secs(EX_WORDS))} s. '
             f'The first phrase starts at 6 s, the top of the voice window (after 2 bars × 3 s). A pause of {PAUSE_BEATS} beats = {fmt(PAUSE_S)} s sits between phrases, four pauses = 6 s. '
             f'The last phrase ends at {fmt(EX_END)} s, {fmt(54 - EX_END)} s before the window closes at 54 s, so the words fit.</p></div>'
             f'<div class="box" style="margin-top:6pt"><span class="k">5 · Three feedback questions (invented)</span><p style="margin:0;font-size:9.8pt;line-height:1.34">{qs}</p></div>'
             f'<table class="t cc" style="font-size:9.4pt;margin-top:6pt"><tr><th>BPM</th><th>Bar (s)</th><th>20 bars (s)</th><th>Voice window (s)</th><th>Words that fit at 125 wpm</th></tr>'
             + "".join(f"<tr><td><b>{t}</b></td><td>{dec(bar_len(t), 3)}</td><td>{dec(piece_len(t), 3)}</td><td>{dec(window_len(t), 3)}</td><td>{words_fit(t)}</td></tr>" for t in (70, 80, 90)) + '</table>')
    return D.page("Worked example · the plan, the words and the numbers", "EXAMPLE", "Teacher", inner, n, wm, ak=True, key="example")


def example2_page(n, wm=False):
    rows = [("High-pass cutoff", "80 Hz, 12 dB per octave"), ("Lift near 3 kHz", "+2 dB, a gentle bell"), ("Compressor", "Threshold −18 dB, ratio 4:1"), ("Gain reduction on the loudest peak", "9 dB (−6 dB in, −15 dB out)"),
            ("Makeup gain", "+9 dB, so the peaks return to −6 dB"), ("Bed", "Keys and a soft drum pattern, peaks near −12 dB"), ("Ducking", "Side chain from the voice, about 6 dB, release 300 ms"), ("Fade-out", "Bars 19–20, 54 s to 60 s")]
    srows = "".join(f"<tr><td class='l'><b>{a}</b></td><td class='l'>{b}</td></tr>" for a, b in rows)
    inner = (CSS_CC +
             f'<p style="margin:0 0 4pt;font-size:10.4pt">Page 2 of 2: the settings, the 20 bars and what to listen for.</p>'
             f'{D.H2("6 · The settings", True)}'
             f'<table class="t cc" style="font-size:9.6pt"><tr><th style="width:36%">Setting</th><th>The model’s choice</th></tr>{srows}</table>'
             f'<p style="margin:3pt 0 0;font-size:9.6pt;line-height:1.34">Why these choices: {EX_NOTE}.</p>'
             f'{D.H2("7 · The 20 bars")}'
             + fig(map_body(1600, "map page"), 76) +
             f'<p style="margin:0;font-size:9.8pt;line-height:1.36">The keys play from bar 1 and the soft drums join at bar 3, when the voice enters at 6 s. The bed is at −12 dB on its own and ducks to −18 dB under the voice, '
             f'rising for about 300 ms in each pause. After the last phrase at {fmt(EX_END)} s the bed comes back up, and from 54 s (bar 19) it fades out over 6 seconds.</p>'
             f'{D.H2("8 · Mix choices")}'
             f'<p style="margin:0;font-size:9.8pt;line-height:1.36">The voice is set first, with its peaks near −6 dB, and the bed under it. Every word can be heard on headphones and on speakers, and the master’s peaks stay below −1 dBFS.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:6pt"><div class="box acc-b"><span class="k">9 · Moments to point out in class</span><ul style="margin:0">'
             f'<li style="font-size:9.8pt;margin-bottom:2pt">At 6 seconds the voice enters and the bed drops 6 dB.</li>'
             f'<li style="font-size:9.8pt;margin-bottom:2pt">In each 1.5-second pause the bed comes back up.</li>'
             f'<li style="font-size:9.8pt;margin-bottom:0">At 54 seconds the fade-out begins.</li></ul></div>'
             f'<div class="box"><span class="k">10 · What to listen for when you grade</span><ul style="margin:0">'
             f'<li style="font-size:9.8pt;margin-bottom:2pt">Words that fit the window, with the source named (rubric row 1).</li>'
             f'<li style="font-size:9.8pt;margin-bottom:2pt">A clean voice with settings that match the card (rows 2 and 3).</li>'
             f'<li style="font-size:9.8pt;margin-bottom:0">Every word audible over a bed that ducks and fades (row 4).</li></ul></div></div>')
    return D.page("Worked example · the settings, the 20 bars and the mix", "EXAMPLE", "Teacher", inner, n, wm, ak=True, key="example2")


PAGES = {"howto": howto_page, "overview": overview_page, "setup": setup_page, "example": example_page, "example2": example2_page,
         "text": text_page, "pace": pace_page, "record": record_page, "voicefx": voicefx_page, "comp": compress_page, "bed": bed_page, "duck": duck_page}

def vocab8_page(n, wm=False):
    cells = "".join(
        f'<div class="box" style="padding:6pt 8pt 4pt"><p style="margin:0 0 2pt;font-size:10.4pt;line-height:1.3"><b style="font-family:Oswald;font-size:12.5pt;'
        f'text-transform:uppercase;letter-spacing:.02em">{a}</b> — {b}</p>'
        f'<div class="fl" style="margin:15pt 0 13pt"><b>In my own words:</b><span></span></div>'
        f'<div class="fl" style="margin:0 0 8pt"><b>{VOCAB_PROMPT}</b><span></span></div></div>' for a, b in VOCAB)
    inner = (f'<p style="font-size:11.4pt;margin:0 0 7pt">The eight words from your project sheet, with definitions. Rewrite each in your '
             f'own words, then show where it happens in your own patches.</p><div style="display:grid;grid-template-columns:1fr 1fr;gap:8pt">{cells}</div>')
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



BADGE = {"text": "Class 1", "pace": "Class 1", "record": "Class 1", "voicefx": "Class 2", "comp": "Class 2", "bed": "Class 2", "duck": "Class 3",
         "present": f"Classes {CLASSES - 1}–{CLASSES}"}
EXPECT_STEP = {"text": {1}, "pace": {2}, "record": {3}, "voicefx": {4}, "comp": {4}, "bed": {5}, "duck": {6}}
# hand-typed expectations, worked out on paper before the code
# BPM: seconds per beat, per bar, for 20 bars, for the 16 voice bars, whole words that fit at 125 words per minute
WANT_TEMPO = {60: ("1.000", "4.000", "80.000", "64.000", "133"), 70: ("0.857", "3.429", "68.571", "54.857", "114"), 80: ("0.750", "3.000", "60.000", "48.000", "100"),
              90: ("0.667", "2.667", "53.333", "42.667", "88"), 100: ("0.600", "2.400", "48.000", "38.400", "80")}
# words per minute: seconds for 100 words, bars at 80 BPM, words in the 48 s window
WANT_WPM = {100: ("60.000", "20.000", "80"), 115: ("52.174", "17.391", "92"), 125: ("48.000", "16.000", "100"), 140: ("42.857", "14.286", "112"), 150: ("40.000", "13.333", "120")}
WANT_NOTE_S = ["0.750", "0.375", "0.188"]
WANT_DB = {0: "1.000", -3: "0.708", -6: "0.501", -12: "0.251", -18: "0.126", -24: "0.063"}
WANT_HP = {20: ("0.25", "−24.10"), 40: ("0.5", "−12.30"), 80: ("1", "−3.01"), 160: ("2", "−0.26"), 320: ("4", "−0.02")}
# compressor, threshold -18 dB: input: (over, out 4:1, gain reduction 4:1, out 2:1, gain reduction 2:1)
WANT_COMP = {-18: (0, -18, 0, -18, 0), -14: (4, -17, 3, -16, 2), -10: (8, -16, 6, -14, 4), -6: (12, -15, 9, -12, 6), -2: (16, -14, 12, -10, 8)}
WANT_EX_ROWS = ["1 17 8.16 6.00 14.16", "2 17 8.16 15.66 23.82", "3 17 8.16 25.32 33.48", "4 16 7.68 34.98 42.66", "5 17 8.16 44.16 52.32"]
SLIDE_PAGE_REFS = ((4, "text"), (5, "pace"), (6, "record"), (7, "logicref"), (8, "logicref"), (9, "voicefx"), (10, "comp"), (11, "bed"), (12, "voicefx"), (13, "bed"), (14, "duck"), (15, "duck"))     # (index into SLIDES, page the notes must name)
NEGATIONS = ("not", "no ", "never", "nor ", "n’t", "without", "none")


def svg_count(svg, cls):
    return len(re.findall(rf'class="{cls}"', svg))


def verify_content():
    errs = []
    counts = dict(goals=(GOALS, 4), vocab=(VOCAB, 8), reqs=(REQS, 7), steps=(STEPS, 7), tips=(TIPS, 4), check=(CHECK, 6),
                  rubric=(RUBRIC, 5), struggles=(STRUGGLES, 4), resources=(RESOURCES, 5), slides=(SLIDES, 20), plan=(PLAN, 25),
                  logic=(LOGIC_REF, 9), sections=(SECTIONS, 3), lanes=(LANES, 4), pd=(PD_TEXTS, 9), phrases=(EX_PHRASES, 5))
    for nm, (lst, nexp) in counts.items():
        if len(lst) != nexp:
            errs.append(f"{nm}: {len(lst)} items, expected {nexp}")
    if RUBRIC_TOTAL != 25 or LEVELS != [1, 2, 3, 4, 5] or len(RUBRIC_SHORT) != 5:
        errs.append("rubric is /25, levels 1-5")
    if FILE_NAME not in CHECK[2]:
        errs.append("file name format must be on the checklist")
    if [w for w, _ in VOCAB] != ["Spoken word", "Public domain", "Words per minute", "Comping", "High-pass filter", "Compressor", "Ducking", "Decibel (dB)"]:
        errs.append("vocabulary: spoken word, public domain, words per minute, comping, high-pass filter, compressor, ducking, decibel (dB)")
    if set(TAGS) & {"Holiday", "Student Practice", "Theme", "Seasonal"} or "Performing Arts" in SUBJECTS:
        errs.append("tags and subjects must not be headings")
    if "Martin Luther King Day" not in TAGS:
        errs.append("the Martin Luther King Day tag entry (a real entry of TAG-OPTIONS.json) is expected")
    if len(LISTING_TITLE) > 80 or "Logic Pro" not in LISTING_TITLE[:30]:
        errs.append("listing title: at most 80 characters, 'Logic Pro' in the first 30")
    for w in ("martin", " king ", "mlk", "winter", "holiday", "christmas", "hanukkah", "kwanzaa", "december", "january", "season", "festiv", "celebrat", "new year"):
        if w in " " + LISTING_TITLE.lower() + " ":
            errs.append(f"the listing title must not hold the seasonal or holiday word {w} (TpT Seasonal Titles rule)")
    if len(STEP_NAMES) != len(STEPS) or any(not s.startswith(f"<b>{nm}</b>") for s, nm in zip(STEPS, STEP_NAMES)):
        errs.append("STEPS must start with the bold names in STEP_NAMES (the pages cite them)")
    # ---- timing: exact fractions, by an independent float method, and against the hand-typed tables
    if [spb(b) for b in (80, 60, 100)] != [F(3, 4), F(1), F(3, 5)] or bar_len(80) != 3 or bar_len(100) != F(12, 5) or bar_len(90) != F(8, 3):
        errs.append("a beat = 60 / BPM (0.75, 1, 0.6 s at 80, 60, 100) and a bar = 240 / BPM (3, 8/3, 2.4 s)")
    if piece_len(80) != 60 or abs(20 * 4 * 60.0 / 80 - 60.0) > 1e-12 or BARS * 240 / 80 != 60.0 or piece_len(BPM) != 4800 / F(BPM):
        errs.append("20 bars at 80 BPM = 20 x 240 / 80 = 60 s")
    if window_len(80) != 48 or voice_start(80) != 6 or (VOICE_TO - VOICE_FROM + 1) != 16 or (OUTRO_TO - OUTRO_FROM + 1) != 2 or INTRO_BARS != 2 or INTRO_BARS + 16 + 2 != BARS:
        errs.append("the voice window is bars 3-18: 16 bars = 48 s, from 6 s to 54 s, between 2 bars of intro and 2 of outro")
    if (VOICE_TO) * bar_len(80) != 54 or (OUTRO_FROM - 1) * bar_len(80) != 54:
        errs.append("the voice window ends at 54 s, when bar 19 begins")
    for bpm, row in WANT_TEMPO.items():
        have = (dec(spb(bpm), 3), dec(bar_len(bpm), 3), dec(piece_len(bpm), 3), dec(window_len(bpm), 3), str(words_fit(bpm)))
        if have != row:
            errs.append(f"timing at {bpm} BPM: computed {have} differs from the hand-typed {row}")
        if abs(float(bar_len(bpm)) - 240.0 / bpm) > 1e-12 or abs(float(window_len(bpm)) - 16 * 240.0 / bpm) > 1e-9:
            errs.append(f"timing at {bpm} BPM: float cross-check")
    if words_fit(80) != 100 or F(100) * 60 / WPM != 48:
        errs.append("100 words at 125 words per minute = 48 s = the 16-bar window at 80 BPM")
    for w, (s_, b_, n_) in WANT_WPM.items():
        have = (dec(speak_secs(100, w), 3), dec(speak_secs(100, w) / bar_len(80), 3), fmt(F(48) * w / 60))
        if have != (s_, b_, n_):
            errs.append(f"speaking speed {w}: computed {have} differs from the hand-typed {(s_, b_, n_)}")
        if abs(float(speak_secs(100, w)) - 6000.0 / w) > 1e-9:
            errs.append(f"speaking speed {w}: float cross-check")
    if [dec(b * spb(BPM), 3) for _, b in NOTE_VALUES] != WANT_NOTE_S or PAUSE_S != F(3, 2):
        errs.append("note lengths at 80 BPM: 0.750, 0.375, 0.188 s; a pause of 2 beats is 1.5 s")
    if [round(math.log2(b / a)) for a, b in OCT_Q] != [2, 1, 1, 2] or comp_out(-10, 4) != -16 or comp_gr(-2, 2) != 8 or comp_out(-6, 2) != -12 or (12 / 3) != 4:
        errs.append("the octave and compressor try-it answers: 2, 1, 1, 2 octaves; -16 dB, 8 dB, -12 dB, 4:1")
    if (90 * 60 // 120, 150 * 60 // 60, 45 // 3, 6 * F(3, 2)) != (45, 150, 15, 9):
        errs.append("the pace page's try-it answers: 45 s, 150 words per minute, 15 bars, 9 s")
    # ---- the worked example: counted from the text
    if EX_COUNTS != [17, 17, 17, 16, 17] or EX_WORDS != 84 or any(re.search(r"[^\w’',.\- ]", p) for p in EX_PHRASES):
        errs.append(f"the example text: five phrases of 17, 17, 17, 16 and 17 words = 84 (counted {EX_COUNTS})")
    if speak_secs(EX_WORDS) != F(2016, 50) or EX_END != F(5232, 100) or 4 * PAUSE_S != 6 or voice_start(BPM) + speak_secs(EX_WORDS) + 4 * PAUSE_S != EX_END:
        errs.append("the example: 84 words = 40.32 s, four pauses = 6 s, the voice ends at 6 + 40.32 + 6 = 52.32 s")
    if not (80 <= EX_WORDS <= words_fit(BPM)) or EX_END > voice_start(BPM) + window_len(BPM):
        errs.append("the example's words must fit the voice window")
    if [(dec(a, 2), dec(b, 2)) for a, b in EX_TIME] != [("6.00", "14.16"), ("15.66", "23.82"), ("25.32", "33.48"), ("34.98", "42.66"), ("44.16", "52.32")]:
        errs.append("the example timeline: 6.00-14.16, 15.66-23.82, 25.32-33.48, 34.98-42.66, 44.16-52.32 s")
    for a, b in EX_TIME:
        if not (voice_start(BPM) <= a < b <= voice_start(BPM) + window_len(BPM)):
            errs.append("each example phrase lies inside the voice window")
    for (a0, b0), (a1, b1) in zip(EX_TIME, EX_TIME[1:]):
        if a1 - b0 != F(3, 2):
            errs.append("a pause of 2 beats (1.5 s) between the example phrases")
    # ---- decibels, the high-pass filter, the compressor, the levels
    for db, want in WANT_DB.items():
        if dec(F(amp(db)).limit_denominator(10 ** 9), 3) != want:
            errs.append(f"amplitude at {db} dB: {dec(F(amp(db)).limit_denominator(10 ** 9), 3)} differs from the hand-typed {want}")
        if abs(20 * math.log10(amp(db)) - db) > 1e-9:
            errs.append(f"amplitude {db} dB: round-trip")
    if abs(amp(-6) - 0.5) > 0.002 or abs(amp(6) - 2) > 0.02 or abs(amp(12) - 4) > 0.03:
        errs.append("6 dB is about half or double the amplitude; 12 dB about 4 times")
    for f_, (r_, w_) in WANT_HP.items():
        if (fmt(F(f_, HP_FC)), dec(F(hp_db(f_)).limit_denominator(10 ** 6), 2)) != (r_, w_):
            errs.append(f"high-pass at {f_} Hz: computed {(fmt(F(f_, HP_FC)), dec(F(hp_db(f_)).limit_denominator(10 ** 6), 2))} differs from the hand-typed {(r_, w_)}")
    if abs((hp_db(10) - hp_db(20)) + 12.0) > 0.1 or abs(hp_db(HP_FC) + 3.0103) > 1e-3:
        errs.append("the example high-pass falls about 12 dB per octave well below the cutoff and is -3.01 dB at the cutoff")
    for x, want in WANT_COMP.items():
        have = (x - COMP_T, comp_out(x, 4), comp_gr(x, 4), comp_out(x, 2), comp_gr(x, 2))
        if tuple(float(v) for v in have) != tuple(float(v) for v in want):
            errs.append(f"compressor at {x} dB: computed {have} differs from the hand-typed {want}")
    if comp_out(-6, 4) != -15 or comp_gr(-6, 4) != 9 or comp_out(-6, 4) + 9 != VOICE_PEAK:
        errs.append("a -6 dB peak at 4:1 with a -18 dB threshold comes out at -15 dB, 9 dB of gain reduction; +9 dB of makeup gain restores -6 dB")
    if (BED_ALONE, BED_UNDER, DUCK_DB, VOICE_PEAK, CEILING) != (-12, -18, 6, -6, -1) or abs(amp(BED_UNDER) / amp(BED_ALONE) - 0.5) > 0.002 or abs(amp(VOICE_PEAK) / amp(BED_UNDER) - 4) > 0.03:
        errs.append("levels: bed -12 dB, ducked 6 dB to -18 dB (half the amplitude), voice peaks -6 dB (12 dB above the bed under it, about 4 times), master below -1 dBFS")
    if abs(300 / 750 - 0.4) > 1e-12 or F(3, 4) * 1000 != 750:
        errs.append("a 300 ms release is 0.4 of a beat at 80 BPM (750 ms)")
    # ---- the drawings against the data
    mb = map_body(1600, "m check")[0]
    if (svg_count(mb, "sect"), svg_count(mb, "keysblk"), svg_count(mb, "drumbar"), svg_count(mb, "phrase"), svg_count(mb, "levelline")) != (3, 10, 18, 5, 1):
        errs.append("the 20-bar map drawing must hold 3 sections, 10 keys blocks, 18 drum bars, 5 voice phrases and 1 level line")
    for need in (">VOICE · 6 s TO 54 s<", ">INTRO<", ">OUTRO<", ">0 s<", ">12 s<", ">24 s<", ">36 s<", ">48 s<", ">60 s<", ">−12 dB<", ">−18 dB under the voice<", ">FADE OUT<", ">17 words<", ">16 words<"):
        if need not in mb:
            errs.append(f"the 20-bar map drawing must print {need}")
    if [int(x) for x in re.findall(r'font-size="25" text-anchor="middle" fill="#000" >(\d+)<', mb)][:20] != list(range(1, 21)):
        errs.append("the 20-bar map must number bars 1 to 20")
    pts = level_points()
    if pts[0] != (0.0, -12) or pts[-1] != (20.0, -24) or min(db for _, db in pts[:-1]) != BED_UNDER or max(db for _, db in pts) != BED_ALONE or any(b[0] < a[0] for a, b in zip(pts, pts[1:])):
        errs.append("the bed's level line: -12 dB at the start, -18 dB under the voice, -12 dB again, then down to the bottom at bar 20")
    phr = [(float(a), float(b)) for a, b in phrase_bars()]
    if any(abs(b - a - float(c) * 0.48 / 3) > 1e-9 for (a, b), c in zip(phr, EX_COUNTS)) or abs(phr[0][0] - 2.0) > 1e-9:
        errs.append("the voice phrases in the map are drawn from the timeline: the first starts at bar position 2 (6 s)")
    eb = eq_body(1500, "e check")[0]
    if svg_count(eb, "zone") != 3 or svg_count(eb, "curve") != 1:
        errs.append("the EQ drawing holds 3 zones and 1 curve")
    for need in (">80 Hz HIGH-PASS<", ">−3 dB at 80 Hz<", ">+3 dB near 3 kHz<", ">VOICE BODY<", ">PRESENCE<", ">SIBILANCE<", ">TURNED DOWN<"):
        if need not in eb:
            errs.append(f"the EQ drawing must print {need}")
    mc = re.search(r'class="curve" points="([^"]+)"', eb)
    if not mc:
        errs.append("the EQ drawing has no curve")
    else:
        worst = 0.0
        for q in mc.group(1).split():
            x, y = map(float, q.split(","))
            f = 20 * 10 ** (3 * (x - 150) / 1240)
            db = 12 - (y - 70) / 400 * 42
            exp = max(hp_db(f) + 3 * math.exp(-(math.log(f / 3000) ** 2) / (2 * 0.45 ** 2)), -28)
            worst = max(worst, abs(db - exp))
        if worst > 0.1:
            errs.append(f"the EQ curve differs from the high-pass plus bell data by {worst:.2f} dB")
    cb_ = comp_body(1500, "c check")[0]
    curves = re.findall(r'class="curve" points="([^"]+)"', cb_)
    if len(curves) != 2:
        errs.append("the compressor drawing holds 2 curves (2:1 and 4:1)")
    else:
        for ratio, c in zip((2, 4), curves):
            back = []
            for q in c.split():
                x, y = map(float, q.split(","))
                back.append((-40 + (x - 190) / 620 * 40, 0 - (y - 30) / 460 * 40))
            want = [(-40, -40), (-18, -18), (0, comp_out(0, ratio))]
            if len(back) != 3 or any(abs(a - c_) > 0.02 or abs(b - d) > 0.02 for (a, b), (c_, d) in zip(back, want)):
                errs.append(f"the compressor drawing's {ratio}:1 corners {back} differ from the data {want}")
    for need in (">THRESHOLD −18 dB<", ">INPUT (dB)<", "3 dB over: at −15 dB.", "9 dB of gain reduction"):
        if need not in cb_:
            errs.append(f"the compressor drawing must print {need}")
    ch = chain_body(1560, "c check")[0]
    if svg_count(ch, "stage") != 8:
        errs.append("the signal chain drawing holds 8 boxes")
    for need in (">MICROPHONE<", ">AUDIO TRACK<", ">CHANNEL EQ<", ">BED SOURCE<", ">MUSIC BED<", ">MIX<", ">COMPRESSOR<", "SIDE CHAIN: the voice tells the bed when to duck"):
        if need not in ch:
            errs.append(f"the signal chain drawing must print {need}")
    # ---- public-domain texts: every year is 1930 or earlier, nothing from or about Dr. King as a source
    for a, t, y, note in PD_TEXTS:
        if not (y.isdigit() and 1700 < int(y) <= 1930):
            errs.append(f"public-domain text '{t}': the year {y} must be 1930 or earlier")
        if "king" in (a + t + note).lower():
            errs.append(f"public-domain list must not hold Dr. King ({t})")
    # ---- Logic wording: hedged, and only real features named
    for nm, txt in LOGIC_REF:
        if any(w in txt for w in ("key command", "Quick Swipe", "DeEsser", "Session Players", "Loudness Meter", "Auto Gain", "count-in", "analyzer", "flatten")) and "if your" not in txt.lower():
            errs.append(f"Logic reference '{nm}' must hedge a version-specific control with 'if your version' or 'if your ...'")
    joined = " ".join(t for _, t in LOGIC_REF)
    for w in ("Audio track", "Record Enable", "Cycle", "take folder", "Channel EQ", "high-pass", "Compressor", "Side Chain", "Session Player", "Apple Loops", "automation", "Mixer", "Bounce", "0 dBFS", "80 BPM", "4/4", "Loudness Meter", "DeEsser"):
        if w.lower() not in joined.lower():
            errs.append(f"the Logic quick reference must name {w}")
    for w in ("Ser" + "um", "Mas" + "sive", "Vit" + "al", "Di" + "va", "Omni" + "sphere", "Sylen" + "th", "Quick " + "Sampler", "Sam" + "pler", "Melo" + "dyne", "Auto-" + "Tune", "Flex " + "Pitch", "Vocal " + "Transformer"):
        if w in joined or w in " ".join(" ".join((s[2], s[3], s[4])) for s in SLIDES):
            errs.append(f"only features of Logic Pro are named: '{w}'")
    # ---- the worked example's clear plan
    for need in ("4/4 at 80 BPM", "240 ÷ 80 = 3 seconds", "4800 ÷ 80 = 60 seconds", "48 seconds", "84 words in five phrases", "125 words per minute", "84 × 60 ÷ 125 = 40.32 s", "1.5 s each", "52.32 s", "54 s",
                 "80 Hz", "−18 dB", "4:1", "−12 dB", "6 dB", "bars 19 and 20"):
        if need not in EX_STRONG:
            errs.append(f"the clear plan must say '{need}'")
    # ---- no forbidden themes in any text a buyer reads
    allt_raw = " ".join([THEME, THEME_NOTE, OVERVIEW, " ".join(GOALS), " ".join(f"{a} {b}" for a, b in VOCAB), " ".join(REQS), " ".join(STEPS), " ".join(TIPS), " ".join(CHECK),
                         " ".join(d for _, ds in RUBRIC for d in ds), TN_REINFORCES, " ".join(STRUGGLES), VAR_EASY, VAR_HARD, " ".join(f"{a} {b}" for a, b in RESOURCES), TN_NOTE,
                         " ".join(GRADING), " ".join(d["do"] for d in PACING), SONG_NOTE, VOICE_NOTE, " ".join(t for _, t in LOGIC_REF), EX_STRONG, EX_NOTE, " ".join(EX_QUESTIONS), EX_WEAK, " ".join(EX_PHRASES),
                         " ".join(f"{a} {b} {c} {d}" for a, b, c, d in PD_TEXTS), " ".join(CREDITS), " ".join(" ".join((s[2], s[3], s[4])) for s in SLIDES)])
    allt = allt_raw.lower()
    for m in re.finditer(r"King\b", allt_raw):
        before = allt_raw[max(0, m.start() - 14):m.start()]
        if not (before.endswith("Dr. ") or before.endswith("Luther ") or before.endswith("Dr. King’s ")):
            errs.append(f"'King' is named only as Dr. King or Martin Luther King Jr. Day: '...{before}King'")
    for m in re.finditer(r"King’s", allt_raw):
        if "speeches" not in allt_raw[m.end():m.end() + 40]:
            errs.append("Dr. King is mentioned only to say his speeches are protected by copyright and are not used")
    for w in ("dream", "marched", "i have a", "quote dr", "quoting dr"):
        if w in allt:
            errs.append(f"no words from or about a speech of Dr. King: '{w}'")
    if re.search(r"\bai\b|artificial intell|digital and ai|ai tools|generated by|handmade|hand-checked|classroom-tested", allt):
        errs.append("no AI-disclosure line and no 'handmade' claim in any text")
    for w in ("colour", "favour", "centre", "licence", "grey", "metre ", "organis", "recognis", "practise", "analyse", "whilst", "milli-second", "equalis", "normalis", "behaviour", "crotchet", "quaver",
              "initialis", "colourful", "neighbour"):
        if w in allt:
            errs.append(f"US spelling: '{w}'")
    for w in ("qa ", "inspector", "verified by", "--check", "gen.py"):
        if w in allt.replace("verified before", ""):
            errs.append(f"internal wording in buyer-facing text: '{w}'")
    for w in ("wikipedia", "imslp", "apple support", "national geographic", "history.com", "britannica"):
        if w in allt:
            errs.append(f"no source is named in this kit ({w})")
    # ---- slides: no truncated bullets, side lines or notes; page numbers in notes are pages that exist and fit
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
        if f"page {pg(need)}" not in SLIDES[key][4]:
            errs.append(f"slide {key + 1} notes must name page {pg(need)} ({need})")
    for i, s in enumerate(SLIDES, start=1):
        errs += step_ref_errors(" ".join((s[2], s[3], s[4])), f"slide {i}")
    if [s[0] for s in SLIDES] != [1] * 8 + [2] * 5 + [3] * 7 or SLIDES[3][1] != "days":
        errs.append("deck classes: slides 1-8 Class 1, 9-13 Class 2, 14-20 Class 3; slide 4 is the 'days' slide (it gets the Classes 1-3 badge)")
    if [d["slides"] for d in PACING] != [(1, 8), (9, 13), (14, 20)]:
        errs.append("pacing slide slots 1-8, 9-13, 14-20")
    # ---- the art: the pre-made hero, used whole and unchanged
    hp = os.path.join(HERE, "art", "hero.png")
    lib = os.path.join(os.path.dirname(HERE), "_art", "library", "microphone.png")
    if not os.path.exists(hp):
        errs.append("art/hero.png is missing")
    else:
        from PIL import Image
        im = Image.open(hp)
        if im.size != (1400, 1400):
            errs.append("art/hero.png must be the pre-made 1400 x 1400 file")
        if os.path.exists(lib) and open(lib, "rb").read() != open(hp, "rb").read():
            errs.append("art/hero.png must be the library's microphone.png, unchanged")
        x0, y0, x1, y1 = alpha_bbox(hp)
        if min(x0 - HX, y0 - HY, HX + HW - 1 - x1, HY + HH - 1 - y1) < 40 or (HX, HY, HW, HH) != (-40, -40, 1480, 1480):
            errs.append(f"hero art {x0, y0, x1, y1} is closer than 40 units to the viewBox {HX, HY, HX + HW, HY + HH}")
    usage = open(os.path.join(os.path.dirname(HERE), "_art", "USAGE.md"), encoding="utf8").read()
    if not re.search(r"\| 114 \| hero\.png \(microphone\)", usage):
        errs.append("tpt/_art/USAGE.md must log the hero: '| 114 | hero.png (microphone)'")
    if "--check" in sys.argv:
        errs += drawing_edge_errors() + footer_gap_errors()
    return errs


COUNT_WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "twelve": 12, "sixteen": 16}


def count_claim_errors(texts):
    """Every stated number of bars, phrases, sections or takes equals the data."""
    errs = []
    allowed_bars = {1, 2, 3, 4, 6, 8, 12, 15, 16, 18, 20}
    for label, t in texts:
        for m in re.finditer(r"(?<![\d.–])\b(\d+) bars\b", t):
            if int(m.group(1)) not in allowed_bars:
                errs.append(f"{label}: '{m.group(0)}' is not a bar count from the plan")
        for m in re.finditer(r"\b(\d+) phrases\b", t):
            if int(m.group(1)) != 5:
                errs.append(f"{label}: '{m.group(0)}' but the example has 5 phrases")
        for m in re.finditer(r"\b(\d+) sections\b", t):
            if int(m.group(1)) != 3:
                errs.append(f"{label}: '{m.group(0)}' but there are 3 sections")
        for m in re.finditer(r"\b(\d+) public-domain texts\b|\b(Nine|nine) public-domain texts\b", t):
            if m.group(1) and int(m.group(1)) != 9:
                errs.append(f"{label}: '{m.group(0)}' but the list has 9 texts")
    return errs


C1_BANNED = r"\bduck\w*|\bside chain\b|\bcompressor\b|\bbounce\b|\bloudness\b|\bhigh-pass\b|\bmix(ing)?\b(?! to)"
C2_BANNED = r"\bduck\w*|\bside chain\b|\bbounce\b|\bloudness\b"


def class_step_errors():
    """A deck slide badged Class 2 does not teach ducking, the final mix or the bounce (Class 3), and a Class 1 slide does not teach EQ, the compressor, ducking or the bounce (Classes 2 and 3).
    Title, listen and 'days' slides and slide 3 may preview the whole project; the signal-chain slide (7) shows the whole chain on purpose."""
    errs = []
    for i, s in enumerate(SLIDES, start=1):
        shown = " ".join((s[2], s[3] if s[1] != "pic" else ""))
        if s[0] == 2 and re.search(C2_BANNED, shown, re.I):
            errs.append(f"deck slide {i} is badged Class 2 but names ducking, mix or bounce content, which the pacing page assigns to Class 3")
        if s[0] == 1 and re.search(C1_BANNED, shown, re.I) and s[1] not in ("title", "days", "listen") and i not in (3, 7):
            errs.append(f"deck slide {i} is badged Class 1 but teaches Class 2 or 3 content")
    return errs


def verify_outputs(flat, stext, notes):
    errs = []
    alldeck = " ".join(stext + notes)
    txt = " ".join(flat)
    if "No audio" not in notes[0]:
        errs.append("deck slide 1 notes must say 'No audio'")
    for need in ("No audio, recordings, lyrics, notation, presets", "invented plan on paper", "public domain", "1930 or earlier", "Dr. King", "protected by copyright", "high-pass", "compressor", "side chain", "ducking",
                 "80 BPM", "240 ÷ BPM", "4800 ÷ BPM", "125 words per minute", "60 seconds", "48 s", "if your version", "0 dBFS", "10^(dB ÷ 20)", "starting points", "any voice", "Martin Luther King Jr. Day"):
        if need.lower() not in txt.lower().replace("- ", "-"):
            errs.append(f"PDF must say: '{need}'")
    if "What changed" in txt or "Kept as I wrote it" in txt or "my project menu" in txt or "my Digital Music Production" in txt:
        errs.append("ORIGINAL kit: no wording about changes to an owner's sheet")
    if GRADES_TEXT != "9–12" or "Grades 9–12" not in txt:
        errs.append("PDF: 'Grades 9–12'")
    for w in ("colour", "favour", "centre", "licence", "grey", "metre", "organis", "recognis", "practise", "analyse", "whilst", "milli-second", "colourful", "equalis", "crotchet", "initialis"):
        if w in txt.lower().replace("greyscale", ""):
            errs.append(f"US spelling: '{w}' in the PDF")
    if re.search(r"\b(QA|inspector|gen\.py|--check)\b", txt + " " + alldeck):
        errs.append("internal QA wording in buyer-facing text")
    if re.search(r"\bAI\b|artificial intelligence|AI tools|AI-generated", txt + " " + alldeck):
        errs.append("no AI-disclosure line or AI wording anywhere")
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

    def need_all(rtxt, label, needs):
        for need in needs:
            if need.lower() not in rtxt.lower():
                errs.append(f"{label} must say '{need}'")
    # ---- the text page
    rt = raw("text")
    for a, t, y, note in PD_TEXTS:
        if f"{a} {t} {y} {note}" not in rt:
            errs.append(f"text page: public-domain row '{a} {t} {y}' is not printed")
    need_all(rt, "text page", ("Step 1: choose your words", "Path A · your own words", "Path B · a public-domain text", "1930 or earlier", "Not allowed", "protected by copyright", "Nine public-domain texts to start from",
                               "Library of Congress", "National Archives", "Project Gutenberg", "My words", "Word count", "not reproduced here"))
    # ---- the pace page prints every number
    rp = raw("pace")
    for bpm in TEMPOS:
        row = f"{bpm} " + " ".join(WANT_TEMPO[bpm])
        if row not in rp:
            errs.append(f"pace page: timing row '{row}' is not printed")
    for w, row in WANT_WPM.items():
        r_ = f"{w} " + " ".join(row)
        if r_ not in rp:
            errs.append(f"pace page: speaking-speed row '{r_}' is not printed")
    for (lbl, _), want in zip(NOTE_VALUES, WANT_NOTE_S):
        if f"{lbl} {want}" not in rp:
            errs.append(f"pace page: pause row '{lbl} {want}' is not printed")
    need_all(rp, "pace page", ("Step 2: time your words", "Seconds per beat = 60 ÷ BPM", "Seconds per bar = 4 × 60 ÷ BPM = 240 ÷ BPM", "Seconds for 20 bars = 20 × 240 ÷ BPM = 4800 ÷ BPM", "16 voice bars = 3840 ÷ BPM",
                               "Seconds to say your words = words × 60 ÷ words per minute", "Words per minute = words × 60 ÷ seconds", "5 rounds up", "from 6 s (after 2 bars) to 54 s: 48 s",
                               "Answers: 1. 45 s (90 × 60 ÷ 120). 2. 150 words per minute (150 × 60 ÷ 60). 3. 15 bars (45 ÷ 3). 4. 9 s (6 × 1.5)", "My plan", "It fits the 48 s window"))
    # ---- the record page
    rr = raw("record")
    for db, want in WANT_DB.items():
        lbl = "0" if db == 0 else str(db).replace("-", "−")
        if f"{lbl} dB {want}" not in rr:
            errs.append(f"record page: decibel row '{lbl} dB {want}' is not printed")
    need_all(rr, "record page", ("Step 3: record the voice", "Amplitude = 10^(dB ÷ 20)", "Every 6 dB is about half or double", "15 cm (6 in)", "never 0 dBFS", "Before you record", "My recording log",
                                 "MICROPHONE", "AUDIO TRACK", "CHANNEL EQ", "COMPRESSOR", "BED SOURCE", "MUSIC BED", "SIDE CHAIN: the voice tells the bed when to duck", "MIX"))
    # ---- the voice page
    rv = raw("voicefx")
    for f_, (r_, w_) in WANT_HP.items():
        if f"{f_} Hz {r_} × cutoff {w_} dB" not in rv:
            errs.append(f"voice page: high-pass row '{f_} Hz {r_} × cutoff {w_} dB' is not printed")
    need_all(rv, "EQ page", ("Step 4: clean up the voice", "Level = −10 × log10(1 + (80 ÷ f)^4) dB", "12 dB per octave", "about 85 to 255 Hz", "VOICE BODY", "PRESENCE", "SIBILANCE", "80 Hz HIGH-PASS", "TURNED DOWN", "My EQ settings",
                             "Octaves from f1 to f2 = log2(f2 ÷ f1)", "Answers: 1. 2 octaves (80, 160, 320). 2. 1 octave. 3. 1 octave. 4. 2 octaves (log2 4 = 2)"))
    rc = raw("comp")
    for x, v in WANT_COMP.items():
        row = " ".join(str(c).replace("-", "−") for c in (x, *v))
        if row not in rc:
            errs.append(f"compressor page: row '{row}' is not printed")
    need_all(rc, "compressor page", ("Step 4, continued: compress the voice", "gain reduction = input − output", "output = threshold + (input − threshold) ÷ ratio", "THRESHOLD −18 dB", "My compressor settings", "Makeup gain",
                                     "Answers: 1. −16 dB. 2. 8 dB. 3. −12 dB. 4. 4:1 (12 ÷ 3 = 4)", "+9 dB of makeup gain puts the peak back at −6 dB", "Gray line: 2:1"))
    # ---- the music bed page
    rb = raw("bed")
    for ln, a, b in LANES:
        if ln == "BED LEVEL":
            continue
        row = f"{ln.title()} {a}–{b} {b - a + 1} {fmt((a - 1) * bar_len(BPM))} to {fmt(b * bar_len(BPM))}"
        if row not in rb:
            errs.append(f"music bed page: lane row '{row}' is not printed")
    need_all(rb, "music bed page", ("Step 5: build the music bed", "20 bars last 60 seconds", "INTRO", "VOICE · 6 s TO 54 s", "OUTRO", "FADE OUT", "Start of bar b = (b − 1) × 3 s", "it starts at (3 − 1) × 3 = 6 s and ends at 18 × 3 = 54 s",
                                    "My 20 bars", "−18 dB under the voice", "5 voice phrases" if False else "five phrases"))
    # ---- the ducking page
    rd = raw("duck")
    for row in ("Voice −6 dB 0.501", "Bed on its own (intro, outro) −12 dB 0.251", "Bed under the voice −18 dB 0.126", "Master, all together below −1 dBFS below 0.891", "Quarter note (1 beat) 750 ms", "Eighth note 375 ms", "Sixteenth note 187.5 ms"):
        if row not in rd:
            errs.append(f"ducking page: row '{row}' is not printed")
    need_all(rd, "ducking page", ("Step 6: duck, mix and bounce", "Way 1 · side chain", "Way 2 · volume automation", "Side Chain menu", "0.126 ÷ 0.251 = 0.5 (rounded)", "10^(12 ÷ 20) is about 4 times", "300 ÷ 750 = 0.4 of a beat",
                                  "about 6 dB", "listening test", "Bounce", "−1 dB", "Loudness Meter", "starting points"))
    # ---- the worked example prints its numbers
    rx = raw("example") + " " + raw("example2")
    for row in WANT_EX_ROWS:
        if row not in rx:
            errs.append(f"worked example: timeline row '{row}' is not printed")
    for t in (70, 80, 90):
        row = f"{t} {dec(bar_len(t), 3)} {dec(piece_len(t), 3)} {dec(window_len(t), 3)} {words_fit(t)}"
        if row not in rx:
            errs.append(f"worked example: timing row '{row}' is not printed")
    for p_ in EX_PHRASES:
        if p_ not in rx:
            errs.append("worked example: the five phrases are printed whole")
            break
    need_all(rx, "worked example", ("240 ÷ 80 = 3 seconds", "4800 ÷ 80 = 60 seconds", "84 words take 40.32 s", "60 ÷ 125 = 0.48 s", "four pauses = 6 s", "ends at 52.32 s, 1.68 s before the window closes at 54 s",
                                    "High-pass cutoff 80 Hz, 12 dB per octave", "Compressor Threshold −18 dB, ratio 4:1", "9 dB (−6 dB in, −15 dB out)", "Makeup gain +9 dB, so the peaks return to −6 dB",
                                    "release 300 ms", "Fade-out Bars 19–20, 54 s to 60 s", "At 6 seconds the voice enters and the bed drops 6 dB", "At 54 seconds the fade-out begins", "a song someone else made"))
    up = open(os.path.join(HERE, "UPLOAD.md"), encoding="utf8").read()
    errs += step_ref_errors(up, "UPLOAD.md")
    errs += count_claim_errors([("UPLOAD.md", up)])
    if "Grades 9-12" not in up or "`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade`" not in up:
        errs.append("UPLOAD.md: grades 9-12 in the description and section 3")
    if "no audio" not in up.lower() or "Open questions" not in up or "Numbers checked" not in up:
        errs.append("UPLOAD.md: must say no audio is included, record the numbers checked and the open questions")
    if re.search(r"\bAI\b", up) or "AI tools" in up:
        errs.append("UPLOAD.md: no AI-disclosure line")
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
    # deck: no truncated bullet reaches the slides; every class badge is true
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
    return ("beat = 60 / BPM, bar = 240 / BPM, 20 bars = 4800 / BPM and the 16-bar voice window = 3840 / BPM recomputed exactly (fractions), by an independent float method and against hand-typed expectations at five tempos "
            "(60 s and a 48 s window at 80 BPM, 6 s to 54 s); the words that fit at 125 words per minute at five tempos and the seconds, bars and words at five speaking speeds (hand-typed); "
            "the worked example's text counted in code (five phrases of 17, 17, 17, 16 and 17 words = 84), its timeline (6.00 to 52.32 s, pauses of 2 beats = 1.5 s) and the drawn phrase blocks recomputed from it; "
            "decibels to amplitude 10^(dB / 20) at six levels and back; the 80 Hz high-pass at five frequencies (-24.10, -12.30, -3.01, -0.26, -0.02 dB) and the EQ drawing's curve mapped back to the data; "
            "the compressor at -18 dB, 4:1 and 2:1, at five input levels (output and gain reduction, hand-typed) and the drawing's corners mapped back; the levels (bed -12 dB, -18 dB under the voice = half the amplitude, voice -6 dB, master below -1 dBFS) "
            "and the release time against a beat; the 20-bar map (3 sections, 10 keys blocks, 18 drum bars, 5 voice phrases, 1 level line, bars numbered 1-20); every public-domain text is dated 1930 or earlier and Dr. King is named only as the day's honoree and in the "
            "note that his speeches are copyrighted; every 'Step N' agrees with the project sheet on pages, slides, notes and UPLOAD.md; page references are computed from the plan; class badges agree with the pacing page; every drawing renders alone on a transparent ground "
            "with no ink at its edges; the hero is the library's microphone art, unchanged and whole inside its viewBox; footer gap and dark-box padding on pages and slides; edges of cover.png and previews clear; no audio, lyrics, notation, existing recordings, speeches or student work; "
            "only features of Logic Pro are named and version-specific controls are hedged; no AI wording; grades 9-12; tags and subjects are not headings; no 'what changed' page (ORIGINAL); outputs newer than gen.py.")


# ================================================================ UPLOAD.md, written by gen.py so every number matches the build
def write_upload():
    np_, ns = len(PLAN), len(SLIDES)
    n_teacher = (PLAN.index("example2") + 1) - 1
    n_student = (PLAN.index("reflect") + 1) - (PLAN.index("text") + 1) + 1
    assert 2 + n_teacher + n_student == np_, "page-count list must total the PDF"
    nt = len(LISTING_TITLE)
    desc = (f"{DESC_START} students record their own spoken word over a music bed in Logic Pro. They choose about 100 words, either their own words or a public domain text first published in 1930 or earlier (nine are suggested, "
            f"each with its year), time them, record several takes and comp the best phrases together. They then clean the voice with a high-pass filter and a compressor, build a simple bed from Session Players or Apple Loops, "
            f"and use ducking, a side chain on a compressor or volume automation, so the music steps down under the voice and every word can be heard. Perfect for Martin Luther King Jr. Day or any time you want students to use their voices: "
            f"the project uses no speech by Dr. King, because his speeches are protected by copyright, and nobody has to share anything personal.\n\n"
            f"Every setting is backed by a number the student works out and a table checks: one bar at 80 BPM = 240 ÷ 80 = 3 seconds, 20 bars = 60 seconds, the 16-bar voice window = 48 seconds, 100 words at 125 words per minute = 48 seconds, "
            f"decibels to amplitude, a high-pass at 80 Hz (12 dB per octave), a compressor with a threshold of −18 dB and a ratio of 4:1 (a −6 dB peak comes out at −15 dB), and a bed ducked 6 dB, from −12 dB to −18 dB, which is half the amplitude. "
            f"The finished piece is 20 bars at 80 BPM: two bars of bed, 16 bars of voice over bed and two bars fading out. "
            f"Voices of Change takes {CLASSES} class periods (the pacing guide also shows two and four) and is an original Hudson Beat project; "
            f"the steps are written for Logic Pro, while the ideas (recording, EQ, compression, ducking, mixing) carry over to GarageBand and other music software.\n\n"
            f"WHAT'S INCLUDED (ZIP: {np_}-page PDF = 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page, plus {ns}-slide intro deck as .pptx and PDF)\n"
            f"• Teacher pages: how to use, project overview, setup, a {CLASSES}-class pacing guide with the deck slides for each class, "
            f"two pages of teacher notes (struggles, variations, resources, grading), a Logic quick reference and a worked example (an invented plan with 84 words in five phrases, the timeline, the settings and the 20 bars) ({n_teacher} pages)\n"
            f"• Student pages: a text page (own words or public domain, the rules and nine texts with their years), a pace page (a beat, a bar, 20 bars, the voice window and the words that fit at five tempos; seconds, bars and words at five speaking speeds), "
            f"a record page (the signal chain, a decibel table, a recording checklist and log), two voice pages (EQ with a high-pass curve; the compressor with its curve and tables), a music bed page (a 20-bar map), "
            f"a ducking page (side chain and volume automation, a level plan, mix, listening-test and bounce checklists), "
            f"the 3-page project sheet (overview, goals, vocabulary, requirements, steps, tips, submission checklist), "
            f"the /{RUBRIC_TOTAL} rubric, a vocabulary page (spoken word, public domain, words per minute, comping, high-pass filter, compressor, ducking, decibel), a feedback planner and a reflection page ({n_student} pages)\n"
            f"• Teacher-presented intro deck, {ns} slides with speaker notes on every slide: a think-and-share hook, what the project is, choosing words, the pace math, the signal chain, recording, comping, EQ, the compressor, "
            f"the music bed, the 20-bar map, ducking, the mix, what to turn in and the rubric\n\n"
            f"THE THREE CLASS PERIODS\n"
            f"• Class 1: hook; choose the words; the pace math; set the tempo to 80 BPM; the signal chain; record the voice\n"
            f"• Class 2: comp the takes; EQ and compressor on the voice; build the music bed\n"
            f"• Class 3: duck the bed, mix, bounce, present and reflect\n\n"
            f"WHAT STUDENTS LEARN\n"
            f"• Voice: choosing and timing words, recording clean takes and comping them\n"
            f"• Numbers: beats, bars and seconds; words per minute; decibels and amplitude; hertz and octaves; ratios\n"
            f"• Mixing: EQ, compression, a music bed that leaves room, ducking and a fade-out\n"
            f"• Responsible use of words: own words or public domain, with the author, title and year named\n\n"
            f"GOOD TO KNOW\n"
            f"• There is no audio in this resource, no lyrics, no notation, no presets and no student work, and no speech is reproduced. Students make every sound themselves\n"
            f"• Requires Logic Pro on a Mac and a microphone at one or more recording stations; nobody has to read notation. Where a control may differ between versions, the pages say \"if your version has it\" and describe controls generically\n"
            f"• Rubric: 5 categories scored 1-5, /{RUBRIC_TOTAL}; the final grade is the average of the student's and the teacher's score\n"
            f"• Grades 9-12; music technology or music production classes\n"
            f"• The deck uses the free Oswald and Source Sans 3 fonts (built into Google Slides); install them for PowerPoint or Keynote, or present "
            f"the PDF copy, which shows the intended look\n"
            f"• Every student page prints well in black and white\n\n"
            f"Logic Pro is a product of Apple Inc., named only to describe compatibility. This resource is not affiliated with Apple, and it is not affiliated with any organization or estate connected with Dr. King.\n\n"
            f"Part of the Hudson Beat Logic Pro project series\n"
            f"Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this\n"
            f"Follow the Hudson Beat store for new music resources every week")
    md = f"""# UPLOAD: Voices of Change, original Logic Pro project (TpT 114)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`. This file is written by `gen.py`; edit the text there.

**Files to attach**
- Resource (digital download): `{SLUG}.zip`. It holds three files in a folder "{ZIP_DIR}":
  - `{SLUG}.pdf`: the teacher and student resource, {np_} pages, US Letter portrait.
  - `{SLUG}-intro-deck.pptx`: the teacher-presented intro deck, {ns} slides (16:9), speaker notes and a Class badge on every slide (the three-classes slide carries "Classes 1-3").
  - `{SLUG}-intro-deck.pdf`: a PDF copy of the deck, {ns} pages.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages.

TpT takes one product file, so the PDF, the .pptx and the deck PDF go up together as the ZIP (`files.product` in tpt.json; `zip_contents` lists what is inside). **No audio, video, lyrics, notation, recordings, speeches, presets, screenshots, student work or Logic sessions are in the ZIP.**

**Page count, adding up to the PDF:** 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page = {np_} pages; plus {ns} slides = {np_ + ns} for TpT's "Number of pages or slides".

## 1. Title

```
{LISTING_TITLE}
```
({nt} characters; the limit is 80.) The title leaves out Martin Luther King, MLK, winter and other holiday words because TpT's Seasonal Titles notice blocked a holiday-named title once (see 027); the plain search phrases are "Spoken Word", "Voice" and "Ducking". The occasion stays in the tags, the description and the deck. "Logic Pro" is in the first 30 characters.

## 2. Description

```
{desc}
```

## 3. Grades

9th, 10th, 11th, 12th (`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade` in tpt.json), as tpt/METADATA-GUIDE.md prescribes for every music-production item.

## 4. Subjects and tags

- Subjects in tpt.json: {"; ".join(SUBJECTS)} (all are in `tpt/SUBJECT-OPTIONS.json` and none is a heading)
- Tags in tpt.json: {", ".join(TAGS)} (six exact entries of `tpt/TAG-OPTIONS.json`, checked with `tools/tpt-validate.py`; the limit is 6). "Holiday" and "Seasonal" are headings and are not used; "Martin Luther King Day" and "Winter" are real entries.
- Formats: PDF (add PowerPoint or ZIP if TpT offers it)
- Answer key: left out of tpt.json (there is none; the worked example is a model)

## 5. Resource type

- Projects
- Unit Plans
- PowerPoint Presentations

## 6. Standards (optional)

National Core Arts Standards, Music (Music Technology, high school): MU:Cr2.1, MU:Cr3.1, MU:Pr6.1, MU:Re7.2. Tag only if it matches how the teacher uses it.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. The price the queue set, at the low end of the $8-12 holiday Logic kit range, for a kit with {np_} pages + {ns} slides, a text page, a pace page, record, voice, music bed and ducking pages, a worked example and a 20-bar map. List in early January for Martin Luther King Jr. Day (the third Monday in January).

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the {CLASSES}-class pacing guide, the pace page, the voice page and the ducking page. "Number of pages or slides" is {np_ + ns} ({np_} pages + {ns} slides).

## 9. Before you click publish

- [ ] **Needs QA approval first.** This is a new kit (not yet on TpT); the Manager releases it only after a QA `**Verdict: APPROVED**`. Season rule: a January kit (Martin Luther King Jr. Day, the third Monday in January); list it in the 2-8 week window before the day, in early January.
- [ ] Cover and previews show "HUDSON BEAT" in type; PDF footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] No school name, logo, student names or work, audio, video, lyrics, recording name or Logic session anywhere (`gen.py --check` scans every output and every file in this folder).
- [ ] **No copyrighted speech.** The kit never quotes Dr. King or any speech. Dr. King is named only as the honoree of the day and in the note that his speeches are protected by copyright. Students use their own words or a public-domain text first published in 1930 or earlier; the nine suggested texts are listed with their first-publication years on the text page and in QA.md, and none is reproduced.
- [ ] **Art.** The cover, the deck and the PDF cover use the pre-made microphone art from `tpt/_art/library/microphone.png` (`art/hero.png`, used whole and unchanged; logged in `tpt/_art/USAGE.md`). The other drawings are made in code (frequency and level curves, a signal chain and a 20-bar map): no people or animals. Needs no new art.
- [ ] **Numbers checked (all recomputed in `gen.py --check`).** Beat = 60 / BPM, bar = 240 / BPM, 20 bars = 4800 / BPM: at 80 BPM 0.75 s, 3 s and 60 s, the 16-bar voice window 48 s from 6 s to 54 s. 100 words at 125 words per minute = 48 s. The example's text is counted in code: 84 words in five phrases (17, 17, 17, 16, 17) = 40.32 s plus four pauses of 1.5 s, ending at 52.32 s. Amplitude = 10^(dB/20): 0.501 at −6 dB, 0.251 at −12 dB, 0.126 at −18 dB. The 80 Hz high-pass: −24.10, −12.30, −3.01, −0.26, −0.02 dB at 20, 40, 80, 160 and 320 Hz. Compressor, threshold −18 dB: a −6 dB peak is −15 dB out at 4:1 (9 dB gain reduction) and −12 dB at 2:1. Ducking 6 dB: −12 dB to −18 dB, half the amplitude.
- [ ] **Original project.** Built with `ORIGINAL = True` in `tpt/_dmp2_common/dmp2.py` (like 031 to 105): no "what changed" page and no disclosure line. The reflection page is the shared Reflection element, scored in the rubric's "Plan & Reflection" row. `dmp2.py` is unchanged.
- [ ] **Logic Pro names to confirm on a Mac with a current Logic.** The Audio track, Record Enable and level meter; Cycle recording, take folders and Quick Swipe Comping (hedged); Command-T for Split at Playhead; Channel EQ's lowest band as a high-pass filter and its analyzer (hedged); Compressor with its Threshold, Ratio, gain reduction meter, Auto Gain and Side Chain menu; DeEsser 2 (hedged); Session Players and the Loop Browser with Apple Loops (hedged); the automation view (A key, hedged); Loudness Meter (hedged); File > Bounce > Project or Section (Command-B). No menu path is given where unsure.
- [ ] **Open questions for the owner:** (1) **Texts.** The nine public-domain texts and their years were written from general knowledge and not checked against a source on this machine; QA or a Mac with a browser should confirm each year (QA.md lists them). Say if you want any dropped. (2) **Title.** The title has no Martin Luther King or holiday word, per the seasonal-title rule; the tag "Martin Luther King Day" carries the season. (3) **Price.** $8.00, as queued. (4) **Wording.** The kit says Dr. King's speeches are protected by copyright and are not used; say if you would rather the kit did not name him at all. (5) **Recording.** The kit needs a microphone at one or more stations; the setup page says so.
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
        f'<div style="position:absolute;left:44px;right:44px;top:556px;height:362px;background:{ACCENT};border-radius:18px"></div>'
        # the hero art, whole, overlapping the block's top edge
        f'<div style="position:absolute;left:46px;top:40px;width:540px">{D.body_svg(hero_body())}</div>'
        # a real page, slightly rotated, overlapping a corner of the hero
        f'<div class="shot" style="position:absolute;left:520px;top:112px;width:300px;transform:rotate(5deg);box-shadow:5px 5px 0 rgba(0,0,0,.35)"><img src="pace.png"></div>'
        # two callout ribbons
        f'<div class="rib" style="right:52px;top:408px;font-size:30px;transform:rotate(-3deg)">{len(SLIDES)}-slide deck included</div>'
        f'<div class="rib" style="right:52px;top:460px;font-size:30px;background:{ACCENT};border:3px solid #000;transform:rotate(-3deg)">{CLASSES} class periods</div>'
        # the title block, white on the colour block
        f'<div style="position:absolute;left:44px;right:44px;top:568px;text-align:center;color:#fff">'
        f'<div class="hd" style="font-size:{s["a"]}px">{COVER_A}</div>'
        + "".join(f'<div class="hd" style="font-size:{s["b"]}px;margin-top:2px">{escape(x)}</div>' for x in SQ_B_LINES) +
        f'<div style="font-family:Oswald;font-weight:500;letter-spacing:.2em;font-size:19px;margin-top:14px;text-transform:uppercase">Hudson Beat <span style="opacity:.7">·</span> Logic Pro project series</div></div>')
    return _sq2(inner, band)


def _shot(src, style, wm=60):
    return f'<div class="shot" style="position:absolute;{style}"><img src="{src}"><div class="swm" style="font-size:{wm}px">PREVIEW</div></div>'


def preview2_1(img):
    """Thumbnail 2: the real pacing page at full size and a callout about the count."""
    inner = (f'<div style="position:absolute;left:0;right:0;top:64px;text-align:center">{D.sq_head(1)}</div>'
             + _shot("pacing.png", "left:56px;top:210px;width:500px;transform:rotate(-2deg)", 80) +
             f'<div style="position:absolute;left:600px;top:236px;width:344px;background:{ACCENT};border:3px solid #000;border-radius:14px;color:#fff;text-align:center;padding:16px 0 20px">'
             f'<div class="hd" style="font-size:80px">{len(PLAN)} pages</div><div class="hd" style="font-size:50px;margin-top:4px">+ {len(SLIDES)} slides</div>'
             f'<div class="sub" style="font-size:30px;margin-top:8px">{CLASSES} class periods</div></div>'
             f'<div style="position:absolute;left:600px;top:560px;width:350px;font-family:Oswald;font-weight:500;text-transform:uppercase;font-size:27px;line-height:1.2;letter-spacing:.03em">'
             + "".join(f'<div style="margin-bottom:16px;display:flex;gap:12px"><span style="color:{ACCENT}">■</span><span>{t}</span></div>' for t in
                       ("Pacing guide, slide by slide", "Worked example", f"/{RUBRIC_TOTAL} rubric and feedback planner", "Vocabulary and reflection")) + '</div>')
    return _sq2(inner, SQ_BANDS[1])


def preview2_2(slides):
    """Thumbnail 3: how it works, three numbered steps with a page crop each."""
    steps = [("1", "Choose and time your words", "pace.png", "Own words or public domain: seconds, bars and words per minute"),
             ("2", "Record and clean the voice", "voicefx.png", "Takes, a high-pass filter and a compressor, with the numbers"),
             ("3", "Duck the bed and mix", "bed.png", "A 20-bar map: the music steps down under the voice")]
    cols = ""
    for i, (n, t, img, cap) in enumerate(steps):
        x = 36 + i * 322
        cols += (f'<div style="position:absolute;left:{x}px;top:262px;width:296px">'
                 f'<div style="display:flex;gap:12px;align-items:center;height:84px"><div class="stepn">{n}</div><div class="hd" style="font-size:27px;text-align:left;white-space:normal;line-height:1.02">{t}</div></div>'
                 f'<div class="shot" style="margin-top:20px;margin-right:10px"><img src="{img}"><div class="swm" style="font-size:40px">PREVIEW</div></div>'
                 f'<div class="sub" style="font-size:25px;margin-top:26px;line-height:1.15;white-space:normal;font-weight:400">{cap}</div></div>')
    inner = f'<div style="position:absolute;left:0;right:0;top:64px;text-align:center">{D.sq_head(2)}</div>' + cols
    return _sq2(inner, SQ_BANDS[2])


def preview2_3(imgs):
    """Thumbnail 4: what is included, with the teacher notes, the worked example, the rubric and a deck slide."""
    items = ("Teacher notes and pacing", "Worked example, 2 pages", "Nine public-domain texts, with years", f"/{RUBRIC_TOTAL} rubric", f"{len(SLIDES)}-slide intro deck, .pptx + PDF", "No audio files")
    lst = "".join(f'<div style="margin-bottom:22px;display:flex;gap:12px"><span style="color:{ACCENT}">■</span><span>{t}</span></div>' for t in items)
    inner = (f'<div style="position:absolute;left:0;right:0;top:64px;text-align:center">{D.sq_head(3)}</div>'
             f'<div style="position:absolute;left:48px;top:236px;width:360px;font-family:Oswald;font-weight:500;text-transform:uppercase;font-size:27px;line-height:1.15;letter-spacing:.03em">{lst}</div>'
             + _shot("tn1.png", "left:432px;top:216px;width:240px;transform:rotate(-3deg)", 44)
             + _shot("example.png", "left:560px;top:230px;width:240px;z-index:2", 44)
             + _shot("rubric.png", "left:692px;top:216px;width:240px;transform:rotate(3deg);z-index:3", 44)
             + _shot("slide14.png", "left:520px;top:620px;width:410px;z-index:4", 52))
    return _sq2(inner, SQ_BANDS[3])


D.cover_square, D.preview_square_1, D.preview_square_2, D.preview_square_3 = cover2, preview2_1, preview2_2, preview2_3


if __name__ == "__main__":
    if "--check" not in sys.argv:
        write_upload()
        D.deck_art = deck_art_transparent
    D.main(sys.modules[__name__])
