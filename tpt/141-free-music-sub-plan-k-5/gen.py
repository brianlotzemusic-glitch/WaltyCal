#!/usr/bin/env python3
"""Free Music Sub Plan K-5 (TpT 141): one complete no-prep, no-tech music sub day, free. Build the resource and verify it.

    python3 gen.py            build everything (PDFs, PNGs, tpt.json, UPLOAD.md) into this folder
    python3 gen.py --check    verify the readings, keys, timings, hard rules, pages, layout, files

The day is "Music Jobs", taken from the January monthly bundle (tpt/075, its Day 6) with the month wording removed:
a scripted plan page, a K-2 sheet, a 3-5 sheet and an answer key. The sub never reads notation, sings or plays.
Every key is computed from the data in this file and re-read from the PDF text. All text and drawings are original;
the clipboard hero is the pre-made art in art/hero.png. Rendering uses Playwright + Chromium through ../tools/render.js.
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
HERO = os.path.join(HERE, "art", "hero.png")

SLUG = "free-music-sub-plan-k-5"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#2A62A8"        # a deeper tone of the hero's blue (white text on it passes contrast)
ACCENT_LIGHT = "#59A5DB"
TITLE = "Free Music Sub Plan"
PRICE = "0.00"
DISCLOSURE = ""
LISTING_TITLE = "Free Music Sub Plan K-5 | One No-Prep, No-Tech Day | Music Jobs"
TAGS = ["Worksheets", "Printables", "Activities", "Lessons", "Independent Work Packet"]
GRADES = ["kindergarten", "2nd-grade", "3rd-grade", "5th-grade"]

# ---------------------------------------------------------------- the day: Music Jobs
JOBS = [("conductor", "leads a group of musicians so they sound together"),
        ("instrument maker", "builds or repairs instruments, like violins and guitars"),
        ("sound engineer", "adjusts and balances sounds so everyone can hear them clearly"),
        ("radio host", "talks with listeners and shares music, news and interviews"),
        ("music teacher", "helps students learn about music")]
JOB_SYL = {"conductor": 3, "instrument maker": 5, "sound engineer": 4, "radio host": 4, "music teacher": 4}   # claps in the Extra time game
JOB_SYL_SPLIT = {"conductor": "con-duc-tor", "instrument maker": "in-stru-ment ma-ker", "sound engineer": "sound en-gi-neer",
                 "radio host": "ra-di-o host", "music teacher": "mu-sic teach-er"}
K2_TEXT = [
    "Every music job starts with a goal.",
    "A conductor’s goal is to help a group of musicians sound together.",
    "An instrument maker’s goal is to build or repair instruments.",
    "A sound engineer’s goal is to help everyone hear the sounds clearly.",
    "A radio host’s goal is to talk with listeners and share music.",
    "A music teacher’s goal is to help students learn about music.",
    "Each job is different, and each one is part of the music.",
]
K2_Q = [("Whose goal is to help a group sound together?", ["conductor", "radio host"], 0),
        ("Whose goal is to help students learn music?", ["music teacher", "sound engineer"], 0),
        ("Whose goal is to build or repair instruments?", ["instrument maker", "conductor"], 0)]
G35_TEXT = (
    "Every job in music has a goal, and most of them need careful listening and teamwork. A conductor, also called a music director, leads an orchestra "
    "or another group of musicians so that everyone stays together. An instrument maker builds or repairs instruments. A luthier, "
    "for example, makes and restores stringed instruments such as violins and guitars. A sound engineer balances and adjusts sounds "
    "so that a performance can be heard clearly. A radio host broadcasts music, news and weather, interviews guests, and often "
    "specializes in one kind of music. A music teacher helps students learn how music works and gives them chances to try it. "
    "Imagine that you chose one of these jobs for your first year of work. What goal would you set, and what small steps would help you reach it?")
MATCH_ORDER = [3, 0, 4, 2, 1]       # description column order on the 3-5 sheet (indexes into JOBS)

SAY = lambda s: f"<span class=say>“{s}”</span>"

PLAN_STEPS = [
    ("5", "Who makes music happen?", f"Say: {SAY('Good morning, musicians! I am your guest teacher today. Who do you see at a concert?')} Take answers. Then ask: "
                                      f"{SAY('Who do you not see?')} Tell them today is about the people behind the music."),
    ("10", "Read about the jobs", "<b>K–2:</b> read the reading on PG:k2 aloud, slowly, once, then a second time while students point to the words. "
                                  "<b>3–5:</b> students read PG:g35 silently. Then ask: <b>Which job sounds most interesting? Why?</b>"),
    ("20", "Worksheet", "Hand out one sheet per student: <b>K–2</b> PG:k2 (circle three answers, draw a music job), <b>3–5</b> PG:g35 (match the jobs, then write a job ad or "
                        "interview questions). Read the directions aloud and walk around. Answers are on PG:key."),
    ("5", "Act it out", "Students act out one job in silence while the class guesses it: conductor (arms in the air), instrument maker (hammer), "
                        "sound engineer (turn dials), radio host (talk into a pretend microphone), music teacher (point to the board)."),
]
PLAN_TOTAL = sum(int(m) for m, _, _ in PLAN_STEPS)
PLAN_EXTRA = "Say each job name together and clap its syllables, then ask which job name has the most claps (instrument maker, 5 claps)."
PLAN_SHORT = "Skip the act-it-out step."

PLAN = ["cover", "teacher", "welcome", "quick", "plan", "k2", "g35", "key", "report", "sets", "terms"]
IX = {k: i + 1 for i, k in enumerate(PLAN)}
TOTAL = len(PLAN)
SHEETS = 2
PARTS = [  # (label, first key, last key, use)
    ("Cover and teacher notes", "cover", "teacher", "setup and what is inside"),
    ("For the substitute", "welcome", "quick", "welcome sheet and quick start"),
    ("The lesson: Music Jobs", "plan", "key", "scripted plan, K–2 sheet, 3–5 sheet, answer key"),
    ("Sub report", "report", "report", "notes back to you"),
    ("See the full sets", "sets", "sets", "more Hudson Beat sub plans"),
    ("Terms and thank you", "terms", "terms", "terms of use and credits"),
]


def pg(k):
    return f"page&nbsp;{IX[k]}"


def fill_pages(s):
    return re.sub(r"PG:(\w+)", lambda m: pg(m.group(1)), s)


def prange(a, b):
    return str(IX[a]) if a == b else f"{IX[a]}–{IX[b]}"


def prange_txt(a, b):
    return f"page {IX[a]}" if a == b else f"pages {IX[a]}–{IX[b]}"


# ---------------------------------------------------------------- html scaffolding (from 007)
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
.main { flex: 1; display: flex; flex-direction: column; min-height: 0; padding-bottom: 12px; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13.5pt; margin: 10pt 0 4pt; letter-spacing: .02em; }
.doc p, .doc li { font-size: 10.6pt; line-height: 1.32; margin: 0 0 4pt; }
.doc ul, .doc ol { margin: 0 0 4pt; padding-left: 15pt; }
.tn p, .tn li { font-size: 9.2pt !important; line-height: 1.22 !important; margin-bottom: 2pt !important; }
.tn h2 { margin: 6pt 0 2pt !important; font-size: 12pt !important; }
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
.steps li { display: flex; gap: 10pt; margin: 0 0 28pt; font-size: 14.5pt; line-height: 1.42; }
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
.ctitle .a { font-family: 'Oswald'; font-weight: 700; font-size: 84pt; line-height: 1; letter-spacing: .02em; color: ACCENT; }
.ctitle .b { white-space: nowrap; font-family: 'Oswald'; font-weight: 700; font-size: 44pt; line-height: .95; letter-spacing: .01em; }
.ctitle .c { font-family: 'Oswald'; font-weight: 300; font-size: 16pt; margin-top: 8pt; }
.cband { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 14pt;
         letter-spacing: .08em; text-transform: uppercase; padding: 8pt 0 9pt; border-radius: 4pt; }
.cband em { font-style: normal; color: ACCENT_LIGHT; }
.bx { border: 1.4pt solid #000; border-radius: 7pt; text-align: center; overflow: hidden; background: #fff; }
.bx .w { font-family: 'Oswald'; font-weight: 700; font-size: 17pt; line-height: 1; padding-top: 8pt; min-height: 31pt; }
.bx .d { height: 20pt; display: flex; align-items: center; justify-content: center; gap: 5pt; }
.bx .s { font-family: 'Oswald'; font-weight: 500; font-size: 10.5pt; color: ACCENT; border-top: 1pt dashed #999; padding: 2pt 0 3pt; letter-spacing: .04em; min-height: 17pt; }
.dot { display: inline-block; width: 9pt; height: 9pt; border-radius: 50%; background: ACCENT; }
.dot.sm { width: 6.5pt; height: 6.5pt; }
.dot.o { background: #fff; border: 1.3pt solid #000; width: 15pt; height: 15pt; }
.dot.f { background: ACCENT; border: 1.3pt solid #000; width: 15pt; height: 15pt; }
.main > * { flex-shrink: 0; }
.main > .box[style*='flex:1'], .main > div[style*='flex:1'] { flex-shrink: 1; }
.bx.c .w { padding-top: 4pt; min-height: 22pt; }
.bx.c .d { height: 13pt; }
.bx.c .s { font-size: 9pt; min-height: 12pt; padding: 1pt 0 2pt; }
.roomy td, .roomy th { padding: 6pt 6pt; }
.grid4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8pt; }
.cut { border: 1.2pt dashed #777; border-radius: 8pt; }
""".replace("ACCENT_LIGHT", ACCENT_LIGHT).replace("ACCENT", ACCENT)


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


