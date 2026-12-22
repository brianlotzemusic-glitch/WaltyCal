#!/usr/bin/env python3
"""Music Sub Plans for the Non-Music Sub, Grades 1-2 (TpT 147): build the resource and verify it.

    python3 gen.py            build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --lowres   same, but square images at scale 1 (self-check only; --check rejects them)
    python3 gen.py --check    verify readings against their answer keys, rhythm rows, counts, pages, fonts, images and files

Five stand-alone days for a substitute with no music background (30-40 minutes each): steady beat, long and short sounds (ta and ti-ti),
high and low, body-percussion patterns and a listening walk. Every day has a sub script in plain words (timed steps and words to say),
a read-aloud page with three circle questions and a drawing, two large-print worksheets and an answer key; one page of exit tickets
closes the set. Front pages: where things are, behavior plan, a sub-friendly overview. A note-back form for the sub. No instruments,
devices, recordings, singing or music reading are needed: the sub only reads aloud, pats or claps a pattern that is spelled out in
words, and hands out sheets.

Rhythm is shown in stick notation drawn in code (ta = one stick = 1 beat, ti-ti = two sticks joined by a beam = 1 beat, ta-a = stick with
an open head = 2 beats) and every row is checked to add up to its number of beats. Every question's evidence phrase must occur in its
reading, every answer key is computed from the same data as the worksheets and read back from the PDF, drawn counts equal the numbers
printed in the text, and page references are computed from the page plan.
All text is original. Facts are listed with their sources in SOURCES.md. Rendering uses Playwright + Chromium through
../tools/render.js, fonts from ../fonts. Built from the structure of tpt/143 and tpt/133.
"""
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

SLUG = "music-sub-plans-non-music-sub-grades-1-2"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#4FA3D9"          # icy blue: matches the library hero art; flat colour block on the cover, small accents inside
TITLE = "Music Sub Plans · Grades 1–2"
SUBTITLE = "No Prep, No Instruments · Grades 1–2"
LISTING_TITLE = "Music Sub Plans for the Non-Music Sub Grades 1-2 | 5 No-Prep Days | No Tech"
PRICE = "6.50"
LOW_RES = "--lowres" in sys.argv

BANNED = ("christmas", "xmas", "santa", "hanukkah", "chanukah", "kwanzaa", "halloween", "thanksgiving", "easter",
          "youtube", "spotify", "checked by hand", "handmade", "classroom-tested", "hand-checked", "artificial intelligence",
          "chatgpt", "claude", "qr code", "website", "video")


def letter(i):
    return "ABCDEFGHIJKLMNOP"[i]


# ---------------------------------------------------------------- page plan
LESSON_NAMES = {1: "Beat Buddies", 2: "Long and Short", 3: "High and Low", 4: "Body Patterns", 5: "Listening Walk"}
LESSON_TOPIC = {1: "Finding and keeping a steady beat", 2: "Rhythm sticks: ta, ti-ti and ta-a",
                3: "Pitch: high sounds, low sounds, up and down", 4: "Pat, clap and tap in patterns",
                5: "Loud, soft, fast and slow in the world around us"}
WS_NAMES = {"1a": "Count and compare", "1b": "Mark the beat", "2a": "Match the sticks", "2b": "Fill the bar",
            "3a": "High or low", "3b": "Up, down or same", "4a": "Read the shapes", "4b": "Make a pattern",
            "5a": "Loud, soft, fast, slow", "5b": "My listening log"}
READ_NAMES = {1: "The Beat Is Like a Clock", 2: "Ta and Ti-ti", 3: "High and Low Sounds", 4: "Body Sounds", 5: "The Listening Walk"}

PLAN = ["cover", "teacher", "start", "overview"]
for _n in range(1, 6):
    PLAN += [f"s{_n}", f"r{_n}", f"a{_n}", f"b{_n}"]
PLAN += [f"k{_n}" for _n in range(1, 6)] + ["tix", "note", "terms"]
IX = {k: i + 1 for i, k in enumerate(PLAN)}
KEY_OF = {v: k for k, v in IX.items()}
TOTAL = len(PLAN)

PAGE_NAMES = {"start": "Start here", "overview": "Overview", "note": "Note-back form", "tix": "Exit tickets"}
for _n in range(1, 6):
    PAGE_NAMES.update({f"s{_n}": f"Sub script {_n}", f"r{_n}": f"Read-aloud {_n}", f"a{_n}": f"Worksheet {_n}A",
                       f"b{_n}": f"Worksheet {_n}B", f"k{_n}": f"Answer key {_n}"})


def pg(k):
    return f"page {IX[k]}"


def prange(a, b):
    return str(IX[a]) if a == b else f"{IX[a]}–{IX[b]}"


# ---------------------------------------------------------------- rhythm model (stick notation)
BEATS = {"ta": 1, "ti": 1, "taa": 2, "gap": 1}      # ta = 1 beat, ti = ti-ti (two sounds in 1 beat), taa = ta-a (2 beats)
SYLLABLE = {"ta": "ta", "ti": "ti-ti", "taa": "ta-a"}
SOUNDS = {"ta": 1, "ti": 2, "taa": 1}


def row_beats(r):
    return sum(BEATS[t] for t in r)


def row_text(r, gap="?"):
    return " ".join(SYLLABLE.get(t, gap) for t in r)


def row_sounds(r):
    return sum(SOUNDS[t] for t in r)


# ---------------------------------------------------------------- day 1 data: steady beat
DOT_COUNTS = [4, 7, 5, 8]                                   # worksheet 1A part A
STEADY_PAIRS = [   # (which row is steady: 0 = row A, 1 = row B; dots per row; the uneven row's dot positions as fractions of the row)
    (1, 8, [0.04, 0.12, 0.33, 0.40, 0.64, 0.71, 0.87, 0.95]),
    (0, 6, [0.04, 0.10, 0.19, 0.55, 0.69, 0.95]),
    (1, 7, [0.04, 0.09, 0.34, 0.43, 0.50, 0.80, 0.95]),
]
MARKS = [(12, 4), (8, 2)]                                   # worksheet 1B part A: (dots in the row, mark every k-th)
BEAT_SUMS = [(2, 2), (3, 1), (4, 3), (5, 3), (6, 2)]        # worksheet 1B part B


def steady_xs(n):
    return [round(0.04 + 0.92 * i / (n - 1), 4) for i in range(n)]


def is_steady(xs):
    d = [round(b - a, 3) for a, b in zip(xs, xs[1:])]
    return max(d) - min(d) < 0.006


# ---------------------------------------------------------------- day 2 data: ta, ti-ti, ta-a
R2_DRAW = ["ta", "ta", "ti", "ta"]                          # read-aloud 2 drawing task
MATCH2 = [   # worksheet 2A part A: a row of sticks and three word choices; the correct one is found by computing row_text
    (["ta", "ta", "ta", "ta"], ["ta ta ti-ti ta", "ti-ti ta ta ta", "ta ta ta ta"]),
    (["ta", "ti", "ta", "ta"], ["ta ta ti-ti ta", "ta ti-ti ta ta", "ti-ti ta ta ta"]),
    (["ti", "ti", "ta", "ta"], ["ti-ti ti-ti ta ta", "ta ta ti-ti ti-ti", "ti-ti ta ti-ti ta"]),
    (["ta", "ta", "taa"], ["ta ta ta-a", "ta-a ta ta", "ta ta-a ta"]),
]
COUNT2 = [["ta", "ti", "ta", "ta"], ["ti", "ti", "ti", "ta"], ["ti", "ti", "ti", "ti"]]       # worksheet 2A part B: count the sounds
BEATROWS2 = [["ta", "ti"], ["ta", "taa"], ["taa", "ta", "ti"], ["ta", "ti", "ta"]]            # worksheet 2B part A: beats per row
GAPROWS2 = [(["ta", "gap", "ti", "ta"], "ta"), (["ti", "ta", "gap", "ta"], "ti"), (["taa", "gap", "ta"], "ti"), (["gap", "ta", "taa"], "ta")]
# worksheet 2B part B: a row with one missing one-beat sound, and the sound the child draws


def fill_gap(r, tok):
    return [tok if t == "gap" else t for t in r]


# ---------------------------------------------------------------- day 3 data: high and low
SOUND_WORDS = [("tweet", "high"), ("boom", "low"), ("growl", "low"), ("ding", "high"),
               ("squeak", "high"), ("thud", "low"), ("rumble", "low"), ("whistle", "high")]
LADDER_PAIRS = [(4, 1), (0, 3), (2, 3), (3, 2)]             # worksheet 3A part B: rung of A and of B (0 = lowest rung)
CONTOURS = [[0, 1, 2, 4], [4, 3, 1, 0], [2, 2, 2, 2], [1, 3, 3, 4], [3, 3, 2, 0], [3, 3, 3, 3]]


def contour_kind(c):
    if all(x == c[0] for x in c):
        return "same"
    if all(b >= a for a, b in zip(c, c[1:])) and c[-1] > c[0]:
        return "up"
    if all(b <= a for a, b in zip(c, c[1:])) and c[-1] < c[0]:
        return "down"
    raise ValueError(f"contour {c} is not clearly up, down or same")


# ---------------------------------------------------------------- day 4 data: body patterns
SHAPES = {"P": ("pat", "knees", "circle"), "C": ("clap", "hands", "star"), "T": ("tap", "shoulders", "triangle")}
READ_ROWS = ["PPCC", "PCPC", "TTCP", "CTPT"]                # worksheet 4A part A: write the first letter
NEXT_SEQ = [("PC", 7), ("PPC", 7), ("CT", 7), ("PCT", 7)]    # worksheet 4A part B: (repeating unit, shapes shown); the next one is drawn by the child
WORD_ROWS = ["PPCT", "CTCT", "TPPC", "CCPP"]                # worksheet 4B part A: words -> symbol row
WORD_BANK_ORDER = [2, 0, 3, 1]                              # symbol bank slot k (A..D) holds WORD_ROWS[WORD_BANK_ORDER[k]]
WORD_ANS = {WORD_ROWS[WORD_BANK_ORDER[k]]: letter(k) for k in range(4)}


SPOT_ROWS = ["PCCTPC", "CPTTCP", "PTPTPT"]                  # worksheet 4B part C: exactly one row is a repeating pattern


def is_pattern(seq):
    return any(all(seq[i] == seq[i % p] for i in range(len(seq))) for p in (1, 2, 3))


SPOT_ANS = letter([is_pattern(r) for r in SPOT_ROWS].index(True))


def next_shape(unit, shown):
    return unit[shown % len(unit)]


# ---------------------------------------------------------------- day 5 data: listening
LOUD_SOFT = [("whisper", "soft"), ("shout", "loud"), ("thunder", "loud"), ("page turning", "soft"),
             ("fire siren", "loud"), ("leaf falling", "soft"), ("door slam", "loud"), ("soft rain", "soft")]
FAST_SLOW = [("turtle crawling", "slow"), ("race car", "fast"), ("sleepy yawn", "slow"),
             ("hummingbird wings", "fast"), ("snail crawling", "slow"), ("galloping horse", "fast")]
DOT_WORDS = [("cheering crowd", "loud"), ("mouse tiptoe", "soft"), ("fireworks bang", "loud"),
             ("pin dropping", "soft"), ("stomping feet", "loud"), ("cat purring", "soft")]

# ---------------------------------------------------------------- read-aloud pages: text, 3 circle questions, 1 drawing
READINGS = [
    {"n": 1, "title": READ_NAMES[1], "words": ["beat", "steady", "clock", "pat"],
     "paras": ["Listen. Can you hear a clock? Tick, tick, tick, tick. A clock keeps a steady beat. The ticks are all the same and they come at the same speed.",
               "Music has a beat too. You can pat the beat on your knees. You can march to the beat. A steady beat does not speed up, and it does not slow down.",
               "Your heart has a beat too. Sit very still and see if you can feel it."],
     "qs": [
         {"t": "mc", "q": "What is a steady beat like?", "c": ["the tick of a clock", "a loud storm", "a long story"], "a": 0, "ev": "a clock keeps a steady beat"},
         {"t": "mc", "q": "Where can you pat the beat?", "c": ["on your knees", "on the moon", "on a cloud"], "a": 0, "ev": "pat the beat on your knees"},
         {"t": "mc", "q": "Does a steady beat speed up and slow down?", "c": ["yes, all the time", "no, it stays the same", "only when it rains"], "a": 1,
          "ev": "does not speed up, and it does not slow down"},
         {"t": "dr", "q": "Draw something that has a beat."}]},
    {"n": 2, "title": READ_NAMES[2], "words": ["ta", "ti-ti", "ta-a", "beat"],
     "paras": ["Sounds can be long or short. We use little words to say how long. A walking sound lasts one beat. We call it ta.",
               "Two quick sounds can fit inside one beat. We call them ti-ti. Ta is drawn as one stick. Ti-ti is drawn as two sticks joined by a line.",
               "A long sound lasts two beats. We call it ta-a. It is drawn as a stick with an open circle. Say it with me: ta, ta, ti-ti, ta. That is four beats."],
     "qs": [
         {"t": "mc", "q": "How many beats does ta get?", "c": ["one beat", "two beats", "four beats"], "a": 0, "ev": "a walking sound lasts one beat"},
         {"t": "mc", "q": "Which word is for two quick sounds?", "c": ["ta", "ti-ti", "ta-a"], "a": 1, "ev": "two quick sounds can fit inside one beat"},
         {"t": "mc", "q": "How many beats does ta-a last?", "c": ["one beat", "two beats", "three beats"], "a": 1, "ev": "a long sound lasts two beats"},
         {"t": "dr", "q": "Draw the sticks for: ta, ta, ti-ti, ta.", "row": R2_DRAW}]},
    {"n": 3, "title": READ_NAMES[3], "words": ["high", "low", "pitch", "up"],
     "paras": ["Sounds can be high or low. A whistle is a high sound. A mouse squeak is high too. Thunder is a low sound. A big rumble is low.",
               "We call how high or low a sound is its pitch. A sound can go up, like climbing stairs. A sound can go down, like walking down stairs. A sound can also stay the same.",
               "Try it with your hand. Reach up for high sounds. Reach down for low sounds."],
     "qs": [
         {"t": "mc", "q": "Which sound is high?", "c": ["a whistle", "thunder", "a big rumble"], "a": 0, "ev": "a whistle is a high sound"},
         {"t": "mc", "q": "Which sound is low?", "c": ["a squeak", "thunder", "a whistle"], "a": 1, "ev": "thunder is a low sound"},
         {"t": "mc", "q": "What do we call how high or low a sound is?", "c": ["pitch", "speed", "color"], "a": 0, "ev": "we call how high or low a sound is its pitch"},
         {"t": "dr", "q": "Draw an arrow that shows a sound going up."}]},
    {"n": 4, "title": READ_NAMES[4], "words": ["pat", "clap", "tap", "pattern"],
     "paras": ["You always carry a set of sounds with you. You can pat your knees. You can clap your hands. You can tap your shoulders. Each one makes a different sound.",
               "A pattern is a group of sounds that repeats. Pat, pat, clap, clap, pat, pat, clap, clap is a pattern. We can show a pattern with shapes. A circle means pat. A star means clap. A triangle means tap."],
     "qs": [
         {"t": "mc", "q": "Which body sound uses two hands together?", "c": ["pat", "clap", "tap"], "a": 1, "ev": "you can clap your hands"},
         {"t": "mc", "q": "What is a group of sounds that repeats?", "c": ["a pattern", "a puzzle", "a poem"], "a": 0, "ev": "a pattern is a group of sounds that repeats"},
         {"t": "mc", "q": "What does a star mean?", "c": ["pat", "clap", "tap"], "a": 1, "ev": "a star means clap"},
         {"t": "dr", "q": "Draw the shape that comes next.", "seq": "PPCPP", "next": "C"}]},
    {"n": 5, "title": READ_NAMES[5], "words": ["loud", "soft", "fast", "slow"],
     "paras": ["A class went on a listening walk. At the door they heard a loud bell. Ring! Ring!",
               "Outside, they heard soft rain. Drip. Drip. Drip. The drops were slow. Then the rain got fast. Pitter-patter, pitter-patter!",
               "At the end, the sun came out and it was very quiet. The class stood still and listened. They could hear a leaf fall."],
     "qs": [
         {"t": "mc", "q": "Which sound was loud?", "c": ["the bell", "the leaf", "the soft rain"], "a": 0, "ev": "a loud bell"},
         {"t": "mc", "q": "Which sound was slow?", "c": ["pitter-patter", "drip, drip, drip", "ring, ring"], "a": 1, "ev": "the drops were slow"},
         {"t": "mc", "q": "What could the class hear at the end?", "c": ["a leaf fall", "a loud bell", "fast rain"], "a": 0, "ev": "hear a leaf fall"},
         {"t": "dr", "q": "Draw a sound that is loud or a sound that is soft."}]},
]


