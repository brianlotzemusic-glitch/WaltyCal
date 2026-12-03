#!/usr/bin/env python3
"""Logic Pro project kit: New Year, New Sound, three synth patches (TpT 105): the teacher resource, the intro deck and the listing files.

    python3 gen.py            build everything into this folder (also writes UPLOAD.md)
    python3 gen.py --lowres   same, but square images at scale 1 and small page shots (self-check only; --check rejects it)
    python3 gen.py --check    verify content and layout: note frequencies (440 x 2^((n - 69) / 12), A1 = 55 Hz to E5 = 659.26 Hz) against hand-typed values, waveform harmonics by an FFT of
                              generated sine, triangle, sawtooth and square waves (1/n and 1/n^2 strengths, odd and all harmonics), the ADSR level at every key time for the three patches (exact fractions,
                              linear segments) against hand-typed values, the tempo, bar and 16-bar lengths at five tempos, the LFO periods and rates for six note values at four tempos, the filter attenuation
                              of an example 2-pole low-pass (12 dB per octave) at 0.5x to 8x the cutoff, the cutoff sweep in octaves (log2), the countdown (ten plucks at bar 7 beat 3 to bar 9 beat 4,
                              midnight at bar 10 = 18 s) and the 16-bar map (6 + 3 + 7 bars, 33 patch-bars) recomputed and counted in the drawings, 'Step N' references, class badges, page references computed from the
                              plan, drawings rendered alone on a transparent ground (no ink within 4 px of the edge), files, fonts, fit and overlap, dead space, footer gap, black-box padding, cover and
                              preview edges, banned strings, tpt.json and UPLOAD.md

An ORIGINAL Hudson Beat project (dmp2.ORIGINAL = True, like 063 to 101). Students design three synth patches in Alchemy (or Retro Synth) starting from an initialized patch: a warm pad, a pluck and a bass,
for a New Year countdown, then use them in a 16-bar piece with one filter automation move. No audio ships. No tune, artist or recording is named anywhere. The art is drawn in code (waveforms, envelopes,
a starburst): no real-world objects. The shared builder is ../_dmp2_common/dmp2.py (untouched).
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
SLUG = "synth-patch-design"
TITLE = "New Year, New Sound"
ACCENT = "#5B3FA6"          # this product's single accent: deep violet
ACC_LIGHT = "#E7E0F6"
PRICE = "8.00"
CLASSES = 3
GRADES_TEXT = "9–12"
GRADE_SLUGS = ["9th-grade", "10th-grade", "11th-grade", "12th-grade"]
TAGS = ["New Year", "Winter", "Project-based Learning", "Projects", "Activities"]     # exact entries of tpt/TAG-OPTIONS.json, none a heading
SUBJECTS = ["Music", "Music Composition", "Computer Science - Technology"]     # all in SUBJECT-OPTIONS.json, none a heading
ANSWER_KEY = None
LISTING_TITLE = "Logic Pro Synth Patch Design Project | Alchemy Sound Design | Gr 9-12"
DESC_START = "Synth patch design project for high school music technology:"
DESC_MUST = ["New Year, New Sound", "Alchemy", "Retro Synth", "oscillator", "filter", "envelope", "LFO", "automation", "120 BPM", "16 bars", "32 seconds", "no audio", "initialized"]
ZIP_DIR = "New Year New Sound - Hudson Beat"
ZIP_DATE = (2026, 12, 3, 12, 0, 0)
TYPE = "Original Project"
PROJ_LINE = "Music Technology | <i>Three synth patches and a 16-bar piece at 120 BPM</i> | 3 class periods"
DECK_STRAP = "Three patches, sixteen bars"
REFLECT_ROW = "Plan &amp; Reflection"
# split so this file never contains them (the --check scan reads every file in this folder)
BANNED_EXTRA = ["Rud" + "olph", "Fro" + "sty", "Gri" + "nch", "Santa Claus " + "Is", "Jingle Bell " + "Rock", "Feliz " + "Navidad",
                "Mari" + "ah Carey", "Spoti" + "fy", "You" + "Tube", "Home " + "Alone", "Nin" + "tendo", "Ro" + "land",
                "Star " + "Wars", "Hans " + "Zimmer", "John " + "Williams", "Harry " + "Potter", "Pix" + "ar", "Lord of the " + "Rings",
                "Ak" + "ai", "Ab" + "leton", "FL " + "Studio", "Sound" + "Cloud", "Tik" + "Tok", "Spl" + "ice", "Ser" + "um", "Ama" + "zon",
                "Hallm" + "ark", "Day" + "tona", "Mas" + "sive", "Sylen" + "th", "Vit" + "al", "Dia" + "na", "Omni" + "sphere", "Auld " + "Lang", "Pro" + "phet",
                "Mini" + "moog", "Jun" + "o", "Ober" + "heim"]

# ================================================================ page plan (cover, teacher pages 2-10, student pages 11-25, terms 26)
PLAN = ["cover", "howto", "overview", "setup", "pacing", "tn1", "tn2", "logicref", "example", "example2",
        "timing", "osc", "filter", "env", "lfo", "patch", "arrange", "auto", "proj1", "proj2", "proj3", "rubric", "vocab", "present", "reflect", "terms"]


def pg(k):
    return PLAN.index(k) + 1


# ================================================================ the arithmetic (exact fractions; every number is verified in --check)
BPM = 120                                   # the project's tempo
TEMPOS = (90, 100, 110, 120, 130)           # the timing table's rows
BEATS_BAR = 4
BARS = 16                                   # the piece is 16 bars long
MIDNIGHT_BAR = 10                           # the big moment: bar 10 beat 1
COUNT_FROM = 10                             # a ten-to-one countdown, one pluck on each beat
COUNT_START_BEAT = (7 - 1) * BEATS_BAR + 2  # 0-based beat index of bar 7 beat 3 (= 26)
SWEEP_FROM_BAR, SWEEP_TO_BAR = 13, 16       # the pad's filter opens over bars 13-16
SWEEP_LO, SWEEP_HI = 600, 4800              # cutoff in Hz at the start and end of the sweep


def spb(bpm):
    """Seconds per beat = 60 / BPM."""
    return Fraction(60, bpm)


def bar_len(bpm):
    """Seconds per bar of 4/4 = 240 / BPM."""
    return BEATS_BAR * spb(bpm)


def piece_len(bpm):
    """Seconds for the 16 bars = 3840 / BPM."""
    return BARS * bar_len(bpm)


def beat_time(bpm, idx):
    """Seconds from the start to the 0-based beat index idx."""
    return idx * spb(bpm)


def bar_beat(idx):
    """(bar, beat), both 1-based, of the 0-based beat index idx."""
    return idx // BEATS_BAR + 1, idx % BEATS_BAR + 1


def rnd(x, nd):
    """Round half up (a 5 rounds up) to nd decimals, on exact fractions."""
    s = Fraction(10) ** nd
    return Fraction(math.floor(Fraction(x) * s + Fraction(1, 2)), 1) / s


def dec(x, nd):
    return f"{float(rnd(x, nd)):.{nd}f}".replace("-", "−")


def exact(x):
    """An exact decimal (the denominator has only the factors 2 and 5), with no trailing zeros."""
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


def listing(nums, last="and"):
    nums = [str(n) for n in nums]
    return nums[0] if len(nums) == 1 else ", ".join(nums[:-1]) + f" {last} " + nums[-1]


def padded(body, W, H, M=10):
    """Wrap a drawing's body with M units of clear padding on all four sides (wider than the thickest outer stroke), so no edge pixel is ever inked."""
    return f'<g transform="translate({M},{M})">{body}</g>', W + 2 * M, H + 2 * M


def freq(n):
    """Equal-temperament frequency of MIDI note n with A4 (note 69) = 440 Hz."""
    return 440.0 * 2 ** ((n - 69) / 12)


def hz(n, nd=2):
    return f"{freq(n):.{nd}f}"


NOTE_NAMES = {33: "A1", 40: "E2", 45: "A2", 52: "E3", 57: "A3", 60: "C4", 69: "A4", 76: "E5"}

# ---- the three patches: key, name, role, waveform, filter cutoff (Hz), attack, decay, sustain, release (s), key-down length (s), notes (MIDI), LFO, theme
F = Fraction
PATCHES = [
    dict(key="PAD", name="MIDNIGHT PAD", role="PAD", wave="Sawtooth, two layers", cutoff=1200, A=F(4, 5), D=F(3, 5), S=F(7, 10), R=F(3, 2), H=F(4), hold="2 bars",
         notes=[45, 52, 57, 60], lfo="1 bar, to the cutoff", theme="the last night of the year: warm, wide and slow"),
    dict(key="PLUCK", name="COUNTDOWN PLUCK", role="PLUCK", wave="Square", cutoff=3000, A=F(1, 500), D=F(1, 5), S=F(0), R=F(3, 25), H=F(1, 4), hold="an eighth note",
         notes=[69], lfo="none", theme="the ticking countdown: short, bright and clear"),
    dict(key="BASS", name="MIDNIGHT BASS", role="BASS", wave="Sawtooth", cutoff=500, A=F(1, 200), D=F(1, 5), S=F(4, 5), R=F(1, 10), H=F(1, 2), hold="one beat",
         notes=[33, 40], lfo="none", theme="the drop at midnight: low, round and firm"),
]
KEYS = [p["key"] for p in PATCHES]
PT = {p["key"]: p for p in PATCHES}


def env_level(p, t):
    """The amplitude level (0 to 1) of patch p at t seconds after key-down: straight segments for attack, decay and release; the release starts at the key-up time H
    from whatever level the envelope has reached and falls to zero in R seconds."""
    A, D_, S, R, H = p["A"], p["D"], p["S"], p["R"], p["H"]
    t = Fraction(t)

    def held(x):
        if x <= A:
            return x / A
        if x <= A + D_:
            return 1 - (1 - S) * (x - A) / D_
        return S
    if t <= H:
        return held(t)
    L0 = held(H)
    return L0 * (1 - (t - H) / R) if t <= H + R and L0 > 0 else Fraction(0)


def env_end(p):
    """When the sound has died away: key-up + release, or key-up when the level is already zero then."""
    return p["H"] + p["R"] if env_level(p, p["H"]) > 0 else p["H"]


def env_times(p):
    """The seven key times of an envelope table: half the attack, the peak, halfway through the decay, the end of the decay, key-up, halfway through the release, the end."""
    A, D_, H = p["A"], p["D"], p["H"]
    end = env_end(p)
    return [A / 2, A, A + D_ / 2, A + D_, H, H + p["R"] / 2 if end > H else H, end]


def pct(x):
    """A level as a whole or one-decimal percentage, round half up."""
    v = rnd(Fraction(x) * 100, 1)
    return f"{float(v):.1f}".rstrip("0").rstrip(".") + "%"


def secs(x):
    """Seconds printed to 3 decimals without trailing zeros but never fewer than 1 decimal."""
    v = rnd(Fraction(x), 3)
    s = f"{float(v):.3f}".rstrip("0")
    return s + "0" if s.endswith(".") else s


# ---- LFO: a cycle lasts (beats x 60 / BPM) seconds; the rate in Hz is 1 / period
LFO_VALUES = [("1 bar", Fraction(4)), ("1/2 note", Fraction(2)), ("1/4 note", Fraction(1)), ("1/8 note", Fraction(1, 2)), ("1/16 note", Fraction(1, 4)), ("1/8 triplet", Fraction(1, 3))]
LFO_TEMPOS = (90, 100, 120, 130)


def lfo_period(beats, bpm):
    return beats * spb(bpm)


def lfo_rate(beats, bpm):
    return 1 / lfo_period(beats, bpm)


# ---- the filter: an example 2-pole low-pass, magnitude 1 / sqrt(1 + (f / fc)^4), i.e. 12 dB per octave above the cutoff
RATIOS = (Fraction(1, 2), Fraction(1), Fraction(2), Fraction(4), Fraction(8))


def lp_db(r):
    return -10 * math.log10(1 + float(r) ** 4)


def octaves(f1, f2):
    return math.log2(f2 / f1)


# ---- the countdown: ten plucks, one per beat, from bar 7 beat 3 to bar 9 beat 4; midnight is the next beat
COUNT_IDX = [COUNT_START_BEAT + k for k in range(COUNT_FROM)]
MIDNIGHT_IDX = (MIDNIGHT_BAR - 1) * BEATS_BAR
COUNTDOWN = [(COUNT_FROM - k, *bar_beat(i), beat_time(BPM, i)) for k, i in enumerate(COUNT_IDX)]      # (number, bar, beat, seconds)

# ---- the 16-bar map: bars each lane sounds
LANES = [("PAD", 1, 16), ("PLUCK", 7, 16), ("BASS", 10, 16), ("AUTOMATION", SWEEP_FROM_BAR, SWEEP_TO_BAR)]
PATCH_BARS = {"PAD": list(range(1, 17)), "PLUCK": list(range(7, 17)), "BASS": list(range(10, 17))}
PER_BAR = [sum(1 for k in KEYS if b in PATCH_BARS[k]) for b in range(1, BARS + 1)]       # 1 x6, 2 x3, 3 x7
SECTIONS = [("LAST NIGHT", 1, 6), ("COUNTDOWN", 7, 9), ("MIDNIGHT", 10, 16)]

# ================================================================ the project text (original; students read these pages)
THEME = ("A synth patch is a recipe for a sound. Every patch is built from the same few parts: an oscillator makes the raw wave, a filter takes brightness away, an envelope shapes how the loudness "
         "rises and falls, and an LFO moves something slowly. Students start from an initialized patch and build three sounds for a New Year countdown: a warm pad for the last night of the year, "
         "a short pluck that ticks the countdown and a bass that lands at midnight. Then they use all three in a 16-bar piece at 120 BPM that lasts 32 seconds. "
         "Students make every sound themselves, so no recording or existing piece is used anywhere in the project.")
THEME_NOTE = ("The New Year is the theme, not the content. The synth skills are the same for any occasion, and the same project works with any theme: a resolution, a sunrise, a school year starting over "
              "(page @SETUP). Nobody needs to celebrate anything, and nobody is asked about their own plans or family.")
OVERVIEW = ("Design three synth patches in Logic Pro, starting from an initialized patch in Alchemy (or Retro Synth). Students choose an oscillator wave for each patch, set a filter cutoff, shape an ADSR envelope "
            "in seconds, add a slow LFO to the pad, and write down every setting on a patch card. They check the numbers: the frequency of each note, how long each envelope lasts, and the LFO rate for the tempo. "
            "Then they write a 16-bar piece at 120 BPM that uses all three patches: a pad for the last night, a ten-to-one pluck countdown and a bass that comes in at midnight (bar 10, 18 seconds in), "
            "with one filter automation move and one macro idea. Nobody needs to read music: notes are chosen from a short list.")
GOALS = ["Start from an initialized patch and build three different sounds, a pad, a pluck and a bass, each with its own oscillator wave and filter cutoff",
         "Shape each sound with an ADSR envelope and say, in seconds, when it peaks, when it reaches sustain and when it dies away",
         "Add an LFO to the pad and set its rate from the tempo: one cycle of a 1-bar LFO lasts 2 seconds at 120 BPM",
         "Use all three patches in a 16-bar piece at 120 BPM, with a ten-to-one countdown, a filter automation move and a mix in which every part can be heard"]
VOCAB = [("Init patch", "A plain starting sound: one oscillator and nothing else switched on"),
         ("Oscillator", "Makes the raw wave and sets its pitch; the wave shape sets how bright the sound is"),
         ("Waveform", "The shape of one cycle of the wave: sine, triangle, sawtooth or square"),
         ("Filter and cutoff", "A low-pass filter turns the highs down; the cutoff is the frequency where that starts"),
         ("Envelope (ADSR)", "How loudness changes over time: Attack, Decay, Sustain level and Release"),
         ("LFO", "A wave too slow to hear as a pitch that moves another control, such as the cutoff, again and again"),
         ("Macro", "One knob linked to several controls, so one move changes more than one thing"),
         ("Automation", "A change of a control over time, such as a cutoff that opens over four bars")]
REQS = ["Set the project tempo to 120 BPM and fill in the timing page: one bar = 240 ÷ BPM s, 16 bars = 32 s (page @TIMING)",
        "Open an init patch in Alchemy (or Retro Synth) and choose a wave for each patch; check the note frequencies (page @OSC)",
        "Set a low-pass filter cutoff for each patch and say how far the cutoff sweep opens, in octaves (page @FILTER)",
        "Shape an ADSR envelope for each patch and work out its times in seconds (page @ENV)",
        "Add an LFO to the pad and set its rate from the tempo (page @LFO)",
        "Fill in a patch card for all three patches, then write 16 bars that use them, with the countdown, one automation move and a macro idea (pages @PATCH, @ARRANGE and @AUTO)",
        "Present your patches and reflect on your choices (pages @PRESENT and @REFLECT)"]
FILE_NAME = "“Your Name – New Year, New Sound”"
STEP_NAMES = ["Set up the project", "Start from an init patch", "Shape it with the filter", "Shape it in time", "Build the three patches", "Write 16 bars and automate", "Present &amp; get feedback"]
STEPS = ["<b>Set up the project</b> — Use the timing page (page @TIMING) to work out how long one bar and 16 bars last at 120 BPM, and set the project tempo",
         "<b>Start from an init patch</b> — Open an init patch in Alchemy (or Retro Synth), choose a wave for each of your three patches and check the note frequencies (page @OSC; quick reference: page @LOGICREF)",
         "<b>Shape it with the filter</b> — Set a low-pass cutoff for each patch and see what the filter takes away (page @FILTER)",
         "<b>Shape it in time</b> — Set an ADSR envelope for each patch, work out its times in seconds (page @ENV) and add a tempo-synced LFO to the pad (page @LFO)",
         "<b>Build the three patches</b> — Fill in a patch card for the pad, the pluck and the bass, save each patch and check that all three sound different (page @PATCH)",
         "<b>Write 16 bars and automate</b> — Write the countdown and the 16 bars (page @ARRANGE), add one automation move and a macro idea and mix with the checklist (page @AUTO), then bounce",
         "<b>Present &amp; get feedback</b> — Write three questions you want classmates to answer about your patches. Play your piece, point out each patch as it enters and the automation move, "
         "and answer at least 2 of each classmate’s questions. Then reflect (page @REFLECT)."]
TIPS = ["Change one control at a time and listen after each change, so you know what each control does.",
        "Name and save each patch as soon as it sounds right, so you can always go back to it.",
        "Write your numbers on the patch card as you go: the cutoff, the four envelope times, the LFO rate.",
        "Keep the pad quiet enough that the pluck and the bass can be heard on top of and under it."]
CHECK = ["Bounced .mp3 or .wav of your 16 bars, 32 seconds long at 120 BPM",
         "Zipped .logicx project file handed in",
         f"Files named correctly: {FILE_NAME}",
         "Patch cards for all three patches handed in",
         "Rubric self-score done (page @RUBRIC)",
         "I can say my tempo, how long my 16 bars last and when midnight arrives"]
RUBRIC_NOTE = "Each category is scored 1–5. Score yourself first; the final grade is the average of your score and your teacher’s."
LEVELS = [1, 2, 3, 4, 5]
RUBRIC = [
    ("Patch Design", ["No patches", "One patch, started from the init patch", "Three patches, but two sound almost the same",
                      "Three patches from an init patch, a pad, a pluck and a bass, each with its own wave", "Three clearly different patches that each fit their job in the piece"]),
    ("Envelope, Filter & LFO", ["No settings written down", "Settings chosen but not written down or not matched to the sound", "Filter and envelope set, with some numbers on the patch cards",
                                "A cutoff and four envelope times for each patch, and a tempo-synced LFO on the pad", "Settings that clearly fit each patch’s job, explained with numbers"]),
    ("Numbers & Timing", ["No timing or frequency work", "A tempo is chosen but the math is missing or wrong", "Tempo set at 120 BPM with some correct values",
                          "Correct bar, piece and envelope times, note frequencies and LFO period", "All math correct, plus the cutoff sweep in octaves, clearly explained"]),
    ("16-Bar Piece & Automation", ["No piece", "Patches only, no plan for entrances", "16 bars, but the countdown or the entrances are unclear",
                                   "16 bars with a ten-to-one countdown, midnight at bar 10 and one automation move", "A balanced mix in which every patch can be heard, ending on time"]),
    ("Plan & Reflection", ["Plans, presentation or reflection missing", "Thin plan; little to say about choices", "Plan and reflection complete, with basic detail",
                           "Complete patch cards and timing page; thoughtful reflection", "Insightful reflection and a polished presentation"]),
]
RUBRIC_TOTAL = 25
RUBRIC_SHORT = ["Three clearly different patches",
                "Settings that fit each patch’s job",
                "Correct timing math and frequencies",
                "A clear 16-bar piece with automation",
                "Insightful reflection and a polished presentation"]
RUBRIC_SLIDE_LINE = "Scored 1–5 · final grade = average of your score and mine, out of 25"
RUBRIC_ROW_PITCH = 0.86
RUBRIC_LINE_Y = 6.3

TN_REINFORCES = ("Teaches how a synthesizer makes a sound and how to change it on purpose. Students start from an initialized patch, choose an oscillator wave, set a filter cutoff, shape an ADSR envelope, "
                 "add an LFO and use automation, all in Alchemy or Retro Synth in Logic Pro, and they back every choice with a number: a frequency, a time in seconds or an LFO rate.")
STRUGGLES = ["The patch is silent or too quiet: check that the oscillator is switched on, the filter cutoff is not set too low and the envelope’s sustain is not at zero (pages @OSC, @FILTER and @ENV).",
             "Every patch sounds the same: change only the wave first, then the cutoff, then the envelope, and compare the three patch cards side by side (page @PATCH).",
             "The envelope numbers do not match what is heard: say the four values aloud (attack, decay, sustain, release), then compare the envelope drawing with the one on the patch (page @ENV).",
             "The LFO or the automation seems to do nothing: check that its destination is the filter cutoff and that the cutoff is not already fully open (pages @LFO and @AUTO)."]
VAR_EASY = ("Build only two patches, the pad and the pluck, copy the settings from the worked example on page " + str(pg("example")) + " and change one control on each, and write 8 bars instead of 16.")
VAR_HARD = ("Add a fourth patch of the student’s choice, for example a short riser for the second before midnight, give it its own patch card and plan, or change the tempo and work out the new bar, piece and LFO times "
            "(page " + str(pg("timing")) + ").")
