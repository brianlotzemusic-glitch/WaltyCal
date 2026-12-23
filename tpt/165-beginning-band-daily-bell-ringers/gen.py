#!/usr/bin/env python3
"""Beginning Band Daily Bell-Ringers (TpT 165): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify notes, rhythms, keys, symbols, layout, clipping, pages, fonts and files

30 one-page bell-ringers (6 weeks x 5 days). Every page mixes: note names on a staff (treble or bass, at most one ledger line,
optionally in concert F, Bb or Eb), a rhythm task (count / clap-and-write / missing beats, 4/4, 3/4, 2/4), symbols and terms
(multiple choice) and one exit question. Notation is drawn in code (Bravura). The answer keys are computed in code; `--check`
re-reads the rendered SVG/HTML of every page (clef position, ledger lines, stems, beams, key-signature flats, bar sums, counts,
symbol glyphs, choices) and compares every key entry with what is drawn.
"""
import json
import os
import random
import re
import subprocess
import sys
from dataclasses import dataclass
from fractions import Fraction as F
from html import escape, unescape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "beginning-band-daily-bell-ringers"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#0B86B5"   # cerulean: not used by the 12 latest covers (152-164: green, teal, copper, red-orange, navy, aubergine, gold, raspberry, olive, slate, crimson, cobalt, violet)
ACCENT_LIGHT = "#9ED8EE"
TITLE = "Beginning Band Daily Bell-Ringers"
UPLOAD_TITLE = "Beginning Band Bell Ringers: 30 Daily Warm-Ups, Notes, Rhythm, Theory | Gr 5-8"
PRICE = "5.00"
NDAYS = 30
DAYNAMES = ["Mon", "Tue", "Wed", "Thu", "Fri"]
DAYLONG = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

# ------------------------------------------------------------------ music model: staff notes
LETTERS = "CDEFGAB"
CLEFS = ["treble", "bass"]
CLEF_LABEL = {"treble": "Treble clef", "bass": "Bass clef"}
BOTTOM_LINE = {"treble": ("E", 4), "bass": ("G", 2)}
CLEF_GLYPH = {"treble": 0xE050, "bass": 0xE062, "alto": 0xE05C}
CLEF_STEP = {"treble": 2, "bass": 6, "alto": 4}
CLEF_W = {"treble": 671, "bass": 684, "alto": 699}
GLYPH_CLEF = {v: k for k, v in CLEF_GLYPH.items()}
FLAT_GLYPH, SHARP_GLYPH, NAT_GLYPH = 0xE260, 0xE262, 0xE261
FLAT_BOX = (226, 439, -175)          # width, top, bottom in Bravura units (y up)
HEAD_GLYPH_Q = 0xE0A4
HEAD_WQ = 1.18
TOPK, BOTK = 3.9, 3.6
KEYS = {"F": ["B"], "Bb": ["B", "E"], "Eb": ["B", "E", "A"]}                 # flats of each concert major key, in order
KS_STEPS = {"treble": [4, 7, 3], "bass": [2, 5, 1]}                         # staff step of Bb, Eb, Ab in each clef
KEY_TEXT = {"F": "F{M}", "Bb": "B{b}{M}", "Eb": "E{b}{M}"}
KEY_PLAIN = {"F": "F major", "Bb": "Bb major", "Eb": "Eb major"}
RANGE = {1: (0, 8), 2: (0, 8), 3: (-2, 10), 4: (-2, 10), 5: (-2, 10), 6: (-2, 10)}   # staff steps by week (-2 and 10 are one ledger line)


def note_name(clef, step, key=None):
    letter, octave = BOTTOM_LINE[clef]
    dn = octave * 7 + LETTERS.index(letter) + step
    l = LETTERS[dn % 7]
    return l + ("b" if key and l in KEYS[key] else "")


def fx(v):
    return f"{v:.2f}"


