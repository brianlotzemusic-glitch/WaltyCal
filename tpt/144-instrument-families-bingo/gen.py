#!/usr/bin/env python3
"""Instrument Families Bingo (TpT 144): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify the instrument pool, boards, cards, pages, fonts and files

30 five-by-five boards, one per page, each with a FREE space in the centre. Squares hold instrument NAMES only: no drawn instruments.
  Level 1  boards  1-15   36 instruments (9 per family); every square carries its family label (STRINGS, WOODWINDS, BRASS, PERCUSSION)
  Level 2  boards 16-30   all 48 instruments (12 per family); names only, so students must know each family themselves
48 calling cards: instrument name, family label and a read-aloud clue (a clue never names another instrument on the list).
Family convention (stated on the teacher page and the family guide): the four orchestra and band families. Keyboard instruments
(piano, organ) are left off because books classify them differently (strings, percussion or a keyboard family of their own).
The saxophone is a woodwind (single reed); the flute is a woodwind although metal; the alphorn and bugle are brass (lip-buzzed).
The only picture is the cover hero: a real Level 1 board (board 1) drawn from the board data, with one row covered by ring counters (no instrument pictures).
"""
import json
import os
import random
import re
import subprocess
import sys
from html import escape, unescape

from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "instrument-families-bingo"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#4FA3D9"            # icy blue, matches the library art
TITLE = "Instrument Families Bingo"
PRICE = "5.00"
LISTING_TITLE = "Instrument Families Bingo Game | Strings Woodwinds Brass Percussion | Gr 1-5"
TAGS = ["Games", "Activities", "Centers", "Printables"]
GRADES = ["1st-grade", "2nd-grade", "3rd-grade", "4th-grade"]
SEED = 144
N_BOARDS = 30
SIZE = 5
FREE_AT = 12
FAMILIES = ["Strings", "Woodwinds", "Brass", "Percussion"]

# name, family, level (1 = on Level 1 and Level 2 boards, 2 = Level 2 only), read-aloud clue
RAW = [
    ("Violin", "Strings", 1, "The smallest, highest-pitched bowed string instrument of the orchestra; the player holds it under the chin."),
    ("Viola", "Strings", 1, "A bowed string instrument a little bigger than the smallest, highest one, with a deeper, darker sound."),
    ("Cello", "Strings", 1, "A large bowed string instrument played sitting down, standing on the floor on a metal spike called an end pin."),
    ("Double Bass", "Strings", 1, "The largest, lowest-sounding bowed string instrument in the orchestra; players stand or sit on a tall stool."),
    ("Harp", "Strings", 1, "A tall frame with many strings that are plucked with the fingers of both hands."),
    ("Guitar", "Strings", 1, "A flat-backed string instrument with frets on its neck, usually six strings, strummed or plucked."),
    ("Ukulele", "Strings", 1, "A small four-string instrument closely linked with Hawaii, strummed or plucked."),
    ("Banjo", "Strings", 1, "A string instrument with a round body covered by a drumlike head, plucked or strummed in folk and bluegrass music."),
    ("Mandolin", "Strings", 1, "A small plucked string instrument with a rounded back and four pairs of strings, often played with a pick."),
    ("Flute", "Woodwinds", 1, "A sideways-held woodwind with no reed: the player blows across a hole near one end. Usually made of metal."),
    ("Piccolo", "Woodwinds", 1, "The highest-pitched woodwind: a tiny sideways-held instrument that sounds an octave above the standard one."),
    ("Clarinet", "Woodwinds", 1, "A woodwind with a single reed on its mouthpiece and a straight, narrow tube that ends in a flared bell."),
    ("Oboe", "Woodwinds", 1, "A woodwind played with a double reed; the whole orchestra tunes to its note A."),
    ("Bassoon", "Woodwinds", 1, "A very long, low-sounding double-reed woodwind whose tube is folded back on itself."),
    ("Saxophone", "Woodwinds", 1, "A woodwind with a curved metal body and a single reed, invented by Adolphe Sax in the 1840s."),
    ("Recorder", "Woodwinds", 1, "A classroom woodwind: blow into the mouthpiece and cover the finger holes and the thumb hole. No reed."),
    ("Pan Flute", "Woodwinds", 1, "A row of tubes of different lengths joined side by side, played by blowing across the tops."),
    ("Bass Clarinet", "Woodwinds", 1, "A large, low single-reed woodwind with a straight black body, a curved metal neck and an upturned bell."),
    ("Trumpet", "Brass", 1, "A bright, high-sounding brass instrument with three valves; the player buzzes their lips into a cup-shaped mouthpiece."),
    ("Trombone", "Brass", 1, "A brass instrument with a slide that moves in and out to change the pitch."),
    ("French Horn", "Brass", 1, "A coiled brass instrument with a wide flared bell; the player rests a hand inside the bell."),
    ("Tuba", "Brass", 1, "The lowest-sounding of the orchestra's main brass instruments: huge, with a wide bell that points up."),
    ("Euphonium", "Brass", 1, "A mellow brass instrument, a little smaller than the lowest one, with a bell that points up; common in concert bands."),
    ("Cornet", "Brass", 1, "A short, coiled brass instrument with three valves and a mellow tone, common in brass bands."),
    ("Bugle", "Brass", 1, "A small brass instrument with no valves that plays only a few notes; used for military calls such as reveille."),
    ("Sousaphone", "Brass", 1, "A huge coiled brass instrument that wraps around the player's body, made for marching bands."),
    ("Flugelhorn", "Brass", 1, "A brass instrument with three valves and a wide, conical tube, softer and warmer than the bright high one; popular in jazz."),
    ("Snare Drum", "Percussion", 1, "A small drum with wires across the bottom head that give it a crisp, rattling sound; played with sticks."),
    ("Bass Drum", "Percussion", 1, "The largest drum in a band or orchestra; it makes a deep boom."),
    ("Timpani", "Percussion", 1, "Big kettle-shaped drums that can be tuned to different pitches; played with padded sticks."),
    ("Xylophone", "Percussion", 1, "A pitched percussion instrument with wooden bars laid out like piano keys, played with mallets for a bright, crisp sound."),
    ("Glockenspiel", "Percussion", 1, "A pitched percussion instrument with small metal bars, played with hard mallets for a high, ringing sound."),
    ("Triangle", "Percussion", 1, "A small steel bar bent into a three-sided shape and hung from a string; it is struck with a metal beater."),
    ("Tambourine", "Percussion", 1, "A round frame with small metal jingles; shake it or tap it with your hand."),
    ("Cymbals", "Percussion", 1, "Two large round metal plates that are crashed together or struck with a stick."),
    ("Maracas", "Percussion", 1, "Shakers filled with seeds or beads, usually played in pairs."),
    ("Bass Guitar", "Strings", 2, "A plucked string instrument with thick strings and a very low pitch; it plays the bass line in a band."),
    ("Sitar", "Strings", 2, "A long-necked plucked string instrument from India with many strings, some of which ring on their own."),
    ("Lute", "Strings", 2, "A plucked string instrument with a rounded, pear-shaped body, popular in the Renaissance."),
    ("English Horn", "Woodwinds", 2, "A double-reed woodwind with a pear-shaped bell and a curved metal neck; its name is misleading, it is neither English nor a horn."),
    ("Contrabassoon", "Woodwinds", 2, "The lowest-sounding double-reed woodwind, its tube folded several times with the bell pointing down."),
    ("Ocarina", "Woodwinds", 2, "A small, egg-shaped woodwind with finger holes, blown through a mouthpiece."),
    ("Bass Trombone", "Brass", 2, "A slide brass instrument with a wider tube and extra valves that let it play lower than the usual slide instrument."),
    ("Piccolo Trumpet", "Brass", 2, "A very small brass instrument that plays extremely high notes, often used for Baroque music."),
    ("Alphorn", "Brass", 2, "A very long wooden instrument from the Swiss Alps with no valves; the player rests the far end on the ground and buzzes their lips."),
    ("Marimba", "Percussion", 2, "Wooden bars with tube resonators hanging underneath, played with mallets for a deep, warm sound."),
    ("Claves", "Percussion", 2, "Two short, hard wooden sticks that are tapped together to make a sharp click."),
    ("Woodblock", "Percussion", 2, "A hollow block of wood struck with a stick for a sharp, clicking tock."),
]


def build_items():
    items = []
    for lv in (1, 2):
        for fam in FAMILIES:
            for name, f, l, clue in RAW:
                if l == lv and f == fam:
                    items.append({"name": name, "family": f, "level": l, "clue": clue})
    for i, it in enumerate(items, 1):
        it["id"] = i
    return items


ITEMS = build_items()
N_ITEMS = len(ITEMS)
BY_ID = {it["id"]: it for it in ITEMS}
POOL = {1: [it["id"] for it in ITEMS if it["level"] == 1], 2: [it["id"] for it in ITEMS]}
IDS = [it["id"] for it in ITEMS]
L_BOARDS = {1: range(1, 16), 2: range(16, 31)}
PER_FAMILY = 6


# ---------------------------------------------------------------- font metrics
def fq(f):
    return f"&apos;{f}&apos;" if " " in f else f


