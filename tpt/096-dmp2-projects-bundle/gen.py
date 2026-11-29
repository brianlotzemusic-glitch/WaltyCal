#!/usr/bin/env python3
"""DMP2 Projects Bundle (TpT 096): ZIP bundle of the 13 Digital Music Production 2 kits 014-026, with its own guide, cover, previews and listing files.

    python3 gen.py            build everything into this folder
    python3 gen.py --check    recompute sum, price, saving $ and %, chip, page counts, titles, grades from the member files; verify ZIP (SHA-256 against the
                              member source files and the members' own shipped ZIPs), counts vs drawings, layout, images, tpt.json, UPLOAD.md

Member data (price, pages, grades, class periods, titles) is READ from each member folder. Member folders are only read, never written.
Art: a collage of the 13 member covers (their own art, uncropped); no hero art from tpt/_art, so nothing to log in USAGE.md.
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
ACCENT = "#1F6F6B"
ACCENT_LIGHT = "#5CC2BC"
TITLE = "DMP2 Projects Bundle"
SLUG = "dmp2-projects-bundle"
FOLDER = "DMP2 Projects Bundle - Hudson Beat"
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

LISTING_TITLE = "Logic Pro Projects Bundle | 13 Music Production Projects | High School"
TAGS = ["Project-based Learning", "Projects", "Unit Plans", "Career and Technical Education"]
SUBJECTS = ["Music", "Computer Science - Technology", "Music Composition"]
GRADES = ["9th-grade", "10th-grade", "11th-grade", "12th-grade"]
SEASONAL = r"(?i)winter|holiday|christmas|hanukkah|halloween|thanksgiving|fall\b|autumn|seasonal|december|valentine|spooky|back to school"

OWNER_PRICE = 88.50   # sum 136 minus 35% = 88.40; $88.00 would be 35.3% (over the cap), so $88.50 = 34.9% off
EXPECT = dict(sum=136.0, price=88.5, save=47.5, ribbon=34, n=13)

# id, short name, folder name in the ZIP, what students make
MEMBERS = [
    ("014", "Billboard Top 10", "Billboard-Top-10", "pick a song from the current Billboard Top 10, map its form, program its drums and recreate it at the original tempo"),
    ("015", "Sample Flipping", "Sample-Flipping", "chop, pitch and reverse one sample in Quick Sampler, program their own drums and build an original track around it"),
    ("016", "FX Deep Dive", "FX-Deep-Dive", "EQ and pan every part of an existing track and add at least 5 different effects, each chosen for a reason"),
    ("017", "Music for Visual Media", "Music-for-Visual-Media", "compose an original soundtrack for a 2-3 minute video clip, with key moments timed to the picture"),
    ("018", "Alchemy Architect", "Alchemy-Architect", "design three patches in Logic's Alchemy synth and compose a 45-60 second track that features them"),
    ("019", "Anti-Music Manifesto", "Anti-Music-Manifesto", "break a musical convention on purpose, build a 45-60 second piece and write an artist statement"),
    ("020", "Found Sound", "Found-Sound", "record at least five everyday sounds, turn them into Quick Sampler instruments and compose a 30-60 second piece"),
    ("021", "Free Play", "Free-Play", "write a proposal, then build, mix, bounce and present an original track in any style they choose"),
    ("022", "Genre Exploration", "Genre-Exploration", "research a genre they do not know, study reference tracks and compose an original track in it"),
    ("023", "Infinite Horizon", "Infinite-Horizon", "build an evolving 60-90 second ambient piece with no beat, using a drone, layered textures and automation"),
    ("024", "Pattern Prodigy", "Pattern-Prodigy", "build a 30-60 second loop-based piece with Pattern Regions, then make it evolve with probability, velocity and automation"),
    ("025", "Royalty Free", "Royalty-Free", "compose a one-minute royalty-free piece to a creative brief, guided by 3 descriptive words they choose"),
    ("026", "Session Players Studio", "Session-Players-Studio", "build a one-minute band arrangement with Logic's Drummer, Bass Player and Keyboard Player, then add an original melody"),
]
N = len(MEMBERS)
PREVIEW_MEMBER_PAGES = [("016", 1), ("025", 1)]      # (member id, 0-based page of its own watermarked PREVIEW pdf)
SHOTS3 = [("014", 1), ("016", 1), ("018", 1), ("020", 1), ("023", 1), ("025", 1)]
MARKER_NOTE = {"016": "no release file but has uploaded (published live 2026-10-17)",
               "017": "no release file but has uploaded (published live 2026-10-17)",
               "018": "no release file but has uploaded"}
NEED_PHRASES = ["speaker notes on every slide", "/25", "7 class periods", "Requires", "What changed from the original",
                "prints well in black and white"]


def member_dir(mid):
    return glob.glob(os.path.join(TPT, f"{mid}-*"))[0]


def load_members():
    from pypdf import PdfReader
    out = []
    for i, (mid, name, folder, makes) in enumerate(MEMBERS, 1):
        d = member_dir(mid)
        tj = json.load(open(os.path.join(d, "tpt.json")))
        up = open(os.path.join(d, "UPLOAD.md")).read()
        stem = tj["files"]["product"][:-4]
        title = re.search(r"## 1\. Title\s+```\n(.*?)\n```", up, re.S).group(1).strip()
        pdf = os.path.join(d, stem + ".pdf")
        deck = os.path.join(d, stem + "-intro-deck.pdf")
        out.append(dict(i=i, id=mid, name=name, makes=makes, dir=d, tj=tj, up=up, title=title, stem=stem,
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
PERIODS = 7 * N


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
    return "".join(f'<tr class="mrow"><td class="n"><b>{m["i"]}</b></td><td><b>{escape(m["name"])}</b></td><td>{m["pp"]} pp + {m["slides"]} slides</td>'
                   f'<td>{escape(m["folder"])}</td></tr>' for m in ms)


HEAD = '<tr><th class="n">#</th><th>Project</th><th>Pages</th><th>Folder in the ZIP</th></tr>'


def start_page(n, watermark=False):
    inner = (f'<p style="margin-top:8pt">Welcome! This ZIP holds <b>all {N} Hudson Beat Digital Music Production 2 projects</b> for Logic Pro: sample flipping, film scoring, '
             f'synth sound design, mixing, ambient and experimental work, and more. Each project runs {7} class periods and comes with a teacher PDF '
             f'(day plans, teacher notes, student pages, a /25 rubric and a worked example) and a teacher-presented intro deck with speaker notes on every slide.</p>'
             f'<div class="hero3"><div><b>{N}</b><span>Projects</span></div><div><b>{PERIODS}</b><span>Class periods</span></div>'
             f'<div><b>{N}</b><span>Intro decks</span></div><div><b>{RIBBON}%</b><span>Saved</span></div></div>'
             f'<h2>How to use this bundle</h2><ol>'
             f'<li>Unzip the download. Each project has its own numbered folder (01 to {N:02d}) holding its PDF, its intro deck (.pptx) and a PDF copy of the deck.</li>'
             f'<li>The next page lists every project with its page count and folder name. The folders are numbered in the order the projects were written; pick any project that fits your class.</li>'
             f'<li>Open the project PDF. Read its how-to-use, setup and pacing pages, then the teacher notes.</li>'
             f'<li>Present the intro deck on Day 1, print the student pages, and use the /25 rubric to grade.</li></ol>'
             f'<h2>What you saved</h2>'
             f'<div class="box"><p style="margin:0">The {N} projects sold separately add up to <b>{money(SUM)}</b>. This bundle is <b>{money(PRICE)}</b>: '
             f'you save <b>{money(SAVE)}</b> ({PCT:.1f}%). Each project is also sold separately in the {BRAND} store.</p></div>'
             f'<h2>Good to know</h2><ul>'
             f'<li>Requires Logic Pro on a Mac. The steps are written for Logic Pro; the music ideas carry over to GarageBand and other music software.</li>'
             f'<li>Grades 9–12, no music reading needed. Each project is planned for {7} class periods.</li>'
             f'<li>The decks use the free Oswald and Source Sans 3 fonts; the PDF copies show the intended look.</li>'
             f'<li>Every student page prints well in black and white.</li></ul>')
    return page("Start here", "GUIDE", "Teacher", inner, n, watermark)


def table_page(n, watermark=False):
    tot = (f'<tr><td></td><td><b>Total</b></td><td><b>{PP} pp + {SLIDES} slides</b></td><td>{N} folders</td></tr>')
    inner = (f'<table class="t compact" style="margin-top:8pt">{HEAD}{rows_html(M)}{tot}</table>'
             f'<div class="box" style="margin-top:10pt"><p style="margin:0"><b>Bundle price {money(PRICE)}</b> instead of {money(SUM)}: you save {money(SAVE)} ({PCT:.1f}%). '
             f'Each project is also sold separately in the {BRAND} store.</p></div>'
             f'<p class="small" style="margin-top:8pt">Pages are the pages of each project&#8217;s PDF and the slides of its intro deck. The ZIP also holds this {GUIDE_PAGES}-page guide, '
             f'so the bundle has {TOTAL_PAGES} pages and slides in all.</p>')
    return page("All 13 projects", "GUIDE", "Project list", inner, n, watermark)


def makes_page(n, watermark=False):
    lis = "".join(f'<li><b>{escape(m["name"])}</b>: students {escape(m["makes"])}.</li>' for m in M)
    inner = (f'<h2 style="margin-top:8pt">What students make</h2><ul>{lis}</ul>'
             f'<h2>In every project folder</h2><ul>'
             f'<li><b>The PDF</b>: how to use, project overview and setup, a {7}-class pacing guide, teacher notes, a Logic quick reference, a worked example, the student pages, a /25 rubric and a &#8220;What changed from the original&#8221; page.</li>'
             f'<li><b>The intro deck (.pptx)</b>: teacher-presented slides with speaker notes on every slide.</li>'
             f'<li><b>The intro deck (PDF)</b>: a copy that shows the intended look.</li></ul>'
             f'<h2>What you supply</h2><ul><li>Logic Pro on a Mac. Each project&#8217;s setup page says what students need and how to choose it (a song, a sample, a source track or a clip, where the project uses one).</li></ul>')
    return page("What students make", "GUIDE", "Teacher", inner, n, watermark)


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


def guide_pages(watermark=False):
    return [start_page(1, watermark), table_page(2, watermark), makes_page(3, watermark), terms_page(4)]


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
    tw, gap, y0 = 180, 10, 64
    tiles = ""
    layout = [(5, 0), (4, 5), (4, 9)]            # (tiles in row, first member index)
    for r, (cnt_in_row, first) in enumerate(layout):
        roww = cnt_in_row * tw + (cnt_in_row - 1) * gap
        x0 = (1000 - roww) // 2
        for c in range(cnt_in_row):
            m = M[first + c]
            tiles += (f'<div class="tile" style="left:{x0 + c * (tw + gap)}px;top:{y0 + r * (tw + gap)}px;width:{tw}px;height:{tw}px">'
                      f'<img src="{os.path.relpath(m["cover"], BUILD)}"></div>')
    cy = y0 + 3 * tw + 2 * gap + 12
    cnt = (f'<div class="cnt" style="left:70px;top:{cy}px;width:270px;height:46px;line-height:42px;font-size:30px;letter-spacing:.05em">{N} PROJECTS</div>'
           f'<div class="cnt" style="left:360px;top:{cy}px;width:280px;height:46px;line-height:42px;font-size:30px;letter-spacing:.08em;background:#000">BUNDLE</div>'
           f'<div class="cnt" style="left:660px;top:{cy}px;width:270px;height:46px;line-height:42px;font-size:30px;letter-spacing:.05em">SAVE {RIBBON}%</div>')
    by = cy + 46 + 12
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>{tiles}{cnt}'
        f'<div class="cv-block" style="position:absolute;left:0;right:0;top:{by}px;height:150px;background:{ACCENT};text-align:center;color:#fff">'
        f'<div class="hd" style="position:static;font-size:96px;line-height:1.05;padding-top:4px;letter-spacing:.01em">Logic Pro Projects</div>'
        f'<div class="hd" style="position:static;font-size:30px;line-height:1.1;margin-top:2px;letter-spacing:.04em">Digital Music Production 2 &#183; High school</div></div>'
        f'<div class="cv-series" style="position:absolute;left:0;right:0;top:{by + 150}px;height:48px;background:#fff;border-top:3px solid #000;text-align:center;'
        f'font-family:Oswald;font-weight:700;font-size:27px;letter-spacing:.14em;line-height:44px;white-space:nowrap">HUDSON BEAT &#183; DMP2 PROJECT SERIES</div>'
        f'<div class="band">Grades 9&#8211;12 <em>&#183;</em> {N} projects <em>&#183;</em> {PERIODS} class periods <em>&#183;</em> {money(SAVE)} off</div></div>')


def preview_1():
    rows = ""
    for k, m in enumerate(M):
        col, r = k // 7, k % 7
        x, y = 30 + col * 475, 204 + r * 76
        rows += (f'<div class="row" style="left:{x}px;top:{y}px;height:68px;width:465px"><div class="n" style="height:40px;line-height:40px;flex-basis:40px">{m["i"]}</div>'
                 f'<div class="t" style="line-height:1.15"><span style="font-family:Oswald;font-size:25px;text-transform:uppercase">{escape(m["name"])}</span><br>'
                 f'<span style="font-size:17px;font-weight:600">{m["pp"]} pp + {m["slides"]} slides</span></div>'
                 f'<div class="g">Gr {m["grades"]}</div></div>')
    box = (f'<div class="cnt" style="left:30px;top:744px;width:940px;height:130px;background:#000;line-height:1.15;font-size:52px;letter-spacing:.06em;padding-top:14px">'
           f'{N} PROJECTS, ONE DOWNLOAD<div style="font-weight:500;font-size:27px;letter-spacing:.03em;margin-top:8px">Each project is also sold separately.</div></div>')
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>{hd(f"{N} Logic Pro projects, one ZIP", 70, 78)}'
        f'{sub("Every project: a teacher PDF plus a teacher-presented intro deck", 27, 160)}{rows}{box}'
        f'<div class="band">{N} projects <em>&#183;</em> save {money(SAVE)} <em>&#183;</em> {PERIODS} class periods</div></div>')


def preview_2(a, b):
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>{hd("A guide and 13 folders", 70, 78)}'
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
        f'{sub("A real page from 6 of the 13 projects", 27, 154)}{cells}'
        f'<div class="band">Student pages <em>&#183;</em> rubrics <em>&#183;</em> intro decks <em>&#183;</em> teacher notes</div></div>')


def numbered_list():
    return "\n".join(f"{m['i']}. {m['name']} (grades {m['grades']}, {m['pp']}-page PDF + {m['slides']}-slide intro deck): students {m['makes']}" for m in M)


def description():
    return f"""Looking for Logic Pro projects for high school music technology, enough for a semester, without buying them one at a time? This bundle gives you all {N} Hudson Beat Digital Music Production 2 projects in one download. Each project is planned for 7 class periods ({PERIODS} in all), with a teacher PDF (day plans, teacher notes, student pages, a /25 rubric, a worked example) and a teacher-presented intro deck with speaker notes on every slide. The steps are written for Logic Pro; the music ideas carry over to GarageBand and other music software.