RESOURCES = [("Timing and oscillator pages (pages @TIMING and @OSC)",
              "Bar and piece lengths at five tempos, note frequencies from 55 Hz to 659.26 Hz and what each wave shape contains."),
             ("Filter, envelope and LFO pages (pages @FILTER, @ENV and @LFO)",
              "A low-pass curve with the attenuation at five distances from the cutoff, three ADSR diagrams drawn to scale with their times in seconds, and a table of LFO periods at four tempos."),
             ("Patch cards and the 16-bar map (pages @PATCH and @ARRANGE)",
              "A card for each patch with a blank for every setting, a countdown table (ten plucks, bar 7 beat 3 to bar 9 beat 4) and a 16-bar map with midnight at 18 seconds."),
             ("Automation and mix (page @AUTO)",
              "A cutoff sweep over bars 13 to 16 measured in octaves, a macro idea, a mix checklist and a bounce checklist."),
             ("Worked example (pages @EXAMPLE and @EXAMPLE2)",
              "Three invented patches with every setting, the envelope times worked out and the piece at 120 BPM. A model, not a template.")]
TN_NOTE = ("A good listening day: play each piece and ask the class two questions. Which patch came in at each moment, and could you hear the cutoff open? "
           "Can you hear the countdown and then the bass at midnight? If a part is hard to hear, find it on the 16-bar map together. This kit includes no recordings and names no existing music.")
GRADING = ["The rubric: five categories, each scored 1–5, /25 (page @RUBRIC). Students score themselves first; the final grade is the "
           "average of their score and yours.",
           "Patch Design (rubric row 1): play each patch alone and compare it with its patch card (pages @OSC and @PATCH).",
           "Envelope, Filter & LFO (rubric row 2): check the cutoff, the four envelope times and the LFO rate on each card (pages @FILTER, @ENV and @LFO).",
           "Numbers & Timing (rubric row 3): check the timing page, the frequencies and the envelope times (pages @TIMING, @OSC and @ENV).",
           "16-Bar Piece & Automation (rubric row 4): play the whole piece and find the countdown, midnight and the cutoff sweep on the map (pages @ARRANGE and @AUTO).",
           "Plan & Reflection (rubric row 5): the patch cards, the feedback questions and the Reflection page (page @REFLECT) are the evidence."]
PACING = [
    {"n": 1, "owner": "Hear the idea, set the tempo, start from an init patch, choose the waves and the filters.",
     "do": "Slides 1–8: the think-and-share, the project, the three classes, the signal chain, the oscillator, the pitch math and the filter. Hand out the timing, oscillator and filter pages. "
           "Before they leave, students have the tempo set to 120 BPM, an init patch open and a wave and a cutoff chosen for the pad.",
     "slides": (1, 8), "pages": ["timing", "osc", "filter", "proj1", "proj2", "proj3", "vocab"],
     "deck": "Init patch · oscillator · pitch · filter"},
    {"n": 2, "owner": "Shape the sounds in time and build all three patches.",
     "do": "Slides 9–13: the envelope, the envelope in seconds, the LFO, the Logic steps and the three patches and their jobs. Demonstrate the envelope on the pad, then walk the room with one question: "
           "how long does your pad take to reach full level, in seconds?",
     "slides": (9, 13), "pages": ["env", "lfo", "patch", "present"], "deck": "Envelope · LFO · three patches"},
    {"n": 3, "owner": "Write the 16 bars, add automation, mix, bounce, present and reflect.",
     "do": "Slides 14–20: the 16-bar map, macro and automation, the mix, what to turn in, the rubric, presentation day and the wrap-up. Students write, automate, mix, bounce and present.",
     "slides": (14, 20), "pages": ["arrange", "auto", "rubric", "present", "reflect"], "deck": "16 bars · automation · mix · presentations"},
]
PACING_EXTRA = (
    '<div class="cols" style="margin-top:4pt;gap:14pt"><div class="box acc-b"><span class="k">The one thing to do on Class 1</span>'
    '<p style="margin:0;font-size:10.6pt">Make sure every student leaves with the tempo set to 120 BPM, an init patch open and a wave and a cutoff chosen for the pad, so that Class 2 '
    'is all envelope, LFO and the other two patches. Look at each screen before they go.</p></div>'
    '<div class="box"><span class="k">With two or four periods</span><p style="margin:0;font-size:10.6pt"><b>Two classes:</b> Class 1 is the timing, the init patch, the waves and the filters; '
    'Class 2 is the envelopes, the LFO, the three patches, the 16 bars and short presentations. <b>Four classes:</b> keep Classes 1 and 2, then spend Class 3 on the 16 bars, automation and the mix, and '
    'Class 4 on presentations and reflection.</p></div></div>')
PACING_SIZE = 10.6
TN2_SIZE = 9.6

SONG_NOTE = ("No audio, recordings, lyrics, notation, presets or Logic project files are included, and no existing piece, artist or album is named. Students make every "
             "sound themselves. The patch settings and the piece are original to this kit.")
VOICE_NOTE = ("Students make their OWN patches. They start from an init patch, not from a factory preset, and they do not sample recordings, videos or games, "
              "and they do not copy anyone else’s settings or tunes.")
CREDITS = ["The timing page, the oscillator, filter, envelope and LFO pages, the patch cards, the 16-bar map, the checklists and the worked example: original work, Hudson Beat. "
           "The numbers are computed in code and checked. No recording, notation, preset or published patch is included.",
           "The cover illustration and every drawing are made in code (waveforms, envelopes and a starburst); no pictures of real objects or people are used. No audio, video, album art, screenshots, presets, templates or "
           "chart data from other sources are included. No student work is included. The mixing guidance is general practice, "
           "given as starting points to set by ear."]
LOGIC_INTRO = ("Where to find the tools New Year, New Sound is likely to use. Demonstrate what your class needs on Classes 1 and 2 and then "
               "let students work. Names are from current Logic Pro versions; labels move between versions, so check yours.")
LOGIC_REF = [("Project and tempo", "File › New…, then a Software Instrument track. Set the project tempo in the control bar to 120 BPM and keep the time signature at 4/4."),
             ("Alchemy or Retro Synth", "Click the track’s Instrument slot and choose Alchemy (or Retro Synth) from the list of instruments. Both are synths that come with Logic Pro; Alchemy has more controls, Retro Synth has fewer and is easier to read at first."),
             ("The init patch", "Look in the plug-in’s preset menu or the Library for an initial or default (init) patch, if your version offers one. If it does not, open the simplest preset you can find and switch off or turn down "
              "everything you did not choose, so you start from a plain sound. Check that you can hear one steady tone before you change anything."),
             ("Oscillator", "In Alchemy look at a source with a Virtual Analog mode (if your version has it) and pick a waveform; in Retro Synth look at the oscillator section and its wave choices. "
              "Choose from sine, triangle, sawtooth and square where the synth offers them. Set the note you will play from the pitch table on page " + str(pg("osc")) + "."),
             ("Filter", "Find the filter section and set it to low-pass if there is a choice. Move the cutoff knob and listen: lower is darker. Resonance makes a bump at the cutoff; keep it low at first."),
             ("Envelope", "Find the amplitude envelope: attack, decay, sustain and release controls (Retro Synth shows them as sliders or knobs; Alchemy shows an envelope for its amplitude). "
              "Type or drag each value to the numbers on your patch card; where a control is in milliseconds, 1000 ms is 1 second."),
             ("LFO", "Find an LFO in the modulation section, set its destination to the filter cutoff and keep the depth small. If the rate has a sync option, set it to a note value (for example 1 bar); otherwise set the rate in Hz "
              "from the table on page " + str(pg("lfo")) + "."),
             ("Macro and automation", "Alchemy has performance controls (macro knobs, if your version has them) that you can link to the cutoff. For automation, show the track’s automation (look for the Automation button in the toolbar, "
              "or the A key, if your version has it), choose the plug-in’s cutoff in the parameter menu and draw points over bars 13 to 16."),
             ("Notes, mixer and bounce", "Draw notes in the Piano Roll with the grid set to 1/4 or 1/8 notes. Open the Mixer (the key command is X by default, if your version has it) and set levels so the master peak stays below 0 dBFS. "
              "Then File › Bounce › Project or Section (Command-B), MP3 or WAV. In Finder, Control-click the .logicx and choose Compress.")]
PRESENT_CHECK = [f"Files named {FILE_NAME}; the .mp3 or .wav and the zipped .logicx handed in",
                 "Reflection page done (page @REFLECT)", "Three questions for classmates written",
                 "Rubric self-score done (page @RUBRIC)"]
VOCAB_PROMPT = "Where it shows up in my patches:"
TN1_EXTRA = (
    '<div class="box acc-b" style="margin-top:4pt"><span class="k">Where this kit helps with each struggle</span><ul style="margin:0">'
    '<li style="font-size:12pt;margin-bottom:3pt">A silent or quiet patch: the quick reference (page @LOGICREF) says what to check first, and the oscillator page (page @OSC) lists a note and a frequency for each patch.</li>'
    '<li style="font-size:12pt;margin-bottom:3pt">Patches that sound alike: the patch cards (page @PATCH) put the wave, the cutoff and the envelope of all three side by side.</li>'
    '<li style="font-size:12pt;margin-bottom:3pt">An envelope that does not match: the envelope page (page @ENV) draws three ADSR shapes to scale and gives the level at seven moments.</li>'
    '<li style="font-size:12pt;margin-bottom:0">A move you cannot hear: the LFO page (page @LFO) gives the period at four tempos, and the automation page (page @AUTO) measures the sweep in octaves.</li></ul></div>')
TN1_SIZE = 12.0
PROJ_SIZE = 10.9
VOCAB_GAP = 5
LOGIC_SIZE = 9.6
PROJ1_EXTRA = ""
RUBRIC_EXTRA = ('<div class="box acc-b" style="margin-top:4pt;padding:4pt 10pt"><span class="k">Evidence to look at</span>'
                '<p style="margin:0;font-size:9.2pt;line-height:1.3">Patch Design: pages @OSC and @PATCH. Envelope, Filter &amp; LFO: pages @FILTER, @ENV and @LFO. Numbers &amp; Timing: pages @TIMING, @OSC and @ENV. '
                '16-Bar Piece &amp; Automation: pages @ARRANGE and @AUTO. Plan &amp; Reflection: pages @PATCH, @PRESENT and @REFLECT.</p></div>')


# ================================================================ the worked example: three invented patches at 120 BPM
EX_WEAK = "I will make some synth sounds that sound cool and futuristic, and put them in a song about the new year."
EX_STRONG = ("My piece is in 4/4 at 120 BPM. One bar lasts 240 ÷ 120 = 2 seconds, so 16 bars last 3840 ÷ 120 = 32 seconds. "
             "I started each patch from an init patch. My pad uses two sawtooth layers, a low-pass cutoff of 1200 Hz and an envelope of 0.8 s attack, 0.6 s decay, 70% sustain and 1.5 s release; held for 2 bars (4 s), it is silent again at 5.5 s. "
             "My pluck is a square wave with a cutoff of 3000 Hz and an envelope of 2 ms, 200 ms, 0% and 120 ms on A4 = 440 Hz. My bass is a sawtooth with a cutoff of 500 Hz on A1 = 55 Hz. "
             "The pad’s LFO runs once per bar, 0.5 Hz. The ten plucks run from bar 7 beat 3 to bar 9 beat 4, midnight is bar 10 beat 1 at 18 seconds, and the pad’s cutoff opens from 600 Hz to 4800 Hz over bars 13 to 16, which is 3 octaves.")
EX_QUESTIONS = ["Could you hear the pad’s filter open in the last four bars?",
                "Which tick of the countdown was easiest to hear, and why?",
                "Did the bass at midnight feel different from the pad, and how?"]
EX_NOTE = ("the pad has a slow attack and a long release, so it never starts or stops with a click; the pluck’s decay is shorter than its note, so it is silent before the next tick; "
           "the bass is low and round, so it sits under the pad")


# ================================================================ drawings (all in code, labels logged for the fit check)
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


def glyph(kind, cx, cy, w=200, h=70):
    """A small drawing inside a stage box, centred on (cx, cy): a wave, a low-pass curve, an ADSR shape, a decaying tone or an LFO wave."""
    x0, y0 = cx - w / 2, cy - h / 2
    st = 'fill="none" stroke="#000" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
    if kind == "saw":
        return f'<polyline points="{wave_pts("saw", x0, cy, w, h, 2)}" {st}/>'
    if kind == "sine":
        return f'<polyline points="{wave_pts("sine", x0, cy, w, h, 2)}" {st}/>'
    if kind == "lp":
        pts = []
        for i in range(0, 41):
            r = 10 ** (-1 + 2 * i / 40)                 # 0.1 .. 10 times the cutoff
            db = max(lp_db(r), -40)
            pts.append(f"{x0 + w * i / 40:.1f},{y0 + h * (-db / 40) * 0.9:.1f}")
        return f'<polyline points="{" ".join(pts)}" {st}/>'
    if kind == "adsr":
        pts = [(0, 1), (.15, 0), (.35, .4), (.7, .4), (1, 1)]
        return f'<polyline points="{" ".join(f"{x0 + u * w:.1f},{y0 + v * h:.1f}" for u, v in pts)}" {st}/>'
    if kind == "tone":
        pts = []
        for i in range(0, 81):
            u = i / 80
            envv = min(1, u / 0.08) * (1 - u) ** 1.5 if u < 1 else 0
            pts.append(f"{x0 + u * w:.1f},{cy - math.sin(2 * math.pi * 7 * u) * envv * h / 2:.1f}")
        return f'<polyline points="{" ".join(pts)}" {st}/>'
    raise ValueError(kind)


def chain_body(W=1560, name="chain"):
    """The signal chain: oscillator, filter, envelope, sound; an LFO that moves the cutoff; automation and macros under the chain."""
    out = []
    bw, bh, gap, top = 330, 250, 80, 20
    stages = [("OSCILLATOR", "saw", ["makes the pitch", "and the wave shape"]), ("FILTER", "lp", ["turns the highs", "down at the cutoff"]),
              ("ENVELOPE", "adsr", ["shapes the loudness", "over time"]), ("SOUND", "tone", ["one note, ready", "for the mixer"])]
    for i, (hd, gl, sub) in enumerate(stages):
        x = i * (bw + gap)
        out.append(f'<rect class="stage" x="{x}" y="{top}" width="{bw}" height="{bh}" rx="18" fill="{ACC_LIGHT if i % 2 == 0 else "#fff"}" stroke="#000" stroke-width="5"/>')
        out.append(D.t_(x + bw / 2, top + 66, hd, 38))
        D.lab(name + " heads", hd, 38, bw - 40)
        out.append(glyph(gl, x + bw / 2, top + 130, 210, 66))
        for k, s in enumerate(sub):
            out.append(D.t_(x + bw / 2, top + 196 + k * 30, s, 25, 600, "Source Sans 3"))
            D.lab(name + " subs", s, 25, bw - 40)
        if i < 3:
            out.append(arrow(x + bw + 10, top + 125, x + bw + gap - 10, top + 125))
    # LFO under the filter, with an arrow up
    lx, ly, lw, lh = bw + gap, 400, bw, 190
    out.append(f'<rect class="stage" x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="18" fill="#fff" stroke="#000" stroke-width="5"/>')
    out.append(D.t_(lx + lw / 2, ly + 56, "LFO", 38))
    out.append(glyph("sine", lx + lw / 2, ly + 108, 210, 50))
    out.append(D.t_(lx + lw / 2, ly + 164, "moves the cutoff, slowly", 25, 600, "Source Sans 3"))
    D.lab(name + " subs", "moves the cutoff, slowly", 25, lw - 40)
    out.append(arrow(lx + lw / 2, ly - 8, lx + lw / 2, top + bh + 12, 6, 18, ACCENT))
    # automation and macros: wide box under the envelope and the sound
    ax = 2 * (bw + gap)
    aw = 2 * bw + gap
    out.append(f'<rect class="stage" x="{ax}" y="{ly}" width="{aw}" height="{lh}" rx="18" fill="{ACC_LIGHT}" stroke="#000" stroke-width="5"/>')
    out.append(D.t_(ax + aw / 2, ly + 56, "AUTOMATION AND MACROS", 38))
    D.lab(name + " heads", "AUTOMATION AND MACROS", 38, aw - 40)
    for k, s in enumerate(["Any control can change over the bars you choose,", "and one macro knob can move several at once."]):
        out.append(D.t_(ax + aw / 2, ly + 108 + k * 34, s, 27, 600, "Source Sans 3"))
        D.lab(name + " subs", s, 27, aw - 40)
    return padded("".join(out), W, ly + lh + 4, 16)


def waves_body(W=1500, name="waves"):
    """Four waveform panels: sine, triangle, sawtooth, square, two cycles each, with what each contains."""
    out = []
    pw, ph, gap = 345, 280, 40
    items = [("SINE", "sine", ["1 harmonic", "the purest tone"]), ("TRIANGLE", "triangle", ["odd harmonics", "strength 1 ÷ n²"]),
             ("SAWTOOTH", "saw", ["all harmonics", "strength 1 ÷ n"]), ("SQUARE", "square", ["odd harmonics", "strength 1 ÷ n"])]
    for i, (hd, kind, sub) in enumerate(items):
        x = i * (pw + gap)
        out.append(f'<rect class="panel" x="{x}" y="0" width="{pw}" height="{ph}" rx="14" fill="#fff" stroke="#000" stroke-width="4"/>')
        out.append(D.t_(x + pw / 2, 52, hd, 34))
        D.lab(name + " heads", hd, 34, pw - 40)
        out.append(f'<line x1="{x + 30}" y1="140" x2="{x + pw - 30}" y2="140" stroke="#999" stroke-width="3" stroke-dasharray="8 8"/>')
        out.append(f'<polyline class="wave" points="{wave_pts(kind, x + 40, 140, pw - 80, 90, 2)}" fill="none" stroke="{ACCENT}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>')
        for k, s in enumerate(sub):
            out.append(D.t_(x + pw / 2, 228 + k * 30, s, 25, 600, "Source Sans 3"))
            D.lab(name + " subs", s, 25, pw - 40)
    W2 = 4 * pw + 3 * gap
    cap = "Two cycles of each wave. A harmonic is a pitch at a whole-number multiple of the note’s frequency."
    out.append(D.t_(W2 / 2, ph + 44, cap, 25, 600, "Source Sans 3"))
    D.lab(name + " cap", cap, 25, W2 - 20)
    return padded("".join(out), W2, ph + 60, 16)


def env_points(p, x0, y0, w, h, tmax):
    """The envelope polygon of patch p drawn to scale: time 0 to tmax across w, level 1 at the top (y0) and 0 at the bottom (y0 + h)."""
    A, D_, S, R, H = p["A"], p["D"], p["S"], p["R"], p["H"]
    end = env_end(p)
    pts = [(0, 0), (A, 1), (A + D_, S), (H, env_level(p, H)), (end, 0)]
    return [(x0 + float(t) / float(tmax) * w, y0 + h * (1 - float(v))) for t, v in pts]


def adsr_body(p=None, W=1500, name="adsr"):
    """The pad's ADSR drawn to scale (0 to 5.5 s) with attack, decay, sustain and release marked, key down and key up, and a seconds axis."""
    p = p or PT["PAD"]
    out = []
    x0, y0, w, h = 130, 90, 1220, 320
    tmax = env_end(p)
    pts = env_points(p, x0, y0, w, h, tmax)
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    out.append(f'<line x1="{x0}" y1="{y0 + h}" x2="{x0 + w}" y2="{y0 + h}" stroke="#000" stroke-width="4"/>')
    for s_ in range(0, int(tmax) + 1):
        x = x0 + s_ / float(tmax) * w
        out.append(f'<line x1="{x:.1f}" y1="{y0 + h}" x2="{x:.1f}" y2="{y0 + h + 14}" stroke="#000" stroke-width="4"/>')
        out.append(D.t_(x, y0 + h + 46, f"{s_} s", 26, 600, "Source Sans 3"))
    out.append(D.t_(x0 + w, y0 + h + 46, f"{fmt(tmax)} s", 26, 700, "Oswald", anchor="middle", fill_=ACCENT))
    out.append(f'<line x1="{x0 + w:.1f}" y1="{y0 + h}" x2="{x0 + w:.1f}" y2="{y0 + h + 14}" stroke="{ACCENT}" stroke-width="4"/>')
    for lvl, txt in ((1, "100%"), (0, "0%")):
        out.append(D.t_(x0 - 14, y0 + h * (1 - lvl) + 9, txt, 26, 600, "Source Sans 3", anchor="end"))
    sy = y0 + h * (1 - float(p["S"]))
    out.append(f'<polygon class="env" points="{x0},{y0 + h} {poly}" fill="{ACC_LIGHT}" stroke="#000" stroke-width="7" stroke-linejoin="round"/>')
    # key down and key up
    for tt, lbl, anc in ((0, "KEY DOWN", "start"), (p["H"], "KEY UP", "middle")):
        x = x0 + float(tt) / float(tmax) * w
        out.append(f'<line x1="{x:.1f}" y1="{y0 - 22}" x2="{x:.1f}" y2="{y0 + h}" stroke="{ACCENT}" stroke-width="4" stroke-dasharray="10 8"/>')
        out.append(D.t_(x + (6 if anc == "start" else 0), y0 - 34, lbl + (f" · {fmt(tt)} s" if tt else ""), 26, 700, "Oswald", anchor=anc, fill_=ACCENT))
    D.span(name + " keys", "k", "KEY DOWN", 26, x0 + 6, "start", 0, 1e9)
    D.span(name + " keys", "k", f"KEY UP · {fmt(p['H'])} s", 26, x0 + float(p["H"] / tmax) * w, "middle", 0, 1e9)
    # segment labels under the axis, with brackets
    segs = [("A", 0, p["A"], f"ATTACK {fmt(p['A'])} s"), ("D", p["A"], p["A"] + p["D"], f"DECAY {fmt(p['D'])} s"),
            ("S", p["A"] + p["D"], p["H"], f"SUSTAIN LEVEL {pct(p['S'])}"), ("R", p["H"], env_end(p), f"RELEASE {fmt(p['R'])} s")]
    by = y0 + h + 92
    for k, (ltr, a, b, txt) in enumerate(segs):
        xa, xb = x0 + float(a / tmax) * w, x0 + float(b / tmax) * w
        out.append(f'<line x1="{xa + 6:.1f}" y1="{by - 22}" x2="{xb - 6:.1f}" y2="{by - 22}" stroke="#000" stroke-width="4"/>')
        out.append(f'<line x1="{xa + 6:.1f}" y1="{by - 34}" x2="{xa + 6:.1f}" y2="{by - 10}" stroke="#000" stroke-width="4"/>')
        out.append(f'<line x1="{xb - 6:.1f}" y1="{by - 34}" x2="{xb - 6:.1f}" y2="{by - 10}" stroke="#000" stroke-width="4"/>')
        out.append(D.t_((xa + xb) / 2, by + 20, ltr, 36, 700, "Oswald", fill_=ACCENT))
        if k == 0:
            out.append(D.t_(xa + 6, by + 62, txt, 26, 700, "Oswald", anchor="start"))
            D.span(name + " segs", "s", txt, 26, xa + 6, "start", 0, 1e9)
        elif k == 1:
            out.append(D.t_(xa + 6, by + 62, txt, 26, 700, "Oswald", anchor="start"))
            D.span(name + " segs", "s", txt, 26, xa + 6, "start", 0, 1e9)
        else:
            out.append(D.t_((xa + xb) / 2, by + 62, txt, 26, 700, "Oswald"))
            D.span(name + " segs", "s", txt, 26, (xa + xb) / 2, "middle", 0, 1e9)
    # the sustain line label, inside the plot
    out.append(f'<line x1="{x0 + float((p["A"] + p["D"]) / tmax) * w:.1f}" y1="{sy:.1f}" x2="{x0 + float(p["H"] / tmax) * w:.1f}" y2="{sy:.1f}" stroke="#000" stroke-width="3" stroke-dasharray="3 9"/>')
    return padded("".join(out), 1400, by + 90, 16)


