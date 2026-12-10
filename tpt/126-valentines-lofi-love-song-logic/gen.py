#!/usr/bin/env python3
"""Logic Pro project kit: Lo-Fi Love Song, a February (Valentine's Day) project on seventh chords and the ii-V-I (TpT 126): the teacher resource, the intro deck and the listing files.

    python3 gen.py            build everything into this folder (also writes UPLOAD.md)
    python3 gen.py --lowres   same, but square images at scale 1 and small page shots (self-check only; --check rejects it)
    python3 gen.py --check    verify content and layout: seventh chords built from stacked thirds and spelled by letter name (maj7, m7, dominant 7) against hand-typed spellings, the ii-V-I in C and F
                              (every chord tone inside its major scale), the voicings (MIDI numbers, pitch classes, voice leading, common tones) and the bass roots, the swing and timing tables (bar, 8-bar chorus,
                              24 bars at five tempos; long, short and late eighths at five swing amounts), the drum grid, the form (4 + 8 + 8 + 4 bars, section start times, the fade), the piano-roll charts and
                              the arrangement map recounted from the data, 'Step N' references, class badges, page references computed from the plan, drawings rendered alone on a transparent ground (no ink within
                              4 px of the edge), the hero art, files, fonts, fit and overlap, dead space, footer gap, black-box padding, cover and preview edges, banned strings, tpt.json and UPLOAD.md

An ORIGINAL Hudson Beat project (dmp2.ORIGINAL = True, like 063 to 118). Students build a lo-fi love song at 75 BPM in Logic Pro: seventh chords (maj7, m7, dominant 7) built from stacked thirds, the ii-V-I
progression in C (Dm7, G7, Cmaj7) and in F (Gm7, C7, Fmaj7), smooth voicings entered in the Piano Roll from original charts, and the lo-fi moves: a lazy swing, soft drums, a low-pass filter, tape and noise texture. The
form is an intro, two choruses and an outro, 24 bars, 76.8 seconds. Students also write a short dedication (one to three sentences) for a friend, a family member or the class on a printed card. No audio ships; no
existing song is named or reproduced. The hero is the pre-made heart-and-cassette art (art/hero.png, from tpt/_art/next). The shared builder is ../_dmp2_common/dmp2.py (untouched).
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
SLUG = "lofi-love-song-logic-project"
TITLE = "Lo-Fi Love Song"
ACCENT = "#2F7FB8"          # this product's single accent: icy blue, a shade deeper than the hero art's blue so small labels read
ACC_LIGHT = "#DCEBF6"
PRICE = "8.00"
CLASSES = 3
GRADES_TEXT = "9–12"
GRADE_SLUGS = ["9th-grade", "10th-grade", "11th-grade", "12th-grade"]
TAGS = ["Valentine's Day", "Winter", "Project-based Learning", "Projects", "Career and Technical Education", "Activities"]     # exact entries of tpt/TAG-OPTIONS.json, none a heading
SUBJECTS = ["Music", "Music Composition", "Computer Science - Technology"]     # all in SUBJECT-OPTIONS.json, none a heading
ANSWER_KEY = None
LISTING_TITLE = "Logic Pro Lo-Fi Beat Project | 7th Chords, ii-V-I, Swing, Dedication | Gr 9-12"
DESC_START = "Lo-fi beat project for high school music technology:"
DESC_MUST = ["seventh chords", "ii-V-I", "Dm7", "G7", "Cmaj7", "Gm7", "C7", "Fmaj7", "stacked thirds", "swing", "low-pass", "Piano Roll", "75 BPM", "24 bars", "76.8 seconds", "Valentine", "dedication", "no audio"]
ZIP_DIR = "Lo-Fi Love Song in Logic Pro - Hudson Beat"
ZIP_DATE = (2026, 12, 10, 12, 0, 0)
TYPE = "Original Project"
PROJ_LINE = "Music Technology | <i>A lo-fi love song at 75 BPM: seventh chords, ii–V–I, swing</i> | 3 class periods"
DECK_STRAP = "A lo-fi project"
REFLECT_ROW = "Dedication &amp; Reflection"
# split so this file never contains them (the --check scan reads every file in this folder)
BANNED_EXTRA = ["Rud" + "olph", "Fro" + "sty", "Gri" + "nch", "Santa Claus " + "Is", "Jingle Bell " + "Rock", "Feliz " + "Navidad",
                "Mari" + "ah Carey", "Spoti" + "fy", "You" + "Tube", "Home " + "Alone", "Nin" + "tendo", "Ro" + "land",
                "Star " + "Wars", "Hans " + "Zimmer", "John " + "Williams", "Harry " + "Potter", "Pix" + "ar", "Lord of the " + "Rings",
                "Ak" + "ai", "Ab" + "leton", "FL " + "Studio", "Sound" + "Cloud", "Tik" + "Tok", "Spl" + "ice", "Ser" + "um", "Ama" + "zon",
                "Hallm" + "ark", "Day" + "tona", "Mas" + "sive", "Sylen" + "th", "Vit" + "al", "Dia" + "na", "Omni" + "sphere", "Auld " + "Lang", "Pro" + "phet",
                "Mini" + "moog", "Jun" + "o", "Ober" + "heim", "Pro " + "Tools", "Audi" + "tion", "Ban" + "dLab", "Pod" + "cast", "Ted" + "x", "TED " + "Talk", "Chat" + "GPT",
                "Ale" + "xa", "Si" + "ri", "Elvis" + " Presley", "Lo-fi " + "Girl", "Chill" + "hop", "Nuj" + "abes", "J " + "Dilla", "Lofi " + "Girl"]

# ================================================================ page plan (cover, teacher pages 2-9, student pages 10-22, terms 23)
PLAN = ["cover", "howto", "overview", "setup", "pacing", "tn1", "tn2", "logicref", "example",
        "chords", "prog", "voicing", "sound", "form", "card", "proj1", "proj2", "proj3", "rubric", "vocab", "present", "reflect", "terms"]


def pg(k):
    return PLAN.index(k) + 1


# ================================================================ the music (every number is verified in --check)
F = Fraction
BPM = 75                                    # the project's tempo
TEMPOS = (70, 72, 75, 78, 80)               # the timing table's rows
SWINGS = (50, 55, 60, 65, 70)               # the swing table's rows: the first eighth of a pair takes this percent of the beat
SWING = 60                                  # the project's lazy swing
BEATS_BAR = 4
LETTERS = "CDEFGAB"
NAT = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
QUAL = {"maj7": (0, 4, 7, 11), "m7": (0, 3, 7, 10), "7": (0, 4, 7, 10)}     # semitones above the root, from stacked thirds
QUAL_NAME = {"maj7": "major seventh", "m7": "minor seventh", "7": "dominant seventh"}
QUAL_THIRDS = {"maj7": ("major 3rd", "minor 3rd", "major 3rd"), "m7": ("minor 3rd", "major 3rd", "minor 3rd"), "7": ("major 3rd", "minor 3rd", "minor 3rd")}
THIRD_SEMIS = {"major 3rd": 4, "minor 3rd": 3}
ROLE = ("root", "3rd", "5th", "7th")


def pc_of(name):
    acc = name[1:]
    return (NAT[name[0]] + acc.count("#") - acc.count("b")) % 12


def spell(root, q):
    """Stack thirds by letter name (root, then every second letter), then give each letter the sharp or flat that puts it the right number of semitones above the root."""
    li, rpc = LETTERS.index(root[0]), pc_of(root)
    out = []
    for k, semi in enumerate(QUAL[q]):
        L = LETTERS[(li + 2 * k) % 7]
        d = ((rpc + semi) % 12 - NAT[L] + 6) % 12 - 6
        out.append(L + ("#" * d if d > 0 else "b" * -d))
    return out


def sym(root, q):
    return root + q


KEYS = {"C": [("ii", "D", "m7"), ("V", "G", "7"), ("I", "C", "maj7")], "F": [("ii", "G", "m7"), ("V", "C", "7"), ("I", "F", "maj7")]}
SCALE = {"C": "C D E F G A B".split(), "F": "F G A Bb C D E".split()}       # the major scales, spelled
LOOP = ["ii", "V", "I", "I"]                # the four-bar loop: Dm7 one bar, G7 one bar, Cmaj7 two bars
LOOP_SEGS = [("ii", 0, 1), ("V", 1, 1), ("I", 2, 2)]       # (numeral, first bar, bars)
VOICE = {"C": {"ii": [62, 65, 69, 72], "V": [62, 65, 67, 71], "I": [60, 64, 67, 71]},
         "F": {"ii": [55, 58, 62, 65], "V": [55, 58, 60, 64], "I": [53, 57, 60, 64]}}        # right-hand voicings as MIDI notes (Logic labels 60 as C3)
BASS = {"C": {"ii": 38, "V": 43, "I": 36}, "F": {"ii": 43, "V": 36, "I": 41}}
ROLL_RANGE = {"C": (59, 73), "F": (52, 66)}


def chord_of(key, num):
    for n, r, q in KEYS[key]:
        if n == num:
            return r, q
    raise KeyError(num)


def chord_name(key, num):
    r, q = chord_of(key, num)
    return sym(r, q)


def chord_notes(key, num):
    r, q = chord_of(key, num)
    return spell(r, q)


def midi_name(m, key, num):
    """The spelled name of a MIDI note inside a chord of the key (the note must be a chord tone)."""
    for nm in chord_notes(key, num):
        if pc_of(nm) == m % 12:
            return nm
    return "?"


def spb(bpm):
    return F(60, bpm)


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


# ---- the form: an intro, two choruses and an outro, 24 bars
SECTIONS = [("INTRO", 1, 4, "C"), ("CHORUS 1 · KEY OF C", 5, 12, "C"), ("CHORUS 2 · KEY OF F", 13, 20, "F"), ("OUTRO", 21, 24, "F")]
TOTAL_BARS = 24
CHORUS_BARS = 8
FADE_FROM = 23              # the master fades out over bars 23 and 24


def piece_len(bpm):
    return TOTAL_BARS * bar_len(bpm)


def chorus_len(bpm):
    return CHORUS_BARS * bar_len(bpm)


def bar_start(b, bpm=BPM):
    return (b - 1) * bar_len(bpm)


def bar_range_s(a, b, bpm=BPM):
    return (a - 1) * bar_len(bpm), b * bar_len(bpm)


def bar_key(b):
    for _, a, z, k in SECTIONS:
        if a <= b <= z:
            return k


# ---- the swing: the first eighth of each pair takes SWING percent of the beat (50 is straight)
def long_s(bpm, pct):
    return spb(bpm) * pct / 100


def short_s(bpm, pct):
    return spb(bpm) * (100 - pct) / 100


def late_s(bpm, pct):
    """How much later the off-beat eighth arrives than a straight one (which sits at 50 percent)."""
    return spb(bpm) * (pct - 50) / 100


# ---- the drum groove: one bar of eight eighth-note steps (1 & 2 & 3 & 4 &), soft; the off-beat steps are the ones the swing pushes late
COUNTS = ["1", "&", "2", "&", "3", "&", "4", "&"]
DRUMS = {"HI-HAT": [0, 1, 2, 3, 4, 5, 6, 7], "SNARE": [2, 6], "KICK": [0, 3, 5]}


def voicing_notes(key):
    """The chart's notes for the four-bar loop: (start beat, length in beats, MIDI note)."""
    out = []
    for num, b0, nb in LOOP_SEGS:
        for m in VOICE[key][num]:
            out.append((b0 * BEATS_BAR, nb * BEATS_BAR, m))
    return out


def role_of(m, key, num):
    r, q = chord_of(key, num)
    names = spell(r, q)
    for i, nm in enumerate(names):
        if pc_of(nm) == m % 12:
            return i
    return -1


def seg_of_beat(b):
    for num, b0, nb in LOOP_SEGS:
        if b0 * BEATS_BAR <= b < (b0 + nb) * BEATS_BAR:
            return num


# ================================================================ the project text (original; students read these pages)
THEME = ("A lo-fi love song is slow, warm and a little worn out: an electric piano playing rich seventh chords, a lazy swing, soft drums, and some noise and tape wobble, like a favorite old cassette. "
         "Students build one in Logic Pro at 75 BPM: seventh chords from stacked thirds, the ii–V–I in C (Dm7, G7, Cmaj7) and F (Gm7, C7, Fmaj7), smooth voicings in the Piano Roll, and the lo-fi moves of swing, soft drums, a low-pass filter and a quiet texture. "
         "The piece is 24 bars, 76.8 seconds. Students also write a short dedication of one to three sentences on a printed card. They make every sound themselves, so no existing recording is used.")
THEME_NOTE = ("February brings Valentine’s Day, the occasion for this project, not its whole content: lo-fi chords and swing work on any day. The “love song” is for friends, family and the class: the dedication (page @CARD) can go to a friend, a family member, "
              "a teacher, a team or the whole class, and nobody is asked to write to a romantic partner or to share anything personal. Cards stay private unless the student chooses to share. "
              "The kit contains no recording and no copyrighted tune or lyric: every chord chart, groove and sentence starter is original, and no song is named.")
OVERVIEW = ("Build a lo-fi love song in Logic Pro. Students set 75 BPM, spell seventh chords from stacked thirds and put the ii–V–I on a Chord Track in C (Dm7, G7, Cmaj7) and F (Gm7, C7, Fmaj7). "
            "They enter smooth voicings in the Piano Roll, add a bass and soft drums with a lazy swing, and shape the sound with a low-pass filter and a tape or noise texture. "
            "The form is an intro, two choruses and an outro: 24 bars, 76.8 seconds, ending in a fade-out. Students write a short dedication on a card, bounce and present. Nobody needs to read notation.")
GOALS = ["Build maj7, m7 and dominant 7 chords from stacked thirds and spell each one correctly, such as Dm7 = D F A C and G7 = G B D F",
         "Play the ii–V–I in two keys, C (Dm7, G7, Cmaj7) and F (Gm7, C7, Fmaj7), and explain how the voices move from chord to chord",
         "Create a lo-fi sound in Logic Pro with a lazy swing, soft drums, a low-pass filter and a tape or noise texture, and say what each move does",
         "Arrange 24 bars, 76.8 seconds at 75 BPM, and write a short dedication for someone you care about"]
VOCAB = [("Seventh chord", "A four-note chord of stacked thirds: root, 3rd, 5th and 7th, such as Cmaj7 (C E G B)"),
         ("Stacked thirds", "Notes a third apart (C E G B); the size of each third, major or minor, decides the chord"),
         ("Maj7, m7, dominant 7", "Three kinds of seventh chord: maj7 (0-4-7-11 semitones), m7 (0-3-7-10) and dominant 7 (0-4-7-10)"),
         ("ii–V–I", "Chords on the 2nd, 5th and 1st notes of a major scale; in C: Dm7, G7, Cmaj7"),
         ("Voicing", "How a chord’s notes are placed, in which order and octave, when you play it"),
         ("Voice leading", "Moving each note as little as possible to the next chord, so the chords flow"),
         ("Swing", "Making the off-beat eighth later, so each pair is a long note and a short one; 50 percent is straight"),
         ("Low-pass filter", "A filter that lets lows through and cuts highs, so a sound turns soft and dull, like old tape")]
REQS = ["Set the tempo to 75 BPM and spell the chords of the ii–V–I in C and in F from stacked thirds (pages @CHORDS and @PROG)",
        "Put the chords on a Chord Track: Dm7, G7, Cmaj7 for the key of C and Gm7, C7, Fmaj7 for the key of F, in a four-bar loop (page @PROG)",
        "Enter the voicings from the charts in the Piano Roll for both keys and play them with a bass part (page @VOICING)",
        "Make the groove lazy: a swing near 60 percent, soft drums and a bass that follows the chords (page @SOUND)",
        "Add a low-pass filter and at least one texture, such as tape wobble or quiet noise, and keep the mix balanced (page @SOUND)",
        "Arrange 24 bars at 75 BPM, 76.8 seconds: intro, chorus 1 in C, chorus 2 in F and an outro with a fade-out, and bounce your piece (page @FORM)",
        "Write your dedication on the card, complete the reflection and present your piece (pages @CARD, @PRESENT and @REFLECT)"]
FILE_NAME = "“Your Name – Lo-Fi Love Song”"
STEP_NAMES = ["Spell the chords", "Set the progression", "Voice the chords", "Lean back", "Add the lo-fi texture", "Arrange, write and bounce", "Present &amp; get feedback"]
STEPS = ["<b>Spell the chords</b> — Stack thirds to build Cmaj7, Dm7 and G7, then Fmaj7, Gm7 and C7, and write their notes (pages @CHORDS and @PROG)",
         "<b>Set the progression</b> — Set 75 BPM and put the ii–V–I on a Chord Track as a four-bar loop in C, then in F (page @PROG; quick reference: page @LOGICREF)",
         "<b>Voice the chords</b> — Enter the voicings from the charts in the Piano Roll and compare how the notes move (page @VOICING)",
         "<b>Lean back</b> — Add a bass part and soft drums, then set a swing near 60 percent so the off-beats arrive late (page @SOUND)",
         "<b>Add the lo-fi texture</b> — Roll off the highs with a low-pass filter, then add a tape-style effect and a very quiet noise layer (page @SOUND)",
         "<b>Arrange, write and bounce</b> — Lay out the 24 bars, add a fade-out, write your dedication card, check the levels and bounce (pages @FORM and @CARD)",
         "<b>Present &amp; get feedback</b> — Write three questions for classmates. Play your piece, point out the ii–V–I and the lo-fi moves, "
         "and answer at least 2 of each classmate’s questions. Then reflect (page @REFLECT)."]