def lines(n, h=22):
    return "".join(f'<div class="ln2" style="height:{h}pt"></div>' for _ in range(n))

def letter_box(val, show, w=34, h=28, size=18):
    return (f'<span style="display:inline-block;width:{w}pt;height:{h}pt;border:1.3pt solid #000;border-radius:5pt;text-align:center;'
            f'line-height:{h}pt;vertical-align:middle;font-family:Oswald;font-weight:700;font-size:{size}pt;color:{ACCENT}">{val if show else ""}</span>')



# ---------------------------------------------------------------- small drawings (code)
def star_svg(size=60):
    import math
    pts = []
    for i in range(10):
        r = 40 if i % 2 == 0 else 17
        a = math.radians(-90 + i * 36)
        pts.append(f"{50 + r * math.cos(a):.1f},{54 + r * math.sin(a):.1f}")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}pt" height="{size}pt" viewBox="0 0 100 100" style="display:block">'
            f'<polygon points="{" ".join(pts)}" fill="{ACCENT_LIGHT}" stroke="#000" stroke-width="3" stroke-linejoin="round"/></svg>')


# ---------------------------------------------------------------- substitute pages
def welcome_page(n, watermark=False):
    rows = "".join("<tr><td style='height:27pt'></td><td></td><td></td><td></td></tr>" for _ in range(7))
    inner = (f'<div class="how">Teacher: fill this in once and keep it on top of the sub folder. Substitute: welcome, and thank you! '
             f'Everything you need for today is in this folder.</div>'
             f'<div class="cols" style="gap:16pt"><div>{fl("Teacher")}{fl("Room")}{fl("School office ext.")}</div>'
             f'<div>{fl("Nearby teacher who can help")}{fl("Their room")}{fl("Date updated")}</div></div>'
             f'<div class="part">Today’s classes<span class="acc"> ·</span><small>Every class can do the same lesson: pick the K–2 or the 3–5 sheet.</small></div>'
             f'<table class="t"><tr><th style="width:18%">Time</th><th style="width:30%">Class / grade</th><th style="width:16%">Sheet</th><th>Notes</th></tr>{rows}</table>'
             f'<div class="cols" style="gap:16pt;margin-top:6pt"><div>'
             f'<div class="part">How we do things<span class="acc"> ·</span></div>'
             f'{fl("Attention signal")}{fl("Entering the room")}{fl("Where students sit")}{fl("Bathroom / water")}{fl("Lining up / dismissal")}'
             f'</div><div>'
             f'<div class="part">Where things are<span class="acc"> ·</span></div>'
             f'{fl("Copies of worksheets")}{fl("Pencils and crayons")}{fl("Seating charts")}{fl("Emergency plans")}{fl("Class lists")}'
             f'</div></div>'
             f'<div class="part">Helpful students<span class="acc"> ·</span><small>Keep private student information in the office file, not here.</small></div>'
             f'<div class="cols" style="gap:16pt"><div>{fl("")}{fl("")}</div><div>{fl("")}{fl("")}</div></div>'
             f'<div class="box" style="margin-top:4pt;font-size:10.5pt"><b>No music background needed.</b> The lesson has a step-by-step plan with words to say ({pg("plan")}). '
             f'Please leave notes on the sub report ({pg("report")}).</div>')
    return page("Welcome, substitute · fill in and keep on top", "FOR THE SUB", "Welcome sheet", inner, n, watermark)


def quick_page(n, watermark=False):
    items = [("1", "Find the lesson", f"The lesson is Music Jobs, about 40 minutes. The plan is on {pg('plan')}, the K–2 sheet on {pg('k2')}, the 3–5 sheet on {pg('g35')} "
                                      f"and the answer key on {pg('key')}. The welcome sheet ({pg('welcome')}) says where things are."),
             ("2", "Set up the room", "Write “Music Jobs” on the board. Have pencils ready, and crayons for the K–2 drawing (they are optional). "
                                      "Count out one worksheet per student: K–2 or 3–5 as the plan says."),
             ("3", "Say the first words", "Stand where everyone can see you. Use the attention signal from the welcome sheet. Then say the first line of step 1 "
                                         "exactly as printed. Every step has words you can read aloud.")]
    rows = "".join(f'<div class="box" style="display:flex;gap:14pt;align-items:center;margin:0 0 18pt;padding:16pt 14pt">'
                   f'<div class="h" style="font-size:44pt;color:{ACCENT};flex:0 0 40pt;text-align:center">{a}</div>'
                   f'<div><div class="h" style="font-size:17pt;margin-bottom:5pt">{b}</div><div style="font-size:12.5pt;line-height:1.38">{c}</div></div></div>'
                   for a, b, c in items)
    inner = (f'<div class="how">Short on time? These three things get you started in the first 5 minutes. Everything else is in the plan.</div>{rows}'
             f'<div class="part">You do not need to<span class="acc"> ·</span></div>'
             f'<ul style="margin:0;padding-left:15pt;font-size:12pt;line-height:1.5"><li>use any technology or electronics</li>'
             f'<li>know anything about music: you will talk, point and act things out</li>'
             f'<li>bring anything: pencils and crayons are all the lesson needs</li></ul>'
             f'<div class="box" style="margin-top:auto;font-size:11pt"><b>If something goes wrong:</b> skip to the worksheet. The lesson still works with only the worksheet and the '
             f'words in step 1. Use “Short class?” at the bottom of the plan.</div>')
    return page("The first 5 minutes", "FOR THE SUB", "Quick start", inner, n, watermark)


def plan_page(n, watermark=False):
    steps = "".join(
        f'<li><div class="tm"><b>{m} min</b><span>Step {i + 1}</span></div><div class="tx"><b class="hd">{escape(h)}</b><br>{fill_pages(t)}</div></li>'
        for i, (m, h, t) in enumerate(PLAN_STEPS))
    inner = (f'<div class="meta"><div><b class="k">Goal</b>Students learn five jobs in music, what each job aims to do, and write or draw about one of them.</div>'
             f'<div><b class="k">You need</b>Pencils, the worksheets, and crayons for the K–2 drawing (optional).</div>'
             f'<div style="flex:0 0 1.55in"><b class="k">Copies</b>K–2: {pg("k2")}<br>3–5: {pg("g35")}<br>'
             f'<span class="small">about {PLAN_TOTAL} min</span></div></div>'
             f'<div class="part" style="margin-top:10pt">Step by step<span class="acc"> ·</span><small>Italic lines are words you can say.</small></div>'
             f'<ol class="steps">{steps}</ol>'
             f'<div class="box" style="margin-top:auto;font-size:10.5pt"><b>Extra time?</b> {PLAN_EXTRA} '
             f'<b>Short class?</b> {PLAN_SHORT}</div>')
    return page("Music Jobs · speech and reading · no tech, no prep", "SUB PLAN", "Lesson script", inner, n, watermark, title="Music Jobs")


# ---------------------------------------------------------------- worksheets
def sheet(band, sub, inner, n, watermark=False):
    title = "Music Jobs" if band == "k2" else "Jobs and Their Goals"
    return page(sub, "GRADES K–2" if band == "k2" else "GRADES 3–5", "Student sheet", inner, n, watermark, name=True,
                right=f"Answer key on page {IX['key']}", title=title)


def k2_page(n, watermark=False):
    qs = ""
    for i, (q, opts, a) in enumerate(K2_Q):
        qs += (f'<div style="display:flex;align-items:center;gap:8pt;font-size:13pt;margin:0 0 8pt"><b class="h" style="width:16pt">{i + 1}</b>'
               f'<span style="flex:1">{q}</span>{"".join(circ(o) for o in opts)}</div>')
    inner = (f'<div class="box" style="font-size:12.5pt;line-height:1.42;padding:8pt 12pt">{" ".join(K2_TEXT)}</div>'
             f'<div class="part">Questions<small>Circle the answer.</small></div>{qs}'
             f'<div class="part">Draw a music job<small>Pick one job. Draw the person at work.</small></div>'
             f'<div class="box" style="flex:1;min-height:150pt"></div>'
             f'<div style="margin-top:8pt;display:flex;gap:10pt;font-size:13pt;align-items:flex-end"><b>This person</b><span style="flex:1;border-bottom:1pt solid #000;height:20pt"></span></div>')
    return sheet("k2", "Listen, circle and draw", inner, n, watermark)