THE {N} PROJECTS IN THE ZIP (grades and page counts)
{numbered_list()}

WHAT'S INCLUDED (one ZIP, {N} numbered folders)
• {N} teacher PDFs, {PP} pages in all
• {N} intro decks, {SLIDES} slides in all, each as a .pptx plus a PDF copy
• A {GUIDE_PAGES}-page start-here guide: how to use the bundle, a table of all {N} projects with page counts and folder names, what students make in each project, and terms of use
• Total: {TOTAL_PAGES} pages and slides ({PP} + {SLIDES} + {GUIDE_PAGES})

YOUR SAVING
• The {N} projects sold separately add up to {money(SUM)}. This bundle is {money(PRICE)}: you save {money(SAVE)}, which is {PCT:.1f}% off.
• Each project is also sold separately in the Hudson Beat store. If you already own some projects, they are the same files: use the folders you need.

GOOD TO KNOW
• Requires Logic Pro on a Mac. Some projects use newer features (Quick Sampler needs Logic Pro 10.5 or later; Session Players need a current version): each project's setup pages say more. No student work or Logic sessions are included.
• Grades 9-12, no music reading needed. Each project is planned for 7 class periods.
• Where a project uses source material (a song, a sample, a source track or a clip), its setup page explains how to choose it. Some projects name songs or charts for reference only; play them from your own access.
• The decks use the free Oswald and Source Sans 3 fonts; the PDF copies show the intended look.
• Every student page prints well in black and white.

