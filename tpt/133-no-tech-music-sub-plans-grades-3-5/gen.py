#!/usr/bin/env python3
"""No-Tech Music Sub Plans for the Non-Music Sub, Grades 3-5 (TpT 133): build the resource and verify it.

    python3 gen.py            build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --lowres   same, but square images at scale 1 (self-check only; --check rejects them)
    python3 gen.py --check    verify readings against their answer keys, counts, pages, fonts, images and files

Five stand-alone lessons for a substitute with no music background (30-45 minutes each): rhythm you can clap with words,
the four instrument families, four composers, listening by description (no recording) and building a class rhythm chant.
Every lesson has a sub script in plain words (timed steps and words to say), a student reading with 5 questions,
two worksheets and an answer key. Front pages: where things are, behavior plan, a sub-friendly overview. A note-back
form closes the set. No instruments, devices, recordings or music reading are needed; the sub only reads, taps a desk and claps.

Every question's evidence phrase must occur in its reading (checked in the data and again in the PDF text), every answer key
is computed from the same data and read back from the PDF, drawn counts equal the numbers printed in the text, syllable and
clap counts are computed from one table, and page references are computed from the page plan.
All text is original. Composer facts are public-record dates and places only (see the COMPOSERS table); no recordings, songs or
artists of today are named. Rendering uses Playwright + Chromium through ../tools/render.js, fonts from ../fonts.
Built from the structure of tpt/097 and tpt/007.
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

SLUG = "no-tech-music-sub-plans-grades-3-5"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#F2A71B"          # warm amber: flat colour block on the cover, small accents inside
TITLE = "No-Tech Music Sub Plans"
SUBTITLE = "For the Non-Music Sub · Grades 3–5"
LISTING_TITLE = "No-Tech Music Sub Plans for the Non-Music Sub | 5 Lessons | Grades 3-5"
PRICE = "6.50"
LOW_RES = "--lowres" in sys.argv

BANNED = ("christmas", "xmas", "santa", "hanukkah", "chanukah", "kwanzaa", "halloween", "thanksgiving", "easter",
          "youtube", "spotify", "checked by hand", "handmade", "classroom-tested", "hand-checked", "artificial intelligence",
          "chatgpt", "claude")

NUMW = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
        12: "twelve", 16: "sixteen"}


def letter(i):
    return "ABCDEFGHIJKLMNOP"[i]


# ---------------------------------------------------------------- page plan
LESSON_NAMES = {1: "Clap the Words", 2: "The Four Families", 3: "Four Composers", 4: "Listening With Words", 5: "Our Class Chant"}
LESSON_TOPIC = {1: "Rhythm you can clap with words", 2: "Instrument families, by reading", 3: "Short readings about four composers",
                4: "Listening by description, no recording", 5: "Create a class rhythm chant"}
WS_NAMES = {"1a": "Count the claps", "1b": "Chant boxes", "2a": "Sort the instruments", "2b": "Who am I?",
            "3a": "Composer facts", "3b": "Who said it?", "4a": "Word match", "4b": "Draw the sound",
            "5a": "Chant builder", "5b": "Chant detective"}
READ_NAMES = {1: "Beat and Rhythm", 2: "The Four Families", 3: "Four Composers", 4: "Listening With Words", 5: "How a Chant Is Built"}

PLAN = ["cover", "teacher", "start", "overview"]
for _n in range(1, 6):
    PLAN += [f"s{_n}", f"r{_n}", f"a{_n}", f"b{_n}"]
PLAN += [f"k{_n}" for _n in range(1, 6)] + ["note", "terms"]
IX = {k: i + 1 for i, k in enumerate(PLAN)}
KEY_OF = {v: k for k, v in IX.items()}
TOTAL = len(PLAN)

PAGE_NAMES = {"start": "Start here", "overview": "Overview", "note": "Note-back form"}
for _n in range(1, 6):
    PAGE_NAMES.update({f"s{_n}": f"Sub script {_n}", f"r{_n}": f"Reading {_n}", f"a{_n}": f"Worksheet {_n}A",
                       f"b{_n}": f"Worksheet {_n}B", f"k{_n}": f"Answer key {_n}"})


def pg(k):
    return f"page {IX[k]}"


def prange(a, b):
    return str(IX[a]) if a == b else f"{IX[a]}–{IX[b]}"


# ---------------------------------------------------------------- lesson 1 data: words and claps
WORDS = {"bread": "bread", "cheese": "cheese", "rice": "rice", "apple": "ap-ple", "pizza": "piz-za", "sandwich": "sand-wich",
         "banana": "ba-na-na", "spaghetti": "spa-ghet-ti", "lemonade": "lem-on-ade", "watermelon": "wa-ter-mel-on"}


def claps(w):
    return 0 if w == "rest" else len(WORDS[w].split("-"))


W1A_ORDER = ["banana", "bread", "watermelon", "pizza", "rice", "lemonade", "apple", "cheese", "spaghetti", "sandwich"]
CHANTS1 = [["bread", "pizza", "cheese", "apple"], ["apple", "apple", "pizza", "rice"],
           ["rice", "cheese", "bread", "sandwich"], ["pizza", "sandwich", "apple", "pizza"]]
CHANT1_SAMPLE = ["rice", "apple", "apple", "cheese"]       # own chant, exactly 6 claps
ECHO_WORDS = ["bread", "apple", "pizza", "banana", "watermelon"]

# ---------------------------------------------------------------- lesson 2 data: instruments
FAMILIES = ["Strings", "Woodwinds", "Brass", "Percussion"]
FAM_LETTER = {"Strings": "S", "Woodwinds": "W", "Brass": "B", "Percussion": "P"}
INSTR = {"violin": "Strings", "cello": "Strings", "double bass": "Strings", "harp": "Strings",
         "flute": "Woodwinds", "oboe": "Woodwinds", "clarinet": "Woodwinds", "saxophone": "Woodwinds",
         "trumpet": "Brass", "trombone": "Brass", "French horn": "Brass", "tuba": "Brass",
         "snare drum": "Percussion", "timpani": "Percussion", "xylophone": "Percussion", "cymbals": "Percussion"}
W2A_ORDER = ["tuba", "violin", "xylophone", "oboe", "cello", "cymbals", "trumpet", "clarinet", "harp", "snare drum",
             "French horn", "saxophone", "timpani", "double bass", "flute", "trombone"]
HOW = {"Strings": "Bow or pluck a vibrating string", "Woodwinds": "Blow air into or across the instrument",
       "Brass": "Buzz the lips into a metal mouthpiece", "Percussion": "Strike, shake or scrape it"}
BANK_FAM = ["Woodwinds", "Percussion", "Brass", "Strings"]         # answer bank for worksheet 2A part B, in letter order A-D
RIDDLES = [("I am the largest string instrument in the orchestra.", "double bass", "largest string instrument in the orchestra"),
           ("I play the lowest notes in the brass family.", "tuba", "lowest notes of the brass family"),
           ("I am a woodwind that is usually made of metal, and I use a reed.", "saxophone", "flute and the saxophone are usually made of metal"),
           ("I am a string instrument, and a player plucks me with the fingers.", "harp", "the harp is plucked"),
           ("I am a drum that can play different pitches.", "timpani", "such as the timpani and the xylophone, can play different pitches"),
           ("A player blows air across a hole in me.", "flute", "blows air across a hole")]
RIDDLE_BANK = ["harp", "tuba", "flute", "timpani", "double bass", "saxophone"]
ODD = [(["violin", "cello", "harp", "flute"], "flute"), (["trumpet", "trombone", "tuba", "clarinet"], "clarinet"),
       (["timpani", "xylophone", "cymbals", "oboe"], "oboe"), (["flute", "oboe", "saxophone", "tuba"], "tuba")]
QUICK = ["tuba", "violin", "oboe", "timpani"]

# ---------------------------------------------------------------- lesson 3 data: composers (public-record dates and places)
COMPOSERS = [  # key, name, born, born city, died, died city, reading name
    ("bach", "Johann Sebastian Bach", 1685, "Eisenach", 1750, "Leipzig"),
    ("mozart", "Wolfgang Amadeus Mozart", 1756, "Salzburg", 1791, "Vienna"),
    ("beethoven", "Ludwig van Beethoven", 1770, "Bonn", 1827, "Vienna"),
    ("clara", "Clara Schumann", 1819, "Leipzig", 1896, "Frankfurt"),
]
CSHORT = {"bach": "Bach", "mozart": "Mozart", "beethoven": "Beethoven", "clara": "Clara Schumann"}
W3A_ORDER = [2, 0, 3, 1]       # composer indexes in the order printed on worksheet 3A
CLUES3 = [("I was born in Bonn.", "beethoven", "was born in 1770 in bonn"),
          ("I worked in Leipzig from 1723 until I died.", "bach", "in 1723 he moved to leipzig, where he worked until he died"),
          ("I died in Vienna in 1791.", "mozart", "where he died in 1791"),
          ("I was a pianist who kept performing for more than sixty years.", "clara", "kept performing for more than sixty years"),
          ("I began to lose my hearing in my late twenties.", "beethoven", "in his late twenties he began to lose his hearing"),
          ("I wrote more than 600 works.", "mozart", "wrote more than 600 works")]
C = {c[0]: c for c in COMPOSERS}

# ---------------------------------------------------------------- lesson 4 data: listening words and an imagined piece
TERMS4 = [("tempo", "The speed of the music"), ("dynamics", "How loud or soft the music is"),
          ("crescendo", "Gradually getting louder"), ("forte", "Loud"), ("piano", "Soft"),
          ("allegro", "Fast and lively"), ("adagio", "Slow"), ("mood", "The feeling of the music")]
TERMS4_PERM = [5, 2, 7, 0, 3, 6, 1, 4]       # definition slot k (A..H) holds TERMS4[TERMS4_PERM[k]]
SECTIONS = [("Calm Morning", "slow", "soft", "Think of a quiet walk before anyone is awake."),
            ("Wind Rises", "medium", "medium", "The music speeds up and gets louder."),
            ("The Storm", "fast", "loud", "Think of rain and wind all around."),
            ("Rain Fades", "medium", "medium", "The music slows down and gets softer."),
            ("Quiet End", "slow", "soft", "The walk ends, calm again.")]
LEVELS = ["loud", "medium", "soft"]          # grid rows, top to bottom
ITALIAN = {"slow": "adagio", "fast": "allegro"}

# ---------------------------------------------------------------- lesson 5 data: chants
CALL_TOTAL, RESP_TOTAL = 6, 5
CHANT5_SAMPLE = (["pizza", "cheese", "rice", "apple"], ["apple", "rest", "cheese", "pizza"])
DETECT = [("X", ["rice", "apple", "rest", "cheese"], ["pizza", "bread", "rice", "rest"]),
          ("Y", ["apple", "apple", "bread", "rest"], ["pizza", "pizza", "rice", "cheese"]),
          ("Z", ["cheese", "rest", "sandwich", "rice"], ["bread", "rice", "cheese", "apple"])]
FORMS = ["A B A", "A A B", "A B B", "B A A"]

# ---------------------------------------------------------------- readings
def cp(key):
    c = C[key]
    return dict(n=c[1], b=c[2], bc=c[3], d=c[4], dc=c[5])


_b, _m, _be, _cl = cp("bach"), cp("mozart"), cp("beethoven"), cp("clara")
READINGS = [
    {"n": 1, "title": READ_NAMES[1], "words": ["beat", "rhythm", "syllable", "rest"],
     "paras": ["Put your hand on a desk and tap it again and again at an even speed, like a clock ticking or feet marching. That even tapping is the steady beat. "
               "Most music has a steady beat underneath it, even when you cannot see it.",
               "Rhythm is different. Rhythm is the pattern of long and short sounds that goes on top of the beat. Say your name out loud: "
               "the way its sounds fall in time is its rhythm.",
               "Words are a handy way to feel rhythm because every word is built from syllables. A syllable is one part of a word, said in one push of sound. "
               "The word bread has one syllable. The word apple has two: ap-ple. The word banana has three: ba-na-na. Clap once for each syllable and you are clapping the rhythm of the word.",
               "Now put the beat and the rhythm together. In a chant, each beat gets one word. A word with one syllable gets one clap on the beat. "
               "A word with two syllables gets two quicker claps that fit inside the same beat, so the beat stays steady while the claps move faster.",
               "Sometimes a beat is left silent. A silent beat is called a rest. During a rest you do not clap, but you still count it in your head so the beat keeps going."],
     "qs": [
         {"t": "mc", "q": "What is the steady beat?", "c": ["An even pulse, like a clock ticking", "The words of a song", "A very loud sound", "A kind of instrument"], "a": 0, "ev": "that even tapping is the steady beat"},
         {"t": "mc", "q": "How many syllables does the word banana have?", "c": ["One", "Two", "Three", "Four"], "a": 2, "ev": "banana has three"},
         {"t": "mc", "q": "What is a rest?", "c": ["A very fast clap", "A silent beat that is still counted", "A word with three syllables", "The end of a song"], "a": 1, "ev": "a silent beat is called a rest"},
         {"t": "sa", "q": "What is the difference between the beat and the rhythm?", "sample": "The beat is the steady pulse. The rhythm is the pattern of long and short sounds on top of it.", "ev": "pattern of long and short sounds"},
         {"t": "sa", "q": "In a chant, how many claps does a two-syllable word get, and where do they fit?", "sample": "Two quicker claps, inside the same beat.", "ev": "two quicker claps that fit inside the same beat"},
     ]},
    {"n": 2, "title": READ_NAMES[2], "words": ["strings", "woodwinds", "brass", "percussion"],
     "paras": ["An orchestra is a large group of musicians who play together. Its instruments are sorted into four families, and each family makes sound in its own way. "
               "If you know how an instrument makes its sound, you can tell which family it belongs to.",
               "Strings. A string instrument makes sound when a string vibrates, which means it moves back and forth very fast. Players usually bow the strings or pluck them with their fingers. "
               "The violin, the cello and the double bass are usually bowed. The double bass is the largest string instrument in the orchestra. The harp is plucked.",
               "Woodwinds. Woodwind players blow air into or across an instrument. In the flute, the player blows air across a hole. In the oboe, the clarinet and the saxophone, "
               "the player blows against a reed, which is usually a thin piece of cane that vibrates. Many woodwinds are no longer made of wood. The flute and the saxophone are usually made of metal, "
               "but they are still woodwinds because of how they make sound.",
               "Brass. Brass players buzz their lips into a metal mouthpiece. The buzzing lips start the air inside the instrument vibrating. The trumpet, the trombone, the French horn and the tuba "
               "are brass instruments. The tuba plays the lowest notes of the brass family.",
               "Percussion. Percussion players make sound by striking, shaking or scraping. Some percussion instruments, such as the timpani and the xylophone, can play different pitches. "
               "The snare drum and the cymbals are not tuned to particular notes, so they are mostly used for rhythm and color."],
     "qs": [
         {"t": "mc", "q": "What makes the sound of a string instrument?", "c": ["A string vibrating", "A reed", "Buzzing lips", "A metal mouthpiece"], "a": 0, "ev": "makes sound when a string vibrates"},
         {"t": "mc", "q": "Which family does the saxophone belong to?", "c": ["Strings", "Woodwinds", "Brass", "Percussion"], "a": 1, "ev": "they are still woodwinds because of how they make sound"},
         {"t": "mc", "q": "How do brass players start their sound?", "c": ["By plucking a string", "By striking a drum", "By buzzing their lips into a mouthpiece", "By blowing against a reed"], "a": 2, "ev": "buzz their lips into a metal mouthpiece"},
         {"t": "sa", "q": "A flute is usually made of metal. Why is it still a woodwind?", "sample": "It is a woodwind because of how it makes sound: the player blows air across a hole.", "ev": "because of how they make sound"},
         {"t": "sa", "q": "Name two percussion instruments and say how a player makes sound on them.", "sample": "The snare drum and the cymbals (or timpani, xylophone): players strike, shake or scrape them.", "ev": "striking, shaking or scraping"},
     ]},
    {"n": 3, "title": READ_NAMES[3], "words": ["composer", "organist", "pianist", "symphonies"],
     "paras": ["A composer is a person who invents music and writes it down so that others can play it. Here are four composers who all died before the year 1900. "
               "Each one was born in a place that is part of Germany or Austria today.",
               f"Johann Sebastian Bach was born in {_b['b']} in {_b['bc']}, a town in what is now Germany. He was an organist and a composer. "
               f"In 1723 he moved to {_b['dc']}, where he worked until he died in {_b['d']}.",
               f"Wolfgang Amadeus Mozart was born in {_m['b']} in {_m['bc']}, a city in what is now Austria. He played the keyboard and wrote music as a young child, "
               f"and he traveled to many cities to perform. He later moved to {_m['dc']}, where he died in {_m['d']} at the age of 35. He wrote more than 600 works.",
               f"Ludwig van Beethoven was born in {_be['b']} in {_be['bc']}, a city in what is now Germany. As a young man he moved to {_be['dc']}. In his late twenties he began to lose his hearing, "
               f"and in later years he could hear almost nothing, but he kept composing. He wrote nine symphonies. He died in {_be['dc']} in {_be['d']}.",
               f"Clara Schumann was born in {_cl['b']} in {_cl['bc']}, a city in what is now Germany. She was a pianist and a composer, and she gave her first public concert as a child. "
               f"She kept performing for more than sixty years. In 1840 she married the composer Robert Schumann. She died in {_cl['d']} in {_cl['dc']}."],
     "qs": [
         {"t": "mc", "q": "Which composer was born in Salzburg?", "c": ["Bach", "Mozart", "Beethoven", "Clara Schumann"], "a": 1, "ev": "was born in 1756 in salzburg"},
         {"t": "mc", "q": "Which composer kept composing after losing most of his hearing?", "c": ["Bach", "Mozart", "Beethoven", "Clara Schumann"], "a": 2, "ev": "he could hear almost nothing, but he kept composing"},
         {"t": "mc", "q": "Which of these four composers was born most recently?", "c": ["Bach", "Mozart", "Beethoven", "Clara Schumann"], "a": 3, "ev": "was born in 1819"},
         {"t": "sa", "q": "In which year did Bach die, and in which city did he work?", "sample": "He died in 1750, and he worked in Leipzig.", "ev": "where he worked until he died in 1750"},
         {"t": "sa", "q": "Write two things the reading says about Clara Schumann.", "sample": "She was a pianist and a composer. She kept performing for more than sixty years. She married Robert Schumann.", "ev": "a pianist and a composer"},
     ]},
    {"n": 4, "title": READ_NAMES[4], "words": ["tempo", "dynamics", "crescendo", "mood"],
     "paras": ["Listening to music means more than hearing it. A careful listener notices how the sound changes, and can describe those changes with a few simple words. "
               "You can practice without any recording by listening to the room around you: a door closing, a pencil tapping, a voice far away.",
               "Tempo is the speed of the music. Fast music has a quick tempo, and slow music has a slow tempo. Dynamics tell how loud or soft the music is. "
               "Music can get gradually louder, which is called a crescendo, or gradually softer, which is called a decrescendo.",
               "Many music words come from Italian. Forte means loud. Piano means soft. Allegro means fast and lively. Adagio means slow. "
               "The keyboard instrument called the piano is named for the first two of these words: its full name, pianoforte, means soft-loud.",
               "Mood is the feeling of the music, such as calm, excited, mysterious or silly. Slow and soft music often sounds calm. Fast and loud music often sounds excited.",
               "A good description helps someone who has never heard the music imagine it. In this lesson you will hear a description of a made-up piece and show it on paper."],
     "qs": [
         {"t": "mc", "q": "What does tempo mean?", "c": ["How loud the music is", "The speed of the music", "The feeling of the music", "The name of a song"], "a": 1, "ev": "tempo is the speed of the music"},
         {"t": "mc", "q": "What is a crescendo?", "c": ["Music that gradually gets louder", "Music that gradually gets softer", "Music that stops", "Music that is very slow"], "a": 0, "ev": "gradually louder, which is called a crescendo"},
         {"t": "mc", "q": "Which Italian word means soft?", "c": ["Forte", "Allegro", "Adagio", "Piano"], "a": 3, "ev": "piano means soft"},
         {"t": "sa", "q": "How can you practice listening when you have no recording?", "sample": "Listen to the room around you, such as a door closing or a pencil tapping.", "ev": "listening to the room around you"},
         {"t": "sa", "q": "How might slow, soft music feel?", "sample": "It often sounds calm.", "ev": "slow and soft music often sounds calm"},
     ]},
    {"n": 5, "title": READ_NAMES[5], "words": ["chant", "body percussion", "call and response", "ostinato"],
     "paras": ["A chant is a set of words spoken in rhythm, usually over a steady beat. People in many places chant together at games, in classes and at celebrations.",
               "To build a chant, first choose a steady beat. Most chants use four beats in a row, and each beat gets one word. A one-syllable word gets one clap, "
               "and a two-syllable word gets two quicker claps inside its beat. A beat can also be a rest: say nothing, clap nothing and keep counting.",
               "Next, add body percussion. Body percussion means making sounds with your body, such as clapping, patting your knees or stomping. "
               "A chant can use a different body sound for different words.",
               "Chants often use call and response. One person or group says the first line, called the call, and everyone else answers with the second line, called the response.",
               "Finally, think about form, which is the plan of a piece. Give each section a letter. The first section is A. If the next section is different, it is B. "
               "If the first section comes back, it is A again. An A B A chant begins and ends with the same section, with something different in the middle. "
               "Repeating a short pattern again and again is called an ostinato."],
     "qs": [
         {"t": "mc", "q": "How many beats do most chants in this reading use in a row?", "c": ["Two", "Four", "Seven", "Ten"], "a": 1, "ev": "most chants use four beats in a row"},
         {"t": "mc", "q": "What is body percussion?", "c": ["Making sounds with your body", "Playing a drum", "Reading music", "Singing high notes"], "a": 0, "ev": "making sounds with your body"},
         {"t": "mc", "q": "In an A B A chant, what happens at the end?", "c": ["The song stops in the middle", "A new section C begins", "The first section comes back", "Everyone claps faster"], "a": 2, "ev": "begins and ends with the same section"},
         {"t": "sa", "q": "What is call and response?", "sample": "One person or group says the first line (the call) and everyone else answers with the second line (the response).", "ev": "called the call"},
         {"t": "sa", "q": "What is an ostinato?", "sample": "A short pattern that is repeated again and again.", "ev": "repeating a short pattern again and again"},
     ]},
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
.kp table.k { font-size: 13pt; }
.kp table.k td { padding: 8pt 5pt; }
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
.p-a1 { --fg: 27pt; } .p-a1 .cw { margin-bottom: 30pt; }
.p-b1 { --fg: 24pt; } .p-b1 .chant { margin-bottom: 14pt; }
.p-a2 { --fg: 20pt; } .p-a2 .cw { margin-bottom: 19pt !important; } .p-a2 .mj, .p-a2 .mt { margin-bottom: 26pt; }
.p-b2 .clue { margin-bottom: 12pt; } .p-b2 .oo { margin-bottom: 6pt; }
.p-a3 { --fg: 22pt; } .p-a3 table.t td { padding: 10pt 6pt; }
.p-b3 { --fg: 22pt; } .p-b3 .clue { margin-bottom: 20pt; }
.p-a4 { --fg: 24pt; } .p-a4 .mj, .p-a4 .mt { margin-bottom: 25pt; }
.p-b4 { --fg: 20pt; } .p-b4 table.sg td { height: 34pt; }
.p-k5 table.k { font-size: 14pt; } .p-k5 table.k td { padding: 13pt 6pt; } .p-k5 .kh { margin-top: 16pt; }
.p-start .fl { margin-bottom: 19pt; } .p-overview table.t td { padding: 9pt 6pt; }
.p-overview .part2 { margin-top: 16pt; }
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



# ---------------------------------------------------------------- derived answers (all computed from the data above)
W1A_ANSWERS = {w: claps(w) for w in W1A_ORDER}
CH1_TOTALS = [sum(claps(w) for w in c) for c in CHANTS1]
W2A_ANSWERS = {i: FAM_LETTER[INSTR[i]] for i in W2A_ORDER}
HOW_ANSWERS = {fam: letter(BANK_FAM.index(fam)) for fam in FAMILIES}
BORN_ORDER = [c[0] for c in sorted(COMPOSERS, key=lambda c: c[2])]
W3_ORDER_ANS = {c[0]: BORN_ORDER.index(c[0]) + 1 for c in COMPOSERS}
TERM_ANS = {TERMS4[TERMS4_PERM[k]][0]: letter(k) for k in range(len(TERMS4))}
LEVEL_OF = {s[0]: LEVELS.index(s[2]) for s in SECTIONS}      # row index of the marked box in each column
LOUDEST = max(range(len(SECTIONS)), key=lambda i: -LEVELS.index(SECTIONS[i][2])) + 1
SOFT_SECTIONS = [i + 1 for i, s in enumerate(SECTIONS) if s[2] == "soft"]
DETECT_TOTALS = [(k, sum(claps(w) for w in a), sum(claps(w) for w in b)) for k, a, b in DETECT]
DETECT_EQUAL = [k for k, a, b in DETECT_TOTALS if a == b]
ABA_FORMS = [f for f in FORMS if f == "A B A"]


# ---------------------------------------------------------------- lesson scripts: (minutes, optional, title, text, words to say)
def _echo():
    return ", ".join(f"{w} ({claps(w)})" for w in ECHO_WORDS)


def _quick():
    return ", ".join(f"{i} ({INSTR[i].lower()})" for i in QUICK)


def _human():
    return ", ".join(CSHORT[k] for k in BORN_ORDER)


STEPS = {
    1: [(4, False, "Welcome and find the beat",
         "Stand where everyone can see you. Tap one finger on a desk at the speed of a slow walk and count out loud: 1, 2, 3, 4. Ask the class to tap softly with you.",
         "Today we are going to clap the rhythm of words. You do not need an instrument. Your hands are enough."),
        (5, False, "Keep the beat steady",
         "Keep tapping with the class for 8 slow counts, then stop together. Do it twice. If the beat speeds up, count out loud again to bring it back.",
         "Keep the beat steady, like a clock."),
        (9, False, "Reading 1: Beat and Rhythm",
         f"Hand out Reading 1 ({pg('r1')}). Students read alone or with a partner, then answer the 5 questions. Walk around after 4 minutes to see that everyone has started.",
         "As you read, look for the difference between the beat and the rhythm."),
        (6, False, "Echo the words",
         f"Say a word, then the class says it back while clapping once for each syllable. Use these words, twice each (claps in brackets): {_echo()}.",
         "Clap once for every syllable."),
        (6, False, "Worksheet 1A: count the claps",
         f"Hand out Worksheet 1A ({pg('a1')}). Students say each word quietly, count its claps and write the number in the box.",
         "Say it quietly, clap it, then write the number."),
        (5, False, "Worksheet 1B: chant boxes",
         f"Hand out Worksheet 1B ({pg('b1')}). Say Chant 1 together while you tap the beat, one word on each tap. Then students work alone. Unfinished work can go home.",
         "One word on every beat. Two-syllable words get two quick claps."),
        (5, True, "Partner chants (optional)",
         "Partners say the chant each of them wrote at the bottom of Worksheet 1B, tapping the beat on a desk. Then they swap and clap each other's chant.",
         "Say your partner's chant and tap the beat for them.")],
    2: [(4, False, "Welcome and warm-up",
         "Ask: Name one instrument. How do you think it makes its sound? Take three answers. Do not correct them; the reading will answer it.",
         "Today you will find out how instruments are sorted into four families."),
        (10, False, "Reading 2: The Four Families",
         f"Hand out Reading 2 ({pg('r2')}). Students read alone or with a partner, then answer the 5 questions. Walk around after 4 minutes.",
         "Find the one thing that decides which family an instrument belongs to."),
        (4, False, "Name the families",
         "Write the four family names on the board: strings, woodwinds, brass, percussion. Ask four volunteers to say one fact about one family, one family each.",
         "Tell us one thing the reading says about your family."),
        (7, False, "Worksheet 2A: sort the instruments",
         f"Hand out Worksheet 2A ({pg('a2')}). Students write S, W, B or P next to each instrument. They may look back at the reading.",
         "If you are not sure, find the instrument in the reading."),
        (6, False, "Worksheet 2B: who am I?",
         f"Hand out Worksheet 2B ({pg('b2')}). Students answer six riddles from a word bank, then find the odd one out in four sets.",
         "Every answer is in the reading."),
        (4, False, "Quick-fire family check",
         f"Say an instrument; on the count of three the class calls out its family. Use: {_quick()}. The family is in brackets: say it only after the class answers.",
         "One, two, three: which family?"),
        (5, True, "Silent family actions (optional)",
         "Say a family name. Students silently act out how that family makes sound (bow a string, blow air, buzz lips, strike or shake) and the others guess the family. No sound is needed.",
         "Show me, without a sound, how that family makes its sound.")],
    3: [(4, False, "Welcome",
         "Write four names on the board: Bach, Mozart, Beethoven, Clara Schumann. Ask: What do you already know about any of them? Take three answers.",
         "Today you will read about four composers, which means people who make up music."),
        (12, False, "Reading 3: Four Composers",
         f"Hand out Reading 3 ({pg('r3')}). Students read alone or with a partner, then answer the 5 questions. This reading is longer: give them 12 minutes and check at 5 minutes that everyone is reading.",
         "Underline the year in each paragraph as you read."),
        (4, False, "Pass the fact",
         "Each student tells a partner one fact from the reading. Then ask three students to share. You do not need to know the answers: the facts are all on the page.",
         "Tell your partner one fact, and show where you found it."),
        (9, False, "Worksheet 3A: composer facts",
         f"Hand out Worksheet 3A ({pg('a3')}). Students fill in the table from the reading, then number the composers in the order they were born.",
         "Look back at the reading. Every number on this page is in it."),
        (7, False, "Worksheet 3B: who am I?",
         f"Hand out Worksheet 3B ({pg('b3')}). Students match six clues to the four composers, then write their own questions.",
         "A name can be used more than once."),
        (4, False, "Wrap-up",
         "Ask students to write on the back of Worksheet 3B one question they would ask a composer. Collect the sheets.",
         "What would you like to ask one of these composers?"),
        (5, True, "Human timeline (optional)",
         f"Give four volunteers a name each and have them stand in a line in the order they were born, earliest on the left. The class checks with the reading. The correct order is: {_human()}.",
         "Who was born first? Line up in order.")],
    4: [(5, False, "Listen to the room",
         "Say the words below, then wait one full minute in silence. Afterwards ask three students to name a sound they heard and to say whether it was loud or soft, near or far.",
         "Close your eyes. For one minute, listen. Count how many different sounds you can hear."),
        (8, False, "Reading 4: Listening With Words",
         f"Hand out Reading 4 ({pg('r4')}). Students read alone or with a partner, then answer the 5 questions.",
         "Find the words that describe speed, loudness and feeling."),
        (5, False, "Worksheet 4A: word match",
         f"Hand out Worksheet 4A ({pg('a4')}). Students match eight listening words to their meanings.",
         "Use the reading to check each match."),
        (8, False, "Worksheet 4B: draw the sound",
         f"Hand out Worksheet 4B ({pg('b4')}). Read the piece description on the page aloud, one section at a time, and pause after each one so students can mark a box. Then read it a second time while they check. No recording is needed.",
         "Listen to my words, and mark how loud this section is."),
        (4, False, "Compare",
         "Partners compare their drawings and answer the questions at the bottom of the page. Ask: Which section was the loudest?",
         "Does your partner's drawing match yours? Talk about any differences.")
        , (5, True, "Voice dynamics (optional)",
           "Say Hello, class in an inside voice at three levels: soft, medium, then a little louder. The class copies each time. Never shout; the loudest level is still an indoor voice.",
           "Say it softly. Now medium. Now a little louder.")],
    5: [(4, False, "Welcome and warm-up",
         "Tap the beat on a desk and say the words bread, pizza, rice, apple, one on each tap, while the class claps them (1, 2, 1 and 2 claps). Say it twice.",
         "Today your group will build its own chant."),
        (8, False, "Reading 5: How a Chant Is Built",
         f"Hand out Reading 5 ({pg('r5')}). Students read alone or with a partner, then answer the 5 questions.",
         "Find out how many beats most chants have."),
        (8, False, "Worksheet 5A: chant builder",
         f"Hand out Worksheet 5A ({pg('a5')}). Put students in groups of 3 or 4. Each group fills in a call line and a response line using the word bank and the rules on the page.",
         "Follow the clap rules on the page, then count your totals."),
        (8, False, "Practice",
         "Each group practices its chant: one person taps the beat, the others say the words and clap. Remind groups to use medium voices and keep the beat steady.",
         "Keep the beat steady, and keep your voices medium."),
        (8, False, "Perform",
         "Each group performs for 30 seconds. The rest of the class taps the beat softly on their desks. Thank each group before moving on.",
         "Everyone else: tap the beat softly, and listen for the call and the response."),
        (4, False, "Worksheet 5B: chant detective",
         f"Hand out Worksheet 5B ({pg('b5')}). Students start it now. The group reflection at the bottom can be finished at home.",
         "Count carefully: a rest counts as zero claps."),
        (5, True, "A B A chant (optional)",
         "Pick two groups. Group 1 performs its chant (A), group 2 performs its chant (B), then group 1 performs again (A). Ask the class what form this is.",
         "First, second, first again: that is A B A.")],
}
MIN_FULL = {n: sum(s[0] for s in STEPS[n]) for n in STEPS}
MIN_SHORT = {n: sum(s[0] for s in STEPS[n] if not s[1]) for n in STEPS}
LESSON_PAGES = {n: (f"s{n}", f"k{n}") for n in range(1, 6)}
MINS_TEXT = {n: f"{MIN_SHORT[n]}–{MIN_FULL[n]} min" for n in STEPS}
ALL_MIN_LO, ALL_MIN_HI = min(MIN_SHORT.values()), max(MIN_FULL.values())

EARLY = {1: "Early finishers: write a second chant on the back of Worksheet 1B and count its claps.",
         2: "Early finishers: write the name of one more instrument for each family, using the reading to check.",
         3: "Early finishers: draw a line on the back of Worksheet 3A and mark the four birth years in order.",
         4: "Early finishers: write two of your own words from Reading 4 on the back of Worksheet 4B and say what each means.",
         5: "Early finishers: write a third line for your chant and count its claps."}

PARTS = [  # (label, first key, last key, use)
    ("Teacher notes", "teacher", "teacher", "How it works, set-up, timing, standards"),
    ("Sub start page and overview", "start", "overview", "Where things are, behavior plan, which lesson to pick"),
    ("Lesson 1: Clap the Words", "s1", "b1", "Sub script, reading, 2 worksheets"),
    ("Lesson 2: The Four Families", "s2", "b2", "Sub script, reading, 2 worksheets"),
    ("Lesson 3: Four Composers", "s3", "b3", "Sub script, reading, 2 worksheets"),
    ("Lesson 4: Listening With Words", "s4", "b4", "Sub script, reading, 2 worksheets"),
    ("Lesson 5: Our Class Chant", "s5", "b5", "Sub script, reading, 2 worksheets"),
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


GAP = {1: 9, 2: 8, 3: 8, 4: 20, 5: 9}
RDB = (1, 4, 5)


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
             + '<div class="part2">Our behavior plan</div><div class="bhv">' + plan + '</div>'
             + fl("Praise or rewards that work in this class:")
             + '<div class="part2">For the substitute</div>'
             f'<ul class="doc" style="font-size:11.8pt;margin:2pt 0 4pt;padding-left:16pt"><li>You do not need any music skills. You read the Say lines, tap a desk and keep time with your watch. No instrument, device or recording is used.</li>'
             f'<li>A student who would rather not clap can tap quietly or watch and count on fingers.</li>'
             f'<li>Each lesson stands alone. Pick one, or take them in order across several classes ({pg("overview")}).</li></ul>'
             f'<div class="part2">Please leave for the teacher</div>'
             f'<div style="font-size:12pt;margin:0 0 6pt">{CB} The completed note-back form ({pg("note")})</div>'
             f'<div style="font-size:12pt;margin:0 0 6pt">{CB} All collected worksheets, in class order</div>'
             f'<div style="font-size:12pt;margin:0 0 6pt">{CB} Names of students who were absent, and students who were especially helpful</div>')
    return page("Sub · start here", "START HERE", "teacher fills in", inner, n, watermark, cls="fr")


def overview_page(n, watermark=False):
    rows = ""
    for k in range(1, 6):
        rows += (f"<tr><td><b>{k}. {LESSON_NAMES[k]}</b><br><span class='small'>{LESSON_TOPIC[k]}</span></td><td style='white-space:nowrap'>{MINS_TEXT[k]}</td>"
                 f"<td>{OVERVIEW_DO[k]}</td><td style='white-space:nowrap'>{prange(f's{k}', f'b{k}')}<br><span class='small'>key {IX[f'k{k}']}</span></td></tr>")
    inner = (f'<div class="how">Five lessons, each complete on its own. Pick the one that suits your class and your time. Every lesson has the same four parts: '
             f'a sub script, a student reading with 5 questions, two worksheets and an answer key.</div>'
             f'<table class="t"><tr><th>Lesson</th><th>Time</th><th>Students…</th><th>Pages</th></tr>{rows}</table>'
             f'<div class="cols" style="margin-top:6pt"><div><div class="part2">What you need</div>'
             f'<ul class="doc" style="font-size:11.8pt;margin:2pt 0 0;padding-left:16pt"><li>One copy per student of the reading and two worksheets for your lesson.</li>'
             f'<li>Pencils. A board or a sheet of paper for you to write on.</li><li>A watch or classroom clock.</li>'
             f'<li>Nothing else: no instrument, no device, no recording, no music reading.</li></ul></div>'
             f'<div><div class="part2">How to choose</div>'
             f'<ul class="doc" style="font-size:11.8pt;margin:2pt 0 0;padding-left:16pt"><li>One class: any one lesson. Lesson 1 or 2 are the easiest to start with.</li>'
             f'<li>A short class (30 minutes): Lesson 4 and skip the optional step.</li>'
             f'<li>Several days: take Lessons 1 to 5 in order.</li>'
             f'<li>Times include the optional step, shown on each script, which you may skip.</li></ul></div></div>'
             f'<div class="part2">Each script tells you</div>'
             f'<p style="font-size:11.8pt;margin:2pt 0 0">How many minutes each step takes, what to do, and the exact words to say (the lines in italics). '
             f'Answer keys are on pages {IX["k1"]}–{IX["k5"]}. At the end of the day, complete the note-back form ({pg("note")}).</p>')
    return page("Sub · overview of the five lessons", "OVERVIEW", "pick a lesson", inner, n, watermark, cls="fr")


OVERVIEW_DO = {1: "tap a steady beat, clap the syllables of words, build 4-beat chants",
               2: "read about four instrument families, sort 16 instruments, solve riddles",
               3: "read about four composers, fill in a fact table, match clues to names",
               4: "learn listening words, then draw how a described piece gets louder and softer",
               5: "read how chants are built, write a call and a response, perform"}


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
             f'<div><b class="k">Music skills</b>None. You read, talk and tap a desk.</div></div>'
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
                right=ak_right(r["n"]), cls="rdb" if r["n"] in RDB else "rdc")


# ---------------------------------------------------------------- lesson 1 worksheets
def a1_page(n, watermark=False):
    half = len(W1A_ORDER) // 2
    col = lambda ws, off: "".join(f'<div class="cw"><span class="num">{off + i + 1}.</span><b>{w}</b>{wb()}</div>' for i, w in enumerate(ws))
    inner = (f'<div class="how">Say each word quietly and clap once for every syllable. Write the number of claps in the box.</div>'
             f'<div class="part2">Part A. Count the claps</div>'
             f'<div class="mrow"><div>{col(W1A_ORDER[:half], 0)}</div><div>{col(W1A_ORDER[half:], half)}</div></div>'
             f'<div class="part2" style="margin-top:6pt">Part B. Think about it</div>'
             + fl("The word that needs the most claps is:") + fl("The words that need only one clap are:")
             + '<div class="part2">Part C. Your turn</div>'
             + fl("A word of my own that needs 1 clap:") + fl("A word of my own that needs 2 claps:") + fl("A word of my own that needs 3 claps:"))
    return page(f"Worksheet 1A · {WS_NAMES['1a']}", "WORKSHEET 1A", f"{len(W1A_ORDER)} words", inner, n, watermark, name=True, right=ak_right(1), cls="ws")


def chant_row(label, words, show_words=True, claps_boxes=True, total=True, cp=False):
    bts = ""
    for i in range(4):
        w = words[i].upper() if show_words else "&nbsp;"
        bts += f'<div class="bt"><i>BEAT {i + 1}</i><b>{w}</b>{wb("s") if claps_boxes else ""}</div>'
    tt = f'<div class="tt">Total<span class="wb"></span></div>' if total else ""
    return f'<div class="chant{" cp" if cp else ""}"><div class="lb">{label}</div>{bts}{tt}</div>'


def b1_page(n, watermark=False):
    chs = "".join(chant_row(f"Chant {i + 1}", c) for i, c in enumerate(CHANTS1))
    inner = (f'<div class="how">Each beat holds one word. A one-syllable word gets 1 clap and a two-syllable word gets 2 quick claps. '
             f'Write the claps under each word, then the total for the chant.</div>'
             f'<div class="part2">Part A. Count the chants</div>{chs}'
             + fl("The chant with the most claps is chant number:") + fl("The chant with exactly 6 claps is chant number:")
             + '<div class="part2" style="margin-top:4pt">Part B. Write your own chant</div>'
             f'<div class="how" style="margin:2pt 0 4pt">Write one word in each beat box so that your chant has exactly <b>6 claps</b>. Words you can use: bread, cheese, rice, apple, pizza, sandwich.</div>'
             + chant_row("My chant", [""] * 4, show_words=False, claps_boxes=True, total=True))
    return page(f"Worksheet 1B · {WS_NAMES['1b']}", "WORKSHEET 1B", f"{len(CHANTS1)} chants", inner, n, watermark, name=True, right=ak_right(1), cls="ws")


# ---------------------------------------------------------------- lesson 2 worksheets
def a2_page(n, watermark=False):
    half = len(W2A_ORDER) // 2
    col = lambda ws, off: "".join(f'<div class="cw" style="margin-bottom:9pt"><span class="num">{off + i + 1}.</span><b style="text-transform:none;font-family:\'Source Sans 3\';font-weight:600;letter-spacing:0">{w}</b>{wb("s")}</div>' for i, w in enumerate(ws))
    key = '<div class="pillrow">' + "".join(f"<span>{FAM_LETTER[f]} = {f}</span>" for f in FAMILIES) + "</div>"
    bank = "".join(f'<div class="mt"><div class="lt">{letter(k)}</div><span>{HOW[f]}</span></div>' for k, f in enumerate(BANK_FAM))
    rows = "".join(f'<div class="mj"><div class="bx"></div><b>{f}</b></div>' for f in FAMILIES)
    inner = (f'<div class="how">Write S, W, B or P in the box to show the family of each instrument. Use Reading 2 ({pg("r2")}) to check.</div>{key}'
             f'<div class="part2">Part A. Sort the instruments</div>'
             f'<div class="mrow"><div>{col(W2A_ORDER[:half], 0)}</div><div>{col(W2A_ORDER[half:], half)}</div></div>'
             f'<div class="part2" style="margin-top:4pt">Part B. How does each family make sound? Write the letter of the answer.</div>'
             f'<div class="mrow"><div>{rows}</div><div>{bank}</div></div>')
    return page(f"Worksheet 2A · {WS_NAMES['2a']}", "WORKSHEET 2A", f"{len(W2A_ORDER)} instruments", inner, n, watermark, name=True, right=ak_right(2), cls="ws")


def b2_page(n, watermark=False):
    bank = '<div class="pillrow">' + "".join(f"<span>{w}</span>" for w in RIDDLE_BANK) + "</div>"
    rid = "".join(f'<div class="clue"><b class="ctr" style="flex:0 0 16pt">{i + 1}.</b><div style="flex:1">{escape(r[0])}</div>'
                  f'<div style="flex:0 0 120pt;border-bottom:1pt solid #000;height:16pt"></div></div>' for i, r in enumerate(RIDDLES))
    odd = "".join(f'<div class="ctr" style="margin:0 0 3pt;font-size:11pt">Set {i + 1}</div><div class="oo">' + "".join(f"<span>{w}</span>" for w in ws) + '</div>'
                  f'<div class="fl" style="margin:0 0 8pt"><b>The odd one out is</b><span></span><b>Its family is</b><span></span></div>' for i, (ws, _) in enumerate(ODD))
    inner = (f'<div class="how">Use the word bank. Each word is used once.</div>{bank}'
             f'<div class="part2">Part A. Who am I?</div>{rid}'
             f'<div class="part2" style="margin-top:4pt">Part B. Which one does not belong?</div>'
             f'<div class="how" style="margin:2pt 0 4pt">In each set, three instruments are in the same family. Write the odd one out and its family.</div>{odd}')
    return page(f"Worksheet 2B · {WS_NAMES['2b']}", "WORKSHEET 2B", f"{len(RIDDLES)} riddles", inner, n, watermark, name=True, right=ak_right(2), cls="ws")


# ---------------------------------------------------------------- lesson 3 worksheets
def a3_page(n, watermark=False):
    rows = "".join(f"<tr><td><b>{C[COMPOSERS[i][0]][1]}</b></td><td>{wb()}</td><td>{wb('')}</td><td>{wb()}</td><td>{wb('s')}</td></tr>" for i in W3A_ORDER)
    inner = (f'<div class="how">Use Reading 3 ({pg("r3")}). Fill in each row, then number the composers in the order they were born.</div>'
             f'<div class="part2">Part A. The facts</div>'
             f'<table class="t" style="font-size:11.5pt"><tr><th>Composer</th><th>Born (year)</th><th>Born in (city)</th><th>Died (year)</th><th>Order born</th></tr>{rows}</table>'
             f'<div class="how" style="margin-top:2pt">Order born: 1 means born first and 4 means born last.</div>'
             + '<div class="part2" style="margin-top:6pt">Part B. Think about it</div>'
             + fl("The composer born in the same city where Bach worked:")
             + '<div class="fl"><b>Write one thing that is true for all four composers (see the first paragraph):</b></div>' + lines(3)
             + '<div class="part2" style="margin-top:6pt">Part C. Your turn</div>'
             + '<div class="fl"><b>Which composer would you most like to learn more about, and why?</b></div>' + lines(3))
    return page(f"Worksheet 3A · {WS_NAMES['3a']}", "WORKSHEET 3A", "4 composers", inner, n, watermark, name=True, right=ak_right(3), cls="ws")


def b3_page(n, watermark=False):
    bank = '<div class="pillrow">' + "".join(f"<span>{CSHORT[c[0]]}</span>" for c in COMPOSERS) + "</div>"
    rid = "".join(f'<div class="clue"><b class="ctr" style="flex:0 0 16pt">{i + 1}.</b><div style="flex:1">{escape(r[0])}</div>'
                  f'<div style="flex:0 0 118pt;border-bottom:1pt solid #000;height:16pt"></div></div>' for i, r in enumerate(CLUES3))
    inner = (f'<div class="how">Read each clue and write the composer it describes. A name can be used more than once. Use Reading 3 ({pg("r3")}).</div>{bank}'
             f'<div class="part2">Part A. Who am I?</div>{rid}'
             f'<div class="part2" style="margin-top:6pt">Part B. Your turn</div>'
             + fl("Composer I chose:")
             + '<div class="fl"><b>Two facts from the reading:</b></div>' + lines(3)
             + '<div class="fl"><b>One question I would like to ask this composer:</b></div>' + lines(2))
    return page(f"Worksheet 3B · {WS_NAMES['3b']}", "WORKSHEET 3B", f"{len(CLUES3)} clues", inner, n, watermark, name=True, right=ak_right(3), cls="ws")


# ---------------------------------------------------------------- lesson 4 worksheets
def a4_page(n, watermark=False):
    left = "".join(f'<div class="mj"><div class="bx"></div><b>{i + 1}.</b><span>{t[0]}</span></div>' for i, t in enumerate(TERMS4))
    right = "".join(f'<div class="mt"><div class="lt">{letter(k)}</div><span>{TERMS4[TERMS4_PERM[k]][1]}</span></div>' for k in range(len(TERMS4)))
    inner = (f'<div class="how">Write the letter of the meaning that fits each word. Use Reading 4 ({pg("r4")}) to find proof. Each meaning is used once.</div>'
             f'<div class="mrow"><div><div class="part2">{NUMW[len(TERMS4)].title()} words</div>{left}</div>'
             f'<div><div class="part2">{NUMW[len(TERMS4)].title()} meanings</div>{right}</div></div>'
             f'<div class="part2" style="margin-top:6pt">Use two of the words</div>'
             f'<div class="fl"><b>Write a sentence that describes a sound in the room you are in now, using two of the words:</b></div>{lines(3)}')
    return page(f"Worksheet 4A · {WS_NAMES['4a']}", "WORKSHEET 4A", f"{len(TERMS4)} words", inner, n, watermark, name=True, right=ak_right(4), cls="ws")


def level_text(lv):
    return "medium loud" if lv == "medium" else lv


def sound_grid(mark):
    head = '<tr><th class="rl"></th>' + "".join(f"<th>{i + 1}<br>{s[0]}</th>" for i, s in enumerate(SECTIONS)) + "</tr>"
    body = ""
    for r, lv in enumerate(LEVELS):
        body += f'<tr><td class="rl">{lv}</td>' + "".join(f'<td class="{"on" if mark and LEVEL_OF[s[0]] == r else ""}"></td>' for s in SECTIONS) + "</tr>"
    return f'<table class="sg">{head}{body}</table>'


def b4_page(n, watermark=False):
    secs = "".join(f'<div class="sect"><b>Section {i + 1}, {s[0]}.</b> The tempo is {s[1]}. The music is {level_text(s[2])}. {s[3]}</div>' for i, s in enumerate(SECTIONS))
    inner = (f'<div class="how">A teacher or helper reads the description aloud. This piece is made up for this worksheet, so there is nothing to play. '
             f'Mark one box in each column to show how loud that section is.</div>'
             f'<div class="rd" style="padding-bottom:5pt"><div class="ctr" style="font-size:12pt;margin-bottom:3pt">THE STORM WALK <span style="font-weight:300;font-size:10.5pt">· {NUMW[len(SECTIONS)]} sections</span></div>{secs}</div>'
             f'<div class="part2">Part A. Draw the sound</div>{sound_grid(False)}'
             f'<div class="part2" style="margin-top:2pt">Part B. Questions</div>'
             + fl("Which section is the loudest? Section number:")
             + fl("Which sections are soft? Section numbers:")
             + fl("Which word from Reading 4 fits the tempo of section 3: allegro or adagio?")
             + fl("A mood word for section 5, and why:"))
    return page(f"Worksheet 4B · {WS_NAMES['4b']}", "WORKSHEET 4B", f"{len(SECTIONS)} sections", inner, n, watermark, name=True, right=ak_right(4), cls="ws")


# ---------------------------------------------------------------- lesson 5 worksheets
def a5_page(n, watermark=False):
    one = [w for w in WORDS if claps(w) == 1]
    two = [w for w in WORDS if claps(w) == 2]
    bank = (f'<div class="cols"><div><b class="ctr">1 clap</b><div class="pillrow">' + "".join(f"<span>{w}</span>" for w in one) + '</div></div>'
            f'<div><b class="ctr">2 claps</b><div class="pillrow">' + "".join(f"<span>{w}</span>" for w in two) + '</div></div>'
            f'<div><b class="ctr">0 claps</b><div class="pillrow"><span>rest</span></div></div></div>')
    inner = (f'<div class="how">Work in your group. Build a call line and a response line, four beats each. Put one word, or a rest, in every beat. '
             f'Then count the claps.</div>'
             f'<div class="box" style="margin:2pt 0 6pt"><b>The rules</b><ul class="doc" style="margin:2pt 0 0;padding-left:15pt;font-size:10.6pt">'
             f'<li>Every line has exactly 4 beats.</li><li>The call must have exactly <b>{CALL_TOTAL} claps</b>. The response must have exactly <b>{RESP_TOTAL} claps</b>.</li>'
             f'<li>Use each line with at most one rest. Words may repeat.</li></ul></div>'
             f'<div class="part2">Word bank</div>{bank}'
             f'<div class="part2">Part A. Build the chant</div>'
             + chant_row("Call", [""] * 4, show_words=False) + chant_row("Response", [""] * 4, show_words=False)
             + '<div class="part2" style="margin-top:4pt">Part B. Plan the performance</div>'
             + fl("Our group chant name:") + fl("Who taps the beat:") + fl("The body sound we add (clap, pat knees, stomp…):")
             + '<div class="fl"><b>Our form (A B A, A A B, or your own):</b><span></span></div>')
    return page(f"Worksheet 5A · {WS_NAMES['5a']}", "WORKSHEET 5A", "call and response", inner, n, watermark, name=True, right=ak_right(5), cls="ws")


def b5_page(n, watermark=False):
    dets = "".join(chant_row(f"Chant {k} · line 1", a, cp=True) + chant_row(f"Chant {k} · line 2", b, cp=True)
                   for k, a, b in DETECT)
    forms = '<div class="oo">' + "".join(f"<span>{f}</span>" for f in FORMS) + "</div>"
    inner = (f'<div class="how">A rest counts as 0 claps. Write the claps in the small box next to each word, then the total for each line.</div>'
             f'<div class="part2">Part A. Chant detective</div>{dets}'
             + fl("The chant whose two lines have the same total is chant:")
             + '<div class="part2" style="margin-top:2pt">Part B. Find the form</div>' + forms
             + fl("Circle the one that is A B A. How many sections does it have?")
             + '<div class="part2" style="margin-top:2pt">Part C. Our group</div>'
             + f'<div style="margin:0 0 4pt;font-size:10.8pt">{CB} We kept the beat steady. &nbsp; {CB} Everyone had a part. &nbsp; {CB} We used medium voices.</div>'
             + '<div class="fl"><b>One thing we would change next time:</b></div>' + lines(2))
    return page(f"Worksheet 5B · {WS_NAMES['5b']}", "WORKSHEET 5B", f"{len(DETECT)} chants", inner, n, watermark, name=True, right=ak_right(5), cls="ws")


# ---------------------------------------------------------------- answer keys
TIPS = {1: "A word needs one clap for each syllable. If a student claps a different number, say the word slowly together and tap once for each part: sand-wich is two.",
        2: "If a student asks about an instrument that is not on the page, say it is a good question for the teacher. Only the 16 listed instruments are on these pages.",
        3: "Every date and city in this lesson is in Reading 3, so a student who is stuck can look for the composer's name. Short answers need not match the sample word for word.",
        4: "For Worksheet 4B the marked boxes are a guide: medium is the middle row. A student who marks the right row in each column has understood the description. Mood answers vary.",
        5: "A chant is correct when each line has four beats, no more than one rest and the right clap total (6 for the call, 5 for the response). The words do not need to match the model."}


def key_tbl(rows, widths=None):
    return '<table class="k">' + "".join(f'<tr><td class="q1">{a}</td><td class="q2">{b}</td><td>{c}</td></tr>' for a, b, c in rows) + "</table>"


def reading_key(r):
    rows = []
    for i, q in enumerate(r["qs"]):
        if q["t"] == "mc":
            rows.append((f"Q{i + 1}", letter(q["a"]), escape(q["c"][q["a"]])))
        else:
            rows.append((f"Q{i + 1}", "SA", escape(q["sample"])))
    return f'<div class="kh">Reading {r["n"]}: {escape(r["title"])}</div>' + key_tbl(rows) + '<div class="small">SA = short answer; accept any answer the reading supports.</div>'


def ws_keys(k):
    if k == 1:
        a = key_tbl([(f"{i + 1}", claps(w), w) for i, w in enumerate(W1A_ORDER)])
        a += '<div class="small">Most claps: watermelon (4). One clap: bread, cheese, rice. Part C: answers vary.</div>'
        b = ""
        for i, c in enumerate(CHANTS1):
            b += f'<tr><td class="q1">Chant {i + 1}</td><td class="q2">{CH1_TOTALS[i]}</td><td>{", ".join(f"{w} {claps(w)}" for w in c)}</td></tr>'
        most = CHANTS1.index(max(CHANTS1, key=lambda c: sum(claps(w) for w in c))) + 1
        six = [i + 1 for i, t in enumerate(CH1_TOTALS) if t == 6]
        b = (f'<table class="k">{b}</table><div class="small">Most claps: chant {most}. Exactly 6 claps: chant {six[0]}. '
             f'Part B: any four words (one or two syllables) that total 6, for example {", ".join(CHANT1_SAMPLE)} ({sum(claps(w) for w in CHANT1_SAMPLE)}).</div>')
        return "Worksheet 1A, claps per word", a, "Worksheet 1B, claps per chant", b
    if k == 2:
        a = key_tbl([(f"{i + 1}", W2A_ANSWERS[w], f"{w} ({INSTR[w]})") for i, w in enumerate(W2A_ORDER)])
        a += "<table class='k'>" + "".join(f"<tr><td class='q1'>{f}</td><td class='q2'>{HOW_ANSWERS[f]}</td><td>{HOW[f]}</td></tr>" for f in FAMILIES) + "</table>"
        b = key_tbl([(f"{i + 1}", r[1], "") for i, r in enumerate(RIDDLES)])
        b += "<table class='k'>" + "".join(f"<tr><td class='q1'>Set {i + 1}</td><td class='q2'>{o}</td><td>{INSTR[o]}</td></tr>" for i, (ws, o) in enumerate(ODD)) + "</table>"
        return "Worksheet 2A, family letters and how", a, "Worksheet 2B, riddles and odd one out", b
    if k == 3:
        a = ("<table class='k' style='font-size:11.5pt'><tr><td class='q1'>Composer</td><td class='q2' style='width:34pt'>Born</td><td>City</td><td class='q2' style='width:34pt'>Died</td><td class='q2' style='width:30pt'>Order</td></tr>"
             + "".join(f"<tr><td class='q1'>{CSHORT[COMPOSERS[i][0]]}</td><td class='q2'>{COMPOSERS[i][2]}</td><td>{COMPOSERS[i][3]}</td><td class='q2'>{COMPOSERS[i][4]}</td><td class='q2'>{W3_ORDER_ANS[COMPOSERS[i][0]]}</td></tr>" for i in W3A_ORDER) + "</table>")
        a += ("<div class='small'>Born in the city where Bach worked: Clara Schumann (Leipzig). In common: all four died before 1900 and were born in a place that is part of Germany "
              "or Austria today. Part C: answers vary.</div>")
        b = key_tbl([(f"{i + 1}", CSHORT[r[1]], "") for i, r in enumerate(CLUES3)]) + "<div class='small'>Part B: answers vary; check that the facts are in the reading.</div>"
        return "Worksheet 3A, composer facts", a, "Worksheet 3B, who am I?", b
    if k == 4:
        a = key_tbl([(f"{i + 1}", TERM_ANS[t[0]], t[0]) for i, t in enumerate(TERMS4)]) + "<div class='small'>The sentence will vary.</div>"
        qa = (f"<table class='k'><tr><td class='q1'>Q1</td><td class='q2'>{LOUDEST}</td><td>{SECTIONS[LOUDEST - 1][0]}</td></tr>"
              f"<tr><td class='q1'>Q2</td><td class='q2'>{' and '.join(str(x) for x in SOFT_SECTIONS)}</td><td>soft sections</td></tr>"
              f"<tr><td class='q1'>Q3</td><td class='q2'>{ITALIAN[SECTIONS[2][1]]}</td><td>section 3 is {SECTIONS[2][1]}</td></tr>"
              f"<tr><td class='q1'>Q4</td><td class='q2'>SA</td><td>Calm (slow and soft); any mood with a reason</td></tr></table>")
        b = sound_grid(True) + qa
        return "Worksheet 4A, word match", a, "Worksheet 4B, marked grid and questions", b
    a = (f"<table class='k'><tr><td class='q1'>Call</td><td class='q2'>{sum(claps(w) for w in CHANT5_SAMPLE[0])}</td><td>{', '.join(CHANT5_SAMPLE[0])}</td></tr>"
         f"<tr><td class='q1'>Response</td><td class='q2'>{sum(claps(w) for w in CHANT5_SAMPLE[1])}</td><td>{', '.join(CHANT5_SAMPLE[1])}</td></tr></table>"
         f"<div class='small'>A model chant. Any chant with 4 beats per line, at most one rest per line, {CALL_TOTAL} claps in the call and {RESP_TOTAL} in the response is correct.</div>")
    b = "<table class='k'>" + "".join(f"<tr><td class='q1'>Chant {k2}</td><td class='q2'>{x}, {y}</td><td>{'same total' if x == y else ''}</td></tr>" for k2, x, y in DETECT_TOTALS) + "</table>"
    b += (f"<div class='small'>Same totals: chant {DETECT_EQUAL[0]}. Part B: the A B A pattern, which has {len(ABA_FORMS[0].split())} sections. Part C: answers vary.</div>")
    return "Worksheet 5A, model chant", a, "Worksheet 5B, totals and form", b


def key_page(k, n, watermark=False):
    ha, a, hb, b = ws_keys(k)
    inner = (f'<div class="cols"><div>{reading_key(READINGS[k - 1])}<div class="kh" style="margin-top:6pt">{hb}</div>{b}</div><div><div class="kh">{ha}</div>{a}</div></div>'
             f'<div class="box" style="margin-top:12pt;font-size:11.4pt;line-height:1.3"><b>Marking tip.</b> {TIPS[k]}</div>')
    return page(f"Answer key · {lesson_head(k)}", "ANSWER KEY", f"lesson {k}", inner, n, watermark, ak=True, cls="kp kc" if k == 2 else "kp")


# ---------------------------------------------------------------- note-back, teacher notes, terms
def note_page(n, watermark=False):
    boxes = "".join(f'<div style="margin:0 0 4pt;font-size:10.8pt">{CB} Lesson {k}: {LESSON_NAMES[k]} (pages {prange(f"s{k}", f"b{k}")})</div>' for k in range(1, 6))
    inner = (f'<div class="how">Substitute: please complete this and leave it for the teacher. A few words are enough.</div>'
             + fl("Date and class / period:") + fl("Substitute name:") + fl("Number of students present:")
             + '<div class="part2">Which lesson did we do?</div>' + boxes
             + '<div class="part2">What we finished</div>'
             + f'<div style="margin:0 0 4pt;font-size:10.8pt">{CB} The reading and its questions &nbsp; {CB} Worksheet A &nbsp; {CB} Worksheet B &nbsp; {CB} The optional step</div>'
             + '<div class="part2">How it went</div>' + lines(3)
             + '<div class="part2">Students who were especially helpful</div>' + lines(2)
             + '<div class="part2">Students who need a follow-up (behavior or help)</div>' + lines(2)
             + '<div class="part2">Anything else I should know</div>' + lines(2))
    return page("Note-back form · notes for the teacher", "NOTE-BACK FORM", "leave on my desk", inner, n, watermark)


def teacher_page(n):
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{prange(f, l)}</td><td>{u}</td></tr>" for a, f, l, u in PARTS)
    lt = "".join(f"<tr><td><b>{k}. {LESSON_NAMES[k]}</b></td><td style='white-space:nowrap'>{MINS_TEXT[k]}</td><td>{LESSON_TOPIC[k]}</td></tr>" for k in range(1, 6))
    return (f'<section class="page doc tn"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">{SUBTITLE} · 5 lessons · {TOTAL} pages</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2>'
            f'<p>Five complete lessons for a substitute who is not a music teacher. Each one needs only paper, pencils and the pages: no instrument, no device, no recording '
            f'and no music reading. The sub reads a plain-words script with timed steps, students read a short text and answer five questions, '
            f'and they complete two worksheets. Every lesson has its own answer key.</p>'
            f'<h2>Set up (about 10 minutes, once)</h2><ol>'
            f'<li>Fill in the start page ({pg("start")}): where things are, your behavior plan, who can help.</li>'
            f'<li>Choose the lesson or lessons. Copy the reading and both worksheets for each student (for Lesson 1, pages {IX["r1"]}–{IX["b1"]}).</li>'
            f'<li>Leave the sub script, its answer key and the note-back form ({pg("note")}) in the folder with the overview ({pg("overview")}).</li></ol>'
            f'<h2>Lessons and timing</h2><table class="t"><tr><th>Lesson</th><th>Time</th><th>Topic</th></tr>{lt}</table>'
            f'<p>Times run from the steps that must be done to the total with the one optional step. Each lesson fits a class of {ALL_MIN_LO} to {ALL_MIN_HI} minutes.</p>'
            f'</div><div>'
            f'<h2>What’s inside</h2><table class="t"><tr><th>Part</th><th>Pages</th><th>Use</th></tr>{trs}</table>'
            f'<h2>Standards</h2><p>Supports the National Core Arts Standards for Music: Creating (MU:Cr1.1), Responding (MU:Re7.2) and Connecting (MU:Cn11.0), '
            f'and the Common Core reading standards for informational text, asking and answering questions about a text (RI.3.1, RI.4.1, RI.5.1). Claims are modest: these are one-period sub lessons.</p>'
            f'<h2>About the facts</h2><p>The composer reading uses only widely recorded years and places (birth, death and the city of work). Instrument families follow the usual orchestra grouping. '
            f'No recordings, songs or present-day artists are named. Every question’s answer is found in its reading, and every answer key is computed from the same data as the worksheets.</p>'
            f'<h2>Good to know</h2><ul><li>Prints well in black and white.</li>'
            f'<li>Secular and inclusive. A student who would rather not clap can tap quietly or watch.</li>'
            f'<li>The rhythm lessons use food words only as simple syllable examples.</li></ul>'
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



# ---------------------------------------------------------------- cover art, drawn in code (geometric symbols only)
def hero_svg(w_css, shift=0):
    """Beat boxes with clap dots (from Chant 1), the four family names, and a soft-to-loud line (from the Lesson 4 piece)."""
    box_w, gap, x0 = 186, 18, 21
    fam_w = [150, 210, 120, 200]
    out = []
    dots = [claps(w) for w in CHANTS1[0]]
    for i, c in enumerate(dots):
        x = x0 + i * (box_w + gap)
        out.append(f'<rect x="{x}" y="16" width="{box_w}" height="130" rx="16" fill="#fff" stroke="#000" stroke-width="4"/>')
        out.append(f'<text x="{x + 16}" y="46" font-family="Oswald" font-weight="700" font-size="22">{i + 1}</text>')
        cx = x + box_w / 2
        xs = [cx] if c == 1 else [cx - 32, cx + 32]
        out += [f'<circle cx="{px:.0f}" cy="94" r="19" fill="#000"/>' for px in xs]
    gap2 = (box_w * 4 + gap * 3 - sum(fam_w)) / 3
    x = x0
    for f, w in zip(FAMILIES, fam_w):
        out.append(f'<rect x="{x:.0f}" y="184" width="{w}" height="54" rx="27" fill="#fff" stroke="#000" stroke-width="4"/>')
        out.append(f'<text x="{x + w / 2:.0f}" y="221" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="25" letter-spacing="1">{f.upper()}</text>')
        x += w + gap2
    ys = {"loud": 292, "medium": 335, "soft": 378}
    pts = [(40 + shift + i * 150, ys[s[2]]) for i, s in enumerate(SECTIONS)]
    out.append('<polyline points="' + " ".join(f"{px},{py}" for px, py in pts) + '" fill="none" stroke="#000" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>')
    for i, (px, py) in enumerate(pts):
        out.append(f'<circle cx="{px}" cy="{py}" r="20" fill="#fff" stroke="#000" stroke-width="4"/>')
        out.append(f'<text x="{px}" y="{py + 7}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="20">{i + 1}</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 420" width="{w_css}" style="display:block">{"".join(out)}</svg>'


def cover_page():
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div style="width:7.2in;background:{ACCENT};border-radius:14pt;padding:0.3in 0.32in">{hero_svg("100%", 80)}</div>'
            f'<div class="ctitle"><div class="a">NO-TECH MUSIC</div><div class="b">SUB PLANS</div>'
            f'<div class="c">For the non-music sub · 5 lessons, readings, worksheets and keys</div></div>'
            f'<div class="cband">Grades 3–5 <em>·</em> 5 lessons <em>·</em> {2 * len(READINGS)} worksheets <em>·</em> {TOTAL} pages</div></section>')


def render_page(key, watermark=False):
    n = IX[key]
    if key[0] in "srabk" and len(key) == 2 and key[1].isdigit():
        k = int(key[1])
        return {"s": lambda: script_page(k, n, watermark), "r": lambda: reading_page(READINGS[k - 1], n, watermark),
                "a": lambda: [None, a1_page, a2_page, a3_page, a4_page, a5_page][k](n, watermark),
                "b": lambda: [None, b1_page, b2_page, b3_page, b4_page, b5_page][k](n, watermark),
                "k": lambda: key_page(k, n, watermark)}[key[0]]()
    return {"cover": cover_page, "teacher": lambda: teacher_page(n), "start": lambda: start_page(n, watermark),
            "overview": lambda: overview_page(n, watermark), "note": lambda: note_page(n, watermark), "terms": lambda: terms_page(n)}[key]()


PREVIEW_PICKS = ["start", "s1", "a2", "k2"]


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
        f'<div class="shot" style="position:absolute;left:784px;top:420px;width:158px;transform:rotate(4deg);box-shadow:5px 5px 0 #000"><img src="{mock}"></div>'
        f'<div class="rib" style="left:36px;top:534px;font-size:34px;transform:rotate(-2deg)">No prep</div>'
        f'<div class="rib" style="left:190px;top:540px;font-size:26px;transform:rotate(-2deg);background:{ACCENT};color:#000;border:3px solid #000">Keys included</div>'
        f'<div style="position:absolute;left:48px;width:904px;top:628px;text-align:center">'
        f'<div class="hd" style="font-size:46px;letter-spacing:.03em">No-Tech Music</div>'
        f'<div class="hd" style="font-size:146px;line-height:.9;margin-top:2px">Sub Plans</div>'
        f'<div class="sub" style="font-size:28px;margin-top:8px">For the non-music sub</div></div>'
        f'<div class="ser" style="top:866px;left:48px;right:48px;border-radius:8px">{BRAND} · No-Tech Sub Plan Series</div>'
        f'<div class="band">Grades 3–5 <em>·</em> 5 lessons <em>·</em> {2 * len(READINGS)} worksheets <em>·</em> {TOTAL} pages</div></div>')


def trio(imgs, caps, w=290):
    return "".join(
        f'<div style="width:{w}px;display:flex;flex-direction:column;align-items:center">{shot(imgs[i], w)}'
        f'<div class="lbl" style="font-size:22px;margin-top:20px">{caps[i][0]}</div>'
        f'<div style="font-family:Oswald;font-weight:300;font-size:20px;line-height:1.25;text-align:center;margin-top:8px;width:{w - 20}px">{caps[i][1]}</div></div>'
        for i in range(len(imgs)))


def preview_square_1(img):
    caps = [(PAGE_NAMES["s3"], "Timed steps and the exact words to say"),
            (PAGE_NAMES["r3"], "A short reading with 5 questions"),
            (PAGE_NAMES["a3"], "A worksheet that uses only the reading")]
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:74px;margin-top:26px">Any sub can teach it</div>'
        f'<div class="sub" style="font-size:27px;margin-top:10px">No music background, no tech, no instruments needed</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;padding-bottom:70px">'
        f'<div style="display:flex;gap:22px;align-items:flex-start">{trio(img, caps)}</div>{pill_row(["Script", "Reading", "Worksheets", "Key"])}</div>'
        f'{swm_over(230)}<div class="band">5 lessons <em>·</em> 30 to 45 minutes each <em>·</em> every lesson stands alone</div></div>')


def preview_square_2(a, b):
    pair = "".join(f'<div style="width:380px">{shot(src, 380)}<div class="lbl">{lab}<span>{sub}</span></div></div>'
                   for src, lab, sub in ((a, PAGE_NAMES["b4"], "Draw how loud each section is"),
                                         (b, PAGE_NAMES["k4"], "Marked grid and every answer")))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:26px">Do it, then check it</div>'
        f'<div class="sub" style="font-size:27px;margin-top:8px">An answer key comes with every lesson</div>'
        f'<div style="flex:1;display:flex;align-items:center;padding-bottom:70px"><div style="display:flex;gap:44px;align-items:flex-start">{pair}</div></div>'
        f'{swm_over(230)}<div class="band">Rhythm <em>·</em> instruments <em>·</em> composers <em>·</em> listening <em>·</em> chants</div></div>')


def preview_square_3(imgs):
    cells = "".join(f'<div style="width:196px">{shot(src, 196).replace("8px 8px 0 #000", "5px 5px 0 #000")}'
                    f'<div class="lbl" style="font-size:17px;margin-top:9px">{lab}</div></div>' for src, lab in imgs)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:26px">Everything inside</div>'
        f'<div class="sub" style="font-size:27px;margin-top:8px">{TOTAL} printable pages with teacher notes</div>'
        f'<div style="flex:1;display:flex;align-items:center;padding-bottom:70px"><div class="tg">{cells}</div></div>'
        f'{swm_over(230)}<div class="band">{TOTAL} pages <em>·</em> US Letter PDF <em>·</em> prints in black &amp; white</div></div>')


SHOTS1 = ["s3", "r3", "a3"]
SHOTS2 = ["b4", "k4"]
SHOTS3 = ["start", "overview", "r1", "a1", "b2", "a5", "k5", "note"]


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




def tpt_json(pages):
    return {
        "price": PRICE, "license_price": PRICE,
        "tax_code": "Other Digital Goods - No Physical Media",
        "grades": ["3rd-grade", "4th-grade", "5th-grade"],
        "subjects": ["Music", "Instrumental Music"],
        "tags": ["Lessons", "Worksheets", "Printables", "Activities", "Classroom Management", "Handouts"],
        "formats": ["PDF"],
        "pages": pages,
        "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


NQ = sum(len(r["qs"]) for r in READINGS)
DESC = f"""Need music sub plans that a substitute who is not a music teacher can run? These five no-prep lessons for grades 3–5 need only paper, pencils and the pages: no instruments, no devices, no recordings and no music reading. The sub reads plain-words scripts with timed steps and the exact words to say, and students read, write and clap.

