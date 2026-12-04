#!/usr/bin/env python3
"""Music Review Game Board, quiz game show style (TpT 108): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify the questions, answer keys, drawn notation, cards, pages, fonts and files

A printable team review game: a 5 x 5 board (5 categories x 100-500 points), 25 question cards (one per square), a Final Round
card with wager slips, wall / pocket-chart tiles, team score sheets, a blank board and blank cards, how to play, teacher notes
and a two-page answer key.

Categories: Note Names (treble clef), Rhythm and Counting, Symbols and Terms, Instrument Families (words only), History and Composers.
Notation is drawn in code (Bravura glyphs, lines, curves). `--check` re-reads every drawn note from its coordinates: note names are
recomputed from the staff position (clef, line or space, ledger lines, sharp), beats are recomputed from heads, stems, dots, beams
and rests, and both are compared with the answer key. Every square, card, key row and page is decoded and matched.
No AI art, no real-world objects (no instrument pictures), no generated images: only notation, type and geometric shapes.
"""
import json
import math
import os
import re
import subprocess
import sys
from html import escape, unescape

from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "music-review-game-board-quiz-game-show-style"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#F4B63A"            # this product's single accent (gold)
TITLE = "Music Review Game Board"
PRICE = "5.00"
DISCLOSURE = "Created with the help of digital and AI tools. Notation and answer keys are verified before release."
LISTING_TITLE = "Music Review Game Board | Quiz Game Show Style | Fun Friday | No Prep | Gr 3-6"
TAGS = ["Games", "Activities", "Printables", "Task Cards", "Test Preparation"]
GRADES = ["3rd-grade", "4th-grade", "5th-grade", "6th-grade"]
BANNED = ["jeo" + "pardy", "trebek", "daily dou" + "ble", "dou" + "ble jeo"]     # the TV show's name and trademarks must never appear


# ---------------------------------------------------------------- font metrics (read from the shipped font files)
def fq(f):
    return f"&apos;{f}&apos;" if " " in f else f


class FM:
    """Advance widths and cap height of one font file, for fitting text without a browser."""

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
SS7 = FM("source-sans-3-latin-700-normal.woff2")
SSI = FM("source-sans-3-latin-400-italic.woff2")     # the italic is drawn bold (synthesized) for D.C., D.S., Fine and tempo words

_BR = TTFont(os.path.join(FONTS, "bravura.woff2"))
_BRG, _BRC = _BR.getGlyphSet(), _BR.getBestCmap()
SP = _BR["head"].unitsPerEm / 4.0                     # font units per staff space (1 em = 4 spaces)


def gbox(cp):
    """Bravura glyph box in staff spaces, y up from the baseline: (x0, y0, x1, y1, advance)."""
    g = _BRC[cp]
    bp = BoundsPen(_BRG)
    _BRG[g].draw(bp)
    x0, y0, x1, y1 = bp.bounds
    return x0 / SP, y0 / SP, x1 / SP, y1 / SP, _BRG[g].width / SP



# ---------------------------------------------------------------- the questions (card number = position; answer keys are re-derived by --check)
CATS = ["Note Names", "Rhythm and Counting", "Symbols and Terms", "Instrument Families", "History and Composers"]
CAT_SUB = ["Treble clef", "Count the beats", "Signs and Italian words", "Strings, woodwinds, brass, percussion", "Composers and styles"]
VALUES = [100, 200, 300, 400, 500]
LETTERS = "CDEFGAB"

# kind: notes (spec = pitches on a treble staff), rhythm (spec = token string), glyph (spec = symbol key), text (words only)
# rhythm tokens: q quarter note (1 beat), r quarter rest (1), h half note (2), w whole note (4), D dotted half (3),
#                e two eighth notes joined by a beam (0.5 + 0.5 = 1)
_Q = [
    (0, 100, "notes", ["G4"], "Name this note.", "G", "On the 2nd line of the treble staff, the line the clef curls around."),
    (0, 200, "notes", ["C5"], "Name this note.", "C", "In the 3rd space of the treble staff."),
    (0, 300, "notes", ["E4", "G4", "B4"], "Name these three notes, left to right.", "E, G, B", "Bottom line, 2nd line and middle line: E, G, B."),
    (0, 400, "notes", ["C4"], "Name this note. It sits on a short line below the staff.", "C (middle C)", "On the 1st ledger line below the staff: middle C."),
    (0, 500, "notes", ["F#5"], "Name this note. Read the sharp too.", "F sharp", "Top line of the staff is F; the sharp raises it by a half step."),
    (1, 100, "rhythm", "h", "A quarter note gets 1 beat. How many beats does this note get?", "2 beats", "A half note lasts as long as 2 quarter notes."),
    (1, 200, "rhythm", "w", "A quarter note gets 1 beat. How many beats does this note get?", "4 beats", "A whole note lasts as long as 4 quarter notes."),
    (1, 300, "rhythm", "hqr", "How many beats in all? Count the rest too.", "4 beats", "Half note 2 + quarter note 1 + quarter rest 1 = 4."),
    (1, 400, "rhythm", "D", "This note has a dot. How many beats does it get?", "3 beats", "Half note 2 + half of 2 for the dot = 3."),
    (1, 500, "rhythm", "eqD", "How many beats in all?", "5 beats", "Two eighths 1 + quarter note 1 + dotted half 3 = 5."),
    (2, 100, "glyph", "f", "What does this dynamic mark mean?", "Loud (forte)", "f stands for forte, the Italian word for loud."),
    (2, 200, "glyph", "fermata", "What does the sign over this note tell you to do?", "Hold the note longer (fermata)", "A fermata means hold the note longer than its written value."),
    (2, 300, "text", None, "Which tempo word means slow: allegro, adagio or presto?", "Adagio", "Adagio is slow. Allegro is fast and presto is very fast."),
    (2, 400, "glyph", "repeat", "What do the dotted bar lines at each end tell you to do?", "Repeat: play the music again", "Repeat signs: go back and play the music between them again."),
    (2, 500, "glyph", "tie", "What is this curved line between two notes called?", "A tie", "A tie joins two notes of the same pitch into one long note."),
    (3, 100, "text", None, "Violin, viola, cello and double bass belong to which instrument family?", "Strings", "These instruments make sound with bows or plucked strings."),
    (3, 200, "text", None, "Trumpet, trombone and tuba belong to which instrument family?", "Brass", "Brass players buzz their lips into a metal mouthpiece."),
    (3, 300, "text", None, "Snare drum, xylophone and triangle belong to which instrument family?", "Percussion", "Percussion instruments are struck, shaken or scraped."),
    (3, 400, "text", None, "Which of these is NOT a brass instrument: trumpet, trombone, clarinet or tuba?", "Clarinet", "The clarinet is a woodwind; the other three are brass."),
    (3, 500, "text", None, "Which bowed string instrument is the largest and lowest-sounding: violin, viola, cello or double bass?", "Double bass", "The double bass is the largest and lowest of the bowed strings."),
    (4, 100, "text", None, "Which composer wrote the ballet The Nutcracker?", "Tchaikovsky", "Pyotr Ilyich Tchaikovsky; The Nutcracker is from 1892."),
    (4, 200, "text", None, "Which composer wrote a famous Fifth Symphony that begins with four notes: short, short, short, long?", "Beethoven", "Ludwig van Beethoven, Symphony No. 5."),
    (4, 300, "text", None, "Which Italian composer wrote The Four Seasons, four violin concertos named for the seasons?", "Vivaldi", "Antonio Vivaldi, an Italian composer (born in Venice)."),
    (4, 400, "text", None, "Scott Joplin, who wrote The Entertainer, helped make which style of syncopated piano music popular?", "Ragtime", "Scott Joplin was called the King of Ragtime."),
    (4, 500, "text", None, "Johann Sebastian Bach was born in 1685 in which German town: Eisenach, Bonn or Leipzig?", "Eisenach", "Bach was born in Eisenach in 1685 (Beethoven was born in Bonn)."),
]
QS = [dict(id=i + 1, cat=c, pts=p, kind=k, spec=s, text=t, ans=a, why=w) for i, (c, p, k, s, t, a, w) in enumerate(_Q)]
BYCP = {(q["cat"], q["pts"]): q for q in QS}
N_Q = len(QS)
FINAL = dict(id=26, cat=0, pts=0, kind="notes", spec=["F4", "A4", "C5", "E5"],
             text="Name the four notes in order, left to right. Together they spell a word.", ans="F, A, C, E (the word FACE)",
             why="All four notes are in spaces of the treble staff: F, A, C, E spell FACE.")
ALLQ = QS + [FINAL]
QBY = {q["id"]: q for q in ALLQ}


# ---------------------------------------------------------------- notation helpers (staff space units; y down, top staff line y = 0)
CP = dict(head=0xE0A4, half=0xE0A3, whole=0xE0A2, dot=0xE1E7, qrest=0xE4E5, gclef=0xE050, sharp=0xE262, fermata=0xE4C0, f=0xE522)
SW = 0.16
STEM_W = 0.13
STEM_LEN = 3.5
LEDGER_W = 0.2
BEAM_T = 0.5
HEAD_W = gbox(CP["head"])[4]


def dia(p):
    return int(p[-1]) * 7 + LETTERS.index(p[0])


def step_of(p):
    """Half-spaces above the bottom line of the treble staff (bottom line = E4 = 0, top line F5 = 8)."""
    return dia(p) - dia("E4")


def pitch_letter(st):
    d = dia("E4") + st
    return LETTERS[d % 7], d // 7


def ledger_steps(st):
    if st <= -2:
        return list(range(-2, st - 1, -2))
    if st >= 10:
        return list(range(10, st + 1, 2))
    return []