class FM:
    def __init__(self, fname):
        f = TTFont(os.path.join(FONTS, fname))
        self.cmap, self.hm, self.upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
        self.cap = getattr(f["OS/2"], "sCapHeight", 0) or 0.7 * self.upm

    def w(self, text, size, fudge=1.03):
        tot = 0
        for ch in text:
            g = self.cmap.get(ord(ch))
            tot += self.hm[g][0] if g else self.upm * 0.5
        return tot / self.upm * size * fudge

    def capsize(self, size):
        return self.cap / self.upm * size


OSW7 = FM("oswald-latin-700-normal.woff2")
OSW5 = FM("oswald-latin-500-normal.woff2")
SS4 = FM("source-sans-3-latin-400-normal.woff2")
SS6 = FM("source-sans-3-latin-600-normal.woff2")


# ---------------------------------------------------------------- boards
def lines_of(cells, size=SIZE):
    ls = [[r * size + c for c in range(size)] for r in range(size)]
    ls += [[r * size + c for r in range(size)] for c in range(size)]
    ls += [[i * size + i for i in range(size)], [i * size + size - 1 - i for i in range(size)]]
    return [[cells[i] for i in ln] for ln in ls]


def line_ok(cells):
    for ln in lines_of(cells):
        fams = [BY_ID[c]["family"] for c in ln if c is not None]
        if any(fams.count(f) > 3 for f in FAMILIES):
            return False
    return True


def deal_level(level, rng, used_lines):
    pool = POOL[level]
    count = {i: 0 for i in pool}
    out = []
    for _ in range(15):
        for attempt in range(4000):
            chosen = []
            for fam in FAMILIES:
                ids = [i for i in pool if BY_ID[i]["family"] == fam]
                rng.shuffle(ids)
                ids.sort(key=lambda i: count[i])
                chosen += ids[:PER_FAMILY]
            rng.shuffle(chosen)
            cells = chosen[:FREE_AT] + [None] + chosen[FREE_AT:]
            if not line_ok(cells):
                continue
            keys = [frozenset(ln) for ln in lines_of(cells)]
            if any(k in used_lines for k in keys):
                continue
            break
        else:
            raise RuntimeError("could not deal a board")
        used_lines.update(keys)
        for c in chosen:
            count[c] += 1
        out.append(cells)
    return out


def deal(seed):
    rng = random.Random(seed)
    used = set()
    boards = []
    for level in (1, 2):
        for cells in deal_level(level, rng, used):
            boards.append({"n": len(boards) + 1, "level": level, "cells": cells})
    return boards


BOARDS = deal(SEED)


def appearances(boards, level):
    cnt = {i: 0 for i in POOL[level]}
    for b in boards:
        if b["level"] == level:
            for c in b["cells"]:
                if c is not None:
                    cnt[c] += 1
    return cnt