Logic Pro and Apple Loops are products of Apple Inc., and Billboard is a trademark of its owner, named only to describe compatibility and the chart students listen to. This resource is not affiliated with Apple or Billboard.

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this bundle.
Follow the Hudson Beat store for new music resources every week.

{DISCLOSURE}"""


def page_list():
    return ("\n".join(f"- {m['name']}: {m['pages']} ({m['pp']} PDF + {m['slides']} slides)" for m in M)
            + f"\n- Start-here guide: {GUIDE_PAGES}\n- Total: {MEMBER_PAGES} + {GUIDE_PAGES} = {TOTAL_PAGES}")


def upload_md():
    ids = ", ".join(m["id"] for m in M)
    return f"""# UPLOAD: {TITLE} (TpT 096)

Fields follow the order of TpT's "Add a resource" form. This is a **ZIP bundle** sold as an ordinary Digital Download (template: tpt/030-dmp1-units-1-6-bundle, tpt/093-color-by-note-growing-bundle). The {N} member listings (tpt/014 to tpt/026) are not touched, re-uploaded or changed. A native TpT Bundle is a later upgrade (TPT-FACTORY.md "Bundles"). No hero art: the collage of the {N} member covers is the art (nothing logged in tpt/_art/USAGE.md).

**Files to attach**
- Resource (digital download): `{SLUG}.zip` (__ZIPMB__ MB, {3 * N + 1} files, folder "{FOLDER}"): `{GUIDE_NAME}` ({GUIDE_PAGES} pages, built here) plus one numbered folder per project (01 to {N:02d}) holding that kit's PDF, intro deck (.pptx) and deck PDF, the same three files each kit's own ZIP ships, copied unchanged from tpt/{ids.replace(", ", ", tpt/")} (`gen.py --check` proves each byte-identical by SHA-256). Previews, gen.py, QA.md and work files are not included.
- Thumbnails, in order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 x 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages (guide start page, project list, two real member pages: FX Deep Dive and Royalty Free).

