#!/usr/bin/env python3
"""Middle School Music Sub Plans, Grades 6-8 (TpT 143): build the resource and verify it.

    python3 gen.py            build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --lowres   same, but square images at scale 1 (self-check only; --check rejects them)
    python3 gen.py --check    verify readings against their answer keys, counts, pages, fonts, images and files

Five stand-alone days for a substitute with no music background (35-45 minutes each): song form, film music, music careers,
world music and a listening log. Every day has a sub script in plain words (timed steps and words to say), a student reading
with 5 questions, two worksheets and an answer key; one page of exit tickets closes the set. Front pages: where things are,
behavior plan, a sub-friendly overview. A note-back form for the sub. No instruments, devices, recordings or music reading
are needed; the sub only reads aloud, keeps time and calls letters.

Every question's evidence phrase must occur in its reading (checked in the data and again in the PDF text), every answer key is
computed from the same data and read back from the PDF, drawn counts equal the numbers printed in the text, syllable counts and
cue-sheet times come from one table each, and page references are computed from the page plan.
All text is original. Facts are listed with their sources in SOURCES.md. Rendering uses Playwright + Chromium through
../tools/render.js, fonts from ../fonts. Built from the structure of tpt/133 and tpt/007.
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
HERO = os.path.join(HERE, "art", "hero-folder.png")

SLUG = "middle-school-music-sub-plans-grades-6-8"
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
TITLE = "Middle School Music Sub Plans"
SUBTITLE = "No Prep, No Tech · Grades 6–8"
LISTING_TITLE = "Middle School Music Sub Plans Grades 6-8 | 5 Days | No Prep, No Tech"
PRICE = "8.00"
LOW_RES = "--lowres" in sys.argv

BANNED = ("christmas", "xmas", "santa", "hanukkah", "chanukah", "kwanzaa", "halloween", "thanksgiving", "easter",
          "youtube", "spotify", "checked by hand", "handmade", "classroom-tested", "hand-checked", "artificial intelligence",
          "chatgpt", "claude", "qr code", "website", "video")


def letter(i):
    return "ABCDEFGHIJKLMNOP"[i]


# ---------------------------------------------------------------- page plan
LESSON_NAMES = {1: "Song Form", 2: "Film Music", 3: "Music Careers", 4: "World Music", 5: "Listening Log"}
LESSON_TOPIC = {1: "Letters, maps and the plan of a song", 2: "How music tells a movie's story", 3: "Who makes music happen",
                4: "Instruments and traditions around the world", 5: "Listening like a musician, no recording"}
WS_NAMES = {"1a": "Read the map", "1b": "Match and build", "2a": "Match the scene", "2b": "Cue sheet and motif",
            "3a": "Job match", "3b": "Job ad and budget", "4a": "Sort the instruments", "4b": "Place and sound",
            "5a": "Name the element", "5b": "Classroom soundscape"}
READ_NAMES = {1: "Maps of Music", 2: "Music at the Movies", 3: "Who Makes Music Happen", 4: "Sounds Around the World",
              5: "Listening Like a Musician"}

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


# ---------------------------------------------------------------- day 1 data: song form
# each song: title, sections as (name, ref); ref None = new music, else the 1-based number of the earlier section with the same music
SONGS = [
    ("Song 1", [("Verse", None), ("Verse", 1), ("Chorus", None), ("Verse", 1), ("Chorus", 3)]),
    ("Song 2", [("Intro", None), ("Verse", None), ("Chorus", None), ("Verse", 2), ("Chorus", 3), ("Bridge", None), ("Chorus", 3), ("Outro", 1)]),
    ("Song 3", [("Theme", None), ("Contrast", None), ("Theme", 1)]),
    ("Song 4", [("Refrain", None), ("Episode", None), ("Refrain", 1), ("Episode", None), ("Refrain", 1)]),
    ("Song 5", [("Part", None), ("Part", 1), ("Part", None), ("Part", 3), ("Part", 1), ("Part", None), ("Part", 6), ("Part", None), ("Part", 8)]),
]


def form_letters(secs):
    out, nxt = [], 0
    for _, ref in secs:
        if ref is None:
            out.append(letter(nxt))
            nxt += 1
        else:
            out.append(out[ref - 1])
    return out


SONG_FORMS = [form_letters(s) for _, s in SONGS]
SONG_FORM_TEXT = ["".join(f) for f in SONG_FORMS]
FORM_DEFS = [  # (letters, description); worksheet 1B part A matches description -> letters bank
    ("ABA", "A first section, a different section, then the first section comes back."),
    ("AABA", "The first section is played twice, a different section follows, then the first returns."),
    ("ABACA", "A main section keeps coming back between different sections (a rondo)."),
    ("AB", "Two different sections, each played once."),
    ("AABB", "Two different sections, each played twice."),
    ("ABCD", "Four different sections and no section comes back."),
]
FORM_BANK_ORDER = [3, 0, 5, 1, 4, 2]       # bank slot k (A..F) holds FORM_DEFS[FORM_BANK_ORDER[k]]
FORM_ANS = {FORM_DEFS[FORM_BANK_ORDER[k]][0]: letter(k) for k in range(6)}
CHORUS = ["Foot-steps tap-ping on the street", "Count the beats, keep time", "Hands to-geth-er, rise and fall", "Then we do it all a-gain"]
ABAB = "".join(form_letters([("Verse", None), ("Chorus", None), ("Verse", 1), ("Chorus", 2)]))


def syl(line):
    return sum(len(w.split("-")) for w in line.replace(",", "").split())


# ---------------------------------------------------------------- day 2 data: film music
SCENES2 = [  # scene, tempo, dynamics, mood
    ("A cat sneaks across a dark kitchen at night.", "slow", "soft", "mysterious"),
    ("Two cars race across a bridge at full speed.", "fast", "loud", "exciting"),
    ("The sun rises over a still, quiet lake.", "slow", "soft", "calm"),
    ("A school team wins the championship game.", "fast", "loud", "joyful"),
    ("A giant wades out of the sea toward a town.", "slow", "loud", "threatening"),
    ("A child waves goodbye at a train station.", "slow", "soft", "sad"),
]
MOOD_BANK = ["joyful", "sad", "mysterious", "threatening", "calm", "exciting"]      # bank slot k (A..F)
MOOD_ANS = {m: letter(i) for i, m in enumerate(MOOD_BANK)}
CUES = [  # name, start (s), end (s); scene length 180 s
    ("Quiet opening", 0, 35), ("Hero spots trouble", 40, 55), ("The chase", 55, 130), ("Cliff-edge pause", 145, 160), ("Rescue and relief", 160, 180)]
SCENE_LEN = 180
CUE_LEN = [e - s for _, s, e in CUES]
CUE_TOTAL = sum(CUE_LEN)
CUE_SILENT = SCENE_LEN - CUE_TOTAL


def mmss(t):
    return f"{t // 60}:{t % 60:02d}"


# ---------------------------------------------------------------- day 3 data: music jobs
JOBS = [  # job, what the person does (each phrase is printed word for word in Reading 3)
    ("composer", "writes new music for others to play"),
    ("conductor", "leads an ensemble, keeps the tempo and shapes the sound"),
    ("recording engineer", "places microphones and balances the sounds in a recording"),
    ("luthier", "builds and repairs string instruments such as violins and guitars"),
    ("music teacher", "helps students learn to play, sing, listen and create"),
    ("music therapist", "uses music to help people work toward health goals"),
    ("stage manager", "runs the schedule and the stage during a performance"),
    ("music librarian", "organizes and lends out the written music an ensemble plays"),
]
JOB_ORDER = [5, 2, 7, 0, 3, 6, 1, 4]       # worksheet 3A prints the descriptions of JOBS[JOB_ORDER[k]] as slot k (A..H)
JOB_ANS = {JOBS[JOB_ORDER[k]][0]: letter(k) for k in range(8)}
CALLS = [("A violin has a crack in its top.", "luthier"), ("The recording sounds muddy and the singer is too quiet.", "recording engineer"),
         ("The school play needs brand-new music.", "composer"), ("The concert starts in ten minutes and the schedule is a mess.", "stage manager"),
         ("The band needs the written parts for every player.", "music librarian")]
CALL_BANK = ["luthier", "recording engineer", "composer", "stage manager", "music librarian"]
CONCERT = {"tickets": 84, "price": 5, "bake": 63, "costs": [("Printing programs", 38), ("Chair rental", 55), ("Posters", 17)], "goal": 350}
C_INCOME = CONCERT["tickets"] * CONCERT["price"] + CONCERT["bake"]
C_COST = sum(v for _, v in CONCERT["costs"])
C_PROFIT = C_INCOME - C_COST

# ---------------------------------------------------------------- day 4 data: world music
GROUPS4 = [("Idiophone", "I", "the body of the instrument vibrates"), ("Membranophone", "M", "a stretched skin vibrates"),
           ("Chordophone", "C", "strings vibrate"), ("Aerophone", "A", "moving air vibrates")]
INSTR4 = [  # name, place, group
    ("gamelan", "Indonesia", "Idiophone"), ("taiko", "Japan", "Membranophone"), ("djembe", "West Africa", "Membranophone"),
    ("tabla", "India", "Membranophone"), ("sitar", "India", "Chordophone"), ("koto", "Japan", "Chordophone"),
    ("panpipes", "the Andes", "Aerophone"), ("shakuhachi", "Japan", "Aerophone"), ("steelpan", "Trinidad and Tobago", "Idiophone")]
W4A_ORDER = ["steelpan", "koto", "taiko", "panpipes", "gamelan", "tabla", "shakuhachi", "djembe", "sitar"]
PLACES = ["India", "Trinidad and Tobago", "Japan", "West Africa", "Indonesia", "the Andes"]     # bank slot k (A..F)
W4B_ORDER = ["djembe", "sitar", "gamelan", "steelpan", "shakuhachi", "panpipes", "taiko", "tabla", "koto"]
GROUP_OF = {n: g for n, _, g in INSTR4}
PLACE_OF = {n: p for n, p, _ in INSTR4}
GL = {g: l for g, l, _ in GROUPS4}

# ---------------------------------------------------------------- day 5 data: listening
ELEMENTS = ["pitch", "duration", "dynamics", "tempo", "timbre", "texture"]
EL_BANK = ["timbre", "tempo", "pitch", "texture", "dynamics", "duration"]      # bank slot k (A..F)
EL_LETTER = {e: letter(i) for i, e in enumerate(EL_BANK)}
PHRASES5 = [("A whistle is very high.", "pitch"), ("The note lasts for five seconds.", "duration"),
            ("The drumming gets softer and softer.", "dynamics"), ("The sound is scratchy, like sandpaper.", "timbre"),
            ("Three patterns play at the same time.", "texture"), ("A deep, low rumble.", "pitch"),
            ("The tapping gets faster and faster.", "tempo"), ("Someone whispers.", "dynamics"),
            ("A bell sounds clear and ringing.", "timbre"), ("A very short click.", "duration")]
SAMPLE_LOG = [("Hallway bell", "high", "loud", "short"), ("Ceiling lights hum", "low", "soft", "long"),
              ("Chair scraping", "high", "medium", "short"), ("Truck far away", "low", "medium", "long"),
              ("Pencil tapping", "high", "soft", "short")]
LOG_LOW = [r[0] for r in SAMPLE_LOG if r[1] == "low"]
LOG_LONG = sum(1 for r in SAMPLE_LOG if r[3] == "long")
LOG_LOUD = [r[0] for r in SAMPLE_LOG if r[2] == "loud"]
LOG_HS = [r[0] for r in SAMPLE_LOG if r[1] == "high" and r[2] == "soft"]

# ---------------------------------------------------------------- readings
READINGS = [
    {"n": 1, "title": READ_NAMES[1], "words": ["form", "verse", "chorus", "bridge"],
     "paras": ["Every piece of music has a plan. The plan is called its form, and musicians describe it with letters. When a section of music comes back unchanged, "
               "it gets the same letter again. When a new section begins, it gets the next new letter. The first section is A. If something new follows, it is B.",
               "Many pieces are built from a few familiar patterns. Binary form is A B: two different sections. Ternary form is A B A: the first section returns after a contrast, "
               "which gives the piece a feeling of coming home. Rondo form has a main section that keeps coming back between different sections, such as A B A C A.",
               "Songs use their own names for sections. A verse repeats the same music with new words each time. A chorus has the same words and the same music each time, "
               "and it is often the part people remember. A bridge is a contrasting section that usually appears once, late in the song, before the last chorus. "
               "An introduction starts the piece and an outro ends it.",
               "Early in the twentieth century, many popular songs used a thirty-two-bar plan called A A B A: the first section is played twice, "
               "a contrasting section follows, and the first section comes back.",
               "Composers of every period have used these plans. Scott Joplin’s Maple Leaf Rag, published in 1899, has the form A A B B A C C D D: "
               "four different sections, and the first one returns once in the middle. Knowing the form is like having a map. You always know where you are, and you can guess what is coming next."],
     "qs": [
         {"t": "mc", "q": "What does the form of a piece describe?", "c": ["Its plan of sections", "Its speed", "How loud it is", "Who wrote it"], "a": 0, "ev": "the plan is called its form"},
         {"t": "mc", "q": "In the rondo A B A C A, which section keeps coming back?", "c": ["Section A", "Section B", "Section C", "None of them"], "a": 0, "ev": "a main section that keeps coming back"},
         {"t": "mc", "q": "What is a bridge?", "c": ["A contrasting section that usually appears once", "The words that repeat every time", "The first section of every song", "The loudest note"], "a": 0, "ev": "a contrasting section that usually appears once"},
         {"t": "sa", "q": "How many different sections does Maple Leaf Rag have, and which one returns in the middle?", "sample": "Four different sections (A, B, C and D); section A returns in the middle.", "ev": "four different sections"},
         {"t": "sa", "q": "How is a verse different from a chorus?", "sample": "A verse repeats the music with new words each time; a chorus has the same words and music each time.", "ev": "a verse repeats the same music with new words each time"},
     ]},
    {"n": 2, "title": READ_NAMES[2], "words": ["leitmotif", "tempo", "dynamics", "diegetic"],
     "paras": ["A film is made of pictures and sound, and music is one of the strongest tools a filmmaker has. Music can tell the audience how to feel before a character says a single word.",
               "Music in movies is older than recorded sound. Silent films were shown in theaters with live musicians, often a pianist or an organist, who played along with the pictures. "
               "Sound recorded on the film itself became common in the late 1920s, and since then most films have had a composer write music for them.",
               "A composer changes three main things to fit a scene. Tempo, the speed, can make a scene feel tense or peaceful. Dynamics, how loud or soft the music is, can show danger or calm. "
               "Instruments matter too: low, slow sounds often feel heavy or threatening, while high, light sounds can feel playful or magical.",
               "Film composers also use a leitmotif, a short musical idea linked to a character, a place or an idea. The technique is strongly linked to the nineteenth-century opera composer Richard Wagner, "
               "who gave many of his characters their own themes. When a leitmotif returns in a new tempo or with different instruments, the audience feels the story change.",
               "Not all film music is meant to be heard by the characters. Music that the characters can hear, such as a band playing in a café scene, is called diegetic music. "
               "Music that only the audience hears, such as music that swells during a chase, is non-diegetic."],
     "qs": [
         {"t": "mc", "q": "How were silent films usually shown?", "c": ["With live musicians in the theater", "With a voice recorded on the film", "With no music at all", "With a chorus on stage"], "a": 0, "ev": "with live musicians"},
         {"t": "mc", "q": "What is a leitmotif?", "c": ["A short musical idea linked to a character, place or idea", "A very loud ending", "The speed of the music", "A song with words"], "a": 0, "ev": "a short musical idea linked to a character"},
         {"t": "mc", "q": "A band plays in a café scene and the characters can hear it. What kind of music is that?", "c": ["Diegetic", "Non-diegetic", "A leitmotif", "Silence"], "a": 0, "ev": "music that the characters can hear"},
         {"t": "sa", "q": "Name two things a composer can change to fit a scene.", "sample": "The tempo, the dynamics or the instruments (any two).", "ev": "a composer changes three main things to fit a scene"},
         {"t": "sa", "q": "Which nineteenth-century opera composer is linked with leitmotifs?", "sample": "Richard Wagner.", "ev": "richard wagner"},
     ]},
    {"n": 3, "title": READ_NAMES[3], "words": ["composer", "conductor", "luthier", "ensemble"],
     "paras": ["Behind every concert, recording and film score is a team. Some music jobs happen on stage, but many happen out of sight.",
               "A composer writes new music for others to play. A conductor leads an ensemble, keeps the tempo and shapes the sound. "
               "The conductor’s gestures tell the players when to start, how loud to play and when to stop.",
               "A recording engineer places microphones and balances the sounds in a recording so that every part can be heard. "
               "A luthier builds and repairs string instruments such as violins and guitars, working mostly by hand with wood, tools and a good ear.",
               "A music teacher helps students learn to play, sing, listen and create. A music therapist uses music to help people work toward health goals, and has special training to do so. "
               "A stage manager runs the schedule and the stage during a performance, so that the musicians can focus on playing. "
               "A music librarian organizes and lends out the written music an ensemble plays.",
               "Many people in music do more than one of these jobs. A trumpet player might perform in a band, teach lessons and arrange music for local groups. "
               "Careers usually begin with practice, study and a lot of listening, and each job needs skills beyond playing, such as reading carefully, planning and working with other people."],
     "qs": [
         {"t": "mc", "q": "Who leads an ensemble and keeps the tempo?", "c": ["A composer", "A conductor", "A stage manager", "A luthier"], "a": 1, "ev": "leads an ensemble, keeps the tempo"},
         {"t": "mc", "q": "What does a luthier do?", "c": ["Builds and repairs string instruments", "Balances sounds in a recording", "Runs the stage schedule", "Writes new music"], "a": 0, "ev": "builds and repairs string instruments"},
         {"t": "mc", "q": "Which worker has special training in using music for health goals?", "c": ["Music teacher", "Music librarian", "Music therapist", "Recording engineer"], "a": 2, "ev": "has special training to do so"},
         {"t": "sa", "q": "Describe one way a trumpet player might work in music besides performing.", "sample": "Teach lessons or arrange music for local groups.", "ev": "teach lessons and arrange music"},
         {"t": "sa", "q": "Name one skill besides playing that music jobs need.", "sample": "Reading carefully, planning or working with other people (any one).", "ev": "reading carefully, planning and working with other people"},
     ]},
    {"n": 4, "title": READ_NAMES[4], "words": ["idiophone", "membranophone", "chordophone", "aerophone"],
     "paras": ["People everywhere make music, and the instruments they have built are as varied as the places they come from. In 1914 two scholars, Erich von Hornbostel and Curt Sachs, "
               "published a way to sort instruments by how they make sound. Their system is still widely used and has four main groups.",
               "Idiophones make sound when the body of the instrument itself vibrates. The gamelan, an ensemble from Java and Bali in Indonesia, is built mostly from bronze gongs and metal bars. "
               "So is the steelpan, a metal instrument created in Trinidad and Tobago in the 1930s and 1940s from oil drums.",
               "Membranophones make sound with a stretched skin or membrane, which means they are drums. Examples are the taiko of Japan, "
               "the djembe, a hand drum from West Africa, and the tabla, a pair of hand drums from India.",
               "Chordophones make sound with vibrating strings. The sitar of India and the koto of Japan are both plucked. Aerophones make sound with moving air. "
               "The panpipes of the Andes in South America are tubes of different lengths tied together, and the shakuhachi of Japan is a bamboo flute.",
               "When you learn about music from another culture, remember that it belongs to the people who made it. Learn the name of the instrument, the place it comes from and, "
               "when you can, who plays it and why."],
     "qs": [
         {"t": "mc", "q": "Which group makes sound with a stretched skin?", "c": ["Idiophones", "Membranophones", "Chordophones", "Aerophones"], "a": 1, "ev": "a stretched skin or membrane"},
         {"t": "mc", "q": "Where does the gamelan come from?", "c": ["Japan", "The Andes", "Java and Bali in Indonesia", "Trinidad and Tobago"], "a": 2, "ev": "from java and bali in indonesia"},
         {"t": "mc", "q": "In which year did Hornbostel and Sachs publish their system?", "c": ["1814", "1914", "1944", "2014"], "a": 1, "ev": "in 1914"},
         {"t": "sa", "q": "Why is the steelpan an idiophone?", "sample": "The metal body of the instrument itself vibrates when it is struck.", "ev": "when the body of the instrument itself vibrates"},
         {"t": "sa", "q": "Write two things you can learn about an instrument from another culture.", "sample": "Its name and the place it comes from (or who plays it and why).", "ev": "learn the name of the instrument"},
     ]},
    {"n": 5, "title": READ_NAMES[5], "words": ["pitch", "timbre", "texture", "soundscape"],
     "paras": ["Hearing happens by itself, but listening is a skill you can practice. A careful listener notices what is happening in the sound and has words to describe it.",
               "Musicians describe sound with a few elements. Pitch is how high or low a sound is. Duration is how long a sound lasts. Dynamics is how loud or soft it is. "
               "Tempo is the speed of the beat. Timbre, said TAM-ber, is the tone color of a sound, the quality that lets you tell a flute from a trumpet, or a pencil tap from a door slam. "
               "Texture is how many layers of sound happen at once.",
               "You do not need a recording to practice. Every place has a soundscape, which is all the sounds heard in that place. "
               "The Canadian composer R. Murray Schafer helped make this word well known in the 1970s.",
               "To listen to a soundscape, sit still and look at one spot. Notice each sound that appears. Ask: is it high or low? Loud or soft? Long or short? What is making it? "
               "Write the answers in a listening log, which is a table that records what you heard.",
               "Try listening in three rounds. In the first round, notice only the loudest sounds. In the second, notice the quieter ones that were hiding. "
               "In the third, notice the silences between sounds. Each time you listen, you will hear more."],
     "qs": [
         {"t": "mc", "q": "What is timbre?", "c": ["The tone color of a sound", "The speed of the beat", "How loud a sound is", "How long a sound lasts"], "a": 0, "ev": "the tone color of a sound"},
         {"t": "mc", "q": "What is a soundscape?", "c": ["A very loud sound", "All the sounds heard in a place", "A kind of drum", "A written song"], "a": 1, "ev": "all the sounds heard in that place"},
         {"t": "mc", "q": "Which element tells how many layers of sound happen at once?", "c": ["Pitch", "Duration", "Texture", "Tempo"], "a": 2, "ev": "how many layers of sound happen at once"},
         {"t": "sa", "q": "Write two questions you can ask about a sound you hear.", "sample": "Is it high or low? Is it loud or soft? Is it long or short? What is making it? (any two)", "ev": "is it high or low"},
         {"t": "sa", "q": "What do you listen for in each of the three rounds?", "sample": "Round 1: the loudest sounds. Round 2: the quieter, hidden sounds. Round 3: the silences between sounds.", "ev": "notice the silences between sounds"},
     ]},
]
# ---------------------------------------------------------------- html scaffolding (from 133)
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
.p-start .fl { margin-bottom: 18pt; } .p-start .part2 { margin-top: 17pt; } .p-overview table.t td { padding: 11pt 6pt; } .p-overview .part2 { margin-top: 18pt; }
.p-a1 .sg1 { margin: 0 0 4pt; } .p-a1 .fl { margin-bottom: 3pt; } .p-a1 .how { margin: 3pt 0; } .p-a1 .part2 { margin-top: 7pt; }
.p-b1 { --fg: 9pt; --mg: 7pt; } .p-b1 .how { margin: 2pt 0 4pt; } .p-b1 .part2 { margin-top: 8pt; }
.p-a2 { --fg: 24pt; } .p-a2 table.t td { padding: 11pt 5pt; }
.p-b2 { --fg: 16pt; } .p-b2 table.t td { padding: 6pt 5pt; }
.p-a3 { --mg: 14pt; } .p-b3 { --fg: 9pt; } .p-b3 .how { margin: 2pt 0 3pt; }
.p-a4 { --mg: 20pt; --fg: 24pt; } .p-b4 { --mg: 9pt; --fg: 8pt; }
.p-a5 { --mg: 15pt; --fg: 16pt; } .p-a5 table.t td { padding: 4pt 5pt; }
.p-b5 table.t td { padding: 4pt 5pt; } .p-b5 { --fg: 14pt; } .p-b5 .mapbox { height: 1.1in; } .p-b5 .part2 { margin-top: 8pt; }
.p-tix .tk { margin-bottom: 7pt; padding: 7pt 14pt 8pt; } .p-tix .tk .ln2 { height: 18pt; } .p-tix .tk .qq { margin-bottom: 2pt; }
""".replace("ACCENT", ACCENT)
CSS = CSS + CSS_EXTRA