def g35_page(n, watermark=False):
    left = "".join(f'<div style="display:flex;align-items:center;gap:8pt;font-size:12pt;margin:0 0 7pt"><b class="h" style="width:14pt">{i + 1}</b><b>{escape(JOBS[i][0])}</b></div>'
                   for i in range(5))
    right = "".join(f'<div style="display:flex;align-items:center;gap:8pt;font-size:11pt;margin:0 0 7pt">{letter_box("", False, 24, 18, 12)}'
                    f'<b class="h" style="width:12pt;font-size:11pt">{"ABCDE"[j]}</b><span>{JOBS[k][1]}</span></div>' for j, k in enumerate(MATCH_ORDER))
    inner = (f'<div class="box" style="font-size:11.8pt;line-height:1.46;padding:8pt 12pt">{G35_TEXT}</div>'
             f'<div class="part">A · Who does what?<small>Write the number of the job in the box next to its description.</small></div>'
             f'<div class="cols" style="gap:10pt"><div style="flex:0 0 1.8in">{left}</div><div>{right}</div></div>'
             f'<div class="part" style="margin-top:4pt">B · Choose one<small>Write a job ad OR five interview questions.</small></div>'
             f'<div class="cols" style="gap:12pt"><div class="box" style="padding:5pt 9pt"><b class="h" style="font-size:11.5pt">Job ad</b>{fl("Job", "style=margin:8pt 0 12pt")}'
             f'{fl("Duties", "style=margin:0 0 12pt")}{fl("Skills", "style=margin:0 0 12pt")}{fl("Why apply", "style=margin:0 0 6pt")}</div>'
             f'<div class="box" style="padding:5pt 9pt"><b class="h" style="font-size:11.5pt">Five interview questions</b>'
             f'{"".join("<div class=ln2 style=height:30pt></div>" for _ in range(5))}</div></div>'
             f'<div class="part" style="margin-top:8pt">C · Think about it<small>Which job would you most like to try, and why?</small></div>{lines(2, 26)}')
    return sheet("35", "Read, match and write", inner, n, watermark)


def key_page(n, watermark=False):
    j = "".join(f"<tr><td>{i + 1}</td><td>{JOBS[i][0]}</td><td>{JOBS[i][1]}</td><td class='ans'>{'ABCDE'[MATCH_ORDER.index(i)]}</td></tr>" for i in range(5))
    k6 = "".join(f"<tr><td>{i + 1}</td><td>{q}</td><td class='ans'>{o[a]}</td></tr>" for i, (q, o, a) in enumerate(K2_Q))
    inner = (f'<div class="part" style="margin-top:2pt">K–2 · Music Jobs ({pg("k2")})</div>'
             f'<table class="t roomy" style="font-size:11.5pt"><tr><th style="width:8%">#</th><th>Question</th><th style="width:26%">Answer</th></tr>{k6}</table>'
             f'<p style="font-size:11pt"><b>Draw a music job:</b> accept any of the five jobs. The sentence on the line should say who the person is (for example, “conductor”).</p>'
             f'<div class="part" style="margin-top:12pt">3–5 · Jobs and Their Goals ({pg("g35")})</div>'
             f'<p style="font-size:11pt"><b>A · Who does what?</b> The letter of each description is the number of the job written in its box.</p>'
             f'<table class="t roomy" style="font-size:11.5pt"><tr><th style="width:8%">#</th><th style="width:20%">Job</th><th>Description</th><th style="width:12%">Letter</th></tr>{j}</table>'
             f'<p style="font-size:11pt"><b>B · Choose one:</b> a job ad names a job, its duties and the skills needed; or five questions ask about one job. Any job from the reading works.</p>'
             f'<p style="font-size:11pt"><b>C · Think about it:</b> any job, with a reason. A good answer uses a fact from the reading.</p>'
             f'<div class="box" style="margin-top:auto;font-size:11pt"><b>Act-it-out step:</b> there are no wrong answers. Students guess the job from the acting; '
             f'if a class guesses quickly, let a student act out a second job.</div>')
    return page("Answer key · Music Jobs", "ANSWER KEY", "K–2 and 3–5", inner, n, watermark, ak=True)


def report_page(n, watermark=False):
    rows = "".join("<tr><td style='height:38pt'></td><td></td><td></td><td></td></tr>" for _ in range(6))
    inner = (f'<div class="how">Substitute: thank you! Please fill this in and leave it on the teacher’s desk.</div>'
             f'<div class="cols" style="gap:16pt"><div>{fl("Your name")}</div><div>{fl("Date")}</div></div>'
             f'<table class="t"><tr><th style="width:24%">Class / grade</th><th style="width:20%">Sheet used</th><th style="width:26%">What we finished</th>'
             f'<th>Notes</th></tr>{rows}</table>'
             f'<div class="part">Students who were a big help<span class="acc"> ·</span></div>{lines(2, 28)}'
             f'<div class="part">Anything I should know?<span class="acc"> ·</span></div>{lines(3, 28)}'
             f'<div class="part">How did it go?<span class="acc"> ·</span></div>'
             f'<div style="display:flex;gap:18pt;font-size:12pt">'
             + "".join(f'<div>{checkbox(12)} &nbsp;{g}</div>' for g in ("Smoothly", "Mostly smoothly", "It was a challenge"))
             + f'</div><div class="part">Copies left over<span class="acc"> ·</span></div>{lines(1)}')
    return page("Sub report · notes for the music teacher", "FOR THE SUB", "Leave on the desk", inner, n, watermark)


def sets_page(n, watermark=False):
    items = [("January Music Sub Plans K-5 | Goals, Rhythm Words, Music Jobs | No Prep, No Tech",
              "The full January bundle has 8 days, and this plan is Day 6 of it. Every day has a timed plan with words to say, a K–2 sheet and a 3–5 sheet, plus answer keys and sub tools."),
             ("February Music Sub Plans K-5 | Black History Month Musicians | No Prep, No Tech",
              "Eight more days in the same format, with a different theme."),
             ("Year-Long Music Sub Plans K-5 Bundle | 12 Months, 96 Days | No Prep, No Tech",
              "All 12 monthly Music Sub Plans bundles together, 96 days in all.")]
    boxes = "".join(f'<div class="box" style="margin:0 0 16pt;padding:14pt 16pt"><div style="font-family:Oswald;font-weight:700;font-size:13.5pt;line-height:1.2;margin-bottom:6pt;color:{ACCENT}">{escape(t)}</div>'
                    f'<div style="font-size:12.5pt;line-height:1.4">{escape(d)}</div></div>' for t, d in items)
    stats = "".join(f'<div class="box" style="flex:1;text-align:center;padding:10pt 6pt"><div class="h" style="font-size:30pt;color:{ACCENT}">{a}</div>'
                    f'<div style="font-family:Oswald;font-weight:500;text-transform:uppercase;letter-spacing:.05em;font-size:11pt;margin-top:3pt">{b}</div></div>'
                    for a, b in (("8", "days in each month"), ("16", "student sheets"), ("30–45", "minutes per day")))
    inner = (f'<div class="how" style="font-size:12.5pt">Did this day help? There is more where it came from. These Hudson Beat resources are also available on Teachers Pay Teachers. '
             f'Search for the title, or follow the store.</div>{boxes}'
             f'<div class="part">Monthly bundles at a glance<span class="acc"> ·</span></div>'
             f'<div style="display:flex;gap:12pt;margin-bottom:10pt">{stats}</div>'
             f'<p style="font-size:12pt;line-height:1.4;margin:0 0 8pt">Each monthly Music Sub Plans K-5 bundle has eight days like this one, with the sub needing no technology and no music skills. '
             f'The Year-Long Music Sub Plans K-5 Bundle is also available.</p>'
             f'<div class="box" style="margin-top:auto;text-align:center;font-size:12.5pt"><b>Follow the {BRAND} store</b> on Teachers Pay Teachers for new music resources every week.</div>')
    return page("More no-prep, no-tech days from the store", "MORE", "See the full sets", inner, n, watermark)