# ---------------------------------------------------------------- html scaffolding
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
.how { font-size: 12pt; margin: 3pt 0 6pt; }
.how b { font-weight: 700; }
.body { flex: 1; display: flex; align-items: center; justify-content: center; padding: 8pt 0; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 11pt 0 4pt; letter-spacing: .02em; }
.doc p, .doc li { font-size: 10.6pt; line-height: 1.34; margin: 0 0 4pt; }
.doc ul, .doc ol { margin: 0 0 4pt; padding-left: 15pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 6pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 10.5pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 3pt 6pt; text-align: left; vertical-align: middle; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 10pt; background: #000; color: #fff; }
.doc.lg p, .doc.lg li { font-size: 12.8pt; line-height: 1.4; margin: 0 0 5pt; }
.doc.lg h2 { font-size: 16.5pt; margin: 15pt 0 5pt; }
.doc.t p, .doc.t li { font-size: 11pt; line-height: 1.32; }
.doc.t h2 { font-size: 13.5pt; margin: 9pt 0 4pt; }
.doc.m p, .doc.m li { font-size: 11.4pt; }
.cols { display: flex; gap: 22pt; }
.cols > div { flex: 1; }
.small { font-size: 9pt !important; color: #333; }
.box { border: 1.4pt solid #000; border-radius: 6pt; padding: 7pt 10pt; margin: 6pt 0; }
.fam { border: 1.4pt solid #000; border-radius: 6pt; padding: 8pt 12pt 5pt; margin: 0 0 11pt; }
.fam h3 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 17pt; margin: 0 0 2pt; letter-spacing: .03em; }
.fam h3 span { background: ACCENT; padding: 0 6pt; border-radius: 3pt; }
.fam p { font-size: 12pt; line-height: 1.33; margin: 0 0 4pt; }
.cover { align-items: center; justify-content: space-between; padding: 0.5in 0.6in 0.5in; }
.store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.ctitle { text-align: center; }
.ctitle .a { font-family: 'Oswald'; font-weight: 700; font-size: 44pt; line-height: 1; letter-spacing: .01em; }
.ctitle .b { font-family: 'Oswald'; font-weight: 700; font-size: 100pt; line-height: .95; letter-spacing: .01em; }
.ctitle .c { font-family: 'Oswald'; font-weight: 300; font-size: 16pt; margin-top: 8pt; }
.cband { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 14pt;
         letter-spacing: .08em; text-transform: uppercase; padding: 8pt 0 9pt; border-radius: 4pt; }
.cband em { font-style: normal; color: ACCENT; }
.panel { background: ACCENT; border: 2.2pt solid #000; border-radius: 8pt; width: 100%; display: flex; align-items: center; justify-content: center; padding: 14pt 0; }
.hb { width: 5.3in; box-shadow: 5pt 5pt 0 #000; }
""".replace("ACCENT", ACCENT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}</style></head><body>{"".join(pages)}</body></html>')


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"


def foot(right):
    return f'<div class="foot"><span>{COPY}</span><span>{right}</span></div>'


def top(sub, tag, tagsub, title=TITLE, ak=False):
    return (f'<div class="top"><div class="h t">{escape(title)}<small>{sub}</small></div>'
            f'<div class="tag"><div class="lv{" ak" if ak else ""}">{tag}</div><div class="ln">{tagsub}</div></div></div>')


NAME = '<div class="name">Name<span></span>Date<span class="d"></span></div>'


def wm(on):
    return '<div class="wm">PREVIEW</div>' if on else ""


def svg(w, h, body, style="display:block"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}pt" height="{h}pt" viewBox="0 0 {w} {h}" style="{style}">{body}</svg>'


def text(x, y, s, size, weight=700, family="Oswald", anchor="middle", fill="#000", upper=False, extra=""):
    t = escape(s.upper() if upper else s)
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fq(family)}" font-weight="{weight}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{fill}" {extra}>{t}</text>')


def ftext(x, y, s, size, fm, weight=700, family="Oswald", anchor="middle", fill="#000", cell=None, cls="tt", extra="", ident=None, fudge=1.03):
    """Text with its measured box recorded (data-bb) so --check can prove it sits inside its cell."""
    w = fm.w(s, size, fudge)
    left = x if anchor == "start" else x - w if anchor == "end" else x - w / 2
    bb = (left, y - fm.capsize(size), left + w, y + 0.24 * size)
    cellattr = f' data-cell="{cell[0]:.2f},{cell[1]:.2f},{cell[2]:.2f},{cell[3]:.2f}"' if cell else ""
    idattr = f' data-id="{ident}"' if ident is not None else ""
    return (f'<text class="{cls}"{idattr} data-s="{escape(s)}" data-bb="{",".join(f"{v:.2f}" for v in bb)}"{cellattr} x="{x:.2f}" y="{y:.2f}" '
            f'font-family="{fq(family)}" font-weight="{weight}" font-size="{size:.2f}" text-anchor="{anchor}" fill="{fill}" {extra}>{escape(s)}</text>')


def wrap(s, fm, size, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if fm.w(t, size) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur]


# ---------------------------------------------------------------- plan and page index
CALLS_PER_PAGE = 8
N_CALL_PAGES = -(-N_ITEMS // CALLS_PER_PAGE)
LIST_ROWS = 16
N_LIST_PAGES = -(-N_ITEMS // LIST_ROWS)


def plan():
    p = [("cover",), ("teacher",), ("howto",), ("guide",)]
    p += [("list", k) for k in range(N_LIST_PAGES)]
    p += [("calls", k) for k in range(N_CALL_PAGES)]
    p += [("board", n) for n in range(1, N_BOARDS + 1)]
    p += [("blank",), ("terms",)]
    return p


def page_index():
    return {(item if len(item) > 1 else item[0]): i + 1 for i, item in enumerate(plan())}


def ranges():
    ix = page_index()
    return {"boards": f'{ix[("board", 1)]}–{ix[("board", N_BOARDS)]}', "l1": f'{ix[("board", 1)]}–{ix[("board", 15)]}',
            "l2": f'{ix[("board", 16)]}–{ix[("board", 30)]}', "calls": f'{ix[("calls", 0)]}–{ix[("calls", N_CALL_PAGES - 1)]}',
            "list": f'{ix[("list", 0)]}–{ix[("list", N_LIST_PAGES - 1)]}',
            "total": len(plan()), **{k: v for k, v in ix.items() if isinstance(k, str)}}


# ---------------------------------------------------------------- board squares (names only)
CELL = 108.0
PAD = 5.0


def name_lines(name, avail, max_size=19.0):
    """Name in Oswald caps on one or two lines that fit `avail` wide; returns (lines, size)."""
    nm = name.upper()
    for size in (max_size, 18, 17, 16, 15, 14):
        if OSW7.w(nm, size) <= avail:
            return [nm], size
    words = nm.split()
    best = None
    for cut in range(1, len(words)):
        ls = [" ".join(words[:cut]), " ".join(words[cut:])]
        m = max(OSW7.w(t, 1.0) for t in ls)
        if best is None or m < best[0]:
            best = (m, ls)
    if best is not None:
        return best[1], min(max_size, avail / best[0])
    return [nm], avail / OSW7.w(nm, 1.0)


def family_pill(cx, y, fam, k=1.0, cell=None):
    label = fam.upper()
    size = 8.2 * k
    w = OSW5.w(label, size, 1.0) + 2 * 0.18 * size * len(label) / 2 + 12 * k
    h = 13.5 * k
    return (f'<rect x="{cx - w / 2:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{3 * k:.1f}" fill="#000" class="pill" data-bb="{cx - w / 2:.2f},{y:.2f},{cx + w / 2:.2f},{y + h:.2f}"'
            + (f' data-cell="{cell[0]:.2f},{cell[1]:.2f},{cell[2]:.2f},{cell[3]:.2f}"' if cell else "") + '/>'
            + text(cx, y + h - 3.7 * k, label, size, 500, fill="#fff", extra=f'letter-spacing="{0.18 * size:.2f}"'))


def square_contents(it, x, y, w, h, k=1.0, level=1):
    cell = (x, y, w, h)
    pad = PAD * k
    lines, size = name_lines(it["name"], w - 2 * pad - 6 * k, 19.0 * k)
    lh = size * 1.12
    if level == 1:
        centre = y + h / 2 - 7 * k
    else:
        centre = y + h / 2
    base = centre - (len(lines) - 1) * lh / 2 + OSW7.capsize(size) / 2
    out = []
    for i, ln in enumerate(lines):
        out.append(ftext(x + w / 2, base + i * lh, ln, size, OSW7, 700, "Oswald", "middle", cell=cell, cls="nm", ident=it["id"]))
    if level == 1:
        out.append(family_pill(x + w / 2, y + h - 22 * k, it["family"], k, cell))
    return "".join(out)


def free_square(x, y, w, h, k=1.0):
    cx, cy = x + w / 2, y + h / 2
    r = 31 * k
    return (f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{ACCENT}" stroke="#000" stroke-width="{2 * k:.1f}"/>'
            + ftext(cx, cy + 3 * k, "FREE", 19 * k, OSW7, 700, "Oswald", "middle", cell=(x, y, w, h), cls="fr", extra=f'letter-spacing="{1.4 * k:.1f}"'))


def board_grid(b, ox=0, oy=0, scale=1.0, sw=1.7, covered=(), under=None):
    w = h = CELL * scale
    out = []
    for i, cid in enumerate(b["cells"]):
        r, c = divmod(i, SIZE)
        x, y = ox + c * w, oy + r * h
        if under and i in covered:
            out.append(under(x + w / 2, y + h / 2))
        if cid is None:
            out.append(f'<g class="bsq" data-id="free" data-cell="{x:.2f},{y:.2f},{w:.2f},{h:.2f}">{free_square(x, y, w, h, scale)}</g>')
        else:
            out.append(f'<g class="bsq" data-id="{cid}" data-cell="{x:.2f},{y:.2f},{w:.2f},{h:.2f}">{square_contents(BY_ID[cid], x, y, w, h, scale, b["level"])}</g>')
        if i in covered and not under:
            out.append(f'<circle cx="{x + w / 2:.1f}" cy="{y + h / 2:.1f}" r="{w * 0.42:.1f}" fill="{ACCENT}" fill-opacity=".82" stroke="#000" stroke-width="{2.4 * scale:.1f}"/>')
    H = SIZE * h
    out.append(f'<rect x="{ox + sw / 2}" y="{oy + sw / 2}" width="{SIZE * w - sw}" height="{H - sw}" fill="none" stroke="#000" stroke-width="{sw * 1.5}"/>')
    for k in range(1, SIZE):
        out.append(f'<line x1="{ox + k * w}" y1="{oy}" x2="{ox + k * w}" y2="{oy + H}" stroke="#000" stroke-width="{sw}"/>')
        out.append(f'<line x1="{ox}" y1="{oy + k * h}" x2="{ox + SIZE * w}" y2="{oy + k * h}" stroke="#000" stroke-width="{sw}"/>')
    return "".join(out), SIZE * w, H


def board_page(b, page_no, watermark=False):
    grid, w, h = board_grid(b)
    sub = "Listen to the clue or name, find the instrument, then cover it"
    how = ("Every square shows an instrument and its family. Cover the FREE space first." if b["level"] == 1
           else "Level 2: no family labels. Think: strings, woodwinds, brass or percussion? Cover the FREE space first.")
    return (f'<section class="page" data-board="{b["n"]}">{wm(watermark)}'
            f'{top(sub, f"LEVEL {b["level"]}", f"Board {b["n"]} of {N_BOARDS}", ak=b["level"] == 2)}'
            f'{NAME}<div class="body">{svg(w + 2, h + 2, f"<g transform=\"translate(1 1)\">{grid}</g>")}</div>'
            f'<div class="how" style="text-align:center">{how} Five in a row wins: across, down or diagonal.</div>{foot(f"Page {page_no}")}</section>')


def blank_page(page_no):
    w = h = CELL
    out = []
    for i in range(25):
        r, c = divmod(i, SIZE)
        x, y = c * w, r * h
        if i == FREE_AT:
            out.append(free_square(x, y, w, h))
        else:
            out.append(f'<line x1="{x + 12}" y1="{y + h / 2 + 4}" x2="{x + w - 12}" y2="{y + h / 2 + 4}" stroke="#777" stroke-width="0.9"/>')
    H = SIZE * h
    out.append(f'<rect x="0.85" y="0.85" width="{SIZE * w - 1.7}" height="{H - 1.7}" fill="none" stroke="#000" stroke-width="2.5"/>')
    for k in range(1, SIZE):
        out.append(f'<line x1="{k * w}" y1="0" x2="{k * w}" y2="{H}" stroke="#000" stroke-width="1.7"/>')
        out.append(f'<line x1="0" y1="{k * h}" x2="{SIZE * w}" y2="{k * h}" stroke="#000" stroke-width="1.7"/>')
    how = (f'Write one instrument in each square around the FREE space. Choose from the calling list (pages {ranges()["list"]}); '
           'students can add the family under each name.')
    return (f'<section class="page" data-blank="1">{top("Blank board: make your own", "BLANK", "Make your own")}{NAME}'
            f'<div class="how">{how}</div>'
            f'<div class="body">{svg(SIZE * w + 2, H + 2, f"<g transform=\"translate(1 1)\">{"".join(out)}</g>")}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- calling cards
CALL_W, CALL_H = 270, 148
CARD_AREA = (2 * CALL_W, 4 * CALL_H)


def calling_card(it, x, y, w=CALL_W, h=CALL_H):
    cell = (x + 7, y + 7, w - 14, h - 14)
    o = [f'<rect x="{x + 7}" y="{y + 7}" width="{w - 14}" height="{h - 14}" rx="12" fill="#fff" stroke="#000" stroke-width="1.8" data-card="{it["id"]}"/>']
    o.append(text(x + 20, y + 27, f"#{it['id']}", 10.5, 700, anchor="start"))
    o.append(text(x + w - 17, y + 27, "LEVELS 1–2" if it["level"] == 1 else "LEVEL 2", 8.5, 500, anchor="end", extra='letter-spacing="0.1em"', fill="#444"))
    nm = it["name"].upper()
    size = min(25.0, (w - 50) / OSW7.w(nm, 1.0))
    o.append(ftext(x + w / 2, y + 52, nm, size, OSW7, 700, "Oswald", "middle", cell=cell, cls="cn", ident=it["id"]))
    o.append(family_pill(x + w / 2, y + 60, it["family"], 1.15, cell))
    lines = wrap(it["clue"], SS6, 9.6, w - 46)
    for i, ln in enumerate(lines):
        o.append(ftext(x + w / 2, y + 93 + i * 11.6, ln, 9.6, SS6, 600, "Source Sans 3", "middle", cell=cell, cls="cl", ident=it["id"]))
    return "".join(o)


def cut_grid():
    W, H = CARD_AREA
    out = [f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" fill="none" stroke="#666" stroke-width="0.8" stroke-dasharray="6 4"/>']
    out.append(f'<line x1="{CALL_W}" y1="0" x2="{CALL_W}" y2="{H}" stroke="#666" stroke-width="0.8" stroke-dasharray="6 4"/>')
    for r in range(1, 4):
        out.append(f'<line x1="0" y1="{r * CALL_H}" x2="{W}" y2="{r * CALL_H}" stroke="#666" stroke-width="0.8" stroke-dasharray="6 4"/>')
    return "".join(out)


def calls_page(k, page_no, watermark=False):
    ids = IDS[k * CALLS_PER_PAGE:(k + 1) * CALLS_PER_PAGE]
    body = cut_grid()
    for i, cid in enumerate(ids):
        body += calling_card(BY_ID[cid], (i % 2) * CALL_W, (i // 2) * CALL_H)
    n1 = len(POOL[1])
    return (f'<section class="page" data-calls="{k}">{wm(watermark)}'
            f'{top(f"Calling cards #{ids[0]}–#{ids[-1]}", "CALLER", f"Page {k + 1} of {N_CALL_PAGES}")}'
            f'<div class="how" style="margin-top:7pt">Print on card stock and cut on the dashed lines. Read the <b>clue</b> aloud (or just say the name for an easier game). '
            f'Cards #1–#{n1} are Level 1; use all {N_ITEMS} cards for Level 2.</div>'
            f'<div class="body">{svg(*CARD_AREA, body)}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- calling list (also the answer list)
ROW_H = 34.0


def list_page(k, page_no, watermark=False):
    ids = IDS[k * LIST_ROWS:(k + 1) * LIST_ROWS]
    W = 540
    o = []
    for r, cid in enumerate(ids):
        it = BY_ID[cid]
        y = r * ROW_H
        cell = (0, y, W, ROW_H)
        if r % 2 == 0:
            o.append(f'<rect x="0" y="{y}" width="{W - 1}" height="{ROW_H}" fill="#f1f1f1"/>')
        o.append(f'<rect x="7" y="{y + ROW_H / 2 - 6}" width="12" height="12" rx="2" fill="#fff" stroke="#000" stroke-width="1.2"/>')
        o.append(text(28, y + ROW_H / 2 + 3.6, f"#{cid}", 10.5, 700, anchor="start"))
        nm = it["name"].upper()
        o.append(ftext(62, y + 15, nm, min(11.5, 112 / OSW7.w(nm, 1.0)), OSW7, 700, "Oswald", "start", cell=cell, cls="ln2", ident=cid))
        o.append(ftext(62, y + 26, f"{it['family'].upper()} · LEVEL 2" if it["level"] == 2 else f"{it['family'].upper()} · LEVELS 1–2", 6.8, SS6, 600, "Source Sans 3", "start",
                       fill="#555", cell=cell, cls="lc", ident=cid, extra='letter-spacing="0.08em"'))
        dl = wrap(it["clue"], SS4, 8.6, 368)
        y0 = y + (ROW_H / 2 + 3.0 if len(dl) == 1 else 14.2)
        for i, ln in enumerate(dl):
            o.append(ftext(172, y0 + i * 10.2, ln, 8.6, SS4, 400, "Source Sans 3", "start", cell=cell, cls="dl", ident=cid))
    body = svg(W, ROW_H * LIST_ROWS + 2, "".join(o))
    lo, hi = ids[0], ids[-1]
    return (f'<section class="page doc" data-list="{k}">{wm(watermark)}{top(f"Calling list and answers: cards #{lo}–#{hi}", "CALLER", "Tick as you call")}'
            f'<div class="how" style="margin-top:8pt;font-size:10.5pt">Tick each instrument as you call it, and check a winner’s covered squares against this list. '
            f'Level 1 is cards #1–#{len(POOL[1])}; Level 2 uses all {N_ITEMS}. The small line under each name is its family.</div>'
            f'<div class="body">{body}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- family guide
FAMILY_TEXT = {
    "Strings": "The sound starts with a vibrating string: bowed with a horsehair bow, plucked with the fingers or a pick, or strummed.",
    "Woodwinds": "The player blows air across an opening or against a reed, and the air vibrates inside a tube. Named for wood, but the flute and saxophone are metal: what counts is how the sound is made.",
    "Brass": "The player buzzes their lips into a cup-shaped or funnel-shaped mouthpiece, and the vibration travels through a long metal tube (the alphorn is wooden but is played the same way).",
    "Percussion": "The sound starts when you strike, shake, tap or scrape the instrument. Some are pitched (they play notes), some are unpitched.",
}


def guide_page(page_no):
    blocks = ""
    for fam in FAMILIES:
        names = ", ".join(it["name"] for it in ITEMS if it["family"] == fam and it["level"] == 1)
        extra = ", ".join(it["name"] for it in ITEMS if it["family"] == fam and it["level"] == 2)
        blocks += (f'<div class="fam"><h3><span>{fam}</span></h3><p>{FAMILY_TEXT[fam]}</p>'
                   f'<p><b>Level 1 and 2:</b> {names}.</p><p><b>Level 2 adds:</b> {extra}.</p></div>')
    return (f'<section class="page doc t"><div class="rule"><h1>Family Guide</h1>'
            f'<div class="l" style="font-size:13pt">The four families and every instrument in the game</div></div>{blocks}'
            f'<div class="box"><p style="margin:0"><b>Our convention.</b> This game uses the four families of the orchestra and concert band. '
            f'Keyboard instruments (piano, organ, harpsichord) are not on any board: books file them under strings, under percussion or in a keyboard family of their own, '
            f'so the game leaves them out. Talk about the piano as a bonus question: its sound comes from hammers striking strings. '
            f'The saxophone is a woodwind because it uses a reed; the flute is a woodwind although it is metal; the recorder and ocarina need no reed but are woodwinds.</p></div>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


def teacher_page(page_no):
    rg = ranges()
    u1, u2 = appearances(BOARDS, 1), appearances(BOARDS, 2)
    n1 = len(POOL[1])
    rows = [("How to play", rg["howto"], "rules, ways to call, tie rule"),
            ("Family guide", rg["guide"], "four families, every instrument, our convention"),
            (f"Calling list and answers ({N_ITEMS})", rg["list"], "tick boxes, family, clues"),
            (f"Calling cards ({N_ITEMS})", rg["calls"], f"{CALLS_PER_PAGE} per page, name, family, clue"),
            (f"Bingo boards ({N_BOARDS})", rg["boards"], "one per page, all different"),
            ("Blank board", rg["blank"], "make your own"),
            ("Terms of use, thank you", rg["terms"], "license, credits, please rate")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    return (f'<section class="page doc t"><style>.tn p, .tn li {{ font-size: 10.8pt !important; line-height: 1.3 !important; margin-bottom: 4pt !important; }} .tn h2 {{ font-size: 14pt !important; margin-top: 9pt !important; }} .tn td, .tn th {{ font-size: 10.5pt !important; padding: 3pt 6pt !important; }}</style>'
            f'<div class="tn"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:12.5pt">{TITLE} · grades 1–5 · {N_BOARDS} boards · 2 levels · {N_ITEMS} calling cards</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2>'
            f'<p>A whole-class listening and thinking game for a unit on the instrument families. You read a clue (or just the name) and students find that instrument on their 5 × 5 board and cover it. '
            f'Every board has a FREE space in the centre. There are no pictures of instruments: students work from names, clues and the family labels.</p>'
            f'<h2>Two levels</h2><ul>'
            f'<li><b>Level 1</b> (boards 1–15, pages {rg["l1"]}): {n1} instruments, nine per family. Every square shows the instrument’s name and its family label, so students practise the match. Each board holds 24 instruments, six from each family.</li>'
            f'<li><b>Level 2</b> (boards 16–30, pages {rg["l2"]}): all {N_ITEMS} instruments, twelve per family, names only. Students decide the family themselves from the clue. Six from each family on every board.</li></ul>'
            f'<h2>Different boards, fair counts</h2>'
            f'<p>No two boards are alike and no two share a winning line. Counted from the boards: every Level 1 instrument is on {min(u1.values())}'
            f'{"" if min(u1.values()) == max(u1.values()) else f" or {max(u1.values())}"} of the 15 Level 1 boards, and every Level 2 instrument is on {min(u2.values())} or {max(u2.values())} of the 15 Level 2 boards. '
            f'No line of five holds more than three instruments of one family.</p>'
            f'</div><div>'
            f'<h2>What’s inside ({rg["total"]} pages)</h2><table><tr><th>Part</th><th>Pages</th><th>Contents</th></tr>{trs}</table>'
            f'<h2>Which grade</h2><ul>'
            f'<li><b>Grades 1–2:</b> Level 1, and just say the instrument name.</li>'
            f'<li><b>Grades 2–3:</b> Level 1, reading the clue.</li>'
            f'<li><b>Grades 3–5:</b> Level 2, reading the clue and not the name.</li></ul>'
            f'<h2>Getting ready</h2><ul>'
            f'<li>Print the boards you need (pages {rg["boards"]}) single-sided; card stock or lamination lets you reuse them.</li>'
            f'<li>Print and cut the calling cards (pages {rg["calls"]}). Level 1 uses cards #1–#{n1}; Level 2 uses all {N_ITEMS}.</li>'
            f'<li>Markers: counters, buttons, paper squares.</li></ul>'
            f'<h2>Standards</h2><p>Supports identifying instruments by family (National Core Arts Standards, Music, MU:Re7.2 and MU:Cn11, elementary). Claims are modest: a vocabulary and classification game.</p>'
            f'<p class="small">No songs, lyrics, brands or copyrighted characters are used. Keyboards are left off by design; see page {rg["guide"]}.</p>'
            f'</div></div></div><div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


TIE_RULE = ("If two or more students call BINGO on the same card, they all win: every student whose line was completed by that call shares the win. "
            "For a single winner, use a tie-breaker: draw one more card from the unused pile and read its clue; the first tied student to name the instrument and its family wins. "
            "Check every winner against the calling list before you award the win.")


def howto_page(page_no):
    rg = ranges()
    n1 = len(POOL[1])
    return (f'<section class="page doc t m"><style>.hw p, .hw li {{ font-size: 13.4pt !important; line-height: 1.4 !important; margin-bottom: 7pt !important; }} .hw h2 {{ font-size: 17pt !important; margin-top: 16pt !important; }}</style>'
            f'<div class="hw"><div class="rule"><h1>How to Play</h1>'
            f'<div class="l" style="font-size:13pt">Listen, find it, cover it</div></div>'
            f'<div class="cols"><div>'
            f'<h2>The basic game</h2><ol>'
            f'<li>Choose a level. Give each student a board (pages {rg["boards"]}) and markers. Everyone covers the <b>FREE</b> space in the centre first.</li>'
            f'<li>Shuffle the calling cards (pages {rg["calls"]}): cards #1–#{n1} for Level 1, all {N_ITEMS} for Level 2. Draw one.</li>'
            f'<li>Read the <b>clue</b> aloud, or say just the name for an easier game. Students find that instrument and cover it.</li>'
            f'<li>Say the family too: “Brass!” Students on Level 1 can check it against the label on their square.</li>'
            f'<li>Show the card, then tick the instrument on the calling list (pages {rg["list"]}).</li>'
            f'<li>Five in a row wins: across, down or diagonal. The winner reads back each covered square with its family, and you check them against the list.</li></ol>'
            f'<h2>Ways to call</h2><ul>'
            f'<li><b>Clue only</b> (standard): read the clue and keep the card hidden.</li>'
            f'<li><b>Name only</b> (easier): say the instrument and its family.</li>'
            f'<li><b>Family first</b>: say the family, then the clue.</li>'
            f'<li><b>Student caller</b>: a student draws a card and calls it.</li></ul>'
            f'</div><div>'
            f'<h2>Tie rule</h2><div class="box"><p style="margin:0">{TIE_RULE}</p></div>'
            f'<h2>Game variations</h2><ul>'
            f'<li><b>Four corners</b>, <b>X</b> (both diagonals) or <b>blackout</b> (every square).</li>'
            f'<li><b>Sort it</b>: after the game, students list the instruments they covered under four family headings.</li></ul>'
            f'<h2>Keyboards?</h2><p>Piano, organ and other keyboard instruments are not in the game. Books classify them differently, so they make a good discussion question; see the family guide on page {rg["guide"]}.</p>'
            f'</div></div></div><div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


def terms_page(page_no):
    return (f'<section class="page doc lg"><div class="rule"><h1>Terms of Use</h1>'
            f'<div class="l" style="font-size:13pt">Thank you and please rate this resource</div></div>'
            f'<p>Thank you for choosing this resource. © {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use it with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Use the pages with your own students when you have a substitute teacher.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. '
            f'Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public website, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. '
            f'If something looks wrong, let me know there and I will fix it.</p>'
            f'<h2>Please rate this resource</h2><p>Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this. '
            f'Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>Layouts, boards, cards and clues: original work, {BRAND} by {STORE}. Cover art: original line art by {BRAND}.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- cover (PDF page 1)

HERO_ROW = 3    # row of board 1 shown covered on the cover (a genuine winning line, no FREE square)


def hero_board(css="display:block;width:100%;height:auto"):
    """Cover hero: the real Level 1 board 1, large, with five squares in one row covered by ring counters."""
    b = BOARDS[0]
    cov = [HERO_ROW * SIZE + c for c in range(SIZE)]
    assert b["level"] == 1 and all(b["cells"][i] is not None for i in cov) and any(set(cov) == {i for i in ln} for ln in
        [[r * SIZE + c for c in range(SIZE)] for r in range(SIZE)])
    def ring(cx, cy):
        rr = CELL * 0.45
        return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rr:.1f}" fill="{ACCENT}" fill-opacity=".38" stroke="{ACCENT}" stroke-opacity=".8" stroke-width="3"/>'
                f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rr + 1.5:.1f}" fill="none" stroke="#000" stroke-width="1.3"/>')
    g, w, h = board_grid(b, covered=cov, under=ring)
    rings = ""
    return svg(w + 4, h + 4, f'<g transform="translate(2 2)"><rect width="{w}" height="{h}" fill="#fff"/>{g}{rings}</g>', css)

def cover_page():
    rg = ranges()
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div class="panel"><div class="hb">{hero_board()}</div></div>'
            f'<div class="ctitle"><div class="a">INSTRUMENT FAMILIES</div><div class="b">BINGO</div>'
            f'<div class="c">Strings · woodwinds · brass · percussion · names and family labels, no pictures needed</div></div>'
            f'<div class="cband">Grades 1–5 <em>·</em> {N_BOARDS} boards <em>·</em> 2 levels <em>·</em> {N_ITEMS} calling cards <em>·</em> {rg["total"]} pages</div></section>')


def render_page(item, watermark=False):
    ix = page_index()
    k = item[0]
    key = item if len(item) > 1 else item[0]
    if k == "cover":
        return cover_page()
    if k == "teacher":
        return teacher_page(ix[key])
    if k == "howto":
        return howto_page(ix[key])
    if k == "guide":
        return guide_page(ix[key])
    if k == "list":
        return list_page(item[1], ix[key], watermark)
    if k == "calls":
        return calls_page(item[1], ix[key], watermark)
    if k == "board":
        return board_page(BOARDS[item[1] - 1], ix[key], watermark)
    if k == "blank":
        return blank_page(ix[key])
    if k == "terms":
        return terms_page(ix[key])
    raise KeyError(k)


PREVIEW_PICKS = [("board", 1), ("board", 16), ("calls", 0), ("list", 0)]


def preview_pages():
    return [render_page(p, watermark=True) for p in PREVIEW_PICKS]


# ---------------------------------------------------------------- square images (2000 x 2000)
SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 28px; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; }
.sq .band em { font-style: normal; color: ACCENT; }
.sq .series { position: absolute; left: 0; right: 0; bottom: 62px; background: ACCENT; color: #000; text-align: center; font-family: 'Oswald'; font-weight: 700;
              text-transform: uppercase; letter-spacing: .24em; font-size: 22px; padding: 7px 0 8px; border-top: 3px solid #000; border-bottom: 3px solid #000; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; overflow: hidden; }
.shot img { display: block; width: 100%; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 16px; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 18px; }
.swm { position: absolute; left: 50%; top: 50%; transform: translate(-50%,-50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
       color: rgba(0,0,0,.14); white-space: nowrap; letter-spacing: .06em; z-index: 9; pointer-events: none; }
.rib { position: absolute; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .05em;
       padding: 8px 22px 9px; font-size: 34px; line-height: 1; z-index: 5; }
.panel2 { position: relative; width: 1000px; background: ACCENT; border-top: 3px solid #000; border-bottom: 3px solid #000; display: flex; justify-content: center; align-items: center; }
.step { width: 290px; }
.step .num { width: 54px; height: 54px; border-radius: 50%; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 32px; text-align: center; line-height: 56px; margin: 0 auto 10px; }
.step .cap { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 25px; text-align: center; line-height: 1.05; margin-top: 12px; }
.step .cap span { display: block; font-weight: 300; text-transform: none; font-size: 19px; margin-top: 4px; line-height: 1.15; }
.step .crop { border: 2px solid #000; box-shadow: 6px 6px 0 #000; background: #fff; }
""".replace("ACCENT", ACCENT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>'
            f'<div style="position:absolute;left:-99px;top:0;opacity:0;font-family:\'Source Sans 3\'">a<b>b</b><i>c</i>'
            f'<span style="font-weight:600">d</span>'
            f'<span style="font-family:Oswald;font-weight:300">e</span><span style="font-family:Oswald;font-weight:500">f</span></div>{body}</body></html>')


def cover_square():
    rg = ranges()
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="panel2" style="margin-top:12px;height:520px">'
        f'<div style="width:480px;box-shadow:7px 7px 0 #000;margin-top:2px">{hero_board()}</div>'
        f'<div class="rib" style="left:20px;top:18px;font-size:30px;padding:7px 14px 8px;transform:rotate(-4deg)">{N_BOARDS} boards</div>'
        f'<div class="rib" style="right:20px;top:18px;font-size:30px;padding:7px 14px 8px;transform:rotate(4deg)">No prep</div></div>'
        f'<div class="hd" style="font-size:80px;margin-top:22px">Instrument Families</div>'
        f'<div class="hd" style="font-size:132px;margin-top:0px">Bingo</div>'
        f'<div class="sub" style="font-size:28px;margin-top:8px">Strings · woodwinds · brass · percussion</div>'
        f'<div class="series">{BRAND} · Music Bingo Series</div>'
        f'<div class="band">Grades 1–5 <em>·</em> {N_BOARDS} boards <em>·</em> {N_ITEMS} calling cards <em>·</em> {rg["total"]} pages</div></div>')


def preview_square_1(img1, img2):
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:70px;margin-top:18px">{N_BOARDS} boards, 2 levels</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Level 1 shows the family label; Level 2 makes students decide</div>'
        f'<div style="display:flex;gap:56px;margin-top:34px;align-items:flex-start;width:900px;justify-content:center">'
        f'<div style="width:420px"><div class="shot"><img src="{img1}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div class="lbl">Level 1: board 1<span>36 instruments, family on every square</span></div></div>'
        f'<div style="width:420px"><div class="shot"><img src="{img2}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div class="lbl">Level 2: board 16<span>All {N_ITEMS} instruments, names only</span></div></div></div>'
        f'<div class="band">{N_BOARDS} boards <em>·</em> {N_ITEMS} calling cards <em>·</em> print and play</div></div>')


def preview_square_2():
    """Thumbnail 3: how it works, three steps, drawn from the real card and board code."""
    b = BOARDS[0]
    cells = [0, 1, 5, 6]
    pid = b["cells"][1]
    it = BY_ID[pid]
    card = svg(CALL_W, CALL_H, calling_card(it, 0, 0), "display:block;width:100%;height:auto")
    w = CELL
    sub = "".join(f'<g class="bsq">{square_contents(BY_ID[b["cells"][i]], (j % 2) * w, (j // 2) * w, w, w, 1.0, 1)}</g>' for j, i in enumerate(cells))
    hit = [j for j, i in enumerate(cells) if b["cells"][i] == pid]
    disc = "".join(f'<circle cx="{(j % 2) * w + w / 2}" cy="{(j // 2) * w + w / 2}" r="{w * 0.42}" fill="{ACCENT}" fill-opacity=".82" stroke="#000" stroke-width="3"/>' for j in hit)
    grid = sub + disc + (f'<rect x="1" y="1" width="{2 * w - 2}" height="{2 * w - 2}" fill="none" stroke="#000" stroke-width="2.4"/>'
                         f'<line x1="{w}" y1="0" x2="{w}" y2="{2 * w}" stroke="#000" stroke-width="1.7"/>'
                         f'<line x1="0" y1="{w}" x2="{2 * w}" y2="{w}" stroke="#000" stroke-width="1.7"/>')
    board2 = svg(2 * w, 2 * w, grid, "display:block;width:100%;height:auto")
    scale = 0.5
    sg, w4, h4 = board_grid(b, scale=scale, covered=(0, 6, 12, 18, 24))
    board3 = svg(w4 + 2, h4 + 2, f'<g transform="translate(1 1)">{sg}</g>', "display:block;width:100%;height:auto")
    steps = [("1", card, "Read the clue", "or just say the name"), ("2", board2, "Find and cover", "Students cover the match"),
             ("3", board3, "Five in a row", "Across, down or diagonal")]
    cols = "".join(f'<div class="step"><div class="num">{n}</div><div class="crop">{img}</div><div class="cap">{a}<span>{b_}</span></div></div>'
                   for n, img, a, b_ in steps)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:72px;margin-top:20px">How it works</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Three steps, no prep beyond printing</div>'
        f'<div style="position:relative;display:flex;gap:24px;margin-top:120px;align-items:flex-start">{cols}'
        f'<div class="swm" style="font-size:160px">PREVIEW</div></div>'
        f'<div class="band">Listen <em>·</em> find <em>·</em> cover <em>·</em> bingo</div></div>')


def preview_square_3(imgs):
    rg = ranges()
    labels = [("Calling cards", f"{N_ITEMS} cards with clues"), ("Calling list", "tick boxes and answers"), ("Family guide", "four families, our convention"),
              ("How to play", "tie rule, variations"), ("Teacher notes", "levels and grades"), ("Blank board", "make your own")]
    tiles = "".join(f'<div style="width:206px"><div class="shot"><img src="{src}"></div><div class="lbl" style="margin-top:12px">{a}<span>{b}</span></div></div>'
                    for src, (a, b) in zip(imgs, labels))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:16px">Everything you need</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">{N_BOARDS} boards plus the teacher pages</div>'
        f'<div style="position:relative;display:flex;flex-wrap:wrap;gap:22px 40px;width:900px;margin-top:34px;justify-content:center">{tiles}'
        f'<div class="swm" style="font-size:140px">PREVIEW</div></div>'
        f'<div class="band">{rg["total"]} pages <em>·</em> 2 levels <em>·</em> answer list <em>·</em> teacher notes</div></div>')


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


def pdf_png(src, page, out, dpi=110):
    subprocess.run(["pdftoppm", "-png", "-r", str(dpi), "-f", str(page), "-l", str(page), "-singlefile", src, os.path.join(BUILD, out)], check=True)


def tpt_json(pages):
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": ["Music", "Instrumental Music"], "tags": TAGS, "formats": ["PDF"], "pages": pages,
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


def upload_md():
    rg = ranges()
    n = rg["total"]
    u1, u2 = appearances(BOARDS, 1), appearances(BOARDS, 2)
    n1 = len(POOL[1])
    desc = f"""Can your students sort a violin from a viola, or tell a saxophone from a trumpet? This instrument families bingo has them listen to a clue, find the instrument on their 5 × 5 board and cover it, so every call is a quick check on strings, woodwinds, brass and percussion. {N_BOARDS} different boards with a FREE space, {N_ITEMS} calling cards with read-aloud clues, two levels, and nothing to prep except printing.

WHAT'S INCLUDED ({n} pages, PDF, US Letter)
• Cover page (1 page)
• Teacher notes (1 page) and How to Play with ways to call, variations and a tie rule (1 page)
• Family guide: the four families, every instrument in the game and the classification convention (1 page)
• Calling list and answers: all {N_ITEMS} instruments with tick boxes, family and clue ({N_LIST_PAGES} pages)
• {N_ITEMS} calling cards, {CALLS_PER_PAGE} per page, each with instrument name, family label and clue ({N_CALL_PAGES} pages)
• {N_BOARDS} bingo boards, 5 × 5, one per page ({N_BOARDS} pages): Level 1 boards 1–15, Level 2 boards 16–30
• One blank board to make your own (1 page)
• Terms of use and thank-you page (1 page)

TWO LEVELS
• Level 1 (grades 1–3): {n1} instruments, nine per family, with the family label printed on every square. Six instruments from each family on every board.
• Level 2 (grades 3–5): all {N_ITEMS} instruments, twelve per family, names only, so students decide the family themselves.
Names and labels only: there are no drawings of instruments on the boards or cards. Keyboard instruments such as piano are left out on purpose because books classify them differently; the family guide explains the convention (saxophone is a woodwind, flute is a woodwind, alphorn and bugle are brass).

DIFFERENT BOARDS, FAIR COUNTS
No two boards are alike and no two share a winning line. Counted from the boards, every Level 1 instrument is on {min(u1.values())} of the 15 Level 1 boards and every Level 2 instrument is on {min(u2.values())} or {max(u2.values())} of the 15 Level 2 boards.

HOW IT WORKS
Draw a card and read the clue (or just say the instrument's name for an easier game). Students find the instrument and cover it, starting with the FREE space in the centre. Five in a row wins, and the winner reads back the covered squares with their families. Variations include four corners, X and blackout, and a tie rule is on the How to Play page.

• Grades 1-5
• Prints well in black and white
• No songs, lyrics or copyrighted characters

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week."""
    return f"""# UPLOAD: {TITLE} (TpT 144)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`.

**Evergreen** (no season; any time of year, good for instrument-family units).

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {n} pages, US Letter portrait.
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

1st, 2nd, 3rd, 4th (`1st-grade` ... `4th-grade` in tpt.json; TpT allows four grades, so grade 5 is named in the title and description only).

## 4. Subjects and tags

- Subjects: Music, Instrumental Music
- Tags: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Resource type

- Games
- Activities
- Printables

(`tools/tpt.js` does not set resource type; pick these by hand if TpT asks.)

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Re7.2 and MU:Cn11 (classifying instruments, making connections), elementary. Leave blank if unsure.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. The {n}-page single sits inside the $4.50-6.50 classroom-single band.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 pages, watermarked "PREVIEW"): Level 1 board 1, Level 2 board 16, calling cards #1-#8 and the first page of the calling list and answers.

## 9. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© {YEAR} {STORE} · {BRAND} · For single-classroom use".
- [ ] Run `node tools/tpt.js publish tpt/144-instrument-families-bingo --dry-run` first to confirm the tags and the "Other Digital Goods - No Physical Media" tax code.
"""


def build():
    os.makedirs(BUILD, exist_ok=True)
    problems = verify_data()
    if problems:
        print("\n".join(problems))
        sys.exit("data check failed; not rendering")
    full = write("resource.html", html_doc([render_page(p) for p in plan()], TITLE))
    prev = write("preview.html", html_doc(preview_pages(), "Preview"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}])
    ix = page_index()
    pdf_png(PDF, ix[("board", 1)], "board1", 120)
    pdf_png(PDF, ix[("board", 16)], "board2", 120)
    for key, name in ((("calls", 0), "t_calls"), (("list", 0), "t_list"), (("guide",), "t_guide"), (("howto",), "t_how"),
                      (("teacher",), "t_teacher"), (("blank",), "t_blank")):
        pdf_png(PDF, ix[key if len(key) > 1 else key[0]], name, 90)
    sq = [write("cover.html", cover_square()), write("p1.html", preview_square_1("board1.png", "board2.png")), write("p2.html", preview_square_2()),
          write("p3.html", preview_square_3(["t_calls.png", "t_list.png", "t_guide.png", "t_how.png", "t_teacher.png", "t_blank.png"]))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(len(plan())), f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"built {PDF} ({len(plan())} pages), {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")