# ---------------------------------------------------------------- derived answers (all computed from the data above)
W3_BANK = [JOBS[JOB_ORDER[k]] for k in range(8)]
TERM_COUNTS = {g: sum(1 for _, _, gg in INSTR4 if gg == g) for g, _, _ in GROUPS4}
LOG_Q = [("Which sounds are low?", " and ".join(LOG_LOW)), ("How many of the five sounds are long?", str(LOG_LONG)),
         ("Which sound is loud?", LOG_LOUD[0]), ("Which sound is both high and soft?", LOG_HS[0])]
SONG5_MOST = max(sorted(set(SONG_FORMS[4])), key=lambda c: SONG_FORMS[4].count(c))
SONG_DIFF = {i: len(set(f)) for i, f in enumerate(SONG_FORMS)}
RONDO_SONG = [i + 1 for i, f in enumerate(SONG_FORM_TEXT) if f == "ABACA"][0]
TERNARY_SONG = [i + 1 for i, f in enumerate(SONG_FORM_TEXT) if f == "ABA"][0]
CHORUS_SYL = [syl(x) for x in CHORUS]
CHORUS_ODD = [i + 1 for i, c in enumerate(CHORUS_SYL) if CHORUS_SYL.count(c) == 1][0]


# ---------------------------------------------------------------- lesson scripts: (minutes, optional, title, text, words to say)
def _p(n):
    return f"pages {IX[f'r{n}']}–{IX[f'b{n}']}"


