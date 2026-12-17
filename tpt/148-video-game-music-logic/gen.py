#!/usr/bin/env python3
"""Logic Pro project kit: Video Game Music, a looping level theme and a victory cue (TpT 148): the teacher resource, the intro deck and the listing files.

    python3 gen.py            build everything into this folder (also writes UPLOAD.md)
    python3 gen.py --lowres   same, but square images at scale 1 and small page shots (self-check only; --check rejects it)
    python3 gen.py --check    verify content and layout: the loop arithmetic (bars x 4 beats x 60 / BPM = seconds, at six tempos and three loop lengths, exact fractions, a float method and hand-typed values;
                              16 s at 120 BPM for 8 bars, 705,600 samples at 44.1 kHz), the victory-cue lengths (5 to 10 seconds), the chords (Am F C G spelled and hand-typed), every note of the lead and the cue
                              (inside the scale, legal lengths, no overlaps, nothing crossing the loop end, the last note one step from the first), the bass, pad and arpeggio patterns recomputed, the drum
                              grids, the calm and intense layer plans, the drawings recounted from the data, 'Step N' references, class badges, page references, drawings rendered alone on a transparent ground,
                              the hero art, files, fonts, fit and overlap, dead space, footer gap, black-box padding, cover and preview edges, banned strings, tpt.json and UPLOAD.md

An ORIGINAL Hudson Beat project (dmp2.ORIGINAL = True). Students compose a looping level theme in A minor (8 bars at 120 BPM, 16 seconds) in Logic Pro: the loop set with the cycle area, the chords Am F C G, five layers
(bass, pad, arpeggio, lead, percussion; Session Players where they fit), a calm and an intense version made by adding and removing layers, and a short victory cue (4 bars, 8 seconds) in C major. They bounce and
listen with a self and a peer checklist. No audio ships. Every melody is original; no game, console, character or existing game music is named or used. The hero is the pre-made MIDI pad controller art (art/hero.png,
from tpt/_art/library). The shared builder is ../_dmp2_common/dmp2.py (untouched).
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
SLUG = "video-game-music-logic-project"
TITLE = "Video Game Music"
ACCENT = "#2F7FB8"          # this product's single accent: icy blue, a shade deeper than the hero art's blue so small labels read
ACC_LIGHT = "#DCEBF6"
PRICE = "8.00"
CLASSES = 3
GRADES_TEXT = "9–12"
GRADE_SLUGS = ["9th-grade", "10th-grade", "11th-grade", "12th-grade"]
TAGS = ["Project-based Learning", "Projects", "Unit Plans", "Career and Technical Education", "Activities"]     # exact entries of tpt/TAG-OPTIONS.json, none a heading
SUBJECTS = ["Music", "Music Composition", "Computer Science - Technology"]     # all in SUBJECT-OPTIONS.json, none a heading
ANSWER_KEY = None
LISTING_TITLE = "Logic Pro Video Game Music Project | Looping Level Theme, Victory Cue | Gr 9-12"
DESC_START = "Video game music project for high school music technology:"
DESC_MUST = ["looping level theme", "victory cue", "cycle", "loop", "layering", "Session Players", "Drummer", "Bass Player", "A minor", "120 BPM", "16 seconds", "8 seconds", "calm", "intense", "no audio"]
ZIP_DIR = "Video Game Music in Logic Pro - Hudson Beat"
ZIP_DATE = (2026, 12, 17, 12, 0, 0)
TYPE = "Original Project"
PROJ_LINE = "Music Technology | <i>A looping level theme and a victory cue: loop points, tempo, layering, Session Players</i> | 3 class periods"
DECK_STRAP = "A game audio project in Logic Pro"
REFLECT_ROW = "Listening &amp; Reflection"
# split so this file never contains them (the --check scan reads every file in this folder)
BANNED_EXTRA = ["Rud" + "olph", "Fro" + "sty", "Gri" + "nch", "Santa Claus " + "Is", "Jingle Bell " + "Rock", "Feliz " + "Navidad",
                "Mari" + "ah Carey", "Spoti" + "fy", "You" + "Tube", "Nin" + "tendo", "Ro" + "land",
                "Star " + "Wars", "Hans " + "Zimmer", "John " + "Williams", "Harry " + "Potter", "Pix" + "ar", "Lord of the " + "Rings",
                "Ak" + "ai", "Ab" + "leton", "FL " + "Studio", "Sound" + "Cloud", "Tik" + "Tok", "Spl" + "ice", "Ser" + "um", "Ama" + "zon",
                "Mas" + "sive", "Sylen" + "th", "Vit" + "al", "Dia" + "na", "Omni" + "sphere", "Pro" + "phet",
                "Mini" + "moog", "Jun" + "o", "Ober" + "heim", "Pro " + "Tools", "Audi" + "tion", "Ban" + "dLab",
                "Pod" + "cast", "Chat" + "GPT", "Ale" + "xa", "Si" + "ri",
                "Se" + "ga", "Ma" + "rio", "Zel" + "da", "Tet" + "ris", "Pac" + "-Man", "Pok" + "emon", "Mine" + "craft", "At" + "ari", "Game " + "Boy", "Famic" + "om",
                "Play" + "Station", "So" + "ny", "Son" + "ic the", "Fort" + "nite", "Steam" + "Deck", "Rob" + "lox", "Kirb" + "y", "Meg" + "a Man", "Final " + "Fantasy"]

# ================================================================ page plan (cover, teacher pages 2-9, student pages 10-26, terms 27)
PLAN = ["cover", "howto", "overview", "setup", "pacing", "tn1", "tn2", "logicref", "example",
        "design", "loop", "chords", "layers", "groove", "melody", "notes", "dynamic", "cue", "export", "proj1", "proj2", "proj3", "rubric", "vocab", "present", "reflect", "terms"]


def pg(k):
    return PLAN.index(k) + 1


# ================================================================ the music (every number is verified in --check)
F = Fraction
BPM = 120                                   # the project's tempo
TEMPOS = (100, 110, 120, 130, 140, 150)     # the loop table's rows
LOOP_BARS = (4, 8, 16)                      # the loop table's columns
CUE_BARS = (2, 3, 4, 5)                     # the cue table's columns
CUE_TEMPOS = (100, 120, 140)
BEATS_BAR = 4
STEPS_BAR = 16                              # sixteenth notes in a bar
LOOP = 8                                    # the model loop: 8 bars
CUE_LEN = 4                                 # the model cue: 4 bars
CUE_MIN, CUE_MAX = 5, 10                    # the victory cue lasts 5 to 10 seconds
SR = 44100                                  # samples per second, for the sample count in the loop page
SHARP = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
PCS = {n: i for i, n in enumerate(SHARP)}
# the theme: A minor, one chord every two bars, i - VI - III - VII (Am F C G). Chords as (root letter, quality, numeral)
THEME_CHORDS = [("A", "m", "i"), ("F", "", "VI"), ("C", "", "III"), ("G", "", "VII")]
CUE_CHORDS = [("C", "", "I"), ("F", "", "IV"), ("G", "", "V"), ("C", "", "I")]      # one chord per bar
TRIAD = {"": (0, 4, 7), "m": (0, 3, 7)}
A_MINOR_PENT = {9: "A", 0: "C", 2: "D", 4: "E", 7: "G"}        # pitch classes of the A minor pentatonic scale
C_MAJOR = {0: "C", 2: "D", 4: "E", 5: "F", 7: "G", 9: "A", 11: "B"}
LEAD_ROWS = [67, 69, 72, 74, 76, 79, 81]                         # the lead chart's rows (A minor pentatonic notes from G4 to A5)
CUE_ROWS = [72, 74, 76, 77, 79, 81, 83, 84, 86]                  # the cue chart's rows (C major scale notes from C5 to D6)
PEN_NAME = {67: "G", 69: "A", 72: "C", 74: "D", 76: "E", 79: "G", 81: "A"}


def chord_name(ch):
    return ch[0] + ch[1]


def chord_notes(ch):
    r = PCS[ch[0]]
    return [SHARP[(r + i) % 12] for i in TRIAD[ch[1]]]


def chord_midi(ch, base, extra_octave=False):
    """The triad stacked up from the root, the root being the first note at or above `base`; with extra_octave a fourth note, the root an octave up."""
    r = PCS[ch[0]]
    root = base + ((r - base) % 12)
    out = [root + i for i in TRIAD[ch[1]]]
    if extra_octave:
        out.append(root + 12)
    return out


def bar_chord(bar, chords=THEME_CHORDS, per=2):
    return chords[((bar - 1) // per) % len(chords)]


def spb(bpm):
    return F(60, bpm)


def bar_len(bpm):
    return BEATS_BAR * spb(bpm)


def loop_s(bpm, bars):
    return bars * bar_len(bpm)


def sixteenth(bpm):
    return spb(bpm) / 4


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


# ---- the lead of the level theme: notes are (start, length, MIDI note) in sixteenths from the start of the loop (16 a bar, 128 in 8 bars). A minor pentatonic only. Original to this kit.
LEAD = [(0, 4, 69), (4, 2, 72), (6, 2, 76), (8, 4, 74), (12, 2, 72), (14, 2, 69),                                   # bars 1-2 over Am
        (16, 4, 72), (20, 2, 74), (22, 2, 76), (24, 4, 79), (28, 4, 76),
        (32, 4, 69), (36, 4, 72), (40, 2, 74), (42, 2, 72), (44, 4, 69),                                           # bars 3-4 over F
        (48, 4, 76), (52, 4, 74), (56, 8, 72),
        (64, 4, 76), (68, 2, 79), (70, 2, 76), (72, 4, 74), (76, 4, 72),                                           # bars 5-6 over C
        (80, 2, 74), (82, 2, 76), (84, 4, 79), (88, 8, 81),
        (96, 4, 79), (100, 4, 76), (104, 4, 74), (108, 2, 76), (110, 2, 74),                                       # bars 7-8 over G
        (112, 4, 72), (116, 2, 74), (118, 2, 76), (120, 4, 67)]
LEAD_PHRASES = [("Bars 1–2", "over Am", 0, 32), ("Bars 3–4", "over F", 32, 64), ("Bars 5–6", "over C", 64, 96), ("Bars 7–8", "over G", 96, 128)]
# the victory cue: 4 bars of C major, one chord a bar: C, F, G, C. Same grid (16 sixteenths a bar, 64 in all)
CUE = [(0, 2, 72), (2, 2, 76), (4, 2, 79), (6, 4, 84), (12, 2, 79), (14, 2, 76),                                    # bar 1 over C: a rising C major arpeggio
       (16, 2, 81), (18, 2, 84), (20, 2, 81), (22, 2, 77), (24, 2, 79), (26, 2, 81), (28, 4, 84),               # bar 2 over F
       (32, 4, 83), (36, 2, 79), (38, 2, 83), (40, 4, 86), (44, 2, 83), (46, 2, 79),                              # bar 3 over G
       (48, 12, 84)]                                                                                            # bar 4 over C: the tonic, the longest note
CUE_PHRASES = [("Bar 1", "over C", 0, 16), ("Bar 2", "over F", 16, 32), ("Bar 3", "over G", 32, 48), ("Bar 4", "over C", 48, 64)]
# the invented example student's own lead (bars 1-2 only) and a different plan, used on the worked-example page
EX_LEAD = [(0, 2, 76), (2, 2, 79), (4, 4, 81), (8, 2, 79), (10, 2, 76), (12, 4, 74), (16, 4, 72), (20, 4, 69), (24, 8, 72)]


def note_name(m, rows=None):
    pc = m % 12
    return {**A_MINOR_PENT, **C_MAJOR}.get(pc, "?")


def note_pos(t):
    """Start of a note as bar.beat.sixteenth (all counted from 1) from its start in sixteenths."""
    return f"{t // STEPS_BAR + 1}.{(t % STEPS_BAR) // 4 + 1}.{t % 4 + 1}"


def note_text(n):
    s, d, p = n
    return f"{note_pos(s)} {note_name(p)} {p} ({d})"


# ---- the other layers, per bar, in sixteenths from the start of the bar
BASS_STEPS = [(0, 4, 0), (4, 4, 0), (8, 4, 12), (12, 4, 0)]        # (start, length, semitones above the chord root): root, root, root an octave up, root
BASS_BASE = {"A": 45, "F": 41, "C": 48, "G": 43}                  # MIDI notes of the bass roots
ARP_SHAPE = (0, 1, 2, 3, 2, 1, 2, 1)                              # eight eighth notes a bar: indices into (root, 3rd, 5th, octave)
ARP_STARTS = [2 * i for i in range(8)]
PAD_BASE = 53                                                     # pad and arpeggio chords stack up from the first note at or above this (MIDI 53)
DRUMS_CALM = {"KICK": [0, 8], "SNARE": [], "HI-HAT": [0, 4, 8, 12]}
DRUMS_INTENSE = {"KICK": [0, 6, 8, 14], "SNARE": [4, 12], "HI-HAT": [0, 2, 4, 6, 8, 10, 12, 14]}
LAYERS = ["BASS", "PAD", "ARP", "LEAD", "PERCUSSION"]
CALM_LAYERS = ["BASS", "PAD", "PERCUSSION"]
INTENSE_LAYERS = ["BASS", "PAD", "ARP", "LEAD", "PERCUSSION"]
DYN_SECTIONS = [("CALM", 1, 8), ("INTENSE", 9, 16)]               # the demo arrangement: the calm loop, then the intense loop (16 bars, 32 s at 120 BPM)


def bar_range_s(a, b, bpm=BPM):
    return (a - 1) * bar_len(bpm), b * bar_len(bpm)


def bass_names(ch):
    return SHARP[BASS_BASE[ch[0]] % 12], [BASS_BASE[ch[0]] + o for _, _, o in BASS_STEPS]


def arp_midi(ch):
    return chord_midi(ch, PAD_BASE, True)


def arp_names(ch):
    m = arp_midi(ch)
    return [SHARP[m[i] % 12] for i in ARP_SHAPE]


# ================================================================ the project text (original; students read these pages)
THEME = ("Game audio is music that has to work for a player who may stay in one place for a minute or an hour. A level theme therefore loops: it is built so the end joins the start without a gap or a click, and it can change with the action by adding and removing layers. "
         "In this project students compose a looping level theme in Logic Pro, 8 bars of A minor at 120 BPM (16 seconds), with five layers, a calm version and an intense version, and then write a victory cue of 5 to 10 seconds in C major. "
         "They use Logic’s Session Players where they fit and write the lead themselves from original charts. Students make every sound themselves, so no existing recording is used.")
THEME_NOTE = ("The genre word is generic: chiptune names music made with simple, bright synth voices, and game audio names the music and sound made for games. Nothing here refers to a particular game, console or composer, and no game music is used or imitated: "
              "the chords are common ones, the melodies are original to this kit and students write their own. Playing games is not required: the listening think-and-share asks about the player’s experience in general.")
OVERVIEW = ("Compose a looping level theme in Logic Pro. Students choose a tempo and a loop length (the model is 8 bars at 120 BPM), turn on Cycle with the cycle area over those bars, and put the chords Am, F, C and G on a Chord Track. "
            "They build five layers (bass, pad, arpeggio, lead and percussion), using Session Players for the drums and the bass, then make a calm version and an intense version by choosing which layers play. "
            "They write a victory cue of 5 to 10 seconds in C major, bounce three files, listen with a checklist and a classmate’s checklist, and present.")
GOALS = ["Choose a tempo and a loop length and work out the loop’s length in seconds from the bars, the beats and the tempo, then set the loop points with the cycle area",
         "Build a loop that repeats without a gap or a click, and test it by listening in Cycle mode and on a looped bounce",
         "Layer a bass, a pad, an arpeggio, a lead and percussion over four chords, using Session Players such as Drummer and Bass Player where they help",
         "Make a calm layer set and an intense layer set from the same loop, and write and bounce a 5 to 10 second victory cue with a clear ending"]
VOCAB = [("Loop", "A section of music written to repeat, so its end joins its start without a gap"),
         ("Cycle area", "The range in the Logic ruler, between the left and right locators, that repeats while Cycle is on"),
         ("Layering", "Stacking parts, such as bass, pad, arpeggio, lead and percussion, so each has its own job and register"),
         ("Dynamic music", "Music that changes with what the player is doing, here by adding and removing layers"),
         ("Arpeggio", "The notes of a chord played one after another instead of together"),
         ("Session Player", "A virtual player in Logic (Drummer, Bass Player, Keyboard Player) that follows your chords and style choices"),
         ("Stinger", "A very short musical cue for one event, such as a victory, that does not loop"),
         ("Bounce", "To render the project, or the cycle range, to an audio file such as an .mp3 or .wav")]
REQS = ["Choose a tempo (100–150 BPM) and a loop of 8 bars (the model is 120 BPM, 16 seconds); write the loop’s length in seconds (page @LOOP)",
        "Set the loop with the cycle area over your bars and put the chords Am, F, C and G on a Chord Track, two bars each (pages @LOOP and @CHORDS)",
        "Build five layers: a bass, a pad, an arpeggio, a lead and percussion; use a Session Player for at least one (pages @LAYERS and @GROOVE)",
        "Enter the lead from the charts or write your own from the A minor pentatonic scale, with every note ending before the loop ends (pages @MELODY and @NOTES)",
        "Make a calm version (3 layers) and an intense version (all 5 layers) of the loop, and bounce both (page @DYNAMIC)",
        "Write a victory cue of 5 to 10 seconds in C major that ends on the tonic, and bounce it (page @CUE)",
        "Listen with the self checklist and the peer checklist, then present and reflect (pages @EXPORT, @PRESENT and @REFLECT)"]
FILE_NAME = "“Your Name – Level Theme”"
STEP_NAMES = ["Plan the theme", "Set the loop", "Build the harmony", "Add the layers", "Make it dynamic", "Write the victory cue", "Export, listen &amp; present"]
STEPS = ["<b>Plan the theme</b> — Listen for loops and layers in game music you know, choose your tempo and loop length and work out the seconds (pages @DESIGN and @LOOP)",
         "<b>Set the loop</b> — Set the tempo, turn on Cycle and put the cycle area over your bars (page @LOOP)",
         "<b>Build the harmony</b> — Put the chords Am, F, C and G on a Chord Track and play a bass line from the roots (page @CHORDS)",
         "<b>Add the layers</b> — Add a pad, an arpeggio, a lead and percussion, with Session Players where they help (pages @LAYERS, @GROOVE, @MELODY and @NOTES)",
         "<b>Make it dynamic</b> — Choose a calm set of layers and an intense set, and bounce both loops (page @DYNAMIC)",
         "<b>Write the victory cue</b> — Write a 5 to 10 second cue in C major that ends on the tonic, and bounce it (page @CUE)",
         "<b>Export, listen &amp; present</b> — Check the loop and the levels, fill in the self checklist, trade for a peer checklist, then present and reflect (pages @EXPORT, @PRESENT and @REFLECT)."]
TIPS = ["Listen to your loop in Cycle mode for a full minute: the join is the first thing a player will notice.",
        "Add one layer at a time and listen after each, so you know what each part does.",
        "Give every layer its own register: the bass low, the pad in the middle, the arpeggio and lead higher.",
        "Leave space. If everything plays on every beat, the intense version has nowhere to go."]
CHECK = ["Bounced calm loop, intense loop and victory cue (.mp3 or .wav), each cut to its bars",
         "Zipped .logicx project file handed in",
         f"Files named correctly: {FILE_NAME}",
         "Loop length in seconds written on the loop page",
         "Rubric self-score done (page @RUBRIC)",
         "I can say my tempo, my loop length in seconds and which layers are in the calm version"]
RUBRIC_NOTE = "Each category is scored 1–5. Score yourself first; the final grade is the average of your score and your teacher’s."
LEVELS = [1, 2, 3, 4, 5]
RUBRIC = [
    ("Loop & Tempo", ["No loop set", "A loop, but the length is not worked out or does not match the bars", "Tempo chosen, cycle area over the bars, length in seconds correct",
                      "Correct length; the loop repeats cleanly with no gap or click", "A seamless loop, tested on a looped bounce, with the arithmetic explained"]),
    ("Layering", ["One or two parts", "Some layers, but they crowd the same register", "Five layers: bass, pad, arpeggio, lead and percussion, each doing its own job",
                  "Five layers with clear registers; at least one Session Player used well", "Layers that fit tightly and a Session Player edited to suit the loop"]),
    ("Dynamic Change", ["No calm or intense version", "One version only, or both sound the same", "A calm set and an intense set that differ",
                        "The two sets differ clearly and both loop cleanly", "The intense set grows from the calm set; a plan for switching at the loop end"]),
    ("Victory Cue", ["No cue", "A cue shorter than 5 or longer than 10 seconds, or with no ending", "A 5 to 10 second cue in C major that ends on the tonic",
                     "A cue with a rising gesture and a clear ending that fits the theme’s sound", "A cue that clearly says ‘you won’ and sounds like it belongs to the level theme"]),
    ("Listening & Reflection", ["Checklists or reflection missing", "Thin checklists; little to say about the choices", "Self and peer checklists complete; reflection complete",
                                "Checklists show specific changes made; thoughtful reflection", "Insightful reflection; changes made from a classmate’s feedback"]),
]
RUBRIC_TOTAL = 25
RUBRIC_SHORT = ["A seamless loop with the seconds explained",
                "Five layers, each with its own job",
                "A calm set and an intense set that differ",
                "A victory cue that ends on the tonic",
                "Insightful listening and reflection"]
RUBRIC_SLIDE_LINE = "Scored 1–5 · final grade = average of your score and mine, out of 25"
RUBRIC_ROW_PITCH = 0.86
RUBRIC_LINE_Y = 6.3

# ================================================================ teacher notes
TN_REINFORCES = ("Teaches how game music is built. Students choose a tempo and a loop length and work out the seconds, set the loop with the cycle area and test that it repeats cleanly, layer a bass, a pad, an arpeggio, a lead and percussion, "
                 "use Session Players, make a calm and an intense version from the same loop and write a short victory cue, all in Logic Pro. The listening checklists and the reflection connect the choices to what a player would hear.")
STRUGGLES = ["The loop clicks or jumps at the join: check that the cycle area runs from bar 1 to the start of bar 9, that no note or tail crosses the loop end, and listen to the join in Cycle mode (page @LOOP).",
             "The layers fight each other: give each its own register and job, and mute all but two layers to find the one that crowds the others (page @LAYERS).",
             "The lead sounds wrong against the chords: check that every note is in the A minor pentatonic scale, A C D E G, and that it ends before the loop end (pages @MELODY and @NOTES).",
             "The intense version is not different enough: it should have all five layers and the full percussion pattern, while the calm one has three layers and a sparse hi-hat (page @DYNAMIC).",
             "The cue is too long or too short: count its bars and multiply by 240 ÷ BPM; at 120 BPM a bar is 2 seconds, so 3 to 5 bars land in the 5 to 10 second window (page @CUE)."]
VAR_EASY = ("Use a Session Player for the drums, the bass and the keyboard, enter only the lead’s first four bars and repeat them, make the calm version by muting layers rather than automating them, "
            "and write a 3-bar cue of 6 seconds (page " + str(pg("cue")) + ").")
VAR_HARD = ("Write a 16-bar loop with a different chord in each pair of bars, compose a transition that plays when the game switches from calm to intense at the loop end, build the percussion in the Step Sequencer, "
            "set up the calm and intense versions as scenes in Live Loops, or write the same theme in a major key and compare the mood.")
RESOURCES = [("Design and loop pages (pages @DESIGN and @LOOP)",
              "How game music uses loops, layers and dynamic change; a table of loop lengths in seconds at six tempos and three loop lengths; a diagram of the cycle area and a seamless-loop checklist."),
             ("Chords and layers pages (pages @CHORDS and @LAYERS)",
              "The chords Am, F, C and G spelled out with MIDI notes, the bass, pad and arpeggio patterns, and a layer table naming the Logic tool for each layer."),
             ("Groove, melody and note-list pages (pages @GROOVE, @MELODY and @NOTES)",
              "Calm and intense drum grids, piano-roll charts of the whole lead, note lists with bar, beat and sixteenth, and a blank grid for a lead of the student’s own."),
             ("Dynamic, cue and export pages (pages @DYNAMIC, @CUE and @EXPORT)",
              "A 16-bar map of the calm and intense loops, the cue’s chart and its length table, and the loop test, bounce steps and the self and peer listening checklists."),
             ("Worked example and Logic quick reference (pages @EXAMPLE and @LOGICREF)",
              "An invented plan with timings and a student’s own lead, and where to find each tool, hedged where versions differ.")]
TN_NOTE = ("A good listening day: play each loop three times and ask the class two questions. Could you hear where it started over? What did the layers do when the version changed from calm to intense? "
           "If a student is lost, mute all layers but one and add them back one at a time. This kit includes no recordings and reproduces no existing music.")
GRADING = ["The rubric: five categories, each scored 1–5, /25 (page @RUBRIC). Students score themselves first; the final grade is the "
           "average of their score and yours.",
           "Loop & Tempo (rubric row 1): check the cycle area, the length in seconds on the loop page and the join in Cycle mode (page @LOOP).",
           "Layering (rubric row 2): solo each layer and check its register and job against the layer table (page @LAYERS).",
           "Dynamic Change (rubric row 3): play the calm and intense bounces back to back and check the layer plan (page @DYNAMIC).",
           "Victory Cue (rubric row 4): check the length against the 5 to 10 second window, the ending on the tonic and the bounce (page @CUE).",
           "Listening & Reflection (rubric row 5): the self checklist, the peer checklist and the Reflection page are the evidence (pages @EXPORT and @REFLECT)."]

SONG_NOTE = ("No audio, recordings, lyrics, notation, presets or Logic project files are included, and no existing music is reproduced. Students make every sound themselves. "
             "The melodies, the chord charts, the drum and bass patterns and the worked example are original to this kit.")
VOICE_NOTE = ("Every melody in this kit is original. Students write their own lead, or edit the charted one, and use only Logic’s own Session Players, drum kits and instruments. "
              "They do not copy music from a game, a film or anywhere else, and no game, console or character is named anywhere in the kit.")
CREDITS = ["The loop, chord, layer, groove, melody, note-list, dynamic, cue and export pages, the charts, the checklists and the worked example: original work, Hudson Beat. "
           "The numbers are computed in code and checked. No recording, notation of an existing piece, preset or published patch is included.",
           "The cover illustration is a pre-made drawing of a pad controller; the other drawings are made in code (the loop diagram, the chord boxes, the drum grids, the piano-roll charts and the layer map). "
           "No audio, video, screenshots, presets or templates from other sources are included. No student work is included. The Logic Pro features named in this kit are described in Apple’s Logic Pro User Guide (support.apple.com/guide/logicpro)."]
LOGIC_INTRO = ("Where to find the tools Video Game Music is likely to use. Demonstrate what your class needs on Classes 1 and 2 and then "
               "let students work. Names are from current Logic Pro versions; labels move between versions, so check yours.")
LOGIC_REF = [("Project and tempo", "File › New…, then a Software Instrument track. Set the project tempo in the control bar to 120 BPM (or your own) and keep the time signature at 4/4. Set the project key signature to A minor if your version offers it."),
             ("Cycle area (the loop points)", "Turn on Cycle (the Cycle button in the control bar, or press C) and drag in the upper part of the bar ruler from bar 1 to bar 9: the strip that appears is the cycle area, and its left and right edges are the locators. "
              "An 8-bar loop starting at bar 1 ends where bar 9 begins. Command-U sets the locators from selected regions."),
             ("Chord Track", "Show the Chord Track in the Global Tracks (press G, or the Global Tracks button). Place the playhead, click the Add Chord button in the Chord Track’s header and edit the chord, then add the chords from page " + str(pg("chords")) +
              ", two bars each. Bass Player and Keyboard Player regions follow the Chord Track."),
             ("Session Players", "Add a Drummer, a Bass Player or a Keyboard Player track from the + button (the Session Players are in current Logic Pro versions). Each makes a region you can edit in its editor: choose a style, a preset and how busy it plays, and regenerate if you want a different take. "
              "For a game sound choose an electronic drummer kit (it uses Drum Machine Designer) or a synth style of the Bass Player, if your version offers them."),
             ("Arpeggio", "Put the Arpeggiator MIDI plug-in in the MIDI FX slot of a Software Instrument track, hold or draw a chord, and set its rate to eighth notes. Or draw the arpeggio notes on page " + str(pg("chords")) + " in the Piano Roll."),
             ("Piano Roll", "Double-click a MIDI region to open the Piano Roll. Draw notes with the Pencil tool, drag a note’s right edge to change its length, and set the grid to sixteenth notes. Logic shows MIDI note 60 as C3."),
             ("Synth sounds", "Choose a synth patch for the lead and the arpeggio in Retro Synth or Alchemy: a bright, simple sound such as a square or pulse wave suits chiptune. Pick the sound in the library at the left of the track."),
             ("Step Sequencer, Live Loops and automation", "Optional. A Drum Machine Designer track has a Step Sequencer for percussion patterns. Live Loops (if your version has it) can hold the calm and intense versions in scenes you trigger. "
              "Press A to show automation and draw a volume change for a layer."),
             ("Check, bounce and hand in", "Listen in Cycle mode. Then File › Bounce › Project or Section (Command-B): with Cycle on, the bounce range follows the cycle area. Choose MP3 or WAV; the Bounce dialog’s Include Audio Tail option, if your version has it, "
              "keeps a reverb tail. In Finder, Control-click the .logicx and choose Compress.")]
PRESENT_CHECK = [f"Files named {FILE_NAME}; the three .mp3 or .wav files and the zipped .logicx handed in",
                 "Reflection page done (page @REFLECT)", "Three questions for classmates written",
                 "Rubric self-score done (page @RUBRIC)"]
VOCAB_PROMPT = "Where it shows up in my piece:"
TN1_EXTRA = (
    '<div class="box acc-b" style="margin-top:4pt"><span class="k">Where this kit helps with each struggle</span><ul style="margin:0">'
    '<li style="font-size:10.4pt;margin-bottom:2pt">A loop that clicks: the loop page (page @LOOP) shows the cycle area from bar 1 to bar 9 and a seamless-loop checklist.</li>'
    '<li style="font-size:10.4pt;margin-bottom:2pt">Layers that crowd: the layers page (page @LAYERS) gives each layer its register and tool.</li>'
    '<li style="font-size:10.4pt;margin-bottom:2pt">Wrong notes: the melody pages (pages @MELODY and @NOTES) chart every note of the lead and list its bar, beat and sixteenth.</li>'
    '<li style="font-size:10.4pt;margin-bottom:2pt">An intense version that is not intense: the dynamic page (page @DYNAMIC) lists the layers of each version.</li>'
    '<li style="font-size:10.4pt;margin-bottom:0">A cue of the wrong length: the cue page (page @CUE) tabulates bars against tempo.</li></ul></div>')
TN1_SIZE = 10.4
PROJ_SIZE = 10.9
VOCAB_GAP = 5
LOGIC_SIZE = 10.0
PROJ1_EXTRA = ""
RUBRIC_EXTRA = ('<div class="box acc-b" style="margin-top:4pt;padding:4pt 10pt"><span class="k">Evidence to look at</span>'
                '<p style="margin:0;font-size:8.8pt;line-height:1.25">Loop: @LOOP, @CHORDS. Layering: @LAYERS, @GROOVE. Dynamic: @DYNAMIC. Cue: @CUE. Listening: @EXPORT, @REFLECT.</p></div>')

# ================================================================ the worked example: an invented plan at 130 BPM (the student's own tempo)
EX_BPM = 130
EX_WEAK = "I will make a game song that sounds epic. It will have drums and a guitar and I will copy a tune from a game I like."
EX_STRONG = (f"My level theme is in A minor at {EX_BPM} BPM, 4/4, 8 bars. One bar lasts 240 ÷ {EX_BPM} = 1.846 seconds, so the loop lasts 8 × 240 ÷ {EX_BPM} = 14.769 seconds. The cycle area runs from bar 1 to the start of bar 9, "
             f"and I checked the join in Cycle mode. The chords are Am, F, C and G, two bars each. The layers are a Bass Player, a Keyboard Player pad, an arpeggio from the Arpeggiator and a synth lead I edited, with an electronic Drummer. "
             f"The calm version has the bass, the pad and a light hi-hat; the intense version adds the arpeggio and the lead and a full drum pattern. My victory cue is 4 bars of C major, 4 × 240 ÷ {EX_BPM} = 7.385 seconds, "
             f"and it ends on a long C.")
EX_QUESTIONS = ["Could you hear where the loop started over?",
                "How did the intense version differ from the calm version?",
                "Did my victory cue sound like it belonged to the level theme?"]
EX_NOTE = ("the loop length is worked out from the tempo, the layers have separate jobs, the two versions differ by layers and the cue ends on the tonic inside the 5 to 10 second window")

# ================================================================ drawings (all in code except the hero, labels logged for the fit check)


def roll_body(name, notes, rows, b0, b1, chords, W=1500, scale=None, count=True, bpm=BPM, bar_shift=0, color=None):
    """A piano-roll chart of bars b0..b1: one row for every pitch in `rows`, a column for every sixteenth (16 a bar). The chord of each bar is named on top and each bar's start time in seconds
    is printed below. The note rectangles carry class 'pn' so --check can recount them."""
    out = []
    nb = b1 - b0 + 1
    T = nb * STEPS_BAR
    t0 = (b0 - 1) * STEPS_BAR
    gl, rh = 150, 34
    nr = len(rows)
    gw = W - gl - 8
    px = gw / T
    chord_h = 46 if chords else 0
    gy = chord_h + 10
    gh = nr * rh
    for i, m in enumerate(reversed(rows)):
        y = gy + i * rh
        out.append(f'<rect x="{gl}" y="{y}" width="{gw:.1f}" height="{rh}" fill="{ACC_LIGHT if i % 2 == 0 else "#fff"}" stroke="#bdbdbd" stroke-width="1"/>')
        lbl = f"{note_name(m)} {m}"
        out.append(D.t_(gl - 12, y + rh * 0.72, lbl, 22, 500, anchor="end"))
        D.lab(name + " rows", lbl, 22, gl - 18)
    for t in range(T + 1):
        x = gl + t * px
        if t % STEPS_BAR == 0:
            out.append(f'<line x1="{x:.1f}" y1="{gy - 6}" x2="{x:.1f}" y2="{gy + gh}" stroke="#000" stroke-width="3.4"/>')
        elif t % 4 == 0:
            out.append(f'<line x1="{x:.1f}" y1="{gy}" x2="{x:.1f}" y2="{gy + gh}" stroke="#777" stroke-width="1.6"/>')
        else:
            out.append(f'<line x1="{x:.1f}" y1="{gy}" x2="{x:.1f}" y2="{gy + gh}" stroke="#d6d6d6" stroke-width=".9"/>')
    out.append(f'<rect x="{gl}" y="{gy}" width="{gw:.1f}" height="{gh}" fill="none" stroke="#000" stroke-width="2.4"/>')
    if chords:
        for b in range(b0, b1 + 1):
            x = gl + (b - b0) * STEPS_BAR * px
            ch = chord_name(chords(b))
            out.append(f'<text x="{x + STEPS_BAR * px / 2:.1f}" y="32" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="34" class="chordname">{ch}</text>')
            out.append(D.t_(x + 8, 40, str(b), 17, 500, anchor="start", fill_="#555"))
            D.lab(name + " chords", ch, 34, STEPS_BAR * px - 40)
    for s, d, p in (notes or []):
        if not (t0 <= s < t0 + T) or p not in rows:
            continue
        x = gl + (s - t0) * px + 2
        y = gy + (len(rows) - 1 - rows.index(p)) * rh + 4
        out.append(f'<rect class="pn" x="{x:.1f}" y="{y}" width="{d * px - 4:.1f}" height="{rh - 8}" rx="4" fill="{color or ACCENT}" stroke="#000" stroke-width="3"/>')
    if count:
        for b in range(b0, b1 + 1):
            for beat in range(4):
                x = gl + ((b - b0) * STEPS_BAR + beat * 4 + 2) * px
                out.append(D.t_(x, gy + gh + 28, str(beat + 1), 19, 700 if beat == 0 else 500, fill_="#000" if beat == 0 else "#666"))
        for b in range(b0, b1 + 1):
            x = gl + (b - b0) * STEPS_BAR * px
            out.append(D.t_(x + 6, gy + gh + 56, f"{fmt(rnd((b - 1) * bar_len(bpm), 3))} s", 18, 600, anchor="start", fill_=ACCENT))
    return padded("".join(out), W, gy + gh + (66 if count else 6), 16)


def lead_chart(name, b0, b1, W=1500):
    return roll_body(name, LEAD, LEAD_ROWS, b0, b1, lambda b: bar_chord(b), W)


def cue_chart(name, W=1500):
    return roll_body(name, CUE, CUE_ROWS, 1, CUE_LEN, lambda b: CUE_CHORDS[b - 1], W)


def blank_chart(name, W=1500, b0=1, b1=4):
    return roll_body(name, None, LEAD_ROWS, b0, b1, None, W)


def loop_body(name="loop", W=1500):
    """The loop: eight bars on a ruler, the cycle area from bar 1 to the start of bar 9 with the locators, an arrow back to the start, and a note that ends before the loop end."""
    out = []
    gl = 60
    gw = W - gl - 60
    bw = gw / LOOP
    ry, rh = 120, 46
    out.append(D.t_(gl, 34, "CYCLE AREA", 30, 700, anchor="start", fill_=ACCENT))
    out.append(f'<rect class="cyc" x="{gl}" y="{ry - 40}" width="{gw:.1f}" height="30" rx="8" fill="{ACCENT}" stroke="#000" stroke-width="3.4"/>')
    t = f"left locator: bar 1 (0 s)"
    out.append(D.t_(gl + 14, ry - 18, t, 20, 700, anchor="start", fill_="#fff"))
    D.lab(name + " locators", t, 20, 400)
    t = f"right locator: start of bar 9 ({fmt(loop_s(BPM, LOOP))} s)"
    out.append(D.t_(gl + gw - 14, ry - 18, t, 20, 700, anchor="end", fill_="#fff"))
    D.lab(name + " locators", t, 20, 520)
    for b in range(LOOP):
        x = gl + b * bw
        out.append(f'<rect class="lbar" x="{x:.1f}" y="{ry}" width="{bw:.1f}" height="{rh}" fill="{ACC_LIGHT if b % 2 == 0 else "#fff"}" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(x + bw / 2, ry + 32, str(b + 1), 28, 700))
        out.append(D.t_(x + 6, ry + rh + 26, f"{fmt(b * bar_len(BPM))} s", 19, 600, anchor="start", fill_="#444"))
    out.append(D.t_(gl + gw + 4, ry + rh + 26, f"{fmt(loop_s(BPM, LOOP))} s", 19, 700, anchor="end", fill_=ACCENT))
    # the last note ends before the loop end; a gap of one beat
    ny = ry + rh + 64
    out.append(D.t_(gl, ny + 20, "LAST NOTE", 22, 700, anchor="start"))
    nx0, nx1 = gl + gw - 2.0 * bw, gl + gw - 0.25 * bw
    out.append(f'<rect x="{nx0:.1f}" y="{ny}" width="{nx1 - nx0:.1f}" height="34" rx="6" fill="#fff" stroke="#000" stroke-width="3.4"/>')
    out.append(D.t_((nx0 + nx1) / 2, ny + 25, "ends before the loop end", 21, 600, "Source Sans 3"))
    D.lab(name + " note", "ends before the loop end", 21, nx1 - nx0 - 14)
    # the wrap arrow, below
    ay = ny + 92
    out.append(f'<path d="M {gl + gw:.1f} {ay - 24} L {gl + gw:.1f} {ay} L {gl:.1f} {ay} L {gl:.1f} {ay - 24}" fill="none" stroke="{ACCENT}" stroke-width="6" stroke-linejoin="round"/>')
    out.append(f'<path d="M {gl - 14:.1f} {ay - 18} L {gl:.1f} {ay - 38} L {gl + 14:.1f} {ay - 18} Z" fill="{ACCENT}" stroke="{ACCENT}" stroke-width="3" stroke-linejoin="round"/>')
    t = "the loop jumps back to bar 1 and plays again"
    out.append(D.t_(gl + gw / 2, ay + 36, t, 26, 700, "Source Sans 3"))
    D.lab(name + " cap", t, 26, gw)
    return padded("".join(out), W, ay + 52, 16)


def chord_body(name="chords", W=1500):
    """The four chords of the loop, two bars each: Roman numeral, chord name and its notes."""
    out = []
    gap = 20
    cw = (W - 3 * gap) / 4
    ch_ = 190
    for i, c in enumerate(THEME_CHORDS):
        x = i * (cw + gap)
        fill = ACC_LIGHT if i % 2 == 0 else "#fff"
        out.append(f'<rect class="cbox" x="{x:.1f}" y="0" width="{cw:.1f}" height="{ch_}" rx="16" fill="{fill}" stroke="#000" stroke-width="5"/>')
        out.append(D.t_(x + 16, 34, f"BARS {2 * i + 1}–{2 * i + 2}", 22, 500, anchor="start"))
        out.append(f'<text x="{x + cw / 2:.1f}" y="112" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="76" class="chordname">{chord_name(c)}</text>')
        out.append(D.t_(x + 18, 168, c[2], 40, 700, anchor="start", fill_=ACCENT))
        notes = " ".join(chord_notes(c))
        out.append(D.t_(x + cw - 18, 168, notes, 34, 600, "Source Sans 3", anchor="end"))
        D.lab(name + " cells", f"BARS {2 * i + 1}–{2 * i + 2}", 22, 200)
        D.lab(name + " notes", notes, 34, cw - 90)
    return padded("".join(out), W, ch_, 16)


def drum_body(name="drums", W=1500):
    """The calm and the intense drum pattern, one bar of 16 steps each: kick, snare and hi-hat lanes; a step is a sixteenth note."""
    out = []
    gl = 250
    gw = W - gl - 10
    cw = gw / STEPS_BAR
    rh = 50
    y0 = 0
    for pi, (ttl, pat) in enumerate((("CALM", DRUMS_CALM), ("INTENSE", DRUMS_INTENSE))):
        top = y0 + 40
        out.append(D.t_(gl, top - 12, ttl, 28, 700, anchor="start", fill_=ACCENT))
        for beat in range(4):
            out.append(D.t_(gl + (beat * 4 + 2) * cw, top - 12, f"beat {beat + 1}", 22, 600))
        for r, ln in enumerate(pat):
            y = top + r * rh
            out.append(D.t_(gl - 16, y + 34, ln, 26, 700, anchor="end"))
            D.lab(name + " lanes", ln, 26, gl - 24)
            for t in range(STEPS_BAR):
                x = gl + t * cw
                out.append(f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{rh}" fill="{"#EDEDED" if (t // 4) % 2 == 0 else "#fff"}" stroke="#000" stroke-width="{2.6 if t % 4 == 0 else .8}"/>')
                if t in pat[ln]:
                    out.append(f'<rect class="hit" x="{x + 6:.1f}" y="{y + 8}" width="{cw - 12:.1f}" height="{rh - 16}" rx="6" fill="{ACCENT if ln != "HI-HAT" else "#000"}"/>')
        gh = len(pat) * rh
        out.append(f'<rect x="{gl}" y="{top}" width="{gw:.1f}" height="{gh}" fill="none" stroke="#000" stroke-width="4"/>')
        y0 = top + gh + 14
    return padded("".join(out), W, y0 + 8, 16)


def dyn_body(W=1600, name="dynamic"):
    """The demo arrangement, 16 bars: the calm loop (bars 1-8) and the intense loop (bars 9-16), five layer lanes and the chord of each pair of bars."""
    out = []
    gl = 230
    gw = W - gl - 12
    NB = 16
    bw = gw / NB
    sec_y, num_y, lane_y0, lh, lg = 0, 56, 70, 50, 10
    lanes = ["CHORDS"] + LAYERS
    for i, (nm, a, b) in enumerate(DYN_SECTIONS):
        x = gl + (a - 1) * bw
        out.append(f'<rect class="sec" x="{x + 2:.1f}" y="{sec_y}" width="{(b - a + 1) * bw - 4:.1f}" height="44" rx="10" fill="{ACCENT if i else "#000"}"/>')
        out.append(D.t_(x + (b - a + 1) * bw / 2, sec_y + 31, f"{nm} LOOP · BARS {a}–{b}", 25, 700, fill_="#fff"))
        D.lab(name + " sections", f"{nm} LOOP · BARS {a}–{b}", 25, (b - a + 1) * bw - 20)
    for b in range(1, NB + 1):
        out.append(D.t_(gl + (b - .5) * bw, num_y + 6, str(b), 16, 600, fill_="#333"))
    for r, ln in enumerate(lanes):
        y = lane_y0 + r * (lh + lg)
        out.append(D.t_(gl - 14, y + lh * 0.64, ln, 22, 700, anchor="end"))
        D.lab(name + " lanes", ln, 22, gl - 20)
        out.append(f'<rect x="{gl}" y="{y}" width="{gw:.1f}" height="{lh}" fill="#fff" stroke="#000" stroke-width="2"/>')
    x = gl + 8 * bw
    out.append(f'<line x1="{x:.1f}" y1="{num_y + 12}" x2="{x:.1f}" y2="{lane_y0 + 6 * (lh + lg)}" stroke="#000" stroke-width="3.4"/>')
    y = lane_y0
    for b in range(1, NB + 1):
        c = bar_chord(b)
        xb = gl + (b - 1) * bw
        out.append(f'<rect class="cbar" x="{xb + 1.5:.1f}" y="{y + 4}" width="{bw - 3:.1f}" height="{lh - 8}" rx="4" fill="{ACC_LIGHT}" stroke="#000" stroke-width="2"/>')
        out.append(D.t_(xb + bw / 2, y + 33, chord_name(c), 19, 700))
    for r, ln in enumerate(LAYERS, start=1):
        y = lane_y0 + r * (lh + lg)
        for i, (nm, a, b) in enumerate(DYN_SECTIONS):
            on = ln in (CALM_LAYERS if i == 0 else INTENSE_LAYERS)
            if not on:
                continue
            fill = "#fff" if (ln == "PERCUSSION" and i == 0) else ACCENT
            out.append(f'<rect class="blk" x="{gl + (a - 1) * bw + 2:.1f}" y="{y + 6}" width="{(b - a + 1) * bw - 4:.1f}" height="{lh - 12}" rx="8" fill="{fill}" stroke="#000" stroke-width="3"/>')
            if ln == "PERCUSSION":
                lbl = "light" if i == 0 else "full"
                out.append(D.t_(gl + (a - 1) * bw + (b - a + 1) * bw / 2, y + 33, lbl, 21, 700, fill_="#000" if i == 0 else "#fff"))
    ya = lane_y0 + 6 * (lh + lg) + 16
    for k in (0, 8, 16):
        x = gl + k * bw
        out.append(f'<line x1="{x:.1f}" y1="{ya - 12}" x2="{x:.1f}" y2="{ya}" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(min(max(x, gl + 20), gl + gw - 24), ya + 26, f"{fmt(k * bar_len(BPM))} s", 20, 600))
    cap = f"At {BPM} BPM a bar lasts {fmt(bar_len(BPM))} s: each 8-bar loop is {fmt(loop_s(BPM, LOOP))} s and both together are {fmt(loop_s(BPM, 2 * LOOP))} s"
    out.append(D.t_(gl + gw / 2, ya + 64, cap, 22, 400, "Source Sans 3"))
    D.lab(name + " cap", cap, 22, gw)
    return padded("".join(out), W, ya + 76, 16)


HX, HY, HW, HH = 2, 283, 1396, 905          # the hero art's drawn area (its bounding box 42..1358 x 323..1148 plus 40 clear on every side)


def hero_body():
    """The pre-made art (art/hero.png, unchanged). The viewBox is the drawn area of the 1400 x 1400 file plus 40 units of clear padding on every side, which --check proves from the file."""
    return (f'<image href="../art/hero.png" x="{-HX}" y="{-HY}" width="1400" height="1400"/>', HW, HH)


DRAWINGS = {"hero": hero_body, "loop": lambda: loop_body("loop deck", 1500), "chords": lambda: chord_body("chords deck", 1500),
            "roll": lambda: lead_chart("roll deck", 1, 4, 1500), "dyn": lambda: dyn_body(1600, "dyn deck")}
DRAWING_PX = {"hero": 1340, "loop": 2000, "chords": 2000, "roll": 2000, "dyn": 2000}
SIDE = {"loop": ["Cycle area: bar 1 to the start of bar 9", "8 bars at 120 BPM last 16 seconds"],
        "chords": ["Two bars on each chord", "Am, F, C and G: i, VI, III and VII"],
        "roll": ["The lead, bars 1–4, over Am and F", "Every note is in the A minor pentatonic scale"],
        "dyn": ["Calm: bass, pad and light percussion", "Intense: all five layers, full percussion"]}
# extra drawings used on pages only, rendered alone on a transparent ground by --check as well
PAGE_DRAWINGS = {"roll-blank2": lambda: blank_chart("roll blank 2", 1500, 5, 8), "loop-page": lambda: loop_body("loop page", 1500), "chords-page": lambda: chord_body("chords page", 1500),
                 "roll-page1": lambda: lead_chart("roll page 1", 1, 4, 1500), "roll-page2": lambda: lead_chart("roll page 2", 5, 8, 1500),
                 "drum-page": lambda: drum_body("drum page", 1500), "dyn-page": lambda: dyn_body(1600, "dyn page"),
                 "cue-page": lambda: cue_chart("cue page", 1500), "roll-blank": lambda: blank_chart("roll blank", 1500),
                 "roll-ex": lambda: roll_body("roll ex", EX_LEAD, LEAD_ROWS, 1, 2, lambda b: bar_chord(b), 1500, bpm=EX_BPM)}


def label_extras():
    for k, fn in PAGE_DRAWINGS.items():
        fn()


def fig(drawing, pct=100, mb=3):
    """A drawing at pct percent of the page width, centred."""
    return f'<div style="width:{pct}%;margin:0 auto {mb}pt">{D.body_svg(drawing)}</div>'

# ================================================================ intro deck: (class, kind, title, body, speaker notes)
SLIDES = [
    (1, "title", "Video Game Music", "A game audio project in Logic Pro",
     "Class 1, the first minute. No audio is included in this deck. Open with the idea: you will compose a looping level theme in Logic Pro, with five layers, a calm version and an intense version, and then a short victory cue. "
     "Nobody needs to read music, and no existing game music is used: every melody in the kit is original, and no game, console or composer is named."),
    (1, "listen", "Think about the player", "Think, then share|Teacher: ask the class to picture a game they have played, with no names needed.|"
     "What was the music doing when the action got fast?|What did it do when you won?|How can music repeat for an hour without being annoying?",
     "Ask the three questions as the slide says. Nothing is played from a speaker. Students will say it got faster, louder or busier when the action did, that it played a fanfare when they won, and that a good loop is one you stop noticing. "
     "Write their words on the board. The project answers each: layers that change with the action, a short cue for the win, and a loop with no seam."),
    (1, "bullets", "What is the video game music project?", "A looping level theme: 8 bars of A minor, 16 seconds|Five layers: bass, pad, arpeggio, lead, percussion|A calm version and an intense version|A victory cue of 5 to 10 seconds in C major",
     "The project in four lines. Every student composes a level theme in A minor at 120 BPM, or at a tempo they choose from 100 to 150, in Logic Pro: the chords on a Chord Track, the loop set with the cycle area, a bass, a pad, an arpeggio, a lead and percussion, "
     "using Session Players such as Drummer and Bass Player where they fit. They make a calm version and an intense version from the same loop, write a victory cue in C major, bounce three files and listen with a checklist. "
     "The model loop is 8 bars at 120 BPM, which lasts 16 seconds. No audio ships: students make every sound."),
    (1, "days", "Three classes", "",
     "The shape of the project. Class 1: how game music works, the tempo and the loop length, the cycle area, the chords and the bass. Class 2: the layers (pad, arpeggio, lead and percussion), Session Players, and the calm and intense versions. "
     "Class 3: the victory cue, the loop test and the bounce, the listening checklists, presentations and reflection. The badge on this slide reads Classes 1 to 3 because it covers all three. "
     "With two classes, do the loop and the layers in Class 1 and the dynamic versions, the cue and the bounce in Class 2; with four, add a day for presentations."),
    (1, "bullets", "How game music works", "Loops: music that repeats|Layers: parts added or taken away|Stingers: short cues, like a win|Chiptune: bright synth voices",
     f"Class 1. Four ideas. A loop is written so its end joins its start with no gap, because a player may stay in one place a long time. Layers let the same loop change: add the arpeggio and the lead and the music feels more urgent; take them away and it relaxes. "
     f"A stinger is a short cue for one event, and the victory cue in this project is one. Chiptune is a generic word for music made with simple, bright synthesizer voices; it is one style among many in game audio. "
     f"The design page, page {pg('design')}, has these ideas with questions students answer."),
    (1, "pic", "The loop and the cycle area", "loop",
     f"Class 1. The loop on one slide. Eight bars at 120 BPM last 8 × 4 × 60 ÷ 120 = 16 seconds. In Logic the loop points are the left and right locators of the cycle area: bar 1 and the start of bar 9. A loop that starts at bar 1 and is 8 bars long ends where bar 9 begins, not at bar 8. "
     f"The last note ends before the loop end so nothing is cut and no tail crosses the join. At 44.1 kHz, 16 seconds is 705,600 samples. The loop page is page {pg('loop')}, with a table of lengths at six tempos."),
    (1, "steps", "Set the loop in Logic", "Set the tempo in the control bar to 120 BPM, or your own|Work out the loop’s seconds: bars × 240 ÷ BPM|Turn on Cycle in the control bar (or press C)|Drag in the upper part of the bar ruler from bar 1 to bar 9|Press play and listen to the join",
     f"Class 1. Demonstrate on the projector. Set the project tempo, then calculate the loop’s length before drawing it: bars × 4 beats × 60 ÷ BPM, which is bars × 240 ÷ BPM. Turn on Cycle and drag in the upper part of the bar ruler; the strip that appears is the cycle area. "
     f"The locators can also be typed or set from a selected region with Command-U. The quick reference is page {pg('logicref')}."),
    (1, "pic", "Four chords, two bars each", "chords",
     f"Class 1. The chords of the level theme: Am, F, C and G, two bars each. In A minor they are the i, VI, III and VII chords. Each is a triad: Am is A C E, F is F A C, C is C E G and G is G B D. "
     f"These are common chords and nobody owns them; the melodies are what is original. The chord page is page {pg('chords')}, which spells every chord with its MIDI notes."),
    (1, "steps", "Chords and bass", "Show the Chord Track in the Global Tracks (press G)|Add Am at bar 1, F at bar 3, C at bar 5 and G at bar 7|Add a Bass Player or play roots on a Software Instrument|Turn the pad on: whole-note triads on the same chords|Loop it and listen",
     f"Class 1. Demonstrate on the projector. Press G or use the Global Tracks button to show the Chord Track; place the playhead, use the Add Chord button in the track header and edit each chord. A chord holds until the next one starts. "
     f"A Bass Player Session Player follows the Chord Track; or draw the root pattern from page {pg('chords')} in the Piano Roll. For the pad, a Keyboard Player region also follows the chords, or play whole-note triads. By the end of Class 1 every student should have the chords, a bass and the loop running."),
    (2, "bullets", "Five layers, five jobs", "Bass: low, plays the roots|Pad: middle, long chords that fill the space|Arpeggio: higher, moving notes that add energy|Lead: highest, the tune|Percussion: the pulse that holds it together",
     f"Class 2. Each layer has its own register and its own job. If two layers do the same job in the same register they blur. The bass anchors the chords; the pad is the glue; the arpeggio adds motion; the lead is what the player will hum; percussion keeps time. "
     f"The layers page, page {pg('layers')}, names the Logic tool for each layer."),
    (2, "steps", "Use the Session Players", "Add a Drummer track and choose an electronic kit|Add a Bass Player that follows the Chord Track|Add a Keyboard Player for the pad|Open each region’s editor and choose a style and how busy it plays|Regenerate or edit until it fits the loop",
     f"Class 2. Session Players are virtual players that follow your chords. The Drummer uses Drum Kit Designer for acoustic kits and Drum Machine Designer for electronic kits; for a game sound choose an electronic drummer. "
     f"The Bass Player and Keyboard Player follow the Chord Track and have styles, some of them synth styles, if your version offers them. Each Session Player region has an editor where you choose the style and presets. "
     f"Students can convert a region to MIDI to edit single notes, after which it is an ordinary MIDI region. Page {pg('logicref')} has the quick reference."),
    (2, "bullets", "Calm and intense percussion", "Calm: kick on beats 1 and 3, light hi-hat on the beat|Intense: kick on 1, 2.5, 3 and 4.5; snare on 2 and 4|Intense hi-hat plays every eighth note|Same bar, same length: only the pattern changes",
     f"Class 2. The two drum patterns are on 16-slot grids, one slot to a sixteenth note. The calm bar has a kick on slots 1 and 9 and a hi-hat on every beat. The intense bar has a kick on slots 1, 7, 9 and 15, a snare on slots 5 and 13 (beats 2 and 4) and a hi-hat on every eighth note. "
     f"Both are one bar, so either can loop for the whole 8 bars. The groove page is page {pg('groove')}. A Drummer region can do both: change the style and the loudness of the region, or use the Step Sequencer."),
    (2, "pic", "The lead in the Piano Roll", "roll",
     f"Class 2. This chart shows bars 1 to 4 of the lead. Each column is a sixteenth note and each row a pitch; the chord of each bar is named at the top and the start time of each bar in seconds sits below. Logic labels MIDI note 60 as C3. "
     f"Every note is in the A minor pentatonic scale, A C D E G, which sounds right over all four chords. The last note of bar 8 ends before the loop end. Bars 5 to 8 are on page {pg('melody')}, and every note is listed with its bar, beat and sixteenth on page {pg('notes')}."),
    (2, "steps", "Enter the notes and the arpeggio", "Double-click the region to open the Piano Roll|Set the grid to sixteenth notes|Draw each note at its bar, beat and sixteenth|Add the Arpeggiator in the MIDI FX slot for the arpeggio|Choose a bright synth sound for the lead",
     f"Class 2. Demonstrate the first phrase on the projector. Create a MIDI region on a Software Instrument track for bars 1 to 8, double-click it to open the Piano Roll, set the grid to sixteenths and draw the notes from the list on page {pg('notes')}: a position is bar, beat and sixteenth, "
     f"so 1.2.3 means bar 1, beat 2, sixteenth 3. The number in brackets is the length in sixteenths. For the arpeggio, hold the chord notes in a region and put the Arpeggiator MIDI plug-in on the track, or draw the notes. "
     f"A synth sound for the lead can come from Retro Synth or Alchemy: a simple bright patch such as a square or pulse wave suits chiptune."),
    (2, "pic", "Calm and intense", "dyn",
     f"Class 2. The demo arrangement. Bars 1 to 8 are the calm loop: bass, pad and light percussion. Bars 9 to 16 are the intense loop: the arpeggio and the lead come in and the percussion goes full. Both loops are 8 bars, 16 seconds at 120 BPM, so together they last 32 seconds. "
     f"In a game the music would switch at the end of a loop so the beat stays in time; the arrangement shows that switch at bar 9. In Logic the same idea can be done with mutes, with volume automation or, if your version has Live Loops, with scenes. The dynamic page is page {pg('dynamic')}."),
    (3, "bullets", "The victory cue", "5 to 10 seconds, in C major|Four bars at 120 BPM is 8 seconds|Starts with a rising gesture|Ends on the tonic, the longest note",
     f"Class 3. A cue does not loop, so it needs a real ending. At 120 BPM a bar is 2 seconds, so 3 to 5 bars land inside the 5 to 10 second window; the cue page has a table at three tempos. The model cue is 4 bars, 8 seconds: a rising C major arpeggio, then F and G, "
     f"and a long C that ends 7.5 seconds in, leaving half a second of tail. C major is the relative major of A minor, so the cue sounds related to the theme but brighter. Students write their own from the chart’s idea. The cue page is page {pg('cue')}."),
    (3, "bullets", "Test the loop, then bounce", "Listen to the join in Cycle mode for a full minute|Bounce: with Cycle on, it follows the loop|Loop the bounce to hear the join again|Check the peaks stay below 0 dBFS",
     f"Class 3. Three checks before handing in. First, listen in Cycle mode with your eyes closed: if you can hear where the loop restarts, find out why (a note crossing the end, a tail cut off, a layer that starts late). "
     f"Second, bounce the cycle range with File, Bounce, Project or Section: with Cycle on, the bounce range follows the locators, and the Include Audio Tail option, if your version has it, keeps a reverb tail. "
     f"Third, drag the bounce into a new project, select its region and turn on its Loop checkbox in the Region parameters of the Inspector: that is how a game would hear it. Page {pg('export')} has the checklist."),
    (3, "check", "What you turn in", "Calm loop, intense loop and victory cue, bounced|Zipped .logicx project|Named: Your Name – Level Theme|Loop length in seconds on the loop page|Self checklist and peer checklist|Reflection page and rubric self-score",
     "Class 3. The submission checklist, shortened to fit the slide. Show where students hand in. The file name is Your Name, then Level Theme, and each bounce adds calm, intense or cue. Check the lengths before students bounce: "
     "the loops should be 8 bars, 16 seconds at 120 BPM (or the student’s own number written on the loop page), and the cue 5 to 10 seconds."),
    (3, "rubric", "How it’s scored", "",
     "The rubric: five categories, each scored 1 to 5, for a total out of 25. Students score themselves first; the final grade is the average of their score and yours. "
     "The slide reads the 5 column of each category aloud. Hand out the rubric page so students can self-score before they present."),
    (3, "bullets", "Listening and presenting", "Play your calm loop, then your intense loop, then your cue|Say your tempo and your loop length in seconds|Your three questions for classmates|Fill in a classmate’s peer checklist",
     "Class 3, presentations. Each student plays the calm loop, the intense loop and the cue, and says the tempo and the loop length in seconds. Students write three questions they want classmates to answer, and each listener fills in a peer checklist: "
     "could you hear the loop restart, did the layers have different jobs, did the intense version change, did the cue end clearly. The checklist is on the export page and the feedback planner is on the present page."),
    (3, "closer", "One last thing…", "Make the loop invisible.|Give every layer a job.|Let the music follow the player.|End the win on the tonic.",
     "Close with a listening day: play a loop three times and ask the class whether they could find the seam. Then ask which layer they would add first if the player were in danger, and which they would remove. "
     "Ask a few students what they changed after their classmate’s checklist. No audio is included in this resource; the music is the students’ own."),
]
SL = {}
for _i, _s in enumerate(SLIDES, start=1):
    SL.setdefault(_s[0], [_i, _i])[1] = _i


def sl(c):
    return SL[c][0], SL[c][1]


PACING = [
    {"n": 1, "owner": "Hear how game music works, choose a tempo and a loop length, set the loop and build the chords and the bass.",
     "do": f"Slides {sl(1)[0]}–{sl(1)[1]}: the think-and-share, the project, the three classes, loops and layers, the cycle area, the four chords and the Chord Track. Hand out the design, loop and chord pages. "
           "Before they leave, students have the tempo set, the loop length worked out in seconds, the cycle area drawn, the chords entered and a bass part playing.",
     "slides": sl(1), "pages": ["design", "loop", "chords", "proj1", "proj2", "proj3", "vocab"],
     "deck": "Loops · cycle area · chords"},
    {"n": 2, "owner": "Add the pad, the arpeggio, the lead and the percussion, and make a calm and an intense version.",
     "do": f"Slides {sl(2)[0]}–{sl(2)[1]}: the five layers, the Session Players, calm and intense percussion, the lead chart, entering notes and the dynamic arrangement. Demonstrate a Session Player region, then walk the room with one question: "
           "which layer is doing the same job as another?",
     "slides": sl(2), "pages": ["layers", "groove", "melody", "notes", "dynamic", "present"], "deck": "Layers · Session Players · calm and intense"},
    {"n": 3, "owner": "Write the victory cue, test and bounce, listen with checklists, present and reflect.",
     "do": f"Slides {sl(3)[0]}–{sl(3)[1]}: the victory cue, the loop test and bounce, what to turn in, the rubric, presentations and the wrap-up. Students write the cue, test the loop, bounce three files, trade peer checklists and present.",
     "slides": sl(3), "pages": ["cue", "export", "rubric", "present", "reflect"], "deck": "Victory cue · export · listening"},
]
PACING_EXTRA = (
    '<div class="cols" style="margin-top:4pt;gap:14pt"><div class="box acc-b"><span class="k">The one thing to do on Class 1</span>'
    '<p style="margin:0;font-size:10.6pt">Make sure every student leaves with the tempo set, the loop length written in seconds, the cycle area from bar 1 to the start of bar 9 and the four chords on a Chord Track, so that Class 2 '
    'is all layers. Open each project and listen to the loop go round twice before they go.</p></div>'
    '<div class="box"><span class="k">With two or four periods</span><p style="margin:0;font-size:10.6pt"><b>Two classes:</b> Class 1 is the loop, the chords, the bass and the pad; '
    'Class 2 is the arpeggio, the lead, the percussion, the calm and intense versions, a short cue and the bounce. <b>Four classes:</b> keep Classes 1 and 2, then spend Class 3 on the cue and the loop test, and '
    'Class 4 on the bounce, the listening checklists and presentations.</p></div></div>')
PACING_SIZE = 10.4
TN2_SIZE = 9.6

SHOTS1 = [("pacing", "Pacing guide", "3 class periods, slide by slide"), ("loop", "The loop page", "bars, seconds and cycle area"), ("chords", "Chords", "Am, F, C and G, spelled out"),
          ("melody", "Piano-roll charts", "the whole lead"), ("dynamic", "Calm and intense", "layers, bar by bar")]     # 120 dpi page shots: the cover mockup and thumbnails 2 and 3
SHOTS2 = [1, 6, 8, 12, 15, 17]
SHOTS3 = [("tn1", "Teacher notes"), ("example", "Worked example"), ("rubric", "Rubric"), ("design", "Design page"), ("cue", "Victory cue"), ("export", "Export")]     # 80 dpi page shots for thumbnail 4
PREVIEW_PICKS = ["pacing", "loop", "melody", "dynamic"]

COVER_A = "A looping level theme and a victory cue"
COVER_C = "Logic Pro · loops · layers · Session Players"
PDF_COVER = dict(a=26, b=60, c=17, art=6.2)
SQ_COVER = dict(a=34, b=136, c=26, art=500, gap=18)
SQ_B_LINES = ["Video Game", "Music"]
SQ_SUB = "3 class periods · loop, layers, Session Players, victory cue"
SQ_HEADS = {1: ("Ready to teach Monday", 76, "Pacing, loop page, piano-roll charts and the /25 rubric in one PDF", 28),
            2: ("How it works", 80, "Three steps from the chords to a looping level theme", 28),
            3: ("Everything inside", 72, f"Teacher notes, rubric, worked example and a {len(SLIDES)}-slide deck", 28)}
SQ_BANDS = {1: "8 bars <em>·</em> 120 BPM <em>·</em> 16 seconds",
            2: "Loop <em>·</em> layers <em>·</em> victory cue",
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


def chk_box(items, size=9.8, mb=2):
    return "".join(D.chk(c, 11, f"font-size:{size}pt;line-height:1.28;margin-bottom:{mb}pt") for c in items)


# ================================================================ the teacher pages
def howto_page(n, wm=False):
    parts = [("Teacher pages", "howto", "example", "How to use, overview, setup, pacing, teacher notes, Logic quick reference, worked example"),
             ("Student pages", "design", "reflect", "Design, loop, chords, layers, groove, melody charts, note lists, dynamic layers, victory cue, export and listening checklists, "
              "project sheet (3 pages), rubric, vocabulary, feedback planner, reflection page"),
             ("Intro deck (separate file)", None, None, f"{len(SLIDES)} slides, .pptx + PDF, speaker notes on every slide")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{('pages ' + str(D.IX(f)) + '–' + str(D.IX(l))) if f else 'deck'}</td>"
                  f"<td>{u}</td></tr>" for a, f, l, u in parts)
    inner = (f'<div class="cols"><div>'
             f'{D.H2("What this is", True)}'
             f'<p style="font-size:11.4pt;line-height:1.42">A {CLASSES}-class-period game audio project for high school music technology. Every '
             f'student composes a looping level theme in A minor: 8 bars at 120 BPM (16 seconds) or at a tempo they choose, set with the cycle area, with a bass, a pad, an arpeggio, a lead and percussion, using Session Players where they fit. '
             f'They make a calm version and an intense version from the same loop, write a victory cue of 5 to 10 seconds in C major, then bounce and listen with a self and a peer checklist. It is an original Hudson Beat project.</p>'
             f'{D.H2("Quick start")}<ol>'
             f'<li style="margin-bottom:3pt">Read the pacing guide (page {D.IX("pacing")}) and the teacher notes (pages {D.IX("tn1")}–{D.IX("tn2")}).</li>'
             f'<li style="margin-bottom:3pt">Look at the setup page (page {D.IX("setup")}) and the worked example (page {D.IX("example")}).</li>'
             f'<li style="margin-bottom:3pt">Look at the design, loop, chords, layers and dynamic pages (pages {D.IX("design")}–{D.IX("export")}).</li>'
             f'<li style="margin-bottom:3pt">Print the student pages (pages {D.IX("design")}–{D.IX("reflect")}), one set per student.</li>'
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
             f'<li><b>Pace:</b> Class 1 the loop, the chords and the bass; Class 2 the layers and the two versions; Class 3 the cue, the bounce and presentations (page {D.IX("pacing")}, which also shows two and four periods).</li>'
             f'<li><b>Any time of year:</b> nothing here depends on a season or a holiday.</li>'
             f'<li><b>Grading:</b> the rubric, /{RUBRIC_TOTAL}, the average of the student’s and your score (page {D.IX("rubric")}).</li></ul>'
             f'<div class="box" style="margin-top:6pt"><span class="k">In one sentence</span><p style="margin:0;font-size:12pt">Students learn that '
             f'game music is a loop they can measure, a set of layers they can add and remove, and a short cue that ends on purpose.</p></div>'
             f'</div></div>')
    return D.page("How to use this resource", "START HERE", "Teacher", inner, n, key="howto")


def overview_page(n, wm=False):
    inner = (f'<div class="cols"><div>'
             f'<div class="box inv" style="margin-bottom:6pt"><span class="k">The project in one line</span><p style="margin:0;font-size:12pt">'
             f'<b>{TITLE}</b> · A game audio project · Logic Pro<br>A looping 8-bar theme in A minor at 120 BPM, a calm and an intense version and a victory cue.</p></div>'
             f'{D.H2("What students make")}'
             f'<p style="font-size:11.2pt;line-height:1.42">A level theme of 16 seconds that repeats cleanly. The chords Am, F, C and G sit on a Chord Track, two bars each; the layers are a bass, a pad, an arpeggio, a lead and percussion, with Session Players for the drums and the bass; '
             f'the lead uses only the A minor pentatonic scale A C D E G. A calm version plays three layers and an intense version plays all five. Then a victory cue of 5 to 10 seconds in C major that ends on the tonic. '
             f'Students hand in three bounced files and the zipped .logicx project, plus the checklists and a reflection, then play the files and take questions.</p>'
             f'{D.H2("What this project reinforces")}<p style="font-size:11.2pt;line-height:1.42">{TN_REINFORCES}</p>'
             f'{D.H2("Standards")}<p style="font-size:11.4pt">Supports the National Core Arts Standards for Music (Music Technology, high school): generating '
             f'and developing ideas (MU:Cr2.1), refining work (MU:Cr3.1), presenting work (MU:Pr6.1) and responding to it (MU:Re7.2).</p>'
             f'</div><div>'
             f'{D.H2("Goals", True)}<ul>' + "".join(f"<li style='font-size:11.2pt;line-height:1.4'>{g}</li>" for g in GOALS) + '</ul>'
             f'{D.H2("About the music and the genre words")}<div class="box acc-b" style="padding:5pt 9pt"><p style="margin:0 0 3pt;font-size:9.4pt;line-height:1.3">{THEME}</p>'
             f'<p style="margin:0;font-size:9.4pt;line-height:1.3">{D.fill(THEME_NOTE)}</p></div>'
             f'<div class="box" style="margin-top:6pt;padding:5pt 9pt"><span class="k">At a glance</span><p style="margin:0;font-size:10.2pt;line-height:1.38"><b>Grades</b> {GRADES_TEXT}, music technology or music production · '
             f'<b>Length</b> {CLASSES} class periods (two and four also shown) · <b>Software</b> Logic Pro · <b>You supply</b> Macs with Logic Pro and headphones; a MIDI keyboard is optional · '
             f'<b>Assessment</b> rubric, 5 categories scored 1–5, /{RUBRIC_TOTAL} (page {D.IX("rubric")})</p></div>'
             f'</div></div>')
    return D.page("Project overview", "OVERVIEW", "Game audio project", inner, n, key="overview")


def setup_page(n, wm=False):
    inner = (f'<style>.sb p, .sb li {{ font-size: 11.4pt; line-height: 1.42; margin-bottom: 5pt; }}</style><div class="cols"><div class="big sb">'
             f'{D.H2("You need", True)}<ul>'
             f'<li><b>A Mac with Logic Pro</b> for each student and <b>headphones</b> for everyone. A MIDI keyboard helps but is not needed: the notes are drawn in the Piano Roll.</li>'
             f'<li><b>Logic’s own sounds:</b> the Session Players (Drummer, Bass Player, Keyboard Player) and a synth such as Retro Synth or Alchemy for the lead and the arpeggio. Nobody needs to read notation.</li>'
             f'<li><b>Current Logic Pro:</b> the Session Players need a recent version. If yours is older, students play the bass and the pad by hand and use a drum kit instead of the Drummer.</li>'
             f'<li><b>A place to hand in</b> the three bounced files, the zipped .logicx and the reflection.</li>'
             f'<li><b>Printed student pages</b>, one set each (pages {D.IX("design")}–{D.IX("reflect")}).</li></ul>'
             f'{D.H2("Before Class 1")}'
             + "".join(D.chk(c, 13, "font-size:11.4pt;margin-bottom:7pt") for c in [
                 f"Read the loop page (page {D.IX('loop')}) so you can answer ‘why does an 8-bar loop end at bar 9?’ and ‘how long is it in seconds?’",
                 f"Open Logic and find the Cycle button, the Chord Track, a Drummer region and the Piano Roll (see page {D.IX('logicref')}).",
                 f"Check which Session Players and controls your version shows: Drummer, Bass Player, Keyboard Player, the Arpeggiator and Live Loops.",
                 f"Read the worked example (page {D.IX('example')}) and decide when to show it."]) +
             f'</div><div class="big sb">'
             f'{D.H2("What to watch", True)}'
             f'<p style="font-size:11.2pt">Watch for a loop that clicks at the join, a cycle area that ends at bar 8 instead of the start of bar 9, layers that all play in the same register, an intense version that sounds the same as the calm one, a victory cue longer than 10 seconds, and a mix that clips. {TN_NOTE}</p>'
             f'<div class="box acc-b" style="margin-top:2pt"><span class="k">The genre words</span><p style="margin:0;font-size:10.2pt;line-height:1.38">{D.fill(THEME_NOTE)}</p></div>'
             f'{D.H2("Original music only")}'
             f'<div class="box"><p style="margin:0;font-size:10.2pt;line-height:1.38">{VOICE_NOTE}</p></div>'
             f'<div class="box" style="margin-top:6pt"><span class="k">Listening</span><p style="margin:0;font-size:10.2pt;line-height:1.38">Loops are played many times over, and an intense layer set can be loud. '
             f'Keep headphone volume at a comfortable level, take breaks from long listening in Cycle mode, and let students who are sensitive to repetition or to bright sounds lower the level of the lead and the arpeggio.</p></div>'
             f'</div></div>')
    return D.page("Setup and what to watch", "SETUP", "Teacher", inner, n, key="setup")


# ================================================================ the student pages
def loop_rows():
    rows = []
    for bpm in TEMPOS:
        hi = ' class="hi"' if bpm == BPM else ''
        b, e = ("<b>", "</b>") if bpm == BPM else ("", "")
        rows.append(f"<tr{hi}><td>{b}{bpm}{e}</td><td>{dec(bar_len(bpm), 3)}</td>" + "".join(f"<td>{b}{dec(loop_s(bpm, k), 3)}{e}</td>" for k in LOOP_BARS) + "</tr>")
    return "".join(rows)


def cue_rows():
    rows = []
    for bpm in CUE_TEMPOS:
        cells = ""
        for k in CUE_BARS:
            s = loop_s(bpm, k)
            ok = CUE_MIN <= s <= CUE_MAX
            cells += f"<td>{'<b>' if ok else ''}{dec(s, 3)}{'</b>' if ok else ''}</td>"
        rows.append(f"<tr><td>{bpm}</td>{cells}</tr>")
    return "".join(rows)


def design_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 1: plan the theme. Game music has jobs a song does not. It has to repeat for as long as the player stays, it has to change when the action changes, and it has to celebrate when the player wins, all without a sudden jump. '
                'Read the four ideas, listen for them in game music you know (no names needed) and plan your own.', 11, 4) +
             '<table class="t cc dz" style="margin-top:1pt"><tr><th style="width:17%">Idea</th><th>What it means</th><th style="width:30%">In this project</th></tr>'
             '<tr><td class="l"><b>Loop</b></td><td class="l">Music written to repeat. The end joins the start with no gap, click or sudden change.</td><td class="l">8 bars of A minor, 16 seconds at 120 BPM</td></tr>'
             '<tr><td class="l"><b>Layering</b></td><td class="l">Several parts, each with its own job and register, stacked so each can be heard.</td><td class="l">Bass, pad, arpeggio, lead, percussion</td></tr>'
             '<tr><td class="l"><b>Dynamic music</b></td><td class="l">Music that changes with the player, here by adding or removing layers.</td><td class="l">A calm set and an intense set</td></tr>'
             '<tr><td class="l"><b>Stinger</b></td><td class="l">A short cue for one event that does not loop and needs a real ending.</td><td class="l">A victory cue of 5 to 10 seconds</td></tr></table>'
             '<style>table.dz td { font-size: 10.6pt; padding: 3.5pt 4pt; } table.dz th { font-size: 9.6pt; }</style>'
             f'<div class="box" style="margin-top:5pt;padding:5pt 9pt"><span class="k">Think about a level theme you know (no names needed)</span>'
             + blank_fl([("b", "What was the music doing when the action got fast?"), ("s", None)])
             + blank_fl([("b", "Which parts do I think were added or taken away?"), ("s", None)])
             + blank_fl([("b", "How did I know it was a loop? Or did I not notice?"), ("s", None)])
             + blank_fl([("b", "What did it do when I won or finished a level?"), ("s", None)]) + '</div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:5pt 9pt"><span class="k">My plan</span>'
             + blank_fl([("b", "The level is:"), ("s", None), ("b", "The mood of the calm version:"), ("s", None)])
             + blank_fl([("b", "My tempo:"), ("s", "0.7in"), ("b", "BPM (100 to 150). My loop:"), ("s", "0.6in"), ("b", "bars (8 is the model)")])
             + blank_fl([("b", "My loop lasts:"), ("s", "0.8in"), ("b", "seconds = bars × 240 ÷ BPM = ______ × 240 ÷ ______")])
             + blank_fl([("b", "The mood of the intense version:"), ("s", None)]) + '</div>'
             f'<span class="k" style="margin-top:5pt">My layer plan (fill in as you decide; page {pg("layers")} has the details)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:20%">Layer</th><th>The sound or tool I will use</th><th style="width:13%">Calm?</th><th style="width:13%">Intense?</th></tr>'
             + "".join(f"<tr><td class='l'><b>{ln}</b></td><td style='height:17pt'></td><td></td><td></td></tr>" for ln in LAYERS) + '</table>'
             f'<div class="box" style="margin-top:5pt;padding:5pt 9pt"><span class="k">Check my plan</span>'
             + chk_box(["I chose a tempo from 100 to 150 BPM and a loop length of 8 bars.", "I worked out the loop’s length in seconds with the formula.",
                        "I can say what each of the four ideas means in my own words."]) + '</div>')
    return D.page("Design page · how game music works", "STUDENT", "Class 1", inner, n, wm, name=True, key="design")


def loop_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 2: set the loop. The loop points are the locators of the cycle area. A loop that starts at bar 1 and is 8 bars long ends where bar 9 begins, so the right locator goes at bar 9. '
                'Work out the length first: seconds = bars × 4 beats × 60 ÷ BPM = bars × 240 ÷ BPM.', 10.2, 3) +
             fig(loop_body("loop page", 1500), 100, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.3"><span class="k">Loop length in seconds (the shaded row is the model)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>BPM</th><th>One bar</th><th>4 bars</th><th>8 bars</th><th>16 bars</th></tr>{loop_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Seconds to 3 decimals; a 5 rounds up. At 120 BPM: 8 × 240 ÷ 120 = 16 s, which is 16 × 44,100 = 705,600 samples at 44.1 kHz.</p></div>'
             f'<div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">Set it in Logic</span><ul style="margin:0">'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:1pt">Set the tempo in the control bar.</li>'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:1pt">Turn on Cycle (press C) and drag in the upper ruler from bar 1 to bar 9.</li>'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:0">Play and listen to the join.</li></ul></div></div>'
             f'<div class="box" style="margin-top:4pt;padding:5pt 9pt"><span class="k">A seamless loop: five checks</span><ul style="margin:0">'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:1pt"><b>Locators:</b> bar 1 to the start of bar {LOOP + 1}, not bar {LOOP}.</li>'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:1pt"><b>Notes:</b> every note ends before the loop end; nothing is held across the join.</li>'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:1pt"><b>Tails:</b> a reverb or delay tail is cut off when you bounce; leave the last beat quiet, or bounce with the audio tail and trim.</li>'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:1pt"><b>Harmony:</b> the last chord should lead back to the first (G leads to Am); the last note is one step from the first.</li>'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:0"><b>Test:</b> import the bounce and turn on the region’s Loop checkbox; you should not hear a click or a gap.</li></ul></div>'
             f'<div class="box acc-b" style="margin-top:4pt;padding:4pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 1pt;font-size:9.4pt;line-height:1.3">1. How long is a bar at 100 BPM? 2. How long is a 16-bar loop at 140 BPM? '
             f'3. A loop starts at bar 1 and is 4 bars long: where does the right locator go? 4. How many samples is a 4-bar loop at 120 BPM at 44.1 kHz?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 2.4 s (240 ÷ 100). 2. 27.429 s (16 × 240 ÷ 140). 3. Bar 5. 4. 352,800 (8 s × 44,100).</p></div>'
             f'<div class="box" style="margin-top:4pt;padding:4pt 9pt"><span class="k">My loop</span>'
             + blank_fl([("b", "Tempo:"), ("s", "0.6in"), ("b", "BPM. Bars:"), ("s", "0.6in"), ("b", "Seconds:"), ("s", "0.8in"), ("b", "Left locator:"), ("s", "0.5in"), ("b", "Right:"), ("s", "0.5in")]) + '</div>')
    return D.page("Loop page · tempo, bars and the cycle area", "STUDENT", "Class 1", inner, n, wm, name=True, key="loop")


def chord_rows():
    rows = []
    for i, c in enumerate(THEME_CHORDS):
        rows.append(f"<tr><td><b>{c[2]}</b></td><td class='l'><b>{chord_name(c)}</b></td><td>{' '.join(chord_notes(c))}</td><td>{' '.join(str(m) for m in chord_midi(c, PAD_BASE))}</td>"
                    f"<td class='l'>{2 * i + 1}–{2 * i + 2}</td></tr>")
    return "".join(rows)


def bass_rows():
    rows = []
    for c in THEME_CHORDS:
        nm, notes = bass_names(c)
        rows.append(f"<tr><td class='l'><b>{chord_name(c)}</b></td><td>{nm}</td><td class='l'>{' '.join(str(m) for m in notes)}</td></tr>")
    return "".join(rows)


def arp_rows():
    rows = []
    for c in THEME_CHORDS:
        rows.append(f"<tr><td class='l'><b>{chord_name(c)}</b></td><td>{' '.join(str(m) for m in arp_midi(c))}</td><td class='l'>{' '.join(arp_names(c))}</td></tr>")
    return "".join(rows)


def chords_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 3: build the harmony. The theme has four chords, two bars each, in A minor: Am, F, C and G, the i, VI, III and VII chords. They repeat every 8 bars, and the last chord, G, leads back to the first, Am. '
                'Put them on a Chord Track; a Bass Player and a Keyboard Player follow it.', 10.2, 3) +
             fig(chord_body("chords page", 1500), 100, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.4"><span class="k">The chords, spelled out (MIDI notes stack up from 53)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Numeral</th><th>Chord</th><th>Notes</th><th>MIDI</th><th>Bars</th></tr>{chord_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">A minor triad is a root, a minor third (3 semitones up) and a fifth (7); a major triad has a major third (4).</p></div>'
             f'<div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">In Logic</span><ul style="margin:0">'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:1pt">Show the Chord Track (press G).</li>'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:1pt">Add Am at bar 1, F at 3, C at 5 and G at 7.</li>'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:0">Set the project key to A minor if your version offers it.</li></ul></div></div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:4pt"><div style="flex:1"><span class="k">The bass: roots, four quarter notes a bar</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Chord</th><th>Root</th><th>MIDI: root, root, octave up, root</th></tr>{bass_rows()}</table></div>'
             f'<div style="flex:1"><span class="k">The arpeggio: eight eighth notes a bar</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Chord</th><th>Chord notes (MIDI)</th><th>Plays (1 2 3 4 3 2 3 2)</th></tr>{arp_rows()}</table></div></div>'
             f'<p class="small" style="margin:1pt 0 3pt;font-size:8.6pt">The arpeggio plays the root, 3rd, 5th and octave as 1 2 3 4, in the order 1 2 3 4 3 2 3 2. The pad plays the triad (the first three notes of each row) as whole notes.</p>'
             f'<div class="box" style="margin-top:2pt;padding:4pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 1pt;font-size:9.4pt;line-height:1.3">1. Which notes are in G? 2. Which chord is in bar 5? 3. What is the third note the arpeggio plays over F? 4. Which chord leads back to Am?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. G B D. 2. C. 3. C (F A C F: the third note is C). 4. G.</p></div>'
             f'<div class="box acc-b" style="margin-top:4pt;padding:4pt 9pt"><span class="k">Check my harmony</span>'
             + chk_box(["My Chord Track shows Am, F, C and G, two bars each.", "My bass plays the root of each chord.", "I can name the three notes of each chord."]) + '</div>')
    return D.page("Chords page · Am, F, C and G", "STUDENT", "Class 1", inner, n, wm, name=True, key="chords")


def layers_page(n, wm=False):
    rows = [("BASS", "Low, 41–60", "Anchors the chords with their roots", "Bass Player (follows the Chord Track), or notes in the Piano Roll"),
            ("PAD", "Middle, 53–67", "Long chords that fill the space", "Keyboard Player, or a soft synth with whole-note triads"),
            ("ARP", "Middle to high, 53–72", "Moving notes that add energy", "The Arpeggiator MIDI plug-in on a synth, or notes in the Piano Roll"),
            ("LEAD", "High, 67–81", "The tune the player will hum", "A bright synth (Retro Synth or Alchemy), notes from the charts"),
            ("PERCUSSION", "Unpitched", "The pulse that holds it together", "Drummer with an electronic kit, or the Step Sequencer")]
    trs = "".join(f"<tr><td class='l'><b>{a}</b></td><td>{b}</td><td class='l'>{c}</td><td class='l'>{d}</td></tr>" for a, b, c, d in rows)
    inner = (CSS_CC +
             P_('Step 4: add the layers. Each of the five layers has its own register and its own job, so that every part can be heard. Here is the plan, and the tool in Logic that makes each layer. '
                'Session Players follow your Chord Track, so the bass, the pad and the drums fit the loop at once; you then edit them to suit your level.', 10.2, 3) +
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:14%">Layer</th><th style="width:15%">Register (MIDI)</th><th style="width:28%">Its job</th><th>Logic tool</th></tr>{trs}</table>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">Using a Session Player</span><ul style="margin:0">'
             f'<li style="font-size:9.6pt;line-height:1.3;margin-bottom:2pt">Add the player from the + button: Drummer, Bass Player or Keyboard Player.</li>'
             f'<li style="font-size:9.6pt;line-height:1.3;margin-bottom:2pt">Choose a style that suits a game: an electronic Drummer kit, or a synth style of the Bass Player, if your version has them.</li>'
             f'<li style="font-size:9.6pt;line-height:1.3;margin-bottom:2pt">Open the region’s editor to choose a preset and how busy it plays; regenerate for a new take.</li>'
             f'<li style="font-size:9.6pt;line-height:1.3;margin-bottom:0">To change single notes, convert the region to MIDI. It is then an ordinary MIDI region.</li></ul></div>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Adding layers well</span><ul style="margin:0">'
             f'<li style="font-size:9.6pt;line-height:1.3;margin-bottom:2pt">Add one layer at a time and listen after each.</li>'
             f'<li style="font-size:9.6pt;line-height:1.3;margin-bottom:2pt">Solo a layer to hear its job; mute it to hear what is missing.</li>'
             f'<li style="font-size:9.6pt;line-height:1.3;margin-bottom:2pt">If two layers blur, move one to a different register or make one play less often.</li>'
             f'<li style="font-size:9.6pt;line-height:1.3;margin-bottom:0">Keep the pad and the arpeggio quieter than the lead.</li></ul></div></div>'
             f'<div class="box" style="margin-top:5pt;padding:5pt 9pt"><span class="k">My layers</span>'
             + "".join(blank_fl([("b", f"{nm}:"), ("s", "1.1in"), ("b", "Tool or sound:"), ("s", None), ("b", "Plays in:"), ("s", "0.9in")]) for nm in LAYERS) + '</div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:5pt 9pt"><span class="k">Listen and describe</span><p style="margin:0 0 2pt;font-size:9.8pt;line-height:1.34">Play all five layers together, then mute them one at a time.</p>'
             + blank_fl([("b", "The layer I would miss most is:"), ("s", None)])
             + blank_fl([("b", "Two layers that crowd each other are:"), ("s", None)])
             + blank_fl([("b", "I fixed it by:"), ("s", None)]) + '</div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Check my layers</span>'
             + chk_box(["I have a bass, a pad, an arpeggio, a lead and percussion.", "At least one layer is a Session Player.", "Every layer has its own register and I can hear each one."]) + '</div>')
    return D.page("Layers page · five layers, five jobs", "STUDENT", "Class 2", inner, n, wm, name=True, key="layers")


def groove_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 4, part 1: the percussion. Both patterns are one bar of 16 slots, one slot to a sixteenth note, and both repeat for all 8 bars. The calm pattern is sparse; the intense pattern adds a snare on beats 2 and 4, a busier kick and a hi-hat on every eighth note. '
                'You may use a Drummer instead; the patterns show what to listen for.', 10.2, 3) +
             fig(drum_body("drum page", 1500), 100, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">What changes</span><ul style="margin:0">'
             f'<li style="font-size:9.6pt;line-height:1.3;margin-bottom:2pt"><b>Calm:</b> kick on slots 1 and 9; hi-hat on slots 1, 5, 9 and 13. {sum(len(v) for v in DRUMS_CALM.values())} hits in the bar.</li>'
             f'<li style="font-size:9.6pt;line-height:1.3;margin-bottom:0"><b>Intense:</b> kick on slots 1, 7, 9 and 15; snare on slots 5 and 13; hi-hat on every other slot. {sum(len(v) for v in DRUMS_INTENSE.values())} hits in the bar.</li></ul></div>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Drummer or Step Sequencer</span><ul style="margin:0">'
             f'<li style="font-size:9.6pt;line-height:1.3;margin-bottom:2pt">Drummer: pick an electronic kit and set the loudness and complexity of its region lower for calm and higher for intense.</li>'
             f'<li style="font-size:9.6pt;line-height:1.3;margin-bottom:0">Step Sequencer: on a Drum Machine Designer track, click the slots from the grid.</li></ul></div></div>'
             f'<div class="box" style="margin-top:5pt;padding:5pt 9pt"><span class="k">How long is a slot? (answers below)</span><p style="margin:0 0 2pt;font-size:9.8pt;line-height:1.34">A beat is 60 ÷ BPM seconds and a slot is a quarter of a beat: 15 ÷ BPM. '
             f'At 120 BPM a slot is 0.125 s, a beat 0.5 s and a bar 2 s. 1. How long is a slot at 100 BPM? 2. In which slot does the snare play on beat 4? 3. How many slots are there in 8 bars?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 0.15 s (15 ÷ 100). 2. Slot 13. 3. 128 (8 × 16).</p></div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:5pt 9pt"><span class="k">Make it your own</span><p style="margin:0;font-size:9.8pt;line-height:1.34">Change one thing at a time: move a kick, leave out the hi-hat in bar 8 so the loop breathes, or add a snare fill in the last beat of the intense version. Write the change and why.</p>'
             + blank_fl([("b", "My change:"), ("s", None)]) + blank_fl([("b", "Why:"), ("s", None)]) + '</div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Check my percussion</span>'
             + chk_box(["My calm version has a sparse pattern and my intense version a full one.", "The snare is on beats 2 and 4 in the intense version.", "The percussion repeats cleanly for all 8 bars."]) + '</div>')
    return D.page("Groove page · calm and intense percussion", "STUDENT", "Class 2", inner, n, wm, name=True, key="groove")


def scale_rows():
    return "".join(f"<tr><td><b>{nm}</b></td><td>{deg}</td><td>{', '.join(str(m) for m in LEAD_ROWS if PEN_NAME[m] == nm)}</td></tr>" for nm, deg in (("A", "1 (root)"), ("C", "b3"), ("D", "4"), ("E", "5"), ("G", "b7")))


def melody_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 4, part 2: the whole lead. These two charts hold every note of the lead, a system of four bars each. Each column is a sixteenth note and each row a pitch with its MIDI note number; the chord of each bar is named at the top and the start time of each bar, at 120 BPM, below. '
                'Logic’s Piano Roll labels MIDI 60 as C3. The melody is original to this kit and uses only the A minor pentatonic scale.', 10.0, 2) +
             f'<span class="k" style="margin-top:1pt">Bars 1–4 (Am, F)</span>' + fig(lead_chart("roll page 1", 1, 4, 1500), 100, 1) +
             f'<span class="k" style="margin-top:1pt">Bars 5–8 (C, G)</span>' + fig(lead_chart("roll page 2", 5, 8, 1500), 100, 2) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:.8"><span class="k">The A minor pentatonic scale</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Note</th><th>Degree</th><th>MIDI used</th></tr>{scale_rows()}</table></div>'
             f'<div class="box acc-b" style="padding:4pt 9pt;flex:1.2"><span class="k">How to read the chart</span><p style="margin:0 0 3pt;font-size:9.2pt;line-height:1.3">The left edge of a note is when it starts; its length is how many columns it covers. '
             f'A short note covers 2 columns, a quarter note 4 and a half note 8. The last note, G in bar 8, ends before the loop does and leads by a step back to the A that opens bar 1.</p>'
             f'<span class="k">Check my lead</span>'
             + "".join(D.chk(c, 11, "font-size:9.2pt;line-height:1.26;margin-bottom:1pt") for c in [
                 "My notes sit where the chart puts them.", "No note is held across the loop end.", "I played it with the chords and the groove."]) + '</div></div>')
    return D.page("Melody page · the charts for the lead", "STUDENT", "Class 2", inner, n, wm, name=True, key="melody")


def note_rows():
    out = []
    for nm, why, a, b in LEAD_PHRASES:
        ns = [x for x in LEAD if a <= x[0] < b]
        txt = " · ".join(note_text(x) for x in ns)
        out.append(f'<div class="box" style="padding:3pt 8pt;margin-bottom:3pt"><p style="margin:0;font-size:8.8pt;line-height:1.34"><b style="font-family:Oswald;text-transform:uppercase">{nm}</b> ({why}, {len(ns)} notes): {txt}</p></div>')
    return "".join(out)


def notes_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 4, part 3: the note lists, and a lead of your own. Each note is written as bar.beat.sixteenth, then the pitch name and MIDI number, then its length in sixteenths in brackets. For example, 1.2.3 means bar 1, beat 2, sixteenth 3. '
                'Use the lists to enter the charted lead, or to check yours.', 9.8, 3) +
             note_rows() +
             f'<span class="k" style="margin-top:3pt">Write a lead of your own (bars 1–8, one chart for each four bars). Mark each note on the grid.</span>'
             f'<div style="margin:0 0 2pt">{D.body_svg(blank_chart("roll blank", 1500))}</div>'
             f'<div style="margin:0 0 2pt">{D.body_svg(blank_chart("roll blank 2", 1500, 5, 8))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:4pt 9pt"><span class="k">Rules for your lead</span><ul style="margin:0">'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:1pt">Use only G, A, C, D and E (the rows of the chart).</li>'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:1pt">Every note ends before the loop end, so none crosses the join.</li>'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:1pt">Leave a rest or a long note where you want the listener to breathe.</li>'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:0">End the loop on a note a step or two from the first.</li></ul></div>'
             f'<div class="box" style="padding:4pt 9pt"><span class="k">My notes</span>'
             + blank_fl([("b", "Bars 1–2:"), ("s", None)]) + blank_fl([("b", "Bars 3–4:"), ("s", None)]) + blank_fl([("b", "Bars 5–6:"), ("s", None)]) + blank_fl([("b", "Bars 7–8:"), ("s", None)]) + '</div></div>')
    return D.page("Note lists · the lead and your own lead", "STUDENT", "Class 2", inner, n, wm, name=True, key="notes")


def layer_rows():
    rows = []
    for ln in LAYERS:
        c = "yes" if ln in CALM_LAYERS else "no"
        i = "yes" if ln in INTENSE_LAYERS else "no"
        extra = {"PERCUSSION": ("light pattern", "full pattern")}.get(ln, ("", ""))
        rows.append(f"<tr><td class='l'><b>{ln}</b></td><td>{'<b>yes</b>' if c == 'yes' else 'no'}{(' (' + extra[0] + ')') if c == 'yes' and extra[0] else ''}</td>"
                    f"<td>{'<b>yes</b>' if i == 'yes' else 'no'}{(' (' + extra[1] + ')') if extra[1] else ''}</td></tr>")
    return "".join(rows)


def dynamic_page(n, wm=False):
    mine = "".join("<tr><td style='height:14pt'></td><td></td><td></td><td></td></tr>" for _ in range(3))
    inner = (CSS_CC +
             P_(f'Step 5: make it dynamic. One loop can have two moods. The calm version plays three layers, the intense version all five, and the percussion changes from the light pattern to the full pattern. '
                f'Each loop is 8 bars: {fmt(loop_s(BPM, LOOP))} seconds at {BPM} BPM, so the two together last {fmt(loop_s(BPM, 2 * LOOP))} seconds.', 10.2, 3) +
             f'<div style="margin:0 0 3pt">{D.body_svg(dyn_body(1600, "dyn page"))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.2"><span class="k">Which layers play</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Layer</th><th>Calm loop</th><th>Intense loop</th></tr>{layer_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Calm: {len(CALM_LAYERS)} layers. Intense: {len(INTENSE_LAYERS)} layers. Start of bar 9 = 8 × 240 ÷ 120 = 16 s.</p></div>'
             f'<div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">Three ways to switch in Logic</span><ul style="margin:0">'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:1pt"><b>Mute:</b> mute the arpeggio and the lead, bounce the calm loop; unmute, bounce the intense loop.</li>'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:1pt"><b>Automation:</b> press A and draw a volume change for a layer at bar 9.</li>'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:0"><b>Live Loops:</b> if your version has it, put each version in a scene and trigger it.</li></ul></div></div>'
             f'<div class="box" style="margin-top:4pt;padding:5pt 9pt"><span class="k">Why switch at the loop end?</span><p style="margin:0;font-size:9.8pt;line-height:1.34">In a game the player acts at any moment, but the music switches at the end of a loop (or the end of a bar) so the beat stays in time. '
             f'A switch in the middle of a bar would put the new layers off the beat. In this project the intense layers enter exactly at bar 9, the start of the second loop.</p></div>'
             f'<span class="k" style="margin-top:4pt">My two versions (my tempo: ________ BPM, one loop: ________ s)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:18%">Version</th><th>Layers that play</th><th>What it feels like</th><th style="width:16%">Bounced file</th></tr>{mine}</table>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">Check the versions</span>'
             + chk_box(["The calm version has 3 layers and a light percussion pattern.", "The intense version has all 5 layers and the full pattern.", "Both loops are 8 bars and loop cleanly on their own."], 9.6) + '</div>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Ideas to try (pick one)</span><ul style="margin:0"><li style="font-size:9.6pt;line-height:1.3;margin-bottom:1pt">Add the arpeggio first, then the lead, as two steps of intensity.</li>'
             f'<li style="font-size:9.6pt;line-height:1.3;margin-bottom:1pt">Raise the pad’s volume in the calm loop for a warmer mood.</li>'
             f'<li style="font-size:9.6pt;line-height:1.3;margin-bottom:0">Write a one-bar fill for the switch.</li></ul></div></div>')
    return D.page("Dynamic page · calm and intense", "STUDENT", "Class 2", inner, n, wm, name=True, key="dynamic")


def cue_notes_rows():
    out = []
    for nm, why, a, b in CUE_PHRASES:
        ns = [x for x in CUE if a <= x[0] < b]
        txt = " · ".join(note_text(x) for x in ns)
        out.append(f'<div class="box" style="padding:3pt 8pt;margin-bottom:3pt"><p style="margin:0;font-size:8.8pt;line-height:1.34"><b style="font-family:Oswald;text-transform:uppercase">{nm}</b> ({why}, {len(ns)} notes): {txt}</p></div>')
    return "".join(out)


def cue_page(n, wm=False):
    ends = max(s + d for s, d, _ in CUE)
    inner = (CSS_CC +
             P_(f'Step 6: write the victory cue. A cue is a stinger: it plays once, so it needs a rising gesture at the start and an ending. The model is {CUE_LEN} bars of C major at {BPM} BPM: '
                f'{CUE_LEN} × 240 ÷ {BPM} = {fmt(loop_s(BPM, CUE_LEN))} seconds. Its last note, C, is the tonic and the longest note, and it stops at {fmt(ends * sixteenth(BPM))} seconds, leaving a tail before the end of the bar.', 10.2, 3) +
             f'<div style="margin:0 0 3pt">{D.body_svg(cue_chart("cue page", 1500))}</div>'
             f'{cue_notes_rows()}'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:3pt"><div style="flex:1.2"><span class="k">Cue length in seconds (bold is inside 5 to 10 s)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>BPM</th><th>2 bars</th><th>3 bars</th><th>4 bars</th><th>5 bars</th></tr>{cue_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Seconds = bars × 240 ÷ BPM. 5 and 10 seconds count as inside.</p></div>'
             f'<div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">What makes a cue say ‘you won’</span><ul style="margin:0">'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:1pt">A rising gesture, such as the notes of a major chord going up.</li>'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:1pt">A major key, here C major (A minor’s relative major).</li>'
             f'<li style="font-size:9.2pt;line-height:1.28;margin-bottom:0">An ending on the tonic, held, with no new notes after it.</li></ul></div></div>'
             f'<div class="box" style="margin-top:4pt;padding:4pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 1pt;font-size:9.4pt;line-height:1.3">1. How long is a 3-bar cue at 140 BPM? 2. Is a 5-bar cue at 100 BPM inside the window? '
             f'3. At 120 BPM, how long is the final note (12 sixteenths)?</p><p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 5.143 s (3 × 240 ÷ 140), inside. 2. No: 12 s. 3. 1.5 s (12 × 0.125).</p></div>'
             f'<div class="box acc-b" style="margin-top:4pt;padding:4pt 9pt"><span class="k">My cue</span>'
             + blank_fl([("b", "Key:"), ("s", "0.7in"), ("b", "Tempo:"), ("s", "0.6in"), ("b", "BPM. Bars:"), ("s", "0.5in"), ("b", "Seconds:"), ("s", "0.7in"), ("b", "Ends on:"), ("s", "0.5in")])
             + blank_fl([("b", "How it is related to my level theme:"), ("s", None)]) + '</div>'
             f'<div class="box" style="margin-top:4pt;padding:4pt 9pt"><span class="k">Check my cue</span>'
             + chk_box(["My cue lasts between 5 and 10 seconds.", "It ends on the tonic and the last note is the longest.", "It is bounced as its own file with a short tail."], 9.6) + '</div>')
    return D.page("Cue page · the victory cue", "STUDENT", "Class 3", inner, n, wm, name=True, key="cue")


def export_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 7: export, listen and present. Test the loop, bounce three files, then listen twice: once with the self checklist, once with a classmate’s peer checklist. Make at least one change from the feedback.', 10.2, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:7pt 10pt"><span class="k">Test the loop</span><ol style="margin:0;padding-left:15pt">'
             f'<li style="font-size:10.6pt;line-height:1.3;margin-bottom:2pt">Play in Cycle mode for a full minute with your eyes closed.</li>'
             f'<li style="font-size:10.6pt;line-height:1.3;margin-bottom:2pt">Bounce the cycle range, then drag the bounce into a new track or project.</li>'
             f'<li style="font-size:10.6pt;line-height:1.3;margin-bottom:2pt">Select its region and turn on the Loop checkbox in the Inspector.</li>'
             f'<li style="font-size:10.6pt;line-height:1.3;margin-bottom:0">Listen at the join for a click, a gap or a cut-off tail.</li></ol></div>'
             f'<div class="box" style="padding:7pt 10pt"><span class="k">Bounce three files</span><ul style="margin:0">'
             f'<li style="font-size:10.6pt;line-height:1.3;margin-bottom:2pt"><b>Calm loop:</b> Cycle on, bars 1–9, calm layers only.</li>'
             f'<li style="font-size:10.6pt;line-height:1.3;margin-bottom:2pt"><b>Intense loop:</b> the same range with all five layers.</li>'
             f'<li style="font-size:10.6pt;line-height:1.3;margin-bottom:2pt"><b>Victory cue:</b> its own bars, with the tail.</li>'
             f'<li style="font-size:10.6pt;line-height:1.3;margin-bottom:0">File › Bounce › Project or Section (Command-B), MP3 or WAV. With Cycle on, the bounce range follows the cycle area.</li></ul></div></div>'
             f'<div class="box" style="margin-top:8pt;padding:7pt 10pt"><span class="k">Levels</span><p style="margin:0;font-size:10.6pt;line-height:1.34">Keep the master’s peaks below 0 dBFS in the intense version, the loudest. '
             f'The calm version should be quieter by how the layers are chosen, not by turning the whole project down. Check the Mixer (key command X, if your version has it) and the master meter.</p></div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:8pt"><div class="box acc-b" style="padding:7pt 10pt"><span class="k">Self listening checklist</span>'
             + chk_box(["I cannot hear where the loop restarts.", "Every layer has its own job and register.", "The calm and intense versions sound clearly different.",
                        "The victory cue is 5 to 10 seconds and ends on the tonic.", "Nothing clips and the files are cut to their bars.", "I wrote my loop’s length in seconds."], 10.6) + '</div>'
             f'<div class="box" style="padding:7pt 10pt"><span class="k">Peer listening checklist</span><p style="margin:0 0 2pt;font-size:9.2pt">Listener’s name: ____________________</p>'
             + chk_box(["I could not find the seam in the loop.", "I could name what each layer was doing.", "The intense version felt more urgent.",
                        "The cue sounded like a win.", "One thing I would change:", "One thing I would keep:"], 10.6) + '</div></div>'
             f'<div class="box" style="margin-top:8pt;padding:7pt 10pt"><span class="k">After the checklists, I made these changes</span>'
             + blank_fl([("b", "Change 1:"), ("s", None)]) + blank_fl([("b", "Change 2:"), ("s", None)]) + blank_fl([("b", "My final loop length is:"), ("s", "0.8in"), ("b", "seconds and my files are named:"), ("s", None)]) + '</div>')
    return D.page("Export page · test, bounce and listen", "STUDENT", "Class 3", inner, n, wm, name=True, key="export")


# ================================================================ worked example (1 page)
def example_page(n, wm=False):
    qs = " ".join(f"{i + 1}. {q}" for i, q in enumerate(EX_QUESTIONS))
    rows = [("Key and tempo", f"A minor, {EX_BPM} BPM, 4/4; a bar is {dec(bar_len(EX_BPM), 3)} s"), ("Loop", f"8 bars, cycle area bar 1 to the start of bar 9, {dec(loop_s(EX_BPM, LOOP), 3)} s"),
            ("Chords", "Am bars 1–2, F 3–4, C 5–6, G 7–8"), ("Bass and pad", "A Bass Player follows the Chord Track; a Keyboard Player plays the pad"),
            ("Arpeggio and lead", "The Arpeggiator on a synth; a lead edited from the charts, bars 1–2 shown below"), ("Percussion", "An electronic Drummer: light for calm, full for intense"),
            ("Calm and intense", "Calm: bass, pad, light percussion. Intense: all five layers"), ("Victory cue", f"4 bars of C major, {dec(loop_s(EX_BPM, CUE_LEN), 3)} s, ends on a long C")]
    srows = "".join(f"<tr><td class='l'><b>{a}</b></td><td class='l'>{b}</td></tr>" for a, b in rows)
    inner = (CSS_CC +
             f'<p style="margin:0 0 5pt;font-size:10.4pt">An <b>invented plan on paper</b>: a student’s plan for a looping level theme at {EX_BPM} BPM and the lead they changed. No audio is included. Student projects will differ.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box"><span class="k">1 · A weak plan</span><p style="margin:0;font-size:10.4pt">{EX_WEAK}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.4pt">It has no key, tempo, loop length, layers or cue, and it copies a tune someone else made.</p></div>'
             f'<div class="box acc-b"><span class="k">2 · A clear plan</span><p style="margin:0;font-size:8.8pt;line-height:1.3">{EX_STRONG}</p></div></div>'
             f'{D.H2("3 · The settings and the parts")}'
             f'<table class="t cc" style="font-size:9.4pt"><tr><th style="width:24%">Part</th><th>The model’s choice</th></tr>{srows}</table>'
             f'{D.H2("4 · The student’s lead, bars 1–2 (their own, from the A minor pentatonic)")}'
             f'<div style="width:84%;margin:0 auto 2pt">{D.body_svg(roll_body("roll ex", EX_LEAD, LEAD_ROWS, 1, 2, lambda b: bar_chord(b), 1500, bpm=EX_BPM))}</div>'
             f'<p style="margin:0;font-size:9.4pt;line-height:1.32">The notes: ' + " · ".join(note_text(x) for x in EX_LEAD) +
             f'. Every note is in the A minor pentatonic scale, none crosses the end of bar 2, and bar 2 ends on a long C that leads to the next phrase.</p>'
             f'<p style="margin:4pt 0 0;font-size:9.4pt;line-height:1.32"><b>5 · Feedback questions (invented):</b> {qs}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.4pt;line-height:1.32"><b>6 · Why these choices:</b> in this plan, {EX_NOTE}. One loop lasts {dec(loop_s(EX_BPM, LOOP), 3)} s, so the calm and intense loops together last {dec(loop_s(EX_BPM, 2 * LOOP), 3)} s.</p>')
    return D.page("Worked example · the plan, the lead and the timings", "EXAMPLE", "Teacher", inner, n, wm, ak=True, key="example")


PAGES = {"howto": howto_page, "overview": overview_page, "setup": setup_page, "example": example_page,
         "design": design_page, "loop": loop_page, "chords": chords_page, "layers": layers_page, "groove": groove_page, "melody": melody_page, "notes": notes_page,
         "dynamic": dynamic_page, "cue": cue_page, "export": export_page}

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
BADGE = {"design": "Class 1", "loop": "Class 1", "chords": "Class 1", "layers": "Class 2", "groove": "Class 2", "melody": "Class 2", "notes": "Class 2",
         "dynamic": "Class 2", "cue": "Class 3", "export": "Class 3", "present": f"Classes {CLASSES - 1}–{CLASSES}"}
EXPECT_STEP = {"design": {1}, "loop": {2}, "chords": {3}, "layers": {4}, "groove": {4}, "melody": {4}, "notes": {4}, "dynamic": {5}, "cue": {6}, "export": {7}}
# hand-typed expectations, worked out on paper before the code
# BPM: one bar, then 4, 8 and 16 bars (seconds)
WANT_LOOP = {100: ("2.400", "9.600", "19.200", "38.400"), 110: ("2.182", "8.727", "17.455", "34.909"), 120: ("2.000", "8.000", "16.000", "32.000"),
             130: ("1.846", "7.385", "14.769", "29.538"), 140: ("1.714", "6.857", "13.714", "27.429"), 150: ("1.600", "6.400", "12.800", "25.600")}
# BPM: 2, 3, 4 and 5 bars (seconds)
WANT_CUE = {100: ("4.800", "7.200", "9.600", "12.000"), 120: ("4.000", "6.000", "8.000", "10.000"), 140: ("3.429", "5.143", "6.857", "8.571")}
WANT_CHORDS = {"Am": "A C E", "F": "F A C", "C": "C E G", "G": "G B D"}
WANT_MIDI = {"Am": [57, 60, 64], "F": [53, 57, 60], "C": [60, 64, 67], "G": [55, 59, 62]}
WANT_ARP = {"Am": "A C E A E C E C", "F": "F A C F C A C A", "C": "C E G C G E G E", "G": "G B D G D B D B"}
WANT_BASS = {"Am": [45, 45, 57, 45], "F": [41, 41, 53, 41], "C": [48, 48, 60, 48], "G": [43, 43, 55, 43]}
NEGATIONS = ("not", "no ", "never", "nor ", "n’t", "without", "none")


def svg_count(svg, cls):
    return len(re.findall(rf'class="{cls}"', svg))


def melody_errors(notes, rows, scale, label, length, last_ends_on=None):
    """Every note: a legal length, in the scale, on a chart row, no overlap with the next, none crossing the end of the piece."""
    errs = []
    ns = sorted(notes)
    for i, (s, d, p) in enumerate(ns):
        if p % 12 not in scale:
            errs.append(f"{label}: note {note_text((s, d, p))} is not in the scale")
        if d not in (2, 4, 8, 12):
            errs.append(f"{label}: note {note_text((s, d, p))} has an odd length")
        if p not in rows:
            errs.append(f"{label}: note {note_text((s, d, p))} is not on a chart row")
        if s + d > length:
            errs.append(f"{label}: note {note_text((s, d, p))} crosses the end")
        if i + 1 < len(ns) and s + d > ns[i + 1][0]:
            errs.append(f"{label}: note {note_text((s, d, p))} overlaps the next note")
    return errs


def verify_content():
    errs = []
    counts = dict(goals=(GOALS, 4), vocab=(VOCAB, 8), reqs=(REQS, 7), steps=(STEPS, 7), tips=(TIPS, 4), check=(CHECK, 6),
                  rubric=(RUBRIC, 5), struggles=(STRUGGLES, 5), resources=(RESOURCES, 5), slides=(SLIDES, 21), plan=(PLAN, 27),
                  logic=(LOGIC_REF, 9), layers=(LAYERS, 5), steps_names=(STEP_NAMES, 7), chords=(THEME_CHORDS, 4), lead=(LEAD, 37), cue=(CUE, 20))
    for nm, (lst, nexp) in counts.items():
        if len(lst) != nexp:
            errs.append(f"{nm}: {len(lst)} items, expected {nexp}")
    if RUBRIC_TOTAL != 25 or LEVELS != [1, 2, 3, 4, 5] or len(RUBRIC_SHORT) != 5 or len(RUBRIC) * max(LEVELS) != RUBRIC_TOTAL:
        errs.append("rubric is /25, levels 1-5")
    if FILE_NAME not in CHECK[2]:
        errs.append("file name format must be on the checklist")
    # ---- the loop arithmetic: bars x 4 beats x 60 / BPM = seconds, exact fractions, an independent float method and hand-typed values
    for bpm in TEMPOS:
        beat = 60 / bpm
        got = (dec(bar_len(bpm), 3),) + tuple(dec(loop_s(bpm, k), 3) for k in LOOP_BARS)
        flo = (dec(240 / bpm, 3),) + tuple(dec(k * 240 / bpm, 3) for k in LOOP_BARS)
        if got != WANT_LOOP[bpm] or flo != WANT_LOOP[bpm]:
            errs.append(f"loop timing at {bpm} BPM: {got}, hand-typed {WANT_LOOP[bpm]}")
        if abs(float(bar_len(bpm)) - 4 * beat) > 1e-9 or abs(float(loop_s(bpm, 8)) - 8 * 4 * beat) > 1e-9:
            errs.append(f"loop timing at {bpm} BPM: the float check disagrees")
    for bpm in CUE_TEMPOS:
        got = tuple(dec(loop_s(bpm, k), 3) for k in CUE_BARS)
        if got != WANT_CUE[bpm]:
            errs.append(f"cue timing at {bpm} BPM: {got}, hand-typed {WANT_CUE[bpm]}")
    if loop_s(BPM, LOOP) != 16 or loop_s(BPM, 2 * LOOP) != 32 or loop_s(BPM, CUE_LEN) != 8 or sixteenth(BPM) != F(1, 8) or bar_len(BPM) != 2:
        errs.append("at 120 BPM a bar is 2 s, a sixteenth 0.125 s, 8 bars 16 s, 16 bars 32 s and the 4-bar cue 8 s")
    if loop_s(BPM, LOOP) * SR != 705600 or loop_s(BPM, 4) * SR != 352800:
        errs.append("samples: 16 s at 44.1 kHz is 705,600 and 8 s is 352,800")
    if not CUE_MIN <= loop_s(BPM, CUE_LEN) <= CUE_MAX:
        errs.append("the model cue lasts 5 to 10 seconds")
    if dec(loop_s(EX_BPM, LOOP), 3) != "14.769" or dec(bar_len(EX_BPM), 3) != "1.846" or dec(loop_s(EX_BPM, CUE_LEN), 3) != "7.385" or dec(loop_s(EX_BPM, 2 * LOOP), 3) != "29.538":
        errs.append("worked example at 130 BPM: bar 1.846 s, loop 14.769 s, cue 7.385 s, two loops 29.538 s")
    if "14.769" not in EX_STRONG or "1.846" not in EX_STRONG or "7.385" not in EX_STRONG:
        errs.append("worked example text must carry its numbers")
    # ---- the chords, spelled and hand-typed
    for c in THEME_CHORDS:
        if " ".join(chord_notes(c)) != WANT_CHORDS[chord_name(c)] or chord_midi(c, PAD_BASE) != WANT_MIDI[chord_name(c)]:
            errs.append(f"chord {chord_name(c)}: {' '.join(chord_notes(c))} {chord_midi(c, PAD_BASE)}, expected {WANT_CHORDS[chord_name(c)]} {WANT_MIDI[chord_name(c)]}")
        if " ".join(arp_names(c)) != WANT_ARP[chord_name(c)]:
            errs.append(f"arpeggio on {chord_name(c)}: {' '.join(arp_names(c))}, expected {WANT_ARP[chord_name(c)]}")
        if bass_names(c)[1] != WANT_BASS[chord_name(c)]:
            errs.append(f"bass on {chord_name(c)}: {bass_names(c)[1]}, expected {WANT_BASS[chord_name(c)]}")
        if BASS_BASE[c[0]] % 12 != PCS[c[0]]:
            errs.append("bass roots must be the chord roots")
    if [chord_name(c) for c in THEME_CHORDS] != ["Am", "F", "C", "G"] or [c[2] for c in THEME_CHORDS] != ["i", "VI", "III", "VII"]:
        errs.append("the theme chords are Am F C G (i VI III VII)")
    if [chord_name(c) for c in CUE_CHORDS] != ["C", "F", "G", "C"] or " ".join(chord_notes(CUE_CHORDS[2])) != "G B D":
        errs.append("the cue chords are C F G C")
    if len(ARP_SHAPE) != 8 or any(not 0 <= i <= 3 for i in ARP_SHAPE) or [bar_chord(b)[0] for b in range(1, 9)] != list("AAFFCCGG"):
        errs.append("arpeggio shape and chord per bar")
    if [(s, d) for s, d, _ in BASS_STEPS] != [(0, 4), (4, 4), (8, 4), (12, 4)] or sum(d for _, d, _ in BASS_STEPS) != STEPS_BAR:
        errs.append("the bass pattern fills one bar of 16 sixteenths in four quarter notes")
    # ---- the lead and the cue
    errs += melody_errors(LEAD, LEAD_ROWS, A_MINOR_PENT, "lead", LOOP * STEPS_BAR)
    errs += melody_errors(CUE, CUE_ROWS, C_MAJOR, "cue", CUE_LEN * STEPS_BAR)
    errs += melody_errors(EX_LEAD, LEAD_ROWS, A_MINOR_PENT, "example lead", 2 * STEPS_BAR)
    last = sorted(LEAD)[-1]
    first = sorted(LEAD)[0]
    if last[0] + last[1] > LOOP * STEPS_BAR - 1:
        errs.append("the lead's last note must end at least a sixteenth before the loop end")
    if abs(last[2] - first[2]) > 3 or last[2] % 12 != 7 or first[2] % 12 != 9:
        errs.append("the lead's last note (G) is a step or two from its first note (A)")
    for nm, why, a, b in LEAD_PHRASES:
        if not any(a <= s < b for s, _, _ in LEAD):
            errs.append(f"lead: no notes in {nm}")
    if sum(len([x for x in LEAD if a <= x[0] < b]) for _, _, a, b in LEAD_PHRASES) != len(LEAD) or sum(len([x for x in CUE if a <= x[0] < b]) for _, _, a, b in CUE_PHRASES) != len(CUE):
        errs.append("the note lists must hold every note once")
    cl = sorted(CUE)[-1]
    if cl[2] % 12 != 0 or cl[1] != max(d for _, d, _ in CUE) or cl[0] < 3 * STEPS_BAR or (cl[0] + cl[1]) * sixteenth(BPM) != F(15, 2):
        errs.append("the cue ends on a C, its longest note, in bar 4, sounding until 7.5 s")
    if sorted(CUE)[0][2] % 12 != 0 or not any(p == 84 for _, _, p in CUE):
        errs.append("the cue starts on C and reaches the high C")
    if min(p for _, _, p in CUE[:4]) != CUE[0][2] or [p for _, _, p in CUE[:4]] != sorted(p for _, _, p in CUE[:4]):
        errs.append("the cue opens with a rising gesture")
    if note_pos(0) != "1.1.1" or note_pos(14) != "1.4.3" or note_pos(127) != "8.4.4" or note_pos(99) != "7.1.4" or note_pos(48) != "4.1.1":
        errs.append("note positions bar.beat.sixteenth")
    # ---- the drums and the layers
    for nm, pat in (("calm", DRUMS_CALM), ("intense", DRUMS_INTENSE)):
        if any(not 0 <= t < STEPS_BAR for v in pat.values() for t in v):
            errs.append(f"{nm} drums: a hit outside the 16 slots")
    if sum(len(v) for v in DRUMS_CALM.values()) != 6 or sum(len(v) for v in DRUMS_INTENSE.values()) != 14 or DRUMS_INTENSE["SNARE"] != [4, 12] or DRUMS_CALM["SNARE"]:
        errs.append("drums: calm 6 hits, intense 14, snare on beats 2 and 4 in the intense bar only")
    if len(CALM_LAYERS) != 3 or len(INTENSE_LAYERS) != 5 or not set(CALM_LAYERS) < set(INTENSE_LAYERS) or set(INTENSE_LAYERS) != set(LAYERS):
        errs.append("calm layers are three of the five intense layers")
    # ---- drawings recounted from the data
    dsvg = D.body_svg(dyn_body(1600, "recount dyn"))
    for cls, want in (("blk", 8), ("cbar", 16), ("sec", 2)):
        if svg_count(dsvg, cls) != want:
            errs.append(f"layer map: {svg_count(dsvg, cls)} '{cls}' shapes, expected {want}")
    csvg = D.body_svg(chord_body("recount chords"))
    if svg_count(csvg, "cbox") != 4 or re.findall(r'class="chordname">(\w+)<', csvg) != ["Am", "F", "C", "G"]:
        errs.append("chord drawing: four boxes with Am F C G")
    r1 = D.body_svg(lead_chart("recount r1", 1, 4))
    r2 = D.body_svg(lead_chart("recount r2", 5, 8))
    if svg_count(r1, "pn") != sum(1 for s, _, _ in LEAD if s < 64) or svg_count(r2, "pn") != sum(1 for s, _, _ in LEAD if s >= 64) or svg_count(r1, "pn") + svg_count(r2, "pn") != len(LEAD):
        errs.append("piano-roll charts: every lead note drawn once")
    if re.findall(r'class="chordname">(\w+)<', r1) != ["Am", "Am", "F", "F"] or re.findall(r'class="chordname">(\w+)<', r2) != ["C", "C", "G", "G"]:
        errs.append("piano-roll charts: the chord of every bar")
    if svg_count(D.body_svg(cue_chart("recount cue")), "pn") != len(CUE) or re.findall(r'class="chordname">(\w+)<', D.body_svg(cue_chart("recount cue2"))) != ["C", "F", "G", "C"]:
        errs.append("cue chart: every note drawn once, chord of every bar")
    lsvg = D.body_svg(loop_body("recount loop"))
    if svg_count(lsvg, "lbar") != 8 or svg_count(lsvg, "cyc") != 1:
        errs.append("loop drawing: 8 bars and one cycle area")
    dr = D.body_svg(drum_body("recount drums"))
    if svg_count(dr, "hit") != 20:
        errs.append("drum drawing: 20 hits (6 calm + 14 intense)")
    # ---- art
    hero = os.path.join(HERE, "art", "hero.png")
    if not os.path.exists(hero):
        errs.append("art/hero.png missing")
    else:
        x0, y0, x1, y1 = alpha_bbox(hero)
        if x0 - HX < 38 or y0 - HY < 38 or HX + HW - x1 < 38 or HY + HH - y1 < 38:
            errs.append(f"hero: drawn area {(x0, y0, x1, y1)} is not inside the viewBox with 38+ units of padding")
    for nm, txt in (("TITLE", TITLE), ("LISTING_TITLE", LISTING_TITLE)):
        if re.search(r"black history|february|valentine|winter|mlk|christmas|halloween", txt, re.I):
            errs.append(f"{nm} must not carry a seasonal word")
    if len(LISTING_TITLE) > 80 or "Logic Pro" not in LISTING_TITLE[:30]:
        errs.append("listing title: at most 80 characters, Logic Pro in the first 30")
    return errs


def count_claim_errors(texts):
    """Every stated number of bars or layers equals the data."""
    errs = []
    allowed_bars = {1, 2, 3, 4, 5, 6, 7, 8, 9, 16, 24}
    for label, t in texts:
        for m in re.finditer(r"(?<![\d.–])\b(\d+) bars\b", t):
            if int(m.group(1)) not in allowed_bars:
                errs.append(f"{label}: '{m.group(0)}' is not a bar count from the plan")
        for m in re.finditer(r"\b(\d+) layers\b", t):
            if int(m.group(1)) not in (3, 5):
                errs.append(f"{label}: '{m.group(0)}' but the layer sets have 3 and 5 layers")
    return errs


def verify_outputs(flat, stext, notes):
    errs = []
    alldeck = " ".join(stext + notes)
    txt = " ".join(flat)
    if "No audio" not in notes[0]:
        errs.append("deck slide 1 notes must say 'No audio'")
    for need in ("No audio, recordings, lyrics, notation, presets", "invented plan on paper", "looping level theme", "victory cue", "A minor", "Chord Track", "cycle area", "Cycle", "Session Players", "Drummer", "Bass Player", "Keyboard Player",
                 "Arpeggiator", "Piano Roll", "120 BPM", "16 seconds", "8 seconds", "705,600", "calm", "intense", "if your version", "Live Loops", "Step Sequencer", "automation", "Retro Synth", "Alchemy",
                 "Include Audio Tail", "Loop checkbox", "chiptune", "game audio", "5 to 10 seconds", "0 dBFS"):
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
    # ---- the loop page prints every number
    rl = raw("loop")
    for bpm in TEMPOS:
        row = f"{bpm} " + " ".join(WANT_LOOP[bpm])
        if row not in rl:
            errs.append(f"loop page: row '{row}' is not printed")
    need_all(rl, "loop page", ("Step 2: set the loop", "bars × 4 beats × 60 ÷ BPM = bars × 240 ÷ BPM", "8 × 240 ÷ 120 = 16 s", "705,600 samples", "A seamless loop: five checks", "right locator", "CYCLE AREA",
                               "Answers: 1. 2.4 s (240 ÷ 100). 2. 27.429 s (16 × 240 ÷ 140). 3. Bar 5. 4. 352,800 (8 s × 44,100).", "My loop", "Loop checkbox"))
    # ---- design page
    need_all(raw("design"), "design page", ("Step 1: plan the theme", "Stinger", "Dynamic music", "Layering", "Loop", "My plan", "bars × 240 ÷ BPM"))
    # ---- chords page
    rc = raw("chords")
    for c in THEME_CHORDS:
        row = f"{c[2]} {chord_name(c)} {' '.join(chord_notes(c))} {' '.join(str(m) for m in chord_midi(c, PAD_BASE))}"
        if row not in rc:
            errs.append(f"chords page: row '{row}' is not printed")
        if WANT_ARP[chord_name(c)] not in rc:
            errs.append(f"chords page: arpeggio '{WANT_ARP[chord_name(c)]}' is not printed")
        if " ".join(str(m) for m in WANT_BASS[chord_name(c)]) not in rc:
            errs.append(f"chords page: bass notes of {chord_name(c)} are not printed")
    need_all(rc, "chords page", ("Step 3: build the harmony", "Answers: 1. G B D. 2. C. 3. C", "Chord Track", "Check my harmony"))
    # ---- layers, groove
    need_all(raw("layers"), "layers page", ("Step 4: add the layers", "BASS", "PAD", "ARP", "LEAD", "PERCUSSION", "Bass Player", "Keyboard Player", "Arpeggiator", "Session Player", "convert the region to MIDI"))
    rg = raw("groove")
    need_all(rg, "groove page", ("Step 4, part 1: the percussion", "CALM", "INTENSE", "KICK", "SNARE", "HI-HAT", "6 hits in the bar", "14 hits in the bar", "Answers: 1. 0.15 s (15 ÷ 100). 2. Slot 13. 3. 128 (8 × 16).", "Step Sequencer"))
    # ---- melody and notes
    need_all(raw("melody"), "melody page", ("Step 4, part 2: the whole lead", "Bars 1–4", "Bars 5–8", "MIDI 60 as C3", "How to read the chart", "A minor pentatonic"))
    rn = raw("notes")
    for nm, why, a, b in LEAD_PHRASES:
        if " · ".join(note_text(x) for x in LEAD if a <= x[0] < b) not in rn:
            errs.append(f"notes page: the list of {nm} is not printed")
    need_all(rn, "notes page", ("Step 4, part 3", "1.2.3 means bar 1, beat 2, sixteenth 3", "Rules for your lead", "My notes"))
    # ---- dynamic page
    need_all(raw("dynamic"), "dynamic page", ("Step 5: make it dynamic", "16 seconds", "32 seconds", "Calm: 3 layers. Intense: 5 layers", "CALM LOOP", "INTENSE LOOP", "Start of bar 9 = 8 × 240 ÷ 120 = 16 s", "Live Loops", "Automation", "FULL", "LIGHT"))
    # ---- cue page
    rq = raw("cue")
    for bpm in CUE_TEMPOS:
        row = f"{bpm} " + " ".join(WANT_CUE[bpm])
        if row not in rq:
            errs.append(f"cue page: row '{row}' is not printed")
    for nm, why, a, b in CUE_PHRASES:
        if " · ".join(note_text(x) for x in CUE if a <= x[0] < b) not in rq:
            errs.append(f"cue page: the list of {nm} is not printed")
    need_all(rq, "cue page", ("Step 6: write the victory cue", "4 × 240 ÷ 120 = 8 seconds", "7.5 seconds", "Answers: 1. 5.143 s (3 × 240 ÷ 140), inside. 2. No: 12 s. 3. 1.5 s (12 × 0.125).", "My cue", "tonic"))
    # ---- export page
    need_all(raw("export"), "export page", ("Step 7: export, listen", "Self listening checklist", "Peer listening checklist", "Test the loop", "Bounce three files", "Command-B", "0 dBFS", "Loop checkbox"))
    # ---- the worked example prints its numbers and its notes
    rx = raw("example")
    for x in EX_LEAD:
        if note_text(x) not in rx:
            errs.append(f"worked example: note '{note_text(x)}' is not printed")
    need_all(rx, "worked example", ("240 ÷ 130 = 1.846 seconds", "8 × 240 ÷ 130 = 14.769 seconds", "4 × 240 ÷ 130 = 7.385 seconds", "29.538 s", "an invented plan on paper", "copies a tune someone else made"))
    up = open(os.path.join(HERE, "UPLOAD.md"), encoding="utf8").read()
    errs += step_ref_errors(up, "UPLOAD.md")
    errs += count_claim_errors([("UPLOAD.md", up)])
    if "Grades 9-12" not in up or "`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade`" not in up:
        errs.append("UPLOAD.md: grades 9-12 in the description and section 3")
    if "no audio" not in up.lower() or "Open questions" not in up or "Sources" not in up:
        errs.append("UPLOAD.md: must say no audio is included, list the sources and the open questions")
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
    return ("the loop arithmetic (bars × 4 beats × 60 ÷ BPM = seconds) at six tempos and three loop lengths (exact fractions, an independent float method and hand-typed values: 2 s a bar, 16 s for 8 bars at 120 BPM, "
            "705,600 samples at 44.1 kHz) and the victory-cue lengths at three tempos (the model cue is 8 s, inside 5 to 10 s); the chords Am, F, C and G and the cue chords C, F, G, C spelled and hand-typed with MIDI notes; the bass, pad and "
            "arpeggio patterns recomputed; every lead and cue note inside its scale, on a chart row, with legal lengths, no overlaps, none crossing the end, the lead's last note one step from its first and the cue ending on its longest C at 7.5 s; "
            "the note lists and position format recomputed from the data (37 lead notes, 20 cue notes); the calm and intense drum grids (6 and 14 hits) and layer sets (3 and 5); the chord boxes, loop diagram, piano-roll charts, drum grids and layer map "
            "recounted from the data; 'Step N' references, page references and class badges agree with the plan; every drawing renders alone on a transparent ground with no ink at its edges; the hero is the pre-made art whole inside its viewBox; "
            "footer gap and dark-box padding on pages and slides; edges of cover.png and previews clear; no audio, lyrics, existing tune, game or console name, or student work; only features of Logic Pro are named and version-specific "
            "controls are hedged; no AI wording; grades 9-12; tags and subjects are not headings; no 'what changed' page (ORIGINAL); outputs newer than gen.py.")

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
    n_student = (PLAN.index("reflect") + 1) - (PLAN.index("design") + 1) + 1
    assert 2 + n_teacher + n_student == np_, "page-count list must total the PDF"
    nt = len(LISTING_TITLE)
    desc = (f"{DESC_START} students compose a looping level theme and a short victory cue in Logic Pro. They choose a tempo and a loop length, work out the loop's length in seconds (bars × 4 beats × 60 ÷ BPM), "
            f"set the loop points with the cycle area, put the chords Am, F, C and G on a Chord Track in A minor, and build five layers, a bass, a pad, an arpeggio, a lead and percussion, using Session Players such as the Drummer and the Bass Player where they fit (layering). "
            f"They make a calm version (3 layers) and an intense version (all 5 layers) of the same loop, write a victory cue of 5 to 10 seconds in C major that ends on the tonic, bounce three files, and listen with a self and a peer checklist. "
            f"Chiptune or orchestral, the ideas of game audio are the same: a loop with no seam, layers that change with the player, and a cue that ends on purpose.\n\n"
            f"Every setting is backed by a number the student works out and a table checks: at 120 BPM a bar is 240 ÷ 120 = 2 seconds, the 8-bar loop lasts 16 seconds (705,600 samples at 44.1 kHz), the 4-bar victory cue 8 seconds; "
            f"a table gives loop lengths at six tempos and three loop lengths, and a second table shows which cue lengths fall inside 5 to 10 seconds. Every chord is spelled (Am = A C E, F = F A C, C = C E G, G = G B D), and every lead note is listed with its bar, beat and sixteenth. "
            f"The project takes {CLASSES} class periods (the pacing guide also shows two and four) and is an original Hudson Beat project; the steps are written for Logic Pro, while the ideas (loops, layers, dynamic music, cues) carry over to GarageBand and other music software.\n\n"
            f"WHAT'S INCLUDED (ZIP: {np_}-page PDF = 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page, plus {ns}-slide intro deck as .pptx and PDF)\n"
            f"• Teacher pages: how to use, project overview, setup, a {CLASSES}-class pacing guide with the deck slides for each class, two pages of teacher notes (struggles, variations, resources, grading), a Logic quick reference and a worked example with a student's own lead ({n_teacher} pages)\n"
            f"• Student pages: a design page (loops, layers, dynamic music, stingers, a plan box), a loop page (the cycle area, a loop-length table, a seamless-loop checklist), a chords page (Am, F, C, G with MIDI notes, bass and arpeggio patterns), a layers page (five layers, their jobs and Logic tools), "
            f"a groove page (calm and intense percussion grids), a melody page (piano-roll charts of the whole lead), a note-list page (bar, beat and sixteenth for every note, and a blank grid for a lead of your own), a dynamic page (a 16-bar map of the calm and intense loops), "
            f"a victory-cue page (chart, note list and length table), an export page (loop test, bounce steps, self and peer listening checklists), the 3-page project sheet, the /{RUBRIC_TOTAL} rubric, a vocabulary page, a feedback planner and a reflection page ({n_student} pages)\n"
            f"• Teacher-presented intro deck, {ns} slides with speaker notes on every slide: a think-and-share about the player, how game music works, the cycle area, the chords, the five layers, Session Players, the lead chart, calm and intense, the victory cue, the loop test and the rubric\n\n"
            f"THE THREE CLASS PERIODS\n"
            f"• Class 1: how game music works; tempo and loop length; the cycle area; the chords and the bass\n"
            f"• Class 2: the pad, arpeggio, lead and percussion; Session Players; the calm and intense versions\n"
            f"• Class 3: the victory cue; test and bounce; listening checklists, presentations and reflection\n\n"
            f"WHAT STUDENTS LEARN\n"
            f"• Loops: tempo, bars, seconds, loop points and a seamless join\n"
            f"• Layering: five parts, each with its own job and register; Session Players\n"
            f"• Dynamic music: adding and removing layers to change the mood\n"
            f"• Cues: a short piece with a rising gesture and an ending on the tonic\n\n"
            f"GOOD TO KNOW\n"
            f"• There is no audio in this resource, no lyrics, no existing music, no presets and no student work. Every melody is original and students make every sound themselves. No game, console or character is named\n"
            f"• Requires Logic Pro on a Mac; nobody has to read notation. Session Players need a recent Logic Pro. Where a control may differ between versions, the pages say \"if your version has it\" and describe controls generically\n"
            f"• Rubric: 5 categories scored 1-5, /{RUBRIC_TOTAL}; the final grade is the average of the student's and the teacher's score\n"
            f"• Grades 9-12; music technology or music production classes; evergreen, any time of year\n"
            f"• The deck uses the free Oswald and Source Sans 3 fonts (built into Google Slides); install them for PowerPoint or Keynote, or present the PDF copy, which shows the intended look\n"
            f"• Every student page prints well in black and white\n\n"
            f"Logic Pro is a product of Apple Inc., named only to describe compatibility. This resource is not affiliated with Apple.\n\n"
            f"Part of the Hudson Beat Logic Pro project series\n"
            f"Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this\n"
            f"Follow the Hudson Beat store for new music resources every week")
    md = f"""# UPLOAD: Video Game Music, original Logic Pro project (TpT 148)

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
({nt} characters; the limit is 80.) "Logic Pro" opens the title (METADATA-GUIDE: in the first 30 characters). No season word: the product is evergreen. The plain search phrases are "video game music", "looping level theme" and "victory cue".