def env3_body(W=1500, name="env3"):
    """The three patches' envelopes, each to its own time scale (0 to the end of the sound), side by side."""
    out = []
    pw, ph, gap = 460, 200, 60
    for i, p in enumerate(PATCHES):
        x = i * (pw + gap)
        end = env_end(p)
        out.append(D.t_(x + pw / 2, 28, p["role"], 34))
        D.lab(name + " heads", p["role"], 34, pw)
        x0, y0, w, h = x + 14, 54, pw - 28, ph - 54
        pts = env_points(p, x0, y0, w, h, end)
        poly = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
        out.append(f'<line x1="{x0}" y1="{y0 + h}" x2="{x0 + w}" y2="{y0 + h}" stroke="#000" stroke-width="4"/>')
        out.append(f'<polygon class="env" points="{x0},{y0 + h} {poly}" fill="{ACC_LIGHT}" stroke="#000" stroke-width="6" stroke-linejoin="round"/>')
        out.append(D.t_(x0, y0 + h + 36, "0", 26, 600, "Source Sans 3", anchor="start"))
        out.append(D.t_(x0 + w, y0 + h + 36, f"{secs(end).rstrip('0').rstrip('.')} s", 26, 700, "Oswald", anchor="end", fill_=ACCENT))
        cap = f"A {ms(p['A'])} · D {ms(p['D'])} · S {pct(p['S'])} · R {ms(p['R'])}"
        out.append(D.t_(x + pw / 2, ph + 74, cap, 25, 600, "Source Sans 3"))
        D.lab(name + " caps", cap, 25, pw)
    W2 = 3 * pw + 2 * gap
    cap = "Each envelope is drawn to its own time scale, from key down to the end of the sound."
    out.append(D.t_(W2 / 2, ph + 128, cap, 25, 600, "Source Sans 3"))
    D.lab(name + " cap", cap, 25, W2)
    return padded("".join(out), W2, ph + 144, 16)


def ms(t):
    """A time as milliseconds below one second and seconds from one second: 2 ms, 200 ms, 0.8 s."""
    t = Fraction(t)
    return f"{fmt(t * 1000)} ms" if t < 1 else f"{fmt(t)} s"


def filter_body(W=1500, name="filter"):
    """A low-pass curve on a log frequency axis: example cutoff 1000 Hz, flat below it and 12 dB lower for every octave above; a dashed curve shows resonance."""
    out = []
    x0, y0, w, h = 150, 30, 1240, 400
    top_db, bot_db = 15, -45
    fc = 1000.0

    def X(f):
        return x0 + w * (math.log10(f) - 2) / 2

    def Y(db):
        return y0 + h * (top_db - db) / (top_db - bot_db)
    for db in (0, -12, -24, -36):
        out.append(f'<line x1="{x0}" y1="{Y(db):.1f}" x2="{x0 + w}" y2="{Y(db):.1f}" stroke="{"#000" if db == 0 else "#bbb"}" stroke-width="{3 if db == 0 else 2}"/>')
        out.append(D.t_(x0 - 14, Y(db) + 9, f"{db} dB".replace("-", "−"), 26, 600, "Source Sans 3", anchor="end"))
    for f_, lbl in ((100, "100 Hz"), (1000, "1,000 Hz"), (10000, "10,000 Hz")):
        out.append(f'<line x1="{X(f_):.1f}" y1="{y0}" x2="{X(f_):.1f}" y2="{y0 + h}" stroke="#ddd" stroke-width="2"/>')
        out.append(D.t_(min(max(X(f_), x0 + 60), x0 + w - 60), y0 + h + 40, lbl, 26, 600, "Source Sans 3"))
    pts, rpts = [], []
    for i in range(0, 241):
        f = 10 ** (2 + 2 * i / 240)
        r = f / fc
        pts.append(f"{X(f):.1f},{Y(max(lp_db(r), bot_db + 2)):.1f}")
        q = 4.0
        mag = 1 / math.sqrt((1 - r * r) ** 2 + (r / q) ** 2)
        rpts.append(f"{X(f):.1f},{Y(max(min(20 * math.log10(mag), top_db - 1.5), bot_db + 2)):.1f}")
    out.append(f'<polyline class="curve" points="{" ".join(rpts)}" fill="none" stroke="{ACCENT}" stroke-width="6" stroke-dasharray="16 10" stroke-linejoin="round"/>')
    out.append(f'<polyline class="curve" points="{" ".join(pts)}" fill="none" stroke="#000" stroke-width="8" stroke-linejoin="round"/>')
    out.append(f'<line x1="{X(fc):.1f}" y1="{y0 - 6}" x2="{X(fc):.1f}" y2="{y0 + h}" stroke="{ACCENT}" stroke-width="4" stroke-dasharray="10 8"/>')
    out.append(f'<circle cx="{X(fc):.1f}" cy="{Y(lp_db(1)):.1f}" r="12" fill="#fff" stroke="#000" stroke-width="5"/>')
    out.append(D.t_(X(fc) + 16, y0 + h - 16, "CUTOFF", 28, 700, "Oswald", anchor="start", fill_=ACCENT))
    out.append(D.t_(x0 + 20, y0 + 78, "PASSED", 30, 700, "Oswald", anchor="start"))
    out.append(D.t_(X(fc) + 300, y0 + 150, "TURNED DOWN", 30, 700, "Oswald", anchor="start"))
    out.append(D.t_(X(fc) - 26, Y(-3) + 56, "−3 dB at the cutoff", 25, 600, "Source Sans 3", anchor="end"))
    D.lab(name + " in-plot", "−3 dB at the cutoff", 25, 300)
    out.append(D.t_(x0 + w - 12, y0 + 38, "dashed: with resonance", 25, 600, "Source Sans 3", anchor="end", fill_=ACCENT))
    D.lab(name + " in-plot", "dashed: with resonance", 25, 330)
    cap = "An example low-pass with a cutoff of 1,000 Hz: 12 dB lower for each octave above it. Real filters differ."
    out.append(D.t_((x0 + w) / 2 + 40, y0 + h + 92, cap, 25, 600, "Source Sans 3"))
    D.lab(name + " cap", cap, 25, 1300)
    return padded("".join(out), x0 + w + 6, y0 + h + 110, 16)


def lfo_body(W=1500, name="lfo"):
    """An LFO of one cycle per bar over two bars: the LFO wave on top, the cutoff it makes below, with the period marked."""
    out = []
    x0, w = 220, 1180
    barw = w / 2
    # bar lines and numbers
    for b in range(3):
        x = x0 + b * barw
        out.append(f'<line x1="{x:.1f}" y1="64" x2="{x:.1f}" y2="470" stroke="#000" stroke-width="4"/>')
    for b in range(2):
        out.append(D.t_(x0 + b * barw + barw / 2, 40, f"BAR {b + 1}", 28, 700, "Oswald"))
    for k in range(9):
        x = x0 + k * barw / 4
        out.append(f'<line x1="{x:.1f}" y1="64" x2="{x:.1f}" y2="{80 if k % 4 else 90}" stroke="#000" stroke-width="3"/>')
    # lane 1: the LFO
    out.append(D.t_(20, 148, "LFO", 32, 700, "Oswald", anchor="start"))
    out.append(f'<line x1="{x0}" y1="160" x2="{x0 + w}" y2="160" stroke="#999" stroke-width="3" stroke-dasharray="8 8"/>')
    out.append(f'<polyline class="lfo" points="{wave_pts("sine", x0, 160, w, 110, 2)}" fill="none" stroke="#000" stroke-width="7" stroke-linejoin="round"/>')
    # the period
    out.append(f'<line x1="{x0}" y1="262" x2="{x0 + barw:.1f}" y2="262" stroke="{ACCENT}" stroke-width="5"/>')
    out.append(f'<line x1="{x0}" y1="250" x2="{x0}" y2="274" stroke="{ACCENT}" stroke-width="5"/><line x1="{x0 + barw:.1f}" y1="250" x2="{x0 + barw:.1f}" y2="274" stroke="{ACCENT}" stroke-width="5"/>')
    pt = "ONE CYCLE = 1 BAR = 2 s AT 120 BPM = 0.5 Hz"
    out.append(D.t_(x0 + barw / 2, 306, pt, 28, 700, "Oswald", fill_=ACCENT))
    D.lab(name + " period", pt, 28, barw - 20)
    # lane 2: the cutoff it makes
    out.append(D.t_(20, 400, "CUTOFF", 32, 700, "Oswald", anchor="start"))
    out.append(f'<line x1="{x0}" y1="400" x2="{x0 + w}" y2="400" stroke="#999" stroke-width="3" stroke-dasharray="8 8"/>')
    out.append(f'<polyline class="lfo" points="{wave_pts("sine", x0, 400, w, 110, 2)}" fill="none" stroke="{ACCENT}" stroke-width="7" stroke-linejoin="round"/>')
    out.append(D.t_(x0 + w - 4, 366 - 36, "OPENS", 26, 700, "Oswald", anchor="end"))
    out.append(D.t_(x0 + w - 4, 480 + 10, "CLOSES", 26, 700, "Oswald", anchor="end"))
    cap = "Dashed line: the cutoff you set. Depth sets how far it moves; rate sets how fast."
    out.append(D.t_(x0 + w / 2, 540, cap, 25, 600, "Source Sans 3"))
    D.lab(name + " cap", cap, 25, w)
    return padded("".join(out), x0 + w + 6, 560, 16)


def map_body(W=1600, name="map"):
    """The 16-bar map: bar numbers, the three sections, a lane for each patch and one for the filter automation, midnight marked, time under the bars."""
    out = []
    lx, w = 270, 1290
    bw = w / BARS

    def X(bar_pos):                              # bar_pos 0-based, in bars
        return lx + bar_pos * bw
    out.append(D.t_(X(MIDNIGHT_BAR - 1), 28, f"MIDNIGHT · {fmt(beat_time(BPM, MIDNIGHT_IDX))} s", 28, 700, "Oswald", fill_=ACCENT))
    D.lab(name + " midnight", f"MIDNIGHT · {fmt(beat_time(BPM, MIDNIGHT_IDX))} s", 28, 330)
    for b in range(BARS):
        out.append(D.t_(X(b) + bw / 2, 82, str(b + 1), 26, 700, "Oswald"))
    # sections
    fills = {"LAST NIGHT": ("#000", "#fff"), "COUNTDOWN": (ACC_LIGHT, "#000"), "MIDNIGHT": (ACCENT, "#fff")}
    for nm, a, b in SECTIONS:
        fl, tc = fills[nm]
        out.append(f'<rect class="sect" x="{X(a - 1) + 2:.1f}" y="100" width="{(b - a + 1) * bw - 4:.1f}" height="46" rx="8" fill="{fl}" stroke="#000" stroke-width="3.5"/>')
        out.append(D.t_(X(a - 1) + (b - a + 1) * bw / 2, 133, nm, 26, 700, "Oswald", fill_=tc))
        D.lab(name + " sects", nm, 26, (b - a + 1) * bw - 16)
    lane_y = {"PAD": 170, "PLUCK": 256, "BASS": 342, "AUTOMATION": 452}
    lh = 66
    for ln, _, _ in LANES:
        y = lane_y[ln]
        out.append(f'<rect x="{lx}" y="{y}" width="{w}" height="{lh}" fill="#f6f6f6" stroke="#bbb" stroke-width="2"/>')
        lbl = ln if ln != "AUTOMATION" else "FILTER AUTOMATION"
        out.append(D.t_(20, y + 44, lbl, 28 if ln != "AUTOMATION" else 22, 700, "Oswald", anchor="start"))
        D.lab(name + " lanes", lbl, 28 if ln != "AUTOMATION" else 22, lx - 40)
    for b in range(BARS + 1):
        out.append(f'<line x1="{X(b):.1f}" y1="150" x2="{X(b):.1f}" y2="{lane_y["AUTOMATION"] + lh}" stroke="#ddd" stroke-width="2"/>')
    out.append(f'<line x1="{X(MIDNIGHT_BAR - 1):.1f}" y1="56" x2="{X(MIDNIGHT_BAR - 1):.1f}" y2="{lane_y["AUTOMATION"] + lh + 10}" stroke="{ACCENT}" stroke-width="5" stroke-dasharray="12 8"/>')
    # the pad: 8 blocks of 2 bars
    for k in range(8):
        out.append(f'<rect class="padblk" x="{X(2 * k) + 4:.1f}" y="{lane_y["PAD"] + 8}" width="{2 * bw - 8:.1f}" height="{lh - 16}" rx="8" fill="{ACC_LIGHT}" stroke="#000" stroke-width="3.5"/>')
    # the pluck: ten countdown ticks and the midnight pattern
    for k, i in enumerate(COUNT_IDX):
        cx = X(i / BEATS_BAR) + bw / 8
        out.append(f'<circle class="tick" cx="{cx:.1f}" cy="{lane_y["PLUCK"] + lh / 2}" r="6" fill="#000" stroke="#000" stroke-width="3"/>')
    out.append(f'<rect class="plkblk" x="{X(MIDNIGHT_BAR - 1) + 4:.1f}" y="{lane_y["PLUCK"] + 8}" width="{(BARS - MIDNIGHT_BAR + 1) * bw - 8:.1f}" height="{lh - 16}" rx="8" fill="#fff" stroke="#000" stroke-width="3.5" stroke-dasharray="14 8"/>')
    out.append(D.t_(X(MIDNIGHT_BAR - 1) + (BARS - MIDNIGHT_BAR + 1) * bw / 2, lane_y["PLUCK"] + 44, "your own pluck pattern", 26, 600, "Source Sans 3"))
    D.lab(name + " in lanes", "your own pluck pattern", 26, (BARS - MIDNIGHT_BAR + 1) * bw - 30)
    # the bass: one note per bar from midnight
    for b in range(MIDNIGHT_BAR - 1, BARS):
        out.append(f'<rect class="bassnote" x="{X(b) + 6:.1f}" y="{lane_y["BASS"] + 14}" width="{bw / 4 - 2:.1f}" height="{lh - 28}" rx="5" fill="#000"/>')
    # the automation ramp
    a0, a1 = X(SWEEP_FROM_BAR - 1), X(SWEEP_TO_BAR)
    out.append(f'<polygon points="{a0:.1f},{lane_y["AUTOMATION"] + lh - 8} {a1:.1f},{lane_y["AUTOMATION"] + 10} {a1:.1f},{lane_y["AUTOMATION"] + lh - 8}" fill="{ACC_LIGHT}" stroke="none"/>')
    out.append(f'<line class="ramp" x1="{a0:.1f}" y1="{lane_y["AUTOMATION"] + lh - 8}" x2="{a1:.1f}" y2="{lane_y["AUTOMATION"] + 10}" stroke="#000" stroke-width="7" stroke-linecap="round"/>')
    out.append(D.t_(a0 - 14, lane_y["AUTOMATION"] + 44, f"{SWEEP_LO} Hz", 26, 700, "Oswald", anchor="end"))
    D.lab(name + " ramp", f"{SWEEP_LO} Hz", 26, 140)
    out.append(D.t_(a1 - 10, lane_y["AUTOMATION"] - 12, f"{SWEEP_HI} Hz", 26, 700, "Oswald", anchor="end"))
    # seconds under the bars
    sy = lane_y["AUTOMATION"] + lh + 56
    for b in (0, 4, 8, 12, 16):
        x = X(b)
        out.append(f'<line x1="{x:.1f}" y1="{sy - 34}" x2="{x:.1f}" y2="{sy - 20}" stroke="#000" stroke-width="4"/>')
        t_ = fmt(beat_time(BPM, b * BEATS_BAR))
        out.append(D.t_(min(max(x, lx + 30), lx + w - 30), sy + 4, f"{t_} s", 26, 600, "Source Sans 3"))
    cap = "At 120 BPM every bar is 2 seconds: the 16 bars last 32 seconds. The ten dots are the countdown, 10 down to 1."
    out.append(D.t_(lx + w / 2, sy + 52, cap, 25, 600, "Source Sans 3"))
    D.lab(name + " cap", cap, 25, w)
    return padded("".join(out), lx + w + 6, sy + 70, 16)


def hero_body():
    """The cover art, drawn in code: three starbursts, a sawtooth wave, an ADSR shape and a ten-dot countdown. Geometric only: no real-world objects."""
    out = []
    W = 1000

    def burst(cx, cy, r, n=16, fill_dots=True):
        s = ""
        for k in range(n):
            a = 2 * math.pi * k / n
            r0, r1 = r * 0.30, r * (1.0 if k % 2 == 0 else 0.68)
            s += (f'<line x1="{cx + r0 * math.cos(a):.1f}" y1="{cy + r0 * math.sin(a):.1f}" x2="{cx + r1 * math.cos(a):.1f}" y2="{cy + r1 * math.sin(a):.1f}" '
                  f'stroke="#000" stroke-width="12" stroke-linecap="round"/>')
            if k % 2 == 0 and fill_dots:
                s += f'<circle cx="{cx + (r1 + 28) * math.cos(a):.1f}" cy="{cy + (r1 + 28) * math.sin(a):.1f}" r="11" fill="{ACCENT}" stroke="#000" stroke-width="5"/>'
        s += f'<circle cx="{cx}" cy="{cy}" r="{r * 0.16:.1f}" fill="{ACCENT}" stroke="#000" stroke-width="7"/>'
        return s
    out.append(burst(230, 190, 120))
    out.append(burst(500, 140, 100, 12))
    out.append(burst(770, 200, 130))
    # the sawtooth wave across the middle
    out.append(f'<polyline points="{wave_pts("saw", 70, 480, 860, 140, 4)}" fill="none" stroke="#000" stroke-width="14" stroke-linejoin="round" stroke-linecap="round"/>')
    # an ADSR shape under it
    ex0, ey0, ew, eh = 120, 590, 760, 190
    p = PT["PAD"]
    pts = env_points(p, ex0, ey0, ew, eh, env_end(p))
    poly = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    out.append(f'<polygon points="{ex0},{ey0 + eh} {poly}" fill="{ACC_LIGHT}" stroke="#000" stroke-width="12" stroke-linejoin="round"/>')
    # the ten-dot countdown
    for k in range(10):
        cx = 100 + k * 88.9
        last = k == 9
        out.append(f'<circle cx="{cx:.1f}" cy="860" r="{18 - 1.0 * k:.1f}" fill="{ACCENT if last else "#fff"}" stroke="#000" stroke-width="6"/>')
    return padded("".join(out), W, 900, 22)


DRAWINGS = {"hero": hero_body, "chain": lambda: chain_body(1560, "chain deck"), "waves": lambda: waves_body(1500, "waves deck"), "adsr": lambda: adsr_body(PT["PAD"], 1500, "adsr deck"),
            "filter": lambda: filter_body(1500, "filter deck"), "lfo": lambda: lfo_body(1500, "lfo deck"), "map": lambda: map_body(1600, "map deck")}
DRAWING_PX = {"hero": 1340, "chain": 2000, "waves": 2000, "adsr": 2000, "filter": 2000, "lfo": 2000, "map": 2000}
SIDE = {"chain": ["Oscillator, filter, envelope: the sound", "An LFO and automation move it"],
        "waves": ["Brighter waves have more harmonics", "A saw has all, a square only the odd"],
        "adsr": ["Pad: 0.8 s, 0.6 s, 70%, 1.5 s", "It is silent again at 5.5 seconds"],
        "filter": ["Cutoff: where the highs start to turn down", "Resonance adds a bump at the cutoff"],
        "lfo": ["One cycle per bar is 2 seconds at 120 BPM", "The cutoff opens and closes in a loop"],
        "map": ["16 bars at 120 BPM last 32 seconds", "Midnight arrives at 18 seconds, bar 10"]}
# extra drawings used on pages only, rendered alone on a transparent ground by --check as well
PAGE_DRAWINGS = {"chain-page": lambda: chain_body(1560, "chain page"), "waves-page": lambda: waves_body(1500, "waves page"), "adsr-page": lambda: adsr_body(PT["PAD"], 1500, "adsr page"),
                 "env3-page": lambda: env3_body(1500, "env3 page"), "filter-page": lambda: filter_body(1500, "filter page"), "lfo-page": lambda: lfo_body(1500, "lfo page"),
                 "map-page": lambda: map_body(1600, "map page")}


def label_extras():
    for k, fn in PAGE_DRAWINGS.items():
        fn()


