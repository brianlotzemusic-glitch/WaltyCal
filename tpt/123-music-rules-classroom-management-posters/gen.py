#!/usr/bin/env python3
"""Music Rules and Classroom Management Posters (TpT 123): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json, QA.md) into this folder
    python3 gen.py --check   re-read the rendered pages and verify drawings (rhythm echo staff, voice-level meters, reward path), counts,
                             cross-references, listing files and the layout of every page and image

Typographic and drawn in code: no pictures of real-world objects, no people, no instruments, no art files. Icons are circles, arrows,
checkmarks, bars and rings. Fonts: OFL files in ../fonts. QA.md is a facts note only (no verdict).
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

SLUG = "music-rules-classroom-management-posters"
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
ACCENT = "#3A4DB0"       # indigo (112 yellow, 113 teal, 114/118 icy blue, 115 amber, 116 coral, 117 violet, 119 green, 120 raspberry, 121 lime)
TINT = "#E2E6F7"
LIGHT = "#AEB9F0"
TITLE = "Music Rules and Classroom Management Posters"
LISTING_TITLE = "Music Rules & Classroom Management Posters | Behavior, Procedures, Signals K-6"
PRICE = "3.50"
TAGS = ["Posters", "Classroom Management", "Bulletin Board Ideas", "Printables", "Back to School", "Social Skills"]
SUBJECTS = ["Music", "Instrumental Music", "Classroom Community"]
GRADES = ["kindergarten", "2nd-grade", "4th-grade", "6th-grade"]

# ------------------------------------------------------------------ data (single source of truth)
# Each poster: key, title lines, short chip name, idea line (black box), motto (bottom strip), page name
POSTERS = [
    dict(key="rules", lines=["Our Music", "Class Rules"], chip="Class Rules", idea="Five rules help every musician learn and have fun together.",
         motto="Listen. Respect. Care. Follow. Try. That is how we make music together."),
    dict(key="enter", lines=["Enter and", "Exit Quietly"], chip="Enter and Exit", idea="Quiet starts and quiet finishes give us more time for music.",
         motto="We walk in ready and we walk out calm."),
    dict(key="care", lines=["Instrument", "Care"], chip="Instrument Care", idea="Every instrument is shared. Treat each one gently, every time.",
         motto="Tell the teacher right away if something is broken."),
    dict(key="ears", lines=["Listening", "Ears"], chip="Listening Ears", idea="Good musicians listen first. Turn your listening on.",
         motto="Eyes, mouth, body and mind: all ready to listen."),
    dict(key="hand", lines=["Raise", "Your Hand"], chip="Raise Your Hand", idea="Everyone gets a turn to share. Hand up, voice off, wait to be called.",
         motto="Hand up. Voice off. Wait for your turn."),
    dict(key="freeze", lines=["Freeze", "Signal"], chip="Freeze Signal", idea="When you hear the signal, everything stops and every eye finds the teacher.",
         motto="Freeze, look, listen. Then we go on."),
    dict(key="echo", lines=["Rhythm Echo", "Attention Signal"], chip="Rhythm Echo", idea="The teacher claps a pattern. The class echoes it back and gets ready to listen.",
         motto="Clap it back. Hands still. Eyes up."),
    dict(key="turns", lines=["Sharing and", "Taking Turns"], chip="Taking Turns", idea="Music is better when everyone gets a fair turn.",
         motto="My turn, your turn, our turn."),
    dict(key="voice", lines=["Voice Levels", "0–4"], chip="Voice Levels", idea="The teacher shows a number. Match your voice to the level.",
         motto="Today we are at Level ______."),
    dict(key="clean", lines=["Clean-Up", "Steps"], chip="Clean-Up Steps", idea="Many hands make quick work. Five steps, then we are done.",
         motto="Leave it ready for the next musician."),
    dict(key="concert", lines=["Our Concert", "Behavior"], chip="Concert Behavior", idea="A good audience helps every performer feel proud.",
         motto="A great audience listens, respects and applauds."),
    dict(key="growth", lines=["Growth Mindset", "in Music"], chip="Growth Mindset", idea="Mistakes help us learn.",
         motto="I can't do it yet, but I am learning."),
]
PK = {p["key"]: p for p in POSTERS}
NPOST = len(POSTERS)
POSTER_TITLE = {p["key"]: " ".join(p["lines"]) for p in POSTERS}

RULES = [("We listen.", "Eyes on the speaker. Ears open. Voices quiet while others talk or play."),
         ("We respect each other.", "Kind words and kind actions. Everyone's ideas matter."),
         ("We care for our things.", "Instruments and materials are handled gently and put away."),
         ("We follow directions the first time.", "When we hear the signal, we stop and listen."),
         ("We try our best.", "Mistakes are welcome. Keep trying and keep learning.")]
ENTER = [("Walk in calmly", "No running. Hands and feet to yourself."), ("Go to your spot", "Find your place right away."), ("Sit and wait silently", "Eyes front. Ready to learn.")]
EXIT = [("Freeze and listen", "Stop when the teacher gives the signal."), ("Put things away", "Everything goes back where it belongs."), ("Line up quietly", "Wait to be dismissed, then walk out calmly.")]
CARE = [("Gentle hands", "Hold it and carry it with care."), ("Wait for the signal", "Play only when the teacher says."),
        ("Right way only", "Use it the way we practiced."), ("Safe place", "Keep it away from edges and the floor."),
        ("Only your own", "Touch only the instrument you are given."), ("Put it back", "Return it to its place when we finish.")]
EARS = [("Eyes", "Look at the speaker or the performers."), ("Mouth", "Quiet while others talk or play."), ("Body", "Still and calm, hands and feet to yourself."), ("Mind", "Think about what you hear.")]
HAND = [("Raise your hand", "Keep your voice off.", "up"), ("Wait quietly", "The teacher will call your name.", "dots"),
        ("Speak when called", "Use a clear class voice, Level 3.", "rings"), ("Listen to others", "Then it is someone else's turn.", "check")]
FREEZE = [("Stop moving", "Freeze your body right where you are."), ("Stop talking and playing", "Silence, so everyone can hear."),
          ("Eyes on the teacher", "Look and listen for what comes next."), ("Hold still", "Stay frozen until the teacher says “Thank you.”")]
ECHO_STEPS = [("Teacher claps", "The teacher claps the four-beat pattern once."), ("Class echoes", "Everyone claps the same pattern back."), ("Hands still", "Rest your hands and look at the teacher.")]
TURNS = [("Wait for your turn", "Watch and listen while others go."), ("Take your turn", "Use it gently for the time agreed."),
         ("Pass it on", "Hand it over and say “Your turn.”"), ("Cheer each other on", "Encourage. Never tease.")]
VOICES = [(0, "Silent", "Listening to the teacher or the music. No talking.", "#7C8590", "#fff"),
          (1, "Whisper", "Only the person next to you can hear.", "#3E8EDD", "#fff"),
          (2, "Partner voice", "Talking quietly with a partner or a small group.", "#2E9E5B", "#fff"),
          (3, "Class voice", "Clear and calm, so the whole class can hear you.", "#F2B134", "#000"),
          (4, "Singing voice", "Only for singing and performing. Big and bright, never a shout.", "#D8452B", "#fff")]
CLEAN = [("Freeze", "Stop playing and listen for instructions."), ("Put away", "Return everything to where it belongs."), ("Check", "Look around your spot. Pick up anything left behind."),
         ("Reset", "Leave your space tidy for the next class."), ("Wait", "Sit or stand quietly until you are dismissed.")]
CONCERT = [("Before", [("Walk in quietly", ), ("Sit where you are asked", ), ("Be ready to listen", )]),
           ("During", [("Eyes on the performers", ), ("Quiet voices and still bodies", ), ("Wait until the end to clap", )]),
           ("After", [("Clap to say thank you", ), ("Stay seated until dismissed", ), ("Say something kind", )])]
SWAPS = [("I can't do this.", "I can't do this yet."), ("I made a mistake.", "Mistakes help me learn."),
         ("This is too hard.", "I will try a new way."), ("I'm not good at it.", "I get better when I practice.")]
STAIRS = ["Try", "Practice", "Mistake", "Learn", "Improve"]
PROMISES = ["Listen carefully.", "Be kind and respectful.", "Take care of instruments and materials.", "Follow directions the first time.", "Try my best and learn from mistakes."]

# two-minute routine (seconds) and where to hang / how to teach each poster
ROUTINE = [("Tell", 20, "say what the procedure is and why it helps"), ("Show", 40, "model it, then model it the wrong way for a laugh"),
           ("Practice", 40, "the whole class tries it once, then once more faster"), ("Praise", 20, "name what the class did well")]
HANG = {
    "rules": ("Beside the door, at student eye level", "Read one rule at a time. Ask students to show what it looks like, then praise a class that follows one."),
    "enter": ("Next to the door", "Have the class go out and come in again as practice, then praise the quietest entrance."),
    "care": ("Near where instruments are kept", "Show one careful carry and one careless carry (without an instrument if you like), and ask which is safer."),
    "ears": ("Front of the room", "Count the four parts together: eyes, mouth, body, mind. Practice a 10-second silent listen."),
    "hand": ("Beside the board", "Ask a question and call only on raised hands. Wait for the hand every time for the first week."),
    "freeze": ("Near the teacher's spot", "Pick your signal (a word, a sound or a hand sign). Play a freeze game and praise the fastest, quietest stop."),
    "echo": ("Near the teacher's spot", "Clap the pattern, let the class echo it, then rest. Say “ta ta ti-ti ta” as you clap."),
    "turns": ("Near shared materials", "Use a passed object or a clapped beat to show turn order. Praise a fair turn."),
    "voice": ("Front of the room, eye level", "Say one sentence at each level, 0 to 4. Point to a number and let the class answer at that level."),
    "clean": ("Near the storage area", "Say the five steps together, then time a practice clean-up with a calm count."),
    "concert": ("Hall or music room, before a performance", "Go through Before, During and After. Practice clapping only at the end."),
    "growth": ("Back or side wall", "Read the four swaps aloud. Ask each student to change one “I can't” into “I can't yet.”"),
}

# rhythm echo pattern: q = quarter note (ta), e = eighth note (ti), always in a pair on one beat
ECHO_KINDS = ["q", "q", "e", "e", "q"]
ECHO_SYL = ["ta", "ta", "ti", "ti", "ta"]
BEATS = {"q": 1.0, "e": 0.5}
HEAD_CP = {"q": 0xE0A4, "e": 0xE0A4}
TIME_SIG = (4, 4)

# ------------------------------------------------------------------ pages and numbering
PLAN = ["cover", "teacher"] + [f"poster{i}" for i in range(1, NPOST + 1)] + ["promise", "tracker", "thanks", "terms"]
PAGEOF = {k: i + 1 for i, k in enumerate(PLAN)}
TOTAL_PAGES = len(PLAN)
PAGE_NAMES = {"cover": "Cover", "teacher": "Teacher Page", "promise": "Class Promise Certificate", "tracker": "Behavior Tracker and Reward Chart",
              "thanks": "Thank You and Please Rate", "terms": "Terms of Use"}
for _i, _p in enumerate(POSTERS, 1):
    PAGE_NAMES[f"poster{_i}"] = f"Poster {_i}: {POSTER_TITLE[_p['key']]}"
SHOT_PAGES = {k: v for k, v in PAGEOF.items() if k != "cover"}
PREVIEW_ORDER = ["poster1", "poster7", "poster9", "tracker"]
PKEY_PAGE = {p["key"]: PAGEOF[f"poster{i}"] for i, p in enumerate(POSTERS, 1)}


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
.small { font-size: 9.5pt !important; color: #333; }
.page.tp p, .page.tp li { font-size: 10.4pt; line-height: 1.3; }
.page.tp h2 { font-size: 13pt; margin-top: 7pt; }
.rtn { display: flex; gap: 6pt; margin: 4pt 0 2pt; }
.rtn div { flex: 1; border: 1.3pt solid #000; border-radius: 7pt; padding: 3pt 7pt 4pt; font-size: 10pt; line-height: 1.2; }
.rtn div b { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12pt; letter-spacing: .04em; }
.rtn div b i { font-style: normal; color: ACCENT; margin-left: 4pt; }
table.hg { border-collapse: collapse; width: 100%; table-layout: fixed; margin: 3pt 0 4pt; }
table.hg th, table.hg td { border: 1pt solid #000; padding: 2.5pt 6pt; text-align: left; vertical-align: top; font-size: 9.4pt; line-height: 1.18; }
table.hg th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; letter-spacing: .04em; }
table.hg td:first-child { font-weight: 700; }
/* posters */
.poster { padding: 0.42in 0.6in 0.38in; }
.pw { display: flex; flex-direction: column; flex: 1; gap: 9pt; padding-bottom: 10pt; min-height: 0; }
.poster .pk { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; letter-spacing: .26em; font-size: 11.5pt; text-align: center; }
.poster .nm { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; line-height: 1.0; letter-spacing: .01em; text-align: center; margin-top: 4pt; }
.poster .nm div { white-space: nowrap; }
.poster .bar2 { border-top: 3pt solid #000; border-bottom: 3pt solid ACCENT; height: 8pt; margin-top: 6pt; }
.idea { background: #000; color: #fff; border-radius: 10pt; padding: 7pt 14pt 9pt; }
.idea p { margin: 0; font-size: 17pt; line-height: 1.2; font-weight: 700; text-align: center; }
.main { flex: 1; display: flex; flex-direction: column; gap: 9pt; min-height: 0; }
.main.noflex { flex: 0 0 auto; }
.motto { border: 1.6pt solid ACCENT; border-radius: 10pt; background: TINT; padding: 7pt 14pt 8pt; text-align: center; }
.motto p { margin: 0; font-size: 16pt; line-height: 1.2; font-weight: 700; }
.motto p b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .1em; font-size: 11.5pt; color: ACCENT; margin-right: 8pt; }
.row { flex: 1; display: flex; align-items: center; gap: 15pt; border: 1.6pt solid #000; border-radius: 12pt; padding: 0 15pt; min-height: 0; overflow: hidden; }
.row .ic { flex: 0 0 44pt; width: 44pt; height: 44pt; border-radius: 50%; background: ACCENT; color: #fff; display: flex; align-items: center; justify-content: center;
           font-family: 'Oswald'; font-weight: 700; font-size: 25pt; padding-top: 2pt; }
.row .ic svg { width: 28pt; height: 28pt; display: block; }
.row .tx b { display: block; font-size: 23pt; line-height: 1.1; font-weight: 700; }
.row .tx span { display: block; font-size: 14.5pt; line-height: 1.2; margin-top: 2pt; }
.row.alt .ic { background: #000; }
.draw { border: 1.4pt solid #000; border-radius: 10pt; background: #fff; overflow: hidden; flex: 0 0 auto; }
.draw svg { display: block; width: 100%; height: auto; }
.two { display: flex; flex-direction: column; gap: 9pt; flex: 1; min-height: 0; }
.panel { flex: 1; border: 1.6pt solid #000; border-radius: 12pt; overflow: hidden; display: flex; flex-direction: column; min-height: 0; }
.panel .ph { display: flex; align-items: center; gap: 10pt; background: ACCENT; color: #fff; padding: 5pt 14pt 6pt; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22pt; letter-spacing: .06em; line-height: 1.1; }
.panel .ph svg { width: 26pt; height: 26pt; }
.panel.dk .ph { background: #000; }
.panel .pr { flex: 1; display: grid; grid-template-columns: repeat(3, 1fr); min-height: 0; }
.panel .pc { padding: 8pt 12pt; border-left: 1.2pt solid #000; display: flex; flex-direction: column; gap: 4pt; min-height: 0; overflow: hidden; }
.panel .pc:first-child { border-left: 0; }
.panel .pc i { font-style: normal; width: 28pt; height: 28pt; border-radius: 50%; background: #000; color: #fff; display: flex; align-items: center; justify-content: center; font-family: 'Oswald'; font-weight: 700; font-size: 16pt; padding-top: 1pt; }
.panel .pc b { font-size: 18.5pt; line-height: 1.1; }
.panel .pc span { font-size: 13.5pt; line-height: 1.2; }
.cards { flex: 1; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: repeat(3, 1fr); gap: 9pt; min-height: 0; }
.cardx { border: 1.6pt solid #000; border-radius: 12pt; padding: 7pt 12pt; display: flex; flex-direction: column; gap: 4pt; min-height: 0; overflow: hidden; }
.cardx i { font-style: normal; width: 30pt; height: 30pt; border-radius: 50%; background: ACCENT; color: #fff; display: flex; align-items: center; justify-content: center; font-family: 'Oswald'; font-weight: 700; font-size: 18pt; padding-top: 1pt; flex: 0 0 auto; }
.cardx b { font-size: 21pt; line-height: 1.1; }
.cardx span { font-size: 14.5pt; line-height: 1.2; }
.cards3 { flex: 1; display: grid; grid-template-columns: repeat(3, 1fr); gap: 9pt; min-height: 0; }
.cols3 { flex: 1; display: grid; grid-template-columns: repeat(3, 1fr); gap: 9pt; min-height: 0; }
.col { display: flex; flex-direction: column; gap: 8pt; min-height: 0; }
.col .chd { background: ACCENT; color: #fff; border-radius: 10pt; text-align: center; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 27pt; letter-spacing: .06em; padding: 6pt 0 7pt; }
.col:nth-child(2) .chd { background: #000; }
.col .it { flex: 1; border: 1.6pt solid #000; border-radius: 12pt; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8pt; padding: 8pt 9pt; text-align: center; min-height: 0; overflow: hidden; }
.col .it svg { width: 34pt; height: 34pt; flex: 0 0 auto; }
.col .it span { font-size: 19pt; line-height: 1.15; font-weight: 700; }
.vrow { flex: 1; display: flex; align-items: center; gap: 14pt; border: 1.6pt solid #000; border-radius: 12pt; padding: 0 14pt 0 0; overflow: hidden; min-height: 0; }
.vrow .vn { flex: 0 0 70pt; align-self: stretch; display: flex; align-items: center; justify-content: center; font-family: 'Oswald'; font-weight: 700; font-size: 44pt; }
.vrow .tx { flex: 1; }
.vrow .tx b { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 23pt; line-height: 1.1; letter-spacing: .03em; }
.vrow .tx span { display: block; font-size: 13.5pt; line-height: 1.2; margin-top: 1pt; }
.vrow .mt { flex: 0 0 1.55in; height: 22pt; border: 1.6pt solid #000; border-radius: 11pt; position: relative; overflow: hidden; background: #fff; }
.vrow .mt i { position: absolute; left: 0; top: 0; bottom: 0; }
.words { padding: 4pt 0; text-align: center; font-family: 'Oswald'; font-weight: 700; font-size: 28pt; letter-spacing: .04em; line-height: 1.25; }
.words small { display: block; font-family: 'Oswald'; font-weight: 300; font-size: 12pt; letter-spacing: .12em; text-transform: uppercase; margin-bottom: 2pt; }
.words em { font-style: normal; color: ACCENT; }
.swaps { flex: 1; display: flex; flex-direction: column; gap: 8pt; min-height: 0; }
.swap { flex: 1; display: flex; align-items: stretch; gap: 8pt; min-height: 0; }
.swap .a, .swap .b { flex: 1; border: 1.6pt solid #000; border-radius: 10pt; display: flex; align-items: center; justify-content: center; text-align: center; padding: 0 10pt; font-size: 18pt; font-weight: 700; line-height: 1.12; overflow: hidden; }
.swap .a { color: #444; border-style: dashed; font-weight: 600; }
.swap .b { background: TINT; border-color: ACCENT; }
.swap .ar { flex: 0 0 34pt; display: flex; align-items: center; justify-content: center; }
.swap .ar svg { width: 30pt; height: 30pt; }
.conn { height: 0; }
/* certificate */
.cert { flex: 1; border: 5pt solid ACCENT; padding: 6pt; margin: 6pt 0 14pt; position: relative; min-height: 0; }
.cert .in { height: 100%; border: 1.5pt solid #000; padding: 0.3in 0.45in 0.28in; display: flex; flex-direction: column; align-items: center; text-align: center; min-height: 0; }
.cert .ck { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; letter-spacing: .3em; font-size: 13pt; }
.cert .ct { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 66pt; line-height: 1; margin-top: 6pt; letter-spacing: .02em; }
.cert .cb { width: 3.2in; border-top: 3pt solid #000; border-bottom: 3pt solid ACCENT; height: 9pt; margin: 14pt 0 14pt; }
.cert .ci { font-size: 17pt; line-height: 1.3; font-weight: 600; }
.cert .ci u { display: inline-block; width: 3in; border-bottom: 1.2pt solid #000; text-decoration: none; height: 16pt; vertical-align: bottom; }
.cert ul { list-style: none; padding: 0; margin: 10pt 0 14pt; width: 5.3in; text-align: left; flex: 1; display: flex; flex-direction: column; min-height: 0; }
.cert li { flex: 1; display: flex; align-items: center; gap: 14pt; font-size: 21pt; font-weight: 700; line-height: 1.15; padding: 4pt 0; border-bottom: 1pt dashed #999; }
.cert li:last-child { border-bottom: 0; }
.cert li i { flex: 0 0 24pt; width: 24pt; height: 24pt; border: 2pt solid #000; border-radius: 5pt; display: block; }
.cert .sg { margin-top: auto; display: flex; gap: 22pt; width: 100%; font-size: 12pt; }
.cert .sg div { flex: 1; border-top: 1.2pt solid #000; padding-top: 3pt; }
/* tracker */
table.tk { border-collapse: collapse; width: 100%; table-layout: fixed; margin: 6pt 0 8pt; }
table.tk th, table.tk td { border: 1.2pt solid #000; text-align: center; vertical-align: middle; }
table.tk th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 11pt; background: #000; color: #fff; letter-spacing: .06em; padding: 3pt 0; }
table.tk td.wk { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12pt; background: TINT; width: 0.9in; }
table.tk tr.r { height: 1.14in; }
table.tk td .dot { display: block; width: 0.5in; height: 0.5in; border: 1.6pt solid #000; border-radius: 50%; margin: 0 auto; }
.goal { display: flex; gap: 14pt; margin: 4pt 0 2pt; }
.goal div { flex: 1; font-size: 12pt; font-weight: 600; display: flex; gap: 6pt; align-items: flex-end; }
.goal div span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.path { margin-top: 8pt; }
.path h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13pt; margin: 4pt 0 5pt; letter-spacing: .02em; }
.pathg { display: grid; grid-template-columns: repeat(10, 1fr); gap: 7pt; }
.pathg .pd { aspect-ratio: 1; font-size: 16pt; border: 1.6pt solid #000; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-family: 'Oswald'; font-weight: 700; font-size: 14pt; padding-top: 1pt; }
.pathg .pd.ms { background: ACCENT; color: #fff; }
.pathg .pd.gl { background: #000; color: #fff; font-size: 8.5pt; letter-spacing: .04em; }
.cover { align-items: center; justify-content: space-between; padding: 0.55in 0.6in 0.5in; }
.store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.cpanel { align-self: stretch; margin: 0 -0.6in; background: ACCENT; border-top: 2.5pt solid #000; border-bottom: 2.5pt solid #000; padding: 20pt 0.6in 22pt; }
.cgrid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8pt; }
.cchip { background: #000; color: #fff; border-radius: 8pt; text-align: center; padding: 11pt 4pt 12pt; }
.cchip b { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22pt; line-height: 1.1; letter-spacing: .03em; }
.ctitle { text-align: center; }
.ctitle .a { font-family: 'Oswald'; font-weight: 700; font-size: 25pt; line-height: 1; letter-spacing: .02em; }
.ctitle .b { font-family: 'Oswald'; font-weight: 700; white-space: nowrap; font-size: 60pt; line-height: .95; letter-spacing: .01em; }
.ctitle .b2 { font-family: 'Oswald'; font-weight: 700; white-space: nowrap; font-size: 32pt; line-height: 1; letter-spacing: .02em; margin-top: 4pt; }
.ctitle .c { font-family: 'Oswald'; font-weight: 300; font-size: 16pt; margin-top: 8pt; }
.cband { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .08em; text-transform: uppercase; padding: 8pt 0 9pt; border-radius: 4pt; }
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


def top(title, sub, tag, tagline):
    return (f'<div class="top blk"><div class="h t">{title}<small>{sub}</small></div><div class="tag"><div class="lv">{tag}</div><div class="ln">{tagline}</div></div></div>')


def namebar():
    return '<div class="name blk">Name<span></span>Date<span class="s"></span></div>'


# ------------------------------------------------------------------ icons (geometric only: circles, arrows, checkmarks, bars, rings)
def icon(kind, color="#fff", size=None):
    sw = 5
    body = {
        "check": f'<polyline points="8,21 17,30 33,10" fill="none" stroke="{color}" stroke-width="{sw + 1}" stroke-linecap="round" stroke-linejoin="round"/>',
        "up": f'<path d="M20 33 V9 M9 20 L20 9 L31 20" fill="none" stroke="{color}" stroke-width="{sw + 1}" stroke-linecap="round" stroke-linejoin="round"/>',
        "right": f'<path d="M7 20 H33 M22 9 L33 20 L22 31" fill="none" stroke="{color}" stroke-width="{sw + 1}" stroke-linecap="round" stroke-linejoin="round"/>',
        "left": f'<path d="M33 20 H7 M18 9 L7 20 L18 31" fill="none" stroke="{color}" stroke-width="{sw + 1}" stroke-linecap="round" stroke-linejoin="round"/>',
        "dots": f'<circle cx="8" cy="20" r="4" fill="{color}"/><circle cx="20" cy="20" r="4" fill="{color}"/><circle cx="32" cy="20" r="4" fill="{color}"/>',
        "rings": f'<circle cx="20" cy="20" r="5" fill="{color}"/><circle cx="20" cy="20" r="12" fill="none" stroke="{color}" stroke-width="3.5"/><circle cx="20" cy="20" r="18" fill="none" stroke="{color}" stroke-width="3"/>',
        "pause": f'<rect x="9" y="7" width="8" height="26" rx="2" fill="{color}"/><rect x="23" y="7" width="8" height="26" rx="2" fill="{color}"/>',
    }[kind]
    wh = f' width="{size}" height="{size}"' if size else ""
    return f'<svg viewBox="0 0 40 40"{wh} xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{body}</svg>'


# ------------------------------------------------------------------ SVG helpers (units: 1/100 inch on a poster)
VW = 730
S = 16
STEM_UP_X, STEM_UP_DY = 1.18, 0.168
STEM_LEN = 3.5
STAFF_W, STEM_W = 0.16, 0.13
HEAD_W = 1.18


def txt(x, y, s, size=18, weight=600, anchor="middle", fill="#000", cls="lab", fam="Source Sans 3", extra=""):
    return f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-weight="{weight}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" {extra}>{escape(s)}</text>'


def bravura(cp, x, y, s=S, cls="g", extra=""):
    return f'<text class="{cls}" x="{x:.2f}" y="{y:.2f}" font-family="Bravura" font-size="{4 * s}" data-cp="{cp:X}" {extra}>&#x{cp:X};</text>'


def line(x1, y1, x2, y2, w, cls="", extra="", stroke="#000", cap="butt"):
    return f'<line class="{cls}" x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{stroke}" stroke-width="{w:.2f}" stroke-linecap="{cap}" {extra}/>'


def svg_wrap(kind, h, body):
    return f'<svg data-draw="{kind}" viewBox="0 0 {VW} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{kind} drawing">{body}</svg>'


# ---- rhythm echo: two one-line staves, same four-beat pattern ta ta ti-ti ta in 4/4
ECHO_H = 352
BEAT_CX = [150, 268, 386, 504]
BAR_X = 584


def echo_staff(idx, ly, label, sub):
    out = [txt(36, ly - 64, label, 22, 700, "start", "#000", "lab", "Oswald"), txt(36 + (len(label) * 12.2) + 14, ly - 64, sub, 17, 600, "start", ACCENT, "lab", "Oswald")]
    out.append(line(36, ly, BAR_X + 8, ly, STAFF_W * S, "sl", f'data-staff="{idx}"'))
    out.append(bravura(0xE080 + TIME_SIG[0], 46, ly - S, S, "ts", f'data-staff="{idx}" data-num="1"'))
    out.append(bravura(0xE080 + TIME_SIG[1], 46, ly + S, S, "ts", f'data-staff="{idx}" data-den="1"'))
    sw = STEM_W * S
    k = 0
    beat = 0
    EP = 2 * HEAD_W * S
    while k < len(ECHO_KINDS):
        cx = BEAT_CX[beat]
        if ECHO_KINDS[k] == "q":
            hx = cx - HEAD_W * S / 2
            out.append(bravura(HEAD_CP["q"], hx, ly, S, "head", f'data-staff="{idx}" data-kind="q" data-beats="1"'))
            sx = hx + STEM_UP_X * S - sw / 2
            out.append(line(sx, ly - STEM_UP_DY * S, sx, ly - STEM_LEN * S, sw, "stem", f'data-staff="{idx}" data-dir="up"'))
            out.append(txt(cx, ly + 50, ECHO_SYL[k], 24, 700, "middle", "#000", "lab syl", "Source Sans 3", f'data-staff="{idx}"'))
            k += 1
        else:
            hxs = [cx - EP / 2 - HEAD_W * S / 2, cx + EP / 2 - HEAD_W * S / 2]
            sxs = [h + STEM_UP_X * S - sw / 2 for h in hxs]
            top_ = ly - STEM_LEN * S
            for j, (hx, sx) in enumerate(zip(hxs, sxs)):
                out.append(bravura(HEAD_CP["e"], hx, ly, S, "head", f'data-staff="{idx}" data-kind="e" data-beats="0.5"'))
                out.append(line(sx, ly - STEM_UP_DY * S, sx, top_ - 0.5 * S + 1, sw, "stem", f'data-staff="{idx}" data-dir="up"'))
                out.append(txt(hx + HEAD_W * S / 2, ly + 50, ECHO_SYL[k + j], 24, 700, "middle", "#000", "lab syl", "Source Sans 3", f'data-staff="{idx}"'))
            out.append(f'<rect class="beam" data-staff="{idx}" x="{sxs[0] - sw / 2:.2f}" y="{top_ - 0.5 * S:.2f}" width="{sxs[1] - sxs[0] + sw:.2f}" height="{0.5 * S:.2f}" fill="#000"/>')
            k += 2
        out.append(txt(cx, ly + 76, str(beat + 1), 19, 600, "middle", "#666", "lab bn"))
        beat += 1
    out.append(line(BAR_X - 11, ly - 2 * S, BAR_X - 11, ly + 2 * S, 0.16 * S, "barline", f'data-staff="{idx}"'))
    out.append(line(BAR_X, ly - 2 * S, BAR_X, ly + 2 * S, 0.5 * S, "barline final", f'data-staff="{idx}"'))
    return "".join(out)


def draw_echo():
    body = echo_staff(0, 94, "TEACHER CLAPS", "listen") + echo_staff(1, 258, "CLASS ECHOES", "clap it back")
    return svg_wrap("echo", ECHO_H, body)


def draw_turns():
    out = []
    cxs = [95, 265, 435, 605]
    cy, r = 66, 42
    for i, cx in enumerate(cxs):
        out.append(f'<circle class="tn" cx="{cx}" cy="{cy}" r="{r}" fill="{ACCENT if i % 2 == 0 else "#000"}" stroke="#000" stroke-width="4"/>')
        out.append(txt(cx, cy + 14, str(i + 1), 42, 700, "middle", "#fff", "lab", "Oswald"))
    for a, b in zip(cxs, cxs[1:]):
        x1, x2 = a + r + 10, b - r - 10
        out.append(f'<path class="arw" d="M{x1} {cy} H{x2} M{x2 - 14} {cy - 12} L{x2} {cy} L{x2 - 14} {cy + 12}" fill="none" stroke="#000" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    ry = 166
    out.append(f'<path class="arw" d="M{cxs[-1]} {cy + r + 10} V{ry} H{cxs[0]} V{cy + r + 14} M{cxs[0] - 12} {cy + r + 30} L{cxs[0]} {cy + r + 14} L{cxs[0] + 12} {cy + r + 30}" fill="none" stroke="{ACCENT}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    out.append(txt(365, ry - 12, "then it comes around again", 20, 700, "middle", ACCENT, "lab", "Oswald"))
    return svg_wrap("turns", 190, "".join(out))


def draw_freeze_count():
    out = []
    for i, (n, r) in enumerate(((3, 44), (2, 38), (1, 32))):
        cx = 70 + i * 110
        out.append(f'<circle cx="{cx}" cy="50" r="{r}" fill="#fff" stroke="#000" stroke-width="5"/>')
        out.append(txt(cx, 50 + 14, str(n), 42, 700, "middle", "#000", "lab", "Oswald"))
        if i < 2:
            out.append(f'<path d="M{cx + r + 8} 50 H{cx + 110 - 44 - 8}" stroke="#000" stroke-width="5" stroke-linecap="round" fill="none"/>')
    out.append(f'<path d="M{70 + 220 + 32 + 8} 50 H{398}" stroke="#000" stroke-width="5" stroke-linecap="round" fill="none"/>')
    out.append(f'<rect x="410" y="8" width="300" height="84" rx="16" fill="{ACCENT}" stroke="#000" stroke-width="5"/>')
    out.append(txt(560, 73, "FREEZE!", 56, 700, "middle", "#fff", "lab", "Oswald"))
    return svg_wrap("freezecount", 100, "".join(out))


def draw_rings():
    out = []
    cx, cy = 365, 90
    for i, r in enumerate((80, 62, 44, 26)):
        out.append(f'<circle class="rg" cx="{cx}" cy="{cy}" r="{r}" fill="{[TINT, LIGHT, ACCENT, "#000"][i]}" stroke="#000" stroke-width="4"/>')
    return svg_wrap("rings", 180, "".join(out))


def draw_stairs():
    out = []
    bw, gap, base = 120, 14, 232
    x0 = (VW - (5 * bw + 4 * gap)) / 2
    for i, name in enumerate(STAIRS):
        h = 46 + i * 30
        x = x0 + i * (bw + gap)
        fill = TINT if i == 2 else (ACCENT if i % 2 == 0 else "#000")
        tc = "#000" if i == 2 else "#fff"
        out.append(f'<rect class="stp" data-step="{name}" x="{x}" y="{base - h}" width="{bw}" height="{h}" rx="8" fill="{fill}" stroke="#000" stroke-width="4"/>')
        out.append(txt(x + bw / 2, base - h + 31, name.upper(), 21, 700, "middle", tc, "lab", "Oswald"))
    out.append(f'<path class="arw" d="M48 100 L632 26 M612 24 L634 25.5 L622 44" fill="none" stroke="{ACCENT}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    out.append(txt(60, 58, "keep climbing", 22, 700, "start", ACCENT, "lab", "Oswald"))
    return svg_wrap("stairs", 246, "".join(out))


# ------------------------------------------------------------------ poster bodies
def row(ic, big, small, alt=False, extra=""):
    return f'<div class="row cc{" alt" if alt else ""}"{extra}><div class="ic">{ic}</div><div class="tx"><b>{escape(big)}</b><span>{escape(small)}</span></div></div>'


def body_rules():
    return "".join(row(str(i), a, b, i % 2 == 0) for i, (a, b) in enumerate(RULES, 1))


def body_enter():
    def panel(title, ic, items, dk):
        cols = "".join(f'<div class="pc cc"><i>{i}</i><b>{escape(a)}</b><span>{escape(b)}</span></div>' for i, (a, b) in enumerate(items, 1))
        return f'<div class="panel{" dk" if dk else ""}"><div class="ph">{icon(ic)}{title}</div><div class="pr">{cols}</div></div>'
    return f'<div class="two">{panel("Enter", "right", ENTER, False)}{panel("Exit", "left", EXIT, True)}</div>'


def body_care():
    return '<div class="cards">' + "".join(f'<div class="cardx cc"><i>{i}</i><b>{escape(a)}</b><span>{escape(b)}</span></div>' for i, (a, b) in enumerate(CARE, 1)) + "</div>"


def body_ears():
    return f'<div class="draw">{draw_rings()}</div>' + "".join(row(str(i), a, b, i % 2 == 0) for i, (a, b) in enumerate(EARS, 1))


def body_hand():
    return "".join(row(icon(ic), a, b, i % 2 == 1) for i, (a, b, ic) in enumerate(HAND))


def body_freeze():
    steps = "".join(row(str(i), a, b, i % 2 == 0) for i, (a, b) in enumerate(FREEZE, 1))
    sig = (f'<div class="row cc alt" style="flex:0 0 auto;padding-top:10pt;padding-bottom:10pt"><div class="ic">{icon("pause")}</div><div class="tx"><b>Our freeze signal is:</b>'
           f'<span style="margin-top:7pt;border-bottom:1.4pt solid #fff;width:4.4in;height:16pt"></span></div></div>')
    return sig.replace('class="row cc alt"', 'class="row cc" style="flex:0 0 auto;padding-top:10pt;padding-bottom:12pt"').replace('border-bottom:1.4pt solid #fff', 'border-bottom:1.4pt solid #000') + \
        f'<div class="draw">{draw_freeze_count()}</div>' + steps


def body_echo():
    words = '<div class="words cc">Say it: ta &nbsp; ta &nbsp; <em>ti-ti</em> &nbsp; ta</div>'
    steps = '<div class="cards3">' + "".join(f'<div class="cardx cc"><i>{i}</i><b>{escape(a)}</b><span>{escape(b)}</span></div>' for i, (a, b) in enumerate(ECHO_STEPS, 1)) + "</div>"
    return f'<div class="draw">{draw_echo()}</div>{words}{steps}'


def body_turns():
    return f'<div class="draw">{draw_turns()}</div>' + "".join(row(str(i), a, b, i % 2 == 0) for i, (a, b) in enumerate(TURNS, 1))


def body_voice():
    out = ""
    for n, name, desc, col, tc in VOICES:
        fill = n * 25
        out += (f'<div class="vrow cc" data-level="{n}" data-fill="{fill}"><div class="vn" style="background:{col};color:{tc}">{n}</div>'
                f'<div class="tx"><b class="ln">{escape(name)}</b><span>{escape(desc)}</span></div>'
                f'<div class="mt"><i style="width:{fill}%;background:{col}"></i></div></div>')
    return out


def body_clean():
    out = ""
    for i, (a, b) in enumerate(CLEAN, 1):
        out += row(str(i), a, b, i % 2 == 0)
    return out


def body_concert():
    cols = ""
    for head, items in CONCERT:
        its = "".join(f'<div class="it cc">{icon("check", ACCENT)}<span>{escape(t[0])}</span></div>' for t in items)
        cols += f'<div class="col"><div class="chd">{head}</div>{its}</div>'
    return f'<div class="cols3">{cols}</div>'


def body_growth():
    sw = "".join(f'<div class="swap"><div class="a cc">{escape(a)}</div><div class="ar">{icon("right", ACCENT)}</div><div class="b cc">{escape(b)}</div></div>' for a, b in SWAPS)
    return f'<div class="draw">{draw_stairs()}</div><div class="swaps">{sw}</div>'


BODY = {"rules": body_rules, "enter": body_enter, "care": body_care, "ears": body_ears, "hand": body_hand, "freeze": body_freeze, "echo": body_echo,
        "turns": body_turns, "voice": body_voice, "clean": body_clean, "concert": body_concert, "growth": body_growth}


def title_size(lines):
    longest = max(len(x) for x in lines)
    return min(70, int(500 / (0.55 * longest)))


def poster_page(i, wm=False):
    p = POSTERS[i - 1]
    sz = title_size(p["lines"])
    lines = "".join(f"<div>{escape(x)}</div>" for x in p["lines"])
    mt = escape(p["motto"])
    lab = "Remember" if p["key"] != "voice" else "Check"
    inner = (f'<div class="pw" data-el="{p["key"]}">'
             f'<div class="blk"><div class="pk">Music class poster {i} of {NPOST}</div><div class="nm" data-name="1" style="font-size:{sz}pt">{lines}</div><div class="bar2"></div></div>'
             f'<div class="idea blk cc"><p>{escape(p["idea"])}</p></div>'
             f'<div class="main blk">{BODY[p["key"]]()}</div>'
             f'<div class="motto blk cc"><p><b>{lab}</b>{mt}</p></div></div>')
    return page(f"poster{i}", inner, wm, "poster")


# ------------------------------------------------------------------ certificate, tracker
def promise_page(wm=False):
    lis = "".join(f"<li data-promise=\"1\"><i></i><span>{escape(t)}</span></li>" for t in PROMISES)
    inner = (f'<div class="cert blk"><div class="in"><div class="ck">{BRAND} Music Class</div><div class="ct">Class Promise</div><div class="cb"></div>'
             f'<div class="ci">I, <u></u>,<br>promise to be a great music class member.</div><ul>{lis}</ul>'
             f'<div class="sg"><div>Student signature</div><div>Teacher signature</div><div>Date</div></div></div></div>')
    return page("promise", inner, wm, "")


def tracker_page(wm=False):
    days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
    head = "<tr><th></th>" + "".join(f"<th>{d}</th>" for d in days) + "</tr>"
    rows = "".join(f'<tr class="r"><td class="wk">Week {w}</td>' + "".join('<td data-day="1"><span class="dot"></span></td>' for _ in days) + "</tr>" for w in range(1, 5))
    path = "".join(f'<div class="pd reward-dot{" ms" if n in (5, 10, 15) else (" gl" if n == 20 else "")}" data-dot="{n}">{"GOAL" if n == 20 else n}</div>' for n in range(1, 21))
    inner = (top("Behavior Tracker", "Printable reward chart: one page per student or one for the whole class", "REWARD CHART", "4 weeks, 20 days") + namebar() +
             '<div class="goal blk"><div>My goal:<span></span></div><div>My reward:<span></span></div></div>'
             '<p class="blk small" style="margin:4pt 0 0">Color or stamp one circle for each day the goal is met. Then fill the reward path, one circle for every colored day.</p>'
             f'<table class="tk blk">{head}{rows}</table>'
             f'<div class="path blk"><h2>Reward path: 20 circles to the goal</h2><div class="pathg">{path}</div></div><div class="fill"></div>')
    return page("tracker", inner, wm, "")


# ------------------------------------------------------------------ teacher page, thanks, terms
def teacher_page(wm=False):
    rows = ""
    for i, p in enumerate(POSTERS, 1):
        where, how = HANG[p["key"]]
        rows += f'<tr data-hang="{p["key"]}"><td>{i}. {escape(POSTER_TITLE[p["key"]])}</td><td>{escape(where)}</td><td>{escape(how)}</td></tr>'
    rt = "".join(f'<div><b>{a}<i>{s}s</i></b>{escape(d.capitalize())}.</div>' for a, s, d in ROUTINE)
    total = sum(s for _, s, _ in ROUTINE)
    inner = (f'<div class="rule"><h1>Teacher Page</h1><div class="l" style="font-size:12.5pt">{TITLE}: how to use, where to hang and how to teach each one in 2 minutes</div></div>'
             f'<h2>How to use</h2><p>Print the {NPOST} posters ({RR("poster1", f"poster{NPOST}")}) on US Letter, in color if you can. Post one or two at a time and teach them in order of need, not all in one day. '
             f'The class promise ({R("promise")}) is a certificate each student can sign. The reward chart ({R("tracker")}) tracks four weeks of goals; print one per student or one for the class. '
             f'Everything is drawn in code from circles, arrows and checkmarks, so no page shows pictures of people, instruments or animals.</p>'
             f'<h2>The 2-minute routine for every poster ({total} seconds)</h2><div class="rtn">{rt}</div>'
             f'<h2>Where to hang it and how to teach it</h2>'
             f'<table class="hg blk"><colgroup><col style="width:21%"><col style="width:22%"><col style="width:57%"></colgroup><tr><th>Poster</th><th>Where to hang</th><th>Teach it in 2 minutes</th></tr>{rows}</table>'
             f'<p class="small" style="margin-top:3pt">The Rhythm Echo poster uses a four-beat pattern in 4/4: quarter, quarter, two eighths, quarter (ta ta ti-ti ta). Change the pattern whenever you like, as long as it fills four beats. '
             f'The freeze signal and the voice levels are yours to adapt: write your own signal on {R("poster6")} and keep the same one all year.</p><div class="fill"></div>')
    return page("teacher", inner, wm, "doc tp")


def thanks_page(wm=False):
    inner = (f'<div class="rule"><h1>Thank You!</h1><div class="l" style="font-size:14pt">Please rate this resource</div></div>'
             f'<p>Thank you for choosing {TITLE}. I hope these posters help your music class run smoothly, so there is more time for making music.</p>'
             f'<h2>Please leave a rating</h2><p>Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.</p>'
             f'<ol><li>Open My Purchases on Teachers Pay Teachers.</li><li>Find this resource and choose Leave a Rating.</li>'
             f'<li>Choose your stars and add a sentence about how it went with your students.</li></ol>'
             f'<h2>Where to go next</h2><ul><li>Teach one poster at a time using the 2-minute routine on {R("teacher")}.</li>'
             f'<li>Sign the class promise on {R("promise")} together at the start of the year.</li>'
             f'<li>Use the reward chart on {R("tracker")} to celebrate steady progress.</li></ul>'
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
             f'<h2>Credits</h2><ul><li>Posters, icons, certificate, reward chart and teacher page: original layouts and text, {BRAND} by {STORE}. Every drawing is made from circles, arrows, bars and notes; there are no pictures of people, instruments or animals.</li>'
             f'<li>Music notation: Bravura © Steinberg Media Technologies GmbH (SIL Open Font License 1.1).</li>'
             f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
             f'<h2>What is in this file</h2><p>{R("cover", True)} cover, {R("teacher")} teacher page, {RR("poster1", f"poster{NPOST}")} the {NPOST} posters, {R("promise")} class promise certificate, '
             f'{R("tracker")} behavior tracker and reward chart, {R("thanks")} thank-you page and {R("terms")} these terms: {TOTAL_PAGES} pages in all.</p>'
             f'<div class="fill"></div>')
    return page("terms", inner, wm, "doc")


SUBTITLE = "Rules, procedures and attention signals for music class"


def cover_page():
    chips = "".join(f'<div class="cchip"><b>{escape(p["chip"])}</b></div>' for p in POSTERS)
    return (f'<section class="page cover" data-page="1" data-kind="cover" data-name="Cover"><div class="store">{BRAND}</div>'
            f'<div class="cpanel"><div class="cgrid">{chips}</div></div>'
            f'<div class="ctitle"><div class="a">{NPOST} POSTERS · GRADES K–6</div><div class="b">MUSIC CLASS RULES</div><div class="b2">CLASSROOM MANAGEMENT POSTERS</div><div class="c">{SUBTITLE}</div></div>'
            f'<div class="cband">{NPOST} posters <em>·</em> class promise <em>·</em> reward chart <em>·</em> {TOTAL_PAGES} pages</div></section>')


def render_item(kind, wm=False):
    if kind == "cover":
        return cover_page()
    if kind == "teacher":
        return teacher_page(wm)
    if kind.startswith("poster"):
        return poster_page(int(kind[6:]), wm)
    return {"promise": promise_page, "tracker": tracker_page, "thanks": thanks_page, "terms": terms_page}[kind](wm)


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
.panel2 { position: relative; width: 1000px; background: ACCENT; border-top: 3px solid #000; border-bottom: 3px solid #000; display: flex; justify-content: center; align-items: center; gap: 44px; }
.chipg { display: grid; grid-template-columns: repeat(2, 262px); gap: 11px; }
.chipg div { background: #000; color: #fff; border-radius: 10px; text-align: center; padding: 11px 4px 12px; }
.chipg b { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 28px; line-height: 1.1; letter-spacing: .02em; }
""".replace("ACCENT", ACCENT).replace("LIGHT", LIGHT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{body}</body></html>')


MOCK = "poster9"           # the voice-levels poster is the most colourful page


def cover_square():
    chips = "".join(f'<div><b>{escape(p["chip"])}</b></div>' for p in POSTERS)
    return sq_doc(
        f'<div class="sq" data-cover="1"><div class="store">{BRAND}</div>'
        f'<div class="panel2" style="margin-top:14px;height:470px">'
        f'<div class="shot" style="width:262px;transform:rotate(-3deg);margin-top:-6px"><img src="res-{MOCK}.png"></div>'
        f'<div class="chipg">{chips}</div>'
        f'<div class="rib" data-rib="1" style="left:26px;bottom:-16px;transform:rotate(-2deg)">{NPOST} posters</div>'
        f'<div class="rib" data-rib="1" style="right:26px;bottom:-16px;transform:rotate(1.5deg)">Print and go</div></div>'
        f'<div class="hd" data-title="1" style="font-size:41px;margin-top:70px">{NPOST} posters · Grades K–6</div>'
        f'<div class="hd" style="font-size:98px;margin-top:14px;white-space:nowrap">Music Class Rules</div>'
        f'<div class="hd" style="font-size:52px;margin-top:8px;white-space:nowrap">Classroom Management</div>'
        f'<div class="sub" style="font-size:28px;margin-top:12px">{SUBTITLE}</div>'
        f'<div class="band">{NPOST} posters <em>·</em> class promise <em>·</em> reward chart <em>·</em> {TOTAL_PAGES} pages</div></div>')


def shots_html(items, w):
    return "".join(f'<div style="width:{w}px"><div class="shot"><img src="{src}"></div><div class="lbl" style="font-size:{ls}px;margin-top:12px">{lab}</div></div>' for src, lab, ls in items)


def square_pages():
    grid = [(f"shot-poster{i}.png", escape(p["chip"]), 17) for i, p in enumerate(POSTERS, 1)]
    p1 = sq_doc(f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:62px;margin-top:20px">{NPOST} posters for music class</div>'
                f'<div class="sub" style="font-size:26px;margin-top:6px">Rules, procedures and attention signals on every page</div>'
                f'<div style="flex:1;display:flex;align-items:center;justify-content:center;padding-bottom:96px"><div style="display:flex;flex-wrap:wrap;gap:18px 30px;width:760px;justify-content:center">{shots_html(grid, 148)}</div></div>'
                f'<div class="band">{NPOST} posters <em>·</em> grades K–6 <em>·</em> print and go</div></div>')
    p2 = sq_doc(f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:66px;margin-top:20px">Procedures students can see</div>'
                f'<div class="sub" style="font-size:27px;margin-top:6px">A colored voice scale and a rhythm echo attention signal</div>'
                f'<div style="flex:1;display:flex;align-items:center;justify-content:center;padding-bottom:70px"><div style="display:flex;gap:56px;align-items:flex-start">'
                f'{shots_html([("shot-poster9.png", "Voice levels 0–4<span>a colored scale</span>", 24), ("shot-poster7.png", "Rhythm echo signal<span>ta ta ti-ti ta on a staff</span>", 24)], 380)}</div></div>'
                f'<div class="band">Attention signals <em>·</em> voice levels <em>·</em> clean-up steps</div></div>')
    steps = "".join(f'<div style="width:262px;text-align:center"><div style="width:46px;height:46px;border-radius:50%;background:#000;color:#fff;font-family:Oswald;font-weight:700;font-size:28px;line-height:48px;margin:0 auto 6px">{n}</div>'
                    f'<div class="lbl" style="margin-top:0;font-size:22px">{a}<span>{b}</span></div></div>' for n, (a, b) in enumerate([("Hang", "Posters by the door and board"), ("Teach", "Each one in 2 minutes"), ("Reward", "Track goals on the chart")], 1))
    p3 = sq_doc(f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:62px;margin-top:20px">Teach, promise, reward</div>'
                f'<div class="sub" style="font-size:27px;margin-top:6px">A teacher page, a class promise and a reward chart are included</div>'
                f'<div style="display:flex;justify-content:center;margin-top:44px"><div style="display:flex;gap:36px;align-items:flex-start">'
                f'{shots_html([("shot-teacher.png", "Teacher page<span>where to hang, 2-minute lessons</span>", 22), ("shot-promise.png", "Class promise<span>a certificate to sign</span>", 22), ("shot-tracker.png", "Reward chart<span>4 weeks of goals</span>", 22)], 280)}</div></div>'
                f'<div style="display:flex;justify-content:center;gap:34px;margin-top:66px">{steps}</div>'
                f'<div class="band">{TOTAL_PAGES} pages <em>·</em> {NPOST} posters <em>·</em> teacher page</div></div>')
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
    return f"""Music class chaos? Students wandering in, talking over the teacher, handling instruments roughly, and no quick way to get everyone's attention? These {NPOST} printable music classroom management posters turn your expectations into clear, positive pages students can read from across the room: rules, entering and exiting, instrument care, listening ears, raising a hand, a freeze signal, a rhythm echo attention signal, taking turns, voice levels 0-4, clean-up steps, concert behavior and growth mindset. A teacher page shows where to hang each poster and how to teach each procedure in 2 minutes.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
• Cover (1 page)
• Teacher page: how to use, where to hang each poster and a 2-minute lesson for each (1 page)
• {NPOST} full-page posters ({NPOST} pages): Our Music Class Rules, Enter and Exit Quietly, Instrument Care, Listening Ears, Raise Your Hand, Freeze Signal, Rhythm Echo Attention Signal, Sharing and Taking Turns, Voice Levels 0-4, Clean-Up Steps, Our Concert Behavior, Growth Mindset in Music
• Class Promise certificate for students to sign (1 page)
• Behavior tracker and reward chart, printable (1 page)
• Thank-you and please-rate page (1 page)
• Terms of use (1 page)
Total: {TOTAL_PAGES} pages.

HOW IT WORKS
Print the posters, hang them where students need them, and teach one procedure at a time with the 2-minute routine on the teacher page: tell, show, practice, praise. The Rhythm Echo poster shows a four-beat pattern, ta ta ti-ti ta, drawn on a one-line staff in 4/4: the teacher claps, the class echoes. Voice Levels 0-4 uses a colored scale. Everything is made of type, circles, arrows and checkmarks, so there are no pictures of people, instruments or animals and the posters suit any music room.

• Grades K-6: general music, band, orchestra and choir
• Print and go; positive wording on every poster
• Instrument care is words only and works for any instrument
• Evergreen: use it all year, especially for back to school

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.
"""


def upload_md():
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 123)