STEPS = {
    1: [(4, False, "Set the room",
         f"Write the letters A and B on the board. Hand out the reading and both worksheets for Day 1 ({_p(1)}).",
         "Today we make maps of music. A map shows where you are. In music, the map is made of letters."),
        (5, False, "Stand and sit game",
         "Read this list slowly, one letter about every two seconds: A A B A B B A. Students stand for A and sit for B. Do it twice. "
         "Then let a volunteer read a new list of five letters from the board.",
         "Same letter means same music, so the same move. A new letter means something new, so a new move."),
        (10, False, "Reading 1: Maps of Music",
         f"Students read Reading 1 ({pg('r1')}) silently and answer the five questions. Partners may look back in the text. Walk around the room.",
         "Every answer is in the reading. Find the sentence that proves it."),
        (8, False, "Worksheet 1A: read the map",
         f"Hand out Worksheet 1A ({pg('a1')}) if it is not out yet. Students turn each song map into letters. A section marked “same music as 3” gets the same letter as section 3.",
         "A new section gets the next new letter. A repeat gets its old letter back."),
        (8, False, "Worksheet 1B: match and build",
         f"Students do Parts A and B of Worksheet 1B ({pg('b1')}) in class. Part C (plan your own song form) may be finished at home. "
         "For Part B, a syllable is one push of sound: say each line quietly and tap a pencil once per syllable.",
         "Tap once for every part of every word. Count your taps."),
        (5, True, "Share a plan",
         "Pick two students to read their Part C plan aloud. The rest of the class writes down the letters of each plan as they hear the sections named.",
         "Tell us your sections in order. Everyone else, write the letters.")],
    2: [(4, False, "Set the room",
         f"Write fast, slow, loud and soft on the board. Hand out the reading and both worksheets for Day 2 ({_p(2)}).",
         "Movies use music to tell us how to feel. Today we decide what the music should do."),
        (6, False, "Name that mood",
         "Read these three scenes aloud, one at a time, and take a one-word mood from the class for each. Write the words on the board: "
         "(1) an empty hallway after school; (2) a dog running to meet its owner; (3) a thunderstorm getting closer.",
         "If this scene had music, what feeling should it make?"),
        (10, False, "Reading 2: Music at the Movies",
         f"Students read Reading 2 ({pg('r2')}) silently and answer the five questions. Partners may look back in the text.",
         "Every answer is in the reading. Find the sentence that proves it."),
        (10, False, "Worksheet 2A: match the scene",
         f"Students match each scene on Worksheet 2A ({pg('a2')}) to a tempo, a loudness and a mood word. There can be more than one good answer; ask students to be ready to say why.",
         "Pick the music that fits the picture. Be ready to say why."),
        (8, False, "Worksheet 2B: cue sheet and motif",
         f"Students complete Worksheet 2B ({pg('b2')}). For the cue sheet they subtract the start time from the end time. One minute is 60 seconds, so 0:40 to 0:55 is 15 seconds. "
         "Part C may be finished at home.",
         "Subtract the start time from the end time. One minute is sixty seconds."),
        (5, True, "Hero and villain",
         "Ask the class for a hero name. Everyone claps once for each syllable of the name, then says the name again while clapping. Ask whether the villain’s music should be faster or slower, louder or softer, and why.",
         "Clap once for every part of the name. Would the villain’s music be faster or slower than the hero’s?")],
    3: [(4, False, "Set the room",
         f"Write “Who makes music happen?” on the board. Give students 30 seconds to jot down one music job. Hand out the reading and both worksheets for Day 3 ({_p(3)}).",
         "When you hear a concert, who is working? Think of someone you cannot see."),
        (5, False, "Job guessing",
         "Read each clue aloud and take guesses. Answers for you, not to read aloud: (1) I place the microphones for a recording: recording engineer. "
         "(2) I fix a cracked violin: luthier. (3) I run the schedule backstage: stage manager.",
         "Here is a clue. Who am I?"),
        (10, False, "Reading 3: Who Makes Music Happen",
         f"Students read Reading 3 ({pg('r3')}) silently and answer the five questions. Partners may look back in the text.",
         "Every answer is in the reading. Find the sentence that proves it."),
        (8, False, "Worksheet 3A: job match",
         f"Students match jobs to their descriptions on Worksheet 3A ({pg('a3')}), then name the right job for five situations.",
         "Use the reading. Each job has its own sentence."),
        (10, False, "Worksheet 3B: job ad and budget",
         f"Students do Part A of Worksheet 3B ({pg('b3')}) first: it is a money problem about a school concert, and a calculator is not needed. Parts B and C may be finished at home.",
         "Add the money coming in, add the costs, then subtract."),
        (5, True, "Interview partners",
         "Students pair up. Each asks their partner one of the interview questions from Part C and writes down the answer in a sentence.",
         "Ask your partner one question from your list. Write the answer in a full sentence.")],
    4: [(4, False, "Set the room",
         f"Write the four words on the board: idiophone (ID-ee-oh-fone), membranophone (MEM-bruh-no-fone), chordophone (KOR-doh-fone), aerophone (AIR-oh-fone). "
         f"Hand out the reading and both worksheets for Day 4 ({_p(4)}).",
         "Today we sort instruments from around the world by how they make sound."),
        (5, False, "Show it with fingers",
         "Students hold up fingers: one for the body of the instrument vibrating, two for a stretched skin, three for a string, four for moving air. Call out these clues: "
         "a bronze gong (1); a drum (2); a plucked string (3); a flute (4); a pair of hand drums (2).",
         "One finger for the body of the instrument, two for a skin, three for a string, four for air."),
        (10, False, "Reading 4: Sounds Around the World",
         f"Students read Reading 4 ({pg('r4')}) silently and answer the five questions. Partners may look back in the text.",
         "Every answer is in the reading. Find the sentence that proves it."),
        (8, False, "Worksheet 4A: sort the instruments",
         f"Students sort nine instruments into the four groups on Worksheet 4A ({pg('a4')}) and count each group.",
         "Ask how the sound starts: the body, a skin, a string or air."),
        (8, False, "Worksheet 4B: place and sound",
         f"Students match each instrument to its place on Worksheet 4B ({pg('b4')}) and write about respectful learning in Part B.",
         "Use the reading to find where each instrument comes from."),
        (5, True, "Respect check",
         "Ask three students to say one thing they will do when they learn about music from another culture. Write the answers on the board.",
         "What is one thing you will do to learn about music from another culture?")],
    5: [(4, False, "Set the room",
         f"Write pitch, duration, dynamics, tempo, timbre and texture on the board. Hand out the reading and both worksheets for Day 5 ({_p(5)}).",
         "Today we listen without any recording. The room is the music."),
        (10, False, "Reading 5: Listening Like a Musician",
         f"Students read Reading 5 ({pg('r5')}) silently and answer the five questions. Partners may look back in the text.",
         "Every answer is in the reading. Find the sentence that proves it."),
        (8, False, "Worksheet 5A: name the element",
         f"Students name the element each phrase describes on Worksheet 5A ({pg('a5')}) and read the sample log in Part B.",
         "The reading has a sentence for each element. Look back at it."),
        (14, False, "Three listening rounds and Worksheet 5B",
         f"Use a watch. Round 1: 90 seconds of silent listening for the loudest sounds, then one minute to fill in Round 1 of the log on Worksheet 5B ({pg('b5')}). "
         "Round 2: 90 seconds for the quieter, hidden sounds, then one minute to log them. Round 3: 90 seconds for the silences between sounds, then one minute to log them. "
         "Students then fill in the map and Part C.",
         "Sit still and look at one spot. Do not talk. I will say when the time is up."),
        (5, True, "Share a round",
         "Two students read the sounds they logged for one round. The class says whether they heard the same sounds.",
         "Which sounds did you hear that you had not noticed in Round 1?")],
}
MIN_FULL = {n: sum(s[0] for s in STEPS[n]) for n in STEPS}
MIN_SHORT = {n: sum(s[0] for s in STEPS[n] if not s[1]) for n in STEPS}
MINS_TEXT = {n: f"{MIN_SHORT[n]}–{MIN_FULL[n]} min" for n in STEPS}
ALL_MIN_LO, ALL_MIN_HI = min(MIN_SHORT.values()), max(MIN_FULL.values())

