#!/usr/bin/env python3
"""Logic Pro Project Pack, Volume 1 (TpT 099): ZIP bundle of the first 8 winter-holiday Logic Pro kits (031 036 040 045 048 053 057 061), with its own guide, cover, previews and listing files.

    python3 gen.py            build everything into this folder
    python3 gen.py --check    recompute sum, price, saving $ and %, chip, page counts, titles, grades, class periods from the member files; verify ZIP (SHA-256 against the
                              member source files and the members' own shipped ZIPs), counts vs drawings, layout, images, tpt.json, UPLOAD.md

Member data (price, pages, grades, class periods, titles) is READ from each member folder. Member folders are only read, never written.
Art: a collage of the 8 member covers (their own art, uncropped); no hero art from tpt/_art, so nothing to log in USAGE.md.
"""
import glob
import hashlib
import json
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
ACCENT = "#2A6F9E"          # winter icy blue
ACCENT_LIGHT = "#8CCBEE"
TITLE = "Logic Pro Project Pack, Volume 1"
SLUG = "holiday-logic-pro-project-pack-vol1"
FOLDER = "Logic Pro Project Pack Vol 1 - Hudson Beat"
GUIDE_NAME = "00 START HERE - Bundle Guide.pdf"
ZIP = os.path.join(HERE, f"{SLUG}.zip")
GUIDE = os.path.join(HERE, "bundle-guide.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")
DISCLOSURE = "Created with the help of digital and AI tools. Notation and answer keys are verified before release."
BANNED = ["Blind Brook", "BBHS", "blindbrook", "Google Classroom"]
GUIDE_PAGES = 4
SUFFIXES = [".pdf", "-intro-deck.pptx", "-intro-deck.pdf"]

LISTING_TITLE = "Logic Pro Project Pack Volume 1 | 8 Music Production Projects | High School"
# Winter and Christmas-Chanukah-Kwanzaa are on the members (036, 040, 053 carry the second); the theme lives in tags and description, not the title.
TAGS = ["Winter", "Christmas-Chanukah-Kwanzaa", "Project-based Learning", "Projects", "Activities"]
SUBJECTS = ["Music", "Computer Science - Technology", "Music Composition"]
GRADES = ["9th-grade", "10th-grade", "11th-grade", "12th-grade"]
SEASONAL = r"(?i)winter|holiday|christmas|hanukkah|chanukah|kwanzaa|halloween|thanksgiving|fall\b|autumn|seasonal|december|valentine|spooky|back to school|carol|snow|sleigh|nutcracker|new year"

OWNER_PRICE = 44.00   # sum 66 minus 33.3% (30-35% allowed; 44.00 is the .00/.50 price closest to 33%)
EXPECT = dict(sum=66.0, price=44.0, save=22.0, ribbon=33, n=8, periods=30)