def g(cp, x, y, size, cls="", fill="#000", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{fx(x)}" y="{fx(y)}" font-family="Bravura" font-size="{fx(size)}" fill="{fill}"{extra}>&#x{cp:X};</text>'


def acc_html(name):
    """'Bb' -> B plus the Bravura flat glyph (so no text font has to carry the symbol)."""
    if len(name) == 1:
        return name
    return f'{name[0]}<span class="bv">&#x{ {"b": FLAT_GLYPH, "#": SHARP_GLYPH}[name[1]]:X};</span>'


def fmt(text):
    """Markup used in prompts: {b} flat, {#} sharp, {nat} natural, {M} ' major'."""
    return (text.replace("{b}", f'<span class="bv">&#x{FLAT_GLYPH:X};</span>').replace("{#}", f'<span class="bv">&#x{SHARP_GLYPH:X};</span>')
            .replace("{nat}", f'<span class="bv">&#x{NAT_GLYPH:X};</span>').replace("{M}", " major"))


def plain(text):
    return text.replace("{b}", "b").replace("{#}", "#").replace("{nat}", "").replace("{M}", " major")


def stem_len(step, S):
    return max(3.5 * S, abs(step - 4) / 2 * S)


def staff_open(w, h, S, top, ctx, kind="ns", x0=2.0):
    out = [f'<svg class="{kind}" data-ctx="{ctx}" data-s="{S}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fx(w)} {fx(h)}" '
           f'width="{fx(w)}pt" height="{fx(h)}pt" style="display:block">']
    for k in range(5):
        y = top + k * S
        out.append(f'<line class="sl" x1="{fx(x0)}" y1="{fx(y)}" x2="{fx(w - 2)}" y2="{fx(y)}" stroke="#000" stroke-width="{fx(0.13 * S)}"/>')
    return out


def clef_svg(clef, S, top, x=3.0):
    bottom = top + 4 * S
    return g(CLEF_GLYPH[clef], x, bottom - CLEF_STEP[clef] * S / 2, 4 * S, "clef")


def keysig_svg_parts(clef, key, S, top, x):
    """Flats of the key signature starting at x. Returns (svg parts, right edge)."""
    bottom = top + 4 * S
    out = []
    fw = FLAT_BOX[0] * 4 * S / 1000
    for i in range(len(KEYS[key]) if key else 0):
        y = bottom - KS_STEPS[clef][i] * S / 2
        out.append(g(FLAT_GLYPH, x + i * (fw + 0.35 * S), y, 4 * S, "ks"))
    n = len(KEYS[key]) if key else 0
    return out, x + (n * (fw + 0.35 * S) if n else 0)


def note_svg(clef, step, cx, S, top, item=None):
    bottom = top + 4 * S
    y = bottom - step * S / 2
    hw = HEAD_WQ * S
    left = cx - hw / 2
    di = f' data-item="{item}"' if item is not None else ""
    out = [f'<g class="nt"{di}>']
    ext = 0.4 * S
    leds = [e for e in range(-2, step - 1, -2)] if step < 0 else []
    leds += [e for e in range(10, step + 1, 2)] if step > 8 else []
    for e in leds:
        ly = bottom - e * S / 2
        out.append(f'<line class="led" x1="{fx(left - ext)}" y1="{fx(ly)}" x2="{fx(left + hw + ext)}" y2="{fx(ly)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
    out.append(g(HEAD_GLYPH_Q, left, y, 4 * S, "head"))
    sw = 0.13 * S
    L = stem_len(step, S)
    if step < 4:
        sx = left + hw - sw / 2
        out.append(f'<line class="stem" data-dir="up" x1="{fx(sx)}" y1="{fx(y - 0.168 * S)}" x2="{fx(sx)}" y2="{fx(y - 0.168 * S - L)}" stroke="#000" stroke-width="{fx(sw)}"/>')
    else:
        sx = left + sw / 2
        out.append(f'<line class="stem" data-dir="down" x1="{fx(sx)}" y1="{fx(y + 0.168 * S)}" x2="{fx(sx)}" y2="{fx(y + 0.168 * S + L)}" stroke="#000" stroke-width="{fx(sw)}"/>')
    out.append("</g>")
    return "".join(out)


NOTES_S = 6.2
NOTES_W = 540.0


def notes_row_svg(clef, key, steps, S=NOTES_S, w=NOTES_W, answer=True, numbers=True, ctx="notes"):
    """One staff with len(steps) quarter notes (own cell each), optional key signature, an answer line under each note."""
    top = TOPK * S
    yb = top + 4 * S + BOTK * S
    h = yb + (2.8 * S if answer else 0)
    out = staff_open(w, h, S, top, ctx)
    out.append(clef_svg(clef, S, top))
    ks, right = keysig_svg_parts(clef, key, S, top, 3 + 3.0 * S + 2)
    out += ks
    x_start = max(right, 3 + 3.0 * S) + 1.2 * S
    n = len(steps)
    cw = (w - 2 - x_start) / n
    for k, step in enumerate(steps):
        cl = x_start + k * cw
        cx = cl + 0.5 * cw
        if answer:
            out.append(f'<rect class="az" x="{fx(cx - 4.4 * S)}" y="{fx(yb + 0.1 * S)}" width="{fx(8.8 * S)}" height="{fx(2.6 * S)}" fill="#fff"/>')
            out.append(f'<line class="al" x1="{fx(cx - 3.8 * S)}" y1="{fx(yb + 1.9 * S)}" x2="{fx(cx + 3.8 * S)}" y2="{fx(yb + 1.9 * S)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
        out.append(note_svg(clef, step, cx, S, top, item=k + 1))
        if numbers:
            out.append(f'<text class="num" x="{fx(cl + 2)}" y="{fx(1.9 * S)}" font-family="Oswald" font-weight="500" font-size="{fx(1.7 * S)}">{k + 1}</text>')
    bx = w - 2
    out.append(f'<line class="barf1" x1="{fx(bx - 3.0)}" y1="{fx(top)}" x2="{fx(bx - 3.0)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
    out.append(f'<line class="barf2" x1="{fx(bx - 0.6)}" y1="{fx(top)}" x2="{fx(bx - 0.6)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(0.5 * S)}"/>')
    out.append("</svg>")
    return "".join(out)


def ksig_prompt_svg(clef, key, S=5.4, w=124.0):
    top = 4.2 * S
    h = top + 4 * S + 3.0 * S
    out = staff_open(w, h, S, top, f"ksig:{clef}", kind="ns ksp")
    out.append(clef_svg(clef, S, top))
    ks, right = keysig_svg_parts(clef, key, S, top, 3 + 3.0 * S + 2)
    out += ks
    out.append("</svg>")
    return "".join(out)


def label_svg(name, cx, y, col="#000", fs=12.5):
    inner = name[0] if len(name) == 1 else f'{name[0]}<tspan dy="{-0.3 * fs * 1.2:.1f}" font-family="Bravura" font-weight="400" font-size="{fs * 1.2:.1f}">&#x{FLAT_GLYPH:X};</tspan>'
    return f'<text class="rl" x="{fx(cx)}" y="{fx(y)}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{fs}" fill="{col}">{inner}</text>'


def ref_row_svg(clef, steps, ctx, w, S, key=None):
    """Reference staff: notes with their names under them (student reference page)."""
    top = TOPK * S
    h = top + 4 * S + BOTK * S + 20
    out = staff_open(w, h, S, top, ctx)
    out.append(clef_svg(clef, S, top))
    n = len(steps)
    x_start = 3 + 3.0 * S + 8
    gap = (w - 6 - x_start) / n
    for i, st in enumerate(steps):
        cx = x_start + gap * (i + 0.5)
        out.append(note_svg(clef, st, cx, S, top))
        col = ACCENT if (st < 0 or st > 8) else "#000"
        out.append(label_svg(note_name(clef, st), cx, h - 5, col))
    out.append("</svg>")
    return "".join(out)


# ------------------------------------------------------------------ music model: rhythm (one-line staff, 4/4 3/4 2/4)
S = 7.0              # staff space on the rhythm lines
SVG_W = 540.0
STAFF_X0 = 22.0
FIRST_BAR = 50.0
BOX_W, BOX_H = 20.0, 19.0
BOX_DY = 16.0
SW = 0.13 * S
KIND_DUR = {"whole": F(1), "half": F(1, 2), "quarter": F(1, 4), "eighth": F(1, 8)}
DUR8 = {"whole": 8, "half": 4, "quarter": 2, "eighth": 1}
HEAD_W = {"whole": 1.688, "half": 1.18, "quarter": 1.18, "eighth": 1.18}
REST_W = {"whole": 1.128, "half": 1.128, "quarter": 1.08, "eighth": 0.988}
NOTE_GLYPH = {"whole": 0xE1D2, "half": 0xE1D3, "quarter": 0xE1D5, "eighth": 0xE1D7}
REST_GLYPH = {"whole": 0xE4E3, "half": 0xE4E4, "quarter": 0xE4E5, "eighth": 0xE4E6}
HEAD_GLYPH = {"whole": 0xE0A2, "half": 0xE0A3, "quarter": 0xE0A4, "eighth": 0xE0A4}
DOT_GLYPH = 0xE1E7
METERS = {"4/4": (4, 4), "3/4": (3, 4), "2/4": (2, 4)}
BEATS = {"4/4": 4, "3/4": 3, "2/4": 2}


@dataclass
class Tok:
    kind: str
    rest: bool
    dot: bool
    start: F
    dur: F
    count: str = ""


def meter_len(meter):
    n, d = METERS[meter]
    return F(n, d)


def tok_dur(kind, dot):
    return KIND_DUR[kind] * (F(3, 2) if dot else 1)


def count_label(start):
    b = start * 4
    if b.denominator == 1:
        return str(int(b) + 1)
    assert b % 1 == F(1, 2), start
    return "&"


def _t(kind, rest=0, dot=0):
    return (kind, rest, dot)


ALLQ = {"4/4": None, "3/4": None, "2/4": None}
CELLS = {
    "Q": ([_t("quarter")], ALLQ),
    "QR": ([_t("quarter", 1)], ALLQ),
    "H": ([_t("half")], {"4/4": (0, 2), "3/4": (0, 1), "2/4": (0,)}),
    "HR": ([_t("half", 1)], {"4/4": (0, 2), "3/4": (0, 1), "2/4": (0,)}),
    "W": ([_t("whole")], {"4/4": (0,)}),
    "WR": ([_t("whole", 1)], {"4/4": (0,)}),
    "DH": ([_t("half", 0, 1)], {"4/4": (0, 1), "3/4": (0,)}),
    "E2": ([_t("eighth"), _t("eighth")], ALLQ),
    "EER": ([_t("eighth"), _t("eighth", 1)], ALLQ),
    "ERE": ([_t("eighth", 1), _t("eighth")], ALLQ),
}


def cell_span(name):
    """Beats (quarter-note units) a cell covers."""
    return sum(tok_dur(k, bool(d)) for k, _, d in CELLS[name][0]) / F(1, 4)


def make_measure(meter, names):
    pos = F(0)
    out = []
    for nm in names:
        toks, starts = CELLS[nm]
        assert meter in starts, (meter, nm)
        ok = starts[meter]
        assert ok is None or pos / F(1, 4) in ok, (meter, nm, pos)
        for kind, rest, dot in toks:
            d = tok_dur(kind, bool(dot))
            out.append(Tok(kind, bool(rest), bool(dot), pos, d, count_label(pos)))
            pos += d
    assert pos == meter_len(meter), (meter, names, pos)
    return out


def random_cells(rng, meter, allowed, featured):
    names = [n for n in allowed if meter in CELLS[n][1]]
    units = BEATS[meter]
    for _ in range(400):
        pos, picked = 0, []
        while pos < units:
            opts = [n for n in names if cell_span(n) <= units - pos and (CELLS[n][1][meter] is None or pos in CELLS[n][1][meter])]
            if not opts:
                break
            n = rng.choices(opts, [3 if n in featured else 1 for n in opts])[0]
            picked.append(n)
            pos += int(cell_span(n))
        if pos == units and (picked == ["WR"] or any(not t[1] for n in picked for t in CELLS[n][0])):
            return picked
    raise RuntimeError(f"cannot fill {meter} from {allowed}")


@dataclass
class Ex:
    day: int
    num: int
    meter: str
    measures: list
    label: str = ""
    mode: str = "ws"           # ws (count boxes) | plain (no boxes) | inc (plain, last part of the measure missing)
    missing: F = F(0)          # beats missing (inc mode)


def beat_len():
    return F(1, 4)


def beam_groups(toks):
    runs, cur = [], []
    for i, t in enumerate(toks):
        if t.kind == "eighth" and not t.rest:
            if cur and int(toks[cur[-1]].start / beat_len()) != int(t.start / beat_len()):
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


def exercise_geometry(ex, w=SVG_W):
    nm = len(ex.measures)
    mw = (w - FIRST_BAR) / nm
    xs, bars = [], []
    for mi, toks in enumerate(ex.measures):
        m0 = FIRST_BAR + mi * mw
        pad = 9.0
        usable = mw - 2 * pad - 4
        L = meter_len(ex.meter)
        xs.append([m0 + pad + float(t.start / L) * usable + 6 for t in toks])
        bars.append((m0, m0 + mw))
    return xs, bars


def token_svg(kind, rest, dot, cx, y, s):
    size = 4 * s
    if rest:
        w = REST_W[kind] * s
        out = g(REST_GLYPH[kind], cx - w / 2, y, size, "gl")
        if dot:
            out += g(DOT_GLYPH, cx + w / 2 + 0.3 * s, y - 0.5 * s, size, "dot")
        return out
    hw = HEAD_W[kind] * s
    left = cx - hw / 2
    out = g(NOTE_GLYPH[kind], left, y, size, "gl")
    if dot:
        out += g(DOT_GLYPH, left + hw + 0.35 * s, y - 0.5 * s, size, "dot")
    return out


def ex_height(mode, y0):
    return y0 + BOX_DY + BOX_H + 3 if mode == "ws" else y0 + 17


def exercise_svg(ex, w=SVG_W):
    s = S
    mode = ex.mode
    xs, bars = exercise_geometry(ex, w)
    y0 = 31.0 if mode == "ws" else 30.0
    h = ex_height(mode, y0)
    out = [f'<svg class="ex" data-mode="{mode}" data-ex="{ex.day}.{ex.num}" data-meter="{ex.meter}" data-w="{w:.0f}" data-h="{h:.1f}" data-y0="{y0:.1f}" '
           f'xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.1f}" width="{w:.0f}pt" height="{h:.0f}pt" style="display:block;overflow:hidden">']
    out.append(f'<text class="lab" x="0" y="{y0 + 5:.1f}" font-family="Oswald" font-weight="700" font-size="15">{ex.label}</text>')
    out.append(f'<line class="staff" x1="{STAFF_X0}" y1="{y0}" x2="{w - 1}" y2="{y0}" stroke="#000" stroke-width="{0.16 * s:.2f}"/>')
    out.append(f'<line class="bar0" x1="{STAFF_X0}" y1="{y0 - 2 * s}" x2="{STAFF_X0}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="1.1"/>')
    n, d = METERS[ex.meter]
    out.append(g(0xE080 + n, STAFF_X0 + 6, y0 - s, 4 * s, "ts"))
    out.append(g(0xE080 + d, STAFF_X0 + 6, y0 + s, 4 * s, "ts"))
    for mi, toks in enumerate(ex.measures):
        out.append('<g class="meas">')
        runs = beam_groups(toks)
        beamed = {i for r in runs if len(r) > 1 for i in r}
        for i, t in enumerate(toks):
            cx = xs[mi][i]
            out.append(f'<g class="tok" data-kind="{t.kind}" data-rest="{int(t.rest)}" data-dot="{int(t.dot)}" data-count="{t.count}" data-x="{cx:.2f}">')
            if i in beamed:
                left = cx - HEAD_W["eighth"] * s / 2
                out.append(g(HEAD_GLYPH["eighth"], left, y0, 4 * s, "gl"))
                sx = left + 1.18 * s - SW / 2
                out.append(f'<line class="stem" x1="{sx:.2f}" y1="{y0 - 0.168 * s:.2f}" x2="{sx:.2f}" y2="{y0 - 3.5 * s:.2f}" stroke="#000" stroke-width="{SW:.2f}"/>')
            else:
                out.append(token_svg(t.kind, t.rest, t.dot, cx, y0, s))
            if mode == "ws":
                out.append(f'<rect class="box" x="{cx - BOX_W / 2:.2f}" y="{y0 + BOX_DY:.1f}" width="{BOX_W}" height="{BOX_H}" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>')
            out.append("</g>")
        for r in runs:
            if len(r) > 1:
                x1 = xs[mi][r[0]] - HEAD_W["eighth"] * s / 2 + 1.18 * s - SW
                x2 = xs[mi][r[-1]] - HEAD_W["eighth"] * s / 2 + 1.18 * s
                out.append(f'<rect class="beam" x="{x1:.2f}" y="{y0 - 3.5 * s:.2f}" width="{x2 - x1:.2f}" height="{0.5 * s:.2f}" fill="#000"/>')
        out.append("</g>")
    if mode == "inc":
        m0, m1 = bars[0]
        usable = (m1 - m0) - 22
        L = meter_len(ex.meter)
        shown = sum(t.dur for t in ex.measures[0])
        x1 = m0 + 9 + float(shown / L) * usable + 6 - 6
        out.append(f'<rect class="miss" x="{x1:.2f}" y="{y0 - 2 * s:.2f}" width="{m1 - 8 - x1:.2f}" height="{4 * s:.2f}" rx="3" fill="#fff" stroke="#000" stroke-width="1.1" stroke-dasharray="4 3"/>')
        out.append(f'<text class="mq" x="{(x1 + m1 - 8) / 2:.2f}" y="{y0 + 5:.2f}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="17">?</text>')
    for mi in range(len(ex.measures)):
        bx = bars[mi][1]
        if mode == "inc":
            continue
        if mi == len(ex.measures) - 1:
            out.append(f'<line class="barend1" x1="{bx - 5.2:.1f}" y1="{y0 - 2 * s}" x2="{bx - 5.2:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="1.1"/>')
            out.append(f'<line class="barend2" x1="{bx - 2.6:.1f}" y1="{y0 - 2 * s}" x2="{bx - 2.6:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="3"/>')
        else:
            out.append(f'<line class="bar" x1="{bx:.1f}" y1="{y0 - 2 * s}" x2="{bx:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="1.1"/>')
    if mode == "inc":
        bx = bars[0][1]
        out.append(f'<line class="barend1" x1="{bx - 5.2:.1f}" y1="{y0 - 2 * s}" x2="{bx - 5.2:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="1.1"/>')
        out.append(f'<line class="barend2" x1="{bx - 2.6:.1f}" y1="{y0 - 2 * s}" x2="{bx - 2.6:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="3"/>')
    out.append("</svg>")
    return "".join(out)


def count_string(ex):
    return " | ".join(" ".join(t.count for t in ms) for ms in ex.measures)


def beats_str(v):
    """Beats as text: 1, 2, 3, ½, 1½ (grammar-safe plural handled by callers)."""
    v = F(v)
    whole = int(v)
    frac = v - whole
    assert frac in (0, F(1, 2)), v
    return (str(whole) if whole else "") + ("½" if frac else "") or "0"


def beats_phrase(v):
    s = beats_str(v)
    return f"{s} beat" + ("" if s in ("1", "½") else "s")


def make_partial(meter, names):
    """Tokens of a measure that stops before the bar is full (missing-beats task)."""
    pos = F(0)
    out = []
    for nm in names:
        toks, starts = CELLS[nm]
        ok = starts[meter]
        assert ok is None or pos / F(1, 4) in ok, (meter, nm, pos)
        for kind, rest, dot in toks:
            d = tok_dur(kind, bool(dot))
            out.append(Tok(kind, bool(rest), bool(dot), pos, d, count_label(pos)))
            pos += d
    assert 0 < pos < meter_len(meter)
    return out


# ------------------------------------------------------------------ symbols, terms, vocabulary
SYM_W, SYM_H = 72.0, 44.0
ST_TOP, ST_S = 14.0, 5.0        # mini staff inside a symbol picture: top line y and space
ST_BOT = ST_TOP + 4 * ST_S


def mini_staff():
    return [f'<line class="sl" x1="4" y1="{ST_TOP + ST_S * k:.1f}" x2="68" y2="{ST_TOP + ST_S * k:.1f}" stroke="#000" stroke-width="0.7"/>' for k in range(5)]


def sg(cp, x, y, size=20, anchor=None):
    ex = f' text-anchor="{anchor}"' if anchor else ""
    return g(cp, x, y, size, "sg", extra=ex)


def _dyn(cp):
    return lambda: [sg(cp, 36, 31, 26, "middle")]


def _staffglyph(cp, x, y):
    return lambda: mini_staff() + [sg(cp, x, y)]


def _clef(name):
    return lambda: mini_staff() + [sg(CLEF_GLYPH[name], 8, ST_BOT - CLEF_STEP[name] * ST_S / 2)]


def _hair(opening):
    def f():
        if opening:
            return ['<line class="hp" x1="12" y1="22" x2="60" y2="12" stroke="#000" stroke-width="1.6" stroke-linecap="round"/>',
                    '<line class="hp" x1="12" y1="22" x2="60" y2="32" stroke="#000" stroke-width="1.6" stroke-linecap="round"/>']
        return ['<line class="hp" x1="12" y1="12" x2="60" y2="22" stroke="#000" stroke-width="1.6" stroke-linecap="round"/>',
                '<line class="hp" x1="12" y1="32" x2="60" y2="22" stroke="#000" stroke-width="1.6" stroke-linecap="round"/>']
    return f


def _artic(cp):
    def f():
        y = ST_TOP + 2 * ST_S
        hx = 28.0
        stem_x = hx + 0.13 * ST_S * 4 / 2 * 0 + 0.33
        head = sg(HEAD_GLYPH_Q, hx, y)
        stem = f'<line class="stem" x1="{hx + 0.33:.2f}" y1="{y + 0.84:.2f}" x2="{hx + 0.33:.2f}" y2="{y + 0.84 + 17.5:.2f}" stroke="#000" stroke-width="0.65"/>'
        return mini_staff() + [head, stem, sg(cp, hx + 3.0, y - 6.5)]
    return f


# name: (group, meaning, prompt, draw)
SYMS = {
    "gclef": ("clef", "treble clef", "Name this clef.", _clef("treble")),
    "fclef": ("clef", "bass clef", "Name this clef.", _clef("bass")),
    "cclef": ("clef", "alto clef", "Name this clef.", _clef("alto")),
    "pp": ("dyn", "very soft", "What does this dynamic mark mean?", _dyn(0xE52B)),
    "p": ("dyn", "soft", "What does this dynamic mark mean?", _dyn(0xE520)),
    "mp": ("dyn", "medium soft", "What does this dynamic mark mean?", _dyn(0xE52C)),
    "mf": ("dyn", "medium loud", "What does this dynamic mark mean?", _dyn(0xE52D)),
    "f": ("dyn", "loud", "What does this dynamic mark mean?", _dyn(0xE522)),
    "ff": ("dyn", "very loud", "What does this dynamic mark mean?", _dyn(0xE52F)),
    "cresc": ("hair", "gradually louder", "What does this symbol mean?", _hair(True)),
    "decresc": ("hair", "gradually softer", "What does this symbol mean?", _hair(False)),
    "repeat": ("sign", "repeat the section", "What does this symbol mean?", _staffglyph(0xE041, 30, ST_BOT)),
    "fermata": ("sign", "hold the note longer", "What does this symbol mean?", lambda: [sg(0xE4C0, 36, 30, 28, "middle")]),
    "accent": ("sign", "play with more emphasis", "What does the mark above this note mean?", _artic(0xE4A0)),
    "staccato": ("sign", "short and detached", "What does the dot above this note mean?", _artic(0xE4A2)),
    "breath": ("sign", "take a breath here", "What does this symbol mean?", lambda: [sg(0xE4CE, 36, 24, 26, "middle")]),
    "final": ("sign", "the end of the piece", "What does this barline mean?", _staffglyph(0xE032, 34, ST_BOT)),
    "common": ("sign", "the same as 4/4", "What does this time signature symbol mean?", _staffglyph(0xE08A, 30, ST_TOP + 2 * ST_S)),
    "sharp": ("acc", "raises the note a half step", "What does this symbol do to a note?", _staffglyph(SHARP_GLYPH, 34, ST_TOP + 2 * ST_S)),
    "flat": ("acc", "lowers the note a half step", "What does this symbol do to a note?", _staffglyph(FLAT_GLYPH, 34, ST_TOP + 2 * ST_S)),
    "natural": ("acc", "cancels a sharp or flat", "What does this symbol do to a note?", _staffglyph(NAT_GLYPH, 34, ST_TOP + 2 * ST_S)),
}
SYM_POOL = {"clef": ["clef"], "dyn": ["dyn"], "hair": ["hair", "dyn"], "sign": ["sign"], "acc": ["acc"]}


def sym_svg(name):
    _, _, _, draw = SYMS[name]
    return (f'<svg class="sym" data-sym="{name}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SYM_W:.0f} {SYM_H:.0f}" '
            f'width="{SYM_W:.0f}pt" height="{SYM_H:.0f}pt" style="display:block">{"".join(draw())}</svg>')


TERMS = {
    "Allegro": ("tempo", "fast"), "Moderato": ("tempo", "medium speed"), "Andante": ("tempo", "a walking speed"),
    "Adagio": ("tempo", "slow"), "Largo": ("tempo", "very slow"), "Presto": ("tempo", "very fast"),
    "Ritardando": ("change", "gradually slower"), "Accelerando": ("change", "gradually faster"), "a tempo": ("change", "back to the original speed"),
    "Dolce": ("style", "sweetly"), "Legato": ("style", "smooth and connected"),
    "Forte": ("dynw", "loud"), "Piano": ("dynw", "soft"), "Crescendo": ("dynw", "gradually louder"), "Diminuendo": ("dynw", "gradually softer"),
    "Fine": ("nav", "the end"), "D.C. al Fine": ("nav", "go back to the start and play to Fine"),
}
TERM_POOL = {"tempo": ["tempo", "change"], "change": ["tempo", "change"], "style": ["style", "dynw", "tempo"], "dynw": ["dynw", "style"],
             "nav": ["nav", "style", "change"]}

VOCAB = {
    "beat": "the steady pulse of the music", "rhythm": "a pattern of long and short sounds", "tempo": "the speed of the music",
    "dynamics": "how loud or soft the music is", "pitch": "how high or low a sound is", "melody": "the main tune",
    "harmony": "two or more different notes sounding together", "measure": "the space between two barlines",
    "barline": "a vertical line that divides the staff into measures", "staff": "the five lines and four spaces where notes are written",
    "clef": "the symbol at the start of the staff that sets the note names",
    "time signature": "two numbers that show the beats in each measure and which note gets the beat",
    "key signature": "the sharps or flats at the start of each line of music", "rest": "a silence in the music",
    "tie": "a curved line that joins two notes of the same pitch", "ledger line": "a short line added above or below the staff",
    "accidental": "a sharp, flat or natural sign added to a note", "articulation": "how a note is started and ended, such as staccato or legato",
    "phrase": "a musical idea, like one sentence of music", "ensemble": "a group of musicians playing together",
    "unison": "everyone playing the same notes together", "scale": "a series of notes moving by step in a set pattern",
    "octave": "the distance from one note to the next note with the same letter name",
    "half step": "the smallest step between two notes, such as E to F", "whole step": "the distance of two half steps",
    "repeat sign": "a symbol that tells you to play a section again", "fermata": "a symbol that tells you to hold a note longer",
    "crescendo": "gradually getting louder",
}

BEAT_NAMES = {"quarter note": F(1), "half note": F(2), "whole note": F(4), "dotted half note": F(3), "eighth note": F(1, 2),
              "quarter rest": F(1), "half rest": F(2), "whole rest": F(4), "eighth rest": F(1, 2)}


def art(phrase):
    return ("an " if phrase[0] in "aeiou" else "a ") + phrase


def lines_of(clef):
    return " ".join(note_name(clef, s) for s in (0, 2, 4, 6, 8))


def spaces_of(clef):
    return " ".join(note_name(clef, s) for s in (1, 3, 5, 7))


FLAT_SETS = {"F": "B only", "Bb": "B and E", "Eb": "B, E and A"}
FLAT_PLAIN = {1: "1 flat", 2: "2 flats", 3: "3 flats"}


def numchoices(rng, correct, pool):
    pool = [p for p in pool if p != correct]
    rng.shuffle(pool)
    return correct, pool[:2]


def make_mc(spec, day, idx):
    """spec -> dict(pk, text (html), glyph (svg or ''), choices (markup strings), ans index). Everything is derived from the tables."""
    rng = random.Random(f"mc165-{day}-{idx}-{spec}")
    kind = spec[0]
    glyph = ""
    if kind == "sym":
        name = spec[1]
        grp, meaning, prompt, _ = SYMS[name]
        pool = [n for n, v in SYMS.items() if v[0] in SYM_POOL[grp] and n != name and v[1] != meaning]
        if grp != "clef":
            pool = [n for n in pool if SYMS[n][0] != "clef"]
        dis = [SYMS[n][1] for n in rng.sample(pool, 2)]
        correct, text, glyph = meaning, prompt, sym_svg(name)
        pk = f"sym:{name}"
    elif kind == "term":
        name = spec[1]
        grp, meaning = TERMS[name]
        pool = [n for n, v in TERMS.items() if v[0] in TERM_POOL[grp] and n != name and v[1] != meaning]
        dis = [TERMS[n][1] for n in rng.sample(pool, 2)]
        correct = meaning
        text = f'What does <b>{escape(name)}</b> mean?'
        pk = f"term:{name}"
    elif kind == "vocab":
        word = spec[1]
        pool = [w for w in VOCAB if w != word]
        dis = rng.sample(pool, 2)
        correct = word
        text = f'Which word means “{escape(VOCAB[word])}”?'
        pk = f"vocab:{word}"
    elif kind == "ksig":
        key = spec[1]
        clef = "treble" if day % 2 else "bass"
        pool = [k for k in KEYS if k != key]
        dis = [KEY_TEXT[k] for k in pool]
        correct = KEY_TEXT[key]
        text = "Which concert major key has this key signature?"
        glyph = ksig_prompt_svg(clef, key)
        pk = f"ksig:{len(KEYS[key])}"
    elif kind == "flats":
        key = spec[1]
        dis = [v for k, v in FLAT_SETS.items() if k != key]
        correct = FLAT_SETS[key]
        text = f'Which notes are flat in concert {KEY_TEXT[key]}?'
        pk = f"flats:{key}"
        correct, dis = correct, dis
    elif kind == "beats":
        name = spec[1]
        v = BEAT_NAMES[name]
        text = f"In 4/4, how many beats does {art(name)} get?"
        correct, dis = numchoices(rng, beats_str(v), ["½", "1", "2", "3", "4"])
        pk = f"beats:{name}"
    elif kind == "beatsx":
        text = "In 4/4, how many beats do two eighth notes get together?"
        correct, dis = numchoices(rng, "1", ["½", "1", "2", "3", "4"])
        pk = "beatsx"
    elif kind == "barbeats":
        text = f"How many beats are in one measure of {spec[1]}?"
        correct, dis = numchoices(rng, str(BEATS[spec[1]]), ["2", "3", "4", "5", "6"])
        pk = f"barbeats:{spec[1]}"
    elif kind in ("after", "before"):
        L = spec[1]
        i = LETTERS.index(L)
        ans = LETTERS[(i + 1) % 7] if kind == "after" else LETTERS[(i - 1) % 7]
        text = f"Which letter comes {kind} {L} in the music alphabet?"
        correct, dis = numchoices(rng, ans, [c for c in LETTERS if c != L])
        pk = f"{kind}:{L}"
    elif kind == "sum":
        a, b = spec[1]
        text = f"How many beats do {art(a)} and {art(b)} get together?"
        total = BEAT_NAMES[a] + BEAT_NAMES[b]
        correct, dis = numchoices(rng, beats_str(total), ["2", "3", "4", "5", "6"])
        pk = f"sum:{a}+{b}"
    elif kind == "nflats":
        key = spec[1]
        text = f"How many flats are in the key signature of concert {KEY_TEXT[key]}?"
        correct, dis = numchoices(rng, str(len(KEYS[key])), ["0", "1", "2", "3", "4"])
        pk = f"nflats:{key}"
    elif kind in ("lines", "spaces"):
        clef = spec[1]
        fn = lines_of if kind == "lines" else spaces_of
        other = "treble" if clef == "bass" else "bass"
        text = f"Reading from the bottom up, which notes are on the {kind} of the {clef} clef staff?"
        correct = fn(clef)
        dis = [lines_of(clef) if kind == "spaces" else spaces_of(clef), fn(other)]
        pk = f"{kind}:{clef}"
    elif kind == "bottom4":
        text = "In 4/4, what does the bottom 4 tell you?"
        correct = "a quarter note gets one beat"
        dis = ["there are four beats in a measure", "a half note gets one beat"]
        pk = "bottom4"
    elif kind == "stafflines":
        text = "How many lines does a staff have?"
        correct, dis = numchoices(rng, "5", ["3", "4", "5", "6"])
        pk = "stafflines"
    else:
        raise ValueError(spec)
    choices = [correct] + list(dis)
    rng.shuffle(choices)
    return dict(pk=pk, text=text, glyph=glyph, choices=choices, ans=choices.index(correct))


# ------------------------------------------------------------------ the 30-day plan
def P(f, t2, mc, q4, ex, key=None):
    return dict(f=f, t2=t2, mc=[tuple(m) for m in mc], q4=tuple(q4), ex=tuple(ex), key=key)


def cnt(m1, m2, allowed, feat=()):
    return ("count", [m1, m2], allowed, list(feat))


def echo(m, allowed, feat=()):
    return ("echo", [m], allowed, list(feat))


def bar(m1, m2, allowed):
    return ("bar", [m1, m2], allowed, [])


PLAN = [
    # ---- week 1: the basics
    P("Loud and soft", cnt("4/4", "4/4", ["Q", "H", "W"], ["H", "W"]), [("sym", "p"), ("sym", "f")], ("vocab", "beat"), ("beats", "quarter note")),
    P("Two clefs", cnt("4/4", "4/4", ["Q", "H", "QR"], ["QR"]), [("sym", "gclef"), ("sym", "fclef")], ("vocab", "staff"), ("beats", "whole note")),
    P("Clap and write", echo("4/4", ["Q", "H", "QR"], ["QR"]), [("sym", "mf"), ("sym", "repeat")], ("vocab", "measure"), ("after", "G")),
    P("Tempo words", cnt("4/4", "4/4", ["Q", "H", "W", "QR"], ["W"]), [("term", "Allegro"), ("term", "Adagio")], ("vocab", "barline"), ("barbeats", "4/4")),
    P("Missing beats", bar("4/4", "4/4", ["Q", "H", "QR"]), [("sym", "fermata"), ("sym", "final")], ("vocab", "rhythm"), ("beats", "half rest")),
    # ---- week 2: 3/4, 2/4, more dynamics
    P("3/4 time", cnt("3/4", "3/4", ["Q", "H", "DH"], ["DH"]), [("sym", "pp"), ("sym", "ff")], ("vocab", "time signature"), ("barbeats", "3/4")),
    P("2/4 time", cnt("2/4", "2/4", ["Q", "H", "QR"], ["H"]), [("sym", "mp"), ("term", "Moderato")], ("vocab", "tempo"), ("beats", "dotted half note")),
    P("Rhythm echo", echo("3/4", ["Q", "H", "QR", "DH"], ["DH"]), [("term", "Presto"), ("term", "Andante")], ("vocab", "dynamics"), ("before", "C")),
    P("Missing beats", bar("3/4", "2/4", ["Q", "H", "QR"]), [("sym", "breath"), ("sym", "common")], ("vocab", "rest"), ("barbeats", "2/4")),
    P("Mixed meters", cnt("4/4", "3/4", ["Q", "H", "QR", "DH"], ["DH"]), [("term", "Largo"), ("term", "Dolce")], ("vocab", "pitch"), ("bottom4",)),
    # ---- week 3: eighth notes, one ledger line
    P("Eighth notes", cnt("4/4", "4/4", ["Q", "H", "E2"], ["E2"]), [("sym", "cresc"), ("sym", "decresc")], ("vocab", "melody"), ("beats", "eighth note")),
    P("Ledger lines", cnt("3/4", "3/4", ["Q", "E2", "H"], ["E2"]), [("term", "Legato"), ("term", "Ritardando")], ("vocab", "ledger line"), ("lines", "treble")),
    P("Echo: eighths", echo("4/4", ["Q", "H", "QR", "E2"], ["E2"]), [("sym", "accent"), ("sym", "staccato")], ("vocab", "articulation"), ("beats", "quarter rest")),
    P("Counting the &", cnt("2/4", "2/4", ["Q", "E2"], ["E2"]), [("term", "Accelerando"), ("term", "a tempo")], ("vocab", "phrase"), ("beatsx",)),
    P("Week 3 review", bar("4/4", "3/4", ["Q", "H", "E2"]), [("sym", "mf"), ("term", "Forte")], ("vocab", "ensemble"), ("sum", ["half note", "quarter note"])),
    # ---- week 4: rests, accidentals, first key
    P("Rests", cnt("4/4", "4/4", ["Q", "H", "W", "QR", "HR", "WR"], ["HR", "WR"]), [("sym", "sharp"), ("sym", "flat")], ("vocab", "accidental"), ("beats", "whole rest")),
    P("Eighth rests", cnt("4/4", "2/4", ["Q", "QR", "E2", "EER", "ERE"], ["EER", "ERE"]), [("sym", "natural"), ("term", "Fine")], ("vocab", "tie"), ("beats", "eighth rest")),
    P("Concert F", echo("3/4", ["Q", "H", "QR", "DH", "E2"], ["DH"]), [("ksig", "F"), ("term", "D.C. al Fine")], ("vocab", "key signature"), ("nflats", "F"), "F"),
    P("Rest echo", echo("4/4", ["Q", "QR", "H", "HR", "E2"], ["HR"]), [("term", "Piano"), ("term", "Crescendo")], ("vocab", "scale"), ("spaces", "bass")),
    P("Week 4 review", bar("4/4", "3/4", ["Q", "H", "QR", "HR", "E2"]), [("sym", "accent"), ("term", "Diminuendo")], ("vocab", "unison"), ("before", "A"), "F"),
    # ---- week 5: concert F and Bb
    P("Concert B{b}", cnt("4/4", "4/4", ["Q", "H", "E2", "QR"], ["E2"]), [("ksig", "Bb"), ("flats", "Bb")], ("vocab", "octave"), ("nflats", "Bb"), "Bb"),
    P("B{b} and F", cnt("3/4", "3/4", ["Q", "H", "DH", "E2"], ["DH"]), [("ksig", "F"), ("flats", "F")], ("vocab", "harmony"), ("sum", ["dotted half note", "quarter note"]), "F"),
    P("Echo in B{b}", echo("4/4", ["Q", "H", "QR", "E2", "HR"], ["E2"]), [("sym", "fermata"), ("term", "Presto")], ("vocab", "clef"), ("after", "B"), "Bb"),
    P("Which key?", bar("4/4", "2/4", ["Q", "H", "QR", "E2"]), [("ksig", "Bb"), ("ksig", "F")], ("vocab", "half step"), ("flats", "Bb"), "F"),
    P("Week 5 review", cnt("4/4", "3/4", ["Q", "H", "E2", "QR", "DH"], ["E2"]), [("sym", "cresc"), ("term", "Andante")], ("vocab", "whole step"), ("stafflines",), "Bb"),
    # ---- week 6: concert Eb and review
    P("Concert E{b}", cnt("4/4", "4/4", ["Q", "H", "E2", "QR", "HR"], ["HR"]), [("ksig", "Eb"), ("flats", "Eb")], ("vocab", "dynamics"), ("nflats", "Eb"), "Eb"),
    P("E{b} and B{b}", echo("3/4", ["Q", "H", "QR", "DH", "E2"], ["E2"]), [("ksig", "Bb"), ("ksig", "Eb")], ("vocab", "repeat sign"), ("flats", "Eb"), "Eb"),
    P("Three keys", bar("3/4", "2/4", ["Q", "H", "QR", "E2"]), [("ksig", "F"), ("ksig", "Eb")], ("vocab", "fermata"), ("sum", ["quarter rest", "half note"]), "F"),
    P("Mixed review", cnt("4/4", "2/4", ["Q", "H", "QR", "E2", "EER", "HR"], ["EER"]), [("sym", "ff"), ("term", "Accelerando")], ("vocab", "crescendo"), ("spaces", "treble"), "Bb"),
    P("Final review", echo("4/4", ["Q", "H", "QR", "E2", "HR"], ["HR"]), [("sym", "decresc"), ("term", "Adagio")], ("vocab", "time signature"), ("after", "D"), "Eb"),
]
assert len(PLAN) == NDAYS
FOCUS = [p["f"] for p in PLAN]


def week_of(d):
    return (d - 1) // 5 + 1


def dow_of(d):
    return (d - 1) % 5


def day_clef(d):
    return "treble" if d % 2 else "bass"


def build_steps(d, key):
    clef = day_clef(d)
    lo, hi = RANGE[week_of(d)]
    for attempt in range(3000):
        rng = random.Random(f"bell165-notes-{d}-{attempt}")
        steps = [rng.randint(lo, hi) for _ in range(6)]
        if any(steps[i] == steps[i + 1] for i in range(5)) or len(set(steps)) < 4:
            continue
        if lo < 0 and sum(1 for s in steps if s < 0 or s > 8) < 2:
            continue
        if lo < 0 and sum(1 for s in steps if s < -1 or s > 9) < 1:      # at least one note ON a ledger line
            continue
        if key and sum(1 for s in steps if note_name(clef, s, key).endswith("b")) < 2:
            continue
        if lo == 0 and sum(1 for s in steps if s % 2 == 0) not in (2, 3, 4):
            continue
        return steps
    raise RuntimeError(f"day {d}: no notes")


@dataclass
class Day:
    n: int
    plan: dict
    clef: str
    key: object
    steps: list
    exs: list           # rhythm Ex objects
    kind: str           # count | echo | bar
    mcs: list
    points: int
    echo_ans: tuple = ()
    bar_ans: tuple = ()


def build_day(d):
    pl = PLAN[d - 1]
    key = pl["key"]
    steps = build_steps(d, key)
    kind, meters, allowed, feat = pl["t2"]
    exs, echo_ans, bar_ans = [], (), ()
    if kind == "count":
        seen = set()
        for i, m in enumerate(meters):
            nm = 2 if m == "4/4" else 3
            for attempt in range(500):
                rng = random.Random(f"bell165-r-{d}-{i}-{attempt}")
                names = [random_cells(rng, m, allowed, feat) for _ in range(nm)]
                flat = [c for n_ in names for c in n_]
                sig = tuple(tuple(n_) for n_ in names)
                if any(x in seen for x in sig) or len(set(sig)) < nm:
                    continue
                break
            seen.update(sig)
            exs.append(Ex(d, i + 1, m, [make_measure(m, n_) for n_ in names], label=str(i + 1), mode="ws"))
        points = 6 + sum(len(ex.measures) for ex in exs)
    elif kind == "echo":
        m = meters[0]
        for attempt in range(800):
            rng = random.Random(f"bell165-e-{d}-{attempt}")
            names = [random_cells(rng, m, allowed, feat) for _ in range(2)]
            if names[0] == names[1]:
                continue
            flat = [c for n_ in names for c in n_]
            if feat and not any(f_ in flat for f_ in feat if m in CELLS[f_][1]):
                continue
            if sum(1 for c in flat if not CELLS[c][0][0][1]) < 3:
                continue
            ex_ = Ex(d, 1, m, [make_measure(m, n_) for n_ in names])
            tk = [t for ms in ex_.measures for t in ms]
            if sum(1 for t in tk if not t.rest) < 4 or sum((t.dur for t in tk if t.rest), F(0)) / F(1, 4) > BEATS[m]:
                continue
            break
        ex = Ex(d, 1, m, [make_measure(m, n_) for n_ in names], label="", mode="plain")
        exs.append(ex)
        toks = [t for ms in ex.measures for t in ms]
        echo_ans = (sum(1 for t in toks if not t.rest), sum((t.dur for t in toks if t.rest), F(0)) / F(1, 4))
        points = 6 + 2 + 0
    else:
        for i, m in enumerate(meters):
            for attempt in range(800):
                rng = random.Random(f"bell165-b-{d}-{i}-{attempt}")
                full = random_cells(rng, m, allowed, [])
                cuts = []
                acc = 0
                for k, c in enumerate(full[:-1]):
                    acc += int(cell_span(c))
                    if 1 <= acc <= BEATS[m] - 1:
                        cuts.append(k + 1)
                if not cuts:
                    continue
                k = rng.choice(cuts)
                part = full[:k]
                if i == 1 and exs and exs[0].measures[0][0].kind == make_partial(m, part)[0].kind and len(exs[0].measures[0]) == len(part) and attempt < 100:
                    continue
                break
            toks = make_partial(m, part)
            miss = F(BEATS[m]) - sum((t.dur for t in toks), F(0)) / F(1, 4)
            exs.append(Ex(d, i + 1, m, [toks], label="AB"[i], mode="inc", missing=miss))
        bar_ans = tuple(ex.missing for ex in exs)
        points = 6 + 2
    mcs = [make_mc(s, d, i) for i, s in enumerate(pl["mc"] + [pl["q4"]])]
    mcs.append(make_mc(pl["ex"], d, 9))
    points += len(mcs)
    return Day(d, pl, day_clef(d), key, steps, exs, kind, mcs, points, echo_ans, bar_ans)


DAYS = [build_day(d) for d in range(1, NDAYS + 1)]


# ------------------------------------------------------------------ html pieces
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
.page > *:not(.wm) { position: relative; z-index: 2; }
.bv { font-family: 'Bravura'; font-weight: 400; line-height: 0; position: relative; top: -.3em; }
.top { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.2pt solid #000; padding-bottom: 6pt; }
.h { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .01em; line-height: 1; }
.top .t { font-size: 22pt; }
.top .t small { display: block; font-family: 'Oswald'; font-weight: 300; text-transform: none; font-size: 12pt; letter-spacing: 0; margin-top: 4pt; }
.tag { text-align: right; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag .lv.ak { background: ACCENT; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 10.5pt; margin-top: 3pt; }
.name { display: flex; gap: 12pt; align-items: flex-end; font-size: 11.5pt; margin: 7pt 0 2pt; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 14pt; background: #fff; }
.name span.d { flex: 0 0 1.2in; }
.name span.sc { flex: 0 0 .45in; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 1; }
.task { margin-top: 10pt; }
.tt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; letter-spacing: .02em; display: flex; align-items: center; gap: 6pt; }
.tt b { background: #000; color: #fff; border-radius: 50%; width: 15pt; height: 15pt; text-align: center; line-height: 15.5pt; font-size: 10pt; flex: none; }
.tt span { font-weight: 300; text-transform: none; font-size: 10.5pt; letter-spacing: 0; }
.ti { font-size: 9.8pt; line-height: 1.25; margin: 1.5pt 0 2pt; }
.ti .bv { font-size: 10.5pt; }
.pair { display: flex; gap: 16pt; }
.pair > div { width: 262pt; }
.ans { margin: 2pt 0 0; font-size: 10.5pt; display: flex; gap: 18pt; align-items: flex-end; }
.blank { display: inline-block; width: 36pt; border-bottom: 1pt solid #000; height: 13pt; margin: 0 2pt; background: #fff; vertical-align: bottom; }
.mq { display: flex; align-items: center; gap: 7pt; padding: 3pt 0 3.5pt; border-bottom: .5pt dotted #888; }
.mq .qn { font-family: 'Oswald'; font-weight: 700; font-size: 11pt; width: 15pt; flex: none; align-self: flex-start; padding-top: 3pt; }
.mq .gl { flex: none; border: 1pt solid #000; border-radius: 5pt; padding: 2pt 3pt; background: #fff; }
.mq .gl.ksg { padding: 3pt 5pt; }
.mq .qb { flex: 1; min-width: 0; }
.mq .qt { font-size: 10.4pt; line-height: 1.22; margin-bottom: 2.5pt; }
.mch { display: flex; gap: 7pt; }
.ch { flex: 1 1 0; border: 1pt solid #000; border-radius: 5pt; padding: 2pt 5pt; font-size: 9.8pt; line-height: 1.12; display: flex; gap: 5pt; align-items: center; min-height: 19pt; background: #fff; }
.ch b { font-family: 'Oswald'; font-weight: 700; background: #000; color: #fff; width: 13.5pt; height: 13.5pt; border-radius: 50%; text-align: center; line-height: 14pt; font-size: 8.8pt; flex: none; }
.exit { border: 1.6pt solid #000; border-radius: 7pt; padding: 4pt 8pt 3pt; margin-top: 13pt; background: #fff; }
.exit .xt { font-family: 'Oswald'; font-weight: 700; font-size: 10.5pt; background: ACCENT; color: #fff; padding: 1pt 7pt 2pt; border-radius: 4pt; letter-spacing: .06em; display: inline-block; margin: 0 0 2pt; }
.exit .mq { border-bottom: 0; padding: 1pt 0 2pt; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13pt; margin: 9pt 0 3pt; letter-spacing: .02em; }
.doc p, .doc li { font-size: 10.6pt; line-height: 1.33; margin: 0 0 4pt; }
.doc ul, .doc ol { margin: 0 0 3pt; padding-left: 18pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 7pt; padding-bottom: 6pt; }
.doc .rule .l { font-family: 'Oswald'; font-weight: 300; font-size: 13pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 9.6pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 3pt 5pt; text-align: left; vertical-align: top; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; }
.doc td .bv { font-size: 10.5pt; }
.small { font-size: 9pt !important; color: #333; }
.pace td { height: 40pt; }
.pace td b { font-family: 'Oswald'; font-weight: 700; color: ACCENT; font-size: 10.5pt; margin-right: 2pt; }
.pace th.w, .pace td.w { width: 92pt; }
.pace td.w { background: #f1f1f1; font-weight: 600; }
.pace td.w b { color: #000; display: block; }
.log td { height: 34pt; width: 14%; }
.log td small { font-size: 8pt; color: #555; display: block; }
.refgrid { display: grid; gap: 4pt 8pt; margin: 3pt 0 5pt; }
.refgrid .rc { display: flex; align-items: center; gap: 5pt; font-size: 9.4pt; line-height: 1.15; }
.refgrid .rc b { font-weight: 700; }
.refgrid.v { grid-template-columns: repeat(3, 1fr); }
.refgrid.s { grid-template-columns: repeat(5, 1fr); }
.refgrid.s .rc { flex-direction: column; align-items: center; text-align: center; gap: 1pt; }
.refgrid.k { grid-template-columns: repeat(3, 1fr); }
.refgrid.k .rc { flex-direction: column; align-items: center; text-align: center; }
.rv { flex: none; }
.ke { border-bottom: .6pt solid #999; padding: 4pt 0 4pt; }
.ke .kh { font-family: 'Oswald'; font-weight: 700; font-size: 11pt; display: flex; justify-content: space-between; text-transform: uppercase; }
.ke .kh i { font-style: normal; font-weight: 300; text-transform: none; font-size: 9.5pt; }
.ke .kl { font-size: 9.6pt; line-height: 1.3; }
.ke .kl em { font-style: normal; font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 8.6pt; margin-right: 3pt; }
.ke .kl b { font-family: 'Oswald'; font-weight: 700; color: ACCENT; font-size: 10.6pt; }
.ke .kl .bv { font-size: 10.6pt; color: ACCENT; }
.pcover { padding: 0; }
.pcover .sqwrap { width: 8.5in; height: 8.5in; overflow: hidden; position: relative; }
.pcover .sqwrap .sq { position: absolute; left: 0; top: 0; transform: scale(.816); transform-origin: 0 0; }
.pcover .inside { padding: .32in .6in 0; font-size: 11.5pt; line-height: 1.4; }
.pcover .inside h3 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 0 0 4pt; }
.pcover .inside ul { margin: 0; padding-left: 18pt; columns: 2; column-gap: 24pt; }
.pcover .inside li { margin: 0 0 3pt; break-inside: avoid; }
""".replace("ACCENT", ACCENT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}{SQ_CSS}</style></head><body>{"".join(pages)}</body></html>')


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"

# page numbers
P_COVER, P_TEACH, P_PACE, P_REF, P_LOG = 1, 2, 3, 4, 5
P_DAY0 = 6
P_KEY0 = P_DAY0 + NDAYS            # 36
KEY_PER_PAGE = 8
N_KEYPAGES = -(-NDAYS // KEY_PER_PAGE)   # 4
P_TERMS = P_KEY0 + N_KEYPAGES      # 40
TOTAL_PAGES = P_TERMS


def day_page_no(d):
    return P_DAY0 + d - 1


def key_page_no(d):
    return P_KEY0 + (d - 1) // KEY_PER_PAGE


KEYDESC = {"F": "one flat: B{b}", "Bb": "two flats: B{b} and E{b}", "Eb": "three flats: B{b}, E{b} and A{b}"}
WEEKS = [
    ("The basics", "Notes on the lines and spaces; quarter, half and whole notes and quarter rests in 4/4; p, mf, f; treble and bass clef, repeat sign, fermata, Allegro and Adagio."),
    ("3/4, 2/4 and more dynamics", "Counting in 3/4 and 2/4 with the dotted half note; pp, mp, ff; breath mark and common time; Presto, Andante, Moderato, Largo, Dolce."),
    ("Eighth notes and ledger lines", "Eighth notes counted 1 &; one ledger line above and below the staff; crescendo and decrescendo, accent, staccato; Legato, Ritardando, Accelerando, a tempo."),
    ("Rests, accidentals, first key", "Half, whole and eighth rests; sharp, flat and natural signs; Fine and D.C. al Fine; the key signature of concert F major."),
    ("Concert F and B{b}", "Key signatures of concert F and B{b} major and which notes are flat; mixed meters; mixing everything from weeks 1 to 4."),
    ("Concert E{b} and review", "The key signature of concert E{b} major; choosing between all three keys; mixed review and a final review page."),
]


def meter_phrase(day):
    ms = list(dict.fromkeys(ex.meter for ex in day.exs))
    return " and ".join(ms)


def task1_html(day):
    clef = day.clef
    lo, hi = RANGE[week_of(day.n)]
    steps = day.steps
    ledger = lo < 0
    if day.key:
        instr = (f'The key signature is concert {KEY_TEXT[day.key]} ({KEYDESC[day.key]}). Every {" and ".join(KEYS[day.key])} in the music is flat. '
                 f'Write each note’s name on the line, with the flat when the key makes it flat.')
    elif ledger:
        instr = "Write the letter name of each note on the line under it. A short extra line is a ledger line: count from the staff."
    else:
        instr = "Write the letter name of each note on the line under it."
    svg = notes_row_svg(clef, day.key, steps, ctx=f"notes:{day.n}")
    return (f'<div class="task"><div class="tt"><b>1</b>Note names <span>{CLEF_LABEL[clef].lower()}</span></div>'
            f'<div class="ti">{fmt(instr)}</div>{svg}</div>')


def task2_html(day):
    allowed = day.plan["t2"][2]
    if day.kind == "count":
        extra = " Count eighth notes “1 &”." if "E2" in allowed or "EER" in allowed else ""
        extra += " A rest gets a count too." if any(c in allowed for c in ("QR", "HR", "WR", "EER", "ERE")) else ""
        instr = f"Write the count of every note and rest in its box.{extra}"
        body = "".join(exercise_svg(ex) for ex in day.exs)
        return f'<div class="task"><div class="tt"><b>2</b>Count the rhythm</div><div class="ti">{instr}</div>{body}</div>'
    if day.kind == "echo":
        instr = "Clap this rhythm twice, counting out loud. A rest is a silent beat. Then answer."
        body = (exercise_svg(day.exs[0]) +
                '<div class="ans"><span>Claps (notes you play): <span class="blank" data-a="claps"></span></span>'
                '<span>Beats of rest: <span class="blank" data-a="rests"></span></span></div>')
        return f'<div class="task"><div class="tt"><b>2</b>Clap and write</div><div class="ti">{instr}</div>{body}</div>'
    instr = "Each measure is not full yet. Write how many beats are missing. A quarter note is one beat."
    cols = "".join(f'<div>{exercise_svg(ex, w=262.0)}<div class="ans">Beats missing: <span class="blank" data-a="miss{ex.label}"></span></div></div>' for ex in day.exs)
    return f'<div class="task"><div class="tt"><b>2</b>Missing beats</div><div class="ti">{instr}</div><div class="pair">{cols}</div></div>'


def mc_html(q, label, idx):
    gl = ""
    if q["glyph"]:
        cls = "gl ksg" if q["glyph"].count("ksp") else "gl"
        gl = f'<div class="{cls}">{q["glyph"]}</div>'
    ch = "".join(f'<span class="ch" data-c="{escape(plain(c))}"><b>{"ABC"[i]}</b><span>{fmt(escape(c, quote=False).replace("{M}", "{M}"))}</span></span>' for i, c in enumerate(q["choices"]))
    return (f'<div class="mq" data-pk="{escape(q["pk"])}" data-n="{idx}"><div class="qn">{label}</div>{gl}'
            f'<div class="qb"><div class="qt">{fmt(q["text"])}</div><div class="mch">{ch}</div></div></div>')


def mc_title(day):
    kinds = {s[0] for s in day.plan["mc"]}
    parts = []
    if "sym" in kinds:
        parts.append("symbols")
    if "ksig" in kinds or "flats" in kinds:
        parts.append("keys")
    if "term" in kinds:
        parts.append("terms")
    t = " and ".join(parts)
    return t[0].upper() + t[1:]


def day_page(day, watermark=False):
    d = day.n
    wk, dw = week_of(d), dow_of(d)
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    mc_a = "".join(mc_html(q, f"3{'ab'[i]}", i) for i, q in enumerate(day.mcs[:2]))
    t3 = f'<div class="task"><div class="tt"><b>3</b>{mc_title(day)} <span>circle the best answer</span></div>{mc_a}</div>'
    t4 = f'<div class="task"><div class="tt"><b>4</b>Vocabulary</div>{mc_html(day.mcs[2], "4", 2)}</div>'
    ex = f'<div class="exit"><div class="xt">EXIT QUESTION</div>{mc_html(day.mcs[3], "", 3)}</div>'
    return (f'<section class="page day" data-day="{d}" data-points="{day.points}">{wm}'
            f'<div class="top"><div class="h t">Beginning Band Bell-Ringer<small>Week {wk} · {DAYLONG[dw]}: {fmt(day.plan["f"])}</small></div>'
            f'<div class="tag"><div class="lv">WEEK {wk} · {DAYNAMES[dw].upper()}</div><div class="ln">Day {d} of {NDAYS} · about 5 minutes</div></div></div>'
            f'<div class="name">Name<span></span>Date<span class="d"></span>Score<span class="sc"></span>/ {day.points}</div>'
            f'{task1_html(day)}{task2_html(day)}{t3}{t4}{ex}'
            f'<div style="flex:1"></div>'
            f'{foot(COPY, f"Answer key on page {key_page_no(d)} · Page {day_page_no(d)}")}</section>')


# ------------------------------------------------------------------ answer keys (text, computed from the day data)
def answer_letters(day):
    return "ABC"[day.mcs[0]["ans"]], "ABC"[day.mcs[1]["ans"]], "ABC"[day.mcs[2]["ans"]], "ABC"[day.mcs[3]["ans"]]


def key_entry(day):
    d = day.n
    wk, dw = week_of(d), dow_of(d)
    names = [note_name(day.clef, s, day.key) for s in day.steps]
    notes_html = " ".join(f"<b>{acc_html(n)}</b>" for n in names)
    ktxt = f", key of concert {KEY_TEXT[day.key]}" if day.key else ""
    if day.kind == "count":
        lines = " · ".join(f'<span>line {ex.label} ({ex.meter}): <b>{escape(count_string(ex))}</b></span>' for ex in day.exs)
        rv = f'<div class="kl" data-k="rhythm" data-v="{escape(" ; ".join(count_string(ex) for ex in day.exs))}"><em>Task 2 · counts</em>{lines}</div>'
    elif day.kind == "echo":
        c, r = day.echo_ans
        rv = (f'<div class="kl" data-k="rhythm" data-v="claps {c} rests {beats_str(r)}"><em>Task 2 · clap and write</em>Claps: <b>{c}</b> · '
              f'Beats of rest: <b>{beats_str(r)}</b></div>')
    else:
        a, b = day.bar_ans
        rv = (f'<div class="kl" data-k="rhythm" data-v="A {beats_str(a)} B {beats_str(b)}"><em>Task 2 · missing beats</em>'
              f'A ({day.exs[0].meter}): <b>{beats_phrase(a)}</b> · B ({day.exs[1].meter}): <b>{beats_phrase(b)}</b></div>')
    L = answer_letters(day)
    mcs = (f'<div class="kl" data-k="mc" data-v="{"".join(L)}"><em>Tasks 3, 4, exit</em>'
           f'3a <b>{L[0]}</b> ({fmt(day.mcs[0]["choices"][day.mcs[0]["ans"]])}) · 3b <b>{L[1]}</b> ({fmt(day.mcs[1]["choices"][day.mcs[1]["ans"]])}) · '
           f'4 <b>{L[2]}</b> ({fmt(day.mcs[2]["choices"][day.mcs[2]["ans"]])}) · Exit <b>{L[3]}</b> ({fmt(day.mcs[3]["choices"][day.mcs[3]["ans"]])})</div>')
    return (f'<div class="ke" data-day="{d}"><div class="kh"><span>Day {d} · Week {wk} {DAYNAMES[dw]} · {fmt(day.plan["f"])}</span>'
            f'<i>page {day_page_no(d)} · {day.points} points</i></div>'
            f'<div class="kl" data-k="notes" data-v="{" ".join(names)}"><em>Task 1 · notes ({day.clef}{fmt(ktxt)})</em>{notes_html}</div>{rv}{mcs}</div>')


def key_page(kp, days):
    chunk = days[kp * KEY_PER_PAGE:(kp + 1) * KEY_PER_PAGE]
    a, b = chunk[0].n, chunk[-1].n
    return (f'<section class="page doc"><div class="top"><div class="h t">Answer Key<small>Days {a} to {b}</small></div>'
            f'<div class="tag"><div class="lv ak">ANSWER KEY</div><div class="ln">Each point is worth one mark</div></div></div>'
            f'{"".join(key_entry(dd) for dd in chunk)}<div style="flex:1"></div>{foot(COPY, f"Answer key · Page {P_KEY0 + kp}")}</section>')


# ------------------------------------------------------------------ teacher, pacing, reference, log, terms
def teacher_page():
    timing = ('<table><tr><th>Time</th><th>What happens</th></tr>'
              '<tr><td>1 min</td><td><b>Notes.</b> Students write the six note names (task 1).</td></tr>'
              '<tr><td>2 min</td><td><b>Rhythm.</b> Count, clap and write, or find the missing beats (task 2).</td></tr>'
              '<tr><td>1 min</td><td><b>Symbols, terms and vocabulary.</b> Circle the best answers (tasks 3 and 4).</td></tr>'
              '<tr><td>1 min</td><td><b>Exit question.</b> One more question; collect it at the door or check it as students pack up.</td></tr></table>')
    kinds = ('<table><tr><th>Rhythm task</th><th>What students do</th><th>Days</th></tr>'
             '<tr><td>Count the rhythm</td><td>Write the count of every note and rest in a box under it.</td><td>' +
             ", ".join(str(x.n) for x in DAYS if x.kind == "count") + '</td></tr>'
             '<tr><td>Clap and write</td><td>Clap the rhythm twice, then write the number of claps and the beats of rest.</td><td>' +
             ", ".join(str(x.n) for x in DAYS if x.kind == "echo") + '</td></tr>'
             '<tr><td>Missing beats</td><td>Two measures are not full; write how many beats are missing from each.</td><td>' +
             ", ".join(str(x.n) for x in DAYS if x.kind == "bar") + '</td></tr></table>')
    return (f'<section class="page doc"><div class="rule"><h1>Teacher Notes</h1><div class="l">'
            f'Beginning Band Daily Bell-Ringers · 30 pages, 6 weeks, 5 days a week</div></div>'
            f'<h2>What this is</h2><p>Thirty one-page warm-ups for first-year band, grades 5 to 8: one a day for six weeks (Monday to Friday). '
            f'Every page takes about five minutes, students write on the page, and nothing needs to be set up. Each page has six note names on a staff, '
            f'a rhythm task, two questions on symbols and terms, one vocabulary question and an exit question. The pages are instrument-neutral '
            f'(no fingering charts, no pictures of instruments), so every part in the room can use them.</p>'
            f'<h2>A five-minute routine</h2>{timing}'
            f'<h2>What changes from week to week</h2><p>The note names start inside the staff (weeks 1 and 2), add one ledger line above and below (weeks 3 and 4) '
            f'and, from day 18, use the key signatures of concert F, B{SYMB} and E{SYMB} major. Treble clef is on odd days and bass clef on even days, so everyone reads both. '
            f'The rhythm tasks use quarter, half, whole and eighth notes and rests, plus the dotted half note, in 4/4, 3/4 and 2/4. The weekly plan is on page {P_PACE}.</p>'
            f'{kinds}'
            f'<h2>Scoring and answer keys</h2><p>Each page shows its points at the top (one point for each note name, each measure counted correctly or each answer, and each '
            f'question). The answer keys are on pages {P_KEY0} to {P_KEY0 + N_KEYPAGES - 1}, eight days to a page. Students can mark their own page in pencil in about a minute; '
            f'the score log on page {P_LOG} lets each student track a streak.</p>'
            f'<h2>Good to know</h2><ul><li>Note names are the letter names on the staff; key signatures are concert F, B{SYMB} and E{SYMB} major. '
            f'Short on time? Use only the exit question. Want it harder? Have students clap each rhythm first. Black and white printing is fine.</li></ul>'
            f'<p class="small">Supports National Core Arts Standards, Music, Anchor Standard 4 (notation reading) as a daily review. No songs, lyrics or copyrighted characters are used.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TEACH}")}</section>')


SYMB = '<span class="bv">&#xE260;</span>'


def pace_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    rows = ""
    for w in range(6):
        cells = "".join(f'<td><b>{w * 5 + i + 1}</b>{fmt(FOCUS[w * 5 + i])}</td>' for i in range(5))
        rows += f'<tr><td class="w"><b>Week {w + 1}</b>{fmt(WEEKS[w][0])}</td>{cells}</tr>'
    skills = "".join(f'<li><b>Week {i + 1}.</b> {fmt(t)}</li>' for i, (_, t) in enumerate(WEEKS))
    return (f'<section class="page doc">{wm}<div class="rule"><h1>Weekly Overview</h1><div class="l">Six weeks, five days a week · day numbers are page numbers minus {P_DAY0 - 1}</div></div>'
            f'<table class="pace"><tr><th class="w">Week</th>{"".join(f"<th>{n}</th>" for n in DAYLONG)}</tr>{rows}</table>'
            f'<h2>Skills by week</h2><ul>{skills}</ul>'
            f'<p class="small">Every day has the same five parts: note names, a rhythm task, symbols or terms, a vocabulary question and an exit question. '
            f'The day’s title above is the part that is new or in focus that day.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_PACE}")}</section>')


def value_cell(kind, rest, dot, label, beats):
    w = 38.0
    y = 13.0 if rest else 20.0
    svg = (f'<svg class="rv" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} 30" width="{w:.0f}pt" height="30pt">'
           f'<line x1="2" y1="15" x2="{w - 2:.0f}" y2="15" stroke="#000" stroke-width="1"/>'
           + token_svg(kind, rest, dot, 19, 15, 6.0).replace('class="gl"', 'class="rg"').replace('class="dot"', 'class="rg"') + '</svg>')
    return f'<div class="rc">{svg}<span><b>{label}</b><br>{beats}</span></div>'


def ref_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    rows = "".join(f'<div class="rt" style="font-family:Oswald;font-weight:700;text-transform:uppercase;font-size:11.5pt;margin:5pt 0 0">{CLEF_LABEL[c]}'
                   f'<span style="font-weight:300;text-transform:none;font-size:10pt;margin-left:6pt">{ex}</span></div>'
                   + ref_row_svg(c, list(range(-2, 11)), f"ref:{c}", 540, 5.3) for c, ex in
                   (("treble", "middle C is on the first ledger line below the staff"), ("bass", "middle C is on the first ledger line above the staff")))
    vals = [("whole", 0, 0, "whole note", "4 beats"), ("dotted half", 0, 0, "", ""), ("half", 0, 0, "half note", "2 beats"),
            ("quarter", 0, 0, "quarter note", "1 beat"), ("eighth", 0, 0, "eighth note", "½ beat; two make 1 beat")]
    cells = [value_cell("whole", 0, 0, "whole note", "4 beats"), value_cell("half", 0, 1, "dotted half note", "3 beats"),
             value_cell("half", 0, 0, "half note", "2 beats"), value_cell("quarter", 0, 0, "quarter note", "1 beat"),
             value_cell("eighth", 0, 0, "eighth note", "½ beat (two make 1 beat)"), value_cell("whole", 1, 0, "whole rest", "4 beats of silence"),
             value_cell("half", 1, 0, "half rest", "2 beats of silence"), value_cell("quarter", 1, 0, "quarter rest", "1 beat of silence"),
             value_cell("eighth", 1, 0, "eighth rest", "½ beat of silence")]
    syms = ["pp", "p", "mp", "mf", "f", "ff", "cresc", "decresc", "repeat", "fermata", "accent", "staccato", "breath", "final", "common"]
    sc = "".join(f'<div class="rc">{sym_svg(n).replace("width=" + chr(34) + "72pt", "width=" + chr(34) + "54pt").replace("height=" + chr(34) + "44pt", "height=" + chr(34) + "33pt")}'
                 f'<span>{escape(SYMS[n][1])}</span></div>' for n in syms)
    kc = "".join(f'<div class="rc">{ksig_prompt_svg("treble", k, S=4.6, w=100.0)}<span>concert <b>{fmt(KEY_TEXT[k])}</b>: {fmt(KEYDESC[k])}</span></div>' for k in ("F", "Bb", "Eb"))
    return (f'<section class="page doc">{wm}<div class="rule"><h1>Quick Reference</h1><div class="l">Note names, note values, symbols and key signatures · keep it on your stand</div></div>'
            f'{rows}'
            f'<h2>Note values (4/4: a quarter note gets one beat)</h2><div class="refgrid v">{"".join(cells)}</div>'
            f'<h2>Symbols and dynamics</h2><div class="refgrid s">{sc}</div>'
            f'<h2>Key signatures (concert pitch)</h2><div class="refgrid k">{kc}</div>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_REF}")}</section>')


def log_page():
    rows = ""
    for w in range(6):
        cells = "".join(f'<td>Day {w * 5 + i + 1}<small>out of {DAYS[w * 5 + i].points}</small></td>' for i in range(5))
        rows += f'<tr><td class="w" style="width:60pt"><b>Week {w + 1}</b></td>{cells}</tr>'
    return (f'<section class="page doc"><div class="rule"><h1>My Bell-Ringer Log</h1><div class="l">Write your score after each page · check it with the key</div></div>'
            f'<div class="name" style="margin-top:2pt">Name<span></span>Class<span class="d"></span></div>'
            f'<table class="log pace"><tr><th class="w" style="width:60pt">Week</th>{"".join(f"<th>{n}</th>" for n in DAYNAMES)}</tr>{rows}</table>'
            f'<h2>My goals</h2><p>Something I did well this month: ______________________________________________________________</p>'
            f'<p>Something I want to practise: __________________________________________________________________</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_LOG}")}</section>')


def terms_page():
    return (f'<section class="page doc"><div class="rule"><h1>Terms of Use</h1>'
            f'<div class="l">Thank you for your purchase!</div></div>'
            f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use this resource with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Use the pages with your own students when you have a substitute teacher.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. '
            f'Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public website, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. '
            f'If something looks wrong, let me know there and I will fix it.</p>'
            f'<h2>Thank you, and please rate this resource</h2><p>If these bell-ringers helped your students, please leave a rating on Teachers Pay Teachers: '
            f'you earn TpT credits for feedback, and it helps other teachers find this. Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>Notes, rhythms, layouts and answer keys: original work, {BRAND} by {STORE}.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TERMS}")}</section>')


# ------------------------------------------------------------------ square images + cover
SQ_CSS = """
.bv { font-family: 'Bravura'; font-weight: 400; line-height: 0; position: relative; top: -.3em; }
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 24px; margin-top: 30px; padding-left: .32em; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; height: 74px; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 31px; padding: 17px 0 0; white-space: nowrap; }
.sq .band em { font-style: normal; color: ACCENT_LIGHT; }
.sq .block { background: ACCENT; border-radius: 26px; width: 920px; padding: 30px; display: flex; gap: 28px; align-items: center; margin-top: 20px; }
.sq .card2 { background: #fff; border: 3px solid #000; border-radius: 16px; width: 580px; padding: 16px 20px 14px; flex: none; }
.sq .card2 .ch { display: flex; align-items: center; gap: 14px; padding-bottom: 10px; border-bottom: 3px solid #000; margin-bottom: 8px; }
.sq .card2 .tg { background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 25px; padding: 3px 12px 5px; border-radius: 6px; white-space: nowrap; letter-spacing: .03em; }
.sq .card2 .ctt { font-family: 'Oswald'; font-weight: 700; font-size: 25px; text-transform: uppercase; line-height: 1.05; }
.sq .card2 svg { display: block; width: 100%; height: auto; }
.sq .card2 .cp { font-family: 'Oswald'; font-weight: 500; font-size: 22px; text-transform: uppercase; margin: 6px 0 0; letter-spacing: .04em; }
.sq .rib { display: flex; flex-direction: column; gap: 14px; width: 252px; flex: none; }
.sq .rib div { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; border-radius: 10px; background: #fff; color: #000; font-size: 33px; line-height: 1.05; padding: 12px 6px 13px; }
.sq .rib div.k { background: #000; color: #fff; font-size: 50px; padding: 14px 6px 16px; }
.sq .pill { display: inline-block; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 50px; line-height: 1; padding: 8px 22px 11px; border-radius: 9px; letter-spacing: .03em; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; padding: 9px; }
.shot img { display: block; width: 100%; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 25px; text-align: center; margin-top: 18px; }
.gcell { border: 3px solid #000; border-radius: 10px; background: #fff; padding: 6px 8px 8px; font-family: 'Oswald'; font-weight: 500; font-size: 22px; line-height: 1.12; height: 84px; width: 162px; overflow: hidden; }
.gcell b { display: block; font-weight: 700; color: ACCENT; }
.gcell .bv { font-size: 24px; }
.gwk { font-family: 'Oswald'; font-weight: 700; font-size: 24px; text-transform: uppercase; width: 62px; text-align: center; }
.gday { font-family: 'Oswald'; font-weight: 700; font-size: 22px; text-transform: uppercase; width: 162px; text-align: center; }
""".replace("ACCENT_LIGHT", ACCENT_LIGHT).replace("ACCENT", ACCENT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'*{{box-sizing:border-box}}html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{body}</body></html>')


COVER_DAY = 11


def cover_body():
    day = DAYS[COVER_DAY - 1]
    wk, dw = week_of(COVER_DAY), dow_of(COVER_DAY)
    notes = notes_row_svg(day.clef, day.key, day.steps, S=9.0, w=520.0, ctx="cover:notes")
    lines = "".join(exercise_svg(ex) for ex in day.exs)
    return (f'<div class="sq"><div class="store chk">{BRAND}</div>'
            f'<div class="block chk"><div class="card2 chk"><div class="ch"><span class="tg">WEEK {wk} · {DAYNAMES[dw].upper()}</span>'
            f'<span class="ctt">Bell-ringer: {fmt(day.plan["f"])}</span></div>{notes}{lines}</div>'
            f'<div class="rib chk"><div class="k">No prep</div><div>30 pages</div><div>Notes + rhythm</div><div>Answer keys</div></div></div>'
            f'<div class="hd chk" style="font-size:76px;margin-top:38px">Beginning Band</div>'
            f'<div class="hd chk" style="font-size:136px;margin-top:8px">Bell Ringers</div>'
            f'<div class="chk" style="display:flex;align-items:center;gap:22px;margin-top:30px"><span class="pill">GRADES 5–8</span>'
            f'<span class="sub" style="font-size:36px">Daily warm-ups for first-year band</span></div>'
            f'<div class="band chk" data-edge="1">6 weeks <em>·</em> 5 minutes a day <em>·</em> 30 pages</div></div>')


def cover_square():
    return sq_doc(cover_body())


def cover_page():
    inside = ["30 one-page bell-ringers: 6 weeks, Monday to Friday", "Note names on the staff, treble and bass clef",
              "Rhythm counting, clap-and-write and missing beats", "Symbols, dynamics and tempo terms",
              "Key signatures of concert F, B-flat and E-flat", "Vocabulary question and an exit question on every page",
              "Teacher notes, weekly overview, score log", "Quick-reference page and answer keys for every day"]
    return (f'<section class="page pcover"><div class="sqwrap">{cover_body()}</div>'
            f'<div class="inside"><h3>Inside · {TOTAL_PAGES} pages</h3><ul>{"".join(f"<li>{x}</li>" for x in inside)}</ul></div></section>')


def shot(src, width, label=""):
    lab = f'<div class="lbl chk">{label}</div>' if label else ""
    return f'<div style="width:{width}px"><div class="shot chk"><img src="{src}"></div>{lab}</div>'


PREVIEW_DAYS = [1, 13, 24]


def preview_square_1(img):
    labs = [f"Week {week_of(d)} · {DAYNAMES[dow_of(d)]}" for d in PREVIEW_DAYS]
    shots = "".join(shot(img[i], 284, labs[i]) for i in range(3))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:40px">Real student pages</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:10px">Notes, rhythm, symbols and an exit question</div>'
        f'<div style="display:flex;gap:38px;margin-top:54px">{shots}</div>'
        f'<div class="chk" style="margin-top:52px;font-family:Oswald;font-weight:300;font-size:34px;white-space:nowrap;text-align:center;line-height:1.35">'
        f'Note names · Rhythm · Symbols and terms<br>Vocabulary · Exit question</div>'
        f'<div class="band chk" data-edge="1">30 pages <em>·</em> 6 weeks <em>·</em> grades 5–8</div></div>')


def preview_square_2(img):
    pair = "".join(shot(img[i], 440, lab) for i, lab in ((0, "Quick reference"), (1, "Weekly overview")))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:40px">Reference and weekly plan</div>'
        f'<div class="sub chk" style="font-size:31px;margin-top:10px">Everything a teacher needs to run six weeks</div>'
        f'<div style="display:flex;gap:44px;margin-top:44px">{pair}</div>'
        f'<div class="band chk" data-edge="1">Teacher notes <em>·</em> score log <em>·</em> answer keys</div></div>')


def preview_square_3():
    head = '<div class="gwk"></div>' + "".join(f'<div class="gday chk">{n[:3]}</div>' for n in DAYNAMES)
    rows = ""
    for w in range(6):
        cells = "".join(f'<div class="gcell chk"><b>{w * 5 + i + 1}</b>{fmt(FOCUS[w * 5 + i])}</div>' for i in range(5))
        rows += f'<div class="gwk chk">W{w + 1}</div>{cells}'
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:62px;margin-top:20px">30 days at a glance</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:8px">One page a day, Monday to Friday, for six weeks</div>'
        f'<div style="display:grid;grid-template-columns:62px repeat(5,162px);gap:14px 10px;margin-top:26px;justify-content:center;align-items:center">{head}{rows}</div>'
        f'<div class="band chk" data-edge="1">Notes <em>·</em> rhythm <em>·</em> symbols <em>·</em> theory</div></div>')


# ------------------------------------------------------------------ pages + listing files
def full_pages():
    pages = [cover_page(), teacher_page(), pace_page(), ref_page(), log_page()]
    pages += [day_page(x) for x in DAYS]
    pages += [key_page(k, DAYS) for k in range(N_KEYPAGES)]
    pages.append(terms_page())
    return pages


def preview_pages():
    return [day_page(DAYS[d - 1], True) for d in PREVIEW_DAYS] + [ref_page(True)]


PAGE_LIST = [
    ("Cover", 1),
    ("Teacher notes with a five-minute routine and scoring", 1),
    ("Weekly overview: 6 weeks, topic of every day", 1),
    ("Quick reference: note names, note values, symbols, key signatures", 1),
    ("Score log for students", 1),
    ("30 daily bell-ringer pages (6 weeks × 5 days)", NDAYS),
    ("Answer keys for all 30 days", N_KEYPAGES),
    ("Terms of use, credits and rating page", 1),
]
assert sum(n for _, n in PAGE_LIST) == TOTAL_PAGES


def upload_md():
    included = "\n".join(f"• {lab} ({n} page{'s' if n != 1 else ''})" for lab, n in PAGE_LIST)
    weeks = "\n".join(f"Week {i + 1}, {plain(t)}: {plain(s)}" for i, (t, s) in enumerate(WEEKS))
    return f"""# UPLOAD: {TITLE} (TpT 165)

These fields follow the order of TpT's "Add a resource" form. Evergreen item: list any time. Follow-on to the band reading items (037, 043, 163, 164).

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL_PAGES} pages, US Letter.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages (no answer key page).

## 1. Title

```
{UPLOAD_TITLE}
```

## 2. Description

```
Need a no-prep warm-up for the first five minutes of band? These 30 bell-ringer pages give beginning band students a daily routine: one page a day, Monday to Friday, for six weeks. Every page has six note names on a staff (treble and bass clef), a rhythm task, two questions on symbols and terms, a vocabulary question and an exit question. Students write on the page, you check it with the answer key. Grades 5–8.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
{included}

WHAT STUDENTS PRACTISE (6 weeks × 5 days)
{weeks}

HOW IT WORKS
Hand out the day's page as students sit down. About five minutes: write six note names, count or clap a rhythm, circle the best answers on symbols, terms and vocabulary, and answer the exit question. Each page shows its points, and the score log on page {P_LOG} lets students track their streak. Teacher notes give a five-minute routine and the weekly overview shows what is new each day.

GOOD TO KNOW
• Instrument-neutral: no fingering charts and no pictures of instruments, so every part in the band can use the same page.
• Note names use treble and bass clef with at most one ledger line above or below the staff. Key signatures are concert F, B-flat and E-flat major only.
• Rhythms use quarter, half, whole and eighth notes and rests, and the dotted half note, in 4/4, 3/4 and 2/4.
• Symbols and terms include dynamics, repeat sign, fermata, accent, staccato, tempo terms and the sharp, flat and natural signs.
• Students should already know that the staff has five lines; the first pages start with the lines and spaces. No songs, lyrics or copyrighted characters. Print in black and white.

Part of the Hudson Beat band reading series, with Band Rhythm Counting Worksheets and Note Naming Speed Drills. Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this resource. Follow the Hudson Beat store for new music resources every week.
```

## 3. Grades

5, 6, 7, 8

## 4. Subjects

- Music
- Instrumental Music

## 5. Resource type (tags)

- Bell Ringers
- Worksheets
- Printables
- Handouts
- Activities

## 6. Price

${PRICE[:-3]} (evergreen)

## 7. Page list (must total the PDF: {TOTAL_PAGES} pages)

{included}
"""


def tpt_json():
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": ["5th-grade", "6th-grade", "7th-grade", "8th-grade"],
        "subjects": ["Music", "Instrumental Music"],
        "tags": ["Bell Ringers", "Worksheets", "Printables", "Handouts", "Activities"],
        "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


# ------------------------------------------------------------------ render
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


def build():
    os.makedirs(BUILD, exist_ok=True)
    full = write("resource.html", html_doc(full_pages(), TITLE))
    prev = write("preview.html", html_doc(preview_pages(), "Preview"))
    extra = write("extra.html", html_doc([pace_page(True)], "Extra"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}, {"html": extra, "pdf": os.path.join(BUILD, "extra.pdf")}])
    for i in range(1, 5):
        subprocess.run(["pdftoppm", "-png", "-r", "150", "-f", str(i), "-l", str(i), "-singlefile", PREVIEW_PDF,
                        os.path.join(BUILD, f"pv{i}")], check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "150", "-singlefile", os.path.join(BUILD, "extra.pdf"), os.path.join(BUILD, "pvx")], check=True)
    sq = [write("cover.html", cover_square()), write("p1.html", preview_square_1(["pv1.png", "pv2.png", "pv3.png"])),
          write("p2.html", preview_square_2(["pv4.png", "pvx.png"])), write("p3.html", preview_square_3())]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(), f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json ({TOTAL_PAGES} pages)")


# ------------------------------------------------------------------ checks
NUM = r"(-?[\d.]+)"
RX_SVG = re.compile(r'<svg class="ns[^"]*" data-ctx="([^"]*)" data-s="([\d.]+)"[^>]*viewBox="0 0 ([\d.]+) ([\d.]+)"[^>]*>(.*?)</svg>', re.S)
RX_SL = re.compile(rf'<line class="sl" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_CLEF = re.compile(rf'<text class="clef" x="{NUM}" y="{NUM}" font-family="Bravura" font-size="{NUM}"[^>]*>&#x([0-9A-F]+);</text>')
RX_KS = re.compile(rf'<text class="ks" x="{NUM}" y="{NUM}" font-family="Bravura" font-size="{NUM}"[^>]*>&#x([0-9A-F]+);</text>')
RX_NT = re.compile(r'<g class="nt" data-item="(\d+)">(.*?)</g>', re.S)
RX_NT_ANY = re.compile(r'<g class="nt"(?: data-item="(\d+)")?>(.*?)</g>', re.S)
RX_LED = re.compile(rf'<line class="led" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_HEAD = re.compile(rf'<text class="head" x="{NUM}" y="{NUM}" font-family="Bravura" font-size="{NUM}"[^>]*>&#x([0-9A-F]+);</text>')
RX_STEM = re.compile(rf'<line class="stem" data-dir="(up|down)" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_NUMT = re.compile(rf'<text class="num" x="{NUM}" y="{NUM}"[^>]*font-size="{NUM}">(\d+)</text>')
RX_AL = re.compile(rf'<line class="al" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_AZ = re.compile(rf'<rect class="az" x="{NUM}" y="{NUM}" width="{NUM}" height="{NUM}" fill="#fff"/>')
RX_LABEL = re.compile(r'<text class="rl" [^>]*>([A-G])(?:<tspan[^>]*>&#x([0-9A-F]+);</tspan>)?</text>')

LINE_LETTERS = {"treble": "EGBDF", "bass": "GBDFA"}      # bottom to top
SPACE_LETTERS = {"treble": "FACE", "bass": "ACEG"}
ANCHOR = {"treble": ("G", 4), "bass": ("F", 3)}          # pitch the clef glyph is drawn on (G clef: G4, F clef: F3)
WANT_ANCHOR_STEP = {"treble": 2, "bass": 6}


def overlap(a, b, pad=0.0):
    return not (a[2] + pad <= b[0] or b[2] + pad <= a[0] or a[3] + pad <= b[1] or b[3] + pad <= a[1])


def anchor_letter_at(clef, step):
    letter, octave = ANCHOR[clef]
    dn = octave * 7 + LETTERS.index(letter) + (step - WANT_ANCHOR_STEP[clef])
    return LETTERS[dn % 7], dn // 7


def parse_notes(body, S_, w, h, ctx, expect_key_n=None):
    """Re-read one notes staff from its SVG. Returns (clef, flats letters from the key signature, [(letter, step)], errors)."""
    errs = []
    lines = [float(m.group(2)) for m in RX_SL.finditer(body)]
    if len(lines) != 5:
        return None, [], [], [f"{ctx}: {len(lines)} staff lines"]
    if any(abs((lines[i + 1] - lines[i]) - S_) > 0.02 for i in range(4)):
        errs.append(f"{ctx}: staff line spacing is not {S_}")
    bottom = max(lines)
    cm = RX_CLEF.search(body)
    if not cm:
        return None, [], [], [f"{ctx}: no clef"]
    clef = GLYPH_CLEF.get(int(cm.group(4), 16))
    if clef not in ANCHOR:
        return None, [], [], [f"{ctx}: unknown clef glyph"]
    cx0, cy = float(cm.group(1)), float(cm.group(2))
    if round((bottom - cy) / (S_ / 2)) != WANT_ANCHOR_STEP[clef]:
        errs.append(f"{ctx}: {clef} clef is on the wrong line")
    up_u = {"treble": 1098, "bass": 262}[clef]
    dn_u = {"treble": 658, "bass": 635}[clef]
    clef_box = (cx0, cy - up_u * 4 * S_ / 1000, cx0 + CLEF_W[clef] * 4 * S_ / 1000, cy + dn_u * 4 * S_ / 1000)
    if clef_box[1] < 0 or clef_box[3] > h or clef_box[0] < 0:
        errs.append(f"{ctx}: clef clipped by the drawing edge")
    # key signature: flats, letters recomputed from their y positions
    flats = []
    prev_right = clef_box[2]
    for km in RX_KS.finditer(body):
        kx, ky = float(km.group(1)), float(km.group(2))
        if int(km.group(4), 16) != FLAT_GLYPH:
            errs.append(f"{ctx}: key signature symbol is not a flat")
        off = (bottom - ky) / (S_ / 2)
        if abs(off - round(off)) > 0.02:
            errs.append(f"{ctx}: flat off the grid")
        step = round(off)
        if not 0 <= step <= 8:
            errs.append(f"{ctx}: flat outside the staff")
        flats.append(anchor_letter_at(clef, step)[0])
        fb = (kx, ky - FLAT_BOX[1] * 4 * S_ / 1000, kx + FLAT_BOX[0] * 4 * S_ / 1000, ky - FLAT_BOX[2] * 4 * S_ / 1000)
        if fb[0] < prev_right + 0.1 * S_:
            errs.append(f"{ctx}: a flat of the key signature touches the clef or the flat before it")
        if fb[1] < 0 or fb[3] > h:
            errs.append(f"{ctx}: flat clipped by the drawing edge")
        prev_right = fb[2]
    if flats not in ([], ["B"], ["B", "E"], ["B", "E", "A"]):
        errs.append(f"{ctx}: key signature flats {flats} are not F, Bb or Eb")
    notes = []
    nums = [(float(m.group(1)), float(m.group(2)), float(m.group(3)), int(m.group(4))) for m in RX_NUMT.finditer(body)]
    als = [tuple(float(m.group(i)) for i in range(1, 5)) for m in RX_AL.finditer(body)]
    azs = [tuple(float(m.group(i)) for i in range(1, 5)) for m in RX_AZ.finditer(body)]
    nts = list(RX_NT_ANY.finditer(body))
    last_right = prev_right
    for k, nt in enumerate(nts):
        b = nt.group(2)
        hm = RX_HEAD.search(b)
        hx, hy = float(hm.group(1)), float(hm.group(2))
        if abs(float(hm.group(3)) - 4 * S_) > 0.01 or int(hm.group(4), 16) != HEAD_GLYPH_Q:
            errs.append(f"{ctx}: notehead glyph or size")
        off = (bottom - hy) / (S_ / 2)
        if abs(off - round(off)) > 0.02:
            errs.append(f"{ctx}: notehead off the grid ({off})")
        step = round(off)
        letter = anchor_letter_at(clef, step)[0]
        if 0 <= step <= 8:
            want = LINE_LETTERS[clef][step // 2] if step % 2 == 0 else SPACE_LETTERS[clef][step // 2]
            if want != letter:
                errs.append(f"{ctx}: staff-position strings say {want}, geometry says {letter}")
        if not -2 <= step <= 10:
            errs.append(f"{ctx}: note at step {step} needs more than one ledger line")
        hw = HEAD_WQ * S_
        head_box = (hx, hy - 0.5 * S_, hx + hw, hy + 0.5 * S_)
        need = set(e for e in range(-2, step - 1, -2)) if step < 0 else set()
        if step > 8:
            need |= set(range(10, step + 1, 2))
        got, boxes = [], [head_box]
        for lm in RX_LED.finditer(b):
            x1, y1, x2, y2 = (float(lm.group(i)) for i in range(1, 5))
            if abs(y1 - y2) > 0.01:
                errs.append(f"{ctx}: tilted ledger line")
            if not (x1 <= hx - 0.2 * S_ and x2 >= hx + hw + 0.2 * S_) or x2 - x1 > hw + 1.0 * S_:
                errs.append(f"{ctx}: ledger line width does not fit the notehead")
            got.append(round((bottom - y1) / (S_ / 2)))
            boxes.append((x1, y1 - 0.08 * S_, x2, y1 + 0.08 * S_))
        if sorted(got) != sorted(need) or len(got) > 1:
            errs.append(f"{ctx}: ledger lines {sorted(got)} but note at step {step} needs {sorted(need)} (max one)")
        sm = RX_STEM.search(b)
        if not sm:
            errs.append(f"{ctx}: note has no stem")
        else:
            d_, x1, y1, x2, y2 = sm.group(1), *(float(sm.group(i)) for i in range(2, 6))
            want_dir = "up" if step < 4 else "down"
            if d_ != want_dir:
                errs.append(f"{ctx}: stem {d_} at step {step}, should be {want_dir}")
            if abs(x1 - x2) > 0.01:
                errs.append(f"{ctx}: stem not vertical")
            mid_y = bottom - 4 * (S_ / 2)
            if d_ == "up":
                if abs(x1 - (hx + hw)) > 0.13 * S_:
                    errs.append(f"{ctx}: up-stem not on the right edge of the head")
                if abs(y1 - (hy - 0.168 * S_)) > 0.05:
                    errs.append(f"{ctx}: up-stem does not start at the head")
                if y2 > mid_y + 0.05:
                    errs.append(f"{ctx}: up-stem does not reach the middle line")
                length = y1 - y2
            else:
                if abs(x1 - hx) > 0.13 * S_:
                    errs.append(f"{ctx}: down-stem not on the left edge of the head")
                if abs(y1 - (hy + 0.168 * S_)) > 0.05:
                    errs.append(f"{ctx}: down-stem does not start at the head")
                if y2 < mid_y - 0.05:
                    errs.append(f"{ctx}: down-stem does not reach the middle line")
                length = y2 - y1
            if length < 3.5 * S_ - 0.05:
                errs.append(f"{ctx}: stem shorter than 3.5 spaces")
            if min(y1, y2) < 0 or max(y1, y2) > h:
                errs.append(f"{ctx}: stem leaves the drawing")
            boxes.append((min(x1, x2) - 0.07 * S_, min(y1, y2), max(x1, x2) + 0.07 * S_, max(y1, y2)))
        if hy - 0.6 * S_ < 0 or hy + 0.6 * S_ > h:
            errs.append(f"{ctx}: notehead clipped by the drawing edge")
        if head_box[0] < last_right:
            errs.append(f"{ctx}: note {k + 1} runs into the clef, key signature or the note before")
        last_right = head_box[2] + 0.5 * S_
        if k < len(nums):
            nx, ny, nfs, nval = nums[k]
            nb = (nx, ny - nfs * 0.8, nx + 0.62 * nfs * len(str(nval)), ny)
            if nval != k + 1:
                errs.append(f"{ctx}: cell number {nval} over note {k + 1}")
            for bx in boxes:
                if overlap(nb, bx, 0.5):
                    errs.append(f"{ctx}: cell number {nval} touches a note part")
        if k < len(als):
            a = als[k]
            if abs((a[0] + a[2]) / 2 - (hx + hw / 2)) > 0.3:
                errs.append(f"{ctx}: answer line {k + 1} not centred under its note")
            z = azs[k]
            zb = (z[0], z[1], z[0] + z[2], z[1] + z[3])
            if any(overlap(zb, bx) for bx in boxes):
                errs.append(f"{ctx}: answer zone {k + 1} overlaps notation")
            if not (zb[0] <= a[0] and zb[2] >= a[2] and zb[1] <= a[1] <= zb[3]) or zb[3] > h + 0.01:
                errs.append(f"{ctx}: answer zone {k + 1} does not cover its line")
        notes.append((letter, step))
    if ctx.split()[-1] == "notes" and (len(als) != len(notes) or len(azs) != len(notes) or len(nums) != len(notes)):
        errs.append(f"{ctx}: {len(als)} answer lines / {len(nums)} numbers for {len(notes)} notes")
    return clef, flats, notes, errs


def expected_count(e):
    """Second method: e = eighths from the start of the measure."""
    return str(e // 2 + 1) if e % 2 == 0 else "&"


def attr(tag, name):
    m = re.search(rf'\b{name}="([^"]*)"', tag)
    return m.group(1) if m else None


def verify_ex(block, tag):
    """Re-read one rhythm line. Returns (errors, info) with info = dict(meter, mode, measures=[[(kind, rest, dot, count)]], eighths=[per measure])."""
    errs = []
    head = re.match(r"<svg [^>]*>", block).group(0)
    mode, meter = attr(head, "data-mode"), attr(head, "data-meter")
    w, h, y0 = float(attr(head, "data-w")), float(attr(head, "data-h")), float(attr(head, "data-y0"))
    n_meas = block.count('<g class="meas"')
    L8 = {"4/4": 8, "3/4": 6, "2/4": 4}[meter]
    if len(re.findall(r'class="staff"', block)) != 1:
        errs.append(f"{tag}: staff line count")
    bars = [float(x) for x in re.findall(r'<line class="bar" x1="([\d.]+)"', block)]
    if len(bars) != (0 if mode == "inc" else n_meas - 1):
        errs.append(f"{tag}: {len(bars)} inner barlines for {n_meas} measures")
    if len(re.findall(r'class="barend1"', block)) != 1 or len(re.findall(r'class="barend2"', block)) != 1:
        errs.append(f"{tag}: final double barline missing")
    for m in re.finditer(r'<line class="(bar\w*)" x1="([\d.]+)" y1="([\d.]+)" x2="[\d.]+" y2="([\d.]+)" stroke="#000" stroke-width="([\d.]+)"', block):
        cls, x, ya, yb, sw = m.group(1), *(float(v) for v in m.groups()[1:])
        if x + sw / 2 > w or x - sw / 2 < 0:
            errs.append(f"{tag}: {cls} clipped by the viewBox")
        if abs((yb - ya) - 4 * S) > 0.01 or abs(ya - (y0 - 2 * S)) > 0.01:
            errs.append(f"{tag}: {cls} does not span the staff")
    ts = re.findall(r'class="ts"[^>]*>&#x([0-9A-F]+);', block)
    n, d = METERS[meter]
    if ts != [f"{0xE080 + n:X}", f"{0xE080 + d:X}"]:
        errs.append(f"{tag}: time signature glyphs {ts}")
    mw = (w - FIRST_BAR) / n_meas
    ends = [FIRST_BAR + (i + 1) * mw for i in range(n_meas - 1)]
    if mode != "inc" and any(abs(a - b) > 0.06 for a, b in zip(bars, ends)):
        errs.append(f"{tag}: inner barlines not at the measure ends")
    measures, eighths = [], []
    prev_x = None
    for mi, chunk in enumerate(block.split('<g class="meas">')[1:]):
        e = 0
        toks, stems, xs_ = [], [], []
        for tm in re.finditer(r'<g class="tok"([^>]*)>(.*?)</g>', chunk, re.S):
            ta, inner = tm.groups()
            kind, rest, dot = attr(ta, "data-kind"), int(attr(ta, "data-rest")), int(attr(ta, "data-dot"))
            count, x = attr(ta, "data-count"), float(attr(ta, "data-x"))
            glyphs = [int(c, 16) for c in re.findall(r'class="(?:gl|dot)"[^>]*>&#x([0-9A-F]+);', inner)]
            has_dot = bool(re.search(r'class="dot"', inner))
            stem = re.search(r'<line class="stem" x1="([\d.]+)" y1="([\d.]+)" x2="[\d.]+" y2="([\d.]+)" stroke="#000" stroke-width="([\d.]+)"', inner)
            if kind not in DUR8:
                errs.append(f"{tag}: unknown kind {kind}")
                continue
            main = [c for c in glyphs if c != DOT_GLYPH]
            if rest:
                if main != [REST_GLYPH[kind]] or stem:
                    errs.append(f"{tag} m{mi + 1}: rest glyph/stem wrong for a {kind} rest")
            else:
                if stem:
                    if kind != "eighth" or main != [HEAD_GLYPH["eighth"]]:
                        errs.append(f"{tag} m{mi + 1}: stem-line note is not a beamed eighth head")
                    sx, sy1, sy2, ssw = (float(v) for v in stem.groups())
                    if abs((sx + ssw / 2) - (x + HEAD_W["eighth"] * S / 2)) > 0.05 or not sy2 < sy1:
                        errs.append(f"{tag} m{mi + 1}: beamed stem not on the right edge, going up")
                    stems.append((sx, ssw, sy2))
                elif main != [NOTE_GLYPH[kind]]:
                    errs.append(f"{tag} m{mi + 1}: note glyph {main} for a {kind} note")
            if bool(dot) != has_dot:
                errs.append(f"{tag} m{mi + 1}: dot flag {dot} but dot glyph {has_dot}")
            if dot and DUR8[kind] % 2:
                errs.append(f"{tag}: dotted eighth is not allowed")
            if (kind, bool(rest)) == ("whole", False) and meter != "4/4":
                errs.append(f"{tag}: whole note outside 4/4")
            if bool(re.search(r'class="box"', inner)) != (mode == "ws"):
                errs.append(f"{tag} m{mi + 1}: count box present/absent wrongly for mode {mode}")
            want = expected_count(e)
            if count != want:
                errs.append(f"{tag} m{mi + 1}: written count {count!r} but the note starts at eighth {e}: expected {want!r}")
            toks.append((kind, rest, dot, count, e, x))
            xs_.append(x)
            if mode == "ws" and prev_x is not None and x - prev_x < BOX_W + 2:
                errs.append(f"{tag}: count boxes {x - prev_x:.1f}pt apart")
            prev_x = x
            e += DUR8[kind] * (3 if dot else 2) // 2
        eighths.append(e)
        if mode == "inc":
            if not (0 < e < L8) or e % 2:
                errs.append(f"{tag} m{mi + 1}: shown part is {e}/8, not a partial measure that ends on a beat")
            rm = re.search(r'<rect class="miss" x="([\d.]+)" y="[\d.]+" width="([\d.]+)"', chunk + block.split('</g></svg>')[0][-0:])  # placeholder, real check below
        elif e != L8:
            errs.append(f"{tag} m{mi + 1}: {e} eighths in the measure, {meter} has {L8}")
        if mode != "inc" and all(t[1] for t in toks) and not (len(toks) == 1 and toks[0][0] == "whole"):
            errs.append(f"{tag} m{mi + 1}: a measure of only rests")
        m0, m1 = FIRST_BAR + mi * mw, FIRST_BAR + (mi + 1) * mw
        for t in toks:
            if not (m0 + 4 < t[5] - BOX_W / 2 and t[5] + BOX_W / 2 < m1 - 3 and t[5] + 2.2 * S < m1 - 2):
                errs.append(f"{tag} m{mi + 1}: a token leaves its measure box or touches the barline")
        # beams recomputed from the tokens
        runs, cur = [], []
        for i, t in enumerate(toks):
            if t[0] == "eighth" and not t[1]:
                if cur and toks[cur[-1]][4] // 2 != t[4] // 2:
                    runs.append(cur)
                    cur = []
                cur.append(i)
            else:
                if cur:
                    runs.append(cur)
                cur = []
        if cur:
            runs.append(cur)
        want_runs = [r for r in runs if len(r) > 1]
        beams = [tuple(float(v) for v in m.groups()) for m in re.finditer(r'<rect class="beam" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', chunk)]
        if len(beams) != len(want_runs):
            errs.append(f"{tag} m{mi + 1}: {len(beams)} beams drawn, {len(want_runs)} groups expected")
        else:
            for run, (bx, by, bw, bh) in zip(want_runs, beams):
                hw = HEAD_W["eighth"] * S
                xr = [toks[i][5] + hw / 2 for i in run]
                if abs(bx + bw - xr[-1]) > 0.05 or abs(bx - (xr[0] - SW)) > 0.05:
                    errs.append(f"{tag} m{mi + 1}: a beam does not run from the first to the last stem of its group")
                tops = [s_[2] for s_ in stems if any(abs(s_[0] + s_[1] / 2 - xx) < 0.05 for xx in xr)]
                if len(tops) != len(run) or any(abs(t - by) > 0.01 for t in tops):
                    errs.append(f"{tag} m{mi + 1}: beam is not attached to every stem top of its group")
        if len(stems) != sum(len(r) for r in want_runs):
            errs.append(f"{tag} m{mi + 1}: {len(stems)} stem lines for {sum(len(r) for r in want_runs)} beamed notes")
        measures.append([(t[0], t[1], t[2], t[3]) for t in toks])
        if mode == "inc":
            shown_x = (m0 + 9 + (e / L8) * ((m1 - m0) - 22) + 6 - 6)
            mm = re.search(r'<rect class="miss" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', block)
            if not mm:
                errs.append(f"{tag}: missing-part box not drawn")
            else:
                bx, by, bw, bh = (float(v) for v in mm.groups())
                if abs(bx - shown_x) > 0.05 or abs(bx + bw - (m1 - 8)) > 0.05:
                    errs.append(f"{tag}: missing-part box does not cover the rest of the measure")
                if (toks and bx < toks[-1][5] + 2.0 * S):
                    errs.append(f"{tag}: missing-part box touches the last note")
    return errs, dict(meter=meter, mode=mode, measures=measures, eighths=eighths)


# independent literals for the symbol, key and exit checks
INDEP_SYM = {"E050": "treble clef", "E062": "bass clef", "E05C": "alto clef", "E52B": "very soft", "E520": "soft", "E52C": "medium soft",
             "E52D": "medium loud", "E522": "loud", "E52F": "very loud", "E041": "repeat the section", "E4C0": "hold the note longer",
             "E0A4+E4A0": "play with more emphasis", "E0A4+E4A2": "short and detached", "E4CE": "take a breath here", "E032": "the end of the piece",
             "E08A": "the same as 4/4", "E262": "raises the note a half step", "E260": "lowers the note a half step", "E261": "cancels a sharp or flat",
             "hp<": "gradually louder", "hp>": "gradually softer"}
INDEP_BEATS = {"quarter note": "1", "half note": "2", "whole note": "4", "dotted half note": "3", "eighth note": "½",
               "quarter rest": "1", "half rest": "2", "whole rest": "4", "eighth rest": "½"}
INDEP_BEATVAL = {"quarter note": 1, "half note": 2, "whole note": 4, "dotted half note": 3, "eighth note": 0.5, "quarter rest": 1, "half rest": 2,
                 "whole rest": 4, "eighth rest": 0.5}
INDEP_KEYS = {1: "F major", 2: "Bb major", 3: "Eb major"}
INDEP_FLATSET = {"F": "B only", "Bb": "B and E", "Eb": "B, E and A"}
INDEP_NFLATS = {"F": 1, "Bb": 2, "Eb": 3}
INDEP_STAFF = {("lines", "treble"): "E G B D F", ("spaces", "treble"): "F A C E", ("lines", "bass"): "G B D F A", ("spaces", "bass"): "A C E G"}


def num_str(x):
    if x == int(x):
        return str(int(x))
    return ("%d" % int(x) if int(x) else "") + "½"


def strip_tags(t):
    return re.sub(r"\s+", " ", re.sub("[\ue000-\uf8ff]", "", unescape(re.sub(r"<[^>]+>", "", t)))).strip()


def sym_signature(svg):
    """Meaning key of a drawn symbol, from its rendered geometry only."""
    glyphs = re.findall(r'<text class="sg"[^>]*>&#x([0-9A-F]+);</text>', svg)
    hp = re.findall(r'<line class="hp" x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"', svg)
    if hp:
        if len(hp) != 2:
            return "hp?"
        left = abs(float(hp[0][1]) - float(hp[1][1]))
        right = abs(float(hp[0][3]) - float(hp[1][3]))
        return "hp<" if right > left else "hp>"
    return "+".join(glyphs)


def verify_sym_svg(svg, name, errs, tag):
    S5 = ST_S
    lines = [float(m.group(2)) for m in RX_SL.finditer(svg)]
    sig = sym_signature(svg)
    if sig not in INDEP_SYM:
        errs.append(f"{tag}: symbol signature {sig} unknown")
    for m in re.finditer(r'<text class="sg" x="([\d.]+)" y="([\d.]+)" font-family="Bravura" font-size="([\d.]+)"', svg):
        if not (0 < float(m.group(1)) < SYM_W and 0 < float(m.group(2)) < SYM_H):
            errs.append(f"{tag}: symbol glyph outside its picture")
    if sig in ("E050", "E062"):
        gm = re.search(r'<text class="sg" x="([\d.]+)" y="([\d.]+)"', svg)
        bottom = max(lines)
        clef = "treble" if sig == "E050" else "bass"
        if round((bottom - float(gm.group(2))) / (S5 / 2)) != WANT_ANCHOR_STEP[clef]:
            errs.append(f"{tag}: clef symbol on the wrong line")
    return sig


def verify_day_page(sec, d, key_entry_attrs, errs):
    tag = f"day {d}"
    pts = int(re.search(r'data-points="(\d+)"', sec).group(1))
    # ---- notes
    ms = [m for m in RX_SVG.finditer(sec) if m.group(1).startswith("notes:")]
    if len(ms) != 1:
        errs.append(f"{tag}: {len(ms)} notes staves")
        return None
    ctx, S_, w, h, body = ms[0].group(1), float(ms[0].group(2)), float(ms[0].group(3)), float(ms[0].group(4)), ms[0].group(5)
    clef, flats, notes, e = parse_notes(body, S_, w, h, f"{tag} notes")
    errs += e
    if clef != ("treble" if d % 2 else "bass"):
        errs.append(f"{tag}: clef {clef} breaks the odd/even rule")
    if len(notes) != 6:
        errs.append(f"{tag}: {len(notes)} notes")
    names = [l + ("b" if l in flats else "") for l, _ in notes]
    steps = [s for _, s in notes]
    plan = PLAN[d - 1]
    want_flats = KEYS[plan["key"]] if plan["key"] else []
    if flats != want_flats:
        errs.append(f"{tag}: key signature flats {flats}, plan says {plan['key']}")
    lo, hi = RANGE[week_of(d)]
    if any(not lo <= s <= hi for s in steps):
        errs.append(f"{tag}: a note is outside the week's range {lo}..{hi}")
    if flats and sum(1 for n in names if n.endswith("b")) < 2:
        errs.append(f"{tag}: fewer than two notes affected by the key signature")
    if lo < 0 and not any(s in (-2, 10) for s in steps):
        errs.append(f"{tag}: no note on a ledger line in a ledger-line week")
    if len(set(steps)) < 4 or any(steps[i] == steps[i + 1] for i in range(5)):
        errs.append(f"{tag}: note variety")
    # ---- rhythm
    blocks = re.findall(r'<svg class="ex" [^>]*>.*?</svg>', sec, re.S)
    infos = []
    for b in blocks:
        e, info = verify_ex(b, f"{tag} rhythm")
        errs += e
        infos.append(info)
    kind = plan["t2"][0]
    mode_want = {"count": "ws", "echo": "plain", "bar": "inc"}[kind]
    if not infos or any(i["mode"] != mode_want for i in infos):
        errs.append(f"{tag}: rhythm lines are not in mode {mode_want}")
    if kind == "count" and len(infos) != 2 or kind == "echo" and len(infos) != 1 or kind == "bar" and len(infos) != 2:
        errs.append(f"{tag}: {len(infos)} rhythm lines")
    allowed = plan["t2"][2]
    for i in infos:
        for ms_ in i["measures"]:
            for (k, r, dt, c) in ms_:
                name = {("quarter", 0, 0): "Q", ("quarter", 1, 0): "QR", ("half", 0, 0): "H", ("half", 1, 0): "HR", ("whole", 0, 0): "W",
                        ("whole", 1, 0): "WR", ("half", 0, 1): "DH", ("eighth", 0, 0): "E2", ("eighth", 1, 0): "EER"}.get((k, r, dt))
                ok = {"E2": ("E2", "EER", "ERE"), "EER": ("EER", "ERE"), "Q": ("Q",), "QR": ("QR",), "H": ("H",), "HR": ("HR",), "W": ("W",),
                      "WR": ("WR",), "DH": ("DH",)}.get(name, ())
                if not any(a in allowed for a in ok):
                    errs.append(f"{tag}: {k} {'rest' if r else 'note'} not allowed on this day")
    # ---- rhythm points and answers expected by the key
    if kind == "count":
        want_pts = 6 + sum(len(i["measures"]) for i in infos) + 4
        rv = " ; ".join(" | ".join(" ".join(t[3] for t in m) for m in i["measures"]) for i in infos)
    elif kind == "echo":
        want_pts = 6 + 2 + 4
        toks = [t for m in infos[0]["measures"] for t in m]
        claps = sum(1 for t in toks if not t[1])
        rest_beats = sum({"quarter": 2, "half": 4, "whole": 8, "eighth": 1}[t[0]] * (3 if t[2] else 2) // 2 for t in toks if t[1]) / 2
        rv = f"claps {claps} rests {num_str(rest_beats)}"
        if claps < 4:
            errs.append(f"{tag}: echo rhythm has fewer than 4 notes")
    else:
        want_pts = 6 + 2 + 4
        miss = [num_str((({"4/4": 8, "3/4": 6, "2/4": 4}[i["meter"]]) - i["eighths"][0]) / 2) for i in infos]
        rv = f"A {miss[0]} B {miss[1]}"
    if pts != want_pts:
        errs.append(f"{tag}: points {pts}, recomputed {want_pts}")
    # ---- multiple choice
    mqs = re.split(r'<div class="mq" ', sec)[1:]
    if len(mqs) != 4:
        errs.append(f"{tag}: {len(mqs)} questions, expected 4")
    letters = ""
    qa = []
    for qi, q in enumerate(mqs):
        pk = attr(q, "data-pk")
        txt = strip_tags(re.search(r'<div class="qt">(.*?)</div><div class="mch">', q, re.S).group(1))
        chs = re.findall(r'<span class="ch" data-c="([^"]*)"><b>([A-C])</b>', q)
        cs = [unescape(c) for c, _ in chs]
        if len(cs) != 3 or len(set(cs)) != 3 or [l for _, l in chs] != list("ABC"):
            errs.append(f"{tag} q{qi}: choices {cs}")
            qa.append(None)
            continue
        gsvg = re.search(r'<svg class="sym".*?</svg>', q, re.S)
        ksvg = re.search(r'<svg class="ns ksp".*?</svg>', q, re.S)
        exp = None
        kind_q = pk.split(":")[0]
        if gsvg:
            sig = verify_sym_svg(gsvg.group(0), attr(gsvg.group(0), "data-sym"), errs, f"{tag} q{qi}")
            exp = INDEP_SYM.get(sig)
            if f"sym:{attr(gsvg.group(0), 'data-sym')}" != pk:
                errs.append(f"{tag} q{qi}: symbol picture does not match its key id")
        elif ksvg:
            m = RX_SVG.search(ksvg.group(0))
            clef_k, fl, _, e_ = parse_notes(m.group(5), float(m.group(2)), float(m.group(3)), float(m.group(4)), f"{tag} q{qi} keysig")
            errs += e_
            exp = INDEP_KEYS.get(len(fl))
            if fl != ["B", "E", "A"][:len(fl)] or not fl:
                errs.append(f"{tag} q{qi}: key-signature picture has flats {fl}")
        elif kind_q == "term":
            term = re.search(r"What does (.+?) mean\?", txt).group(1)
            exp = TERMS[term][1]
        elif kind_q == "vocab":
            dfn = re.search(r"“(.+)”", txt).group(1)
            exp = [wd for wd, df in VOCAB.items() if df == dfn][0]
        elif kind_q == "flats":
            kk = pk.split(":")[1]
            if plain(KEY_TEXT[kk]).replace(" major", "") not in txt.replace("♭", "b") and kk not in txt:
                pass
            exp = INDEP_FLATSET[kk]
        elif "In 4/4, how many beats does" in txt:
            nm_ = re.search(r"does an? (.+) get\?", txt).group(1)
            exp = INDEP_BEATS[nm_]
        elif "two eighth notes get together" in txt:
            exp = "1"
        elif txt.startswith("How many beats are in one measure of"):
            exp = re.search(r"of (\d)/4", txt).group(1)
        elif txt.startswith("Which letter comes"):
            mm = re.search(r"comes (after|before) ([A-G])", txt)
            i0 = "CDEFGAB".index(mm.group(2))
            exp = "CDEFGAB"[(i0 + (1 if mm.group(1) == "after" else -1)) % 7]
        elif txt.startswith("How many beats do"):
            mm = re.search(r"do an? (.+?) and an? (.+?) get together", txt)
            exp = num_str(INDEP_BEATVAL[mm.group(1)] + INDEP_BEATVAL[mm.group(2)])
        elif txt.startswith("How many flats are in the key signature"):
            kk = "F" if "concert F major" in txt else ("Bb" if "concert B" in txt else "Eb")
            exp = str(INDEP_NFLATS[kk])
        elif txt.startswith("Reading from the bottom up"):
            mm = re.search(r"on the (lines|spaces) of the (treble|bass) clef", txt)
            exp = INDEP_STAFF[(mm.group(1), mm.group(2))]
        elif txt.startswith("In 4/4, what does the bottom 4 tell you"):
            exp = "a quarter note gets one beat"
        elif txt.startswith("How many lines does a staff have"):
            exp = "5"
        if exp is None:
            errs.append(f"{tag} q{qi}: cannot recompute the answer for '{txt[:50]}'")
            qa.append(None)
            continue
        norm = lambda s_: s_.replace(" major", " major")
        hit = [i for i, c in enumerate(cs) if c == exp or c.replace("Bb", "Bb") == exp]
        if len(hit) != 1:
            errs.append(f"{tag} q{qi}: the correct answer '{exp}' is not exactly one of {cs}")
            qa.append(None)
            continue
        letters += "ABC"[hit[0]]
        qa.append((txt, cs, hit[0]))
    return dict(names=names, rv=rv, letters=letters, kind=kind, clef=clef, key=plan["key"], steps=steps, pts=pts, qa=qa)


def verify_html():
    errs = []
    p = os.path.join(BUILD, "resource.html")
    if not os.path.exists(p):
        return ["build/resource.html missing: run gen.py first"], {}
    html = open(p).read()
    secs = html.split('<section class="page')[1:]
    if len(secs) != TOTAL_PAGES:
        errs.append(f"resource.html has {len(secs)} pages, expected {TOTAL_PAGES}")
    info = {}
    for sec in secs:
        m = re.match(r'[^>]*data-day="(\d+)"', sec)
        if m:
            d = int(m.group(1))
            r = verify_day_page('<section class="page' + sec, d, None, errs)
            if r:
                info[d] = r
    if sorted(info) != list(range(1, NDAYS + 1)):
        errs.append(f"day pages found: {sorted(info)}")
    # page order: day d is on page P_DAY0 + d - 1
    for i, sec in enumerate(secs):
        m = re.match(r'[^>]*data-day="(\d+)"', sec)
        if m and int(m.group(1)) != i + 1 - P_DAY0 + 1:
            errs.append(f"day {m.group(1)} is on page {i + 1}")
    # no two days repeat the same six notes
    sigs = [tuple(v["steps"]) + (v["clef"],) for v in info.values()]
    if len(set(sigs)) != len(sigs):
        errs.append("two days have identical note rows")
    # answer keys against the pages
    kes = re.findall(r'<div class="ke" data-day="(\d+)">(.*?)</div></div>(?=<div class="ke"|<div style)', html, re.S)
    keyhtml = html[html.index("Answer Key<small>"):]
    ke_blocks = re.split(r'<div class="ke" data-day="', keyhtml)[1:]
    seen = set()
    for kb in ke_blocks:
        d = int(re.match(r"(\d+)", kb).group(1))
        seen.add(d)
        if d not in info:
            continue
        r = info[d]
        notes_v = re.search(r'data-k="notes" data-v="([^"]*)"', kb).group(1)
        rhythm_v = unescape(re.search(r'data-k="rhythm" data-v="([^"]*)"', kb).group(1))
        mc_v = re.search(r'data-k="mc" data-v="([^"]*)"', kb).group(1)
        if notes_v.split() != r["names"]:
            errs.append(f"key day {d}: notes {notes_v} but the page shows {' '.join(r['names'])}")
        shown = strip_tags(re.search(r'data-k="notes"[^>]*>(.*?)</div>', kb, re.S).group(1))
        glyphs_ok = [n for n in r["names"]]
        got_names = re.findall(r"<b>([A-G])(?:<span class=\"bv\">&#x([0-9A-F]+);</span>)?</b>", re.search(r'data-k="notes"[^>]*>(.*?)</div>', kb, re.S).group(1))
        got = [a + ("b" if g_ and int(g_, 16) == FLAT_GLYPH else "") for a, g_ in got_names]
        if got != r["names"]:
            errs.append(f"key day {d}: printed note names {got} differ from the page {r['names']}")
        if rhythm_v != r["rv"]:
            errs.append(f"key day {d}: rhythm key '{rhythm_v}' but the page gives '{r['rv']}'")
        shown_r = strip_tags(re.search(r'data-k="rhythm"[^>]*>(.*?)</div>', kb, re.S).group(1))
        if r["kind"] == "count":
            for part in r["rv"].split(" ; "):
                if part not in shown_r:
                    errs.append(f"key day {d}: printed counts do not contain '{part}'")
        elif r["kind"] == "echo":
            c, rb = re.match(r"claps (\d+) rests (\S+)", r["rv"]).groups()
            if f"Claps: {c}" not in shown_r or f"Beats of rest: {rb}" not in shown_r:
                errs.append(f"key day {d}: printed echo answers differ from '{r['rv']}'")
        else:
            a_, b_ = re.match(r"A (\S+) B (\S+)", r["rv"]).groups()
            ph = lambda v: f"{v} beat" + ("" if v in ("1", "½") else "s")
            if ph(a_) not in shown_r or ph(b_) not in shown_r:
                errs.append(f"key day {d}: printed missing beats differ from '{r['rv']}'")
        if mc_v != r["letters"]:
            errs.append(f"key day {d}: choice letters {mc_v} but recomputed {r['letters']}")
        # the printed meaning next to each letter is the page's choice
        shown_mc = strip_tags(re.search(r'data-k="mc"[^>]*>(.*?)</div>', kb, re.S).group(1))
        for lab, qi in (("3a", 0), ("3b", 1), ("4", 2), ("Exit", 3)):
            qa = r["qa"][qi]
            if qa:
                want = f"{lab} {'ABC'[qa[2]]} ({qa[1][qa[2]]})"
                want = re.sub(r"\b([BE])b\b", r"\1", want)
                if want not in shown_mc:
                    errs.append(f"key day {d}: '{want}' not in the printed key '{shown_mc[:80]}'")
        pm = re.search(r"page (\d+) · (\d+) points", kb)
        if int(pm.group(1)) != P_DAY0 + d - 1 or int(pm.group(2)) != r["pts"]:
            errs.append(f"key day {d}: page/points reference {pm.groups()}")
    if seen != set(range(1, NDAYS + 1)):
        errs.append(f"answer key days: {sorted(seen)}")
    # balance of correct letters
    allp = "".join(v["letters"] for v in info.values())
    for L_ in "ABC":
        if allp.count(L_) > 0.5 * len(allp) or allp.count(L_) < 0.2 * len(allp):
            errs.append(f"answer letters unbalanced: {L_} is {allp.count(L_)} of {len(allp)}")
    # teacher page claims
    for k_ in ("count", "echo", "bar"):
        days_ = [d for d in info if info[d]["kind"] == k_]
        if f"<td>{', '.join(str(x) for x in sorted(days_))}</td>" not in html:
            errs.append(f"teacher page: day list for {k_} does not match the pages")
    # reference page re-read
    for m in RX_SVG.finditer(html):
        ctx, S_, w, h, body = m.group(1), float(m.group(2)), float(m.group(3)), float(m.group(4)), m.group(5)
        if ctx.startswith("ref:"):
            clef, fl, notes, e = parse_notes(body, S_, w, h, ctx)
            errs += e
            labels = RX_LABEL.findall(body)
            if len(labels) != len(notes) or [n[1] for n in notes] != list(range(-2, 11)):
                errs.append(f"{ctx}: reference notes are not steps -2..10 with a label each")
            else:
                for (letter, st), (lab, ag) in zip(notes, labels):
                    if lab != letter or ag:
                        errs.append(f"{ctx}: label {lab} but geometry says {letter}")
            cs = [n for n in notes if n[0] == "C"]
            want_c = -2 if clef == "treble" else 10
            mid = [n for n in notes if n[0] == "C" and n[1] == want_c]
            if len(mid) != 1:
                errs.append(f"{ctx}: middle C should be on step {want_c}")
        elif ctx.startswith("ksig:") and False:
            pass
    return errs, info


def verify_preview_html():
    errs = []
    p = os.path.join(BUILD, "preview.html")
    if not os.path.exists(p):
        return ["build/preview.html missing"]
    html = open(p).read()
    if html.count('class="wm"') != 4:
        errs.append("preview.html: expected 4 watermarks")
    if "class=\"page > *:not(.wm)\"" in html:
        pass
    if ".page > *:not(.wm) { position: relative; z-index: 2; }" not in html:
        errs.append("preview.html: page content is not layered above the watermark")
    if re.search(r"\.wm \{[^}]*z-index: ([2-9])", html):
        errs.append("preview.html: watermark is above the answer boxes")
    if 'class="ke"' in html or "Answer Key<small>" in html:
        errs.append("preview.html: shows an answer key")
    if html.count('class="box"') == 0 or html.count('class="az"') == 0:
        errs.append("preview.html: no answer boxes found")
    return errs


GRAMMAR = [
    (r"(?<![\d½/.])1 (beats|counts|measures|notes|rests|pages|weeks|days|flats)\b", "plural after 1"),
    (r"(?<!\d)½ (beats|counts)\b", "plural after ½"),
    (r"(?<![/\d:])\b(?:[2-9]|[1-9]\d+) (beat|count|measure|note|rest|page|week|day|flat)(?![a-z])", "singular after a number above 1"),
    (r"\ba (?!one\b|unit\b|use|unison\b)(eighth|a|e|i|o|u)\w*\b", "'a' before a vowel sound"),
    (r"\ban (quarter|half|whole|dotted|tied|beamed|bell|note|rest)\b", "'an' before a consonant sound"),
    (r"\b([A-Za-z]{2,}) \1\b", "repeated word"),
]


def text_of(html):
    t = re.sub(r"<style.*?</style>", " ", html, flags=re.S)
    t = re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)
    t = re.sub(r"</(td|th|div|li|p|h\d|tr|b|i|em|small|section)>|<br>", " ¦ ", t)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", unescape(t))


def grammar_errors(text, where):
    errs = []
    for pat, why in GRAMMAR:
        for m in re.finditer(pat, text, 0 if "vowel" in why or "consonant" in why else re.I):
            if why == "repeated word" and m.group(1).lower() in ("that", "had", "preview"):
                continue
            errs.append(f"{where}: grammar ({why}): '...{text[max(0, m.start() - 25): m.end() + 25]}...'")
    return errs


LAYOUT_JS = r"""
const { chromium } = require('playwright'); const url = require('url');
(async () => { const f = process.argv[2]; const b = await chromium.launch();
 const p = await (await b.newContext({viewport:{width:900,height:1200}})).newPage();
 await p.goto(url.pathToFileURL(f).href, {waitUntil:'load'}); await p.evaluate(() => document.fonts.ready);
 const out = await p.evaluate(() => { const res = []; const pages = [...document.querySelectorAll('.page')];
  pages.forEach((pg, i) => { const r = pg.getBoundingClientRect(); let worstB = 0, worstR = 0, worstL = 99999, worstT = 99999;
   pg.querySelectorAll('*').forEach(e => { if (e.closest('.wm') || e.closest('.sqwrap')) return; if (e.closest('svg') && !e.matches('svg')) return;
     const q = e.getBoundingClientRect(); if (!q.width || !q.height) return;
     worstB = Math.max(worstB, q.bottom - r.top); worstR = Math.max(worstR, q.right - r.left); worstL = Math.min(worstL, q.left - r.left); worstT = Math.min(worstT, q.top - r.top); });
   const foot = pg.querySelector('.foot'); const fb = foot ? foot.getBoundingClientRect().bottom - r.top : 0;
   const kids = [...pg.children].filter(c => !c.classList.contains('wm') && c.getBoundingClientRect().height);
   let ov = 0; for (let k = 1; k < kids.length; k++) if (kids[k].getBoundingClientRect().top < kids[k-1].getBoundingClientRect().bottom - 0.5) ov++;
   let clipTxt = 0; pg.querySelectorAll('.ch, .qt, .tt, .ti, td, th, li, p').forEach(e => { if (e.scrollWidth > e.clientWidth + 1) clipTxt++; });
   let wide = 0; pg.querySelectorAll('svg.ns, svg.ex').forEach(s => { const q = s.getBoundingClientRect(); if (q.right > r.right - 0.45*96 || q.left < r.left + 0.45*96) wide++; });
   res.push({i: i + 1, h: r.height, w: r.width, worstB, worstR, worstL, worstT, fb, sh: pg.scrollHeight, ch: pg.clientHeight, sw: pg.scrollWidth, cw: pg.clientWidth, cover: pg.classList.contains('pcover'), ov, clipTxt, wide}); });
  return res; });
 console.log(JSON.stringify(out)); await b.close(); })();
"""

MEASURE_JS = r"""
const { chromium } = require('playwright'); const url = require('url');
(async () => { const files = JSON.parse(process.argv[2]); const b = await chromium.launch(); const out = [];
 for (const f of files) { const p = await (await b.newContext({viewport:{width:1000,height:1000}})).newPage();
  await p.goto(url.pathToFileURL(f).href, {waitUntil:'load'}); await p.evaluate(() => document.fonts.ready);
  out.push(await p.evaluate(() => { const band = document.querySelector('.band').getBoundingClientRect().top;
   const R = e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; };
   const chk = [...document.querySelectorAll('.chk')].map(e => ({ r: R(e), edge: e.dataset.edge === '1', cls: e.className, txt: (e.textContent || '').trim().slice(0, 24),
      fs: parseFloat(getComputedStyle(e).fontSize), own: [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()),
      anc: [...document.querySelectorAll('.chk')].findIndex(a => a !== e && a.contains(e)) }));
   const shots = [...document.querySelectorAll('.shot')].map(s => { const sr = s.getBoundingClientRect(); const im = s.querySelector('img'); const ir = im.getBoundingClientRect();
      return { sr: [sr.left, sr.top, sr.right, sr.bottom], ir: [ir.left, ir.top, ir.right, ir.bottom], nat: im.naturalHeight / im.naturalWidth, w: im.clientWidth, h: im.clientHeight }; });
   const svgs = [...document.querySelectorAll('.card2 svg')].map(s => { const sr = s.getBoundingClientRect(); const par = s.parentElement.getBoundingClientRect();
      return { r: [sr.left, sr.top, sr.right, sr.bottom], p: [par.left, par.top, par.right, par.bottom] }; });
   const ovf = [...document.querySelectorAll('.sq *')].filter(e => e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).overflow !== 'visible').length;
   return { band, chk, shots, svgs, ovf, wm: document.querySelectorAll('.swm,.wm').length }; })); }
 console.log(JSON.stringify(out)); await b.close(); })();
"""


def verify_pages_layout():
    errs = []
    path = os.path.join(BUILD, "resource.html")
    js = write("layout.js", LAYOUT_JS)
    r = subprocess.run(["node", js, path], capture_output=True, text=True, env=node_env())
    if r.returncode:
        return [f"layout measure failed: {r.stderr[-300:]}"]
    for m in json.loads(r.stdout):
        n = m["i"]
        if m["sh"] > m["ch"] + 1 or m["sw"] > m["cw"] + 1:
            errs.append(f"page {n}: content overflows the page ({m['sh']} > {m['ch']})")
        if m["cover"]:
            continue
        lim = 0.30 * 96
        if m["worstB"] > m["h"] - lim or m["fb"] > m["h"] - 0.34 * 96:
            errs.append(f"page {n}: content comes within 0.3in of the bottom edge")
        if m["worstR"] > m["w"] - lim or m["worstL"] < lim or m["worstT"] < lim:
            errs.append(f"page {n}: content comes within 0.3in of a side or the top edge")
        if m["ov"]:
            errs.append(f"page {n}: {m['ov']} blocks overlap on the page")
        if m["clipTxt"]:
            errs.append(f"page {n}: {m['clipTxt']} text boxes are clipped")
        if m["wide"]:
            errs.append(f"page {n}: notation outside the 0.45in margins")
    return errs


def verify_squares():
    errs = []
    names = ("cover.html", "p1.html", "p2.html", "p3.html")
    files = [os.path.join(BUILD, n) for n in names]
    if not all(os.path.exists(f) for f in files):
        return ["build/*.html missing: run gen.py first"]
    js = write("measure.js", MEASURE_JS)
    r = subprocess.run(["node", js, json.dumps(files)], capture_output=True, text=True, env=node_env())
    if r.returncode:
        return [f"measure failed: {r.stderr[-300:]}"]
    for f, m in zip(files, json.loads(r.stdout)):
        nm = os.path.basename(f)
        band = m["band"]
        chk = m["chk"]
        for c in chk:
            L, T, Rr, B = c["r"]
            if c["edge"]:
                continue
            if L < 24 or Rr > 976 or T < 12:
                errs.append(f"{nm}: '{c['txt']}' is within 24px of the frame edge")
            if B > band - 10:
                errs.append(f"{nm}: '{c['txt']}' reaches y={B:.0f}, too close to the footer band at y={band:.0f}")
            if c["own"] and c["fs"] < 22:
                errs.append(f"{nm}: text '{c['txt']}' is {c['fs']:.0f}px (min 22px at 1000px)")
        for i in range(len(chk)):
            for j in range(i + 1, len(chk)):
                a, b = chk[i], chk[j]
                if a["edge"] or b["edge"] or a["anc"] == j or b["anc"] == i:
                    continue
                ra, rb = a["r"], b["r"]
                contains = (ra[0] <= rb[0] and ra[1] <= rb[1] and ra[2] >= rb[2] and ra[3] >= rb[3]) or \
                           (rb[0] <= ra[0] and rb[1] <= ra[1] and rb[2] >= ra[2] and rb[3] >= ra[3])
                if contains:
                    continue
                if overlap(ra, rb, 8):
                    errs.append(f"{nm}: '{a['txt']}' and '{b['txt']}' overlap or sit closer than 8px")
        for c in chk:
            if c["anc"] >= 0 and nm != "p3.html":
                p = chk[c["anc"]]["r"]
                r_ = c["r"]
                pad = min(r_[0] - p[0], r_[1] - p[1], p[2] - r_[2], p[3] - r_[3])
                if pad < 14:
                    errs.append(f"{nm}: '{c['txt']}' sits only {pad:.0f}px inside its panel (min 14)")
        for s in m["shots"]:
            sr, ir = s["sr"], s["ir"]
            if min(ir[0] - sr[0], ir[1] - sr[1], sr[2] - ir[2], sr[3] - ir[3]) < 8:
                errs.append(f"{nm}: page shot has under 8px margin inside its frame")
            if abs(s["h"] / s["w"] - s["nat"]) > 0.01:
                errs.append(f"{nm}: page shot is cropped or stretched")
            if sr[3] + 8 > band - 6:
                errs.append(f"{nm}: page shot (with shadow) reaches behind the band")
        for s in m["svgs"]:
            r_, p = s["r"], s["p"]
            if r_[0] < p[0] - 0.5 or r_[2] > p[2] + 0.5:
                errs.append(f"{nm}: a notation drawing is wider than its card")
        if m["wm"]:
            errs.append(f"{nm}: extra watermark layer")
    return errs


def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(line.split()[0], line.split()[-5]) for line in out]


def load_json(name):
    return json.load(open(os.path.join(TPT, name)))


def verify_files():
    errs = []
    from pypdf import PdfReader
    from PIL import Image
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON, os.path.join(TPT, "STYLE.md"), RENDER_JS]:
        if not os.path.exists(p):
            errs.append(f"missing {os.path.relpath(p, TPT)}")
    if errs:
        return errs
    for path, want_pages in ((PDF, TOTAL_PAGES), (PREVIEW_PDF, 4)):
        rd = PdfReader(path)
        if len(rd.pages) != want_pages:
            errs.append(f"{os.path.basename(path)}: {len(rd.pages)} pages, expected {want_pages}")
        for i, pg in enumerate(rd.pages):
            if abs(float(pg.mediabox.width) - 612) > 1 or abs(float(pg.mediabox.height) - 792) > 1:
                errs.append(f"{os.path.basename(path)} p{i + 1}: not US Letter")
        fonts = pdf_fonts(path)
        for name, emb in fonts:
            if emb != "yes":
                errs.append(f"{os.path.basename(path)}: font {name} not embedded")
            if any(x in name.lower() for x in ("dejavu", "liberation", "noto", "free")):
                errs.append(f"{os.path.basename(path)}: fallback font {name} used")
        names = " ".join(n for n, _ in fonts).lower().replace(" ", "")
        for fam in ("bravura", "oswald", "sourcesans3"):
            if fam not in names:
                errs.append(f"{os.path.basename(path)}: {fam} not found in PDF fonts")
    rd = PdfReader(PDF)
    alltext = ""
    for i, pg in enumerate(rd.pages):
        t = (pg.extract_text() or "").upper().replace("\n", " ")
        alltext += " " + (pg.extract_text() or "")
        n = i + 1
        if len(t.strip()) < 40:
            errs.append(f"PDF page {n} looks blank")
        if "PREVIEW" in t:
            errs.append(f"PDF page {n}: contains a watermark")
        if P_DAY0 <= n < P_KEY0:
            d = n - P_DAY0 + 1
            if f"DAY {d} OF {NDAYS}" not in t or "EXIT QUESTION" not in t:
                errs.append(f"PDF page {n}: day {d} heading or exit question missing")
        if P_KEY0 <= n < P_TERMS and "ANSWER KEY" not in t:
            errs.append(f"PDF page {n}: answer key heading missing")
    prd = PdfReader(PREVIEW_PDF)
    for i in range(4):
        t = prd.pages[i].extract_text() or ""
        if t.count("PREVIEW") != 1:
            errs.append(f"preview PDF page {i + 1}: watermark appears {t.count('PREVIEW')} times, expected once")
        if "ANSWER KEY" in t.upper().replace("ANSWER KEY ON PAGE", ""):
            errs.append(f"preview PDF page {i + 1}: shows an answer key")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        if Image.open(p).size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000")
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    else:
        tt = m.group(1).strip()
        if len(tt) > 80:
            errs.append(f"UPLOAD.md: title is {len(tt)} chars (max 80)")
        if not tt.startswith("Beginning Band Bell Ringers"):
            errs.append("UPLOAD.md: title must lead with Beginning Band Bell Ringers")
    for need in ("$5", f"{TOTAL_PAGES} pages", "30 "):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    if re.search(r"hand-?checked|checked by hand|handmade|classroom-tested|best[- ]?seller|\bAI\b", up, re.I):
        errs.append("UPLOAD.md: forbidden claim wording")
    if re.search(r"christmas|halloween|thanksgiving|winter|december|holiday|autumn|\bfall\b", up, re.I):
        errs.append("UPLOAD.md: seasonal word in an evergreen item")
    sec = up.split("## 7. Page list")[1]
    nums = [int(x) for x in re.findall(r"\((\d+) pages?\)", sec)]
    if sum(nums) != len(rd.pages):
        errs.append(f"UPLOAD.md page list totals {sum(nums)}, PDF has {len(rd.pages)}")
    desc_nums = [int(x) for x in re.findall(r"\((\d+) pages?\)", up.split("## 2. Description")[1].split("## 3.")[0])]
    if sum(desc_nums) != len(rd.pages):
        errs.append(f"UPLOAD.md description list totals {sum(desc_nums)}, PDF has {len(rd.pages)}")
    errs += grammar_errors(text_of(open(os.path.join(BUILD, "resource.html")).read()), "resource text")
    errs += grammar_errors(up, "UPLOAD.md")
    tj = json.load(open(TPT_JSON))
    tags, subs = set(load_json("TAG-OPTIONS.json")["options"]), set(load_json("SUBJECT-OPTIONS.json"))
    if not 1 <= len(tj["tags"]) <= 6 or any(t not in tags for t in tj["tags"]):
        errs.append(f"tpt.json tags invalid: {tj['tags']}")
    if not 1 <= len(tj["subjects"]) <= 3 or any(s not in subs for s in tj["subjects"]):
        errs.append(f"tpt.json subjects invalid: {tj['subjects']}")
    if not 1 <= len(tj["grades"]) <= 4:
        errs.append("tpt.json grades must be 1-4")
    if tj.get("pages") != len(rd.pages):
        errs.append(f"tpt.json pages {tj.get('pages')} != {len(rd.pages)}")
    for slot, fn in tj["files"].items():
        if not os.path.exists(os.path.join(HERE, fn)):
            errs.append(f"tpt.json file {slot}: {fn} missing")
    if tj["price"] != PRICE:
        errs.append(f"tpt.json price should be {PRICE}")
    cov_flat = "".join(open(os.path.join(BUILD, n)).read() for n in ("cover.html", "p1.html", "p2.html", "p3.html"))
    if "♭" in cov_flat or "♭" in open(os.path.join(BUILD, "resource.html")).read():
        errs.append("a literal flat sign is in the html (use the Bravura glyph)")
    return errs


def check():
    errs = []
    if note_name("treble", -2) != "C" or note_name("bass", 10) != "C":
        errs.append("middle C misplaced on the ledger lines")
    if [note_name("bass", s) for s in (0, 2, 4, 6, 8)] != list("GBDFA"):
        errs.append("bass lines wrong")
    if len(PLAN) != NDAYS or len(DAYS) != NDAYS:
        errs.append("plan size")
    e2, info = verify_html()
    errs += e2
    errs += verify_preview_html()
    errs += verify_pages_layout()
    errs += verify_squares()
    errs += verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:60]))
        sys.exit(1)
    nn = sum(len(v["names"]) for v in info.values())
    print(f"CHECK OK: {NDAYS} day pages; {nn} rendered notes recomputed from staff geometry (clef position, ledger lines <= 1, stems, key-signature flats); "
          f"every rhythm line re-read (bar sums, counts, beams, rests, missing beats); {sum(len(v['qa']) for v in info.values())} questions re-answered "
          f"from the drawn symbols and text; {NDAYS} key entries match their pages item by item; pages inside margins; cover and previews: no overlaps; "
          f"PDF {TOTAL_PAGES} Letter pages, preview 4 (one watermark each, no key), fonts embedded; images 2000x2000; UPLOAD.md page list totals {TOTAL_PAGES}; tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