# ================================================================ intro deck: (class, kind, title, body, speaker notes)
SLIDES = [
    (1, "title", "New Year, New Sound", "Three patches, sixteen bars",
     "Class 1, the first minute. No audio is included in this deck. Open with the idea: you will design three synth patches from an initialized starting point, a warm pad, a pluck and a bass, "
     "and use them in a 16-bar countdown piece. Nobody needs to read music, and no existing recording or piece is used."),
    (1, "listen", "Hear the sounds", "Think, then share|Teacher: read aloud, no audio plays. A soft, wide sound fades in slowly and glows. A short, bright tick sounds ten times. A deep, round note lands on the last beat.|"
     "How would you describe each sound in three words?|What would you change to make the first one brighter?|Which sound should arrive at midnight?",
     "Read the scene aloud slowly and ask the three questions. Take a few answers. Nothing is played from a speaker. Students will say things like warm, dark or sharp. Write their words on the board. "
     "The project turns each word into a control with a number attached: a wave, a cutoff, an envelope and a rate."),
    (1, "bullets", "What is New Year, New Sound?", "Design three synth patches: a pad, a pluck and a bass|Start each from an init patch|Set the wave, the filter, the envelope and an LFO|Use all three in 16 bars at 120 BPM",
     "The project in four lines. Every student designs three synth patches in Alchemy (or Retro Synth), starting from an initialized patch, and backs every setting with a number. They then write a 16-bar piece at 120 BPM "
     "that uses all three, with a ten-to-one pluck countdown, a bass that arrives at midnight and one filter automation move. No audio ships: students make every sound."),
    (1, "days", "Three classes", "",
     "The shape of the project. Class 1: hook, the signal chain, the oscillator, the pitch math and the filter. Class 2: the envelope, the LFO and building all three patches in Logic Pro. "
     "Class 3: the 16 bars, macro and automation, the mix, presentations and reflection. The badge on this slide reads Classes 1 to 3 because it covers all three. With two classes, do the init patch, "
     "the waves and the filters in Class 1 and the rest in Class 2; with four, add a day for presentations. Hand out the timing page now."),
    (1, "pic", "From init patch to sound", "chain",
     f"Class 1. Four stages and one mover. The oscillator makes the raw wave and sets the pitch, the filter turns the highs down at the cutoff, the envelope shapes the loudness over time, and the result is one note ready for the mixer. "
     f"An LFO is a slow wave that moves another control, here the cutoff. Automation and macros are covered in Class 3. An init patch is a plain starting sound with one oscillator and nothing else switched on. The quick reference is on page {pg('logicref')}."),
    (1, "pic", "The oscillator: four waves", "waves",
     f"Class 1. Four wave shapes, two cycles each. A sine has one harmonic. A triangle has the odd harmonics, each at 1 over n squared. A sawtooth has every harmonic, each at 1 over n. A square has the odd harmonics, each at 1 over n. "
     f"More harmonics make a brighter sound. The pad and the bass use sawtooth waves, and the pluck uses a square wave. We checked these strengths by generating each wave and taking its Fourier transform. The oscillator page is page {pg('osc')}."),
    (1, "bullets", "The pitch math", "Frequency = 440 × 2 to the power of (n − 69) ÷ 12|n is the MIDI note number; A4 is 69|Each octave up doubles the frequency|A1 = 55 Hz, A2 = 110 Hz, A3 = 220 Hz, A4 = 440 Hz",
     f"Class 1. Equal temperament with A4 at 440 Hz: f = 440 × 2^((n − 69) ÷ 12). Each 12 notes is an octave and doubles the frequency, so A1 is 55, A2 is 110, A3 is 220 and A4 is 440. The kit's notes: A1 55.00, E2 82.41, A2 110.00, E3 164.81, A3 220.00, C4 261.63, A4 440.00 and E5 659.26 Hz. "
     f"The time one wave cycle lasts is 1000 ÷ f milliseconds: 18.18 ms at 55 Hz. The table is on page {pg('osc')}."),
    (1, "pic", "The filter and the cutoff", "filter",
     f"Class 1. A low-pass filter lets low frequencies through and turns the highs down above the cutoff. This is an example with a cutoff of 1,000 Hz and a 12 dB per octave slope: at the cutoff the level is 3 dB down, one octave above it 12.3 dB down, two octaves 24.1 dB down and three 36.1 dB down. "
     f"The dashed line shows what resonance does: a bump at the cutoff. Real filters have different slopes, so treat the numbers as an example. Each doubling of the cutoff frequency is one octave. The filter page is page {pg('filter')}."),
    (2, "pic", "The envelope: ADSR", "adsr",
     f"Class 2. The pad's envelope drawn to scale. Key down starts the attack: the level rises to 100% in 0.8 seconds. The decay takes 0.6 seconds to fall to the sustain level, 70%, which holds while the key is down. "
     f"Key up is at 4 seconds, two bars at 120 BPM. The release then falls to zero over 1.5 seconds, so the sound is gone at 5.5 seconds. Every segment is drawn as a straight line; the controls may curve them. The envelope page is page {pg('env')}."),
    (2, "bullets", "The envelope in seconds", "Time to peak = the attack|Time to the sustain level = attack + decay|The sound ends at key-up + release|Pluck: silent at 0.202 s, so it ends at key-up",
     f"Class 2. Three numbers answer most questions. The pad peaks at 0.8 s, reaches its sustain level at 0.8 + 0.6 = 1.4 s and ends at 4 + 1.5 = 5.5 s. The pluck peaks at 0.002 s and is already at zero at 0.002 + 0.2 = 0.202 s, before its key goes up at 0.25 s, "
     f"so it has no audible release. The bass peaks at 0.005 s, reaches 80% at 0.205 s, is released at 0.5 s and ends at 0.6 s. The envelope page is page {pg('env')}."),
    (2, "pic", "The LFO", "lfo",
     f"Class 2. An LFO is a low-frequency oscillator: a wave too slow to hear as a pitch, used to move another control. Here it moves the pad's cutoff once per bar. One bar at 120 BPM is 2 seconds, so the rate is 0.5 Hz (1 divided by the period). "
     f"Depth sets how far the cutoff moves, and rate sets how fast. If your synth can sync the rate to the tempo, choose a note value. The LFO page is page {pg('lfo')}."),
    (2, "steps", "Build a patch in Logic", "Add a Software Instrument track and choose Alchemy or Retro Synth|Open an init patch, or the simplest preset your version has|Choose a wave and play the note from your card|Set the cutoff, then type the four envelope values|Add the LFO to the cutoff and save the patch",
     f"Class 2. Demonstrate on the projector. Add a Software Instrument track and choose Alchemy or Retro Synth in the Instrument slot. Look for an init or default patch; if your version has none, open the simplest preset and switch off what you did not choose. "
     f"Then follow the card: wave, cutoff, envelope, LFO. Where a control is in milliseconds, 1000 ms is 1 second. Labels and controls move between versions, so the quick reference on page {pg('logicref')} hedges where versions differ."),
    (2, "bullets", "Three patches, three jobs", "Pad: sawtooth, 1200 Hz, slow attack|Pluck: square, 3000 Hz, 200 ms decay|Bass: sawtooth, 500 Hz, 80% sustain|Three waves, cutoffs and shapes",
     f"Class 2. The worked example's three patches, side by side. The pad is sawtooth with a 1200 Hz cutoff and a slow, soft envelope. The pluck is a square wave with a 3000 Hz cutoff and a very short decay. The bass is a sawtooth with a 500 Hz cutoff and a steady 80% sustain. "
     f"Students build their own, so they will differ. The patch cards are on page {pg('patch')} and the worked example on page {pg('example')}."),
    (3, "pic", "Sixteen bars to midnight", "map",
     f"Class 3. A 16-bar plan at 120 BPM, 2 seconds a bar, 32 seconds in all. Bars 1 to 6 are the last night: the pad alone. Bars 7 to 9 are the countdown: ten plucks, one on each beat, from bar 7 beat 3 to bar 9 beat 4, 13 to 17.5 seconds. "
     f"Midnight is bar 10 beat 1, 18 seconds in, where the bass arrives. Bars 13 to 16 open the pad's cutoff from 600 Hz to 4800 Hz. The map is on page {pg('arrange')}."),
    (3, "bullets", "Macro and automation", "Automation: draw a change of a control over time|Open the pad’s cutoff over bars 13 to 16|600, 1200, 2400, 4800 is 3 octaves|A macro is one knob linked to more than one control",
     f"Class 3. Automation is a drawn or recorded change of a control over time. The model sweep opens the pad's cutoff over bars 13 to 16, which is 8 seconds, from 600 Hz to 4800 Hz. Each doubling is one octave, so 600, 1200, 2400, 4800 is 3 octaves, log base 2 of 8. "
     f"A macro is one knob linked to more than one control; Alchemy has performance controls for this if your version has them. Mix: keep the pad quiet so the pluck and the bass can be heard. The automation page is page {pg('auto')}."),
    (3, "bullets", "Mix: keep every part clear", "Set the pad first, then add the pluck and the bass|Keep the pad quieter than the other two|Leave the master below 0 dBFS with room to spare|Solo two patches at a time to hear where they meet",
     f"Class 3. Set the pad first, because it is there from bar 1, then bring in the pluck and the bass. The pad is wide and long, so keep it quiet enough that the pluck and the bass can be heard. "
     f"Leave plenty of headroom on the master and keep the peak below 0 dBFS. The mix checklist is on page {pg('auto')}, and the quick reference is page {pg('logicref')}."),
    (3, "check", "What you turn in", "Bounced .mp3 or .wav, 16 bars, 32 seconds|Zipped .logicx project|Named: Your Name – New Year, New Sound|Three patch cards and the timing page|Reflection page|Rubric self-score and three questions",
     "Class 3. The submission checklist, shortened to fit the slide. Show where students hand in. The file name is Your Name, then New Year, New Sound. Check the length before students bounce: "
     "the bounce should run all 16 bars, which is 32 seconds at 120 BPM; the timing page shows how long it is at other tempos."),
    (3, "rubric", "How it’s scored", "",
     "The rubric: five categories, each scored 1 to 5, for a total out of 25. Students score themselves first; the final grade is the average of their score and yours. "
     "The slide reads the 5 column of each category aloud. Hand out the rubric page so students can self-score before they present."),
    (3, "bullets", "Presentation day", "Play your piece from the top|Point out each patch as it enters|Your three questions for classmates|Answer at least 2 of each classmate’s questions",
     "Class 3, presentations. Each student plays the piece and points out each patch as it enters, the countdown, midnight and the filter opening, with the bar number. Students write three "
     "questions they want classmates to answer, and answer at least two of each classmate's. Ask the class which patch was easiest to hear and which was hardest."),
    (3, "closer", "One last thing…", "Start from nothing.|Change one control at a time.|Write the numbers down.|Then let midnight arrive.",
     "Close with the listening day: play a piece and ask the class whether they could hear each patch enter and the cutoff open. A patch that nobody can describe in three words is a patch that was planned. "
     "Ask a few students which control did the most for their sound. No audio is included in this resource; the sounds are the students' own."),
]
SHOTS1 = [("pacing", "Pacing guide", "3 class periods, slide by slide"), ("env", "Envelopes", "three ADSR shapes, to scale"),
          ("arrange", "16-bar map", "ten plucks, midnight at 18 s")]
SHOTS2 = [1, 5, 6, 8, 9, 14]
SHOTS3 = [("timing", "Timing math"), ("osc", "Oscillator"), ("filter", "Filter"), ("env", "Envelope"), ("lfo", "LFO"), ("patch", "Patch cards"), ("arrange", "16-bar map"), ("auto", "Automation")]
PREVIEW_PICKS = ["pacing", "env", "patch", "arrange"]

COVER_A = "Design three synth patches"
COVER_C = "Logic Pro · Alchemy · 120 BPM · 16 bars"
PDF_COVER = dict(a=30, b=54, c=17, art=5.2)
SQ_COVER = dict(a=40, b=150, c=28, art=500, gap=18)
SQ_B_LINES = ["New Year,", "New Sound"]
SQ_SUB = "3 class periods · pad, pluck and bass in 16 bars"
SQ_HEADS = {1: ("Ready to teach Monday", 76, "Pacing, patch cards, 16-bar map and the /25 rubric in one PDF", 28),
            2: ("Intro deck included", 76, f"{len(SLIDES)} editable slides (.pptx + PDF) with speaker notes on every slide", 28),
            3: ("Everything inside", 72, "Timing math, filters, envelopes, LFO and automation", 28)}
SQ_BANDS = {1: "120 BPM <em>·</em> three patches <em>·</em> 16 bars",
            2: "Oscillator <em>·</em> filter <em>·</em> envelope <em>·</em> LFO",
            3: f"{len(PLAN)} pages <em>·</em> US Letter PDF <em>·</em> no audio included"}


# ================================================================ small page helpers
CSS_CC = ("<style>table.cc td { text-align: center; padding: 2pt 3pt; font-size: 9.4pt; line-height: 1.15; } table.cc th { text-align: center; font-size: 9pt; } "
          "table.cc td.l { text-align: left; } table.cc tr.hi td { background: #efeaf9; }</style>")


def sub(n):
    return "".join("₀₁₂₃₄₅₆₇₈₉"[int(c)] for c in str(n))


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


def howto_page(n, wm=False):
    parts = [("Teacher pages", "howto", "example2", "How to use, overview, setup, pacing, teacher notes, Logic quick reference, worked example (2 pages)"),
             ("Student pages", "timing", "reflect", "Timing page, oscillator, filter, envelope and LFO pages, patch cards, 16-bar map, automation and mix page, "
              "project sheet (3 pages), rubric, vocabulary, feedback planner, reflection page"),
             ("Intro deck (separate file)", None, None, f"{len(SLIDES)} slides, .pptx + PDF, speaker notes on every slide")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{('pages ' + str(D.IX(f)) + '–' + str(D.IX(l))) if f else 'deck'}</td>"
                  f"<td>{u}</td></tr>" for a, f, l, u in parts)
    inner = (f'<div class="cols"><div>'
             f'{D.H2("What this is", True)}'
             f'<p style="font-size:12pt;line-height:1.45">A {CLASSES}-class-period synth sound design project for high school music technology. Every '
             f'student designs three synth patches in Alchemy (or Retro Synth) starting from an initialized patch: a warm pad, a pluck and a bass for a New Year countdown. They choose a wave, set a filter cutoff, shape an '
             f'ADSR envelope and add an LFO, work out the numbers behind each choice, and then use all three patches in a 16-bar piece at 120 BPM with one automation move. Students present the result and reflect on it. It is an original Hudson Beat project.</p>'
             f'{D.H2("Quick start")}<ol>'
             f'<li style="margin-bottom:5pt">Read the pacing guide (page {D.IX("pacing")}) and the teacher notes (pages {D.IX("tn1")}–{D.IX("tn2")}).</li>'
             f'<li style="margin-bottom:5pt">Look at the setup page (page {D.IX("setup")}) and the worked example (page {D.IX("example")}).</li>'
             f'<li style="margin-bottom:5pt">Look at the timing, oscillator, filter, envelope and LFO pages (pages {D.IX("timing")}–{D.IX("lfo")}).</li>'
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
             f'<li><b>Pace:</b> Class 1 timing, the init patch, waves and filters; Class 2 envelopes, LFO and the three patches; Class 3 the 16 bars, automation, the mix and presentations (page {D.IX("pacing")}, which also shows two and four periods).</li>'
             f'<li><b>Theme:</b> the New Year countdown is the theme, not the content; any occasion works (page {D.IX("setup")}).</li>'
             f'<li><b>Synth:</b> the steps work in Alchemy or in Retro Synth (page {D.IX("logicref")}).</li>'
             f'<li><b>Grading:</b> the rubric, /{RUBRIC_TOTAL}, the average of the student’s and your score (page {D.IX("rubric")}).</li></ul>'
             f'<div class="box" style="margin-top:6pt"><span class="k">In one sentence</span><p style="margin:0;font-size:12pt">Students learn that '
             f'a sound is designed: a wave, a filter, an envelope and a slow mover, each set to a number they can check.</p></div>'
             f'</div></div>')
    return D.page("How to use this resource", "START HERE", "Teacher", inner, n, key="howto")


def overview_page(n, wm=False):
    inner = (f'<div class="cols"><div>'
             f'<div class="box inv" style="margin-bottom:6pt"><span class="k">The project in one line</span><p style="margin:0;font-size:12pt">'
             f'<b>{TITLE}</b> · Three synth patches and a 16-bar piece · Logic Pro<br>A pad, a pluck and a bass, built from an init patch at 120 BPM.</p></div>'
             f'{D.H2("What students make")}'
             f'<p style="font-size:11.2pt;line-height:1.42">Three synth patches built in Alchemy or Retro Synth from an initialized patch: a warm pad (sawtooth, cutoff 1200 Hz in the model), a pluck (square wave) and a bass (sawtooth). '
             f'Each has a wave, a low-pass cutoff and an ADSR envelope written on a patch card, and the pad has a tempo-synced LFO. '
             f'Then a 16-bar piece at 120 BPM, 32 seconds long: the pad alone for six bars, a ten-to-one pluck countdown from bar 7 beat 3, the bass at midnight (bar 10, 18 seconds in) and one filter automation move over bars 13 to 16. '
             f'Students hand in a bounced file and the zipped .logicx project, plus their patch cards and a reflection, then play the piece and take questions.</p>'
             f'{D.H2("What this project reinforces")}<p style="font-size:11.2pt;line-height:1.42">{TN_REINFORCES}</p>'
             f'{D.H2("Standards")}<p style="font-size:11.4pt">Supports the National Core Arts Standards for Music (Music Technology, high school): generating '
             f'and developing ideas (MU:Cr1.1, MU:Cr2.1), presenting work (MU:Pr6.1) and responding to it (MU:Re7.2).</p>'
             f'</div><div>'
             f'{D.H2("Goals", True)}<ul>' + "".join(f"<li style='font-size:11.2pt;line-height:1.4'>{g}</li>" for g in GOALS) + '</ul>'
             f'{D.H2("About the idea and the theme")}<div class="box acc-b" style="padding:5pt 9pt"><p style="margin:0 0 3pt;font-size:9.6pt;line-height:1.32">{THEME}</p>'
             f'<p style="margin:0;font-size:9.6pt;line-height:1.32">{D.fill(THEME_NOTE)}</p></div>'
             f'<div class="box" style="margin-top:6pt;padding:5pt 9pt"><span class="k">At a glance</span><p style="margin:0;font-size:10.2pt;line-height:1.38"><b>Grades</b> {GRADES_TEXT}, music technology or music production · '
             f'<b>Length</b> {CLASSES} class periods (two and four also shown) · <b>Software</b> Logic Pro with Alchemy or Retro Synth · <b>You supply</b> Macs with Logic Pro, headphones and a place to hand in files · '
             f'<b>Assessment</b> rubric, 5 categories scored 1–5, /{RUBRIC_TOTAL} (page {D.IX("rubric")})</p></div>'
             f'</div></div>')
    return D.page("Project overview", "OVERVIEW", "Synth patch design project", inner, n, key="overview")


def setup_page(n, wm=False):
    inner = (f'<style>.sb p, .sb li {{ font-size: 11.6pt; line-height: 1.44; margin-bottom: 5pt; }}</style><div class="cols"><div class="big sb">'
             f'{D.H2("You need", True)}<ul>'
             f'<li><b>A Mac with Logic Pro</b> for each student, and <b>headphones</b>. Speakers help for the listening day, so the class can hear the patches together.</li>'
             f'<li><b>Alchemy or Retro Synth</b>: both come with Logic Pro. Alchemy has more controls; Retro Synth has fewer and is easier to read at first. Every step is written for either.</li>'
             f'<li><b>Nothing to read:</b> notes come from a short list on the oscillator page, and nobody needs to read music.</li>'
             f'<li><b>A place to hand in</b> the .mp3 or .wav files, the zipped .logicx and the reflection.</li>'
             f'<li><b>Printed student pages</b>, one set each (pages {D.IX("timing")}–{D.IX("reflect")}).</li></ul>'
             f'{D.H2("Before Class 1")}'
             + "".join(D.chk(c, 13, "font-size:11.6pt;margin-bottom:7pt") for c in [
                 f"Read the timing page (page {D.IX('timing')}) so you can answer ‘how long is one bar at 120 BPM?’ and ‘when does midnight arrive?’",
                 f"Open Logic Pro on a student computer and find an init or default patch in Alchemy and in Retro Synth (see page {D.IX('logicref')}).",
                 f"Check which controls your version shows: the filter, the amplitude envelope, an LFO and the automation view.",
                 f"Read the worked example (page {D.IX('example')}) and decide whether to show it before or after students build."]) +
             f'</div><div class="big sb">'
             f'{D.H2("What to watch", True)}'
             f'<p style="font-size:11.4pt">Watch for a patch that is silent because its filter is closed or its sustain is zero, three patches that sound the same, an envelope typed in the wrong unit (1000 ms is 1 second), a pad so loud that it hides the pluck, and a mix so loud that it clips. {TN_NOTE}</p>'
             f'<div class="box acc-b" style="margin-top:2pt"><span class="k">The New Year theme</span><p style="margin:0;font-size:10.6pt;line-height:1.4">{D.fill(THEME_NOTE)}</p></div>'
             f'{D.H2("Their own work only")}'
             f'<div class="box"><p style="margin:0;font-size:10.6pt;line-height:1.4">{VOICE_NOTE}</p></div>'
             f'<div class="box" style="margin-top:6pt"><span class="k">Listening</span><p style="margin:0;font-size:10.6pt;line-height:1.4">Bright, sharp synth sounds can be tiring. Keep headphone volume at a comfortable level, and take a break from loud, bright patches.</p></div>'
             f'</div></div>')
    return D.page("Setup and what to watch", "SETUP", "Teacher", inner, n, key="setup")


# ================================================================ the student pages
def tempo_rows():
    rows = []
    for bpm in TEMPOS:
        hi = ' class="hi"' if bpm == BPM else ''
        b, e = ("<b>", "</b>") if bpm == BPM else ("", "")
        rows.append(f"<tr{hi}><td>{b}{bpm}{e}</td><td>{dec(1000 * spb(bpm), 2)}</td><td>{dec(bar_len(bpm), 3)}</td><td>{b}{dec(piece_len(bpm), 3)}{e}</td>"
                    f"<td>{dec(COUNT_FROM * spb(bpm), 3)}</td><td>{dec(beat_time(bpm, MIDNIGHT_IDX), 3)}</td></tr>")
    return "".join(rows)


