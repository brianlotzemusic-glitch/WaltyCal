#!/usr/bin/env python3
"""Music Sub Plans Emergency Folder, Grades K-5 (TpT 155): build the resource and verify it.

    python3 gen.py            build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --lowres   same, but square images at scale 1 (self-check only; --check rejects them)
    python3 gen.py --check    verify data, keys (read back from the PDF), page references, seat counts, fonts, images, layout and files

An evergreen folder a music teacher keeps ready for an emergency absence: front pages the teacher fills in (sub start page,
class schedule, two seating charts, two routines pages, plans at a glance), THREE flexible plans that each run as a short
(core steps only) or full version and come with a K-2 and a 3-5 student sheet, a filler / early-finisher page, exit tickets
for both bands, a class log and a day report for the sub to leave, answer keys and the terms page.
The sub needs no music skills, no instruments, no devices and no recordings: only a voice, hands, pencils and the pages.

Every answer key is computed from the same data as the sheets: loud/soft and fast/slow words, beats in a time (bpm x seconds / 60),
dynamics order, syllable counts (from hyphenated words), pattern continuations, body-percussion scores (claps, stomps, rests per line,
repeated halves) and the sound story (tick list, first-heard order, counts, voice) are all counted from the story and score text.
Minutes printed on each script add up to the short and full times printed on the plans-at-a-glance page. Page references are computed
from the page plan. All text, games and the story are original. Rendering uses Playwright + Chromium through ../tools/render.js.
"""
import json
import os
import re
import subprocess
import sys
import math
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "music-sub-plans-emergency-folder"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#C8442A"          # emergency red-orange: the folder's one accent (flat block on the cover, small marks inside)
TITLE = "Music Emergency Folder"
LISTING_TITLE = "Music Sub Plans K-5 Emergency Folder | 3 Plans, Seating Chart, Routines"
PRICE = "6.00"
LOW_RES = "--lowres" in sys.argv

BANNED = ("christmas", "xmas", "santa", "hanukkah", "chanukah", "kwanzaa", "halloween", "thanksgiving", "easter", "holiday",
          "advent", "nativity", "valentine", "youtube", "spotify", "netflix")

# ---------------------------------------------------------------- the three plans
PNAME = {1: "Listen & Move", 2: "Echo & Create", 3: "Music Detectives"}
PTOPIC = {1: "Steady beat, loud and soft, fast and slow", 2: "Syllable claps, body percussion and patterns",
          3: "Careful listening, sound words and a read-aloud story"}
PBEST = {1: "Energetic classes that need to move", 2: "Classes that like to make and perform", 3: "Calm, quiet days or a small room"}

# step = (minutes, core?, heading, text); PG:key is replaced by "page N" from the page plan
STEPS = {
    1: [
        (4, True, "Echo warm-up", "Say: <span class=say>“Good morning, musicians! I am your guest teacher today. Let’s warm up. Echo me!”</span> "
                                  "Say each line and let the class repeat it: <i>Ears are open. Eyes are up. Hands are still. Let’s make music!</i> "
                                  "Do it once softly and once in a strong voice (strong, never shouting)."),
        (4, True, "Find the beat", "Pat your legs in a slow, steady pulse, about one pat for each second on your watch. Say: "
                                   "<span class=say>“This steady pulse is called the <b>beat</b>. Pat with me.”</span> Switch to clapping, then to tapping "
                                   "your shoulders, without changing the speed. Stop together and hold a silent moment."),
        (8, False, "Loud and soft mirror", "Read the six phrases in Part A of the K–2 sheet (PG:p1a) one at a time. Students show LOUD with a big, wide "
                                           "motion and a strong voice, and SOFT with a tiny motion and a whisper. Mix up the order and go faster each round."),
        (10, True, "Worksheet", "Hand out the sheet: <b>K–2</b> PG:p1a, <b>3–5</b> PG:p1b. Read the directions aloud. K–2 classes: read each phrase in "
                                "Parts A and B aloud, twice. 3–5 classes work alone; finishers start the filler page (PG:fill). Answers are on PG:keys."),
        (7, False, "Freeze Beat", "Clap a steady beat while students march in place (or walk slowly around the room). When you stop clapping, everyone freezes. "
                                  "Change your speed each round: very slow, walking pace, fast. Anyone who moves simply joins the next round."),
        (2, True, "Exit ticket", "Hand out the exit tickets (K–2 PG:tix1, 3–5 PG:tix2; cut apart beforehand) and collect them at the door. "
                                 "Then line up the class the way the routines page says (PG:rout2)."),
    ],
    2: [
        (4, True, "Say it and clap it", "Say: <span class=say>“Every word is made of small parts called syllables. Clap once for each part.”</span> "
                                        "Clap and say <i>mu-sic</i> (2 claps) and <i>drum</i> (1 clap). Ask four volunteers to say their first names; "
                                        "the class claps each name’s syllables aloud."),
        (4, True, "Four body sounds", "Teach four sounds: <b>pat</b> (hands on legs), <b>clap</b>, <b>snap</b> (or rub your hands) and <b>stomp</b>. "
                                      "Do a pattern, such as pat pat clap clap, and let the class echo it. Try three more patterns of your own."),
        (10, True, "Worksheet", "Hand out the sheet: <b>K–2</b> PG:p2a, <b>3–5</b> PG:p2b. Read the directions aloud. K–2 students clap each word "
                                "in Part A before they write. Answers are on PG:keys."),
        (8, False, "Perform the score", "3–5 classes: after Part A, perform line 1 together while you count 1 to 8 aloud, then lines 2, 3 and 4. "
                                        "K–2 classes: clap the words from Part A in a row, one word for each beat."),
        (7, False, "Pass the pattern", "Students sit in a circle or in their rows. One student makes a 4-beat body pattern; everyone copies it. "
                                       "That student chooses the next leader. Keep going until everyone who wants a turn has had one."),
        (2, True, "Exit ticket", "Hand out the exit tickets (K–2 PG:tix1, 3–5 PG:tix2) and collect them at the door. "
                                 "Then line up the class the way the routines page says (PG:rout2)."),
    ],
    3: [
        (4, True, "One-minute listen", "Everyone is silent for one minute with eyes closed or down. Say: <span class=say>“Count how many different sounds you hear.”</span> "
                                       "Then ask three or four students to name one sound each."),
        (8, True, "Read the story twice", "Read “The Sound Walk” (on this page) aloud. The first time, students only listen. The second time, they use the sheet: "
                                          "K–2 tick the sounds they hear, 3–5 number the sounds in order. Read the sound words in the voice marked (LOUD or SOFT)."),
        (8, True, "Worksheet", "Hand out the sheet: <b>K–2</b> PG:p3a, <b>3–5</b> PG:p3b. Read the directions aloud. Answers are on PG:keys."),
        (8, False, "Act out the sound words", "Read the story a third time. This time the class makes each sound word with hands or voice (LOUD or SOFT, as marked) "
                                              "when you read it. Students love to be the stream, the wind and the storm."),
        (6, False, "Sound hunt", "Students whisper-list every sound they can hear in the room and write them in their notebooks or on the back of the sheet. "
                                 "Share the sounds, then ask which ones are loud and which are soft."),
        (2, True, "Exit ticket", "Hand out the exit tickets (K–2 PG:tix1, 3–5 PG:tix2) and collect them at the door. "
                                 "Then line up the class the way the routines page says (PG:rout2)."),
    ],
}
MIN_FULL = {n: sum(s[0] for s in STEPS[n]) for n in STEPS}
MIN_SHORT = {n: sum(s[0] for s in STEPS[n] if s[1]) for n in STEPS}
ALL_LO, ALL_HI = min(MIN_SHORT.values()), max(MIN_FULL.values())
GOAL = {1: "Students feel a steady beat and show whether a sound is loud or soft and a pace is fast or slow.",
        2: "Students clap syllables, follow body-percussion patterns and make a pattern of their own.",
        3: "Students listen closely to a short story and name its sounds, how often they happen and how loud they are."}
NEED = {1: "Pencils and the sheets. A watch or clock with a second hand.",
        2: "Pencils and the sheets. Nothing else: voices and hands only.",
        3: "Pencils and the sheets. The story printed on the Plan 3 script page."}

# ---------------------------------------------------------------- Plan 1 data
P1_SOUNDS = [("a whisper in the library", "SOFT"), ("a stadium crowd cheering", "LOUD"), ("snow falling", "SOFT"),
             ("a cymbal crash", "LOUD"), ("a leaf landing on the ground", "SOFT"), ("a door slamming shut", "LOUD")]
P1_PACE = [("a snail crossing the sidewalk", "SLOW"), ("a runner in a race", "FAST"), ("a sleepy walk to bed", "SLOW"), ("a jump rope game", "FAST")]
DYN = [("pp", "pianissimo", "very soft"), ("p", "piano", "soft"), ("mp", "mezzo piano", "medium soft"),
       ("mf", "mezzo forte", "medium loud"), ("f", "forte", "loud"), ("ff", "fortissimo", "very loud")]