EARLY = {1: "Early finishers: write a second song plan on the back of Worksheet 1B and name its letters.",
         2: "Early finishers: on the back of Worksheet 2B, write the cue sheet for a scene of your own with three cues.",
         3: "Early finishers: on the back of Worksheet 3B, write which music job you would choose and two reasons.",
         4: "Early finishers: on the back of Worksheet 4B, name two instruments from Reading 4 that are in different groups and say why.",
         5: "Early finishers: on the back of Worksheet 5B, write a fourth round: listen for 60 seconds and log what is new."}

PARTS = [  # (label, first key, last key, use)
    ("Teacher notes", "teacher", "teacher", "How it works, set-up, timing, standards"),
    ("Sub start page and overview", "start", "overview", "Where things are, behavior plan, which day to pick"),
    ("Day 1: Song Form", "s1", "b1", "Sub script, reading, 2 worksheets"),
    ("Day 2: Film Music", "s2", "b2", "Sub script, reading, 2 worksheets"),
    ("Day 3: Music Careers", "s3", "b3", "Sub script, reading, 2 worksheets"),
    ("Day 4: World Music", "s4", "b4", "Sub script, reading, 2 worksheets"),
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


GAP = {1: 13, 2: 9, 3: 10, 4: 11, 5: 17}
RDB = ()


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
             f'<ul class="doc" style="font-size:11.8pt;margin:2pt 0 4pt;padding-left:16pt"><li>You do not need any music skills. You read the Say lines, keep time with your watch and call out letters. No instrument, device or recording is used.</li>'
             f'<li>Each day stands alone. Pick one, or take them in order across several classes ({pg("overview")}).</li>'
             f'<li>Middle school students can read the pages on their own. Your job is to keep the pace and keep the room working.</li></ul>'
             f'<div class="part2">Please leave for the teacher</div>'
             f'<div style="font-size:12pt;margin:0 0 6pt">{CB} The completed note-back form ({pg("note")})</div>'
             f'<div style="font-size:12pt;margin:0 0 6pt">{CB} All collected worksheets and exit tickets, in class order</div>'
             f'<div style="font-size:12pt;margin:0 0 6pt">{CB} Names of students who were absent, and students who were especially helpful</div>')
    return page("Sub · start here", "START HERE", "teacher fills in", inner, n, watermark, cls="fr")


OVERVIEW_DO = {1: "turn song maps into letters, match forms to descriptions, plan their own song",
               2: "choose tempo, loudness and mood for movie scenes, work out a cue sheet, plan a leitmotif",
               3: "match eight music jobs to what they do, solve a concert budget, write a job ad",
               4: "sort nine instruments from around the world into four groups and match them to places",
               5: "name the elements of sound, run three silent listening rounds and log a soundscape"}


def overview_page(n, watermark=False):
    rows = ""
    for k in range(1, 6):
        rows += (f"<tr><td><b>{k}. {LESSON_NAMES[k]}</b><br><span class='small'>{LESSON_TOPIC[k]}</span></td><td style='white-space:nowrap'>{MINS_TEXT[k]}</td>"
                 f"<td>{OVERVIEW_DO[k]}</td><td style='white-space:nowrap'>{prange(f's{k}', f'b{k}')}<br><span class='small'>key {IX[f'k{k}']}</span></td></tr>")
    inner = (f'<div class="how">Five days, each complete on its own. Pick the one that suits your class and your time. Every day has the same four parts: '
             f'a sub script, a student reading with 5 questions, two worksheets and an answer key.</div>'
             f'<table class="t"><tr><th>Day</th><th>Time</th><th>Students…</th><th>Pages</th></tr>{rows}</table>'
             f'<div class="cols" style="margin-top:6pt"><div><div class="part2">What you need</div>'
             f'<ul class="doc" style="font-size:11.8pt;margin:2pt 0 0;padding-left:16pt"><li>One copy per student of the reading and two worksheets for your day.</li>'
             f'<li>Pencils. A board or a sheet of paper for you to write on.</li><li>A watch or classroom clock.</li>'
             f'<li>Nothing else: no instrument, no device, no recording, no music reading.</li></ul></div>'
             f'<div><div class="part2">How to choose</div>'
             f'<ul class="doc" style="font-size:11.8pt;margin:2pt 0 0;padding-left:16pt"><li>One class: any one day. Day 1 and Day 3 are the easiest to start with.</li>'
             f'<li>A short class (35 minutes): skip the optional last step.</li>'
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
             f'<div><b class="k">Music skills</b>None. You read, keep time and talk.</div></div>'
             f'<ol class="steps" style="--g:{GAP[k]}pt">{li}</ol>'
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
                right=ak_right(r["n"]), cls="rdb" if r["n"] in RDB else "rdc")


def mc2(num, text, bx=True):
    return f'<div class="mc2"><span class="nn">{num}.</span><span>{text}</span>{wb("s") if bx else ""}</div>'


def bk(lt, text):
    return f'<div class="bk"><span class="lt">{lt}</span><span>{text}</span></div>'


# ---------------------------------------------------------------- day 1 worksheets
def song_block(i):
    title, secs = SONGS[i]
    chips = ""
    for j, (nm, ref) in enumerate(secs):
        chips += f'<span class="sc2"><i>{j + 1}</i>{nm}<em>{"new music" if ref is None else f"same music as {ref}"}</em></span>'
    return f'<div class="sg1"><div class="hn">{title}</div><div class="chips2">{chips}</div>{fl("Form (letters):")}</div>'


def a1_page(n, watermark=False):
    inner = (f'<div class="how">Each song is shown as a list of sections. A section marked “new music” gets the next new letter. '
             f'A section marked “same music as 3” gets the same letter as section 3. The first section is always A.</div>'
             f'<div class="part2">Part A. Write the form of each song</div>'
             f'<div class="songs">{"".join(song_block(i) for i in range(5))}</div>'
             f'<div class="part2">Part B. Look at your answers</div>'
             f'<div class="fl"><b>Song 2 has</b>{wb()}<b>different sections (different letters).</b></div>'
             f'<div class="fl"><b>In Song 5, the letter heard most often is</b>{wb("s")}<b>and it is heard</b>{wb("s")}<b>times.</b></div>'
             f'<div class="fl"><b>The song that is a rondo is Song</b>{wb("s")}<b>. The song in ternary form is Song</b>{wb("s")}<b>.</b></div>')
    return page(f"Worksheet 1A · {WS_NAMES['1a']}", "WORKSHEET 1A", "5 songs", inner, n, watermark, name=True, right=ak_right(1), cls="ws")


def b1_page(n, watermark=False):
    left = "".join(mc2(i + 1, escape(d)) for i, (f, d) in enumerate(FORM_DEFS))
    right = "".join(bk(letter(k), FORM_DEFS[FORM_BANK_ORDER[k]][0]) for k in range(6))
    chorus = "".join(f'<div class="fl"><b>Line {i + 1}: {escape(c.replace("-", ""))}</b>{wb("s")}</div>' for i, c in enumerate(CHORUS))
    inner = (f'<div class="part2">Part A. Match the form</div>'
             f'<div class="how">Write the letter of the form that fits each description.</div>'
             f'<div class="mrow"><div style="flex:1.7">{left}</div><div style="flex:.8"><div class="small" style="margin-bottom:5pt"><b>Forms</b></div>{right}</div></div>'
             f'<div class="part2">Part B. Count the syllables</div>'
             f'<div class="how">Here is a chorus to say aloud. Count the syllables in each line and write the number in the box.</div>{chorus}'
             f'<div class="fl"><b>The line with a different count from the others is line</b>{wb("s")}</div>'
             f'<div class="part2">Part C. Plan your own song</div>'
             f'<div class="fl"><b>Song idea (what is it about?)</b><span></span></div>'
             f'<div class="fl"><b>My form (for example A A B A):</b><span></span></div>'
             f'<div class="fl"><b>What happens in section A:</b><span></span></div>'
             f'<div class="fl"><b>What happens in section B:</b><span></span></div>')
    return page(f"Worksheet 1B · {WS_NAMES['1b']}", "WORKSHEET 1B", "match and build", inner, n, watermark, name=True, right=ak_right(1), cls="ws")


# ---------------------------------------------------------------- day 2 worksheets
def a2_page(n, watermark=False):
    bank = "".join(f"<span>{letter(i)} · {m}</span>" for i, m in enumerate(MOOD_BANK))
    rows = "".join(f"<tr><td style='width:22pt'><b>{i + 1}</b></td><td>{escape(s[0])}</td><td style='white-space:nowrap;width:92pt'>slow · medium · fast</td>"
                   f"<td style='white-space:nowrap;width:62pt'>soft · loud</td><td class='bl w'></td></tr>" for i, s in enumerate(SCENES2))
    inner = (f'<div class="how">A composer has to decide how the music should sound. For each scene, circle a tempo, circle a loudness and write the letter of the best mood word.</div>'
             f'<div class="part2">Mood words</div><div class="pillrow">{bank}</div>'
             f'<div class="part2">Part A. Match the scene</div>'
             f'<table class="t"><tr><th></th><th>Scene</th><th>Tempo</th><th>Dynamics</th><th>Mood</th></tr>{rows}</table>'
             f'<div class="part2">Part B. Your own scene</div>'
             f'<div class="fl"><b>A scene from a movie I know or invent:</b><span></span></div>'
             f'<div class="fl"><b>Tempo and dynamics I would use:</b><span></span></div>'
             f'<div class="fl"><b>Instruments I would use (low or high, many or few):</b><span></span></div>'
             f'<div class="fl"><b>Why this music fits:</b><span></span></div>'
             f'<div class="fl"><span></span></div>')
    return page(f"Worksheet 2A · {WS_NAMES['2a']}", "WORKSHEET 2A", f"{len(SCENES2)} scenes", inner, n, watermark, name=True, right=ak_right(2), cls="ws")


