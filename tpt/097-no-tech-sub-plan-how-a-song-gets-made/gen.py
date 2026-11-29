#!/usr/bin/env python3
"""No-Tech Music Sub Plan, How a Song Gets Made, grades 6-8 (TpT 097): build the resource and verify it.

    python3 gen.py            build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --lowres   same, but square images at scale 1 (self-check only; --check rejects them)
    python3 gen.py --check    verify readings against their answer keys, counts, pages, fonts, images and files

A no-tech, no-music-skills sub plan for a 45-50 minute class: a timed lesson plan, a song journey chart (7 stages),
five short readings on production and audio careers with comprehension questions, five worksheets (map the journey,
match job to task, design a studio day, career card, vocabulary), an exit ticket, two answer-key pages and a sub report.
No devices, screens or instruments are needed. Built from the structure of tpt/033 and tpt/094.

Every question's evidence phrase must occur in its reading (checked in the data and again in the PDF text), every answer
key is computed from the same data and read back from the PDF, drawn counts (stages, stops, jobs, tasks, blanks, stars)
equal the numbers printed in the text, and page references ("Answer key on page N") are computed from the page plan.
Original content only; no real songs, artists or production claims about real recordings are made.
Rendering uses Playwright + Chromium through ../tools/render.js, fonts from ../fonts.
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
HERO = os.path.join(HERE, "art", "hero.png")

SLUG = "no-tech-sub-plan-how-a-song-gets-made"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#4696CC"          # the hero's blue (sampled from art/hero.png, checked by --check)
TITLE = "How a Song Gets Made"
SUBTITLE = "No-Tech Music Sub Plan · Grades 6–8"
LISTING_TITLE = "No-Tech Music Sub Plan Grades 6-8 | How a Song Gets Made, Audio Careers"
PRICE = "5.00"
DISCLOSURE = "Created with the help of digital and AI tools. Notation and answer keys are verified before release."
LOW_RES = "--lowres" in sys.argv

BANNED = ("christmas", "xmas", "santa", "hanukkah", "chanukah", "kwanzaa", "halloween", "thanksgiving", "easter",
          "youtube", "spotify", "checked by hand", "handmade", "classroom-tested", "hand-checked")

NUMW = {3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 10: "ten"}

# ---------------------------------------------------------------- content data
STAGES = [  # (name, description used in the reading and chart, short clue used on worksheet 1, who works here)
    ("Idea", "A spark appears: a few words, a rhythm tapped on a desk, or a feeling someone wants to share.",
     "A spark appears: a few words, a tapped rhythm or a feeling.", "the songwriter"),
    ("Writing", "The writer shapes the idea into a melody (the tune), lyrics (the words) and often chords.",
     "The writer shapes the idea into a melody, lyrics and chords.", "the songwriter"),
    ("Arranging", "Choices are made about which instruments and voices play which parts, and how the song is organized.",
     "Choices are made about which instruments and voices play which parts.", "the arranger"),
    ("Recording", "Microphones and recording equipment capture the performances so they are saved as tracks.",
     "Microphones capture the performances and save them as tracks.", "the producer, recording engineer and session musicians"),
    ("Mixing", "The separate recorded tracks are blended into one balanced recording.",
     "The separate tracks are blended into one balanced recording.", "the mixing engineer"),
    ("Mastering", "The finished mix gets a final polish so it sounds good everywhere it will be played.",
     "The finished mix gets a final polish for earbuds, car speakers and big stereos.", "the mastering engineer"),
    ("Release", "The song is shared with listeners, through streaming services, stores or other ways, along with its title, artist name and cover art.",
     "The song is shared with listeners, with its title, artist name and cover art.", "the team that shares the song"),
]
CLUE_ORDER = [4, 0, 6, 2, 5, 1, 3]          # worksheet 1 part A shows the clues in this scrambled order (stage indexes)
BANK_ORDER = [5, 2, 0, 6, 3, 1, 4]          # worksheet 1 part B word bank order

JOBS = [  # (job, what they do (worksheet 2), evidence phrase in its reading, reading number)
    ("Songwriter", "Creates the melody, lyrics and often the chords of a song", "creates the core of a song", 2),
    ("Arranger", "Decides which instruments and voices play which parts", "decides which instruments and voices play which parts", 2),
    ("Producer", "Guides the whole recording project and keeps the schedule on track", "guides the whole recording project", 3),
    ("Session musician", "Is hired to play on someone else's recording", "hired to perform on", 3),
    ("Recording engineer", "Chooses and places microphones and sets recording levels", "chooses and places microphones", 3),
    ("Mixing engineer", "Blends the separate tracks into one balanced recording", "blends them into one balanced recording", 4),
    ("Mastering engineer", "Gives the finished mix a final polish before release", "works on the finished mix", 4),
    ("Sound designer", "Creates sounds for films, video games and theater", "creates and chooses sounds", 5),
    ("Foley artist", "Performs everyday sounds, such as footsteps, in time with a film", "performs everyday sounds in time with the picture", 5),
    ("Live sound engineer", "Runs the sound system at a concert and adjusts it as it happens", "runs the sound system at concerts", 5),
]
TASK_PERM = [6, 2, 8, 0, 4, 9, 1, 5, 3, 7]   # worksheet 2: the task in slot k (letter A..J) belongs to JOBS[TASK_PERM[k]]

READINGS = [
    {"n": 1, "title": "The Journey of a Song", "jobs": [], "stages": True,
     "paras": ["Every song you hear started as something much smaller: an idea. Between that first spark and the moment you press play, "
               "a song usually travels through seven stages. The stages can overlap, and real projects do not always go in a straight line, "
               "but this order is a helpful map.",
               "@STAGES@",
               "Many people work on this journey. Some jobs belong to one stage, and others, such as the producer, help guide the project from start to finish. "
               "In a small studio or a bedroom setup, one person may do several jobs."],
     "qs": [
         {"t": "mc", "q": "How many stages does a song usually travel through, according to the reading?", "c": ["Five", "Six", "Seven", "Ten"], "a": 2, "ev": "seven stages"},
         {"t": "mc", "q": "Which stage comes right after recording?", "c": ["Arranging", "Mixing", "Mastering", "Release"], "a": 1, "after": "Recording"},
         {"t": "mc", "q": "What happens in mastering?", "c": ["Microphones capture the performances", "The finished mix gets a final polish",
                                                              "The writer shapes the idea into a melody", "The song is shared with listeners"], "a": 1, "ev": "final polish"},
         {"t": "sa", "q": "The reading says the stages can overlap. What does that mean?", "sample": "The stages do not always happen in a straight line; real projects can go back and forth.", "ev": "can overlap"},
         {"t": "sa", "q": "Which stage would you most like to work on, and why?", "sample": "Answers vary. Accept any stage with a reason.", "ev": None},
     ]},
    {"n": 2, "title": "Writers and Planners", "jobs": ["Songwriter", "Arranger"], "stages": False,
     "paras": ["A songwriter creates the core of a song: its melody, its lyrics and often its chords, the groups of notes that support the tune. "
               "Some songwriters work alone. Others write in pairs or in teams, trading ideas until the song feels right. Someone who writes only the words "
               "is called a lyricist, and a person who focuses on writing the music is often called a composer.",
               "Songwriters often make a demo, which is a rough early recording of the idea. A demo might be a voice with one instrument, and it does not need "
               "to sound perfect. Its job is to let other people hear the song before a lot of time and money go into the final version.",
               "An arranger decides which instruments and voices play which parts, and when they play them. Should the first verse be just a voice and a guitar? "
               "Should the drums join at the chorus? Arrangers also plan the order of the sections, such as verse, chorus and bridge. Some arrangers write parts "
               "on paper for other musicians to read. Others work out the parts with the artist in the studio.",
               "On many projects the lines between jobs are blurry. A singer-songwriter may write a song and arrange it too, so one person may hold several jobs."],
     "qs": [
         {"t": "mc", "q": "What is a demo?", "c": ["A final version sold in stores", "A rough early recording of an idea", "A type of microphone", "A job in the studio"], "a": 1, "ev": "rough early recording"},
         {"t": "mc", "q": "Which person writes only the words of a song?", "c": ["Arranger", "Composer", "Lyricist", "Mixer"], "a": 2, "ev": "writes only the words is called a lyricist"},
         {"t": "mc", "q": "What does an arranger decide?", "c": ["Which instruments and voices play which parts, and when", "How loud the song is on the radio",
                                                                  "Which microphone to buy", "When the song is released"], "a": 0, "ev": "which instruments and voices play which parts"},
         {"t": "sa", "q": "Why might a songwriter make a demo?", "sample": "So other people can hear the song before a lot of time and money go into the final version.", "ev": "before a lot of time and money"},
         {"t": "sa", "q": "The reading says one person may hold several jobs. Give an example from the reading.", "sample": "A singer-songwriter may write a song and arrange it too.", "ev": "may hold several jobs"},
     ]},
    {"n": 3, "title": "Inside the Recording Studio", "jobs": ["Producer", "Recording engineer", "Session musician"], "stages": False,
     "paras": ["Most recording studios have more than one room. Performers play or sing in the live room or in a small vocal booth. The producer and the engineer "
               "work in the control room, where they listen through speakers called studio monitors. Microphones turn sound waves into electrical signals "
               "that recording equipment can store.",
               "The producer guides the whole recording project. Producers help decide how the song should sound, encourage performers to do their best, "
               "and keep the schedule on track. Producers work in different ways: some also write or play, while others mostly listen and give feedback.",
               "The recording engineer, sometimes called a tracking engineer, runs the equipment. This person chooses and places microphones, sets recording levels "
               "so the sound is clean (not too quiet, and not so loud that it distorts), and keeps track of every take. A take is one attempt at performing a part.",
               "A session musician is a skilled player who is hired to perform on someone else's recording. Session musicians are not permanent members of the band, "
               "so they must learn new parts quickly and play them well.",
               "Often each instrument or voice is recorded as its own track. This lets the team fix or redo one part without recording the whole song again."],
     "qs": [
         {"t": "mc", "q": "Where do the producer and the engineer usually listen?", "c": ["The vocal booth", "The control room", "The live room", "The hallway"], "a": 1, "ev": "work in the control room"},
         {"t": "mc", "q": "Who is hired to play on someone else's recording?", "c": ["Producer", "Lyricist", "Session musician", "Mastering engineer"], "a": 2, "ev": "session musician is a skilled player who is hired to perform on"},
         {"t": "mc", "q": "What does a recording engineer do?", "c": ["Chooses and places microphones and sets recording levels", "Writes the lyrics", "Decides when the song is released",
                                                                       "Blends the tracks into one mix"], "a": 0, "ev": "chooses and places microphones"},
         {"t": "sa", "q": "What is a take?", "sample": "One attempt at performing a part.", "ev": "one attempt at performing a part"},
         {"t": "sa", "q": "Why is it useful to record each instrument or voice as its own track?", "sample": "The team can fix or redo one part without recording the whole song again.", "ev": "redo one part without recording the whole song again"},
     ]},
    {"n": 4, "title": "Blend and Polish", "jobs": ["Mixing engineer", "Mastering engineer"], "stages": False,
     "paras": ["After recording, a song is a collection of separate tracks: vocals, drums, bass, guitar and more. The mixing engineer blends them into one balanced recording. "
               "The main tools are levels (how loud each track is), panning (placing a sound toward the left or right speaker), EQ and reverb. "
               "EQ, short for equalization, makes some pitches, such as bass or treble, stronger or weaker. Reverb is an effect that adds a feeling of space, "
               "like singing in a big hall. A good mix lets listeners hear everything that matters.",
               "The mastering engineer works on the finished mix. Mastering is the last stage of audio work before a song is released. The engineer listens on "
               "high-quality speakers in a carefully designed room and makes small adjustments so the song sounds good on many kinds of playback, such as earbuds, "
               "car speakers and big stereo systems. The engineer also sets the overall loudness.",
               "When songs are released together on an album, mastering also helps them sound like they belong together, and the engineer sets the gaps between them. "
               "Mixing and mastering are often done by different people, because a fresh set of ears can notice things that someone who has worked on the song "
               "for a long time may miss."],
     "qs": [
         {"t": "mc", "q": "What is panning?", "c": ["Making a sound louder", "Placing a sound toward the left or right speaker", "Adding a feeling of space", "Recording a take"], "a": 1, "ev": "toward the left or right speaker"},
         {"t": "mc", "q": "Who works on the finished mix as the last stage of audio work?", "c": ["Mixing engineer", "Arranger", "Mastering engineer", "Session musician"], "a": 2, "ev": "the mastering engineer works on the finished mix"},
         {"t": "mc", "q": "What does EQ do?", "c": ["Makes some pitches stronger or weaker", "Adds an echo", "Chooses the cover art", "Sets the order of the songs"], "a": 0, "ev": "stronger or weaker"},
         {"t": "sa", "q": "Why does a mastering engineer check a song on earbuds, car speakers and big stereos?", "sample": "So the song sounds good on many kinds of playback.", "ev": "sounds good on many kinds of playback"},
         {"t": "sa", "q": "Why might mixing and mastering be done by different people?", "sample": "A fresh set of ears can notice things that someone who worked on the song for a long time may miss.", "ev": "fresh set of ears"},
     ]},
    {"n": 5, "title": "Sound Beyond Songs", "jobs": ["Sound designer", "Foley artist", "Live sound engineer"], "stages": False,
     "paras": ["Audio careers are not only about songs. People who work with sound are needed in films, video games, theater, podcasts and live events.",
               "A sound designer creates and chooses sounds for films, video games, theater and apps: the hum of a spaceship, the click of a menu or the rustle "
               "of a forest at night. Some sounds are recorded from the real world. Others are built by layering and changing many sounds until they fit.",
               "A foley artist performs everyday sounds in time with the picture on a screen, such as footsteps, a closing door or the rustle of a jacket. "
               "Foley artists use props, like different shoes on different floor surfaces or a bag of crumpled paper, to make sounds that fit what the audience sees.",
               "A live sound engineer runs the sound system at concerts, theater shows and speeches. Before the event, the engineer sets up speakers and microphones "
               "and runs a soundcheck, a test to make sure everything works and sounds right. During the event the engineer adjusts the sound as it happens, "
               "because a live show has no second takes.",
               "What these jobs share is careful listening. Each one starts with a question: what should the audience hear, and how should it feel?"],
     "qs": [
         {"t": "mc", "q": "Which job performs everyday sounds in time with a film?", "c": ["Sound designer", "Foley artist", "Live sound engineer", "Songwriter"], "a": 1, "ev": "a foley artist performs everyday sounds in time with the picture"},
         {"t": "mc", "q": "What is a soundcheck?", "c": ["A test to make sure everything works and sounds right", "A review of a new song", "A type of microphone", "A list of the performers"], "a": 0, "ev": "a test to make sure everything works"},
         {"t": "mc", "q": "Which of these is a sound designer's job?", "c": ["Creating sounds for a video game", "Setting the gaps between album songs", "Hiring session musicians", "Choosing a band's name"], "a": 0, "ev": "creates and chooses sounds for films, video games"},
         {"t": "sa", "q": "Why does a live sound engineer get no second takes?", "sample": "A live show happens once, so the engineer has to adjust the sound as it happens.", "ev": "no second takes"},
         {"t": "sa", "q": "Name one prop a foley artist might use and the sound it could make.", "sample": "A bag of crumpled paper could make a rustling sound; shoes on different floors make footsteps.", "ev": "a bag of crumpled paper"},
     ]},
]

VOCAB = [  # (term, sentence with a blank); every term occurs in the readings
    ("demo", "A ____ is a rough early recording of a song idea."),
    ("take", "One attempt at performing a part is called a ____."),
    ("track", "Each instrument or voice is often recorded as its own ____."),
    ("control room", "Producers and engineers listen through studio monitors in the ____."),
    ("microphone", "A ____ turns sound waves into electrical signals."),
    ("panning", "____ places a sound toward the left or right speaker."),
    ("EQ", "____ makes some pitches stronger or weaker."),
    ("reverb", "____ adds a feeling of space, like singing in a big hall."),
    ("soundcheck", "A ____ is a test before an event to make sure everything works."),
    ("foley", "A ____ artist performs everyday sounds in time with a film."),
]
VOCAB_ORDER = [7, 2, 9, 4, 0, 6, 1, 8, 3, 5]   # word bank order

STUDIO = [  # (task for the studio-day schedule, job that does it, evidence phrase in a reading)
    ("Set up the microphones and set the recording levels", "Recording engineer", "chooses and places microphones, sets recording levels"),
    ("Record the main parts, one take at a time", "Recording engineer", "keeps track of every take"),
    ("Record a part played by a hired player", "Session musician", "hired to perform on"),
    ("Encourage the performers and keep the schedule on track", "Producer", "keep the schedule on track"),
    ("Decide which instruments and voices play which parts", "Arranger", "decides which instruments and voices play which parts"),
    ("Listen back and decide which takes to keep", "Producer", "how the song should sound"),
]

PAGE_NAMES = {  # page key -> name used on previews and in the contents table
    "plan": "Lesson plan", "notes": "Sub notes", "chart": "Song journey chart",
    "r1": "Reading 1", "r2": "Reading 2", "r3": "Reading 3", "r4": "Reading 4", "r5": "Reading 5",
    "w1": "Map the journey", "w2": "Match job to task", "w3": "Design a studio day", "w4": "Career card", "w5": "Vocabulary",
    "exit": "Exit ticket", "keyA": "Answer key: readings", "keyB": "Answer key: worksheets", "report": "Sub report",
}

PLAN = ["cover", "teacher", "plan", "notes", "chart", "r1", "r2", "r3", "r4", "r5", "w1", "w2", "w3", "w4", "w5", "exit",
        "keyA", "keyB", "report", "terms"]
IX = {k: i + 1 for i, k in enumerate(PLAN)}
TOTAL = len(PLAN)


def pg(k):
    return f"page {IX[k]}"


def rd_page(n):
    return f"r{n}"


STEPS = [  # (minutes, optional, title, text, words to say)
    (5, False, "Welcome and do-now",
     "Greet the class and write this on the board or say it aloud: <b>Name one person, other than the singer, who helps a song get made.</b> Give 2 minutes to write, then take 3 answers.",
     "Today we are following one song from its first idea all the way to release. Nobody needs to know how to play music."),
    (10, False, "Reading 1: the journey of a song",
     f"Hand out Reading 1 ({pg('r1')}). Students read silently or with a partner, then answer the 5 questions. Check each student has started after 3 minutes.",
     "As you read, notice the order of the seven stages."),
    (6, False, "Worksheet 1: map the journey",
     f"Hand out Worksheet 1 ({pg('w1')}). The song journey chart ({pg('chart')}) is the reference: copy it, or show it to the class.",
     "Put the stages in order from memory first, then check the chart."),
    (10, False, "Career jigsaw: one reading each",
     f"Give each row one reading: Row A gets Reading 2 ({pg('r2')}), Row B gets Reading 3 ({pg('r3')}), Row C gets Reading 4 ({pg('r4')}) and Row D gets Reading 5 ({pg('r5')}). "
     "Students read and answer their 5 questions. A row that finishes early swaps readings with a neighbor row.",
     "Each row becomes the expert on its jobs."),
    (5, True, "Share out (optional)",
     "Ask one student from each row to name one job from their reading and say what that person does, in one sentence. Keep a set of all four readings on each table for the next step.",
     "Tell us one job from your reading and what that person does."),
    (6, False, "Worksheet 2: match job to task",
     f"Hand out Worksheet 2 ({pg('w2')}). Students may look back at all five readings.",
     "Every job has one task that fits it. Use the readings to find proof."),
    (5, False, "Choose one: studio day or career card",
     f"Students choose Worksheet 3, Design a Studio Day ({pg('w3')}), or Worksheet 4, Career Card ({pg('w4')}). Unfinished work can be finished at home.",
     "Pick the job you would most like to try."),
    (3, False, "Exit ticket",
     f"Hand out the exit ticket ({pg('exit')}). Collect it at the door and leave it with the sub report.",
     "Before you leave, tell me one thing you learned."),
]
MIN_FULL = sum(s[0] for s in STEPS)
MIN_SHORT = sum(s[0] for s in STEPS if not s[1])

BONUS_MIX = ("Hands-up mixing (any spare minutes). The whole class says the same steady chant, such as counting 1 2 3 4, over and over. "
             "The sub raises a hand to show the volume: hand high is loud, hand at waist height is quiet, a flat hand pushed out means silent. "
             "Then point left or right so only that half of the room chants (that is panning). To finish, lower the hand to one medium level for everyone, "
             "which is a little like how mastering sets one overall level.")

PARTS = [  # (label, first key, last key, use)
    ("Teacher notes", "teacher", "teacher", "How it works, set-up, timing, standards"),
    ("Lesson plan, sub notes and journey chart", "plan", "chart", "Timed 45–50 minute plan, fill-in class notes, 7-stage reference"),
    ("5 readings with questions", "r1", "r5", "Production and audio careers, 5 questions each"),
    ("5 worksheets", "w1", "w5", "Map, match, studio day, career card, vocabulary"),
    ("Exit ticket", "exit", "exit", "Two tickets per page"),
    ("Answer keys", "keyA", "keyB", "Readings and worksheets"),
    ("Sub report", "report", "report", "Notes back to you"),
    ("Terms of use and thank you", "terms", "terms", "Licence, credits and a rating request"),
]


def prange(a, b):
    return str(IX[a]) if a == b else f"{IX[a]}–{IX[b]}"


def reading_text(r):
    parts = []
    for p in r["paras"]:
        if p == "@STAGES@":
            parts += [f"{name}. {desc}" for name, desc, _, _ in STAGES]
        else:
            parts.append(p)
    return " ".join(parts)


def letter(i):
    return "ABCDEFGHIJ"[i]


def task_slot(job_index):
    return TASK_PERM.index(job_index)


W2_ANSWERS = [letter(task_slot(i)) for i in range(len(JOBS))]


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


def page(sub, tag, tagsub, inner, n, watermark=False, name=False, ak=False, right=None):
    r = f"Page {n}" if right is None else f"{right} · Page {n}"
    return (f'<section class="page">{wm(watermark)}{top(sub, tag, tagsub, ak=ak)}{NAME if name else ""}'
            f'<div class="main">{inner}</div>{foot(r)}</section>')


def fl(label):
    return f'<div class="fl"><b>{label}</b><span></span></div>'


def lines(k):
    return '<div class="fbox">' + '<div class="ln2"></div>' * k + '</div>'


def star(size=20):
    return (f'<svg class="st" width="{size}pt" height="{size}pt" viewBox="0 0 24 24" style="display:block">'
            f'<path d="M12 3.2 L14.6 9.2 L21 9.8 L16.2 14.1 L17.6 20.4 L12 17.1 L6.4 20.4 L7.8 14.1 L3 9.8 L9.4 9.2 Z" '
            f'fill="#fff" stroke="#000" stroke-width="1.5" stroke-linejoin="round"/></svg>')


# ---------------------------------------------------------------- pages
def plan_page(n, watermark=False):
    li = ""
    t = 0
    for m, opt, title, text, say in STEPS:
        a = t
        t += m
        tag = '<span class="opt">OPTIONAL</span>' if opt else ""
        li += (f'<li><div class="tm"><b>{m} min</b><span>{a}–{t}</span></div><div class="tx"><b class="hd">{title}</b>{tag}<br>{text}'
               f'<br><span class="say">Say: “{say}”</span></div></li>')
    inner = (f'<div class="meta"><div><b class="k">Time</b>{MIN_SHORT} to {MIN_FULL} minutes. Skip the optional step for a {MIN_SHORT}-minute class.</div>'
             f'<div><b class="k">You need</b>Copies of pages {IX["r1"]}–{IX["exit"]} (one set per student) and pencils. No devices, no instruments.</div>'
             f'<div><b class="k">Music skills</b>None. Everything is reading, writing and talking.</div></div>'
             f'<ol class="steps">{li}</ol>'
             f'<div class="box" style="margin-top:2pt;font-size:9.6pt;line-height:1.25;padding:5pt 9pt"><b>Bonus, no music skills needed.</b> {BONUS_MIX}</div>'
             f'<div class="small" style="margin-top:5pt">Answer keys are on pages {IX["keyA"]} and {IX["keyB"]}. Leave notes on the sub report ({pg("report")}).</div>')
    return page("Sub plan · one class period", "SUB PLAN", f"{MIN_SHORT}–{MIN_FULL} min", inner, n, watermark)


def notes_page(n, watermark=False):
    rows = "".join(f"<tr><td><b>Row {rw}</b></td><td>Reading {rn}: {escape(READINGS[rn - 1]['title'])}</td><td>{pg(rd_page(rn))}</td><td style='width:110pt'></td></tr>"
                   for rw, rn in zip("ABCD", (2, 3, 4, 5)))
    inner = (f'<div class="how">Teacher: fill this in before you leave. It is the only page the sub needs to read first.</div>'
             + fl("Class / period:") + fl("Room and where the copies are:") + fl("Where students turn in work:")
             + fl("Students who need extra help or a quiet spot:") + fl("A teacher or neighbor to ask for help:")
             + f'<div class="part2">Reading rows for the career jigsaw</div>'
             f'<table class="t"><tr><th>Row</th><th>Reading</th><th>Page</th><th>Names or notes</th></tr>{rows}</table>'
             f'<div class="part2">If students finish early</div>'
             f'<ul class="doc" style="font-size:11pt;margin:2pt 0 0;padding-left:16pt"><li>Worksheet 5, Vocabulary ({pg("w5")}).</li>'
             f'<li>Swap readings with another row and answer that row’s questions.</li>'
             f'<li>Finish Worksheet 3 or 4, whichever they did not choose.</li></ul>'
             f'<div class="part2">If you finish early or have spare minutes</div>'
             f'<p style="font-size:11pt;margin:2pt 0 0">Ask: <i>If you could add one job to the song journey, what would it be, and at which stage?</i> '
             f'Take answers from three students.</p>'
             f'<div class="part2">Notes for the substitute</div>{lines(7)}')
    return page("Sub notes · fill in before you leave", "SUB NOTES", "teacher fills in", inner, n, watermark)


def chart_page(n, watermark=False):
    rows = "".join(
        f'<div class="stg" data-stage="{i + 1}"><div class="no">{i + 1}</div><div class="nm">{name}</div><div class="ds">{escape(desc)}</div>'
        f'<div class="wh"><b>Who works here</b>{who}</div></div>' for i, (name, desc, _, who) in enumerate(STAGES))
    inner = (f'<div class="how">A song usually travels through <b>{NUMW[len(STAGES)]} stages</b>. Real projects can overlap or loop back, '
             f'and in a small studio one person may do several jobs.</div>{rows}'
             f'<div class="small">Reference for Worksheet 1 ({pg("w1")}) and Worksheet 2 ({pg("w2")}).</div>')
    return page("Song journey chart · reference", "CHART", f"{len(STAGES)} stages", inner, n, watermark)


def reading_page(r, n, watermark=False):
    paras = ""
    for p in r["paras"]:
        if p == "@STAGES@":
            paras += "<ol>" + "".join(f"<li><b>{name}.</b> {escape(desc)}</li>" for name, desc, _, _ in STAGES) + "</ol>"
        else:
            paras += f"<p>{escape(p)}</p>"
    chips = ""
    if r["jobs"]:
        chips = '<div class="chips"><b>Jobs in this reading:</b>' + "".join(f"<i>{j}</i>" for j in r["jobs"]) + "</div>"
    qs = ""
    for i, q in enumerate(r["qs"]):
        if q["t"] == "mc":
            opts = "".join(f'<div><b>{letter(k)}</b><span>{escape(c)}</span></div>' for k, c in enumerate(q["c"]))
            qs += f'<div class="q"><span class="qn">{i + 1}</span>{escape(q["q"])}<div class="opts">{opts}</div></div>'
        else:
            qs += f'<div class="q"><span class="qn">{i + 1}</span>{escape(q["q"])}{lines(2)}</div>'
    inner = f'{chips}<div class="rd">{paras}</div><div class="part2">Questions</div>{qs}'
    return page(f"Reading {r['n']} · {escape(r['title'])}", "READING", f"{len(r['qs'])} questions", inner, n, watermark, name=True,
                right=f"Answer key on page {IX['keyA']}")


def w1_page(n, watermark=False):
    clues = "".join(f'<div class="clue"><div class="bx"></div><div>{escape(STAGES[i][2])}</div></div>' for i in CLUE_ORDER)
    bank = "".join(f'<span class="bw">{STAGES[i][0]}</span>' for i in BANK_ORDER)
    # a winding road with 7 stops drawn from the stage list
    W, H = 560, 200
    xs = [40 + i * (W - 80) / (len(STAGES) - 1) for i in range(len(STAGES))]
    ys = [95 if i % 2 == 0 else 50 for i in range(len(STAGES))]
    d = f"M{xs[0]:.1f} {ys[0]} " + " ".join(f"S{(xs[i] + xs[i - 1]) / 2:.1f} {(ys[i] + ys[i - 1]) / 2 + (-30 if i % 2 else 30):.1f} {xs[i]:.1f} {ys[i]}" for i in range(1, len(xs)))
    stops = "".join(
        f'<g class="stop"><circle cx="{x:.1f}" cy="{y}" r="17" fill="#fff" stroke="#000" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 6}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="17">{i + 1}</text></g>'
        for i, (x, y) in enumerate(zip(xs, ys)))
    road = (f'<svg width="520pt" height="{H * 520 / W:.0f}pt" viewBox="0 0 {W} {H}" style="display:block;margin:6pt auto 0">'
            f'<path d="{d}" fill="none" stroke="{ACCENT}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="7 7" stroke-linecap="round"/>{stops}</svg>')
    names = "".join(f'<div style="flex:1;text-align:center"><div style="border-bottom:1pt solid #000;height:16pt"></div><div class="small">stop {i + 1}</div></div>'
                    for i in range(len(STAGES)))
    inner = (f'<div class="how">Use Reading 1 ({pg("r1")}) or the chart ({pg("chart")}) to check your work.</div>'
             f'<div class="part2">Part A. Which stage? Write its number (1 to {len(STAGES)}) in the box.</div>{clues}'
             f'<div class="part2">Part B. Map the journey. Write the stage names on the lines under the road, in order.</div>'
             f'<div class="bank">{bank}</div>{road}<div style="display:flex;gap:6pt;margin:4pt 0 0">{names}</div>')
    return page("Worksheet 1 · Map the journey", "WORKSHEET 1", f"{len(STAGES)} stages", inner, n, watermark, name=True,
                right=f"Answer key on page {IX['keyB']}")


def w2_page(n, watermark=False):
    left = "".join(f'<div class="mj"><div class="bx"></div><b>{i + 1}.</b><span>{j[0]}</span></div>' for i, j in enumerate(JOBS))
    right = "".join(f'<div class="mt"><div class="lt">{letter(k)}</div><span>{escape(JOBS[TASK_PERM[k]][1])}</span></div>' for k in range(len(JOBS)))
    inner = (f'<div class="how">Write the letter of the task that fits each job. Use the readings ({IX["r2"]}–{IX["r5"]}) to find proof. '
             f'Each task is used once.</div>'
             f'<div class="mrow"><div><div class="part2">{NUMW[len(JOBS)].title()} jobs</div>{left}</div>'
             f'<div><div class="part2">{NUMW[len(JOBS)].title()} tasks</div>{right}</div></div>'
             f'<div class="part2" style="margin-top:10pt">Prove it</div>'
             f'<div class="fl"><b>Pick one match and write the sentence from the reading that proves it:</b></div>{lines(3)}')
    return page("Worksheet 2 · Match job to task", "WORKSHEET 2", f"{len(JOBS)} jobs", inner, n, watermark, name=True,
                right=f"Answer key on page {IX['keyB']}")


def w3_page(n, watermark=False):
    bank = "".join(f'<div class="mj" style="margin:0 0 3pt"><div class="bx" style="flex:0 0 14pt;height:14pt;margin-top:1pt"></div><span>{escape(t)}</span></div>' for t, _, _ in STUDIO)
    times = ["9:00", "10:00", "11:00", "1:00", "2:00", "3:00"]
    blocks = "".join(f'<div class="blk"><div class="tm">{t}</div><div class="ft">{fl("Task from the bank:")}{fl("Who does it (job):")}</div></div>' for t in times)
    inner = (f'<div class="how">You are the producer of a one-day recording session for a song you invent. '
             f'The {NUMW[len(STUDIO)]} tasks below are the work. Put them in an order that makes sense, one in each time slot, and name the job that does each one. '
             f'Use Readings 2 and 3 ({IX["r2"]}–{IX["r3"]}).</div>'
             f'<div class="box" style="margin:4pt 0 6pt"><b>Task bank</b> (tick each one as you use it)<div style="margin-top:3pt">{bank}</div></div>'
             + fl("My song idea (title and style):") + blocks
             + f'<div class="fl"><b>One thing that could go wrong, and how the team would fix it:</b></div>{lines(2)}')
    return page("Worksheet 3 · Design a studio day", "WORKSHEET 3", f"{len(STUDIO)} slots", inner, n, watermark, name=True,
                right=f"Answer key on page {IX['keyB']}")


def w4_page(n, watermark=False):
    stars = "".join(star(20) for _ in range(5))
    inner = (f'<div class="how">Choose one job from Readings 2 to 5 ({IX["r2"]}–{IX["r5"]}) and make a career card for it. Use facts from the reading.</div>'
             f'<div class="card"><div class="bar">Career card</div>'
             + fl("Job title:") + fl("Stage of the song journey where it works:") +
             '<div class="fl"><b>What this person does:</b></div>' + lines(4) +
             fl("Places or equipment (for example a room or a tool):") + fl("Skills it takes (listening, teamwork, patience…):") +
             '<div class="fl"><b>A problem this person might solve at work:</b></div>' + lines(3) +
             f'<div class="stars"><b>Would I like this job?</b>{stars}<span class="small" style="margin-left:6pt">(5 stars = a lot)</span></div></div>'
             f'<div class="part2" style="margin-top:9pt">Why I rated it that way</div>{lines(5)}')
    return page("Worksheet 4 · Career card", "WORKSHEET 4", "pick a job", inner, n, watermark, name=True, right=f"Answer key on page {IX['keyB']}")


def blank(s):
    return escape(s).replace("____", '<span class="blank">&nbsp;</span>')


def w5_page(n, watermark=False):
    bank = "".join(f'<span class="bw">{VOCAB[i][0]}</span>' for i in VOCAB_ORDER)
    sents = "".join(f'<div class="clue" style="margin:0 0 17pt;font-size:12.4pt"><b style="font-family:Oswald">{i + 1}.</b><div>{blank(s)}</div></div>'
                    for i, (_, s) in enumerate(VOCAB))
    inner = (f'<div class="how">Fill each blank with a word from the bank. Each word is used once. The words are in the readings.</div>'
             f'<div class="bank">{bank}</div>{sents}'
             f'<div class="part2" style="margin-top:6pt">Your turn</div><div class="fl"><b>Choose two words from the bank and write your own sentence for each:</b></div>{lines(5)}')
    return page("Worksheet 5 · Vocabulary", "WORKSHEET 5", f"{len(VOCAB)} words", inner, n, watermark, name=True, right=f"Answer key on page {IX['keyB']}")


def exit_page(n, watermark=False):
    t = ('<div class="ticket"><div class="th">Exit ticket<span>name ____________</span></div>'
         '<div class="fl"><b>One job I learned about today:</b><span></span></div>'
         '<div class="fl"><b>One thing that job does:</b><span></span></div>'
         '<div class="fl"><b>One question I still have:</b><span></span></div>'
         '<div class="fl"><b>The stage of the song journey I would most like to work on, and why:</b></div>' + lines(4) +
         '<div class="sc"><b>How well do I understand how a song gets made?</b><i>1</i><i>2</i><i>3</i><i>4</i><span class="small">(4 = very well)</span></div></div>')
    inner = (f'<div class="how">Complete one ticket and hand it in. The second ticket is a spare. Cut along the dashed lines if you like.</div>{t}{t}')
    return page("Exit ticket", "EXIT TICKET", "2 per page", inner, n, watermark)


def key_a(n, watermark=False):
    out = ""
    for r in READINGS:
        rows = ""
        for i, q in enumerate(r["qs"]):
            if q["t"] == "mc":
                rows += f'<tr><td class="q1">Q{i + 1}</td><td class="q2">{letter(q["a"])}</td><td>{escape(q["c"][q["a"]])}</td></tr>'
            else:
                rows += f'<tr><td class="q1">Q{i + 1}</td><td class="q2">SA</td><td>{escape(q["sample"])}</td></tr>'
        out += f'<div class="kh">Reading {r["n"]}: {escape(r["title"])}</div><table class="k">{rows}</table>'
    note = '<div class="small">SA = short answer; accept any answer that is supported by the reading. Each answer can be found in its reading.</div>'
    return page("Answer key · readings", "ANSWER KEY", "readings 1–5", out + note, n, watermark, ak=True)


def key_b(n, watermark=False):
    k1 = "".join(f'<tr><td class="q1">{k + 1}</td><td class="q2">{STAGES[i][0]}</td><td></td></tr>' for k, i in enumerate(range(len(STAGES))))
    clue_rows = "".join(f'<tr><td class="q1">Clue {c + 1}</td><td class="q2">{CLUE_ORDER[c] + 1}</td><td>{STAGES[CLUE_ORDER[c]][0]}</td></tr>' for c in range(len(CLUE_ORDER)))
    k2 = "".join(f'<tr><td class="q1">{i + 1}</td><td class="q2">{W2_ANSWERS[i]}</td><td>{j[0]}</td></tr>' for i, j in enumerate(JOBS))
    k5 = "".join(f'<tr><td class="q1">{i + 1}</td><td class="q2">{VOCAB[i][0]}</td><td></td></tr>' for i in range(len(VOCAB)))
    studio = "".join(f"<li>{escape(t)}: <b>{j}</b></li>" for t, j, _ in STUDIO)
    out = (f'<div class="cols"><div><div class="kh">Worksheet 1, Part A (clue: stage number)</div><table class="k">{clue_rows}</table>'
           f'<div class="kh">Worksheet 1, Part B (stops in order)</div><table class="k">{k1}</table>'
           f'<div class="kh">Worksheet 2 (job: task letter)</div><table class="k">{k2}</table></div>'
           f'<div><div class="kh">Worksheet 5 (sentence: word)</div><table class="k">{k5}</table>'
           f'<div class="kh">Worksheet 3, studio day</div><p style="font-size:10.4pt;margin:0 0 3pt">Answers vary. Look for: set-up and levels first; recording in the middle; '
           f'listening back last; each task matched to the job that does it in the readings:</p><ul style="font-size:10.2pt;margin:0 0 6pt;padding-left:13pt">{studio}</ul>'
           f'<div class="kh">Worksheet 4, model career card</div>'
           f'<p style="font-size:10.4pt;margin:0 0 5pt"><b>Job:</b> Mastering engineer. <b>Stage:</b> 6, Mastering. <b>What I do:</b> I work on the finished mix and make small adjustments so the song sounds good on earbuds, '
           f'car speakers and big stereo systems, and I set the overall loudness. <b>Places or equipment:</b> high-quality speakers in a carefully designed room. '
           f'<b>Skills:</b> careful listening. <b>Problem:</b> making songs on an album sound like they belong together. Other jobs are fine when facts match the reading.</p>'
           f'<div class="kh">Exit ticket</div><p style="font-size:10.4pt;margin:0">Answers vary.</p></div></div>')
    return page("Answer key · worksheets", "ANSWER KEY", "worksheets 1–5", out, n, watermark, ak=True)


CB = ('<svg width="11pt" height="11pt" viewBox="0 0 11 11" style="display:inline-block;vertical-align:-2pt">'
      '<rect x=".7" y=".7" width="9.6" height="9.6" rx="2" fill="#fff" stroke="#000" stroke-width="1.2"/></svg>')


def report_page(n, watermark=False):
    inner = (f'<div class="how">Substitute: please complete this and leave it for the teacher.</div>'
             + fl("Date and class / period:") + fl("Substitute name:")
             + '<div class="part2">What we finished</div>'
             + "".join(f'<div style="margin:0 0 5pt;font-size:10.8pt">{c} {s}</div>' for c, s in
                       [(CB, f"Reading 1 and Worksheet 1 (pages {IX['r1']}, {IX['w1']})"), (CB, f"The career jigsaw readings (pages {IX['r2']}–{IX['r5']})"),
                        (CB, f"Worksheet 2, match job to task (page {IX['w2']})"), (CB, f"Worksheet 3 or 4 (pages {IX['w3']}, {IX['w4']})"),
                        (CB, f"Exit tickets collected (page {IX['exit']})")])
             + '<div class="part2">How it went</div>' + lines(5)
             + '<div class="part2">Students who were especially helpful</div>' + lines(2)
             + '<div class="part2">Students who need a follow-up</div>' + lines(2)
             + '<div class="part2">Anything else I should know</div>' + lines(3))
    return page("Sub report · notes for the teacher", "SUB REPORT", "leave on my desk", inner, n, watermark)


def teacher_page(n):
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{prange(f, l)}</td><td>{u}</td></tr>" for a, f, l, u in PARTS)
    return (f'<section class="page doc tn"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">{SUBTITLE} · {len(READINGS)} readings · {TOTAL} pages</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2>'
            f'<p>A complete class period for a substitute who has no music background. Students follow a song from first idea to release, read about the jobs '
            f'behind it (songwriter, arranger, producer, session musician, recording engineer, mixing engineer, mastering engineer, sound designer, foley artist and live sound engineer) '
            f'and show what they learned on worksheets. There are no devices, screens, instruments or audio to play. Everything is reading, writing and talking.</p>'
            f'<h2>Set up (about 10 minutes, once)</h2><ol>'
            f'<li>Fill in the sub notes ({pg("notes")}): the class, where copies are, who to ask.</li>'
            f'<li>Copy pages {IX["r1"]}–{IX["exit"]} for each student. Copy the chart ({pg("chart")}) for each table or show one copy.</li>'
            f'<li>Leave the lesson plan ({pg("plan")}), both answer keys (pages {IX["keyA"]}–{IX["keyB"]}) and the sub report ({pg("report")}) in the folder.</li></ol>'
            f'<h2>Timing</h2><p>The plan runs {MIN_SHORT} minutes with every required step, or {MIN_FULL} minutes with the optional share-out. '
            f'For a 45-minute class, skip the share-out. Unfinished worksheets can go home.</p>'
            f'<h2>How the lesson works</h2><p>Everyone reads Reading 1. Then each row of desks becomes the expert on one career reading (Readings 2 to 5), '
            f'and everyone uses all five readings to match jobs to tasks. Students choose between designing a studio day and making a career card.</p>'
            f'</div><div>'
            f'<h2>What’s inside</h2><table class="t"><tr><th>Part</th><th>Pages</th><th>Use</th></tr>{trs}</table>'
            f'<h2>Standards</h2><p>Supports the National Core Arts Standards for Music: Responding (MU:Re7.2) and Connecting (MU:Cn11.0), and the Common Core '
            f'reading standards for informational text in grades 6–8, citing textual evidence (RI.6.1, RI.7.1, RI.8.1). Claims are modest: this is a one-period sub resource, not a full unit.</p>'
            f'<h2>About the facts</h2><p>The readings describe how songs and sound for film, games and live events are generally made. Jobs and titles vary from studio to studio, '
            f'and the readings say so where it matters. No real songs, artists or recordings are named, and no statistics are used. '
            f'Every question’s answer is found in its reading, and the answer keys are computed from the same data.</p>'
            f'<h2>Good to know</h2><ul><li>Prints well in black and white.</li>'
            f'<li>Secular and inclusive: the content is about listening, teamwork and sound careers, with no required beliefs or experiences.</li>'
            f'<li>The hands-up mixing bonus uses only voices and a raised hand, and a student may take part by watching.</li></ul>'
            f'<p class="small">All text, questions, worksheets and layouts are original.</p>'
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
            f'<li>Cover illustration: original art made for {BRAND}.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<p class="small">{DISCLOSURE}</p>'
            f'<div style="flex:1"></div>{foot(f"Page {n}")}</section>')


# ---------------------------------------------------------------- cover
def hero_svg(w_css, h_css=None):
    h_css = h_css or w_css
    # 24 units of padding on every side of the 1400-unit art, so nothing can touch the edge of the svg
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-24 -24 1448 1448" width="{w_css}" height="{h_css}" style="display:block">'
            f'<image href="../art/hero.png" x="0" y="0" width="1400" height="1400"/></svg>')


def cover_page():
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div style="width:4.6in">{hero_svg("100%")}</div>'
            f'<div class="ctitle"><div class="a">NO-TECH MUSIC SUB PLAN</div><div class="b">HOW A SONG</div><div class="b">GETS MADE</div>'
            f'<div class="c">Reading and worksheets on music production and audio careers</div></div>'
            f'<div class="cband">Grades 6–8 <em>·</em> {len(READINGS)} readings <em>·</em> {len(READINGS)} worksheets <em>·</em> {TOTAL} pages</div></section>')


def render_page(key, watermark=False):
    n = IX[key]
    m = re.match(r"r(\d)$", key)
    if m:
        return reading_page(READINGS[int(m.group(1)) - 1], n, watermark)
    return {
        "cover": cover_page, "teacher": lambda: teacher_page(n), "plan": lambda: plan_page(n, watermark),
        "notes": lambda: notes_page(n, watermark), "chart": lambda: chart_page(n, watermark),
        "w1": lambda: w1_page(n, watermark), "w2": lambda: w2_page(n, watermark), "w3": lambda: w3_page(n, watermark),
        "w4": lambda: w4_page(n, watermark), "w5": lambda: w5_page(n, watermark), "exit": lambda: exit_page(n, watermark),
        "keyA": lambda: key_a(n, watermark), "keyB": lambda: key_b(n, watermark), "report": lambda: report_page(n, watermark),
        "terms": lambda: terms_page(n),
    }[key]()


PREVIEW_PICKS = ["plan", "r3", "w2", "keyB"]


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


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'html,body{{margin:0;background:#fff;font-family:"Source Sans 3",sans-serif}}{SQ_CSS}</style></head><body>{body}</body></html>')


def swm_over(size=230):
    return f'<div class="swm" style="font-size:{size}px">PREVIEW</div>'


def shot(src, w):
    return f'<div class="shot" style="width:{w}px"><img src="{src}"></div>'


def pill_row(items):
    return '<div style="display:flex;gap:18px">' + "".join(f'<div class="pill">{t}</div>' for t in items) + "</div>"


def cover_square(mock):
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div style="position:absolute;left:220px;top:46px;width:560px;height:560px">{hero_svg("560", "560")}</div>'
        f'<div class="shot" style="position:absolute;left:50px;top:340px;width:172px;transform:rotate(-5deg);box-shadow:5px 5px 0 #000"><img src="{mock}"></div>'
        f'<div class="rib" style="left:748px;top:300px;font-size:40px;transform:rotate(4deg)">No tech</div>'
        f'<div class="rib" style="left:748px;top:376px;font-size:27px;transform:rotate(4deg);background:{ACCENT};color:#000">Answer keys</div>'
        f'<div class="panel" style="top:612px;height:298px">'
        f'<div class="hd" style="font-size:38px;letter-spacing:.03em">No-Tech Music Sub Plan</div>'
        f'<div class="hd" style="font-size:120px;line-height:.9">How a Song</div><div class="hd" style="font-size:120px;line-height:.9">Gets Made</div>'
        f'<div class="sub" style="font-size:24px;margin-top:4px;color:#000">Reading and worksheets on production and audio careers</div></div>'
        f'<div class="band">Grades 6–8 <em>·</em> {len(READINGS)} readings <em>·</em> {len(READINGS)} worksheets <em>·</em> {TOTAL} pages</div></div>')


def trio(imgs, caps, w=290):
    return "".join(
        f'<div style="width:{w}px;display:flex;flex-direction:column;align-items:center">{shot(imgs[i], w)}'
        f'<div class="lbl" style="font-size:22px;margin-top:20px">{caps[i][0]}</div>'
        f'<div style="font-family:Oswald;font-weight:300;font-size:20px;line-height:1.25;text-align:center;margin-top:8px;width:{w - 20}px">{caps[i][1]}</div></div>'
        for i in range(len(imgs)))


def preview_square_1(img):
    caps = [(PAGE_NAMES["plan"], f"Timed steps for {MIN_SHORT}–{MIN_FULL} minutes, with words to say"),
            (PAGE_NAMES["chart"], f"All {NUMW[len(STAGES)]} stages from idea to release"),
            (PAGE_NAMES["r3"], "A short reading with 5 questions")]
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:74px;margin-top:26px">Any sub can teach it</div>'
        f'<div class="sub" style="font-size:27px;margin-top:10px">No music background, no tech, no instruments needed</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;padding-bottom:70px">'
        f'<div style="display:flex;gap:22px;align-items:flex-start">{trio(img, caps)}</div>{pill_row(["Plan", "Readings", "Worksheets"])}</div>'
        f'{swm_over(230)}<div class="band">Reading <em>·</em> writing <em>·</em> talking <em>·</em> exit ticket</div></div>')


def preview_square_2(a, b):
    pair = "".join(f'<div style="width:380px">{shot(src, 380)}<div class="lbl">{lab}<span>{sub}</span></div></div>'
                   for src, lab, sub in ((a, PAGE_NAMES["w2"], f"Match {NUMW[len(JOBS)]} jobs to their tasks"),
                                         (b, PAGE_NAMES["keyB"], "Answers for all five worksheets")))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:26px">Match it, then check it</div>'
        f'<div class="sub" style="font-size:27px;margin-top:8px">Every answer is in the readings, and the keys are included</div>'
        f'<div style="flex:1;display:flex;align-items:center;padding-bottom:70px"><div style="display:flex;gap:44px;align-items:flex-start">{pair}</div></div>'
        f'{swm_over(230)}<div class="band">Producer <em>·</em> engineer <em>·</em> sound designer <em>·</em> foley</div></div>')


def preview_square_3(imgs):
    cells = "".join(f'<div style="width:196px">{shot(src, 196).replace("8px 8px 0 #000", "5px 5px 0 #000")}'
                    f'<div class="lbl" style="font-size:17px;margin-top:9px">{lab}</div></div>' for src, lab in imgs)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:26px">Everything inside</div>'
        f'<div class="sub" style="font-size:27px;margin-top:8px">{TOTAL} printable pages with teacher notes</div>'
        f'<div style="flex:1;display:flex;align-items:center;padding-bottom:70px"><div class="tg">{cells}</div></div>'
        f'{swm_over(230)}<div class="band">{TOTAL} pages <em>·</em> US Letter PDF <em>·</em> prints in black &amp; white</div></div>')


SHOTS1 = ["plan", "chart", "r3"]
SHOTS2 = ["w2", "keyB"]
SHOTS3 = ["r1", "w1", "w3", "w4", "w5", "exit", "keyA", "report"]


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
        "grades": ["6th-grade", "7th-grade", "8th-grade"],
        "subjects": ["Music", "Music Composition"],
        "tags": ["Worksheets", "Printables", "Activities", "Lessons", "Career and Technical Education"],
        "formats": ["PDF"],
        "pages": pages,
        "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


DESC = f"""Need a sub plan that any substitute can run, even with no music background? This no-tech, no-instrument plan takes grades 6–8 through how a song gets made, from the first idea to release, and introduces the jobs behind the music. Students read, answer questions, map, match and design on paper. No screens, no devices, no audio to play.

