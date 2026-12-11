#!/usr/bin/env python3
"""Bass Clef Note Name Task Cards (TpT 128): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json, QA.md) into this folder
    python3 gen.py --check   re-read every drawn staff, recompute every answer, and verify layout, pages, fonts and files

48 printable task cards (8 per page, cut apart), three levels of 16, on a bass-clef staff (notes E2 to C4):
    Level 1  notes on the staff (G2 to A3): name the note, pick the letter, line or space
    Level 2  adds ledger-line notes (E2, F2 below; B3, C4 above): single notes and three-note cards
    Level 3  spell a word, four-note cards, letter plus octave number
Plus teacher page, scoot game directions, student reference, bonus blank cards, a two-page record sheet (48 boxes),
a 3-page answer key, thank-you page and terms.

Every staff is drawn to SVG; `--check` parses each drawn staff back (staff lines, F clef position, noteheads, ledger lines, stems) and
turns notehead heights into pitches from the geometry alone. Answers are recomputed from those pitches and matched to the key.
No pictures of real-world objects: only notation, letters, numbers and geometric shapes.
"""
import importlib.util
import json
import math
import os
import random
import re
import subprocess
import sys
from dataclasses import dataclass, field
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(TPT, rel))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


N = _load("notation001", "001-halloween-color-by-note/notation.py")

FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "bass-clef-note-name-task-cards"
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
ACCENT = "#8C5A34"       # bronze brown (used so far: 112 yellow, 113 teal, 114/118/126 icy blue, 115 amber, 116 coral, 117 violet, 119 green, 120 raspberry, 121 lime, 123 indigo, 124 burnt orange, 127 fuchsia)
TITLE = "Bass Clef Task Cards"
PRICE = "4.50"
LISTING_TITLE = "Bass Clef Note Name Task Cards | Scoot Game, Record Sheet, Answer Key | Gr 4-8"
TAGS = ["Task Cards", "Centers", "Printables", "Activities", "Games", "Assessment"]
GRADES = ["5th-grade", "6th-grade", "7th-grade", "8th-grade"]      # TpT allows 4; the title and pages say grades 4-8
SUBJECTS = ["Music", "Instrumental Music"]
SEED = 128128
NCARDS = 48
PER_LEVEL = 16
PER_PAGE = 8

# ------------------------------------------------------------------ the content
LETTERS = "CDEFGAB"
ALL13 = ["E2", "F2", "G2", "A2", "B2", "C3", "D3", "E3", "F3", "G3", "A3", "B3", "C4"]
STAFF9 = ALL13[2:11]                                   # G2 .. A3: the pitches that sit on a line or in a space
OUTSIDE = ["E2", "F2", "B3", "C4"]                     # ledger-line or just-outside notes
LINE_NOTES = ["G2", "B2", "D3", "F3", "A3"]
SPACE_NOTES = ["A2", "C3", "E3", "G3"]
OCT_CHOICES = {"A": ["A2", "A3"], "B": ["B2", "B3"], "C": ["C3", "C4"], "D": ["D3"], "E": ["E2", "E3"], "F": ["F2", "F3"], "G": ["G2", "G3"]}
WORDS = ["BEAD", "FACE", "DEAF", "CAGE", "BADGE", "FADED"]
LEVEL_PATTERNS = {
    1: "n p l n l p n l n p l n l p n l",
    2: "t n t p t n t p t n t p t n t p",
    3: "w o f w o f w o f w o f w o f w",
}
TYPE_KEY = {"n": "name", "p": "pick", "l": "ls", "t": "three", "f": "four", "w": "word", "o": "octave"}
TYPE_NAME = {"name": "Name the note", "pick": "Pick the letter", "ls": "Line or space", "three": "Name 3 notes", "four": "Name 4 notes",
             "word": "Spell the word", "octave": "Letter and octave"}
TYPE_BOX = {"name": "letter", "pick": "letter", "ls": "line/space + letter", "three": "3 letters", "four": "4 letters", "word": "the word", "octave": "letter + number"}
TASK_LINES = {
    "name": ("Name the note.", "Write its letter name."),
    "pick": ("Which letter names the note?", "Choose one of the three. Write that letter."),
    "ls": ("Line or space? Then name it.", "Write line or space, then the letter."),
    "three": ("Name all 3 notes.", "Write 3 letters, left to right."),
    "four": ("Name all 4 notes.", "Write 4 letters, left to right."),
    "word": ("Spell the word.", "Name each note. The letters spell a word."),
    "octave": ("Letter and octave number.", "Middle C is C4. Write both, like B2."),
}


def diatonic(p):
    return int(p[1:]) * 7 + LETTERS.index(p[0])


def step_of(p):
    """Half-spaces above the bottom line (G2) of the bass staff."""
    return diatonic(p) - diatonic("G2")


@dataclass
class Card:
    n: int
    level: int
    type: str
    pitches: list
    answer: str
    choices: list = field(default_factory=list)


def make_cards():
    rnd = random.Random(SEED)
    cards = []
    n = 0
    # level 1: every one of the 9 staff pitches shows up on a single-note card
    while True:
        pool = STAFF9 + [rnd.choice(STAFF9) for _ in range(7)]
        rnd.shuffle(pool)
        if all(pool[i] != pool[i + 1] for i in range(15)):
            break
    l1 = pool
    # level 2: single notes (8) cover the four outside pitches twice; three-note cards (8) cover all 13 pitches
    singles = OUTSIDE * 2
    rnd.shuffle(singles)
    while True:
        threes = [rnd.sample(ALL13, 3) for _ in range(8)]
        used = {p for t in threes for p in t}
        out_cards = sum(any(p in OUTSIDE for p in t) for t in threes)
        if used | set(singles) == set(ALL13) and out_cards >= 6:
            break
    # level 3
    octs = ["E2", "A2", "D3", "B3", "C4"]
    rnd.shuffle(octs)
    cnt = {k: 0 for k in OCT_CHOICES}
    word_p = []
    for w in WORDS:
        ps = []
        for ch in w:
            opts = OCT_CHOICES[ch]
            ps.append(opts[cnt[ch] % len(opts)])
            cnt[ch] += 1
        word_p.append(ps)
    while True:
        fours = [rnd.sample(ALL13, 4) for _ in range(5)]
        if sum(any(p in OUTSIDE for p in f) for f in fours) >= 4:
            break
    it = {"l1": iter(l1), "s": iter(singles), "t": iter(threes), "o": iter(octs), "w": iter(word_p), "f": iter(fours)}
    for lv in (1, 2, 3):
        for t in LEVEL_PATTERNS[lv].split():
            n += 1
            ty = TYPE_KEY[t]
            if lv == 1 and ty in ("name", "pick", "ls"):
                ps = [next(it["l1"])]
            elif ty in ("name", "pick"):
                ps = [next(it["s"])]
            elif ty == "three":
                ps = next(it["t"])
            elif ty == "four":
                ps = next(it["f"])
            elif ty == "word":
                ps = next(it["w"])
            else:
                ps = [next(it["o"])]
            cards.append(Card(n, lv, ty, ps, answer_for(ty, ps)))
    # pick cards: the right letter plus its two staff neighbours, answer spot spread over the three places
    picks = [c for c in cards if c.type == "pick"]
    spots = [0, 1, 2] * 3
    rnd.shuffle(spots)
    for c, spot in zip(picks, spots):
        ltr = c.pitches[0][0]
        i = LETTERS.index(ltr)
        near = [LETTERS[(i - 1) % 7], LETTERS[(i + 1) % 7]]
        rnd.shuffle(near)
        ch = near[:]
        ch.insert(spot, ltr)
        c.choices = ch
    return cards


def answer_for(ty, ps):
    if ty in ("name", "pick"):
        return ps[0][0]
    if ty == "ls":
        return ("line " if step_of(ps[0]) % 2 == 0 else "space ") + ps[0][0]
    if ty in ("three", "four"):
        return " ".join(p[0] for p in ps)
    if ty == "word":
        return "".join(p[0] for p in ps)
    return ps[0]


# ------------------------------------------------------------------ notation
S_CARD = 7.0


def staff_svg(pitches, s, length, x0=2.0, head="quarter", labels=None, numbers=False, below=5.4, start=4.1):
    """A bass staff (F clef + notes). The bottom line sits at yb = 7s, so C4 and its ledger line fit above. Returns (svg markup, width, height)."""
    yb = 7.0 * s
    out = []
    for i in range(5):
        y = yb - i * s
        out.append(f'<line x1="{x0:.2f}" y1="{y:.2f}" x2="{x0 + length:.2f}" y2="{y:.2f}" stroke="#000" stroke-width="{N.STAFF_W * s:.2f}"/>')
    out.append(N.glyph("fClef", x0 + 0.3 * s, yb - 3 * s, s))
    area0 = x0 + start * s
    area = length - start * s - 0.6 * s
    gap = area / max(1, len(pitches))
    hw = N.GLYPH["noteheadWhole" if head == "whole" else "noteheadBlack"][2][0] * s
    for i, p in enumerate(pitches):
        cx = area0 + gap * (i + 0.5)
        out.append(N.note_svg(p, "bass", cx - hw / 2, yb, s, head))
        if labels is not None:
            out.append(f'<text x="{cx:.2f}" y="{yb + 4.6 * s:.2f}" font-family="Oswald" font-weight="700" font-size="{2.1 * s:.2f}" '
                       f'text-anchor="middle" fill="#000">{labels[i]}</text>')
        if numbers:
            out.append(f'<text x="{cx:.2f}" y="{yb + 4.4 * s:.2f}" font-family="Oswald" font-weight="500" font-size="{1.5 * s:.2f}" '
                       f'text-anchor="middle" fill="#666">{i + 1}</text>')
    w = x0 + length + 2
    h = yb + (7.2 * s if labels is not None else below * s)
    return "".join(out), w, h


def staff_block(pitches, s, length, cls="ex", **kw):
    body, w, h = staff_svg(pitches, s, length, **kw)
    return (f'<svg class="{cls}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}" width="{w:.1f}pt" height="{h:.1f}pt" '
            f'style="display:block">{body}</svg>')


def card_length(n, s=S_CARD):
    return min(236.0, max(130.0, (4.1 + 5.5 * n + 0.6) * s))


def card_staff(c):
    multi = len(c.pitches) > 1
    return staff_block(c.pitches, S_CARD, card_length(len(c.pitches)), numbers=multi, below=5.4 if multi else 3.4)


def blank_staff(s=6.0, length=220.0):
    body, w, h = staff_svg([], s, length)
    return (f'<svg class="ex blank" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}" width="{w:.1f}pt" height="{h:.1f}pt" style="display:block">{body}</svg>')


# ------------------------------------------------------------------ the accuracy check: read a drawn staff back to pitches
def pitch_from_step(st):
    k = LETTERS.index("G") + st
    return f"{LETTERS[k % 7]}{2 + k // 7}"


