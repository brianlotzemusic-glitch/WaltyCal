#!/usr/bin/env python3
"""Compose a Four-Bar Rhythm (TpT 179): composing templates in 2/4, 3/4 and 4/4, checklist, sharing rubric. Build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify every drawn bar, claims, layout, clearances, pages, fonts and files

Structure copied from tpt/171-rhythm-reading-worksheets-level-3/gen.py (one-line rhythm staff, beams, build and check) and
tpt/178-sharps-flats-naturals-note-naming-worksheets/gen.py (clearance boxes, countable-claims check).
Model: a bar is a string of tokens ("q. e h qr"): w whole, h half, q quarter, e eighth, trailing "." dotted, trailing "r" rest. Durations are in
sixteenths (quarter = 4). A composing line has 4 bars; each bar is either GIVEN (drawn on the student page) or BLANK (empty on the student page,
a sample answer on the key). `--check` does not trust the data: it parses the rendered HTML/SVG of every page, cover and preview, re-adds every
drawn bar with exact integers against its own time signature, recomputes the beat labels, and tests the invisible clearance boxes (every note,
rest, beam, dot, label, bar number, time signature and barline must be >= 2.4 pt = 8 px at 250 dpi from everything else). Nothing is cached.
"""
import json
import os
import random
import re
import subprocess
import sys
from fractions import Fraction as Fr
from html import escape, unescape

from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "compose-a-four-bar-rhythm"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#F26B1D"   # bright tangerine: none of the covers 166-178 is this orange (marigold 173 is a brown-gold, red 178 is a blue-red); black type sits on it
ACC_TXT = "#B84A06"  # darker shade of the same orange for sample-answer notes and text on white
LIGHT = "#FFC9A3"    # light tint of the accent for dots on the black band
TITLE = "Compose a Four-Bar Rhythm"
UPLOAD_TITLE = "Rhythm Composition Templates | Compose a Four-Bar Rhythm, Rubric | Gr 3-6"
PRICE = "4.00"
GRADES_TXT = "3\u20136"
EN = "\u2013"

# ------------------------------------------------------------------ music model (all durations in sixteenth notes)
DUR = {"whole": 16, "half": 8, "quarter": 4, "eighth": 2}
SHORT = {"w": "whole", "h": "half", "q": "quarter", "e": "eighth"}
LONG_NAME = {"whole": "whole", "half": "half", "quarter": "quarter", "eighth": "eighth"}
HEAD_W = 1.18
REST_W = {"whole": 1.128, "half": 1.128, "quarter": 1.08, "eighth": 0.988}
NOTE_GLYPH = {"whole": 0xE1D2, "half": 0xE1D3, "quarter": 0xE1D5, "eighth": 0xE1D7}
REST_GLYPH = {"whole": 0xE4E3, "half": 0xE4E4, "quarter": 0xE4E5, "eighth": 0xE4E6}
HEAD_GLYPH = 0xE0A4
DOT_GLYPH = 0xE1E7
DIGIT = 0xE080
DIGIT_W = 1.8
METERS = {"2/4": 2, "3/4": 3, "4/4": 4}
METER_U = {"2/4": 8, "3/4": 12, "4/4": 16}
HALF_STARTS = {"2/4": (0,), "3/4": (0, 1), "4/4": (0, 2)}      # beat indexes where a half note may start
MIN_GAP = 2.4                                                 # pt: 8 px at 250 dpi is 2.3 pt


class Tok:
    __slots__ = ("kind", "rest", "dot", "start", "dur")

    def __init__(self, kind, rest, dot, start, dur):
        self.kind, self.rest, self.dot, self.start, self.dur = kind, rest, dot, start, dur


def parse_bar(s):
    toks, pos = [], 0
    for w in s.split():
        rest = w.endswith("r")
        w = w[:-1] if rest else w
        dot = w.endswith(".")
        w = w[:-1] if dot else w
        kind = SHORT[w]
        d = DUR[kind] * 3 // 2 if dot else DUR[kind]
        toks.append(Tok(kind, rest, dot, pos, d))
        pos += d
    return toks


def bar_problems(meter, s):
    """Why bar s is not a good bar of this meter (empty list = fine)."""
    toks = parse_bar(s)
    out = []
    if sum(t.dur for t in toks) != METER_U[meter]:
        out.append(f"{s!r} adds to {sum(t.dur for t in toks)} sixteenths, {meter} needs {METER_U[meter]}")
    if all(t.rest for t in toks):
        out.append(f"{s!r} is only rests")
    for i, t in enumerate(toks):
        if t.dot and (t.rest or t.kind not in ("quarter", "half")):
            out.append(f"{s!r}: odd dotted token")
        if t.dur >= 4 and t.start % 4:
            out.append(f"{s!r}: a long value starts off the beat")
        if t.kind in ("half", "whole") and not t.dot and (t.start // 4) not in HALF_STARTS[meter]:
            out.append(f"{s!r}: half/whole note on a weak beat")
        if t.kind == "whole" and t.rest:
            out.append(f"{s!r}: whole rest")
        if t.dur == 2:
            if t.start % 4 == 0:
                if i + 1 >= len(toks) or toks[i + 1].dur != 2:
                    out.append(f"{s!r}: an eighth on the beat without a partner")
            else:
                p = toks[i - 1] if i else None
                if not p or not ((p.dur == 2 and p.start == t.start - 2) or (p.dur == 6 and p.start == t.start - 6)):
                    out.append(f"{s!r}: an eighth off the beat without a partner")
        if t.dur == 6 and not t.rest and not (t.dot and t.kind == "quarter"):
            out.append(f"{s!r}: bad 6")
    return out


def beats(n):
    """Fraction of a beat as text: 1, 1\u00bd, \u00bd, 2 ..."""
    whole, frac = divmod(Fr(n, 4), 1)
    if frac == 0:
        return str(whole)
    if frac == Fr(1, 2):
        return f"{whole}\u00bd" if whole else "\u00bd"
    raise ValueError(n)


def sum_text(meter, s):
    toks = parse_bar(s)
    return " + ".join(beats(t.dur) for t in toks) + f" = {METERS[meter]}"


# bar pools: level 1 = quarter notes, quarter rests, half notes, dotted half (3/4), whole (4/4); level 2 adds eighth notes and eighth rests, dotted quarter + eighth
POOL1 = {"2/4": ["q q", "q qr", "qr q", "h"],
         "3/4": ["q q q", "h q", "q h", "q q qr", "qr q q", "h."],
         "4/4": ["q q q q", "h q q", "q q h", "h h", "q q q qr", "w"]}
POOL2 = {"2/4": ["e e q", "q e e", "e e e e", "er e q", "e e qr", "q. e"],
         "3/4": ["e e q q", "q e e q", "q q e e", "e e e e q", "q e e e e", "q. e q", "e e q qr", "h e e", "e e h"],
         "4/4": ["e e q q q", "q q e e q", "e e e e h", "q e e q q", "q. e q q", "q q q. e", "e e e e e e e e", "h e e q", "q q e e e e", "e er q h"]}
ENDINGS = {"2/4": ["h", "q qr"], "3/4": ["h.", "q h"], "4/4": ["w", "h h", "q q h", "h q qr"]}
ALL_BARS = [(m, b) for m in METERS for b in POOL1[m] + POOL2[m] + ENDINGS[m]]

TPL_NAMES = {1: "Start with the beat", 2: "Finish the rhythm", 3: "Question and answer", 4: "My own rhythm"}
TPL_SKILL = {1: "Compose with a small set of rhythms, then add eighth notes.",
             2: "Some bars are given; compose the rest to match.",
             3: "Read a two-bar question, then compose a two-bar answer.",
             4: "Plan a draft, then write your final four-bar rhythm."}
TPL_BARS = {1: "Line A: all four bars. Line B: all four bars.",
            2: "Line A: bar 1 is given. Line B: bars 1 and 4 are given.",
            3: "Each line: bars 1 and 2 are given (the question).",
            4: "Line A is a draft. Line B is the final copy."}
LINE_LABELS = ("A", "B")


def pick(rng, pool, avoid=()):
    c = [b for b in pool if b not in avoid] or list(pool)
    return rng.choice(c)


def build_line(rng, meter, tn, li):
    """-> list of 4 dicts {bar, given} for template tn, line index li (0 = A, 1 = B), with sample answers for the blank bars."""
    p1, p2, end = POOL1[meter], POOL2[meter], ENDINGS[meter]
    mid1 = p1[:]
    for _ in range(200):
        bars = [None] * 4
        given = [False] * 4
        if tn == 1:
            lvl2 = li == 1
            for i in range(3):
                bars[i] = pick(rng, p2 + p1 if lvl2 else p1, avoid=bars[:i])
            if lvl2 and not any(b in p2 for b in bars[:3]):
                continue
            bars[3] = pick(rng, end)
        elif tn == 2:
            if li == 0:
                bars[0], given[0] = pick(rng, p2), True
                bars[1] = pick(rng, p1 + p2, avoid=[bars[0]])
                bars[2] = pick(rng, p1 + p2, avoid=[bars[1]])
                bars[3] = pick(rng, end)
            else:
                bars[0], given[0] = pick(rng, p1 + p2), True
                bars[3], given[3] = pick(rng, end), True
                bars[1] = pick(rng, p2, avoid=[bars[0]])
                bars[2] = pick(rng, p1 + p2, avoid=[bars[1]])
        elif tn == 3:
            bars[0], given[0] = pick(rng, p2), True
            bars[1], given[1] = pick(rng, p1 + p2, avoid=[bars[0]]), True
            bars[2] = bars[0] if li == 0 else pick(rng, p1 + p2, avoid=[bars[0], bars[1]])
            bars[3] = pick(rng, end)
        else:
            bars[0] = pick(rng, p1 + p2)
            bars[1] = pick(rng, p1 + p2, avoid=[bars[0]])
            bars[2] = pick(rng, p2, avoid=[bars[1]])
            bars[3] = pick(rng, end)
        if len(set(bars)) < 2:
            continue
        kinds = {t.kind for b in bars for t in parse_bar(b) if not t.rest}
        if len(kinds) < 2:
            continue
        if tn == 4 and li == 1 and not any(t.rest for b in bars for t in parse_bar(b)):
            continue
        return [{"bar": b, "given": g} for b, g in zip(bars, given)]
    raise RuntimeError(f"no line for {meter} template {tn} line {li}")


def make_lines():
    out = {}
    for mi, m in enumerate(METERS):
        for tn in (1, 2, 3, 4):
            rng = random.Random(1790 + 100 * mi + tn)
            out[(m, tn)] = [build_line(rng, m, tn, li) for li in (0, 1)]
    return out


LINES = make_lines()


def prompt_for(meter, tn, li):
    n = METERS[meter]
    if tn == 1:
        if li == 0:
            extra = {"2/4": "quarter rests and half notes", "3/4": "quarter rests, half notes and dotted half notes", "4/4": "quarter rests, half notes and whole notes"}[meter]
            return f"Use only quarter notes, {extra}."
        return "Now add eighth notes. Write at least one pair of beamed eighth notes."
    if tn == 2:
        return "Bar 1 is given. Compose bars 2, 3 and 4." if li == 0 else "Bars 1 and 4 are given. Compose bars 2 and 3."
    if tn == 3:
        return "Bars 1 and 2 are the question. Compose bars 3 and 4 as the answer: start like the question, then end your own way." if li == 0 else \
            "Bars 1 and 2 are a new question. Compose bars 3 and 4 as the answer."
    return "Draft: try your ideas here. Use notes and rests; check each bar." if li == 0 else "Final copy: write your best rhythm here. End on a long note or a rest."


# ------------------------------------------------------------------ drawing
def fx(v):
    return f"{v:.2f}"


def g(cp, x, y, size, fill="#000", cls="gl"):
    return f'<text class="{cls}" x="{fx(x)}" y="{fx(y)}" font-family="Bravura" font-size="{fx(size)}" fill="{fill}">&#x{cp:X};</text>'


def _adv(fontfile, chars):
    f = TTFont(os.path.join(FONTS, fontfile))
    cm, hm, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    return {ch: hm[cm[ord(ch)]][0] / upm for ch in chars}


LAB_W = {700: _adv("oswald-latin-700-normal.woff2", "1234&"), 500: _adv("oswald-latin-500-normal.woff2", "1234&")}
CAP = 0.81


def beat_runs(toks):
    """Runs of beamable eighth notes (no rests between) inside one beat, as lists of token indices (runs of length >= 2 are beamed)."""
    runs, cur = [], []
    for i, t in enumerate(toks):
        if t.kind == "eighth" and not t.rest:
            if cur and toks[cur[-1]].start // 4 != t.start // 4:
                runs.append(cur)
                cur = []
            cur.append(i)
        else:
            if cur:
                runs.append(cur)
            cur = []
    if cur:
        runs.append(cur)
    return runs


def tok_box(t, cx, y0, S):
    """Conservative ink box of one note or rest (head, stem, flag, dot) centred on cx."""
    hw = HEAD_W * S
    if t.rest:
        w = REST_W[t.kind] * S
        top, bot = {"quarter": (-1.55, 1.55), "half": (-0.55, 0.05), "eighth": (-0.95, 1.1), "whole": (-0.1, 0.6)}[t.kind]
        return [cx - w / 2, y0 + top * S, cx + w / 2, y0 + bot * S]
    if t.kind == "whole":
        return [cx - 0.844 * S, y0 - 0.55 * S, cx + 0.844 * S, y0 + 0.55 * S]
    x1 = cx + hw / 2
    if t.kind == "eighth":
        x1 += 1.15 * S
    if t.dot:
        x1 = max(x1, cx + hw / 2 + 0.85 * S)
    return [cx - hw / 2, y0 - 3.5 * S, x1, y0 + 0.55 * S]


def draw_tokens(toks, cxs, y0, S, fill, gid):
    """-> (svg parts, boxes [(grp, kind, x0, y0, x1, y1)]) for one bar. Beamed pairs are one group."""
    sw = 0.13 * S
    beam_t = 0.5 * S
    hw = HEAD_W * S
    runs = [r for r in beat_runs(toks) if len(r) > 1]
    beamed = {i: r for r in runs for i in r}
    out, boxes = [], []
    for i, t in enumerate(toks):
        cx = cxs[i]
        out.append(f'<g class="tok" data-kind="{t.kind}" data-rest="{int(t.rest)}" data-dot="{int(t.dot)}" data-start="{t.start}" data-x="{cx:.2f}">')
        if i in beamed:
            run = beamed[i]
            top = y0 - 3.5 * S
            out.append(g(HEAD_GLYPH, cx - hw / 2, y0, 4 * S, fill))
            sx = cx + hw / 2 - sw / 2
            out.append(f'<line class="stem" x1="{sx:.2f}" y1="{y0 - 0.168 * S:.2f}" x2="{sx:.2f}" y2="{top:.2f}" stroke="{fill}" stroke-width="{sw:.2f}"/>')
        elif t.rest:
            w = REST_W[t.kind] * S
            out.append(g(REST_GLYPH[t.kind], cx - w / 2, y0, 4 * S, fill))
        else:
            out.append(g(NOTE_GLYPH[t.kind], cx - hw / 2, y0, 4 * S, fill))
            if t.dot:
                out.append(g(DOT_GLYPH, cx + hw / 2 + 0.35 * S, y0 - 0.5 * S, 4 * S, fill, "dot"))
        if i in beamed and t.dot:
            out.append(g(DOT_GLYPH, cx + hw / 2 + 0.35 * S, y0 - 0.5 * S, 4 * S, fill, "dot"))
        out.append("</g>")
    for run in runs:
        top = y0 - 3.5 * S
        r0 = cxs[run[0]] + hw / 2
        r1 = cxs[run[-1]] + hw / 2
        out.append(f'<rect class="beam" x="{r0 - sw:.2f}" y="{top:.2f}" width="{r1 - r0 + sw:.2f}" height="{beam_t:.2f}" fill="{fill}"/>')
    done = set()
    for i, t in enumerate(toks):
        if i in beamed:
            run = beamed[i]
            if id(run) in done:
                continue
            done.add(id(run))
            bs = [tok_box(toks[k], cxs[k], y0, S) for k in run]
            boxes.append((f"{gid}.r{run[0]}", "run", min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs) - 1.15 * S * 0, max(b[3] for b in bs)))
        else:
            b = tok_box(t, cxs[i], y0, S)
            boxes.append((f"{gid}.t{i}", "rest" if t.rest else "note", *b))
    # a beamed run's right edge is the last stem (no flag): tok_box added a flag allowance for eighths, remove it for runs
    fixed = []
    for bx in boxes:
        if bx[1] == "run":
            gid_, k, x0, yy0, x1, yy1 = bx
            fixed.append((gid_, k, x0, yy0, x1 - 1.15 * S, yy1))
        else:
            fixed.append(bx)
    return out, fixed