# ---------------------------------------------------------------- teacher, terms, cover
def teacher_page(n):
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{prange(f, l)}</td><td>{u}</td></tr>" for a, f, l, u in PARTS)
    return (f'<section class="page doc"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">Free Music Sub Plan K–5 · one no-prep, no-tech day · Music Jobs</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2>'
            f'<p>One complete music lesson a substitute can teach with no tech, no instruments and no music background: a step-by-step plan with words to say and timed steps '
            f'(about {PLAN_TOTAL} minutes), a K–2 sheet, a 3–5 sheet and an answer key. The day is about five jobs in music: conductor, instrument maker, sound engineer, radio host and music teacher. '
            f'It has no season or holiday in it, so it works any day of the school year.</p>'
            f'<h2>Set up the sub tub (about 5 minutes)</h2><ol>'
            f'<li>Fill in the welcome sheet (page {IX["welcome"]}).</li>'
            f'<li>Print the quick start, the plan, the sub report and the answer key.</li>'
            f'<li>Copy the K–2 sheet ({pg("k2")}) and the 3–5 sheet ({pg("g35")}) for your largest class, and put everything in a folder.</li></ol>'
            f'<h2>Why subs can teach it</h2>'
            f'<p>The lesson is reading, talking, matching, drawing and acting. Nobody has to read music or use an instrument. Every step has words to say.</p>'
            f'</div><div>'
            f'<h2>What’s inside ({TOTAL} pages)</h2><table class="t"><tr><th>Part</th><th>Pages</th><th>Use</th></tr>{trs}</table>'
            f'<h2>One plan, two levels</h2>'
            f'<p>Both sheets use the same reading about the same five jobs. K–2 students listen, circle three answers and draw. Students in grades 3–5 read a passage, match the jobs, and write a job ad or interview questions.</p>'
            f'<h2>Standards</h2><p>Supports relating music to varied contexts and daily life (MU:Cn11.0), National Core Arts Standards, Music, grades K–5.</p>'
            f'<h2>Good to know</h2><ul><li>Prints well in black and white.</li>'
            f'<li>Includes {SHEETS} student sheets and 1 answer key.</li></ul>'
            f'<p class="small">All text and art are original. No lyrics or copyrighted characters are used.</p>'
            f'</div></div><div style="flex:1"></div>{foot(f"Page {n}")}</section>')


def terms_page(n):
    return (f'<section class="page doc"><div class="rule"><h1>Terms of Use</h1>'
            f'<div class="l" style="font-size:13pt">Thank you for downloading!</div></div>'
            f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This free resource is for <b>one teacher</b> to use with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Leave the pages for a substitute teacher who teaches your own students.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district.</li>'
            f'<li>Post any part of it publicly, or on a shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. '
            f'If something looks wrong, let me know there and I will fix it.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>Lesson, worksheets, drawings and layouts: original work, {BRAND} by {STORE}. The clipboard art on the cover is original {BRAND} art.</li>'
            f'<li>Descriptions of the jobs are kept short and general.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div class="box" style="margin-top:10pt;display:flex;gap:16pt;align-items:center;padding:12pt 14pt">'
            f'<div style="display:flex;gap:6pt">{star_svg(34)}{star_svg(34)}{star_svg(34)}</div>'
            f'<div style="font-size:11.5pt;line-height:1.36"><div class="h" style="font-size:17pt;margin-bottom:3pt">Thank you! Please rate this resource</div>'
            f'You earn TpT credits for leaving feedback, and your rating helps other teachers find this. Follow the {BRAND} store for new music resources every week.</div></div>'
            f'<div style="flex:1"></div>{foot(f"Page {n}")}</section>')


def hero_wrap(w_in, h_in, scale_in):
    """The hero's drawing sits in the middle of a large white square; show the middle (white margins only are left out)."""
    cx, cy = 715 / 1400 * scale_in, 691 / 1400 * scale_in
    return (f'<div style="width:{w_in}in;height:{h_in}in;overflow:hidden;position:relative"><img src="../art/hero.png" alt="" '
            f'style="position:absolute;width:{scale_in}in;height:{scale_in}in;left:{w_in / 2 - cx:.3f}in;top:{h_in / 2 - cy:.3f}in"></div>')


def cover_page():
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div style="display:flex;align-items:center;gap:0.3in">'
            f'<div style="display:flex;flex-direction:column;gap:9pt">'
            + "".join(f'<div style="background:{c};color:#fff;font-family:Oswald;font-weight:700;font-size:15pt;letter-spacing:.06em;padding:4pt 12pt 5pt;border-radius:4pt;text-align:center">{t}</div>'
                      for t, c in (("FREE", ACCENT), ("NO PREP", "#000"), ("NO TECH", "#000"))) +
            f'</div>{hero_wrap(5.0, 4.4, 9.8)}</div>'
            f'<div class="ctitle"><div class="a">FREE</div><div class="b">MUSIC SUB PLAN K–5</div>'
            f'<div class="c">One complete day · K–2 and 3–5 sheets · answer key</div></div>'
            f'<div class="cband">Grades K–5 <em>·</em> 1 day <em>·</em> {SHEETS} worksheets <em>·</em> {TOTAL} pages</div></section>')


# ---------------------------------------------------------------- assemble
RENDER = {
    "cover": lambda n, w: cover_page(), "teacher": lambda n, w: teacher_page(n), "welcome": welcome_page, "quick": quick_page,
    "plan": plan_page, "k2": k2_page, "g35": g35_page, "key": key_page, "report": report_page, "sets": sets_page,
    "terms": lambda n, w: terms_page(n),
}


def render_page(key, watermark=False):
    return RENDER[key](IX[key], watermark)


PREVIEW_PICKS = ["plan", "k2", "g35", "key"]


def preview_pages():
    return [render_page(p, watermark=True) for p in PREVIEW_PICKS]


SHOT_KEYS = ["plan", "quick", "k2", "g35", "key", "welcome", "report", "sets"]