# ---------------------------------------------------------------- checks
def nums(s):
    return [float(v) for v in s.split(",")]


def inside(bb, cell, m=1.5):
    return bb[0] >= cell[0] + m and bb[1] >= cell[1] + m and bb[2] <= cell[0] + cell[2] - m and bb[3] <= cell[1] + cell[3] - m


# Independent reference table (written separately from RAW) for the classification of every instrument.
REF = {
    "Strings": {"violin", "viola", "cello", "double bass", "harp", "guitar", "ukulele", "banjo", "mandolin", "bass guitar", "sitar", "lute"},
    "Woodwinds": {"flute", "piccolo", "clarinet", "oboe", "bassoon", "saxophone", "recorder", "pan flute", "bass clarinet", "english horn", "contrabassoon", "ocarina"},
    "Brass": {"trumpet", "trombone", "french horn", "tuba", "euphonium", "cornet", "bugle", "sousaphone", "flugelhorn", "bass trombone", "piccolo trumpet", "alphorn"},
    "Percussion": {"snare drum", "bass drum", "timpani", "xylophone", "glockenspiel", "triangle", "tambourine", "cymbals", "maracas", "marimba", "claves", "woodblock"},
}
NOT_ALLOWED = {"piano", "organ", "harpsichord", "keyboard", "synthesizer", "voice"}
BANNED = ("handmade", "hand-made", "hand-checked", "checked by hand", "classroom-tested", "classroom tested", "ai-generated", "ai art", "created with the help",
          "artificial intelligence", "chatgpt", "midjourney", "christmas", "hanukkah", "santa", "snow")


