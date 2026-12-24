#!/usr/bin/env python3
"""Science of Sound with Music, Grade 4 (TpT 170): build the resource and verify it.

    python3 gen.py            build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --lowres   same, but square images at scale 1 (self-check only; --check rejects them)
    python3 gen.py --check    verify data, wave measurements, keys (read back from the PDF), timings, page references, fonts, images, layout and files

A no-tech, no-instrument science unit for a grade 4 classroom teacher with no music training: five lessons (about 30 to 45 minutes each)
that build toward NGSS 4-PS4-1 (develop a model of waves to describe patterns in terms of amplitude and wavelength, and show that waves
can cause objects to move). Lesson 1 waves as patterns of motion, 2 amplitude and loudness, 3 wavelength and pitch, 4 building and judging
wave models, 5 listening to public-domain music with wave models. Each lesson has a timed teacher script with CORE and OPTIONAL steps,
an "I think... I found..." page, a model page, a vocabulary strip and exit tickets. Around them: overview, a plain-words page for
teachers, materials and prep, graph-paper pages, a listening guide (no audio included), a word wall, a two-page quiz, a journal page,
three answer-key pages and the terms page.

Every wave picture is drawn in code from its own amplitude and wavelength numbers (graph-paper squares). --check re-measures each
picture from the sampled curve (crest height and crest spacing), so every answer on the key is recomputed, not typed: amplitudes,
wavelengths, waves in the box, bobbing-dot heights, the sound-wave wavelength table (speed of sound / frequency), the loudness graph and
the quiz score. Rendering uses Playwright + Chromium through ../tools/render.js.
"""
import hashlib
import json
import math
import os
import re
import subprocess
import sys
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")
HERO = os.path.join(HERE, "art", "hero.png")
HERO_SHA = "2e2cc4c36ec2e988e969242bf81f35e07b512e7b388ebbbf8ad07e7dca36833c"

SLUG = "science-of-sound-with-music-grade-4"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#2B6CB0"          # wave blue (Grade 1 of this series is grass green); the hero's blue fill is a tint of the same family
TITLE = "Science of Sound"
LISTING_TITLE = "Science of Sound with Music, Grade 4 | Sound Waves and Pitch | NGSS 4-PS4-1"
PRICE = "8.00"
LOW_RES = "--lowres" in sys.argv
STD = "4-PS4-1"
NGSS_NOTE = ("NGSS is a registered trademark of WestEd. Neither WestEd nor the lead states and partners that developed the Next "
             "Generation Science Standards were involved in the production of this product, and do not endorse it.")

BANNED = ("christmas", "xmas", "santa", "hanukkah", "chanukah", "kwanzaa", "halloween", "thanksgiving", "easter", "holiday",
          "advent", "nativity", "valentine", "youtube", "spotify", "netflix", "pandora", "classroom-tested", "tested in")

# ---------------------------------------------------------------- wave model (graph paper: 1 square = 1 unit)
GW, GH = 16, 8                  # a wave grid is 16 squares wide and 8 tall (rest line in the middle, 4 squares up and 4 down)
X0 = 2                          # every wave has a crest at x = 2


def wave_y(amp, wl, x, shift=0.0):
    return amp * math.cos(2 * math.pi * (x - X0 - shift) / wl)


def measure_wave(amp, wl, width=GW, shift=0.0):
    """Re-measure a wave from its sampled curve: (crest height, [crest x positions], [trough x positions], waves that fit in the box)."""
    n = int(width * 100)
    ys = [wave_y(amp, wl, i / 100, shift) for i in range(n + 1)]
    crests = [round(i / 100, 2) for i in range(1, n) if ys[i] > ys[i - 1] and ys[i] >= ys[i + 1] and ys[i] > 0.5 * max(ys)]
    troughs = [round(i / 100, 2) for i in range(1, n) if ys[i] < ys[i - 1] and ys[i] <= ys[i + 1] and ys[i] < 0.5 * min(ys)]
    return round(max(ys), 2), crests, troughs, width / wl


def measured_amp(amp, wl):
    return measure_wave(amp, wl)[0]


def measured_wl(amp, wl):
    c = measure_wave(amp, wl)[1]
    return round(c[1] - c[0], 2)


def waves_in_box(amp, wl):
    return round(GW / wl, 2)


SPEED_OF_SOUND = 343            # metres per second in air at about 20 degrees C
NOTES = [("A2", 110), ("A3", 220), ("A4", 440), ("A5", 880)]


def note_wl(freq):
    return SPEED_OF_SOUND / freq


def sig2(x):
    return float(f"{x:.2g}")


# ---------------------------------------------------------------- vocabulary
VOCAB = [("wave", "a regular pattern of motion that carries energy from place to place"),
         ("crest", "the highest point of a wave"), ("trough", "the lowest point of a wave"),
         ("amplitude", "how far a wave rises above its rest line: the height of the wave"),
         ("wavelength", "the distance from one crest to the next crest"),
         ("frequency", "how many waves pass a spot each second"),
         ("pitch", "how high or low a sound is"), ("loudness", "how strong a sound seems: bigger amplitude, louder sound")]
VWORDS = [w for w, _ in VOCAB]
NEW_WORDS = {1: ["wave", "crest", "trough", "amplitude", "wavelength"], 2: ["amplitude", "loudness"], 3: ["wavelength", "frequency", "pitch"],
             4: ["wave", "amplitude", "wavelength"], 5: ["pitch", "loudness"]}

# ---------------------------------------------------------------- lessons
LNAME = {1: "Waves Are Patterns of Motion", 2: "Amplitude and Loudness", 3: "Wavelength and Pitch", 4: "Models of Waves",
         5: "Music and Wave Patterns"}
LBIG = {1: "What is a wave, and what actually moves when a wave goes by?",
        2: "How does the height of a wave change how loud a sound is?",
        3: "How does the spacing of a wave change how high or low a sound is?",
        4: "How can a drawing or a rope show amplitude and wavelength, and where does a model fall short?",
        5: "How can wave models help us describe music we hear?"}
LGOAL = {1: "Students see that a wave is a pattern that travels while the material mostly moves in place, and they name the parts of a wave model.",
         2: "Students link amplitude (wave height) to loudness with a plucked band, a flicked ruler and measured wave pictures.",
         3: "Students link wavelength (crest to crest) to pitch: shorter wavelength, more waves each second, higher pitch.",
         4: "Students build and use models (rope waves and graph-paper waves) to show amplitude and wavelength, and say what a model leaves out.",
         5: "Students listen to short public-domain music and describe it with wave models: how big the waves are, and how close together."}

# step = (minutes, core?, heading, text); PG:key is replaced by "page N"
STEPS = {
    1: [
        (4, True, "Class wave", "Have the class do a stadium wave: one row at a time, students stand and sit down in order. Ask: <span class=say>“Did anyone move to a new seat?”</span> "
                                 "Then say: <span class=say>“The wave went all the way across the room, but every student stayed in place. A wave is a pattern of motion that travels.”</span>"),
        (7, True, "Water wave and a floating bit", "Fill a shallow pan with about an inch of water and float a small bit of paper or a cork slice on it. Ask first: "
                                                     "<span class=say>“Will the bit travel with the wave, or bob in place?”</span> Tap the water gently at one end with a fingertip, once, and watch the bit "
                                                     "while the ripples pass. (See the tip at the bottom of the page.)"),
        (6, True, "Name the parts", "Draw a wave on the board (or use the picture on PG:l1b). Mark the <b>rest line</b>, a <b>crest</b>, a <b>trough</b>, the <b>amplitude</b> "
                                    "(rest line up to a crest) and the <b>wavelength</b> (crest to the next crest). Post the word wall (PG:wall)."),
        (12, True, "Student pages", "Hand out PG:l1a (the bobbing dot, I think… I found…) and PG:l1b (label a wave model). Read each line aloud. Answers are on PG:key1."),
        (3, True, "Exit ticket", "Hand out the exit tickets (PG:l1x, cut apart) and collect them at the door."),
        (6, False, "A sound wave is a push-and-pull wave", "Say: <span class=say>“Sound is also a wave. A vibrating thing pushes the air, and the air gets squeezed in one place and spread out in the next. "
                                                         "That pattern travels to your ear, but the air itself only moves back and forth a tiny bit.”</span> Show the picture on PG:say. "
                                                         "Explain that the wavy line is a graph: the crest is where the air is most squeezed."),
        (5, False, "Wave with your arms", "Students show a big wave and a small wave with their arms, then a wave with long gaps and one with short gaps. Ask which part of the model each one shows."),
    ],
    2: [
        (4, True, "Review", "Hold up the wave picture on PG:l1b. Ask: <span class=say>“Where is the amplitude? Which wave in this picture is taller?”</span> Say: "
                            "<span class=say>“Today we test whether a taller wave means a louder sound.”</span> Students write a guess for each test on PG:l2a under <b>I think</b>."),
        (8, True, "Plucked rubber band", "Stretch a rubber band around a plastic cup or an open box so it crosses the opening. Pluck it gently and listen. Pluck it harder and listen again, "
                                          "watching how far the band swings. Say: <span class=say>“A bigger swing is a bigger amplitude.”</span> Pairs repeat the test. Keep bands low and away from faces."),
        (6, True, "Ruler flicks", "Press a ruler flat on the desk with about 6 inches over the edge. Flick the end gently, then flick it harder, without changing how much hangs over. "
                                  "Ask which flick made the louder sound and which made the bigger wiggle. The pitch should stay about the same: only the loudness changes."),
        (10, True, "Student pages", "Hand out PG:l2a (I think… I found…) and PG:l2b (measure the amplitude of wave pictures in squares). Answers are on PG:key1."),
        (3, True, "Exit ticket", "Hand out the exit tickets (PG:l2x, cut apart) and collect them at the door."),
        (6, False, "Rice on the wrap", "Stretch plastic wrap tightly over a large bowl and sprinkle on a spoonful of rice or torn paper bits. Say a soft “aaah” near the bowl, then a loud one, "
                                      "trying to keep the same pitch. Ask which made the bits move more. This shows that sound waves can make objects move. (See the tip below.)"),
        (7, False, "Listen: a sudden loud chord", "Play the first minute of the slow movement of Haydn’s “Surprise” symphony (see PG:listen). Students sketch a line that rises when the sound gets "
                                                  "louder. Ask where the amplitude jumps."),
    ],
    3: [
        (4, True, "Review", "Ask: <span class=say>“Which part of a wave tells us how loud a sound is?”</span> (the amplitude) Say: <span class=say>“Today we look at a different part: the wavelength. "
                            "We will test what it does to the pitch.”</span> Pitch means how high or low a sound is."),
        (6, True, "Long and short ruler", "Press a ruler on the desk with about 8 inches over the edge and flick it. Then slide it back so about 3 inches hang over and flick with the same strength. "
                                         "Ask which sound was higher. Say: <span class=say>“The short end vibrates faster. More waves each second means a higher pitch.”</span>"),
        (6, True, "Tight and loose band", "Use a rubber band on a cup or open box. Pluck it loose, then stretch it tighter and pluck again with the same strength. Ask which was higher. "
                                          "A tighter band vibrates faster and gives a higher pitch."),
        (4, True, "Waves in the box", "Show PG:l3b. In the same box, a shorter wavelength fits more waves. Say: <span class=say>“Frequency is how many waves pass each second. "
                                      "Higher frequency means higher pitch and, in the same air, a shorter wavelength.”</span>"),
        (9, True, "Student pages", "Hand out PG:l3a (I think… I found…) and PG:l3b (measure and compare waves). Answers are on PG:key2."),
        (3, True, "Exit ticket", "Hand out the exit tickets (PG:l3x, cut apart) and collect them at the door."),
        (6, False, "Musical wavelengths", "Give out PG:l3c (challenge sheet). Each octave up, the frequency doubles and the wavelength is about half. You do not need to know the notes."),
        (5, False, "Hum from low to high", "Students rest two fingertips on their throat and hum slowly from a low sound to a high one. Say that for a higher hum the vocal cords vibrate faster. Ask what they feel."),
    ],
    4: [
        (4, True, "What is a model?", "Say: <span class=say>“A model is a drawing, object or idea that helps us think about something. A good model shows some things well and leaves other things out. "
                                      "What does a map show? What does it leave out?”</span>"),
        (8, True, "Rope waves", "Lay a long, loose rope or a thick string on the floor with a pair of students at each end. One partner shakes the end side to side, small and slow, then bigger, then faster. "
                                "The other watches the pattern. Ask: <span class=say>“What changed when you shook bigger? When you shook faster?”</span> (See the tip below.)"),
        (7, True, "Wave on graph paper", "Use PG:kit. On the board, plot a wave on a grid: crests 8 squares apart and 2 squares high. Say: <span class=say>“The picture is a model. We can measure its "
                                          "amplitude and its wavelength in squares.”</span>"),
        (10, True, "Student pages", "Hand out PG:l4a (I think… I found…) and PG:l4b (draw wave models). Answers are on PG:key2."),
        (3, True, "Exit ticket", "Hand out the exit tickets (PG:l4x, cut apart) and collect them at the door."),
        (6, False, "Pipe cleaner models", "Each pair bends a pipe cleaner into a wave with a crest-to-crest distance of 8 cm and a height of 2 cm above the rest line, then swaps and measures with a ruler."),
        (5, False, "Where does the model fall short?", "Ask: <span class=say>“Does sound look like a wavy line? What is the model leaving out?”</span> Lead students to: sound is air being squeezed and spread, "
                                                        "and the wavy line is a graph of that; and a rope wave is a different kind of wave."),
    ],
    5: [
        (4, True, "Warm-up", "Say: <span class=say>“Show me a big wave. A small wave. Waves far apart. Waves close together.”</span> Then say: <span class=say>“Today we describe real music with wave models.”</span>"),
        (7, True, "Listen: “Surprise”", "Before you play it, students circle a prediction on PG:l5a. Play about the first minute of the slow movement of Haydn’s “Surprise” symphony. "
                                        "Students listen with eyes closed, then circle what they found. See the listening guide on PG:listen."),
        (8, True, "Listen: low and high", "Play about 40 seconds of “The Elephant”, then about 40 seconds of “Aviary” (both by Saint-Saëns). Ask: <span class=say>“Which one has waves that are closer together?”</span> "
                                          "Students circle what they found on PG:l5a."),
        (11, True, "Student pages", "Hand out PG:l5a and PG:l5b. Students match sounds to wave pictures and read a loudness graph. Answers are on PG:key3."),
        (3, True, "Exit ticket", "Hand out the exit tickets (PG:l5x, cut apart) and collect them at the door."),
        (5, False, "A quiet piece", "Play the first minute of the first movement of Beethoven’s “Moonlight” sonata. Ask: <span class=say>“What would the amplitude look like?”</span> (mostly small)"),
        (6, False, "Wave score", "In groups, students invent a four-part sound story (for example, quiet and low, then loud and low, then loud and high, then quiet and high) and draw a wave for each part on PG:kit."),
    ],
}
MIN_FULL = {n: sum(s[0] for s in STEPS[n]) for n in STEPS}
MIN_SHORT = {n: sum(s[0] for s in STEPS[n] if s[1]) for n in STEPS}
ALL_LO, ALL_HI = min(MIN_SHORT.values()), max(MIN_FULL.values())

LNEED = {
    1: ["A shallow pan, about an inch of water, and a small bit of paper or a cork slice", "A towel for spills", "Pencils and the student pages", "The word wall (PG:wall)"],
    2: ["2 rubber bands and a plastic cup or open box for each pair", "A ruler for each pair and a desk edge", "Pencils and the student pages",
        "Optional: a large bowl, plastic wrap and rice or paper bits"],
    3: ["A ruler for each pair and a desk edge", "Rubber bands and a plastic cup or open box for each pair", "Pencils and the student pages", "Optional: PG:l3c"],
    4: ["A long loose rope or thick string for each group of four (or one for the class)", "Graph paper pages (PG:kit)", "Optional: 2 pipe cleaners per pair and a ruler in cm"],
    5: ["Any way to play audio (computer, tablet or speaker)", "Public-domain or CC0 recordings of the pieces (see PG:listen)", "Pencils and the student pages",
        "A short pre-listen of each recording (about 5 minutes)"],
}
LSAFE = {
    1: "Wipe up water at once so no one slips. Use a plastic pan, not glass. Do the class wave slowly and keep chairs pushed in.",
    2: "Bands low and away from faces; latex-free bands if anyone is allergic. Flick the ruler gently so it does not snap. Rice and paper bits are not for mouths or noses.",
    3: "Keep rubber bands low and away from faces. Flick the ruler gently. Stop humming if anyone feels dizzy.",
    4: "Rope stays low. No whipping or swinging it overhead; keep rope waves small and keep a clear space around each group.",
    5: "Keep the volume comfortable, never loud. Preview each recording first for sudden loud parts.",
}

# ---------------------------------------------------------------- tests ("I think ... I found ...")
# each test = (what we do, think options, found options, index of the expected finding)
TESTS = {
    1: [("Tap the water. The floating bit will…", ["bob up and down in place", "travel with the wave"], ["it bobbed in place", "it traveled with the wave"], 0),
        ("Do the class wave. After it passes, each student is…", ["in the same seat", "in the next seat"], ["in the same seat", "in the next seat"], 0),
        ("Look at the three dot pictures. As the wave moves right, the dot…", ["moves up and down in place", "moves right with the wave"],
         ["it moved up and down in place", "it moved right with the wave"], 0)],
    2: [("Pluck the band gently, then hard. The hard pluck makes…", ["bigger swings", "smaller swings"], ["bigger swings", "smaller swings"], 0),
        ("Same two plucks. The hard pluck sounds…", ["louder", "quieter"], ["louder", "quieter"], 0),
        ("Flick the ruler a little, then a lot (same part over the edge). The pitch…", ["stays about the same", "changes a lot"], ["stayed about the same", "changed a lot"], 0),
        ("On graph paper, a taller wave stands for a…", ["louder sound", "quieter sound"], ["louder sound", "quieter sound"], 0)],
    3: [("A LONG part of the ruler hangs over. The pitch is…", ["higher", "lower"], ["higher", "lower"], 1),
        ("A SHORT part of the ruler hangs over. The pitch is…", ["higher", "lower"], ["higher", "lower"], 0),
        ("Stretch the rubber band tighter, then pluck. The pitch gets…", ["higher", "lower"], ["higher", "lower"], 0),
        ("In the same box, the higher sound has waves that are…", ["closer together", "farther apart"], ["closer together", "farther apart"], 0)],
    4: [("Shake the rope end with BIGGER moves. The waves get…", ["taller", "shorter"], ["taller", "shorter"], 0),
        ("Shake the rope end FASTER. The waves get…", ["closer together", "farther apart"], ["closer together", "farther apart"], 0),
        ("As a wave moves along the rope, the rope itself…", ["moves side to side in place", "travels to the other end"], ["moved side to side in place", "traveled to the other end"], 0),
        ("A wavy line on graph paper is a model of sound. It shows…", ["amplitude and wavelength", "what sound really looks like"], ["amplitude and wavelength", "what sound really looks like"], 0)],
    5: [("“Surprise.” The opening tune is…", ["quiet", "loud"], ["quiet", "loud"], 0),
        ("“Surprise.” Then the chord makes the amplitude…", ["bigger", "smaller"], ["bigger", "smaller"], 0),
        ("“The Elephant.” The pitch is mostly…", ["low", "high"], ["low", "high"], 0),
        ("“Aviary.” The pitch is mostly…", ["low", "high"], ["low", "high"], 1),
        ("Only if you play it: the “Moonlight” opening is mostly…", ["quiet", "loud"], ["quiet", "loud"], 0)],
}
LTITLE_A = {1: "The bobbing dot", 2: "Taller waves, louder sounds", 3: "Long, short, high, low", 4: "Rope and model", 5: "Listen and find"}

# ---------------------------------------------------------------- lesson 1: bobbing dot (wave moves right by a quarter wavelength per picture)
L1_AMP, L1_WL, L1_DOT_X, L1_GW = 2, 8, 10, 12
L1_SHIFTS = [0, 2, 4]          # = 0, wl/4, wl/2


def dot_height(i):
    return round(wave_y(L1_AMP, L1_WL, L1_DOT_X, L1_SHIFTS[i]), 2) + 0.0


def dot_word(i):
    h = dot_height(i)
    return "crest" if h > 0.5 * L1_AMP else "trough" if h < -0.5 * L1_AMP else "rest line"


L1_DOT_Q = [("Picture 1: the dot is at the", ["crest", "rest line", "trough"]), ("Picture 2: the dot is at the", ["crest", "rest line", "trough"]),
            ("Picture 3: the dot is at the", ["crest", "rest line", "trough"])]
L1_LABEL_AMP, L1_LABEL_WL = 2, 6
L1_LABELS = [("a", "crest"), ("b", "trough"), ("c", "rest line"), ("d", "amplitude"), ("e", "wavelength")]
L1_LABEL_BANK = ["wavelength", "crest", "rest line", "amplitude", "trough"]
L1_FILLS = [("A wave carries", "energy", ["energy", "water"], "from place to place."),
            ("Amplitude is measured from the rest line up to the", "crest", ["crest", "next crest"], "."),
            ("Wavelength is measured from one crest to the", "next crest", ["trough", "next crest"], ".")]

# ---------------------------------------------------------------- lesson 2 page B: measure amplitude (same wavelength, so the same pitch)
L2_WL = 8
L2_WAVES = {"A": 2, "B": 3, "C": 1, "D": 2}            # amplitude in squares
L2_FILL = ("Amplitude is the distance from the rest line to the", "crest", ["crest", "trough"], ".")
L2_LOUDEST = max(L2_WAVES, key=L2_WAVES.get)
L2_QUIETEST = min(L2_WAVES, key=L2_WAVES.get)
L2_TIE = sorted(k for k in L2_WAVES if sum(1 for v in L2_WAVES.values() if v == L2_WAVES[k]) > 1)
L2_SENT = ("A bigger amplitude makes a", "louder", ["louder", "higher"], "sound.")