TIPS = ["Say the notes of each chord out loud, in order, before you enter them: root, third, fifth, seventh.",
        "Keep the drums quiet: in lo-fi, the chords and the feel lead, and the drums sit behind them.",
        "If the swing sounds sloppy rather than lazy, lower it by 5 percent and listen again.",
        "Change one thing at a time and listen after each change, so you know what it did."]
CHECK = ["Bounced .mp3 or .wav of your 24 bars, 76.8 seconds long at 75 BPM",
         "Zipped .logicx project file handed in",
         f"Files named correctly: {FILE_NAME}",
         "Dedication card done: one to three sentences",
         "Rubric self-score done (page @RUBRIC)",
         "I can say my keys, my tempo and the notes of Dm7, G7 and Cmaj7"]
RUBRIC_NOTE = "Each category is scored 1–5. Score yourself first; the final grade is the average of your score and your teacher’s."
LEVELS = [1, 2, 3, 4, 5]
RUBRIC = [
    ("Chords & Spelling", ["No chord chart", "Some chords are spelled wrong or placed in the wrong bars", "Dm7, G7 and Cmaj7 spelled and placed correctly in the key of C",
                           "Both keys spelled correctly, and you can explain the thirds in each chord", "Both keys correct, plus a chord of your own built from stacked thirds"]),
    ("ii–V–I & Voicings", ["No progression", "Chords entered, but the voicings jump around", "The charted voicings entered in the Piano Roll in both keys",
                           "Voicings entered, and you can say which notes move and which stay", "Smooth voice leading explained, plus a variation of your own"]),
    ("Lo-Fi Feel", ["No lo-fi moves", "One lo-fi move, such as swing, and little else", "Swing, soft drums and a low-pass filter, all audible",
                    "Swing, soft drums, filter and a texture, balanced", "Every move is audible and balanced, and you can explain each with a number"]),
    ("Form & Mix", ["No arrangement", "Fewer than 24 bars, or no ending", "24 bars, about 76.8 seconds: intro, two choruses and an outro",
                    "Correct form, a fade-out and clear levels", "A balanced mix; every part can be heard; the ending feels finished"]),
    ("Dedication & Reflection", ["Card or reflection missing", "A card with a name only, or a thin reflection", "A dedication of one to three sentences and a completed reflection",
                                 "A warm, specific dedication and a thoughtful reflection", "A dedication that fits the mood of the music, and an insightful reflection"]),
]
RUBRIC_TOTAL = 25
RUBRIC_SHORT = ["Both keys spelled and placed correctly",
                "Smooth voice leading, explained",
                "Every lo-fi move audible and balanced",
                "A balanced mix and a finished ending",
                "A fitting dedication and an insightful reflection"]
RUBRIC_SLIDE_LINE = "Scored 1–5 · final grade = average of your score and mine, out of 25"
RUBRIC_ROW_PITCH = 0.86
RUBRIC_LINE_Y = 6.3

# ================================================================ teacher notes
TN_REINFORCES = ("Teaches seventh chords and the ii–V–I from the inside. Students stack thirds to build maj7, m7 and dominant 7 chords and spell them correctly, put the ii–V–I on a Chord Track in two keys, "
                 "enter smooth voicings in the Piano Roll, and then make the sound lo-fi with swing, soft drums, a low-pass filter and a tape or noise texture, all in Logic Pro. "
                 "A short dedication card gives the music a person to be for.")
STRUGGLES = ["The chord has a wrong note, such as F# in Dm7: stack letter names (D F A C), then check the sizes of the thirds against the maj7, m7 and dominant 7 patterns (page @CHORDS).",
             "The progression sounds flat or stuck: check that G7 is in bar 2 and that Cmaj7 holds bars 3 and 4; the V chord is the one that pulls toward the I chord (page @PROG).",
             "The chords jump around: compare the notes with the voicing charts and look at how few notes move from chord to chord (page @VOICING).",
             "The swing sounds sloppy or the piece sounds too clean: change one lo-fi move at a time, lower the swing by 5 percent if it feels untidy, and keep the filter and noise gentle (page @SOUND)."]
VAR_EASY = ("Hold each chord for a whole bar, use a Session Player (a Keyboard Player and a Bass Player) for the chords and bass, work in the key of C only, and bounce 16 bars if time runs short: "
            "an intro, one chorus and an outro (page " + str(pg("form")) + ").")
VAR_HARD = ("Add a second ii–V–I in a key of your own (for example G: Am7, D7, Gmaj7), build the chords yourself from stacked thirds, play a looser comping rhythm with the chords on the off-beats, "
            "or add a simple top-note melody from the chord tones (page " + str(pg("voicing")) + ").")
RESOURCES = [("Chords and progression pages (pages @CHORDS and @PROG)",
              "Stacked-thirds drawings of Cmaj7, Dm7 and G7, the formulas for maj7, m7 and dominant 7, and the ii–V–I in C and in F with every note spelled."),
             ("Voicing page (page @VOICING)",
              "Piano-roll charts of every note of the voicings in both keys, with MIDI numbers, how far each note moves and the bass notes."),
             ("Sound page (page @SOUND)",
              "A swing drawing and table in seconds, a soft drum grid, and a checklist of lo-fi moves described by effect type, hedged where versions differ."),
             ("Form and card pages (pages @FORM and @CARD)",
              "A 24-bar map with section times in seconds, a fade-out plan, and the dedication card with sentence starters and rules."),
             ("Worked example and Logic quick reference (pages @EXAMPLE and @LOGICREF)",
              "An invented plan with a dedication and the timings, and where to find each tool, hedged where versions differ.")]
TN_NOTE = ("A good listening day: play each piece and ask the class two questions. Where did the chords change, and which chord is the V that leads home? Which lo-fi move do you hear first? "
           "If a student is lost, count the bars together on the form map. This kit includes no recordings and reproduces no existing song.")
GRADING = ["The rubric: five categories, each scored 1–5, /25 (page @RUBRIC). Students score themselves first; the final grade is the "
           "average of their score and yours.",
           "Chords & Spelling (rubric row 1): compare the Chord Track with the chord table, chord by chord (pages @CHORDS and @PROG).",
           "ii–V–I & Voicings (rubric row 2): open the Piano Roll and compare the notes with the charts; ask which notes move (page @VOICING).",
           "Lo-Fi Feel (rubric row 3): listen to the swing, the drums, the filter and the texture one at a time, and check the numbers on the sound page (page @SOUND).",
           "Form & Mix (rubric row 4): play the bounce, check 24 bars and about 76.8 seconds, the fade-out and the levels (page @FORM).",
           "Dedication & Reflection (rubric row 5): the dedication card, the feedback questions and the Reflection page are the evidence (pages @CARD and @REFLECT)."]

SONG_NOTE = ("No audio, recordings, lyrics, notation, presets or Logic project files are included, and no existing song is reproduced. Students make every sound themselves. "
             "The chord charts, voicings, groove patterns, sentence starters and the worked example are original to this kit.")
VOICE_NOTE = ("Every chord chart and groove in this kit is original, and the chords themselves are general music theory. Students use only Logic’s own Session Players, drum kits and instruments, "
              "and they write their own dedication. They do not copy an existing song, melody or lyric, and no song is named in this kit.")
CREDITS = ["The chords, progression, voicing, sound, form and card pages, the charts, the checklists and the worked example: original work, Hudson Beat. "
           "The numbers are computed in code and checked. No recording, notation of an existing song, preset or published patch is included.",
           "The cover illustration is a pre-made drawing of a heart and a cassette tape; the other drawings are made in code (the stacked-thirds towers, the progression diagram, the piano-roll charts, the swing and drum grids and the form map). "
           "No audio, video, album art, screenshots, presets or templates from other sources are included. No student work is included."]
LOGIC_INTRO = ("Where to find the tools Lo-Fi Love Song is likely to use. Demonstrate what your class needs on Classes 1 and 2 and then "
               "let students work. Names are from current Logic Pro versions; labels move between versions, so check yours.")
LOGIC_REF = [("Project and tempo", "File › New…, then a Software Instrument track. Set the project tempo in the control bar to 75 BPM and keep the time signature at 4/4. Turn on the metronome if you want a click."),
             ("Chord Track", "Open the Global Tracks (the Global Tracks button or the Track menu, if your version has it) and show the Chord Track. Click in it at bar 1 and set the chord to Dm7 (type the name or choose it from the chord menu), "
              "then add G7 at bar 2 and Cmaj7 at bar 3. Session Players follow the Chord Track, if your version has them."),
             ("Electric piano", "Add a Software Instrument track and look in the Library for an electric piano sound. Retro Synth or Alchemy electric-piano style sounds work too, and so does a Keyboard Player Session Player that follows the Chord Track, if your version has one. "
              "Pick something warm and soft rather than bright."),
             ("Piano Roll", "Double-click a MIDI region to open the Piano Roll. Draw notes with the Pencil tool or by double-clicking the grid, drag a note’s right edge to change its length, and set the Snap to a beat or a bar so the chords land on the grid. "
              "Select the notes and lower their velocity so they play softly. Logic shows MIDI note 60 as C3."),
             ("Bass Player and Drummer", "Add a Bass Player track (a Session Player, if your version has it); it follows the Chord Track. Add a Drummer track, choose a quiet style, and double-click its region to open the Drummer Editor. "
              "Look for the Swing control (if your version has it), keep the pattern simple and turn the level down."),
             ("Quantize and swing", "Select a region and look at the Region parameters in the Inspector: the Quantize menu and the Q-Swing slider (if your version shows it) move off-beat notes later. Start near 60 percent and listen; "
              "slider scales can differ between versions, so trust your ears and your table."),
             ("Filter and EQ", "Open the plug-ins on the instrument’s channel strip. Use an EQ or filter that cuts the highs (a low-pass or high-cut filter), or the cutoff control of a synth’s filter. Start around 4,000 Hz and move it until the sound is soft but not muffled."),
             ("Tape, noise and bit effects", "From the plug-in menu, look for a tape or saturation style effect (in the Distortion or Delay groups), a slow chorus or other modulation effect for a gentle wobble, and a Bitcrusher or similar bit-reduction effect, if your version has them. "
              "For noise, set a synth to a noise-only sound or load a noise sound you made into a sampler, and keep it very quiet."),
             ("Automation, mix and bounce", "Press A to show automation, choose Volume, and draw points for a fade-out over bars 23 and 24. Open the Mixer (key command X, if your version has it) and keep the master’s peaks below 0 dBFS. "
              "Then File › Bounce › Project or Section (Command-B), MP3 or WAV. In Finder, Control-click the .logicx and choose Compress.")]
PRESENT_CHECK = [f"Files named {FILE_NAME}; the .mp3 or .wav and the zipped .logicx handed in",
                 "Reflection page done (page @REFLECT)", "Three questions for classmates written",
                 "Rubric self-score done (page @RUBRIC)"]
VOCAB_PROMPT = "Where it shows up in my piece:"
TN1_EXTRA = (
    '<div class="box acc-b" style="margin-top:4pt"><span class="k">Where this kit helps with each struggle</span><ul style="margin:0">'
    '<li style="font-size:11.6pt;margin-bottom:3pt">Wrong notes in a chord: the chords page (page @CHORDS) draws the stacked thirds and gives the formulas and practice chords with answers.</li>'
    '<li style="font-size:11.6pt;margin-bottom:3pt">A flat progression: the progression page (page @PROG) shows the ii–V–I in C and F with every note spelled.</li>'
    '<li style="font-size:11.6pt;margin-bottom:3pt">Chords that jump: the voicing page (page @VOICING) charts every note and counts how far each one moves.</li>'
    '<li style="font-size:11.6pt;margin-bottom:0">A sloppy or too-clean feel: the sound page (page @SOUND) gives the swing in seconds, a soft drum grid and a lo-fi checklist.</li></ul></div>')
TN1_SIZE = 11.6
PROJ_SIZE = 10.9
VOCAB_GAP = 5
LOGIC_SIZE = 10.0
PROJ1_EXTRA = ""
RUBRIC_EXTRA = ('<div class="box acc-b" style="margin-top:4pt;padding:4pt 10pt"><span class="k">Evidence to look at</span>'
                '<p style="margin:0;font-size:9.2pt;line-height:1.3">Chords &amp; Spelling: pages @CHORDS and @PROG. ii–V–I &amp; Voicings: page @VOICING. Lo-Fi Feel: page @SOUND. '
                'Form &amp; Mix: page @FORM. Dedication &amp; Reflection: pages @CARD, @PRESENT and @REFLECT.</p></div>')

# ================================================================ the worked example: an invented plan at 75 BPM
EX_WEAK = "I will make a chill song with a piano and copy a tune I like from the radio. I will add some drums and make it sound old."
EX_STRONG = (f"My piece is a lo-fi love song at 75 BPM, in 4/4. One bar lasts 240 ÷ 75 = 3.2 seconds, so a chorus of 8 bars lasts 25.6 seconds and 24 bars last 76.8 seconds. "
             f"Chorus 1 is in C with Dm7, G7 and Cmaj7; chorus 2 moves up to F with Gm7, C7 and Fmaj7. Each chord is built from stacked thirds, such as Dm7 = D F A C. In the Piano Roll I entered the voicings from the chart, "
             f"so only a few notes move: from Dm7 to G7 the A falls to G and the C falls to B. The swing is 60 percent, so each long eighth is 0.48 s and each short one 0.32 s. I added soft drums, a bass that follows the chords, a low-pass filter "
             f"and a very quiet noise layer, and I fade the master out over bars 23 and 24, from 70.4 s to 76.8 s.")
EX_CARD = "For my little brother, who waits for me after practice every day. This one is for the walks home. Thanks for being my favorite listener."
EX_QUESTIONS = ["Could you hear the chords change from Dm7 to G7 and then settle on Cmaj7?",
                "Which lo-fi move did you notice first?",
                "Did the key change in chorus 2 feel like a lift?"]
EX_NOTE = ("the chords are built from stacked thirds, only a few notes move between chords, the lo-fi moves are gentle and the form repeats so a listener can follow it")

# ================================================================ drawings (all in code except the hero, labels logged for the fit check)
BLACK_KEYS = {1, 3, 6, 8, 10}


def stack_body(name="stack", W=1500):
    """Three towers of stacked thirds in the key of C: Cmaj7, Dm7 and G7. Four boxes (root at the bottom, then 3rd, 5th, 7th) with the size of each third between them."""
    out = []
    cw = W / 3
    bh, gap, top = 62, 52, 96
    for i, (num, root, q) in enumerate((("I", "C", "maj7"), ("ii", "D", "m7"), ("V", "G", "7"))):
        x0 = i * cw
        notes = spell(root, q)
        nm = sym(root, q)
        out.append(f'<text x="{x0 + 70}" y="48" font-family="Oswald" font-weight="700" font-size="52" class="towername">{nm}</text>')
        out.append(D.t_(x0 + 70, 82, QUAL_NAME[q], 24, 400, "Source Sans 3", anchor="start"))
        D.lab(name + " titles", QUAL_NAME[q], 24, cw - 90)
        D.lab(name + " titles", nm, 52, cw - 90)
        for k in range(3, -1, -1):
            y = top + (3 - k) * (bh + gap)
            fill, txt = (ACCENT, "#fff") if k == 0 else (("#000", "#fff") if k == 3 else ("#fff", "#000"))
            out.append(f'<rect class="tone" x="{x0 + 110}" y="{y}" width="150" height="{bh}" rx="12" fill="{fill}" stroke="#000" stroke-width="4"/>')
            out.append(f'<text x="{x0 + 185}" y="{y + 44}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="40" fill="{txt}" class="towernote">{notes[k]}</text>')
            out.append(D.t_(x0 + 96, y + 42, ROLE[k], 26, 700, anchor="end"))
            D.lab(name + " roles", ROLE[k], 26, 80)
            if k < 3:
                t = QUAL_THIRDS[q][k]
                gy = y - gap / 2 + 9
                out.append(D.t_(x0 + 284, gy, f"+{THIRD_SEMIS[t]} {t}", 24, 600, "Source Sans 3", anchor="start"))
                D.lab(name + " gaps", f"+{THIRD_SEMIS[t]} {t}", 24, cw - 300)
        yb = top + 4 * bh + 3 * gap + 42
        semis = " ".join(str(s) for s in QUAL[q])
        out.append(D.t_(x0 + 185, yb, f"semitones above the root: {semis}", 23, 600, "Source Sans 3"))
        D.lab(name + " foot", f"semitones above the root: {semis}", 23, cw - 20)
    return padded("".join(out), W, top + 4 * bh + 3 * gap + 56, 16)