def verify_data():
    errs = []
    names = [it["name"].lower() for it in ITEMS]
    if len(set(names)) != len(names):
        errs.append("duplicate instrument names")
    for fam, ref in REF.items():
        got = {it["name"].lower() for it in ITEMS if it["family"] == fam}
        if got != ref:
            errs.append(f"{fam}: pool differs from the reference table: extra {sorted(got - ref)}, missing {sorted(ref - got)}")
    if any(n in NOT_ALLOWED for n in names):
        errs.append("a keyboard instrument is in the pool (convention: left out)")
    if (len(POOL[1]), len(POOL[2])) != (36, 48):
        errs.append("pool sizes should be 36 and 48")
    for fam in FAMILIES:
        if sum(1 for i in POOL[1] if BY_ID[i]["family"] == fam) != 9 or sum(1 for i in POOL[2] if BY_ID[i]["family"] == fam) != 12:
            errs.append(f"{fam}: expected 9 Level 1 and 12 Level 2 instruments")
    for it in ITEMS:
        c = it["clue"].lower()
        for o in names:
            if re.search(r"\b" + re.escape(o) + r"\b", c):
                errs.append(f"clue of {it['name']} names the instrument '{o}'")
        if not c.strip().endswith("."):
            errs.append(f"clue of {it['name']} should end with a full stop")
    # boards
    if len(BOARDS) != N_BOARDS:
        errs.append("board count")
    seen, seen_sets, seen_lines = set(), set(), set()
    for b in BOARDS:
        cells = b["cells"]
        if len(cells) != 25 or cells[FREE_AT] is not None or sum(c is None for c in cells) != 1:
            errs.append(f"board {b['n']}: FREE space not alone in the centre")
        ids = [c for c in cells if c is not None]
        if len(set(ids)) != 24:
            errs.append(f"board {b['n']}: repeated instrument")
        if not set(ids) <= set(POOL[b["level"]]):
            errs.append(f"board {b['n']}: instrument outside the Level {b['level']} pool")
        for fam in FAMILIES:
            if sum(BY_ID[i]["family"] == fam for i in ids) != PER_FAMILY:
                errs.append(f"board {b['n']}: not six {fam}")
        if tuple(cells) in seen:
            errs.append(f"board {b['n']}: duplicate layout")
        seen.add(tuple(cells))
        if frozenset(ids) in seen_sets:
            errs.append(f"board {b['n']}: same item set as another board")
        seen_sets.add(frozenset(ids))
        if not line_ok(cells):
            errs.append(f"board {b['n']}: a line has four or more of one family")
        for ln in lines_of(cells):
            k = frozenset(ln)
            if k in seen_lines:
                errs.append(f"board {b['n']}: a winning line is shared with another board")
            seen_lines.add(k)
    for lv, rg_ in ((1, 3), (2, 2)):
        u = appearances(BOARDS, lv)
        if max(u.values()) - min(u.values()) > 1:
            errs.append(f"Level {lv}: appearances not balanced ({min(u.values())}-{max(u.values())})")
        if min(u.values()) == 0:
            errs.append(f"Level {lv}: an instrument is on no board")
    return errs


