#!/usr/bin/env python3
"""Listening Journal, Instrument Spotting (TpT 132): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify the data, layout, counts, fonts, files and the listing

12 response pages for ANY recording, made from 3 page types x 2 levels x 2 sound lists:
  A  Spot the Instruments    family checklist (instrument names), most-heard instrument, how I know, mood words
  B  What I Heard            a six-part timeline: which families, how loud, one mood word (level 2 adds what changed)
  C  Compare Two Recordings  two recordings side by side: families, speed, loudness, mood, same and different
Level 1 = grades 2-3, level 2 = grades 4-6. Sound list 1 = orchestra and band, sound list 2 = voices, folk and pop.
Plus a teacher guide, a listening-tips and page-finder page, a thank-you page and the terms page. No recording is named or supplied,
and there is no answer key: answers depend on the piece. Nothing in the product is a picture of a real-world object: the four sound
groups are marked by a circle, triangle, square and diamond, always next to their names.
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

SLUG = "listening-journal-instrument-spotting"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#4F7A1E"       # leaf green-olive (used so far: 112 yellow, 113 teal, 114/118/126 icy blue, 115 amber, 116 coral, 117 violet, 119 green, 120 raspberry, 121 lime, 123 indigo, 124 burnt orange, 127 fuchsia, 128 bronze, 129 brick red)
TITLE = "Listening Journal"
SUBTITLE = "Instrument Spotting"
PRICE = "4.00"
LISTING_TITLE = "Listening Journal: Instrument Spotting | 12 Response Pages, Any Piece | Gr 2-6"
TAGS = ["Worksheets", "Printables", "Graphic Organizers", "Activities", "Handouts"]
GRADES = ["2nd-grade", "4th-grade", "5th-grade", "6th-grade"]
SUBJECTS = ["Music"]

NRESP = 12
NTYPES = 3
# pages: 1 cover, 2 teacher guide, 3 listening tips and page finder, 4-15 response pages, 16 thank you, 17 terms
P_COVER, P_TEACH, P_TIPS, P_R0 = 1, 2, 3, 4
P_THANKS = P_R0 + NRESP
P_TERMS = P_THANKS + 1
TOTAL_PAGES = P_TERMS
COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"

TYPE_NAME = {"A": "Spot the Instruments", "B": "What I Heard", "C": "Compare Two Recordings"}
TYPE_SHORT = {"A": "Spot", "B": "Timeline", "C": "Compare"}
LEVEL_GR = {1: "Grades 2–3", 2: "Grades 4–6"}
LISTS = {1: "Orchestra and band", 2: "Voices, folk and pop"}

# four sound groups per list; marker shapes are the same in every list
SHAPES = ["circle", "triangle", "square", "diamond"]
GROUPS = {
    1: [("Strings", {1: ["violin", "cello", "harp", "double bass"],
                     2: ["violin", "viola", "cello", "double bass", "harp"]}),
        ("Woodwinds", {1: ["flute", "clarinet", "oboe", "recorder"],
                       2: ["flute", "oboe", "clarinet", "bassoon", "saxophone"]}),
        ("Brass", {1: ["trumpet", "trombone", "French horn", "tuba"],
                   2: ["trumpet", "trombone", "French horn", "tuba"]}),
        ("Percussion", {1: ["drum", "cymbals", "xylophone", "triangle"],
                        2: ["timpani", "snare drum", "bass drum", "cymbals", "xylophone"]})],
    2: [("Voices", {1: ["one singer", "group singing", "chanting or speaking", "humming"],
                    2: ["high voice", "low voice", "group singing", "chanting or speaking", "humming"]}),
        ("Strings", {1: ["guitar", "ukulele", "fiddle", "banjo"],
                     2: ["acoustic guitar", "bass guitar", "ukulele", "fiddle", "banjo"]}),
        ("Keys and breath", {1: ["piano", "accordion", "harmonica", "flute"],
                             2: ["piano", "keyboard", "accordion", "harmonica", "recorder"]}),
        ("Drums and shakers", {1: ["drum set", "hand drum", "tambourine", "shakers"],
                               2: ["drum set", "hand drum", "congas", "tambourine", "shakers"]})],
}
MOODS = {
    1: ["happy", "calm", "sleepy", "silly", "brave", "sad", "excited", "gentle", "proud", "spooky", "bouncy", "peaceful"],
    2: ["joyful", "peaceful", "playful", "mysterious", "majestic", "tense", "dreamy", "energetic",
        "lonely", "hopeful", "stormy", "solemn", "graceful", "powerful", "tender", "restless"],
}
ROWS_A = {1: 5, 2: 6}      # rows per family box on the Spot page (names, then write-in lines)
PARTS = 6                  # parts in the timeline


def page_order():
    """(page number, type, level, list) for the 12 response pages, in print order."""
    out, n = [], P_R0
    for t in "ABC":
        for lv in (1, 2):
            for ls in (1, 2):
                out.append((n, t, lv, ls))
                n += 1
    return out


ORDER = page_order()


# ------------------------------------------------------------------ small drawings (geometric, inside their boxes with padding)
def shape_svg(kind, size=18, fill=None, sw=1.6):
    fill = fill or ACCENT
    pad = 3
    s = size
    if kind == "circle":
        el = f'<circle cx="{s / 2}" cy="{s / 2}" r="{s / 2 - pad}" fill="{fill}" stroke="#000" stroke-width="{sw}"/>'
    elif kind == "triangle":
        el = f'<polygon points="{s / 2},{pad} {s - pad},{s - pad} {pad},{s - pad}" fill="{fill}" stroke="#000" stroke-width="{sw}" stroke-linejoin="round"/>'
    elif kind == "square":
        el = f'<rect x="{pad}" y="{pad}" width="{s - 2 * pad}" height="{s - 2 * pad}" rx="1.5" fill="{fill}" stroke="#000" stroke-width="{sw}" stroke-linejoin="round"/>'
    else:
        el = f'<polygon points="{s / 2},{pad - 0.5} {s - pad + 0.5},{s / 2} {s / 2},{s - pad + 0.5} {pad - 0.5},{s / 2}" fill="{fill}" stroke="#000" stroke-width="{sw}" stroke-linejoin="round"/>'
    return f'<svg class="shp" width="{size}" height="{size}" viewBox="0 0 {s} {s}">{el}</svg>'


def box():
    return '<i class="bx"></i>'


def opt_circle(text):
    return f'<span class="oc">{escape(text)}</span>'


def mood_bank(level, label="Mood words"):
    chips = "".join(f'<span class="mw">{w}</span>' for w in MOODS[level])
    return f'<div class="moods"><div class="mh">{label}</div><div class="mc">{chips}</div></div>'


# ------------------------------------------------------------------ CSS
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
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.name { display: flex; gap: 14pt; font-size: 11.5pt; margin: 8pt 0 4pt; align-items: flex-end; }
.name span.f { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.f2 { flex: 2; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.2in; border-bottom: 1pt solid #000; height: 15pt; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: 1pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.body { flex: 1; display: flex; flex-direction: column; justify-content: space-between; padding-bottom: 10pt; min-height: 0; gap: 8pt; }
.ins { font-size: 10.5pt; line-height: 1.25; margin: 2pt 0 7pt; }
.ins b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .03em; font-size: 10.5pt; }
.shp { display: inline-block; vertical-align: middle; flex: none; }
.bx { display: inline-block; flex: none; width: 11pt; height: 11pt; border: 1.2pt solid #000; border-radius: 2pt; background: #fff; }
.oc { display: inline-block; border: 1.1pt solid #000; border-radius: 10pt; padding: 0 7pt 1pt; font-size: 9.5pt; line-height: 13pt; }
.ln1 { border-bottom: .9pt solid #000; height: 15pt; }
.lab { font-size: 10pt; font-weight: 600; }
.lab small { font-weight: 400; font-style: italic; font-size: 9pt; color: #333; }
.fgrid { display: grid; grid-template-columns: 1fr 1fr; gap: 9pt 12pt; }
.fam { border: 1.3pt solid #000; border-radius: 6pt; padding: 5pt 8pt 6pt; display: flex; flex-direction: column; }
.fam .fh { display: flex; align-items: center; gap: 6pt; border-bottom: 1.2pt solid #000; padding-bottom: 3pt; margin-bottom: 3pt; }
.fam .fh .h { font-size: 12.5pt; letter-spacing: .04em; }
.fam .it { display: flex; align-items: center; gap: 6pt; font-size: 10.5pt; line-height: 1.1; padding: 2.6pt 0; border-bottom: .5pt solid #ccc; }
.fam .it:last-child { border-bottom: 0; }
.fam .it.wr { color: #555; font-style: italic; }
.fam .it.wr span.wl { flex: 1; border-bottom: .8pt solid #000; height: 11pt; }
.big .fam .it { font-size: 12pt; padding: 3.4pt 0; }
.big .bx { width: 13pt; height: 13pt; }
.moods { border: 1.1pt solid #000; border-radius: 6pt; padding: 4pt 8pt 5pt; }
.moods .mh { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 10pt; letter-spacing: .05em; }
.moods .mh small { font-family: 'Source Sans 3'; font-weight: 400; text-transform: none; letter-spacing: 0; font-size: 9pt; margin-left: 6pt; font-style: italic; }
.moods .mc { display: flex; flex-wrap: wrap; gap: 3pt 5pt; margin-top: 3pt; }
.mw { border: .9pt solid #000; border-radius: 9pt; padding: 0 7pt 1pt; font-size: 10pt; line-height: 13.5pt; }
.pick { display: flex; flex-wrap: wrap; gap: 4pt 8pt; align-items: center; }
.pick .shp { margin-right: 2pt; }
.pk { display: inline-flex; align-items: center; gap: 3pt; font-size: 10pt; border: 1.1pt solid #000; border-radius: 10pt; padding: 1pt 7pt 1pt 3pt; }
.tl { display: grid; grid-template-columns: 1fr 1fr; gap: 8pt 12pt; flex: 1; grid-auto-rows: 1fr; align-content: stretch; }
.part { border: 1.3pt solid #000; border-radius: 6pt; padding: 4pt 8pt 5pt; display: flex; flex-direction: column; justify-content: space-between; }
.part .ph { display: flex; align-items: center; justify-content: space-between; border-bottom: 1.2pt solid #000; padding-bottom: 2pt; margin-bottom: 3pt; }
.part .ph .h { font-size: 12pt; letter-spacing: .05em; }
.part .ph span.t { font-family: 'Oswald'; font-weight: 300; font-size: 9.5pt; }
.part .pk { font-size: 9.5pt; padding: 0 5pt 0 2pt; }
.part .pick { gap: 3pt 5pt; }
.part .row { display: flex; align-items: center; gap: 6pt; font-size: 10.5pt; margin-top: 6pt; }
.part .row .rl { font-weight: 600; flex: none; }
.part .row span.wl { flex: 1; border-bottom: .8pt solid #000; height: 12pt; }
.cmp { width: 100%; border-collapse: collapse; table-layout: fixed; }
.cmp th { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12pt; letter-spacing: .04em; background: #000; color: #fff; padding: 4pt 7pt 5pt; text-align: left; border: 1.2pt solid #000; }
.cmp th.rw { width: 128pt; }
.cmp th span { display: block; font-family: 'Source Sans 3'; font-weight: 400; text-transform: none; letter-spacing: 0; font-size: 9pt; margin-top: 2pt; }
.cmp td { border: 1.2pt solid #000; padding: 7pt 7pt; vertical-align: middle; font-size: 10.5pt; }
.cmp td.rw { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; letter-spacing: .03em; background: #f1f1f1; }
.cmp td.rw .shp { margin-right: 4pt; }
.cmp td .chk { display: flex; align-items: center; gap: 6pt; }
.cmp td .chk span.wl { flex: 1; border-bottom: .8pt solid #000; height: 12pt; }
.cmp td .opts { display: flex; flex-wrap: wrap; gap: 3pt 5pt; }
.cmp td .opts .oc { padding: 0 6pt 1pt; }
.cmp tr.tall td { height: 56pt; }
.sd { display: grid; grid-template-columns: 1fr 1fr; gap: 9pt 12pt; }
.sd .bo { border: 1.3pt solid #000; border-radius: 6pt; padding: 4pt 8pt 5pt; }
.sd .bo .bh { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; letter-spacing: .05em; }
.sd .bo .ln1 { height: 16pt; }
.wide { grid-column: 1 / 3; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13.5pt; margin: 11pt 0 4pt; letter-spacing: .02em; }
.doc p, .doc li { font-size: 10.5pt; line-height: 1.36; margin: 0 0 4.5pt; }
.doc ul { margin: 0 0 4pt; padding-left: 16pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 8pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 10pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 3pt 6pt; text-align: left; vertical-align: top; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; }
.cols { display: flex; gap: 22pt; }
.cols > div { flex: 1; min-width: 0; }
.small { font-size: 9pt !important; color: #333; }
.steps { counter-reset: st; margin: 0 0 4pt; padding: 0; list-style: none; }
.steps li { counter-increment: st; position: relative; padding-left: 28pt; margin-bottom: 6pt; }
.steps li::before { content: counter(st); position: absolute; left: 0; top: 0; width: 20pt; height: 20pt; background: #000; color: #fff; border-radius: 50%;
                    font-family: 'Oswald'; font-weight: 700; text-align: center; line-height: 21pt; font-size: 11pt; }
.gtab { width: 100%; border-collapse: collapse; font-size: 9.6pt; margin-top: 3pt; }
.gtab th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9pt; background: #000; color: #fff; padding: 3pt 5pt; text-align: left; border: 1pt solid #000; }
.gtab td { border: 1pt solid #000; padding: 2pt 5pt; vertical-align: top; line-height: 1.2; }
.gtab td.s { font-family: 'Oswald'; font-weight: 700; font-size: 11pt; text-align: center; }
.tips { display: grid; grid-template-columns: 1fr 1fr; gap: 8pt 14pt; margin-top: 2pt; }
.tips > div { border: 1.2pt solid #000; border-radius: 6pt; padding: 4pt 9pt 3pt; }
.tips h3 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; letter-spacing: .04em; margin: 0 0 2pt; }
.tips p { font-size: 9.6pt; line-height: 1.25; margin: 0 0 2pt; }
"""

