#!/usr/bin/env python3
"""Carnival of the Animals Listening Map Unit (TpT 173): build the resource and verify it.

    python3 gen.py            build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --lowres   same, square images at scale 1 (self-check only; --check rejects them)
    python3 gen.py --check    verify data, keys (read back from the PDF), page references, fonts, images, layout and files

Eight movements of Saint-Saens' The Carnival of the Animals, each with a listening map (an abstract line-and-shape map that is drawn in code
from six stops of pitch, loudness and note shape) and a response page. No animals or instruments are drawn: the pictures are lines, shapes
and words. Facts are in SOURCES.md. The map contours are suggested shapes for the character of each movement, not a transcription of any
recording; the teacher notes say so. Every answer on the keys is computed from the data below and read back from the PDF by --check.
"""
import hashlib
import json
import math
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
HERO_SHA = "4ba81ae86431685cfd6129abc8453865e63ad8df6349c8c09d7611c198e2e3c1"

SLUG = "carnival-of-the-animals-listening-map-unit"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#C46A00"          # marigold orange: not used by the covers 164-172 (violet, cerulean, forest, grass, fuchsia, teal, wave blue, indigo, coffee)
TITLE = "Carnival of the Animals"
LISTING_TITLE = "Carnival of the Animals Listening Map Unit | Saint-Saens | Grades 2-5"
PRICE = "6.00"
LOW_RES = "--lowres" in sys.argv
SW = 1.8
BANNED = ("christmas", "xmas", "santa", "hanukkah", "chanukah", "kwanzaa", "halloween", "thanksgiving", "easter", "holiday",
          "advent", "nativity", "valentine", "youtube", "spotify", "netflix", "pandora", "classroom-tested", "tested in")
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





def svgv(vw, vh, body, w, h):
    """SVG with its own view box (vw x vh), scaled uniformly to fit inside w x h points."""
    sc = min(w / vw, h / vh)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{vw * sc:.1f}pt" height="{vh * sc:.1f}pt" viewBox="0 0 {vw} {vh}" '
            f'style="display:block;margin:0 auto">{body}</svg>')