def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(ln.split()[0], ln.split()[-5]) for ln in out]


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
    import numpy as np
    from PIL import Image
    errs = []
    prefix = os.path.join(BUILD, "rk")
    for f in os.listdir(BUILD) if os.path.isdir(BUILD) else []:
        if f.startswith("rk-"):
            os.remove(os.path.join(BUILD, f))
    subprocess.run(["pdftoppm", "-r", "96", "-gray", "-png", path, prefix], check=True)
    files = sorted(f for f in os.listdir(BUILD) if f.startswith("rk-"))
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
        if i > 0:
            long_rows = np.where(rowdark > 0.8 * W * 0.88)[0]
            low = [r for r in long_rows if r > H * 0.85]
            if not low:
                errs.append(f"{label} p{i + 1}: footer rule not found")
                continue
            rule = low[-1]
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
        if best > 0.12 * H:
            errs.append(f"{label} p{i + 1}: blank band of {best}px ({best / H:.0%} of the page)")
    for f in files:
        os.remove(os.path.join(BUILD, f))
    return errs


def layout_errors():
    """Every measured text box and pill sits inside its cell; board squares and cards hold the right names."""
    errs = []
    html_all = html_doc([render_page(p) for p in plan()])
    for m in re.finditer(r'<(?:text|rect)[^>]*data-bb="([^"]+)"[^>]*?(?:data-cell="([^"]+)")?[^>]*>', html_all):
        pass
    for m in re.finditer(r'<(text|rect)\b([^>]*)>', html_all):
        a = dict(re.findall(r'([\w-]+)="([^"]*)"', m.group(2)))
        if "data-bb" in a and "data-cell" in a:
            if not inside(nums(a["data-bb"]), nums(a["data-cell"])):
                errs.append(f"text/pill '{unescape(a.get('data-s', a.get('class', '')))}' leaves its cell")
    for b in BOARDS:
        h = board_page(b, 0)
        got = [int(x) for x in re.findall(r'class="nm" data-id="(\d+)"', h)]
        want = [c for c in b["cells"] if c is not None]
        # two-line names add a second text per square: compare as sets and count squares
        if set(got) != set(want):
            errs.append(f"board {b['n']}: drawn names differ from the board data")
        for cid in want:
            it = BY_ID[cid]
            parts = re.findall(r'class="nm" data-id="%d" data-s="([^"]*)"' % cid, h)
            if " ".join(unescape(p) for p in parts) != it["name"].upper():
                errs.append(f"board {b['n']}: square for {it['name']} shows {parts}")
        pills = len(re.findall(r'class="pill"', h))
        if pills != (24 if b["level"] == 1 else 0):
            errs.append(f"board {b['n']}: {pills} family labels")
        if b["level"] == 1:
            fams = re.findall(r'<g class="bsq" data-id="(\d+)"[^>]*>.*?</g>', h)
            for cid, lab in re.findall(r'data-id="(\d+)" data-cell[^>]*>(?:(?!</g>).)*?letter-spacing="[\d.]+">([A-Z]+)</text></g>', h):
                if BY_ID[int(cid)]["family"].upper() != lab:
                    errs.append(f"board: label {lab} on {BY_ID[int(cid)]['name']}")
    for k in range(N_CALL_PAGES):
        h = calls_page(k, 0)
        for cid in IDS[k * CALLS_PER_PAGE:(k + 1) * CALLS_PER_PAGE]:
            it = BY_ID[cid]
            if f'class="cn" data-id="{cid}" data-s="{escape(it["name"].upper())}"' not in h:
                errs.append(f"card #{cid}: name missing")
            n_lines = len(re.findall(r'class="cl" data-id="%d"' % cid, h))
            if n_lines > 4:
                errs.append(f"card #{cid}: clue runs to {n_lines} lines")
            if f'>{it["family"].upper()}</text>' not in h.split(f'data-card="{cid}"')[1].split("data-card=")[0]:
                errs.append(f"card #{cid}: family label missing")
    for k in range(N_LIST_PAGES):
        h = list_page(k, 0)
        for cid in IDS[k * LIST_ROWS:(k + 1) * LIST_ROWS]:
            if BY_ID[cid]["name"].upper() not in unescape(h):
                errs.append(f"list: {BY_ID[cid]['name']} missing")
            if len(re.findall(r'class="dl" data-id="%d"' % cid, h)) > 3:
                errs.append(f"list: clue of #{cid} too long")
    return errs