# id, short name, folder name in the ZIP, class periods (checked against UPLOAD.md), what students make, what a teacher or student needs beyond Logic Pro on a Mac
MEMBERS = [
    ("031", "Carol Flip", "Carol-Flip", 4, "choose a public-domain carol, enter its melody from a piano-roll note chart and remix it in any genre",
     "Nothing else (no MIDI keyboard needed)"),
    ("036", "Lo-Fi Holiday Beat", "Lo-Fi-Holiday-Beat", 4, "turn a public-domain carol into a lo-fi hip-hop beat with swing, tape wobble, a Bitcrusher and vinyl noise",
     "Nothing else (no MIDI keyboard needed)"),
    ("040", "Trap Nutcracker", "Trap-Nutcracker", 4, "flip a public-domain Tchaikovsky theme into a trap beat with hi-hat rolls and an 808 sub bass",
     "Nothing else (no MIDI keyboard needed)"),
    ("045", "Winter Soundscape", "Winter-Soundscape", 4, "design a 60-90 second snowstorm from scratch with Alchemy, Quick Sampler and automation, no melody needed",
     "A microphone and a MIDI keyboard are optional"),
    ("048", "Commercial Jingle", "Commercial-Jingle", 4, "write, record and time a 30-second jingle for an invented product from a client brief, with a voice-over",
     "Headphones and a microphone for the voice-over (the Mac's built-in microphone works)"),
    ("053", "8-Bit Holiday", "8-Bit-Holiday", 4, "arrange the public-domain carol “O Come, All Ye Faithful” as a chiptune with square and triangle waves and an arpeggiator",
     "Nothing else (no MIDI keyboard needed)"),
    ("057", "Sleigh Bell Groove", "Sleigh-Bell-Groove", 3, "program a holiday percussion groove in Drum Machine Designer and the Step Sequencer, then compare straight and swing feel",
     "Nothing else (no MIDI keyboard needed)"),
    ("061", "Snow Day Film Score", "Snow-Day-Film-Score", 3, "score a 20-second winter scene (filmed on a phone or taken from a printable storyboard) with hit points, tempo and mood",
     "A phone camera is optional: students who cannot film use a printable storyboard"),
]
N = len(MEMBERS)
PREVIEW_MEMBER_PAGES = [("031", 1), ("061", 1)]      # (member id, 0-based page of its own watermarked PREVIEW pdf)
SHOTS3 = [("031", 1), ("040", 1), ("045", 1), ("048", 1), ("057", 1), ("061", 1)]
NEED_PHRASES = ["speaker notes on every slide", "/25", "Requires Logic Pro on a Mac", "prints well in black and white"]


def member_dir(mid):
    return glob.glob(os.path.join(TPT, f"{mid}-*"))[0]