def b2_page(n, watermark=False):
    rows = "".join(f"<tr><td style='width:22pt'><b>{i + 1}</b></td><td>{c[0]}</td><td>{mmss(c[1])}</td><td>{mmss(c[2])}</td><td class='bl w'></td></tr>" for i, c in enumerate(CUES))
    inner = (f'<div class="part2">Part A. Cue sheet for “Rooftop Rescue”</div>'
             f'<div class="how">A cue sheet lists when each piece of music starts and stops. The scene lasts {mmss(SCENE_LEN)} ({SCENE_LEN} seconds). '
             f'Work out how many seconds each cue lasts. One minute is 60 seconds.</div>'
             f'<table class="t"><tr><th></th><th>Cue</th><th>Starts</th><th>Ends</th><th>Seconds</th></tr>{rows}</table>'
             f'<div class="fl"><b>Total seconds of music:</b>{wb()}</div>'
             f'<div class="fl"><b>Seconds of silence in the scene ({SCENE_LEN} minus the music):</b>{wb()}</div>'
             f'<div class="part2">Part B. Hero and villain motifs</div>'
             f'<div class="how">A motif can be a name said in rhythm. Clap once for every syllable.</div>'
             f'<div class="fl"><b>My hero’s name:</b><span></span><b>Syllables (claps):</b>{wb("s")}</div>'
             f'<div class="fl"><b>My villain’s name:</b><span></span><b>Syllables (claps):</b>{wb("s")}</div>'
             f'<div class="part2">Part C. Same idea, new feeling</div>'
             f'<div class="how">The hero’s motif comes back at the end of the movie in triumph. Write how the tempo, dynamics and instruments change from its first time.</div>'
             f'{lines(3)}')
    return page(f"Worksheet 2B · {WS_NAMES['2b']}", "WORKSHEET 2B", "cue sheet", inner, n, watermark, name=True, right=ak_right(2), cls="ws")


# ---------------------------------------------------------------- day 3 worksheets
def a3_page(n, watermark=False):
    left = "".join(mc2(i + 1, f"<b>{j[0]}</b>") for i, j in enumerate(JOBS))
    right = "".join(bk(letter(k), escape(W3_BANK[k][1])) for k in range(8))
    calls = "".join(f'<div class="fl"><b>{i + 1}. {escape(c[0])}</b>{wb("s")}</div>' for i, c in enumerate(CALLS))
    bank = "".join(f"<span>{c}</span>" for c in CALL_BANK)
    inner = (f'<div class="part2">Part A. Match the job</div>'
             f'<div class="how">Write the letter of what each person does.</div>'
             f'<div class="mrow"><div style="flex:.8">{left}</div><div style="flex:1.5">{right}</div></div>'
             f'<div class="part2">Part B. Who would you call?</div>'
             f'<div class="how">Write the job from the box that fits each situation. Use each job once.</div><div class="pillrow">{bank}</div>'
             f'<div class="mrow"><div style="flex:1">{"".join(mc2(i + 1, escape(c[0])) for i, c in enumerate(CALLS))}</div></div>')
    return page(f"Worksheet 3A · {WS_NAMES['3a']}", "WORKSHEET 3A", "8 jobs", inner, n, watermark, name=True, right=ak_right(3), cls="ws")


def b3_page(n, watermark=False):
    cs = CONCERT
    cost_rows = "".join(f"<tr><td>{a}</td><td>${v}</td></tr>" for a, v in cs["costs"])
    inner = (f'<div class="part2">Part A. Be the concert manager</div>'
             f'<div class="how">The spring concert sold {cs["tickets"]} tickets at ${cs["price"]} each. A bake sale raised ${cs["bake"]}. The costs are in the table.</div>'
             f'<table class="t" style="width:60%"><tr><th>Cost</th><th>Amount</th></tr>{cost_rows}</table>'
             f'<div class="fl"><b>Money from tickets ({cs["tickets"]} × ${cs["price"]}): $</b>{wb()}</div>'
             f'<div class="fl"><b>Total income (tickets + bake sale): $</b>{wb()}</div>'
             f'<div class="fl"><b>Total costs: $</b>{wb()}</div>'
             f'<div class="fl"><b>Profit (income minus costs): $</b>{wb()}</div>'
             f'<div class="fl"><b>The band wants to raise ${cs["goal"]}. Did it reach the goal? (circle) Yes  /  No</b></div>'
             f'<div class="part2">Part B. Write a job ad</div>'
             f'<div class="fl"><b>Job title (choose one from Reading 3):</b><span></span></div>'
             f'<div class="fl"><b>What you will do:</b><span></span></div>'
             f'<div class="fl"><b>Skills you need:</b><span></span></div>'
             f'<div class="fl"><b>A good worker in this job is:</b><span></span></div>'
             f'<div class="part2">Part C. Five interview questions</div>'
             f'<div class="how">Write five questions you would ask a person who does this job.</div>'
             + "".join(f'<div class="fl"><b>{i}.</b><span></span></div>' for i in range(1, 6)))
    return page(f"Worksheet 3B · {WS_NAMES['3b']}", "WORKSHEET 3B", "budget and ad", inner, n, watermark, name=True, right=ak_right(3), cls="ws")


# ---------------------------------------------------------------- day 4 worksheets
def a4_page(n, watermark=False):
    left = "".join(mc2(i + 1, f"<b>{w}</b>") for i, w in enumerate(W4A_ORDER))
    right = "".join(bk(l, f"<b>{g}</b>: {escape(d)}") for g, l, d in GROUPS4)
    counts = [f'<div class="fl"><b>{g}s:</b>{wb("s")}</div>' for g, _, _ in GROUPS4]
    inner = (f'<div class="part2">Part A. Sort nine instruments</div>'
             f'<div class="how">Use Reading 4. Write the letter of the group each instrument belongs to.</div>'
             f'<div class="mrow"><div style="flex:1">{left}</div><div style="flex:1.2">{right}</div></div>'
             f'<div class="part2">Part B. Count each group</div>'
             f'<div class="how">How many of the nine instruments are in each group?</div>'
             f'<div class="mrow"><div>{counts[0]}{counts[1]}</div><div>{counts[2]}{counts[3]}</div></div>')
    return page(f"Worksheet 4A · {WS_NAMES['4a']}", "WORKSHEET 4A", "9 instruments", inner, n, watermark, name=True, right=ak_right(4), cls="ws")


def b4_page(n, watermark=False):
    left = "".join(mc2(i + 1, f"<b>{w}</b>") for i, w in enumerate(W4B_ORDER))
    right = "".join(bk(letter(k), p) for k, p in enumerate(PLACES))
    inner = (f'<div class="part2">Part A. Where does it come from?</div>'
             f'<div class="how">Write the letter of the place each instrument comes from. A place can be used more than once.</div>'
             f'<div class="mrow"><div style="flex:1.2">{left}</div><div style="flex:1"><div class="small" style="margin-bottom:5pt"><b>Places</b></div>{right}</div></div>'
             f'<div class="part2">Part B. Learning with respect</div>'
             f'<div class="how">Reading 4 ends with advice about learning from another culture. Write three things you can find out about an instrument.</div>'
             f'<div class="fl"><b>1.</b><span></span></div><div class="fl"><b>2.</b><span></span></div><div class="fl"><b>3.</b><span></span></div>'
             f'<div class="part2">Part C. Compare</div>'
             f'<div class="how">Choose two instruments from different groups. Write one way they are alike and one way they are different.</div>'
             f'<div class="fl"><b>My two instruments:</b><span></span></div>'
             f'<div class="fl"><b>Alike:</b><span></span></div>'
             f'<div class="fl"><b>Different:</b><span></span></div>')
    return page(f"Worksheet 4B · {WS_NAMES['4b']}", "WORKSHEET 4B", "place and sound", inner, n, watermark, name=True, right=ak_right(4), cls="ws")


# ---------------------------------------------------------------- day 5 worksheets
def a5_page(n, watermark=False):
    bank = "".join(f"<span>{letter(i)} · {e}</span>" for i, e in enumerate(EL_BANK))
    half = len(PHRASES5) // 2
    col = lambda items, off: "".join(mc2(off + i + 1, escape(p)) for i, (p, e) in enumerate(items))
    log = "".join(f"<tr><td style='width:22pt'><b>{i + 1}</b></td><td>{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td></tr>" for i, r in enumerate(SAMPLE_LOG))
    qs = "".join(f'<div class="fl"><b>{i + 1}. {q}</b><span></span></div>' for i, (q, a) in enumerate(LOG_Q))
    inner = (f'<div class="part2">Part A. Name the element</div>'
             f'<div class="how">Each phrase describes one element of sound. Write the letter of the element.</div><div class="pillrow">{bank}</div>'
             f'<div class="mrow"><div>{col(PHRASES5[:half], 0)}</div><div>{col(PHRASES5[half:], half)}</div></div>'
             f'<div class="part2">Part B. Read a listening log</div>'
             f'<table class="t"><tr><th></th><th>Sound</th><th>Pitch</th><th>Loudness</th><th>Length</th></tr>{log}</table>{qs}')
    return page(f"Worksheet 5A · {WS_NAMES['5a']}", "WORKSHEET 5A", "10 phrases", inner, n, watermark, name=True, right=ak_right(5), cls="ws")


def b5_page(n, watermark=False):
    heads = ["Round 1: the loudest sounds", "Round 2: the quieter, hidden sounds", "Round 3: the silences between sounds"]
    tabs = ""
    for h in heads:
        tabs += (f'<div class="part2" style="margin-top:6pt">{h}</div><table class="t"><tr><th>What made the sound?</th><th>High / low</th><th>Soft / loud</th><th>Short / long</th></tr>'
                 + "<tr><td class='bl'></td><td></td><td></td><td></td></tr>" * 2 + "</table>")
    inner = (f'<div class="how">Your teacher’s sub will keep time. Sit still, look at one spot and listen. Then write what you heard in the log.</div>{tabs}'
             f'<div class="part2" style="margin-top:8pt">Soundscape map</div>'
             f'<div class="mapbox"><span class="me">ME</span></div>'
             f'<div class="small" style="margin-top:-1pt">Mark each sound where it came from. Draw a letter or write a word for it.</div>'
             f'<div class="part2">Part C. Describe it</div>'
             f'<div class="how">Write three sentences about the soundscape. Use at least three of these words: pitch, duration, dynamics, tempo, timbre, texture.</div>{lines(3)}')
    return page(f"Worksheet 5B · {WS_NAMES['5b']}", "WORKSHEET 5B", "3 rounds", inner, n, watermark, name=True, right=ak_right(5), cls="ws")