def verify_files():
    errs = []
    from pypdf import PdfReader
    from PIL import Image
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON]:
        if not os.path.exists(p):
            errs.append(f"missing {os.path.basename(p)}")
    if errs:
        return errs
    g = os.path.getmtime(os.path.join(HERE, "gen.py"))
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON]:
        if os.path.getmtime(p) < g:
            errs.append(f"{os.path.basename(p)} is older than gen.py: rebuild")
    for path, items in ((PDF, plan()), (PREVIEW_PDF, PREVIEW_PICKS)):
        rd = PdfReader(path)
        if len(rd.pages) != len(items):
            errs.append(f"{os.path.basename(path)}: {len(rd.pages)} pages, expected {len(items)}")
        for i, pg in enumerate(rd.pages):
            w, h = float(pg.mediabox.width), float(pg.mediabox.height)
            if abs(w - 612) > 1 or abs(h - 792) > 1:
                errs.append(f"{os.path.basename(path)} p{i + 1}: {w:.0f}x{h:.0f}pt, expected 612x792 (US Letter)")
        errs += footer_errors(path)
        fonts = pdf_fonts(path)
        for name, emb in fonts:
            if emb != "yes":
                errs.append(f"{os.path.basename(path)}: font {name} not embedded")
        names = " ".join(n for n, _ in fonts).lower().replace(" ", "")
        for fam in ("oswald", "sourcesans3"):
            if fam not in names:
                errs.append(f"{os.path.basename(path)}: {fam} not found in PDF fonts")
    errs += raster_errors(PDF, "product")
    rd = PdfReader(PDF)
    txt = [pg.extract_text().replace("\n", " ") for pg in rd.pages]
    ix = page_index()
    rg = ranges()
    for i, t in enumerate(txt):
        if i > 0 and "Brian Lotze · Hudson Beat" not in t:
            errs.append(f"page {i + 1}: footer missing")
    for b in BOARDS:
        t = txt[ix[("board", b["n"])] - 1]
        if f"Board {b['n']} of {N_BOARDS}" not in t or f"LEVEL {b['level']}" not in t.upper():
            errs.append(f"board {b['n']}: page lacks its label")
        flat = re.sub(r"\s+", " ", t).upper()
        for cid in b["cells"]:
            if cid is not None and BY_ID[cid]["name"].upper() not in flat:
                errs.append(f"board {b['n']}: PDF text lacks {BY_ID[cid]['name']}")
        if b["level"] == 1:
            for cid in b["cells"]:
                if cid is not None and BY_ID[cid]["family"].upper() not in flat.replace(" ", ""):
                    errs.append(f"board {b['n']}: PDF text lacks the family of {BY_ID[cid]['name']}")
    found = {int(m) for k in range(N_CALL_PAGES) for m in re.findall(r"#(\d+)", txt[ix[("calls", k)] - 1])}
    if not set(IDS) <= found:
        errs.append(f"calling-card pages missing #{sorted(set(IDS) - found)}")
    foundl = {int(m) for k in range(N_LIST_PAGES) for m in re.findall(r"#(\d+)", txt[ix[("list", k)] - 1])}
    if not set(IDS) <= foundl:
        errs.append(f"calling-list pages missing #{sorted(set(IDS) - foundl)}")
    where = {}
    for i, t in enumerate(txt, 1):
        if i == 1:
            continue
        for key, needle in (("teacher", "Teacher Notes"), ("howto", "How to Play"), ("guide", "Family Guide"), ("terms", "Terms of Use")):
            if needle.upper() in t[:240].upper():
                where.setdefault(key, i)
    for key in ("teacher", "howto", "guide", "terms"):
        if where.get(key) != ix[key]:
            errs.append(f"page reference for {key}: plan says {ix[key]}, the PDF has it on {where.get(key)}")
    tn = txt[ix["teacher"] - 1]
    for need in (rg["boards"], rg["calls"], rg["list"], str(rg["guide"]), f"{rg['total']} pages", f"{N_BOARDS} boards", f"{N_ITEMS} calling cards", "2 levels"):
        if str(need).lower() not in tn.lower():
            errs.append(f"teacher notes: '{need}' not found")
    gd = txt[ix["guide"] - 1]
    for it in ITEMS:
        if it["name"] not in gd:
            errs.append(f"family guide lacks {it['name']}")
    for need in ("piano", "saxophone is a woodwind"):
        if need not in gd.lower():
            errs.append(f"family guide lacks the convention note ('{need}')")
    how = txt[ix["howto"] - 1]
    for need in ("same card, they all win", "tie-breaker"):
        if need not in how:
            errs.append(f"how to play: '{need}' not found")
    cover = txt[0].upper()
    for need in ("INSTRUMENT FAMILIES", "BINGO", f"{N_BOARDS} BOARDS", "2 LEVELS", f"{N_ITEMS} CALLING CARDS", f"{rg['total']} PAGES", "GRADES 1–5"):
        if need not in cover:
            errs.append(f"cover page text lacks '{need}'")
    ptxt = [PdfReader(PREVIEW_PDF).pages[i].extract_text() for i in range(len(PREVIEW_PICKS))]
    if sum("PREVIEW" in t for t in ptxt) != len(PREVIEW_PICKS):
        errs.append("preview PDF: watermark missing on some pages")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        if Image.open(p).size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000")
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
    tagopts = set(json.load(open(os.path.join(TPT, "TAG-OPTIONS.json")))["options"])
    if not set(tj["tags"]) <= tagopts:
        errs.append("a tag is not in TAG-OPTIONS.json")
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    else:
        title = m.group(1).strip()
        if len(title) > 80:
            errs.append(f"UPLOAD.md: title is {len(title)} chars (max 80)")
        if title != LISTING_TITLE or not title.startswith("Instrument Families Bingo"):
            errs.append("UPLOAD.md: title differs from LISTING_TITLE")
    m2 = re.search(r"^## 2\. Description\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m2:
        errs.append("UPLOAD.md: description block missing")
    else:
        d = m2.group(1)
        if f"({rg['total']} pages" not in d:
            errs.append("UPLOAD.md: description page count does not match the PDF")
        inc = d.split("WHAT'S INCLUDED")[1].split("TWO LEVELS")[0]
        tot = sum(int(x) for x in re.findall(r"\((\d+) pages?\)", inc))
        if tot != rg["total"]:
            errs.append(f"UPLOAD.md: included page counts add to {tot}, PDF has {rg['total']}")
        if "Please leave a rating" not in d or "Follow the Hudson Beat store" not in d:
            errs.append("UPLOAD.md: standard closing lines missing")
        if "?" not in d.split("\n")[0]:
            errs.append("UPLOAD.md: description should open with the teacher's problem")
        for need in (f"{N_BOARDS} different boards", f"{N_ITEMS} calling cards", "two levels", "Grades 1-5"):
            if need not in d:
                errs.append(f"UPLOAD.md: description lacks '{need}'")
    for need in (f"${PRICE}", f"{len(rd.pages)} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    if "please rate" not in txt[ix["terms"] - 1].lower():
        errs.append("terms page lacks the thank-you / please-rate wording")
    hay = " ".join(txt).lower() + " " + up.lower()
    for word in BANNED:
        if re.search(r"\b" + re.escape(word) + r"\b", hay):
            errs.append(f"text mentions '{word}'")
    for f in ("release", "uploaded", "QA.md"):
        if os.path.exists(os.path.join(HERE, f)):
            errs.append(f"{f} exists: not written by the builder")
    return errs


def check():
    errs = verify_data() + layout_errors() + verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:60]))
        sys.exit(1)
    u1, u2 = appearances(BOARDS, 1), appearances(BOARDS, 2)
    print(f"CHECK OK: {N_ITEMS} instruments ({len(POOL[1])} Level 1, {N_ITEMS} Level 2) match the independent family table (no keyboards); clues name no instrument; "
          f"{N_BOARDS} boards of 24 instruments (six per family) plus a centred FREE space: all layouts and item sets different, no shared winning line, "
          f"no line with four of one family, Level 1 items on {min(u1.values())}-{max(u1.values())} boards, Level 2 items on {min(u2.values())}-{max(u2.values())}; "
          f"every name, family label, card and list row matched to its data and every text box inside its cell; PDF {len(plan())} Letter pages "
          f"(footer gap >= 8px, no blank band > 12%), preview {len(PREVIEW_PICKS)} watermarked pages, fonts embedded; images 2000x2000; tpt.json and UPLOAD.md ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
