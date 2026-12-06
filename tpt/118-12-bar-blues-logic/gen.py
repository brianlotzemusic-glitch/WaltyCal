#!/usr/bin/env python3
"""Logic Pro project kit: 12-Bar Blues, a Black History Month genre study (TpT 118): the teacher resource, the intro deck and the listing files.

    python3 gen.py            build everything into this folder (also writes UPLOAD.md)
    python3 gen.py --lowres   same, but square images at scale 1 and small page shots (self-check only; --check rejects it)
    python3 gen.py --check    verify content and layout: the 12-bar form (I I I I / IV IV I I / V IV I I: 8 + 3 + 1 bars), the chords in A and E (root, major third, fifth, minor seventh, spelled and
                              hand-typed), the timing table (beat, bar, 12-bar chorus, 36 bars at five tempos), the shuffle table (straight and swung eighths in seconds), every melody note (inside the A blues scale,
                              inside its call or response window, no overlaps, each response ends on A), the note lists recomputed from the data, the boogie bass pattern, the piano-roll drawings recounted
                              from the data, the arrangement map (3 choruses, 9 calls, 9 responses), the facts table (every fact with a source), 'Step N' references, class badges, page references computed
                              from the plan, drawings rendered alone on a transparent ground (no ink within 4 px of the edge), the hero art, files, fonts, fit and overlap, dead space, footer gap, black-box
                              padding, cover and preview edges, banned strings, tpt.json and UPLOAD.md

An ORIGINAL Hudson Beat project (dmp2.ORIGINAL = True, like 063 to 114). Students build a 12-bar blues in A at 90 BPM in Logic Pro: the chords in a Chord Track, a shuffle groove (Drummer or Step Sequencer, swing, triplet
grid), a bass part, and a lead with a call and a response written in the Piano Roll from original charts that use only the A blues scale. They write a second chorus of their own and bounce three choruses (36 bars, 96 seconds).
No audio ships. No existing song is reproduced: the only titles named are facts in the genre study (St. Louis Blues, 1914, is in the public domain), and no lyric is used. The hero is the pre-made vinyl-and-headphones art
(art/hero.png, from tpt/_art/next). The shared builder is ../_dmp2_common/dmp2.py (untouched).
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
SLUG = "12-bar-blues-logic-project"
TITLE = "12-Bar Blues"
ACCENT = "#2F7FB8"          # this product's single accent: icy blue, a shade deeper than the hero art's blue so small labels read
ACC_LIGHT = "#DCEBF6"
PRICE = "9.00"
CLASSES = 3
GRADES_TEXT = "9–12"
GRADE_SLUGS = ["9th-grade", "10th-grade", "11th-grade", "12th-grade"]
TAGS = ["Black History Month", "Winter", "Project-based Learning", "Projects", "Career and Technical Education", "Activities"]     # exact entries of tpt/TAG-OPTIONS.json, none a heading
SUBJECTS = ["Music", "Music Composition", "Computer Science - Technology"]     # all in SUBJECT-OPTIONS.json, none a heading
ANSWER_KEY = None
LISTING_TITLE = "Logic Pro 12-Bar Blues Project | Form, Shuffle Feel, Call and Response | Gr 9-12"
DESC_START = "12-bar blues project for high school music technology:"
DESC_MUST = ["12-bar blues", "shuffle", "call and response", "dominant 7th", "A7", "D7", "E7", "blues scale", "Piano Roll", "90 BPM", "36 bars", "96 seconds", "Black History Month", "no audio"]
ZIP_DIR = "12-Bar Blues in Logic Pro - Hudson Beat"
ZIP_DATE = (2026, 12, 6, 12, 0, 0)
TYPE = "Original Project"
PROJ_LINE = "Music Technology | <i>A 12-bar blues in A at 90 BPM: form, shuffle feel, call and response</i> | 3 class periods"
DECK_STRAP = "A genre study in Logic Pro"
REFLECT_ROW = "Study &amp; Reflection"
# split so this file never contains them (the --check scan reads every file in this folder)
BANNED_EXTRA = ["Rud" + "olph", "Fro" + "sty", "Gri" + "nch", "Santa Claus " + "Is", "Jingle Bell " + "Rock", "Feliz " + "Navidad",
                "Mari" + "ah Carey", "Spoti" + "fy", "You" + "Tube", "Home " + "Alone", "Nin" + "tendo", "Ro" + "land",
                "Star " + "Wars", "Hans " + "Zimmer", "John " + "Williams", "Harry " + "Potter", "Pix" + "ar", "Lord of the " + "Rings",
                "Ak" + "ai", "Ab" + "leton", "FL " + "Studio", "Sound" + "Cloud", "Tik" + "Tok", "Spl" + "ice", "Ser" + "um", "Ama" + "zon",
                "Hallm" + "ark", "Day" + "tona", "Mas" + "sive", "Sylen" + "th", "Vit" + "al", "Dia" + "na", "Omni" + "sphere", "Auld " + "Lang", "Pro" + "phet",
                "Mini" + "moog", "Jun" + "o", "Ober" + "heim", "Pro " + "Tools", "Audi" + "tion", "Ban" + "dLab", "Sweet Home " + "Alabama", "Cross Road " + "Blues",
                "Pod" + "cast", "Ted" + "x", "TED " + "Talk", "Chat" + "GPT", "Ale" + "xa", "Si" + "ri", "Elvis" + " Presley", "Muddy" + " Waters", "B. B." + " King",
                "Howlin" + "'", "Eric " + "Clapton", "Rolling " + "Stones", "Led " + "Zeppelin"]

# ================================================================ page plan (cover, teacher pages 2-9, student pages 10-24, terms 25)
PLAN = ["cover", "howto", "overview", "setup", "pacing", "tn1", "tn2", "logicref", "example",
        "study", "form", "shuffle", "groove", "cr", "melody", "notes", "arrange", "proj1", "proj2", "proj3", "rubric", "vocab", "present", "reflect", "terms"]


def pg(k):
    return PLAN.index(k) + 1


# ================================================================ the music (every number is verified in --check)
F = Fraction
BPM = 90                                    # the project's tempo
TEMPOS = (80, 90, 100, 110, 120)            # the timing table's rows
BEATS_BAR = 4
CHORUS_BARS = 12
CHORUSES = 3
TOTAL_BARS = CHORUS_BARS * CHORUSES         # 36 bars
TPB = 3                                     # triplet "thirds" per beat: the shuffle grid; one bar = 12 thirds, one chorus = 144
TPBAR = TPB * BEATS_BAR
KEY = "A"
FORM = ["I", "I", "I", "I", "IV", "IV", "I", "I", "V", "IV", "I", "I"]       # the 12 bars of one chorus
KEYS = {"A": {"I": "A", "IV": "D", "V": "E"}, "E": {"I": "E", "IV": "A", "V": "B"}}
SHARP = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
PCS = {n: i for i, n in enumerate(SHARP)}
SEVENTH = (0, 4, 7, 10)                     # a dominant 7th chord: root, major third, perfect fifth, minor seventh (semitones above the root)
SEVENTH_NAMES = ("root", "major 3rd", "5th", "minor 7th")
BLUES = {9: "A", 0: "C", 2: "D", 3: "Eb", 4: "E", 7: "G"}   # the A blues scale as pitch classes: A C D Eb E G (the A minor pentatonic is the same without Eb)
BLUES_DEG = [("A", "1", "root"), ("C", "b3", "minor third"), ("D", "4", "fourth"), ("Eb", "b5", "the blue note"), ("E", "5", "fifth"), ("G", "b7", "minor seventh")]
ROLL_LO, ROLL_HI = 57, 72                   # the piano-roll charts show MIDI notes 57 (A) to 72 (C): 16 rows


def chord_name(num, key=KEY):
    return KEYS[key][num] + "7"


def chord_notes(num, key=KEY):
    r = PCS[KEYS[key][num]]
    return [SHARP[(r + i) % 12] for i in SEVENTH]


def chord_midi(num, base, key=KEY):
    """The four notes stacked up from the root, the root being the first note at or above `base`."""
    r = PCS[KEYS[key][num]]
    root = base + ((r - base) % 12)
    return [root + i for i in SEVENTH]


def spb(bpm):
    return F(60, bpm)


def bar_len(bpm):
    return BEATS_BAR * spb(bpm)


def chorus_len(bpm):
    return CHORUS_BARS * bar_len(bpm)


def piece_len(bpm):
    return TOTAL_BARS * bar_len(bpm)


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


# ---- the shuffle: straight eighths are half a beat; swung (triplet) eighths are a long note of 2/3 of the beat and a short one of 1/3
def straight_s(bpm):
    return spb(bpm) / 2


def long_s(bpm):
    return spb(bpm) * 2 / 3


def short_s(bpm):
    return spb(bpm) / 3


def late_s(bpm):
    """How much later the swung off-beat note arrives than the straight one: 2/3 - 1/2 = 1/6 of a beat."""
    return spb(bpm) / 6


# ---- the melody: notes are (start, length, MIDI note) in thirds of a beat from the start of the chorus (12 thirds a bar, 144 a chorus). Original to this kit.
CALL_A = [(0, 2, 64), (2, 1, 67), (3, 3, 69), (6, 2, 67), (8, 1, 64), (9, 3, 62), (12, 2, 60), (14, 1, 62), (15, 3, 64)]                   # bars 1-2 (and again in bars 5-6)
RESP_A1 = [(24, 3, 57), (27, 3, 60), (30, 2, 62), (32, 1, 63), (33, 3, 64), (36, 2, 62), (38, 1, 60), (39, 9, 57)]                           # bars 3-4
RESP_A2 = [(72, 3, 64), (75, 3, 62), (78, 2, 60), (80, 1, 62), (81, 3, 60), (84, 6, 57)]                                                    # bars 7-8
CALL_B = [(96, 2, 64), (98, 1, 67), (99, 3, 69), (102, 2, 72), (104, 1, 69), (105, 3, 67), (108, 2, 64), (110, 1, 67), (111, 3, 64), (114, 3, 62), (117, 3, 60)]    # bars 9-10
RESP_B = [(120, 2, 57), (122, 1, 60), (123, 2, 62), (125, 1, 63), (126, 6, 64), (132, 3, 60), (135, 9, 57)]                                  # bars 11-12
CALL_A2 = [(s + 48, d, p) for s, d, p in CALL_A]                                                                                            # bars 5-6: the same call again (the A A B pattern)
MELODY = CALL_A + RESP_A1 + CALL_A2 + RESP_A2 + CALL_B + RESP_B
CALL_WINDOWS = [(0, 24), (48, 72), (96, 120)]                                                                                               # bars 1-2, 5-6, 9-10
RESP_WINDOWS = [(24, 48), (72, 96), (120, 144)]                                                                                             # bars 3-4, 7-8, 11-12
PHRASES = [("Call A", "bars 1–2", CALL_A, 0), ("Response 1", "bars 3–4", RESP_A1, 24), ("Response 2", "bars 7–8", RESP_A2, 72),
           ("Call B", "bars 9–10", CALL_B, 96), ("Response 3", "bars 11–12", RESP_B, 120)]
# the invented example student's chorus 2 (positions are inside the chorus: add 144 for the arrangement)
EX_CALL = [(0, 2, 67), (2, 1, 69), (3, 3, 72), (6, 2, 69), (8, 1, 67), (9, 3, 64), (12, 2, 62), (14, 1, 64), (15, 3, 60)]
EX_RESP = [(24, 3, 64), (27, 3, 62), (30, 3, 60), (33, 3, 57), (36, 6, 60), (42, 6, 57)]


def pname(m):
    return BLUES.get(m % 12, "?")


def note_pos(t):
    """Start of a note as bar.beat.third (all counted from 1) from its start in thirds inside the chorus."""
    return f"{t // TPBAR + 1}.{(t % TPBAR) // TPB + 1}.{t % TPB + 1}"


def note_text(n):
    s, d, p = n
    return f"{note_pos(s)} {pname(p)} {p} ({d})"


# ---- the boogie bass pattern: root, 3rd, 5th, 6th, minor 7th, 6th, 5th, 3rd as eight shuffled eighths (semitones above the root)
BOOGIE = (0, 4, 7, 9, 10, 9, 7, 4)
BOOGIE_T = [(0, 2), (2, 1), (3, 2), (5, 1), (6, 2), (8, 1), (9, 2), (11, 1)]       # (start, length) in thirds inside the bar
BASS_ROOT = {"A": 45, "D": 50, "E": 52}                                             # MIDI notes of the roots (low A, D and E)


def boogie_names(letter):
    r = PCS[letter]
    return [SHARP[(r + i) % 12] for i in BOOGIE]


# ---- the drum shuffle in one bar of 12 thirds (a triplet grid): hi-hat long-short on every beat, snare on 2 and 4, kick on 1 and 3
DRUMS = {"HI-HAT": [0, 2, 3, 5, 6, 8, 9, 11], "SNARE": [3, 9], "KICK": [0, 6]}

# ---- the arrangement: 3 choruses of 12 bars
LANES = [("CHORDS", 1, 36), ("DRUMS", 1, 36), ("BASS", 1, 36)]
CALL_BARS = [(1, 2), (5, 6), (9, 10)]
RESP_BARS = [(3, 4), (7, 8), (11, 12)]
SECTIONS = [("CHORUS 1 · THE HEAD", 1, 12), ("CHORUS 2 · YOUR OWN", 13, 24), ("CHORUS 3 · THE HEAD", 25, 36)]


def bar_range_s(a, b, bpm=BPM):
    return (a - 1) * bar_len(bpm), b * bar_len(bpm)

# ================================================================ the genre study: facts and their sources (QA.md lists the same rows and the links)
FACTS = [
    ("1890s–1900s", "The blues took shape in African American communities in the Deep South around the turn of the 20th century. The Mississippi Delta, the farm region between the Mississippi and Yazoo rivers, is often named as its birthplace.",
     "PBS, The Blues (Delta history); Britannica, “blues”"),
    ("Influences", "Blues drew on earlier African American music such as work songs and church music. Its best-known form has 12 bars, but 8-bar and 16-bar blues exist too.",
     "Britannica, “blues”"),
    ("1873", "W. C. Handy was born in Florence, Alabama. He became a cornet player and bandleader who heard and wrote down blues in the Mississippi Delta and Memphis.",
     "National Park Service; Encyclopedia of Alabama"),
    ("1912", "Handy wrote “The Memphis Blues” in 1909 as a campaign tune for a Memphis election; it was published in 1912.",
     "National Park Service; Mississippi Today"),
    ("1914", "Handy published “St. Louis Blues”. First published in 1914, it is in the public domain in the U.S.; this kit does not reproduce it.",
     "IMSLP (first edition, 1914); Library of Congress"),
    ("1923", "Bessie Smith, born in Chattanooga, Tennessee, made her first records for Columbia in February 1923; she became known as the “Empress of the Blues”.",
     "National Park Service; Britannica; DAHR"),
    ("1926", "Historian Carter G. Woodson and the Association for the Study of Negro Life and History launched Negro History Week in February 1926, the start of what became Black History Month.",
     "Library of Congress; Britannica"),
    ("1936–1937", "Robert Johnson, born in Mississippi, recorded 29 songs in two sessions, in San Antonio in November 1936 and in Dallas in June 1937. He died in 1938.",
     "National Park Service; Britannica"),
    ("1976", "In February 1976 President Gerald Ford issued a message recognizing Black History Month; every president since has named February Black History Month.",
     "Gerald R. Ford Presidential Library (blog); Library of Congress"),
]

# ================================================================ the project text (original; students read these pages)
THEME = ("The 12-bar blues is a chord pattern and a feel that grew out of African American communities in the Deep South, and it still sits under jazz, rhythm and blues, rock and roll and pop. In this project students build one in Logic Pro: "
         "the chords on a Chord Track, a shuffle groove in triplet feel, a bass part, and a lead that calls and a second voice that answers, written in the Piano Roll from original charts that use only the blues scale. "
         "They write a second chorus of their own and bounce three choruses, 36 bars, at 90 BPM. A short genre study with sourced facts puts the music in its history. Students make every sound themselves, so no existing recording is used.")
THEME_NOTE = ("February is Black History Month, the occasion for this project, not its whole content: the blues is a living genre, and the skills are the same on any day. The genre-study page (page @STUDY) lists nine facts, each with its source, "
              "so students can check them. The kit contains no recording and no copyrighted tune or lyric: every melody is original, and the one historical title that matters, “St. Louis Blues” (published in 1914), is named as a fact only. "
              "Blues lyrics often speak of hardship; students write no lyrics here, and nobody is asked to share anything personal.")
OVERVIEW = ("Build a 12-bar blues in Logic Pro. Students set the tempo to 90 BPM, put the chords A7, D7 and E7 on a Chord Track in the 12-bar order, and make a shuffle groove with a Drummer or a Step Sequencer pattern and a bass part. "
            "They enter the lead line from the charts in the Piano Roll, a call in bars 1–2 and a response in bars 3–4, and so on, then write a second chorus themselves from the blues scale. "
            "The third chorus repeats the first and ends. Students bounce 36 bars at 90 BPM, 96 seconds, add an automation move, and present. Nobody needs to read notation.")
GOALS = ["Place the I, IV and V chords (A7, D7, E7) in the right bars of a 12-bar blues and say why they are dominant 7th chords",
         "Set a shuffle feel in Logic Pro and explain it as long and short eighths in triplet time, with the numbers",
         "Write and enter a call and a response from the blues scale in the Piano Roll, and keep the call and the response in their own bars",
         "Arrange three choruses, 36 bars and 96 seconds at 90 BPM, and connect the blues to the African American communities where it began"]
VOCAB = [("12-bar blues", "A chord pattern of three 4-bar lines that repeats; the most common blues form"),
         ("I–IV–V", "Roman numerals for chords built on the 1st, 4th and 5th notes of the key; in A they are A, D and E"),
         ("Dominant 7th chord", "Root, major third, fifth and minor seventh, such as A7 (A C# E G); blues uses it for I, IV and V"),
         ("Shuffle", "A swung rhythm in which each beat is split into a long note and a short one, like the first and third notes of a triplet"),
         ("Triplet", "Three equal notes in the time of one beat; a bar of 4/4 holds 12 of them"),
         ("Call and response", "One musical phrase answered by another, like a question and its reply, between a lead and a second voice"),
         ("Blues scale", "The minor pentatonic scale plus one blue note: in A it is A C D Eb E G"),
         ("Turnaround", "The chords at the end of a chorus, often ending on the V chord, that lead back to the start")]
REQS = ["Set the tempo to 90 BPM and put the 12-bar chord chart in A on a Chord Track: A7, A7, A7, A7, D7, D7, A7, A7, E7, D7, A7, A7 (page @FORM)",
        "Make a shuffle groove in triplet feel with drums and a bass part that follow the chords (pages @SHUFFLE and @GROOVE)",
        "Enter the lead line of chorus 1 in the Piano Roll: three calls and three responses from the charts, using only the A blues scale (pages @CR, @MELODY and @NOTES)",
        "Write chorus 2 yourself: a call and a response from the A blues scale, each two bars long (page @NOTES)",
        "Arrange three choruses, 36 bars at 90 BPM, 96 seconds long, with chorus 3 repeating chorus 1 and ending (page @ARRANGE)",
        "Use at least one automation move, such as a fade-out or a volume swell, and bounce your piece (page @ARRANGE)",
        "Complete the genre-study page and present your piece, then reflect on your choices (pages @STUDY, @PRESENT and @REFLECT)"]
FILE_NAME = "“Your Name – 12-Bar Blues”"
STEP_NAMES = ["Learn the form", "Set the shuffle", "Build the rhythm section", "Call and response", "Write your own chorus", "Arrange, mix and bounce", "Present &amp; get feedback"]
STEPS = ["<b>Learn the form</b> — Read the genre study, set 90 BPM and put the chords A7, D7 and E7 on a Chord Track (pages @STUDY and @FORM)",
         "<b>Set the shuffle</b> — Work out the long and short eighths and set a swing feel in your drums or the Piano Roll (page @SHUFFLE)",
         "<b>Build the rhythm section</b> — Add a shuffle drum part and a bass part that follow the chords (page @GROOVE; quick reference: page @LOGICREF)",
         "<b>Call and response</b> — Enter the lead line of chorus 1 in the Piano Roll: each call in two bars, each response in the next two (pages @CR, @MELODY and @NOTES)",
         "<b>Write your own chorus</b> — Write a call and a response of your own from the A blues scale and enter them as chorus 2 (page @NOTES)",
         "<b>Arrange, mix and bounce</b> — Lay out three choruses, add an automation move, set the levels, check the list (page @ARRANGE) and bounce",
         "<b>Present &amp; get feedback</b> — Write three questions for classmates. Play your piece, point out the form, the shuffle and the call and response, "
         "and answer at least 2 of each classmate’s questions. Then reflect (page @REFLECT)."]
TIPS = ["Count the 12 bars out loud while you listen, and clap on beats 2 and 4.",
        "Listen to the shuffle without the melody first: if the drums and the bass do not swing, the lead will not either.",
        "Leave space between the call and the response; the silence is part of the music.",
        "Change one thing at a time and listen after each change, so you know what it did."]
CHECK = ["Bounced .mp3 or .wav of your 36 bars, 96 seconds long at 90 BPM",
         "Zipped .logicx project file handed in",
         f"Files named correctly: {FILE_NAME}",
         "Genre-study page done, with the sources of your facts",
         "Rubric self-score done (page @RUBRIC)",
         "I can say my key, my tempo and where the I, IV and V chords fall"]
RUBRIC_NOTE = "Each category is scored 1–5. Score yourself first; the final grade is the average of your score and your teacher’s."
LEVELS = [1, 2, 3, 4, 5]
RUBRIC = [
    ("Form & Chords", ["No chord chart", "Chords entered, but some bars are wrong", "The 12-bar form in A with A7, D7 and E7 in the right bars",
                       "Correct form; the Roman numerals and chord spellings explained", "Correct form, plus a variation such as a quick change, explained"]),
    ("Shuffle Feel", ["No groove", "Straight eighths, no swing", "A shuffle in the drums or the Piano Roll, mostly steady",
                      "Drums, bass and lead swing together; the long-short numbers written down", "A confident shuffle in every part, explained in thirds of a beat"]),
    ("Call & Response", ["No melody", "A lead line, but call and response are not separate", "Chorus 1 entered from the charts; calls and responses in their own bars",
                         "Chorus 1 correct; your own chorus 2 in the blues scale", "A chorus 2 whose call and response clearly answer each other"]),
    ("Arrangement & Mix", ["No arrangement", "Fewer than three choruses, or no ending", "Three choruses, 36 bars, bounced at about 96 seconds",
                           "Chorus 3 repeats chorus 1 and ends; one automation move; clear levels", "A balanced mix; every part can be heard; the ending feels finished"]),
    ("Study & Reflection", ["Study, presentation or reflection missing", "Thin study; little to say about the history", "Study page complete with sources; reflection complete",
                            "Facts in your own words, with sources; thoughtful reflection", "Insightful reflection and a polished presentation linked to the history"]),
]
RUBRIC_TOTAL = 25
RUBRIC_SHORT = ["The 12-bar form and chords, explained",
                "A shuffle in every part",
                "A chorus 2 whose call and response answer",
                "A balanced mix and a finished ending",
                "Insightful reflection and a polished presentation"]
RUBRIC_SLIDE_LINE = "Scored 1–5 · final grade = average of your score and mine, out of 25"
RUBRIC_ROW_PITCH = 0.86
RUBRIC_LINE_Y = 6.3

# ================================================================ teacher notes
TN_REINFORCES = ("Teaches the 12-bar blues from the inside. Students place the I, IV and V chords as dominant 7th chords, set a shuffle feel and say it in numbers (thirds of a beat, seconds), enter a call and a response in the Piano Roll "
                 "from the blues scale, write a chorus of their own, and arrange three choruses with an automation move, all in Logic Pro. A short genre study connects the form to the African American communities where the blues grew.")
STRUGGLES = ["The chords land in the wrong bars: count the bars aloud against the form diagram and check the Roman numerals; the pattern is four bars of I, two of IV, two of I, then V, IV, I, I (page @FORM).",
             "The groove does not swing: the drums, the bass and the lead each need the feel, so check every region; straight eighths sit exactly halfway through the beat and shuffled ones two-thirds of the way (page @SHUFFLE).",
             "The notes sound wrong against the chords: check that every note is in the A blues scale, A C D Eb E G, and that the blue note Eb passes quickly rather than rests (pages @MELODY and @NOTES).",
             "The call and the response run together: keep each phrase in its own two bars and leave the second half of the call’s last bar empty (page @CR)."]
VAR_EASY = ("Play the chords as whole-bar notes, use a Session Player or Drummer for the groove, enter only the three calls of chorus 1 and copy them into chorus 2, changing at least three notes, "
            "and bounce two choruses, 24 bars, if time runs short (page " + str(pg("arrange")) + ").")
VAR_HARD = ("Play the same piece in E (E7, A7, B7, page " + str(pg("form")) + "), use a quick change (IV in bar 2) and a turnaround on E7 in bar 12, add a second response instrument with its own track, "
            "record a live part with Flex Time to tighten it, or build the groove in the Step Sequencer on a triplet grid.")
RESOURCES = [("Genre-study page (page @STUDY)",
              "Nine facts with their dates and sources, from the Mississippi Delta and W. C. Handy to Bessie Smith, Robert Johnson and the history of Black History Month, plus questions in the student’s own words."),
             ("Form, shuffle and groove pages (pages @FORM, @SHUFFLE and @GROOVE)",
              "The 12-bar form diagram, the chords A7, D7 and E7 spelled out (and E, A and B in the key of E), the shuffle in thirds of a beat and in seconds, a drum pattern and the boogie bass pattern."),
             ("Call-and-response and melody pages (pages @CR, @MELODY and @NOTES)",
              "The blues scale, piano-roll charts of the whole lead line, note lists with bar, beat and third, and blank grids for chorus 2."),
             ("Arrangement page (page @ARRANGE)",
              "A 36-bar map of three choruses with the calls and responses, a level and automation plan and the mix and bounce checklists."),
             ("Worked example and Logic quick reference (pages @EXAMPLE and @LOGICREF)",
              "An invented plan with a chorus 2 and its timings, and where to find each tool, hedged where versions differ.")]
TN_NOTE = ("A good listening day: play each piece and ask the class two questions. Where did the chord change to IV and to V? Which phrase was the call and which the response? "
           "If a student is lost, count the 12 bars together on the arrangement map. This kit includes no recordings and reproduces no existing song.")
GRADING = ["The rubric: five categories, each scored 1–5, /25 (page @RUBRIC). Students score themselves first; the final grade is the "
           "average of their score and yours.",
           "Form & Chords (rubric row 1): open the Chord Track and compare it with the chord chart bar by bar (page @FORM).",
           "Shuffle Feel (rubric row 2): listen to the drums, the bass and the lead one at a time, and check the long-short numbers on the shuffle page (page @SHUFFLE).",
           "Call & Response (rubric row 3): check chorus 1 against the charts and read chorus 2 in the Piano Roll for notes outside the blues scale (pages @MELODY and @NOTES).",
           "Arrangement & Mix (rubric row 4): play the bounce, check 36 bars and about 96 seconds, the ending and the automation (page @ARRANGE).",
           "Study & Reflection (rubric row 5): the genre-study page with sources, the feedback questions and the Reflection page are the evidence (pages @STUDY and @REFLECT)."]

SONG_NOTE = ("No audio, recordings, lyrics, notation, presets or Logic project files are included, and no existing song is reproduced. Students make every sound themselves. "
             "The melodies, the chord charts, the drum and bass patterns and the worked example are original to this kit; the genre study lists facts with their sources.")
VOICE_NOTE = ("Every melody in this kit is original. Students write their own chorus 2 from the blues scale and use only Logic’s own Session Players, drum kits and instruments. "
              "They do not copy an existing blues tune or lyrics. The only historical title named is “St. Louis Blues”, first published in 1914 and in the public domain, and it appears as a fact, not as music to copy.")
CREDITS = ["The form, shuffle, groove, call-and-response, melody, note-list and arrangement pages, the charts, the checklists and the worked example: original work, Hudson Beat. "
           "The numbers are computed in code and checked. No recording, notation of an existing song, preset or published patch is included.",
           "The cover illustration is a pre-made drawing of a vinyl record and headphones; the other drawings are made in code (the form diagram, the shuffle grid, the piano-roll charts and the arrangement map). "
           "No audio, video, album art, screenshots, presets or templates from other sources are included. No student work is included. The genre-study facts are paraphrased and listed on page " + str(pg("study")) + " with their sources: "
           "the National Park Service, the Library of Congress, Encyclopaedia Britannica, PBS, the Gerald R. Ford Presidential Library, IMSLP, the Encyclopedia of Alabama and the Discography of American Historical Recordings."]
LOGIC_INTRO = ("Where to find the tools 12-Bar Blues is likely to use. Demonstrate what your class needs on Classes 1 and 2 and then "
               "let students work. Names are from current Logic Pro versions; labels move between versions, so check yours.")
LOGIC_REF = [("Project and tempo", "File › New…, then a Software Instrument track. Set the project tempo in the control bar to 90 BPM and keep the time signature at 4/4. Turn on the metronome if you want a click."),
             ("Chord Track", "Open the Global Tracks (the Global Tracks button or the Track menu, if your version has it) and show the Chord Track. Add a chord at bar 1 and type A7, then add D7 and E7 at the bars from the chart on page " + str(pg("form")) + ". "
              "Session Players follow the Chord Track, if your version has them."),
             ("Drummer", "Add a Drummer track (the + button, then Drummer), choose a drummer whose style suits a slow blues or a ballad, and double-click its region to open the Drummer Editor. Keep the pattern simple, and look for the Swing control "
              "(if your version has it) or choose a kit and pattern with a shuffle feel."),
             ("Bass Player", "Add a Bass Player track (a Session Player, if your version has it). It follows the Chord Track. Or draw the boogie pattern from page " + str(pg("groove")) + " in the Piano Roll on a Software Instrument track."),
             ("Piano Roll", "Double-click a MIDI region to open the Piano Roll. Draw notes with the Pencil tool or by double-clicking the grid, drag a note’s right edge to change its length, and set the Snap and Division (the grid) to a triplet value, "
              "if your version offers one, so the grid has three steps a beat. Logic shows MIDI note 60 as C3."),
             ("Quantize and swing", "Select a region and look at the Region parameters in the Inspector: the Quantize menu and the Q-Swing slider (if your version shows it) move the off-beat eighths later. Listen for long-short pairs, "
              "and check the result against the shuffle page. Notes entered on a triplet grid already swing; do not add swing on top of them."),
             ("Step Sequencer and Drum Machine Designer", "Add a Drum Machine Designer track, if your version has it, and open the Step Sequencer. Click steps for the hi-hat, snare and kick; use its Swing control or a triplet rate, if your version offers one."),
             ("Live Loops, Flex Time and Smart Tempo", "Optional. In Live Loops (if your version has it) the calls and responses can sit in cells and be triggered. Flex Time (the Flex button in an audio track’s header) can tighten a live part. "
              "Smart Tempo can follow a live recording’s tempo; for this project, keep the fixed tempo of 90 BPM."),
             ("Automation, mix and bounce", "Press A to show automation, choose Volume, and draw points for a fade-out or a swell. Open the Mixer (key command X, if your version has it) and keep the master’s peaks below 0 dBFS. "
              "Then File › Bounce › Project or Section (Command-B), MP3 or WAV. In Finder, Control-click the .logicx and choose Compress.")]
PRESENT_CHECK = [f"Files named {FILE_NAME}; the .mp3 or .wav and the zipped .logicx handed in",
                 "Reflection page done (page @REFLECT)", "Three questions for classmates written",
                 "Rubric self-score done (page @RUBRIC)"]
VOCAB_PROMPT = "Where it shows up in my piece:"
TN1_EXTRA = (
    '<div class="box acc-b" style="margin-top:4pt"><span class="k">Where this kit helps with each struggle</span><ul style="margin:0">'
    '<li style="font-size:11.6pt;margin-bottom:3pt">Chords in the wrong bars: the form page (page @FORM) draws the 12 bars with their Roman numerals and chords, in A and in E.</li>'
    '<li style="font-size:11.6pt;margin-bottom:3pt">No swing: the shuffle page (page @SHUFFLE) gives the long and short eighths in thirds of a beat and in seconds, and the groove page (page @GROOVE) the drum and bass patterns.</li>'
    '<li style="font-size:11.6pt;margin-bottom:3pt">Wrong notes: the melody pages (pages @MELODY and @NOTES) chart every note of chorus 1 and list its bar, beat and third.</li>'
    '<li style="font-size:11.6pt;margin-bottom:0">Phrases that run together: the call-and-response page (page @CR) shows each phrase in its own two bars.</li></ul></div>')
TN1_SIZE = 11.6
PROJ_SIZE = 10.9
VOCAB_GAP = 5
LOGIC_SIZE = 10.4
PROJ1_EXTRA = ""
RUBRIC_EXTRA = ('<div class="box acc-b" style="margin-top:4pt;padding:4pt 10pt"><span class="k">Evidence to look at</span>'
                '<p style="margin:0;font-size:9.2pt;line-height:1.3">Form &amp; Chords: page @FORM. Shuffle Feel: pages @SHUFFLE and @GROOVE. Call &amp; Response: pages @CR, @MELODY and @NOTES. '
                'Arrangement &amp; Mix: page @ARRANGE. Study &amp; Reflection: pages @STUDY, @PRESENT and @REFLECT.</p></div>')

# ================================================================ the worked example: an invented plan in A at 90 BPM
EX_WEAK = "I will make a blues song with a guitar sound and copy a famous tune I like. I will add drums."
EX_STRONG = (f"My piece is a 12-bar blues in A at 90 BPM, in 4/4. One bar lasts 240 ÷ 90 = 2.667 seconds, so a chorus of 12 bars lasts 12 × 240 ÷ 90 = 32 seconds and three choruses, 36 bars, last 96 seconds. "
             f"The chords are A7 for bars 1–4, D7 for 5–6, A7 for 7–8, E7, D7, then A7 for 11–12. My shuffle uses long eighths of 2/3 of a beat (0.444 s) and short ones of 1/3 (0.222 s). The Drummer swings, "
             f"the bass plays the boogie pattern, and the lead plays the charted call and response in chorus 1. In chorus 2 I wrote my own call and response from the A blues scale, and chorus 3 repeats chorus 1 and ends. "
             f"I fade the master out over the last two bars, bars 35 and 36, from 90.667 s to 96 s.")
EX_QUESTIONS = ["Could you hear where the chord changed to IV and to V?",
                "Which phrase was the call and which was the response?",
                "Did my chorus 2 sound like an answer to the same conversation?"]
EX_NOTE = ("the chord chart is the 12-bar form, the shuffle sits in every part, the call and the response each get two bars and the form repeats so a listener can follow it")

# ================================================================ drawings (all in code except the hero, labels logged for the fit check)
BLACK_KEYS = {1, 3, 6, 8, 10}


def is_call(s):
    return any(a <= s < b for a, b in CALL_WINDOWS)


def roll_body(name, b0=1, b1=6, notes=None, W=1500, lo=ROLL_LO, hi=ROLL_HI, wins=((CALL_WINDOWS, "CALL"), (RESP_WINDOWS, "RESPONSE")), chords=True, count=True):
    """A piano-roll chart of bars b0..b1 of one chorus: pitch rows MIDI lo..hi, a column for every third of a beat (3 a beat, 12 a bar). Call notes are blue, response notes white; the
    chord of each bar is named on top; scale rows are tinted and labelled. The note rectangles carry class 'pn' so --check can recount them."""
    out = []
    nb = b1 - b0 + 1
    T = nb * TPBAR
    t0 = (b0 - 1) * TPBAR
    gl, rh = 196, 24
    nr = hi - lo + 1
    gw = W - gl - 8
    px = gw / T
    chord_h, band_h = (46 if chords else 0), 38
    gy = chord_h + band_h + 8
    gh = nr * rh
    # pitch rows
    for m in range(hi, lo - 1, -1):
        y = gy + (hi - m) * rh
        pc = m % 12
        fill = "#E3EFF8" if pc in BLUES else ("#EDEDED" if pc in BLACK_KEYS else "#fff")
        out.append(f'<rect x="{gl}" y="{y}" width="{gw:.1f}" height="{rh}" fill="{fill}" stroke="#bdbdbd" stroke-width="1"/>')
        if pc in BLUES:
            lbl = f"{BLUES[pc]} {m}" + ("  blue note" if pc == 3 else "")
            out.append(D.t_(gl - 12, y + rh * 0.76, lbl, 19, 500, anchor="end", fill_=ACCENT if pc == 3 else "#000"))
            D.lab(name + " rows", lbl, 19, gl - 18)
    # time lines: every third, every beat, every bar
    for t in range(T + 1):
        x = gl + t * px
        if t % TPBAR == 0:
            out.append(f'<line x1="{x:.1f}" y1="{gy - 6}" x2="{x:.1f}" y2="{gy + gh}" stroke="#000" stroke-width="3.4"/>')
        elif t % TPB == 0:
            out.append(f'<line x1="{x:.1f}" y1="{gy}" x2="{x:.1f}" y2="{gy + gh}" stroke="#777" stroke-width="1.6"/>')
        else:
            out.append(f'<line x1="{x:.1f}" y1="{gy}" x2="{x:.1f}" y2="{gy + gh}" stroke="#cfcfcf" stroke-width=".9"/>')
    out.append(f'<rect x="{gl}" y="{gy}" width="{gw:.1f}" height="{gh}" fill="none" stroke="#000" stroke-width="2.4"/>')
    # chord names and bar numbers
    if chords:
        for b in range(b0, b1 + 1):
            x = gl + (b - b0) * TPBAR * px
            ch = chord_name(FORM[(b - 1) % CHORUS_BARS])
            out.append(f'<text x="{x + TPBAR * px / 2:.1f}" y="30" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="34" class="chordname">{ch}</text>')
            out.append(D.t_(x + 8, 40, str((b - 1) % CHORUS_BARS + 1), 17, 500, anchor="start", fill_="#555"))
            D.lab(name + " chords", ch, 34, TPBAR * px - 40)
    # call / response bands
    if wins:
        for windows, text in wins:
            for a, b in windows:
                if a < t0 or b > t0 + T:
                    continue
                x, w = gl + (a - t0) * px, (b - a) * px
                call = text == "CALL"
                out.append(f'<rect class="band" x="{x + 2:.1f}" y="{chord_h + 4}" width="{w - 4:.1f}" height="{band_h}" rx="8" fill="{ACCENT if call else "#fff"}" stroke="#000" stroke-width="3"/>')
                out.append(D.t_(x + w / 2, chord_h + 4 + 27, text, 22, 700, fill_="#fff" if call else "#000"))
                D.lab(name + " bands", text, 22, w - 20)
    # notes
    for s, d, p in (notes or []):
        if not (t0 <= s < t0 + T) or not lo <= p <= hi:
            continue
        x = gl + (s - t0) * px + 2
        y = gy + (hi - p) * rh + 3
        call = is_call(s)
        out.append(f'<rect class="pn" x="{x:.1f}" y="{y}" width="{d * px - 4:.1f}" height="{rh - 6}" rx="4" fill="{ACCENT if call else "#fff"}" stroke="#000" stroke-width="3"/>')
    # counting row: the beat number on the beat, a dot for the middle third, & for the swung off-beat
    if count:
        for t in range(T):
            x = gl + (t + .5) * px
            r = t % TPB
            s_ = str((t % TPBAR) // TPB + 1) if r == 0 else ("·" if r == 1 else "&")
            out.append(D.t_(x, gy + gh + 28, s_, 18, 700 if r == 0 else 500, fill_="#000" if r != 1 else "#888"))
    return padded("".join(out), W, gy + gh + (36 if count else 6), 16)


def form_body(name="form", W=1500):
    """The 12-bar form: three lines of four bars with the Roman numeral and the chord of each bar, and the A A B pattern of the lead on the right."""
    out = []
    lw, cw, gap, rh, rg = 130, 300, 16, 150, 22
    tags = ["A", "A again", "B"]
    for line in range(3):
        y = line * (rh + rg)
        out.append(D.t_(lw - 14, y + rh / 2 - 6, f"LINE {line + 1}", 30, 700, anchor="end"))
        out.append(D.t_(lw - 14, y + rh / 2 + 28, f"bars {line * 4 + 1}–{line * 4 + 4}", 24, 400, "Source Sans 3", anchor="end"))
        D.lab(name + " rows", "LINE 1", 30, lw - 20)
        for k in range(4):
            bar = line * 4 + k + 1
            num = FORM[bar - 1]
            x = lw + k * (cw + gap)
            fill, txt = {"I": ("#fff", "#000"), "IV": (ACC_LIGHT, "#000"), "V": (ACCENT, "#fff")}[num]
            out.append(f'<rect class="bar" x="{x}" y="{y}" width="{cw}" height="{rh}" rx="16" fill="{fill}" stroke="#000" stroke-width="5"/>')
            out.append(D.t_(x + 18, y + 34, f"BAR {bar}", 22, 500, anchor="start", fill_=txt))
            out.append(f'<text x="{x + cw / 2}" y="{y + 100}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="68" fill="{txt}" class="romnum">{num}</text>')
            out.append(f'<text x="{x + cw - 20}" y="{y + 134}" text-anchor="end" font-family="Oswald" font-weight="700" font-size="36" fill="{txt}" class="chordname">{chord_name(num)}</text>')
            D.lab(name + " cells", f"BAR {bar}", 22, 150)
        tx = lw + 4 * (cw + gap) + 6
        out.append(D.t_(tx + 46, y + rh / 2 + 4, tags[line].split()[0], 64, 700, fill_=ACCENT))
        if line == 1:
            out.append(D.t_(tx + 46, y + rh / 2 + 40, "again", 24, 500, fill_=ACCENT))
    ly = 3 * rh + 2 * rg + 46
    items = [("I", "#fff", "I = the key chord (A7)"), ("IV", ACC_LIGHT, "IV = four notes up (D7)"), ("V", ACCENT, "V = five notes up (E7)")]
    x = lw
    for num, fill, t in items:
        out.append(f'<rect x="{x}" y="{ly - 24}" width="40" height="30" rx="8" fill="{fill}" stroke="#000" stroke-width="4"/>')
        out.append(D.t_(x + 54, ly, t, 26, 600, "Source Sans 3", anchor="start"))
        D.lab(name + " legend", t, 26, 360)
        x += 440
    return padded("".join(out), W, ly + 14, 16)


def swing_body(name="swing", W=1500):
    """Straight eighths, the triplet grid and the shuffle over four beats (12 thirds): each shuffled beat is a long note of 2 thirds and a short one of 1 third."""
    out = []
    gl = 330
    gw = W - gl - 10
    th = gw / 12
    top = 46
    rows = [("STRAIGHT EIGHTHS", "every note 1.5 thirds"), ("TRIPLET GRID", "3 thirds to a beat"), ("SHUFFLE", "long 2, short 1")]
    rh, rg = 96, 24
    for r, (a, b) in enumerate(rows):
        y = top + r * (rh + rg)
        out.append(D.t_(gl - 18, y + 42, a, 30, 700, anchor="end"))
        out.append(D.t_(gl - 18, y + 76, b, 24, 400, "Source Sans 3", anchor="end"))
        D.lab(name + " rows", a, 30, gl - 24)
        D.lab(name + " rows", b, 24, gl - 24)
        out.append(f'<rect x="{gl}" y="{y}" width="{gw:.1f}" height="{rh}" fill="#fff" stroke="#000" stroke-width="3"/>')
    for t in range(13):
        x = gl + t * th
        out.append(f'<line x1="{x:.1f}" y1="{top - 8}" x2="{x:.1f}" y2="{top + 3 * rh + 2 * rg + 8}" stroke="{"#000" if t % 3 == 0 else "#d0d0d0"}" stroke-width="{3 if t % 3 == 0 else 1}"/>')
    for beat in range(4):
        out.append(D.t_(gl + (beat * 3 + 1.5) * th, 30, f"beat {beat + 1}", 26, 700))
    # row 1: straight eighths, each 1.5 thirds
    y1 = top
    for k in range(8):
        x = gl + k * 1.5 * th + 3
        out.append(f'<rect class="straight" x="{x:.1f}" y="{y1 + 22}" width="{1.5 * th - 6:.1f}" height="52" rx="8" fill="#fff" stroke="#000" stroke-width="4"/>')
    # row 2: the triplet grid, three counts a beat
    y2 = top + rh + rg
    for t in range(12):
        x = gl + (t + .5) * th
        out.append(D.t_(x, y2 + 58, ("1 2 3 4".split()[t // 3]) if t % 3 == 0 else ("trip" if t % 3 == 1 else "let"), 30 if t % 3 == 0 else 24, 700 if t % 3 == 0 else 500,
                        fill_="#000" if t % 3 == 0 else "#555"))
    # row 3: the shuffle
    y3 = top + 2 * (rh + rg)
    for beat in range(4):
        x = gl + beat * 3 * th
        out.append(f'<rect class="long" x="{x + 3:.1f}" y="{y3 + 22}" width="{2 * th - 6:.1f}" height="52" rx="8" fill="{ACCENT}" stroke="#000" stroke-width="4"/>')
        out.append(f'<rect class="short" x="{x + 2 * th + 3:.1f}" y="{y3 + 22}" width="{th - 6:.1f}" height="52" rx="8" fill="#000" stroke="#000" stroke-width="4"/>')
    # where the off-beat lands in beat 1: halfway (straight) or two-thirds of the way (swung)
    ya = y3 + rh + 42
    xs, xw = gl + 1.5 * th, gl + 2 * th
    out.append(f'<line x1="{xs:.1f}" y1="{top - 8}" x2="{xs:.1f}" y2="{ya - 18}" stroke="#000" stroke-width="3" stroke-dasharray="9 7"/>')
    out.append(f'<line x1="{xw:.1f}" y1="{y2 + rh + rg - 4}" x2="{xw:.1f}" y2="{ya - 18}" stroke="{ACCENT}" stroke-width="5" stroke-dasharray="9 7"/>')
    t1, t2 = "straight “and”: 1/2 of the beat", "shuffled “and”: 2/3 of the beat"
    out.append(D.t_(xs - 14, ya + 14, t1, 26, 700, "Source Sans 3", anchor="end"))
    out.append(D.t_(xw + 14, ya + 14, t2, 26, 700, "Source Sans 3", anchor="start", fill_=ACCENT))
    D.lab(name + " notes", t1, 26, xs - 30)
    D.lab(name + " notes", t2, 26, W - xw - 30)
    return padded("".join(out), W, ya + 34, 16)


def drum_body(name="drums", W=1500):
    """One bar of the drum shuffle on a 12-step triplet grid: hi-hat long-short on every beat, snare on beats 2 and 4, kick on beats 1 and 3."""
    out = []
    gl = 260
    gw = W - gl - 10
    cw = gw / 12
    rh = 62
    top = 40
    for beat in range(4):
        out.append(D.t_(gl + (beat * 3 + 1.5) * cw, 28, f"beat {beat + 1}", 26, 700))
    for r, ln in enumerate(DRUMS):
        y = top + r * rh
        out.append(D.t_(gl - 16, y + 40, ln, 30, 700, anchor="end"))
        D.lab(name + " lanes", ln, 30, gl - 24)
        for t in range(12):
            x = gl + t * cw
            out.append(f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{rh}" fill="{"#EDEDED" if (t // 3) % 2 == 0 else "#fff"}" stroke="#000" stroke-width="{2.6 if t % 3 == 0 else .8}"/>')
            if t in DRUMS[ln]:
                out.append(f'<rect class="hit" x="{x + 7:.1f}" y="{y + 9}" width="{cw - 14:.1f}" height="{rh - 18}" rx="7" fill="{ACCENT if ln != "HI-HAT" else "#000"}"/>')
    gh = len(DRUMS) * rh
    out.append(f'<rect x="{gl}" y="{top}" width="{gw:.1f}" height="{gh}" fill="none" stroke="#000" stroke-width="4"/>')
    for t in range(12):
        out.append(D.t_(gl + (t + .5) * cw, top + gh + 34, "1 2 3 4".split()[t // 3] if t % 3 == 0 else ("trip" if t % 3 == 1 else "let"), 26 if t % 3 == 0 else 22, 700 if t % 3 == 0 else 500,
                        fill_="#000" if t % 3 == 0 else "#666"))
    return padded("".join(out), W, top + gh + 44, 16)


def map_body(W=1600, name="map"):
    """The 36-bar arrangement map: three choruses, the chord of every bar, drums, bass, the three calls and three responses of each chorus, and the master level with its fade-out."""
    out = []
    gl = 230
    gw = W - gl - 12
    bw = gw / TOTAL_BARS
    sec_y, num_y, lane_y0, lh, lg = 0, 56, 70, 54, 10
    lanes = ["CHORDS", "DRUMS", "BASS", "CALL", "RESPONSE", "MASTER LEVEL"]
    for i, (nm, a, b) in enumerate(SECTIONS):
        x = gl + (a - 1) * bw
        out.append(f'<rect class="chorus" x="{x + 2:.1f}" y="{sec_y}" width="{(b - a + 1) * bw - 4:.1f}" height="44" rx="10" fill="{ACCENT if i != 1 else "#000"}"/>')
        out.append(D.t_(x + (b - a + 1) * bw / 2, sec_y + 31, nm, 25, 700, fill_="#fff"))
        D.lab(name + " sections", nm, 25, (b - a + 1) * bw - 20)
    for b in range(1, TOTAL_BARS + 1):
        out.append(D.t_(gl + (b - .5) * bw, num_y + 6, str(b), 16, 600, fill_="#333"))
    for r, ln in enumerate(lanes):
        y = lane_y0 + r * (lh + lg)
        out.append(D.t_(gl - 14, y + lh * 0.62, ln, 22, 700, anchor="end"))
        D.lab(name + " lanes", ln, 22, gl - 20)
        out.append(f'<rect x="{gl}" y="{y}" width="{gw:.1f}" height="{lh}" fill="#fff" stroke="#000" stroke-width="2"/>')
    for k in (12, 24):
        x = gl + k * bw
        out.append(f'<line x1="{x:.1f}" y1="{num_y + 12}" x2="{x:.1f}" y2="{lane_y0 + 6 * (lh + lg)}" stroke="#000" stroke-width="3.4"/>')
    # chords: one block a bar
    y = lane_y0
    for b in range(1, TOTAL_BARS + 1):
        num = FORM[(b - 1) % CHORUS_BARS]
        fill = {"I": "#fff", "IV": ACC_LIGHT, "V": ACCENT}[num]
        x = gl + (b - 1) * bw
        out.append(f'<rect class="cbar" x="{x + 1.5:.1f}" y="{y + 4}" width="{bw - 3:.1f}" height="{lh - 8}" rx="4" fill="{fill}" stroke="#000" stroke-width="2"/>')
        out.append(D.t_(x + bw / 2, y + 34, num, 17, 700, fill_="#fff" if num == "V" else "#000"))
    # drums and bass: one long block per chorus
    for r in (1, 2):
        y = lane_y0 + r * (lh + lg)
        for i, (nm, a, b) in enumerate(SECTIONS):
            out.append(f'<rect class="{"drums" if r == 1 else "bass"}" x="{gl + (a - 1) * bw + 2:.1f}" y="{y + 6}" width="{(b - a + 1) * bw - 4:.1f}" height="{lh - 12}" rx="8" fill="{ACC_LIGHT}" stroke="#000" stroke-width="3"/>')
    # calls and responses
    for lane, bars, cls, fill in ((3, CALL_BARS, "call", ACCENT), (4, RESP_BARS, "resp", "#fff")):
        y = lane_y0 + lane * (lh + lg)
        for off in (0, 12, 24):
            for a, b in bars:
                x = gl + (a + off - 1) * bw
                out.append(f'<rect class="{cls}" x="{x + 2:.1f}" y="{y + 6}" width="{(b - a + 1) * bw - 4:.1f}" height="{lh - 12}" rx="8" fill="{fill}" stroke="#000" stroke-width="3"/>')
    # master level: flat, then the fade-out over the last two bars
    y = lane_y0 + 5 * (lh + lg)
    xa, xb = gl + 34 * bw, gl + 36 * bw
    out.append(f'<polyline class="level" points="{gl + 4:.1f},{y + 14} {xa:.1f},{y + 14} {xb:.1f},{y + lh - 8}" fill="none" stroke="{ACCENT}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>')
    out.append(D.t_(xa - 14, y + 44, "FADE-OUT, bars 35–36", 22, 700, anchor="end", fill_=ACCENT))
    D.lab(name + " fade", "FADE-OUT, bars 35–36", 22, 300)
    # the time axis in seconds
    ya = lane_y0 + 6 * (lh + lg) + 16
    for k in (0, 12, 24, 36):
        x = gl + k * bw
        out.append(f'<line x1="{x:.1f}" y1="{ya - 12}" x2="{x:.1f}" y2="{ya}" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(min(max(x, gl + 20), gl + gw - 24), ya + 26, f"{fmt(k * bar_len(BPM))} s", 20, 600))
    cap = f"At {BPM} BPM a bar lasts {fmt(rnd(bar_len(BPM), 3))} s: a chorus of 12 bars is 32 s and 36 bars are 96 s"
    out.append(D.t_(gl + gw / 2, ya + 64, cap, 22, 400, "Source Sans 3"))
    D.lab(name + " cap", cap, 22, gw)
    return padded("".join(out), W, ya + 76, 16)


HX, HY, HW, HH = 123, 110, 1153, 1180          # the hero art's drawn area (its bounding box 163..1236 x 150..1250 plus 40 clear on every side)


def hero_body():
    """The pre-made art (art/hero.png, unchanged). The viewBox is the drawn area of the 1400 x 1400 file plus 40 units of clear padding on every side, which --check proves from the file."""
    return (f'<image href="../art/hero.png" x="{-HX}" y="{-HY}" width="1400" height="1400"/>', HW, HH)


def ex_notes_ch2():
    return [(s, d, p) for s, d, p in EX_CALL + EX_RESP]


DRAWINGS = {"hero": hero_body, "form": lambda: form_body("form deck", 1500), "swing": lambda: swing_body("swing deck", 1500),
            "roll": lambda: roll_body("roll deck", 1, 6, MELODY, 1500), "map": lambda: map_body(1600, "map deck")}
DRAWING_PX = {"hero": 1340, "form": 2000, "swing": 2000, "roll": 2000, "map": 2000}
SIDE = {"form": ["Four bars of I, two of IV, two of I", "Then V, IV and two bars of I"],
        "swing": ["Shuffled eighths: long 2 thirds, short 1 third", "The off-beat lands 2/3 of the way through the beat"],
        "roll": ["The call fills bars 1–2; the response, bars 3–4", "Every note is in the A blues scale"],
        "map": ["36 bars at 90 BPM last 96 seconds", "Chorus 2 is yours; chorus 3 repeats chorus 1"]}
# extra drawings used on pages only, rendered alone on a transparent ground by --check as well
PAGE_DRAWINGS = {"form-page": lambda: form_body("form page", 1500), "swing-page": lambda: swing_body("swing page", 1500),
                 "roll-page1": lambda: roll_body("roll page 1", 1, 6, MELODY, 1500), "roll-page2": lambda: roll_body("roll page 2", 7, 12, MELODY, 1500),
                 "roll-cr": lambda: roll_body("roll cr", 1, 4, CALL_A + RESP_A1, 1500), "drum-page": lambda: drum_body("drum page", 1500),
                 "map-page": lambda: map_body(1600, "map page"),
                 "roll-blank": lambda: roll_body("roll blank", 1, 4, None, 1500, count=True, chords=False),
                 "roll-ex": lambda: roll_body("roll ex", 1, 4, EX_CALL + EX_RESP, 1500, chords=False)}


def label_extras():
    for k, fn in PAGE_DRAWINGS.items():
        fn()


def fig(drawing, pct=100, mb=3):
    """A drawing at pct percent of the page width, centred."""
    return f'<div style="width:{pct}%;margin:0 auto {mb}pt">{D.body_svg(drawing)}</div>'

# ================================================================ intro deck: (class, kind, title, body, speaker notes)
SLIDES = [
    (1, "title", "12-Bar Blues", "A genre study in Logic Pro",
     "Class 1, the first minute. No audio is included in this deck. Open with the idea: you will build a 12-bar blues in Logic Pro, with the chords, a shuffle groove, a bass part and a lead that calls while a second voice answers. "
     "February is Black History Month, and the project starts with where the blues came from. Nobody needs to read music, and no existing song or recording is used: every melody in the kit is original."),
    (1, "listen", "Hear the shuffle", "Think, then share|Teacher: tap a steady beat on the desk. First tap two even taps to a beat (1-and, 2-and), then tap long-short, long-short, like a skipping rhythm.|"
     "What changed between the two patterns?|Which one feels like walking, and which like skipping?|Where have you felt that skipping beat before?",
     "Tap the beat twice, as the slide says, and ask the three questions. Nothing is played from a speaker. Students will say bouncy, lazy, rolling or swinging; write their words on the board. "
     "The skipping pattern is the shuffle: each beat is split into a long note and a short one. By the end of Class 2 students will be able to say exactly how long each is."),
    (1, "bullets", "What is the 12-bar blues project?", "Chords: A7, D7 and E7 in a 12-bar pattern|A shuffle groove with drums and bass|A lead that calls and a voice that answers|Three choruses: 36 bars, 96 seconds",
     "The project in four lines. Every student builds a 12-bar blues in A at 90 BPM in Logic Pro: the chords on a Chord Track, a shuffle groove, a bass part, and a lead line written in the Piano Roll with a call in two bars and a response in the next two. "
     "They enter chorus 1 from the charts, write chorus 2 themselves from the blues scale, and chorus 3 repeats chorus 1 and ends. The piece is 36 bars at 90 BPM, which last 96 seconds. No audio ships: students make every sound."),
    (1, "days", "Three classes", "",
     "The shape of the project. Class 1: the genre study, the 12-bar form and the chords. Class 2: the shuffle, the drums and bass, and the call and response of chorus 1. Class 3: your own chorus 2, the arrangement, the mix, presentations and reflection. "
     "The badge on this slide reads Classes 1 to 3 because it covers all three. With two classes, do the form and the shuffle in Class 1 and the melody and arrangement in Class 2; with four, add a day for presentations. Hand out the genre-study page now."),
    (1, "bullets", "Where the blues comes from", "African American communities in the Deep South|Around the turn of the 20th century|The Mississippi Delta is often named as its birthplace|Work songs and church music fed into it",
     f"Class 1. The blues took shape in African American communities in the Deep South around the turn of the 20th century, and the Mississippi Delta, the farm region between the Mississippi and Yazoo rivers, is often named as its birthplace. "
     f"It drew on earlier African American music such as work songs and church music. February is Black History Month, which grew from Negro History Week, launched in February 1926 by Carter G. Woodson and the Association for the Study of Negro Life and History. "
     f"Every fact is on the genre-study page, page {pg('study')}, with its source, so students can check it."),
    (1, "bullets", "Voices of the blues", "W. C. Handy published “St. Louis Blues” in 1914|Bessie Smith made her first records in 1923|Robert Johnson recorded 29 songs in 1936–37|Each one is a fact to check, with a source",
     f"Class 1. Three people from the page. W. C. Handy, born in Florence, Alabama, in 1873, wrote “The Memphis Blues” in 1909 (it was published in 1912) and published “St. Louis Blues” in 1914; the 1914 tune is in the public domain, and we only name it. "
     f"Bessie Smith, from Chattanooga, Tennessee, made her first records for Columbia in February 1923 and became known as the Empress of the Blues. Robert Johnson recorded 29 songs in sessions in San Antonio in 1936 and Dallas in 1937 and died in 1938. "
     f"No recording is included; if you play one, use a licensed source. Sources are on page {pg('study')}."),
    (1, "pic", "The 12-bar form", "form",
     f"Class 1. The form on one slide. A chorus is 12 bars in three lines of four. In the key of A the chords are A7, D7 and E7, the I, IV and V chords: four bars of I, two of IV, two of I, then one bar of V, one of IV and two of I. "
     f"That is 8 bars of I, 3 of IV and 1 of V. The right-hand letters show the lead’s pattern: the same call twice, then a new one. The key of E works the same way with E7, A7 and B7. The form page is page {pg('form')}."),
    (1, "steps", "Set up the chords", "Set the tempo to 90 BPM in the control bar|Show the Chord Track in the Global Tracks|Add A7 at bar 1, D7 at bar 5 and A7 at bar 7|Add E7 at bar 9, D7 at bar 10 and A7 at bar 11|Check the 12 bars against the form diagram",
     f"Class 1. Demonstrate on the projector. Set the project tempo to 90 BPM and keep 4/4. Open the Global Tracks (the button in the track header area or the Track menu, if your version has it) and show the Chord Track; click in it to add a chord and type A7, then D7 and E7 where the chart says. "
     f"A chord holds until the next one starts. Session Players follow the Chord Track, if your version has them. Chords are dominant 7th chords: a root, a major third, a fifth and a minor seventh, such as A C# E G. The quick reference is page {pg('logicref')}."),
    (2, "pic", "Straight and shuffled", "swing",
     f"Class 2. Straight eighths split the beat in half: the second note lands 1/2 of the way through the beat. A shuffle splits the beat in the ratio 2 to 1, like the first and third notes of a triplet: a long note of 2/3 of a beat and a short one of 1/3. "
     f"At 90 BPM a beat is 0.667 s, so the long note is 0.444 s and the short one 0.222 s, and the off-beat arrives 0.111 s later than a straight one would. One bar of 4/4 holds 12 thirds of a beat; the whole chorus holds 144. The shuffle page is page {pg('shuffle')}."),
    (2, "steps", "Set the shuffle in Logic", "Drummer: open the Drummer Editor and find the Swing control|Piano Roll: set the grid to a triplet division|Region parameters: raise the Q-Swing slider|Step Sequencer: look for its swing or a triplet rate|Listen: long-short, long-short",
     f"Class 2. Four ways, depending on the part. A Drummer region can swing: double-click it to open the Drummer Editor and look for the Swing control, if your version has it. In the Piano Roll, set the Snap and Division to a triplet value so there are three steps a beat, then put the off-beat notes on the third step. "
     f"In the Region parameters of the Inspector, the Quantize menu and the Q-Swing slider, if your version shows it, push off-beat eighths later. The Step Sequencer has a swing control or a triplet rate, if your version offers one. Do not add swing to notes already placed on a triplet grid. Page {pg('logicref')} has the quick reference."),
    (2, "bullets", "The rhythm section", "Drums: hi-hat long-short, snare on 2 and 4, kick on 1 and 3|Bass: the boogie pattern 1-3-5-6-b7-6-5-3|Or let a Bass Player follow the Chord Track|Check that every part swings",
     f"Class 2. The drum pattern is on a 12-step grid, one bar of triplet thirds: the hi-hat plays the long-short pair on every beat, the snare plays on beats 2 and 4 and the kick on beats 1 and 3. "
     f"The boogie bass pattern plays the root, third, fifth, sixth, flat seventh, then back down the sixth, fifth and third, as eight shuffled eighths: in A that is A C# E F# G F# E C#. On D7 and E7 the same pattern moves up. "
     f"A Bass Player Session Player can follow the Chord Track instead, if your version has it. The groove page is page {pg('groove')}."),
    (2, "bullets", "Call and response", "A call: a phrase that asks|A response: a phrase that answers|Chorus 1: call in bars 1–2, response in bars 3–4|The pattern repeats, then changes for the last four bars",
     f"Class 2. Call and response is a pattern in which one phrase is answered by another, like a question and its reply; it is found in African American work songs, church music and the blues. "
     f"In this project the call fills two bars and leaves the second half of its last bar empty, and the response answers in the next two bars and ends on the root, A. The calls of chorus 1 go in the pattern A, A, B: the same call twice, then a new one over the V and IV chords. "
     f"Every note comes from the A blues scale, A C D Eb E G. The call and response page is page {pg('cr')}."),
    (2, "pic", "Chorus 1 in the Piano Roll", "roll",
     f"Class 2. This chart shows bars 1 to 6 of chorus 1. Each column is a third of a beat and each row a pitch. Call notes are blue and response notes are white, and the chord of each bar is named at the top. Logic labels MIDI note 60 as C3, so the C marked 60 is C3 in your Piano Roll. "
     f"The blue note, Eb, is a passing note: it slides up to E. Bars 7 to 12 are on page {pg('melody')} and every note is listed with its bar, beat and third on page {pg('notes')}."),
    (2, "steps", "Enter the notes", "Double-click the region to open the Piano Roll|Set the grid to a triplet division|Draw each note at its bar, beat and third|Drag note ends to set the lengths|Play it with the chords and the groove",
     f"Class 2. Demonstrate the first call on the projector. Create a MIDI region on a Software Instrument track for bars 1 to 12, double-click it to open the Piano Roll, set the grid to triplets and draw the notes from the list on page {pg('notes')}: a position is bar, beat and third, "
     f"so 1.2.3 means bar 1, beat 2, third 3 (the swung off-beat). The number in brackets is the length in thirds. Play the lead with the groove and the chords, and check each note against the chart. Students who finish begin writing chorus 2."),
    (3, "pic", "Three choruses, 96 seconds", "map",
     f"Class 3. The arrangement map. Chorus 1 is the head: the charted calls and responses. Chorus 2 is yours: your own call and response in the same bars. Chorus 3 repeats chorus 1 and ends. Drums, bass and the Chord Track play throughout. "
     f"The master level fades out over bars 35 and 36. At 90 BPM a bar lasts 2.667 s, a chorus lasts 32 s and 36 bars last 96 seconds. Page {pg('arrange')} has the map and the section times."),
    (3, "bullets", "Write your own chorus", "Use only A, C, D, Eb, E and G|Call: two bars, then leave a gap|Response: two bars, ending on A, the root|Keep every note on its bar, beat and third",
     f"Class 3. Students write one call and one response of their own and use them in all three call-and-response places of chorus 2. A call asks, so end it on a note that feels unfinished, such as D or E; a response answers, so end it on A. Leave the second half of the call’s last bar empty. "
     f"Check that every note is in the blues scale. The blank grid on page {pg('notes')} is for sketching before entering the notes. If time runs short, copy chorus 1 and change at least three notes."),
    (3, "check", "What you turn in", "Bounced .mp3 or .wav, 36 bars, 96 seconds|Zipped .logicx project|Named: Your Name – 12-Bar Blues|Genre-study page with sources|Reflection page|Rubric self-score and three questions",
     "Class 3. The submission checklist, shortened to fit the slide. Show where students hand in. The file name is Your Name, then 12-Bar Blues. Check the length before students bounce: "
     "the bounce should run all 36 bars, which is 96 seconds at 90 BPM, and the master should fade out over the last two bars."),
    (3, "rubric", "How it’s scored", "",
     "The rubric: five categories, each scored 1 to 5, for a total out of 25. Students score themselves first; the final grade is the average of their score and yours. "
     "The slide reads the 5 column of each category aloud. Hand out the rubric page so students can self-score before they present."),
    (3, "bullets", "Presentation day", "Play your piece from the top|Point out the form, the shuffle and the call and response|Your three questions for classmates|Answer at least 2 of each classmate’s questions",
     "Class 3, presentations. Each student plays the piece and points out where the chord changes to IV and V, how the shuffle sounds in the drums, bass and lead, and where the call and response are, with the bar numbers. Students write three "
     "questions they want classmates to answer, and answer at least two of each classmate's. Ask the class which call and response was easiest to follow and why."),
    (3, "closer", "One last thing…", "Count the 12 bars.|Feel the shuffle.|Let the call get its answer.|Know where the blues came from.",
     "Close with a listening day: play a piece and ask the class where the chord changed and which phrase was the call and which the response. Then return to the opening: February is Black History Month, and the blues is part of that history. "
     "Ask a few students which fact from the genre study they will remember. No audio is included in this resource; the music is the students' own."),
]
SL = {}
for _i, _s in enumerate(SLIDES, start=1):
    SL.setdefault(_s[0], [_i, _i])[1] = _i


def sl(c):
    return SL[c][0], SL[c][1]


PACING = [
    {"n": 1, "owner": "Hear the idea, study where the blues comes from, and learn the 12-bar form and the chords.",
     "do": f"Slides {sl(1)[0]}–{sl(1)[1]}: the tap-the-beat think-and-share, the project, the three classes, the roots of the blues, three voices, the form diagram and the Chord Track. Hand out the genre-study and form pages. "
           "Before they leave, students have the study page started, the tempo set to 90 BPM and the 12 chords entered.",
     "slides": sl(1), "pages": ["study", "form", "proj1", "proj2", "proj3", "vocab"],
     "deck": "Roots · form · chords"},
    {"n": 2, "owner": "Set the shuffle, build the drums and bass, and enter the call and response of chorus 1.",
     "do": f"Slides {sl(2)[0]}–{sl(2)[1]}: straight and shuffled eighths, the swing controls, the rhythm section, call and response, the chart and entering the notes. Demonstrate the swing on the drums, then walk the room with one question: "
           "where does your off-beat land, in thirds of a beat?",
     "slides": sl(2), "pages": ["shuffle", "groove", "cr", "melody", "notes", "present"], "deck": "Shuffle · rhythm section · call and response"},
    {"n": 3, "owner": "Write chorus 2, arrange three choruses, mix, bounce, present and reflect.",
     "do": f"Slides {sl(3)[0]}–{sl(3)[1]}: the arrangement map, writing your own chorus, what to turn in, the rubric, presentation day and the wrap-up. Students write chorus 2, arrange, add a fade-out, mix, bounce and present.",
     "slides": sl(3), "pages": ["notes", "arrange", "rubric", "present", "reflect"], "deck": "Chorus 2 · arrangement · presentations"},
]
PACING_EXTRA = (
    '<div class="cols" style="margin-top:4pt;gap:14pt"><div class="box acc-b"><span class="k">The one thing to do on Class 1</span>'
    '<p style="margin:0;font-size:10.6pt">Make sure every student leaves with the 12 chords on a Chord Track at 90 BPM and the genre-study page started, so that Class 2 '
    'is all shuffle, rhythm section and melody. Open each project and count the 12 bars with the student before they go.</p></div>'
    '<div class="box"><span class="k">With two or four periods</span><p style="margin:0;font-size:10.6pt"><b>Two classes:</b> Class 1 is the study, the form, the chords and the shuffle; '
    'Class 2 is the rhythm section, the melody, a short chorus 2, the arrangement and short presentations. <b>Four classes:</b> keep Classes 1 and 2, then spend Class 3 on chorus 2 and the arrangement, and '
    'Class 4 on the mix, presentations and reflection.</p></div></div>')
PACING_SIZE = 10.6
TN2_SIZE = 9.6

SHOTS1 = [("pacing", "Pacing guide", "3 class periods, slide by slide"), ("form", "The 12-bar form", "I, IV and V in the right bars"), ("shuffle", "Shuffle", "long and short eighths"),
          ("melody", "Piano-roll charts", "the whole lead line"), ("arrange", "Arrangement", "36 bars, 96 seconds")]     # 120 dpi page shots: the cover mockup and thumbnails 2 and 3
SHOTS2 = [1, 7, 9, 13, 15, 16]
SHOTS3 = [("tn1", "Teacher notes"), ("example", "Worked example"), ("rubric", "Rubric"), ("study", "Genre study"), ("cr", "Call and response"), ("groove", "Groove")]     # 80 dpi page shots for thumbnail 4
PREVIEW_PICKS = ["pacing", "form", "melody", "arrange"]

COVER_A = "A Black History Month genre study"
COVER_C = "Logic Pro · form · shuffle · call and response"
PDF_COVER = dict(a=26, b=64, c=17, art=6.2)
SQ_COVER = dict(a=36, b=136, c=26, art=500, gap=18)
SQ_B_LINES = ["12-Bar", "Blues"]
SQ_SUB = "3 class periods · form, shuffle, call and response"
SQ_HEADS = {1: ("Ready to teach Monday", 76, "Pacing, form, piano-roll charts and the /25 rubric in one PDF", 28),
            2: ("How it works", 80, "Three steps from the chords to a 36-bar blues", 28),
            3: ("Everything inside", 72, f"Teacher notes, rubric, worked example and a {len(SLIDES)}-slide deck", 28)}
SQ_BANDS = {1: "12 bars <em>·</em> 90 BPM <em>·</em> 96 seconds",
            2: "Form <em>·</em> shuffle <em>·</em> call and response",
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





# ================================================================ the teacher pages
def howto_page(n, wm=False):
    parts = [("Teacher pages", "howto", "example", "How to use, overview, setup, pacing, teacher notes, Logic quick reference, worked example"),
             ("Student pages", "study", "reflect", "Genre study, form, shuffle, groove, call and response, melody charts, note lists, arrangement map, "
              "project sheet (3 pages), rubric, vocabulary, feedback planner, reflection page"),
             ("Intro deck (separate file)", None, None, f"{len(SLIDES)} slides, .pptx + PDF, speaker notes on every slide")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{('pages ' + str(D.IX(f)) + '–' + str(D.IX(l))) if f else 'deck'}</td>"
                  f"<td>{u}</td></tr>" for a, f, l, u in parts)
    inner = (f'<div class="cols"><div>'
             f'{D.H2("What this is", True)}'
             f'<p style="font-size:11.4pt;line-height:1.42">A {CLASSES}-class-period genre study and Logic Pro project for high school music technology. Every '
             f'student builds a 12-bar blues in A at 90 BPM: the I, IV and V chords as dominant 7th chords, a shuffle groove, a bass part, and a lead with a call and a response entered in the Piano Roll from original charts. '
             f'They write a second chorus of their own and bounce three choruses, 36 bars and 96 seconds. A genre-study page with sourced facts puts the blues in its history. It is an original Hudson Beat project.</p>'
             f'{D.H2("Quick start")}<ol>'
             f'<li style="margin-bottom:3pt">Read the pacing guide (page {D.IX("pacing")}) and the teacher notes (pages {D.IX("tn1")}–{D.IX("tn2")}).</li>'
             f'<li style="margin-bottom:3pt">Look at the setup page (page {D.IX("setup")}) and the worked example (page {D.IX("example")}).</li>'
             f'<li style="margin-bottom:3pt">Look at the genre-study, form, shuffle, groove, melody and arrangement pages (pages {D.IX("study")}–{D.IX("arrange")}).</li>'
             f'<li style="margin-bottom:3pt">Print the student pages (pages {D.IX("study")}–{D.IX("reflect")}), one set per student.</li>'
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
             f'<li><b>Pace:</b> Class 1 the study, the form and the chords; Class 2 the shuffle, the rhythm section and chorus 1; Class 3 chorus 2, the arrangement and presentations (page {D.IX("pacing")}, which also shows two and four periods).</li>'
             f'<li><b>Occasion:</b> February is Black History Month; the study page works any time (page {D.IX("study")}).</li>'
             f'<li><b>Grading:</b> the rubric, /{RUBRIC_TOTAL}, the average of the student’s and your score (page {D.IX("rubric")}).</li></ul>'
             f'<div class="box" style="margin-top:6pt"><span class="k">In one sentence</span><p style="margin:0;font-size:12pt">Students learn that '
             f'the blues is a form they can count, a feel they can measure and a conversation they can write, and that it grew from a community’s history.</p></div>'
             f'</div></div>')
    return D.page("How to use this resource", "START HERE", "Teacher", inner, n, key="howto")


def overview_page(n, wm=False):
    inner = (f'<div class="cols"><div>'
             f'<div class="box inv" style="margin-bottom:6pt"><span class="k">The project in one line</span><p style="margin:0;font-size:12pt">'
             f'<b>{TITLE}</b> · A genre study · Logic Pro<br>A 12-bar blues in A: form, shuffle feel, call and response, 36 bars at 90 BPM.</p></div>'
             f'{D.H2("What students make")}'
             f'<p style="font-size:11.2pt;line-height:1.42">A 96-second blues in A. The chords A7, D7 and E7 sit on a Chord Track in the 12-bar order; the drums and the bass swing in a shuffle; '
             f'the lead enters in the Piano Roll with a call in two bars and a response in the next two, from original charts that use only the blues scale A C D Eb E G. '
             f'Chorus 2 is the student’s own call and response, and chorus 3 repeats chorus 1 and ends. The master fades out over the last two bars. '
             f'Students hand in a bounced file and the zipped .logicx project, plus the genre-study page and a reflection, then play the piece and take questions.</p>'
             f'{D.H2("What this project reinforces")}<p style="font-size:11.2pt;line-height:1.42">{TN_REINFORCES}</p>'
             f'{D.H2("Standards")}<p style="font-size:11.4pt">Supports the National Core Arts Standards for Music (Music Technology, high school): generating '
             f'and developing ideas (MU:Cr2.1), refining work (MU:Cr3.1), presenting work (MU:Pr6.1) and responding to it (MU:Re7.2); the study page also connects the music to its cultural context (MU:Cn11.0).</p>'
             f'</div><div>'
             f'{D.H2("Goals", True)}<ul>' + "".join(f"<li style='font-size:11.2pt;line-height:1.4'>{g}</li>" for g in GOALS) + '</ul>'
             f'{D.H2("About the occasion and the music")}<div class="box acc-b" style="padding:5pt 9pt"><p style="margin:0 0 3pt;font-size:9.4pt;line-height:1.3">{THEME}</p>'
             f'<p style="margin:0;font-size:9.4pt;line-height:1.3">{D.fill(THEME_NOTE)}</p></div>'
             f'<div class="box" style="margin-top:6pt;padding:5pt 9pt"><span class="k">At a glance</span><p style="margin:0;font-size:10.2pt;line-height:1.38"><b>Grades</b> {GRADES_TEXT}, music technology or music production · '
             f'<b>Length</b> {CLASSES} class periods (two and four also shown) · <b>Software</b> Logic Pro · <b>You supply</b> Macs with Logic Pro and headphones; a MIDI keyboard is optional · '
             f'<b>Assessment</b> rubric, 5 categories scored 1–5, /{RUBRIC_TOTAL} (page {D.IX("rubric")})</p></div>'
             f'</div></div>')
    return D.page("Project overview", "OVERVIEW", "Genre study and project", inner, n, key="overview")


def setup_page(n, wm=False):
    inner = (f'<style>.sb p, .sb li {{ font-size: 11.4pt; line-height: 1.42; margin-bottom: 5pt; }}</style><div class="cols"><div class="big sb">'
             f'{D.H2("You need", True)}<ul>'
             f'<li><b>A Mac with Logic Pro</b> for each student and <b>headphones</b> for everyone. A MIDI keyboard helps but is not needed: the notes are drawn in the Piano Roll.</li>'
             f'<li><b>Logic’s own sounds:</b> a Drummer or a drum kit, a Bass Player or a bass instrument, and a keys or guitar-like instrument for the chords and the lead. Nobody needs to read notation.</li>'
             f'<li><b>A way to look up the facts:</b> a browser or the library, for the sources on the study page. Any recording a student listens to should come from a licensed source you approve.</li>'
             f'<li><b>A place to hand in</b> the .mp3 or .wav files, the zipped .logicx and the reflection.</li>'
             f'<li><b>Printed student pages</b>, one set each (pages {D.IX("study")}–{D.IX("reflect")}).</li></ul>'
             f'{D.H2("Before Class 1")}'
             + "".join(D.chk(c, 13, "font-size:11.4pt;margin-bottom:7pt") for c in [
                 f"Read the form and shuffle pages (pages {D.IX('form')} and {D.IX('shuffle')}) so you can answer ‘which bars are the IV chord?’ and ‘what is a shuffle?’",
                 f"Open Logic and find the Chord Track, a Drummer region and the Piano Roll (see page {D.IX('logicref')}).",
                 f"Check which controls your version shows: the Drummer’s Swing, the Region parameters’ Q-Swing, the Step Sequencer and the Piano Roll’s triplet grid.",
                 f"Read the worked example (page {D.IX('example')}) and decide whether to show it before or after students write chorus 2."]) +
             f'</div><div class="big sb">'
             f'{D.H2("What to watch", True)}'
             f'<p style="font-size:11.2pt">Watch for chords in the wrong bars, a groove that sounds straight, notes outside the blues scale, a call and a response that run together, a chorus 2 copied from a song the student knows, and a mix that clips. {TN_NOTE}</p>'
             f'<div class="box acc-b" style="margin-top:2pt"><span class="k">The occasion and the history</span><p style="margin:0;font-size:10.2pt;line-height:1.38">{D.fill(THEME_NOTE)}</p></div>'
             f'{D.H2("Original music only")}'
             f'<div class="box"><p style="margin:0;font-size:10.2pt;line-height:1.38">{VOICE_NOTE}</p></div>'
             f'<div class="box" style="margin-top:6pt"><span class="k">Sensitive topics and listening</span><p style="margin:0;font-size:10.2pt;line-height:1.38">The blues grew from the experience of African American communities, including hardship, and the facts on the study page are stated plainly. '
             f'Invite respectful discussion, and let students choose which musician to write about. Keep headphone volume at a comfortable level, and take breaks from long listening.</p></div>'
             f'</div></div>')
    return D.page("Setup and what to watch", "SETUP", "Teacher", inner, n, key="setup")


# ================================================================ the student pages
def tempo_rows():
    rows = []
    for bpm in TEMPOS:
        hi = ' class="hi"' if bpm == BPM else ''
        b, e = ("<b>", "</b>") if bpm == BPM else ("", "")
        rows.append(f"<tr{hi}><td>{b}{bpm}{e}</td><td>{dec(bar_len(bpm), 3)}</td><td>{dec(chorus_len(bpm), 3)}</td><td>{b}{dec(piece_len(bpm), 3)}{e}</td></tr>")
    return "".join(rows)


def shuffle_rows():
    rows = []
    for bpm in TEMPOS:
        hi = ' class="hi"' if bpm == BPM else ''
        b, e = ("<b>", "</b>") if bpm == BPM else ("", "")
        rows.append(f"<tr{hi}><td>{b}{bpm}{e}</td><td>{dec(spb(bpm), 3)}</td><td>{dec(straight_s(bpm), 3)}</td><td>{b}{dec(long_s(bpm), 3)}{e}</td><td>{b}{dec(short_s(bpm), 3)}{e}</td><td>{dec(late_s(bpm), 3)}</td></tr>")
    return "".join(rows)


def facts_rows():
    return "".join(f"<tr><td class='l' style='white-space:nowrap'><b>{y}</b></td><td class='l'>{t}</td><td class='l'>{s}</td></tr>" for y, t, s in FACTS)


def study_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 1, part 1: study the roots. The 12-bar blues is a form with a history. The nine facts below each name a source, so you can check them. Then write about one musician in your own words.', 10.2, 3) +
             f'<style>table.sf td {{ font-size: 10.4pt; line-height: 1.22; padding: 3pt 4pt; }}</style><table class="t cc sf" style="margin-top:1pt"><tr><th style="width:11%">When</th><th>The fact</th><th style="width:25%">Where to check it</th></tr>{facts_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 3pt;font-size:8.6pt">Facts are paraphrased from the sources named. Dates and details can differ a little between sources, so check at least one yourself. No recordings or lyrics are included in this kit.</p>'
             f'<div class="box acc-b" style="padding:4pt 9pt;margin-top:2pt"><span class="k">My study</span>'
             + blank_fl([("b", "A musician I chose:"), ("s", None), ("b", "Source I used:"), ("s", None)])
             + blank_fl([("b", "Fact 1, in my own words:"), ("s", None)])
             + blank_fl([("b", "Fact 2, in my own words:"), ("s", None)])
             + blank_fl([("b", "One thing that surprised me:"), ("s", None)])
             + blank_fl([("b", "How this changes the way I will play my blues:"), ("s", None)])
             + '</div>'
             f'<div class="box" style="margin-top:4pt;padding:4pt 9pt"><span class="k">Check my study</span>'
             + "".join(D.chk(c, 11, "font-size:9.8pt;line-height:1.28;margin-bottom:2pt") for c in [
                 "I wrote my facts in my own words and named where I checked them.",
                 "I can say where and roughly when the blues began, and name two people from the table.",
                 "I did not copy a lyric or a melody from any song."]) + '</div>')
    return D.page("Genre study · where the blues comes from", "STUDENT", "Class 1", inner, n, wm, name=True, key="study")


def chord_rows():
    rows = []
    for num, bars in (("I", "1, 2, 3, 4, 7, 8, 11, 12"), ("IV", "5, 6, 10"), ("V", "9")):
        a, e = chord_name(num, "A"), chord_name(num, "E")
        rows.append(f"<tr><td><b>{num}</b></td><td class='l'><b>{a}</b></td><td>{' '.join(chord_notes(num, 'A'))}</td><td>{' '.join(str(m) for m in chord_midi(num, 57, 'A'))}</td>"
                    f"<td class='l'><b>{e}</b></td><td>{' '.join(chord_notes(num, 'E'))}</td><td class='l'>{bars}</td></tr>")
    return "".join(rows)


def form_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 1, part 2: learn the form. A 12-bar blues is three lines of four bars that repeat. In the key of A the chords are the I, IV and V chords, and each one is a dominant 7th chord: A7, D7 and E7.', 10.2, 3) +
             fig(form_body("form page", 1500), 100, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.5"><span class="k">The chords, spelled out (the MIDI notes stack up from A, 57)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Numeral</th><th>In A</th><th>Notes</th><th>MIDI</th><th>In E</th><th>Notes</th><th>Bars</th></tr>{chord_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">A dominant 7th chord is a root, a major third (4 semitones up), a fifth (7) and a minor seventh (10). Count the bars: I has 8, IV has 3 and V has 1, and 8 + 3 + 1 = 12.</p></div>'
             f'<div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">Why dominant 7ths?</span><p style="margin:0;font-size:9.4pt;line-height:1.32">In a major key the 7th chord on the 5th note is the dominant 7th. '
             f'Blues borrows that sound and uses it on I and IV too, which is part of why the blues sounds the way it does.</p></div></div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:4pt"><div class="box" style="padding:5pt 9pt"><span class="k">Two common variations</span><ul style="margin:0">'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:1pt"><b>Quick change:</b> bar 2 is the IV chord (D7) instead of I.</li>'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:0"><b>Turnaround:</b> bar 12 is the V chord (E7), which leads back to bar 1.</li></ul></div>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32">1. Which chord is in bar 9? 2. How many bars of IV are there? '
             f'3. In E, what is the V chord? 4. Which notes are in D7?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. E7 (V). 2. Three (bars 5, 6 and 10). 3. B7. 4. D F# A C.</p></div></div>'
             f'<div class="box acc-b" style="margin-top:4pt;padding:4pt 9pt"><span class="k">My chord chart</span>'
             + blank_fl([("b", "My key:"), ("s", "0.6in"), ("b", "My I chord:"), ("s", "0.8in"), ("b", "IV:"), ("s", "0.8in"), ("b", "V:"), ("s", "0.8in"), ("b", "Tempo:"), ("s", "0.6in"), ("b", "BPM")])
             + blank_fl([("b", "Bars 1–4:"), ("s", None), ("b", "Bars 5–8:"), ("s", None), ("b", "Bars 9–12:"), ("s", None)])
             + '</div>'
             f'<div class="box" style="margin-top:4pt;padding:4pt 9pt"><span class="k">Check my chords</span>'
             + "".join(D.chk(c, 11, "font-size:9.8pt;line-height:1.28;margin-bottom:2pt") for c in [
                 "My Chord Track shows 12 bars: four of I, two of IV, two of I, then V, IV, I, I.",
                 "I can name the four notes of each chord and say which is the minor seventh.", "I counted the 12 bars aloud while the chords played."]) + '</div>')
    return D.page("Form page · the 12 bars and their chords", "STUDENT", "Class 1", inner, n, wm, name=True, key="form")


def shuffle_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 2: set the shuffle. Straight eighths split a beat in half. A shuffle splits it in the ratio 2 to 1, like the first and third notes of a triplet, so each beat is a long note and a short one. '
                'A bar of 4/4 holds 12 of these thirds of a beat, and a chorus holds 144.', 10.2, 3) +
             fig(swing_body("swing page", 1500), 100, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:5pt 9pt;flex:1.1"><span class="k">The formulas</span>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt"><b>Beat</b> = 60 ÷ BPM s · <b>Straight eighth</b> = 30 ÷ BPM · <b>Long note</b> = 2/3 of a beat = 40 ÷ BPM · <b>Short note</b> = 1/3 of a beat = 20 ÷ BPM</p>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt"><b>Later than straight</b> = 2/3 − 1/2 = 1/6 of a beat = 10 ÷ BPM · <b>Bar</b> = 240 ÷ BPM · <b>Chorus</b> = 2880 ÷ BPM · <b>36 bars</b> = 8640 ÷ BPM</p>'
             f'<p style="margin:0;font-size:9.4pt"><b>At 90 BPM:</b> a beat is 0.667 s, the long note 0.444 s, the short note 0.222 s, a bar 2.667 s, a chorus 32 s and 36 bars 96 s.</p></div>'
             f'<div class="box" style="padding:5pt 9pt;flex:.9"><span class="k">Three ways to set it in Logic</span><ul style="margin:0">'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:1pt"><b>Piano Roll:</b> set the grid to a triplet value and put the off-beat on the third step.</li>'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:1pt"><b>Region parameters:</b> Quantize, then the Q-Swing slider, if your version shows it.</li>'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:0"><b>Drummer:</b> the Swing control in the Drummer Editor, if your version has it.</li></ul></div></div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:4pt"><div style="flex:1.25"><span class="k">Shuffle times in seconds (the shaded row is this project)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>BPM</th><th>Beat</th><th>Straight eighth</th><th>Long</th><th>Short</th><th>Later than straight</th></tr>{shuffle_rows()}</table></div>'
             f'<div style="flex:1"><span class="k">Bar, chorus and piece (s)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>BPM</th><th>Bar</th><th>Chorus (12 bars)</th><th>36 bars</th></tr>{tempo_rows()}</table></div></div>'
             f'<p class="small" style="margin:1pt 0 2pt;font-size:8.6pt">Seconds to 3 decimals; a 5 rounds up. Do not add swing to notes you placed on a triplet grid: they already swing.</p>'
             f'<div class="box" style="margin-top:2pt;padding:4pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 1pt;font-size:9.4pt;line-height:1.3">1. How long is the long note at 120 BPM? 2. How long is a bar at 100 BPM? '
             f'3. How long is a chorus at 100 BPM? 4. How many seconds later than straight does the shuffled off-beat arrive at 90 BPM?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 0.333 s (40 ÷ 120). 2. 2.4 s (240 ÷ 100). 3. 28.8 s (12 × 2.4). 4. 0.111 s (10 ÷ 90).</p></div>'
             f'<div class="box acc-b" style="margin-top:4pt;padding:4pt 9pt"><span class="k">My shuffle</span>'
             + blank_fl([("b", "My tempo:"), ("s", "0.6in"), ("b", "BPM. Long note:"), ("s", "0.8in"), ("b", "s. Short note:"), ("s", "0.8in"), ("b", "s")])
             + blank_fl([("b", "I set the swing with:"), ("s", None), ("b", "It sounds:"), ("s", "1.4in")]) + '</div>')
    return D.page("Shuffle page · long and short eighths", "STUDENT", "Class 2", inner, n, wm, name=True, key="shuffle")


def bass_rows():
    rows = []
    for num in ("I", "IV", "V"):
        letter = KEYS[KEY][num]
        r = BASS_ROOT[letter]
        rows.append(f"<tr><td><b>{num}</b></td><td class='l'><b>{chord_name(num)}</b></td><td>{r}</td><td class='l'>{' '.join(boogie_names(letter))}</td><td class='l'>{' '.join(str(r + i) for i in BOOGIE)}</td></tr>")
    return "".join(rows)


def groove_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 3: build the rhythm section. A shuffle needs the drums and the bass to swing together. Here is one bar of a drum pattern on a triplet grid, and a boogie bass pattern that follows the chords. '
                'You may use a Drummer and a Bass Player instead; the patterns show what to listen for.', 10.2, 3) +
             f'<span class="k" style="margin-top:1pt">One bar of the drum shuffle (12 steps, three to a beat)</span>' + fig(drum_body("drum page", 1500), 100, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.35"><span class="k">The boogie bass pattern (root, 3rd, 5th, 6th, minor 7th, then back down)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Chord</th><th>Plays</th><th>Root (MIDI)</th><th>Eight shuffled eighths</th><th>MIDI notes</th></tr>{bass_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Pattern: 0, 4, 7, 9, 10, 9, 7, 4 semitones above the root. The eight notes sit at thirds 1, 3, 4, 6, 7, 9, 10 and 12 of each bar: long, short, long, short…</p></div>'
             f'<div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">Drummer or Step Sequencer</span><ul style="margin:0">'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:1pt">Drummer: choose a style, keep the pattern simple and look for the Swing control.</li>'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:1pt">Step Sequencer: click the hits from the grid; use its swing or a triplet rate, if your version offers one.</li>'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:0">Bass Player: follows the Chord Track, if your version has it.</li></ul></div></div>'
             f'<div class="box" style="margin-top:4pt;padding:5pt 9pt"><span class="k">Make it your own</span><p style="margin:0;font-size:9.8pt;line-height:1.34">Try one change at a time: leave out the kick in bars 1–2, add a snare fill in bar 12, play the bass on beats 1 and 3 only in chorus 1 and the full pattern in chorus 2. Write the change you made and why.</p>'
             + blank_fl([("b", "My change:"), ("s", None)]) + blank_fl([("b", "Why:"), ("s", None)]) + '</div>'
             f'<div class="box acc-b" style="margin-top:4pt;padding:4pt 9pt"><span class="k">Check my groove</span>'
             + "".join(D.chk(c, 11, "font-size:9.8pt;line-height:1.28;margin-bottom:2pt") for c in [
                 "The hi-hat plays long-short on every beat, the snare is on beats 2 and 4 and the kick on 1 and 3.",
                 "My bass follows the chords: A in bars 1–4, D in bars 5–6, and so on.", "Drums and bass swing together, and I can hear it with the lead muted."]) + '</div>')
    return D.page("Groove page · drums and bass", "STUDENT", "Class 2", inner, n, wm, name=True, key="groove")


def scale_rows():
    return "".join(f"<tr><td><b>{nm}</b></td><td>{deg}</td><td class='l'>{what}</td><td>{[m for m in (57, 60, 62, 63, 64, 67) if BLUES[m % 12] == nm][0]}</td></tr>" for nm, deg, what in BLUES_DEG)


def cr_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 4, part 1: call and response. A call is a phrase that asks; a response is a phrase that answers. The lead plays the call in two bars, then the response answers in the next two. '
                'Here are the first four bars of chorus 1: the call in bars 1–2 and the response in bars 3–4.', 10.2, 3) +
             fig(roll_body("roll cr", 1, 4, CALL_A + RESP_A1, 1500), 100, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:.9"><span class="k">The A blues scale</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Note</th><th>Degree</th><th>Name</th><th>MIDI</th></tr>{scale_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">The minor pentatonic is the same without Eb. Logic labels MIDI 60 as C3.</p></div>'
             f'<div style="flex:1.1"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">The lead’s pattern: A A B</span><p style="margin:0;font-size:9.4pt;line-height:1.32">Bars 1–2: <b>call A</b>; bars 3–4: response 1. Bars 5–6: call A again; bars 7–8: response 2. '
             f'Bars 9–10: a new <b>call B</b>, higher, over E7 and D7; bars 11–12: the response that ends on A.</p></div>'
             f'<div class="box" style="margin-top:4pt;padding:5pt 9pt"><span class="k">What makes a good response</span><ul style="margin:0">'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:1pt">It answers the call: it can echo the call, turn it upside down or go lower.</li>'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:1pt">It ends on A, the root, so the chorus feels finished.</li>'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:0">It starts after a gap: the second half of the call’s last bar stays empty.</li></ul></div></div></div>'
             f'<div class="box" style="margin-top:4pt;padding:5pt 9pt"><span class="k">Listen and describe</span><p style="margin:0 0 2pt;font-size:9.8pt;line-height:1.34">Play bars 1–4 with the groove and finish the sentences.</p>'
             + blank_fl([("b", "The call sounds like it is asking:"), ("s", None)])
             + blank_fl([("b", "The response answers by:"), ("s", None)])
             + blank_fl([("b", "The blue note, Eb, sounds:"), ("s", None)]) + '</div>'
             f'<div class="box acc-b" style="margin-top:4pt;padding:4pt 9pt"><span class="k">Check my call and response</span>'
             + "".join(D.chk(c, 11, "font-size:9.8pt;line-height:1.28;margin-bottom:2pt") for c in [
                 "My call fills bars 1–2 and my response fills bars 3–4, with a gap between them.",
                 "Every note is in the A blues scale: A, C, D, Eb, E or G.", "I can point to the call and the response on the chart and in my project."]) + '</div>')
    return D.page("Call and response page", "STUDENT", "Class 2", inner, n, wm, name=True, key="cr")


def melody_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 4, part 2: the whole lead line. These two charts hold every note of chorus 1, a system of six bars each. Each column is a third of a beat (the dot is the middle third, the &amp; the swung off-beat), '
                'each row a pitch with its MIDI note number; blue notes are calls and white notes are responses. Logic’s Piano Roll labels MIDI 60 as C3. The melody is original to this kit.', 10.0, 2) +
             f'<span class="k" style="margin-top:1pt">Bars 1–6</span>' + fig(roll_body("roll page 1", 1, 6, MELODY, 1500), 100, 1) +
             f'<span class="k" style="margin-top:1pt">Bars 7–12</span>' + fig(roll_body("roll page 2", 7, 12, MELODY, 1500), 100, 2) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:4pt 9pt"><span class="k">How to read the chart</span><p style="margin:0;font-size:9.2pt;line-height:1.3">The left edge of a note is when it starts; its length is how many columns it covers. '
             f'A long eighth covers 2 columns, a short eighth 1, a quarter note 3, a dotted half note 9. The chord above each bar tells you what the groove and the chords are playing.</p></div>'
             f'<div class="box" style="padding:4pt 9pt"><span class="k">Check my lead</span>'
             + "".join(D.chk(c, 11, "font-size:9.2pt;line-height:1.26;margin-bottom:1pt") for c in [
                 "My notes sit where the chart puts them.", "Each response ends on A.", "I played it with the chords and the shuffle."]) + '</div></div>')
    return D.page("Melody page · the charts for chorus 1", "STUDENT", "Class 2", inner, n, wm, name=True, key="melody")


def note_rows():
    out = []
    for nm, bars, notes, base in PHRASES:
        txt = " · ".join(note_text(x) for x in notes)
        out.append(f'<div class="box" style="padding:3pt 8pt;margin-bottom:3pt"><p style="margin:0;font-size:8.8pt;line-height:1.34"><b style="font-family:Oswald;text-transform:uppercase">{nm}</b> ({bars}, {len(notes)} notes): {txt}</p></div>')
    return "".join(out)


def notes_page(n, wm=False):
    inner = (CSS_CC +
             P_('Steps 4 and 5: the note lists and chorus 2. Each note is written as bar.beat.third, then the pitch name and MIDI number, then its length in thirds in brackets. For example, 1.2.3 means bar 1, beat 2, third 3: the swung off-beat. '
                'Bars 5–6 repeat call A from bars 1–2 with every note 48 thirds (4 bars) later.', 9.8, 3) +
             note_rows() +
             f'<span class="k" style="margin-top:3pt">Step 5: write chorus 2 yourself (a call in bars 1–2 and a response in bars 3–4 of your chorus; use it in all three places)</span>'
             f'<div style="margin:0 0 2pt">{D.body_svg(roll_body("roll blank", 1, 4, None, 1500, count=True, chords=False))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:4pt 9pt"><span class="k">Rules for chorus 2</span><ul style="margin:0">'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:1pt">Use only A, C, D, Eb, E and G.</li>'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:1pt">The call fills bars 1–2 and leaves the last half bar empty.</li>'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:1pt">The response fills bars 3–4 and ends on A.</li>'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:0">Put every start on a third: 1, 2 or 3 of a beat.</li></ul></div>'
             f'<div class="box" style="padding:4pt 9pt"><span class="k">My notes</span>'
             + blank_fl([("b", "Call:"), ("s", None)]) + blank_fl([("b", ""), ("s", None)]) + blank_fl([("b", "Response:"), ("s", None)]) + blank_fl([("b", ""), ("s", None)]) + '</div></div>')
    return D.page("Note lists · chorus 1 and your chorus 2", "STUDENT", "Classes 2–3", inner, n, wm, name=True, key="notes")


def section_rows():
    rows = []
    what = ["The head: the charted calls and responses", "Your own call and response", "The head again, then the ending"]
    for (nm, a, b), w in zip(SECTIONS, what):
        s0, s1 = bar_range_s(a, b)
        rows.append(f"<tr><td class='l'><b>{nm.split(' · ')[0].title()}</b></td><td>{a}–{b}</td><td>{fmt(s0)} to {fmt(s1)}</td><td class='l'>{w}</td></tr>")
    return "".join(rows)


def arrange_page(n, wm=False):
    mine = "".join("<tr><td style='height:14pt'></td><td></td><td></td><td></td></tr>" for _ in range(3))
    inner = (CSS_CC +
             P_(f'Step 6: arrange, mix and bounce. At {BPM} BPM a bar lasts 240 ÷ 90 = 2.667 seconds, a 12-bar chorus lasts 32 seconds and three choruses, 36 bars, last 96 seconds. '
                f'The chords, the drums and the bass play all the way through; the lead is the call and the response; the master fades out at the end.', 10.2, 3) +
             f'<div style="margin:0 0 3pt">{D.body_svg(map_body(1600, "map page"))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.3"><span class="k">Where each chorus starts and ends</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Chorus</th><th>Bars</th><th>Seconds</th><th>What plays</th></tr>{section_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Start of bar b = (b − 1) × 240 ÷ 90 s. Bar 13 starts at 32 s and bar 25 at 64 s.</p></div>'
             f'<div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">Automation plan</span><ul style="margin:0">'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:1pt">Press A to show automation and choose Volume on the master or the Stereo Out.</li>'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:1pt">Draw the fade-out over bars 35–36, from 90.667 s to 96 s (bar 35 starts at 90.667 s).</li>'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:0">Add one more move, such as bringing the lead up in chorus 2.</li></ul></div></div>'
             f'<span class="k" style="margin-top:3pt">My three choruses (my tempo: ________ BPM, 36 bars: ________ s)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:20%">Chorus</th><th>Bars</th><th>What plays</th><th>Starts at (s)</th></tr>{mine}</table>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div class="box" style="padding:5pt 9pt"><span class="k">Reading the map</span><p style="margin:0;font-size:9.8pt;line-height:1.34">The top row shows the chord of every bar: white is I, light blue is IV and dark blue is V. '
             f'Drums, bass and chords play in all three choruses. The blue blocks are the calls and the white blocks the responses: three of each in every chorus, in bars 1–2, 5–6 and 9–10 for the calls and 3–4, 7–8 and 11–12 for the responses.</p></div>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Ideas to try (pick one)</span><ul style="margin:0"><li style="font-size:9.8pt;line-height:1.3;margin-bottom:1pt">Play the bass on beats 1 and 3 only in chorus 1 and the full pattern later.</li>'
             f'<li style="font-size:9.8pt;line-height:1.3;margin-bottom:1pt">Bring the lead up by 2 dB in chorus 2 with automation.</li>'
             f'<li style="font-size:9.8pt;line-height:1.3;margin-bottom:0">Use a quick change (D7 in bar 2) in chorus 3.</li></ul></div></div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">Mix</span>'
             + "".join(D.chk(c, 11, "font-size:9.6pt;line-height:1.28;margin-bottom:2pt") for c in [
                 "I can hear the lead, the drums, the bass and the chords.", "The master’s peaks stay below 0 dBFS.", "The fade-out starts at bar 35."]) + '</div>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Bounce</span>'
             + "".join(D.chk(c, 11, "font-size:9.6pt;line-height:1.28;margin-bottom:2pt") for c in [
                 "The bounce runs bars 1–36, about 96 seconds at 90 BPM.", "MP3 or WAV bounced, and the .logicx zipped.", f"Both files named {FILE_NAME}."]) + '</div></div>')
    return D.page("Arrangement page · three choruses", "STUDENT", "Class 3", inner, n, wm, name=True, key="arrange")


# ================================================================ worked example (1 page)
def example_page(n, wm=False):
    qs = " ".join(f"{i + 1}. {q}" for i, q in enumerate(EX_QUESTIONS))
    rows = [("Key and tempo", "A, 90 BPM, 4/4; a bar is 2.667 s"), ("Chords", "A7 bars 1–4, D7 5–6, A7 7–8, E7 9, D7 10, A7 11–12"), ("Shuffle", "Drummer swing for the drums, the lead on a triplet grid; long 0.444 s, short 0.222 s"),
            ("Bass", "The boogie pattern: A C# E F# G F# E C#, then the same shape on D and E"), ("Lead, chorus 1", "The charted calls and responses, pages " + str(pg("melody")) + " and " + str(pg("notes"))),
            ("Chorus 2", "My own call (G A C A G E D E C) and response (E D C A C A), shown below"), ("Chorus 3", "Repeats chorus 1 and ends on A"), ("Automation", "Master fade-out over bars 35–36, 90.667 s to 96 s")]
    srows = "".join(f"<tr><td class='l'><b>{a}</b></td><td class='l'>{b}</td></tr>" for a, b in rows)
    inner = (CSS_CC +
             f'<p style="margin:0 0 5pt;font-size:10.4pt">An <b>invented plan on paper</b>: a student’s plan for a 12-bar blues in A at {BPM} BPM and the chorus 2 they wrote. No audio is included. Student projects will differ.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box"><span class="k">1 · A weak plan</span><p style="margin:0;font-size:10.4pt">{EX_WEAK}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.4pt">It has no key, tempo, chords or call and response, and it copies a tune someone else made.</p></div>'
             f'<div class="box acc-b"><span class="k">2 · A clear plan</span><p style="margin:0;font-size:8.8pt;line-height:1.3">{EX_STRONG}</p></div></div>'
             f'{D.H2("3 · The settings and the parts")}'
             f'<table class="t cc" style="font-size:9.4pt"><tr><th style="width:24%">Part</th><th>The model’s choice</th></tr>{srows}</table>'
             f'{D.H2("4 · The student’s chorus 2: a call and a response")}'
             f'<div style="width:84%;margin:0 auto 2pt">{D.body_svg(roll_body("roll ex", 1, 4, EX_CALL + EX_RESP, 1500, chords=False))}</div>'
             f'<p style="margin:0;font-size:9.4pt;line-height:1.32">The call: ' + " · ".join(note_text(x) for x in EX_CALL) + f'. The response: ' + " · ".join(note_text(x) for x in EX_RESP) +
             f'. Every note is in the A blues scale, the call leaves the second half of bar 2 empty, and the response ends on A.</p>'
             f'<p style="margin:4pt 0 0;font-size:9.4pt;line-height:1.32"><b>5 · Feedback questions (invented):</b> {qs}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.4pt;line-height:1.32"><b>6 · Why these choices:</b> in this plan, {EX_NOTE}. Chorus 1 runs 0 to 32 s, chorus 2 32 to 64 s and chorus 3 64 to 96 s.</p>')
    return D.page("Worked example · the plan, the chorus 2 and the timings", "EXAMPLE", "Teacher", inner, n, wm, ak=True, key="example")


PAGES = {"howto": howto_page, "overview": overview_page, "setup": setup_page, "example": example_page,
         "study": study_page, "form": form_page, "shuffle": shuffle_page, "groove": groove_page, "cr": cr_page, "melody": melody_page, "notes": notes_page, "arrange": arrange_page}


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




# ================================================================ the checks
BADGE = {"study": "Class 1", "form": "Class 1", "shuffle": "Class 2", "groove": "Class 2", "cr": "Class 2", "melody": "Class 2", "notes": "Classes 2–3",
         "arrange": "Class 3", "present": f"Classes {CLASSES - 1}–{CLASSES}"}
EXPECT_STEP = {"study": {1}, "form": {1}, "shuffle": {2}, "groove": {3}, "cr": {4}, "melody": {4}, "notes": {4, 5}, "arrange": {6}}
# hand-typed expectations, worked out on paper before the code
# BPM: bar, chorus of 12 bars, 36 bars (seconds)
WANT_TEMPO = {80: ("3.000", "36.000", "108.000"), 90: ("2.667", "32.000", "96.000"), 100: ("2.400", "28.800", "86.400"), 110: ("2.182", "26.182", "78.545"), 120: ("2.000", "24.000", "72.000")}
# BPM: beat, straight eighth, long (2/3), short (1/3), later than straight (1/6 of a beat)
WANT_SHUF = {80: ("0.750", "0.375", "0.500", "0.250", "0.125"), 90: ("0.667", "0.333", "0.444", "0.222", "0.111"), 100: ("0.600", "0.300", "0.400", "0.200", "0.100"),
             110: ("0.545", "0.273", "0.364", "0.182", "0.091"), 120: ("0.500", "0.250", "0.333", "0.167", "0.083")}
WANT_FORM = ["I", "I", "I", "I", "IV", "IV", "I", "I", "V", "IV", "I", "I"]
WANT_CHORDS = {("A", "I"): ("A7", "A C# E G"), ("A", "IV"): ("D7", "D F# A C"), ("A", "V"): ("E7", "E G# B D"),
               ("E", "I"): ("E7", "E G# B D"), ("E", "IV"): ("A7", "A C# E G"), ("E", "V"): ("B7", "B D# F# A")}
WANT_MIDI_A = {"I": [57, 61, 64, 67], "IV": [62, 66, 69, 72], "V": [64, 68, 71, 74]}
WANT_BOOGIE = {"A": "A C# E F# G F# E C#", "D": "D F# A B C B A F#", "E": "E G# B C# D C# B G#"}
SLIDE_PAGE_REFS = ((5, "study"), (6, "study"), (7, "form"), (8, "logicref"), (9, "shuffle"), (10, "logicref"), (11, "groove"), (12, "cr"), (13, "melody"), (13, "notes"), (14, "notes"), (15, "arrange"), (16, "notes"))
NEGATIONS = ("not", "no ", "never", "nor ", "n’t", "without", "none")


def svg_count(svg, cls):
    return len(re.findall(rf'class="{cls}"', svg))


def melody_errors(notes, windows, label, resp_end_ok=True):
    """Every note: a legal length, in the A blues scale, inside one window, no overlap with the next; each response window ends with an A."""
    errs = []
    ns = sorted(notes)
    for i, (s, d, p) in enumerate(ns):
        if p % 12 not in BLUES:
            errs.append(f"{label}: note {note_text((s, d, p))} is not in the A blues scale")
        if d not in (1, 2, 3, 6, 9):
            errs.append(f"{label}: note {note_text((s, d, p))} has an odd length")
        if not ROLL_LO <= p <= ROLL_HI:
            errs.append(f"{label}: note {note_text((s, d, p))} is outside the chart's rows")
        win = [w for w in windows if w[0] <= s < w[1]]
        if len(win) != 1 or s + d > win[0][1]:
            errs.append(f"{label}: note {note_text((s, d, p))} is not inside one call or response window")
        if i + 1 < len(ns) and s + d > ns[i + 1][0]:
            errs.append(f"{label}: note {note_text((s, d, p))} overlaps the next note")
    return errs


def verify_content():
    errs = []
    counts = dict(goals=(GOALS, 4), vocab=(VOCAB, 8), reqs=(REQS, 7), steps=(STEPS, 7), tips=(TIPS, 4), check=(CHECK, 6),
                  rubric=(RUBRIC, 5), struggles=(STRUGGLES, 4), resources=(RESOURCES, 5), slides=(SLIDES, 20), plan=(PLAN, 25),
                  logic=(LOGIC_REF, 9), sections=(SECTIONS, 3), lanes=(LANES, 3), facts=(FACTS, 9), phrases=(PHRASES, 5), steps_names=(STEP_NAMES, 7))
    for nm, (lst, nexp) in counts.items():
        if len(lst) != nexp:
            errs.append(f"{nm}: {len(lst)} items, expected {nexp}")
    if RUBRIC_TOTAL != 25 or LEVELS != [1, 2, 3, 4, 5] or len(RUBRIC_SHORT) != 5 or len(RUBRIC) * max(LEVELS) != RUBRIC_TOTAL:
        errs.append("rubric is /25, levels 1-5")
    if FILE_NAME not in CHECK[2]:
        errs.append("file name format must be on the checklist")
    # ---- the form
    if FORM != WANT_FORM or len(FORM) != 12:
        errs.append("the 12-bar form must be I I I I IV IV I I V IV I I")
    if (FORM.count("I"), FORM.count("IV"), FORM.count("V")) != (8, 3, 1):
        errs.append("form counts: 8 bars of I, 3 of IV, 1 of V")
    if TOTAL_BARS != 36 or CHORUSES * CHORUS_BARS != 36:
        errs.append("36 bars = 3 choruses of 12")
    # ---- the chords, spelled and hand-typed; a dominant 7th is 0, 4, 7, 10 semitones above the root
    for (key, num), (nm, notes) in WANT_CHORDS.items():
        if chord_name(num, key) != nm or " ".join(chord_notes(num, key)) != notes:
            errs.append(f"chord {num} in {key}: {chord_name(num, key)} {' '.join(chord_notes(num, key))}, expected {nm} {notes}")
    for num, want in WANT_MIDI_A.items():
        if chord_midi(num, 57, "A") != want:
            errs.append(f"MIDI notes of {num}: {chord_midi(num, 57, 'A')}, expected {want}")
    # ---- the timing and the shuffle tables: exact fractions, an independent float method, and hand-typed values
    for bpm in TEMPOS:
        beat = 60 / bpm
        flo = (dec(240 / bpm, 3), dec(2880 / bpm, 3), dec(8640 / bpm, 3))
        got = (dec(bar_len(bpm), 3), dec(chorus_len(bpm), 3), dec(piece_len(bpm), 3))
        if got != WANT_TEMPO[bpm] or flo != WANT_TEMPO[bpm]:
            errs.append(f"timing at {bpm} BPM: {got}, hand-typed {WANT_TEMPO[bpm]}")
        if abs(float(bar_len(bpm)) - 4 * beat) > 1e-9 or abs(float(piece_len(bpm)) - 36 * 4 * beat) > 1e-9:
            errs.append(f"timing at {bpm} BPM: the float check disagrees")
        sh = tuple(dec(x, 3) for x in (spb(bpm), straight_s(bpm), long_s(bpm), short_s(bpm), late_s(bpm)))
        if sh != WANT_SHUF[bpm]:
            errs.append(f"shuffle at {bpm} BPM: {sh}, hand-typed {WANT_SHUF[bpm]}")
        if long_s(bpm) + short_s(bpm) != spb(bpm) or long_s(bpm) != 2 * short_s(bpm) or long_s(bpm) - straight_s(bpm) != late_s(bpm):
            errs.append(f"shuffle at {bpm} BPM: long + short must be a beat, long = 2 x short, lateness = long - straight")
    if piece_len(BPM) != 96 or chorus_len(BPM) != 32:
        errs.append("at 90 BPM a chorus is 32 s and 36 bars are 96 s")
    # ---- the melody
    errs += melody_errors(CALL_A, CALL_WINDOWS[:1], "call A")
    errs += melody_errors(RESP_A1, RESP_WINDOWS[:1], "response 1")
    errs += melody_errors(RESP_A2, RESP_WINDOWS[1:2], "response 2")
    errs += melody_errors(CALL_B, CALL_WINDOWS[2:], "call B")
    errs += melody_errors(RESP_B, RESP_WINDOWS[2:], "response 3")
    errs += melody_errors(MELODY, CALL_WINDOWS + RESP_WINDOWS, "chorus 1")
    if len(MELODY) != 9 + 8 + 9 + 6 + 11 + 7 or [len(p[2]) for p in PHRASES] != [9, 8, 6, 11, 7]:
        errs.append("melody note counts: 9, 8, 9, 6, 11, 7 (50) and the note lists 9, 8, 6, 11, 7 (41)")
    for nm, bars, notes, base in PHRASES:
        last = sorted(notes)[-1]
        if nm.startswith("Response") and last[2] % 12 != 9:
            errs.append(f"{nm}: a response ends on A")
        if nm.startswith("Call") and last[2] % 12 == 9 and nm != "Call A":
            pass
        if min(s for s, _, _ in notes) < base or max(s + d for s, d, _ in notes) > base + 24:
            errs.append(f"{nm}: notes outside its two bars")
    if [(s - 48, d, p) for s, d, p in CALL_A2] != CALL_A:
        errs.append("bars 5-6 repeat call A")
    if not any(p % 12 == 3 for _, _, p in MELODY):
        errs.append("the blue note Eb must appear")
    errs += melody_errors(EX_CALL, [(0, 24)], "example call") + melody_errors(EX_RESP, [(24, 48)], "example response")
    if sorted(EX_RESP)[-1][2] % 12 != 9:
        errs.append("the example response ends on A")
    if max(s + d for s, d, _ in EX_CALL) > 18:
        errs.append("the example call leaves the second half of bar 2 empty")
    if note_pos(0) != "1.1.1" or note_pos(14) != "2.1.3" or note_pos(143) != "12.4.3" or note_pos(99) != "9.2.1" or note_pos(105) != "9.4.1":
        errs.append("note positions bar.beat.third")
    # ---- the bass and the drums
    for letter, want in WANT_BOOGIE.items():
        if " ".join(boogie_names(letter)) != want:
            errs.append(f"boogie bass on {letter}: {' '.join(boogie_names(letter))}, expected {want}")
    if sum(d for _, d in BOOGIE_T) != 12 or [s for s, _ in BOOGIE_T] != DRUMS["HI-HAT"] or any(a + d != b for (a, d), (b, _) in zip(BOOGIE_T, BOOGIE_T[1:])):
        errs.append("the bass pattern fills one bar of 12 thirds as long-short pairs, on the hi-hat's steps")
    if [len(v) for v in DRUMS.values()] != [8, 2, 2] or DRUMS["SNARE"] != [3, 9] or DRUMS["KICK"] != [0, 6]:
        errs.append("drum shuffle: 8 hi-hat steps, snare on beats 2 and 4, kick on beats 1 and 3")
    for num in KEYS["A"]:
        if BASS_ROOT[KEYS["A"][num]] % 12 != PCS[KEYS["A"][num]]:
            errs.append("bass roots must be the chord roots")
    # ---- the arrangement
    if [(a, b) for _, a, b in SECTIONS] != [(1, 12), (13, 24), (25, 36)] or CALL_BARS != [(1, 2), (5, 6), (9, 10)] or RESP_BARS != [(3, 4), (7, 8), (11, 12)]:
        errs.append("arrangement sections, calls and responses")
    for (a, b), (c, d) in zip(CALL_BARS, RESP_BARS):
        if c != b + 1:
            errs.append("each response follows its call")
    # ---- drawings recounted from the data
    svg = D.body_svg(map_body(1600, "recount"))
    for cls, want in (("call", 9), ("resp", 9), ("chorus", 3), ("cbar", 36), ("drums", 3), ("bass", 3), ("level", 1)):
        if svg_count(svg, cls) != want:
            errs.append(f"arrangement map: {svg_count(svg, cls)} '{cls}' shapes, expected {want}")
    fsvg = D.body_svg(form_body("recount form"))
    if svg_count(fsvg, "bar") != 12 or [m for m in re.findall(r'class="romnum">(\w+)<', fsvg)] != WANT_FORM:
        errs.append("form diagram: 12 bars with the Roman numerals of the form")
    if [m for m in re.findall(r'class="chordname">(\w+)<', fsvg)] != [chord_name(x) for x in WANT_FORM]:
        errs.append("form diagram: the chord of every bar")
    r1 = D.body_svg(roll_body("recount r1", 1, 6, MELODY))
    r2 = D.body_svg(roll_body("recount r2", 7, 12, MELODY))
    if svg_count(r1, "pn") != sum(1 for s, _, _ in MELODY if s < 72) or svg_count(r2, "pn") != sum(1 for s, _, _ in MELODY if s >= 72) or svg_count(r1, "pn") + svg_count(r2, "pn") != len(MELODY):
        errs.append("piano-roll charts: every note drawn once")
    if [m for m in re.findall(r'class="chordname">(\w+)<', r1)] != [chord_name(x) for x in WANT_FORM[:6]]:
        errs.append("piano-roll chart: the chord of every bar")
    ssvg = D.body_svg(swing_body("recount swing"))
    if (svg_count(ssvg, "straight"), svg_count(ssvg, "long"), svg_count(ssvg, "short")) != (8, 4, 4):
        errs.append("shuffle drawing: 8 straight, 4 long and 4 short notes")
    dsvg = D.body_svg(drum_body("recount drums"))
    if svg_count(dsvg, "hit") != 12:
        errs.append("drum drawing: 12 hits")
    # ---- the facts
    for y, t, s in FACTS:
        if not s.strip() or len(t) < 40:
            errs.append(f"fact {y}: needs a sentence and a source")
    allfacts = " ".join(t for _, t, _ in FACTS)
    for need in ("Mississippi Delta", "Handy", "1914", "St. Louis Blues", "public domain", "Bessie Smith", "February 1923", "Robert Johnson", "29 songs", "1938", "Negro History Week", "1926", "Gerald Ford", "1976", "Deep South"):
        if need not in allfacts:
            errs.append(f"facts must say '{need}'")
    for bad in ("invented", "first blues", "Father of the Blues", "oldest"):
        if bad in allfacts:
            errs.append(f"facts: do not state '{bad}' (not certain)")
    # ---- art
    hero = os.path.join(HERE, "art", "hero.png")
    if not os.path.exists(hero):
        errs.append("art/hero.png missing")
    else:
        x0, y0, x1, y1 = alpha_bbox(hero)
        if x0 - HX < 38 or y0 - HY < 38 or HX + HW - x1 < 38 or HY + HH - y1 < 38:
            errs.append(f"hero: drawn area {(x0, y0, x1, y1)} is not inside the viewBox with 38+ units of padding")
    for nm, txt in (("TITLE", TITLE), ("LISTING_TITLE", LISTING_TITLE)):
        if re.search(r"black history|february|valentine|winter|mlk|christmas", txt, re.I):
            errs.append(f"{nm} must not carry a seasonal word")
    return errs


COUNT_WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "eight": 8, "twelve": 12}


def count_claim_errors(texts):
    """Every stated number of bars, choruses, calls or facts equals the data."""
    errs = []
    allowed_bars = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 24, 35, 36}
    for label, t in texts:
        for m in re.finditer(r"(?<![\d.–])\b(\d+) bars\b", t):
            if int(m.group(1)) not in allowed_bars:
                errs.append(f"{label}: '{m.group(0)}' is not a bar count from the plan")
        for m in re.finditer(r"\b(\d+) choruses\b", t):
            if int(m.group(1)) not in (2, 3, 4):
                errs.append(f"{label}: '{m.group(0)}' but the piece has 3 choruses")
        for m in re.finditer(r"\b(\d+) facts\b|\b(Nine|nine) facts\b", t):
            if m.group(1) and int(m.group(1)) != 9:
                errs.append(f"{label}: '{m.group(0)}' but the table has 9 facts")
    return errs


def verify_outputs(flat, stext, notes):
    errs = []
    alldeck = " ".join(stext + notes)
    txt = " ".join(flat)
    if "No audio" not in notes[0]:
        errs.append("deck slide 1 notes must say 'No audio'")
    for need in ("No audio, recordings, lyrics, notation, presets", "invented plan on paper", "12-bar blues", "dominant 7th", "A7", "D7", "E7", "blues scale", "shuffle", "call and response", "Piano Roll", "Chord Track",
                 "90 BPM", "96 seconds", "36 bars", "if your version", "Black History Month", "Mississippi Delta", "W. C. Handy", "Bessie Smith", "Robert Johnson",
                 "St. Louis Blues", "1914", "public domain", "Q-Swing", "Drummer", "Step Sequencer", "Flex Time", "Smart Tempo", "Live Loops", "automation"):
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
    if re.search(r"\bAI\b|artificial intelligence|AI tools|AI-generated", txt + " " + alldeck):
        errs.append("no AI-disclosure line or AI wording anywhere")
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
    # ---- the genre-study page prints every fact and its source
    rs = raw("study")
    for y, t, s in FACTS:
        if t not in rs or s not in rs or y not in rs:
            errs.append(f"study page: the fact '{y}' with its source is not printed whole")
    need_all(rs, "study page", ("Step 1, part 1: study the roots", "Where to check it", "My study", "Check my study"))
    # ---- the form page
    rf = raw("form")
    for num in ("I", "IV", "V"):
        for key, col in (("A", 0), ("E", 1)):
            nm, notes = WANT_CHORDS[(key, num)]
            if f"{nm} {notes}" not in rf:
                errs.append(f"form page: chord '{nm} {notes}' is not printed")
    for num, mid in WANT_MIDI_A.items():
        if " ".join(str(m) for m in mid) not in rf:
            errs.append(f"form page: MIDI notes of {num} are not printed")
    need_all(rf, "form page", ("Step 1, part 2: learn the form", "I has 8, IV has 3 and V has 1, and 8 + 3 + 1 = 12", "Quick change", "Turnaround", "Answers: 1. E7 (V). 2. Three (bars 5, 6 and 10). 3. B7. 4. D F# A C.",
                               "LINE 1", "BAR 12", "My chord chart"))
    # ---- the shuffle page prints every number
    rh = raw("shuffle")
    for bpm in TEMPOS:
        row = f"{bpm} " + " ".join(WANT_SHUF[bpm])
        if row not in rh:
            errs.append(f"shuffle page: row '{row}' is not printed")
        row2 = f"{bpm} " + " ".join(WANT_TEMPO[bpm])
        if row2 not in rh:
            errs.append(f"shuffle page: timing row '{row2}' is not printed")
    need_all(rh, "shuffle page", ("Step 2: set the shuffle", "Long note = 2/3 of a beat = 40 ÷ BPM", "Short note = 1/3 of a beat = 20 ÷ BPM", "Bar = 240 ÷ BPM", "Chorus = 2880 ÷ BPM", "36 bars = 8640 ÷ BPM",
                                  "Answers: 1. 0.333 s (40 ÷ 120). 2. 2.4 s (240 ÷ 100). 3. 28.8 s (12 × 2.4). 4. 0.111 s (10 ÷ 90).", "My shuffle", "STRAIGHT EIGHTHS", "TRIPLET GRID", "SHUFFLE", "Q-Swing"))
    # ---- the groove page
    rg = raw("groove")
    for letter, want in WANT_BOOGIE.items():
        if want not in rg:
            errs.append(f"groove page: bass row '{want}' is not printed")
    need_all(rg, "groove page", ("Step 3: build the rhythm section", "HI-HAT", "SNARE", "KICK", "0, 4, 7, 9, 10, 9, 7, 4 semitones above the root", "Bass Player", "Step Sequencer", "Make it your own"))
    # ---- the call-and-response, melody and notes pages
    rc = raw("cr")
    need_all(rc, "call and response page", ("Step 4, part 1: call and response", "A A B", "Bars 9–10: a new call B", "The A blues scale", "It ends on A", "Eb 63 blue note", "CALL", "RESPONSE"))
    rm = raw("melody")
    need_all(rm, "melody page", ("Step 4, part 2: the whole lead line", "Bars 1–6", "Bars 7–12", "MIDI 60 as C3", "How to read the chart", "A7", "D7", "E7"))
    rn = raw("notes")
    for nm, bars, notes_, base in PHRASES:
        if " · ".join(note_text(x) for x in notes_) not in rn:
            errs.append(f"notes page: the list of {nm} is not printed")
    need_all(rn, "notes page", ("Steps 4 and 5", "1.2.3 means bar 1, beat 2, third 3", "Rules for chorus 2", "Use only A, C, D, Eb, E and G", "My notes"))
    # ---- the arrangement page
    ra = raw("arrange")
    for nm, a, b in SECTIONS:
        s0, s1 = bar_range_s(a, b)
        row = f"{nm.split(' · ')[0].title()} {a}–{b} {fmt(s0)} to {fmt(s1)}"
        if row not in ra:
            errs.append(f"arrangement page: row '{row}' is not printed")
    need_all(ra, "arrangement page", ("Step 6: arrange, mix and bounce", "240 ÷ 90 = 2.667 seconds", "32 seconds", "96 seconds", "CHORUS 1", "CHORUS 2", "CHORUS 3", "FADE-OUT", "Automation plan", "90.667 s to 96 s",
                                      "Start of bar b = (b − 1) × 240 ÷ 90 s", "Bar 13 starts at 32 s and bar 25 at 64 s", "Bounce", "0 dBFS"))
    # ---- the worked example prints its numbers and its notes
    rx = raw("example")
    for x in EX_CALL + EX_RESP:
        if note_text(x) not in rx:
            errs.append(f"worked example: note '{note_text(x)}' is not printed")
    need_all(rx, "worked example", ("240 ÷ 90 = 2.667 seconds", "12 × 240 ÷ 90 = 32 seconds", "96 seconds", "0.444 s", "0.222 s", "A7 bars 1–4, D7 5–6, A7 7–8, E7 9, D7 10, A7 11–12", "90.667 s to 96 s",
                                    "chorus 3", "an invented plan on paper", "copies a tune someone else made"))
    up = open(os.path.join(HERE, "UPLOAD.md"), encoding="utf8").read()
    errs += step_ref_errors(up, "UPLOAD.md")
    errs += count_claim_errors([("UPLOAD.md", up)])
    if "Grades 9-12" not in up or "`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade`" not in up:
        errs.append("UPLOAD.md: grades 9-12 in the description and section 3")
    if "no audio" not in up.lower() or "Open questions" not in up or "Facts checked" not in up:
        errs.append("UPLOAD.md: must say no audio is included, record the facts checked and the open questions")
    if re.search(r"\bAI\b", up) or "AI tools" in up:
        errs.append("UPLOAD.md: no AI-disclosure line")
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
    return ("the 12-bar form (I I I I IV IV I I V IV I I: 8 + 3 + 1 bars) and the chords in A and E spelled as root, major third, fifth and minor seventh against hand-typed spellings, with the MIDI notes; "
            "bar, 12-bar chorus and 36 bars at five tempos (exact fractions, an independent float method and hand-typed values: 2.667 s, 32 s and 96 s at 90 BPM) and the shuffle table (beat, straight eighth, long 2/3, short 1/3, "
            "later by 1/6 of a beat) at five tempos; every melody note inside the A blues scale, inside one call or response window, with legal lengths, no overlaps, each response ending on A, the note lists and the position "
            "format recomputed from the data (50 notes in the chorus, 41 listed); the boogie bass on A, D and E against hand-typed names; the drum shuffle; the form diagram, the piano-roll charts, the shuffle drawing, the drum "
            "grid and the arrangement map recounted from the data (12 bars, 50 notes, 9 calls, 9 responses, 3 choruses); the genre-study facts (9, each with a source, listed in QA.md); 'Step N' references, page references and class "
            "badges agree with the plan; every drawing renders alone on a transparent ground with no ink at its edges; the hero is the pre-made art whole inside its viewBox; footer gap and dark-box padding on pages and slides; "
            "edges of cover.png and previews clear; no audio, lyrics, existing tune or student work; only features of Logic Pro are named and version-specific controls are hedged; no AI wording; grades 9-12; tags and subjects "
            "are not headings; no 'what changed' page (ORIGINAL); outputs newer than gen.py.")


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
    n_student = (PLAN.index("reflect") + 1) - (PLAN.index("study") + 1) + 1
    assert 2 + n_teacher + n_student == np_, "page-count list must total the PDF"
    nt = len(LISTING_TITLE)
    desc = (f"{DESC_START} students build a 12-bar blues in Logic Pro and learn where the blues comes from. They put the I, IV and V chords, A7, D7 and E7, on a Chord Track in the 12-bar order, set a shuffle feel in triplet time "
            f"(long and short eighths, with the swing set in the Piano Roll, the Region parameters or the Drummer), build a drum and bass groove, and enter a lead line with a call and a response from original piano-roll charts that use only the blues scale. "
            f"They then write a second chorus of their own and bounce three choruses: 36 bars at 90 BPM, 96 seconds. Made for Black History Month or any time you teach the blues: a genre-study page lists nine sourced facts, "
            f"from the African American communities of the Mississippi Delta and W. C. Handy (\"St. Louis Blues\", published 1914, public domain) to Bessie Smith and Robert Johnson, and students check them against their sources.\n\n"
            f"Every setting is backed by a number the student works out and a table checks: a bar at 90 BPM = 240 ÷ 90 = 2.667 seconds, a 12-bar chorus = 32 seconds, 36 bars = 96 seconds; the shuffle's long note is 2/3 of a beat (0.444 s) and the short one 1/3 (0.222 s); "
            f"the form is 8 bars of I, 3 of IV and 1 of V; and every chord is spelled: A7 = A C# E G, D7 = D F# A C, E7 = E G# B D (and E, A and B in the key of E). The 12-bar blues takes {CLASSES} class periods (the pacing guide also shows two and four) "
            f"and is an original Hudson Beat project; the steps are written for Logic Pro, while the ideas (chords, shuffle feel, call and response, arrangement) carry over to GarageBand and other music software.\n\n"
            f"WHAT'S INCLUDED (ZIP: {np_}-page PDF = 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page, plus {ns}-slide intro deck as .pptx and PDF)\n"
            f"• Teacher pages: how to use, project overview, setup, a {CLASSES}-class pacing guide with the deck slides for each class, two pages of teacher notes (struggles, variations, resources, grading), a Logic quick reference and a worked example with a chorus 2 ({n_teacher} pages)\n"
            f"• Student pages: a genre-study page (nine facts with sources and a study box), a form page (the 12 bars with Roman numerals and chords in A and E, dominant 7th spellings), a shuffle page (the long and short eighths in seconds at five tempos), "
            f"a groove page (a drum shuffle grid and the boogie bass pattern), a call-and-response page (the A blues scale), a melody page (piano-roll charts of every note of chorus 1), a note-list page (bar, beat and third for every note, and a blank grid for chorus 2), "
            f"an arrangement page (a 36-bar map, a fade-out plan, mix and bounce checklists), the 3-page project sheet (overview, goals, vocabulary, requirements, steps, tips, submission checklist), the /{RUBRIC_TOTAL} rubric, a vocabulary page, a feedback planner and a reflection page ({n_student} pages)\n"
            f"• Teacher-presented intro deck, {ns} slides with speaker notes on every slide: a tap-the-beat think-and-share, the roots of the blues, the 12-bar form, the Chord Track, the shuffle, the rhythm section, call and response, the Piano Roll chart, the arrangement, what to turn in and the rubric\n\n"
            f"THE THREE CLASS PERIODS\n"
            f"• Class 1: the genre study; the 12-bar form and the chords; set the tempo and the Chord Track\n"
            f"• Class 2: the shuffle; drums and bass; the call and response of chorus 1 in the Piano Roll\n"
            f"• Class 3: write chorus 2; arrange three choruses; automation, mix, bounce, present and reflect\n\n"
            f"WHAT STUDENTS LEARN\n"
            f"• Form: the 12-bar blues, the I, IV and V chords and the dominant 7th chord\n"
            f"• Feel: the shuffle as long and short eighths in triplet time, with the numbers\n"
            f"• Melody: the blues scale, a call and a response, writing an original chorus\n"
            f"• Context: where the blues came from, with facts students can check\n\n"
            f"GOOD TO KNOW\n"
            f"• There is no audio in this resource, no lyrics, no existing tune, no presets and no student work. Every melody is original and students make every sound themselves\n"
            f"• Requires Logic Pro on a Mac; nobody has to read notation. Where a control may differ between versions, the pages say \"if your version has it\" and describe controls generically\n"
            f"• Rubric: 5 categories scored 1-5, /{RUBRIC_TOTAL}; the final grade is the average of the student's and the teacher's score\n"
            f"• Grades 9-12; music technology or music production classes\n"
            f"• The deck uses the free Oswald and Source Sans 3 fonts (built into Google Slides); install them for PowerPoint or Keynote, or present the PDF copy, which shows the intended look\n"
            f"• Every student page prints well in black and white\n\n"
            f"Logic Pro is a product of Apple Inc., named only to describe compatibility. This resource is not affiliated with Apple.\n\n"
            f"Part of the Hudson Beat Logic Pro project series\n"
            f"Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this\n"
            f"Follow the Hudson Beat store for new music resources every week")
    md = f"""# UPLOAD: 12-Bar Blues, original Logic Pro project (TpT 118)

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
({nt} characters; the limit is 80.) "Logic Pro" opens the title (METADATA-GUIDE: in the first 30 characters). The title leaves out Black History Month and other season words because TpT's Seasonal Titles notice blocked a holiday-named title once (see 027); the plain search phrases are "12-Bar Blues", "Shuffle" and "Call and Response". The occasion stays in the tags, the description and the cover.