# ---------------------------------------------------------------- answer keys
TIPS = {1: "Form letters are about the music, not the section names: a verse that returns with new words still gets its old letter. If a student writes a different letter for the same music, "
           "check that the first section is A and each repeat copies its source section.",
        2: "Film music answers in Worksheet 2A are matters of judgment; the key shows the usual choice. Accept a different tempo or mood word when the student gives a reason that fits the scene. "
           "The cue sheet in 2B must be exact: it is subtraction.",
        3: "Every job description in Worksheet 3A is a sentence from Reading 3, so a student who is stuck can find the job’s name in the reading. Parts B and C of Worksheet 3B vary; "
           "look for a real job from the reading and answers that connect to it.",
        4: "Every place and group in this day is in Reading 4. If a student asks about another instrument, say it is a good question and suggest asking the classroom teacher. "
           "The nine instruments here are the only ones used.",
        5: "In Worksheet 5B the log, map and sentences are the student’s own observations, so no answers are fixed. Check that every row names a source of sound and that each sentence uses an element word correctly."}
TIX = {1: f"{ABAB}", 2: "tempo, dynamics or instruments (any one)", 3: "any non-performing job from Reading 3 with its task",
       4: "membranophone", 5: "any two of pitch, duration, dynamics, tempo, timbre, texture"}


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
        a = key_tbl([(f"Song {i + 1}", SONG_FORM_TEXT[i], "") for i in range(5)])
        a += (f"<div class='small'>Part B: Song 2 has {SONG_DIFF[1]} different sections. In Song 5 the letter heard most is {SONG5_MOST} "
              f"({SONG_FORMS[4].count(SONG5_MOST)} times). Rondo: Song {RONDO_SONG}. Ternary: Song {TERNARY_SONG}.</div>")
        b = key_tbl([(f"{i + 1}", FORM_ANS[f], f) for i, (f, d) in enumerate(FORM_DEFS)])
        b += key_tbl([(f"Line {i + 1}", CHORUS_SYL[i], c) for i, c in enumerate(CHORUS)])
        b += f"<div class='small'>Different count: line {CHORUS_ODD}. Part C: answers vary; check that the form letters match the sections described.</div>"
        return "Worksheet 1A, song forms", a, "Worksheet 1B, forms and syllables", b
    if k == 2:
        a = key_tbl([(f"{i + 1}", MOOD_ANS[s[3]], f"{s[1]}, {s[2]}, {s[3]}") for i, s in enumerate(SCENES2)])
        a += "<div class='small'>Tempo and dynamics are shown, then the mood letter and word. Part B: answers vary.</div>"
        b = key_tbl([(f"Cue {i + 1}", CUE_LEN[i], f"{mmss(c[1])}–{mmss(c[2])}") for i, c in enumerate(CUES)])
        b += f"<div class='small'>Total music {CUE_TOTAL} seconds; silence {CUE_SILENT} seconds. Part B: the syllable counts must match the names written. Part C: answers vary.</div>"
        return "Worksheet 2A, scenes", a, "Worksheet 2B, cue sheet", b
    if k == 3:
        a = key_tbl([(f"{i + 1}", JOB_ANS[j[0]], j[0]) for i, j in enumerate(JOBS)])
        a += key_tbl([(f"{i + 1}", c[1], "") for i, c in enumerate(CALLS)])
        b = key_tbl([("Tickets", C_INCOME - CONCERT["bake"], f"{CONCERT['tickets']} × ${CONCERT['price']}"), ("Income", C_INCOME, "tickets + bake sale"),
                     ("Costs", C_COST, " + ".join(f"${v}" for _, v in CONCERT["costs"])), ("Profit", C_PROFIT, f"{C_INCOME} − {C_COST}")])
        b += f"<div class='small'>Goal: Yes. ${C_PROFIT} is ${C_PROFIT - CONCERT['goal']} more than ${CONCERT['goal']}. Parts B and C: answers vary.</div>"
        return "Worksheet 3A, jobs and situations", a, "Worksheet 3B, concert budget", b
    if k == 4:
        a = key_tbl([(f"{i + 1}", GL[GROUP_OF[w]], f"{w} ({GROUP_OF[w]})") for i, w in enumerate(W4A_ORDER)])
        a += "<table class='k'>" + "".join(f"<tr><td class='q1'>{g}s</td><td class='q2'>{TERM_COUNTS[g]}</td><td></td></tr>" for g, _, _ in GROUPS4) + "</table>"
        b = key_tbl([(f"{i + 1}", letter(PLACES.index(PLACE_OF[w])), f"{w} ({PLACE_OF[w]})") for i, w in enumerate(W4B_ORDER)])
        b += "<div class='small'>Parts B and C: answers vary. Look for the name, the place and who plays it and why.</div>"
        return "Worksheet 4A, groups", a, "Worksheet 4B, places", b
    a = key_tbl([(f"{i + 1}", EL_LETTER[e], f"{p[:-1]} ({e})") for i, (p, e) in enumerate(PHRASES5)])
    a += key_tbl([(f"Q{i + 1}", ans, "") for i, (q, ans) in enumerate(LOG_Q)])
    b = ("<div class='small'>Worksheet 5B has no fixed answers: students record what they hear. "
         "Check the three rounds: Round 1 should list loud sounds, Round 2 quieter ones and Round 3 the silences. "
         "Every row needs a source and a mark in each column. The map should show sources in different places around ME, "
         "and the three sentences should use at least three element words correctly.</div>")
    return "Worksheet 5A, elements and log", a, "Worksheet 5B, what to look for", b


def key_page(k, n, watermark=False):
    ha, a, hb, b = ws_keys(k)
    inner = (f'<div class="cols"><div>{reading_key(READINGS[k - 1])}<div class="kh" style="margin-top:6pt">{hb}</div>{b}</div><div><div class="kh">{ha}</div>{a}</div></div>'
             f'<div class="box" style="margin-top:10pt;font-size:10.8pt;line-height:1.3"><b>Marking tip.</b> {TIPS[k]}</div>'
             f'<div class="box" style="margin-top:7pt;font-size:10.8pt;line-height:1.3"><b>Exit ticket {k} ({pg("tix")}).</b> Sample answer: {TIX[k]}.</div>')
    return page(f"Answer key · {lesson_head(k)}", "ANSWER KEY", f"day {k}", inner, n, watermark, ak=True, cls="kp")


# ---------------------------------------------------------------- exit tickets, note-back, teacher notes, terms
TICKET_Q = {1: "A song has a verse, a chorus, the same verse again and the same chorus again. Write its form in letters.",
            2: "Name one thing a composer can change to change the mood of a scene.",
            3: "Name one music job that is not performing, and say what that person does.",
            4: "Which group of instruments includes drums: idiophone, membranophone, chordophone or aerophone?",
            5: "Write two elements of sound that you noticed today."}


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
            f'<p>Five complete days for a substitute who is not a music teacher, written for middle school. Each one needs only paper, pencils and the pages: no instrument, no device, no recording '
            f'and no music reading. The sub reads a plain-words script with timed steps, students read a short text and answer five questions, '
            f'and they complete two worksheets. Every day has its own answer key and an exit ticket.</p>'
            f'<h2>Set up (about 10 minutes, once)</h2><ol>'
            f'<li>Fill in the start page ({pg("start")}): where things are, your behavior plan, who can help.</li>'
            f'<li>Choose the day or days. Copy the reading and both worksheets for each student (for Day 1, pages {IX["r1"]}–{IX["b1"]}). Copy the exit tickets ({pg("tix")}) and cut them apart.</li>'
            f'<li>Leave the sub script, its answer key and the note-back form ({pg("note")}) in the folder with the overview ({pg("overview")}).</li></ol>'
            f'<h2>Days and timing</h2><table class="t"><tr><th>Day</th><th>Time</th><th>Topic</th></tr>{lt}</table>'
            f'<p>Times run from the steps that must be done to the total with the one optional step. Each day fits a class of {ALL_MIN_LO} to {ALL_MIN_HI} minutes.</p>'
            f'</div><div>'
            f'<h2>What’s inside</h2><table class="t"><tr><th>Part</th><th>Pages</th><th>Use</th></tr>{trs}</table>'
            f'<h2>Standards</h2><p>Supports the National Core Arts Standards for Music at the grades 6–8 level: Creating (MU:Cr1.1), Responding (MU:Re7.2) and Connecting (MU:Cn11.0), '
            f'and the Common Core reading standards for informational text, citing text evidence and answering questions about a text (RI.6.1, RI.7.1, RI.8.1). Claims are modest: these are one-period sub lessons.</p>'
            f'<h2>About the facts</h2><p>Each fact is a well-documented, widely published one: the Hornbostel–Sachs system of 1914, the late-1920s arrival of recorded film sound, '
            f'the 1899 publication of Maple Leaf Rag, and the music jobs described. These facts appear in standard music references. '
            f'No recordings, lyrics or present-day artists are used. Every question’s answer is found in its reading, and every answer key is computed from the same data as the worksheets.</p>'
            f'<h2>Good to know</h2><ul><li>Prints well in black and white.</li>'
            f'<li>Secular and inclusive. World music is described with the place and people it comes from.</li>'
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


# ---------------------------------------------------------------- cover (PDF page 1), art from art/hero-folder.png
DAY_CHIPS = [f"{k} · {LESSON_NAMES[k]}".upper() for k in range(1, 6)]


TAB_YS = [428, 555, 680, 805, 930]   # tab centres in art/hero-folder.png (1400 px square)


def hero_folder(size, num_px):
    """Folder hero cropped to a 900 px square window (x 250-1150, y 265-1165), 1-5 printed on the five tabs in code."""
    k = size / 900.0
    nums = "".join(
        f'<b style="position:absolute;left:{(940 - 250) * k:.1f}px;top:{(y - 62 - 265) * k:.1f}px;width:{57 * k:.1f}px;height:{124 * k:.1f}px;'
        f'display:flex;align-items:center;justify-content:center;font:700 {num_px}px Oswald,sans-serif;color:#000;line-height:1">{i}</b>'
        for i, y in enumerate(TAB_YS, 1))
    from PIL import Image
    os.makedirs(BUILD, exist_ok=True)
    Image.open(HERO).convert("RGBA").crop((250, 265, 1150, 1165)).save(os.path.join(BUILD, "hero-folder-crop.png"))
    return (f'<div style="position:relative;width:{size}px;height:{size}px">'
            f'<img src="hero-folder-crop.png" style="position:absolute;left:0;top:0;width:{size}px;height:{size}px">{nums}</div>')