LINE_RE = re.compile(r'<line x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)" stroke="#000" stroke-width="([\d.]+)"/>')
HEAD_RE = re.compile(r'<text x="([\d.]+)" y="([\d.]+)" font-family="Bravura" font-size="([\d.]+)" fill="[^"]+">&#x(E0A4|E0A2);</text>')
CLEF_RE = re.compile(r'<text x="([\d.]+)" y="([\d.]+)" font-family="Bravura" font-size="([\d.]+)" fill="[^"]+">&#x(E[0-9A-F]{3});</text>')


def read_staff(svgtxt):
    """Parse a staff drawn by staff_svg back into pitches, using only the drawn geometry. Returns (pitches, errors)."""
    errs = []
    lines = [tuple(float(v) for v in m) for m in LINE_RE.findall(svgtxt)]
    heads = HEAD_RE.findall(svgtxt)
    fs = {float(f) for _, _, f, _ in CLEF_RE.findall(svgtxt)}
    s = (list(fs)[0] / 4) if len(fs) == 1 else None
    if s is None:
        return None, ["glyph sizes are not uniform"]
    staff = sorted({round(l[1], 2) for l in lines if abs(l[4] - N.STAFF_W * s) < 0.006 and abs(l[1] - l[3]) < 0.01})
    if len(staff) != 5:
        return None, [f"found {len(staff)} staff lines"]
    gaps = [staff[i + 1] - staff[i] for i in range(4)]
    sp = sum(gaps) / 4
    if max(gaps) - min(gaps) > 0.05:
        errs.append("staff lines unevenly spaced")
    if abs(sp - s) > 0.05:
        errs.append("staff space differs from the glyph scale")
    yb = staff[-1]
    clefs = [(float(x), float(y), cp) for x, y, f, cp in CLEF_RE.findall(svgtxt) if cp not in ("E0A4", "E0A2")]
    if len(clefs) != 1 or clefs[0][2] != "E062":
        errs.append("no single F clef (E062) found")
    elif abs(clefs[0][1] - (yb - 3 * sp)) > 0.05:
        errs.append("bass clef is not sitting on the F line (line 4)")
    ledgers = [l for l in lines if abs(l[4] - N.LEDGER_W * s) < 0.006]
    stems = [l for l in lines if abs(l[4] - N.STEM_W * s) < 0.006]
    out = []
    for hx, hy, _, g in sorted(((float(x), float(y), f, cp) for x, y, f, cp in heads)):
        st = (yb - hy) / (sp / 2)
        if abs(st - round(st)) > 0.02:
            errs.append(f"notehead at y={hy} is between a line and a space")
        st = round(st)
        p = pitch_from_step(st)
        out.append(p)
        hw = (1.18 if g == "E0A4" else 1.688) * sp
        mine = sorted(round((yb - l[1]) / (sp / 2)) for l in ledgers if l[0] < hx + hw / 2 < l[2])
        want = sorted(list(range(-2, st - 1, -2)) if st <= -2 else list(range(10, st + 1, 2)) if st >= 10 else [])
        if mine != want:
            errs.append(f"{p}: ledger lines at steps {mine}, should be {want}")
        for l in ledgers:
            if l[0] < hx + hw / 2 < l[2] and (l[0] > hx - 0.3 * sp or l[2] < hx + hw + 0.3 * sp):
                errs.append(f"{p}: ledger line too short")
        if g == "E0A4":
            mine_st = [l for l in stems if hx - 0.3 < l[0] < hx + hw + 0.3]
            if len(mine_st) != 1:
                errs.append(f"{p}: {len(mine_st)} stems")
            else:
                l = mine_st[0]
                up = min(l[1], l[3]) < hy - sp
                if up != (st < 4):
                    errs.append(f"{p}: stem {'up' if up else 'down'}; on or above the middle line stems go down, below it up")
                if abs(abs(l[1] - l[3]) - 3.3 * sp) > 0.5 * sp:
                    errs.append(f"{p}: stem length off")
                if (up and abs(l[0] - (hx + hw)) > 0.15 * sp) or ((not up) and abs(l[0] - hx) > 0.15 * sp):
                    errs.append(f"{p}: stem on the wrong side of the notehead")
    return out, errs


def expected_answer(c, pitches):
    """Recompute the card's answer from pitches read off the drawing (not from the data)."""
    return answer_for(c.type, pitches)