WHAT'S INCLUDED ({TOTAL} pages, PDF, US Letter)
• Teacher notes with set-up, timing and standards (1 page)
• Sub-friendly lesson plan for a {MIN_SHORT}–{MIN_FULL} minute class, with timed steps and words to say (1 page)
• Sub notes page for you to fill in, with reading rows and early-finisher ideas (1 page)
• Song journey chart: {NUMW[len(STAGES)]} stages from idea to release (1 page)
• {len(READINGS)} short readings with 5 questions each: the journey of a song, writers and planners, inside the recording studio, blending and polishing (mixing and mastering), and sound beyond songs (5 pages)
• {len(READINGS)} worksheets: map the journey, match {NUMW[len(JOBS)]} jobs to tasks, design a studio day, career card, and vocabulary (5 pages)
• Exit ticket, two per page (1 page)
• Answer keys for the readings and the worksheets (2 pages)
• Sub report form (1 page)
• Terms of use and thank you (1 page)

JOBS COVERED
Songwriter, arranger, producer, session musician, recording engineer, mixing engineer, mastering engineer, sound designer, foley artist and live sound engineer.

HOW IT WORKS
Everyone reads the song journey together. Then each row of desks becomes the expert on one career reading, and the whole class matches jobs to tasks. Students finish with a studio-day plan or a career card, and an exit ticket checks what they learned.