def prog_body(name="prog", W=1500):
    """The ii-V-I as a four-bar loop in two keys: a block for every bar with the Roman numeral, the chord and its spelled notes."""
    out = []
    lw, cw, gap, rh, rg = 150, 322, 14, 190, 30
    for r, key in enumerate(("C", "F")):
        y = r * (rh + rg)
        out.append(D.t_(lw - 16, y + rh / 2 - 4, "KEY OF", 26, 700, anchor="end"))
        out.append(D.t_(lw - 16, y + rh / 2 + 56, key, 64, 700, anchor="end", fill_=ACCENT))
        D.lab(name + " rows", "KEY OF", 26, lw - 22)
        for b, num in enumerate(LOOP):
            x = lw + b * (cw + gap)
            fill, txt = {"ii": (ACC_LIGHT, "#000"), "V": (ACCENT, "#fff"), "I": ("#fff", "#000")}[num]
            out.append(f'<rect class="bar" x="{x}" y="{y}" width="{cw}" height="{rh}" rx="16" fill="{fill}" stroke="#000" stroke-width="5"/>')
            out.append(D.t_(x + 18, y + 36, f"BAR {b + 1}", 22, 500, anchor="start", fill_=txt))
            out.append(f'<text x="{x + cw - 18}" y="{y + 40}" text-anchor="end" font-family="Oswald" font-weight="700" font-size="40" fill="{txt}" class="romnum">{num}</text>')
            D.lab(name + " cells", "BAR 4", 22, 140)
            if b == 3:
                out.append(D.t_(x + cw / 2, y + 112, "(hold)", 40, 500, "Source Sans 3", fill_=txt))
                out.append(D.t_(x + cw / 2, y + 168, " ".join(chord_notes(key, num)), 30, 600, "Source Sans 3", fill_=txt))
            else:
                out.append(f'<text x="{x + cw / 2}" y="{y + 116}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="64" fill="{txt}" class="chordname">{chord_name(key, num)}</text>')
                D.lab(name + " chords", "Cmaj7", 64, cw - 40)
                out.append(D.t_(x + cw / 2, y + 168, " ".join(chord_notes(key, num)), 30, 600, "Source Sans 3", fill_=txt))
            D.lab(name + " notes", "D F# A C", 30, cw - 40)
    ly = 2 * rh + rg + 52
    items = [("ii", ACC_LIGHT, "ii = the 2nd note of the scale"), ("V", ACCENT, "V = the 5th note"), ("I", "#fff", "I = the key note, home")]
    x = lw
    for num, fill, t in items:
        out.append(f'<rect x="{x}" y="{ly - 26}" width="40" height="30" rx="8" fill="{fill}" stroke="#000" stroke-width="4"/>')
        out.append(D.t_(x + 54, ly, t, 26, 600, "Source Sans 3", anchor="start"))
        D.lab(name + " legend", t, 26, 380)
        x += 440
    return padded("".join(out), W, ly + 14, 16)


def roll_body(name, key, W=1500):
    """A piano-roll chart of the four-bar ii-V-I loop in one key: pitch rows, a column for every beat, the chord names on top and every voiced note labelled with its letter.
    Roots are blue, sevenths black, thirds and fifths white. The note rectangles carry class 'pn' so --check can recount them."""
    out = []
    lo, hi = ROLL_RANGE[key]
    nb = 4
    T = nb * BEATS_BAR
    gl, rh = 196, 21
    nr = hi - lo + 1
    gw = W - gl - 8
    px = gw / T
    band_h, num_h = 52, 34
    gy = band_h + num_h + 10
    gh = nr * rh
    scale_pcs = {pc_of(n) for n in SCALE[key]}
    pcname = {pc_of(n): n for n in SCALE[key]}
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
    for num, b0, nbars in LOOP_SEGS:
        x = gl + b0 * BEATS_BAR * px
        w = nbars * BEATS_BAR * px
        fill, txt = {"ii": (ACC_LIGHT, "#000"), "V": (ACCENT, "#fff"), "I": ("#fff", "#000")}[num]
        out.append(f'<rect class="band" x="{x + 2:.1f}" y="2" width="{w - 4:.1f}" height="{band_h}" rx="8" fill="{fill}" stroke="#000" stroke-width="3"/>')
        out.append(f'<text x="{x + w / 2:.1f}" y="40" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="34" fill="{txt}" class="chordname">{chord_name(key, num)}</text>')
        out.append(D.t_(x + w / 2, band_h + num_h - 6, num, 22, 700, fill_="#000"))
        D.lab(name + " chords", "Cmaj7", 34, w - 24)
    for s, d, m in voicing_notes(key):
        x = gl + s * px + 2
        y = gy + (hi - m) * rh + 3
        num = seg_of_beat(s)
        role = role_of(m, key, num)
        fill, txt = (ACCENT, "#fff") if role == 0 else (("#000", "#fff") if role == 3 else ("#fff", "#000"))
        out.append(f'<rect class="pn" x="{x:.1f}" y="{y}" width="{d * px - 4:.1f}" height="{rh - 6}" rx="4" fill="{fill}" stroke="#000" stroke-width="3"/>')
        out.append(f'<text x="{x + 12:.1f}" y="{y + rh - 7}" font-family="Oswald" font-weight="700" font-size="16" fill="{txt}" class="pnl">{midi_name(m, key, num)}</text>')
    for t in range(T):
        out.append(D.t_(gl + (t + .5) * px, gy + gh + 28, str(t % BEATS_BAR + 1), 18, 700 if t % BEATS_BAR == 0 else 500, fill_="#000" if t % BEATS_BAR == 0 else "#555"))
    return padded("".join(out), W, gy + gh + 36, 16)


def swing_body(name="swing", W=1500):
    """One bar of eighth notes three ways: straight (50 percent), lo-fi (60 percent) and a full triplet shuffle (2/3). The first eighth of each pair is long, the second short."""
    out = []
    gl = 330
    gw = W - gl - 10
    B = gw / 4
    top = 46
    rows = [("STRAIGHT", "50 percent", F(1, 2)), ("LO-FI SWING", "60 percent", F(3, 5)), ("TRIPLET SHUFFLE", "about 67 percent", F(2, 3))]
    rh, rg = 76, 14
    for r, (a, b, frac) in enumerate(rows):
        y = top + r * (rh + rg)
        out.append(D.t_(gl - 18, y + 34, a, 30, 700, anchor="end"))
        out.append(D.t_(gl - 18, y + 62, b, 24, 400, "Source Sans 3", anchor="end"))
        D.lab(name + " rows", a, 30, gl - 24)
        D.lab(name + " rows", b, 24, gl - 24)
        out.append(f'<rect x="{gl}" y="{y}" width="{gw:.1f}" height="{rh}" fill="#fff" stroke="#000" stroke-width="3"/>')
    for t in range(5):
        x = gl + t * B
        out.append(f'<line x1="{x:.1f}" y1="{top - 8}" x2="{x:.1f}" y2="{top + 3 * rh + 2 * rg + 8}" stroke="#000" stroke-width="3"/>')
    for beat in range(4):
        out.append(D.t_(gl + (beat + .5) * B, 30, f"beat {beat + 1}", 26, 700))
    for r, (a, b, frac) in enumerate(rows):
        y = top + r * (rh + rg)
        for beat in range(4):
            x = gl + beat * B
            lw_ = float(frac) * B
            if r == 0:
                out.append(f'<rect class="straight" x="{x + 3:.1f}" y="{y + 12}" width="{lw_ - 6:.1f}" height="52" rx="8" fill="#fff" stroke="#000" stroke-width="4"/>')
                out.append(f'<rect class="straight" x="{x + lw_ + 3:.1f}" y="{y + 12}" width="{B - lw_ - 6:.1f}" height="52" rx="8" fill="#fff" stroke="#000" stroke-width="4"/>')
            else:
                out.append(f'<rect class="long" x="{x + 3:.1f}" y="{y + 12}" width="{lw_ - 6:.1f}" height="52" rx="8" fill="{ACCENT}" stroke="#000" stroke-width="4"/>')
                out.append(f'<rect class="short" x="{x + lw_ + 3:.1f}" y="{y + 12}" width="{B - lw_ - 6:.1f}" height="52" rx="8" fill="#000" stroke="#000" stroke-width="4"/>')
    ya = top + 3 * rh + 2 * rg + 50
    xs, xw = gl + B * 0.5, gl + B * 0.6
    out.append(f'<line x1="{xs:.1f}" y1="{top + rh - 4}" x2="{xs:.1f}" y2="{ya - 20}" stroke="#000" stroke-width="3"/>')
    out.append(f'<line x1="{xw:.1f}" y1="{top + rh + rg + rh - 4}" x2="{xw:.1f}" y2="{ya - 20}" stroke="{ACCENT}" stroke-width="5"/>')
    t1, t2 = "straight “and”: 1/2 of the beat", "lo-fi “and”: 3/5 of the beat"
    out.append(D.t_(xs - 14, ya + 14, t1, 26, 700, "Source Sans 3", anchor="end"))
    out.append(D.t_(xw + 14, ya + 14, t2, 26, 700, "Source Sans 3", anchor="start", fill_=ACCENT))
    D.lab(name + " notes", t1, 26, xs - 30)
    D.lab(name + " notes", t2, 26, W - xw - 30)
    return padded("".join(out), W, ya + 34, 16)