## 1. Title

```
{LISTING_TITLE}
```
({len(LISTING_TITLE)} characters; the limit is 80.) "Logic Pro" is in the first 30 characters. No season or holiday word.

## 2. Description

```
{description()}
```

## 3. Grades

9th, 10th, 11th, 12th (the same four boxes as the {N} members).

## 4. Subjects, tags, formats

Subjects: {", ".join(SUBJECTS)}. Tags: {", ".join(TAGS)} (exact entries of tpt/TAG-OPTIONS.json, none a heading). The members carry the tag Autumn; the bundle does not, so it stays non-seasonal. Formats PDF (ZIP; the decks are .pptx).

## 5. Price (arithmetic)

Sum of the {N} member prices: **{money(SUM)}** ({" + ".join(f"{m['price']:.0f}" for m in M)}). 35% under is {SUM * 0.65:.2f}; $88.00 would be {100 * (1 - 88 / SUM):.1f}% off (over the 35% cap), so the bundle price is **{money(PRICE)}**: saving {money(SAVE)} = {PCT:.1f}% (the cover chip says SAVE {RIBBON}%, the real saving rounded down). Multiple-license price {money(PRICE)}.

## 6. Free preview and pages

Paid. Preview PDF 4 pages. "Number of pages or slides": {TOTAL_PAGES}.
Page list (totals the guide PDF and the ZIP exactly):
{page_list()}