WHY IT WORKS FOR SUBS
• No technology, no instruments and no music reading needed
• One class period of {MIN_SHORT}–{MIN_FULL} minutes, with a {MIN_SHORT}-minute option
• Every question can be answered from its reading, and answer keys are included
• Not tied to a season, so it works any time of year
• Inclusive and secular: about listening, teamwork and sound careers
• Prints well in black and white
• All text, questions and worksheets are original. No real songs or artists are named

From the Hudson Beat store, where each music sub plan stands on its own. Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this. Follow the Hudson Beat store for new music resources every week.

{DISCLOSURE}"""


def upload_md():
    parts = "\n".join(f"- {a}: {'page' if f == l else 'pages'} {prange(f, l)}" for a, f, l, _ in PARTS)
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 097)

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

- Subjects: Music, Music Composition
- Tags: Worksheets, Printables, Activities, Lessons, Career and Technical Education

## 5. Resource type

- Sub Plans
- Worksheets
- Lesson

(`tools/tpt.js` does not set resource type; pick these by hand if TpT asks.)

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Re7.2 (responding) and MU:Cn11.0 (connecting); Common Core ELA reading informational text RI.6.1, RI.7.1, RI.8.1 (cite textual evidence). Grades 6–8.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 pages, watermarked "PREVIEW"): the lesson plan, Reading 3 (inside the recording studio), Worksheet 2 (match job to task) and the worksheets answer key.

## 9. Contents

{parts}

## 10. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Run `node tools/tpt.js publish tpt/097-no-tech-sub-plan-how-a-song-gets-made --dry-run` first to confirm the tags and tax code.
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
    res = 50 if LOW_RES else 110
    for key in set(SHOTS1 + SHOTS2 + SHOTS3):
        pdf_png(PDF, IX[key], key, res if key not in SHOTS3 else (40 if LOW_RES else 80))
    pdf_png(PDF, IX["w2"], "mock", 60 if LOW_RES else 100)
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


def verify_data():
    errs = []
    # 1. stages and the numbers printed in the text
    if len(STAGES) != 7 or [s[0] for s in STAGES] != ["Idea", "Writing", "Arranging", "Recording", "Mixing", "Mastering", "Release"]:
        errs.append("stage list changed")
    r1 = norm(reading_text(READINGS[0])).lower()
    if f"{NUMW[len(STAGES)]} stages" not in r1:
        errs.append(f"Reading 1 does not say '{NUMW[len(STAGES)]} stages'")
    if sorted(CLUE_ORDER) != list(range(len(STAGES))) or sorted(BANK_ORDER) != list(range(len(STAGES))):
        errs.append("worksheet 1 orders are not permutations of the stages")
    if CLUE_ORDER == sorted(CLUE_ORDER):
        errs.append("worksheet 1 clues are not scrambled")
    # 2. readings vs their questions (evidence phrase in the reading; correct choice shares a content word with it)
    for r in READINGS:
        txt = norm(reading_text(r)).lower()
        wc = len(txt.split())
        if not 150 <= wc <= 330:
            errs.append(f"Reading {r['n']} has {wc} words (want 150-330)")
        for i, q in enumerate(r["qs"]):
            tag = f"Reading {r['n']} Q{i + 1}"
            if q["t"] == "mc":
                if len(q["c"]) != 4 or not 0 <= q["a"] < 4 or len(set(q["c"])) != 4:
                    errs.append(f"{tag}: needs 4 different choices and a valid answer")
                    continue
                if "after" in q:
                    names = [s[0] for s in STAGES]
                    if q["c"][q["a"]] != names[names.index(q["after"]) + 1]:
                        errs.append(f"{tag}: answer is not the stage after {q['after']}")
                else:
                    ev = q["ev"].lower()
                    if ev not in txt:
                        errs.append(f"{tag}: evidence '{q['ev']}' not in the reading")
                    if not words(q["c"][q["a"]]) & words(ev):
                        errs.append(f"{tag}: correct choice shares no content word with its evidence")
                    for k, c in enumerate(q["c"]):
                        if k != q["a"] and words(c) and words(c) <= words(ev) and len(words(c)) >= 2:
                            errs.append(f"{tag}: wrong choice {letter(k)} is fully supported by the evidence")
            else:
                if q.get("ev") and q["ev"].lower() not in txt:
                    errs.append(f"{tag}: evidence '{q['ev']}' not in the reading")
                if not q.get("sample"):
                    errs.append(f"{tag}: no sample answer")
        if sum(1 for q in r["qs"] if q["t"] == "mc") != 3 or len(r["qs"]) != 5:
            errs.append(f"Reading {r['n']}: expected 3 multiple choice and 2 short answer")
        for j in r["jobs"]:
            if j.lower() not in txt:
                errs.append(f"Reading {r['n']} lists job '{j}' but never names it")
    all_text = " ".join(norm(reading_text(r)).lower() for r in READINGS)
    # 3. jobs, tasks, permutation
    if sorted(TASK_PERM) != list(range(len(JOBS))) or TASK_PERM == list(range(len(JOBS))):
        errs.append("worksheet 2 task order is not a scrambled permutation")
    if len({j[1] for j in JOBS}) != len(JOBS):
        errs.append("worksheet 2 has a repeated task")
    for job, task, ev, rn in JOBS:
        rt = norm(reading_text(READINGS[rn - 1])).lower()
        if ev.lower() not in rt:
            errs.append(f"job '{job}': evidence '{ev}' not in Reading {rn}")
        if job not in READINGS[rn - 1]["jobs"]:
            errs.append(f"job '{job}' is not listed on Reading {rn}")
    for r in READINGS[1:]:
        for j in r["jobs"]:
            if j not in [x[0] for x in JOBS]:
                errs.append(f"reading job '{j}' missing from worksheet 2")
    if sorted(W2_ANSWERS) != list("ABCDEFGHIJ")[:len(JOBS)]:
        errs.append("worksheet 2 answer letters are not each used once")
    for i, (job, task, _, _) in enumerate(JOBS):
        if JOBS[TASK_PERM[task_slot(i)]][1] != task:
            errs.append(f"worksheet 2 answer for {job} does not point at its task")
    # 4. vocabulary
    if sorted(VOCAB_ORDER) != list(range(len(VOCAB))):
        errs.append("vocabulary bank order is not a permutation")
    for term, s in VOCAB:
        if s.count("____") != 1:
            errs.append(f"vocab '{term}': sentence needs exactly one blank")
        if term.lower() in s.lower().replace("____", ""):
            errs.append(f"vocab '{term}': the sentence gives the word away")
        if term.lower() not in all_text:
            errs.append(f"vocab '{term}' does not appear in the readings")
    if len({t for t, _ in VOCAB}) != len(VOCAB):
        errs.append("vocab: repeated word")
    # 5. studio day tasks
    if len(STUDIO) != 6:
        errs.append("studio day needs 6 tasks (6 time slots)")
    for t, job, ev in STUDIO:
        if job not in [j[0] for j in JOBS]:
            errs.append(f"studio task '{t}': unknown job {job}")
        if ev.lower() not in all_text:
            errs.append(f"studio task '{t}': evidence '{ev}' not in the readings")
    # 6. lesson plan timing and page references
    if MIN_FULL != 50 or MIN_SHORT != 45:
        errs.append(f"lesson steps add to {MIN_SHORT}/{MIN_FULL} minutes, not 45/50")
    if len(PLAN) != len(set(PLAN)) or PLAN[0] != "cover" or PLAN[-1] != "terms":
        errs.append("plan order")
    covered = set()
    for _, a, b, _ in PARTS:
        covered |= set(PLAN[IX[a] - 1:IX[b]])
    if covered | {"cover"} != set(PLAN):
        errs.append(f"teacher table misses pages: {sorted(set(PLAN) - covered - {'cover'})}")
    # 7. drawn counts equal the data and the numbers in the text
    h = {k: render_page(k) for k in PLAN}
    if count(h["chart"], 'class="stg"') != len(STAGES):
        errs.append("chart does not draw one box per stage")
    if f"{NUMW[len(STAGES)]} stages" not in h["chart"]:
        errs.append("chart text does not state the stage count")
    if count(h["w1"], 'class="stop"') != len(STAGES) or count(h["w1"], 'class="clue"') != len(STAGES) or count(h["w1"], 'class="bw"') != len(STAGES):
        errs.append("worksheet 1: stops, clues and word bank must each number the stages")
    if count(h["w2"], 'class="mj"') != len(JOBS) or count(h["w2"], 'class="mt"') != len(JOBS) or f"{NUMW[len(JOBS)].title()} jobs" not in h["w2"]:
        errs.append("worksheet 2: jobs/tasks drawn do not equal the count in the text")
    if count(h["w3"], 'class="blk"') != len(STUDIO) or count(h["w3"], 'class="mj" style=') != len(STUDIO) or NUMW[len(STUDIO)] not in h["w3"]:
        errs.append("worksheet 3: time slots or bank items do not equal the task count")
    if count(h["w4"], 'class="st"') != 5 or "5 stars" not in h["w4"]:
        errs.append("worksheet 4: 5 stars must be drawn")
    if count(h["w5"], 'class="blank"') != len(VOCAB) or count(h["w5"], 'class="bank"') != 1 or count(h["w5"], 'class="bw"') != len(VOCAB):
        errs.append("worksheet 5: blanks and bank words must equal the vocabulary count")
    if count(h["exit"], 'class="ticket"') != 2 or "2 per page" not in h["exit"]:
        errs.append("exit ticket page must draw 2 tickets")
    for r in READINGS:
        k = f"r{r['n']}"
        if count(h[k], 'class="q"') != len(r["qs"]) or count(h[k], 'class="opts"') != 3 or count(h[k], "<i>") != len(r["jobs"]):
            errs.append(f"Reading {r['n']}: drawn questions/options/job chips do not match the data")
        if f"{len(r['qs'])} questions" not in h[k]:
            errs.append(f"Reading {r['n']}: header count")
    for k in ("keyA",):
        if count(h[k], '<table class="k">') != len(READINGS):
            errs.append("key A needs one table per reading")
    if h["keyB"].count('<td class="q2">') != len(STAGES) + len(CLUE_ORDER) + len(JOBS) + len(VOCAB):
        errs.append("key B row count does not match the worksheets")
    for k, t in h.items():
        low = t.lower()
        for bad in BANNED:
            if re.search(rf"\b{bad}\b", re.sub(r"<[^>]+>", " ", low)):
                errs.append(f"page {k} mentions '{bad}'")
    if MIN_FULL - MIN_SHORT != 5:
        errs.append("optional step must be 5 minutes")
    return errs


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


def verify_layout():
    js = write("layout.js", LAYOUT_JS)
    files = [os.path.join(BUILD, x) for x in ("resource.html", "preview.html", "cover.html", "p1.html", "p2.html", "p3.html")]
    if not all(os.path.exists(x) for x in files):
        return ["build html missing: run gen.py first"]
    r = subprocess.run(["node", js, *files], capture_output=True, text=True, env=node_env())
    if r.returncode != 0:
        return [f"layout script failed: {r.stderr[-300:]}"]
    return json.loads(r.stdout.strip().splitlines()[-1])


def verify_images():
    errs = []
    from PIL import Image
    h = Image.open(HERO).convert("RGBA")
    a = h.getchannel("A").point(lambda v: 255 if v > 24 else 0)
    bb = a.getbbox()
    if bb is None or bb[0] < 24 or bb[1] < 24 or h.width - bb[2] < 24 or h.height - bb[3] < 24:
        errs.append(f"hero.png ink is within 24 units of its image edge: {bb}")
    blues = sorted(((p[0], p[1], p[2]) for p in h.resize((350, 350)).getdata() if p[3] > 250 and p[2] > p[0] + 60), key=lambda c: c[0])
    if blues:
        med = blues[len(blues) // 2]
        acc = tuple(int(ACCENT[i:i + 2], 16) for i in (1, 3, 5))
        if max(abs(med[i] - acc[i]) for i in range(3)) > 14:
            errs.append(f"ACCENT {ACCENT} does not match the hero's blue {med}")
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
    return errs


def key_text_errors(flat):
    """The answers printed in the PDF's key pages equal the checked data."""
    errs = []
    ka = flat[IX["keyA"] - 1]
    for r in READINGS:
        m = re.search(rf"Reading {r['n']}: .*?(?=Reading {r['n'] + 1}: |SA = short|$)", ka, re.I)
        seg = m.group(0) if m else ""
        for i, q in enumerate(r["qs"]):
            want = f"Q{i + 1} {letter(q['a']) if q['t'] == 'mc' else 'SA'} "
            if want not in seg:
                errs.append(f"Key A: Reading {r['n']} '{want.strip()}' not found")
            if q["t"] == "mc" and norm(q["c"][q["a"]]) not in seg:
                errs.append(f"Key A: Reading {r['n']} Q{i + 1} answer text not found")
    kb = flat[IX["keyB"] - 1]
    for c in range(len(CLUE_ORDER)):
        if f"Clue {c + 1} {CLUE_ORDER[c] + 1} {STAGES[CLUE_ORDER[c]][0]}" not in kb:
            errs.append(f"Key B: clue {c + 1} not found")
    for k, s in enumerate(STAGES):
        if f"{k + 1} {s[0]}" not in kb:
            errs.append(f"Key B: stop {k + 1} not found")
    for i, j in enumerate(JOBS):
        if f"{i + 1} {W2_ANSWERS[i]} {j[0]}" not in kb:
            errs.append(f"Key B: worksheet 2 row {i + 1} not found")
    for i, (term, _) in enumerate(VOCAB):
        if f"{i + 1} {term}" not in kb:
            errs.append(f"Key B: vocabulary {i + 1} not found")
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
    rd = PdfReader(PDF)
    txt = [subprocess.run(["pdftotext", "-f", str(i + 1), "-l", str(i + 1), PDF, "-"], capture_output=True, text=True,
                          check=True).stdout for i in range(len(rd.pages))]
    flat = [norm(t) for t in txt]
    for i, t in enumerate(flat):
        if i > 0 and "Brian Lotze · Hudson Beat" not in t:
            errs.append(f"page {i + 1}: footer missing")
        if i > 0 and not re.search(rf"Page {i + 1}\s*$", t.strip()):
            errs.append(f"page {i + 1}: page number in the footer is wrong")
    errs += key_text_errors(flat)
    # readings: every evidence phrase is on the printed page, and every question number's text is there
    for r in READINGS:
        t = flat[IX[f"r{r['n']}"] - 1].lower()
        for i, q in enumerate(r["qs"]):
            if q.get("ev") and q["ev"].lower() not in t:
                errs.append(f"Reading {r['n']} page: evidence '{q['ev']}' not in the printed text")
            if norm(q["q"]).lower() not in t:
                errs.append(f"Reading {r['n']} page: question {i + 1} text missing")
        if f"Answer key on page {IX['keyA']}" not in flat[IX[f"r{r['n']}"] - 1]:
            errs.append(f"Reading {r['n']}: 'Answer key on page {IX['keyA']}' missing")
    for k in ("w1", "w2", "w3", "w4", "w5"):
        if f"Answer key on page {IX['keyB']}" not in flat[IX[k] - 1]:
            errs.append(f"{k}: 'Answer key on page {IX['keyB']}' missing")
    # lesson plan points at the right pages
    planp = flat[IX["plan"] - 1]
    for k in ("r1", "w1", "chart", "r2", "r3", "r4", "r5", "w2", "w3", "w4", "exit", "report"):
        if f"page {IX[k]}" not in planp and f"({pg(k)})" not in planp:
            errs.append(f"lesson plan does not point to {k} (page {IX[k]})")
    if f"pages {IX['keyA']} and {IX['keyB']}" not in planp:
        errs.append("lesson plan does not name the answer key pages")
    if f"{MIN_SHORT} to {MIN_FULL} minutes" not in planp:
        errs.append("lesson plan time range missing")
    mins = [int(x) for x in re.findall(r"(\d+) min\b", planp)]
    if sum(mins[1:]) != MIN_FULL:
        errs.append(f"lesson plan page minutes add to {sum(mins[1:])}, not {MIN_FULL}")
    if "seven stages" not in flat[IX["chart"] - 1]:
        errs.append("chart page does not say seven stages")
    alltext = " ".join(flat).lower()
    for bad in BANNED:
        if re.search(rf"\b{bad}\b", alltext):
            errs.append(f"resource text mentions '{bad}'")
    if "%" in alltext or re.search(r"\b(million|billion)\b", alltext):
        errs.append("resource text contains a statistic-like claim (% / million / billion)")
    for m in re.finditer(r"\b[Pp]ages? (\d+)(?:–(\d+))?(?: and (\d+))?", " ".join(flat[1:])):
        for g in m.groups():
            if g and not 1 <= int(g) <= TOTAL:
                errs.append(f"cross-reference to page {g} does not exist")
    for m in re.finditer(r"\(pages? (\d+)(?:–(\d+))?", " ".join(flat)):
        pass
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
    if not m2 or DISCLOSURE not in m2.group(1):
        errs.append("UPLOAD.md: description block missing the disclosure line")
    elif any(re.search(rf"\b{b}\b", m2.group(1).lower()) for b in BANNED):
        errs.append("UPLOAD.md: description uses a banned word")
    else:
        d = m2.group(1)
        if f"({TOTAL} pages" not in d:
            errs.append("UPLOAD.md: description page count wrong")
        for need in ("leave a rating", "Follow the Hudson Beat store"):
            if need not in d:
                errs.append(f"UPLOAD.md: closing line '{need}' missing")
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
    nq = sum(len(r["qs"]) for r in READINGS)
    print(f"CHECK OK: {nq} questions across {len(READINGS)} readings each tied to an evidence phrase found in its reading (data and printed PDF text); "
          f"answer keys read back from the PDF for {nq} questions, {len(CLUE_ORDER)} clues, {len(STAGES)} stops, {len(JOBS)} job matches and {len(VOCAB)} vocabulary words; "
          f"drawn counts equal the data ({len(STAGES)} stages, {len(JOBS)} jobs and tasks, {len(STUDIO)} studio slots, {len(VOCAB)} blanks, 5 stars, 2 tickets); "
          f"lesson steps add to {MIN_SHORT}/{MIN_FULL} min; {TOTAL} Letter pages, footers, page references and answer-key page numbers ok; "
          f"only Oswald/Source Sans 3, all embedded; preview {len(PREVIEW_PICKS)} watermarked pages; images 2000x2000, hero edge and hue ok; layout ok; tpt.json and UPLOAD.md ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