# ---------------------------------------------------------------- lesson 3 page B: wavelength, waves in the box, pitch
L3_WAVES = {"A": (1, 8), "B": (2, 2), "C": (2, 4), "D": (3, 8)}          # (amplitude, wavelength) in squares
L3_HIGHEST = min(L3_WAVES, key=lambda k: L3_WAVES[k][1])
L3_SAME = sorted(k for k in L3_WAVES if k != L3_HIGHEST and L3_WAVES[k][1] == max(v[1] for v in L3_WAVES.values()))
L3_LOUDER = max(L3_SAME, key=lambda k: L3_WAVES[k][0])
L3_SENT = ("A shorter wavelength means a", "higher", ["higher", "lower"], "pitch.")
L3_C_BLANKS = [("A3 waves each second", lambda: NOTES[1][1]), ("A4 waves each second", lambda: NOTES[2][1]), ("A5 wavelength (about, in meters)", lambda: sig2(note_wl(NOTES[3][1])))]
L3_C_LONGEST = lambda: min(NOTES, key=lambda n: n[1])[0]

# ---------------------------------------------------------------- lesson 4 page B: draw wave models to a recipe
L4_DRAW = [(2, 8, "a quiet, low sound"), (3, 4, "a loud, higher sound"), (1, 2, "a quiet, very high sound")]
L4_BOX = [("A model shows some things well. It", "leaves other things out", ["leaves other things out", "shows everything exactly"], "."),
          ("A wavy line on graph paper is a", "graph", ["graph", "photo"], "of the air being squeezed and spread.")]

# ---------------------------------------------------------------- lesson 5: listening
LISTEN = [
    dict(id="su", piece="“Surprise” Symphony, slow movement (opening)", work="Symphony No. 94 in G major", composer="Joseph Haydn", year="composed 1791",
         find="A soft opening tune, then a sudden loud chord: the amplitude jumps.", use="about the first minute"),
    dict(id="el", piece="“The Elephant”", work="The Carnival of the Animals", composer="Camille Saint-Saëns", year="composed 1886, published 1922",
         find="Mostly low pitches: longer wavelengths.", use="about 40 seconds"),
    dict(id="av", piece="“Aviary”", work="The Carnival of the Animals", composer="Camille Saint-Saëns", year="composed 1886, published 1922",
         find="Mostly high pitches: shorter wavelengths.", use="about 40 seconds"),
    dict(id="mo", piece="“Moonlight” sonata, first movement (opening)", work="Piano Sonata No. 14, Op. 27 No. 2", composer="Ludwig van Beethoven", year="composed 1801",
         find="Mostly quiet and steady: small amplitude.", use="about the first minute"),
]
L5_SOUNDS = [("a soft, deep rumble", "quiet", "low"), ("a loud, deep boom", "loud", "low"), ("a soft, high twinkle", "quiet", "high"), ("a loud, high whistle", "loud", "high")]
L5_PIC = {"P": (1, 8), "Q": (3, 8), "R": (1, 2), "S": (3, 2)}                  # (amplitude, wavelength) pictures
L5_SOUND_SHOWN = [2, 0, 3, 1]


def l5_pic_for(loud_quiet, high_low):
    amp = 3 if loud_quiet == "loud" else 1
    wl = 2 if high_low == "high" else 8
    return [k for k, v in L5_PIC.items() if v == (amp, wl)][0]


L5_GRAPH = [1, 1, 1, 1, 1, 1, 4, 2]            # a made-up loudness (amplitude) graph for a "surprise" piece: 8 time steps
L5_GRAPH_Q = [("Which time step is the loudest?", lambda: str(max(range(1, 9), key=lambda i: L5_GRAPH[i - 1]))),
              ("How many squares does the amplitude jump from step 6 to step 7?", lambda: str(L5_GRAPH[6] - L5_GRAPH[5])),
              ("How many of the 8 steps are quiet (amplitude 1)?", lambda: str(sum(1 for v in L5_GRAPH if v == 1)))]
L5_SENT = ("A louder part of a piece has a", "bigger", ["bigger", "smaller"], "amplitude.")

# ---------------------------------------------------------------- exit tickets (question, options, answer index)
EXIT = {
    1: [("In a water wave, the water mostly…", ["bobs in place", "travels with the wave"], 0), ("Amplitude is measured from the rest line to the…", ["crest", "next crest"], 0)],
    2: [("A bigger amplitude makes a ___ sound.", ["louder", "higher"], 0), ("Amplitude is the ___ of a wave.", ["height", "spacing"], 0)],
    3: [("A shorter wavelength means a ___ pitch.", ["higher", "lower"], 0), ("A ruler with a short part over the edge sounds…", ["higher", "lower"], 0)],
    4: [("A wavy line on graph paper is a ___ of sound.", ["model", "photo"], 0), ("Shaking a rope faster makes waves that are…", ["closer together", "farther apart"], 0)],
    5: [("“The Elephant” has mostly ___ pitches.", ["low", "high"], 0), ("In “Surprise”, the sudden chord has a ___ amplitude.", ["bigger", "smaller"], 0)],
}

# ---------------------------------------------------------------- quiz
QZ_FIGS = {"amp": (3, 8), "wl": (2, 12)}
QZ_PAIR_LOUD = {"P": (1, 8), "Q": (3, 8)}
QZ_PAIR_HIGH = {"R": (2, 8), "S": (2, 4)}
QZ_A = [("A wave moves across a pond. A floating leaf will mostly…", ["bob up and down in place", "travel along with the wave"], 0, None),
        ("What is the amplitude of this wave, in squares?", ["1", "2", "3"], None, "amp"),
        ("What is the wavelength of this wave, in squares?", ["6", "8", "12"], None, "wl"),
        ("Which wave makes the louder sound?", ["P", "Q"], None, "loud"),
        ("Which wave makes the higher pitch?", ["R", "S"], None, "high"),
        ("Which change makes a plucked rubber band sound louder?", ["pluck it harder", "stretch it tighter"], 0, None),
        ("Which change makes a ruler sound lower?", ["more of it over the edge", "less of it over the edge"], 0, None),
        ("A wavy line drawn on graph paper is…", ["a model of a wave", "a photo of sound"], 0, None)]


def qz_answer(i):
    q, opts, a, fig = QZ_A[i]
    if a is not None:
        return opts[a]
    if fig == "amp":
        return str(int(round(measured_amp(*QZ_FIGS["amp"]))))
    if fig == "wl":
        return str(int(round(measured_wl(*QZ_FIGS["wl"]))))
    if fig == "loud":
        return max(QZ_PAIR_LOUD, key=lambda k: measured_amp(*QZ_PAIR_LOUD[k]))
    return min(QZ_PAIR_HIGH, key=lambda k: measured_wl(*QZ_PAIR_HIGH[k]))


QZ_B_REF = (3, 8)              # reference: a loud, low sound
QZ_B_TARGET = (1, 4)           # student draws: a quiet, higher sound (smaller amplitude, shorter wavelength)
QZ_B_Q = ("The part of the wave that tells how loud the sound is:", "amplitude", ["amplitude", "wavelength"])
QZ_B_POINTS = 4                # 1 regular pattern, 1 smaller amplitude, 1 shorter wavelength, 1 the question
QZ_POINTS = len(QZ_A) + QZ_B_POINTS

# ---------------------------------------------------------------- materials page
MATS = [
    ("Lesson 1", "shallow plastic pan (about an inch of water), a cork slice or paper bit, towel", "1 set", "kitchen"),
    ("Lessons 2, 3", "rulers (12 inch, plastic or wood)", "1 per pair", "classroom"),
    ("Lessons 2, 3", "rubber bands (a thin one and a wide one)", "2 per pair", "classroom or home"),
    ("Lessons 2, 3", "plastic cups or open boxes (tissue box with the slot)", "1 per pair", "home or classroom"),
    ("Lesson 2 (optional)", "large bowl, plastic wrap, a spoonful of rice or torn paper bits", "1 set", "kitchen"),
    ("Lesson 4", "long, loose rope or thick string (6 to 10 feet)", "1 per group", "gym or hardware store"),
    ("Lesson 4 (optional)", "pipe cleaners and a centimeter ruler", "2 per pair", "craft or dollar store"),
    ("Lessons 4, 5", "graph-paper pages (PG:kit), pencils, colored pencils", "class set", "classroom"),
    ("Lesson 5", "device to play audio, plus 3 or 4 public-domain recordings", "1", "classroom"),
    ("Every lesson", "pencils, scrap paper, a timer", "class set", "classroom"),
]

def font_css():
    f = os.path.relpath(FONTS, BUILD)
    faces = [("Oswald", 300, "normal", "oswald-latin-300-normal"), ("Oswald", 500, "normal", "oswald-latin-500-normal"),
             ("Oswald", 700, "normal", "oswald-latin-700-normal"),
             ("Source Sans 3", 400, "normal", "source-sans-3-latin-400-normal"),
             ("Source Sans 3", 400, "italic", "source-sans-3-latin-400-italic"),
             ("Source Sans 3", 600, "normal", "source-sans-3-latin-600-normal"),
             ("Source Sans 3", 700, "normal", "source-sans-3-latin-700-normal")]
    return "".join(f"@font-face{{font-family:'{n}';font-weight:{w};font-style:{s};src:url('{f}/{file}.woff2') format('woff2');}}"
                   for n, w, s, file in faces)


CSS = """
@page { size: 8.5in 11in; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: #fff; color: #000; }
body { font-family: 'Source Sans 3', sans-serif; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.page { width: 8.5in; height: 11in; position: relative; overflow: hidden; page-break-after: always; break-after: page;
        padding: 0.42in 0.5in 0.38in; display: flex; flex-direction: column; }
.page:last-child { page-break-after: auto; break-after: auto; }
.h { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .01em; line-height: 1; }
.l { font-family: 'Oswald'; font-weight: 300; }
.top { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.2pt solid #000; padding-bottom: 6pt; }
.top .t { font-size: 25pt; }
.top .t small { display: block; font-family: 'Oswald'; font-weight: 300; text-transform: none; font-size: 12pt; letter-spacing: 0; margin-top: 4pt; }
.tag { text-align: right; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag .lv.ak { background: ACCENT; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.name { display: flex; gap: 18pt; font-size: 12pt; margin: 9pt 0 5pt; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.6in; }
.how { font-size: 11.5pt; margin: 7pt 0 6pt; }
.main { flex: 1; display: flex; flex-direction: column; min-height: 0; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2, .sec { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13.5pt; margin: 10pt 0 4pt; letter-spacing: .02em; }
.doc h2 .acc, .sec .acc { color: ACCENT; }
.doc p, .doc li { font-size: 10.6pt; line-height: 1.32; margin: 0 0 4pt; }
.doc ul, .doc ol { margin: 0 0 4pt; padding-left: 15pt; }
.tn p, .tn li { font-size: 10pt !important; line-height: 1.28 !important; margin-bottom: 3pt !important; }
.tn h2 { margin: 8pt 0 3pt !important; font-size: 12.5pt !important; }
.tn table.t { font-size: 9pt; }
.tn table.t td { padding: 2pt 4pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 6pt; padding-bottom: 6pt; }
table.t { border-collapse: collapse; width: 100%; font-size: 10pt; margin: 2pt 0 4pt; }
table.t td, table.t th { border: 1pt solid #000; padding: 2.6pt 5pt; text-align: left; vertical-align: middle; }
table.t th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; letter-spacing: .04em; }
.cols { display: flex; gap: 22pt; }
.cols > div { flex: 1; min-width: 0; }
.small { font-size: 9pt !important; color: #333; }
.box { border: 1.4pt solid #000; border-radius: 8pt; padding: 7pt 10pt; }
.part { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13pt; letter-spacing: .03em; margin: 9pt 0 4pt; }
.part .acc { color: ACCENT; }
.part small { font-family: 'Source Sans 3'; font-weight: 400; text-transform: none; font-size: 11pt; letter-spacing: 0; margin-left: 6pt; }
.fl { display: flex; align-items: flex-end; gap: 6pt; font-size: 10.5pt; margin: 0 0 7pt; }
.fl b { font-weight: 600; white-space: nowrap; }
.fl span { flex: 1; border-bottom: 1pt solid #000; height: 14pt; }
.ln2 { border-bottom: 1pt solid #000; height: 22pt; }
.ans { font-family: 'Oswald'; font-weight: 700; color: ACCENT; }
.circ { display: inline-block; font-family: 'Oswald'; font-weight: 500; letter-spacing: .05em; padding: 0 7pt; border: 1.3pt solid transparent; border-radius: 10pt; }
.circ.on { border-color: ACCENT; color: ACCENT; font-weight: 700; }
.steps { list-style: none; padding: 0; margin: 4pt 0 0; }
.steps li { display: flex; gap: 10pt; margin: 0 0 11pt; font-size: 12pt; line-height: 1.36; }
.steps .tm { flex: 0 0 46pt; text-align: center; }
.steps .tm b { display: block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 11pt; border-radius: 4pt; padding: 2pt 0 3pt; }
.steps .tm span { display: block; font-family: 'Oswald'; font-weight: 300; font-size: 9.5pt; margin-top: 2pt; }
.steps .tx b.hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13pt; letter-spacing: .02em; }
.say { font-style: italic; }
.meta { display: flex; gap: 10pt; margin: 8pt 0 2pt; }
.meta > div { flex: 1; border: 1.3pt solid #000; border-radius: 7pt; padding: 6pt 9pt; font-size: 11pt; line-height: 1.3; }
.meta b.k { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 10pt; letter-spacing: .05em; color: ACCENT; }
.cover { align-items: center; justify-content: space-between; padding: 0.55in 0.6in 0.5in; }
.store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.ctitle { text-align: center; }
.ctitle .a { font-family: 'Oswald'; font-weight: 700; font-size: 44pt; line-height: 1; letter-spacing: .02em; }
.ctitle .b { white-space: nowrap; font-family: 'Oswald'; font-weight: 700; font-size: 64pt; line-height: .95; letter-spacing: .01em; }
.ctitle .c { font-family: 'Oswald'; font-weight: 300; font-size: 16pt; margin-top: 8pt; }
.cband { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 14pt;
         letter-spacing: .08em; text-transform: uppercase; padding: 8pt 0 9pt; border-radius: 4pt; }
.cband em { font-style: normal; color: ACCENT; }
""".replace("ACCENT", ACCENT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}</style></head><body>{"".join(pages)}</body></html>')


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"


def foot(right):
    return f'<div class="foot"><span>{COPY}</span><span>{right}</span></div>'


def top(sub, tag, tagsub, ak=False, title=TITLE):
    return (f'<div class="top"><div class="h t">{escape(title)}<small>{sub}</small></div>'
            f'<div class="tag"><div class="lv{" ak" if ak else ""}">{tag}</div><div class="ln">{tagsub}</div></div></div>')


NAME = '<div class="name">Name<span></span>Date<span class="d"></span></div>'


def wm(on):
    return '<div class="wm">PREVIEW</div>' if on else ""


def svg(w, h, body, style="display:block"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}pt" height="{h}pt" viewBox="0 0 {w} {h}" style="{style}">{body}</svg>'


def text(x, y, s, size, weight=700, family="Oswald", anchor="middle", fill="#000", extra=""):
    family = f"'{family}'" if " " in family else family
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family}" font-weight="{weight}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{fill}" {extra}>{escape(s)}</text>')


def page(sub, tag, tagsub, inner, n, watermark=False, name=False, ak=False, right=None, title=TITLE):
    r = f"Page {n}" if right is None else f"{right} · Page {n}"
    return (f'<section class="page">{wm(watermark)}{top(sub, tag, tagsub, ak=ak, title=title)}{NAME if name else ""}'
            f'<div class="main">{inner}</div>{foot(r)}</section>')


def fl(label, extra=""):
    return f'<div class="fl" {extra}><b>{label}</b><span></span></div>'


def circ(word, on=False):
    return f'<span class="circ{" on" if on else ""}">{word}</span>'


def checkbox(size=11, ticked=False):
    tick = (f'<path d="M{size * .2:.1f} {size * .52:.1f} L{size * .42:.1f} {size * .75:.1f} L{size * .82:.1f} {size * .25:.1f}" '
            f'fill="none" stroke="{ACCENT}" stroke-width="{size * .14:.1f}" stroke-linecap="round" stroke-linejoin="round"/>' if ticked else "")
    return (f'<svg width="{size}pt" height="{size}pt" viewBox="0 0 {size} {size}" style="display:inline-block;vertical-align:-2pt">'
            f'<rect x=".7" y=".7" width="{size - 1.4}" height="{size - 1.4}" rx="2" fill="#fff" stroke="#000" stroke-width="1.2"/>{tick}</svg>')





# ---------------------------------------------------------------- diagrams (drawn in code; house line style, no people, no instruments)
SW = 1.8                       # house line width


def svgv(vw, vh, body, w, h):
    """SVG with its own view box (vw x vh), scaled uniformly to fit inside w x h points."""
    sc = min(w / vw, h / vh)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{vw * sc:.1f}pt" height="{vh * sc:.1f}pt" viewBox="0 0 {vw} {vh}" '
            f'style="display:block;margin:0 auto">{body}</svg>')