NOTE_VALUES = [("1 bar (4 beats)", Fraction(4)), ("Half note (2 beats)", Fraction(2)), ("Quarter note (1 beat)", Fraction(1)), ("Eighth note", Fraction(1, 2)), ("Sixteenth note", Fraction(1, 4))]


def timing_page(n, wm=False):
    nv = "".join(f"<tr><td class='l'><b>{a}</b></td><td>{dec(b * spb(BPM), 3)}</td></tr>" for a, b in NOTE_VALUES)
    inner = (CSS_CC +
             P_(f'Step 1: set up the project. In 4/4 there are 4 beats in a bar. Every length in this project, from a note to the whole piece, is a number of beats, and a beat lasts 60 ÷ BPM seconds. '
                f'Every number below is computed, so you can check your own arithmetic against it.', 10.2, 4) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:5pt 9pt;flex:1.15"><span class="k">The formulas (4/4)</span>'
             f'<p style="margin:0 0 2pt;font-size:9.8pt"><b>Seconds per beat</b> = 60 ÷ BPM (× 1000 for milliseconds)</p><p style="margin:0 0 2pt;font-size:9.8pt"><b>Seconds per bar</b> = 4 × 60 ÷ BPM = 240 ÷ BPM</p>'
             f'<p style="margin:0 0 2pt;font-size:9.8pt"><b>Seconds for 16 bars</b> = 16 × 240 ÷ BPM = 3840 ÷ BPM</p>'
             f'<p style="margin:0 0 2pt;font-size:9.8pt"><b>A hit on beat b</b> (counting from 0) is at b × 60 ÷ BPM seconds</p>'
             f'<p style="margin:0;font-size:9.8pt"><b>At 120 BPM:</b> a beat is 0.5 s, a bar is 2 s, 16 bars are 32 s and midnight (bar 10 beat 1, after 9 bars) is at 18 s.</p></div>'
             f'<div class="box" style="padding:5pt 9pt;flex:1"><span class="k">Rounding rules</span><p style="margin:0;font-size:9.2pt;line-height:1.32">Milliseconds to 2 decimals and seconds to 3; '
             f'a 5 rounds up. So 60 ÷ 110 = 0.54545… s = 545.45 ms. The 120 BPM numbers (0.5 s, 2 s, 32 s, 18 s) are exact.</p></div></div>'
             f'<span class="k" style="margin-top:5pt">How long is a beat, a bar, the piece and the countdown?</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>BPM</th><th>Milliseconds per beat</th><th>Seconds per bar</th><th>16 bars (s)</th><th>10 beats (s)</th><th>Midnight, bar 10 (s)</th></tr>{tempo_rows()}</table>'
             f'<p class="small" style="margin:0 0 2pt;font-size:8.6pt">The shaded row is this project. Ten beats are the ten-to-one countdown; midnight is after 9 bars = 2160 ÷ BPM seconds. A faster tempo makes every length shorter.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:3pt"><div style="flex:1"><span class="k">Note lengths at 120 BPM (seconds)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Length</th><th>Seconds</th></tr>{nv}</table></div>'
             f'<div class="box" style="padding:5pt 9pt;flex:1.05"><span class="k">Going the other way</span>'
             f'<p style="margin:0 0 2pt;font-size:9.6pt;line-height:1.32">Beats = seconds × BPM ÷ 60. Check: 18 seconds at 120 BPM is 18 × 120 ÷ 60 = 36 beats = 9 bars. '
             f'Try it: 6 seconds at 120 BPM = 6 × 120 ÷ 60 = 12 beats, and 13 seconds = 13 × 120 ÷ 60 = 26 beats (the first pluck of the countdown).</p>'
             f'<div class="fl" style="margin:3pt 0 0;font-size:10pt"><b>My time:</b><span style="flex:0 0 0.6in"></span><b>s at</b><span style="flex:0 0 0.6in"></span><b>BPM =</b><span></span><b>beats</b></div></div></div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:5pt 9pt"><span class="k">My plan</span>'
             f'<div class="fl" style="margin:3pt 0 3pt;font-size:10pt"><b>Tempo:</b><span></span><b>BPM</b><b style="margin-left:8pt">One beat = 60 ÷ BPM =</b><span></span><b>s</b></div>'
             f'<div class="fl" style="margin:0 0 3pt;font-size:10pt"><b>One bar = 240 ÷ BPM =</b><span></span><b>s</b><b style="margin-left:8pt">16 bars = 3840 ÷ BPM =</b><span></span><b>s</b></div>'
             f'<div class="fl" style="margin:0;font-size:10pt"><b>Midnight (bar 10) arrives at</b><span style="flex:0 0 0.9in"></span><b>s</b><b style="margin-left:8pt">A held note of 2 bars lasts</b><span style="flex:0 0 0.9in"></span><b>s</b></div></div>')
    return D.page("Timing page", "STUDENT", "Class 1", inner, n, wm, name=True, key="timing")


NOTE_USE = {33: "Bass", 40: "Bass", 45: "Pad", 52: "Pad", 57: "Pad", 60: "Pad", 69: "Pluck", 76: "Spare: a higher pluck"}
HARM = [("Sine", "only the 1st", "—", [1]), ("Triangle", "odd: 1st, 3rd, 5th…", "1 ÷ n²", [1, 3, 5, 7]), ("Sawtooth", "all: 1st, 2nd, 3rd…", "1 ÷ n", [1, 2, 3, 4]), ("Square", "odd: 1st, 3rd, 5th…", "1 ÷ n", [1, 3, 5, 7])]


def pitch_rows():
    return "".join(f"<tr><td><b>{NOTE_NAMES[m]}</b></td><td>{m}</td><td><b>{hz(m)}</b></td><td>{1000 / freq(m):.2f}</td><td class='l'>{NOTE_USE[m]}</td></tr>" for m in sorted(NOTE_NAMES))


def harm_rows():
    f0 = freq(45)
    return "".join(f"<tr><td class='l'><b>{w}</b></td><td class='l'>{which}</td><td>{st}</td><td class='l'>" + ", ".join(f"{k * f0:.0f}" for k in ks) + " Hz</td></tr>" for w, which, st, ks in HARM)


def osc_page(n, wm=False):
    mine = "".join(f"<tr><td class='l' style='height:21pt'><b>{p['role'].title()}</b></td><td></td><td></td><td></td><td></td></tr>" for p in PATCHES)
    inner = (CSS_CC +
             P_('Step 2: start from an init patch. An oscillator makes a repeating wave. The pitch is how many times the wave repeats each second: its frequency, in hertz (Hz). The shape of the wave sets how bright the sound is.', 10.2, 3) +
             fig(waves_body(1500, "waves page"), 84) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.15"><span class="k" style="margin-top:2pt">The notes in this project</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Note</th><th>MIDI n</th><th>Hz</th><th>One cycle (ms)</th><th>Use</th></tr>{pitch_rows()}</table></div>'
             f'<div style="flex:1"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">The pitch formula</span>'
             f'<p style="margin:0 0 2pt;font-size:9.6pt;line-height:1.32"><b>Frequency = 440 × 2<sup>(n − 69) ÷ 12</sup></b>, where n is the MIDI note number and A4 is 69. Twelve notes up is one octave, and an octave doubles the frequency: A1 55, A2 110, A3 220, A4 440 Hz. '
             f'One cycle lasts 1000 ÷ f milliseconds.</p></div>'
             f'<p class="small" style="margin:2pt 0 0;font-size:8.6pt">Hz to 2 decimals, a 5 rounds up. The pad plays the chord A2, E3, A3 and C4; the bass plays A1 and E2.</p></div></div>'
             f'<span class="k" style="margin-top:3pt">What each wave contains (the note A2 = 110 Hz)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Wave</th><th>Harmonics</th><th>Strength of the nth</th><th>Frequencies of the first four present</th></tr>{harm_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 2pt;font-size:8.6pt">The nth harmonic is n times the note’s frequency, so a sawtooth at 110 Hz has partials at 110, 220, 330, 440 Hz. A brighter wave has more strong harmonics for the filter to take away.</p>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Try it (answers in the line below)</span>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32">1. What is the frequency of A3, one octave above A2? 2. What is the 3rd harmonic of A2? 3. How long does one cycle of A4 last, in milliseconds? 4. What is the MIDI number of the A one octave below A4?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 220 Hz (110 × 2). 2. 330 Hz (3 × 110). 3. 2.27 ms (1000 ÷ 440). 4. 57 (69 − 12).</p></div>'
             f'<span class="k" style="margin-top:4pt">My oscillators</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:16%">Patch</th><th>My wave</th><th>My note</th><th>MIDI n</th><th>Frequency (Hz)</th></tr>{mine}</table>')
    return D.page("Oscillator page", "STUDENT", "Class 1", inner, n, wm, name=True, key="osc")


def atten_rows():
    return "".join(f"<tr><td>{fmt(r)} × cutoff</td><td>{fmt(r * 1000)} Hz</td><td><b>{dec(Fraction(lp_db(r)).limit_denominator(10 ** 6), 2)} dB</b></td></tr>" for r in RATIOS)


OCT_Q = [(500, 4000), (1200, 2400), (3000, 750), (600, 4800)]


def oct_text(a, b):
    o = octaves(a, b)
    return f"{a} Hz to {b} Hz: {fmt(abs(o))} octave{'s' if abs(o) != 1 else ''} {'up' if o > 0 else 'down'}"


def cut_rows():
    return "".join(f"<tr><td class='l'><b>{p['role'].title()}</b></td><td>{p['cutoff']}</td><td class='l'>{p['wave']}</td></tr>" for p in PATCHES)




def level_rows(p):
    ts = env_times(p)
    return ("<tr><td><b>Time (s)</b></td>" + "".join(f"<td>{secs(t)}</td>" for t in ts) + "</tr>"
            "<tr class='hi'><td><b>Level</b></td>" + "".join(f"<td><b>{pct(env_level(p, t))}</b></td>" for t in ts) + "</tr>")


def env_sum_rows():
    rows = []
    for p in PATCHES:
        rows.append(f"<tr><td class='l'><b>{p['role'].title()}</b></td><td>{ms(p['A'])}</td><td>{ms(p['D'])}</td><td>{pct(p['S'])}</td><td>{ms(p['R'])}</td>"
                    f"<td>{secs(p['A'])}</td><td>{secs(p['A'] + p['D'])}</td><td>{secs(p['H'])} ({p['hold']})</td><td>{pct(env_level(p, p['H']))}</td><td><b>{secs(env_end(p))}</b></td></tr>")
    return "".join(rows)












def fig(drawing, pct=100, mb=3):
    """A drawing at pct percent of the page width, centred."""
    return f'<div style="width:{pct}%;margin:0 auto {mb}pt">{D.body_svg(drawing)}</div>'


def filter_page(n, wm=False):
    mine = "".join(f"<tr><td class='l' style='height:21pt'><b>{p['role'].title()}</b></td><td></td><td></td><td></td></tr>" for p in PATCHES)
    inner = (CSS_CC +
             P_('Step 3: shape it with the filter. A low-pass filter lets the low frequencies through and turns the highs down. The cutoff is where the turning down starts. '
                'A lower cutoff makes a darker, softer sound, and a higher one makes a brighter sound.', 10.2, 3) +
             fig(filter_body(1500, "filter page"), 80) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.1"><span class="k" style="margin-top:2pt">How much is turned down (the example filter)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Frequency</th><th>If the cutoff is 1,000 Hz</th><th>Level</th></tr>{atten_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Level = −10 × log10(1 + (f ÷ cutoff)^4) dB, a 2-pole low-pass: 12 dB per octave. Rounded to 2 decimals; a 5 rounds up.</p></div>'
             f'<div style="flex:1"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">Octaves</span>'
             f'<p style="margin:0 0 2pt;font-size:9.6pt;line-height:1.32">Each doubling of a frequency is one octave. Octaves from f1 to f2 = log2(f2 ÷ f1). '
             f'So 500, 1000, 2000, 4000 is 3 octaves.</p></div>'
             f'<div class="box" style="padding:5pt 9pt;margin-top:4pt"><span class="k">Resonance</span><p style="margin:0;font-size:9.6pt;line-height:1.32">Resonance boosts the sound at the cutoff. A little makes a patch sound “wet”; a lot can ring and get loud, so start low.</p></div></div></div>'
             f'<p style="margin:5pt 0 0;font-size:9.6pt;line-height:1.34"><b>Model cutoffs:</b> bass 500 Hz, pad 1200 Hz, pluck 3000 Hz. A cutoff is a starting idea: set it by ear. The bass sits lowest and the pluck is brightest, so they do not fight each other and the pad sits between.</p>'
             f'<div class="box" style="padding:5pt 9pt;margin-top:5pt"><span class="k">Try it: how many octaves?</span>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32">1. From 500 Hz to 4000 Hz. 2. From 1200 Hz to 2400 Hz. 3. From 3000 Hz down to 750 Hz. 4. From 600 Hz to 4800 Hz.</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 3 octaves up. 2. 1 octave up. 3. 2 octaves down. 4. 3 octaves up (log2 8 = 3).</p></div>'
             f'<span class="k" style="margin-top:4pt">My filters</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:16%">Patch</th><th>Filter type</th><th>My cutoff (Hz)</th><th>Resonance (low, medium, high)</th></tr>{mine}</table>')
    return D.page("Filter page", "STUDENT", "Class 1", inner, n, wm, name=True, key="filter")


def env_page(n, wm=False):
    pad = PT["PAD"]
    inner = (CSS_CC +
             P_('Step 4: shape it in time. An envelope draws how the loudness changes from the moment a key goes down to the moment the sound has gone. Attack is the rise, decay is the fall to the sustain level, '
                'sustain is the level while the key is held and release is the fade after key up. This page draws every part as a straight line; the controls on your synth may curve them.', 10.2, 3) +
             fig(adsr_body(pad, 1500, "adsr page"), 84) +
             f'<span class="k" style="margin-top:2pt">The pad’s level at seven moments (held for 2 bars = 4 s)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th></th><th>Half the attack</th><th>Peak</th><th>Mid decay</th><th>Sustain reached</th><th>Key up</th><th>Mid release</th><th>Silent</th></tr>{level_rows(pad)}</table>'
             f'<p class="small" style="margin:1pt 0 3pt;font-size:8.6pt">Attack: level = t ÷ 0.8. Decay: level = 1 − 0.3 × (t − 0.8) ÷ 0.6. Release: level = 0.7 × (1 − (t − 4) ÷ 1.5). Peak at 0.8 s, sustain level reached at 0.8 + 0.6 = 1.4 s, silent at 4 + 1.5 = 5.5 s.</p>'
             + fig(env3_body(1500, "env3 page"), 90) +
             f'<span class="k" style="margin-top:2pt">The three model envelopes</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Patch</th><th>A</th><th>D</th><th>S</th><th>R</th><th>Peak at (s)</th><th>Sustain at (s)</th><th>Key up (s)</th><th>Level at key up</th><th>Ends (s)</th></tr>{env_sum_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 3pt;font-size:8.6pt">The pluck’s decay (0.2 s) is over before its key goes up (0.25 s), so its level is already 0% and it ends at key up. Ends = key up + release when the level at key up is above 0%. '
             f'Milliseconds ÷ 1000 = seconds. Write your own values on your patch cards (page {pg("patch")}).</p>')
    return D.page("Envelope page", "STUDENT", "Class 2", inner, n, wm, name=True, key="env")


def lfo_rows():
    rows = []
    for lbl, beats in LFO_VALUES:
        cells = []
        for t in LFO_TEMPOS:
            v = f"{dec(lfo_period(beats, t), 3)} s, {dec(lfo_rate(beats, t), 3)} Hz"
            cells.append(f"<td>{'<b>' + v + '</b>' if t == BPM else v}</td>")
        rows.append(f"<tr><td class='l'><b>{lbl}</b></td>{''.join(cells)}</tr>")
    return "".join(rows)


def lfo_page(n, wm=False):
    mine = "".join(f"<tr><td class='l' style='height:21pt'><b>{a}</b></td><td></td><td></td></tr>" for a in ("Destination (what it moves)", "Rate or note value", "Depth (small, medium, large)"))
    inner = (CSS_CC +
             P_('Step 4, continued: add an LFO. An LFO (low-frequency oscillator) is a wave too slow to hear as a pitch. Instead of making sound, it moves another control up and down, again and again. '
                'Two settings matter: the rate (how fast) and the depth (how far). The model pad uses an LFO on the filter cutoff.', 10.2, 3) +
             fig(lfo_body(1500, "lfo page"), 86) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:3pt"><div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">From a note value to a rate</span>'
             f'<p style="margin:0 0 2pt;font-size:9.6pt;line-height:1.32">Period = beats × 60 ÷ BPM seconds, and rate in Hz = 1 ÷ period. At 120 BPM a 1-bar LFO has a period of 4 × 60 ÷ 120 = 2 s and a rate of 0.5 Hz, '
             f'so the pad’s 4-second note holds two full cycles.</p></div>'
             f'<div class="box" style="padding:5pt 9pt;flex:1"><span class="k">Keep it small</span><p style="margin:0;font-size:9.6pt;line-height:1.32">A little depth makes a patch breathe. A lot makes it wobble. '
             f'If your synth cannot sync the rate to the tempo, type the rate in Hz from the table.</p></div></div>'
             f'<span class="k" style="margin-top:4pt">LFO period (seconds per cycle) and rate (Hz)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Note value</th>' + "".join(f"<th>{t} BPM</th>" for t in LFO_TEMPOS) + f'</tr>{lfo_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 3pt;font-size:8.6pt">The 120 BPM column is bold. A 1/8 triplet is a third of a beat. Values to 3 decimals; a 5 rounds up.</p>'
             f'<span class="k" style="margin-top:3pt">My pad’s LFO</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:34%">Setting</th><th>My choice</th><th>Why</th></tr>{mine}</table>')
    return D.page("LFO page", "STUDENT", "Class 2", inner, n, wm, name=True, key="lfo")


def card_html(p):
    notes = ", ".join(f"{NOTE_NAMES[m]} = {hz(m)} Hz" for m in p["notes"])
    return (f'<div class="box" style="padding:5pt 9pt"><div style="display:flex;justify-content:space-between;align-items:baseline"><b style="font-family:Oswald;font-size:14pt;color:{ACCENT}">{p["role"]}</b>'
            f'<span style="font-size:9.8pt">My name for it: ____________________________</span></div>'
            f'<p class="small" style="margin:0 0 3pt;font-size:9pt;line-height:1.28">Job: {p["theme"]}. Starting idea: {p["wave"].lower()}, {notes}, cutoff near {p["cutoff"]} Hz, '
            f'attack {ms(p["A"])}, release {ms(p["R"])}.</p>'
            f'<table class="t cc" style="margin:0;font-size:8.8pt"><tr><th>Wave</th><th>Note (Hz)</th><th>Cutoff (Hz)</th><th>A (s)</th><th>D (s)</th><th>S (%)</th><th>R (s)</th><th>Key up (s)</th><th>Ends (s)</th></tr>'
            f'<tr>' + "<td style='height:26pt'></td>" * 9 + '</tr></table>'
            f'<div class="fl" style="margin:5pt 0 4pt;font-size:9.8pt"><b>LFO (destination, rate):</b><span></span><b>Notes I will play:</b><span style="flex:1.4"></span></div>'
            f'<div class="fl" style="margin:0 0 4pt;font-size:9.8pt"><b>What I changed from the init patch:</b><span></span></div>'
            f'<div class="fl" style="margin:0 0 2pt;font-size:9.8pt"><b>How I will use it in the 16 bars:</b><span></span></div></div>')


def patch_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 5: build the three patches. Fill in one card for each patch as you build it, so every sound can be rebuilt from the page. Write the numbers you really set, not the starting idea, and save each patch when it sounds right.', 10.2, 4) +
             '<div style="display:flex;flex-direction:column;gap:7pt">' + "".join(card_html(p) for p in PATCHES) + '</div>'
             f'<div class="box acc-b" style="margin-top:7pt;padding:5pt 9pt"><span class="k">Check my three patches</span>'
             + "".join(D.chk(c, 11, "font-size:9.8pt;line-height:1.28;margin-bottom:2pt") for c in [
                 "Each patch started from an init patch, and I can say what I changed.",
                 "I can solo each patch and hear that the three are different: wave, brightness and time shape.",
                 "Every number on a card matches what is set in Logic Pro.",
                 "I saved each patch with a name, and I can say which job it does in the piece."]) + '</div>')
    return D.page("Patch cards", "STUDENT", "Class 2", inner, n, wm, name=True, key="patch")


def countdown_rows(items):
    return "".join(f"<tr><td><b>{num}</b></td><td>Bar {bar}, beat {beat}</td><td>{exact(t)}</td></tr>" for num, bar, beat, t in items)


def lanes_rows():
    return "".join(f"<tr><td class='l'><b>{ln.title()}</b></td><td>{a}–{b}</td><td>{b - a + 1}</td><td>{fmt(beat_time(BPM, (a - 1) * BEATS_BAR))} to {fmt(beat_time(BPM, b * BEATS_BAR))}</td></tr>"
                   for ln, a, b in LANES if ln != "AUTOMATION")


def arrange_page(n, wm=False):
    mine = "".join("<tr><td style='height:19pt'></td><td></td><td></td><td></td></tr>" for _ in range(3))
    inner = (CSS_CC +
             P_(f'Step 6: write 16 bars. At {BPM} BPM a bar lasts 2 seconds, so 16 bars last 32 seconds. The model piece has three sections: the last night, the countdown and midnight. '
                f'The pad plays a held chord from bar 1, ten plucks count down from 10 to 1, one on each beat, and the bass comes in at midnight, bar 10 beat 1.', 10.2, 3) +
             f'<div style="margin:0 0 3pt">{D.body_svg(map_body(1600, "map page"))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1"><span class="k" style="margin-top:2pt">The countdown, 10 to 6</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Say</th><th>Where</th><th>At (s)</th></tr>{countdown_rows(COUNTDOWN[:5])}</table></div>'
             f'<div style="flex:1"><span class="k" style="margin-top:2pt">The countdown, 5 to 1</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Say</th><th>Where</th><th>At (s)</th></tr>{countdown_rows(COUNTDOWN[5:])}</table></div>'
             f'<div style="flex:1.15"><span class="k" style="margin-top:2pt">Bars each patch plays</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Patch</th><th>Bars</th><th>Count</th><th>Seconds</th></tr>{lanes_rows()}</table></div></div>'
             f'<p class="small" style="margin:1pt 0 2pt;font-size:8.6pt">Beat index = (bar − 1) × 4 + (beat − 1); time = index × 0.5 s. The ten plucks start on beat index 26 (bar 7 beat 3, 13 s) and end on 35 (bar 9 beat 4, 17.5 s); midnight is index 36 (18 s). '
             f'Patches playing in each bar: 1 in bars 1–6, 2 in bars 7–9 and 3 in bars 10–16, which is {sum(PER_BAR)} patch-bars in all.</p>'
             f'<span class="k" style="margin-top:3pt">My 16 bars (my tempo: ________ BPM, 16 bars: ________ s)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:20%">Section</th><th>Bars</th><th>What plays</th><th>Starts at (s)</th></tr>{mine}</table>'
             f'<div class="box acc-b" style="margin-top:4pt;padding:4pt 9pt"><span class="k">Check my 16 bars</span>'
             + "".join(D.chk(c, 11, "font-size:9.8pt;line-height:1.28;margin-bottom:2pt") for c in [
                 "I can say the bar and beat of my first countdown note and of midnight, and the time of each in seconds.",
                 "Every patch I used has a card, and each plays only the notes I chose from the oscillator page.",
                 "My bounce will be 16 bars long, or I can say why it is not."]) + '</div>')
    return D.page("16-bar map", "STUDENT", "Class 3", inner, n, wm, name=True, key="arrange")