class Fig:
    def __init__(self, pref=11.0):
        self.p, self.bb, self.maxw, self.pref = [], [1e9, 1e9, -1e9, -1e9], 0.0, pref

    def ext(self, x0, y0, x1, y1):
        b = self.bb
        b[0], b[1], b[2], b[3] = min(b[0], x0), min(b[1], y0), max(b[2], x1), max(b[3], y1)

    def line(self, x1, y1, x2, y2, w=SW, cls="ln", extra=""):
        self.p.append(f'<line class="{cls}" x1="{x1:.3f}" y1="{y1:.3f}" x2="{x2:.3f}" y2="{y2:.3f}" stroke="#000" stroke-width="{w}" {extra}/>')
        self.ext(min(x1, x2) - w / 2, min(y1, y2) - w / 2, max(x1, x2) + w / 2, max(y1, y2) + w / 2)
        self.maxw = max(self.maxw, w)

    def rect(self, x, y, w, h, cls="bm"):
        self.p.append(f'<rect class="{cls}" x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" fill="#000"/>')
        self.ext(x, y, x + w, y + h)
        self.maxw = max(self.maxw, min(w, h))

    def glyph(self, cp, x, y, cls="gl", extra="", size=4):
        k = size / 4.0
        x0, y0, x1, y1, _ = (v * k for v in gbox(cp))
        self.p.append(f'<text class="{cls}" data-cp="{cp:X}" x="{x:.3f}" y="{y:.3f}" font-family="Bravura" font-size="{size}" fill="#000" {extra}>&#x{cp:X};</text>')
        self.ext(x + x0, y - y1, x + x1, y - y0)

    def staff(self, x0, x1):
        for i in range(5):
            self.line(x0, i, x1, i, SW, "sl")

    def dots(self, x):
        for y in (1.5, 2.5):
            self.p.append(f'<circle class="rd" cx="{x:.3f}" cy="{y}" r="0.2" fill="#000"/>')
            self.ext(x - 0.2, y - 0.2, x + 0.2, y + 0.2)

    def bar(self, x, w=SW, cls="bl"):
        self.line(x, -SW / 2, x, 4 + SW / 2, w, cls)

    def note(self, x, st, acc=False):
        """Quarter note on the five-line staff, head left edge at x. Stem up (right side) below the middle line, else down (left side)."""
        y = 4 - st / 2
        for ls in ledger_steps(st):
            ly = 4 - ls / 2
            self.line(x - 0.4, ly, x + HEAD_W + 0.4, ly, LEDGER_W, "ld")
        if acc:
            self.glyph(CP["sharp"], x - gbox(CP["sharp"])[4] - 0.3, y, "gl", 'data-acc="1"')
        self.glyph(CP["head"], x, y, "nh", f'data-step="{st}"')
        if st < 4:
            sx = x + HEAD_W - STEM_W / 2
            self.line(sx, y - 0.168, sx, y - STEM_LEN, STEM_W, "sm", 'data-dir="up"')
        else:
            sx = x + STEM_W / 2
            self.line(sx, y + 0.168, sx, y + STEM_LEN, STEM_W, "sm", 'data-dir="down"')
        return x + HEAD_W / 2

    def curve(self, p0, p2, dirn, apex, cls):
        mx, my = (p0[0] + p2[0]) / 2, (p0[1] + p2[1]) / 2
        c1 = (mx, my + dirn * 2 * apex)
        c2 = (mx, my + dirn * 2 * (apex - 0.34))
        self.p.append(f'<path class="{cls}" data-dir="{dirn}" d="M{p0[0]:.3f} {p0[1]:.3f} Q{c1[0]:.3f} {c1[1]:.3f} {p2[0]:.3f} {p2[1]:.3f} '
                      f'Q{c2[0]:.3f} {c2[1]:.3f} {p0[0]:.3f} {p0[1]:.3f}Z" fill="#000"/>')
        for t in [i / 20 for i in range(21)]:
            for c in (c1, c2):
                self.ext((1 - t) ** 2 * p0[0] + 2 * t * (1 - t) * c[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * t * (1 - t) * c[1] + t * t * p2[1],
                         (1 - t) ** 2 * p0[0] + 2 * t * (1 - t) * c[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * t * (1 - t) * c[1] + t * t * p2[1])
        self.ext(p0[0], p0[1], p2[0], p2[1])


def fig_notes(pitches):
    f = Fig(15.0)
    n = len(pitches)
    xs = [5.0 + 3.4 * i for i in range(n)]
    f.staff(0, xs[-1] + 3.6)
    f.glyph(CP["gclef"], 0.35, 3, "cf")
    for x, p in zip(xs, pitches):
        f.note(x + (0.9 if "#" in p else 0), step_of(p.replace("#", "")), acc="#" in p)
    return f


def fig_rhythm(tokens):
    """One-line rhythm staff (all stems up, as on a one-line percussion staff); the staff line is y = 0."""
    f = Fig(16.0)
    x = 1.2
    xs = []
    for t in tokens:
        xs.append(x)
        if t == "w":
            f.glyph(CP["whole"], x, 0, "nh", 'data-onset="1"')
            x += 4.4
        elif t in "hqD":
            f.glyph(CP["half"] if t in "hD" else CP["head"], x, 0, "nh", 'data-onset="1"')
            sx = x + HEAD_W - STEM_W / 2
            f.line(sx, -0.168, sx, -STEM_LEN, STEM_W, "sm", 'data-dir="up"')
            if t == "D":
                f.glyph(CP["dot"], x + HEAD_W + 0.35, -0.5, "dt", 'data-dot="1"')
            x += 3.2 if t == "q" else 4.0 if t == "h" else 4.8
        elif t == "r":
            f.glyph(CP["qrest"], x, 0, "rs")
            x += 3.2
        elif t == "e":
            f.glyph(CP["head"], x, 0, "nh", 'data-onset="1"')
            f.glyph(CP["head"], x + 2.9, 0, "nh", 'data-onset="1"')
            sx1, sx2 = x + HEAD_W - STEM_W / 2, x + 2.9 + HEAD_W - STEM_W / 2
            f.line(sx1, -0.168, sx1, -STEM_LEN, STEM_W, "sm", 'data-dir="up"')
            f.line(sx2, -0.168, sx2, -STEM_LEN, STEM_W, "sm", 'data-dir="up"')
            f.rect(sx1 - STEM_W / 2, -STEM_LEN, sx2 - sx1 + STEM_W, BEAM_T, "bm")
            x += 5.0
    f.line(0, 0, x - 0.4, 0, SW, "sl")
    return f


def fig_glyph(key):
    f = Fig(11.5)
    if key == "f":
        f.pref = 24.0
        f.glyph(CP["f"], 0, 0, "gl", 'data-sym="f"')
    elif key == "fermata":
        f.staff(0, 7.0)
        hx = f.note(2.9, 4)
        f.glyph(CP["fermata"], hx - 1.21, -1.2, "gl", 'data-art="above"')
    elif key == "repeat":
        f.pref = 12.0
        f.staff(0, 12.2)
        f.bar(0.25, 0.5, "tk")
        f.bar(0.95)
        f.dots(1.55)
        f.note(4.1, 2)
        f.note(7.0, 4)
        f.dots(10.65)
        f.bar(11.25)
        f.bar(11.95, 0.5, "tk")
    elif key == "tie":
        f.staff(0, 8.6)
        a = f.note(2.0, 0)
        b = f.note(5.6, 0)
        f.curve((a, 4.75), (b, 4.75), +1, 0.95, "tc")
    else:
        raise KeyError(key)
    return f


def fig_of(q):
    return {"notes": lambda: fig_notes(q["spec"]), "rhythm": lambda: fig_rhythm(q["spec"]), "glyph": lambda: fig_glyph(q["spec"])}.get(q["kind"], lambda: None)()


FIGS = {q["id"]: fig_of(q) for q in ALLQ}


def place(qid, zx, zy, zw, zh, k=1.0, pad=6.0, cls="card"):
    """Draw the figure of question qid centred in the zone at its preferred size or the largest that fits, with `pad` clear (never less than the stroke)."""
    f = FIGS[qid]
    bx0, by0, bx1, by1 = f.bb
    bw, bh = bx1 - bx0, by1 - by0
    s = min(f.pref * k, (zw - 2 * pad) / bw, (zh - 2 * pad) / bh)
    for _ in range(6):
        pd = max(pad, f.maxw * s)
        s2 = min(f.pref * k, (zw - 2 * pd) / bw, (zh - 2 * pd) / bh)
        if abs(s2 - s) < 1e-4:
            break
        s = s2
    tx = zx + zw / 2 - s * (bx0 + bx1) / 2
    ty = zy + zh / 2 - s * (by0 + by1) / 2
    bb = (tx + s * bx0, ty + s * by0, tx + s * bx1, ty + s * by1)
    return (f'<g class="sy {cls}" data-qid="{qid}" data-bb="{",".join(f"{v:.2f}" for v in bb)}" data-zone="{zx:.2f},{zy:.2f},{zw:.2f},{zh:.2f}" '
            f'data-sw="{f.maxw * s:.2f}" transform="translate({tx:.2f} {ty:.2f}) scale({s:.4f})">{"".join(f.p)}</g>')
# ---------------------------------------------------------------- html scaffolding (from 003 / 103)
def font_css():
    f = os.path.relpath(FONTS, BUILD)
    faces = [("Oswald", 300, "normal", "oswald-latin-300-normal"), ("Oswald", 500, "normal", "oswald-latin-500-normal"),
             ("Oswald", 700, "normal", "oswald-latin-700-normal"),
             ("Source Sans 3", 400, "normal", "source-sans-3-latin-400-normal"),
             ("Source Sans 3", 400, "italic", "source-sans-3-latin-400-italic"),
             ("Source Sans 3", 600, "normal", "source-sans-3-latin-600-normal"),
             ("Source Sans 3", 700, "normal", "source-sans-3-latin-700-normal"),
             ("Bravura", 400, "normal", "bravura")]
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
.doc h2 .acc { color: ACCENT; }
.doc p, .doc li { font-size: 10.6pt; line-height: 1.34; margin: 0 0 4pt; }
.doc ul, .doc ol { margin: 0 0 4pt; padding-left: 15pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 6pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 10.5pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 3pt 6pt; text-align: left; vertical-align: middle; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 10pt; background: #000; color: #fff; }
.doc.lg p, .doc.lg li { font-size: 12.3pt; line-height: 1.38; margin: 0 0 5pt; }
.doc.lg h2 { font-size: 15.5pt; margin: 14pt 0 5pt; }
.doc.lg table { font-size: 11.6pt; }
.doc.lg td, .doc.lg th { padding: 5pt 7pt; }
.doc.t p, .doc.t li { font-size: 11.6pt; line-height: 1.32; }
.doc.t h2 { font-size: 14pt; margin: 10pt 0 4pt; }
.doc.t table { font-size: 10.3pt; }
.doc.t td, .doc.t th { padding: 2.2pt 5pt; }
.doc.xl p, .doc.xl li { font-size: 12.6pt; }
.doc.m p, .doc.m li { font-size: 12.2pt; }
.doc.m h2 { font-size: 14.6pt; }
.cb { display: inline-block; width: 9pt; height: 9pt; border: 1pt solid #000; margin-right: 3pt; vertical-align: -1pt; }
.cols { display: flex; gap: 22pt; }
.cols > div { flex: 1; }
.small { font-size: 9pt !important; color: #333; }
.box { border: 1.4pt solid #000; border-radius: 6pt; padding: 7pt 10pt; margin: 6pt 0; }
.cover { align-items: center; justify-content: space-between; padding: 0.55in 0.6in 0.5in; }
.store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.ctitle { text-align: center; }
.ctitle .a { font-family: 'Oswald'; font-weight: 700; font-size: 36pt; line-height: 1; letter-spacing: .02em; }
.ctitle .b { font-family: 'Oswald'; font-weight: 700; font-size: 96pt; line-height: .95; letter-spacing: .01em; }
.ctitle .c { font-family: 'Oswald'; font-weight: 300; font-size: 16pt; margin-top: 8pt; }
.cband { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 14pt;
         letter-spacing: .08em; text-transform: uppercase; padding: 8pt 0 9pt; border-radius: 4pt; }
.cband em { font-style: normal; color: ACCENT; }
.panel { background: ACCENT; border: 2.2pt solid #000; border-radius: 8pt; width: 100%; display: flex; align-items: center; justify-content: center; padding: 14pt 0; }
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


def text(x, y, s, size, weight=700, family="Oswald", anchor="middle", fill="#000", upper=False, extra=""):
    t = escape(s.upper() if upper else s)
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fq(family)}" font-weight="{weight}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{fill}" {extra}>{t}</text>')


def ftext(x, y, s, size, fm, weight=700, family="Oswald", anchor="middle", fill="#000", upper=False, cell=None, cls="tt", extra="", ident=None, fudge=1.03):
    """Text with its measured box recorded (data-bb) so --check can prove it sits inside its cell."""
    s2 = s.upper() if upper else s
    w = fm.w(s2, size, fudge)
    left = x if anchor == "start" else x - w if anchor == "end" else x - w / 2
    bb = (left, y - fm.capsize(size), left + w, y + 0.24 * size)
    cellattr = f' data-cell="{cell[0]:.2f},{cell[1]:.2f},{cell[2]:.2f},{cell[3]:.2f}"' if cell else ""
    idattr = f' data-id="{ident}"' if ident is not None else ""
    return (f'<text class="{cls}"{idattr} data-s="{escape(s2)}" data-bb="{",".join(f"{v:.2f}" for v in bb)}"{cellattr} x="{x:.2f}" y="{y:.2f}" '
            f'font-family="{fq(family)}" font-weight="{weight}" font-size="{size:.2f}" text-anchor="{anchor}" fill="{fill}" {extra}>{escape(s2)}</text>')


def pill(x, y, label, size=11, fill="#000", fg="#fff"):
    w = len(label) * size * 0.56 + 14
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{size + 9:.1f}" rx="4" fill="{fill}"/>'
            + text(x + w / 2, y + size + 3.2, label, size, 500, extra='letter-spacing="0.06em"', fill=fg, upper=True))


def star(cx, cy, r, fill=ACCENT, sw=1.6):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="#000" stroke-width="{sw}" stroke-linejoin="round"/>'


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
CAT_PAGES = 5


def plan():
    p = [("cover",), ("teacher",), ("howto",), ("board",), ("tiles",)]
    p += [("cards", c) for c in range(5)]
    p += [("final",), ("score", 0), ("score", 1), ("blankboard",), ("blankcards",), ("key", 0), ("key", 1), ("terms",)]
    return p


def page_index():
    return {(item if len(item) > 1 else item[0]): i + 1 for i, item in enumerate(plan())}


def ranges():
    ix = page_index()
    return {"cards": f'{ix[("cards", 0)]}–{ix[("cards", 4)]}', "score": f'{ix[("score", 0)]}–{ix[("score", 1)]}',
            "key": f'{ix[("key", 0)]}–{ix[("key", 1)]}', "total": len(plan()), **{k: v for k, v in ix.items() if isinstance(k, str)}}


# ---------------------------------------------------------------- text fitting
def fit_lines(txt, fm, maxw, sizes, maxlines=3, maxh=None):
    """Largest size from `sizes` at which txt wraps to at most maxlines lines no wider than maxw (and, with maxh, no taller). Returns (lines, size)."""
    for size in sizes:
        lines = wrap(txt, fm, size, maxw)
        h = (len(lines) - 1) * size * 1.12 + fm.capsize(size) + 0.24 * size
        if len(lines) <= maxlines and all(fm.w(t, size) <= maxw for t in lines) and (maxh is None or h <= maxh):
            return lines, size
    size = sizes[-1]
    return wrap(txt, fm, size, maxw), size


# ---------------------------------------------------------------- question cards (270 x 200 pt, six to a page: category card + five questions)
CW, CH = 270, 200
CARD_AREA = (2 * CW, 3 * CH)


def question_card(q, x, y, w=CW, h=CH, final=False):
    cell = (x + 7, y + 7, w - 14, h - 14)
    o = [f'<rect x="{x + 7}" y="{y + 7}" width="{w - 14}" height="{h - 14}" rx="12" fill="#fff" stroke="#000" stroke-width="1.8" data-card="{q["id"]}"/>']
    label = "FINAL" if final else str(q["pts"])
    pw = 18 + len(label) * 9.5
    o.append(f'<rect x="{x + 17}" y="{y + 16}" width="{pw:.1f}" height="23" rx="5" fill="#000"/>')
    o.append(text(x + 17 + pw / 2, y + 33, label, 15, 700, extra='letter-spacing="0.04em"', fill="#fff"))
    o.append(text(x + w - 17, y + 31, ("FINAL ROUND" if final else CATS[q["cat"]]).upper(), 9.5, 500, anchor="end", extra='letter-spacing="0.1em"', fill="#333"))
    fig = FIGS[q["id"]]
    avail = w - 2 * 20
    if fig is None:
        lines, size = fit_lines(q["text"], SS6, avail, (16.5, 15.5, 14.5, 13.5), 5)
        lh = size * 1.22
        y0 = y + 62 + size * 0.8
        for i, ln in enumerate(lines):
            o.append(ftext(x + 20, y0 + i * lh, ln, size, SS6, 600, "Source Sans 3", "start", cell=cell, cls="ql", ident=q["id"]))
        n_lines, bottom = len(lines), y0 + (len(lines) - 1) * lh
    else:
        lines, size = fit_lines(q["text"], SS6, avail, (13.5, 13, 12.5), 3)
        lh = size * 1.2
        y0 = y + 61
        for i, ln in enumerate(lines):
            o.append(ftext(x + 20, y0 + i * lh, ln, size, SS6, 600, "Source Sans 3", "start", cell=cell, cls="ql", ident=q["id"]))
        bottom = y0 + (len(lines) - 1) * lh
        zy = bottom + 10
        zb = y + h - (24 if q["kind"] == "rhythm" else 16)
        o.append(place(q["id"], x + 16, zy, w - 32, zb - zy, 1.0, 5.0))
        if q["kind"] == "rhythm":
            o.append(ftext(x + w / 2, y + h - 17, "Quarter note = 1 beat   ·   Quarter rest = 1 beat", 9, SS6, 600, "Source Sans 3", "middle", fill="#444",
                           cell=cell, cls="qh", ident=q["id"]))
    return "".join(o)


def header_card(c, x, y, w=CW, h=CH):
    cell = (x + 7, y + 7, w - 14, h - 14)
    o = [f'<rect x="{x + 7}" y="{y + 7}" width="{w - 14}" height="{h - 14}" rx="12" fill="{ACCENT}" stroke="#000" stroke-width="2.4" data-hcard="{c}"/>']
    o.append(text(x + w / 2, y + 40, f"CATEGORY {c + 1} OF 5", 10.5, 500, extra='letter-spacing="0.2em"'))
    lines, size = fit_lines(CATS[c].upper(), OSW7, w - 56, (32, 30, 28, 26, 24, 22), 2)
    lh = size * 1.1
    y0 = y + 92 - (len(lines) - 1) * lh / 2
    for i, ln in enumerate(lines):
        o.append(ftext(x + w / 2, y0 + i * lh, ln, size, OSW7, 700, "Oswald", "middle", cell=cell, cls="hc", ident=c))
    o.append(ftext(x + w / 2, y + 128, CAT_SUB[c], 12.5, SS6, 600, "Source Sans 3", "middle", cell=cell, cls="hs", ident=c))
    o.append(text(x + w / 2, y + 152, "100 · 200 · 300 · 400 · 500", 13, 500, extra='letter-spacing="0.08em"'))
    o.append(ftext(x + w / 2, y + 173, "Use as the column heading on your wall board", 9.5, SS6, 600, "Source Sans 3", "middle", fill="#222", cell=cell, cls="hn", ident=c))
    return "".join(o)


def cut_grid(w=CW, h=CH, cols=2, rows=3):
    W, H = cols * w, rows * h
    out = [f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" fill="none" stroke="#666" stroke-width="0.8" stroke-dasharray="6 4"/>']
    for k in range(1, cols):
        out.append(f'<line x1="{k * w}" y1="0" x2="{k * w}" y2="{H}" stroke="#666" stroke-width="0.8" stroke-dasharray="6 4"/>')
    for r in range(1, rows):
        out.append(f'<line x1="0" y1="{r * h}" x2="{W}" y2="{r * h}" stroke="#666" stroke-width="0.8" stroke-dasharray="6 4"/>')
    return "".join(out)


def cards_page(c, page_no, watermark=False):
    body = cut_grid()
    body += header_card(c, 0, 0)
    for i, v in enumerate(VALUES):
        q = BYCP[(c, v)]
        slot = i + 1
        body += f'<g class="qc" data-qid="{q["id"]}">{question_card(q, (slot % 2) * CW, (slot // 2) * CH)}</g>'
    rg = ranges()
    return (f'<section class="page" data-cards="{c}">{wm(watermark)}'
            f'{top(f"Question cards: {CATS[c]}", "CARDS", f"Category {c + 1} of 5")}'
            f'<div class="how" style="margin-top:7pt">Print on card stock and cut on the dashed lines. Show the question card to the class (or read it aloud). '
            f'<b>Answers are on the answer key, pages {rg["key"]}.</b></div>'
            f'<div class="body">{svg(*CARD_AREA, body)}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- the game board (5 categories x 5 values)
def board_cells(ox, oy, cw, hh, rh, hsizes, vsize, sw, blank=False, tag="bd"):
    """Header cells (black, white caps) and value cells; text boxes recorded for --check."""
    out = []
    for c in range(5):
        x = ox + c * cw
        out.append(f'<rect x="{x}" y="{oy}" width="{cw}" height="{hh}" fill="#000"/>')
        if blank:
            out.append(f'<line x1="{x + 10}" y1="{oy + hh - 14}" x2="{x + cw - 10}" y2="{oy + hh - 14}" stroke="#fff" stroke-width="1.2"/>')
            out.append(text(x + cw / 2, oy + hh / 2 - 4, f"CATEGORY {c + 1}", hsizes[-1], 500, fill="#fff", extra='letter-spacing="0.08em"'))
        else:
            cell = (x, oy, cw, hh)
            lines, size = fit_lines(CATS[c].upper(), OSW7, cw - 18, hsizes, 3, hh - 16)
            lh = size * 1.12
            y0 = oy + hh / 2 - (len(lines) - 1) * lh / 2 + OSW7.capsize(size) / 2
            for i, ln in enumerate(lines):
                out.append(ftext(x + cw / 2, y0 + i * lh, ln, size, OSW7, 700, "Oswald", "middle", fill="#fff", cell=cell, cls=f"{tag}h", ident=c))
        for r, v in enumerate(VALUES):
            y = oy + hh + r * rh
            cell = (x, y, cw, rh)
            out.append(ftext(x + cw / 2, y + rh / 2 + OSW7.capsize(vsize) / 2, str(v), vsize, OSW7, 700, "Oswald", "middle", cell=cell, cls=f"{tag}v", ident=f"{c}-{v}"))
    W, H = 5 * cw, hh + 5 * rh
    for k in range(1, 5):
        out.append(f'<line x1="{ox + k * cw}" y1="{oy}" x2="{ox + k * cw}" y2="{oy + H}" stroke="#000" stroke-width="{sw}"/>')
    for k in range(0, 5):
        yy = oy + hh + k * rh
        out.append(f'<line x1="{ox}" y1="{yy}" x2="{ox + W}" y2="{yy}" stroke="#000" stroke-width="{sw}"/>')
    out.append(f'<rect x="{ox + sw}" y="{oy + sw}" width="{W - 2 * sw}" height="{H - 2 * sw}" fill="none" stroke="#000" stroke-width="{sw * 2}"/>')
    return "".join(out), W, H


def board_page(page_no, watermark=False):
    grid, W, H = board_cells(0, 0, 108, 72, 96, (20, 18, 16, 14), 46, 2.2)
    return (f'<section class="page" data-board="1">{wm(watermark)}'
            f'{top("Game board: 5 categories, 25 squares", "BOARD", "100 to 500 points")}'
            f'<div class="how" style="margin-top:7pt">Print at full size for a table-top board. Teams choose a category and a value ("Rhythm and Counting for 300"); '
            f'cover or cross out the square when it is played. For a wall or pocket-chart board, use the tiles on page {page_index()["tiles"]}.</div>'
            f'<div class="body">{svg(W + 6, H + 6, f"<g transform=\"translate(3 3)\">{grid}</g>")}</div>{foot(f"Page {page_no}")}</section>')


TW, TH = 108, 96


def tiles_page(page_no, watermark=False):
    out = []
    for c in range(5):
        x = c * TW
        cell = (x, 0, TW, TH)
        out.append(f'<rect x="{x}" y="0" width="{TW}" height="{TH}" fill="#000"/>')
        lines, size = fit_lines(CATS[c].upper(), OSW7, TW - 18, (19, 18, 16, 14), 3, TH - 18)
        lh = size * 1.12
        y0 = TH / 2 - (len(lines) - 1) * lh / 2 + OSW7.capsize(size) / 2
        for i, ln in enumerate(lines):
            out.append(ftext(x + TW / 2, y0 + i * lh, ln, size, OSW7, 700, "Oswald", "middle", fill="#fff", cell=cell, cls="tlh", ident=c))
        for r, v in enumerate(VALUES):
            y = (r + 1) * TH
            cell = (x, y, TW, TH)
            out.append(f'<rect x="{x}" y="{y + TH - 12}" width="{TW}" height="12" fill="{ACCENT}"/>')
            out.append(ftext(x + TW / 2, y + (TH - 12) / 2 + OSW7.capsize(44) / 2, str(v), 44, OSW7, 700, "Oswald", "middle", cell=cell, cls="tlv", ident=f"{c}-{v}"))
    out.append(cut_grid(TW, TH, 5, 6))
    return (f'<section class="page" data-tiles="1">{wm(watermark)}'
            f'{top("Wall and pocket-chart tiles", "TILES", "30 tiles to cut")}'
            f'<div class="how" style="margin-top:7pt">Cut out the 30 tiles. Tape or pocket the five black category tiles in a row, then each column of point tiles below it. '
            f'Take down or flip a tile when its square is played. The question cards (pages {ranges()["cards"]}) stay with the host.</div>'
            f'<div class="body">{svg(5 * TW + 2, 6 * TH + 2, f"<g transform=\"translate(1 1)\">{"".join(out)}</g>")}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- final round: the card and wager slips
def final_page(page_no, watermark=False):
    big = question_card(FINAL, 0, 0, 540, 250, final=True)
    slips = []
    for i in range(4):
        x, y = (i % 2) * 270, 262 + (i // 2) * 128
        slips.append(f'<rect x="{x + 6}" y="{y + 4}" width="258" height="118" rx="8" fill="#fff" stroke="#000" stroke-width="1.4" stroke-dasharray="5 3"/>')
        slips.append(text(x + 16, y + 24, "WAGER SLIP", 11, 700, anchor="start", extra='letter-spacing="0.12em"'))
        for j, lab in enumerate(("Team", "Score before the Final Round", "My wager", "Our answer")):
            ly = y + 46 + j * 22
            slips.append(text(x + 16, ly, lab, 9.5, 600, "Source Sans 3", "start", fill="#222"))
            lx = x + 16 + SS6.w(lab, 9.5) + 6
            slips.append(f'<line x1="{lx:.1f}" y1="{ly + 2}" x2="{x + 252}" y2="{ly + 2}" stroke="#000" stroke-width="0.9"/>')
    body = big + "".join(slips)
    return (f'<section class="page" data-final="1">{wm(watermark)}'
            f'{top("Final Round card and wager slips", "FINAL", "Teams wager")}'
            f'<div class="how" style="margin-top:7pt">Show the card only after every team has written its wager (0 up to its score; a team with fewer than 100 points may wager up to 100). '
            f'Print the card once to show, and copy the wager slips for each team. Answer on page {page_index()[("key", 0)]}.</div>'
            f'<div class="body">{svg(540, 518, body)}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- team score sheets
def team_block(n, y0):
    o = []
    o.append(f'<rect x="0" y="{y0 + 1}" width="62" height="21" rx="4" fill="#000"/>')
    o.append(text(31, y0 + 17, f"TEAM {n}", 13, 700, fill="#fff", extra='letter-spacing="0.06em"'))
    o.append(text(72, y0 + 17, "Team name", 10, 600, "Source Sans 3", "start"))
    o.append(f'<line x1="132" y1="{y0 + 19}" x2="336" y2="{y0 + 19}" stroke="#000" stroke-width="1"/>')
    ty = y0 + 28
    cw0, cw = 38, 58
    hh, rh = 38, 20
    for c in range(5):
        x = cw0 + c * cw
        cell = (x, ty, cw, hh)
        o.append(f'<rect x="{x}" y="{ty}" width="{cw}" height="{hh}" fill="#000"/>')
        lines, size = fit_lines(CATS[c].upper(), OSW7, cw - 12, (8.5, 8, 7.5, 7), 3, hh - 16)
        lh = size * 1.12
        yy = ty + hh / 2 - (len(lines) - 1) * lh / 2 + OSW7.capsize(size) / 2
        for i, ln in enumerate(lines):
            o.append(ftext(x + cw / 2, yy + i * lh, ln, size, OSW7, 700, "Oswald", "middle", fill="#fff", cell=cell, cls="sh", ident=c))
    o.append(f'<rect x="0" y="{ty}" width="{cw0}" height="{hh}" fill="#000"/>')
    o.append(text(cw0 / 2, ty + hh / 2 + 3, "PTS", 9, 700, fill="#fff"))
    for r, v in enumerate(VALUES):
        yy = ty + hh + r * rh
        o.append(f'<rect x="0" y="{yy}" width="{cw0}" height="{rh}" fill="#eee"/>')
        o.append(text(cw0 / 2, yy + rh / 2 + 4.5, str(v), 12, 700))
    yt = ty + hh + 5 * rh
    o.append(f'<rect x="0" y="{yt}" width="{cw0 + 5 * cw}" height="22" fill="#eee"/>')
    o.append(text(cw0 / 2, yt + 15, "TOTAL", 9.5, 700))
    W = cw0 + 5 * cw
    xs = [0] + [cw0 + k * cw for k in range(6)]
    for xx in xs:
        o.append(f'<line x1="{xx}" y1="{ty}" x2="{xx}" y2="{yt + 22}" stroke="#000" stroke-width="1"/>')
    for yy in [ty, ty + hh] + [ty + hh + k * rh for k in range(1, 6)] + [yt + 22]:
        o.append(f'<line x1="0" y1="{yy}" x2="{W}" y2="{yy}" stroke="#000" stroke-width="1"/>')
    rx = 352
    items = ["Score before the Final Round", "My wager (0 up to my score)", "Final answer correct?   yes   /   no", "Final score"]
    for j, lab in enumerate(items):
        yy = ty + 6 + j * 38
        o.append(text(rx, yy + 8, lab, 9.5, 600, "Source Sans 3", "start"))
        if j != 2:
            o.append(f'<rect x="{rx}" y="{yy + 13}" width="{540 - rx}" height="19" rx="3" fill="#fff" stroke="#000" stroke-width="1.1"/>')
    return "".join(o)


def score_page(k, page_no, watermark=False):
    blocks = "".join(team_block(3 * k + i + 1, i * 196) for i in range(3))
    return (f'<section class="page" data-score="{k}">{wm(watermark)}'
            f'{top("Team score sheets", "SCORES", f"Teams {3 * k + 1} to {3 * k + 3}")}'
            f'<div class="how" style="margin-top:6pt">When your team answers a question correctly, write the points in that square. A wrong answer scores 0 (nothing is taken away). '
            f'Add up the board, then play the Final Round.</div>'
            f'<div class="body">{svg(540, 588, blocks)}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- blank board and blank cards
def blank_board_page(page_no):
    grid, W, H = board_cells(0, 0, 108, 72, 96, (14,), 46, 2.2, blank=True, tag="bb")
    return (f'<section class="page">{top("Blank game board", "BLANK", "Make your own")}'
            f'<div class="how" style="margin-top:7pt">Write your own five categories on the lines in the black headings (a unit you just finished, a piece you are rehearsing, vocabulary). '
            f'Write the matching questions on the blank cards (page {page_index()["blankcards"]}), easiest at 100 and hardest at 500.</div>'
            f'<div class="body">{svg(W + 6, H + 6, f"<g transform=\"translate(3 3)\">{grid}</g>")}</div>{foot(f"Page {page_no}")}</section>')


def blank_card(x, y, w=CW, h=CH):
    o = [f'<rect x="{x + 7}" y="{y + 7}" width="{w - 14}" height="{h - 14}" rx="12" fill="#fff" stroke="#000" stroke-width="1.8"/>']
    o.append(text(x + 17, y + 31, "POINTS", 9.5, 500, anchor="start", extra='letter-spacing="0.12em"', fill="#333"))
    o.append(f'<rect x="{x + 62}" y="{y + 16}" width="46" height="23" rx="5" fill="#fff" stroke="#000" stroke-width="1.2"/>')
    o.append(text(x + 124, y + 31, "CATEGORY", 9.5, 500, anchor="start", extra='letter-spacing="0.12em"', fill="#333"))
    o.append(f'<line x1="{x + 182}" y1="{y + 33}" x2="{x + w - 17}" y2="{y + 33}" stroke="#000" stroke-width="0.9"/>')
    o.append(text(x + 20, y + 58, "Question", 9.5, 600, "Source Sans 3", "start", fill="#333"))
    for i in range(4):
        o.append(f'<line x1="{x + 20}" y1="{y + 80 + i * 22}" x2="{x + w - 20}" y2="{y + 80 + i * 22}" stroke="#777" stroke-width="0.9"/>')
    o.append(text(x + 20, y + 178, "Answer", 9.5, 600, "Source Sans 3", "start", fill="#333"))
    o.append(f'<line x1="{x + 66}" y1="{y + 180}" x2="{x + w - 20}" y2="{y + 180}" stroke="#000" stroke-width="0.9"/>')
    return "".join(o)


def blank_cards_page(page_no):
    body = cut_grid() + "".join(blank_card((i % 2) * CW, (i // 2) * CH) for i in range(6))
    return (f'<section class="page">{top("Blank question cards", "BLANK", "Teacher-made questions")}'
            f'<div class="how" style="margin-top:7pt">Six blank cards per page. Copy as many pages as you need, write a question and its answer, and cut on the dashed lines. '
            f'Keep your answers on the card (fold or keep it in your hand) or on a separate list.</div>'
            f'<div class="body">{svg(*CARD_AREA, body)}</div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- answer key (two pages)
KEY_PAGES = [([0, 1], True), ([2, 3, 4], False)]


def mini(q, w=112, h=40):
    if FIGS[q["id"]] is None:
        return ""
    return svg(w, h, place(q["id"], 0, 0, w, h, 1.0, 3.0, "key"), "display:block;margin:0 auto")


def key_row(q, final=False, key_tall=False):
    rowh = (46 if key_tall else 43) if FIGS[q["id"]] else 30
    pts = "FINAL" if final else str(q["pts"])
    return (f'<tr data-qid="{q["id"]}" style="height:{rowh}pt"><td style="text-align:center"><b>{pts}</b></td>'
            f'<td class="kq">{escape(q["text"])}</td><td style="text-align:center;padding:1pt 2pt">{mini(q)}</td>'
            f'<td class="ka"><b>{escape(q["ans"])}</b><br><span class="kw">{escape(q["why"])}</span></td></tr>')


def key_page(k, page_no, watermark=False):
    cats, with_final = KEY_PAGES[k]
    rows = []
    for c in cats:
        rows.append(f'<tr class="kc"><td colspan="4">{c + 1}. {CATS[c].upper()}</td></tr>')
        rows += [key_row(BYCP[(c, v)], key_tall=(k == 0)) for v in VALUES]
    if with_final:
        rows.append('<tr class="kc"><td colspan="4">FINAL ROUND</td></tr>')
        rows.append(key_row(FINAL, True, key_tall=(k == 0)))
    sub = ", ".join(CATS[c] for c in cats) + (" and the Final Round" if with_final else "")
    css = ('<style>table.k { width: 100%; border-collapse: collapse; } table.k td, table.k th { border: 1pt solid #000; padding: 2pt 5pt; font-size: 9.2pt; line-height: 1.22; }'
           'table.k th { font-family: Oswald; font-weight: 500; text-transform: uppercase; font-size: 9pt; background: #000; color: #fff; }'
           'table.k tr.kc td { background: ' + ACCENT + '; font-family: Oswald; font-weight: 700; font-size: 10.5pt; letter-spacing: .06em; padding: 2pt 6pt; }'
           'table.k .kw { font-size: 8.4pt; color: #333; } </style>')
    return (f'<section class="page doc" data-key="{k}">{wm(watermark)}{top(f"Answer key {k + 1} of 2: {sub}", "ANSWER KEY", f"Page {k + 1} of 2", ak=True)}{css}'
            f'<table class="k" style="margin-top:8pt"><tr><th style="width:36pt">Points</th><th style="width:190pt">Question</th><th style="width:116pt">Picture</th><th>Answer and why</th></tr>'
            f'{"".join(rows)}</table><div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- teacher pages
def teacher_page(page_no):
    rg = ranges()
    ix = page_index()
    rows = [("How to play", str(ix["howto"]), "setup, turns, scoring, Final Round wager"),
            ("Game board", str(ix["board"]), "5 categories × 5 values, full page"),
            ("Wall and pocket-chart tiles", str(ix["tiles"]), "30 tiles: 5 headings, 25 point values"),
            ("Question cards (25 + 5 category cards)", rg["cards"], "one page per category, six cards a page"),
            ("Final Round card and wager slips", str(ix["final"]), "one card, four slips"),
            ("Team score sheets (6 teams)", rg["score"], "three teams a page"),
            ("Blank game board", str(ix["blankboard"]), "write your own categories"),
            ("Blank question cards", str(ix["blankcards"]), "six per page"),
            ("Answer key (all 26 questions)", rg["key"], "with the reason for each answer"),
            ("Terms of use, thank you", str(ix["terms"]), "license, credits, please rate")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    cats = "".join(f"<tr><td><b>{i + 1}. {CATS[i]}</b></td><td>{CAT_SUB[i]}</td></tr>" for i in range(5))
    return (f'<section class="page doc t"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:12.5pt">{TITLE} · quiz game show style · grades 3–6 · 25 question cards + Final Round</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2>'
            f'<p>A team review game for the music room. Teams take turns choosing a category and a point value; the host shows or reads the question card; '
            f'the team confers and answers. Easy questions are worth 100 and the hardest 500. After all 25 squares, a Final Round with a wager decides the winner.</p>'
            f'<h2>The five categories</h2><table><tr><th>Category</th><th>Covers</th></tr>{cats}</table>'
            f'<p>Questions rise in difficulty from 100 to 500. Note Names and Rhythm and Counting show notation on the card; '
            f'Instrument Families is words only. Rhythm cards use a one-line rhythm staff; a quarter note is 1 beat.</p>'
            f'<h2>Team sizes</h2><ul>'
            f'<li><b>Whole class:</b> 4 to 6 teams of 3 to 5 students (up to about 30 students).</li>'
            f'<li><b>Small group or center:</b> 2 or 3 teams of 2 students.</li>'
            f'<li>Rotate the roles each turn: speaker, recorder, card holder.</li>'
            f'<li><b>Grades 3–4:</b> play the 100 to 300 rows. <b>Grades 5–6:</b> the whole board.</li></ul>'
            f'</div><div>'
            f'<h2>What’s inside ({rg["total"]} pages)</h2><table><tr><th>Part</th><th>Pages</th><th>Contents</th></tr>{trs}</table>'
            f'<h2>Getting ready</h2><ul>'
            f'<li>Print the board (page {ix["board"]}) and the cards (pages {rg["cards"]}) single-sided; card stock lets you reuse them.</li>'
            f'<li>Cut the cards on the dashed lines. Print one score sheet page for every three teams (pages {rg["score"]}).</li>'
            f'<li>Add your own categories with the blank board and cards (pages {ix["blankboard"]}–{ix["blankcards"]}).</li></ul>'
            f'<h2>Standards</h2><p>Supports reading notation and understanding music vocabulary and history (National Core Arts Standards, Music: MU:Pr4.2 and MU:Cn11.0, grades 3–6).</p>'
            f'<p class="small">No songs, lyrics, pictures of instruments or copyrighted characters are used. Non-seasonal: it works all year. Notation is drawn in standard music notation.</p>'
            f'</div></div><div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


def howto_page(page_no):
    rg = ranges()
    ix = page_index()
    return (f'<section class="page doc t m"><div class="rule"><h1>How to Play</h1>'
            f'<div class="l" style="font-size:13pt">Choose a square, answer as a team, win points, then wager in the Final Round</div></div>'
            f'<div class="cols"><div>'
            f'<h2>Set up</h2><ol>'
            f'<li>Make 4 to 6 teams (3 to 5 students each). Give each team a score sheet (pages {rg["score"]}).</li>'
            f'<li>Put the board on a table (page {ix["board"]}) or build the wall board from the tiles (page {ix["tiles"]}). '
            f'Keep the question cards (pages {rg["cards"]}) in category piles, 100 on top.</li>'
            f'<li>Keep the answer key (pages {rg["key"]}) with you.</li></ol>'
            f'<h2>Each turn</h2><ol>'
            f'<li>The team whose turn it is picks a category and a value: "Instrument Families for 200."</li>'
            f'<li>Take that card. Show it to the class or read it aloud. Notation is drawn on the card.</li>'
            f'<li>The team has about 20 seconds to talk quietly, then the speaker gives one answer.</li>'
            f'<li><b>Correct:</b> the team scores the points. <b>Wrong:</b> no points are lost. '
            f'Optional steal: the next team may answer for the same points.</li>'
            f'<li>Read the answer, cover or take down the square, and move to the next team.</li></ol>'
            f'<h2>How long?</h2><p>Plan on about 40 minutes for all 25 squares. For a shorter game, play only the first three categories or only the 100 to 300 rows.</p>'
            f'<h2>Scoring at a glance</h2><table><tr><th>What happens</th><th>Points</th></tr>'
            f'<tr><td>Correct answer</td><td>+ the value on the square</td></tr>'
            f'<tr><td>Wrong answer</td><td>0 (nothing is taken away)</td></tr>'
            f'<tr><td>Steal (optional)</td><td>+ the same value</td></tr>'
            f'<tr><td>Final Round correct</td><td>+ the wager</td></tr>'
            f'<tr><td>Final Round wrong</td><td>− the wager (not below 0)</td></tr></table>'
            f'</div><div>'
            f'<h2>Final Round</h2><div class="box"><p style="margin:0"><b>Wager rule.</b> Each team secretly writes a wager on a wager slip (page {ix["final"]}). '
            f'A team may wager <b>from 0 up to its current score</b>. A team with fewer than 100 points may wager up to 100, so every team can still win.</p></div>'
            f'<ol style="margin-top:6pt">'
            f'<li>Collect the wagers, then show the Final Round card.</li>'
            f'<li>Teams have 60 seconds to write their answer on the slip.</li>'
            f'<li>Reveal the answer. A <b>correct</b> answer adds the wager to the team’s score; a <b>wrong</b> answer subtracts it (a score never goes below 0).</li>'
            f'<li>The highest total wins. If teams tie, they share the win.</li></ol>'
            f'<h2>Tips</h2><ul>'
            f'<li>Show notation cards on a document camera or hold them up so every team can see the staff.</li>'
            f'<li>Let students make the questions: use the blank cards on page {ix["blankcards"]} for a student-written round.</li>'
            f'<li>Ask the speaker to explain how the team found the answer, especially on notation cards.</li></ul>'
            f'<h2>Variations</h2><ul>'
            f'<li><b>Student-written round:</b> each team writes questions on blank cards and swaps with another team.</li>'
            f'<li><b>Quiet round:</b> teams write answers on whiteboards and show them together.</li>'
            f'<li><b>Pocket chart:</b> put the tiles in a pocket chart and keep each card behind its tile.</li></ul>'
            f'</div></div><div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


def terms_page(page_no):
    return (f'<section class="page doc lg xl"><div class="rule"><h1>Terms of Use</h1>'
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
            f'<li>Layouts, boards, cards and questions: original work, {BRAND} by {STORE}. Every note and symbol is drawn in code.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<p class="small">{DISCLOSURE}</p>'
            f'<div style="flex:1"></div>{foot(f"Page {page_no}")}</section>')


# ---------------------------------------------------------------- cover art (drawn in code: a board, a question card, notation; no objects)
HERO_W, HERO_H = 880, 440
BOARD_T = (24, 46, -3)         # x, y, rotation of the board
CARD_T = (578, 170, 5)         # x, y, rotation of the question card


def hero_parts():
    grid, W, H = board_cells(0, 0, 112, 66, 48, (17, 15, 14), 30, 2.4, tag="cv")
    board = (f'<g transform="translate({BOARD_T[0]} {BOARD_T[1]}) rotate({BOARD_T[2]} {W / 2} {H / 2})">'
             f'<rect x="7" y="7" width="{W}" height="{H}" fill="#000"/><rect x="0" y="0" width="{W}" height="{H}" fill="#fff"/>{grid}</g>')
    q = BYCP[(0, 100)]
    card = (f'<g transform="translate({CARD_T[0]} {CARD_T[1]}) rotate({CARD_T[2]} 135 100)">'
            f'<rect x="13" y="13" width="256" height="186" rx="12" fill="#000"/>{question_card(q, 0, 0)}</g>')
    return board, card, (W, H)


def hero_bounds():
    """Rotated bounding boxes of the board and the card (with their hard shadows), to prove nothing is clipped by the viewBox."""
    _, _, (W, H) = hero_parts()
    out = []
    for (tx, ty, rot), (x0, y0, x1, y1), (cx, cy) in ((BOARD_T, (0, 0, W + 7, H + 7), (W / 2, H / 2)), (CARD_T, (7, 7, 269, 199), (135, 100))):
        a = math.radians(rot)
        pts = []
        for px, py in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)):
            dx, dy = px - cx, py - cy
            pts.append((tx + cx + dx * math.cos(a) - dy * math.sin(a), ty + cy + dx * math.sin(a) + dy * math.cos(a)))
        out.append((min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)))
    return out


def hero_svg(width_css):
    board, card, _ = hero_parts()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {HERO_W} {HERO_H}" width="{width_css}" style="display:block;overflow:visible">{board}{card}</svg>')


def cover_page():
    rg = ranges()
    return (f'<section class="page cover"><style>.cover .ctitle .b {{ font-size: 70pt; }} .cover .ctitle .a {{ font-size: 42pt; }}</style><div class="store">{BRAND}</div>'
            f'<div class="panel"><div style="width:6.8in">{hero_svg("100%")}</div></div>'
            f'<div class="ctitle"><div class="a">MUSIC REVIEW</div><div class="b">GAME BOARD</div>'
            f'<div class="c">Quiz game show style · 5 categories · 25 question cards · Final Round</div></div>'
            f'<div class="cband">Grades 3–6 <em>·</em> 25 question cards <em>·</em> answer key <em>·</em> {rg["total"]} pages</div></section>')


# ---------------------------------------------------------------- assemble
def render_page(item, watermark=False):
    ix = page_index()
    k = item[0]
    key = item if len(item) > 1 else item[0]
    return {
        "cover": lambda: cover_page(),
        "teacher": lambda: teacher_page(ix[key]),
        "howto": lambda: howto_page(ix[key]),
        "board": lambda: board_page(ix[key], watermark),
        "tiles": lambda: tiles_page(ix[key], watermark),
        "cards": lambda: cards_page(item[1], ix[key], watermark),
        "final": lambda: final_page(ix[key], watermark),
        "score": lambda: score_page(item[1], ix[key], watermark),
        "blankboard": lambda: blank_board_page(ix[key]),
        "blankcards": lambda: blank_cards_page(ix[key]),
        "key": lambda: key_page(item[1], ix[key], watermark),
        "terms": lambda: terms_page(ix[key]),
    }[k]()


PREVIEW_PICKS = [("board",), ("cards", 0), ("cards", 1), ("key", 0)]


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
       color: rgba(0,0,0,.14); white-space: nowrap; letter-spacing: .06em; z-index: 9; pointer-events: none; }
.rib { position: absolute; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .05em;
       padding: 8px 22px 9px; font-size: 34px; line-height: 1; z-index: 5; }
.panel2 { position: relative; width: 1000px; background: ACCENT; border-top: 3px solid #000; border-bottom: 3px solid #000; display: flex; justify-content: center; align-items: center; }
.mock { position: absolute; z-index: 6; border: 2px solid #000; box-shadow: 7px 7px 0 #000; background: #fff; }
.mock img { display: block; width: 100%; }
.step { width: 280px; }
.step .num { width: 54px; height: 54px; border-radius: 50%; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 32px; text-align: center; line-height: 56px; margin: 0 auto 10px; }
.step .cap { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 25px; text-align: center; line-height: 1.05; margin-top: 12px; }
.step .cap span { display: block; font-weight: 300; text-transform: none; font-size: 19px; margin-top: 4px; line-height: 1.15; }
.step .crop { border: 2px solid #000; box-shadow: 6px 6px 0 #000; background: #fff; }
""".replace("ACCENT", ACCENT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>'
            f'<div style="position:absolute;left:-99px;top:0;opacity:0;font-family:\'Source Sans 3\'">a<b>b</b><i>c</i>'
            f'<span style="font-weight:600">d</span><span style="font-family:Bravura">&#xE0A4;</span>'
            f'<span style="font-family:Oswald;font-weight:300">e</span><span style="font-family:Oswald;font-weight:500">f</span></div>{body}</body></html>')




def cover_square():
    rg = ranges()
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="panel2" style="margin-top:14px;height:540px"><div style="width:880px">{hero_svg("100%")}</div>'
        f'<div class="rib" style="left:24px;bottom:62px;font-size:30px;padding:7px 14px 8px;transform:rotate(-4deg)">No prep</div>'
        f'<div class="rib" style="left:24px;bottom:14px;font-size:30px;padding:7px 14px 8px;transform:rotate(-4deg)">Answer key included</div></div>'
        f'<div class="hd" style="font-size:66px;margin-top:34px">Music Review</div>'
        f'<div class="hd" style="font-size:132px;margin-top:-2px">Game Board</div>'
        f'<div class="sub" style="font-size:29px;margin-top:8px">Quiz game show style · 5 categories · Final Round</div>'
        f'<div class="band">Grades 3–6 <em>·</em> 25 question cards <em>·</em> score sheets <em>·</em> {rg["total"]} pages</div></div>')


def preview_square_1(img1, img2):
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:70px;margin-top:18px">5 categories · 25 questions</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">A full game board and a card for every square</div>'
        f'<div style="display:flex;gap:56px;margin-top:34px;align-items:flex-start;width:900px;justify-content:center">'
        f'<div style="width:420px"><div class="shot" style="position:relative"><img src="{img1}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div class="lbl">Game board<span>5 categories, 100 to 500 points</span></div></div>'
        f'<div style="width:420px"><div class="shot" style="position:relative"><img src="{img2}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div class="lbl">Question cards<span>notation drawn on the card</span></div></div></div>'
        f'<div class="band">25 question cards <em>·</em> 5 categories <em>·</em> print and play</div></div>')


def preview_square_2():
    """Thumbnail 3: how it works in three steps, drawn from the real board, card and score-sheet code."""
    grid, W, H = board_cells(0, 0, 108, 72, 96, (20, 18, 16, 14), 46, 2.2, tag="pv")
    board = svg(W + 6, H + 6, f'<g transform="translate(3 3)">{grid}</g>', "display:block;width:100%;height:auto")
    q = BYCP[(1, 300)]
    card = svg(CW, CH, question_card(q, 0, 0), "display:block;width:100%;height:auto")
    score = svg(540, 190, team_block(1, 0), "display:block;width:100%;height:auto")
    steps = [("1", board, "Pick a square", "A team chooses a category and a value"), ("2", card, "Read the card", "Show it, read it, the team answers"),
             ("3", score, "Score it", "Correct answers earn the points")]
    cols = "".join(f'<div class="step"><div class="num">{n}</div><div class="crop">{img}</div><div class="cap">{a}<span>{b_}</span></div></div>' for n, img, a, b_ in steps)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:72px;margin-top:20px">How it works</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Three steps, and the Final Round decides the winner</div>'
        f'<div style="position:relative;display:flex;gap:30px;margin-top:90px;align-items:flex-start">{cols}'
        f'<div class="swm" style="font-size:160px">PREVIEW</div></div>'
        f'<div class="band">Pick <em>·</em> read <em>·</em> answer <em>·</em> score</div></div>')


def preview_square_3(imgs):
    rg = ranges()
    labels = [("Wall tiles", "30 tiles for a wall or pocket chart"), ("Final Round", "card and wager slips"), ("Score sheets", "6 teams, 2 pages"),
              ("Blank cards", "write your own questions"), ("Answer key", "2 pages, with the reason for each"), ("Teacher notes", "team sizes, how to play")]
    tiles = "".join(f'<div style="width:206px"><div class="shot"><img src="{src}"></div><div class="lbl" style="margin-top:12px">{a}<span>{b}</span></div></div>'
                    for src, (a, b) in zip(imgs, labels))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:16px">Everything you need</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Board, cards, score sheets, Final Round and answer key</div>'
        f'<div style="position:relative;display:flex;flex-wrap:wrap;gap:22px 40px;width:900px;margin-top:34px;justify-content:center">{tiles}'
        f'<div class="swm" style="font-size:140px">PREVIEW</div></div>'
        f'<div class="band">{rg["total"]} pages <em>·</em> answer key included <em>·</em> no prep</div></div>')


# ---------------------------------------------------------------- upload text
def beats_note():
    return "Rhythm questions use a one-line rhythm staff and count a quarter note as 1 beat."


def upload_md():
    rg = ranges()
    n = rg["total"]
    desc = f"""Need a review that gets the whole class engaged instead of dreading it? This quiz game show style music review game board gives you a printable 5 x 5 game board, 25 question cards and everything for a team game in one class period: score sheets, a Final Round with a wager and a full answer key. Nothing to prep except printing and cutting.

WHAT'S INCLUDED ({n} pages, PDF, US Letter)
• Cover page (1 page)
• Teacher notes (1 page) and How to Play with team sizes, scoring and the Final Round wager rule (1 page)
• Game board: 5 categories x 5 point values, 100 to 500 (1 page)
• Wall and pocket-chart tiles: 5 category headings and 25 point tiles (1 page)
• 25 question cards plus 5 category cards, one page per category, six cards a page ({CAT_PAGES} pages)
• Final Round card with 4 wager slips (1 page)
• Team score sheets for 6 teams, three teams a page (2 pages)
• Blank game board for your own categories (1 page)
• Blank question cards, six per page (1 page)
• Answer key for all 26 questions, with the reason for each answer (2 pages)
• Terms of use and thank-you page (1 page)

THE FIVE CATEGORIES (difficulty rises from 100 to 500)
• Note Names: treble clef notes drawn on the staff, including middle C on a ledger line and a sharp
• Rhythm and Counting: count the beats of notes, rests and dotted notes
• Symbols and Terms: dynamics, fermata, tempo words, repeat signs and ties
• Instrument Families: strings, woodwinds, brass and percussion (questions in words only)
• History and Composers: Tchaikovsky, Beethoven, Vivaldi, Scott Joplin and ragtime, and Bach

HOW IT WORKS
Teams take turns choosing a category and a value. The host shows or reads the card, the team answers, and correct answers score the points. After all 25 squares, every team wagers on the Final Round question. Use the board on a table, or cut the tiles and build a wall or pocket-chart board. Use the blank board and cards to add your own categories. {beats_note()}

• Grades 3–6
• Non-seasonal: works all year
• Prints well in black and white
• No songs, lyrics, instrument pictures or copyrighted characters

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.

{DISCLOSURE}"""
    return f"""# UPLOAD: {TITLE}, quiz game show style (TpT 108)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`.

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

3rd, 4th, 5th, 6th (`3rd-grade`, `4th-grade`, `5th-grade`, `6th-grade` in tpt.json).

## 4. Subjects and tags

- Subject: Music
- Tags: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Resource type

- Games
- Activities
- Printables

(`tools/tpt.js` does not set resource type; pick these by hand if TpT asks.)

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Pr4.2 (notation and structure) and MU:Cn11.0 (music history), grades 3–6. Leave blank if unsure.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. Queue price. {n} pages.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the game board, question cards for Note Names and for Rhythm and Counting, and answer key page 1.

## 9. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© {YEAR} {STORE} · {BRAND} · For single-classroom use".
- [ ] The listing, cover and PDF never use the name or marks of any TV show; the game is described as "quiz game show style".
- [ ] Run `node tools/tpt.js publish <this item folder> --dry-run` first to confirm the tags and the "Other Digital Goods - No Physical Media" tax code.
"""


def tpt_json(pages):
    return {
        "price": PRICE, "license_price": PRICE,
        "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES,
        "subjects": ["Music"],
        "tags": TAGS,
        "formats": ["PDF"],
        "pages": pages,
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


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
    pdf_png(PDF, ix["board"], "board", 120)
    pdf_png(PDF, ix[("cards", 1)], "cards2", 120)
    for key, name in ((("tiles",), "t_tiles"), (("final",), "t_final"), (("score", 0), "t_score"), (("blankcards",), "t_blank"),
                      (("key", 0), "t_key"), (("teacher",), "t_teach")):
        pdf_png(PDF, ix[key if len(key) > 1 else key[0]], name, 90)
    sq = [write("cover.html", cover_square()), write("p1.html", preview_square_1("board.png", "cards2.png")), write("p2.html", preview_square_2()),
          write("p3.html", preview_square_3(["t_tiles.png", "t_final.png", "t_score.png", "t_blank.png", "t_key.png", "t_teach.png"]))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(len(plan())), f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"built {PDF} ({len(plan())} pages), {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")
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
    subprocess.run(["pdftoppm", "-png", "-r", str(dpi), "-f", str(page), "-l", str(page), "-singlefile", src,
                    os.path.join(BUILD, out)], check=True)


def attrs(s):
    return {k: v for k, v in re.findall(r'([\w-]+)="([^"]*)"', s)}


def tags(h, name, cls):
    return [attrs(m) for m in re.findall(rf'<{name} class="{cls}"([^>]*?)/?>', h)]


def inside(bb, rect, m):
    x0, y0, x1, y1 = bb
    rx, ry, rw, rh = rect
    return x0 >= rx + m - 0.011 and y0 >= ry + m - 0.011 and x1 <= rx + rw - m + 0.011 and y1 <= ry + rh - m + 0.011


def nums(s):
    return [float(v) for v in s.split(",")]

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
    """Rendered pages at 96 dpi: gap between body and footer rule >= 8 px; no blank band over 12% of the page height."""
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




# ---------------------------------------------------------------- checks
def near(a, b, t=0.011):
    return abs(float(a) - float(b)) <= t


def fn(x):
    return float(x)


def read_notes(h):
    """Re-read a drawn staff from its coordinates: clef, staff lines, heads with their accidentals, ledger lines and stems."""
    errs = []
    clef = tags(h, "text", "cf")
    if len(clef) != 1 or clef[0]["data-cp"] != "E050" or not near(clef[0]["y"], 3.0):
        errs.append("treble clef glyph missing or not on the G line (2nd line)")
    sl = sorted(fn(a["y1"]) for a in tags(h, "line", "sl"))
    if len(sl) != 5 or any(not near(y, i) for i, y in enumerate(sl)):
        errs.append("staff must have exactly five lines one space apart")
    heads = sorted(tags(h, "text", "nh"), key=lambda a: fn(a["x"]))
    accs = tags(h, "text", "gl")
    leds = tags(h, "line", "ld")
    stems = tags(h, "line", "sm")
    if len(stems) != len(heads):
        errs.append("one stem per note head needed")
    got = []
    for hd in heads:
        hx, hy = fn(hd["x"]), fn(hd["y"])
        pos = (4 - hy) * 2
        st = round(pos)
        if abs(pos - st) > 1e-6 or int(hd["data-step"]) != st:
            errs.append("note head not on a line or space of the staff grid")
            continue
        if hd["data-cp"] != "E0A4":
            errs.append("quarter note needs a filled head")
        L, octv = pitch_letter(st)
        acc = [a for a in accs if a.get("data-acc") and near(a["y"], hy) and 0 < hx - (fn(a["x"]) + gbox(CP["sharp"])[2]) < 0.6]
        if acc and acc[0]["data-cp"] != "E262":
            errs.append("accidental is not a sharp")
        got.append((L, octv, bool(acc), st))
        want_led = sorted(4 - s / 2 for s in ledger_steps(st))
        have = sorted(fn(a["y1"]) for a in leds if fn(a["x1"]) <= hx - 0.39 and fn(a["x2"]) >= hx + HEAD_W + 0.39 and near(fn(a["x1"]), hx - 0.4))
        if len(have) != len(want_led) or any(not near(a, b) for a, b in zip(have, want_led)):
            errs.append(f"ledger lines for {L}{octv}: drawn {have}, needed {want_led}")
        up = st < 4
        sx = hx + HEAD_W - STEM_W / 2 if up else hx + STEM_W / 2
        s_ = [s for s in stems if near(s["x1"], sx, 0.01)]
        if len(s_) != 1:
            errs.append(f"{L}{octv}: stem missing or on the wrong side of the head")
        else:
            s_ = s_[0]
            want_dir = "up" if up else "down"
            y2 = hy - STEM_LEN if up else hy + STEM_LEN
            y1 = hy - 0.168 if up else hy + 0.168
            if s_["data-dir"] != want_dir or not near(s_["y1"], y1) or not near(s_["y2"], y2):
                errs.append(f"{L}{octv}: stem must go {want_dir} (up below the middle line, down on or above it) and be 3.5 spaces long")
    for a, b in zip(heads, heads[1:]):
        if fn(b["x"]) - fn(a["x"]) < HEAD_W + 1.2:
            errs.append("note heads too close together")
    xr = max(fn(a["x2"]) for a in tags(h, "line", "sl"))
    if heads and fn(heads[-1]["x"]) + HEAD_W + 1.5 > xr:
        errs.append("last note too close to the end of the staff")
    return errs, got


def name_answer(got, final=False):
    names = [L + (" sharp" if acc else "") for L, _, acc, _ in got]
    if final:
        return f'{", ".join(names)} (the word {"".join(names)})'
    if len(names) == 1:
        return names[0] + (" (middle C)" if (got[0][0], got[0][1]) == ("C", 4) and not got[0][2] else "")
    return ", ".join(names)


def read_rhythm(h):
    """Beats from the drawing: head type, stem, beam, dots and rests."""
    errs = []
    heads = sorted(tags(h, "text", "nh"), key=lambda a: fn(a["x"]))
    rests = tags(h, "text", "rs")
    dots = tags(h, "text", "dt")
    stems = tags(h, "line", "sm")
    beams = tags(h, "rect", "bm")
    line = tags(h, "line", "sl")
    if len(line) != 1 or not near(line[0]["y1"], 0) or not near(line[0]["y2"], 0):
        errs.append("rhythm staff must be one line at y = 0")
    items = []
    dl = gbox(CP["dot"])
    for hd in heads:
        hx = fn(hd["x"])
        cp = hd["data-cp"]
        st = [s for s in stems if near(s["x1"], hx + HEAD_W - STEM_W / 2, 0.01)]
        if not near(hd["y"], 0):
            errs.append("rhythm heads sit on the line")
        if cp == "E0A2":
            if st:
                errs.append("a whole note has no stem")
            dur, kind = 4.0, "whole"
        else:
            if len(st) != 1 or st[0]["data-dir"] != "up" or not near(st[0]["y2"], -STEM_LEN) or not near(st[0]["y1"], -0.168):
                errs.append("stem missing, wrong side or wrong length")
                continue
            if cp == "E0A3":
                dur, kind = 2.0, "half"
            elif cp == "E0A4":
                bm = [b for b in beams if abs(fn(b["x"]) - (hx + HEAD_W - STEM_W)) < 0.02 or abs(fn(b["x"]) + fn(b["width"]) - (hx + HEAD_W)) < 0.02]
                if bm:
                    if not near(bm[0]["y"], -STEM_LEN) or not near(bm[0]["height"], BEAM_T):
                        errs.append("beam not flush with the stem tops")
                    dur, kind = 0.5, "eighth"
                else:
                    dur, kind = 1.0, "quarter"
            else:
                errs.append("unknown note head")
                continue
        d = [x for x in dots if hx + HEAD_W < fn(x["x"]) < hx + HEAD_W + 1.0]
        if d:
            cy = fn(d[0]["y"]) - (dl[1] + dl[3]) / 2
            if len(d) != 1 or not near(cy, -0.5, 0.02):
                errs.append("augmentation dot must sit in the space above the line, to the right of the head")
            dur *= 1.5
        items.append((hx, hx + gbox(int(hd["data-cp"], 16))[4], dur, kind + ("+dot" if d else "")))
    if len(dots) != sum(1 for i in items if i[3].endswith("+dot")):
        errs.append("a dot is not attached to any note")
    for r in rests:
        if r["data-cp"] != "E4E5":
            errs.append("only quarter rests are used")
        rx = fn(r["x"])
        items.append((rx, rx + gbox(0xE4E5)[4], 1.0, "qrest"))
    for b in beams:
        covered = [hd for hd in heads if fn(b["x"]) - 0.02 <= fn(hd["x"]) + HEAD_W - STEM_W <= fn(b["x"]) + fn(b["width"]) + 0.02]
        if len(covered) != 2 or not abs(fn(b["x"]) - (fn(covered[0]["x"]) + HEAD_W - STEM_W)) < 0.02:
            errs.append("a beam must join exactly two stems")
    items.sort()
    for a, b in zip(items, items[1:]):
        if b[0] - a[1] < 0.5:
            errs.append("symbols too close together")
    # dots sit right of their head: also check the gap before the next symbol
    return errs, [(i[3], i[2]) for i in items]


TOKEN_DUR = {"w": [("whole", 4.0)], "h": [("half", 2.0)], "q": [("quarter", 1.0)], "r": [("qrest", 1.0)], "D": [("half+dot", 3.0)],
             "e": [("eighth", 0.5), ("eighth", 0.5)]}


def beats_text(x):
    return f"{x:g} beats"


def glyph_errors(q):
    h = "".join(FIGS[q["id"]].p)
    key, errs = q["spec"], []
    gl = tags(h, "text", "gl")
    heads = sorted(tags(h, "text", "nh"), key=lambda a: fn(a["x"]))
    steps = [int(a["data-step"]) for a in heads]
    bls, tks, dots = [fn(a["x1"]) for a in tags(h, "line", "bl")], [fn(a["x1"]) for a in tags(h, "line", "tk")], [fn(a["cx"]) for a in tags(h, "circle", "rd")]
    if key == "f":
        if len(gl) != 1 or gl[0]["data-cp"] != "E522":
            errs.append("f: wrong glyph")
    elif key == "fermata":
        art = [g for g in gl if g.get("data-art")]
        if len(art) != 1 or art[0]["data-cp"] != "E4C0" or steps != [4] or fn(art[0]["y"]) >= 0:
            errs.append("fermata: needs the fermata sign above the staff and a note on the middle line")
        else:
            x0, _, x1, _, _ = gbox(0xE4C0)
            if abs(fn(art[0]["x"]) + (x0 + x1) / 2 - (fn(heads[0]["x"]) + HEAD_W / 2)) > 0.02:
                errs.append("fermata: not centred over the note head")
        if [s["data-dir"] for s in tags(h, "line", "sm")] != ["down"]:
            errs.append("fermata: the note on the middle line has its stem down")
    elif key == "repeat":
        if len(tks) != 2 or len(bls) != 2 or len(dots) != 4 or len(heads) != 2:
            errs.append("repeat: needs a start and an end repeat (thick bar, thin bar, two dots each) around notes")
        else:
            xs = sorted(dots)
            if not (tks[0] < bls[0] < xs[0] <= xs[1] < fn(heads[0]["x"]) and fn(heads[-1]["x"]) + HEAD_W < xs[2] <= xs[3] < bls[1] < tks[1]):
                errs.append("repeat: dots must face the music, thick bars on the outside")
            ys = sorted(fn(a["cy"]) for a in tags(h, "circle", "rd"))
            if not all(near(a, b) for a, b in zip(ys, [1.5, 1.5, 2.5, 2.5])):
                errs.append("repeat: dots belong in the 2nd and 3rd spaces")
    elif key == "tie":
        cv = tags(h, "path", "tc")
        if len(cv) != 1 or cv[0]["data-dir"] != "1" or len(steps) != 2 or steps[0] != steps[1] or any(s >= 4 for s in steps):
            errs.append("tie: two notes of the SAME pitch with the curve on the head side (stems up, curve below)")
    return errs


# independent fact tables (not used to build the cards)
FAMILY = {"violin": "strings", "viola": "strings", "cello": "strings", "double bass": "strings", "trumpet": "brass", "trombone": "brass",
          "tuba": "brass", "clarinet": "woodwind", "flute": "woodwind", "oboe": "woodwind", "bassoon": "woodwind",
          "snare drum": "percussion", "xylophone": "percussion", "triangle": "percussion"}
STRING_SIZE = {"violin": 1, "viola": 2, "cello": 3, "double bass": 4}
TEMPO_WORD = {"allegro": "fast", "adagio": "slow", "presto": "very fast"}
WORKS = {"The Nutcracker": "Tchaikovsky", "Fifth Symphony": "Beethoven", "The Four Seasons": "Vivaldi", "The Entertainer": "Joplin"}
EXPECT = {11: r"^Loud", 12: r"Hold the note longer", 14: r"^Repeat", 15: r"^A tie$"}


def fact_errors():
    errs = []
    q = lambda c, p: BYCP[(c, p)]
    for p, fam in ((100, "strings"), (200, "brass"), (300, "percussion")):
        t = q(3, p)
        listed = [n for n in FAMILY if re.search(rf"\b{n}\b", t["text"], re.I)]
        if not listed or any(FAMILY[n] != fam for n in listed) or t["ans"].lower() != fam.capitalize().lower():
            errs.append(f"instrument question {p}: instruments {listed} do not all belong to {t['ans']}")
    t = q(3, 400)
    opts = [n for n in FAMILY if re.search(rf"\b{n}\b", t["text"].split(":")[-1], re.I)]
    odd = [n for n in opts if FAMILY[n] != "brass"]
    if len(opts) != 4 or odd != [t["ans"].lower()]:
        errs.append(f"instrument question 400: exactly one option must be a non-brass instrument ({opts})")
    t = q(3, 500)
    opts = [n for n in STRING_SIZE if re.search(rf"\b{n}\b", t["text"], re.I)]
    if len(opts) != 4 or max(opts, key=STRING_SIZE.get) != t["ans"].lower():
        errs.append("instrument question 500: the answer must be the largest bowed string instrument listed")
    t = q(2, 300)
    opts = [w for w in TEMPO_WORD if w in t["text"]]
    if sorted(opts) != sorted(TEMPO_WORD) or [w for w in opts if TEMPO_WORD[w] == "slow"] != [t["ans"].lower()]:
        errs.append("tempo question: the answer must be the one slow tempo word among the options")
    for p in (100, 200, 300, 400):
        t = q(4, p)
        hit = [w for w in WORKS if w.lower() in t["text"].lower() or (w == "The Entertainer" and "entertainer" in t["text"].lower())]
        if not hit or not all(WORKS[w] in t["ans"] or (WORKS[w] == "Joplin" and t["ans"] == "Ragtime") for w in hit):
            errs.append(f"history question {p}: the work named does not match the composer or style in the answer")
    t = q(4, 500)
    if "1685" not in t["text"] or "Bach" not in t["text"] or t["ans"] != "Eisenach" or "Eisenach" not in t["text"]:
        errs.append("Bach question: born 1685 in Eisenach")
    t = q(4, 400)
    if "Joplin" not in t["text"] or t["ans"] != "Ragtime":
        errs.append("Joplin question must have the answer Ragtime")
    for qid, pat in EXPECT.items():
        if not re.search(pat, QBY[qid]["ans"]):
            errs.append(f"answer of question {qid} lacks its standard meaning")
    return errs


def verify_data():
    errs = []
    if N_Q != 25 or [sum(1 for x in QS if x["cat"] == c) for c in range(5)] != [5] * 5:
        errs.append("need 25 questions, 5 per category")
    for c in range(5):
        if [x["pts"] for x in QS if x["cat"] == c] != VALUES:
            errs.append(f"category {c}: values must be 100..500 in order")
    if len({x["text"] + str(x["spec"]) for x in ALLQ}) != len(ALLQ) or len({x["ans"] for x in ALLQ if x["kind"] != "text" or True}) < len(ALLQ) - 5:
        errs.append("duplicate questions")
    if [x["cat"] for x in QS] != sorted(x["cat"] for x in QS):
        errs.append("questions must be in category order")
    if len(LISTING_TITLE) > 80:
        errs.append("title over 80 characters")
    for q in ALLQ:
        h = "".join(FIGS[q["id"]].p) if FIGS[q["id"]] else ""
        if q["kind"] == "notes":
            e, got = read_notes(h)
            errs += [f"Q{q['id']}: {x}" for x in e]
            spec = [f"{L}{'#' if acc else ''}{o}" for L, o, acc, _ in got]
            if spec != q["spec"]:
                errs.append(f"Q{q['id']}: drawn notes {spec} differ from the spec {q['spec']}")
            if not e and name_answer(got, q["id"] == FINAL["id"]) != q["ans"]:
                errs.append(f"Q{q['id']}: answer '{q['ans']}' is not what the staff shows ('{name_answer(got, q['id'] == FINAL['id'])}')")
            if q["id"] == FINAL["id"] and "".join(g[0] for g in got) not in ("FACE",):
                errs.append("final round must spell FACE")
        elif q["kind"] == "rhythm":
            e, got = read_rhythm(h)
            errs += [f"Q{q['id']}: {x}" for x in e]
            want = [d for t in q["spec"] for d in TOKEN_DUR[t]]
            if [d for _, d in want] != [d for _, d in got]:
                errs.append(f"Q{q['id']}: drawn durations {got} differ from {want}")
            if [k for k, _ in want] != [k for k, _ in got]:
                errs.append(f"Q{q['id']}: drawn symbols {[k for k, _ in got]} differ from the pattern {[k for k, _ in want]}")
            total = sum(d for _, d in got)
            if beats_text(total) != q["ans"]:
                errs.append(f"Q{q['id']}: answer '{q['ans']}' but the drawing adds up to {beats_text(total)}")
        elif q["kind"] == "glyph":
            errs += [f"Q{q['id']}: {x}" for x in glyph_errors(q)]
        if re.search(r"\b(" + "|".join(BANNED) + r")\b", " ".join(str(x) for x in q.values()), re.I):
            errs.append(f"Q{q['id']}: banned word")
    errs += fact_errors()
    return errs


def decode_card_page(sec, k):
    errs = []
    chunks = sec.split('<g class="qc" data-qid="')[1:]
    want = [BYCP[(k, v)]["id"] for v in VALUES]
    if [int(c.split('"')[0]) for c in chunks] != want:
        errs.append(f"cards page {k + 1}: wrong cards or order")
        return errs
    hc = re.findall(r'<text class="hc" data-id="(\d+)" data-s="([^"]*)"', sec)
    if " ".join(unescape(s) for i, s in hc) != CATS[k].upper() or {int(i) for i, _ in hc} != {k}:
        errs.append(f"cards page {k + 1}: category card text differs from the category")
    for ch in chunks:
        qid = int(ch.split('"')[0])
        q = QBY[qid]
        ql = [unescape(attrs(t)["data-s"]) for t in re.findall(r'<text class="ql"([^>]*)>', ch)]
        if " ".join(ql) != q["text"]:
            errs.append(f"card {qid}: question text differs")
        m = re.search(r'<rect x="[\d.]+" y="[\d.]+" width="[\d.]+" height="23" rx="5" fill="#000"/><text [^>]*>(\d+)</text>', ch)
        if not m or int(m.group(1)) != q["pts"]:
            errs.append(f"card {qid}: point label is not {q['pts']}")
        if CATS[q["cat"]].upper() not in unescape(ch):
            errs.append(f"card {qid}: category label missing")
        sy = re.findall(r'<g class="sy card" data-qid="(\d+)"([^>]*)>(.*?)</g>', ch)
        if FIGS[qid] is None:
            if sy:
                errs.append(f"card {qid}: words-only card must not carry a picture")
        elif len(sy) != 1 or int(sy[0][0]) != qid or sy[0][2] != "".join(FIGS[qid].p):
            errs.append(f"card {qid}: drawn figure is not the one the answer key was checked against")
        if "ans" in ch.lower() and False:
            pass
        if q["ans"] in " ".join(ql) and q["kind"] != "text":
            errs.append(f"card {qid}: the question gives away the answer")
    return errs


def verify_pages(html):
    errs = []
    sections = html.split('<section class="page')[1:]
    n_sy = 0
    for sec in sections:
        for sy in re.findall(r'<g class="sy[^"]*"([^>]*)>', sec):
            a = attrs(sy)
            n_sy += 1
            bb, zone, sw = nums(a["data-bb"]), nums(a["data-zone"]), float(a["data-sw"])
            if not inside(bb, tuple(zone), max(sw, 1.0)):
                errs.append(f"drawing of Q{a['data-qid']} not inside its box with padding (stroke {sw:.2f})")
        for t in re.findall(r'<text class="[^"]*"([^>]*data-cell[^>]*)>', sec):
            a = attrs(t)
            if not inside(nums(a["data-bb"]), tuple(nums(a["data-cell"])), 4.0):
                errs.append(f"text '{a['data-s']}' not inside its box with 4 pt padding")
        m = re.match(r'[^>]*data-cards="(\d+)"', sec)
        if m:
            errs += decode_card_page(sec, int(m.group(1)))
        for tagc, hc, vc in (("data-board=", "bdh", "bdv"), ("data-tiles=", "tlh", "tlv")):
            if tagc in sec[:80]:
                hs = {}
                for i, s in re.findall(rf'<text class="{hc}" data-id="(\d+)" data-s="([^"]*)"', sec):
                    hs.setdefault(int(i), []).append(unescape(s))
                if [" ".join(hs.get(c, [])) for c in range(5)] != [CATS[c].upper() for c in range(5)]:
                    errs.append(f"{hc}: headings differ from the categories")
                vs = [(i, unescape(s)) for i, s in re.findall(rf'<text class="{vc}" data-id="([\d-]+)" data-s="([^"]*)"', sec)]
                want = [(f"{c}-{v}", str(v)) for c in range(5) for v in VALUES]
                if sorted(vs) != sorted(want) or len(vs) != 25:
                    errs.append(f"{vc}: the 25 point values are not 100-500 in each category")
                if [i for i, _ in vs] != [f"{c}-{v}" for c in range(5) for v in VALUES] and vc == "bdv":
                    errs.append("board values out of order")
        if 'data-score="' in sec[:80]:
            hs = {}
            for i, s in re.findall(r'<text class="sh" data-id="(\d+)" data-s="([^"]*)"', sec):
                hs.setdefault(int(i), []).append(unescape(s))
            if sum(len(v) > 0 for v in hs.values()) != 5 or any(" ".join(hs[c][:len(hs[c]) // 3]) != CATS[c].upper() for c in range(5)):
                errs.append("score sheet: category headings wrong")
            if sec.count(">TOTAL<") != 3 or sec.count("TEAM ") < 3:
                errs.append("score sheet: three team blocks needed")
        if 'data-key="' in sec[:80]:
            rows = re.findall(r'<tr data-qid="(\d+)"[^>]*>(.*?)</tr>', sec, re.S)
            k = int(re.search(r'data-key="(\d)"', sec).group(1))
            want = [BYCP[(c, v)]["id"] for c in KEY_PAGES[k][0] for v in VALUES] + ([FINAL["id"]] if KEY_PAGES[k][1] else [])
            if [int(i) for i, _ in rows] != want:
                errs.append(f"answer key page {k + 1}: wrong rows")
            for i, body in rows:
                q = QBY[int(i)]
                tds = re.findall(r"<td[^>]*>(.*?)</td>", body, re.S)
                if len(tds) != 4 or unescape(re.sub(r"<[^>]+>", "", tds[1])) != q["text"] or unescape(re.sub(r"<[^>]+>", " ", tds[3])).split("  ")[0].strip() != q["ans"]:
                    errs.append(f"key row {i}: question or answer differs")
                sy = re.findall(r'<g class="sy key" data-qid="(\d+)"[^>]*>(.*?)</g>', body)
                if (FIGS[q["id"]] is None) != (not sy) or (sy and sy[0][1] != "".join(FIGS[q["id"]].p)):
                    errs.append(f"key row {i}: picture differs from the card")
        if 'data-final="' in sec[:80]:
            ql = [unescape(attrs(t)["data-s"]) for t in re.findall(r'<text class="ql"([^>]*)>', sec)]
            if " ".join(ql) != FINAL["text"] or sec.count("WAGER SLIP") != 4:
                errs.append("final round page: card text or four wager slips wrong")
            sy = re.findall(r'<g class="sy card" data-qid="(\d+)"[^>]*>(.*?)</g>', sec)
            if len(sy) != 1 or sy[0][1] != "".join(FIGS[FINAL["id"]].p):
                errs.append("final round: figure differs")
    cards_drawn = len(re.findall(r'<g class="sy card"', html.split('<section class="page cover"')[0] + html.split('</section>', 1)[1]))
    want_cards = sum(1 for q in ALLQ if FIGS[q["id"]])
    if cards_drawn != want_cards:
        errs.append(f"{cards_drawn} pictures on cards, expected {want_cards}")
    return errs


def hero_errors():
    errs = []
    for (x0, y0, x1, y1) in hero_bounds():
        if x0 < 12 or y0 < 12 or x1 > HERO_W - 12 or y1 > HERO_H - 12:
            errs.append(f"cover art: a rotated shape comes within 12 units of the edge of its viewBox ({x0:.0f},{y0:.0f},{x1:.0f},{y1:.0f})")
    return errs


def edge_errors(path, name):
    import numpy as np
    from PIL import Image
    a = np.array(Image.open(path).convert("L"))
    H, W = a.shape
    errs = []
    band = (a < 235).mean(axis=1) > 0.9          # full-width rules, the colour panel and the black band are bleeds by design
    keep = ~band
    keep[1850:] = False
    if (a[:8, :] < 235).any() or (a[keep, :8] < 100).any() or (a[keep, -8:] < 100).any():     # dark ink only: the gold panel bleeds by design
        errs.append(f"{name}: something touches the top, left or right edge")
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
    html = open(os.path.join(BUILD, "resource.html")).read()
    errs += verify_pages(html)
    errs += hero_errors()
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
        for fam in ("bravura", "oswald", "sourcesans3"):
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
    where = {}
    for i, t in enumerate(txt, 1):
        for key, needle in (("teacher", "Teacher Notes"), ("howto", "How to Play"), ("board", "Game board: 5 categories"), ("tiles", "Wall and pocket-chart tiles"),
                            ("final", "Final Round card and wager slips"), ("blankboard", "Blank game board"), ("blankcards", "Blank question cards"),
                            ("terms", "Terms of Use")):
            if needle.upper() in t[:220].upper():
                where.setdefault(key, i)
        for c in range(5):
            if f"Question cards: {CATS[c]}".upper() in t[:240].upper():
                where.setdefault(("cards", c), i)
        for k in range(2):
            if f"Answer key {k + 1} of 2".upper() in t[:240].upper():
                where.setdefault(("key", k), i)
        for k in range(2):
            if "Team score sheets".upper() in t[:240].upper() and f"Teams {3 * k + 1} to {3 * k + 3}".upper() in t[:300].upper():
                where.setdefault(("score", k), i)
    for key in [k for k in plan() if k[0] != "cover"]:
        kk = key if len(key) > 1 else key[0]
        if where.get(kk) != ix[kk]:
            errs.append(f"page reference for {kk}: plan says {ix[kk]}, the PDF has it on {where.get(kk)}")
    tn = txt[ix["teacher"] - 1]
    for need in (rg["cards"], rg["score"], rg["key"], f"{rg['total']} pages", "Team sizes", "Standards"):
        if str(need).lower() not in tn.lower():
            errs.append(f"teacher notes: '{need}' not found")
    how = txt[ix["howto"] - 1]
    for need in ("Wager rule", "from 0 up to its current score", "fewer than 100 points", "never goes below 0", "tie, they share"):
        if need.lower() not in how.lower().replace("  ", " "):
            errs.append(f"how to play: '{need}' not found")
    bt = txt[ix["board"] - 1]
    for c in range(5):
        if " ".join(CATS[c].upper().split()) not in bt.upper() and not all(w in bt.upper() for w in CATS[c].upper().split()):
            errs.append(f"board page lacks category {CATS[c]}")
    for v in VALUES:
        if bt.count(str(v)) < 5:
            errs.append(f"board page: value {v} appears {bt.count(str(v))} times, expected 5")
    kt = txt[ix[("key", 0)] - 1] + " " + txt[ix[("key", 1)] - 1]
    for q in ALLQ:
        if re.sub(r"\s+", " ", q["ans"]) not in re.sub(r"\s+", " ", kt):
            errs.append(f"answer key lacks the answer of Q{q['id']}: {q['ans']}")
    ptxt = [PdfReader(PREVIEW_PDF).pages[i].extract_text() for i in range(len(PREVIEW_PICKS))]
    if sum("PREVIEW" in t for t in ptxt) != len(PREVIEW_PICKS):
        errs.append("preview PDF: watermark missing on some pages")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        if Image.open(p).size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000")
        errs += edge_errors(p, os.path.basename(p))
    tj = json.load(open(TPT_JSON))
    if tj["pages"] != len(rd.pages):
        errs.append("tpt.json pages != PDF pages")
    if tj["price"] != PRICE or tj["license_price"] != PRICE or not tj.get("tax_code") or PRICE != "5.00":
        errs.append("tpt.json price/license_price/tax_code (queue price is 5.00)")
    for k, f in tj["files"].items():
        if not os.path.exists(os.path.join(HERE, f)):
            errs.append(f"tpt.json file {k} missing: {f}")
    if not (1 <= len(tj["grades"]) <= 4 and 1 <= len(tj["subjects"]) <= 3 and 1 <= len(tj["tags"]) <= 6):
        errs.append("tpt.json grade/subject/tag counts out of range")
    for kind, vals, fname in (("tags", tj["tags"], "TAG-OPTIONS.json"), ("subjects", tj["subjects"], "SUBJECT-OPTIONS.json")):
        opts = json.load(open(os.path.join(TPT, fname)))
        opts = opts if isinstance(opts, list) else opts.get("options", [])
        for v in vals:
            if v not in opts:
                errs.append(f"{kind} '{v}' not in {fname}")
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    elif len(m.group(1).strip()) > 80 or m.group(1).strip() != LISTING_TITLE:
        errs.append(f"UPLOAD.md: title is {len(m.group(1).strip())} chars (max 80) or differs")
    m2 = re.search(r"^## 2\. Description\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m2 or DISCLOSURE not in m2.group(1) or "checked by hand" in up:
        errs.append("UPLOAD.md: description block missing the disclosure line (or has the old one)")
    else:
        d = m2.group(1)
        sect = d.split("WHAT'S INCLUDED")[1].split("THE FIVE")[0]
        total = sum(int(x) for x in re.findall(r"\((\d+) pages?\)", "\n".join(l for l in sect.splitlines() if l.startswith("•"))))
        if total != rg["total"] or f"({rg['total']} pages" not in d:
            errs.append(f"UPLOAD.md: included page counts add up to {total}, the PDF has {rg['total']}")
        if "Please leave a rating" not in d or "Follow the Hudson Beat store" not in d:
            errs.append("UPLOAD.md: standard closing lines missing")
        first = d.split("\n\n")[0]
        if "Need a review" not in first:
            errs.append("UPLOAD.md: description must open with the teacher problem and payoff")
    for need in (f"${PRICE}", f"{len(rd.pages)} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    alltxt = " ".join(txt + ptxt + [up, json.dumps(tj)]).lower()
    for w in BANNED:
        if w in alltxt:
            errs.append(f"banned word '{w}' appears in the product or listing text")
    for pat in (r"\bcolour", r"\bcentre\b", r"\bfavourite", r"\bgrey\b"):
        if re.search(pat, alltxt):
            errs.append(f"non-US spelling in text: {pat}")
    if DISCLOSURE not in txt[ix["terms"] - 1].replace("  ", " "):
        errs.append("terms page lacks the disclosure line")
    if "please rate" not in txt[ix["terms"] - 1].lower():
        errs.append("terms page lacks the thank-you / please-rate wording")
    for word in ("christmas", "hanukkah", "santa", "winter", "snow"):
        if word in " ".join(txt).lower():
            errs.append(f"resource text mentions '{word}' (must be non-seasonal)")
    for f in ("release", "uploaded", "QA.md"):
        if os.path.exists(os.path.join(HERE, f)):
            errs.append(f"{f} exists: not written by the builder")
    return errs


def check():
    errs = verify_data() + verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs))
        sys.exit(1)
    print(f"CHECK OK: {N_Q} questions + Final Round (5 categories x 100-500); every drawn note re-read from its coordinates "
          f"(clef, staff lines, line or space, ledger lines, sharp, stems) and every note answer recomputed from the staff; every rhythm answer recomputed from heads, stems, "
          f"beams, dots and rests; symbol cards re-read (f, fermata, repeat, tie); instrument and composer facts checked against independent tables; "
          f"every card, board square, tile, score sheet and key row decoded and matched; every drawing inside its box with padding; "
          f"PDF {len(plan())} Letter pages (footer gap >= 8px, no blank band > 12%), preview {len(PREVIEW_PICKS)} watermarked pages, fonts embedded; "
          f"images 2000x2000 with clear edges and unclipped rotated art; tpt.json and UPLOAD.md ok (page counts add up, no banned words).")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