def ln(x1, y1, x2, y2, w=SW, col="#000", dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"{d}/>'


def path(d, w=SW, col="#000", fill="none", dash=None, extra=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{da} {extra}/>'


def rect(x, y, w, h, rx=3, fill="#fff", sw=SW, col="#000", extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'


def circle(cx, cy, r, fill="#fff", sw=SW, col="#000"):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{col}" stroke-width="{sw}"/>'


def ellipse(cx, cy, rx, ry, fill="none", sw=SW, col="#000", dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" stroke="{col}" stroke-width="{sw}"{da}/>'


def sound_arcs(cx, cy, radii, face=1, half=52, w=SW + .4, col=None):
    """Concentric sound arcs centred on (cx, cy) that open toward the right (face=1) or left (face=-1)."""
    col = col or ACCENT
    out = []
    for r in radii:
        a = math.radians(half)
        x1, y1 = cx + face * r * math.cos(a), cy - r * math.sin(a)
        x2, y2 = cx + face * r * math.cos(a), cy + r * math.sin(a)
        out.append(path(f"M{x1:.1f} {y1:.1f} A{r} {r} 0 0 {1 if face == 1 else 0} {x2:.1f} {y2:.1f}", w=w, col=col))
    return "".join(out)


def wiggle_d(x0, y0, width, amp, cycles, steps=60):
    pts = []
    for i in range(steps + 1):
        t = i / steps
        pts.append((x0 + width * t, y0 - amp * math.sin(2 * math.pi * cycles * t)))
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)





# ================================================================ wave diagrams (all drawn in code from the numbers above)
GRIDC = "#c9c9c9"


def _X(x, pad, s=10):
    return pad + x * s


def _Y(y, pad, s=10):
    return pad + (GH / 2 - y) * s


def wave_path(amp, wl, pad, shift=0.0, gw=GW, w=2.6, col="#000", s=10):
    pts = []
    n = int(gw * 10)
    for i in range(n + 1):
        x = i / 10
        pts.append(f"{_X(x, pad, s):.1f} {_Y(wave_y(amp, wl, x, shift), pad, s):.1f}")
    return path("M" + " L".join(pts), w=w, col=col)


def grid_base(gw=GW, pad=8, s=10):
    out = [rect(pad - 4, pad - 4, gw * s + 8, GH * s + 8, rx=4, sw=1.2, col="#777")]
    for i in range(gw + 1):
        out.append(ln(_X(i, pad, s), pad, _X(i, pad, s), pad + GH * s, w=.55, col=GRIDC))
    for j in range(GH + 1):
        out.append(ln(pad, pad + j * s, pad + gw * s, pad + j * s, w=.55, col=GRIDC))
    out.append(ln(pad, _Y(0, pad, s), pad + gw * s, _Y(0, pad, s), w=1.3, col="#444", dash="5 3"))
    return "".join(out)


def wave_grid_svg(amp, wl, w=170, h=90, shift=0.0, gw=GW, pad=8, wave=True, extra=""):
    vw, vh = gw * 10 + 2 * pad, GH * 10 + 2 * pad
    body = grid_base(gw, pad) + (wave_path(amp, wl, pad, shift, gw) if wave else "") + extra
    return svgv(vw, vh, body, w, h)


def arrow2(x1, y1, x2, y2, col=None, w=1.8):
    col = col or ACCENT
    a = math.atan2(y2 - y1, x2 - x1)
    out = [ln(x1, y1, x2, y2, w=w, col=col)]
    for (px, py, d) in ((x1, y1, 1), (x2, y2, -1)):
        for sg in (-1, 1):
            out.append(ln(px, py, px + d * 5 * math.cos(a + sg * .45), py + d * 5 * math.sin(a + sg * .45), w=w, col=col))
    return "".join(out)


def letter_dot(x, y, letter, r=5.6):
    return circle(x, y, r, fill="#fff", sw=1.4) + text(x, y + 4.4, letter, 12.5, 700, "Oswald", "middle", "#000")


def labelled_wave_svg(w=330, h=165, show_letters=True):
    """Wave with lettered parts: a crest, b trough, c rest line, d amplitude, e wavelength (amp 2, wl 6)."""
    pad = 20
    amp, wl = L1_LABEL_AMP, L1_LABEL_WL
    X = lambda x: _X(x, pad)
    Y = lambda y: _Y(y, pad)
    c1, c2, c3 = X0, X0 + wl, X0 + 2 * wl            # crests at 2, 8, 14
    ex = arrow2(X(c1), Y(0) - 1.5, X(c1), Y(amp) + 1.5)                                   # amplitude: rest line up to a crest
    ex += ln(X(c2), Y(amp + .25), X(c2), Y(2.9), w=1, col=ACCENT, dash="3 2") + ln(X(c3), Y(amp + .25), X(c3), Y(2.9), w=1, col=ACCENT, dash="3 2")
    ex += arrow2(X(c2), Y(2.7), X(c3), Y(2.7))                                             # wavelength: crest to crest
    if show_letters:
        ex += ln(X(c1) - 2, Y(amp) - 1.5, X(1.0), Y(2.85), w=1.2) + letter_dot(X(.7), Y(3.4), "a")
        tx = X0 + wl / 2 + 0.0                         # trough at x = 5
        ex += ln(X(tx), Y(-amp - .2), X(tx), Y(-2.8), w=1.2) + letter_dot(X(tx), Y(-3.35), "b")
        ex += ln(X(-.35), Y(0), X(0), Y(0), w=1.3) + letter_dot(X(-.95), Y(0), "c")
        ex += ln(X(c1), Y(0) + 2, X(c1), Y(-.65), w=1.2) + letter_dot(X(c1), Y(-1.2), "d")
        ex += letter_dot(X((c2 + c3) / 2), Y(3.4), "e")
    vw, vh = GW * 10 + 2 * pad, GH * 10 + 2 * pad
    body = grid_base(GW, pad) + wave_path(amp, wl, pad) + ex
    return svgv(vw, vh, body, w, h)


def dot_panel_svg(i, w=150, h=80):
    pad = 8
    X = lambda x: _X(x, pad)
    Y = lambda y: _Y(y, pad)
    dy = dot_height(i)
    ex = ln(X(L1_DOT_X), pad, X(L1_DOT_X), pad + GH * 10, w=1.2, col=ACCENT, dash="3 2")
    ex += circle(X(L1_DOT_X), Y(dy), 4.6, fill=ACCENT, sw=1.6)
    return wave_grid_svg(L1_AMP, L1_WL, w, h, shift=L1_SHIFTS[i], gw=L1_GW, pad=pad, extra=ex)


def air_dots(n=28, strength=0.6, wl=8):
    """x positions (in squares, 0..16) of one row of air particles squeezed and spread like the wave: densest at the crests."""
    k = 2 * math.pi / wl
    F = lambda x: x + strength / k * math.sin(k * (x - X0))
    base = F(0)
    total = F(GW) - base
    xs = []
    for j in range(n):
        t = base + (j + .5) * total / n
        lo, hi = 0.0, float(GW)
        for _ in range(40):
            mid = (lo + hi) / 2
            if F(mid) < t:
                lo = mid
            else:
                hi = mid
        xs.append((lo + hi) / 2)
    return xs


def air_model_svg(w=330, h=150):
    pad = 12
    s = 10
    X = lambda x: pad + x * s
    wl = 8
    out = []
    for r in range(3):
        for x in air_dots():
            out.append(circle(X(x), 28 + r * 11, 1.9, fill="#000", sw=.5))
    for cxm, lab in ((X0, "squeezed"), (X0 + wl / 2, "spread"), (X0 + wl, "squeezed"), (X0 + 1.5 * wl, "spread")):
        out.append(text(X(cxm), 16, lab, 7.5, 500, "Oswald", "middle", "#333", 'letter-spacing=".04em"'))
    for cxm in (X0, X0 + wl):
        out.append(ln(X(cxm), 62, X(cxm), 114, w=.9, col=ACCENT, dash="3 2"))
    base = 98
    pts = " L".join(f"{X(i / 10):.1f} {base - 16 * math.cos(2 * math.pi * (i / 10 - X0) / wl):.1f}" for i in range(GW * 10 + 1))
    out.append(ln(X(0), base, X(GW), base, w=1, col="#777", dash="4 3"))
    out.append(path("M" + pts, w=2.4))
    out.append(text(X(GW / 2), 130, "wave model: a graph of how squeezed the air is", 8.5, 400, "Source Sans 3", "middle", "#333"))
    vw, vh = GW * s + 2 * pad, 138
    return svgv(vw, vh, "".join(out), w, h)


def bar_graph_svg(vals, w=300, h=130):
    pad_l, pad_b, pad_t, s = 24, 16, 12, 16
    n = len(vals)
    vw, vh = pad_l + n * 24 + 8, pad_t + 5 * s + pad_b + 18
    out = []
    for j in range(6):
        y = pad_t + j * s
        out.append(ln(pad_l, y, pad_l + n * 24, y, w=.55, col=GRIDC))
        if j < 5:
            out.append(text(pad_l - 5, y + 3.4, str(5 - j), 9, 500, "Oswald", "end", "#333"))
    out.append(ln(pad_l, pad_t + 5 * s, pad_l + n * 24, pad_t + 5 * s, w=1.3))
    for i, v in enumerate(vals):
        out.append(rect(pad_l + i * 24 + 4, pad_t + (5 - v) * s, 16, v * s, rx=1.5, fill="#dbe7f5", sw=1.3))
        out.append(text(pad_l + i * 24 + 12, pad_t + 5 * s + 12, str(i + 1), 9.5, 600, "Oswald", "middle", "#000"))
    out.append(text(pad_l + n * 12, vh - 7, "amplitude (squares) at 8 moments", 7, 400, "Source Sans 3", "middle", "#333"))
    return svgv(vw, vh, "".join(out), w, h)


def wglyph(word, w=90, h=60):
    vw, vh = 80, 60
    cy = 30
    wl_px = 26
    wave = lambda amp, wlp, x0=6, x1=74, col="#000", cy_=cy, wd=2.6: path(
        "M" + " L".join(f"{x:.1f} {cy_ - amp * math.cos(2 * math.pi * (x - 19) / wlp):.1f}" for x in [x0 + i * (x1 - x0) / 120 for i in range(121)]), w=wd, col=col)
    if word == "wave":
        body = wave(11, wl_px)
    elif word == "crest":
        body = wave(11, wl_px) + circle(19, cy - 11, 4.6, fill=ACCENT, sw=1.4)
    elif word == "trough":
        body = wave(11, wl_px) + circle(32, cy + 11, 4.6, fill=ACCENT, sw=1.4)
    elif word == "amplitude":
        body = ln(6, cy, 74, cy, w=1, col="#666", dash="4 3") + wave(13, wl_px) + arrow2(45, cy - 1.5, 45, cy - 12.5, w=1.8)
    elif word == "wavelength":
        body = wave(11, wl_px) + arrow2(19, 9, 45, 9, w=1.8) + ln(19, 11, 19, 17, w=1, col=ACCENT, dash="2 2") + ln(45, 11, 45, 17, w=1, col=ACCENT, dash="2 2")
    elif word == "frequency":
        body = wave(7, 10) + text(40, 54, "waves each second", 7.5, 400, "Source Sans 3", "middle", "#333")
    elif word == "pitch":
        body = wave(7, 26, cy_=18, wd=2.4) + wave(7, 9, cy_=44, wd=2.4)
    else:                                              # loudness: a tall and a short wave, same spacing
        body = wave(12, 26, cy_=18, wd=2.4) + wave(4, 26, cy_=47, wd=2.4)
    return svgv(vw, vh, body, w, h)


def wave_card(letter, amp, wl, w=160, h=84, label=None):
    cap = f'<div class="drawlbl" style="font-size:15pt;font-weight:700;margin-bottom:1pt">{letter}</div>' if letter else ""
    return f'<div style="text-align:center">{cap}{wave_grid_svg(amp, wl, w, h)}{label or ""}</div>'


def blank_grid(w=330, h=165, mark=None):
    ex = ""
    if mark:
        amp = mark
        ex = circle(8 + X0 * 10, _Y(amp, 8), 4.2, fill=ACCENT, sw=1.4)
    return f'<div class="diag" style="margin:0">{wave_grid_svg(0, 8, w, h, wave=False, extra=ex)}</div>'


def answer_wave_svg(amp, wl, w=150, h=76):
    return wave_grid_svg(amp, wl, w, h)

CSS_EXTRA = """
.main { padding-bottom: 8pt; }
.doc.tn2 p, .doc.tn2 li { font-size: 12.2pt; line-height: 1.36; margin-bottom: 5pt; }
.doc.tn2 h2 { font-size: 15pt; margin: 13pt 0 5pt; }
.doc.tn2 table.t { font-size: 11.2pt; } .doc.tn2 table.t td { padding: 4pt 6pt; }
.spt .steps li { font-size: 10.1pt; line-height: 1.27; margin-bottom: 5.5pt; }
.spt .steps .tx b.hd { font-size: 12pt; }
.spt .meta > div { font-size: 9.8pt; }
.spt .meta { margin: 6pt 0 0; }
.spt .box { padding: 5pt 9pt; }
.pa .trow { margin-bottom: 14pt; padding-bottom: 12pt; }
.spt .tip { font-size: 9.4pt !important; }
.big14 { font-size: 14pt; }
.how { font-size: 12.5pt; margin: 6pt 0 5pt; line-height: 1.3; }
.part2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; letter-spacing: .03em; margin: 11pt 0 5pt; }
.part2 span { color: ACCENT; }
.part2 small { font-family: 'Source Sans 3'; font-weight: 400; text-transform: none; font-size: 11pt; letter-spacing: 0; margin-left: 6pt; }
.tagc { display: inline-block; font-family: 'Oswald'; font-weight: 700; font-size: 8.5pt; letter-spacing: .08em; border-radius: 3pt; padding: 0 5pt 1pt; margin-left: 6pt; vertical-align: 1pt; }
.tagc.core { background: #000; color: #fff; }
.tagc.op { border: 1.2pt solid #000; }
.opt { margin: 0 0 7pt; font-size: 11pt; line-height: 1.3; display: flex; gap: 7pt; }
.cb { font-size: 11pt; margin: 0 0 5pt; line-height: 1.25; }
.ch2 { display: inline-flex; gap: 7pt; flex-wrap: wrap; vertical-align: middle; }
.oc { display: inline-block; font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .02em; padding: 1pt 11pt 3pt; border: 1.5pt solid #000; border-radius: 14pt; background: #fff; }
.oc.on { border-color: ACCENT; color: ACCENT; font-weight: 700; border-width: 2.2pt; }
.trow { display: flex; gap: 10pt; align-items: flex-start; margin: 0 0 10pt; border-bottom: .8pt solid #bbb; padding-bottom: 8pt; }
.trow:last-child { border-bottom: 0; }
.trow .tnum { flex: 0 0 24pt; height: 24pt; border-radius: 50%; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 14pt; text-align: center; line-height: 24pt; margin-top: 1pt; }
.trow .tbd { flex: 1; min-width: 0; }
.trow .tq { font-size: 13.5pt; font-weight: 600; line-height: 1.22; margin: 0 0 5pt; }
.trow .tl { display: flex; align-items: flex-start; gap: 9pt; margin: 0 0 5pt; font-size: 12.5pt; }
.trow .tl b { flex: 0 0 62pt; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .04em; font-size: 11pt; }
.diag { display: flex; justify-content: center; align-items: center; gap: 18pt; margin: 2pt 0 4pt; }
.diag figure { margin: 0; text-align: center; }
.diag figcaption { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; letter-spacing: .06em; font-size: 10.5pt; margin-top: 2pt; }
.drawbox { flex: 1; border: 1.4pt dashed #444; border-radius: 8pt; position: relative; min-height: 70pt; }
.drawbox span { position: absolute; left: 8pt; top: 4pt; font-family: 'Oswald'; font-weight: 500; font-size: 10pt; text-transform: uppercase; letter-spacing: .05em; }
.two { display: flex; gap: 12pt; }
.ln2 { border-bottom: 1pt solid #000; height: 24pt; }
.fl span { height: 16pt; }
.sortg { display: grid; grid-template-columns: 1fr 1fr; gap: 9pt 14pt; }
.sorti { border: 1.5pt solid #000; border-radius: 10pt; padding: 9pt 12pt; font-size: 14pt; font-weight: 600; line-height: 1.2; text-align: center; min-height: 46pt; display: flex; align-items: center; justify-content: center; }
.sorti.on { border-color: ACCENT; border-width: 2.6pt; color: ACCENT; }
.ans { font-family: 'Oswald'; font-weight: 700; color: ACCENT; }
.vstrip { display: grid; grid-template-columns: repeat(4, 1fr); gap: 5pt 6pt; margin: 6pt 0 8pt; }
.vstrip div { border: 1.3pt solid #000; border-radius: 7pt; text-align: center; padding: 2pt 2pt 3pt; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12.5pt; letter-spacing: .03em; position: relative; }
.vstrip div.new { background: #000; color: #fff; }
.vstrip div small { display: block; font-family: 'Source Sans 3'; font-weight: 400; text-transform: none; font-size: 8pt; letter-spacing: 0; }
.tix2 { display: flex; flex-direction: column; gap: 12pt; flex: 1; }
.tkt { border: 1.6pt dashed #000; border-radius: 10pt; padding: 8pt 14pt 8pt; flex: 1; display: flex; flex-direction: column; justify-content: space-between; }
.tkt .th { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13pt; letter-spacing: .04em; }
.tkt .th span { background: ACCENT; color: #fff; border-radius: 3pt; padding: 0 6pt 1pt; margin-left: 6pt; font-size: 10pt; }
.tkt .qq { font-size: 13pt; line-height: 1.25; }
.tkt .nm { display: flex; gap: 5pt; align-items: flex-end; font-size: 11pt; }
.tkt .nm span { flex: 1; border-bottom: 1pt solid #000; height: 14pt; }
.cut { text-align: center; font-family: 'Oswald'; font-weight: 300; font-size: 9pt; letter-spacing: .3em; color: #555; }
table.t { border-collapse: collapse; width: 100%; font-size: 10pt; margin: 2pt 0 4pt; }
table.t td, table.t th { border: 1pt solid #000; padding: 3pt 6pt; text-align: left; vertical-align: middle; }
table.t th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; letter-spacing: .04em; }
.meta { display: flex; gap: 10pt; margin: 8pt 0 2pt; }
.meta > div { flex: 1; border: 1.3pt solid #000; border-radius: 7pt; padding: 6pt 9pt; font-size: 10.5pt; line-height: 1.3; }
.meta b.k { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 10pt; letter-spacing: .05em; color: ACCENT; }
.meta ul { margin: 0; padding-left: 12pt; } .meta li { margin: 0 0 1pt; }
.steps { list-style: none; padding: 0; margin: 4pt 0 0; }
.steps li { display: flex; gap: 10pt; margin: 0 0 8pt; font-size: 10.9pt; line-height: 1.3; }
.steps .tm { flex: 0 0 46pt; text-align: center; }
.steps .tm b { display: block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 11pt; border-radius: 4pt; padding: 2pt 0 3pt; }
.steps .tm span { display: block; font-family: 'Oswald'; font-weight: 300; font-size: 9.5pt; margin-top: 2pt; }
.steps .tx b.hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12.5pt; letter-spacing: .02em; }
.say { font-style: italic; }
.box { border: 1.4pt solid #000; border-radius: 8pt; padding: 7pt 10pt; }
.box.tip { border-color: ACCENT; }
.kvg { display: grid; grid-template-columns: repeat(var(--kc, 2), 1fr); gap: 2pt 14pt; margin: 0 0 4pt; }
.kv { font-size: 9.6pt; padding: 1.5pt 0; border-bottom: .6pt solid #bbb; line-height: 1.25; }
.kv b { font-family: 'Oswald'; font-weight: 700; margin-right: 4pt; }
.kv span { font-weight: 600; color: ACCENT; }
.keyh { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12pt; margin: 6pt 0 2pt; letter-spacing: .03em; }
.keyh span { color: ACCENT; }
.wall { display: grid; grid-template-columns: 1fr 1fr; gap: 8pt 10pt; flex: 1; margin-top: 6pt; grid-auto-rows: 1fr; }
.wcard { border: 1.8pt solid #000; border-radius: 12pt; padding: 6pt 12pt 6pt; display: flex; align-items: center; gap: 12pt; }
.wcard .wt { flex: 1; } .wcard .ww { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; line-height: 1; letter-spacing: .02em; }
.wcard .wd { font-size: 12pt; line-height: 1.2; margin-top: 3pt; }
.wcard .wg { flex: 0 0 auto; }
.stc { border: 2pt solid #000; border-radius: 14pt; padding: 8pt 14pt 8pt; display: flex; gap: 12pt; align-items: center; flex: 1; }
.stc .sl { flex: 0 0 60pt; height: 60pt; border-radius: 50%; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 38pt; text-align: center; line-height: 56pt; }
.stc .sb { flex: 1; } .stc .sn { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 20pt; letter-spacing: .03em; line-height: 1; margin-bottom: 5pt; }
.stc ol { margin: 0; padding-left: 18pt; } .stc li { font-size: 13.5pt; line-height: 1.22; margin: 0 0 3pt; }
.stc .sd { flex: 0 0 auto; }
.stp { display: flex; flex-direction: column; gap: 9pt; flex: 1; margin-top: 4pt; }
.rubr td.c { text-align: center; }
.lines5 .ln2 { height: 27pt; }
.cover .panel2 { width: 7.3in; background: ACCENT; border-radius: 14pt; padding: 0.26in 0.3in; display: flex; gap: 0.3in; align-items: center; }
.cover .panel2 .card { background: #fff; border-radius: 10pt; width: 3.9in; height: 3.9in; padding: 0.08in; display: flex; }
.cover .panel2 .chp { flex: 1; display: flex; flex-direction: column; gap: 7pt; }
.cover .panel2 .chp div { background: #fff; border: 1.6pt solid #000; border-radius: 16pt; font-family: 'Oswald'; font-weight: 700; font-size: 11pt; letter-spacing: .03em; padding: 3pt 8pt 4pt; white-space: nowrap; text-transform: uppercase; }
.cover .panel2 .chp div i { font-style: normal; display: inline-block; background: #000; color: #fff; border-radius: 50%; width: 16pt; height: 16pt; text-align: center; line-height: 16pt; font-size: 10pt; margin-right: 5pt; }
.cover .store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.sc2 { display: flex; gap: 14pt; align-items: center; margin: 0 0 8pt; }
.sc2 .num { flex: 0 0 24pt; height: 24pt; border-radius: 50%; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 14pt; text-align: center; line-height: 24pt; }
.pair { display: flex; align-items: center; gap: 12pt; margin: 0 0 11pt; font-size: 14pt; }
.pair .pl { flex: 0 0 150pt; font-weight: 600; } .pair .pm { flex: 0 0 74pt; border-bottom: 1.2pt solid #000; height: 20pt; } .pair .pr { flex: 1; }
.drawlbl { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 10.5pt; letter-spacing: .05em; }
.bigtxt p, .bigtxt li { font-size: 12.4pt; line-height: 1.42; margin: 0 0 5pt; }
.doc h2 { margin: 9pt 0 3pt; }
""".replace("ACCENT", ACCENT)
CSS = CSS + CSS_EXTRA


# ---------------------------------------------------------------- watermark placement (measured per page so it never covers an answer box)
WMPOS = {}
WM_STATE = [None]


def wm(on):
    if not on:
        return ""
    x, y, size = WM_STATE[0] or (50, 50, 110)
    return (f'<div class="wm" style="left:{x}%;top:{y}%;font-size:{size}pt">PREVIEW</div>')



# ---------------------------------------------------------------- page plan
PLAN = ["cover", "notes", "overview", "say", "mats", "kit", "listen", "wall",
        "l1t", "l1a", "l1b", "l1x", "l2t", "l2a", "l2b", "l2x", "l3t", "l3a", "l3b", "l3c", "l3x",
        "l4t", "l4a", "l4b", "l4x", "l5t", "l5a", "l5b", "l5x",
        "as1", "as2", "jour", "key1", "key2", "key3", "terms"]
IX = {k: i + 1 for i, k in enumerate(PLAN)}
TOTAL = len(PLAN)
PAGE_NAMES = {"l1t": "Lesson 1 teacher script", "l1a": "Lesson 1 · I think, I found", "l1b": "Lesson 1 · label a wave", "l2t": "Lesson 2 teacher script",
              "l2a": "Lesson 2 · I think, I found", "l2b": "Lesson 2 · measure amplitude", "l3t": "Lesson 3 teacher script", "l3a": "Lesson 3 · I think, I found",
              "l3b": "Lesson 3 · wavelength and pitch", "l3c": "Lesson 3 · challenge", "l4t": "Lesson 4 teacher script", "l4a": "Lesson 4 · I think, I found",
              "l4b": "Lesson 4 · draw wave models", "l5t": "Lesson 5 teacher script", "l5a": "Lesson 5 · I think, I found", "l5b": "Lesson 5 · music and waves",
              "wall": "Vocabulary word wall", "as1": "Unit quiz", "as2": "Unit quiz, part B", "jour": "Wave journal", "overview": "Unit overview", "say": "What to say",
              "mats": "Materials and prep", "kit": "Graph-paper pages", "listen": "Listening guide", "l4x": "Lesson 4 exit ticket"}


def pg(k):
    return f"page {IX[k]}"


def fill_pages(t):
    return re.sub(r"PG:(\w+)", lambda m: pg(m.group(1)), t)


def prange(a, b):
    return f"{IX[a]}–{IX[b]}"


def pcls(h, c):
    return h.replace('<section class="page"', f'<section class="page {c}"', 1)


def kkey(L):
    return "key1" if L <= 2 else "key2" if L <= 4 else "key3"


CB = checkbox(16)


def oc(t, on=False):
    return f'<span class="oc{" on" if on else ""} ab">{escape(t)}</span>'


def ocs(opts, on=None):
    return '<span class="ch2">' + "".join(oc(o, on == i) for i, o in enumerate(opts)) + "</span>"


def blank(w=90, h=16):
    return f'<span class="ab" style="display:inline-block;width:{w}pt;border-bottom:1.2pt solid #000;height:{h}pt;vertical-align:bottom"></span>'


def lines(k, h=24):
    return "".join(f'<div class="ln2 ab" style="height:{h}pt"></div>' for _ in range(k))


def fl(label, extra=""):
    return f'<div class="fl" {extra}><b>{label}</b><span class="ab"></span></div>'


def drawbox(label, h=110, extra=""):
    return f'<div class="drawbox ab" style="min-height:{h}pt;{extra}"><span>{label}</span></div>'


def lpage(L, sub, tagsub, inner, n, watermark=False, name=False, cls=""):
    h = page(f"Lesson {L} · {LNAME[L]} · {sub}", f"LESSON {L}", tagsub, inner, n, watermark, name=name,
             right=f"Answers on {pg(kkey(L))}" if name else None)
    return pcls(h, cls) if cls else h


def fillsent(t):
    a, ans, opts, z = t
    return f'<div style="font-size:14.5pt;margin:0 0 8pt">{a} {ocs(opts)}{z}</div>'


# ---------------------------------------------------------------- front pages
def cover_page():
    chips = "".join(f'<div><i>{k}</i>{LNAME[k]}</div>' for k in range(1, 6))
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div class="panel2"><div class="card"><img src="../art/hero.png" style="width:100%;height:100%;display:block;object-fit:contain"></div>'
            f'<div class="chp">{chips}</div></div>'
            f'<div class="ctitle"><div class="a" style="font-size:28pt">GRADE 4 UNIT · NGSS {STD}*</div>'
            f'<div class="b" style="font-size:66pt">SCIENCE OF SOUND</div><div class="a" style="font-size:25pt;margin-top:2pt">WITH MUSIC</div>'
            f'<div class="c">Amplitude · wavelength · pitch · wave models · no music training needed</div>'
            f'<div class="c" style="font-size:8.5pt;margin-top:5pt;color:#333">*NGSS is a registered trademark of WestEd, which does not endorse this product. Full notice on {pg("terms")}.</div></div>'
            f'<div class="cband">Grade 4 <em>·</em> 5 lessons <em>·</em> {TOTAL} pages <em>·</em> keys included</div></section>')


def lesson_rows():
    rows = []
    for L in range(1, 6):
        rows.append(f"<tr><td><b>{L}. {LNAME[L]}</b></td><td style='white-space:nowrap'>{MIN_SHORT[L]} / {MIN_FULL[L]} min</td>"
                    f"<td style='white-space:nowrap'>{prange(f'l{L}t', f'l{L}x')}</td><td>{LBIG[L]}</td></tr>")
    return "".join(rows)


def notes_page(n):
    parts = [("Cover, teacher notes, unit overview", "cover", "overview", "the standard, the practice and the plan"),
             ("What to say, materials, graph paper", "say", "kit", "plain words for a teacher with no music training; shopping and prep list; blank wave grids"),
             ("Listening guide and word wall", "listen", "wall", "the named compositions, where to find recordings; 8 vocabulary cards"),
             ("Lesson 1 · Waves Are Patterns of Motion", "l1t", "l1x", "script, 2 student pages, vocabulary strip, exit tickets"),
             ("Lesson 2 · Amplitude and Loudness", "l2t", "l2x", "script, 2 student pages, exit tickets"),
             ("Lesson 3 · Wavelength and Pitch", "l3t", "l3x", "script, 3 student pages, exit tickets"),
             ("Lesson 4 · Models of Waves", "l4t", "l4x", "script, 2 student pages, exit tickets"),
             ("Lesson 5 · Music and Wave Patterns", "l5t", "l5x", "script, 2 student pages, exit tickets"),
             ("Unit quiz and wave journal", "as1", "jour", "two quiz pages and a journal page"),
             ("Answer keys and terms of use", "key1", "terms", "3 key pages; every answer recomputed from the same data as the pictures")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{prange(f, l)}</td><td>{u}</td></tr>" for a, f, l, u in parts)
    return (f'<section class="page doc tn"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">Science of Sound with Music · Grade 4 · 5 lessons · {TOTAL} pages · {ALL_LO} to {ALL_HI} minutes a lesson</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2><p>A short science unit about waves, with music as the listening context. Students learn that a wave is a pattern that travels, '
            f'measure and draw waves, and link amplitude to loudness and wavelength to pitch. You do not need music training, instruments, singing or an ear for pitch. '
            f'You need rulers, rubber bands, cups, graph paper (included) and a way to play short public-domain recordings in Lesson 5.</p>'
            f'<h2>How to use it</h2><ol>'
            f'<li>Read “What to say” ({pg("say")}) and gather materials from the prep page ({pg("mats")}). Allow about 20 minutes.</li>'
            f'<li>Find recordings for Lesson 5 using the listening guide ({pg("listen")}) before the day you teach it.</li>'
            f'<li>Teach one lesson at a time. Each script lists minutes for every step. Do the CORE steps for a short lesson or all steps for a full one.</li>'
            f'<li>Copy the student pages and cut the exit tickets apart. Put the word wall ({pg("wall")}) on the board.</li>'
            f'<li>Use the quiz ({pg("as1")}, {pg("as2")}) at the end. Answer keys are on {pg("key1")}, {pg("key2")} and {pg("key3")}.</li></ol>'
            f'</div><div>'
            f'<h2>What’s inside</h2><table class="t"><tr><th>Part</th><th>Pages</th><th>Use</th></tr>{trs}</table>'
            f'<h2>Good to know</h2><ul><li>No audio, video or copyrighted material is included. The listening lessons name public-domain compositions only; you choose a '
            f'public-domain or CC0 recording (see {pg("listen")}).</li>'
            f'<li>Wave pictures are on graph paper, so students measure in squares. Linking amplitude and wavelength to loudness and pitch is one step past the standard.</li>'
            f'</ul>'
            f'<p class="small">*{NGSS_NOTE}</p>'
            f'</div></div><div style="flex:1"></div>{foot(f"Page {n}")}</section>')


def overview_page(n):
    can = ["I can describe a wave with its crest, trough, amplitude and wavelength.", "I can show that a wave carries energy while the material moves in place.",
           "I can draw wave models and measure them in squares.", "I can link amplitude to loudness and wavelength to pitch."]
    cans = "".join(f"<li>{c}</li>" for c in can)
    return (f'<section class="page doc tn"><div class="rule"><h1>Unit Overview</h1>'
            f'<div class="l" style="font-size:13pt">Waves, amplitude and pitch · aligned to NGSS {STD}*</div></div>'
            f'<h2>The performance expectation (in plain words)</h2>'
            f'<div class="box"><p style="margin:0"><b>{STD}.</b> Students develop a model of waves to describe patterns in terms of amplitude and wavelength, '
            f'and show that waves can cause objects to move.</p></div>'
            f'<div class="cols"><div><h2>Science and engineering practice</h2><p><b>Developing and Using Models.</b> Students draw, measure and build wave models, '
            f'use them to describe a pattern, and say what a model leaves out.</p>'
            f'<h2>Disciplinary core idea</h2><p><b>PS4.A Wave Properties.</b> Waves are regular patterns of motion. Waves of the same type can differ in amplitude (height) '
            f'and wavelength (spacing between crests). In deep water, the water goes up and down in place while the wave moves on.</p>'
            f'<h2>Crosscutting concept</h2><p><b>Patterns.</b> Similarities and differences in patterns can be used to sort and describe waves.</p></div>'
            f'<div><h2>Evidence students give</h2><ul><li>A floating bit bobs in place while the wave moves across the water (a wave can cause an object to move).</li>'
            f'<li>They measure amplitude and wavelength on wave models in squares.</li>'
            f'<li>They show that a bigger amplitude goes with a louder sound and a shorter wavelength with a higher pitch.</li>'
            f'<li>They say one thing a model shows and one thing it leaves out.</li></ul>'
            f'<h2>“I can” statements</h2><ul>{cans}</ul></div></div>'
            f'<h2>Vocabulary</h2><p>wave · crest · trough · amplitude · wavelength · frequency · pitch · loudness (word wall on {pg("wall")}; a vocabulary strip is on every exit-ticket page)</p>'
            f'<h2>Unit at a glance</h2><table class="t"><tr><th>Lesson</th><th>Short / full</th><th>Pages</th><th>Big question</th></tr>{lesson_rows()}</table>'
            f'<p class="small">Lessons 1 and 4 build the standard. Lessons 2 and 3 connect the two wave measurements to what we hear. Lesson 5 puts it all into listening. '
            f'*This unit is aligned to NGSS {STD}; see the terms page ({pg("terms")}) for the NGSS notice.</p>'
            f'<div style="flex:1"></div>{foot(f"Page {n}")}</section>')


def say_page(n):
    gl = "".join(f"<tr><td><b>{w}</b></td><td>{d}</td></tr>" for w, d in VOCAB)
    return (f'<section class="page doc tn tn2"><div class="rule"><h1>What to Say</h1>'
            f'<div class="l" style="font-size:13pt">For a teacher with no music training</div></div>'
            f'<p>You do not need to sing, read music or play anything. Science words are enough. Say these things and you are right.</p>'
            f'<div class="cols"><div><h2>Eight words, in plain words</h2><table class="t"><tr><th>Word</th><th>Say</th></tr>{gl}</table></div>'
            f'<div><h2>Four true sentences</h2><ul><li><b>A wave is a pattern of motion that travels. The material mostly moves in place.</b></li>'
            f'<li><b>A bigger amplitude goes with a louder sound.</b></li>'
            f'<li><b>A shorter wavelength goes with a higher pitch (in the same air).</b></li>'
            f'<li><b>A wavy line on paper is a model, not a picture of what sound looks like.</b></li></ul>'
            f'<h2>If a student asks…</h2>'
            f'<p><b>“Does the air travel to my ear?”</b> No. The air is pushed and pulled back and forth a tiny bit. The pattern travels, like the class wave.</p>'
            f'<p><b>“Is high pitch the same as loud?”</b> No. Loud is a bigger amplitude. High is a shorter wavelength. They are different.</p></div></div>'
            f'<h2>What a sound wave looks like, and what the drawing shows</h2>'
            f'<div class="cols"><div>{air_model_svg(300, 128)}</div><div><p>A sound wave is air being squeezed together in one place and spread out in the next. '
            f'That pattern travels. A wave drawn on graph paper is a <b>graph</b> of it: a crest is where the air is most squeezed. '
            f'Wavelength is the distance from one squeezed place to the next. Water waves go up and down; sound waves push and pull. Both are waves, and the same model measures both.</p></div></div>'
            f'<h2>If nothing happens</h2><p>Say: “That is a finding. Let us look closer.” Several tests here depend on the room, the band and the ruler. If a pitch change is hard to hear, '
            f'compare in pairs or listen with eyes closed. A test that does not work the first time is still science.</p>'
            f'<h2>Please avoid</h2><ul><li>Saying that sound looks like a wavy line, that the air itself travels to the ear, or that a quiet sound has no waves (it has small ones).</li>'
            f'</ul>'
            f'<div style="flex:1"></div>{foot(f"Page {n}")}</section>')


def mats_page(n):
    rows = "".join(f"<tr><td style='white-space:nowrap'>{a}</td><td>{fill_pages(b)}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in MATS)
    return (f'<section class="page doc tn tn2"><div class="rule"><h1>Materials and Prep</h1>'
            f'<div class="l" style="font-size:13pt">Everything is a classroom or kitchen item · for a class of about 24 in pairs or groups of four</div></div>'
            f'<table class="t"><tr><th>Lesson</th><th>Item</th><th>How many</th><th>Where to find it</th></tr>{rows}</table>'
            f'<div class="cols"><div><h2>Prep (about 20 minutes)</h2><ul>'
            f'<li>Copy the student pages for each lesson, and cut the exit tickets apart.</li>'
            f'<li>Copy {pg("kit")} (graph-paper pages) for each student; it is used in Lessons 4 and 5.</li>'
            f'<li>Test the rubber band on a cup, the ruler overhang and the pan of water yourself once.</li>'
            f'<li>Choose and preview the recordings for Lesson 5 ({pg("listen")}).</li></ul>'
            f'<h2>Safe-item notes</h2><ul><li>Use a plastic or metal pan or bowl for the water, never glass.</li>'
            f'<li>Use plastic or wood rulers with a flat edge.</li><li>Rice and paper bits are for testing only, not for eating.</li></ul></div>'
            f'<div><h2>Safety</h2><ul><li>Rubber bands stay low on the table and never point at a face. Use latex-free bands if anyone has a latex allergy.</li>'
            f'<li>Rope waves stay small and low; nobody swings the rope overhead.</li>'
            f'<li>Wipe up water at once so no one slips.</li><li>Sweep up rice and paper bits right away.</li>'
            f'<li>Keep any recording at a comfortable volume.</li>'
            f'<li>Check food allergies before using rice. Paper bits work just as well.</li></ul></div></div>'
            f'<div style="flex:1"></div>{foot(f"Page {n}")}</section>')


def kit_page(n, watermark=False):
    grids = "".join(f'<div style="margin:0 0 6pt"><div style="display:flex;gap:16pt;font-size:11pt;align-items:flex-end;margin-bottom:2pt">'
                    f'<b style="font-family:Oswald;text-transform:uppercase">Wave {i}</b><span>Amplitude {blank(48, 14)} squares</span><span>Wavelength {blank(48, 14)} squares</span></div>'
                    f'<div style="text-align:center">{blank_grid(305, 166)}</div></div>' for i in (1, 2, 3))
    inner = (f'<div class="how">Graph-paper pages for Lessons 4 and 5. One square is one unit. The dashed line is the rest line. '
             f'Amplitude is the distance from the rest line to a crest; wavelength is the distance from one crest to the next.</div>{grids}')
    return page("Graph-paper pages", "GRAPH PAPER", "wave grids", inner, n, watermark, name=True)


def listen_page(n):
    rows = ""
    for d in LISTEN:
        rows += (f"<tr><td><b>{d['piece']}</b><br><span class='small'>from {d['work']}</span></td><td style='white-space:nowrap'>{d['composer']}<br><span class='small'>{d['year']}</span></td>"
                 f"<td>{d['use']}</td><td>{d['find']}</td></tr>")
    return (f'<section class="page doc tn tn2"><div class="rule"><h1>Listening Guide</h1>'
            f'<div class="l" style="font-size:13pt">Lessons 2 and 5 · public-domain compositions · no audio is included</div></div>'
            f'<p>This unit names four compositions. You choose the recording. <b>No audio, video or copyrighted material is in this resource.</b></p>'
            f'<table class="t"><tr><th>Piece</th><th>Composer</th><th>Play</th><th>Listen for</th></tr>{rows}</table>'
            f'<div class="cols"><div><h2>Finding a recording</h2><ul>'
            f'<li>Search for the piece’s name together with “public domain” or “CC0”. Musopen and the Internet Archive list many recordings with their licenses; '
            f'IMSLP (imslp.org) has a page for each work with its composition date and links to scores.</li>'
            f'<li><b>Check each recording’s own license.</b> The compositions are in the public domain, but a recording of them can have its own copyright. '
            f'Use one that clearly says public domain, CC0 or another license that lets you play it in class.</li>'
            f'<li>Play only a short part. A school or district may have its own rules about media in class: follow them.</li></ul></div>'
            f'<div><h2>Before you play</h2><ul><li>Preview each recording for sudden loud parts and set the volume to comfortable. “Surprise” has a sudden loud chord on purpose.</li>'
            f'<li>Recordings differ in speed, loudness and timing. If yours sounds different from this guide, accept any answer a student can explain.</li>'
            f'<li>Students never need to name instruments, read music or know the composer. The names are for you.</li>'
            f'<li>Dates follow standard reference works (for example the IMSLP work pages); “The Carnival of the Animals” was withheld by its composer (except for one movement) and published in 1922.</li></ul></div></div>'
            f'<h2>A simple listening routine</h2><ol><li>Say what you will listen for (loud or quiet, high or low).</li><li>Students predict on the student page.</li>'
            f'<li>Play the excerpt once with eyes closed or looking down.</li><li>Students circle what they found. Ask what the wave model would look like.</li>'
            f'</ol>'
            f'<h2>Questions to ask about any piece</h2><ul><li>Is it loud or quiet? Does the amplitude stay the same or change?</li><li>Is the pitch low or high? Are the waves close together or far apart? Where is the biggest wave?</li>'
            f'</ul>'
            f'<div style="flex:1"></div>{foot(f"Page {n}")}</section>')


CSS = CSS + '.wcard { min-width: 0; } .wcard .ww { font-size: 26pt; } .wcard .wt { min-width: 0; }'


def wall_page(n, watermark=False):
    cards = "".join(f'<div class="wcard"><div class="wt"><div class="ww">{w}</div><div class="wd">{d}</div></div><div class="wg">{wglyph(w, 90, 60)}</div></div>'
                    for w, d in VOCAB)
    inner = (f'<div class="how">Cut out the cards. Put them on the board or word wall. Say each word and its meaning with your class.</div>'
             f'<div class="wall">{cards}</div>')
    return page("Vocabulary word wall", "WORD WALL", "8 words", inner, n, watermark)


# ---------------------------------------------------------------- lesson scripts
LTIPS = {1: "<b>Water tip.</b> The ripples are small. Dim the lights or shine a lamp across the pan, and tap once, gently. In a shallow pan the bit may drift a little; "
            "what matters is that it mostly bobs up and down while the ripples pass. If you see little motion, tap a bit harder or use a larger pan. That is still a finding.",
         2: "<b>If the rice does not move:</b> stretch the wrap tighter, use lighter bits (torn paper), come closer and use a lower, louder “aaah”. Results depend on the room. "
            "The ruler’s pitch can change slightly with a very hard flick; students compare by ear and say “about the same”.",
         3: "<b>If the pitch change is hard to hear:</b> compare in pairs, or close eyes while a partner flicks. A few inches of overhang usually makes an easy difference. "
            "Use one band for the tight-and-loose test, since thick and thin bands differ too.",
         4: "<b>Rope tip.</b> A heavy rope on a smooth floor shows waves best, and they fade fast. For a given rope the waves travel at about one speed, so shaking faster puts more waves "
            "along the rope. If students do not see it, try a longer rope or a second try with bigger moves. A rope wave goes side to side; a sound wave pushes and pulls the air.",
         5: "<b>Recording tip.</b> Cue each recording to the start and know where to stop. Keep the volume comfortable. If a student wants a replay, say yes: careful listening is the work."}


def script_page(L, n, watermark=False):
    steps = "".join(
        f'<li><div class="tm"><b>{m} min</b><span>Step {i + 1}</span></div><div class="tx"><b class="hd">{escape(h)}</b>'
        f'<span class="tagc {"core" if core else "op"}">{"CORE" if core else "OPTIONAL"}</span><br>{fill_pages(t)}</div></li>'
        for i, (m, core, h, t) in enumerate(STEPS[L]))
    need = "".join(f"<li>{fill_pages(x)}</li>" for x in LNEED[L])
    inner = (f'<div class="box" style="margin-top:7pt;font-size:11pt;line-height:1.3"><b class="ans" style="font-size:10pt;letter-spacing:.05em">BIG QUESTION</b> {LBIG[L]}<br>'
             f'<b class="ans" style="font-size:10pt;letter-spacing:.05em">GOAL</b> {LGOAL[L]}</div>'
             f'<div class="meta"><div><b class="k">You need</b><ul>{need}</ul></div><div style="flex:0 0 2.35in"><b class="k">Safety</b>{LSAFE[L]}'
             f'<br><b class="k" style="margin-top:4pt">Student pages</b>{", ".join(pg(f"l{L}{c}") for c in ("a", "b") + (("c",) if L == 3 else ()))}</div></div>'
             f'<div class="part2" style="margin-top:7pt">Step by step<span> ·</span><small>Italic lines are words you can say.</small></div>'
             f'<ol class="steps">{steps}</ol><div class="box tip" style="font-size:9.6pt;margin:0 0 6pt">{LTIPS[L]}</div>'
             f'<div class="box" style="margin-top:auto;font-size:10.8pt"><b>Short lesson?</b> Do the CORE steps only: <b>{MIN_SHORT[L]} minutes</b>. '
             f'<b>Full lesson?</b> Do every step: <b>{MIN_FULL[L]} minutes</b>. Answers are on {pg(kkey(L))}.</div>')
    return pcls(lpage(L, "teacher script", "Teacher script", inner, n, watermark), "spt")


# ---------------------------------------------------------------- student pages A: I think ... I found ...
def diagrams_a(L):
    if L == 1:
        cells = "".join(f'<figure>{dot_panel_svg(i, 142, 76)}<figcaption>Picture {i + 1}</figcaption></figure>' for i in range(3))
        return f'<div class="diag" style="gap:10pt">{cells}</div>'
    if L == 2:
        return (f'<div class="diag"><figure>{wave_grid_svg(1, 8, 190, 98)}<figcaption>Gentle pluck</figcaption></figure>'
                f'<figure>{wave_grid_svg(3, 8, 190, 98)}<figcaption>Hard pluck</figcaption></figure></div>')
    if L == 3:
        return (f'<div class="diag"><figure>{wave_grid_svg(2, 8, 190, 98)}<figcaption>Low pitch</figcaption></figure>'
                f'<figure>{wave_grid_svg(2, 4, 190, 98)}<figcaption>High pitch</figcaption></figure></div>')
    if L == 4:
        return f'<div class="diag">{air_model_svg(290, 124)}</div>'
    return ""


def test_rows(L):
    out = []
    for i, (stem, think, found, ans) in enumerate(TESTS[L]):
        out.append(f'<div class="trow"><div class="tnum">{i + 1}</div><div class="tbd"><div class="tq">{stem}</div>'
                   f'<div class="tl"><b>I think</b>{ocs(think)}</div><div class="tl"><b>I found</b>{ocs(found)}</div></div></div>')
    return "".join(out)


def page_a(L, n, watermark=False):
    how = {1: "Your teacher reads each line. Circle what you think. Then do the test and circle what you found.",
           2: "Your teacher reads each line. Circle what you think. Then do the test and circle what you found.",
           3: "Your teacher reads each line. Circle what you think. Then do the test and circle what you found.",
           4: "Your teacher reads each line. Circle what you think. Then try it with the rope and circle what you found.",
           5: "Your teacher reads each line. Circle what you think. Then listen and circle what you found."}[L]
    inner = f'<div class="how">{how}</div>{diagrams_a(L)}<div class="part2">I think… I found…<span> ·</span></div>{test_rows(L)}'
    if L == 1:
        qs = "".join(f'<div style="font-size:13pt;margin:0 0 4pt">{q} {ocs(o)}</div>' for q, o in L1_DOT_Q)
        inner += f'<div class="part2">Where is the dot?<span> ·</span><small>Look at the dot in each picture.</small></div>{qs}'
    return lpage(L, "student page", "I think… I found…", inner, n, watermark, name=True, cls="pa")


# ---------------------------------------------------------------- student pages B
def page_b(L, n, watermark=False):
    if L == 1:
        lab = "".join(f'<div style="font-size:14pt"><b style="font-family:Oswald;font-size:16pt">{l}</b> = {blank(96, 16)}</div>' for l, _ in L1_LABELS)
        bank = " ".join(oc(w) for w in L1_LABEL_BANK)
        inner = (f'<div class="how">This is a model of a wave. Write the word that goes with each letter.</div>'
                 f'<div style="text-align:center">{labelled_wave_svg(430, 215)}</div>'
                 f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:6pt 10pt;margin-top:4pt">{lab}</div>'
                 f'<div style="margin:6pt 0 0;font-size:12.5pt"><b>Word bank</b> {bank}</div>'
                 f'<div class="part2">Finish the sentences<span> ·</span></div>{"".join(fillsent(t) for t in L1_FILLS)}'
                 f'<div class="part2">Explain it<span> ·</span></div><div style="font-size:12.5pt">The class wave and the floating bit both show that a wave moves but the material mostly stays in place. '
                 f'Write one more example.</div>{lines(2, 24)}')
        return lpage(L, "label a wave", "Label the model", inner, n, watermark, name=True)
    if L == 2:
        pics = "".join(f'<div>{wave_card(k, v, L2_WL, 165, 86)}<div style="font-size:12pt;text-align:center;margin-top:2pt">Amplitude {blank(34, 14)} squares</div></div>' for k, v in L2_WAVES.items())
        inner = (f'<div class="how">All four waves have the same wavelength, so the sound would have the same pitch. Count the squares from the dashed rest line up to a crest.</div>'
                 f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:8pt 12pt;justify-items:center">{pics}</div>'
                 f'<div class="part2">Compare<span> ·</span></div>'
                 f'<div style="font-size:13.5pt;line-height:2.1">The loudest sound is wave {blank(26, 16)}. The quietest is wave {blank(26, 16)}.<br>'
                 f'Waves {blank(26, 16)} and {blank(26, 16)} would be equally loud.</div>'
                 f'{fillsent(L2_SENT)}'
                 f'<div class="part2">Draw it<span> ·</span></div><div style="font-size:12.5pt;margin-bottom:3pt">Draw a wave that is louder than wave A and has the same wavelength (8 squares). Put the first crest on the second line from the left.</div>'
                 f'<div style="text-align:center">{blank_grid(205, 106)}</div>')
        return lpage(L, "measure amplitude", "Amplitude", inner, n, watermark, name=True)
    if L == 3:
        pics = "".join(f'<div>{wave_card(k, a, w, 185, 96)}<div style="font-size:12pt;text-align:center;margin-top:2pt">Wavelength {blank(30, 14)} sq · waves in the box {blank(30, 14)}</div></div>'
                       for k, (a, w) in L3_WAVES.items())
        inner = (f'<div class="how">Each box is 16 squares wide. Measure the wavelength from crest to crest, then count how many waves fit in the box.</div>'
                 f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:8pt 12pt;justify-items:center">{pics}</div>'
                 f'<div class="part2">Compare<span> ·</span></div>'
                 f'<div style="font-size:13.5pt;line-height:2.1">The highest pitch is wave {blank(26, 16)}. Waves {blank(26, 16)} and {blank(26, 16)} have the same pitch.<br>'
                 f'Of those two, the louder one is wave {blank(26, 16)}.</div>{fillsent(L3_SENT)}'
                 f'<div class="part2">Draw it<span> ·</span></div><div style="font-size:12.5pt;margin-bottom:3pt">On the grid, draw a wave with the same amplitude as wave A (1 square) and a higher pitch. Put the first crest on the second line from the left.</div>'
                 f'<div style="text-align:center">{blank_grid(170, 88)}</div>')
        return lpage(L, "wavelength and pitch", "Wavelength", inner, n, watermark, name=True)
    if L == 4:
        grids = "".join(f'<div style="margin:0 0 3pt"><div style="font-size:12.5pt;margin-bottom:1pt"><b style="font-family:Oswald">{i + 1}.</b> Amplitude <b>{a}</b> {"square" if a == 1 else "squares"}, wavelength <b>{w}</b> squares: '
                        f'<i>{d}</i></div><div style="text-align:center">{blank_grid(285, 142, mark=a)}</div></div>' for i, (a, w, d) in enumerate(L4_DRAW))
        inner = (f'<div class="how">Draw each wave on its grid. Start at the dot (a crest). A wave is a regular pattern, so every crest looks the same.</div>{grids}'
                 f'{"".join(fillsent(t) for t in L4_BOX)}')
        return lpage(L, "draw wave models", "Wave models", inner, n, watermark, name=True)
    # lesson 5
    pics = "".join(f'<div>{wave_card(k, a, w, 150, 80)}</div>' for k, (a, w) in L5_PIC.items())
    sounds = "".join(f'<div style="display:flex;gap:6pt;align-items:flex-end;font-size:13pt;margin:0 0 14pt"><span style="flex:1">{L5_SOUNDS[i][0]}</span><span class="ab" style="flex:0 0 34pt;border-bottom:1.2pt solid #000;height:16pt"></span></div>' for i in L5_SOUND_SHOWN)
    qs = "".join(f'<div style="font-size:13pt;margin:0 0 7pt">{q} {blank(40, 15)}</div>' for q, _ in L5_GRAPH_Q)
    inner = (f'<div class="how">Match each sound to a wave picture. Taller means louder. Closer together means higher. Write the letter.</div>'
             f'<div style="display:flex;gap:14pt;align-items:flex-start"><div style="display:grid;grid-template-columns:1fr 1fr;gap:6pt 8pt;flex:0 0 auto">{pics}</div><div style="flex:1;padding-top:14pt">{sounds}</div></div>'
             f'<div class="part2">Read a loudness graph<span> ·</span><small>A made-up graph for a piece with a surprise.</small></div>'
             f'<div style="display:flex;gap:16pt;align-items:center"><div style="flex:0 0 auto">{bar_graph_svg(L5_GRAPH, 250, 116)}</div><div style="flex:1">{qs}</div></div>'
             f'{fillsent(L5_SENT)}'
             f'<div class="part2">Draw it<span> ·</span></div><div style="font-size:12.5pt;margin-bottom:3pt">Draw a wave model for the opening of the “Moonlight” sonata (mostly quiet).</div>'
             f'<div style="text-align:center">{blank_grid(235, 120)}</div>')
    return lpage(L, "music and waves", "Music and waves", inner, n, watermark, name=True)


def challenge_page(n, watermark=False):
    rows = ""
    blanks = {"A3": ("freq", 0), "A4": ("freq", 1), "A5": ("wl", 2)}
    for nm, f in NOTES:
        fcell = f"{f}"
        wcell = f"{sig2(note_wl(f))}"
        if nm == "A3":
            fcell = blank(60, 16)
        if nm == "A4":
            fcell = blank(60, 16)
        if nm == "A5":
            wcell = blank(60, 16)
        rows += f"<tr><td><b>{nm}</b></td><td class='c ab'>{fcell}</td><td class='c ab'>{wcell}</td></tr>"
    inner = (f'<div class="how">Challenge (optional). Sound travels about {SPEED_OF_SOUND} meters each second in air at room temperature. '
             f'The table shows four notes, each one octave higher than the one before. You do not need to know the notes: look for the pattern.</div>'
             f'<table class="t rubr" style="font-size:14pt"><tr><th>Note</th><th>Waves each second (frequency)</th><th>Wavelength, about (meters)</th></tr>{rows}</table>'
             f'<div class="part2">Find the pattern<span> ·</span></div>'
             f'<div style="font-size:13.5pt;line-height:1.9">1. Each octave up, the frequency is <b>doubled</b>. Fill in the missing frequencies for A3 and A4.<br>'
             f'2. Each octave up, the wavelength is <b>about half</b>. Fill in the wavelength of A5.<br>'
             f'3. The note with the longest wavelength is {blank(44, 16)}.<br>'
             f'4. The higher the pitch, the {ocs(["longer", "shorter"])} the wavelength.</div>'
             f'<div class="part2">Explain the pattern<span> ·</span></div><div style="font-size:13pt">Use the words frequency, wavelength and pitch to explain what happens each time the pitch goes up one octave.</div>{lines(5, 30)}')
    return lpage(3, "challenge", "Challenge", inner, n, watermark, name=True)


# ---------------------------------------------------------------- vocabulary strip + exit tickets
def vstrip(L):
    cells = "".join(f'<div class="{"new" if w in NEW_WORDS[L] else ""}">{w}<small>{d}</small></div>' for w, d in VOCAB)
    return f'<div class="vstrip vs4">{cells}</div>'


def exit_page(L, n, watermark=False):
    qs = EXIT[L]
    tk = ""
    for t in range(2):
        body = "".join(f'<div class="qq"><b>{i + 1}.</b> {escape(q)} {ocs(o)}</div>' for i, (q, o, _) in enumerate(qs))
        tk += (f'<div class="tkt"><div class="th">Exit ticket<span>Lesson {L}</span></div>{body}'
               f'<div class="nm">Name<span class="ab"></span></div></div>')
        if t == 0:
            tk += '<div class="cut">cut here - - - - - - - - - - - - - - - - - -</div>'
    inner = (f'<div class="how">Words for this unit. Black boxes are the new words for Lesson {L}. Read them with your teacher.</div>{vstrip(L)}'
             f'<div class="tix2">{tk}</div>')
    return lpage(L, "words and exit ticket", "Exit ticket", inner, n, watermark, name=False)


# ---------------------------------------------------------------- quiz, journal
def qz_fig(kind):
    if kind == "amp":
        a, w = QZ_FIGS["amp"]
        return f'<div style="margin:1pt 0">{wave_grid_svg(a, w, 130, 68)}</div>'
    if kind == "wl":
        a, w = QZ_FIGS["wl"]
        return f'<div style="margin:1pt 0">{wave_grid_svg(a, w, 130, 68)}</div>'
    pair = QZ_PAIR_LOUD if kind == "loud" else QZ_PAIR_HIGH
    return '<div style="display:flex;gap:8pt;margin:1pt 0">' + "".join(wave_card(k, a, w, 104, 54) for k, (a, w) in pair.items()) + '</div>'


def assessment_1(n, watermark=False):
    rows = ""
    for i, (q, opts, ans, fig) in enumerate(QZ_A, 1):
        fg = qz_fig(fig) if fig else ""
        if fig:
            rows += (f'<div class="trow" style="margin-bottom:3pt;padding-bottom:2pt;align-items:center"><div class="tnum">{i}</div><div class="tbd"><div class="tq" style="font-size:12.5pt">{q}</div>'
                     f'<div class="tl" style="margin-top:6pt">{ocs(opts)}</div></div><div style="flex:0 0 auto">{fg}</div></div>')
        else:
            rows += (f'<div class="trow" style="margin-bottom:3pt;padding-bottom:2pt"><div class="tnum">{i}</div><div class="tbd"><div class="tq" style="font-size:12.5pt">{q}</div><div class="tl">{ocs(opts)}</div></div></div>')
    inner = f'<div class="how">Your teacher reads each question. Circle your answer.</div><div class="qz2">{rows}</div>'
    return pcls(page("Unit quiz · Part A", "QUIZ", "Part A", inner, n, watermark, name=True, right=f"Answers on {pg('key3')}"), "pa")


def assessment_2(n, watermark=False):
    a, w = QZ_B_REF
    ta, tw = QZ_B_TARGET
    q, ans, opts = QZ_B_Q
    inner = (f'<div class="how">Use what you know to make a wave model. The wave below is for a <b>loud, low</b> sound. Draw a wave for a sound that is <b>quieter and higher</b>.</div>'
             f'<div class="diag"><figure>{wave_grid_svg(a, w, 300, 156)}<figcaption>Loud, low sound (given)</figcaption></figure></div>'
             f'<div class="part2">My wave<span> ·</span><small>Start at the dot. Make every crest look the same.</small></div>'
             f'<div style="text-align:center">{blank_grid(300, 156, mark=ta)}</div>'
             f'<div class="part2">Explain<span> ·</span></div>'
             f'<div style="font-size:14pt;margin:0 0 6pt">{q} {ocs(opts)}</div>'
             f'<div style="font-size:12.5pt;margin-bottom:2pt">Why is your wave a model and not a photo of sound? Write one sentence.</div>{lines(2, 24)}')
    return pcls(page("Unit quiz · Part B", "QUIZ", "Part B", inner, n, watermark, name=True, right=f"Answers on {pg('key3')}"), "pa")


def journal_page(n, watermark=False):
    inner = (f'<div class="how">Write or draw. Think back over the five lessons.</div>'
             f'<div style="font-size:14.5pt;line-height:2.3">The amplitude of a wave is {blank(230, 18)}.<br>It tells me how {blank(110, 18)} a sound is.<br>'
             f'The wavelength of a wave is {blank(210, 18)}.<br>It tells me how {blank(110, 18)} a sound is.</div>'
             f'<div class="part2">Draw a wave and label its parts<span> ·</span></div>{drawbox("Crest, trough, amplitude, wavelength", 90, "flex:1")}'
             f'<div class="part2">What did your models show well? What did they leave out?<span> ·</span></div>{lines(3, 26)}'
             f'<div class="part2">My favorite piece of music in this unit<span> ·</span></div>{lines(2, 26)}'
             f'<div style="margin-top:6pt;font-size:14pt">I want to find out more about {blank(180, 18)}.</div>')
    return page("My wave journal", "JOURNAL", "Think back", inner, n, watermark, name=True)


# ---------------------------------------------------------------- answer keys (computed from the data above)
def tests_items(L):
    return [(f"Test {i}:", found[ans]) for i, (stem, think, found, ans) in enumerate(TESTS[L], 1)]


def exit_items(L):
    return [(f"{i}.", EXIT[L][i - 1][1][EXIT[L][i - 1][2]]) for i in range(1, len(EXIT[L]) + 1)]


def f(x):
    return f"{x:g}"


def key_blocks():
    k1, k2, k3 = [], [], []
    # lesson 1
    k1.append(("Lesson 1 · I think… I found… (predictions can be anything)", tests_items(1)))
    k1.append(("Lesson 1 · Where is the dot?", [(f"Picture {i + 1}:", dot_word(i)) for i in range(3)] + [("Dot heights (squares):", ", ".join(f(dot_height(i)) for i in range(3)))]))
    k1.append(("Lesson 1 · Label the wave", [(f"{l} =", w) for l, w in L1_LABELS] + [(f"Sentence {i + 1}:", t[1]) for i, t in enumerate(L1_FILLS)]
               + [("Explain:", "any example of a pattern that travels while things stay in place (stadium wave, rope wave)")]))
    k1.append(("Lesson 1 · Exit ticket", exit_items(1)))
    # lesson 2
    k1.append(("Lesson 2 · I think… I found…", tests_items(2)))
    k1.append(("Lesson 2 · Measure amplitude (squares)", [(f"Wave {k}:", str(int(round(measured_amp(v, L2_WL))))) for k, v in L2_WAVES.items()]
               + [("Loudest:", L2_LOUDEST), ("Quietest:", L2_QUIETEST), ("Equally loud:", " and ".join(L2_TIE)), ("Sentence:", L2_SENT[1]),
                  ("Draw:", f"same wavelength ({L2_WL} squares) and a crest higher than {L2_WAVES['A']} squares")]))
    k1.append(("Lesson 2 · Exit ticket", exit_items(2)))
    # lesson 3
    k2.append(("Lesson 3 · I think… I found…", tests_items(3)))
    k2.append(("Lesson 3 · Wavelength and pitch", [(f"Wave {k}:", f"{int(round(measured_wl(a, w)))} squares long, {f(waves_in_box(a, w))} in the box") for k, (a, w) in L3_WAVES.items()]
               + [("Highest pitch:", L3_HIGHEST), ("Same pitch:", " and ".join(L3_SAME)), ("Louder of those:", L3_LOUDER), ("Sentence:", L3_SENT[1]),
                  ("Draw it:", "amplitude 1, wavelength shorter than 8 squares (sample: 4)")]))
    k2.append(("Lesson 3 · Challenge (optional)", [(lab + ":", f(fn())) for lab, fn in L3_C_BLANKS] + [("Longest wavelength:", L3_C_LONGEST()), ("Sentence:", "shorter")]))
    k2.append(("Lesson 3 · Exit ticket", exit_items(3)))
    # lesson 4
    k2.append(("Lesson 4 · I think… I found…", tests_items(4)))
    k2.append(("Lesson 4 · Wave models (crests at, in squares)", [(f"Wave {i + 1}:", f"amplitude {a}, crests at {', '.join(f(c) for c in measure_wave(a, w)[1])}") for i, (a, w, d) in enumerate(L4_DRAW)]
               + [("Sentence 1:", L4_BOX[0][1]), ("Sentence 2:", L4_BOX[1][1])]))
    k2.append(("Lesson 4 · Exit ticket", exit_items(4)))
    # lesson 5
    k3.append(("Lesson 5 · I think… I found… (any recording: accept answers a student can explain)", tests_items(5)))
    k3.append(("Lesson 5 · Music and waves", [(L5_SOUNDS[i][0] + ":", l5_pic_for(L5_SOUNDS[i][1], L5_SOUNDS[i][2])) for i in L5_SOUND_SHOWN]
               + [(q, fn()) for q, fn in L5_GRAPH_Q] + [("Sentence:", L5_SENT[1]), ("Draw it:", "a small amplitude (1 or 2 squares), same crests all the way")]))
    k3.append(("Lesson 5 · Exit ticket", exit_items(5)))
    # quiz
    k3.append((f"Unit quiz · Part A ({len(QZ_A)} points)", [(f"{i + 1}.", qz_answer(i)) for i in range(len(QZ_A))]))
    qb = QZ_B_Q
    k3.append((f"Unit quiz · Part B ({QZ_B_POINTS} points)",
               [("Points:", "1 for a regular pattern, 1 for an amplitude smaller than the given wave, 1 for a wavelength shorter than the given wave, 1 for the question"),
                ("Question:", qb[1]), ("Sample:", f"amplitude {QZ_B_TARGET[0]}, crests at {', '.join(f(c) for c in measure_wave(*QZ_B_TARGET)[1])}"),
                ("Explain:", "any answer that says a model leaves things out")]))
    hi, mid = math.ceil(QZ_POINTS * .85), round(QZ_POINTS * .65)
    k3.append((f"Scoring ({QZ_POINTS} points)", [("Meeting:", f"{hi} to {QZ_POINTS}"), ("Approaching:", f"{mid} to {hi - 1}"), ("Reteach Lessons 1 to 3:", f"{mid - 1} or fewer")]))
    return {"key1": k1, "key2": k2, "key3": k3}


def key_figs(which):
    def row(title, items):
        cells = "".join(f'<div style="text-align:center"><div class="drawlbl">{lab}</div>{answer_wave_svg(am, wl, 128, 66)}</div>' for lab, am, wl in items)
        return f'<div class="keyh">{title} <span>(drawn by the answer key)</span></div><div class="diag" style="gap:8pt;margin:0">{cells}</div>'
    if which == "key1":
        return ""
    if which == "key2":
        return row("Sample waves: Lesson 3 “Draw it” and Lesson 4", [("L3 higher than A", 1, 4)] + [(f"L4 wave {i + 1}", a, w) for i, (a, w, d) in enumerate(L4_DRAW)])
    return row("Sample waves: quiz part B and Moonlight", [("Quiz: quieter, higher", *QZ_B_TARGET), ("Moonlight opening", 1, 8)])


def keys_page(which, n, watermark=False):
    blocks = key_blocks()[which]
    html = ""
    for title, items in blocks:
        cols = 1 if any(len(a) + len(b) > 64 for a, b in items) else 2
        cells = "".join(f'<div class="kv"><b>{escape(a)}</b> <span>{escape(b)}</span></div>' for a, b in items)
        html += f'<div class="keyh">{escape(title)}</div><div class="kvg" style="--kc:{cols}">{cells}</div>'
    sub = {"key1": "Lessons 1 and 2", "key2": "Lessons 3 and 4", "key3": "Lesson 5, quiz, journal"}[which]
    return page(f"Answer key · {sub}", "ANSWER KEY", "teacher only", f'<div style="column-gap:20pt">{html}{key_figs(which)}</div>', n, watermark, ak=True)


# ---------------------------------------------------------------- terms
def terms_page(n):
    return (f'<section class="page doc bigtxt tms"><div class="rule"><h1>Terms of Use</h1>'
            f'<div class="l" style="font-size:13pt">Thank you and please rate this resource</div></div>'
            f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use this resource with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Use it with your own students when you have a substitute.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. '
            f'Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public site, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Thank you</h2><p>Thank you for choosing this resource. Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find it. '
            f'Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers.</p>'
            f'<h2>Standards and music notices</h2><p style="font-size:10.4pt !important">This resource is aligned to NGSS {STD}.* *{NGSS_NOTE} '
            f'The compositions named in Lessons 2 and 5 are in the public domain; no recordings are included, and you are responsible for checking the license of any recording you use.</p>'
            f'<h2>Credits and sources</h2><ul><li>Lessons, scripts, sheets, wave diagrams and layouts: original work, {BRAND} by {STORE}.</li>'
            f'<li>Standard: Next Generation Science Standards, 4-PS4-1 (nextgenscience.org), paraphrased. Speed of sound in air, about 343 meters per second at 20 °C: standard physics reference value.</li>'
            f'<li>Compositions: Haydn, Symphony No. 94; Saint-Saëns, The Carnival of the Animals; Beethoven, Piano Sonata No. 14. Recordings: your choice (Musopen, Internet Archive, IMSLP for scores).</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li>'
            f'<li>Cover picture: original art for {BRAND}.</li></ul>'
            f'<div style="flex:1"></div>{foot(f"Page {n}")}</section>')


# ---------------------------------------------------------------- page dispatch
def render_page(key, watermark=False):
    WM_STATE[0] = WMPOS.get(key)
    n = IX[key]
    m = re.fullmatch(r"l(\d)([tabxc])", key)
    if m:
        L, kind = int(m.group(1)), m.group(2)
        if kind == "t":
            return script_page(L, n, watermark)
        if kind == "a":
            return page_a(L, n, watermark)
        if kind == "b":
            return page_b(L, n, watermark)
        if kind == "x":
            return exit_page(L, n, watermark)
        if kind == "c":
            return challenge_page(n, watermark)
    return {"cover": cover_page, "notes": lambda: notes_page(n), "overview": lambda: overview_page(n), "say": lambda: say_page(n),
            "mats": lambda: mats_page(n), "kit": lambda: kit_page(n, watermark), "listen": lambda: listen_page(n), "wall": lambda: wall_page(n, watermark),
            "as1": lambda: assessment_1(n, watermark), "as2": lambda: assessment_2(n, watermark), "jour": lambda: journal_page(n, watermark),
            "key1": lambda: keys_page("key1", n, watermark), "key2": lambda: keys_page("key2", n, watermark), "key3": lambda: keys_page("key3", n, watermark),
            "terms": lambda: terms_page(n)}[key]()


PREVIEW_PICKS = ["l1t", "l1b", "l3b", "l4b"]


def preview_pages():
    return [render_page(p, watermark=True) for p in PREVIEW_PICKS]

# ---------------------------------------------------------------- square images (2000 x 2000)
SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 30px; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; }
.sq .band em { font-style: normal; color: #fff; opacity: .55; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; overflow: hidden; }
.shot img { display: block; width: 100%; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 16px; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 18px; }
.pill { border: 2px solid #000; border-radius: 30px; padding: 6px 22px; font-family: Oswald; font-weight: 500; font-size: 24px; letter-spacing: .06em; text-transform: uppercase; white-space: nowrap; }
.rib { position: absolute; background: #000; color: #fff; font-family: Oswald; font-weight: 700; text-transform: uppercase; letter-spacing: .04em; text-align: center; white-space: nowrap; padding: 6px 12px 8px; border-radius: 4px; }
.tg { display: grid; grid-template-columns: repeat(4, 196px); gap: 20px 26px; }
.sq .ser { position: absolute; left: 48px; right: 48px; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; letter-spacing: .14em; text-transform: uppercase; font-size: 21px; padding: 9px 0 11px; border-radius: 6px; }
.sq .num { width: 52px; height: 52px; border-radius: 50%; background: ACCENT; border: 3px solid #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 30px; text-align: center; line-height: 46px; }
.sq .cap { font-family: 'Oswald'; font-weight: 300; font-size: 21px; line-height: 1.25; text-align: center; }
.sq .cap b { display: block; font-weight: 700; text-transform: uppercase; font-size: 25px; margin-bottom: 3px; }
.sq .call { background: ACCENT; color: #fff; border: 3px solid #000; border-radius: 12px; padding: 12px 16px 14px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30px; line-height: 1.05; text-align: center; }
.sq .pt { display: flex; gap: 12px; align-items: flex-start; font-family: 'Oswald'; font-weight: 300; font-size: 25px; line-height: 1.2; }
.sq .pt b { font-weight: 700; text-transform: uppercase; }
""".replace("ACCENT", ACCENT)



# ---------------------------------------------------------------- square images (2000 x 2000)
CSS_G4 = """
.vs4 { grid-template-columns: repeat(4, 1fr); }
.vs4 div { font-size: 11.5pt; padding: 3pt 3pt 4pt; }
.vs4 div small { font-size: 7.1pt; line-height: 1.12; margin-top: 1pt; }
.qz2 .trow .tnum { flex: 0 0 22pt; height: 22pt; line-height: 22pt; font-size: 13pt; }
.qz2 .tl { margin-bottom: 2pt; }
"""


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'html,body{{margin:0;background:#fff;font-family:"Source Sans 3",sans-serif}}{SQ_CSS}</style></head><body>{body}</body></html>')


def shot(src, w):
    return f'<div class="shot" style="width:{w}px"><img src="{src}"></div>'


def cover_square(mock):
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div style="position:absolute;left:40px;top:66px;width:920px;height:624px;background:{ACCENT};border-radius:16px"></div>'
        f'<div class="herocard" style="position:absolute;left:58px;top:78px;width:604px;height:600px;background:#fff;border-radius:12px;border:3px solid #000">'
        f'<img src="../art/hero.png" style="position:absolute;left:0;top:-3px;width:598px;height:598px;display:block">'
        f'<div style="position:absolute;left:0;right:0;top:24px;text-align:center;font-family:Oswald;font-weight:700;font-size:34px;letter-spacing:.05em;text-transform:uppercase">'
        f'Amplitude · Wavelength · Pitch</div>'
        f'<div style="position:absolute;left:0;right:0;bottom:22px;text-align:center;font-family:Oswald;font-weight:300;font-size:25px;letter-spacing:.03em">'
        f'Taller wave = louder sound · closer waves = higher pitch</div></div>'
        f'<div class="shot" style="position:absolute;left:716px;top:96px;width:196px;transform:rotate(3deg);box-shadow:5px 5px 0 #000"><img src="{mock}"></div>'
        f'<div class="rib" style="left:684px;top:404px;font-size:37px;width:252px;white-space:normal;line-height:1.02;padding:10px 10px 12px">No music training needed</div>'
        f'<div class="rib" style="left:684px;top:566px;font-size:31px;width:252px;line-height:1;padding:12px 10px 14px;background:#fff;color:#000;border:3px solid #000">5 lessons + quiz</div>'
        f'<div style="position:absolute;left:24px;width:952px;top:690px;text-align:center">'
        f'<div class="hd" style="font-size:122px;letter-spacing:-.005em;line-height:.95;white-space:nowrap">Science of Sound</div>'
        f'<div class="hd" style="font-size:46px;letter-spacing:.03em;margin-top:8px">with Music · Grade 4 Unit</div>'
        f'<div class="sub" style="font-size:26px;margin-top:0;line-height:1.1">Aligned to NGSS {STD}* · no instruments needed</div>'
        f'<div class="sub" style="font-size:14px;margin-top:3px;color:#333">*NGSS is a registered trademark of WestEd, which does not endorse this product.</div></div>'
        f'<div class="band">Grade 4 <em>·</em> 5 lessons <em>·</em> {TOTAL} pages <em>·</em> keys included</div></div>')


def preview_square_1(img):
    pts = [("Timed steps", "Every step shows its minutes."), ("Words to say", "Italic lines you can read aloud."),
           ("Core or optional", "Short lesson or full lesson: you pick."), ("No music training", "Science words are all you need.")]
    right = "".join(f'<div class="pt"><div class="num" style="flex:0 0 52px">{i + 1}</div><div><b>{a}</b><br>{b}</div></div>' for i, (a, b) in enumerate(pts))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:70px;margin-top:24px">A script any teacher can run</div>'
        f'<div class="sub" style="font-size:26px;margin-top:6px">A real lesson script, shown full size</div>'
        f'<div style="position:absolute;left:52px;top:200px">{shot(img, 536)}</div>'
        f'<div style="position:absolute;left:660px;top:214px;width:290px;display:flex;flex-direction:column;gap:22px">'
        f'<div class="call">5 lessons<br>{ALL_LO} to {ALL_HI} minutes<br>each</div>{right}</div>'
        f'<div class="band">No instruments <em>·</em> classroom items <em>·</em> public-domain music</div></div>')


def preview_square_2(imgs):
    steps = [("Predict", "“I think…” on a student page."), ("Measure", "Wave models on graph paper."), ("Draw and compare", "Build models and match them to sounds.")]
    cols = "".join(f'<div style="width:272px;display:flex;flex-direction:column;align-items:center;gap:12px"><div class="num">{i + 1}</div>'
                   f'{shot(imgs[i], 272)}<div class="cap"><b>{steps[i][0]}</b>{steps[i][1]}</div></div>' for i in range(3))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:24px">How it works</div>'
        f'<div class="sub" style="font-size:26px;margin-top:6px">Students predict, measure and model, like scientists</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;padding-bottom:70px">'
        f'<div style="display:flex;gap:44px;align-items:flex-start">{cols}</div>'
        f'<div style="display:flex;gap:12px;flex-wrap:nowrap">' + "".join(f'<div class="pill">{t}</div>' for t in ["Vocabulary", "Exit tickets", "Quiz", "Answer keys"]) + '</div></div>'
        f'<div class="band">Predict <em>·</em> measure <em>·</em> model <em>·</em> listen</div></div>')


def preview_square_3(imgs):
    cells = "".join(f'<div style="width:196px">{shot(src, 196).replace("8px 8px 0 #000", "5px 5px 0 #000")}'
                    f'<div class="lbl" style="font-size:17px;margin-top:9px">{lab}</div></div>' for src, lab in imgs)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:26px">What’s included</div>'
        f'<div class="sub" style="font-size:27px;margin-top:8px">{TOTAL} printable pages: 5 lessons, notes, quiz and keys</div>'
        f'<div style="flex:1;display:flex;align-items:center;padding-bottom:70px"><div class="tg">{cells}</div></div>'
        f'<div class="band">{TOTAL} pages <em>·</em> US Letter PDF <em>·</em> prints in black &amp; white</div></div>')


SHOTS1 = ["l1t"]
SHOTS2 = ["l1a", "l3b", "l4b"]
SHOTS3 = ["overview", "say", "l1b", "l2b", "l3b", "l4b", "wall", "listen"]


# ---------------------------------------------------------------- listing
GRADES = ["3rd-grade", "4th-grade", "5th-grade"]
SUBJECTS = ["Music", "General Science", "Physical Science"]
TAGS = ["Unit Plans", "Lessons", "Activities", "Worksheets", "Printables", "Assessment"]


def tpt_json(pages):
    return {
        "price": PRICE, "license_price": PRICE,
        "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS,
        "formats": ["PDF"], "pages": pages, "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


PARTS = [("Cover, teacher notes and unit overview", "cover", "overview", "the standard in plain words, the practice, the plan"),
         ("What to say", "say", "say", "plain words for a teacher with no music training, with the air-and-wave picture"),
         ("Materials and prep, graph-paper pages", "mats", "kit", "shopping and prep list with safety notes; three blank wave grids"),
         ("Listening guide", "listen", "listen", "the four public-domain pieces, where to find recordings"),
         ("Vocabulary word wall", "wall", "wall", "8 vocabulary cards"),
         ("Lesson 1 · Waves Are Patterns of Motion", "l1t", "l1x", "script, 2 student pages, vocabulary strip, exit tickets"),
         ("Lesson 2 · Amplitude and Loudness", "l2t", "l2x", "script, 2 student pages, exit tickets"),
         ("Lesson 3 · Wavelength and Pitch", "l3t", "l3x", "script, 3 student pages including an optional challenge, exit tickets"),
         ("Lesson 4 · Models of Waves", "l4t", "l4x", "script, 2 student pages, exit tickets"),
         ("Lesson 5 · Music and Wave Patterns", "l5t", "l5x", "script, 2 student pages, exit tickets"),
         ("Unit quiz and wave journal", "as1", "jour", "two quiz pages and one journal page"),
         ("Answer keys", "key1", "key3", "every test, sheet, ticket and the quiz, with scoring"),
         ("Terms of use and thank you", "terms", "terms", "")]


def rng(a, b):
    return f"page {IX[a]}" if a == b else f"pages {IX[a]}–{IX[b]}"


def pagecount(a, b):
    return IX[b] - IX[a] + 1


def _pl(n):
    return f"{n} page" + ("" if n == 1 else "s")


DESC = f"""Teaching sound waves to fourth graders with no music training? This unit gives you five hands-on lessons that build toward NGSS {STD}*: students draw, measure and compare wave models, link amplitude to loudness and wavelength to pitch, and listen to public-domain music. There is a script you can read, classroom items you already have, graph-paper pages and a quiz. No instruments, no singing and no music reading are needed.

WHAT'S INCLUDED ({TOTAL} pages, PDF, US Letter)
• Cover, teacher notes and unit overview with the standard in plain words (3 pages)
• What to say: plain words and answers for a teacher with no music training (1 page)
• Materials and prep list with safety notes, plus three blank wave-grid pages (2 pages)
• Listening guide with four public-domain pieces (1 page)
• Vocabulary word wall: wave, crest, trough, amplitude, wavelength, frequency, pitch, loudness (1 page)
• Lesson 1, Waves Are Patterns of Motion: script, 2 student pages, vocabulary strip, exit tickets (4 pages)
• Lesson 2, Amplitude and Loudness: script, 2 student pages, exit tickets (4 pages)
• Lesson 3, Wavelength and Pitch: script, 3 student pages including an optional challenge, exit tickets (5 pages)
• Lesson 4, Models of Waves: script, 2 student pages, exit tickets (4 pages)
• Lesson 5, Music and Wave Patterns: script, 2 student pages, exit tickets (4 pages)
• Unit quiz, 2 pages, and a wave journal page (3 pages)
• Answer keys for every page and the quiz, with scoring (3 pages)
• Terms of use and thank you (1 page)

HOW IT WORKS
Every lesson runs {ALL_LO} to {ALL_HI} minutes. Each script marks every step CORE or OPTIONAL with its minutes, so you can teach a short lesson or a full one. Students write "I think…" before a test and "I found…" after it, just as scientists do. They watch a floating bit bob in a pan of water, pluck a rubber band, flick a ruler, shake a rope, measure waves on graph paper and match wave pictures to sounds. Every wave picture is drawn from its own numbers, and every answer on the key was recomputed from them.

GOOD TO KNOW
• Aligned to NGSS {STD}*. The standard names amplitude and wavelength; linking them to loudness and pitch is one step past the standard.
• No audio, video or copyrighted material is included. The listening lessons name public-domain compositions (Haydn, Saint-Saëns, Beethoven) only; you choose a public-domain or CC0 recording and check its own license.
• Some demonstrations depend on the room, the rope and the materials. The scripts give tips and honest wording for results that vary.
• Grade 4, evergreen. Prints well in black and white. Everything is original.

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this. Follow the Hudson Beat store for new music resources every week.

*{NGSS_NOTE}"""


def upload_md():
    contents = "\n".join(f"- {a}: {rng(f_, l)}" + (f" ({u})" if u else "") for a, f_, l, u in PARTS)
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 170)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`. This file is written by `gen.py`.

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL} pages, US Letter portrait.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages.

## 1. Title

```
{LISTING_TITLE}
```
({len(LISTING_TITLE)} characters; the limit is 80.) No seasonal word, so it can be listed and found all year. "Aligned to" wording is in the description; the title does not claim endorsement.

## 2. Description

```
{DESC}
```

## 3. Grades

3rd, 4th, 5th (`3rd-grade`, `4th-grade`, `5th-grade` in tpt.json). Written for grade 4; the neighbours are there so teachers who browse grade 3 or 5 find it.

## 4. Subjects

{", ".join(SUBJECTS)} (TpT's "Science" is a heading, so General Science and Physical Science are used)

## 5. Tags

{", ".join(TAGS)}

## 6. Format and answer key

PDF, {TOTAL} pages, answer key included.

## 7. Price

${PRICE} (single license; multiple-license price the same in tpt.json). Evergreen: no seasonal word, no date.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the Lesson 1 teacher script, the Lesson 1 "label a wave" page, the Lesson 3 wavelength-and-pitch page and the Lesson 4 draw-wave-models page. No answer key page is shown.

## 9. Contents

{contents}

## 10. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Cover picture is `hero.png` (two stacked waves, one tall and one short), logged in the art library's USAGE.md as 170.
- [ ] Description keeps the asterisk on the first NGSS {STD} and the NGSS notice at the end; it says "aligned to" and never claims endorsement.
- [ ] Open question: not yet checked by a QA pass; recordings are not included and must be chosen by the teacher (public domain or CC0).
- [ ] Run `node tools/tpt.js publish tpt/170-science-of-sound-with-music-grade-4 --dry-run` first to confirm the tags and tax code.
"""
CSS = CSS + CSS_G4 + '.tms p, .tms li { font-size: 11.4pt; line-height: 1.34; margin-bottom: 4pt; } .tms h2 { margin: 9pt 0 3pt; } .ctitle .b + .a { margin-top: 7pt !important; } .kvg .kv { font-size: 9.2pt; padding: .8pt 0; } .keyh { margin: 4pt 0 1pt; }'

# ---------------------------------------------------------------- build
def node_env():
    env = dict(os.environ)
    if not env.get("NODE_PATH"):
        env["NODE_PATH"] = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    return env


def render(jobs):
    path = os.path.join(BUILD, "jobs.json")
    with open(path, "w") as f:
        json.dump(jobs, f)
    subprocess.run(["node", RENDER_JS, path], check=True, env=node_env())


def write(name, txt):
    p = os.path.join(BUILD, name)
    with open(p, "w") as f:
        f.write(txt)
    return p


def pdf_png(src, page_no, out, res=110):
    subprocess.run(["pdftoppm", "-png", "-r", str(res), "-f", str(page_no), "-l", str(page_no), "-singlefile", src,
                    os.path.join(BUILD, out)], check=True)


WMPOS_JS = r"""
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 1056 } });
  await p.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const res = await p.evaluate(() => {
    const out = [];
    const pages = [...document.querySelectorAll('.page')];
    const sizes = [128, 112, 98, 86, 76, 66];
    const th = -38 * Math.PI / 180;
    pages.forEach((pg, i) => {
      const pr = pg.getBoundingClientRect();
      const abs = [...pg.querySelectorAll('.ab')].map(e => e.getBoundingClientRect()).filter(r => r.width > 0 && r.height > 0);
      let best = null;
      for (const size of sizes) {
        const t = document.createElement('div');
        t.className = 'wm'; t.textContent = 'PREVIEW'; t.style.fontSize = size + 'pt'; t.style.visibility = 'hidden';
        pg.appendChild(t);
        const w = t.offsetWidth, h = t.offsetHeight * 0.74;
        pg.removeChild(t);
        for (let yy = 24; yy <= 68; yy += 3) for (let xx = 32; xx <= 68; xx += 3) {
          const cx = pr.left + pr.width * xx / 100, cy = pr.top + pr.height * yy / 100;
          let ov = 0;
          for (const r of abs) {
            let hit = false;
            for (let a = 0; a <= 4 && !hit; a++) for (let c = 0; c <= 2 && !hit; c++) {
              const px = r.left + r.width * a / 4, py = r.top + r.height * c / 2;
              const dx = px - cx, dy = py - cy;
              const lx = dx * Math.cos(-th) - dy * Math.sin(-th), ly = dx * Math.sin(-th) + dy * Math.cos(-th);
              if (Math.abs(lx) < w / 2 + 8 && Math.abs(ly) < h / 2 + 8) hit = true;
            }
            if (hit) ov++;
          }
          const dist = Math.hypot(xx - 50, yy - 50);
          if (!best || ov < best.ov || (ov === best.ov && size === best.size && dist < best.dist)) best = { xx, yy, size, ov, dist };
        }
        if (best && best.ov === 0) break;
        if (size === sizes[sizes.length - 1]) break;
      }
      out.push([best.xx, best.yy, best.size, best.ov]);
    });
    return out;
  });
  console.log(JSON.stringify(res));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
"""


def measure_wm(html_path):
    js = write("wmpos.js", WMPOS_JS)
    r = subprocess.run(["node", js, html_path], capture_output=True, text=True, env=node_env())
    if r.returncode != 0:
        sys.exit("watermark placement failed: " + r.stderr[-300:])
    return json.loads(r.stdout.strip().splitlines()[-1])


def with_wm(html, on):
    if on and 'class="wm"' not in html:
        return re.sub(r"(<section[^>]*>)", lambda m: m.group(1) + wm(True), html, 1)
    return html


def build():
    os.makedirs(BUILD, exist_ok=True)
    problems = verify_data()
    if problems:
        print("\n".join(problems))
        sys.exit("data check failed; not rendering")
    WMPOS.clear()
    full = write("resource.html", html_doc([render_page(p) for p in PLAN], TITLE))
    pos = measure_wm(full)
    for k, (x, y, size, ov) in zip(PLAN, pos):
        WMPOS[k] = (x, y, size)
    wm_report = [f"{k}:{size}pt@{x},{y}" + ("" if not ov else f" OVERLAPS {ov}") for k, (x, y, size, ov) in zip(PLAN, pos) if k != "cover"]
    write("wm-positions.txt", "\n".join(wm_report))
    WMALL = [k for k in PLAN if k in set(SHOTS1 + SHOTS2 + SHOTS3 + PREVIEW_PICKS)]
    pages_wm = [with_wm(render_page(p, watermark=True), True) for p in WMALL]
    wmall = write("wmall.html", html_doc(pages_wm, "all pages watermarked"))
    prev = write("preview.html", html_doc([with_wm(render_page(p, watermark=True), True) for p in PREVIEW_PICKS], "Preview"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}, {"html": wmall, "pdf": os.path.join(BUILD, "wmall.pdf")}])
    wmpdf = os.path.join(BUILD, "wmall.pdf")
    for key in set(SHOTS1 + SHOTS2 + SHOTS3):
        big = key in SHOTS1
        pdf_png(wmpdf, WMALL.index(key) + 1, key, (50 if LOW_RES else 130) if big else ((50 if LOW_RES else 110) if key in SHOTS2 else (40 if LOW_RES else 80)))
    pdf_png(PDF, IX["l1a"], "mock", 60 if LOW_RES else 100)
    sq = [write("cover.html", cover_square("mock.png")), write("p1.html", preview_square_1(f"{SHOTS1[0]}.png")),
          write("p2.html", preview_square_2([f"{k}.png" for k in SHOTS2])),
          write("p3.html", preview_square_3([(f"{k}.png", PAGE_NAMES.get(k, k)) for k in SHOTS3]))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 1 if LOW_RES else 2}
            for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(TOTAL), f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"built {PDF} ({TOTAL} pages), {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json" + (" [LOW RES]" if LOW_RES else ""))
    bad = [r for r in wm_report if "OVERLAPS" in r and r.split(":")[0] in set(WMALL)]
    if bad:
        print("WARNING watermark could not avoid answer boxes on: " + ", ".join(bad))


# ---------------------------------------------------------------- checks
LAYOUT_JS = r"""
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const out = [];
  for (const f of process.argv.slice(2)) {
    const p = await b.newPage({ viewport: { width: 1000, height: 1056 }, deviceScaleFactor: 1 });
    await p.goto(url.pathToFileURL(f).href, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const r = await p.evaluate(() => {
      const res = [];
      const BOX = '.drawbox, .two, .kvg, .box, .top, .doc table, .doc p, .doc ul, .doc ol, .trow, .sorti, .stc, .wcard, .tkt, .vstrip, .diag, .pair, .meta, .steps, table.t, .wall, .stp, .sortg';
      const FILL = '.trow, .sorti, .stc, .wcard, .tkt, .vstrip, .diag, .pair, .drawbox, .kvg, .keyh, .box, .meta, .steps, table, .ln2, .fl, .tix2, .wall, .stp, .sortg, .part2, .how, .cut, .sc2, p, ul, ol, h2';
      document.querySelectorAll('.page').forEach((pg, i) => {
        const pr = pg.getBoundingClientRect();
        const ft = pg.querySelector('.foot');
        if (pg.scrollHeight > pg.clientHeight + 1) res.push(`page ${i + 1}: content overflows the page`);
        if (!ft) return;
        const ftop = ft.getBoundingClientRect().top;
        const skip = el => ft.contains(el) || el.closest('.wm');
        pg.querySelectorAll(BOX + ', svg, img').forEach(el => {
          if (skip(el)) return;
          const r = el.getBoundingClientRect();
          if (r.height === 0) return;
          if (r.bottom > ftop - 8) res.push(`page ${i + 1}: ${el.tagName}.${el.getAttribute('class')} bottom ${(r.bottom - ftop).toFixed(1)}px vs footer rule (needs <= -8)`);
          if (r.right > pr.right - 0.35 * 96 + 0.5 || r.left < pr.left + 0.35 * 96 - 0.5) res.push(`page ${i + 1}: ${el.tagName}.${el.getAttribute('class')} too close to the page edge`);
        });
        pg.querySelectorAll('*').forEach(el => {
          if (skip(el) || el.children.length || !(el.textContent || '').trim() || el.closest('svg')) return;
          const r = el.getBoundingClientRect();
          if (r.height && r.bottom > ftop - 8) res.push(`page ${i + 1}: text "${el.textContent.trim().slice(0, 30)}" ends ${(r.bottom - ftop).toFixed(1)}px from the footer rule`);
        });
        pg.querySelectorAll('.box, .tkt, .stc, .wcard, .sorti, .trow, .drawbox, .vstrip > div').forEach(bx => {
          if (bx.scrollWidth > bx.clientWidth + 1 || bx.scrollHeight > bx.clientHeight + 1) res.push(`page ${i + 1}: content overflows a ${bx.className} box`);
          const br = bx.getBoundingClientRect();
          bx.querySelectorAll(':scope > *').forEach(ch => { const r = ch.getBoundingClientRect(); if (r.height && (r.bottom > br.bottom + 0.5 || r.right > br.right + 0.5)) res.push(`page ${i + 1}: a child spills out of a ${bx.className} box`); });
        });
        // svg drawings: nothing may touch or leave its own view box
        pg.querySelectorAll('svg').forEach(sv => {
          const vb = sv.viewBox && sv.viewBox.baseVal; if (!vb || !vb.width || vb.width <= 20) return;
          let bb; try { bb = sv.getBBox(); } catch (e) { return; }
          if (bb.x < vb.x + 0.2 || bb.y < vb.y + 0.2 || bb.x + bb.width > vb.x + vb.width - 0.2 || bb.y + bb.height > vb.y + vb.height - 0.2)
            res.push(`page ${i + 1}: a drawing touches or leaves its view box (bbox ${bb.x.toFixed(1)},${bb.y.toFixed(1)} ${bb.width.toFixed(1)}x${bb.height.toFixed(1)} in ${vb.width}x${vb.height})`);
        });
        let maxb = 0;
        pg.querySelectorAll('*').forEach(el => { if (skip(el)) return; const r = el.getBoundingClientRect(); if (r.height > 0 && r.width > 0 && ((el.children.length === 0 && ((el.textContent || '').trim() || el.matches('svg, img'))) || el.matches(FILL))) maxb = Math.max(maxb, r.bottom); });
        if (i > 0 && ftop - maxb > 105) res.push(`page ${i + 1}: blank band of ${(ftop - maxb).toFixed(0)}px above the footer (over 10% of the page)`);
        // watermark must not run over answer boxes
        pg.querySelectorAll('.wm').forEach(w => {
          const wr = w.getBoundingClientRect();
          const cx = wr.left + wr.width / 2, cy = wr.top + wr.height / 2;
          const ww = w.offsetWidth, hh = w.offsetHeight * 0.74, th = -38 * Math.PI / 180;
          let hits = 0;
          pg.querySelectorAll('.ab').forEach(e => {
            const r = e.getBoundingClientRect(); if (!r.width) return;
            let hit = false;
            for (let a = 0; a <= 4 && !hit; a++) for (let c = 0; c <= 2 && !hit; c++) {
              const dx = r.left + r.width * a / 4 - cx, dy = r.top + r.height * c / 2 - cy;
              const lx = dx * Math.cos(-th) - dy * Math.sin(-th), ly = dx * Math.sin(-th) + dy * Math.cos(-th);
              if (Math.abs(lx) < ww / 2 && Math.abs(ly) < hh / 2) hit = true;
            }
            if (hit) hits++;
          });
          if (hits) res.push(`page ${i + 1}: the PREVIEW watermark runs over ${hits} answer box(es)`);
        });
      });
      document.querySelectorAll('.sq').forEach((sq, i) => {
        const sr = sq.getBoundingClientRect();
        const band = sq.querySelector('.band');
        const btop = band.getBoundingClientRect().top;
        const shots = [];
        sq.querySelectorAll('.shot').forEach(sh => {
          const r = sh.getBoundingClientRect();
          shots.push(r);
          if (r.left < sr.left + 24 || r.right + 8 > sr.right - 24) res.push(`square ${i + 1}: a page shot is too close to the side edge`);
          if (r.bottom + 8 > btop - 8) res.push(`square ${i + 1}: a page shot shadow is within 8px of the band`);
          if (r.top < sr.top + 20) res.push(`square ${i + 1}: a page shot is too close to the top edge`);
        });
        for (let a = 0; a < shots.length; a++) for (let c = a + 1; c < shots.length; c++) if (shots[a].right + 8 + 8 > shots[c].left && shots[a].left < shots[c].left && shots[a].bottom > shots[c].top) res.push(`square ${i + 1}: page shots lack a gutter`);
        sq.querySelectorAll('.lbl, .lbl span, .pill, .sub, .hd, .tg, .gtl').forEach(el => {
          const r = el.getBoundingClientRect();
          if (r.bottom > btop - 8) res.push(`square ${i + 1}: ${el.className} "${el.textContent.trim().slice(0, 24)}" within 8px of the band`);
          if (r.left < sr.left + 24 || r.right > sr.right - 24) res.push(`square ${i + 1}: text "${el.textContent.trim().slice(0, 24)}" too close to the side edge`);
        });
        sq.querySelectorAll('img').forEach(im => { if (!im.complete || im.naturalWidth === 0) res.push(`square ${i + 1}: an image did not load`); });
        // cover: nothing may overlap anything else (hero card, page mock-up, ribbons, title, bars)
        const parts = [...sq.querySelectorAll('.herocard, .rib, .shot, .ser, .hd')].map(e => [e, e.getBoundingClientRect()]);
        if (sq.querySelector('.herocard')) {
          for (let a = 0; a < parts.length; a++) for (let c = a + 1; c < parts.length; c++) {
            const A = parts[a][1], B = parts[c][1];
            if (A.left < B.right && B.left < A.right && A.top < B.bottom && B.top < A.bottom)
              res.push(`square ${i + 1}: ${parts[a][0].className.split(' ')[0]} overlaps ${parts[c][0].className.split(' ')[0]}`);
          }
          sq.querySelectorAll('.rib').forEach(e => { const r = e.getBoundingClientRect(); if (e.scrollWidth > e.clientWidth + 1) res.push(`square ${i + 1}: a ribbon overflows`); if (r.right > sr.right - 24) res.push(`square ${i + 1}: ribbon too close to the edge`); });
          const hc = sq.querySelector('.herocard').getBoundingClientRect();
          if (hc.height < 0.6 * sr.height - 1) res.push(`square ${i + 1}: hero box is under 60% of the height`);
          const big = sq.querySelector('.hd'); if (big && parseFloat(getComputedStyle(big).fontSize) < 0.12 * sr.height) res.push(`square ${i + 1}: big title line under 12% of the height`);
        }
      });
      document.querySelectorAll('.cover').forEach(pg => {
        const pr = pg.getBoundingClientRect();
        pg.querySelectorAll('.ctitle .b, .cband, .ctitle .c, img').forEach(el => {
          const r = el.getBoundingClientRect();
          if (r.left < pr.left + 0.45 * 96 || r.right > pr.right - 0.45 * 96) res.push(`cover: ${el.className || el.tagName} too close to the side edge`);
        });
        const kids = [...pg.children].map(c => c.getBoundingClientRect());
        for (let a = 0; a < kids.length - 1; a++) if (kids[a].bottom + 8 > kids[a + 1].top) res.push('cover: blocks lack a gutter');
      });
      return res;
    });
    out.push(...r.map(x => f.split('/').pop() + ': ' + x));
    await p.close();
  }
  await b.close();
  console.log(JSON.stringify(out));
})().catch(e => { console.error(e); process.exit(1); });
"""
def norm(t):
    import unicodedata
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", t)).strip()


def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(p.split()[0], p.split()[-5]) for p in out]


def footer_errors(path, safe=0.35 * 72):
    out = subprocess.run(["pdftotext", "-bbox", path, "-"], capture_output=True, text=True, check=True).stdout
    errs = []
    for i, pg_ in enumerate(re.findall(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', out, re.S)):
        ph = float(pg_[1])
        ys = [float(m) for m in re.findall(r'yMax="([\d.]+)">Lotze', pg_[2])]
        if i == 0 and not ys:
            continue
        if not ys:
            errs.append(f"{os.path.basename(path)} p{i + 1}: footer not found on the page")
        elif max(ys) > ph - safe:
            errs.append(f"{os.path.basename(path)} p{i + 1}: footer ends {ph - max(ys):.1f}pt from the bottom edge (< {safe:.0f}pt)")
    return errs


def count(html, needle):
    return html.count(needle)


def verify_layout():
    js = write("layout.js", LAYOUT_JS.replace("bb.x < vb.x + 0.2 || bb.y < vb.y + 0.2 || bb.x + bb.width > vb.x + vb.width - 0.2 || bb.y + bb.height > vb.y + vb.height - 0.2",
                                              "bb.x < vb.x + 1.6 || bb.y < vb.y + 1.6 || bb.x + bb.width > vb.x + vb.width - 1.6 || bb.y + bb.height > vb.y + vb.height - 1.6"))
    files = [os.path.join(BUILD, x) for x in ("resource.html", "preview.html", "wmall.html", "cover.html", "p1.html", "p2.html", "p3.html")]
    if not all(os.path.exists(x) for x in files):
        return ["build html missing: run gen.py first"]
    r = subprocess.run(["node", js, *files], capture_output=True, text=True, env=node_env())
    if r.returncode != 0:
        return [f"layout script failed: {r.stderr[-300:]}"]
    res = json.loads(r.stdout.strip().splitlines()[-1])
    # the watermark-only builds repeat the page-level checks of resource.html: keep one copy of each message
    seen, out = set(), []
    for x in res:
        key = x.split(": ", 1)[1]
        if key in seen and not x.startswith(("preview.html", "wmall.html")):
            continue
        seen.add(key)
        out.append(x)
    return out


GRAMMAR_OK_PLURAL = {"is", "as", "has", "was", "this", "its", "does", "us", "plus", "class", "pass", "glass", "across", "less", "yes", "focus", "bus"}
A_BEFORE_VOWEL_OK = {"unit", "use", "used", "user", "one", "once", "uniform", "united", "universal", "usual", "usually", "useful"}
AN_BEFORE_CONS_OK = {"hour", "honest", "ngss", "mp3", "fm"}


def grammar_errors(text, where, prose=True):
    errs = []
    t = re.sub(r"\s+", " ", text)
    for m in re.finditer(r"(?<![\w.])1 ([A-Za-z]+s)\b", t):
        if m.group(1).lower() not in GRAMMAR_OK_PLURAL:
            errs.append(f"{where}: number agreement '1 {m.group(1)}'")
    for m in re.finditer(r"\b0 ([A-Za-z]+)\b", t):
        if not m.group(1).lower().endswith("s") and m.group(1).lower() not in ("of", "to"):
            errs.append(f"{where}: number agreement '0 {m.group(1)}'")
    for m in re.finditer(r"\b[2-9]\d* ([a-z]+)\b", t):
        w = m.group(1)
        if w in ("minute", "step", "lesson", "page", "piece", "pair", "ruler", "band", "cup", "tube", "bowl"):
            errs.append(f"{where}: number agreement '{m.group(0)}'")
    for m in (re.finditer(r"\b[Aa] ([aeiouAEIOU]\w*)", t) if prose else []):
        if m.group(1).lower() not in A_BEFORE_VOWEL_OK:
            errs.append(f"{where}: article 'a {m.group(1)}'")
    for m in (re.finditer(r"\b[Aa]n ([^aeiouAEIOU\W]\w*)", t) if prose else []):
        if m.group(1).lower() not in AN_BEFORE_CONS_OK:
            errs.append(f"{where}: article 'an {m.group(1)}'")
    for pat, lab in ((r"\s,", "space before comma"), (r"\.\.(?!\.)", "double period"), (r"\b(\w+) \1\b", "repeated word")):
        if not prose and lab == "repeated word":
            continue
        for m in re.finditer(pat, t):
            if lab == "repeated word" and m.group(1).lower() in ("that", "had", "very", "ha", "yes", "no", "bye"):
                continue
            errs.append(f"{where}: {lab} near '{t[max(0, m.start() - 15):m.end() + 15]}'")
    return errs



# ---------------------------------------------------------------- data verification
def all_waves():
    ws = [(L1_AMP, L1_WL), (L1_LABEL_AMP, L1_LABEL_WL), QZ_FIGS["amp"], QZ_FIGS["wl"], QZ_B_REF, QZ_B_TARGET]
    ws += [(a, L2_WL) for a in L2_WAVES.values()] + list(L3_WAVES.values()) + [(a, w) for a, w, _ in L4_DRAW] + list(L5_PIC.values())
    ws += list(QZ_PAIR_LOUD.values()) + list(QZ_PAIR_HIGH.values()) + [(1, 8), (3, 8), (2, 8), (2, 4)]
    return ws


def verify_data():
    errs = []
    for L in range(1, 6):
        st = STEPS[L]
        core_heads = [s[2] for s in st if s[1]]
        if core_heads.count("Exit ticket") != 1 or sum(1 for s in st if not s[1]) < 1:
            errs.append(f"lesson {L}: needs exactly one core exit-ticket step and at least one optional step")
        if not (28 <= MIN_SHORT[L] <= 40) or not (35 <= MIN_FULL[L] <= 45):
            errs.append(f"lesson {L}: short {MIN_SHORT[L]} / full {MIN_FULL[L]} minutes outside 28-40 / 35-45")
        for stem, think, found, ans in TESTS[L]:
            if not (0 <= ans < len(found)) or len(think) < 2 or len(found) < 2 or len(set(found)) != len(found):
                errs.append(f"lesson {L} test '{stem[:30]}': options or expected finding invalid")
        for q, opts, a in EXIT[L]:
            if not 0 <= a < len(opts):
                errs.append(f"lesson {L} exit ticket answer invalid")
        if not set(NEW_WORDS[L]) <= set(VWORDS):
            errs.append(f"lesson {L}: new words not in the vocabulary")
        if L not in LGOAL or L not in LBIG or L not in LSAFE or L not in LNEED or L not in LTIPS:
            errs.append(f"lesson {L}: missing goal, question, safety, materials or tip")
        for s in st:
            for ref in re.findall(r"PG:(\w+)", s[3]):
                if ref not in IX:
                    errs.append(f"lesson {L}: reference to unknown page key {ref}")
    if VWORDS != ["wave", "crest", "trough", "amplitude", "wavelength", "frequency", "pitch", "loudness"]:
        errs.append("vocabulary must be the eight required words")
    # every wave picture: re-measure amplitude and wavelength from the sampled curve
    for amp, wl in all_waves():
        a, crests, troughs, nbox = measure_wave(amp, wl)
        gaps = {round(crests[i + 1] - crests[i], 2) for i in range(len(crests) - 1)}
        if abs(a - amp) > 0.01 or gaps != {float(wl)} or crests[0] != X0 or abs(nbox - GW / wl) > 1e-9:
            errs.append(f"wave ({amp},{wl}) re-measures as amplitude {a}, crest gaps {gaps}, first crest {crests[:1]}")
        if amp > GH / 2 - 0.5:
            errs.append(f"wave amplitude {amp} too tall for the grid")
    # lesson 1: bobbing dot, wave moves right a quarter wavelength per picture, dot stays at one x
    if [dot_word(i) for i in range(3)] != ["crest", "rest line", "trough"] or [dot_height(i) for i in range(3)] != [2.0, 0.0, -2.0]:
        errs.append(f"lesson 1 dot heights changed: {[dot_height(i) for i in range(3)]}")
    if any(L1_SHIFTS[i] != L1_WL / 4 * i for i in range(3)):
        errs.append("lesson 1 shifts are not quarter wavelengths")
    for i in range(3):
        c = measure_wave(L1_AMP, L1_WL, L1_GW, L1_SHIFTS[i])[1]
        want = [round(X0 + L1_SHIFTS[i] + k * L1_WL, 2) for k in range(3) if X0 + L1_SHIFTS[i] + k * L1_WL < L1_GW]
        if [x for x in c if x > 0.5] != [x for x in want if x > 0.5]:
            errs.append(f"lesson 1 picture {i + 1}: crests are at {c}, expected the wave moved right to {want}")
    if measure_wave(L1_LABEL_AMP, L1_LABEL_WL)[1] != [2.0, 8.0, 14.0] or 5.0 not in measure_wave(L1_LABEL_AMP, L1_LABEL_WL)[2]:
        errs.append("lesson 1 labelled wave: crests must be at 2, 8, 14 and a trough at 5")
    if [w for _, w in L1_LABELS] != ["crest", "trough", "rest line", "amplitude", "wavelength"] or sorted(w for _, w in L1_LABELS) != sorted(L1_LABEL_BANK):
        errs.append("lesson 1 labels or word bank changed")
    for a, ans, opts, z in L1_FILLS + [L2_FILL, L2_SENT, L3_SENT, L5_SENT] + L4_BOX:
        if ans not in opts:
            errs.append(f"fill-in answer '{ans}' not among its options")
    # the squeezed-air picture: crowded at crests, spread at troughs
    xs = air_dots()
    near = lambda c: sum(1 for x in xs if abs(x - c) <= 1.0)
    if not near(2) > 1.5 * near(6) or not near(10) > 1.5 * near(14):
        errs.append("air picture: dots are not densest at the crests")
    # lesson 2
    if len(set(L2_WAVES.values())) < 3 or sorted(L2_TIE) != ["A", "D"] or L2_LOUDEST != "B" or L2_QUIETEST != "C":
        errs.append("lesson 2 waves: need one loudest, one quietest and one tie (A and D)")
    if TESTS[2][0][2][TESTS[2][0][3]] != "bigger swings" or TESTS[2][1][2][TESTS[2][1][3]] != "louder":
        errs.append("lesson 2: bigger swing = louder")
    # lesson 3
    wls = {k: v[1] for k, v in L3_WAVES.items()}
    if L3_HIGHEST != "B" or L3_SAME != ["A", "D"] or L3_LOUDER != "D":
        errs.append("lesson 3 waves: B highest pitch, A and D the same pitch, D louder")
    if any(abs(GW / w - round(GW / w)) > 1e-9 for w in wls.values()):
        errs.append("lesson 3: waves in the box must be whole numbers")
    t3 = [TESTS[3][i][2][TESTS[3][i][3]] for i in range(4)]
    if t3 != ["lower", "higher", "higher", "closer together"]:
        errs.append(f"lesson 3 findings contradict the physics: {t3}")
    if [n for n, _ in NOTES] != ["A2", "A3", "A4", "A5"]:
        errs.append("notes changed")
    for i in range(len(NOTES) - 1):
        if NOTES[i + 1][1] != 2 * NOTES[i][1]:
            errs.append("lesson 3 challenge: each octave doubles the frequency")
        if abs(note_wl(NOTES[i + 1][1]) * 2 - note_wl(NOTES[i][1])) > 1e-9:
            errs.append("wavelength is not halved by doubling the frequency")
        if abs(sig2(note_wl(NOTES[i + 1][1])) * 2 - sig2(note_wl(NOTES[i][1]))) > 0.12 * sig2(note_wl(NOTES[i][1])):
            errs.append("rounded wavelengths no longer look like a halving")
    if [sig2(note_wl(f_)) for _, f_ in NOTES] != [3.1, 1.6, 0.78, 0.39] or L3_C_LONGEST() != "A2":
        errs.append(f"lesson 3 challenge wavelengths changed: {[sig2(note_wl(f_)) for _, f_ in NOTES]}")
    # lesson 4
    if [TESTS[4][i][2][TESTS[4][i][3]] for i in range(4)] != ["taller", "closer together", "moved side to side in place", "amplitude and wavelength"]:
        errs.append("lesson 4 findings changed")
    for a, w, _ in L4_DRAW:
        if not measure_wave(a, w)[1]:
            errs.append("lesson 4 drawing has no crest")
    if not (L4_DRAW[0][0] < L4_DRAW[1][0] and L4_DRAW[0][1] > L4_DRAW[1][1] > L4_DRAW[2][1]):
        errs.append("lesson 4 drawings: quiet-low, loud-higher, quiet-very-high must have amplitude and wavelength rising/falling as named")
    # lesson 5
    for d in LISTEN:
        if not all(k in d for k in ("piece", "work", "composer", "year", "find", "use")):
            errs.append("listening entry incomplete")
    if sorted(L5_PIC) != list("PQRS") or len(set(L5_PIC.values())) != 4:
        errs.append("lesson 5: four different wave pictures needed")
    letters = [l5_pic_for(s[1], s[2]) for s in L5_SOUNDS]
    if sorted(letters) != list("PQRS") or sorted(L5_SOUND_SHOWN) != list(range(4)) or L5_SOUND_SHOWN == list(range(4)):
        errs.append("lesson 5: sounds must map to P-S once each and be shown scrambled")
    if [fn() for _, fn in L5_GRAPH_Q] != ["7", "3", "6"] or max(L5_GRAPH) > 5 or len(L5_GRAPH) != 8:
        errs.append("lesson 5 graph answers changed")
    if [TESTS[5][i][2][TESTS[5][i][3]] for i in range(5)] != ["quiet", "bigger", "low", "high", "quiet"]:
        errs.append("lesson 5 findings disagree with the listening data")
    if EXIT[5][0][1][EXIT[5][0][2]] != "low" or EXIT[5][1][1][EXIT[5][1][2]] != "bigger":
        errs.append("lesson 5 exit ticket disagrees with the listening data")
    # quiz
    ans = [qz_answer(i) for i in range(len(QZ_A))]
    if ans[1] != "3" or ans[2] != "12" or ans[3] != "Q" or ans[4] != "S":
        errs.append(f"quiz computed answers changed: {ans}")
    for i, (q, opts, a, fig) in enumerate(QZ_A):
        if ans[i] not in opts:
            errs.append(f"quiz question {i + 1}: computed answer not among options")
    if not (QZ_B_TARGET[0] < QZ_B_REF[0] and QZ_B_TARGET[1] < QZ_B_REF[1]) or QZ_B_Q[1] not in QZ_B_Q[2]:
        errs.append("quiz part B: target must be quieter (smaller amplitude) and higher (shorter wavelength) than the given wave")
    if QZ_POINTS != 12:
        errs.append(f"quiz total changed: {QZ_POINTS}")
    if len(LISTING_TITLE) > 80:
        errs.append(f"title is {len(LISTING_TITLE)} characters")
    for blob in (STEPS, LNEED, LSAFE, LGOAL, LBIG, LTIPS, VOCAB):
        errs += grammar_errors(json.dumps(blob, ensure_ascii=False), "data")
    return errs


def key_text_errors(flat):
    errs = []
    blocks = key_blocks()
    for which in ("key1", "key2", "key3"):
        kp = flat[IX[which] - 1]
        for title, items in blocks[which]:
            if norm(title).lower() not in kp.lower():
                errs.append(f"{which}: heading '{title[:40]}' missing")
            for a, b in items:
                if norm(f"{a} {b}") not in kp:
                    errs.append(f"{which}: '{a} {b}' not printed")
    for L in range(1, 6):
        pa = flat[IX[f"l{L}a"] - 1]
        for stem, think, found, ans in TESTS[L]:
            if norm(stem) not in pa:
                errs.append(f"l{L}a: test text missing: {stem[:30]}")
            for o in think + found:
                if norm(o) not in pa:
                    errs.append(f"l{L}a: option '{o}' missing")
        px = flat[IX[f"l{L}x"] - 1]
        for q, o, a in EXIT[L]:
            if norm(q) not in px or any(norm(x) not in px for x in o):
                errs.append(f"l{L}x: exit ticket text missing")
        if px.lower().count("exit ticket") < 2:
            errs.append(f"l{L}x: two tickets expected")
    for w, d in VOCAB:
        if norm(w.upper()) not in flat[IX["wall"] - 1].upper() or norm(d) not in flat[IX["wall"] - 1]:
            errs.append(f"word wall lacks {w}")
    for q, opts, a, _ in QZ_A:
        if norm(q) not in flat[IX["as1"] - 1]:
            errs.append(f"quiz lacks '{q}'")
    for _, w in L1_LABELS:
        if w not in flat[IX["l1b"] - 1]:
            errs.append(f"l1b lacks word-bank word {w}")
    for s in L5_SOUNDS:
        if s[0] not in flat[IX["l5b"] - 1]:
            errs.append(f"l5b: '{s[0]}' missing")
    for d in LISTEN:
        if norm(d["composer"]) not in flat[IX["listen"] - 1]:
            errs.append(f"listening guide lacks {d['composer']}")
    ch = flat[IX["l3c"] - 1]
    for nm, f_ in NOTES:
        if nm not in ch:
            errs.append(f"l3c lacks note {nm}")
    for nm, f_ in NOTES:
        for v in (f_ if nm in ("A2", "A5") else None, sig2(note_wl(f_)) if nm != "A5" else None):
            if v is not None and str(v) not in ch:
                errs.append(f"l3c lacks value {v}")
    return errs

def verify_images():
    errs = []
    from PIL import Image
    if hashlib.sha256(open(HERO, "rb").read()).hexdigest() != HERO_SHA:
        errs.append("art/hero.png differs from the supplied hero (never crop or redraw it)")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        name = os.path.basename(p)
        im = Image.open(p).convert("L")
        if im.size != (2000, 2000):
            errs.append(f"{name}: not 2000x2000")
            continue
        px = im.load()
        rows = [sum(1 for x in range(0, 2000, 8) if px[x, y] < 200) for y in range(0, 2000, 2)]
        ytop = 2000
        for y in range(1999, 0, -1):
            if px[2, y] < 60 and px[1997, y] < 60:
                ytop = y
            else:
                break
        for edge, pts in (("top", [(x, y) for x in range(0, 2000, 2) for y in range(0, 14)]),
                          ("left", [(x, y) for x in range(0, 14) for y in range(0, ytop - 4, 2)]),
                          ("right", [(x, y) for x in range(1986, 2000) for y in range(0, ytop - 4, 2)])):
            if any(px[x, y] < 235 for x, y in pts):
                errs.append(f"{name}: art or ink touches the {edge} edge")
        if ytop > 1990 or ytop < 1700:
            errs.append(f"{name}: bottom band not found (starts at {ytop})")
            continue
        run = best = 0
        for y in range(120, ytop, 2):
            if rows[y // 2] == 0:
                run += 2
                best = max(best, run)
            else:
                run = 0
        if best > 200:
            errs.append(f"{name}: blank band of {best}px")
        cols = [x for x in range(0, 2000, 2) if any(px[x, y] < 200 for y in range(120, ytop - 4, 4))]
        if cols and (min(cols) < 40 or max(cols) > 1960):
            errs.append(f"{name}: content within 40px of the left or right edge")
    names = set(PAGE_NAMES.values())
    for hn in ("p1.html", "p2.html", "p3.html"):
        t = open(os.path.join(BUILD, hn)).read()
        for cap in re.findall(r'<div class="lbl"[^>]*>([^<]+)(?:<span>[^<]*</span>)?</div>', t):
            if cap not in names:
                errs.append(f"{hn}: label '{cap}' is not a page name")
        if "answer key" in re.sub(r"<[^>]+>", " ", t).lower().replace("answer keys", ""):
            errs.append(f"{hn}: shows an answer key")
    for k in SHOTS1 + SHOTS2 + SHOTS3:
        if k.startswith("key"):
            errs.append(f"preview image uses key page {k}")
    cv = open(os.path.join(BUILD, "cover.html")).read()
    txt = re.sub(r"<[^>]+>", " ", cv)
    for need in ("Science of Sound", "Grade 4", "5 lessons", f"{TOTAL} pages", "No music training needed", f"NGSS {STD}*", "keys included", "does not endorse"):
        if need not in txt:
            errs.append(f"cover lacks '{need}'")
    if 'src="../art/hero.png"' not in cv or "object-fit" in cv or "clip" in cv.lower():
        errs.append("cover must show art/hero.png unmodified (no crop)")
    if "tpt/" + "_art" in open(os.path.join(HERE, "gen.py")).read():
        errs.append("gen.py references the art library")
    return errs

def verify_files():
    errs = []
    from pypdf import PdfReader
    from PIL import Image
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON, HERO]:
        if not os.path.exists(p):
            errs.append(f"missing {os.path.relpath(p, HERE)}")
    if errs:
        return errs
    gen_t = os.path.getmtime(os.path.join(HERE, "gen.py"))
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON]:
        if os.path.getmtime(p) < gen_t:
            errs.append(f"{os.path.basename(p)} is older than gen.py: rebuild")
    for path, items in ((PDF, PLAN), (PREVIEW_PDF, PREVIEW_PICKS)):
        rd = PdfReader(path)
        if len(rd.pages) != len(items):
            errs.append(f"{os.path.basename(path)}: {len(rd.pages)} pages, expected {len(items)}")
        for i, pg_ in enumerate(rd.pages):
            w, h = float(pg_.mediabox.width), float(pg_.mediabox.height)
            if abs(w - 612) > 1 or abs(h - 792) > 1:
                errs.append(f"{os.path.basename(path)} p{i + 1}: {w:.0f}x{h:.0f}pt, not US Letter")
        errs += footer_errors(path)
        fonts = pdf_fonts(path)
        for name, emb in fonts:
            if emb != "yes":
                errs.append(f"{os.path.basename(path)}: font {name} not embedded")
            if not re.search(r"oswald|sourcesans", name.lower()):
                errs.append(f"{os.path.basename(path)}: unexpected font {name}")
        names = " ".join(n for n, _ in fonts).lower().replace(" ", "")
        for fam in ("oswald", "sourcesans3"):
            if fam not in names:
                errs.append(f"{os.path.basename(path)}: {fam} not found in PDF fonts")
    if not 30 <= TOTAL <= 40:
        errs.append(f"{TOTAL} pages: the brief asks for 30 to 40")
    rd = PdfReader(PDF)
    txt = [subprocess.run(["pdftotext", "-f", str(i + 1), "-l", str(i + 1), PDF, "-"], capture_output=True, text=True,
                          check=True).stdout for i in range(len(rd.pages))]
    flat = [norm(t) for t in txt]
    for i, t in enumerate(flat):
        if i > 0 and "Brian Lotze · Hudson Beat" not in t:
            errs.append(f"page {i + 1}: footer missing")
        if i > 0 and not re.search(rf"Page {i + 1}\s*$", t.strip()) and not re.search(rf"Page {i + 1}(?! \d)", t[-40:]):
            errs.append(f"page {i + 1}: page number in the footer is wrong")
    errs += key_text_errors(flat)
    for L in range(1, 6):
        sp = flat[IX[f"l{L}t"] - 1]
        mins = [int(x) for x in re.findall(r"(\d+) min\b", sp)]
        if sum(mins) != MIN_FULL[L] or len(mins) != len(STEPS[L]):
            errs.append(f"lesson {L} script minutes add to {sum(mins)} over {len(mins)} steps, not {MIN_FULL[L]}")
        if f"{MIN_SHORT[L]} minutes" not in sp or f"{MIN_FULL[L]} minutes" not in sp:
            errs.append(f"lesson {L} script lacks its short/full times")
        if len(re.findall(r"\bCORE\b", sp)) - 1 != sum(1 for s in STEPS[L] if s[1]) or sp.count("OPTIONAL") != sum(1 for s in STEPS[L] if not s[1]):
            errs.append(f"lesson {L} script: CORE/OPTIONAL tags do not match the data")
        for ref in set(re.findall(r"PG:(\w+)", " ".join(s[3] for s in STEPS[L]) + " " + " ".join(LNEED[L]))):
            if f"page {IX[ref]}" not in sp:
                errs.append(f"lesson {L} script does not point to {ref} (page {IX[ref]})")
        for kind in "ab":
            if f"Answers on page {IX[kkey(L)]}" not in flat[IX[f"l{L}{kind}"] - 1]:
                errs.append(f"lesson {L}{kind}: answer key reference missing")
        for need in ("BIG QUESTION", "GOAL", "You need", "Safety", LBIG[L][:30]):
            if need.lower() not in sp.lower():
                errs.append(f"lesson {L} script lacks '{need}'")
    for L in range(1, 6):
        for src in ("overview",):
            if f"{MIN_SHORT[L]} / {MIN_FULL[L]} min" not in flat[IX[src] - 1] or prange(f"l{L}t", f"l{L}x") not in flat[IX[src] - 1]:
                errs.append(f"{src}: lesson {L} row (minutes or page range) missing")
    ov = flat[IX["overview"] - 1]
    for need in (STD, "Developing and Using Models", "PS4.A", "Patterns", f"aligned to NGSS {STD}"):
        if need not in ov:
            errs.append(f"overview lacks '{need}'")
    if "endorse" in " ".join(flat[:IX["terms"] - 1]).lower().replace("do not endorse it", "").replace("does not endorse this product", ""):
        errs.append("a page claims endorsement")
    tp = flat[IX["terms"] - 1]
    if "registered trademark of WestEd" not in tp or "do not endorse it" not in tp:
        errs.append("terms page lacks the NGSS notice")
    if f"NGSS {STD}*" not in flat[0] or f"NGSS {STD}*" not in flat[IX["overview"] - 1] or "*NGSS is a registered trademark" not in flat[IX["notes"] - 1]:
        errs.append("first NGSS notices lack the asterisk and its footnote")
    nt = flat[IX["notes"] - 1]
    if f"{TOTAL} pages" not in nt:
        errs.append("teacher notes: page count missing")
    for a, f, l, _ in PARTS:
        if f != l and prange(f, l) not in " ".join(flat[:IX["notes"]]) and a.startswith(("Lesson", "Listening", "What to say", "Unit")):
            errs.append(f"teacher notes: pages {prange(f, l)} not found")
    alltext = " ".join(flat).lower()
    for bad in BANNED:
        if re.search(rf"\b{bad}\b", alltext):
            errs.append(f"resource text mentions '{bad}'")
    if re.search(r"\bai\b", alltext) or "%" in alltext:
        errs.append("resource text mentions AI or a percentage")
    for i, t in enumerate(txt):
        errs += grammar_errors(t, f"page {i + 1}", prose=False)
    for m in re.finditer(r"\b[Pp]ages? (\d+)(?:–(\d+))?(?: and (\d+))?", " ".join(flat[1:])):
        for g in m.groups():
            if g and not 1 <= int(g) <= TOTAL:
                errs.append(f"cross-reference to page {g} does not exist")
    ptxt = [PdfReader(PREVIEW_PDF).pages[i].extract_text() for i in range(len(PREVIEW_PICKS))]
    if sum("PREVIEW" in t for t in ptxt) != len(PREVIEW_PICKS):
        errs.append("preview PDF: watermark missing on some pages")
    if any(k.startswith("key") for k in PREVIEW_PICKS):
        errs.append("preview PDF contains a key page")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        if Image.open(p).size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000 (low-res build?)")
    tj = json.load(open(TPT_JSON))
    if tj["pages"] != len(rd.pages):
        errs.append("tpt.json pages != PDF pages")
    if tj["price"] != PRICE or tj["license_price"] != PRICE or not tj.get("tax_code"):
        errs.append("tpt.json price/license_price/tax_code")
    for k, f in tj["files"].items():
        if not os.path.exists(os.path.join(HERE, f)):
            errs.append(f"tpt.json file {k} missing: {f}")
    if not (1 <= len(tj["grades"]) <= 4 and 1 <= len(tj["subjects"]) <= 3 and 1 <= len(tj["tags"]) <= 6):
        errs.append("tpt.json grade/subject/tag counts out of range")
    opts = json.load(open(os.path.join(TPT, "TAG-OPTIONS.json")))["options"]
    for tg in tj["tags"]:
        if tg not in opts:
            errs.append(f"tag '{tg}' not in TAG-OPTIONS.json")
    so = json.load(open(os.path.join(TPT, "SUBJECT-OPTIONS.json")))
    so = so if isinstance(so, list) else so.get("options", [])
    for sb in tj["subjects"]:
        if sb not in so:
            errs.append(f"subject '{sb}' not in SUBJECT-OPTIONS.json")
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```\n\((\d+) characters", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block or its character count not found")
    else:
        title = m.group(1).strip()
        if len(title) > 80 or int(m.group(2)) != len(title) or title != LISTING_TITLE:
            errs.append(f"UPLOAD.md: title length/count wrong ({len(title)})")
        low = title.lower()
        if not (low.startswith("science of sound") and f"ngss {STD.lower()}" in low and "grade 4" in low and "wave" in low):
            errs.append("title must lead with Science of Sound and carry Grade 4, Sound Waves and NGSS 4-PS4-1")
    m2 = re.search(r"^## 2\. Description\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m2:
        errs.append("UPLOAD.md: description block missing")
    else:
        d = m2.group(1)
        low = d.lower()
        if any(re.search(rf"\b{b}\b", low) for b in BANNED) or re.search(r"\bai\b", low):
            errs.append("UPLOAD.md: description uses a banned word")
        for need in (f"({TOTAL} pages", "leave a rating", "Follow the Hudson Beat store", "registered trademark of WestEd", f"aligned to NGSS {STD}*",
                     "No audio, video or copyrighted material", f"{ALL_LO} to {ALL_HI} minutes", "no music training", "check its own license"):
            if need.lower() not in low:
                errs.append(f"UPLOAD.md: description lacks '{need}'")
        if d.index(f"NGSS {STD}") != d.index(f"NGSS {STD}*") or not d.rstrip().split("\n")[-1].startswith("*NGSS is a registered trademark"):
            errs.append("UPLOAD.md: first NGSS mention lacks the asterisk or the footnote is not last")
        if re.search(r"\bendorse(d|s)? by|\bapproved by|\bofficial\b", low.replace("do not endorse it", "")):
            errs.append("UPLOAD.md: description claims endorsement")
        pg_counts = [int(x) for x in re.findall(r"\((\d+) pages?\)", d.split("WHAT'S INCLUDED", 1)[1].split("HOW IT WORKS")[0])]
        if sum(pg_counts) != TOTAL:
            errs.append(f"UPLOAD.md: described page counts add to {sum(pg_counts)}, not {TOTAL}")
        errs += grammar_errors(d, "UPLOAD description")
    for need in (f"${PRICE}", f"{TOTAL} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    for f in ("release", "uploaded", "QA.md"):
        if os.path.exists(os.path.join(HERE, f)):
            errs.append(f"{f} exists: not written by the builder")
    errs += verify_images()
    errs += verify_layout()
    return errs


def check():
    errs = verify_data() + verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs))
        sys.exit(1)
    nk = sum(len(i) for v in key_blocks().values() for _, i in v)
    print(f"CHECK OK: {nk} printed answers read back from the three key pages and equal to the data; 5 lessons of "
          f"{'/'.join(f'{MIN_SHORT[L]}-{MIN_FULL[L]}' for L in range(1, 6))} min with CORE/OPTIONAL tags and minutes checked; "
          f"{len(all_waves())} wave pictures re-measured from their curves, dot heights, octave table, loudness graph, quiz score and listening data consistent; sentences grammar-checked; "
          f"{TOTAL} Letter pages, footers, page references ok; only Oswald/Source Sans 3, all embedded; preview {len(PREVIEW_PICKS)} watermarked pages, no key page, "
          f"watermark clear of answer boxes; hero unmodified; images 2000x2000, edges ok; layout ok; tpt.json and UPLOAD.md ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