# ---------------------------------------------------------------- square images (2000 x 2000)
# ---------------------------------------------------------------- square images (2000 x 2000)
SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; }
.sq .store { position: absolute; left: 24px; right: 24px; top: 30px; text-align: center; font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; position: absolute; left: 24px; right: 24px; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; position: absolute; left: 24px; right: 24px; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; }
.sq .band em { font-style: normal; color: ACCENT_LIGHT; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: absolute; overflow: hidden; }
.shot img { display: block; width: 100%; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 20px; text-align: center; position: absolute; }
.swm { position: absolute; left: 50%; top: 50%; transform: translate(-50%,-50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
       color: rgba(0,0,0,.14); white-space: nowrap; letter-spacing: .06em; }
.rib { position: absolute; font-family: 'Oswald'; font-weight: 700; color: #fff; text-align: center; border-radius: 6px; letter-spacing: .05em; }
.card { position: absolute; border: 2px solid #000; box-shadow: 8px 8px 0 #000; background: #fff; text-align: center; }
.card b { display: block; font-family: 'Oswald'; font-weight: 700; color: ACCENT; line-height: 1; }
.card span { display: block; font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; letter-spacing: .06em; }
.num { position: absolute; width: 56px; height: 56px; border-radius: 50%; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 34px; text-align: center; line-height: 56px; }
""".replace("ACCENT_LIGHT", ACCENT_LIGHT).replace("ACCENT", ACCENT)

FONT_PRIME = ('<div style="position:absolute;left:-9999px;font-family:\'Source Sans 3\'">'
              '<span style="font-weight:400">a</span><span style="font-weight:600">a</span><i style="font-weight:400">a</i></div>')


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{FONT_PRIME}{body}</body></html>')


def hd(txt, size, top):
    return f'<div class="hd" style="font-size:{size}px;top:{top}px">{txt}</div>'


def sub(txt, size, top):
    return f'<div class="sub" style="font-size:{size}px;top:{top}px">{txt}</div>'


def shot(src, left, top, width, wmsize=90, wm_on=True, cls="shot"):
    h = width * 11 / 8.5
    return (f'<div class="{cls}" style="left:{left}px;top:{top}px;width:{width}px;height:{h:.0f}px"><img src="{src}">'
            f'{f"<div class=swm style=font-size:{wmsize}px>PREVIEW</div>" if False else ""}</div>')



def cover_square():
    rib = "".join(f'<div class="rib" style="left:36px;top:{y}px;width:172px;height:60px;line-height:62px;font-size:38px;background:{c}">{t}</div>'
                  for t, y, c in (("FREE", 200, ACCENT), ("NO PREP", 274, "#000"), ("NO TECH", 348, "#000")))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="cv-hero" style="position:absolute;left:216px;top:70px;width:560px;height:560px;overflow:hidden">'
        f'<img src="../art/hero.png" style="position:absolute;width:1190px;height:1190px;left:{280 - 608}px;top:{280 - 587}px"></div>'
        f'{rib}'
        f'<div class="shot cv-mock" style="left:762px;top:372px;width:190px;height:246px;transform:rotate(5deg);box-shadow:4px 4px 0 #000">'
        f'<img src="mock.png" style="width:100%;height:100%;object-fit:fill"></div>'
        f'<div class="cv-block" style="position:absolute;left:0;right:0;top:652px;height:210px;background:{ACCENT};text-align:center;color:#fff">'
        f'<div class="hd" style="position:static;font-size:136px;line-height:1;padding-top:4px;letter-spacing:.02em">Free</div>'
        f'<div class="hd" style="position:static;font-size:58px;margin-top:0">Music Sub Plan K–5</div></div>'
        f'<div class="cv-series" style="position:absolute;left:0;right:0;top:862px;height:74px;background:#fff;border-top:3px solid #000;text-align:center;'
        f'font-family:Oswald;font-weight:700;font-size:34px;letter-spacing:.22em;line-height:70px">MUSIC SUB PLANS SERIES</div>'
        f'<div class="band">Grades K–5 <em>·</em> 1 day <em>·</em> {SHEETS} worksheets <em>·</em> {TOTAL} pages</div></div>')


def preview_square_1():
    cards = "".join(f'<div class="card" style="left:650px;top:{y}px;width:300px;height:150px;padding-top:16px"><b style="font-size:76px">{a}</b>'
                    f'<span style="font-size:24px;margin-top:6px">{b}</span></div>'
                    for a, b, y in (("1", "complete day", 232), (f"{PLAN_TOTAL}", "minutes", 412), (f"{SHEETS}", "student sheets", 592)))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>{hd("Any sub can teach it", 74, 78)}'
        f'{sub("Timed steps and words to say on the plan page", 27, 160)}'
        f'{shot("s_plan.png", 80, 222, 520)}{cards}'
        f'<div class="lbl" style="left:650px;top:784px;width:300px;font-size:20px">No music skills needed</div>'
        f'<div class="band">Free <em>·</em> No prep <em>·</em> No tech <em>·</em> K–2 and 3–5</div></div>')


def preview_square_2():
    cols = [("1", "Read the quick start", "s_quick.png", "The first 5 minutes"), ("2", "Follow the plan", "s_plan.png", "Read the words in italics"),
            ("3", "Hand out the sheet", "s_k2.png", "K–2 or 3–5, your choice")]
    out = ""
    for i, (nn, h1, src, cap) in enumerate(cols):
        x = 62 + i * 300
        out += (f'<div class="num" style="left:{x}px;top:222px">{nn}</div>'
                f'<div class="lbl" style="left:{x + 66}px;top:226px;width:204px;text-align:left;font-size:25px;line-height:1.05">{h1}</div>'
                f'{shot(src, x, 300, 266)}'
                f'<div class="lbl" style="left:{x}px;top:672px;width:266px;font-weight:300;text-transform:none;font-size:21px">{cap}</div>')
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>{hd("How it works", 74, 78)}{sub("Three steps for any substitute", 27, 160)}{out}'
        f'<div style="position:absolute;left:62px;right:62px;top:742px;height:120px;border:2px solid #000;box-shadow:8px 8px 0 #000;text-align:center;'
        f'font-family:Oswald;font-weight:700;font-size:38px;line-height:1.15;text-transform:uppercase;padding-top:16px">That is all.<br>'
        f'<span style="color:{ACCENT}">No tech · no prep · no music skills</span></div>'
        f'<div class="band">Free <em>·</em> 1 day <em>·</em> {SHEETS} worksheets <em>·</em> answer key <em>·</em> sub report</div></div>')


SHOTS3 = [("plan", "Sub plan"), ("quick", "Quick start"), ("k2", "K–2 sheet"), ("g35", "3–5 sheet"),
          ("key", "Answer key"), ("welcome", "Welcome sheet"), ("report", "Sub report"), ("sets", "See the full sets")]


def preview_square_3():
    cells = ""
    for i, (k, lab) in enumerate(SHOTS3):
        x = 70 + (i % 4) * 224
        y = 232 + (i // 4) * 332
        cells += shot(f"s_{k}.png", x, y, 196) + f'<div class="lbl" style="left:{x}px;top:{y + 255 + 14}px;width:196px;font-size:17px">{lab}</div>'
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>{hd("Everything inside", 70, 78)}'
        f'{sub("Welcome sheet, lesson plan, 2 worksheets, key and a sub report", 27, 156)}{cells}'
        f'<div class="band">{TOTAL} pages <em>·</em> US Letter PDF <em>·</em> prints in black &amp; white</div></div>')


def node_env():
    env = dict(os.environ)
    if not env.get("NODE_PATH"):
        env["NODE_PATH"] = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    return env


def render(jobs):
    path = os.path.join(BUILD, "jobs.json")
    with open(path, "w") as f:
        json.dump(jobs, f)
    subprocess.run(["node", RENDER_JS, path], check=True, env=node_env(), stdout=subprocess.DEVNULL)


def write(name, txt):
    p = os.path.join(BUILD, name)
    with open(p, "w") as f:
        f.write(txt)
    return p


def pdf_png(src, page_no, out, res=110):
    subprocess.run(["pdftoppm", "-png", "-r", str(res), "-f", str(page_no), "-l", str(page_no), "-singlefile", src,
                    os.path.join(BUILD, out)], check=True)
def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(ln.split()[0], ln.split()[-5]) for ln in out]


def pdf_text(path, n):
    return [subprocess.run(["pdftotext", "-raw", "-f", str(i + 1), "-l", str(i + 1), path, "-"], capture_output=True, text=True, check=True).stdout
            for i in range(n)]


def flat(s):
    return re.sub(r"\s+", " ", s)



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
      const BOX = '.part, .top, .name, .box, .bx, .cut, .doc table, table.t, .grid4, .meta, .steps li, .doc p, .doc ul';
      document.querySelectorAll('.page').forEach((pg, i) => {
        if (pg.classList.contains('cover')) return;
        const pr = pg.getBoundingClientRect();
        const ft = pg.querySelector('.foot');
        if (pg.scrollHeight > pg.clientHeight + 1) res.push(`page ${i + 1}: content overflows the page`);
        if (!ft) { res.push(`page ${i + 1}: no footer`); return; }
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
          if (r.height && (r.right > pr.right - 0.35 * 96 + 0.5 || r.left < pr.left + 0.35 * 96 - 0.5)) res.push(`page ${i + 1}: text "${el.textContent.trim().slice(0, 30)}" too close to the page edge`);
        });
        pg.querySelectorAll('.main *').forEach(el => {
          if (skip(el) || el.closest('svg') || el.tagName === 'tspan') return;
          const r = el.getBoundingClientRect();
          if (r.height > 0 && r.width > 0 && r.bottom > ftop - 8) res.push(`page ${i + 1}: element ${el.tagName}.${el.getAttribute('class') || ''} bottom ${(r.bottom - ftop).toFixed(1)}px vs footer rule (needs <= -8)`);
        });
        pg.querySelectorAll('.box, .cut, .bx, .part').forEach(bx => {
          if (bx.scrollWidth > bx.clientWidth + 1 || bx.scrollHeight > bx.clientHeight + 1) res.push(`page ${i + 1}: content overflows a ${bx.className} box`);
          const br = bx.getBoundingClientRect();
          bx.querySelectorAll('svg, img').forEach(sv => {
            const s = sv.getBoundingClientRect();
            if (s.left < br.left + 3 || s.right > br.right - 3 || s.top < br.top + 3 || s.bottom > br.bottom - 3) res.push(`page ${i + 1}: a drawing is too close to its ${bx.className} box edge`);
          });
        });
        pg.querySelectorAll('.top .t').forEach(t => { if (t.getBoundingClientRect().right > pg.querySelector('.top .tag').getBoundingClientRect().left - 8) res.push(`page ${i + 1}: title crowds the tag`); });
        let maxb = 0;
        pg.querySelectorAll('*').forEach(el => { if (skip(el)) return; const r = el.getBoundingClientRect(); if (r.height > 0 && r.width > 0 && ((el.children.length === 0 && ((el.textContent || '').trim() || el.matches('svg, img'))) || el.matches('.part, .box, table, .cut, .ln2, .fl'))) maxb = Math.max(maxb, r.bottom); });
        if (!pg.classList.contains('doc') && !pg.querySelector('.keepblank') && ftop - maxb > 105) res.push(`page ${i + 1}: blank band of ${(ftop - maxb).toFixed(0)}px above the footer (over 10% of the page)`);
      });
      document.querySelectorAll('.sq').forEach((sq, i) => {
        const sr = sq.getBoundingClientRect();
        const bandEl = sq.querySelector('.band');
        const btop = bandEl.getBoundingClientRect().top;
        const full = el => el.matches('.cv-block, .cv-series, .band') || (el.tagName === 'IMG' && el.closest('.cv-hero'));
        sq.querySelectorAll('.shot, .card, .rib, .num, .lbl, .sub, .hd, .store, img').forEach(el => {
          if (full(el) || el.closest('.cv-block')) return;
          const r = el.getBoundingClientRect();
          const w = el.classList.contains('shot') || el.classList.contains('card') ? 8 : 0;
          if (r.left < sr.left + 24 || r.right + w > sr.right - 24) res.push(`square ${i + 1}: ${el.className || el.tagName} within 24px of a side edge`);
          if (r.top < sr.top + 16) res.push(`square ${i + 1}: ${el.className || el.tagName} within 16px of the top`);
          if (!el.closest('.cv-block') && el.className !== 'cv-series' && r.bottom + w > btop - 8 && !el.matches('.cv-block *')) res.push(`square ${i + 1}: ${el.className || el.tagName} within 8px of the band`);
        });
        sq.querySelectorAll('img').forEach(im => { if (!im.complete || im.naturalWidth === 0) res.push(`square ${i + 1}: an image did not load`); });
        const els = [...sq.querySelectorAll('.store, .hd, .sub, .lbl, .shot, .card, .rib, .cv-hero')].filter(e => !e.closest('.cv-block'))
          .map(e => ({ e, r: e.getBoundingClientRect() }));
        for (let a = 0; a < els.length; a++) for (let c = a + 1; c < els.length; c++) {
          const A = els[a].r, B = els[c].r;
          const pad = 6;
          const ov = A.left < B.right + (els[c].e.matches('.shot, .card') ? 8 : 0) - 0 && B.left < A.right + (els[a].e.matches('.shot, .card') ? 8 : 0) && A.top < B.bottom && B.top < A.bottom;
          if (ov) {
            const allowed = (els[a].e.matches('.cv-mock') && els[c].e.matches('.cv-hero')) || (els[c].e.matches('.cv-mock') && els[a].e.matches('.cv-hero'));
            const inside = (els[a].e.matches('.lbl, .num') || els[c].e.matches('.lbl, .num')) && false;
            if (!allowed && !inside) res.push(`square ${i + 1}: ${els[a].e.className || els[a].e.tagName} overlaps ${els[c].e.className || els[c].e.tagName}`);
          }
        }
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


def key_text_errors(txt):
    """The answers printed in the PDF's key page equal the checked data."""
    errs = []
    k = flat(txt[IX["key"] - 1])
    for i, (q, o, ans) in enumerate(K2_Q):
        if f"{i + 1} {q} {o[ans]}" not in k:
            errs.append(f"key: K-2 row {i + 1} not found")
    for i in range(5):
        if f"{i + 1} {JOBS[i][0]} {JOBS[i][1]} {'ABCDE'[MATCH_ORDER.index(i)]}" not in k:
            errs.append(f"key: 3-5 match row {i + 1} not found")
    # the 3-5 sheet shows the descriptions in MATCH_ORDER, lettered A-E
    s = flat(txt[IX["g35"] - 1])
    for j, kx in enumerate(MATCH_ORDER):
        if f"{'ABCDE'[j]} {JOBS[kx][1]}" not in s:
            errs.append(f"3-5 sheet: description {'ABCDE'[j]} missing or out of order")
    r = flat(txt[IX["k2"] - 1])
    for sent in K2_TEXT:
        if sent not in r:
            errs.append("K-2 sheet lacks a reading sentence")
    return errs




def tpt_json(pages):
    return {
        "price": PRICE, "license_price": PRICE, "free": True, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": ["Music"], "tags": TAGS, "formats": ["PDF"], "pages": pages, "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


# ---------------------------------------------------------------- UPLOAD.md (generated so counts always agree)
SECTION_BULLETS = [  # (description bullet, page count, UPLOAD section label); the counts are computed from PARTS
    ("Cover and teacher notes with setup steps and a page guide", "Cover and teacher notes"),
    ("Welcome sheet for the teacher to fill in, and a sub quick start", "For the substitute"),
    ("The lesson, Music Jobs: a scripted plan with timed steps, a K–2 student sheet, a 3–5 student sheet and an answer key", "The lesson: Music Jobs"),
    ("Sub report form for notes back to you", "Sub report"),
    ("A “See the full sets” page about more Hudson Beat sub plans", "See the full sets"),
    ("Terms of use, credits and a thank-you", "Terms and thank you"),
]


def section_counts():
    return [(label, IX[b] - IX[a] + 1) for label, a, b, _ in PARTS]


def upload_md():
    sc = section_counts()
    assert sum(c for _, c in sc) == TOTAL
    assert [l for l, _ in sc] == [l for _, l in SECTION_BULLETS]
    pagelist = "\n".join(f"- {l}: {c}" for l, c in sc)
    bullets = "\n".join(f"• {b} ({c} page{'s' if c != 1 else ''})" for (b, _), (_, c) in zip(SECTION_BULLETS, sc))
    desc = f"""Need a sub plan a substitute can teach without any music background, any technology, or any prep from you? This FREE day is ready to print and hand over. It is one complete music lesson, Music Jobs, with a step-by-step plan (timed steps and the words to say), a student sheet for grades K–2, a student sheet for grades 3–5, and an answer key. It has no season or holiday in it, so you can use it any day of the school year.

WHAT'S INCLUDED ({TOTAL} pages, PDF, US Letter)
{bullets}

THE DAY: MUSIC JOBS (about {PLAN_TOTAL} minutes)
Students learn five jobs in music: conductor, instrument maker, sound engineer, radio host and music teacher. K–2 students hear a short reading, circle three answers and draw a music job. Students in grades 3–5 read a passage of about {round(len(G35_TEXT.split()) / 5) * 5} words, match each job to its description, then write a job ad or five interview questions. The plan ends with an act-it-out guessing game.

WHY IT WORKS FOR SUBS
• No tech: nothing needs a computer, projector, speaker or video. Paper, pencils, crayons, hands and voices only
• No music skills: the sub never reads music or sings
• No prep: print it, put it in a folder, and go. One plan covers a mixed K–5 class

MORE SUB PLANS
The monthly Music Sub Plans K-5 bundles and the Year-Long Music Sub Plans K-5 Bundle are also available from Hudson Beat. The last page of this file names them.

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.

{DISCLOSURE}"""
    return f"""# UPLOAD: Free Music Sub Plan K–5, One No-Prep, No-Tech Day (TpT 141)

Free follower magnet. One complete day taken from the January monthly bundle (tpt/075, its Day 6, "Music Job Goals") and made evergreen: month wording removed, titled "Music Jobs". These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`.

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL} pages, US Letter portrait.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages.

## 1. Title

```
{LISTING_TITLE}
```
({len(LISTING_TITLE)} characters; the limit is 80.)

## 2. Description

```
{desc}
```

## 3. Grades

Kindergarten, 2nd, 3rd, 5th (`kindergarten`, `2nd-grade`, `3rd-grade`, `5th-grade` in tpt.json): both ends of K–5 and the K–2 / 3–5 split, as on item 007.

## 4. Subjects and tags

- Subject: Music
- Tags: {", ".join(TAGS)} (all exact, pickable entries in tpt/TAG-OPTIONS.json; no season or holiday tag, because the day is evergreen)

## 5. Page count by section

{pagelist}
- Total: {TOTAL}

## 6. Price

**$0 (Free Resource).** Tick the "Free Resource" checkbox (`#item-free`) as for 028 and 072. `tpt.json` has `price`/`license_price` "0.00" and `"free": true`. Note: tools/tpt.js only fills the price boxes and does not know the Free checkbox (see the 028 notes); not touched here.

## 7. Preview

Free. Preview PDF (4 watermarked pages): the sub plan, the K–2 sheet, the 3–5 sheet and the answer key.

## 8. The "see the full sets" page (page {IX['sets']})

It names these Hudson Beat products by their TpT title words, with no web addresses and no promise beyond "also available":
- January Music Sub Plans K-5 | Goals, Rhythm Words, Music Jobs | No Prep, No Tech
- February Music Sub Plans K-5 | Black History Month Musicians | No Prep, No Tech
- Year-Long Music Sub Plans K-5 Bundle | 12 Months, 96 Days | No Prep, No Tech
Buyers are told to search the title on Teachers Pay Teachers or follow the store.

## 9. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Tick the Free Resource checkbox; confirm the tags, the "Included" answer-key option and the tax code in a `--dry-run`.
- Art: the clipboard hero is the pre-made `art/hero.png`; everything else is drawn in code.
- Open owner question: logo beside HUDSON BEAT (see tpt/STYLE.md).
"""


# ---------------------------------------------------------------- build
def build():
    os.makedirs(BUILD, exist_ok=True)
    problems = verify_data()
    if problems:
        print("\n".join(problems))
        sys.exit("data check failed; not rendering")
    full = write("resource.html", html_doc([render_page(p) for p in PLAN], TITLE))
    prev = write("preview.html", html_doc(preview_pages(), "Preview"))
    shots = write("shots.html", html_doc([render_page(k, True) for k in SHOT_KEYS], "Shots"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}, {"html": shots, "pdf": os.path.join(BUILD, "shots.pdf")}])
    spdf = os.path.join(BUILD, "shots.pdf")
    for i, k in enumerate(SHOT_KEYS):
        pdf_png(spdf, i + 1, f"s_{k}", 110)
    pdf_png(PREVIEW_PDF, 1, "mock", 110)
    sq = [write("cover.html", cover_square()), write("p1.html", preview_square_1()), write("p2.html", preview_square_2()),
          write("p3.html", preview_square_3())]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(TOTAL), f, indent=2, ensure_ascii=False)
        f.write("\n")
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    print(f"built {PDF} ({TOTAL} pages), {PREVIEW_PDF}, cover + 3 previews, tpt.json, UPLOAD.md")


# ---------------------------------------------------------------- checks
DEVICE_RE = re.compile(
    r"\b(computers?|laptops?|tablets?|chromebooks?|ipads?|projectors?|smart ?boards?|speakers?|recordings?|recorded|videos?|youtube|spotify|qr|"
    r"websites?|web ?sites?|internet|online|apps?|sing|sings|singing|sang|sung|songs?|play|plays|played|playing|"
    r"notation|staff|clef|treble|bass|sheet music|quarter notes?|eighth notes?|half notes?|whole notes?|sharps?|flats?|solfege|"
    r"key signature|time signature|pitch|pitches|melody|chords?)\b", re.I)
MONTH_RE = re.compile(r"\b(january|february|march|april|may|june|july|august|september|october|november|december|new year|winter|snow\w*|spring|summer|"
                      r"autumn|fall|halloween|thanksgiving|christmas|valentine\w*|holiday|holidays|season\w*|resolution\w*|martin luther|"
                      r"back to school|this month|this week)\b", re.I)


def count_syl(name):
    return sum(len(p.split("-")) for p in JOB_SYL_SPLIT[name].split())


def verify_data():
    errs = []
    n35 = len(G35_TEXT.split())
    if not 125 <= n35 <= 200:
        errs.append(f"3-5 reading is {n35} words")
    if not 5 <= len(K2_TEXT) <= 8:
        errs.append("K-2 reading sentence count")
    for q, opts, a in K2_Q:
        if not 0 <= a < len(opts):
            errs.append(f"K-2 question '{q}': answer index out of range")
        phrase = " ".join(q.replace("Whose goal is to ", "").rstrip("?").split()[:3]).lower()
        for o in opts:
            hit = [s for s in K2_TEXT if o in s.lower() and phrase in s.lower()]
            if (o == opts[a]) != bool(hit):
                errs.append(f"K-2 question '{q}': choice '{o}' {'is not' if o == opts[a] else 'is also'} supported by the reading")
    if sorted(MATCH_ORDER) != list(range(5)):
        errs.append("match order is not a permutation")
    if len({j for j, _ in JOBS}) != 5:
        errs.append("five distinct jobs wanted")
    # each job named in the reading
    for j, d in JOBS:
        if j.split()[0] not in G35_TEXT.lower() and j not in G35_TEXT:
            errs.append(f"3-5 reading does not name {j}")
        if j not in " ".join(K2_TEXT).lower():
            errs.append(f"K-2 reading does not name {j}")
    # the extra-time game: syllable counts and the claimed winner
    for j, c in JOB_SYL.items():
        if count_syl(j) != c:
            errs.append(f"{j}: syllable table says {c}, split says {count_syl(j)}")
    top = [j for j, c in JOB_SYL.items() if c == max(JOB_SYL.values())]
    if top != ["instrument maker"] or "instrument maker, 5 claps" not in PLAN_EXTRA:
        errs.append("Extra-time claim about the job name with the most claps is wrong")
    tot = PLAN_TOTAL
    if not 30 <= tot <= 45:
        errs.append(f"steps add to {tot} min, not 30-45")
    if len(PLAN) != len(set(PLAN)) or TOTAL != 11 or not 8 <= TOTAL <= 12:
        errs.append("page plan")
    covered = set()
    for _, a, b, _ in PARTS:
        covered |= set(PLAN[IX[a] - 1:IX[b]])
    if covered != set(PLAN):
        errs.append(f"teacher table misses pages: {sorted(set(PLAN) - covered)}")
    # evergreen: no month, season or holiday words in any text the buyer sees
    src = open(os.path.abspath(__file__)).read()
    for m in MONTH_RE.finditer(" ".join(K2_TEXT) + " " + G35_TEXT + " " + " ".join(h + t for _, h, t in PLAN_STEPS) + PLAN_EXTRA + PLAN_SHORT):
        errs.append(f"evergreen: day text uses '{m.group(0)}'")
    return errs


def verify_layout():
    js = os.path.join(BUILD, "layout.js")
    with open(js, "w") as fh:
        fh.write(LAYOUT_JS)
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
    h = Image.open(HERO)
    if h.size != (1400, 1400):
        errs.append("hero.png is not the pre-made 1400x1400 file")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        name = os.path.basename(p)
        im = Image.open(p).convert("L")
        if im.size != (2000, 2000):
            errs.append(f"{name}: not 2000x2000")
            continue
        px = im.load()
        ytop = 2000
        for y in range(1999, 0, -1):
            if px[2, y] < 60 and px[1997, y] < 60:
                ytop = y
            else:
                break
        if ytop > 1990 or ytop < 1700:
            errs.append(f"{name}: bottom band not found (starts at {ytop})")
        limit = ytop - 4 if name != "cover.png" else 1290
        for edge, pts in (("top", [(x, y) for x in range(0, 2000, 2) for y in range(0, 14)]),
                          ("left", [(x, y) for x in range(0, 14) for y in range(0, limit, 2)]),
                          ("right", [(x, y) for x in range(1986, 2000) for y in range(0, limit, 2)])):
            if any(px[x, y] < 235 for x, y in pts):
                errs.append(f"{name}: art or ink touches the {edge} edge")
        rows = [sum(1 for x in range(0, 2000, 8) if px[x, y] < 200) for y in range(0, 2000, 2)]
        run = best = 0
        for y in range(120, ytop, 2):
            if rows[y // 2] == 0:
                run += 2
                best = max(best, run)
            else:
                run = 0
        if best > 240:
            errs.append(f"{name}: blank band of {best}px")
        cols = [x for x in range(0, 2000, 2) if any(px[x, y] < 200 for y in range(120, limit, 4))]
        if cols and (min(cols) < 40 or max(cols) > 1960):
            errs.append(f"{name}: content within 40px of the left or right edge")
    cover = open(os.path.join(BUILD, "cover.html")).read()
    if "swm" in re.sub(r"<style>.*?</style>", "", cover, flags=re.S):
        errs.append("cover.png carries a watermark")
    for t in ("FREE", "NO PREP", "NO TECH", "MUSIC SUB PLANS SERIES", f"{TOTAL} pages", f"{SHEETS} worksheets"):
        if t not in cover:
            errs.append(f"cover.png lacks '{t}'")
    return errs


def verify_files():
    errs = []
    from pypdf import PdfReader
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON, HERO]:
        if not os.path.exists(p):
            errs.append(f"missing {os.path.relpath(p, HERE)}")
    if errs:
        return errs
    for path, want in ((PDF, TOTAL), (PREVIEW_PDF, 4)):
        rd = PdfReader(path)
        if len(rd.pages) != want:
            errs.append(f"{os.path.basename(path)}: {len(rd.pages)} pages, expected {want}")
        for i, pg_ in enumerate(rd.pages):
            if abs(float(pg_.mediabox.width) - 612) > 1 or abs(float(pg_.mediabox.height) - 792) > 1:
                errs.append(f"{os.path.basename(path)} p{i + 1}: not US Letter")
        for name, emb in pdf_fonts(path):
            if emb != "yes":
                errs.append(f"{os.path.basename(path)}: font {name} not embedded")
            if not re.search(r"oswald|sourcesans", name.lower()):
                errs.append(f"{os.path.basename(path)}: unexpected font {name} (a glyph fell back to a system font)")
    rd = PdfReader(PDF)
    txt = pdf_text(PDF, len(rd.pages))
    fl_ = [flat(t) for t in txt]
    txt_lines_all = [ln.strip() for t in txt for ln in t.splitlines()]
    boxes = subprocess.run(["pdftotext", "-bbox", PDF, "-"], capture_output=True, text=True, check=True).stdout
    for i, pgx in enumerate(re.findall(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', boxes, re.S)):
        if i == 0:
            continue
        ys = [float(m) for m in re.findall(r'yMax="([\d.]+)">Lotze', pgx[2])]
        if not ys:
            errs.append(f"p{i + 1}: footer not found")
        elif max(ys) > float(pgx[1]) - 0.35 * 72:
            errs.append(f"p{i + 1}: footer ends {float(pgx[1]) - max(ys):.1f}pt from the bottom edge (< 25pt)")
    for i, t in enumerate(fl_):
        if len(t) < 40:
            errs.append(f"PDF page {i + 1} looks blank")
        if "PREVIEW" in t:
            errs.append(f"product PDF page {i + 1} carries a PREVIEW watermark")
        if i > 0 and "Brian Lotze · Hudson Beat" not in t:
            errs.append(f"page {i + 1}: footer missing")
        if i > 0 and not re.search(rf"Page {i + 1}\b", t):
            errs.append(f"page {i + 1}: page number in the footer is wrong")
    errs += key_text_errors(txt)
    # hard rules: every page of the PDF and the preview, and the listing text
    ptxt = pdf_text(PREVIEW_PDF, 4)
    scan_src = [("PDF page %d" % (i + 1), t) for i, t in enumerate(fl_)] + [("preview page %d" % (i + 1), flat(t)) for i, t in enumerate(ptxt)]
    for lab, t in scan_src:
        for m in DEVICE_RE.finditer(t):
            errs.append(f"{lab}: hard-rule word '{m.group(0)}' ...{t[max(0, m.start() - 30):m.end() + 20]}...")
        for m in re.finditer(r"(?i)\b(AI|artificial intelligence|handmade|hand-made|hand-checked|classroom-tested|classroom tested|chatgpt|generated)\b", t):
            errs.append(f"{lab}: forbidden word '{m.group(0)}'")
    up = open(UPLOAD).read()
    desc = up.split("## 2. Description")[1].split("## 3.")[0]
    for m in re.finditer(r"\b(sing|sings|singing|play|plays|playing|played)\b", desc, re.I):
        if not re.search(r"never reads music or sings", desc[max(0, m.start() - 40):m.end() + 5]):
            errs.append(f"UPLOAD.md description uses '{m.group(0)}'")
    for m in re.finditer(r"(?i)\b(AI|artificial intelligence|handmade|hand-checked|classroom-tested|checked by hand)\b", up):
        errs.append(f"UPLOAD.md says '{m.group(0)}'")
    if re.search(r"https?://|www\.", " ".join(fl_) + up.split("## 8.")[0]):
        errs.append("a web address is printed in the product or description")
    # page references
    for i, t in enumerate(fl_):
        for m in re.finditer(r"(?i)\bpages? (\d+)(?:–(\d+))?", t):
            a, b = int(m.group(1)), int(m.group(2) or m.group(1))
            if a < 1 or b > TOTAL or b < a:
                errs.append(f"page {i + 1}: reference '{m.group(0)}' is outside the {TOTAL}-page file")
    plan_t = fl_[IX["plan"] - 1]
    for kx in ("k2", "g35", "key"):
        if f"page {IX[kx]}" not in plan_t:
            errs.append(f"plan does not point to {kx}")
    for kx in ("k2", "g35"):
        if f"Answer key on page {IX['key']}" not in fl_[IX[kx] - 1]:
            errs.append(f"{kx}: answer-key cross-reference missing")
    if "GRADES K–2" not in fl_[IX["k2"] - 1] or "GRADES 3–5" not in fl_[IX["g35"] - 1]:
        errs.append("grade tags on the sheets")
    for a_, b_, c_, _ in PARTS:
        if prange(b_, c_) not in fl_[IX["teacher"] - 1]:
            errs.append(f"teacher notes lack range {prange(b_, c_)}")
    if f"({TOTAL} pages)" not in fl_[IX["teacher"] - 1].lower() or f"Includes {SHEETS} student sheets" not in fl_[IX["teacher"] - 1]:
        errs.append("teacher page counts")
    if f"about {PLAN_TOTAL} min" not in plan_t:
        errs.append("plan minutes")
    # the see-the-full-sets page names the three titles exactly and promises nothing else
    sets_t = fl_[IX["sets"] - 1]
    for t in ("January Music Sub Plans K-5 | Goals, Rhythm Words, Music Jobs | No Prep, No Tech",
              "February Music Sub Plans K-5 | Black History Month Musicians | No Prep, No Tech",
              "Year-Long Music Sub Plans K-5 Bundle | 12 Months, 96 Days | No Prep, No Tech", "also available"):
        if t not in sets_t:
            errs.append(f"sets page lacks '{t}'")
    for m in re.finditer(r"(?i)\b(save|sale|discount|off|coupon|\$\d+|percent|%)\b", sets_t):
        errs.append(f"sets page makes a promise: '{m.group(0)}'")
    if any(re.search(r"\bpages?$", x) and re.match(r"\d", y) for x, y in zip(txt_lines_all, txt_lines_all[1:])):
        errs.append("a page reference wraps across a line")
    if sum(1 for t in ptxt if t.count("PREVIEW") == 1) != 4:
        errs.append("preview PDF: each of the 4 pages needs exactly one PREVIEW watermark")
    st = pdf_text(os.path.join(BUILD, "shots.pdf"), len(SHOT_KEYS))
    if sum(1 for t in st if t.count("PREVIEW") == 1) != len(SHOT_KEYS):
        errs.append("page shots used on the cover and previews are not all watermarked")
    errs += verify_images()
    # metadata
    tj = json.load(open(TPT_JSON))
    topts = json.load(open(os.path.join(TPT, "TAG-OPTIONS.json")))["options"]
    sopts = json.load(open(os.path.join(TPT, "SUBJECT-OPTIONS.json")))
    sopts = sopts["options"] if isinstance(sopts, dict) else sopts
    if tj["tags"] != TAGS or not 1 <= len(tj["tags"]) <= 6 or any(t not in topts for t in tj["tags"]):
        errs.append("tpt.json tags must be exact entries from TAG-OPTIONS.json")
    if tj["subjects"] != ["Music"] or "Music" not in sopts or tj["grades"] != ["kindergarten", "2nd-grade", "3rd-grade", "5th-grade"]:
        errs.append("tpt.json subjects or grades")
    if tj["price"] != "0.00" or tj["license_price"] != "0.00" or tj.get("free") is not True or not tj.get("tax_code") or tj["pages"] != len(rd.pages):
        errs.append("tpt.json must be free ($0.00, free true), with the tax code and the page count")
    for k, f in tj["files"].items():
        if not os.path.exists(os.path.join(HERE, f)):
            errs.append(f"tpt.json file {k} missing: {f}")
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```\n\((\d+) characters", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block or its character count not found")
    else:
        title = m.group(1).strip()
        if len(title) > 80 or int(m.group(2)) != len(title):
            errs.append("UPLOAD.md: title over 80 characters or the stated count is wrong")
        if not title.startswith("Free Music Sub Plan"):
            errs.append("title must start 'Free Music Sub Plan'")
        if MONTH_RE.search(title):
            errs.append("title carries a seasonal or holiday word")
    for need in (f"{TOTAL} pages", "Year-Long Music Sub Plans K-5 Bundle", "leave a rating", "Follow the Hudson Beat store", "FREE", "$0 (Free Resource)"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    sec = up.split("## 5. Page count by section")[1].split("##")[0]
    nums = [int(x) for x in re.findall(r"^- (?!Total)[^\n]*: (\d+)$", sec, re.M)]
    if sum(nums) != TOTAL:
        errs.append(f"UPLOAD.md page list sums to {sum(nums)}, PDF has {TOTAL}")
    dn = [int(x) for x in re.findall(r"^• [^\n]*\((\d+) pages?\)", desc, re.M)]
    if sum(dn) != TOTAL:
        errs.append(f"UPLOAD.md description page list sums to {sum(dn)}, PDF has {TOTAL}")
    if f"({TOTAL} pages," not in desc:
        errs.append("UPLOAD.md description page total")
    if f"about {round(len(G35_TEXT.split()) / 5) * 5} words" not in desc:
        errs.append("UPLOAD.md: 3-5 passage length in words differs from the reading")
    if f"about {PLAN_TOTAL} minutes" not in desc:
        errs.append("UPLOAD.md: minutes")
    if up != upload_md():
        errs.append("UPLOAD.md is out of date: run gen.py")
    for f in ("release", "uploaded"):
        if os.path.exists(os.path.join(HERE, f)):
            errs.append(f"{f} exists: only the Manager / uploader writes it")
    return errs


def check():
    errs = verify_data() + verify_layout() + verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        if len(errs) > 80:
            print(f" ... and {len(errs) - 80} more")
        sys.exit(1)
    print(f"CHECK OK: K-2 questions are each supported by exactly one sentence of the reading; 5 jobs matched and the key re-read from the PDF; "
          f"plan steps add to {PLAN_TOTAL} min; extra-time syllable claim computed; no month, season or holiday words in the day text; "
          f"page references, footers ({TOTAL} Letter pages, 0.35in edges) verified on rendered output; hard-rule scan of every PDF, preview and listing text found no device, "
          f"singing, playing or notation words; preview 4 pages with one PREVIEW each; images 2000x2000 with clean edges; free pricing; tpt.json and UPLOAD.md agree.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
