#!/usr/bin/env python3
"""Logic Pro project kit: Layered Drum Groove (TpT 101): the teacher resource, the intro deck and the listing files.

    python3 gen.py            build everything into this folder (also writes UPLOAD.md and SOURCES.md)
    python3 gen.py --lowres   same, but square images at scale 1 and small page shots (self-check only; --check rejects it)
    python3 gen.py --check    verify content and layout: the loop and cycle math (five layers with loops of 16, 12, 8, 16 and 16 steps; the cycle is the least common multiple of the loop
                              lengths, found three ways: by prime factors, by Python's math.lcm and by counting forward until every loop restarts together = 48 steps = 12 beats = 3 bars of 4/4;
                              seconds per step = 15 / BPM, cycle = 720 / BPM s = 8 s at 90 BPM; repeats per layer, hits per loop and per cycle, the steps where two, three or four layers hit together,
                              silent steps, every pair's meeting step), the 4-against-3 drawing (gaps of 3 and 4 steps meet every 12), the layer map (5 layers entering one cycle at a time over 8 cycles = 64 s),
                              every printed table row against hand-typed values, step grids drawn with exactly the cells and hits the text counts, 'Step N' references, class badges, 'page N' references computed from
                              the page plan, count-vs-drawing, drawings (rendered alone on a transparent ground: no ink within 4 px of the edge), the hero art, files, fonts, fit and overlap, dead space,
                              footer gap, black-box padding, cover and preview edges, banned strings, the sources page and SOURCES.md (every cultural claim and its URL), tpt.json and UPLOAD.md

An ORIGINAL Hudson Beat project (dmp2.ORIGINAL = True, like 063 to 098). Students build a layered hand-drum polyrhythm groove in Logic Pro: five layers whose loops are 16, 12, 8, 16 and 16 steps long run
against each other on the Step Sequencer (Drum Machine Designer or a sampler for the sounds), and the math says when they all come back together. No audio ships. The cultural notes (Kwanzaa as the optional
inspiration) are every one sourced from pages fetched on 30 Nov 2026, listed on the teacher's culture page, in UPLOAD.md and in SOURCES.md. The art is the pre-made hero (art/hero.png), used whole.
The shared builder is ../_dmp2_common/dmp2.py (untouched).
"""
import json
import math
import os
import re
import subprocess
import sys
from collections import Counter
from fractions import Fraction
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "_dmp2_common"))
import dmp2 as D  # noqa: E402

ORIGINAL = True
SLUG = "layered-drum-groove"
TITLE = "Layered Drum Groove"
ACCENT = "#2F7FB8"          # this product's single accent: icy blue, a shade deeper than the hero art's blue (#52A2D4) so small labels read
ACC_LIGHT = "#DCEBF6"
PRICE = "8.00"
CLASSES = 3
GRADES_TEXT = "9–12"
GRADE_SLUGS = ["9th-grade", "10th-grade", "11th-grade", "12th-grade"]
TAGS = ["Christmas-Chanukah-Kwanzaa", "Winter", "Project-based Learning", "Projects", "Activities"]     # exact entries of tpt/TAG-OPTIONS.json, none a heading
SUBJECTS = ["Music", "Music Composition", "Computer Science - Technology"]     # all in SUBJECT-OPTIONS.json, none a heading
ANSWER_KEY = None
LISTING_TITLE = "Logic Pro Layered Drum Groove | Polyrhythm, Step Sequencer | High School"
DESC_START = "Layered hand-drum polyrhythm project for high school music technology:"
DESC_MUST = ["Layered Drum Groove", "polyrhythm", "Step Sequencer", "90 BPM", "48 steps", "8 seconds", "least common multiple", "no audio", "call and response", "Kwanzaa", "720 ÷ BPM"]
ZIP_DIR = "Layered Drum Groove - Hudson Beat"
ZIP_DATE = (2026, 11, 30, 12, 0, 0)
TYPE = "Original Project"
PROJ_LINE = "Music Technology | <i>Layered Drum Groove at 90 BPM</i> | 3 class periods"
DECK_STRAP = "Five loops, one cycle"
REFLECT_ROW = "Plan &amp; Reflection"
# split so this file never contains them (the --check scan reads every file in this folder)
BANNED_EXTRA = ["Rud" + "olph", "Fro" + "sty", "Gri" + "nch", "Santa Claus " + "Is", "Jingle Bell " + "Rock", "Feliz " + "Navidad",
                "Mari" + "ah Carey", "Spoti" + "fy", "You" + "Tube", "Home " + "Alone", "Nin" + "tendo", "Ro" + "land",
                "Star " + "Wars", "Hans " + "Zimmer", "John " + "Williams", "Harry " + "Potter", "Pix" + "ar", "Lord of the " + "Rings",
                "Ak" + "ai", "Ab" + "leton", "FL " + "Studio", "Sound" + "Cloud", "Tik" + "Tok", "Spl" + "ice", "Ser" + "um", "Ama" + "zon",
                "Hallm" + "ark", "Day" + "tona", "Fela " + "Kuti", "Lady" + "smith", "Paul " + "Simon", "Santa" + "na", "Afro" + "beat", "Drum" + "eo"]

# ================================================================ page plan (cover, teacher pages 2-11, student pages 12-27, terms 28)
PLAN = ["cover", "howto", "overview", "culture", "setup", "pacing", "tn1", "tn2", "logicref", "example", "example2",
        "timing", "ratio", "lcm", "pattern", "cycle", "roles", "arrange", "mix", "nguzo", "proj1", "proj2", "proj3", "rubric", "vocab", "present", "reflect", "terms"]


def pg(k):
    return PLAN.index(k) + 1


# ================================================================ the arithmetic (exact fractions; every number is verified in --check)
EX_BPM = 90                                 # the project's tempo
TEMPOS = (80, 90, 100, 110, 120)            # the timing table's rows
STEPS_BEAT = 4                              # 16th-note steps in one beat
BEATS_BAR = 4
STEPS_BAR = STEPS_BEAT * BEATS_BAR          # 16
ARR_CYCLES = 8                              # the arrangement is 8 cycles long
RATIO_STEPS = 12                            # the 4-against-3 drawing

# ---- the five layers: name, icon, role, pitch 1-3, loop length in steps, pan (a starting idea), what to use, what it plays, hits (grid steps of one loop)
SOUNDS = [("LOW DRUM", "drum", "PULSE", 1, 16, "CENTER", "A low hand-drum sound from Drum Machine Designer, or a low tom or conga-type sample", "3 hits in a loop of 16 steps: grid steps 1, 7 and 11", [1, 7, 11]),
          ("BELL", "bell", "BELL", 3, 12, "RIGHT", "A bell, woodblock or other high, short, ringing sound", "7 hits in a loop of 12 steps: grid steps 1, 3, 4, 6, 8, 9 and 11", [1, 3, 4, 6, 8, 9, 11]),
          ("SHAKER", "shaker", "TEXTURE", 3, 8, "LEFT", "A shaker, rattle or a soft closed-hand sound", "5 hits in a loop of 8 steps: grid steps 1, 3, 4, 5 and 7", [1, 3, 4, 5, 7]),
          ("HIGH CALL", "conga", "CALL", 2, 16, "LEFT", "A mid or high hand-drum sound, open tone", "4 hits in the first half of a loop of 16 steps: grid steps 1, 4, 6 and 7", [1, 4, 6, 7]),
          ("HIGH ANSWER", "conga", "ANSWER", 2, 16, "RIGHT", "The same drum sound, or a close relative of it", "4 hits in the second half of a loop of 16 steps: grid steps 9, 12, 14 and 16", [9, 12, 14, 16])]
NSND = len(SOUNDS)                          # 5
LAYERS = [s[0] for s in SOUNDS]
LOOP = {s[0]: s[4] for s in SOUNDS}
HITS = {s[0]: s[8] for s in SOUNDS}
PAN = {s[0]: s[5] for s in SOUNDS}
PITCH_W = {1: "LOW", 2: "MID", 3: "HIGH"}
ROLES = [("PULSE", "A slow, steady anchor", "the low drum"), ("BELL", "A short pattern the others line up against", "the bell"),
         ("TEXTURE", "Small, quick hits that fill the gaps", "the shaker"), ("CALL", "A phrase that asks", "the high call"), ("ANSWER", "A phrase that replies", "the high answer")]

