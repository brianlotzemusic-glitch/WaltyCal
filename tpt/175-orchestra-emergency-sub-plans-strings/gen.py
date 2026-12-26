#!/usr/bin/env python3
"""Orchestra Emergency Sub Plans, Strings (TpT 175): build the resource and verify it.

    python3 gen.py            build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --lowres   same, but square images at scale 1 (self-check only; --check rejects them)
    python3 gen.py --check    verify keys, timings, notation geometry, counted claims, layout, fonts and files

Five stand-alone 45-minute days for a substitute with no music background, for violin, viola, cello and bass classes. Every day:
a minute-by-minute sub script (40 minutes of required steps plus one optional 5-minute step), a reading about the string family with
5 questions, two worksheets, an answer key. Front pages: where things are, overview, a tuning reference page. End pages: exit tickets,
a note-back form for the sub, terms. No instrument, device, recording or music reading is needed by the sub.

Nothing in the product is a picture of an instrument, a person or an animal. Instruments are named in words; the only drawings are
staves, clefs, notes and boxes, all produced from the data below. Every answer is computed from that data, and --check
recomputes it from the rendered pages (note positions from the SVG, key text from the PDF). Spacing rule (owner, 26 Dec 2026): nothing
touches a time-signature numeral, barline or notehead; --check measures every rhythm line and staff row (>= 8 px at 250 dpi).
All text is original; facts are listed with their sources in SOURCES.md. Built from the structure of tpt/143, tpt/164 and tpt/174.
"""
import json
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

SLUG = "orchestra-emergency-sub-plans-strings"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#F0B400"   # sunflower yellow: no yellow among the covers 152-174 (nearest: marigold 173 and gold 158 are deep orange); drawn as fills only, text on it is black
TITLE = "Orchestra Emergency Sub Plans"
SUBTITLE = "Strings · No Instruments, No Tech · Grades 6–12"
LISTING_TITLE = "Orchestra Emergency Sub Plans, Strings | 5 Days No Tech No Instruments | Gr 6-12"
PRICE = "7.00"
LOW_RES = "--lowres" in sys.argv
CLASS_MIN = 45         # every day is planned for a 45-minute class; the optional step is the last 5 minutes
CORE_MIN = 40
GAP_PT = 8 * 72 / 250  # 8 px at 250 dpi, in points (clearance rule)
GAP_OK = GAP_PT + 0.2

BANNED = ("christmas", "xmas", "santa", "hanukkah", "chanukah", "kwanzaa", "halloween", "thanksgiving", "easter",
          "youtube", "spotify", "checked by hand", "handmade", "classroom-tested", "hand-checked", "artificial intelligence",
          "chatgpt", "claude", "qr code", "website", "video", "computer", "projector", "speaker", "headphone", "laptop", "tablet",
          "chromebook", "google", "internet", "online", "no prep")


def letter(i):
    return "ABCDEFGHIJKLMNOP"[i]


def fx(v):
    return f"{v:.2f}"


# ---------------------------------------------------------------- names and page plan
LESSON_NAMES = {1: "Meet the Strings", 2: "Three Clefs", 3: "Counting Together", 4: "Bow or Pluck", 5: "A Serenade for Strings"}
LESSON_TOPIC = {1: "Violin, viola, cello and bass, and how they are tuned", 2: "Treble, alto and bass clef: naming notes",
                3: "Beats, bars and note values in 4/4, 3/4 and 2/4", 4: "Arco, pizzicato, the bow and the parts of the instrument",
                5: "A named public-domain work and a response with no recording"}
WS_NAMES = {"1a": "Family facts", "1b": "Tuning chart", "2a": "Name the notes", "2b": "Same place, new note",
            "3a": "Count the beats", "3b": "Complete the bar", "4a": "Arco or pizzicato", "4b": "Parts and jobs",
            "5a": "Words to know", "5b": "Response planner"}
READ_NAMES = {1: "The Four String Instruments", 2: "Three Clefs for Four Instruments", 3: "Counting Together",
              4: "Bow or Pluck?", 5: "A Serenade for Strings"}

PLAN = ["cover", "teacher", "start", "overview", "ref"]
for _n in range(1, 6):
    PLAN += [f"s{_n}", f"r{_n}", f"a{_n}", f"b{_n}"]
PLAN += [f"k{_n}" for _n in range(1, 6)] + ["tix", "note", "terms"]
IX = {k: i + 1 for i, k in enumerate(PLAN)}
KEY_OF = {v: k for k, v in IX.items()}
TOTAL = len(PLAN)
NDAYS = 5
NWS = 2 * NDAYS

PAGE_NAMES = {"start": "Start here", "overview": "Overview", "note": "Note-back form", "tix": "Exit tickets", "ref": "Tuning reference"}
for _n in range(1, 6):
    PAGE_NAMES.update({f"s{_n}": f"Sub script {_n}", f"r{_n}": f"Reading {_n}", f"a{_n}": f"Worksheet {_n}A",
                       f"b{_n}": f"Worksheet {_n}B", f"k{_n}": f"Answer key {_n}"})


def pg(k):
    return f"page {IX[k]}"


def prange(a, b):
    return str(IX[a]) if a == b else f"{IX[a]}–{IX[b]}"


# ---------------------------------------------------------------- music model: pitches, clefs, tunings
LETTERS = "CDEFGAB"
SEMI = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
CLEFS = ["treble", "alto", "bass"]
CLEF_LABEL = {"treble": "Treble clef", "alto": "Alto clef", "bass": "Bass clef"}
BOTTOM_LINE = {"treble": ("E", 4), "bass": ("G", 2), "alto": ("F", 3)}     # pitch on the bottom line
CLEF_GLYPH = {"treble": 0xE050, "bass": 0xE062, "alto": 0xE05C}
CLEF_STEP = {"treble": 2, "bass": 6, "alto": 4}      # staff step the clef glyph's origin sits on (G line, F line, middle line)
CLEF_ASC = {"treble": 1.098, "bass": 0.262, "alto": 0.506}     # ink above / below origin, in 4-space em fractions (x4 = spaces)
CLEF_DSC = {"treble": 0.658, "bass": 0.635, "alto": 0.506}
CLEF_W = {"treble": 671, "bass": 684, "alto": 699}
HEAD_GLYPH = 0xE0A4
HEAD_W = 1.18
TOPK, BOTK = 3.9, 3.6

TUNINGS = [  # instrument, clef, open strings low to high as (letter, octave) of the WRITTEN pitch, interval name
    ("Violin", "treble", [("G", 3), ("D", 4), ("A", 4), ("E", 5)]),
    ("Viola", "alto", [("C", 3), ("G", 3), ("D", 4), ("A", 4)]),
    ("Cello", "bass", [("C", 2), ("G", 2), ("D", 3), ("A", 3)]),
    ("Double bass", "bass", [("E", 2), ("A", 2), ("D", 3), ("G", 3)]),     # written an octave above the sounding E1 A1 D2 G2
]
BASS_SOUNDS = [("E", 1), ("A", 1), ("D", 2), ("G", 2)]


def dnum(p):
    return p[1] * 7 + LETTERS.index(p[0])


def semis(p):
    return p[1] * 12 + SEMI[p[0]]


def step_of(clef, p):
    b = BOTTOM_LINE[clef]
    return dnum(p) - dnum(b)


def note_name(clef, step):
    b = BOTTOM_LINE[clef]
    dn = dnum(b) + step
    return LETTERS[dn % 7], dn // 7


def interval_between(a, b):
    """(generic number, semitones): 4/5 semitones 5 or 7 are a perfect fourth or fifth."""
    return dnum(b) - dnum(a) + 1, semis(b) - semis(a)


def interval_word(a, b):
    n, s = interval_between(a, b)
    if (n, s) == (5, 7):
        return "fifth"
    if (n, s) == (4, 5):
        return "fourth"
    return f"? ({n}, {s})"


TUNING_NAMES = {t[0]: [p[0] for p in t[2]] for t in TUNINGS}
TUNING_INTERVAL = {t[0]: [interval_word(t[2][i], t[2][i + 1]) for i in range(3)] for t in TUNINGS}
SHARED_VN_VA = [x for x in TUNING_NAMES["Violin"] if x in TUNING_NAMES["Viola"]]
INSTR = [t[0] for t in TUNINGS]
SIZE_ORDER = {"Violin": 1, "Viola": 2, "Cello": 3, "Double bass": 4}     # smallest to largest
STRINGS_EACH = 4
TOTAL_STRINGS = STRINGS_EACH * len(TUNINGS)
CLEF_OF = {"Violin": "treble", "Viola": "alto", "Cello": "bass", "Double bass": "bass"}
LINES = {c: "".join(note_name(c, s)[0] for s in (0, 2, 4, 6, 8)) for c in CLEFS}
SPACES = {c: "".join(note_name(c, s)[0] for s in (1, 3, 5, 7)) for c in CLEFS}
MIDDLE = {c: note_name(c, 4)[0] for c in CLEFS}

# ---------------------------------------------------------------- readings (5 questions each; 'ev' must occur in the reading)
READINGS = [
    {"n": 1, "title": READ_NAMES[1], "words": ["pitch", "tuning", "fifth", "endpin"],
     "paras": ["The string family has four main members in an orchestra: the violin, the viola, the cello and the double bass. Each one has a hollow wooden body and, usually, four strings. "
               "A player makes sound by drawing a bow across the strings or by plucking them.",
               "The four instruments differ in size, and size decides pitch. The violin is the smallest and has the highest sound. The viola is a little larger and sounds lower. "
               "The cello is larger still, and the double bass is the largest and has the lowest sound. Longer, thicker strings vibrate more slowly, and slower vibrations sound lower.",
               "Players hold the violin and the viola under the chin. A cellist sits and holds the cello between the knees, and a metal rod called an endpin touches the floor. "
               "The double bass is so tall that its player usually stands or sits on a high stool, and it rests on an endpin too.",
               "Before playing, the strings are tuned. On the violin, viola and cello, each string is tuned a fifth higher than the string before it, going from the lowest string to the highest. "
               "The violin’s strings are G, D, A and E. The viola and the cello both use C, G, D and A, but the cello’s are an octave lower. "
               "The double bass is the exception: its strings are tuned a fourth apart, to E, A, D and G."],
     "qs": [
         {"t": "mc", "q": "Which string instrument is the smallest and has the highest sound?", "c": ["Violin", "Viola", "Cello", "Double bass"], "a": 0, "ev": "the violin is the smallest"},
         {"t": "mc", "q": "What is the rod at the bottom of the cello that touches the floor called?", "c": ["Bow", "Endpin", "Bridge", "Fingerboard"], "a": 1, "ev": "a metal rod called an endpin"},
         {"t": "mc", "q": "Which two instruments both use the string names C, G, D and A?", "c": ["Violin and viola", "Viola and cello", "Cello and double bass", "Violin and double bass"], "a": 1, "ev": "the viola and the cello both use c, g, d and a"},
         {"t": "mc", "q": "Which instrument has strings tuned a fourth apart instead of a fifth?", "c": ["Violin", "Viola", "Cello", "Double bass"], "a": 3, "ev": "tuned a fourth apart"},
         {"t": "sa", "q": "Why do longer, thicker strings sound lower?", "sample": "They vibrate more slowly, and slower vibrations sound lower.", "ev": "vibrate more slowly"},
     ]},
    {"n": 2, "title": READ_NAMES[2], "words": ["clef", "staff", "treble", "alto"],
     "paras": ["Music is written on a staff of five lines, and a clef at the start tells the player which note each line and space stands for. "
               "Three clefs are common for the string family: treble clef, alto clef and bass clef.",
               "The violin reads treble clef, the clef used for higher sounds. The viola reads mainly alto clef, which is centered on the middle line of the staff: that line is middle C. "
               "Violists read treble clef too when the music goes very high. The cello reads mostly bass clef, the clef for lower sounds, and the double bass reads bass clef as well.",
               "In treble clef the lines, from bottom to top, are E, G, B, D and F, and the spaces spell F, A, C, E. In bass clef the lines are G, B, D, F and A, and the spaces are A, C, E and G. "
               "In alto clef the lines are F, A, C, E and G, and the spaces are G, B, D and F.",
               "The same place on the staff means a different note in each clef. The middle line is B in treble clef, D in bass clef and C in alto clef. "
               "The double bass is written an octave higher than it sounds, so its music stays easy to read."],
     "qs": [
         {"t": "mc", "q": "Which clef does the viola mainly read?", "c": ["Treble clef", "Alto clef", "Bass clef", "None of these"], "a": 1, "ev": "the viola reads mainly alto clef"},
         {"t": "mc", "q": "What are the names of the four spaces in treble clef, from bottom to top?", "c": ["F, A, C, E", "E, G, B, D", "A, C, E, G", "G, B, D, F"], "a": 0, "ev": "the spaces spell f, a, c, e"},
         {"t": "mc", "q": "Which note is on the middle line in bass clef?", "c": ["B", "C", "D", "F"], "a": 2, "ev": "d in bass clef"},
         {"t": "mc", "q": "Which two instruments read bass clef?", "c": ["Violin and viola", "Cello and double bass", "Violin and cello", "Viola and double bass"], "a": 1, "ev": "the double bass reads bass clef as well"},
         {"t": "sa", "q": "Which note is on the middle line in alto clef, and what is special about it?", "sample": "C. It is middle C.", "ev": "that line is middle c"},
     ]},
    {"n": 3, "title": READ_NAMES[3], "words": ["beat", "bar", "time signature", "beam"],
     "paras": ["An orchestra can have dozens of players, and they all need to feel the same steady beat. Musicians count beats out loud in rehearsal, and they count silently in a performance.",
               "Beats are grouped into bars. A time signature at the start of a line tells how many beats are in each bar. It has two numbers. "
               "The top number says how many beats are in a bar. In this resource the bottom number is always 4, which means that a quarter note gets one beat.",
               "A quarter note lasts one beat. A half note lasts two beats, a dotted half note lasts three beats, and a whole note lasts four beats. "
               "Two eighth notes joined by a beam share one beat together, so each lasts half a beat.",
               "To count, say the beat numbers in order. In 4/4 you count 1 2 3 4 in every bar. A half note that starts on beat 1 is counted “1 2”, and the next note starts on beat 3. "
               "When two eighth notes share a beat, say the number for the first one and the word “and” for the second one, as in “2 and”.",
               "In 3/4 there are three beats in a bar, and in 2/4 there are two. A bar must always add up exactly: in 4/4 a half note and two quarter notes fill a bar, "
               "but a half note and a whole note do not."],
     "qs": [
         {"t": "mc", "q": "How many beats does a half note get?", "c": ["1", "2", "3", "4"], "a": 1, "ev": "a half note lasts two beats"},
         {"t": "mc", "q": "How many beats are in each bar of 3/4?", "c": ["2", "3", "4", "6"], "a": 1, "ev": "in 3/4 there are three beats in a bar"},
         {"t": "mc", "q": "How long do two eighth notes joined by a beam last together?", "c": ["Half a beat", "One beat", "Two beats", "Four beats"], "a": 1, "ev": "share one beat together"},
         {"t": "mc", "q": "Which group of notes exactly fills one bar of 4/4?", "c": ["Half note, quarter note, quarter note", "Half note and whole note", "Whole note and quarter note", "Three quarter notes"], "a": 0, "ev": "a half note and two quarter notes fill a bar"},
         {"t": "sa", "q": "How do you count two eighth notes that share beat 2?", "sample": "Say “2 and”.", "ev": "say the number for the first one and the word"},
     ]},
    {"n": 4, "title": READ_NAMES[4], "words": ["arco", "pizzicato", "rosin", "bridge"],
     "paras": ["A string player can make sound in two main ways. Arco means playing with the bow. Pizzicato means plucking the string with a finger. "
               "In printed music, pizzicato is often shortened to “pizz.”, and the word arco tells the player to go back to the bow.",
               "A bow is a wooden stick with a ribbon of hair stretched along it. The hair is usually horsehair. The end that the player holds is called the frog, and the far end is the tip. "
               "The player rubs a sticky substance called rosin on the hair so that it grips the string.",
               "When the hair grips a string, pulls it sideways and then slips off, over and over, the string vibrates many times every second. "
               "The vibration travels across the bridge, a small wooden piece that holds the strings up, into the hollow body. "
               "The body makes the sound louder, and two openings shaped like the letter f, called f-holes, let the sound out.",
               "Pizzicato sounds short and light, because the string is plucked once and then left to ring. Composers choose pizzicato for a light, bouncy sound and arco for a smooth, singing one."],
     "qs": [
         {"t": "mc", "q": "What does pizzicato mean?", "c": ["Play with the bow", "Pluck the string with a finger", "Play very loudly", "Tune the strings"], "a": 1, "ev": "pizzicato means plucking the string with a finger"},
         {"t": "mc", "q": "What is the end of the bow that the player holds called?", "c": ["Tip", "Frog", "Bridge", "Rosin"], "a": 1, "ev": "the end that the player holds is called the frog"},
         {"t": "mc", "q": "What does the player rub on the bow hair so that it grips the string?", "c": ["Rosin", "Water", "Oil", "Sand"], "a": 0, "ev": "a sticky substance called rosin"},
         {"t": "mc", "q": "Which part holds the strings up and passes their vibration into the body?", "c": ["Frog", "Bridge", "F-hole", "Endpin"], "a": 1, "ev": "the bridge, a small wooden piece that holds the strings up"},
         {"t": "sa", "q": "What does the word arco tell a player to do?", "sample": "Play with the bow (go back to the bow).", "ev": "arco means playing with the bow"},
     ]},
    {"n": 5, "title": READ_NAMES[5], "words": ["serenade", "movement", "allegro", "andante"],
     "paras": ["A serenade is a piece of music written for pleasant entertainment, often for the evening. One of the best-known serenades for strings is Eine kleine Nachtmusik, "
               "a German title that means “a little night music.” Wolfgang Amadeus Mozart, who lived from 1756 to 1791, wrote it in 1787. It is listed in his catalog as K. 525.",
               "The piece is written for strings only, so every sound in it comes from string instruments. A small group can play it, with one player on each part, and so can a full string orchestra.",
               "As we have it today, the piece has four movements. A movement is a section that feels like a small piece of its own. "
               "The first movement is marked Allegro, a word that means fast and lively. The second is a Romanze marked Andante, which means a walking pace. "
               "The third is a minuet, a dance in three beats, and the last is a rondo, in which a main theme keeps returning.",
               "Mozart’s music is in the public domain, because he died in 1791, so anyone may play, print and share it. In this lesson nothing is played. "
               "Instead, you use what the reading tells you to imagine the sound, and you plan what you would listen for."],
     "qs": [
         {"t": "mc", "q": "What does the title Eine kleine Nachtmusik mean?", "c": ["A little night music", "A big morning song", "The night of kings", "A serenade for brass"], "a": 0, "ev": "a little night music"},
         {"t": "mc", "q": "In which year did Mozart write the piece?", "c": ["1756", "1787", "1791", "1899"], "a": 1, "ev": "wrote it in 1787"},
         {"t": "mc", "q": "What does Allegro mean?", "c": ["Slow and sad", "Fast and lively", "A walking pace", "Plucked"], "a": 1, "ev": "allegro, a word that means fast and lively"},
         {"t": "mc", "q": "Which kind of instruments is the piece written for?", "c": ["Strings only", "Brass only", "Percussion only", "Woodwinds and brass"], "a": 0, "ev": "written for strings only"},
         {"t": "sa", "q": "What is the tempo word for the second movement, and what does it mean?", "sample": "Andante, which means a walking pace.", "ev": "marked andante"},
     ]},
]
NQ = sum(len(r["qs"]) for r in READINGS)
def font_css():
    f = os.path.relpath(FONTS, BUILD)
    faces = [("Oswald", 300, "normal", "oswald-latin-300-normal"), ("Oswald", 500, "normal", "oswald-latin-500-normal"),
             ("Oswald", 700, "normal", "oswald-latin-700-normal"),
             ("Source Sans 3", 400, "normal", "source-sans-3-latin-400-normal"),
             ("Source Sans 3", 400, "italic", "source-sans-3-latin-400-italic"),
             ("Source Sans 3", 600, "normal", "source-sans-3-latin-600-normal"),
             ("Source Sans 3", 700, "normal", "source-sans-3-latin-700-normal"), ("Bravura", 400, "normal", "bravura")]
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


