#!/usr/bin/env python3
"""Logic Pro Project Mega Pack (TpT 102): ZIP bundle of ALL live holiday Logic Pro kits (19 members: 031 036 040 045 048 053 057 061 063 067 070 076 080 083 087 090 092 098 101),
with its own guide, cover, previews and listing files.

    python3 gen.py            build everything into this folder
    python3 gen.py --check    recompute sum, price, saving $ and %, chip, page and slide counts, titles, grades, class periods from the member files; verify the ZIP (SHA-256
                              against the member source files, the members' own shipped ZIPs and Volume 1's ZIP), counts vs drawings, layout, images, tpt.json, UPLOAD.md

Member data (price, pages, grades, class periods, titles) is READ from each member folder. Member folders are only read, never written.
Art: a collage of the 19 member covers (their own art, uncropped); no hero art from tpt/_art, so nothing to log in USAGE.md.
The Mega Pack overlaps tpt/099 (Volume 1: 031 036 040 045 048 053 057 061); the guide, the description and UPLOAD.md say so plainly.
"""
import glob
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import zipfile
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
ROOT = os.path.dirname(TPT)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

STORE, BRAND, YEAR = "Brian Lotze", "Hudson Beat", 2026
ACCENT = "#2A6F9E"          # winter icy blue (same as Volume 1)
ACCENT_LIGHT = "#8CCBEE"
TITLE = "Logic Pro Project Mega Pack"
SLUG = "holiday-logic-pro-project-mega-pack"
FOLDER = "Logic Pro Project Mega Pack - Hudson Beat"
GUIDE_NAME = "00 START HERE - Mega Pack Guide.pdf"
ZIP = os.path.join(HERE, f"{SLUG}.zip")
GUIDE = os.path.join(HERE, "bundle-guide.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")
VOL1 = glob.glob(os.path.join(TPT, "099-*"))[0]
DISCLOSURE = "Created with the help of digital and AI tools. Notation and answer keys are verified before release."
BANNED = ["Blind Brook", "BBHS", "blindbrook", "Google Classroom"]
GUIDE_PAGES = 5
SUFFIXES = [".pdf", "-intro-deck.pptx", "-intro-deck.pdf"]
VOL1_IDS = ["031", "036", "040", "045", "048", "053", "057", "061"]
EXCLUDED = [("095", "Silent Night Ambient (095-ambient-rework-logic): ticked in the queue but it has no `uploaded` marker, so it is not live"),
            ("099", "Volume 1, a bundle"), ("030", "DMP1 Units 1-6, a bundle")]

LISTING_TITLE = "Logic Pro Project Mega Pack | 19 Music Production Projects | High School"
# The theme lives in the tags and description, not the title (TpT Seasonal Titles notice). Every tag is true for at least one member (checked in --check).
TAGS = ["Winter", "Christmas-Chanukah-Kwanzaa", "New Year", "Project-based Learning", "Projects", "Activities"]
SUBJECTS = ["Music", "Computer Science - Technology", "Music Composition"]
GRADES = ["9th-grade", "10th-grade", "11th-grade", "12th-grade"]
SEASONAL = r"(?i)winter|holiday|christmas|hanukkah|chanukah|kwanzaa|halloween|thanksgiving|fall\b|autumn|seasonal|december|valentine|spooky|back to school|carol|snow|sleigh|nutcracker|new year"

# id, short name, folder name in the ZIP, what students make, what a teacher or student needs beyond Logic Pro on a Mac (each checked against the member's UPLOAD.md)
MEMBERS = [
    ("031", "Carol Flip", "Carol-Flip", "choose a public-domain carol, enter its melody from a piano-roll note chart and remix it in any genre",
     "Nothing else (no MIDI keyboard needed)"),
    ("036", "Lo-Fi Holiday Beat", "Lo-Fi-Holiday-Beat", "turn a public-domain carol into a lo-fi hip-hop beat with swing, tape wobble, a Bitcrusher and vinyl noise",
     "Nothing else (no MIDI keyboard needed)"),
    ("040", "Trap Nutcracker", "Trap-Nutcracker", "flip a public-domain Tchaikovsky theme into a trap beat with hi-hat rolls and an 808 sub bass",
     "Nothing else (no MIDI keyboard needed)"),
    ("045", "Winter Soundscape", "Winter-Soundscape", "design a 60-90 second snowstorm from scratch with Alchemy, Quick Sampler and automation, no melody needed",
     "A microphone and a MIDI keyboard are optional"),
    ("048", "Commercial Jingle", "Commercial-Jingle", "write, record and time a 30-second jingle for an invented product from a client brief, with a voice-over",
     "Headphones and a microphone for the voice-over (the Mac's built-in microphone works)"),
    ("053", "8-Bit Holiday", "8-Bit-Holiday", "arrange the public-domain carol “O Come, All Ye Faithful” as a chiptune with square and triangle waves and an arpeggiator",
     "Nothing else (no MIDI keyboard needed)"),
    ("057", "Sleigh Bell Groove", "Sleigh-Bell-Groove", "program a holiday percussion groove in Drum Machine Designer and the Step Sequencer, then compare straight and swing feel",
     "Nothing else (no MIDI keyboard needed)"),
    ("061", "Snow Day Film Score", "Snow-Day-Film-Score", "score a 20-second winter scene (filmed on a phone or taken from a printable storyboard) with hit points, tempo and mood",
     "A phone camera is optional: students who cannot film use a printable storyboard"),
    ("063", "Eight Nights, Eight Layers", "Eight-Nights-Eight-Layers", "build a 32-bar arrangement in eight 4-bar sections that adds one new track each section, from one layer to eight (the structure is inspired by the eight nights of Hanukkah; it is a music-technology project, not a religious activity)",
     "Nothing else (no MIDI keyboard needed)"),
    ("067", "New Year's Countdown", "New-Years-Countdown", "arrange a 40 to 48 bar build-up and drop with risers, a snare roll, a filter sweep and a 10-second countdown",
     "A MIDI keyboard and a microphone are optional"),
    ("070", "Auld Lang Syne Reharmonized", "Auld-Lang-Syne-Reharmonized", "enter the public-domain tune “Auld Lang Syne” from a note chart and put new chords under it in a pop, ballad or EDM style",
     "A MIDI keyboard is optional"),
    ("076", "Holiday Mashup", "Holiday-Mashup", "mash up two public-domain carols (“Jingle Bells” and “Deck the Halls”) by matching their tempo and key with Smart Tempo, Flex Time and Flex Pitch (if your version has them)",
     "A MIDI keyboard is optional"),
    ("080", "Holiday Radio Ident", "Holiday-Radio-Ident", "make a 20-second radio station ident with a recorded voice, an original music bed and sound effects, using EQ, compression and ducking",
     "Records a voice: a microphone and a pop filter are recommended (the voice can be a classmate's read)"),
    ("083", "Vocal Chop Hook", "Vocal-Chop-Hook", "record one hummed phrase of their own voice and chop it into a hook in Quick Sampler (if their version has it)",
     "Records a hum: a microphone is recommended (a classmate can hum with permission); needs Quick Sampler"),
    ("087", "Bell Ostinato Lab", "Bell-Ostinato-Lab", "build a 16-bar piece from the four-note motif of Leontovych’s “Shchedryk” (1916) with layering, call and response, dynamics and automation",
     "No microphone needed; a MIDI keyboard is optional"),
    ("090", "Found Sound Foley Beat", "Found-Sound-Foley-Beat", "record 6 to 8 found sounds (wrapping paper, tape, boxes, a small bell) and build a beat from them",
     "A microphone (students record their own sounds)"),
    ("092", "House Remix Sidechain", "House-Remix-Sidechain", "remix the public-domain tune “Deck the Halls” as a 128 BPM four-on-the-floor house track with sidechain compression",
     "Nothing else"),
    ("098", "Write a Holiday Song", "Write-a-Holiday-Song", "write an original 32-bar AABA song with a form map, chords and a melody",
     "Nothing else"),
    ("101", "Kwanzaa Celebration Groove", "Kwanzaa-Celebration-Groove", "build a layered hand-drum polyrhythm groove from five loops of 16, 12, 8, 16 and 16 steps (the optional theme is Kwanzaa, taught as a cultural, secular celebration)",
     "Nothing else (students may record their own sounds, or use the sounds in Logic Pro)"),
]
N = len(MEMBERS)
PREVIEW_MEMBER_PAGES = [("031", 1), ("101", 1)]      # (member id, 0-based page of its own watermarked PREVIEW pdf)
SHOTS3 = [("040", 1), ("063", 1), ("076", 1), ("083", 1), ("090", 1), ("098", 1)]
NEED_PHRASES = ["/25", "Requires Logic Pro on a Mac"]
# members whose own listing text mentions a microphone, phone or voice recording (checked: no other member may)
MIC_IDS = {"045", "048", "061", "067", "080", "083", "087", "090", "101"}


def member_dir(mid):
    return glob.glob(os.path.join(TPT, f"{mid}-*"))[0]