## 7. Sources and credits

No new facts or tunes: each kit's own terms page applies. Fonts: Oswald and Source Sans 3 (OFL 1.1). Cover art: the members' own covers, uncropped.

## 8. Notes for the Manager

- Members 016, 017 and 018 have `uploaded` but no `release` file (they were published live 2026-10-17); every other member has both.
- Release: no `release` file was written; the Manager releases after QA.
"""


def tpt_json():
    return {
        "price": f"{PRICE:.2f}", "license_price": f"{PRICE:.2f}", "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS, "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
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
        if (!pg.classList.contains('terms') && ftop - maxb > 230) res.push(`page ${i + 1}: blank band of ${(ftop - maxb).toFixed(0)}px above the footer`);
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
    if [m["id"] for m in M] != [f"{i:03d}" for i in range(14, 27)] or N != 13:
        errs.append("members are not 014 to 026")
    for m in M:
        if not m["has_uploaded"]:
            errs.append(f"{m['id']}: no uploaded marker")
        if not m["has_release"]:
            notes.append(f"{m['id']}: {MARKER_NOTE.get(m['id'], 'no release file')}")
            if m["id"] not in MARKER_NOTE:
                errs.append(f"{m['id']}: no release file")
        if m["pp"] + m["slides"] != m["pages"]:
            errs.append(f"{m['id']}: PDF {m['pp']} + slides {m['slides']} != tpt.json pages {m['pages']}")
        if not re.search(rf"{m['pp']}-page PDF", m["up"]) or not re.search(rf"{m['slides']}-slide intro deck", m["up"]):
            errs.append(f"{m['id']}: UPLOAD.md does not state {m['pp']}-page PDF and {m['slides']}-slide deck")
        for ph in NEED_PHRASES:
            if ph.lower() not in m["up"].lower():
                errs.append(f"{m['id']}: UPLOAD.md lacks the claim {ph!r} that the bundle repeats")
        if m["price"] <= 0:
            errs.append(f"{m['id']}: price not paid")
        if m["tj"]["grades"] != GRADES:
            errs.append(f"{m['id']}: grades differ from the bundle")
        if re.sub(r"[^a-z0-9]", "", m["name"].lower()) not in re.sub(r"[^a-z0-9]", "", os.path.basename(m["dir"]).lower()):
            errs.append(f"{m['id']}: name {m['name']!r} does not match folder")
        if re.search(SEASONAL, m["title"]):
            notes.append(f"{m['id']} member title has a seasonal word")
        # the loose files equal what the kit's own ZIP ships
        with zipfile.ZipFile(m["shipzip"]) as z:
            shipped = {os.path.basename(n): hashlib.sha256(z.read(n)).hexdigest() for n in z.namelist() if not n.endswith("/")}
        want = {f"{m['stem']}{s}": sha(os.path.join(m["dir"], f"{m['stem']}{s}")) for s in SUFFIXES}
        if shipped != want:
            errs.append(f"{m['id']}: kit's own ZIP ({sorted(shipped)}) differs from the three source files")
        if Image.open(m["cover"]).size != (2000, 2000):
            errs.append(f"{m['id']} cover not 2000x2000")
    for k, v in (("sum", SUM), ("price", PRICE), ("save", SAVE), ("ribbon", RIBBON), ("n", N)):
        if v != EXPECT[k]:
            errs.append(f"{k} is {v}, expected {EXPECT[k]}")
    recomputed = sum(float(json.load(open(os.path.join(m["dir"], "tpt.json")))["price"]) for m in M)
    if abs(SUM - recomputed) > 1e-9:
        errs.append("sum mismatch")
    if not (30 <= PCT <= 35) or RIBBON != int(PCT) or RIBBON > PCT or PRICE * 2 != int(PRICE * 2):
        errs.append(f"saving {PCT:.3f}% / chip {RIBBON} wrong (30-35%, chip rounded down, price .00 or .50)")
    # counts equal drawings
    cover_html = open(os.path.join(BUILD, "cover.html")).read()
    for needle in (f"SAVE {RIBBON}%", f"{N} PROJECTS", "BUNDLE", "DMP2 PROJECT SERIES", f"{PERIODS} class periods", f"{money(SAVE)} off", "Logic Pro Projects"):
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
        if f'{m["pp"]} pp + {m["slides"]} slides' not in p1:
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
            errs.append("ZIP does not hold 13 member folders")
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
    gtxt = " ".join(pdf_text(GUIDE).split())
    for m in M:
        if not re.search(rf"{m['i']}\s+{re.escape(m['name'])}\s+{m['pp']} pp \+ {m['slides']} slides\s+{re.escape(m['folder'])}", gtxt):
            errs.append(f"guide row for {m['name']} does not read {m['pp']} pp + {m['slides']} slides, folder {m['folder']}")
    if f"{PP} pp + {SLIDES} slides" not in gtxt:
        errs.append("guide total row wrong")
    for needle in (money(SUM), money(PRICE), money(SAVE), f"{PCT:.1f}%", "also sold separately", "TERMS OF USE", "YOU MAY NOT", "Welcome", f"{TOTAL_PAGES} pages", DISCLOSURE):
        if needle.lower() not in gtxt.lower():
            errs.append(f"guide text lacks {needle!r}")
    for m in M:
        if m["name"] not in gtxt:
            errs.append(f"guide lacks {m['name']}")
    for i in range(1, 5):
        t = subprocess.run(["pdftotext", "-raw", "-f", str(i), "-l", str(i), PREVIEW_PDF, "-"], capture_output=True, text=True).stdout
        if t.count("PREVIEW") != 1:
            errs.append(f"preview PDF page {i}: PREVIEW watermark count {t.count('PREVIEW')}, expected 1")
    for mid, pg in SHOTS3:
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
        limit = ytop - 4 if name != "cover.png" else 1300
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
    if not 1 <= len(tj["tags"]) <= 6 or any(t not in opts for t in tj["tags"]) or tj["tags"] != TAGS or any(re.search(SEASONAL, t) for t in tj["tags"]):
        errs.append("tpt.json tags wrong")
    if any(s not in sopts for s in tj["subjects"]) or tj["subjects"][0] != "Music":
        errs.append("tpt.json subjects wrong")
    ut = re.search(r"## 1\. Title\s+```\n(.*?)\n```", up, re.S).group(1).strip()
    if ut != LISTING_TITLE or len(ut) > 80 or "Logic Pro" not in ut[:30] or re.search(SEASONAL, ut):
        errs.append("UPLOAD.md title wrong, over 80 characters, no Logic Pro in first 30, or seasonal")
    desc = up.split("## 2. Description")[1].split("## 3.")[0]
    for m in M:
        if f"{m['i']}. {m['name']} (grades {m['grades']}, {m['pp']}-page PDF + {m['slides']}-slide intro deck):" not in desc:
            errs.append(f"description lacks list line for {m['name']}")
    if len(re.findall(r"(?m)^\d+\. ", desc)) != N:
        errs.append("description list length != member count")
    for needle in (money(SAVE), money(SUM), money(PRICE), f"{PCT:.1f}%", "also sold separately", DISCLOSURE, f"{TOTAL_PAGES} pages", f"{PP} pages", f"{SLIDES} slides", f"{PERIODS} in all"):
        if needle not in desc:
            errs.append(f"description lacks {needle!r}")
    if re.search(SEASONAL, desc):
        errs.append("description has a seasonal word")
    if not desc.strip().strip("`").strip().startswith("Looking for Logic Pro projects"):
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
    for out in [ZIP, GUIDE, PREVIEW_PDF, COVER_PNG, UPLOAD, TPT_JSON] + PREVIEW_PNGS:
        pass
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:60]))
        sys.exit(1)
    print(f"CHECK OK: {N} members (uploaded markers; {'; '.join(notes) or 'all have release'}); ZIP {3 * N + 1} files byte-identical to sources and to the kits' own ZIPs, {zmb:.1f} MB; "
          f"sum {money(SUM)}, bundle {money(PRICE)}, saving {money(SAVE)} = {PCT:.1f}% (SAVE {RIBBON}%); {PP} PDF pp + {SLIDES} slides + {GUIDE_PAGES} = {TOTAL_PAGES}; "
          f"title {len(LISTING_TITLE)} chars; guide/preview Letter, fonts embedded, one watermark per page; cover + 3 previews 2000x2000, clean edges, no blank band; "
          f"counts equal drawings; description/title/tpt.json agree; members untouched.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