DYN_SHOWN = [3, 0, 5, 2, 4, 1]                     # the order the sheet prints DYN in (a scramble)
BPM_Q = [(60, 10), (120, 30), (90, 20), (100, 6), (80, 15), (72, 5)]
BPM_ANS = [b * s // 60 for b, s in BPM_Q]
TEMPO = [("largo", "very slow and broad"), ("adagio", "slow"), ("andante", "walking speed"), ("moderato", "medium speed"),
         ("allegro", "fast and lively"), ("presto", "very fast")]
TEMPO_SHOWN = [4, 1, 5, 0, 3, 2]                   # printed order of the tempo words
MEAN_SHOWN = [2, 5, 0, 3, 1, 4]                    # printed order of the meanings (letters A-F)

# ---------------------------------------------------------------- Plan 2 data
P2_WORDS = ["cat", "pen-cil", "ba-na-na", "rain-bow", "but-ter-fly", "sun", "wa-ter-mel-on", "pi-a-no"]
P2_CLAPS = [len(w.split("-")) for w in P2_WORDS]
P2_PATS = [["pat", "clap"], ["clap", "clap", "stomp"], ["stomp", "pat", "clap"], ["snap", "snap", "clap", "stomp"]]
P2_SHOWN = 6                                        # items shown before the two blanks


def cont(p, i):
    return p[i % len(p)]


P2_NEXT = [[cont(p, P2_SHOWN), cont(p, P2_SHOWN + 1)] for p in P2_PATS]
SYM = {"P": "PAT", "C": "CLAP", "S": "SNAP", "T": "STOMP", "R": "shh"}
SCORE = ["PCPCPCPC", "TCCTCCTR", "SSCRSSCR", "TTPCTTPC"]
SC_CLAPS = [l.count("C") for l in SCORE]
SC_RESTS = [l.count("R") for l in SCORE]
SC_STOMPS = [l.count("T") for l in SCORE]
SC_MOST_T = SC_STOMPS.index(max(SC_STOMPS)) + 1
SC_MOST_R = SC_RESTS.index(max(SC_RESTS)) + 1
HALVES = ["PCSR", "TTCR", "PPCC"]                   # Part B: first four beats shown, class writes the same four again
HALF_ANS = [h for h in HALVES]

# ---------------------------------------------------------------- Plan 3 data: the sound story
STORY = [
    ("Mina walked down the path at dawn.", None),
    ("KNOCK, KNOCK, KNOCK went a woodpecker on an old tree.", None),
    ("Then a gust of wind came through the leaves: WHOOSH!", None),
    ("A little stream ran beside the path, and SPLASH went the stone she tossed in.", None),
    ("Near the gate, a bee flew past her ear: BUZZ, BUZZ.", None),
    ("Her boots went CRUNCH, CRUNCH on the gravel.", None),
    ("At the very end of the walk, a storm cloud rolled in far away: BOOM!", None),
    ("Mina smiled and said, “What a great sound walk!”", None),
]
STORY_TEXT = " ".join(s for s, _ in STORY)
SWORDS = ["KNOCK", "WHOOSH", "SPLASH", "BUZZ", "CRUNCH", "BOOM"]
VOICE = {"KNOCK": "SOFT", "WHOOSH": "LOUD", "SPLASH": "LOUD", "BUZZ": "SOFT", "CRUNCH": "SOFT", "BOOM": "LOUD"}
DECOYS = ["HONK", "DING"]
TICK_SHOWN = ["BOOM", "HONK", "KNOCK", "SPLASH", "DING", "BUZZ", "CRUNCH", "WHOOSH"]       # K-2 tick list, printed order
ORDER_SHOWN = ["BOOM", "BUZZ", "SPLASH", "KNOCK", "CRUNCH", "WHOOSH"]                       # 3-5 numbering list, printed order


def scount(w):
    return len(re.findall(rf"\b{w}\b", STORY_TEXT))


def first_pos(w):
    return STORY_TEXT.index(w)


S_ORDER = sorted(SWORDS, key=first_pos)
S_MOST = max(SWORDS, key=scount)
S_MOST_N = scount(S_MOST)

# ---------------------------------------------------------------- games and finishers
GAMES = [("Echo Me", "Clap a short pattern; the class claps it back. Make it longer each round."),
         ("Silent Conductor", "A student conducts the class’s clapping: hands wide = loud, close together = soft, fist = stop."),
         ("Hot and Cold Sounds", "One student leaves the room while an eraser is hidden. The class claps softly when the seeker is far away and louder as they get closer."),
         ("Name Rhythms", "Each student says their name and the class claps its syllables back. Then try two names in a row."),
         ("Freeze Beat", "March to your clapping. When you stop, everyone freezes. Vary the speed."),
         ("Sound Detective", "Eyes closed. Make a sound (keys, paper, a zipper, a pencil tap). Students whisper-guess what made it.")]
WORDS_TO_SAY = [("To get attention", "“If you can hear me, clap once. If you can hear me, clap twice.”"),
                ("To start work", "“Pencils up, eyes on me. Here is what we are doing first.”"),
                ("When it gets loud", "“Let’s use a whisper voice for the next minute. Show me a soft sound.”"),
                ("When a step ends", "“Thank you, musicians. Freeze. The next step is coming.”"),
                ("To say goodbye", "“Great listening today. Line up the way your teacher showed me.”")]
FINISH = ["Invent a new body-percussion score of 8 beats and teach it to a neighbor.",
          "Write ten words with two syllables. Clap each one.",
          "List five loud sounds and five soft sounds you know.",
          "Write a short poem about a sound. Use at least two sound words in CAPITAL LETTERS.",
          "Make a tempo ladder: write slow, medium and fast, and a thing that moves at each speed.",
          "Draw a picture of your favorite music memory and write one sentence about it."]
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




# ---------------------------------------------------------------- extra CSS
CSS_EXTRA = """
.part2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13pt; letter-spacing: .03em; margin: 11pt 0 4pt; }
.part2 span { color: ACCENT; }
.part2 small { font-family: 'Source Sans 3'; font-weight: 400; text-transform: none; font-size: 10.5pt; letter-spacing: 0; margin-left: 6pt; }
.cb { font-size: 11.5pt; margin: 0 0 6pt; line-height: 1.25; }
.opt { margin: 0 0 7pt; font-size: 11pt; line-height: 1.3; display: flex; gap: 7pt; }
.opt svg { flex: 0 0 auto; margin-top: 1pt; }
.tagc { display: inline-block; font-family: 'Oswald'; font-weight: 700; font-size: 8.5pt; letter-spacing: .08em; border-radius: 3pt; padding: 0 5pt 1pt; margin-left: 6pt; vertical-align: 1pt; }
.tagc.core { background: #000; color: #fff; }
.tagc.op { border: 1.2pt solid #000; }
table.t td.bl { height: 27pt; }
table.t td.sm { width: 54pt; text-align: center; }
.row { display: flex; align-items: center; gap: 9pt; margin: 0 0 var(--mg, 9pt); font-size: 12pt; line-height: 1.2; }
.row .nn { font-family: 'Oswald'; font-weight: 700; flex: 0 0 18pt; }
.row .tx2 { flex: 1; }
.row .ch { display: flex; gap: 4pt; font-size: 13pt; }
.row .wl { flex: 0 0 64pt; border-bottom: 1pt solid #000; height: 15pt; }
.drawbox { flex: 1; border: 1.4pt dashed #444; border-radius: 8pt; position: relative; min-height: 70pt; }
.drawbox span { position: absolute; left: 8pt; top: 4pt; font-family: 'Oswald'; font-weight: 500; font-size: 10pt; text-transform: uppercase; letter-spacing: .05em; }
.two { display: flex; gap: 12pt; flex: 1; min-height: 0; }
.scl { display: flex; align-items: center; gap: 6pt; margin: 0 0 var(--mg, 8pt); }
.scl .ln { flex: 0 0 38pt; font-family: 'Oswald'; font-weight: 700; font-size: 11pt; }
.cells { display: flex; gap: 3pt; }
.cells i { font-style: normal; width: 42pt; height: 27pt; border: 1.3pt solid #000; border-radius: 4pt; text-align: center; font-family: 'Oswald'; font-weight: 700; font-size: 11.5pt; line-height: 25pt; }
.cells i.e { background: #fff; }
.cells i.r { border-style: dashed; font-weight: 500; font-size: 10pt; }
.cells i.b4 { margin-right: 6pt; }
.answ { flex: 0 0 auto; font-size: 11pt; }
.answ b { font-family: 'Oswald'; font-weight: 700; color: ACCENT; }
.tkg { display: grid; grid-template-columns: 1fr 1fr; gap: 9pt 12pt; flex: 1; grid-auto-rows: 1fr; margin-top: 5pt; }
.tk { border: 1.6pt dashed #000; border-radius: 10pt; padding: 7pt 11pt 6pt; display: flex; flex-direction: column; min-height: 0; }
.tk .th { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; letter-spacing: .04em; margin: 0 0 4pt; }
.tk .th span { background: ACCENT; color: #fff; border-radius: 3pt; padding: 0 5pt 1pt; margin-left: 5pt; font-size: 9pt; }
.tk .qq { font-size: 11.6pt; line-height: 1.25; margin: 5pt 0 4pt; }
.tk .ln2 { height: 19pt; }
.tk .nm { display: flex; gap: 5pt; align-items: flex-end; font-size: 10.5pt; }
.tk .nm span { flex: 1; border-bottom: 1pt solid #000; height: 13pt; }
.kvg { display: grid; grid-template-columns: repeat(var(--kc, 4), 1fr); gap: 3pt 10pt; margin: 0 0 1pt; }
.kv { font-size: 9.3pt; padding: 0; border-bottom: .6pt solid #bbb; padding: 1pt 0; }
.kv b { font-family: 'Oswald'; font-weight: 700; margin-right: 4pt; }
.kv span { font-weight: 600; color: ACCENT; }
.story { border: 1.4pt solid #000; border-radius: 8pt; padding: 8pt 12pt; margin: 2pt 0 6pt; font-size: 11.4pt; line-height: 1.42; }
.story b { font-family: 'Oswald'; font-weight: 700; letter-spacing: .03em; }
.story em { font-style: normal; font-family: 'Oswald'; font-weight: 500; font-size: 8.5pt; background: #000; color: #fff; border-radius: 3pt; padding: 0 3pt 1pt; margin-left: 2pt; vertical-align: 1pt; letter-spacing: .05em; }
.story .tt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13pt; margin-bottom: 3pt; }
.seatgrid { display: grid; grid-template-columns: 22pt repeat(6, 1fr); gap: 8pt 9pt; align-items: stretch; margin: 6pt 0 4pt; }
.seat { border: 1.5pt solid #000; border-radius: 7pt; height: 0.9in; position: relative; }
.seat i { position: absolute; left: 7pt; right: 7pt; bottom: 9pt; border-bottom: 1pt solid #000; }
.rl { font-family: 'Oswald'; font-weight: 700; font-size: 13pt; display: flex; align-items: center; }
.front { background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 700; letter-spacing: .2em; font-size: 12pt; padding: 4pt 0 5pt; border-radius: 5pt; margin: 4pt 0 0; }
.cover .panel2 { width: 7.3in; background: ACCENT; border-radius: 14pt; padding: 0.26in 0.3in; display: flex; gap: 0.3in; align-items: center; }
.cover .panel2 .card { background: #fff; border-radius: 10pt; width: 4.1in; padding: 0.12in; display: flex; }
.cover .panel2 .chp { flex: 1; display: flex; flex-direction: column; gap: 7pt; }
.cover .panel2 .chp div { background: #fff; border: 1.6pt solid #000; border-radius: 16pt; font-family: 'Oswald'; font-weight: 700; font-size: 12.5pt; letter-spacing: .03em; padding: 3pt 8pt 4pt; white-space: nowrap; text-transform: uppercase; }
.cover .panel2 .chp div i { font-style: normal; display: inline-block; background: #000; color: #fff; border-radius: 50%; width: 16pt; height: 16pt; text-align: center; line-height: 16pt; font-size: 10pt; margin-right: 5pt; }
.main { padding-bottom: 8pt; }
.fl { margin: 0 0 var(--fg, 7pt); }
.cb { margin: 0 0 var(--cg, 6pt); }
.part2 { margin-top: var(--pt, 11pt); }
.sp .steps li { font-size: 12.4pt; line-height: 1.32; margin-bottom: 13pt; }
.sp3 .steps li { font-size: 11.2pt; line-height: 1.28; margin-bottom: 7pt; }
.sp .meta > div { font-size: 11.4pt; }
.p-b1 table.t td, .p-b1 table.t td.bl { padding: 2pt 5pt; height: 23pt; }
.p-b1 .row { margin-bottom: 4pt; }
.gl table.t td { padding: 4.5pt 5pt; }
.pst { --fg: 19pt; --pt: 16pt; } .pst .doc li { font-size: 12pt; }
.psc { --fg: 12pt; } .psc td.bl { height: 46pt; }
.prp { --pt: 20pt; }
.pr1 { --fg: 13pt; --cg: 10pt; --pt: 17pt; } .pr1 table.t td { padding: 5pt; }
.pr2 { --fg: 9pt; --cg: 6pt; --pt: 10pt; }
.pf { --pt: 14pt; } .pf table.t td { padding: 4pt 6pt; font-size: 10.8pt; } .pf .opt { font-size: 11.4pt; margin-bottom: 7pt; }
.pl3 { --mg: 12pt; }
.gl { --cg: 6pt; --pt: 11pt; }
.big p, .big li { font-size: 13pt !important; line-height: 1.45 !important; } .big h2 { font-size: 15pt; margin-top: 16pt; }
""".replace("ACCENT", ACCENT)
CSS = CSS + CSS_EXTRA

# ---------------------------------------------------------------- page plan
PLAN = ["cover", "teacher", "start", "sched", "seat1", "seat2", "rout1", "rout2", "glance",
        "p1s", "p1a", "p1b", "p2s", "p2a", "p2b", "p3s", "p3a", "p3b",
        "fill", "tix1", "tix2", "log", "report", "keys", "terms"]
IX = {k: i + 1 for i, k in enumerate(PLAN)}
TOTAL = len(PLAN)
PAGE_NAMES = {"start": "Sub start page", "seat1": "Seating chart: rows", "seat2": "Seating chart: risers", "rout1": "Routines: coming in",
              "glance": "Plans at a glance", "p1s": "Plan 1 script", "p2a": "Plan 2, grades K–2", "p3b": "Plan 3, grades 3–5",
              "tix1": "Exit tickets K–2", "log": "Class log", "keys": "Answer keys", "sched": "Class schedule"}


def pg(k):
    return f"page {IX[k]}"


def fill_pages(t):
    return re.sub(r"PG:(\w+)", lambda m: pg(m.group(1)), t)


def prange(a, b):
    return f"{IX[a]}–{IX[b]}"


CB = checkbox(11)
CBL = lambda t: f'<div class="cb">{CB} {t}</div>'


def lines(k, h=22):
    return "".join(f'<div class="ln2" style="height:{h}pt"></div>' for _ in range(k))


def ak_right(p):
    return f"Answer key on {pg('keys')}"


def pcls(h, c):
    return h.replace('<section class="page"', f'<section class="page {c}"', 1)


def sheet(p, band, sub, inner, n, watermark=False, cls=""):
    return pcls(page(sub, f"PLAN {p}", "Grades K–2" if band == "k2" else "Grades 3–5", inner, n, watermark, name=True,
                right=ak_right(p), title=PNAME[p]), cls)


def circs(a, b):
    return f'<span class="ch">{circ(a)}{circ(b)}</span>'


def rowq(i, text, a, b, mg=9):
    return f'<div class="row" style="--mg:{mg}pt"><span class="nn">{i}</span><span class="tx2">{text}</span><span class="ch">{circ(a)}{circ(b)}</span></div>'


# ---------------------------------------------------------------- front pages
def teacher_page(n):
    parts = [("Front pages: start page, schedule, 2 seating charts, 2 routines pages, plans at a glance", "start", "glance",
              "You fill these in once. They tell the sub where things are, who sits where and how the room runs."),
             ("Plan 1 · Listen & Move: script, K–2 sheet, 3–5 sheet", "p1s", "p1b", "Beat, loud and soft, fast and slow."),
             ("Plan 2 · Echo & Create: script, K–2 sheet, 3–5 sheet", "p2s", "p2b", "Syllables, body percussion, patterns."),
             ("Plan 3 · Music Detectives: script with story, K–2 sheet, 3–5 sheet", "p3s", "p3b", "Careful listening and a read-aloud story."),
             ("Fillers, early finishers and exit tickets (K–2 and 3–5)", "fill", "tix2", "Use any time; tickets are cut apart."),
             ("Sub notes: class log and day report", "log", "report", "Your sub fills these in and leaves them for you."),
             ("Answer keys, all three plans", "keys", "keys", "Computed from the same data as the sheets."),
             ("Terms of use and thank you", "terms", "terms", "")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{prange(f, l) if f != l else IX[f]}</td><td>{u}</td></tr>" for a, f, l, u in parts)
    pl = "".join(f"<tr><td><b>{k}. {PNAME[k]}</b></td><td style='white-space:nowrap'>{MIN_SHORT[k]} / {MIN_FULL[k]} min</td><td>{PTOPIC[k]}</td></tr>" for k in (1, 2, 3))
    return (f'<section class="page doc tn"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">Music sub plans emergency folder · Grades K–5 · 3 plans · {TOTAL} pages</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2>'
            f'<p>One folder you set up once and keep ready for an unplanned absence. A substitute with no music background, no instruments and no devices '
            f'can run it: the pages tell them where things are, how the room works, who sits where and exactly what to say and do for three '
            f'different plans, each with a K–2 and a 3–5 student sheet.</p>'
            f'<h2>Set up (about 20 minutes, once)</h2><ol>'
            f'<li>Fill in the start page ({pg("start")}) and the class schedule ({pg("sched")}).</li>'
            f'<li>Complete a seating chart for each class: rows ({pg("seat1")}) or risers ({pg("seat2")}). Copy as many as you need.</li>'
            f'<li>Tick your choices on the routines pages ({pg("rout1")}, {pg("rout2")}).</li>'
            f'<li>Copy one sheet for each student of a plan you like (the plans are on pages {IX["p1s"]}–{IX["p3b"]}), and the exit tickets ({pg("tix1")}, {pg("tix2")}); cut the tickets apart.</li>'
            f'<li>Put everything in a folder with the plans-at-a-glance page ({pg("glance")}) on top, and the class log ({pg("log")}) and day report ({pg("report")}) in the back.</li></ol>'
            f'<h2>Flexible plans</h2><p>Each plan has CORE steps and OPTIONAL steps. Do the core steps only for a short class, or all steps for a full one. '
            f'Short and full times are below; together they fit classes of {ALL_LO} to {ALL_HI} minutes.</p>'
            f'<table class="t"><tr><th>Plan</th><th>Short / full</th><th>Topic</th></tr>{pl}</table>'
            f'</div><div>'
            f'<h2>What’s inside</h2><table class="t"><tr><th>Part</th><th>Pages</th><th>Use</th></tr>{trs}</table>'
            f'<h2>Standards</h2><p>Supports the National Core Arts Standards for Music at the K–5 level: Responding (MU:Re7.1) and Creating (MU:Cr1.1). '
            f'Claims are modest: these are one-period emergency plans.</p>'
            f'<h2>Good to know</h2><ul><li>No technology, no instruments, no recordings and no music reading for the sub.</li>'
            f'<li>Evergreen: nothing is tied to a month or season, so it works all year.</li>'
            f'<li>Prints well in black and white. The sheets use only words, numbers and boxes.</li>'
            f'<li>All plans, games and the story are original. No songs, lyrics or characters from any other work are used.</li>'
            f'<li>Every answer on the key pages is computed from the same data as the sheets.</li></ul>'
            f'</div></div><div style="flex:1"></div>{foot(f"Page {n}")}</section>')


def start_page(n, watermark=False):
    inner = (f'<div class="how">Teacher: fill this in before you leave it in the folder. The substitute reads this page first, then plans at a glance ({pg("glance")}).</div>'
             + fl("Teacher name and room:") + fl("School office / who to call:") + fl("A teacher or neighbor who can help:")
             + fl("Where the folder and student copies are:") + fl("Where students turn in work:") + fl("Where the bathroom pass and water are:")
             + fl("Students who need extra help or a quiet spot:") + fl("Allergies or health notes the sub must know:")
             + '<div class="part2">Behavior plan <span>·</span><small>The steps I use in my room</small></div>'
             + "".join(fl(f"{i}. {lab}") for i, lab in enumerate(["Quiet signal I use", "First reminder (what to say)", "Next step", "Send for help to"], 1))
             + '<div class="part2">For the substitute <span>·</span></div>'
             f'<ul class="doc" style="font-size:11.4pt;margin:2pt 0 4pt;padding-left:16pt"><li>You do not need any music skills. You read the Say lines, watch the clock and keep the room working.</li>'
             f'<li>Pick one plan from the plans-at-a-glance page ({pg("glance")}), or the teacher may have circled one on the class schedule ({pg("sched")}).</li>'
             f'<li>Please leave the class log ({pg("log")}) and the day report ({pg("report")}) in the folder for the teacher.</li></ul>')
    return pcls(page("Sub · start here", "START HERE", "teacher fills in", inner, n, watermark), "pst")


def sched_page(n, watermark=False):
    rows = "".join(f'<tr><td class="sm"><b>{i}</b></td><td class="bl"></td><td class="bl"></td><td class="bl sm"></td>'
                   f'<td class="sm">{CB} 1 &nbsp;{CB} 2 &nbsp;{CB} 3</td></tr>' for i in range(1, 9))
    inner = (f'<div class="how">Teacher: list your classes for the day. Tick the plan you want the sub to use, or leave it open and let the sub choose '
             f'from {pg("glance")}.</div>'
             + fl("Date(s) I will be out:") + fl("Bell schedule notes (arrival, lunch, duty):")
             + f'<table class="t" style="margin-top:8pt"><tr><th>Period</th><th>Time</th><th>Class / grade</th><th>Room</th><th>Plan to use</th></tr>{rows}</table>'
             + '<div class="part2">Special notes <span>·</span></div>' + lines(5, 28)
             + f'<div class="how" style="margin-top:8pt">Class lists and seating charts are on {pg("seat1")} and {pg("seat2")}. Routines are on {pg("rout1")} and {pg("rout2")}.</div>')
    return pcls(page("Class schedule", "SCHEDULE", "teacher fills in", inner, n, watermark), "psc")


ROWS_N, COLS_N = 5, 6
ARCS = [6, 8, 10]
FLOOR_N = 6


def seat_rows_html():
    out = []
    for r in range(ROWS_N):
        out.append(f'<div class="rl">{"ABCDE"[r]}</div>' + "".join('<div class="seat"><i></i></div>' for _ in range(COLS_N)))
    return "".join(out)


def seat_page_rows(n, watermark=False):
    inner = (fl("Class / grade / period:") + fl("Teacher and date:")
             + f'<div class="front">FRONT OF ROOM · BOARD AND TEACHER</div>'
             + f'<div class="seatgrid">{seat_rows_html()}</div>'
             + '<div class="part2">Notes <span>·</span><small>Allergies, helpers, students to seat apart or near the front, seat changes</small></div>' + lines(4, 24)
             + f'<div class="how" style="margin-top:6pt">Write each student’s first name on the line in a seat. {ROWS_N * COLS_N} seats in {ROWS_N} rows of {COLS_N}. '
             f'Copy this page for each class; for a rug or risers use {pg("seat2")}.</div>')
    return page("Seating chart · desks in rows", "SEATING", "rows of desks", inner, n, watermark)


RISER_SEAT_W, RISER_SEAT_H, RISER_PAD = 50, 26, 12


def riser_geometry():
    """Centre, rotation and rotated bounding box of every riser seat, in drawing units (shared by the drawing and the clip check)."""
    cx, cy = 280, 14
    seats = []
    for r, k in zip([170, 228, 285], ARCS):
        a0, a1 = math.radians(34), math.radians(146)
        for i in range(k):
            a = a0 + (a1 - a0) * (i + 0.5) / k
            x, y = cx + r * math.cos(a), cy + r * math.sin(a)
            t = a - math.pi / 2
            hw = (RISER_SEAT_W * abs(math.cos(t)) + RISER_SEAT_H * abs(math.sin(t))) / 2
            hh = (RISER_SEAT_W * abs(math.sin(t)) + RISER_SEAT_H * abs(math.cos(t))) / 2
            seats.append((x, y, math.degrees(t), (x - hw, y - hh, x + hw, y + hh)))
    return cx, cy, seats


def riser_viewbox():
    cx, cy, seats = riser_geometry()
    x0 = min(min(s[3][0] for s in seats), cx - 70) - RISER_PAD
    y0 = min(min(s[3][1] for s in seats), cy - 13) - RISER_PAD
    x1 = max(max(s[3][2] for s in seats), cx + 70) + RISER_PAD
    y1 = max(s[3][3] for s in seats) + RISER_PAD
    return x0, y0, x1 - x0, y1 - y0


def arc_seat_svg():
    cx, cy, seats = riser_geometry()
    vx, vy, W, H = riser_viewbox()
    parts = []
    for x, y, rot, _ in seats:
        # class "rs", not "seat": the page CSS styles .seat (0.9in tall, bordered) and would stretch these SVG rects
        parts.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><rect class="rs" x="{-RISER_SEAT_W / 2}" y="{-RISER_SEAT_H / 2}" '
                     f'width="{RISER_SEAT_W}" height="{RISER_SEAT_H}" rx="5" fill="#fff" stroke="#000" stroke-width="1.4"/>'
                     f'<line x1="-18" y1="6" x2="18" y2="6" stroke="#000" stroke-width="1"/></g>')
    parts.append(f'<rect x="{cx - 70}" y="{cy - 13}" width="140" height="26" rx="6" fill="#000"/>'
                 f'<text x="{cx}" y="{cy + 5}" font-family="Oswald" font-weight="700" font-size="12" letter-spacing="2.2" text-anchor="middle" fill="#fff">TEACHER · BOARD</text>')
    wpt = 520
    return (f'<svg xmlns="http://www.w3.org/2000/svg" class="riser" width="{wpt}pt" height="{H * wpt / W:.1f}pt" viewBox="{vx:.1f} {vy:.1f} {W:.1f} {H:.1f}" '
            f'style="display:block;margin:2pt auto 0">{"".join(parts)}</svg>')


def seat_page_risers(n, watermark=False):
    floor = "".join('<div class="seat" style="height:0.7in"><i style="bottom:8pt"></i></div>' for _ in range(FLOOR_N))
    inner = (fl("Class / grade / period:") + fl("Teacher and date:") + arc_seat_svg()
             + f'<div class="part2" style="margin-top:4pt">Back row or floor spots <span>·</span></div>'
             f'<div style="display:grid;grid-template-columns:repeat({FLOOR_N},1fr);gap:8pt;margin-bottom:6pt">{floor}</div>'
             + '<div class="part2" style="margin-top:2pt">Notes <span>·</span></div>' + lines(3, 24)
             + f'<div class="how" style="margin-top:4pt">{sum(ARCS)} seats on three curved rows plus {FLOOR_N} floor spots = {sum(ARCS) + FLOOR_N} places. '
             f'Write first names in the seats. For desks in rows use {pg("seat1")}.</div>')
    return page("Seating chart · risers or a rug", "SEATING", "risers or rug", inner, n, watermark)


def rout1_page(n, watermark=False):
    inner = (f'<div class="how">Teacher: tick what applies, and write in anything different. The sub follows this page for coming in and getting started.</div>'
             '<div class="part2">How students come in <span>·</span></div>'
             + CBL("Line up outside the door and wait for me to say they may come in") + CBL("Walk in quietly and go to the seat on the seating chart")
             + CBL("Sit on the rug first") + CBL("Pick up a pencil and the sheet from the front")
             + fl("Other:")
             + '<div class="part2">How I get everyone’s attention <span>·</span></div>'
             + CBL("Clap a short pattern; students clap it back and look at me") + CBL("Raise a quiet hand; students raise theirs and stop talking")
             + CBL("Say a call and response (write it below)") + fl("Our call and response:")
             + '<div class="part2">Voice levels in my room <span>·</span></div>'
             + '<table class="t"><tr><th>Level</th><th>Sounds like</th><th>Used for</th></tr>'
               '<tr><td class="sm"><b>0</b></td><td>Silent</td><td>Listening, tests, the one-minute listen</td></tr>'
               '<tr><td class="sm"><b>1</b></td><td>Whisper</td><td>Asking a neighbor a quick question</td></tr>'
               '<tr><td class="sm"><b>2</b></td><td>Partner voice</td><td>Talking with a partner about the work</td></tr>'
               '<tr><td class="sm"><b>3</b></td><td>Presenting voice</td><td>Sharing with the whole class</td></tr></table>'
             + '<div class="part2">Supplies <span>·</span></div>'
             + fl("Pencils and paper are kept:") + fl("Student sheets are kept:"))
    return pcls(page("Routines · coming in and getting started", "ROUTINES 1", "teacher fills in", inner, n, watermark), "pr1")


def rout2_page(n, watermark=False):
    jobs = "".join(f'<tr><td><b>{j}</b></td><td class="bl"></td><td class="bl"></td></tr>' for j in
                   ["Line leader", "Paper passer", "Pencil helper", "Door holder", "Sound-word helper (Plan 3)"])
    inner = (f'<div class="how">Teacher: tick what applies. The sub follows this page for working time, helpers and leaving.</div>'
             '<div class="part2">Student helpers <span>·</span><small>Write one name for each job</small></div>'
             f'<table class="t"><tr><th>Job</th><th>Name</th><th>Backup</th></tr>{jobs}</table>'
             '<div class="part2">Bathroom and water <span>·</span></div>'
             + CBL("One student at a time, with the pass") + CBL("Only at the start or end of class") + fl("Other:")
             + '<div class="part2">Finishing early <span>·</span></div>'
             + CBL(f"Use the early-finisher menu on {pg('fill')}") + CBL("Read quietly") + CBL("Help a neighbor, quietly")
             + '<div class="part2">Leaving the room <span>·</span></div>'
             + CBL("Students line up by rows when I say so") + CBL("Students line up by the door in this order (use the seating chart)")
             + CBL("Students wait for their classroom teacher to pick them up") + fl("Where the class goes next:")
             + '<div class="part2">Emergency and drills <span>·</span></div>'
             f'<div class="cb" style="margin-bottom:4pt">Follow the posted school procedure and your classroom teacher’s plan. Take the seating chart for the class you have.</div>'
             + fl("Where the evacuation map and class rosters are:") + fl("Where my class goes in a drill:"))
    return pcls(page("Routines · working, finishing and leaving", "ROUTINES 2", "teacher fills in", inner, n, watermark), "pr2")


def glance_page(n, watermark=False):
    rows = "".join(
        f'<tr><td><b>{k}. {PNAME[k]}</b><br><span class="small">{PTOPIC[k]}</span></td><td class="sm"><b>{MIN_SHORT[k]}</b> min</td><td class="sm"><b>{MIN_FULL[k]}</b> min</td>'
        f'<td class="sm">{pg(f"p{k}s")}</td><td class="sm">{IX[f"p{k}a"]}, {IX[f"p{k}b"]}</td><td>{PBEST[k]}</td></tr>' for k in (1, 2, 3))
    inner = (f'<div class="how">Substitute: pick one plan, open its script page and follow the steps. Every step shows minutes. <b>CORE</b> steps are always done; '
             f'<b>OPTIONAL</b> steps fill a longer class.</div>'
             f'<table class="t" style="font-size:10.5pt"><tr><th>Plan</th><th>Short</th><th>Full</th><th>Script</th><th>K–2, 3–5 pages</th><th>Best for</th></tr>{rows}</table>'
             '<div class="part2">How to choose <span>·</span></div>'
             f'<div class="meta"><div><b class="k">Class is 20–25 min</b>Do only the CORE steps of any plan ({MIN_SHORT[1]}, {MIN_SHORT[2]} and {MIN_SHORT[3]} minutes).</div>'
             f'<div><b class="k">Class is 30–40 min</b>Do the CORE and OPTIONAL steps of one plan (up to {ALL_HI} minutes).</div></div>'
             f'<div class="meta"><div><b class="k">Same grade twice</b>Use a different plan for the second class, or the same plan for both. Every plan works for any class.</div>'
             f'<div><b class="k">Mixed K–5 day</b>Use the K–2 sheet for grades K–2 and the 3–5 sheet for grades 3–5 in the same plan.</div></div>'
             '<div class="part2">Before you start <span>·</span></div>'
             + CBLP([f"Read the start page ({pg('start')}) and find the seating chart for your class ({pg('seat1')} or {pg('seat2')}).",
                     f"Check the routines ({pg('rout1')}, {pg('rout2')}) and the signal for getting everyone’s attention.",
                     f"Copy or find the student sheets for your plan.",
                     f"Keep the exit tickets ({pg('tix1')}, {pg('tix2')}) for the last two minutes of class.",
                     f"Fill in the class log ({pg('log')}) as you go and the day report ({pg('report')}) at the end."])
             + '<div class="part2">If the day does not go to plan <span>·</span></div>'
             + CBLP([f"Running short of time? Skip to the worksheet and the exit ticket: both are CORE steps.",
                     f"Class finishes early? Use a game or the early-finisher menu ({pg('fill')}).",
                     f"Room getting loud? Use the attention signal on {pg('rout1')} and drop to voice level 0 or 1.",
                     "A student needs help or a break? Follow the start page, then note it on the day report."]))
    return pcls(page("Plans at a glance · sub reads this first", "AT A GLANCE", "three plans", inner, n, watermark), "gl")


def CBLP(items):
    return "".join(f'<div class="cb">{CB} {t}</div>' for t in items)


# ---------------------------------------------------------------- plan scripts
def script_page(p, n, watermark=False):
    steps = "".join(
        f'<li><div class="tm"><b>{m} min</b><span>Step {i + 1}</span></div><div class="tx"><b class="hd">{escape(h)}</b>'
        f'<span class="tagc {"core" if core else "op"}">{"CORE" if core else "OPTIONAL"}</span><br>{fill_pages(t)}</div></li>'
        for i, (m, core, h, t) in enumerate(STEPS[p]))
    story = ""
    if p == 3:
        ps = []
        for s, _ in STORY:
            def mark(m):
                w = m.group(0)
                return f'<b>{w}</b><em>{VOICE[w]}</em>'
            ps.append(re.sub(r"\b(" + "|".join(SWORDS) + r")\b", mark, s))
        story = (f'<div class="story"><div class="tt">The Sound Walk <span class="small" style="font-family:Source Sans 3;font-weight:400;text-transform:none">'
                 f'(read the marked words in a LOUD or SOFT voice)</span></div>{" ".join(ps)}</div>')
    inner = (f'<div class="meta"><div><b class="k">Goal</b>{GOAL[p]}</div><div><b class="k">You need</b>{fill_pages(NEED[p])}</div>'
             f'<div style="flex:0 0 1.5in"><b class="k">Sheets</b>K–2: {pg(f"p{p}a")}<br>3–5: {pg(f"p{p}b")}</div></div>'
             f'<div class="part" style="margin-top:8pt">Step by step<span class="acc"> ·</span><small>Italic lines are words you can say.</small></div>'
             f'{story}<ol class="steps">{steps}</ol>'
             f'<div class="box" style="margin-top:auto;font-size:10.8pt"><b>Short class?</b> Do the CORE steps only: <b>{MIN_SHORT[p]} minutes</b>. '
             f'<b>Full class?</b> Do every step: <b>{MIN_FULL[p]} minutes</b>. Answer keys are on {pg("keys")}.</div>')
    return page(f"Plan {p} · {PTOPIC[p]} · no tech, no prep", f"PLAN {p}", "Sub script", inner, n, watermark, title=PNAME[p]).replace(
        '<section class="page">', '<section class="page sp">' if p < 3 else '<section class="page sp sp3">', 1)


# ---------------------------------------------------------------- Plan 1 sheets
def p1a_page(n, watermark=False):
    a = "".join(rowq(i, f"{t[0].upper()}{t[1:]}", "LOUD", "SOFT", 10) for i, (t, _) in enumerate(P1_SOUNDS, 1))
    b = "".join(rowq(i, f"{t[0].upper()}{t[1:]}", "FAST", "SLOW", 10) for i, (t, _) in enumerate(P1_PACE, 1))
    inner = (f'<div class="how">Listen to your teacher read each one. Circle the word that fits. Then draw.</div>'
             f'<div class="part2">Part A · Is it LOUD or SOFT? <span>·</span></div>{a}'
             f'<div class="part2">Part B · Is it FAST or SLOW? <span>·</span></div>{b}'
             f'<div class="part2">Part C · Draw <span>·</span></div>'
             f'<div class="two" style="min-height:130pt"><div class="drawbox"><span>A loud sound</span></div><div class="drawbox"><span>A soft sound</span></div></div>')
    return sheet(1, "k2", "Loud or soft, fast or slow · worksheet", inner, n, watermark)


def p1b_page(n, watermark=False):
    rows = "".join(f'<tr><td class="sm"><b>{DYN[i][0]}</b></td><td>{DYN[i][1]}</td><td>{DYN[i][2]}</td><td class="bl sm"></td></tr>' for i in DYN_SHOWN)
    bpm = "".join(f'<div class="row" style="--mg:7pt"><span class="nn">{i}</span><span class="tx2">{b} beats per minute, for {s} seconds</span>'
                  f'<span class="wl"></span></div>' for i, (b, s) in enumerate(BPM_Q, 1))
    letters = "ABCDEF"
    trows = "".join(f'<tr><td><b>{TEMPO[TEMPO_SHOWN[j]][0]}</b></td><td class="bl sm"></td><td>{letters[j]}. {TEMPO[MEAN_SHOWN[j]][1]}</td></tr>' for j in range(6))
    inner = (f'<div class="how">Work on your own. Read each part first.</div>'
             f'<div class="part2" style="margin-top:4pt">Part A · Order the dynamics <span>·</span><small>Write 1 for the softest up to 6 for the loudest.</small></div>'
             f'<table class="t"><tr><th>Sign</th><th>Word</th><th>Means</th><th>Order</th></tr>{rows}</table>'
             f'<div class="part2">Part B · Beat math <span>·</span><small>Beats = beats per minute × seconds ÷ 60</small></div>'
             f'<div style="columns:2;column-gap:20pt">{bpm}</div>'
             f'<div class="part2">Part C · Tempo words <span>·</span><small>Write the letter of the meaning.</small></div>'
             f'<table class="t"><tr><th>Tempo word</th><th>Letter</th><th>Meaning</th></tr>{trows}</table>'
             f'<div class="part2">Part D · Write <span>·</span><small>Use one dynamics word in each sentence.</small></div>{lines(2, 18)}')
    return sheet(1, "35", "Dynamics, beats and tempo · worksheet", inner, n, watermark, "p-b1")


# ---------------------------------------------------------------- Plan 2 sheets
def p2a_page(n, watermark=False):
    cells = "".join(f'<div class="row" style="--mg:11pt"><span class="nn">{i}</span><span class="tx2"><b>{escape(w)}</b></span>'
                    f'<span class="small" style="font-size:10.5pt!important">claps:</span><span class="wl" style="flex:0 0 34pt"></span></div>' for i, w in enumerate(P2_WORDS, 1))
    pats = ""
    for i, p in enumerate(P2_PATS, 1):
        chips = "".join(f'<span style="display:inline-block;border:1.3pt solid #000;border-radius:5pt;padding:1pt 6pt;margin-right:3pt;font-family:Oswald;font-weight:500;font-size:11pt">{cont(p, j)}</span>' for j in range(P2_SHOWN))
        blanks = '<span style="display:inline-block;width:52pt;height:19pt;border:1.3pt dashed #000;border-radius:5pt;margin-right:3pt;vertical-align:-5pt"></span>' * 2
        pats += f'<div class="row" style="--mg:13pt"><span class="nn">{i}</span><span class="tx2">{chips}{blanks}</span></div>'
    sortb = "".join(f'<div class="drawbox" style="min-height:130pt"><span>{h}</span></div>' for h in ("1 clap", "2 claps", "3 or more claps"))
    boxes = "".join('<div style="flex:1;height:34pt;border:1.4pt solid #000;border-radius:6pt"></div>' for _ in range(4))
    inner = (f'<div class="how">Clap each word. Count the claps. Write the number.</div>'
             f'<div class="part2" style="margin-top:4pt">Part A · How many claps? <span>·</span></div><div style="columns:2;column-gap:22pt">{cells}</div>'
             f'<div class="part2">Part B · What comes next? <span>·</span><small>Write the next two sounds.</small></div>{pats}'
             f'<div class="part2">Part C · My own word rhythm <span>·</span><small>Write one word in each box (one box = one beat). Clap it.</small></div>'
             f'<div style="display:flex;gap:8pt;margin-bottom:8pt">{boxes}</div>'
             f'<div class="part2">Part D · Sort the words <span>·</span><small>Write each word from Part A in the right box.</small></div><div class="two" style="flex:0 0 auto">{sortb}</div>')
    return sheet(2, "k2", "Syllable claps and patterns · worksheet", inner, n, watermark)


def score_cells(line, blank_from=None):
    out = []
    for i, c in enumerate(line):
        cls = "r" if c == "R" else ""
        if blank_from is not None and i >= blank_from:
            out.append(f'<i class="e{" b4" if i == 3 else ""}"></i>')
        else:
            out.append(f'<i class="{cls}{" b4" if i == 3 else ""}">{SYM[c]}</i>')
    return f'<div class="cells">{"".join(out)}</div>'


def p2b_page(n, watermark=False):
    legend = "  ".join(f"<b>{SYM[c]}</b>" for c in "PCST") + f" and <b>shh</b> (a silent beat)"
    sc = "".join(f'<div class="scl" style="--mg:14pt"><span class="ln">Line {i}</span>{score_cells(l)}</div>' for i, l in enumerate(SCORE, 1))
    halves = ""
    for i, h in enumerate(HALVES, 1):
        shown = "".join(f'<i class="{"r" if c == "R" else ""}{" b4" if k == 3 else ""}">{SYM[c]}</i>' for k, c in enumerate(h))
        blank = "".join('<i class="e"></i>' for _ in range(4))
        halves += f'<div class="scl" style="--mg:14pt"><span class="ln">Line {i}</span><div class="cells">{shown}{blank}</div></div>'
    comp = '<div class="scl" style="--mg:12pt"><span class="ln">Mine 1</span><div class="cells">' + "".join('<i class="e' + (' b4' if k == 3 else '') + '"></i>' for k in range(8)) + '</div></div>'
    comp = comp + comp.replace("Mine 1", "Mine 2")
    inner = (f'<div class="how">Each box is one beat. Sounds: {legend}. Perform each line with your teacher, then answer.</div>'
             f'<div class="part2" style="margin-top:4pt">Part A · Read the score <span>·</span></div>{sc}'
             f'<div class="row" style="--mg:9pt"><span class="tx2">1. How many <b>claps</b> are in each line? &nbsp; Line 1 <span class="wl" style="display:inline-block;width:26pt;vertical-align:-3pt"></span> '
             f'Line 2 <span class="wl" style="display:inline-block;width:26pt;vertical-align:-3pt"></span> Line 3 <span class="wl" style="display:inline-block;width:26pt;vertical-align:-3pt"></span> '
             f'Line 4 <span class="wl" style="display:inline-block;width:26pt;vertical-align:-3pt"></span></span></div>'
             f'<div class="row" style="--mg:9pt"><span class="tx2">2. Which line has the most <b>stomps</b>? Line</span><span class="wl" style="flex:0 0 36pt"></span></div>'
             f'<div class="row" style="--mg:9pt"><span class="tx2">3. Which line has the most <b>shh</b> rests? Line</span><span class="wl" style="flex:0 0 36pt"></span></div>'
             f'<div class="row" style="--mg:9pt"><span class="tx2">4. How many beats long is each line?</span><span class="wl" style="flex:0 0 36pt"></span></div>'
             f'<div class="part2">Part B · Say it again <span>·</span><small>The same four beats come again. Fill them in.</small></div>{halves}'
             f'<div class="part2">Part C · Compose <span>·</span><small>Use at least two different sounds and one shh. Perform it for a neighbor.</small></div>{comp}')
    return sheet(2, "35", "Body percussion scores · worksheet", inner, n, watermark)


# ---------------------------------------------------------------- Plan 3 sheets
def p3a_page(n, watermark=False):
    ticks = "".join(f'<div class="opt" style="font-size:13pt;margin-bottom:9pt">{checkbox(14)}<b style="font-family:Oswald;letter-spacing:.04em">{w}</b></div>' for w in TICK_SHOWN)
    inner = (f'<div class="how">Your teacher reads a story with sounds in it. Listen carefully, then do each part.</div>'
             f'<div class="part2" style="margin-top:4pt">Part A · Which sounds were in the story? <span>·</span><small>Tick the sounds you heard.</small></div>'
             f'<div style="columns:2;column-gap:30pt">{ticks}</div>'
             f'<div class="part2">Part B · Count and circle <span>·</span></div>'
             f'<div class="row" style="--mg:9pt"><span class="nn">1</span><span class="tx2">How many times did you hear <b>KNOCK</b>?</span><span class="wl" style="flex:0 0 40pt"></span></div>'
             f'{rowq(2, "Was <b>BOOM</b> loud or soft?", "LOUD", "SOFT", 9)}'
             f'<div class="part2">Part C · Draw <span>·</span></div>'
             f'<div class="two" style="min-height:120pt"><div class="drawbox"><span>My favorite sound. Write its word under the picture.</span></div></div>'
             f'<div class="fl" style="margin-top:8pt"><b>The word is</b><span></span></div>')
    return sheet(3, "k2", "The Sound Walk · worksheet", inner, n, watermark)


def p3b_page(n, watermark=False):
    order = "".join(f'<div class="row" style="--mg:17pt"><span class="tx2"><b style="font-family:Oswald;letter-spacing:.04em;font-size:13pt">{w}</b></span>'
                    f'<span style="width:36pt;height:22pt;border:1.4pt solid #000;border-radius:5pt"></span></div>' for w in ORDER_SHOWN)
    voice = "".join(f'<div class="row" style="--mg:17pt;height:22pt"><span class="tx2"><b style="font-family:Oswald;letter-spacing:.04em;font-size:13pt">{w}</b></span>'
                    f'<span class="ch">{circ("LOUD")}{circ("SOFT")}</span></div>' for w in ORDER_SHOWN)
    inner = (f'<div class="how">Listen to the story twice. Use the first reading to listen and the second to answer.</div>'
             f'<div class="cols"><div><div class="part2" style="margin-top:4pt">Part A · Order <span>·</span><small>Write 1–6.</small></div>{order}</div>'
             f'<div><div class="part2" style="margin-top:4pt">Part B · Voice <span>·</span><small>Circle how it was read.</small></div>{voice}</div></div>'
             f'<div class="part2">Part C · Count <span>·</span></div>'
             f'<div class="row" style="--mg:6pt"><span class="tx2">1. Which sound word happened the most often?</span><span class="wl" style="flex:0 0 90pt"></span></div>'
             f'<div class="row" style="--mg:6pt"><span class="tx2">2. How many times did it happen?</span><span class="wl" style="flex:0 0 40pt"></span></div>'
             f'<div class="part2">Part D · New ending <span>·</span><small>Write two sentences. Use at least two sound words in CAPITAL LETTERS.</small></div>{lines(5, 32)}')
    return sheet(3, "35", "The Sound Walk · worksheet", inner, n, watermark)


# ---------------------------------------------------------------- fillers, tickets, notes
def fill_page(n, watermark=False):
    g = "".join(f'<tr><td style="white-space:nowrap"><b>{a}</b></td><td>{b}</td></tr>' for a, b in GAMES)
    WS = "".join(f'<tr><td><b>{a}</b></td><td><i>{b}</i></td></tr>' for a, b in WORDS_TO_SAY)
    f = "".join(f'<div class="opt">{checkbox(13)}<span>{t}</span></div>' for t in FINISH)
    inner = (f'<div class="how">Use these any time: if a class finishes early, if a step goes faster than planned, or for the last minutes before the bell. None needs any preparation.</div>'
             f'<div class="part2" style="margin-top:4pt">Six no-prep games <span>·</span></div><table class="t" style="font-size:10.6pt"><tr><th>Game</th><th>How to play</th></tr>{g}</table>'
             f'<div class="part2">Words to say <span>·</span><small>Short lines a sub can read out.</small></div>'
             f'<table class="t"><tr><th>When</th><th>Say</th></tr>{WS}</table>'
             f'<div class="part2">Early-finisher menu <span>·</span><small>Students tick one and do it quietly at their seat.</small></div>{f}')
    return pcls(page("Fillers and early finishers", "FILLERS", "any grade", inner, n, watermark), "pf")


def tix_list(band):
    wh = dict(P1_SOUNDS)["a whisper in the library"]
    sn = dict(P1_PACE)["a snail crossing the sidewalk"]
    pc = P2_CLAPS[P2_WORDS.index("pen-cil")]
    nxt = cont(["clap", "clap", "stomp"], 5)
    if band == "k2":
        return [(1, f"Circle one: A whisper is <b>LOUD</b> or <b>SOFT</b>.", "A whisper", wh, None),
                (1, f"Circle one: A snail walks <b>FAST</b> or <b>SLOW</b>.", "A snail", sn, None),
                (2, "How many claps are in <b>pen-cil</b>? Write the number.", "pen-cil", str(pc), None),
                (2, "Finish: clap, clap, stomp, clap, clap, ____", "Pattern", nxt, None),
                (3, "Circle the sound that was in our story: <b>BOOM</b> or <b>HONK</b>.", "In the story", "BOOM", None),
                (3, "Draw your favorite sound from the story and write its word.", "Draw", "answers vary", 2)]
    pf = SYM_COUNT_T("TCTCTCTR")
    return [(1, "Which is louder, <b>p</b> or <b>f</b>?", "Louder", "f", None),
            (1, "At 60 beats per minute, how many beats are there in 8 seconds?", "60 bpm, 8 s", str(60 * 8 // 60), None),
            (2, "The score is T C T C T C T R (T = stomp, R = rest). How many stomps?", "Stomps", str(pf), None),
            (2, "Name the four body-percussion sounds we used.", "Four sounds", "pat, clap, snap, stomp", 2),
            (3, "What does <b>piano</b> mean in music?", "Piano", DYN[1][2], None),
            (3, "Which sound word came first in the story?", "First sound", S_ORDER[0], None)]


def SYM_COUNT_T(s):
    return s.count("T")


LN = {"k2": [0, 0, 1, 1, 0, 2], "35": [1, 1, 1, 2, 1, 1]}


def tix_page(band, n, watermark=False):
    tks = "".join(
        f'<div class="tk"><div class="th">Plan {p} · {PNAME[p]}<span>EXIT TICKET</span></div><div class="nm">Name<span></span></div>'
        f'<div class="qq">{q}</div><div style="flex:1"></div>{lines(LN[band][i], 19)}</div>' for i, (p, q, _, _, ln) in enumerate(tix_list(band)))
    inner = (f'<div class="how">Cut apart along the dashed lines. Hand out the ticket for the plan you used in the last two minutes of class and collect it at the door. '
             f'Answers are on {pg("keys")}.</div><div class="tkg">{tks}</div>')
    return page(f"Exit tickets · grades {'K–2' if band == 'k2' else '3–5'}", "EXIT TICKETS", "6 tickets", inner, n, watermark)


def log_page(n, watermark=False):
    rows = "".join(f'<tr><td class="sm"><b>{i}</b></td><td class="bl"></td><td class="sm" style="white-space:nowrap;font-size:10pt">{CB}1 {CB}2 {CB}3</td><td class="sm" style="white-space:nowrap;font-size:10pt">{CB}short<br>{CB}full</td>'
                   f'<td class="sm" style="white-space:nowrap;font-size:10pt">{CB}yes<br>{CB}no</td><td class="bl" style="height:66pt"></td></tr>' for i in range(1, 9))
    inner = (f'<div class="how">Substitute: write one row for each class, as you go. A few words are enough.</div>'
             + fl("Substitute name:") + fl("Date:")
             + f'<table class="t" style="margin-top:6pt"><tr><th>Per.</th><th>Class / grade</th><th>Plan</th><th>Version</th><th>Done?</th><th>Notes</th></tr>{rows}</table>')
    return page("Class log · notes for the teacher", "CLASS LOG", "sub fills in", inner, n, watermark)


def report_page(n, watermark=False):
    return pcls(_report(n, watermark), 'pr2 prp')


def _report(n, watermark=False):
    boxes = "".join(f'<div style="margin:0 0 4pt;font-size:10.8pt">{CB} Plan {k}: {PNAME[k]} (pages {prange(f"p{k}s", f"p{k}b")})</div>' for k in (1, 2, 3))
    inner = (f'<div class="how">Substitute: please complete this and leave it in the folder with the class log ({pg("log")}).</div>'
             + fl("Date:") + fl("Substitute name and contact:") + fl("Students absent:")
             + '<div class="part2">What we used <span>·</span></div>' + boxes
             + f'<div style="font-size:10.8pt;margin:0 0 4pt">{CB} Exit tickets collected &nbsp; {CB} Worksheets collected &nbsp; {CB} Fillers used</div>'
             + '<div class="part2">How it went <span>·</span></div>' + lines(3, 37)
             + '<div class="part2">Students who were especially helpful <span>·</span></div>' + lines(2, 37)
             + '<div class="part2">Students who need a follow-up (behavior or help) <span>·</span></div>' + lines(2, 37)
             + '<div class="part2">Anything else I should know <span>·</span></div>' + lines(3, 37))
    return page("Day report · notes for the teacher", "DAY REPORT", "sub fills in", inner, n, watermark)


# ---------------------------------------------------------------- answer keys (computed)
def key_items():
    L = "ABCDEF"
    secs = []
    secs.append(("Plan 1 · K–2", [(f"A{i}", a) for i, (_, a) in enumerate(P1_SOUNDS, 1)] + [(f"B{i}", a) for i, (_, a) in enumerate(P1_PACE, 1)]))
    secs.append(("Plan 1 · 3–5", [(f"A{j + 1} order", str(DYN_SHOWN[j] + 1)) for j in range(6)] + [(f"B{i}", str(a)) for i, a in enumerate(BPM_ANS, 1)]
                 + [(f"C{j + 1} tempo", L[MEAN_SHOWN.index(TEMPO_SHOWN[j])]) for j in range(6)]))
    srt = lambda f: ", ".join(w.replace("-", "") for w, c in zip(P2_WORDS, P2_CLAPS) if f(c))
    secs.append(("Plan 2 · K–2", [(f"A{i}", str(c)) for i, c in enumerate(P2_CLAPS, 1)] + [("D 1 clap", srt(lambda c: c == 1)), ("D 2 claps", srt(lambda c: c == 2)), ("D 3 or more", srt(lambda c: c >= 3))] + [(f"B{i}", ", ".join(a)) for i, a in enumerate(P2_NEXT, 1)]))
    secs.append(("Plan 2 · 3–5", [(f"A1 line {i}", f"{c} claps") for i, c in enumerate(SC_CLAPS, 1)] + [("A2 most stomps", f"Line {SC_MOST_T}"), ("A3 most rests", f"Line {SC_MOST_R}"),
                 ("A4 beats", "8")] + [(f"B{i} beats 5–8", " ".join(SYM[c] for c in h)) for i, h in enumerate(HALF_ANS, 1)]))
    secs.append(("Plan 3 · K–2", [(f"A {w}", "tick" if w in SWORDS else "no tick") for w in TICK_SHOWN] + [("B1 KNOCK", str(scount("KNOCK"))), ("B2 BOOM", VOICE["BOOM"])]))
    secs.append(("Plan 3 · 3–5", [(f"A {w}", str(S_ORDER.index(w) + 1)) for w in ORDER_SHOWN] + [(f"B {w}", VOICE[w]) for w in ORDER_SHOWN]
                 + [("C1 word", S_MOST), ("C2 times", str(S_MOST_N))]))
    secs.append(("Exit tickets", [(f"{nm} T{i} P{p}", a) for band, nm in (("k2", "K–2"), ("35", "3–5")) for i, (p, _, _, a, _) in enumerate(tix_list(band), 1)]))
    return secs


KC = {"Plan 1 · K–2": 5, "Plan 1 · 3–5": 6, "Plan 3 · K–2": 6, "Plan 3 · 3–5": 6, "Plan 2 · K–2": 4, "Exit tickets": 4}


def keys_page(n, watermark=False):
    body = ""
    for title, items in key_items():
        body += (f'<div class="part2" style="margin:6pt 0 2pt;font-size:11pt">{title} <span>·</span></div><div class="kvg" style="--kc:{KC.get(title, 4)}">'
                 + "".join(f'<div class="kv"><b>{escape(a)}</b><span>{escape(b)}</span></div>' for a, b in items) + '</div>')
    return page("Answer keys · all three plans", "ANSWER KEY", "teacher and sub", body +
                '<div class="small" style="margin-top:2pt">Parts marked “answers vary” (drawing, writing, composing) are open: look for effort and the right number of beats or sound words.</div>',
                n, watermark, ak=True)


def terms_page(n):
    return (f'<section class="page doc big"><div class="rule"><h1>Terms of Use</h1>'
            f'<div class="l" style="font-size:13pt">Thank you and please rate this resource</div></div>'
            f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use this resource with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Leave the folder for a substitute teacher who teaches your own students.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. '
            f'Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public site, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Thank you</h2><p>Thank you for choosing this resource. Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find it. '
            f'Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. '
            f'If something looks wrong, let me know there and I will fix it.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>Plans, scripts, the story, sheets, charts and layouts: original work, {BRAND} by {STORE}.</li>'
            f'<li>Cover and page designs: original, drawn for {BRAND}.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(f"Page {n}")}</section>')


# ---------------------------------------------------------------- cover art (drawn in code: two of the folder's own pages)
def hero_svg(width_css="100%"):
    sw = 4
    back = [f'<rect x="-100" y="-135" width="200" height="270" rx="10" fill="#fff" stroke="#000" stroke-width="{sw}"/>',
            f'<rect x="-84" y="-118" width="104" height="14" rx="3" fill="#000"/>',
            f'<text x="-84" y="-82" font-family="Oswald" font-weight="700" font-size="13" letter-spacing="1" fill="#000">PLAN 1 · LISTEN &amp; MOVE</text>']
    for i in range(5):
        y = -62 + i * 38
        back.append(f'<rect x="-84" y="{y}" width="30" height="16" rx="3" fill="{ACCENT if i in (0, 2, 4) else "#000"}"/>')
        back.append(f'<line x1="-44" y1="{y + 3}" x2="82" y2="{y + 3}" stroke="#000" stroke-width="3" stroke-linecap="round"/>')
        back.append(f'<line x1="-44" y1="{y + 13}" x2="52" y2="{y + 13}" stroke="#000" stroke-width="3" stroke-linecap="round"/>')
    front = [f'<rect x="-110" y="-135" width="220" height="270" rx="10" fill="#fff" stroke="#000" stroke-width="{sw}"/>',
             f'<text x="0" y="-104" font-family="Oswald" font-weight="700" font-size="19" letter-spacing="1.5" text-anchor="middle" fill="#000">SEATING CHART</text>',
             f'<rect x="-86" y="-88" width="172" height="20" rx="4" fill="{ACCENT}"/>',
             f'<text x="0" y="-73" font-family="Oswald" font-weight="700" font-size="11.5" letter-spacing="3" text-anchor="middle" fill="#fff">FRONT OF ROOM</text>']
    for r in range(4):
        for c in range(4):
            x, y = -86 + c * 45, -50 + r * 46
            front.append(f'<rect x="{x}" y="{y}" width="38" height="32" rx="5" fill="#fff" stroke="#000" stroke-width="3"/>')
            front.append(f'<line x1="{x + 7}" y1="{y + 21}" x2="{x + 31}" y2="{y + 21}" stroke="#000" stroke-width="2.5" stroke-linecap="round"/>')
    body = (f'<g transform="translate(240 165) rotate(7)">{"".join(back)}</g>'
            f'<g transform="translate(160 235) rotate(-5) scale(1)" >{"".join(front)}</g>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="{width_css}" height="{width_css}" style="display:block">{body}</svg>'


def cover_page():
    chips = "".join(f"<div><i>{k}</i>{PNAME[k]}</div>" for k in (1, 2, 3))
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div class="panel2"><div class="card"><div style="width:100%">{hero_svg("100%")}</div></div><div class="chp">{chips}</div></div>'
            f'<div class="ctitle"><div class="a" style="font-size:34pt">MUSIC SUB PLANS · K–5</div><div class="b" style="font-size:60pt">EMERGENCY FOLDER</div>'
            f'<div class="c">3 flexible plans · seating charts · routines · sub notes · exit tickets · answer keys</div></div>'
            f'<div class="cband">Grades K–5 <em>·</em> 3 plans <em>·</em> 2 levels <em>·</em> {TOTAL} pages</div></section>')


def render_page(key, watermark=False):
    n = IX[key]
    m = re.fullmatch(r"p(\d)([sab])", key)
    if m:
        p = int(m.group(1))
        return {"s": lambda: script_page(p, n, watermark),
                "a": lambda: {1: p1a_page, 2: p2a_page, 3: p3a_page}[p](n, watermark),
                "b": lambda: {1: p1b_page, 2: p2b_page, 3: p3b_page}[p](n, watermark)}[m.group(2)]()
    return {"cover": cover_page, "teacher": lambda: teacher_page(n), "start": lambda: start_page(n, watermark),
            "sched": lambda: sched_page(n, watermark), "seat1": lambda: seat_page_rows(n, watermark),
            "seat2": lambda: seat_page_risers(n, watermark), "rout1": lambda: rout1_page(n, watermark),
            "rout2": lambda: rout2_page(n, watermark), "glance": lambda: glance_page(n, watermark),
            "fill": lambda: fill_page(n, watermark), "tix1": lambda: tix_page("k2", n, watermark),
            "tix2": lambda: tix_page("35", n, watermark), "log": lambda: log_page(n, watermark),
            "report": lambda: report_page(n, watermark), "keys": lambda: keys_page(n, watermark),
            "terms": lambda: terms_page(n)}[key]()


PREVIEW_PICKS = ["seat1", "p1s", "p2b", "keys"]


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
.tg { display: grid; grid-template-columns: repeat(4, 196px); gap: 20px 26px; }
.sq .ser { position: absolute; left: 48px; right: 48px; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; letter-spacing: .14em; text-transform: uppercase; font-size: 21px; padding: 9px 0 11px; border-radius: 6px; }
.sq .dchip { background: #fff; border: 3px solid #000; border-radius: 30px; font-family: 'Oswald'; font-weight: 700; font-size: 21px; letter-spacing: .03em; padding: 5px 12px 7px; white-space: nowrap; text-transform: uppercase; display: flex; align-items: center; }
.sq .dchip i { font-style: normal; background: #000; color: #fff; border-radius: 50%; width: 30px; height: 30px; text-align: center; line-height: 30px; font-size: 19px; margin-right: 9px; flex: 0 0 30px; }
.sq .num { width: 52px; height: 52px; border-radius: 50%; background: ACCENT; border: 3px solid #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 30px; text-align: center; line-height: 46px; }
.sq .cap { font-family: 'Oswald'; font-weight: 300; font-size: 21px; line-height: 1.25; text-align: center; }
.sq .cap b { display: block; font-weight: 700; text-transform: uppercase; font-size: 25px; margin-bottom: 3px; }
.sq .call { background: ACCENT; color: #fff; border: 3px solid #000; border-radius: 12px; padding: 12px 16px 14px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30px; line-height: 1.05; text-align: center; }
.sq .pt { display: flex; gap: 12px; align-items: flex-start; font-family: 'Oswald'; font-weight: 300; font-size: 25px; line-height: 1.2; }
.sq .pt b { font-weight: 700; text-transform: uppercase; }
""".replace("ACCENT", ACCENT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'html,body{{margin:0;background:#fff;font-family:"Source Sans 3",sans-serif}}{SQ_CSS}</style></head><body>{body}</body></html>')


def swm_over(size=230):
    return f'<div class="swm" style="font-size:{size}px">PREVIEW</div>'


def shot(src, w):
    return f'<div class="shot" style="width:{w}px"><img src="{src}"></div>'


def cover_square(mock):
    chips = "".join(f'<div class="dchip"><i>{k}</i>{PNAME[k]}</div>' for k in (1, 2, 3))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div style="position:absolute;left:48px;top:66px;width:904px;height:606px;background:{ACCENT};border-radius:16px"></div>'
        f'<div style="position:absolute;left:66px;top:84px;width:568px;height:570px;background:#fff;border-radius:12px;border:3px solid #000"></div>'
        f'<div style="position:absolute;left:80px;top:98px;width:540px;height:540px">{hero_svg("540")}</div>'
        f'<div style="position:absolute;left:656px;top:96px;width:278px;display:flex;flex-direction:column;gap:11px">{chips}</div>'
        f'<div class="rib" style="left:660px;top:470px;font-size:38px;transform:rotate(-2deg);width:270px">No prep</div>'
        f'<div class="rib" style="left:660px;top:548px;font-size:38px;transform:rotate(-2deg);width:270px">Keys included</div>'
        f'<div class="shot" style="position:absolute;left:470px;top:462px;width:136px;transform:rotate(4deg);box-shadow:5px 5px 0 #000"><img src="{mock}"></div>'
        f'<div style="position:absolute;left:24px;width:952px;top:696px;text-align:center">'
        f'<div class="hd" style="font-size:40px;letter-spacing:.03em">Music Sub Plans · Grades K–5</div>'
        f'<div class="hd" style="font-size:108px;letter-spacing:-.01em;line-height:.95;margin-top:6px;white-space:nowrap">Emergency Folder</div></div>'
        f'<div class="ser" style="top:868px">{BRAND} · No-Tech Sub Plan Series</div>'
        f'<div class="band">Grades K–5 <em>·</em> 3 plans <em>·</em> 2 levels <em>·</em> {TOTAL} pages</div></div>')


def preview_square_1(img):
    pts = [("Timed steps", "Every step shows its minutes."), ("Words to say", "The sub reads the italic lines aloud."),
           ("Core or optional", "Short class or full class: the sub picks."), ("No music skills", "Reading, timing and keeping the room working.")]
    right = "".join(f'<div class="pt"><div class="num" style="flex:0 0 52px">{i + 1}</div><div><b>{a}</b><br>{b}</div></div>' for i, (a, b) in enumerate(pts))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:70px;margin-top:24px">A script any sub can run</div>'
        f'<div class="sub" style="font-size:26px;margin-top:6px">A real plan script, shown full size</div>'
        f'<div style="position:absolute;left:52px;top:200px">{shot(img, 536)}</div>'
        f'<div style="position:absolute;left:660px;top:214px;width:290px;display:flex;flex-direction:column;gap:22px">'
        f'<div class="call">3 plans<br>short or full<br>K–2 and 3–5</div>{right}</div>'
        f'{swm_over(230)}<div class="band">No prep <em>·</em> no tech <em>·</em> {ALL_LO} to {ALL_HI} minutes</div></div>')


def preview_square_2(imgs):
    steps = [("Fill in the front", "Start page, schedule, seating chart, routines."), ("Pick a plan", "Plans at a glance: short or full, K–2 or 3–5."),
             ("Leave the folder", "The sub fills in the class log and day report.")]
    cols = "".join(f'<div style="width:272px;display:flex;flex-direction:column;align-items:center;gap:12px"><div class="num">{i + 1}</div>'
                   f'{shot(imgs[i], 272)}<div class="cap"><b>{steps[i][0]}</b>{steps[i][1]}</div></div>' for i in range(3))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:24px">How it works</div>'
        f'<div class="sub" style="font-size:26px;margin-top:6px">Set it up once, keep it ready all year</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;padding-bottom:70px">'
        f'<div style="display:flex;gap:44px;align-items:flex-start">{cols}</div>'
        f'<div style="display:flex;gap:12px;flex-wrap:nowrap">' + "".join(f'<div class="pill">{t}</div>' for t in ["Seating charts", "Routines", "Exit tickets", "Answer keys"]) + '</div></div>'
        f'{swm_over(230)}<div class="band">Nothing to plug in <em>·</em> nothing to play <em>·</em> nothing to sing</div></div>')


def preview_square_3(imgs):
    cells = "".join(f'<div style="width:196px">{shot(src, 196).replace("8px 8px 0 #000", "5px 5px 0 #000")}'
                    f'<div class="lbl" style="font-size:17px;margin-top:9px">{lab}</div></div>' for src, lab in imgs)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:26px">What’s included</div>'
        f'<div class="sub" style="font-size:27px;margin-top:8px">{TOTAL} printable pages with teacher notes</div>'
        f'<div style="flex:1;display:flex;align-items:center;padding-bottom:70px"><div class="tg">{cells}</div></div>'
        f'{swm_over(230)}<div class="band">{TOTAL} pages <em>·</em> US Letter PDF <em>·</em> prints in black &amp; white</div></div>')


SHOTS1 = ["p1s"]
SHOTS2 = ["start", "glance", "log"]
SHOTS3 = ["seat1", "rout1", "glance", "p1s", "p2a", "p3b", "tix1", "log"]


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


GRADES = ["kindergarten", "2nd-grade", "3rd-grade", "5th-grade"]
SUBJECTS = ["Music"]
TAGS = ["Classroom Management", "Classroom Forms", "Lessons", "Worksheets", "Printables", "Handouts"]


def tpt_json(pages):
    return {
        "price": PRICE, "license_price": PRICE,
        "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS,
        "formats": ["PDF"], "pages": pages, "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


PARTS = [("Cover and teacher notes", "cover", "teacher", "what it is, set-up in 20 minutes, the page guide"),
         ("Front pages", "start", "glance", "sub start page, class schedule, 2 seating charts, 2 routines pages, plans at a glance"),
         ("Plan 1 · Listen & Move", "p1s", "p1b", "script, K–2 sheet, 3–5 sheet"),
         ("Plan 2 · Echo & Create", "p2s", "p2b", "script, K–2 sheet, 3–5 sheet"),
         ("Plan 3 · Music Detectives", "p3s", "p3b", "script with a read-aloud story, K–2 sheet, 3–5 sheet"),
         ("Fillers and exit tickets", "fill", "tix2", "6 games, early-finisher menu, 6 K–2 and 6 3–5 exit tickets"),
         ("Sub notes", "log", "report", "class log and day report"),
         ("Answer keys", "keys", "keys", "all three plans and both ticket pages"),
         ("Terms of use and thank you", "terms", "terms", "")]


def rng(f, l):
    return f"page {IX[f]}" if f == l else f"pages {IX[f]}–{IX[l]}"


DESC = f"""Out sick and no time to write sub plans? This emergency folder holds everything a substitute needs to teach your music classes with no music skills, no instruments, no devices and no recordings: where things are, who sits where, how your room runs, and three ready-to-teach plans with the exact words to say.

WHAT'S INCLUDED ({TOTAL} pages, PDF, US Letter)
• Cover and teacher notes with a 20-minute set-up (2 pages)
• Sub start page and class schedule, for you to fill in (2 pages)
• Two seating charts: desks in rows ({ROWS_N * COLS_N} seats) and curved risers or rug ({sum(ARCS) + FLOOR_N} places) (2 pages)
• Two routines pages with tick-box menus: coming in, getting attention, voice levels, helpers, bathroom, finishing early, leaving, drills (2 pages)
• Plans at a glance: the sub picks a plan in one minute (1 page)
• 3 flexible plans, each with a timed script and a K–2 and a 3–5 student sheet (9 pages)
• Fillers: six no-prep games and an early-finisher menu (1 page)
• Exit tickets: 6 for grades K–2 and 6 for grades 3–5 (2 pages)
• Sub notes: class log and day report to leave for you (2 pages)
• Answer keys for every sheet and ticket (1 page)
• Terms of use and thank you (1 page)

THE THREE PLANS
• Plan 1, Listen & Move: steady beat, loud and soft, fast and slow. K–2 circle loud or soft and fast or slow; 3–5 order dynamics, solve beat math and match tempo words
• Plan 2, Echo & Create: syllable claps, four body-percussion sounds and patterns. K–2 count claps and continue patterns; 3–5 read and perform body-percussion scores and compose their own
• Plan 3, Music Detectives: careful listening with an original read-aloud story. K–2 tick the sounds they hear; 3–5 order the sounds, name the voice and count

FLEXIBLE BY DESIGN
Every step is marked CORE or OPTIONAL. Do the core steps only for a short class ({MIN_SHORT[1]} to {MIN_SHORT[3]} minutes) or every step for a full one (up to {ALL_HI} minutes). Any plan works for any class, and the K–2 and 3–5 sheets can be mixed on the same day.

• Grades K–5 · Evergreen: nothing is tied to a month or season
• Prints well in black and white
• All plans, sheets and the story are original. No songs, lyrics or characters from any other work

Part of the Hudson Beat No-Tech Sub Plan Series. Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this. Follow the Hudson Beat store for new music resources every week."""


def upload_md():
    contents = "\n".join(f"- {a}: {rng(f, l)}" + (f" ({u})" if u else "") for a, f, l, u in PARTS)
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 155)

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

Kindergarten, 2nd, 3rd, 5th (`kindergarten`, `2nd-grade`, `3rd-grade`, `5th-grade` in tpt.json). TpT allows 4 boxes, so these mark both ends of K–5 and the K–2 / 3–5 split; tick 1st and 4th by hand if the form allows more.

## 4. Subjects

Music

## 5. Tags

{", ".join(TAGS)}

## 6. Format and answer key

PDF, {TOTAL} pages, answer key included.

## 7. Price

${PRICE} (single license; multiple-license price the same in tpt.json). Evergreen: no seasonal word, no date.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the rows seating chart, the Plan 1 sub script, the Plan 2 sheet for grades 3–5 and the answer keys.

## 9. Contents

{contents}

## 10. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Cover picture is the product's own pages drawn in code (no library picture): the art library's USAGE.md line for 155.
- [ ] Run `node tools/tpt.js publish tpt/155-music-sub-plans-emergency-folder --dry-run` first to confirm the tags and tax code.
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
    pdf_png(PDF, IX["glance"], "mock", 60 if LOW_RES else 100)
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
      const BOX = '.drawbox, .two, .cells, .scl, .kvg, .tkg, .story, .wbox, .fb, .gk, .tile, .box, .top, .doc table, .doc p, .doc ul, .doc ol, .fbox, .draw, .ticket, .tk, .tempo, .chips, .scale, .cell, .tb, .bnote, .leg, .certf, .gsv, .pbar';
      const FILL = '.cb, .opt, .row, .kv, .ln2, .drawbox, .two, .cells, .scl, .kvg, .tkg, .story, .tk, .seat, .seatgrid, .wbox, .fb, .gk, .tile, .box, .fbox, .draw, .ticket, .tempo, table, .wl, .chips, .scale, .fam, .cell, .tb, .bnote, .leg, .certf, .gsv, .pbar, .lgrid, .trow';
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
        pg.querySelectorAll('svg.riser').forEach(sv => { const sr = sv.getBoundingClientRect(); const rs = sv.querySelectorAll('rect.rs'); if (rs.length !== 24) res.push(`page ${i + 1}: ${rs.length} riser seats drawn, need 24`); rs.forEach((e, j) => { const r = e.getBoundingClientRect(); if (r.left < sr.left + 4 || r.right > sr.right - 4 || r.top < sr.top + 4 || r.bottom > sr.bottom - 4) res.push(`page ${i + 1}: riser seat ${j + 1} clipped by the drawing box`); if (r.width > 80 || r.height > 80) res.push(`page ${i + 1}: riser seat ${j + 1} stretched (${r.width.toFixed(0)}x${r.height.toFixed(0)}px)`); }); });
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
    for need in ("3 plans", "2 levels", f"{TOTAL} pages", "Grades K–5", "No prep", "Keys included", "Emergency Folder", "Music Sub Plans"):
        if need not in txt:
            errs.append(f"cover lacks '{need}'")
    if "tpt/" + "_art" in open(os.path.join(HERE, "gen.py")).read():
        errs.append("gen.py references the art library")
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




def verify_data():
    errs = []
    for p, st in STEPS.items():
        if len(st) != 6 or [s[2] for s in st if s[1]].count("Worksheet") != 1 or [s[2] for s in st if s[1]].count("Exit ticket") != 1:
            errs.append(f"plan {p}: needs 6 steps with the worksheet and the exit ticket as core steps")
        if not (18 <= MIN_SHORT[p] <= 25) or not (30 <= MIN_FULL[p] <= 45):
            errs.append(f"plan {p}: short {MIN_SHORT[p]} / full {MIN_FULL[p]} minutes outside the target")
    if any(a not in ("LOUD", "SOFT") for _, a in P1_SOUNDS) or any(a not in ("FAST", "SLOW") for _, a in P1_PACE):
        errs.append("plan 1 answers must be LOUD/SOFT and FAST/SLOW")
    if not (2 <= sum(a == "LOUD" for _, a in P1_SOUNDS) <= 4) or sum(a == "FAST" for _, a in P1_PACE) != 2:
        errs.append("plan 1 sheet: balance of loud/soft and fast/slow answers")
    if sorted(DYN_SHOWN) != list(range(6)) or DYN_SHOWN == list(range(6)) or sorted(TEMPO_SHOWN) != list(range(6)) or sorted(MEAN_SHOWN) != list(range(6)):
        errs.append("plan 1: dynamics, tempo and meaning lists must be scrambled permutations")
    if any(b * s % 60 for b, s in BPM_Q) or BPM_ANS != [10, 60, 30, 10, 20, 6]:
        errs.append(f"plan 1 beat math answers changed: {BPM_ANS}")
    if [d[0] for d in DYN] != ["pp", "p", "mp", "mf", "f", "ff"]:
        errs.append("dynamics must run softest to loudest")
    if [w.split("-") for w in P2_WORDS] and P2_CLAPS != [1, 2, 3, 2, 3, 1, 4, 3]:
        errs.append(f"plan 2 syllable counts changed: {P2_CLAPS}")
    for p, nx in zip(P2_PATS, P2_NEXT):
        shown = [cont(p, j) for j in range(P2_SHOWN)]
        if len(set(p)) < 2 or len(nx) != 2 or shown + nx != [cont(p, j) for j in range(P2_SHOWN + 2)]:
            errs.append(f"plan 2 pattern {p} does not continue as keyed")
    for l in SCORE:
        if len(l) != 8 or set(l) - set("PCSTR"):
            errs.append(f"score line {l} must be 8 beats of P C S T R")
    if sorted(SC_STOMPS)[-1] == sorted(SC_STOMPS)[-2] or sorted(SC_RESTS)[-1] == sorted(SC_RESTS)[-2]:
        errs.append("score: the line with the most stomps and with the most rests must be unique")
    if (SC_CLAPS, SC_MOST_T, SC_MOST_R) != ([4, 4, 2, 2], 4, 3):
        errs.append(f"score answers changed: {SC_CLAPS} {SC_MOST_T} {SC_MOST_R}")
    if any(len(h) != 4 for h in HALVES) or len(set(HALVES)) != 3:
        errs.append("plan 2 part B halves must be three different 4-beat lines")
    for w in SWORDS:
        if scount(w) < 1:
            errs.append(f"story lacks {w}")
    for w in DECOYS:
        if scount(w):
            errs.append(f"decoy {w} appears in the story")
    if sorted(TICK_SHOWN) != sorted(SWORDS + DECOYS) or sorted(ORDER_SHOWN) != sorted(SWORDS) or ORDER_SHOWN == S_ORDER:
        errs.append("plan 3 lists must be scrambled permutations of the sound words")
    if sorted([scount(w) for w in SWORDS])[-1] == sorted([scount(w) for w in SWORDS])[-2]:
        errs.append("story: one sound word must happen most often")
    if (S_ORDER, S_MOST, S_MOST_N, scount("KNOCK")) != (["KNOCK", "WHOOSH", "SPLASH", "BUZZ", "CRUNCH", "BOOM"], "KNOCK", 3, 3):
        errs.append(f"story answers changed: {S_ORDER} {S_MOST} {S_MOST_N}")
    if set(VOICE) != set(SWORDS) or set(VOICE.values()) != {"LOUD", "SOFT"}:
        errs.append("every story sound needs a LOUD or SOFT voice, both used")
    wc = len(STORY_TEXT.split())
    if not 60 <= wc <= 140:
        errs.append(f"story is {wc} words")
    if ROWS_N * COLS_N != 30 or sum(ARCS) != 24:
        errs.append("seat counts changed")
    for band in ("k2", "35"):
        if len(tix_list(band)) != 6 or sorted(set(t[0] for t in tix_list(band))) != [1, 2, 3]:
            errs.append(f"exit tickets {band}: need 6, two for each plan")
    if SYM_COUNT_T("TCTCTCTR") != 4 or tix_list("35")[2][3] != "4" or tix_list("35")[1][3] != "8" or tix_list("k2")[2][3] != "2":
        errs.append("exit ticket answers changed")
    vx, vy, vw, vh = riser_viewbox()
    seats = riser_geometry()[2]
    if len(seats) != 24:
        errs.append(f"riser drawing has {len(seats)} seats, need 24")
    for j, (_, _, _, (l, t, r, b)) in enumerate(seats, 1):
        if l < vx + RISER_PAD - 0.5 or t < vy + RISER_PAD - 0.5 or r > vx + vw - RISER_PAD + 0.5 or b > vy + vh - RISER_PAD + 0.5:
            errs.append(f"riser seat {j} extends past the drawing box padding")
    if 520 > 612 - 2 * 0.35 * 72:
        errs.append("riser drawing wider than the page margins")
    return errs


def key_text_errors(flat):
    errs = []
    kp = flat[IX["keys"] - 1]
    for title, items in key_items():
        if norm(title).lower() not in kp.lower():
            errs.append(f"key page: heading '{title}' missing")
        for a, b in items:
            if norm(f"{a} {b}") not in kp:
                errs.append(f"key page: '{a} {b}' not printed")
    # the printed question text of each plan-1 sheet and plan-3 lists equal the data
    for p, (t, a) in zip(range(6), P1_SOUNDS):
        if norm(t[0].upper() + t[1:]) not in flat[IX["p1a"] - 1]:
            errs.append(f"p1a: phrase '{t}' missing")
    for w in P2_WORDS:
        if norm(w) not in flat[IX["p2a"] - 1]:
            errs.append(f"p2a: word '{w}' missing")
    for l in SCORE:
        t = " ".join(SYM[c] for c in l)
        if norm(t) not in flat[IX["p2b"] - 1]:
            errs.append(f"p2b: score line {l} not printed")
    for b, s in BPM_Q:
        if f"{b} beats per minute, for {s} seconds" not in flat[IX["p1b"] - 1]:
            errs.append(f"p1b: beat math {b}/{s} missing")
    sp = flat[IX["p3s"] - 1]
    for s, _ in STORY:
        if re.sub(r"\s+([,.!?])", r"\1", norm(re.sub(r"\b(KNOCK|WHOOSH|SPLASH|BUZZ|CRUNCH|BOOM)\b", lambda m: m.group(0) + " " + VOICE[m.group(0)], s))) not in re.sub(r"\s+([,.!?])", r"\1", sp):
            errs.append(f"p3s: story sentence not printed with its voice marks: {s[:30]}")
    for band, k in (("k2", "tix1"), ("35", "tix2")):
        for p, q, lab, a, _ in tix_list(band):
            if norm(re.sub(r"<[^>]+>", "", q)) not in flat[IX[k] - 1]:
                errs.append(f"{k}: ticket text missing: {q[:30]}")
    return errs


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
    for p in (1, 2, 3):
        sp = flat[IX[f"p{p}s"] - 1]
        mins = [int(x) for x in re.findall(r"(\d+) min\b", sp)]
        if sum(mins) != MIN_FULL[p] or len(mins) != 6:
            errs.append(f"plan {p} script minutes add to {sum(mins)} over {len(mins)} steps, not {MIN_FULL[p]}")
        if f"{MIN_SHORT[p]} minutes" not in sp or f"{MIN_FULL[p]} minutes" not in sp:
            errs.append(f"plan {p} script lacks its short/full times")
        if len(re.findall(r"\bCORE\b", sp)) - 1 != sum(1 for s in STEPS[p] if s[1]) or sp.count("OPTIONAL") != sum(1 for s in STEPS[p] if not s[1]):
            errs.append(f"plan {p} script: CORE/OPTIONAL tags do not match the data")
        for k in (f"p{p}a", f"p{p}b", "keys", "tix1", "tix2", "fill" if p == 1 else "keys", "rout2"):
            if f"page {IX[k]}" not in sp:
                errs.append(f"plan {p} script does not point to {k} (page {IX[k]})")
        for band in "ab":
            if f"Answer key on page {IX['keys']}" not in flat[IX[f'p{p}{band}'] - 1]:
                errs.append(f"plan {p}{band}: answer key reference missing")
    gl = flat[IX["glance"] - 1]
    for p in (1, 2, 3):
        for need in (f"{MIN_SHORT[p]} min", f"{MIN_FULL[p]} min", f"page {IX[f'p{p}s']}", f"{IX[f'p{p}a']}, {IX[f'p{p}b']}"):
            if need not in gl:
                errs.append(f"plans at a glance: plan {p} lacks '{need}'")
    tn = flat[1]
    for a, f, l, _ in [("", "start", "glance", 0), ("", "p1s", "p1b", 0), ("", "p2s", "p2b", 0), ("", "p3s", "p3b", 0), ("", "fill", "tix2", 0), ("", "log", "report", 0)]:
        if prange(f, l) not in tn:
            errs.append(f"teacher notes: pages {prange(f, l)} not found")
    if f"{TOTAL} pages" not in tn or f"{ALL_LO} to {ALL_HI} minutes" not in tn:
        errs.append("teacher notes: total page count or class length missing")
    html = open(os.path.join(BUILD, "resource.html")).read()
    want_seats = ROWS_N * COLS_N + FLOOR_N + sum(ARCS)
    drawn = count(html, 'class="seat"') + count(html, 'class="rs"')
    if drawn != want_seats:
        errs.append(f"seats drawn: {drawn}, expected {want_seats}")
    sc1 = flat[IX["seat1"] - 1]
    sc2 = flat[IX["seat2"] - 1]
    if f"{ROWS_N * COLS_N} seats in {ROWS_N} rows of {COLS_N}" not in sc1 or f"{sum(ARCS)} seats on three curved rows plus {FLOOR_N} floor spots = {sum(ARCS) + FLOOR_N} places" not in sc2:
        errs.append("seating chart counts in the text do not match what is drawn")
    alltext = " ".join(flat).lower()
    for bad in BANNED:
        if re.search(rf"\b{bad}\b", alltext):
            errs.append(f"resource text mentions '{bad}'")
    if re.search(r"\bai\b", alltext) or "%" in alltext:
        errs.append("resource text mentions AI or a percentage")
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
        title = m.group(1).strip()
        if len(title) > 80 or int(m.group(2)) != len(title) or title != LISTING_TITLE:
            errs.append(f"UPLOAD.md: title length/count wrong ({len(title)})")
        if len(title) > 80:
            errs.append("title over 80")
    m2 = re.search(r"^## 2\. Description\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m2:
        errs.append("UPLOAD.md: description block missing")
    else:
        d = m2.group(1)
        low = d.lower()
        if any(re.search(rf"\b{b}\b", low) for b in BANNED) or re.search(r"\bai\b", low):
            errs.append("UPLOAD.md: description uses a banned word")
        for need in (f"({TOTAL} pages", "leave a rating", "Follow the Hudson Beat store", "(9 pages)", "(2 pages)", "(1 page)",
                     f"{ROWS_N * COLS_N} seats", f"{sum(ARCS) + FLOOR_N} places", f"{MIN_SHORT[1]} to {MIN_SHORT[3]} minutes", f"up to {ALL_HI} minutes", "Part of the Hudson Beat"):
            if need not in d:
                errs.append(f"UPLOAD.md: description lacks '{need}'")
        pg_counts = [int(x) for x in re.findall(r"\((\d+) pages?\)", d.split("WHAT'S INCLUDED", 1)[1].split("THE THREE PLANS")[0])]
        if sum(pg_counts) != TOTAL:
            errs.append(f"UPLOAD.md: described page counts add to {sum(pg_counts)}, not {TOTAL}")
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
    nk = sum(len(i) for _, i in key_items())
    print(f"CHECK OK: {nk} printed answers read back from the key page and equal to the data (loud/soft, fast/slow, dynamics order, beat math, tempo match, "
          f"{len(P2_WORDS)} syllable counts, {len(P2_PATS)} pattern continuations, {len(SCORE)} score lines, {len(SWORDS)} story sounds, 12 exit tickets); "
          f"3 plans of {'/'.join(f'{MIN_SHORT[p]}-{MIN_FULL[p]}' for p in (1, 2, 3))} min with CORE/OPTIONAL tags checked; seat boxes drawn = {ROWS_N * COLS_N + FLOOR_N + sum(ARCS)}; "
          f"{TOTAL} Letter pages, footers, page references ok; only Oswald/Source Sans 3, all embedded; preview {len(PREVIEW_PICKS)} watermarked pages; "
          f"images 2000x2000, edges ok; layout ok; tpt.json and UPLOAD.md ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