def load_members():
    from pypdf import PdfReader
    out = []
    for i, (mid, name, folder, makes, needs) in enumerate(MEMBERS, 1):
        d = member_dir(mid)
        tj = json.load(open(os.path.join(d, "tpt.json")))
        up = open(os.path.join(d, "UPLOAD.md")).read()
        stem = tj["files"]["product"][:-4]
        title = re.search(r"## 1\. Title\s+```\n(.*?)\n```", up, re.S).group(1).strip()
        pdf = os.path.join(d, stem + ".pdf")
        deck = os.path.join(d, stem + "-intro-deck.pdf")
        pm = re.search(r"takes (\d+) class periods", up)
        out.append(dict(i=i, id=mid, name=name, makes=makes, needs=needs, periods=int(pm.group(1)) if pm else 0, dir=d, tj=tj, up=up, title=title, stem=stem,
                        pdf=pdf, price=float(tj["price"]), pages=int(tj["pages"]),
                        pp=len(PdfReader(pdf).pages), slides=len(PdfReader(deck).pages),
                        grades="9–12", folder=f"{i:02d}-{folder}",
                        prev=os.path.join(d, tj["files"]["preview"]), cover=os.path.join(d, "cover.png"),
                        shipzip=os.path.join(d, tj["files"]["product"]),
                        has_release=os.path.exists(os.path.join(d, "release")),
                        has_uploaded=os.path.exists(os.path.join(d, "uploaded"))))
    return out


M = load_members()
SUM = round(sum(m["price"] for m in M), 2)
# 30-35% under the sum, ending .00 or .50, as close to 35% as the cap allows: the lowest such price
PRICE = math.ceil(SUM * 0.65 * 2 - 1e-9) / 2
SAVE = round(SUM - PRICE, 2)
PCT = 100 * (1 - PRICE / SUM)
RIBBON = int(PCT)                                          # chip: real saving rounded DOWN
PP = sum(m["pp"] for m in M)
SLIDES = sum(m["slides"] for m in M)
MEMBER_PAGES = PP + SLIDES
TOTAL_PAGES = MEMBER_PAGES + GUIDE_PAGES
PERIODS = sum(m["periods"] for m in M)
V1 = [m for m in M if m["id"] in VOL1_IDS]
NEW = [m for m in M if m["id"] not in VOL1_IDS]
V1_SUM = round(sum(m["price"] for m in V1), 2)
EXPECT = dict(sum=156.0, price=101.5, save=54.5, ribbon=34, n=19, periods=63)


def money(x):
    return f"${x:.2f}"


def sources():
    out = []
    for m in M:
        for s in SUFFIXES:
            out.append((f"{m['folder']}/{m['stem']}{s}", os.path.join(m["dir"], f"{m['stem']}{s}")))
    return out


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