## 2. Description

```
{desc}
```

## 3. Grades

9th, 10th, 11th, 12th (`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade` in tpt.json), as tpt/METADATA-GUIDE.md prescribes for every music-production item.

## 4. Subjects and tags

- Subjects in tpt.json: {"; ".join(SUBJECTS)} (all are in `tpt/SUBJECT-OPTIONS.json` and none is a heading)
- Tags in tpt.json: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`, checked with `tools/tpt-validate.py`; the limit is 6). No season or holiday tag: the product is evergreen.
- Formats: PDF (add PowerPoint or ZIP if TpT offers it)
- Answer key: left out of tpt.json (there is none; the worked example is a model)

## 5. Resource type

- Projects
- Unit Plans
- PowerPoint Presentations

## 6. Standards (optional)

National Core Arts Standards, Music (Music Technology, high school): MU:Cr2.1, MU:Cr3.1, MU:Pr6.1, MU:Re7.2. Tag only if it matches how the teacher uses it.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}, as the queue set it ("weekly Logic Pro units", $8, evergreen), for a kit with {np_} pages + {ns} slides, loop and cue length tables, piano-roll charts and a 16-bar layer map. Build date 17 Dec 2026.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the {CLASSES}-class pacing guide, the loop page, the melody charts and the dynamic page. "Number of pages or slides" is {np_ + ns} ({np_} pages + {ns} slides).

## 9. Before you click publish

- [ ] **Needs QA approval first.** This is a new kit (not yet on TpT); the Manager releases it only after a QA `**Verdict: APPROVED**`. No season rule: evergreen.
- [ ] Cover and previews show "HUDSON BEAT" in type; PDF footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] No school name, logo, student names or work, audio, video, lyrics, recording or Logic session anywhere (`gen.py --check` scans every output and every file in this folder).
- [ ] **No copyrighted music, no game names.** Every melody, chord chart, drum, bass and arpeggio pattern is original to this kit. The chords Am, F, C and G are common chords. No game, console, character or composer is named; "chiptune" and "game audio" are used as generic genre words only.
- [ ] **Art.** The cover, the deck and the PDF cover use the library MIDI pad controller art (`tpt/_art/library/midi-pad-controller.png`, copied unchanged to `art/hero.png`, cropped to its drawn area; logged in `tpt/_art/USAGE.md`). The other drawings are made in code (loop diagram, chord boxes, drum grids, piano-roll charts and the layer map): no people or animals.
- [ ] **Numbers checked (all recomputed in `gen.py --check`).** Seconds = bars × 4 × 60 ÷ BPM: a bar at 120 BPM is 2 s, 8 bars 16 s (705,600 samples at 44.1 kHz), 16 bars 32 s, the 4-bar cue 8 s, a sixteenth 0.125 s. Tables at six tempos and three loop lengths. Every lead and cue note is in its scale and inside the piece.
- [ ] **Original project.** Built with `ORIGINAL = True` in `tpt/_dmp2_common/dmp2.py`: no "what changed" page and no disclosure line. The reflection page is the shared Reflection element, scored in the rubric's "Listening & Reflection" row. `dmp2.py` is unchanged.
- [ ] **Sources (Logic Pro features, each checked against Apple's Logic Pro User Guide).** Listed in full, with the page consulted, in `SOURCES.md`.
- [ ] **Open questions for the owner:** (1) **Versions.** Session Players, Live Loops and the Include Audio Tail option need a recent Logic Pro; the pages hedge with "if your version has it". QA should confirm on a Mac with current Logic. (2) **Price.** $8.00 as the queue set it.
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
        f'<div style="position:absolute;left:30px;top:130px;width:520px">{D.body_svg(hero_body())}</div>'
        # a real page, slightly rotated, fully on the white ground
        f'<div class="shot" style="position:absolute;left:668px;top:78px;width:250px;transform:rotate(3deg);box-shadow:5px 5px 0 rgba(0,0,0,.35)"><img src="loop.png"></div>'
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
    steps = [("1", "Set the loop", "loop.png", "Tempo, bars and seconds, with the cycle area"),
             ("2", "Add the layers", "chords.png", "Chords, bass, pad and arpeggio, spelled out"),
             ("3", "Calm and intense", "dynamic.png", "Layers on, layers off, bar by bar")]
    cols = ""
    for i, (n, t, img, cap) in enumerate(steps):
        x = 30 + i * 322
        cols += (f'<div style="position:absolute;left:{x}px;top:252px;width:298px">'
                 f'<div style="display:flex;gap:12px;align-items:center;height:84px"><div class="stepn">{n}</div><div class="hd" style="font-size:27px;text-align:left;white-space:normal;line-height:1.02">{t}</div></div>'
                 f'<div class="shot" style="margin-top:20px;margin-right:10px"><img src="{img}"><div class="swm" style="font-size:40px">PREVIEW</div></div>'
                 f'<div class="sub" style="font-size:27px;margin-top:24px;line-height:1.15;white-space:normal;font-weight:400">{cap}</div></div>')
    call = (f'<div style="position:absolute;left:44px;right:44px;top:830px;background:{ACCENT};border:3px solid #000;border-radius:14px;color:#fff;text-align:center;padding:10px 0 12px">'
            f'<div class="hd" style="font-size:34px">Also: lead charts, victory cue and {len(SLIDES)} slides</div></div>')
    inner = f'<div style="position:absolute;left:0;right:0;top:64px;text-align:center">{D.sq_head(2)}</div>' + cols + call
    return _sq2(inner, SQ_BANDS[2])


def preview2_3(imgs):
    """Thumbnail 4: what is included: three pages side by side, each whole, and a deck slide with the list."""
    items = ("Loop and cue length tables", "Original piano-roll charts", f"{len(SLIDES)}-slide intro deck, .pptx + PDF", "No audio files")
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