CYCLE = math.lcm(*[LOOP[l] for l in LAYERS])               # 48 (also found by prime factors and by counting in --check)
REPS = {l: CYCLE // LOOP[l] for l in LAYERS}              # how many times each loop plays in one cycle
HITS_CYCLE = {l: len(HITS[l]) * REPS[l] for l in LAYERS}   # hits each layer plays in a cycle
HITS_LOOP = {l: len(HITS[l]) for l in LAYERS}
ALL_HITS = sum(HITS_CYCLE.values())                        # 91
STEPS_PLAYED = ALL_HITS
LOOP_TOTAL = sum(LOOP.values())                            # 68 cells in the five loop grids
LOOP_HIT_TOTAL = sum(HITS_LOOP.values())                   # 23


def cycle_steps(layer):
    """The cycle steps (1 to 48) on which a layer hits: its loop repeats REPS times."""
    return sorted(r * LOOP[layer] + s for r in range(REPS[layer]) for s in HITS[layer])


HIT_STEPS = {l: cycle_steps(l) for l in LAYERS}
COUNT = {s: sum(1 for l in LAYERS if s in HIT_STEPS[l]) for s in range(1, CYCLE + 1)}      # layers hitting on each cycle step
BY_COUNT = {n: [s for s in range(1, CYCLE + 1) if COUNT[s] == n] for n in range(0, NSND + 1)}
BUSY = [s for s in range(1, CYCLE + 1) if COUNT[s] >= 3]                                     # three or more layers on one step
PAIRS = [(a, b) for i, a in enumerate(LAYERS) for b in LAYERS[i + 1:]]                       # 10 pairs of layers


def spb(bpm):
    """Seconds per beat = 60 / BPM."""
    return Fraction(60, bpm)


def step_len(bpm):
    """Seconds per 16th-note grid step = 15 / BPM (a beat holds four steps)."""
    return Fraction(15, bpm)


def loop_len(n, bpm):
    """Seconds for a loop of n steps = n x 15 / BPM."""
    return n * step_len(bpm)


def cycle_len(bpm):
    """Seconds for the whole cycle: CYCLE steps x 15 / BPM = 720 / BPM."""
    return CYCLE * step_len(bpm)


def step_time(bpm, s):
    """Seconds from the start of a cycle to cycle step s (1 to 48): (s - 1) x 15 / BPM."""
    return (s - 1) * step_len(bpm)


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


def meter(x, cy, level, cls="dot"):
    """Three dots, `level` of them filled."""
    out = []
    for i in range(3):
        on = i < level
        out.append(f'<circle class="{cls} {"on" if on else "off"}" cx="{x + i * 40:.1f}" cy="{cy:.1f}" r="13" fill="{ACCENT if on else "#fff"}" stroke="#000" stroke-width="3.5"/>')
    return "".join(out)


# ---- the layer map: the cycle in which each layer enters, over 8 cycles
ENTER = {"LOW DRUM": 1, "BELL": 2, "SHAKER": 3, "HIGH CALL": 4, "HIGH ANSWER": 5}
ARR_SECTIONS = [("ENTRANCES", 1, 5), ("FULL GROOVE", 6, 8)]


def cycles_of(layer):
    return list(range(ENTER[layer], ARR_CYCLES + 1))


def layers_in_cycle(c):
    return [l for l in LAYERS if c in cycles_of(l)]


PER_CYCLE = [len(layers_in_cycle(c)) for c in range(1, ARR_CYCLES + 1)]          # 1, 2, 3, 4, 5, 5, 5, 5
LAYER_CYCLES = sum(PER_CYCLE)                                                     # 30
ARR_SECONDS = ARR_CYCLES * cycle_len(EX_BPM)                                      # 64 s

# ================================================================ the project text (original; students read these pages)
CULTURE_NOTE = ("This project was written for the late-December weeks, and its optional inspiration is Kwanzaa, a cultural celebration of African American culture and heritage that begins on December 26. "
                "The rhythm and math work stands on its own: students do not need to celebrate Kwanzaa, and the same project works with any theme (page @CULTURE). "
                "Every fact about Kwanzaa in this kit is checked against a source named on that page.")
THEME = ("A groove is made of layers, and in a polyrhythm the layers have loops of different lengths, so they line up, drift apart and line up again. Here five hand-drum, bell and shaker layers with loops of "
         "16, 12, 8, 16 and 16 steps run together on a step grid. The math tells students exactly when everything lands together again: after 48 steps, which is 8 seconds at 90 BPM. "
         "Students make every sound themselves, so no recording or existing piece is used anywhere in the project.")
BUILD_NOTE = ("The skills here are the ones every layered groove needs: a tempo that is worked out, not guessed; patterns on a step grid; loops of different lengths and the least common multiple that says when they restart together; "
              "a call and a response; and a mix that keeps each layer clear. They carry over to any loop-based music, in any style.")
RHYTHM_NOTE = ("The rhythm ideas are described in general terms. A polyrhythm is two or more rhythms played at once that are not readily heard as coming from one another; a cross-rhythm is a regular shift of some beats "
               "against others; call and response is a phrase answered by another. Writers on African and diasporic music say cross-rhythm and bell or timeline patterns are widely found there, but drum traditions differ by place and people, "
               "so this kit does not say that any one pattern is the music of any one people or holiday.")
OVERVIEW = ("Build a layered hand-drum polyrhythm groove in Logic Pro. Students work out a tempo of 90 BPM with timing math, set five layers on a step grid with loops of 16, 12, 8, 16 and 16 steps, and find the least common multiple "
            "of those lengths: the cycle, 48 steps long, 8 seconds at 90 BPM. They count the hits each layer plays, find the steps where layers land together, split two layers into a call and an answer, "
            "pick sounds and a pan for each layer, and arrange 8 cycles, adding one layer at a time. Nobody needs to read music: every pattern is drawn on a grid.")
GOALS = ["Plan the groove with timing math: one 16th-note step = 15 ÷ BPM seconds (166.67 ms at 90 BPM), one beat = 60 ÷ BPM seconds, one cycle of 48 steps = 720 ÷ BPM seconds (8 s)",
         "Find the cycle of five loops of different lengths by the least common multiple, and say how many times each loop plays and how many hits each layer plays in a cycle",
         "Build five patterns on a Step Sequencer grid, split a call and an answer across the loop, and find the steps where three or more layers hit together",
         "Choose sounds and a pan for each layer and arrange 8 cycles, adding one layer at a time, then mix so every layer can still be heard"]
VOCAB = [("Polyrhythm", "Two or more rhythms played at once that are not readily heard as coming from one another, such as 4 hits against 3"),
         ("Cross-rhythm", "A regular shift of some beats against another pattern, so the two keep crossing, such as 3 against 4"),
         ("Loop length", "How many grid steps a pattern lasts before it starts again: here 8, 12 or 16 steps"),
         ("Cycle", "The time after which all the loops start together again: here 48 steps"),
         ("Least common multiple", "The smallest number that every loop length divides into exactly: for 8, 12 and 16 it is 48"),
         ("Call and response", "One phrase asks (the call) and another replies (the response), like a conversation in music"),
         ("Bell pattern", "A short repeating pattern, often on a bell or high drum, that the other parts line up against; also called a timeline"),
         ("Pan", "Where a sound sits between the left and right speakers")]
REQS = ["Choose 90 BPM, set the project tempo and fill in the timing page: one step = 15 ÷ BPM s (page @TIMING)",
        "Work out the loop lengths and the cycle: 3 against 4 and the least common multiple of 16, 12 and 8 (pages @RATIO and @LCM)",
        "Build the five loops on a step grid and count the hits in each (page @PATTERN)",
        "Map one full cycle of 48 steps, find where layers coincide and write the call and answer (page @CYCLE)",
        "Choose a sound and a pan for each layer and set the loops up in Logic Pro (page @ROLES)",
        "Arrange 8 cycles, adding one layer at a time; mix with the checklist and bounce (pages @ARRANGE and @MIX)",
        "Present your groove and reflect on your choices (pages @PRESENT and @REFLECT)"]
FILE_NAME = "“Your Name – Layered Drum Groove”"
STEP_NAMES = ["Plan the timing", "Choose the loop lengths", "Build the loops", "Find the cycle", "Set the sounds", "Arrange and mix", "Present &amp; get feedback"]
STEPS = ["<b>Plan the timing</b> — Use the timing page (page @TIMING) to work out how long one step, one beat and one cycle last at 90 BPM, and set the project tempo",
         "<b>Choose the loop lengths</b> — See why 4 hits against 3 meet every 12 steps (page @RATIO), then find the least common multiple of your five loop lengths (page @LCM)",
         "<b>Build the loops</b> — Draw each layer’s loop on a step grid and count its hits (page @PATTERN; quick reference: page @LOGICREF)",
         "<b>Find the cycle</b> — Map all 48 steps, mark where layers land together and write the call and the answer (page @CYCLE)",
         "<b>Set the sounds</b> — Choose a sound, a pan and a loop length for each layer and set them up in Logic Pro (page @ROLES)",
         "<b>Arrange and mix</b> — Add one layer at a time over 8 cycles (page @ARRANGE), mix with the checklist (page @MIX) and bounce",
         "<b>Present &amp; get feedback</b> — Write three questions you want classmates to answer about your groove. Play it, point out each layer as it enters and the steps where layers land together, "
         "and answer at least 2 of each classmate’s questions. Then reflect (page @REFLECT)."]
TIPS = ["Work out the tempo first: every later number, from one step to the whole 8 cycles, comes from 90 BPM.",
        "Solo two layers at a time and listen for the steps where they land together before you add the third.",
        "Keep the loops simple at first. A layer with fewer hits is easier to hear against another.",
        "Save a new version of your project at the end of each class, so you can always go back."]
CHECK = ["Bounced .mp3 or .wav of your groove, 8 cycles long",
         "Zipped .logicx project file handed in",
         f"Files named correctly: {FILE_NAME}",
         "Timing page, loop grids and cycle map handed in",
         "Rubric self-score done (page @RUBRIC)",
         "I can say my tempo, how long one cycle lasts, the cycle length in steps and when each layer enters"]
RUBRIC_NOTE = "Each category is scored 1–5. Score yourself first; the final grade is the average of your score and your teacher’s."
LEVELS = [1, 2, 3, 4, 5]
RUBRIC = [
    ("Timing & Math", ["No timing or loop math", "A tempo is chosen but the math is missing or wrong", "Tempo set at 90 BPM with some correct timing values",
                       "Correct step, beat and cycle lengths and a correct least common multiple", "All math correct, plus every layer’s repeats and hits per cycle, clearly explained"]),
    ("Loops & Layers", ["No loops", "Loops that do not repeat or are all the same length", "Five layers, but a loop is the wrong length or the grid is off",
                        "Five layers with loops of 16, 12, 8, 16 and 16 steps drawn and counted", "Loops that fit together, with a clear call and answer"]),
    ("Cycle & Coincidence", ["No cycle map", "A cycle is named but not mapped", "A 48-step map with some coincidences found",
                             "A correct 48-step map with the steps where three or more layers hit", "A correct map with a clear listening plan for the busiest steps"]),
    ("Sound & Mix", ["No arrangement or mix", "Layers only, no plan for entrances", "Layers enter, but the mix is unclear or clipping",
                     "8 cycles with one layer entering at a time, a pan for each layer and no clipping", "A balanced mix in which every layer can be heard, ending on time"]),
    ("Plan & Reflection", ["Plans, presentation or reflection missing", "Thin plan; little to say about choices", "Plan and reflection complete, with basic detail",
                           "Correct timing math, loop grids and cycle map; thoughtful reflection", "Insightful reflection and a polished presentation"]),
]
RUBRIC_TOTAL = 25
RUBRIC_SHORT = ["Correct timing math and a correct cycle",
                "Five loops of different lengths, counted",
                "A 48-step map with coincidences found",
                "One layer at a time and a clear mix",
                "Insightful reflection and a polished presentation"]
RUBRIC_SLIDE_LINE = "Scored 1–5 · final grade = average of your score and mine, out of 25"
RUBRIC_ROW_PITCH = 0.86
RUBRIC_LINE_Y = 6.3

TN_REINFORCES = ("Teaches how layered rhythm is built and why loops of different lengths sound the way they do. Students work out a tempo with arithmetic, draw loops of 16, 12 and 8 steps on a step grid, "
                 "find the cycle with the least common multiple, count hits and coincidences, and arrange and mix the layers, all in Logic Pro.")
STRUGGLES = ["The loops drift or never line up: check that the project tempo is 90 BPM and every loop length is set in steps, then count the grid (pages @TIMING and @PATTERN).",
             "The least common multiple is confusing: list the multiples of each length until one number is on every list, or use prime factors (page @LCM).",
             "The layers sound like a blur: solo two layers at a time, use fewer hits, and give each layer its own pan and sound (pages @CYCLE and @ROLES).",
             "A loop restarts early or late in Logic Pro: the region or pattern length must be exactly 12, 8 or 16 steps; check it against the loop grid (pages @PATTERN and @LOGICREF)."]
VAR_EASY = ("Use three layers (low drum, bell and shaker, loops of 16, 12 and 8 steps, cycle 48 steps), the patterns on page " + str(pg("pattern")) + " as written, arrange 6 cycles and use a ready-made drum kit.")
VAR_HARD = ("Change one loop length (to 10 or 6 steps) and work out the new cycle and the new coincidences before building it, or compose a second, different call and answer for cycles 6 to 8 "
            "(page " + str(pg("cycle")) + ").")
RESOURCES = [("Timing page (page @TIMING)",
              "Milliseconds per step and per beat and seconds per loop and per cycle at five tempos, the way back from seconds to steps, and a plan for the student’s own tempo."),
             ("Ratio and LCM pages (pages @RATIO and @LCM)",
              "A 4-against-3 drawing, the least common multiple of the five loop lengths by prime factors, how often each loop plays and when every pair of layers meets again."),
             ("Loop grids and cycle map (pages @PATTERN and @CYCLE)",
              "Five loops drawn on step grids with a hit count for each, a blank grid, a 48-step cycle map with a count of layers on each step and a call-and-answer plan."),
             ("Layer table and layer map (pages @ROLES and @ARRANGE)",
              "A table of sounds, roles, loop lengths and pans, an 8-cycle layer map with entrance times in seconds, and a mix checklist."),
             ("Culture notes and worked example (pages @CULTURE, @NGUZO and @EXAMPLE–@EXAMPLE2)",
              "Sourced notes on the optional inspiration with an alternative theme, a page that lists the seven principles, and an invented groove at 90 BPM. A model, not a template.")]
TN_NOTE = ("A good listening day: play each groove and ask the class two questions. Which layer came in at each cycle, and where did you hear layers land together? "
           "Can you hear the call and then the answer? If a layer is hard to hear, find it on the layer map together. This kit includes no recordings and names no existing music.")
GRADING = ["The rubric: five categories, each scored 1–5, /25 (page @RUBRIC). Students score themselves first; the final grade is the "
           "average of their score and yours.",
           "Timing & Math (rubric row 1): check the timing page and the least common multiple (pages @TIMING and @LCM).",
           "Loops & Layers (rubric row 2): compare the loop grids with what plays and count the hits (pages @PATTERN and @ROLES).",
           "Cycle & Coincidence (rubric row 3): check the 48-step map and the list of steps where three or more layers hit (page @CYCLE).",
           "Sound & Mix (rubric row 4): play the whole groove and find each entrance on the layer map; check the mix checklist (pages @ARRANGE and @MIX).",
           "Plan & Reflection (rubric row 5): the timing page, the feedback questions and the Reflection page (page @REFLECT) are the evidence."]
PACING = [
    {"n": 1, "owner": "Hear the idea, work out the timing, find the cycle and build the five loops.",
     "do": "Slides 1–10: the think-and-share, the project, the three classes, the inspiration and how to treat it, polyrhythm, 4 against 3, the timing math, the least common multiple and the five loops. Hand out the timing, ratio, LCM and loop-grid pages. "
           "Before they leave, students have a tempo set to 90 BPM and five loops drawn on grids.",
     "slides": (1, 10), "pages": ["timing", "ratio", "lcm", "pattern", "proj1", "proj2", "proj3", "vocab"],
     "deck": "Polyrhythm · the math · five loops"},
    {"n": 2, "owner": "Map the cycle, split the call and the answer and set up the sounds in Logic Pro.",
     "do": "Slides 11–14: the 48-step cycle, where layers coincide, call and response, the Logic steps and the layer table. Demonstrate the Step Sequencer with two layers, then walk the room with one question: "
           "how long is your cycle, in steps and in seconds?",
     "slides": (11, 14), "pages": ["cycle", "roles", "present"], "deck": "The cycle · coincidences · call and response"},
    {"n": 3, "owner": "Arrange 8 cycles, mix, bounce, present and reflect.",
     "do": "Slides 15–20: the layer map, the mix, what to turn in, the rubric, presentation day and the wrap-up. Students arrange, mix, bounce and present.",
     "slides": (15, 20), "pages": ["arrange", "mix", "nguzo", "rubric", "present", "reflect"], "deck": "Layer map · mix · checklist · presentations"},
]
PACING_EXTRA = (
    '<div class="cols" style="margin-top:4pt;gap:14pt"><div class="box acc-b"><span class="k">The one thing to do on Class 1</span>'
    '<p style="margin:0;font-size:10.6pt">Make sure every student leaves with the project tempo set to 90 BPM and five loops drawn on grids with the loop lengths 16, 12, 8, 16 and 16, so that Class 2 '
    'is all cycle, call and answer, and sounds. Check the loop grids before they go.</p></div>'
    '<div class="box"><span class="k">With two or four periods</span><p style="margin:0;font-size:10.6pt"><b>Two classes:</b> Class 1 is the timing, the math and the five loops; '
    'Class 2 is the cycle, the sounds, the arrangement, the mix and short presentations. <b>Four classes:</b> keep Classes 1 and 2, then spend Class 3 on the arrangement and the mix, and '
    'Class 4 on presentations and reflection.</p></div></div>')
PACING_SIZE = 10.6
TN2_SIZE = 9.6

SONG_NOTE = ("No audio, recordings, lyrics or notation are included, and no existing piece, artist or album is named. Students make every "
             "sound themselves. The patterns are original to this kit.")
VOICE_NOTE = ("Students make their OWN groove. They do not sample recordings, videos or games, and they do not copy anyone else’s patterns. The sounds are the ones that come with Logic Pro or ones the students record themselves.")
CREDITS = ["The timing page, the ratio and LCM pages, the loop grids, the cycle map, the layer table, the layer map, the checklists and the worked example: original work, Hudson Beat. "
           "The five patterns are original; no recording, notation or published pattern is included. The cultural and rhythm notes are summarized from the sources listed on page " + str(pg("culture")) + ".",
           "The cover illustration was made with digital and AI tools. No audio, video, album art, screenshots, presets, templates or "
           "chart data from other sources are included. No student work is included. The mixing guidance is general practice, "
           "given as starting points to set by ear."]
LOGIC_INTRO = ("Where to find the tools a Layered Drum Groove is likely to use. Demonstrate what your class needs on Classes 1 and 2 and then "
               "let students work. Names are from current Logic Pro versions; labels move between versions, so check yours.")
LOGIC_REF = [("Project and tempo", "File › New…, then a Software Instrument track. Set the project tempo in the control bar to 90 BPM and keep the time signature at 4/4. "
              "Set the snap or grid value to 16th notes (if your version shows one) so that every hit lands on a step."),
             ("Drums and sounds", "Add a Drum Machine Designer track (if your version has it) and load a low drum, a high drum, a bell and a shaker, or use a ready-made kit. Quick Sampler or Sampler (if your version has them) can play "
              "a sound the student records. Use only sounds that come with Logic Pro or that you record yourself."),
             ("Step Sequencer", "The Step Sequencer (if your version has it) shows one row for each sound and a column for each step: turn a step on to make a hit. Look in its settings for the pattern length "
              "(Apple’s guide has a topic on changing the musical length of a pattern), and for the step rate: 16th notes make four steps a beat. Labels and controls differ between versions."),
             ("Loops of different lengths", "If your version lets each row, or each pattern, run at its own length, set 16, 12, 8 and 16 steps. If it does not, make one pattern for each layer and set the length of its region: "
              "16 steps is 4 beats, 12 steps is 3 beats and 8 steps is 2 beats. Loop the region (look for a Loop option in the region’s settings, if your version has it) so it repeats until the cycle is over."),
             ("Piano Roll option", "Instead of the Step Sequencer (if your version has it), draw notes in the Piano Roll with the grid set to 16th notes: a hit on grid step 1 is on the beat, grid step 5 is the next beat. "
              "Region length and looping work the same way."),
             ("Sound and pan", "Open the Mixer (the key command is X by default, if your version has it) and turn each channel’s pan knob toward the side you chose on page " + str(pg("roles")) + ". Pan is a starting idea: move it by ear. "
              "Set levels so no layer hides another, and keep the master peak below 0 dBFS with room to spare."),
             ("Layer entrances", "Arrange your regions along the timeline in cycles of 48 steps (3 bars of 4/4, or 12 beats). Look for the Marker track (if your version has one) to name each cycle. "
              "Start each layer’s region at the cycle you chose on the layer map, or mute and unmute tracks."),
             ("Mixer and bounce", "Set levels and pan in the Mixer. Then File › Bounce › Project or Section (Command-B), MP3 or WAV, for the whole groove. "
              "In Finder, Control-click the .logicx and choose Compress.")]
PRESENT_CHECK = [f"Files named {FILE_NAME}; the .mp3 or .wav and the zipped .logicx handed in",
                 "Reflection page done (page @REFLECT)", "Three questions for classmates written",
                 "Rubric self-score done (page @RUBRIC)"]
VOCAB_PROMPT = "Where it shows up in my groove:"
TN1_EXTRA = (
    '<div class="box acc-b" style="margin-top:4pt"><span class="k">Where this kit helps with each struggle</span><ul style="margin:0">'
    '<li style="font-size:12pt;margin-bottom:3pt">Loops that drift: the timing page (page @TIMING) gives the length of a step, a loop and the cycle at five tempos, and the loop grids (page @PATTERN) show every hit.</li>'
    '<li style="font-size:12pt;margin-bottom:3pt">The least common multiple: the ratio page (page @RATIO) starts with 4 against 3, and the LCM page (page @LCM) finds 48 by prime factors and by counting.</li>'
    '<li style="font-size:12pt;margin-bottom:3pt">A blur of layers: the cycle map (page @CYCLE) shows how many layers hit on every step, and the layer table (page @ROLES) gives each layer its own sound and pan.</li>'
    '<li style="font-size:12pt;margin-bottom:0">A wrong loop length: the quick reference (page @LOGICREF) says what each length is in beats, and the worked example (pages @EXAMPLE–@EXAMPLE2) shows a full set of choices.</li></ul></div>')
TN1_SIZE = 12.0
PROJ_SIZE = 10.9
VOCAB_GAP = 5
LOGIC_SIZE = 10.2
PROJ1_EXTRA = ""
RUBRIC_EXTRA = ('<div class="box acc-b" style="margin-top:6pt;padding:5pt 10pt"><span class="k">Evidence to look at</span>'
                '<p style="margin:0;font-size:9.6pt;line-height:1.35">Timing &amp; Math: pages @TIMING, @RATIO and @LCM. Loops &amp; Layers: pages @PATTERN and @ROLES. Cycle &amp; Coincidence: page @CYCLE. '
                'Sound &amp; Mix: pages @ARRANGE and @MIX. Plan &amp; Reflection: pages @TIMING, @PRESENT and @REFLECT.</p></div>')

# ================================================================ the worked example: an invented groove at 90 BPM
EX_STEP_S = step_len(EX_BPM)                 # 1/6 s
EX_CYCLE_S = cycle_len(EX_BPM)               # 8 s
EX_WEAK = "I will make a drum groove with some drums and a bell, and it will sound cool and like a big celebration."
EX_STRONG = ("My groove is in 4/4 at 90 BPM. One 16th-note step lasts 15 ÷ 90 = 0.1666… seconds (166.67 ms), one beat 60 ÷ 90 = 0.6666… seconds and one cycle 720 ÷ 90 = 8 seconds. "
             "My 5 layers have loops of 16, 12, 8, 16 and 16 steps, so the cycle is the least common multiple, 48 steps = 12 beats = 3 bars. In one cycle the low drum plays 3 times, the bell 4 times, the shaker 6 times, the call 3 times and the answer 3 times, "
             "which is 9 + 28 + 30 + 12 + 12 = 91 hits. Three or more layers land together on 14 of the 48 steps, and four layers land together on grid steps 1, 23, 33 and 39. "
             "My arrangement is 8 cycles = 64 seconds: one layer enters at the start of each of cycles 1 to 5, at 0, 8, 16, 24 and 32 seconds, and all 5 layers play in cycles 5 to 8.")
EX_QUESTIONS = ["Could you hear each layer enter, and which one was easiest to hear?",
                "Where did you hear the call and then the answer?",
                "Which step did you hear as the busiest, and why?"]
EX_NOTE = ("the low drum plays from the first cycle, so the pulse is steady; the call and the answer sit in different halves of the 16-step loop, so they never hit on the same step; "
           "the shaker is the busiest layer, so it is panned to one side and kept quiet")

# ================================================================ drawings (all in code, labels logged for the fit check)
def icon(kind, x, y, s=1.0):
    """A 64 x 64 line icon, drawn at (x, y) scaled by s. Strokes are 4 units; every shape stays at least 3 units inside the 64 x 64 box."""
    k = f'<g transform="translate({x:.1f},{y:.1f}) scale({s})" fill="#fff" stroke="#000" stroke-width="4" stroke-linejoin="round" stroke-linecap="round">'
    if kind == "drum":
        k += (f'<path d="M10 18 V44 A22 9 0 0 0 54 44 V18"/><ellipse cx="32" cy="18" rx="22" ry="9" fill="{ACC_LIGHT}"/>'
              f'<line x1="32" y1="27" x2="32" y2="44" stroke-width="3"/>')
    elif kind == "conga":
        k += (f'<path d="M14 16 L22 56 H42 L50 16"/><ellipse cx="32" cy="16" rx="18" ry="8" fill="{ACC_LIGHT}"/>'
              f'<line x1="19" y1="36" x2="45" y2="36" stroke-width="3"/>')
    elif kind == "bell":
        k += (f'<path d="M32 8 C18 8 14 22 14 34 C14 44 8 48 8 52 H56 C56 48 50 44 50 34 C50 22 46 8 32 8 Z" fill="{ACC_LIGHT}"/>'
              f'<line x1="32" y1="52" x2="32" y2="58" stroke-width="5"/>')
    elif kind == "shaker":
        k += (f'<ellipse cx="32" cy="22" rx="16" ry="15" transform="rotate(-20 32 22)" fill="{ACC_LIGHT}"/><line x1="36" y1="35" x2="42" y2="56"/>'
              f'<line x1="26" y1="18" x2="33" y2="22" stroke-width="3"/><line x1="29" y1="12" x2="36" y2="17" stroke-width="3"/>')
    elif kind == "send":
        k += (f'<circle cx="14" cy="32" r="8" fill="{ACC_LIGHT}"/><line x1="24" y1="32" x2="50" y2="32"/><polyline points="42,24 50,32 42,40"/>')
    else:
        raise ValueError(kind)
    return k + "</g>"


ICON_KINDS = ("drum", "conga", "bell", "shaker", "send")
LAYER_FILL = {"LOW DRUM": "#000", "BELL": ACCENT, "SHAKER": "#666", "HIGH CALL": ACCENT, "HIGH ANSWER": ACC_LIGHT}


def roles_body(W=1600, name="roles"):
    """The layer table: 5 rows, each an icon, the layer's name, its role chip, a 3-dot pitch meter, a loop-length chip and a pan chip."""
    out = []
    top = 70
    rh = 92
    cols = {"snd": 120, "role": 450, "pitch": 700, "loop": 1000, "pan": 1280}
    out.append(f'<rect x="0" y="6" width="{W - 40}" height="46" rx="8" fill="#000"/>')
    for key, lbl in (("snd", "LAYER"), ("role", "ROLE"), ("pitch", "PITCH"), ("loop", "LOOP"), ("pan", "PAN")):
        out.append(D.t_(cols[key] + (0 if key != "snd" else -60), 40, lbl, 26, 700, anchor="start", fill_="#fff"))
        D.lab(name + " heads", lbl, 26, 200)
    chip = {"PULSE": ("#000", "#fff"), "BELL": (ACCENT, "#fff"), "TEXTURE": ("#fff", "#000"), "CALL": (ACC_LIGHT, "#000"), "ANSWER": (ACC_LIGHT, "#000")}
    panchip = {"CENTER": ("#000", "#fff"), "LEFT": (ACCENT, "#fff"), "RIGHT": ("#fff", "#000")}
    for i, (nm, ic, role, p, ln, pan, _, _, _) in enumerate(SOUNDS):
        y = top + i * rh
        out.append(f'<rect class="row" x="0" y="{y}" width="{W - 40}" height="{rh - 8}" fill="{"#f4f4f4" if i % 2 == 0 else "#fff"}" stroke="#bbb" stroke-width="2"/>')
        out.append(f'<g class="icon">{icon(ic, 18, y + 8, 1.0)}</g>')
        out.append(D.t_(cols["snd"], y + 52, nm, 28, 700, anchor="start"))
        D.lab(name + " names", "HIGH ANSWER", 28, cols["role"] - cols["snd"] - 30)
        fl, tc = chip[role]
        out.append(f'<rect class="chip" x="{cols["role"]}" y="{y + 18}" width="170" height="42" rx="21" fill="{fl}" stroke="#000" stroke-width="3.5"/>')
        out.append(D.t_(cols["role"] + 85, y + 48, role, 26, 700, fill_=tc))
        D.lab(name + " chips", "TEXTURE", 26, 150)
        out.append(meter(cols["pitch"], y + 39, p))
        out.append(D.t_(cols["pitch"] + 124, y + 48, PITCH_W[p], 24, 700, anchor="start", fill_="#222"))
        D.lab(name + " words", "MEDIUM", 24, 110)
        lbl = f"{ln} STEPS"
        out.append(f'<rect class="lchip" x="{cols["loop"]}" y="{y + 18}" width="200" height="42" rx="21" fill="#fff" stroke="#000" stroke-width="3.5"/>')
        out.append(D.t_(cols["loop"] + 100, y + 48, lbl, 26, 700))
        D.lab(name + " lchips", "16 STEPS", 26, 180)
        fl, tc = panchip[pan]
        out.append(f'<rect class="pchip" x="{cols["pan"]}" y="{y + 18}" width="190" height="42" rx="21" fill="{fl}" stroke="#000" stroke-width="3.5"/>')
        out.append(D.t_(cols["pan"] + 95, y + 48, pan, 26, 700, fill_=tc))
        D.lab(name + " pchips", "CENTER", 26, 170)
    bot = top + NSND * rh
    cap = f"{NSND} layers, {len(ROLES)} roles: a pulse, a bell, a texture, a call and an answer. Pan is a starting idea. The dots are what to listen for, not measurements."
    out.append(D.t_((W - 40) / 2, bot + 28, cap, 23, 700, "Source Sans 3"))
    D.lab(name + " cap", cap, 23, W - 80)
    return padded("".join(out), W - 40, bot + 44, 16)


def loops_body(W=1500, name="loops", blank=False):
    """The five loops, one row each, each as long as its loop: 16, 12, 8, 16 and 16 cells. Cells carry class="cell", hit cells class="hit"."""
    gx = 250
    cw = 66
    ch = 58
    top = 78
    out = []
    for s in range(1, STEPS_BAR + 1):
        out.append(D.t_(gx + (s - 0.5) * cw, 56, str(s), 21, 700, "Source Sans 3", fill_="#222"))
    out.append(D.t_(gx - 14, 56, "STEP", 21, 700, anchor="end", fill_=ACCENT))
    for ln, nm in enumerate(LAYERS):
        y = top + ln * (ch + 12)
        n = LOOP[nm]
        out.append(D.t_(gx - 14, y + 38, nm, 24, 700, anchor="end"))
        D.lab(name + " lanes", "HIGH ANSWER", 24, gx - 22)
        for s in range(n):
            out.append(f'<rect class="cell" x="{gx + s * cw}" y="{y}" width="{cw}" height="{ch}" fill="{"#f4f4f4" if (s // 4) % 2 == 0 else "#fff"}" stroke="#bbb" stroke-width="1.5"/>')
        if not blank:
            for s in HITS[nm]:
                out.append(f'<rect class="hit" x="{gx + (s - 1) * cw + 5}" y="{y + 7}" width="{cw - 10}" height="{ch - 14}" rx="5" fill="{LAYER_FILL[nm]}" stroke="#000" stroke-width="2.5"/>')
        for k in range(n // 4 + 1):
            x = gx + k * 4 * cw
            out.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + ch}" stroke="#000" stroke-width="{4 if k in (0, n // 4) else 2.5}"/>')
        out.append(f'<rect x="{gx}" y="{y}" width="{n * cw}" height="{ch}" fill="none" stroke="#000" stroke-width="4"/>')
        lbl = f"{n} steps" + ("" if blank else f", {HITS_LOOP[nm]} hits")
        out.append(D.t_(gx + n * cw + 16, y + 38, lbl, 22, 700, anchor="start", fill_=ACCENT))
        D.lab(name + " lens", "16 steps, 4 hits", 22, 190)
    bot = top + NSND * (ch + 12) - 12
    cap = (f"Five loops: {LOOP_TOTAL} steps in all, {LOOP_HIT_TOTAL} hits in one pass of each. Each beat is 4 steps. " if not blank else "Draw each loop. Count its steps and hits.")
    out.append(D.t_(gx + 8 * cw, bot + 38, cap, 23, 700, "Source Sans 3"))
    D.lab(name + " cap", cap, 23, 16 * cw + 100)
    return padded("".join(out), W, bot + 54, 16)


def cycle_body(W=1600, name="cycle"):
    """The whole cycle: one lane for each of the 5 layers by 48 steps (3 bars of 16). Cells class="cell", hits class="hit", loop restarts class="rst", the count of layers on each step class="cnt",
    steps with three or more layers class="co"."""
    gx = 225
    pw = W - gx - 34
    cw = pw / CYCLE
    ch = 44
    top = 104
    bot = top + NSND * ch
    out = []
    for ln in range(NSND):
        for s in range(CYCLE):
            out.append(f'<rect class="cell" x="{gx + s * cw:.1f}" y="{top + ln * ch}" width="{cw:.1f}" height="{ch}" fill="{"#f4f4f4" if (s // 4) % 2 == 0 else "#fff"}" stroke="#bbb" stroke-width="1.2"/>')
    for ln, nm in enumerate(LAYERS):
        out.append(D.t_(gx - 14, top + ln * ch + 30, nm, 21, 700, anchor="end"))
        D.lab(name + " lanes", "HIGH ANSWER", 21, gx - 22)
        for s in HIT_STEPS[nm]:
            out.append(f'<rect class="hit" x="{gx + (s - 1) * cw + 2:.1f}" y="{top + ln * ch + 6}" width="{cw - 4:.1f}" height="{ch - 12}" rx="3" fill="{LAYER_FILL[nm]}" stroke="#000" stroke-width="2"/>')
        for r in range(1, REPS[nm]):
            x = gx + r * LOOP[nm] * cw
            out.append(f'<line class="rst" x1="{x:.1f}" y1="{top + ln * ch}" x2="{x:.1f}" y2="{top + (ln + 1) * ch}" stroke="#000" stroke-width="5"/>')
    for k in range(CYCLE // 4 + 1):
        x = gx + k * 4 * cw
        out.append(f'<line x1="{x:.1f}" y1="{top}" x2="{x:.1f}" y2="{bot}" stroke="{"#000" if k % 4 == 0 else "#777"}" stroke-width="{4 if k % 4 == 0 else 1.8}"/>')
    out.append(f'<rect x="{gx}" y="{top}" width="{pw}" height="{bot - top}" fill="none" stroke="#000" stroke-width="4"/>')
    for b in range(CYCLE // STEPS_BAR):
        out.append(D.t_(gx + b * STEPS_BAR * cw + 10, 34, f"BAR {b + 1}", 24, 700, anchor="start", fill_=ACCENT))
    for k in range(CYCLE // 4):
        out.append(D.t_(gx + (k * 4 + 0.5) * cw, 84, str(k * 4 + 1), 19, 700, "Source Sans 3", fill_="#222"))
    out.append(D.t_(gx - 14, 84, "STEP", 20, 700, anchor="end", fill_=ACCENT))
    cy = bot + 36
    out.append(D.t_(gx - 14, cy + 8, "LAYERS", 21, 700, anchor="end", fill_=ACCENT))
    for s in range(1, CYCLE + 1):
        x = gx + (s - 0.5) * cw
        if COUNT[s] >= 3:
            out.append(f'<circle class="co" cx="{x:.1f}" cy="{cy}" r="13" fill="{ACCENT}"/>')
        out.append(D.t_(x, cy + 8, str(COUNT[s]), 20, 700, "Source Sans 3", fill_="#fff" if COUNT[s] >= 3 else "#222", extra='class="cnt"'))
    cap = (f"{CYCLE} steps = {CYCLE // STEPS_BEAT} beats = {CYCLE // STEPS_BAR} bars. {ALL_HITS} hits in all. The number row counts the layers on each step; "
           f"a filled dot marks {len(BUSY)} steps with three or more.")
    out.append(D.t_(gx + pw / 2, cy + 56, cap, 23, 700, "Source Sans 3"))
    D.lab(name + " cap", cap, 23, pw)
    cap2 = "The thick marks show where a loop starts again."
    out.append(D.t_(gx + pw / 2, cy + 90, cap2, 22, 500, "Source Sans 3"))
    D.lab(name + " cap2", cap2, 22, pw)
    return padded("".join(out), W, cy + 106, 16)


ARR_BAND = LAYER_FILL


def arr_body(W=1600, name="arrange"):
    """The layer map: 8 cycles of 8 seconds at 90 BPM, 5 layers (one for each row) entering one cycle at a time, the number of layers in each cycle and the start second of every cycle."""
    gx = 215
    pw = W - gx - 34
    cw = pw / ARR_CYCLES
    rh, gap = 50, 8
    top = 134
    out = []
    for nm, a, b in ARR_SECTIONS:
        x0 = gx + (a - 1) * cw
        out.append(f'<rect class="sec" x="{x0 + 2:.1f}" y="10" width="{(b - a + 1) * cw - 4:.1f}" height="44" rx="8" fill="{ACCENT if nm == "FULL GROOVE" else "#000"}"/>')
        lbl = f"{nm} {a}–{b}"
        out.append(D.t_(x0 + (b - a + 1) * cw / 2, 40, lbl, 22, 700, fill_="#fff"))
        D.lab(name + " sections", "FULL GROOVE 6–8", 22, 3 * cw - 14)
    for c in range(1, ARR_CYCLES + 1):
        out.append(D.t_(gx + (c - 0.5) * cw, 96, f"CYCLE {c}", 22, 700))
    D.lab(name + " cycles", "CYCLE 8", 22, cw - 10)
    out.append(D.t_(gx - 14, 96, "CYCLE", 22, 700, anchor="end", fill_=ACCENT))
    for r, nm in enumerate(LAYERS):
        y = top + r * (rh + gap)
        out.append(f'<rect class="lane" x="{gx}" y="{y}" width="{pw}" height="{rh}" fill="#fff" stroke="#bbb" stroke-width="2"/>')
        out.append(D.t_(gx - 14, y + rh / 2 + 8, nm, 21, 700, anchor="end"))
        D.lab(name + " rows", "HIGH ANSWER", 21, gx - 24)
        cs = cycles_of(nm)
        out.append(f'<rect class="block" x="{gx + (cs[0] - 1) * cw + 2:.1f}" y="{y + 5}" width="{len(cs) * cw - 4:.1f}" height="{rh - 10}" rx="7" fill="{ARR_BAND[nm]}" stroke="#000" stroke-width="3"/>')
    bot = top + NSND * (rh + gap) - gap
    cy = bot + 30
    out.append(D.t_(gx - 14, cy + 36, "LAYERS", 21, 700, anchor="end", fill_=ACCENT))
    for c in range(1, ARR_CYCLES + 1):
        out.append(D.t_(gx + (c - 0.5) * cw, cy + 34, str(PER_CYCLE[c - 1]), 24, 700, extra='class="cnt"'))
    for c in range(1, ARR_CYCLES + 2):
        x = gx + (c - 1) * cw
        out.append(f'<line x1="{x:.1f}" y1="{top - 8}" x2="{x:.1f}" y2="{bot + 12}" stroke="#000" stroke-width="3" stroke-dasharray="9 7"/>')
        s = (c - 1) * EX_CYCLE_S
        out.append(D.t_(x, cy + 86, exact(s), 24, 700, anchor="start" if c == 1 else ("end" if c == ARR_CYCLES + 1 else "middle")))
    out.append(D.t_(gx - 14, cy + 86, "SECONDS", 21, 700, anchor="end", fill_=ACCENT))
    D.lab(name + " rows", "SECONDS", 21, gx - 24)
    cap = f"{ARR_CYCLES} cycles at {EX_BPM} BPM = {fmt(ARR_SECONDS)} seconds, with {NSND} layers. The number row shows how many layers sound in each cycle."
    out.append(D.t_(gx + pw / 2, cy + 134, cap, 23, 700, "Source Sans 3"))
    D.lab(name + " cap", cap, 23, pw)
    return padded("".join(out), W, cy + 150, 16)


def ratio_body(W=1500, name="ratio"):
    """Four evenly spaced hits against three in 12 steps: lane 1 hits on grid steps 1, 4, 7 and 10 (every 3 steps), lane 2 on 1, 5 and 9 (every 4 steps), lane 3 marks the steps where both hit.
    Cells class="cell" (36), hits class="hit" (4 + 3 + 1 = 8)."""
    gx = 300
    pw = W - gx - 60
    cw = pw / RATIO_STEPS
    ch = 74
    top = 70
    lanes = [("4 IN 12 STEPS", [1, 4, 7, 10], "#000"), ("3 IN 12 STEPS", [1, 5, 9], ACCENT)]
    both = sorted(set(lanes[0][1]) & set(lanes[1][1]))
    lanes.append(("BOTH TOGETHER", both, ACC_LIGHT))
    out = []
    for s in range(1, RATIO_STEPS + 1):
        out.append(D.t_(gx + (s - 0.5) * cw, 52, str(s), 23, 700, "Source Sans 3", fill_="#222"))
    out.append(D.t_(gx - 16, 52, "STEP", 22, 700, anchor="end", fill_=ACCENT))
    for ln, (nm, hs, fl) in enumerate(lanes):
        y = top + ln * (ch + 10)
        for s in range(RATIO_STEPS):
            out.append(f'<rect class="cell" x="{gx + s * cw:.1f}" y="{y}" width="{cw:.1f}" height="{ch}" fill="{"#f4f4f4" if (s // 4) % 2 == 0 else "#fff"}" stroke="#bbb" stroke-width="1.5"/>')
        for s in hs:
            out.append(f'<rect class="hit" x="{gx + (s - 1) * cw + 6:.1f}" y="{y + 9}" width="{cw - 12:.1f}" height="{ch - 18}" rx="6" fill="{fl}" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(gx - 16, y + 48, nm, 24, 700, anchor="end"))
        D.lab(name + " lanes", "BOTH TOGETHER", 24, gx - 24)
        out.append(f'<rect x="{gx}" y="{y}" width="{pw:.1f}" height="{ch}" fill="none" stroke="#000" stroke-width="4"/>')
    bot = top + 3 * (ch + 10) - 10
    for s in range(1, RATIO_STEPS + 1):
        if s in lanes[0][1] or s in lanes[1][1]:
            x = gx + (s - 0.5) * cw
            out.append(f'<line x1="{x:.1f}" y1="{top + 8}" x2="{x:.1f}" y2="{bot - 8}" stroke="{ACCENT}" stroke-width="2" stroke-dasharray="4 6" opacity="0.5"/>')
    cap = f"Gaps of 3 and 4 steps meet only on grid step 1, then again at grid step {RATIO_STEPS + 1}, which is step 1 of the next loop: 3 × 4 = {RATIO_STEPS}."
    out.append(D.t_(gx + pw / 2, bot + 40, cap, 23, 700, "Source Sans 3"))
    D.lab(name + " cap", cap, 23, pw)
    return padded("".join(out), W, bot + 58, 16)


def hero_body():
    """The pre-made art (art/hero.png, used whole and unchanged). The viewBox is the whole 1400 x 1400 file plus 24 units of clear padding on every side, which --check proves from the file."""
    return (f'<image href="../art/hero.png" x="{-HX}" y="{-HY}" width="1400" height="1400"/>', HW, HH)


HX, HY, HW, HH = -24, -24, 1448, 1448

DRAWINGS = {"hero": hero_body, "ratio": lambda: ratio_body(1500, "ratio deck"), "loops": lambda: loops_body(1500, "loops deck"), "cycle": lambda: cycle_body(1600, "cycle deck"),
            "roles": lambda: roles_body(1600, "roles deck"), "arrange": lambda: arr_body(1600, "arrange deck")}
DRAWING_PX = {"hero": 1340, "ratio": 1900, "loops": 1900, "cycle": 2000, "roles": 2000, "arrange": 2000}
SIDE = {"ratio": ["4 hits against 3 in 12 steps", "They land together on grid step 1 only"],
        "loops": ["Loop lengths 16, 12, 8, 16 and 16", "23 hits in one pass of all five"],
        "cycle": ["48 steps = 12 beats = 3 bars", "91 hits; 14 steps have 3 or more"],
        "roles": ["5 layers, 5 roles", "Each layer gets a sound and a pan"],
        "arrange": ["One layer enters in each of cycles 1 to 5", "8 cycles at 90 BPM are 64 seconds"]}
# extra drawings used on pages only, rendered alone on a transparent ground by --check as well
PAGE_DRAWINGS = {"ratio-page": lambda: ratio_body(1500, "ratio page"), "loops-page": lambda: loops_body(1500, "loops page"), "loops-blank-page": lambda: loops_body(1500, "loops blank page", blank=True),
                 "cycle-page": lambda: cycle_body(1600, "cycle page"), "roles-page": lambda: roles_body(1600, "roles page"), "arrange-page": lambda: arr_body(1600, "arrange page")}


def label_extras():
    for k, fn in PAGE_DRAWINGS.items():
        fn()


# ================================================================ intro deck: (class, kind, title, body, speaker notes)
SLIDES = [
    (1, "title", "Layered Drum Groove", "Five loops, one cycle",
     "Class 1, the first minute. No audio is included in this deck. Open with the idea: you will build a groove from five layers of drum, bell and shaker, each with a loop of a different length, "
     "and use math to find out exactly when they all land together again. Nobody needs to read music, and no existing recording or piece is used."),
    (1, "listen", "Hear the groove", "Think, then share|Teacher: read aloud, no audio plays. A low drum pulses slowly. A bell repeats a short pattern. A shaker ticks away, and two high drums trade a call and an answer.|"
     "Which layer would you build the groove around?|When might all the layers land together?|How could you keep every layer clear?",
     "Read the scene aloud slowly and ask the three questions. Take a few answers. Nothing is played from a speaker. Students will name the low drum or the bell. Write their words on the board. "
     "The project turns each idea into a tool with a number attached: a tempo, a step grid, a least common multiple and a mix."),
    (1, "bullets", "What is the Layered Drum Groove?", "Build a groove from five layers of drum, bell and shaker|Work out the tempo: 90 BPM|Find the cycle with the least common multiple|Arrange 8 cycles, one layer at a time",
     "The project in four lines. Every student builds five layers on a step grid in Logic Pro, with loops of 16, 12, 8, 16 and 16 steps. They work out the tempo with arithmetic, find the cycle by the least common multiple, "
     "count hits and the steps where layers land together, split a call and an answer, choose a sound and a pan for each layer, and arrange 8 cycles with one layer entering at a time. No audio ships: students make every sound."),
    (1, "days", "Three classes", "",
     "The shape of the project. Class 1: hook, polyrhythm, the timing math, the least common multiple and the five loops. Class 2: the 48-step cycle, the call and the answer, and the sounds in Logic Pro. "
     "Class 3: arrange, mix, bounce, present and reflect. The badge on this slide reads Classes 1 to 3 because it covers all three. With two classes, do the math and the loops in Class 1 and the rest in Class 2; "
     "with four, add a day for presentations. Hand out the timing page now."),
    (1, "bullets", "About the optional theme", "Kwanzaa: created in 1966, December 26 to January 1|It is a cultural celebration of African American heritage|You do not need to celebrate it: any theme works|No pattern here is called Kwanzaa music",
     f"Class 1. Read this slide as a short, respectful note, not a lesson in the holiday. Facts, each sourced on page {pg('culture')}: Kwanzaa was created in 1966 by Maulana Karenga and is celebrated from December 26 to January 1; "
     "One source calls it a secular holiday, and another calls it a week of festivities honoring African American culture and heritage. Students do not need to celebrate it, and nobody should be asked about their own family. "
     "The sources do not say that any drum or rhythm is Kwanzaa music, so this kit does not say it either. For another theme, use any celebration your class chooses; the math does not change."),
    (1, "bullets", "Polyrhythm", "Two or more rhythms played at the same time|4 hits against 3 and 3 against 2 are classic examples|Many writers say cross-rhythm is common in West Africa|A bell pattern is a short line the others lock onto",
     "Class 1. A polyrhythm is the use of two or more rhythms at the same time that are not readily heard as coming from one another. Three evenly spaced notes against two, and four against three, are the standard examples. "
     "Writers on West African and sub-Saharan music describe cross-rhythm as central to many traditions and describe key patterns, also called bell or timeline patterns, as a reference line for the other parts; "
     "scholars also debate how to analyze them, and traditions differ by place and people, so keep these as broad statements. Sources are on the culture page."),
    (1, "pic", "4 against 3", "ratio",
     f"Class 1. Twelve steps, three beats. One row has 4 evenly spaced hits, on grid steps 1, 4, 7 and 10: a gap of 3 steps. The other has 3 evenly spaced hits, on grid steps 1, 5 and 9: a gap of 4 steps. "
     f"They land together only on grid step 1, and again at grid step 13, which is step 1 of the next loop, because 3 × 4 = 12. That is the idea behind the whole project. The ratio page is page {pg('ratio')}."),
    (1, "bullets", "The math: 90 BPM", "One 16th-note step lasts 15 ÷ 90 = 0.1666… s (166.67 ms)|One beat lasts 60 ÷ 90 = 0.6666… s (666.67 ms)|A loop of n steps lasts n × 15 ÷ 90 seconds|At any tempo, 48 steps last 720 ÷ BPM seconds",
     f"Class 1, the key idea. A beat holds four 16th-note steps, so one step lasts 15 divided by the tempo: 15 ÷ 90 is 0.1666 repeating seconds, printed 166.67 milliseconds (the exact value is one sixth of a second). "
     f"One beat is 60 ÷ 90 = 0.6666 repeating, 666.67 ms. A 16-step loop lasts 2.667 s, a 12-step loop 2 s and an 8-step loop 1.333 s. 48 steps last 48 × 15 ÷ 90 = 8 seconds, or 720 ÷ BPM at any tempo. The timing page is page {pg('timing')}."),
    (1, "bullets", "The least common multiple", "Loop lengths in steps: 16, 12, 8, 16 and 16|16 = 2 × 2 × 2 × 2, 12 = 2 × 2 × 3, 8 = 2 × 2 × 2|LCM = 2 × 2 × 2 × 2 × 3 = 48 (most 2s, one 3)|After 48 steps every loop starts again together",
     f"Class 1. The least common multiple of the lengths is the first step count that every loop divides into exactly. By prime factors, 16 is four 2s, 12 is two 2s and a 3, and 8 is three 2s, so the LCM uses four 2s and one 3: 2 × 2 × 2 × 2 × 3 = 48. "
     f"Check by counting: 16 goes into 48 three times, 12 four times and 8 six times. That is 48 steps, which is 12 beats, 3 bars of 4/4 and 8 seconds at 90 BPM. The LCM page is page {pg('lcm')}; it also lists when each pair of layers meets again."),
    (1, "pic", "Five loops", "loops",
     f"Class 1. The five loops on a step grid, each as long as its loop: the low drum has 16 steps and 3 hits, the bell 12 steps and 7 hits, the shaker 8 steps and 5 hits, the high call 16 steps and 4 hits and the high answer 16 steps and 4 hits. "
     f"That is 68 cells and 23 hits in one pass of each. The call uses the first half of its loop and the answer the second half. The Step Sequencer (if your version has it) shows the same grid. "
     f"Students draw their own loops on the blank grid on page {pg('pattern')}."),
    (2, "pic", "One full cycle", "cycle",
     f"Class 2. All five loops laid out over one cycle of 48 steps, 3 bars of 16. The low drum, the call and the answer play 3 times, the bell 4 times and the shaker 6 times, which is 9 + 28 + 30 + 12 + 12 = 91 hits. "
     f"The number row counts the layers on each step: 14 of the 48 steps have three or more layers, four layers land together on grid steps 1, 23, 33 and 39, and 5 steps are silent. At 90 BPM grid step 23 is at (23 − 1) × 15 ÷ 90 = 3.667 seconds. "
     f"The cycle page is page {pg('cycle')}."),
    (2, "bullets", "Call and response", "A call is a phrase that asks; an answer replies|The call uses grid steps 1 to 8 of its 16-step loop|The answer uses grid steps 9 to 16|They never hit on the same step",
     "Class 2. Call and response is a succession of two distinct phrases that works like a conversation in music; the phrases can be sung, played or both, and it is found in many musical traditions. "
     "In this kit the high call plays on grid steps 1, 4, 6 and 7 and the high answer on grid steps 9, 12, 14 and 16 of the same 16-step loop, so the answer always follows the call. "
     "Students write their own call and answer on the cycle page and pan the two to opposite sides."),
    (2, "steps", "Set up the loops in Logic", "Add a Drum Machine Designer track and load the sounds, if your version has it|Open the Step Sequencer and set the step rate to 16th notes|Turn steps on to match your loop grids|"
     "Set each loop’s length in steps, if your version lets you|Loop the regions so they repeat for 48 steps",
     f"Class 2. Demonstrate on the projector. Add a Drum Machine Designer track (if your version has it) and load a low drum, a high drum, a bell and a shaker. Open the Step Sequencer and turn on the steps of your first loop. "
     f"Then set the pattern length: 16, 12 or 8 steps. Apple's guide has a topic on changing the musical length of a pattern, but labels and controls move between versions; if yours cannot run rows at different lengths, "
     f"make one pattern for each layer and loop its region. The quick reference on page {pg('logicref')} hedges where versions differ."),
    (2, "pic", "Layers, roles and pan", "roles",
     f"Class 2. The layer table: 5 layers, each with an icon, a role, a pitch, a loop length and a pan. The low drum is the pulse, the bell is the short pattern the others line up against, the shaker adds texture, and the high call and answer trade phrases. "
     f"The pans are starting ideas, not rules: the call is left and the answer right, so the reply seems to come from across the room. The dots describe what to listen for. The table is on page {pg('roles')}."),
    (3, "pic", "The layer map", "arrange",
     f"Class 3. An 8-cycle arrangement at 90 BPM, 8 seconds a cycle, 64 seconds in all. One layer enters at the start of each of cycles 1 to 5, at 0, 8, 16, 24 and 32 seconds: the low drum, the bell, the shaker, the high call and the high answer. "
     f"All 5 layers play in cycles 5 to 8. The number row shows how many layers sound in each cycle: 1, 2, 3, 4, 5, 5, 5 and 5, which is 30 layer-cycles. Every entrance falls on a cycle start, where all the loops restart together. "
     f"The layer map is on page {pg('arrange')}."),
    (3, "bullets", "Mix: keep every layer clear", "Set the low drum first, then add the bell and shaker|Give each layer its own sound and pan|Leave the master below 0 dBFS with room to spare|Solo two layers at a time to hear where they meet",
     f"Class 3. Set the low drum first because it carries the pulse, then bring in the bell, the shaker and the two high drums. Give each layer a different sound and a different place between the speakers; the shaker is the busiest layer, so keep it quiet. "
     f"Leave plenty of headroom on the master and keep the peak below 0 dBFS. The mix checklist is on page {pg('mix')}, and the quick reference is page {pg('logicref')}."),
    (3, "check", "What you turn in", "Bounced .mp3 or .wav, 8 cycles long|Zipped .logicx project|Named: Your Name – Layered Drum Groove|Timing page, loop grids and cycle map|Reflection page|Rubric self-score and three questions",
     "Class 3. The submission checklist, shortened to fit the slide. Show where students hand in. The file name is Your Name, then Layered Drum Groove. Check the length before students bounce: "
     "the bounce should run all 8 cycles, which is 64 seconds at 90 BPM; the timing page shows how long one cycle is at other tempos."),
    (3, "rubric", "How it’s scored", "",
     "The rubric: five categories, each scored 1 to 5, for a total out of 25. Students score themselves first; the final grade is the average of their score and yours. "
     "The slide reads the 5 column of each category aloud. Hand out the rubric page so students can self-score before they present."),
    (3, "bullets", "Presentation day", "Play your groove from the top|Point out each layer as it enters|Your three questions for classmates|Answer at least 2 of each classmate’s questions",
     "Class 3, presentations. Each student plays the groove and points out each entrance, the call and the answer and one step where several layers land together, with the cycle number. Students write three "
     "questions they want classmates to answer, and answer at least two of each classmate's. Ask the class which layer was easiest to hear and which was hardest."),
    (3, "closer", "One last thing…", "Work out the tempo.|Find the cycle.|Give every layer its own sound.|Then let them all land together.",
     "Close with the listening day: play a groove and ask the class whether they could hear each layer enter and where the layers landed together. A groove that nobody can take apart by the fifth cycle is a groove that was well planned. "
     "Ask a few students which choice did the most for their groove. No audio is included in this resource; the sounds are the students' own."),
]
SHOTS1 = [("pacing", "Pacing guide", "3 class periods, slide by slide"), ("pattern", "Loop grids", "five loops on a step grid"),
          ("cycle", "Cycle map", "48 steps, every hit counted")]
SHOTS2 = [1, 7, 10, 11, 14, 15]
SHOTS3 = [("timing", "Timing math"), ("lcm", "The LCM"), ("pattern", "Loop grids"), ("cycle", "Cycle map"), ("roles", "Layer table"), ("arrange", "Layer map"),
          ("culture", "Culture notes"), ("mix", "Mix")]
PREVIEW_PICKS = ["pacing", "pattern", "cycle", "arrange"]

COVER_A = "Hand drums, bell, shaker, one cycle"
COVER_C = "Logic Pro · 90 BPM · Step Sequencer · Polyrhythm"
PDF_COVER = dict(a=26, b=42, c=15, art=5.0)
SQ_COVER = dict(a=36, b=140, c=27, art=470, gap=20)
SQ_B_LINES = ["Layered", "Drum Groove"]
SQ_SUB = "3 class periods · five loops, one 8-second cycle"
SQ_HEADS = {1: ("Ready to teach Monday", 76, "Pacing, loop grids, cycle map and the /25 rubric in one PDF", 28),
            2: ("Intro deck included", 76, f"{len(SLIDES)} editable slides (.pptx + PDF) with speaker notes on every slide", 28),
            3: ("Everything inside", 72, "Timing math, LCM, loop grids, cycle map and worked example", 28)}
SQ_BANDS = {1: "90 BPM <em>·</em> five loops <em>·</em> 48-step cycle",
            2: "Polyrhythm <em>·</em> Step Sequencer <em>·</em> layer map",
            3: f"{len(PLAN)} pages <em>·</em> US Letter PDF <em>·</em> no audio included"}


# ================================================================ small page helpers
CSS_CC = ("<style>table.cc td { text-align: center; padding: 2pt 3pt; font-size: 9.4pt; line-height: 1.15; } table.cc th { text-align: center; font-size: 9pt; } "
          "table.cc td.l { text-align: left; } table.cc tr.hi td { background: #eef5fb; }</style>")
SHORT = {"LOW DRUM": "LOW", "BELL": "BELL", "SHAKER": "SHAKER", "HIGH CALL": "CALL", "HIGH ANSWER": "ANSWER"}


def sub(n):
    return "".join("₀₁₂₃₄₅₆₇₈₉"[int(c)] for c in str(n))


def prime_factors(n):
    out, p = [], 2
    while n > 1:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    return out


def factors_text(n):
    return " × ".join(str(p) for p in prime_factors(n))


def lcm_by_primes(ns):
    """The LCM by prime factors: each prime as often as the most any length uses it."""
    best = {}
    for n in ns:
        c = Counter(prime_factors(n))
        for p, k in c.items():
            best[p] = max(best.get(p, 0), k)
    out = 1
    for p, k in best.items():
        out *= p ** k
    return out


def lcm_by_counting(ns):
    """Count forward until a step count divides by every length."""
    s = 1
    while any(s % n for n in ns):
        s += 1
    return s


def multiples(n, upto):
    return [n * k for k in range(1, upto // n + 1)]


def howto_page(n, wm=False):
    parts = [("Teacher pages", "howto", "example2", "How to use, overview, culture notes and sources, setup, pacing, teacher notes, Logic quick reference, worked example (2 pages)"),
             ("Student pages", "timing", "reflect", "Timing page, ratio and LCM pages, loop grids, cycle map, layer table, layer map, mix checklist, optional principles page, "
              "project sheet (3 pages), rubric, vocabulary, feedback planner, reflection page"),
             ("Intro deck (separate file)", None, None, f"{len(SLIDES)} slides, .pptx + PDF, speaker notes on every slide")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{('pages ' + str(D.IX(f)) + '–' + str(D.IX(l))) if f else 'deck'}</td>"
                  f"<td>{u}</td></tr>" for a, f, l, u in parts)
    inner = (f'<div class="cols"><div>'
             f'{D.H2("What this is", True)}'
             f'<p style="font-size:12pt;line-height:1.45">A {CLASSES}-class-period layered drum groove project for high school music technology. Every '
             f'student builds five layers of hand drum, bell and shaker with loops of different lengths: they work out the timing, draw each loop on a step grid, find the cycle after which all the loops start together with the '
             f'least common multiple, count the hits and coincidences, choose sounds and a pan, and arrange and mix 8 cycles, one layer entering at a time. Students plan with simple arithmetic, present the result and reflect on it. It is an original Hudson Beat project.</p>'
             f'{D.H2("Quick start")}<ol>'
             f'<li style="margin-bottom:5pt">Read the pacing guide (page {D.IX("pacing")}) and the teacher notes (pages {D.IX("tn1")}–{D.IX("tn2")}).</li>'
             f'<li style="margin-bottom:5pt">Read the culture notes and sources (page {D.IX("culture")}) before you present the optional theme.</li>'
             f'<li style="margin-bottom:5pt">Look at the timing, ratio, LCM, loop grid, cycle and layer pages (pages {D.IX("timing")}–{D.IX("roles")}) and the setup (page {D.IX("setup")}).</li>'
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
             f'<li><b>Pace:</b> Class 1 timing, math and loops; Class 2 cycle, call and answer, and sounds; Class 3 arrangement, mix and presentations (page {D.IX("pacing")}, which also shows two and four periods).</li>'
             f'<li><b>Theme:</b> the Kwanzaa inspiration is optional; any theme works (page {D.IX("culture")}).</li>'
             f'<li><b>Grading:</b> the rubric, /{RUBRIC_TOTAL}, the average of the student’s and your score (page {D.IX("rubric")}).</li></ul>'
             f'<div class="box" style="margin-top:6pt"><span class="k">In one sentence</span><p style="margin:0;font-size:12pt">Students learn that '
             f'a polyrhythm is planned: a tempo that sets the length of a step, loops of different lengths, and a least common multiple that says when everything lands together.</p></div>'
             f'<p class="small" style="margin-top:6pt">Logic Pro is a product of Apple Inc. This resource is not affiliated with Apple.</p>'
             f'</div></div>')
    return D.page("How to use this resource", "START HERE", "Teacher", inner, n, key="howto")


def overview_page(n, wm=False):
    inner = (f'<div class="cols"><div>'
             f'<div class="box inv" style="margin-bottom:6pt"><span class="k">The project in one line</span><p style="margin:0;font-size:12pt">'
             f'<b>{TITLE}</b> · Five loops, a 48-step cycle and a layer map · Logic Pro<br>Hand drums, a bell and a shaker, layered at 90 BPM.</p></div>'
             f'{D.H2("What students make")}'
             f'<p style="font-size:11.2pt;line-height:1.42">An 8-cycle layered groove built in Logic Pro. Five layers have loops of 16, 12, 8, 16 and 16 steps on a step grid: a low drum, a bell, a shaker and a high call and answer. '
             f'The least common multiple of the loop lengths gives the cycle, 48 steps = 8 seconds at 90 BPM, and students count the hits each layer plays and the steps where layers land together. '
             f'Each layer gets a sound and a pan, and the layers enter one cycle at a time. '
             f'Students hand in a bounced file and the zipped .logicx project, plus their plans and a reflection, then play the groove and take questions.</p>'
             f'{D.H2("What this project reinforces")}<p style="font-size:11.2pt;line-height:1.42">{TN_REINFORCES}</p>'
             f'{D.H2("Standards")}<p style="font-size:11.4pt">Supports the National Core Arts Standards for Music (Music Technology, high school): generating '
             f'and developing ideas (MU:Cr1.1, MU:Cr2.1), presenting work (MU:Pr6.1) and responding to it (MU:Re7.2).</p>'
             f'</div><div>'
             f'{D.H2("Goals", True)}<ul>' + "".join(f"<li style='font-size:11.2pt;line-height:1.4'>{g}</li>" for g in GOALS) + '</ul>'
             f'{D.H2("About the rhythm and the theme")}<div class="box acc-b" style="padding:5pt 9pt"><p style="margin:0 0 3pt;font-size:9.4pt;line-height:1.3">{THEME}</p>'
             f'<p style="margin:0;font-size:9.4pt;line-height:1.3">{D.fill(CULTURE_NOTE)}</p></div>'
             f'<div class="box" style="margin-top:6pt;padding:5pt 9pt"><span class="k">At a glance</span><p style="margin:0;font-size:10.2pt;line-height:1.38"><b>Grades</b> {GRADES_TEXT}, music technology or music production · '
             f'<b>Length</b> {CLASSES} class periods (two and four also shown) · <b>Software</b> Logic Pro · <b>You supply</b> Macs with Logic Pro, headphones and a place to hand in files · '
             f'<b>Assessment</b> rubric, 5 categories scored 1–5, /{RUBRIC_TOTAL} (page {D.IX("rubric")})</p></div>'
             f'</div></div>')
    return D.page("Project overview", "OVERVIEW", "Layered drum groove project", inner, n, key="overview")


SOURCES = [("S1", "National Geographic, “Kwanzaa” (history article)", "https://www.nationalgeographic.com/history/article/kwanzaa-history-traditions-information"),
           ("S2", "National Geographic Kids, “Celebrating Kwanzaa”", "https://kids.nationalgeographic.com/celebrations/article/kwanzaa"),
           ("S3", "HISTORY, “Kwanzaa”", "https://www.history.com/topics/holidays/kwanzaa-history"),
           ("S4", "The Official Kwanzaa Website", "https://www.officialkwanzaawebsite.org/"),
           ("S5", "English Wikipedia, “Polyrhythm”", "https://en.wikipedia.org/wiki/Polyrhythm"),
           ("S6", "English Wikipedia, “African rhythm”", "https://en.wikipedia.org/wiki/African_rhythm"),
           ("S7", "English Wikipedia, “Call and response (music)”", "https://en.wikipedia.org/wiki/Call_and_response_(music)"),
           ("S8", "Apple, Logic Pro User Guide for Mac (Step Sequencer topics)", "https://support.apple.com/guide/logicpro/step-sequencer-overview-lgcp39acefc9/mac")]
FETCHED = "30 Nov 2026"
# every cultural or rhythm claim the kit makes: (id, claim as printed, the sources that state it)
CULTURE_FACTS = [("K1", "Kwanzaa was created in 1966 by Maulana Karenga.", "S1, S3, S4"),
                 ("K2", "It is celebrated from December 26 to January 1 (in 2026: December 26 to January 1, 2027).", "S1, S3"),
                 ("K3", "National Geographic calls it a secular holiday; the official Kwanzaa website calls it a cultural tradition; it honors African American culture and heritage.", "S1, S2, S4"),
                 ("K4", "The name comes from the Swahili phrase matunda ya kwanza, “first fruits”.", "S2, S3"),
                 ("K5", "The seven principles, the Nguzo Saba: Umoja (unity), Kujichagulia (self-determination), Ujima (collective work and responsibility), Ujamaa (cooperative economics), Nia (purpose), Kuumba (creativity), Imani (faith).", "S3, S4"),
                 ("K6", "Symbols include the kinara (candleholder), the mishumaa saba (seven candles: one black, three red, three green) and the mkeka (mat).", "S2, S3"),
                 ("K7", "A feast, the karamu, is held on December 31; the official website also lists music, dance, poetry and narratives among the celebrations.", "S2, S3, S4"),
                 ("K8", "“Kwanzaa is not an African holiday, but it’s inspired by many African cultural practices.”", "S2")]
RHYTHM_FACTS = [("R1", "A polyrhythm uses two or more rhythms at once that are “not readily perceived as deriving from one another”; 3 against 2 and 4 against 3 are standard examples.", "S5"),
                ("R2", "Cross-rhythm is described as central to many West African and sub-Saharan traditions, though scholars debate how to analyze it and traditions differ.", "S5, S6"),
                ("R3", "Key patterns, also called bell or timeline patterns, are short repeating lines, often on a bell or a high drumhead, that organize a rhythm; a seven-stroke pattern is the most common in sub-Saharan Africa.", "S6"),
                ("R4", "Call and response is “a succession of two distinct phrases that works like a conversation in music”; the article says it is found in many African cultures.", "S7"),
                ("R5", "Logic Pro’s Step Sequencer has topics on using it with Drum Machine Designer, editing rows and changing the musical length of a pattern.", "S8")]


def culture_page(n, wm=False):
    rows = "".join(f"<tr><td style='white-space:nowrap'><b>{i}</b></td><td class='l'>{t}</td><td style='white-space:nowrap'>{s}</td></tr>" for i, t, s in CULTURE_FACTS)
    rrows = "".join(f"<tr><td style='white-space:nowrap'><b>{i}</b></td><td class='l'>{t}</td><td style='white-space:nowrap'>{s}</td></tr>" for i, t, s in RHYTHM_FACTS)
    srcs = "".join(f"<p style='margin:0 0 1.5pt;font-size:7.5pt;line-height:1.18'><b>{i}</b> {t}: {u}</p>" for i, t, u in SOURCES)
    inner = (CSS_CC + '<style>.cu td, .cu th { font-size: 8.3pt; line-height: 1.2; padding: 1.5pt 4pt; text-align: left; }</style>'
             f'<p style="margin:0 0 3pt;font-size:9.8pt;line-height:1.34">{D.fill(CULTURE_NOTE)} Each fact below says which source states it. Sources were read on {FETCHED}.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.45"><span class="k" style="margin-top:1pt">About Kwanzaa (optional theme)</span>'
             f'<table class="t cu" style="margin-top:1pt"><tr><th>#</th><th>Fact</th><th>Source</th></tr>{rows}</table></div>'
             f'<div style="flex:1"><span class="k" style="margin-top:1pt">About the rhythm ideas</span>'
             f'<table class="t cu" style="margin-top:1pt"><tr><th>#</th><th>Statement</th><th>Source</th></tr>{rrows}</table>'
             f'<div class="box acc-b" style="margin-top:4pt;padding:4pt 8pt"><span class="k">Handle with care</span><ul style="margin:0">'
             f'<li style="font-size:8.4pt;line-height:1.24;margin-bottom:1.5pt">Describe Kwanzaa as an African American cultural celebration created in 1966, not as an ancient African holiday and not as a religion (K1, K3, K8).</li>'
             f'<li style="font-size:8.4pt;line-height:1.24;margin-bottom:1.5pt">Students do not need to celebrate it. Do not ask anyone about their family. No costumes, no acting out a ceremony.</li>'
             f'<li style="font-size:8.4pt;line-height:1.24;margin-bottom:1.5pt">None of the sources calls any drum or rhythm “Kwanzaa music”, so this kit does not. The five patterns are original and make no claim about any people’s music.</li>'
             f'<li style="font-size:8.4pt;line-height:1.24;margin-bottom:0"><b>Another theme:</b> use any celebration or idea your class chooses (a harvest, a school event, a season). The math does not change.</li></ul></div></div></div>'
             f'<span class="k" style="margin-top:4pt">Sources and notes</span><div style="margin-top:1pt">{srcs}</div>'
             f'<p style="margin:2pt 0 0;font-size:7.4pt;line-height:1.2">Notes. Wikipedia is a general reference; the rhythm statements are broad generalizations, and a reference article cannot speak for every tradition. '
             f'The sources for K1 to K8 give the dates and names as stated there; the seven principles are given in English as the official website lists them. '
             f'S8 is a table of contents: it was used only to name the Step Sequencer topics, so every Logic Pro step in this kit is hedged with “if your version has it”.</p>')
    return D.page("Culture notes and sources", "TEACHER", "Optional theme", inner, n, key="culture")


def setup_page(n, wm=False):
    inner = (f'<style>.sb p, .sb li {{ font-size: 11.6pt; line-height: 1.44; margin-bottom: 5pt; }}</style><div class="cols"><div class="big sb">'
             f'{D.H2("You need", True)}<ul>'
             f'<li><b>A Mac with Logic Pro</b> for each student, and <b>headphones</b>. Speakers help for the listening day, so the class can hear the layers together.</li>'
             f'<li><b>Drum and percussion sounds</b>: the ones that come with Logic Pro are enough (a low drum, a high drum, a bell or woodblock and a shaker). A pad controller helps but is not required.</li>'
             f'<li><b>Nothing to read:</b> every pattern is drawn on a grid, and nobody needs to read music or know any drum tradition.</li>'
             f'<li><b>A place to hand in</b> the .mp3 or .wav files, the zipped .logicx and the reflection.</li>'
             f'<li><b>Printed student pages</b>, one set each (pages {D.IX("timing")}–{D.IX("reflect")}).</li></ul>'
             f'{D.H2("Before Class 1")}'
             + "".join(D.chk(c, 13, "font-size:11.6pt;margin-bottom:7pt") for c in [
                 f"Read the timing page (page {D.IX('timing')}) so you can answer ‘how long is one step at 90 BPM?’ and ‘how long is one cycle?’",
                 f"Read the culture notes (page {D.IX('culture')}) and decide whether to use the optional theme or another one.",
                 f"Open Logic Pro on a student computer, set the tempo to 90 BPM and the time signature to 4/4, and make one 16-step pattern (page {D.IX('pattern')}).",
                 f"Check which tools your version has: Drum Machine Designer, the Step Sequencer and how it sets a pattern length, Quick Sampler (see page {D.IX('logicref')}).",
                 f"Read the worked example (pages {D.IX('example')}–{D.IX('example2')})."]) +
             f'</div><div class="big sb">'
             f'{D.H2("What to watch", True)}'
             f'<p style="font-size:11.4pt">Watch for a loop set to the wrong number of steps, a tempo that is not 90 BPM, layers that all start on the same step, a shaker so loud that it hides the rest, and a mix so loud that it clips. {TN_NOTE}</p>'
             f'<div class="box acc-b" style="margin-top:2pt"><span class="k">The optional theme</span><p style="margin:0;font-size:10.6pt;line-height:1.4">{D.fill(CULTURE_NOTE)}</p></div>'
             f'{D.H2("Their own work only")}'
             f'<div class="box"><p style="margin:0;font-size:10.6pt;line-height:1.4">{VOICE_NOTE}</p></div>'
             f'<div class="box" style="margin-top:6pt"><span class="k">Listening</span><p style="margin:0;font-size:10.6pt;line-height:1.4">Drum sounds can be sharp and loud. Keep headphone volume at a comfortable level, and take a break from loud, busy layers.</p></div>'
             f'</div></div>')
    return D.page("Setup and what to watch", "SETUP", "Teacher", inner, n, key="setup")


# ================================================================ the student pages
def tempo_rows():
    rows = []
    for bpm in TEMPOS:
        hi = ' class="hi"' if bpm == EX_BPM else ''
        b, e = ("<b>", "</b>") if bpm == EX_BPM else ("", "")
        rows.append(f"<tr{hi}><td>{b}{bpm}{e}</td><td>{dec(1000 * step_len(bpm), 2)}</td><td>{dec(1000 * spb(bpm), 2)}</td><td>{dec(loop_len(16, bpm), 3)}</td>"
                    f"<td>{dec(loop_len(12, bpm), 3)}</td><td>{b}{dec(cycle_len(bpm), 3)}{e}</td><td>{dec(ARR_CYCLES * cycle_len(bpm), 3)}</td></tr>")
    return "".join(rows)


def timing_page(n, wm=False):
    inner = (CSS_CC +
             f'<p style="margin:0 0 4pt;font-size:10.2pt;line-height:1.36">Step 1: plan the timing. In 4/4 there are 4 beats in a bar, and each beat holds four 16th-note steps, so a bar has 16 steps. '
             f'Every loop in this project is a number of these steps. Every number below is computed, so you can check your own arithmetic against it.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:5pt 9pt;flex:1.15"><span class="k">The formulas (4/4, 16th-note steps)</span>'
             f'<p style="margin:0 0 2pt;font-size:9.8pt"><b>Seconds per step</b> = 15 ÷ BPM (× 1000 for milliseconds)</p><p style="margin:0 0 2pt;font-size:9.8pt"><b>Seconds per beat</b> = 60 ÷ BPM (4 steps)</p>'
             f'<p style="margin:0 0 2pt;font-size:9.8pt"><b>A loop of n steps</b> lasts n × 15 ÷ BPM seconds</p>'
             f'<p style="margin:0 0 2pt;font-size:9.8pt"><b>The cycle of 48 steps</b> lasts 48 × 15 ÷ BPM = 720 ÷ BPM seconds</p>'
             f'<p style="margin:0 0 2pt;font-size:9.8pt"><b>A hit on cycle step s</b> is at (s − 1) × 15 ÷ BPM seconds</p>'
             f'<p style="margin:0;font-size:9.8pt"><b>At 90 BPM:</b> 15 ÷ 90 = 0.1666… s = 166.67 ms per step; 60 ÷ 90 = 0.6666… s per beat; 720 ÷ 90 = 8 s per cycle.</p></div>'
             f'<div class="box" style="padding:5pt 9pt;flex:1"><span class="k">Rounding rules</span><p style="margin:0;font-size:9.2pt;line-height:1.32">Milliseconds to 2 decimals and seconds to 3; '
             f'a 5 rounds up. So 15 ÷ 90 = 0.16666… s = 166.666… ms prints as 166.67 ms. The 90 BPM cycle (8 s) and the 8 cycles (64 s) are exact.</p></div></div>'
             f'<span class="k" style="margin-top:5pt">How long is a step, a beat, a loop and the cycle?</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>BPM</th><th>Milliseconds per step</th><th>Milliseconds per beat</th><th>16-step loop (s)</th><th>12-step loop (s)</th><th>48-step cycle (s)</th><th>8 cycles (s)</th></tr>{tempo_rows()}</table>'
             f'<p class="small" style="margin:0 0 2pt;font-size:8.6pt">The shaded row is this project. The 8-cycle arrangement lasts 8 × 720 ÷ BPM = 5760 ÷ BPM seconds, which is 64 seconds at 90 BPM. A faster tempo makes every loop and the cycle shorter.</p>'
             f'<span class="k" style="margin-top:3pt">How long is the 8-step loop? (a few more lengths at 90 BPM)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Loop</th><th>8 steps</th><th>12 steps</th><th>16 steps</th><th>24 steps</th><th>48 steps</th></tr>'
             f'<tr><td><b>Seconds at 90 BPM</b></td>' + "".join(f"<td>{dec(loop_len(k, 90), 3)}</td>" for k in (8, 12, 16, 24, 48)) + '</tr>'
             f'<tr><td><b>Beats</b></td>' + "".join(f"<td>{fmt(Fraction(k, STEPS_BEAT))}</td>" for k in (8, 12, 16, 24, 48)) + '</tr></table>'
             f'<div class="box" style="padding:5pt 9pt;margin-top:4pt"><span class="k">Going the other way: how many steps fit in a time?</span>'
             f'<p style="margin:0 0 2pt;font-size:9.8pt;line-height:1.32">Steps = seconds × BPM ÷ 15. Check: 8 seconds at 90 BPM is 8 × 90 ÷ 15 = 48 steps. '
             f'Try it: 4 seconds at 90 BPM = 4 × 90 ÷ 15 = 24 steps, and 2 seconds at 90 BPM = 2 × 90 ÷ 15 = 12 steps.</p>'
             f'<div class="fl" style="margin:3pt 0 0;font-size:10pt"><b>My time:</b><span style="flex:0 0 0.8in"></span><b>s at</b><span style="flex:0 0 0.8in"></span><b>BPM = time × BPM ÷ 15 =</b><span></span><b>steps</b></div></div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:5pt 9pt"><span class="k">My plan</span>'
             f'<div class="fl" style="margin:3pt 0 3pt;font-size:10pt"><b>Tempo:</b><span></span><b>BPM</b><b style="margin-left:8pt">One step = 15 ÷ BPM =</b><span></span><b>s</b></div>'
             f'<div class="fl" style="margin:0 0 3pt;font-size:10pt"><b>One beat = 60 ÷ BPM =</b><span></span><b>s</b><b style="margin-left:8pt">One cycle = 720 ÷ BPM =</b><span></span><b>s</b></div>'
             f'<div class="fl" style="margin:0;font-size:10pt"><b>My 8 cycles last</b><span style="flex:0 0 0.8in"></span><b>s</b><b style="margin-left:8pt">A 12-step loop lasts</b><span style="flex:0 0 0.8in"></span><b>s</b></div></div>')
    return D.page("Timing page", "STUDENT", "Class 1", inner, n, wm, name=True, key="timing")


RATIO_ROWS = [(12, 4, 3), (12, 3, 2), (12, 6, 4), (20, 5, 4), (24, 8, 6)]       # (steps, hits in pattern A, hits in pattern B)


def ratio_table_rows():
    rows = []
    for tot, a, b in RATIO_ROWS:
        ga, gb = tot // a, tot // b
        rows.append(f"<tr><td><b>{a} against {b}</b></td><td>{tot}</td><td>{ga}</td><td>{gb}</td><td><b>{math.lcm(ga, gb)}</b></td></tr>")
    return "".join(rows)


def ratio_page(n, wm=False):
    inner = (CSS_CC +
             f'<p style="margin:0 0 4pt;font-size:10.2pt;line-height:1.36">Step 2: choose the loop lengths. A polyrhythm is two or more rhythms played at once that are not readily heard as coming from one another. '
             f'The simplest example is 4 evenly spaced hits against 3. Write it on a grid: in 12 steps, 4 hits are 3 steps apart and 3 hits are 4 steps apart.</p>'
             f'<div style="margin:0 0 3pt">{D.body_svg(ratio_body(1500, "ratio page"))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">Reading the drawing</span>'
             f'<p style="margin:0 0 2pt;font-size:9.6pt;line-height:1.32">The top row has 4 hits on grid steps 1, 4, 7 and 10. The middle row has 3 hits on grid steps 1, 5 and 9. They land together only on grid step 1. '
             f'The gaps are 3 steps and 4 steps, and the two lands together again when the number of steps is a multiple of both gaps. The first such number is 12.</p>'
             f'<p style="margin:0;font-size:9.6pt;line-height:1.32">At 90 BPM, 12 steps = 12 × 15 ÷ 90 = 2 seconds, so these two rhythms meet again every 2 seconds.</p></div>'
             f'<div style="flex:1.1"><span class="k" style="margin-top:2pt">Other examples</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Pattern</th><th>Steps in the loop</th><th>Gap A</th><th>Gap B</th><th>Meet again after (steps)</th></tr>{ratio_table_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Gap = steps ÷ hits. Meet again after = the smallest number that both gaps divide into, the least common multiple of the gaps.</p></div></div>'
             f'<div class="box" style="margin-top:5pt;padding:5pt 9pt"><span class="k">Where this idea is found</span>'
             f'<p style="margin:0;font-size:9.6pt;line-height:1.34">Writers on West African and sub-Saharan music describe cross-rhythm, such as 3 against 2 or 4 against 3, as central to many traditions, and describe bell or timeline patterns as a short line that the other parts are lined up against. '
             f'These are broad statements from general references, and traditions differ by place and people (sources on page {D.IX("culture")}). Here the idea is used as a math and music-technology tool, not as a claim about any one tradition.</p></div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:5pt 9pt"><span class="k">My own ratio</span>'
             f'<div class="fl" style="margin:3pt 0 3pt;font-size:10pt"><b>My pattern A has</b><span style="flex:0 0 0.6in"></span><b>hits and my pattern B has</b><span style="flex:0 0 0.6in"></span><b>hits in</b><span style="flex:0 0 0.6in"></span><b>steps.</b></div>'
             f'<div class="fl" style="margin:0 0 3pt;font-size:10pt"><b>Gap A =</b><span style="flex:0 0 0.8in"></span><b>Gap B =</b><span style="flex:0 0 0.8in"></span><b>They meet again after</b><span style="flex:0 0 0.8in"></span><b>steps.</b></div></div>'
             f'<span class="k" style="margin-top:5pt">Try 3 against 2 in 12 steps: write the grid steps of each pattern and where they meet</span>'
             f'{D.lines(3, 24)}')
    return D.page("Four against three", "STUDENT", "Class 1", inner, n, wm, name=True, key="ratio")


def lcm_rows():
    rows = []
    for nm in LAYERS:
        rows.append(f"<tr><td class='l'><b>{nm.title()}</b></td><td>{LOOP[nm]}</td><td>{factors_text(LOOP[nm])}</td><td>{REPS[nm]}</td><td>{HITS_LOOP[nm]}</td><td><b>{HITS_CYCLE[nm]}</b></td></tr>")
    rows.append(f"<tr class='hi'><td class='l'><b>All layers</b></td><td></td><td></td><td></td><td><b>{LOOP_HIT_TOTAL}</b></td><td><b>{ALL_HITS}</b></td></tr>")
    return "".join(rows)


def pair_rows(pairs):
    rows = []
    for a, b in pairs:
        m = math.lcm(LOOP[a], LOOP[b])
        rows.append(f"<tr><td class='l'>{SHORT[a].title()} and {SHORT[b].title()}</td><td>{LOOP[a]}, {LOOP[b]}</td><td><b>{m}</b></td><td>{m + 1}</td><td>{dec(loop_len(m, EX_BPM), 3)}</td></tr>")
    return "".join(rows)


def lcm_page(n, wm=False):
    lens = sorted(set(LOOP.values()), reverse=True)
    mult = "".join(f"<tr><td><b>{k}</b></td><td class='l'>{', '.join(str(m) for m in multiples(k, CYCLE))}</td></tr>" for k in lens)
    inner = (CSS_CC +
             f'<p style="margin:0 0 3pt;font-size:10.2pt;line-height:1.36">Step 2: choose the loop lengths, continued. Five loops of 16, 12, 8, 16 and 16 steps start together on the first step. '
             f'They start together again at the least common multiple (LCM) of their lengths: the smallest number that every length divides into exactly. That is the cycle.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:4pt 9pt;flex:1"><span class="k">Method 1: prime factors</span>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32">16 = {factors_text(16)}; 12 = {factors_text(12)}; 8 = {factors_text(8)}. Use each prime as often as the most any length uses it: '
             f'four 2s and one 3. LCM = {factors_text(lcm_by_primes(lens))} = {lcm_by_primes(lens)}.</p></div>'
             f'<div class="box" style="padding:4pt 9pt;flex:1.1"><span class="k">Method 2: list the multiples</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Length</th><th>Multiples up to {CYCLE}</th></tr>{mult}</table>'
             f'<p style="margin:1pt 0 0;font-size:9pt">The first number on every list is {lcm_by_counting(lens)}.</p></div></div>'
             f'<span class="k" style="margin-top:4pt">The cycle is {CYCLE} steps: how often each loop plays and how many hits it makes</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Layer</th><th>Loop (steps)</th><th>Prime factors</th><th>Plays in {CYCLE} steps</th><th>Hits in one loop</th><th>Hits in the cycle</th></tr>{lcm_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Plays in {CYCLE} steps = {CYCLE} ÷ loop length. Hits in the cycle = hits in one loop × plays: 3 × 3 = 9, 7 × 4 = 28, 5 × 6 = 30, 4 × 3 = 12 and 4 × 3 = 12, which add up to {ALL_HITS}. '
             f'{CYCLE} steps = {CYCLE // STEPS_BEAT} beats = {CYCLE // STEPS_BAR} bars of 4/4 = {dec(cycle_len(EX_BPM), 3)} s at 90 BPM.</p>'
             f'<span class="k" style="margin-top:4pt">When does each pair of layers meet again? (at 90 BPM)</span>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div><table class="t cc" style="margin-top:1pt"><tr><th>Pair</th><th>Loops</th><th>LCM</th><th>Meet at step</th><th>Seconds</th></tr>{pair_rows(PAIRS[:5])}</table></div>'
             f'<div><table class="t cc" style="margin-top:1pt"><tr><th>Pair</th><th>Loops</th><th>LCM</th><th>Meet at step</th><th>Seconds</th></tr>{pair_rows(PAIRS[5:])}</table></div></div>'
             f'<p class="small" style="margin:1pt 0 3pt;font-size:8.6pt">A pair of loops starts together again after the LCM of its two lengths; the next start is on step LCM + 1. The low drum and the bell meet again only after 48 steps; the shaker is back with the low drum every 16.</p>'
             f'<div class="box acc-b" style="padding:5pt 9pt"><span class="k">Try it: find the cycle of your own loops</span>'
             f'<div class="fl" style="margin:3pt 0 3pt;font-size:10pt"><b>My loop lengths:</b><span></span><b>Prime factors:</b><span></span></div>'
             f'<div class="fl" style="margin:0 0 3pt;font-size:10pt"><b>My cycle =</b><span style="flex:0 0 0.8in"></span><b>steps =</b><span style="flex:0 0 0.8in"></span><b>beats =</b><span style="flex:0 0 0.8in"></span><b>s at my tempo</b></div>'
             f'<p style="margin:0;font-size:9pt">Practice, check later: the LCM of 6 and 8 is {math.lcm(6, 8)}; of 10 and 4 is {math.lcm(10, 4)}; of 9, 6 and 4 is {math.lcm(9, 6, 4)}.</p></div>')
    return D.page("The least common multiple", "STUDENT", "Class 1", inner, n, wm, name=True, key="lcm")


def loop_rows():
    rows = []
    for nm in LAYERS:
        rows.append(f"<tr><td class='l'><b>{nm.title()}</b></td><td>{LOOP[nm]}</td><td>{HITS_LOOP[nm]}</td><td>{LOOP[nm] - HITS_LOOP[nm]}</td><td>{REPS[nm]}</td><td><b>{HITS_CYCLE[nm]}</b></td></tr>")
    rows.append(f"<tr class='hi'><td class='l'><b>All layers</b></td><td><b>{LOOP_TOTAL}</b></td><td><b>{LOOP_HIT_TOTAL}</b></td><td><b>{LOOP_TOTAL - LOOP_HIT_TOTAL}</b></td><td></td><td><b>{ALL_HITS}</b></td></tr>")
    return "".join(rows)


def pattern_page(n, wm=False):
    inner = (CSS_CC +
             f'<p style="margin:0 0 3pt;font-size:10.2pt;line-height:1.36">Step 3: build the loops. Each row is one layer and each cell is one 16th-note step, so the rows are as long as their loops: 16, 12, 8, 16 and 16 steps. '
             f'A filled cell is a hit. Make your own loops in Logic Pro, or start from these original patterns, then draw yours on the blank grid.</p>'
             f'<div style="margin:0 0 2pt">{D.body_svg(loops_body(1500, "loops page"))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.25"><span class="k" style="margin-top:2pt">Steps and hits in the model loops</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Layer</th><th>Steps</th><th>Hits</th><th>Silent steps</th><th>Plays per cycle</th><th>Hits per cycle</th></tr>{loop_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">The five loops hold {LOOP_TOTAL} steps and {LOOP_HIT_TOTAL} hits; one pass of each is not a full cycle. A cycle holds {ALL_HITS} hits (page {D.IX("lcm")}).</p></div>'
             f'<div class="box acc-b" style="padding:4pt 9pt;flex:1"><span class="k">Reading the grid</span>'
             f'<p style="margin:0 0 2pt;font-size:9.2pt;line-height:1.3">The low drum plays on grid steps 1, 7 and 11: a slow, uneven pulse. The bell plays on 1, 3, 4, 6, 8, 9 and 11 of its 12 steps. The shaker plays on 1, 3, 4, 5 and 7 of 8. '
             f'The call plays on 1, 4, 6 and 7, and the answer on 9, 12, 14 and 16: two halves of one 16-step loop, so they never share a step.</p>'
             f'<p style="margin:0;font-size:9.2pt;line-height:1.3">All five patterns are original to this kit. They are not claimed to be any traditional pattern.</p></div></div>'
             f'<span class="k" style="margin-top:4pt">My loops: draw a hit in each cell you play, and write each loop’s length</span>'
             f'<div style="margin:1pt 0 2pt">{D.body_svg(loops_body(1500, "loops blank page", blank=True))}</div>'
             f'<div class="fl" style="margin:2pt 0 0;font-size:10pt"><b>My hits per loop:</b><span></span><b>Total:</b><span style="flex:0 0 0.8in"></span><b>My cycle (steps):</b><span style="flex:0 0 0.8in"></span></div>')
    return D.page("The five loops", "STUDENT", "Class 1", inner, n, wm, name=True, key="pattern")


def busy_rows(steps):
    rows = []
    for s in steps:
        who = ", ".join(SHORT[l].title() for l in LAYERS if s in HIT_STEPS[l])
        rows.append(f"<tr><td><b>{s}</b></td><td class='l'>{who}</td><td>{COUNT[s]}</td><td>{dec(step_time(EX_BPM, s), 3)}</td></tr>")
    return "".join(rows)


def count_rows():
    return "".join(f"<tr><td><b>{k}</b></td><td>{len(BY_COUNT[k])}</td><td>{k * len(BY_COUNT[k])}</td></tr>" for k in range(0, 5)) + \
        f"<tr class='hi'><td><b>All</b></td><td><b>{sum(len(BY_COUNT[k]) for k in BY_COUNT)}</b></td><td><b>{sum(k * len(BY_COUNT[k]) for k in BY_COUNT)}</b></td></tr>"


def cycle_page(n, wm=False):
    half = (len(BUSY) + 1) // 2
    inner = (CSS_CC +
             f'<p style="margin:0 0 3pt;font-size:10.2pt;line-height:1.36">Step 4: find the cycle. Lay all five loops end to end over one cycle of {CYCLE} steps. The thick marks show where a loop starts again, '
             f'and the number row counts how many layers hit on each step. Where three or more land together, the groove is at its fullest.</p>'
             f'<div style="margin:0 0 3pt">{D.body_svg(cycle_body(1600, "cycle page"))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1"><span class="k" style="margin-top:2pt">Three or more layers (90 BPM)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Step</th><th>Layers</th><th>Count</th><th>At (s)</th></tr>{busy_rows(BUSY[:half])}</table></div>'
             f'<div style="flex:1"><span class="k" style="margin-top:2pt">&nbsp;</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Step</th><th>Layers</th><th>Count</th><th>At (s)</th></tr>{busy_rows(BUSY[half:])}</table></div>'
             f'<div style="flex:0.8"><span class="k" style="margin-top:2pt">Layers on a step</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Layers</th><th>Steps</th><th>Hits</th></tr>{count_rows()}</table></div></div>'
             f'<p class="small" style="margin:1pt 0 2pt;font-size:8.6pt">A step with k layers adds k hits: 0 × {len(BY_COUNT[0])} + 1 × {len(BY_COUNT[1])} + 2 × {len(BY_COUNT[2])} + 3 × {len(BY_COUNT[3])} + 4 × {len(BY_COUNT[4])} = {ALL_HITS} hits, '
             f'and {len(BY_COUNT[0])} + {len(BY_COUNT[1])} + {len(BY_COUNT[2])} + {len(BY_COUNT[3])} + {len(BY_COUNT[4])} = {CYCLE} steps. Time of a step = (step − 1) × 15 ÷ 90 s; for example grid step 23 is at 22 × 15 ÷ 90 = {dec(step_time(EX_BPM, 23), 3)} s.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:4pt 9pt;flex:1.2"><span class="k">Call and response</span>'
             f'<p style="margin:0 0 2pt;font-size:9.2pt;line-height:1.3">A call asks and an answer replies. In the model, the high call plays on grid steps 1, 4, 6 and 7 of its loop and the high answer on 9, 12, 14 and 16. The call stays in grid steps 1 to 8 and the answer in grid steps 9 to 16, so the answer always follows the call. '
             f'In the cycle this happens 3 times.</p>'
             f'<div class="fl" style="margin:3pt 0 2pt;font-size:9.6pt"><b>My call (grid steps):</b><span></span></div>'
             f'<div class="fl" style="margin:0;font-size:9.6pt"><b>My answer (grid steps):</b><span></span></div></div>'
             f'<div class="box" style="padding:4pt 9pt;flex:1"><span class="k">My cycle</span>'
             f'<div class="fl" style="margin:3pt 0 2pt;font-size:9.6pt"><b>Steps with four layers:</b><span></span></div>'
             f'<div class="fl" style="margin:0 0 2pt;font-size:9.6pt"><b>Silent steps:</b><span></span></div>'
             f'<div class="fl" style="margin:0 0 2pt;font-size:9.6pt"><b>The step I will listen for:</b><span></span></div>'
             f'<div class="fl" style="margin:0;font-size:9.6pt"><b>It is at</b><span style="flex:0 0 0.6in"></span><b>s</b></div></div></div>')
    return D.page("The 48-step cycle", "STUDENT", "Class 2", inner, n, wm, name=True, key="cycle")


def source_rows():
    return "".join(f"<tr><td><b>{nm}</b></td><td class='l'>{use}</td><td class='l'>{how}</td></tr>" for nm, _, _, _, _, _, use, how, _ in SOUNDS)


def roles_page(n, wm=False):
    def box(title, items, acc=False):
        return (f'<div class="box{" acc-b" if acc else ""}" style="padding:4pt 9pt"><span class="k">{title}</span>'
                + "".join(D.chk(c, 11, "font-size:9.6pt;line-height:1.26;margin-bottom:2pt") for c in items) + '</div>')
    mine = "".join(f"<tr><td style='height:19pt'><b>{SHORT[nm].title()}</b></td><td></td><td>{LOOP[nm]}</td><td></td></tr>" for nm in LAYERS)
    inner = (CSS_CC +
             f'<p style="margin:0 0 3pt;font-size:10.2pt;line-height:1.36">Step 5: set the sounds. Every layer has a job. The low drum is the pulse, the bell is the short pattern the others line up against, the shaker is texture, '
             f'and the call and the answer trade phrases. Each gets its own sound, loop length and place between the speakers.</p>'
             f'<div style="margin:0 0 3pt">{D.body_svg(roles_body(1600, "roles page"))}</div>'
             f'<span class="k" style="margin-top:3pt">What each layer uses and plays</span>'
             f'<table class="t cc" style="margin-top:1pt;font-size:8.8pt"><tr><th>Layer</th><th>What to use</th><th>What it plays</th></tr>{source_rows()}</table>'
             f'<div class="cols" style="gap:9pt;align-items:flex-start;margin-top:4pt"><div>' +
             box("Check the sounds", ["Each layer has a different sound.", "Each loop is set to the right number of steps.",
                                      "The call and the answer are panned to opposite sides.", "I can solo any two layers and hear them line up."], True) +
             '</div><div>'
             f'<span class="k">My sounds and pans</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Layer</th><th>My sound</th><th>Loop (steps)</th><th>My pan</th></tr>{mine}</table></div></div>')
    return D.page("Layer table and sounds", "STUDENT", "Class 2", inner, n, wm, name=True, key="roles")


def enter_rows():
    return "".join(f"<tr><td class='l'><b>{nm.title()}</b></td><td>{ENTER[nm]}</td><td>{exact((ENTER[nm] - 1) * EX_CYCLE_S)}</td><td>{len(cycles_of(nm))}</td><td>{len(cycles_of(nm)) * CYCLE}</td></tr>" for nm in LAYERS)


def arrange_page(n, wm=False):
    mine = "".join("<tr><td style='height:19pt'></td><td></td><td></td><td></td></tr>" for _ in range(5))
    inner = (CSS_CC +
             f'<p style="margin:0 0 3pt;font-size:10.2pt;line-height:1.36">Step 6: arrange and mix. A layer map says when each layer enters. Every entrance falls on the start of a cycle, because that is when all the loops start together. '
             f'This model is {ARR_CYCLES} cycles with {NSND} layers: one layer enters at the start of each of cycles 1 to 5, and all five play in cycles 5 to 8.</p>'
             f'<div style="margin:0 0 3pt">{D.body_svg(arr_body(1600, "arrange page"))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.5"><span class="k" style="margin-top:2pt">Entrances at {EX_BPM} BPM</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Layer</th><th>Enters at cycle</th><th>At (s)</th><th>Cycles it plays</th><th>Steps it plays</th></tr>{enter_rows()}</table></div>'
             f'<div style="flex:1"><span class="k" style="margin-top:2pt">Layers in each cycle</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Cycle</th>' + "".join(f"<th>{c}</th>" for c in range(1, ARR_CYCLES + 1)) + '</tr><tr><td><b>Layers</b></td>' + "".join(f"<td>{k}</td>" for k in PER_CYCLE) + '</tr></table></div></div>'
             f'<p class="small" style="margin:1pt 0 2pt;font-size:8.6pt">The layers play {LAYER_CYCLES} layer-cycles in all: {" + ".join(str(len(cycles_of(l))) for l in LAYERS)}. The number row adds to the same {sum(PER_CYCLE)}. '
             f'Length = cycles × 720 ÷ BPM: at {EX_BPM} BPM, {ARR_CYCLES} cycles × 8 s = {fmt(ARR_SECONDS)} s. Hits in the whole groove: ' + " + ".join(f"{len(cycles_of(l))} × {len(HITS[l]) * REPS[l]}" for l in LAYERS) +
             f' = {sum(len(cycles_of(l)) * HITS_CYCLE[l] for l in LAYERS)}.</p>'
             f'<span class="k" style="margin-top:3pt">My layer map (my tempo: ________ BPM, one cycle: ________ s)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Layer</th><th>Enters at cycle</th><th>At (s)</th><th>Loop (steps)</th></tr>{mine}</table>'
             f'<div class="box acc-b" style="margin-top:4pt;padding:4pt 9pt"><span class="k">Check my arrangement</span>'
             + "".join(D.chk(c, 11, "font-size:9.8pt;line-height:1.28;margin-bottom:2pt") for c in [
                 "Every entrance is at the start of a cycle, and I can say its time in seconds.",
                 "Each cycle has the same or more layers than the one before, or I can say why not.",
                 "The number of layers in each cycle matches my map."]) + '</div>')
    return D.page("Layer map", "STUDENT", "Class 3", inner, n, wm, name=True, key="arrange")


def mix_page(n, wm=False):
    def box(title, items, acc=False):
        return (f'<div class="box{" acc-b" if acc else ""}" style="padding:5pt 9pt"><span class="k">{title}</span>'
                + "".join(D.chk(c, 11, "font-size:10pt;line-height:1.3;margin-bottom:3pt") for c in items) + '</div>')
    inner = (f'<p style="margin:0 0 5pt;font-size:10.2pt;line-height:1.36">Step 6: arrange and mix, continued. A mix makes every layer clear. Work through the boxes with headphones at a low volume, '
             f'then check each one off. Make small moves and listen after each one.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div>'
             + box("Pulse first", ["I set the low drum level before anything else.", "I can hear the low drum under every other layer.",
                                  "I add the layers one at a time, in the order of my layer map."], True)
             + '<div style="height:6pt"></div>'
             + box("Levels", ["I can hear every layer, and I make a loud layer quieter before I make a quiet layer louder.",
                              "The master meter stays below 0 dBFS with plenty of room to spare.",
                              "I listened at a normal volume, not only loud."])
             + '</div><div>'
             + box("Pan and sound", ["Each layer has its own sound and its own place between the speakers.", "The call and the answer are on opposite sides.",
                                     "The busiest layer, the shaker, is quieter than the rest."], True)
             + '<div style="height:6pt"></div>'
             + box("Feel", ["I can solo two layers and hear where they land together.", "No layer clicks or starts late.",
                            "Every loop restarts on the beat with the others at the start of each cycle."])
             + '</div></div>'
             f'<div class="box" style="margin-top:6pt;padding:5pt 9pt"><span class="k">The listening test</span><p style="margin:0 0 3pt;font-size:10pt;line-height:1.36">Play the whole groove with your eyes closed and '
             f'rate each part from 1 (weak) to 5 (very strong). Can you hear each layer enter? Can you hear the call and then the answer? Do you hear the cycle start again? Write what you hear:</p>'
             f'<div class="fl" style="margin:2pt 0;font-size:10pt"><b>The entrances:</b><span></span><b>Call and answer:</b><span></span><b>Cycle restart:</b><span></span></div></div>'
             f'<div class="box acc-b" style="margin-top:6pt;padding:5pt 9pt"><span class="k">Bounce</span>'
             + "".join(D.chk(c, 11, "font-size:10pt;margin-bottom:3pt") for c in [
                 "The bounce starts at the first cycle and ends at the planned length (8 cycles; check the seconds for my tempo on page " + str(pg("timing")) + ").",
                 "MP3 or WAV bounced, and the .logicx project zipped.", f"Both files named {FILE_NAME}."]) + '</div>'
             f'<span class="k" style="margin-top:6pt">What I changed after the listening test</span>' + D.lines(7, 24))
    return D.page("Mix checklist", "STUDENT", "Class 3", inner, n, wm, name=True, key="mix")


NGUZO = [("Umoja", "Unity"), ("Kujichagulia", "Self-determination"), ("Ujima", "Collective work and responsibility"), ("Ujamaa", "Cooperative economics"),
         ("Nia", "Purpose"), ("Kuumba", "Creativity"), ("Imani", "Faith")]


def nguzo_page(n, wm=False):
    rows = "".join(f"<tr><td style='height:38pt'><b>{a}</b></td><td class='l'>{b}</td><td></td></tr>" for a, b in NGUZO)
    inner = (CSS_CC +
             f'<p style="margin:0 0 4pt;font-size:10.6pt;line-height:1.38">Optional. Kwanzaa is a cultural celebration of African American culture and heritage, created in 1966 and celebrated from December 26 to January 1, '
             f'and its seven principles are called the Nguzo Saba. You do not need to celebrate Kwanzaa to do this project, and you may choose another theme or skip this page. '
             f'If you use it, the principles can be names for the cycles or ideas for how your layers work together. The sources are on page {D.IX("culture")}.</p>'
             f'<span class="k" style="margin-top:3pt">The seven principles (Nguzo Saba)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:22%">Swahili name</th><th style="width:32%">English</th><th>An idea for my groove (optional)</th></tr>{rows}</table>'
             f'<div class="box acc-b" style="margin-top:6pt;padding:5pt 9pt"><span class="k">Or choose another theme</span>'
             f'<div class="fl" style="margin:3pt 0 3pt;font-size:10.4pt"><b>My theme:</b><span></span></div>'
             f'<div class="fl" style="margin:0;font-size:10.4pt"><b>How it shapes my layers or my entrances:</b><span></span></div></div>'
             f'<div class="box" style="margin-top:6pt;padding:5pt 9pt"><span class="k">A note on respect</span>'
             f'<p style="margin:0;font-size:9.8pt;line-height:1.36">Use the principles as words and ideas. Do not claim that any drum or rhythm in this project is Kwanzaa music: the patterns here are original to this kit and make no claim about any people’s music. '
             f'The English names are as the official Kwanzaa website lists them.</p></div>')
    return D.page("The seven principles (optional)", "STUDENT", "Class 3", inner, n, wm, name=True, key="nguzo")


# ================================================================ worked example (2 pages)
def ex_snd_rows():
    return "".join(f"<tr><td><b>{nm.title()}</b></td><td>{role.title()}</td><td>{LOOP[nm]}</td><td>{HITS_LOOP[nm]}</td><td>{REPS[nm]}</td><td>{HITS_CYCLE[nm]}</td><td>{PAN[nm].title()}</td></tr>"
                   for nm, _, role, p, ln, pan, _, _, _ in SOUNDS)


def ex_len_rows():
    return "".join(f"<tr><td><b>{t}</b></td><td>{dec(1000 * step_len(t), 2)}</td><td>{dec(cycle_len(t), 3)}</td><td>{dec(ARR_CYCLES * cycle_len(t), 3)}</td></tr>" for t in (80, 90, 100))


def ex_enter_rows():
    return "".join(f"<tr><td><b>{nm.title()}</b></td><td>{ENTER[nm]}</td><td>{exact((ENTER[nm] - 1) * EX_CYCLE_S)}</td><td>{len(cycles_of(nm))}</td></tr>" for nm in LAYERS)


def example_page(n, wm=False):
    inner = (f'<style>table.ec td {{ text-align: center; }}</style>'
             f'<p style="margin:0 0 4pt;font-size:10pt">An <b>invented plan on paper</b>: a layered drum groove at {EX_BPM} BPM built from {NSND} layers. No audio is included. '
             f'Student projects will differ. Page 1 of 2: the plan, the layers and the cycle.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box"><span class="k">1 · A weak plan</span><p style="margin:0;font-size:10.2pt">{EX_WEAK}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.2pt">It names no tempo, no loop lengths, no cycle, no layers and no entrances, and it only says how it will feel.</p></div>'
             f'<div class="box acc-b"><span class="k">2 · A clear plan</span><p style="margin:0;font-size:8.2pt;line-height:1.26">{EX_STRONG}</p></div></div>'
             f'{D.H2("3 · The layers and their jobs")}'
             f'<table class="t ec" style="font-size:8.8pt;line-height:1.14"><tr><th>Layer</th><th>Role</th><th>Loop (steps)</th><th>Hits per loop</th><th>Plays per cycle</th><th>Hits per cycle</th><th>Pan</th></tr>{ex_snd_rows()}</table>'
             f'<p style="margin:2pt 0 0;font-size:8.8pt;line-height:1.3">The {NSND} layers play {ALL_HITS} hits in a cycle ({" + ".join(str(HITS_CYCLE[l]) for l in LAYERS)}). '
             f'The cycle is the least common multiple of {listing(sorted(set(LOOP.values()), reverse=True))}, which is {CYCLE} steps = {CYCLE // STEPS_BEAT} beats = {CYCLE // STEPS_BAR} bars.</p>'
             f'{D.H2("4 · The cycle at three tempos")}'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:0 0 3.7in"><table class="t ec" style="font-size:8.8pt;line-height:1.14"><tr><th>BPM</th><th>One step (ms)</th><th>One cycle (s)</th><th>8 cycles (s)</th></tr>{ex_len_rows()}</table></div>'
             f'<p style="margin:0;font-size:8.8pt;line-height:1.3">At {EX_BPM} BPM one step lasts 15 ÷ {EX_BPM} s = {dec(1000 * EX_STEP_S, 2)} ms and one cycle {CYCLE} × 15 ÷ {EX_BPM} = {fmt(EX_CYCLE_S)} seconds. '
             f'A hit on grid step 23 is at (23 − 1) × 15 ÷ 90 = {dec(step_time(EX_BPM, 23), 3)} s.</p></div>'
             f'<div style="margin:3pt auto 3pt;width:92%">{D.body_svg(cycle_body(1600, "cycle page"))}</div>'
             f'<p style="margin:3pt 0 0;font-size:8.8pt;line-height:1.3"><b>Coincidences:</b> {len(BUSY)} of the {CYCLE} steps have three or more layers, four layers land together on grid steps {listing(BY_COUNT[4])}, '
             f'and {len(BY_COUNT[0])} steps are silent ({listing(BY_COUNT[0])}).</p>')
    return D.page("Worked example · the plan, the layers and the cycle", "EXAMPLE", "Teacher", inner, n, wm, ak=True, key="example")


def example2_page(n, wm=False):
    qs = " ".join(f"{i + 1}. {q}" for i, q in enumerate(EX_QUESTIONS))
    inner = (f'{D.H2("5 · The call and the answer", True)}'
             f'<p style="margin:0;font-size:9.6pt;line-height:1.34">The high call plays on grid steps {listing(HITS["HIGH CALL"])} and the high answer on grid steps {listing(HITS["HIGH ANSWER"])} of the same 16-step loop. '
             f'The call stays in grid steps 1 to 8 and the answer in grid steps 9 to 16, so they never hit together, and each plays {REPS["HIGH CALL"]} times in a cycle. The student panned the call left and the answer right.</p>'
             f'{D.H2("6 · Where the layers coincide")}'
             f'<p style="margin:0;font-size:9.6pt;line-height:1.34">Of the {CYCLE} steps, {len(BY_COUNT[0])} are silent, {len(BY_COUNT[1])} have one layer, {len(BY_COUNT[2])} have two, {len(BY_COUNT[3])} have three and {len(BY_COUNT[4])} have four. '
             f'That is {len(BY_COUNT[1])} + 2 × {len(BY_COUNT[2])} + 3 × {len(BY_COUNT[3])} + 4 × {len(BY_COUNT[4])} = {ALL_HITS} hits. The student chose grid step 23 to listen for: the low drum, the bell, the shaker and the call all hit together, at {dec(step_time(EX_BPM, 23), 3)} s.</p>'
             f'{D.H2("7 · The layer map")}'
             f'<div style="margin:1pt auto 3pt;width:70%">{D.body_svg(arr_body(1600, "arrange page"))}</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:0 0 3.4in"><table class="t ec" style="font-size:8.8pt;line-height:1.14"><tr><th>Layer</th><th>Enters at cycle</th><th>At (s)</th><th>Cycles it plays</th></tr>{ex_enter_rows()}</table></div>'
             f'<p style="margin:0;font-size:9pt;line-height:1.32">{ARR_CYCLES} cycles × {fmt(EX_CYCLE_S)} s = {fmt(ARR_SECONDS)} s. The layers enter at {listing([exact((ENTER[l] - 1) * EX_CYCLE_S) for l in LAYERS])} seconds, and all {NSND} layers play in cycles 5 to 8. '
             f'The layers play {LAYER_CYCLES} layer-cycles in all.</p></div>'
             f'{D.H2("8 · Mix choices")}'
             f'<p style="margin:0;font-size:9.6pt;line-height:1.34">The low drum is set first and stays in the center, so the pulse is steady. The shaker has the most hits, so it is panned left and kept quiet. The bell is panned right and kept short. '
             f'The student soloed two layers at a time to hear where they land together, and kept the master peak below 0 dBFS.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div class="box"><span class="k">9 · Three feedback questions (invented)</span><p style="margin:0;font-size:9.6pt;line-height:1.32">{qs}</p></div>'
             f'<div class="box acc-b"><span class="k">10 · Moments to point out in class</span><ul style="margin:0">'
             f'<li style="font-size:9.6pt;margin-bottom:2pt">At cycle 5, solo the call and the answer and hear one replying to the other.</li>'
             f'<li style="font-size:9.6pt;margin-bottom:0">At {EX_BPM} BPM a cycle is exactly 8 s, so the class can count the entrances at 0, 8, 16, 24 and 32 seconds.</li></ul></div></div>')
    return D.page("Worked example · the call, the coincidences and the layer map", "EXAMPLE", "Teacher", inner, n, wm, ak=True, key="example2")


PAGES = {"howto": howto_page, "overview": overview_page, "culture": culture_page, "setup": setup_page, "example": example_page, "example2": example2_page,
         "timing": timing_page, "ratio": ratio_page, "lcm": lcm_page, "pattern": pattern_page, "cycle": cycle_page, "roles": roles_page, "arrange": arrange_page, "mix": mix_page, "nguzo": nguzo_page}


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
    PROJ_SIZE = 12.2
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




BADGE = {"timing": "Class 1", "ratio": "Class 1", "lcm": "Class 1", "pattern": "Class 1", "cycle": "Class 2", "roles": "Class 2", "arrange": "Class 3", "mix": "Class 3", "nguzo": "Class 3",
         "present": f"Classes {CLASSES - 1}–{CLASSES}"}
EXPECT_STEP = {"timing": {1}, "ratio": {2}, "lcm": {2}, "pattern": {3}, "cycle": {4}, "roles": {5}, "arrange": {6}, "mix": {6}}
# the table rows the timing page prints (BPM: ms per step, ms per beat, 16-step loop s, 12-step loop s, cycle s, 8 cycles s), worked out by hand
WANT_TEMPO = {80: ("187.50", "750.00", "3.000", "2.250", "9.000", "72.000"), 90: ("166.67", "666.67", "2.667", "2.000", "8.000", "64.000"), 100: ("150.00", "600.00", "2.400", "1.800", "7.200", "57.600"),
              110: ("136.36", "545.45", "2.182", "1.636", "6.545", "52.364"), 120: ("125.00", "500.00", "2.000", "1.500", "6.000", "48.000")}
WANT_COUNTS = {0: [2, 10, 24, 26, 34], 1: [5, 8, 14, 18, 19, 22, 29, 31, 38, 40, 42, 46, 48], 2: [3, 6, 12, 13, 15, 16, 21, 30, 32, 35, 36, 37, 41, 43, 45, 47],
               3: [4, 7, 9, 11, 17, 20, 25, 27, 28, 44], 4: [1, 23, 33, 39]}      # by hand, from the five loops
WANT_PAIRS = {("LOW DRUM", "BELL"): 48, ("LOW DRUM", "SHAKER"): 16, ("LOW DRUM", "HIGH CALL"): 16, ("LOW DRUM", "HIGH ANSWER"): 16, ("BELL", "SHAKER"): 24,
              ("BELL", "HIGH CALL"): 48, ("BELL", "HIGH ANSWER"): 48, ("SHAKER", "HIGH CALL"): 16, ("SHAKER", "HIGH ANSWER"): 16, ("HIGH CALL", "HIGH ANSWER"): 16}
SLIDE_PAGE_REFS = ((4, "culture"), (6, "ratio"), (7, "timing"), (8, "lcm"), (9, "pattern"), (10, "cycle"), (12, "logicref"), (13, "roles"), (14, "arrange"), (15, "mix"))     # (index into SLIDES, page the notes must name)
NEGATIONS = ("not", "no ", "never", "nor ", "n’t", "without", "none")


def svg_count(svg, cls):
    return len(re.findall(rf'class="{cls}"', svg))


def verify_content():
    errs = []
    counts = dict(goals=(GOALS, 4), vocab=(VOCAB, 8), reqs=(REQS, 7), steps=(STEPS, 7), tips=(TIPS, 4), check=(CHECK, 6),
                  rubric=(RUBRIC, 5), struggles=(STRUGGLES, 4), resources=(RESOURCES, 5), slides=(SLIDES, 20), plan=(PLAN, 28),
                  logic=(LOGIC_REF, 8), sounds=(SOUNDS, 5), roles=(ROLES, 5), sections=(ARR_SECTIONS, 2), principles=(NGUZO, 7), sources=(SOURCES, 8))
    for nm, (lst, nexp) in counts.items():
        if len(lst) != nexp:
            errs.append(f"{nm}: {len(lst)} items, expected {nexp}")
    if RUBRIC_TOTAL != 25 or LEVELS != [1, 2, 3, 4, 5] or len(RUBRIC_SHORT) != 5:
        errs.append("rubric is /25, levels 1-5")
    if FILE_NAME not in CHECK[2]:
        errs.append("file name format must be on the checklist")
    if [w for w, _ in VOCAB] != ["Polyrhythm", "Cross-rhythm", "Loop length", "Cycle", "Least common multiple", "Call and response", "Bell pattern", "Pan"]:
        errs.append("vocabulary: polyrhythm, cross-rhythm, loop length, cycle, least common multiple, call and response, bell pattern, pan")
    if set(TAGS) & {"Holiday", "Student Practice", "Theme", "Seasonal"} or "Performing Arts" in SUBJECTS:
        errs.append("tags and subjects must not be headings")
    if "Christmas-Chanukah-Kwanzaa" not in TAGS:
        errs.append("the Kwanzaa tag entry (a real entry of TAG-OPTIONS.json) is expected")
    if len(LISTING_TITLE) > 80 or "Logic Pro" not in LISTING_TITLE[:30]:
        errs.append("listing title: at most 80 characters, 'Logic Pro' in the first 30")
    for w in ("kwanzaa", "new year", "winter", "holiday", "christmas", "hanukkah", "chanukah", "celebrat", "december", "season", "festiv", "cultural", "african"):
        if w in LISTING_TITLE.lower():
            errs.append(f"the listing title must not hold the seasonal or holiday word {w} (TpT Seasonal Titles rule)")
    if "kwanzaa" in (TITLE + COVER_A + COVER_C + " ".join(SQ_B_LINES) + SQ_SUB + " ".join(h[0] + h[2] for h in SQ_HEADS.values()) + " ".join(SQ_BANDS.values())).lower():
        errs.append("no holiday word on the cover or the preview images")
    if len(STEP_NAMES) != len(STEPS) or any(not s.startswith(f"<b>{nm}</b>") for s, nm in zip(STEPS, STEP_NAMES)):
        errs.append("STEPS must start with the bold names in STEP_NAMES (the pages cite them)")
    # ---- the timing arithmetic for 4/4 and 16th-note steps, by hand first
    if [spb(b) for b in (120, 90, 100)] != [Fraction(1, 2), Fraction(2, 3), Fraction(3, 5)] or [step_len(b) for b in (120, 90, 100)] != [Fraction(1, 8), Fraction(1, 6), Fraction(3, 20)]:
        errs.append("seconds per beat = 60 / BPM and per step = 15 / BPM: 0.5 and 0.125 at 120; 2/3 and 1/6 at 90; 0.6 and 0.15 at 100")
    if step_len(90) * 4 != spb(90) or float(1000 * step_len(90)) < 166.66 or float(1000 * step_len(90)) > 166.67 or dec(1000 * step_len(90), 2) != "166.67":
        errs.append("90 BPM: a step is 1/6 s = 166.666… ms (prints 166.67) and a beat holds 4 steps")
    if abs(48 * 15.0 / 90 - 8.0) > 1e-12 or cycle_len(90) != 8 or cycle_len(EX_BPM) != 720 / Fraction(EX_BPM) or cycle_len(120) != 6 or cycle_len(100) != Fraction(36, 5):
        errs.append("cycle = 48 x 15 / BPM = 720 / BPM s: 8 s at 90, 6 s at 120, 7.2 s at 100")
    if ARR_CYCLES * cycle_len(90) != 64 or ARR_SECONDS != 64 or ARR_CYCLES * 720 / 90 != 64.0:
        errs.append("8 cycles at 90 BPM = 64 s")
    if step_time(90, 23) != Fraction(11, 3) or dec(step_time(90, 23), 3) != "3.667" or abs(float(step_time(90, 23)) - 22 * 15.0 / 90) > 1e-12 or step_time(90, 1) != 0:
        errs.append("cycle step 23 at 90 BPM = 22 x 15 / 90 = 11/3 = 3.667 s; step 1 is at 0")
    for bpm, row in WANT_TEMPO.items():
        have = (dec(1000 * step_len(bpm), 2), dec(1000 * spb(bpm), 2), dec(loop_len(16, bpm), 3), dec(loop_len(12, bpm), 3), dec(cycle_len(bpm), 3), dec(ARR_CYCLES * cycle_len(bpm), 3))
        if have != row:
            errs.append(f"timing row at {bpm} BPM: computed {have}, expected {row}")
    # ---- the LCM, three ways, and by hand
    lens = sorted(set(LOOP.values()))
    if lens != [8, 12, 16] or sorted(LOOP.values()) != [8, 12, 16, 16, 16] or [LOOP[l] for l in LAYERS] != [16, 12, 8, 16, 16]:
        errs.append("the five loops are 16, 12, 8, 16 and 16 steps")
    if not (CYCLE == lcm_by_primes(lens) == lcm_by_counting(lens) == 48 == math.lcm(8, 12, 16)):
        errs.append("the cycle: LCM of 8, 12 and 16 is 48 by prime factors, by counting and by math.lcm")
    if [prime_factors(n) for n in (16, 12, 8)] != [[2, 2, 2, 2], [2, 2, 3], [2, 2, 2]] or CYCLE // STEPS_BEAT != 12 or CYCLE // STEPS_BAR != 3:
        errs.append("16 = 2x2x2x2, 12 = 2x2x3, 8 = 2x2x2; 48 steps = 12 beats = 3 bars")
    if [REPS[l] for l in LAYERS] != [3, 4, 6, 3, 3] or [HITS_CYCLE[l] for l in LAYERS] != [9, 28, 30, 12, 12] or ALL_HITS != 91 or LOOP_TOTAL != 68 or LOOP_HIT_TOTAL != 23 or [HITS_LOOP[l] for l in LAYERS] != [3, 7, 5, 4, 4]:
        errs.append("repeats 3, 4, 6, 3, 3; hits per loop 3, 7, 5, 4, 4 = 23; hits per cycle 9, 28, 30, 12, 12 = 91; loop cells 68")
    for nm in LAYERS:
        h = HITS[nm]
        if h != sorted(set(h)) or not all(1 <= s <= LOOP[nm] for s in h):
            errs.append(f"{nm}: hits must be distinct, rising and inside the loop: {h}")
        sim = [t + 1 for t in range(CYCLE) if ((t % LOOP[nm]) + 1) in h]       # simulate the loop step by step
        if sim != HIT_STEPS[nm]:
            errs.append(f"{nm}: the cycle steps from simulation differ from the data")
    if HIT_STEPS["LOW DRUM"] != [1, 7, 11, 17, 23, 27, 33, 39, 43] or len(HIT_STEPS["BELL"]) != 28 or len(HIT_STEPS["SHAKER"]) != 30:
        errs.append("low drum hits on cycle steps 1, 7, 11, 17, 23, 27, 33, 39, 43; the bell plays 28 and the shaker 30")
    if max(HITS["HIGH CALL"]) > 8 or min(HITS["HIGH ANSWER"]) < 9 or set(HITS["HIGH CALL"]) & set(HITS["HIGH ANSWER"]) or HITS["HIGH CALL"] != [1, 4, 6, 7] or HITS["HIGH ANSWER"] != [9, 12, 14, 16]:
        errs.append("the call lives in steps 1-8 and the answer in steps 9-16 of the same loop; they never share a step")
    if {k: BY_COUNT[k] for k in range(5)} != WANT_COUNTS or BY_COUNT[5] != [] or [len(BY_COUNT[k]) for k in range(5)] != [5, 13, 16, 10, 4] or sum(k * len(BY_COUNT[k]) for k in range(5)) != 91 or sum(len(v) for v in BY_COUNT.values()) != 48:
        errs.append("layers per cycle step by hand: 0 on 5 steps, 1 on 13, 2 on 16, 3 on 10, 4 on 4 (48 steps, 91 hits)")
    if BUSY != sorted(WANT_COUNTS[3] + WANT_COUNTS[4]) or len(BUSY) != 14 or sum(COUNT[s] for s in range(1, CYCLE + 1)) != ALL_HITS:
        errs.append("14 steps have three or more layers")
    for (a, b), want in WANT_PAIRS.items():
        if math.lcm(LOOP[a], LOOP[b]) != want or (a, b) not in PAIRS:
            errs.append(f"pair {a}/{b}: LCM {want}")
    if len(PAIRS) != 10:
        errs.append("10 pairs of five layers")
    ratio_meet = [math.lcm(tot // a, tot // b) for tot, a, b in RATIO_ROWS]
    if ratio_meet != [12, 12, 6, 20, 12] or [(t, a, b) for t, a, b in RATIO_ROWS] != [(12, 4, 3), (12, 3, 2), (12, 6, 4), (20, 5, 4), (24, 8, 6)]:
        errs.append("4 against 3 in 12 steps: gaps 3 and 4 meet after 12; other rows 12, 6, 20 and 12")
    if [x for x in range(1, 13) if x % 3 == 1 and x % 4 == 1] != [1] or {1 + 3 * k for k in range(4)} != {1, 4, 7, 10} or {1 + 4 * k for k in range(3)} != {1, 5, 9}:
        errs.append("4 against 3: hits on 1, 4, 7, 10 and 1, 5, 9; together only on step 1")
    # ---- the layers
    if [s[0] for s in SOUNDS] != ["LOW DRUM", "BELL", "SHAKER", "HIGH CALL", "HIGH ANSWER"] or [s[5] for s in SOUNDS] != ["CENTER", "RIGHT", "LEFT", "LEFT", "RIGHT"]:
        errs.append("the five layers and pans: low drum center, bell right, shaker left, call left, answer right")
    if {s[2] for s in SOUNDS} != {r for r, _, _ in ROLES} or any(not (1 <= s[3] <= 3) for s in SOUNDS):
        errs.append("every role is used by a layer, and pitch is 1 to 3")
    for s in SOUNDS:
        if f"{len(s[8])} hits in" not in s[7] or f"loop of {s[4]} steps" not in s[7] or listing(s[8]) not in s[7].replace("steps ", "").replace("grid ", "").replace("the first half of a ", "").replace("the second half of a ", ""):
            errs.append(f"{s[0]}: the 'what it plays' text must match its loop length and hits: {s[7]}")
    # ---- the layer map
    if ENTER != {"LOW DRUM": 1, "BELL": 2, "SHAKER": 3, "HIGH CALL": 4, "HIGH ANSWER": 5} or PER_CYCLE != [1, 2, 3, 4, 5, 5, 5, 5] or LAYER_CYCLES != 30 or [len(cycles_of(l)) for l in LAYERS] != [8, 7, 6, 5, 4]:
        errs.append("layer map: one layer enters in each of cycles 1-5 (1, 2, 3, 4, 5 layers, then 5, 5, 5), 30 layer-cycles = 8 + 7 + 6 + 5 + 4")
    if [exact((ENTER[l] - 1) * cycle_len(90)) for l in LAYERS] != ["0", "8", "16", "24", "32"]:
        errs.append("entrances at 0, 8, 16, 24 and 32 s")
    # ---- the drawings, counted again
    lp, lb = loops_body(1500, "l check")[0], loops_body(1500, "lb check", blank=True)[0]
    if svg_count(lp, "cell") != LOOP_TOTAL or svg_count(lp, "hit") != LOOP_HIT_TOTAL or svg_count(lb, "cell") != 68 or svg_count(lb, "hit") != 0:
        errs.append("the loop grids must hold 68 cells and 23 hits; the blank grid 68 cells and no hits")
    ys = [round(float(y)) for y in re.findall(r'class="hit" x="[\d.]+" y="([\d.]+)"', lp)]
    for ln, nm in enumerate(LAYERS):
        if len([y for y in ys if round(78 + ln * 70 + 7) == y]) != HITS_LOOP[nm]:
            errs.append(f"loop grid {nm}: the drawing holds a different number of hits than the data")
    if re.findall(r">(\d+) steps(?:, \d+ hits)?<", lp) != [f"{LOOP[l]}" for l in LAYERS] or re.findall(r">\d+ steps, (\d+) hits<", lp) != ["3", "7", "5", "4", "4"]:
        errs.append("the loop grid labels must read 16, 12, 8, 16, 16 steps and 3, 7, 5, 4, 4 hits")
    cb = cycle_body(1600, "c check")[0]
    if svg_count(cb, "cell") != NSND * CYCLE or svg_count(cb, "hit") != ALL_HITS or svg_count(cb, "rst") != sum(REPS[l] - 1 for l in LAYERS) or svg_count(cb, "rst") != 14 or svg_count(cb, "cnt") != CYCLE or svg_count(cb, "co") != 14:
        errs.append("the cycle map must hold 240 cells, 91 hits, 14 loop restarts, 48 counts and 14 marked steps")
    if [int(x) for x in re.findall(r'class="cnt"[^>]*>(\d+)<', cb)] != [COUNT[s] for s in range(1, CYCLE + 1)]:
        errs.append("the drawn layer counts do not match the data")
    ys = [round(float(y)) for y in re.findall(r'class="hit" x="[\d.]+" y="([\d.]+)"', cb)]
    for ln, nm in enumerate(LAYERS):
        if len([y for y in ys if round(104 + ln * 44 + 6) == y]) != HITS_CYCLE[nm]:
            errs.append(f"cycle map {nm}: the drawing holds a different number of hits than the data")
    ab = arr_body(1600, "a check")[0]
    if svg_count(ab, "block") != NSND or svg_count(ab, "cnt") != ARR_CYCLES or svg_count(ab, "sec") != 2 or svg_count(ab, "lane") != NSND or [int(x) for x in re.findall(r'class="cnt"[^>]*>(\d+)<', ab)] != PER_CYCLE:
        errs.append("the layer map drawing must hold 5 blocks, 8 counts matching the data, 2 section bars and 5 lanes")
    if re.findall(r'text-anchor="(?:start|middle|end)" fill="#000" >(0|8|16|24|32|40|48|56|64)<', ab) != ["0", "8", "16", "24", "32", "40", "48", "56", "64"]:
        errs.append("the drawn start seconds must be 0, 8, 16, ... 56 and the end 64")
    rb = ratio_body(1500, "r check")[0]
    if svg_count(rb, "cell") != 36 or svg_count(rb, "hit") != 8:
        errs.append("the 4-against-3 drawing must hold 36 cells and 8 hits")
    ob = roles_body(1600, "o check")[0]
    if svg_count(ob, "row") != NSND or svg_count(ob, "icon") != NSND or svg_count(ob, "chip") != NSND or svg_count(ob, "lchip") != NSND or svg_count(ob, "pchip") != NSND or \
       svg_count(ob, "dot on") + svg_count(ob, "dot off") != NSND * 3 or svg_count(ob, "dot on") != sum(s[3] for s in SOUNDS):
        errs.append("the layer table drawing must hold 5 rows, 5 icons, 5 role chips, 5 loop chips, 5 pan chips and 15 dots")
    for nm, _, role, p, ln, pan, _, _, _ in SOUNDS:
        if f">{nm}<" not in ob or f">{role}<" not in ob or f">{PITCH_W[p]}<" not in ob or f">{ln} STEPS<" not in ob or f">{pan}<" not in ob:
            errs.append(f"the layer table drawing must print {nm}, {role}, {PITCH_W[p]}, {ln} STEPS and {pan}")
    for k in ICON_KINDS:
        if len(icon(k, 0, 0)) < 80:
            errs.append(f"icon {k} is empty")
    # ---- Logic wording: newer tools are hedged
    for nm, txt in LOGIC_REF:
        if any(w in txt for w in ("Drum Machine Designer", "Step Sequencer", "Quick Sampler", "Marker track", "key command", "Loop option")) and "if your version" not in txt.lower():
            errs.append(f"Logic reference '{nm}' must hedge a newer or version-specific tool with 'if your version'")
    joined = " ".join(t for _, t in LOGIC_REF)
    for w in ("Drum Machine Designer", "Step Sequencer", "Piano Roll", "Quick Sampler", "pattern length", "Mixer", "Bounce", "0 dBFS", "4/4", "90 BPM", "16th notes"):
        if w.lower() not in joined.lower():
            errs.append(f"the Logic quick reference must name {w}")
    # ---- the worked example
    for need in ("4/4 at 90 BPM", "15 ÷ 90 = 0.1666… seconds (166.67 ms)", "720 ÷ 90 = 8 seconds", "16, 12, 8, 16 and 16 steps", "least common multiple, 48 steps = 12 beats = 3 bars", "9 + 28 + 30 + 12 + 12 = 91 hits",
                 "14 of the 48 steps", "steps 1, 23, 33 and 39", "8 cycles = 64 seconds", "0, 8, 16, 24 and 32 seconds", "5 layers"):
        if need not in EX_STRONG:
            errs.append(f"the clear plan must say '{need}'")
    # ---- culture: every fact is sourced, every source id exists, every URL is real-looking, the key facts are spelled right
    sids = {s for s, _, _ in SOURCES}
    for i, t, s in CULTURE_FACTS + RHYTHM_FACTS:
        if not s or any(x.strip() not in sids for x in s.split(",")):
            errs.append(f"culture fact {i} names a source that is not in the list: {s}")
    if [i for i, _, _ in CULTURE_FACTS] != [f"K{k}" for k in range(1, 9)] or [i for i, _, _ in RHYTHM_FACTS] != [f"R{k}" for k in range(1, 6)]:
        errs.append("culture facts K1-K8 and rhythm facts R1-R5")
    if any(not u.startswith("https://") for _, _, u in SOURCES):
        errs.append("every source has an https URL")
    cf = " ".join(t for _, t, _ in CULTURE_FACTS)
    for need in ("1966", "Maulana Karenga", "December 26 to January 1", "matunda ya kwanza", "first fruits", "Umoja (unity)", "Kujichagulia (self-determination)", "Ujima (collective work and responsibility)",
                 "Ujamaa (cooperative economics)", "Nia (purpose)", "Kuumba (creativity)", "Imani (faith)", "kinara", "mishumaa saba", "mkeka", "karamu", "December 31", "African American"):
        if need not in cf:
            errs.append(f"culture facts must state: {need}")
    if [a for a, _ in NGUZO] != ["Umoja", "Kujichagulia", "Ujima", "Ujamaa", "Nia", "Kuumba", "Imani"] or [b for _, b in NGUZO] != ["Unity", "Self-determination", "Collective work and responsibility", "Cooperative economics", "Purpose", "Creativity", "Faith"]:
        errs.append("the Nguzo Saba: Umoja, Kujichagulia, Ujima, Ujamaa, Nia, Kuumba, Imani with their English names")
    # ---- no forbidden themes in any text a buyer reads
    allt = " ".join([THEME, BUILD_NOTE, RHYTHM_NOTE, CULTURE_NOTE, OVERVIEW, " ".join(GOALS), " ".join(f"{a} {b}" for a, b in VOCAB), " ".join(REQS), " ".join(STEPS), " ".join(TIPS), " ".join(CHECK),
                     " ".join(d for _, ds in RUBRIC for d in ds), TN_REINFORCES, " ".join(STRUGGLES), VAR_EASY, VAR_HARD, " ".join(f"{a} {b}" for a, b in RESOURCES), TN_NOTE,
                     " ".join(GRADING), " ".join(d["do"] for d in PACING), SONG_NOTE, VOICE_NOTE, " ".join(t for _, t in LOGIC_REF), EX_STRONG, EX_NOTE, " ".join(EX_QUESTIONS),
                     " ".join(f"{s[1]} {s[6]} {s[7]}" for s in SOUNDS), " ".join(" ".join((s[2], s[3], s[4])) for s in SLIDES)]).lower()
    for w in ("cham" + "pagne", "wine", "beer", "cocktail", "alcohol", "santa", "reindeer", "shopping", "buy ", "tribal", "primitive", "exotic", "ethnic", "authentic african", "ancient african", "voodoo"):
        if re.search(rf"\b{re.escape(w.strip())}\b", allt):
            errs.append(f"no alcohol, shopping or stereotype wording: '{w.strip()}'")
    for m in re.finditer(r"kwanzaa music|religio|a religion", allt):
        if not any(neg in allt[max(0, m.start() - 70):m.start()] or neg in allt[m.start():m.end() + 25] for neg in NEGATIONS):
            errs.append(f"'{m.group(0)}' must only appear in a negation: …{allt[max(0, m.start() - 50):m.end() + 20]}…")
    for w in ("colour", "favour", "centre", "licence", "grey", "metre ", "organis", "recognis", "practise", "analyse", "whilst", "milli-second", "equalis", "normalis", "behaviour", "crotchet", "quaver"):
        if w in allt:
            errs.append(f"US spelling: '{w}'")
    for w in ("qa ", "inspector", "verified by", "--check", "gen.py"):
        if w in allt.replace("verified before", ""):
            errs.append(f"internal wording in buyer-facing text: '{w}'")
    for w in ("wikipedia", "imslp", "apple support", "national geographic", "history.com"):
        if w in allt:
            errs.append(f"only the culture page (and UPLOAD.md, SOURCES.md) may name a source ({w}); slide notes say 'the sources' ")
    for w in (" hz", "khz", "-12 to -6", "−12 to −6", "−6 dbfs", "-6 dbfs"):
        if w in allt:
            errs.append(f"no frequency or level numbers in a kit that has no source for them: '{w}'")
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
    if [s[0] for s in SLIDES] != [1] * 10 + [2] * 4 + [3] * 6 or SLIDES[3][1] != "days":
        errs.append("deck classes: slides 1-10 Class 1, 11-14 Class 2, 15-20 Class 3; slide 4 is the 'days' slide (it gets the Classes 1-3 badge)")
    if [d["slides"] for d in PACING] != [(1, 10), (11, 14), (15, 20)]:
        errs.append("pacing slide slots 1-10, 11-14, 15-20")
    # ---- the hero art, used whole: the viewBox is the 1400 px file plus 24 units; the art's own pixels keep at least 40 units from the viewBox edge (not cropped, redrawn or recolored)
    hp = os.path.join(HERE, "art", "hero.png")
    if not os.path.exists(hp):
        errs.append("art/hero.png is missing")
    else:
        from PIL import Image
        im = Image.open(hp)
        if im.size != (1400, 1400):
            errs.append("art/hero.png must be the pre-made 1400 x 1400 file")
        x0, y0, x1, y1 = alpha_bbox(hp)
        if min(x0 - HX, y0 - HY, HX + HW - 1 - x1, HY + HH - 1 - y1) < 40 or (HX, HY, HW, HH) != (-24, -24, 1448, 1448):
            errs.append(f"hero art {x0, y0, x1, y1} is closer than 40 units to the viewBox {HX, HY, HX + HW, HY + HH}")
    if "--check" in sys.argv:
        errs += drawing_edge_errors() + footer_gap_errors()
    return errs


COUNT_WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "twelve": 12, "sixteen": 16}


def count_claim_errors(texts):
    """Every stated number of layers, loops, cells, hits, steps, cycles, lanes or pairs equals the drawings and the data."""
    errs = []
    allowed_steps = {1, 2, 3, 4, 8, 12, 16, 24, 20, 48, 15, 10, 5, 6, 9, 0}
    allowed_hits = {3, 4, 5, 7, 9, 12, 23, 28, 30, 91, 8}
    for label, t in texts:
        for m in re.finditer(r"\b(\d+) layers\b", t):
            if int(m.group(1)) != NSND:
                errs.append(f"{label}: '{m.group(0)}' but there are {NSND} layers")
        for m in re.finditer(r"\b(\d+) cycles\b", t):
            if int(m.group(1)) not in {1, 3, 5, 6, 8, 4, 2, 7}:
                errs.append(f"{label}: '{m.group(0)}' is not a cycle count from the plan")
        for m in re.finditer(r"(?<![\d.–])\b(\d+)-step\b", t):
            if int(m.group(1)) not in allowed_steps:
                errs.append(f"{label}: '{m.group(0)}' is not a loop or cycle length from the plan")
        for m in re.finditer(r"(?<![\d.–×])\b(\d+) steps\b", t):
            if int(m.group(1)) not in allowed_steps | {68, 36, 240, 13, 14, 16, 5}:
                errs.append(f"{label}: '{m.group(0)}' is not a step count from the loops or the cycle")
        for m in re.finditer(r"(?<![\d.–×+] )(?<![\d.–×+])\b(\d+) hits\b", t):
            if int(m.group(1)) not in allowed_hits:
                errs.append(f"{label}: '{m.group(0)}' is not a hit count from the patterns")
        for m in re.finditer(r"\b(\d+) roles\b", t):
            if int(m.group(1)) != len(ROLES):
                errs.append(f"{label}: '{m.group(0)}' but there are {len(ROLES)} roles")
        for m in re.finditer(r"\b(\d+) lanes\b", t):
            if int(m.group(1)) != NSND:
                errs.append(f"{label}: '{m.group(0)}' but the grids have {NSND} lanes")
    return errs


C1_BANNED = r"\bpan\b|\bmix(ing)?\b|\barrange(ment|d)?\b|\bcall and response\b|\bStep Sequencer\b|\bbounce\b"
C2_BANNED = r"\barrange(ment|d)?\b|\bmix(ing)?\b|\bbounce\b|\bentr(y|ies|ance|ances)\b"


def class_step_errors():
    """A deck slide badged Class 2 does not name the arrangement, mix or entrances (Class 3), and a Class 1 slide does not teach call and response, pan or the Step Sequencer (Class 2) or the arrangement (Class 3).
    Title, listen and 'days' slides and slide 3 may preview the whole project."""
    errs = []
    for i, s in enumerate(SLIDES, start=1):
        shown = " ".join((s[2], s[3] if s[1] != "pic" else ""))
        if s[0] == 2 and re.search(C2_BANNED, shown, re.I):
            errs.append(f"deck slide {i} is badged Class 2 but names arrangement, mix or entrance content, which the pacing page assigns to Class 3")
        if s[0] == 1 and re.search(C1_BANNED, shown, re.I) and s[1] not in ("title", "days", "listen") and i != 3:
            errs.append(f"deck slide {i} is badged Class 1 but teaches Class 2 or 3 content")
    return errs


def verify_outputs(flat, stext, notes):
    errs = []
    alldeck = " ".join(stext + notes)
    txt = " ".join(flat)
    if "No audio" not in notes[0]:
        errs.append("deck slide 1 notes must say 'No audio'")
    for need in ("No audio, recordings, lyrics or notation", "invented plan on paper", "polyrhythm", "cross-rhythm", "call and response", "least common multiple", "Step Sequencer", "Drum Machine Designer",
                 "loop", "cycle", "layer", "bell", "shaker", "pan", "166.67", "720 ÷ BPM", "15 ÷ BPM", "60 ÷ BPM", "48 steps", "90 BPM", "8 seconds", "16th-note",
                 "if your version", "0 dBFS", "step grid", "listening descriptions" if False else "starting idea", "Kwanzaa", "secular", "African American", "Nguzo Saba", "another theme",
                 "Created with the help of digital and AI tools. Notation and answer keys are verified before release."):
        if need.lower() not in txt.lower().replace("- ", "-"):
            errs.append(f"PDF must say: '{need}'")
    if "What changed" in txt or "Kept as I wrote it" in txt or "my project menu" in txt or "my Digital Music Production" in txt:
        errs.append("ORIGINAL kit: no wording about changes to an owner's sheet")
    if "checked by hand" in txt or "handmade" in txt.lower() or "classroom-tested" in txt.lower() or "hand-checked" in txt.lower():
        errs.append("never claim hand checks or classroom testing for a new product")
    if GRADES_TEXT != "9–12" or "Grades 9–12" not in txt:
        errs.append("PDF: 'Grades 9–12'")
    for w in ("cham" + "pagne", "wine", "beer", "alcohol", "santa", "reindeer", "tribal", "primitive", "exotic"):
        if re.search(rf"\b{re.escape(w)}\b", (txt + " " + alldeck).lower()):
            errs.append(f"no alcohol, shopping or stereotype wording in this product ({w})")
    for w in ("colour", "favour", "centre", "licence", "grey", "metre", "organis", "recognis", "practise", "analyse", "whilst", "milli-second", "colourful", "equalis", "crotchet"):
        if w in txt.lower().replace("greyscale", ""):
            errs.append(f"US spelling: '{w}' in the PDF")
    if re.search(r"\b(QA|inspector|gen\.py|--check)\b", txt + " " + alldeck):
        errs.append("internal QA wording in buyer-facing text")
    for w in (" Hz", "kHz", "−12 to −6", "−6 dBFS"):
        if w in txt or w in alldeck:
            errs.append(f"no frequency or level numbers without a source: '{w}'")
    # sources are named only on the culture page (and the pages that point to it by number)
    for k in PLAN:
        if k in ("culture", "terms"):
            continue
        t = flat[D.IX(k) - 1]
        for w in ("Wikipedia", "National Geographic", "HISTORY,", "Apple, Logic"):
            if w in t:
                errs.append(f"page {D.IX(k)} ({k}) names a source ({w}); only the culture page lists sources")
    for w in ("Wikipedia", "National Geographic", "history.com", "Apple Support"):
        if w in alldeck:
            errs.append(f"the deck names a source ({w}); the notes say 'the sources' and point to the culture page")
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
    for need in ("Seconds per step = 15 ÷ BPM", "Seconds per beat = 60 ÷ BPM", "A loop of n steps lasts n × 15 ÷ BPM seconds", "48 × 15 ÷ BPM = 720 ÷ BPM", "15 ÷ 90 = 0.1666… s = 166.67 ms", "720 ÷ 90 = 8 s per cycle",
                 "Step 1: plan the timing", "5 rounds up", "5760 ÷ BPM", "8 × 90 ÷ 15 = 48 steps", "4 × 90 ÷ 15 = 24 steps", "2 × 90 ÷ 15 = 12 steps"):
        if need.lower() not in rc.lower():
            errs.append(f"timing page must say '{need}'")
    for k in (8, 12, 16, 24, 48):
        if dec(loop_len(k, 90), 3) not in rc:
            errs.append(f"timing page: the {k}-step loop length is not printed")
    # ---- the ratio page
    rr_ = raw("ratio")
    for tot, a, b in RATIO_ROWS:
        row = f"{a} against {b} {tot} {tot // a} {tot // b} {math.lcm(tot // a, tot // b)}"
        if row not in rr_:
            errs.append(f"ratio page: row '{row}' is not printed")
    for need in ("Step 2: choose the loop lengths", "not readily heard as coming from one another", "4 IN 12 STEPS", "3 IN 12 STEPS", "BOTH TOGETHER", "grid steps 1, 4, 7 and 10", "grid steps 1, 5 and 9", "12 × 15 ÷ 90 = 2 seconds",
                 "My own ratio", "broad statements", "traditions differ"):
        if need.lower() not in rr_.lower():
            errs.append(f"ratio page must say '{need}'")
    # ---- the LCM page
    rl = raw("lcm")
    for nm in LAYERS:
        row = f"{nm.title()} {LOOP[nm]} {factors_text(LOOP[nm])} {REPS[nm]} {HITS_LOOP[nm]} {HITS_CYCLE[nm]}"
        if row not in rl:
            errs.append(f"LCM page: row '{row}' is not printed")
    if f"All layers 23 91" not in rl:
        errs.append("LCM page: the totals row 23 and 91 is not printed")
    for a, b in PAIRS:
        m = math.lcm(LOOP[a], LOOP[b])
        row = f"{SHORT[a].title()} and {SHORT[b].title()} {LOOP[a]}, {LOOP[b]} {m} {m + 1} {dec(loop_len(m, 90), 3)}"
        if row not in rl:
            errs.append(f"LCM page: pair row '{row}' is not printed")
    for need in ("Step 2: choose the loop lengths, continued", "2 × 2 × 2 × 2 × 3 = 48", "The first number on every list is 48", "16, 32, 48", "12, 24, 36, 48", "8, 16, 24, 32, 40, 48", "48 steps = 12 beats = 3 bars of 4/4 = 8.000 s at 90 BPM",
                 "3 × 3 = 9, 7 × 4 = 28, 5 × 6 = 30, 4 × 3 = 12 and 4 × 3 = 12", "the LCM of 6 and 8 is 24", "of 10 and 4 is 20", "of 9, 6 and 4 is 36"):
        if need.lower() not in rl.lower():
            errs.append(f"LCM page must say '{need}'")
    # ---- the loop grids page
    rp = raw("pattern")
    for nm in LAYERS:
        row = f"{nm.title()} {LOOP[nm]} {HITS_LOOP[nm]} {LOOP[nm] - HITS_LOOP[nm]} {REPS[nm]} {HITS_CYCLE[nm]}"
        if row not in rp:
            errs.append(f"loop page: row '{row}' is not printed")
    if "All layers 68 23 45 91" not in rp:
        errs.append("loop page: the totals row 68, 23, 45, 91 is not printed")
    for need in ("Step 3: build the loops", "16 steps, 3 hits", "12 steps, 7 hits", "8 steps, 5 hits", "16 steps, 4 hits", "Five loops: 68 steps in all, 23 hits", "My loops", "grid steps 1, 7 and 11",
                 "never share a step", "original to this kit", "not claimed to be any traditional pattern", "HIGH ANSWER", "LOW DRUM"):
        if need.lower() not in rp.lower():
            errs.append(f"loop page must say '{need}'")
    # ---- the cycle page
    rcy = raw("cycle")
    for s in BUSY:
        who = ", ".join(SHORT[l].title() for l in LAYERS if s in HIT_STEPS[l])
        row = f"{s} {who} {COUNT[s]} {dec(step_time(90, s), 3)}"
        if row not in rcy:
            errs.append(f"cycle page: busy-step row '{row}' is not printed")
    for k in range(5):
        row = f"{k} {len(WANT_COUNTS[k])} {k * len(WANT_COUNTS[k])}"
        if row not in rcy:
            errs.append(f"cycle page: count row '{row}' is not printed")
    if "All 48 91" not in rcy:
        errs.append("cycle page: the totals row 48 and 91 is not printed")
    for need in ("Step 4: find the cycle", "48 steps = 12 beats = 3 bars", "91 hits in all", "14 steps with three or more", "0 × 5 + 1 × 13 + 2 × 16 + 3 × 10 + 4 × 4 = 91", "5 + 13 + 16 + 10 + 4 = 48",
                 "22 × 15 ÷ 90 = 3.667 s", "Call and response", "grid steps 1, 4, 6 and 7", "9, 12, 14 and 16", "My call", "My answer", "thick marks", "BAR 1", "BAR 3"):
        if need.lower() not in rcy.lower():
            errs.append(f"cycle page must say '{need}'")
    # ---- the layer table and layer map pages
    rro = raw("roles")
    for nm, _, role, p, ln, pan, use, how, _ in SOUNDS:
        if nm not in rro or role not in rro or pan not in rro or f"{nm} {use} {how}" not in rro or f"{ln} STEPS" not in rro:
            errs.append(f"layer page: {nm}, {role}, {pan}, {ln} STEPS and its source row must be printed")
    for need in ("Step 5: set the sounds", "5 layers, 5 roles", "PULSE", "TEXTURE", "CALL", "ANSWER", "starting idea", "not measurements", "My sounds and pans", "Check the sounds"):
        if need.lower() not in rro.lower():
            errs.append(f"layer page must say '{need}'")
    ra = raw("arrange")
    for nm in LAYERS:
        row = f"{nm.title()} {ENTER[nm]} {exact((ENTER[nm] - 1) * EX_CYCLE_S)} {len(cycles_of(nm))} {len(cycles_of(nm)) * CYCLE}"
        if row not in ra:
            errs.append(f"layer map page: entrance row '{row}' is not printed")
    for need in ("Step 6: arrange and mix", "5 layers", "8 cycles × 8 s = 64 s", "30 layer-cycles in all: 8 + 7 + 6 + 5 + 4", "CYCLE 8", "FULL GROOVE 6–8", "ENTRANCES 1–5", "SECONDS", "LAYERS", "My layer map",
                 "Layers 1 2 3 4 5 5 5 5"):
        if need.lower() not in ra.lower():
            errs.append(f"layer map page must say '{need}'")
    rx = raw("mix")
    for need in ("Step 6: arrange and mix, continued", "0 dBFS", "small moves", "plenty of room to spare", "Pulse first", "Pan and sound"):
        if need.lower() not in rx.lower():
            errs.append(f"mix page must say '{need}'")
    # ---- the culture and principles pages
    rcu = raw("culture")
    for i, t, s in CULTURE_FACTS + RHYTHM_FACTS:
        if i not in rcu or re.sub(r"\s+", " ", t) not in rcu or s not in rcu:
            errs.append(f"culture page: fact {i} with its sources ({s}) must be printed whole")
    for sid, title, url in SOURCES:
        if sid not in rcu or title not in rcu or url not in rcu.replace(" ", ""):
            errs.append(f"culture page: source {sid} ({title}) and its URL must be printed")
    for need in ("Sources and notes", "30 Nov 2026", "African American cultural celebration", "not as an ancient African holiday and not as a religion", "do not need to celebrate", "No costumes", "None of the sources calls any drum or rhythm",
                 "Another theme", "broad generalizations", "table of contents"):
        if need.lower() not in rcu.lower():
            errs.append(f"culture page must say '{need}'")
    rn = raw("nguzo")
    for a, b in NGUZO:
        if f"{a} {b}" not in rn:
            errs.append(f"principles page: '{a} {b}' is not printed")
    for need in ("Optional", "1966", "December 26 to January 1", "do not need to celebrate Kwanzaa", "another theme", "Nguzo Saba", "Do not claim that any drum or rhythm", "official Kwanzaa website", "Class 3"):
        if need.lower() not in rn.lower():
            errs.append(f"principles page must say '{need}'")
    # ---- the worked example prints its numbers
    re1 = raw("example") + " " + raw("example2")
    for t in (80, 90, 100):
        row = f"{t} {dec(1000 * step_len(t), 2)} {dec(cycle_len(t), 3)} {dec(ARR_CYCLES * cycle_len(t), 3)}"
        if row not in re1:
            errs.append(f"worked example: timing row '{row}' is not printed")
    for nm in LAYERS:
        row = f"{nm.title()} {ENTER[nm]} {exact((ENTER[nm] - 1) * EX_CYCLE_S)} {len(cycles_of(nm))}"
        if row not in re1:
            errs.append(f"worked example: entrance row '{row}' is not printed")
    for nm, _, role, p, ln, pan, _, _, _ in SOUNDS:
        row = f"{nm.title()} {role.title()} {ln} {HITS_LOOP[nm]} {REPS[nm]} {HITS_CYCLE[nm]} {pan.title()}"
        if row not in re1:
            errs.append(f"worked example: layer row '{row}' is not printed")
    for need in ("15 ÷ 90 = 0.1666… seconds (166.67 ms)", "720 ÷ 90 = 8 seconds", "91 hits", "(23 − 1) × 15 ÷ 90 = 3.667 s", "8 cycles × 8 s = 64 s", "14 of the 48 steps", "0, 8, 16, 24 and 32 seconds",
                 "30 layer-cycles in all", "grid steps 1, 23, 33 and 39", "silent (2, 10, 24, 26 and 34)", "four layers land together"):
        if need.lower() not in re1.lower():
            errs.append(f"worked example must say '{need}'")
    up = open(os.path.join(HERE, "UPLOAD.md"), encoding="utf8").read()
    so = open(os.path.join(HERE, "SOURCES.md"), encoding="utf8").read()
    errs += step_ref_errors(up, "UPLOAD.md")
    errs += count_claim_errors([("UPLOAD.md", up)])
    if "Grades 9-12" not in up or "`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade`" not in up:
        errs.append("UPLOAD.md: grades 9-12 in the description and section 3")
    if "no audio" not in up.lower() or "Open questions" not in up or "Timing numbers" not in up or "## 9. SOURCES" not in up:
        errs.append("UPLOAD.md: must say no audio is included, record the timing numbers checked, the open questions and have a SOURCES section")
    for label, doc in (("UPLOAD.md", up), ("SOURCES.md", so)):
        for sid, title, url in SOURCES:
            if url not in doc or title not in doc:
                errs.append(f"{label}: source {sid} ({title}) and its URL must be listed")
        for i, t, s in CULTURE_FACTS + RHYTHM_FACTS:
            if f"**{i}**" not in doc or t not in doc:
                errs.append(f"{label}: claim {i} must be listed with its text")
        for need in ("30 Nov 2026", "could not", "403"):
            if need not in doc:
                errs.append(f"{label}: must record what could not be fetched ({need})")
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
    # deck slides: nothing above the footer rule ends within FOOT_GAP px (96 per inch) of it
    for i, s in enumerate(prs.slides, start=1):
        rule = min((sh.top for sh in s.shapes if sh.top / 914400 > 6.9 and sh.height / 914400 < 0.05), default=None)
        if rule is None:
            continue
        for sh in s.shapes:
            if sh.top < rule and (rule - (sh.top + sh.height)) / 914400 * 96 < FOOT_GAP and sh.top / 914400 < 6.9:
                errs.append(f"deck slide {i}: a shape ends {(rule - (sh.top + sh.height)) / 914400 * 96:.1f}px above the footer rule (< {FOOT_GAP}px)")
    # deck art sits on the slide itself: transparent PNGs, never a white or off-white box
    from PIL import Image
    for k in DRAWINGS:
        im = Image.open(os.path.join(D.build_dir(), f"deck-{k}.png"))
        if im.mode != "RGBA" or im.getpixel((1, 1))[3] != 0 or im.getpixel((im.width - 2, im.height - 2))[3] != 0:
            errs.append(f"deck art '{k}' must be a PNG with a transparent background (no box on the slide)")
    # the cover and previews: nothing touches an edge; no big blank band
    F = D.files()
    for p in [F["cover"], *F["pv"]]:
        errs += edge_errors(p, os.path.basename(p))
    # outputs newer than gen.py
    gen_m = os.path.getmtime(os.path.join(HERE, "gen.py"))
    for p in [F["pdf"], F["deck"], F["deck_pdf"], F["zip"], F["preview"], F["cover"], *F["pv"], F["upload"], F["tpt"], os.path.join(HERE, "SOURCES.md")]:
        if os.path.getmtime(p) < gen_m:
            errs.append(f"{os.path.basename(p)} is older than gen.py: rebuild")
    return errs


def check_summary():
    return ("seconds per step = 15 / BPM (166.67 ms at 90), per beat = 60 / BPM and per loop = steps x 15 / BPM recomputed exactly (fractions), by an independent float method and by hand-typed expectations at five tempos; "
            "the cycle = LCM of the loop lengths 16, 12, 8, 16, 16 = 48 steps found by prime factors, by counting and by math.lcm (= 12 beats = 3 bars = 720 / BPM = 8 s at 90 BPM); repeats per layer 3, 4, 6, 3, 3; "
            "hits per loop 3, 7, 5, 4, 4 = 23 and per cycle 9, 28, 30, 12, 12 = 91, each loop also simulated step by step; layers per cycle step (0 on 5 steps, 1 on 13, 2 on 16, 3 on 10, 4 on 4) and the 14 steps with three or more; "
            "the ten pairs' meeting steps; the 4-against-3 ratio rows; the layer map (5 layers entering one cycle at a time over 8 cycles = 64 s, 30 layer-cycles); every drawing counted again (68 loop cells and 23 hits, 240 cycle cells and 91 hits, "
            "14 restarts, 48 counts, 36 ratio cells and 8 hits, layer table chips and dots); every 'Step N' agrees with the project sheet on pages, slides, notes and UPLOAD.md; page references are computed from the plan; class badges agree "
            "with the pacing page; every cultural fact K1-K8 and rhythm statement R1-R5 is printed whole with its sources and every source URL, on the culture page, in UPLOAD.md and in SOURCES.md; negations only around 'Kwanzaa music', "
            "'religion'; no source named on any other page or slide; every drawing renders alone on a transparent ground with no ink at its edges; hero art used whole inside its viewBox; footer gap and dark-box padding on pages and slides; "
            "edges of cover.png and previews clear; no audio, lyrics, notation, existing recordings, alcohol or student work; grades 9-12; tags and subjects are not headings; no 'what changed' page (ORIGINAL); outputs newer than gen.py.")


# ================================================================ SOURCES (every cultural and rhythm claim and its URL) and UPLOAD.md, written by gen.py so every number matches the build
SAID = {"S1": "Karenga, 1966, after the Watts rebellion; “This secular holiday takes place every year from December 26 to January 1”; symbols (mat, fruit and vegetables, corn, candle holder, black, red and green candles, unity cup); karamu on December 31.",
        "S2": "“a week of festivities honoring African American culture and heritage”; “Kwanzaa is not an African holiday, but it’s inspired by many African cultural practices”; December 26 through January 1; Karenga, 1966; "
              "kinara with one black, three red and three green candles; mkeka; karamu on December 31; “first fruits” in Swahili; the page gives the principles in English only.",
        "S3": "Dr. Maulana Karenga, 1966; 2026 dates: Saturday December 26, 2026 through Friday January 1, 2027; the name from the Swahili “matunda ya kwanza”, “first fruits”; the seven principles with Swahili names and descriptions; "
              "kinara, mishumaa saba (the seven candles), mkeka; karamu, an African feast on December 31. It does not say whether Kwanzaa is religious.",
        "S4": "Dr. Maulana Karenga is the founder; the Nguzo Saba with Swahili names and English meanings (Umoja Unity, Kujichagulia Self-Determination, Ujima Collective Work and Responsibility, Ujamaa Cooperative Economics, Nia Purpose, Kuumba Creativity, Imani Faith); "
              "the celebrations include feasts (karamu), music, dance, poetry and narratives; it is called “an ancient and living cultural tradition”. The page does not give 1966, the dates, the symbols or a statement on religion.",
        "S5": "Polyrhythm is “the simultaneous use of two or more rhythms that are not readily perceived as deriving from one another”; 3:2 and 4:3 are examples; cross-rhythm is described as central to West African and sub-Saharan traditions.",
        "S6": "Key patterns, also called bell patterns, timeline patterns or guide patterns; “the seven-stroke figure known in ethnomusicology as the standard pattern” is the most common in sub-Saharan Africa; typically played on bells or a high-pitched drumhead; "
              "the article also records that scholars debate how to analyze these patterns and notes a narrow base of sources.",
        "S7": "“a succession of two distinct phrases that works like a conversation in music”; the practice appears in many African cultures.",
        "S8": "The Logic Pro User Guide page returned only its table of contents: topics “Step Sequencer overview”, “Use Step Sequencer with Drum Machine Designer”, “Change the musical length of a pattern”, “Edit rows” and “Step Sequencer inspector”. No body text was readable."}
NOT_FETCHED = ["https://www.britannica.com/topic/Kwanzaa and https://www.britannica.com/biography/Maulana-Karenga (HTTP 403)",
               "https://nmaahc.si.edu/explore/stories/our-history-kwanzaa (Smithsonian National Museum of African American History and Culture, HTTP 403) and https://www.si.edu/spotlight/kwanzaa (HTTP 403)",
               "https://www.loc.gov/item/prn-22-137/ (Library of Congress, HTTP 403); a search of loc.gov returned only photographs and congress.gov resolutions, no explanatory page",
               "https://www.officialkwanzaawebsite.org/origins_OfKwanzaa.shtml and /aboutKwanzaa.shtml (HTTP 404); only the home page could be read",
               "https://en.wikipedia.org/wiki/Standard_pattern_(music) and /Bell_pattern_(music) (HTTP 404); the “African rhythm” article was used instead"]


def sources_text(heading):
    lines = [f"{heading}", "",
             f"Every cultural or rhythm claim in the kit, with the sources that state it. All sources were read live on {FETCHED}. Nothing about Kwanzaa or about any drumming tradition is stated from memory. "
             "The kit never calls a drum, a pattern or a rhythm “Kwanzaa music” (none of the sources does), describes Kwanzaa as an African American cultural celebration, and hedges every generalization about African and diasporic music.", "",
             "**Sources read**", ""]
    for sid, title, url in SOURCES:
        lines.append(f"- **{sid}** {title}: {url}")
        lines.append(f"  - What it said (as used): {SAID[sid]}")
    lines += ["", "**Kwanzaa claims** (printed on page " + str(pg("culture")) + " of the PDF, the optional principles page " + str(pg("nguzo")) + " and the deck notes)", ""]
    for i, t, s in CULTURE_FACTS:
        urls = ", ".join(next(u for sid, _, u in SOURCES if sid == x.strip()) for x in s.split(","))
        lines.append(f"- **{i}** {t} Sources: {s}. URLs: {urls}")
    lines += ["", "**Rhythm and Logic Pro statements**", ""]
    for i, t, s in RHYTHM_FACTS:
        urls = ", ".join(next(u for sid, _, u in SOURCES if sid == x.strip()) for x in s.split(","))
        lines.append(f"- **{i}** {t} Sources: {s}. URLs: {urls}")
    lines += ["", "**Could not be read (not used)**", "", "These pages could not be read from this machine, so nothing in the kit relies on them.", ""] + [f"- {x}" for x in NOT_FETCHED]
    lines += ["", "**Honest limits**", "",
              "- The Kwanzaa dates, year, creator, principles and symbols each rest on two or more of S1 to S4, as listed above. The principles are given in English as S4 lists them; S3 gives longer descriptions that the kit does not print.",
              "- “Secular” is National Geographic’s word (S1); the official website (S4) says “cultural tradition”. The kit uses both, attributed, and never calls Kwanzaa a religion or a substitute for one.",
              "- Rhythm statements come from general reference articles (S5 to S7), not from scholarship read directly. The kit calls them broad statements, says traditions differ by place and people, and uses polyrhythm, cross-rhythm, bell patterns and call and response as music-technology ideas only.",
              "- The five patterns (loops of 16, 12, 8, 16 and 16 steps) are original to this kit. The 7-hit bell loop is not claimed to be the standard pattern S6 describes, and no named recording, piece, artist or drum tradition is copied or named.",
              "- No Logic Pro menu path was read (S8 was a table of contents), so every Logic step is hedged with “if your version has it”, except File › Bounce › Project or Section (Command-B), the Mixer key command (X) and Compress in Finder, carried over from earlier kits.",
              "- Nothing in this kit is a claim about what any person or family does for Kwanzaa. The teacher page tells teachers not to ask."]
    return "\n".join(lines) + "\n"


def write_sources():
    body = sources_text(f"# SOURCES: Layered Drum Groove, original Logic Pro project (TpT 101)")
    with open(os.path.join(HERE, "SOURCES.md"), "w", encoding="utf8") as f:
        f.write(body)


def write_upload():
    np_, ns = len(PLAN), len(SLIDES)
    n_teacher = (PLAN.index("example2") + 1) - 1
    n_student = (PLAN.index("reflect") + 1) - (PLAN.index("timing") + 1) + 1
    assert 2 + n_teacher + n_student == np_, "page-count list must total the PDF"
    nt = len(LISTING_TITLE)
    desc = (f"{DESC_START} students build a layered groove in Logic Pro from five layers of hand drum, bell and shaker whose loops are 16, 12, 8, 16 and 16 steps long, "
            f"and use the least common multiple to find the cycle after which every loop starts together again: 48 steps, which is 8 seconds at 90 BPM. "
            f"They work out the timing with simple arithmetic, draw each loop on a step grid (use the Step Sequencer or Drum Machine Designer, if your version has them), count the hits each layer plays and the steps where layers land together, "
            f"split two layers into a call and an answer (call and response), choose a sound and a pan for each layer, and arrange 8 cycles, adding one layer at a time. "
            f"Math runs through every step: one 16th-note step at 90 BPM = 15 ÷ 90 = 0.1666… seconds = 166.67 ms, one beat = 60 ÷ 90 = 0.6666… seconds, one cycle of 48 steps = 720 ÷ BPM = 8 seconds, 8 cycles = 64 seconds; "
            f"a 4-against-3 page shows why gaps of 3 and 4 steps meet every 12; every table is computed in code. "
            f"This Layered Drum Groove takes {CLASSES} class periods (the pacing guide also shows two and four) and is an original Hudson Beat project; "
            f"the steps are written for Logic Pro, while the ideas (polyrhythm, loop lengths, the least common multiple, layering) carry over to GarageBand and other music software.\n\n"
            f"ABOUT THE OPTIONAL THEME. The project was written for late December and can be framed around Kwanzaa (created in 1966 and celebrated from December 26 to January 1), a cultural, secular celebration of African American culture and heritage. "
            f"A teacher page gives a short, respectful set of facts with a source for every one, and a page of sources and notes; a student page lists the seven principles (the Nguzo Saba) as an optional idea. Students do not need to celebrate Kwanzaa, "
            f"and another theme works just as well. The kit does not call any drum or rhythm Kwanzaa music, and the five patterns are original; rhythm ideas are described in general terms and hedged.\n\n"
            f"WHAT'S INCLUDED (ZIP: {np_}-page PDF = 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page, plus {ns}-slide intro deck as .pptx and PDF)\n"
            f"• Teacher pages: how to use, project overview, culture notes and sources, setup, a {CLASSES}-class pacing guide with the deck slides for each class, "
            f"two pages of teacher notes (struggles, variations, resources, grading), a Logic quick reference and a two-page worked example (an invented groove at 90 BPM: "
            f"5 layers and their jobs, 91 hits in a cycle, the steps where layers coincide, the cycle at three tempos and an 8-cycle layer map = 64 seconds) ({n_teacher} pages)\n"
            f"• Student pages: a timing page (milliseconds per step and per beat and seconds per loop and per cycle at five tempos, and the way back from seconds to steps), a 4-against-3 ratio page, a least common multiple page (prime factors, multiples, how often each loop plays, when each pair of layers meets again), "
            f"the five loop grids with hit counts and a blank grid, a 48-step cycle map with a count of layers on every step and a call-and-answer plan, a layer table with sounds and pans, a layer map, a mix checklist, an optional page on the seven principles, "
            f"the 3-page project sheet (overview, goals, vocabulary, requirements, steps, tips, submission checklist), "
            f"the /{RUBRIC_TOTAL} rubric, a vocabulary page (polyrhythm, cross-rhythm, loop length, cycle, least common multiple, call and response, bell pattern, pan), a feedback planner and a reflection page ({n_student} pages)\n"
            f"• Teacher-presented intro deck, {ns} slides with speaker notes on every slide: a think-and-share hook, what the project is, the optional theme, polyrhythm, 4 against 3, the timing math, the least common multiple, the five loops, the 48-step cycle, "
            f"call and response, setting up the loops in Logic, the layer table, the layer map, the mix, what to turn in and the rubric\n\n"
            f"THE THREE CLASS PERIODS\n"
            f"• Class 1: hook; polyrhythm and 4 against 3; the timing math and a tempo of 90 BPM; the least common multiple; build the five loops\n"
            f"• Class 2: map the 48-step cycle, find where layers land together, write the call and the answer; set up the sounds in Logic Pro\n"
            f"• Class 3: arrange 8 cycles, mix, bounce, present and reflect\n\n"
            f"WHAT STUDENTS LEARN\n"
            f"• Timing math: seconds per step = 15 ÷ BPM; a loop of n steps lasts n × 15 ÷ BPM seconds; the cycle = 720 ÷ BPM seconds; the way back from seconds to steps\n"
            f"• Number sense: prime factors, multiples and the least common multiple; how often each loop plays and how many hits a layer plays in a cycle\n"
            f"• Rhythm: loops of different lengths on a step grid, polyrhythm and cross-rhythm, a bell pattern, call and response, and the steps where layers land together\n"
            f"• Mixing: a sound and a pan for each layer, headroom, and layers that enter one at a time\n\n"
            f"GOOD TO KNOW\n"
            f"• There is no audio in this resource, no lyrics, no notation and no student work. Students make every sound themselves from the sounds in Logic Pro or ones they record\n"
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
    sources = sources_text("## 9. SOURCES (every cultural and rhythm claim and its URL)")
    md = f"""# UPLOAD: Layered Drum Groove, original Logic Pro project (TpT 101)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`. This file is written by `gen.py`; edit the text there. The same SOURCES section is also written to `SOURCES.md`.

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
({nt} characters; the limit is 80.) The title leaves out Kwanzaa, holiday, winter and December words because TpT's Seasonal Titles notice blocks holiday-named titles (see 027); the plain search phrases are "Layered Drum Groove", "Polyrhythm" and "Step Sequencer". "Logic Pro" is in the first 30 characters as a compatibility word.

## 2. Description

```
{desc}
```

## 3. Grades

9th, 10th, 11th, 12th (`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade` in tpt.json), as tpt/METADATA-GUIDE.md prescribes for every music-production item.

## 4. Subjects and tags

- Subjects in tpt.json: {"; ".join(SUBJECTS)} (all are in `tpt/SUBJECT-OPTIONS.json` and none is a heading)
- Tags in tpt.json: {", ".join(TAGS)} (five exact entries of `tpt/TAG-OPTIONS.json`, checked with `tools/tpt-validate.py`; the limit is 6). "Holiday" and "Student Practice" are headings and are not used; "Christmas-Chanukah-Kwanzaa" and "Winter" are real entries. The kit's Kwanzaa framing is optional and secular, so the tag is accurate and the title stays plain.
- Formats: PDF (add PowerPoint or ZIP if TpT offers it)
- Answer key: left out of tpt.json (there is none; the worked example is a model)

## 5. Resource type

- Projects
- Unit Plans
- PowerPoint Presentations

## 6. Standards (optional)

National Core Arts Standards, Music (Music Technology, high school): MU:Cr1.1, MU:Cr2.1, MU:Pr6.1, MU:Re7.2. Tag only if it matches how the teacher uses it.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. The price the queue set, at the low end of the $8-12 holiday Logic kit range, for a kit with {np_} pages + {ns} slides, a timing page, a ratio page, an LCM page, five loop grids with a blank grid, a 48-step cycle map, a layer table, a layer map, a mix checklist, culture notes with sources and a two-page worked example, listed for late December.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the {CLASSES}-class pacing guide, the loop grids, the cycle map and the layer map. "Number of pages or slides" is {np_ + ns} ({np_} pages + {ns} slides).

{sources}
## 10. Before you click publish

- [ ] **Needs QA approval first.** This is a new kit (not yet on TpT); the Manager releases it only after a QA `**Verdict: APPROVED**`, and QA checks every claim in the SOURCES section against its URL. Season rule: Kwanzaa starts December 26, 2026, so list it in the 2-8 week window before that.
- [ ] Cover and previews show "HUDSON BEAT" in type; PDF footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] No school name, logo, student names or work, audio, video, lyrics, recording name or Logic session anywhere (`gen.py --check` scans every output and every file in this folder).
- [ ] **Respectful and secular.** Kwanzaa appears only as an optional theme on the teacher's culture page, the optional principles page, one deck slide and the description; students do not need to celebrate it; no person is shown in the art; the kit never calls any drum or rhythm "Kwanzaa music". `gen.py --check` prints every cultural fact whole with its sources and fails on stereotype and alcohol words.
- [ ] **Timing numbers (all recomputed in `gen.py --check`, exactly with fractions, with an independent float method and against hand-typed expectations).** Seconds per step = 15 / BPM; per beat = 60 / BPM; a loop of n steps = n x 15 / BPM; the cycle (48 steps) = 720 / BPM; 8 cycles = 5760 / BPM. At 90 BPM: 166.666… ms (printed 166.67) per step, 666.67 ms per beat, 2.667 s for 16 steps, 2 s for 12 steps, 1.333 s for 8 steps, 8 s per cycle, 64 s for 8 cycles. At 80, 100, 110 and 120 BPM the cycle lasts 9, 7.2, 6.545 and 6 s. Cycle grid step 23 at 90 BPM = 22 x 15 / 90 = 3.667 s. Rounding: milliseconds to 2 decimals, seconds to 3, half up.
- [ ] **Loop and cycle numbers (recomputed from the data, by simulation and from the drawings).** Loops 16, 12, 8, 16, 16 steps; LCM = 48 by prime factors (2x2x2x2x3), by counting and by math.lcm = 12 beats = 3 bars; plays per cycle 3, 4, 6, 3, 3; hits per loop 3, 7, 5, 4, 4 = 23; hits per cycle 9, 28, 30, 12, 12 = 91; layers on a cycle step: 0 on 5 steps, 1 on 13, 2 on 16, 3 on 10, 4 on 4 (48 steps, 91 hits); 14 steps with three or more layers; pairs that meet again after 48 steps (low drum and bell, bell and call, bell and answer), after 24 (bell and shaker) and after 16 (the other six pairs); 4 against 3 in 12 steps: hits on 1, 4, 7, 10 and 1, 5, 9. Layer map: 8 cycles, entrances at 0, 8, 16, 24 and 32 s, layers per cycle 1, 2, 3, 4, 5, 5, 5, 5 = 30. Drawings: loop grids 68 cells and 23 hits; cycle map 240 cells, 91 hits, 14 loop restarts; ratio drawing 36 cells and 8 hits; layer table 5 rows, 15 dots.
- [ ] **Original project.** Built with `ORIGINAL = True` in `tpt/_dmp2_common/dmp2.py` (like 031 to 098): no "what changed" page and the new disclosure line. The reflection page is the shared Reflection element, scored in the rubric's "Plan & Reflection" row. `dmp2.py` is unchanged; the deck's three-classes badge and the terms-page thank-you note are applied inside `gen.py`.
- [ ] **Logic Pro names to confirm on a Mac with a current Logic.** Drum Machine Designer (hedged), the Step Sequencer and how it sets pattern length and per-row length (hedged), Quick Sampler (hedged), the region Loop option (hedged), the Piano Roll's 16th-note grid, the Marker track (hedged), the Mixer (X), Bounce (Command-B) and Compress in Finder.
- [ ] **Open questions for the owner:** (1) **Sources.** The Britannica, Smithsonian NMAAHC and Library of Congress pages the brief suggested all returned HTTP 403 from this machine, so the Kwanzaa facts rest on National Geographic, National Geographic Kids, HISTORY and the official Kwanzaa website; QA or a Mac with a browser may want to confirm K1 to K8 against Britannica or NMAAHC. (2) **Rhythm sources.** Wikipedia (Polyrhythm, African rhythm, Call and response) is the only rhythm source that could be read; its statements are hedged and used only as general descriptions. (3) **Step Sequencer details.** Apple's pages returned only a table of contents, so row length control and pattern length are hedged; say if you want a Mac check before release. (4) **Title.** No Kwanzaa, holiday or winter word, per the seasonal-title rule; the queue's wording is in the description and tags. (5) **Price.** $8.00, as queued. (6) **Art.** The pre-made hero (a kinara, a hand drum, a laptop with a pad grid and headphones, no people) is used whole; the kinara is the only symbol. (7) **Classes.** Three periods; Class 2 holds the cycle and the sounds, so the pacing page shows how to use two or four.
"""
    with open(os.path.join(HERE, "UPLOAD.md"), "w", encoding="utf8") as f:
        f.write(md)
    write_sources()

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