## 2. Description

```
{desc}
```

## 3. Grades

9th, 10th, 11th, 12th (`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade` in tpt.json), as tpt/METADATA-GUIDE.md prescribes for every music-production item.

## 4. Subjects and tags

- Subjects in tpt.json: {"; ".join(SUBJECTS)} (all are in `tpt/SUBJECT-OPTIONS.json` and none is a heading)
- Tags in tpt.json: {", ".join(TAGS)} (six exact entries of `tpt/TAG-OPTIONS.json`, checked with `tools/tpt-validate.py`; the limit is 6). "Holiday" and "Seasonal" are headings and are not used; "Black History Month" and "Winter" are real entries.
- Formats: PDF (add PowerPoint or ZIP if TpT offers it)
- Answer key: left out of tpt.json (there is none; the worked example is a model)

## 5. Resource type

- Projects
- Unit Plans
- PowerPoint Presentations

## 6. Standards (optional)

National Core Arts Standards, Music (Music Technology, high school): MU:Cr2.1, MU:Cr3.1, MU:Pr6.1, MU:Re7.2, MU:Cn11.0. Tag only if it matches how the teacher uses it.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. Inside the $8-12 holiday Logic kit range, for a kit with {np_} pages + {ns} slides, a genre study, a form page, a shuffle page, piano-roll charts and a 36-bar arrangement. List in early January for Black History Month (February); build date 6 Dec 2026.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the {CLASSES}-class pacing guide, the form page, the melody charts and the arrangement page. "Number of pages or slides" is {np_ + ns} ({np_} pages + {ns} slides).