def load_members():
    from pypdf import PdfReader
    out = []
    for i, (mid, name, folder, periods, makes, needs) in enumerate(MEMBERS, 1):
        d = member_dir(mid)
        tj = json.load(open(os.path.join(d, "tpt.json")))
        up = open(os.path.join(d, "UPLOAD.md")).read()
        stem = tj["files"]["product"][:-4]
        title = re.search(r"## 1\. Title\s+```\n(.*?)\n```", up, re.S).group(1).strip()
        pdf = os.path.join(d, stem + ".pdf")
        deck = os.path.join(d, stem + "-intro-deck.pdf")
        out.append(dict(i=i, id=mid, name=name, makes=makes, needs=needs, periods=periods, dir=d, tj=tj, up=up, title=title, stem=stem,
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
PRICE = OWNER_PRICE
SAVE = round(SUM - PRICE, 2)
PCT = 100 * (1 - PRICE / SUM)
RIBBON = int(PCT)                                          # chip: real saving rounded DOWN
PP = sum(m["pp"] for m in M)
SLIDES = sum(m["slides"] for m in M)
MEMBER_PAGES = PP + SLIDES
TOTAL_PAGES = MEMBER_PAGES + GUIDE_PAGES
PERIODS = sum(m["periods"] for m in M)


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




def rows_html(ms):
    return "".join(f'<tr class="mrow"><td class="n"><b>{m["i"]}</b></td>'
                   f'<td><b>{escape(m["name"])}</b><div class="small" style="margin-top:2pt;line-height:1.25">{escape(m["title"])}</div></td>'
                   f'<td>{m["pp"]} pp + {m["slides"]} slides</td><td class="n">{m["periods"]}</td>'
                   f'<td style="font-size:9.5pt;white-space:nowrap">{escape(m["folder"])}</td></tr>' for m in ms)


HEAD = '<tr><th class="n">#</th><th>Project and its listing title</th><th>Pages</th><th class="n">Class periods</th><th>Folder in the ZIP</th></tr>'


def start_page(n, watermark=False):
    inner = (f'<p style="margin-top:8pt">Welcome! This ZIP holds <b>the first {N} Hudson Beat winter-holiday projects for Logic Pro</b>: remix a public-domain carol, '
             f'make a lo-fi or trap or chiptune beat, design a snowstorm from scratch, write a 30-second jingle, program sleigh-bell grooves and score a snow day. '
             f'Each project is planned for 3 or 4 class periods and comes with a teacher PDF (teacher notes, student pages, a /25 rubric and a worked example) '
             f'and a teacher-presented intro deck with speaker notes on every slide.</p>'
             f'<div class="hero3"><div><b>{N}</b><span>Projects</span></div><div><b>{PERIODS}</b><span>Class periods</span></div>'
             f'<div><b>{N}</b><span>Intro decks</span></div><div><b>{RIBBON}%</b><span>Saved</span></div></div>'
             f'<h2>How to use this bundle</h2><ol>'
             f'<li>Unzip the download. Each project has its own numbered folder (01 to {N:02d}) holding its PDF, its intro deck (.pptx) and a PDF copy of the deck.</li>'
             f'<li>The next page lists every project with its page count, class periods and folder name. The folders are numbered in the order the projects were written; pick any project that fits your class and the weeks you teach.</li>'
             f'<li>Open the project PDF. Read its how-to-use, setup and pacing pages, then the teacher notes.</li>'
             f'<li>Present the intro deck on Day 1, print the student pages, and use the /25 rubric to grade.</li></ol>'
             f'<h2>What you saved</h2>'
             f'<div class="box"><p style="margin:0">The {N} projects sold separately add up to <b>{money(SUM)}</b>. This bundle is <b>{money(PRICE)}</b>: '
             f'you save <b>{money(SAVE)}</b> ({PCT:.1f}%). Each project is also sold separately in the {BRAND} store.</p></div>'
             f'<h2>Good to know</h2><ul>'
             f'<li>Requires Logic Pro on a Mac. The steps are written for Logic Pro; the music ideas carry over to GarageBand and other music software.</li>'
             f'<li>Two projects use a microphone: <b>Commercial Jingle needs one</b> for its voice-over (the Mac&#8217;s built-in microphone works), and Winter Soundscape treats one as optional. '
             f'Snow Day Film Score can use a phone camera, but students who cannot film use a printable storyboard. The other five need no microphone, phone or MIDI keyboard.</li>'
             f'<li>Where a control may differ between Logic Pro versions (Session Players, the Step Sequencer&#8217;s swing and others), the pages say &#8220;if your version has it&#8221;.</li>'
             f'<li>Grades 9&#8211;12, no music reading needed. Four projects use public-domain tunes as note charts; the other four use no tune at all.</li>'
             f'<li>The decks use the free Oswald and Source Sans 3 fonts; the PDF copies show the intended look. Every student page prints well in black and white.</li></ul>')
    return page("Start here", "GUIDE", "Teacher", inner, n, watermark)


def table_page(n, watermark=False):
    tot = (f'<tr><td></td><td><b>Total</b></td><td><b>{PP} pp + {SLIDES} slides</b></td><td class="n"><b>{PERIODS}</b></td><td style="font-size:9.5pt">{N} folders</td></tr>')
    inner = (f'<table class="t compact" style="margin-top:8pt">{HEAD}{rows_html(M)}{tot}</table>'
             f'<div class="box" style="margin-top:12pt"><p style="margin:0"><b>Bundle price {money(PRICE)}</b> instead of {money(SUM)}: you save {money(SAVE)} ({PCT:.1f}%). '
             f'Each project is also sold separately in the {BRAND} store.</p></div>'
             f'<p class="small" style="margin-top:10pt">Pages are the pages of each project&#8217;s PDF and the slides of its intro deck. Class periods are the number each project is planned for (two of them show a 3- or 4-class option on their pacing page). '
             f'The ZIP also holds this {GUIDE_PAGES}-page guide, so the bundle has {TOTAL_PAGES} pages and slides in all.</p>')
    return page(f"All {N} projects", "GUIDE", "Project list", inner, n, watermark)


def needs_rows():
    return "".join(f'<tr><td class="n"><b>{m["i"]}</b></td><td><b>{escape(m["name"])}</b></td><td>{escape(m["needs"])}</td></tr>' for m in M)


def makes_page(n, watermark=False):
    lis = "".join(f'<li><b>{escape(m["name"])}</b>: students {escape(m["makes"])}.</li>' for m in M)
    inner = (f'<h2 style="margin-top:8pt">What students make</h2><ul>{lis}</ul>'
             f'<h2>What you need besides Logic Pro on a Mac</h2>'
             f'<table class="t compact tight"><tr><th class="n">#</th><th>Project</th><th>Needs</th></tr>{needs_rows()}</table>'
             f'<h2>About the winter holiday content</h2><ul>'
             f'<li>Carol Flip, Lo-Fi Holiday Beat, Trap Nutcracker and 8-Bit Holiday use public-domain tunes given only as note charts (no audio, no lyrics): Jingle Bells, Deck the Halls and Silent Night; Good King Wenceslas, God Rest Ye Merry, Gentlemen and O Tannenbaum; two Tchaikovsky themes; and O Come, All Ye Faithful. '
             f'Some are Christmas carols, some are winter tunes: each project tells you to offer the ones that suit your school.</li>'
             f'<li>Winter Soundscape, Commercial Jingle, Sleigh Bell Groove and Snow Day Film Score use no carol or holiday song, so they suit any school.</li>'
             f'<li>No audio, recordings or Logic sessions are included.</li></ul>')
    return page("What students make", "GUIDE", "Teacher", inner, n, watermark)


def guide_pages(watermark=False):
    return [start_page(1, watermark), table_page(2, watermark), makes_page(3, watermark), terms_page(4)]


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
            f'<h2>Please rate</h2><p>Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this bundle. '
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



def cover_square():
    tw, gap, y0 = 228, 10, 64
    tiles = ""
    for r in range(2):
        roww = 4 * tw + 3 * gap
        x0 = (1000 - roww) // 2
        for c in range(4):
            m = M[r * 4 + c]
            tiles += (f'<div class="tile" style="left:{x0 + c * (tw + gap)}px;top:{y0 + r * (tw + gap)}px;width:{tw}px;height:{tw}px">'
                      f'<img src="{os.path.relpath(m["cover"], BUILD)}"></div>')
    cy = y0 + 2 * tw + gap + 14
    cnt = (f'<div class="cnt" style="left:70px;top:{cy}px;width:270px;height:46px;line-height:42px;font-size:30px;letter-spacing:.05em">{N} PROJECTS</div>'
           f'<div class="cnt" style="left:360px;top:{cy}px;width:280px;height:46px;line-height:42px;font-size:30px;letter-spacing:.08em;background:#000">BUNDLE</div>'
           f'<div class="cnt" style="left:660px;top:{cy}px;width:270px;height:46px;line-height:42px;font-size:30px;letter-spacing:.05em">SAVE {RIBBON}%</div>')
    by = cy + 46 + 14
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>{tiles}{cnt}'
        f'<div class="cv-block" style="position:absolute;left:0;right:0;top:{by}px;height:236px;background:{ACCENT};text-align:center;color:#fff">'
        f'<div class="hd" style="position:static;font-size:72px;line-height:1.05;padding-top:22px;letter-spacing:.01em">Logic Pro Project Pack</div>'
        f'<div class="hd" style="position:static;font-size:86px;line-height:1.05;margin-top:2px;letter-spacing:.06em">Volume 1</div>'
        f'<div class="hd" style="position:static;font-size:30px;line-height:1.1;margin-top:12px;letter-spacing:.04em">Winter holiday music projects &#183; High school</div></div>'
        f'<div class="cv-series" style="position:absolute;left:0;right:0;top:{by + 236}px;height:48px;background:#fff;border-top:3px solid #000;text-align:center;'
        f'font-family:Oswald;font-weight:700;font-size:27px;letter-spacing:.14em;line-height:44px;white-space:nowrap">HUDSON BEAT &#183; LOGIC PRO PROJECT SERIES</div>'
        f'<div class="band">Grades 9&#8211;12 <em>&#183;</em> {N} projects <em>&#183;</em> {PERIODS} class periods <em>&#183;</em> {money(SAVE)} off</div></div>')


def preview_1():
    rows = ""
    for k, m in enumerate(M):
        col, r = k // 4, k % 4
        x, y = 30 + col * 475, 204 + r * 130
        rows += (f'<div class="row" style="left:{x}px;top:{y}px;height:120px;width:465px;align-items:center"><div class="n" style="height:44px;line-height:44px;flex-basis:44px;font-size:26px">{m["i"]}</div>'
                 f'<div class="t" style="line-height:1.2;flex:1"><span style="font-family:Oswald;font-size:27px;text-transform:uppercase">{escape(m["name"])}</span><br>'
                 f'<span style="font-size:19px;font-weight:600">{m["pp"]} pp + {m["slides"]} slides</span><br>'
                 f'<span style="font-size:19px;font-weight:600">{m["periods"]} class periods &#183; Gr {m["grades"]}</span></div></div>')
    box = (f'<div class="cnt" style="left:30px;top:744px;width:940px;height:130px;background:#000;line-height:1.15;font-size:52px;letter-spacing:.06em;padding-top:14px">'
           f'{N} PROJECTS, ONE DOWNLOAD<div style="font-weight:500;font-size:27px;letter-spacing:.03em;margin-top:8px">Each project is also sold separately.</div></div>')
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>{hd(f"{N} Logic Pro projects, one ZIP", 70, 78)}'
        f'{sub("Every project: a teacher PDF plus a teacher-presented intro deck", 27, 160)}{rows}{box}'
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
    return f"""Looking for winter-holiday Logic Pro projects for high school music technology, ready to teach in the weeks before break, without buying them one at a time? This pack gives you the first {N} Hudson Beat winter and holiday Logic Pro projects in one download: remix a public-domain carol, make a lo-fi, trap or chiptune beat, design a snowstorm, write a 30-second jingle, program a sleigh-bell groove and score a snow day. Each project is planned for 3 or 4 class periods ({PERIODS} in all), with a teacher PDF (teacher notes, student pages, a /25 rubric, a worked example) and a teacher-presented intro deck with speaker notes on every slide. The steps are written for Logic Pro; the music ideas carry over to GarageBand and other music software.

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

ABOUT THE HOLIDAY CONTENT
• Four projects (Carol Flip, Lo-Fi Holiday Beat, Trap Nutcracker, 8-Bit Holiday) use public-domain tunes given only as note charts, with no audio and no lyrics: Jingle Bells, Deck the Halls and Silent Night; Good King Wenceslas, God Rest Ye Merry, Gentlemen and O Tannenbaum; two Tchaikovsky themes from The Nutcracker; and O Come, All Ye Faithful. Some are Christmas carols and some are winter tunes: each project tells you to offer the ones that suit your school.
• Winter Soundscape, Commercial Jingle, Sleigh Bell Groove and Snow Day Film Score use no carol or holiday song, so they work in any school.

GOOD TO KNOW
• Requires Logic Pro on a Mac. A MIDI keyboard is not needed, and nobody has to read music. Where a control may differ between Logic Pro versions (Session Players, the Step Sequencer's swing and others), the pages say "if your version has it".
• Microphone and phone: Commercial Jingle needs headphones and a microphone for its voice-over (the Mac's built-in microphone works). Winter Soundscape treats a microphone as optional. Snow Day Film Score can use a phone camera, but students who cannot film use a printable storyboard. The other five projects need no microphone, phone or MIDI keyboard.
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
    return f"""# UPLOAD: {TITLE} (TpT 099)

Fields follow the order of TpT's "Add a resource" form. This is a **ZIP bundle** sold as an ordinary Digital Download (template: tpt/096-dmp2-projects-bundle, tpt/030-dmp1-units-1-6-bundle). The {N} member listings (tpt/{ids.replace(", ", ", tpt/")}) are not touched, re-uploaded or changed. A native TpT Bundle is a later upgrade (TPT-FACTORY.md "Bundles"). No hero art: the collage of the {N} member covers is the art (nothing logged in tpt/_art/USAGE.md).

**Which 8 members.** Queue Bundles #3 names 031, 036, 040, 045, 048, 053 and 057 as live and asks for the 8th holiday Logic kit. The next holiday Logic kit after 057 with an `uploaded` marker is **061 Snow Day Film Score** (listed in QUEUE.md "Holiday Logic kits" as the 8th kit; `uploaded` and `release` both present), so the eight are {ids}. The Hanukkah kit 063 Eight Nights, Eight Layers also has `uploaded` but is the 9th holiday Logic kit and is not in this Volume 1; none of the eight members is a Hanukkah, Kwanzaa or New Year kit, and the listing says nothing about those.

**Files to attach**
- Resource (digital download): `{SLUG}.zip` (__ZIPMB__ MB, {3 * N + 1} files, folder "{FOLDER}"): `{GUIDE_NAME}` ({GUIDE_PAGES} pages, built here) plus one numbered folder per project (01 to {N:02d}) holding that kit's PDF, intro deck (.pptx) and deck PDF, the same three files each kit's own ZIP ships, copied unchanged from tpt/{ids.replace(", ", ", tpt/")} (`gen.py --check` proves each byte-identical by SHA-256). Previews, gen.py, QA.md and work files are not included.
- Thumbnails, in order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 x 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages (guide start page, project list, two real member pages: Carol Flip and Snow Day Film Score).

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

Subjects: {", ".join(SUBJECTS)}. Tags: {", ".join(TAGS)} (exact entries of tpt/TAG-OPTIONS.json, none a heading; Winter is on all {N} members, Christmas-Chanukah-Kwanzaa on 036, 040 and 053). Formats PDF (ZIP; the decks are .pptx).

## 5. Price (arithmetic)

Sum of the {N} member prices: **{money(SUM)}** ({" + ".join(f"{m['price']:.0f}" for m in M)}). 30% under is {SUM * 0.70:.2f} and 35% under is {SUM * 0.65:.2f}; $44.00 is {PCT:.1f}% off, the .00/.50 price closest to 33% ($44.50 would be {100 * (1 - 44.5 / SUM):.1f}%), so the bundle price is **{money(PRICE)}**: saving {money(SAVE)} = {PCT:.1f}% (the cover chip says SAVE {RIBBON}%, the real saving rounded down). Multiple-license price {money(PRICE)}.

## 6. Free preview and pages

Paid. Preview PDF 4 pages. "Number of pages or slides": {TOTAL_PAGES}.
Page list (totals the guide PDF and the ZIP exactly):
{page_list()}

## 7. Requirements (checked against each member's UPLOAD.md)

All {N} need Logic Pro on a Mac; none needs a MIDI keyboard. Commercial Jingle (048) needs headphones and a microphone for the voice-over (the Mac's built-in microphone works). Winter Soundscape (045) lists a microphone and a MIDI keyboard as optional. Snow Day Film Score (061) can use a phone camera; students who cannot film use a printable storyboard. Found Sound-style recording is not part of this pack. Where a control differs by Logic Pro version, the members say "if your version has it" (048 also says what to do without Session Players). The guide (page 1 and 3) and the description say all of this.

## 8. Sources and credits

No new facts or tunes: each kit's own terms page and tune sources apply. Fonts: Oswald and Source Sans 3 (OFL 1.1). Cover art: the members' own covers, uncropped.

## 9. Notes for the Manager

- Every member has both `uploaded` and `release`.
- Member 061 stands in as the 8th kit; 063 (Hanukkah) is left for Volume 2 / the Mega Pack (queue Bundles #4).
- Release: no `release` file was written; the Manager releases after QA.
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
    open(UPLOAD, "w").write(upload_md().replace("__ZIPMB__", f"{mb:.1f}"))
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
    errs, notes = [], []
    if [m["id"] for m in M] != ["031", "036", "040", "045", "048", "053", "057", "061"] or N != 8:
        errs.append("members are not 031 036 040 045 048 053 057 061")
    # the 8th holiday Logic kit: the first kit after 057 whose folder is a Logic kit listed with an `uploaded` marker is 061
    nxt = sorted(d for d in glob.glob(os.path.join(TPT, "0[5-6][0-9]-*")) if 57 < int(os.path.basename(d)[:3]) < 64 and os.path.basename(d).endswith("-logic"))
    if not nxt or not os.path.exists(os.path.join(nxt[0], "uploaded")) or not os.path.basename(nxt[0]).startswith("061"):
        errs.append("the first uploaded Logic kit after 057 is not 061")
    for m in M:
        if not m["has_uploaded"]:
            errs.append(f"{m['id']}: no uploaded marker")
        if not m["has_release"]:
            errs.append(f"{m['id']}: no release file")
        if m["pp"] + m["slides"] != m["pages"]:
            errs.append(f"{m['id']}: PDF {m['pp']} + slides {m['slides']} != tpt.json pages {m['pages']}")
        if not re.search(rf"{m['pp']}-page PDF", m["up"]) or not re.search(rf"{m['slides']}-slide intro deck", m["up"]):
            errs.append(f"{m['id']}: UPLOAD.md does not state {m['pp']}-page PDF and {m['slides']}-slide deck")
        pm = re.search(r"takes (\d+) class periods", m["up"])
        if not pm or int(pm.group(1)) != m["periods"]:
            errs.append(f"{m['id']}: class periods in UPLOAD.md ({pm and pm.group(1)}) != {m['periods']}")
        for ph in NEED_PHRASES:
            if ph.lower() not in m["up"].lower():
                errs.append(f"{m['id']}: UPLOAD.md lacks the claim {ph!r} that the bundle repeats")
        if m["price"] <= 0:
            errs.append(f"{m['id']}: price not paid")
        if m["tj"]["grades"] != GRADES:
            errs.append(f"{m['id']}: grades differ from the bundle")
        if "Winter" not in m["tj"]["tags"]:
            errs.append(f"{m['id']}: member lacks the Winter tag")
        if re.search(r"(?i)hanukkah|kwanzaa|new year", m["up"].split("## 3.")[0]):
            errs.append(f"{m['id']}: member listing mentions Hanukkah/Kwanzaa/New Year; the bundle's wording must be re-checked")
        if "Logic Pro" not in m["title"][:30] and m["id"] not in ("031", "036", "040", "045"):
            errs.append(f"{m['id']}: unexpected member title {m['title']!r}")
        # requirements stated in the bundle are true for the member
        low = m["up"].lower()
        mic = re.search(r"microphone", low) is not None
        if m["id"] == "048" and "microphone for the voice-over" not in low:
            errs.append("048 no longer says it needs a microphone")
        if m["id"] == "045" and "microphone and a midi keyboard are optional" not in low:
            errs.append("045 no longer says the microphone is optional")
        if m["id"] == "061" and "students who cannot film use a storyboard" not in low:
            errs.append("061 no longer says storyboard is the alternative to filming")
        if m["id"] not in ("048", "045", "061"):
            body = m["up"].split("## 2. Description")[1].split("## 3.")[0].lower()
            if "microphone" in body or "phone" in body.replace("headphone", ""):
                errs.append(f"{m['id']}: description mentions a microphone or phone; the bundle says the other five need none")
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
    for k, v in (("sum", SUM), ("price", PRICE), ("save", SAVE), ("ribbon", RIBBON), ("n", N), ("periods", PERIODS)):
        if v != EXPECT[k]:
            errs.append(f"{k} is {v}, expected {EXPECT[k]}")
    recomputed = sum(float(json.load(open(os.path.join(m["dir"], "tpt.json")))["price"]) for m in M)
    if abs(SUM - recomputed) > 1e-9:
        errs.append("sum mismatch")
    if not (30 <= PCT <= 35) or RIBBON != int(PCT) or RIBBON > PCT or PRICE * 2 != int(PRICE * 2):
        errs.append(f"saving {PCT:.3f}% / chip {RIBBON} wrong (30-35%, chip rounded down, price .00 or .50)")
    best = min((p for p in [x / 2 for x in range(int(SUM * 0.65 * 2) - 1, int(SUM * 0.70 * 2) + 3)] if 30 <= 100 * (1 - p / SUM) <= 35), key=lambda p: abs(100 * (1 - p / SUM) - 33))
    if best != PRICE:
        errs.append(f"price {PRICE} is not the .00/.50 price closest to 33% ({best})")
    # counts equal drawings
    cover_html = open(os.path.join(BUILD, "cover.html")).read()
    for needle in (f"SAVE {RIBBON}%", f"{N} PROJECTS", "BUNDLE", "LOGIC PRO PROJECT SERIES", f"{PERIODS} class periods", f"{money(SAVE)} off", "Logic Pro Project Pack", "Volume 1"):
        if needle not in cover_html:
            errs.append(f"cover lacks {needle!r}")
    if cover_html.count('class="tile"') != N:
        errs.append(f"cover draws {cover_html.count('class=\"tile\"')} tiles, expected {N}")
    for m in M:
        if os.path.relpath(m["cover"], BUILD) not in cover_html:
            errs.append(f"cover lacks tile of {m['id']}")
    p1 = open(os.path.join(BUILD, "p1.html")).read()
    if p1.count('class="row"') != N or f"{N} PROJECTS, ONE DOWNLOAD" not in p1:
        errs.append("preview-1 rows != member count")
    for m in M:
        if f'{m["pp"]} pp + {m["slides"]} slides' not in p1 or f'{m["periods"]} class periods' not in p1:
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
        errs.append(f"ZIP is {zmb:.1f} MB")
    gr, pr = PdfReader(GUIDE), PdfReader(PREVIEW_PDF)
    if len(gr.pages) != GUIDE_PAGES:
        errs.append("guide page count wrong")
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
                   DISCLOSURE, "Commercial Jingle needs one", "Winter Soundscape treats one as optional", "printable storyboard", "Requires Logic Pro on a Mac"):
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
        limit = ytop - 4 if name != "cover.png" else 1190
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
    if tj["price"] != f"{PRICE:.2f}" or tj["license_price"] != tj["price"] or tj["pages"] != TOTAL_PAGES or len(tj["grades"]) > 4 or tj["grades"] != GRADES:
        errs.append("tpt.json price/pages/grades wrong")
    if not 1 <= len(tj["tags"]) <= 6 or any(t not in opts for t in tj["tags"]) or tj["tags"] != TAGS:
        errs.append("tpt.json tags wrong")
    if any(t not in opts for t in TAGS):
        errs.append("a tag is not an exact entry of TAG-OPTIONS.json")
    if any(s not in sopts for s in tj["subjects"]) or tj["subjects"][0] != "Music":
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
                   "Requires Logic Pro on a Mac", "needs headphones and a microphone", "printable storyboard", "winter"):
        if needle not in desc:
            errs.append(f"description lacks {needle!r}")
    if not desc.strip().strip("`").strip().startswith("Looking for winter-holiday Logic Pro projects"):
        errs.append("description does not open with the buyer's problem")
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
    st = subprocess.run(["git", "status", "--porcelain", "--"] + [m["dir"] for m in M], capture_output=True, text=True, cwd=ROOT).stdout
    if st.strip():
        errs.append("member folders have uncommitted changes:\n" + st)
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:60]))
        sys.exit(1)
    print(f"CHECK OK: {N} members ({', '.join(m['id'] for m in M)}; all have uploaded and release); ZIP {3 * N + 1} files byte-identical to sources and to the kits' own ZIPs, {zmb:.1f} MB; "
          f"sum {money(SUM)}, bundle {money(PRICE)}, saving {money(SAVE)} = {PCT:.1f}% (SAVE {RIBBON}%); {PP} PDF pp + {SLIDES} slides + {GUIDE_PAGES} = {TOTAL_PAGES}; {PERIODS} class periods; "
          f"title {len(LISTING_TITLE)} chars; guide/preview Letter, fonts embedded, one watermark per page; cover + 3 previews 2000x2000, clean edges, no blank band; "
          f"counts equal drawings; description/title/tpt.json agree; members untouched.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
