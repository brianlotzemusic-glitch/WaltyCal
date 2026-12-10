#!/usr/bin/env python3
"""Elements of Music Posters and Anchor Charts (TpT 121): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json, QA.md) into this folder
    python3 gen.py --check   re-read the rendered pages and verify every drawing (notation, beats, bars, blocks, bars of volume, tempo scale),
                             the quiz key, counts, cross-references and the layout

--check does not trust the generator's own coordinates. It loads the rendered HTML in Chromium, reads the SVG back (staff lines, note heads,
stems, ledger lines, barlines, circles, blocks, bars) and recomputes staff positions, bar sums, stem sides, the quiz key and the tempo scale
from separately typed tables (EXPECT_*). Typographic and drawn in code: no pictures of real objects, no art files. Fonts: OFL files in ../fonts.
"""
import json
import os
import random
import re
import subprocess
import sys
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "elements-of-music-posters"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")
QA_MD = os.path.join(HERE, "QA.md")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#5E8F12"       # leaf green-lime (112 yellow, 113 teal, 115 amber, 116 coral, 117 violet, 119 green #5DB36B, 120 raspberry)
TINT = "#E6F0CC"
LIGHT = "#C4E07A"
TITLE = "Elements of Music Posters"
LISTING_TITLE = "Elements of Music Posters & Anchor Charts | Beat, Rhythm, Melody, Quiz Gr 2-6"
PRICE = "4.50"
TAGS = ["Posters", "Word Walls", "Bulletin Board Ideas", "Printables", "Handouts", "Assessment"]
SUBJECTS = ["Music", "Instrumental Music", "Vocal Music"]
GRADES = ["3rd-grade", "4th-grade", "5th-grade", "6th-grade"]

# ------------------------------------------------------------------ data (the single source of truth)
EL = [
    dict(key="beat", name="Beat", pron="", short="steady pulse", clue="the steady pulse you can tap your foot to",
         define="The beat is the steady pulse in music, like a heartbeat or a ticking clock. You can march, tap or nod along with it.",
         one="The beat is the steady pulse you feel in a song.",
         listen="March in place to a song. Count 1 2 3 4 over and over, and step a little harder on 1. Does the beat ever speed up or slow down?",
         words=[("Pulse", "the regular tick of the beat"), ("Steady", "the same speed all the way through"), ("Accent", "a beat that sounds stronger"), ("Measure", "one group of beats, also called a bar")],
         cap="Eight beats, evenly spaced. The strong beat, 1, is filled in."),
    dict(key="rhythm", name="Rhythm", pron="", short="long and short", clue="the pattern of long and short sounds that goes with the beat",
         define="Rhythm is the pattern of long and short sounds, and silences, that moves over the beat. Some notes last one beat, some two, some only half a beat.",
         one="Rhythm is the pattern of long and short sounds that goes with the beat.",
         listen="Pat a steady beat on your knees. Then clap the rhythm of your name on top of it. The beat stays the same while the rhythm changes.",
         words=[("Note", "a symbol for a sound and how long it lasts"), ("Rest", "a symbol for a silence"), ("Bar line", "a line that separates measures"), ("Time signature", "numbers that tell how many beats are in a measure")],
         cap="Every bar adds up to 4 beats (4/4 time). Say the syllables as you clap."),
    dict(key="melody", name="Melody", pron="", short="the tune", clue="the tune: single notes in a row that go up and down",
         define="A melody is the tune of a song: a line of notes that go up, go down or stay the same. It is the part you hum and sing.",
         one="A melody is the tune: single notes, one after another, that go up and down.",
         listen="Hum the tune of a song you know. Raise your hand when the melody goes up and lower it when it goes down.",
         words=[("Pitch", "how high or low a sound is"), ("Step", "moving to the next note up or down"), ("Leap", "skipping over one or more notes"), ("Staff", "the five lines and four spaces that notes sit on")],
         cap="A melody on the treble staff: the notes climb up, then come back down."),
    dict(key="harmony", name="Harmony", pron="", short="notes together", clue="notes that sound at the same time, usually under the tune",
         define="Harmony is what you hear when two or more different notes sound at the same time. A chord is a group of notes played together to support the melody.",
         one="Harmony is different notes sounding together, usually under a melody.",
         listen="Hum one steady note while a friend hums a tune on top. Listen to how the two sounds blend. What changes when notes sound together?",
         words=[("Chord", "three or more notes sounding together"), ("Triad", "a three-note chord"), ("Root", "the note a chord is named for"), ("Accompaniment", "music that supports the melody")],
         cap="Three triads. Each has three notes stacked and played at the same time."),
    dict(key="form", name="Form", pron="", short="the plan", clue="the plan of a piece: the order of its sections",
         define="Form is the plan of a piece of music: how its sections are put in order. We name sections with letters. The same letter means the same music came back. A new letter means new music.",
         one="Form is the order of the sections in a song, written with letters like A and B.",
         listen="Listen to a short song. Show one finger when you hear the A music and two fingers when you hear something different. Does the A come back?",
         words=[("Section", "one part of a piece"), ("Repeat", "playing a section again"), ("Contrast", "music that sounds different from before"), ("Phrase", "a musical sentence")],
         cap="Same letter, same music. A new letter, something different."),
    dict(key="timbre", name="Timbre", pron="TAM-ber", short="tone color", clue="the color or quality of a sound",
         define="Timbre is the color or quality of a sound. It is why a flute and a trumpet sound different even when they play the same note.",
         one="Timbre is the special sound that tells one voice or instrument from another.",
         listen="Close your eyes and listen to three different sounds. Describe each timbre with a word such as bright, warm, buzzy or smooth.",
         words=[("Tone color", "another name for timbre"), ("Family", "a group of instruments that make sound in a similar way"), ("Bright", "a sharp, shiny sound"), ("Mellow", "a soft, smooth sound")],
         cap="Five sound families, in words only. Tell them apart by how they sound."),
    dict(key="dynamics", name="Dynamics", pron="", short="loud and soft", clue="how loud or soft the music is",
         define="Dynamics tell how loud or soft the music is. Composers write them with Italian words and letters such as p and f.",
         one="Dynamics are how loud or soft the music is.",
         listen="Say your name very softly, then at a medium volume, then loudly. Match pp, mf and ff. Keep every voice a music voice, never a shout.",
         words=[("Piano (p)", "soft"), ("Forte (f)", "loud"), ("Mezzo", "medium"), ("Crescendo", "gradually louder (decrescendo: gradually softer)")],
         cap="From very soft to very loud: the bars grow with the volume."),
    dict(key="tempo", name="Tempo", pron="TEM-poh", short="fast and slow", clue="how fast or slow the beat is",
         define="Tempo is how fast or slow the beat is. A fast tempo has beats that come quickly, and a slow tempo has beats that come slowly. Tempo is often written as an Italian word.",
         one="Tempo is the speed of the beat, from slow to fast.",
         listen="Walk to a steady beat at a slow tempo, then a medium tempo, then a fast tempo. How does each tempo make the music feel?",
         words=[("Tempo", "the speed of the beat"), ("BPM", "beats per minute"), ("Accelerando", "gradually faster"), ("Ritardando", "gradually slower")],
         cap="Tempo words from slow to fast. The BPM numbers are about; books and teachers vary."),
]
EK = {e["key"]: e for e in EL}
NPOST = len(EL)
NQ = 10

# beat: 2 measures of 4 beats
BEATS_PER_BAR, N_BARS_BEAT = 4, 2
# rhythm: q quarter, h half, w whole, e eighth (always in beamed pairs), r quarter rest
NOTE_BEATS = {"w": 4.0, "h": 2.0, "q": 1.0, "e": 0.5, "r": 1.0}
NOTE_NAME = {"w": "whole note", "h": "half note", "q": "quarter note", "e": "eighth note", "r": "quarter rest"}
SYLL = {"w": "ta-a-a-a", "h": "ta-a", "q": "ta", "r": "shh"}
RHYTHM_BARS = [["q", "q", "h"], ["q", "e", "e", "q", "r"], ["w"]]
TIME_SIG = (4, 4)
# melody: (pitch, type); bars of 4 beats on a treble staff
MELODY_BARS = [[("C4", "q"), ("E4", "q"), ("G4", "q"), ("B4", "q")], [("D5", "q"), ("B4", "q"), ("G4", "h")]]
# harmony: triads as whole notes, bottom to top
CHORDS = [("C major", ["C4", "E4", "G4"]), ("F major", ["F4", "A4", "C5"]), ("G major", ["G4", "B4", "D5"])]
FORMS = ["AABA", "ABA"]
FAMILIES = [("Strings", "strings vibrate when bowed, plucked or strummed", "violin, cello, harp, guitar"),
            ("Woodwinds", "air is blown across an opening or over a reed", "flute, clarinet, oboe, bassoon"),
            ("Brass", "lips buzz into a metal mouthpiece", "trumpet, trombone, French horn, tuba"),
            ("Percussion", "hit, shaken or scraped", "drums, xylophone, triangle, cymbals"),
            ("Voice", "the vocal cords vibrate when we sing", "soprano, alto, tenor, bass")]
DYNAMICS = [("pp", "pianissimo", "very soft"), ("p", "piano", "soft"), ("mp", "mezzo piano", "medium soft"),
            ("mf", "mezzo forte", "medium loud"), ("f", "forte", "loud"), ("ff", "fortissimo", "very loud")]
DYN_GLYPH = {"pp": 0xE52B, "p": 0xE520, "mp": 0xE52C, "mf": 0xE52D, "f": 0xE522, "ff": 0xE52F}
TEMPOS = [("largo", "very slow", 40, 60), ("adagio", "slow", 66, 76), ("andante", "walking pace", 76, 108),
          ("moderato", "moderate speed", 108, 120), ("allegro", "fast", 120, 156), ("presto", "very fast", 168, 200)]
BPM_AX0, BPM_AX1 = 40, 200

LETTERS = "CDEFGAB"


def diatonic(p):
    return int(p[1:]) * 7 + LETTERS.index(p[0])


# ------------------------------------------------------------------ quiz (everything computed from the data)
LET = "ABCD"


def mc(n, text, opts, pred, fmt=None, why=""):
    good = [o for o in opts if pred(o)]
    assert len(good) == 1, (n, good)
    return dict(n=n, type="mc", text=text, opts=list(opts), answer=LET[opts.index(good[0])], fmt=fmt or (lambda o: o), why=why)


def build_quiz(seed):
    rng = random.Random(seed)

    def sh(x, avoid=None):
        for _ in range(60):
            y = list(x)
            rng.shuffle(y)
            if avoid is None or y != avoid:
                return y
        return y
    nm = lambda k: EK[k]["name"]
    qs = []
    allk = [e["key"] for e in EL]
    ELN = lambda target: sh([target] + rng.sample([k for k in allk if k != target], 3))
    t = "beat"
    qs.append(mc(1, f"Which element of music is {EK[t]['clue']}?", ELN(t), lambda k: k == t, nm, f"{EK[t]['name']}: {EK[t]['one']}"))
    total = NOTE_BEATS["h"] + 2 * NOTE_BEATS["q"]
    vals = sh([str(int(total) - 1), str(int(total)), str(int(total) + 1), str(int(total) + 2)])
    qs.append(mc(2, "In 4/4 time, a half note (2 beats) and two quarter notes (1 beat each) fill how many beats?", vals, lambda v: int(v) == total, lambda v: f"{v} beats", f"2 + 1 + 1 = {int(total)}"))
    t = "melody"
    qs.append(mc(3, f"Which element of music is {EK[t]['clue']}?", ELN(t), lambda k: k == t, nm, f"{EK[t]['name']}: {EK[t]['one']}"))
    c0 = CHORDS[0]
    letters = ", ".join(p[0] for p in c0[1][:-1]) + f" and {c0[1][-1][0]}"
    t = "harmony"
    qs.append(mc(4, f"A {c0[0]} chord plays the notes {letters} at the same time. Which element of music is that?", ELN(t), lambda k: k == t, nm, f"{EK[t]['name']}: notes sounding together"))
    aaba = FORMS[0]
    cnt = aaba.count("A")
    qs.append(mc(5, f"A song has the form {aaba}. How many of its sections are the A music?", sh([str(cnt - 2), str(cnt - 1), str(cnt), str(cnt + 1)]),
                 lambda v: int(v) == cnt, lambda v: v, f"{aaba} has {cnt} A sections"))
    fam_names = [f[0] for f in FAMILIES]
    others = ["Presto", "Forte", "Chorus", "Measure", "Largo"]
    qs.append(mc(6, "Which of these is a family of sounds (timbre)?", sh([rng.choice(fam_names)] + rng.sample(others, 3)), lambda v: v in fam_names, lambda v: v,
                 "the five sound families are " + ", ".join(fam_names)))
    dyn_pool = sh(["p", "mf", "ff", "mp"])
    order = [d[0] for d in DYNAMICS]
    qs.append(mc(7, "Which dynamic is the loudest?", dyn_pool, lambda v: order.index(v) == max(order.index(x) for x in dyn_pool), lambda v: v + " (" + [d[1] for d in DYNAMICS if d[0] == v][0] + ")",
                 "order from softest: " + ", ".join(order)))
    pool = ["adagio", "andante", "moderato", "allegro"]
    top_low = max(t_[2] for t_ in TEMPOS if t_[0] in pool)
    qs.append(mc(8, "Which tempo is the fastest?", sh(pool), lambda v: [t_[2] for t_ in TEMPOS if t_[0] == v][0] == top_low, lambda v: v.capitalize(),
                 "about " + ", ".join(f"{t_[0]} {t_[2]}-{t_[3]}" for t_ in TEMPOS if t_[0] in pool) + " BPM"))
    m = ["beat", "melody", "dynamics", "form"]
    opts_m = sh(m)
    qs.append(dict(n=9, type="match", text="Match each clue to its element of music. Write the letter.", items=sh(m), options=opts_m,
                   answer={k: LET[opts_m.index(k)] for k in m},
                   clues={"beat": "the steady pulse", "melody": "the tune", "dynamics": "how loud or soft", "form": "the order of sections"}))
    tor = ["largo", "allegro", "adagio", "presto"]
    exp = sorted(tor, key=lambda k: [t_[2] for t_ in TEMPOS if t_[0] == k][0])
    shown = sh(tor, avoid=exp)
    qs.append(dict(n=10, type="order", text="Write 1 to 4 to put these tempos in order from slowest (1) to fastest (4).", items=shown,
                   answer={k: exp.index(k) + 1 for k in tor}))
    return qs


def quiz_ok(qs):
    used = [q["answer"] for q in qs if q["type"] == "mc"]
    return len(set(used)) >= 4 and max(used.count(x) for x in set(used)) <= 3


for _seed in range(1, 400):
    QUIZ = build_quiz(_seed)
    if quiz_ok(QUIZ):
        break
QUIZ_POINTS = sum(len(q["items"]) if q["type"] == "match" else 1 for q in QUIZ)


def key_line(q):
    i = LET.index(q["answer"])
    return f'{q["answer"]}. {q["fmt"](q["opts"][i])}', q["why"]


# ------------------------------------------------------------------ pages and numbering
PLAN = (["cover", "teacher"] + [f"poster{i}" for i in range(1, NPOST + 1)] +
        ["glance", "cards", "log", "activity", "quiz1", "quiz2", "key", "thanks", "terms"])
PAGEOF = {k: i + 1 for i, k in enumerate(PLAN)}
TOTAL_PAGES = len(PLAN)
PAGE_NAMES = {"cover": "Cover", "teacher": "Teacher Notes", "glance": "Elements of Music at a Glance", "cards": "Student Reference Cards",
              "log": "Listening Log", "activity": "Listen and Feel Cards", "quiz1": "Quiz, Page 1 of 2", "quiz2": "Quiz, Page 2 of 2",
              "key": "Quiz Answer Key", "thanks": "Thank You and Please Rate", "terms": "Terms of Use"}
for _i, _e in enumerate(EL, 1):
    PAGE_NAMES[f"poster{_i}"] = f'Poster {_i}: {_e["name"]}'
SHOT_PAGES = {k: v for k, v in PAGEOF.items() if k != "cover"}
PREVIEW_ORDER = ["poster3", "glance", "cards", "key"]


def R(kind, cap=False):
    return f'<span data-ref="{kind}" data-n="{PAGEOF[kind]}">{"Page" if cap else "page"} {PAGEOF[kind]}</span>'