def sweep_rows():
    out, f = [], SWEEP_LO
    k = 0
    while f <= SWEEP_HI:
        out.append((k, f))
        f *= 2
        k += 1
    return out


def auto_page(n, wm=False):
    def box(title, items, acc=False):
        return (f'<div class="box{" acc-b" if acc else ""}" style="padding:5pt 9pt"><span class="k">{title}</span>'
                + "".join(D.chk(c, 11, "font-size:9.8pt;line-height:1.28;margin-bottom:3pt") for c in items) + '</div>')
    bars = SWEEP_TO_BAR - SWEEP_FROM_BAR + 1
    sweep = "".join(f"<td><b>{f}</b></td>" for _, f in sweep_rows())
    inner = (CSS_CC +
             P_('Step 6, continued: automate and mix. Automation records or draws a change of one control over time. The model piece opens the pad’s filter over bars 13 to 16, so the last four bars get brighter. '
                'A macro is one knob linked to more than one control, so one move can change the cutoff and something else together.', 10.2, 4) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">The model sweep</span>'
             f'<p style="margin:0 0 2pt;font-size:9.8pt;line-height:1.32">The cutoff goes from {SWEEP_LO} Hz at the start of bar {SWEEP_FROM_BAR} to {SWEEP_HI} Hz at the end of bar {SWEEP_TO_BAR}: {bars} bars = {bars} × 2 = {fmt(bars * bar_len(BPM))} seconds, '
             f'from {fmt(beat_time(BPM, (SWEEP_FROM_BAR - 1) * BEATS_BAR))} s to {fmt(beat_time(BPM, SWEEP_TO_BAR * BEATS_BAR))} s.</p>'
             f'<table class="t cc" style="margin:2pt 0 0"><tr><th>Doublings</th><th>0</th><th>1</th><th>2</th><th>3</th></tr><tr><td class="l"><b>Cutoff (Hz)</b></td>{sweep}</tr></table>'
             f'<p style="margin:3pt 0 0;font-size:9.6pt;line-height:1.32">{SWEEP_LO}, 1200, 2400, {SWEEP_HI}: each step doubles, so the sweep is log2({SWEEP_HI} ÷ {SWEEP_LO}) = log2 8 = 3 octaves.</p></div>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">A macro idea</span><p style="margin:0 0 2pt;font-size:9.6pt;line-height:1.32">Link one macro knob (Alchemy has performance controls for this, if your version has them) to the pad’s cutoff and, if you like, '
             f'to its LFO depth. Then you can open the sound with one move, by hand or in automation.</p>'
             + blank_fl([("b", "My macro controls:"), ("s", None)]) + '</div></div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:6pt"><div>'
             + box("Pad first", ["I set the pad’s level before anything else.", "The pad is quiet enough for the pluck and the bass to sit on top and under it.",
                                 "I add the patches one at a time, in the order of my map."], True)
             + '<div style="height:6pt"></div>'
             + box("Levels", ["I can hear every patch, and I make a loud one quieter before I make a quiet one louder.",
                              "The master meter stays below 0 dBFS with plenty of room to spare.", "I listened at a normal volume, not only loud."])
             + '</div><div>'
             + box("Sound", ["The pad is wide and soft, the pluck is clear and short, and the bass is low and round.", "The countdown is easy to count.",
                             "The bass arrives at midnight, and I can hear it arrive."], True)
             + '<div style="height:6pt"></div>'
             + box("Automation", ["The cutoff move is smooth and I can hear it.", "The sweep ends where I planned, at bar 16.",
                                  "The pad does not click when the filter opens."])
             + '</div></div>'
             f'<div class="box" style="margin-top:6pt;padding:5pt 9pt"><span class="k">The listening test</span><p style="margin:0 0 3pt;font-size:10pt;line-height:1.36">Play the whole piece with your eyes closed and '
             f'rate each part from 1 (weak) to 5 (very strong). Can you hear the pad breathe? Can you count the countdown? Does the bass feel like midnight? Does the filter open? Write what you hear:</p>'
             f'<div class="fl" style="margin:2pt 0;font-size:10pt"><b>Pad:</b><span></span><b>Countdown:</b><span></span><b>Midnight:</b><span></span><b>Filter:</b><span></span></div></div>'
             f'<div class="box acc-b" style="margin-top:6pt;padding:5pt 9pt"><span class="k">Bounce</span>'
             + "".join(D.chk(c, 11, "font-size:10pt;margin-bottom:3pt") for c in [
                 "The bounce starts at bar 1 and ends at the planned length (16 bars; check the seconds for my tempo on page " + str(pg("timing")) + ").",
                 "MP3 or WAV bounced, and the .logicx project zipped.", f"Both files named {FILE_NAME}."]) + '</div>'
             f'<span class="k" style="margin-top:6pt">What I changed after the listening test</span>' + D.lines(4, 24))
    return D.page("Automation and mix", "STUDENT", "Class 3", inner, n, wm, name=True, key="auto")


# ================================================================ worked example (1 page)
def ex_rows():
    f = lambda p: ", ".join(f"{NOTE_NAMES[m]} {hz(m)}" for m in p["notes"])
    rows = [("Wave", lambda p: p["wave"]), ("Note(s), Hz", f), ("Filter, cutoff", lambda p: f"Low-pass, {p['cutoff']} Hz"), ("Attack", lambda p: ms(p["A"])), ("Decay", lambda p: ms(p["D"])),
            ("Sustain", lambda p: pct(p["S"])), ("Release", lambda p: ms(p["R"])), ("Key up", lambda p: f"{secs(p['H'])} s ({p['hold']})"), ("Ends at", lambda p: f"{secs(env_end(p))} s"),
            ("LFO", lambda p: p["lfo"].capitalize())]
    return "".join(f"<tr><td class='l'><b>{a}</b></td>" + "".join(f"<td>{fn(p)}</td>" for p in PATCHES) + "</tr>" for a, fn in rows)


def example_page(n, wm=False):
    qs = " ".join(f"{i + 1}. {q}" for i, q in enumerate(EX_QUESTIONS))
    inner = (CSS_CC +
             f'<p style="margin:0 0 5pt;font-size:10.4pt">An <b>invented plan on paper</b>: three synth patches and a 16-bar piece at {BPM} BPM. No audio is included. '
             f'Student projects will differ. Page 1 of 2: the plan, the patch cards and the numbers.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box"><span class="k">1 · A weak plan</span><p style="margin:0;font-size:10.4pt">{EX_WEAK}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.4pt">It names no tempo, no patches, no numbers and no sections, and it only says how it will feel.</p></div>'
             f'<div class="box acc-b"><span class="k">2 · A clear plan</span><p style="margin:0;font-size:8.6pt;line-height:1.28">{EX_STRONG}</p></div></div>'
             f'{D.H2("3 · The three patch cards")}'
             f'<table class="t cc" style="font-size:9.4pt"><tr><th></th>' + "".join(f"<th>{p['role']} · {p['name'].title()}</th>" for p in PATCHES) + f'</tr>{ex_rows()}</table>'
             f'<p style="margin:3pt 0 0;font-size:9.6pt;line-height:1.34">Why these choices: {EX_NOTE}.</p>'
             f'{D.H2("4 · The numbers")}'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1"><table class="t cc" style="font-size:9.4pt"><tr><th>BPM</th><th>Bar (s)</th><th>16 bars (s)</th><th>Midnight (s)</th></tr>'
             + "".join(f"<tr><td><b>{t}</b></td><td>{dec(bar_len(t), 3)}</td><td>{dec(piece_len(t), 3)}</td><td>{dec(beat_time(t, MIDNIGHT_IDX), 3)}</td></tr>" for t in (100, 120, 130)) + '</table></div>'
             f'<p style="margin:0;flex:1.6;font-size:9.6pt;line-height:1.34">At {BPM} BPM one bar lasts 240 ÷ {BPM} = 2 s and 16 bars last 3840 ÷ {BPM} = {fmt(piece_len(BPM))} s. The pad’s LFO runs once per bar: period 2 s, rate 0.5 Hz. '
             f'The pad is at 50% half way through its attack (0.4 s), 85% half way through its decay (1.1 s) and 35% half way through its release (4.75 s). The sweep from {SWEEP_LO} Hz to {SWEEP_HI} Hz is 3 octaves.</p></div>'
             f'<div class="box" style="margin-top:6pt"><span class="k">5 · Three feedback questions (invented)</span><p style="margin:0;font-size:9.8pt;line-height:1.34">{qs}</p></div>')
    return D.page("Worked example · the plan, the cards and the numbers", "EXAMPLE", "Teacher", inner, n, wm, ak=True, key="example")


def example2_page(n, wm=False):
    inner = (CSS_CC +
             f'<p style="margin:0 0 4pt;font-size:10.4pt">Page 2 of 2: the 16 bars, the automation, the mix and what to listen for.</p>'
             f'{D.H2("6 · The 16 bars", True)}'
             + fig(map_body(1600, "map page"), 96) +
             f'<p style="margin:0;font-size:9.8pt;line-height:1.36">The pad plays a held A minor chord from bar 1: A2, E3, A3 and C4, two bars at a time. The ten plucks play A4 on every beat from bar 7 beat 3 (13 s) to bar 9 beat 4 (17.5 s), saying 10 down to 1. '
             f'Midnight is bar 10 beat 1, at 18 s, where the bass plays A1 on the first beat of every bar. The pluck keeps its own pattern from bar 10.</p>'
             f'{D.H2("7 · The automation and the macro idea")}'
             f'<p style="margin:0;font-size:9.8pt;line-height:1.36">The pad’s cutoff opens from {SWEEP_LO} Hz at the start of bar {SWEEP_FROM_BAR} to {SWEEP_HI} Hz at the end of bar {SWEEP_TO_BAR}: 4 bars = 8 s, from 24 s to 32 s, and 3 octaves. '
             f'The macro idea: one knob linked to the pad’s cutoff, so the same opening can be played by hand.</p>'
             f'{D.H2("8 · Mix choices")}'
             f'<p style="margin:0;font-size:9.8pt;line-height:1.36">The pad is set first and kept quiet. The pluck is clear and short, so each tick can be counted. The bass is the loudest low sound and sits under the pad. '
             f'The student soloed two patches at a time and kept the master peak below 0 dBFS.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:6pt"><div class="box acc-b"><span class="k">9 · Moments to point out in class</span><ul style="margin:0">'
             f'<li style="font-size:9.8pt;margin-bottom:2pt">At 13 seconds the first pluck says 10; at 17.5 s the last one says 1.</li>'
             f'<li style="font-size:9.8pt;margin-bottom:2pt">At 18 seconds the bass arrives.</li>'
             f'<li style="font-size:9.8pt;margin-bottom:0">From 24 s to 32 s the pad’s filter opens.</li></ul></div>'
             f'<div class="box"><span class="k">10 · What to listen for when you grade</span><ul style="margin:0">'
             f'<li style="font-size:9.8pt;margin-bottom:2pt">Three patches that sound different (rubric row 1).</li>'
             f'<li style="font-size:9.8pt;margin-bottom:2pt">Numbers on the cards that match what plays (rows 2 and 3).</li>'
             f'<li style="font-size:9.8pt;margin-bottom:0">A countdown you can count and a filter you can hear open (row 4).</li></ul></div></div>')
    return D.page("Worked example · the 16 bars, the automation and the mix", "EXAMPLE", "Teacher", inner, n, wm, ak=True, key="example2")


PAGES = {"howto": howto_page, "overview": overview_page, "setup": setup_page, "example": example_page, "example2": example2_page,
         "timing": timing_page, "osc": osc_page, "filter": filter_page, "env": env_page, "lfo": lfo_page, "patch": patch_page, "arrange": arrange_page, "auto": auto_page}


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
NUM_WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7}


BADGE = {"timing": "Class 1", "osc": "Class 1", "filter": "Class 1", "env": "Class 2", "lfo": "Class 2", "patch": "Class 2", "arrange": "Class 3", "auto": "Class 3",
         "present": f"Classes {CLASSES - 1}–{CLASSES}"}
EXPECT_STEP = {"timing": {1}, "osc": {2}, "filter": {3}, "env": {4}, "lfo": {4}, "patch": {5}, "arrange": {6}, "auto": {6}}
# hand-typed expectations, worked out on paper before the code (BPM: ms per beat, s per bar, s per 16 bars, s for 10 beats, s to midnight)
WANT_TEMPO = {90: ("666.67", "2.667", "42.667", "6.667", "24.000"), 100: ("600.00", "2.400", "38.400", "6.000", "21.600"), 110: ("545.45", "2.182", "34.909", "5.455", "19.636"),
              120: ("500.00", "2.000", "32.000", "5.000", "18.000"), 130: ("461.54", "1.846", "29.538", "4.615", "16.615")}
WANT_FREQ = {33: "55.00", 40: "82.41", 45: "110.00", 52: "164.81", 57: "220.00", 60: "261.63", 69: "440.00", 76: "659.26"}
WANT_CYCLE_MS = {33: "18.18", 40: "12.13", 45: "9.09", 52: "6.07", 57: "4.55", 60: "3.82", 69: "2.27", 76: "1.52"}
WANT_ATTEN = ["−0.26", "−3.01", "−12.30", "−24.10", "−36.12"]
WANT_LFO_PERIOD = {"1 bar": ["2.667", "2.400", "2.000", "1.846"], "1/2 note": ["1.333", "1.200", "1.000", "0.923"], "1/4 note": ["0.667", "0.600", "0.500", "0.462"],
                   "1/8 note": ["0.333", "0.300", "0.250", "0.231"], "1/16 note": ["0.167", "0.150", "0.125", "0.115"], "1/8 triplet": ["0.222", "0.200", "0.167", "0.154"]}
WANT_LFO_RATE = {"1 bar": ["0.375", "0.417", "0.500", "0.542"], "1/2 note": ["0.750", "0.833", "1.000", "1.083"], "1/4 note": ["1.500", "1.667", "2.000", "2.167"],
                 "1/8 note": ["3.000", "3.333", "4.000", "4.333"], "1/16 note": ["6.000", "6.667", "8.000", "8.667"], "1/8 triplet": ["4.500", "5.000", "6.000", "6.500"]}
# envelope key moments per patch: peak, sustain reached, key up, level at key up, ends (all in seconds)
WANT_ENV = {"PAD": ("0.8", "1.4", "4.0", "70%", "5.5"), "PLUCK": ("0.002", "0.202", "0.25", "0%", "0.25"), "BASS": ("0.005", "0.205", "0.5", "80%", "0.6")}
WANT_PAD_LEVELS = (["0.4", "0.8", "1.1", "1.4", "4.0", "4.75", "5.5"], ["50%", "100%", "85%", "70%", "70%", "35%", "0%"])
WANT_COUNTDOWN = [(10, 7, 3, "13"), (9, 7, 4, "13.5"), (8, 8, 1, "14"), (7, 8, 2, "14.5"), (6, 8, 3, "15"), (5, 8, 4, "15.5"), (4, 9, 1, "16"), (3, 9, 2, "16.5"), (2, 9, 3, "17"), (1, 9, 4, "17.5")]
SLIDE_PAGE_REFS = ((4, "logicref"), (5, "osc"), (6, "osc"), (7, "filter"), (8, "env"), (9, "env"), (10, "lfo"), (11, "logicref"), (12, "patch"), (13, "arrange"), (14, "auto"), (15, "auto"))     # (index into SLIDES, page the notes must name)
NEGATIONS = ("not", "no ", "never", "nor ", "n’t", "without", "none")


def svg_count(svg, cls):
    return len(re.findall(rf'class="{cls}"', svg))


def wf(kind, u):
    """The ideal one-cycle wave at phase u in [0, 1): the same shapes the drawings use (zero crossing at the start, peak 1)."""
    u = u % 1.0
    if kind == "sine":
        return math.sin(2 * math.pi * u)
    if kind == "triangle":
        return 4 * u if u < .25 else (2 - 4 * u if u < .75 else 4 * u - 4)
    if kind == "saw":
        return 2 * u if u < .5 else 2 * u - 2
    if kind == "square":
        return 1.0 if u < .5 else -1.0
    raise ValueError(kind)


def harmonic_amps(kind, n=4096, upto=9):
    """FFT of one sampled cycle: the strength of harmonics 1..upto relative to the first."""
    x = np.array([wf(kind, i / n) for i in range(n)])
    X = np.abs(np.fft.rfft(x))
    return [X[k] / X[1] for k in range(1, upto + 1)]