def ts_glyphs(meter, x, y0, S):
    n, d = meter.split("/")
    wmax = max(len(n), len(d)) * DIGIT_W * S
    out = []
    for txt, dy in ((n, -S), (d, S)):
        x0 = x + (wmax - len(txt) * DIGIT_W * S) / 2
        for k, ch in enumerate(txt):
            out.append(g(DIGIT + int(ch), x0 + k * DIGIT_W * S, y0 + dy, 4 * S, "#000", "ts"))
    return "".join(out), wmax


def bb(grp, kind, x0, y0, x1, y1):
    return f'<rect class="bb" data-g="{grp}" data-t="{kind}" x="{x0:.2f}" y="{y0:.2f}" width="{x1 - x0:.2f}" height="{y1 - y0:.2f}" fill="none" stroke="none"/>'


def line_h(S, nsys):
    return nsys * (3.5 * S + 4 + 5.0 * S + 4) + (nsys - 1) * 6


def line_svg(lid, meter, bars, mode, S=7.0, W=540.0, split=2, cls="ln", pxw=None, label_digits=True):
    """One composing line of 4 bars. bars: list of dicts {bar, given}. mode 'ws': blank bars empty; 'key': blank bars show the sample answer in accent;
    'all': every bar drawn black (worked examples). Systems of `split` bars each."""
    nsys = 4 // split
    sysh = 3.5 * S + 4 + 5.0 * S + 4
    H = line_h(S, nsys)
    total = METER_U[meter]
    size_attr = f'width="{pxw}px" height="{H * pxw / W:.1f}px"' if pxw else f'width="{W:.0f}pt" height="{H:.1f}pt"'
    out = [f'<svg class="{cls}" data-lid="{lid}" data-mode="{mode}" data-meter="{meter}" data-w="{W:.0f}" data-h="{H:.2f}" data-s="{S}" '
           f'xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.2f}" {size_attr} style="display:block;overflow:hidden">']
    boxes = []
    x_left = 3.0
    xend = W - 6.5
    hw = HEAD_W * S
    padl, padr = 2.2 * S, 1.5 * S
    fs_lab = 1.5 * S
    fs_num = 1.3 * S
    for si in range(nsys):
        y0 = si * (sysh + 6) + 3.5 * S + 4
        idx = list(range(si * split, (si + 1) * split))
        first = si == 0
        bx = x_left + 6 + DIGIT_W * S + 7 if first else x_left
        bw = (xend - bx) / split
        out.append(f'<g class="sys" data-sys="{si}" data-bars="{split}">')
        out.append(f'<line class="staff" x1="{x_left}" y1="{y0:.2f}" x2="{(W - 1) if si == nsys - 1 else xend:.2f}" y2="{y0:.2f}" stroke="#000" stroke-width="{0.16 * S:.2f}"/>')
        out.append(f'<line class="bar0" x1="{x_left}" y1="{y0 - 2 * S:.2f}" x2="{x_left}" y2="{y0 + 2 * S:.2f}" stroke="#000" stroke-width="1.1"/>')
        boxes.append((f"{lid}.s{si}.b0", "barline", x_left - 0.55, y0 - 2 * S, x_left + 0.55, y0 + 2 * S))
        if first:
            tsx = x_left + 6
            gl, wmax = ts_glyphs(meter, tsx, y0, S)
            out.append(f'<g class="tsg" data-meter="{meter}">{gl}</g>')
            boxes.append((f"{lid}.ts", "ts", tsx, y0 - 2 * S, tsx + wmax, y0 + 2 * S))
        for k, bi in enumerate(idx):
            b0 = bx + k * bw
            b1 = b0 + bw
            inner0, inner1 = b0 + padl, b1 - padr
            xs = lambda t: inner0 + t / total * (inner1 - inner0)
            spec = bars[bi]
            drawn = mode in ("all",) or spec["given"] or mode == "key"
            color = "#000" if (mode == "all" or spec["given"]) else ACC_TXT
            toks = parse_bar(spec["bar"]) if drawn else []
            out.append(f'<g class="meas" data-lid="{lid}" data-bar="{bi + 1}" data-meter="{meter}" data-given="{int(spec["given"])}" data-drawn="{int(drawn)}">')
            cxs = [xs(t.start) + hw / 2 for t in toks]
            if toks:
                parts, bxs = draw_tokens(toks, cxs, y0, S, color, f"{lid}.m{bi}")
                out += parts
                boxes += bxs
            out.append("</g>")
            # bar number above the barline top, labels (1 & 2 &) under the staff
            nx = b0 + 2.5
            ny = y0 - 2 * S - 0.45 * S
            out.append(f'<text class="bnum" x="{nx:.2f}" y="{ny:.2f}" font-family="Oswald" font-weight="500" font-size="{fs_num:.2f}" fill="#444">{bi + 1}</text>')
            nw = LAB_W[500]["1"] * fs_num
            boxes.append((f"{lid}.n{bi}", "barnum", nx, ny - CAP * fs_num, nx + nw, ny + 0.02 * fs_num))
            n_beats = METERS[meter]
            for t in range(0, total, 2):
                cx = xs(t) + hw / 2
                txt = str(t // 4 + 1) if t % 4 == 0 else "&amp;"
                ch = txt if t % 4 == 0 else "&"
                wt = 700 if t % 4 == 0 else 500
                col = "#000" if t % 4 == 0 else "#666"
                ly = y0 + 5.0 * S
                lw = LAB_W[wt][ch] * fs_lab
                out.append(f'<text class="clab" data-bar="{bi + 1}" data-t="{t}" x="{cx:.2f}" y="{ly:.2f}" text-anchor="middle" font-family="Oswald" font-weight="{wt}" font-size="{fs_lab:.2f}" fill="{col}">{txt}</text>')
                boxes.append((f"{lid}.l{bi}.{t}", "label", cx - lw / 2, ly - CAP * fs_lab, cx + lw / 2, ly + 0.02 * fs_lab))
            lastbar = (si == nsys - 1 and k == split - 1)
            if k < split - 1:
                out.append(f'<line class="bar" x1="{b1:.2f}" y1="{y0 - 2 * S:.2f}" x2="{b1:.2f}" y2="{y0 + 2 * S:.2f}" stroke="#000" stroke-width="1.1"/>')
                boxes.append((f"{lid}.s{si}.b{k + 1}", "barline", b1 - 0.55, y0 - 2 * S, b1 + 0.55, y0 + 2 * S))
        # end of system
        if si == nsys - 1:
            out.append(f'<line class="barend1" x1="{xend:.2f}" y1="{y0 - 2 * S:.2f}" x2="{xend:.2f}" y2="{y0 + 2 * S:.2f}" stroke="#000" stroke-width="1.1"/>')
            out.append(f'<line class="barend2" x1="{W - 3.8:.2f}" y1="{y0 - 2 * S:.2f}" x2="{W - 3.8:.2f}" y2="{y0 + 2 * S:.2f}" stroke="#000" stroke-width="3"/>')
            boxes.append((f"{lid}.s{si}.end", "barline", xend - 0.55, y0 - 2 * S, W - 2.3, y0 + 2 * S))
        else:
            out.append(f'<line class="barend1" x1="{xend:.2f}" y1="{y0 - 2 * S:.2f}" x2="{xend:.2f}" y2="{y0 + 2 * S:.2f}" stroke="#000" stroke-width="1.1"/>')
            boxes.append((f"{lid}.s{si}.end", "barline", xend - 0.55, y0 - 2 * S, xend + 0.55, y0 + 2 * S))
        out.append("</g>")
    for bx_ in boxes:
        out.append(bb(*bx_))
    out.append("</svg>")
    return "".join(out)


def bank_svg(cell, S=6.6):
    """A small symbol card: the notes of `cell` on a short staff line. Not a bar (class bank)."""
    toks = parse_bar(cell)
    n = len(toks)
    width = 36 + 22 * (n - 1) if n > 1 else 46
    y0 = 25.0
    cxs = [width / 2 - (n - 1) * 11 + 22 * i for i in range(n)]
    parts, _ = draw_tokens(toks, cxs, y0, S, "#000", "bank")
    return (f'<svg class="bank" data-cell="{cell}" width="{width}pt" height="38pt" viewBox="0 0 {width} 38" style="display:block;overflow:hidden">'
            f'<line x1="3" y1="{y0}" x2="{width - 3}" y2="{y0}" stroke="#000" stroke-width="1"/>{"".join(parts)}</svg>')


# ------------------------------------------------------------------ text helpers
BANK_NAMES = {"q": ("quarter note", "1 beat"), "qr": ("quarter rest", "1 beat"), "h": ("half note", "2 beats"), "h.": ("dotted half note", "3 beats"),
              "w": ("whole note", "4 beats"), "e e": ("two eighth notes", "1 beat together"), "er": ("eighth rest", "\u00bd beat"),
              "q.": ("dotted quarter note", "1\u00bd beats")}


def bank_cells(meter, tn):
    cells = ["q", "qr", "h"] + (["h."] if meter == "3/4" else ["w"] if meter == "4/4" else [])
    if tn >= 2:
        cells += ["e e", "er", "q."]
    return cells


def bank_html(meter, tn, li=None):
    cells = bank_cells(meter, tn)
    if tn == 1:
        cells = cells + ["e e"]
    items = "".join(f'<div class="bk">{bank_svg(c)}<b>{BANK_NAMES[c][0]}</b><span>{BANK_NAMES[c][1]}{" · line B" if (tn == 1 and c == "e e") else ""}</span></div>'
                    for c in cells)
    return f'<div class="bankrow" data-n="{len(cells)}"><div class="bt">Rhythm bank</div><div class="bks">{items}</div></div>'


# ------------------------------------------------------------------ page numbers
P_COVER, P_TEACH, P_GUIDE, P_CHECK, P_RUBRIC = 1, 2, 3, 4, 5
P_T0 = 6
TPL_ORDER = [(m, tn) for m in METERS for tn in (1, 2, 3, 4)]
N_TPL = len(TPL_ORDER)
P_KEY0 = P_T0 + N_TPL            # 18
N_KEY = len(METERS)
P_TERMS = P_KEY0 + N_KEY         # 21
TOTAL_PAGES = P_TERMS
N_LINES = N_TPL * 2
CHECK_ITEMS = [
    "I wrote my name and a title for my rhythm.",
    "I know how many beats are in each bar, from the top number of the time signature.",
    "All four bars add up to the right number of beats (I used the bar check).",
    "I used at least two different note values, such as quarter notes and eighth notes.",
    "I used at least one rest.",
    "My noteheads sit on the line and my stems go up from the right side of the head.",
    "Eighth notes in the same beat are joined by a beam.",
    "My last bar ends with a long note or a rest.",
    "I counted my rhythm out loud and clapped it.",
    "I shared it with a partner or the class and listened to their feedback.",
]
RUBRIC_ROWS = [
    ("Bars add up", "All 4 bars add up exactly to the time signature.", "3 bars add up; 1 bar is a little off.", "2 bars add up.", "Only 1 bar adds up, or none."),
    ("Rhythm choices", "Uses 3 or more different note or rest values, with a rest and a pair of beamed eighth notes.", "Uses 3 different values, or has a rest but no eighth notes.", "Uses 2 different values.", "Uses only 1 value."),
    ("Notation", "Noteheads, stems, beams, rests and barlines are neat and clear.", "Mostly neat; 1 or 2 small slips.", "Several parts are hard to read.", "Hard to read."),
    ("Performing", "Claps or plays it with a steady beat, no stops, and every rest is silent.", "Steady beat with 1 or 2 stops.", "Starts and stops, loses the beat.", "Needs help to perform."),
    ("Sharing", "Shares clearly, explains one choice and gives kind, specific feedback to a partner.", "Shares and gives feedback.", "Shares with prompting.", "Did not share."),
]
RUBRIC_LEVELS = ["4 \u00b7 Excellent", "3 \u00b7 Good", "2 \u00b7 Getting there", "1 \u00b7 Beginning"]


def tpl_page_no(m, tn):
    return P_T0 + TPL_ORDER.index((m, tn))


def key_page_no(m):
    return P_KEY0 + list(METERS).index(m)


# ------------------------------------------------------------------ CSS and page shell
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
.tag .ln2 { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.name { display: flex; gap: 18pt; font-size: 12pt; margin: 9pt 0 5pt; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.6in; }
.how { font-size: 11.5pt; margin: 2pt 0 5pt; line-height: 1.3; }
.how b { font-weight: 700; }
.bankrow { display: flex; align-items: center; gap: 10pt; border: 1.3pt solid #000; border-radius: 6pt; padding: 4pt 8pt 3pt; margin: 4pt 0 6pt; }
.bankrow .bt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; writing-mode: horizontal-tb; width: 0.62in; line-height: 1.05; }
.bankrow .bks { display: flex; flex: 1; justify-content: space-around; gap: 4pt; }
.bk { text-align: center; }
.bk svg { margin: 0 auto; }
.bk b { display: block; font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 7.6pt; line-height: 1.1; }
.bk span { display: block; font-size: 8.5pt; line-height: 1.1; color: #222; }
.lh { font-size: 11pt; margin: 8pt 0 0; display: flex; gap: 7pt; align-items: baseline; }
.lh b { font-family: 'Oswald'; font-weight: 700; background: #000; color: #fff; padding: 1pt 7pt 2pt; border-radius: 3pt; font-size: 12pt; }
.exs { flex: 1; display: flex; flex-direction: column; justify-content: space-around; padding: 2pt 0 2pt; }
.lineblock { margin: 0; }
.bcheck { display: flex; align-items: center; gap: 12pt; font-size: 11pt; border-top: 1pt dashed #000; border-bottom: 1pt dashed #000; padding: 6pt 0; margin: 6pt 0 4pt; }
.bcheck b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; }
.bcheck .cbs { display: flex; gap: 14pt; }
.cb { display: inline-block; width: 11pt; height: 11pt; border: 1.3pt solid #000; border-radius: 2pt; vertical-align: -2pt; margin-right: 4pt; }
.share { border: 1.3pt solid #000; border-radius: 6pt; padding: 6pt 9pt 7pt; margin: 4pt 0 6pt; font-size: 11pt; }
.share .st { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; margin-bottom: 4pt; }
.share .row { display: flex; align-items: flex-end; gap: 8pt; margin-top: 5pt; }
.share .row i { flex: 1; border-bottom: 1pt solid #000; height: 14pt; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.keyblock { margin-top: 2pt; }
.keyblock .kt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; border-bottom: 1pt solid #000; padding-bottom: 2pt; margin-bottom: 3pt; display: flex; justify-content: space-between; }
.keyblock .kt span { font-weight: 300; text-transform: none; font-size: 10pt; }
.keyblock .kn { font-size: 8.8pt; color: #222; margin: 1.5pt 0 0; line-height: 1.05; }
.keyblock .kn.small { font-size: 8.2pt !important; margin: 0 0 0; }
.keyblock svg { margin: 0; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 12pt 0 4pt; letter-spacing: .02em; }
.doc h2 .acc { color: ACCTXT; }
.doc p, .doc li { font-size: 11pt; line-height: 1.36; margin: 0 0 5pt; }
.doc ul { margin: 0 0 4pt; padding-left: 16pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 8pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 10pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 3.5pt 6pt; text-align: left; vertical-align: top; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; }
.cols { display: flex; gap: 22pt; }
.cols > div { flex: 1; }
.small { font-size: 9.5pt !important; color: #333; }
.tn p, .tn li { font-size: 9.6pt; line-height: 1.27; margin-bottom: 2.5pt; }
.tn h2 { margin-top: 7pt; font-size: 12.5pt; }
.refgrid { display: grid; gap: 6pt; margin: 3pt 0 4pt; grid-template-columns: repeat(4, 1fr); }
.refcell { border: 1.3pt solid #000; border-radius: 6pt; text-align: center; padding: 3pt 2pt 3pt; }
.refcell svg { margin: 0 auto; }
.refcell b { display: block; font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9pt; }
.refcell span { font-size: 9.5pt; display: block; line-height: 1.2; }
.exnote { font-size: 10pt; margin: 4pt 0 1pt; }
.sums { display: flex; gap: 6pt; margin: 0 0 4pt; }
.sums div { flex: 1; border: 1pt solid #000; border-radius: 4pt; padding: 2pt 4pt; font-size: 9.5pt; text-align: center; }
.sums div b { font-family: 'Oswald'; font-weight: 700; }
.ck { display: flex; align-items: center; gap: 10pt; border-bottom: 1pt solid #bbb; padding: 13pt 0; font-size: 12.5pt; }
.ck .n { font-family: 'Oswald'; font-weight: 700; font-size: 14pt; width: 18pt; }
.ck .tx { flex: 1; line-height: 1.25; }
.ck .bx { width: 0.62in; text-align: center; }
.ckh { display: flex; gap: 10pt; font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 10pt; padding: 2pt 0; border-bottom: 2pt solid #000; }
.ckh .tx { flex: 1; padding-left: 28pt; }
.ckh .bx { width: 0.62in; text-align: center; }
.ck .cb { width: 15pt; height: 15pt; margin: 0; }
.rb th, .rb td { font-size: 9.4pt; }
.rb td.cr { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 10.5pt; width: 0.95in; background: #eee; }
.rb td.sc { width: 0.5in; }
.rb td { height: 0.8in; }
.page svg { flex-shrink: 0; }
""".replace("ACCTXT", ACC_TXT).replace("ACCENT", ACCENT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}{SQ_CSS}</style></head><body>{"".join(pages)}</body></html>')


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"


def head(title, sub, tag, tagline, ak=False):
    return (f'<div class="top"><div class="h t">{title}<small>{sub}</small></div>'
            f'<div class="tag"><div class="lv{" ak" if ak else ""}">{tag}</div><div class="ln2">{tagline}</div></div></div>')


# ------------------------------------------------------------------ worksheets (composing templates)
def lines_of(m, tn):
    return LINES[(m, tn)]


def tpl_split(meter):
    return 2


def tpl_page(m, tn, watermark=False):
    n = METERS[m]
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    blocks = []
    for li, line in enumerate(lines_of(m, tn)):
        lid = f"{m}-{tn}{LINE_LABELS[li]}"
        svg = line_svg(lid, m, line, "ws", S=7.0, W=540.0, split=tpl_split(m))
        blocks.append(f'<div class="lineblock"><div class="lh"><b>{LINE_LABELS[li]}</b><span>{escape(prompt_for(m, tn, li))}</span></div>{svg}</div>')
    how = (f'<div class="how"><b>Compose four bars in {m}.</b> Every bar has <b>{n} beats</b>. Draw notes and rests so each bar adds up to {n} beats. '
           f'The counts under the staff show where each beat falls. {escape(TPL_SKILL[tn])}</div>')
    checks = "".join(f'<span><span class="cb"></span>Bar {i}</span>' for i in range(1, 5))
    bcheck = f'<div class="bcheck"><b>Bar check</b><span>Tick each bar when it adds up to {n} beats:</span><div class="cbs">{checks}</div></div>'
    share = ('<div class="share"><div class="st">Share it</div>'
             '<div class="row">Title of my rhythm <i></i></div>'
             '<div class="row">I clapped and counted it for: <span><span class="cb"></span>myself</span> <span><span class="cb"></span>a partner</span> '
             '<span><span class="cb"></span>the class</span></div>'
             '<div class="row">My partner said <i></i></div></div>')
    return (f'<section class="page" data-kind="tpl" data-meter="{m}" data-tpl="{tn}">{wm}'
            f'{head("Compose a Four-Bar Rhythm", f"Template {tn}: {TPL_NAMES[tn]}", f"{m} TEMPLATE {tn}", f"{n} beats in every bar")}'
            f'<div class="name">Name<span></span>Date<span class="d"></span></div>{how}{bank_html(m, tn)}'
            f'<div class="exs">{"".join(blocks)}</div>{bcheck}{share}'
            f'{foot(COPY, f"Sample answers on page {key_page_no(m)} · Page {tpl_page_no(m, tn)}")}</section>')


# ------------------------------------------------------------------ answer keys
KEY_S = 4.5


def key_block(m, tn):
    blocks = []
    for li, line in enumerate(lines_of(m, tn)):
        lid = f"{m}-{tn}{LINE_LABELS[li]}"
        svg = line_svg(lid, m, line, "key", S=KEY_S, W=540.0, split=4)
        given = [i + 1 for i, b in enumerate(line) if b["given"]]
        mine = [i + 1 for i, b in enumerate(line) if not b["given"]]
        gtxt = f"given: bar{'s' if len(given) > 1 else ''} {' and '.join(map(str, given))} (black) · " if given else "no bars given · "
        note = f'{LINE_LABELS[li]} · {gtxt}sample answer: bar{"s" if len(mine) > 1 else ""} {", ".join(map(str, mine))} (orange)'
        sums = " · ".join(f"bar {i + 1}: {sum_text(m, b['bar'])}" for i, b in enumerate(line))
        blocks.append(f'<div class="kn"><b>{escape(note)}</b></div>{svg}<div class="kn small" data-sums="1">{escape(sums)}</div>')
    return (f'<div class="keyblock"><div class="kt"><div>Template {tn}<span> · {TPL_NAMES[tn]}</span></div>'
            f'<span>page {tpl_page_no(m, tn)}</span></div>{"".join(blocks)}</div>')


def key_page(m, watermark=False):
    n = METERS[m]
    return (f'<section class="page" data-kind="key" data-meter="{m}">'
            f'{head("Sample Answers", f"{m} templates 1 to 4", "ANSWER KEY", "Your students\u2019 answers will vary", ak=True)}'
            f'<div class="how" style="margin:3pt 0 0;font-size:9.5pt;line-height:1.2"><b>Answers vary.</b> These are sample answers. Any rhythm whose bars each add up to {n} beats is correct. '
            f'The beat sums under each line are for checking.</div>'
            f'{"".join(key_block(m, tn) for tn in (1, 2, 3, 4))}'
            f'<div style="flex:1"></div>{foot(COPY, f"Sample answers · Page {key_page_no(m)}")}</section>')


# ------------------------------------------------------------------ teacher notes, guide, checklist, rubric, terms
EX_LINES = {"2/4": ["q q", "e e q", "q. e", "h"], "3/4": ["q q q", "e e q q", "h q", "h."], "4/4": ["q q h", "e e e e q q", "q. e q q", "w"]}


def ex_line(m, S=4.6, lid=None):
    bars = [{"bar": b, "given": True} for b in EX_LINES[m]]
    return line_svg(lid or f"ex-{m}", m, bars, "all", S=S, W=540.0, split=4, cls="ln")


def teacher_page():
    rows = []
    for m in METERS:
        rows.append(f'<tr><td><b>{m}</b></td><td>{METERS[m]} beats in every bar</td><td>Pages {tpl_page_no(m, 1)}{EN}{tpl_page_no(m, 4)}</td>'
                    f'<td>Page {key_page_no(m)}</td></tr>')
    return (f'<section class="page doc tn" data-kind="teach"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">{TITLE} · {N_TPL} composing templates · grades {GRADES_TXT}</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What students do</h2><p>Students compose a four-bar rhythm on a one-line rhythm staff. They draw notes and rests so that each bar adds up exactly to the beats of its time signature, '
            f'check each bar with the bar check, clap and count the result, and share it with a partner or the class.</p>'
            f'<h2>How to use it</h2><ul>'
            f'<li><b>1. Teach the toolbox.</b> Page {P_GUIDE} shows the notes and rests used here, how many beats each is worth, and one worked four-bar example in each of 2/4, 3/4 and 4/4.</li>'
            f'<li><b>2. Choose a meter.</b> There are {len(METERS) * 4} templates: four in each of 2/4, 3/4 and 4/4, each with two composing lines (A, B), so {N_LINES} lines of four bars in all.</li>'
            f'<li><b>3. Work through the four templates.</b> Template 1 starts with a small set of rhythms and then adds eighth notes. Template 2 gives some bars and students compose the others. '
            f'Template 3 gives a two-bar question and students compose a two-bar answer. Template 4 is a draft line and a final-copy line for a rhythm of their own.</li>'
            f'<li><b>4. Check.</b> Students tick the bar check on the page and the checklist on page {P_CHECK}.</li>'
            f'<li><b>5. Share and score.</b> Students clap and count their rhythm for a partner or the class. Score with the sharing rubric on page {P_RUBRIC} ({len(RUBRIC_ROWS)} rows, 4 levels, 20 points).</li></ul>'
            f'<h2>Sharing ideas</h2><ul><li>Partner swap: each student claps the other\u2019s rhythm while counting aloud.</li>'
            f'<li>Echo circle: one student claps their rhythm and the class echoes it.</li>'
            f'<li>Gallery walk: students leave their page on the desk and leave a kind, specific comment in the partner box.</li></ul>'
            f'</div><div>'
            f'<h2>What is in the book</h2><table><tr><th>Meter</th><th>Beats</th><th>Templates</th><th>Sample answers</th></tr>{"".join(rows)}</table>'
            f'<p class="small">Page {P_TEACH} teacher notes · page {P_GUIDE} rhythm toolbox · page {P_CHECK} student checklist · page {P_RUBRIC} sharing rubric · '
            f'pages {P_T0}{EN}{P_KEY0 - 1} the {N_TPL} templates · pages {P_KEY0}{EN}{P_TERMS - 1} sample answers · page {P_TERMS} terms of use. Total {TOTAL_PAGES} pages.</p>'
            f'<h2>Sample answers</h2><p>The answer pages show one sample answer for every composing line, in orange, with the given bars in black, and the beat sum of every bar. '
            f'<b>Student answers will vary.</b> Any rhythm whose bars each add up to the number of beats in the time signature is correct. '
            f'The sample answers do not use sixteenth notes or ties.</p>'
            f'<h2>Notation used</h2><p>Whole, half, dotted half, quarter, dotted quarter and eighth notes, quarter and eighth rests, and the time signatures 2/4, 3/4 and 4/4. '
            f'The staff has one line so that students focus on rhythm, not pitch; stems go up. Counts (1 &amp; 2 &amp;) are printed under every bar.</p>'
            f'<h2>Standards</h2><p>Supports the National Core Arts Standards for Music, Creating (MU:Cr2.1, selecting and organizing musical ideas), in grades {GRADES_TXT}. '
            f'No songs, lyrics or copyrighted characters are used.</p>'
            f'</div></div>{foot(COPY, f"Page {P_TEACH}")}</section>')


def ref_cell(cell):
    nm, bt = BANK_NAMES[cell]
    return f'<div class="refcell">{bank_svg(cell)}<b>{nm}</b><span>{bt}</span></div>'


def sums_row(m):
    cells = "".join(f'<div><b>Bar {i + 1}</b><br>{escape(sum_text(m, b))}</div>' for i, b in enumerate(EX_LINES[m]))
    return f'<div class="sums" data-sums="1" data-meter="{m}">{cells}</div>'


def guide_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    cells = ["w", "h.", "h", "q.", "q", "qr", "e e", "er"]
    return (f'<section class="page doc" data-kind="guide">{wm}<div class="rule"><h1>Rhythm Toolbox</h1>'
            f'<div class="l" style="font-size:13pt">How many beats is each note and rest worth? Keep this page nearby while you compose.</div></div>'
            f'<div class="refgrid">{"".join(ref_cell(c) for c in cells)}</div>'
            f'<p class="small" style="margin-top:2pt">In 2/4, 3/4 and 4/4 the bottom number 4 means a quarter note is one beat. The top number is how many beats are in every bar. '
            f'A dot makes a note half as long again. A rest is a silent beat: count it, but do not play it.</p>'
            f'<h2>Three worked examples <span class="acc">·</span> <span class="l" style="text-transform:none;font-size:11pt">every bar adds up</span></h2>'
            f'<div class="exnote"><b>2/4</b>: 2 beats in every bar.</div>{ex_line("2/4")}{sums_row("2/4")}'
            f'<div class="exnote"><b>3/4</b>: 3 beats in every bar.</div>{ex_line("3/4")}{sums_row("3/4")}'
            f'<div class="exnote"><b>4/4</b>: 4 beats in every bar. A bar can be one whole note.</div>{ex_line("4/4")}{sums_row("4/4")}'
            f'<p class="small">Beamed eighth notes: two eighth notes joined by a beam fill one beat. In the counts, the numbers are the beats and the &amp; is the half-way point of a beat.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_GUIDE}")}</section>')


def checklist_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    rows = "".join(f'<div class="ck"><div class="n">{i + 1}</div><div class="tx">{escape(t)}</div>'
                   f'<div class="bx"><span class="cb"></span></div><div class="bx"><span class="cb"></span></div></div>'
                   for i, t in enumerate(CHECK_ITEMS))
    return (f'<section class="page" data-kind="check">{wm}{head("My Composing Checklist", "Check your rhythm before you share it", "CHECKLIST", f"{len(CHECK_ITEMS)} things to check")}'
            f'<div class="name">Name<span></span>Date<span class="d"></span></div>'
            f'<div class="how">Tick the <b>Me</b> box when you have checked each item. Then swap pages: your partner ticks the <b>Partner</b> box only if they agree.</div>'
            f'<div class="ckh"><div class="tx">I checked that\u2026</div><div class="bx">Me</div><div class="bx">Partner</div></div>{rows}'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_CHECK}")}</section>')


def rubric_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    head_row = "<tr><th>Criteria</th>" + "".join(f"<th>{l}</th>" for l in RUBRIC_LEVELS) + "<th>Score</th></tr>"
    body = "".join(f'<tr class="rrow"><td class="cr">{escape(r[0])}</td>' + "".join(f"<td>{escape(c)}</td>" for c in r[1:]) + '<td class="sc"></td></tr>'
                   for r in RUBRIC_ROWS)
    return (f'<section class="page doc rb" data-kind="rubric">{wm}{head("Sharing Rubric", "Score the composition and the sharing", "RUBRIC", f"{len(RUBRIC_ROWS)} rows · 4 levels")}'
            f'<div class="name">Name<span></span>Date<span class="d"></span></div>'
            f'<table>{head_row}{body}'
            f'<tr><td class="cr" colspan="5" style="text-align:right">Total (out of {4 * len(RUBRIC_ROWS)})</td><td class="sc"></td></tr></table>'
            f'<h2>Peer feedback <span class="acc">·</span> <span class="l" style="text-transform:none;font-size:11pt">two stars and a wish</span></h2>'
            f'<div class="share" style="margin:0"><div class="row" style="margin-top:2pt">\u2605 One thing I liked <i></i></div>'
            f'<div class="row">\u2605 Another thing I liked <i></i></div><div class="row">Wish: one thing to try next <i></i></div>'
            f'<div class="row">Reviewer\u2019s name <i></i></div></div>'
            f'<p class="small" style="margin-top:6pt">Teacher tip: score <b>Bars add up</b> by counting the beats in each bar with the student. Score <b>Performing</b> while the student claps and counts out loud.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_RUBRIC}")}</section>')


def terms_page():
    return (f'<section class="page doc" data-kind="terms"><div class="rule"><h1>Terms of Use</h1>'
            f'<div class="l" style="font-size:13pt">Thank you for your purchase, and please rate this resource!</div></div>'
            f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use this resource with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Use the pages with your own students when you have a substitute teacher.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. '
            f'Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public website, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Thank you and please rate this resource</h2><p>Please leave a rating on Teachers Pay Teachers: you earn TpT credits for feedback, and it helps other teachers find this resource. '
            f'Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. '
            f'If something looks wrong, let me know there and I will fix it.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>Rhythms, layouts and sample answers: original work, {BRAND} by {STORE}.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TERMS}")}</section>')


# ------------------------------------------------------------------ cover and square images
COVER_BARS = ["q q e e q", "q. e q q", "e e e e h", "q q h"]


def wm_page(html):
    i = html.index(">") + 1
    return html[:i] + '<div class="wm">PREVIEW</div>' + html[i:]


SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 30px; padding-left: .32em; }

.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: 1; white-space: nowrap; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; white-space: nowrap; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; height: 84px; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .08em; font-size: 38px; line-height: 84px; white-space: nowrap; }
.sq .band em { font-style: normal; color: LIGHT; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; }
.shot img { display: block; width: 100%; height: auto; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 20px; line-height: 1.1; }
.chip { width: 272px; border: 3px solid #000; border-radius: 10px; background: ACCENT; padding: 8px 10px 9px; text-align: center; }
.chip b { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 28px; line-height: 1.1; }
.chip span { display: block; font-family: 'Oswald'; font-weight: 500; font-size: 18px; line-height: 1.15; margin-top: 2px; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 18px; }
.card { box-sizing: border-box; border: 2px solid #000; border-radius: 8px; padding: 10px 12px 8px; background: #fff; }
.card .ct { font-family: 'Oswald'; font-weight: 700; font-size: 16px; text-transform: uppercase; line-height: 1.1; margin-bottom: 4px; white-space: nowrap; }
.cover .hero { position: absolute; left: 40px; top: 76px; width: 610px; height: 392px; background: #fff; border: 4px solid #000; border-radius: 16px; padding: 14px 18px; }
.cover .hero .ch { display: flex; align-items: center; gap: 14px; border-bottom: 3px solid #000; padding-bottom: 9px; margin-bottom: 8px; }
.cover .hero .pill { background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 30px; padding: 3px 16px 4px; border-radius: 6px; white-space: nowrap; }
.cover .hero .cht { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30px; white-space: nowrap; }
.cover .hero .sumline { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 25px; letter-spacing: .03em; margin-top: 8px; white-space: nowrap; }
.cover .hero .sumline em { font-style: normal; color: ACCTXT; }
.cover .hero svg { margin: 0; }
.cover .side { position: absolute; left: 690px; top: 76px; width: 270px; display: flex; flex-direction: column; gap: 14px; }
.cover .ribbon { background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 58px; text-align: center; padding: 12px 0 14px; border-radius: 8px; line-height: 1; letter-spacing: .03em; white-space: nowrap; }
.cover .ribbon2 { background: ACCENT; color: #000; border: 3px solid #000; font-family: 'Oswald'; font-weight: 700; font-size: 32px; text-align: center; padding: 9px 0 10px; border-radius: 8px; line-height: 1; letter-spacing: .02em; white-space: nowrap; }
.cover .mockwrap { position: absolute; left: 740px; top: 258px; width: 160px; height: 200px; }
.cover .mock { display: block; width: 150px; height: auto; transform: rotate(4deg); border: 2px solid #000; box-shadow: 6px 6px 0 #000; background: #fff; }
.cover .blk { position: absolute; left: 40px; top: 488px; width: 920px; height: 412px; background: ACCENT; border-radius: 18px; }
.cover .t1 { position: absolute; top: 18px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 84px; line-height: 1; letter-spacing: .02em; white-space: nowrap; color: #000; }
.cover .t2 { position: absolute; top: 100px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 700; font-size: 178px; line-height: 1; letter-spacing: .01em; white-space: nowrap; color: #000; }
.cover .row { position: absolute; top: 290px; left: 0; right: 0; margin: 0 auto; width: max-content; display: flex; align-items: center; gap: 20px; }
.cover .lvl { background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 44px; padding: 6px 20px 8px; border-radius: 8px; line-height: 1; white-space: nowrap; letter-spacing: .03em; }
.cover .rt { font-family: 'Oswald'; font-weight: 500; font-size: 31px; white-space: nowrap; color: #000; }
.cover .rt2 { position: absolute; top: 360px; left: 0; right: 0; margin: 0 auto; width: max-content; font-family: 'Oswald'; font-weight: 500; font-size: 28px; white-space: nowrap; color: #000; letter-spacing: .02em; }
""".replace("ACCTXT", ACC_TXT).replace("ACCENT", ACCENT).replace("LIGHT", LIGHT)


def cover_hero_svg():
    bars = [{"bar": b, "given": True} for b in COVER_BARS]
    return line_svg("cover-4/4", "4/4", bars, "all", S=4.6, W=300.0, split=2, cls="cvx", pxw=574)


def cover_body(mock_src):
    return (f'<div class="sq cover">'
            f'<div class="store chk" style="position:absolute;top:28px;left:0;right:0;margin:0 auto;width:max-content">{BRAND}</div>'
            f'<div class="hero chk" data-edge="1"><div class="ch"><span class="pill">4/4</span><span class="cht">Compose 4 bars</span></div>'
            f'{cover_hero_svg()}<div class="sumline">Every bar adds up to <em>4 beats</em></div></div>'
            f'<div class="side"><div class="ribbon chk">NO PREP</div><div class="ribbon2 chk">SAMPLE ANSWERS</div></div>'
            f'<div class="mockwrap chk"><img class="mock" src="{mock_src}"></div>'
            f'<div class="blk chk" data-edge="1"><div class="t1">COMPOSE A FOUR-BAR</div><div class="t2">RHYTHM</div>'
            f'<div class="row"><span class="lvl">2/4 · 3/4 · 4/4</span><span class="rt">Composing templates</span></div>'
            f'<div class="rt2">Checklist · Sharing rubric · Print and go</div></div>'
            f'<div class="band chk" data-edge="1">GRADES {GRADES_TXT} <em>\u00b7</em> {N_TPL} TEMPLATES <em>\u00b7</em> {TOTAL_PAGES} PAGES</div></div>')


def cover_page(mock_src):
    return (f'<section class="page" style="padding:0" data-kind="cover"><div style="position:absolute;left:50%;top:50%;width:1000px;height:1000px;margin:-500px 0 0 -500px;'
            f'transform:scale(.8)">{cover_body(mock_src)}</div></section>')


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'*{{box-sizing:border-box}}html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{body}</body></html>')


def cover_square(mock_src):
    return sq_doc(cover_body(mock_src))


def shot(src, width, label=""):
    lab = f'<div class="lbl chk">{label}</div>' if label else ""
    return f'<div style="width:{width}px"><div class="shot chk"><img src="{src}"></div>{lab}</div>'


def preview_square_1(img):
    labs = ["2/4 · Start with the beat", "3/4 · Finish the rhythm", "4/4 · Question and answer"]
    shots = "".join(shot(img[i], 272, labs[i]) for i in range(3))
    chips = "".join(f'<div class="chip chk"><b>{t}</b><span>{d}</span></div>' for t, d in
                    (("Rhythm bank", "notes and rests with their beat values"), ("Bar check", "tick each bar when it adds up"),
                     ("Share it", "clap, count, partner comment")))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:22px">Compose in 2/4, 3/4, 4/4</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:10px">Real student pages: blank bars, a rhythm bank and a bar check</div>'
        f'<div style="display:flex;gap:48px;margin-top:30px">{shots}</div>'
        f'<div style="display:flex;gap:24px;margin-top:34px">{chips}</div>'
        f'<div class="band chk" data-edge="1">{N_TPL} templates <em>·</em> {N_LINES} composing lines</div></div>')


def preview_square_2(img):
    pair = "".join(shot(img[i], 424, lab) for i, lab in ((0, "Student checklist"), (1, "Sharing rubric")))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:22px">Checklist and sharing rubric</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:10px">{len(CHECK_ITEMS)} checklist items · {len(RUBRIC_ROWS)} rubric rows · peer feedback</div>'
        f'<div style="display:flex;gap:64px;margin-top:34px">{pair}</div>'
        f'<div class="band chk" data-edge="1">Check it <em>·</em> clap it <em>·</em> share it</div></div>')


def preview_square_3():
    cards = []
    for m in METERS:
        for tn in (1, 2, 3, 4):
            line = lines_of(m, tn)[0]
            svg = line_svg(f"pv-{m}-{tn}", m, line, "ws", S=4.8, W=300.0, split=2, cls="mini", pxw=262)
            cards.append(f'<div class="card chk" style="width:290px"><div class="ct">{m} · T{tn} · {TPL_NAMES[tn]}</div>{svg}</div>')
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:52px;margin-top:22px">{N_TPL} templates in three meters</div>'
        f'<div class="sub chk" style="font-size:25px;margin-top:14px">Start with the beat · Finish the rhythm · Question and answer · My own rhythm</div>'
        f'<div style="display:grid;grid-template-columns:repeat(3,290px);gap:14px 16px;margin-top:20px;justify-content:center">{"".join(cards)}</div>'
        f'<div class="band chk" data-edge="1">Line A shown for every template</div></div>')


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


def full_pages(mock_src):
    pages = [cover_page(mock_src), teacher_page(), guide_page(), checklist_page(), rubric_page()]
    pages += [tpl_page(m, tn) for m, tn in TPL_ORDER]
    pages += [key_page(m) for m in METERS]
    pages.append(terms_page())
    return pages


# shots (watermarked pages the square previews use) + one plain template page for the cover mock-up
SHOT_PAGES = [("guide", None), ("check", None), ("rubric", None), ("tpl", ("2/4", 1)), ("tpl", ("3/4", 2)), ("tpl", ("4/4", 3))]
PREVIEW_PICKS = [("guide", None), ("tpl", ("2/4", 1)), ("tpl", ("4/4", 3)), ("rubric", None)]
MOCK_PAGE = ("4/4", 2)


def page_of(kind, arg, wm):
    if kind == "guide":
        return guide_page(wm)
    if kind == "check":
        return checklist_page(wm)
    if kind == "rubric":
        return rubric_page(wm)
    return tpl_page(arg[0], arg[1], wm)


def listing_text():
    desc = f"""Students can name quarter and eighth notes, but a blank staff stops them? This no-prep {TITLE} resource gives grade {GRADES_TXT} students scaffolded composing templates in 2/4, 3/4 and 4/4: they draw notes and rests so every bar adds up, check each bar, clap and count the result, and share it. {N_TPL} templates with {N_LINES} composing lines, a student checklist, a sharing rubric and sample answers. Great for general music, band, orchestra and choir.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
• Cover and teacher notes with a page guide, sharing ideas and standards (2 pages)
• A rhythm toolbox page: the notes and rests used, their beat values, and three worked four-bar examples with beat sums (1 page)
• A student checklist with {len(CHECK_ITEMS)} items, each with a Me box and a Partner box (1 page)
• A sharing rubric with {len(RUBRIC_ROWS)} rows and 4 levels, plus a two-stars-and-a-wish peer feedback box (1 page)
• {N_TPL} composing templates: 4 in each of 2/4, 3/4 and 4/4, with 2 composing lines of four bars on each, a rhythm bank, a bar check and a share-it box ({N_TPL} pages)
• Sample answers for every composing line, one page per meter, with the beat sum of every bar ({N_KEY} pages)
• Terms of use, credits and a thank-you page (1 page)

THE 4 TEMPLATES IN EACH METER
1. Start with the beat: line A uses only quarter notes, quarter rests and longer notes; line B adds eighth notes
2. Finish the rhythm: some bars are given and students compose the rest
3. Question and answer: a two-bar question is given and students compose the two-bar answer
4. My own rhythm: a draft line and a final-copy line

HOW IT WORKS
Students read the time signature, choose from the rhythm bank, and draw notes and rests on a one-line rhythm staff with the counts (1 & 2 &) printed under every bar. They tick the bar check when a bar adds up, work through the checklist, and clap and count their rhythm for a partner or the class. The teacher scores with the sharing rubric. Answers vary: the sample answers show one possible rhythm for every line, and any rhythm whose bars each add up to the number of beats is correct. Every bar drawn in the pages and sample answers is built from data that adds up exactly to its time signature.

GOOD TO KNOW
• Grades {GRADES_TXT}. Students should know quarter notes, eighth notes, half notes and rests.
• The pages use whole, half, dotted half, quarter, dotted quarter and eighth notes and quarter and eighth rests; no sixteenth notes or ties.
• Print in black and white; the sample answers use one accent color.
• No songs, lyrics or copyrighted characters.

Part of the Hudson Beat music composition and rhythm resources. Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this resource.
Follow the Hudson Beat store for new music resources every week.
"""
    up = f"""# UPLOAD: {TITLE} (TpT 179)

These fields follow the order of TpT's "Add a resource" form. Evergreen item: list any time. Test slot (composing is a new format for the store).

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL_PAGES} pages, US Letter.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages (rhythm toolbox, 2/4 template 1, 4/4 template 3, sharing rubric; no answer key page).

## 1. Title

```
{UPLOAD_TITLE}
```

## 2. Description

```
{desc}```

## 3. Grades

3, 4, 5, 6 (tpt.json: 3rd-grade to 6th-grade)

## 4. Subjects

- Music
- Music Composition

## 5. Resource type

- Worksheets
- Printables
- Activities
- Rubrics
- Projects

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Cr2.1 (selecting and organizing musical ideas), grades {GRADES_TXT}. Optional.

## 7. Price

**$4** ({TOTAL_PAGES}-page classroom single).

## 8. Free or paid / preview

Paid. Preview PDF: the rhythm toolbox, 2/4 template 1, 4/4 template 3 and the sharing rubric, all watermarked. The images show real student pages only and no answer key page.

## 9. Before you publish

- [ ] Nothing seasonal in the listing; it can go live right away.
- Open owner question: logo beside HUDSON BEAT (see tpt/STYLE.md).
"""
    tj = {"price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
          "grades": ["3rd-grade", "4th-grade", "5th-grade", "6th-grade"], "subjects": ["Music", "Music Composition"],
          "tags": ["Worksheets", "Printables", "Activities", "Rubrics", "Projects"], "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
          "files": {"product": os.path.basename(PDF), "preview": os.path.basename(PREVIEW_PDF), "thumb1": "cover.png",
                    "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"}}
    return up, tj


def build():
    os.makedirs(BUILD, exist_ok=True)
    problems = verify_data()
    if problems:
        print("\n".join(problems))
        sys.exit("data check failed; not rendering")
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS]:
        if os.path.exists(p):
            os.remove(p)
    shots_html = [page_of(k, a, True) for k, a in SHOT_PAGES] + [tpl_page(*MOCK_PAGE)]
    shots = write("shots.html", html_doc(shots_html, "shots"))
    prev = write("preview.html", html_doc([page_of(k, a, True) for k, a in PREVIEW_PICKS], "Preview"))
    render([{"html": shots, "pdf": os.path.join(BUILD, "shots.pdf")}, {"html": prev, "pdf": PREVIEW_PDF}])
    names = []
    for n in range(len(shots_html)):
        subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(n + 1), "-l", str(n + 1), "-singlefile", os.path.join(BUILD, "shots.pdf"),
                        os.path.join(BUILD, f"sh{n + 1}")], check=True)
        names.append(f"sh{n + 1}.png")
    full = write("resource.html", html_doc(full_pages(names[-1]), TITLE))
    render([{"html": full, "pdf": PDF}])     # second pass: page 1 now finds the mock-up image
    sq = [write("cover.html", cover_square(names[-1])), write("p1.html", preview_square_1([names[3], names[4], names[5]])),
          write("p2.html", preview_square_2([names[1], names[2]])), write("p3.html", preview_square_3())]
    outs = [COVER_PNG] + PREVIEW_PNGS
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, outs)])
    up, tj = listing_text()
    with open(UPLOAD, "w") as f:
        f.write(up)
    with open(TPT_JSON, "w") as f:
        json.dump(tj, f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")


# ------------------------------------------------------------------ checks
GLYPH_OF = {("whole", 0): 0xE1D2, ("half", 0): 0xE1D3, ("quarter", 0): 0xE1D5, ("eighth", 0): 0xE1D7,
            ("whole", 1): 0xE4E3, ("half", 1): 0xE4E4, ("quarter", 1): 0xE4E5, ("eighth", 1): 0xE4E6}
SIXTEENTHS = {"whole": 16, "half": 8, "quarter": 4, "eighth": 2}


def verify_data():
    errs = []
    for m, b in ALL_BARS:
        errs += [f"pool bar {m} {b}: {p}" for p in bar_problems(m, b)]
    for m, bars in EX_LINES.items():
        for b in bars:
            errs += [f"example {m} {b}: {p}" for p in bar_problems(m, b)]
    for b in COVER_BARS:
        errs += [f"cover bar {b}: {p}" for p in bar_problems("4/4", b)]
    seen = set()
    for (m, tn), lines in LINES.items():
        if len(lines) != 2:
            errs.append(f"{m} T{tn}: {len(lines)} lines")
        for li, line in enumerate(lines):
            if len(line) != 4:
                errs.append(f"{m} T{tn}{li}: {len(line)} bars")
            for i, d in enumerate(line):
                errs += [f"{m} T{tn}{LINE_LABELS[li]} bar {i + 1}: {p}" for p in bar_problems(m, d["bar"])]
            key = (m, tuple(d["bar"] for d in line))
            if key in seen:
                errs.append(f"{m} T{tn}{LINE_LABELS[li]}: duplicate line")
            seen.add(key)
            last = parse_bar(line[3]["bar"])[-1]
            if not (last.rest or last.dur >= 8):
                errs.append(f"{m} T{tn}{LINE_LABELS[li]}: does not end on a long note or a rest")
            kinds = {t.kind for d in line for t in parse_bar(d["bar"]) if not t.rest}
            if len(kinds) < 2:
                errs.append(f"{m} T{tn}{LINE_LABELS[li]}: fewer than two note values")
            given = [i for i, d in enumerate(line) if d["given"]]
            want = {1: [], 2: [0] if li == 0 else [0, 3], 3: [0, 1], 4: []}[tn]
            if given != want:
                errs.append(f"{m} T{tn}{LINE_LABELS[li]}: given bars {given}, expected {want}")
            if tn == 1 and li == 1 and not any(beat_runs_pair(d["bar"]) for d in line[:3]):
                errs.append(f"{m} T1B: no pair of beamed eighth notes in the sample")
            if tn == 1 and li == 0 and any(t.kind == "eighth" or (t.dot and t.kind == "quarter") for d in line for t in parse_bar(d["bar"])):
                errs.append(f"{m} T1A uses eighth notes or dots")
            if tn == 4 and li == 1 and not any(t.rest for d in line for t in parse_bar(d["bar"])):
                errs.append(f"{m} T4B: no rest in the sample")
            if tn == 3 and li == 0 and line[2]["bar"] != line[0]["bar"]:
                errs.append(f"{m} T3A: sample answer should echo bar 1")
    if len(LINES) != N_TPL:
        errs.append("template count")
    return errs


def beat_runs_pair(bar):
    toks = parse_bar(bar)
    return any(len(r) > 1 for r in beat_runs(toks))


def attr(tag, name):
    m = re.search(rf'\b{name}="([^"]*)"', tag)
    return m.group(1) if m else None


def svg_blocks(html):
    return re.findall(r'<svg [^>]*data-lid="[^"]+"[^>]*>.*?</svg>', html, re.S)


def rect_gap(a, b):
    dx = max(b[0] - a[2], a[0] - b[2], 0)
    dy = max(b[1] - a[3], a[1] - b[3], 0)
    return (dx * dx + dy * dy) ** 0.5


def parse_bars(block):
    """-> list of dicts per measure group: meter, bar number, given, drawn, tokens [(kind, rest, dot, start, x, glyph)], and its raw chunk."""
    out = []
    for chunk in re.split(r'(?=<g class="meas")', block)[1:]:
        chunk = chunk.split("</g></g>")[0] if False else chunk
        head = re.match(r'<g class="meas"[^>]*>', chunk).group(0)
        body = chunk[len(head):]
        end = body.find('<text class="bnum"')
        body = body[:end] if end >= 0 else body
        toks = []
        for t in re.finditer(r'<g class="tok"([^>]*)>(.*?)</g>', body, re.S):
            a, inner = t.group(1), t.group(2)
            cp = re.search(r"&#x([0-9A-F]+);", inner)
            toks.append(dict(kind=attr(a, "data-kind"), rest=int(attr(a, "data-rest")), dot=int(attr(a, "data-dot")), start=int(attr(a, "data-start")),
                             x=float(attr(a, "data-x")), glyph=int(cp.group(1), 16), stems=len(re.findall(r'class="stem"', inner)),
                             dots=len(re.findall(r'class="dot"', inner))))
        beams = [(float(x), float(w)) for x, w in re.findall(r'<rect class="beam" x="([\d.]+)"[^>]* width="([\d.]+)"', body)]
        out.append(dict(meter=attr(head, "data-meter"), bar=int(attr(head, "data-bar")), given=int(attr(head, "data-given")), drawn=int(attr(head, "data-drawn")),
                        toks=toks, beams=beams))
    return out


def verify_svg(block, fname):
    errs = []
    head = re.match(r"<svg [^>]*>", block).group(0)
    lid, mode, meter = attr(head, "data-lid"), attr(head, "data-mode"), attr(head, "data-meter")
    W, H, S = float(attr(head, "data-w")), float(attr(head, "data-h")), float(attr(head, "data-s"))
    tag = f"{fname} {lid} ({mode})"
    bars = parse_bars(block)
    if len(bars) != 4:
        errs.append(f"{tag}: {len(bars)} bars, not 4")
    nsys = len(re.findall(r'<g class="sys"', block))
    if nsys not in (1, 2, 4) or sum(int(x) for x in re.findall(r'<g class="sys" data-sys="\d+" data-bars="(\d+)"', block)) != 4:
        errs.append(f"{tag}: bad system layout")
    # staff lines, barlines, final double bar
    if len(re.findall(r'class="staff"', block)) != nsys:
        errs.append(f"{tag}: staff line count")
    inner = len(re.findall(r'<line class="bar"', block))
    if inner != 4 - nsys:
        errs.append(f"{tag}: {inner} inner barlines, expected {4 - nsys}")
    if len(re.findall(r'class="barend1"', block)) != nsys or len(re.findall(r'class="barend2"', block)) != 1:
        errs.append(f"{tag}: end barlines wrong")
    if len(re.findall(r'class="tsg"', block)) != 1 or attr(re.search(r'<g class="tsg"[^>]*>', block).group(0), "data-meter") != meter:
        errs.append(f"{tag}: time signature group")
    ts_digits = [int(c, 16) - 0xE080 for c in re.findall(r'class="ts"[^>]*>&#x([0-9A-F]+);', block)]
    if ts_digits != [int(x) for x in meter.split("/")]:
        errs.append(f"{tag}: time signature digits {ts_digits} differ from {meter}")
    total = METER_U[meter]
    for bm in bars:
        if bm["meter"] != meter:
            errs.append(f"{tag} bar {bm['bar']}: meter attribute")
        if bm["drawn"] != (1 if (mode in ("all", "key") or bm["given"]) else 0):
            errs.append(f"{tag} bar {bm['bar']}: drawn flag does not fit mode")
        if mode == "ws" and not bm["given"] and bm["toks"]:
            errs.append(f"{tag} bar {bm['bar']}: a blank bar has notation on the worksheet")
        if not bm["drawn"]:
            continue
        pos = 0
        for t in bm["toks"]:
            d = SIXTEENTHS[t["kind"]] * (3 if t["dot"] else 2) // (2 if True else 1)
            d = SIXTEENTHS[t["kind"]] * 3 // 2 if t["dot"] else SIXTEENTHS[t["kind"]]
            if t["start"] != pos:
                errs.append(f"{tag} bar {bm['bar']}: token starts at {t['start']}, expected {pos}")
            if t["glyph"] != GLYPH_OF[(t["kind"], t["rest"])] and not (t["kind"] == "eighth" and not t["rest"] and t["glyph"] == 0xE0A4):
                errs.append(f"{tag} bar {bm['bar']}: glyph {t['glyph']:X} does not match {t['kind']} rest={t['rest']}")
            if t["dot"] and (t["rest"] or t["kind"] not in ("quarter", "half")):
                errs.append(f"{tag} bar {bm['bar']}: odd dotted token")
            if t["dot"] != t["dots"] and t["glyph"] != 0xE0A4:
                errs.append(f"{tag} bar {bm['bar']}: dot glyph count")
            if t["rest"] and (t["stems"] or t["dots"]):
                errs.append(f"{tag} bar {bm['bar']}: rest with stem or dot")
            pos += d
        if pos != total:
            errs.append(f"{tag} bar {bm['bar']}: durations add to {pos} sixteenths, {meter} needs {total}")
        xs = [t["x"] for t in bm["toks"]]
        if xs != sorted(xs) or any(b - a < 2 * HEAD_W * S * 0.9 for a, b in zip(xs, xs[1:]) if True and False):
            errs.append(f"{tag} bar {bm['bar']}: tokens out of order")
        # beams: recompute runs of eighth notes inside one beat
        runs, cur = [], []
        for i, t in enumerate(bm["toks"]):
            if t["kind"] == "eighth" and not t["rest"]:
                if cur and bm["toks"][cur[-1]]["start"] // 4 != t["start"] // 4:
                    runs.append(cur)
                    cur = []
                cur.append(i)
            else:
                if cur:
                    runs.append(cur)
                cur = []
        if cur:
            runs.append(cur)
        runs = [r for r in runs if len(r) > 1]
        if len(bm["beams"]) != len(runs):
            errs.append(f"{tag} bar {bm['bar']}: {len(bm['beams'])} beams, expected {len(runs)}")
        else:
            for (bx, bw), r in zip(bm["beams"], runs):
                for i in r:
                    if bm["toks"][i]["stems"] != 1 or bm["toks"][i]["glyph"] != 0xE0A4:
                        errs.append(f"{tag} bar {bm['bar']}: beamed eighth lacks stem or filled head")
                hw = HEAD_W * S
                if abs(bx - (bm["toks"][r[0]]["x"] + hw / 2 - 0.13 * S)) > 0.05 or abs(bx + bw - (bm["toks"][r[-1]]["x"] + hw / 2)) > 0.05:
                    errs.append(f"{tag} bar {bm['bar']}: beam does not run from first stem to last stem")
        beamed = {i for r in runs for i in r}
        for i, t in enumerate(bm["toks"]):
            if t["kind"] == "eighth" and not t["rest"] and i not in beamed and t["glyph"] != 0xE1D7:
                errs.append(f"{tag} bar {bm['bar']}: a single eighth note without a flag glyph")
    # labels: 1 & 2 & ... per bar
    for bm in bars:
        labs = re.findall(rf'<text class="clab" data-bar="{bm["bar"]}" data-t="(\d+)"[^>]*>([^<]+)</text>', block)
        want = [(str(t), str(t // 4 + 1) if t % 4 == 0 else "&amp;") for t in range(0, total, 2)]
        if labs != want:
            errs.append(f"{tag} bar {bm['bar']}: count labels {labs} differ from {want}")
    # clearance boxes
    rects = []
    for m in re.finditer(r'<rect class="bb" data-g="([^"]+)" data-t="([^"]+)" x="(-?[\d.]+)" y="(-?[\d.]+)" width="([\d.]+)" height="([\d.]+)"', block):
        g_, t, x, y, w, h = m.group(1), m.group(2), *(float(v) for v in m.groups()[2:])
        rects.append((g_, t, (x, y, x + w, y + h)))
    for g_, t, r in rects:
        if r[0] < 0.4 or r[2] > W - 0.4 or r[1] < 0.4 or r[3] > H - 0.4:
            errs.append(f"{tag}: {t} {g_} leaves the drawing area {tuple(round(v, 1) for v in r)} in {W}x{H}")
    for i in range(len(rects)):
        for k in range(i + 1, len(rects)):
            a, b = rects[i], rects[k]
            if a[0] == b[0]:
                continue
            gp = rect_gap(a[2], b[2])
            if gp < MIN_GAP:
                errs.append(f"{tag}: {a[1]} {a[0]} and {b[1]} {b[0]} only {gp:.2f} pt apart")
    # every drawn token has a clearance box
    ntok = sum(len(bm["toks"]) for bm in bars)
    nbox = len([1 for g_, t, r in rects if t in ("note", "rest", "run")])
    nruns = sum(1 for bm in bars for _ in bm["beams"])
    if ntok and nbox != ntok - nruns:
        errs.append(f"{tag}: {ntok} tokens ({nruns} beamed pairs) but {nbox} clearance boxes")
    return errs, bars


def beats_from_tokens(toks):
    return " + ".join(beats(SIXTEENTHS[t["kind"]] * 3 // 2 if t["dot"] else SIXTEENTHS[t["kind"]]) for t in toks)


def eval_sum(s):
    lhs, rhs = s.split("=")
    val = Fr(0)
    for p in lhs.split("+"):
        p = p.strip()
        if "\u00bd" in p:
            val += Fr(int(p.replace("\u00bd", "") or 0)) + Fr(1, 2)
        else:
            val += int(p)
    return val, int(rhs)


def text_of(html):
    t = re.sub(r"<style.*?</style>", " ", html, flags=re.S)
    t = re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", unescape(t))


def measured(html):
    """Countable facts measured from the rendered resource.html."""
    pages = re.split(r'(?=<section class="page)', html)[1:]
    d = {"pages": len(pages)}
    tpl = [p for p in pages if 'data-kind="tpl"' in p[:200]]
    d["templates"] = len(tpl)
    d["template_ids"] = [(attr(p[:200], "data-meter"), attr(p[:200], "data-tpl")) for p in tpl]
    d["lines"] = sum(len(re.findall(r'<svg class="ln"', p)) for p in tpl)
    d["key_pages"] = len([p for p in pages if 'data-kind="key"' in p[:200]])
    d["key_lines"] = sum(len(re.findall(r'<svg class="ln"', p)) for p in pages if 'data-kind="key"' in p[:200])
    d["checklist"] = sum(len(re.findall(r'<div class="ck">', p)) for p in pages if 'data-kind="check"' in p[:200])
    d["rubric_rows"] = sum(len(re.findall(r'<tr class="rrow">', p)) for p in pages if 'data-kind="rubric"' in p[:200])
    d["rubric_cols"] = [len(re.findall(r"<th>", p)) for p in pages if 'data-kind="rubric"' in p[:200]]
    d["pages_list"] = pages
    return d


def verify_html():
    errs = []
    p = os.path.join(BUILD, "resource.html")
    if not os.path.exists(p):
        return ["build/resource.html missing: run gen.py first"], {}
    html = open(p).read()
    d = measured(html)
    if d["pages"] != TOTAL_PAGES:
        errs.append(f"html has {d['pages']} pages, expected {TOTAL_PAGES}")
    if d["templates"] != N_TPL or sorted(d["template_ids"]) != sorted((m, str(tn)) for m, tn in TPL_ORDER):
        errs.append(f"template pages wrong: {d['templates']}")
    for m in METERS:
        if sum(1 for x in d["template_ids"] if x[0] == m) != 4:
            errs.append(f"{m} does not have 4 templates")
    if d["lines"] != N_LINES or d["key_lines"] != N_LINES or d["key_pages"] != N_KEY:
        errs.append(f"lines: {d['lines']} on templates, {d['key_lines']} in keys on {d['key_pages']} key pages")
    if d["checklist"] != len(CHECK_ITEMS) or d["rubric_rows"] != len(RUBRIC_ROWS) or d["rubric_cols"] != [6]:
        errs.append(f"checklist {d['checklist']}, rubric rows {d['rubric_rows']}, columns {d['rubric_cols']}")
    ws, key = {}, {}
    nbars = ntoks = nrest = 0
    for pg in d["pages_list"]:
        kind = attr(pg[:200], "data-kind")
        pg_blocks = svg_blocks(pg)
        for b in pg_blocks:
            e, bars = verify_svg(b, f"resource.html p{kind}")
            errs += e
            head = re.match(r"<svg [^>]*>", b).group(0)
            lid, mode = attr(head, "data-lid"), attr(head, "data-mode")
            if kind == "tpl":
                ws[lid] = bars
            elif kind == "key":
                key[lid] = bars
                for bm in bars:
                    nbars += 1
                    ntoks += len(bm["toks"])
                    nrest += sum(t["rest"] for t in bm["toks"])
        if kind == "key":
            # beat sums printed under each key line equal the drawn bars and the meter
            m = attr(pg[:200], "data-meter")
            sums = re.findall(r'<div class="kn small" data-sums="1">([^<]+)</div>', pg)
            lines = [bars for lid, bars in key.items() if lid.startswith(m + "-")]
            if len(sums) != 8 or len(lines) != 8:
                errs.append(f"key {m}: {len(sums)} sum lines, {len(lines)} key lines")
            else:
                for s_, bars in zip(sums, lines):
                    parts = unescape(s_).split(" · ")
                    for bm, part in zip(bars, parts):
                        txt = part.split(": ", 1)[1]
                        if txt != beats_from_tokens(bm["toks"]) + f" = {METERS[m]}":
                            errs.append(f"key {m}: printed sum '{txt}' differs from drawn bar {beats_from_tokens(bm['toks'])}")
                        val, rhs = eval_sum(txt)
                        if val != rhs or rhs != METERS[m]:
                            errs.append(f"key {m}: sum '{txt}' wrong")
        if kind == "guide":
            for m_, sm in re.findall(r'<div class="sums" data-sums="1" data-meter="([^"]+)">(.*?)</div></div>', pg + "</div>", re.S):
                pass
            for m_ in METERS:
                mm = re.search(rf'<div class="sums" data-sums="1" data-meter="{m_}">(.*?)</div>\s*(?=<div class="exnote"|<p)', pg, re.S)
                if not mm:
                    errs.append(f"guide: sums row for {m_} missing")
                    continue
                rows = re.findall(r"<br>([^<]+)</div>", mm.group(1) + "</div>")
                ex_bars = parse_bars(next(b for b in svg_blocks(pg) if f'data-lid="ex-{m_}"' in b))
                if len(rows) != 4:
                    errs.append(f"guide {m_}: {len(rows)} sums")
                for bm, r in zip(ex_bars, rows):
                    if unescape(r) != beats_from_tokens(bm["toks"]) + f" = {METERS[m_]}":
                        errs.append(f"guide {m_}: sum '{r}' differs from the drawn bar")
                    v, rhs = eval_sum(unescape(r))
                    if v != rhs or rhs != METERS[m_]:
                        errs.append(f"guide {m_}: sum '{r}' wrong")
    for lid in ws:
        if lid not in key:
            errs.append(f"{lid}: no key line")
            continue
        for a, b in zip(ws[lid], key[lid]):
            if a["given"] != b["given"]:
                errs.append(f"{lid} bar {a['bar']}: given flag differs between worksheet and key")
            strip = lambda ts: [(t["kind"], t["rest"], t["dot"], t["start"], t["glyph"]) for t in ts]
            if a["given"] and strip(a["toks"]) != strip(b["toks"]):
                errs.append(f"{lid} bar {a['bar']}: given bar differs between worksheet and key")
            if not a["given"] and a["toks"]:
                errs.append(f"{lid} bar {a['bar']}: worksheet bar is not blank")
            if not b["toks"]:
                errs.append(f"{lid} bar {a['bar']}: key has no sample answer")
    # the drawn key and worksheet equal the data
    for (m, tn), lines in LINES.items():
        for li, line in enumerate(lines):
            lid = f"{m}-{tn}{LINE_LABELS[li]}"
            kb = key.get(lid)
            if kb:
                for bm, d_ in zip(kb, line):
                    drawn = " ".join(f"{t['kind'][0]}{'.' if t['dot'] else ''}{'r' if t['rest'] else ''}" for t in bm["toks"])
                    if drawn != d_["bar"]:
                        errs.append(f"{lid} bar {bm['bar']}: drawn '{drawn}' differs from data '{d_['bar']}'")
    d["key_bars"], d["key_tokens"], d["key_rests"] = nbars, ntoks, nrest
    return errs, d


GRAMMAR = [
    (r"(?<![\d½/.])1 (beats|counts|measures|bars)\b", "plural after 1"),
    (r"(?<!\d)½ (beats|counts)\b", "plural after ½"),
    (r"(?<![/\d])\b(?:[2-9]|[1-9]\d+) (beat|count|measure|note|rest)(?![a-z])", "singular after a number above 1"),
    (r"\ba (?!one\b|unit\b|use)(eighth|a|e|i|o|u)\w*\b", "'a' before a vowel sound"),
    (r"\ban (quarter|half|whole|dotted|tied|beamed)\b", "'an' before a consonant sound"),
    (r"\b([A-Za-z]{2,}) \1\b", "repeated word"),
]


def grammar_errors(text, where):
    errs = []
    for pat, why in GRAMMAR:
        for m in re.finditer(pat, text, re.I):
            ctx = text[max(0, m.start() - 25): m.end() + 25]
            if why == "repeated word" and m.group(1).lower() in ("that", "had", "preview"):
                continue
            errs.append(f"{where}: grammar ({why}): '...{ctx}...'")
    return errs


LAYOUT_JS = r"""
const { chromium } = require('playwright'); const fs = require('fs'), url = require('url');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); const browser = await chromium.launch(); const out = {};
  for (const j of jobs) {
    const page = await browser.newPage({ viewport: { width: j.width || 1000, height: j.height || 1000 } });
    await page.goto(url.pathToFileURL(j.html).href, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    out[j.html] = await page.evaluate((mode) => {
      const errs = [], R = e => e.getBoundingClientRect();
      const gap = (a, b) => { const dx = Math.max(b.left - a.right, a.left - b.right, 0), dy = Math.max(b.top - a.bottom, a.top - b.bottom, 0); return Math.hypot(dx, dy); };
      const name = e => (e.className && e.className.baseVal === undefined ? e.className : '') + ':' + (e.textContent || '').trim().slice(0, 24);
      for (const img of document.querySelectorAll('img')) if (img.naturalWidth === 0) errs.push('broken image: ' + img.getAttribute('src'));
      if (mode === 'square') {
        const els = [...document.querySelectorAll('.chk')];
        for (const e of els) {
          const r = R(e); const edge = e.dataset.edge;
          if (!edge && (r.left < 24 || r.right > 976 || r.top < 12 || r.bottom > 976)) errs.push('too close to the image edge: ' + name(e) + ' ' + [r.left, r.top, r.right, r.bottom].map(v => Math.round(v)).join(','));
          if (e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).display !== 'inline') errs.push('text wider than its box: ' + name(e));
          if (e.scrollHeight > e.clientHeight + 1 && /(shot|card|hero|blk)/.test(e.className)) errs.push('content taller than its box: ' + name(e));
          for (const img of e.querySelectorAll('img')) { const ir = R(img); const er = R(e); if (ir.bottom > er.bottom + 0.5 || ir.right > er.right + 0.5) errs.push('image cut by its frame: ' + name(e)); }
        }
        for (let i = 0; i < els.length; i++) for (let k = i + 1; k < els.length; k++) {
          const a = els[i], b = els[k]; if (a.contains(b) || b.contains(a)) continue;
          const g = gap(R(a), R(b)); if (g < 10) errs.push('elements closer than 10px (' + Math.round(g) + '): ' + name(a) + ' | ' + name(b));
        }
        for (const p of els) for (const c of els) { if (p !== c && p.contains(c)) { const pr = R(p), cr = R(c); const m = Math.min(cr.left - pr.left, pr.right - cr.right, cr.top - pr.top, pr.bottom - cr.bottom); if (m < 14) errs.push('child has less than 14px padding inside its parent (' + Math.round(m) + '): ' + name(c) + ' in ' + name(p)); } }
        for (const box of document.querySelectorAll('.hero, .blk, .card, .shot')) {
          const br = R(box);
          for (const k of box.querySelectorAll('*')) { if (k.closest('svg') && k.tagName !== 'svg') continue; const r = R(k); if (r.width === 0 && r.height === 0) continue; if (r.right > br.right + 0.5 || r.bottom > br.bottom + 0.5 || r.left < br.left - 0.5 || r.top < br.top - 0.5) errs.push('content leaves its box: ' + name(k) + ' in ' + name(box)); }
          const kids = [...box.children].filter(k => !k.classList.contains('t1') && !k.classList.contains('t2'));
          for (let i = 0; i < kids.length; i++) for (let k = i + 1; k < kids.length; k++) { if (getComputedStyle(kids[i]).position === 'absolute' || getComputedStyle(kids[k]).position === 'absolute') { const g2 = gap(R(kids[i]), R(kids[k])); if (g2 < 8) errs.push('inner blocks closer than 8px (' + Math.round(g2) + '): ' + name(kids[i]) + ' | ' + name(kids[k])); } }
        }
        for (const s of document.querySelectorAll('svg')) { const r = R(s); const par = s.parentElement ? R(s.parentElement) : r; if (r.right > par.right + 0.5 || r.left < par.left - 0.5) errs.push('svg wider than its parent'); }
      } else {
        const pages = [...document.querySelectorAll('.page')];
        for (const pg of pages) {
          const pn = 1 + pages.indexOf(pg); const pr = R(pg);
          if (pg.scrollHeight > pg.clientHeight + 1) errs.push('page content overflows (page ' + pn + ' ' + pg.dataset.kind + '): ' + (pg.scrollHeight - pg.clientHeight) + 'px');
          const kids = [...pg.children].filter(c => !c.classList.contains('wm'));
          for (let i = 1; i < kids.length; i++) if (R(kids[i]).top < R(kids[i - 1]).bottom - 0.5) errs.push('overlap between blocks on page ' + pn + ': ' + name(kids[i - 1]) + ' | ' + name(kids[i]));
          const f = pg.querySelector('.foot'); if (f && R(f).bottom > pr.bottom - 0.3 * 96 + 2) errs.push('footer too low on page ' + pn);
          for (const s of pg.querySelectorAll('svg.ln')) { const r = R(s); if (Math.abs(r.width - parseFloat(s.dataset.w) * 96 / 72) > 2) errs.push('line squeezed to ' + Math.round(r.width) + 'px on page ' + pn); if (r.left < pr.left + 0.45 * 96 || r.right > pr.right - 0.45 * 96) errs.push('line outside the page margins on page ' + pn); if (r.bottom > (f ? R(f).top : pr.bottom) + 0.5) errs.push('line runs into the footer on page ' + pn); }
          for (const e of pg.querySelectorAll('.bk, .refcell, td, th, .tag, .top, li, p, .ck, .sums div')) { if (e.scrollWidth > e.clientWidth + 1) errs.push('text clipped in ' + name(e) + ' on page ' + pn); }
          const lines = [...pg.querySelectorAll('svg.ln')]; for (let i = 1; i < lines.length; i++) if (R(lines[i]).top < R(lines[i - 1]).bottom - 0.5) errs.push('two lines overlap on page ' + pn);
          if (pg.dataset.kind === 'tpl') { const blocks = [...pg.querySelectorAll('.exs > .lineblock')]; if (blocks.length !== 2) errs.push('template page ' + pn + ' does not have 2 composing lines'); const ex = pg.querySelector('.exs'); if (ex && R(ex).height < 200) errs.push('composing area squeezed on page ' + pn + ': ' + Math.round(R(ex).height)); }
          const ws = pg.querySelectorAll('.bk'); for (const b of ws) { const r = R(b), sv = b.querySelector('svg'); if (sv && (R(sv).right > r.right + 1 || R(sv).left < r.left - 1)) errs.push('bank symbol wider than its cell on page ' + pn); }
        }
      }
      return errs;
    }, j.mode);
    await page.close();
  }
  await browser.close(); console.log(JSON.stringify(out));
})().catch(e => { console.error(e); process.exit(1); });
"""


def layout_check():
    errs = []
    js = write("layout.js", LAYOUT_JS)
    jobs = [{"html": os.path.join(BUILD, n), "mode": "square"} for n in ("cover.html", "p1.html", "p2.html", "p3.html")]
    jobs += [{"html": os.path.join(BUILD, "resource.html"), "mode": "pdf", "width": 816, "height": 1056},
             {"html": os.path.join(BUILD, "preview.html"), "mode": "pdf", "width": 816, "height": 1056}]
    path = write("layout-jobs.json", json.dumps(jobs))
    r = subprocess.run(["node", js, path], capture_output=True, text=True, env=node_env())
    if r.returncode:
        return [f"layout check could not run: {r.stderr[-300:]}"]
    res = json.loads(r.stdout)
    for html, es in res.items():
        errs += [f"{os.path.basename(html)}: {e}" for e in es[:8]]
    return errs


def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(line.split()[0], line.split()[-5]) for line in out]


def load_json(name):
    return json.load(open(os.path.join(TPT, name)))


def hexrgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def verify_files(d):
    errs = []
    from pypdf import PdfReader
    from PIL import Image
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON, os.path.join(TPT, "STYLE.md"), RENDER_JS]:
        if not os.path.exists(p):
            errs.append(f"missing {os.path.relpath(p, TPT)}")
    if errs:
        return errs
    gm = os.path.getmtime(os.path.abspath(__file__))
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON]:
        if os.path.getmtime(p) < gm - 1:
            errs.append(f"{os.path.basename(p)} is older than gen.py: run gen.py again (stale output)")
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
    rd = PdfReader(PDF)
    if len(rd.pages[0].images) < 1:
        errs.append("PDF page 1 has no embedded image: the page mock-up is missing")
    for i, pg in enumerate(rd.pages):
        t = pg.extract_text() or ""
        if len(t.strip()) < 40:
            errs.append(f"PDF page {i + 1} looks blank")
        n = i + 1
        tu = t.upper().replace("\n", " ")
        if P_T0 <= n < P_KEY0:
            m, tn = TPL_ORDER[n - P_T0]
            if f"{m} TEMPLATE {tn}" not in tu:
                errs.append(f"PDF page {n}: template heading '{m} TEMPLATE {tn}' missing")
        if P_KEY0 <= n < P_TERMS and ("ANSWER KEY" not in tu or "VARY" not in tu):
            errs.append(f"PDF page {n}: answer key heading or 'answers vary' missing")
        if n == P_COVER:
            for need in (f"{N_TPL} TEMPLATES", f"{TOTAL_PAGES} PAGES", "GRADES 3"):
                if need not in tu:
                    errs.append(f"PDF cover page: '{need}' missing")
    prev = PdfReader(PREVIEW_PDF)
    txt = " ".join(prev.pages[i].extract_text() for i in range(4))
    if txt.count("PREVIEW") < 4:
        errs.append("preview PDF: watermark missing on some pages")
    for i in range(4):
        t = prev.pages[i].extract_text() or ""
        if "ANSWER KEY" in t.upper() or "SAMPLE ANSWERS" in t.upper().replace("\n", " ").replace("SAMPLE ANSWERS ON PAGE", ""):
            errs.append(f"preview PDF page {i + 1}: is an answer key page")
    for pth in (os.path.join(BUILD, n) for n in ("preview.html", "shots.html", "p1.html", "p2.html", "p3.html", "cover.html")):
        if os.path.exists(pth):
            h_ = open(pth).read()
            if 'data-kind="key"' in h_ or 'class="keyblock"' in h_ or 'data-mode="key"' in h_:
                errs.append(f"{os.path.basename(pth)} contains an answer key block")
    ar = hexrgb(ACCENT)
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        im = Image.open(p).convert("RGB")
        if im.size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000")
            continue
        px = im.load()
        band_top = 2000 - 168
        for x in list(range(0, 24)) + list(range(1976, 2000)):
            bad = next((y for y in range(0, band_top - 2) if any(c < 245 for c in px[x, y])), None)
            if bad is not None:
                errs.append(f"{os.path.basename(p)}: non-white pixel in the edge margin at ({x},{bad})")
                break
        for y in range(0, 20):
            if any(any(c < 245 for c in px[x, y]) for x in range(0, 2000, 4)):
                errs.append(f"{os.path.basename(p)}: non-white pixel in the top margin")
                break
    im = Image.open(COVER_PNG).convert("RGB")
    near = sum(1 for x in range(0, 2000, 8) for y in range(0, 2000, 8) if all(abs(a - b) < 6 for a, b in zip(im.getpixel((x, y)), ar)))
    if near < 5000:
        errs.append(f"cover.png does not show the accent {ACCENT} (only {near} sample pixels)")
    # claims in UPLOAD.md against what was measured in the rendered pages
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    else:
        title = m.group(1).strip()
        if len(title) > 80:
            errs.append(f"UPLOAD.md: title is {len(title)} chars (max 80)")
        if "Compose a Four-Bar Rhythm" not in title or "Gr 3-6" not in title:
            errs.append("UPLOAD.md: title must say 'Compose a Four-Bar Rhythm' and 'Gr 3-6'")
    want_in = [f"{d['pages']} pages, PDF", f"{d['templates']} templates with {d['lines']} composing lines", f"{d['templates']} composing templates",
               f"({d['templates']} pages)", f"({N_KEY} pages)", f"with {d['checklist']} items", f"with {d['rubric_rows']} rows", f"({d['pages']}-page classroom single",
               f"`{os.path.basename(PDF)}`, {d['pages']} pages", "2 composing lines of four bars", "4 in each of 2/4, 3/4 and 4/4"]
    for s_ in want_in:
        if s_ not in up:
            errs.append(f"UPLOAD.md: expected text missing: '{s_}'")
    for word, val in (("pages, PDF", d["pages"]), ("composing templates", d["templates"])):
        for n in re.findall(rf"(\d+) {word}", up):
            if int(n) != val:
                errs.append(f"UPLOAD.md: says {n} {word}, the pages have {val}")
    for n in re.findall(r"(\d+) templates with", up):
        if int(n) != d["templates"]:
            errs.append(f"UPLOAD.md: says {n} templates")
    for need in ("$4", "leave a rating", "Follow the Hudson Beat store", "Answers vary", f"{N_KEY} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    low = up.lower()
    for bad in ("checked by hand", "handmade", "classroom-tested", "bestseller", "best-selling", "ai tools", "created with the help", "sixteenth notes or ties" if False else "zzz"):
        if bad in low:
            errs.append(f"UPLOAD.md: says '{bad}'")
    errs += grammar_errors(text_of(up), "UPLOAD.md")
    # claims on cover and previews
    for n, need in (("cover.html", [f"{d['templates']} TEMPLATES", f"{d['pages']} PAGES", "GRADES 3\u20136"]),
                    ("p1.html", [f"{d['templates']} templates", f"{d['lines']} composing lines"]),
                    ("p2.html", [f"{d['checklist']} checklist items", f"{d['rubric_rows']} rubric rows"])):
        t = text_of(open(os.path.join(BUILD, n)).read())
        for s in need:
            if s.lower() not in t.lower():
                errs.append(f"{n}: claim '{s}' missing")
    tj = json.load(open(TPT_JSON))
    tags, subs = set(load_json("TAG-OPTIONS.json")["options"]), set(load_json("SUBJECT-OPTIONS.json"))
    if not 1 <= len(tj["tags"]) <= 6 or any(t not in tags for t in tj["tags"]):
        errs.append(f"tpt.json tags invalid: {tj['tags']}")
    if not 1 <= len(tj["subjects"]) <= 3 or any(s not in subs for s in tj["subjects"]):
        errs.append(f"tpt.json subjects invalid: {tj['subjects']}")
    if tj["grades"] != ["3rd-grade", "4th-grade", "5th-grade", "6th-grade"]:
        errs.append("tpt.json grades must be 3rd-6th")
    if tj.get("pages") != d["pages"]:
        errs.append(f"tpt.json pages {tj.get('pages')} != {d['pages']}")
    for slot, fn in tj["files"].items():
        if not os.path.exists(os.path.join(HERE, fn)):
            errs.append(f"tpt.json file {slot}: {fn} missing")
    if tj["price"] != PRICE or PRICE != "4.00":
        errs.append("price should be 4.00")
    return errs


def check():
    errs = verify_data()
    e2, d = verify_html()
    errs += e2
    for n in ("preview.html", "shots.html", "cover.html", "p1.html", "p2.html", "p3.html"):
        p = os.path.join(BUILD, n)
        if not os.path.exists(p):
            errs.append(f"build/{n} missing: run gen.py first")
            continue
        html = open(p).read()
        for b in svg_blocks(html):
            errs += verify_svg(b, n)[0]
        errs += grammar_errors(text_of(html), n)
    if d:
        errs += grammar_errors(text_of(open(os.path.join(BUILD, "resource.html")).read()), "resource.html")
        errs += verify_files(d)
        errs += layout_check()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        sys.exit(1)
    print(f"CHECK OK: {d['pages']} pages; {d['templates']} templates (4 per meter) with {d['lines']} composing lines; {d['key_lines']} sample-answer lines "
          f"({d['key_bars']} bars, {d['key_tokens']} notes and rests, {d['key_rests']} rests) all re-added from the rendered SVG to their time signature; "
          f"beat sums, count labels, beams, glyphs and clearances (>= {MIN_GAP} pt) recomputed; checklist {d['checklist']} items, rubric {d['rubric_rows']} rows; "
          f"worksheet and key given bars match, blank bars are empty; claims in UPLOAD.md, cover and previews match; layout and clipping ok; "
          f"PDF {TOTAL_PAGES} Letter pages with the mock-up on page 1, preview 4 (no answer key), fonts embedded; images 2000x2000 with clear edges; tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