These fields follow the order of TpT's "Add a resource" form. Evergreen: no season, sell all year (strongest at back to school and any time rules and routines need a reset).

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

Kindergarten, 2nd, 4th, 6th (`kindergarten`, `2nd-grade`, `4th-grade`, `6th-grade` in tpt.json; TpT allows four, the product is written for grades K to 6).

## 4. Subjects and tags

- Subjects: {", ".join(SUBJECTS)}
- Tags: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Page count by section (totals {TOTAL_PAGES})

- Cover: 1
- Teacher page: 1
- Posters: {NPOST}
- Class promise certificate: 1
- Behavior tracker and reward chart: 1
- Thank-you and rating page: 1
- Terms of use: 1
- Total: {TOTAL_PAGES}

## 6. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. The {TOTAL_PAGES}-page single is below the 20-page price band, so it sits at the low end ($3.50-4.50, small 8-19 page items).

## 7. Preview

Paid. Preview PDF: the class rules poster, the rhythm echo attention signal, the voice levels poster and the reward chart, all watermarked.

## 8. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Run `node tools/tpt.js publish tpt/123-{SLUG} --dry-run` first to confirm the tags and the tax code.
- [ ] No "Part of the ... Bundle" line: no bundle exists. Add one only when it does.
"""


def qa_md():
    return "\n".join([
        "# QA: 123 Music Rules and Classroom Management Posters (facts only)", "",
        "No factual claims beyond classroom procedures; all content is original text and drawings written for this product. No sources are needed.", "",
        "## Facts that are computed in gen.py", "",
        f"- Rhythm echo pattern: {' '.join(ECHO_SYL)} written as quarter, quarter, two beamed eighths, quarter on a one-line staff in {TIME_SIG[0]}/{TIME_SIG[1]}; "
        f"1 + 1 + 0.5 + 0.5 + 1 = {sum(BEATS[k] for k in ECHO_KINDS):g} beats. The same pattern is drawn twice (teacher claps, class echoes).",
        f"- Voice levels 0-{len(VOICES) - 1}: " + ", ".join(f"{n} {name.lower()}" for n, name, *_ in VOICES) + "; the meter beside each level fills 0%, 25%, 50%, 75%, 100%.",
        "- 2-minute routine: " + " + ".join(f"{a.lower()} {s}s" for a, s, _ in ROUTINE) + f" = {sum(s for _, s, _ in ROUTINE)} seconds.",
        f"- Reward chart: 4 weeks x 5 days = 20 circles, and a reward path of 20 circles.",
        f"- Pages: {TOTAL_PAGES} (cover, teacher page, {NPOST} posters, class promise certificate, behavior tracker and reward chart, thank-you page, terms).",
        "- Icons are drawn from circles, arrows, checkmarks, rings and bars; there are no pictures of people, instruments or animals, and no AI mention.",
        "- Spelling is US English (behavior, color, practice).", ""])


def tpt_json():
    return {"price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media", "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS,
            "formats": ["PDF"], "pages": TOTAL_PAGES,
            "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png", "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"}}


def verify_data():
    errs = []
    if sum(BEATS[k] for k in ECHO_KINDS) != TIME_SIG[0]:
        errs.append("echo pattern does not add up to the time signature")
    if sum(s for _, s, _ in ROUTINE) != 120:
        errs.append("routine is not 120 seconds")
    if len({p["key"] for p in POSTERS}) != NPOST or len(LISTING_TITLE) > 80:
        errs.append("duplicate poster keys or title too long")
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
EXPECT_TITLES = ["Our Music Class Rules", "Enter and Exit Quietly", "Instrument Care", "Listening Ears", "Raise Your Hand", "Freeze Signal", "Rhythm Echo Attention Signal",
                 "Sharing and Taking Turns", "Voice Levels 0-4", "Clean-Up Steps", "Our Concert Behavior", "Growth Mindset in Music"]
EXPECT_KINDS = ["q", "q", "e", "e", "q"]
EXPECT_BEATS = {"q": 1, "e": 0.5}
EXPECT_HEADCP = {"q": 0xE0A4, "e": 0xE0A4}
EXPECT_SYL = ["ta", "ta", "ti", "ti", "ta"]
EXPECT_LEVELS = [(0, "silent", 0), (1, "whisper", 25), (2, "partner voice", 50), (3, "class voice", 75), (4, "singing voice", 100)]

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
      d.els = A('[data-el]', e => ({ n: pageNo(e), key: e.dataset.el, name: T(e.querySelector('[data-name]')), idea: T(e.querySelector('.idea p')), motto: T(e.querySelector('.motto p')),
        rows: e.querySelectorAll('.row, .cardx, .pc, .it, .vrow, .swap').length, svgs: A2(e.querySelectorAll('svg[data-draw]'), s => s.dataset.draw), imgs: e.querySelectorAll('img').length, text: T(e) }));
      d.svgs = A('svg[data-draw]', s => ({ kind: s.dataset.draw, page: pageNo(s),
        els: [...s.querySelectorAll('*')].map(e => ({ tag: e.tagName, cls: e.getAttribute('class') || '', a: Object.fromEntries([...e.attributes].map(a => [a.name, a.value])), txt: e.tagName === 'text' ? e.textContent : '' })) }));
      d.levels = A('[data-level]', e => ({ n: +e.dataset.level, fill: +e.dataset.fill, name: T(e.querySelector('.ln')).toLowerCase(), w: e.querySelector('.mt i').style.width }));
      d.days = document.querySelectorAll('[data-day]').length;
      d.dots = A('[data-dot]', e => +e.dataset.dot);
      d.promises = document.querySelectorAll('[data-promise]').length;
      d.hang = A('[data-hang]', e => e.dataset.hang);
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
          const gx = Math.max(A1.left, C1.left) - Math.min(A1.right, C1.right);
          const gy = Math.max(A1.top, C1.top) - Math.min(A1.bottom, C1.bottom);
          if (gx < 0 && gy < -1) res.push(`page ${n}: ${boxes[a][0].className} and ${boxes[c][0].className} overlap`);
        }
        d.gaps.push(Math.round(ftop - low));
        pg.querySelectorAll('.nm div, .cc, .cchip b, .ctitle .a, .ctitle .b, .ctitle .b2, td, th, .vrow .tx b, .vrow .tx span, .cert li, .cert .ct, .cert .ci, .words, .pathg .pd, .rtn div').forEach(el => {
          if (el.scrollWidth > el.clientWidth + 2 && getComputedStyle(el).display !== 'inline') res.push(`page ${n}: text clipped horizontally in ${el.tagName}.${el.className} ${el.innerText.slice(0, 30)}`);
          if (el.matches('.cc, td, th, .cert li') && el.scrollHeight > el.clientHeight + 2 && getComputedStyle(el).display !== 'inline') res.push(`page ${n}: text clipped vertically in ${el.tagName}.${el.className} ${el.innerText.slice(0, 30)}`);
          const range = document.createRange(); range.selectNodeContents(el);
          for (const rc of range.getClientRects()) if (rc.left < pr.left + 0.35 * 96 || rc.right > pr.right - 0.35 * 96) { res.push(`page ${n}: text reaches the page edge in ${el.className}`); break; }
        });
        pg.querySelectorAll('svg[data-draw]').forEach(sv => {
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
          // labels must not cross lines/paths/glyphs of the same drawing (staff lines, arrows, stems)
          const strokes = [...sv.querySelectorAll('line, path.arw')].map(e => e.getBoundingClientRect()).filter(r => r.width > 0 || r.height > 0);
          ts.forEach((t, k) => {
            const r = rs[k];
            strokes.forEach(q => {
              const w = Math.max(q.width, 0.5), h = Math.max(q.height, 0.5);
              if (r.left < q.left + w - 1 && q.left < r.right - 1 && r.top < q.top + h - 1 && q.top < r.bottom - 1 && (q.width < 3 || q.height < 3))
                res.push(`page ${n}: label '${t.textContent}' crosses a line in its drawing`);
            });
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
    for m in re.finditer(r"(\d+)[ -](printable (?:music classroom management )?posters?|posters?)\b", text):
        if int(m.group(1)) not in (NPOST, 1):
            errs.append(f"{where}: claims '{m.group(0)}', expected {NPOST}")
    return errs


def num(a, k, default=0.0):
    try:
        return float(a.get(k, default))
    except ValueError:
        return default


def verify_echo(d):
    errs = []
    sv = [s for s in d["svgs"] if s["kind"] == "echo"]
    if len(sv) != 1:
        return [f"echo drawing: expected 1 svg, found {len(sv)}"]
    els = sv[0]["els"]
    seqs = []
    for st in ("0", "1"):
        mine = [e for e in els if e["a"].get("data-staff") == st]
        heads = sorted([e for e in mine if "head" in e["cls"].split()], key=lambda e: num(e["a"], "x"))
        kinds = [h["a"].get("data-kind") for h in heads]
        if kinds != EXPECT_KINDS:
            errs.append(f"echo staff {st}: note kinds {kinds}, expected {EXPECT_KINDS}")
        tot = sum(EXPECT_BEATS[k] for k in kinds)
        if tot != 4 or sum(num(h["a"], "data-beats") for h in heads) != 4:
            errs.append(f"echo staff {st}: beats add up to {tot}, expected 4")
        for h in heads:
            if int(h["a"]["data-cp"], 16) != EXPECT_HEADCP[h["a"]["data-kind"]]:
                errs.append(f"echo staff {st}: wrong notehead glyph")
        stems = [e for e in mine if "stem" in e["cls"].split()]
        if len(stems) != len(heads):
            errs.append(f"echo staff {st}: {len(stems)} stems for {len(heads)} heads")
        for h, s in zip(heads, sorted(stems, key=lambda e: num(e["a"], "x1"))):
            want = num(h["a"], "x") + 1.18 * 16 - 0.13 * 16 / 2
            if abs(num(s["a"], "x1") - want) > 0.4 or s["a"].get("data-dir") != "up":
                errs.append(f"echo staff {st}: a stem is not on the right edge of its up-stem head")
            if num(s["a"], "y2") >= num(h["a"], "y"):
                errs.append(f"echo staff {st}: a stem does not rise from its head")
        beams = [e for e in mine if "beam" in e["cls"].split()]
        e_stems = sorted([s for s, h in zip(sorted(stems, key=lambda e: num(e["a"], "x1")), heads) if h["a"]["data-kind"] == "e"], key=lambda e: num(e["a"], "x1"))
        if len(beams) != 1 or len(e_stems) != 2:
            errs.append(f"echo staff {st}: needs exactly one beam over two eighth stems")
        else:
            b = beams[0]
            if abs(num(b["a"], "x") - (num(e_stems[0]["a"], "x1") - 1.04)) > 0.5 or abs(num(b["a"], "x") + num(b["a"], "width") - (num(e_stems[1]["a"], "x1") + 1.04)) > 0.5:
                errs.append(f"echo staff {st}: beam does not span its two stems")
        syl = [e["txt"] for e in sorted([e for e in mine if "syl" in e["cls"].split()], key=lambda e: num(e["a"], "x"))]
        seqs.append(syl)
        if syl != EXPECT_SYL:
            errs.append(f"echo staff {st}: syllables {syl}, expected {EXPECT_SYL}")
        ts = [e for e in mine if "ts" in e["cls"].split()]
        if sorted(e["a"]["data-cp"] for e in ts) != ["E084", "E084"]:
            errs.append(f"echo staff {st}: time signature is not 4/4")
        if not [e for e in mine if "final" in e["cls"].split()]:
            errs.append(f"echo staff {st}: no final barline")
    if len(seqs) == 2 and seqs[0] != seqs[1]:
        errs.append("echo: the two staves differ")
    return errs


def verify_content(d):
    errs = []
    els = d["els"]
    if len(els) != NPOST:
        errs.append(f"expected {NPOST} posters, found {len(els)}")
    for i, p in enumerate(els):
        want = EXPECT_TITLES[i] if i < len(EXPECT_TITLES) else "?"
        got = p["name"].replace("–", "-")
        if got.lower() != want.lower() or p["n"] != PAGEOF[f"poster{i + 1}"]:
            errs.append(f"poster {i + 1}: is '{got}' on page {p['n']}, expected {want}")
        if not p["idea"] or not p["motto"] or p["rows"] < 3 or p["imgs"]:
            errs.append(f"poster {i + 1}: needs an idea line, a motto strip, at least 3 content items and no picture files")
    rules = [e for e in els if e["key"] == "rules"][0]
    if len(RULES) not in (4, 5) or sum(1 for r in RULES if r[0] in rules["text"]) != len(RULES):
        errs.append("rules poster: 4-5 rules expected, all shown")
    care = [e for e in els if e["key"] == "care"][0]
    if care["svgs"]:
        errs.append("instrument care must be words only (no drawing)")
    for e in els:
        for kind in e["svgs"]:
            if kind not in {"echo", "turns", "freezecount", "rings", "stairs"}:
                errs.append(f"poster {e['key']}: unexpected drawing {kind}")
    for pg in d["pages"]:
        if pg["imgs"]:
            errs.append(f"page {pg['n']} contains a picture file; the product is drawn in code only")
    errs += verify_echo(d)
    lv = [(x["n"], x["name"], x["fill"]) for x in d["levels"]]
    if lv != EXPECT_LEVELS or any(x["w"] != f"{x['fill']}%" for x in d["levels"]):
        errs.append(f"voice levels {lv} differ from {EXPECT_LEVELS}")
    if d["days"] != 20 or d["dots"] != list(range(1, 21)):
        errs.append(f"tracker: {d['days']} day cells and reward dots {d['dots']}")
    if d["promises"] != len(PROMISES) or d["hang"] != [p["key"] for p in POSTERS]:
        errs.append("promise list or teacher table does not match the posters")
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
                bad = [y for y in range(ytop - 4) if not sl[y].all()]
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
        if "PREVIEW" in s:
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
    for need in (f"${PRICE}", f"{TOTAL_PAGES} pages", f"These {NPOST} printable music classroom management posters",
                 "Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this", "Follow the Hudson Beat store for new music resources every week"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    if "Part of the" in up.split("## 8.")[0]:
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
    if not desc.strip().strip("`").strip().startswith("Music class chaos?"):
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
        errs.append("QA.md must be facts only (no verdict)")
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
    print(f"CHECK OK: {NPOST} posters in order with idea line and motto; rhythm echo staves read back from the SVG (4/4, ta ta ti-ti ta = 4 beats, stems on the right of the heads, one beam, same pattern twice); "
          f"voice levels 0-4 with meters 0-100%; reward chart 20 day cells and 20 path circles; no clipped text or overlapping labels, 0.3 in clear margin on every PDF page; "
          f"PDF {TOTAL_PAGES} Letter pages, preview 4 (one watermark each), fonts embedded; cover and previews 2000x2000 with clear edges and 40px+ between ribbons and title; "
          f"UPLOAD.md, QA.md and tpt.json agree; no AI line.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