def verify_content():
    errs = []
    counts = dict(goals=(GOALS, 4), vocab=(VOCAB, 8), reqs=(REQS, 7), steps=(STEPS, 7), tips=(TIPS, 4), check=(CHECK, 6),
                  rubric=(RUBRIC, 5), struggles=(STRUGGLES, 4), resources=(RESOURCES, 5), slides=(SLIDES, 20), plan=(PLAN, 26),
                  logic=(LOGIC_REF, 9), patches=(PATCHES, 3), sections=(SECTIONS, 3), lanes=(LANES, 4), countdown=(COUNTDOWN, 10))
    for nm, (lst, nexp) in counts.items():
        if len(lst) != nexp:
            errs.append(f"{nm}: {len(lst)} items, expected {nexp}")
    if RUBRIC_TOTAL != 25 or LEVELS != [1, 2, 3, 4, 5] or len(RUBRIC_SHORT) != 5:
        errs.append("rubric is /25, levels 1-5")
    if FILE_NAME not in CHECK[2]:
        errs.append("file name format must be on the checklist")
    if [w for w, _ in VOCAB] != ["Init patch", "Oscillator", "Waveform", "Filter and cutoff", "Envelope (ADSR)", "LFO", "Macro", "Automation"]:
        errs.append("vocabulary: init patch, oscillator, waveform, filter and cutoff, envelope (ADSR), LFO, macro, automation")
    if set(TAGS) & {"Holiday", "Student Practice", "Theme", "Seasonal"} or "Performing Arts" in SUBJECTS:
        errs.append("tags and subjects must not be headings")
    if "New Year" not in TAGS:
        errs.append("the New Year tag entry (a real entry of TAG-OPTIONS.json) is expected")
    if len(LISTING_TITLE) > 80 or "Logic Pro" not in LISTING_TITLE[:30]:
        errs.append("listing title: at most 80 characters, 'Logic Pro' in the first 30")
    for w in ("new year", "winter", "holiday", "christmas", "hanukkah", "kwanzaa", "december", "january", "season", "festiv", "celebrat", "countdown", "resolution"):
        if w in LISTING_TITLE.lower():
            errs.append(f"the listing title must not hold the seasonal or holiday word {w} (TpT Seasonal Titles rule)")
    if len(STEP_NAMES) != len(STEPS) or any(not s.startswith(f"<b>{nm}</b>") for s, nm in zip(STEPS, STEP_NAMES)):
        errs.append("STEPS must start with the bold names in STEP_NAMES (the pages cite them)")
    # ---- timing: exact fractions, by an independent float method, and against the hand-typed table
    if [spb(b) for b in (120, 90, 100)] != [Fraction(1, 2), Fraction(2, 3), Fraction(3, 5)] or bar_len(120) != 2 or bar_len(100) != Fraction(12, 5) or bar_len(90) != Fraction(8, 3):
        errs.append("a beat = 60 / BPM (0.5, 2/3, 0.6 s at 120, 90, 100) and a bar = 240 / BPM (2, 8/3, 2.4 s)")
    if piece_len(120) != 32 or abs(16 * 4 * 60.0 / 120 - 32.0) > 1e-12 or BARS * 240 / 120 != 32.0 or piece_len(BPM) != 3840 / Fraction(BPM):
        errs.append("16 bars at 120 BPM = 16 x 240 / 120 = 32 s")
    if beat_time(120, MIDNIGHT_IDX) != 18 or MIDNIGHT_IDX != 36 or bar_beat(MIDNIGHT_IDX) != (10, 1) or (MIDNIGHT_BAR - 1) * 2 != 18:
        errs.append("midnight is bar 10 beat 1 = beat index 36 = 18 s at 120 BPM")
    for bpm, row in WANT_TEMPO.items():
        have = (dec(1000 * spb(bpm), 2), dec(bar_len(bpm), 3), dec(piece_len(bpm), 3), dec(COUNT_FROM * spb(bpm), 3), dec(beat_time(bpm, MIDNIGHT_IDX), 3))
        if have != row:
            errs.append(f"timing row at {bpm} BPM: computed {have}, expected {row}")
    if [dec(b * spb(120), 3) for _, b in NOTE_VALUES] != ["2.000", "1.000", "0.500", "0.250", "0.125"]:
        errs.append("note lengths at 120 BPM: 2, 1, 0.5, 0.25, 0.125 s")
    # ---- the countdown
    got = [(num, bar, beat, exact(t)) for num, bar, beat, t in COUNTDOWN]
    if got != WANT_COUNTDOWN or COUNT_IDX != list(range(26, 36)) or [num for num, *_ in COUNTDOWN] != list(range(10, 0, -1)):
        errs.append("countdown: ten plucks 10 to 1 from bar 7 beat 3 (13 s) to bar 9 beat 4 (17.5 s), one per beat")
    if COUNT_IDX[-1] + 1 != MIDNIGHT_IDX:
        errs.append("the last countdown pluck is the beat before midnight")
    # ---- pitch: equal temperament by formula, by ratio from A4 and against the hand-typed values
    for m, want in WANT_FREQ.items():
        if hz(m) != want or f"{1000 / freq(m):.2f}" != WANT_CYCLE_MS[m]:
            errs.append(f"note {NOTE_NAMES[m]} (MIDI {m}): computed {hz(m)} Hz and {1000 / freq(m):.2f} ms, expected {want} and {WANT_CYCLE_MS[m]}")
        if abs(freq(m) - 440 * (2 ** (1 / 12)) ** (m - 69)) > 1e-9:
            errs.append(f"note {m}: the formula and the semitone ratio disagree")
    if not (abs(freq(45) - 2 * freq(33)) < 1e-9 * 2 and abs(freq(57) - 2 * freq(45)) < 1e-9 * 2 and abs(freq(69) - 2 * freq(57)) < 1e-9 * 2 and abs(freq(33) - 55) < 1e-9):
        errs.append("an octave (12 notes) doubles the frequency: A1 55, A2 110, A3 220, A4 440")
    if hz(69) != "440.00" or hz(33) != "55.00" or abs(freq(69 - 12) - 220) > 1e-9:
        errs.append("A4 = 440 Hz, A3 = 220 Hz, A1 = 55 Hz")
    if any(m not in NOTE_NAMES for p in PATCHES for m in p["notes"]) or sorted(NOTE_NAMES) != sorted(NOTE_USE):
        errs.append("every patch note is in the pitch table, and every note has a use")
    # ---- the waveforms, by FFT of a generated cycle, and the drawings against the same waves
    tol = 0.02
    for kind, want in (("sine", [1] + [0] * 8), ("triangle", [1 / k ** 2 if k % 2 else 0 for k in range(1, 10)]),
                       ("saw", [1 / k for k in range(1, 10)]), ("square", [1 / k if k % 2 else 0 for k in range(1, 10)])):
        have = harmonic_amps(kind)
        if any(abs(h - w) > tol for h, w in zip(have, want)):
            errs.append(f"{kind} wave: FFT harmonics {[round(h, 3) for h in have]} differ from the expected {[round(w, 3) for w in want]}")
    for kind in ("sine", "triangle", "saw", "square"):
        pts = [tuple(map(float, q.split(","))) for q in wave_pts(kind, 0, 0, 1000, 2000, 1).split()]
        for x, y in pts:
            u, v = x / 1000, -y / 1000
            ok = abs(wf(kind, u) - v) < 1e-3 or abs(wf(kind, u - 1e-6) - v) < 1e-3 or abs(wf(kind, u + 1e-6) - v) < 1e-3
            if not ok:
                errs.append(f"{kind}: drawn point u={u:.3f} v={v:.3f} is not on the wave")
                break
    for w, which, st, ks in HARM:
        want = {"Sine": [1], "Triangle": [1, 3, 5, 7], "Sawtooth": [1, 2, 3, 4], "Square": [1, 3, 5, 7]}[w]
        if ks != want:
            errs.append(f"harmonic table for {w}: {ks}")
    if [round(k * freq(45)) for k in (1, 2, 3, 4)] != [110, 220, 330, 440] or round(3 * freq(45)) != 330:
        errs.append("A2 = 110 Hz: harmonics at 110, 220, 330, 440 Hz")
    # ---- the envelopes: exact fractions, hand-typed key times and levels
    for p in PATCHES:
        peak, sus, up, lvl, end = WANT_ENV[p["key"]]
        have = (secs(p["A"]), secs(p["A"] + p["D"]), secs(p["H"]), pct(env_level(p, p["H"])), secs(env_end(p)))
        if have != (peak, sus, up, lvl, end):
            errs.append(f"{p['key']} envelope key times: computed {have}, expected {(peak, sus, up, lvl, end)}")
        if env_level(p, 0) != 0 or env_level(p, p["A"]) != 1 or env_level(p, env_end(p) + 1) != 0 or env_level(p, p["A"] + p["D"]) != p["S"]:
            errs.append(f"{p['key']} envelope: starts at 0, peaks at 1 at the end of the attack, ends at 0 and reaches S at A + D")
        if not 0 <= p["S"] <= 1 or p["A"] + p["D"] > p["H"] + p["R"]:
            errs.append(f"{p['key']} envelope values out of range")
    pad = PT["PAD"]
    ts, lv = WANT_PAD_LEVELS
    if [secs(t) for t in env_times(pad)] != ts or [pct(env_level(pad, t)) for t in env_times(pad)] != lv:
        errs.append("pad envelope: levels at 0.4, 0.8, 1.1, 1.4, 4, 4.75 and 5.5 s are 50, 100, 85, 70, 70, 35 and 0%")
    if env_level(PT["PLUCK"], PT["PLUCK"]["H"]) != 0 or env_end(PT["PLUCK"]) != PT["PLUCK"]["H"] or PT["PLUCK"]["A"] + PT["PLUCK"]["D"] != Fraction(101, 500):
        errs.append("pluck: silent at 0.202 s, before its key goes up at 0.25 s, so it ends at key up")
    if pad["H"] != 2 * bar_len(BPM) or PT["PLUCK"]["H"] != Fraction(1, 2) * spb(BPM) or PT["BASS"]["H"] != spb(BPM):
        errs.append("key-up lengths at 120 BPM: pad 2 bars = 4 s, pluck an eighth = 0.25 s, bass a beat = 0.5 s")
    # float cross-check of the envelope at 1.1 s and 4.75 s
    if abs(1 - 0.3 * (1.1 - 0.8) / 0.6 - float(env_level(pad, Fraction(11, 10)))) > 1e-12 or abs(0.7 * (1 - (4.75 - 4) / 1.5) - float(env_level(pad, Fraction(19, 4)))) > 1e-12:
        errs.append("pad envelope float cross-check")
    # ---- the LFO
    if [lfo_period(b, 120) for _, b in LFO_VALUES] != [2, 1, Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), Fraction(1, 6)] or lfo_rate(4, 120) != Fraction(1, 2):
        errs.append("LFO at 120 BPM: periods 2, 1, 0.5, 0.25, 0.125 and 1/6 s; a 1-bar LFO is 0.5 Hz")
    for lbl, beats in LFO_VALUES:
        if [dec(lfo_period(beats, t), 3) for t in LFO_TEMPOS] != WANT_LFO_PERIOD[lbl] or [dec(lfo_rate(beats, t), 3) for t in LFO_TEMPOS] != WANT_LFO_RATE[lbl]:
            errs.append(f"LFO {lbl}: computed periods/rates differ from the hand-typed table")
        for t in LFO_TEMPOS:
            if abs(float(lfo_period(beats, t)) * float(lfo_rate(beats, t)) - 1) > 1e-12:
                errs.append(f"LFO {lbl} at {t}: period x rate must be 1")
    if 2 * lfo_period(4, 120) != pad["H"]:
        errs.append("the pad's 4-second note holds two cycles of a 1-bar LFO")
    # ---- the filter
    if [dec(Fraction(lp_db(r)).limit_denominator(10 ** 6), 2) for r in RATIOS] != WANT_ATTEN:
        errs.append("the example 2-pole low-pass: -0.26, -3.01, -12.30, -24.10 and -36.12 dB at 0.5x to 8x the cutoff")
    if abs((lp_db(8) - lp_db(4)) + 12.0) > 0.1 or abs((lp_db(4) - lp_db(2)) + 11.8) > 0.2:
        errs.append("the example filter falls about 12 dB per octave well above the cutoff")
    if octaves(SWEEP_LO, SWEEP_HI) != 3 or [round(octaves(a, b), 6) for a, b in OCT_Q] != [3, 1, -2, 3] or [f for _, f in sweep_rows()] != [600, 1200, 2400, 4800]:
        errs.append("octaves: 500 to 4000 = 3, 1200 to 2400 = 1, 3000 to 750 = -2, 600 to 4800 = 3; the sweep doubles 600, 1200, 2400, 4800")
    if (SWEEP_TO_BAR - SWEEP_FROM_BAR + 1) * bar_len(BPM) != 8 or beat_time(BPM, (SWEEP_FROM_BAR - 1) * BEATS_BAR) != 24 or beat_time(BPM, SWEEP_TO_BAR * BEATS_BAR) != 32:
        errs.append("the sweep over bars 13-16 lasts 8 s, from 24 s to 32 s")
    if not (PT["BASS"]["cutoff"] < PT["PAD"]["cutoff"] < PT["PLUCK"]["cutoff"]):
        errs.append("cutoffs: bass lowest, pad between, pluck brightest")
    # ---- the 16-bar map
    if PER_BAR != [1] * 6 + [2] * 3 + [3] * 7 or sum(PER_BAR) != 33 or sum(b - a + 1 for _, a, b in SECTIONS) != BARS or [(a, b) for _, a, b in SECTIONS] != [(1, 6), (7, 9), (10, 16)]:
        errs.append("map: 1 patch in bars 1-6, 2 in bars 7-9, 3 in bars 10-16 = 33 patch-bars; sections 1-6, 7-9, 10-16")
    if [len(PATCH_BARS[k]) for k in KEYS] != [16, 10, 7]:
        errs.append("bars each patch plays: pad 16, pluck 10, bass 7")
    mb = map_body(1600, "m check")[0]
    if svg_count(mb, "padblk") != 8 or svg_count(mb, "tick") != 10 or svg_count(mb, "bassnote") != 7 or svg_count(mb, "plkblk") != 1 or svg_count(mb, "sect") != 3 or svg_count(mb, "ramp") != 1:
        errs.append("the 16-bar map drawing must hold 8 pad blocks, 10 countdown dots, 7 bass notes, 1 pluck block, 3 sections and 1 ramp")
    for need in (">MIDNIGHT · 18 s<", ">0 s<", ">8 s<", ">16 s<", ">24 s<", ">32 s<", f">{SWEEP_LO} Hz<", f">{SWEEP_HI} Hz<"):
        if need not in mb:
            errs.append(f"the 16-bar map drawing must print {need}")
    if [int(x) for x in re.findall(r'font-size="26" text-anchor="middle" fill="#000" >(\d+)<', mb)][:16] != list(range(1, 17)):
        errs.append("the 16-bar map must number bars 1 to 16")
    # the envelope drawing against the data: polygon corners map back to the key times and levels
    ab = adsr_body(pad, 1500, "a check")[0]
    mpoly = re.search(r'class="env" points="([^"]+)"', ab)
    if not mpoly:
        errs.append("the ADSR drawing has no envelope polygon")
    else:
        pp = [tuple(map(float, q.split(","))) for q in mpoly.group(1).split()]
        x0, y0, w, h = 130, 90, 1220, 320
        back = [((x - x0) / w * float(env_end(pad)), 1 - (y - y0) / h) for x, y in pp]
        want = [(0, 0), (0, 0), (0.8, 1), (1.4, 0.7), (4, 0.7), (5.5, 0)]
        if len(back) != len(want) or any(abs(a - c) > 2e-3 or abs(b - d) > 2e-3 for (a, b), (c, d) in zip(back, want)):
            errs.append(f"the ADSR drawing's corners {back} differ from the envelope data {want}")
    if svg_count(env3_body(1500, "e3 check")[0], "env") != 3:
        errs.append("the three-envelope drawing holds 3 envelopes")
    for need in ("ATTACK 0.8 s", "DECAY 0.6 s", "SUSTAIN LEVEL 70%", "RELEASE 1.5 s", "KEY UP · 4 s", "5.5 s"):
        if need not in ab:
            errs.append(f"the ADSR drawing must print {need}")
    cb = chain_body(1560, "c check")[0]
    if svg_count(cb, "stage") != 6:
        errs.append("the signal chain drawing holds 6 boxes")
    # ---- Logic wording: hedged, and only real features named
    for nm, txt in LOGIC_REF:
        if any(w in txt for w in ("key command", "Automation button", "performance controls", "Virtual Analog", "A key")) and "if your version" not in txt.lower():
            errs.append(f"Logic reference '{nm}' must hedge a version-specific control with 'if your version'")
    joined = " ".join(t for _, t in LOGIC_REF)
    for w in ("Alchemy", "Retro Synth", "init", "oscillator", "filter", "cutoff", "envelope", "LFO", "automation", "Piano Roll", "Mixer", "Bounce", "0 dBFS", "4/4", "120 BPM"):
        if w.lower() not in joined.lower():
            errs.append(f"the Logic quick reference must name {w}")
    for w in ("Ser" + "um", "Mas" + "sive", "Vit" + "al", "Di" + "va", "Omni" + "sphere", "Sylen" + "th", "Quick " + "Sampler", "Sam" + "pler"):
        if w in joined or w in " ".join(" ".join((s[2], s[3], s[4])) for s in SLIDES):
            errs.append(f"only features of Logic Pro are named: '{w}'")
    # ---- the worked example
    for need in ("4/4 at 120 BPM", "240 ÷ 120 = 2 seconds", "3840 ÷ 120 = 32 seconds", "1200 Hz", "0.8 s attack, 0.6 s decay, 70% sustain and 1.5 s release", "4 s", "5.5 s", "2 ms, 200 ms, 0% and 120 ms",
                 "A4 = 440 Hz", "A1 = 55 Hz", "500 Hz", "3000 Hz", "0.5 Hz", "bar 7 beat 3", "bar 9 beat 4", "bar 10 beat 1 at 18 seconds", "600 Hz to 4800 Hz", "3 octaves"):
        if need not in EX_STRONG:
            errs.append(f"the clear plan must say '{need}'")
    # ---- no forbidden themes in any text a buyer reads
    allt = " ".join([THEME, THEME_NOTE, OVERVIEW, " ".join(GOALS), " ".join(f"{a} {b}" for a, b in VOCAB), " ".join(REQS), " ".join(STEPS), " ".join(TIPS), " ".join(CHECK),
                     " ".join(d for _, ds in RUBRIC for d in ds), TN_REINFORCES, " ".join(STRUGGLES), VAR_EASY, VAR_HARD, " ".join(f"{a} {b}" for a, b in RESOURCES), TN_NOTE,
                     " ".join(GRADING), " ".join(d["do"] for d in PACING), SONG_NOTE, VOICE_NOTE, " ".join(t for _, t in LOGIC_REF), EX_STRONG, EX_NOTE, " ".join(EX_QUESTIONS),
                     " ".join(" ".join((s[2], s[3], s[4])) for s in SLIDES)]).lower()
    for w in ("cham" + "pagne", "wine", "beer", "cocktail", "alcohol", "santa", "reindeer", "shopping", "buy "):
        if re.search(rf"\b{re.escape(w.strip())}\b", allt):
            errs.append(f"no alcohol or shopping wording: '{w.strip()}'")
    for w in ("colour", "favour", "centre", "licence", "grey", "metre ", "organis", "recognis", "practise", "analyse", "whilst", "milli-second", "equalis", "normalis", "behaviour", "crotchet", "quaver",
              "initialis", "synthesis", "wobbl" if False else "colourful"):
        if w in allt:
            errs.append(f"US spelling: '{w}'")
    for w in ("qa ", "inspector", "verified by", "--check", "gen.py"):
        if w in allt.replace("verified before", ""):
            errs.append(f"internal wording in buyer-facing text: '{w}'")
    for w in ("wikipedia", "imslp", "apple support", "national geographic", "history.com"):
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
    # ---- the art: drawn in code, no picture file, no real-world object
    if os.path.exists(os.path.join(HERE, "art", "hero.png")):
        errs.append("art/hero.png must not exist: the hero is drawn in code (geometric art only)")
    hb = hero_body()[0]
    if "<image" in hb or "<text" in hb:
        errs.append("the hero is drawn in code with no picture file and no text")
    if "--check" in sys.argv:
        errs += drawing_edge_errors() + footer_gap_errors()
    return errs


COUNT_WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "twelve": 12, "sixteen": 16}


def count_claim_errors(texts):
    """Every stated number of patches, plucks, bars or sections equals the data."""
    errs = []
    allowed_bars = {1, 2, 3, 4, 6, 7, 8, 9, 10, 16}
    for label, t in texts:
        for m in re.finditer(r"\b(\d+) patches\b", t):
            if int(m.group(1)) != 3:
                errs.append(f"{label}: '{m.group(0)}' but there are 3 patches")
        for m in re.finditer(r"(?<![\d.–])\b(\d+) bars\b", t):
            if int(m.group(1)) not in allowed_bars:
                errs.append(f"{label}: '{m.group(0)}' is not a bar count from the plan")
        for m in re.finditer(r"\b(\d+) plucks\b", t):
            if int(m.group(1)) != 10:
                errs.append(f"{label}: '{m.group(0)}' but the countdown has 10 plucks")
        for m in re.finditer(r"\b(\d+) sections\b", t):
            if int(m.group(1)) != 3:
                errs.append(f"{label}: '{m.group(0)}' but there are 3 sections")
    return errs


C1_BANNED = r"\bautomat\w*|\bmacro\b|\bbounce\b|\bmix(ing)?\b|\barrange(ment|d)?\b|\bmidnight\b"
C2_BANNED = r"\bbounce\b|\bmix(ing)?\b|\barrange(ment|d)?\b"


def class_step_errors():
    """A deck slide badged Class 2 does not teach the mix or the bounce (Class 3), and a Class 1 slide does not teach automation, macros, the mix or the 16-bar plan (Classes 2 and 3).
    Title, listen and 'days' slides and slide 3 may preview the whole project."""
    errs = []
    for i, s in enumerate(SLIDES, start=1):
        shown = " ".join((s[2], s[3] if s[1] != "pic" else ""))
        if s[0] == 2 and re.search(C2_BANNED, shown, re.I):
            errs.append(f"deck slide {i} is badged Class 2 but names mix or bounce content, which the pacing page assigns to Class 3")
        if s[0] == 1 and re.search(C1_BANNED, shown, re.I) and s[1] not in ("title", "days", "listen") and i != 3:
            errs.append(f"deck slide {i} is badged Class 1 but teaches Class 2 or 3 content")
    return errs