def ln(x1, y1, x2, y2, w=SW, col="#000", dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"{d}/>'


def path(d, w=SW, col="#000", fill="none", dash=None, extra=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{da} {extra}/>'


def rect(x, y, w, h, rx=3, fill="#fff", sw=SW, col="#000", extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'


def circle(cx, cy, r, fill="#fff", sw=SW, col="#000"):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{col}" stroke-width="{sw}"/>'


def ellipse(cx, cy, rx, ry, fill="none", sw=SW, col="#000", dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" stroke="{col}" stroke-width="{sw}"{da}/>'



SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 30px; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; }
.sq .band em { font-style: normal; color: #fff; opacity: .55; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; overflow: hidden; }
.shot img { display: block; width: 100%; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 16px; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 18px; }
.pill { border: 2px solid #000; border-radius: 30px; padding: 6px 22px; font-family: Oswald; font-weight: 500; font-size: 24px; letter-spacing: .06em; text-transform: uppercase; white-space: nowrap; }
.rib { position: absolute; background: #000; color: #fff; font-family: Oswald; font-weight: 700; text-transform: uppercase; letter-spacing: .04em; text-align: center; white-space: nowrap; padding: 6px 12px 8px; border-radius: 4px; }
.tg { display: grid; grid-template-columns: repeat(4, 196px); gap: 20px 26px; }
.sq .ser { position: absolute; left: 48px; right: 48px; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; letter-spacing: .14em; text-transform: uppercase; font-size: 21px; padding: 9px 0 11px; border-radius: 6px; }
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


def shot(src, w):
    return f'<div class="shot" style="width:{w}px"><img src="{src}"></div>'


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
      const BOX = '.drawbox, .two, .kvg, .box, .top, .doc table, .doc p, .doc ul, .doc ol, .trow, .sorti, .stc, .wcard, .tkt, .vstrip, .diag, .pair, .meta, .steps, table.t, .wall, .stp, .sortg';
      const FILL = '.trow, .sorti, .stc, .wcard, .tkt, .vstrip, .diag, .pair, .drawbox, .kvg, .keyh, .box, .meta, .steps, table, .ln2, .fl, .tix2, .wall, .stp, .sortg, .part2, .how, .cut, .sc2, p, ul, ol, h2';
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
        pg.querySelectorAll('.box, .tkt, .stc, .wcard, .sorti, .trow, .drawbox, .vstrip > div').forEach(bx => {
          if (bx.scrollWidth > bx.clientWidth + 1 || bx.scrollHeight > bx.clientHeight + 1) res.push(`page ${i + 1}: content overflows a ${bx.className} box`);
          const br = bx.getBoundingClientRect();
          bx.querySelectorAll(':scope > *').forEach(ch => { const r = ch.getBoundingClientRect(); if (r.height && (r.bottom > br.bottom + 0.5 || r.right > br.right + 0.5)) res.push(`page ${i + 1}: a child spills out of a ${bx.className} box`); });
        });
        // svg drawings: nothing may touch or leave its own view box
        pg.querySelectorAll('svg').forEach(sv => {
          const vb = sv.viewBox && sv.viewBox.baseVal; if (!vb || !vb.width || vb.width <= 20) return;
          let bb; try { bb = sv.getBBox(); } catch (e) { return; }
          if (bb.x < vb.x + 0.2 || bb.y < vb.y + 0.2 || bb.x + bb.width > vb.x + vb.width - 0.2 || bb.y + bb.height > vb.y + vb.height - 0.2)
            res.push(`page ${i + 1}: a drawing touches or leaves its view box (bbox ${bb.x.toFixed(1)},${bb.y.toFixed(1)} ${bb.width.toFixed(1)}x${bb.height.toFixed(1)} in ${vb.width}x${vb.height})`);
        });
        let maxb = 0;
        pg.querySelectorAll('*').forEach(el => { if (skip(el)) return; const r = el.getBoundingClientRect(); if (r.height > 0 && r.width > 0 && ((el.children.length === 0 && ((el.textContent || '').trim() || el.matches('svg, img'))) || el.matches(FILL))) maxb = Math.max(maxb, r.bottom); });
        if (i > 0 && ftop - maxb > 105) res.push(`page ${i + 1}: blank band of ${(ftop - maxb).toFixed(0)}px above the footer (over 10% of the page)`);
        // watermark must not run over answer boxes
        pg.querySelectorAll('.wm').forEach(w => {
          const wr = w.getBoundingClientRect();
          const cx = wr.left + wr.width / 2, cy = wr.top + wr.height / 2;
          const ww = w.offsetWidth, hh = w.offsetHeight * 0.74, th = -38 * Math.PI / 180;
          let hits = 0;
          pg.querySelectorAll('.ab').forEach(e => {
            const r = e.getBoundingClientRect(); if (!r.width) return;
            let hit = false;
            for (let a = 0; a <= 4 && !hit; a++) for (let c = 0; c <= 2 && !hit; c++) {
              const dx = r.left + r.width * a / 4 - cx, dy = r.top + r.height * c / 2 - cy;
              const lx = dx * Math.cos(-th) - dy * Math.sin(-th), ly = dx * Math.sin(-th) + dy * Math.cos(-th);
              if (Math.abs(lx) < ww / 2 && Math.abs(ly) < hh / 2) hit = true;
            }
            if (hit) hits++;
          });
          if (hits) res.push(`page ${i + 1}: the PREVIEW watermark runs over ${hits} answer box(es)`);
        });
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
          if (r.top < sr.top + 20) res.push(`square ${i + 1}: a page shot is too close to the top edge`);
        });
        for (let a = 0; a < shots.length; a++) for (let c = a + 1; c < shots.length; c++) if (shots[a].right + 8 + 8 > shots[c].left && shots[a].left < shots[c].left && shots[a].bottom > shots[c].top) res.push(`square ${i + 1}: page shots lack a gutter`);
        sq.querySelectorAll('.lbl, .lbl span, .pill, .sub, .hd, .tg, .gtl').forEach(el => {
          const r = el.getBoundingClientRect();
          if (r.bottom > btop - 8) res.push(`square ${i + 1}: ${el.className} "${el.textContent.trim().slice(0, 24)}" within 8px of the band`);
          if (r.left < sr.left + 24 || r.right > sr.right - 24) res.push(`square ${i + 1}: text "${el.textContent.trim().slice(0, 24)}" too close to the side edge`);
        });
        sq.querySelectorAll('img').forEach(im => { if (!im.complete || im.naturalWidth === 0) res.push(`square ${i + 1}: an image did not load`); });
        // cover: nothing may overlap anything else (hero card, page mock-up, ribbons, title, bars)
        const parts = [...sq.querySelectorAll('.herocard, .rib, .shot, .ser, .hd')].map(e => [e, e.getBoundingClientRect()]);
        if (sq.querySelector('.herocard')) {
          for (let a = 0; a < parts.length; a++) for (let c = a + 1; c < parts.length; c++) {
            const A = parts[a][1], B = parts[c][1];
            if (A.left < B.right && B.left < A.right && A.top < B.bottom && B.top < A.bottom)
              res.push(`square ${i + 1}: ${parts[a][0].className.split(' ')[0]} overlaps ${parts[c][0].className.split(' ')[0]}`);
          }
          sq.querySelectorAll('.rib').forEach(e => { const r = e.getBoundingClientRect(); if (e.scrollWidth > e.clientWidth + 1) res.push(`square ${i + 1}: a ribbon overflows`); if (r.right > sr.right - 24) res.push(`square ${i + 1}: ribbon too close to the edge`); });
          const hc = sq.querySelector('.herocard').getBoundingClientRect();
          if (hc.height < 0.6 * sr.height - 1) res.push(`square ${i + 1}: hero box is under 60% of the height`);
          const big = sq.querySelector('.hd'); if (big && parseFloat(getComputedStyle(big).fontSize) < 0.12 * sr.height) res.push(`square ${i + 1}: big title line under 12% of the height`);
        }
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


def verify_layout():
    js = write("layout.js", LAYOUT_JS.replace("bb.x < vb.x + 0.2 || bb.y < vb.y + 0.2 || bb.x + bb.width > vb.x + vb.width - 0.2 || bb.y + bb.height > vb.y + vb.height - 0.2",
                                              "bb.x < vb.x + 1.6 || bb.y < vb.y + 1.6 || bb.x + bb.width > vb.x + vb.width - 1.6 || bb.y + bb.height > vb.y + vb.height - 1.6"))
    files = [os.path.join(BUILD, x) for x in ("resource.html", "preview.html", "wmall.html", "cover.html", "p1.html", "p2.html", "p3.html")]
    if not all(os.path.exists(x) for x in files):
        return ["build html missing: run gen.py first"]
    r = subprocess.run(["node", js, *files], capture_output=True, text=True, env=node_env())
    if r.returncode != 0:
        return [f"layout script failed: {r.stderr[-300:]}"]
    res = json.loads(r.stdout.strip().splitlines()[-1])
    # the watermark-only builds repeat the page-level checks of resource.html: keep one copy of each message
    seen, out = set(), []
    for x in res:
        key = x.split(": ", 1)[1]
        if key in seen and not x.startswith(("preview.html", "wmall.html")):
            continue
        seen.add(key)
        out.append(x)
    return out


GRAMMAR_OK_PLURAL = {"is", "as", "has", "was", "this", "its", "does", "us", "plus", "class", "pass", "glass", "across", "less", "yes", "focus", "bus"}
A_BEFORE_VOWEL_OK = {"unit", "use", "used", "user", "one", "once", "uniform", "united", "universal", "usual", "usually", "useful"}
AN_BEFORE_CONS_OK = {"hour", "honest", "ngss", "mp3", "fm"}


def grammar_errors(text, where, prose=True):
    errs = []
    t = re.sub(r"\s+", " ", text)
    for m in re.finditer(r"(?<![\w.])1 ([A-Za-z]+s)\b", t):
        if m.group(1).lower() not in GRAMMAR_OK_PLURAL:
            errs.append(f"{where}: number agreement '1 {m.group(1)}'")
    for m in re.finditer(r"\b0 ([A-Za-z]+)\b", t):
        if not m.group(1).lower().endswith("s") and m.group(1).lower() not in ("of", "to"):
            errs.append(f"{where}: number agreement '0 {m.group(1)}'")
    for m in re.finditer(r"\b[2-9]\d* ([a-z]+)\b", t):
        w = m.group(1)
        if w in ("minute", "step", "lesson", "page", "piece", "pair", "ruler", "band", "cup", "tube", "bowl"):
            errs.append(f"{where}: number agreement '{m.group(0)}'")
    for m in (re.finditer(r"\b[Aa] ([aeiouAEIOU]\w*)", t) if prose else []):
        if m.group(1).lower() not in A_BEFORE_VOWEL_OK:
            errs.append(f"{where}: article 'a {m.group(1)}'")
    for m in (re.finditer(r"\b[Aa]n ([^aeiouAEIOU\W]\w*)", t) if prose else []):
        if m.group(1).lower() not in AN_BEFORE_CONS_OK:
            errs.append(f"{where}: article 'an {m.group(1)}'")
    for pat, lab in ((r"\s,", "space before comma"), (r"\.\.(?!\.)", "double period"), (r"\b(\w+) \1\b", "repeated word")):
        if not prose and lab == "repeated word":
            continue
        for m in re.finditer(pat, t):
            if lab == "repeated word" and m.group(1).lower() in ("that", "had", "very", "ha", "yes", "no", "bye"):
                continue
            errs.append(f"{where}: {lab} near '{t[max(0, m.start() - 15):m.end() + 15]}'")
    return errs




# ================================================================ DATA
# Stops: 6 per map. pitch 1 (low) .. 5 (high); dyn 1 (soft) .. 4 (loud); shape c = circle (smooth, long), t = triangle (short, bouncy), s = square (heavy, steady).
SHAPE_NAME = {"c": "circle", "t": "triangle", "s": "square"}
SHAPE_MEAN = {"c": "smooth, long notes", "t": "short, bouncy notes", "s": "heavy, steady steps"}

ALL14 = [
    ("Introduction and Royal March of the Lion", "a lion", "lion"), ("Hens and Roosters", "hens and roosters", "hens"),
    ("Wild Donkeys (Swift Animals)", "wild donkeys", "donkeys"), ("Tortoises", "tortoises", "tortoises"),
    ("The Elephant", "an elephant", "elephant"), ("Kangaroos", "kangaroos", "kangaroos"), ("Aquarium", "fish in a tank", "aquarium"),
    ("Characters with Long Ears", "long-eared characters", None), ("The Cuckoo in the Depths of the Woods", "a cuckoo bird", None),
    ("Aviary", "birds in an aviary", None), ("Pianists", "pianists practicing", None), ("Fossils", "fossils", None),
    ("The Swan", "a swan", "swan"), ("Finale", "the carnival comes to a close", None)]

MOVES = [
    dict(key="lion", num=1, name="Introduction and Royal March of the Lion", short="Royal March of the Lion", about="The suite opens with a trembling sound in the pianos and a stately march for the king of the animals.",
         listen=["The pianos begin with a trembling sound, then a stately march tune enters in the strings.",
                 "Low runs in the pianos sound like a roar. Are they high or low?", "The march keeps a steady beat. Can you step it with your finger?"],
         p=[2, 2, 3, 2, 2, 2], d=[2, 3, 3, 4, 3, 2], sh="ssssss", contour="flat",
         qs=[("This movement is a:", ["march", "lullaby", "waltz"], 0), ("The roaring runs in the pianos sound:", ["high", "low"], 1),
             ("Which symbol fits the steady, heavy steps?", ["circle", "triangle", "square"], 2)],
         sample="Heavy steady steps (square); a low roar; a march beat. Accept any reasoned answer.", words="march, steady, low, loud, heavy"),
    dict(key="hens", num=2, name="Hens and Roosters", short="Hens and Roosters", about="Pecking and strutting music: a clucking tune, a clarinet solo and a very fast, crowing flourish from the pianos.",
         listen=["A pecking, clucking tune bounces along in short notes.", "A clarinet plays a solo. Is it smooth or bouncy?",
                 "The pianos play a very fast flourish that suggests a rooster's crow."],
         p=[4, 3, 5, 3, 4, 3], d=[2, 3, 2, 3, 4, 2], sh="tttttt", contour="zigzag",
         qs=[("The pecking notes are:", ["short", "long"], 0), ("The speed of the pecking is:", ["slow", "fast"], 1),
             ("Which symbol fits the short, bouncy notes?", ["circle", "triangle", "square"], 1)],
         sample="Short pecking notes; fast; zigzag line because the tune jumps up and down.", words="short, bouncy, fast, high, zigzag"),
    dict(key="donkeys", num=3, name="Wild Donkeys (Swift Animals)", short="Wild Donkeys", about="Two pianos race up and down the keyboard. Some editions call this movement Swift Animals.",
         listen=["Two pianos play nonstop fast notes, an octave apart.", "The notes run up and down again and again.", "Does the speed ever slow down? Listen for it."],
         p=[2, 5, 1, 4, 2, 5], d=[3, 3, 4, 3, 3, 3], sh="tttttt", contour="zigzag",
         qs=[("The speed is:", ["slow", "medium", "very fast"], 2), ("The notes mostly:", ["stay on one note", "run up and down"], 1),
             ("Which symbol fits the fast, short notes?", ["circle", "triangle", "square"], 1)],
         sample="Very fast, up and down, like running. Zigzag line.", words="fast, racing, up, down, zigzag"),
    dict(key="tortoises", num=4, name="Tortoises", short="Tortoises", about="A famous fast dance tune is played painfully slowly by the strings over pulsing piano chords.",
         listen=["The piano plays a pulsing, repeated pattern in a high register.", "The strings play a slow, smooth tune: a slowed-down version of a fast dance.",
                 "Is the music faster or slower than a walk? How can you tell?"],
         p=[2, 2, 3, 2, 2, 2], d=[1, 2, 3, 2, 2, 1], sh="cccccc", contour="flat",
         qs=[("The speed is:", ["slow", "medium", "fast"], 0), ("The famous dance tune is played:", ["faster than usual", "slower than usual"], 1),
             ("Which symbol fits the smooth, long notes?", ["circle", "triangle", "square"], 0)],
         sample="Very slow and smooth; the line stays low and flat like a slow walk. Circle.", words="slow, smooth, long, flat, steady"),
    dict(key="elephant", num=5, name="The Elephant", short="The Elephant", about="A big, low tune in the double bass, the biggest string instrument, over a waltz-like piano part.",
         listen=["The double bass carries the tune. Is that sound high or low?", "The piano plays a waltz-like rocking pattern: ONE-two-three, ONE-two-three.",
                 "The tune is borrowed from two famous pieces and moved down low for a joke."],
         p=[1, 1, 2, 1, 1, 1], d=[3, 3, 4, 3, 2, 3], sh="ssssss", contour="flat",
         qs=[("The tune is played by a:", ["high sound", "low sound"], 1), ("The piano part feels like a:", ["march", "waltz"], 1),
             ("Which symbol fits the heavy, low steps?", ["circle", "triangle", "square"], 2)],
         sample="Low and heavy, a clumsy waltz (ONE-two-three). Square.", words="low, heavy, waltz, big, rocking"),
    dict(key="kangaroos", num=6, name="Kangaroos", short="Kangaroos", about="Hopping chords in two pianos. As the hops go up they get faster and louder; coming down they get slower and softer.",
         listen=["Short hopping chords, each one with a quick bounce before it.", "The hops climb higher: they get faster and louder.",
                 "Then the hops come down: they get slower and softer."],
         p=[1, 2, 4, 5, 3, 2], d=[1, 2, 3, 4, 3, 2], sh="tttttt", contour="arch",
         qs=[("The chords sound like:", ["hopping", "gliding"], 0), ("As the hops go up they get:", ["louder and faster", "softer and slower"], 0),
             ("Which symbol fits the short hops?", ["circle", "triangle", "square"], 1)],
         sample="Hops that climb and then come back down; louder and faster going up. Arch shape.", words="hop, short, louder, softer, arch"),
    dict(key="aquarium", num=7, name="Aquarium", short="Aquarium", about="Soft, shimmering music for a dimly lit fish tank: a flute tune above sparkling runs in the pianos.",
         listen=["Sparkling runs of notes in the pianos slide up and down like water.", "A gentle flute tune floats on top.",
                 "A glass harmonica is the special sound; many recordings use a glockenspiel or celesta instead."],
         p=[3, 4, 3, 5, 3, 4], d=[1, 1, 2, 1, 1, 1], sh="cccccc", contour="zigzag",
         qs=[("The sound is:", ["sparkly and watery", "heavy and stomping"], 0), ("The runs of notes are:", ["smooth", "choppy"], 0),
             ("Which symbol fits the smooth notes?", ["circle", "triangle", "square"], 0)],
         sample="Soft and sparkly, like light on water; smooth runs. Circle, small.", words="soft, sparkly, smooth, high, watery"),
    dict(key="swan", num=13, name="The Swan", short="The Swan", about="One of the best-known melodies ever written for the cello, floating over rippling piano music.",
         listen=["A solo cello plays one long, smooth melody.", "The pianos ripple underneath like water.", "Does the melody stay in one place or rise and fall?"],
         p=[2, 3, 4, 5, 3, 2], d=[1, 2, 2, 3, 2, 1], sh="cccccc", contour="arch",
         qs=[("The tune is played by:", ["a solo cello", "a trumpet"], 0), ("The speed is:", ["slow", "fast"], 0),
             ("Which symbol fits the smooth, long notes?", ["circle", "triangle", "square"], 0)],
         sample="Slow, smooth and gliding; the line rises then falls in one big arch. Circle.", words="slow, smooth, gliding, long, arch"),
]
for m in MOVES:
    m["page"] = None
CHOSEN = {m["num"] for m in MOVES}

QUIZ_MAP = dict(p=[1, 2, 3, 5, 3, 1], d=[1, 2, 3, 2, 3, 4], sh="cttcts")
VOCAB = [("tempo", "how fast or slow the music goes"), ("dynamics", "how loud or soft the music is"), ("pitch", "how high or low a sound is"),
         ("melody", "the tune you could hum"), ("rhythm", "the pattern of long and short sounds"), ("composer", "the person who writes the music"),
         ("movement", "one part of a long piece of music"), ("listening map", "a drawing of the music's pitch, loudness and shape")]


def classify(p):
    if max(p) - min(p) <= 1:
        return "flat"
    dirs = [1 if b > a else -1 for a, b in zip(p, p[1:]) if b != a]
    changes = sum(1 for a, b in zip(dirs, dirs[1:]) if a != b)
    if changes >= 3:
        return "zigzag"
    if changes == 1 and dirs[0] == 1:
        return "arch"
    return "other"


def loudest(d):
    return d.index(max(d)) + 1


def response_items(m):
    items = [(t, ch, ch[a]) for t, ch, a in m["qs"]]
    items.append(("Look at your map. Which stop has the loudest (biggest) shape?", ["1", "2", "3", "4", "5", "6"], str(loudest(m["d"]))))
    items.append(("The line on the map is mostly:", ["flat", "an arch", "a zigzag"], {"flat": "flat", "arch": "an arch", "zigzag": "a zigzag"}[classify(m["p"])]))
    return items


def quiz_items():
    A = ["Saint-Saëns", "Beethoven", "Mozart"]
    q = [("Who composed The Carnival of the Animals?", ["Saint-Saëns", "Beethoven", "Mozart"], 0),
         ("In what year did he write it?", ["1786", "1886", "1986"], 1),
         ("How many movements does the whole suite have?", ["4", "14", "40"], 1),
         ("Tempo means how ___ the music is.", ["fast or slow", "loud or soft", "high or low"], 0),
         ("Dynamics means how ___ the music is.", ["fast or slow", "loud or soft", "high or low"], 1),
         ("Pitch means how ___ a sound is.", ["fast or slow", "loud or soft", "high or low"], 2),
         ("Which movement is slow, smooth and low on the map?", ["Kangaroos", "Tortoises", "Wild Donkeys"], 1),
         ("In which movement does the double bass, a very low string instrument, play the tune?", ["The Elephant", "Hens and Roosters", "Aquarium"], 0),
         ("Which movement has a solo cello melody?", ["Aquarium", "Kangaroos", "The Swan"], 2),
         ("In which movement do the hops get louder and faster going up?", ["Kangaroos", "Tortoises", "The Swan"], 0),
         ("On a listening map, a big shape means the music is:", ["loud", "soft", "slow"], 0),
         ("On a listening map, a triangle means notes that are:", ["smooth and long", "short and bouncy", "heavy and steady"], 1)]
    qm = QUIZ_MAP
    q.append(("Look at the map on this page. Which stop is the loudest?", ["1", "2", "3", "4", "5", "6"], loudest(qm["d"]) - 1))
    q.append(("The line on that map is:", ["flat", "an arch", "a zigzag"], {"flat": 0, "arch": 1, "zigzag": 2}[classify(qm["p"])]))
    return q


# ================================================================ MAP DRAWING
def shape_svg(kind, x, y, r, fill="#fff", sw=2.2):
    if kind == "c":
        return circle(x, y, r, fill, sw)
    if kind == "t":
        pts = f"{x:.1f},{y - r:.1f} {x + .95 * r:.1f},{y + .6 * r:.1f} {x - .95 * r:.1f},{y + .6 * r:.1f}"
        return f'<polygon points="{pts}" fill="{fill}" stroke="#000" stroke-width="{sw}" stroke-linejoin="round"/>'
    h = .84 * r
    return rect(x - h, y - h, 2 * h, 2 * h, 2, fill, sw)


def radius(d):
    return 5.5 + 3 * d


def smooth_path(pts):
    ext = [pts[0]] + pts + [pts[-1]]
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d


def map_svg(p=None, d=None, sh=None, w=520, h=250, blank=False):
    ytop, ybot = 42, h - 58
    gx0, gx1 = 60, w - 8
    lv = lambda L: ytop + (5 - L) * (ybot - ytop) / 4
    sx = lambda i: 98 + i * (w - 98 - 56) / 5
    b = []
    for L in range(1, 6):
        b.append(ln(gx0, lv(L), gx1, lv(L), .7, "#b5b5b5"))
    for L, word in ((5, "HIGH"), (3, "MIDDLE"), (1, "LOW")):
        b.append(text(54, lv(L) + 4, word, 10.5, 500, anchor="end"))
    row = h - 20
    for i in range(6):
        b.append(ln(sx(i), ytop - 14, sx(i), row - 11, .8, "#999", "2 3"))
    if not blank:
        pts = [(sx(i), lv(p[i])) for i in range(6)]
        pts = [(pts[0][0] - 30, pts[0][1])] + pts + [(pts[-1][0] + 34, pts[-1][1])]
        pd = smooth_path(pts)
        b.append(path(pd, 9, ACCENT, extra='stroke-opacity=".28"'))
        b.append(path(pd, 3, "#000"))
        ex, ey = pts[-1]
        ang = math.atan2(pts[-1][1] - pts[-2][1], pts[-1][0] - pts[-2][0])
        a1, a2 = ang + 2.6, ang - 2.6
        b.append(path(f"M{ex + 9 * math.cos(a1):.1f},{ey + 9 * math.sin(a1):.1f} L{ex:.1f},{ey:.1f} L{ex + 9 * math.cos(a2):.1f},{ey + 9 * math.sin(a2):.1f}", 3, "#000"))
        for i in range(6):
            b.append(shape_svg(sh[i], sx(i), lv(p[i]), radius(d[i])))
    for i in range(6):
        b.append(circle(sx(i), row, 9.5, "#000", 0))
        b.append(text(sx(i), row + 4.4, str(i + 1), 12.5, 700, fill="#fff"))
    b.append(text(gx0 - 4, 17, "START", 10.5, 500, anchor="start"))
    return svg(w, h, "".join(b))


def sym(kind, r=9):
    sz = 2 * r + 14
    c = sz / 2
    if kind == "big":
        return svg(sz, sz, circle(c, c, r, "#fff", 2), "display:inline-block;vertical-align:middle")
    if kind == "small":
        return svg(sz, sz, circle(c, c, r * .5, "#fff", 2), "display:inline-block;vertical-align:middle")
    return svg(sz, sz, shape_svg(kind, c, c, r), "display:inline-block;vertical-align:middle")


def symbol_strip():
    it = [("c", "smooth, long"), ("t", "short, bouncy"), ("s", "heavy, steady"), ("big", "loud"), ("small", "soft")]
    return ('<div class="symrow">' + "".join(f'<span style="white-space:nowrap">{sym(k, 8)} <b>{lab}</b></span>' for k, lab in it) + '</div>')


# ================================================================ PLAN
PLAN = ["cover", "notes", "rec", "over", "sym"]
for m in MOVES:
    PLAN += [f"m{m['num']}a", f"m{m['num']}b"]
PLAN += ["blank", "q1", "q2", "key1", "key2", "terms"]
IX = {k: i + 1 for i, k in enumerate(PLAN)}
TOTAL = len(PLAN)
MOVE_BY_NUM = {m["num"]: m for m in MOVES}


def pg(k):
    return f"page {IX[k]}"


PAGE_NAMES = {"notes": "Teacher notes", "rec": "Finding a recording", "over": "All 14 movements", "sym": "Symbols and words", "blank": "Make your own map",
              "q1": "Quiz, part 1", "q2": "Quiz, part 2"}
for m in MOVES:
    PAGE_NAMES[f"m{m['num']}a"] = f"{m['short']}: map"
    PAGE_NAMES[f"m{m['num']}b"] = f"{m['short']}: response"
PREVIEW_PICKS = ["notes", "sym", "m6a", "m4b"]
SHOTS1 = ["m6a"]
SHOTS2 = ["m4a", "m4b", "blank"]
SHOTS3 = ["notes", "rec", "over", "sym", "m1a", "m7b", "q1", "m13a"]
SHOTS3 = ["notes", "rec", "over", "sym", "m1a", "m7b", "blank", "q1"]


def wm(on):
    return '<div class="wm">PREVIEW</div>' if on else ""


CSS_EXTRA = """
.symrow { display: flex; gap: 14pt; justify-content: space-between; align-items: center; border: 1.2pt solid #000; border-radius: 7pt; padding: 4pt 9pt; margin: 6pt 0 0; font-size: 10pt; }
.symrow b { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; letter-spacing: .04em; }
.mapbox { border: 1.4pt solid #000; border-radius: 8pt; padding: 6pt 4pt 2pt; margin-top: 6pt; }
.lk { border: 1.4pt solid #000; border-radius: 8pt; padding: 6pt 11pt 4pt; margin-top: 9pt; }
.lk .k, .qrow .k { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; letter-spacing: .05em; color: ACCENT; }
.lk li { font-size: 12pt; line-height: 1.3; margin-bottom: 3pt; }
.lk ul { margin: 2pt 0 0; padding-left: 16pt; }
.qrow { display: flex; gap: 9pt; align-items: center; margin: 0 0 12pt; font-size: 12.5pt; }
.qrow .qn { flex: 0 0 22pt; height: 22pt; border-radius: 50%; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 12pt; text-align: center; line-height: 22pt; }
.qrow .qt { flex: 1; }
.qrow .qc { flex: 0 0 auto; display: flex; gap: 3pt; }
.qrow .circ { font-size: 12pt; border: 1.3pt solid #999; }
.qrow .circ.num { min-width: 22pt; text-align: center; padding: 0 4pt; }
.about { font-size: 12.5pt; margin: 8pt 0 0; }
.ruled { border-bottom: 1pt solid #000; height: 26pt; }
.sfr { font-size: 12.5pt; margin: 0 0 9pt; }
.wb { font-size: 10.5pt; border: 1.2pt dashed #000; border-radius: 6pt; padding: 3pt 8pt; margin: 3pt 0 6pt; }
.cv2 { align-items: center; justify-content: space-between; padding: 0.55in 0.6in 0.5in; }
.cv2 .card { width: 5.6in; height: 4.4in; border: 2pt solid #000; border-radius: 10pt; background: #fff; position: relative; overflow: hidden; }
.cv2 .card img { position: absolute; left: .3in; top: -.1in; width: 5in; height: 5in; }
.cv2 .card .t1, .cv2 .card .t2 { position: absolute; left: 0; right: 0; text-align: center; font-family: 'Oswald'; }
.cv2 .card .t1 { top: .2in; font-weight: 700; font-size: 18pt; letter-spacing: .06em; text-transform: uppercase; }
.cv2 .card .t2 { bottom: .2in; font-weight: 300; font-size: 14pt; }
.kv { font-size: 12pt; line-height: 1.35; margin: 0 0 9pt; }
.sec + ul li, .sec + p { font-size: 11.5pt; line-height: 1.35; }
.big p, .big li { font-size: 11.6pt !important; line-height: 1.38 !important; margin-bottom: 5pt !important; }
.big table.t { font-size: 11pt; }
.big table.t td { padding: 5pt 6pt; }
.big h2 { font-size: 14pt; margin: 14pt 0 5pt; }
.kv b.n { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 10.5pt; letter-spacing: .02em; }
""".replace("ACCENT", ACCENT)
CSS = CSS + CSS_EXTRA + '.tms p, .tms li { font-size: 11.8pt; line-height: 1.38; margin-bottom: 5pt; } .tms h2 { margin: 12pt 0 4pt; } ' + '.nts p, .nts li { font-size: 10.2pt !important; line-height: 1.3 !important; margin-bottom: 3pt !important; } .nts table.t { font-size: 9.6pt; } .nts table.t td { padding: 3pt 5pt; } .nts h2 { margin: 10pt 0 4pt; font-size: 13pt; }'


# ================================================================ PAGES
def cover_page():
    return (f'<section class="page cover cv2"><div class="store">{BRAND}</div>'
            f'<div class="card"><div class="t1">Listen · Follow · Map</div><img src="../art/hero.png"><div class="t2">Eight movements · maps, responses and a quiz</div></div>'
            f'<div class="ctitle"><div class="a" style="font-size:30pt">{TITLE.upper()}</div>'
            f'<div class="b" style="font-size:60pt">LISTENING MAP UNIT</div>'
            f'<div class="c">Saint-Saëns · public-domain music · grades 2 to 5 · no music reading needed</div></div>'
            f'<div class="cband">Grades 2–5 <em>·</em> 8 movements <em>·</em> {TOTAL} pages <em>·</em> quiz and key included</div></section>')


def tbl_pages():
    rows = [("Cover, teacher notes, finding a recording, all 14 movements, symbols and words", "cover", "sym", "how to teach it, legal recordings, the symbol key and 8 vocabulary words"),
            ("Eight movements, a listening map and a response page each", "m1a", "m13b", "16 student pages, in the order of the suite"),
            ("Make your own listening map", "blank", "blank", "two blank maps for any movement"),
            ("Quiz", "q1", "q2", "14 questions"),
            ("Answer keys", "key1", "key2", "quiz key with scoring; response keys for all 8 movements"),
            ("Terms of use and thank you", "terms", "terms", "")]
    return rows


def prange(a, b):
    return f"page {IX[a]}" if a == b else f"pages {IX[a]}–{IX[b]}"


def notes_page(n):
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{prange(f, l)}</td><td>{u}</td></tr>" for a, f, l, u in tbl_pages())
    plan = [("One", "Symbols and words; Movement 1 (Lion)", "Movement 4 (Tortoises)"), ("Two", "Movement 2 (Hens)", "Movement 3 (Donkeys)"),
            ("Three", "Movement 5 (Elephant)", "Movement 6 (Kangaroos)"), ("Four", "Movement 7 (Aquarium)", "Movement 13 (Swan)"), ("Five", "Make your own map; quiz", "")]
    ptr = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in plan)
    return (f'<section class="page doc big nts"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">Carnival of the Animals Listening Map Unit · grades 2 to 5 · {TOTAL} pages</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2><p>A listening unit for eight of the fourteen movements of <i>The Carnival of the Animals</i>, a humorous suite that Camille Saint-Saëns wrote in February 1886 '
            f'and that was first played at a private concert on 3 March 1886. He did not want it published while he lived: it came out in 1922, the year after he died. '
            f'Students follow a <b>listening map</b>: a line and shapes that show high and low, loud and soft, and smooth or bouncy. They then respond in words and in their own drawing. '
            f'There is no music reading, no singing and no instrument to play.</p>'
            f'<h2>How to use a movement</h2><ol>'
            f'<li><b>Listen once.</b> Eyes closed or looking down. Say only the movement name and the animal.</li>'
            f'<li><b>Follow the map.</b> Hand out the map page. Play the movement again and students trace the line with a finger or pencil. Pause between stops if you need to.</li>'
            f'<li><b>Respond.</b> Use the response page: circle answers, draw a line of their own, and complete the sentence.</li>'
            f'<li>Check with the key on {pg("key2")}. Accept any answer a student can explain with a music word.</li></ol>'
            f'<h2>About the maps</h2><p>Each map has six stops. Height is pitch, size is loudness and shape is how the notes sound. '
            f'<b>The maps are suggested shapes for the character of each movement, not a note-by-note drawing of one recording.</b> '
            f'Recordings differ, so redraw a stop with the class when your recording disagrees: that is good listening. '
            f'“Listen for” boxes name musical events (for example “when the strings enter with the march tune”), not times, because every recording is timed differently.</p>'
            f'<h2>Standards</h2><p>Supports National Core Arts Standards in Music, responding (MU:Re7.1, MU:Re7.2): describing how tempo, dynamics and pitch are used in a piece.</p>'
            f'</div><div>'
            f'<h2>What’s inside</h2><table class="t"><tr><th>Part</th><th>Pages</th><th>Use</th></tr>{trs}</table>'
            f'<h2>Suggested plan: five short sessions</h2><table class="t"><tr><th>#</th><th>Do</th><th>And</th></tr>{ptr}</table>'
            f'<p class="small">Most movements are short, so a map and a response page fit in one session. Quiz questions 1 to 3 ask for the facts on {pg("over")}.</p>'
            f'<h2>Good to know</h2><ul><li>No audio is included. See {pg("rec")} for legal ways to find a public-domain recording.</li>'
            
            f'</ul>'
            f'</div></div><div style="flex:1"></div>{foot(f"Page {n}")}</section>')


def rec_page(n):
    return (f'<section class="page doc big"><div class="rule"><h1>Finding a Recording</h1>'
            f'<div class="l" style="font-size:13pt">The music is public domain · a recording has its own copyright · no audio is included</div></div>'
            f'<p><b>The composition is in the public domain</b> (Saint-Saëns died in 1921; the suite was first published in 1922). <b>A recording of it is a separate work</b> with its own copyright, '
            f'so a new recording by a modern orchestra is usually not free to copy. Use one of these legal routes and check the license shown on the page.</p>'
            f'<table class="t"><tr><th>Where</th><th>What you will find</th><th>Do this</th></tr>'
            f'<tr><td><b>Musopen</b><br>musopen.org</td><td>A library of recordings released into the public domain or under open licenses, plus free scores.</td>'
            f'<td>Search for “Carnival of the Animals”. Read the license on the recording’s page before you play or share it.</td></tr>'
            f'<tr><td><b>Internet Archive</b><br>archive.org</td><td>Audio items uploaded by libraries and users. Licenses vary item by item.</td>'
            f'<td>Search for the title. Look at the license line on each item and use only items that say public domain or an open license.</td></tr>'
            f'<tr><td><b>IMSLP</b><br>imslp.org</td><td>A free score library. The work’s page lists the movements, the date and links to recordings from other sources.</td>'
            f'<td>Use it to check the movement list and the date. Check the copyright notice on any recording it links to.</td></tr></table>'
            f'<div class="cols"><div><h2>Before class</h2><ul>'
            f'<li>Play the whole movement yourself first. Check the volume and whether it matches the “Listen for” box.</li>'
            f'<li>Recordings differ in speed and in some instruments. In <i>Aquarium</i> a glass harmonica is the special sound, but many recordings use a glockenspiel or a celesta instead.</li>'
            f'<li>You can play single movements. You do not need the whole suite.</li>'
            f'<li>Use the copy you downloaded or the page you checked. Your school may have its own rules about media in class.</li></ul></div>'
            f'<div><h2>If you cannot find a free recording</h2><ul>'
            f'<li>Ask your school or public librarian, who may have a licensed recording you can use in class.</li>'
            f'<li>Play a classroom or school-licensed recording you already have for your own students.</li>'
            f'<li>Do not copy a commercial recording to share, and do not post any recording on a public site.</li></ul>'
            f'<h2>Timings</h2><p>This unit gives no times, because every recording has its own speed. Cues name musical events, such as “when the low strings enter”, so they work with any recording.</p></div></div>'
            f'<div class="box" style="margin-top:10pt"><b class="h" style="font-size:12pt">Checklist before you play</b>'
            f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:5pt 14pt;font-size:11.5pt;margin-top:5pt">'
            f'<div>{checkbox()} The recording’s page shows public domain or an open license</div><div>{checkbox()} I played it through once</div>'
            f'<div>{checkbox()} The volume is comfortable</div><div>{checkbox()} I know which part of my recording each movement starts at</div></div></div>'
            f'<div style="flex:1"></div>{foot(f"Page {n}")}</section>')


def over_page(n):
    rows = ""
    for i, (nm, dep, key) in enumerate(ALL14, 1):
        inn = f"map on page {IX[f'm{i}a']}" if i in CHOSEN else ""
        rows += f"<tr><td style='text-align:center'><b>{i}</b></td><td><b>{nm}</b></td><td>{dep}</td><td>{inn}</td></tr>"
    return (f'<section class="page doc big"><div class="rule"><h1>The Whole Suite</h1>'
            f'<div class="l" style="font-size:13pt">The Carnival of the Animals · Camille Saint-Saëns · 1886 · 14 movements</div></div>'
            f'<p>Saint-Saëns called it a “grand zoological fantasy”. It is for a small group of strings, two pianos and a few other instruments, and it is full of musical jokes. '
            f'This unit covers the eight movements marked with a page number; the other six can be used with the blank maps on {pg("blank")}.</p>'
            f'<table class="t"><tr><th>#</th><th>Movement</th><th>The title names</th><th>In this unit</th></tr>{rows}</table>'
            f'<h2>Quick facts</h2><ul><li>Composer: Camille Saint-Saëns (France, 1835–1921). Written: February 1886. First played: a private concert, 3 March 1886.</li>'
            f'<li>He held back publication; it was printed in 1922. Only <i>The Swan</i> was published in his lifetime.</li>'
            f'<li><i>Fossils</i> quotes music from his own <i>Danse macabre</i> as a joke; <i>The Elephant</i> and <i>Tortoises</i> play famous tunes by other composers in a new way.</li></ul>'
            f'<div style="flex:1"></div>{foot(f"Page {n}")}</section>')


def sym_page(n):
    vs = "".join(f"<tr><td><b>{w}</b></td><td>{d}</td></tr>" for w, d in VOCAB)
    ex = "".join(f'<div style="flex:1;text-align:center">{sym(k, 13)}<br><b class="h" style="font-size:12pt">{SHAPE_NAME[k]}</b><br><span style="font-size:10.5pt">{SHAPE_MEAN[k]}</span></div>' for k in "cts")
    lines = [("Rising line", "the music goes up", [1, 2, 3, 4, 5, 5]), ("Falling line", "the music goes down", [5, 4, 3, 2, 1, 1]),
             ("Flat line", "the music stays low or steady", [2, 2, 3, 2, 2, 2]), ("Zigzag line", "the music jumps up and down", [4, 3, 5, 3, 4, 3]),
             ("Arch", "the music climbs, then comes down", [1, 2, 4, 5, 3, 2])]
    mini = ""
    for nm, mean, p in lines:
        mini += (f'<div style="width:96pt;text-align:center">{mini_line(p)}'
                 f'<div class="h" style="font-size:10.5pt;margin-top:2pt">{nm}</div><div style="font-size:9.5pt">{mean}</div></div>')
    return (f'<section class="page doc"><div class="rule"><h1>Symbols and Words</h1>'
            f'<div class="l" style="font-size:13pt">How to read a listening map · used on every map page</div></div>'
            f'<h2>Height, size and shape</h2><div class="cols" style="gap:10pt;margin-bottom:4pt"><div><p style="margin-top:0"><b>Up and down: pitch.</b> The higher the stop, the higher the music. '
            f'<b>Big and small: dynamics.</b> A big shape is loud and a small shape is soft. <b>Shape: how the notes sound.</b></p></div></div>'
            f'<div style="display:flex;gap:8pt;border:1.4pt solid #000;border-radius:8pt;padding:8pt 6pt">{ex}</div>'
            f'<div style="display:flex;gap:8pt;justify-content:center;margin:6pt 0 2pt">'
            f'<div style="text-align:center">{sym("big", 14)}<br><b class="h" style="font-size:11pt">big = loud</b></div><div style="text-align:center">{sym("small", 14)}<br><b class="h" style="font-size:11pt">small = soft</b></div></div>'
            f'<h2>Five line shapes</h2><div style="display:flex;gap:6pt;justify-content:space-between">{mini}</div>'
            f'<h2>Eight listening words</h2><table class="t"><tr><th style="width:1.3in">Word</th><th>Meaning</th></tr>{vs}</table>'
            f'<p style="margin-top:8pt"><b>Tip:</b> when the music gets louder, make the next shape bigger. When it jumps higher, put the next shape higher on the map.</p>'
            f'<div style="flex:1"></div>{foot(f"Page {n}")}</section>')


def mini_line(p):
    w, h = 96, 54
    xs = [10 + i * (w - 20) / 5 for i in range(6)]
    ys = [8 + (5 - L) * (h - 16) / 4 for L in p]
    pts = list(zip(xs, ys))
    body = path(smooth_path(pts), 2.4, "#000") + "".join(circle(x, y, 3.2, "#fff", 1.5) for x, y in pts)
    return svg(w, h, body, "display:block;margin:0 auto;border:1pt solid #999;border-radius:5pt")


def m_head(m, tag, tagsub, n, inner, wmk, name=True):
    return page(f"Movement {m['num']} · {m['short']}", tag, tagsub, inner, n, wmk, name=name)


def map_page(m, n, wmk=False):
    lk = "".join(f"<li>{x}</li>" for x in m["listen"])
    inner = (f'<div class="about"><b>{escape(m["name"])}.</b> {m["about"]}</div>'
             f'<div class="how" style="margin-top:6pt"><b>Listening 1:</b> just listen. <b>Listening 2:</b> follow the line with your finger. <b>Listening 3:</b> trace it with a pencil.</div>'
             f'<div class="mapbox">{map_svg(m["p"], m["d"], m["sh"], h=360)}</div>{symbol_strip()}'
             f'<div class="lk"><div class="k">Listen for</div><ul>{lk}</ul></div>'
             f'<div style="flex:1"></div>')
    return m_head(m, "LISTENING MAP", f"Movement {m['num']} of 14", n, inner, wmk)


def choice_row(i, text_, choices, n_style=False):
    cs = "".join(f'<span class="circ{" num" if n_style else ""}">{c}</span>' for c in choices)
    return f'<div class="qrow"><div class="qn">{i}</div><div class="qt">{text_}</div><div class="qc">{cs}</div></div>'


def resp_page(m, n, wmk=False):
    items = response_items(m)
    rows = "".join(choice_row(i + 1, t, ch, i == 3) for i, (t, ch, a) in enumerate(items))
    inner = (f'<div class="how"><b>{escape(m["name"])}.</b> Listen again, then circle your answers. The map is on {pg(f"m{m["num"]}a")}.</div>'
             f'<div class="part">Circle your answer</div>{rows}'
             f'<div class="part">Draw your own listening line <small>start at the left, show high and low, and make big shapes for loud parts</small></div>'
             f'<div class="mapbox">{map_svg(blank=True, h=225)}</div>'
             f'<div class="part">Tell what you heard</div>'
             f'<div class="wb"><b>Word bank:</b> {m["words"]}, tempo, dynamics, pitch</div>'
             f'<div class="sfr">I heard ______________________________ and it sounded ______________________________.</div>'
             f'<div class="sfr">I know because the music ______________________________________________________.</div>'
             f'<div class="ruled"></div><div style="flex:1"></div>')
    return m_head(m, "RESPONSE", f"Movement {m['num']} of 14", n, inner, wmk)


def blank_page(n, wmk=False):
    inner = (f'<div class="how">Choose any movement of the suite. Listen, then draw the line and shapes you hear. Use the symbols from {pg("sym")}.</div>'
             + "".join(f'<div class="fl"><b>Movement</b><span></span><b>Number</b><span style="flex:0 0 40pt"></span></div><div class="mapbox">{map_svg(blank=True, h=228)}</div>' for _ in range(2))
             + symbol_strip() + '<div style="flex:1"></div>')
    return page("Make your own listening map", "CREATE", "any movement", inner, n, wmk, name=True)


def quiz_page(part, n, wmk=False):
    q = quiz_items()
    lo, hi = (0, 8) if part == 1 else (8, len(q))
    rows = ""
    for i in range(lo, hi):
        t, ch, a = q[i]
        if i == 12:
            rows += f'<div class="mapbox" style="margin:2pt 0 10pt">{map_svg(QUIZ_MAP["p"], QUIZ_MAP["d"], QUIZ_MAP["sh"], h=195)}</div>'
        opts = "".join(f'<span class="circ" style="border-color:#999;font-size:12.5pt">{"ABCDEF"[j]}. {c}</span>' for j, c in enumerate(ch))
        rows += (f'<div style="margin:0 0 {12 if part == 2 else 14}pt"><div class="qrow" style="margin:0 0 6pt"><div class="qn">{i + 1}</div><div class="qt"><b>{t}</b></div></div>'
                 f'<div style="padding-left:32pt;display:flex;gap:8pt;flex-wrap:wrap">{opts}</div></div>')
    inner = ('<div class="how"><b>Circle the best answer.</b> Questions 13 and 14 use the map on this page.</div>' if part == 2
             else '<div class="how"><b>Circle the best answer.</b> Use what you heard and what you learned.</div>')
    inner += rows
    if part == 1:
        inner += ('<div class="part">Bonus <small>not scored</small></div><div class="sfr">Pick one movement. Tell what the music is doing, using a word from page '
                  f'{IX["sym"]}.</div><div class="ruled"></div><div class="ruled"></div><div class="ruled"></div>')
    inner += '<div style="flex:1"></div>'
    return page("Unit quiz", "QUIZ", f"Part {part} of 2", inner, n, wmk, name=True)


def key1_page(n):
    q = quiz_items()
    rows = ["" for _ in q]
    rows = [f'<div class="kv" style="font-size:13.5pt;margin-bottom:17pt"><b class="n">{i + 1}.</b> {"ABCDEF"[a]}) <span class="ans">{ch[a]}</span></div>' for i, (t, ch, a) in enumerate(q)]
    inner = (f'<h2 class="sec" style="margin-top:6pt">Quiz</h2><div class="cols"><div>{"".join(rows[:7])}</div><div>{"".join(rows[7:])}</div></div>'
             f'<h2 class="sec">Scoring</h2><p>One point each, {len(q)} in all. {len(q) - 2} to {len(q)}: ready for any movement. {len(q) - 6} to {len(q) - 3}: replay the symbols page and one map together. '
             f'Fewer than {len(q) - 6}: redo the symbols page and a map in small groups.</p>'
             f'<h2 class="sec">Notes</h2><ul><li>Questions 1 to 3 use the facts on {pg("over")}. Questions 11 and 12 use the symbols on {pg("sym")}.</li>'
             f'<li>Questions 13 and 14 are read straight from the printed map: the loudest stop is the biggest shape; the line shapes are named on {pg("sym")}.</li></ul>'
             f'<h2 class="sec">If many students miss…</h2><ul><li><b>Questions 4 to 6 (tempo, dynamics, pitch):</b> act them out: walk slowly and quickly, whisper and call, hum low and high; then reread {pg("sym")}.</li>'
             f'<li><b>Questions 7 to 10 (movements):</b> replay a short part of each movement and match it to its map.</li>'
             f'<li><b>Questions 11 to 14 (map reading):</b> trace one map together, calling out the shape and size at every stop.</li></ul>'
             f'<div style="flex:1"></div>')
    return page("Quiz answer key", "ANSWER KEY", "teacher copy", inner, n, ak=True)


def key_line(m):
    items = response_items(m)
    return f"{m['num']} · {m['name']} " + " ".join(f"{i + 1}) {a if i != 3 else 'stop ' + a}" for i, (t, c, a) in enumerate(items))


def key2_page(n):
    rows = ""
    for m in MOVES:
        items = response_items(m)
        ans = "".join(f'<span class="ans" style="margin-right:10pt">{i + 1}) {a if i != 3 else "stop " + a}</span>' for i, (t, c, a) in enumerate(items))
        rows += (f'<div class="kv"><b class="n">{m["num"]} · {escape(m["name"])}</b> &nbsp; {ans}<br>'
                 f'<span class="small">Part 3 sample: {m["sample"]}</span></div>')
    return page("Response answer key", "ANSWER KEY", "teacher copy",
                f'<p class="how">Items 1 to 3 describe the music; item 4 and 5 are read from the printed map. Open responses (the drawing and the sentences) are not scored: look for one music word used correctly.</p>{rows}'
                f'<h2 class="sec">Scoring the response pages</h2><ul><li>Items 1 to 5: one point each. Item 6 (the open sentence): one point for a music word used correctly. Six points a page.</li>'
                f'<li>The drawing is not scored. Look for height that matches high and low, bigger shapes for louder parts and a line that moves with the music.</li></ul>'
                f'<h2 class="sec">Common mix-ups</h2><ul><li>Loud and high: students often say a loud sound is high. Hum a low note loudly and a high note softly.</li>'
                f'<li>Fast and high: a fast movement is not always high. Tap a fast low beat.</li></ul>'
                f'<div style="flex:1"></div>', n, ak=True)


def terms_page(n):
    return (f'<section class="page doc tms"><div class="rule"><h1>Terms of Use</h1>'
            f'<div class="l" style="font-size:13pt">Thank you and please rate this resource</div></div>'
            f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use this resource with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Use it with your own students when you have a substitute.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. '
            f'Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public site, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Thank you</h2><p>Thank you for choosing this resource. Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find it. '
            f'Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers.</p>'
            f'<h2>Music notice</h2><p>No audio is included. The Carnival of the Animals (Saint-Saëns, 1886) is in the public domain; a recording of it can have its own copyright, so check the license of any recording you use ({pg("rec")}).</p>'
            f'<h2>Credits and sources</h2><ul><li>Maps, pages, quiz and layouts: original work, {BRAND} by {STORE}. Facts about the suite follow standard references (the Wikipedia article on the work and the IMSLP work page); see the resource listing.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li>'
            f'<li>Cover picture: original art for {BRAND}.</li></ul>'
            f'<div style="flex:1"></div>{foot(f"Page {n}")}</section>')


def render_page(key, watermark=False):
    n = IX[key]
    m = re.fullmatch(r"m(\d+)([ab])", key)
    if m:
        mv = MOVE_BY_NUM[int(m.group(1))]
        return map_page(mv, n, watermark) if m.group(2) == "a" else resp_page(mv, n, watermark)
    return {"cover": cover_page, "notes": lambda: notes_page(n), "rec": lambda: rec_page(n), "over": lambda: over_page(n), "sym": lambda: sym_page(n),
            "blank": lambda: blank_page(n, watermark), "q1": lambda: quiz_page(1, n, watermark), "q2": lambda: quiz_page(2, n, watermark),
            "key1": lambda: key1_page(n), "key2": lambda: key2_page(n), "terms": lambda: terms_page(n)}[key]()


def with_wm(html, on):
    if on and 'class="wm"' not in html:
        return re.sub(r"(<section[^>]*>)", lambda mm: mm.group(1) + wm(True), html, 1)
    return html


# ================================================================ SQUARE IMAGES
CSS = CSS + ".cover .store { margin-bottom: 0; }"
NMOV = len(MOVES)


def cover_square(mock):
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div style="position:absolute;left:40px;top:66px;width:920px;height:628px;background:{ACCENT};border-radius:16px"></div>'
        f'<div class="herocard" style="position:absolute;left:58px;top:78px;width:604px;height:600px;background:#fff;border-radius:12px;border:3px solid #000">'
        f'<img src="../art/hero.png" style="position:absolute;left:0;top:-6px;width:598px;height:598px;display:block">'
        f'<div style="position:absolute;left:0;right:0;top:22px;text-align:center;font-family:Oswald;font-weight:700;font-size:36px;letter-spacing:.05em;text-transform:uppercase">'
        f'Listen · Follow · Map</div>'
        f'<div style="position:absolute;left:0;right:0;bottom:22px;text-align:center;font-family:Oswald;font-weight:300;font-size:25px;letter-spacing:.03em">'
        f'High and low · loud and soft · smooth and bouncy</div></div>'
        f'<div class="shot" style="position:absolute;left:716px;top:96px;width:196px;transform:rotate(3deg);box-shadow:5px 5px 0 #000"><img src="{mock}"></div>'
        f'<div class="rib" style="box-sizing:border-box;left:690px;top:404px;font-size:38px;width:252px;white-space:normal;line-height:1.02;padding:10px 10px 12px">{NMOV} listening maps</div>'
        f'<div class="rib" style="box-sizing:border-box;left:690px;top:552px;font-size:34px;width:252px;white-space:normal;line-height:1.02;padding:10px 10px 12px;background:#fff;color:#000;border:3px solid #000">Answer keys</div>'
        f'<div style="position:absolute;left:24px;width:952px;top:700px;text-align:center;display:flex;flex-direction:column">'
        f'<div class="hd" style="order:2;font-size:124px;letter-spacing:-.005em;line-height:.95;white-space:nowrap">Listening Map</div>'
        f'<div class="hd" style="order:1;font-size:50px;letter-spacing:.02em;white-space:nowrap;margin-bottom:4px">Carnival of the Animals</div>'
        f'<div class="sub" style="order:3;font-size:28px;margin-top:6px;line-height:1.1">Unit · Saint-Saëns · public-domain music · grades 2–5</div></div>'
        f'<div class="band">Grades 2–5 <em>·</em> {NMOV} movements <em>·</em> {TOTAL} pages <em>·</em> keys included</div></div>')


def preview_square_1(img):
    pts = [("Follow the line", "Height is pitch, size is loudness."), ("Three symbols", "Circle, triangle and square show how notes sound."),
           ("Listen for", "Cues name musical events, not times."), ("No music reading", "Just lines, shapes and words.")]
    right = "".join(f'<div class="pt"><div class="num" style="flex:0 0 52px">{i + 1}</div><div><b>{a}</b><br>{b}</div></div>' for i, (a, b) in enumerate(pts))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:70px;margin-top:24px">A map for every movement</div>'
        f'<div class="sub" style="font-size:26px;margin-top:6px">A real listening map, shown full size</div>'
        f'<div style="position:absolute;left:52px;top:200px">{shot(img, 536)}</div>'
        f'<div style="position:absolute;left:660px;top:214px;width:290px;display:flex;flex-direction:column;gap:22px">'
        f'<div class="call">{NMOV} movements<br>{NMOV} maps<br>{NMOV} response pages</div>{right}</div>'
        f'<div class="band">Saint-Saëns <em>·</em> public-domain music <em>·</em> no audio included</div></div>')


def preview_square_2(imgs):
    steps = [("Listen and follow", "Trace the line while the music plays."), ("Respond", "Circle, draw and explain in words."), ("Make your own", "Blank maps for any movement.")]
    cols = "".join(f'<div style="width:272px;display:flex;flex-direction:column;align-items:center;gap:12px"><div class="num">{i + 1}</div>'
                   f'{shot(imgs[i], 272)}<div class="cap"><b>{steps[i][0]}</b>{steps[i][1]}</div></div>' for i in range(3))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:24px">How it works</div>'
        f'<div class="sub" style="font-size:26px;margin-top:6px">Listen, follow, respond, then create</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;padding-bottom:70px">'
        f'<div style="display:flex;gap:44px;align-items:flex-start">{cols}</div>'
        f'<div style="display:flex;gap:12px;flex-wrap:nowrap">' + "".join(f'<div class="pill">{t}</div>' for t in ["Vocabulary", "Teacher notes", "Quiz", "Answer keys"]) + '</div></div>'
        f'<div class="band">Listen <em>·</em> follow <em>·</em> respond <em>·</em> create</div></div>')