def RR(k1, k2, cap=False):
    return f'<span data-ref="{k1}" data-n="{PAGEOF[k1]}" data-ref2="{k2}" data-n2="{PAGEOF[k2]}">{"Pages" if cap else "pages"} {PAGEOF[k1]}–{PAGEOF[k2]}</span>'


# ------------------------------------------------------------------ css
def font_css():
    f = os.path.relpath(FONTS, BUILD)
    faces = [("Oswald", 300, "normal", "oswald-latin-300-normal"), ("Oswald", 500, "normal", "oswald-latin-500-normal"),
             ("Oswald", 700, "normal", "oswald-latin-700-normal"),
             ("Source Sans 3", 400, "normal", "source-sans-3-latin-400-normal"), ("Source Sans 3", 400, "italic", "source-sans-3-latin-400-italic"),
             ("Source Sans 3", 600, "normal", "source-sans-3-latin-600-normal"), ("Source Sans 3", 700, "normal", "source-sans-3-latin-700-normal"),
             ("Bravura", 400, "normal", "bravura")]
    return "".join(f"@font-face{{font-family:'{n}';font-weight:{w};font-style:{s};src:url('{f}/{file}.woff2') format('woff2');}}" for n, w, s, file in faces)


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
.tag { text-align: right; flex: 0 0 auto; margin-left: 12pt; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag.key .lv { background: ACCENT; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.name { display: flex; gap: 14pt; font-size: 12pt; margin: 9pt 0 7pt; align-items: flex-end; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.s { flex: 0 0 1.3in; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; margin-top: auto; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.fill { flex: 1; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13pt; margin: 9pt 0 3pt; letter-spacing: .02em; }
.doc p, .doc li { font-size: 10.6pt; line-height: 1.33; margin: 0 0 4pt; text-wrap: pretty; }
.doc ul, .doc ol { margin: 0 0 3pt; padding-left: 16pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 8pt; padding-bottom: 6pt; }
.doc .cols { display: flex; gap: 20pt; }
.page.tp p, .page.tp li { font-size: 12pt; line-height: 1.4; }
.page.tp h2 { font-size: 14pt; margin-top: 10pt; }
.doc .cols > div { flex: 1; min-width: 0; }
.small { font-size: 9.5pt !important; color: #333; }
/* element posters */
.poster { padding: 0.42in 0.6in 0.38in; }
.poster .pk { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; letter-spacing: .26em; font-size: 11.5pt; text-align: center; }
.poster .nm { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; line-height: 1.02; letter-spacing: .01em; white-space: nowrap; font-size: 92pt; text-align: center; margin-top: 4pt; }
.poster .nm span { font-family: 'Oswald'; font-weight: 300; font-size: 20pt; letter-spacing: .08em; text-transform: none; margin-left: 10pt; }
.poster .bar2 { border-top: 3pt solid #000; border-bottom: 3pt solid ACCENT; height: 8pt; margin-top: 4pt; }
.poster .sec { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .12em; font-size: 11.5pt; margin: 0 0 3pt; }
.poster .sec i { font-style: normal; color: ACCENT; }
.poster .def { border: 1.4pt solid #000; border-radius: 8pt; padding: 6pt 12pt 7pt; }
.poster .def p { margin: 0; font-size: 15pt; line-height: 1.25; font-weight: 600; }
.poster .one { background: #000; color: #fff; border-radius: 8pt; padding: 6pt 12pt 8pt; }
.poster .one .sec { color: #fff; }
.poster .one .sec i { color: LIGHT; }
.poster .one p { margin: 0; font-size: 17pt; line-height: 1.2; font-weight: 700; }
.poster .draw { border: 1.4pt solid #000; border-radius: 8pt; background: #fff; padding: 0; overflow: hidden; }
.poster .draw svg { display: block; width: 100%; height: auto; }
.poster .dcap { font-size: 10.5pt; margin: 3pt 0 0; text-align: center; color: #222; font-style: italic; }
.poster .listen { border: 1.4pt solid ACCENT; border-radius: 8pt; background: TINT; padding: 6pt 12pt 7pt; }
.poster .listen p { margin: 0; font-size: 13pt; line-height: 1.27; font-weight: 600; }
.poster .words { display: grid; grid-template-columns: repeat(4, 1fr); gap: 7pt; }
.poster .wd { border: 1.2pt solid #000; border-radius: 6pt; padding: 4pt 7pt 5pt; }
.poster .wd b { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .04em; font-size: 12pt; line-height: 1.1; color: #000; border-bottom: 2pt solid ACCENT; padding-bottom: 2pt; margin-bottom: 3pt; }
.poster .wd span { font-size: 10.5pt; line-height: 1.2; display: block; }
.fam { display: grid; gap: 4pt; padding: 7pt 9pt; height: 3.0in; grid-template-rows: repeat(5, 1fr); }
.fam .fr { display: flex; align-items: center; gap: 10pt; border: 1.2pt solid #000; border-radius: 6pt; padding: 0 9pt 0 0; overflow: hidden; }
.fam .fr b { flex: 0 0 1.55in; align-self: stretch; display: flex; align-items: center; justify-content: center; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .06em; font-size: 17pt; }
.fam .fr:nth-child(odd) b { background: ACCENT; }
.fam .fr p { margin: 0; font-size: 11.5pt; line-height: 1.2; }
.fam .fr p em { font-style: normal; font-weight: 700; }
/* glance */
.gl { display: grid; grid-template-columns: 1fr 1fr; gap: 8pt 10pt; flex: 1; margin-top: 8pt; margin-bottom: 8pt; grid-template-rows: repeat(4, 1fr); }
.gc { border: 1.4pt solid #000; border-radius: 8pt; padding: 5pt 9pt 5pt; display: flex; flex-direction: column; min-height: 0; overflow: hidden; }
.gc .gh { display: flex; align-items: center; gap: 7pt; }
.gc .gh i { flex: 0 0 18pt; height: 18pt; border-radius: 50%; background: ACCENT; color: #fff; font-style: normal; font-family: 'Oswald'; font-weight: 700; font-size: 11.5pt; display: flex; align-items: center; justify-content: center; padding-top: 1pt; }
.gc .gh b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 17pt; letter-spacing: .02em; }
.gc p { margin: 2pt 0 0; font-size: 10.6pt; line-height: 1.2; font-weight: 600; }
.gc .gd { flex: 1; display: flex; align-items: center; justify-content: center; min-height: 0; }
.gc .gd svg { width: 100%; height: auto; max-height: 100%; display: block; }
.gc .gd .minifam { display: flex; flex-wrap: wrap; gap: 3pt; justify-content: center; }
.gc .gd .minifam span { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 8.5pt; letter-spacing: .04em; background: #000; color: #fff; border-radius: 4pt; padding: 2pt 6pt 2pt; }
.gc .gd .minifam span:nth-child(odd) { background: ACCENT; }
.mini .lab:not(.tt) { display: none; }
/* cards */
.cg { display: grid; grid-template-columns: 1fr 1fr; gap: 0; flex: 1; margin: 6pt 0 8pt; grid-template-rows: repeat(4, 1fr); }
.cd { border: 1.2pt dashed #555; padding: 6pt 10pt 6pt; display: flex; flex-direction: column; justify-content: flex-start; min-height: 0; }
.cd .cn { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 19pt; letter-spacing: .03em; line-height: 1; border-bottom: 2.5pt solid ACCENT; padding-bottom: 3pt; }
.cd .cn small { font-family: 'Oswald'; font-weight: 300; font-size: 10pt; text-transform: none; margin-left: 6pt; letter-spacing: .04em; }
.cd p { margin: 4pt 0 0; font-size: 12.5pt; line-height: 1.22; font-weight: 600; }
.cd .cw { margin: 5pt 0 0; font-size: 10.5pt; line-height: 1.2; }
.cd .cw b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 9pt; letter-spacing: .06em; color: ACCENT; }
.cd .cl { margin-top: auto; font-size: 10pt; line-height: 1.2; }
.cd .cl b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 9pt; letter-spacing: .06em; color: ACCENT; }
.cd .ck { display: inline-block; width: 11pt; height: 11pt; border: 1.3pt solid #000; border-radius: 3pt; margin-right: 6pt; vertical-align: -2pt; }
.cd .lstrip { margin-top: 6pt; font-size: 13.5pt; font-weight: 600; line-height: 1.28; }
/* tables */
table.rt { border-collapse: collapse; width: 100%; table-layout: fixed; margin: 3pt 0 6pt; }
table.rt th, table.rt td { border: 1pt solid #000; padding: 3pt 7pt; text-align: left; vertical-align: top; font-size: 10.6pt; line-height: 1.18; }
table.rt th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 10pt; background: #000; color: #fff; letter-spacing: .04em; }
table.rt tr { height: 1.43in; }
table.rt tr.hd { height: 0.3in; }
table.rt td .ew { display: flex; flex-wrap: wrap; gap: 3pt 8pt; margin-top: 4pt; font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; letter-spacing: .04em; }
table.rt td .ew span { border: 1pt solid #000; border-radius: 10pt; padding: 1pt 7pt 1.5pt; }
.q { border: 1.3pt solid #000; border-radius: 7pt; padding: 6pt 12pt 8pt; margin-bottom: 8pt; }
.q .qh { font-size: 12.5pt; line-height: 1.3; font-weight: 600; margin-bottom: 4pt; display: flex; gap: 8pt; align-items: baseline; }
.q .qh i { font-style: normal; font-family: 'Oswald'; font-weight: 700; color: ACCENT; font-size: 15pt; flex: 0 0 auto; }
.q .qh .pt1 { font-family: 'Oswald'; font-weight: 300; font-size: 10.5pt; margin-left: auto; flex: 0 0 auto; }
.q .opgrid { display: grid; grid-template-columns: 1fr 1fr; gap: 3pt 12pt; margin-left: 14pt; }
.q .op { display: flex; gap: 8pt; align-items: baseline; font-size: 12.5pt; }
.q .op b { flex: 0 0 16pt; font-family: 'Oswald'; font-weight: 700; }
.q .items { display: grid; grid-template-columns: 1fr 1fr; gap: 6pt 26pt; margin-left: 14pt; }
.q .it { display: flex; align-items: flex-end; gap: 8pt; font-size: 12.5pt; }
.q .it .bk { flex: 0 0 0.5in; border-bottom: 1pt solid #000; height: 17pt; }
.q .it .wd { font-family: 'Oswald'; font-weight: 500; font-size: 12.5pt; }
.q .lt { display: flex; flex-wrap: wrap; gap: 3pt 18pt; margin: 6pt 0 0 14pt; font-size: 12.5pt; }
.q .lt span b { font-family: 'Oswald'; font-weight: 700; margin-right: 6pt; }
.kq { border: 1.3pt solid #000; border-radius: 7pt; padding: 5pt 12pt 6pt; margin-bottom: 6pt; }
.kq .kh { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12.5pt; letter-spacing: .02em; margin-bottom: 2pt; }
.kq .kh i { font-style: normal; color: ACCENT; }
.kq p { margin: 1pt 0 0; font-size: 11.5pt; line-height: 1.3; }
.kq .ok { background: TINT; border-radius: 4pt; padding: 0 5pt; font-weight: 700; }
.cover { align-items: center; justify-content: space-between; padding: 0.55in 0.6in 0.5in; }
.store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.cpanel { align-self: stretch; margin: 0 -0.6in; background: ACCENT; border-top: 2.5pt solid #000; border-bottom: 2.5pt solid #000; padding: 22pt 0.6in 24pt; }
.cgrid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 9pt; }
.cchip { background: #000; color: #fff; border-radius: 8pt; text-align: center; padding: 9pt 4pt 9pt; }
.cchip b { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 26pt; line-height: 1.1; letter-spacing: .02em; }
.cchip span { font-family: 'Oswald'; font-weight: 300; font-size: 13pt; }
.ctitle { text-align: center; }
.ctitle .a { font-family: 'Oswald'; font-weight: 700; font-size: 28pt; line-height: 1; letter-spacing: .02em; }
.ctitle .b { font-family: 'Oswald'; font-weight: 700; white-space: nowrap; font-size: 62pt; line-height: .95; letter-spacing: .01em; }
.ctitle .c { font-family: 'Oswald'; font-weight: 300; font-size: 17pt; margin-top: 8pt; }
.cband { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 14pt; letter-spacing: .08em; text-transform: uppercase; padding: 8pt 0 9pt; border-radius: 4pt; }
.cband em { font-style: normal; color: LIGHT; }
""".replace("ACCENT", ACCENT).replace("TINT", TINT).replace("LIGHT", LIGHT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title><style>{font_css()}{CSS}</style></head><body>{"".join(pages)}</body></html>')


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"


def foot(right):
    return f'<div class="foot"><span>{COPY}</span><span>{right}</span></div>'


def page(kind, inner, wm=False, cls="", right=None):
    n = PAGEOF[kind]
    w = '<div class="wm">PREVIEW</div>' if wm else ""
    return (f'<section class="page {cls}" data-page="{n}" data-kind="{kind}" data-name="{escape(PAGE_NAMES[kind])}">{w}{inner}{foot(right or f"Page {n}")}</section>')


def top(title, sub, tag, tagline, cls=""):
    return (f'<div class="top blk"><div class="h t">{title}<small>{sub}</small></div><div class="tag {cls}"><div class="lv">{tag}</div><div class="ln">{tagline}</div></div></div>')


def namebar():
    return '<div class="name blk">Name<span></span>Date<span class="s"></span></div>'


# ------------------------------------------------------------------ drawings (SVG, user units = 1/100 inch on a poster)
VW, VH = 730, 300
S = 16                      # staff space
G = {"gClef": 0xE050, "rest": 0xE4E5, "ts": 0xE080}
HEAD_W = {"q": 1.18, "h": 1.18, "e": 1.18, "w": 1.688}
HEAD_G = {"q": 0xE0A4, "e": 0xE0A4, "h": 0xE0A3, "w": 0xE0A2}
STEM_UP_X, STEM_UP_DY, STEM_DN_DY = 1.18, 0.168, 0.168
STEM_LEN = 3.5
STAFF_W, STEM_W, LEDGER_W = 0.16, 0.13, 0.2


def txt(x, y, s, size=18, weight=600, anchor="middle", fill="#000", cls="lab", fam="Source Sans 3", extra=""):
    return f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-weight="{weight}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" {extra}>{escape(s)}</text>'


def bravura(cp, x, y, s=S, cls="g", extra="", anchor="start"):
    return f'<text class="{cls}" x="{x:.2f}" y="{y:.2f}" font-family="Bravura" font-size="{4 * s}" text-anchor="{anchor}" data-cp="{cp:X}" {extra}>&#x{cp:X};</text>'


def line(x1, y1, x2, y2, w, cls="", extra="", stroke="#000", cap="butt"):
    return f'<line class="{cls}" x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{stroke}" stroke-width="{w:.2f}" stroke-linecap="{cap}" {extra}/>'


def staff5(x0, x1, yb):
    return "".join(line(x0, yb - i * S, x1, yb - i * S, STAFF_W * S, "sl", f'data-line="{i + 1}"') for i in range(5))


def step_of(pitch):
    """half-spaces above the bottom line of the treble staff (E4)"""
    return diatonic(pitch) - diatonic("E4")


def stem_up_for(st):
    return st < 4


def ledger_steps(st):
    if st <= -2:
        return list(range(-2, st - 1, -2))
    if st >= 10:
        return list(range(10, st + 1, 2))
    return []


def note5(pitch, kind, x, yb, bar, beats):
    """A note on the treble staff: ledger lines, head, stem. x is the left edge of the head."""
    st = step_of(pitch)
    y = yb - st * S / 2
    out = [f'<g class="nt" data-pitch="{pitch}" data-kind="{kind}" data-bar="{bar}" data-beats="{beats:g}">']
    for ls in ledger_steps(st):
        ly = yb - ls * S / 2
        out.append(line(x - 0.4 * S, ly, x + (HEAD_W[kind] + 0.4) * S, ly, LEDGER_W * S, "led"))
    out.append(bravura(HEAD_G[kind], x, y, S, "head", f'data-pitch="{pitch}"'))
    if kind != "w":
        sw = STEM_W * S
        if stem_up_for(st):
            sx = x + STEM_UP_X * S - sw / 2
            out.append(line(sx, y - STEM_UP_DY * S, sx, y - STEM_LEN * S, sw, "stem", 'data-dir="up"'))
        else:
            sx = x + sw / 2
            out.append(line(sx, y + STEM_DN_DY * S, sx, y + STEM_LEN * S, sw, "stem", 'data-dir="down"'))
    out.append("</g>")
    return "".join(out)


def barline(x, ytop, ybot, final=False):
    if not final:
        return line(x, ytop, x, ybot, 0.16 * S, "barline")
    return line(x - 5, ytop, x - 5, ybot, 0.16 * S, "barline") + line(x, ytop, x, ybot, 0.5 * S, "barline final")


def draw_beat():
    cy, r, x0, dx = 118, 27, 62, 86
    out = []
    n = BEATS_PER_BAR * N_BARS_BEAT
    for i in range(n):
        cx = x0 + i * dx
        k = i % BEATS_PER_BAR + 1
        strong = k == 1
        fill = ACCENT if strong else "#fff"
        out.append(f'<circle class="bc" data-i="{i}" data-count="{k}" data-strong="{int(strong)}" cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="#000" stroke-width="4"/>')
        out.append(txt(cx, cy + 62, str(k), 28, 700, "middle", "#000", "lab cnt", "Oswald", f'data-count="{k}"'))
    for b in range(N_BARS_BEAT):
        xa = x0 + b * BEATS_PER_BAR * dx - r
        xb = x0 + ((b + 1) * BEATS_PER_BAR - 1) * dx + r
        out.append(f'<path class="lab brk" d="M{xa} 200 v10 H{xb} v-10" fill="none" stroke="{ACCENT}" stroke-width="4"/>')
        out.append(txt((xa + xb) / 2, 244, f"measure {b + 1}: 4 beats", 20, 600, "middle", "#000", "lab"))
    out.append(txt(VW / 2, 54, "tap  ·  tap  ·  tap  ·  tap   (every circle is one beat)", 19, 600, "middle", "#333", "lab"))
    return dict(body="".join(out), box=(80, 80))


def draw_rhythm():
    ly = 110
    X0 = 24
    out = [line(X0, ly, 706, ly, STAFF_W * S, "sl", 'data-line="1"')]
    out.append(bravura(G["ts"] + TIME_SIG[0], X0 + 6, ly - S, S, "ts", 'data-num="1"'))
    out.append(bravura(G["ts"] + TIME_SIG[1], X0 + 6, ly + S, S, "ts", 'data-den="1"'))
    bw, pad, unit = 210, 20, 48.0
    EP = 2 * HEAD_W["e"] * S  # eighth-head pitch: one notehead of clear gap between heads
    xb0 = 72
    for bi, bar in enumerate(RHYTHM_BARS):
        bx = xb0 + bi * bw
        t = 0.0
        off0 = off = 14.0 if len(bar) == 1 else 0.0  # lone whole note: keep its label clear of the previous bar's rest label
        beat_off = []
        i = 0
        while i < len(bar):
            k = bar[i]
            x = bx + pad + off
            beat_off.append(off)
            if k == "e":
                x2 = x + EP
                sw = STEM_W * S
                sx1 = x + STEM_UP_X * S - sw / 2
                sx2 = x2 + STEM_UP_X * S - sw / 2
                top_ = ly - STEM_LEN * S
                out.append(f'<g class="nt pair" data-kind="e" data-bar="{bi}" data-beats="1">')
                for hx, sx in ((x, sx1), (x2, sx2)):
                    out.append(bravura(HEAD_G["e"], hx, ly, S, "head", 'data-kind="e"'))
                    out.append(line(sx, ly - STEM_UP_DY * S, sx, top_ - 0.5 * S + 1, sw, "stem", 'data-dir="up"'))
                out.append(f'<rect class="beam" x="{sx1 - sw / 2:.2f}" y="{top_ - 0.5 * S:.2f}" width="{sx2 - sx1 + sw:.2f}" height="{0.5 * S:.2f}" fill="#000"/>')
                out.append("</g>")
                for hx in (x, x2):
                    out.append(txt(hx + HEAD_W["e"] * S / 2, ly + 58, "ti", 18, 700, "middle", "#000", "lab syl"))
                t += 1.0
                off += 2 * EP - 6  # tighten so the closing rest keeps a clear gap to the barline
                i += 2
                continue
            if k == "r":
                out.append(f'<g class="nt" data-kind="r" data-bar="{bi}" data-beats="1">{bravura(G["rest"], x + 2, ly, S, "rest")}</g>')
                cxl = x + 2 + 0.55 * S
            else:
                out.append(f'<g class="nt" data-kind="{k}" data-bar="{bi}" data-beats="{NOTE_BEATS[k]:g}">')
                out.append(bravura(HEAD_G[k], x, ly, S, "head", f'data-kind="{k}"'))
                if k != "w":
                    sw = STEM_W * S
                    sx = x + STEM_UP_X * S - sw / 2
                    out.append(line(sx, ly - STEM_UP_DY * S, sx, ly - STEM_LEN * S, sw, "stem", 'data-dir="up"'))
                out.append("</g>")
                cxl = x + HEAD_W[k] * S / 2
            out.append(txt(cxl, ly + 58, SYLL[k], 18, 700, "middle", "#000", "lab syl"))
            t += NOTE_BEATS[k]
            off += unit - (6 if (i + 1 < len(bar) and bar[i + 1] == "r") else 0)
            i += 1
        for b in range(4):
            out.append(txt(bx + pad + (beat_off[b] if b < len(beat_off) else off0 + b * unit) + 10, ly + 90, str(b + 1), 17, 600, "middle", "#666", "lab bn"))
        sums = []
        j = 0
        while j < len(bar):
            if bar[j] == "e":
                sums.append("1")
                j += 2
            else:
                sums.append(f"{NOTE_BEATS[bar[j]]:g}")
                j += 1
        tot = sum(NOTE_BEATS[k] for k in bar)
        out.append(txt(bx + bw / 2 - 2, ly + 128, " + ".join(sums) + f" = {tot:g} beats", 21, 700, "middle", ACCENT, "lab sum", "Source Sans 3", f'data-bar="{bi}" data-sum="{tot:g}"'))
        out.append(barline(xb0 + (bi + 1) * bw, ly - 2 * S, ly + 2 * S, final=(bi == len(RHYTHM_BARS) - 1)))
    out.append(txt(VW / 2, 280, "quarter note = 1 beat  ·  half note = 2 beats  ·  whole note = 4 beats  ·  two eighth notes = 1 beat  ·  quarter rest = 1 beat of silence", 13, 600, "middle", "#333", "lab"))
    return dict(body="".join(out), box=(36, 110))


def draw_melody():
    yb, X0 = 175, 20
    out = [staff5(X0, 700, yb), bravura(G["gClef"], X0 + 6, yb - S, S, "clef")]
    bs, bw = 80, 310
    for bi, bar in enumerate(MELODY_BARS):
        t = 0.0
        for pitch, k in bar:
            x = bs + bi * bw + 22 + t * 72
            out.append(note5(pitch, k, x, yb, bi, NOTE_BEATS[k]))
            out.append(txt(x + HEAD_W[k] * S / 2, yb + 82, pitch[0], 22, 700, "middle", "#000", "lab nname", "Oswald"))
            t += NOTE_BEATS[k]
        last = bi == len(MELODY_BARS) - 1
        out.append(barline(bs + (bi + 1) * bw, yb - 4 * S, yb, final=last))
    out.append(f'<path class="lab arw" d="M120 98 L350 62" stroke="{ACCENT}" stroke-width="5" fill="none"/><path class="lab arw" d="M350 62 l-17 1.5 m17 -1.5 l-6 15" stroke="{ACCENT}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    out.append(f'<path class="lab arw" d="M430 62 L660 98" stroke="{ACCENT}" stroke-width="5" fill="none"/><path class="lab arw" d="M660 98 l-17 -1.5 m17 1.5 l-9 -14" stroke="{ACCENT}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    out.append(txt(235, 40, "going up", 20, 700, "middle", ACCENT, "lab", "Oswald"))
    out.append(txt(545, 40, "coming down", 20, 700, "middle", ACCENT, "lab", "Oswald"))
    out.append(txt(VW / 2, 284, "note names", 15, 600, "middle", "#555", "lab"))
    return dict(body="".join(out), box=(78, 130))


def draw_harmony():
    yb, X0 = 160, 20
    out = [staff5(X0, 700, yb), bravura(G["gClef"], X0 + 6, yb - S, S, "clef")]
    bs, bw = 80, 206
    for ci, (cname, notes) in enumerate(CHORDS):
        x = bs + ci * bw + 74
        out.append(f'<g class="chord" data-chord="{cname}" data-notes="{",".join(notes)}" data-bar="{ci}">')
        for p in notes:
            out.append(note5(p, "w", x, yb, ci, 4))
        out.append("</g>")
        out.append(txt(x + HEAD_W["w"] * S / 2, yb + 76, cname, 22, 700, "middle", "#000", "lab", "Oswald"))
        out.append(txt(x + HEAD_W["w"] * S / 2, yb + 102, " – ".join(p[0] for p in notes), 21, 700, "middle", ACCENT, "lab", "Oswald"))
        out.append(barline(bs + (ci + 1) * bw, yb - 4 * S, yb, final=(ci == len(CHORDS) - 1)))
    out.append(txt(VW / 2, 48, "All three notes of each chord sound at the same time", 21, 700, "middle", "#000", "lab", "Oswald"))
    out.append(txt(VW / 2, 292, "each chord: three notes stacked, every other line or space", 15, 600, "middle", "#555", "lab"))
    return dict(body="".join(out), box=(70, 130))


def draw_form():
    out = []
    bw, gap = 140, 20
    x0 = (VW - (4 * bw + 3 * gap)) / 2
    y, h = 34, 100
    descr = ["the first music", "same music again", "something new", "the first music is back"]
    for i, ch in enumerate(FORMS[0]):
        fill = ACCENT if ch == "A" else "#000"
        x = x0 + i * (bw + gap)
        out.append(f'<rect class="blk2" data-letter="{ch}" data-i="{i}" data-form="0" x="{x}" y="{y}" width="{bw}" height="{h}" rx="12" fill="{fill}" stroke="#000" stroke-width="3"/>')
        out.append(txt(x + bw / 2, y + 78, ch, 72, 700, "middle", "#fff", "lab bl", "Oswald"))
        out.append(txt(x + bw / 2, y + h + 24, descr[i], 15, 600, "middle", "#000", "lab"))
    out.append(txt(VW / 2, 188, f"Form {FORMS[0]}: music, the same again, something new, then back to the first", 17, 700, "middle", "#000", "lab"))
    sw, sg = 74, 12
    f2 = FORMS[1]
    x2 = (VW - (len(f2) * sw + (len(f2) - 1) * sg)) / 2
    y2, h2 = 212, 50
    for i, ch in enumerate(f2):
        fill = ACCENT if ch == "A" else "#000"
        x = x2 + i * (sw + sg)
        out.append(f'<rect class="blk2" data-letter="{ch}" data-i="{i}" data-form="1" x="{x}" y="{y2}" width="{sw}" height="{h2}" rx="8" fill="{fill}" stroke="#000" stroke-width="3"/>')
        out.append(txt(x + sw / 2, y2 + 38, ch, 36, 700, "middle", "#fff", "lab bl", "Oswald"))
    out.append(txt(VW / 2, 288, f"{FORMS[1]} is another common form: music, something new, then the first music again", 15, 600, "middle", "#555", "lab"))
    return dict(body="".join(out), box=(30, 130))


def draw_dynamics():
    out = []
    x0, dx, base, bw = 95, 108, 232, 62
    for i, (sym, name, mean) in enumerate(DYNAMICS):
        cx = x0 + i * dx
        h = 22 + i * 21
        out.append(bravura(DYN_GLYPH[sym], cx, 80, S * 1.1, "g dyn", f'data-sym="{sym}"', anchor="middle"))
        out.append(f'<rect class="dbar" data-sym="{sym}" data-h="{h}" x="{cx - bw / 2}" y="{base - h}" width="{bw}" height="{h}" rx="5" fill="{ACCENT if i >= 3 else TINT}" stroke="#000" stroke-width="3"/>')
        out.append(txt(cx, base + 26, name, 16, 700, "middle", "#000", "lab dn", "Oswald", f'data-sym="{sym}"'))
        out.append(txt(cx, base + 46, mean, 14, 600, "middle", "#333", "lab dm"))
    out.append(txt(30, 28, "softest", 17, 700, "start", "#333", "lab", "Oswald"))
    out.append(txt(VW - 30, 28, "loudest", 17, 700, "end", "#333", "lab", "Oswald"))
    return dict(body="".join(out), box=(30, 215))


def bpm_x(b):
    return 170 + (b - BPM_AX0) / (BPM_AX1 - BPM_AX0) * 530


def draw_tempo():
    out = []
    y0, dy = 22, 39
    for i, (term, mean, lo, hi) in enumerate(TEMPOS):
        yc = y0 + i * dy + 14
        xa, xb = bpm_x(lo), bpm_x(hi)
        out.append(txt(20, yc + 4, term.upper(), 21, 700, "start", "#000", "lab tt", "Oswald", f'data-term="{term}"'))
        out.append(txt(20, yc + 20, mean, 13, 600, "start", "#444", "lab"))
        out.append(f'<rect class="tbar" data-term="{term}" data-lo="{lo}" data-hi="{hi}" x="{xa:.2f}" y="{yc - 12}" width="{xb - xa:.2f}" height="24" rx="6" fill="{ACCENT if i % 2 == 0 else "#000"}"/>')
        label = f"about {lo}–{hi}"
        if xb > 590:
            out.append(txt(xa - 8, yc + 6, label, 16, 700, "end", "#000", "lab tl", "Source Sans 3", f'data-term="{term}"'))
        else:
            out.append(txt(xb + 8, yc + 6, label, 16, 700, "start", "#000", "lab tl", "Source Sans 3", f'data-term="{term}"'))
    ay = y0 + 6 * dy + 6
    out.append(line(170, ay, 700, ay, 2, "axis"))
    for b in (40, 80, 120, 160, 200):
        out.append(line(bpm_x(b), ay, bpm_x(b), ay + 8, 2, "tk", f'data-bpm="{b}"'))
        out.append(txt(bpm_x(b), ay + 26, str(b), 14, 600, "middle", "#333", "lab tkl", "Source Sans 3", f'data-bpm="{b}"'))
    out.append(txt(150, ay + 26, "BPM", 14, 700, "end", "#333", "lab"))
    return dict(body="".join(out), box=(10, 260))


DRAW = {"beat": draw_beat, "rhythm": draw_rhythm, "melody": draw_melody, "harmony": draw_harmony, "form": draw_form, "dynamics": draw_dynamics, "tempo": draw_tempo}


def svg_of(key, mini=False):
    d = DRAW[key]()
    y0, h = d["box"] if mini else (0, VH)
    cls = "mini" if mini else ""
    return (f'<svg class="{cls}" data-draw="{key}" data-mini="{int(mini)}" viewBox="0 {y0} {VW} {h}" xmlns="http://www.w3.org/2000/svg" role="img" '
            f'aria-label="{escape(EK[key]["name"])} drawing">{d["body"]}</svg>')


def family_html():
    rows = "".join(f'<div class="fr" data-family="{escape(n)}"><b>{escape(n)}</b><p><em>Made by:</em> {escape(how)}. <em>Examples:</em> {escape(ex)}.</p></div>' for n, how, ex in FAMILIES)
    return f'<div class="fam">{rows}</div>'


def draw_block(key):
    return family_html() if key == "timbre" else svg_of(key)


def mini_block(key):
    if key == "timbre":
        return '<div class="minifam">' + "".join(f"<span>{escape(n)}</span>" for n, _, _ in FAMILIES) + "</div>"
    return svg_of(key, True)


# ------------------------------------------------------------------ posters
def poster_page(i, wm=False):
    e = EL[i - 1]
    pr = f"<span>{escape(e['pron'])}</span>" if e["pron"] else ""
    words = "".join(f'<div class="wd" data-word="{escape(t)}"><b>{escape(t)}</b><span>{escape(m)}</span></div>' for t, m in e["words"])
    inner = (f'<div data-el="{e["key"]}" style="display:flex;flex-direction:column;flex:1;justify-content:space-between;padding-bottom:12pt">'
             f'<div><div class="pk blk">Element of music {i} of {NPOST}</div><div class="nm blk" data-name="1">{escape(e["name"])}{pr}</div><div class="bar2 blk"></div></div>'
             f'<div class="def blk"><div class="sec">What it is</div><p>{escape(e["define"])}</p></div>'
             f'<div class="one blk"><div class="sec"><i>●</i> In one sentence</div><p>{escape(e["one"])}</p></div>'
             f'<div><div class="draw blk" data-drawbox="1">{draw_block(e["key"])}</div><div class="dcap blk">{escape(e["cap"])}</div></div>'
             f'<div class="listen blk"><div class="sec">Listen and feel</div><p>{escape(e["listen"])}</p></div>'
             f'<div><div class="sec blk" style="margin-bottom:3pt">Words to know</div><div class="words blk">{words}</div></div></div>')
    return page(f"poster{i}", inner, wm, "poster")


# ------------------------------------------------------------------ glance, cards, log, activity, quiz, key
def glance_page(wm=False):
    cards = ""
    for i, e in enumerate(EL, 1):
        cards += (f'<div class="gc blk" data-glance="{e["key"]}"><div class="gh"><i>{i}</i><b>{escape(e["name"])}</b></div><p>{escape(e["one"])}</p>'
                  f'<div class="gd">{mini_block(e["key"])}</div></div>')
    inner = (top("Elements of Music", "At a glance: one anchor chart for the whole set", "ANCHOR CHART", f"{NPOST} elements") + f'<div class="gl">{cards}</div>')
    return page("glance", inner, wm, "")


def cards_page(wm=False):
    cs = ""
    for e in EL:
        wl = " · ".join(t for t, _ in e["words"])
        cs += (f'<div class="cd blk" data-card="{e["key"]}"><div class="cn">{escape(e["name"])}<small>{escape(e["pron"])}</small></div>'
               f'<p>{escape(e["define"])}</p><div class="cw"><b>Words:</b> {escape(wl)}</div></div>')
    inner = (top("Elements of Music", "Student reference cards: cut apart or glue into a notebook", "REFERENCE", f"{NPOST} cards") + f'<div class="cg">{cs}</div>')
    return page("cards", inner, wm, "")


def log_page(wm=False):
    words = "".join(f"<span>{escape(e['name'])}</span>" for e in EL)
    rows = "".join(f'<tr><td>{n}.</td><td><div class="ew">{words}</div></td><td></td></tr>' for n in range(1, 6))
    inner = (top("Elements of Music", "Listening log", "LISTENING LOG", "circle one element each time") + namebar() +
             '<p class="blk small" style="margin:0 0 4pt">Listen to a short piece. Circle one element you noticed. Then write what you heard, using the words from the posters.</p>'
             f'<table class="rt blk"><colgroup><col style="width:5%"><col style="width:45%"><col style="width:50%"></colgroup><tr class="hd"><th>#</th><th>Element I noticed</th><th>What I heard (use a word to know)</th></tr>{rows}</table>')
    return page("log", inner, wm, "")


def activity_page(wm=False):
    cs = ""
    for e in EL:
        cs += (f'<div class="cd blk" data-act="{e["key"]}"><div class="cn">{escape(e["name"])}<small>listen and feel</small></div>'
               f'<div class="lstrip">{escape(e["listen"])}</div><div class="cl"><span class="ck"></span><b>Done</b> &nbsp; I noticed it in: ____________________</div></div>')
    inner = (top("Elements of Music", "Listen and feel activity cards: cut apart", "ACTIVITY", f"{NPOST} cards") + f'<div class="cg">{cs}</div>')
    return page("activity", inner, wm, "")


def quiz_block(q):
    n = q["n"]
    if q["type"] == "mc":
        opts = "".join(f'<div class="op" data-opt="{LET[i]}" data-val="{escape(str(o))}"><b>{LET[i]}</b><span>{escape(q["fmt"](o))}</span></div>' for i, o in enumerate(q["opts"]))
        body, pts = f'<div class="opgrid">{opts}</div>', "1 point"
    elif q["type"] == "order":
        its = "".join(f'<div class="it" data-item="{k}"><span class="bk"></span><span class="wd">{escape(k.capitalize())}</span></div>' for k in q["items"])
        body, pts = f'<div class="items">{its}</div>', "1 point"
    else:
        its = "".join(f'<div class="it" data-item="{k}"><span class="bk"></span><span class="wd">{escape(q["clues"][k])}</span></div>' for k in q["items"])
        lt = "".join(f'<span data-letter="{LET[i]}" data-val="{o}"><b>{LET[i]}</b>{escape(EK[o]["name"])}</span>' for i, o in enumerate(q["options"]))
        body, pts = f'<div class="items">{its}</div><div class="lt">{lt}</div>', f'{len(q["items"])} points'
    return (f'<div class="q blk" data-qn="{n}" data-qtype="{q["type"]}"><div class="qh"><i>{n}</i><span>{escape(q["text"])}</span><span class="pt1">{pts}</span></div>{body}</div>')


def quiz_page(which, wm=False):
    qs = [q for q in QUIZ if (q["n"] <= 5) == (which == 1)]
    inner = (top("Elements of Music", f"Quiz, page {which} of 2", "QUIZ", f"{NQ} questions · {QUIZ_POINTS} points") + namebar() +
             '<div class="blk small" style="margin:0 0 6pt">Use the posters, the cards and the at-a-glance chart to find each answer.</div>' + "".join(quiz_block(q) for q in qs))
    return page(f"quiz{which}", inner, wm, "")


def key_page(wm=False):
    out = ""
    for q in QUIZ:
        n = q["n"]
        if q["type"] == "mc":
            a, why = key_line(q)
            body = f'<p>Answer: <span class="ok" data-answer="{q["answer"]}">{escape(a)}</span>{(" — " + escape(why)) if why else ""}</p>'
            attrs = f'data-keyq="{n}" data-answer="{q["answer"]}"'
        elif q["type"] == "order":
            ordered = sorted(q["items"], key=lambda k: q["answer"][k])
            lows = ", ".join(str([t for t in TEMPOS if t[0] == k][0][2]) for k in ordered)
            body = "<p>" + "; ".join(f'<span data-keyitem="{k}" data-answer="{q["answer"][k]}">{escape(k.capitalize())} = {q["answer"][k]}</span>' for k in q["items"]) + "</p>" + \
                   f'<p>Slowest to fastest: {", ".join(k.capitalize() for k in ordered)} (low end of each range: about {lows} BPM).</p>'
            attrs = f'data-keyq="{n}" data-answer="" data-seq="{",".join(ordered)}"'
        else:
            letters = {LET[i]: o for i, o in enumerate(q["options"])}
            body = "<p>" + "; ".join(f'<span data-keyitem="{k}" data-answer="{q["answer"][k]}">{escape(q["clues"][k])} = <span class="ok">{q["answer"][k]}</span> ({escape(EK[letters[q["answer"][k]]]["name"])})</span>' for k in q["items"]) + "</p>"
            attrs = f'data-keyq="{n}" data-answer=""'
        kind = {"mc": "multiple choice", "order": "put in order", "match": "matching"}[q["type"]]
        out += f'<div class="kq blk" {attrs}><div class="kh"><i>{n}</i> · {kind}</div>{body}</div>'
    inner = top("Elements of Music", "Quiz answer key", "ANSWER KEY", f"{QUIZ_POINTS} points in all", "key") + out
    return page("key", inner, wm, "")


# ------------------------------------------------------------------ teacher notes, thanks, terms
def teacher_page(wm=False):
    inner = (f'<div class="rule"><h1>Teacher Notes</h1><div class="l" style="font-size:13pt">{TITLE}: {NPOST} posters, an at-a-glance anchor chart, student cards and a quiz</div></div>'
             f'<div class="cols"><div>'
             f'<h2>What is inside</h2><p>{RR("poster1", f"poster{NPOST}", True)} hold {NPOST} full-page posters, one for each element of music: beat, rhythm, melody, harmony, form, timbre, dynamics and tempo. '
             f'Each has a plain definition, an “in one sentence” line, a drawing, a listen-and-feel activity and a words-to-know strip. '
             f'The at-a-glance anchor chart is on {R("glance")}, the student reference cards on {R("cards")}, a listening log on {R("log")}, '
             f'listen-and-feel activity cards on {R("activity")}, the {NQ}-question quiz on {RR("quiz1", "quiz2")} and its key on {R("key")}.</p>'
             f'<h2>How to print and display</h2><ul><li>Print each poster on one US Letter page, in color if you can. They also read well in black and white.</li>'
             f'<li>Hang the eight posters in a row as a word wall, or post one element at a time.</li>'
             f'<li>Print the at-a-glance chart as a handout or an anchor chart for the front of the room.</li>'
             f'<li>Cut the reference cards apart, or glue the page into student notebooks.</li></ul>'
             f'<h2>About the drawings</h2><p>Everything is drawn from notes and numbers, with no pictures of instruments. In 4/4 time every rhythm bar adds up to 4 beats. The tempo numbers are about, because books and teachers give slightly different ranges.</p>'
             f'</div><div>'
             f'<h2>Ideas for using the posters</h2><ul>'
             f'<li><b>Element of the week.</b> Post one poster. Do its listen-and-feel activity on day one, and add a sticky note each time students notice that element.</li>'
             f'<li><b>Beat or rhythm?</b> Pat the beat, clap the rhythm, then switch. Ask which one stayed the same.</li>'
             f'<li><b>Name the element.</b> Play a short recording from your own library. Students point to the poster that matches what they notice.</li>'
             f'<li><b>Listening log.</b> Students use {R("log")} with any piece you play. No audio is included.</li>'
             f'<li><b>Exit ticket.</b> Hand out one reference card and ask students to explain it to a partner.</li></ul>'
             f'<h2>Grades 2 to 4</h2><ul><li>Use the posters orally and move to the activities. Read each question of the quiz aloud, in small groups.</li></ul>'
             f'<h2>Grades 5 and 6</h2><ul><li>Have students write about one element in a paragraph, using three words to know.</li>'
             f'<li>Give the quiz alone and score it out of {QUIZ_POINTS} points with the key on {R("key")}.</li></ul>'
             f'<h2>Standards</h2><p class="small">Supports National Core Arts Standards in Music (Responding: describing music with its elements). Check your own state standards for exact codes.</p>'
             f'</div></div><div class="fill"></div>')
    return page("teacher", inner, wm, "doc tp")


def thanks_page(wm=False):
    inner = (f'<div class="rule"><h1>Thank You!</h1><div class="l" style="font-size:14pt">Please rate this resource</div></div>'
             f'<p>Thank you for choosing {TITLE}. I hope these posters help your students hear and talk about music with clear words.</p>'
             f'<h2>Please leave a rating</h2><p>Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.</p>'
             f'<ol><li>Open My Purchases on Teachers Pay Teachers.</li><li>Find this resource and choose Leave a Rating.</li>'
             f'<li>Choose your stars and add a sentence about how it went with your students.</li></ol>'
             f'<h2>Where to go next</h2><ul><li>Rotate in a new poster each week as the element of the week.</li>'
             f'<li>Use the at-a-glance chart on {R("glance")} to review all {NPOST} elements in one look.</li>'
             f'<li>Give the quiz on {RR("quiz1", "quiz2")} again at the end of the unit, with the key on {R("key")}.</li></ul>'
             f'<h2>More from {BRAND}</h2><p>Follow the {BRAND} store for new music resources every week.</p>'
             f'<h2>Something not right?</h2><p>Use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. If something looks wrong, let me know there and I will fix it.</p>'
             f'<div class="fill"></div>')
    return page("thanks", inner, wm, "doc")


def terms_page(wm=False):
    inner = (f'<div class="rule"><h1>Terms of Use</h1><div class="l" style="font-size:13pt">License and credits</div></div>'
             f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use this resource with their own students.</p>'
             f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
             f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
             f'<li>Use the pages with your own students when you have a substitute teacher.</li></ul>'
             f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. Additional licenses are available on Teachers Pay Teachers.</li>'
             f'<li>Post any part of it on a public website, shared drive or social media.</li>'
             f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
             f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. If something looks wrong, let me know there and I will fix it.</p>'
             f'<h2>Credits</h2><ul><li>Posters, drawings, anchor chart, cards, quiz and key: original layouts and text, {BRAND} by {STORE}. All drawings are made from notes and numbers; there are no pictures of instruments.</li>'
             f'<li>Music notation: Bravura © Steinberg Media Technologies GmbH (SIL Open Font License 1.1).</li>'
             f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
             f'<h2>What is in this file</h2><p>{R("cover", True)} cover, {R("teacher")} teacher notes, {RR("poster1", f"poster{NPOST}")} the {NPOST} posters, {R("glance")} at-a-glance chart, '
             f'{R("cards")} reference cards, {R("log")} listening log, {R("activity")} activity cards, {RR("quiz1", "quiz2")} quiz, {R("key")} answer key, {R("thanks")} thank-you page and {R("terms")} these terms: {TOTAL_PAGES} pages in all.</p>'
             f'<div class="fill"></div>')
    return page("terms", inner, wm, "doc")


SUBTITLE = "Beat, rhythm, melody, harmony, form, timbre, dynamics and tempo"


def cover_page():
    chips = "".join(f'<div class="cchip"><b>{escape(e["name"])}</b><span>{escape(e["short"])}</span></div>' for e in EL)
    return (f'<section class="page cover" data-page="1" data-kind="cover" data-name="Cover"><div class="store">{BRAND}</div>'
            f'<div class="cpanel"><div class="cgrid">{chips}</div></div>'
            f'<div class="ctitle"><div class="a">{NPOST} POSTERS · GRADES 2–6</div><div class="b">ELEMENTS OF MUSIC</div><div class="c">{SUBTITLE}</div></div>'
            f'<div class="cband">{NPOST} posters <em>·</em> anchor chart <em>·</em> quiz and key <em>·</em> {TOTAL_PAGES} pages</div></section>')


def render_item(kind, wm=False):
    if kind == "cover":
        return cover_page()
    if kind == "teacher":
        return teacher_page(wm)
    if kind.startswith("poster"):
        return poster_page(int(kind[6:]), wm)
    return {"glance": glance_page, "cards": cards_page, "log": log_page, "activity": activity_page, "quiz1": lambda w: quiz_page(1, w),
            "quiz2": lambda w: quiz_page(2, w), "key": key_page, "thanks": thanks_page, "terms": terms_page}[kind](wm)


def all_pages(wm=False):
    return [render_item(k, wm) for k in PLAN]


# ------------------------------------------------------------------ square images
SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 30px; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; }
.sq .band em { font-style: normal; color: LIGHT; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; overflow: hidden; }
.shot img { display: block; width: 100%; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 16px; line-height: 1.05; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 18px; margin-top: 2px; }
.rib { position: absolute; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .05em;
       padding: 8px 18px 9px; font-size: 30px; line-height: 1; z-index: 5; white-space: nowrap; }
.panel2 { position: relative; width: 1000px; background: ACCENT; border-top: 3px solid #000; border-bottom: 3px solid #000; display: flex; justify-content: center; align-items: center; gap: 40px; }
.chipg { display: grid; grid-template-columns: repeat(2, 262px); gap: 12px; }
.chipg div { background: #000; color: #fff; border-radius: 10px; text-align: center; padding: 8px 4px 9px; }
.chipg b { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 36px; line-height: 1.1; }
.chipg span { font-family: 'Oswald'; font-weight: 300; font-size: 21px; }
""".replace("ACCENT", ACCENT).replace("LIGHT", LIGHT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{body}</body></html>')


MOCK = "poster3"           # the melody poster shows real notation on the cover


def cover_square():
    chips = "".join(f'<div><b>{escape(e["name"])}</b><span>{escape(e["short"])}</span></div>' for e in EL)
    return sq_doc(
        f'<div class="sq" data-cover="1"><div class="store">{BRAND}</div>'
        f'<div class="panel2" style="margin-top:14px;height:470px">'
        f'<div class="shot" style="width:252px;transform:rotate(-3deg);margin-top:-6px"><img src="res-{MOCK}.png"></div>'
        f'<div class="chipg">{chips}</div>'
        f'<div class="rib" data-rib="1" style="left:26px;bottom:-16px;transform:rotate(-2deg)">{NPOST} posters</div>'
        f'<div class="rib" data-rib="1" style="right:26px;bottom:-16px;transform:rotate(1.5deg)">Print and go</div></div>'
        f'<div class="hd" data-title="1" style="font-size:41px;margin-top:70px">{NPOST} posters · Grades 2–6</div>'
        f'<div class="hd" style="font-size:98px;margin-top:14px;white-space:nowrap">Elements of Music</div>'
        f'<div class="hd" style="font-size:52px;margin-top:8px;white-space:nowrap">Posters · Anchor Charts</div>'
        f'<div class="sub" style="font-size:28px;margin-top:12px">{SUBTITLE}</div>'
        f'<div class="band">{NPOST} posters <em>·</em> anchor chart <em>·</em> quiz and key <em>·</em> {TOTAL_PAGES} pages</div></div>')


def shots_html(items, w):
    return "".join(f'<div style="width:{w}px"><div class="shot"><img src="{src}"></div><div class="lbl" style="font-size:{ls}px;margin-top:12px">{lab}</div></div>' for src, lab, ls in items)


def square_pages():
    grid = [(f"shot-poster{i}.png", f'{escape(e["name"])}<span style="font-size:15px">{escape(e["short"])}</span>', 19) for i, e in enumerate(EL, 1)]
    p1 = sq_doc(f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:62px;margin-top:20px">{NPOST} elements, {NPOST} posters</div>'
                f'<div class="sub" style="font-size:26px;margin-top:6px">A definition, a drawing and a listen-and-feel activity on every poster</div>'
                f'<div style="flex:1;display:flex;align-items:center;justify-content:center;padding-bottom:94px"><div style="display:flex;flex-wrap:wrap;gap:20px 30px;width:880px;justify-content:center">{shots_html(grid, 195)}</div></div>'
                f'<div class="band">{NPOST} posters <em>·</em> grades 2–6 <em>·</em> print and go</div></div>')
    p2 = sq_doc(f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:66px;margin-top:20px">A poster and an anchor chart</div>'
                f'<div class="sub" style="font-size:27px;margin-top:6px">Eight posters, plus one chart with all {NPOST} elements</div>'
                f'<div style="flex:1;display:flex;align-items:center;justify-content:center;padding-bottom:70px"><div style="display:flex;gap:56px;align-items:flex-start">'
                f'{shots_html([("shot-poster3.png", "Melody poster<span>notes on the treble staff</span>", 24), ("shot-glance.png", "At-a-glance chart<span>all elements on one page</span>", 24)], 380)}</div></div>'
                f'<div class="band">{NPOST} posters <em>·</em> anchor chart <em>·</em> notation drawn in code</div></div>')
    steps = "".join(f'<div style="width:262px;text-align:center"><div style="width:46px;height:46px;border-radius:50%;background:#000;color:#fff;font-family:Oswald;font-weight:700;font-size:28px;line-height:48px;margin:0 auto 6px">{n}</div>'
                    f'<div class="lbl" style="margin-top:0;font-size:22px">{a}<span>{b}</span></div></div>' for n, (a, b) in enumerate([("Review", "Students use the cards"), ("Quiz", f"{NQ} questions, {QUIZ_POINTS} points"), ("Score", "Check with the answer key")], 1))
    p3 = sq_doc(f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:62px;margin-top:20px">Cards, quiz and key</div>'
                f'<div class="sub" style="font-size:27px;margin-top:6px">Review, check and score in minutes</div>'
                f'<div style="display:flex;justify-content:center;margin-top:46px"><div style="display:flex;gap:36px;align-items:flex-start">'
                f'{shots_html([("shot-cards.png", "Reference cards<span>cut apart or glue in</span>", 22), ("shot-quiz1.png", f"{NQ}-question quiz<span>2 pages</span>", 22), ("shot-key.png", "Answer key<span>" + str(QUIZ_POINTS) + " points</span>", 22)], 280)}</div></div>'
                f'<div style="display:flex;justify-content:center;gap:34px;margin-top:70px">{steps}</div>'
                f'<div class="band">{NQ} questions <em>·</em> {QUIZ_POINTS} points <em>·</em> {TOTAL_PAGES} pages</div></div>')
    return [p1, p2, p3]


# ------------------------------------------------------------------ listing files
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


def write(name, text):
    p = os.path.join(BUILD, name)
    with open(p, "w") as f:
        f.write(text)
    return p


def description():
    names = ", ".join(e["name"].lower() for e in EL[:-1]) + f" and {EL[-1]['name'].lower()}"
    return f"""Do your students say "beat" when they mean "rhythm," or "loud" when they mean "fast"? These {NPOST} printable elements of music posters give grades 2-6 one clear page for each element: {names}. Every poster has a kid-friendly definition, an "in one sentence" line, a drawing made from real notation and numbers, a listen-and-feel activity and a words-to-know strip. There are no pictures of instruments, so the page stays about the music. An at-a-glance anchor chart, student reference cards and a {NQ}-question quiz with an answer key let you teach, display and check in one file.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
• Cover (1 page)
• Teacher notes: how to print and display, use ideas, and tips for grades 2-4 and grades 5-6 (1 page)
• {NPOST} full-page posters, one per element ({NPOST} pages): beat, rhythm, melody, harmony, form, timbre, dynamics and tempo
• Elements of Music at a glance: one anchor chart with all {NPOST} elements (1 page)
• Student reference cards, {NPOST} cards to cut apart or glue in a notebook (1 page)
• Listening log for any piece you play (1 page)
• Listen-and-feel activity cards (1 page)
• Quiz with {NQ} questions worth {QUIZ_POINTS} points: multiple choice, matching and ordering (2 pages)
• Quiz answer key (1 page)
• Thank-you and please-rate page (1 page)
• Terms of use (1 page)
Total: {TOTAL_PAGES} pages.

HOW TO USE
Hang the posters as a word wall or post one element at a time, do the listen-and-feel activity, hand out the reference cards, and finish with the quiz. Rhythm bars add up to the 4/4 time signature, the melody and harmony posters use the treble staff, and the tempo poster gives about BPM ranges (beats per minute), such as largo about 40-60 and presto about 168-200. Books and teachers use slightly different numbers. No audio is included: play music from your own library.

• Grades 2-6: general music, band, orchestra and choir
• Print and go; prints well in black and white
• Evergreen: use it any time of the year
• No pictures of instruments, no copyrighted songs or characters

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.
"""


def upload_md():
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 121)

These fields follow the order of TpT's "Add a resource" form. Evergreen: no season, sell all year (strongest at the start of the school year and during beat, rhythm and music-vocabulary units).

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL_PAGES} pages, US Letter.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages.

## 1. Title

```
{LISTING_TITLE}
```
({len(LISTING_TITLE)} characters; the limit is 80.) Plain search words first, no seasonal words.

## 2. Description

```
{description()}
```

## 3. Grades

3rd, 4th, 5th, 6th (`3rd-grade` ... `6th-grade` in tpt.json; TpT allows four, the product is written for grades 2 to 6).

## 4. Subjects and tags

- Subjects: {", ".join(SUBJECTS)}
- Tags: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Page count by section (totals {TOTAL_PAGES})

- Cover: 1
- Teacher notes: 1
- Posters: {NPOST}
- At-a-glance anchor chart: 1
- Student reference cards: 1
- Listening log: 1
- Listen-and-feel activity cards: 1
- Quiz: 2
- Quiz answer key: 1
- Thank-you and rating page: 1
- Terms of use: 1
- Total: {TOTAL_PAGES}

## 6. Standards (optional)

National Core Arts Standards, Music: Responding (MU:Re7.1 and MU:Re7.2, perceiving and analyzing the elements of music), grades 2-6. Leave blank if unsure.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. The {TOTAL_PAGES}-page single sits inside the $3.50-6.50 classroom-single band.

## 8. Preview

Paid. Preview PDF: the melody poster, the at-a-glance chart, the student reference cards and the quiz answer key, all watermarked.

## 9. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Run `node tools/tpt.js publish tpt/121-elements-of-music-posters --dry-run` first to confirm the tags and the tax code.
- [ ] No "Part of the ... Bundle" line: no bundle exists. Add one only when it does.
"""


SRC = {
    "beat": ("Encyclopaedia Britannica, “Beat (music)”; Oxford Dictionary of Music, “beat”", "Beat is the regular pulse of music; the strong beat of a measure is beat 1 in 4/4."),
    "rhythm": ("Encyclopaedia Britannica, “Rhythm”; Oxford Dictionary of Music, “rhythm”", "Rhythm is the pattern of durations of sounds and silences. Note values in 4/4: whole 4, half 2, quarter 1, eighth 1/2 beat."),
    "melody": ("Encyclopaedia Britannica, “Melody”; Oxford Dictionary of Music, “melody”", "A melody is a succession of pitches that makes a musical shape. Staff positions follow standard treble clef reading (E4 on the bottom line)."),
    "harmony": ("Encyclopaedia Britannica, “Harmony”; Oxford Dictionary of Music, “harmony”, “triad”", "Harmony is the sounding of notes together; a triad is a three-note chord built in thirds. C major = C-E-G, F major = F-A-C, G major = G-B-D."),
    "form": ("Encyclopaedia Britannica, “Musical form”; Oxford Dictionary of Music, “form”", "Form is the structure of a piece; sections are labelled with letters (AABA, ABA)."),
    "timbre": ("Encyclopaedia Britannica, “Timbre”; Oxford Dictionary of Music, “timbre”", "Timbre is tone color or quality. Orchestral families: strings, woodwinds, brass, percussion; voice is listed as its own group."),
    "dynamics": ("Encyclopaedia Britannica, “Dynamics (music)”; Oxford Dictionary of Music, “dynamics”", "pp pianissimo, p piano, mp mezzo piano, mf mezzo forte, f forte, ff fortissimo; mezzo means medium."),
    "tempo": ("Encyclopaedia Britannica, “Tempo”; Oxford Dictionary of Music, “tempo”", "Tempo is the speed of the beat. Italian terms with common metronome ranges; sources differ, so every range is labelled about."),
}


def qa_md():
    out = ["# QA: 121 Elements of Music Posters (facts and sources)", "",
           "Facts are listed with the reference work each one is taken from. Sources are named as encyclopedia or dictionary entries; no URLs are given. "
           "Definitions are rewritten in kid-friendly words and kept to uncontested, standard meanings. Tempo ranges are common textbook approximations and are labelled “about” on the poster; the same numbers are used in tpt/058.", ""]
    for i, e in enumerate(EL, 1):
        s, fact = SRC[e["key"]]
        out += [f"## Poster {i}: {e['name']}", "",
                f"- Definition: {e['define']}  Source: {s}.",
                f"- In one sentence: {e['one']}  Source: {s}.",
                f"- Fact behind the drawing: {fact}  Source: {s}.",
                f"- Listen and feel: {e['listen']}  Source: classroom activity written for this product; no recording is used.",
                "- Words to know: " + "; ".join(f"{t} = {m}" for t, m in e["words"]) + f".  Source: {s}.", ""]
    out += ["## Drawings (computed from the data in gen.py)", "",
            f"- Beat: {BEATS_PER_BAR * N_BARS_BEAT} circles at equal spacing, {N_BARS_BEAT} measures of {BEATS_PER_BAR}; beat 1 of each measure is filled.",
            "- Rhythm (one-line staff, 4/4, stems up on a one-line staff): " + "; ".join(f"bar {i + 1} = " + " + ".join(f"{NOTE_NAME[k]}" for k in b) + f" = {sum(NOTE_BEATS[k] for k in b):g} beats" for i, b in enumerate(RHYTHM_BARS)) + ".",
            "- Melody (treble staff, E4 on the bottom line): " + "; ".join(" ".join(f"{p}{'(stem down)' if not stem_up_for(step_of(p)) else ''}" for p, _ in b) for b in MELODY_BARS) +
            "; C4 sits on one ledger line below the staff. Bar 1 = 4 quarter notes = 4 beats; bar 2 = quarter + quarter + half = 4 beats. Stems point down on or above the middle line (B4), up below it.",
            "- Harmony (treble staff, whole notes, no stems): " + "; ".join(f"{n}: {'-'.join(p)} (staff steps {', '.join(str(step_of(x)) for x in p)})" for n, p in CHORDS) + ". C4 has a ledger line.",
            f"- Form: {FORMS[0]} and {FORMS[1]}; same letter, same color.",
            "- Timbre: words only: " + "; ".join(f"{n} ({ex})" for n, _, ex in FAMILIES) + ". No instrument is drawn.",
            "- Dynamics: " + ", ".join(f"{s} {n} ({m})" for s, n, m in DYNAMICS) + "; bar heights grow with the volume.",
            "- Tempo (about, BPM): " + ", ".join(f"{t} {lo}-{hi} ({m})" for t, m, lo, hi in TEMPOS) + "; bars are placed on a 40-200 BPM scale.", "",
            "## Quiz", "",
            "All answers are computed from the data above by `gen.py` and recomputed from a second, separately typed table by `gen.py --check`.",
            f"- {NQ} questions, {QUIZ_POINTS} points. Q1 beat, Q3 melody and Q4 harmony from the element clues; Q2 note-value sum (2 + 1 + 1 = 4); Q5 count of A sections in AABA ({FORMS[0].count('A')}); Q6 a sound family; Q7 loudest dynamic; Q8 fastest of four tempos by BPM; Q9 matching four clues to elements; Q10 order four tempos from slowest to fastest.", ""]
    return "\n".join(out)


def tpt_json():
    return {"price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media", "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS,
            "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
            "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png", "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"}}


def verify_data():
    errs = []
    for b in RHYTHM_BARS:
        if sum(NOTE_BEATS[k] for k in b) != TIME_SIG[0]:
            errs.append(f"rhythm bar {b} does not add up to {TIME_SIG[0]}")
    for b in MELODY_BARS:
        if sum(NOTE_BEATS[k] for _, k in b) != TIME_SIG[0]:
            errs.append(f"melody bar {b} does not add up to {TIME_SIG[0]}")
    if len({e["key"] for e in EL}) != NPOST:
        errs.append("duplicate keys")
    return errs


def build():
    os.makedirs(BUILD, exist_ok=True)
    problems = verify_data()
    if problems:
        sys.exit("data check failed: " + "; ".join(problems))
    full = write("resource.html", html_doc(all_pages(False), TITLE))
    shot = write("shots.html", html_doc(all_pages(True), "Preview shots"))
    render([{"html": full, "pdf": PDF}, {"html": shot, "pdf": os.path.join(BUILD, "shots.pdf")}])
    from pypdf import PdfReader, PdfWriter
    rd = PdfReader(os.path.join(BUILD, "shots.pdf"))
    wr = PdfWriter()
    for k in PREVIEW_ORDER:
        wr.add_page(rd.pages[SHOT_PAGES[k] - 1])
    with open(PREVIEW_PDF, "wb") as f:
        wr.write(f)
    for k, n in SHOT_PAGES.items():
        subprocess.run(["pdftoppm", "-png", "-r", "150", "-f", str(n), "-l", str(n), "-singlefile", os.path.join(BUILD, "shots.pdf"), os.path.join(BUILD, f"shot-{k}")], check=True)
        subprocess.run(["pdftoppm", "-png", "-r", "150", "-f", str(n), "-l", str(n), "-singlefile", PDF, os.path.join(BUILD, f"res-{k}")], check=True)
    sq = [write("cover.html", cover_square())] + [write(f"p{i}.html", h) for i, h in enumerate(square_pages(), 1)]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(), f, indent=2)
        f.write("\n")
    with open(QA_MD, "w") as f:
        f.write(qa_md())
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json, QA.md")


# ------------------------------------------------------------------ checks
# Separately typed tables. The check compares the rendered drawings with these, not with the generator's variables.
EXPECT_ELEMENTS = ["Beat", "Rhythm", "Melody", "Harmony", "Form", "Timbre", "Dynamics", "Tempo"]
EXPECT_BEATS = {"w": 4, "h": 2, "q": 1, "e": 0.5}
EXPECT_HEADCP = {"w": 0xE0A2, "h": 0xE0A3, "q": 0xE0A4, "e": 0xE0A4}
EXPECT_STEP = {"C4": -2, "D4": -1, "E4": 0, "F4": 1, "G4": 2, "A4": 3, "B4": 4, "C5": 5, "D5": 6}   # half-spaces above the bottom line (E4), typed by hand
EXPECT_TRIADS = {"C major": ["C4", "E4", "G4"], "F major": ["F4", "A4", "C5"], "G major": ["G4", "B4", "D5"]}
EXPECT_FAMILIES = ["Strings", "Woodwinds", "Brass", "Percussion", "Voice"]
EXPECT_DYN = ["pp", "p", "mp", "mf", "f", "ff"]
EXPECT_DYN_CP = {"pp": 0xE52B, "p": 0xE520, "mp": 0xE52C, "mf": 0xE52D, "f": 0xE522, "ff": 0xE52F}
EXPECT_TEMPO = {"largo": (40, 60), "adagio": (66, 76), "andante": (76, 108), "moderato": (108, 120), "allegro": (120, 156), "presto": (168, 200)}
EXPECT_CLUE_EL = {"the steady pulse": "beat", "the tune": "melody", "how loud or soft": "dynamics", "the order of sections": "form"}

INSPECT_JS = r"""
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const out = {};
  for (const f of process.argv.slice(2)) {
    const p = await b.newPage({ viewport: { width: 816, height: 1056 } });
    await p.goto(url.pathToFileURL(f).href, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    out[f.split('/').pop()] = await p.evaluate(() => {
      const T = el => el ? el.innerText.replace(/\s+/g, ' ').trim() : '';
      const A = (sel, fn) => [...document.querySelectorAll(sel)].map(fn);
      const A2 = (l, fn) => [...l].map(fn);
      const pageNo = el => { const pg = el.closest('.page'); return pg ? +pg.dataset.page : 0; };
      const d = {};
      d.pages = A('.page', pg => ({ n: +pg.dataset.page, kind: pg.dataset.kind, name: pg.dataset.name, wms: pg.querySelectorAll('.wm').length, imgs: pg.querySelectorAll('img').length }));
      d.els = A('[data-el]', e => ({ n: pageNo(e), key: e.dataset.el, name: T(e.querySelector('[data-name]')), text: T(e),
        def: T(e.querySelector('.def p')), one: T(e.querySelector('.one p')), listen: T(e.querySelector('.listen p')), cap: T(e.querySelector('.dcap')),
        words: A2(e.querySelectorAll('[data-word]'), w => T(w)), svgs: e.querySelectorAll('svg').length, imgs: e.querySelectorAll('img').length,
        fams: A2(e.querySelectorAll('[data-family]'), x => x.dataset.family) }));
      d.svgs = A('svg[data-draw]', s => ({ kind: s.dataset.draw, mini: +s.dataset.mini, page: pageNo(s),
        els: [...s.querySelectorAll('*')].map(e => ({ tag: e.tagName, cls: e.getAttribute('class') || '', a: Object.fromEntries([...e.attributes].map(a => [a.name, a.value])), txt: e.tagName === 'text' ? e.textContent : '' })) }));
      d.glance = A('[data-glance]', e => ({ key: e.dataset.glance, text: T(e), minis: e.querySelectorAll('svg[data-mini="1"]').length, fam: e.querySelectorAll('.minifam span').length }));
      d.cards = A('[data-card]', e => ({ key: e.dataset.card, text: T(e) }));
      d.acts = A('[data-act]', e => ({ key: e.dataset.act, text: T(e) }));
      d.qs = A('[data-qn]', e => ({ n: +e.dataset.qn, type: e.dataset.qtype, text: T(e.querySelector('.qh span:nth-child(2)')), page: pageNo(e),
        opts: A2(e.querySelectorAll('[data-opt]'), o => ({ l: o.dataset.opt, val: o.dataset.val, txt: T(o).replace(/^[A-D]\s*/, '') })),
        items: A2(e.querySelectorAll('[data-item]'), o => ({ k: o.dataset.item, blanks: o.querySelectorAll('.bk').length, txt: T(o) })),
        letters: A2(e.querySelectorAll('[data-letter]'), o => ({ l: o.dataset.letter, val: o.dataset.val })), pts: T(e.querySelector('.pt1')) }));
      d.keys = A('[data-keyq]', e => ({ n: +e.dataset.keyq, answer: e.dataset.answer || '', seq: e.dataset.seq || '', page: pageNo(e),
        items: A2(e.querySelectorAll('[data-keyitem]'), o => ({ k: o.dataset.keyitem, a: o.dataset.answer })), txt: T(e) }));
      d.refs = A('[data-ref]', e => ({ page: pageNo(e), kind: e.dataset.ref, n: +e.dataset.n, kind2: e.dataset.ref2 || '', n2: +(e.dataset.n2 || 0), txt: T(e) }));
      d.pagetext = A('.page', pg => { const c = pg.cloneNode(true); c.querySelectorAll('.foot,.wm').forEach(x => x.remove()); return c.innerText.replace(/\s+/g, ' ').trim(); });
      const res = []; d.gaps = [];
      document.querySelectorAll('.page').forEach((pg, i) => {
        const n = i + 1, pr = pg.getBoundingClientRect();
        const ft = pg.querySelector('.foot');
        const ftop = ft ? ft.getBoundingClientRect().top : pr.bottom;
        if (pg.scrollHeight > pg.clientHeight + 1) res.push(`page ${n}: content overflows the page`);
        let low = 0; const boxes = [];
        pg.querySelectorAll('.blk, .doc p, .doc li, .doc h2').forEach(el => {
          if (ft && ft.contains(el)) return;
          const r = el.getBoundingClientRect();
          if (r.height === 0) return;
          low = Math.max(low, r.bottom);
          if (r.bottom > ftop - 9) res.push(`page ${n}: ${el.tagName}.${el.className} bottom ${(r.bottom - ftop).toFixed(1)}px vs footer rule (needs <= -9)`);
          if (r.right > pr.right - 0.35 * 96 + 0.5 || r.left < pr.left + 0.35 * 96 - 0.5) res.push(`page ${n}: ${el.tagName}.${el.className} too close to the page edge`);
          if (el.matches('.blk')) boxes.push([el, r]);
        });
        for (let a = 0; a < boxes.length; a++) for (let c = a + 1; c < boxes.length; c++) {
          const A1 = boxes[a][1], C1 = boxes[c][1];
          if (boxes[a][0].contains(boxes[c][0]) || boxes[c][0].contains(boxes[a][0])) continue;
          if (pg.classList.contains('doc')) continue;
          const gx = Math.max(A1.left, C1.left) - Math.min(A1.right, C1.right);
          const gy = Math.max(A1.top, C1.top) - Math.min(A1.bottom, C1.bottom);
          if (gx < 0 && gy < -1) res.push(`page ${n}: ${boxes[a][0].className} and ${boxes[c][0].className} overlap`);
        }
        d.gaps.push(Math.round(ftop - low));
        pg.querySelectorAll('.nm, .def p, .one p, .listen p, .wd, .wd b, .wd span, .dcap, .gc p, .gc b, .cn, .cd p, .cd .cw, .lstrip, .cchip b, .ctitle .b, .ctitle .a, td, th, .q .op, .q .it, .kq p, .tag .lv, .fam .fr p, .fam .fr b').forEach(el => {
          if (el.scrollWidth > el.clientWidth + 2 && getComputedStyle(el).display !== 'inline') res.push(`page ${n}: text clipped horizontally in ${el.tagName}.${el.className} ${el.innerText.slice(0, 30)}`);
          const range = document.createRange(); range.selectNodeContents(el);
          for (const rc of range.getClientRects()) if (rc.left < pr.left + 0.35 * 96 || rc.right > pr.right - 0.35 * 96) { res.push(`page ${n}: text reaches the page edge in ${el.className}`); break; }
        });
        pg.querySelectorAll('.def, .one, .listen, .wd, .gc, .cd, .fr, .fam, .cchip').forEach(el => {
          if (el.scrollHeight > el.clientHeight + 2) res.push(`page ${n}: text clipped vertically in ${el.className}`);
        });
        pg.querySelectorAll('svg[data-draw]').forEach(sv => {
          if (sv.dataset.mini === '1') return;
          const sr = sv.getBoundingClientRect();
          const ts = [...sv.querySelectorAll('text.lab')].filter(t => t.getBoundingClientRect().width > 0);
          const rs = ts.map(t => { const r = t.getBoundingClientRect(); const ins = r.height * 0.22; return { left: r.left, right: r.right, top: r.top + ins, bottom: r.bottom - ins }; });
          ts.forEach((t, k) => {
            const r = rs[k];
            if (r.left < sr.left + 3 || r.right > sr.right - 3 || r.top < sr.top + 2 || r.bottom > sr.bottom - 2) res.push(`page ${n}: label '${t.textContent}' leaves its drawing box`);
            for (let m = k + 1; m < ts.length; m++) {
              const q = rs[m];
              if (r.left < q.right - 1 && q.left < r.right - 1 && r.top < q.bottom - 1 && q.top < r.bottom - 1) res.push(`page ${n}: labels '${t.textContent}' and '${ts[m].textContent}' overlap`);
            }
          });
        });
      });
      d.layout = res;
      const cov = document.querySelector('[data-cover]');
      if (cov) {
        const ribs = A('[data-rib]', r => r.getBoundingClientRect());
        const title = document.querySelector('[data-title]').getBoundingClientRect();
        const panel = document.querySelector('.panel2').getBoundingClientRect();
        const shot = document.querySelector('.panel2 .shot').getBoundingClientRect();
        const chips = document.querySelector('.chipg').getBoundingClientRect();
        d.cover = { ribBottom: Math.max(...ribs.map(r => r.bottom)), titleTop: title.top, ribTops: ribs.map(r => r.top), panel: [panel.top, panel.bottom], shot: [shot.top, shot.bottom, shot.left, shot.right], chips: [chips.left, chips.right, chips.top, chips.bottom] };
      }
      return d;
    });
    await p.close();
  }
  await b.close();
  console.log(JSON.stringify(out));
})().catch(e => { console.error(e); process.exit(1); });
"""


def inspect_html(files):
    js = os.path.join(BUILD, "inspect.js")
    with open(js, "w") as f:
        f.write(INSPECT_JS)
    r = subprocess.run(["node", js, *files], capture_output=True, text=True, env=node_env())
    if r.returncode != 0:
        sys.exit(f"inspect failed: {r.stderr[-600:]}")
    return json.loads(r.stdout.strip().splitlines()[-1])


UK_SPELLINGS = ["practise", "colour", "favourite", "centre", "metre", "recognise", "organise", "behaviour", "neighbour", "programme", "theatre", "licence"]
QA_WORDS = ["recomputed", "--check", "checked by hand", "handmade", "hand-checked", "classroom-tested", "verified by", "inspector", "QA"]
SEASONAL = r"winter|snow|holiday|christmas|\bfall\b|autumn|halloween|new year|thanksgiving|december|valentine"


def count_claims(text, where):
    errs = []
    for m in re.finditer(r"(\d+)[ -](elements?|printable elements of music posters?|posters?)\b", text):
        if int(m.group(1)) not in (NPOST, 1):
            errs.append(f"{where}: claims '{m.group(0)}', expected {NPOST}")
    for m in re.finditer(r"(\d+)[ -](questions?)\b", text):
        if int(m.group(1)) not in (NQ, 1):
            errs.append(f"{where}: claims '{m.group(0)}', expected {NQ}")
    for m in re.finditer(r"(\d+) points in all", text):
        if int(m.group(1)) != QUIZ_POINTS:
            errs.append(f"{where}: claims '{m.group(0)}', expected {QUIZ_POINTS}")
    for m in re.finditer(r"(\d+) pages", text):
        if int(m.group(1)) not in (TOTAL_PAGES, NPOST, 2, 1, 4):
            errs.append(f"{where}: claims '{m.group(0)}'")
    return errs


def num(a, k, default=0.0):
    return float(a.get(k, default))


def has(e, c):
    return c in e["cls"].split()


def verify_drawings(d):
    errs = []
    full = {s["kind"]: s for s in d["svgs"] if not s["mini"]}
    mini = {s["kind"] for s in d["svgs"] if s["mini"]}
    for k in ("beat", "rhythm", "melody", "harmony", "form", "dynamics", "tempo"):
        if k not in full:
            errs.append(f"drawing missing: {k}")
        if k not in mini:
            errs.append(f"at-a-glance mini drawing missing: {k}")
    if errs:
        return errs
    # ---- beat: evenly spaced circles, strong beat first of each measure
    cs = [e["a"] for e in full["beat"]["els"] if e["tag"] == "circle"]
    xs = [num(c, "cx") for c in cs]
    if len(cs) != 8:
        errs.append(f"beat: {len(cs)} circles, expected 8")
    gaps = {round(b - a, 2) for a, b in zip(xs, xs[1:])}
    if len(gaps) != 1:
        errs.append(f"beat: circles are not evenly spaced ({sorted(gaps)})")
    if len({c["cy"] for c in cs}) != 1 or len({c["r"] for c in cs}) != 1:
        errs.append("beat: circles differ in height or size")
    for i, c in enumerate(cs):
        if int(c["data-count"]) != i % 4 + 1 or (int(c["data-strong"]) == 1) != (i % 4 == 0):
            errs.append(f"beat: circle {i} has the wrong count or accent")
    cnt = [e["txt"] for e in full["beat"]["els"] if has(e, "cnt")]
    if cnt != ["1", "2", "3", "4", "1", "2", "3", "4"]:
        errs.append(f"beat: counts are {cnt}")
    # ---- rhythm: one line, 4/4, bar sums, note shapes, stems
    r = full["rhythm"]["els"]
    line_y = [num(e["a"], "y1") for e in r if has(e, "sl")]
    if len(line_y) != 1:
        errs.append("rhythm: needs exactly one staff line")
    ly = line_y[0] if line_y else 0
    ts = [int(e["a"]["data-cp"], 16) for e in r if e["tag"] == "text" and has(e, "ts")]
    if ts != [0xE080 + 4, 0xE080 + 4]:
        errs.append(f"rhythm: time signature glyphs {ts}")
    sums = {}
    cur = None
    notes = []
    for e in r:
        if e["tag"] == "g" and has(e, "nt"):
            cur = dict(kind=e["a"]["data-kind"], bar=int(e["a"]["data-bar"]), beats=float(e["a"]["data-beats"]), pair=has(e, "pair"), heads=[], stems=[], beams=0)
            notes.append(cur)
        elif cur is not None and e["tag"] == "text" and (has(e, "head") or has(e, "rest")):
            cur["heads"].append(e)
        elif cur is not None and e["tag"] == "line" and has(e, "stem"):
            cur["stems"].append(e)
        elif cur is not None and e["tag"] == "rect" and has(e, "beam"):
            cur["beams"] += 1
    for nte in notes:
        k = nte["kind"]
        sums.setdefault(nte["bar"], 0)
        if nte["pair"]:
            if len(nte["heads"]) != 2 or len(nte["stems"]) != 2 or nte["beams"] != 1 or nte["beats"] != 1:
                errs.append("rhythm: an eighth-note pair needs 2 heads, 2 stems, 1 beam and 1 beat")
                continue
            for h in nte["heads"]:
                if int(h["a"]["data-cp"], 16) != EXPECT_HEADCP["e"] or abs(num(h["a"], "y") - ly) > 0.05:
                    errs.append("rhythm: eighth head glyph or position wrong")
            for h, st in zip(nte["heads"], nte["stems"]):
                want = num(h["a"], "x") + 1.18 * S - 0.13 * S / 2
                if abs(num(st["a"], "x1") - want) > 0.3 or st["a"]["data-dir"] != "up" or num(st["a"], "y2") >= ly:
                    errs.append("rhythm: eighth stem is not on the right edge of its head, pointing up")
            if num(nte["stems"][0]["a"], "x1") >= num(nte["stems"][1]["a"], "x1"):
                errs.append("rhythm: eighth stems out of order")
            sums[nte["bar"]] += 2 * EXPECT_BEATS["e"]
            continue
        if k == "r":
            if len(nte["heads"]) != 1 or int(nte["heads"][0]["a"]["data-cp"], 16) != 0xE4E5 or nte["beats"] != 1:
                errs.append("rhythm: quarter rest glyph wrong")
            sums[nte["bar"]] += 1
            continue
        h = nte["heads"][0]
        if int(h["a"]["data-cp"], 16) != EXPECT_HEADCP[k] or abs(num(h["a"], "y") - ly) > 0.05:
            errs.append(f"rhythm: {k} head glyph or position wrong")
        if nte["beats"] != EXPECT_BEATS[k]:
            errs.append(f"rhythm: {k} labelled {nte['beats']} beats")
        if k == "w":
            if nte["stems"]:
                errs.append("rhythm: a whole note must not have a stem")
        elif len(nte["stems"]) != 1:
            errs.append(f"rhythm: {k} needs one stem")
        else:
            st = nte["stems"][0]["a"]
            want = num(h["a"], "x") + 1.18 * S - 0.13 * S / 2
            if abs(num(st, "x1") - want) > 0.3 or st["data-dir"] != "up" or num(st, "y2") >= ly:
                errs.append(f"rhythm: {k} stem is not attached to the right edge of the head, going up")
        sums[nte["bar"]] += EXPECT_BEATS[k]
    if sorted(sums) != [0, 1, 2] or any(v != 4 for v in sums.values()):
        errs.append(f"rhythm: bar sums {sums}, every bar must be 4")
    for e in [e for e in r if has(e, "sum")]:
        b = int(e["a"]["data-bar"])
        if b not in sums or float(e["a"]["data-sum"]) != sums[b] or not e["txt"].endswith("= 4 beats"):
            errs.append(f"rhythm: printed bar sum '{e['txt']}' differs from the notes")
    if len([e for e in r if has(e, "barline")]) < 4:
        errs.append("rhythm: barlines missing")
    # ---- melody and harmony on a five-line staff
    for kind in ("melody", "harmony"):
        els = full[kind]["els"]
        sl = sorted([(int(e["a"]["data-line"]), num(e["a"], "y1")) for e in els if has(e, "sl")])
        if [a for a, _ in sl] != [1, 2, 3, 4, 5]:
            errs.append(f"{kind}: five staff lines needed")
            continue
        ys = [y for _, y in sl]
        sp = {round(a - b, 2) for a, b in zip(ys, ys[1:])}
        if sp != {float(S)}:
            errs.append(f"{kind}: staff spacing {sp}")
        yb, mid = ys[0], ys[2]
        gcl = [e for e in els if has(e, "clef")]
        if len(gcl) != 1 or int(gcl[0]["a"]["data-cp"], 16) != 0xE050 or abs(num(gcl[0]["a"], "y") - (yb - S)) > 0.05:
            errs.append(f"{kind}: treble clef must sit on the G line (second line)")
        cur = None
        nts = []
        for e in els:
            if e["tag"] == "g" and has(e, "nt"):
                cur = dict(pitch=e["a"]["data-pitch"], kind=e["a"]["data-kind"], bar=int(e["a"]["data-bar"]), head=None, stem=None, ledgers=[])
                nts.append(cur)
            elif cur and e["tag"] == "text" and has(e, "head"):
                cur["head"] = e
            elif cur and e["tag"] == "line" and has(e, "stem"):
                cur["stem"] = e
            elif cur and e["tag"] == "line" and has(e, "led"):
                cur["ledgers"].append(e)
        for nt in nts:
            p = nt["pitch"]
            st = EXPECT_STEP[p]
            h = nt["head"]
            if h is None or abs(num(h["a"], "y") - (yb - st * S / 2)) > 0.05:
                errs.append(f"{kind}: {p} is not at the right staff position")
                continue
            if int(h["a"]["data-cp"], 16) != EXPECT_HEADCP[nt["kind"]]:
                errs.append(f"{kind}: {p} head glyph")
            want_led = []
            if st <= -2:
                want_led = [yb - ls * S / 2 for ls in range(-2, st - 1, -2)]
            if st >= 10:
                want_led = [yb - ls * S / 2 for ls in range(10, st + 1, 2)]
            got = sorted(num(l["a"], "y1") for l in nt["ledgers"])
            if sorted(want_led) != got:
                errs.append(f"{kind}: ledger lines for {p}: {got}, want {sorted(want_led)}")
            for l in nt["ledgers"]:
                if not (num(l["a"], "x1") < num(h["a"], "x") and num(l["a"], "x2") > num(h["a"], "x") + 1.0 * S):
                    errs.append(f"{kind}: ledger line for {p} does not span its head")
            y = num(h["a"], "y")
            if nt["kind"] == "w":
                if nt["stem"]:
                    errs.append(f"{kind}: whole note {p} has a stem")
                continue
            s_ = nt["stem"]
            if not s_:
                errs.append(f"{kind}: {p} has no stem")
                continue
            s = s_["a"]
            if y <= mid + 0.05:          # on or above the middle line: stem down, on the left edge
                ok = s["data-dir"] == "down" and abs(num(s, "x1") - (num(h["a"], "x") + 0.13 * S / 2)) < 0.3 and num(s, "y2") > y
            else:
                ok = s["data-dir"] == "up" and abs(num(s, "x1") - (num(h["a"], "x") + 1.18 * S - 0.13 * S / 2)) < 0.3 and num(s, "y2") < y
            if not ok:
                errs.append(f"{kind}: stem of {p} is on the wrong side or direction")
            if abs(abs(num(s, "y2") - y) - 3.5 * S) > 0.6:
                errs.append(f"{kind}: stem of {p} is not one octave long")
        if kind == "melody":
            bars = {}
            for nt in nts:
                bars[nt["bar"]] = bars.get(nt["bar"], 0) + EXPECT_BEATS[nt["kind"]]
            if sorted(bars) != [0, 1] or any(v != 4 for v in bars.values()):
                errs.append(f"melody: bar sums {bars}")
            pit = [n["pitch"] for n in nts]
            steps = [EXPECT_STEP[p] for p in pit]
            pk = steps.index(max(steps))
            if len(pit) != 7 or not (0 < pk < len(steps) - 1 and steps[0] < steps[pk] > steps[-1]):
                errs.append("melody: must have 7 notes that rise and then fall")
            xs2 = [num(n["head"]["a"], "x") for n in nts if n["head"]]
            if xs2 != sorted(xs2) or len(set(xs2)) != len(xs2):
                errs.append("melody: notes are not left to right")
            letters = [e["txt"] for e in els if has(e, "nname")]
            if letters != [p[0] for p in pit]:
                errs.append(f"melody: note names {letters} differ from the notes {pit}")
            if not any(n["ledgers"] for n in nts if n["pitch"] == "C4"):
                errs.append("melody: C4 needs its ledger line")
        else:
            seq = []
            ch = None
            for e in els:
                if e["tag"] == "g" and has(e, "chord"):
                    ch = dict(name=e["a"]["data-chord"], notes=[])
                    seq.append(ch)
                elif ch is not None and e["tag"] == "g" and has(e, "nt"):
                    ch["notes"].append(e["a"]["data-pitch"])
            if len(seq) != 3:
                errs.append("harmony: expected 3 chords")
            for c in seq:
                if EXPECT_TRIADS.get(c["name"]) != c["notes"]:
                    errs.append(f"harmony: chord {c['name']} has notes {c['notes']}")
            idx = 0
            for c in seq:
                heads = nts[idx:idx + 3]
                idx += 3
                if len({num(h["head"]["a"], "x") for h in heads}) != 1:
                    errs.append(f"harmony: {c['name']} notes are not stacked at one x")
                st = [EXPECT_STEP[h["pitch"]] for h in heads]
                if [b - a for a, b in zip(st, st[1:])] != [2, 2]:
                    errs.append(f"harmony: {c['name']} is not a triad of stacked thirds")
            if not any(n["ledgers"] for n in nts if n["pitch"] == "C4"):
                errs.append("harmony: C4 needs a ledger line")
            names = [e["txt"] for e in els if has(e, "lab") and " – " in e["txt"]]
            if names != ["C – E – G", "F – A – C", "G – B – D"]:
                errs.append(f"harmony: letters under the chords are {names}")
    # ---- form
    blocks = [e["a"] for e in full["form"]["els"] if e["tag"] == "rect" and has(e, "blk2")]
    for fi, want in enumerate(("AABA", "ABA")):
        row = sorted([b for b in blocks if b["data-form"] == str(fi)], key=lambda b: int(b["data-i"]))
        if "".join(b["data-letter"] for b in row) != want:
            errs.append(f"form: row {fi} reads {''.join(b['data-letter'] for b in row)}, expected {want}")
        fills = {}
        for b in row:
            fills.setdefault(b["data-letter"], set()).add(b["fill"])
        if any(len(v) != 1 for v in fills.values()) or len({next(iter(v)) for v in fills.values()}) != len(fills):
            errs.append(f"form: row {fi} colors do not match the letters")
        if len({b["width"] for b in row}) != 1:
            errs.append("form: blocks differ in width")
    letters_shown = "".join(e["txt"] for e in full["form"]["els"] if has(e, "bl"))
    if letters_shown != "AABAABA":
        errs.append(f"form: block letters read {letters_shown}")
    # ---- dynamics
    dyn = [e["a"] for e in full["dynamics"]["els"] if e["tag"] == "text" and has(e, "dyn")]
    if [x["data-sym"] for x in dyn] != EXPECT_DYN or [int(x["data-cp"], 16) for x in dyn] != [EXPECT_DYN_CP[s] for s in EXPECT_DYN]:
        errs.append("dynamics: symbols out of order or wrong glyphs")
    bars = [e["a"] for e in full["dynamics"]["els"] if e["tag"] == "rect" and has(e, "dbar")]
    hs = [num(b, "height") for b in bars]
    if [b["data-sym"] for b in bars] != EXPECT_DYN or hs != sorted(hs) or len(set(hs)) != 6 or any(abs(num(b, "height") - float(b["data-h"])) > 0.01 for b in bars):
        errs.append(f"dynamics: bars do not grow with the volume ({hs})")
    if len({round(num(b, 'y') + num(b, 'height'), 2) for b in bars}) != 1:
        errs.append("dynamics: bars do not share a baseline")
    names = [e["txt"] for e in full["dynamics"]["els"] if has(e, "dn")]
    if names != ["pianissimo", "piano", "mezzo piano", "mezzo forte", "forte", "fortissimo"]:
        errs.append(f"dynamics: names {names}")
    # ---- tempo
    tb = [e["a"] for e in full["tempo"]["els"] if e["tag"] == "rect" and has(e, "tbar")]
    if [b["data-term"] for b in tb] != list(EXPECT_TEMPO):
        errs.append("tempo: terms out of order")
    if [num(b, "x") for b in tb] != sorted(num(b, "x") for b in tb):
        errs.append("tempo: bars are not ordered slow to fast")
    ticks = {int(e["a"]["data-bpm"]): num(e["a"], "x1") for e in full["tempo"]["els"] if e["tag"] == "line" and has(e, "tk")}
    t40, t200 = ticks[40], ticks[200]
    for b in tb:
        lo, hi = EXPECT_TEMPO[b["data-term"]]
        if (int(b["data-lo"]), int(b["data-hi"])) != (lo, hi):
            errs.append(f"tempo: {b['data-term']} range {b['data-lo']}-{b['data-hi']}, expected {lo}-{hi}")
        want_x = t40 + (lo - 40) / 160 * (t200 - t40)
        want_w = (hi - lo) / 160 * (t200 - t40)
        if abs(num(b, "x") - want_x) > 0.1 or abs(num(b, "width") - want_w) > 0.1:
            errs.append(f"tempo: bar for {b['data-term']} is not at its BPM position")
    for t in (80, 120, 160):
        if abs(ticks[t] - (t40 + (t - 40) / 160 * (t200 - t40))) > 0.1:
            errs.append(f"tempo: tick {t} misplaced")
    tl = {e["a"]["data-term"]: e["txt"] for e in full["tempo"]["els"] if has(e, "tl")}
    for term, (lo, hi) in EXPECT_TEMPO.items():
        if tl.get(term) != f"about {lo}–{hi}":
            errs.append(f"tempo: label for {term} is '{tl.get(term)}'")
    return errs


def verify_content(d):
    errs = []
    if [e["name"] for e in EL] != EXPECT_ELEMENTS:
        errs.append("element table differs from the expected list")
    if {t[0]: (t[2], t[3]) for t in TEMPOS} != EXPECT_TEMPO:
        errs.append("tempo table differs from the expected table")
    if [x[0] for x in DYNAMICS] != EXPECT_DYN:
        errs.append("dynamics table differs")
    if [f[0] for f in FAMILIES] != EXPECT_FAMILIES:
        errs.append("family table differs")
    els = d["els"]
    if len(els) != 8:
        errs.append(f"expected 8 posters, found {len(els)}")
    for i, p in enumerate(els):
        name = EXPECT_ELEMENTS[i] if i < 8 else "?"
        if not p["name"].lower().startswith(name.lower()) or p["n"] != PAGEOF[f"poster{i + 1}"]:
            errs.append(f"poster {i + 1}: is '{p['name']}' on page {p['n']}, expected {name}")
        if not (20 < len(p["def"]) < 260) or not p["one"] or not p["listen"]:
            errs.append(f"poster {i + 1}: needs a definition, an in-one-sentence line and a listen-and-feel line")
        low = p["text"].lower()
        for need in ("what it is", "in one sentence", "listen and feel", "words to know"):
            if need not in low:
                errs.append(f"poster {i + 1}: missing section '{need}'")
        if len(p["words"]) != 4:
            errs.append(f"poster {i + 1}: needs 4 words to know")
        if len(p["one"].split()) > 22:
            errs.append(f"poster {i + 1}: the one-sentence line is too long")
        if name == "Timbre":
            if p["svgs"] or p["imgs"]:
                errs.append("timbre: no drawing or picture is allowed, words only")
            if p["fams"] != EXPECT_FAMILIES:
                errs.append(f"timbre: families {p['fams']}")
        elif p["svgs"] != 1 or p["imgs"]:
            errs.append(f"poster {i + 1}: needs exactly one drawn svg and no pictures")
    for pg in d["pages"]:
        if pg["imgs"]:
            errs.append(f"page {pg['n']} contains a picture file; the product is drawn in code only")
    errs += verify_drawings(d)
    if [g["key"] for g in d["glance"]] != [e["key"] for e in EL] or any((g["minis"] != 1 and g["key"] != "timbre") or (g["key"] == "timbre" and g["fam"] != 5) for g in d["glance"]):
        errs.append("glance page: needs the eight elements in order, each with a mini drawing")
    for g, e in zip(d["glance"], EXPECT_ELEMENTS):
        if e.lower() not in g["text"].lower():
            errs.append(f"glance page: card {e} text")
    if [c["key"] for c in d["cards"]] != [e["key"] for e in EL] or [c["key"] for c in d["acts"]] != [e["key"] for e in EL]:
        errs.append("reference or activity cards: eight cards in order needed")
    # ---- quiz recomputed from typed tables
    qs = {q["n"]: q for q in d["qs"]}
    keys = {k["n"]: k for k in d["keys"]}
    if sorted(qs) != list(range(1, NQ + 1)) or sorted(keys) != list(range(1, NQ + 1)):
        errs.append(f"quiz/key question numbers {sorted(qs)} / {sorted(keys)}")
        return errs

    def good(n, pred):
        g = [o["l"] for o in qs[n]["opts"] if pred(o)]
        if len(g) != 1:
            errs.append(f"quiz {n}: {len(g)} correct options (must be exactly 1)")
            return
        if keys[n]["answer"] != g[0]:
            errs.append(f"quiz {n}: key says {keys[n]['answer']}, recomputed {g[0]}")
        if len(qs[n]["opts"]) != 4 or len({o["txt"] for o in qs[n]["opts"]}) != 4:
            errs.append(f"quiz {n}: needs 4 different options")
    good(1, lambda o: o["val"] == "beat")
    good(2, lambda o: int(o["val"]) == EXPECT_BEATS["h"] + 2 * EXPECT_BEATS["q"])
    good(3, lambda o: o["val"] == "melody")
    good(4, lambda o: o["val"] == "harmony")
    good(5, lambda o: int(o["val"]) == "AABA".count("A"))
    good(6, lambda o: o["txt"] in EXPECT_FAMILIES)
    good(7, lambda o: EXPECT_DYN.index(o["val"]) == max(EXPECT_DYN.index(x["val"]) for x in qs[7]["opts"]))
    good(8, lambda o: EXPECT_TEMPO[o["val"]][0] == max(EXPECT_TEMPO[x["val"]][0] for x in qs[8]["opts"]))
    if "C major" not in qs[4]["text"] or "C, E and G" not in qs[4]["text"]:
        errs.append("quiz 4: question text disagrees with the C major triad")
    if "AABA" not in qs[5]["text"]:
        errs.append("quiz 5: question text")
    if "4/4" not in qs[2]["text"]:
        errs.append("quiz 2: question text")
    q9, k9 = qs[9], keys[9]
    letters = {x["l"]: x["val"] for x in q9["letters"]}
    ans = {x["k"]: x["a"] for x in k9["items"]}
    if len(letters) != 4 or len(set(letters.values())) != 4 or len(q9["items"]) != 4:
        errs.append("quiz 9: matching must be one-to-one with 4 items and 4 letters")
    for it in q9["items"]:
        want = EXPECT_CLUE_EL.get(it["txt"].strip())
        got = [l for l, v in letters.items() if v == want]
        if want is None or len(got) != 1 or ans.get(it["k"]) != got[0]:
            errs.append(f"quiz 9: key for '{it['txt']}' is {ans.get(it['k'])}, recomputed {got}")
        if it["blanks"] != 1:
            errs.append("quiz 9: every clue needs an answer line")
    q10, k10 = qs[10], keys[10]
    items = [i["k"] for i in q10["items"]]
    want = sorted(items, key=lambda t: EXPECT_TEMPO[t][0])
    if k10["seq"] != ",".join(want) or items == want:
        errs.append(f"quiz 10: key order {k10['seq']} vs {want}, or the printed order is already sorted")
    for it in k10["items"]:
        if int(it["a"]) != want.index(it["k"]) + 1:
            errs.append(f"quiz 10: key position of {it['k']} is {it['a']}")
    if any(i["blanks"] != 1 for i in q10["items"]):
        errs.append("quiz 10: every item needs an answer line")
    if 8 + 4 + 1 != QUIZ_POINTS:
        errs.append(f"quiz points {QUIZ_POINTS}, expected 13")
    used = {keys[n]["answer"] for n in range(1, 9)}
    if len(used) < 3:
        errs.append(f"quiz: multiple-choice answers use only {sorted(used)}")
    pn = {p["kind"]: p["n"] for p in d["pages"]}
    for r in d["refs"]:
        if pn.get(r["kind"]) != r["n"]:
            errs.append(f"page {r['page']}: reference '{r['txt']}' points to {r['n']}, page is {pn.get(r['kind'])}")
        if r["kind2"] and pn.get(r["kind2"]) != r["n2"]:
            errs.append(f"page {r['page']}: reference '{r['txt']}' ends at {r['n2']}, page is {pn.get(r['kind2'])}")
    if len(d["pages"]) != TOTAL_PAGES:
        errs.append(f"resource has {len(d['pages'])} pages, expected {TOTAL_PAGES}")
    for p in d["pages"]:
        if p["name"] != PAGE_NAMES[p["kind"]]:
            errs.append(f"page {p['n']} name")
    alltext = " ".join(d["pagetext"])
    low = alltext.lower()
    for w in UK_SPELLINGS:
        if w in low:
            errs.append(f"non-US spelling: {w}")
    for w in QA_WORDS:
        if w.lower() in low.replace("q&a", ""):
            errs.append(f"internal wording on a page: {w}")
    for w in ("handmade", "hand-checked", "classroom-tested"):
        if w in low:
            errs.append(f"forbidden claim: {w}")
    if re.search(r"\bAI\b|artificial intelligence|digital and AI", alltext):
        errs.append("an AI-disclosure or AI mention appears in the product")
    if re.search(SEASONAL, low):
        errs.append("a seasonal word appears in the product")
    errs += count_claims(alltext, "pages")
    for i, pg in enumerate(d["pagetext"]):
        if len(pg) < 60:
            errs.append(f"page {i + 1} looks blank")
    return errs


def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(line.split()[0], line.split()[-5]) for line in out]


def load_json(name):
    return json.load(open(os.path.join(TPT, name)))


def verify_pixels():
    errs = []
    from PIL import Image
    out = os.path.join(BUILD, "px")
    os.makedirs(out, exist_ok=True)
    for f in os.listdir(out):
        os.remove(os.path.join(out, f))
    subprocess.run(["pdftoppm", "-png", "-r", "80", PDF, os.path.join(out, "pg")], check=True)
    files = sorted(f for f in os.listdir(out) if f.startswith("pg") and f.endswith(".png"))
    for n, f in enumerate(files, 1):
        im = Image.open(os.path.join(out, f)).convert("L")
        w, h = im.size
        m = int(0.3 * 80)
        px = im.load()
        dark = sum(1 for y in range(h) for x in list(range(0, m)) + list(range(w - m, w)) if px[x, y] < 200)
        dark += sum(1 for y in list(range(0, m)) + list(range(h - m, h)) for x in range(w) if px[x, y] < 200)
        if dark and n != 1:
            errs.append(f"PDF page {n}: {dark} printed pixels within 0.3 in of the page edge")
        if n == 1:
            top_dark = sum(1 for y in range(0, m) for x in range(w) if px[x, y] < 200)
            if top_dark:
                errs.append(f"PDF cover: {top_dark} printed pixels in the top 0.3 in")
    return errs


def verify_images(d_cover):
    errs = []
    from PIL import Image
    import numpy as np
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        name = os.path.basename(p)
        im = Image.open(p).convert("RGB")
        if im.size != (2000, 2000):
            errs.append(f"{name}: not 2000x2000")
            continue
        a = np.array(im).astype(int)
        g = a.mean(axis=2)
        if not (a[1996:, :] < 40).all():
            errs.append(f"{name}: bottom rows are not solid black")
        ytop = 2000
        while ytop > 1000 and (a[ytop - 1, 2] < 40).all():
            ytop -= 1
        if name != "cover.png":
            if (g[:ytop - 4, :6] < 235).any() or (g[:ytop - 4, -6:] < 235).any() or (g[:6, :] < 235).any():
                errs.append(f"{name}: ink touches the top, left or right edge")
            cols = np.where((g[:ytop - 4] < 235).any(axis=0))[0]
            if cols.min() < 40 or cols.max() > 1959:
                errs.append(f"{name}: content within 40px of a side edge ({cols.min()}..{cols.max()})")
            if abs(cols.min() - (1999 - cols.max())) > 70:
                errs.append(f"{name}: uneven side margins ({cols.min()} / {1999 - cols.max()})")
            gap = (g[ytop - 14:ytop - 2, ::4] < 200).sum()
            if gap > 20:
                errs.append(f"{name}: shots run into the black band")
            rows = (g[:ytop, ::8] < 200).sum(axis=1)
            run = best = 0
            for r in range(120, ytop):
                run = run + 1 if rows[r] == 0 else 0
                best = max(best, run)
            if best > 260:
                errs.append(f"{name}: blank band of {best}px")
        else:
            acc = np.array([int(ACCENT[i:i + 2], 16) for i in (1, 3, 5)])
            white = (a > 235).all(axis=2)
            isacc = np.abs(a - acc).max(axis=2) < 26
            ok = white | isacc
            for nm, sl in (("left", ok[:, :6]), ("right", ok[:, -6:])):
                bad = [y for y in range(ytop - 4) if not sl[y].all() and not (a[y, :6] < 60).all(axis=1).all() and not (a[y, -6:] < 60).all(axis=1).all()]
                bad = [y for y in bad if not ((a[y] < 60).all(axis=1).mean() > 0.95)]
                if len(bad) > 12:
                    errs.append(f"{name}: ink on the {nm} edge ({len(bad)} rows)")
            if not (a[:6] > 235).all():
                errs.append(f"{name}: ink at the top edge")
            lower = g[1170:ytop - 4]
            cols = np.where((lower < 235).any(axis=0))[0]
            if cols.min() < 60 or cols.max() > 1939:
                errs.append(f"{name}: title block within 60px of a side edge ({cols.min()}..{cols.max()})")
    if d_cover:
        c = d_cover
        gap = c["titleTop"] - c["ribBottom"]
        if gap < 40:
            errs.append(f"cover: ribbons end only {gap:.0f}px above the title text (need 40)")
        if c["shot"][0] < c["panel"][0] + 20 or c["shot"][1] > c["panel"][1] - 20:
            errs.append(f"cover: page mockup is not inside the colour panel with padding ({c['shot']} in {c['panel']})")
        if c["shot"][3] > c["chips"][0] - 12:
            errs.append("cover: page mockup touches the name chips")
        if c["chips"][1] > 1000 - 40 or c["shot"][2] < 40:
            errs.append("cover: mockup or chips within 40px of a side edge")
    return errs


def verify_files():
    errs = []
    from pypdf import PdfReader
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON, QA_MD, os.path.join(TPT, "STYLE.md"), RENDER_JS]:
        if not os.path.exists(p):
            errs.append(f"missing {os.path.relpath(p, TPT)}")
    if errs:
        return errs
    for path, want in ((PDF, TOTAL_PAGES), (PREVIEW_PDF, 4)):
        rd = PdfReader(path)
        if len(rd.pages) != want:
            errs.append(f"{os.path.basename(path)}: {len(rd.pages)} pages, expected {want}")
        for i, pg in enumerate(rd.pages):
            w, h = float(pg.mediabox.width), float(pg.mediabox.height)
            if abs(w - 612) > 1 or abs(h - 792) > 1:
                errs.append(f"{os.path.basename(path)} p{i + 1}: {w:.0f}x{h:.0f}pt, not US Letter")
        for name, emb in pdf_fonts(path):
            if emb != "yes":
                errs.append(f"{os.path.basename(path)}: font {name} not embedded")
    rd = PdfReader(PDF)
    for i, pg in enumerate(rd.pages):
        t = pg.extract_text() or ""
        if len(t.strip()) < 20:
            errs.append(f"PDF page {i + 1} looks blank")
        if "PREVIEW" in t.upper():
            errs.append(f"product PDF page {i + 1} carries a PREVIEW watermark")
    allpdf = " ".join((pg.extract_text() or "") for pg in rd.pages).replace("\n", " ")
    if f"{TOTAL_PAGES} pages" not in allpdf:
        errs.append("PDF never states its page count")
    prd = PdfReader(PREVIEW_PDF)
    want_pages = [SHOT_PAGES[k] for k in PREVIEW_ORDER]
    for i in range(4):
        t = prd.pages[i].extract_text() or ""
        if t.count("PREVIEW") != 1:
            errs.append(f"preview PDF page {i + 1}: expected exactly one PREVIEW watermark")
        if f"Page {want_pages[i]}" not in t.replace("\n", " "):
            errs.append(f"preview PDF page {i + 1} is not page {want_pages[i]} of the product")
    errs += verify_pixels()
    for h in ("cover.html", "p1.html", "p2.html", "p3.html"):
        s = open(os.path.join(BUILD, h)).read()
        txt = re.sub(r"<[^>]+>", " ", re.sub(r"<style>.*?</style>", "", s, flags=re.S))
        errs += count_claims(txt, h)
        if "PREVIEW" in s or "swm" in s:
            errs.append(f"{h}: has its own watermark layer (the page shots already carry one)")
        if "_art" in s:
            errs.append(f"{h}: references tpt/_art")
        if h != "cover.html":
            for m in re.finditer(r'src="(shot-[a-z0-9]+\.png)"', s):
                if not os.path.exists(os.path.join(BUILD, m.group(1))):
                    errs.append(f"{h}: missing {m.group(1)}")
    p1 = open(os.path.join(BUILD, "p1.html")).read()
    if len(re.findall(r'src="shot-poster\d+\.png"', p1)) != NPOST:
        errs.append(f"preview-1 does not show all {NPOST} posters")
    cov = open(os.path.join(BUILD, "cover.html")).read()
    if f"{TOTAL_PAGES} pages" not in cov or f"{NPOST} posters" not in cov or "res-poster" not in cov:
        errs.append("cover disagrees with the PDF")
    if os.path.isdir(os.path.join(HERE, "art")):
        errs.append("an art folder exists: this product is drawn in code only")
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    else:
        title = m.group(1).strip()
        if len(title) > 80:
            errs.append(f"UPLOAD.md: title is {len(title)} chars (max 80)")
        if re.search(SEASONAL, title, re.I):
            errs.append("UPLOAD.md: seasonal word in the title")
        if title != LISTING_TITLE:
            errs.append("UPLOAD.md: title differs from LISTING_TITLE")
    desc = up.split("## 2. Description")[1].split("## 3.")[0]
    for need in (f"${PRICE}", f"{TOTAL_PAGES} pages", f"{NPOST} printable elements of music posters", f"{NQ}-question quiz", f"{NQ} questions worth {QUIZ_POINTS} points",
                 "Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this", "Follow the Hudson Beat store for new music resources every week"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    if "Part of the" in up.split("## 9.")[0]:
        errs.append("UPLOAD.md claims a bundle")
    if re.search(r"\bAI\b|artificial intelligence", up):
        errs.append("UPLOAD.md mentions AI")
    if re.search("|".join(QA_WORDS[:7]), up.replace("Q&A", ""), re.I):
        errs.append("UPLOAD.md: forbidden claim or internal wording")
    errs += count_claims(up.split("## 3. Grades")[0].split("## 1. Title")[1], "UPLOAD.md")
    sec = up.split("## 5. Page count by section")[1].split("##")[0]
    nums = [int(x) for x in re.findall(r"^- (?!Total)[^\n]*: (\d+)$", sec, re.M)]
    if sum(nums) != TOTAL_PAGES:
        errs.append(f"UPLOAD.md page list sums to {sum(nums)}, PDF has {TOTAL_PAGES}")
    tot = sum(int(re.findall(r"\((?:[^()]*? )?(\d+) pages?\)", l)[-1]) for l in desc.splitlines() if l.startswith("• ") and re.search(r"\((?:[^()]*? )?(\d+) pages?\)", l))
    if tot != TOTAL_PAGES:
        errs.append(f"UPLOAD.md description bullets sum to {tot} pages, PDF has {TOTAL_PAGES}")
    for w in UK_SPELLINGS:
        if w in desc.lower():
            errs.append(f"UPLOAD.md: non-US spelling {w}")
    if not desc.strip().strip("`").strip().startswith("Do your students"):
        errs.append("description must open with the teacher's problem")
    tj = json.load(open(TPT_JSON))
    tags, subs = set(load_json("TAG-OPTIONS.json")["options"]), set(load_json("SUBJECT-OPTIONS.json"))
    if not 1 <= len(tj["tags"]) <= 6 or any(t not in tags for t in tj["tags"]):
        errs.append(f"tpt.json tags invalid: {tj['tags']}")
    if not 1 <= len(tj["subjects"]) <= 3 or any(s not in subs for s in tj["subjects"]):
        errs.append(f"tpt.json subjects invalid: {tj['subjects']}")
    if not 1 <= len(tj["grades"]) <= 4:
        errs.append("tpt.json grades must be 1-4")
    if tj.get("pages") != TOTAL_PAGES or tj["price"] != PRICE:
        errs.append("tpt.json pages or price mismatch")
    qa = open(QA_MD).read()
    if re.search(r"verdict", qa, re.I):
        errs.append("QA.md must be facts and sources only (no verdict)")
    for e in EL:
        if e["define"] not in qa:
            errs.append(f"QA.md: definition of {e['key']} missing")
    if qa.count("Source:") < NPOST * 4:
        errs.append("QA.md: every fact needs a source")
    return errs


def check():
    files = [os.path.join(BUILD, "resource.html"), os.path.join(BUILD, "shots.html"), os.path.join(BUILD, "cover.html")]
    if not all(os.path.exists(x) for x in files):
        sys.exit("build html missing: run gen.py first")
    data = inspect_html(files)
    res, shots, cov = data["resource.html"], data["shots.html"], data["cover.html"]
    errs = verify_data()
    errs += verify_content(res)
    errs += ["resource: " + e for e in res["layout"]] + ["shots: " + e for e in shots["layout"]]
    for p in shots["pages"]:
        if p["kind"] != "cover" and p["wms"] != 1:
            errs.append(f"shots: page {p['n']} has {p['wms']} watermarks, expected 1")
    for p in res["pages"]:
        if p["wms"] != 0:
            errs.append(f"resource: page {p['n']} has a watermark")
    for i in range(1, NPOST + 1):
        gap = res["gaps"][PAGEOF[f"poster{i}"] - 1]
        if gap > 70:
            errs.append(f"poster {i}: {gap}px of blank space above the footer (max 70)")
    errs += verify_files()
    errs += verify_images(cov.get("cover"))
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        sys.exit(1)
    print(f"CHECK OK: {NPOST} posters read back; beat circles evenly spaced; rhythm bars add up to 4/4 with stems on the right side of the heads; melody and triads read back from the SVG "
          f"(staff positions, ledger lines, stem sides recomputed from a typed table); AABA and ABA blocks, dynamics bars and tempo scale recomputed; {NQ} quiz questions / {QUIZ_POINTS} points "
          f"each with exactly one correct answer equal to the key; no clipped text or overlapping labels, 0.3 in clear margin on every PDF page; PDF {TOTAL_PAGES} Letter pages, preview 4 "
          f"(one watermark each), fonts embedded; cover and previews 2000x2000 with clear edges and 40px+ between ribbons and title; UPLOAD.md, QA.md and tpt.json agree; no AI line.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