def verify_outputs(flat, stext, notes):
    errs = []
    alldeck = " ".join(stext + notes)
    txt = " ".join(flat)
    if "No audio" not in notes[0]:
        errs.append("deck slide 1 notes must say 'No audio'")
    for need in ("No audio, recordings, lyrics, notation, presets", "invented plan on paper", "Alchemy", "Retro Synth", "init patch", "oscillator", "envelope", "LFO", "cutoff", "automation",
                 "macro", "120 BPM", "440 × 2", "60 ÷ BPM", "240 ÷ BPM", "3840 ÷ BPM", "midnight", "countdown", "32 seconds", "ADSR", "if your version", "0 dBFS", "starting idea", "any occasion",
                 "Created with the help of digital and AI tools. Notation and answer keys are verified before release."):
        if need.lower() not in txt.lower().replace("- ", "-"):
            errs.append(f"PDF must say: '{need}'")
    if "What changed" in txt or "Kept as I wrote it" in txt or "my project menu" in txt or "my Digital Music Production" in txt:
        errs.append("ORIGINAL kit: no wording about changes to an owner's sheet")
    if "checked by hand" in txt or "handmade" in txt.lower() or "classroom-tested" in txt.lower() or "hand-checked" in txt.lower():
        errs.append("never claim hand checks or classroom testing for a new product")
    if GRADES_TEXT != "9–12" or "Grades 9–12" not in txt:
        errs.append("PDF: 'Grades 9–12'")
    for w in ("colour", "favour", "centre", "licence", "grey", "metre", "organis", "recognis", "practise", "analyse", "whilst", "milli-second", "colourful", "equalis", "crotchet", "initialis"):
        if w in txt.lower().replace("greyscale", ""):
            errs.append(f"US spelling: '{w}' in the PDF")
    if re.search(r"\b(QA|inspector|gen\.py|--check)\b", txt + " " + alldeck):
        errs.append("internal QA wording in buyer-facing text")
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
    # ---- the timing page prints every number
    rc = raw("timing")
    for bpm in TEMPOS:
        row = f"{bpm} " + " ".join(WANT_TEMPO[bpm])
        if row not in rc:
            errs.append(f"timing page: row '{row}' is not printed")
    for need in ("Seconds per beat = 60 ÷ BPM", "Seconds per bar = 4 × 60 ÷ BPM = 240 ÷ BPM", "Seconds for 16 bars = 16 × 240 ÷ BPM = 3840 ÷ BPM", "midnight (bar 10 beat 1, after 9 bars) is at 18 s",
                 "Step 1: set up the project", "5 rounds up", "2160 ÷ BPM", "18 × 120 ÷ 60 = 36 beats = 9 bars", "6 × 120 ÷ 60 = 12 beats", "13 × 120 ÷ 60 = 26 beats"):
        if need.lower() not in rc.lower():
            errs.append(f"timing page must say '{need}'")
    for (lbl, _), want in zip(NOTE_VALUES, ["2.000", "1.000", "0.500", "0.250", "0.125"]):
        if f"{lbl} {want}" not in rc:
            errs.append(f"timing page: note length row '{lbl} {want}' is not printed")
    # ---- the oscillator page
    ro = raw("osc")
    for m in sorted(NOTE_NAMES):
        row = f"{NOTE_NAMES[m]} {m} {WANT_FREQ[m]} {WANT_CYCLE_MS[m]} {NOTE_USE[m]}"
        if row not in ro:
            errs.append(f"oscillator page: row '{row}' is not printed")
    for row in ("Sine only the 1st — 110 Hz", "Triangle odd: 1st, 3rd, 5th… 1 ÷ n² 110, 330, 550, 770 Hz", "Sawtooth all: 1st, 2nd, 3rd… 1 ÷ n 110, 220, 330, 440 Hz", "Square odd: 1st, 3rd, 5th… 1 ÷ n 110, 330, 550, 770 Hz"):
        if row not in ro:
            errs.append(f"oscillator page: harmonic row '{row}' is not printed")
    for need in ("Step 2: start from an init patch", "Frequency = 440 × 2(n − 69) ÷ 12", "A1 55, A2 110, A3 220, A4 440 Hz", "1000 ÷ f milliseconds", "Answers: 1. 220 Hz (110 × 2). 2. 330 Hz (3 × 110). 3. 2.27 ms (1000 ÷ 440). 4. 57 (69 − 12)",
                 "SINE", "TRIANGLE", "SAWTOOTH", "SQUARE", "My oscillators", "A2, E3, A3 and C4; the bass plays A1 and E2"):
        if need.lower() not in ro.lower():
            errs.append(f"oscillator page must say '{need}'")
    # ---- the filter page
    rf = raw("filter")
    for r, w in zip(RATIOS, WANT_ATTEN):
        row = f"{fmt(r)} × cutoff {fmt(r * 1000)} Hz {w} dB"
        if row not in rf:
            errs.append(f"filter page: row '{row}' is not printed")
    if [p["cutoff"] for p in PATCHES] != [1200, 3000, 500]:
        errs.append("model cutoffs: pad 1200, pluck 3000, bass 500 Hz")
    for need in ("Step 3: shape it with the filter", "Model cutoffs: bass 500 Hz, pad 1200 Hz, pluck 3000 Hz", "12 dB per octave", "log2(f2 ÷ f1)", "500, 1000, 2000, 4000 is 3 octaves", "Answers: 1. 3 octaves up. 2. 1 octave up. 3. 2 octaves down. 4. 3 octaves up (log2 8 = 3)",
                 "CUTOFF", "PASSED", "TURNED DOWN", "My filters", "Resonance", "−3 dB at the cutoff"):
        if need.lower() not in rf.lower():
            errs.append(f"filter page must say '{need}'")
    # ---- the envelope page
    re_ = raw("env")
    for p in PATCHES:
        peak, sus, up, lvl, end = WANT_ENV[p["key"]]
        keyup = f"{up} ({p['hold']})"
        row = f"{p['role'].title()} {ms(p['A'])} {ms(p['D'])} {pct(p['S'])} {ms(p['R'])} {peak} {sus} {keyup} {lvl} {end}"
        if row not in re_:
            errs.append(f"envelope page: summary row '{row}' is not printed")
    ts, lv = WANT_PAD_LEVELS
    if "Time (s) " + " ".join(ts) not in re_ or "Level " + " ".join(lv) not in re_:
        errs.append("envelope page: the pad's seven moments and levels are not printed")
    for need in ("Step 4: shape it in time", "Attack: level = t ÷ 0.8", "Decay: level = 1 − 0.3 × (t − 0.8) ÷ 0.6", "Release: level = 0.7 × (1 − (t − 4) ÷ 1.5)", "silent at 4 + 1.5 = 5.5 s",
                 "ATTACK 0.8 s", "DECAY 0.6 s", "SUSTAIN LEVEL 70%", "RELEASE 1.5 s", "KEY DOWN", "KEY UP · 4 s", "already 0%", "Write your own values on your patch cards"):
        if need.lower() not in re_.lower():
            errs.append(f"envelope page must say '{need}'")
    # ---- the LFO page
    rl = raw("lfo")
    for lbl, _ in LFO_VALUES:
        row = f"{lbl} " + " ".join(f"{a} s, {b} Hz" for a, b in zip(WANT_LFO_PERIOD[lbl], WANT_LFO_RATE[lbl]))
        if row not in rl:
            errs.append(f"LFO page: row '{row}' is not printed")
    for need in ("Step 4, continued: add an LFO", "Period = beats × 60 ÷ BPM seconds", "rate in Hz = 1 ÷ period", "4 × 60 ÷ 120 = 2 s", "0.5 Hz", "two full cycles", "ONE CYCLE = 1 BAR = 2 s AT 120 BPM = 0.5 Hz",
                 "OPENS", "CLOSES", "My pad’s LFO"):
        if need.lower() not in rl.lower():
            errs.append(f"LFO page must say '{need}'")
    # ---- the patch cards
    rpa = raw("patch")
    for p in PATCHES:
        for need in (p["role"], p["theme"], f"cutoff near {p['cutoff']} Hz", f"attack {ms(p['A'])}, release {ms(p['R'])}"):
            if need not in rpa:
                errs.append(f"patch page: '{need}' is not printed")
    if rpa.count("What I changed from the init patch") != 3:
        errs.append("patch page: three cards")
    if "Step 5: build the three patches" not in rpa:
        errs.append("patch page must say 'Step 5: build the three patches'")
    # ---- the 16-bar map page
    ra = raw("arrange")
    for num, bar, beat, t in COUNTDOWN:
        if f"{num} Bar {bar}, beat {beat} {exact(t)}" not in ra:
            errs.append(f"16-bar page: countdown row {num} is not printed")
    for ln, a, b in LANES:
        if ln == "AUTOMATION":
            continue
        row = f"{ln.title()} {a}–{b} {b - a + 1} {fmt(beat_time(BPM, (a - 1) * BEATS_BAR))} to {fmt(beat_time(BPM, b * BEATS_BAR))}"
        if row not in ra:
            errs.append(f"16-bar page: lane row '{row}' is not printed")
    for need in ("Step 6: write 16 bars", "16 bars last 32 seconds", "MIDNIGHT · 18 s", "LAST NIGHT", "COUNTDOWN", "FILTER AUTOMATION", "Beat index = (bar − 1) × 4 + (beat − 1); time = index × 0.5 s",
                 "beat index 26 (bar 7 beat 3, 13 s)", "35 (bar 9 beat 4, 17.5 s)", "midnight is index 36 (18 s)", "1 in bars 1–6, 2 in bars 7–9 and 3 in bars 10–16", "33 patch-bars", "My 16 bars"):
        if need.lower() not in ra.lower():
            errs.append(f"16-bar page must say '{need}'")
    # ---- the automation page
    rau = raw("auto")
    for need in ("Step 6, continued: automate and mix", "600 Hz at the start of bar 13 to 4800 Hz at the end of bar 16: 4 bars = 4 × 2 = 8 seconds, from 24 s to 32 s", "600, 1200, 2400, 4800", "log2(4800 ÷ 600) = log2 8 = 3 octaves",
                 "Cutoff (Hz) 600 1200 2400 4800", "A macro idea", "0 dBFS", "plenty of room to spare", "Pad first", "listening test", "Bounce"):
        if need.lower() not in rau.lower():
            errs.append(f"automation page must say '{need}'")
    # ---- the worked example prints its numbers
    rx = raw("example") + " " + raw("example2")
    for t in (100, 120, 130):
        row = f"{t} {dec(bar_len(t), 3)} {dec(piece_len(t), 3)} {dec(beat_time(t, MIDNIGHT_IDX), 3)}"
        if row not in rx:
            errs.append(f"worked example: timing row '{row}' is not printed")
    for need in ("240 ÷ 120 = 2 s", "3840 ÷ 120 = 32 s", "50% half way through its attack (0.4 s)", "85% half way through its decay (1.1 s)", "35% half way through its release (4.75 s)", "3 octaves",
                 "Wave Sawtooth, two layers Square Sawtooth", "Note(s), Hz A2 110.00, E3 164.81, A3 220.00, C4 261.63 A4 440.00 A1 55.00, E2 82.41", "Filter, cutoff Low-pass, 1200 Hz Low-pass, 3000 Hz Low-pass, 500 Hz",
                 "Attack 800 ms 2 ms 5 ms", "Decay 600 ms 200 ms 200 ms", "Sustain 70% 0% 80%", "Release 1.5 s 120 ms 100 ms", "Ends at 5.5 s 0.25 s 0.6 s", "At 13 seconds the first pluck says 10", "At 18 seconds the bass arrives"):
        if need.lower() not in rx.lower():
            errs.append(f"worked example must say '{need}'")
    up = open(os.path.join(HERE, "UPLOAD.md"), encoding="utf8").read()
    errs += step_ref_errors(up, "UPLOAD.md")
    errs += count_claim_errors([("UPLOAD.md", up)])
    if "Grades 9-12" not in up or "`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade`" not in up:
        errs.append("UPLOAD.md: grades 9-12 in the description and section 3")
    if "no audio" not in up.lower() or "Open questions" not in up or "Numbers checked" not in up:
        errs.append("UPLOAD.md: must say no audio is included, record the numbers checked and the open questions")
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
    F = D.files()
    for p in [F["cover"], *F["pv"]]:
        errs += edge_errors(p, os.path.basename(p))
    gen_m = os.path.getmtime(os.path.join(HERE, "gen.py"))
    for p in [F["pdf"], F["deck"], F["deck_pdf"], F["zip"], F["preview"], F["cover"], *F["pv"], F["upload"], F["tpt"]]:
        if os.path.getmtime(p) < gen_m:
            errs.append(f"{os.path.basename(p)} is older than gen.py: rebuild")
    return errs


def check_summary():
    return ("beat = 60 / BPM, bar = 240 / BPM and 16 bars = 3840 / BPM recomputed exactly (fractions), by an independent float method and against hand-typed expectations at five tempos (32 s and midnight at 18 s at 120 BPM); "
            "the countdown (ten plucks on beat indexes 26 to 35 = bar 7 beat 3 to bar 9 beat 4, 13 s to 17.5 s, hand-typed); note frequencies 440 x 2^((n - 69) / 12) for A1 to E5 by formula, by semitone ratio and by hand-typed values, octave doubling and cycle lengths; "
            "sine, triangle, sawtooth and square waves FFT'd for harmonic strengths (1, 1/n, 1/n^2, odd and all) and every drawn wave point checked against the same wave functions; the three ADSR envelopes (exact fractions, key times and levels hand-typed, the pad at seven moments, "
            "the drawing's polygon corners mapped back to the data); LFO periods and rates for six note values at four tempos (hand-typed, period x rate = 1); the example 2-pole low-pass (-0.26, -3.01, -12.30, -24.10, -36.12 dB) and the octave sweep 600 to 4800 Hz = 3 octaves; "
            "the 16-bar map (6 + 3 + 7 bars, 33 patch-bars; 8 pad blocks, 10 countdown dots, 7 bass notes counted in the drawing); every 'Step N' agrees with the project sheet on pages, slides, notes and UPLOAD.md; page references are computed from the plan; "
            "class badges agree with the pacing page; every drawing renders alone on a transparent ground with no ink at its edges; the hero is drawn in code with no picture file; footer gap and dark-box padding on pages and slides; "
            "edges of cover.png and previews clear; no audio, lyrics, notation, existing recordings or student work; only features of Logic Pro are named and version-specific controls are hedged; grades 9-12; tags and subjects are not headings; "
            "no 'what changed' page (ORIGINAL); outputs newer than gen.py.")


# ================================================================ UPLOAD.md, written by gen.py so every number matches the build
def write_upload():
    np_, ns = len(PLAN), len(SLIDES)
    n_teacher = (PLAN.index("example2") + 1) - 1
    n_student = (PLAN.index("reflect") + 1) - (PLAN.index("timing") + 1) + 1
    assert 2 + n_teacher + n_student == np_, "page-count list must total the PDF"
    nt = len(LISTING_TITLE)
    desc = (f"{DESC_START} students design three synth patches in Logic Pro, starting from an initialized patch in Alchemy (or Retro Synth): a warm pad, a pluck and a bass for a New Year countdown. "
            f"They learn the four parts every synth sound is made of: the oscillator (sine, triangle, sawtooth and square waves), the filter (a low-pass cutoff), the envelope (attack, decay, sustain and release) and an LFO, "
            f"and then use automation and a macro idea to move a control over time. Every setting is backed by a number the student works out and a table checks: "
            f"one bar at 120 BPM = 240 ÷ 120 = 2 seconds, 16 bars = 32 seconds, A4 = 440 Hz and A1 = 55 Hz from the frequency formula, the pad's envelope times (0.8 s attack, 0.6 s decay, 70% sustain, 1.5 s release, silent at 5.5 s), "
            f"a 1-bar LFO = 0.5 Hz, and a filter that opens from 600 Hz to 4800 Hz, which is 3 octaves. "
            f"Then the three patches go into a 16-bar piece: a pad, a ten-to-one pluck countdown from bar 7 beat 3 and a bass that arrives at midnight, bar 10, 18 seconds in. "
            f"New Year, New Sound takes {CLASSES} class periods (the pacing guide also shows two and four) and is an original Hudson Beat project; "
            f"the steps are written for Logic Pro, while the ideas (oscillators, filters, envelopes, LFOs, automation) carry over to GarageBand and other music software.\n\n"
            f"WHAT'S INCLUDED (ZIP: {np_}-page PDF = 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page, plus {ns}-slide intro deck as .pptx and PDF)\n"
            f"• Teacher pages: how to use, project overview, setup, a {CLASSES}-class pacing guide with the deck slides for each class, "
            f"two pages of teacher notes (struggles, variations, resources, grading), a Logic quick reference and a worked example (three invented patches with every setting, the numbers behind them and the 16 bars) ({n_teacher} pages)\n"
            f"• Student pages: a timing page (a beat, a bar, the piece and the countdown at five tempos), an oscillator page (four waves, 8 note frequencies, the harmonics of each wave), a filter page (a low-pass curve, how much is turned down, octaves), "
            f"an envelope page (three ADSR shapes drawn to scale and the pad's level at seven moments), an LFO page (period and rate for six note values at four tempos), three patch cards, a 16-bar map with the countdown table, "
            f"an automation and mix page (a 3-octave cutoff sweep, a macro idea, mix, listening-test and bounce checklists), "
            f"the 3-page project sheet (overview, goals, vocabulary, requirements, steps, tips, submission checklist), "
            f"the /{RUBRIC_TOTAL} rubric, a vocabulary page (init patch, oscillator, waveform, filter and cutoff, envelope, LFO, macro, automation), a feedback planner and a reflection page ({n_student} pages)\n"
            f"• Teacher-presented intro deck, {ns} slides with speaker notes on every slide: a think-and-share hook, what the project is, the signal chain, the four waves, the pitch math, the filter, the envelope, the LFO, "
            f"building a patch in Logic, the three patches, the 16-bar map, macro and automation, the mix, what to turn in and the rubric\n\n"
            f"THE THREE CLASS PERIODS\n"
            f"• Class 1: hook; the signal chain; set the tempo to 120 BPM; start from an init patch; the oscillator and the pitch math; the filter\n"
            f"• Class 2: the envelope and the LFO; build all three patches and fill in the patch cards\n"
            f"• Class 3: write the 16 bars, add automation, mix, bounce, present and reflect\n\n"
            f"WHAT STUDENTS LEARN\n"
            f"• Sound design: the oscillator, the filter, the envelope and the LFO, and what each one does to a sound\n"
            f"• Numbers: beats, bars and seconds; note frequencies and the octave; envelope times; LFO periods and rates; octaves of a filter sweep\n"
            f"• Arranging: a pad, a countdown and a bass in 16 bars, with a filter automation move and a macro idea\n"
            f"• Mixing: levels, headroom and parts that can all be heard\n\n"
            f"GOOD TO KNOW\n"
            f"• There is no audio in this resource, no lyrics, no notation, no presets and no student work. Students make every sound themselves from an init patch\n"
            f"• Requires Logic Pro on a Mac with Alchemy or Retro Synth; nobody has to read notation. Where a control may differ between versions, the pages say \"if your version has it\" and describe controls generically\n"
            f"• Rubric: 5 categories scored 1-5, /{RUBRIC_TOTAL}; the final grade is the average of the student's and the teacher's score\n"
            f"• Grades 9-12; music technology or music production classes\n"
            f"• The deck uses the free Oswald and Source Sans 3 fonts (built into Google Slides); install them for PowerPoint or Keynote, or present "
            f"the PDF copy, which shows the intended look\n"
            f"• Every student page prints well in black and white\n\n"
            f"Logic Pro, Alchemy and Retro Synth are products of Apple Inc., named only to describe compatibility. This resource is not affiliated with Apple.\n\n"
            f"Part of the Hudson Beat Logic Pro project series\n"
            f"Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this\n"
            f"Follow the Hudson Beat store for new music resources every week\n\n"
            f"{D.DISCLOSURE_NEW}")
    md = f"""# UPLOAD: New Year, New Sound, original Logic Pro project (TpT 105)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`. This file is written by `gen.py`; edit the text there.

**Files to attach**
- Resource (digital download): `{SLUG}.zip`. It holds three files in a folder "{ZIP_DIR}":
  - `{SLUG}.pdf`: the teacher and student resource, {np_} pages, US Letter portrait.
  - `{SLUG}-intro-deck.pptx`: the teacher-presented intro deck, {ns} slides (16:9), speaker notes and a Class badge on every slide (the three-classes slide carries "Classes 1-3").
  - `{SLUG}-intro-deck.pdf`: a PDF copy of the deck, {ns} pages.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages.

TpT takes one product file, so the PDF, the .pptx and the deck PDF go up together as the ZIP (`files.product` in tpt.json; `zip_contents` lists what is inside). **No audio, video, lyrics, notation, recordings, presets, screenshots, student work or Logic sessions are in the ZIP.**

**Page count, adding up to the PDF:** 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page = {np_} pages; plus {ns} slides = {np_ + ns} for TpT's "Number of pages or slides".

## 1. Title

```
{LISTING_TITLE}
```
({nt} characters; the limit is 80.) The title leaves out New Year, holiday, winter and countdown words because TpT's Seasonal Titles notice blocked a holiday-named title once (see 027); the plain search phrases are "Synth Patch Design", "Alchemy" and "Sound Design". The season stays in the tags, the description and the cover. "Logic Pro" is in the first 30 characters as a compatibility word.

## 2. Description

```
{desc}
```

## 3. Grades

9th, 10th, 11th, 12th (`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade` in tpt.json), as tpt/METADATA-GUIDE.md prescribes for every music-production item.

## 4. Subjects and tags

- Subjects in tpt.json: {"; ".join(SUBJECTS)} (all are in `tpt/SUBJECT-OPTIONS.json` and none is a heading)
- Tags in tpt.json: {", ".join(TAGS)} (five exact entries of `tpt/TAG-OPTIONS.json`, checked with `tools/tpt-validate.py`; the limit is 6). "Holiday" and "Seasonal" are headings and are not used; "New Year" and "Winter" are real entries.
- Formats: PDF (add PowerPoint or ZIP if TpT offers it)
- Answer key: left out of tpt.json (there is none; the worked example is a model)

## 5. Resource type

- Projects
- Unit Plans
- PowerPoint Presentations

## 6. Standards (optional)

National Core Arts Standards, Music (Music Technology, high school): MU:Cr1.1, MU:Cr2.1, MU:Pr6.1, MU:Re7.2. Tag only if it matches how the teacher uses it.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. The price the queue set, at the low end of the $8-12 holiday Logic kit range, for a kit with {np_} pages + {ns} slides, a timing page, oscillator, filter, envelope and LFO pages, three patch cards, a 16-bar map, an automation and mix page and a worked example, listed for January.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the {CLASSES}-class pacing guide, the envelope page, the patch cards and the 16-bar map. "Number of pages or slides" is {np_ + ns} ({np_} pages + {ns} slides).

## 9. Before you click publish

- [ ] **Needs QA approval first.** This is a new kit (not yet on TpT); the Manager releases it only after a QA `**Verdict: APPROVED**`. Season rule: a January kit; list it in the 2-8 week window before the New Year.
- [ ] Cover and previews show "HUDSON BEAT" in type; PDF footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] No school name, logo, student names or work, audio, video, lyrics, recording name or Logic session anywhere (`gen.py --check` scans every output and every file in this folder).
- [ ] **Art.** The cover, the deck and every page drawing are made in code (waveforms, ADSR envelopes, a starburst, a ten-dot countdown): no real-world objects, people or animals, and no generated pictures. The pre-made hero in `tpt/_art/next/new-year-new-sound/` was not used (it shows a keyboard, headphones, a laptop and speakers, and the owner's 1 Dec 2026 rule is geometric and typographic art only), so that folder and its INDEX line are untouched.
- [ ] **Numbers checked (all recomputed in `gen.py --check`).** Beat = 60 / BPM, bar = 240 / BPM, 16 bars = 3840 / BPM: at 120 BPM 0.5 s, 2 s and 32 s, midnight (bar 10 beat 1) at 18 s; the countdown is ten plucks on beats 26 to 35, bar 7 beat 3 (13 s) to bar 9 beat 4 (17.5 s). Frequencies 440 x 2^((n-69)/12): A1 55.00, E2 82.41, A2 110.00, E3 164.81, A3 220.00, C4 261.63, A4 440.00, E5 659.26 Hz. Waves checked by FFT. Envelopes: pad 0.8 s / 0.6 s / 70% / 1.5 s with key up at 4 s, peak 0.8 s, sustain at 1.4 s, silent at 5.5 s; pluck 2 ms / 200 ms / 0% / 120 ms, silent at 0.202 s; bass 5 ms / 200 ms / 80% / 100 ms, key up 0.5 s, ends 0.6 s. LFO periods and rates for six note values at four tempos. Example 2-pole low-pass: -0.26, -3.01, -12.30, -24.10, -36.12 dB at 0.5x, 1x, 2x, 4x, 8x the cutoff. Sweep 600 to 4800 Hz = 3 octaves.
- [ ] **Original project.** Built with `ORIGINAL = True` in `tpt/_dmp2_common/dmp2.py` (like 031 to 101): no "what changed" page and the new disclosure line. The reflection page is the shared Reflection element, scored in the rubric's "Plan & Reflection" row. `dmp2.py` is unchanged; the deck's three-classes badge and the terms-page thank-you note are applied inside `gen.py`.
- [ ] **Logic Pro names to confirm on a Mac with a current Logic.** Alchemy and Retro Synth in the Instrument slot; an init or default patch in the preset menu or Library (hedged: the pages say what to do if there is none); Alchemy's Virtual Analog source and macro or performance controls (hedged); the amplitude envelope, filter, LFO and modulation sections of both synths (described generically); the automation view and its toolbar button or A key (hedged); the Piano Roll's grid, the Mixer (X) and Bounce (Command-B). No Apple page could be read from this build machine, so no menu path is given beyond File > New and File > Bounce.
- [ ] **Open questions for the owner:** (1) **Hero art.** The pre-made hero in `tpt/_art/next/new-year-new-sound/` (keyboard, headphones, laptop, speakers, stars) was left unused under the 1 Dec rule; say if you want it used after all. (2) **Title.** The title has no seasonal word; the cover says "New Year, New Sound". (3) **Init patch.** Whether Logic's Alchemy and Retro Synth offer a preset literally called Init is not confirmed; the kit says "an init or default patch, if your version has one" and tells students what to do if not.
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


if __name__ == "__main__":
    if "--check" not in sys.argv:
        write_upload()
        D.deck_art = deck_art_transparent
    D.main(sys.modules[__name__])