def drum_body(name="drums", W=1500):
    """One bar of the soft lo-fi drum groove on eight eighth-note steps (1 & 2 & 3 & 4 &): hi-hat on every step, snare on beats 2 and 4, kick on 1, the 'and' of 2 and the 'and' of 3."""
    out = []
    gl = 260
    gw = W - gl - 10
    cw = gw / 8
    rh = 50
    top = 40
    for beat in range(4):
        out.append(D.t_(gl + (beat * 2 + 1) * cw, 28, f"beat {beat + 1}", 26, 700))
    for r, ln in enumerate(DRUMS):
        y = top + r * rh
        out.append(D.t_(gl - 16, y + 34, ln, 30, 700, anchor="end"))
        D.lab(name + " lanes", ln, 30, gl - 24)
        for t in range(8):
            x = gl + t * cw
            out.append(f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{rh}" fill="{"#EDEDED" if (t // 2) % 2 == 0 else "#fff"}" stroke="#000" stroke-width="{2.6 if t % 2 == 0 else .8}"/>')
            if t in DRUMS[ln]:
                out.append(f'<rect class="hit" x="{x + 8:.1f}" y="{y + 8}" width="{cw - 16:.1f}" height="{rh - 16}" rx="7" fill="{ACCENT if ln != "HI-HAT" else "#000"}"/>')
    gh = len(DRUMS) * rh
    out.append(f'<rect x="{gl}" y="{top}" width="{gw:.1f}" height="{gh}" fill="none" stroke="#000" stroke-width="4"/>')
    for t in range(8):
        out.append(D.t_(gl + (t + .5) * cw, top + gh + 34, COUNTS[t], 28 if t % 2 == 0 else 24, 700 if t % 2 == 0 else 500, fill_="#000" if t % 2 == 0 else "#666"))
    return padded("".join(out), W, top + gh + 44, 16)


# which sections each instrument lane plays in (lane row: class, bar spans); derived from SECTIONS, checked against the section table text in --check
PLAYS = {1: ("keys", (0, 1, 2, 3)), 2: ("bass", (1, 2)), 3: ("drums", (1, 2)), 4: ("noise", (0, 1, 2, 3))}
LANE_SPANS = {r: (cls, [(SECTIONS[i][1], SECTIONS[i][2]) for i in idx]) for r, (cls, idx) in PLAYS.items()}


def map_body(W=1600, name="map"):
    """The 24-bar form map: intro, two choruses and an outro, the chord of every bar, the e-piano, bass, drums and noise, and the master level with its fade-out."""
    out = []
    gl = 230
    gw = W - gl - 12
    bw = gw / TOTAL_BARS
    sec_y, num_y, lane_y0, lh, lg = 0, 56, 70, 46, 8
    lanes = ["CHORDS", "E-PIANO", "BASS", "DRUMS", "NOISE", "MASTER LEVEL"]
    for i, (nm, a, b, k) in enumerate(SECTIONS):
        x = gl + (a - 1) * bw
        out.append(f'<rect class="chorus" x="{x + 2:.1f}" y="{sec_y}" width="{(b - a + 1) * bw - 4:.1f}" height="44" rx="10" fill="{ACCENT if i in (1, 2) else "#000"}"/>')
        out.append(D.t_(x + (b - a + 1) * bw / 2, sec_y + 31, nm, 25 if i in (1, 2) else 25, 700, fill_="#fff"))
        D.lab(name + " sections", nm, 25, (b - a + 1) * bw - 20)
    for b in range(1, TOTAL_BARS + 1):
        out.append(D.t_(gl + (b - .5) * bw, num_y + 6, str(b), 16, 600, fill_="#333"))
    for r, ln in enumerate(lanes):
        y = lane_y0 + r * (lh + lg)
        out.append(D.t_(gl - 14, y + lh * 0.62, ln, 22, 700, anchor="end"))
        D.lab(name + " lanes", ln, 22, gl - 20)
        out.append(f'<rect x="{gl}" y="{y}" width="{gw:.1f}" height="{lh}" fill="#fff" stroke="#000" stroke-width="2"/>')
    for k in (4, 12, 20):
        x = gl + k * bw
        out.append(f'<line x1="{x:.1f}" y1="{num_y + 12}" x2="{x:.1f}" y2="{lane_y0 + 6 * (lh + lg)}" stroke="#000" stroke-width="3.4"/>')
    y = lane_y0
    for b in range(1, TOTAL_BARS + 1):
        num = LOOP[(b - 1) % 4]
        fill = {"ii": ACC_LIGHT, "V": ACCENT, "I": "#fff"}[num]
        x = gl + (b - 1) * bw
        out.append(f'<rect class="cbar" x="{x + 1.5:.1f}" y="{y + 4}" width="{bw - 3:.1f}" height="{lh - 8}" rx="4" fill="{fill}" stroke="#000" stroke-width="2"/>')
        out.append(D.t_(x + bw / 2, y + 30, num, 17, 700, fill_="#fff" if num == "V" else "#000"))
    for r, (cls, blocks) in LANE_SPANS.items():
        yy = lane_y0 + r * (lh + lg)
        for a, b in blocks:
            out.append(f'<rect class="{cls}" x="{gl + (a - 1) * bw + 2:.1f}" y="{yy + 6}" width="{(b - a + 1) * bw - 4:.1f}" height="{lh - 12}" rx="8" fill="{ACC_LIGHT}" stroke="#000" stroke-width="3"/>')
    y = lane_y0 + 5 * (lh + lg)
    xa, xb = gl + (FADE_FROM - 1) * bw, gl + TOTAL_BARS * bw
    out.append(f'<polyline class="level" points="{gl + 4:.1f},{y + 9} {xa:.1f},{y + 9} {xb - 2:.1f},{y + lh - 8}" fill="none" stroke="{ACCENT}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>')
    out.append(D.t_(gl + 20 * bw - 14, y + 39, "FADE-OUT, bars 23–24", 20, 700, anchor="end", fill_=ACCENT))
    D.lab(name + " fade", "FADE-OUT, bars 23–24", 20, 300)
    ya = lane_y0 + 6 * (lh + lg) + 16
    for k in (0, 4, 12, 20, 24):
        x = gl + k * bw
        out.append(f'<line x1="{x:.1f}" y1="{ya - 12}" x2="{x:.1f}" y2="{ya}" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(min(max(x, gl + 24), gl + gw - 28), ya + 26, f"{fmt(k * bar_len(BPM))} s", 20, 600))
    cap = f"At {BPM} BPM a bar lasts {fmt(bar_len(BPM))} s: a chorus of 8 bars is 25.6 s and 24 bars are 76.8 s"
    out.append(D.t_(gl + gw / 2, ya + 64, cap, 22, 400, "Source Sans 3"))
    D.lab(name + " cap", cap, 22, gw)
    return padded("".join(out), W, ya + 76, 16)


HX, HY, HW, HH = 340, 352, 746, 702          # the hero art's drawn area (its bounding box 380..1045 x 392..1013 plus 40 clear on every side)


def hero_body():
    """The pre-made art (art/hero.png, unchanged). The viewBox is the drawn area of the 1400 x 1400 file plus 40 units of clear padding on every side, which --check proves from the file."""
    return (f'<image href="../art/hero.png" x="{-HX}" y="{-HY}" width="1400" height="1400"/>', HW, HH)


DRAWINGS = {"hero": hero_body, "stack": lambda: stack_body("stack deck", 1500), "prog": lambda: prog_body("prog deck", 1500),
            "roll": lambda: roll_body("roll deck", "C", 1500), "swing": lambda: swing_body("swing deck", 1500), "map": lambda: map_body(1600, "map deck")}
DRAWING_PX = {"hero": 1340, "stack": 2000, "prog": 2000, "roll": 2000, "swing": 2000, "map": 2000}
SIDE = {"stack": ["Stack thirds: root, 3rd, 5th, 7th", "The size of each third makes the chord"],
        "prog": ["ii, V, I in C and in F", "Four bars: one, one, then two held"],
        "roll": ["Only a few notes move at each change", "Blue roots, black sevenths"],
        "swing": ["60 percent: long 0.48 s, short 0.32 s", "The off-beat lands 3/5 of the way"],
        "map": ["24 bars at 75 BPM last 76.8 seconds", "Chorus 2 moves up to F"]}
# extra drawings used on pages only, rendered alone on a transparent ground by --check as well
PAGE_DRAWINGS = {"stack-page": lambda: stack_body("stack page", 1500), "prog-page": lambda: prog_body("prog page", 1500),
                 "roll-c": lambda: roll_body("roll c", "C", 1500), "roll-f": lambda: roll_body("roll f", "F", 1500),
                 "swing-page": lambda: swing_body("swing page", 1500), "drum-page": lambda: drum_body("drum page", 1500),
                 "map-page": lambda: map_body(1600, "map page")}


def label_extras():
    for k, fn in PAGE_DRAWINGS.items():
        fn()


def fig(drawing, pct=100, mb=3):
    """A drawing at pct percent of the page width, centred."""
    return f'<div style="width:{pct}%;margin:0 auto {mb}pt">{D.body_svg(drawing)}</div>'

# ================================================================ intro deck: (class, kind, title, body, speaker notes)
SLIDES = [
    (1, "title", "Lo-Fi Love Song", "Seventh chords, the ii–V–I and a lazy swing",
     "Class 1, the first minute. No audio is included in this deck. Open with the idea: you will build a slow, warm lo-fi piece in Logic Pro with seventh chords, a ii–V–I progression, a lazy swing and a little tape and noise, "
     "and you will write a short dedication for someone you care about. February brings Valentine’s Day, and this is a project for friends, family and the class. Nobody needs to read music, and no existing song or recording is used."),
    (1, "listen", "Hear the lean", "Think, then share|Teacher: tap a slow, steady beat on the desk. First tap each pair of taps evenly (1-and, 2-and), then tap the second tap of each pair a little late, like a lazy lean.|"
     "What changed between the two patterns?|Which one sounds more relaxed, and why?|Where have you heard music that leans back like that?",
     "Tap the beat twice, as the slide says, and ask the three questions. Nothing is played from a speaker. Students will say lazy, loose, sleepy or swinging; write their words on the board. "
     "The late second tap is swing: the off-beat arrives later than straight. By the end of Class 2 students will say exactly how late, as a percent of a beat and in seconds."),
    (1, "bullets", "What is the lo-fi love song project?", "Seventh chords built from stacked thirds|The ii–V–I in two keys: C and F|A lazy swing, soft drums, filter and texture|24 bars, 76.8 seconds, and a short dedication",
     "The project in four lines. Every student builds a lo-fi piece at 75 BPM in Logic Pro: seventh chords spelled from stacked thirds, the ii–V–I on a Chord Track in the key of C (Dm7, G7, Cmaj7) and the key of F (Gm7, C7, Fmaj7), "
     "voicings entered in the Piano Roll, and the lo-fi moves of swing, soft drums, a low-pass filter and a tape or noise texture. The form is an intro, two choruses and an outro, 24 bars, which last 76.8 seconds at 75 BPM. "
     "Students write a short dedication on a card. No audio ships: students make every sound."),
    (1, "days", "Three classes", "",
     "The shape of the project. Class 1: build and spell the chords and set up the ii–V–I. Class 2: enter the voicings, then make it lo-fi with swing, drums, bass, a filter and texture. Class 3: arrange the 24 bars, write the dedication card, "
     "fade out, mix, bounce, present and reflect. The badge on this slide reads Classes 1 to 3 because it covers all three. With two classes, do the key of C only in Class 1 and the lo-fi moves and the arrangement in Class 2; "
     "with four, add a day for the dedication card and presentations. Hand out the chords page now."),
    (1, "pic", "Stack thirds, make a chord", "stack",
     f"Class 1. A seventh chord has four notes stacked in thirds, skipping a letter name each time: C, E, G, B. The size of each third decides the chord. Cmaj7 stacks a major third (4 semitones), a minor third (3) and a major third (4): C E G B. "
     f"Dm7 stacks minor, major, minor: D F A C. G7 stacks major, minor, minor: G B D F. Count the semitones above the root: 0, 4, 7, 11 for maj7; 0, 3, 7, 10 for m7; 0, 4, 7, 10 for a dominant 7. The chords page is page {pg('chords')}."),
    (1, "bullets", "Three kinds of seventh chord", "maj7: major, minor, major thirds (0-4-7-11)|m7: minor, major, minor thirds (0-3-7-10)|Dominant 7: major, minor, minor thirds (0-4-7-10)|Letters: C E G B, D F A C, G B D F",
     f"Class 1. The three kinds this project uses. A major seventh chord, written maj7, has a major seventh above the root, 11 semitones. A minor seventh chord, written m7, has a minor third and a minor seventh. "
     f"A dominant seventh chord, written with just a 7, has a major third and a minor seventh. Spell each with every letter name used once: C E G B, D F A C, G B D F. Sharps and flats appear when a letter needs one, as the B-flat in Gm7 (G Bb D F). "
     f"The practice chords with answers are on page {pg('chords')}."),
    (1, "pic", "The ii–V–I in two keys", "prog",
     f"Class 1. Build a seventh chord on each note of a major scale using only that scale’s notes. On the 1st note you get a maj7 chord, on the 2nd a m7 chord and on the 5th a dominant 7. The progression ii, V, I is the loop: "
     f"in C, Dm7 (D F A C), G7 (G B D F) and Cmaj7 (C E G B); in F, Gm7 (G Bb D F), C7 (C E G Bb) and Fmaj7 (F A C E). Each chord lasts one bar except the last, which holds two, so the loop is four bars. "
     f"The V chord leads home to I. The progression page is page {pg('prog')}."),
    (1, "steps", "Set up the chords in Logic", "Set the tempo to 75 BPM in the control bar|Show the Chord Track in the Global Tracks|Add Dm7 at bar 1, G7 at bar 2 and Cmaj7 at bar 3|Copy the loop to cover bars 1–12, then add the F chords from bar 13|Play it with an electric piano or a Keyboard Player",
     f"Class 1. Demonstrate on the projector. Set the project tempo to 75 BPM and keep 4/4. Open the Global Tracks (the button in the track header area or the Track menu, if your version has it) and show the Chord Track; click in it and set the chord, "
     f"typing the name or choosing it from the chord menu. A chord holds until the next one starts. Session Players follow the Chord Track, if your version has them, so a Keyboard Player or Bass Player will play what you wrote. "
     f"The quick reference is page {pg('logicref')}. Students who finish can listen to the loop and say which chord feels like home."),
    (2, "pic", "Voicings in the Piano Roll", "roll",
     f"Class 2. This chart shows the key of C: four bars of the ii–V–I loop. Each column is a beat and each row a pitch. Roots are blue, sevenths are black, thirds and fifths are white, and the chord of each bar is named at the top. "
     f"Dm7 is D F A C (MIDI 62 65 69 72), G7 is D F G B (62 65 67 71) and Cmaj7 is C E G B (60 64 67 71). Logic labels MIDI note 60 as C3, so the C marked 60 is C3 in your Piano Roll. "
     f"The key of F is on page {pg('voicing')}, with the bass notes."),
    (2, "bullets", "Smooth voice leading", "Dm7 to G7: D and F stay; A falls to G, C falls to B|G7 to Cmaj7: G and B stay; D falls to C, F falls to E|In F, the same shape, seven semitones lower|Only three semitones of motion at each change",
     f"Class 2. Voice leading means moving each note as little as possible. Dm7 to G7: D and F stay, A falls a whole step to G and C falls a half step to B, which is 3 semitones in all. G7 to Cmaj7: G and B stay, D falls to C and F falls to E, 3 semitones again. "
     f"In F the shape is the same seven semitones lower: Gm7 to C7 keeps G and Bb while D falls to C and F falls to E; C7 to Fmaj7 keeps C and E while G falls to F and Bb falls to A. "
     f"The third and seventh of a dominant 7 chord are a tritone, six semitones apart: B and F in G7. That tension pulls toward the I chord. The movement table is on page {pg('voicing')}."),
    (2, "steps", "Enter the voicings", "Double-click the region to open the Piano Roll|Set the grid to a beat or a bar|Draw each note from the chart at its beat|Drag note ends to set each length|Lower the velocity so the chords play softly",
     f"Class 2. Demonstrate the first chord on the projector. Create a MIDI region on a Software Instrument track for bars 1 to 4, double-click it to open the Piano Roll, set the grid to a beat or a bar and draw the four notes of Dm7 from the chart on page {pg('voicing')}, "
     f"each four beats long. Then G7 in bar 2, and Cmaj7 in bars 3 and 4, eight beats long. Select all the notes and lower their velocity (how hard each note is played) so the chords sound soft. Copy the region for the rest of chorus 1, "
     f"then repeat for the key of F. Students who finish begin the bass."),
    (2, "pic", "A lazy swing", "swing",
     f"Class 2. Straight eighths split the beat in half: the second eighth lands 1/2 of the way through the beat. A lo-fi swing around 60 percent gives the first eighth 60 percent of the beat and the second 40 percent. "
     f"At 75 BPM a beat is 0.8 s, so the long eighth is 0.48 s, the short one 0.32 s, and the off-beat arrives 0.08 s later than a straight one would. A full triplet shuffle is about 67 percent. "
     f"Lo-fi sits between straight and shuffle: lazy, not bouncy. The sound page is page {pg('sound')}."),
    (2, "steps", "Make it sound lo-fi", "Swing: raise Q-Swing or use the Drummer’s Swing control|Filter: cut the highs with a low-pass filter near 4,000 Hz|Tape: add a tape or saturation effect and a slow chorus|Noise: a very quiet noise layer under everything|Bit effect: a touch of Bitcrusher, if your version has it",
     f"Class 2. Five moves, one at a time, and listen after each. The Region parameters in the Inspector have a Quantize menu and a Q-Swing slider, if your version shows it; the Drummer Editor may have a Swing control. "
     f"For the filter, use an EQ or filter that cuts the highs, or a synth’s own filter cutoff, and move it until the piano is soft but not muffled. A tape or saturation effect lives in the Distortion or Delay groups, and a slow chorus or other modulation effect makes a gentle wobble. "
     f"For noise, use a synth set to a noise-only sound or a sampler loaded with a noise sound you made, and keep it so quiet you notice it only when it stops. Page {pg('logicref')} has the quick reference."),
    (2, "bullets", "Soft drums and a bass that follows", "Hi-hat on every eighth, quiet|Snare on beats 2 and 4|Kick on 1, the “and” of 2 and the “and” of 3|Bass plays the chord root: D, G, C in the key of C",
     f"Class 2. The drum grid is one bar of eight eighth-note steps: the hi-hat plays on every step, the snare on beats 2 and 4, and the kick on beat 1, the “and” of 2 and the “and” of 3. The “and” steps are the off-beats, so the swing pushes them late. "
     f"Keep every drum soft: lo-fi lets the chords lead. The bass plays the root of each chord, held for the bar: D (MIDI 38), G (43) and C (36) in the key of C, and G (43), C (36) and F (41) in the key of F. "
     f"A Bass Player Session Player can follow the Chord Track instead, if your version has it. The sound page is page {pg('sound')} and the bass notes are on page {pg('voicing')}."),
    (3, "pic", "Twenty-four bars, 76.8 seconds", "map",
     f"Class 3. The form map. The intro is 4 bars of the electric piano and noise in the key of C. Chorus 1 is 8 bars in C, with the bass and drums joining the electric piano and noise. Chorus 2 is 8 bars in F, up a fourth, with the same four parts. The outro is 4 bars in F with only the electric piano and noise, fading out over bars 23 and 24. "
     f"At 75 BPM a bar lasts 3.2 s, a chorus lasts 25.6 s and 24 bars last 76.8 s. Chorus 1 starts at 12.8 s, chorus 2 at 38.4 s, the outro at 64 s and the fade at 70.4 s. Page {pg('form')} has the map and the times."),
    (3, "bullets", "The dedication card", "One to three sentences for someone you care about|A friend, a family member, a teacher, a team or the class|Kind and specific; no private details|You choose whether to share it",
     f"Class 3. Each student writes a short dedication on the card on page {pg('card')}: one to three sentences for someone they care about. It can go to a friend, a family member, a teacher, a team or the whole class; nobody is asked to write to a romantic partner. "
     f"Ask for kind and specific rather than long, and for no last names or private details. Cards stay private unless the student chooses to share. The card is a printed page, not a recording, so no voices are recorded. "
     f"Let students name the bounce after the dedication if they like."),
    (3, "check", "What you turn in", "Bounced .mp3 or .wav, 24 bars, 76.8 seconds|Zipped .logicx project|Named: Your Name – Lo-Fi Love Song|Dedication card, one to three sentences|Reflection page|Rubric self-score and three questions",
     "Class 3. The submission checklist, shortened to fit the slide. Show where students hand in. The file name is Your Name, then Lo-Fi Love Song. Check the length before students bounce: "
     "the bounce should run all 24 bars, which is 76.8 seconds at 75 BPM, and the master should fade out over the last two bars."),
    (3, "rubric", "How it’s scored", "",
     "The rubric: five categories, each scored 1 to 5, for a total out of 25. Students score themselves first; the final grade is the average of their score and yours. "
     "The slide reads the 5 column of each category aloud. Hand out the rubric page so students can self-score before they present."),
    (3, "bullets", "Presentation day", "Play your piece from the top|Point out the ii–V–I and your lo-fi moves|Your three questions for classmates|Answer at least 2 of each classmate’s questions",
     "Class 3, presentations. Each student plays the piece and points out where the ii–V–I loops, where the key moves from C to F, and which lo-fi moves they chose and why. Students write three "
     "questions they want classmates to answer, and answer at least two of each classmate's. Sharing the dedication is optional: a student may read it, show it or keep it private."),
    (3, "closer", "One last thing…", "Stack the thirds.|Let the V lead home.|Lean back on the beat.|Say it to someone you care about.",
     "Close with a listening day: play a piece and ask the class which chord is the V and which lo-fi move they hear first. Then return to the opening: the music was for someone. "
     "Ask a few students what they would like the person on their card to feel when they hear it. No audio is included in this resource; the music is the students' own."),
]
SL = {}
for _i, _s in enumerate(SLIDES, start=1):
    SL.setdefault(_s[0], [_i, _i])[1] = _i


def sl(c):
    return SL[c][0], SL[c][1]


PACING = [
    {"n": 1, "owner": "Hear the idea, build and spell the seventh chords, and set up the ii–V–I on a Chord Track.",
     "do": f"Slides {sl(1)[0]}–{sl(1)[1]}: the tap-the-beat think-and-share, the project, the three classes, stacked thirds, the three kinds of seventh chord, the ii–V–I in two keys and the Chord Track. Hand out the chords and progression pages. "
           "Before they leave, students have spelled the chords, set the tempo to 75 BPM and entered the loop on a Chord Track.",
     "slides": sl(1), "pages": ["chords", "prog", "proj1", "proj2", "proj3", "vocab"],
     "deck": "Chords · progression · Chord Track"},
    {"n": 2, "owner": "Enter the voicings in both keys, then make it lo-fi: swing, drums, bass, filter and texture.",
     "do": f"Slides {sl(2)[0]}–{sl(2)[1]}: the voicing chart, smooth voice leading, entering the notes, the swing, the lo-fi moves and the drums and bass. Demonstrate the swing, then walk the room with one question: "
           "which two notes stay when Dm7 changes to G7, and which move?",
     "slides": sl(2), "pages": ["voicing", "sound", "present"], "deck": "Voicings · swing · lo-fi moves"},
    {"n": 3, "owner": "Arrange 24 bars, write the dedication, fade out, mix, bounce, present and reflect.",
     "do": f"Slides {sl(3)[0]}–{sl(3)[1]}: the form map, the dedication card, what to turn in, the rubric, presentation day and the wrap-up. Students arrange, write the card, add a fade-out, mix, bounce and present.",
     "slides": sl(3), "pages": ["form", "card", "rubric", "present", "reflect"], "deck": "Form · dedication · presentations"},
]
PACING_EXTRA = (
    '<div class="cols" style="margin-top:4pt;gap:14pt"><div class="box acc-b"><span class="k">The one thing to do on Class 1</span>'
    '<p style="margin:0;font-size:10.6pt">Make sure every student leaves with Dm7, G7 and Cmaj7 spelled on paper and on a Chord Track at 75 BPM, so that Class 2 '
    'is all voicings and lo-fi sound. Play each loop and ask the student which chord feels like home.</p></div>'
    '<div class="box"><span class="k">With two or four periods</span><p style="margin:0;font-size:10.6pt"><b>Two classes:</b> Class 1 is the chords, the progression and the voicings in C; '
    'Class 2 is the lo-fi moves, a short chorus 2 in F, the dedication, the arrangement and short presentations. <b>Four classes:</b> keep Classes 1 and 2, then spend Class 3 on the form and the dedication card, and '
    'Class 4 on the mix, presentations and reflection.</p></div></div>')
PACING_SIZE = 10.6
TN2_SIZE = 9.6

SHOTS1 = [("pacing", "Pacing guide", "3 class periods, slide by slide"), ("chords", "Seventh chords", "stacked thirds, spelled"), ("prog", "The ii–V–I", "in C and in F"),
          ("voicing", "Voicing charts", "every note, every key"), ("sound", "Lo-fi sound", "swing in seconds"), ("form", "Form map", "24 bars, 76.8 seconds")]     # 120 dpi page shots: the cover mockup and thumbnails 2 and 3
SHOTS2 = [1, 5, 7, 9, 12, 15]
SHOTS3 = [("tn1", "Teacher notes"), ("example", "Worked example"), ("rubric", "Rubric"), ("card", "Dedication card"), ("sound", "Lo-fi sound"), ("voicing", "Voicings")]     # 80 dpi page shots for thumbnail 4
PREVIEW_PICKS = ["pacing", "prog", "voicing", "form"]

COVER_A = "A Valentine’s Day lo-fi project"
COVER_C = "Logic Pro · seventh chords · ii–V–I · swing"
PDF_COVER = dict(a=24, b=56, c=17, art=6.2)
SQ_COVER = dict(a=36, b=136, c=26, art=500, gap=18)
SQ_B_LINES = ["Lo-Fi Love", "Song"]
SQ_SUB = "3 class periods · seventh chords, ii–V–I, swing"
SQ_HEADS = {1: ("Ready to teach Monday", 76, "Pacing, chord charts, voicings and the /25 rubric in one PDF", 28),
            2: ("How it works", 80, "Three steps from stacked thirds to a lo-fi track", 28),
            3: ("Everything inside", 72, f"Teacher notes, rubric, worked example and a {len(SLIDES)}-slide deck", 28)}
SQ_BANDS = {1: "75 BPM <em>·</em> 24 bars <em>·</em> 76.8 seconds",
            2: "Chords <em>·</em> voicings <em>·</em> lo-fi feel",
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
             ("Student pages", "chords", "reflect", "Chords, progression, voicing charts, lo-fi sound, form map, dedication card, "
              "project sheet (3 pages), rubric, vocabulary, feedback planner, reflection page"),
             ("Intro deck (separate file)", None, None, f"{len(SLIDES)} slides, .pptx + PDF, speaker notes on every slide")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{('pages ' + str(D.IX(f)) + '–' + str(D.IX(l))) if f else 'deck'}</td>"
                  f"<td>{u}</td></tr>" for a, f, l, u in parts)
    inner = (f'<div class="cols"><div>'
             f'{D.H2("What this is", True)}'
             f'<p style="font-size:11.4pt;line-height:1.42">A {CLASSES}-class-period Logic Pro project for high school music technology. Every '
             f'student builds a lo-fi piece at 75 BPM: seventh chords built from stacked thirds, the ii–V–I in the keys of C and F on a Chord Track, smooth voicings entered in the Piano Roll, '
             f'and the lo-fi moves of swing, soft drums, a low-pass filter and a tape or noise texture. They bounce 24 bars, 76.8 seconds, and write a short dedication on a card. It is an original Hudson Beat project.</p>'
             f'{D.H2("Quick start")}<ol>'
             f'<li style="margin-bottom:3pt">Read the pacing guide (page {D.IX("pacing")}) and the teacher notes (pages {D.IX("tn1")}–{D.IX("tn2")}).</li>'
             f'<li style="margin-bottom:3pt">Look at the setup page (page {D.IX("setup")}) and the worked example (page {D.IX("example")}).</li>'
             f'<li style="margin-bottom:3pt">Look at the chords, progression, voicing, sound, form and card pages (pages {D.IX("chords")}–{D.IX("card")}).</li>'
             f'<li style="margin-bottom:3pt">Print the student pages (pages {D.IX("chords")}–{D.IX("reflect")}), one set per student.</li>'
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
             f'<li><b>Pace:</b> Class 1 the chords and the progression; Class 2 the voicings and the lo-fi moves; Class 3 the form, the dedication and presentations (page {D.IX("pacing")}, which also shows two and four periods).</li>'
             f'<li><b>Occasion:</b> February brings Valentine’s Day; the project works any time (page {D.IX("overview")}).</li>'
             f'<li><b>Grading:</b> the rubric, /{RUBRIC_TOTAL}, the average of the student’s and your score (page {D.IX("rubric")}).</li></ul>'
             f'<div class="box" style="margin-top:6pt"><span class="k">In one sentence</span><p style="margin:0;font-size:12pt">Students learn that '
             f'a seventh chord is stacked thirds, a ii–V–I is a few notes moving, and a lo-fi feel is a set of small, measurable choices made for someone.</p></div>'
             f'</div></div>')
    return D.page("How to use this resource", "START HERE", "Teacher", inner, n, key="howto")


def overview_page(n, wm=False):
    inner = (f'<div class="cols"><div>'
             f'<div class="box inv" style="margin-bottom:6pt"><span class="k">The project in one line</span><p style="margin:0;font-size:12pt">'
             f'<b>{TITLE}</b> · A lo-fi project · Logic Pro<br>Seventh chords and a ii–V–I in C and F, a lazy swing, 24 bars at 75 BPM and a dedication.</p></div>'
             f'{D.H2("What students make")}'
             f'<p style="font-size:11.2pt;line-height:1.42">A 76.8-second lo-fi piece. The chords Dm7, G7 and Cmaj7 and then Gm7, C7 and Fmaj7 sit on a Chord Track as a four-bar loop; '
             f'the voicings enter the Piano Roll from original charts; a bass and soft drums follow, with a swing near 60 percent; a low-pass filter and a tape or noise texture make it sound worn. '
             f'The form is an intro, chorus 1 in C, chorus 2 in F and an outro, and the master fades out over the last two bars. '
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
    return D.page("Project overview", "OVERVIEW", "Lo-fi project", inner, n, key="overview")


def setup_page(n, wm=False):
    inner = (f'<style>.sb p, .sb li {{ font-size: 11.4pt; line-height: 1.42; margin-bottom: 5pt; }}</style><div class="cols"><div class="big sb">'
             f'{D.H2("You need", True)}<ul>'
             f'<li><b>A Mac with Logic Pro</b> for each student and <b>headphones</b> for everyone. A MIDI keyboard helps but is not needed: the notes are drawn in the Piano Roll.</li>'
             f'<li><b>Logic’s own sounds:</b> an electric piano or keys sound for the chords, a Bass Player or a bass instrument, and a Drummer or a drum kit. Nobody needs to read notation.</li>'
             f'<li><b>Effects:</b> an EQ or filter, and, if your version has them, a tape or saturation effect, a modulation effect such as chorus, and a Bitcrusher. The pages describe each by what it does.</li>'
             f'<li><b>A place to hand in</b> the .mp3 or .wav files, the zipped .logicx and the reflection.</li>'
             f'<li><b>Printed student pages</b>, one set each (pages {D.IX("chords")}–{D.IX("reflect")}), and a few spare dedication cards (page {D.IX("card")}).</li></ul>'
             f'{D.H2("Before Class 1")}'
             + "".join(D.chk(c, 13, "font-size:11.4pt;margin-bottom:7pt") for c in [
                 f"Read the chords and progression pages (pages {D.IX('chords')} and {D.IX('prog')}) so you can answer ‘why is G7 a dominant 7?’ and ‘what is the ii chord in F?’",
                 f"Open Logic and find the Chord Track, the Piano Roll and the Region parameters (see page {D.IX('logicref')}).",
                 f"Check which controls your version shows: the Drummer’s Swing, the Region parameters’ Q-Swing and the Session Players.",
                 f"Read the worked example (page {D.IX('example')}) and decide whether to show it before or after students write their cards."]) +
             f'</div><div class="big sb">'
             f'{D.H2("What to watch", True)}'
             f'<p style="font-size:11.2pt">Watch for a wrong letter in a chord, chords that sit in the wrong bars, voicings that jump instead of moving a little, a swing that sounds sloppy, drums that are too loud, noise that is too loud, and a mix that clips. {TN_NOTE}</p>'
             f'<div class="box acc-b" style="margin-top:2pt"><span class="k">The occasion and the dedication</span><p style="margin:0;font-size:10.2pt;line-height:1.38">{D.fill(THEME_NOTE)}</p></div>'
             f'{D.H2("Original music only")}'
             f'<div class="box"><p style="margin:0;font-size:10.2pt;line-height:1.38">{VOICE_NOTE}</p></div>'
             f'<div class="box" style="margin-top:6pt"><span class="k">Kind and private</span><p style="margin:0;font-size:10.2pt;line-height:1.38">Some students may not want to name anyone, or may find the occasion awkward. '
             f'Offer “the class”, a teacher, a team or a pet as the dedication, and let any student write a thank-you instead. Read the cards before anything is shared. Keep headphone volume at a comfortable level.</p></div>'
             f'</div></div>')
    return D.page("Setup and what to watch", "SETUP", "Teacher", inner, n, key="setup")


# ================================================================ the student pages
def tempo_rows():
    rows = []
    for bpm in TEMPOS:
        hi = ' class="hi"' if bpm == BPM else ''
        b, e = ("<b>", "</b>") if bpm == BPM else ("", "")
        rows.append(f"<tr{hi}><td>{b}{bpm}{e}</td><td>{dec(spb(bpm), 3)}</td><td>{dec(bar_len(bpm), 3)}</td><td>{dec(chorus_len(bpm), 3)}</td><td>{b}{dec(piece_len(bpm), 3)}{e}</td></tr>")
    return "".join(rows)


def swing_rows():
    rows = []
    for pct in SWINGS:
        hi = ' class="hi"' if pct == SWING else ''
        b, e = ("<b>", "</b>") if pct == SWING else ("", "")
        rows.append(f"<tr{hi}><td>{b}{pct}{e}</td><td>{dec(long_s(BPM, pct), 3)}</td><td>{dec(short_s(BPM, pct), 3)}</td><td>{dec(late_s(BPM, pct), 3)}</td></tr>")
    return "".join(rows)


def type_rows():
    rows = []
    ex = {"maj7": ("C", "Cmaj7"), "m7": ("D", "Dm7"), "7": ("G", "G7")}
    for q in ("maj7", "m7", "7"):
        root, nm = ex[q]
        th = ", ".join(t.split()[0] for t in QUAL_THIRDS[q])
        rows.append(f"<tr><td class='l' style='white-space:nowrap'><b>{'Dominant 7' if q == '7' else q}</b></td><td class='l'>{th}</td><td>{' '.join(str(s) for s in QUAL[q])}</td><td class='l' style='white-space:nowrap'><b>{nm}</b> = {' '.join(spell(root, q))}</td></tr>")
    return "".join(rows)


def chords_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 1: spell the chords. A seventh chord has four notes stacked in thirds: root, 3rd, 5th and 7th. Start on a letter and skip a letter each time: C, E, G, B. The size of each third, major (4 semitones) '
                'or minor (3), decides which chord you get.', 10.2, 3) +
             fig(stack_body("stack page", 1500), 92, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.5"><span class="k">Three kinds of seventh chord</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Kind</th><th>Thirds, bottom to top</th><th>Semitones above the root</th><th>Example in C</th></tr>{type_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">A 3rd above is two letters up. Check each chord by counting semitones: a major 3rd is 4, a minor 3rd is 3.</p></div>'
             f'<div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">Spelling rule</span><p style="margin:0;font-size:9.4pt;line-height:1.32">Use every letter once, two letters apart: C E G B, never C E G A#. '
             f'Add a sharp or flat only where the semitone count needs one, as in Gm7 = G Bb D F.</p></div></div>'
             f'<div class="box" style="margin-top:4pt;padding:5pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 2pt;font-size:9.8pt;line-height:1.34">Spell these chords: 1. Amaj7 &nbsp; 2. Em7 &nbsp; 3. A7 &nbsp; 4. Fmaj7</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. A C# E G#. 2. E G B D. 3. A C# E G. 4. F A C E.</p></div>'
             f'<div class="box acc-b" style="margin-top:4pt;padding:4pt 9pt"><span class="k">My chords</span>'
             + blank_fl([("b", "Cmaj7 ="), ("s", "1.6in"), ("b", "Dm7 ="), ("s", "1.6in"), ("b", "G7 ="), ("s", None)])
             + blank_fl([("b", "Fmaj7 ="), ("s", "1.6in"), ("b", "Gm7 ="), ("s", "1.6in"), ("b", "C7 ="), ("s", None)])
             + blank_fl([("b", "A chord of my own (root and kind):"), ("s", "1.6in"), ("b", "Notes:"), ("s", None)]) + '</div>'
             f'<div class="box" style="margin-top:4pt;padding:4pt 9pt"><span class="k">Check my chords</span>'
             + checks(["Each chord uses four different letters, two letters apart.", "I counted the semitones above the root for each chord.",
                       "I can say which third is major and which is minor in Dm7."]) + '</div>')
    return D.page("Chords page · stacked thirds and seventh chords", "STUDENT", "Class 1", inner, n, wm, name=True, key="chords")


def prog_rows():
    rows = []
    for key in ("C", "F"):
        for num in ("ii", "V", "I"):
            r, q = chord_of(key, num)
            rows.append(f"<tr><td><b>{key}</b></td><td><b>{num}</b></td><td class='l'><b>{chord_name(key, num)}</b></td><td class='l'>{QUAL_NAME[q]}</td><td class='l'>{' '.join(chord_notes(key, num))}</td></tr>")
    return "".join(rows)


def prog_page(n, wm=False):
    inner = (CSS_CC +
             P_('Steps 1 and 2: the ii–V–I. Build a seventh chord on the 2nd, 5th and 1st notes of a major scale using only that scale’s notes: you get a m7, a dominant 7 and a maj7. '
                'Played in that order, ii, V, I, they make a progression found all over jazz and jazz-influenced lo-fi. The loop is four bars: one bar each of ii and V, then the I chord held for two bars.', 10.2, 3) +
             fig(prog_body("prog page", 1500), 100, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.4"><span class="k">The chords, spelled out (major scales: C D E F G A B and F G A Bb C D E)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Key</th><th>Numeral</th><th>Chord</th><th>Kind</th><th>Notes</th></tr>{prog_rows()}</table></div>'
             f'<div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">Why does the V lead home?</span><p style="margin:0;font-size:9.4pt;line-height:1.32">The 3rd and 7th of a dominant 7 chord are a tritone, 6 semitones apart: B and F in G7. '
             f'That tension wants to settle, and F falls a half step to E, the 3rd of Cmaj7, as the chord moves home to I.</p></div></div>'
             f'<div class="box" style="margin-top:4pt;padding:5pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 2pt;font-size:9.8pt;line-height:1.34">1. Spell Am7. 2. Spell D7. 3. Spell Gmaj7. 4. In the key of G (G A B C D E F#), which chords make the ii–V–I?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. A C E G. 2. D F# A C. 3. G B D F#. 4. Am7, D7 and Gmaj7.</p></div>'
             f'<div class="box acc-b" style="margin-top:4pt;padding:4pt 9pt"><span class="k">My progression</span>'
             + blank_fl([("b", "My key:"), ("s", "0.6in"), ("b", "ii:"), ("s", "1.0in"), ("b", "V:"), ("s", "1.0in"), ("b", "I:"), ("s", "1.0in"), ("b", "Tempo:"), ("s", "0.6in"), ("b", "BPM")])
             + blank_fl([("b", "Bar 1:"), ("s", "1.0in"), ("b", "Bar 2:"), ("s", "1.0in"), ("b", "Bars 3–4:"), ("s", None)]) + '</div>'
             f'<div class="box" style="margin-top:4pt;padding:4pt 9pt"><span class="k">Check my progression</span>'
             + checks(["My Chord Track shows Dm7, G7, then Cmaj7 for two bars, and the loop repeats.", "I can name the two notes that Dm7 and G7 share (D and F).",
                       "I played the loop and I can tell which chord is the V."]) + '</div>')
    return D.page("Progression page · the ii–V–I in two keys", "STUDENT", "Class 1", inner, n, wm, name=True, key="prog")


def move_rows():
    rows = []
    for key in ("C", "F"):
        for a, b in (("ii", "V"), ("V", "I")):
            va, vb = VOICE[key][a], VOICE[key][b]
            stay = [midi_name(x, key, a) for x, y in zip(va, vb) if x == y]
            mv = [(midi_name(x, key, a), midi_name(y, key, b), x - y) for x, y in zip(va, vb) if x != y]
            mvt = ", ".join(f"{p} falls to {q} ({d})" for p, q, d in mv)
            rows.append(f"<tr><td><b>{key}</b></td><td class='l'><b>{chord_name(key, a)} to {chord_name(key, b)}</b></td><td class='l'>{' '.join(stay)}</td><td class='l'>{mvt}</td>"
                        f"<td>{sum(abs(x - y) for x, y in zip(va, vb))}</td></tr>")
    return "".join(rows)


def voicing_rows():
    rows = []
    for key in ("C", "F"):
        for num in ("ii", "V", "I"):
            v = VOICE[key][num]
            rows.append(f"<tr><td><b>{key}</b></td><td class='l'><b>{chord_name(key, num)}</b></td><td class='l'>{' '.join(midi_name(m, key, num) for m in v)}</td>"
                        f"<td class='l'>{' '.join(str(m) for m in v)}</td><td class='l'>{midi_name(BASS[key][num], key, num)} {BASS[key][num]}</td></tr>")
    return "".join(rows)


def voicing_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 3: voice the chords. A voicing is how a chord’s notes are placed. These voicings sit close together, so from chord to chord only two notes move and two stay. '
                'Each column is a beat and each row a pitch with its MIDI number; blue is the root, black the 7th, white the 3rd and 5th. Logic’s Piano Roll labels MIDI 60 as C3. The charts are original to this kit.', 9.8, 2) +
             f'<span class="k" style="margin-top:1pt">Key of C</span>' + fig(roll_body("roll c", "C", 1500), 92, 1) +
             f'<span class="k" style="margin-top:1pt">Key of F</span>' + fig(roll_body("roll f", "F", 1500), 92, 2) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.1"><span class="k">The notes to enter (bass: low root, bar by bar)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Key</th><th>Chord</th><th>Voicing</th><th>MIDI, low to high</th><th>Bass</th></tr>{voicing_rows()}</table></div>'
             f'<div style="flex:1.3"><span class="k">What moves (semitones in brackets)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Key</th><th>Change</th><th>Stay</th><th>Move</th><th>Total</th></tr>{move_rows()}</table></div></div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:4pt"><div class="box" style="padding:4pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 1pt;font-size:9.4pt;line-height:1.3">1. How far does A fall to reach G in Dm7 to G7? '
             f'2. Which notes stay when C7 changes to Fmaj7? 3. What are the top notes of the loop in C?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 2 semitones (69 to 67). 2. C and E. 3. C, B, B (72, 71, 71).</p></div>'
             f'<div class="box acc-b" style="padding:4pt 9pt"><span class="k">Check my voicings</span>'
             + checks(["My notes sit where the chart puts them.", "Each chord is four notes, with the bass underneath.", "I played the loop and I can say which notes stay."], 9.2, 1) + '</div></div>')
    return D.page("Voicing page · the notes, key of C and key of F", "STUDENT", "Class 2", inner, n, wm, name=True, key="voicing")


def sound_page(n, wm=False):
    moves = [("Swing", "Pushes the off-beat eighths later", "Region parameters (Quantize, Q-Swing) or the Drummer’s Swing control, if your version has them; start near 60 percent."),
             ("Soft drums", "Keeps the groove behind the chords", "A quiet Drummer style or the Step Sequencer; lower the velocity and the level."),
             ("Low-pass filter", "Cuts the highs so the sound is soft", "An EQ or filter that cuts the highs, or a synth’s cutoff; start near 4,000 Hz."),
             ("Tape wobble", "Adds a slow, gentle pitch drift", "A tape or saturation effect and a slow chorus, a small amount, if your version has them."),
             ("Noise layer", "Adds a worn, dusty bed", "A synth set to noise, or a sampler with a noise sound you made; very quiet."),
             ("Bit effect", "Roughens the edges a little", "A Bitcrusher or similar effect, if your version has one; a touch only.")]
    mrows = "".join(f"<tr><td class='l'><b>{a}</b></td><td class='l'>{b}</td><td class='l'>{c}</td></tr>" for a, b, c in moves)
    inner = (CSS_CC +
             P_('Steps 4 and 5: lean back and add the texture. Straight eighths split a beat in half. A lo-fi swing gives the first eighth of a pair about 60 percent of the beat and the second 40, so the off-beat arrives late. '
                'Then soft drums, a filter and a little texture make it sound worn.', 9.8, 2) +
             fig(swing_body("swing page", 1500), 92, 2) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:4pt 9pt;flex:1.15"><span class="k">The formulas</span>'
             f'<p style="margin:0 0 1pt;font-size:9.2pt"><b>Beat</b> = 60 ÷ BPM s · <b>Long eighth</b> = beat × swing ÷ 100 · <b>Short eighth</b> = beat × (100 − swing) ÷ 100 · <b>Later than straight</b> = beat × (swing − 50) ÷ 100</p>'
             f'<p style="margin:0;font-size:9.2pt"><b>At 75 BPM and 60 percent:</b> a beat is 0.8 s, the long eighth 0.48 s, the short eighth 0.32 s and the off-beat 0.08 s later than straight.</p></div>'
             f'<div style="flex:1"><span class="k">Swing at 75 BPM (shaded: this project)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Swing %</th><th>Long (s)</th><th>Short (s)</th><th>Later (s)</th></tr>{swing_rows()}</table></div></div>'
             f'<span class="k" style="margin-top:3pt">One bar of the soft drum groove (8 steps, the “&amp;” steps are swung)</span>' + fig(drum_body("drum page", 1500), 78, 2) +
             f'<span class="k">The lo-fi moves, by effect</span>'
             f'<table class="t cc" style="margin-top:1pt;font-size:9pt"><tr><th style="width:15%">Move</th><th style="width:27%">What it does</th><th>How to try it in Logic</th></tr>{mrows}</table>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:3pt"><div class="box" style="padding:3pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 1pt;font-size:9.2pt;line-height:1.28">'
             f'1. Long eighth at 80 BPM and 60 percent? 2. Short eighth at 75 BPM and 70 percent? 3. Later than straight at 75 BPM and 55 percent?</p>'
             f'<p class="small" style="margin:0;font-size:8.4pt">Answers: 1. 0.45 s (0.75 × 0.6). 2. 0.24 s (0.8 × 0.3). 3. 0.04 s (0.8 × 0.05).</p></div>'
             f'<div class="box acc-b" style="padding:3pt 9pt"><span class="k">Check my sound</span>'
             + checks(["I can hear the swing with the drums muted.", "The filter makes the piano soft, not muffled.", "The noise is quiet enough to notice only when it stops."], 9.0, 1) + '</div></div>')
    return D.page("Sound page · swing, drums and the lo-fi moves", "STUDENT", "Class 2", inner, n, wm, name=True, key="sound")


def section_rows():
    rows = []
    what = ["E-piano and noise only, in C", "E-piano, noise, bass, drums, in C", "E-piano, noise, bass, drums, in F", "E-piano and noise, in F; fade 23–24"]
    for (nm, a, b, k), w in zip(SECTIONS, what):
        s0, s1 = bar_range_s(a, b)
        rows.append(f"<tr><td class='l'><b>{nm.split(' · ')[0].title()}</b></td><td>{a}–{b}</td><td>{k}</td><td>{fmt(s0)} to {fmt(s1)}</td><td class='l'>{w}</td></tr>")
    return "".join(rows)


def form_page(n, wm=False):
    mine = "".join("<tr><td style='height:14pt'></td><td></td><td></td><td></td></tr>" for _ in range(4))
    inner = (CSS_CC +
             P_(f'Step 6: arrange, write and bounce. At {BPM} BPM a bar lasts 240 ÷ 75 = 3.2 seconds, an 8-bar chorus lasts 25.6 seconds and the whole piece, 24 bars, lasts 76.8 seconds. '
                f'The e-piano and noise play throughout; the bass and drums play only in the choruses (bars 5–20); the master fades out over bars 23–24.', 10.2, 3) +
             f'<div style="margin:0 auto 3pt;width:94%">{D.body_svg(map_body(1600, "map page"))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.45"><span class="k">Where each section starts and ends</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Section</th><th>Bars</th><th>Key</th><th>Seconds</th><th>What plays</th></tr>{section_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Start of bar b = (b − 1) × 240 ÷ 75 s. Bar 5 starts at 12.8 s, bar 13 at 38.4 s, bar 21 at 64 s and bar 23 at 70.4 s.</p></div>'
             f'<div style="flex:1"><span class="k">Timing at five tempos (seconds)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>BPM</th><th>Beat</th><th>Bar</th><th>8 bars</th><th>24 bars</th></tr>{tempo_rows()}</table></div></div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:4pt"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">Automation plan</span><ul style="margin:0">'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:1pt">Press A to show automation and choose Volume on the master or the Stereo Out.</li>'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:1pt">Draw the fade-out over bars 23–24, from 70.4 s to 76.8 s.</li>'
             f'<li style="font-size:9.4pt;line-height:1.3;margin-bottom:0">Add one more move, such as opening the filter a little for chorus 2.</li></ul></div>'
             f'<div class="box" style="padding:4pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 1pt;font-size:9.4pt;line-height:1.3">1. How long is a bar at 80 BPM? 2. How long is the piece at 72 BPM? 3. Where does chorus 2 start at 75 BPM?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 3 s (240 ÷ 80). 2. 80 s (24 × 3.333). 3. 38.4 s (12 bars × 3.2).</p></div></div>'
             f'<span class="k" style="margin-top:4pt">My form (my tempo: ________ BPM, 24 bars: ________ s)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:22%">Section</th><th>Bars</th><th>What plays</th><th>Starts at (s)</th></tr>{mine}</table>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">Mix</span>'
             + checks(["I can hear the chords, the bass and the drums, and the drums are the quietest.", "The master’s peaks stay below 0 dBFS.", "The fade-out starts at bar 23."], 9.6) + '</div>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Bounce</span>'
             + checks(["The bounce runs bars 1–24, about 76.8 seconds at 75 BPM.", "MP3 or WAV bounced, and the .logicx zipped.", f"Both files named {FILE_NAME}."], 9.6) + '</div></div>')
    return D.page("Form page · intro, two choruses and an outro", "STUDENT", "Class 3", inner, n, wm, name=True, key="form")


STARTERS = ["This one is for ___, because ___.", "I wrote this for ___, who always ___.", "For my class: ___.", "Thank you, ___, for ___.", "When you hear this, I hope you think of ___."]


def card_page(n, wm=False):
    st = "".join(f"<li style='font-size:10.4pt;line-height:1.36;margin-bottom:2pt'>{s}</li>" for s in STARTERS)
    card = ('<div style="border:2.4pt solid #000;border-radius:14pt;padding:8pt 14pt 10pt;margin:3pt 0 5pt;background:#fff">'
            '<div style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:1.6pt solid #000;padding-bottom:3pt">'
            '<span style="font-family:Oswald;font-weight:700;font-size:15pt;letter-spacing:.06em">SIDE A</span>'
            '<span style="font-family:Oswald;font-weight:500;font-size:11pt;letter-spacing:.14em;text-transform:uppercase">Lo-Fi Love Song</span></div>'
            + blank_fl([("b", "For:"), ("s", None)]) + blank_fl([("b", "From:"), ("s", None)]) +
            '<div class="fl" style="margin:12pt 0 0"><span></span></div><div class="fl" style="margin:12pt 0 0"><span></span></div><div class="fl" style="margin:12pt 0 0"><span></span></div><div class="fl" style="margin:12pt 0 0"><span></span></div>'
            '<div style="margin-top:10pt;border-top:1.6pt solid #000;padding-top:3pt;font-family:Oswald;font-weight:500;font-size:9.6pt;letter-spacing:.12em;text-transform:uppercase;display:flex;justify-content:space-between">'
            '<span>Key of C, then F</span><span>75 BPM</span><span>24 bars · 76.8 s</span></div></div>')
    inner = (CSS_CC +
             P_('Step 6, part 2: write your dedication. A love song is a song for someone. Choose a person you care about, such as a friend, a family member, a teacher, a teammate or your whole class, and write one to three sentences for them on the card below.', 10.2, 3) +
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
             f'Think about the mood you built: slow, warm and a little worn. Which word on your card matches it? You can also name your bounce after the person or the sentence.</p></div>'
             f'<div class="box acc-b" style="padding:4pt 9pt"><span class="k">Check my card</span>'
             + checks(["It has one to three sentences.", "It is kind and says one specific thing.", "It uses no last names or private details."], 9.4, 1) + '</div></div>')
    return D.page("Dedication card · a few sentences for someone you care about", "STUDENT", "Class 3", inner, n, wm, name=True, key="card")


# ================================================================ worked example (1 page)
def example_page(n, wm=False):
    qs = " ".join(f"{i + 1}. {q}" for i, q in enumerate(EX_QUESTIONS))
    rows = [("Tempo and form", "75 BPM, 4/4; a bar is 3.2 s; 4 + 8 + 8 + 4 bars = 24 bars = 76.8 s"), ("Chords", "Intro and chorus 1 in C: Dm7 (D F A C), G7 (G B D F), Cmaj7 (C E G B); chorus 2 and outro in F: Gm7, C7, Fmaj7"),
            ("Voicings", "From the chart: Dm7 62 65 69 72, G7 62 65 67 71, Cmaj7 60 64 67 71; D and F stay, A falls to G, C falls to B"),
            ("Bass and drums", "Roots 38, 43, 36 in C and 43, 36, 41 in F; soft hi-hat, snare on 2 and 4, kick on 1, 2& and 3&"),
            ("Swing", "60 percent at 75 BPM: long eighth 0.48 s, short 0.32 s, off-beat 0.08 s late"),
            ("Lo-fi moves", "Low-pass filter near 4,000 Hz, a tape-style effect, a slow chorus and very quiet noise"),
            ("Automation", "Master fade-out over bars 23–24, 70.4 s to 76.8 s")]
    srows = "".join(f"<tr><td class='l'><b>{a}</b></td><td class='l'>{b}</td></tr>" for a, b in rows)
    inner = (CSS_CC +
             f'<p style="margin:0 0 5pt;font-size:10.4pt">An <b>invented plan on paper</b>: a student’s plan for a lo-fi piece at {BPM} BPM and the card they wrote. No audio is included. Student projects will differ.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box"><span class="k">1 · A weak plan</span><p style="margin:0;font-size:10.4pt">{EX_WEAK}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.4pt">It has no key, tempo, chords or lo-fi moves, and it copies a tune someone else made.</p></div>'
             f'<div class="box acc-b"><span class="k">2 · A clear plan</span><p style="margin:0;font-size:8.8pt;line-height:1.3">{EX_STRONG}</p></div></div>'
             f'{D.H2("3 · The settings and the parts")}'
             f'<table class="t cc" style="font-size:9.4pt"><tr><th style="width:22%">Part</th><th>The model’s choice</th></tr>{srows}</table>'
             f'{D.H2("4 · The student’s dedication card (invented)")}'
             f'<div style="border:2pt solid #000;border-radius:12pt;padding:8pt 14pt;margin:2pt 0 4pt"><p style="margin:0;font-size:11pt;line-height:1.4;font-family:\'Source Sans 3\';font-style:italic">{EX_CARD}</p></div>'
             f'<p style="margin:0;font-size:9.4pt;line-height:1.32">The card has three sentences, uses no last name, names a real moment (the walks home) and matches the mood of the music: slow and warm. The student keeps it private unless they choose to share it.</p>'
             f'<p style="margin:4pt 0 0;font-size:9.4pt;line-height:1.32"><b>5 · Feedback questions (invented):</b> {qs}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.4pt;line-height:1.32"><b>6 · Why these choices:</b> in this plan, {EX_NOTE}. The intro runs 0 to 12.8 s, chorus 1 12.8 to 38.4 s, chorus 2 38.4 to 64 s and the outro 64 to 76.8 s.</p>')
    return D.page("Worked example · the plan, the card and the timings", "EXAMPLE", "Teacher", inner, n, wm, ak=True, key="example")


PAGES = {"howto": howto_page, "overview": overview_page, "setup": setup_page, "example": example_page,
         "chords": chords_page, "prog": prog_page, "voicing": voicing_page, "sound": sound_page, "form": form_page, "card": card_page}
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
BADGE = {"chords": "Class 1", "prog": "Class 1", "voicing": "Class 2", "sound": "Class 2", "form": "Class 3", "card": "Class 3", "present": f"Classes {CLASSES - 1}–{CLASSES}"}
EXPECT_STEP = {"chords": {1}, "prog": {1, 2}, "voicing": {3}, "sound": {4, 5}, "form": {6}, "card": {6}}
# hand-typed expectations, worked out on paper before the code
# BPM: beat, bar, 8-bar chorus, 24 bars (seconds)
WANT_TEMPO = {70: ("0.857", "3.429", "27.429", "82.286"), 72: ("0.833", "3.333", "26.667", "80.000"), 75: ("0.800", "3.200", "25.600", "76.800"),
              78: ("0.769", "3.077", "24.615", "73.846"), 80: ("0.750", "3.000", "24.000", "72.000")}
# swing percent at 75 BPM: long, short, later than straight (seconds)
WANT_SWING = {50: ("0.400", "0.400", "0.000"), 55: ("0.440", "0.360", "0.040"), 60: ("0.480", "0.320", "0.080"), 65: ("0.520", "0.280", "0.120"), 70: ("0.560", "0.240", "0.160")}
WANT_CHORDS = {("C", "ii"): ("Dm7", "D F A C"), ("C", "V"): ("G7", "G B D F"), ("C", "I"): ("Cmaj7", "C E G B"),
               ("F", "ii"): ("Gm7", "G Bb D F"), ("F", "V"): ("C7", "C E G Bb"), ("F", "I"): ("Fmaj7", "F A C E")}
WANT_EXTRA = {("A", "maj7"): "A C# E G#", ("E", "m7"): "E G B D", ("A", "7"): "A C# E G", ("A", "m7"): "A C E G", ("D", "7"): "D F# A C", ("G", "maj7"): "G B D F#",
              ("B", "7"): "B D# F# A", ("Eb", "maj7"): "Eb G Bb D", ("Bb", "m7"): "Bb Db F Ab"}
WANT_MAJOR = {"C": "C D E F G A B", "F": "F G A Bb C D E"}
WANT_MIDI = {("C", "ii"): [62, 65, 69, 72], ("C", "V"): [62, 65, 67, 71], ("C", "I"): [60, 64, 67, 71],
             ("F", "ii"): [55, 58, 62, 65], ("F", "V"): [55, 58, 60, 64], ("F", "I"): [53, 57, 60, 64]}
WANT_SECTION_START = {"INTRO": "0", "CHORUS 1": "12.8", "CHORUS 2": "38.4", "OUTRO": "64"}
NEGATIONS = ("not", "no ", "never", "nor ", "n’t", "without", "none")


def svg_count(svg, cls):
    return len(re.findall(rf'class="{cls}"', svg))


def verify_content():
    errs = []
    counts = dict(goals=(GOALS, 4), vocab=(VOCAB, 8), reqs=(REQS, 7), steps=(STEPS, 7), tips=(TIPS, 4), check=(CHECK, 6),
                  rubric=(RUBRIC, 5), struggles=(STRUGGLES, 4), resources=(RESOURCES, 5), slides=(SLIDES, 20), plan=(PLAN, 23),
                  logic=(LOGIC_REF, 9), sections=(SECTIONS, 4), steps_names=(STEP_NAMES, 7), starters=(STARTERS, 5))
    for nm, (lst, nexp) in counts.items():
        if len(lst) != nexp:
            errs.append(f"{nm}: {len(lst)} items, expected {nexp}")
    if RUBRIC_TOTAL != 25 or LEVELS != [1, 2, 3, 4, 5] or len(RUBRIC_SHORT) != 5 or len(RUBRIC) * max(LEVELS) != RUBRIC_TOTAL:
        errs.append("rubric is /25, levels 1-5")
    if FILE_NAME not in CHECK[2]:
        errs.append("file name format must be on the checklist")
    # ---- the chords: spelled by stacked letters, against hand-typed spellings and an independent semitone count
    for (key, num), (nm, notes) in WANT_CHORDS.items():
        if chord_name(key, num) != nm or " ".join(chord_notes(key, num)) != notes:
            errs.append(f"chord {num} in {key}: {chord_name(key, num)} {' '.join(chord_notes(key, num))}, expected {nm} {notes}")
    for (root, q), want in WANT_EXTRA.items():
        if " ".join(spell(root, q)) != want:
            errs.append(f"spelling of {root}{q}: {' '.join(spell(root, q))}, expected {want}")
    for q, semis in QUAL.items():
        thirds = [THIRD_SEMIS[t] for t in QUAL_THIRDS[q]]
        if [sum(thirds[:i]) for i in range(4)] != list(semis):
            errs.append(f"stacked thirds of {q} do not add up to {semis}")
    for key, num in WANT_CHORDS:
        r, q = chord_of(key, num)
        names = chord_notes(key, num)
        pcs = [pc_of(x) for x in names]
        if [(p - pcs[0]) % 12 for p in pcs] != list(QUAL[q]):
            errs.append(f"{chord_name(key, num)}: semitones above the root are not {QUAL[q]}")
        if [x[0] for x in names] != [LETTERS[(LETTERS.index(r[0]) + 2 * k) % 7] for k in range(4)] or len({x[0] for x in names}) != 4:
            errs.append(f"{chord_name(key, num)}: the letters must be every second letter, each once")
        if not all(x in SCALE[key] for x in names):
            errs.append(f"{chord_name(key, num)}: every note must be in the major scale of {key}")
    for key, want in WANT_MAJOR.items():
        if " ".join(SCALE[key]) != want:
            errs.append(f"major scale of {key}")
        r = SCALE[key][0]
        if [(pc_of(x) - pc_of(r)) % 12 for x in SCALE[key]] != [0, 2, 4, 5, 7, 9, 11]:
            errs.append(f"scale {key} is not a major scale")
        deg = {"ii": 1, "V": 4, "I": 0}
        for num, d in deg.items():
            if chord_of(key, num)[0] != SCALE[key][d]:
                errs.append(f"{num} in {key} must be built on scale degree {d + 1}")
    # ---- the voicings
    for (key, num), want in WANT_MIDI.items():
        v = VOICE[key][num]
        if v != want:
            errs.append(f"voicing {chord_name(key, num)}: {v}, hand-typed {want}")
        if v != sorted(set(v)) or sorted({m % 12 for m in v}) != sorted({pc_of(x) for x in chord_notes(key, num)}):
            errs.append(f"voicing {chord_name(key, num)}: four different notes, one of each chord tone")
        lo, hi = ROLL_RANGE[key]
        if min(v) < lo or max(v) > hi:
            errs.append(f"voicing {chord_name(key, num)} is outside the chart rows")
        b = BASS[key][num]
        if b % 12 != pc_of(chord_of(key, num)[0]) or b >= min(v):
            errs.append(f"bass of {chord_name(key, num)} must be its root, below the voicing")
        if num == "V":
            names = {role_of(m, key, num): m for m in v}
            if abs(names[1] - names[3]) != 6:
                errs.append(f"{chord_name(key, num)}: the 3rd and 7th must be a tritone (6 semitones)")
    for num in ("ii", "V", "I"):
        if [m - 7 for m in VOICE["C"][num]] != VOICE["F"][num]:
            errs.append(f"the key of F voicing of {num} is the key of C voicing seven semitones lower")
    for key in ("C", "F"):
        for a, b in (("ii", "V"), ("V", "I")):
            va, vb = VOICE[key][a], VOICE[key][b]
            if sum(abs(x - y) for x, y in zip(va, vb)) != 3 or sum(1 for x, y in zip(va, vb) if x == y) != 2 or any(x < y for x, y in zip(va, vb)):
                errs.append(f"voice leading {key} {a} to {b}: two notes stay, two fall, 3 semitones in all")
        if VOICE[key]["ii"][:2] != VOICE[key]["V"][:2] or VOICE[key]["V"][2:] != VOICE[key]["I"][2:]:
            errs.append(f"voice leading {key}: the lower pair stays from ii to V, the upper pair stays from V to I")
    if [VOICE["C"][n][3] for n in ("ii", "V", "I")] != [72, 71, 71]:
        errs.append("top notes of the loop in C: 72, 71, 71")
    if [(n, VOICE["C"][n]) for n in ("ii",)][0][1][0] != 62:
        errs.append("bass/voicing sanity")
    if LOOP != ["ii", "V", "I", "I"] or sum(nb for _, _, nb in LOOP_SEGS) != 4:
        errs.append("the loop is ii, V, I, I (four bars)")
    # ---- the timing and the swing tables: exact fractions, an independent float method, and hand-typed values
    for bpm in TEMPOS:
        beat = 60 / bpm
        got = (dec(spb(bpm), 3), dec(bar_len(bpm), 3), dec(chorus_len(bpm), 3), dec(piece_len(bpm), 3))
        flo = (dec(beat, 3), dec(240 / bpm, 3), dec(1920 / bpm, 3), dec(5760 / bpm, 3))
        if got != WANT_TEMPO[bpm] or flo != WANT_TEMPO[bpm]:
            errs.append(f"timing at {bpm} BPM: {got}, hand-typed {WANT_TEMPO[bpm]}")
        if abs(float(piece_len(bpm)) - 24 * 4 * beat) > 1e-9:
            errs.append(f"timing at {bpm} BPM: the float check disagrees")
    for pct, want in WANT_SWING.items():
        got = tuple(dec(f(BPM, pct), 3) for f in (long_s, short_s, late_s))
        if got != want:
            errs.append(f"swing {pct} at {BPM} BPM: {got}, hand-typed {want}")
        if long_s(BPM, pct) + short_s(BPM, pct) != spb(BPM) or long_s(BPM, pct) - spb(BPM) / 2 != late_s(BPM, pct):
            errs.append(f"swing {pct}: long + short = a beat, and lateness = long - straight")
    if (piece_len(BPM), chorus_len(BPM), bar_len(BPM)) != (F(384, 5), F(128, 5), F(16, 5)) or fmt(piece_len(BPM)) != "76.8":
        errs.append("at 75 BPM a bar is 3.2 s, an 8-bar chorus 25.6 s and 24 bars 76.8 s")
    if dec(long_s(80, 60), 2) != "0.45" or dec(short_s(75, 70), 2) != "0.24" or dec(late_s(75, 55), 2) != "0.04" or dec(bar_len(80), 1) != "3.0" or dec(piece_len(72), 1) != "80.0" or dec(bar_start(13), 1) != "38.4":
        errs.append("the 'Try it' answers on the sound and form pages")
    # ---- the form
    if [(a, b) for _, a, b, _ in SECTIONS] != [(1, 4), (5, 12), (13, 20), (21, 24)] or TOTAL_BARS != 24:
        errs.append("form: 4 + 8 + 8 + 4 bars")
    for nm, a, b, k in SECTIONS:
        want = WANT_SECTION_START[nm.split(" · ")[0]]
        if fmt(bar_start(a)) != want:
            errs.append(f"section {nm} starts at {fmt(bar_start(a))} s, hand-typed {want}")
    if [bar_key(b) for b in (1, 12, 13, 24)] != ["C", "C", "F", "F"] or fmt(bar_start(FADE_FROM)) != "70.4" or fmt(bar_range_s(21, 24)[1]) != "76.8":
        errs.append("keys by bar and the fade from 70.4 s to 76.8 s")
    # ---- the form map: drawn lane blocks re-derived from the section table and compared with the SVG
    _mb = map_body(1600, "chk")
    _svg = _mb[0] if isinstance(_mb, tuple) else _mb
    _lane_y0, _step = 70, 54
    for r, cls in ((1, "keys"), (2, "bass"), (3, "drums"), (4, "noise")):
        want = []
        words = {"keys": ("e-piano",), "bass": ("bass",), "drums": ("drums",), "noise": ("noise",)}[cls]
        for i, (nm_, a_, b_, k_) in enumerate(SECTIONS):
            txt = section_rows().split("</tr>")[i].lower()
            if any(w_ in txt for w_ in words):
                want.append((a_, b_))
        got = []
        for m_ in re.finditer(r'<rect class="%s" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"' % cls, _svg):
            x_, y_, w_ = (float(g) for g in m_.groups())
            if abs(y_ - (_lane_y0 + r * _step + 6)) > .5:
                errs.append(f"map: {cls} block drawn at y={y_}, lane {r} wants {_lane_y0 + r * _step + 6}")
            bwd = (1600 - 230 - 12) / TOTAL_BARS
            got.append((round((x_ - 2 - 230) / bwd) + 1, round((x_ - 2 - 230 + w_ + 4) / bwd)))
        if got != want:
            errs.append(f"map: lane {cls} draws bars {got}, section table says {want}")
    if len(re.findall(r'class="level"', _svg)) != 1 or not re.search(r'class="level" points="[\d.]+,(\d+\.?\d*) [\d.]+,\1 ', _svg):
        errs.append("map: master level must be full then fall over bars 23-24")
    # ---- the drums
    if [len(v) for v in DRUMS.values()] != [8, 2, 3] or DRUMS["SNARE"] != [2, 6] or DRUMS["KICK"] != [0, 3, 5] or len(COUNTS) != 8:
        errs.append("drum groove: 8 hi-hat steps, snare on beats 2 and 4, kick on 1, 2& and 3&")
    if set(DRUMS["SNARE"]) & set(DRUMS["KICK"]):
        errs.append("kick and snare never share a step")
    # ---- drawings recounted from the data
    ssvg = D.body_svg(stack_body("recount stack"))
    if svg_count(ssvg, "tone") != 12 or re.findall(r'class="towername">(\w+)<', ssvg) != ["Cmaj7", "Dm7", "G7"]:
        errs.append("stacked-thirds drawing: three towers of four notes")
    if re.findall(r'class="towernote">(\w+)<', ssvg) != [x for nm in ("Cmaj7", "Dm7", "G7") for x in reversed(WANT_CHORDS[next(k for k, v in WANT_CHORDS.items() if v[0] == nm)][1].split())]:
        errs.append("stacked-thirds drawing: the notes of every tower, top to bottom")
    psvg = D.body_svg(prog_body("recount prog"))
    if svg_count(psvg, "bar") != 8 or re.findall(r'class="chordname">(\w+)<', psvg) != ["Dm7", "G7", "Cmaj7", "Gm7", "C7", "Fmaj7"]:
        errs.append("progression drawing: 8 bars and the six chords")
    for key in ("C", "F"):
        rsvg = D.body_svg(roll_body("recount roll", key))
        if svg_count(rsvg, "pn") != 12 or svg_count(rsvg, "band") != 3:
            errs.append(f"piano-roll chart {key}: 12 notes and 3 chord bands")
        want_l = [midi_name(m, key, seg_of_beat(s)) for s, d, m in voicing_notes(key)]
        if re.findall(r'class="pnl">(\w+)<', rsvg) != want_l:
            errs.append(f"piano-roll chart {key}: every note labelled with its letter name")
        if re.findall(r'class="chordname">(\w+)<', rsvg) != [chord_name(key, x) for x in ("ii", "V", "I")]:
            errs.append(f"piano-roll chart {key}: the chord of every bar")
    wsvg = D.body_svg(swing_body("recount swing"))
    if (svg_count(wsvg, "straight"), svg_count(wsvg, "long"), svg_count(wsvg, "short")) != (8, 8, 8):
        errs.append("swing drawing: 8 straight, 8 long and 8 short notes")
    dsvg = D.body_svg(drum_body("recount drums"))
    if svg_count(dsvg, "hit") != 13:
        errs.append("drum drawing: 13 hits")
    msvg = D.body_svg(map_body(1600, "recount"))
    for cls, want in (("chorus", 4), ("cbar", 24), ("keys", 4), ("bass", 2), ("drums", 2), ("noise", 4), ("level", 1)):
        if svg_count(msvg, cls) != want:
            errs.append(f"form map: {svg_count(msvg, cls)} '{cls}' shapes, expected {want}")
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
    for nm, txt in (("TITLE", TITLE), ("LISTING_TITLE", LISTING_TITLE)):
        if re.search(r"black history|february|valentine|winter|mlk|christmas|love", txt, re.I) and nm == "LISTING_TITLE":
            errs.append(f"{nm} must not carry a seasonal word")
    if not LISTING_TITLE.startswith("Logic Pro") or len(LISTING_TITLE) > 80 or "Logic Pro" not in LISTING_TITLE[:30]:
        errs.append("LISTING_TITLE: 'Logic Pro' in the first 30 characters, 80 characters at most")
    return errs


COUNT_WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "eight": 8, "twelve": 12}


def count_claim_errors(texts):
    """Every stated number of bars or choruses equals the data."""
    errs = []
    allowed_bars = {1, 2, 3, 4, 5, 6, 8, 12, 16, 20, 23, 24}
    for label, t in texts:
        for m in re.finditer(r"(?<![\d.–])\b(\d+) bars\b", t):
            if int(m.group(1)) not in allowed_bars:
                errs.append(f"{label}: '{m.group(0)}' is not a bar count from the plan")
        for m in re.finditer(r"\b(\d+) choruses\b", t):
            if int(m.group(1)) != 2:
                errs.append(f"{label}: '{m.group(0)}' but the piece has 2 choruses")
    return errs


def verify_outputs(flat, stext, notes):
    errs = []
    alldeck = " ".join(stext + notes)
    txt = " ".join(flat)
    if "No audio" not in notes[0]:
        errs.append("deck slide 1 notes must say 'No audio'")
    for need in ("No audio, recordings, lyrics, notation, presets", "invented plan on paper", "seventh chord", "stacked thirds", "Dm7", "G7", "Cmaj7", "Gm7", "C7", "Fmaj7", "ii–V–I", "Piano Roll", "Chord Track",
                 "75 BPM", "76.8 seconds", "24 bars", "if your version", "Valentine", "dedication", "swing", "low-pass", "Bitcrusher", "Quantize", "Q-Swing", "Drummer", "Bass Player",
                 "Keyboard Player", "automation", "tritone", "voice leading"):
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
    # ---- the chords page
    rc = raw("chords")
    for q, root in (("maj7", "C"), ("m7", "D"), ("7", "G")):
        s = f"{sym(root, q)} = {' '.join(spell(root, q))}"
        if s not in rc:
            errs.append(f"chords page: '{s}' is not printed")
    for q in QUAL:
        if " ".join(str(x) for x in QUAL[q]) not in rc:
            errs.append(f"chords page: semitones of {q} are not printed")
    need_all(rc, "chords page", ("Step 1: spell the chords", "Answers: 1. A C# E G#. 2. E G B D. 3. A C# E G. 4. F A C E.", "Spelling rule", "My chords", "Check my chords", "major 3rd", "minor 3rd"))
    # ---- the progression page
    rp = raw("prog")
    for (key, num), (nm, notes_) in WANT_CHORDS.items():
        if f"{nm} {notes_}" not in rp and notes_ not in rp:
            errs.append(f"progression page: chord {nm} {notes_} is not printed")
    need_all(rp, "progression page", ("Steps 1 and 2: the ii–V–I", "tritone", "Answers: 1. A C E G. 2. D F# A C. 3. G B D F#. 4. Am7, D7 and Gmaj7.", "KEY OF", "BAR 4", "(hold)", "My progression", "Check my progression"))
    # ---- the voicing page prints every voicing, bass note and movement
    rv = raw("voicing")
    for (key, num), want in WANT_MIDI.items():
        if " ".join(str(m) for m in want) not in rv:
            errs.append(f"voicing page: MIDI notes of {chord_name(key, num)} are not printed")
    need_all(rv, "voicing page", ("Step 3: voice the chords", "Key of C", "Key of F", "MIDI 60 as C3", "A falls to G (2), C falls to B (1)", "D falls to C (2), F falls to E (1)", "G falls to F (2), Bb falls to A (1)",
                                  "Answers: 1. 2 semitones (69 to 67). 2. C and E. 3. C, B, B (72, 71, 71).", "Check my voicings"))
    # ---- the sound page prints every number
    rs = raw("sound")
    for pct in SWINGS:
        row = f"{pct} " + " ".join(WANT_SWING[pct])
        if row not in rs:
            errs.append(f"sound page: swing row '{row}' is not printed")
    need_all(rs, "sound page", ("Steps 4 and 5: lean back and add the texture", "Beat = 60 ÷ BPM s", "Long eighth = beat × swing ÷ 100", "Short eighth = beat × (100 − swing) ÷ 100", "Later than straight = beat × (swing − 50) ÷ 100",
                                "the long eighth 0.48 s, the short eighth 0.32 s and the off-beat 0.08 s later", "Answers: 1. 0.45 s (0.75 × 0.6). 2. 0.24 s (0.8 × 0.3). 3. 0.04 s (0.8 × 0.05).",
                                "STRAIGHT", "LO-FI SWING", "TRIPLET SHUFFLE", "HI-HAT", "SNARE", "KICK", "Low-pass filter", "Tape wobble", "Noise layer", "Bit effect", "Q-Swing", "Check my sound"))
    # ---- the form page
    rf = raw("form")
    for nm, a, b, k in SECTIONS:
        s0, s1 = bar_range_s(a, b)
        row = f"{nm.split(' · ')[0].title()} {a}–{b} {k} {fmt(s0)} to {fmt(s1)}"
        if row not in rf:
            errs.append(f"form page: row '{row}' is not printed")
    for bpm in TEMPOS:
        row = f"{bpm} " + " ".join(WANT_TEMPO[bpm])
        if row not in rf:
            errs.append(f"form page: timing row '{row}' is not printed")
    need_all(rf, "form page", ("Step 6: arrange, write and bounce", "240 ÷ 75 = 3.2 seconds", "25.6 seconds", "76.8 seconds", "INTRO", "CHORUS 1", "CHORUS 2", "OUTRO", "FADE-OUT", "Automation plan", "70.4 s to 76.8 s",
                               "Start of bar b = (b − 1) × 240 ÷ 75 s", "Answers: 1. 3 s (240 ÷ 80). 2. 80 s (24 × 3.333). 3. 38.4 s (12 bars × 3.2).", "Bounce", "0 dBFS"))
    # ---- the card page
    rd = raw("card")
    need_all(rd, "card page", ("Step 6, part 2: write your dedication", "The rules", "One to three sentences, about 15 to 45 words", "Sentence starters", "SIDE A", "Check my card", "no last names or private details"))
    for s_ in STARTERS:
        if s_ not in rd:
            errs.append(f"card page: starter '{s_}' is not printed")
    # ---- the worked example prints its numbers and its card
    rx = raw("example")
    need_all(rx, "worked example", ("240 ÷ 75 = 3.2 seconds", "25.6 seconds", "76.8 seconds", "0.48 s", "0.32 s", "70.4 s to 76.8 s", "Dm7 (D F A C)", "an invented plan on paper", "copies a tune someone else made", EX_CARD))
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
    return ("seventh chords built from stacked thirds and spelled by letter name (maj7, m7, dominant 7) against hand-typed spellings and an independent semitone count, every chord tone inside its major scale; "
            "the ii–V–I in C (Dm7, G7, Cmaj7) and F (Gm7, C7, Fmaj7); the voicings as MIDI numbers against hand-typed values, one of each chord tone, the key of F seven semitones below the key of C, two notes staying and "
            "two falling (3 semitones) at each change, the tritone between the 3rd and 7th of each V chord, the bass roots; bar, 8-bar chorus and 24 bars at five tempos (exact fractions, an independent float method and "
            "hand-typed values: 3.2 s, 25.6 s and 76.8 s at 75 BPM) and the swing table (long, short and late eighths at five swing amounts); the form (4 + 8 + 8 + 4 bars, section start times, the fade from 70.4 s); the drum groove; "
            "the stacked-thirds towers, the progression diagram, the piano-roll charts, the swing and drum drawings and the form map recounted from the data; the dedication example (one to three sentences); 'Step N' references, "
            "page references and class badges agree with the plan; every drawing renders alone on a transparent ground with no ink at its edges; the hero is the pre-made art whole inside its viewBox; footer gap and dark-box "
            "padding on pages and slides; edges of cover.png and previews clear; no audio, lyrics, existing tune or student work; only features of Logic Pro are named and version-specific controls are hedged; no AI wording; "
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
    n_student = (PLAN.index("reflect") + 1) - (PLAN.index("chords") + 1) + 1
    assert 2 + n_teacher + n_student == np_, "page-count list must total the PDF"
    nt = len(LISTING_TITLE)
    desc = (f"{DESC_START} students build a slow, warm lo-fi piece in Logic Pro at 75 BPM and learn seventh chords and the ii-V-I along the way. They stack thirds to build maj7, m7 and dominant 7 chords and spell each one correctly "
            f"(Dm7 = D F A C, G7 = G B D F, Cmaj7 = C E G B), put the ii-V-I on a Chord Track in two keys, C (Dm7, G7, Cmaj7) and F (Gm7, C7, Fmaj7), enter smooth voicings in the Piano Roll from original charts, and add the lo-fi moves: "
            f"a lazy swing around 60 percent, soft drums, a low-pass filter and a tape or noise texture. The form is an intro, two choruses and an outro: 24 bars, 76.8 seconds, with a fade-out. "
            f"Made for Valentine's Day month or any time of year: students also write a short dedication of one to three sentences for a friend, a family member or the class on a printed card, with no romantic pressure and nothing they have to share.\n\n"
            f"Every setting is backed by a number the student works out and a table checks: a bar at 75 BPM = 240 ÷ 75 = 3.2 seconds, an 8-bar chorus = 25.6 seconds, 24 bars = 76.8 seconds; at a swing of 60 percent the long eighth is 0.48 s and the short one 0.32 s; "
            f"each chord's semitones above the root (0-4-7-11, 0-3-7-10, 0-4-7-10) and every voicing's MIDI notes are listed, and only two notes move at each chord change. The project takes {CLASSES} class periods (the pacing guide also shows two and four) "
            f"and is an original Hudson Beat project; the steps are written for Logic Pro, while the ideas (seventh chords, the ii-V-I, swing, filtering) carry over to GarageBand and other music software.\n\n"
            f"WHAT'S INCLUDED (ZIP: {np_}-page PDF = 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page, plus {ns}-slide intro deck as .pptx and PDF)\n"
            f"• Teacher pages: how to use, project overview, setup, a {CLASSES}-class pacing guide with the deck slides for each class, two pages of teacher notes (struggles, variations, resources, grading), a Logic quick reference and a worked example with a sample dedication ({n_teacher} pages)\n"
            f"• Student pages: a chords page (stacked-thirds towers and the maj7, m7 and dominant 7 formulas, with practice chords and answers), a progression page (the ii-V-I in C and F, every note spelled), a voicing page (piano-roll charts of every note in both keys, "
            f"what moves and what stays, bass notes), a sound page (swing in seconds, a soft drum grid, a lo-fi checklist by effect), a form page (a 24-bar map, section times, a fade-out plan, mix and bounce checklists), a dedication card with rules and sentence starters, "
            f"the 3-page project sheet (overview, goals, vocabulary, requirements, steps, tips, submission checklist), the /{RUBRIC_TOTAL} rubric, a vocabulary page, a feedback planner and a reflection page ({n_student} pages)\n"
            f"• Teacher-presented intro deck, {ns} slides with speaker notes on every slide: a tap-the-beat think-and-share, stacked thirds, the three seventh chords, the ii-V-I, the Chord Track, voicings and voice leading, swing, the lo-fi moves, the form, the dedication card, what to turn in and the rubric\n\n"
            f"THE THREE CLASS PERIODS\n"
            f"• Class 1: stacked thirds and seventh chords; spell the ii-V-I in C and F; set the tempo and the Chord Track\n"
            f"• Class 2: enter the voicings in the Piano Roll; bass, soft drums, swing, filter and texture\n"
            f"• Class 3: the 24-bar form; the dedication card; fade-out, mix, bounce, present and reflect\n\n"
            f"WHAT STUDENTS LEARN\n"
            f"• Harmony: seventh chords from stacked thirds, spelled correctly, and the ii-V-I in two keys\n"
            f"• Voicing: smooth voice leading, with the numbers\n"
            f"• Production: a lazy swing, soft drums, a low-pass filter and a tape or noise texture\n"
            f"• Form and care: 24 bars at 75 BPM and a short, kind dedication for someone\n\n"
            f"GOOD TO KNOW\n"
            f"• There is no audio in this resource, no lyrics, no existing tune, no presets and no student work. Every chord chart and groove is original and students make every sound themselves\n"
            f"• Requires Logic Pro on a Mac; nobody has to read notation. Where a control may differ between versions, the pages say \"if your version has it\" and describe effects by what they do\n"
            f"• Rubric: 5 categories scored 1-5, /{RUBRIC_TOTAL}; the final grade is the average of the student's and the teacher's score\n"
            f"• Grades 9-12; music technology or music production classes\n"
            f"• The deck uses the free Oswald and Source Sans 3 fonts (built into Google Slides); install them for PowerPoint or Keynote, or present the PDF copy, which shows the intended look\n"
            f"• Every student page prints well in black and white\n\n"
            f"Logic Pro is a product of Apple Inc., named only to describe compatibility. This resource is not affiliated with Apple.\n\n"
            f"Part of the Hudson Beat Logic Pro project series\n"
            f"Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this\n"
            f"Follow the Hudson Beat store for new music resources every week")
    md = f"""# UPLOAD: Lo-Fi Love Song, original Logic Pro project (TpT 126)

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
({nt} characters; the limit is 80.) "Logic Pro" opens the title (METADATA-GUIDE: in the first 30 characters). The title leaves out "Valentine" and other season words because TpT's Seasonal Titles notice blocked a holiday-named title once (see 027); the plain search phrases are "Lo-Fi", "7th Chords", "ii-V-I" and "Swing". The occasion stays in the tags, the description and the cover.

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

**${PRICE}** (paid), multiple-license price ${PRICE}. Inside the $8-12 holiday Logic kit range, as the queue set it, for a kit with {np_} pages + {ns} slides, stacked-thirds and progression pages, piano-roll voicing charts in two keys, a swing and drum page and a 24-bar form map. List in January for Valentine's Day (14 February); build date 10 Dec 2026.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the {CLASSES}-class pacing guide, the progression page, the voicing charts and the form page. "Number of pages or slides" is {np_ + ns} ({np_} pages + {ns} slides).

## 9. Before you click publish

- [ ] **Needs QA approval first.** This is a new kit (not yet on TpT); the Manager releases it only after a QA `**Verdict: APPROVED**`. Season rule: a February kit (Valentine's Day, 14 February); list it in the 2-8 week window before the holiday, in January.
- [ ] Cover and previews show "HUDSON BEAT" in type; PDF footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] No school name, logo, student names or work, audio, video, lyrics, recording or Logic session anywhere (`gen.py --check` scans every output and every file in this folder).
- [ ] **No copyrighted music.** Every chord chart, voicing and groove is original to this kit (the chords are general music theory); no song is named and no lyric appears. QA.md lists the sources of the theory facts.
- [ ] **Art.** The cover, the deck and the PDF cover use the pre-made heart-and-cassette art from `tpt/_art/next/valentines-lo-fi-love-song/hero.png` (`art/hero.png`, unchanged, cropped to its drawn area; logged in `tpt/_art/USAGE.md`). The other drawings are made in code (the stacked-thirds towers, the progression diagram, piano-roll charts, the swing and drum grids and the form map): no people or animals.
- [ ] **Numbers checked (all recomputed in `gen.py --check`).** Bar = 240 / BPM, 8-bar chorus = 1920 / BPM, 24 bars = 5760 / BPM: at 75 BPM 3.2 s, 25.6 s and 76.8 s. At a swing of s percent the long eighth is beat x s / 100 and the short one beat x (100 - s) / 100 (0.48 s and 0.32 s at 60 percent and 75 BPM). The chords are spelled by stacked letter names and checked by semitone counts; every voicing note is a chord tone, and two notes stay and two fall (3 semitones) at each change.
- [ ] **Facts checked.** The music-theory facts (seventh-chord formulas, ii-V-I, tritone) and the Logic features named are listed in QA.md.
- [ ] **Original project.** Built with `ORIGINAL = True` in `tpt/_dmp2_common/dmp2.py` (like 031 to 118): no "what changed" page and no disclosure line. The reflection page is the shared Reflection element, scored in the rubric's "Dedication & Reflection" row. `dmp2.py` is unchanged.
- [ ] **Logic Pro names to confirm on a Mac with a current Logic.** Software Instrument tracks, the Chord Track in the Global Tracks, Keyboard Player and Bass Player Session Players (hedged), Drummer and the Drummer Editor's Swing control (hedged), the Piano Roll, the Region parameters' Quantize menu and Q-Swing slider (hedged), the Step Sequencer, an EQ or filter with a low-pass or high-cut band, tape or saturation, modulation and Bitcrusher effects (described by type and hedged), automation (key command A), the Mixer (X), File > Bounce > Project or Section (Command-B). Logic shows MIDI note 60 as C3, as the pages say.
- [ ] **Open questions for the owner:** (1) **Title.** The title has no season word on purpose; the cover carries "A Valentine's Day lo-fi project". (2) **Dedication.** The dedication card is a printed page, not a recording, and is written for a friend, a family member or the class; the owner may want a different tone. (3) **Price.** $8.00 as the queue set it.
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
        f'<div class="shot" style="position:absolute;left:640px;top:54px;width:250px;transform:rotate(3deg);box-shadow:5px 5px 0 rgba(0,0,0,.35)"><img src="prog.png"></div>'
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
    steps = [("1", "Spell the chords", "chords.png", "Stacked thirds and the progression"),
             ("2", "Voice them smoothly", "voicing.png", "Every note charted, with MIDI numbers"),
             ("3", "Make it lo-fi", "sound.png", "Swing, filter and texture, in numbers")]
    cols = ""
    for i, (n, t, img, cap) in enumerate(steps):
        x = 30 + i * 322
        cols += (f'<div style="position:absolute;left:{x}px;top:252px;width:298px">'
                 f'<div style="display:flex;gap:12px;align-items:center;height:84px"><div class="stepn">{n}</div><div class="hd" style="font-size:27px;text-align:left;white-space:normal;line-height:1.02">{t}</div></div>'
                 f'<div class="shot" style="margin-top:20px;margin-right:10px"><img src="{img}"><div class="swm" style="font-size:40px">PREVIEW</div></div>'
                 f'<div class="sub" style="font-size:27px;margin-top:24px;line-height:1.15;white-space:normal;font-weight:400">{cap}</div></div>')
    call = (f'<div style="position:absolute;left:44px;right:44px;top:830px;background:{ACCENT};border:3px solid #000;border-radius:14px;color:#fff;text-align:center;padding:10px 0 12px">'
            f'<div class="hd" style="font-size:34px">Also: form map, dedication card and {len(SLIDES)} slides</div></div>')
    inner = f'<div style="position:absolute;left:0;right:0;top:64px;text-align:center">{D.sq_head(2)}</div>' + cols + call
    return _sq2(inner, SQ_BANDS[2])


def preview2_3(imgs):
    """Thumbnail 4: what is included: three pages side by side, each whole, and a deck slide with the list."""
    items = ("Seventh chords, spelled and charted", "Original piano-roll voicings", f"{len(SLIDES)}-slide intro deck, .pptx + PDF", "No audio files")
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