def preview_square_3(imgs):
    cells = "".join(f'<div style="width:196px">{shot(src, 196).replace("8px 8px 0 #000", "5px 5px 0 #000")}'
                    f'<div class="lbl" style="font-size:17px;margin-top:9px">{lab}</div></div>' for src, lab in imgs)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:26px">What’s included</div>'
        f'<div class="sub" style="font-size:27px;margin-top:8px">{TOTAL} printable pages: {NMOV} movements, notes, quiz and keys</div>'
        f'<div style="flex:1;display:flex;align-items:center;padding-bottom:70px"><div class="tg">{cells}</div></div>'
        f'<div class="band">{TOTAL} pages <em>·</em> US Letter PDF <em>·</em> prints in black &amp; white</div></div>')


# ================================================================ LISTING
GRADES = ["2nd-grade", "3rd-grade", "4th-grade", "5th-grade"]
SUBJECTS = ["Music"]
TAGS = ["Unit Plans", "Lessons", "Activities", "Worksheets", "Printables", "Assessment"]


def tpt_json(pages):
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS, "formats": ["PDF"], "pages": pages, "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


def cnt(keys):
    return len(keys)


MOVE_PAGES = 2 * NMOV
DESC = f"""Want your students to really listen to music, not just hear it? This unit gives you {NMOV} listening maps and {NMOV} response pages for Saint-Saëns' The Carnival of the Animals. Students follow a line and shapes that show high and low, loud and soft, smooth and bouncy, then answer and draw what they heard. No music reading, no singing and no instruments are needed, and no animals or instruments are drawn: the maps are lines, shapes and words.

WHAT'S INCLUDED ({TOTAL} pages, PDF, US Letter)
• Cover, teacher notes, finding a recording, the whole 14-movement suite, and a symbols-and-words page (5 pages)
• {NMOV} listening maps and {NMOV} response pages, one pair per movement (Royal March of the Lion, Hens and Roosters, Wild Donkeys, Tortoises, The Elephant, Kangaroos, Aquarium, The Swan) ({MOVE_PAGES} pages)
• Make-your-own listening map page with two blank maps for any movement (1 page)
• Unit quiz with {len(quiz_items())} questions (2 pages)
• Answer keys: quiz key with scoring, and a response key for all {NMOV} movements (2 pages)
• Terms of use and thank you (1 page)

HOW IT WORKS
For each movement, students listen once, follow the map with a finger, then respond: circle answers, draw their own line and finish a sentence with a word from the word bank. Each map page has a "Listen for" box that names musical events instead of times, so it works with any recording. Eight vocabulary words (tempo, dynamics, pitch, melody, rhythm, composer, movement, listening map) are on the symbols page.

GOOD TO KNOW
• The music is in the public domain, but no audio is included. A teacher page names legal places to find a public-domain recording (Musopen, the Internet Archive and IMSLP) and reminds you to check each recording's own license.
• The maps are suggested shapes for each movement's character, not note-by-note drawings of one recording. The teacher notes explain how to redraw a stop with your class.
• For grades 2 to 5. Evergreen: no seasonal word, prints well in black and white.

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this. Follow the Hudson Beat store for new music resources every week."""


