#!/usr/bin/env python3
"""Middle School Music Sub Plans, Grades 6-8, Set 2 (TpT 184): build the resource and verify it.

    python3 gen.py            build everything (PDFs, PNGs, UPLOAD.md, SOURCES.md, tpt.json) into this folder
    python3 gen.py --lowres   same, but square images at scale 1 (self-check only; --check rejects them)
    python3 gen.py --check    verify readings against their answer keys, counts, pacing, page references, fonts, images and files

Five stand-alone 45-minute days for a substitute with no music background (40 minutes without the optional last step):
instrument families, tempo and dynamics, form and road maps, music careers and a listening log. Every day has a sub script in plain
words (timed steps and words to say), a student reading with 5 questions, two worksheets and an answer key; one page of exit
tickets closes the set. Front pages: where things are, behavior plan, a sub-friendly overview. A note-back form for the sub.
No instruments, devices, recordings or music reading are needed; the sub reads aloud, watches the clock and calls out words.
Instrument families are shown by names and plain geometric symbols only; no instrument is drawn. The listening log uses what the
class says, claps and hears (a printed chant read aloud); no recording is used or claimed.

Every question's evidence phrase must occur in its reading (checked in the data and again in the PDF text), every answer key is
computed from the same data and read back from the PDF, drawn counts equal the numbers printed in the text, road-map answers come
from a small interpreter that is checked against hand-written orders, and page references are computed from the page plan.
All text is original. Facts are listed with their sources in SOURCES.md. Rendering uses Playwright + Chromium through
../tools/render.js, fonts from ../fonts. Built from the structure of tpt/143, tpt/157 and tpt/175.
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

SLUG = "middle-school-music-sub-plans-grades-6-8-set-2"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
SOURCES = os.path.join(HERE, "SOURCES.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#A6C614"         # chartreuse-lime: none of the covers 143-183 is this yellow-green (grass 4E8A0B, olive 66741A, leaf 2A8530 are darker greens)
TITLE = "Middle School Music Sub Plans"
PREP_MIN = 10   # the one prep-time figure: copying and filling in the pages listed in the teacher notes
PREP_TEXT = f"about {PREP_MIN} minutes"
PREP_CLAIM = f"{PREP_MIN}-Min Set-Up" if PREP_MIN else "No" + " Prep"   # every "prep" claim in titles, chips and copy comes from here
SUBTITLE = f"Set 2 · {PREP_CLAIM}, No Tech · Grades 6–8"
LISTING_TITLE = f"Middle School Music Sub Plans Grades 6-8 Set 2 | 5 Days | {PREP_CLAIM}, No Tech"
PRICE = "8.00"
LOW_RES = "--lowres" in sys.argv

BANNED = ("christmas", "xmas", "santa", "hanukkah", "chanukah", "kwanzaa", "halloween", "thanksgiving", "easter",
          "youtube", "spotify", "checked by hand", "handmade", "classroom-tested", "hand-checked", "artificial intelligence",
          "chatgpt", "claude", "qr code", "website", "video")


def letter(i):
    return "ABCDEFGHIJKLMNOP"[i]


# ---------------------------------------------------------------- page plan
LESSON_NAMES = {1: "Instrument Families", 2: "Tempo and Dynamics", 3: "Form and Road Maps", 4: "Music Careers", 5: "Listening Log"}
LESSON_TOPIC = {1: "Strings, woodwinds, brass and percussion", 2: "Italian words for speed and loudness", 3: "Phrases, repeats and the road map of a piece",
                4: "Eight jobs behind the music", 5: "Describing what you hear, with evidence"}
WS_NAMES = {"1a": "Sort the instruments", "1b": "How the sound is made", "2a": "Tempo words and BPM", "2b": "Dynamics and the marking strip",
            "3a": "Phrases and plans", "3b": "Road map puzzles", "4a": "Job match", "4b": "A piano tuner's day",
            "5a": "Describe or judge", "5b": "Three-round log"}
READ_NAMES = {1: "The Four Families of the Orchestra", 2: "Tempo and Dynamics", 3: "How a Piece Is Put Together", 4: "Eight Jobs in Music",
              5: "How to Keep a Listening Log"}

PLAN = ["cover", "teacher", "start", "overview"]
for _n in range(1, 6):
    PLAN += [f"s{_n}", f"r{_n}", f"a{_n}", f"b{_n}"]
PLAN += [f"k{_n}" for _n in range(1, 6)] + ["tix", "note", "terms"]
IX = {k: i + 1 for i, k in enumerate(PLAN)}
KEY_OF = {v: k for k, v in IX.items()}
TOTAL = len(PLAN)

PAGE_NAMES = {"start": "Start here", "overview": "Overview", "note": "Note-back form", "tix": "Exit tickets"}
for _n in range(1, 6):
    PAGE_NAMES.update({f"s{_n}": f"Sub script {_n}", f"r{_n}": f"Reading {_n}", f"a{_n}": f"Worksheet {_n}A",
                       f"b{_n}": f"Worksheet {_n}B", f"k{_n}": f"Answer key {_n}"})


def pg(k):
    return f"page {IX[k]}"


def prange(a, b):
    return str(IX[a]) if a == b else f"{IX[a]}–{IX[b]}"


# ---------------------------------------------------------------- day 1 data: instrument families
FAMILIES = ["Strings", "Woodwinds", "Brass", "Percussion"]
FAM_SYM = {"Strings": "circle", "Woodwinds": "square", "Brass": "diamond", "Percussion": "hexagon"}
FAM_MEMBERS = {"Strings": ["violin", "viola", "cello", "double bass"], "Woodwinds": ["flute", "oboe", "clarinet", "bassoon"],
               "Brass": ["trumpet", "trombone", "French horn", "tuba"], "Percussion": ["timpani", "snare drum", "xylophone", "triangle"]}
FAM_OF = {m: f for f, ms in FAM_MEMBERS.items() for m in ms}
W1A_ORDER = ["trombone", "violin", "oboe", "timpani", "cello", "tuba", "flute", "snare drum", "viola", "French horn", "clarinet", "xylophone",
             "double bass", "trumpet", "bassoon", "triangle"]
FAM_BANK = ["Brass", "Percussion", "Strings", "Woodwinds"]          # bank slot k (A..D)
FAM_LETTER = {f: letter(i) for i, f in enumerate(FAM_BANK)}
ODD_ROWS = [(["violin", "cello", "trumpet", "viola"], "trumpet"), (["flute", "oboe", "tuba", "clarinet"], "tuba"),
            (["trombone", "bassoon", "French horn", "trumpet"], "bassoon"), (["timpani", "violin", "snare drum", "xylophone"], "violin")]
HOW_SOUND = [("Players buzz their lips inside a cup-shaped mouthpiece.", "Brass"),
             ("Players strike, shake or scrape the instrument.", "Percussion"),
             ("Players draw a bow across vibrating strings or pluck them.", "Strings"),
             ("Players blow air across an edge or against a reed.", "Woodwinds")]
ROSTER = {"Strings": [("violin", 14), ("viola", 6), ("cello", 5), ("double bass", 2)],
          "Woodwinds": [("flute", 3), ("oboe", 2), ("clarinet", 3), ("bassoon", 2)],
          "Brass": [("trumpet", 3), ("trombone", 3), ("French horn", 4), ("tuba", 1)],
          "Percussion": [("timpani", 1), ("snare drum", 1), ("xylophone", 1), ("triangle", 1)]}
ROSTER_TOT = {f: sum(n for _, n in r) for f, r in ROSTER.items()}
ROSTER_ALL = sum(ROSTER_TOT.values())
ROSTER_BIG = max(ROSTER_TOT, key=ROSTER_TOT.get)
STRING_LOW = ["violin", "viola", "cello", "double bass"]          # highest to lowest
STRING_SHOW = ["cello", "violin", "double bass", "viola"]          # worksheet order

# ---------------------------------------------------------------- day 2 data: tempo and dynamics
TEMPO = [("largo", "very slow and broad"), ("adagio", "slow"), ("andante", "a walking pace"), ("moderato", "a moderate speed"),
         ("allegro", "fast and lively"), ("presto", "very fast")]            # slowest to fastest
T2A_ORDER = [3, 0, 5, 1, 4, 2]          # worksheet 2A part A prints the meaning of TEMPO[T2A_ORDER[k]] as bank slot k (A..F)
T2A_SHOW = [4, 1, 5, 0, 3, 2]           # part A terms in this order
T2B_SHOW = ["allegro", "largo", "andante", "presto", "adagio", "moderato"]      # part B: write 1-6 (slowest = 1)
DYN = [("pp", "pianissimo", "very soft"), ("p", "piano", "soft"), ("mp", "mezzo piano", "medium soft"), ("mf", "mezzo forte", "medium loud"),
       ("f", "forte", "loud"), ("ff", "fortissimo", "very loud")]          # softest to loudest
D2B_SHOW = [3, 0, 5, 2, 4, 1]           # worksheet 2B part A prints these dynamics as numbered rows
D2B_ORDER = [4, 1, 3, 5, 0, 2]          # bank slot k (A..F) holds the meaning of DYN[D2B_ORDER[k]]
CHANGE = [("gradually faster", "accelerando"), ("gradually slower", "ritardando"), ("gradually louder", "crescendo"), ("gradually softer", "decrescendo")]
CHANGE_BANK = ["decrescendo", "accelerando", "crescendo", "ritardando"]
# marking strip: six bars; tempo words above, dynamics below
STRIP = {"tempo": [(1, "Moderato"), (5, "ritardando")], "dyn": [(1, "p"), (4, "f"), (6, "pp")], "cresc": (2, 3)}
BPM_PROBS = [("A piece moves at 60 BPM. How many seconds long is one beat?", 1, "60 ÷ 60 = 1 second"),
             ("A piece moves at 120 BPM. How many beats are there in 10 seconds?", 20, "2 beats a second × 10 = 20"),
             ("A piece moves at 90 BPM. How many beats are there in 30 seconds?", 45, "half a minute = half of 90 = 45"),
             ("A piece has 48 beats and moves at 96 BPM. How many seconds does it last?", 30, "96 beats = 60 seconds, so 48 beats = 30 seconds")]

# ---------------------------------------------------------------- day 3 data: form and road maps
FORM_TERMS = [("phrase", "a musical sentence with a place to pause"), ("call and response", "one player or group makes a short call and another answers it"),
              ("theme and variations", "a main tune played again and again with something changed each time"),
              ("measure", "one group of beats between two bar lines"), ("repeat sign", "a double bar line with two dots")]
FORM3A_ORDER = [3, 0, 4, 2, 1]          # bank slot k (A..E) holds the description of FORM_TERMS[FORM3A_ORDER[k]]
FORM_MATH = [("A song has 4 phrases, and every phrase is 4 measures long. How many measures is the song?", 16, "4 × 4 = 16"),
             ("A theme is 8 measures long and is followed by 3 variations of 8 measures each. How many measures is the whole piece?", 32, "8 + 3 × 8 = 32"),
             ("A call is 2 measures and its response is 2 measures. The pair is played 3 times in a row. How many measures is that?", 12, "(2 + 2) × 3 = 12")]
PIECES = [  # road-map puzzles
    {"name": "Piece I", "bars": 8, "start": [], "end": [4], "volta": {}, "fine": None, "dc": None, "hand": [1, 2, 3, 4, 1, 2, 3, 4, 5, 6, 7, 8]},
    {"name": "Piece II", "bars": 8, "start": [1], "end": [7], "volta": {7: 1, 8: 2}, "fine": None, "dc": None, "hand": [1, 2, 3, 4, 5, 6, 7, 1, 2, 3, 4, 5, 6, 8]},
    {"name": "Piece III", "bars": 6, "start": [], "end": [], "volta": {}, "fine": 3, "dc": 6, "hand": [1, 2, 3, 4, 5, 6, 1, 2, 3]},
    {"name": "Piece IV", "bars": 6, "start": [3], "end": [5], "volta": {}, "fine": None, "dc": None, "hand": [1, 2, 3, 4, 5, 3, 4, 5, 6]},
]


def play_order(p):
    """Walk a road map: repeat signs, first and second endings, D.C. al Fine."""
    i, out, taken, dc = 1, [], set(), False
    while i <= p["bars"]:
        if p["volta"].get(i) == 1 and i in taken:
            i += 1
            continue
        out.append(i)
        if dc and p["fine"] == i:
            break
        if i in p["end"] and i not in taken:
            taken.add(i)
            i = max([s for s in p["start"] if s <= i], default=1)
            continue
        if p["dc"] == i and not dc:
            dc = True
            i = 1
            continue
        i += 1
    return out


for _p in PIECES:
    _p["order"] = play_order(_p)

# ---------------------------------------------------------------- day 4 data: music jobs
JOBS = [  # job, what the person does (each phrase is printed word for word in Reading 4)
    ("arranger", "rewrites existing music for different instruments, voices or ensembles"),
    ("piano tuner", "adjusts the strings of a piano so every note is in tune"),
    ("music critic", "writes reviews of concerts and recordings"),
    ("session musician", "is hired to play on someone else's recordings or shows"),
    ("music copyist", "prepares clear printed parts for each player from a score"),
    ("arts administrator", "manages the budget, staff and plans of a music organization"),
    ("instrument repair technician", "fixes and adjusts band instruments such as trumpets and clarinets"),
    ("booking agent", "arranges performances for musicians and handles the details of each contract"),
]
JOB_ORDER = [4, 6, 1, 7, 0, 2, 5, 3]       # worksheet 4A prints the description of JOBS[JOB_ORDER[k]] as bank slot k (A..H)
JOB_ANS = {JOBS[JOB_ORDER[k]][0]: letter(k) for k in range(8)}
CALLS = [("The school piano sounds out of tune.", "piano tuner"), ("A clarinet's keys stick when you press them.", "instrument repair technician"),
         ("A song needs to be rewritten for three flutes.", "arranger"), ("A band wants someone to handle the contracts for its shows.", "booking agent"),
         ("A newspaper wants a review of Friday's concert.", "music critic")]
CALL_BANK = ["booking agent", "piano tuner", "music critic", "arranger", "instrument repair technician"]
# piano tuner's day (minutes after midnight): start, then (label, minutes) blocks
TUNER_START = 8 * 60 + 30
TUNER = [("Visit 1: school gym piano", 90, "tune"), ("Drive", 30, "drive"), ("Visit 2: church hall piano", 60, "tune"), ("Lunch", 45, "lunch"),
         ("Drive", 15, "drive"), ("Visit 3: concert hall piano", 120, "tune"), ("Drive", 30, "drive"), ("Visit 4: music studio piano", 75, "tune")]


def hhmm(t):
    h, m = divmod(t, 60)
    return f"{(h - 1) % 12 + 1}:{m:02d}"


def tuner_times():
    t, out = TUNER_START, []
    for lab, mins, kind in TUNER:
        out.append((lab, t, t + mins, mins, kind))
        t += mins
    return out


TT = tuner_times()
TUNE_MIN = sum(m for _, _, _, m, k in TT if k == "tune")
DRIVE_MIN = sum(m for _, _, _, m, k in TT if k == "drive")
DAY_END = TT[-1][2]
DAY_LEN = DAY_END - TUNER_START

# ---------------------------------------------------------------- day 5 data: listening log
CHANT = ["Pencils tap and the clock ticks on,", "Feet shuffle, shuffle, shuffle along,", "Hush in the hallway, hush, hush, hush,",
         "Here comes a whisper, a rumble, a rush,", "Slow down, slow down, take your time,", "Speed up, speed up, make it chime,",
         "Soft as a feather, loud as a drum,", "Listen, listen, here we come!"]
CHANT_WORDS = sum(len(x.split()) for x in CHANT)
STATE5 = [("The tapping gets faster and faster.", "D"), ("That was the best part of the whole class.", "J"),
          ("Four students clap at the same time.", "D"), ("The chant is boring.", "J"),
          ("The last word is much louder than the first.", "D"), ("My favorite sound was the bell.", "J"),
          ("The reading slows down at the end.", "D"), ("It was too loud and I hated it.", "J"),
          ("A whistle is higher than a hum.", "D"), ("Everyone should like this part.", "J")]
SAMPLE5 = [(1, "slow", "soft", 42), (2, "medium", "medium", 26), (3, "fast", "loud", 14)]
S5_FASTEST = [r[0] for r in SAMPLE5 if r[1] == "fast"][0]
S5_SOFTEST = [r[0] for r in SAMPLE5 if r[2] == "soft"][0]
S5_DIFF = SAMPLE5[0][3] - SAMPLE5[2][3]
S5_SUM = sum(r[3] for r in SAMPLE5)

# ---------------------------------------------------------------- readings
READINGS = [
    {"n": 1, "title": READ_NAMES[1], "words": ["strings", "woodwinds", "brass", "percussion"],
     "paras": ["A full symphony orchestra has dozens of players, but they are not all different. Musicians sort the instruments into four families, "
               "according to how each instrument makes its sound: strings, woodwinds, brass and percussion. This reading sorts only the instruments of the standard orchestra that are named in it.",
               "The string family makes sound with vibrating strings. The violin, viola, cello and double bass are played by drawing a bow across the strings, "
               "and players can also pluck them with their fingers. The violin is the smallest of the four, and the double bass is the largest and lowest. "
               "In order from highest to lowest, the four are the violin, viola, cello and double bass.",
               "The woodwind family makes sound with moving air. A flute player blows air across an edge of the mouth hole. "
               "The oboe, clarinet and bassoon each use a reed, a thin piece of cane that vibrates when the player blows. "
               "The name comes from earlier times, when most of these instruments were made of wood; today a flute is usually made of metal.",
               "The brass family makes sound when the player buzzes their lips inside a cup-shaped mouthpiece. The trumpet, trombone, French horn and tuba are brass instruments. "
               "A trombone changes pitch with a sliding tube, while the trumpet, horn and tuba use valves. The tuba is the largest and lowest of the four.",
               "The percussion family makes sound when the player strikes, shakes or scrapes the instrument. Some percussion instruments, such as the timpani and the xylophone, "
               "play definite pitches. Others, such as the snare drum and the triangle, do not."],
     "qs": [
         {"t": "mc", "q": "Which string instrument is the largest and lowest?", "c": ["Violin", "Viola", "Cello", "Double bass"], "a": 3, "ev": "the double bass is the largest and lowest"},
         {"t": "mc", "q": "What does a brass player do to make a sound?", "c": ["Blows across an edge", "Buzzes their lips in a cup-shaped mouthpiece", "Draws a bow across strings", "Strikes a skin"], "a": 1, "ev": "buzzes their lips inside a cup-shaped mouthpiece"},
         {"t": "mc", "q": "Which woodwind in this reading does not use a reed?", "c": ["Flute", "Oboe", "Clarinet", "Bassoon"], "a": 0, "ev": "the oboe, clarinet and bassoon each use a reed"},
         {"t": "sa", "q": "Name two percussion instruments from the reading that do not play definite pitches.", "sample": "Snare drum and triangle.", "ev": "the snare drum and the triangle"},
         {"t": "sa", "q": "How does a trombone change pitch, and how do the trumpet, horn and tuba do it?", "sample": "The trombone uses a sliding tube; the others use valves.", "ev": "a trombone changes pitch with a sliding tube"},
     ]},
    {"n": 2, "title": READ_NAMES[2], "words": ["tempo", "dynamics", "allegro", "forte"],
     "paras": ["Composers use words and symbols to tell players how to perform a piece. Many of the words are Italian, a habit that began with Italian composers "
               "several hundred years ago, and musicians in every country still use them.",
               "Tempo is the speed of the beat. It is measured in beats per minute, or BPM. A beat is the steady pulse you feel in music, like a heartbeat or a walking step. "
               "At 60 BPM there is one beat every second, and at 120 BPM there are two beats every second.",
               "Six common tempo words, from slowest to fastest, are largo (very slow and broad), adagio (slow), andante (a walking pace), moderato (a moderate speed), "
               "allegro (fast and lively) and presto (very fast). Accelerando means gradually faster, and ritardando means gradually slower.",
               "Dynamics tell how loud or soft to play. Piano, written p, means soft, and forte, written f, means loud. Adding mezzo, which means medium, gives mezzo piano (mp) and mezzo forte (mf). "
               "Doubling a letter makes the sound more extreme: pianissimo (pp) is very soft and fortissimo (ff) is very loud. "
               "From softest to loudest, the six main dynamics are pp, p, mp, mf, f and ff.",
               "A crescendo, drawn as a wedge that opens to the right, means gradually getting louder. A decrescendo, drawn as a wedge that closes toward the right, means gradually getting softer."],
     "qs": [
         {"t": "mc", "q": "How many beats are there every second at 120 BPM?", "c": ["1", "2", "4", "12"], "a": 1, "ev": "at 120 bpm there are two beats every second"},
         {"t": "mc", "q": "Which tempo word means a walking pace?", "c": ["Largo", "Andante", "Allegro", "Presto"], "a": 1, "ev": "andante (a walking pace)"},
         {"t": "mc", "q": "Which dynamic is louder than mezzo forte (mf)?", "c": ["Pianissimo", "Piano", "Mezzo piano", "Forte"], "a": 3, "ev": "from softest to loudest"},
         {"t": "sa", "q": "What does a crescendo mean, and which way does its wedge open?", "sample": "Gradually getting louder; the wedge opens to the right.", "ev": "gradually getting louder"},
         {"t": "sa", "q": "Put these in order from slowest to fastest: allegro, largo, andante.", "sample": "Largo, andante, allegro.", "ev": "from slowest to fastest"},
     ]},
    {"n": 3, "title": READ_NAMES[3], "words": ["phrase", "measure", "repeat sign", "Fine"],
     "paras": ["Form is the plan of a piece of music: how its parts are arranged in time. A measure, or bar, is one group of beats between two bar lines. "
               "A phrase is a musical sentence, a stretch of music with a place to pause, and it is often four measures long.",
               "Some pieces use call and response. One player or group makes a short call, and another answers it. Call and response is found in music traditions around the world. "
               "Other pieces use theme and variations. The theme, a main tune, is played first. Then it is played again and again, changing something each time, such as the speed, the loudness or the instruments.",
               "Printed music has signs that work like a road map. A repeat sign is a double bar line with two dots. Dots on the right of the double bar mark the start of a repeated part, and dots on the left mark its end. "
               "When you reach the end sign, go back to the start sign. If there is no start sign, go back to the very beginning of the piece, then play on past the end sign the second time.",
               "Sometimes a repeated part ends differently the second time. Then two brackets are shown, called the first and second endings. Play the first ending the first time through. "
               "On the repeat, skip the first ending and play the second ending instead.",
               "D.C. al Fine comes from Italian and means to go back to the beginning (da capo) and play until the word Fine, which means the end."],
     "qs": [
         {"t": "mc", "q": "What is a phrase?", "c": ["One bar line", "A musical sentence with a place to pause", "The speed of the beat", "A very loud sign"], "a": 1, "ev": "a musical sentence"},
         {"t": "mc", "q": "What happens in theme and variations?", "c": ["Nothing is ever repeated", "Players answer each other", "The main tune returns with something changed each time", "The piece gets shorter"], "a": 2, "ev": "changing something each time"},
         {"t": "mc", "q": "You reach an end sign and the piece has no start sign. Where do you go?", "c": ["The very beginning of the piece", "The last measure", "The first ending", "Nowhere; you stop"], "a": 0, "ev": "go back to the very beginning of the piece"},
         {"t": "sa", "q": "In call and response, what does the second player or group do?", "sample": "Answers the call.", "ev": "another answers it"},
         {"t": "sa", "q": "On the repeat, which ending do you skip?", "sample": "The first ending.", "ev": "skip the first ending"},
     ]},
    {"n": 4, "title": READ_NAMES[4], "words": ["arranger", "piano tuner", "score", "contract"],
     "paras": ["Many people work in music without ever being on a stage. Here are eight jobs behind the music.",
               "An arranger rewrites existing music for different instruments, voices or ensembles. A piano tuner adjusts the strings of a piano so every note is in tune. "
               "A piano has more than two hundred strings, so tuning one takes careful listening and time.",
               "A music critic writes reviews of concerts and recordings. A session musician is hired to play on someone else's recordings or shows. "
               "A music copyist prepares clear printed parts for each player from a score, which is the written music for the whole ensemble.",
               "An arts administrator manages the budget, staff and plans of a music organization. An instrument repair technician fixes and adjusts band instruments such as trumpets and clarinets. "
               "A booking agent arranges performances for musicians and handles the details of each contract, the written agreement about the job.",
               "Most of these jobs ask for skills beyond playing, such as careful listening, math, writing, patience and teamwork. "
               "Many people combine jobs: a clarinet player might play in a band, repair instruments on weekends and teach lessons."],
     "qs": [
         {"t": "mc", "q": "Who adjusts the strings of a piano so every note is in tune?", "c": ["An arranger", "A music critic", "A piano tuner", "A booking agent"], "a": 2, "ev": "adjusts the strings of a piano so every note is in tune"},
         {"t": "mc", "q": "Which worker rewrites existing music for different instruments or voices?", "c": ["Arranger", "Music copyist", "Arts administrator", "Session musician"], "a": 0, "ev": "rewrites existing music for different instruments, voices or ensembles"},
         {"t": "mc", "q": "What does a booking agent do?", "c": ["Writes reviews", "Arranges performances and handles contracts", "Fixes trumpets", "Prepares printed parts"], "a": 1, "ev": "arranges performances for musicians and handles the details"},
         {"t": "sa", "q": "Name two skills besides playing that music jobs often ask for.", "sample": "Any two of careful listening, math, writing, patience and teamwork.", "ev": "careful listening, math, writing, patience and teamwork"},
         {"t": "sa", "q": "Which job prepares printed parts, and what are the parts made from?", "sample": "A music copyist; the parts are made from a score.", "ev": "from a score"},
     ]},
    {"n": 5, "title": READ_NAMES[5], "words": ["listening log", "describe", "judgment", "evidence"],
     "paras": ["Hearing happens by itself, but listening is a skill you can practice. One way to practice is a listening log, a table in which you record what you heard, round by round.",
               "A good log describes. A description tells something you can point to in the sound, such as its tempo (how fast the beat is), its dynamics (how loud or soft it is) or how many people are sounding at once. "
               "A judgment tells only what you think or feel about the sound, such as good, boring or pretty. A judgment can be honest, but a log needs descriptions first.",
               "Every description needs evidence, the detail that proves it. If you write that the chant sped up, the evidence is a word or line where you noticed it, or a time you measured with the clock.",
               "A log works with any sound the class can make or hear: a chant read aloud, a clapped pattern or a song the class sings. Listen in rounds. Give each round its own row in the log, "
               "and keep the question the same each time: how fast, how loud, and what changed? Then compare the rounds. Comparing is how small differences become easy to notice."],
     "qs": [
         {"t": "mc", "q": "What is a listening log?", "c": ["A table that records what you heard", "A very loud sound", "A kind of drum", "A song with words"], "a": 0, "ev": "a table in which you record what you heard"},
         {"t": "mc", "q": "Which sentence is a description?", "c": ["That was boring.", "The chant sped up near the end.", "I like the first round best.", "It was pretty."], "a": 1, "ev": "tells something you can point to in the sound"},
         {"t": "mc", "q": "What is evidence in a listening log?", "c": ["Your favorite sound", "The detail that proves a description", "The loudest sound", "The name of a song"], "a": 1, "ev": "the detail that proves it"},
         {"t": "sa", "q": "Write two questions you can keep the same in every round of a log.", "sample": "How fast? How loud? What changed? (any two)", "ev": "how fast, how loud, and what changed"},
         {"t": "sa", "q": "Why does the reading say to compare the rounds?", "sample": "Comparing makes small differences easy to notice.", "ev": "small differences become easy to notice"},
     ]},
]
def font_css():
    f = os.path.relpath(FONTS, BUILD)
    faces = [("Oswald", 300, "normal", "oswald-latin-300-normal"), ("Oswald", 500, "normal", "oswald-latin-500-normal"),
             ("Oswald", 700, "normal", "oswald-latin-700-normal"),
             ("Source Sans 3", 400, "normal", "source-sans-3-latin-400-normal"),
             ("Source Sans 3", 400, "italic", "source-sans-3-latin-400-italic"),
             ("Source Sans 3", 600, "normal", "source-sans-3-latin-600-normal"),
             ("Source Sans 3", 700, "normal", "source-sans-3-latin-700-normal"),
             ("Bravura", 400, "normal", "bravura")]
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



# ---------------------------------------------------------------- extra CSS for this product
CSS_EXTRA = """
.songs .sg1 { margin: 0 0 9pt; }
.songs .sg1 .hn { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; letter-spacing: .03em; margin: 0 0 3pt; }
.chips2 { display: flex; flex-wrap: wrap; gap: 4pt; margin: 0 0 4pt; }
.sc2 { border: 1.3pt solid #000; border-radius: 6pt; padding: 2pt 6pt 3pt; font-size: 10pt; line-height: 1.15; min-width: 62pt; }
.sc2 i { font-family: 'Oswald'; font-style: normal; font-weight: 700; background: #000; color: #fff; border-radius: 3pt; padding: 0 4pt; margin-right: 4pt; font-size: 9pt; }
.sc2 em { display: block; font-style: normal; font-size: 8.8pt; color: #333; }
.mc2 { display: flex; align-items: center; gap: 7pt; margin: 0 0 var(--mg, 9pt); font-size: 11.4pt; line-height: 1.22; }
.mc2 .bx { flex: 0 0 26pt; height: 22pt; border: 1.4pt solid #000; border-radius: 5pt; }
.mc2 .nn { font-family: 'Oswald'; font-weight: 700; flex: 0 0 16pt; }
.mc2 b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .02em; }
.bk { display: flex; gap: 7pt; align-items: flex-start; margin: 0 0 var(--mg, 9pt); font-size: 11pt; line-height: 1.22; }
.bk .lt { flex: 0 0 20pt; height: 20pt; border-radius: 50%; background: ACCENT; border: 1.4pt solid #000; font-family: 'Oswald'; font-weight: 700; font-size: 11pt; text-align: center; line-height: 17pt; margin-top: -1pt; }
table.t td.bl { height: 21pt; }
table.t td.w { width: 52pt; }
.tk { border: 1.6pt dashed #000; border-radius: 10pt; padding: 8pt 14pt 4pt; margin: 0 0 11pt; }
.tk .th { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12.5pt; letter-spacing: .04em; margin: 0 0 4pt; }
.tk .th span { background: ACCENT; border-radius: 3pt; padding: 0 6pt; margin-left: 6pt; font-size: 10pt; }
.tk .qq { font-size: 11.4pt; line-height: 1.25; margin: 0 0 6pt; }
.tk .ln2 { height: 20pt; }
.mapbox { border: 1.4pt solid #000; border-radius: 8pt; height: 1.9in; position: relative; margin: 3pt 0 4pt; }
.mapbox .me { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%); border: 1.4pt solid #000; border-radius: 20pt; padding: 2pt 14pt; font-family: 'Oswald'; font-weight: 700; font-size: 12pt; background: ACCENT; letter-spacing: .06em; }
.cover .panel2 { width: 7.3in; background: ACCENT; border-radius: 14pt; padding: 0.26in 0.3in; display: flex; gap: 0.3in; align-items: center; }
.cover .panel2 .card { background: #fff; border-radius: 10pt; width: 4.1in; padding: 0.12in; display: flex; }
.cover .panel2 .card img { width: 100%; display: block; }
.cover .panel2 .chp { flex: 1; display: flex; flex-direction: column; gap: 7pt; }
.cover .panel2 .chp div { background: #fff; border: 1.6pt solid #000; border-radius: 16pt; font-family: 'Oswald'; font-weight: 700; font-size: 13.5pt; letter-spacing: .04em; padding: 3pt 10pt 4pt; white-space: nowrap; }
.cover .panel2 .chp div i { font-style: normal; display: inline-block; background: #000; color: #fff; border-radius: 50%; width: 16pt; height: 16pt; text-align: center; line-height: 16pt; font-size: 10pt; margin-right: 6pt; }
.sp .steps li { font-size: 11.6pt; line-height: 1.3; }
.sp .steps .tx b.hd { font-size: 13pt; }
.sp .meta > div { font-size: 11pt; }
""".replace("ACCENT", ACCENT)
CSS = CSS + CSS_EXTRA + """
.dg { font-family: 'Bravura'; font-weight: 400; line-height: 1; display: inline-block; vertical-align: middle; }
.mk { display: inline-block; min-width: 56pt; }
.oddrow { display: flex; align-items: center; gap: 6pt; margin: 0 0 4pt; }
.oddrow .nn { font-family: 'Oswald'; font-weight: 700; flex: 0 0 16pt; font-size: 11.4pt; }
.stripbox { border: 1.4pt solid #000; border-radius: 8pt; padding: 2pt 4pt 0; margin: 2pt 0 8pt; }
.rmb { margin: 0 0 6pt; }
.rmb .hn { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; letter-spacing: .03em; margin: 0 0 1pt; }
.rmb .rm { border: 1.4pt solid #000; border-radius: 8pt; padding: 1pt 8pt 0; }
.rmb .fl { margin: 3pt 0 2pt; }
.p-start .fl { margin-bottom: 18pt; } .p-start .part2 { margin-top: 17pt; }
.p-a1 { --mg: 6pt; } .p-a1 .how { margin: 3pt 0; } .p-a1 .part2 { margin-top: 6pt; }
.p-b2 { --mg: 4pt; } .p-b2 .part2 { margin-top: 6pt; } .p-b2 .how { margin: 2pt 0 3pt; }
.p-b3 .how { margin: 2pt 0 3pt; } .p-b3 .rmb { margin-bottom: 9pt; }
.p-r5 .rd p { font-size: 12pt; line-height: 1.45; margin-bottom: 8pt; } .p-r5 .q { margin-bottom: 11pt; }
.p-a5 { --mg: 3pt; } .p-a5 .ln2 { height: 17pt; } .p-a5 .part2 { margin-top: 5pt; } .p-a5 .how { margin: 2pt 0 3pt; } .p-a5 table.t td { padding: 1.6pt 5pt; }
.p-b5 table.t td { padding: 24pt 5pt; } .p-b5 .fl { margin-bottom: 18pt; } .p-b5 .part2 { margin-top: 14pt; }
.p-tix .tk { margin-bottom: 10pt; padding: 6pt 14pt 6pt; } .p-tix .tk .ln2 { height: 17pt; } .p-tix .tk .qq { margin-bottom: 2pt; }
.p-k1 table.k { font-size: 10.4pt; } .p-k1 table.k td { padding: 3pt 4pt; } .p-k3 table.k { font-size: 12pt; } .p-k3 table.k td { padding: 10pt 5pt; } .p-k4 table.k { font-size: 11.4pt; } .p-k4 table.k td { padding: 6.5pt 5pt; } .p-k5 table.k { font-size: 11.6pt; } .p-k5 table.k td { padding: 7.5pt 5pt; }
.p-k2 table.k { font-size: 9.8pt; } .p-k2 table.k td { padding: 2.8pt 4pt; }
.p-s5 .box { font-size: 9.4pt !important; padding: 3pt 8pt !important; }
.tn p, .tn li { font-size: 9pt !important; line-height: 1.22 !important; } .tn h2 { margin: 6pt 0 2pt !important; }
""".replace("ACCENT", ACCENT)

# ---------------------------------------------------------------- lesson scripts: (minutes, optional, title, text, words to say)
def _p(n):
    return f"pages {IX[f'r{n}']}–{IX[f'b{n}']}"


GAME1 = ["cello", "trumpet", "flute", "timpani", "tuba", "viola", "bassoon", "triangle"]
GAME1_TXT = ", ".join(f"{n} ({FAMILIES.index(FAM_OF[n]) + 1})" for n in GAME1)
CALL_RESP = [("Tap, tap, tap!", "Tap, tap, stop!"), ("Who is here today?", "We are here today!"), ("How many beats?", "Four beats, four!"), ("Hush, hush, hush.", "Hush, hush, quiet.")]
STEPS = {
    1: [(4, False, "Set the room",
         f"Write STRINGS, WOODWINDS, BRASS and PERCUSSION on the board. Hand out the reading and both worksheets for Day 1 ({_p(1)}).",
         "Today we learn how an orchestra is organized. Musicians sort instruments by how they make sound."),
        (11, False, "Reading 1: The Four Families of the Orchestra",
         f"Students read Reading 1 ({pg('r1')}) silently and answer the five questions. Partners may look back in the text. Walk around the room.",
         "Every answer is in the reading. Find the sentence that proves it."),
        (5, False, "Finger game",
         f"Read the instrument names one at a time, about five seconds apart. After each, students hold up fingers: 1 for strings, 2 for woodwinds, 3 for brass, 4 for percussion. "
         f"Then say the answer. Names and answers: {GAME1_TXT}.",
         "One finger for strings, two for woodwinds, three for brass, four for percussion. Show me on three."),
        (10, False, "Worksheet 1A: sort the instruments",
         f"Students sort sixteen instruments into families and find the odd one out in four rows on Worksheet 1A ({pg('a1')}).",
         "The reading names every instrument. Use it when you are not sure."),
        (10, False, "Worksheet 1B: how the sound is made",
         f"Students match four ways of making sound to families, add up the players of a made-up school orchestra and put the strings in order on Worksheet 1B ({pg('b1')}).",
         "Work the math one family at a time, then add the four totals."),
        (5, True, "Quick quiz",
         "Ask volunteers to name a family and two of its instruments without looking at the page. The class gives a thumbs up or thumbs sideways.",
         "Name a family, then two instruments that belong to it.")],
    2: [(4, False, "Set the room",
         f"Write TEMPO, DYNAMICS and BPM = beats per minute on the board. Hand out the reading and both worksheets for Day 2 ({_p(2)}).",
         "Composers write words on the page that tell players how fast and how loud. Today we learn them."),
        (11, False, "Reading 2: Tempo and Dynamics",
         f"Students read Reading 2 ({pg('r2')}) silently and answer the five questions. Partners may look back in the text.",
         "Every answer is in the reading. Find the sentence that proves it."),
        (6, False, "Count your beat",
         f"Students tap one fingertip softly on the desk at a steady speed that feels comfortable and count the taps in their heads. Watch the clock: say START, wait exactly 15 seconds, say STOP. "
         f"Students write their count in Part C of Worksheet 2A ({pg('a2')}). Do the count twice if there is time.",
         "Tap a steady beat, not fast and not slow. Count quietly in your head. Start. [15 seconds] Stop."),
        (10, False, "Worksheet 2A: tempo words and BPM",
         f"Students match six tempo words to meanings, put them in order and work out BPM from their own count on Worksheet 2A ({pg('a2')}).",
         "Take your count for fifteen seconds and multiply it by four. That is your beats per minute."),
        (9, False, "Worksheet 2B: dynamics and the marking strip",
         f"Students match dynamics to their meanings, read a marking strip and name gradual changes on Worksheet 2B ({pg('b2')}). The strip shows words and signs only: there are no notes to read.",
         "Look at the strip from left to right, one bar at a time."),
        (5, True, "Whisper to shout",
         "Write the sentence “The band is starting to play.” on the board. Call out a marking (pp, p, mf, f, ff, crescendo, decrescendo) and have the class say the sentence at that loudness. Keep it controlled.",
         "Say the sentence the way the marking tells you.")],
    3: [(4, False, "Set the room",
         f"Write PHRASE, MEASURE, REPEAT SIGN and FINE on the board. Hand out the reading and both worksheets for Day 3 ({_p(3)}).",
         "Every piece of music has a plan. Today we learn how to read the plan like a road map."),
        (11, False, "Reading 3: How a Piece Is Put Together",
         f"Students read Reading 3 ({pg('r3')}) silently and answer the five questions. Partners may look back in the text.",
         "Every answer is in the reading. Find the sentence that proves it."),
        (7, False, "Call and response",
         "Read each CALL aloud in a clear voice and have the class chant the RESPONSE together. Pairs: "
         + "; ".join(f"“{a}” / “{b}”" for a, b in CALL_RESP) + " Then ask who played the call and who answered.",
         "I will say a call. You answer with the response. Everyone together."),
        (9, False, "Worksheet 3A: phrases and plans",
         f"Students match five form words to meanings, work out measure counts and write a call and response of their own on Worksheet 3A ({pg('a3')}).",
         "Use the reading to match the words. For the math, write what you multiplied."),
        (9, False, "Worksheet 3B: road map puzzles",
         f"Students write the order in which the measures are played for four road maps on Worksheet 3B ({pg('b3')}). The maps show bar numbers and signs only: there are no notes to read.",
         "Put your pencil on measure 1 and follow the signs. Write each measure you play."),
        (5, True, "Walk the map",
         "Choose one piece from Worksheet 3B. Students read their orders aloud, one number each in turn. The class checks them against the drawing.",
         "Read your numbers one at a time, like walking along the road.")],
    4: [(4, False, "Set the room",
         f"Write ARRANGER, PIANO TUNER and BOOKING AGENT on the board. Hand out the reading and both worksheets for Day 4 ({_p(4)}).",
         "Many people work in music without ever standing on a stage. Today we meet eight of them."),
        (11, False, "Reading 4: Eight Jobs in Music",
         f"Students read Reading 4 ({pg('r4')}) silently and answer the five questions. Partners may look back in the text.",
         "Every answer is in the reading. Find the sentence that proves it."),
        (6, False, "Partner talk",
         "Students pair up. Each says which of the eight jobs they would try for one day and reads one sentence from the reading that describes it. Allow three minutes each, then switch.",
         "Pick one job. Read your partner the sentence that describes it, then say why you chose it."),
        (10, False, "Worksheet 4A: job match",
         f"Students match eight jobs to what they do and choose the right job for five situations on Worksheet 4A ({pg('a4')}).",
         "Each description is a sentence from the reading."),
        (9, False, "Worksheet 4B: a piano tuner's day",
         f"Students work out start and finish times for a made-up day with a clock-time table on Worksheet 4B ({pg('b4')}). Remind them to add minutes carefully: 60 minutes is one hour.",
         "Add the minutes to the time before. Sixty minutes make one hour."),
        (5, True, "Share a job",
         "Two or three students tell the class which job they chose and which sentence from the reading supports it.",
         "Which job did you choose? Read us the sentence that describes it.")],
    5: [(4, False, "Set the room",
         f"Write tempo: slow, medium, fast and dynamics: soft, medium, loud on the board. Hand out the reading and both worksheets for Day 5 ({_p(5)}).",
         "Today we listen like scientists. We write down what we hear, then prove it."),
        (10, False, "Reading 5: How to Keep a Listening Log",
         f"Students read Reading 5 ({pg('r5')}) silently and answer the five questions. Partners may look back in the text.",
         "Every answer is in the reading. Find the sentence that proves it."),
        (7, False, "Worksheet 5A: describe or judge",
         f"Students label ten sentences as a description or a judgment and read a sample log on Worksheet 5A ({pg('a5')}).",
         "A description is something you can point to. A judgment is what you think of it."),
        (12, False, "Three rounds of the chant",
         f"Use the chant in the box below. Round 1: read it slowly and softly. Round 2: read it at a medium speed and medium loudness. Round 3: read it fast and loud. "
         f"Time each round with the clock, write its seconds on the board (R1, R2, R3) and give students about two minutes after each round to fill in that row of the log in Part A of Worksheet 5B ({pg('b5')}).",
         "Listen with your whole attention. After each round, fill in one row of your log."),
        (7, False, "Worksheet 5B: compare the rounds",
         f"Students finish Parts B and C of Worksheet 5B ({pg('b5')}): the seconds from the board, the subtraction and a sentence with evidence.",
         "Use your own log and the seconds on the board. Give evidence for what you say."),
        (5, True, "Your round",
         "A volunteer reads the chant in any way they choose. The class fills a fourth row on the back of Worksheet 5B. A student may instead sing or hum a short tune the class knows; the log works the same way.",
         "Listen to this round. Describe it in your fourth row.")],
}
MIN_FULL = {n: sum(s[0] for s in STEPS[n]) for n in STEPS}
MIN_SHORT = {n: sum(s[0] for s in STEPS[n] if not s[1]) for n in STEPS}
PERIOD, CORE = 45, 40
MINS_TEXT = {n: f"{MIN_SHORT[n]}–{MIN_FULL[n]} min" for n in STEPS}

EARLY = {1: "Early finishers: on the back of Worksheet 1B, list three instruments of each family from the reading.",
         2: "Early finishers: on the back of Worksheet 2B, write a marking strip of your own with one tempo word and three dynamics.",
         3: "Early finishers: on the back of Worksheet 3B, draw a road map of six bars with a repeat sign and write its playing order.",
         4: "Early finishers: on the back of Worksheet 4B, write which job you would choose and two reasons from the reading.",
         5: "Early finishers: on the back of Worksheet 5B, write one more description and its evidence for any round."}

PARTS = [  # (label, first key, last key, use)
    ("Teacher notes", "teacher", "teacher", "How it works, set-up, timing, standards"),
    ("Sub start page and overview", "start", "overview", "Where things are, behavior plan, which day to pick"),
    ("Day 1: Instrument Families", "s1", "b1", "Sub script, reading, 2 worksheets"),
    ("Day 2: Tempo and Dynamics", "s2", "b2", "Sub script, reading, 2 worksheets"),
    ("Day 3: Form and Road Maps", "s3", "b3", "Sub script, reading, 2 worksheets"),
    ("Day 4: Music Careers", "s4", "b4", "Sub script, reading, 2 worksheets"),
    ("Day 5: Listening Log", "s5", "b5", "Sub script, reading, 2 worksheets"),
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


GAP = {1: 11, 2: 8, 3: 10, 4: 11, 5: 5}


def lesson_head(n):
    return f"Day {n} · {LESSON_NAMES[n]}"


# ---------------------------------------------------------------- drawn pieces: family symbols, dynamics glyphs, hairpins, road maps
def fam_icon(fam, size=14, fill="#fff"):
    s = FAM_SYM[fam]
    shapes = {"circle": '<circle cx="12" cy="12" r="8.6"/>', "hexagon": '<polygon points="12,2.8 20.2,7.4 20.2,16.6 12,21.2 3.8,16.6 3.8,7.4"/>',
              "square": '<rect x="3.6" y="3.6" width="16.8" height="16.8"/>', "diamond": '<polygon points="12,2.4 21.6,12 12,21.6 2.4,12"/>'}[s]
    return (f'<svg width="{size}pt" height="{size}pt" viewBox="0 0 24 24" style="display:inline-block;vertical-align:middle" aria-hidden="true">'
            f'<g fill="{fill}" stroke="#000" stroke-width="2" stroke-linejoin="round">{shapes}</g></svg>')


DYN_GLYPH = {"p": "&#xE520;", "f": "&#xE522;", "m": "&#xE521;"}


def dyn_glyph(mark, size=22):
    g = "".join(DYN_GLYPH[c] for c in mark)
    return f'<span class="dg" style="font-size:{size}pt" title="{mark}">{g}</span>'


def hairpin(kind, w=120, h=22):
    """kind 'cresc': wedge that opens to the right; 'decresc': wedge that closes toward the right."""
    m = h / 2
    if kind == "cresc":
        a, b = (2, m), (w - 2, 2)
        c = (w - 2, h - 2)
        pts = f'<polyline points="{b[0]},{b[1]} {a[0]},{a[1]} {c[0]},{c[1]}"/>'
    else:
        a, b = (2, 2), (2, h - 2)
        c = (w - 2, m)
        pts = f'<polyline points="{a[0]},{a[1]} {c[0]},{c[1]} {b[0]},{b[1]}"/>'
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="display:inline-block;vertical-align:middle">'
            f'<g fill="none" stroke="#000" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{pts}</g></svg>')


def roadmap_svg(p, bw=78, scale=1.0):
    n = p["bars"]
    W, H = n * bw + 28, 104
    x0, y0, y1 = 14, 50, 96
    o = [f'<svg viewBox="0 0 {W} {H}" width="{W * scale:.0f}" height="{H * scale:.0f}" style="display:block;max-width:100%">',
         '<g fill="none" stroke="#000" stroke-width="2.2" stroke-linecap="butt">']
    o.append(f'<rect x="{x0}" y="{y0}" width="{n * bw}" height="{y1 - y0}" rx="2"/>')
    for i in range(1, n):
        o.append(f'<line x1="{x0 + i * bw}" y1="{y0}" x2="{x0 + i * bw}" y2="{y1}" stroke-width="1.4"/>')
    o.append("</g>")
    ym = (y0 + y1) / 2
    # repeat signs: start (thick, thin, dots on the right) and end (dots on the left, thin, thick)
    for b in p["start"]:
        x = x0 + (b - 1) * bw
        o.append(f'<rect x="{x - 1}" y="{y0}" width="5" height="{y1 - y0}" fill="#000"/><line x1="{x + 8}" y1="{y0}" x2="{x + 8}" y2="{y1}" stroke="#000" stroke-width="1.4"/>'
                 f'<circle cx="{x + 15}" cy="{ym - 7}" r="2.6" fill="#000"/><circle cx="{x + 15}" cy="{ym + 7}" r="2.6" fill="#000"/>')
    for b in p["end"]:
        x = x0 + b * bw
        o.append(f'<rect x="{x - 4}" y="{y0}" width="5" height="{y1 - y0}" fill="#000"/><line x1="{x - 9}" y1="{y0}" x2="{x - 9}" y2="{y1}" stroke="#000" stroke-width="1.4"/>'
                 f'<circle cx="{x - 16}" cy="{ym - 7}" r="2.6" fill="#000"/><circle cx="{x - 16}" cy="{ym + 7}" r="2.6" fill="#000"/>')
    for i in range(n):
        cx = x0 + i * bw + bw / 2
        o.append(f'<text x="{cx}" y="{ym + 7}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="21" fill="#000">{i + 1}</text>')
    for b, v in p["volta"].items():
        xa, xb = x0 + (b - 1) * bw + 4, x0 + b * bw - 4
        o.append(f'<polyline points="{xa},{y0 - 4} {xa},{y0 - 24} {xb},{y0 - 24}" fill="none" stroke="#000" stroke-width="1.8"/>'
                 f'<text x="{xa + 6}" y="{y0 - 9}" font-family="Source Sans 3" font-weight="700" font-size="14" fill="#000">{v}.</text>')
    if p["fine"]:
        xr = x0 + p["fine"] * bw - 4
        o.append(f'<text x="{xr}" y="{y0 - 10}" text-anchor="end" font-family="Source Sans 3" font-style="italic" font-weight="700" font-size="17" fill="#000">Fine</text>')
    if p["dc"]:
        xr = x0 + p["dc"] * bw - 4
        o.append(f'<text x="{xr}" y="{y0 - 10}" text-anchor="end" font-family="Source Sans 3" font-style="italic" font-weight="700" font-size="17" fill="#000">D.C. al Fine</text>')
    o.append("</svg>")
    return "".join(o)


def strip_svg():
    n, bw = 6, 110
    W, H = n * bw + 20, 116
    x0, y0, y1 = 10, 34, 74
    o = [f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" style="display:block;max-width:100%">',
         f'<rect x="{x0}" y="{y0}" width="{n * bw}" height="{y1 - y0}" rx="2" fill="none" stroke="#000" stroke-width="2.2"/>']
    for i in range(1, n):
        o.append(f'<line x1="{x0 + i * bw}" y1="{y0}" x2="{x0 + i * bw}" y2="{y1}" stroke="#000" stroke-width="1.4"/>')
    for i in range(n):
        o.append(f'<text x="{x0 + i * bw + bw - 8}" y="{y0 + 15}" text-anchor="end" font-family="Oswald" font-weight="500" font-size="13" fill="#000">{i + 1}</text>')
    for b, word in STRIP["tempo"]:
        o.append(f'<text x="{x0 + (b - 1) * bw + 6}" y="{y0 - 9}" font-family="Source Sans 3" font-style="italic" font-weight="700" font-size="17" fill="#000">{word}</text>')
    for b, mark in STRIP["dyn"]:
        g = "".join(DYN_GLYPH[c] for c in mark)
        o.append(f'<text x="{x0 + (b - 1) * bw + 8}" y="{y1 + 34}" font-family="Bravura" font-size="30" fill="#000">{g}</text>')
    a, b = STRIP["cresc"]
    xa, xb = x0 + (a - 1) * bw + 8, x0 + b * bw - 8
    ym = y1 + 22
    o.append(f'<polyline points="{xb},{ym - 10} {xa},{ym} {xb},{ym + 10}" fill="none" stroke="#000" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append("</svg>")
    return "".join(o)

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
             f'<ul class="doc" style="font-size:11.8pt;margin:2pt 0 4pt;padding-left:16pt"><li>You do not need any music skills. You read the Say lines, watch the clock and call out words. No instrument, device or recording is used.</li>'
             f'<li>Each day stands alone. Pick one, or take them in order across several classes ({pg("overview")}).</li>'
             f'<li>Middle school students can read the pages on their own. Your job is to keep the pace and keep the room working.</li></ul>'
             f'<div class="part2">Please leave for the teacher</div>'
             f'<div style="font-size:12pt;margin:0 0 6pt">{CB} The completed note-back form ({pg("note")})</div>'
             f'<div style="font-size:12pt;margin:0 0 6pt">{CB} All collected worksheets and exit tickets, in class order</div>'
             f'<div style="font-size:12pt;margin:0 0 6pt">{CB} Names of students who were absent, and students who were especially helpful</div>')
    return page("Sub · start here", "START HERE", "teacher fills in", inner, n, watermark, cls="fr")


OVERVIEW_DO = {1: "sort sixteen orchestra instruments into four families, work out how sound is made, add up a made-up orchestra",
               2: "match tempo and dynamics words, count their own beat to find BPM, read a marking strip",
               3: "learn phrases, call and response and theme and variations, then follow four road maps with repeat signs",
               4: "match eight music jobs to what they do and work out the clock times in a piano tuner's day",
               5: "tell descriptions from judgments, then log three rounds of a chant read slowly, medium and fast"}


def overview_page(n, watermark=False):
    rows = ""
    for k in range(1, 6):
        rows += (f"<tr><td><b>{k}. {LESSON_NAMES[k]}</b><br><span class='small'>{LESSON_TOPIC[k]}</span></td><td style='white-space:nowrap'>{MINS_TEXT[k]}</td>"
                 f"<td>{OVERVIEW_DO[k]}</td><td style='white-space:nowrap'>{prange(f's{k}', f'b{k}')}<br><span class='small'>key {IX[f'k{k}']}</span></td></tr>")
    inner = (f'<div class="how">Five days, each complete on its own and each planned for a {PERIOD}-minute period. Pick the one that suits your class. Every day has the same four parts: '
             f'a sub script, a student reading with 5 questions, two worksheets and an answer key.</div>'
             f'<table class="t"><tr><th>Day</th><th>Time</th><th>Students…</th><th>Pages</th></tr>{rows}</table>'
             f'<div class="cols" style="margin-top:6pt"><div><div class="part2">What you need</div>'
             f'<ul class="doc" style="font-size:11.8pt;margin:2pt 0 0;padding-left:16pt"><li>One copy per student of the reading and two worksheets for your day.</li>'
             f'<li>Pencils. A board or a sheet of paper for you to write on.</li><li>A watch or classroom clock (Days 2 and 5 time a few seconds with it).</li>'
             f'<li>Nothing else: no instrument, no device, no recording, no music reading.</li></ul></div>'
             f'<div><div class="part2">How to choose</div>'
             f'<ul class="doc" style="font-size:11.8pt;margin:2pt 0 0;padding-left:16pt"><li>One class: any one day. Day 1 and Day 4 are the easiest to start with.</li>'
             f'<li>A {CORE}-minute class: skip the optional last step.</li>'
             f'<li>Several days: take Days 1 to 5 in order.</li>'
             f'<li>Each script’s minutes add up to {PERIOD}, including the optional step.</li></ul></div></div>'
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
    extra = ""
    if k == 5:
        extra = ('<div class="box" style="margin:2pt 0 6pt;padding:5pt 10pt;font-size:10.6pt;line-height:1.28"><b>The chant</b> (read it aloud, each line on its own): '
                 + " / ".join(escape(x) for x in CHANT) + "</div>")
    inner = (f'<div class="meta" style="margin-bottom:8pt"><div><b class="k">Time</b>{MIN_SHORT[k]} to {MIN_FULL[k]} minutes. Skip the optional step for a {MIN_SHORT[k]}-minute class.</div>'
             f'<div><b class="k">You need</b>One copy each of pages {IX[f"r{k}"]}–{IX[f"b{k}"]}, and pencils. No devices, no instruments.</div>'
             f'<div><b class="k">Music skills</b>None. You read, keep time and talk.</div></div>'
             f'<ol class="steps" style="--g:{GAP[k]}pt">{li}</ol>{extra}'
             f'<div class="box" style="margin-top:2pt;font-size:9.8pt;line-height:1.28;padding:5pt 9pt"><b>If time runs short:</b> skip the optional step and let students finish worksheets at home. '
             f'{EARLY[k]} Hand out the exit ticket for this day ({pg("tix")}) in the last two minutes.</div>'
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
                right=ak_right(r["n"]), cls="rdc")


def mc2(num, text, bx=True):
    return f'<div class="mc2"><span class="nn">{num}.</span><span>{text}</span>{wb("s") if bx else ""}</div>'


def bk(lt, text):
    return f'<div class="bk"><span class="lt">{lt}</span><span>{text}</span></div>'


def fam_bank():
    return '<div class="pillrow">' + "".join(f"<span>{fam_icon(f, 10)} {letter(i)} · {f}</span>" for i, f in enumerate(FAM_BANK)) + "</div>"


# ---------------------------------------------------------------- day 1 worksheets
def a1_page(n, watermark=False):
    half = len(W1A_ORDER) // 2
    cols = ""
    for c in range(2):
        cols += '<div>' + "".join(mc2(i + 1, f"<b>{W1A_ORDER[i]}</b>") for i in range(c * half, (c + 1) * half)) + '</div>'
    odd = ""
    for i, (names, ans) in enumerate(ODD_ROWS):
        pills = "".join(f"<span>{x}</span>" for x in names)
        odd += (f'<div class="oddrow"><span class="nn">{i + 1}.</span><div class="pillrow" style="margin:0">{pills}</div></div>'
                f'<div class="fl" style="margin:0 0 6pt 18pt"><b>Odd one out:</b><span></span><b>Family of the other three:</b>{wb("s")}</div>')
    inner = (f'<div class="how">Write the letter of the family each instrument belongs to. Use the reading if you are not sure. The shapes only help you spot each family.</div>'
             f'<div class="part2">Part A. Sort the instruments</div>{fam_bank()}<div class="mrow">{cols}</div>'
             f'<div class="part2">Part B. Odd one out</div>'
             f'<div class="how">In each row, three instruments belong to the same family. Write the one that does not, then the letter of the family the other three belong to.</div>{odd}')
    return page(f"Worksheet 1A · {WS_NAMES['1a']}", "WORKSHEET 1A", "16 instruments", inner, n, watermark, name=True, right=ak_right(1), cls="ws")


def b1_page(n, watermark=False):
    left = "".join(mc2(i + 1, escape(d)) for i, (d, f) in enumerate(HOW_SOUND))
    rows = ""
    for f in FAMILIES:
        rows += (f"<tr><td style='white-space:nowrap'>{fam_icon(f, 10)} <b>{f}</b></td><td>"
                 + " · ".join(f"{nm} {c}" for nm, c in ROSTER[f]) + "</td><td class='bl w'></td></tr>")
    sh = "".join(f'<span style="display:inline-flex;align-items:center;gap:4pt;margin-right:10pt"><span>{s}</span>{wb("s")}</span>' for s in STRING_SHOW)
    inner = (f'<div class="part2">Part A. How is the sound made?</div>'
             f'<div class="how">Write the letter of the family that makes sound this way.</div>{fam_bank()}{left}'
             f'<div class="part2">Part B. A made-up school orchestra</div>'
             f'<div class="how">The Maple Middle School orchestra is an invented example. The table shows how many players play each instrument. Write the total for each family.</div>'
             f'<table class="t"><tr><th>Family</th><th>Players on each instrument</th><th>Total</th></tr>{rows}</table>'
             f'<div class="fl"><b>Total players in the whole orchestra:</b>{wb()}</div>'
             f'<div class="fl"><b>The largest family is:</b><span></span></div>'
             f'<div class="part2">Part C. Strings from highest to lowest</div>'
             f'<div class="how">Number the four string instruments from 1 (highest) to 4 (lowest), using the reading.</div>'
             f'<div style="font-size:11.4pt;margin:2pt 0">{sh}</div>')
    return page(f"Worksheet 1B · {WS_NAMES['1b']}", "WORKSHEET 1B", "sound and numbers", inner, n, watermark, name=True, right=ak_right(1), cls="ws")


# ---------------------------------------------------------------- day 2 worksheets
def a2_page(n, watermark=False):
    left = "".join(mc2(i + 1, f"<b>{TEMPO[T2A_SHOW[i]][0]}</b>") for i in range(6))
    right = "".join(bk(letter(k), TEMPO[T2A_ORDER[k]][1]) for k in range(6))
    order = "".join(f'<span style="display:inline-flex;align-items:center;gap:4pt;margin-right:11pt"><b>{w}</b>{wb("s")}</span>' for w in T2B_SHOW)
    probs = "".join(mc2(i + 1, escape(p[0])) for i, p in enumerate(BPM_PROBS))
    inner = (f'<div class="part2">Part A. Match the tempo word</div>'
             f'<div class="how">Write the letter of the meaning that fits each word.</div>'
             f'<div class="mrow"><div style="flex:1">{left}</div><div style="flex:1"><div class="small" style="margin-bottom:4pt"><b>Meanings</b></div>{right}</div></div>'
             f'<div class="part2">Part B. Put the words in order</div>'
             f'<div class="how">Write 1 for the slowest word, up to 6 for the fastest.</div>'
             f'<div style="font-size:11.6pt;margin:2pt 0 4pt;line-height:2">{order}</div>'
             f'<div class="part2">Part C. BPM</div>'
             f'<div class="fl"><b>My taps counted in 15 seconds:</b>{wb("s")}<b>My BPM (taps × 4):</b>{wb("s")}</div>'
             f'<div class="how">Now solve these. Show your thinking on the side if you need to.</div>{probs}')
    return page(f"Worksheet 2A · {WS_NAMES['2a']}", "WORKSHEET 2A", "tempo and BPM", inner, n, watermark, name=True, right=ak_right(2), cls="ws")


STRIP_Q = [("What is the tempo word in bar 1?", "Moderato"), ("What is the first dynamic marking, and what does it mean?", "p: soft"),
           ("What happens to the loudness in bars 2 and 3?", "gradually louder (crescendo)"), ("Which marking is the loudest on the strip, and in which bar?", "f in bar 4"),
           ("What happens to the speed in bar 5?", "gradually slower (ritardando)"), ("Which marking is the softest on the strip?", "pp (bar 6)")]


def b2_page(n, watermark=False):
    left = "".join(mc2(i + 1, f'<span class="mk">{dyn_glyph(DYN[D2B_SHOW[i]][0], 20)}</span>') for i in range(6))
    right = "".join(bk(letter(k), DYN[D2B_ORDER[k]][2]) for k in range(6))
    sq = "".join(f'<div class="fl" style="margin-bottom:5pt"><b>{i + 1}. {q}</b><span></span></div>' for i, (q, a) in enumerate(STRIP_Q))
    ch = "".join(f'<div class="pillrow" style="display:inline-flex;margin:0 6pt 0 0"><span>{w}</span></div>' for w in CHANGE_BANK)
    chg = (mc2(1, "gradually faster") + mc2(2, "gradually slower") + mc2(3, f'{hairpin("cresc", 90, 22)} is called…', ) + mc2(4, f'{hairpin("decresc", 90, 22)} is called…'))
    inner = (f'<div class="part2">Part A. Match the dynamics marking</div>'
             f'<div class="how">Write the letter of the meaning for each marking.</div>'
             f'<div class="mrow"><div style="flex:1">{left}</div><div style="flex:1">{right}</div></div>'
             f'<div class="part2">Part B. Read the marking strip</div>'
             f'<div class="how">The strip shows six bars with words and signs only. Read it from left to right and answer.</div>'
             f'<div class="stripbox">{strip_svg()}</div>{sq}'
             f'<div class="part2">Part C. Name the change</div>'
             f'<div class="how">Write the word from this bank: {ch}</div>{chg}')
    return page(f"Worksheet 2B · {WS_NAMES['2b']}", "WORKSHEET 2B", "dynamics and strip", inner, n, watermark, name=True, right=ak_right(2), cls="ws")


# ---------------------------------------------------------------- day 3 worksheets
def a3_page(n, watermark=False):
    left = "".join(mc2(i + 1, f"<b>{t[0]}</b>") for i, t in enumerate(FORM_TERMS))
    right = "".join(bk(letter(k), FORM_TERMS[FORM3A_ORDER[k]][1]) for k in range(5))
    math = "".join(f'<div class="mc2" style="--mg:12pt"><span class="nn">{i + 1}.</span><span>{escape(q)}</span>{wb("s")}</div>' for i, (q, a, w) in enumerate(FORM_MATH))
    inner = (f'<div class="part2">Part A. Match the form word</div>'
             f'<div class="how">Write the letter of the meaning that fits each word.</div>'
             f'<div class="mrow"><div style="flex:1">{left}</div><div style="flex:1.5">{right}</div></div>'
             f'<div class="part2">Part B. Count the measures</div>{math}'
             f'<div class="part2">Part C. Your own call and response</div>'
             f'<div class="how">Write a short call (a few words) and a response that answers it.</div>'
             f'<div class="fl"><b>Call:</b><span></span></div><div class="fl"><b>Response:</b><span></span></div>'
             f'<div class="fl"><b>Say it aloud with a partner. Who answered, and how did you know it was a response?</b></div>{lines(2)}')
    return page(f"Worksheet 3A · {WS_NAMES['3a']}", "WORKSHEET 3A", "phrases and plans", inner, n, watermark, name=True, right=ak_right(3), cls="ws")


def b3_page(n, watermark=False):
    blocks = ""
    for p in PIECES:
        blocks += (f'<div class="rmb"><div class="hn">{p["name"]} · {p["bars"]} measures</div><div class="rm">{roadmap_svg(p, 84 if p["bars"] == 8 else 104)}</div>'
                   f'<div class="fl"><b>Measures I play, in order:</b><span></span><b>Total:</b>{wb("s")}</div></div>')
    inner = (f'<div class="how">Each map shows measure numbers in boxes. Follow the signs and write the number of every measure you play, in order, including repeats. '
             f'Dots on the right of a double bar start a repeat. Dots on the left end it. No notes are shown.</div>{blocks}')
    return page(f"Worksheet 3B · {WS_NAMES['3b']}", "WORKSHEET 3B", "4 road maps", inner, n, watermark, name=True, right=ak_right(3), cls="ws")


# ---------------------------------------------------------------- day 4 worksheets
W4_BANK = [JOBS[JOB_ORDER[k]] for k in range(8)]


def a4_page(n, watermark=False):
    left = "".join(mc2(i + 1, f"<b>{j[0]}</b>") for i, j in enumerate(JOBS))
    right = "".join(bk(letter(k), escape(W4_BANK[k][1])) for k in range(8))
    calls = "".join(f'<div class="fl"><b>{i + 1}. {escape(c[0])}</b>{wb("s")}</div>' for i, c in enumerate(CALLS))
    bank = "".join(f"<span>{c}</span>" for c in sorted(CALL_BANK))
    inner = (f'<div class="part2">Part A. Match the job</div>'
             f'<div class="how">Write the letter of what each person does. Each description is a sentence from the reading.</div>'
             f'<div class="mrow"><div style="flex:.8">{left}</div><div style="flex:1.6">{right}</div></div>'
             f'<div class="part2">Part B. Who would you call?</div>'
             f'<div class="how">Write the job from the bank that fits each situation. Each job is used once.</div>'
             f'<div class="pillrow">{bank}</div>' + "".join(f'<div class="fl" style="margin-bottom:10pt"><b>{i + 1}. {escape(c[0])}</b><span></span></div>' for i, c in enumerate(CALLS)))
    return page(f"Worksheet 4A · {WS_NAMES['4a']}", "WORKSHEET 4A", "8 jobs", inner, n, watermark, name=True, right=ak_right(4), cls="ws")


def b4_page(n, watermark=False):
    rows = ""
    for i, (lab, s, e, m, kind) in enumerate(TT):
        start = f"<b>{hhmm(s)}</b>" if i == 0 else ""
        rows += f"<tr><td style='width:20pt'><b>{i + 1}</b></td><td>{lab}</td><td class='bl w'>{start}</td><td style='width:52pt'>{m} min</td><td class='bl w'></td></tr>"
    inner = (f'<div class="how">A piano tuner plans a day. The first visit starts at 8:30 in the morning. Every block starts when the one before it ends. '
             f'Write the start and end time of each block. Sixty minutes make one hour, so 9:50 plus 20 minutes is 10:10. Times before 12:00 are morning, and after 12:00 are afternoon.</div>'
             f'<div class="part2">Part A. The schedule</div>'
             f'<table class="t"><tr><th></th><th>Block</th><th>Starts</th><th>Takes</th><th>Ends</th></tr>{rows}</table>'
             f'<div class="part2">Part B. Totals</div>'
             f'<div class="fl"><b>Minutes spent tuning pianos (the four visits):</b>{wb()}</div>'
             f'<div class="fl"><b>Minutes spent driving:</b>{wb()}</div>'
             f'<div class="fl"><b>Time from the first start to the last end (hours and minutes):</b>{wb()}</div>'
             f'<div class="part2">Part C. Which job would you choose?</div>'
             f'<div class="how">Pick one job from Reading 4 and give two reasons.</div>{lines(2)}')
    return page(f"Worksheet 4B · {WS_NAMES['4b']}", "WORKSHEET 4B", "clock times", inner, n, watermark, name=True, right=ak_right(4), cls="ws")


# ---------------------------------------------------------------- day 5 worksheets
def a5_page(n, watermark=False):
    left = "".join(mc2(i + 1, escape(s[0])) for i, s in enumerate(STATE5))
    rows = "".join(f"<tr><td><b>{r}</b></td><td>{t}</td><td>{d}</td><td>{s} seconds</td></tr>" for r, t, d, s in SAMPLE5)
    qs = "".join(mc2(i + 1, q) for i, q in enumerate(["Which round was the fastest? (write the round number)", "Which round was the softest? (write the round number)",
                                                      "How many seconds longer was Round 1 than Round 3?", "How many seconds did the three rounds take in all?"]))
    inner = (f'<div class="part2">Part A. Describe or judge?</div>'
             f'<div class="how">Write D if the sentence is a description (something you can point to in the sound). Write J if it is a judgment (what someone thinks or feels).</div>{left}'
             f'<div class="part2">Part B. Read a sample log</div>'
             f'<div class="how">A class made this log. It is an invented example.</div>'
             f'<table class="t"><tr><th>Round</th><th>Tempo</th><th>Dynamics</th><th>Length</th></tr>{rows}</table>{qs}'
             f'<div class="part2">Part C. Turn a judgment into a description</div>'
             f'<div class="fl"><b>Judgment: “That was boring.” Write a description of the sound instead:</b></div>{lines(2)}')
    return page(f"Worksheet 5A · {WS_NAMES['5a']}", "WORKSHEET 5A", "describe or judge", inner, n, watermark, name=True, right=ak_right(5), cls="ws")


def b5_page(n, watermark=False):
    rows = ""
    for r in (1, 2, 3):
        rows += (f"<tr><td style='width:50pt'><b>Round {r}</b></td><td class='bl' style='width:48pt'></td><td style='width:104pt;font-size:9.4pt'>slow · medium · fast</td>"
                 f"<td style='width:104pt;font-size:9.4pt'>soft · medium · loud</td><td class='bl'></td></tr>")
    inner = (f'<div class="how">Listen to each round of the chant. After each round, fill in one row. Circle one tempo word and one dynamics word, and write one thing you can point to in the sound. '
             f'Write the seconds from the board.</div>'
             f'<div class="part2">Part A. My listening log</div>'
             f'<table class="t"><tr><th>Round</th><th>Seconds</th><th>Tempo</th><th>Dynamics</th><th>One thing I can point to</th></tr>{rows}</table>'
             f'<div class="part2">Part B. Compare</div>'
             f'<div class="fl"><b>Seconds in Round 1:</b>{wb("s")}<b>Seconds in Round 3:</b>{wb("s")}<b>Round 1 minus Round 3:</b>{wb("s")}</div>'
             f'<div class="fl"><b>The round that took the fewest seconds was Round</b>{wb("s")}</div>'
             f'<div class="part2">Part C. Say it with evidence</div>'
             f'<div class="how">Write one sentence that compares two rounds. Include the evidence: a word, a line or a number of seconds.</div>{lines(3)}')
    return page(f"Worksheet 5B · {WS_NAMES['5b']}", "WORKSHEET 5B", "three-round log", inner, n, watermark, name=True, right=ak_right(5), cls="ws")

# ---------------------------------------------------------------- answer keys
def hm_words(t):
    h, m = divmod(t, 60)
    return f"{h} hours {m} minutes"


STRING_NUM = {s: STRING_LOW.index(s) + 1 for s in STRING_LOW}
TIPS = {1: "Every instrument on Worksheets 1A and 1B is named in Reading 1, so a student who is stuck can find it there. Worksheet 1B Part B is arithmetic on invented numbers: "
           "check that each family total is added before the grand total.",
        2: "Parts A and B of Worksheet 2A and Part A of Worksheet 2B have one answer each, taken from Reading 2. In Part C of Worksheet 2A the student’s own count and BPM vary: check only that BPM is the count times 4. "
           "The strip questions in Worksheet 2B may be worded in the student’s own words.",
        3: "On Worksheet 3B each answer is the exact list of measures played. The most common mistake is forgetting that the repeat returns to a start sign, not always to measure 1. "
           "Worksheet 3A Part C varies: look for a short call and a response that answers it.",
        4: "Every job description in Worksheet 4A is a sentence from Reading 4. On Worksheet 4B, times are clock times with no a.m. or p.m. printed; accept 12:15 or 12:15 p.m. and so on. "
           "Part C varies: look for a real job from the reading and two reasons.",
        5: "Worksheet 5B has no fixed answers: students record what they hear. If the chant was read as the script says, Round 1 is slow and soft, Round 2 medium and medium, and Round 3 fast and loud. "
           "Seconds come from the board, so check only the subtraction."}
TIX = {1: "strings (violin), woodwinds (flute), brass (trumpet), percussion (timpani); any correct member counts", 2: "presto and piano (p)",
       3: "1 2 3 4 1 2 3 4 5 6", 4: "any job from Reading 4 with its task", 5: "any description a student can point to, such as faster, slower, louder or softer"}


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


def order_txt(p):
    return " ".join(str(x) for x in p["order"])


def ws_keys(k):
    if k == 1:
        a = key_tbl([(f"{i + 1}", FAM_LETTER[FAM_OF[w]], f"{w} ({FAM_OF[w]})") for i, w in enumerate(W1A_ORDER)])
        a += key_tbl([(f"Odd {i + 1}", ans, f"others: {FAM_LETTER[FAM_OF[[x for x in names if x != ans][0]]]}") for i, (names, ans) in enumerate(ODD_ROWS)])
        b = key_tbl([(f"{i + 1}", FAM_LETTER[f], f) for i, (d, f) in enumerate(HOW_SOUND)])
        b += key_tbl([(f, ROSTER_TOT[f], " + ".join(str(c) for _, c in ROSTER[f])) for f in FAMILIES])
        b += f"<div class='small'>Whole orchestra: {ROSTER_ALL} players. Largest family: {ROSTER_BIG}.</div>"
        b += key_tbl([(s, STRING_NUM[s], "") for s in STRING_SHOW])
        return "Worksheet 1A, families", a, "Worksheet 1B, sound and numbers", b
    if k == 2:
        a = key_tbl([(f"{i + 1}", letter(T2A_ORDER.index(T2A_SHOW[i])), TEMPO[T2A_SHOW[i]][0]) for i in range(6)])
        a += key_tbl([(w, [t for t, _ in TEMPO].index(w) + 1, "") for w in T2B_SHOW])
        a += key_tbl([(f"P{i + 1}", p[1], p[2]) for i, p in enumerate(BPM_PROBS)])
        a += "<div class='small'>Own count: BPM must equal the count × 4.</div>"
        b = key_tbl([(f"{i + 1}", letter(D2B_ORDER.index(D2B_SHOW[i])), f"{DYN[D2B_SHOW[i]][0]} ({DYN[D2B_SHOW[i]][1]}): {DYN[D2B_SHOW[i]][2]}") for i in range(6)])
        b += key_tbl([(f"S{i + 1}", "", a_) for i, (q, a_) in enumerate(STRIP_Q)])
        b += key_tbl([("C1", "", "accelerando"), ("C2", "", "ritardando"), ("C3", "", "crescendo"), ("C4", "", "decrescendo")])
        return "Worksheet 2A, words and BPM", a, "Worksheet 2B, dynamics and strip", b
    if k == 3:
        a = key_tbl([(f"{i + 1}", letter(FORM3A_ORDER.index(i)), t[0]) for i, t in enumerate(FORM_TERMS)])
        a += key_tbl([(f"M{i + 1}", m[1], m[2]) for i, m in enumerate(FORM_MATH)])
        a += "<div class='small'>Part C: answers vary; look for a short call and a response that answers it.</div>"
        b = key_tbl([(p["name"], len(p["order"]), order_txt(p)) for p in PIECES])
        b += ("<div class='small'>Piece I: no start sign, so the repeat goes back to measure 1. Piece II: skip the first ending on the repeat. "
              "Piece III: D.C. al Fine goes back to the beginning and stops at Fine. Piece IV: the repeat goes back to the start sign at measure 3.</div>")
        return "Worksheet 3A, form words and measures", a, "Worksheet 3B, road maps", b
    if k == 4:
        a = key_tbl([(f"{i + 1}", JOB_ANS[j[0]], j[0]) for i, j in enumerate(JOBS)])
        a += key_tbl([(f"Call {i + 1}", "", c[1]) for i, c in enumerate(CALLS)])
        b = key_tbl([(f"{i + 1}", f"{hhmm(s)}–{hhmm(e)}", lab) for i, (lab, s, e, m, kind) in enumerate(TT)])
        b += f"<div class='small'>Tuning {TUNE_MIN} minutes. Driving {DRIVE_MIN} minutes. First start to last end: {hm_words(DAY_LEN)}. Part C: answers vary.</div>"
        return "Worksheet 4A, jobs and situations", a, "Worksheet 4B, schedule", b
    a = key_tbl([(f"{i + 1}", s[1], s[0]) for i, s in enumerate(STATE5)])
    a += key_tbl([("Fastest", S5_FASTEST, "round"), ("Softest", S5_SOFTEST, "round"), ("Longer", S5_DIFF, "seconds"), ("In all", S5_SUM, "seconds")])
    a += "<div class='small'>Part C: any sentence that names something you can point to, such as the speed, the loudness or how many people are sounding.</div>"
    b = ("<div class='small'>Worksheet 5B has no fixed answers: students record what they hear. If the chant was read as the script says, "
         "Round 1 is slow and soft, Round 2 medium and medium, and Round 3 fast and loud. Seconds come from the board. "
         "Check that Round 1 minus Round 3 is worked out correctly, that the round with the fewest seconds matches the log, and that the Part C sentence includes evidence "
         "(a word, a line or a number of seconds).</div>")
    return "Worksheet 5A, describe or judge", a, "Worksheet 5B, what to look for", b


def key_page(k, n, watermark=False):
    ha, a, hb, b = ws_keys(k)
    inner = (f'<div class="cols"><div>{reading_key(READINGS[k - 1])}<div class="kh" style="margin-top:6pt">{hb}</div>{b}</div><div><div class="kh">{ha}</div>{a}</div></div>'
             f'<div class="box" style="margin-top:10pt;font-size:10.4pt;line-height:1.3"><b>Marking tip.</b> {TIPS[k]}</div>'
             f'<div class="box" style="margin-top:7pt;font-size:10.4pt;line-height:1.3"><b>Exit ticket {k} ({pg("tix")}).</b> Sample answer: {TIX[k]}.</div>')
    return page(f"Answer key · {lesson_head(k)}", "ANSWER KEY", f"day {k}", inner, n, watermark, ak=True, cls="kp")


# ---------------------------------------------------------------- exit tickets, note-back, teacher notes, terms
TICKET_Q = {1: "Name the four instrument families and one instrument that belongs to each.",
            2: "Write the tempo word for “very fast” and the dynamics word for “soft”.",
            3: "A six-measure piece has an end repeat sign after measure 4 and no start sign. Write the order in which the measures are played.",
            4: "Name one music job from the reading and say what the person does.",
            5: "Write one description (not a judgment) of how the chant changed from round to round."}


def tix_page(n, watermark=False):
    tk = "".join(f'<div class="tk"><div class="th">Day {k} · {LESSON_NAMES[k]}<span>EXIT TICKET</span></div>'
                 f'<div class="fl" style="margin-bottom:6pt"><b>Name</b><span></span></div><div class="qq">{TICKET_Q[k]}</div><div class="ln2"></div><div class="ln2"></div></div>' for k in range(1, 6))
    inner = f'<div class="how">Cut apart along the dashed lines. Hand out the ticket for the day in the last two minutes and collect it at the door. Answers are on the answer key pages.</div>{tk}'
    return page("Exit tickets · one for each day", "EXIT TICKETS", "5 tickets", inner, n, watermark, cls="tx")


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
            f'<div class="l" style="font-size:13pt">{SUBTITLE} · 5 days · {TOTAL} pages</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2>'
            f'<p>Five complete days for a substitute who is not a music teacher. Each one needs only paper, pencils, a clock and the pages: no instrument, no device, no recording '
            f'and no music reading. The sub reads a plain-words script with timed steps, students read a short text and answer five questions, '
            f'and they complete two worksheets. Every day has its own answer key and an exit ticket.</p>'
            f'<h2>Set up ({PREP_TEXT}, once)</h2><ol>'
            f'<li>Fill in the start page ({pg("start")}): where things are, your behavior plan, who can help.</li>'
            f'<li>Choose the day or days. Copy the reading and both worksheets for each student (for Day 1, pages {IX["r1"]}–{IX["b1"]}). Copy the exit tickets ({pg("tix")}) and cut them apart.</li>'
            f'<li>Leave the sub script, its answer key and the note-back form ({pg("note")}) in the folder with the overview ({pg("overview")}).</li></ol>'
            f'<h2>Days and timing</h2><table class="t"><tr><th>Day</th><th>Time</th><th>Topic</th></tr>{lt}</table>'
            f'<p>Every day is planned for a {PERIOD}-minute period: the steps add up to {PERIOD} minutes, and without the one optional last step they add up to {CORE}.</p>'
            f'</div><div>'
            f'<h2>What’s inside</h2><table class="t"><tr><th>Part</th><th>Pages</th><th>Use</th></tr>{trs}</table>'
            f'<h2>Standards</h2><p>Supports the National Core Arts Standards for Music at the grades 6–8 level: Creating (MU:Cr1.1), Responding (MU:Re7.2) and Connecting (MU:Cn11.0), '
            f'and the Common Core reading standards for informational text, citing text evidence and answering questions about a text (RI.6.1, RI.7.1, RI.8.1).</p>'
            f'<h2>About the content</h2><p>Instruments are shown by name and by plain shapes only; no instrument is drawn. The instrument families are the four standard orchestra families, '
            f'and only instruments that belong clearly to one family are sorted. Tempo and dynamics words are the standard Italian terms. '
            f'The listening log uses a chant printed on the sub script, so no recording is needed. The piano tuner’s day, the school orchestra and the sample log are invented examples. '
            f'Every question can be answered from its reading.</p>'
            f'<h2>Good to know</h2><ul><li>Prints well in black and white.</li>'
                        f'<li>Secular, not tied to a season. The chant and every example are original.</li>'
            f'</ul>'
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
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1. Dynamics signs: Bravura (Steinberg Media Technologies GmbH), SIL Open Font License 1.1.</li></ul>'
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


# ---------------------------------------------------------------- cover: drawn in code (no library art, no instrument pictures)
COVER_CSS = """
.sq .cpanel { position: absolute; left: 40px; top: 66px; width: 920px; height: 270px; background: ACCENT; border-radius: 16px; border: 3px solid #000; }
.sq .ct1 { position: absolute; left: 70px; top: 84px; font-family: 'Oswald'; font-weight: 700; font-size: 40px; line-height: 1; letter-spacing: .03em; white-space: nowrap; }
.sq .ct2 { position: absolute; left: 66px; top: 128px; font-family: 'Oswald'; font-weight: 700; font-size: 120px; line-height: .98; letter-spacing: .01em; white-space: nowrap; }
.sq .cset { position: absolute; left: 632px; top: 150px; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 36px; line-height: 1; padding: 8px 14px 10px; border-radius: 8px; letter-spacing: .04em; white-space: nowrap; }
.sq .crib { position: absolute; top: 272px; height: 48px; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 32px; line-height: 48px; padding: 0 18px; border-radius: 8px; letter-spacing: .05em; white-space: nowrap; text-transform: uppercase; }
.sq .cmock { position: absolute; left: 792px; top: 84px; width: 140px; transform: rotate(3deg); border: 2px solid #000; box-shadow: 5px 5px 0 #000; background: #fff; z-index: 3; }
.sq .cmock img { display: block; width: 100%; }
.sq .cs { box-sizing: border-box; position: absolute; left: 48px; width: 904px; height: 92px; border: 3px solid #000; border-radius: 12px; background: #fff; display: flex; align-items: center; padding: 0 16px; gap: 14px; }
.sq .cs .no { flex: 0 0 46px; height: 46px; border-radius: 50%; background: ACCENT; border: 3px solid #000; font-family: 'Oswald'; font-weight: 700; font-size: 28px; text-align: center; line-height: 40px; }
.sq .cs .nm { flex: 0 0 290px; font-family: 'Oswald'; font-weight: 700; font-size: 27px; line-height: 1.02; text-transform: uppercase; letter-spacing: .02em; white-space: nowrap; }
.sq .cs .vz { flex: 1; display: flex; align-items: center; gap: 14px; justify-content: flex-start; min-width: 0; }
.sq .fchip { display: flex; align-items: center; gap: 6px; font-family: 'Oswald'; font-weight: 700; font-size: 18px; letter-spacing: .03em; text-transform: uppercase; white-space: nowrap; }
.sq .pl2 { border: 3px solid #000; border-radius: 22px; padding: 4px 14px 5px; font-family: 'Oswald'; font-weight: 700; font-size: 19px; letter-spacing: .04em; text-transform: uppercase; white-space: nowrap; }
.sq .lg { border: 2.5px solid #000; border-radius: 8px; padding: 3px 10px 5px; width: 168px; text-align: center; font-family: 'Oswald'; line-height: 1.1; }
.sq .lg b { display: block; font-weight: 700; font-size: 16px; letter-spacing: .06em; border-bottom: 2.5px solid ACCENT; margin-bottom: 2px; }
.sq .lg span { font-weight: 500; font-size: 17px; }
.sq .dgc { font-family: 'Bravura'; font-size: 26px; line-height: 1; }
.sq .tw { font-family: 'Oswald'; font-weight: 700; font-size: 20px; letter-spacing: .06em; white-space: nowrap; }
""".replace("ACCENT", ACCENT)
SQ_EXTRA = SQ_EXTRA + COVER_CSS


def cover_strip(i, name, vis):
    return (f'<div class="cs" style="top:{352 + (i - 1) * 102}px"><div class="no">{i}</div><div class="nm">{name}</div><div class="vz">{vis}</div></div>')


def cover_body(mock_src):
    v1 = "".join(f'<div class="fchip">{fam_icon(f, 17)}{f}</div>' for f in FAMILIES)
    arrow = ('<svg width="120" height="22" viewBox="0 0 120 22"><g fill="none" stroke="#000" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
             '<line x1="3" y1="11" x2="114" y2="11"/><polyline points="104,3 115,11 104,19"/></g></svg>')
    gl = "".join(f'<span class="dgc">{"".join(DYN_GLYPH[c] for c in m)}</span>' for m, _, _ in DYN)
    v2 = (f'<div style="display:flex;flex-direction:column;gap:6px"><div style="display:flex;align-items:center;gap:8px"><span class="tw">LARGO</span>{arrow}<span class="tw">PRESTO</span></div>'
          f'<div style="display:flex;align-items:center;gap:14px">{gl}{hairpin("cresc", 60, 20)}</div></div>')
    rm = {"bars": 6, "start": [], "end": [4], "volta": {}, "fine": None, "dc": None}
    v3 = f'<div style="width:308px;flex:0 0 308px">{roadmap_svg(rm, 78, .62)}</div><div class="tw" style="line-height:1.15;font-size:18px">REPEATS · ENDINGS<br>D.C. AL FINE</div>'
    v4 = "".join(f'<div class="pl2">{j}</div>' for j in ("Arranger", "Piano tuner", "Booking agent"))
    v5 = "".join(f'<div class="lg"><b>ROUND {r}</b><span>{t} · {d}</span></div>' for r, t, d, _ in SAMPLE5)
    return (f'<div class="sq"><div class="store">{BRAND}</div><div class="cpanel"></div>'
            f'<div class="ct1">MIDDLE SCHOOL MUSIC</div><div class="ct2">SUB PLANS</div><div class="cset">SET 2</div>'
            f'<div style="position:absolute;left:70px;top:272px;display:flex;gap:14px"><div class="crib" style="position:static">{PREP_CLAIM}</div><div class="crib" style="position:static">No tech</div></div>'
            f'<div class="cmock"><img src="{mock_src}"></div>'
            + cover_strip(1, "Instrument families", v1) + cover_strip(2, "Tempo and dynamics", v2) + cover_strip(3, "Form and road maps", v3)
            + cover_strip(4, "Music careers", v4) + cover_strip(5, "Listening log", v5)
            + f'<div class="ser" style="top:868px;left:48px;right:48px;border-radius:6px">{BRAND} · No-Tech Sub Plan Series</div>'
            f'<div class="band">Grades 6–8 <em>·</em> 5 days <em>·</em> {2 * len(READINGS)} worksheets <em>·</em> {TOTAL} pages</div></div>')


INSIDE = [f"5 days, each planned for a {PERIOD}-minute period: instrument families, tempo and dynamics, form and road maps, music careers, listening log",
          "5 sub scripts with timed steps and the exact words to say", "5 student readings with 5 questions each",
          f"{2 * len(READINGS)} worksheets", "5 answer keys, one page per day", "Exit tickets, start page, overview, note-back form and teacher notes"]


def cover_page(mock_src):
    inside = "".join(f"<li>{x}</li>" for x in INSIDE)
    return (f'<section class="page pcover"><div class="sqwrap">{cover_body(mock_src)}</div>'
            f'<div class="inside"><h3>Inside · {TOTAL} pages</h3><ul>{inside}</ul></div></section>')


PCOVER_CSS = """
.pcover { padding: 0; }
.pcover .sqwrap { width: 8.5in; height: 8.5in; overflow: hidden; position: relative; }
.pcover .sqwrap .sq { position: absolute; left: 0; top: 0; transform: scale(.816); transform-origin: 0 0; }
.pcover .inside { padding: .3in .6in 0; font-size: 11pt; line-height: 1.38; }
.pcover .inside h3 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 0 0 4pt; }
.pcover .inside ul { margin: 0; padding-left: 18pt; }
.pcover .inside li { margin: 0 0 3pt; }
"""
CSS = CSS + SQ_CSS + SQ_EXTRA + PCOVER_CSS


def render_page(key, watermark=False):
    n = IX[key]
    if key[0] in "srabk" and len(key) == 2 and key[1].isdigit():
        k = int(key[1])
        return {"s": lambda: script_page(k, n, watermark), "r": lambda: reading_page(READINGS[k - 1], n, watermark),
                "a": lambda: [None, a1_page, a2_page, a3_page, a4_page, a5_page][k](n, watermark),
                "b": lambda: [None, b1_page, b2_page, b3_page, b4_page, b5_page][k](n, watermark),
                "k": lambda: key_page(k, n, watermark)}[key[0]]()
    return {"cover": lambda: cover_page("mock.png"), "teacher": lambda: teacher_page(n), "start": lambda: start_page(n, watermark),
            "overview": lambda: overview_page(n, watermark), "tix": lambda: tix_page(n, watermark),
            "note": lambda: note_page(n, watermark), "terms": lambda: terms_page(n)}[key]()


PREVIEW_PICKS = ["start", "s2", "b3", "k4"]


def preview_pages():
    return [render_page(p, watermark=True) for p in PREVIEW_PICKS]


# ---------------------------------------------------------------- preview squares
def preview_square_1(img):
    pts = [("Timed steps", f"Every step says how many minutes it takes, and each day adds up to {PERIOD}."), ("Words to say", "The sub reads the italic lines aloud."),
           ("Page numbers", "Every handout is named with its page."), ("No music skills", "Reading, timing and calling words only.")]
    right = "".join(f'<div class="pt"><div class="num" style="flex:0 0 52px">{i + 1}</div><div><b>{a}</b><br>{b}</div></div>' for i, (a, b) in enumerate(pts))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:70px;margin-top:24px">A script any sub can run</div>'
        f'<div class="sub" style="font-size:26px;margin-top:6px">A real sub script, shown full size</div>'
        f'<div style="position:absolute;left:52px;top:200px">{shot(img, 536)}</div>'
        f'<div style="position:absolute;left:660px;top:214px;width:290px;display:flex;flex-direction:column;gap:20px">'
        f'<div class="call">5 days<br>10 worksheets<br>+ answer keys</div>{right}</div>'
        f'{swm_over(230)}<div class="band">{PREP_CLAIM.lower()} <em>·</em> no tech <em>·</em> {PERIOD}-minute days</div></div>')


def preview_square_2(imgs):
    steps = [("Pick a day", "Choose one of the five days from the overview."), ("Copy the pages", "One reading and two worksheets per student."),
             ("Hand it to the sub", "The script lists every step and what to say.")]
    cols = "".join(f'<div style="width:272px;display:flex;flex-direction:column;align-items:center;gap:12px"><div class="num">{i + 1}</div>'
                   f'{shot(imgs[i], 272)}<div class="cap"><b>{steps[i][0]}</b>{steps[i][1]}</div></div>' for i in range(3))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:24px">How it works</div>'
        f'<div class="sub" style="font-size:26px;margin-top:6px">Three steps, {PREP_TEXT} of prep</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;padding-bottom:70px">'
        f'<div style="display:flex;gap:44px;align-items:flex-start">{cols}</div>'
        f'<div style="display:flex;gap:12px;flex-wrap:nowrap">' + "".join(f'<div class="pill">{t}</div>' for t in ["Reading", "2 worksheets", "Answer key", "Exit ticket"]) + '</div></div>'
        f'{swm_over(230)}<div class="band">Pencils <em>·</em> a clock <em>·</em> the printed pages</div></div>')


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
SHOTS3 = ["start", "overview", "r1", "a2", "b3", "a4", "k5", "tix"]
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


GRADES = ["6th-grade", "7th-grade", "8th-grade"]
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
DESC = f"""Need middle school music sub plans that a substitute who is not a music teacher can run? Set 2 gives you five more ready-to-print days that need only paper, pencils, a clock and the printed pages: no instruments, no devices, no recordings and no music reading. The sub reads plain-words scripts with timed steps and the exact words to say, and students in grades 6–8 read, write and think. The five days are different from Set 1, so you can use both sets.

WHAT'S INCLUDED ({TOTAL} pages, PDF, US Letter)
• Cover (1 page)
• Teacher notes with set-up, timing and standards (1 page)
• Sub start page: where things are, behavior plan and what to leave for you (1 page)
• Sub overview: which day to pick and what you need (1 page)
• 5 days of {PERIOD} minutes each, every day with a sub script, a student reading with 5 questions and 2 worksheets (20 pages)
• 5 answer keys, one per day (5 pages)
• Exit tickets, one for each day (1 page)
• Note-back form for the sub to leave you (1 page)
• Terms of use and thank you (1 page)

THE FIVE DAYS
1. Instrument Families: strings, woodwinds, brass and percussion, sorted by how each makes sound (instruments are shown by name only, no pictures)
2. Tempo and Dynamics: largo to presto, pp to ff, crescendo and decrescendo, BPM worked out from the students' own steady beat
3. Form and Road Maps: phrases, call and response, theme and variations, then four road maps with repeat signs, first and second endings and D.C. al Fine
4. Music Careers: eight jobs behind the music, such as arranger, piano tuner and booking agent, plus a clock-time puzzle
5. Listening Log: describe or judge, then a three-round log of a printed chant read slowly, at a medium speed and fast. No recording is needed

HOW IT WORKS
Pick one day, or take all five across several classes. Each script lists every step with its minutes, what to do and what to say. The steps add up to {PERIOD} minutes, or {CORE} without the optional last step. Students read a short text, answer 5 questions, then complete two worksheets. An exit ticket and the note-back form tell you how it went.

WHY IT WORKS FOR SUBS
• No technology, no instruments and no music reading needed
• Each day stands alone and fits a {PERIOD}-minute period
• Every question can be answered from its reading, and answer keys are included
• Not tied to a season, so it works any time of year
• Prints well in black and white
• All text, questions and worksheets are original. No songs, lyrics or present-day artists are used

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this. Follow the Hudson Beat store for new music resources every week."""


def upload_md():
    parts = "\n".join(f"- {a}: {'page' if f == l else 'pages'} {prange(f, l)}" for a, f, l, _ in PARTS)
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 184)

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

6th, 7th and 8th grade (`6th-grade`, `7th-grade`, `8th-grade` in tpt.json).

## 4. Subjects and tags

- Subjects: {", ".join(SUBJECTS)}
- Tags: {", ".join(TAGS)}

## 5. Resource type

- Sub Plans
- Lesson
- Worksheets

(`tools/tpt.js` does not set resource type; pick these by hand if TpT asks.)

## 6. Standards (optional)

National Core Arts Standards, Music, grades 6–8 level: MU:Cr1.1 (creating), MU:Re7.2 (responding) and MU:Cn11.0 (connecting); Common Core ELA reading informational text RI.6.1, RI.7.1, RI.8.1. Grades 6–8.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the sub start page, the Day 2 sub script, Worksheet 3B (road maps) and the Day 4 answer key.

## 9. Contents

{parts}

## 10. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Facts and their sources are listed in `SOURCES.md`.
- [ ] Run `node tools/tpt.js publish tpt/184-middle-school-music-sub-plans-grades-6-8-set-2 --dry-run` first to confirm the tags and tax code.
"""


SOURCES_TXT = """# SOURCES: Middle School Music Sub Plans Grades 6-8, Set 2 (TpT 184)

Every fact and term in the product, and where it can be checked. All text, questions, worksheets, numbers, schedules and the chant are original;
the facts below are stated in the builder's own words. No speech, lyric, score or recording is quoted or used, and no instrument is drawn.
Checked from general knowledge of standard references; none was fetched during the build (no network use), so the QA agent should confirm the items marked CONFIRM.

## Day 1: Instrument Families
- The four orchestra families (strings, woodwinds, brass, percussion) and their usual members (violin, viola, cello, double bass; flute, oboe, clarinet, bassoon; trumpet, trombone, French horn, tuba; timpani, snare drum, xylophone, triangle): any music appreciation text, e.g. Kamien, *Music: An Appreciation*; Grove Music Online "Orchestra"; Encyclopaedia Britannica "Orchestra".
- Strings: bowed or plucked; violin smallest and highest, double bass largest and lowest, order violin, viola, cello, double bass from highest to lowest: Grove Music Online "Violin family".
- Woodwinds: the flute is played by blowing across an edge; oboe, clarinet and bassoon use reeds; the flute is usually made of metal today: Grove Music Online "Flute", "Reed".
- Brass: lips buzz in a cup-shaped mouthpiece; the trombone has a slide while trumpet, horn and tuba have valves; the tuba is the largest and lowest of the four: Grove Music Online "Brass instrument".
- Percussion: struck, shaken or scraped; timpani and xylophone have definite pitch, snare drum and triangle do not: Grove Music Online "Percussion instruments".
- Piano, guitar, voice and other instruments are deliberately not sorted (the reading says it sorts only the instruments it names).
- The Maple Middle School orchestra is an invented example; the totals are computed in gen.py.
- Family symbols (circle, square, diamond, hexagon) are plain decorative shapes drawn in code.

## Day 2: Tempo and Dynamics
- Beats per minute: 60 BPM is one beat per second, 120 BPM is two per second: arithmetic.
- Tempo words largo, adagio, andante, moderato, allegro, presto in that order from slowest to fastest, with the meanings printed: Grove Music Online "Tempo", Merriam-Webster; accelerando and ritardando: Grove Music Online. No BPM ranges are given for the words.
- Dynamics pp, p, mp, mf, f, ff with names and meanings; crescendo and decrescendo (diminuendo): Grove Music Online "Dynamics". The wedge opens to the right for a crescendo and closes toward the right for a decrescendo. Signs are set in Bravura (SMuFL dynamics glyphs).
- Italian terms began to be used regularly by Italian composers several hundred years ago: Grove Music Online "Italian terms"; stated with no date.

## Day 3: Form and Road Maps
- Form, phrase (often four measures), measure or bar, call and response (found in traditions around the world), theme and variations: standard definitions; Kamien, *Music: An Appreciation*.
- Repeat signs (dots on the right of a double bar start a repeat, dots on the left end it; with no start sign the repeat goes back to the beginning), first and second endings, D.C. al Fine (da capo, play until Fine): Grove Music Online "Repeat", "Da capo"; Gardner Read, *Music Notation*.
- The four road maps are original constructions; their playing orders are computed by a small interpreter in gen.py and checked against hand-written orders.

## Day 4: Music Careers
- Job descriptions (arranger, piano tuner, music critic, session musician, music copyist, arts administrator, instrument repair technician, booking agent): U.S. Bureau of Labor Statistics *Occupational Outlook Handbook* entries for musicians, music directors and composers, and for musical instrument repairers and tuners; general descriptions in the builder's own words. CONFIRM wording against the handbook entries.
- A piano has more than two hundred strings: Grove Music Online "Piano" (about 230); stated as "more than two hundred".
- The piano tuner's day (times and minutes) and the clarinet player example are invented illustrations.

## Day 5: Listening Log
- Describing versus judging, evidence, and listening in rounds: general music-education practice (National Core Arts Standards, Responding); the wording is original.
- The chant is original and has no copyright source. The sample log and the three-round readings are invented examples.

## Standards named in the teacher notes
- National Core Arts Standards, Music (nationalartsstandards.org): MU:Cr1.1, MU:Re7.2, MU:Cn11.0 at the grades 6-8 level.
- Common Core State Standards, ELA Reading Informational Text RI.6.1, RI.7.1, RI.8.1 (corestandards.org).

## Art and fonts
- The cover and every page are drawn in code. No library art, no AI art and no instrument pictures are used.
- Fonts: Oswald and Source Sans 3, SIL Open Font License 1.1 (`tpt/fonts/`). Bravura (Steinberg Media Technologies GmbH), SIL Open Font License 1.1, for the dynamics signs.
"""


def build():
    os.makedirs(BUILD, exist_ok=True)
    for fn in os.listdir(BUILD):                      # no stale rasters or html: everything below is rebuilt from the current code and ACCENT
        if fn.endswith((".png", ".pdf", ".html", ".json", ".js")):
            os.remove(os.path.join(BUILD, fn))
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
    pdf_png(PDF, IX["b2"], "mock", 60 if LOW_RES else 100)
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}])  # second pass: PDF page 1 now finds mock.png
    sq = [write("cover.html", sq_doc(cover_body("mock.png"))), write("p1.html", preview_square_1(f"{SHOTS1[0]}.png")),
          write("p2.html", preview_square_2([f"{k}.png" for k in SHOTS2])),
          write("p3.html", preview_square_3([(f"{k}.png", PAGE_NAMES[k]) for k in SHOTS3]))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 1 if LOW_RES else 2}
            for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(SOURCES, "w") as f:
        f.write(SOURCES_TXT)
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(TOTAL), f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"built {PDF} ({TOTAL} pages), {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, SOURCES.md, tpt.json" + (" [LOW RES]" if LOW_RES else ""))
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


def count(html, needle):
    return html.count(needle)



def count(html, needle):
    return html.count(needle)


TRUTH = {"violin": "Strings", "viola": "Strings", "cello": "Strings", "double bass": "Strings", "flute": "Woodwinds", "oboe": "Woodwinds",
         "clarinet": "Woodwinds", "bassoon": "Woodwinds", "trumpet": "Brass", "trombone": "Brass", "French horn": "Brass", "tuba": "Brass",
         "timpani": "Percussion", "snare drum": "Percussion", "xylophone": "Percussion", "triangle": "Percussion"}


def verify_data():
    errs = []
    t = {r["n"]: norm(" ".join(r["paras"])).lower() for r in READINGS}
    # 1. instrument families
    if FAM_OF != TRUTH:
        errs.append("instrument-family table differs from the hand-written truth table")
    if sorted(W1A_ORDER) != sorted(TRUTH) or W1A_ORDER == sorted(TRUTH):
        errs.append("worksheet 1A must list the sixteen instruments once each, scrambled")
    for fam, ms in FAM_MEMBERS.items():
        for m in ms:
            if m.lower() not in t[1]:
                errs.append(f"Reading 1 does not name '{m}'")
    for names, ans in ODD_ROWS:
        fams = [TRUTH[x] for x in names]
        if len(names) != 4 or sorted(fams.count(f) for f in set(fams)) != [1, 3] or TRUTH[ans] != [f for f in set(fams) if fams.count(f) == 1][0]:
            errs.append(f"odd-one-out row {names}: needs three of one family and one other, and the answer must be the odd one")
    if sorted(FAM_BANK) != sorted(FAMILIES) or FAM_BANK == FAMILIES:
        errs.append("family bank must be a scrambled permutation")
    if sorted(f for _, f in HOW_SOUND) != sorted(FAMILIES):
        errs.append("how-sound rows must cover each family once")
    if ROSTER_TOT != {"Strings": 27, "Woodwinds": 10, "Brass": 11, "Percussion": 4} or ROSTER_ALL != 52 or ROSTER_BIG != "Strings":
        errs.append(f"roster totals changed: {ROSTER_TOT}")
    if sorted(STRING_SHOW) != sorted(STRING_LOW) or STRING_SHOW == STRING_LOW or STRING_LOW != ["violin", "viola", "cello", "double bass"]:
        errs.append("string order data")
    if "in order from highest to lowest, the four are the violin, viola, cello and double bass" not in t[1]:
        errs.append("Reading 1 lacks the string order sentence")
    if len(set(FAM_SYM.values())) != 4 or "triangle" in FAM_SYM.values():
        errs.append("family symbols must be four different shapes, none called triangle (an instrument here)")
    # 2. tempo and dynamics
    if [w for w, _ in TEMPO] != ["largo", "adagio", "andante", "moderato", "allegro", "presto"]:
        errs.append("tempo order changed")
    for w, m in TEMPO:
        if f"{w} ({m})" not in t[2]:
            errs.append(f"Reading 2 lacks '{w} ({m})'")
    if [d[0] for d in DYN] != ["pp", "p", "mp", "mf", "f", "ff"]:
        errs.append("dynamics order changed")
    for mk, nm, mean in DYN:
        if f"({mk})" not in t[2] and f"written {mk}," not in t[2]:
            errs.append(f"Reading 2 lacks the marking {mk}")
        if nm.split()[-1] not in t[2]:
            errs.append(f"Reading 2 lacks the name {nm}")
    if "from softest to loudest, the six main dynamics are pp, p, mp, mf, f and ff" not in t[2]:
        errs.append("Reading 2 lacks the dynamics order sentence")
    for perm in (T2A_ORDER, T2A_SHOW, D2B_ORDER, D2B_SHOW):
        if sorted(perm) != list(range(6)) or perm == list(range(6)):
            errs.append("tempo/dynamics permutations must be scrambled")
    if sorted(T2B_SHOW) != sorted(w for w, _ in TEMPO) or T2B_SHOW == [w for w, _ in TEMPO]:
        errs.append("worksheet 2A part B words must be scrambled")
    if [(p[1]) for p in BPM_PROBS] != [60 // 60, 120 // 60 * 10, 90 * 30 // 60, 48 * 60 // 96]:
        errs.append(f"BPM answers changed: {[p[1] for p in BPM_PROBS]}")
    if sorted(CHANGE_BANK) != sorted(c[1] for c in CHANGE):
        errs.append("change bank must hold the four answers")
    if STRIP["tempo"] != [(1, "Moderato"), (5, "ritardando")] or STRIP["dyn"] != [(1, "p"), (4, "f"), (6, "pp")] or STRIP["cresc"] != (2, 3):
        errs.append("marking strip changed")
    # 3. form and road maps
    if sorted(FORM3A_ORDER) != list(range(5)) or FORM3A_ORDER == list(range(5)):
        errs.append("form words bank must be scrambled")
    if [m[1] for m in FORM_MATH] != [4 * 4, 8 + 3 * 8, (2 + 2) * 3]:
        errs.append("form math answers changed")
    for p in PIECES:
        if p["order"] != p["hand"]:
            errs.append(f"{p['name']}: interpreter gives {p['order']} but the hand-written order is {p['hand']}")
        if any(b < 1 or b > p["bars"] for b in p["start"] + p["end"]) or any(b > p["bars"] for b in p["volta"]):
            errs.append(f"{p['name']}: a sign sits outside the bars")
    for need in ("repeat sign", "first and second endings", "d.c. al fine", "phrase", "measure", "call and response", "theme and variations"):
        if need not in t[3]:
            errs.append(f"Reading 3 lacks '{need}'")
    # 4. jobs
    if sorted(JOB_ORDER) != list(range(8)) or JOB_ORDER == list(range(8)):
        errs.append("job description order must be scrambled")
    for job, what in JOBS:
        if what.lower() not in t[4] or job.lower() not in t[4]:
            errs.append(f"Reading 4 lacks the job '{job}' or its description")
    if sorted(CALL_BANK) != sorted(c[1] for c in CALLS) or any(c[1] not in [j[0] for j in JOBS] for c in CALLS) or len(set(c[1] for c in CALLS)) != 5:
        errs.append("situations: five different jobs from the reading, and the bank must hold exactly those")
    exp = [("8:30", "10:00"), ("10:00", "10:30"), ("10:30", "11:30"), ("11:30", "12:15"), ("12:15", "12:30"), ("12:30", "2:30"), ("2:30", "3:00"), ("3:00", "4:15")]
    if [(hhmm(s), hhmm(e)) for _, s, e, _, _ in TT] != exp or (TUNE_MIN, DRIVE_MIN, DAY_LEN) != (345, 75, 465):
        errs.append(f"piano tuner times changed: {[(hhmm(s), hhmm(e)) for _, s, e, _, _ in TT]}, {TUNE_MIN}, {DRIVE_MIN}, {DAY_LEN}")
    if "more than two hundred strings" not in t[4]:
        errs.append("Reading 4 lacks the piano string count")
    # 5. listening
    if len(CHANT) != 8 or sum(1 for _, d in STATE5 if d == "D") != 5 or sum(1 for _, d in STATE5 if d == "J") != 5:
        errs.append("chant needs 8 lines; Worksheet 5A needs five descriptions and five judgments")
    if (S5_FASTEST, S5_SOFTEST, S5_DIFF, S5_SUM) != (3, 1, 28, 82):
        errs.append("sample log answers changed")
    # 6. readings vs their questions
    for r in READINGS:
        txt = t[r["n"]]
        wc = len(txt.split())
        if not 150 <= wc <= 330:
            errs.append(f"Reading {r['n']} has {wc} words (want 150-330)")
        for w in r["words"]:
            if w.lower() not in txt:
                errs.append(f"Reading {r['n']}: listed word '{w}' not in the reading")
        for i, q in enumerate(r["qs"]):
            tag = f"Reading {r['n']} Q{i + 1}"
            if q["t"] == "mc":
                if len(q["c"]) != 4 or not 0 <= q["a"] < 4 or len(set(q["c"])) != 4:
                    errs.append(f"{tag}: needs 4 different choices and a valid answer")
            elif not q.get("sample"):
                errs.append(f"{tag}: no sample answer")
            if q.get("ev") and q["ev"].lower() not in txt:
                errs.append(f"{tag}: evidence '{q['ev']}' not in the reading")
        if sum(1 for q in r["qs"] if q["t"] == "mc") != 3 or len(r["qs"]) != 5:
            errs.append(f"Reading {r['n']}: expected 3 multiple choice and 2 short answer")
    # 7. lesson scripts: pacing adds up to the period stated
    for k, st in STEPS.items():
        if MIN_FULL[k] != PERIOD or MIN_SHORT[k] != CORE or not st[-1][1] or any(s[1] for s in st[:-1]) or st[-1][0] != 5:
            errs.append(f"day {k}: steps must add to {PERIOD} minutes ({CORE} without the one optional 5-minute last step); got {MIN_SHORT[k]}/{MIN_FULL[k]}")
        for s in st:
            for m in re.findall(r"page (\d+)", s[3]):
                if not 1 <= int(m) <= TOTAL:
                    errs.append(f"day {k}: step cites missing page {m}")
    if GAME1_TXT != "cello (1), trumpet (3), flute (2), timpani (4), tuba (3), viola (1), bassoon (2), triangle (4)":
        errs.append(f"finger game answers changed: {GAME1_TXT}")
    if len(PLAN) != len(set(PLAN)) or PLAN[0] != "cover" or PLAN[-1] != "terms" or TOTAL != 32:
        errs.append(f"plan order or total ({TOTAL})")
    covered = set()
    for _, a, b, _ in PARTS:
        covered |= set(PLAN[IX[a] - 1:IX[b]])
    if covered | {"cover"} != set(PLAN):
        errs.append(f"teacher table misses pages: {sorted(set(PLAN) - covered - {'cover'})}")
    # 8. drawn counts equal the data
    h = {k: render_page(k) for k in PLAN}
    if count(h["a1"], 'class="mc2"') != 16 or count(h["a1"], 'class="oddrow"') != 4 or count(h["a1"], "<span>") < 16:
        errs.append("worksheet 1A: items")
    if count(h["b1"], 'class="mc2"') != 4 or count(h["b1"], "<tr><td style='white-space:nowrap'>") != 4:
        errs.append("worksheet 1B: items")
    if count(h["a2"], 'class="mc2"') != 6 + 4 or count(h["a2"], 'class="bk"') != 6:
        errs.append("worksheet 2A: items")
    if count(h["b2"], 'class="mc2"') != 6 + 4 or count(h["b2"], 'class="bk"') != 6 or count(h["b2"], "<svg") < 3:
        errs.append("worksheet 2B: items")
    if count(h["a3"], 'class="mc2"') != 8 or count(h["a3"], 'class="bk"') != 5 or count(h["a3"], 'class="mc2" style="--mg:12pt"') != 3:
        errs.append("worksheet 3A: items")
    if count(h["b3"], 'class="rmb"') != 4 or count(h["b3"], "<svg") != 4:
        errs.append("worksheet 3B: four road maps needed")
    if count(h["a4"], 'class="mc2"') != 8 or count(h["a4"], 'class="bk"') != 8:
        errs.append("worksheet 4A: items")
    if count(h["b4"], "<tr><td style='width:20pt'>") != len(TT) or count(h["b4"], "Takes") != 1:
        errs.append("worksheet 4B: schedule rows")
    if count(h["a5"], 'class="mc2"') != 10 + 4 or count(h["a5"], "<tr><td><b>") != 3:
        errs.append("worksheet 5A: items")
    if count(h["b5"], "<tr><td style='width:50pt'>") != 3:
        errs.append("worksheet 5B: three log rows needed")
    if count(h["tix"], 'class="tk"') != 5:
        errs.append("exit tickets: five needed")
    for r in READINGS:
        k = f"r{r['n']}"
        if count(h[k], 'class="q"') != len(r["qs"]) or count(h[k], 'class="opts"') != 3 or count(h[k], "<i>") != len(r["words"]):
            errs.append(f"Reading {r['n']}: drawn questions/options/chips do not match the data")
        if f"{len(r['qs'])} questions" not in h[k]:
            errs.append(f"Reading {r['n']}: header count")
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
        if re.search(r"<img\b", tx) and k != "cover":
            errs.append(f"page {k} contains an image (everything is drawn in code)")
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
        tx = open(os.path.join(BUILD, hn)).read()
        for cap in re.findall(r'<div class="lbl"[^>]*>([^<]+)(?:<span>[^<]*</span>)?</div>', tx):
            if cap not in names:
                errs.append(f"{hn}: label '{cap}' is not a page name")
        if tx.count('class="swm"') != 1:
            errs.append(f"{hn}: expected exactly one PREVIEW watermark")
    cv = open(os.path.join(BUILD, "cover.html")).read()
    txt = re.sub(r"<[^>]+>", " ", cv)
    for need in ("5 days", f"{2 * len(READINGS)} worksheets", f"{TOTAL} pages", "Grades 6–8", PREP_CLAIM, "No tech", "MIDDLE SCHOOL MUSIC", "SUB PLANS", "SET 2",
                 "Instrument families", "Tempo and dynamics", "Form and road maps", "Music careers", "Listening log"):
        if need not in txt:
            errs.append(f"cover lacks '{need}'")
    if cv.count('class="cs"') != 5:
        errs.append("cover: five day strips needed")
    if not os.path.exists(os.path.join(BUILD, "mock.png")):
        errs.append("build/mock.png missing")
    return errs


def key_text_errors():
    """The answers printed in the PDF's key pages equal the checked data (read back with pdftotext -raw)."""
    errs = []
    flat = [norm(subprocess.run(["pdftotext", "-raw", "-f", str(i + 1), "-l", str(i + 1), PDF, "-"], capture_output=True, text=True, check=True).stdout)
            for i in range(TOTAL)]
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
    k1, k2, k3, k4, k5 = (flat[IX[f"k{k}"] - 1] for k in range(1, 6))
    for i, w in enumerate(W1A_ORDER):
        if f"{i + 1} {FAM_LETTER[TRUTH[w]]} {w} ({TRUTH[w]})" not in k1:
            errs.append(f"Key 1: instrument {w} not found")
    for i, (names, ans) in enumerate(ODD_ROWS):
        other = TRUTH[[x for x in names if x != ans][0]]
        if f"Odd {i + 1} {ans} others: {FAM_LETTER[other]}" not in k1:
            errs.append(f"Key 1: odd-one-out row {i + 1} not found")
    for i, (d, f) in enumerate(HOW_SOUND):
        if f"{i + 1} {FAM_LETTER[f]} {f}" not in k1:
            errs.append(f"Key 1: how-sound row {i + 1} not found")
    for f, tot in {"Strings": 27, "Woodwinds": 10, "Brass": 11, "Percussion": 4}.items():
        if f"{f} {tot} " not in k1:
            errs.append(f"Key 1: roster total {f} not found")
    if "Whole orchestra: 52 players. Largest family: Strings." not in k1:
        errs.append("Key 1: orchestra totals not found")
    for s, num in (("violin", 1), ("viola", 2), ("cello", 3), ("double bass", 4)):
        if f"{s} {num}" not in k1:
            errs.append(f"Key 1: string order for {s} not found")
    for i in range(6):
        j = T2A_SHOW[i]
        if f"{i + 1} {letter(T2A_ORDER.index(j))} {TEMPO[j][0]}" not in k2:
            errs.append(f"Key 2: tempo match {i + 1} not found")
        d = D2B_SHOW[i]
        if f"{i + 1} {letter(D2B_ORDER.index(d))} {DYN[d][0]} ({DYN[d][1]}): {DYN[d][2]}" not in k2:
            errs.append(f"Key 2: dynamics match {i + 1} not found")
    for w in T2B_SHOW:
        if f"{w} {[x for x, _ in TEMPO].index(w) + 1} " not in k2:
            errs.append(f"Key 2: tempo order for {w} not found")
    for i, ans in enumerate((1, 20, 45, 30)):
        if f"P{i + 1} {ans} " not in k2:
            errs.append(f"Key 2: BPM problem {i + 1} not found")
    for want in ("S1 Moderato", "S2 p: soft", "S3 gradually louder (crescendo)", "S4 f in bar 4", "S5 gradually slower (ritardando)", "S6 pp (bar 6)",
                 "C1 accelerando", "C2 ritardando", "C3 crescendo", "C4 decrescendo"):
        if want not in k2:
            errs.append(f"Key 2: '{want}' not found")
    for i, tm in enumerate(FORM_TERMS):
        if f"{i + 1} {letter(FORM3A_ORDER.index(i))} {tm[0]}" not in k3:
            errs.append(f"Key 3: form word {tm[0]} not found")
    for i, ans in enumerate((16, 32, 12)):
        if f"M{i + 1} {ans} " not in k3:
            errs.append(f"Key 3: measure math {i + 1} not found")
    for p in PIECES:
        if f"{p['name']} {len(p['hand'])} {' '.join(str(x) for x in p['hand'])}" not in k3:
            errs.append(f"Key 3: {p['name']} order not found")
    for i, j in enumerate(JOBS):
        if f"{i + 1} {JOB_ANS[j[0]]} {j[0]}" not in k4:
            errs.append(f"Key 4: job {j[0]} not found")
    for i, c in enumerate(CALLS):
        if f"Call {i + 1} {c[1]}" not in k4:
            errs.append(f"Key 4: situation {i + 1} not found")
    for i, (lab, s, e, m, kind) in enumerate(TT):
        if f"{i + 1} {hhmm(s)}–{hhmm(e)} {lab}" not in k4:
            errs.append(f"Key 4: schedule row {i + 1} not found")
    if "Tuning 345 minutes. Driving 75 minutes. First start to last end: 7 hours 45 minutes." not in k4:
        errs.append("Key 4: totals not found")
    for i, (s, d) in enumerate(STATE5):
        if f"{i + 1} {d} {s}" not in k5:
            errs.append(f"Key 5: sentence {i + 1} not found")
    for want in ("Fastest 3 round", "Softest 1 round", "Longer 28 seconds", "In all 82 seconds"):
        if want not in k5:
            errs.append(f"Key 5: '{want}' not found")
    return errs, flat


LAYOUT_JS_PLACEHOLDER = None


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
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON, SOURCES]:
        if not os.path.exists(p):
            errs.append(f"missing {os.path.relpath(p, HERE)}")
    if errs:
        return errs
    gen_t = os.path.getmtime(os.path.join(HERE, "gen.py"))
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON, SOURCES, os.path.join(BUILD, "mock.png")]:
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
    rd = PdfReader(PDF)
    if len(rd.pages[0].images) < 1:
        errs.append("PDF page 1: the cover mock-up image is missing (second render pass did not find build/mock.png)")
    prd = PdfReader(PREVIEW_PDF)
    if any(len(pp.images) for pp in prd.pages):
        errs.append("preview PDF pages should contain no images")
    ke, flat = key_text_errors()
    errs += ke
    for i, tx in enumerate(flat):
        if i > 0 and "Brian Lotze · Hudson Beat" not in tx:
            errs.append(f"page {i + 1}: footer missing")
        if i > 0 and not re.search(rf"Page {i + 1}(?! \d)", tx[-40:]):
            errs.append(f"page {i + 1}: page number in the footer is wrong")
    for r in READINGS:
        pgt = flat[IX[f"r{r['n']}"] - 1]
        low = pgt.lower()
        for i, q in enumerate(r["qs"]):
            if q.get("ev") and q["ev"].lower() not in low:
                errs.append(f"Reading {r['n']} page: evidence '{q['ev']}' not in the printed text")
            if norm(q["q"]).lower() not in low:
                errs.append(f"Reading {r['n']} page: question {i + 1} text missing")
        if f"Answer key on page {IX[f'k{r['n']}']}" not in pgt:
            errs.append(f"Reading {r['n']}: answer key reference missing")
    for k in range(1, 6):
        for w in "ab":
            if f"Answer key on page {IX[f'k{k}']}" not in flat[IX[f"{w}{k}"] - 1]:
                errs.append(f"worksheet {k}{w.upper()}: answer key reference missing")
        sp = flat[IX[f"s{k}"] - 1]
        mins = [int(x) for x in re.findall(r"(\d+) min\b", sp)]
        if sum(mins[1:]) != PERIOD:
            errs.append(f"day {k} script minutes add to {sum(mins[1:])}, not {PERIOD}")
        if f"{CORE} to {PERIOD} minutes" not in sp:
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
    if f"{PERIOD}-minute period" not in ov or f"minutes add up to {PERIOD}" not in ov:
        errs.append("overview: period length statement missing")
    if "pages 21–25" not in ov.replace("Answer keys are on pages", "pages") and f"pages {IX['k1']}–{IX['k5']}" not in ov:
        errs.append("overview: answer key page range missing")
    nb = flat[IX["note"] - 1]
    for k in range(1, 6):
        if f"pages {prange(f's{k}', f'b{k}')}" not in nb:
            errs.append(f"note-back form: day {k} page range wrong")
    tn = flat[1]
    for a, f, l, _ in PARTS:
        if prange(f, l) not in tn or a.split(":")[0].split(",")[0] not in tn:
            errs.append(f"teacher notes: '{a}' pages {prange(f, l)} not found")
    if f"{TOTAL} pages" not in tn or f"add up to {PERIOD} minutes" not in tn:
        errs.append("teacher notes: total page count or pacing statement missing")
    cov = flat[0]
    for w in ("INSIDE", f"{TOTAL} PAGES"):
        if w not in cov.upper():
            errs.append(f"PDF cover page lacks '{w}'")
    alltext = " ".join(flat).lower()
    for bad in BANNED:
        if re.search(rf"\b{bad}\b", alltext):
            errs.append(f"resource text mentions '{bad}'")
    if re.search(r"\bai\b", alltext):
        errs.append("resource text mentions AI")
    if "%" in alltext or re.search(r"\b(million|billion)\b", alltext):
        errs.append("resource text contains a statistic-like claim")
    for m in re.finditer(r"\b[Pp]ages? (\d+)(?:–(\d+))?(?: and (\d+))?", " ".join(flat[1:])):
        for g in m.groups():
            if g and not 1 <= int(g) <= TOTAL:
                errs.append(f"cross-reference to page {g} does not exist")
    ptxt = [PdfReader(PREVIEW_PDF).pages[i].extract_text() for i in range(len(PREVIEW_PICKS))]
    if sum("PREVIEW" in tx for tx in ptxt) != len(PREVIEW_PICKS):
        errs.append("preview PDF: watermark missing on some pages")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        if Image.open(p).size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000 (low-res build?)")
    tj = json.load(open(TPT_JSON))
    if tj["pages"] != len(rd.pages):
        errs.append("tpt.json pages != PDF pages")
    if tj["price"] != "8.00" or tj["license_price"] != "8.00" or not tj.get("tax_code"):
        errs.append("tpt.json price/license_price/tax_code")
    if tj["grades"] != ["6th-grade", "7th-grade", "8th-grade"]:
        errs.append("tpt.json grades must be 6th-8th")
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
        if not title.startswith("Middle School Music Sub Plans") or "Set 2" not in title:
            errs.append("title must start with 'Middle School Music Sub Plans' and say Set 2")
    m2 = re.search(r"^## 2\. Description\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m2:
        errs.append("UPLOAD.md: description block missing")
    else:
        d = m2.group(1)
        low = d.lower()
        if any(re.search(rf"\b{b}\b", low) for b in BANNED) or re.search(r"\bai\b", low):
            errs.append("UPLOAD.md: description uses a banned word")
        for need in (f"({TOTAL} pages", "leave a rating", "Follow the Hudson Beat store", "5 days", "(20 pages)", "(5 pages)",
                     f"{PERIOD} minutes each", f"add up to {PERIOD} minutes", f"{CORE} without the optional last step", "5 questions", "2 worksheets", "four road maps"):
            if need not in d:
                errs.append(f"UPLOAD.md: description lacks '{need}'")
        for k in range(1, 6):
            if LESSON_NAMES[k] not in d:
                errs.append(f"UPLOAD.md: description lacks day {k} name")
        if len(re.findall(r"^\d\. ", d, re.M)) != 5:
            errs.append("UPLOAD.md: description must list five days")
    for need in (f"${PRICE}", f"{TOTAL} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    for f in ("release", "uploaded", "QA.md"):
        if os.path.exists(os.path.join(HERE, f)):
            errs.append(f"{f} exists: not written by the builder")
    src = open(SOURCES).read()
    for need in ("Grove Music Online", "D.C. al Fine", "Bravura", "chant", "piano"):
        if need not in src:
            errs.append(f"SOURCES.md does not list '{need}'")
    errs += verify_prep_and_punct()
    errs += verify_images()
    errs += verify_layout()
    return errs


def verify_prep_and_punct():
    errs = []
    pat = re.compile(r"(?:about\s+)?(\d+|one|two|three|four|five|six|seven|eight|nine|ten|fifteen|twenty)\s+minutes?\s+(?:of\s+)?(?:prep|set.?up)|set.?up\s*\(\s*(?:about\s+)?(\d+)\s+minutes", re.I)
    words = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "fifteen": 15, "twenty": 20}
    texts = {"UPLOAD.md": open(UPLOAD).read(), "gen.py (previews/cover/notes)": open(__file__).read().replace("{PREP_TEXT}", PREP_TEXT)}
    import subprocess
    for pdf in (PDF, PREVIEW_PDF):
        texts[os.path.basename(pdf)] = subprocess.run(["pdftotext", pdf, "-"], capture_output=True, text=True).stdout
    found = []
    for name, t in texts.items():
        t = re.sub(r"\s+", " ", t)
        for m in pat.finditer(t):
            g = m.group(1) or m.group(2)
            found.append((name, int(g) if g.isdigit() else words[g.lower()]))
    if not any(n == "gen.py (previews/cover/notes)" for n, _ in found):
        errs.append("prep time: no mentions found in gen.py")
    if not any(n == PDF.rsplit("/", 1)[-1] for n, _ in found):
        errs.append("prep time: teacher notes mention not found in product PDF")
    for name, v in found:
        if v != PREP_MIN:
            errs.append(f"prep time: {name} says {v} minutes, expected {PREP_MIN}")
    for name, t in texts.items():
        if name.startswith("gen.py"):
            continue
        for bad in (".\u201d.", ".\"."):
            if bad in t:
                errs.append(f"{name}: double punctuation {bad!r}")
        if re.search(r"(?<![.\u2026])\.\.(?!\.)", t):
            errs.append(f"{name}: '..' found")
    return errs


def verify_no_prep_claim():
    """No zero-prep claim (any case, hyphen or space) in gen.py, UPLOAD.md, tpt.json, both PDFs or build HTML while PREP_MIN > 0; title length limit."""
    errs = []
    if len(LISTING_TITLE) > 80:
        errs.append(f"listing title is {len(LISTING_TITLE)} characters; the limit is 80")
    if PREP_MIN > 0:
        pat = re.compile(r"no[\s\-\u2010-\u2015]*prep", re.I)
        texts = {"gen.py": open(__file__).read(), "UPLOAD.md": open(UPLOAD).read(),
                 "tpt.json": open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tpt.json")).read()}
        for pdf in (PDF, PREVIEW_PDF):
            texts[os.path.basename(pdf)] = subprocess.run(["pdftotext", pdf, "-"], capture_output=True, text=True).stdout
        for hn in sorted(os.listdir(BUILD)):
            if hn.endswith(".html"):
                texts["build/" + hn] = open(os.path.join(BUILD, hn)).read()
        for name, t in texts.items():
            for m in pat.finditer(re.sub(r"<[^>]+>", " ", t) if name.startswith("build/") else t):
                errs.append(f"{name}: zero-prep claim ({m.group(0)!r}) while PREP_MIN={PREP_MIN}")
    return errs


def check():
    errs = verify_data() + verify_files() + verify_no_prep_claim()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs))
        sys.exit(1)
    print(f"CHECK OK: {NQ} questions in {len(READINGS)} readings, each tied to an evidence phrase found in its reading (data and printed PDF text); "
          f"answer keys read back from the PDF for {NQ} questions, 16 instruments, {len(ODD_ROWS)} odd-one-out rows, {len(TEMPO)} tempo words, {len(DYN)} dynamics, "
          f"{len(PIECES)} road maps (interpreter equals hand-written orders), {len(JOBS)} jobs, {len(CALLS)} situations, {len(TT)} schedule rows and {len(STATE5)} sentences; "
          f"5 days of {CORE}-{PERIOD} min (steps add to {PERIOD}, {CORE} without the optional step); {TOTAL} Letter pages, footers, page and key references ok; "
          f"PDF page 1 holds the mock-up image; fonts embedded; preview {len(PREVIEW_PICKS)} watermarked pages; images 2000x2000, edges ok; layout ok; tpt.json and UPLOAD.md ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