COVER_CSS = """
.cvr { width: 1000px; position: relative; display: flex; flex-direction: column; align-items: center; background: #fff; overflow: hidden; }
.cvr .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 32px; }
.cvr .panel { width: 100%; background: ACCENT; border-top: 3px solid #000; border-bottom: 3px solid #000; position: relative; display: flex; align-items: center; justify-content: center; margin-top: 22px; }
.cvr .inner { width: 928px; display: flex; justify-content: space-between; align-items: center; }
.cvr .card { background: #fff; border: 3px solid #000; border-radius: 10px; box-shadow: 0 3px 0 rgba(0,0,0,.35); }
.cvr .card.pg { padding: 0; overflow: hidden; }
.cvr .pillcol { display: flex; flex-direction: column; gap: 14px; width: 226px; }
.cvr .pill { background: #fff; border: 3px solid #000; border-radius: 40px; display: flex; align-items: center; gap: 12px; padding: 10px 16px 11px 12px;
             font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 25px; letter-spacing: .04em; line-height: 1; box-shadow: 0 3px 0 rgba(0,0,0,.35); }
.cvr .rib { position: absolute; bottom: -26px; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 34px; letter-spacing: .03em; padding: 7px 18px 9px; z-index: 3; white-space: nowrap; }
.cvr .ttl { text-align: center; width: 100%; }
.cvr .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; white-space: nowrap; }
.cvr .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.cvr .band { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; position: absolute; left: 0; bottom: 0; }
.cvr .band em { font-style: normal; color: #A8D86B; }
""".replace("ACCENT", ACCENT)

SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 32px; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; white-space: nowrap; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; }
.sq .band em { font-style: normal; color: #A8D86B; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; overflow: hidden; }
.shot img { display: block; width: 100%; }
.swm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 18px; line-height: 1.1; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 18px; margin-top: 3px; }
.rib2 { background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .03em; padding: 7px 18px 9px; white-space: nowrap; }
.callout { border: 3px solid #000; border-radius: 14px; background: #fff; padding: 12px 16px 14px; }
.callout .ch { display: flex; align-items: center; gap: 10px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 26px; line-height: 1.05; }
.callout .ch i { font-style: normal; background: ACCENT; color: #fff; border-radius: 50%; width: 38px; height: 38px; line-height: 39px; text-align: center; font-size: 23px; flex: none; }
.callout .cd { font-family: 'Oswald'; font-weight: 300; font-size: 21px; margin-top: 5px; line-height: 1.15; }
.step { display: flex; align-items: center; gap: 14px; }
.step .num { flex: none; width: 66px; height: 66px; border-radius: 50%; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 40px; line-height: 68px; text-align: center; }
.step .txt { flex: none; width: 200px; }
.step .txt b { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 28px; line-height: 1.05; }
.art { border: 2px solid #000; border-radius: 8px; background: #fff; box-shadow: 6px 6px 0 #000; overflow: hidden; }
.art img { display: block; width: 100%; }
.wk { border: 3px solid #000; border-radius: 14px; padding: 12px 14px 14px; background: #fff; }
.wk .wn { font-family: 'Oswald'; font-weight: 700; font-size: 20px; letter-spacing: .08em; color: ACCENT; }
.wk .wt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30px; line-height: 1.05; }
.wk .wd { font-family: 'Oswald'; font-weight: 300; font-size: 22px; line-height: 1.2; margin-top: 5px; }
""".replace("ACCENT", ACCENT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}{COVER_CSS}</style></head><body>{"".join(pages)}</body></html>')


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}{CSS}{COVER_CSS}'
            f'html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{body}</body></html>')


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


# ------------------------------------------------------------------ response pages
def header(n, t, lv, ls):
    return (f'<div class="top"><div class="h t">{TITLE}<small>{SUBTITLE} · {TYPE_NAME[t]}</small></div>'
            f'<div class="tag"><div class="lv">LEVEL {lv}</div><div class="ln">{LEVEL_GR[lv]} · {LISTS[ls]}</div></div></div>'
            f'<div class="name"><span class="lab">Name</span><span class="f"></span><span class="lab">Date</span><span class="d"></span>'
            f'<span class="lab">Piece or recording</span><span class="f2"></span></div>')


def fam_box(shape, name, items, level):
    rows = "".join(f'<div class="it">{box()}<span>{escape(it)}</span></div>' for it in items)
    extra = ROWS_A[level] + 1 - len(items) if level == 2 else 1
    rows += "".join(f'<div class="it wr">{box()}<span>other</span><span class="wl"></span></div>' for _ in range(max(extra, 0)))
    return (f'<div class="fam"><div class="fh">{shape_svg(shape, 20)}<span class="h">{escape(name)}</span></div>{rows}</div>')


def body_a(lv, ls):
    fams = "".join(fam_box(SHAPES[i], g[0], g[1][lv], lv) for i, g in enumerate(GROUPS[ls]))
    pick = "".join(f'<span class="pk">{shape_svg(SHAPES[i], 16)}{escape(g[0])}</span>' for i, g in enumerate(GROUPS[ls]))
    if lv == 1:
        ins = ('<div class="ins"><b>Listen, then tick.</b> Put a tick in the box for every instrument or sound you hear. '
               'Not sure which one? Tick the group and write what you think.</div>')
        low = (f'<div><div class="lab">The sound group I heard the MOST (circle one):</div><div class="pick" style="margin-top:4pt">{pick}</div></div>'
               f'<div><div class="lab">I heard ________________________ . It sounded ________________________ .</div></div>'
               f'<div><div class="lab">One thing I heard that I liked:</div><div class="ln1"></div></div>'
               f'{mood_bank(1, "Mood words")}')
        cls = "big"
    else:
        ins = ('<div class="ins"><b>Listen, then tick.</b> Tick every instrument you hear. Use the “other” lines for sounds that are not listed. '
               'If you cannot tell two instruments apart, ask: is it blown, bowed, plucked, hit or sung?</div>')
        low = (f'<div><div class="lab">The sound group that played the main tune (circle one):</div><div class="pick" style="margin-top:4pt">{pick}</div></div>'
               f'<div><div class="lab">The instrument I heard the most: ____________________ &nbsp; How I know:</div><div class="ln1"></div><div class="ln1"></div></div>'
               f'{mood_bank(2, "Mood words")}')
        cls = ""
    return f'<div class="body {cls}">{ins}<div class="fgrid">{fams}</div>{low}</div>'


def part_card(i, ls, lv):
    groups = GROUPS[ls]
    pk = "".join(f'<span class="pk">{shape_svg(SHAPES[j], 14, sw=1.3)}{escape(g[0])}</span>' for j, g in enumerate(groups))
    vol = "".join(opt_circle(w) for w in ("soft", "medium", "loud"))
    if lv == 1:
        extra = ('<div class="row"><span class="rl">Mood word:</span><span class="wl"></span></div>')
    else:
        extra = ('<div class="row"><span class="rl">An instrument I heard:</span><span class="wl"></span></div>'
                 '<div class="row"><span class="rl">What changed:</span><span class="wl"></span></div>'
                 '<div class="row"><span class="rl">Mood word:</span><span class="wl"></span></div>')
    return (f'<div class="part"><div class="ph"><span class="h">Part {i}</span><span class="t">circle the groups you hear</span></div>'
            f'<div class="pick">{pk}</div>'
            f'<div class="row"><span class="rl">How loud?</span><span class="pick">{vol}</span></div>{extra}</div>')


def body_b(lv, ls):
    if lv == 1:
        ins = ('<div class="ins"><b>Listen in 6 parts.</b> Your teacher will stop or point to each part. For each part, circle the sound groups you hear, '
               'circle how loud it is, and write one mood word.</div>')
    else:
        ins = ('<div class="ins"><b>Listen in 6 parts.</b> For each part, circle the sound groups you hear, circle how loud it is, name one instrument, '
               'and write what changed since the part before. Then pick the mood words that fit the whole piece.</div>')
    cards = "".join(part_card(i, ls, lv) for i in range(1, PARTS + 1))
    return f'<div class="body">{ins}<div class="tl">{cards}</div>{mood_bank(lv, "Mood words to borrow")}</div>'


def cmp_row(label, shape, left, right, tall=False):
    sh = shape_svg(shape, 16) if shape else ""
    return f'<tr{" class=tall" if tall else ""}><td class="rw">{sh}{escape(label)}</td><td>{left}</td><td>{right}</td></tr>'


def body_c(lv, ls):
    groups = GROUPS[ls]
    rows = ""
    for i, g in enumerate(groups):
        if lv == 1:
            cell = f'<div class="chk">{box()}<span>heard it</span></div>'
        else:
            cell = f'<div class="chk">{box()}<span class="wl"></span></div>'
        rows += cmp_row(g[0], SHAPES[i], cell, cell)
    spd = '<div class="opts">' + "".join(opt_circle(w) for w in ("slow", "medium", "fast")) + '</div>'
    vol = '<div class="opts">' + "".join(opt_circle(w) for w in ("soft", "medium", "loud", "both")) + '</div>'
    words = '<div class="ln1"></div>' if lv == 1 else '<div class="ln1"></div><div class="ln1"></div>'
    rows += cmp_row("Speed", None, spd, spd)
    rows += cmp_row("Loudness", None, vol, vol)
    rows += cmp_row("Mood", None, words, words, tall=True)
    if lv == 2:
        wl = '<div class="ln1"></div>'
        rows += cmp_row("Main instrument", None, wl, wl)
    sub = "write an instrument name in the box lines" if lv == 2 else "tick the groups you hear"
    ins = (f'<div class="ins"><b>Listen to two recordings, one after the other.</b> Fill in the same row for each one ({sub}). '
           f'Then write what is the same and what is different.</div>')
    if lv == 1:
        lower = ('<div class="sd"><div class="bo"><div class="bh">The same</div><div class="ln1"></div><div class="ln1"></div></div>'
                 '<div class="bo"><div class="bh">Different</div><div class="ln1"></div><div class="ln1"></div></div>'
                 '<div class="bo wide"><div class="lab">I like Recording ____ better because</div><div class="ln1"></div></div></div>')
    else:
        lower = ('<div class="sd"><div class="bo"><div class="bh">What is the same</div><div class="ln1"></div><div class="ln1"></div><div class="ln1"></div></div>'
                 '<div class="bo"><div class="bh">What is different</div><div class="ln1"></div><div class="ln1"></div><div class="ln1"></div></div>'
                 '<div class="bo wide"><div class="lab">The biggest difference I heard was ______________________ . I know because</div><div class="ln1"></div><div class="ln1"></div></div></div>')
    head = (f'<table class="cmp"><tr><th class="rw">Listen for<span>{LISTS[ls]}</span></th><th>Recording 1<span>title or name: ______________________</span></th>'
            f'<th>Recording 2<span>title or name: ______________________</span></th></tr>{rows}</table>')
    return f'<div class="body">{ins}{head}{lower}{mood_bank(lv, "Mood words to borrow")}</div>'


BODIES = {"A": body_a, "B": body_b, "C": body_c}


def resp_inner(n, t, lv, ls, wm=False):
    wmk = '<div class="wm">PREVIEW</div>' if wm else ""
    return (f'{wmk}{header(n, t, lv, ls)}{BODIES[t](lv, ls)}'
            f'{foot(COPY, f"Page {n}")}')


def resp_page(n, t, lv, ls, wm=False):
    return f'<section class="page rp" data-type="{t}" data-level="{lv}" data-list="{ls}">{resp_inner(n, t, lv, ls, wm)}</section>'


# ------------------------------------------------------------------ teacher, tips, thanks, terms
def rng(t):
    ns = [n for n, tt, _, _ in ORDER if tt == t]
    return f"{ns[0]}–{ns[-1]}"


def teacher_page():
    return (f'<section class="page doc"><div class="rule"><h1>Teacher Guide</h1>'
            f'<div class="l" style="font-size:13pt">{TITLE}, {SUBTITLE}: {NRESP} response pages for any recording · grades 2–6</div></div>'
            f'<div class="cols"><div>'
            f'<h2>How to use a page</h2><ol class="steps">'
            f'<li><b>Pick any recording or live performance.</b> One to three minutes works well. Nothing is supplied and nothing is named: use music you already teach, a concert piece, or something you play yourself.</li>'
            f'<li><b>Choose the page.</b> Use the page finder on page {P_TIPS}. Print as many copies as you need; every page is black and white friendly.</li>'
            f'<li><b>Listen twice or three times.</b> First with no pencil, then to spot and fill in, then once more to check.</li>'
            f'<li><b>Share.</b> Compare pages with a partner and ask “How do you know?”. There is no answer key: any answer a student can explain from what they heard is a good answer.</li></ol>'
            f'<h2>Two levels, two sound lists</h2>'
            f'<p><b>Level 1 (grades 2–3):</b> fewer instruments per group, larger boxes, sentence frames and one mood word at a time.</p>'
            f'<p><b>Level 2 (grades 4–6):</b> more instruments with write-in lines, “how I know” lines, what changed, and a longer mood word list.</p>'
            f'<p><b>Sound list 1</b> is orchestra and band: strings, woodwinds, brass, percussion. <b>Sound list 2</b> is voices, folk and pop: voices, strings, keys and breath, drums and shakers. '
            f'Use list 1 for a concert, list 2 for a recording with singing or a band, and mix them freely.</p>'
            f'</div><div>'
            f'<h2>The three page types</h2><table style="font-size:9.6pt"><tr><th>Type</th><th>Pages</th><th>Students…</th></tr>'
            f'<tr><td><b>A · Spot the Instruments</b></td><td>{rng("A")}</td><td>tick every instrument they hear in four sound groups, name the one they heard most, say how they know, and circle mood words</td></tr>'
            f'<tr><td><b>B · What I Heard</b></td><td>{rng("B")}</td><td>work through a piece in {PARTS} parts: which groups play, how loud, and one mood word per part (level 2 adds an instrument and what changed)</td></tr>'
            f'<tr><td><b>C · Compare Two Recordings</b></td><td>{rng("C")}</td><td>fill in the same chart for two recordings, then write what is the same and what is different</td></tr></table>'
            f'<h2>The four sound groups</h2><p>Each group has its own simple marker next to its name: circle, triangle, square and diamond. The markers are only a guide for the eye, '
            f'so the pages work in black and white and the names always carry the meaning.</p>'
            f'<h2>Standards</h2><p>Supports the National Core Arts Standards for Music, Responding (MU:Re7.1, MU:Re7.2): choosing and describing music students hear, '
            f'and how its sounds and expression connect to mood. A listening tool, not a full curriculum.</p>'
            f'<h2>What is not included</h2><p>No recordings, songs, lyrics, composers or pictures of instruments are used or needed. The pages name instruments in words only.</p>'
            f'</div></div><div style="flex:1"></div>{foot(COPY, f"Page {P_TEACH}")}</section>')


TIPS = [
    ("Pick the piece", "Choose music with a clear change: one that gets louder or softer, or hands the tune from one sound group to another. Music with many sound groups suits type A; music that changes suits type B."),
    ("Keep it short", "One to three minutes is plenty. For a longer piece, play one section and tell students which section it is."),
    ("Listen first without a pencil", "The first time through, students only listen. Ask “What did you notice first?” before anyone writes."),
    ("Tell the sound groups apart", "If the names are hard, ask four questions: Is it sung? Is it blown? Is it plucked or bowed? Is it hit or shaken? Accept an answer at the group level, and treat an exact instrument name as a bonus."),
    ("Make the parts easy to find", "For type B, count a part aloud, hold up fingers, or pause the music after each part. About ten to twenty seconds per part is enough."),
    ("Choose two that differ (type C)", "Pick two recordings that are different in one clear way, such as speed, who plays, or loud versus soft. Then students have something to find."),
    ("Ask “How do you know?”", "Every answer is open. Ask students to point to what they heard: a fast beat, a low sound, many voices at once."),
    ("Use it live", "Your own playing, a student performance or a school concert works as well as a recording, and students can hear one instrument at a time."),
]


def tips_page():
    rows = ""
    for n, t, lv, ls in ORDER:
        rows += (f'<tr><td class="s">{n}</td><td><b>{t}</b> · {TYPE_NAME[t]}</td><td>Level {lv} · {LEVEL_GR[lv]}</td><td>{LISTS[ls]}</td></tr>')
    tips = "".join(f'<div><h3>{escape(h)}</h3><p>{escape(p)}</p></div>' for h, p in TIPS)
    return (f'<section class="page doc"><div class="rule"><h1>Listening Tips and Page Finder</h1>'
            f'<div class="l" style="font-size:13pt">Eight tips that work with any recording, and where to find each response page</div></div>'
            f'<div class="tips">{tips}</div>'
            f'<h2>Page finder</h2>'
            f'<table class="gtab"><tr><th>Page</th><th>Type</th><th>Level</th><th>Sound list</th></tr>{rows}</table>'
            f'<p class="small" style="margin-top:5pt">No answer key is needed: what students hear depends on the piece you play. Choose the page that matches the question you want students to answer.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TIPS}")}</section>')


def thanks_page():
    return (f'<section class="page doc"><div class="rule"><h1>Thank You!</h1>'
            f'<div class="l" style="font-size:13pt">Please rate this resource</div></div>'
            f'<p style="font-size:13pt;line-height:1.45;margin-top:12pt">Thank you for choosing {TITLE}, {SUBTITLE}. I hope the {NRESP} pages help your students listen closely and say what they hear.</p>'
            f'<h2>Please leave a rating</h2><ul>'
            f'<li style="font-size:12pt">Go to your <b>My Purchases</b> page on Teachers Pay Teachers and leave a rating. You earn TpT credits for feedback, and it helps other teachers find this resource.</li>'
            f'<li style="font-size:12pt">If something looks wrong, ask in the store\'s Q&amp;A tab and I will fix it.</li></ul>'
            f'<h2>More from {BRAND}</h2><p style="font-size:12pt">Follow the {BRAND} store for new music resources every week.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_THANKS}")}</section>')


def terms_page():
    return (f'<section class="page doc"><div class="rule"><h1>Terms of Use</h1>'
            f'<div class="l" style="font-size:13pt">Thank you for your purchase!</div></div>'
            f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use this resource with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Use the pages with your own students when you have a substitute teacher.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. '
            f'Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public website, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>Pages, layouts and symbols: original work, {BRAND} by {STORE}.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TERMS}")}</section>')


COVER_PLACEHOLDER = "@@COVER@@"


def full_pages():
    pages = [cover_page(), teacher_page(), tips_page()]
    pages += [resp_page(n, t, lv, ls) for n, t, lv, ls in ORDER]
    pages += [thanks_page(), terms_page()]
    return pages


PREVIEW_PICKS = [P_R0 + 2, P_R0 + 4, P_R0 + 8, P_TIPS]     # page numbers shown in the 4-page preview PDF


def preview_pages():
    out = []
    for n in PREVIEW_PICKS:
        if n == P_TIPS:
            out.append(tips_page().replace('<section class="page doc">', '<section class="page doc"><div class="wm">PREVIEW</div>', 1))
        else:
            _, t, lv, ls = ORDER[n - P_R0]
            out.append(resp_page(n, t, lv, ls, wm=True))
    return out


# ------------------------------------------------------------------ cover (PDF page and 2000 px square)
def mock(n, w, rot):
    _, t, lv, ls = ORDER[n - P_R0]
    s = w / 816
    h = int(1056 * s)
    return (f'<div class="card pg" style="transform:rotate({rot}deg);width:{w + 6}px;height:{h + 6}px">'
            f'<div style="transform:scale({s:.4f});transform-origin:0 0;width:816px;height:1056px"><div class="page rp">{resp_inner(n, t, lv, ls)}</div></div></div>')


def cover_inner(h):
    ph = 520 if h <= 1000 else 690
    pills = "".join(f'<div class="pill">{shape_svg(SHAPES[i], 34, fill="#fff", sw=2.4)}{escape(g[0])}</div>' for i, g in enumerate(GROUPS[1]))
    return (f'<div class="cvr" style="height:{h}px"><div class="store">{BRAND}</div>'
            f'<div class="panel" style="height:{ph}px"><div class="inner">'
            f'{mock(P_R0 + 2, 300, -2.5)}<div class="pillcol">{pills}</div>{mock(P_R0 + 8, 300, 2.5)}</div>'
            f'<div class="rib" style="left:34px;transform:rotate(-2deg)">12 response pages</div>'
            f'<div class="rib" style="right:34px;transform:rotate(1.5deg)">Any recording · no prep</div></div>'
            f'<div class="ttl" style="margin-top:{84 if h <= 1000 else 110}px">'
            f'<div class="hd" style="font-size:64px">{TITLE}</div>'
            f'<div class="hd" style="font-size:96px;margin-top:6px">{SUBTITLE}</div>'
            f'<div class="sub" style="font-size:29px;margin-top:12px">Checklist · timeline · compare two recordings · Grades 2–6</div></div>'
            f'<div class="band">{NRESP} pages <em>·</em> {NTYPES} page types <em>·</em> 2 levels <em>·</em> evergreen</div></div>')


def cover_page():
    return f'<section class="page" style="padding:0"><div style="zoom:.816;width:1000px">{COVER_PLACEHOLDER}</div></section>'


def cover_square():
    return sq_doc(cover_inner(1000))


def preview_square_1(img):
    calls = [("A", "Spot the Instruments", "Tick every instrument you hear, name the main one"),
             ("B", "What I Heard", "A six-part timeline: groups, loudness, mood"),
             ("C", "Compare Two Recordings", "Same chart for two pieces, then same and different")]
    cs = "".join(f'<div class="callout"><div class="ch"><i>{a}</i>{b}</div><div class="cd">{c}</div></div>' for a, b, c in calls)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:20px">{NRESP} pages, {NTYPES} page types</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Use them with any recording or live performance</div>'
        f'<div style="display:flex;gap:36px;margin-top:26px;width:920px;align-items:flex-start">'
        f'<div class="shot" style="width:470px;flex:none"><img src="{img}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:14px;padding-top:4px"><div class="rib2" style="font-size:28px;align-self:flex-start;transform:rotate(-1.5deg)">Checklist + mood words</div>{cs}</div></div>'
        f'<div class="band">2 levels <em>·</em> grades 2–6 <em>·</em> no recordings needed</div></div>')


def preview_square_2(imgs):
    steps = [("1", "Play any piece", "Pick a recording or play live."),
             ("2", "Listen and fill in", "Tick, circle and write."),
             ("3", "Share what you heard", "Compare with a partner.")]
    cols = ""
    for (a, b, c), img in zip(steps, imgs):
        cols += (f'<div style="width:290px"><div class="step" style="margin-bottom:12px"><div class="num">{a}</div><div class="txt"><b>{b}</b></div></div>'
                 f'<div style="font-family:Oswald;font-weight:300;font-size:21px;line-height:1.15;margin-bottom:12px;height:26px">{c}</div>'
                 f'<div class="art" style="height:384px"><img src="{img}"><div class="swm" style="font-size:60px">PREVIEW</div></div></div>')
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:20px">How it works</div>'
        f'<div style="display:flex;gap:22px;margin-top:100px;justify-content:center;width:940px">{cols}</div>'
        f'<div class="band">No prep <em>·</em> any recording <em>·</em> teacher guide included</div></div>')


def preview_square_3(imgs):
    labs = [("Teacher guide", "how to use each page"), ("Listening tips", "and page finder"), ("Level 2", "grades 4–6"), ("Level 1", "grades 2–3")]
    tiles = "".join(f'<div style="width:196px"><div class="shot"><img src="{src}"><div class="swm" style="font-size:44px">PREVIEW</div></div>'
                    f'<div class="lbl" style="font-size:20px">{a}<span style="font-size:16px">{b}</span></div></div>' for src, (a, b) in zip(imgs, labs))
    wk = [("LEVEL 1 · GRADES 2–3", "Easier", "Fewer instruments, big boxes, sentence frames"),
          ("LEVEL 2 · GRADES 4–6", "Deeper", "More instruments, how I know, what changed"),
          ("2 SOUND LISTS", "Choose one", "Orchestra and band, or voices, folk and pop")]
    wks = "".join(f'<div class="wk" style="width:288px"><div class="wn">{a}</div><div class="wt">{b}</div><div class="wd">{c}</div></div>' for a, b, c in wk)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:62px;margin-top:20px">What is inside</div>'
        f'<div style="display:flex;gap:34px;margin-top:40px;align-items:flex-start;justify-content:center">{tiles}</div>'
        f'<div class="hd" style="font-size:44px;margin-top:50px">Two levels, two sound lists</div>'
        f'<div style="display:flex;gap:20px;margin-top:26px;justify-content:center">{wks}</div>'
        f'<div class="band">{TOTAL_PAGES} pages <em>·</em> {NRESP} response pages <em>·</em> teacher guide</div></div>')


# ------------------------------------------------------------------ listing files
def tpt_json():
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS, "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Not Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


INCLUDED = [("Cover page", 1),
            ("Teacher guide: how to use a page, the two levels, the page types", 1),
            ("Listening tips that work with any recording, and a page finder", 1),
            ("Type A, Spot the Instruments: tick an instrument checklist, name the main instrument, mood words", 4),
            ("Type B, What I Heard: a six-part timeline of sound groups, loudness and mood", 4),
            ("Type C, Compare Two Recordings: one chart for two recordings, then the same and different", 4),
            ("Thank-you and please-rate page", 1), ("Terms of use", 1)]
assert sum(n for _, n in INCLUDED) == TOTAL_PAGES


def description():
    inc = "\n".join(f"• {t} ({n} page{'s' if n != 1 else ''})" for t, n in INCLUDED)
    return f"""Want students to listen closely and say what they hear, with any piece of music you choose? These {NRESP} listening journal pages turn a recording, a concert piece or your own playing into an instrument spotting activity, with an instrument checklist, a what-I-heard timeline, mood words and a compare-and-contrast chart. No recording is included and none is needed.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
{inc}

THE {NTYPES} PAGE TYPES (EACH IN {NRESP // NTYPES} VERSIONS)
• Spot the Instruments: tick every instrument you hear in four sound groups, circle the group that played the main tune, name the instrument you heard most and say how you know
• What I Heard: listen in six parts and record which sound groups play, how loud it is and a mood word for each part
• Compare Two Recordings: fill in the same chart for two recordings (sound groups, speed, loudness, mood), then write what is the same and what is different

TWO LEVELS AND TWO SOUND LISTS
• Level 1, grades 2-3: fewer instruments, larger boxes, sentence frames and a 12-word mood bank
• Level 2, grades 4-6: more instruments, write-in lines, how I know, what changed and a 16-word mood bank
• Sound list 1, orchestra and band: strings, woodwinds, brass, percussion
• Sound list 2, voices, folk and pop: voices, strings, keys and breath, drums and shakers

HOW IT WORKS
Pick any short recording or play something live. Choose a page from the page finder, print it, listen two or three times, and fill it in. The teacher page gives eight listening tips that name no recording and work with any music, such as how to tell sound groups apart and how to choose two pieces to compare. There is no answer key because what students hear depends on the piece: accept any answer they can explain. Sound groups are marked with a simple circle, triangle, square and diamond, and instruments are named in words, so the pages print well in black and white.

• Grades 2-6: general music, choir, band and orchestra
• Evergreen: works any time of the year, no seasonal theme
• No songs, lyrics, composers or copyrighted characters

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.
"""


def upload_md():
    return f"""# UPLOAD: Listening Journal, Instrument Spotting (TpT 132)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`.

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL_PAGES} pages, US Letter portrait.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages.

## 1. Title

```
{LISTING_TITLE}
```
({len(LISTING_TITLE)} characters; the limit is 80.)

## 2. Description

```
{description()}
```

## 3. Grades

2nd, 4th, 5th, 6th (`2nd-grade`, `4th-grade`, `5th-grade`, `6th-grade` in tpt.json; TpT allows four grade entries, so 3rd grade is covered by the range in the text).

## 4. Subjects and tags

- Subject: Music
- Tags: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Resource type

- Worksheets
- Printables
- Activities
- Graphic Organizers

(`tools/tpt.js` does not set resource type; pick these by hand if TpT asks.)

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Re7.1, MU:Re7.2, grades 2-6. Leave blank if unsure.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. {TOTAL_PAGES}-page evergreen single (queue price $4).

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): Spot the Instruments level 2 (page {PREVIEW_PICKS[0]}), What I Heard level 1 (page {PREVIEW_PICKS[1]}), Compare Two Recordings level 1 (page {PREVIEW_PICKS[2]}) and the listening tips and page finder (page {PREVIEW_PICKS[3]}).

## 9. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Run `node tools/tpt.js publish tpt/132-listening-journal-instrument-spotting --dry-run` first to confirm the tags and the "Other Digital Goods - No Physical Media" tax code.
- [ ] No "Part of the ... Bundle" line: no bundle exists. Add a bundle line only when one does.
- [ ] No hero art from the library: the cover uses real response pages and flat colour. No instrument is drawn anywhere.
"""


# ------------------------------------------------------------------ build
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


def pdf_png(src, page, name, dpi):
    subprocess.run(["pdftoppm", "-png", "-r", str(dpi), "-f", str(page), "-l", str(page), "-singlefile", src, os.path.join(BUILD, name)], check=True)


def build():
    os.makedirs(BUILD, exist_ok=True)
    pages = full_pages()
    pages[0] = pages[0].replace(COVER_PLACEHOLDER, cover_inner(1294))
    full = write("resource.html", html_doc(pages, f"{TITLE}, {SUBTITLE}"))
    prev = write("preview.html", html_doc(preview_pages(), "Preview"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}])
    shots = {"s_a": P_R0 + 2, "s_b": P_R0 + 4, "s_c": P_R0 + 8, "s_a1": P_R0, "s_teach": P_TEACH, "s_tips": P_TIPS}
    for name, pg in shots.items():
        pdf_png(PDF, pg, name, 120 if name == "s_a" else 90)
    sq = [write("cover.html", cover_square()), write("p1.html", preview_square_1("s_a.png")),
          write("p2.html", preview_square_2(["s_a1.png", "s_b.png", "s_c.png"])),
          write("p3.html", preview_square_3(["s_teach.png", "s_tips.png", "s_a.png", "s_a1.png"]))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(), f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"built {PDF} ({TOTAL_PAGES} pages), {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")


# ------------------------------------------------------------------ checks
OVERFLOW_JS = """
const { chromium } = require('playwright'); const url = require('url');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const res = await p.evaluate(() => [...document.querySelectorAll('body > section.page')].map((s, i) => {
    const r = s.getBoundingClientRect(); let worst = 0, wide = 0;
    for (const c of s.querySelectorAll('*')) {
      if (c.closest('.wm') || c.closest('.cvr')) continue;
      const q = c.getBoundingClientRect(); if (q.width === 0 && q.height === 0) continue;
      worst = Math.max(worst, q.bottom - r.bottom); wide = Math.max(wide, q.right - r.right, r.left - q.left);
    }
    return [i + 1, worst, wide];
  }));
  console.log(JSON.stringify(res)); await b.close();
})();
"""

# every box on a response page: nothing may poke out of its card, and the body must not run into the footer
BOX_JS = """
const { chromium } = require('playwright'); const url = require('url');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const res = await p.evaluate(() => {
    const errs = [];
    document.querySelectorAll('section.rp').forEach((s, i) => {
      const n = i + 1;
      const foot = s.querySelector('.foot').getBoundingClientRect();
      const body = s.querySelector('.body');
      if (body.scrollHeight > body.clientHeight + 0.5) errs.push('response page ' + n + ': body content taller than its area');
      const kids = [...body.children]; const last = kids[kids.length - 1].getBoundingClientRect();
      if (last.bottom > foot.top - 6) errs.push('response page ' + n + ': body ends ' + Math.round(foot.top - last.bottom) + 'px above the footer (< 6)');
      for (let k = 1; k < kids.length; k++) {
        const a = kids[k - 1].getBoundingClientRect(), c = kids[k].getBoundingClientRect();
        if (c.top < a.bottom - 0.5) errs.push('response page ' + n + ': blocks ' + k + ' and ' + (k + 1) + ' overlap');
      }
      for (const box of s.querySelectorAll('.fam, .part, .moods, .bo, .pk, .oc, .mw, td')) {
        const br = box.getBoundingClientRect();
        for (const c of box.querySelectorAll('*')) {
          const r = c.getBoundingClientRect(); if (!r.width && !r.height) continue;
          if (r.right > br.right + 0.5 || r.left < br.left - 0.5 || r.bottom > br.bottom + 0.5 || r.top < br.top - 0.5) { errs.push('response page ' + n + ': ' + (c.getAttribute('class') || c.tagName) + ' pokes out of ' + box.className); break; }
        }
        if (box.scrollWidth > box.clientWidth + 1 && box.tagName !== 'TD') errs.push('response page ' + n + ': ' + box.className + ' text wider than its box');
      }
    });
    return errs;
  });
  console.log(JSON.stringify(res)); await b.close();
})();
"""

SQ_JS = """
const { chromium } = require('playwright'); const url = require('url');
(async () => {
  const b = await chromium.launch(); const out = {};
  for (const f of process.argv.slice(2)) {
    const p = await b.newPage({ viewport: { width: 1000, height: 1000 } });
    await p.goto(url.pathToFileURL(f).href, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    out[f] = await p.evaluate(() => {
      const errs = []; const M = 26;
      const rc = e => e.getBoundingClientRect();
      const named = ['.shot', '.rib', '.rib2', '.callout', '.step', '.card', '.pill', '.wk', '.hd', '.sub', '.store', '.lbl', '.art'];
      for (const sel of named) for (const e of document.querySelectorAll(sel)) {
        let r = rc(e); if (r.width === 0) continue;
        if (['.hd', '.sub', '.store', '.lbl'].includes(sel)) { const rg = document.createRange(); rg.selectNodeContents(e); r = rg.getBoundingClientRect(); }
        if (r.left < M - 0.5 || r.right > 1000 - M + 0.5 || r.top < 18) errs.push(sel + ' too near an image edge: ' + [r.left, r.top, r.right, r.bottom].map(Math.round));
        if (!e.classList.contains('pg') && e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).overflow !== 'visible') errs.push(sel + ' text wider than its box');
      }
      const band = document.querySelector('.band'); const bt = band ? rc(band).top : 1000;
      for (const sel of named) for (const e of document.querySelectorAll(sel)) { const r = rc(e); if (r.width && r.bottom > bt - 22) errs.push(sel + ' within 22px of the band: ' + Math.round(r.bottom) + ' vs ' + Math.round(bt)); }
      for (const box of document.querySelectorAll('.callout, .wk, .pill')) {
        const br = rc(box);
        for (const c of box.querySelectorAll('*')) { if (c.closest('svg') && c.tagName.toLowerCase() !== 'svg') continue; const r = rc(c); if (!r.width) continue;
          if (r.left < br.left - 2 || r.right > br.right + 2 || r.top < br.top - 2 || r.bottom > br.bottom + 2) { errs.push('content pokes out of its box: ' + c.tagName + ' ' + box.className); break; } }
      }
      const ribs = [...document.querySelectorAll('.rib')].map(rc); const ttl = document.querySelector('.ttl');
      if (ribs.length && ttl) { const gap = rc(ttl.querySelector('.hd')).top - Math.max(...ribs.map(r => r.bottom)); if (gap < 40) errs.push('banner only ' + Math.round(gap) + 'px above the title text'); }
      const cards = [...document.querySelectorAll('.cvr .card, .cvr .pill')].map(rc);
      for (let i = 0; i < cards.length; i++) for (let j = i + 1; j < cards.length; j++) { const a = cards[i], c = cards[j]; if (!(a.right <= c.left || c.right <= a.left || a.bottom <= c.top || c.bottom <= a.top)) errs.push('two cover cards overlap'); }
      const panel = document.querySelector('.panel');
      if (panel) { const pr = rc(panel); for (const c of document.querySelectorAll('.panel .card')) { const r = rc(c); if (r.top < pr.top + 12 || r.bottom > pr.bottom - 12) errs.push('cover card within 12px of the colour panel edge'); } }
      return errs;
    });
  }
  console.log(JSON.stringify(out)); await b.close();
})();
"""


def run_node(js_name, js, args):
    path = os.path.join(BUILD, js_name)
    with open(path, "w") as f:
        f.write(js)
    out = subprocess.run(["node", path, *args], capture_output=True, text=True, env=node_env())
    if out.returncode:
        raise RuntimeError(f"{js_name} failed: {out.stderr[-300:]}")
    return json.loads(out.stdout.strip().splitlines()[-1])


def overflow_check():
    res = run_node("overflow.js", OVERFLOW_JS, [os.path.join(BUILD, "resource.html")])
    errs = []
    for n, worst, wide in res:
        if n > 1 and (worst > 0.5 or wide > 0.5):
            errs.append(f"PDF page {n}: content runs {worst:.1f}px past the bottom / {wide:.1f}px past a side")
    return errs, len(res)


def box_check():
    return run_node("box.js", BOX_JS, [os.path.join(BUILD, "resource.html")])


def square_check():
    files = [os.path.join(BUILD, f) for f in ("cover.html", "p1.html", "p2.html", "p3.html")]
    res = run_node("sq.js", SQ_JS, files)
    return [f"{os.path.basename(f)}: {e}" for f, es in res.items() for e in es]


def load_json(name):
    with open(os.path.join(TPT, name)) as f:
        return json.load(f)


def footer_errors(path, safe=0.35 * 72):
    out = subprocess.run(["pdftotext", "-bbox", path, "-"], capture_output=True, text=True, check=True).stdout
    errs = []
    for i, page in enumerate(re.findall(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', out, re.S)):
        ph = float(page[1])
        ys = [float(m) for m in re.findall(r'yMax="([\d.]+)">Lotze', page[2])]
        if i == 0 and not ys:
            continue
        if not ys:
            errs.append(f"{os.path.basename(path)} p{i + 1}: footer not found on the page")
        elif max(ys) > ph - safe:
            errs.append(f"{os.path.basename(path)} p{i + 1}: footer ends {ph - max(ys):.1f}pt from the bottom edge (< {safe:.0f}pt)")
    return errs


def raster_errors(path, label):
    """Rendered pages at 96 dpi: gap between body and footer rule >= 8 px; no blank band over 14% of the page height; nothing within 0.35in of the side edges."""
    import numpy as np
    from PIL import Image
    errs = []
    prefix = os.path.join(BUILD, "rk")
    for f in os.listdir(BUILD):
        if f.startswith("rk-"):
            os.remove(os.path.join(BUILD, f))
    subprocess.run(["pdftoppm", "-r", "96", "-gray", "-png", path, prefix], check=True)
    files = sorted(f for f in os.listdir(BUILD) if f.startswith("rk-"))
    blank_ok = {P_THANKS, P_TERMS}
    for i, f in enumerate(files):
        a = np.array(Image.open(os.path.join(BUILD, f)).convert("L"))
        H, W = a.shape
        dark = a < 200
        rowdark = dark.sum(axis=1)
        content = np.where(rowdark > 0)[0]
        if not len(content):
            errs.append(f"{label} p{i + 1}: blank page")
            continue
        top_row, last = content[0], content[-1]
        edge = int(0.35 * 96)
        if i > 0 and (dark[:, :edge].any() or dark[:, W - edge:].any()):
            errs.append(f"{label} p{i + 1}: ink within 0.35in of a side edge")
        if i > 0:
            long_rows = np.where(rowdark > 0.8 * W * 0.88)[0]
            low = [r for r in long_rows if r > H * 0.85]
            if not low:
                errs.append(f"{label} p{i + 1}: footer rule not found")
                continue
            rule = low[-1]
            while rowdark[rule - 1] > 0.5 * W:
                rule -= 1
            above = np.where(rowdark[:rule] > 0)[0]
            body_bottom = above[-1] if len(above) else top_row
            if rule - body_bottom - 1 < 8:
                errs.append(f"{label} p{i + 1}: only {rule - body_bottom - 1}px between the body and the footer rule (< 8)")
            end = rule
        else:
            end = last
        run, best = 0, 0
        for r in range(top_row, end):
            if rowdark[r] == 0:
                run += 1
                best = max(best, run)
            else:
                run = 0
        pg = i + 1 if "preview" not in label else None
        if best > 0.16 * H and pg not in blank_ok:
            errs.append(f"{label} p{i + 1}: blank band of {best}px ({best / H:.0%} of the page)")
    for f in files:
        os.remove(os.path.join(BUILD, f))
    return errs


def edge_errors(path, label, accent=ACCENT):
    """Nothing but white, the accent block or a full-width black rule/band may touch the left, right and top edges of a 2000px image."""
    import numpy as np
    from PIL import Image
    a = np.array(Image.open(path).convert("RGB")).astype(int)
    H, W, _ = a.shape
    acc = np.array([int(accent[i:i + 2], 16) for i in (1, 3, 5)])
    errs = []
    black = (a < 60).all(axis=2)
    full_black = black.mean(axis=1) > 0.97
    strip = 24
    for name, sl in (("left", a[:, :strip]), ("right", a[:, W - strip:])):
        bad = 0
        for y in range(H):
            if full_black[y] or ((a[y, :strip] < 60).all() and (a[y, W - strip:] < 60).all()):
                continue
            row = sl[y]
            ok = (row > 235).all(axis=1) | (np.abs(row - acc).max(axis=1) < 26)
            if not ok.all():
                if np.abs(a[y, 0] - a[y - 1, 0]).max() > 40 or np.abs(a[y, 0] - a[min(y + 1, H - 1), 0]).max() > 40:
                    continue
                bad += 1
        if bad:
            errs.append(f"{label}: ink on the {name} edge strip ({bad} rows)")
    if not (a[:strip] > 235).all():
        errs.append(f"{label}: ink in the top {strip}px strip")
    return errs


def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(line.split()[0], line.split()[-5]) for line in out]


def verify_data():
    errs = []
    if len(ORDER) != NRESP:
        errs.append(f"{len(ORDER)} response pages, expected {NRESP}")
    for t in "ABC":
        if sum(1 for _, tt, _, _ in ORDER if tt == t) != NRESP // NTYPES:
            errs.append(f"page type {t} does not have {NRESP // NTYPES} pages")
    if len({(t, lv, ls) for _, t, lv, ls in ORDER}) != NRESP:
        errs.append("two response pages share type, level and sound list")
    for ls in (1, 2):
        if len(GROUPS[ls]) != 4:
            errs.append(f"sound list {ls} does not have four groups")
        for name, items in GROUPS[ls]:
            for lv in (1, 2):
                its = items[lv]
                if len(set(its)) != len(its):
                    errs.append(f"duplicate instrument in {name} level {lv}")
                if lv == 2 and len(its) < len(items[1]):
                    errs.append(f"{name}: level 2 has fewer entries than level 1")
    if len(MOODS[1]) != 12 or len(MOODS[2]) != 16 or len(set(MOODS[1])) != 12 or len(set(MOODS[2])) != 16:
        errs.append("mood banks must be 12 and 16 distinct words")
    return errs


def verify_html():
    errs = []
    with open(os.path.join(BUILD, "resource.html")) as f:
        full = f.read()
    with open(os.path.join(BUILD, "preview.html")) as f:
        prev = f.read()
    secs = re.findall(r'<section class="page rp" data-type="(\w)" data-level="(\d)" data-list="(\d)">', full)
    if len(secs) != NRESP:
        errs.append(f"resource.html has {len(secs)} response pages, expected {NRESP}")
    for t in "ABC":
        c = sum(1 for s in secs if s[0] == t)
        if c != NRESP // NTYPES:
            errs.append(f"resource.html: {c} pages of type {t}")
    # each response page: header, name line, mood words, boxes where expected
    parts = full.split('<section class="page rp"')[1:]
    for i, p in enumerate(parts):
        p = p.split("</section>")[0]
        n = i + P_R0
        t, lv, ls = secs[i]
        if "Name</span>" not in p or "Piece or recording" not in p:
            errs.append(f"page {n}: name or piece line missing")
        if p.count('class="mw"') not in (12, 16):
            errs.append(f"page {n}: mood bank has {p.count('class=\"mw\"')} words")
        if t == "A":
            for name, items in GROUPS[int(ls)]:
                for it in items[int(lv)]:
                    if f"<span>{it}</span>" not in p:
                        errs.append(f"page {n}: instrument {it!r} missing")
            if p.count('class="fam"') != 4:
                errs.append(f"page {n}: {p.count('class=\"fam\"')} family boxes")
        if t == "B" and p.count('class="part"') != PARTS:
            errs.append(f"page {n}: {p.count('class=\"part\"')} timeline parts, expected {PARTS}")
        if t == "C" and (p.count("Recording 1") != 1 or p.count("Recording 2") != 1):
            errs.append(f"page {n}: recording columns missing")
        if f"Page {n}" not in p:
            errs.append(f"page {n}: footer page number wrong")
        if "PREVIEW" in p:
            errs.append(f"page {n}: watermark in the product")
    if prev.count('class="wm"') != 4:
        errs.append(f"preview.html has {prev.count('class=\"wm\"')} watermarks, expected 4")
    if 'class="wm"' in full:
        errs.append("resource.html carries a watermark")
    return errs


def verify_files():
    errs = []
    from pypdf import PdfReader
    from PIL import Image
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON, os.path.join(TPT, "STYLE.md"), RENDER_JS]:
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
        fonts = pdf_fonts(path)
        for name, emb in fonts:
            if emb != "yes":
                errs.append(f"{os.path.basename(path)}: font {name} not embedded")
        names = " ".join(n for n, _ in fonts).lower().replace(" ", "")
        for fam in ("oswald", "sourcesans3"):
            if fam not in names:
                errs.append(f"{os.path.basename(path)}: {fam} not found in PDF fonts")
    rd = PdfReader(PDF)
    for i, pg in enumerate(rd.pages):
        t = pg.extract_text() or ""
        if len(t.strip()) < 40:
            errs.append(f"PDF page {i + 1} looks blank")
        if "PREVIEW" in t:
            errs.append(f"PDF page {i + 1}: carries a PREVIEW watermark")
    for i, pg in enumerate(PdfReader(PREVIEW_PDF).pages):
        t = pg.extract_text() or ""
        if t.count("PREVIEW") != 1:
            errs.append(f"preview PDF page {i + 1}: PREVIEW appears {t.count('PREVIEW')} times, expected once")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        if Image.open(p).size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000")
    texts = {}
    for h in ("cover", "p1", "p2", "p3"):
        with open(os.path.join(BUILD, h + ".html")) as f:
            texts[h] = f.read()
    for h in ("p1", "p2", "p3"):
        if "swm" not in texts[h]:
            errs.append(f"{h}.html: page shots carry no watermark")
    with open(UPLOAD) as f:
        up = f.read()
    alltxt = " ".join((pg.extract_text() or "") for pg in rd.pages)
    flat = re.sub(r"\s+", " ", alltxt)
    for label, src, pat in (("cover", texts["cover"], f"{NRESP} response pages"), ("cover band", texts["cover"], f"{NRESP} pages"),
                            ("cover band", texts["cover"], f"{NTYPES} page types"), ("preview 1", texts["p1"], f"{NRESP} pages, {NTYPES} page types"),
                            ("preview 3", texts["p3"], f"{TOTAL_PAGES} pages"), ("preview 3", texts["p3"], f"{NRESP} response pages"),
                            ("PDF", flat, f"{NRESP} response pages for any recording"), ("PDF", flat, f"Page {P_TIPS}"),
                            ("UPLOAD.md", up, f"These {NRESP} listening journal pages"), ("UPLOAD.md", up, f"({TOTAL_PAGES} pages, PDF"),
                            ("UPLOAD.md", up, f"THE {NTYPES} PAGE TYPES")):
        if pat not in src:
            errs.append(f"{label}: missing '{pat}'")
    for label, src in (("cover", texts["cover"]), ("p1", texts["p1"]), ("p2", texts["p2"]), ("p3", texts["p3"]), ("UPLOAD.md", up), ("PDF", flat)):
        for m in re.finditer(r"\b(\d+) (?:response |journal )?pages\b", src):
            if m.group(1) not in (str(TOTAL_PAGES), str(NRESP), "4"):
                errs.append(f"{label}: unexpected page count {m.group(0)!r}")
        for m in re.finditer(r"\b(\d+) page types\b", src):
            if m.group(1) != str(NTYPES):
                errs.append(f"{label}: unexpected page-type count {m.group(0)!r}")
    # listing
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m or m.group(1).strip() != LISTING_TITLE or len(LISTING_TITLE) > 80:
        errs.append("UPLOAD.md: title block missing, differs from LISTING_TITLE or longer than 80")
    d = re.search(r"^## 2\. Description\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not d:
        errs.append("UPLOAD.md: description block not found")
    else:
        desc = d.group(1)
        tot = sum(int(x) for x in re.findall(r"\((\d+) pages?\)", desc))
        if tot != TOTAL_PAGES:
            errs.append(f"UPLOAD.md: included page counts add to {tot}, PDF has {TOTAL_PAGES}")
        if "Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this." not in desc or \
                "Follow the Hudson Beat store for new music resources every week." not in desc:
            errs.append("UPLOAD.md: standard closing lines missing")
        if "bundle" in desc.lower():
            errs.append("UPLOAD.md: bundle claim present but no bundle exists")
        if not desc.lower().startswith("want students to listen"):
            errs.append("UPLOAD.md: description should open with the teacher's problem")
    for need in (f"${PRICE}", f"{TOTAL_PAGES} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    with open(TPT_JSON) as f:
        tj = json.load(f)
    tags, subs = set(load_json("TAG-OPTIONS.json")["options"]), set(load_json("SUBJECT-OPTIONS.json"))
    if not 1 <= len(tj["tags"]) <= 6 or any(t not in tags for t in tj["tags"]):
        errs.append(f"tpt.json tags invalid: {tj['tags']}")
    if not 1 <= len(tj["subjects"]) <= 3 or any(s not in subs for s in tj["subjects"]):
        errs.append(f"tpt.json subjects invalid: {tj['subjects']}")
    if not 1 <= len(tj["grades"]) <= 4:
        errs.append("tpt.json grades must be 1-4")
    if tj.get("pages") != TOTAL_PAGES or tj["price"] != PRICE or tj["license_price"] != PRICE:
        errs.append("tpt.json pages or price mismatch")
    for slot, fn in tj["files"].items():
        if not os.path.exists(os.path.join(HERE, fn)):
            errs.append(f"tpt.json file {slot}: {fn} missing")
    for fl in ("release", "uploaded"):
        if os.path.exists(os.path.join(HERE, fl)):
            errs.append(f"{fl} exists: not written by the builder")
    with open(os.path.join(BUILD, "resource.html")) as f:
        alltext = flat + " " + up + " " + f.read()
    for pat in (r"\bAI\b", r"artificial", r"digital and", r"help of", r"hand-?checked", r"handmade", r"hand-?made", r"classroom-?tested"):
        mm = re.search(pat, alltext, 0 if pat == r"\bAI\b" else re.I)
        if mm:
            errs.append(f"forbidden wording {mm.group(0)!r} found")
    low = alltext.lower()
    for word in ("christmas", "hanukkah", "santa", "winter", "snow", "december", "beethoven", "mozart", "bach", "vivaldi", "youtube", "spotify", "tchaikovsky", "peter and the wolf"):
        if word in low:
            errs.append(f"text mentions '{word}' (must be evergreen and name no piece)")
    # images are not drawn: no <img>, no <image> in the product
    with open(os.path.join(BUILD, "resource.html")) as f:
        if re.search(r"<img\b|<image\b", f.read()):
            errs.append("resource.html contains a picture")
    if os.path.exists(os.path.join(HERE, "art")) and not os.path.exists(os.path.join(HERE, "art", "hero.png")):
        errs.append("art folder without hero.png")
    return errs


def check():
    errs = verify_data()
    if not os.path.exists(os.path.join(BUILD, "resource.html")):
        sys.exit("run gen.py first")
    errs += verify_html()
    errs += verify_files()
    oe, npg = overflow_check()
    errs += oe
    errs += box_check()
    errs += square_check()
    errs += footer_errors(PDF)
    errs += raster_errors(PDF, "PDF")
    errs += raster_errors(PREVIEW_PDF, "preview PDF")
    for p, lab in [(COVER_PNG, "cover.png")] + [(q, os.path.basename(q)) for q in PREVIEW_PNGS]:
        errs += edge_errors(p, lab)
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        sys.exit(1)
    print(f"CHECK OK: {NRESP} response pages = {NTYPES} types x 2 levels x 2 sound lists, every instrument name and mood bank present, {PARTS} timeline parts per type B page; "
          f"no page overflows ({npg} pages), every box holds its content, footer and margins; PDF {TOTAL_PAGES} Letter pages, preview 4 with one watermark each, fonts embedded; "
          f"images 2000x2000 with clear edges; counts agree across cover, previews, teacher pages and UPLOAD.md; no pictures, no recording named, no AI wording; tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