def cover_page():
    chips = "".join(f"<div><i>{k}</i>{LESSON_NAMES[k].upper()}</div>" for k in range(1, 6))
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div class="panel2"><div class="card">{hero_folder(370, 22)}</div><div class="chp">{chips}</div></div>'
            f'<div class="ctitle"><div class="a">MIDDLE SCHOOL MUSIC</div><div class="b">SUB PLANS</div>'
            f'<div class="c">No prep, no tech · for the non-music sub · readings, worksheets and keys</div></div>'
            f'<div class="cband">Grades 6–8 <em>·</em> 5 days <em>·</em> {2 * len(READINGS)} worksheets <em>·</em> {TOTAL} pages</div></section>')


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


PREVIEW_PICKS = ["start", "s2", "b2", "k4"]


def preview_pages():
    return [render_page(p, watermark=True) for p in PREVIEW_PICKS]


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


def cover_square(mock):
    chips = "".join(f'<div class="dchip"><i>{k}</i>{LESSON_NAMES[k]}</div>' for k in range(1, 6))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div style="position:absolute;left:48px;top:66px;width:904px;height:606px;background:{ACCENT};border-radius:16px"></div>'
        f'<div style="position:absolute;left:66px;top:84px;width:568px;height:570px;background:#fff;border-radius:12px;border:3px solid #000"></div>'
        f'<div style="position:absolute;left:84px;top:150px">{hero_folder(440, 27)}</div>'
        f'<div style="position:absolute;left:656px;top:96px;width:276px;display:flex;flex-direction:column;gap:11px">{chips}</div>'
        f'<div class="rib" style="left:660px;top:470px;font-size:40px;transform:rotate(-2deg);width:260px">No prep</div>'
        f'<div class="rib" style="left:660px;top:548px;font-size:40px;transform:rotate(-2deg);width:260px">No tech</div>'
        f'<div class="shot" style="position:absolute;left:486px;top:452px;width:130px;transform:rotate(4deg);box-shadow:5px 5px 0 #000"><img src="{mock}"></div>'
        f'<div style="position:absolute;left:48px;width:904px;top:696px;text-align:center">'
        f'<div class="hd" style="font-size:42px;letter-spacing:.03em">Middle School Music</div>'
        f'<div class="hd" style="font-size:132px;line-height:.9;margin-top:2px">Sub Plans</div>'
        f'</div>'
        f'<div class="ser" style="top:868px;left:48px;right:48px;border-radius:6px">{BRAND} · No-Tech Sub Plan Series</div>'
        f'<div class="band">Grades 6–8 <em>·</em> 5 days <em>·</em> {2 * len(READINGS)} worksheets <em>·</em> {TOTAL} pages</div></div>')


def preview_square_1(img):
    pts = [("Timed steps", "Every step says how many minutes it takes."), ("Words to say", "The sub reads the italic lines aloud."),
           ("Page numbers", "Every handout is named with its page."), ("No music skills", "Reading, timing and calling letters only.")]
    right = "".join(f'<div class="pt"><div class="num" style="flex:0 0 52px">{i + 1}</div><div><b>{a}</b><br>{b}</div></div>' for i, (a, b) in enumerate(pts))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:70px;margin-top:24px">A script any sub can run</div>'
        f'<div class="sub" style="font-size:26px;margin-top:6px">A real sub script, shown full size</div>'
        f'<div style="position:absolute;left:52px;top:200px">{shot(img, 536)}</div>'
        f'<div style="position:absolute;left:660px;top:214px;width:290px;display:flex;flex-direction:column;gap:22px">'
        f'<div class="call">5 days<br>10 worksheets<br>+ answer keys</div>{right}</div>'
        f'{swm_over(230)}<div class="band">No prep <em>·</em> no tech <em>·</em> 35 to 45 minutes a day</div></div>')


def preview_square_2(imgs):
    steps = [("Pick a day", "Choose one of the five days from the overview."), ("Copy the pages", "One reading and two worksheets per student."),
             ("Hand it to the sub", "The script lists every step and what to say.")]
    cols = "".join(f'<div style="width:272px;display:flex;flex-direction:column;align-items:center;gap:12px"><div class="num">{i + 1}</div>'
                   f'{shot(imgs[i], 272)}<div class="cap"><b>{steps[i][0]}</b>{steps[i][1]}</div></div>' for i in range(3))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:24px">How it works</div>'
        f'<div class="sub" style="font-size:26px;margin-top:6px">Three steps, five minutes of prep</div>'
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
SHOTS2 = ["overview", "r2", "s4"]
SHOTS3 = ["start", "overview", "r1", "a2", "b3", "a4", "k5", "tix"]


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


GRADES = ["6th-grade", "7th-grade", "8th-grade"]
SUBJECTS = ["Music"]
TAGS = ["Lessons", "Worksheets", "Printables", "Activities", "Cultural Activities", "Handouts"]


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
DESC = f"""Need music sub plans for grades 6–8 that a substitute who is not a music teacher can run? These five no-prep days need only paper, pencils and the pages: no instruments, no devices, no recordings and no music reading. The sub reads plain-words scripts with timed steps and the exact words to say, and middle school students read, write and think.

WHAT'S INCLUDED ({TOTAL} pages, PDF, US Letter)
• Cover (1 page)
• Teacher notes with set-up, timing and standards (1 page)
• Sub start page: where things are, behavior plan and what to leave for you (1 page)
• Sub overview: which day to pick and what you need (1 page)
• 5 days of {ALL_MIN_LO} to {ALL_MIN_HI} minutes, each with a sub script, a student reading with 5 questions and 2 worksheets (20 pages)
• 5 answer keys, one per day (5 pages)
• Exit tickets, one for each day (1 page)
• Note-back form for the sub to leave you (1 page)
• Terms of use and thank you (1 page)

THE FIVE DAYS
1. Song Form: letters and maps of music (verse, chorus, bridge, AABA, rondo), plus a plan for students' own song
2. Film Music: how tempo, dynamics and instruments set a scene, leitmotifs, diegetic music, a cue sheet to work out
3. Music Careers: eight jobs from composer to luthier to stage manager, a concert budget to solve, a job ad to write
4. World Music: nine instruments from Indonesia, Japan, India, West Africa, the Andes and Trinidad and Tobago, sorted into four groups
5. Listening Log: the elements of sound, then three silent listening rounds in the classroom and a soundscape log. No recording needed

HOW IT WORKS
Pick one day, or take all five across several classes. Each script lists every step with its minutes, what to do and what to say. Students read a short text, answer 5 questions, then complete two worksheets that use only the reading. An exit ticket and the note-back form tell you how it went.

WHY IT WORKS FOR SUBS
• No technology, no instruments and no music reading needed
• Each day stands alone and fits a 35 to 45 minute class
• Every question can be answered from its reading, and answer keys are included
• Not tied to a season, so it works any time of year
• Inclusive and secular. World music is taught with its place and people named
• Prints well in black and white
• All text, questions and worksheets are original, and the facts are widely documented. No recordings, lyrics or present-day artists are used

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this. Follow the Hudson Beat store for new music resources every week."""


def upload_md():
    parts = "\n".join(f"- {a}: {'page' if f == l else 'pages'} {prange(f, l)}" for a, f, l, _ in PARTS)
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 143)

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

Paid. Preview PDF (4 watermarked pages): the sub start page, the Day 2 sub script, Worksheet 2B (cue sheet and motif) and the Day 4 answer key.

## 9. Contents

{parts}

## 10. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Facts and their sources are listed in `SOURCES.md`.
- [ ] Run `node tools/tpt.js publish tpt/143-middle-school-music-sub-plans-grades-6-8 --dry-run` first to confirm the tags and tax code.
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