# ---------------------------------------------------------------- html scaffolding (from 143)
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
.tag .lv.ak { background: ACCENT; color: #000; }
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
.doc p, .doc li { font-size: 10.6pt; line-height: 1.32; margin: 0 0 4pt; }
.doc ul, .doc ol { margin: 0 0 4pt; padding-left: 15pt; }
.big p, .big li { font-size: 12.6pt !important; line-height: 1.42 !important; margin-bottom: 7pt !important; }
.big h2 { font-size: 15pt !important; margin: 14pt 0 5pt !important; }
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
.part small { font-family: 'Source Sans 3'; font-weight: 400; text-transform: none; font-size: 11pt; letter-spacing: 0; margin-left: 6pt; }
.fl { display: flex; align-items: flex-end; gap: 6pt; font-size: 11pt; margin: 0 0 11pt; }
.fl b { font-weight: 600; white-space: nowrap; }
.fl span { flex: 1; border-bottom: 1pt solid #000; height: 14pt; }
.ln2 { border-bottom: 1pt solid #000; height: 25pt; }
.steps { list-style: none; padding: 0; margin: 4pt 0 0; }
.steps li { display: flex; gap: 10pt; margin: 0 0 5pt; font-size: 10pt; line-height: 1.26; }
.steps .tm { flex: 0 0 46pt; text-align: center; }
.steps .tm b { display: block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 11pt; border-radius: 4pt; padding: 2pt 0 3pt; }
.steps .tm span { display: block; font-family: 'Oswald'; font-weight: 300; font-size: 9.5pt; margin-top: 2pt; }
.steps .tx b.hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12pt; letter-spacing: .02em; }
.steps .tx .opt { font-family: 'Oswald'; font-weight: 500; font-size: 9pt; background: ACCENT; border-radius: 3pt; padding: 1pt 5pt; margin-left: 4pt; letter-spacing: .05em; }
.say { font-style: italic; }
.meta { display: flex; gap: 10pt; margin: 8pt 0 2pt; }
.meta > div { flex: 1; border: 1.3pt solid #000; border-radius: 7pt; padding: 4pt 8pt; font-size: 9.8pt; line-height: 1.25; }
.meta b.k { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 10pt; letter-spacing: .05em; border-bottom: 2.5pt solid ACCENT; margin-bottom: 3pt; }
.rd { border: 1.4pt solid #000; border-radius: 8pt; padding: 8pt 12pt 4pt; margin: 8pt 0 6pt; }
.rd p { font-size: 11pt; line-height: 1.38; margin: 0 0 6pt; }
.rd ol { margin: 0 0 5pt; padding-left: 16pt; }
.rd li { font-size: 11.2pt; line-height: 1.38; margin: 0 0 3pt; }
.chips { display: flex; gap: 6pt; margin: 6pt 0 0; align-items: center; font-size: 10pt; }
.chips b { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; letter-spacing: .06em; font-size: 9.5pt; }
.chips i { font-style: normal; font-family: 'Oswald'; font-weight: 500; font-size: 10pt; border: 1.2pt solid #000; border-radius: 10pt; padding: 0 8pt; }
.q .ln2 { height: 19pt; }
.q { margin: 0 0 8pt; font-size: 11.6pt; line-height: 1.3; }
.q .qn { font-family: 'Oswald'; font-weight: 700; background: #000; color: #fff; border-radius: 3pt; padding: 0 5pt; margin-right: 4pt; font-size: 10pt; }
.opts { display: grid; grid-template-columns: 1fr 1fr; gap: 3pt 14pt; margin: 3pt 0 0 20pt; font-size: 11pt; }
.opts div { display: flex; gap: 5pt; }
.opts b { font-family: 'Oswald'; font-weight: 700; }
.q .ln2 { margin-left: 20pt; }
.part2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; letter-spacing: .04em; margin: 7pt 0 4pt; border-bottom: 2.5pt solid ACCENT; display: inline-block; }
.stg { display: flex; align-items: center; gap: 10pt; border: 1.4pt solid #000; border-radius: 8pt; padding: 17pt 10pt; margin: 0 0 14pt; }
.stg .no { flex: 0 0 30pt; height: 30pt; border-radius: 50%; background: ACCENT; border: 1.6pt solid #000; font-family: 'Oswald'; font-weight: 700; font-size: 16pt; text-align: center; line-height: 27pt; }
.stg .nm { flex: 0 0 82pt; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; letter-spacing: .02em; }
.stg .ds { flex: 1; font-size: 11pt; line-height: 1.25; }
.stg .wh { flex: 0 0 120pt; font-size: 9.5pt; line-height: 1.2; border-left: 1.2pt solid #000; padding-left: 8pt; }
.stg .wh b { display: block; font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; letter-spacing: .06em; font-size: 8.5pt; }
.clue { display: flex; align-items: center; gap: 9pt; margin: 0 0 13pt; font-size: 11.4pt; line-height: 1.25; }
.clue .bx { flex: 0 0 26pt; height: 24pt; border: 1.4pt solid #000; border-radius: 5pt; }
.blank { display: inline-block; min-width: 90pt; border-bottom: 1pt solid #000; }
.bank { display: flex; flex-wrap: wrap; gap: 6pt; margin: 3pt 0 6pt; }
.bank span { font-family: 'Oswald'; font-weight: 500; font-size: 11pt; border: 1.3pt solid #000; border-radius: 12pt; padding: 1pt 11pt; text-transform: uppercase; letter-spacing: .04em; }
.mrow { display: flex; gap: 22pt; }
.mrow > div { flex: 1; min-width: 0; }
.mj, .mt { display: flex; gap: 7pt; align-items: flex-start; margin: 0 0 13pt; font-size: 11.4pt; line-height: 1.25; }
.mj .bx { flex: 0 0 26pt; height: 22pt; border: 1.4pt solid #000; border-radius: 5pt; margin-top: -2pt; }
.mj b, .mt b { font-family: 'Oswald'; font-weight: 700; }
.mt .lt { flex: 0 0 20pt; height: 20pt; border-radius: 50%; background: ACCENT; border: 1.4pt solid #000; font-family: 'Oswald'; font-weight: 700; font-size: 11pt; text-align: center; line-height: 17pt; margin-top: -1pt; }
.blk { display: flex; gap: 8pt; border: 1.4pt solid #000; border-radius: 8pt; margin: 0 0 4pt; padding: 4pt 8pt; align-items: stretch; }
.blk .tm { flex: 0 0 62pt; font-family: 'Oswald'; font-weight: 700; font-size: 11.5pt; background: #000; color: #fff; border-radius: 5pt; text-align: center; padding-top: 7pt; }
.blk .ft { flex: 1; font-size: 10pt; }
.blk .ft .fl { margin: 0 0 4pt; font-size: 10pt; }
.card { border: 2.2pt solid #000; border-radius: 14pt; padding: 12pt 14pt 10pt; margin-top: 8pt; }
.card .fl { margin-bottom: 13pt; }
.card .bar { background: ACCENT; border-radius: 7pt; padding: 3pt 10pt; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12pt; letter-spacing: .05em; margin: 0 0 8pt; }
.stars { display: flex; gap: 4pt; align-items: center; margin: 4pt 0 0; font-size: 10.5pt; }
.stars b { font-weight: 600; margin-right: 6pt; }
.ticket { border: 1.6pt dashed #000; border-radius: 10pt; padding: 10pt 14pt 8pt; margin: 0 0 24pt; }
.ticket .fl { margin-bottom: 14pt; }
.ticket .th { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13pt; letter-spacing: .04em; margin: 0 0 6pt; }
.ticket .th span { background: ACCENT; border-radius: 3pt; padding: 0 6pt; margin-left: 6pt; font-size: 10pt; }
.sc { display: flex; gap: 8pt; align-items: center; font-size: 10.5pt; margin: 2pt 0 8pt; }
.sc i { font-style: normal; font-family: 'Oswald'; font-weight: 700; width: 24pt; height: 24pt; border: 1.4pt solid #000; border-radius: 50%; text-align: center; line-height: 21pt; }
.cover { align-items: center; justify-content: space-between; padding: 0.5in 0.6in 0.5in; }
.store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.ctitle { text-align: center; }
.ctitle .a { font-family: 'Oswald'; font-weight: 700; font-size: 34pt; line-height: 1; letter-spacing: .02em; }
.ctitle .b { white-space: nowrap; font-family: 'Oswald'; font-weight: 700; font-size: 60pt; line-height: .95; letter-spacing: .01em; }
.ctitle .c { font-family: 'Oswald'; font-weight: 300; font-size: 16pt; margin-top: 8pt; }
.cband { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 14pt;
         letter-spacing: .08em; text-transform: uppercase; padding: 8pt 0 9pt; border-radius: 4pt; }
.cband em { font-style: normal; color: ACCENT; }
table.k { border-collapse: collapse; width: 100%; font-size: 10.2pt; margin: 0 0 4pt; }
table.k td { border-bottom: .6pt solid #999; padding: 3pt 4pt; vertical-align: top; line-height: 1.2; }
table.k td.q1 { white-space: nowrap; font-family: 'Oswald'; font-weight: 700; width: 34pt; }
table.k td.q2 { white-space: nowrap; font-family: 'Oswald'; font-weight: 700; color: #000; width: 22pt; }
.kh { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; letter-spacing: .03em; margin: 5pt 0 2pt; border-bottom: 2.5pt solid ACCENT; display: inline-block; }
.wb { display: inline-block; width: 38pt; height: 21pt; border: 1.4pt solid #000; border-radius: 5pt; vertical-align: middle; }
.wb.s { width: 26pt; height: 20pt; }
.cw { display: flex; align-items: center; gap: 10pt; margin: 0 0 11pt; font-size: 13pt; }
.cw b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .03em; flex: 1; }
.cw .num { font-family: 'Oswald'; font-weight: 700; font-size: 11pt; width: 18pt; flex: 0 0 18pt; }
.chant { display: flex; align-items: stretch; gap: 7pt; margin: 0 0 9pt; }
.chant .lb { flex: 0 0 52pt; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12pt; align-self: center; letter-spacing: .03em; }
.chant .bt { flex: 1; border: 1.5pt solid #000; border-radius: 8pt; padding: 3pt 4pt 4pt; text-align: center; min-height: 52pt; }
.chant .bt i { display: block; font-style: normal; font-family: 'Oswald'; font-weight: 500; font-size: 8.5pt; text-align: left; letter-spacing: .05em; }
.chant .bt b { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; letter-spacing: .03em; height: 20pt; line-height: 20pt; }
.chant .bt .wb { width: 30pt; height: 17pt; margin-top: 2pt; }
.chant .tt { flex: 0 0 62pt; align-self: center; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 9pt; text-transform: uppercase; letter-spacing: .05em; }
.chant .tt .wb { display: block; margin: 2pt auto 0; width: 34pt; height: 21pt; }
.pillrow { display: flex; flex-wrap: wrap; gap: 6pt; margin: 3pt 0 8pt; }
.pillrow span { font-family: 'Oswald'; font-weight: 500; font-size: 11pt; border: 1.3pt solid #000; border-radius: 12pt; padding: 1pt 11pt; text-transform: uppercase; letter-spacing: .04em; }
.oo { display: flex; gap: 8pt; margin: 0 0 4pt; }
.oo span { flex: 1; text-align: center; border: 1.4pt solid #000; border-radius: 7pt; padding: 5pt 2pt; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12pt; letter-spacing: .03em; }
table.sg { border-collapse: separate; border-spacing: 5pt; width: 100%; margin: 4pt 0 6pt; table-layout: fixed; }
table.sg th { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 9.5pt; letter-spacing: .03em; padding: 0 0 2pt; line-height: 1.1; }
table.sg td { border: 1.5pt solid #000; border-radius: 6pt; height: 27pt; }
table.sg td.rl { border: 0; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; width: 58pt; text-align: right; padding-right: 4pt; }
table.sg td.on { background: #000; }
table.sg th.rl { width: 58pt; }
.ctr { font-family: 'Oswald'; font-weight: 700; }
.sect { margin: 0 0 4pt; font-size: 11pt; line-height: 1.3; }
.sect b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .03em; }
.bhv { border: 1.4pt solid #000; border-radius: 8pt; padding: 6pt 10pt 2pt; margin: 6pt 0 4pt; }
.bhv .fl { margin: 0 0 9pt; }
.bhv .no { display: inline-block; font-family: 'Oswald'; font-weight: 700; background: ACCENT; border: 1.2pt solid #000; border-radius: 50%; width: 17pt; height: 17pt; text-align: center; line-height: 14pt; font-size: 10pt; margin-right: 2pt; }
.sp .steps li { font-size: 11.2pt; line-height: 1.3; margin-bottom: var(--g, 11pt); }
.sp .steps .tm { flex: 0 0 50pt; }
.sp .steps .tm b { font-size: 12pt; }
.sp .steps .tm span { font-size: 10pt; }
.sp .steps .tx b.hd { font-size: 13pt; }
.sp .meta > div { font-size: 10.6pt; }
.rdb .rd p { font-size: 11.6pt; line-height: 1.4; margin-bottom: 7pt; }
.rdb .q { font-size: 11.8pt; margin-bottom: 9pt; }
.rdb .opts { font-size: 11.2pt; }
.rdc .rd p { font-size: 10.8pt; line-height: 1.34; margin-bottom: 5pt; }
.rdc .q { margin-bottom: 6pt; }
.rdc .q .ln2 { height: 17pt; }
.kp.kc table.k { font-size: 11.4pt; }
.kp.kc table.k td { padding: 4.6pt 4pt; }
.ws .fl { margin-bottom: var(--fg, 17pt); font-size: 12pt; }
.ws .part2 { margin-top: 12pt; font-size: 12.5pt; }
.ws .how { font-size: 12pt; }
.kp table.k { font-size: 11.4pt; }
.kp table.k td { padding: 4.8pt 5pt; }
.p-k1 table.k { font-size: 10.6pt; } .p-k1 table.k td { padding: 3.2pt 4pt; } .p-k2 table.k { font-size: 12.6pt; } .p-k2 table.k td { padding: 8.5pt 5pt; } .p-k3 table.k { font-size: 12.4pt; } .p-k3 table.k td { padding: 10.5pt 5pt; } .p-k4 table.k { font-size: 11.8pt; } .p-k4 table.k td { padding: 6.4pt 5pt; } .p-k5 table.k { font-size: 12pt; } .p-k5 table.k td { padding: 6.6pt 5pt; }
.kp .small { font-size: 10.5pt !important; }
.kp .kh { font-size: 12.5pt; margin: 10pt 0 3pt; }
.fr .fl { margin-bottom: 15pt; font-size: 12pt; }
.fr .how { font-size: 12pt; }
.fr table.t { font-size: 11pt; }
.fr table.t td { padding: 5pt 6pt; }
.fr .part2 { font-size: 12.5pt; margin-top: 12pt; }
.ws .cw { margin-bottom: 17pt; font-size: 14pt; }
.chant.cp { margin-bottom: 6pt; }
.chant.cp .bt { min-height: 0; padding: 3pt 8pt; display: flex; align-items: center; justify-content: space-between; }
.chant.cp .bt i { display: none; }
.chant.cp .bt b { height: 18pt; line-height: 18pt; font-size: 11.5pt; letter-spacing: 0; }
.chant.cp .bt .wb { margin: 0; width: 26pt; height: 18pt; }
.chant.cp .tt .wb { margin-top: 0; }
.tn p, .tn li { font-size: 9.5pt !important; }
""".replace("ACCENT", ACCENT)
def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}</style></head><body>{"".join(pages)}</body></html>')


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"


def foot(right):
    return f'<div class="foot"><span>{COPY}</span><span>{right}</span></div>'


def top(sub, tag, tagsub, ak=False):
    return (f'<div class="top"><div class="h t">{escape(TITLE)}<small>{sub}</small></div>'
            f'<div class="tag"><div class="lv{" ak" if ak else ""}">{tag}</div><div class="ln">{tagsub}</div></div></div>')


NAME = '<div class="name">Name<span></span>Date<span class="d"></span></div>'


def wm(on):
    return '<div class="wm">PREVIEW</div>' if on else ""


def page(sub, tag, tagsub, inner, n, watermark=False, name=False, ak=False, right=None, cls=""):
    r = f"Page {n}" if right is None else f"{right} · Page {n}"
    return (f'<section class="page {cls} p-{KEY_OF.get(n, "")}">{wm(watermark)}{top(sub, tag, tagsub, ak=ak)}{NAME if name else ""}'
            f'<div class="main">{inner}</div>{foot(r)}</section>')


def fl(label):
    return f'<div class="fl"><b>{label}</b><span></span></div>'


def lines(k):
    return '<div class="fbox">' + '<div class="ln2"></div>' * k + '</div>'


def star(size=20):
    return (f'<svg class="st" width="{size}pt" height="{size}pt" viewBox="0 0 24 24" style="display:block">'
            f'<path d="M12 3.2 L14.6 9.2 L21 9.8 L16.2 14.1 L17.6 20.4 L12 17.1 L6.4 20.4 L7.8 14.1 L3 9.8 L9.4 9.2 Z" '
            f'fill="#fff" stroke="#000" stroke-width="1.5" stroke-linejoin="round"/></svg>')



# ---------------------------------------------------------------- drawing helpers (everything is drawn in code, inside its box with padding)
def stick_svg(tokens, cells=None, w=300, nums=True, hi=None):
    """Stick notation. ta: one stem. ti: two stems joined by a beam. taa: stem with an open head, two beats. gap: dashed box.
    hi = index of a token to tint (used on answer keys)."""
    total = row_beats(tokens)
    cells = cells or total
    cw = w / cells
    h = 62 if nums else 52
    o = [f'<svg class="stk" width="{w}pt" height="{h}pt" viewBox="0 0 {w} {h}" style="display:block">',
         f'<rect x="1.4" y="1.4" width="{w - 2.8}" height="{h - 2.8}" rx="8" fill="#fff" stroke="#000" stroke-width="1.6"/>']
    for i in range(1, cells):
        o.append(f'<line x1="{cw * i:.2f}" y1="6" x2="{cw * i:.2f}" y2="{h - 6}" stroke="#777" stroke-width="1" stroke-dasharray="2 4"/>')
    b = 0
    for idx, t in enumerate(tokens):
        x0 = cw * b
        span = BEATS[t]
        if hi == idx:
            o.append(f'<rect x="{x0 + 4:.2f}" y="5" width="{cw * span - 8:.2f}" height="{h - 10}" rx="6" fill="{ACCENT}" fill-opacity=".38"/>')
        cx = x0 + cw / 2
        if t == "ta":
            o.append(f'<line x1="{cx:.2f}" y1="10" x2="{cx:.2f}" y2="40" stroke="#000" stroke-width="3.4" stroke-linecap="round"/>')
        elif t == "ti":
            a, c = cx - cw * 0.19, cx + cw * 0.19
            o.append(f'<line x1="{a:.2f}" y1="10" x2="{a:.2f}" y2="40" stroke="#000" stroke-width="3.4" stroke-linecap="round"/>'
                     f'<line x1="{c:.2f}" y1="10" x2="{c:.2f}" y2="40" stroke="#000" stroke-width="3.4" stroke-linecap="round"/>'
                     f'<line x1="{a - 1.7:.2f}" y1="11.4" x2="{c + 1.7:.2f}" y2="11.4" stroke="#000" stroke-width="4.6" stroke-linecap="butt"/>')
        elif t == "taa":
            hx = x0 + cw * 0.5 - 9
            o.append(f'<ellipse cx="{hx:.2f}" cy="38" rx="8.5" ry="6" fill="#fff" stroke="#000" stroke-width="2.6" transform="rotate(-18 {hx:.2f} 38)"/>'
                     f'<line x1="{hx + 8.2:.2f}" y1="36.6" x2="{hx + 8.2:.2f}" y2="9" stroke="#000" stroke-width="3.4" stroke-linecap="round"/>')
        else:   # gap
            o.append(f'<rect x="{x0 + 6:.2f}" y="7" width="{cw * span - 12:.2f}" height="{h - 14}" rx="7" fill="#fff" stroke="#000" stroke-width="2" stroke-dasharray="5 4"/>')
        b += span
    if nums:
        for i in range(cells):
            o.append(f'<text x="{cw * (i + .5):.2f}" y="{h - 5.5}" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="10" fill="#555">{i + 1}</text>')
    o.append('</svg>')
    return "".join(o)


def dots_svg(xs, w=330, marks=(), nums=False, r=7.2, big=None):
    """A row of beat dots at positions xs (fractions of the width). marks: 1-based dot numbers that get an X (answer keys)."""
    h = 34 if nums else 24
    o = [f'<svg class="dts" width="{w}pt" height="{h}pt" viewBox="0 0 {w} {h}" style="display:block">']
    for i, f in enumerate(xs):
        x = f * w
        o.append(f'<circle cx="{x:.2f}" cy="12" r="{r}" fill="{ACCENT}" stroke="#000" stroke-width="1.6"/>')
        if i + 1 in marks:
            d = r - 1.4
            o.append(f'<path d="M{x - d:.2f} {12 - d:.2f} L{x + d:.2f} {12 + d:.2f} M{x + d:.2f} {12 - d:.2f} L{x - d:.2f} {12 + d:.2f}" stroke="#000" stroke-width="2.4" stroke-linecap="round"/>')
        if nums:
            o.append(f'<text x="{x:.2f}" y="31" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="9.5" fill="#444">{i + 1}</text>')
    o.append('</svg>')
    return "".join(o)


def grid_svg(points, ncol=4, w=150, h=96, connect=False, empty=False):
    """A five-rung pitch ladder. points = [(column, rung, label)], rung 0 is the lowest. Rails left and right, rungs across."""
    pad_y, pad_x = 15, 16
    step = (h - 2 * pad_y) / 4
    o = [f'<svg class="grd" width="{w}pt" height="{h}pt" viewBox="0 0 {w} {h}" style="display:block">',
         f'<rect x="1.4" y="1.4" width="{w - 2.8}" height="{h - 2.8}" rx="7" fill="#fff" stroke="#000" stroke-width="1.5"/>']
    for k in range(5):
        y = pad_y + step * (4 - k)
        o.append(f'<line x1="{pad_x - 4}" y1="{y:.2f}" x2="{w - pad_x + 4}" y2="{y:.2f}" stroke="#555" stroke-width="1.2"/>')
    xs = [pad_x + 6 + (w - 2 * pad_x - 12) * c / (ncol - 1) for c in range(ncol)]
    pts = [(xs[c], pad_y + step * (4 - k), lab) for c, k, lab in points]
    if connect and len(pts) > 1:
        o.append('<polyline points="' + " ".join(f"{x:.2f},{y:.2f}" for x, y, _ in pts) + '" fill="none" stroke="#000" stroke-width="2.4" stroke-linejoin="round"/>')
    for x, y, lab in pts:
        if lab:
            o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="9.5" fill="#fff" stroke="#000" stroke-width="1.8"/>'
                     f'<text x="{x:.2f}" y="{y + 4.6:.2f}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="13">{lab}</text>')
        else:
            o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="6" fill="{ACCENT}" stroke="#000" stroke-width="1.6"/>')
    o.append('</svg>')
    return "".join(o)


def shape_svg(k, size=24):
    """Pat = circle, clap = star, tap = triangle. Drawn inside a 24-unit box with padding at least the stroke width."""
    if k == "P":
        body = f'<circle cx="12" cy="12" r="8.2" fill="#000"/>'
    elif k == "C":
        pts = []
        for i in range(10):
            ang = -math.pi / 2 + i * math.pi / 5
            rr = 9.6 if i % 2 == 0 else 4.1
            pts.append(f"{12 + rr * math.cos(ang):.2f},{12.5 + rr * math.sin(ang):.2f}")
        body = f'<polygon points="{" ".join(pts)}" fill="{ACCENT}" stroke="#000" stroke-width="1.5" stroke-linejoin="round"/>'
    else:
        body = f'<polygon points="12,4.2 20,19.2 4,19.2" fill="#fff" stroke="#000" stroke-width="2.2" stroke-linejoin="round"/>'
    return f'<svg width="{size}pt" height="{size}pt" viewBox="0 0 24 24" style="display:block">{body}</svg>'


def cell(k, big=False):
    sz = {"big": 27, "sm": 15, "": 22}["big" if big is True else ("sm" if big == "sm" else "")]
    return f'<div class="pcell{" big" if big is True else (" sm" if big == "sm" else "")}">{shape_svg(k, sz) if k else ""}</div>'


def pat_row(seq, blanks=(), boxes=False, big=False):
    """A row of shape cells; seq is a string of P/C/T; indexes in blanks are left empty for the child to draw."""
    out = ""
    for i, k in enumerate(seq):
        out += f'<div class="pu">{cell("" if i in blanks else k, big)}{wb("s") if boxes else ""}</div>'
    return f'<div class="prow{" sm" if big == "sm" else ""}">{out}</div>'


def sym_big(kind):
    """A big (loud) or small (soft) dot for worksheet 5B."""
    r = 11 if kind == "big" else 4.5
    return (f'<svg width="30pt" height="26pt" viewBox="0 0 30 26" style="display:inline-block;vertical-align:middle">'
            f'<circle cx="15" cy="13" r="{r}" fill="#000"/></svg>')


# ---------------------------------------------------------------- extra CSS for this product (large print for grades 1-2)
CSS_EXTRA = """
.pl { display: inline-block; font-family: 'Oswald'; font-weight: 500; font-size: 14.5pt; border: 1.6pt solid #000; border-radius: 16pt; padding: 1pt 13pt 2pt; text-transform: uppercase; letter-spacing: .05em; white-space: nowrap; background: #fff; }
.pls { display: flex; gap: 8pt; align-items: center; }
.wr { display: flex; align-items: center; gap: 10pt; margin: 0 0 var(--mg, 8pt); }
.wr .nb { flex: 0 0 22pt; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; }
.wr .ct { flex: 1; min-width: 0; }
.wr .an { flex: 0 0 auto; display: flex; align-items: center; gap: 6pt; font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .04em; text-transform: uppercase; }
.big16 { font-size: 16pt; }
.wd { font-family: 'Oswald'; font-weight: 700; font-size: 18pt; text-transform: uppercase; letter-spacing: .03em; min-width: 88pt; }
.rbox { border: 1.5pt solid #000; border-radius: 9pt; padding: 6pt 10pt; margin: 0 0 8pt; }
.dbox { border: 1.5pt solid #000; border-radius: 9pt; position: relative; height: var(--dh, 1.1in); margin: 3pt 0 6pt; }
.dbox .lb { position: absolute; left: 10pt; top: 5pt; right: 10pt; font-size: 12.5pt; font-weight: 600; }
.dbox .in { position: absolute; left: 10pt; right: 10pt; bottom: 7pt; }
.rd2 { border: 1.8pt solid #000; border-radius: 12pt; padding: 10pt 16pt 5pt; margin: 8pt 0 8pt; position: relative; }
.rd2 .lab { font-family: 'Oswald'; font-weight: 500; font-size: 10pt; letter-spacing: .12em; text-transform: uppercase; background: ACCENT; border: 1.2pt solid #000; border-radius: 4pt; padding: 0 7pt; display: inline-block; margin: 0 0 5pt; }
.rd2 p { font-size: 15.4pt; line-height: 1.42; margin: 0 0 7pt; }
.q2 { margin: 0 0 11pt; }
.q2 .qt { font-size: 14.4pt; line-height: 1.25; font-weight: 600; }
.q2 .qn { font-family: 'Oswald'; font-weight: 700; background: #000; color: #fff; border-radius: 4pt; padding: 0 6pt 1pt; margin-right: 6pt; font-size: 12pt; }
.q2 .ch { display: flex; flex-wrap: wrap; gap: 7pt; margin: 5pt 0 0 28pt; }
.q2 .ch span { display: inline-flex; align-items: center; gap: 6pt; border: 1.5pt solid #000; border-radius: 16pt; padding: 1pt 12pt 2pt 7pt; font-size: 14pt; }
.q2 .ch i { display: inline-block; width: 12pt; height: 12pt; border: 1.5pt solid #000; border-radius: 50%; }
.q2 .ch b { font-family: 'Oswald'; font-weight: 700; font-size: 12pt; }
.prow { display: flex; gap: 6pt; align-items: flex-start; flex-wrap: nowrap; }
.pu { display: flex; flex-direction: column; align-items: center; gap: 3pt; }
.pcell { width: 31pt; height: 31pt; border: 1.5pt solid #000; border-radius: 7pt; display: flex; align-items: center; justify-content: center; background: #fff; }
.pcell.big { width: 38pt; height: 38pt; }
.pcell.sm { width: 22pt; height: 22pt; border-radius: 5pt; border-width: 1.2pt; }
.prow.sm { gap: 3pt; }
.leg { display: flex; gap: 18pt; border: 1.5pt solid #000; border-radius: 10pt; padding: 6pt 12pt; margin: 4pt 0 8pt; align-items: center; justify-content: space-between; }
.leg div { display: flex; align-items: center; gap: 7pt; font-family: 'Oswald'; font-weight: 700; font-size: 14.5pt; text-transform: uppercase; letter-spacing: .03em; }
.leg small { font-family: 'Source Sans 3'; font-weight: 400; font-size: 11pt; text-transform: none; letter-spacing: 0; }
.mj2 { display: flex; gap: 22pt; }
.mj2 > div { flex: 1; min-width: 0; }
.cl { display: grid; grid-template-columns: 1fr 1fr; gap: 3pt 24pt; }
.eq { font-family: 'Oswald'; font-weight: 500; font-size: 20pt; display: flex; align-items: center; gap: 10pt; margin: 0 0 9pt; }
.eq .wb { width: 44pt; height: 28pt; }
.logt { border-collapse: collapse; width: 100%; margin: 4pt 0 8pt; }
.logt td, .logt th { border: 1.5pt solid #000; padding: 4pt 7pt; text-align: center; }
.logt th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 12pt; background: #000; color: #fff; letter-spacing: .05em; }
.logt td.w { height: 62pt; }
.logt .pl { font-size: 12.5pt; padding: 0 8pt 1pt; margin: 2pt; }
.kdr { display: block; margin: 2pt 0 5pt; }
.ws2 .how { font-size: 13.5pt; line-height: 1.28; margin: 6pt 0 4pt; }
.ws2 .part2 { font-size: 14pt; margin-top: 8pt; }
.p-b2 .part2, .p-b4 .part2 { margin-top: 3pt; } .p-a1 { --mg: 15pt; } .p-a1 .rbox { margin-bottom: 11pt; padding: 8pt 12pt; } .p-b1 .eq { margin-bottom: 11pt; font-size: 22pt; } .p-b1 .eq .wb { width: 50pt; height: 32pt; }
.p-a2 { --mg: 5pt; } .p-b2 { --mg: 4pt; } .p-b2 .how { margin: 1pt 0 3pt !important; }
.p-a3 { --mg: 7.5pt; } .p-b3 { --mg: 9pt; } .p-a4 { --mg: 11pt; } .p-b4 { --mg: 8pt; } .p-a5 { --mg: 9.5pt; } .p-b5 { --mg: 9pt; }
.p-a5 .part2 { margin-top: 6pt; } .p-a5 .pl { padding: 0 11pt 1pt; font-size: 13.5pt; }
.p-start .fl { margin-bottom: 18pt; } .p-start .part2 { margin-top: 17pt; } .p-overview table.t td { padding: 11pt 6pt; } .p-overview .part2 { margin-top: 18pt; }
.p-tix .tk { margin-bottom: 7pt; padding: 7pt 14pt 8pt; } .p-tix .tk .ln2 { height: 18pt; } .p-tix .tk .qq { margin-bottom: 2pt; font-size: 13pt; }
.tk .pls { margin: 3pt 0 6pt; }
.cover .panel2 { width: 7.3in; background: ACCENT; border-radius: 14pt; padding: 0.26in 0.3in; display: flex; gap: 0.3in; align-items: center; }
.cover .panel2 .card { background: #fff; border-radius: 10pt; width: 3.6in; padding: 0.12in; display: flex; }
.cover .panel2 .card img { width: 100%; display: block; }
.cover .panel2 .chp { flex: 1; display: flex; flex-direction: column; gap: 7pt; }
.cover .panel2 .chp div { background: #fff; border: 1.6pt solid #000; border-radius: 16pt; font-family: 'Oswald'; font-weight: 700; font-size: 13.5pt; letter-spacing: .04em; padding: 3pt 10pt 4pt; white-space: nowrap; }
.cover .panel2 .chp div i { font-style: normal; display: inline-block; background: #000; color: #fff; border-radius: 50%; width: 16pt; height: 16pt; text-align: center; line-height: 16pt; font-size: 10pt; margin-right: 6pt; }
.sp .steps li { font-size: 11.6pt; line-height: 1.3; }
.sp .steps .tx b.hd { font-size: 13pt; }
.sp .meta > div { font-size: 11pt; }
.tk { border: 1.6pt dashed #000; border-radius: 10pt; padding: 8pt 14pt 4pt; margin: 0 0 11pt; }
.tk .th { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12.5pt; letter-spacing: .04em; margin: 0 0 4pt; }
.tk .th span { background: ACCENT; border-radius: 3pt; padding: 0 6pt; margin-left: 8pt; font-size: 10pt; }
.tk .qq { font-size: 13pt; line-height: 1.25; margin: 0 0 6pt; }
.pls.sm .pl { font-size: 11.5pt; padding: 0 8pt 1pt; letter-spacing: .03em; }
.pls.sm { gap: 4pt; }
.p-k1 table.k { font-size: 11.6pt; } .p-k1 table.k td { padding: 6.4pt 5pt; }
.p-k2 table.k { font-size: 10.8pt; } .p-k2 table.k td { padding: 4pt 4pt; }
.p-k3 table.k { font-size: 10.6pt; } .p-k3 table.k td { padding: 2.6pt 4pt; }
.p-k4 table.k { font-size: 11pt; } .p-k4 table.k td { padding: 3.4pt 4pt; }
.p-k5 table.k { font-size: 10.6pt; } .p-k5 table.k td { padding: 2.4pt 4pt; }
""".replace("ACCENT", ACCENT)
CSS = CSS + CSS_EXTRA


# ---------------------------------------------------------------- derived answers (all computed from the data above)
SOUND_ANS = {w: k for w, k in SOUND_WORDS}
PAIR_HIGHER = ["A" if a > b else "B" for a, b in LADDER_PAIRS]
CONTOUR_KIND = [contour_kind(c) for c in CONTOURS]
NEXT_ANS = [next_shape(u, n) for u, n in NEXT_SEQ]
MATCH2_LET = [letter(opts.index(row_text(r))) for r, opts in MATCH2]
COUNT2_ANS = [row_sounds(r) for r in COUNT2]
BEATROWS2_ANS = [row_beats(r) for r in BEATROWS2]
GAP_FULL = [fill_gap(r, t) for r, t in GAPROWS2]
SUMS_ANS = [a + b for a, b in BEAT_SUMS]
MARKS_ANS = [list(range(k, n + 1, k)) for n, k in MARKS]
STEADY_ANS = [letter(s) for s, _, _ in STEADY_PAIRS]
WORDS4 = lambda row: ", ".join(SHAPES[c][0] for c in row)


def mark_text(m):
    return ", ".join(str(x) for x in m)


# ---------------------------------------------------------------- lesson scripts: (minutes, optional, title, text, words to say)
def _p(n):
    return f"pages {IX[f'r{n}']}–{IX[f'b{n}']}"


STEPS = {
    1: [(3, False, "Set the room",
         f"Hand out the read-aloud page and both worksheets for Day 1 ({_p(1)}). Pencils out. Find a wall clock or a watch with a ticking second hand.",
         "Today we are beat buddies. We are going to find the beat and keep it steady."),
        (6, False, "Find the beat together",
         "Watch the second hand. Pat your own knees once for each tick (one pat each second). Students copy you. Keep going for 20 seconds, stop, then start again. "
         "No ticking clock? Say “tick” out loud at the speed of a calm walk and pat along.",
         "Pat with me. Pat, pat, pat, pat. Keep it steady, like a clock. It must not get faster or slower."),
        (6, False, "Read-aloud page",
         f"Read the text on page {IX['r1']} aloud, slowly, once. Then read each question and its three choices; students circle one. Walk around and help with the drawing.",
         "Listen with your ears first. Then I will read the questions and you will circle your answer."),
        (8, False, "Worksheet 1A",
         f"Page {IX['a1']}. Do Part A together: students point to each dot with a pencil as they count. Students do Part B on their own, then check with a neighbor, and draw a steady row of 6 dots in Part C.",
         "Point to each dot as you count. In Part B, which row has dots the same distance apart? That is the steady one."),
        (7, False, "Worksheet 1B",
         f"Page {IX['b1']}. Read the directions for each part aloud. Parts A and B first, then Part C (draw your own steady beat).",
         "Put an X on every fourth dot. Use your finger to count first."),
        (5, True, "March in place",
         "Students stand. Pat your knees at the clock’s ticks and let students march quietly in place with you for one minute. Stop. Sit down.",
         "March to my pat. Stay together. If I pat faster, you will notice it is not steady any more.")],
    2: [(3, False, "Set the room",
         f"Hand out the read-aloud page and both worksheets for Day 2 ({_p(2)}). Write three words on the board: ta, ti-ti, ta-a.",
         "Today we learn little words for long and short sounds."),
        (6, False, "Say the words",
         "Say each word slowly, once per step, like walking: “ta, ta, ta, ta.” Then say “ta, ta, ti-ti, ta” and say ti-ti quickly, as two sounds in one step, like “tee-tee.” "
         "Students say it back and tap one finger on the desk for each step. A student who already knows how it goes may lead.",
         "Ta is one step. Ti-ti is two quick sounds in one step. Say it with me: ta, ta, ti-ti, ta."),
        (6, False, "Read-aloud page",
         f"Read page {IX['r2']} aloud, slowly. Then read each question and its choices; students circle one. In the drawing box they draw one stick for each ta and two joined sticks for ti-ti.",
         "Listen for how many beats each word gets. Then circle your answers."),
        (8, False, "Worksheet 2A",
         f"Page {IX['a2']}. In Part A each row of sticks matches one set of words. Read the three choices for each row aloud and let students circle one. In Part B they count every sound: a ti-ti has two.",
         "Read the sticks from left to right. One stick is one sound. Two sticks joined by a line are two quick sounds."),
        (7, False, "Worksheet 2B",
         f"Page {IX['b2']}. Part A: count the beats in each row. Part B: each row is missing one beat, and the page says which sound to draw. Part C: students make their own row and say it with the words.",
         "Count the beats. A ta-a gets two. Draw the missing sound in the dashed box."),
        (5, True, "Say the row",
         f"Choose a row from Worksheet 2B, Part B ({pg('b2')}) after students have filled it in. Read the words aloud with the class, one word for each step, and tap on the desk.",
         "Let us say the row together. Ready? Say it with the words.")],
    3: [(3, False, "Set the room",
         f"Hand out the read-aloud page and both worksheets for Day 3 ({_p(3)}). Pencils out.",
         "Today we listen for high sounds and low sounds."),
        (6, False, "High and low words",
         "Read this list aloud. Students reach one hand up for a high word and down toward the floor for a low word: tweet, boom, squeak, thud, whistle, rumble. "
         "If you like, read the high words in a high voice and the low words in a low voice. If you do not want to do voices, just read the words and point up or down.",
         "High sounds go up here. Low sounds go down here. Show me with your hand."),
        (6, False, "Read-aloud page",
         f"Read page {IX['r3']} aloud, slowly. Then read each question and its three choices; students circle one. Help with the drawing of the arrow.",
         "Listen for the words high and low. Then circle your answers."),
        (8, False, "Worksheet 3A",
         f"Page {IX['a3']}. Read each word in Part A aloud and let students circle HIGH or LOW. In Part B each ladder has an A and a B: the dot that is higher up on the ladder is the higher sound.",
         "On the ladder, higher up means a higher sound. Which letter is higher?"),
        (7, False, "Worksheet 3B",
         f"Page {IX['b3']}. Part A: each little ladder shows a sound that goes up, goes down or stays the same. Part B: students draw their own lines.",
         "Follow the line with your finger. Does it climb up, go down, or stay flat?"),
        (5, True, "Hand ladder",
         "Read the words on the board slowly, one at a time: squeak, then thud, then whistle, then growl. Students move a hand up or down the ladder in the air to show how high or low each one is.",
         "Where does this word live on the ladder, up high or down low?")],
    4: [(3, False, "Set the room",
         f"Hand out the read-aloud page and both worksheets for Day 4 ({_p(4)}). Pencils out.",
         "Today our bodies are the instruments. We do not need anything else."),
        (6, False, "Three body sounds",
         f"Show the three sounds and have students copy: pat both knees, clap both hands, tap both shoulders. Then read the first row of Worksheet 4A aloud ({pg('a4')}): "
         "“pat, pat, clap, clap.” Do the movements as you say the words, one word for each step, and have students copy.",
         "Pat is knees. Clap is hands. Tap is shoulders. One sound for each step."),
        (6, False, "Read-aloud page",
         f"Read page {IX['r4']} aloud, slowly. Then read each question and its three choices; students circle one. In the drawing box they draw the shape that comes next.",
         "Listen for the word pattern. Then circle your answers."),
        (8, False, "Worksheet 4A",
         f"Page {IX['a4']}. Part A: students write P, C or T under each shape, then do the row with their hands. Part B: students draw the next shape in each repeating pattern.",
         "A circle is pat. A star is clap. A triangle is tap. What comes next in the pattern?"),
        (7, False, "Worksheet 4B",
         f"Page {IX['b4']}. Part A: match the words to the row of shapes. Part B: students make two patterns of their own and do them quietly with their hands. Part C: circle the one row that repeats.",
         "Read the words, then find the shapes that say the same thing."),
        (5, True, "Pattern show",
         "A few volunteers stand and read their own pattern from Worksheet 4B, Part B, aloud as words while the class copies it with their hands.",
         "Read us your pattern. We will copy you.")],
    5: [(3, False, "Set the room",
         f"Hand out the read-aloud page and both worksheets for Day 5 ({_p(5)}). Pencils out. Have a watch or clock.",
         "Today we are going on a listening walk, right here in our classroom."),
        (6, False, "One quiet minute",
         "Students sit still with their eyes closed or looking at one spot. Use your watch: one minute of silence, listening. Then ask what they heard and write a few sounds on the board. "
         "For each one ask: loud or soft?",
         "Do not talk. Just listen. I will tell you when the minute is over."),
        (6, False, "Read-aloud page",
         f"Read page {IX['r5']} aloud, slowly. Then read each question and its three choices; students circle one. Help with the drawing.",
         "Listen for loud and soft, fast and slow. Then circle your answers."),
        (8, False, "Worksheet 5A",
         f"Page {IX['a5']}. Read each word aloud and let students circle LOUD or SOFT in Part A, and FAST or SLOW in Part B.",
         "Think about the sound in your head. Is it loud or soft? Is it fast or slow?"),
        (7, False, "Worksheet 5B",
         f"Page {IX['b5']}. Do one more quiet minute and let students fill in the listening log. Then Part B (big dot, small dot) and Part C (draw).",
         "Listen again for one minute. Write or draw three sounds you hear, and circle how each one sounds."),
        (5, True, "Share a sound",
         "Three or four students tell the class one sound from their log and say whether it was loud or soft, fast or slow, high or low.",
         "Tell us one sound you heard. Was it loud or soft?")],
}
MIN_FULL = {n: sum(s[0] for s in STEPS[n]) for n in STEPS}
MIN_SHORT = {n: sum(s[0] for s in STEPS[n] if not s[1]) for n in STEPS}
MINS_TEXT = {n: f"{MIN_SHORT[n]}–{MIN_FULL[n]} min" for n in STEPS}
ALL_MIN_LO, ALL_MIN_HI = min(MIN_SHORT.values()), max(MIN_FULL.values())

EARLY = {1: "Early finishers: on the back of Worksheet 1B, draw a row of 12 dots with the same space between them.",
         2: "Early finishers: on the back of Worksheet 2B, draw a second row of sticks that has 4 beats, and write its words.",
         3: "Early finishers: on the back of Worksheet 3B, draw a line that goes up and then comes down.",
         4: "Early finishers: on the back of Worksheet 4B, make a pattern with all three shapes in it.",
         5: "Early finishers: on the back of Worksheet 5B, draw the loudest sound you can think of."}

PARTS = [  # (label, first key, last key, use)
    ("Teacher notes", "teacher", "teacher", "How it works, set-up, timing, standards"),
    ("Sub start page and overview", "start", "overview", "Where things are, behavior plan, which day to pick"),
    ("Day 1: Beat Buddies", "s1", "b1", "Sub script, read-aloud page, 2 worksheets"),
    ("Day 2: Long and Short", "s2", "b2", "Sub script, read-aloud page, 2 worksheets"),
    ("Day 3: High and Low", "s3", "b3", "Sub script, read-aloud page, 2 worksheets"),
    ("Day 4: Body Patterns", "s4", "b4", "Sub script, read-aloud page, 2 worksheets"),
    ("Day 5: Listening Walk", "s5", "b5", "Sub script, read-aloud page, 2 worksheets"),
    ("Answer keys, days 1 to 5", "k1", "k5", "Read-aloud pages and worksheets, one page per day"),
    ("Exit tickets", "tix", "tix", "Five cut-apart tickets, one per day"),
    ("Note-back form", "note", "note", "For the sub to complete and leave"),
    ("Terms of use and thank you", "terms", "terms", "License, credits and a rating request"),
]

CB = ('<svg width="11pt" height="11pt" viewBox="0 0 11 11" style="display:inline-block;vertical-align:-2pt">'
      '<rect x=".7" y=".7" width="9.6" height="9.6" rx="2" fill="#fff" stroke="#000" stroke-width="1.2"/></svg>')


def wb(cls=""):
    return f'<i class="wb {cls}"></i>'


def ak_right(n):
    return f"Answer key on page {IX[f'k{n}']}"


GAP = {1: 12, 2: 11, 3: 12, 4: 11, 5: 12}


def lesson_head(n):
    return f"Day {n} · {LESSON_NAMES[n]}"


def pls(*words):
    return '<span class="pls">' + "".join(f'<span class="pl">{w}</span>' for w in words) + '</span>'


# ---------------------------------------------------------------- front pages
def start_page(n, watermark=False):
    plan = "".join(f'<div class="fl"><b>{i}. {lab}</b><span></span></div>'
                   for i, lab in enumerate(["Quiet signal I use", "First reminder (what to say)", "Next step (move a seat, a note on the form)",
                                            "If it continues, send for help to"], 1))
    inner = (f'<div class="how">Teacher: fill this in before you leave. The substitute reads this page first, then the overview on {pg("overview")}.</div>'
             + fl("Class / grade / room:") + fl("Where the day’s pages and copies are:") + fl("Where students turn in work:")
             + fl("A teacher or neighbor who can help:") + fl("Students who need extra help or a quiet spot:")
             + '<div class="part2">Our behavior plan</div><div class="bhv">' + plan + '</div>'
             + fl("Praise or rewards that work in this class:")
             + '<div class="part2">For the substitute</div>'
             f'<ul class="doc" style="font-size:11.8pt;margin:2pt 0 4pt;padding-left:16pt"><li>You do not need any music skills. You read the Say lines, keep time with your watch and read words aloud. No instrument, device or recording is used, and nobody has to sing.</li>'
             f'<li>Each day stands alone. Pick one, or take them in order across several classes ({pg("overview")}).</li>'
             f'<li>Grade 1 and 2 students need the questions and directions read aloud. The scripts tell you when.</li></ul>'
             f'<div class="part2">Please leave for the teacher</div>'
             f'<div style="font-size:12pt;margin:0 0 6pt">{CB} The completed note-back form ({pg("note")})</div>'
             f'<div style="font-size:12pt;margin:0 0 6pt">{CB} All collected worksheets and exit tickets, in class order</div>'
             f'<div style="font-size:12pt;margin:0 0 6pt">{CB} Names of students who were absent, and students who were especially helpful</div>')
    return page("Sub · start here", "START HERE", "teacher fills in", inner, n, watermark, cls="fr")


OVERVIEW_DO = {1: "count beat dots, find the steady row, mark every 2nd and 4th beat, add beats",
               2: "match rows of rhythm sticks to words, count sounds and beats, fill in missing beats",
               3: "sort words into high and low, compare two sounds on a ladder, tell up from down",
               4: "read rows of pat, clap and tap shapes, finish repeating patterns, make their own",
               5: "sort sounds into loud and soft, fast and slow, keep a listening log"}


def overview_page(n, watermark=False):
    rows = ""
    for k in range(1, 6):
        rows += (f"<tr><td><b>{k}. {LESSON_NAMES[k]}</b><br><span class='small'>{LESSON_TOPIC[k]}</span></td><td style='white-space:nowrap'>{MINS_TEXT[k]}</td>"
                 f"<td>{OVERVIEW_DO[k]}</td><td style='white-space:nowrap'>{prange(f's{k}', f'b{k}')}<br><span class='small'>key {IX[f'k{k}']}</span></td></tr>")
    inner = (f'<div class="how">Five days, each complete on its own. Pick the one that suits your class and your time. Every day has the same four parts: '
             f'a sub script, a read-aloud page with three circle questions and a drawing, two worksheets and an answer key.</div>'
             f'<table class="t"><tr><th>Day</th><th>Time</th><th>Students…</th><th>Pages</th></tr>{rows}</table>'
             f'<div class="cols" style="margin-top:6pt"><div><div class="part2">What you need</div>'
             f'<ul class="doc" style="font-size:11.8pt;margin:2pt 0 0;padding-left:16pt"><li>One copy per student of the read-aloud page and two worksheets for your day.</li>'
             f'<li>Pencils. A board or a sheet of paper for you to write on.</li><li>A watch or classroom clock.</li>'
             f'<li>Nothing else: no instrument, no device, no recording, no singing, no music reading.</li></ul></div>'
             f'<div><div class="part2">How to choose</div>'
             f'<ul class="doc" style="font-size:11.8pt;margin:2pt 0 0;padding-left:16pt"><li>One class: any one day. Day 1 and Day 5 are the easiest to start with.</li>'
             f'<li>A short class ({ALL_MIN_LO} minutes): skip the optional last step.</li>'
             f'<li>Several days: take Days 1 to 5 in order.</li>'
             f'<li>Times include the optional step, shown on each script.</li></ul></div></div>'
             f'<div class="part2">Each script tells you</div>'
             f'<p style="font-size:11.8pt;margin:2pt 0 0">How many minutes each step takes, what to do, and the exact words to say (the lines in italics). '
             f'Answer keys are on pages {IX["k1"]}–{IX["k5"]}, and exit tickets are on {pg("tix")}. At the end of the day, complete the note-back form ({pg("note")}).</p>')
    return page("Sub · overview of the five days", "OVERVIEW", "pick a day", inner, n, watermark, cls="fr")


# ---------------------------------------------------------------- sub script page
def script_page(k, n, watermark=False):
    li = ""
    t = 0
    for m, opt, title, text, say in STEPS[k]:
        a = t
        t += m
        tag = '<span class="opt">OPTIONAL</span>' if opt else ""
        li += (f'<li><div class="tm"><b>{m} min</b><span>{a}–{t}</span></div><div class="tx"><b class="hd">{title}</b>{tag}<br>{text}'
               f'<br><span class="say">Say: “{say}”</span></div></li>')
    inner = (f'<div class="meta" style="margin-bottom:8pt"><div><b class="k">Time</b>{MIN_SHORT[k]} to {MIN_FULL[k]} minutes. Skip the optional step for a {MIN_SHORT[k]}-minute class.</div>'
             f'<div><b class="k">You need</b>One copy each of pages {IX[f"r{k}"]}–{IX[f"b{k}"]}, and pencils. No devices, no instruments.</div>'
             f'<div><b class="k">Music skills</b>None. You read aloud, keep time and pat or tap along.</div></div>'
             f'<ol class="steps" style="--g:{GAP[k]}pt">{li}</ol>'
             f'<div class="box" style="margin-top:2pt;font-size:9.8pt;line-height:1.28;padding:5pt 9pt"><b>If time runs short:</b> skip the optional step and let students finish worksheets at home. '
             f'{EARLY[k]} Hand out the exit ticket for this day ({pg("tix")}) in the last two minutes.</div>'
             f'<div class="small" style="margin-top:5pt">Answer key: {pg(f"k{k}")}. Leave notes on the note-back form ({pg("note")}).</div>')
    return page(f"{lesson_head(k)} · sub script", "SUB SCRIPT", MINS_TEXT[k], inner, n, watermark, cls="sp")


# ---------------------------------------------------------------- read-aloud page
def reading_page(r, n, watermark=False):
    paras = "".join(f"<p>{escape(p)}</p>" for p in r["paras"])
    chips = '<div class="chips"><b>Words to listen for:</b>' + "".join(f"<i>{w}</i>" for w in r["words"]) + "</div>"
    qs = ""
    for i, q in enumerate(r["qs"]):
        if q["t"] == "mc":
            opts = "".join(f'<span><i></i>{escape(c)}</span>' for c in q["c"])
            qs += f'<div class="q2"><div class="qt"><span class="qn">{i + 1}</span>{escape(q["q"])}</div><div class="ch">{opts}</div></div>'
        else:
            extra = ""
            if "row" in q:
                extra = f'<div class="in">{stick_svg([], cells=4, w=330)}</div>'
            elif "seq" in q:
                extra = f'<div class="in">{pat_row(q["seq"] + "?", blanks=(len(q["seq"]),))}</div>'
            qs += (f'<div class="q2"><div class="qt"><span class="qn">{i + 1}</span>{escape(q["q"])}</div>'
                   f'<div class="dbox" style="--dh:{1.75 if not extra else 1.5}in"><div class="lb"></div>{extra}</div></div>')
    inner = (f'{chips}<div class="rd2"><span class="lab">Sub reads this aloud, slowly</span><div style="font-family:Oswald;font-weight:700;font-size:19pt;text-transform:uppercase;margin:0 0 4pt">{escape(r["title"])}</div>{paras}</div>'
             f'<div class="part2">Circle the answer</div>{qs}')
    return page(f"{lesson_head(r['n'])} · read-aloud", "READ-ALOUD", f"{len(r['qs'])} questions", inner, n, watermark, name=True,
                right=ak_right(r["n"]), cls="rdc")


def row_item(num, content, answer=""):
    return f'<div class="wr"><span class="nb">{num}</span><div class="ct">{content}</div>{f"<div class=an>{answer}</div>" if answer else ""}</div>'


# ---------------------------------------------------------------- day 1 worksheets
def a1_page(n, watermark=False):
    pa = "".join(row_item(i + 1, dots_svg([(j + .5) / c for j in range(c)], w=300), wb()) for i, c in enumerate(DOT_COUNTS))
    pb = ""
    for i, (s, cnt, irr) in enumerate(STEADY_PAIRS):
        rows = [steady_xs(cnt), irr] if s == 0 else [irr, steady_xs(cnt)]
        pb += (f'<div class="rbox" style="display:flex;align-items:center;gap:14pt">'
               f'<div style="flex:0 0 330pt"><div class="wr" style="margin:0 0 5pt"><span class="nb">A</span><div class="ct">{dots_svg(rows[0], w=290)}</div></div>'
               f'<div class="wr" style="margin:0"><span class="nb">B</span><div class="ct">{dots_svg(rows[1], w=290)}</div></div></div>'
               f'<div style="flex:1;text-align:center"><div style="font-size:12.5pt;font-weight:600;margin:0 0 4pt">Steady row</div>{pls("A", "B")}</div></div>')
    inner = (f'<div class="how">Touch each dot with your pencil as you count it.</div>'
             f'<div class="part2">Part A. Count the beats</div><div style="margin-top:4pt">{pa}</div>'
             f'<div class="part2">Part B. Which row is steady?</div>'
             f'<div class="how" style="margin-top:2pt">A steady row has dots the same distance apart. Circle the steady row.</div>{pb}'
             f'<div class="part2">Part C. Draw a steady row</div>'
             f'<div class="how" style="margin:2pt 0 0">Draw 6 dots with the same space between them.</div><div class="dbox" style="--dh:.8in"></div>')
    return page(f"Worksheet 1A · {WS_NAMES['1a']}", "WORKSHEET 1A", "count and compare", inner, n, watermark, name=True, right=ak_right(1), cls="ws2")


def b1_page(n, watermark=False):
    pa = ""
    for i, (cnt, k) in enumerate(MARKS):
        pa += (f'<div style="margin:0 0 8pt"><div class="how" style="margin:0 0 2pt"><b>{i + 1}.</b> Put an X on every {["", "second", "third", "fourth"][k - 1] if k <= 4 else str(k) + "th"} dot.</div>'
               f'{dots_svg([(j + .5) / cnt for j in range(cnt)], w=470, nums=True)}</div>')
    pb = "".join(f'<div class="eq"><span>{a} beat{"s" if a != 1 else ""} + {b} beat{"s" if b != 1 else ""} =</span>{wb()}<span>beats</span></div>' for a, b in BEAT_SUMS)
    inner = (f'<div class="part2">Part A. Mark the beat</div>{pa}'
             f'<div class="part2">Part B. Add the beats</div><div style="margin-top:5pt">{pb}</div>'
             f'<div class="part2">Part C. My steady beat</div>'
             f'<div class="how" style="margin:2pt 0 0">Draw 8 dots in a row. Keep the space between the dots the same.</div>'
             f'<div class="dbox" style="--dh:1.2in"></div>')
    return page(f"Worksheet 1B · {WS_NAMES['1b']}", "WORKSHEET 1B", "mark the beat", inner, n, watermark, name=True, right=ak_right(1), cls="ws2")


# ---------------------------------------------------------------- day 2 worksheets
def a2_page(n, watermark=False):
    pa = ""
    for i, (r, opts) in enumerate(MATCH2):
        ol = "".join(f'<div style="font-size:14pt;margin:0 0 2pt"><b style="font-family:Oswald">{letter(j)}</b> &nbsp;{o}</div>' for j, o in enumerate(opts))
        pa += (f'<div class="wr"><span class="nb">{i + 1}</span><div style="flex:0 0 285pt">{stick_svg(r, w=285, nums=False)}</div>'
               f'<div class="ct">{ol}</div><div class="an">{wb("s")}</div></div>')
    pb = "".join(f'<div class="wr"><span class="nb">{i + 1}</span><div style="flex:0 0 285pt">{stick_svg(r, w=285, nums=False)}</div>'
                 f'<div class="an">sounds {wb()}</div></div>' for i, r in enumerate(COUNT2))
    inner = (f'<div class="how">Ta is one stick. Ti-ti is two sticks joined by a line. Ta-a is a stick with an open circle.</div>'
             f'<div class="part2">Part A. Match the sticks to the words</div>'
             f'<div class="how" style="margin:2pt 0 5pt">Write the letter of the words that match each row.</div>{pa}'
             f'<div class="part2">Part B. Count every sound</div>'
             f'<div class="how" style="margin:2pt 0 5pt">Ti-ti has two sounds. Write how many sounds you hear in each row.</div>{pb}')
    return page(f"Worksheet 2A · {WS_NAMES['2a']}", "WORKSHEET 2A", "match the sticks", inner, n, watermark, name=True, right=ak_right(2), cls="ws2")


def b2_page(n, watermark=False):
    pa = "".join(f'<div class="wr"><span class="nb">{i + 1}</span><div style="flex:0 0 {75 * row_beats(r)}pt">{stick_svg(r, w=75 * row_beats(r), nums=False)}</div>'
                 f'<div class="an">beats {wb()}</div></div>' for i, r in enumerate(BEATROWS2))
    pb = "".join(f'<div class="wr"><span class="nb">{i + 1}</span><div style="flex:0 0 {75 * row_beats(r)}pt">{stick_svg(r, w=75 * row_beats(r), nums=False)}</div>'
                 f'<div class="an">draw {SYLLABLE[t]}</div></div>' for i, (r, t) in enumerate(GAPROWS2))
    inner = (f'<div class="part2">Part A. How many beats? <span style="font-family:Source Sans 3;font-weight:400;text-transform:none;font-size:12.5pt;letter-spacing:0">A ta-a gets two.</span></div><div style="height:5pt"></div>{pa}'
             f'<div class="part2">Part B. Fill the bar</div>'
             f'<div class="how" style="margin:2pt 0 5pt">Every row needs 4 beats. Draw the missing sound in the dashed box.</div>{pb}'
             f'<div class="part2">Part C. My own row <span style="font-family:Source Sans 3;font-weight:400;text-transform:none;font-size:12.5pt;letter-spacing:0">Draw 4 beats, then say your row.</span></div><div style="height:5pt"></div>{stick_svg([], cells=4, w=300, nums=False)}')
    return page(f"Worksheet 2B · {WS_NAMES['2b']}", "WORKSHEET 2B", "fill the bar", inner, n, watermark, name=True, right=ak_right(2), cls="ws2")


# ---------------------------------------------------------------- day 3 worksheets
def a3_page(n, watermark=False):
    cl = "".join(f'<div class="wr"><span class="nb">{i + 1}</span><span class="wd">{w}</span><div class="an">{pls("high", "low")}</div></div>'
                 for i, (w, _) in enumerate(SOUND_WORDS))
    lad = ""
    for i, (a, b) in enumerate(LADDER_PAIRS):
        g = grid_svg([(0, a, "A"), (2, b, "B")], ncol=3, w=112, h=110)
        lad += (f'<div style="flex:0 0 112pt"><div style="font-family:Oswald;font-weight:700;font-size:13pt;margin:0 0 2pt">{i + 1}</div>{g}'
                f'<div style="margin-top:5pt;font-size:12pt;font-weight:600">Higher: {pls("A", "B")}</div></div>')
    inner = (f'<div class="part2">Part A. Is the sound high or low?</div>'
             f'<div class="how" style="margin:2pt 0 5pt">Think of the sound. Circle HIGH or LOW.</div><div class="cl" style="grid-template-columns:1fr">{cl}</div>'
             f'<div class="part2">Part B. Which sound is higher?</div>'
             f'<div class="how" style="margin:2pt 0 5pt">Higher on the ladder means a higher sound. Circle the letter that is higher.</div>'
             f'<div style="display:flex;gap:12pt">{lad}</div>')
    return page(f"Worksheet 3A · {WS_NAMES['3a']}", "WORKSHEET 3A", "high or low", inner, n, watermark, name=True, right=ak_right(3), cls="ws2")


def b3_page(n, watermark=False):
    cells = ""
    for i, c in enumerate(CONTOURS):
        g = grid_svg([(j, v, "") for j, v in enumerate(c)], ncol=4, w=165, h=100, connect=True)
        cells += (f'<div style="flex:0 0 165pt"><div style="font-family:Oswald;font-weight:700;font-size:13pt;margin:0 0 2pt">{i + 1}</div>{g}'
                  f'<div style="margin-top:5pt">{pls("up", "down", "same").replace("pls", "pls sm", 1)}</div></div>')
    drw = (f'<div style="display:flex;gap:40pt">'
           f'<div style="flex:0 0 200pt">{grid_svg([], ncol=4, w=200, h=120)}<div class="how" style="margin:3pt 0 0;text-align:center"><b>Draw a line that goes UP</b></div></div>'
           f'<div style="flex:0 0 200pt">{grid_svg([], ncol=4, w=200, h=120)}<div class="how" style="margin:3pt 0 0;text-align:center"><b>Draw a line that goes DOWN</b></div></div></div>')
    inner = (f'<div class="part2">Part A. Up, down or same?</div>'
             f'<div class="how" style="margin:2pt 0 5pt">Follow each line from left to right with your finger. Circle what the sound does.</div>'
             f'<div style="display:grid;grid-template-columns:repeat(3,165pt);gap:12pt 14pt">{cells}</div>'
             f'<div class="part2" style="margin-top:12pt">Part B. Draw the line</div>'
             f'<div class="how" style="margin:2pt 0 5pt">Put 4 dots on the ladder and join them with a line.</div>{drw}')
    return page(f"Worksheet 3B · {WS_NAMES['3b']}", "WORKSHEET 3B", "up, down or same", inner, n, watermark, name=True, right=ak_right(3), cls="ws2")


# ---------------------------------------------------------------- day 4 worksheets
LEGEND = ('<div class="leg">' + "".join(f'<div>{shape_svg(k, 22)}<span>{SHAPES[k][0]}<br><small>{SHAPES[k][1]}</small></span></div>' for k in "PCT") + '</div>')


def a4_page(n, watermark=False):
    pa = "".join(f'<div class="wr"><span class="nb">{i + 1}</span><div class="ct">{pat_row(r, boxes=True)}</div></div>' for i, r in enumerate(READ_ROWS))
    pb = ""
    for i, (u, cnt) in enumerate(NEXT_SEQ):
        seq = "".join(u[j % len(u)] for j in range(cnt + 1))
        pb += f'<div class="wr"><span class="nb">{i + 1}</span><div class="ct">{pat_row(seq, blanks=(cnt,))}</div></div>'
    inner = (f'{LEGEND}<div class="part2">Part A. Read the shapes</div>'
             f'<div class="how" style="margin:2pt 0 5pt">Write P, C or T under each shape: P for pat, C for clap, T for tap. Then do the row with your hands.</div>{pa}'
             f'<div class="part2">Part B. What comes next?</div>'
             f'<div class="how" style="margin:2pt 0 5pt">Each pattern repeats. Draw the shape that comes next in the empty box.</div>{pb}')
    return page(f"Worksheet 4A · {WS_NAMES['4a']}", "WORKSHEET 4A", "read the shapes", inner, n, watermark, name=True, right=ak_right(4), cls="ws2")


def b4_page(n, watermark=False):
    left = "".join(f'<div class="wr" style="--mg:12pt"><span class="nb">{i + 1}</span><div class="ct" style="font-size:14.5pt;font-weight:600">{WORDS4(r)}</div><div class="an">{wb("s")}</div></div>'
                   for i, r in enumerate(WORD_ROWS))
    right = "".join(f'<div class="wr" style="--mg:9pt"><span class="nb" style="background:{ACCENT};border:1.4pt solid #000;border-radius:50%;width:22pt;height:22pt;text-align:center;line-height:19pt;font-size:12pt;flex:0 0 22pt">{letter(k)}</span>'
                    f'<div class="ct">{pat_row(WORD_ROWS[WORD_BANK_ORDER[k]])}</div></div>' for k in range(4))
    own = "".join(f'<div class="wr" style="--mg:5pt"><span class="nb">{i + 1}</span><div class="ct">{pat_row("PPPPPP", blanks=tuple(range(6)), big=True)}</div></div>' for i in range(2))
    spot = "".join(f'<div class="wr" style="--mg:5pt"><span class="nb" style="background:{ACCENT};border:1.4pt solid #000;border-radius:50%;width:22pt;height:22pt;text-align:center;line-height:19pt;font-size:12pt;flex:0 0 22pt">{letter(i)}</span>'
                   f'<div class="ct">{pat_row(r)}</div></div>' for i, r in enumerate(SPOT_ROWS))
    inner = (f'{LEGEND}<div class="part2">Part A. Words to shapes</div>'
             f'<div class="how" style="margin:2pt 0 5pt">Read the words. Write the letter of the shapes that say the same thing.</div>'
             f'<div class="mj2"><div style="flex:1.05">{left}</div><div style="flex:1.3">{right}</div></div>'
             f'<div class="part2">Part B. Make your own patterns</div>'
             f'<div class="how" style="margin:2pt 0 5pt">Draw circles, stars and triangles in the boxes. Use at least two different shapes. Then do your pattern with your hands.</div>{own}'
             f'<div class="part2">Part C. Spot the pattern</div>'
             f'<div class="how" style="margin:2pt 0 5pt">Only one row repeats. Circle its letter: {pls("A", "B", "C")}</div>{spot}')
    return page(f"Worksheet 4B · {WS_NAMES['4b']}", "WORKSHEET 4B", "make a pattern", inner, n, watermark, name=True, right=ak_right(4), cls="ws2")


# ---------------------------------------------------------------- day 5 worksheets
def a5_page(n, watermark=False):
    pa = "".join(f'<div class="wr"><span class="nb">{i + 1}</span><span class="wd" style="font-size:16pt;min-width:0">{w}</span><div class="an">{pls("loud", "soft")}</div></div>' for i, (w, _) in enumerate(LOUD_SOFT))
    pb = "".join(f'<div class="wr"><span class="nb">{i + 1}</span><span class="wd" style="font-size:16pt;min-width:0">{w}</span><div class="an">{pls("fast", "slow")}</div></div>' for i, (w, _) in enumerate(FAST_SLOW))
    inner = (f'<div class="part2">Part A. Loud or soft?</div>'
             f'<div class="how" style="margin:2pt 0 5pt">Think of the sound. Circle LOUD or SOFT.</div>{pa}'
             f'<div class="part2">Part B. Fast or slow?</div>'
             f'<div class="how" style="margin:2pt 0 5pt">Think about how the thing moves. Circle FAST or SLOW.</div>{pb}')
    return page(f"Worksheet 5A · {WS_NAMES['5a']}", "WORKSHEET 5A", "loud, soft, fast, slow", inner, n, watermark, name=True, right=ak_right(5), cls="ws2")


def b5_page(n, watermark=False):
    rows = "".join(f'<tr><td class="w" style="width:150pt">{i + 1}</td><td>{pls("loud", "soft")}</td><td>{pls("fast", "slow")}</td><td>{pls("high", "low")}</td></tr>' for i in range(3))
    dw = "".join(f'<div class="wr" style="--mg:7pt"><span class="nb">{i + 1}</span><span class="wd" style="font-size:15pt;min-width:0">{w}</span><div class="an">{wb("")}</div></div>' for i, (w, _) in enumerate(DOT_WORDS))
    inner = (f'<div class="part2">Part A. My listening log</div>'
             f'<div class="how" style="margin:2pt 0 3pt">Listen for one quiet minute. Write or draw three sounds you hear. Circle how each one sounds.</div>'
             f'<table class="logt"><tr><th>Sound I heard</th><th>Loud or soft</th><th>Fast or slow</th><th>High or low</th></tr>{rows}</table>'
             f'<div class="part2">Part B. Big dot, small dot</div>'
             f'<div class="how" style="margin:2pt 0 4pt">Draw a BIG dot for a loud sound. Draw a small dot for a soft sound.</div>'
             f'<div class="cl">{dw}</div>'
             f'<div class="part2" style="margin-top:6pt">Part C. Draw</div>'
             f'<div class="how" style="margin:2pt 0 0">Draw the quietest sound you heard today.</div><div class="dbox" style="--dh:1.5in"></div>')
    return page(f"Worksheet 5B · {WS_NAMES['5b']}", "WORKSHEET 5B", "my listening log", inner, n, watermark, name=True, right=ak_right(5), cls="ws2")


# ---------------------------------------------------------------- answer keys
TIPS = {1: "Worksheet 1A Part B: a steady row has equal spaces between its dots. If a student circles the other row, ask them to touch each dot and say “tick” as they go: the steady row sounds even. "
           "Part C and the drawing on the read-aloud page have no fixed answers; look for dots that are about the same distance apart.",
        2: "Ti-ti counts as ONE beat but TWO sounds: that is the main idea of the day. In Worksheet 2B Part B the missing sound is named next to each row; the key shows the finished rows with the new sound tinted. "
           "Part C answers vary: check that the row adds up to 4 beats (ta = 1, ti-ti = 1, ta-a = 2).",
        3: "High and low depend on the sound a student pictures; the words here are the usual ones (a tweet is high, a boom is low). Accept a different answer only if the child gives a reason. "
           "In Worksheet 3B Part B the lines vary; check that the first line ends higher than it starts and the second ends lower.",
        4: "Every shape in the key is the same one used in the legend. In Worksheet 4B Part B patterns vary: check that each uses at least two different shapes. "
           "In Part A, the words and shapes always match one to one.",
        5: "Worksheet 5A answers are the usual ones; accept a different answer when the child gives a reason (a distant siren can seem soft). Worksheet 5B Part A is the child’s own log: "
           "check that each row has something written or drawn and one circle in each column."}
TIX = {1: str(4), 2: "2", 3: "squeak", 4: "clap", 5: "whisper"}
TICKET_Q = {1: ("3 beats + 1 beat = ? beats", None), 2: ("How many beats does ta-a get? Circle one.", ["1", "2", "3"]),
            3: ("Circle the high sound.", ["squeak", "rumble"]), 4: ("Pat, clap, pat, clap, pat, … Circle what comes next.", ["pat", "clap", "tap"]),
            5: ("Circle the soft sound.", ["whisper", "thunder"])}


def key_tbl(rows):
    return '<table class="k">' + "".join(f'<tr><td class="q1">{a}</td><td class="q2">{b}</td><td>{c}</td></tr>' for a, b, c in rows) + "</table>"


def reading_key(r):
    rows = []
    for i, q in enumerate(r["qs"]):
        if q["t"] == "mc":
            rows.append((f"Q{i + 1}", letter(q["a"]), escape(q["c"][q["a"]])))
        elif "row" in q:
            rows.append((f"Q{i + 1}", "DR", f"sticks: {row_text(q['row'])}"))
        elif "seq" in q:
            rows.append((f"Q{i + 1}", "DR", f"shape: {SHAPES[q['next']][2]} ({SHAPES[q['next']][0]})"))
        else:
            rows.append((f"Q{i + 1}", "DR", "any fitting drawing"))
    extra = ""
    for q in r["qs"]:
        if "row" in q:
            extra = f'<div class="kdr">{stick_svg(q["row"], w=220, nums=False)}</div>'
    return (f'<div class="kh">Read-aloud {r["n"]}: {escape(r["title"])}</div>' + key_tbl(rows) + extra +
            '<div class="small">DR = drawing; accept any drawing that fits.</div>')


def ws_keys(k):
    if k == 1:
        a = key_tbl([(f"A{i + 1}", str(c), "dots") for i, c in enumerate(DOT_COUNTS)])
        a += key_tbl([(f"B{i + 1}", STEADY_ANS[i], "steady row") for i in range(len(STEADY_PAIRS))])
        a += "<div class='small'>Part C: answers vary; 6 dots the same distance apart.</div>"
        b = ""
        for i, ((cnt, kk), m) in enumerate(zip(MARKS, MARKS_ANS)):
            b += f'<table class="k"><tr><td class="q1">C{i + 1}</td><td class="q2">X</td><td>dots {mark_text(m)}</td></tr></table>'
            b += f'<div class="kdr">{dots_svg([(j + .5) / cnt for j in range(cnt)], w=250, marks=m, r=5.5)}</div>'
        b += key_tbl([(f"D{i + 1}", str(SUMS_ANS[i]), f"{x} + {y}") for i, (x, y) in enumerate(BEAT_SUMS)])
        b += "<div class='small'>Part C: answers vary; 8 dots about the same distance apart.</div>"
        return "Worksheet 1A, count and compare", a, "Worksheet 1B, mark the beat", b
    if k == 2:
        a = key_tbl([(f"A{i + 1}", MATCH2_LET[i], row_text(r)) for i, (r, _) in enumerate(MATCH2)])
        a += key_tbl([(f"B{i + 1}", str(COUNT2_ANS[i]), "sounds") for i in range(len(COUNT2))])
        b = key_tbl([(f"C{i + 1}", str(BEATROWS2_ANS[i]), "beats") for i in range(len(BEATROWS2))])
        for i, (r, t) in enumerate(GAPROWS2):
            gi = r.index("gap")
            b += f'<table class="k"><tr><td class="q1">D{i + 1}</td><td class="q2">{SYLLABLE[t]}</td><td>{row_text(GAP_FULL[i])}</td></tr></table>'
            b += f'<div class="kdr">{stick_svg(GAP_FULL[i], w=54 * row_beats(r), nums=False, hi=gi)}</div>'
        b += "<div class='small'>Part C: answers vary; check that the row adds up to 4 beats.</div>"
        return "Worksheet 2A, match and count", a, "Worksheet 2B, fill the bar", b
    if k == 3:
        a = key_tbl([(f"A{i + 1}", SOUND_ANS[w].upper(), w) for i, (w, _) in enumerate(SOUND_WORDS)])
        a += key_tbl([(f"B{i + 1}", PAIR_HIGHER[i], f"{PAIR_HIGHER[i]} is higher") for i in range(len(LADDER_PAIRS))])
        b = key_tbl([(f"C{i + 1}", CONTOUR_KIND[i].upper(), "") for i in range(len(CONTOURS))])
        b += "<div class='small'>Part B: answers vary. Sample lines:</div><div style='display:flex;gap:10pt;margin-top:4pt'>"
        b += grid_svg([(j, v, "") for j, v in enumerate([0, 1, 3, 4])], ncol=4, w=110, h=70, connect=True)
        b += grid_svg([(j, v, "") for j, v in enumerate([4, 3, 1, 0])], ncol=4, w=110, h=70, connect=True) + "</div>"
        return "Worksheet 3A, high or low", a, "Worksheet 3B, up, down or same", b
    if k == 4:
        a = key_tbl([(f"A{i + 1}", r, WORDS4(r)) for i, r in enumerate(READ_ROWS)])
        a += key_tbl([(f"B{i + 1}", SHAPES[NEXT_ANS[i]][0], SHAPES[NEXT_ANS[i]][2]) for i in range(len(NEXT_SEQ))])
        b = key_tbl([(f"C{i + 1}", WORD_ANS[r], WORDS4(r)) for i, r in enumerate(WORD_ROWS)])
        b += "<div class='small'>Part B: answers vary; at least two different shapes in each pattern.</div>"
        b += key_tbl([("D1", SPOT_ANS, "repeating row")])
        b += "<div class='kh' style='margin-top:6pt'>Worksheet 4A, part B, finished</div>"
        for i, (u, cnt) in enumerate(NEXT_SEQ):
            b += f"<div style='margin:5pt 0'>{pat_row(''.join(u[j % len(u)] for j in range(cnt + 1)), big='sm')}</div>"
        return "Worksheet 4A, shapes", a, "Worksheet 4B, words and shapes", b
    a = key_tbl([(f"A{i + 1}", LOUD_SOFT[i][1].upper(), LOUD_SOFT[i][0]) for i in range(len(LOUD_SOFT))])
    a += key_tbl([(f"B{i + 1}", FAST_SLOW[i][1].upper(), FAST_SLOW[i][0]) for i in range(len(FAST_SLOW))])
    b = key_tbl([(f"C{i + 1}", "BIG" if kind == "loud" else "SMALL", w) for i, (w, kind) in enumerate(DOT_WORDS)])
    b += ("<div class='small'>Part A is the child’s own log: each row needs a sound and one circle in every column. "
          "Part C: any quiet sound, drawn or written.</div>")
    return "Worksheet 5A, loud, soft, fast, slow", a, "Worksheet 5B, listening log", b


def key_page(k, n, watermark=False):
    ha, a, hb, b = ws_keys(k)
    inner = (f'<div class="cols"><div>{reading_key(READINGS[k - 1])}<div class="kh" style="margin-top:6pt">{ha}</div>{a}</div><div><div class="kh">{hb}</div>{b}</div></div>'
             f'<div style="margin-top:auto;margin-bottom:12pt"><div class="box" style="margin-top:8pt;font-size:10.4pt;line-height:1.28"><b>Marking tip.</b> {TIPS[k]}</div>'
             f'<div class="box" style="margin-top:6pt;font-size:10.8pt;line-height:1.3"><b>Exit ticket {k} ({pg("tix")}).</b> Answer: {TIX[k]}.</div></div>')
    return page(f"Answer key · {lesson_head(k)}", "ANSWER KEY", f"day {k}", inner, n, watermark, ak=True, cls="kp")


# ---------------------------------------------------------------- exit tickets, note-back, teacher notes, terms
def tix_page(n, watermark=False):
    tk = ""
    for k in range(1, 6):
        q, opts = TICKET_Q[k]
        ans = pls(*opts) if opts else f'<div class="eq" style="margin:2pt 0 4pt;font-size:17pt"><span>Answer:</span>{wb()}</div>'
        tk += (f'<div class="tk"><div class="th">Day {k} · {LESSON_NAMES[k]}<span>EXIT TICKET</span></div>'
               f'<div class="fl" style="margin-bottom:6pt"><b>Name</b><span></span></div><div class="qq">{q}</div>{ans}</div>')
    inner = f'<div class="how">Cut apart along the dashed lines. Hand out the ticket for the day in the last two minutes and read it aloud. Collect it at the door. Answers are on the answer key pages.</div>{tk}'
    return page("Exit tickets · one for each day", "EXIT TICKETS", "5 tickets", inner, n, watermark, cls="tx")


def note_page(n, watermark=False):
    boxes = "".join(f'<div style="margin:0 0 4pt;font-size:10.8pt">{CB} Day {k}: {LESSON_NAMES[k]} (pages {prange(f"s{k}", f"b{k}")})</div>' for k in range(1, 6))
    inner = (f'<div class="how">Substitute: please complete this and leave it for the teacher. A few words are enough.</div>'
             + fl("Date and class / grade:") + fl("Substitute name:") + fl("Number of students present:")
             + '<div class="part2">Which day did we do?</div>' + boxes
             + '<div class="part2">What we finished</div>'
             + f'<div style="margin:0 0 4pt;font-size:10.8pt">{CB} The read-aloud page &nbsp; {CB} Worksheet A &nbsp; {CB} Worksheet B &nbsp; {CB} The optional step &nbsp; {CB} Exit tickets</div>'
             + '<div class="part2">How it went</div>' + lines(3)
             + '<div class="part2">Students who were especially helpful</div>' + lines(2)
             + '<div class="part2">Students who need a follow-up (behavior or help)</div>' + lines(2)
             + '<div class="part2">Anything else I should know</div>' + lines(2))
    return page("Note-back form · notes for the teacher", "NOTE-BACK FORM", "leave on my desk", inner, n, watermark)


def teacher_page(n):
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{prange(f, l)}</td><td>{u}</td></tr>" for a, f, l, u in PARTS)
    lt = "".join(f"<tr><td><b>{k}. {LESSON_NAMES[k]}</b></td><td style='white-space:nowrap'>{MINS_TEXT[k]}</td><td>{LESSON_TOPIC[k]}</td></tr>" for k in range(1, 6))
    return (f'<section class="page doc tn"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">{SUBTITLE} · 5 days · {TOTAL} pages</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2>'
            f'<p>Five complete days for a substitute who is not a music teacher, written for grades 1 and 2. Each one needs only paper, pencils and the pages: no instrument, no device, no recording, no singing '
            f'and no music reading. The sub reads a plain-words script with timed steps and the exact words to say. Students listen to a short read-aloud page, circle answers to three questions, '
            f'draw, and complete two large-print worksheets. Every day has its own answer key and an exit ticket. Prints well in black and white and is not tied to a season.</p>'
            f'<h2>Set up (about 10 minutes, once)</h2><ol>'
            f'<li>Fill in the start page ({pg("start")}): where things are, your behavior plan, who can help.</li>'
            f'<li>Choose the day or days. Copy the read-aloud page and both worksheets for each student (for Day 1, pages {IX["r1"]}–{IX["b1"]}). Copy the exit tickets ({pg("tix")}) and cut them apart.</li>'
            f'<li>Leave the sub script, its answer key and the note-back form ({pg("note")}) in the folder with the overview ({pg("overview")}).</li></ol>'
            f'<h2>Days and timing</h2><table class="t"><tr><th>Day</th><th>Time</th><th>Topic</th></tr>{lt}</table>'
            f'<p>Times run from the steps that must be done to the total with the one optional step. Each day fits a class of {ALL_MIN_LO} to {ALL_MIN_HI} minutes.</p>'
            f'</div><div>'
            f'<h2>What’s inside</h2><table class="t"><tr><th>Part</th><th>Pages</th><th>Use</th></tr>{trs}</table>'
            f'<h2>Rhythm sticks</h2><p>Rhythm is shown in stick notation, drawn the same way on every page: ta is one stick and gets one beat; ti-ti is two sticks joined by a line, two sounds in one beat; ta-a is a stick with an open circle and gets two beats. '
            f'Every row in this book adds up to its beats, and the sub only reads the words aloud.</p>'
            f'<h2>Standards</h2><p>Supports the National Core Arts Standards for Music at the grades 1–2 level: Creating (MU:Cr1.1), Performing (MU:Pr4.2) and Responding (MU:Re7.2). '
            f'Claims are modest: these are one-period sub lessons.</p>'
            f'<h2>About the facts</h2><p>The ideas taught (steady beat, long and short sounds, pitch, patterns, dynamics and tempo) are basic, widely taught music concepts. '
            f'The rhythm words ta and ti-ti are in common use in elementary music classes (standard music references). '
            f'No recordings, lyrics or present-day artists are used. Every question’s answer is found in its read-aloud page, and every answer key is computed from the same data as the worksheets.</p>'
            f'</div></div><div style="flex:1"></div>{foot(f"Page {n}")}</section>')


def terms_page(n):
    return (f'<section class="page doc big"><div class="rule"><h1>Terms of Use</h1>'
            f'<div class="l" style="font-size:13pt">Thank you and please rate this resource</div></div>'
            f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use this resource with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Leave the pages for a substitute teacher who teaches your own students.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. '
            f'Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public site, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Thank you</h2><p>Thank you for choosing this resource. Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find it. '
            f'Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. '
            f'If something looks wrong, let me know there and I will fix it.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>Read-alouds, questions, worksheets and layouts: original work, {BRAND} by {STORE}.</li>'
            f'<li>Cover and page designs: original, drawn for {BRAND}.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(f"Page {n}")}</section>')



SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 30px; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; }
.sq .band em { font-style: normal; color: ACCENT; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; overflow: hidden; }
.shot img { display: block; width: 100%; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 16px; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 18px; }
.swm { position: absolute; left: 50%; top: 50%; transform: translate(-50%,-50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
       color: rgba(0,0,0,.13); white-space: nowrap; letter-spacing: .06em; pointer-events: none; z-index: 5; }
.pill { border: 2px solid #000; border-radius: 30px; padding: 6px 22px; font-family: Oswald; font-weight: 500; font-size: 24px; letter-spacing: .06em; text-transform: uppercase; white-space: nowrap; }
.rib { position: absolute; background: #000; color: #fff; font-family: Oswald; font-weight: 700; text-transform: uppercase; letter-spacing: .04em; text-align: center; white-space: nowrap; padding: 6px 12px 8px; border-radius: 4px; }
.panel { position: absolute; left: 48px; right: 48px; background: ACCENT; border-radius: 14px; display: flex; flex-direction: column; align-items: center; justify-content: center; }
.tg { display: grid; grid-template-columns: repeat(4, 196px); gap: 20px 26px; }
""".replace("ACCENT", ACCENT)


# ---------------------------------------------------------------- square images (2000 x 2000)
SQ_EXTRA = """
.sq .ser { position: absolute; left: 0; right: 0; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; letter-spacing: .14em; text-transform: uppercase; font-size: 21px; padding: 9px 0 11px; }
.sq .dchip { background: #fff; border: 3px solid #000; border-radius: 30px; font-family: 'Oswald'; font-weight: 700; font-size: 23px; letter-spacing: .04em; padding: 5px 16px 7px; white-space: nowrap; text-transform: uppercase; display: flex; align-items: center; }
.sq .dchip i { font-style: normal; background: #000; color: #fff; border-radius: 50%; width: 30px; height: 30px; text-align: center; line-height: 30px; font-size: 19px; margin-right: 10px; flex: 0 0 30px; }
.sq .num { width: 52px; height: 52px; border-radius: 50%; background: ACCENT; border: 3px solid #000; font-family: 'Oswald'; font-weight: 700; font-size: 30px; text-align: center; line-height: 46px; }
.sq .cap { font-family: 'Oswald'; font-weight: 300; font-size: 21px; line-height: 1.25; text-align: center; }
.sq .cap b { display: block; font-weight: 700; text-transform: uppercase; font-size: 25px; margin-bottom: 3px; }
.sq .call { background: ACCENT; border: 3px solid #000; border-radius: 12px; padding: 12px 16px 14px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30px; line-height: 1.05; text-align: center; }
.sq .pt { display: flex; gap: 12px; align-items: flex-start; font-family: 'Oswald'; font-weight: 300; font-size: 25px; line-height: 1.2; }
.sq .pt b { font-weight: 700; text-transform: uppercase; }
""".replace("ACCENT", ACCENT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'html,body{{margin:0;background:#fff;font-family:"Source Sans 3",sans-serif}}{SQ_CSS}{SQ_EXTRA}</style></head><body>{body}</body></html>')


def swm_over(size=230):
    return f'<div class="swm" style="font-size:{size}px">PREVIEW</div>'


def shot(src, w):
    return f'<div class="shot" style="width:{w}px"><img src="{src}"></div>'


# ---------------------------------------------------------------- render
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


# ---------------------------------------------------------------- cover (PDF page 1), art from art/hero.png
def cover_page():
    chips = "".join(f"<div><i>{k}</i>{LESSON_NAMES[k].upper()}</div>" for k in range(1, 6))
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div class="panel2"><div class="card"><img src="../art/hero.png"></div><div class="chp">{chips}</div></div>'
            f'<div class="ctitle"><div class="a">MUSIC · FOR THE NON-MUSIC SUB</div><div class="b">SUB PLANS</div>'
            f'<div class="c">No prep, no instruments · read-alouds, worksheets and answer keys</div></div>'
            f'<div class="cband">Grades 1–2 <em>·</em> 5 days <em>·</em> {2 * len(READINGS)} worksheets <em>·</em> {TOTAL} pages</div></section>')


def render_page(key, watermark=False):
    n = IX[key]
    if key[0] in "srabk" and len(key) == 2 and key[1].isdigit():
        k = int(key[1])
        return {"s": lambda: script_page(k, n, watermark), "r": lambda: reading_page(READINGS[k - 1], n, watermark),
                "a": lambda: [None, a1_page, a2_page, a3_page, a4_page, a5_page][k](n, watermark),
                "b": lambda: [None, b1_page, b2_page, b3_page, b4_page, b5_page][k](n, watermark),
                "k": lambda: key_page(k, n, watermark)}[key[0]]()
    return {"cover": cover_page, "teacher": lambda: teacher_page(n), "start": lambda: start_page(n, watermark),
            "overview": lambda: overview_page(n, watermark), "tix": lambda: tix_page(n, watermark),
            "note": lambda: note_page(n, watermark), "terms": lambda: terms_page(n)}[key]()


PREVIEW_PICKS = ["start", "s2", "a2", "k2"]


def preview_pages():
    return [render_page(p, watermark=True) for p in PREVIEW_PICKS]


def cover_square(mock):
    chips = "".join(f'<div class="dchip"><i>{k}</i>{LESSON_NAMES[k]}</div>' for k in range(1, 6))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div style="position:absolute;left:48px;top:66px;width:904px;height:606px;background:{ACCENT};border-radius:16px"></div>'
        f'<div style="position:absolute;left:66px;top:84px;width:568px;height:570px;background:#fff;border-radius:12px;border:3px solid #000"></div>'
        f'<img src="../art/hero.png" style="position:absolute;left:72px;top:80px;width:556px;height:556px">'
        f'<div style="position:absolute;left:656px;top:96px;width:276px;display:flex;flex-direction:column;gap:11px">{chips}</div>'
        f'<div class="rib" style="left:660px;top:470px;font-size:40px;transform:rotate(-2deg);width:260px">No prep</div>'
        f'<div class="rib" style="left:660px;top:548px;font-size:34px;transform:rotate(-2deg);width:260px">No instruments</div>'
        f'<div class="shot" style="position:absolute;left:478px;top:478px;width:140px;transform:rotate(4deg);box-shadow:5px 5px 0 #000"><img src="{mock}"></div>'
        f'<div style="position:absolute;left:48px;width:904px;top:690px;text-align:center">'
        f'<div class="hd" style="font-size:40px;letter-spacing:.04em">Music · for the non-music sub</div>'
        f'<div class="hd" style="font-size:140px;line-height:.9;margin-top:2px;white-space:nowrap">Sub Plans</div>'
        f'</div>'
        f'<div class="ser" style="top:868px;left:48px;right:48px;border-radius:6px">{BRAND} · No-Tech Sub Plan Series</div>'
        f'<div class="band">Grades 1–2 <em>·</em> 5 days <em>·</em> {2 * len(READINGS)} worksheets <em>·</em> {TOTAL} pages</div></div>')


def preview_square_1(img):
    pts = [("Timed steps", "Every step says how many minutes it takes."), ("Words to say", "The sub reads the italic lines aloud."),
           ("Page numbers", "Every handout is named with its page."), ("No music skills", "Reading aloud, timing and tapping along.")]
    right = "".join(f'<div class="pt"><div class="num" style="flex:0 0 52px">{i + 1}</div><div><b>{a}</b><br>{b}</div></div>' for i, (a, b) in enumerate(pts))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:70px;margin-top:24px">A script any sub can run</div>'
        f'<div class="sub" style="font-size:26px;margin-top:6px">A real sub script, shown full size</div>'
        f'<div style="position:absolute;left:52px;top:200px">{shot(img, 536)}</div>'
        f'<div style="position:absolute;left:660px;top:214px;width:290px;display:flex;flex-direction:column;gap:22px">'
        f'<div class="call">5 days<br>10 worksheets<br>+ answer keys</div>{right}</div>'
        f'{swm_over(230)}<div class="band">No prep <em>·</em> no instruments <em>·</em> {ALL_MIN_LO} to {ALL_MIN_HI} minutes a day</div></div>')


def preview_square_2(imgs):
    steps = [("Pick a day", "Choose one of the five days from the overview."), ("Copy the pages", "One read-aloud page and two worksheets per student."),
             ("Hand it to the sub", "The script lists every step and what to say.")]
    cols = "".join(f'<div style="width:272px;display:flex;flex-direction:column;align-items:center;gap:12px"><div class="num">{i + 1}</div>'
                   f'{shot(imgs[i], 272)}<div class="cap"><b>{steps[i][0]}</b>{steps[i][1]}</div></div>' for i in range(3))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:24px">How it works</div>'
        f'<div class="sub" style="font-size:26px;margin-top:6px">Three steps, five minutes of prep</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;padding-bottom:70px">'
        f'<div style="display:flex;gap:44px;align-items:flex-start">{cols}</div>'
        f'<div style="display:flex;gap:12px;flex-wrap:nowrap">' + "".join(f'<div class="pill">{t}</div>' for t in ["Read-aloud", "2 worksheets", "Answer key", "Exit ticket"]) + '</div></div>'
        f'{swm_over(230)}<div class="band">Nothing to plug in <em>·</em> nothing to play <em>·</em> nothing to sing</div></div>')


def preview_square_3(imgs):
    cells = "".join(f'<div style="width:196px">{shot(src, 196).replace("8px 8px 0 #000", "5px 5px 0 #000")}'
                    f'<div class="lbl" style="font-size:17px;margin-top:9px">{lab}</div></div>' for src, lab in imgs)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:26px">What’s included</div>'
        f'<div class="sub" style="font-size:27px;margin-top:8px">{TOTAL} printable pages with teacher notes</div>'
        f'<div style="flex:1;display:flex;align-items:center;padding-bottom:70px"><div class="tg">{cells}</div></div>'
        f'{swm_over(230)}<div class="band">{TOTAL} pages <em>·</em> US Letter PDF <em>·</em> prints in black &amp; white</div></div>')


SHOTS1 = ["s2"]
SHOTS2 = ["overview", "r2", "s4"]
SHOTS3 = ["start", "overview", "r1", "a2", "b3", "a4", "k2", "tix"]


GRADES = ["1st-grade", "2nd-grade"]
SUBJECTS = ["Music"]
TAGS = ["Lessons", "Worksheets", "Printables", "Activities", "Handouts", "Independent Work Packet"]


def tpt_json(pages):
    return {
        "price": PRICE, "license_price": PRICE,
        "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES,
        "subjects": SUBJECTS,
        "tags": TAGS,
        "formats": ["PDF"],
        "pages": pages,
        "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


NQ = sum(len(r["qs"]) for r in READINGS)
DESC = f"""Need music sub plans for grades 1–2 that a substitute who is not a music teacher can run? These five no-prep days need only paper, pencils and the pages: no instruments, no devices, no recordings, no singing and no music reading. The sub reads plain-words scripts with timed steps and the exact words to say, and your first and second graders listen, circle, count, match and draw.

WHAT'S INCLUDED ({TOTAL} pages, PDF, US Letter)
• Cover (1 page)
• Teacher notes with set-up, timing and standards (1 page)
• Sub start page: where things are, behavior plan and what to leave for you (1 page)
• Sub overview: which day to pick and what you need (1 page)
• 5 days of {ALL_MIN_LO} to {ALL_MIN_HI} minutes, each with a sub script, a read-aloud page with 3 circle questions and a drawing, and 2 large-print worksheets (20 pages)
• 5 answer keys, one per day (5 pages)
• Exit tickets, one for each day (1 page)
• Note-back form for the sub to leave you (1 page)
• Terms of use and thank you (1 page)

THE FIVE DAYS
1. Beat Buddies: find a steady beat with a clock, count beat dots, spot the steady row, mark every 2nd and 4th beat
2. Long and Short: rhythm sticks for ta, ti-ti and ta-a, match sticks to words, count sounds and beats, fill in the missing beat
3. High and Low: sort sounds into high and low, compare two sounds on a ladder, follow a sound that goes up, down or stays the same
4. Body Patterns: pat, clap and tap shown as circles, stars and triangles; read patterns, finish them and make your own
5. Listening Walk: loud and soft, fast and slow, a one-minute classroom listening log and a big-dot, small-dot game

HOW IT WORKS
Pick one day, or take all five across several classes. Each script lists every step with its minutes, what to do and what to say. The sub reads the page aloud, students circle their answers and draw, then complete two worksheets. An exit ticket and the note-back form tell you how it went.

WHY IT WORKS FOR SUBS
• No technology, no instruments and no music reading needed; nobody has to sing
• Each day stands alone and fits a {ALL_MIN_LO} to {ALL_MIN_HI} minute class
• Rhythm is shown in simple stick notation, and every row was checked to add up
• Questions are read aloud, answers are circled or drawn, and answer keys are included
• Not tied to a season, so it works any time of year
• Prints well in black and white
• All text, questions and worksheets are original. No songs, recordings or lyrics are used

Part of the Hudson Beat No-Tech Sub Plan series.
Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this. Follow the Hudson Beat store for new music resources every week."""


def upload_md():
    parts = "\n".join(f"- {a}: {'page' if f == l else 'pages'} {prange(f, l)}" for a, f, l, _ in PARTS)
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 147)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`. This file is written by `gen.py`.

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL} pages, US Letter portrait.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages.

## 1. Title

```
{LISTING_TITLE}
```
({len(LISTING_TITLE)} characters; the limit is 80.) No seasonal word, so it can be listed and found all year.

## 2. Description

```
{DESC}
```

## 3. Grades

1st and 2nd grade (`1st-grade`, `2nd-grade` in tpt.json). TpT allows at most four grade boxes.

## 4. Subjects and tags

- Subjects: {", ".join(SUBJECTS)}
- Tags: {", ".join(TAGS)}

## 5. Resource type

- Sub Plans
- Lesson
- Worksheets

(`tools/tpt.js` does not set resource type; pick these by hand if TpT asks.)

## 6. Standards (optional)

National Core Arts Standards, Music, grades 1–2 level: MU:Cr1.1 (creating), MU:Pr4.2 (performing: elements of music) and MU:Re7.2 (responding). Grades 1–2.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. Evergreen: no seasonal words anywhere.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the sub start page, the Day 2 sub script, Worksheet 2A (match the sticks) and the Day 2 answer key.

## 9. Contents

{parts}

## 10. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Facts and their sources are listed in `SOURCES.md` (not mentioned in the product text).
- [ ] Run `node tools/tpt.js publish tpt/147-music-sub-plans-non-music-sub-grades-1-2 --dry-run` first to confirm the tags and tax code.
"""


def build():
    os.makedirs(BUILD, exist_ok=True)
    problems = verify_data()
    if problems:
        print("\n".join(problems))
        sys.exit("data check failed; not rendering")
    full = write("resource.html", html_doc([render_page(p) for p in PLAN], TITLE))
    prev = write("preview.html", html_doc(preview_pages(), "Preview"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}])
    for key in set(SHOTS1 + SHOTS2 + SHOTS3):
        big = key in SHOTS1
        pdf_png(PDF, IX[key], key, (50 if LOW_RES else 130) if big else ((50 if LOW_RES else 110) if key in SHOTS2 else (40 if LOW_RES else 80)))
    pdf_png(PDF, IX["s1"], "mock", 60 if LOW_RES else 100)
    sq = [write("cover.html", cover_square("mock.png")), write("p1.html", preview_square_1(f"{SHOTS1[0]}.png")),
          write("p2.html", preview_square_2([f"{k}.png" for k in SHOTS2])),
          write("p3.html", preview_square_3([(f"{k}.png", PAGE_NAMES[k]) for k in SHOTS3]))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 1 if LOW_RES else 2}
            for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(TOTAL), f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"built {PDF} ({TOTAL} pages), {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json" + (" [LOW RES]" if LOW_RES else ""))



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
      const BOX = '.rbox, .dbox, .stk, .grd, .dts, .leg, .logt, .prow, .rd2, .wbox, .fb, .gk, .tile, .box, .top, .doc table, .doc p, .doc ul, .doc ol, .fbox, .draw, .ticket, .tk, .tempo, .chips, .scale, .cell, .tb, .bnote, .leg, .certf, .gsv, .pbar';
      const FILL = '.rbox, .dbox, .leg, .logt, .prow, .rd2, .wbox, .fb, .gk, .tile, .box, .fbox, .draw, .ticket, .tempo, table, .wl, .chips, .scale, .fam, .cell, .tb, .bnote, .leg, .certf, .gsv, .pbar, .lgrid, .trow';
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
        pg.querySelectorAll('.wbox, .fb, .gk, .tile, .box, .ticket, .tk, .tempo, .fbox, .cell, .bnote, .certf, .tb').forEach(bx => {
          if (bx.scrollWidth > bx.clientWidth + 1 || bx.scrollHeight > bx.clientHeight + 1) res.push(`page ${i + 1}: content overflows a ${bx.className} box`);
          const br = bx.getBoundingClientRect();
          bx.querySelectorAll(':scope > *').forEach(ch => { const r = ch.getBoundingClientRect(); if (r.height && r.bottom > br.bottom + 0.5) res.push(`page ${i + 1}: a child spills out of a ${bx.className} box`); });
        });
        pg.querySelectorAll('.tile').forEach(c => {
          const cr = c.getBoundingClientRect();
          c.querySelectorAll('.tt, svg').forEach(e => { const r = e.getBoundingClientRect(); if (r.bottom > cr.bottom - 4 || r.right > cr.right - 4) res.push(`page ${i + 1}: stamp content too close to the cut line`); });
        });
        pg.querySelectorAll('.gk').forEach(g => { const s = g.querySelector('svg').getBoundingClientRect(), gr = g.getBoundingClientRect(); if (s.top < gr.top + 6 || s.bottom > gr.bottom - 6) res.push(`page ${i + 1}: glyph too close to its box edge`); });
        let maxb = 0;
        pg.querySelectorAll('*').forEach(el => { if (skip(el)) return; const r = el.getBoundingClientRect(); if (r.height > 0 && r.width > 0 && ((el.children.length === 0 && ((el.textContent || '').trim() || el.matches('svg, img'))) || el.matches(FILL))) maxb = Math.max(maxb, r.bottom); });
        if (i > 0 && ftop - maxb > 105) res.push(`page ${i + 1}: blank band of ${(ftop - maxb).toFixed(0)}px above the footer (over 10% of the page)`);
        const ys = [];
        pg.querySelectorAll('.rb > *, .lgrid > *, .doc > table, .doc > h2, .doc > p, .doc > ul, .doc > ol, .doc > .cols, .sg').forEach(e => { const r = e.getBoundingClientRect(); if (r.height) ys.push([r.top, r.bottom]); });
        ys.sort((a, c) => a[0] - c[0]);
        for (let k = 1; k < ys.length; k++) if (ys[k][0] - ys[k - 1][1] > 105) res.push(`page ${i + 1}: blank band of ${(ys[k][0] - ys[k - 1][1]).toFixed(0)}px between blocks`);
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
        });
        for (let a = 0; a < shots.length; a++) for (let c = a + 1; c < shots.length; c++) if (shots[a].right + 8 + 8 > shots[c].left && shots[a].left < shots[c].left && shots[a].bottom > shots[c].top) res.push(`square ${i + 1}: page shots lack a gutter`);
        sq.querySelectorAll('.lbl, .lbl span, .pill, .sub, .hd, .tg, .gtl').forEach(el => {
          const r = el.getBoundingClientRect();
          if (r.bottom > btop - 8) res.push(`square ${i + 1}: ${el.className} "${el.textContent.trim().slice(0, 24)}" within 8px of the band`);
          if (r.left < sr.left + 24 || r.right > sr.right - 24) res.push(`square ${i + 1}: text "${el.textContent.trim().slice(0, 24)}" too close to the side edge`);
        });
        sq.querySelectorAll('.tc').forEach(el => { if (el.scrollWidth > el.clientWidth + 1) res.push(`square ${i + 1}: a chip overflows`); });
        sq.querySelectorAll('img').forEach(im => { if (!im.complete || im.naturalWidth === 0) res.push(`square ${i + 1}: an image did not load`); });
        sq.querySelectorAll('svg').forEach(sv => { const r = sv.getBoundingClientRect(); if (r.left < sr.left + 24 || r.right > sr.right - 24) res.push(`square ${i + 1}: a glyph is too close to the side edge`); });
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



def verify_data():
    errs = []
    # 1. rhythm rows: every row adds up to its beats
    if row_beats(R2_DRAW) != 4:
        errs.append("read-aloud 2 drawing row must be 4 beats")
    WORD_TOK = {"ta": "ta", "ti-ti": "ti", "ta-a": "taa"}
    for r, opts in MATCH2:
        if row_beats(r) != 4:
            errs.append(f"worksheet 2A row {row_text(r)} is {row_beats(r)} beats, not 4")
        if len(opts) != 3 or len(set(opts)) != 3 or opts.count(row_text(r)) != 1:
            errs.append(f"worksheet 2A row {row_text(r)}: needs three different choices with exactly one correct")
        for o in opts:
            if sum(BEATS[WORD_TOK[w]] for w in o.split()) != 4:
                errs.append(f"worksheet 2A choice '{o}' does not add up to 4 beats")
    if len(set(MATCH2_LET)) < 3:
        errs.append(f"worksheet 2A answer letters not varied: {MATCH2_LET}")
    for r in COUNT2:
        if row_beats(r) != 4:
            errs.append(f"worksheet 2A part B row {row_text(r)} not 4 beats")
    if COUNT2_ANS != [5, 7, 8]:
        errs.append(f"worksheet 2A sound counts changed: {COUNT2_ANS}")
    if BEATROWS2_ANS != [2, 3, 4, 3]:
        errs.append(f"worksheet 2B part A beat counts changed: {BEATROWS2_ANS}")
    for (r, t), full in zip(GAPROWS2, GAP_FULL):
        if r.count("gap") != 1 or BEATS[t] != 1 or row_beats(full) != 4:
            errs.append(f"worksheet 2B part B row {r}: one one-beat gap and a 4-beat full row needed")
    # 2. day 1
    for s, cnt, irr in STEADY_PAIRS:
        if not is_steady(steady_xs(cnt)) or is_steady(irr) or len(irr) != cnt or not all(0.02 <= x <= 0.98 for x in irr):
            errs.append("worksheet 1A part B: steady row must be evenly spaced and the other row uneven, with the same number of dots")
        d = [b - a for a, b in zip(irr, irr[1:])]
        if max(d) / min(d) < 1.8:
            errs.append("worksheet 1A part B: the uneven row is not clearly uneven")
    if len(set(STEADY_ANS)) < 2:
        errs.append("worksheet 1A part B: steady row must not always be the same letter")
    if DOT_COUNTS != [4, 7, 5, 8] or MARKS_ANS != [[4, 8, 12], [2, 4, 6, 8]] or SUMS_ANS != [4, 4, 7, 8, 8]:
        errs.append("day 1 answers changed")
    # 3. day 3
    if CONTOUR_KIND.count("same") != 2 or CONTOUR_KIND.count("up") != 2 or CONTOUR_KIND.count("down") != 2:
        errs.append(f"worksheet 3B contours: {CONTOUR_KIND}")
    for c in CONTOURS:
        if len(c) != 4 or not all(0 <= v <= 4 for v in c):
            errs.append("contours need 4 points on the 5 rungs")
    if any(a == b for a, b in LADDER_PAIRS) or PAIR_HIGHER != ["A", "B", "B", "A"]:
        errs.append(f"worksheet 3A ladder pairs changed: {PAIR_HIGHER}")
    if [k for _, k in SOUND_WORDS].count("high") != 4:
        errs.append("worksheet 3A needs 4 high and 4 low words")
    # 4. day 4
    if NEXT_ANS != ["C", "P", "T", "C"] or [next_shape(u, c) for u, c in NEXT_SEQ] != NEXT_ANS:
        errs.append(f"worksheet 4A part B answers changed: {NEXT_ANS}")
    for u, cnt in NEXT_SEQ:
        if any(c not in SHAPES for c in u) or cnt < 2 * len(u) + 1:
            errs.append("a pattern must show its unit at least twice before the blank")
    if [is_pattern(r) for r in SPOT_ROWS].count(True) != 1 or len(set(SPOT_ROWS)) != 3 or any(len(r) != 6 for r in SPOT_ROWS):
        errs.append("worksheet 4B part C: exactly one of three six-shape rows must repeat")
    if sorted(WORD_BANK_ORDER) != [0, 1, 2, 3] or WORD_BANK_ORDER == [0, 1, 2, 3] or len(set(WORD_ROWS)) != 4:
        errs.append("worksheet 4B bank must be four different rows in scrambled order")
    for q in READINGS[3]["qs"]:
        if "seq" in q and next_shape("PPC", len(q["seq"])) != q["next"]:
            errs.append("read-aloud 4 drawing answer does not continue its pattern")
    # 5. day 5
    if [k for _, k in LOUD_SOFT].count("loud") != 4 or [k for _, k in FAST_SLOW].count("fast") != 3 or [k for _, k in DOT_WORDS].count("loud") != 3:
        errs.append("day 5 word lists unbalanced")
    # 6. read-alouds vs their questions
    for r in READINGS:
        txt = norm(" ".join(r["paras"])).lower()
        wc = len(txt.split())
        if not 45 <= wc <= 125:
            errs.append(f"Read-aloud {r['n']} has {wc} words (want 45-125)")
        for w in r["words"]:
            if w.lower() not in txt:
                errs.append(f"Read-aloud {r['n']}: listed word '{w}' not in the text")
        for i, q in enumerate(r["qs"]):
            tag = f"Read-aloud {r['n']} Q{i + 1}"
            if q["t"] == "mc":
                if len(q["c"]) != 3 or not 0 <= q["a"] < 3 or len(set(q["c"])) != 3:
                    errs.append(f"{tag}: needs 3 different choices and a valid answer")
                if not q.get("ev") or q["ev"].lower() not in txt:
                    errs.append(f"{tag}: evidence '{q.get('ev')}' not in the text")
        if [q["t"] for q in r["qs"]] != ["mc", "mc", "mc", "dr"]:
            errs.append(f"Read-aloud {r['n']}: expected 3 circle questions and 1 drawing")
    if len({q["a"] for r in READINGS for q in r["qs"] if q["t"] == "mc"}) < 2:
        errs.append("circle answers are all in the same position")
    t2 = norm(" ".join(READINGS[1]["paras"])).lower()
    for needle in ("lasts one beat", "two quick sounds", "lasts two beats", "four beats"):
        if needle not in t2:
            errs.append(f"read-aloud 2 lacks '{needle}'")
    # 7. lesson scripts
    for k, st in STEPS.items():
        if MIN_SHORT[k] < 30 or MIN_FULL[k] > 45 or MIN_FULL[k] - MIN_SHORT[k] != 5 or not st[-1][1] or any(s[1] for s in st[:-1]):
            errs.append(f"day {k}: needs 30-45 minutes, with one 5-minute optional last step (got {MIN_SHORT[k]}/{MIN_FULL[k]})")
        for s in st:
            for m in re.findall(r"page (\d+)", s[3]):
                if not 1 <= int(m) <= TOTAL:
                    errs.append(f"day {k}: step cites missing page {m}")
    if len(PLAN) != len(set(PLAN)) or PLAN[0] != "cover" or PLAN[-1] != "terms" or TOTAL != 32:
        errs.append(f"plan order or total ({TOTAL})")
    covered = set()
    for _, a, b, _ in PARTS:
        covered |= set(PLAN[IX[a] - 1:IX[b]])
    if covered | {"cover"} != set(PLAN):
        errs.append(f"teacher table misses pages: {sorted(set(PLAN) - covered - {'cover'})}")
    # 8. drawn counts equal the data
    h = {k: render_page(k) for k in PLAN}
    if count(h["a1"], 'class="dts"') != len(DOT_COUNTS) + 2 * len(STEADY_PAIRS):
        errs.append("worksheet 1A: drawn dot rows do not equal the data")
    if count(h["a1"], "<circle") != sum(DOT_COUNTS) + sum(2 * c2 for _, c2, _ in STEADY_PAIRS):
        errs.append("worksheet 1A: drawn dot count does not equal the data")
    if count(h["b1"], 'class="dts"') != len(MARKS) or count(h["b1"], 'class="eq"') != len(BEAT_SUMS):
        errs.append("worksheet 1B: items")
    if count(h["a2"], 'class="stk"') != len(MATCH2) + len(COUNT2) or count(h["b2"], 'class="stk"') != len(BEATROWS2) + len(GAPROWS2) + 1:
        errs.append("worksheets 2A/2B: drawn stick rows do not equal the data")
    if count(h["b2"], 'stroke-dasharray="5 4"') != len(GAPROWS2) or count(h["a3"], 'class="grd"') != len(LADDER_PAIRS):
        errs.append("worksheets 2B/3A: gaps or ladders")
    if count(h["b3"], 'class="grd"') != len(CONTOURS) + 2:
        errs.append("worksheet 3B: ladders")
    if count(h["a3"], 'class="wd"') != 8 or count(h["a4"], 'class="prow"') != len(READ_ROWS) + len(NEXT_SEQ):
        errs.append("worksheets 3A/4A: items")
    if count(h["a4"], 'class="pcell"') != 4 * len(READ_ROWS) + sum(c + 1 for _, c in NEXT_SEQ):
        errs.append("worksheet 4A: cells do not equal the data")
    if count(h["b4"], 'class="prow"') != 4 + 2 + len(SPOT_ROWS):
        errs.append("worksheet 4B: rows")
    if count(h["a5"], 'class="wd"') != len(LOUD_SOFT) + len(FAST_SLOW) or count(h["b5"], 'class="wd"') != len(DOT_WORDS):
        errs.append("worksheets 5A/5B: items")
    if count(h["tix"], 'class="tk"') != 5:
        errs.append("exit tickets: five needed")
    for r in READINGS:
        k = f"r{r['n']}"
        if count(h[k], 'class="q2"') != len(r["qs"]) or count(h[k], 'class="ch"') != 3 or len(re.findall(r"<i>[^<]", h[k])) != len(r["words"]):
            errs.append(f"Read-aloud {r['n']}: drawn questions/options/chips do not match the data")
        if f"{len(r['qs'])} questions" not in h[k]:
            errs.append(f"Read-aloud {r['n']}: header count")
    for k in range(1, 6):
        if len(re.findall(r"<table class=.k.[ >]", h[f"k{k}"])) < 3:
            errs.append(f"key {k}: too few tables")
    for k, tx in h.items():
        low = re.sub(r"<[^>]+>", " ", tx.lower())
        for bad in BANNED:
            if re.search(rf"\b{bad}\b", low):
                errs.append(f"page {k} mentions '{bad}'")
        if re.search(r"\bai\b", low):
            errs.append(f"page {k} mentions AI")
        if "sources.md" in low:
            errs.append(f"page {k} points buyers to SOURCES.md")
    return errs


def verify_images():
    errs = []
    from PIL import Image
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
        if t.count('class="swm"') != 1:
            errs.append(f"{hn}: expected exactly one PREVIEW watermark")
    cv = open(os.path.join(BUILD, "cover.html")).read()
    txt = re.sub(r"<[^>]+>", " ", cv)
    for need in ("5 days", f"{2 * len(READINGS)} worksheets", f"{TOTAL} pages", "Grades 1–2", "No prep", "No instruments", "Sub Plans", "Music", "non-music sub"):
        if need not in txt:
            errs.append(f"cover lacks '{need}'")
    if not os.path.exists(HERO):
        errs.append("art/hero.png missing")
    return errs


def key_text_errors(flat):
    """The answers printed in the PDF's key pages equal the checked data (read back with pdftotext -raw, so rows stay on one line)."""
    errs = []
    plain = flat
    flat = [norm(subprocess.run(["pdftotext", "-raw", "-f", str(i + 1), "-l", str(i + 1), PDF, "-"], capture_output=True, text=True, check=True).stdout)
            for i in range(len(flat))]
    for k in range(1, 6):
        kp = flat[IX[f"k{k}"] - 1]
        r = READINGS[k - 1]
        for i, q in enumerate(r["qs"]):
            want = f"Q{i + 1} {letter(q['a']) if q['t'] == 'mc' else 'DR'} "
            if want not in kp:
                errs.append(f"Key {k}: '{want.strip()}' not found")
            if q["t"] == "mc" and norm(q["c"][q["a"]]) not in plain[IX[f"k{k}"] - 1]:
                errs.append(f"Key {k}: Q{i + 1} answer text not found")
        if f"Exit ticket {k}" not in kp or f"Answer: {TIX[k]}." not in kp:
            errs.append(f"Key {k}: exit ticket answer missing")
    k1, k2, k3, k4, k5 = (flat[IX[f"k{k}"] - 1] for k in range(1, 6))
    for i, c in enumerate(DOT_COUNTS):
        if f"A{i + 1} {c} dots" not in k1:
            errs.append(f"Key 1: count {i + 1} not found")
    for i, a in enumerate(STEADY_ANS):
        if f"B{i + 1} {a} steady row" not in k1:
            errs.append(f"Key 1: steady row {i + 1} not found")
    for i, m in enumerate(MARKS_ANS):
        if f"C{i + 1} X dots {mark_text(m)}" not in k1:
            errs.append(f"Key 1: marks {i + 1} not found")
    for i, ((x, y), s) in enumerate(zip(BEAT_SUMS, SUMS_ANS)):
        if f"D{i + 1} {s} {x} + {y}" not in k1:
            errs.append(f"Key 1: sum {i + 1} not found")
    for i, (r, _) in enumerate(MATCH2):
        if f"A{i + 1} {MATCH2_LET[i]} {row_text(r)}" not in k2:
            errs.append(f"Key 2: match {i + 1} not found")
    for i, c in enumerate(COUNT2_ANS):
        if f"B{i + 1} {c} sounds" not in k2:
            errs.append(f"Key 2: count {i + 1} not found")
    for i, c in enumerate(BEATROWS2_ANS):
        if f"C{i + 1} {c} beats" not in k2:
            errs.append(f"Key 2: beats {i + 1} not found")
    for i, ((r, t), full) in enumerate(zip(GAPROWS2, GAP_FULL)):
        if f"D{i + 1} {SYLLABLE[t]} {row_text(full)}" not in k2:
            errs.append(f"Key 2: filled row {i + 1} not found")
    for i, (w, kind) in enumerate(SOUND_WORDS):
        if f"A{i + 1} {kind.upper()} {w}" not in k3:
            errs.append(f"Key 3: word {w} not found")
    for i, a in enumerate(PAIR_HIGHER):
        if f"B{i + 1} {a} {a} is higher" not in k3:
            errs.append(f"Key 3: ladder {i + 1} not found")
    for i, kd in enumerate(CONTOUR_KIND):
        if f"C{i + 1} {kd.upper()}" not in k3:
            errs.append(f"Key 3: contour {i + 1} not found")
    for i, r in enumerate(READ_ROWS):
        if f"A{i + 1} {r} {WORDS4(r)}" not in k4:
            errs.append(f"Key 4: row {i + 1} not found")
    for i, s in enumerate(NEXT_ANS):
        if f"B{i + 1} {SHAPES[s][0]} {SHAPES[s][2]}" not in k4:
            errs.append(f"Key 4: next shape {i + 1} not found")
    for i, r in enumerate(WORD_ROWS):
        if f"C{i + 1} {WORD_ANS[r]} {WORDS4(r)}" not in k4:
            errs.append(f"Key 4: match {i + 1} not found")
    if f"D1 {SPOT_ANS} repeating row" not in k4:
        errs.append("Key 4: spot-the-pattern answer not found")
    for i, (w, kind) in enumerate(LOUD_SOFT):
        if f"A{i + 1} {kind.upper()} {w}" not in k5:
            errs.append(f"Key 5: {w} not found")
    for i, (w, kind) in enumerate(FAST_SLOW):
        if f"B{i + 1} {kind.upper()} {w}" not in k5:
            errs.append(f"Key 5: {w} not found")
    for i, (w, kind) in enumerate(DOT_WORDS):
        if f"C{i + 1} {'BIG' if kind == 'loud' else 'SMALL'} {w}" not in k5:
            errs.append(f"Key 5: dot size for {w} not found")
    return errs



def verify_layout():
    js = write("layout.js", LAYOUT_JS)
    files = [os.path.join(BUILD, x) for x in ("resource.html", "preview.html", "cover.html", "p1.html", "p2.html", "p3.html")]
    if not all(os.path.exists(x) for x in files):
        return ["build html missing: run gen.py first"]
    r = subprocess.run(["node", js, *files], capture_output=True, text=True, env=node_env())
    if r.returncode != 0:
        return [f"layout script failed: {r.stderr[-300:]}"]
    return json.loads(r.stdout.strip().splitlines()[-1])



def verify_files():
    errs = []
    from pypdf import PdfReader
    from PIL import Image
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON, os.path.join(HERE, "SOURCES.md")]:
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
    for r in READINGS:
        pgt = flat[IX[f"r{r['n']}"] - 1]
        t = pgt.lower()
        for i, q in enumerate(r["qs"]):
            if q.get("ev") and q["ev"].lower() not in t:
                errs.append(f"Reading {r['n']} page: evidence '{q['ev']}' not in the printed text")
            if norm(q["q"]).lower() not in t:
                errs.append(f"Reading {r['n']} page: question {i + 1} text missing")
        if f"Answer key on page {IX[f'k{r['n']}']}" not in pgt:
            errs.append(f"Reading {r['n']}: answer key reference missing")
    for k in range(1, 6):
        for w in "ab":
            if f"Answer key on page {IX[f'k{k}']}" not in flat[IX[f"{w}{k}"] - 1]:
                errs.append(f"worksheet {k}{w.upper()}: answer key reference missing")
        sp = flat[IX[f"s{k}"] - 1]
        mins = [int(x) for x in re.findall(r"(\d+) min\b", sp)]
        if sum(mins[1:]) != MIN_FULL[k]:
            errs.append(f"day {k} script minutes add to {sum(mins[1:])}, not {MIN_FULL[k]}")
        if f"{MIN_SHORT[k]} to {MIN_FULL[k]} minutes" not in sp:
            errs.append(f"day {k} script time range missing")
        for key in (f"r{k}", f"a{k}", f"b{k}"):
            if f"page {IX[key]}" not in sp and f"pages {IX[f'r{k}']}–{IX[f'b{k}']}" not in sp:
                errs.append(f"day {k} script does not point to {key} (page {IX[key]})")
        if f"page {IX[f'k{k}']}" not in sp or f"page {IX['note']}" not in sp or f"page {IX['tix']}" not in sp:
            errs.append(f"day {k} script lacks the key, exit ticket or note-back page")
    ov = flat[IX["overview"] - 1]
    for k in range(1, 6):
        if MINS_TEXT[k] not in ov or prange(f's{k}', f'b{k}') not in ov or f"key {IX[f'k{k}']}" not in ov:
            errs.append(f"overview row {k} times or pages wrong")
    nb = flat[IX["note"] - 1]
    for k in range(1, 6):
        if f"pages {prange(f's{k}', f'b{k}')}" not in nb:
            errs.append(f"note-back form: day {k} page range wrong")
    tn = flat[1]
    for a, f, l, _ in PARTS:
        if prange(f, l) not in tn or a.split(":")[0].split(",")[0] not in tn:
            errs.append(f"teacher notes: '{a}' pages {prange(f, l)} not found")
    if f"{TOTAL} pages" not in tn:
        errs.append("teacher notes: total page count missing")
    alltext = " ".join(flat).lower()
    for bad in BANNED:
        if re.search(rf"\b{bad}\b", alltext):
            errs.append(f"resource text mentions '{bad}'")
    if re.search(r"\bai\b", alltext) or "sources.md" in alltext:
        errs.append("resource text mentions AI or SOURCES.md")
    if "%" in alltext or re.search(r"\b(million|billion)\b", alltext):
        errs.append("resource text contains a statistic-like claim")
    for m in re.finditer(r"\b[Pp]ages? (\d+)(?:–(\d+))?(?: and (\d+))?", " ".join(flat[1:])):
        for g in m.groups():
            if g and not 1 <= int(g) <= TOTAL:
                errs.append(f"cross-reference to page {g} does not exist")
    ptxt = [PdfReader(PREVIEW_PDF).pages[i].extract_text() for i in range(len(PREVIEW_PICKS))]
    if sum("PREVIEW" in t for t in ptxt) != len(PREVIEW_PICKS):
        errs.append("preview PDF: watermark missing on some pages")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        if Image.open(p).size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000 (low-res build?)")
    tj = json.load(open(TPT_JSON))
    if tj["pages"] != len(rd.pages):
        errs.append("tpt.json pages != PDF pages")
    if tj["price"] != "6.50" or tj["license_price"] != "6.50" or not tj.get("tax_code"):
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
        n = len(title)
        if n > 80:
            errs.append(f"UPLOAD.md: title is {n} chars (max 80)")
        if int(m.group(2)) != n:
            errs.append(f"UPLOAD.md: says {m.group(2)} characters, title has {n}")
        if not title.startswith("Music Sub Plans"):
            errs.append("title must start with 'Music Sub Plans'")
    m2 = re.search(r"^## 2\. Description\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m2:
        errs.append("UPLOAD.md: description block missing")
    else:
        d = m2.group(1)
        low = d.lower()
        if any(re.search(rf"\b{b}\b", low) for b in BANNED) or re.search(r"\bai\b", low):
            errs.append("UPLOAD.md: description uses a banned word")
        for need in (f"({TOTAL} pages", "leave a rating", "Follow the Hudson Beat store", "5 days", "(20 pages)", "(5 pages)",
                     f"{ALL_MIN_LO} to {ALL_MIN_HI} minute"):
            if need not in d:
                errs.append(f"UPLOAD.md: description lacks '{need}'")
    for need in (f"${PRICE}", f"{TOTAL} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    for f in ("release", "uploaded", "QA.md"):
        if os.path.exists(os.path.join(HERE, f)):
            errs.append(f"{f} exists: not written by the builder")
    src = open(os.path.join(HERE, "SOURCES.md")).read()
    for need in ("Kod", "National Core Arts Standards", "ta-a", "pitch", "steady beat"):
        if need not in src:
            errs.append(f"SOURCES.md does not list '{need}'")
    errs += verify_images()
    errs += verify_layout()
    return errs


def check():
    errs = verify_data() + verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs))
        sys.exit(1)
    nrows = len(MATCH2) + len(COUNT2) + len(BEATROWS2) + len(GAPROWS2) + 1
    print(f"CHECK OK: {NQ} questions across {len(READINGS)} read-alouds each tied to an evidence phrase found in its printed text; "
          f"{nrows} stick-notation rows all adding up to their beats; answer keys read back from the PDF ({len(STEADY_PAIRS)} steady-row pairs, {len(MATCH2)} stick matches, "
          f"{len(GAPROWS2)} missing beats, {len(SOUND_WORDS)} high/low words, {len(CONTOURS)} contours, {len(READ_ROWS) + len(NEXT_SEQ) + len(WORD_ROWS)} shape rows, "
          f"{len(LOUD_SOFT) + len(FAST_SLOW) + len(DOT_WORDS)} dynamics/tempo words); "
          f"5 days of {'/'.join(f'{MIN_SHORT[k]}-{MIN_FULL[k]}' for k in range(1, 6))} min; {TOTAL} Letter pages, footers, page references ok; "
          f"only Oswald/Source Sans 3, all embedded; every box and table ends above the footer; preview {len(PREVIEW_PICKS)} watermarked pages; images 2000x2000, edges ok; tpt.json and UPLOAD.md ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