## 9. Before you click publish

- [ ] **Needs QA approval first.** This is a new kit (not yet on TpT); the Manager releases it only after a QA `**Verdict: APPROVED**`. Season rule: a February kit (Black History Month); list it in the 2-8 week window before February, in January.
- [ ] Cover and previews show "HUDSON BEAT" in type; PDF footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] No school name, logo, student names or work, audio, video, lyrics, recording or Logic session anywhere (`gen.py --check` scans every output and every file in this folder).
- [ ] **No copyrighted music.** Every melody, chord chart, drum and bass pattern is original to this kit. "St. Louis Blues" (published 1914, public domain) is named as a fact only and is not reproduced; no lyric appears. QA.md lists every title named, its year and every fact's source.
- [ ] **Art.** The cover, the deck and the PDF cover use the pre-made vinyl-and-headphones art from `tpt/_art/next/12-bar-blues-in-logic-pro/hero.png` (`art/hero.png`, unchanged, cropped to its drawn area; logged in `tpt/_art/USAGE.md`). The other drawings are made in code (the form diagram, the shuffle grid, piano-roll charts and the arrangement map): no people or animals.
- [ ] **Numbers checked (all recomputed in `gen.py --check`).** Bar = 240 / BPM, chorus = 2880 / BPM, 36 bars = 8640 / BPM: at 90 BPM 2.667 s, 32 s and 96 s. The shuffle's long note is 2/3 of a beat and the short one 1/3 (0.444 s and 0.222 s at 90 BPM). The form is 8 + 3 + 1 bars; the chords are spelled root, major third, fifth, minor seventh; every melody note is in the A blues scale and inside its call or response window.
- [ ] **Facts checked.** The nine study-page facts and their sources are listed in QA.md.
- [ ] **Original project.** Built with `ORIGINAL = True` in `tpt/_dmp2_common/dmp2.py` (like 031 to 114): no "what changed" page and no disclosure line. The reflection page is the shared Reflection element, scored in the rubric's "Study & Reflection" row. `dmp2.py` is unchanged.
- [ ] **Logic Pro names to confirm on a Mac with a current Logic.** Software Instrument tracks, the Chord Track in the Global Tracks, Drummer and the Drummer Editor's Swing control (hedged), Bass Player, the Piano Roll with a triplet Snap and Division (hedged), the Region parameters' Quantize menu and Q-Swing slider (hedged), Drum Machine Designer and the Step Sequencer's swing or triplet rate (hedged), Live Loops, Flex Time and Smart Tempo (optional, hedged), automation (key command A), the Mixer (X), File > Bounce > Project or Section (Command-B). Logic shows MIDI note 60 as C3, as the pages say.
- [ ] **Open questions for the owner:** (1) **Facts.** The facts were checked against web searches (see QA.md) but the dates of a few details differ a little between sources; QA should confirm each once more. (2) **Title.** The title has no season word on purpose; the cover carries "A Black History Month genre study". (3) **Price.** $9.00 as the queue set it.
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
        f'<div style="position:absolute;left:40px;top:46px;width:540px">{D.body_svg(hero_body())}</div>'
        # a real page, slightly rotated, fully on the white ground
        f'<div class="shot" style="position:absolute;left:640px;top:54px;width:250px;transform:rotate(3deg);box-shadow:5px 5px 0 rgba(0,0,0,.35)"><img src="form.png"></div>'
        # two callout ribbons, clear of the page above and at least 40 px clear of the title block below
        f'<div class="rib" style="right:52px;top:412px;font-size:28px;transform:rotate(-3deg)">{len(SLIDES)}-slide deck included</div>'
        f'<div class="rib" style="right:52px;top:460px;font-size:28px;background:{ACCENT};border:3px solid #000;transform:rotate(-3deg)">{CLASSES} class periods</div>'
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
    steps = [("1", "Learn the form", "form.png", "The 12 bars, with I, IV and V as A7, D7 and E7"),
             ("2", "Set the shuffle", "shuffle.png", "Long and short eighths, with the numbers"),
             ("3", "Write call and response", "melody.png", "Piano-roll charts for every note")]
    cols = ""
    for i, (n, t, img, cap) in enumerate(steps):
        x = 30 + i * 322
        cols += (f'<div style="position:absolute;left:{x}px;top:252px;width:298px">'
                 f'<div style="display:flex;gap:12px;align-items:center;height:84px"><div class="stepn">{n}</div><div class="hd" style="font-size:27px;text-align:left;white-space:normal;line-height:1.02">{t}</div></div>'
                 f'<div class="shot" style="margin-top:20px;margin-right:10px"><img src="{img}"><div class="swm" style="font-size:40px">PREVIEW</div></div>'
                 f'<div class="sub" style="font-size:27px;margin-top:24px;line-height:1.15;white-space:normal;font-weight:400">{cap}</div></div>')
    call = (f'<div style="position:absolute;left:44px;right:44px;top:830px;background:{ACCENT};border:3px solid #000;border-radius:14px;color:#fff;text-align:center;padding:10px 0 12px">'
            f'<div class="hd" style="font-size:34px">Also: groove, arrangement and {len(SLIDES)} slides</div></div>')
    inner = f'<div style="position:absolute;left:0;right:0;top:64px;text-align:center">{D.sq_head(2)}</div>' + cols + call
    return _sq2(inner, SQ_BANDS[2])


def preview2_3(imgs):
    """Thumbnail 4: what is included: three pages side by side, each whole, and a deck slide with the list."""
    items = ("Genre study with sourced facts", "Original piano-roll charts", f"{len(SLIDES)}-slide intro deck, .pptx + PDF", "No audio files")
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