WHAT'S INCLUDED ({TOTAL} pages, PDF, US Letter)
• Cover (1 page)
• Teacher notes with set-up, timing and standards (1 page)
• Sub start page: where things are, behavior plan and what to leave for you (1 page)
• Sub overview: which lesson to pick and what you need (1 page)
• 5 lessons of {ALL_MIN_LO} to {ALL_MIN_HI} minutes, each with a sub script, a student reading with 5 questions and 2 worksheets (20 pages)
• 5 answer keys, one per lesson (5 pages)
• Note-back form for the sub to leave you (1 page)
• Terms of use and thank you (1 page)

THE FIVE LESSONS
1. Clap the Words: steady beat versus rhythm, clapping the syllables of words, building 4-beat chants
2. The Four Families: strings, woodwinds, brass and percussion, learned by reading, with 16 instruments to sort
3. Four Composers: short readings about Bach, Mozart, Beethoven and Clara Schumann, with a fact table and clue match
4. Listening With Words: tempo, dynamics and mood, then draw a described piece. No recording needed
5. Our Class Chant: call and response, body percussion and form, then groups write and perform a chant

HOW IT WORKS
Pick one lesson, or take all five across several days. Each script lists every step with its minutes, what to do and what to say. Students read a short text, answer {NQ // 5} questions, then complete two worksheets that use only the reading. The note-back form tells you how it went.

WHY IT WORKS FOR SUBS
• No technology, no instruments and no music reading needed
• Each lesson stands alone and fits a 30 to 45 minute class
• Every question can be answered from its reading, and answer keys are included
• Not tied to a season, so it works any time of year
• Inclusive and secular. A student who would rather not clap can tap quietly or watch
• Prints well in black and white
• All text, questions and worksheets are original. The composer readings use only widely recorded years and places. No recordings are referred to

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this. Follow the Hudson Beat store for new music resources every week."""


def upload_md():
    parts = "\n".join(f"- {a}: {'page' if f == l else 'pages'} {prange(f, l)}" for a, f, l, _ in PARTS)
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 133)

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

3rd, 4th and 5th grade (`3rd-grade`, `4th-grade`, `5th-grade` in tpt.json).

## 4. Subjects and tags

- Subjects: Music, Instrumental Music
- Tags: Lessons, Worksheets, Printables, Activities, Classroom Management, Handouts

## 5. Resource type

- Sub Plans
- Lesson
- Worksheets

(`tools/tpt.js` does not set resource type; pick these by hand if TpT asks.)

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Cr1.1 (creating), MU:Re7.2 (responding) and MU:Cn11.0 (connecting); Common Core ELA reading informational text RI.3.1, RI.4.1, RI.5.1. Grades 3–5.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 pages, watermarked "PREVIEW"): the sub start page, the Lesson 1 sub script, Worksheet 2A (sort the instruments) and the Lesson 2 answer key.

## 9. Contents

{parts}

## 10. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Run `node tools/tpt.js publish tpt/133-no-tech-music-sub-plans-grades-3-5 --dry-run` first to confirm the tags and tax code.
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




def count(html, needle):
    return html.count(needle)


def verify_data():
    errs = []
    # 1. words, syllables, claps
    for w, s in WORDS.items():
        if s.replace("-", "") != w:
            errs.append(f"syllable split of '{w}' does not spell the word")
    if sorted(W1A_ORDER) != sorted(WORDS) or W1A_ORDER == sorted(W1A_ORDER):
        errs.append("worksheet 1A order must be a scrambled permutation of the words")
    if {w: claps(w) for w in ("bread", "cheese", "rice", "apple", "pizza", "sandwich", "banana", "spaghetti", "lemonade", "watermelon")} != \
            {"bread": 1, "cheese": 1, "rice": 1, "apple": 2, "pizza": 2, "sandwich": 2, "banana": 3, "spaghetti": 3, "lemonade": 3, "watermelon": 4}:
        errs.append("clap counts changed")
    for c in CHANTS1 + [CHANT1_SAMPLE, *CHANT5_SAMPLE]:
        if len(c) != 4 or any(w != "rest" and claps(w) > 2 for w in c):
            errs.append(f"chant {c}: needs 4 beats of one- or two-syllable words")
    if len(set(CH1_TOTALS)) != len(CH1_TOTALS) or CH1_TOTALS.count(6) != 1:
        errs.append("lesson 1 chants: totals must differ and exactly one must be 6")
    if sum(claps(w) for w in CHANT1_SAMPLE) != 6:
        errs.append("lesson 1 sample chant is not 6 claps")
    c5 = [sum(claps(w) for w in CHANT5_SAMPLE[0]), sum(claps(w) for w in CHANT5_SAMPLE[1])]
    if c5 != [CALL_TOTAL, RESP_TOTAL] or any(l.count("rest") > 1 for l in CHANT5_SAMPLE):
        errs.append(f"lesson 5 sample chant breaks its own rules: {c5}")
    if len(DETECT_EQUAL) != 1 or len(ABA_FORMS) != 1:
        errs.append("lesson 5 detective: exactly one chant with equal totals and one A B A form needed")
    for k, a, b in DETECT:
        if len(a) != 4 or len(b) != 4:
            errs.append(f"detective chant {k}: lines need 4 beats")
    # 2. readings vs their questions
    for r in READINGS:
        txt = norm(" ".join(r["paras"])).lower()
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
    t = {r["n"]: norm(" ".join(r["paras"])).lower() for r in READINGS}
    # 3. instruments
    if sorted(W2A_ORDER) != sorted(INSTR) or len(INSTR) != 16:
        errs.append("worksheet 2A must list the 16 instruments once each")
    paras2 = [p.lower() for p in READINGS[1]["paras"]]
    for ins, fam in INSTR.items():
        pp = [p for p in paras2 if p.startswith(fam.lower() + ".")]
        if len(pp) != 1 or ins.lower() not in pp[0]:
            errs.append(f"instrument '{ins}' is not named in the {fam} paragraph of Reading 2")
    for fam, ph in (("Strings", "bow the strings or pluck them"), ("Woodwinds", "blow air into or across"), ("Brass", "buzz their lips into a metal mouthpiece"),
                    ("Percussion", "striking, shaking or scraping")):
        if ph not in t[2]:
            errs.append(f"Reading 2 lacks the phrase behind HOW[{fam}]")
    if sorted(BANK_FAM) != sorted(FAMILIES) or BANK_FAM == FAMILIES:
        errs.append("worksheet 2A part B bank must be a scrambled permutation of the families")
    if sorted(RIDDLE_BANK) != sorted(r[1] for r in RIDDLES) or len(RIDDLES) != 6:
        errs.append("riddle bank must hold exactly the six riddle answers")
    for q, a, ev in RIDDLES:
        if ev.lower() not in t[2]:
            errs.append(f"riddle '{a}': evidence '{ev}' not in Reading 2")
    for ws, o in ODD:
        fams = [INSTR[w] for w in ws]
        if o not in ws or fams.count(INSTR[o]) != 1 or len(set(f for w, f in zip(ws, fams) if w != o)) != 1:
            errs.append(f"odd-one-out set {ws}: exactly one instrument must differ in family")
    # 4. composers
    for key, name, b, bc, d, dc in COMPOSERS:
        if f"born in {b} in {bc.lower()}" not in t[3] or f"died in {d}" not in t[3] and f"died in {dc.lower()} in {d}" not in t[3]:
            errs.append(f"{name}: birth/death facts do not match Reading 3")
    if "age of 35" not in t[3] or C["mozart"][4] - C["mozart"][2] != 35:
        errs.append("Mozart's age in the reading does not equal his death year minus birth year")
    if sorted(W3A_ORDER) != [0, 1, 2, 3] or W3A_ORDER == sorted(W3A_ORDER):
        errs.append("worksheet 3A rows must be scrambled")
    if BORN_ORDER != ["bach", "mozart", "beethoven", "clara"]:
        errs.append("birth order changed")
    for q, who, ev in CLUES3:
        if ev.lower() not in t[3]:
            errs.append(f"clue '{q}': evidence '{ev}' not in Reading 3")
    if max(c[4] for c in COMPOSERS) >= 1900 or "died before the year 1900" not in t[3]:
        errs.append("the 'all died before 1900' statement does not match the data")
    # 5. listening words and the piece
    if sorted(TERMS4_PERM) != list(range(len(TERMS4))) or TERMS4_PERM == list(range(len(TERMS4))):
        errs.append("worksheet 4A meaning order must be a scrambled permutation")
    for term, _ in TERMS4:
        if term not in t[4]:
            errs.append(f"term '{term}' not in Reading 4")
    for s in SECTIONS:
        if s[1] not in ("slow", "medium", "fast") or s[2] not in LEVELS:
            errs.append(f"section {s[0]}: unknown tempo or level")
    if [s[2] for s in SECTIONS].count("loud") != 1 or SOFT_SECTIONS != [1, 5] or LOUDEST != 3 or SECTIONS[2][1] != "fast":
        errs.append("the piece no longer matches the worksheet 4B questions")
    for w in ("forte means loud", "piano means soft", "allegro means fast", "adagio means slow"):
        if w not in t[4]:
            errs.append(f"Reading 4 lacks '{w}'")
    # 6. lesson scripts
    for k, st in STEPS.items():
        if not 30 <= MIN_SHORT[k] and not MIN_FULL[k] <= 45:
            errs.append(f"lesson {k} timing out of range")
        if MIN_SHORT[k] < 30 or MIN_FULL[k] > 45 or MIN_FULL[k] - MIN_SHORT[k] != 5 or not st[-1][1] or any(s[1] for s in st[:-1]):
            errs.append(f"lesson {k}: needs 30-45 minutes, with one 5-minute optional last step (got {MIN_SHORT[k]}/{MIN_FULL[k]})")
        for s in st:
            for m in re.findall(r"page (\d+)", s[3]):
                if not 1 <= int(m) <= TOTAL:
                    errs.append(f"lesson {k}: step cites missing page {m}")
    if len(PLAN) != len(set(PLAN)) or PLAN[0] != "cover" or PLAN[-1] != "terms" or TOTAL != 31:
        errs.append(f"plan order or total ({TOTAL})")
    covered = set()
    for _, a, b, _ in PARTS:
        covered |= set(PLAN[IX[a] - 1:IX[b]])
    if covered | {"cover"} != set(PLAN):
        errs.append(f"teacher table misses pages: {sorted(set(PLAN) - covered - {'cover'})}")
    # 7. drawn counts equal the data
    h = {k: render_page(k) for k in PLAN}
    if count(h["a1"], 'class="cw"') != len(W1A_ORDER):
        errs.append("worksheet 1A: one box per word")
    if count(h["b1"], 'class="chant"') != len(CHANTS1) + 1 or count(h["b1"], 'class="bt"') != 4 * (len(CHANTS1) + 1):
        errs.append("worksheet 1B: chant rows or beat boxes do not equal the data")
    if count(h["a2"], 'class="cw"') != 16 or count(h["a2"], 'class="mt"') != 4 or count(h["a2"], 'class="mj"') != 4 or "16 instruments" not in h["a2"]:
        errs.append("worksheet 2A: drawn items do not equal the data")
    if count(h["b2"], 'class="clue"') != len(RIDDLES) or count(h["b2"], 'class="oo"') != len(ODD):
        errs.append("worksheet 2B: riddles or sets")
    if count(h["a3"], "<tr><td><b>") != 4 or "4 composers" not in h["a3"]:
        errs.append("worksheet 3A: composer rows")
    if count(h["b3"], 'class="clue"') != len(CLUES3):
        errs.append("worksheet 3B: clue count")
    if count(h["a4"], 'class="mj"') != 8 or count(h["a4"], 'class="mt"') != 8 or "Eight words" not in h["a4"]:
        errs.append("worksheet 4A: items")
    if count(h["b4"], 'class="sect"') != len(SECTIONS) or "five sections" not in h["b4"] or count(h["b4"], "<td class=\"\"></td>") != 15 or count(h["k4"], '<td class="on">') != 5:
        errs.append("worksheet 4B / key: sections or grid cells")
    if count(h["a5"], 'class="chant') != 2 or count(h["b5"], 'class="chant') != 2 * len(DETECT):
        errs.append("lesson 5 worksheets: chant rows")
    for r in READINGS:
        k = f"r{r['n']}"
        if count(h[k], 'class="q"') != len(r["qs"]) or count(h[k], 'class="opts"') != 3 or count(h[k], "<i>") != len(r["words"]):
            errs.append(f"Reading {r['n']}: drawn questions/options/chips do not match the data")
        if f"{len(r['qs'])} questions" not in h[k]:
            errs.append(f"Reading {r['n']}: header count")
    for k in range(1, 6):
        if len(re.findall(r"<table class=.k.[ >]", h[f"k{k}"])) + count(h[f"k{k}"], 'class="sg"') < 3:
            errs.append(f"key {k}: too few tables")
    for k, tx in h.items():
        low = re.sub(r"<[^>]+>", " ", tx.lower())
        for bad in BANNED:
            if re.search(rf"\b{bad}\b", low):
                errs.append(f"page {k} mentions '{bad}'")
        if re.search(r"\bai\b", low):
            errs.append(f"page {k} mentions AI")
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
    for need in ("5 lessons", f"{2 * len(READINGS)} worksheets", f"{TOTAL} pages", "Grades 3–5"):
        if need not in txt:
            errs.append(f"cover lacks '{need}'")
    return errs


def key_text_errors(flat):
    """The answers printed in the PDF's key pages equal the checked data (read back with pdftotext -layout, so rows stay on one line)."""
    errs = []
    plain = flat
    flat = [norm(subprocess.run(["pdftotext", "-layout", "-f", str(i + 1), "-l", str(i + 1), PDF, "-"], capture_output=True, text=True, check=True).stdout)
            for i in range(len(flat))]
    for k in range(1, 6):
        kp = flat[IX[f"k{k}"] - 1]
        r = READINGS[k - 1]
        for i, q in enumerate(r["qs"]):
            want = f"Q{i + 1} {letter(q['a']) if q['t'] == 'mc' else 'SA'} "
            if want not in kp:
                errs.append(f"Key {k}: '{want.strip()}' not found")
            if q["t"] == "mc" and norm(q["c"][q["a"]]) not in plain[IX[f"k{k}"] - 1]:
                errs.append(f"Key {k}: Q{i + 1} answer text not found")
    k1, k2, k3, k4, k5 = (flat[IX[f"k{k}"] - 1] for k in range(1, 6))
    for i, w in enumerate(W1A_ORDER):
        if f"{i + 1} {claps(w)} {w}" not in k1:
            errs.append(f"Key 1: row {i + 1} not found")
    for i, c in enumerate(CHANTS1):
        if f"Chant {i + 1} {CH1_TOTALS[i]} " not in k1:
            errs.append(f"Key 1: chant {i + 1} total not found")
    for i, w in enumerate(W2A_ORDER):
        if f"{i + 1} {W2A_ANSWERS[w]} {w} ({INSTR[w]})" not in k2:
            errs.append(f"Key 2: instrument {w} not found")
    for f in FAMILIES:
        if f"{f} {HOW_ANSWERS[f]}" not in k2:
            errs.append(f"Key 2: how-row {f} not found")
    for i, r in enumerate(RIDDLES):
        if f"{i + 1} {r[1]}" not in k2:
            errs.append(f"Key 2: riddle {i + 1} not found")
    for i, (ws, o) in enumerate(ODD):
        if f"Set {i + 1} {o} {INSTR[o]}" not in k2:
            errs.append(f"Key 2: odd set {i + 1} not found")
    for i in W3A_ORDER:
        c = COMPOSERS[i]
        if f"{CSHORT[c[0]]} {c[2]} {c[3]} {c[4]} {W3_ORDER_ANS[c[0]]}" not in k3:
            errs.append(f"Key 3: {c[1]} not found")
    for i, cl in enumerate(CLUES3):
        if f"{i + 1} {CSHORT[cl[1]]}" not in k3:
            errs.append(f"Key 3: clue {i + 1} not found")
    for i, t in enumerate(TERMS4):
        if f"{i + 1} {TERM_ANS[t[0]]} {t[0]}" not in k4:
            errs.append(f"Key 4: term {t[0]} not found")
    if f"Q1 {LOUDEST}" not in k4 or "Q2 1 and 5" not in k4 or "Q3 allegro" not in k4:
        errs.append("Key 4: questions not found")
    for lab, ch in zip(("Call", "Response"), CHANT5_SAMPLE):
        if f"{lab} {sum(claps(w) for w in ch)} {', '.join(ch)}" not in k5:
            errs.append(f"Key 5: model {lab} not found")
    for k2_, x, y in DETECT_TOTALS:
        if f"Chant {k2_} {x}, {y}" not in k5:
            errs.append(f"Key 5: detective chant {k2_} not found")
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
            errs.append(f"lesson {k} script minutes add to {sum(mins[1:])}, not {MIN_FULL[k]}")
        if f"{MIN_SHORT[k]} to {MIN_FULL[k]} minutes" not in sp:
            errs.append(f"lesson {k} script time range missing")
        for key in (f"r{k}", f"a{k}", f"b{k}"):
            if f"page {IX[key]}" not in sp:
                errs.append(f"lesson {k} script does not point to {key} (page {IX[key]})")
        if f"page {IX[f'k{k}']}" not in sp or f"page {IX['note']}" not in sp:
            errs.append(f"lesson {k} script lacks the key or note-back page")
    ov = flat[IX["overview"] - 1]
    for k in range(1, 6):
        if MINS_TEXT[k] not in ov or prange(f's{k}', f'b{k}') not in ov or f"key {IX[f'k{k}']}" not in ov:
            errs.append(f"overview row {k} times or pages wrong")
    nb = flat[IX["note"] - 1]
    for k in range(1, 6):
        if f"pages {prange(f's{k}', f'b{k}')}" not in nb:
            errs.append(f"note-back form: lesson {k} page range wrong")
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
        if any(re.search(rf"\b{b}\b", low) for b in BANNED) or re.search(r"\bai\b", low):
            errs.append("UPLOAD.md: description uses a banned word")
        for need in (f"({TOTAL} pages", "leave a rating", "Follow the Hudson Beat store", "5 lessons", "(20 pages)", "(5 pages)",
                     f"{ALL_MIN_LO} to {ALL_MIN_HI} minutes"):
            if need not in d:
                errs.append(f"UPLOAD.md: description lacks '{need}'")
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
    print(f"CHECK OK: {NQ} questions across {len(READINGS)} readings each tied to an evidence phrase found in its reading (data and printed PDF text); "
          f"answer keys read back from the PDF for {NQ} questions, {len(W1A_ORDER)} words, {len(CHANTS1)} chants, {len(INSTR)} instruments, {len(RIDDLES)} riddles, "
          f"{len(COMPOSERS)} composers, {len(CLUES3)} clues, {len(TERMS4)} terms, {len(SECTIONS)} sections and {len(DETECT)} detective chants; "
          f"5 lessons of {'/'.join(f'{MIN_SHORT[k]}-{MIN_FULL[k]}' for k in range(1, 6))} min; {TOTAL} Letter pages, footers, page references ok; "
          f"only Oswald/Source Sans 3, all embedded; preview {len(PREVIEW_PICKS)} watermarked pages; images 2000x2000, edges ok; layout ok; tpt.json and UPLOAD.md ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