def upload_md():
    contents = "\n".join(f"- {a}: {prange(f_, l)}" + (f" ({u})" if u else "") for a, f_, l, u in tbl_pages())
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 173)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`. This file is written by `gen.py`.

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL} pages, US Letter portrait.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages.

## 1. Title

```
{LISTING_TITLE}
```
({len(LISTING_TITLE)} characters; the limit is 80.) Plain search words first ("Listening Map"), no seasonal word.

## 2. Description

```
{DESC}
```

## 3. Grades

2nd, 3rd, 4th, 5th (`2nd-grade` to `5th-grade` in tpt.json).

## 4. Subjects

{", ".join(SUBJECTS)}

## 5. Tags

{", ".join(TAGS)}

## 6. Format and answer key

PDF, {TOTAL} pages, answer key included.

## 7. Price

${PRICE} (single license; multiple-license price the same in tpt.json). Evergreen: no seasonal word, no date.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): teacher notes, the symbols-and-words page, the Kangaroos listening map and the Tortoises response page. No answer key page is shown.

## 9. Contents

{contents}

## 10. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Cover picture is `hero.png` (headphones and a winding path with three shapes), logged in the art library's USAGE.md as 173.
- [ ] No animal or instrument is drawn anywhere; the pictures are lines, shapes and words.
- [ ] Open question: the six-stop map contours are suggested shapes (explained on the teacher notes), not checked against one recording. Facts are listed in SOURCES.md.
- [ ] Run `python3 tools/tpt-validate.py tpt/173-carnival-of-the-animals-listening-map-unit` and `node tools/tpt.js publish ... --dry-run` first.
"""


# ================================================================ BUILD
def write(name, txt):
    p = os.path.join(BUILD, name)
    with open(p, "w") as f:
        f.write(txt)
    return p


def render(jobs):
    path = os.path.join(BUILD, "jobs.json")
    with open(path, "w") as f:
        json.dump(jobs, f)
    subprocess.run(["node", RENDER_JS, path], check=True, env=node_env())


def verify_data():
    e = []
    for m in MOVES:
        nm = m["name"]
        if ALL14[m["num"] - 1][0] != nm:
            e.append(f"movement {m['num']} name does not match the suite list")
        if not (len(m["p"]) == len(m["d"]) == len(m["sh"]) == 6):
            e.append(f"{nm}: map needs six stops")
        if not all(1 <= x <= 5 for x in m["p"]) or not all(1 <= x <= 4 for x in m["d"]) or set(m["sh"]) - set("cts"):
            e.append(f"{nm}: map value out of range")
        if classify(m["p"]) != m["contour"]:
            e.append(f"{nm}: contour {classify(m['p'])} != declared {m['contour']}")
        if m["d"].count(max(m["d"])) != 1:
            e.append(f"{nm}: loudest stop not unique")
        for t, ch, a in m["qs"]:
            if not 0 <= a < len(ch) or len(set(ch)) != len(ch):
                e.append(f"{nm}: bad choice item {t}")
        if len(m["qs"]) != 3:
            e.append(f"{nm}: needs 3 trait questions")
    if not 6 <= len(MOVES) <= 8 or len({m["num"] for m in MOVES}) != len(MOVES):
        e.append("movement count")
    if len(ALL14) != 14:
        e.append("suite must list 14 movements")
    if QUIZ_MAP["d"].count(max(QUIZ_MAP["d"])) != 1:
        e.append("quiz map loudest not unique")
    if classify(QUIZ_MAP["p"]) not in ("flat", "arch", "zigzag"):
        e.append("quiz map contour unclassifiable")
    for t, ch, a in quiz_items():
        if not 0 <= a < len(ch):
            e.append(f"quiz answer out of range: {t}")
    if len(LISTING_TITLE) > 80:
        e.append("title over 80 characters")
    return e


def build():
    os.makedirs(BUILD, exist_ok=True)
    problems = verify_data()
    if problems:
        print("\n".join(problems))
        sys.exit("data check failed; not rendering")
    full = write("resource.html", html_doc([render_page(p) for p in PLAN], TITLE))
    WMALL = [k for k in PLAN if k in set(SHOTS1 + SHOTS2 + SHOTS3 + PREVIEW_PICKS)]
    wmall = write("wmall.html", html_doc([with_wm(render_page(p, watermark=True), True) for p in WMALL], "all pages watermarked"))
    prev = write("preview.html", html_doc([with_wm(render_page(p, watermark=True), True) for p in PREVIEW_PICKS], "Preview"))
    wmpdf = os.path.join(BUILD, "wmall.pdf")
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}, {"html": wmall, "pdf": wmpdf}])
    for key in set(SHOTS1 + SHOTS2 + SHOTS3):
        big = key in SHOTS1
        pdf_png(wmpdf, WMALL.index(key) + 1, key, (50 if LOW_RES else 130) if big else ((50 if LOW_RES else 110) if key in SHOTS2 else (40 if LOW_RES else 80)))
    pdf_png(wmpdf, WMALL.index("m6a") + 1, "mock", 60 if LOW_RES else 100)
    sq = [write("cover.html", cover_square("mock.png")), write("p1.html", preview_square_1(f"{SHOTS1[0]}.png")),
          write("p2.html", preview_square_2([f"{k}.png" for k in SHOTS2])),
          write("p3.html", preview_square_3([(f"{k}.png", PAGE_NAMES.get(k, k)) for k in SHOTS3]))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 1 if LOW_RES else 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(TOTAL), f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"built {PDF} ({TOTAL} pages), {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json" + (" [LOW RES]" if LOW_RES else ""))


# ================================================================ CHECKS
def key_text_errors(flat):
    e = []
    k1, k2 = flat[IX["key1"] - 1], flat[IX["key2"] - 1]
    for i, (t, ch, a) in enumerate(quiz_items(), 1):
        if f"{i}. {'ABCDEF'[a]}) {ch[a]}" not in k1:
            e.append(f"quiz key: answer {i} not read back as {'ABCDEF'[a]}) {ch[a]}")
    for m in MOVES:
        items = response_items(m)
        line = f"{m['num']} · {m['name']} " + " ".join(f"{i + 1}) {a if i != 3 else 'stop ' + a}" for i, (t, c, a) in enumerate(items))
        if norm(line).lower() not in k2.lower():
            e.append(f"response key for {m['name']} does not read back from the PDF")
    return e


def verify_images():
    errs = []
    from PIL import Image
    if hashlib.sha256(open(HERO, "rb").read()).hexdigest() != HERO_SHA:
        errs.append("art/hero.png differs from the supplied hero")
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
        for edge, pts in (("top", [(x, y) for x in range(0, 2000, 2) for y in range(0, 14)]),
                          ("left", [(x, y) for x in range(0, 14) for y in range(0, ytop - 4, 2)]),
                          ("right", [(x, y) for x in range(1986, 2000) for y in range(0, ytop - 4, 2)])):
            if any(px[x, y] < 235 for x, y in pts):
                errs.append(f"{name}: art or ink touches the {edge} edge")
        if ytop > 1990 or ytop < 1700:
            errs.append(f"{name}: bottom band not found (starts at {ytop})")
            continue
        rows = [sum(1 for x in range(0, 2000, 8) if px[x, y] < 200) for y in range(0, 2000, 2)]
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
        if "answer key" in re.sub(r"<[^>]+>", " ", t).lower().replace("answer keys", ""):
            errs.append(f"{hn}: shows an answer key")
    for k in SHOTS1 + SHOTS2 + SHOTS3:
        if k.startswith("key"):
            errs.append(f"preview image uses key page {k}")
    cv = open(os.path.join(BUILD, "cover.html")).read()
    txt = re.sub(r"<[^>]+>", " ", cv)
    for need in ("Carnival of the Animals", "Listening Map", "Grades 2–5", f"{NMOV} listening maps", f"{NMOV} movements", f"{TOTAL} pages", "keys included"):
        if need not in txt:
            errs.append(f"cover lacks '{need}'")
    for hn, need in (("p1.html", f"{NMOV} movements"), ("p3.html", f"{TOTAL} printable pages"), ("p3.html", f"{NMOV} movements")):
        if need not in open(os.path.join(BUILD, hn)).read():
            errs.append(f"{hn} lacks '{need}'")
    if 'src="../art/hero.png"' not in cv or "object-fit" in cv:
        errs.append("cover must show art/hero.png unmodified (no crop)")
    if "tpt/" + "_art" in open(os.path.join(HERE, "gen.py")).read():
        errs.append("gen.py references the art library")
    return errs


def verify_files():
    errs = []
    from pypdf import PdfReader
    from PIL import Image
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON, HERO, os.path.join(HERE, "SOURCES.md")]:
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
                errs.append(f"{os.path.basename(path)} p{i + 1}: not US Letter")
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
    txt = [subprocess.run(["pdftotext", "-f", str(i + 1), "-l", str(i + 1), PDF, "-"], capture_output=True, text=True, check=True).stdout for i in range(len(rd.pages))]
    flat = [norm(t) for t in txt]
    for i, t in enumerate(flat):
        if i > 0 and "Brian Lotze · Hudson Beat" not in t:
            errs.append(f"page {i + 1}: footer missing")
        if i > 0 and not re.search(rf"Page {i + 1}(?! \d)", t[-40:]):
            errs.append(f"page {i + 1}: page number in the footer is wrong")
    errs += key_text_errors(flat)
    for m in MOVES:
        a, b = flat[IX[f"m{m['num']}a"] - 1], flat[IX[f"m{m['num']}b"] - 1]
        if m["name"] not in a or m["name"] not in b:
            errs.append(f"{m['name']}: name missing on its map or response page")
        if f"page {IX[f'm{m['num']}a']}" not in b:
            errs.append(f"{m['name']}: response page does not point to its map")
        for t, ch, _ in response_items(m):
            if norm(t) not in b:
                errs.append(f"{m['name']}: response item missing: {t}")
        # six stop numbers printed on the map
        if not set("123456") <= set(re.findall(r"\b[1-6]\b", a)):
            errs.append(f"{m['name']}: stop numbers 1 to 6 not found on the map page")
    ov = flat[IX["over"] - 1]
    for i, (nm, dep, key) in enumerate(ALL14, 1):
        if nm not in ov:
            errs.append(f"suite page lacks movement {i}")
        if i in CHOSEN and f"map on page {IX[f'm{i}a']}" not in ov:
            errs.append(f"suite page: map reference for movement {i}")
    for need in ("1886", "14 movements", "1922", "Musopen", "Internet Archive", "IMSLP"):
        if need not in " ".join(flat[:IX["sym"]]):
            errs.append(f"front pages lack '{need}'")
    if f"{TOTAL} pages" not in flat[IX["notes"] - 1]:
        errs.append("teacher notes: page count missing")
    for a_, f_, l_, _ in tbl_pages():
        if prange(f_, l_) not in flat[IX["notes"] - 1]:
            errs.append(f"teacher notes: {prange(f_, l_)} not found")
    for v, _ in VOCAB:
        if v not in flat[IX["sym"] - 1]:
            errs.append(f"vocabulary word {v} missing")
    alltext = " ".join(flat).lower()
    for bad in BANNED:
        if re.search(rf"\b{bad}\b", alltext):
            errs.append(f"resource text mentions '{bad}'")
    if re.search(r"\bai\b", alltext) or "%" in alltext:
        errs.append("resource text mentions AI or a percentage")
    if re.search(r"\b\d+:\d\d\b|\bminutes? in\b|\bseconds?\b", " ".join(flat[:IX["blank"]])):
        errs.append("a timestamp or timing claim appears")
    for i, t in enumerate(txt):
        errs += grammar_errors(t, f"page {i + 1}", prose=False)
    for mm in re.finditer(r"\b[Pp]ages? (\d+)(?:–(\d+))?(?: and (\d+))?", " ".join(flat[1:])):
        for g in mm.groups():
            if g and not 1 <= int(g) <= TOTAL:
                errs.append(f"cross-reference to page {g} does not exist")
    ptxt = [PdfReader(PREVIEW_PDF).pages[i].extract_text() for i in range(len(PREVIEW_PICKS))]
    if sum("PREVIEW" in t for t in ptxt) != len(PREVIEW_PICKS):
        errs.append("preview PDF: watermark missing on some pages")
    if any(k.startswith("key") for k in PREVIEW_PICKS):
        errs.append("preview PDF contains a key page")
    tj = json.load(open(TPT_JSON))
    if tj["pages"] != len(rd.pages):
        errs.append("tpt.json pages != PDF pages")
    if tj["price"] != PRICE or tj["license_price"] != PRICE or not tj.get("tax_code"):
        errs.append("tpt.json price/license_price/tax_code")
    for k, f in tj["files"].items():
        if not os.path.exists(os.path.join(HERE, f)):
            errs.append(f"tpt.json file {k} missing: {f}")
    up = open(UPLOAD).read()
    m1 = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```\n\((\d+) characters", up, re.M | re.S)
    if not m1 or len(m1.group(1).strip()) > 80 or int(m1.group(2)) != len(m1.group(1).strip()) or m1.group(1).strip() != LISTING_TITLE:
        errs.append("UPLOAD.md: title block or count wrong")
    m2 = re.search(r"^## 2\. Description\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m2:
        errs.append("UPLOAD.md: description block missing")
    else:
        d = m2.group(1)
        low = d.lower()
        if any(re.search(rf"\b{b}\b", low) for b in BANNED) or re.search(r"\bai\b", low):
            errs.append("UPLOAD.md: description uses a banned word")
        for need in (f"({TOTAL} pages", "leave a rating", "Follow the Hudson Beat store", "Musopen", f"{NMOV} listening maps", f"{NMOV} response pages", "no audio is included"):
            if need.lower() not in low:
                errs.append(f"UPLOAD.md: description lacks '{need}'")
        counts = [int(x) for x in re.findall(r"\((\d+) pages?\)", d.split("WHAT'S INCLUDED", 1)[1].split("HOW IT WORKS")[0])]
        if sum(counts) != TOTAL:
            errs.append(f"UPLOAD.md: described page counts add to {sum(counts)}, not {TOTAL}")
        errs += grammar_errors(d, "UPLOAD description")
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
    nk = len(quiz_items()) + 5 * NMOV
    print(f"CHECK OK: {nk} printed answers read back from the two key pages and equal to the data; {NMOV} maps re-classified from their stops "
          f"(contour, unique loudest stop); {TOTAL} Letter pages, footers, page references ok; only Oswald/Source Sans 3, all embedded; "
          f"preview {len(PREVIEW_PICKS)} watermarked pages, no key page; hero unmodified; images 2000x2000, edges ok; layout ok; tpt.json and UPLOAD.md ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