def verify_data():
    errs = []
    # 1. song forms
    if SONG_FORM_TEXT != ["AABAB", "ABCBCDCA", "ABA", "ABACA", "AABBACCDD"]:
        errs.append(f"song forms changed: {SONG_FORM_TEXT}")
    for title, secs in SONGS:
        for j, (_, ref) in enumerate(secs):
            if ref is not None and not 1 <= ref <= j:
                errs.append(f"{title}: section {j + 1} refers to a section that does not come before it")
    if sorted(f for f, _ in FORM_DEFS) != sorted(set(f for f, _ in FORM_DEFS)) or len(FORM_DEFS) != 6:
        errs.append("form definitions must be six different forms")
    if sorted(FORM_BANK_ORDER) != list(range(6)) or FORM_BANK_ORDER == list(range(6)):
        errs.append("worksheet 1B form bank must be a scrambled permutation")
    if CHORUS_SYL != [7, 5, 7, 7] or CHORUS_ODD != 2:
        errs.append(f"chorus syllable counts changed: {CHORUS_SYL}")
    if ABAB != "ABAB" or SONG5_MOST != "A" or SONG_DIFF[1] != 4 or RONDO_SONG != 4 or TERNARY_SONG != 3:
        errs.append("worksheet 1A part B answers changed")
    # 2. film
    if sorted(MOOD_BANK) != sorted(s[3] for s in SCENES2) or MOOD_BANK == [s[3] for s in SCENES2]:
        errs.append("mood bank must be a scrambled permutation of the scene moods")
    for s in SCENES2:
        if s[1] not in ("slow", "medium", "fast") or s[2] not in ("soft", "loud"):
            errs.append(f"scene '{s[0]}': unknown tempo or dynamics")
    prev = 0
    for nm, a, b in CUES:
        if not (prev <= a < b <= SCENE_LEN):
            errs.append(f"cue '{nm}': times overlap or leave the scene")
        prev = b
    if (CUE_TOTAL, CUE_SILENT) != (160, 20):
        errs.append(f"cue totals changed: {CUE_TOTAL}, {CUE_SILENT}")
    # 3. jobs
    if sorted(JOB_ORDER) != list(range(8)) or JOB_ORDER == list(range(8)):
        errs.append("worksheet 3A description order must be a scrambled permutation")
    if sorted(CALL_BANK) != sorted(c[1] for c in CALLS) or any(c[1] not in [j[0] for j in JOBS] for c in CALLS):
        errs.append("worksheet 3A part B bank must hold exactly the five answers, all jobs from the reading")
    if (C_INCOME, C_COST, C_PROFIT) != (483, 110, 373) or C_PROFIT < CONCERT["goal"]:
        errs.append(f"concert budget changed: {C_INCOME}, {C_COST}, {C_PROFIT}")
    # 4. world music
    if sorted(W4A_ORDER) != sorted(n for n, _, _ in INSTR4) or sorted(W4B_ORDER) != sorted(n for n, _, _ in INSTR4):
        errs.append("worksheets 4A and 4B must list the nine instruments once each")
    if W4A_ORDER == [n for n, _, _ in INSTR4] or W4B_ORDER == [n for n, _, _ in INSTR4]:
        errs.append("worksheet 4 order must be scrambled")
    if sorted(PLACES) != sorted(set(PLACE_OF.values())) or PLACES == sorted(PLACES):
        errs.append("places bank must hold each place once, scrambled")
    # 5. listening
    if sorted(EL_BANK) != sorted(ELEMENTS) or EL_BANK == ELEMENTS:
        errs.append("element bank must be a scrambled permutation")
    if set(e for _, e in PHRASES5) != set(ELEMENTS) or len(PHRASES5) != 10:
        errs.append("worksheet 5A: ten phrases covering all six elements needed")
    if LOG_Q != [("Which sounds are low?", "Ceiling lights hum and Truck far away"), ("How many of the five sounds are long?", "2"),
                 ("Which sound is loud?", "Hallway bell"), ("Which sound is both high and soft?", "Pencil tapping")]:
        errs.append(f"sample log answers changed: {LOG_Q}")
    # 6. readings vs their questions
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
    if "a a b b a c c d d" not in t[1] or "1899" not in t[1]:
        errs.append("Reading 1 lacks the Maple Leaf Rag form or year")
    for job, what in JOBS:
        if what.lower() not in t[3] or job.lower() not in t[3]:
            errs.append(f"Reading 3 lacks the job '{job}' or its description")
    # instruments: each name must appear in Reading 4 after the marker of its own group and before the next marker
    marks = sorted((t[4].index(g.lower() + "s make"), g) for g, _, _ in GROUPS4)
    for name, place, grp in INSTR4:
        i = t[4].find(name)
        if i < 0:
            errs.append(f"Reading 4 does not name '{name}'")
            continue
        own = [g for pos, g in marks if pos < i][-1]
        if own != grp:
            errs.append(f"'{name}' sits under {own} in Reading 4 but is filed as {grp}")
        ph = place.lower().replace("the andes", "andes")
        if ph not in t[4]:
            errs.append(f"Reading 4 does not name the place '{place}'")
    for ev in ("in 1914", "hornbostel", "sachs"):
        if ev not in t[4]:
            errs.append(f"Reading 4 lacks '{ev}'")
    for c in ("1920s",):
        if c not in t[2]:
            errs.append("Reading 2 lacks the 1920s date")
    if "1970s" not in t[5]:
        errs.append("Reading 5 lacks the 1970s date")
    # 7. lesson scripts
    for k, st in STEPS.items():
        if MIN_SHORT[k] < 35 or MIN_FULL[k] > 45 or MIN_FULL[k] - MIN_SHORT[k] != 5 or not st[-1][1] or any(s[1] for s in st[:-1]):
            errs.append(f"day {k}: needs 35-45 minutes, with one 5-minute optional last step (got {MIN_SHORT[k]}/{MIN_FULL[k]})")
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
    if count(h["a1"], 'class="sg1"') != 5 or count(h["a1"], 'class="sc2"') != sum(len(s) for _, s in SONGS):
        errs.append("worksheet 1A: songs or section chips do not equal the data")
    if count(h["b1"], 'class="mc2"') != 6 or count(h["b1"], 'class="bk"') != 6 or count(h["b1"], 'class="fl"') < 4 + len(CHORUS):
        errs.append("worksheet 1B: items")
    if count(h["a2"], "<tr><td style='width:22pt'>") != len(SCENES2) or count(h["a2"], 'class="pillrow"') != 1:
        errs.append("worksheet 2A: scene rows")
    if count(h["b2"], "<tr><td style='width:22pt'>") != len(CUES) or f"{SCENE_LEN} seconds" not in h["b2"]:
        errs.append("worksheet 2B: cue rows or scene length")
    if count(h["a3"], 'class="mc2"') != 8 + len(CALLS) or count(h["a3"], 'class="bk"') != 8:
        errs.append("worksheet 3A: items")
    if f"sold {CONCERT['tickets']} tickets at ${CONCERT['price']}" not in h["b3"] or count(h["b3"], "<tr><td>") != len(CONCERT["costs"]):
        errs.append("worksheet 3B: budget data")
    if count(h["a4"], 'class="mc2"') != 9 or count(h["a4"], 'class="bk"') != 4 or "nine instruments" not in h["a4"]:
        errs.append("worksheet 4A: items")
    if count(h["b4"], 'class="mc2"') != 9 or count(h["b4"], 'class="bk"') != len(PLACES):
        errs.append("worksheet 4B: items")
    if count(h["a5"], 'class="mc2"') != 10 or count(h["a5"], "<tr><td style='width:22pt'>") != len(SAMPLE_LOG):
        errs.append("worksheet 5A: items")
    if count(h["b5"], "<table class=\"t\">") != 3:
        errs.append("worksheet 5B: three round tables needed")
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
    for need in ("5 days", f"{2 * len(READINGS)} worksheets", f"{TOTAL} pages", "Grades 6–8", "No prep", "No tech", "Middle School Music", "Sub Plans"):
        if need not in txt:
            errs.append(f"cover lacks '{need}'")
    if not os.path.exists(HERO):
        errs.append("art/hero-folder.png missing")
    return errs


def key_text_errors(flat):
    """The answers printed in the PDF's key pages equal the checked data (read back with pdftotext -layout, so rows stay on one line)."""
    errs = []
    plain = flat
    flat = [norm(subprocess.run(["pdftotext", "-raw", "-f", str(i + 1), "-l", str(i + 1), PDF, "-"], capture_output=True, text=True, check=True).stdout)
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
        if f"Exit ticket {k}" not in kp or norm(TIX[k]) not in kp:
            errs.append(f"Key {k}: exit ticket answer missing")
    k1, k2, k3, k4, k5 = (flat[IX[f"k{k}"] - 1] for k in range(1, 6))
    for i in range(5):
        if f"Song {i + 1} {SONG_FORM_TEXT[i]}" not in k1:
            errs.append(f"Key 1: song {i + 1} not found")
    for i, (f, d) in enumerate(FORM_DEFS):
        if f"{i + 1} {FORM_ANS[f]} {f}" not in k1:
            errs.append(f"Key 1: form row {i + 1} not found")
    for i, c in enumerate(CHORUS):
        if f"Line {i + 1} {CHORUS_SYL[i]} {c}" not in k1:
            errs.append(f"Key 1: chorus line {i + 1} not found")
    if f"Different count: line {CHORUS_ODD}" not in k1 or f"Rondo: Song {RONDO_SONG}" not in k1:
        errs.append("Key 1: part B answers not found")
    for i, s in enumerate(SCENES2):
        if f"{i + 1} {MOOD_ANS[s[3]]} {s[1]}, {s[2]}, {s[3]}" not in k2:
            errs.append(f"Key 2: scene {i + 1} not found")
    for i, c in enumerate(CUES):
        if f"Cue {i + 1} {CUE_LEN[i]} {mmss(c[1])}–{mmss(c[2])}" not in k2:
            errs.append(f"Key 2: cue {i + 1} not found")
    if f"Total music {CUE_TOTAL} seconds; silence {CUE_SILENT} seconds" not in k2:
        errs.append("Key 2: totals not found")
    for i, j in enumerate(JOBS):
        if f"{i + 1} {JOB_ANS[j[0]]} {j[0]}" not in k3:
            errs.append(f"Key 3: job {j[0]} not found")
    for i, c in enumerate(CALLS):
        if f"{i + 1} {c[1]}" not in k3:
            errs.append(f"Key 3: call {i + 1} not found")
    for lab, v in (("Tickets", C_INCOME - CONCERT["bake"]), ("Income", C_INCOME), ("Costs", C_COST), ("Profit", C_PROFIT)):
        if f"{lab} {v} " not in k3:
            errs.append(f"Key 3: budget row {lab} not found")
    for i, w in enumerate(W4A_ORDER):
        if f"{i + 1} {GL[GROUP_OF[w]]} {w} ({GROUP_OF[w]})" not in k4:
            errs.append(f"Key 4: instrument {w} not found")
    for g, _, _ in GROUPS4:
        if f"{g}s {TERM_COUNTS[g]}" not in k4:
            errs.append(f"Key 4: count for {g} not found")
    for i, w in enumerate(W4B_ORDER):
        if f"{i + 1} {letter(PLACES.index(PLACE_OF[w]))} {w} ({PLACE_OF[w]})" not in k4:
            errs.append(f"Key 4: place of {w} not found")
    for i, (p, e) in enumerate(PHRASES5):
        if f"{i + 1} {EL_LETTER[e]} {p[:-1]} ({e})" not in k5:
            errs.append(f"Key 5: phrase {i + 1} not found")
    for i, (q, a) in enumerate(LOG_Q):
        if f"Q{i + 1} {a}" not in k5:
            errs.append(f"Key 5: log question {i + 1} not found")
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
    if tj["price"] != "8.00" or tj["license_price"] != "8.00" or not tj.get("tax_code"):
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
        if not title.startswith("Middle School Music Sub Plans"):
            errs.append("title must start with 'Middle School Music Sub Plans'")
    m2 = re.search(r"^## 2\. Description\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m2:
        errs.append("UPLOAD.md: description block missing")
    else:
        d = m2.group(1)
        low = d.lower()
        if any(re.search(rf"\b{b}\b", low) for b in BANNED) or re.search(r"\bai\b", low):
            errs.append("UPLOAD.md: description uses a banned word")
        for need in (f"({TOTAL} pages", "leave a rating", "Follow the Hudson Beat store", "5 days", "(20 pages)", "(5 pages)",
                     f"{ALL_MIN_LO} to {ALL_MIN_HI} minutes"):
            if need not in d:
                errs.append(f"UPLOAD.md: description lacks '{need}'")
    for need in (f"${PRICE}", f"{TOTAL} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    for f in ("release", "uploaded", "QA.md"):
        if os.path.exists(os.path.join(HERE, f)):
            errs.append(f"{f} exists: not written by the builder")
    src = open(os.path.join(HERE, "SOURCES.md")).read()
    for need in ("1914", "1899", "Hornbostel", "Schafer", "Wagner"):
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
    print(f"CHECK OK: {NQ} questions across {len(READINGS)} readings each tied to an evidence phrase found in its reading (data and printed PDF text); "
          f"answer keys read back from the PDF for {NQ} questions, {len(SONGS)} songs, {len(FORM_DEFS)} forms, {len(CHORUS)} chorus lines, {len(SCENES2)} scenes, {len(CUES)} cues, "
          f"{len(JOBS)} jobs, {len(CALLS)} situations, the concert budget, {len(INSTR4)} instruments and {len(PHRASES5)} element phrases; "
          f"5 days of {'/'.join(f'{MIN_SHORT[k]}-{MIN_FULL[k]}' for k in range(1, 6))} min; {TOTAL} Letter pages, footers, page references ok; "
          f"only Oswald/Source Sans 3, all embedded; preview {len(PREVIEW_PICKS)} watermarked pages; images 2000x2000, edges ok; layout ok; tpt.json and UPLOAD.md ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
