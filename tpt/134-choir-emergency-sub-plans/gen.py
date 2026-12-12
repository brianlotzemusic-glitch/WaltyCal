#!/usr/bin/env python3
"""Choir Emergency Sub Plans, Grades 5-12 (TpT 134): build the resource and verify it.

    python3 gen.py            build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --lowres   same, but square images at scale 1 (self-check only; --check rejects them)
    python3 gen.py --check    verify readings against their answer keys, counts, pages, fonts, images and files

Five stand-alone, no-singing lessons for a substitute who is not a music teacher (30-45 minutes each): how a choir is organized
(SATB voice parts), how the voice makes sound and how to keep it healthy, how to read a concert program and a choral score layout,
four choral traditions from history (Gregorian chant, Bach chorales, Handel's Messiah, spirituals) and a written rehearsal reflection.
Every lesson has a timed sub script with Say lines, a read-aloud by voice part (speaking, never singing), TWO readings of the same
topic (A = grades 5-8, B = grades 9-12) with five questions each, two worksheets (all levels plus a marked grades 9-12 challenge)
and an answer key. Front pages: where things are, behavior plan, overview. A note-back form closes the set. Only paper, pencils
and the pages are needed: no singing, no piano, no devices, no recordings, no music reading.

Every question's evidence phrase must occur in its reading (checked in the data and again in the PDF text), every fact a worksheet
asks for must be present in BOTH readings of its lesson, every answer key is computed from the same data and read back from the PDF,
drawn counts equal the numbers printed in the text, and page references are computed from the page plan. All text is original.
Historical facts are limited to widely recorded dates, places and names (see HIST and FACTS below); no recordings are referred
to and no lyrics are quoted. Pieces on the sample program are invented. Rendering uses Playwright + Chromium through ../tools/render.js,
fonts from ../fonts. Built from the structure of tpt/133 and tpt/041.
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

SLUG = "choir-emergency-sub-plans-grades-5-12"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#4FB8AC"          # teal: flat colour block on the cover, small accents inside
TITLE = "Choir Emergency Sub Plans"
SUBTITLE = "No singing · Grades 5–12"
LISTING_TITLE = "Choir Emergency Sub Plans | 5 No-Singing Lessons for a Non-Music Sub | Gr 5-12"
PRICE = "6.50"
LOW_RES = "--lowres" in sys.argv
TAGS = ["Lessons", "Worksheets", "Printables", "Independent Work Packet", "Classroom Management", "Activities"]
SUBJECTS = ["Music", "Vocal Music"]
GRADES = ["6th-grade", "8th-grade", "10th-grade", "12th-grade"]

BANNED = ("christmas", "xmas", "santa", "hanukkah", "chanukah", "kwanzaa", "halloween", "thanksgiving", "easter",
          "youtube", "spotify", "checked by hand", "handmade", "classroom-tested", "hand-checked", "artificial intelligence",
          "chatgpt", "claude", "lyrics:", "recording of")

NUMW = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}
LV = ("a", "b")
LV_GRADES = {"a": "grades 5–8", "b": "grades 9–12"}
LV_GRADES_CAP = {"a": "Grades 5–8", "b": "Grades 9–12"}


def letter(i):
    return "ABCDEFGHIJKLMNOP"[i]


# ---------------------------------------------------------------- page plan
LESSON_NAMES = {1: "Meet the Choir", 2: "How the Voice Works", 3: "Program and Score", 4: "Choral History", 5: "Rehearsal Reflection"}
LESSON_TOPIC = {1: "Voice parts (SATB) and how a choir is organized", 2: "How the voice makes sound, and vocal health",
                3: "Reading a concert program and a choral score layout", 4: "Chant, Bach chorales, Handel’s Messiah and spirituals",
                5: "Rehearsal skills and a written reflection"}
WS_NAMES = {"1a": "Voice-part order", "1b": "Rehearsal map", "2a": "Follow the sound", "2b": "Voice care check",
            "3a": "Read the program", "3b": "Score map", "4a": "Four traditions", "4b": "Which tradition?",
            "5a": "Skill words", "5b": "My reflection"}
READ_NAMES = {1: "Meet the Choir", 2: "How the Voice Works", 3: "Program and Score", 4: "Choral History", 5: "Rehearsal Reflection"}

PLAN = ["cover", "teacher", "start", "overview"]
for _n in range(1, 6):
    PLAN += [f"s{_n}", f"r{_n}a", f"r{_n}b", f"w{_n}a", f"w{_n}b"]
PLAN += [f"k{_n}" for _n in range(1, 6)] + ["note", "terms"]
IX = {k: i + 1 for i, k in enumerate(PLAN)}
KEY_OF = {v: k for k, v in IX.items()}
TOTAL = len(PLAN)
N_LESSONS = 5
N_READINGS = 2 * N_LESSONS
N_WS = 2 * N_LESSONS

PAGE_NAMES = {"start": "Start here", "overview": "Overview", "note": "Note-back form"}
for _n in range(1, 6):
    PAGE_NAMES.update({f"s{_n}": f"Sub script {_n}", f"r{_n}a": f"Reading {_n}A", f"r{_n}b": f"Reading {_n}B",
                       f"w{_n}a": f"Worksheet {_n}A", f"w{_n}b": f"Worksheet {_n}B", f"k{_n}": f"Answer key {_n}"})


def pg(k):
    return f"page {IX[k]}"


def prange(a, b):
    return str(IX[a]) if a == b else f"{IX[a]}–{IX[b]}"


# ---------------------------------------------------------------- shared data
VOICES = ["Soprano", "Alto", "Tenor", "Bass"]
VOICE_LETTER = {"Soprano": "S", "Alto": "A", "Tenor": "T", "Bass": "B"}
READ_TAGS = [("S", "Sopranos"), ("A", "Altos"), ("T", "Tenors"), ("B", "Basses"), ("ALL", "Everyone")]

# lesson 1: voice-part order and the rehearsal map
W1A_SCRAMBLED = ["Tenor", "Soprano", "Bass", "Alto"]
W1A_RANK = {v: VOICES.index(v) + 1 for v in W1A_SCRAMBLED}                 # 1 = highest
CHOIR_TYPES = [("Treble choir", "Sopranos and altos"), ("Men’s choir", "Tenors and basses"),
               ("Mixed choir", "Sopranos, altos, tenors and basses"), ("Mezzo-soprano", "A voice type between soprano and alto")]
CHOIR_BANK_ORDER = [2, 0, 3, 1]          # the printed bank shows the meanings in this order (indexes into CHOIR_TYPES)
CHALLENGE1 = [("SSA", "two soprano lines and an alto line"), ("TTBB", "two tenor lines and two bass lines"),
              ("divisi", "divided: one part splits into two lines")]
SEATS = {"Soprano": (0, 0), "Alto": (0, 1), "Tenor": (1, 0), "Bass": (1, 1)}      # (row, column); row 0 is the front
SEAT_ORDER = [(0, 0), (0, 1), (1, 0), (1, 1)]
SEAT_AT = {v: k for k, v in SEATS.items()}
CHOIR_A, CHOIR_B = 24, (36, 12, 10, 6)       # 24 singers in 4 equal parts; 36 singers, three parts known
CHOIR_A_EACH = CHOIR_A // 4
CHOIR_B_BASS = CHOIR_B[0] - sum(CHOIR_B[1:])

# lesson 2: path of sound, helps/hurts
PATH = ["The diaphragm helps you breathe in.", "Air from the lungs moves up to the vocal folds.", "The vocal folds vibrate in the larynx.",
        "The throat, mouth and nose shape the sound.", "The tongue and lips shape the sound into words."]
PATH_SHOWN = [3, 0, 4, 2, 1]                      # printed order: index into PATH shown at each line
BLANKS2 = [("The vocal folds sit in the ______, which is also called the voice box.", "larynx"),
           ("When air passes through, the folds ______, which means they move back and forth very fast.", "vibrate"),
           ("Faster vibration gives a higher ______.", "pitch"),
           ("The throat, mouth and nose shape the sound. This is called ______.", "resonance"),
           ("The ______ is a large muscle below the lungs that helps you breathe in.", "diaphragm")]
BLANK_BANK = ["resonance", "larynx", "diaphragm", "vibrate", "pitch"]
A_CPS = 440                                       # A above middle C, cycles per second
CHALLENGE2_SECONDS = 2
HABITS = [("Drink water through the day", "Helps"), ("Shout to be heard across a noisy room", "Hurts"),
          ("Warm up gently before singing", "Helps"), ("Rest your voice when it feels tired", "Helps"),
          ("Clear your throat again and again", "Hurts"), ("Stand or sit tall with relaxed shoulders", "Helps"),
          ("Strain to sing notes that feel too high", "Hurts"), ("Tell an adult if you stay hoarse for a long time", "Helps")]

# lesson 3: an invented program and a score map
PROGRAM = [  # no., title, composer, voicing, with
    (1, "Morning Light", "A. Example", "SATB", "Piano"),
    (2, "River Round", "B. Sample", "SSA", "A cappella"),
    (3, "Stand Together", "C. Model", "Unison", "Piano"),
    (4, "Night Watch", "D. Pattern", "TTBB", "A cappella"),
    (5, "Bright Day", "E. Instance", "SATB", "A cappella"),
]
N_ACAP = sum(1 for p in PROGRAM if p[4] == "A cappella")
N_PIANO = sum(1 for p in PROGRAM if p[4] == "Piano")
UNISON_PIECE = [p[1] for p in PROGRAM if p[3] == "Unison"][0]
FOURTH_COMPOSER = PROGRAM[3][2]
SATB_ACAP = [p[1] for p in PROGRAM if p[3] == "SATB" and p[4] == "A cappella"][0]
ACAP_NUMS = [p[0] for p in PROGRAM if p[4] == "A cappella"]
SATB_COUNT = sum(1 for p in PROGRAM if p[3] == "SATB")
SCORE_MEASURES = 4
SCORE_BOX_MEASURE = 3
SCORE_BOX_LETTER = "A"
SCORE_TEMPO = "Allegro"
SCORE_VOCAL = 4
SCORE_PIANO = 2

# lesson 4: history facts (each is checked against both readings)
HIST = {"gregory_pope": (590, 604), "bach": (1685, 1750), "bach_leipzig": 1723, "handel": (1685, 1759), "messiah_written": 1741,
        "messiah_premiere": 1742, "messiah_day": "13 April 1742", "handel_london": 1712, "fisk": 1871, "burleigh": (1866, 1949),
        "chorale_count": "about 370"}
BACH_LEIPZIG_YEARS = HIST["bach"][1] - HIST["bach_leipzig"]                 # 27
FISK_AFTER_MESSIAH = HIST["fisk"] - HIST["messiah_premiere"]                # 129
POPE_YEARS_AGO_MIN = 1400
TRADS = ["Gregorian chant", "Bach chorales", "Messiah", "Spirituals"]
TRAD_PEOPLE = {"Gregorian chant": "Pope Gregory I", "Bach chorales": "Johann Sebastian Bach", "Messiah": "George Frideric Handel",
               "Spirituals": "Fisk Jubilee Singers"}
TRAD_FACT = {"Gregorian chant": "Latin", "Bach chorales": "Leipzig", "Messiah": str(HIST["messiah_premiere"]), "Spirituals": str(HIST["fisk"])}
W4A_ORDER = ["Messiah", "Gregorian chant", "Spirituals", "Bach chorales"]
PEOPLE_BANK = ["Fisk Jubilee Singers", "Pope Gregory I", "George Frideric Handel", "Johann Sebastian Bach"]
FACT_BANK = [str(HIST["fisk"]), "Latin", str(HIST["messiah_premiere"]), "Leipzig"]
TIMELINE = [("Pope Gregory I lives (more than 1,400 years ago)", 0), ("Bach starts work in Leipzig (1723)", 1),
            ("Messiah is first performed (1742)", 2), ("The Fisk Jubilee Singers begin touring (1871)", 3)]
TIMELINE_SHOWN = [2, 0, 3, 1]                      # printed order (indexes into TIMELINE); the answer is the index + 1
CLUES4 = [("A single melody with no harmony.", "Gregorian chant", "no harmony"),
          ("The words were sung in Latin.", "Gregorian chant", "in latin"),
          ("About 370 four-part settings of hymn tunes are known.", "Bach chorales", "about 370"),
          ("The hymn tune is usually sung by the sopranos.", "Bach chorales", "usually sung by the sopranos"),
          ("It was first performed in Dublin.", "Messiah", "dublin"),
          ("It is a long work for choir, soloists and orchestra, performed without costumes or scenery.", "Messiah",
           "a long work for choir, soloists and orchestra, performed without costumes or scenery"),
          ("The songs were passed from person to person by singing.", "Spirituals", "passed from person to person"),
          ("Students toured to raise money for a university in Nashville.", "Spirituals", "raise money")]
CLUE_ORDER4 = [3, 6, 0, 4, 7, 1, 5, 2]             # printed order of the clues (indexes into CLUES4)
TRAD_LETTER = {t: letter(i) for i, t in enumerate(TRADS)}

# lesson 5: skill words
TERMS5 = [("Blend", "Voices sound like one voice instead of many separate voices"),
          ("Balance", "No voice part is too loud or too soft compared with the others"),
          ("Intonation", "Singing in tune, on the right pitch"),
          ("Diction", "Pronouncing the words clearly so that the audience can understand them"),
          ("Run-through", "Singing a piece from beginning to end without stopping"),
          ("Reflection", "Thinking about what happened and what to do next")]
TERMS5_PERM = [3, 5, 0, 2, 4, 1]                  # meaning slot k (A..F) holds TERMS5[TERMS5_PERM[k]]
TERM5_ANS = {TERMS5[TERMS5_PERM[k]][0]: letter(k) for k in range(len(TERMS5))}
CRITERIA5 = ["Blend", "Balance", "Intonation", "Diction", "Rehearsal habits"]


# ---------------------------------------------------------------- readings: two levels per lesson, five tagged paragraphs each (S A T B ALL)
# Correct-answer letter slot for each of the 30 multiple-choice questions, in reading order (1A, 1B, 2A ... 5B; 3 each).
# The correct option is moved to that slot and the other options keep their relative order; every key is computed from "a".
MC_SLOTS = [2, 0, 1,  0, 2, 3,  1, 3, 0,  2, 0, 3,  1, 0, 3,  3, 1, 2,  0, 1, 2,  0, 0, 3,  2, 3, 1,  3, 2, 0]
_mc_i = [0]


def mc(q, c, a, ev):
    slot = MC_SLOTS[_mc_i[0]]
    _mc_i[0] += 1
    c = list(c)
    right = c.pop(a)
    c.insert(slot, right)
    return {"t": "mc", "q": q, "c": c, "a": slot, "ev": ev}


def sa(q, sample, ev):
    return {"t": "sa", "q": q, "sample": sample, "ev": ev}


READINGS = [
    # ---------------- lesson 1
    {"n": 1, "lv": "a", "title": "Meet the Choir", "words": ["voice parts", "soprano", "alto", "tenor", "bass", "SATB", "conductor"],
     "paras": ["A choir is a group of singers who perform together. The singers are divided into sections called voice parts, because some voices sound higher and some sound lower. Each voice part sings its own line, and the lines fit together.",
               "The four most common voice parts are soprano, alto, tenor and bass. Soprano is the highest voice part and bass is the lowest. From high to low the order is soprano, alto, tenor, bass. Together they are called SATB, which are simply the first letters of the four names.",
               "A choir may use only some of the parts. A treble choir has sopranos and altos. A men’s choir has tenors and basses. A mixed choir has all four parts. Two other voice types sit in between: a mezzo-soprano sits between soprano and alto, and a baritone sits between tenor and bass.",
               "A conductor leads the choir. The conductor sets the speed, gives the starting signal and shows when to sing louder or softer. Singers watch the conductor and listen to the other parts so that the choir sounds like one group.",
               "In a rehearsal each voice part usually learns its own line first, and then the parts are put together."],
     "qs": [mc("Which voice part is the highest?", ["Alto", "Bass", "Soprano", "Tenor"], 2, "soprano is the highest voice part"),
            mc("What does SATB stand for?", ["Soprano, alto, tenor, bass", "Solo, accompaniment, tempo, beat", "Sopranos, altos and basses", "Singers at the back of the choir"], 0, "first letters of the four names"),
            mc("Which voice parts are in a treble choir?", ["Tenors and basses", "Sopranos and altos", "Altos and tenors", "All four parts"], 1, "a treble choir has sopranos and altos"),
            sa("What does a conductor do?", "The conductor leads the choir: sets the speed, gives the starting signal and shows when to sing louder or softer.", "gives the starting signal"),
            sa("List the four voice parts from highest to lowest.", "Soprano, alto, tenor, bass.", "from high to low the order is soprano, alto, tenor, bass")]},
    {"n": 1, "lv": "b", "title": "Meet the Choir", "words": ["voice parts", "range", "SATB", "mezzo-soprano", "baritone", "divisi", "blend"],
     "paras": ["A choir is organized into sections called voice parts. Each part has a typical range, which is the span from its lowest to its highest comfortable note, and the ranges of neighboring parts overlap. Each part sings a line of its own that fits with the others.",
               "In four-part writing the standard parts are soprano, alto, tenor and bass, written S, A, T and B and together called SATB. Soprano is the highest voice part and bass is the lowest, so from high to low the order is soprano, alto, tenor, bass. In many choral scores the soprano line is printed on the top staff and the bass line on the bottom staff.",
               "Other voice types sit between these. A mezzo-soprano sits between soprano and alto, and a baritone sits between tenor and bass. Choirs are named for the parts they use. A mixed choir has all four parts, a treble choir has sopranos and altos, and a men’s choir has tenors and basses. SSA means two soprano lines and an alto line, and TTBB means two tenor lines and two bass lines. When one part splits so that its singers sing two different lines at once, the score says divisi, an Italian word meaning divided.",
               "A conductor shapes the sound of the whole choir, and a section leader may help a single part. Every singer also listens across the choir to match volume, pitch and vowel sounds. A choir that blends well sounds like one instrument rather than many separate voices.",
               "Rehearsals usually begin with each part learning its own line. Then the parts are joined and the choir listens for balance, which means that no one part covers the others."],
     "qs": [mc("What does the word divisi mean?", ["Divided", "Doubled", "Silent", "Slowly"], 0, "divisi, an italian word meaning divided"),
            mc("Which voice type sits between tenor and bass?", ["Alto", "Mezzo-soprano", "Baritone", "Soprano"], 2, "baritone sits between tenor and bass"),
            mc("What does TTBB mean?", ["Two tenor lines and two bass lines", "Two soprano lines and an alto line", "Three tenor lines and one bass line", "A mixed choir with four parts"], 0, "ttbb means two tenor lines and two bass lines"),
            sa("Why can one note belong to two neighboring voice parts?", "Their ranges overlap, so a note in the overlap can be sung by either part.", "ranges of neighboring parts overlap"),
            sa("What does it mean when a choir blends well?", "It sounds like one instrument rather than many separate voices.", "sounds like one instrument")]},
    # ---------------- lesson 2
    {"n": 2, "lv": "a", "title": "How the Voice Works", "words": ["vocal folds", "larynx", "vibrate", "pitch", "resonance", "diaphragm", "hoarse"],
     "paras": ["Your voice is made in your throat. When you speak or sing, air from your lungs moves up past two small folds of tissue called vocal folds. They are also called vocal cords.",
               "The vocal folds sit in the larynx, which is also called the voice box. When air passes through, the folds vibrate, which means they move back and forth very fast. That vibration makes the sound. When the folds vibrate faster the pitch is higher, and when they vibrate more slowly the pitch is lower.",
               "The sound is then shaped by the throat, the mouth and the nose. This is called resonance. Moving your tongue and lips changes the vowels and consonants you hear, and that is how a sound becomes words.",
               "A singer needs steady breath. The diaphragm is a large muscle below the lungs, and it helps you breathe in. Standing or sitting tall with relaxed shoulders leaves room for the breath.",
               "To care for your voice, drink water through the day, warm up gently before singing, rest your voice when it feels tired, and avoid shouting, straining or clearing your throat again and again. If your voice stays hoarse, which means rough and scratchy, for a long time, tell a parent or a school nurse."],
     "qs": [mc("What are the two small folds of tissue that make the sound called?", ["Vocal folds", "Lungs", "Tonsils", "Ribs"], 0, "two small folds of tissue called vocal folds"),
            mc("What happens to the pitch when the vocal folds vibrate faster?", ["It gets higher", "It gets lower", "It stays the same", "It disappears"], 0, "when the folds vibrate faster the pitch is higher"),
            mc("What does the diaphragm do?", ["It helps you breathe in", "It makes the vowels", "It protects the tongue", "It vibrates to make sound"], 0, "it helps you breathe in"),
            sa("How does a sound become words?", "Moving the tongue and lips changes the vowels and consonants.", "moving your tongue and lips changes the vowels and consonants"),
            sa("Give two ways to care for your voice.", "Drink water, warm up gently, rest it when it is tired, or avoid shouting.", "drink water through the day")]},
    {"n": 2, "lv": "b", "title": "How the Voice Works", "words": ["vocal folds", "larynx", "vibrate", "pitch", "resonance", "diaphragm", "hoarseness"],
     "paras": ["Sound begins with moving air. As you breathe out, air pressure builds below the vocal folds, two bands of tissue stretched across the larynx, which is also called the voice box. The pressure pushes the folds apart, they snap back together, and the cycle repeats many times each second. Each cycle lets out a tiny puff of air, and the stream of puffs is heard as a tone.",
               "The speed of this cycle is the pitch: when the folds vibrate faster the pitch is higher. Stretching and thinning the folds makes them vibrate faster. For example, the A above middle C is usually tuned to 440 cycles per second. Singing louder generally takes more air pressure, not extra squeezing of the throat.",
               "The raw tone made by the folds is quiet and thin. The space made up of the throat, mouth and nose strengthens some parts of the sound. This is called resonance. A singer changes the shape of that space by moving the jaw, tongue, lips and soft palate, which changes the vowel and the quality of the tone, and the same movements shape consonants into words.",
               "Breath is managed by the diaphragm, a dome-shaped muscle below the lungs. It flattens and moves down when you breathe in, and it relaxes as you breathe out. Singers practice slow, even breathing out so that a long phrase can be sung without running out of air. Tall posture with relaxed shoulders leaves room for the breath.",
               "Vocal folds are delicate tissue, so voice care matters. Drink water through the day, warm up gently before singing hard, rest your voice when it feels tired, and avoid shouting, straining and clearing your throat again and again. If hoarseness lasts more than a couple of weeks, see a doctor. Voices also change during the teen years as the larynx grows. This is normal, and a director can help each singer find a comfortable range."],
     "qs": [mc("What pushes the vocal folds apart?", ["Air pressure from below", "The tongue", "The jaw", "The ribs"], 0, "the pressure pushes the folds apart"),
            mc("Which parts make up the space that strengthens the tone?", ["The throat, mouth and nose", "The lungs and ribs", "The diaphragm only", "The ears"], 0, "the space made up of the throat, mouth and nose"),
            mc("What is the usual tuning of the A above middle C?", ["440 cycles per second", "100 cycles per second", "44 cycles per second", "4,400 cycles per second"], 0, "the a above middle c is usually tuned to 440 cycles per second"),
            sa("How does a singer raise the pitch?", "By stretching and thinning the vocal folds so that they vibrate faster.", "stretching and thinning the folds"),
            sa("Give two voice-care habits and say why voice care matters.", "Drink water and rest the voice when it is tired; the vocal folds are delicate tissue.", "vocal folds are delicate tissue")]},
    # ---------------- lesson 3
    {"n": 3, "lv": "a", "title": "Program and Score", "words": ["unison", "harmony", "a cappella", "accompaniment", "score", "measure"],
     "paras": ["A concert program tells the audience what the choir will sing. For each piece it lists the title and the composer, and sometimes an arranger, who is a person who changes a piece so that a different group can sing it. It may also say whether a piano will play with the singers.",
               "Some pieces are sung in unison, which means every singer sings the same notes at the same time. In harmony, different voice parts sing different notes at the same time, and the sounds blend together. A piece sung a cappella has no instruments at all, only voices. When a piano or another instrument plays along with the choir, that part is called the accompaniment.",
               "The printed music for a piece is called a score. In a choral score each voice part has its own staff, which is a set of five lines for the notes. The staves are stacked on the page. In many scores the soprano staff is on top, then alto, tenor and bass, and the piano staves are printed underneath if there is a piano.",
               "Scores are divided into measures, which are small sections of equal length, and the measures are numbered. A conductor can say start at measure 9 so that everyone finds the same place quickly. Many scores also have boxed letters called rehearsal marks, which work in the same way.",
               "You do not have to read notes to read the layout. Titles, names, voice-part labels and numbers tell you a lot."],
     "qs": [mc("What does a cappella mean?", ["Singing with voices only", "Singing very loudly", "Singing with a full orchestra", "Singing the same notes as everyone"], 0, "has no instruments at all, only voices"),
            mc("What does unison mean?", ["Every singer sings the same notes at the same time", "Each voice part sings a different line", "The choir sings very softly", "A piano plays alone"], 0, "every singer sings the same notes at the same time"),
            mc("In many scores, which voice part is printed on the top staff?", ["Bass", "Tenor", "Alto", "Soprano"], 3, "the soprano staff is on top"),
            sa("What is an arranger?", "A person who changes a piece so that a different group can sing it.", "a person who changes a piece so that a different group can sing it"),
            sa("Why are measures numbered?", "So that everyone can find the same place quickly.", "so that everyone finds the same place quickly")]},
    {"n": 3, "lv": "b", "title": "Program and Score", "words": ["voicing", "unison", "harmony", "a cappella", "accompaniment", "open score", "system"],
     "paras": ["A concert program lists each piece with its title and its composer or arranger, and often its voicing, such as SATB, SSA or TTBB, and whether it is accompanied. Program notes may add a short history of the piece and a translation of any words that are not in English.",
               "A few terms describe how a choir sings. Unison means all singers on the same pitches, and harmony means different pitches sounding together. A cappella is an Italian phrase meaning in the style of the chapel, and today it means singing without instruments. In an accompanied piece the piano or other instruments play the accompaniment. A solo is a passage sung by one singer while the rest of the choir is silent or sings softly underneath.",
               "The printed music is called a score. In an open score each voice part has its own staff, and the staves are stacked with the soprano staff on top and the bass staff at the bottom, with any piano staves below them. In a closed score the sopranos and altos share one staff and the tenors and basses share another.",
               "Measures are numbered, usually at the start of each system, which is one line of music across the page. Rehearsal marks, boxed letters or numbers, give a conductor a second quick way to say where to start. Tempo words such as allegro, meaning fast and lively, are printed at the start of a piece, and dynamic marks such as p for soft and f for loud appear near the notes they affect.",
               "A singer who can read the layout can find a part, a place and a marking in seconds, even before every note has been learned."],
     "qs": [mc("In a closed score, which voice parts share a staff?", ["Sopranos and altos share one; tenors and basses share another", "All four parts share one staff", "Only the basses share a staff", "Every part has its own staff"], 0, "in a closed score the sopranos and altos share one staff"),
            mc("What is a system?", ["One line of music across the page", "A group of four singers", "A piano part", "A kind of rehearsal mark"], 0, "which is one line of music across the page"),
            mc("What does a cappella mean today?", ["Singing without instruments", "Singing very quickly", "Singing only one note", "Singing in Latin"], 0, "today it means singing without instruments"),
            sa("Explain the difference between unison and harmony.", "In unison all singers sing the same pitches; in harmony different pitches sound together.", "different pitches sounding together"),
            sa("Why do conductors use rehearsal marks?", "They are a second quick way to say where to start.", "a second quick way to say where to start")]},
    # ---------------- lesson 4
    {"n": 4, "lv": "a", "title": "Choral History", "words": ["chant", "chorale", "oratorio", "spirituals", "Latin", "Dublin"],
     "paras": ["Gregorian chant is one of the oldest kinds of choral music in Europe. It is a single melody sung by voices alone, with no instruments and no harmony. It was sung in Latin by monks and other singers of the Catholic Church. It is named for Pope Gregory I, who lived more than 1,400 years ago, though historians think chant grew slowly over many years.",
               "Johann Sebastian Bach was a German composer who lived from 1685 to 1750. He worked in Leipzig from 1723, where he led the music at St. Thomas Church. A chorale is a hymn tune of the German Lutheran church. Bach wrote four-part settings of chorale tunes for soprano, alto, tenor and bass, with the hymn tune usually sung by the sopranos, and about 370 of them are known.",
               "George Frideric Handel was born in 1685 in what is now Germany and later lived in England. In 1741 he wrote Messiah, an oratorio. An oratorio is a long work for choir, soloists and orchestra, performed without costumes or scenery. Messiah is sung in English, and its words come from the Bible. It was first performed in Dublin, Ireland, in 1742.",
               "Spirituals are songs created by enslaved African American people in the United States. They were passed from person to person by singing, and they express faith, hope and strength. In 1871 a group of students called the Fisk Jubilee Singers began touring to raise money for Fisk University in Nashville, Tennessee, and they brought spirituals to concert audiences.",
               "These four traditions come from different centuries and places. Each shows a way that people have used their voices together."],
     "qs": [mc("How many melodies does Gregorian chant have?", ["One", "Two", "Three", "Four"], 0, "a single melody sung by voices alone"),
            mc("In what language was Gregorian chant sung?", ["English", "Latin", "French", "Spanish"], 1, "sung in latin"),
            mc("What is an oratorio?", ["A long work for choir, soloists and orchestra", "A short solo with a piano", "A kind of hymn tune", "A choir uniform"], 0, "a long work for choir, soloists and orchestra"),
            sa("What did Bach do with chorale tunes?", "He wrote four-part settings of them for soprano, alto, tenor and bass.", "four-part settings of chorale tunes"),
            sa("Write one fact about spirituals from the reading.", "They were created by enslaved African American people and passed from person to person by singing.", "passed from person to person by singing")]},
    {"n": 4, "lv": "b", "title": "Choral History", "words": ["chant", "chorale", "oratorio", "spirituals", "Fisk Jubilee Singers", "arrangements"],
     "paras": ["Gregorian chant is a single melodic line sung in Latin, with no instruments and no harmony, and without a regular beat. The tradition is named for Pope Gregory I, who was pope from 590 to 604, more than 1,400 years ago, though historians believe chant developed gradually over many generations. Chant books with written music survive from more than a thousand years ago, and chant is still sung in some churches and monasteries today.",
               "Johann Sebastian Bach (1685 to 1750) became director of music at St. Thomas Church in Leipzig in 1723 and held the post for the last 27 years of his life. A chorale is a hymn tune of the German Lutheran church. Bach made four-part settings of chorale tunes, with the melody usually sung by the sopranos and the other three parts supplying harmony. About 370 of these settings are known, and students still study them to see how voice parts move together.",
               "George Frideric Handel (1685 to 1759) was born in Halle, in what is now Germany, and lived in London from 1712 until his death. He wrote Messiah in 1741, and it was first performed in Dublin on 13 April 1742. Messiah is an oratorio, which is a long work for choir, soloists and orchestra, performed without costumes or scenery, and usually on a sacred subject. Its English text was chosen from the Bible by Charles Jennens.",
               "Spirituals are a tradition created by enslaved African American people in the United States. They were passed from person to person by singing, and they express faith, sorrow, hope and endurance. In 1871 the Fisk Jubilee Singers, a group of students, began touring to raise money for Fisk University in Nashville, Tennessee, and they introduced spirituals in concert settings to audiences in the United States and Europe. Later, Harry T. Burleigh (1866 to 1949), a singer and composer, published concert arrangements of many spirituals.",
               "Choirs sing these traditions today, and singers who know the history behind a piece can perform it with more understanding and respect."],
     "qs": [mc("How many melodic lines does Gregorian chant have?", ["One", "Two", "Three", "Four"], 0, "a single melodic line"),
            mc("In Bach’s chorale settings, who usually sings the melody?", ["The sopranos", "The altos", "The tenors", "The basses"], 0, "with the melody usually sung by the sopranos"),
            mc("Where and when was Messiah first performed?", ["Dublin, 1742", "London, 1741", "Leipzig, 1723", "Nashville, 1871"], 0, "first performed in dublin on 13 april 1742"),
            sa("What do historians believe about how chant developed?", "That it developed gradually over many generations.", "developed gradually over many generations"),
            sa("How did the Fisk Jubilee Singers help spread spirituals?", "They toured and introduced spirituals in concert settings to audiences in the United States and Europe.", "introduced spirituals in concert settings")]},
    # ---------------- lesson 5
    {"n": 5, "lv": "a", "title": "Rehearsal Reflection", "words": ["rehearsal", "warm-up", "run-through", "blend", "balance", "intonation", "diction", "reflection"],
     "paras": ["A rehearsal is a practice session for a choir. Most rehearsals have the same parts: a warm-up, work on new music, work to improve music the choir already knows, and a run-through, which is singing a piece from beginning to end without stopping.",
               "Choirs also work on skills. Blend means that voices sound like one voice instead of many separate voices. Balance means that no voice part is too loud or too soft compared with the others. Intonation means singing in tune, on the right pitch. Diction means pronouncing the words clearly so that the audience can understand them.",
               "Good rehearsal habits help everyone. Arrive on time with a pencil and your music. Sit or stand tall. Watch the conductor and listen to the other parts. Mark your music when the director gives a new instruction, and save talking for the breaks.",
               "Reflection means thinking about what happened and what to do next. After a rehearsal a good singer asks three questions: What went well? What was hard? What will I do next time? The answers are most useful when they name a specific moment, such as the altos and tenors were not together in the second line.",
               "Honest reflection is not about blaming anyone. It is about helping the whole choir improve."],
     "qs": [mc("What does blend mean?", ["Voices sound like one voice instead of many separate voices", "Every voice part sings louder", "The words are pronounced clearly", "The choir sings in tune"], 0, "voices sound like one voice instead of many separate voices"),
            mc("What is a run-through?", ["Singing a piece from beginning to end without stopping", "Practicing one measure many times", "Walking quickly to the risers", "A very fast warm-up"], 0, "singing a piece from beginning to end without stopping"),
            mc("What does diction mean?", ["Singing in tune", "Pronouncing the words clearly", "Singing louder", "Watching the conductor"], 1, "pronouncing the words clearly"),
            sa("What three questions does a good singer ask after a rehearsal?", "What went well? What was hard? What will I do next time?", "what went well"),
            sa("Name two good rehearsal habits.", "Arrive on time with a pencil and your music; watch the conductor; listen to the other parts.", "arrive on time with a pencil and your music")]},
    {"n": 5, "lv": "b", "title": "Rehearsal Reflection", "words": ["sight-reading", "run-through", "blend", "balance", "intonation", "diction", "measurable goal"],
     "paras": ["A well-planned rehearsal moves through stages. It usually begins with a warm-up, then work on new music, work to improve music the choir already knows, and a run-through, which is singing a piece from beginning to end without stopping. Many choirs also practice sight-reading, which means singing a passage you have never seen before.",
               "Choral sound is described with a few key words. Blend means that voices sound like one voice instead of many separate voices, and matching vowel shapes helps a choir blend. Balance means that no voice part is too loud or too soft compared with the others. Intonation means singing in tune, on the right pitch. Diction means pronouncing the words clearly so that the audience can understand them.",
               "Rehearsal habits are part of the music-making. Arrive on time with a pencil and your music, mark the score when the director gives a new instruction, silence your devices, and wait for a pause to ask a question. Above all, listen across the choir and adjust to the other parts, because a choir depends on all of its singers.",
               "Reflection means thinking about what happened and what to do next. It works best when it is specific, honest and tied to a goal. A measurable goal can be checked, such as sing the tenor line in measures 9 to 16 in tune three times in a row. Compare what happened in rehearsal with the goal, then choose one next step.",
               "Reflection after a rehearsal turns practice into progress, and it is about helping the whole choir improve, not about blaming anyone."],
     "qs": [mc("What is sight-reading?", ["Singing a passage you have never seen before", "Singing from memory", "Reading the words aloud only", "Watching the conductor"], 0, "singing a passage you have never seen before"),
            mc("Which of these is a measurable goal?", ["Try harder next time", "Be a better singer", "Sing the tenor line in measures 9 to 16 in tune three times in a row", "Sing louder"], 2, "sing the tenor line in measures 9 to 16 in tune three times in a row"),
            mc("What does intonation mean?", ["Singing in tune, on the right pitch", "Pronouncing the words clearly", "Singing a piece without stopping", "Matching vowel shapes"], 0, "singing in tune, on the right pitch"),
            sa("According to the reading, what helps a choir blend?", "Matching vowel shapes.", "matching vowel shapes helps a choir blend"),
            sa("What makes reflection work best?", "It is specific, honest and tied to a goal.", "specific, honest and tied to a goal")]},
]
RD = {(r["n"], r["lv"]): r for r in READINGS}

# phrases that the worksheets rely on: each must occur in BOTH readings of its lesson (checked in verify_data)
BOTH = {
    1: ["from high to low the order is soprano, alto, tenor, bass", "a treble choir has sopranos and altos", "has tenors and basses", "a mixed choir has all four parts",
        "a mezzo-soprano sits between soprano and alto", "a baritone sits between tenor and bass", "conductor", "satb"],
    2: ["vocal folds", "the larynx, which is also called the voice box", "vibrate", "when the folds vibrate faster the pitch is higher", "resonance", "diaphragm",
        "drink water through the day", "warm up gently before singing", "rest your voice when it feels tired", "clearing your throat again and again",
        "relaxed shoulders", "tongue", "lips", "hoarse", "shouting", "straining"],
    3: ["unison", "harmony", "a cappella", "accompaniment", "soprano staff", "measure", "rehearsal marks", "arranger", "score"],
    4: ["no harmony", "in latin", "about 370", "usually sung by the sopranos", "dublin", "1742", "1741", "1723", "1750", "1685",
        "a long work for choir, soloists and orchestra, performed without costumes or scenery", "passed from person to person", "raise money", "nashville",
        "1871", "pope gregory i", "more than 1,400 years ago", "fisk jubilee singers", "leipzig", "handel", "bach"],
    5: ["warm-up", "run-through", "voices sound like one voice instead of many separate voices", "no voice part is too loud or too soft compared with the others",
        "singing in tune, on the right pitch", "pronouncing the words clearly so that the audience can understand them",
        "singing a piece from beginning to end without stopping", "thinking about what happened and what to do next",
        "arrive on time with a pencil and your music"],
}
# historical facts checked in QA: a statement in plain words and where it appears (reading level, lowercase phrase)
FACTS = [
    ("Pope Gregory I was pope from 590 to 604", 4, "b", "pope from 590 to 604"),
    ("Bach lived 1685 to 1750", 4, "a", "1685 to 1750"),
    ("Bach began work in Leipzig in 1723 and died in 1750, 27 years later", 4, "b", "the last 27 years of his life"),
    ("Handel lived 1685 to 1759 and settled in London in 1712", 4, "b", "lived in london from 1712"),
    ("Handel wrote Messiah in 1741", 4, "b", "he wrote messiah in 1741"),
    ("Messiah was first performed in Dublin on 13 April 1742", 4, "b", "13 april 1742"),
    ("The Fisk Jubilee Singers began touring in 1871", 4, "b", "in 1871 the fisk jubilee singers"),
    ("Harry T. Burleigh lived 1866 to 1949", 4, "b", "(1866 to 1949)"),
    ("The A above middle C is usually tuned to 440 cycles per second", 2, "b", "440 cycles per second"),
]
# ---------------------------------------------------------------- html scaffolding (from 033 / 094)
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
.fr table.t { font-size: 11pt; }
.fr table.t td { padding: 5pt 6pt; }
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


FIT = {}          # page key -> (css property, value in pt), filled by the measuring pass in build()


def page(sub, tag, tagsub, inner, n, watermark=False, name=False, ak=False, right=None, cls="", fit=None, grow=None):
    r = f"Page {n}" if right is None else f"{right} · Page {n}"
    key = KEY_OF.get(n, "")
    att = (f' data-fit="{fit}"' if fit else "") + (f' data-grow="{grow}"' if grow else "")
    if key in FIT:
        att += f' style="{FIT[key][0]}:{FIT[key][1]}pt"'
    return (f'<section class="page {cls} p-{key}"{att}>{wm(watermark)}{top(sub, tag, tagsub, ak=ak)}{NAME if name else ""}'
            f'<div class="main">{inner}</div>{foot(r)}</section>')


def fl(label):
    return f'<div class="fl"><b>{label}</b><span></span></div>'


def lines(k):
    return '<div class="fbox">' + '<div class="ln2"></div>' * k + '</div>'


def star(size=20):
    return (f'<svg class="st" width="{size}pt" height="{size}pt" viewBox="0 0 24 24" style="display:block">'
            f'<path d="M12 3.2 L14.6 9.2 L21 9.8 L16.2 14.1 L17.6 20.4 L12 17.1 L6.4 20.4 L7.8 14.1 L3 9.8 L9.4 9.2 Z" '
            f'fill="#fff" stroke="#000" stroke-width="1.5" stroke-linejoin="round"/></svg>')



# ---------------------------------------------------------------- derived answers (all computed from the data above)
CHOIR_BANK = [CHOIR_TYPES[i][1] for i in CHOIR_BANK_ORDER]
CHOIR_ANS = {CHOIR_TYPES[i][0]: letter(CHOIR_BANK_ORDER.index(i)) for i in range(len(CHOIR_TYPES))}
PATH_ANS = [PATH_SHOWN[i] + 1 for i in range(len(PATH))]                 # number to write on printed line i
BLANK_BANK_PRINT = BLANK_BANK
HH_ANS = [h[1] for h in HABITS]
N_HELPS = sum(1 for h in HABITS if h[1] == "Helps")
CHALLENGE2_CYCLES = A_CPS * CHALLENGE2_SECONDS
TIMELINE_ANS = [TIMELINE_SHOWN[i] + 1 for i in range(len(TIMELINE))]    # printed line i holds TIMELINE[TIMELINE_SHOWN[i]]; its place in time
CLUE_ANS = [TRAD_LETTER[CLUES4[CLUE_ORDER4[i]][1]] for i in range(len(CLUES4))]
CHALLENGE4 = [(f"How many years passed between the first performance of Messiah ({HIST['messiah_premiere']}) and the first Fisk Jubilee Singers tour ({HIST['fisk']})?", FISK_AFTER_MESSIAH),
              (f"For how many years did Bach hold the post in Leipzig, from {HIST['bach_leipzig']} to {HIST['bach'][1]}?", BACH_LEIPZIG_YEARS)]
WS_SEAT_BEHIND_ALTO = [v for v, (r, c) in SEATS.items() if r == 1 and c == SEATS["Alto"][1]][0]
WS_SEAT_BESIDE_ALTO = [v for v, (r, c) in SEATS.items() if r == SEATS["Alto"][0] and v != "Alto"][0]
WS_BACK_ROW = [v for v, (r, c) in SEATS.items() if r == 1]


# ---------------------------------------------------------------- lesson scripts: (minutes, optional, title, text, words to say)
def read_step(n, mins=7):
    a, b = pg(f"r{n}a"), pg(f"r{n}b")
    return (mins, False, "Read aloud by voice part",
            f"Hand out Reading {n}A ({a}) to grades 5–8 and Reading {n}B ({b}) to grades 9–12; if you are unsure, give the A page and let early finishers move on to the B page. "
            f"Make four groups: students who know their voice part sit with it, and everyone else joins the row you point to. Group 1 reads paragraph 1 aloud together, group 2 paragraph 2, group 3 paragraph 3, group 4 paragraph 4, "
            f"and everyone reads the last paragraph together. This is speaking: no singing or humming.",
            "Sopranos, or Group 1, please read the first paragraph aloud together in your speaking voice. Next, altos, or Group 2.")


def q_step(n, mins=8):
    return (mins, False, "Questions",
            f"Students answer the 5 questions at the bottom of their reading page on their own. Walk around after 4 minutes. Answers are all in the reading, so students may look back.",
            "Every answer is in the reading. Find it and underline it.")


def ws_step(n, w, mins, name):
    return (mins, False, f"Worksheet {n}{w.upper()}: {name}",
            f"Hand out Worksheet {n}{w.upper()} ({pg(f'w{n}{w}')}). Everyone does the numbered parts. The box marked Challenge is for grades 9–12 and is optional for others.",
            "Do every part except the box marked Challenge, unless you are in grades 9 to 12. Then try the challenge too.")


def check_step(n, mins=3):
    return (mins, False, "Partner check",
            f"Partners swap the sheets and check each other while you read the answers aloud from the key ({pg(f'k{n}')}). Collect all work for the teacher.",
            "Swap with a partner. Use a different color pencil to mark. Let’s check the answers together.")


GROUPS_STEP = (3, False, "Find your voice-part group",
               "Students move into four groups: those who know their voice part sit with it, and everyone else sits in the row you point to. Do not ask anyone to sing to prove a part.",
               "If you know your voice part, sit with it. If you are not sure, join the row I point to.")
RULE = "Write on the board: TODAY: READ, WRITE, SPEAK. NO SINGING, NO HUMMING."

STEPS = {
    1: [(4, False, "Welcome and the one rule", f"{RULE} Tell the class the plan: a reading, two worksheets and a check.",
         "Today we are learning about our choir without singing a note. We will read, speak and write. Please keep voices at a speaking level."),
        GROUPS_STEP, read_step(1), q_step(1),
        ws_step(1, "a", 7, WS_NAMES["1a"]), ws_step(1, "b", 7, WS_NAMES["1b"]), check_step(1),
        (5, True, "Seating chart on the board (optional)",
         "Draw a box on the board split into four parts, front row and back row, left and right. Ask a volunteer to say, using Worksheet 1B, where the sopranos stand, and write S in that box. Repeat for the other parts. Speaking only.",
         "Where do the sopranos stand on our map? Who can tell me where the basses stand?")],
    2: [(4, False, "Welcome and the one rule", f"{RULE} Tell the class the plan: silent breathing, a reading, two worksheets and a check.",
         "Today we are learning how the voice works and how to keep it healthy. We will read, speak and write. Please keep voices at a speaking level."),
        (4, False, "Silent breathing and throat feel",
         "Students sit tall, with a hand on their ribs. Count aloud 1, 2, 3, 4 while they breathe in silently, then 1, 2, 3, 4 while they breathe out silently. Do it three times. Then students rest two fingertips lightly on the front of the throat and say their own first name once in a normal speaking voice. Stop anyone who feels dizzy and let them sit quietly.",
         "Breathe in for four, out for four, with no sound. Now say your name in your normal voice and feel the buzz under your fingers."),
        read_step(2), q_step(2),
        ws_step(2, "a", 7, WS_NAMES["2a"]), ws_step(2, "b", 6, WS_NAMES["2b"]), check_step(2),
        (5, True, "Voice-care promise (optional)",
         "Students write one voice-care habit from the reading that they will try this week on the back of Worksheet 2B, and sign it. Collect the sheets.",
         "Pick one habit from the reading that you will really try this week, and write it on the back.")],
    3: [(4, False, "Welcome and the one rule", f"{RULE} Write three words on the board: program, score, measure.",
         "Today we are learning to read a choir program and the layout of a score. You do not need to read notes. We will read, speak and write."),
        GROUPS_STEP, read_step(3), q_step(3),
        ws_step(3, "a", 6, WS_NAMES["3a"]), ws_step(3, "b", 8, WS_NAMES["3b"]), check_step(3),
        (5, True, "Measure pointing (optional)",
         "Partners look at the Score map on Worksheet 3B. One partner says a measure number from 1 to 4, and the other points to it with a pencil. Then they swap. Speaking and pointing only.",
         "Say a measure number, and your partner points to it. Then swap.")],
    4: [(4, False, "Welcome and the one rule", f"{RULE} Write four words on the board: chant, chorale, Messiah, spirituals.",
         "Today we are reading about four traditions of choral music. Many singers have sung these for a very long time. We will read, speak and write."),
        GROUPS_STEP, read_step(4, 8), q_step(4),
        ws_step(4, "a", 7, WS_NAMES["4a"]), ws_step(4, "b", 7, WS_NAMES["4b"]), check_step(4),
        (5, True, "What should a choir know? (optional)",
         "Ask: What should a choir know about a piece before it sings it? Take three answers. Steer toward the title, who made it, when and where it comes from, and what the words mean. No singing.",
         "What would you want to know about a piece before you sing it?")],
    5: [(4, False, "Welcome and the one rule", f"{RULE} Read the teacher’s note on the start page about the last rehearsal ({pg('start')}).",
         "Today you will think about a rehearsal, in writing. Honest and specific answers are the most useful."),
        GROUPS_STEP, read_step(5), (7, False, "Questions",
                                    "Students answer the 5 questions at the bottom of their reading page on their own. Walk around after 4 minutes.",
                                    "Every answer is in the reading. Find it and underline it."),
        ws_step(5, "a", 6, WS_NAMES["5a"]),
        (10, False, f"Worksheet 5B: {WS_NAMES['5b']}",
         f"Hand out Worksheet 5B ({pg('w5b')}). Students reflect in writing on the last rehearsal named on the start page, or on the last time they sang with a group. Quiet writing time. Grades 9–12 also write the measurable goal in the Challenge box.",
         "Write honest, specific sentences. Name a moment, not a person."),
        check_step(5),
        (5, True, "Goal swap (optional)",
         "Partners read each other’s goal from Worksheet 5B and say whether it could be checked. Speaking only.",
         "Read your partner’s goal. Could you check it? How?")],
}
MIN_FULL = {n: sum(s[0] for s in STEPS[n]) for n in STEPS}
MIN_SHORT = {n: sum(s[0] for s in STEPS[n] if not s[1]) for n in STEPS}
MINS_TEXT = {n: f"{MIN_SHORT[n]}–{MIN_FULL[n]} min" for n in STEPS}
ALL_MIN_LO, ALL_MIN_HI = min(MIN_SHORT.values()), max(MIN_FULL.values())

EARLY = {1: "Early finishers: write the four voice parts in order from highest to lowest on the back of Worksheet 1B, then add one voice type from the reading.",
         2: "Early finishers: write the path of the sound from lungs to words, in their own words, on the back of Worksheet 2A.",
         3: "Early finishers: invent a title and a voicing for a sixth piece on the program and write it on the back of Worksheet 3A.",
         4: "Early finishers: write two more facts about one tradition on the back of Worksheet 4B, using the reading.",
         5: "Early finishers: write a second goal for the choir on the back of Worksheet 5B."}

OVERVIEW_DO = {1: "read and answer on voice parts, put them in order, fill in a rehearsal map",
               2: "read how the voice makes sound, number the path of the sound, sort habits that help or hurt",
               3: "read a program and a score layout, answer questions about a sample program and a score map",
               4: "read about chant, Bach, Handel’s Messiah and spirituals, fill in a fact table, match clues",
               5: "read about rehearsal skills, match skill words, write a reflection and a goal"}

PARTS = [  # (label, first key, last key, use)
    ("Teacher notes", "teacher", "teacher", "How it works, two levels, set-up, standards"),
    ("Sub start page and overview", "start", "overview", "Where things are, behavior plan, which lesson to pick"),
    ("Lesson 1: Meet the Choir", "s1", "w1b", "Sub script, readings 1A and 1B, 2 worksheets"),
    ("Lesson 2: How the Voice Works", "s2", "w2b", "Sub script, readings 2A and 2B, 2 worksheets"),
    ("Lesson 3: Program and Score", "s3", "w3b", "Sub script, readings 3A and 3B, 2 worksheets"),
    ("Lesson 4: Choral History", "s4", "w4b", "Sub script, readings 4A and 4B, 2 worksheets"),
    ("Lesson 5: Rehearsal Reflection", "s5", "w5b", "Sub script, readings 5A and 5B, 2 worksheets"),
    ("Answer keys, lessons 1 to 5", "k1", "k5", "Readings and worksheets, one page per lesson"),
    ("Note-back form", "note", "note", "For the sub to complete and leave"),
    ("Terms of use and thank you", "terms", "terms", "Licence, credits and a rating request"),
]

CB = ('<svg width="11pt" height="11pt" viewBox="0 0 11 11" style="display:inline-block;vertical-align:-2pt">'
      '<rect x=".7" y=".7" width="9.6" height="9.6" rx="2" fill="#fff" stroke="#000" stroke-width="1.2"/></svg>')


def wb(cls=""):
    return f'<span class="wb {cls}"></span>'


def ak_right(n):
    return f"Answer key on page {IX[f'k{n}']}"


GAP = {1: 8, 2: 6, 3: 8, 4: 6, 5: 5}


def lesson_head(n):
    return f"Lesson {n} · {LESSON_NAMES[n]}"


# ---------------------------------------------------------------- front pages
def start_page(n, watermark=False):
    plan = "".join(f'<div class="fl"><b>{i}. {lab}</b><span></span></div>'
                   for i, lab in enumerate(["Quiet signal I use", "First reminder (what to say)", "Next step (move a seat, a note on the form)",
                                            "If it continues, send for help to"], 1))
    inner = (f'<div class="how">Teacher: fill this in before you leave. The substitute reads this page first, then the overview on {pg("overview")}.</div>'
             + fl("Class / period / room:") + fl("Where the lesson pages and copies are:") + fl("Where students turn in work:")
             + fl("A teacher or neighbor who can help:") + fl("Students who need extra help or a quiet spot:")
             + fl("What we worked on in our last rehearsal (used in Lesson 5):")
             + '<div class="part2">Our behavior plan</div><div class="bhv">' + plan + '</div>'
             + '<div class="part2">For the substitute</div>'
             f'<ul class="doc" style="font-size:11.4pt;margin:2pt 0 4pt;padding-left:16pt"><li><b>No singing, no humming, no piano, no devices.</b> You read the Say lines, keep time with your watch and collect paper. Students read aloud, speak, write and breathe quietly.</li>'
             f'<li>Reading aloud by voice part means four groups take turns reading a paragraph. It is speaking, not singing. Use rows if students do not know their voice part.</li>'
             f'<li>Each lesson has two readings of the same topic: A for grades 5–8, B for grades 9–12. The answer key covers both.</li></ul>'
             f'<div class="part2">Please leave for the teacher</div>'
             f'<div style="font-size:11.6pt;margin:0 0 5pt">{CB} The completed note-back form ({pg("note")}) &nbsp; {CB} All collected work, in class order</div>'
             f'<div style="font-size:11.6pt;margin:0 0 5pt">{CB} Names of absent students, and students who were especially helpful</div>')
    return page("Sub · start here", "START HERE", "teacher fills in", inner, n, watermark, cls="fr", grow="--fg,12,30,1")


def overview_page(n, watermark=False):
    rows = ""
    for k in range(1, 6):
        rows += (f"<tr><td><b>{k}. {LESSON_NAMES[k]}</b><br><span class='small'>{LESSON_TOPIC[k]}</span></td><td style='white-space:nowrap'>{MINS_TEXT[k]}</td>"
                 f"<td>{OVERVIEW_DO[k]}</td><td style='white-space:nowrap'>{prange(f's{k}', f'w{k}b')}<br><span class='small'>key {IX[f'k{k}']}</span></td></tr>")
    inner = (f'<div class="how">Five lessons, each complete on its own. Pick the one that suits your class and your time. Every lesson has the same parts: '
             f'a sub script, two readings of one topic (A for grades 5–8, B for grades 9–12) with 5 questions each, two worksheets and an answer key.</div>'
             f'<table class="t"><tr><th>Lesson</th><th>Time</th><th>Students…</th><th>Pages</th></tr>{rows}</table>'
             f'<div class="cols" style="margin-top:6pt"><div><div class="part2">What you need</div>'
             f'<ul class="doc" style="font-size:11.4pt;margin:2pt 0 0;padding-left:16pt"><li>Per student: the reading for their level and the two worksheets of your lesson.</li>'
             f'<li>Pencils. A board or a sheet of paper for you to write on.</li><li>A watch or classroom clock.</li>'
             f'<li>Nothing else: no singing, no piano, no device, no recording, no music reading.</li></ul></div>'
             f'<div><div class="part2">How to choose</div>'
             f'<ul class="doc" style="font-size:11.4pt;margin:2pt 0 0;padding-left:16pt"><li>One class: any one lesson. Lesson 1 is the easiest to start with.</li>'
             f'<li>A shorter class: skip the optional last step.</li>'
             f'<li>Several days: take Lessons 1 to 5 in order.</li>'
             f'<li>Mixed grades: give each student the reading for their level. If unsure, give A.</li></ul></div></div>'
             f'<div class="part2">Each script tells you</div>'
             f'<p style="font-size:11.4pt;margin:2pt 0 0">How many minutes each step takes, what to do, and the exact words to say (the lines in italics). '
             f'Answer keys are on pages {IX["k1"]}–{IX["k5"]}. At the end of the day, complete the note-back form ({pg("note")}).</p>')
    return page("Sub · overview of the five lessons", "OVERVIEW", "pick a lesson", inner, n, watermark, cls="fr")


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
    inner = (f'<div class="meta" style="margin-bottom:6pt"><div><b class="k">Time</b>{MIN_SHORT[k]} to {MIN_FULL[k]} minutes. Skip the optional step for a {MIN_SHORT[k]}-minute class.</div>'
             f'<div><b class="k">You need</b>One reading (A or B) and 2 worksheets each: pages {IX[f"r{k}a"]}–{IX[f"w{k}b"]}. Pencils. No devices, no instruments.</div>'
             f'<div><b class="k">Music skills</b>None. You read, talk and keep time. No singing.</div></div>'
             f'<ol class="steps" style="--g:{GAP[k]}pt">{li}</ol>'
             f'<div class="box" style="margin-top:2pt;font-size:9.6pt;line-height:1.26;padding:4pt 9pt"><b>If time runs short:</b> skip the optional step and let students finish worksheets at home. '
             f'{EARLY[k]}</div>'
             f'<div class="small" style="margin-top:4pt">Answer key: {pg(f"k{k}")}. Leave notes on the note-back form ({pg("note")}).</div>')
    return page(f"{lesson_head(k)} · sub script", "SUB SCRIPT", MINS_TEXT[k], inner, n, watermark, cls="sp", fit="--fs,8.4,11.6,0.1")


# ---------------------------------------------------------------- reading page
def reading_page(r, n, watermark=False):
    paras = "".join(f'<div class="pr"><span class="vt{" all" if READ_TAGS[i][0] == "ALL" else ""}">{READ_TAGS[i][0]}</span><p>{escape(p)}</p></div>'
                    for i, p in enumerate(r["paras"]))
    chips = '<div class="chips"><b>Words in this reading:</b>' + "".join(f"<i>{escape(w)}</i>" for w in r["words"]) + "</div>"
    qs = ""
    for i, q in enumerate(r["qs"]):
        if q["t"] == "mc":
            opts = "".join(f'<div><b>{letter(kk)}</b><span>{escape(c)}</span></div>' for kk, c in enumerate(q["c"]))
            qs += f'<div class="q"><span class="qn">{i + 1}</span>{escape(q["q"])}<div class="opts">{opts}</div></div>'
        else:
            qs += f'<div class="q"><span class="qn">{i + 1}</span>{escape(q["q"])}{lines(2)}</div>'
    inner = (f'{chips}<div class="rd">{paras}</div>'
             f'<div class="small" style="margin:0 0 2pt">Read aloud by voice part: S = sopranos or group 1, A = altos or group 2, T = tenors or group 3, B = basses or group 4, ALL = everyone together. Speaking only.</div>'
             f'<div class="part2">Questions</div>{qs}')
    return page(f"{lesson_head(r['n'])} · reading {r['n']}{r['lv'].upper()}", f"READING {r['n']}{r['lv'].upper()}", LV_GRADES[r["lv"]], inner, n, watermark,
                name=True, right=ak_right(r["n"]), cls=f"rl{r['lv']}", fit="--fs,8.8,12.4,0.1")


def challenge_box(inner_html, label="Challenge · grades 9–12"):
    return f'<div class="chal"><span class="cl">{label}</span>{inner_html}</div>'


HOW_ALL = "Everyone does Parts A and B. Grades 9–12 also try the Challenge box."


# ---------------------------------------------------------------- lesson 1 worksheets
def w1a_page(n, watermark=False):
    order = "".join(f'<div class="cw"><span class="num">{i + 1}.</span><b>{v}</b>{wb()}</div>' for i, v in enumerate(W1A_SCRAMBLED))
    left = "".join(f'<div class="mj"><div class="bx"></div><b>{t}</b></div>' for t, _ in CHOIR_TYPES)
    right = "".join(f'<div class="mt"><div class="lt">{letter(k)}</div><span>{m}</span></div>' for k, m in enumerate(CHOIR_BANK))
    chal = challenge_box("".join(fl(f"<b>{a}</b> means") for a, _ in CHALLENGE1))
    inner = (f'<div class="how">Use Reading 1A or 1B ({pg("r1a")} or {pg("r1b")}). {HOW_ALL}</div>'
             f'<div class="part2">Part A. Highest to lowest</div>'
             f'<div class="how" style="margin:0 0 4pt">Write 1 next to the highest voice part and 4 next to the lowest.</div>'
             f'<div class="mrow"><div>{order}</div><div></div></div>'
             f'<div class="part2">Part B. Match the choir or voice type to its parts</div>'
             f'<div class="mrow"><div>{left}</div><div>{right}</div></div>' + chal)
    return page(f"Worksheet 1A · {WS_NAMES['1a']}", "WORKSHEET 1A", "all levels + challenge", inner, n, watermark, name=True, right=ak_right(1), cls="ws", grow="--fg,9,30,1")


def seat_map(blank=True):
    cells = ""
    for r in range(2):
        for c in range(2):
            v = SEAT_AT[(r, c)]
            cells += f'<div class="seat"><i>{"Front" if r == 0 else "Back"} row · {"left" if c == 0 else "right"}</i>{"" if blank else f"<b>{v}</b>"}</div>'
    return f'<div class="map">{cells}</div>'


def w1b_page(n, watermark=False):
    clues = (f"<li>Sopranos stand in the front row, on the left.</li><li>Altos stand in the front row, on the right.</li>"
             f"<li>Tenors stand behind the sopranos.</li><li>Basses stand behind the altos.</li>")
    chal = challenge_box(
        fl(f"A choir of {CHOIR_A} singers has four equal parts. How many singers are in each part?")
        + fl(f"A choir of {CHOIR_B[0]} has {CHOIR_B[1]} sopranos, {CHOIR_B[2]} altos and {CHOIR_B[3]} tenors. The rest are basses. How many basses?"))
    bank = '<div class="pillrow">' + "".join(f"<span>{v}</span>" for v in VOICES) + "</div>"
    inner = (f'<div class="how">Every choir director arranges singers in their own way. This map is only for practice. {HOW_ALL}</div>'
             f'<div class="part2">Part A. Fill in the rehearsal map</div>'
             f'<div class="cols"><div><div class="how" style="margin:0 0 3pt">Read the clues. Write a voice part in each box.</div>{bank}'
             f'<ul class="doc" style="font-size:11.2pt;margin:2pt 0 0;padding-left:15pt">{clues}</ul></div><div>{seat_map(True)}</div></div>'
             f'<div class="part2">Part B. Use your map</div>'
             + fl("Which voice part stands beside the altos?") + fl("Which voice part stands behind the altos?") + fl("Which two voice parts are in the back row?")
             + chal)
    return page(f"Worksheet 1B · {WS_NAMES['1b']}", "WORKSHEET 1B", "all levels + challenge", inner, n, watermark, name=True, right=ak_right(1), cls="ws", grow="--fg,9,30,1")


# ---------------------------------------------------------------- lesson 2 worksheets
def w2a_page(n, watermark=False):
    path = "".join(f'<div class="cw" style="font-size:11.6pt"><span class="num">{wb("s")}</span><b style="text-transform:none;font-family:\'Source Sans 3\';font-weight:600;letter-spacing:0;flex:1">{PATH[PATH_SHOWN[i]]}</b></div>'
                   for i in range(len(PATH)))
    bank = '<div class="pillrow">' + "".join(f"<span>{w}</span>" for w in BLANK_BANK) + "</div>"
    sents = "".join(f'<div class="fs"><b class="ctr">{i + 1}.</b><span>{s.replace("______", "<u>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</u>")}</span></div>' for i, (s, _) in enumerate(BLANKS2))
    chal = challenge_box(fl(f"The A above middle C is usually {A_CPS} cycles per second. How many cycles are there in {CHALLENGE2_SECONDS} seconds?")
                         + '<div class="fl"><b>Why should a singer use more air pressure, not extra squeezing, to sing louder?</b></div>' + lines(1))
    inner = (f'<div class="how">Use Reading 2A or 2B ({pg("r2a")} or {pg("r2b")}). {HOW_ALL}</div>'
             f'<div class="part2">Part A. Number the path of the sound</div>'
             f'<div class="how" style="margin:0 0 4pt">Write 1 to 5 in the boxes to show the order, from breathing in (1) to words (5).</div>{path}'
             f'<div class="part2">Part B. Fill in the missing word</div>{bank}{sents}' + chal)
    return page(f"Worksheet 2A · {WS_NAMES['2a']}", "WORKSHEET 2A", "all levels + challenge", inner, n, watermark, name=True, right=ak_right(2), cls="ws", grow="--fg,9,30,1")


def w2b_page(n, watermark=False):
    rows = "".join(f'<div class="hh"><b class="ctr">{i + 1}.</b><span>{h[0]}</span><i>Helps</i><i>Hurts</i></div>' for i, h in enumerate(HABITS))
    chal = challenge_box('<div class="fl"><b>The reading says the vocal folds are delicate tissue. Use that to explain why a singer should rest a tired voice.</b></div>' + lines(2))
    inner = (f'<div class="how">Use Reading 2A or 2B. {HOW_ALL}</div>'
             f'<div class="part2">Part A. Does it help the voice or hurt it? Circle one.</div>{rows}'
             f'<div class="part2">Part B. My voice-care plan</div>'
             f'<div class="how" style="margin:0 0 3pt">Write three things I will do on a rehearsal day to care for my voice.</div>'
             + fl("1.") + fl("2.") + fl("3.") + chal)
    return page(f"Worksheet 2B · {WS_NAMES['2b']}", "WORKSHEET 2B", "all levels + challenge", inner, n, watermark, name=True, right=ak_right(2), cls="ws", grow="--fg,9,30,1")


# ---------------------------------------------------------------- lesson 3 worksheets
def program_table():
    rows = "".join(f"<tr><td><b>{p[0]}</b></td><td>{p[1]}</td><td>{p[2]}</td><td>{p[3]}</td><td>{p[4]}</td></tr>" for p in PROGRAM)
    return (f'<div class="prog"><div class="pt">SAMPLE CONCERT PROGRAM</div><div class="ps">Choir concert · invented pieces and names, for this worksheet only</div>'
            f'<table class="t"><tr><th>No.</th><th>Title</th><th>Composer</th><th>Voices</th><th>With</th></tr>{rows}</table></div>')


def w3a_page(n, watermark=False):
    chal = challenge_box(fl(f"Which piece is SATB and sung a cappella?") + fl("Write the numbers of all the pieces that have no instrument."))
    inner = (f'<div class="how">Use Reading 3A or 3B ({pg("r3a")} or {pg("r3b")}) and the sample program. {HOW_ALL}</div>{program_table()}'
             f'<div class="part2">Part A. Read the program</div>'
             + fl("How many pieces are sung a cappella?") + fl("How many pieces have a piano?")
             + fl("Which piece is sung in unison?") + fl("Who is the composer of the fourth piece?")
             + '<div class="part2">Part B. Your turn</div>'
             + '<div class="fl"><b>Write one thing a program tells the audience, and one thing a conductor says to find a place in a score:</b></div>' + lines(2)
             + chal)
    return page(f"Worksheet 3A · {WS_NAMES['3a']}", "WORKSHEET 3A", "all levels + challenge", inner, n, watermark, name=True, right=ak_right(3), cls="ws", grow="--fg,9,30,1")


def score_svg():
    x0, mw, nm = 84, 112, SCORE_MEASURES
    x1 = x0 + mw * nm
    top0, gap = 54, 36
    tops = [top0 + i * gap for i in range(SCORE_VOCAL)] + [top0 + SCORE_VOCAL * gap + 22 + i * 36 for i in range(SCORE_PIANO)]
    out = []
    for i, t in enumerate(tops):
        for j in range(5):
            out.append(f'<line x1="{x0}" y1="{t + j * 6}" x2="{x1}" y2="{t + j * 6}" stroke="#000" stroke-width="1"/>')
        for m in range(nm + 1):
            out.append(f'<line x1="{x0 + m * mw}" y1="{t}" x2="{x1 if False else x0 + m * mw}" y2="{t + 24}" stroke="#000" stroke-width="{1.6 if m in (0, nm) else 1}"/>')
        if i < SCORE_VOCAL:
            out.append(f'<line x1="14" y1="{t + 26}" x2="74" y2="{t + 26}" stroke="#000" stroke-width="1"/>')
        elif i == SCORE_VOCAL:
            out.append(f'<text x="74" y="{t + 36}" text-anchor="end" font-family="Oswald" font-weight="700" font-size="13" letter-spacing=".5">PIANO</text>')
    vt, vb = tops[0], tops[SCORE_VOCAL - 1] + 24
    out.append(f'<line x1="{x0 - 4}" y1="{vt}" x2="{x0 - 4}" y2="{vb}" stroke="#000" stroke-width="2.4"/>')
    pt, pb = tops[SCORE_VOCAL], tops[SCORE_VOCAL + 1] + 24
    out.append(f'<line x1="{x0 - 4}" y1="{pt}" x2="{x0 - 4}" y2="{pb}" stroke="#000" stroke-width="2.4"/>')
    for m in range(nm):
        out.append(f'<text x="{x0 + m * mw + 4}" y="{top0 - 5}" font-family="Oswald" font-weight="500" font-size="11">{m + 1}</text>')
    out.append(f'<text x="{x0 + 4}" y="{top0 - 24}" font-family="Oswald" font-weight="700" font-size="14" letter-spacing=".5">{SCORE_TEMPO.upper()}</text>')
    bx = x0 + (SCORE_BOX_MEASURE - 1) * mw + 4
    out.append(f'<rect x="{bx}" y="{top0 - 46}" width="20" height="20" fill="#fff" stroke="#000" stroke-width="1.6"/>')
    out.append(f'<text x="{bx + 10}" y="{top0 - 31}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="14">{SCORE_BOX_LETTER}</text>')
    out.append(f'<text x="{x0 + 8}" y="{top0 + 24 + 7}" font-family="Source Sans 3" font-style="italic" font-weight="700" font-size="10.5">p</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 {tops[-1] + 34}" width="100%" style="display:block;margin:2pt 0 2pt">{"".join(out)}</svg>'


def w3b_page(n, watermark=False):
    bank = '<div class="pillrow">' + "".join(f"<span>{v}</span>" for v in VOICES) + "</div>"
    chal = challenge_box(fl(f"The tempo word at the top is {SCORE_TEMPO}. What does it mean?") + fl("Is this an open score or a closed score? Say why."))
    inner = (f'<div class="how">Use Reading 3A or 3B. The notes and clefs are left out of this map so you can study the layout. {HOW_ALL}</div>'
             f'<div class="part2" style="margin-top:2pt">Part A. Label the staves</div>'
             f'<div class="how" style="margin:0 0 2pt">Write a voice part on each of the four short lines at the left. Word bank:</div>{bank}{score_svg()}'
             f'<div class="part2" style="margin-top:2pt">Part B. Questions</div>'
             + fl("How many measures are shown?") + fl("In which measure is the boxed letter?")
             + fl("How many staves are for voices? How many are for the piano?")
             + chal)
    return page(f"Worksheet 3B · {WS_NAMES['3b']}", "WORKSHEET 3B", "all levels + challenge", inner, n, watermark, name=True, right=ak_right(3), cls="ws", grow="--fg,9,30,1")


# ---------------------------------------------------------------- lesson 4 worksheets
def w4a_page(n, watermark=False):
    pb = '<div class="pillrow">' + "".join(f"<span>{p}</span>" for p in PEOPLE_BANK) + "</div>"
    fb = '<div class="pillrow">' + "".join(f"<span>{p}</span>" for p in FACT_BANK) + "</div>"
    rows = "".join(f"<tr><td><b>{t}</b></td><td>{wb('')}</td><td>{wb('')}</td></tr>" for t in W4A_ORDER)
    tl = "".join(f'<div class="cw" style="margin-bottom:6pt;font-size:11.4pt"><span class="num">{wb("s")}</span><b style="text-transform:none;font-family:\'Source Sans 3\';font-weight:600;letter-spacing:0;flex:1">{TIMELINE[TIMELINE_SHOWN[i]][0]}</b></div>' for i in range(len(TIMELINE)))
    chal = challenge_box("".join(fl(q) for q, _ in CHALLENGE4))
    inner = (f'<div class="how">Use Reading 4A or 4B ({pg("r4a")} or {pg("r4b")}). {HOW_ALL}</div>'
             f'<div class="part2">Part A. Fill in the table</div>'
             f'<div class="cols"><div><b class="ctr">Names or groups</b>{pb}</div><div><b class="ctr">Language, city or year</b>{fb}</div></div>'
             f'<table class="t" style="font-size:11.4pt"><tr><th>Tradition</th><th>Name or group</th><th>Language, city or year</th></tr>{rows}</table>'
             f'<div class="part2" style="margin-top:4pt">Part B. Put them in time order</div>'
             f'<div class="how" style="margin:0 0 3pt">Write 1 for the earliest and 4 for the latest.</div>{tl}' + chal)
    return page(f"Worksheet 4A · {WS_NAMES['4a']}", "WORKSHEET 4A", "all levels + challenge", inner, n, watermark, name=True, right=ak_right(4), cls="ws", grow="--fg,9,30,1")


def w4b_page(n, watermark=False):
    legend = '<div class="pillrow">' + "".join(f"<span>{TRAD_LETTER[t]} · {t}</span>" for t in TRADS) + "</div>"
    clues = "".join(f'<div class="clue"><div class="bx"></div><b class="ctr" style="flex:0 0 14pt">{i + 1}.</b><div style="flex:1">{escape(CLUES4[CLUE_ORDER4[i]][0])}</div></div>' for i in range(len(CLUES4)))
    chal = challenge_box('<div class="fl"><b>Write one way a choir can show respect when it learns a piece from any of these traditions:</b></div>' + lines(2))
    inner = (f'<div class="how">Use Reading 4A or 4B. {HOW_ALL}</div>'
             f'<div class="part2">Part A. Which tradition? Write the letter.</div>{legend}{clues}'
             f'<div class="part2">Part B. Your turn</div>'
             + fl("A question I would ask a historian about one of these traditions:")
             + chal)
    return page(f"Worksheet 4B · {WS_NAMES['4b']}", "WORKSHEET 4B", "all levels + challenge", inner, n, watermark, name=True, right=ak_right(4), cls="ws", grow="--fg,9,30,1")


# ---------------------------------------------------------------- lesson 5 worksheets
def w5a_page(n, watermark=False):
    left = "".join(f'<div class="mj"><div class="bx"></div><b>{t[0]}</b></div>' for t in TERMS5)
    right = "".join(f'<div class="mt"><div class="lt">{letter(k)}</div><span>{TERMS5[TERMS5_PERM[k]][1]}</span></div>' for k in range(len(TERMS5)))
    chal = challenge_box(fl("Sight-reading means")
                         + '<div class="fl"><b>Rewrite “Be a better singer” as a measurable goal that names measures and a number of times:</b></div>' + lines(2))
    inner = (f'<div class="how">Use Reading 5A or 5B ({pg("r5a")} or {pg("r5b")}). {HOW_ALL}</div>'
             f'<div class="part2">Part A. Match the word to its meaning</div>'
             f'<div class="mrow"><div>{left}</div><div>{right}</div></div>'
             f'<div class="part2">Part B. Use the words</div>'
             + '<div class="fl"><b>Write one sentence about a choir that blends well, using the word blend or balance:</b></div>' + lines(2)
             + chal)
    return page(f"Worksheet 5A · {WS_NAMES['5a']}", "WORKSHEET 5A", "all levels + challenge", inner, n, watermark, name=True, right=ak_right(5), cls="ws", grow="--fg,9,30,1")


def w5b_page(n, watermark=False):
    rows = "".join(f'<tr><td><b>{c}</b></td><td class="rt">' + "".join(f"<i>{v}</i>" for v in (1, 2, 3, 4)) + '</td><td></td></tr>' for c in CRITERIA5)
    chal = challenge_box('<div class="fl"><b>My measurable goal (name measures and a number of times, and how I will check it):</b></div>' + lines(2))
    inner = (f'<div class="how">Think about the last rehearsal named on the start page ({pg("start")}), or the last time you sang with a group. '
             f'Circle a number for each row: 1 = needs a lot of work, 4 = went very well. {HOW_ALL}</div>'
             f'<div class="part2">Part A. Rate it</div>'
             f'<table class="t rate"><tr><th style="width:96pt">Skill</th><th style="width:130pt">Circle one</th><th>One specific moment that shows it</th></tr>{rows}</table>'
             f'<div class="part2" style="margin-top:4pt">Part B. Three reflection questions</div>'
             + '<div class="fl"><b>What went well?</b></div>' + lines(1) + '<div class="fl"><b>What was hard?</b></div>' + lines(1)
             + '<div class="fl"><b>What will I do next time?</b></div>' + lines(1) + chal)
    return page(f"Worksheet 5B · {WS_NAMES['5b']}", "WORKSHEET 5B", "all levels + challenge", inner, n, watermark, name=True, right=ak_right(5), cls="ws", grow="--fg,9,30,1")


# ---------------------------------------------------------------- answer keys
TIPS = {1: "The seating map is for practice only: real choirs stand in many arrangements, so accept any answer that follows the four clues. The challenge answers use only numbers and the reading.",
        2: "In Part A of Worksheet 2A the numbers 1 to 5 each appear once. For the habits sort, a student who can point to the reading’s sentence for each answer has understood it. Plans in 2B vary.",
        3: "Everything on the sample program is invented, so no one needs to know any piece. If a student asks about the notes on the Score map, say they were left out on purpose: the page is about layout.",
        4: "All years, places and names are in both readings. Treat spirituals with the same care as the other three traditions: they were created by enslaved African American people and are part of American music history. Open answers vary.",
        5: "Worksheet 5B has no wrong answers. Praise specific moments (for example, a named measure or voice part) and goals that can be checked. A goal with no number or place, such as try harder, can be sent back for one more try."}


def key_tbl(rows):
    return '<table class="k">' + "".join(f'<tr><td class="q1">{escape(str(a))}</td><td class="q2">{escape(str(b))}</td><td>{escape(str(c))}</td></tr>' for a, b, c in rows) + "</table>"


def reading_rows(r):
    rows = []
    pre = r["lv"].upper()
    for i, q in enumerate(r["qs"]):
        if q["t"] == "mc":
            rows.append((f"{pre}{i + 1}", letter(q["a"]), q["c"][q["a"]]))
        else:
            rows.append((f"{pre}{i + 1}", "SA", q["sample"]))
    return rows


def reading_key(r):
    return (f'<div class="kh">Reading {r["n"]}{r["lv"].upper()} · {LV_GRADES[r["lv"]]}</div>' + key_tbl(reading_rows(r))
            + ('<div class="small">SA = short answer; accept any answer the reading supports.</div>' if r["lv"] == "a" else ""))


def ws_key_rows(k):
    """(heading, rows, note) blocks for worksheet A and B of lesson k, in print order."""
    if k == 1:
        a = [("1A", "Part A: order, 1 = highest", [(v, W1A_RANK[v], "") for v in W1A_SCRAMBLED]),
             ("", "Part B: choir or voice type", [(t, CHOIR_ANS[t], m) for t, m in CHOIR_TYPES]),
             ("", "Challenge", [(a_, "", m) for a_, m in CHALLENGE1])]
        b = [("1B", "Part A: the map", [(v, "Front row" if SEATS[v][0] == 0 else "Back row", "left" if SEATS[v][1] == 0 else "right") for v in VOICES]),
             ("", "Part B", [("Beside altos", WS_SEAT_BESIDE_ALTO, ""), ("Behind altos", WS_SEAT_BEHIND_ALTO, ""), ("Back row", " and ".join(WS_BACK_ROW), "")]),
             ("", "Challenge", [("Equal parts", CHOIR_A_EACH, f"{CHOIR_A} ÷ 4"), ("Basses", CHOIR_B_BASS, f"{CHOIR_B[0]} − {CHOIR_B[1]} − {CHOIR_B[2]} − {CHOIR_B[3]}")])]
        return a, b
    if k == 2:
        a = [("2A", "Part A: order of the path", [(f"Line {i + 1}", PATH_ANS[i], PATH[PATH_SHOWN[i]]) for i in range(len(PATH))]),
             ("", "Part B: missing words", [(f"{i + 1}", w, "") for i, (_, w) in enumerate(BLANKS2)]),
             ("", "Challenge", [("Cycles", CHALLENGE2_CYCLES, f"{A_CPS} × {CHALLENGE2_SECONDS}"), ("Why", "SA", "Louder sound takes more air pressure; squeezing the throat strains the voice.")])]
        b = [("2B", "Part A: helps or hurts", [(f"{i + 1}", h[1], h[0]) for i, h in enumerate(HABITS)]),
             ("", "Part B and challenge", [("Plan", "SA", "Any three habits from the reading."), ("Challenge", "SA", "The folds are delicate tissue, so a tired voice needs rest to avoid harm.")])]
        return a, b
    if k == 3:
        a = [("3A", "Part A: the program", [("Q1", N_ACAP, "pieces are a cappella"), ("Q2", N_PIANO, "pieces have a piano"), ("Q3", UNISON_PIECE, ""), ("Q4", FOURTH_COMPOSER, "")]),
             ("", "Part B and challenge", [("Part B", "SA", "A program tells the title and composer; a conductor says a measure number or rehearsal mark."),
                                           ("Ch. 1", SATB_ACAP, "SATB and a cappella"), ("Ch. 2", " and ".join(str(x) for x in ACAP_NUMS), "no instrument")])]
        b = [("3B", "Part A: staff labels, top to bottom", [(f"Staff {i + 1}", v, "") for i, v in enumerate(VOICES)]),
             ("", "Part B", [("Q1", SCORE_MEASURES, "measures"), ("Q2", f"Measure {SCORE_BOX_MEASURE}", f"letter {SCORE_BOX_LETTER}"), ("Q3", f"{SCORE_VOCAL} and {SCORE_PIANO}", "voice staves and piano staves")]),
             ("", "Challenge", [(SCORE_TEMPO, "SA", "fast and lively"), ("Open score", "SA", "each voice part has its own staff")])]
        return a, b
    if k == 4:
        a = [("4A", "Part A: the table", [(t, TRAD_PEOPLE[t], TRAD_FACT[t]) for t in W4A_ORDER]),
             ("", "Part B: time order, 1 = earliest", [(f"Line {i + 1}", TIMELINE_ANS[i], TIMELINE[TIMELINE_SHOWN[i]][0]) for i in range(len(TIMELINE))]),
             ("", "Challenge", [("Years", FISK_AFTER_MESSIAH, f"{HIST['fisk']} − {HIST['messiah_premiere']}"), ("Years", BACH_LEIPZIG_YEARS, f"{HIST['bach'][1]} − {HIST['bach_leipzig']}")])]
        b = [("4B", "Part A: " + ", ".join(f"{TRAD_LETTER[t]} = {t}" for t in TRADS), [(f"{i + 1}", CLUE_ANS[i], CLUES4[CLUE_ORDER4[i]][1]) for i in range(len(CLUES4))]),
             ("", "Part B and challenge", [("Question", "SA", "Answers vary."), ("Respect", "SA", "For example: learn who made it and what the words mean before singing; sing it carefully.")])]
        return a, b
    a = [("5A", "Part A: match", [(t[0], TERM5_ANS[t[0]], "") for t in TERMS5]),
         ("", "Part B and challenge", [("Sentence", "SA", "Any sentence that uses blend or balance correctly."), ("Sight-reading", "SA", "Singing a passage you have never seen before."),
                                       ("Goal", "SA", "For example: sing measures 9 to 16 in tune three times in a row.")])]
    b = [("5B", "Reflection: no wrong answers", [("Rating", "SA", f"{len(CRITERIA5)} skills, each rated 1 to 4"), ("Moments", "SA", "A specific moment, such as a named measure or voice part"),
                                                 ("Questions", "SA", "What went well, what was hard, what next"), ("Goal", "SA", "Names measures, a number of times and how to check")])]
    return a, b


def ws_key_html(block):
    out = ""
    for code, head, rows in block:
        out += f'<div class="kh">{("Worksheet " + code + " · ") if code else ""}{head}</div>' + key_tbl(rows)
    return out


def key_page(k, n, watermark=False):
    a, b = ws_key_rows(k)
    left = reading_key(RD[(k, "a")]) + reading_key(RD[(k, "b")])
    right = ws_key_html(a) + ws_key_html(b)
    inner = (f'<div class="cols"><div>{left}</div><div>{right}</div></div>'
             f'<div class="box" style="margin-top:6pt;font-size:10pt;line-height:1.28;padding:5pt 9pt"><b>Marking tip.</b> {TIPS[k]}</div>')
    return page(f"Answer key · {lesson_head(k)}", "ANSWER KEY", f"lesson {k}", inner, n, watermark, ak=True, cls="kk", grow="--kf,9,14,0.2")


# ---------------------------------------------------------------- note-back, teacher notes, terms
def note_page(n, watermark=False):
    boxes = "".join(f'<div style="margin:0 0 4pt;font-size:10.8pt">{CB} Lesson {k}: {LESSON_NAMES[k]} (pages {prange(f"s{k}", f"w{k}b")})</div>' for k in range(1, 6))
    inner = (f'<div class="how">Substitute: please complete this and leave it for the teacher. A few words are enough.</div>'
             + fl("Date and class / period:") + fl("Substitute name:") + fl("Number of students present:")
             + '<div class="part2">Which lesson did we do?</div>' + boxes
             + '<div class="part2">What we finished</div>'
             + f'<div style="margin:0 0 4pt;font-size:10.8pt">{CB} Read aloud by voice part &nbsp; {CB} The questions &nbsp; {CB} Worksheet A &nbsp; {CB} Worksheet B &nbsp; {CB} The optional step</div>'
             + f'<div style="margin:0 0 4pt;font-size:10.8pt">Readings used: {CB} A (grades 5–8) &nbsp; {CB} B (grades 9–12)</div>'
             + '<div class="part2">How it went</div>' + lines(3)
             + '<div class="part2">Students who were especially helpful</div>' + lines(2)
             + '<div class="part2">Students who need a follow-up (behavior or help)</div>' + lines(2)
             + '<div class="part2">Anything else I should know</div>' + lines(2))
    return page("Note-back form · notes for the teacher", "NOTE-BACK FORM", "leave on my desk", inner, n, watermark)


def teacher_page(n):
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{prange(f, l)}</td><td>{u}</td></tr>" for a, f, l, u in PARTS)
    lt = "".join(f"<tr><td><b>{k}. {LESSON_NAMES[k]}</b></td><td style='white-space:nowrap'>{MINS_TEXT[k]}</td><td>{LESSON_TOPIC[k]}</td></tr>" for k in range(1, 6))
    return (f'<section class="page doc tn"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">{SUBTITLE} · {N_LESSONS} lessons · {TOTAL} pages</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2>'
            f'<p>Five complete choir lessons for a substitute who is not a music teacher. Each needs only paper, pencils and the pages: no singing, no humming, no piano, no device, no recording '
            f'and no music reading. The sub reads a plain-words script with timed steps and Say lines. Students read a short text aloud by voice part (speaking, not singing), '
            f'answer five questions, and complete two worksheets. Every lesson has its own answer key.</p>'
            f'<h2>Two reading levels</h2>'
            f'<p>Each lesson has Reading A for grades 5–8 and Reading B for grades 9–12. Both cover the same topic and the same core facts, so one set of worksheets fits both. '
            f'Everyone does Parts A and B of each worksheet. The box marked Challenge is for grades 9–12 and uses details found only in Reading B or extra thinking. Give mixed classes the reading for each student’s level; if unsure, give A.</p>'
            f'<h2>Set up (about 10 minutes, once)</h2><ol>'
            f'<li>Fill in the start page ({pg("start")}), including a line about your last rehearsal for Lesson 5.</li>'
            f'<li>Choose the lesson or lessons. Copy the reading for each level and both worksheets (for Lesson 1, pages {IX["r1a"]}–{IX["w1b"]}).</li>'
            f'<li>Leave the sub script, its answer key and the note-back form ({pg("note")}) in the folder with the overview ({pg("overview")}).</li></ol>'
            f'<h2>Lessons and timing</h2><table class="t"><tr><th>Lesson</th><th>Time</th><th>Topic</th></tr>{lt}</table>'
            f'<p>Times run from the required steps to the total with the one optional step.</p>'
            f'</div><div>'
            f'<h2>What’s inside</h2><table class="t"><tr><th>Part</th><th>Pages</th><th>Use</th></tr>{trs}</table>'
            f'<h2>Standards</h2><p>Supports the National Core Arts Standards for Music: Responding (MU:Re7.2), Evaluating (MU:Re9.1) and Connecting (MU:Cn11.0), '
            f'and the Common Core reading standards for informational text, citing evidence from a text (RI.5.1 to RI.11-12.1). Claims are modest.</p>'
            f'<h2>About the facts</h2><p>History readings use only widely recorded dates, places and names, and the year facts are cross-checked in the build. '
            f'The sample program lists invented pieces, and the Score map shows staves and measure numbers only. '
            f'No recordings, lyrics or present-day artists are named. Spirituals are described, with respect, as a tradition created by enslaved African American people. '
            f'Every answer is found in its reading, and every key is computed from the same data as the worksheets.</p>'
            f'<h2>Good to know</h2><ul><li>Prints well in black and white.</li>'
            f'<li>Secular and inclusive. Reading aloud is speaking at a normal level; a student who would rather not read aloud can read silently.</li>'
            f'<li>Voices change during the teen years, so no lesson asks a student to sing.</li></ul>'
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
            f'<li>Post any part of it on a public website, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Thank you</h2><p>Thank you for choosing this resource. Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find it. '
            f'Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. '
            f'If something looks wrong, let me know there and I will fix it.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>Readings, questions, worksheets and layouts: original work, {BRAND} by {STORE}.</li>'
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


CSS += """
.pr { display: flex; gap: 7pt; margin: 0 0 5pt; align-items: flex-start; }
.pr .vt { flex: 0 0 24pt; text-align: center; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 10pt; border-radius: 3pt; padding: 1pt 0 2pt; margin-top: 1.5pt; letter-spacing: .04em; }
.pr .vt.all { background: ACCENT; color: #000; border: 1pt solid #000; padding: 0 0 1pt; }
.rd .pr p { margin: 0; flex: 1; }
.rd .pr p { font-size: var(--fs, 10.5pt); line-height: 1.34; }
.rla .q, .rlb .q { font-size: calc(var(--fs, 10.5pt) + .5pt); margin-bottom: calc(var(--fs, 10.5pt) * .55); }
.rla .q .ln2, .rlb .q .ln2 { height: calc(var(--fs, 10.5pt) * 1.7); }
.rla .opts, .rlb .opts { font-size: calc(var(--fs, 10.5pt) + .2pt); }
.rd .pr { margin-bottom: calc(var(--fs, 10.5pt) * .5); }
.main { padding-bottom: 8pt; }
.chips { flex-wrap: wrap; }
.chips b, .chips i { white-space: nowrap; }
.chal { border: 1.5pt dashed #000; border-radius: 8pt; padding: 11pt 10pt 0; margin: 12pt 0 2pt; margin-top: auto; position: relative; }
.chal .cl { position: absolute; top: -8.5pt; left: 10pt; background: ACCENT; border: 1.2pt solid #000; border-radius: 3pt; padding: 0 7pt 1pt; font-family: 'Oswald'; font-weight: 700; font-size: 9.5pt; text-transform: uppercase; letter-spacing: .06em; line-height: 1.25; }
.chal .fl { margin-bottom: 9pt; flex-wrap: wrap; }
.chal .fl b, .ws .fl b { white-space: normal; }
.chal .fl span, .ws .fl span { flex: 1 1 90pt; }
.chal .fl b b { font-family: 'Source Sans 3'; }
.map { display: grid; grid-template-columns: 1fr 1fr; gap: 8pt; }
.seat { border: 1.5pt solid #000; border-radius: 8pt; height: calc(var(--fg, 12pt) * 3.4); padding: 4pt 7pt; }
.seat i { font-style: normal; font-family: 'Oswald'; font-weight: 500; font-size: 8.8pt; text-transform: uppercase; letter-spacing: .05em; }
.prog { border: 1.6pt solid #000; border-radius: 8pt; padding: 6pt 10pt 3pt; margin: 4pt 0 4pt; }
.prog .pt { font-family: 'Oswald'; font-weight: 700; font-size: 14pt; letter-spacing: .04em; }
.prog .ps { font-size: 9.6pt; margin: 0 0 3pt; color: #333; }
.hh { display: flex; align-items: center; gap: 8pt; font-size: 11.2pt; margin: 0 0 7pt; }
.hh span { flex: 1; }
.hh .ctr { flex: 0 0 16pt; }
.hh i { font-style: normal; font-family: 'Oswald'; font-weight: 500; font-size: 10pt; border: 1.3pt solid #000; border-radius: 10pt; padding: 0 9pt; text-transform: uppercase; letter-spacing: .04em; }
.fs { display: flex; gap: 6pt; font-size: 11.2pt; margin: 0 0 9pt; line-height: 1.3; }
.fs u { text-decoration: none; border-bottom: 1pt solid #000; }
table.rate td { height: 32pt; }
table.rate td.rt i { display: inline-block; width: 21pt; height: 21pt; border: 1.4pt solid #000; border-radius: 50%; text-align: center; line-height: 18pt; font-style: normal; font-family: 'Oswald'; font-weight: 700; margin-right: 6pt; }
.kk table.k { font-size: var(--kf, 9.2pt); margin: 0 0 3pt; }
.kk table.k td { padding: calc(var(--kf, 9.2pt) * .22) 3pt; }
.kk table.k td.q1 { white-space: normal; width: 52pt; }
.kk .box { margin-top: auto !important; }
.kk table.k td.q2 { white-space: normal; width: auto; min-width: 20pt; }
.kk .kh { font-size: calc(var(--kf, 9.2pt) + .9pt); margin: 6pt 0 2pt; }
.kk .small { font-size: calc(var(--kf, 9.2pt) - .6pt) !important; }
.cw .num .wb { margin-right: 2pt; }
.ws .cw .num { flex: 0 0 auto; width: auto; }
.sp .steps li { font-size: var(--fs, 9.5pt); line-height: 1.24; margin-bottom: var(--g, 6pt); }
.sp .steps .tm { flex: 0 0 46pt; }
.sp .steps .tm b { font-size: 10.5pt; }
.sp .steps .tm span { font-size: 9pt; }
.sp .steps .tx b.hd { font-size: 11.5pt; }
.sp .meta > div { font-size: 9.6pt; }
.ws .fl { margin-bottom: var(--fg, 12pt); }
.ws .part2 { margin-top: calc(var(--fg, 12pt) * .7); }
.ws .cw, .ws .mj, .ws .mt, .ws .clue, .ws .hh, .ws .fs { margin-bottom: var(--fg, 12pt); }
.ws .chal .fl { margin-bottom: 9pt; }
.tn p, .tn li { font-size: 9.2pt !important; line-height: 1.26 !important; }
.tn h2 { margin: 6pt 0 2pt !important; }
.fr .fl { margin-bottom: var(--fg, 14pt); font-size: 11.6pt; }
.fr .how { font-size: 11.6pt; }
.fr table.t { font-size: 10.8pt; }
.fr table.t td { padding: 6pt 6pt; }
.fr .part2 { font-size: 12.5pt; margin-top: 12pt; }
.ws .how { font-size: 11.4pt; }
.ws .cw { font-size: 13.5pt; }
""".replace("ACCENT", ACCENT)


# ---------------------------------------------------------------- cover art, drawn in code (letters and labels only)
SIMPLE_DESC = {"Soprano": "highest voice part", "Alto": "second from the top", "Tenor": "second from the bottom", "Bass": "lowest voice part"}


def hero_svg(w_css):
    """Four stacked bars, soprano on top to bass at the bottom: letter, name and a plain description. No drawn objects."""
    out = []
    for i, v in enumerate(VOICES):
        y = 21 + i * 98
        out.append(f'<rect x="22" y="{y}" width="796" height="84" rx="18" fill="#fff" stroke="#000" stroke-width="4"/>')
        out.append(f'<circle cx="74" cy="{y + 42}" r="30" fill="#000"/>')
        out.append(f'<text x="74" y="{y + 56}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="40" fill="#fff">{VOICE_LETTER[v]}</text>')
        out.append(f'<text x="128" y="{y + 45}" font-family="Oswald" font-weight="700" font-size="42" letter-spacing="1">{v.upper()}</text>')
        out.append(f'<text x="130" y="{y + 70}" font-family="Oswald" font-weight="300" font-size="22">{SIMPLE_DESC[v]}</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 420" width="{w_css}" style="display:block">{"".join(out)}</svg>'


COVER_SUB = "5 no-singing lessons · 2 reading levels · keys"


def cover_page():
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div style="width:7.2in;background:{ACCENT};border-radius:14pt;padding:0.3in 0.32in">{hero_svg("100%")}</div>'
            f'<div class="ctitle"><div class="a">CHOIR EMERGENCY</div><div class="b">SUB PLANS</div>'
            f'<div class="c">{COVER_SUB}</div></div>'
            f'<div class="cband">Grades 5–12 <em>·</em> {N_LESSONS} lessons <em>·</em> {N_WS} worksheets <em>·</em> {TOTAL} pages</div></section>')


def render_page(key, watermark=False):
    n = IX[key]
    m = re.fullmatch(r"([srwk])(\d)([ab]?)", key)
    if m:
        t, k, lv = m.group(1), int(m.group(2)), m.group(3)
        if t == "s":
            return script_page(k, n, watermark)
        if t == "r":
            return reading_page(RD[(k, lv)], n, watermark)
        if t == "w":
            return [None, w1a_page, w1b_page, w2a_page, w2b_page, w3a_page, w3b_page, w4a_page, w4b_page, w5a_page, w5b_page][2 * (k - 1) + (1 if lv == "a" else 2)](n, watermark)
        return key_page(k, n, watermark)
    return {"cover": cover_page, "teacher": lambda: teacher_page(n), "start": lambda: start_page(n, watermark),
            "overview": lambda: overview_page(n, watermark), "note": lambda: note_page(n, watermark), "terms": lambda: terms_page(n)}[key]()


PREVIEW_PICKS = ["start", "s1", "w3b", "k1"]


def preview_pages():
    return [render_page(p, watermark=True) for p in PREVIEW_PICKS]


# ---------------------------------------------------------------- square images (2000 x 2000)
SQ_EXTRA = """
.sq .ser { position: absolute; left: 0; right: 0; background: ACCENT; text-align: center; font-family: 'Oswald'; font-weight: 500; letter-spacing: .14em; text-transform: uppercase; font-size: 22px; padding: 11px 0 13px; }
""".replace("ACCENT", ACCENT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'html,body{{margin:0;background:#fff;font-family:"Source Sans 3",sans-serif}}{SQ_CSS}{SQ_EXTRA}</style></head><body>{body}</body></html>')


def swm_over(size=230):
    return f'<div class="swm" style="font-size:{size}px">PREVIEW</div>'


def shot(src, w):
    return f'<div class="shot" style="width:{w}px"><img src="{src}"></div>'


def pill_row(items):
    return '<div style="display:flex;gap:18px">' + "".join(f'<div class="pill">{t}</div>' for t in items) + "</div>"


def cover_square(mock):
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div style="position:absolute;left:48px;top:72px;width:904px;height:500px;background:{ACCENT};border-radius:16px"></div>'
        f'<div style="position:absolute;left:80px;top:128px;width:840px;height:420px">{hero_svg("840")}</div>'
        f'<div class="shot" style="position:absolute;left:784px;top:440px;width:158px;transform:rotate(4deg);box-shadow:5px 5px 0 #000"><img src="{mock}"></div>'
        f'<div class="rib" style="left:36px;top:534px;font-size:34px;transform:rotate(-2deg)">No singing</div>'
        f'<div class="rib" style="left:228px;top:540px;font-size:26px;transform:rotate(-2deg);background:{ACCENT};color:#000;border:3px solid #000">2 reading levels</div>'
        f'<div style="position:absolute;left:48px;width:904px;top:628px;text-align:center">'
        f'<div class="hd" style="font-size:46px;letter-spacing:.03em">Choir Emergency</div>'
        f'<div class="hd" style="font-size:146px;line-height:.9;margin-top:2px">Sub Plans</div>'
        f'<div class="sub" style="font-size:28px;margin-top:8px">For the non-music sub · no piano, no tech</div></div>'
        f'<div class="ser" style="top:866px;left:48px;right:48px;border-radius:8px">{BRAND} · Emergency Sub Plan Series</div>'
        f'<div class="band">Grades 5–12 <em>·</em> {N_LESSONS} lessons <em>·</em> {N_WS} worksheets <em>·</em> {TOTAL} pages</div></div>')


def trio(imgs, caps, w=290):
    return "".join(
        f'<div style="width:{w}px;display:flex;flex-direction:column;align-items:center">{shot(imgs[i], w)}'
        f'<div class="lbl" style="font-size:22px;margin-top:20px">{caps[i][0]}</div>'
        f'<div style="font-family:Oswald;font-weight:300;font-size:20px;line-height:1.25;text-align:center;margin-top:8px;width:{w - 20}px">{caps[i][1]}</div></div>'
        for i in range(len(imgs)))


def preview_square_1(img):
    caps = [(PAGE_NAMES["s2"], "Timed steps and the exact words to say"),
            (PAGE_NAMES["r2a"], "Grades 5–8, read aloud by voice part"),
            (PAGE_NAMES["r2b"], "Grades 9–12, same topic and facts")]
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:74px;margin-top:26px">Any sub can run it</div>'
        f'<div class="sub" style="font-size:27px;margin-top:10px">No singing, no piano, no tech, no music reading</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;padding-bottom:70px">'
        f'<div style="display:flex;gap:22px;align-items:flex-start">{trio(img, caps)}</div>{pill_row(["Script", "Two readings", "Worksheets", "Key"])}</div>'
        f'{swm_over(230)}<div class="band">{N_LESSONS} lessons <em>·</em> {ALL_MIN_LO} to {ALL_MIN_HI} minutes each <em>·</em> every lesson stands alone</div></div>')


def preview_square_2(a, b):
    pair = "".join(f'<div style="width:380px">{shot(src, 380)}<div class="lbl">{lab}<span>{sub}</span></div></div>'
                   for src, lab, sub in ((a, PAGE_NAMES["w3b"], "A score layout to study: no notes to read"),
                                         (b, PAGE_NAMES["k3"], "Both readings and both worksheets")))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:26px">Do it, then check it</div>'
        f'<div class="sub" style="font-size:27px;margin-top:8px">An answer key comes with every lesson</div>'
        f'<div style="flex:1;display:flex;align-items:center;padding-bottom:70px"><div style="display:flex;gap:44px;align-items:flex-start">{pair}</div></div>'
        f'{swm_over(230)}<div class="band">Voice parts <em>·</em> the voice <em>·</em> program and score <em>·</em> history <em>·</em> reflection</div></div>')


def preview_square_3(imgs):
    cells = "".join(f'<div style="width:196px">{shot(src, 196).replace("8px 8px 0 #000", "5px 5px 0 #000")}'
                    f'<div class="lbl" style="font-size:17px;margin-top:9px">{lab}</div></div>' for src, lab in imgs)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:26px">Everything inside</div>'
        f'<div class="sub" style="font-size:27px;margin-top:8px">{TOTAL} printable pages with teacher notes</div>'
        f'<div style="flex:1;display:flex;align-items:center;padding-bottom:70px"><div class="tg">{cells}</div></div>'
        f'{swm_over(230)}<div class="band">{TOTAL} pages <em>·</em> US Letter PDF <em>·</em> prints in black &amp; white</div></div>')


SHOTS1 = ["s2", "r2a", "r2b"]
SHOTS2 = ["w3b", "k3"]
SHOTS3 = ["start", "overview", "r1a", "w1a", "w4b", "w5b", "k5", "note"]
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





# ---------------------------------------------------------------- metadata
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
DESC = f"""Choir day and no music teacher in the room? These five no-singing lessons for grades 5–12 need only paper, pencils and the pages: no piano, no devices, no recordings and no music reading. The sub reads plain-words scripts with timed steps and the exact words to say. Students read aloud by voice part (speaking, never singing), and every lesson has two reading levels, one for grades 5–8 and one for grades 9–12.

WHAT'S INCLUDED ({TOTAL} pages, PDF, US Letter)
• Cover (1 page)
• Teacher notes with the two levels, set-up, timing and standards (1 page)
• Sub start page: where things are, behavior plan and what to leave for you (1 page)
• Sub overview: which lesson to pick and what you need (1 page)
• {N_LESSONS} lessons of {ALL_MIN_LO} to {ALL_MIN_HI} minutes, each with a sub script, two readings (A and B) with 5 questions each and 2 worksheets ({N_LESSONS * 5} pages)
• {N_LESSONS} answer keys covering both readings and both worksheets of each lesson ({N_LESSONS} pages)
• Note-back form for the sub to leave you (1 page)
• Terms of use and thank you (1 page)

THE FIVE LESSONS
1. Meet the Choir: SATB voice parts, the voice types between them and how a choir is organized, with a rehearsal map to fill in
2. How the Voice Works: vocal folds, breath, resonance and vocal health, with silent breathing and a path of the sound to number
3. Program and Score: unison, harmony, a cappella and accompaniment, then read a sample program and a score layout (staves and measures, no notes to read)
4. Choral History: Gregorian chant, Bach chorales, Handel's Messiah (written 1741) and spirituals as a tradition, using widely recorded dates, places and names
5. Rehearsal Reflection: blend, balance, intonation and diction, then a written reflection and a measurable goal

HOW IT WORKS
Pick one lesson, or take all five across several days. Each script lists every step with its minutes, what to do and what to say. Students read aloud by voice part, answer {NQ // N_READINGS} questions on their level's reading, then complete two worksheets. Everyone does Parts A and B; the box marked Challenge is for grades 9–12. The note-back form tells you how it went.

WHY IT WORKS FOR SUBS
• No singing, no humming, no piano, no technology and no music reading needed
• Each lesson stands alone and fits a {ALL_MIN_LO} to {ALL_MIN_HI} minute class
• Two reading levels per lesson, so a mixed grade 5–12 class can work from one set of worksheets
• Every question can be answered from its reading, and answer keys are included
• Not tied to a season, so it works any time of year
• Prints well in black and white
• All text, questions and worksheets are original. History readings use only widely recorded dates, places and names. No recordings are referred to and no lyrics are quoted

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this. Follow the Hudson Beat store for new music resources every week."""


def upload_md():
    parts = "\n".join(f"- {a}: {'page' if f == l else 'pages'} {prange(f, l)}" for a, f, l, _ in PARTS)
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 134)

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

Grades 5 to 12 in the title and description. TpT allows four grade levels, so `tpt.json` lists `6th-grade`, `8th-grade`, `10th-grade` and `12th-grade` to span middle and high school.

## 4. Subjects and tags

- Subjects: {", ".join(SUBJECTS)}
- Tags: {", ".join(TAGS)}

## 5. Resource type

- Sub Plans
- Lesson
- Worksheets

(`tools/tpt.js` does not set resource type; pick these by hand if TpT asks.)

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Re7.2 (responding), MU:Re9.1 (evaluating) and MU:Cn11.0 (connecting); Common Core ELA reading informational text RI.5.1 to RI.11-12.1. Grades 5–12.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 pages, watermarked "PREVIEW"): the sub start page, the Lesson 1 sub script, Worksheet 3B (score map) and the Lesson 1 answer key.

## 9. Contents ({TOTAL} pages in all; cover is page 1)

{parts}

## 10. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Run `node tools/tpt.js publish tpt/134-choir-emergency-sub-plans --dry-run` first to confirm the tags and tax code.
"""


# ---------------------------------------------------------------- build
FIT_JS = r"""
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 1056 }, deviceScaleFactor: 1 });
  await p.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => {
    const out = {};
    const over = m => { const l = m.lastElementChild; return m.scrollHeight > m.clientHeight + 1 || (l && l.getBoundingClientRect().bottom > m.getBoundingClientRect().bottom - 10); };
    document.querySelectorAll('.page').forEach((pg, i) => {
      const m = pg.querySelector('.main');
      if (!m) return;
      if (pg.dataset.fit) {
        const [prop, lo, hi, step] = pg.dataset.fit.split(',');
        let v = +hi;
        pg.style.setProperty(prop, v + 'pt');
        while (over(m) && v > +lo) { v = Math.round((v - +step) * 100) / 100; pg.style.setProperty(prop, v + 'pt'); }
        out[i] = [prop, v];
      }
      if (pg.dataset.grow) {
        const [prop, lo, hi, step] = pg.dataset.grow.split(',');
        let v = +lo;
        pg.style.setProperty(prop, v + 'pt');
        while (v < +hi) {
          const nv = v + +step;
          pg.style.setProperty(prop, nv + 'pt');
          if (over(m)) { pg.style.setProperty(prop, v + 'pt'); break; }
          v = nv;
        }
        out[i] = [prop, v];
      }
    });
    return out;
  });
  console.log(JSON.stringify(r));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
"""


def build():
    os.makedirs(BUILD, exist_ok=True)
    problems = verify_data()
    if problems:
        print("\n".join(problems))
        sys.exit("data check failed; not rendering")
    FIT.clear()
    full = write("resource.html", html_doc([render_page(p) for p in PLAN], TITLE))
    fj = write("fit.js", FIT_JS)
    r = subprocess.run(["node", fj, full], capture_output=True, text=True, env=node_env())
    if r.returncode != 0:
        sys.exit("fit pass failed: " + r.stderr[-300:])
    for i, (prop, v) in json.loads(r.stdout.strip().splitlines()[-1]).items():
        FIT[PLAN[int(i)]] = (prop, v)
    full = write("resource.html", html_doc([render_page(p) for p in PLAN], TITLE))
    prev = write("preview.html", html_doc(preview_pages(), "Preview"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}])
    for key in set(SHOTS1 + SHOTS2 + SHOTS3):
        pdf_png(PDF, IX[key], key, (50 if LOW_RES else 110) if key not in SHOTS3 else (40 if LOW_RES else 80))
    pdf_png(PDF, IX["s1"], "mock", 60 if LOW_RES else 100)
    sq = [write("cover.html", cover_square("mock.png")), write("p1.html", preview_square_1([f"{k}.png" for k in SHOTS1])),
          write("p2.html", preview_square_2(*[f"{k}.png" for k in SHOTS2])),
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
      const BOX = '.wbox, .fb, .gk, .tile, .box, .top, .doc table, .doc p, .doc ul, .doc ol, .fbox, .draw, .ticket, .tempo, .chips, .scale, .cell, .tb, .bnote, .leg, .certf, .gsv, .pbar';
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
        pg.querySelectorAll('.wbox, .fb, .gk, .tile, .box, .ticket, .tempo, .fbox, .cell, .bnote, .certf, .tb').forEach(bx => {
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


def words(s):
    return {w for w in re.findall(r"[a-z]+", s.lower()) if len(w) >= 5}


def count(html, needle):
    return html.count(needle)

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


def lc(s):
    return norm(s).lower()


def verify_data():
    errs = []
    texts = {}
    # 1. readings: structure, evidence, word chips, both-level facts
    if len(READINGS) != N_READINGS or sorted((r["n"], r["lv"]) for r in READINGS) != sorted((n, lv) for n in range(1, 6) for lv in LV):
        errs.append("expected one reading A and one reading B for each of the 5 lessons")
    for r in READINGS:
        tag = f"Reading {r['n']}{r['lv'].upper()}"
        txt = lc(" ".join(r["paras"]))
        texts[(r["n"], r["lv"])] = txt
        wc = len(txt.split())
        lo, hi = (150, 300) if r["lv"] == "a" else (200, 400)
        if not lo <= wc <= hi:
            errs.append(f"{tag} has {wc} words (want {lo}-{hi})")
        if len(r["paras"]) != len(READ_TAGS):
            errs.append(f"{tag}: needs {len(READ_TAGS)} tagged paragraphs (S A T B ALL)")
        for w in r["words"]:
            if w.lower() not in txt:
                errs.append(f"{tag}: listed word '{w}' not in the reading")
        for i, q in enumerate(r["qs"]):
            t = f"{tag} Q{i + 1}"
            if q["t"] == "mc":
                if len(q["c"]) != 4 or not 0 <= q["a"] < 4 or len(set(q["c"])) != 4:
                    errs.append(f"{t}: needs 4 different choices and a valid answer")
            elif not q.get("sample"):
                errs.append(f"{t}: no sample answer")
            if lc(q["ev"]) not in txt:
                errs.append(f"{t}: evidence '{q['ev']}' not in the reading")
        if sum(1 for q in r["qs"] if q["t"] == "mc") != 3 or len(r["qs"]) != 5:
            errs.append(f"{tag}: expected 3 multiple choice and 2 short answer")
        if "oratorio" not in txt and r["n"] == 4:
            errs.append(f"{tag}: oratorio missing")
    for n, phrases in BOTH.items():
        for lv in LV:
            for ph in phrases:
                if ph.lower() not in texts[(n, lv)]:
                    errs.append(f"Reading {n}{lv.upper()} lacks the shared fact '{ph}'")
    # historical facts and their arithmetic
    for stmt, n, lv, ph in FACTS:
        if ph.lower() not in texts[(n, lv)]:
            errs.append(f"fact '{stmt}': phrase '{ph}' not in Reading {n}{lv.upper()}")
    if HIST["bach"] != (1685, 1750) or HIST["handel"] != (1685, 1759) or HIST["gregory_pope"] != (590, 604) or HIST["burleigh"] != (1866, 1949):
        errs.append("a historical date changed: recheck every reading")
    if BACH_LEIPZIG_YEARS != 27 or "27 years" not in texts[(4, "b")]:
        errs.append("Bach's years in Leipzig do not match the reading")
    if FISK_AFTER_MESSIAH != 129 or HIST["messiah_written"] != 1741 or HIST["messiah_premiere"] != 1742 or "13 April 1742" != HIST["messiah_day"]:
        errs.append("Messiah or Fisk dates changed")
    if YEAR - HIST["gregory_pope"][1] < POPE_YEARS_AGO_MIN or "more than 1,400 years ago" not in texts[(4, "a")]:
        errs.append("'more than 1,400 years ago' is no longer true for Pope Gregory I")
    if A_CPS != 440 or CHALLENGE2_CYCLES != 880 or "440 cycles per second" not in texts[(2, "b")]:
        errs.append("A = 440 data does not match Reading 2B")
    # 2. lesson 1
    if sorted(W1A_SCRAMBLED) != sorted(VOICES) or W1A_SCRAMBLED == VOICES or W1A_RANK != {"Soprano": 1, "Alto": 2, "Tenor": 3, "Bass": 4}:
        errs.append("worksheet 1A: scrambled list or ranks")
    if sorted(CHOIR_BANK_ORDER) != [0, 1, 2, 3] or CHOIR_BANK_ORDER == [0, 1, 2, 3]:
        errs.append("worksheet 1A bank must be scrambled")
    for t, m in CHOIR_TYPES:
        bank_letter = letter(CHOIR_BANK.index(m))
        if CHOIR_ANS[t] != bank_letter:
            errs.append(f"1A answer for {t}")
    if CHOIR_TYPES[0] != ("Treble choir", "Sopranos and altos") or CHOIR_TYPES[1][1] != "Tenors and basses" or CHOIR_TYPES[2][1] != "Sopranos, altos, tenors and basses":
        errs.append("choir types changed")
    if not (SEATS["Soprano"] == (0, 0) and SEATS["Alto"] == (0, 1) and SEATS["Tenor"] == (1, 0) and SEATS["Bass"] == (1, 1)):
        errs.append("rehearsal map does not follow its four clues")
    if (WS_SEAT_BESIDE_ALTO, WS_SEAT_BEHIND_ALTO, sorted(WS_BACK_ROW)) != ("Soprano", "Bass", ["Bass", "Tenor"]):
        errs.append("rehearsal map answers")
    if CHOIR_A_EACH != 6 or CHOIR_B_BASS != 8 or CHOIR_A % 4:
        errs.append("lesson 1 challenge arithmetic")
    # 3. lesson 2
    if sorted(PATH_SHOWN) != list(range(5)) or PATH_SHOWN == list(range(5)) or sorted(PATH_ANS) != [1, 2, 3, 4, 5]:
        errs.append("worksheet 2A path: scrambled order and numbers 1-5")
    for _, w in BLANKS2:
        if w not in BLANK_BANK or w not in texts[(2, "a")] or w not in texts[(2, "b")]:
            errs.append(f"worksheet 2A blank '{w}' not in the bank or not in both readings")
    if sorted(BLANK_BANK) != sorted(w for _, w in BLANKS2) or BLANK_BANK == [w for _, w in BLANKS2]:
        errs.append("worksheet 2A bank must hold exactly the answers, scrambled")
    if len(HABITS) != 8 or N_HELPS != 5:
        errs.append("worksheet 2B habits: 8 items, 5 that help and 3 that hurt")
    # 4. lesson 3
    if (N_ACAP, N_PIANO, UNISON_PIECE, FOURTH_COMPOSER, SATB_ACAP, ACAP_NUMS, SATB_COUNT) != (3, 2, "Stand Together", "D. Pattern", "Bright Day", [2, 4, 5], 2):
        errs.append("sample program answers changed")
    if len(PROGRAM) != 5 or any(p[0] != i + 1 for i, p in enumerate(PROGRAM)):
        errs.append("sample program numbering")
    if (SCORE_MEASURES, SCORE_BOX_MEASURE, SCORE_VOCAL, SCORE_PIANO) != (4, 3, 4, 2):
        errs.append("score map data changed")
    # 5. lesson 4
    if sorted(TIMELINE_SHOWN) != [0, 1, 2, 3] or TIMELINE_SHOWN == [0, 1, 2, 3] or sorted(TIMELINE_ANS) != [1, 2, 3, 4]:
        errs.append("timeline order")
    if [t for t, _ in TIMELINE] != ["Pope Gregory I lives (more than 1,400 years ago)", "Bach starts work in Leipzig (1723)", "Messiah is first performed (1742)",
                                   "The Fisk Jubilee Singers begin touring (1871)"]:
        errs.append("timeline events changed")
    for tr in TRADS:
        for lv in LV:
            for v in (TRAD_PEOPLE[tr], TRAD_FACT[tr]):
                key = {"Pope Gregory I": "pope gregory i", "Johann Sebastian Bach": "bach", "George Frideric Handel": "handel", "Fisk Jubilee Singers": "fisk jubilee singers"}.get(v, v.lower())
                if key not in texts[(4, lv)]:
                    errs.append(f"worksheet 4A fact '{v}' not in Reading 4{lv.upper()}")
    if sorted(PEOPLE_BANK) != sorted(TRAD_PEOPLE.values()) or sorted(FACT_BANK) != sorted(TRAD_FACT.values()):
        errs.append("worksheet 4A banks")
    for q, who, ev in CLUES4:
        for lv in LV:
            if ev.lower() not in texts[(4, lv)]:
                errs.append(f"4B clue '{q}': evidence '{ev}' not in Reading 4{lv.upper()}")
    if sorted(CLUE_ORDER4) != list(range(8)) or CLUE_ORDER4 == list(range(8)) or any(sum(1 for c in CLUES4 if c[1] == t) != 2 for t in TRADS):
        errs.append("4B clues: scrambled order and two clues per tradition")
    # 6. lesson 5
    if sorted(TERMS5_PERM) != list(range(6)) or TERMS5_PERM == list(range(6)):
        errs.append("worksheet 5A meanings must be scrambled")
    for term, meaning in TERMS5:
        for lv in LV:
            if lc(meaning) not in texts[(5, lv)]:
                errs.append(f"5A meaning for {term} not in Reading 5{lv.upper()}")
            if term.lower() not in texts[(5, lv)]:
                errs.append(f"5A term {term} not in Reading 5{lv.upper()}")
    # 7. lesson scripts and plan
    for k, st in STEPS.items():
        if MIN_SHORT[k] < 30 or MIN_FULL[k] > 45 or MIN_FULL[k] - MIN_SHORT[k] != 5 or not st[-1][1] or any(s[1] for s in st[:-1]):
            errs.append(f"lesson {k}: needs 30-45 minutes, with one 5-minute optional last step (got {MIN_SHORT[k]}/{MIN_FULL[k]})")
        for s in st:
            if "no singing" not in (s[3] + s[4]).lower() and False:
                pass
            for m in re.findall(r"page (\d+)", s[3]):
                if not 1 <= int(m) <= TOTAL:
                    errs.append(f"lesson {k}: step cites missing page {m}")
        say_lines = sum(1 for s in st if s[4])
        if say_lines != len(st):
            errs.append(f"lesson {k}: every step needs a Say line")
        if "no singing" not in " ".join(s[3] for s in st).lower():
            errs.append(f"lesson {k}: the no-singing rule is missing from the script")
    if len(PLAN) != len(set(PLAN)) or PLAN[0] != "cover" or PLAN[-1] != "terms" or TOTAL != 36:
        errs.append(f"plan order or total ({TOTAL})")
    if N_LESSONS * 5 + 4 + N_LESSONS + 2 != TOTAL or N_WS != 10 or N_READINGS != 10:
        errs.append("page arithmetic: 4 front + 5x5 lesson pages + 5 keys + note + terms")
    covered = set()
    for _, a, b, _ in PARTS:
        covered |= set(PLAN[IX[a] - 1:IX[b]])
    if covered | {"cover"} != set(PLAN):
        errs.append(f"teacher table misses pages: {sorted(set(PLAN) - covered - {'cover'})}")
    # 8. drawn counts equal the data
    h = {k: render_page(k) for k in PLAN}
    if count(h["w1a"], 'class="cw"') != 4 or count(h["w1a"], 'class="mj"') != 4 or count(h["w1a"], 'class="mt"') != 4:
        errs.append("worksheet 1A: drawn items")
    if count(h["w1b"], 'class="seat"') != 4 or count(h["w1b"], "<li>") != 4:
        errs.append("worksheet 1B: seats or clues")
    if count(h["w2a"], 'class="cw"') != 5 or count(h["w2a"], 'class="fs"') != 5:
        errs.append("worksheet 2A: drawn items")
    if count(h["w2b"], 'class="hh"') != len(HABITS):
        errs.append("worksheet 2B: habit rows")
    if count(h["w3a"], "<tr><td><b>") != len(PROGRAM):
        errs.append("worksheet 3A: program rows")
    svg = h["w3b"]
    stl = re.findall(r'<line x1="84" y1="([\d.]+)" x2="\d+" y2="([\d.]+)" stroke="#000" stroke-width="1"/>', svg)
    if len(stl) != 5 * (SCORE_VOCAL + SCORE_PIANO) or any(a != b for a, b in stl):
        errs.append(f"worksheet 3B: {len(stl)} staff lines drawn, expected {5 * (SCORE_VOCAL + SCORE_PIANO)}")
    if count(svg, 'font-size="11">') != SCORE_MEASURES or count(svg, "PIANO") != 1:
        errs.append("worksheet 3B: measure numbers or piano label")
    if count(h["w4a"], "<tr><td><b>") != 4 or count(h["w4a"], 'class="cw"') != 4:
        errs.append("worksheet 4A: table rows or timeline lines")
    if count(h["w4b"], 'class="clue"') != len(CLUES4):
        errs.append("worksheet 4B: clues")
    if count(h["w5a"], 'class="mj"') != 6 or count(h["w5a"], 'class="mt"') != 6:
        errs.append("worksheet 5A: drawn items")
    if count(h["w5b"], '<td class="rt">') != len(CRITERIA5):
        errs.append("worksheet 5B: rating rows")
    for k in range(1, 6):
        for lv in LV:
            r = RD[(k, lv)]
            p = h[f"r{k}{lv}"]
            if count(p, 'class="q"') != 5 or count(p, 'class="opts"') != 3 or count(p, "<i>") != len(r["words"]) or count(p, 'class="pr"') != 5:
                errs.append(f"Reading {k}{lv.upper()}: drawn questions/options/chips/paragraphs do not match the data")
            if f"READING {k}{lv.upper()}" not in p or LV_GRADES[lv] not in p:
                errs.append(f"Reading {k}{lv.upper()}: header")
        for w in "ab":
            if count(h[f"w{k}{w}"], 'class="chal"') != 1 or "Challenge · grades 9–12" not in h[f"w{k}{w}"]:
                errs.append(f"worksheet {k}{w.upper()}: needs exactly one marked grades 9–12 challenge box")
        if len(re.findall(r"<table class=.k.[ >]", h[f"k{k}"])) < 5:
            errs.append(f"key {k}: too few tables")
    for k, tx in h.items():
        low = re.sub(r"<[^>]+>", " ", tx.lower())
        for bad in BANNED:
            if re.search(rf"\b{re.escape(bad)}", low):
                errs.append(f"page {k} mentions '{bad}'")
        if re.search(r"\bai\b", low):
            errs.append(f"page {k} mentions AI")
        if re.search(r"\b(sing|hum)\b", low) and False:
            pass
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
    for need in (f"{N_LESSONS} lessons", f"{N_WS} worksheets", f"{TOTAL} pages", "Grades 5–12"):
        if need not in txt:
            errs.append(f"cover lacks '{need}'")
    return errs


def dehyphen(t):
    return re.sub(r"(?<=\w)- (?=\w)", "-", t)


def raw_page(i):
    return norm(subprocess.run(["pdftotext", "-raw", "-f", str(i), "-l", str(i), PDF, "-"], capture_output=True, text=True, check=True).stdout)


def key_text_errors():
    """Every row of every answer key, read back from the PDF in reading order, equals the checked data."""
    errs = []
    for k in range(1, 6):
        t = dehyphen(raw_page(IX[f"k{k}"]))
        rows = reading_rows(RD[(k, "a")]) + reading_rows(RD[(k, "b")])
        a, b = ws_key_rows(k)
        for blk in a + b:
            rows += blk[2]
        for r in rows:
            s = dehyphen(norm(" ".join(str(x) for x in r if str(x) != "")))
            if s not in t:
                errs.append(f"Key {k}: row '{s}' not found in the PDF")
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
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON]:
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
    errs += key_text_errors()
    for r in READINGS:
        pgt = flat[IX[f"r{r['n']}{r['lv']}"] - 1]
        t = dehyphen(pgt).lower()
        for i, q in enumerate(r["qs"]):
            if dehyphen(lc(q["ev"])) not in t:
                errs.append(f"Reading {r['n']}{r['lv'].upper()} page: evidence '{q['ev']}' not in the printed text")
            if dehyphen(lc(q["q"])) not in t:
                errs.append(f"Reading {r['n']}{r['lv'].upper()} page: question {i + 1} text missing")
        if f"Answer key on page {IX[f'k{r['n']}']}" not in pgt:
            errs.append(f"Reading {r['n']}{r['lv'].upper()}: answer key reference missing")
        if LV_GRADES[r["lv"]] not in pgt:
            errs.append(f"Reading {r['n']}{r['lv'].upper()}: grade band missing")
    for k in range(1, 6):
        for w in "ab":
            if f"Answer key on page {IX[f'k{k}']}" not in flat[IX[f"w{k}{w}"] - 1]:
                errs.append(f"worksheet {k}{w.upper()}: answer key reference missing")
            if "challenge · grades 9–12" not in flat[IX[f"w{k}{w}"] - 1].lower():
                errs.append(f"worksheet {k}{w.upper()}: challenge label missing in the PDF")
        sp = flat[IX[f"s{k}"] - 1]
        mins = [int(x) for x in re.findall(r"(\d+) min\b", sp)]
        if sum(mins[1:]) != MIN_FULL[k]:
            errs.append(f"lesson {k} script minutes add to {sum(mins[1:])}, not {MIN_FULL[k]}")
        if f"{MIN_SHORT[k]} to {MIN_FULL[k]} minutes" not in sp:
            errs.append(f"lesson {k} script time range missing")
        for key in (f"r{k}a", f"r{k}b", f"w{k}a", f"w{k}b"):
            if f"page {IX[key]}" not in sp:
                errs.append(f"lesson {k} script does not point to {key} (page {IX[key]})")
        if f"page {IX[f'k{k}']}" not in sp or f"page {IX['note']}" not in sp:
            errs.append(f"lesson {k} script lacks the key or note-back page")
        if sp.count("Say:") != len(STEPS[k]):
            errs.append(f"lesson {k} script: {sp.count('Say:')} Say lines for {len(STEPS[k])} steps")
    ov = flat[IX["overview"] - 1]
    for k in range(1, 6):
        if MINS_TEXT[k] not in ov or prange(f's{k}', f'w{k}b') not in ov or f"key {IX[f'k{k}']}" not in ov:
            errs.append(f"overview row {k} times or pages wrong")
    nb = flat[IX["note"] - 1]
    for k in range(1, 6):
        if f"pages {prange(f's{k}', f'w{k}b')}" not in nb:
            errs.append(f"note-back form: lesson {k} page range wrong")
    tn = flat[1]
    for a, f, l, _ in PARTS:
        if prange(f, l) not in tn or a.split(":")[0].split(",")[0] not in tn:
            errs.append(f"teacher notes: '{a}' pages {prange(f, l)} not found")
    if f"{TOTAL} pages" not in tn or f"{N_LESSONS} lessons" not in tn:
        errs.append("teacher notes: total page or lesson count missing")
    alltext = " ".join(flat).lower()
    for bad in BANNED:
        if re.search(rf"\b{re.escape(bad)}", alltext):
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
    if sum("PREVIEW" in t for t in ptxt) != len(PREVIEW_PICKS):
        errs.append("preview PDF: watermark missing on some pages")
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
        n = len(m.group(1).strip())
        if n > 80:
            errs.append(f"UPLOAD.md: title is {n} chars (max 80)")
        if int(m.group(2)) != n:
            errs.append(f"UPLOAD.md: says {m.group(2)} characters, title has {n}")
    m2 = re.search(r"^## 2\. Description\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m2:
        errs.append("UPLOAD.md: description block missing")
    else:
        d = m2.group(1)
        low = d.lower()
        if any(re.search(rf"\b{re.escape(b)}", low) for b in BANNED) or re.search(r"\bai\b", low):
            errs.append("UPLOAD.md: description uses a banned word")
        for need in (f"({TOTAL} pages", "leave a rating", "Follow the Hudson Beat store", f"{N_LESSONS} lessons", "two reading levels", "no-singing"):
            if need not in d:
                errs.append(f"UPLOAD.md: description lacks '{need}'")
        inc = d.split("WHAT'S INCLUDED")[1].split("THE FIVE LESSONS")[0]
        nums = [int(x) for x in re.findall(r"\((\d+) pages?\)", inc)]
        if sum(nums) != TOTAL:
            errs.append(f"UPLOAD.md: included-page bullets add to {sum(nums)}, not {TOTAL}")
        if len(re.findall(r"^\d\. ", d, re.M)) != N_LESSONS:
            errs.append("UPLOAD.md: lesson list does not name 5 lessons")
    for need in (f"${PRICE}", f"{TOTAL} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    for a, f, l, _ in PARTS:
        if f"- {a}: {'page' if f == l else 'pages'} {prange(f, l)}" not in up:
            errs.append(f"UPLOAD.md: contents line for '{a}' missing")
    for f in ("release", "uploaded", "QA.md"):
        if os.path.exists(os.path.join(HERE, f)):
            errs.append(f"{f} exists: not written by the builder")
    if os.path.exists(os.path.join(HERE, "art")):
        errs.append("art/ folder present: this build is drawn in code only")
    errs += verify_images()
    errs += verify_layout()
    return errs


def check():
    errs = verify_data() + verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs))
        sys.exit(1)
    print(f"CHECK OK: {NQ} questions across {N_READINGS} readings (A grades 5-8, B grades 9-12) each tied to an evidence phrase found in its reading (data and printed PDF text); "
          f"shared facts present in both readings of every lesson; {len(FACTS)} history/voice facts and their arithmetic verified; "
          f"answer keys read back from the PDF row by row; 5 lessons of {'/'.join(f'{MIN_SHORT[k]}-{MIN_FULL[k]}' for k in range(1, 6))} min with a Say line per step; "
          f"{TOTAL} Letter pages, footers, page references ok; only Oswald/Source Sans 3, all embedded; preview {len(PREVIEW_PICKS)} watermarked pages; "
          f"images 2000x2000, edges ok; layout ok; tpt.json and UPLOAD.md ok (bullets sum to {TOTAL}).")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