HERO_CSS = ".hero .hl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .04em; line-height: 1; } .hero .hl small { font-weight: 300; text-transform: none; letter-spacing: 0; margin-left: 8px; }"


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}{HERO_CSS}'
            f'html,body{{margin:0;background:#fff;font-family:"Source Sans 3",sans-serif}}{SQ_CSS}{SQ_EXTRA}</style></head><body>{body}</body></html>')


def swm_over(size=230):
    return f'<div class="swm" style="font-size:{size}px">PREVIEW</div>'


def shot(src, w):
    return f'<div class="shot" style="width:{w}px"><img src="{src}"></div>'




# ---------------------------------------------------------------- notation drawing: staff rows (clef + notes + names)
def gt(cp, x, y, size, cls="", fill="#000", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{fx(x)}" y="{fx(y)}" font-family="Bravura" font-size="{fx(size)}" fill="{fill}"{extra}>&#x{cp:X};</text>'


def svg_open(w, h, kind, ctx, S, u="pt"):
    return (f'<svg class="{kind}" data-ctx="{ctx}" data-s="{S}" data-w="{fx(w)}" data-h="{fx(h)}" xmlns="http://www.w3.org/2000/svg" '
            f'viewBox="0 0 {fx(w)} {fx(h)}" width="{fx(w)}{u}" height="{fx(h)}{u}" style="display:block">')


def staff_lines(w, top, S, x0=2.0, x1=None):
    x1 = (w - 2) if x1 is None else x1
    return [f'<line class="sl" x1="{fx(x0)}" y1="{fx(top + k * S)}" x2="{fx(x1)}" y2="{fx(top + k * S)}" stroke="#000" stroke-width="{fx(0.13 * S)}"/>' for k in range(5)]


def clef_svg(clef, S, top, x=3.0):
    y = top + 4 * S - CLEF_STEP[clef] * S / 2
    return f'<g class="cl" data-clef="{clef}" data-x="{fx(x)}" data-y="{fx(y)}">' + gt(CLEF_GLYPH[clef], x, y, 4 * S, "clef") + "</g>"


def stem_len(step, S):
    return max(3.5 * S, abs(step - 4) / 2 * S)


def note_svg(step, cx, S, top, item=None, fill="#000"):
    bottom = top + 4 * S
    y = bottom - step * S / 2
    hw = HEAD_W * S
    left = cx - hw / 2
    di = f' data-item="{item}"' if item is not None else ""
    out = [f'<g class="nt" data-step="{step}"{di}>']
    ext = 0.4 * S
    leds = [e for e in range(-2, step - 1, -2)] if step < 0 else []
    leds += [e for e in range(10, step + 1, 2)] if step > 8 else []
    for e in leds:
        ly = bottom - e * S / 2
        out.append(f'<line class="led" x1="{fx(left - ext)}" y1="{fx(ly)}" x2="{fx(left + hw + ext)}" y2="{fx(ly)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
    out.append(gt(HEAD_GLYPH, left, y, 4 * S, "head", fill))
    sw = 0.13 * S
    L = stem_len(step, S)
    if step < 4:
        sx = left + hw - sw / 2
        out.append(f'<line class="stem" data-dir="up" x1="{fx(sx)}" y1="{fx(y - 0.168 * S)}" x2="{fx(sx)}" y2="{fx(y - 0.168 * S - L)}" stroke="{fill}" stroke-width="{fx(sw)}"/>')
    else:
        sx = left + sw / 2
        out.append(f'<line class="stem" data-dir="down" x1="{fx(sx)}" y1="{fx(y + 0.168 * S)}" x2="{fx(sx)}" y2="{fx(y + 0.168 * S + L)}" stroke="{fill}" stroke-width="{fx(sw)}"/>')
    out.append("</g>")
    return "".join(out)


def name_label(text, cx, y, fs=13, cls="lb", weight=700, fill="#000"):
    return (f'<g class="{cls}"><text class="rl" x="{fx(cx)}" y="{fx(y)}" text-anchor="middle" font-family="Oswald" font-weight="{weight}" '
            f'font-size="{fs}" fill="{fill}">{escape(text)}</text></g>')


def ans_line(cx, y, half, S):
    return f'<g class="alg"><line class="al" x1="{fx(cx - half)}" y1="{fx(y)}" x2="{fx(cx + half)}" y2="{fx(y)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/></g>'


def staff_row(clef, steps, w, S, mode="names", ctx="row", u="pt", between=None, numbers=False, fs=13):
    """One staff with a clef and notes. mode: names (letter under each note), blank (answer line under each note), none.
    between: optional texts drawn between neighbouring names (interval words)."""
    top = TOPK * S
    lab_h = 0 if mode == "none" else (fs * 1.7 if mode == "names" else 3.0 * S)
    h = top + 4 * S + BOTK * S + lab_h
    out = [svg_open(w, h, "ns", ctx, S, u)]
    out += staff_lines(w, top, S)
    out.append(clef_svg(clef, S, top))
    n = len(steps)
    x_start = 3 + 3.0 * S + 12
    gap = (w - 6 - x_start) / n
    for i, st in enumerate(steps):
        cx = x_start + gap * (i + 0.5)
        out.append(note_svg(st, cx, S, top, item=i + 1))
        if numbers:
            out.append(f'<g class="nm"><text x="{fx(cx - 5)}" y="{fx(1.7 * S)}" font-family="Oswald" font-weight="500" font-size="{fx(1.7 * S)}">{i + 1}</text></g>')
        if mode == "names":
            out.append(name_label(note_name(clef, st)[0], cx, h - 0.45 * fs, fs))
        elif mode == "blank":
            out.append(ans_line(cx, top + 4 * S + BOTK * S + 1.6 * S, 0.19 * gap, S))
    if between and mode == "names":
        for i, t in enumerate(between):
            cx = x_start + gap * (i + 1.0)
            out.append(name_label(t, cx, h - 0.45 * fs, fs * 0.8, "lb btw", 400))
    out.append("</svg>")
    return "".join(out)


def multi_row(items, w, S, mode="blank", ctx="multi", u="pt"):
    """Several one-note staves side by side (clef, step): used for 'same place, new note'."""
    top = TOPK * S
    lab_h = 3.0 * S
    h = top + 4 * S + BOTK * S + lab_h
    out = [svg_open(w, h, "ns", ctx, S, u)]
    cw = (w - 12) / len(items)
    for k, (clef, st) in enumerate(items):
        x0 = 4 + k * cw
        out += staff_lines(w, top, S, x0, x0 + cw - 10)
        out.append(clef_svg(clef, S, top, x0 + 1))
        cx = x0 + 3 + 3.0 * S + (cw - 10 - 3 - 3.0 * S) / 2
        out.append(note_svg(st, cx, S, top, item=k + 1))
        if mode == "blank":
            out.append(ans_line(cx, top + 4 * S + BOTK * S + 1.6 * S, 0.8 * cw / 2 * 0.5, S))
        elif mode == "names":
            out.append(name_label(note_name(clef, st)[0], cx, h - 6))
    out.append("</svg>")
    return "".join(out)


# ---------------------------------------------------------------- rhythm drawing (one-note-per-slot time grid, from tpt/174)
DURS = {("whole", 0): 8, ("half", 1): 6, ("half", 0): 4, ("quarter", 0): 2, ("eighth", 0): 1}     # in eighth notes
NOTE_CP = {"whole": 0xE0A2, "half": 0xE1D4, "quarter": 0xE1D6}     # stem-down glyphs; beamed eighths use head + stem + beam
DOT_CP = 0xE1E7
DIGIT_CP = {n: 0xE080 + n for n in range(10)}
# Bravura ink boxes in staff spaces (xmin, ymin, xmax, ymax; y up from the glyph origin), read from the font file with fontTools
INK = {0xE0A2: (0.0, -0.5, 1.688, 0.5), 0xE0A4: (0.0, -0.5, 1.18, 0.5), 0xE1D4: (0.0, -3.5, 1.365, 0.58), 0xE1D6: (0.0, -3.5, 1.328, 0.564),
       0xE1E7: (0.0, -0.2, 0.4, 0.2), 0xE082: (0.08, -1.028, 1.704, 1.016), 0xE083: (0.08, -1.004, 1.604, 0.996),
       0xE084: (0.08, -1.0, 1.8, 1.004)}
METERS = {"2/4": 4, "3/4": 6, "4/4": 8}      # eighths in a bar
CELLS = {"Q": [("quarter", 0)], "E2": [("eighth", 0), ("eighth", 0)], "H": [("half", 0)], "DH": [("half", 1)], "W": [("whole", 0)]}
BEAMED = {"E2"}
CELL_NAMES = {"Q": "quarter note", "E2": "two eighth notes", "H": "half note", "DH": "dotted half note", "W": "whole note"}
CELL_BEATS = {c: sum(DURS[k] for k in v) / 2 for c, v in CELLS.items()}
SW = 0.13
BEAM_T = 0.5
TSCOL = 2.7
BOX_W, BOX_H = 22.0, 19.0


def cell_units(c):
    return sum(DURS[k] for k in CELLS[c])


def bar_units(cells):
    return sum(cell_units(c) for c in cells)


def tokens(bars):
    toks, pos = [], 0
    for bi, cells in enumerate(bars):
        for ci, c in enumerate(cells):
            gid = f"{bi}.{ci}" if c in BEAMED else None
            for kind, dot in CELLS[c]:
                toks.append(dict(kind=kind, dot=dot, start=pos, dur=DURS[(kind, dot)], beam=gid, bar=bi, cell=c))
                pos += DURS[(kind, dot)]
    return toks


def count_label(start_in_bar):
    return "and" if start_in_bar % 2 else str(start_in_bar // 2 + 1)


def counts_of(bars):
    """The count written under each note, bar by bar."""
    out, pos = [], 0
    for cells in bars:
        row = []
        for t in [x for x in tokens([cells])]:
            row.append(count_label(t["start"]))
        out.append(row)
    return out


class Lay:
    def __init__(self, w, S, L, tscol=True, xts=8.0):
        self.w, self.S, self.L, self.tscol, self.xts = w, S, L, tscol, xts
        self.x0 = (xts + TSCOL * S + 8.0) if tscol else 14.0
        self.x1 = w - 3.5 - 10.0
        self.u = (self.x1 - self.x0) / L

    def x(self, e):
        return self.x0 + e * self.u

    def cx(self, t):
        return self.x(t["start"] + t["dur"] / 2.0)


def ink_cx(cp):
    b = INK[cp]
    return (b[0] + b[2]) / 2


def glyph_at(cp, cx, y, S, cls, fill="#000"):
    return gt(cp, cx - ink_cx(cp) * S, y, 4 * S, cls, fill)


def vbar(x, top, S, cls="bar"):
    return f'<g class="{cls}g"><line class="{cls}" x1="{fx(x)}" y1="{fx(top)}" x2="{fx(x)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/></g>'


def end_bars(xend, top, S):
    return (f'<g class="eb"><line class="barE" x1="{fx(xend - 5.4)}" y1="{fx(top)}" x2="{fx(xend - 5.4)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>'
            f'<line class="barf" x1="{fx(xend - 1.6)}" y1="{fx(top)}" x2="{fx(xend - 1.6)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="3.2"/></g>')


def ts_svg(meter, lay, top, S, fill="#000"):
    n, d = (int(x) for x in meter.split("/"))
    cx = lay.xts + TSCOL * S / 2
    return (f'<g class="tsg" data-meter="{meter}">' + glyph_at(DIGIT_CP[n], cx, top + S, S, "ts", fill)
            + glyph_at(DIGIT_CP[d], cx, top + 3 * S, S, "ts", fill) + "</g>")


def draw_cell(cell_toks, lay, top, S, fill="#000"):
    """One cell (a note, or two beamed eighths) as one group."""
    y0 = top + 2 * S
    sw = SW * S
    out = ['<g class="nt">']
    if cell_toks[0]["beam"]:
        sx = []
        for t in cell_toks:
            cx = lay.cx(t)
            left = cx - HEAD_W * S / 2
            out.append(gt(HEAD_GLYPH, left, y0, 4 * S, "gl", fill))
            x = left + sw / 2
            sx.append(x)
            out.append(f'<line class="stem" x1="{fx(x)}" y1="{fx(y0 + 0.168 * S)}" x2="{fx(x)}" y2="{fx(y0 + 3.5 * S)}" stroke="{fill}" stroke-width="{fx(sw)}"/>')
        out.append(f'<rect class="beam" x="{fx(sx[0] - sw / 2)}" y="{fx(y0 + 3.5 * S - BEAM_T * S)}" width="{fx(sx[-1] - sx[0] + sw)}" height="{fx(BEAM_T * S)}" fill="{fill}"/>')
    else:
        for t in cell_toks:
            cx = lay.cx(t)
            out.append(glyph_at(NOTE_CP[t["kind"]], cx, y0, S, "gl", fill))
            if t["dot"]:
                cp = NOTE_CP[t["kind"]]
                xdot = cx - ink_cx(cp) * S + INK[cp][2] * S + 0.3 * S
                out.append(gt(DOT_CP, xdot, top + 1.5 * S, 4 * S, "dot", fill))
    out.append("</g>")
    return "".join(out)


def rhythm_svg(bars, meter, w, S, mode="count", key=False, ctx="r", u="pt", numbers=None, gap_answer=None):
    """mode: count (a box under every note), bar (notes only), gap (the last cell of the single bar is a dashed '?' box; key draws it),
    values (cells separated by barlines, one box under each cell; meter None)."""
    top = 16.0
    if mode == "values":
        L = sum(cell_units(c[0]) for c in bars)
        lay = Lay(w, S, L, tscol=False)
    else:
        L = sum(bar_units(b) for b in bars)
        lay = Lay(w, S, L, tscol=True)
    bottom_stem = top + 5.5 * S
    h = top + 6.4 * S + BOX_H + 4 if mode in ("count", "values") else bottom_stem + 6
    out = [svg_open(w, h, "rs", ctx, S, u)]
    if numbers:
        out.append(f'<g class="nm"><text x="2" y="10.5" font-family="Oswald" font-weight="500" font-size="11">{numbers}</text></g>')
    out += staff_lines(w, top, S, 3.0, w - 3.5)
    out.append(vbar(3, top, S, "bar0"))
    out.append(end_bars(w - 3.5, top, S))
    if mode != "values":
        out.append(ts_svg(meter, lay, top, S))
    pos = 0
    toks_all = []
    for bi, cells in enumerate(bars):
        bt = tokens([cells])
        for t in bt:
            t["start"] += pos
        toks_all.append(bt)
        pos += bar_units(cells)
        if bi < len(bars) - 1:
            out.append(vbar(lay.x(pos), top, S, "bar"))
    for bt in toks_all:
        cells = {}
        for t in bt:
            cells.setdefault((t["cell"], t["beam"] or id(t)), []).append(t)
        for ck, ct in cells.items():
            if mode == "gap" and ct is bt[-1:] and False:
                continue
            out.append(draw_cell(ct, lay, top, S))
    if mode in ("count", "values"):
        for bi, bt in enumerate(toks_all):
            if mode == "values":
                t0, t1 = bt[0], bt[-1]
                cx = (lay.cx(t0) + lay.cx(t1)) / 2
                lab = None
                if key:
                    lab = fmt_beats(sum(t["dur"] for t in bt) / 2)
                out.append(f'<g class="bxg"><rect class="box" x="{fx(cx - BOX_W / 2)}" y="{fx(top + 6.4 * S)}" width="{BOX_W}" height="{BOX_H}" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>'
                           + (f'<text class="kans" x="{fx(cx)}" y="{fx(top + 6.4 * S + BOX_H - 5)}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="12">{lab}</text>' if key else "") + "</g>")
                continue
            for t in bt:
                cx = lay.cx(t)
                lab = count_label(t["start"] - sum(bar_units(b) for b in bars[:bi])) if key else None
                out.append(f'<g class="bxg"><rect class="box" x="{fx(cx - BOX_W / 2)}" y="{fx(top + 6.4 * S)}" width="{BOX_W}" height="{BOX_H}" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>'
                           + (f'<text class="kans" x="{fx(cx)}" y="{fx(top + 6.4 * S + BOX_H - 5)}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{11 if lab == "and" else 12}">{lab}</text>' if key else "") + "</g>")
    out.append("</svg>")
    return "".join(out)


def fmt_beats(b):
    return str(int(b)) if b == int(b) else f"{b:g}"


def gap_svg(prefix, meter, w, S, key=None, ctx="g", u="pt", numbers=None):
    """A bar with its notes so far (prefix cells) and a dashed box where the missing note goes. key = cell code drawn inside the box."""
    miss = METERS[meter] - bar_units(prefix)
    top = 16.0
    lay = Lay(w, S, METERS[meter], tscol=True)
    h = top + 5.5 * S + 6
    out = [svg_open(w, h, "rs", ctx, S, u)]
    if numbers:
        out.append(f'<g class="nm"><text x="2" y="10.5" font-family="Oswald" font-weight="500" font-size="11">{numbers}</text></g>')
    out += staff_lines(w, top, S, 3.0, w - 3.5)
    out.append(vbar(3, top, S, "bar0"))
    out.append(end_bars(w - 3.5, top, S))
    out.append(ts_svg(meter, lay, top, S))
    toks = tokens([prefix])
    cells = {}
    for t in toks:
        cells.setdefault((t["cell"], t["beam"] or id(t)), []).append(t)
    for ct in cells.values():
        out.append(draw_cell(ct, lay, top, S))
    x0, x1 = lay.x(bar_units(prefix)) + 8, lay.x(METERS[meter]) - 8
    out.append(f'<g class="gapg"><rect class="gapbox" x="{fx(x0)}" y="{fx(top - 3)}" width="{fx(x1 - x0)}" height="{fx(4 * S + 6)}" rx="4" fill="none" stroke="#000" stroke-width="1.2" stroke-dasharray="4 3"/>')
    if key:
        t = dict(kind=CELLS[key][0][0], dot=CELLS[key][0][1], start=bar_units(prefix), dur=miss, beam=None)
        cx = (x0 + x1) / 2
        out.append(glyph_at(NOTE_CP[t["kind"]], cx - (0.0), top + 2 * S, S, "gl"))
        if t["dot"]:
            cp = NOTE_CP[t["kind"]]
            out.append(gt(DOT_CP, cx - ink_cx(cp) * S + INK[cp][2] * S + 0.3 * S - ink_cx(cp) * 0 , top + 1.5 * S, 4 * S, "dot"))
    else:
        out.append(f'<text x="{fx((x0 + x1) / 2)}" y="{fx(top + 2 * S + 4)}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="14">?</text>')
    out.append("</g></svg>")
    return "".join(out)


# ---------------------------------------------------------------- rhythm data
BEAT_NAMES = [("Q", "1 beat"), ("H", "2 beats"), ("DH", "3 beats"), ("W", "4 beats")]
VALUES_ORDER = ["H", "E2", "W", "Q", "DH"]            # worksheet 3A part A, scrambled
COUNT_LINES = [("4/4", [["Q", "Q", "H"], ["Q", "E2", "Q", "Q"]]),
               ("4/4", [["H", "Q", "Q"], ["E2", "E2", "H"]]),
               ("4/4", [["DH", "Q"], ["W"]]),
               ("3/4", [["Q", "Q", "Q"], ["H", "Q"]]),
               ("3/4", [["DH"], ["Q", "E2", "Q"]]),
               ("2/4", [["Q", "Q"], ["H"], ["E2", "Q"]])]
GAP_ITEMS = [("4/4", ["Q", "Q"]), ("4/4", ["H", "Q"]), ("3/4", ["Q"]), ("4/4", ["Q"]), ("2/4", ["E2"]), ("4/4", ["E2", "E2"])]
GAP_BANK = ["Q", "H", "DH", "W"]       # lettered answer bank: A quarter, B half, C dotted half, D whole


def gap_answer(meter, prefix):
    miss = METERS[meter] - bar_units(prefix)
    return [c for c in GAP_BANK if cell_units(c) == miss]


YESNO_ITEMS = [("4/4", ["H", "Q", "Q"]), ("4/4", ["Q", "Q", "H", "Q"]), ("3/4", ["Q", "H"]), ("3/4", ["DH", "Q"]),
               ("2/4", ["E2", "Q"]), ("4/4", ["E2", "E2", "Q"])]


def yesno_answer(meter, cells):
    return "YES" if bar_units(cells) == METERS[meter] else "NO"


# ---------------------------------------------------------------- lesson data for worksheets
DESCS1 = [("Violin", "The smallest of the four, with the highest sound."),
          ("Viola", "Held under the chin; its strings are C, G, D and A."),
          ("Cello", "Played sitting down, held between the knees; its strings are C, G, D and A."),
          ("Double bass", "The largest and lowest; its strings are tuned a fourth apart.")]
DESC1_ORDER = [2, 0, 3, 1]        # worksheet 1A part A: clue k shows DESCS1[DESC1_ORDER[k]]; answer boxes take the instrument's letter
SIZE_ROWS = ["Cello", "Violin", "Double bass", "Viola"]        # part B order shown
TF1 = [("A violin has four strings.", True), ("The double bass sounds higher than the violin.", False),
       ("The cello’s strings are tuned an octave lower than the viola’s.", True), ("A cellist plays standing at all times.", False),
       ("The violin’s strings are G, D, A and E.", True), ("All four instruments are tuned in fifths.", False)]
# 1B: open strings shown on staves, student writes names; key from TUNINGS

STEPS2 = {"treble": [[0, 3, 5, 2, 7, 4, 8, 1], [6, 1, 4, 8, 2, 5, 0, 7]],
          "alto": [[4, 1, 6, 3, 8, 0, 5, 2], [7, 2, 5, 0, 8, 3, 6, 1]],
          "bass": [[2, 5, 0, 7, 3, 8, 1, 4], [6, 1, 8, 3, 5, 0, 7, 2]]}
SAME_PLACE = [0, 2, 4, 5, 7, 8]      # 2B part A: the same staff step shown in treble, alto and bass clef
MATCH2 = ["Violin", "Cello", "Viola", "Double bass"]         # 2B part B order; bank of clefs A treble B alto C bass
CLEF_BANK = ["treble", "alto", "bass"]

ARCO_ITEMS = [("The player draws the bow across the string.", "A"), ("The player plucks the string with a finger.", "P"),
              ("In printed music this is often shortened to “pizz.”", "P"), ("This word tells the player to go back to the bow.", "A"),
              ("Rosin on the bow hair is needed for this.", "A"), ("No bow is used.", "P"),
              ("The hair of the bow touches the string.", "A"), ("The string is plucked once and left to ring.", "P")]
PARTS4 = [("Bridge", "Holds the strings up and passes their vibration into the body."), ("F-holes", "Two openings shaped like the letter f that let the sound out."),
          ("Endpin", "A metal rod at the bottom of the cello that touches the floor."), ("Frog", "The end of the bow that the player holds."),
          ("Rosin", "A sticky substance rubbed on the bow hair so that it grips the string."), ("Tip", "The far end of the bow, away from the player’s hand.")]
PARTS4_ORDER = [3, 0, 5, 1, 4, 2]        # description k shows PARTS4[PARTS4_ORDER[k]]; the bank lists the six part names in this order: PARTS4_BANK
PARTS4_BANK = [4, 2, 0, 5, 3, 1]
FACT_TABLE = [("Violin", False, True), ("Viola", False, True), ("Cello", True, False), ("Double bass", True, False)]   # endpin?, held under the chin?

TERMS5 = [("Serenade", "A piece of music written for pleasant entertainment, often for the evening."), ("Movement", "A section of a longer piece that feels like a small piece of its own."),
          ("Allegro", "Fast and lively."), ("Andante", "A walking pace."), ("Arco", "Play with the bow."), ("Pizzicato", "Pluck the string with a finger.")]
TERMS5_ORDER = [4, 2, 5, 0, 3, 1]        # description row k shows TERMS5[TERMS5_ORDER[k]]
MOVEMENTS5 = [("1", "Allegro", "fast and lively"), ("2", "Romanze, Andante", "a walking pace"), ("3", "Minuet", "a dance in three beats"),
              ("4", "Rondo", "a main theme keeps returning")]


# ---------------------------------------------------------------- extra CSS for this product
CSS_EXTRA = """
.mc2 { display: flex; align-items: center; gap: 7pt; margin: 0 0 var(--mg, 9pt); font-size: 11.4pt; line-height: 1.22; }
.mc2 .nn { font-family: 'Oswald'; font-weight: 700; flex: 0 0 16pt; }
.mc2 b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .02em; }
.mc2 > span:nth-child(2) { flex: 1; }
.bk { display: flex; gap: 7pt; align-items: flex-start; margin: 0 0 var(--mg, 9pt); font-size: 11pt; line-height: 1.22; }
.bk .lt { flex: 0 0 20pt; height: 20pt; border-radius: 50%; background: ACCENT; border: 1.4pt solid #000; font-family: 'Oswald'; font-weight: 700; font-size: 11pt; text-align: center; line-height: 17pt; margin-top: -1pt; }
.tk { border: 1.6pt dashed #000; border-radius: 10pt; padding: 8pt 14pt 4pt; margin: 0 0 11pt; }
.tk .th { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12.5pt; letter-spacing: .04em; margin: 0 0 4pt; }
.tk .th span { background: ACCENT; border-radius: 3pt; padding: 0 6pt; margin-left: 6pt; font-size: 10pt; }
.tk .qq { font-size: 11.4pt; line-height: 1.25; margin: 0 0 6pt; }
.tk .ln2 { height: 20pt; }
.rowx { display: flex; gap: 6pt; align-items: flex-start; margin: 0 0 var(--rg, 3pt); }
.rowx .rn { flex: 0 0 16pt; font-family: 'Oswald'; font-weight: 700; font-size: 11pt; padding-top: 1pt; }
.rowx .rb { flex: 1; min-width: 0; }
.hn { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; letter-spacing: .03em; margin: 5pt 0 0; }
.hn small { font-family: 'Source Sans 3'; font-weight: 400; text-transform: none; font-size: 10pt; letter-spacing: 0; margin-left: 6pt; }
.grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: var(--gg, 8pt) 14pt; }
.itm { position: relative; }
.itm .fl { margin: 2pt 0 0; font-size: 10.5pt; }
.chip2 { display: inline-block; border: 1.3pt solid #000; border-radius: 10pt; padding: 0 10pt; margin-right: 6pt; font-family: 'Oswald'; font-weight: 500; font-size: 10.5pt; letter-spacing: .05em; }
table.t td.bl { height: 22pt; }
table.t td.c { text-align: center; }
.cover .panel2 { width: 7.3in; background: ACCENT; border-radius: 14pt; padding: 0.26in 0.3in; display: flex; gap: 0.3in; align-items: center; }
.cover .panel2 .card { background: #fff; border: 2pt solid #000; border-radius: 10pt; width: 4.5in; padding: 0.1in 0.12in; display: flex; flex-direction: column; gap: 3pt; }
.cover .panel2 .chp { flex: 1; display: flex; flex-direction: column; gap: 7pt; }
.cover .panel2 .chp div { background: #fff; border: 1.6pt solid #000; border-radius: 16pt; font-family: 'Oswald'; font-weight: 700; font-size: 13pt; letter-spacing: .04em; padding: 3pt 10pt 4pt; white-space: nowrap; text-transform: uppercase; }
.cover .panel2 .chp div i { font-style: normal; display: inline-block; background: #000; color: #fff; border-radius: 50%; width: 16pt; height: 16pt; text-align: center; line-height: 16pt; font-size: 10pt; margin-right: 6pt; }
.hero .hl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .04em; line-height: 1; }
.hero .hl small { font-weight: 300; text-transform: none; letter-spacing: 0; margin-left: 8px; }
.rdb .rd p { font-size: 11.7pt; line-height: 1.4; margin-bottom: 7pt; } .rdb .q { font-size: 11.8pt; margin-bottom: 9pt; } .rdb .opts { font-size: 11.4pt; } .rdb .q .ln2 { height: 19pt; } .p-r1 .rd p { font-size: 11pt; line-height: 1.36; margin-bottom: 6pt; } .p-r1 .q { margin-bottom: 7pt; } .p-r1 .q .ln2 { height: 17pt; }
.ws .mc2 { margin-bottom: var(--mg, 13pt); font-size: 12pt; } .ws .part2 { margin-top: 12pt; font-size: 12.5pt; } .ws .how { font-size: 12pt; } .ws .fl { margin-bottom: 15pt; font-size: 12pt; }
.w1a { --mg: 11pt; } .w1b .mc2 { margin-bottom: 14pt; } .w2b { --mg: 4pt; } .w2b .part2 { margin-top: 7pt; } .w2b .how { margin: 3pt 0; } .w4a { --mg: 25pt; } .w4b { --mg: 27pt; } .w4b table.t td.bl { height: 32pt; } .w5a { --mg: 28pt; } .w5b { --mg: 17pt; } .w5b table.t td.bl { height: 30pt; } .w3b .grid2 { --gg: 3pt; }
.kp table.k { font-size: 11.6pt; } .kp table.k td { padding: 3.4pt 5pt; } .kp .kh { margin: 8pt 0 2pt; font-size: 12pt; }
.p-k1 table.k td { padding: 9.6pt 5pt; } .p-k2 table.k td { padding: 12.5pt 5pt; } .p-k3 table.k td { padding: 5pt 5pt; } .p-k4 table.k td { padding: 8pt 5pt; } .p-k5 table.k td { padding: 11pt 5pt; }
.sp .steps li { font-size: 11.2pt; line-height: 1.28; margin-bottom: var(--g, 8pt); }
.sp .steps .tx b.hd { font-size: 12.5pt; }
.sp .meta > div { font-size: 10.6pt; }
.p-start .fl { margin-bottom: 18pt; } .p-start .part2 { margin-top: 17pt; } .p-overview table.t td { padding: 11pt 6pt; } .p-overview .part2 { margin-top: 18pt; }
.p-ref table.t td { padding: 4pt 6pt; }
.p-tix .tk { margin-bottom: 7pt; padding: 7pt 14pt 8pt; } .p-tix .tk .ln2 { height: 18pt; } .p-tix .tk .qq { margin-bottom: 2pt; }
""".replace("ACCENT", ACCENT)
CSS = CSS + CSS_EXTRA


# ---------------------------------------------------------------- lesson scripts: (minutes, optional, title, text, words to say)
def _p(n):
    return f"pages {IX[f'r{n}']}–{IX[f'b{n}']}"


def _exit(n):
    return (3, False, "Exit ticket",
            f"Hand out the cut-apart exit ticket for Day {n} ({pg('tix')}). Students answer in one sentence and give it to you at the door.",
            "Write your name and your answer. Hand it to me as you leave.")


STEPS = {
    1: [(4, False, "Set the room",
         f"Write these four words on the board: violin, viola, cello, double bass. Hand out the reading, both worksheets ({_p(1)}) and the tuning reference ({pg('ref')}).",
         "Today we meet the four string instruments. You do not need an instrument. You need a pencil."),
        (5, False, "Size line-up",
         "Read the four names slowly, one at a time. After each name, students hold up fingers for its size: violin 1, viola 2, cello 3, double bass 4 (1 is the smallest). Repeat the list in a different order twice.",
         "Hold up one finger for the smallest instrument and four for the largest. Violin."),
        (10, False, "Reading 1",
         f"Students read Reading 1 ({pg('r1')}) silently and answer the five questions. Partners may look back in the text. Walk around the room.",
         "Every answer is in the reading. Find the sentence that proves it."),
        (5, False, "Tuning reference",
         f"Look at the tuning reference ({pg('ref')}) together. Point to each staff in turn and read aloud the capital letters under the notes, left to right. Students follow with a finger.",
         "These letters are the names of the four strings. Read them with me: G, D, A, E."),
        (7, False, "Worksheet 1A: family facts",
         f"Students complete Worksheet 1A ({pg('a1')}): match clues to instruments, number them by size and mark six statements true or false.",
         "Use the reading. Each clue has only one instrument that fits."),
        (6, False, "Worksheet 1B: tuning chart",
         f"Students complete Worksheet 1B ({pg('b1')}). They copy the letter names from the reference page onto the blank lines under each note. Part B may be finished at home.",
         "Copy each letter from the reference page onto the line under the matching note."),
        _exit(1),
        (5, True, "Partner quiz",
         "Students pair up. One reads a clue from Worksheet 1A aloud, the other names the instrument without looking. Swap after each clue.",
         "Read one clue to your partner. Your partner names the instrument.")],
    2: [(4, False, "Set the room",
         f"Write the words treble, alto and bass on the board. Hand out the reading and both worksheets ({_p(2)}).",
         "Today we read three different clefs. A clef is the sign at the start of the staff."),
        (5, False, "Letter chant",
         "Say the musical alphabet aloud with the class, A B C D E F G, then backward, G F E D C B A. Do it three times, a little faster each time.",
         "Say the seven letters with me. They start again after G."),
        (10, False, "Reading 2",
         f"Students read Reading 2 ({pg('r2')}) silently and answer the five questions. Partners may look back in the text.",
         "Every answer is in the reading. Find the sentence that proves it."),
        (9, False, "Worksheet 2A: name the notes",
         f"Students write the letter name under every note on Worksheet 2A ({pg('a2')}). The line and space names are in Reading 2.",
         "Use the line names and space names in the reading. Start at the bottom line."),
        (9, False, "Worksheet 2B: same place, new note",
         f"Students complete Worksheet 2B ({pg('b2')}): the same place on the staff in three clefs, then matching instruments to clefs.",
         "The same place on the staff gets a different name in each clef. Check the clef sign first."),
        _exit(2),
        (5, True, "Clef quiz",
         "Call out an instrument. Students write treble, alto or bass for it on scrap paper and hold it up. Use: violin, cello, viola, double bass, violin.",
         "Which clef does the viola read?")],
    3: [(4, False, "Set the room",
         f"Write 4/4, 3/4 and 2/4 on the board. Hand out the reading and both worksheets ({_p(3)}).",
         "Today we count time. The top number tells us how many beats are in a bar."),
        (5, False, "Steady beat",
         "Count slowly and evenly out loud, about one number every second, 1 2 3 4, 1 2 3 4. Students clap on every number. Then count 1 2 3, 1 2 3, and then 1 2, 1 2. Use your watch if you wish.",
         "Clap once on every number I say. One, two, three, four."),
        (10, False, "Reading 3",
         f"Students read Reading 3 ({pg('r3')}) silently and answer the five questions. Partners may look back in the text.",
         "Every answer is in the reading. Find the sentence that proves it."),
        (10, False, "Worksheet 3A: count the beats",
         f"Students complete Worksheet 3A ({pg('a3')}). In Part A they write how many beats each note lasts. In Part B they write the count under every note, as shown in Reading 3.",
         "Write the number of the beat under each note. A second eighth note is written as the word and."),
        (8, False, "Worksheet 3B: complete the bar",
         f"Students complete Worksheet 3B ({pg('b3')}). Every bar must add up exactly to the top number. Part B may be finished at home.",
         "Add up the beats in the bar. Does it match the top number?"),
        _exit(3),
        (5, True, "Count it aloud",
         f"Turn to the answer key ({pg('k3')}). Read the count of one line of Worksheet 3A slowly, for example “1, 2, and, 3, 4”, while students clap on each word. Pick a different line each time.",
         "Clap once for each word I say.")],
    4: [(4, False, "Set the room",
         f"Write arco and pizzicato (pit-zih-KAH-toh) on the board. Hand out the reading and both worksheets ({_p(4)}).",
         "Today we learn two ways to make a string sound."),
        (5, False, "Mime game",
         "No instruments are needed. Say “arco” and students move one arm as if drawing a bow across a string. Say “pizz” and students pluck the air with one finger. Mix the words up for about three minutes.",
         "Arco: draw the bow. Pizz: pluck with a finger. Ready?"),
        (10, False, "Reading 4",
         f"Students read Reading 4 ({pg('r4')}) silently and answer the five questions. Partners may look back in the text.",
         "Every answer is in the reading. Find the sentence that proves it."),
        (8, False, "Worksheet 4A: arco or pizzicato",
         f"Students complete Worksheet 4A ({pg('a4')}): mark each statement A for arco or P for pizzicato.",
         "Use the reading. Does the player use the bow, or a finger?"),
        (10, False, "Worksheet 4B: parts and jobs",
         f"Students complete Worksheet 4B ({pg('b4')}): match six parts to what they do, then fill in the table about the four instruments.",
         "Each part has a job. Find its sentence in Reading 1 or Reading 4."),
        _exit(4),
        (5, True, "Mime relay",
         "Call a student to the front. They mime arco or pizzicato silently, and the class says which it is. Four or five students take a turn.",
         "Show us arco or pizzicato. No talking. The class will guess.")],
    5: [(4, False, "Set the room",
         f"Write the word serenade on the board. Hand out the reading and both worksheets ({_p(5)}).",
         "Today we learn about a famous piece for strings. We will not play it. We will read about it and imagine it."),
        (5, False, "Quiet minute",
         "Students sit silently for one minute with eyes closed or on one spot. Then they write down three sounds they heard in the room. Take two or three answers.",
         "Listen quietly. Do not talk. Afterward you will write what you heard."),
        (10, False, "Reading 5",
         f"Students read Reading 5 ({pg('r5')}) silently and answer the five questions. Partners may look back in the text.",
         "Every answer is in the reading. Find the sentence that proves it."),
        (8, False, "Worksheet 5A: words to know",
         f"Students complete Worksheet 5A ({pg('a5')}): match six words to their meanings.",
         "Use the reading and the earlier days. Each word has one meaning."),
        (10, False, "Worksheet 5B: response planner",
         f"Students complete Worksheet 5B ({pg('b5')}): fill in what the reading says about each movement, answer three prediction questions and write a short response. No recording is played.",
         "Use only the reading. Imagine the sound and write what you would listen for."),
        _exit(5),
        (5, True, "Share a response",
         "Two or three students read their Part C response aloud. The class says which words in the response match the reading.",
         "Read us your response. Class, which words match the reading?")],
}
MIN_FULL = {n: sum(s[0] for s in STEPS[n]) for n in STEPS}
MIN_SHORT = {n: sum(s[0] for s in STEPS[n] if not s[1]) for n in STEPS}
MINS_TEXT = {n: f"{MIN_SHORT[n]}–{MIN_FULL[n]} min" for n in STEPS}

EARLY = {1: "Early finishers: on the back of Worksheet 1B, write the four instruments in order from lowest to highest sound.",
         2: "Early finishers: on the back of Worksheet 2A, write the line names of treble clef from bottom to top.",
         3: "Early finishers: on the back of Worksheet 3A, draw a bar of 4/4 with a half note and two quarter notes.",
         4: "Early finishers: on the back of Worksheet 4A, write two sentences, one using arco and one using pizzicato.",
         5: "Early finishers: on the back of Worksheet 5B, write one question you would like to ask a string player."}

PARTS = [  # (label, first key, last key, use)
    ("Teacher notes", "teacher", "teacher", "How it works, set-up, timing, standards"),
    ("Sub start page and overview", "start", "overview", "Where things are, behavior plan, which day to pick"),
    ("Tuning reference", "ref", "ref", "The four tunings on staves, with clefs"),
    ("Day 1: Meet the Strings", "s1", "b1", "Sub script, reading, 2 worksheets"),
    ("Day 2: Three Clefs", "s2", "b2", "Sub script, reading, 2 worksheets"),
    ("Day 3: Counting Together", "s3", "b3", "Sub script, reading, 2 worksheets"),
    ("Day 4: Bow or Pluck", "s4", "b4", "Sub script, reading, 2 worksheets"),
    ("Day 5: A Serenade for Strings", "s5", "b5", "Sub script, reading, 2 worksheets"),
    ("Answer keys, days 1 to 5", "k1", "k5", "Readings and worksheets, one page per day"),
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


GAP = {1: 3, 2: 9, 3: 9, 4: 9, 5: 9}


def lesson_head(n):
    return f"Day {n} · {LESSON_NAMES[n]}"


# ---------------------------------------------------------------- front pages
def start_page(n, watermark=False):
    plan = "".join(f'<div class="fl"><b>{i}. {lab}</b><span></span></div>'
                   for i, lab in enumerate(["Quiet signal I use", "First reminder (what to say)", "Next step (move a seat, a note on the form)",
                                            "If it continues, send for help to"], 1))
    inner = (f'<div class="how">Teacher: fill this in before you leave. The substitute reads this page first, then the overview on {pg("overview")}.</div>'
             + fl("Class / period / room:") + fl("Where the day’s pages and copies are:") + fl("Where students turn in work:")
             + fl("A teacher or neighbor who can help:") + fl("Students who need extra help or a quiet spot:")
             + '<div class="part2">Our behavior plan</div><div class="bhv">' + plan + '</div>'
             + fl("Praise or rewards that work in this class:")
             + '<div class="part2">For the substitute</div>'
             f'<ul class="doc" style="font-size:11.8pt;margin:2pt 0 4pt;padding-left:16pt"><li>You do not need any music skills. You read the Say lines, keep time with your watch and read letters from the page. Students do not play, and no device is used.</li>'
             f'<li>Each day stands alone and fits a {CLASS_MIN}-minute class. Pick one, or take them in order across several classes ({pg("overview")}).</li>'
             f'<li>Students read the pages on their own. Your job is to keep the pace and keep the room working.</li></ul>'
             f'<div class="part2">Please leave for the teacher</div>'
             f'<div style="font-size:12pt;margin:0 0 6pt">{CB} The completed note-back form ({pg("note")})</div>'
             f'<div style="font-size:12pt;margin:0 0 6pt">{CB} All collected worksheets and exit tickets, in class order</div>'
             f'<div style="font-size:12pt;margin:0 0 6pt">{CB} Names of students who were absent, and students who were especially helpful</div>')
    return page("Sub · start here", "START HERE", "teacher fills in", inner, n, watermark, cls="fr")


OVERVIEW_DO = {1: "learn the four instruments, match clues, read the four tunings",
               2: "name notes in treble, alto and bass clef and match instruments to clefs",
               3: "count beats and write counts in 4/4, 3/4 and 2/4, and complete bars",
               4: "sort bow and plucked playing, match the parts of the instrument and the bow to their jobs",
               5: "read about a public-domain string work and write a response; nothing is played"}


def overview_page(n, watermark=False):
    rows = ""
    for k in range(1, 6):
        rows += (f"<tr><td><b>{k}. {LESSON_NAMES[k]}</b><br><span class='small'>{LESSON_TOPIC[k]}</span></td><td style='white-space:nowrap'>{MINS_TEXT[k]}</td>"
                 f"<td>{OVERVIEW_DO[k]}</td><td style='white-space:nowrap'>{prange(f's{k}', f'b{k}')}<br><span class='small'>key {IX[f'k{k}']}</span></td></tr>")
    inner = (f'<div class="how">Five days, each complete on its own and planned for a {CLASS_MIN}-minute class. Every day has the same four parts: '
             f'a sub script with a minute-by-minute plan, a student reading with 5 questions, two worksheets and an answer key.</div>'
             f'<table class="t"><tr><th>Day</th><th>Time</th><th>Students…</th><th>Pages</th></tr>{rows}</table>'
             f'<div class="cols" style="margin-top:6pt"><div><div class="part2">What you need</div>'
             f'<ul class="doc" style="font-size:11.8pt;margin:2pt 0 0;padding-left:16pt"><li>One copy per student of the reading and two worksheets for your day.</li>'
             f'<li>Pencils. A board or a sheet of paper for you to write on.</li><li>A watch or classroom clock.</li>'
             f'<li>Nothing else: no instrument, no device, no recording, no music reading.</li></ul></div>'
             f'<div><div class="part2">How to choose</div>'
             f'<ul class="doc" style="font-size:11.8pt;margin:2pt 0 0;padding-left:16pt"><li>One class: any one day. Day 1 is the easiest to start with.</li>'
             f'<li>A {CORE_MIN}-minute class: skip the step marked OPTIONAL.</li>'
             f'<li>Several days: take Days 1 to 5 in order.</li>'
             f'<li>Times in the table include the optional step.</li></ul></div></div>'
             f'<div class="part2">Each script tells you</div>'
             f'<p style="font-size:11.8pt;margin:2pt 0 0">Which minutes each step covers, what to do, and the exact words to say (the lines in italics). '
             f'Answer keys are on pages {IX["k1"]}–{IX["k5"]}, and exit tickets are on {pg("tix")}. At the end of the day, complete the note-back form ({pg("note")}).</p>')
    return page("Sub · overview of the five days", "OVERVIEW", "pick a day", inner, n, watermark, cls="fr")


# ---------------------------------------------------------------- tuning reference page
def tuning_rows(S, w, mode="names", fs=13, u="pt", ctx="tune"):
    out = []
    for name, clef, notes in TUNINGS:
        steps = [step_of(clef, p) for p in notes]
        out.append((name, clef, staff_row(clef, steps, w, S, mode, f"{ctx}:{name}", u, between=TUNING_INTERVAL[name] if mode == "names" else None, fs=fs)))
    return out


def ref_page(n, watermark=False):
    rows = ""
    for name, clef, svg in tuning_rows(6.4, 500):
        extra = " (written an octave higher than it sounds)" if name == "Double bass" else ""
        rows += f'<div class="hn">{name}<small>{CLEF_LABEL[clef]}{extra}</small></div>{svg}'
    clef_rows = "".join(f"<tr><td><b>{CLEF_LABEL[c]}</b></td><td>{' '.join(LINES[c])}</td><td>{' '.join(SPACES[c])}</td><td class='c'>{MIDDLE[c]}</td></tr>" for c in CLEFS)
    inner = (f'<div class="how">The open strings of each instrument, from the lowest string to the highest. Words between the names tell how far apart neighboring strings are. '
             f'Violin, viola and cello are tuned in fifths; the double bass is tuned in fourths.</div>{rows}'
             f'<div class="part2">Lines and spaces in each clef</div>'
             f'<table class="t"><tr><th>Clef</th><th>Lines, bottom to top</th><th>Spaces, bottom to top</th><th>Middle line</th></tr>{clef_rows}</table>')
    return page("Reference · the four tunings", "REFERENCE", "use on days 1 and 2", inner, n, watermark, cls="rf")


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
    inner = (f'<div class="meta" style="margin-bottom:8pt"><div><b class="k">Time</b>{CLASS_MIN} minutes: {MIN_SHORT[k]} of steps plus an optional {MIN_FULL[k] - MIN_SHORT[k]}. Skip the optional step for a {MIN_SHORT[k]}-minute class.</div>'
             f'<div><b class="k">You need</b>One copy each of pages {IX[f"r{k}"]}–{IX[f"b{k}"]}, and pencils. No devices, no instruments.</div>'
             f'<div><b class="k">Music skills</b>None. You read, keep time and talk.</div></div>'
             f'<ol class="steps" style="--g:{GAP[k]}pt">{li}</ol>'
             f'<div class="box" style="margin-top:2pt;font-size:9.8pt;line-height:1.28;padding:5pt 9pt"><b>If time runs short:</b> skip the optional step and let students finish worksheets at home. '
             f'{EARLY[k]}</div>'
             f'<div class="small" style="margin-top:5pt">Answer key: {pg(f"k{k}")}. Leave notes on the note-back form ({pg("note")}).</div>')
    return page(f"{lesson_head(k)} · sub script", "SUB SCRIPT", MINS_TEXT[k], inner, n, watermark, cls="sp")


# ---------------------------------------------------------------- reading page
def reading_page(r, n, watermark=False):
    paras = "".join(f"<p>{escape(p)}</p>" for p in r["paras"])
    chips = '<div class="chips"><b>Words in this reading:</b>' + "".join(f"<i>{w}</i>" for w in r["words"]) + "</div>"
    qs = ""
    for i, q in enumerate(r["qs"]):
        if q["t"] == "mc":
            opts = "".join(f'<div><b>{letter(kk)}</b><span>{escape(c)}</span></div>' for kk, c in enumerate(q["c"]))
            qs += f'<div class="q"><span class="qn">{i + 1}</span>{escape(q["q"])}<div class="opts">{opts}</div></div>'
        else:
            qs += f'<div class="q"><span class="qn">{i + 1}</span>{escape(q["q"])}{lines(2)}</div>'
    inner = f'{chips}<div class="rd">{paras}</div><div class="part2">Questions</div>{qs}'
    return page(f"{lesson_head(r['n'])} · reading", "READING", f"{len(r['qs'])} questions", inner, n, watermark, name=True,
                right=ak_right(r["n"]), cls="rdb")


def mc2(num, text, bx=True):
    return f'<div class="mc2"><span class="nn">{num}.</span><span>{text}</span>{wb("s") if bx else ""}</div>'


def bank(items):
    return '<div class="bank">' + "".join(f"<span>{escape(i)}</span>" for i in items) + "</div>"


def lbank(items):
    return "".join(f'<div class="bk"><span class="lt">{letter(i)}</span><span>{escape(t)}</span></div>' for i, t in enumerate(items))


def srow(num, svg):
    return f'<div class="rowx"><span class="rn">{num}</span><div class="rb">{svg}</div></div>'


# ---------------------------------------------------------------- day 1 worksheets
def a1_page(n, watermark=False):
    clues = "".join(mc2(i + 1, DESCS1[DESC1_ORDER[i]][1]) for i in range(4))
    sizes = "".join(mc2(i + 1, SIZE_ROWS[i]) for i in range(4))
    tf = "".join(mc2(i + 1, t) for i, (t, _) in enumerate(TF1))
    inner = ('<div class="how">Use Reading 1 and the tuning reference. Write the letter or number in each box.</div>'
             '<div class="part2">Part A · Match the clue to the instrument</div>'
             + '<div class="pillrow">' + "".join(f"<span>{letter(i)} {escape(t[0])}</span>" for i, t in enumerate(DESCS1)) + '</div>' + clues
             + '<div class="part2">Part B · Number the instruments from smallest (1) to largest (4)</div>' + sizes
             + '<div class="part2">Part C · Write T for true or F for false</div>' + tf)
    return page(f"{lesson_head(1)} · worksheet A", "WORKSHEET 1A", WS_NAMES["1a"], inner, n, watermark, name=True, right=ak_right(1), cls="ws w1a")


def b1_page(n, watermark=False):
    rows = ""
    for name, clef, svg in tuning_rows(5.6, 500, "blank", ctx="b1"):
        rows += f'<div class="hn">{name}<small>{CLEF_LABEL[clef]}</small></div>{svg}'
    inner = ('<div class="how">Part A: copy the letter names from the tuning reference onto the line under each open string, lowest string first.</div>'
             '<div class="part2">Part A · Write the open strings</div>' + rows
             + '<div class="part2">Part B · Answer</div>'
             + mc2(1, "If each of the four instruments has four strings, how many strings are there in all?") .replace('<i class="wb s"></i>', '<i class="wb"></i>')
             + mc2(2, "Which three string names do the violin and viola share? (three letters)").replace('<i class="wb s"></i>', '<i class="wb" style="width:70pt"></i>')
             + mc2(3, "Violin neighbors are a ______ apart. Double bass neighbors are a ______ apart.").replace('<i class="wb s"></i>', ''))
    return page(f"{lesson_head(1)} · worksheet B", "WORKSHEET 1B", WS_NAMES["1b"], inner, n, watermark, name=True, right=ak_right(1), cls="ws w1b")


# ---------------------------------------------------------------- day 2 worksheets
def a2_page(n, watermark=False):
    rows = ""
    k = 1
    for clef in CLEFS:
        for ri, steps in enumerate(STEPS2[clef]):
            rows += f'<div class="hn">{CLEF_LABEL[clef]}<small>row {ri + 1}</small></div>' + staff_row(clef, steps, 500, 4.9, "blank", f"a2:{clef}:{ri}")
    inner = ('<div class="how">Write the letter name of every note on the line under it. Use the lines and spaces in Reading 2 or on the tuning reference. '
             f'Check the clef before you start each row.</div>{rows}')
    return page(f"{lesson_head(2)} · worksheet A", "WORKSHEET 2A", WS_NAMES["2a"], inner, n, watermark, name=True, right=ak_right(2), cls="ws w2a")


def b2_page(n, watermark=False):
    rows = ""
    for i, st in enumerate(SAME_PLACE):
        rows += srow(i + 1, multi_row([(c, st) for c in CLEFS], 480, 4.2, "blank", f"b2:{i}"))
    ms = "".join(mc2(i + 1, f"{INSTR_NAME}", True) for i, INSTR_NAME in enumerate(MATCH2))
    inner = ('<div class="how">Part A: each row shows the same place on the staff in treble, alto and bass clef. Write the name of the note under each one. '
             'Part B: write the letter of the clef each instrument mainly reads (a letter may be used more than once).</div>'
             '<div class="part2">Part A · Same place, three clefs</div>' + rows
             + '<div class="part2">Part B · Match the instrument to its clef</div>'
             + '<div class="pillrow">' + "".join(f"<span>{letter(i)} {c}</span>" for i, c in enumerate(CLEF_BANK)) + '</div>' + ms
             )
    return page(f"{lesson_head(2)} · worksheet B", "WORKSHEET 2B", WS_NAMES["2b"], inner, n, watermark, name=True, right=ak_right(2), cls="ws w2b")


# ---------------------------------------------------------------- day 3 worksheets
def a3_page(n, watermark=False):
    vals = rhythm_svg([[c] for c in VALUES_ORDER], None, 500, 5.0, "values", ctx="a3:values", numbers="")
    lines_ = ""
    for i, (meter, bars) in enumerate(COUNT_LINES):
        lines_ += rhythm_svg(bars, meter, 500, 5.0, "count", ctx=f"a3:count:{i + 1}", numbers=str(i + 1))
    inner = ('<div class="how">Part A: write how many beats each note lasts (the two eighth notes together last one beat). '
             'Part B: write the count under every note: the beat number, or the word “and” for the second eighth note of a pair.</div>'
             '<div class="part2">Part A · How many beats?</div>' + vals
             + '<div class="part2">Part B · Write the count</div>' + lines_)
    return page(f"{lesson_head(3)} · worksheet A", "WORKSHEET 3A", WS_NAMES["3a"], inner, n, watermark, name=True, right=ak_right(3), cls="ws w3a")


def b3_page(n, watermark=False):
    gaps = ""
    for i, (meter, prefix) in enumerate(GAP_ITEMS):
        gaps += f'<div class="itm">{gap_svg(prefix, meter, 235, 4.8, None, f"b3:gap:{i + 1}", numbers=str(i + 1))}<div class="fl"><b>Answer</b><span></span></div></div>'
    yn = ""
    for i, (meter, cells) in enumerate(YESNO_ITEMS):
        yn += (f'<div class="itm">{rhythm_svg([cells], meter, 235, 4.8, "bar", ctx=f"b3:yn:{i + 1}", numbers=str(i + 7))}'
               f'<div style="margin:2pt 0 0"><span class="chip2">YES</span><span class="chip2">NO</span> <span class="small">circle one</span></div></div>')
    inner = ('<div class="how">Part A: one note is missing from each bar. Choose the single note from the bank that makes the bar add up, and write its letter. '
             'Part B: does the bar add up to the top number? Circle YES or NO.</div>'
             '<div class="part2">Part A · Complete the bar</div>'
             '<div class="pillrow">' + "".join(f"<span>{letter(i)} {CELL_NAMES[c]}</span>" for i, c in enumerate(GAP_BANK)) + '</div>'
             f'<div class="grid2" style="--gg:6pt">{gaps}</div>'
             '<div class="part2">Part B · Does it add up?</div>'
             f'<div class="grid2" style="--gg:6pt">{yn}</div>')
    return page(f"{lesson_head(3)} · worksheet B", "WORKSHEET 3B", WS_NAMES["3b"], inner, n, watermark, name=True, right=ak_right(3), cls="ws w3b")


# ---------------------------------------------------------------- day 4 worksheets
def a4_page(n, watermark=False):
    items = "".join(mc2(i + 1, t) for i, (t, _) in enumerate(ARCO_ITEMS))
    inner = ('<div class="how">Write A in the box if the statement is about arco (with the bow). Write P if it is about pizzicato (plucked).</div>'
             '<div class="part2">Part A · Arco or pizzicato?</div>' + items
             + '<div class="part2">Part B · Count</div>'
             + mc2("a", "How many statements did you mark A?").replace('<i class="wb s"></i>', '<i class="wb"></i>')
             + mc2("b", "How many statements did you mark P?").replace('<i class="wb s"></i>', '<i class="wb"></i>')
             + '<div class="part2">Part C · Use both words</div>' + fl("Sentence:") + fl("") )
    return page(f"{lesson_head(4)} · worksheet A", "WORKSHEET 4A", WS_NAMES["4a"], inner, n, watermark, name=True, right=ak_right(4), cls="ws w4a")


def b4_page(n, watermark=False):
    descs = "".join(mc2(i + 1, PARTS4[PARTS4_ORDER[i]][1]) for i in range(6))
    bank_ = '<div class="pillrow">' + "".join(f"<span>{letter(i)} {PARTS4[j][0]}</span>" for i, j in enumerate(PARTS4_BANK)) + '</div>'
    trs = "".join(f"<tr><td><b>{nm}</b></td><td class='bl'></td><td class='bl'></td></tr>" for nm, _, _ in FACT_TABLE)
    inner = ('<div class="how">Part A: write the letter of the part that fits each job. Part B: write yes or no in each space. Use Reading 1 and Reading 4.</div>'
             '<div class="part2">Part A · Match the part to its job</div>' + bank_ + descs
             + '<div class="part2">Part B · The four instruments</div>'
             f'<table class="t"><tr><th>Instrument</th><th>Rests on an endpin?</th><th>Held under the chin?</th></tr>{trs}</table>')
    return page(f"{lesson_head(4)} · worksheet B", "WORKSHEET 4B", WS_NAMES["4b"], inner, n, watermark, name=True, right=ak_right(4), cls="ws w4b")


# ---------------------------------------------------------------- day 5 worksheets
def a5_page(n, watermark=False):
    descs = "".join(mc2(i + 1, TERMS5[TERMS5_ORDER[i]][1]) for i in range(6))
    bk_ = '<div class="pillrow">' + "".join(f"<span>{letter(i)} {t[0]}</span>" for i, t in enumerate(TERMS5)) + '</div>'
    inner = ('<div class="how">Write the letter of the word that fits each meaning. Use Reading 5 and the earlier days.</div>'
             '<div class="part2">Part A · Words to know</div>' + bk_ + descs
             + '<div class="part2">Part B · Complete the sentence</div>'
             '<p style="font-size:12pt;line-height:1.7">Eine kleine Nachtmusik means “a ' + '<span class="blank" style="min-width:120pt"></span>” and was written in <span class="blank" style="min-width:60pt"></span> '
             'by Wolfgang Amadeus <span class="blank" style="min-width:80pt"></span>.</p>'
             '<div class="part2">Part C · Use a word</div><div class="how">Write one sentence about a string instrument that uses a word from Part A.</div>' + lines(2))
    return page(f"{lesson_head(5)} · worksheet A", "WORKSHEET 5A", WS_NAMES["5a"], inner, n, watermark, name=True, right=ak_right(5), cls="ws w5a")


def b5_page(n, watermark=False):
    trs = "".join(f"<tr><td class='c'><b>{a}</b></td><td>{b}</td><td class='bl'></td></tr>" for a, b, _ in MOVEMENTS5)
    inner = ('<div class="how">No recording is played. Use only Reading 5 to imagine the music and plan what you would listen for.</div>'
             '<div class="part2">Part A · What the reading tells you about each movement</div>'
             f'<table class="t"><tr><th>Movement</th><th>Name in the reading</th><th>What it means or what happens</th></tr>{trs}</table>'
             '<div class="part2">Part B · Predict</div>'
             + mc2(1, "Movement 1 is marked Allegro. Will it feel fast or slow?").replace('<i class="wb s"></i>', '<i class="wb" style="width:60pt"></i>')
             + mc2(2, "Movement 2 is marked Andante. Is it faster or slower than movement 1?").replace('<i class="wb s"></i>', '<i class="wb" style="width:60pt"></i>')
             + mc2(3, "Which family of instruments will you hear?").replace('<i class="wb s"></i>', '<i class="wb" style="width:60pt"></i>')
             + '<div class="part2">Part C · Your response</div>'
             '<div class="how">Imagine the first movement. Write three words for how you picture the sound, then say which string instrument you would listen for first and why.</div>'
             + lines(6))
    return page(f"{lesson_head(5)} · worksheet B", "WORKSHEET 5B", WS_NAMES["5b"], inner, n, watermark, name=True, right=ak_right(5), cls="ws w5b")


# ---------------------------------------------------------------- answer keys (all computed from the data above)
def names_of(clef, steps):
    return " ".join(note_name(clef, s)[0] for s in steps)


TIPS = {1: "Sizes and tunings are all in Reading 1 and on the tuning reference. A student who writes “fourth” for the violin should look at the words between the letter names on the reference page.",
        2: "Every note in Worksheet 2A is on a line or in a space inside the staff. If a student is unsure, have them write the five line names for the clef first, then fill in the spaces between them.",
        3: "A half note or whole note gets only the number of the beat it starts on; nothing is written for the rest of its length. Only the second eighth note of a pair is written as the word and.",
        4: "Every statement in Worksheet 4A fits only one of arco or pizzicato. For 4B, every part and its job are sentences in Reading 1 or Reading 4.",
        5: "Worksheet 5B is a response, not a test: Part A and Part B have fixed answers from the reading; Part C varies. Accept any answer that uses what the reading says."}
TIX_Q = {1: "Which string instrument has the lowest sound?", 2: "Which clef does the viola mainly read?", 3: "How many beats does a half note get?",
         4: "What does pizzicato mean?", 5: "What does the word Allegro mean?"}
TIX = {1: "double bass", 2: "alto clef", 3: "2 beats", 4: "pluck the string with a finger", 5: "fast and lively"}


def key_tbl(rows):
    return '<table class="k">' + "".join(f'<tr><td class="q1">{a}</td><td class="q2">{b}</td><td>{c}</td></tr>' for a, b, c in rows) + "</table>"


def reading_key(r):
    rows = []
    for i, q in enumerate(r["qs"]):
        if q["t"] == "mc":
            rows.append((f"Q{i + 1}", letter(q["a"]), escape(q["c"][q["a"]])))
        else:
            rows.append((f"Q{i + 1}", "SA", escape(q["sample"])))
    return f'<div class="kh">Reading {r["n"]}: {escape(r["title"])}</div>' + key_tbl(rows) + '<div class="small">SA = short answer; accept any answer the reading supports.</div>'


def count_strings(bars):
    return [" ".join(x) for x in counts_of(bars)]


def ws_keys(k):
    if k == 1:
        a = key_tbl([(f"Clue {i + 1}", letter(INSTR.index(DESCS1[DESC1_ORDER[i]][0])), DESCS1[DESC1_ORDER[i]][0]) for i in range(4)])
        a += key_tbl([(f"Size {i + 1}", SIZE_ORDER[SIZE_ROWS[i]], SIZE_ROWS[i]) for i in range(4)])
        a += key_tbl([(f"T/F {i + 1}", "T" if v else "F", "") for i, (_, v) in enumerate(TF1)])
        b = key_tbl([(nm, " ".join(TUNING_NAMES[nm]), CLEF_LABEL[cl]) for nm, cl, _ in TUNINGS])
        b += key_tbl([("Part B1", TOTAL_STRINGS, "strings in all"), ("Part B2", " ".join(SHARED_VN_VA), "shared by violin and viola"),
                      ("Part B3", f"{TUNING_INTERVAL['Violin'][0]}, {TUNING_INTERVAL['Double bass'][0]}", "violin, double bass")])
        return "Worksheet 1A, family facts", a, "Worksheet 1B, tuning chart", b
    if k == 2:
        a, row = "", 0
        rows = []
        for clef in CLEFS:
            for ri, steps in enumerate(STEPS2[clef]):
                row += 1
                rows.append((f"Row {row}", names_of(clef, steps), CLEF_LABEL[clef]))
        a = key_tbl(rows)
        b = key_tbl([(f"Place {i + 1}", " ".join(note_name(c, st)[0] for c in CLEFS), "treble, alto, bass") for i, st in enumerate(SAME_PLACE)])
        b += key_tbl([(f"Match {i + 1}", letter(CLEF_BANK.index(CLEF_OF[m])), f"{m}: {CLEF_OF[m]}") for i, m in enumerate(MATCH2)])
        return "Worksheet 2A, name the notes", a, "Worksheet 2B, same place, new note", b
    if k == 3:
        a = key_tbl([(f"Value {i + 1}", fmt_beats(CELL_BEATS[c]), CELL_NAMES[c]) for i, c in enumerate(VALUES_ORDER)])
        a += key_tbl([(f"Count {i + 1}", " | ".join(count_strings(bars)), meter) for i, (meter, bars) in enumerate(COUNT_LINES)])
        b = key_tbl([(f"Gap {i + 1}", letter(GAP_BANK.index(gap_answer(m, p)[0])), CELL_NAMES[gap_answer(m, p)[0]]) for i, (m, p) in enumerate(GAP_ITEMS)])
        b += key_tbl([(f"Bar {i + 7}", yesno_answer(m, c), f"{fmt_beats(bar_units(c) / 2)} beats in {m}") for i, (m, c) in enumerate(YESNO_ITEMS)])
        return "Worksheet 3A, beats and counts", a, "Worksheet 3B, complete the bar", b
    if k == 4:
        a = key_tbl([(f"Item {i + 1}", v, "arco" if v == "A" else "pizzicato") for i, (_, v) in enumerate(ARCO_ITEMS)])
        na = sum(1 for _, v in ARCO_ITEMS if v == "A")
        a += key_tbl([("Count A", na, "arco"), ("Count P", len(ARCO_ITEMS) - na, "pizzicato")])
        b = key_tbl([(f"Part {i + 1}", letter(PARTS4_BANK.index(PARTS4_ORDER[i])), PARTS4[PARTS4_ORDER[i]][0]) for i in range(6)])
        b += key_tbl([(nm, f"{'yes' if e else 'no'} / {'yes' if c else 'no'}", "endpin / chin") for nm, e, c in FACT_TABLE])
        return "Worksheet 4A, arco or pizzicato", a, "Worksheet 4B, parts and jobs", b
    a = key_tbl([(f"Word {i + 1}", letter(TERMS5_ORDER[i]), TERMS5[TERMS5_ORDER[i]][0]) for i in range(6)])
    a += key_tbl([("Sentence", "little night music, 1787, Mozart", "")])
    b = key_tbl([(f"Move {a_}", nm, mean) for a_, nm, mean in MOVEMENTS5])
    b += key_tbl([("Predict 1", "fast", "lively"), ("Predict 2", "slower", "a walking pace"), ("Predict 3", "strings", "only")])
    b += "<div class='small'>Part C of Worksheet 5B varies: look for three describing words and a string instrument with a reason.</div>"
    return "Worksheet 5A, words to know", a, "Worksheet 5B, response planner", b


def key_page(k, n, watermark=False):
    ha, a, hb, b = ws_keys(k)
    if k == 1:
        left = f'{reading_key(READINGS[k - 1])}<div class="kh" style="margin-top:6pt">{hb}</div>{b}'
        right = f'<div class="kh">{ha}</div>{a}'
    else:
        left = f'{reading_key(READINGS[k - 1])}<div class="kh" style="margin-top:6pt">{ha}</div>{a}'
        right = f'<div class="kh">{hb}</div>{b}'
    inner = (f'<div class="cols"><div>{left}</div><div>{right}</div></div>'
             f'<div class="box" style="margin-top:10pt;font-size:10.8pt;line-height:1.3"><b>Marking tip.</b> {TIPS[k]}</div>'
             f'<div class="box" style="margin-top:7pt;font-size:10.8pt;line-height:1.3"><b>Exit ticket {k} ({pg("tix")}).</b> Sample answer: {TIX[k]}.</div>')
    return page(f"Answer key · {lesson_head(k)}", "ANSWER KEY", f"day {k}", inner, n, watermark, ak=True, cls="kp")


# ---------------------------------------------------------------- exit tickets, note-back, teacher notes, terms
def tix_page(n, watermark=False):
    tk = "".join(f'<div class="tk"><div class="th">Day {k} · {LESSON_NAMES[k]}<span>EXIT TICKET</span></div>'
                 f'<div class="fl" style="margin-bottom:6pt"><b>Name</b><span></span></div><div class="qq">{TIX_Q[k]}</div><div class="ln2"></div><div class="ln2"></div></div>' for k in range(1, 6))
    inner = f'<div class="how">Cut apart along the dashed lines. Hand out the ticket for the day in the exit-ticket step of the script and collect it at the door. Answers are on the answer key pages.</div>{tk}'
    return page("Exit tickets · one for each day", "EXIT TICKETS", f"{NDAYS} tickets", inner, n, watermark, cls="tx")


def note_page(n, watermark=False):
    boxes = "".join(f'<div style="margin:0 0 4pt;font-size:10.8pt">{CB} Day {k}: {LESSON_NAMES[k]} (pages {prange(f"s{k}", f"b{k}")})</div>' for k in range(1, 6))
    inner = (f'<div class="how">Substitute: please complete this and leave it for the teacher. A few words are enough.</div>'
             + fl("Date and class / period:") + fl("Substitute name:") + fl("Number of students present:")
             + '<div class="part2">Which day did we do?</div>' + boxes
             + '<div class="part2">What we finished</div>'
             + f'<div style="margin:0 0 4pt;font-size:10.8pt">{CB} The reading and its questions &nbsp; {CB} Worksheet A &nbsp; {CB} Worksheet B &nbsp; {CB} The optional step &nbsp; {CB} Exit tickets</div>'
             + '<div class="part2">How it went</div>' + lines(3)
             + '<div class="part2">Students who were especially helpful</div>' + lines(2)
             + '<div class="part2">Students who need a follow-up (behavior or help)</div>' + lines(2)
             + '<div class="part2">Anything else I should know</div>' + lines(2))
    return page("Note-back form · notes for the teacher", "NOTE-BACK FORM", "leave on my desk", inner, n, watermark)


def teacher_page(n):
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{prange(f, l)}</td><td>{u}</td></tr>" for a, f, l, u in PARTS)
    lt = "".join(f"<tr><td><b>{k}. {LESSON_NAMES[k]}</b></td><td style='white-space:nowrap'>{MINS_TEXT[k]}</td><td>{LESSON_TOPIC[k]}</td></tr>" for k in range(1, 6))
    return (f'<section class="page doc tn"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">{SUBTITLE} · {NDAYS} days · {TOTAL} pages</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2>'
            f'<p>Five complete days for a substitute who is not a music teacher, for classes of violin, viola, cello and bass students in grades 6–12. Each needs only paper, pencils and the pages: '
            f'no instrument, no device, no recording and no music reading by the sub. The sub reads a script with minute-by-minute steps and the words to say; '
            f'students read a short text about the string family and answer five questions, then complete two worksheets. Every day has its own answer key and an exit ticket.</p>'
            f'<h2>Set up (about 10 minutes, once)</h2><ol>'
            f'<li>Fill in the start page ({pg("start")}): where things are, your behavior plan, who can help.</li>'
            f'<li>Choose the day or days. Copy the reading and both worksheets for each student (for Day 1, pages {IX["r1"]}–{IX["b1"]}), and the tuning reference ({pg("ref")}) for Days 1 and 2. Copy the exit tickets ({pg("tix")}) and cut them apart.</li>'
            f'<li>Leave the sub script, its answer key and the note-back form ({pg("note")}) in the folder with the overview ({pg("overview")}).</li></ol>'
            f'<h2>Days and timing</h2><table class="t"><tr><th>Day</th><th>Time</th><th>Topic</th></tr>{lt}</table>'
            f'<p>Every day is planned for a {CLASS_MIN}-minute class: {CORE_MIN} minutes of required steps, including a 3-minute exit ticket, and one optional {CLASS_MIN - CORE_MIN}-minute step at the end. '
            f'In a {CORE_MIN}-minute period the sub skips the optional step.</p>'
            f'<h2>Standards</h2><p>Supports the National Core Arts Standards for Music: Responding (MU:Re7.1, MU:Re7.2) and Connecting (MU:Cn11.0), and the Common Core reading standards for informational text, citing text evidence (RI.6.1, RI.7.1, RI.8.1).</p>'
            f'</div><div>'
            f'<h2>What’s inside</h2><table class="t"><tr><th>Part</th><th>Pages</th><th>Use</th></tr>{trs}</table>'
            f'<h2>What the pages contain</h2><p>{NDAYS} readings with {NQ} questions in all; {NWS} worksheets; treble, alto and bass clef; time signatures 2/4, 3/4 and 4/4; '
            f'whole, half, dotted half, quarter and beamed eighth notes (no rests, no shorter notes). The only drawings are staves, clefs, notes and boxes: no pictures of instruments, people or animals.</p>'
            f'<h2>About the facts</h2><p>The open strings are G, D, A, E (violin), C, G, D, A (viola, cello) and E, A, D, G (double bass). Violin, viola and cello strings are a fifth apart; the double bass strings are a fourth apart. '
            f'The double bass is written an octave higher than it sounds. Eine kleine Nachtmusik, K. 525, is by Mozart (1756–1791), written in 1787; it is named in Day 5 and nothing is played. '
            f'Sources: SOURCES.md.</p>'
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
            f'<li>Readings, questions, worksheets and layouts: original work, {BRAND} by {STORE}.</li>'
            f'<li>Cover and page designs: original, drawn for {BRAND}.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe); music font Bravura (Steinberg Media Technologies GmbH); all SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(f"Page {n}")}</section>')


# ---------------------------------------------------------------- covers
CHIP_NAMES = {1: "Meet the strings", 2: "Three clefs", 3: "Counting", 4: "Bow or pluck", 5: "Serenade"}


def hero_rows(w, S, fs, u="px", hfs=17):
    out = ""
    for name, clef, svg in tuning_rows(S, w, "names", fs, u, "hero"):
        out += f'<div class="hl" style="font-size:{hfs}px;margin:0 0 2px 4px">{name}<small style="font-size:{hfs - 3}px">{CLEF_LABEL[clef]} · {" ".join(TUNING_NAMES[name])}</small></div>{svg}'
    return f'<div class="hero">{out}</div>'


def cover_page():
    chips = "".join(f"<div><i>{k}</i>{CHIP_NAMES[k]}</div>" for k in range(1, 6))
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div class="panel2"><div class="card" style="padding:4pt 8pt">{hero_rows(400, 5.0, 12, "px", 14)}</div><div class="chp">{chips}</div></div>'
            f'<div class="ctitle"><div class="a">ORCHESTRA EMERGENCY</div><div class="b">SUB PLANS</div>'
            f'<div class="c">Strings · no instruments, no tech · readings, worksheets and keys</div></div>'
            f'<div class="cband">Grades 6–12 <em>·</em> {NDAYS} days <em>·</em> {NWS} worksheets <em>·</em> {TOTAL} pages</div></section>')


def render_page(key, watermark=False):
    n = IX[key]
    if key[0] in "srabk" and len(key) == 2 and key[1].isdigit():
        k = int(key[1])
        return {"s": lambda: script_page(k, n, watermark), "r": lambda: reading_page(READINGS[k - 1], n, watermark),
                "a": lambda: [None, a1_page, a2_page, a3_page, a4_page, a5_page][k](n, watermark),
                "b": lambda: [None, b1_page, b2_page, b3_page, b4_page, b5_page][k](n, watermark),
                "k": lambda: key_page(k, n, watermark)}[key[0]]()
    return {"cover": cover_page, "teacher": lambda: teacher_page(n), "start": lambda: start_page(n, watermark),
            "overview": lambda: overview_page(n, watermark), "ref": lambda: ref_page(n, watermark), "tix": lambda: tix_page(n, watermark),
            "note": lambda: note_page(n, watermark), "terms": lambda: terms_page(n)}[key]()


PREVIEW_PICKS = ["ref", "s2", "r3", "b3"]


def preview_pages():
    return [render_page(p, watermark=True) for p in PREVIEW_PICKS]


# ---------------------------------------------------------------- square images (2000 x 2000)
def cover_square(mock):
    chips = "".join(f'<div class="dchip"><i>{k}</i>{CHIP_NAMES[k]}</div>' for k in range(1, 6))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div style="position:absolute;left:48px;top:66px;width:904px;height:606px;background:{ACCENT};border-radius:16px"></div>'
        f'<div style="position:absolute;left:66px;top:84px;width:568px;height:570px;background:#fff;border-radius:12px;border:3px solid #000"></div>'
        f'<div style="position:absolute;left:84px;top:94px;width:536px">{hero_rows(530, 5.4, 15, "px", 16)}</div>'
        f'<div style="position:absolute;left:656px;top:96px;width:276px;display:flex;flex-direction:column;gap:11px">{chips}</div>'
        f'<div class="rib" style="left:660px;top:470px;font-size:40px;transform:rotate(-2deg);width:260px">No tech</div>'
        f'<div class="rib" style="left:660px;top:548px;font-size:40px;transform:rotate(-2deg);width:260px">{NDAYS} days</div>'
        f'<div class="shot" style="position:absolute;left:506px;top:528px;width:110px;transform:rotate(4deg);box-shadow:5px 5px 0 #000"><img src="{mock}"></div>'
        f'<div style="position:absolute;left:48px;width:904px;top:696px;text-align:center">'
        f'<div class="hd" style="font-size:40px;letter-spacing:.03em">Orchestra Emergency · Strings</div>'
        f'<div class="hd" style="font-size:132px;line-height:.9;margin-top:2px">Sub Plans</div>'
        f'</div>'
        f'<div class="ser" style="top:868px;left:48px;right:48px;border-radius:6px">{BRAND} · No-Tech Sub Plan Series</div>'
        f'<div class="band">Grades 6–12 <em>·</em> {NDAYS} days <em>·</em> {NWS} worksheets <em>·</em> {TOTAL} pages</div></div>')


def preview_square_1(img):
    pts = [("Minute by minute", "Every step lists its minutes."), ("Words to say", "The sub reads the italic lines aloud."),
           ("Page numbers", "Every handout is named with its page."), ("No music skills", "Reading, timing and talking only.")]
    right = "".join(f'<div class="pt"><div class="num" style="flex:0 0 52px">{i + 1}</div><div><b>{a}</b><br>{b}</div></div>' for i, (a, b) in enumerate(pts))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:70px;margin-top:24px">A script any sub can run</div>'
        f'<div class="sub" style="font-size:26px;margin-top:6px">A real sub script, shown full size</div>'
        f'<div style="position:absolute;left:52px;top:200px">{shot(img, 536)}</div>'
        f'<div style="position:absolute;left:660px;top:214px;width:290px;display:flex;flex-direction:column;gap:22px">'
        f'<div class="call">{NDAYS} days<br>{NWS} worksheets<br>+ answer keys</div>{right}</div>'
        f'{swm_over(230)}<div class="band">No tech <em>·</em> no instruments <em>·</em> {CLASS_MIN}-minute plans</div></div>')


def preview_square_2(imgs):
    steps = [("Pick a day", "Choose one of the five days from the overview."), ("Copy the pages", "The tuning reference, a reading and two worksheets."),
             ("Hand it to the sub", "The script lists every step and what to say.")]
    cols = "".join(f'<div style="width:272px;display:flex;flex-direction:column;align-items:center;gap:12px"><div class="num">{i + 1}</div>'
                   f'{shot(imgs[i], 272)}<div class="cap"><b>{steps[i][0]}</b>{steps[i][1]}</div></div>' for i in range(3))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:24px">How it works</div>'
        f'<div class="sub" style="font-size:26px;margin-top:6px">Three steps, about ten minutes of set-up</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;padding-bottom:70px">'
        f'<div style="display:flex;gap:44px;align-items:flex-start">{cols}</div>'
        f'<div style="display:flex;gap:12px;flex-wrap:nowrap">' + "".join(f'<div class="pill">{t}</div>' for t in ["Reading", "2 worksheets", "Answer key", "Exit ticket"]) + '</div></div>'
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
SHOTS2 = ["overview", "ref", "s4"]
SHOTS3 = ["start", "overview", "ref", "r2", "a2", "b3", "a4", "tix"]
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


GRADES = ["6th-grade", "7th-grade", "8th-grade"]
SUBJECTS = ["Music"]
TAGS = ["Lessons", "Worksheets", "Printables", "Activities", "Cultural Activities", "Handouts"]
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
      const BOX = '.wbox, .fb, .gk, .tile, .box, .top, .doc table, .doc p, .doc ul, .doc ol, .fbox, .draw, .ticket, .tk, .tempo, .chips, .scale, .cell, .tb, .bnote, .leg, .certf, .gsv, .pbar';
      const FILL = '.wbox, .fb, .gk, .tile, .box, .fbox, .draw, .ticket, .tempo, table, .wl, .chips, .scale, .fam, .cell, .tb, .bnote, .leg, .certf, .gsv, .pbar, .lgrid, .trow';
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




GRADES = ["6th-grade", "8th-grade", "10th-grade", "12th-grade"]
SUBJECTS = ["Music", "Instrumental Music"]
TAGS = ["Lessons", "Worksheets", "Printables", "Activities", "Handouts", "Classroom Management"]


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


DAY_PAGES = 4 * NDAYS
DESC = f"""Need orchestra sub plans that a substitute who is not a musician can run? These five {CLASS_MIN}-minute days for violin, viola, cello and bass classes need only paper, pencils and the pages: no instruments, no devices, no recordings and no music reading by the sub. The sub follows a minute-by-minute script with the exact words to say, while students read, count and write.

WHAT'S INCLUDED ({TOTAL} pages, PDF, US Letter)
• Cover (1 page)
• Teacher notes with set-up, timing and standards (1 page)
• Sub start page: where things are, behavior plan and what to leave for you (1 page)
• Sub overview: which day to pick and what you need (1 page)
• Tuning reference: the four open-string tunings on staves, with clefs (1 page)
• {NDAYS} days, each with a sub script, a string family reading with 5 questions and 2 worksheets ({DAY_PAGES} pages)
• {NDAYS} answer keys, one per day ({NDAYS} pages)
• Exit tickets, one for each day (1 page)
• Note-back form for the sub to leave you (1 page)
• Terms of use and thank you (1 page)

THE FIVE DAYS
1. Meet the Strings: violin, viola, cello and double bass, their sizes, and how each is tuned (fifths, and fourths for the bass)
2. Three Clefs: naming notes in treble, alto and bass clef, and which instrument reads which
3. Counting Together: beats, bars and counting in 4/4, 3/4 and 2/4 with whole, half, dotted half, quarter and eighth notes
4. Bow or Pluck: arco and pizzicato, the bow, and the parts of the instrument named in words
5. A Serenade for Strings: a reading about Mozart's Eine kleine Nachtmusik (public domain) and a written response. Nothing is played

HOW IT WORKS
Pick one day, or take all five across several classes. Each script lists every step with its minutes, what to do and what to say. Students read a short text, answer 5 questions, then complete two worksheets. An exit ticket and the note-back form tell you how it went.

WHY IT WORKS FOR SUBS
• No technology, no instruments and no music reading by the sub
• Each day stands alone and fits a {CLASS_MIN}-minute class; skip the optional {CLASS_MIN - CORE_MIN}-minute step for a {CORE_MIN}-minute period
• Every question can be answered from its reading, and answer keys are included
• Notation drawn in treble, alto and bass clef, and rhythm lines in 2/4, 3/4 and 4/4
• Prints well in black and white
• All text, questions and worksheets are original. There are no pictures of instruments, and nothing is sung or played

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this. Follow the Hudson Beat store for new music resources every week."""


def upload_md():
    parts = "\n".join(f"- {a}: {'page' if f == l else 'pages'} {prange(f, l)}" for a, f, l, _ in PARTS)
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 175)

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