# ---------------------------------------------------------------- css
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
.top { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.2pt solid #000; padding-bottom: 6pt; }
.top .t { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .01em; line-height: 1; font-size: 25pt; }
.top .t small { display: block; font-family: 'Oswald'; font-weight: 300; text-transform: none; font-size: 12pt; letter-spacing: 0; margin-top: 4pt; }
.tag { text-align: right; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.main { flex: 1; display: flex; flex-direction: column; min-height: 0; padding-bottom: 12px; }
.main > * { flex-shrink: 0; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13.5pt; margin: 10pt 0 4pt; letter-spacing: .02em; }
.doc p, .doc li { font-size: 10.6pt; line-height: 1.32; margin: 0 0 4pt; }
.doc ul, .doc ol { margin: 0 0 4pt; padding-left: 15pt; }
table.t { border-collapse: collapse; width: 100%; font-size: 10.6pt; margin: 2pt 0 4pt; }
table.t td, table.t th { border: 1pt solid #000; padding: 9.5pt 6pt; text-align: left; vertical-align: middle; }
table.t th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; letter-spacing: .04em; }
table.t td.n, table.t th.n { text-align: center; }
table.t.compact td { padding: 6.5pt 6pt; }
table.t.tight td, table.t.tight th { padding: 2.4pt 6pt; font-size: 10pt; }
.terms .main p, .terms .main li { font-size: 12.2pt; line-height: 1.42; margin-bottom: 6pt; }
.terms .main h2 { margin-top: 15pt; }
.small { font-size: 9pt !important; color: #333; }
.box { border: 1.4pt solid #000; border-radius: 8pt; padding: 8pt 12pt; }
.hero3 { display: flex; gap: 12pt; margin: 10pt 0 4pt; }
.hero3 > div { flex: 1; border: 1.8pt solid #000; border-radius: 8pt; text-align: center; padding: 8pt 4pt 9pt; }
.hero3 b { display: block; font-family: 'Oswald'; font-weight: 700; font-size: 38pt; line-height: 1; color: ACCENT; }
.hero3 span { font-family: 'Oswald'; font-weight: 500; font-size: 10pt; letter-spacing: .12em; text-transform: uppercase; }
""".replace("ACCENT", ACCENT)

COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"


def foot(n):
    return f'<div class="foot"><span>{COPY}</span><span>Page {n}</span></div>'


def page(sub, tag, tagsub, inner, n, watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    top = (f'<div class="top"><div class="t">{escape(TITLE)}<small>{sub}</small></div>'
           f'<div class="tag"><div class="lv">{tag}</div><div class="ln">{tagsub}</div></div></div>')
    return f'<section class="page doc">{wm}{top}<div class="main">{inner}</div>{foot(n)}</section>'


def html_doc(pages, title):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}</style></head><body>{"".join(pages)}</body></html>')






CSS += """
table.t.rows19 { table-layout: fixed; }
table.t.rows19 td, table.t.rows19 th { padding: 2pt 5pt; font-size: 9.4pt; line-height: 1.15; }
table.t.rows19 th { font-size: 8.8pt; }
table.t.rows19 td.fo { font-size: 8pt; white-space: nowrap; overflow: hidden; }
table.t.rows19 td .tt { font-size: 7.6pt; color: #222; margin-top: 1pt; line-height: 1.15; }
table.t.need td { padding: 2.6pt 6pt; font-size: 9.6pt; line-height: 1.18; }
.mk li { font-size: 10.5pt; line-height: 1.28; margin-bottom: 5.4pt; }
.vol1 { background: #EAF3FA; }
"""

HEAD = ('<tr><th class="n" style="width:22pt">#</th><th>Project and its listing title</th><th style="width:84pt">Pages</th>'
        '<th class="n" style="width:42pt">Class periods</th><th style="width:134pt">Folder in the ZIP</th></tr>')


def rows_html(ms):
    return "".join(f'<tr class="mrow{" vol1" if m["id"] in VOL1_IDS else ""}"><td class="n"><b>{m["i"]}</b></td>'
                   f'<td><b>{escape(m["name"])}</b><div class="tt">{escape(m["title"])}</div></td>'
                   f'<td>{m["pp"]} pp + {m["slides"]} slides</td><td class="n">{m["periods"]}</td>'
                   f'<td class="fo">{escape(m["folder"])}</td></tr>' for m in ms)


def v1_names():
    return ", ".join(f'{m["name"]}' for m in V1)


def start_page(n, watermark=False):
    inner = (f'<p style="margin-top:8pt">Welcome! This ZIP holds <b>every Hudson Beat holiday project for Logic Pro that is on sale today: {N} projects</b>. '
             f'Remix a public-domain carol, make a lo-fi, trap, chiptune or house beat, design a snowstorm, write a jingle or a song, record found sounds or a hummed hook, '
             f'build a countdown, layer eight tracks or eight drum loops, and score a snow day. '
             f'Each project is planned for 3 or 4 class periods and comes with a teacher PDF (teacher notes, student pages, a /25 rubric and a worked example) '
             f'and a teacher-presented intro deck with speaker notes on every slide.</p>'
             f'<div class="hero3"><div><b>{N}</b><span>Projects</span></div><div><b>{PERIODS}</b><span>Class periods</span></div>'
             f'<div><b>{N}</b><span>Intro decks</span></div><div><b>{RIBBON}%</b><span>Saved</span></div></div>'
             f'<h2>How to use this pack</h2><ol>'
             f'<li>Unzip the download. Each project has its own numbered folder (01 to {N:02d}) holding its PDF, its intro deck (.pptx) and a PDF copy of the deck.</li>'
             f'<li>The next page lists every project with its page count, class periods and folder name. Pick any project that fits your class and the weeks you teach; page 4 says what each one needs.</li>'
             f'<li>Open the project PDF. Read its how-to-use, setup and pacing pages, then the teacher notes. Present the intro deck on Day 1, print the student pages, and use the /25 rubric to grade.</li></ol>'
             f'<h2>What you saved</h2>'
             f'<div class="box"><p style="margin:0">The {N} projects sold separately add up to <b>{money(SUM)}</b>. This pack is <b>{money(PRICE)}</b>: '
             f'you save <b>{money(SAVE)}</b> ({PCT:.1f}%). Each project is also sold separately in the {BRAND} store.</p></div>'
             f'<h2>Already own Volume 1?</h2>'
             f'<div class="box" style="background:#EAF3FA"><p style="margin:0">This Mega Pack <b>includes everything in Logic Pro Project Pack Volume 1</b>: folders 01 to 08 here '
             f'({escape(v1_names())}) are the same files, unchanged. If you bought Volume 1, you already have those 8 and the new part of this pack is the {len(NEW)} projects in folders 09 to {N:02d}. '
             f'Everyone else gets all {N} in one download.</p></div>'
             f'<h2>Good to know</h2><ul>'
             f'<li>Requires Logic Pro on a Mac. The steps are written for Logic Pro; the music ideas carry over to GarageBand and other music software. Where a control may differ between versions, the pages say &#8220;if your version has it&#8221;.</li>'
             f'<li>Recording: Commercial Jingle and Found Sound Foley Beat need a microphone; Radio Ident and Vocal Chop Hook record a voice and recommend one; the other projects need none (page 4).</li>'
             f'<li>Grades 9&#8211;12. No audio, recordings or Logic sessions are included; students make every sound. The decks use the free Oswald and Source Sans 3 fonts; the PDF copies show the intended look.</li></ul>')
    return page("Start here", "GUIDE", "Teacher", inner, n, watermark)


def table_page(n, watermark=False):
    tot = (f'<tr><td></td><td><b>Total</b></td><td><b>{PP} pp + {SLIDES} slides</b></td><td class="n"><b>{PERIODS}</b></td><td class="fo">{N} folders</td></tr>')
    inner = (f'<table class="t rows19" style="margin-top:6pt">{HEAD}{rows_html(M)}{tot}</table>'
             f'<p class="small" style="margin-top:4pt;line-height:1.2;font-size:8.4pt !important">Shaded rows 1 to 8 are the projects in Logic Pro Project Pack Volume 1. Pages are each PDF&#8217;s pages and each intro deck&#8217;s slides; the ZIP also holds this {GUIDE_PAGES}-page guide, so it has {TOTAL_PAGES} pages and slides in all. '
             f'Pack price {money(PRICE)} instead of {money(SUM)}: you save {money(SAVE)} ({PCT:.1f}%).</p>')
    return page(f"All {N} projects", "GUIDE", "Project list", inner, n, watermark)


def needs_rows():
    return "".join(f'<tr><td class="n"><b>{m["i"]}</b></td><td><b>{escape(m["name"])}</b></td><td>{escape(m["needs"])}</td></tr>' for m in M)


def makes_page(n, watermark=False):
    lis = "".join(f'<li><b>{m["i"]}. {escape(m["name"])}:</b> students {escape(m["makes"])}.</li>' for m in M)
    inner = (f'<h2 style="margin-top:8pt">What students make</h2><ul class="mk" style="list-style:none;padding-left:0">{lis}</ul>')
    return page("What students make", "GUIDE", "Teacher", inner, n, watermark)


def needs_page(n, watermark=False):
    inner = (f'<h2 style="margin-top:8pt">What you need besides Logic Pro on a Mac</h2>'
             f'<table class="t need"><tr><th class="n" style="width:22pt">#</th><th style="width:160pt">Project</th><th>Needs</th></tr>{needs_rows()}</table>'
             f'<p class="small" style="margin-top:4pt">No project requires a MIDI keyboard. Where a microphone or phone is optional, recommended or required, the table says so.</p>'
             f'<h2>About the holiday and winter content</h2><ul>'
             f'<li>Carol Flip, Lo-Fi Holiday Beat, Trap Nutcracker, 8-Bit Holiday, Holiday Mashup and House Remix Sidechain use public-domain tunes (carols, winter songs and two Tchaikovsky themes from The Nutcracker). They are given as note charts or named only, with no audio and no lyrics. Some are Christmas carols and some are winter tunes: each project tells you to offer the ones that suit your school.</li>'
             f'<li>Eight Nights, Eight Layers has a structure inspired by the eight nights of Hanukkah; it is a music-technology project, not a religious activity. Kwanzaa Celebration Groove has an optional Kwanzaa theme taught as a cultural, secular celebration, with sourced facts on a teacher page. '
             f'New Year&#8217;s Countdown and Auld Lang Syne Reharmonized are late-December projects that suit any class.</li>'
             f'<li>Winter Soundscape, Commercial Jingle, Sleigh Bell Groove, Snow Day Film Score, Radio Ident, Vocal Chop Hook, Bell Ostinato Lab, Found Sound Foley Beat and Write a Holiday Song use no carol, so they work in any school.</li></ul>')
    return page("What you need", "GUIDE", "Teacher", inner, n, watermark)


def guide_pages(watermark=False):
    return [start_page(1, watermark), table_page(2, watermark), makes_page(3, watermark), needs_page(4, watermark), terms_page(5)]


def terms_page(n):
    return (f'<section class="page doc terms"><div class="top"><div class="t">Terms of Use<small>Thank you for your purchase!</small></div></div>'
            f'<div class="main"><p style="margin-top:8pt">© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use all {N} projects '
            f'(the PDFs and the intro decks) with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Present the intro decks to your own classes.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Leave the pages for a substitute teacher who teaches your own students.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. '
            f'Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public website, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>Original work by {STORE}, {BRAND}. Each project&#8217;s own terms and credits page applies to its PDF.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li>'
            f'<li>Logic Pro and Apple Loops are products of Apple Inc., named only to describe compatibility; this resource is not affiliated with Apple.</li></ul>'
            f'<h2>Please rate</h2><p>Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this pack. '
            f'Follow the {BRAND} store for new music resources every week.</p>'
            f'<p class="small">{DISCLOSURE}</p><div style="flex:1"></div></div>{foot(n)}</section>')


# ---------------------------------------------------------------- square images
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
.tile { position: absolute; border: 2px solid #000; background: #fff; overflow: hidden; }
.tile img { display: block; width: 100%; height: 100%; }
.cnt { position: absolute; border: 3px solid #000; background: ACCENT; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; }
.row { position: absolute; display: flex; align-items: center; gap: 10px; height: 44px; width: 465px; border-bottom: 2px solid #000; }
.row .n { flex: 0 0 38px; height: 34px; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 22px; text-align: center; line-height: 34px; border-radius: 4px; }
.row .t { flex: 1; font-family: 'Source Sans 3'; font-weight: 700; font-size: 20px; white-space: nowrap; overflow: hidden; }
.row .g { flex: 0 0 100px; text-align: right; font-family: 'Oswald'; font-weight: 500; font-size: 17px; white-space: nowrap; }
""".replace("ACCENT_LIGHT", ACCENT_LIGHT).replace("ACCENT", ACCENT)
FONT_PRIME = ('<div style="position:absolute;left:-9999px;font-family:\'Source Sans 3\'">'
              '<span style="font-weight:400">a</span><span style="font-weight:600">a</span><i style="font-weight:400">a</i></div>')



FONT_PRIME = ('<div style="position:absolute;left:-9999px;font-family:\'Source Sans 3\'">'
              '<span style="font-weight:400">a</span><span style="font-weight:600">a</span><i style="font-weight:400">a</i></div>')


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{FONT_PRIME}{body}</body></html>')


def hd(txt, size, top):
    return f'<div class="hd" style="font-size:{size}px;top:{top}px">{txt}</div>'


def sub(txt, size, top):
    return f'<div class="sub" style="font-size:{size}px;top:{top}px">{txt}</div>'


def shot(src, left, top, width, extra=""):
    return f'<div class="shot" style="left:{left}px;top:{top}px;width:{width}px;height:{width * 11 / 8.5:.0f}px{extra}"><img src="{src}"></div>'





CV_Y0, CV_BH = 74, 320
CV_BY = CV_Y0 + 3 * 128 + 2 * 8 + 14 + 46 + 14      # top of the accent block


def cover_square():
    tw, gap, y0 = 128, 8, CV_Y0
    tiles = ""
    layout = [7, 6, 6]
    k = 0
    for r, cols in enumerate(layout):
        roww = cols * tw + (cols - 1) * gap
        x0 = (1000 - roww) // 2
        for c in range(cols):
            m = M[k]
            k += 1
            tiles += (f'<div class="tile" style="left:{x0 + c * (tw + gap)}px;top:{y0 + r * (tw + gap)}px;width:{tw}px;height:{tw}px">'
                      f'<img src="{os.path.relpath(m["cover"], BUILD)}"></div>')
    assert k == N
    cy = y0 + 3 * tw + 2 * gap + 14
    assert cy + 46 + 14 == CV_BY
    cnt = (f'<div class="cnt" style="left:70px;top:{cy}px;width:270px;height:46px;line-height:42px;font-size:30px;letter-spacing:.05em">{N} PROJECTS</div>'
           f'<div class="cnt" style="left:360px;top:{cy}px;width:280px;height:46px;line-height:42px;font-size:30px;letter-spacing:.08em;background:#000">BUNDLE</div>'
           f'<div class="cnt" style="left:660px;top:{cy}px;width:270px;height:46px;line-height:42px;font-size:30px;letter-spacing:.05em">SAVE {RIBBON}%</div>')
    by = cy + 46 + 14
    bh = CV_BH
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>{tiles}{cnt}'
        f'<div class="cv-block" style="position:absolute;left:0;right:0;top:{by}px;height:{bh}px;background:{ACCENT};text-align:center;color:#fff">'
        f'<div class="hd" style="position:static;font-size:92px;line-height:1.05;padding-top:26px;letter-spacing:.01em">Logic Pro Project</div>'
        f'<div class="hd" style="position:static;font-size:132px;line-height:1.05;margin-top:2px;letter-spacing:.05em">Mega Pack</div>'
        f'<div class="hd" style="position:static;font-size:33px;line-height:1.1;margin-top:14px;letter-spacing:.04em">Winter holiday music projects &#183; High school</div></div>'
        f'<div class="cv-series" style="position:absolute;left:0;right:0;top:{by + bh}px;height:48px;background:#fff;border-top:3px solid #000;text-align:center;'
        f'font-family:Oswald;font-weight:700;font-size:27px;letter-spacing:.14em;line-height:44px;white-space:nowrap">HUDSON BEAT &#183; LOGIC PRO PROJECT SERIES</div>'
        f'<div class="band">Grades 9&#8211;12 <em>&#183;</em> {N} projects <em>&#183;</em> {PERIODS} class periods <em>&#183;</em> {money(SAVE)} off</div></div>')


def preview_1():
    rows = ""
    half = (N + 1) // 2
    for k, m in enumerate(M):
        col, r = k // half, k % half
        x, y = 30 + col * 475, 196 + r * 54
        rows += (f'<div class="row" style="left:{x}px;top:{y}px;height:52px;width:465px"><div class="n" style="height:38px;line-height:38px;flex-basis:40px;font-size:22px">{m["i"]}</div>'
                 f'<div class="t" style="font-family:Oswald;font-size:19px;text-transform:uppercase;letter-spacing:0">{escape(m["name"])}</div>'
                 f'<div class="g" style="flex-basis:148px;font-size:15px;line-height:1.2;font-weight:500">{m["pp"]} pp + {m["slides"]} slides<br>{m["periods"]} class periods</div></div>')
    box = (f'<div class="cnt" style="left:30px;top:752px;width:940px;height:130px;background:#000;line-height:1.15;font-size:52px;letter-spacing:.06em;padding-top:14px">'
           f'{N} PROJECTS, ONE DOWNLOAD<div style="font-weight:500;font-size:27px;letter-spacing:.03em;margin-top:8px">Includes all of Volume 1. Each project is also sold separately.</div></div>')
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>{hd(f"{N} Logic Pro projects, one ZIP", 62, 80)}'
        f'{sub("Every project: a teacher PDF plus a teacher-presented intro deck", 27, 148)}{rows}{box}'
        f'<div class="band">{N} projects <em>&#183;</em> save {money(SAVE)} <em>&#183;</em> {PERIODS} class periods</div></div>')


def preview_2(a, b):
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>{hd(f"A guide and {N} folders", 70, 78)}'
        f'{sub("How to use it, every project, every page count", 27, 160)}'
        f'{shot(a, 36, 204, 450)}{shot(b, 514, 204, 450)}'
        f'<div class="lbl" style="left:36px;top:806px;width:450px;font-size:24px">Start here</div>'
        f'<div class="lbl" style="left:514px;top:806px;width:450px;font-size:24px">All {N} projects</div>'
        f'<div class="band">Numbered folders <em>&#183;</em> {N} PDFs + {N} decks <em>&#183;</em> teacher guide</div></div>')


def preview_3(items):
    cells = ""
    pw = 232
    for i, (src, lab) in enumerate(items):
        x = 104 + (i % 3) * (pw + 48)
        y = 196 + (i // 3) * 372
        cells += shot(src, x, y, pw) + f'<div class="lbl" style="left:{x - 8}px;top:{y + 300 + 12}px;width:{pw + 16}px;font-size:17px;line-height:1.1">{escape(lab)}</div>'
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>{hd("Real pages from the projects", 70, 78)}'
        f'{sub(f"A real page from 6 of the {N} projects", 27, 154)}{cells}'
        f'<div class="band">Student pages <em>&#183;</em> rubrics <em>&#183;</em> intro decks <em>&#183;</em> teacher notes</div></div>')


def numbered_list():
    return "\n".join(f"{m['i']}. {m['title']} (grades {m['grades']}, {m['pp']}-page PDF + {m['slides']}-slide intro deck, {m['periods']} class periods): students {m['makes']}" for m in M)


def description():
    return f"""Looking for Logic Pro projects for high school music technology that are ready to teach in the weeks around winter break, without buying them one at a time? This Mega Pack gives you every Hudson Beat holiday Logic Pro project on sale today, {N} in all, in one download: remix a public-domain carol, make a lo-fi, trap, chiptune or house beat, design a snowstorm, write a jingle or a song, record found sounds or a hummed hook, build a countdown, layer eight tracks or eight drum loops, and score a snow day. Each project is planned for 3 or 4 class periods ({PERIODS} in all), with a teacher PDF (teacher notes, student pages, a /25 rubric, a worked example) and a teacher-presented intro deck with speaker notes on every slide. The steps are written for Logic Pro; the music ideas carry over to GarageBand and other music software.

IF YOU ALREADY OWN VOLUME 1
This Mega Pack includes everything in Logic Pro Project Pack Volume 1: folders 01 to 08 here are the same {len(V1)} projects and the same files ({v1_names()}). If you bought Volume 1, you already have those {len(V1)}; the {len(NEW)} projects in folders 09 to {N:02d} are the new part of this pack. If you do not own Volume 1, this pack covers all {N}.

THE {N} PROJECTS IN THE ZIP (listing titles, grades, page counts and class periods)
{numbered_list()}

WHAT'S INCLUDED (one ZIP, {N} numbered folders)
• {N} teacher PDFs, {PP} pages in all
• {N} intro decks, {SLIDES} slides in all, each as a .pptx plus a PDF copy
• A {GUIDE_PAGES}-page start-here guide: how to use the pack, a table of all {N} projects with page counts, class periods and folder names, what students make in each project, what each project needs, and terms of use
• Total: {TOTAL_PAGES} pages and slides ({PP} + {SLIDES} + {GUIDE_PAGES})

YOUR SAVING
• The {N} projects sold separately add up to {money(SUM)}. This pack is {money(PRICE)}: you save {money(SAVE)}, which is {PCT:.1f}% off.
• Each project is also sold separately in the Hudson Beat store. If you already own some projects, they are the same files: use the folders you need.

ABOUT THE HOLIDAY AND WINTER CONTENT
• Six projects (Carol Flip, Lo-Fi Holiday Beat, Trap Nutcracker, 8-Bit Holiday, Holiday Mashup, House Remix Sidechain) use public-domain tunes, with no audio and no lyrics: Jingle Bells, Deck the Halls and Silent Night; Good King Wenceslas, God Rest Ye Merry, Gentlemen and O Tannenbaum; two Tchaikovsky themes from The Nutcracker; and O Come, All Ye Faithful. Some are Christmas carols and some are winter tunes: each project tells you to offer the ones that suit your school.
• Eight Nights, Eight Layers has a structure inspired by the eight nights of Hanukkah; it is a music-technology project, not a religious activity. Kwanzaa Celebration Groove has an optional Kwanzaa theme, taught as a cultural, secular celebration with sourced facts on a teacher page. New Year's Countdown and Auld Lang Syne Reharmonized are late-December projects that suit any class.
• Winter Soundscape, Commercial Jingle, Sleigh Bell Groove, Snow Day Film Score, Holiday Radio Ident, Vocal Chop Hook, Bell Ostinato Lab, Found Sound Foley Beat and Write a Holiday Song use no carol, so they work in any school.

GOOD TO KNOW
• Requires Logic Pro on a Mac. No project requires a MIDI keyboard (some list one as optional), and nobody has to read music beyond a note chart. Where a control may differ between Logic Pro versions (Session Players, the Step Sequencer's swing, Quick Sampler and others), the pages say "if your version has it".
• Microphone and phone: Commercial Jingle needs headphones and a microphone for its voice-over (the Mac's built-in microphone works), and Found Sound Foley Beat needs a microphone to record found sounds. Holiday Radio Ident (a voice) and Vocal Chop Hook (a hum) recommend a microphone, and a classmate can read or hum. Winter Soundscape and New Year's Countdown treat a microphone as optional, and Kwanzaa Celebration Groove students may record their own sounds or use the sounds in Logic Pro. Snow Day Film Score can use a phone camera, but students who cannot film use a printable storyboard. The other projects need no microphone, phone or MIDI keyboard.
• Grades 9-12; music technology or music production classes. No audio, student work or Logic sessions are included.
• The decks use the free Oswald and Source Sans 3 fonts; the PDF copies show the intended look.
• Every student page prints well in black and white.

Logic Pro is a product of Apple Inc., named only to describe compatibility. This resource is not affiliated with Apple.

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this pack.
Follow the Hudson Beat store for new music resources every week.

{DISCLOSURE}"""


def page_list():
    return ("\n".join(f"- {m['name']}: {m['pages']} ({m['pp']} PDF + {m['slides']} slides)" for m in M)
            + f"\n- Start-here guide: {GUIDE_PAGES}\n- Total: {MEMBER_PAGES} + {GUIDE_PAGES} = {TOTAL_PAGES}")


def upload_md():
    ids = ", ".join(m["id"] for m in M)
    new_ids = ", ".join(m["id"] for m in NEW)
    return f"""# UPLOAD: {TITLE} (TpT 102)

Fields follow the order of TpT's "Add a resource" form. This is a **ZIP bundle** sold as an ordinary Digital Download (template: tpt/099-holiday-logic-pro-project-pack-vol1, tpt/096-dmp2-projects-bundle). The {N} member listings (tpt/{ids.replace(", ", ", tpt/")}) are not touched, re-uploaded or changed. A native TpT Bundle is a later upgrade (TPT-FACTORY.md "Bundles"). No hero art: the collage of the {N} member covers is the art (nothing logged in tpt/_art/USAGE.md).

## FILE SIZE: under every TpT limit found (owner/engineer: confirm on the live form)

- **The ZIP is __ZIPMB__ MB** ({3 * N + 1} files). Best-supported TpT limit: **4 GB** per product file. Two current TpT Help Center pages say so: "Content Guidelines" (article 360042626931: digital resources must be downloadable from TpT unless the file exceeds the 4GB file limit) and "What if my product file is larger than the maximum file size limit?" (article 360044221611: "If your file exceeds the 4GB file size limit, you can host the files on a third party site"). QA read both on 1 Dec 2026 through a text proxy, because the help site returns HTTP 403 to direct fetches. The ZIP is about 1% of 4 GB.
- The older "Product Upload Checklist" (teacherspayteachers.com/manuals/checklist.pdf, read 1 Dec 2026) says product file max **200 Mb** and preview file max **5 Mb**, ZIP accepted. It is dated, and the newer help pages supersede it for the product file; the 5 Mb preview limit has no newer source. Third-party blogs mention 200 MB for Basic and 1 GB for Premium sellers (older tiers). Nobody has tried a live upload: the engineer should still watch the first upload of this ZIP. Even under the oldest figure (200 MB) it fits.
- At __ZIPMB__ MB the ZIP is about __PCTLIM__% of the older 200 MB limit, so it should upload under every figure we found. The preview PDF is __PREVMB__ MB (limit 5 Mb in the checklist).
- Nothing was dropped to save space: every member PDF, deck PPTX and deck PDF that the kits' own ZIPs ship is in this ZIP (the {N} decks as .pptx are __PPTXMB__ MB of the total; they could only be omitted if the members' listings did not promise them, and they do).

## Which {N} members

The members are every kit ticked [x] in tpt/QUEUE.md "Holiday Logic kits" whose folder has an `uploaded` marker: **{ids}** ({N} kits; the queue condition was 16 or more). All have `uploaded` and `release`.
- Excluded: {EXCLUDED[0][1]}; {EXCLUDED[1][0]} {EXCLUDED[1][1]}; {EXCLUDED[2][0]} {EXCLUDED[2][1]}. Not-yet-built queue items (97 to 104 in the queue list) are not in it.
- **Overlap with tpt/099 Volume 1 (8 of the {N}):** the Mega Pack includes everything in Volume 1 (tpt/{", tpt/".join(VOL1_IDS)}, ZIP folders 01 to 08, byte-identical to Volume 1's files; `gen.py --check` compares them by SHA-256). Buyers of Volume 1 already own those 8; the {len(NEW)} new ones are {new_ids} (folders 09 to {N:02d}). The guide (page 1), the description and the preview say so plainly. Consider telling Volume 1 buyers in the store (the owner's call).
- {len(NEW)} new here: Eight Nights Eight Layers (Hanukkah-inspired structure, secular), New Year's Countdown, Auld Lang Syne Reharmonized, Holiday Mashup, Holiday Radio Ident, Vocal Chop Hook, Bell Ostinato Lab, Found Sound Foley Beat, House Remix Sidechain, Write a Holiday Song, Kwanzaa Celebration Groove.

**Files to attach**
- Resource (digital download): `{SLUG}.zip` (__ZIPMB__ MB, {3 * N + 1} files, folder "{FOLDER}"): `{GUIDE_NAME}` ({GUIDE_PAGES} pages, built here) plus one numbered folder per project (01 to {N:02d}) holding that kit's PDF, intro deck (.pptx) and deck PDF, the same three files each kit's own ZIP ships, copied unchanged from tpt/{ids.replace(", ", ", tpt/")} (`gen.py --check` proves each byte-identical by SHA-256). Previews, gen.py, QA.md and work files are not included.
- Thumbnails, in order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 x 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages (guide start page, project list, two real member pages: Carol Flip and Kwanzaa Celebration Groove).

## 1. Title

```
{LISTING_TITLE}
```
({len(LISTING_TITLE)} characters; the limit is 80.) "Logic Pro" is in the first 30 characters. No season or holiday word in the title (TpT's Seasonal Titles notice; see TPT-FACTORY.md "Bundles"); the winter and holiday theme is in the tags, the description and the cover.

## 2. Description

```
{description()}
```

## 3. Grades

9th, 10th, 11th, 12th (the same four boxes as the {N} members).

## 4. Subjects, tags, formats

Subjects: {", ".join(SUBJECTS)}. Tags: {", ".join(TAGS)} (exact entries of tpt/TAG-OPTIONS.json, none a heading). Each is true: Winter is on {sum('Winter' in m['tj']['tags'] for m in M)} of the {N} members, Christmas-Chanukah-Kwanzaa on {sum('Christmas-Chanukah-Kwanzaa' in m['tj']['tags'] for m in M)} (Lo-Fi Holiday Beat, Trap Nutcracker, 8-Bit Holiday, Eight Nights Eight Layers, Holiday Mashup, Kwanzaa Celebration Groove), New Year on {sum('New Year' in m['tj']['tags'] for m in M)} (New Year's Countdown, Auld Lang Syne Reharmonized). Formats PDF (ZIP; the decks are .pptx).

## 5. Price (arithmetic)

Sum of the {N} member prices (read from each member's tpt.json): **{money(SUM)}** ({" + ".join(f"{m['price']:.0f}" for m in M)}; Volume 1's 8 are {money(V1_SUM)} of it). 30% under is {SUM * 0.70:.2f} and 35% under is {SUM * 0.65:.2f}; the .00/.50 price closest to 35% without going past it is **{money(PRICE)}** ({PCT:.2f}% off; $101.00 would be {100 * (1 - 101 / SUM):.2f}%, over the cap). Saving {money(SAVE)} = {PCT:.1f}% (the cover chip says SAVE {RIBBON}%, the real saving rounded down). Multiple-license price {money(PRICE)}.

## 6. Free preview and pages

Paid. Preview PDF 4 pages. "Number of pages or slides": {TOTAL_PAGES}.
Page list (totals the guide PDF and the ZIP exactly):
{page_list()}

## 7. Requirements (checked against each member's UPLOAD.md)

All {N} need Logic Pro on a Mac; none requires a MIDI keyboard (045, 067, 070, 076 and 087 list one as optional). Microphone and phone, per member:
- Required: 048 Commercial Jingle (headphones and a microphone for the voice-over; the Mac's built-in microphone works) and 090 Found Sound Foley Beat (a microphone to record found sounds).
- Recommended: 080 Holiday Radio Ident (microphone and pop filter; the voice can be a classmate's read) and 083 Vocal Chop Hook (microphone; a classmate can hum; needs Quick Sampler).
- Optional: 045 Winter Soundscape and 067 New Year's Countdown (microphone), 061 Snow Day Film Score (phone camera; students who cannot film use a printable storyboard), 101 Kwanzaa Celebration Groove (students may record their own sounds or use the sounds in Logic Pro).
- 087 Bell Ostinato Lab says no microphone is needed; the other members mention none.
Where a control differs by Logic Pro version, the members say "if your version has it" (048 also says what to do without Session Players). The guide (pages 1 and 4) and the description say all of this.

## 8. Sources and credits

No new facts or tunes: each kit's own terms page, tune sources and QA.md apply (the Kwanzaa facts are sourced in 101's own SOURCES.md and teacher page). Fonts: Oswald and Source Sans 3 (OFL 1.1). Cover art: the members' own covers, uncropped.

## 9. Notes for the Manager

- Every member has both `uploaded` and `release`; 095 Silent Night Ambient has no `uploaded`, so it is out (add it when it is live and the price can be recomputed).
- A native TpT Bundle is the later upgrade; the sum and price in this file will need recomputing if a member price changes.
- Release: no `release` file was written; the Manager releases after QA. QA.md not written (not requested).
"""


def tpt_json():
    return {
        "price": f"{PRICE:.2f}", "license_price": f"{PRICE:.2f}", "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS, "formats": ["PDF"], "pages": TOTAL_PAGES,
        "zip_contents": [GUIDE_NAME] + [p for p, _ in sources()],
        "files": {"product": os.path.basename(ZIP), "preview": os.path.basename(PREVIEW_PDF), "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


# ---------------------------------------------------------------- build
# ---------------------------------------------------------------- build
def node_env():
    env = dict(os.environ)
    if not env.get("NODE_PATH"):
        env["NODE_PATH"] = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    return env


def render(jobs):
    p = os.path.join(BUILD, "jobs.json")
    json.dump(jobs, open(p, "w"))
    subprocess.run(["node", RENDER_JS, p], check=True, env=node_env(), stdout=subprocess.DEVNULL)


def write(name, txt):
    p = os.path.join(BUILD, name)
    open(p, "w").write(txt)
    return p


def pdf_png(src, n, out, res):
    subprocess.run(["pdftoppm", "-png", "-r", str(res), "-f", str(n), "-l", str(n), "-singlefile", src, os.path.join(BUILD, out)], check=True)


def make_zip():
    if os.path.exists(ZIP):
        os.remove(ZIP)
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for name, src in [(GUIDE_NAME, GUIDE)] + sources():
            zi = zipfile.ZipInfo(f"{FOLDER}/{name}", date_time=(2026, 11, 29, 12, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(zi, open(src, "rb").read())




def build():
    from pypdf import PdfReader, PdfWriter
    os.makedirs(BUILD, exist_ok=True)
    guide = write("guide.html", html_doc(guide_pages(), TITLE + " Guide"))
    prev = write("guide-prev.html", html_doc([start_page(1, True), table_page(2, True)], "Preview"))
    gp = os.path.join(BUILD, "guide-prev.pdf")
    render([{"html": guide, "pdf": GUIDE}, {"html": prev, "pdf": gp}])
    w = PdfWriter()
    for p in PdfReader(gp).pages:
        w.add_page(p)
    byid = {m["id"]: m for m in M}
    for mid, pg in PREVIEW_MEMBER_PAGES:
        w.add_page(PdfReader(byid[mid]["prev"]).pages[pg])
    w.write(open(PREVIEW_PDF, "wb"))
    make_zip()
    pdf_png(PREVIEW_PDF, 1, "g1", 100)
    pdf_png(PREVIEW_PDF, 2, "g2", 100)
    items = []
    for mid, pg in SHOTS3:
        pdf_png(byid[mid]["prev"], pg + 1, f"m{mid}", 70)
        items.append((f"m{mid}.png", byid[mid]["name"]))
    sq = [write("cover.html", cover_square()), write("p1.html", preview_1()), write("p2.html", preview_2("g1.png", "g2.png")),
          write("p3.html", preview_3(items))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    json.dump(tpt_json(), open(TPT_JSON, "w"), indent=2, ensure_ascii=False)
    open(TPT_JSON, "a").write("\n")
    mb = os.path.getsize(ZIP) / 1048576
    pptx = sum(os.path.getsize(s) for n, s in sources() if n.endswith(".pptx")) / 1048576
    txt = (upload_md().replace("__ZIPMB__", f"{mb:.1f}").replace("__PCTLIM__", f"{100 * mb / 200:.0f}")
           .replace("__PREVMB__", f"{os.path.getsize(PREVIEW_PDF) / 1048576:.2f}").replace("__PPTXMB__", f"{pptx:.1f}"))
    open(UPLOAD, "w").write(txt)
    print(f"built guide ({GUIDE_PAGES} pp), preview PDF, ZIP ({mb:.1f} MB), cover, 3 previews, tpt.json, UPLOAD.md")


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
      document.querySelectorAll('.page').forEach((pg, i) => {
        const pr = pg.getBoundingClientRect();
        const ft = pg.querySelector('.foot');
        if (pg.scrollHeight > pg.clientHeight + 1) res.push(`page ${i + 1}: content overflows the page`);
        if (!ft) { res.push(`page ${i + 1}: no footer`); return; }
        const ftop = ft.getBoundingClientRect().top;
        const skip = el => ft.contains(el) || el.closest('.wm');
        let maxb = 0;
        pg.querySelectorAll('*').forEach(el => {
          if (skip(el)) return;
          const r = el.getBoundingClientRect();
          if (!r.height || !r.width) return;
          if (!el.matches('.main') && r.bottom > ftop - 8) res.push(`page ${i + 1}: ${el.tagName}.${el.className} bottom ${(r.bottom - ftop).toFixed(1)}px vs footer rule (needs <= -8)`);
          if (r.right > pr.right - 0.35 * 96 + 0.5 || r.left < pr.left + 0.35 * 96 - 0.5) res.push(`page ${i + 1}: ${el.tagName}.${el.className} too close to the page edge`);
          if (el.matches('table, .box, p, ul, ol, .hero3')) maxb = Math.max(maxb, r.bottom);
        });
        if (ftop - maxb > 100) res.push(`page ${i + 1}: blank band of ${(ftop - maxb).toFixed(0)}px above the footer`);
        pg.querySelectorAll('td, th').forEach(td => { if (td.scrollWidth > td.clientWidth + 1) res.push(`page ${i + 1}: a table cell overflows`); });
      });
      document.querySelectorAll('.sq').forEach((sq, i) => {
        const sr = sq.getBoundingClientRect();
        const btop = sq.querySelector('.band').getBoundingClientRect().top;
        sq.querySelectorAll('.shot, .tile, .cnt, .row, .lbl, .sub, .hd, .store').forEach(el => {
          if (el.closest('.cv-block')) return;
          const r = el.getBoundingClientRect();
          const w = el.classList.contains('shot') ? 8 : 0;
          if (r.left < sr.left + 24 || r.right + w > sr.right - 24) res.push(`square ${i + 1}: ${el.className} within 24px of a side edge`);
          if (r.top < sr.top + 16) res.push(`square ${i + 1}: ${el.className} within 16px of the top`);
          if (r.bottom + w > btop - 8 && !el.matches('.cv-block *')) res.push(`square ${i + 1}: ${el.className} within 8px of the band`);
        });
        sq.querySelectorAll('.row .t').forEach(t => { if (t.scrollWidth > t.clientWidth + 1) res.push(`square ${i + 1}: row title clipped: ${t.textContent}`); });
        sq.querySelectorAll('.cnt > div').forEach(t => { const g = document.createRange(); g.selectNodeContents(t); if (g.getBoundingClientRect().width > t.parentElement.clientWidth - 12) res.push(`square ${i + 1}: count card text too wide`); });
        sq.querySelectorAll('img').forEach(im => { if (!im.complete || im.naturalWidth === 0) res.push(`square ${i + 1}: an image did not load`); });
        const els = [...sq.querySelectorAll('.store, .hd, .sub, .lbl, .shot, .tile, .cnt, .row')].filter(e => !e.closest('.cv-block')).map(e => ({ e, r: e.getBoundingClientRect() }));
        for (let a = 0; a < els.length; a++) for (let c = a + 1; c < els.length; c++) {
          const A = els[a].r, B = els[c].r;
          const sa = els[a].e.matches('.shot') ? 8 : 0, sb = els[c].e.matches('.shot') ? 8 : 0;
          if (A.left < B.right + sb && B.left < A.right + sa && A.top < B.bottom + sb && B.top < A.bottom + sa) res.push(`square ${i + 1}: ${els[a].e.className} overlaps ${els[c].e.className}`);
        }
        const blk = sq.querySelector('.cv-block');
        if (blk) {
          blk.querySelectorAll('.hd').forEach(h => { if ((() => { const g = document.createRange(); g.selectNodeContents(h); const q = g.getBoundingClientRect(); return q.right > sr.right - 24 || q.left < sr.left + 24; })()) res.push('cover title line too wide for the block'); });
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



def pdf_text(p, n=None):
    return subprocess.run(["pdftotext", "-layout", p, "-"], capture_output=True, text=True).stdout


def blank_band(im):
    """Longest run of fully white rows (inside the side margins) between the top 60 px and the bottom band, in px."""
    px = im.convert("L")
    w, h = px.size
    pl = px.load()
    best = run = 0
    for y in range(60, h):
        ink = any(pl[x, y] < 245 for x in range(30, w - 30, 2))
        if ink:
            best = max(best, run)
            run = 0
        else:
            run += 1
    return max(best, run)





def check():
    from pypdf import PdfReader
    from PIL import Image
    errs = []
    ALL_IDS = ["031", "036", "040", "045", "048", "053", "057", "061", "063", "067", "070", "076", "080", "083", "087", "090", "092", "098", "101"]
    if [m["id"] for m in M] != ALL_IDS or N != 19:
        errs.append("members are not " + " ".join(ALL_IDS))
    # members = every kit ticked in tpt/QUEUE.md "Holiday Logic kits" whose folder has `uploaded`; 095 is ticked but not live
    q = open(os.path.join(TPT, "QUEUE.md")).read().split("## Holiday Logic kits")[1].split("\n## ")[0]
    ticked = len(re.findall(r"(?m)^- \[x\] ", q))
    if ticked != N + 1:
        errs.append(f"QUEUE.md 'Holiday Logic kits' has {ticked} ticked kits; expected {N} members + 095 (not live)")
    if os.path.exists(os.path.join(member_dir("095"), "uploaded")):
        errs.append("095 now has `uploaded`: add it as a member (recompute everything)")
    if N < 16:
        errs.append("queue condition needs 16 or more kits")
    for m in M:
        if not m["has_uploaded"]:
            errs.append(f"{m['id']}: no uploaded marker")
        if not m["has_release"]:
            errs.append(f"{m['id']}: no release file")
        if m["pp"] + m["slides"] != m["pages"]:
            errs.append(f"{m['id']}: PDF {m['pp']} + slides {m['slides']} != tpt.json pages {m['pages']}")
        if not re.search(rf"{m['pp']}[- ]pages?\b", m["up"]) or not re.search(rf"{m['slides']}[- ]slides?\b", m["up"]):
            errs.append(f"{m['id']}: UPLOAD.md does not state {m['pp']} pages and {m['slides']} slides")
        if m["periods"] not in (3, 4):
            errs.append(f"{m['id']}: class periods in UPLOAD.md ({m['periods']}) not 3 or 4")
        for ph in NEED_PHRASES:
            if ph.lower() not in m["up"].lower():
                errs.append(f"{m['id']}: UPLOAD.md lacks the claim {ph!r} that the bundle repeats")
        if "speaker notes" not in m["up"].lower():
            errs.append(f"{m['id']}: UPLOAD.md does not mention speaker notes")
        if m["price"] <= 0:
            errs.append(f"{m['id']}: price not paid")
        if m["tj"]["grades"] != GRADES:
            errs.append(f"{m['id']}: grades differ from the bundle")
        if sorted(m["tj"]["subjects"]) != sorted(SUBJECTS):
            errs.append(f"{m['id']}: subjects differ from the bundle")
        if m["tj"]["formats"] != ["PDF"]:
            errs.append(f"{m['id']}: formats differ")
        desc = m["up"].split("## 2. Description")[1].split("## 3.")[0]
        low = desc.lower()
        for word, ids in (("hanukkah", {"063"}), ("kwanzaa", {"101"}), ("new year", {"067", "070", "087", "092", "098", "101"})):
            if word in low and m["id"] not in ids:
                errs.append(f"{m['id']}: listing mentions {word}; the bundle's wording must be re-checked")
        if m["id"] == "063" and "not a religious activity" not in low:
            errs.append("063 no longer says it is not a religious activity")
        if m["id"] == "101" and "cultural, secular celebration" not in low:
            errs.append("101 no longer calls Kwanzaa a cultural, secular celebration")
        # requirements stated in the bundle are true for the member
        has_mic = re.search(r"microphone|\bphone\b|\bphone,|camera", low) is not None
        if m["id"] not in MIC_IDS and has_mic:
            errs.append(f"{m['id']}: description mentions a microphone or phone; the bundle says it needs none")
        claims = {"045": "microphone and a midi keyboard are optional", "048": "microphone for the voice-over", "061": "storyboard", "067": "midi keyboard and a microphone are optional",
                  "080": "a microphone and a pop filter are recommended", "083": "a microphone is recommended", "087": "no microphone is needed",
                  "090": "requires logic pro on a mac and a microphone"}
        if m["id"] in claims and claims[m["id"]] not in low:
            errs.append(f"{m['id']}: listing no longer says {claims[m['id']]!r}")
        if m["id"] in ("070", "076", "087") and "midi keyboard is optional" not in low:
            errs.append(f"{m['id']}: listing no longer says the MIDI keyboard is optional")
        if re.search(r"(?i)requires? (a )?midi keyboard", desc):
            errs.append(f"{m['id']}: listing requires a MIDI keyboard; the bundle says none does")
        if re.sub(r"[^a-z0-9]", "", m["name"].lower().replace("lo-fi holiday beat", "lofi holiday beat")) not in re.sub(r"[^a-z0-9]", "", os.path.basename(m["dir"]).lower()):
            errs.append(f"{m['id']}: name {m['name']!r} does not match folder")
        # the loose files equal what the kit's own ZIP ships
        with zipfile.ZipFile(m["shipzip"]) as z:
            shipped = {os.path.basename(n): hashlib.sha256(z.read(n)).hexdigest() for n in z.namelist() if not n.endswith("/")}
        want = {f"{m['stem']}{s}": sha(os.path.join(m["dir"], f"{m['stem']}{s}")) for s in SUFFIXES}
        if shipped != want:
            errs.append(f"{m['id']}: kit's own ZIP ({sorted(shipped)}) differs from the three source files")
        if Image.open(m["cover"]).size != (2000, 2000):
            errs.append(f"{m['id']} cover not 2000x2000")
    # overlap with Volume 1: its ZIP holds the same bytes for the same 8 members
    if [m["id"] for m in V1] != VOL1_IDS or len(NEW) != 11:
        errs.append("Volume 1 overlap is not 8 members")
    v1zip = os.path.join(VOL1, json.load(open(os.path.join(VOL1, "tpt.json")))["files"]["product"])
    with zipfile.ZipFile(v1zip) as z:
        v1 = {os.path.basename(n): hashlib.sha256(z.read(n)).hexdigest() for n in z.namelist() if not n.endswith("/") and "START HERE" not in n}
    ours = {os.path.basename(n): sha(s) for n, s in sources() if n.split("/")[0] in {m["folder"] for m in V1}}
    if v1 != ours:
        errs.append("Volume 1's ZIP files differ from the Mega Pack's folders 01-08: " + ", ".join(sorted(set(v1) ^ set(ours) | {k for k in v1 if k in ours and v1[k] != ours[k]})))
    for k, v in (("sum", SUM), ("price", PRICE), ("save", SAVE), ("ribbon", RIBBON), ("n", N), ("periods", PERIODS)):
        if v != EXPECT[k]:
            errs.append(f"{k} is {v}, expected {EXPECT[k]}")
    recomputed = sum(float(json.load(open(os.path.join(m["dir"], "tpt.json")))["price"]) for m in M)
    if abs(SUM - recomputed) > 1e-9:
        errs.append("sum mismatch")
    if not (30 <= PCT <= 35) or RIBBON != int(PCT) or RIBBON > PCT or PRICE * 2 != int(PRICE * 2):
        errs.append(f"saving {PCT:.3f}% / chip {RIBBON} wrong (30-35%, chip rounded down, price .00 or .50)")
    cands = [x / 2 for x in range(int(SUM * 0.60 * 2), int(SUM * 0.75 * 2))]
    best = min((p for p in cands if 30 <= 100 * (1 - p / SUM) <= 35), key=lambda p: abs(100 * (1 - p / SUM) - 35))
    if best != PRICE:
        errs.append(f"price {PRICE} is not the .00/.50 price closest to 35% ({best})")
    # counts equal drawings
    cover_html = open(os.path.join(BUILD, "cover.html")).read()
    for needle in (f"SAVE {RIBBON}%", f"{N} PROJECTS", "BUNDLE", "LOGIC PRO PROJECT SERIES", f"{PERIODS} class periods", f"{money(SAVE)} off", "Logic Pro Project", "Mega Pack"):
        if needle not in cover_html:
            errs.append(f"cover lacks {needle!r}")
    if cover_html.count('class="tile"') != N:
        errs.append(f"cover draws {cover_html.count('class=\"tile\"')} tiles, expected {N}")
    for m in M:
        if os.path.relpath(m["cover"], BUILD) not in cover_html:
            errs.append(f"cover lacks tile of {m['id']}")
    p1 = open(os.path.join(BUILD, "p1.html")).read()
    if p1.count('class="row"') != N or f"{N} PROJECTS, ONE DOWNLOAD" not in p1 or "Includes all of Volume 1" not in p1:
        errs.append("preview-1 rows != member count or lacks the Volume 1 line")
    for m in M:
        if f'{m["pp"]} pp + {m["slides"]} slides<br>{m["periods"]} class periods' not in p1 or escape(m["name"]) not in p1:
            errs.append(f"preview-1 lacks counts of {m['id']}")
    if open(os.path.join(BUILD, "p3.html")).read().count('class="shot"') != 6:
        errs.append("preview-3 must draw 6 pages")
    if open(os.path.join(BUILD, "p2.html")).read().count('class="shot"') != 2:
        errs.append("preview-2 must draw 2 pages")
    with zipfile.ZipFile(ZIP) as z:
        names = z.namelist()
        want = {f"{FOLDER}/{GUIDE_NAME}": sha(GUIDE)}
        for name, src in sources():
            want[f"{FOLDER}/{name}"] = sha(src)
        for nme, h in want.items():
            if nme not in names:
                errs.append(f"missing in ZIP: {nme}")
            elif hashlib.sha256(z.read(nme)).hexdigest() != h:
                errs.append(f"ZIP copy differs: {nme}")
        if set(names) - set(want) or len(names) != 3 * N + 1:
            errs.append(f"unexpected ZIP entries ({len(names)})")
        if len({n.split("/")[1] for n in names if n.count("/") == 2}) != N:
            errs.append(f"ZIP does not hold {N} member folders")
    zmb = os.path.getsize(ZIP) / 1048576
    if zmb > 100:
        errs.append(f"ZIP is {zmb:.1f} MB (over 100 MB)")
    pvmb = os.path.getsize(PREVIEW_PDF) / 1048576
    if pvmb > 5:
        errs.append(f"preview PDF is {pvmb:.2f} MB (TpT checklist: preview max 5 Mb)")
    gr, pr = PdfReader(GUIDE), PdfReader(PREVIEW_PDF)
    if len(gr.pages) != GUIDE_PAGES:
        errs.append(f"guide page count wrong ({len(gr.pages)})")
    if len(pr.pages) != 4:
        errs.append("preview PDF must be 4 pages")
    for p in (GUIDE, PREVIEW_PDF):
        for pg in PdfReader(p).pages:
            if abs(float(pg.mediabox.width) - 612) > 2 or abs(float(pg.mediabox.height) - 792) > 2:
                errs.append(f"{os.path.basename(p)}: page not US Letter")
        for ln in subprocess.run(["pdffonts", p], capture_output=True, text=True).stdout.splitlines()[2:]:
            if ln.split() and ln.split()[-5] != "yes":
                errs.append(f"{os.path.basename(p)}: font not embedded: {ln.strip()}")
    gtxt = " ".join(subprocess.run(["pdftotext", "-raw", GUIDE, "-"], capture_output=True, text=True).stdout.split())
    for m in M:
        if not re.search(rf"{m['i']}\s+{re.escape(m['name'])}\s+{re.escape(m['title'])}\s+{m['pp']} pp \+ {m['slides']} slides\s+{m['periods']}\s+{re.escape(m['folder'])}", gtxt):
            errs.append(f"guide row for {m['name']} does not read title, {m['pp']} pp + {m['slides']} slides, {m['periods']} periods, folder {m['folder']}")
    if f"{PP} pp + {SLIDES} slides {PERIODS}" not in gtxt:
        errs.append("guide total row wrong")
    for needle in (money(SUM), money(PRICE), money(SAVE), f"{PCT:.1f}%", "also sold separately", "TERMS OF USE", "YOU MAY NOT", "Welcome", f"{TOTAL_PAGES} pages",
                   DISCLOSURE, "Commercial Jingle and Found Sound Foley Beat need a microphone", "printable storyboard", "Requires Logic Pro on a Mac",
                   "includes everything in Logic Pro Project Pack Volume 1", "Already own Volume 1?", "folders 01 to 08", f"folders 09 to {N:02d}",
                   "No project requires a MIDI keyboard", "not a religious activity", "cultural, secular celebration"):
        if needle.lower() not in gtxt.lower():
            errs.append(f"guide text lacks {needle!r}")
    for m in M:
        if m["name"] not in gtxt:
            errs.append(f"guide lacks {m['name']}")
    for i in range(1, 5):
        t = subprocess.run(["pdftotext", "-raw", "-f", str(i), "-l", str(i), PREVIEW_PDF, "-"], capture_output=True, text=True).stdout
        if t.count("PREVIEW") != 1:
            errs.append(f"preview PDF page {i}: PREVIEW watermark count {t.count('PREVIEW')}, expected 1")
    for mid, pg in SHOTS3 + PREVIEW_MEMBER_PAGES:
        m = next(x for x in M if x["id"] == mid)
        t = subprocess.run(["pdftotext", "-raw", "-f", str(pg + 1), "-l", str(pg + 1), m["prev"], "-"], capture_output=True, text=True).stdout
        if t.count("PREVIEW") != 1:
            errs.append(f"member preview {mid} page {pg + 1}: PREVIEW count {t.count('PREVIEW')}, expected 1")
    boxes = subprocess.run(["pdftotext", "-bbox", GUIDE, "-"], capture_output=True, text=True).stdout
    for i, pgx in enumerate(re.findall(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', boxes, re.S)):
        ys = [float(v) for v in re.findall(r'yMax="([\d.]+)">Lotze', pgx[2])]
        if not ys or max(ys) > float(pgx[1]) - 0.35 * 72:
            errs.append(f"guide p{i + 1}: footer missing or too near the bottom edge")
    # blank bands on the guide pages: no run of white rows over 10% of the page height
    from PIL import Image as _I
    for i in range(1, GUIDE_PAGES + 1):
        subprocess.run(["pdftoppm", "-png", "-r", "100", "-f", str(i), "-l", str(i), "-singlefile", GUIDE, os.path.join(BUILD, f"gp-{i}")], check=True)
        bb = blank_band(_I.open(os.path.join(BUILD, f"gp-{i}.png")))
        if bb > 110:
            errs.append(f"guide page {i}: blank band of {bb}px at 100 dpi (over 10% of the page)")
    for b in BANNED:
        for p in (GUIDE, PREVIEW_PDF, UPLOAD, TPT_JSON):
            if os.path.exists(p) and b.lower() in (pdf_text(p) if p.endswith(".pdf") else open(p).read()).lower():
                errs.append(f"banned string {b!r} in {os.path.basename(p)}")
    for p in [COVER_PNG] + PREVIEW_PNGS:
        im = Image.open(p)
        name = os.path.basename(p)
        if im.size != (2000, 2000):
            errs.append(f"{name} is {im.size}")
            continue
        if os.path.getsize(p) > 4 * 1024 * 1024:
            errs.append(f"{name} over 4 MB")
        px = im.convert("L").load()
        ytop = 2000
        for y in range(1999, 0, -1):
            if px[2, y] < 60 and px[1997, y] < 60:
                ytop = y
            else:
                break
        if ytop > 1990 or ytop < 1700:
            errs.append(f"{name}: bottom band not found")
        limit = ytop - 4 if name != "cover.png" else CV_BY * 2 - 4
        for edge, pts in (("top", [(x, y) for x in range(0, 2000, 2) for y in range(0, 14)]),
                          ("left", [(x, y) for x in range(0, 14) for y in range(0, limit, 2)]),
                          ("right", [(x, y) for x in range(1986, 2000) for y in range(0, limit, 2)])):
            if any(px[x, y] < 235 for x, y in pts):
                errs.append(f"{name}: art or ink touches the {edge} edge")
        bb = blank_band(im.crop((0, 0, 2000, ytop)))
        if bb > 200:
            errs.append(f"{name}: blank band of {bb}px (over 10% of the image)")
    tj = json.load(open(TPT_JSON))
    up = open(UPLOAD).read()
    opts = json.load(open(os.path.join(TPT, "TAG-OPTIONS.json")))["options"]
    sopts = json.load(open(os.path.join(TPT, "SUBJECT-OPTIONS.json")))
    heads = [o for o in opts if o.isupper()]
    if tj["price"] != f"{PRICE:.2f}" or tj["license_price"] != tj["price"] or tj["pages"] != TOTAL_PAGES or len(tj["grades"]) > 4 or tj["grades"] != GRADES:
        errs.append("tpt.json price/pages/grades wrong")
    if not 1 <= len(tj["tags"]) <= 6 or any(t not in opts for t in tj["tags"]) or tj["tags"] != TAGS:
        errs.append("tpt.json tags wrong")
    for t in TAGS:
        if not any(t in m["tj"]["tags"] for m in M):
            errs.append(f"tag {t!r} is on no member, so it is not true for the pack")
    if any(s not in sopts for s in tj["subjects"]) or tj["subjects"][0] != "Music" or len(tj["subjects"]) > 3:
        errs.append("tpt.json subjects wrong")
    ut = re.search(r"## 1\. Title\s+```\n(.*?)\n```", up, re.S).group(1).strip()
    if ut != LISTING_TITLE or len(ut) > 80 or "Logic Pro" not in ut[:30] or re.search(SEASONAL, ut):
        errs.append("UPLOAD.md title wrong, over 80 characters, no Logic Pro in first 30, or seasonal")
    desc = up.split("## 2. Description")[1].split("## 3.")[0]
    for m in M:
        if f"{m['i']}. {m['title']} (grades {m['grades']}, {m['pp']}-page PDF + {m['slides']}-slide intro deck, {m['periods']} class periods):" not in desc:
            errs.append(f"description lacks list line for {m['name']}")
    if len(re.findall(r"(?m)^\d+\. ", desc)) != N:
        errs.append("description list length != member count")
    for needle in (money(SAVE), money(SUM), money(PRICE), f"{PCT:.1f}%", "also sold separately", DISCLOSURE, f"{TOTAL_PAGES} pages", f"{PP} pages", f"{SLIDES} slides", f"{PERIODS} in all",
                   "Requires Logic Pro on a Mac", "needs headphones and a microphone", "printable storyboard", "winter", "Hanukkah", "Kwanzaa", "New Year",
                   "includes everything in Logic Pro Project Pack Volume 1", "IF YOU ALREADY OWN VOLUME 1", "folders 01 to 08", f"folders 09 to {N:02d}", "not a religious activity",
                   "cultural, secular celebration", "Found Sound Foley Beat needs a microphone"):
        if needle not in desc:
            errs.append(f"description lacks {needle!r}")
    if not desc.strip().strip("`").strip().startswith("Looking for Logic Pro projects"):
        errs.append("description does not open with the buyer's problem")
    for needle in ("FILE SIZE: under every TpT limit found", "200 Mb", "4 GB", "Volume 1", "095", "uploaded", f"{zmb:.1f} MB"):
        if needle not in up:
            errs.append(f"UPLOAD.md lacks {needle!r}")
    pl = up.split("Page list")[1]
    nums = [int(x) for x in re.findall(r"^- .*?: (\d+)(?: \(|$)", pl.split("- Total")[0], re.M)]
    if sum(nums) != TOTAL_PAGES or nums[-1] != GUIDE_PAGES or len(nums) != N + 1 or f"= {TOTAL_PAGES}" not in pl:
        errs.append("page list does not total the bundle")
    if tj["zip_contents"][0] != GUIDE_NAME or len(tj["zip_contents"]) != 3 * N + 1:
        errs.append("tpt.json zip_contents wrong")
    for f in tj["files"].values():
        if not os.path.exists(os.path.join(HERE, f)):
            errs.append(f"tpt.json file missing: {f}")
    # outputs are newer than gen.py
    gt = os.path.getmtime(os.path.join(HERE, "gen.py"))
    for p in [ZIP, GUIDE, PREVIEW_PDF, COVER_PNG, UPLOAD, TPT_JSON] + PREVIEW_PNGS:
        if os.path.getmtime(p) < gt:
            errs.append(f"{os.path.basename(p)} is older than gen.py: rebuild")
    js = os.path.join(BUILD, "layout.js")
    open(js, "w").write(LAYOUT_JS)
    r = subprocess.run(["node", js] + [os.path.join(BUILD, x) for x in ("guide.html", "cover.html", "p1.html", "p2.html", "p3.html")],
                       capture_output=True, text=True, env=node_env())
    if r.returncode != 0:
        errs.append("layout script failed: " + r.stderr[-300:])
    else:
        errs += json.loads(r.stdout.strip().splitlines()[-1])
    st = subprocess.run(["git", "status", "--porcelain", "--"] + [m["dir"] for m in M] + [VOL1], capture_output=True, text=True, cwd=ROOT).stdout
    if st.strip():
        errs.append("member folders have uncommitted changes:\n" + st)
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:60]))
        sys.exit(1)
    print(f"CHECK OK: {N} members ({', '.join(m['id'] for m in M)}; all have uploaded and release; 095 excluded); ZIP {3 * N + 1} files byte-identical to sources and to the kits' own ZIPs "
          f"(folders 01-08 also identical to Volume 1's ZIP), {zmb:.1f} MB; "
          f"sum {money(SUM)}, bundle {money(PRICE)}, saving {money(SAVE)} = {PCT:.1f}% (SAVE {RIBBON}%); {PP} PDF pp + {SLIDES} slides + {GUIDE_PAGES} = {TOTAL_PAGES}; {PERIODS} class periods; "
          f"title {len(LISTING_TITLE)} chars; guide/preview Letter, fonts embedded, one watermark per page, no blank band; cover + 3 previews 2000x2000, clean edges, no blank band; "
          f"counts equal drawings; description/title/tpt.json agree; members untouched.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