# ------------------------------------------------------------------ html scaffolding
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
.top.sl .t { font-size: 19pt; }
.top.sl .t small { font-size: 10.5pt; margin-top: 3pt; }
.tag { text-align: right; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.top.sl .tag .lv { font-size: 13pt; }
.tag .lv.ak { background: ACCENT; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.name { display: flex; gap: 18pt; font-size: 12pt; margin: 9pt 0 5pt; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.6in; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: 1pt solid #000; padding-top: 3pt; margin-top: 8pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
/* task cards */
.cgrid { flex: 1; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: repeat(4, 1fr); margin-top: 8pt; border: 1pt dashed #000; min-height: 0; }
.tc { position: relative; display: flex; flex-direction: column; padding: 8pt 10pt 6pt; min-height: 0; border-right: 1pt dashed #000; border-bottom: 1pt dashed #000; }
.tc:nth-child(2n) { border-right: 0; }
.tc:nth-last-child(-n+2) { border-bottom: 0; }
.th { display: flex; gap: 8pt; align-items: flex-start; }
.cn { flex: none; width: 23pt; height: 23pt; border-radius: 50%; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 13pt; text-align: center; line-height: 24pt; }
.tt b { display: block; font-size: 11pt; line-height: 1.12; font-weight: 700; }
.tt span { display: block; font-size: 8.6pt; line-height: 1.18; margin-top: 1.5pt; color: #222; }
.tm { flex: 1; display: flex; flex-direction: column; justify-content: center; align-items: center; min-height: 0; }
.tf { display: flex; justify-content: space-between; font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; letter-spacing: .08em; font-size: 7.4pt; color: #333; }
.words { display: flex; gap: 11pt; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; line-height: 1; margin: 2pt 0 5pt; white-space: nowrap; }
.words i { font-style: normal; }
.words i.r { font-weight: 300; font-size: 12.5pt; letter-spacing: .02em; padding-top: 1.6pt; }
.opts { display: flex; flex-direction: column; gap: 3pt; width: 100%; align-items: center; }
.op { display: flex; align-items: center; gap: 5pt; }
.op b { flex: none; width: 16pt; height: 16pt; background: #000; color: #fff; border-radius: 3pt; font-family: 'Oswald'; font-weight: 700; font-size: 11pt; text-align: center; line-height: 17pt; }
.tc.tb .tm { justify-content: space-around; }
.lines { width: 100%; }
.lines i { display: block; border-bottom: 1pt solid #000; height: 14pt; margin-top: 1pt; }
/* record sheet */
.rgrid { flex: 1; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: repeat(12, 1fr); gap: 5pt 10pt; margin-top: 4pt; min-height: 0; }
.rb { border: 1.3pt solid #000; border-radius: 5pt; position: relative; padding: 3pt 6pt; }
.rb .rn { position: absolute; left: 5pt; top: 4pt; width: 22pt; height: 22pt; border-radius: 50%; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 12.5pt; text-align: center; line-height: 23pt; }
.rb .rl { position: absolute; right: 7pt; top: 4pt; font-family: 'Oswald'; font-weight: 300; font-size: 8.5pt; color: #333; text-transform: uppercase; letter-spacing: .06em; }
.score { display: flex; align-items: center; justify-content: space-between; border: 1.3pt dashed #000; border-radius: 6pt; padding: 6pt 10pt; font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 11pt; letter-spacing: .03em; margin-top: 7pt; }
.score .sb { display: inline-block; width: 32pt; height: 17pt; border: 1pt solid #000; border-radius: 3pt; vertical-align: middle; margin: 0 3pt 0 5pt; background: #fff; }
/* key */
.kgrid { flex: 1; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: repeat(8, 1fr); gap: 4pt 16pt; margin-top: 6pt; min-height: 0; }
.ke { border-bottom: .6pt solid #aaa; padding-bottom: 2pt; min-height: 0; display: flex; flex-direction: column; justify-content: space-between; }
.ke .kt { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 8.5pt; letter-spacing: .07em; color: #333; display: flex; justify-content: space-between; }
.ke .ka { font-size: 9.8pt; line-height: 1.15; }
.ke .ka b { font-weight: 700; color: #000; }
.ke .ka .kl { font-family: 'Oswald'; font-weight: 700; background: ACCENT; color: #fff; border-radius: 3pt; padding: 0 5pt 1pt; margin-right: 3pt; }
.ke svg { display: block; }
/* doc pages */
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13.5pt; margin: 11pt 0 4pt; letter-spacing: .02em; }
.doc p, .doc li { font-size: 10.5pt; line-height: 1.36; margin: 0 0 4.5pt; }
.doc ul { margin: 0 0 4pt; padding-left: 16pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 8pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 10pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 3pt 6pt; text-align: left; vertical-align: middle; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; }
.doc td.sy { text-align: center; padding: 2pt 4pt; width: 86pt; }
.cols { display: flex; gap: 22pt; }
.cols > div { flex: 1; min-width: 0; }
.steps { counter-reset: st; margin: 0 0 4pt; padding: 0; list-style: none; }
.steps li { counter-increment: st; position: relative; padding-left: 28pt; margin-bottom: 6pt; }
.steps li::before { content: counter(st); position: absolute; left: 0; top: 0; width: 20pt; height: 20pt; background: #000; color: #fff; border-radius: 50%;
                    font-family: 'Oswald'; font-weight: 700; text-align: center; line-height: 21pt; font-size: 11pt; }
.ways { display: grid; grid-template-columns: 1fr 1fr; gap: 7pt 14pt; }
.way { border: 1.2pt solid #000; border-radius: 6pt; padding: 6pt 9pt 5pt; }
.way h3 { margin: 0 0 2pt; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12pt; letter-spacing: .03em; }
.way h3 i { font-style: normal; display: inline-block; background: ACCENT; color: #fff; border-radius: 50%; width: 17pt; height: 17pt; line-height: 18pt; text-align: center; font-size: 10.5pt; margin-right: 6pt; }
.way p { margin: 0; font-size: 9.8pt; line-height: 1.3; }
.lvrow { display: flex; gap: 10pt; margin: 3pt 0 6pt; }
.lvbox { flex: 1; border: 1.2pt solid #000; border-radius: 6pt; padding: 5pt 8pt 5pt; }
.lvbox b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; letter-spacing: .03em; display: block; }
.lvbox b i { font-style: normal; color: ACCENT; }
.lvbox span { display: block; font-size: 9.6pt; line-height: 1.25; margin-top: 2pt; }
""".replace("ACCENT", ACCENT)




CSS += """
.pk { display: flex; gap: 11pt; justify-content: center; margin-top: 3pt; }
.pk i { font-style: normal; width: 36pt; height: 20pt; border: 1.3pt solid #000; border-radius: 10pt; text-align: center; font-family: 'Oswald'; font-weight: 700; font-size: 14pt; line-height: 19pt; }
.tc.tb .tm { justify-content: space-around; }
.doc .smallnote { font-size: 9.3pt; color: #333; }
.refbox { border: 1.3pt solid #000; border-radius: 7pt; padding: 5pt 9pt 6pt; }
.refbox .sec { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12pt; letter-spacing: .02em; margin: 0 0 3pt; }
.refbox p { font-size: 10.2pt; line-height: 1.3; margin: 3pt 0 0; }
"""


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}{COVER_CSS}</style></head><body>{"".join(pages)}</body></html>')


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"

# pages: 1 cover, 2 teacher, 3 scoot directions, 4 student reference, 5-10 cards, 11 bonus blank cards, 12-13 record sheet, 14-16 answer key, 17 thanks, 18 terms
P_COVER, P_TEACH, P_SCOOT, P_REF, P_CARD0 = 1, 2, 3, 4, 5
N_CARDPAGES = NCARDS // PER_PAGE
P_BLANK = P_CARD0 + N_CARDPAGES
P_REC0 = P_BLANK + 1
N_REC = 2
P_KEY0 = P_REC0 + N_REC
KEY_PER = 16
N_KEYPAGES = NCARDS // KEY_PER
P_THANKS = P_KEY0 + N_KEYPAGES
P_TERMS = P_THANKS + 1
TOTAL_PAGES = P_TERMS
BLANK_OK = {P_THANKS, P_TERMS}

LEVELS = [
    {"n": 1, "text": "Notes on the staff, G to A: name the note, pick the letter, line or space"},
    {"n": 2, "text": "Adds notes below and above on ledger lines (E, F, B, C): single notes and three-note cards"},
    {"n": 3, "text": "Spell a word, name four notes, write the letter and octave number"},
]


def card_page_no(n):
    return P_CARD0 + (n - 1) // PER_PAGE


def key_page_no(n):
    return P_KEY0 + (n - 1) // KEY_PER


def top(title, sub, tag, tagsub, ak=False, slim=False):
    return (f'<div class="top{" sl" if slim else ""}"><div class="h t">{title}<small>{sub}</small></div>'
            f'<div class="tag"><div class="lv{" ak" if ak else ""}">{tag}</div><div class="ln">{tagsub}</div></div></div>')


# ------------------------------------------------------------------ the cards
def card_html(c):
    a, b = TASK_LINES[c.type]
    sub = f"<span>{escape(b)}</span>" if b else ""
    extra = ""
    if c.type == "pick":
        extra = f'<div class="pk" data-choices="{"".join(c.choices)}">{"".join(f"<i>{x}</i>" for x in c.choices)}</div>'
    body = f'<div class="tm">{card_staff(c)}{extra}</div>'
    return (f'<div class="tc" data-n="{c.n}" data-type="{c.type}" data-level="{c.level}">'
            f'<div class="th"><span class="cn">{c.n}</span><div class="tt"><b>{escape(a)}</b>{sub}</div></div>{body}'
            f'<div class="tf"><span>Level {c.level}</span><span>Answer in box {c.n}</span></div></div><!--/tc-->')


def card_page(k, cards, watermark=False):
    cs = cards[k * PER_PAGE:(k + 1) * PER_PAGE]
    lv = cs[0].level
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    return (f'<section class="page" data-card-page="{k + 1}">{wm}'
            f'{top(TITLE, f"Cards {cs[0].n} to {cs[-1].n} · cut on the dashed lines", f"LEVEL {lv}", f"Page {k % 2 + 1} of 2 for this level", slim=True)}'
            f'<div class="cgrid">{"".join(card_html(c) for c in cs)}</div>'
            f'{foot(COPY, f"Answer key on page {key_page_no(cs[0].n)} · Page {P_CARD0 + k}")}</section>')


BLANK_PROMPTS = [
    ("Write a note on a line.", "Then name it."),
    ("Write a note in a space.", "Then name it."),
    ("Write a note below the staff.", "Use a ledger line if you need one."),
    ("Write a note above the staff.", "Use a ledger line if you need one."),
    ("Write a note for each letter: B A G.", "Use any octave on the staff."),
    ("Write a note for each letter: D E F.", "Use any octave on the staff."),
    ("Write middle C (C4).", "Then write the C an octave lower (C3)."),
    ("Write your own mystery note.", "Swap with a partner. Name it."),
]


def blank_card_html(i):
    a, b = BLANK_PROMPTS[i]
    return (f'<div class="tc tb"><div class="th"><span class="cn">{i + 1}</span><div class="tt"><b>{escape(a)}</b><span>{escape(b)}</span></div></div>'
            f'<div class="tm">{blank_staff(6.4, 230)}<div class="lines" style="width:70%"><i></i></div></div>'
            f'<div class="tf"><span>Make your own</span><span>Partner names the notes</span></div></div>')


def blank_page():
    return (f'<section class="page" data-blank="1">'
            f'{top("Make Your Own", "Bonus cards: write notes on the staff, swap with a partner, name them", "BONUS", "8 blank-staff cards", slim=True)}'
            f'<div class="cgrid">{"".join(blank_card_html(i) for i in range(PER_PAGE))}</div>'
            f'{foot(COPY, f"Page {P_BLANK}")}</section>')


# ------------------------------------------------------------------ record sheet and key
def record_page(k, cards):
    cs = cards[k * 24:(k + 1) * 24]
    boxes = "".join(f'<div class="rb" data-n="{c.n}" data-type="{c.type}"><span class="rn">{c.n}</span><span class="rl">{TYPE_BOX[c.type]}</span></div>' for c in cs)
    extra = ""
    if k == N_REC - 1:
        extra = ('<div class="score"><span>Check with the answer key</span><span>Right<i class="sb"></i>out of 48</span></div>')
    return (f'<section class="page" data-rec="{k + 1}">'
            f'{top("Record Sheet", f"Write your answer in the box with the card number · cards {cs[0].n} to {cs[-1].n}", "SCOOT", f"Sheet {k + 1} of 2", slim=True)}'
            f'<div class="name">Name<span></span>Date<span class="d"></span></div>'
            f'<div class="rgrid">{boxes}</div>{extra}'
            f'{foot(COPY, f"Page {P_REC0 + k}")}</section>')


def key_entry(c):
    if c.type == "word":
        ans = f'The word is <b>{escape(c.answer)}</b>'
    elif c.type in ("three", "four"):
        ans = f'Letters: <b>{escape(c.answer)}</b>'
    else:
        ans = f'Answer: <b>{escape(c.answer)}</b>'
    st = staff_block(c.pitches, 4.2, max(104.0, (4.1 + 5.0 * len(c.pitches) + 0.6) * 4.2), cls="ex", below=3.4)
    return (f'<div class="ke" data-n="{c.n}" data-type="{c.type}">'
            f'<div class="kt"><span>{c.n} · {TYPE_NAME[c.type]} · Level {c.level}</span><span>Card page {card_page_no(c.n)}</span></div>'
            f'{st}<div class="ka" data-ans="{escape(c.answer)}">{ans}</div></div><!--/ke-->')


def key_page(kp, cards, watermark=False):
    cs = cards[kp * KEY_PER:(kp + 1) * KEY_PER]
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    return (f'<section class="page" data-key-page="{kp + 1}">{wm}'
            f'{top("Answer Key", f"Cards {cs[0].n} to {cs[-1].n} · Level {cs[0].level}", "ANSWER KEY", "Letters, words and octave numbers", ak=True, slim=True)}'
            f'<div class="kgrid">{"".join(key_entry(c) for c in cs)}</div>'
            f'{foot(COPY, f"Answer key · Page {P_KEY0 + kp}")}</section>')


# ------------------------------------------------------------------ teacher, scoot, reference, thanks, terms
SCOOT_SEC = {1: 30, 2: 45, 3: 60}
MOVE_SEC = 10


def round_minutes(level):
    return round(PER_LEVEL * (SCOOT_SEC[level] + MOVE_SEC) / 60)


def teacher_page():
    ways = [
        ("Center", "Put one level (16 cards) and the record sheet at a station. Students take a card, name the notes and write the answer in the box with that card number. Keep the key on the back table, or give it to a partner to check."),
        ("Scoot game", f"Set one card on each desk and move students on at each signal. See the scoot game directions on page {P_SCOOT}. One level fits 16 students; use cards 1 to 24 or all 48 for bigger classes."),
        ("Whole-class warm-up", "Project a card, or hold one up. Students write the answer on a mini whiteboard or scrap paper, then show it on your signal. Ask one student how they knew before you reveal the answer."),
        ("Exit ticket", "Hand each student one card at the door. They write the answer on a slip or the back of the card and hand it back as they leave. The key shows at a glance who needs another go."),
        ("Partner check", "Pairs share one record sheet. Partner A names the notes aloud while partner B checks with the reference page, then they swap. They agree on the answer before writing it in the box."),
    ]
    wy = "".join(f'<div class="way"><h3><i>{i + 1}</i>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(ways))
    lv = "".join(f'<div class="lvbox"><b><i>Level {l["n"]}</i> · cards {(l["n"] - 1) * PER_LEVEL + 1} to {l["n"] * PER_LEVEL}</b><span>{escape(l["text"])}. Card pages {P_CARD0 + (l["n"] - 1) * 2} and {P_CARD0 + (l["n"] - 1) * 2 + 1}.</span></div>' for l in LEVELS)
    return (f'<section class="page doc" data-teach="1"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">{TITLE}: bass clef note names · 48 cards · grades 4-8</div></div>'
            f'<h2>Five ways to use the cards</h2><div class="ways">{wy}'
            f'<div class="way" style="background:#f4f4f4"><h3><i>+</i>Bonus</h3><p>Page {P_BLANK} has 8 cards with a blank bass staff. Students write notes, swap with a partner and name them.</p></div></div>'
            f'<h2>Three levels, 16 cards each</h2><div class="lvrow">{lv}</div>'
            f'<div class="cols"><div>'
            f'<h2>The seven tasks</h2><ul>'
            f'<li><b>Name the note:</b> write its letter.</li>'
            f'<li><b>Pick the letter:</b> choose from three letters (a good clip-card task).</li>'
            f'<li><b>Line or space:</b> write which it is, then the letter.</li>'
            f'<li><b>Name 3 notes:</b> write the three letters from left to right.</li>'
            f'<li><b>Name 4 notes:</b> write the four letters from left to right.</li>'
            f'<li><b>Spell the word:</b> the letters of the notes spell a word.</li>'
            f'<li><b>Letter and octave number:</b> write B2, C3 and so on. Middle C is C4.</li></ul>'
            f'</div><div>'
            f'<h2>About the notation</h2><p>Every card shows a bass clef (F clef) with quarter notes. Stems follow the usual rule: notes below the middle line have stems up; '
            f'notes on or above it have stems down. The notes range from E2 to C4 (middle C), the low range read by cello, bassoon, trombone, euphonium, tuba and bass.</p>'
            f'<h2>Standards</h2><p>Practices reading notes in standard notation. Supports the National Core Arts Standards for Music (MU:Pr4.2, MU:Re7.1), grades 4-8. '
            f'No songs, lyrics or copyrighted characters are used.</p></div></div><div style="flex:1"></div>'
            f'{foot(COPY, f"Page {P_TEACH} · Answer key on pages {P_KEY0} to {P_KEY0 + N_KEYPAGES - 1}")}</section>')


def ring_svg(n=8):
    """A top view of desks 1 to n in a ring, with an arrow showing the way students move (scoot directions page)."""
    R, cx, cy, bw = 78.0, 100.0, 100.0, 30.0
    out = [f'<svg class="ring" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="190pt" height="190pt" style="display:block">']
    for i in range(n):
        a = -math.pi / 2 + 2 * math.pi * i / n
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        out.append(f'<rect x="{x - bw / 2:.1f}" y="{y - 11:.1f}" width="{bw}" height="22" rx="4" fill="#fff" stroke="#000" stroke-width="1.4"/>')
        out.append(f'<text x="{x:.1f}" y="{y + 6:.1f}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="16">{i + 1}</text>')
    r2 = 28
    ex, ey = cx + r2 * math.cos(math.radians(-60)), cy + r2 * math.sin(math.radians(-60))
    out.append(f'<path d="M {cx - r2} {cy} A {r2} {r2} 0 1 1 {ex:.1f} {ey:.1f}" fill="none" stroke="{ACCENT}" stroke-width="3.2"/>')
    out.append(f'<polygon points="{ex + 3:.1f},{ey - 9:.1f} {ex + 8:.1f},{ey + 5:.1f} {ex - 8:.1f},{ey + 2:.1f}" fill="{ACCENT}"/>')
    out.append(f'<text x="{cx}" y="{cy + 5}" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="12" letter-spacing="1" fill="#000">MOVE</text>')
    out.append("</svg>")
    return "".join(out)


def scoot_page():
    rows = "".join(f'<tr><td>Level {lv}</td><td>{SCOOT_SEC[lv]} seconds</td><td>about {round_minutes(lv)} minutes</td></tr>' for lv in (1, 2, 3))
    return (f'<section class="page doc" data-scoot="1"><div class="rule"><h1>Scoot Game Directions</h1>'
            f'<div class="l" style="font-size:13pt">Move around the room, name the notes on one card at a time, fill in the record sheet</div></div>'
            f'<div class="cols"><div>'
            f'<h2>Set up (5 minutes)</h2><ol class="steps">'
            f'<li><b>Pick the cards.</b> One level (16 cards) for 16 students, cards 1 to 24 for 24, or all 48 for a big group. Cut on the dashed lines.</li>'
            f'<li><b>Place them.</b> Put one card on each desk, number up, in number order around the room. Leave the extra desk (if any) as a <b>rest stop</b>: a free turn.</li>'
            f'<li><b>Hand out the record sheets.</b> Page {P_REC0} is cards 1 to 24, page {P_REC0 + 1} is cards 25 to 48. A pencil and the sheet are all students carry. Students may keep the reference page (page {P_REF}) in their folders.</li></ol>'
            f'<h2>Play</h2><ol class="steps">'
            f'<li>Each student starts at a different card. Read it, name the notes and write the answer in the box with that number.</li>'
            f'<li>When the time is up, give the signal (a chime, a clap pattern or a timer): students move to the next card in number order.</li>'
            f'<li>Keep going until everyone has visited every card, or stop after 10 to 16 cards. Check with the key on pages {P_KEY0} to {P_KEY0 + N_KEYPAGES - 1}.</li></ol>'
            f'</div><div>'
            f'<h2>Timing guide</h2><table><tr><th>Cards</th><th>Time per card</th><th>Round of 16</th></tr>{rows}</table>'
            f'<p class="smallnote">Each round includes about {MOVE_SEC} seconds a card for moving.</p>'
            f'<h2>Keep it calm</h2><ul>'
            f'<li>Students write quietly and work alone. Whispering is fine.</li>'
            f'<li>Everyone moves the same way, in number order, so nobody is skipped.</li>'
            f'<li>If a card is hard, write what you can and move on. Come back at the end.</li>'
            f'<li>Give the signal only when most pencils are down.</li></ul>'
            f'<h2>Check and talk</h2><ul>'
            f'<li>Read the answers aloud from the key, card by card, or let partners swap sheets.</li>'
            f'<li>Choose one card the class found hard and work it out together on the board.</li></ul>'
            f'</div></div>'
            f'<h2>Picture the room</h2><div class="cols" style="align-items:center"><div style="flex:0 0 200pt">{ring_svg()}</div><div>'
            f'<p>Desks (or tables) stand in a ring or in rows, one card on each. Everyone moves one desk in the same direction when you give the signal. '
            f'With 16 students and one level, every student sees every card once.</p>'
            f'<h2 style="margin-top:6pt">Ways to change it</h2><ul>'
            f'<li><b>Partner scoot:</b> pairs move together, one names and one writes, then they swap.</li>'
            f'<li><b>Level up:</b> do Level 1 on day one, Level 2 on day two, Level 3 on day three.</li>'
            f'<li><b>Teacher stop:</b> use one desk as a check-in where you ask each student to name a card aloud.</li></ul>'
            f'</div></div><div style="flex:1"></div>{foot(COPY, f"Page {P_SCOOT}")}</section>')


def ref_staff(pitches, s, length, labels=None, head="whole"):
    return staff_block(pitches, s, length, labels=labels, head=head, cls="ex ref", start=4.6)


def reference_page():
    big = ref_staff(ALL13, 8.6, 520, labels=ALL13)
    lines = ref_staff(LINE_NOTES, 7.0, 236, labels=[p[0] for p in LINE_NOTES])
    spaces = ref_staff(SPACE_NOTES, 7.0, 236, labels=[p[0] for p in SPACE_NOTES])
    outside = ref_staff(OUTSIDE, 7.0, 236, labels=OUTSIDE)
    return (f'<section class="page doc" data-ref="1"><div class="rule"><h1>Student Reference</h1>'
            f'<div class="l" style="font-size:13pt">The bass staff, E2 to middle C · keep this beside you</div></div>'
            f'<p style="margin:2pt 0 5pt">Every note sits <b>on a line</b> (the line runs through it) or <b>in a space</b> (between two lines). '
            f'The letter comes from where it sits. The number after the letter tells which octave.</p>'
            f'<div class="refbox"><div class="sec">The bass staff, low E to middle C</div><div style="display:flex;justify-content:center">{big}</div></div>'
            f'<div class="cols" style="margin-top:9pt;gap:14pt"><div class="refbox"><div class="sec">Line notes</div>'
            f'<div style="display:flex;justify-content:center">{lines}</div>'
            f'<p>Bottom to top: <b>G B D F A</b><br>“<b>G</b>ood <b>B</b>oys <b>D</b>o <b>F</b>ine <b>A</b>lways”</p></div>'
            f'<div class="refbox"><div class="sec">Space notes</div>'
            f'<div style="display:flex;justify-content:center">{spaces}</div>'
            f'<p>Bottom to top: <b>A C E G</b><br>“<b>A</b>ll <b>C</b>ows <b>E</b>at <b>G</b>rass”</p></div></div>'
            f'<div class="cols" style="margin-top:9pt;gap:14pt"><div class="refbox"><div class="sec">Just outside the staff</div>'
            f'<div style="display:flex;justify-content:center">{outside}</div>'
            f'<p><b>E2</b> sits on a ledger line below the staff and <b>F2</b> hangs just under the bottom line. <b>B3</b> floats just above the top line and <b>C4</b>, middle C, sits on a ledger line.</p></div>'
            f'<div class="refbox"><div class="sec">Tips</div><ul style="margin:0;padding-left:14pt;font-size:10.2pt;line-height:1.3">'
            f'<li>The bass clef (F clef) has two dots around the <b>F line</b>, the second line from the top.</li>'
            f'<li>The music alphabet only uses A B C D E F G, then starts again at A.</li>'
            f'<li>The octave number goes up at each C: B2 is next to C3.</li>'
            f'<li>Count up or down from a note you know. Line to next space is the next letter.</li>'
            f'<li>Use any saying your students already know.</li></ul></div></div>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_REF}")}</section>')


def thanks_page():
    return (f'<section class="page doc"><div class="rule"><h1>Thank You!</h1>'
            f'<div class="l" style="font-size:13pt">Please rate this resource</div></div>'
            f'<p style="font-size:13pt;line-height:1.45;margin-top:12pt">Thank you for choosing {TITLE}. I hope the 48 cards give your students plenty of confident bass clef reading.</p>'
            f'<h2>Please leave a rating</h2><ul style="font-size:13pt">'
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
            f'<li>Task cards, layouts and answer keys: original work, {BRAND} by {STORE}.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TERMS}")}</section>')


def full_pages(cards):
    pages = [cover_page(), teacher_page(), scoot_page(), reference_page()]
    pages += [card_page(k, cards) for k in range(N_CARDPAGES)]
    pages += [blank_page()]
    pages += [record_page(k, cards) for k in range(N_REC)]
    pages += [key_page(kp, cards) for kp in range(N_KEYPAGES)]
    pages += [thanks_page(), terms_page()]
    return pages


PREVIEW_PICKS = [("card", 0), ("card", 2), ("card", 4), ("key", 0)]


def preview_pages(cards):
    return [card_page(i, cards, True) if k == "card" else key_page(i, cards, True) for k, i in PREVIEW_PICKS]
COVER_CSS = """
.cvr { width: 1000px; position: relative; display: flex; flex-direction: column; align-items: center; background: #fff; overflow: hidden; }
.cvr .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 32px; }
.cvr .panel { width: 100%; background: ACCENT; border-top: 3px solid #000; border-bottom: 3px solid #000; position: relative; display: flex; align-items: center; justify-content: center; margin-top: 22px; }
.cvr .inner { width: 928px; display: flex; gap: 26px; align-items: center; }
.cvr .cgr { width: 666px; padding-bottom: 6px; display: grid; grid-template-columns: 306px 306px; gap: 16px; justify-content: space-between; align-content: center; }
.cvr .col { display: flex; flex-direction: column; gap: 20px; width: 236px; }
.cvr .pill { background: #000; color: #fff; border-radius: 14px; text-align: center; padding: 14px 10px 16px; }
.cvr .pill .p1 { font-family: 'Oswald'; font-weight: 700; font-size: 52px; line-height: 1; letter-spacing: .03em; }
.cvr .pill .p2 { font-family: 'Oswald'; font-weight: 500; font-size: 20px; letter-spacing: .1em; text-transform: uppercase; margin-top: 6px; line-height: 1.15; }
.cvr .rib { position: absolute; bottom: -26px; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 34px; letter-spacing: .03em; padding: 7px 18px 9px; z-index: 3; white-space: nowrap; }
.cvr .ttl { text-align: center; width: 100%; }
.cvr .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; white-space: nowrap; }
.cvr .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.cvr .band { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; position: absolute; left: 0; bottom: 0; }
.cvr .band em { font-style: normal; color: ACCENT; }
.tcw { width: 364px; height: 224px; background: #fff; border: 3px solid #000; border-radius: 12px; overflow: hidden; box-shadow: 0 3px 0 rgba(0,0,0,.35); zoom: .84; }
.tcw .tc { height: 100%; border: 0; }
""".replace("ACCENT", ACCENT)


SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 32px; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; white-space: nowrap; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; }
.sq .band em { font-style: normal; color: ACCENT; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; overflow: hidden; }
.shot img { display: block; width: 100%; }
.swm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 5; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 18px; line-height: 1.1; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 18px; margin-top: 3px; }
.rib2 { background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .03em; padding: 7px 18px 9px; white-space: nowrap; }
.callout { border: 3px solid #000; border-radius: 14px; background: #fff; padding: 12px 16px 14px; }
.callout .ch { display: flex; align-items: center; gap: 10px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 26px; line-height: 1.05; }
.callout .ch i { font-style: normal; background: ACCENT; color: #fff; border-radius: 50%; min-width: 40px; height: 40px; line-height: 41px; text-align: center; font-size: 21px; flex: none; padding: 0 4px; }
.callout .cd { font-family: 'Oswald'; font-weight: 300; font-size: 21px; margin-top: 5px; line-height: 1.15; }
.step { display: flex; align-items: center; gap: 22px; width: 900px; }
.step .num { flex: none; width: 66px; height: 66px; border-radius: 50%; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 40px; line-height: 68px; text-align: center; }
.step .txt { flex: none; width: 240px; }
.step .txt b { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 28px; line-height: 1.05; }
.step .txt span { display: block; font-family: 'Oswald'; font-weight: 300; font-size: 21px; line-height: 1.15; margin-top: 5px; }
.step .art { flex: 1; border: 2px solid #000; border-radius: 8px; background: #fff; padding: 14px 16px; box-shadow: 6px 6px 0 #000; display: flex; justify-content: center; align-items: center; gap: 14px; }
.step .art .tcw { zoom: .92; box-shadow: none; }
.step .art .ke { width: 250pt; border: 0; }
.rbx { display: flex; gap: 12px; }
.rbx .rb { width: 232px; height: 74px; font-size: 14pt; }
.rbx .rb .ans { position: absolute; left: 44px; top: 30px; font-family: 'Source Sans 3'; font-style: italic; font-weight: 600; font-size: 21px; }
.rbx .rb .rn { width: 30px; height: 30px; font-size: 18px; line-height: 31px; left: 7px; top: 6px; }
.rbx .rb .rl { font-size: 12px; right: 8px; top: 8px; }
.lvh { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 26px; line-height: 1.05; text-align: center; }
.lvh i { font-style: normal; color: ACCENT; }
.lvd { font-family: 'Oswald'; font-weight: 300; font-size: 19px; line-height: 1.15; text-align: center; margin-top: 4px; min-height: 44px; }
.cgrp { position: relative; display: flex; flex-direction: column; gap: 26px; margin-top: 20px; align-items: center; }
.cgrp .shot { width: 288px; box-shadow: 6px 6px 0 #000; }
.cgrp .shot .tcw { zoom: .78; border: 0; border-radius: 0; box-shadow: none; }
""".replace("ACCENT", ACCENT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}{CSS}{COVER_CSS}'
            f'html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{body}</body></html>')



def tcw(c, style=""):
    return f'<div class="tcw" style="{style}">{card_html(c)}</div>'


def _first(cards, pred):
    return next(c for c in cards if pred(c))


def cover_picks(cards):
    return [_first(cards, lambda c: c.level == 1 and c.type == "name").n,
            _first(cards, lambda c: c.level == 2 and c.type == "three").n,
            _first(cards, lambda c: c.level == 1 and c.type == "pick").n,
            _first(cards, lambda c: c.level == 3 and c.type == "word").n,
            _first(cards, lambda c: c.level == 2 and c.type == "name").n,
            _first(cards, lambda c: c.level == 3 and c.type == "octave").n]


def cover_inner(h, cards):
    tall = h > 1000
    ph = 730 if tall else 470
    ncard = 6 if tall else 4
    rots = [-1.4, 1.1, 0.9, -1.2, -0.8, 1.2]
    picks = cover_picks(cards)
    cs = "".join(tcw(cards[n - 1], f"transform:rotate({rots[i]}deg)") for i, n in enumerate(picks[:ncard]))
    return (f'<div class="cvr" style="height:{h}px"><div class="store">{BRAND}</div>'
            f'<div class="panel" style="height:{ph}px"><div class="inner">'
            f'<div class="cgr">{cs}</div>'
            f'<div class="col"><div class="pill" style="transform:rotate(-.8deg)"><div class="p1">3 LEVELS</div><div class="p2">16 cards each, easy to harder</div></div>'
            f'<div class="pill" style="transform:rotate(.8deg)"><div class="p1">SCOOT</div><div class="p2">Game directions and record sheet</div></div></div>'
            f'</div>'
            f'<div class="rib" style="left:34px;transform:rotate(-2deg)">48 task cards</div>'
            f'<div class="rib" style="right:34px;transform:rotate(1.5deg)">Answer key included</div></div>'
            f'<div class="ttl" style="margin-top:{76 if not tall else 100}px">'
            f'<div class="hd" style="font-size:132px">Bass Clef</div>'
            f'<div class="hd" style="font-size:62px;margin-top:10px">Note Name Task Cards</div>'
            f'<div class="sub" style="font-size:30px;margin-top:12px">Centers and scoot game · Grades 4–8</div></div>'
            f'<div class="band">48 cards <em>·</em> 3 levels <em>·</em> record sheet <em>·</em> answer key</div></div>')


def cover_page(cards=None):
    return f'<section class="page" style="padding:0"><div style="zoom:.816;width:1000px">{cover_inner(1294, cards or CARDS)}</div></section>'


def cover_square(cards):
    return sq_doc(cover_inner(1000, cards))


def preview_square_1(img):
    calls = [("48", "Task cards", "3 levels of 16, 8 cards on a page, cut apart"),
             ("7", "Kinds of task", "Name it, pick it, line or space, 3 notes, 4 notes, word, octave"),
             ("+", "Scoot game and centers", "Record sheet (48 boxes) and scoot game directions"),
             ("✓", "Answer key", "3 pages, every card, read back from the drawn staff")]
    cs = "".join(f'<div class="callout"><div class="ch"><i>{a}</i>{b}</div><div class="cd">{c}</div></div>' for a, b, c in calls)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:20px">Name that note</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">A Level 1 card page, as printed</div>'
        f'<div style="display:flex;gap:40px;margin-top:28px;width:920px;align-items:flex-start">'
        f'<div class="shot" style="width:500px;flex:none"><img src="{img}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div style="flex:1;display:flex;flex-direction:column;gap:16px;padding-top:6px"><div class="rib2" style="font-size:30px;align-self:flex-start;transform:rotate(-1.5deg)">48 cards + answer key</div>{cs}</div></div>'
        f'<div class="band">48 cards <em>·</em> grades 4–8 <em>·</em> no prep</div></div>')


def preview_square_2(cards):
    c1 = _first(cards, lambda c: c.level == 2 and c.type == "three")
    c2 = _first(cards, lambda c: c.level == 3 and c.type == "word")
    ke = key_entry(c2)
    rbs = (f'<div class="rbx"><div class="rb"><span class="rn">{c2.n}</span><span class="rl">{TYPE_BOX[c2.type]}</span><span class="ans">{escape(c2.answer)}</span></div></div>')
    steps = [("1", "Pick a card", "Cut apart and set out. One card per desk or station.", tcw(c2)),
             ("2", "Name the notes, write", "Write the answer in the box with the card number.", rbs),
             ("3", "Check with the key", "Letters, words and octave numbers.", ke)]
    rows = "".join(f'<div class="step"><div class="num">{a}</div><div class="txt"><b>{b}</b><span>{c}</span></div><div class="art">{svg}</div></div>' for a, b, c, svg in steps)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:20px">How it works</div>'
        f'<div style="display:flex;flex-direction:column;gap:84px;margin-top:70px;align-items:center">{rows}</div>'
        f'<div class="band">No prep <em>·</em> print and go <em>·</em> answer key included</div></div>')


def preview_square_3(cards):
    cols = []
    for lv in LEVELS:
        base = (lv["n"] - 1) * PER_LEVEL
        pick = [cards[base + p] for p in (0, 3, 10)]
        shots = "".join(f'<div class="shot"><div class="tcw">{card_html(c)}</div></div>' for c in pick)
        cols.append(f'<div style="width:290px"><div class="lvh"><i>Level {lv["n"]}</i> · cards {base + 1} to {base + PER_LEVEL}</div>'
                    f'<div class="lvd">{escape(lv["text"])}</div><div class="cgrp">{shots}<div class="swm" style="font-size:56px">PREVIEW</div></div></div>')
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:62px;margin-top:20px">Three levels, 48 cards</div>'
        f'<div style="display:flex;gap:23px;margin-top:26px;justify-content:center">{"".join(cols)}</div>'
        f'<div class="band">3 levels <em>·</em> 7 kinds of task <em>·</em> {TOTAL_PAGES} pages <em>·</em> key</div></div>')


# ------------------------------------------------------------------ listing files
def tpt_json():
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS, "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


INCLUDED = [("Cover page", 1),
            ("Teacher page: five ways to use the cards, the three levels, the seven tasks, about the notation", 1),
            ("Scoot game directions: set-up, timing guide and tips for a quiet round", 1),
            ("Student reference page: the bass staff E2 to C4, line and space notes, ledger-line notes, tips", 1),
            ("48 task cards, 8 to a page, three levels of 16 (cut on the dashed lines)", N_CARDPAGES),
            ("Bonus page of 8 cards with a blank bass staff: write notes, swap with a partner", 1),
            ("Student record sheet with 48 numbered boxes, name and date", N_REC),
            ("Answer key for all 48 cards", N_KEYPAGES),
            ("Thank-you and please-rate page", 1), ("Terms of use", 1)]
assert sum(n for _, n in INCLUDED) == TOTAL_PAGES


def description():
    inc = "\n".join(f"• {t} ({n} page{'s' if n != 1 else ''})" for t, n in INCLUDED)
    return f"""Need a bass clef center that students can run on their own, with an answer key so you are not checking every card yourself? These 48 printable bass clef note name task cards give grade 4-8 students a clear job on every card, a scoot game, a record sheet to fill in and a full answer key.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
{inc}

THREE LEVELS OF 16 CARDS
• Level 1 (cards 1-16): notes on the staff, G2 to A3. Name the note, pick the letter, or say line or space and name it
• Level 2 (cards 17-32): adds notes just below and above the staff (E2, F2, B3 and C4 on ledger lines). Single notes and three-note cards
• Level 3 (cards 33-48): spell a word from the notes, name four notes, or write the letter and octave number (B2, C3)
Every note is a quarter note on a bass staff with the usual stems (up below the middle line, down on or above it).

SEVEN KINDS OF TASK
• Name the note
• Pick the letter from three choices
• Line or space, then the letter
• Name 3 notes in order
• Name 4 notes in order
• Spell the word the notes make
• Write the letter and octave number (middle C is C4)

HOW IT WORKS
Print, cut apart on the dashed lines and put the cards at a center, around the room for a scoot game, or on the projector for a whole-class warm-up. Students write each answer in the record-sheet box with the card number, then check with the key. The teacher page gives five ways to use the cards: center, scoot game, whole-class warm-up, exit ticket and partner check. The scoot game directions page gives the set-up, a timing guide for each level and tips for a quiet round.

• Grades 4-8: general music, orchestra, band and choir
• For cello, bass, bassoon, trombone, euphonium and tuba beginners, and anyone learning the bass clef
• Evergreen: works any time of the year
• Prints well in black and white
• No songs, lyrics or copyrighted characters

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.
"""


def upload_md():
    return f"""# UPLOAD: Bass Clef Note Name Task Cards (TpT 128)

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

The product is written for grades 4-8. TpT allows four grade levels, so `tpt.json` lists 5th, 6th, 7th and 8th (`5th-grade`, `6th-grade`, `7th-grade`, `8th-grade`); change one if you prefer 4th.

## 4. Subjects and tags

- Subjects: {", ".join(SUBJECTS)}
- Tags: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Resource type

- Task Cards
- Printables
- Activities

(`tools/tpt.js` does not set resource type; pick these by hand if TpT asks.)

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Pr4.2 (reading and identifying elements of notation), MU:Re7.1, grades 4-8. Leave blank if unsure.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. The {TOTAL_PAGES}-page single sits in the small-item band ($3.50-4.50 for 8-15 pages, $4.50-6.50 for 20+); the queue price is $4.50.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): card page 1 (level 1), card page 3 (level 2), card page 5 (level 3) and answer-key page 1.

## 9. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Run `node tools/tpt.js publish tpt/128-bass-clef-note-name-task-cards --dry-run` first to confirm the tags and the "Other Digital Goods - No Physical Media" tax code.
- [ ] No "Part of the ... Bundle" line: no bundle exists. Add a bundle line only when one does.
"""


def qa_md(cards):
    counts = {}
    for c in cards:
        counts[(c.level, c.type)] = counts.get((c.level, c.type), 0) + 1
    tab = "\n".join(f"| Level {l} | " + ", ".join(f"{TYPE_NAME[t]} {counts[(l, t)]}" for t in TYPE_NAME if (l, t) in counts) + " |" for l in (1, 2, 3))
    rows = "\n".join(f"| {c.n} | {c.level} | {TYPE_NAME[c.type]} | {' '.join(c.pitches)} | {c.answer} |" for c in cards)
    return f"""# QA: 128 Bass Clef Note Name Task Cards (facts and sources)

Facts note written by `gen.py` on every build: what the product contains and where each convention comes from. All cards are original (generated in code).

## Facts about the content
- {TOTAL_PAGES} PDF pages: cover, teacher page, scoot game directions, student reference, 6 card pages (8 cards each), bonus blank-staff card page, 2 record-sheet pages (48 boxes), 3 answer-key pages (16 cards each), thank-you page, terms page.
- 48 cards in three levels of 16. Level 1: G2 to A3 on the staff. Level 2 adds E2, F2, B3 and C4. Level 3: words, four-note cards, letter plus octave.
- Notes are quarter notes on a bass staff (F clef on the F line, line 4). Stems up below the middle line, down on or above it. Ledger lines drawn for E2 and C4.
- Pitch names use scientific pitch notation (middle C = C4); bottom line of the bass staff = G2, top line = A3.
- Mnemonics on the reference page: lines G B D F A, spaces A C E G (common sayings, no pictures).
- Scoot timing: 30, 45 and 60 seconds a card plus about 10 seconds to move, 16 cards: about 11, 15 and 19 minutes.
- Everything is drawn in code (Bravura glyphs, SVG lines); no pictures of real-world objects, no songs or lyrics. No library art used: the cover shows real cards from the set (needs art: none).

## Conventions used (standard notation and teaching references)
- Source: Bass clef, stem direction, ledger lines and scientific pitch notation (C4 = middle C): Elaine Gould, Behind Bars (Faber Music, 2011), clefs, pitch and stem chapters; The Oxford Dictionary of Music, entries "Clef", "Ledger line", "Pitch names".
- Source: The letter-name mnemonics for the bass staff (Good Boys Do Fine Always; All Cows Eat Grass) are standard classroom sayings.
- These references were not opened on this machine; the conventions are standard and were written from general knowledge.

## Cards (the data the pages and key are built from)
Cards per level and task type:

| Level | Tasks |
|---|---|
{tab}

| Card | Level | Task | Notes (bottom line = G2) | Answer |
|---|---|---|---|---|
{rows}

## Checks run by `gen.py --check`
- Every drawn staff (cards, key lines, reference and cover staffs) is parsed back from the SVG: staff lines, F clef on the F line, notehead heights, ledger lines and stems; pitches come from geometry only, and the answers (letters, line or space, words, octave numbers) are recomputed from them and matched to the key and to the PDF text.
- Level rules: pitch ranges per level, every pitch used, pick-card choices hold the answer once and spread over three spots, words use only A to G.
- Layout: page overflow, footers, images 2000x2000 with clear edges, fonts embedded.
"""


# ------------------------------------------------------------------ build
def build():
    os.makedirs(BUILD, exist_ok=True)
    problems = verify_data(CARDS)
    if problems:
        print("\n".join(problems))
        sys.exit("data check failed; not rendering")
    full = write("resource.html", html_doc(full_pages(CARDS), TITLE))
    prev = write("preview.html", html_doc(preview_pages(CARDS), "Preview"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}])
    pdf_png(PDF, P_CARD0, "s_cards", 120)
    sq = [write("cover.html", cover_square(CARDS)), write("p1.html", preview_square_1("s_cards.png")),
          write("p2.html", preview_square_2(CARDS)), write("p3.html", preview_square_3(CARDS))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(), f, indent=2, ensure_ascii=False)
        f.write("\n")
    with open(QA_MD, "w") as f:
        f.write(qa_md(CARDS))
    print(f"built {PDF} ({TOTAL_PAGES} pages), {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json, QA.md")


# ------------------------------------------------------------------ checks
def svg_blocks(html, cls):
    return re.findall(rf'<svg class="{cls}[^"]*".*?</svg>', html, re.S)


def split_blocks(html, start, end):
    return [b for b in re.findall(rf'{re.escape(start)}.*?{re.escape(end)}', html, re.S)]


def verify_data(cards):
    errs = []
    if len(cards) != NCARDS:
        errs.append(f"{len(cards)} cards, expected {NCARDS}")
    for lv in (1, 2, 3):
        cs = [c for c in cards if c.level == lv]
        if len(cs) != PER_LEVEL:
            errs.append(f"level {lv} has {len(cs)} cards")
    # ranges per level and coverage
    l1 = [p for c in cards if c.level == 1 for p in c.pitches]
    if any(p not in STAFF9 for p in l1) or set(l1) != set(STAFF9):
        errs.append("level 1 must use exactly the nine staff pitches G2 to A3")
    l2 = {p for c in cards if c.level == 2 for p in c.pitches}
    if l2 != set(ALL13):
        errs.append(f"level 2 does not use every pitch E2 to C4: missing {sorted(set(ALL13) - l2)}")
    for c in cards:
        if any(p not in ALL13 for p in c.pitches):
            errs.append(f"card {c.n}: pitch outside E2-C4")
        if c.level == 2 and c.type in ("name", "pick") and c.pitches[0] not in OUTSIDE:
            errs.append(f"card {c.n}: level 2 single notes should be ledger/outside notes")
        if c.type in ("three", "four", "word") and len(set(c.pitches[i] for i in range(len(c.pitches)) if True)) < min(3, len(c.pitches)) and c.type != "word":
            errs.append(f"card {c.n}: repeated notes")
    l3 = [p for c in cards if c.level == 3 for p in c.pitches]
    if not any(p in ("E2", "F2") for p in l3) or not any(p in ("B3", "C4") for p in l3):
        errs.append("level 3 lacks ledger notes below or above")
    words = [c for c in cards if c.type == "word"]
    if [w.answer for w in words] != WORDS:
        errs.append("word cards do not spell the word list")
    for w in words:
        if set(w.answer) - set("ABCDEFG"):
            errs.append(f"word {w.answer} uses a letter outside A-G")
        for a, b in zip(w.pitches, w.pitches[1:]):
            if a == b:
                errs.append(f"word {w.answer} repeats a pitch next to itself")
    picks = [c for c in cards if c.type == "pick"]
    spots = [0, 0, 0]
    for c in picks:
        if len(set(c.choices)) != 3 or c.choices.count(c.pitches[0][0]) != 1:
            errs.append(f"card {c.n}: choices {c.choices} must hold the answer once")
        else:
            spots[c.choices.index(c.pitches[0][0])] += 1
    if min(spots) < 2:
        errs.append(f"pick answers lopsided: {spots}")
    # line/space facts from steps
    for p in STAFF9:
        if (step_of(p) % 2 == 0) != (p in LINE_NOTES) or (step_of(p) % 2 == 1) != (p in SPACE_NOTES):
            errs.append(f"{p}: line/space wrong")
    if "".join(p[0] for p in LINE_NOTES) != "GBDFA" or "".join(p[0] for p in SPACE_NOTES) != "ACEG":
        errs.append("mnemonic letters do not match the notes")
    # every drawn staff reads back
    for c in cards:
        got, e = read_staff(card_staff(c))
        errs += [f"card {c.n}: {x}" for x in e]
        if got != c.pitches:
            errs.append(f"card {c.n}: drawn {got}, data {c.pitches}")
        elif expected_answer(c, got) != c.answer:
            errs.append(f"card {c.n}: answer {c.answer} but drawing says {expected_answer(c, got)}")
        ks = key_entry(c)
        got2, e2 = read_staff(svg_blocks(ks, "ex")[0])
        errs += [f"key {c.n}: {x}" for x in e2]
        if got2 != c.pitches:
            errs.append(f"key {c.n}: drawn {got2}, data {c.pitches}")
    for label, svgs, want in (("reference staff", ref_staff(ALL13, 8.6, 520, labels=ALL13), ALL13),
                              ("line notes", ref_staff(LINE_NOTES, 7.0, 236, labels=LINE_NOTES), LINE_NOTES),
                              ("space notes", ref_staff(SPACE_NOTES, 7.0, 236, labels=SPACE_NOTES), SPACE_NOTES),
                              ("outside notes", ref_staff(OUTSIDE, 7.0, 236, labels=OUTSIDE), OUTSIDE)):
        got, e = read_staff(svgs)
        errs += [f"{label}: {x}" for x in e]
        if got != want:
            errs.append(f"{label}: drawn {got}")
    b = blank_staff()
    body = re.findall(r"<line", b)
    if len(body) != 5 or HEAD_RE.search(b):
        errs.append("blank staff should be 5 lines and no notes")
    if "&#xE062;" not in b:
        errs.append("blank staff has no bass clef")
    if any(len(set(p)) < 1 for p in []):
        pass
    # scoot timing arithmetic
    for lv in (1, 2, 3):
        if abs(round_minutes(lv) - PER_LEVEL * (SCOOT_SEC[lv] + MOVE_SEC) / 60) > 0.5:
            errs.append("scoot timing wrong")
    for name, cp in {"fClef": 0xE062, "noteheadBlack": 0xE0A4, "noteheadWhole": 0xE0A2}.items():
        if N.GLYPH[name][0] != cp:
            errs.append(f"{name} codepoint wrong")
    if len(LISTING_TITLE) > 80:
        errs.append("listing title too long")
    return errs


def verify_html(cards):
    """Re-read the cards and key entries from the built HTML (what is actually printed) and match them to the data and each other."""
    errs = []
    html = open(os.path.join(BUILD, "resource.html")).read()
    st = {"cards": 0, "keys": 0, "recs": 0}
    by_n = {c.n: c for c in cards}
    html = html[html.index('data-card-page="1"'):html.index('data-blank="1"')]
    tcs = re.findall(r'<div class="tc" data-n="(\d+)" data-type="(\w+)" data-level="(\d)">(.*?)<!--/tc-->', html, re.S)
    if len(tcs) != NCARDS:
        errs.append(f"resource.html has {len(tcs)} task cards")
    for n, ty, lv, blk in tcs:
        c = by_n[int(n)]
        got, e = read_staff(svg_blocks(blk, "ex")[0])
        errs += [f"printed card {n}: {x}" for x in e]
        if got is None or expected_answer(c, got) != c.answer:
            errs.append(f"printed card {n}: staff reads {got}, key says {c.answer}")
        if ty != c.type or int(lv) != c.level:
            errs.append(f"printed card {n}: type/level mismatch")
        if c.type == "pick":
            m = re.search(r'data-choices="(\w+)"', blk)
            if not m or list(m.group(1)) != c.choices or got[0][0] not in m.group(1):
                errs.append(f"printed card {n}: choices wrong")
        st["cards"] += 1
    html = open(os.path.join(BUILD, "resource.html")).read()
    kes = re.findall(r'<div class="ke" data-n="(\d+)" data-type="(\w+)">(.*?)<!--/ke-->', html, re.S)
    if len(kes) != NCARDS:
        errs.append(f"resource.html has {len(kes)} key entries")
    for n, ty, blk in kes:
        c = by_n[int(n)]
        got, e = read_staff(svg_blocks(blk, "ex")[0])
        errs += [f"printed key {n}: {x}" for x in e]
        m = re.search(r'data-ans="([^"]*)"', blk)
        txt = re.sub(r"<[^>]+>", "", blk.split('class="ka"')[1])
        if got is None or expected_answer(c, got) != c.answer or not m or m.group(1) != c.answer or c.answer not in unescape_html(txt):
            errs.append(f"printed key {n}: key shows {m.group(1) if m else None}, staff reads {got}")
        st["keys"] += 1
    recs = re.findall(r'<div class="rb" data-n="(\d+)" data-type="(\w+)">', html)
    if [int(n) for n, _ in recs] != list(range(1, NCARDS + 1)):
        errs.append("record sheet boxes are not 1 to 48 in order")
    for n, ty in recs:
        if by_n[int(n)].type != ty:
            errs.append(f"record box {n}: type {ty} differs from the card")
        st["recs"] += 1
    # page references printed in the footers
    for c in cards:
        if card_page_no(c.n) != P_CARD0 + (c.n - 1) // PER_PAGE:
            errs.append("card page numbering")
    # blank staffs on the bonus page
    if html.count('class="ex blank"') != PER_PAGE:
        errs.append("bonus page should have 8 blank staffs")
    return errs, st


def unescape_html(t):
    from html import unescape
    return unescape(t)


def key_text_errors():
    """The PDF text of the key pages shows every answer, in card order."""
    from pypdf import PdfReader
    rd = PdfReader(PDF)
    errs = []
    pat = re.compile(r"(?:Answer: ((?:line |space )?[A-G][2-4]?)|Letters: ([A-G](?: [A-G])+)|The word is ([A-G]+))")
    got = []
    for k in range(N_KEYPAGES):
        t = re.sub(r"\s+", " ", rd.pages[P_KEY0 - 1 + k].extract_text() or "")
        got += [next(g for g in m.groups() if g) for m in pat.finditer(t)]
    want = [c.answer for c in CARDS]
    if got != want:
        errs.append(f"PDF key text answers differ from the data: first mismatch at card {next((i + 1 for i, (a, b) in enumerate(zip(got, want)) if a != b), min(len(got), len(want)) + 1)}")
    return errs


CARDS = make_cards()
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


def run_node(js_name, js, args):
    path = os.path.join(BUILD, js_name)
    open(path, "w").write(js)
    out = subprocess.run(["node", path, *args], capture_output=True, text=True, env=node_env())
    if out.returncode:
        raise RuntimeError(f"{js_name} failed: {out.stderr[-300:]}")
    return json.loads(out.stdout.strip().splitlines()[-1])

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
        if best > 0.16 * H and (i + 1) not in BLANK_OK:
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
    white = (a > 235).all(axis=2)
    isacc = (np.abs(a - acc).max(axis=2) < 26)
    black = (a < 60).all(axis=2)
    full_black = black.mean(axis=1) > 0.97
    strip = 24
    for name, sl in (("left", a[:, :strip]), ("right", a[:, W - strip:])):
        bad = 0
        for y in range(H):
            if full_black[y] or ((a[y, :strip] < 60).all() and (a[y, W - strip:] < 60).all()):
                continue
            row = sl[y]
            ok = (row > 235).all(axis=1) | (np.abs(row - acc).max(axis=1) < 26) | ((row < 60).all(axis=1) & False)
            if not ok.all():
                # anti-aliasing at the accent block's top and bottom border rows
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




OVERFLOW_JS = """
const { chromium } = require('playwright'); const url = require('url');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const res = await p.evaluate(() => [...document.querySelectorAll('section.page')].map((s, i) => {
    const r = s.getBoundingClientRect(); let worst = 0, wide = 0, cardbad = 0;
    for (const c of s.querySelectorAll('*')) {
      if (c.closest('.wm')) continue;
      const q = c.getBoundingClientRect(); if (q.width === 0 && q.height === 0) continue;
      worst = Math.max(worst, q.bottom - r.bottom); wide = Math.max(wide, q.right - r.right, r.left - q.left);
    }
    for (const t of (i === 0 ? [] : s.querySelectorAll('.tc, .rb, .ke, .way, .lvbox'))) {
      const tr = t.getBoundingClientRect();
      for (const c of t.querySelectorAll('*')) {
        if (c.closest('svg') && c.tagName.toLowerCase() !== 'svg') continue;
        const q = c.getBoundingClientRect(); if (q.width === 0 && q.height === 0) continue;
        const keline = t.classList.contains('ke');
        if (q.bottom > tr.bottom - 1 || (!keline && (q.right > tr.right - 2 || q.left < tr.left + 2))) { cardbad++; break; }
      }
    }
    return [i + 1, worst, wide, cardbad];
  }));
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
      const named = ['.shot', '.rib', '.rib2', '.callout', '.step', '.pill', '.hd', '.sub', '.store', '.lbl', '.lvh', '.lvd', '.cgr', '.cgrp'];
      for (const sel of named) for (const e of document.querySelectorAll(sel)) {
        let r = rc(e); if (r.width === 0) continue;
        if (['.hd', '.sub', '.store', '.lbl', '.lvh', '.lvd'].includes(sel)) { const rg = document.createRange(); rg.selectNodeContents(e); r = rg.getBoundingClientRect(); }
        if (r.left < M - 0.5 || r.right > 1000 - M + 0.5 || r.top < 18) errs.push(sel + ' too near an image edge: ' + [r.left, r.top, r.right, r.bottom].map(Math.round));
        if (e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).overflow !== 'visible') errs.push(sel + ' text wider than its box');
      }
      const band = document.querySelector('.band'); const bt = band ? rc(band).top : 1000;
      for (const sel of named) for (const e of document.querySelectorAll(sel)) { const r = rc(e); if (r.width && r.bottom > bt - 22) errs.push(sel + ' within 22px of the band: ' + Math.round(r.bottom) + ' vs ' + Math.round(bt)); }
      // everything inside a framed box (card, callout, mini-page) stays inside it, with padding for the frame
      for (const box of document.querySelectorAll('.tcw, .callout, .pill, .art, .shot, .rb')) {
        const br = rc(box);
        for (const c of box.querySelectorAll('*')) { if (c.closest('.swm') || c.classList.contains('swm') || (c.closest('svg') && c.tagName.toLowerCase() !== 'svg')) continue; const r = rc(c); if (!r.width) continue;
          if (r.left < br.left - 2 || r.right > br.right + 2 || r.top < br.top - 2 || r.bottom > br.bottom + 2) { errs.push('content pokes out of its box: ' + c.tagName + ' ' + (c.className.baseVal !== undefined ? c.className.baseVal : c.className)); break; } }
      }
      // text inside cards must stay clear of the card's own frame (no chopped words)
      for (const t of document.querySelectorAll('.tcw')) {
        const tr = rc(t);
        for (const c of t.querySelectorAll('.tt, .words, .op, .tf, svg')) { const r = rc(c); if (r.right > tr.right - 6 || r.left < tr.left + 6 || r.bottom > tr.bottom - 3) { errs.push('card content within 6px of its frame: ' + c.tagName + ' ' + (c.className.baseVal !== undefined ? c.className.baseVal : c.className)); break; } }
      }
      const ribs = [...document.querySelectorAll('.rib')].map(rc); const ttl = document.querySelector('.ttl');
      if (ribs.length && ttl) { const gap = rc(ttl.querySelector('.hd')).top - Math.max(...ribs.map(r => r.bottom)); if (gap < 40) errs.push('banner only ' + Math.round(gap) + 'px above the title text'); }
      const cards = [...document.querySelectorAll('.cvr .tcw, .cvr .pill')].map(rc);
      for (let i = 0; i < cards.length; i++) for (let j = i + 1; j < cards.length; j++) { const a = cards[i], c = cards[j]; if (!(a.right <= c.left + 2 || c.right <= a.left + 2 || a.bottom <= c.top + 2 || c.bottom <= a.top + 2)) errs.push('two cover cards overlap'); }
      const shots = [...document.querySelectorAll('.shot, .step .art')].map(rc);
      for (let i = 0; i < shots.length; i++) for (let j = i + 1; j < shots.length; j++) { const a = shots[i], c = shots[j]; if (!(a.right <= c.left || c.right <= a.left || a.bottom <= c.top || c.bottom <= a.top)) errs.push('two framed mini-pages overlap'); }
      return errs;
    });
  }
  console.log(JSON.stringify(out)); await b.close();
})();
"""


def overflow_check():
    res = run_node("overflow.js", OVERFLOW_JS, [os.path.join(BUILD, "resource.html")])
    errs = []
    for n, worst, wide, bad in res:
        if n > 1 and (worst > 0.5 or wide > 0.5):
            errs.append(f"PDF page {n}: content runs {worst:.1f}px past the bottom / {wide:.1f}px past a side")
        if bad:
            errs.append(f"PDF page {n}: {bad} boxes (cards, record boxes, key lines) have content touching or past their frame")
    return errs, len(res)


def square_check():
    files = [os.path.join(BUILD, f) for f in ("cover.html", "p1.html", "p2.html", "p3.html")]
    res = run_node("sq.js", SQ_JS, files)
    return [f"{os.path.basename(f)}: {e}" for f, es in res.items() for e in es]


def load_json(name):
    return json.load(open(os.path.join(TPT, name)))


def cover_fill_errors():
    """PDF page 1 must fill the whole page: a black band across the bottom edge and the accent panel full width (an earlier build was zoomed to 75%)."""
    import numpy as np
    from PIL import Image
    errs = []
    subprocess.run(["pdftoppm", "-r", "72", "-png", "-f", "1", "-l", "1", "-singlefile", PDF, os.path.join(BUILD, "cvpage")], check=True)
    a = np.array(Image.open(os.path.join(BUILD, "cvpage.png")).convert("RGB")).astype(int)
    H, W, _ = a.shape
    if (H, W) != (792, 612):
        errs.append(f"cover page raster {W}x{H}")
    if not (a[H - 3:] < 40).all():
        errs.append("cover: the black band does not reach the bottom page edge")
    acc = np.array([int(ACCENT[i:i + 2], 16) for i in (1, 3, 5)])
    rows = np.where((np.abs(a - acc).max(axis=2) < 30).mean(axis=1) > 0.30)[0]
    if not len(rows):
        errs.append("cover: no full-width accent panel")
    else:
        mid = a[(rows[0] + rows[-1]) // 2]
        if not ((np.abs(mid[:3] - acc).max(axis=1) < 30).all() and (np.abs(mid[-3:] - acc).max(axis=1) < 30).all()):
            errs.append("cover: the accent panel does not reach the page sides")
    if (a[:6] < 235).any():
        errs.append("cover: ink in the top 6 px of the page")
    return errs


def verify_files():
    errs = []
    from pypdf import PdfReader
    from PIL import Image
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON, QA_MD, os.path.join(TPT, "STYLE.md"), RENDER_JS]:
        if not os.path.exists(p):
            errs.append(f"missing {os.path.relpath(p, TPT)}")
    if errs:
        return errs
    for path, want_pages in ((PDF, TOTAL_PAGES), (PREVIEW_PDF, 4)):
        rd = PdfReader(path)
        if len(rd.pages) != want_pages:
            errs.append(f"{os.path.basename(path)}: {len(rd.pages)} pages, expected {want_pages}")
        for i, pg in enumerate(rd.pages):
            w, h = float(pg.mediabox.width), float(pg.mediabox.height)
            if abs(w - 612) > 1 or abs(h - 792) > 1:
                errs.append(f"{os.path.basename(path)} p{i + 1}: {w:.0f}x{h:.0f}pt, not US Letter")
        fonts = pdf_fonts(path)
        for name, emb in fonts:
            if emb != "yes":
                errs.append(f"{os.path.basename(path)}: font {name} not embedded")
        names = " ".join(n for n, _ in fonts)
        for fam in ("Bravura", "Oswald", "SourceSans3"):
            if fam.lower() not in names.lower().replace(" ", ""):
                errs.append(f"{os.path.basename(path)}: {fam} not found in PDF fonts")
    errs += cover_fill_errors()
    rd = PdfReader(PDF)
    for i, pg in enumerate(rd.pages):
        t = pg.extract_text() or ""
        if len(t.strip()) < 40:
            errs.append(f"PDF page {i + 1} looks blank")
        n = i + 1
        if P_CARD0 <= n < P_BLANK and "LEVEL" not in t.upper():
            errs.append(f"PDF page {n}: level tag missing")
        if P_KEY0 <= n < P_THANKS and "ANSWER KEY" not in t.upper():
            errs.append(f"PDF page {n}: answer key heading missing")
        if "PREVIEW" in t:
            errs.append(f"PDF page {n}: carries a PREVIEW watermark")
    prev_html = open(os.path.join(BUILD, "preview.html")).read()
    full_html = open(os.path.join(BUILD, "resource.html")).read()
    if prev_html.count('class="wm"') != 4:
        errs.append(f"preview.html has {prev_html.count('class=\"wm\"')} watermark elements, expected 4")
    if full_html.count('class="wm"') != 0:
        errs.append("resource.html carries a watermark")
    for i, pg in enumerate(PdfReader(PREVIEW_PDF).pages):
        t = pg.extract_text() or ""
        if t.count("PREVIEW") != 1:
            errs.append(f"preview PDF page {i + 1}: PREVIEW appears {t.count('PREVIEW')} times, expected once")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        if Image.open(p).size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000")
    for h in ("p1.html", "p3.html"):
        if "swm" not in open(os.path.join(BUILD, h)).read():
            errs.append(f"{h}: page shots carry no watermark")
    # listing
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m or m.group(1).strip() != LISTING_TITLE or len(LISTING_TITLE) > 80:
        errs.append("UPLOAD.md: title block missing, differs from LISTING_TITLE or longer than 80")
    d = re.search(r"^## 2\. Description\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not d:
        errs.append("UPLOAD.md: description block not found")
    else:
        desc = d.group(1)
        if f"({TOTAL_PAGES} pages" not in desc:
            errs.append("UPLOAD.md: description page count does not match the PDF")
        tot = sum(int(x) for x in re.findall(r"\((\d+) pages?\)", desc))
        if tot != TOTAL_PAGES:
            errs.append(f"UPLOAD.md: included page counts add to {tot}, PDF has {TOTAL_PAGES}")
        if "Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this." not in desc or \
                "Follow the Hudson Beat store for new music resources every week." not in desc:
            errs.append("UPLOAD.md: standard closing lines missing")
        if "bundle" in desc.lower():
            errs.append("UPLOAD.md: bundle claim present but no bundle exists")
        if not desc.startswith("Need a bass clef center"):
            errs.append("UPLOAD.md: description should open with the teacher's problem")
        for need in ("48 printable", "answer key", "record sheet", "scoot", "exit ticket", "partner check", "stems", "ledger lines", "octave"):
            if need not in desc:
                errs.append(f"UPLOAD.md: description misses '{need}'")
    for need in (f"${PRICE}", f"{TOTAL_PAGES} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    tj = json.load(open(TPT_JSON))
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
    # QA.md is a facts note only
    qa = open(QA_MD).read()
    if re.search(r"verdict|APPROVED|REJECTED", qa, re.I):
        errs.append("QA.md must not carry a verdict")
    if "Source:" not in qa:
        errs.append("QA.md: sources missing")
    for f in ("release", "uploaded"):
        if os.path.exists(os.path.join(HERE, f)):
            errs.append(f"{f} exists: not written by the builder")
    # wording
    alltext = " ".join((pg.extract_text() or "") for pg in PdfReader(PDF).pages) + " " + up + " " + qa
    for pat in (r"\bAI\b", r"artificial", r"digital and", r"help of", r"hand-?checked", r"handmade", r"classroom-?tested"):
        mm = re.search(pat, alltext, 0 if pat == r"\bAI\b" else re.I)
        if mm:
            errs.append(f"forbidden wording {mm.group(0)!r} found")
    low = alltext.lower()
    for word in ("christmas", "hanukkah", "santa", "winter", "snow", "december"):
        if word in low:
            errs.append(f"text mentions '{word}' (must be evergreen)")
    return errs


def spell_errors():
    """Spell-check every word in the PDF text and the listing against the system dictionary, if one is installed."""
    from pypdf import PdfReader
    words_file = next((p for p in ("/usr/share/dict/words", "/usr/share/dict/american-english") if os.path.exists(p)), None)
    if not words_file:
        return []
    known = {w.strip().lower() for w in open(words_file, errors="ignore")}
    allow = {"hudson", "beat", "lotze", "brian", "tpt", "teachers", "pay", "ta", "ti", "tam", "bravura", "oswald", "kodaly", "scoot", "pdf", "q&a", "mu", "pr4", "re7", "ncas",
             "sheet", "recorder", "stems", "eighths", "dotted", "barlines", "bar", "syllables", "passwords", "centers", "wasn"}
    text = " ".join((pg.extract_text() or "") for pg in PdfReader(PDF).pages) + " " + open(UPLOAD).read()
    bad = set()
    for w in re.findall(r"[A-Za-z][a-z]+", text):
        lw = w.lower()
        if lw in known or lw in allow or lw.rstrip("s") in known or lw.rstrip("es") in known or lw.rstrip("ed") in known or lw.rstrip("ing") in known or lw.rstrip("ly") in known:
            continue
        bad.add(lw)
    return [f"possible misspelling: {w}" for w in sorted(bad)[:25]]




def check():
    errs = verify_data(CARDS)
    e2, st = verify_html(CARDS)
    errs += e2
    errs += verify_files()
    errs += key_text_errors()
    oe, npg = overflow_check()
    errs += oe
    errs += square_check()
    errs += footer_errors(PDF)
    errs += raster_errors(PDF, "PDF")
    errs += raster_errors(PREVIEW_PDF, "preview PDF")
    for p, lab in [(COVER_PNG, "cover.png")] + [(q, os.path.basename(q)) for q in PREVIEW_PNGS]:
        errs += edge_errors(p, lab)
    errs += spell_errors()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        sys.exit(1)
    print(f"CHECK OK: {NCARDS} cards; every printed card and key staff re-read from the drawn SVG ({st['cards']} cards, {st['keys']} key lines, {st['recs']} record boxes): "
          f"F clef on the F line, notehead heights to pitches, ledger lines, stem side and direction; every answer (letter, line or space, word, octave number) recomputed from the read-back pitches "
          f"and matched to the key data, the printed key and the PDF text; level ranges and coverage, pick-card choices, words; "
          f"no page overflows ({npg} pages), footers and margins, cover fills the page; PDF {TOTAL_PAGES} Letter pages, preview 4 with one watermark each, fonts embedded; "
          f"images 2000x2000 with clear edges, banners clear of the title; UPLOAD.md page counts add up; QA.md facts only; no AI wording; tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