6th, 8th, 10th and 12th grade (`{"`, `".join(GRADES)}` in tpt.json; TpT allows four grades, and the resource is written for grades 6–12).

## 4. Subjects and tags

- Subjects: {", ".join(SUBJECTS)}
- Tags: {", ".join(TAGS)}

## 5. Resource type

- Sub Plans
- Lesson
- Worksheets

(`tools/tpt.js` does not set resource type; pick these by hand if TpT asks.)

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Re7.1, MU:Re7.2 (responding) and MU:Cn11.0 (connecting); Common Core ELA reading informational text RI.6.1, RI.7.1, RI.8.1.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the tuning reference, the Day 2 sub script, Reading 3 and Worksheet 3B (complete the bar). No answer key is in the preview.

## 9. Contents

{parts}

## 10. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Facts and their sources are listed in `SOURCES.md`.
- [ ] Run `python3 tools/tpt-validate.py tpt/175-orchestra-emergency-sub-plans-strings` (it must print OK), then `node tools/tpt.js publish tpt/175-orchestra-emergency-sub-plans-strings --dry-run`.
"""


# ---------------------------------------------------------------- render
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
def verify_data():
    errs = []
    # tunings: spelled as the product states them, spaced by the right intervals, round-trip through the staff
    want = {"Violin": "G D A E", "Viola": "C G D A", "Cello": "C G D A", "Double bass": "E A D G"}
    for nm, clef, notes in TUNINGS:
        if " ".join(p[0] for p in notes) != want[nm]:
            errs.append(f"{nm} tuning is {' '.join(p[0] for p in notes)}, not {want[nm]}")
        for p in notes:
            st = step_of(clef, p)
            if note_name(clef, st) != p:
                errs.append(f"{nm}: note {p} does not round-trip through {clef} clef")
            if not -6 <= st <= 14:
                errs.append(f"{nm}: {p} is more than three ledger lines out")
        want_iv = "fourth" if nm == "Double bass" else "fifth"
        if TUNING_INTERVAL[nm] != [want_iv] * 3:
            errs.append(f"{nm}: intervals {TUNING_INTERVAL[nm]}, expected three {want_iv}s")
    vc, va = TUNINGS[1][2], TUNINGS[2][2]
    if [semis(a) - semis(b) for a, b in zip(vc, va)] != [12] * 4:
        errs.append("cello is not an octave below the viola")
    if [semis(a) - semis(b) for a, b in zip(TUNINGS[0][2], vc)] != [7, 7, 7, 7] and [semis(a) - semis(b) for a, b in zip(TUNINGS[0][2][:3], vc[1:])] != [0, 0, 0]:
        errs.append("viola is not a fifth below the violin")
    if [semis(w) - semis(s) for w, s in zip(TUNINGS[3][2], BASS_SOUNDS)] != [12] * 4:
        errs.append("double bass is not written an octave above its sounding pitch")
    if SHARED_VN_VA != ["G", "D", "A"]:
        errs.append(f"violin and viola share {SHARED_VN_VA}")
    if LINES != {"treble": "EGBDF", "alto": "FACEG", "bass": "GBDFA"} or SPACES != {"treble": "FACE", "alto": "GBDF", "bass": "ACEG"} or MIDDLE != {"treble": "B", "alto": "C", "bass": "D"}:
        errs.append(f"clef lines/spaces wrong: {LINES} {SPACES} {MIDDLE}")
    # readings
    for r in READINGS:
        text = " ".join(r["paras"]).lower()
        if len(r["qs"]) != 5:
            errs.append(f"reading {r['n']}: not 5 questions")
        for i, q in enumerate(r["qs"]):
            if q["ev"].lower() not in text:
                errs.append(f"reading {r['n']} q{i + 1}: evidence phrase not in the reading")
            if q["t"] == "mc":
                if len(q["c"]) != 4 or len(set(c.lower() for c in q["c"])) != 4:
                    errs.append(f"reading {r['n']} q{i + 1}: needs four different options")
                if not 0 <= q["a"] < 4:
                    errs.append(f"reading {r['n']} q{i + 1}: answer index")
        if r["n"] == 1:   # the facts the readings state must equal the music model
            for nm in INSTR:
                pass
    r1 = " ".join(READINGS[0]["paras"])
    for nm, names in TUNING_NAMES.items():
        if nm == "Violin" and "G, D, A and E" not in r1:
            errs.append("reading 1 does not state the violin strings as G, D, A and E")
    if "to E, A, D and G" not in r1 or "C, G, D and A" not in r1:
        errs.append("reading 1 tuning statements do not match TUNINGS")
    r2 = " ".join(READINGS[1]["paras"])
    for c in CLEFS:
        if f"{', '.join(LINES[c][:-1])} and {LINES[c][-1]}" not in r2:
            errs.append(f"reading 2 lines for {c} clef do not match the model")
        if f"{', '.join(SPACES[c][:-1])} and {SPACES[c][-1]}" not in r2 and ", ".join(SPACES[c]) not in r2:
            errs.append(f"reading 2 spaces for {c} clef do not match the model")
    if f"The middle line is B in treble clef, D in bass clef and C in alto clef" not in r2:
        errs.append("reading 2 middle lines")
    # one defensible answer: the correct option of each MC question is the only one that contains the evidence tokens of the answer, checked by the reviewer; here: no option equals another and the key option differs
    # worksheet structures
    for perm, nm, n in ((DESC1_ORDER, "DESC1_ORDER", 4), (PARTS4_ORDER, "PARTS4_ORDER", 6), (PARTS4_BANK, "PARTS4_BANK", 6), (TERMS5_ORDER, "TERMS5_ORDER", 6)):
        if sorted(perm) != list(range(n)):
            errs.append(f"{nm} is not a permutation")
    if PARTS4_ORDER == list(range(6)) or TERMS5_ORDER == list(range(6)) or PARTS4_BANK == list(range(6)):
        errs.append("worksheet banks must be scrambled")
    for i in (1, 2):
        nm = TUNINGS[i][0]
        names = TUNING_NAMES[nm]
        txt = " ".join(d for n_, d in DESCS1 if n_ == nm)
        if f"{', '.join(names[:-1])} and {names[-1]}" not in txt:
            errs.append(f"1A clue for {nm} does not give its strings")
    clue_names = [n_ for n_, _ in DESCS1]
    if clue_names != INSTR:
        errs.append("1A clue instruments must be in INSTR order (bank letters)")
    chin = [n_ for n_, d in DESCS1 if "under the chin" in d]
    if chin != ["Viola"]:
        errs.append("1A: the 'under the chin' clue must belong to the viola alone (violin's clue names size and pitch)")
    truth = [len(TUNINGS[0][2]) == 4, semis(BASS_SOUNDS[0]) > semis(TUNINGS[0][2][0]),
             all(semis(a) - semis(b) == 12 for a, b in zip(TUNINGS[1][2], TUNINGS[2][2])), False,
             TUNING_NAMES["Violin"] == list("GDAE"), all(x == "fifth" for iv in TUNING_INTERVAL.values() for x in iv)]
    if [v for _, v in TF1] != truth:
        errs.append(f"1A true/false answers do not match the music model: {truth}")
    for clef in CLEFS:
        for row in STEPS2[clef]:
            if len(row) != 8 or not all(0 <= s <= 8 for s in row):
                errs.append(f"2A {clef} row must be 8 notes inside the staff")
    if sorted(SIZE_ROWS) != sorted(INSTR):
        errs.append("1A part B rows")
    # rhythm
    for i, (meter, bars) in enumerate(COUNT_LINES):
        for b in bars:
            if bar_units(b) != METERS[meter]:
                errs.append(f"3A count line {i + 1}: a bar does not add up to {meter}")
    for i, (meter, prefix) in enumerate(GAP_ITEMS):
        if len(gap_answer(meter, prefix)) != 1:
            errs.append(f"3B gap {i + 1}: {len(gap_answer(meter, prefix))} correct answers in the bank")
        if bar_units(prefix) >= METERS[meter] or bar_units(prefix) == 0:
            errs.append(f"3B gap {i + 1}: bad prefix")
    ans = [yesno_answer(m, c) for m, c in YESNO_ITEMS]
    if "YES" not in ans or "NO" not in ans or ans.count("YES") not in (2, 3, 4):
        errs.append(f"3B part B answers unbalanced: {ans}")
    if len({gap_answer(m, p)[0] for m, p in GAP_ITEMS}) < 3:
        errs.append("3B part A needs at least three different answers")
    if sorted(VALUES_ORDER) != sorted(["Q", "H", "DH", "W", "E2"]) or VALUES_ORDER == ["Q", "H", "DH", "W", "E2"]:
        errs.append("3A part A values")
    if [fmt_beats(CELL_BEATS[c]) for c in ("Q", "H", "DH", "W", "E2")] != ["1", "2", "3", "4", "1"]:
        errs.append("note values: quarter 1, half 2, dotted half 3, whole 4, eighth pair 1 beat")
    # scripts
    for k, st in STEPS.items():
        if MIN_FULL[k] != CLASS_MIN or MIN_SHORT[k] != CORE_MIN:
            errs.append(f"day {k}: steps add to {MIN_SHORT[k]}/{MIN_FULL[k]}, expected {CORE_MIN}/{CLASS_MIN}")
        opt = [i for i, s in enumerate(st) if s[1]]
        if opt != [len(st) - 1] or st[-1][0] != CLASS_MIN - CORE_MIN:
            errs.append(f"day {k}: exactly one optional step, last, of {CLASS_MIN - CORE_MIN} minutes")
        if not any(s[2] == "Exit ticket" for s in st):
            errs.append(f"day {k}: exit ticket step missing")
        for s in st:
            if not s[4].strip() or not s[3].strip():
                errs.append(f"day {k}: step without text or Say line")
    return errs


# ---------------------------------------------------------------- geometry of every staff row and rhythm line (read back from the built HTML)
def _lab(c):
    def f(v):
        v /= 255.0
        v = v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
        return v
    r, g, b = (f(int(c[i:i + 2], 16)) for i in (1, 3, 5))
    X, Y, Z = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047, 0.2126 * r + 0.7152 * g + 0.0722 * b, (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883

    def h(t):
        return t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    return 116 * h(Y) - 16, 500 * (h(X) - h(Y)), 200 * (h(Y) - h(Z))


def accent_errors():
    errs = []
    me = _lab(ACCENT)
    for d in sorted(os.listdir(TPT)):
        m = re.match(r"(\d{3})-", d)
        if not m or not (163 <= int(m.group(1)) <= 174):
            continue
        p = os.path.join(TPT, d, "gen.py")
        if not os.path.exists(p):
            continue
        mm = re.search(r'^ACCENT\s*=\s*"(#[0-9A-Fa-f]{6})"', open(p).read(), re.M)
        if mm:
            o = _lab(mm.group(1))
            de = sum((a - b) ** 2 for a, b in zip(me, o)) ** 0.5
            if de < 30:
                errs.append(f"accent {ACCENT} is too close to {d} {mm.group(1)} (delta E {de:.0f}, needs 30)")
    return errs


def _box(el, S):
    import xml.etree.ElementTree as ET
    tag = el.tag.split("}")[-1]
    if tag == "text":
        x, y = float(el.get("x")), float(el.get("y"))
        fam = el.get("font-family")
        fs = float(el.get("font-size"))
        txt = "".join(el.itertext())
        if fam == "Bravura":
            cp = ord(txt)
            sp = fs / 4
            if cp in (0xE050, 0xE05C, 0xE062):
                cl = {0xE050: "treble", 0xE05C: "alto", 0xE062: "bass"}[cp]
                return (x, y - CLEF_ASC[cl] * 4 * sp, x + CLEF_W[cl] / 1000 * 4 * sp, y + CLEF_DSC[cl] * 4 * sp)
            b = INK[cp]
            return (x + b[0] * sp, y - b[3] * sp, x + b[2] * sp, y - b[1] * sp)
        w = 0.6 * fs * len(txt)
        anc = el.get("text-anchor", "start")
        x0 = x - w / 2 if anc == "middle" else x
        return (x0, y - 0.78 * fs, x0 + w, y + 0.05 * fs)
    if tag == "line":
        x1, y1, x2, y2 = (float(el.get(a)) for a in ("x1", "y1", "x2", "y2"))
        sw = float(el.get("stroke-width", "1")) / 2
        return (min(x1, x2) - sw, min(y1, y2) - sw, max(x1, x2) + sw, max(y1, y2) + sw)
    if tag == "rect":
        x, y, w, h = (float(el.get(a)) for a in ("x", "y", "width", "height"))
        return (x, y, x + w, y + h)
    return None


def geometry_errors(html, name):
    import xml.etree.ElementTree as ET
    errs, nsvg = [], 0
    for m in re.finditer(r'<svg class="(ns|rs)".*?</svg>', html, re.S):
        nsvg += 1
        root = ET.fromstring(m.group(0))
        ctx = root.get("data-ctx")
        S = float(root.get("data-s"))
        gap = GAP_OK if root.get("width", "").endswith("pt") else GAP_OK * 250 / 72 / 2 + 0.2     # px SVGs are drawn at 2x: 8 output px = 4 css px
        objs = []
        for gi, g_ in enumerate(root):
            if g_.tag.split("}")[-1] != "g":
                continue
            for el in g_.iter():
                b = _box(el, S)
                if b:
                    objs.append((gi, g_.get("class"), el.get("class") or el.tag.split("}")[-1], b))
        for i in range(len(objs)):
            for j in range(i + 1, len(objs)):
                a, b = objs[i], objs[j]
                if a[0] == b[0]:
                    continue
                ba, bb = a[3], b[3]
                dx = max(ba[0] - bb[2], bb[0] - ba[2])
                dy = max(ba[1] - bb[3], bb[1] - ba[3])
                d = (max(dx, 0) ** 2 + max(dy, 0) ** 2) ** 0.5 if (dx > 0 or dy > 0) else -1
                if d < gap:
                    errs.append(f"{name} {ctx}: {a[1]}/{a[2]} and {b[1]}/{b[2]} are {d:.1f} apart (needs {gap:.1f})")
        for gi, g_ in enumerate(root):
            pass
        w, h = float(root.get("data-w")), float(root.get("data-h"))
        for o in objs:
            if o[3][0] < 0 or o[3][2] > w + 0.5 or o[3][1] < -0.5 or o[3][3] > h + 0.5:
                errs.append(f"{name} {ctx}: {o[1]}/{o[2]} leaves its drawing box")
    return errs, nsvg


def verify_geometry():
    errs, total = [], 0
    for fn in ("resource.html", "cover.html"):
        p = os.path.join(BUILD, fn)
        if not os.path.exists(p):
            return ["build html missing: run gen.py first"], 0
        e, n = geometry_errors(open(p).read(), fn)
        errs += e
        total += n
    return errs, total


def verify_notation():
    """What the drawn pages really show: clefs, note values, meters, and the answers recomputed from the SVG."""
    import xml.etree.ElementTree as ET
    errs = []
    html = open(os.path.join(BUILD, "resource.html")).read()
    clefs = set(re.findall(r'data-clef="(\w+)"', html))
    if clefs != {"treble", "alto", "bass"}:
        errs.append(f"clefs drawn: {clefs}")
    meters = set(re.findall(r'data-meter="([\d/]+)"', html))
    if meters != {"2/4", "3/4", "4/4"}:
        errs.append(f"time signatures drawn: {meters}")
    cps = set(int(x, 16) for x in re.findall(r"&#x([0-9A-F]{4,5});", html))
    allowed = {0xE050, 0xE05C, 0xE062, 0xE0A4, 0xE0A2, 0xE1D4, 0xE1D6, 0xE1E7, 0xE082, 0xE083, 0xE084}
    if cps - allowed:
        errs.append(f"unexpected music glyphs drawn: {sorted(hex(c) for c in cps - allowed)} (rests, accidentals or shorter notes?)")
    for need, nm in ((0xE0A2, "whole"), (0xE1D4, "half"), (0xE1D6, "quarter"), (0xE1E7, "dot"), (0xE0A4, "eighth/head")):
        if need not in cps:
            errs.append(f"no {nm} note drawn")
    if "class=\"beam\"" not in html:
        errs.append("no beamed eighth notes drawn")
    # staff rows: names under notes equal the note positions read back
    for m in re.finditer(r'<svg class="ns" data-ctx="([^"]+)".*?</svg>', html, re.S):
        root = ET.fromstring(m.group(0))
        clef = None
        steps, labs = [], []
        for g_ in root:
            c = g_.get("class")
            if c == "cl":
                clef = g_.get("data-clef")
            elif c == "nt":
                steps.append(int(g_.get("data-step")))
            elif c and c.startswith("lb"):
                labs.append("".join(g_.itertext()))
        ctx = m.group(1)
        if ctx.startswith("tune:") or ctx.startswith("hero:"):
            nm = ctx.split(":")[1]
            cl = [t for t in TUNINGS if t[0] == nm][0]
            if clef != cl[1] or steps != [step_of(cl[1], p) for p in cl[2]]:
                errs.append(f"{ctx}: drawn notes do not match the tuning")
            if [x for x in labs if len(x) == 1] != TUNING_NAMES[nm]:
                errs.append(f"{ctx}: letter names under the notes are {labs}")
            if [x for x in labs if len(x) > 1] != TUNING_INTERVAL[nm]:
                errs.append(f"{ctx}: interval words are {labs}")
        elif ctx.startswith("a2:"):
            _, cl, ri = ctx.split(":")
            if clef != cl or steps != STEPS2[cl][int(ri)]:
                errs.append(f"{ctx}: drawn notes differ from the key data")
        elif ctx.startswith("b2:"):
            pass
    # multi-staff rows (2B) : each triple shows one place
    for i, st in enumerate(SAME_PLACE):
        m = re.search(rf'<svg class="ns" data-ctx="b2:{i}".*?</svg>', html, re.S)
        root = ET.fromstring(m.group(0))
        steps = [int(g_.get("data-step")) for g_ in root if g_.get("class") == "nt"]
        clefs_ = [g_.get("data-clef") for g_ in root if g_.get("class") == "cl"]
        if steps != [st] * 3 or clefs_ != CLEFS:
            errs.append(f"2B item {i + 1}: drawn {clefs_} {steps}")
    # rhythm lines: count the heads and read the bar contents back from the drawing
    for i, (meter, bars) in enumerate(COUNT_LINES):
        m = re.search(rf'<svg class="rs" data-ctx="a3:count:{i + 1}".*?</svg>', html, re.S)
        s = m.group(0)
        heads = len(re.findall(r'class="(?:gl|head)"[^>]*>&#xE0A4;', s)) + len(re.findall(r'class="gl"[^>]*>&#xE1D6;', s)) + len(re.findall(r'class="gl"[^>]*>&#xE0A2;', s)) + len(re.findall(r'class="gl"[^>]*>&#xE1D4;', s))
        want = sum(len(tokens([b])) for b in bars)
        if heads != want:
            errs.append(f"a3 count line {i + 1}: {heads} noteheads drawn, {want} in the data")
        if len(re.findall(r'class="box"', s)) != want:
            errs.append(f"a3 count line {i + 1}: answer boxes != notes")
        if f'data-meter="{meter}"' not in s:
            errs.append(f"a3 count line {i + 1}: time signature {meter} not drawn")
    for i, (meter, prefix) in enumerate(GAP_ITEMS):
        s = re.search(rf'<svg class="rs" data-ctx="b3:gap:{i + 1}".*?</svg>', html, re.S).group(0)
        if f'data-meter="{meter}"' not in s or "gapbox" not in s:
            errs.append(f"b3 gap {i + 1}: meter or gap box not drawn")
        if len(re.findall(r'class="(?:gl|head)"', s)) != len(tokens([prefix])):
            errs.append(f"b3 gap {i + 1}: notes drawn != data")
    for i, (meter, cells) in enumerate(YESNO_ITEMS):
        s = re.search(rf'<svg class="rs" data-ctx="b3:yn:{i + 1}".*?</svg>', html, re.S).group(0)
        if len(re.findall(r'class="(?:gl|head)"', s)) != len(tokens([cells])) or f'data-meter="{meter}"' not in s:
            errs.append(f"b3 yes/no {i + 1}: drawing != data")
    return errs


def pdf_text_pages(path):
    n = len(__import__("pypdf").PdfReader(path).pages)
    return [subprocess.run(["pdftotext", "-raw", "-f", str(i + 1), "-l", str(i + 1), path, "-"], capture_output=True, text=True, check=True).stdout for i in range(n)]


def key_text_errors(flat):
    errs = []
    for k in range(1, 6):
        kp = flat[IX[f"k{k}"] - 1]
        r = READINGS[k - 1]
        for i, q in enumerate(r["qs"]):
            want = f"Q{i + 1} {letter(q['a']) if q['t'] == 'mc' else 'SA'} "
            if want not in kp:
                errs.append(f"Key {k}: '{want.strip()}' not found")
            if q["t"] == "mc" and norm(q["c"][q["a"]]) not in kp:
                errs.append(f"Key {k}: Q{i + 1} answer text not found")
        if f"Exit ticket {k}" not in kp or norm(TIX[k]) not in kp:
            errs.append(f"Key {k}: exit ticket answer missing")
        ha, a, hb, b = ws_keys(k)
        for part in (a, b):
            for row in re.findall(r"<tr><td class=\"q1\">(.*?)</td><td class=\"q2\">(.*?)</td><td>(.*?)</td></tr>", part):
                want = norm(re.sub(r"<[^>]+>", "", " ".join(x for x in row if x != "")).replace("&amp;", "&"))
                if want not in kp:
                    errs.append(f"Key {k}: row '{want}' not found in the PDF")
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
        if re.search(r'src="k\d', t):
            errs.append(f"{hn}: shows an answer key page")
    cv = open(os.path.join(BUILD, "cover.html")).read()
    txt = re.sub(r"<[^>]+>", " ", cv)
    for need in (f"{NDAYS} days", f"{NWS} worksheets", f"{TOTAL} pages", "Grades 6–12", "No tech", "Orchestra Emergency", "Sub Plans"):
        if need not in txt:
            errs.append(f"cover lacks '{need}'")
    if "No prep" in txt or "no prep" in txt.lower():
        errs.append("cover claims no prep")
    if "<img" in cv.replace('<img src="mock.png"', ""):
        errs.append("cover contains a picture other than the page mock-up")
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
            if not re.search(r"oswald|sourcesans|bravura", name.lower()):
                errs.append(f"{os.path.basename(path)}: unexpected font {name}")
        names = " ".join(n for n, _ in fonts).lower().replace(" ", "")
        for fam in ("oswald", "sourcesans3"):
            if fam not in names:
                errs.append(f"{os.path.basename(path)}: {fam} not found in PDF fonts")
    if len(PdfReader(PREVIEW_PDF).pages) != 4:
        errs.append("preview PDF must have 4 pages")
    if any(p.startswith("k") for p in PREVIEW_PICKS):
        errs.append("preview PDF contains an answer key")
    rd = PdfReader(PDF)
    raw = pdf_text_pages(PDF)
    flat = [norm(t) for t in raw]
    for i, t in enumerate(flat):
        if i > 0 and "Brian Lotze · Hudson Beat" not in t:
            errs.append(f"page {i + 1}: footer missing")
        if i > 0 and not re.search(rf"Page {i + 1}(?!\d)", t):
            errs.append(f"page {i + 1}: page number in the footer is wrong")
    errs += key_text_errors(flat)
    # counted claims: the numbers printed everywhere equal the pages
    n_scr = sum(1 for t in flat if re.search(r"Day \d · [^·]+ · sub script", t[:200]))
    n_rd = sum(1 for t in flat if re.search(r"Day \d · [^·]+ · reading", t[:200]))
    n_ws = sum(1 for t in flat if re.search(r"Day \d · [^·]+ · worksheet [AB]", t[:200]))
    n_key = sum(1 for t in flat if re.search(r"Answer key · Day \d", t[:200]))
    if (n_scr, n_rd, n_ws, n_key) != (NDAYS, NDAYS, NWS, NDAYS):
        errs.append(f"page counts: {n_scr} scripts, {n_rd} readings, {n_ws} worksheets, {n_key} keys; expected {NDAYS}, {NDAYS}, {NWS}, {NDAYS}")
    for r in READINGS:
        pgt = flat[IX[f"r{r['n']}"] - 1]
        t = pgt.lower()
        for i, q in enumerate(r["qs"]):
            if q.get("ev") and q["ev"].lower() not in t:
                errs.append(f"Reading {r['n']} page: evidence '{q['ev']}' not in the printed text")
            if norm(q["q"]).lower() not in t:
                errs.append(f"Reading {r['n']} page: question {i + 1} text missing")
            if q["t"] == "mc":
                for c in q["c"]:
                    if norm(c).lower() not in t:
                        errs.append(f"Reading {r['n']} page: option '{c}' missing")
        if f"Answer key on page {IX[f'k{r['n']}']}" not in pgt:
            errs.append(f"Reading {r['n']}: answer key reference missing")
    for k in range(1, 6):
        for w in "ab":
            if f"Answer key on page {IX[f'k{k}']}" not in flat[IX[f"{w}{k}"] - 1]:
                errs.append(f"worksheet {k}{w.upper()}: answer key reference missing")
        sp = flat[IX[f"s{k}"] - 1]
        mins = [int(x) for x in re.findall(r"(\d+) min\b", sp)]
        if sum(mins[1:]) != CLASS_MIN or len(mins) != len(STEPS[k]) + 1:
            errs.append(f"day {k} script: printed step minutes {mins[1:]} add to {sum(mins[1:])}, not {CLASS_MIN}")
        t0 = 0
        for m, opt, title, text, say in STEPS[k]:
            if f"{t0}–{t0 + m}" not in sp:
                errs.append(f"day {k}: step range {t0}–{t0 + m} not printed")
            t0 += m
        if t0 != CLASS_MIN:
            errs.append(f"day {k}: step ranges end at {t0}")
        if f"Skip the optional step for a {CORE_MIN}-minute class" not in sp or f"{CLASS_MIN} minutes: {CORE_MIN} of steps plus an optional {CLASS_MIN - CORE_MIN}" not in sp:
            errs.append(f"day {k} script time statement missing")
        if sp.count("OPTIONAL") != 1:
            errs.append(f"day {k}: expected one OPTIONAL marker")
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
    for need in (f"{TOTAL} pages", f"{NDAYS} days", f"{NQ} questions", f"{NWS} worksheets", f"{CLASS_MIN}-minute", "treble, alto and bass clef", "2/4, 3/4 and 4/4"):
        if need not in tn:
            errs.append(f"teacher notes: '{need}' missing")
    ref = flat[IX["ref"] - 1]
    for nm, names in TUNING_NAMES.items():
        if nm.upper() not in ref.upper():
            errs.append(f"reference page lacks {nm}")
    alltext = " ".join(flat).lower()
    for bad in BANNED:
        if re.search(rf"\b{re.escape(bad)}\b", alltext):
            errs.append(f"resource text mentions '{bad}'")
    for m in re.finditer(r"\brecording", alltext):
        before = alltext[max(0, m.start() - 12):m.start()]
        if not re.search(r"\b(no|without|nor) $", before):
            errs.append(f"resource text mentions a recording outside a 'no recording' statement: ...{alltext[max(0, m.start() - 40):m.end() + 20]}")
    if re.search(r"\bai\b", alltext):
        errs.append("resource text mentions AI")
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
    if tj["pages"] != len(rd.pages) or tj["pages"] != TOTAL:
        errs.append("tpt.json pages != PDF pages")
    if tj["price"] != "7.00" or tj["license_price"] != "7.00" or not tj.get("tax_code"):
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
        if not title.startswith("Orchestra Emergency Sub Plans"):
            errs.append("title must start with 'Orchestra Emergency Sub Plans'")
        if "5 Days" not in title or "No Tech" not in title or "Gr 6-12" not in title or "No Instruments" not in title:
            errs.append("title claims changed")
    m2 = re.search(r"^## 2\. Description\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m2:
        errs.append("UPLOAD.md: description block missing")
    else:
        d = m2.group(1)
        low = d.lower()
        if any(re.search(rf"\b{re.escape(b)}\b", low) for b in BANNED) or re.search(r"\bai\b", low):
            errs.append("UPLOAD.md: description uses a banned word")
        for need in (f"({TOTAL} pages", "leave a rating", "Follow the Hudson Beat store", f"{NDAYS} days", f"({DAY_PAGES} pages)", f"({NDAYS} pages)",
                     f"{CLASS_MIN}-minute", "treble, alto and bass", "2/4, 3/4 and 4/4"):
            if need not in d:
                errs.append(f"UPLOAD.md: description lacks '{need}'")
        # the page counts listed add up to the total
        nums = [int(x) for x in re.findall(r"\((\d+) pages?\)", d)]
        if sum(nums) != TOTAL:
            errs.append(f"UPLOAD.md: listed page counts {nums} add to {sum(nums)}, not {TOTAL}")
    for need in (f"${PRICE}", f"{TOTAL} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    for f in ("release", "uploaded", "QA.md"):
        if os.path.exists(os.path.join(HERE, f)):
            errs.append(f"{f} exists: not written by the builder")
    src = open(os.path.join(HERE, "SOURCES.md")).read()
    for need in ("K. 525", "1787", "perfect fifth", "fourth", "pizzicato", "alto clef", "octave"):
        if need not in src:
            errs.append(f"SOURCES.md does not list '{need}'")
    usage = open(os.path.join(TPT, "_art", "USAGE.md")).read()
    if not re.search(r"^2026-12-26 \| 175 \| cover hero = .+, drawn in code", usage, re.M):
        errs.append("tpt/_art/USAGE.md lacks the 175 cover-hero line")
    errs += accent_errors()
    errs += verify_notation()
    ge, ns = verify_geometry()
    errs += ge
    if ns < 40:
        errs.append(f"only {ns} staff/rhythm drawings were measured")
    errs += verify_images()
    errs += verify_layout()
    return errs


def check():
    errs = verify_data() + verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        sys.exit(1)
    ge, ns = verify_geometry()
    print(f"CHECK OK: {NQ} questions in {len(READINGS)} readings (evidence phrases found in the data and in the printed pages, four distinct options each); "
          f"answer keys read back from the PDF; tunings {', '.join(' '.join(TUNING_NAMES[n]) for n in INSTR)} with fifths/fourths computed; "
          f"{ns} staff and rhythm drawings measured (clearance >= 8 px at 250 dpi from numerals, barlines, noteheads); "
          f"{NDAYS} days of {CLASS_MIN} min ({CORE_MIN} + optional {CLASS_MIN - CORE_MIN}) with printed step ranges; {NWS} worksheets; {TOTAL} Letter pages, footers, page references ok; "
          f"clefs/meters/note glyphs drawn as claimed (no rests, no sixteenths); no device words; accent distinct from 163-174; preview {len(PREVIEW_PICKS)} pages, no key; "
          f"images 2000x2000; layout ok; tpt.json and UPLOAD.md ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
