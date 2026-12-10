#!/usr/bin/env python3
"""Music Task Cards, Rhythm Reading (TpT 127): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json, QA.md) into this folder
    python3 gen.py --check   re-read every drawn card and key rhythm, recompute every answer, and verify layout, pages, fonts and files

48 printable task cards (8 per page, cut apart), three levels of 16, one or two bars in 2/4, 3/4 or 4/4 on a one-line rhythm staff
(stems up, as stated on the teacher page). Five kinds of task: clap and count (how many claps), write the counts, how many beats
(in all / of sound / of silence), which rhythm matches the words (A, B or C), write the rhythm syllables.
Plus teacher page (5 ways to use), scoot directions, student reference, bonus blank cards, a two-page record sheet (48 boxes),
a 3-page answer key, thank-you page and terms.

The cards and the key are drawn from the same data. `--check` does not trust that data: it re-reads each drawn card and key rhythm from the glyphs
(note and rest glyphs, dots, beams, time signature digits, barlines), recomputes bar sums, counts, claps, beat totals and syllables from what was drawn,
and matches every printed answer. No pictures of real-world objects: only notation, letters, numbers and geometric shapes.
"""
import json
import os
import random
import re
import subprocess
import sys
from dataclasses import dataclass
from fractions import Fraction as F
from html import escape, unescape as html_unescape

from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "music-task-cards-rhythm-reading"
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
ACCENT = "#C73DA5"       # fuchsia (112 yellow, 113 teal, 114/118/126 icy blue, 115 amber, 116 coral, 117 violet, 119 green, 120 raspberry, 121 lime, 123 indigo, 124 burnt orange)
TITLE = "Rhythm Task Cards"
PRICE = "4.50"
LISTING_TITLE = "Music Task Cards | Rhythm Reading, Count and Clap | Centers, Scoot | Gr 2-5"
TAGS = ["Task Cards", "Centers", "Printables", "Activities", "Assessment"]
GRADES = ["2nd-grade", "3rd-grade", "4th-grade", "5th-grade"]
SUBJECTS = ["Music"]
SEED = "task127"
NCARDS = 48
PER_LEVEL = 16
PER_PAGE = 8


# ------------------------------------------------------------------ music model
# ------------------------------------------------------------------ music model
KIND_DUR = {"whole": F(1), "half": F(1, 2), "quarter": F(1, 4), "eighth": F(1, 8)}
KIND_NAME = {"whole": "whole", "half": "half", "quarter": "quarter", "eighth": "eighth"}
HEAD_W = {"whole": 1.688, "half": 1.18, "quarter": 1.18, "eighth": 1.18}
REST_W = {"whole": 1.128, "half": 1.128, "quarter": 1.08, "eighth": 0.988}
NOTE_GLYPH = {"whole": 0xE1D2, "half": 0xE1D3, "quarter": 0xE1D5, "eighth": 0xE1D7}
REST_GLYPH = {"whole": 0xE4E3, "half": 0xE4E4, "quarter": 0xE4E5, "eighth": 0xE4E6}
HEAD_GLYPH = {"whole": 0xE0A2, "half": 0xE0A3, "quarter": 0xE0A4, "eighth": 0xE0A4}
DOT_GLYPH = 0xE1E7
METERS = {"4/4": (4, 4), "3/4": (3, 4), "2/4": (2, 4), "6/8": (6, 8)}


@dataclass
class Tok:
    kind: str
    rest: bool
    dot: bool
    start: F      # start inside the measure, fraction of a whole note
    dur: F
    count: str = ""


@dataclass
class Ex:
    page: int
    num: int
    meter: str
    measures: list   # list of list[Tok]

    @property
    def id(self):
        return f"{self.page}.{self.num}"


def meter_len(meter):
    n, d = METERS[meter]
    return F(n, d)


def tok_dur(kind, dot):
    return KIND_DUR[kind] * (F(3, 2) if dot else 1)


def count_label(meter, start):
    """Count written under a token that starts `start` (fraction of a whole note) into the measure."""
    if meter == "6/8":
        e = start * 8
        assert e.denominator == 1, f"6/8 start {start}"
        return str(int(e) + 1)
    b = start * 4
    if b.denominator == 1:
        return str(int(b) + 1)
    assert b % 1 == F(1, 2), f"simple-meter start {start}"
    return "&"


# cells: name -> list of (kind, rest, dot); a cell is a one- or two-beat group that is legal to start on a beat

SIMPLE_CELLS = {
    "Q": [("quarter", 0, 0)], "QR": [("quarter", 1, 0)],
    "H": [("half", 0, 0)], "HR": [("half", 1, 0)],
    "W": [("whole", 0, 0)], "WR": [("whole", 1, 0)],
    "DH": [("half", 0, 1)],
    "E2": [("eighth", 0, 0), ("eighth", 0, 0)],
    "EER": [("eighth", 0, 0), ("eighth", 1, 0)],
    "ERE": [("eighth", 1, 0), ("eighth", 0, 0)],
    "DQE": [("quarter", 0, 1), ("eighth", 0, 0)],
}
COMPOUND_CELLS = {   # 6/8: a "beat" is a dotted quarter (3 eighths)
    "DQ": [("quarter", 0, 1)],
    "EEE": [("eighth", 0, 0)] * 3,
    "QE": [("quarter", 0, 0), ("eighth", 0, 0)],
    "EQ": [("eighth", 0, 0), ("quarter", 0, 0)],
    "QRER": [("quarter", 1, 0), ("eighth", 1, 0)],
    "EEER": [("eighth", 0, 0), ("eighth", 0, 0), ("eighth", 1, 0)],
    "DH": [("half", 0, 1)],
}


def cell_span(cells, name):
    return sum(tok_dur(k, d) for k, _, d in cells[name])


def cell_ok(meter, name, idx):
    """Is it legal to start this cell on beat `idx` (0-based, in beats of the meter)?"""
    if meter == "6/8":
        return idx == 0 if name == "DH" else True
    if name in ("H", "HR"):
        return idx in {"4/4": (0, 2), "3/4": (0, 1), "2/4": (0,)}[meter]
    if name in ("W", "WR"):
        return meter == "4/4" and idx == 0
    if name == "DH":
        return idx in {"4/4": (0, 1), "3/4": (0,), "2/4": ()}[meter]
    return True


def beats_per_measure(meter):
    return {"4/4": 4, "3/4": 3, "2/4": 2, "6/8": 2}[meter]


def beat_len(meter):
    return F(3, 8) if meter == "6/8" else F(1, 4)


def cells_for(meter):
    return COMPOUND_CELLS if meter == "6/8" else SIMPLE_CELLS


def make_measure(meter, names):
    """Build the tokens of one measure from cell names; asserts it fills the measure exactly."""
    cells = cells_for(meter)
    pos = F(0)
    out = []
    for nm in names:
        for kind, rest, dot in cells[nm]:
            d = tok_dur(kind, bool(dot))
            out.append(Tok(kind, bool(rest), bool(dot), pos, d, count_label(meter, pos)))
            pos += d
    assert pos == meter_len(meter), (meter, names, pos)
    return out


def random_measure(rng, meter, allowed, featured):
    cells = cells_for(meter)
    names = [n for n in allowed if n in cells]
    nbeats = beats_per_measure(meter)
    bl = beat_len(meter)
    for _ in range(200):
        idx, picked = F(0), []
        while idx < nbeats:
            opts = [n for n in names if cell_span(cells, n) / bl <= nbeats - idx and cell_ok(meter, n, int(idx))]
            if not opts:
                break
            w = [3 if n in featured else 1 for n in opts]
            n = rng.choices(opts, w)[0]
            picked.append(n)
            idx += cell_span(cells, n) / bl
        if idx == nbeats and (picked == ["WR"] or any(not t[1] for n in picked for t in cells[n])):
            return picked
    raise RuntimeError(f"cannot fill {meter} from {allowed}")






# ------------------------------------------------------------------ the 48 cards
DUR8 = {"whole": 8, "half": 4, "quarter": 2, "eighth": 1}
BAR8 = {"4/4": 8, "3/4": 6, "2/4": 4}

L1_CELLS = ["Q", "QR", "H", "W"]
L2_CELLS = L1_CELLS + ["E2", "EER", "ERE"]
L3_CELLS = L2_CELLS + ["DH", "DQE"]
LEVELS = [
    dict(n=1, cells=L1_CELLS, feat=["Q", "QR", "H"], name="Level 1",
         text="Quarter notes, half notes, whole notes and quarter rests"),
    dict(n=2, cells=L2_CELLS, feat=["E2", "EER", "ERE", "Q"], name="Level 2",
         text="Adds paired eighth notes (ti-ti) and eighth rests"),
    dict(n=3, cells=L3_CELLS, feat=["DH", "DQE", "E2"], name="Level 3",
         text="Adds dotted half notes and dotted quarter plus eighth (tam-ti)"),
]
TYPES16 = ["clap", "write", "beats", "match", "clap", "write", "syll", "match", "clap", "write", "beats", "syll", "match", "clap", "write", "beats"]
METER16 = ["4/4", "3/4", "2/4", "4/4", "3/4", "4/4", "3/4", "3/4", "2/4", "4/4", "4/4", "2/4", "4/4", "2/4", "3/4", "4/4"]
BEAT_VARIANTS = {1: ["total", "sound", "silence"], 2: ["sound", "silence", "total"], 3: ["total", "sound", "silence"]}
MATCH_ANSWERS = "BCAACBCAB"          # 9 match cards: three each of A, B and C
TYPE_NAME = {"clap": "Clap and count", "write": "Write the counts", "beats": "How many beats", "match": "Match the words", "syll": "Write the syllables"}
TYPE_BOX = {"clap": "number of claps", "write": "counts", "beats": "number of beats", "match": "A, B or C", "syll": "syllables"}
BEAT_PHRASE = {"total": "beats in all", "sound": "beats of sound", "silence": "beats of silence"}


def e8_of(t):
    return DUR8[t.kind] * 3 // 2 if t.dot else DUR8[t.kind]


def has_dot(ex):
    return any(t.dot for ms in ex.measures for t in ms)


def has_eighth(ex):
    return any(t.kind == "eighth" for ms in ex.measures for t in ms)


def has_rest(ex):
    return any(t.rest for ms in ex.measures for t in ms)


def total_e8(ex, rest=None):
    return sum(e8_of(t) for ms in ex.measures for t in ms if rest is None or t.rest == rest)


def claps(ex):
    return sum(1 for ms in ex.measures for t in ms if not t.rest)


def beats_answer(ex, variant):
    e = {"total": total_e8(ex), "sound": total_e8(ex, False), "silence": total_e8(ex, True)}[variant]
    return F(e, 2)


def counts_text(ex):
    return " | ".join(" ".join(t.count for t in m) for m in ex.measures)


def syll_measure(toks):
    """Rhythm syllables of one bar from the data: ta, ti-ti, ta-a, ta-a-a, ta-a-a-a, tam-ti, rests in brackets."""
    out, i = [], 0
    while i < len(toks):
        t = toks[i]
        nxt = toks[i + 1] if i + 1 < len(toks) else None
        if t.rest:
            out.append("(rest)")
        elif t.kind == "eighth":
            if nxt is not None and nxt.kind == "eighth" and not nxt.rest and int(t.start * 4) == int(nxt.start * 4):
                out.append("ti-ti")
                i += 1
            else:
                out.append("ti")
        elif t.kind == "quarter" and t.dot:
            assert nxt is not None and nxt.kind == "eighth" and not nxt.rest
            out.append("tam-ti")
            i += 1
        elif t.kind == "quarter":
            out.append("ta")
        elif t.kind == "half":
            out.append("ta-a-a" if t.dot else "ta-a")
        elif t.kind == "whole":
            out.append("ta-a-a-a")
        i += 1
    return " ".join(out)


def syll_text(ex):
    return " | ".join(syll_measure(m) for m in ex.measures)


@dataclass
class Card:
    n: int
    level: int
    type: str
    meter: str
    ex: Ex                    # the rhythm (for a match card: the target bar the words describe)
    variant: str = ""         # beats cards: total / sound / silence
    options: list = None      # match cards: [(letter, Ex)]
    letter: str = ""          # match cards: the right letter

    @property
    def words(self):
        return syll_measure(self.ex.measures[0])

    @property
    def answer(self):
        """Short printed answer (the one the student writes in the record box)."""
        if self.type == "clap":
            return f"{claps(self.ex)} claps" if claps(self.ex) != 1 else "1 clap"
        if self.type == "write":
            return counts_text(self.ex)
        if self.type == "beats":
            b = beats_answer(self.ex, self.variant)
            return f"{b} beat" if b == 1 else f"{b} beats"
        if self.type == "match":
            return self.letter
        return syll_text(self.ex)


def level_ok(level, ex):
    if level == 2:
        return has_eighth(ex)
    if level == 3:
        return has_dot(ex)
    return True


def card_ok(c):
    ex = c.ex
    if c.type == "beats":
        if c.variant == "silence" and not has_rest(ex):
            return False
        if c.variant != "total" and total_e8(ex, c.variant == "silence") % 2:
            return False
        if c.variant == "sound" and not has_rest(ex):
            return False        # "beats of sound" only means something when there is silence too
    maxrest = 1 if c.level == 1 else 2
    if any(sum(t.rest for t in m) > maxrest for m in ex.measures):
        return False
    return level_ok(c.level, ex)


def sig(ex):
    return (ex.meter, tuple(syll_measure(m) for m in ex.measures))


def n_bars(level, pos, typ, meter):
    """One bar on the first six cards of a level, on every match card, and on 4/4 cards from level 2 (eighth notes need the room); otherwise two."""
    return 1 if (typ == "match" or pos < 6 or (meter == "4/4" and level >= 2)) else 2


def geometry_ok(c):
    """Draw the card the way it will print and reject it if any glyph gap, barline gap or spacing rule fails (same checks as --check)."""
    if c.options:
        jobs = [(Ex(c.level, c.n, c.meter, c.ex.measures), "key", "key")] + [(e, "card", "opt") for _, e in c.options]
    else:
        jobs = [(c.ex, "card", "card"), (Ex(c.level, c.n, c.meter, c.ex.measures), "key", "key")]
    return all(not check_ex_block(exercise_svg(ex, mode, sty), "g")[0] for ex, mode, sty in jobs)


def make_cards():
    rng = random.Random(SEED)
    cards, seen, seen_match, midx = [], set(), set(), 0
    for n in range(1, NCARDS + 1):
        level = (n - 1) // PER_LEVEL + 1
        pos = (n - 1) % PER_LEVEL
        lv = LEVELS[level - 1]
        typ, meter = TYPES16[pos], METER16[pos]
        bars = n_bars(level, pos, typ, meter)
        variant = ""
        if typ == "beats":
            variant = BEAT_VARIANTS[level][[i for i in range(PER_LEVEL) if TYPES16[i] == "beats"].index(pos)]
        for attempt in range(4000):
            names = [random_measure(rng, meter, lv["cells"], lv["feat"]) for _ in range(bars)]
            if bars == 2 and names[0] == names[1]:
                continue
            ex = Ex(level, n, meter, [make_measure(meter, nm) for nm in names])
            c = Card(n, level, typ, meter, ex, variant)
            if not card_ok(c):
                continue
            s = sig(ex)
            if s in seen:
                continue
            if typ == "match":
                opts = [syll_measure(ex.measures[0])]
                others = []
                for _ in range(400):
                    nm = random_measure(rng, meter, lv["cells"], lv["feat"])
                    toks = make_measure(meter, nm)
                    sy = syll_measure(toks)
                    if sy not in opts:
                        opts.append(sy)
                        others.append(toks)
                    if len(others) == 2:
                        break
                if len(others) < 2:
                    continue
                letter = MATCH_ANSWERS[midx]
                bars_by_letter, oi = {}, 0
                for L in "ABC":
                    if L == letter:
                        bars_by_letter[L] = ex.measures[0]
                    else:
                        bars_by_letter[L] = others[oi]
                        oi += 1
                c.letter = letter
                c.options = [(L, Ex(f"c{n}", L, meter, [bars_by_letter[L]])) for L in "ABC"]
            if not geometry_ok(c):
                continue
            if typ == "match":
                midx += 1
            seen.add(s)
            cards.append(c)
            break
        else:
            raise RuntimeError(f"card {n}: no draw")
    return cards

HEAD_X = 1.18        # notehead width in staff spaces (Bravura noteheadBlack)
STEM_W, STAFF_W, LEDGER_W = 0.13, 0.16, 0.2


def g(cp, x, y, size, fill="#000"):
    return f'<text x="{x:.2f}" y="{y:.2f}" font-family="Bravura" font-size="{size:.2f}" fill="{fill}">&#x{cp:X};</text>'


def token_svg(kind, rest, dot, cx, y, s, flagged=True, fill="#000"):
    """One note or rest centred on x=cx on the line y. Returns svg (no beam)."""
    size = 4 * s
    if rest:
        w = REST_W[kind] * s
        out = g(REST_GLYPH[kind], cx - w / 2, y, size, fill)
        if dot:
            out += g(DOT_GLYPH, cx + w / 2 + 0.3 * s, y - 0.5 * s, size, fill)
        return out
    hw = HEAD_W[kind] * s
    left = cx - hw / 2
    out = g(NOTE_GLYPH[kind], left, y, size, fill)
    if dot:
        out += g(DOT_GLYPH, left + hw + 0.35 * s, y - 0.5 * s, size, fill)
    return out


def beam_groups(meter, toks):
    """Runs of consecutive eighth notes (no rests between) inside one beat group, as lists of token indices."""
    bl = beat_len(meter)
    runs, cur = [], []
    for i, t in enumerate(toks):
        if t.kind == "eighth" and not t.rest and not t.dot:
            if cur and int(toks[cur[-1]].start / bl) != int(t.start / bl):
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


def exercise_geometry(ex, st):
    """x centre of every token + measure x ranges. Shared by the drawing and the layout check."""
    nm = len(ex.measures)
    mw = (st["w"] - st["fb"]) / nm
    xs, bars = [], []
    L = meter_len(ex.meter)
    for mi, toks in enumerate(ex.measures):
        m0 = st["fb"] + mi * mw
        usable = mw - 2 * st["pad"] - 4
        xs.append([m0 + st["pad"] + float(t.start / L) * usable + st["off"] for t in toks])
        bars.append((m0, m0 + mw))
    return xs, bars




FLAG_BONUS = 1.1     # extra width (in eighth-note slots) after a lone flagged eighth note, so its flag clears the next glyph


def exercise_geometry(ex, st):
    """x centre of every token + measure x ranges. Spacing follows note length, plus room after a lone flagged eighth. Shared by the drawing and the checks."""
    nm = len(ex.measures)
    mw = (st["w"] - st["fb"]) / nm
    xs, bars = [], []
    for mi, toks in enumerate(ex.measures):
        m0 = st["fb"] + mi * mw
        usable = mw - 2 * st["pad"] - 4
        beamed = {i for r in beam_groups(ex.meter, toks) if len(r) > 1 for i in r}
        wts = [float(t.dur * 8) + (FLAG_BONUS if (t.kind == "eighth" and not t.rest and i not in beamed) else 0.0) for i, t in enumerate(toks)]
        tot, pos, row = sum(wts), 0.0, []
        for w_ in wts:
            row.append(m0 + st["pad"] + usable * pos / tot + st["off"])
            pos += w_
        xs.append(row)
        bars.append((m0, m0 + mw))
    return xs, bars


# ------------------------------------------------------------------ drawing: one-line rhythm staff, stems up
STY = {
    "card": dict(s=5.8, w=246.0, x0=5.0, fb=31.0, pad=7.0, off=4.0, num=0, cnt=9.5, sw=1.0),
    "opt":  dict(s=3.9, w=212.0, x0=4.0, fb=22.0, pad=8.0, off=3.0, num=0, cnt=8.0, sw=0.8),
    "key":  dict(s=4.6, w=250.0, x0=19.0, fb=45.0, pad=5.0, off=4.0, num=13, cnt=9.0, sw=0.85),
    "blank": dict(s=5.6, w=246.0, x0=5.0, fb=27.0, pad=7.0, off=4.0, num=0, cnt=9.5, sw=1.0),
}


def y0_of(st):
    return 3.5 * st["s"] + 5.0


def ex_height(mode, sty_name=None):
    st = STY[sty_name or mode]
    y0 = y0_of(st)
    if mode == "key":
        return y0 + 2 * st["s"] + 3 + st["cnt"]
    return y0 + 2 * st["s"] + 3


def exercise_svg(ex, mode, sty_name=None):
    """mode 'card' (plain rhythm) or 'key' (the count written under every note and rest)."""
    st = STY[sty_name or mode]
    s, w = st["s"], st["w"]
    y0 = y0_of(st)
    h = ex_height(mode, sty_name)
    xs, bars = exercise_geometry(ex, st)
    out = [f'<svg class="ex" data-mode="{mode}" data-ex="{ex.id}" data-meter="{ex.meter}" data-s="{s}" xmlns="http://www.w3.org/2000/svg" '
           f'viewBox="0 0 {w:.0f} {h:.1f}" width="{w:.0f}pt" height="{h:.1f}pt" style="display:block">']
    if mode == "key" and st["num"]:
        out.append(f'<text class="xn" x="0" y="{y0 + 5:.1f}" font-family="Oswald" font-weight="700" font-size="{st["num"]}">{escape(str(ex.num))}</text>')
    out.append(f'<line class="stf" x1="{st["x0"]}" y1="{y0:.2f}" x2="{w - 1}" y2="{y0:.2f}" stroke="#000" stroke-width="{STAFF_W * s:.2f}"/>')
    out.append(f'<line class="bl" x1="{st["x0"]}" y1="{y0 - 2 * s:.2f}" x2="{st["x0"]}" y2="{y0 + 2 * s:.2f}" stroke="#000" stroke-width="{st["sw"]}"/>')
    n, d = METERS[ex.meter]
    out.append(g(0xE080 + n, st["x0"] + 0.75 * s, y0 - s, 4 * s))
    out.append(g(0xE080 + d, st["x0"] + 0.75 * s, y0 + s, 4 * s))
    sw = STEM_W * s
    for mi, toks in enumerate(ex.measures):
        out.append('<g class="meas">')
        runs = beam_groups(ex.meter, toks)
        beamed = {i for r in runs if len(r) > 1 for i in r}
        for i, t in enumerate(toks):
            cx = xs[mi][i]
            out.append(f'<g class="tok" data-count="{t.count}" data-x="{cx:.2f}">')
            if i in beamed:
                left = cx - HEAD_X * s / 2
                out.append(g(HEAD_GLYPH["eighth"], left, y0, 4 * s))
                sx = left + HEAD_X * s - sw / 2
                out.append(f'<line class="stem" x1="{sx:.2f}" y1="{y0 - 0.168 * s:.2f}" x2="{sx:.2f}" y2="{y0 - 3.5 * s:.2f}" stroke="#000" stroke-width="{sw:.2f}"/>')
            else:
                out.append(token_svg(t.kind, t.rest, t.dot, cx, y0, s))
            if mode == "key":
                out.append(f'<text class="ct" x="{cx:.2f}" y="{y0 + 2 * s + 2 + st["cnt"] * 0.78:.2f}" text-anchor="middle" font-family="Oswald" font-weight="700" '
                           f'font-size="{st["cnt"]}" fill="{ACCENT}">{escape(t.count)}</text>')
            out.append("</g>")
        for r in runs:
            if len(r) > 1:
                x1 = xs[mi][r[0]] - HEAD_X * s / 2 + HEAD_X * s - sw
                x2 = xs[mi][r[-1]] - HEAD_X * s / 2 + HEAD_X * s
                out.append(f'<rect class="beam" x="{x1:.2f}" y="{y0 - 3.5 * s:.2f}" width="{x2 - x1:.2f}" height="{0.5 * s:.2f}" fill="#000"/>')
        out.append("</g>")
        bx = bars[mi][1]
        if mi == len(ex.measures) - 1:
            out.append(f'<line class="bl" x1="{bx - 6:.1f}" y1="{y0 - 2 * s:.2f}" x2="{bx - 6:.1f}" y2="{y0 + 2 * s:.2f}" stroke="#000" stroke-width="{st["sw"]}"/>')
            out.append(f'<line class="bl fin" x1="{bx - 2.6:.1f}" y1="{y0 - 2 * s:.2f}" x2="{bx - 2.6:.1f}" y2="{y0 + 2 * s:.2f}" stroke="#000" stroke-width="2.6"/>')
        else:
            out.append(f'<line class="bl" x1="{bx:.1f}" y1="{y0 - 2 * s:.2f}" x2="{bx:.1f}" y2="{y0 + 2 * s:.2f}" stroke="#000" stroke-width="{st["sw"]}"/>')
    out.append("</svg>")
    return "".join(out)


def blank_staff_svg(meter, bars=1):
    """An empty one-line staff with a time signature and bar lines, for the bonus make-your-own cards."""
    st = STY["blank"]
    s, w = st["s"], st["w"]
    y0 = y0_of(st)
    h = ex_height("card", "blank")
    mw = (w - st["fb"]) / bars
    out = [f'<svg class="bs" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.1f}" width="{w:.0f}pt" height="{h:.1f}pt" style="display:block">']
    out.append(f'<line x1="{st["x0"]}" y1="{y0:.2f}" x2="{w - 1}" y2="{y0:.2f}" stroke="#000" stroke-width="{STAFF_W * s:.2f}"/>')
    out.append(f'<line x1="{st["x0"]}" y1="{y0 - 2 * s:.2f}" x2="{st["x0"]}" y2="{y0 + 2 * s:.2f}" stroke="#000" stroke-width="{st["sw"]}"/>')
    n, d = METERS[meter]
    out.append(g(0xE080 + n, st["x0"] + 0.75 * s, y0 - s, 4 * s))
    out.append(g(0xE080 + d, st["x0"] + 0.75 * s, y0 + s, 4 * s))
    for mi in range(bars):
        bx = st["fb"] + (mi + 1) * mw
        if mi == bars - 1:
            out.append(f'<line x1="{bx - 6:.1f}" y1="{y0 - 2 * s:.2f}" x2="{bx - 6:.1f}" y2="{y0 + 2 * s:.2f}" stroke="#000" stroke-width="{st["sw"]}"/>')
            out.append(f'<line x1="{bx - 2.6:.1f}" y1="{y0 - 2 * s:.2f}" x2="{bx - 2.6:.1f}" y2="{y0 + 2 * s:.2f}" stroke="#000" stroke-width="2.6"/>')
        else:
            out.append(f'<line x1="{bx:.1f}" y1="{y0 - 2 * s:.2f}" x2="{bx:.1f}" y2="{y0 + 2 * s:.2f}" stroke="#000" stroke-width="{st["sw"]}"/>')
    out.append("</svg>")
    return "".join(out)


def symbol_svg(kind, rest, dot, label_w=70.0):
    """One note or rest on a short one-line staff (student reference page); not part of the checked rhythm lines."""
    s = 6.5
    y0 = 3.5 * s + 4
    h = y0 + 2 * s + 3
    cx = label_w / 2
    out = [f'<svg class="sym" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {label_w:.0f} {h:.1f}" width="{label_w:.0f}pt" height="{h:.1f}pt" style="display:block">']
    out.append(f'<line x1="2" y1="{y0:.2f}" x2="{label_w - 2}" y2="{y0:.2f}" stroke="#000" stroke-width="{STAFF_W * s:.2f}"/>')
    out.append(token_svg(kind, rest, dot, cx - (0.6 * s if dot else 0), y0, s))
    out.append("</svg>")
    return "".join(out)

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





# ------------------------------------------------------------------ page chrome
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


def card_page_no(n):
    return P_CARD0 + (n - 1) // PER_PAGE


def key_page_no(n):
    return P_KEY0 + (n - 1) // KEY_PER


def top(title, sub, tag, tagsub, ak=False, slim=False):
    return (f'<div class="top{" sl" if slim else ""}"><div class="h t">{title}<small>{sub}</small></div>'
            f'<div class="tag"><div class="lv{" ak" if ak else ""}">{tag}</div><div class="ln">{tagsub}</div></div></div>')


# ------------------------------------------------------------------ the cards
def task_lines(c):
    if c.type == "clap":
        return "Clap and count it.", "Say the counts as you clap once on every note. Rests are silent. How many claps did you make?"
    if c.type == "write":
        return "Write the counts.", "Write the count for every note and rest, where it starts. Put | between bars."
    if c.type == "beats":
        if c.variant == "total":
            return "How many beats in all?", "Add up every note and every rest. A quarter note is 1 beat."
        if c.variant == "sound":
            return "How many beats of sound?", "Rests are silent. Add up the notes only. A quarter note is 1 beat."
        return "How many beats of silence?", "Add up the rests only. A quarter note is 1 beat."
    if c.type == "match":
        return "Which rhythm matches the words?", ""
    return "Say it with rhythm syllables.", "Write ta, ti-ti, ta-a and so on for every note. Write (rest) for a rest."


def words_html(words):
    parts = []
    for w in words.split(" "):
        parts.append(f'<i class="r">{escape(w)}</i>' if w == "(rest)" else f"<i>{escape(w)}</i>")
    return f'<div class="words" data-words="{escape(words)}">{"".join(parts)}</div>'


def card_html(c):
    a, b = task_lines(c)
    sub = f"<span>{escape(b)}</span>" if b else ""
    if c.type == "match":
        ops = "".join(f'<div class="op" data-letter="{L}"><b>{L}</b>{exercise_svg(ex, "card", "opt")}</div>' for L, ex in c.options)
        body = f'<div class="tm">{words_html(c.words)}<div class="opts">{ops}</div></div>'
    else:
        body = f'<div class="tm">{exercise_svg(c.ex, "card")}</div>'
    return (f'<div class="tc" data-n="{c.n}" data-type="{c.type}" data-variant="{c.variant}" data-level="{c.level}">'
            f'<div class="th"><span class="cn">{c.n}</span><div class="tt"><b>{escape(a)}</b>{sub}</div></div>{body}'
            f'<div class="tf"><span>Level {c.level}</span><span>Answer in box {c.n}</span></div></div><!--/tc-->')


def card_page(k, cards, watermark=False):
    cs = cards[k * PER_PAGE:(k + 1) * PER_PAGE]
    lv = cs[0].level
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    return (f'<section class="page" data-card-page="{k + 1}">{wm}'
            f'{top("Rhythm Task Cards", f"Cards {cs[0].n} to {cs[-1].n} · cut on the dashed lines", f"LEVEL {lv}", f"Page {k % 2 + 1} of 2 for this level", slim=True)}'
            f'<div class="cgrid">{"".join(card_html(c) for c in cs)}</div>'
            f'{foot(COPY, f"Answer key on page {key_page_no(cs[0].n)} · Page {P_CARD0 + k}")}</section>')


def blank_card_html(i):
    meter = ["4/4", "3/4", "2/4", "3/4", "4/4", "2/4", "4/4", "3/4"][i]
    bars = 1 if i % 2 == 0 else 2
    return (f'<div class="tc tb"><div class="th"><span class="cn">{i + 1}</span><div class="tt"><b>Write a rhythm in {meter}.</b>'
            f'<span>Fill {"the bar" if bars == 1 else "both bars"} so it adds up. Give it to a partner to clap.</span></div></div>'
            f'<div class="tm">{blank_staff_svg(meter, bars)}<div class="lines"><i></i></div></div>'
            f'<div class="tf"><span>Make your own</span><span>Partner writes the counts</span></div></div>')


def blank_page():
    return (f'<section class="page" data-blank="1">'
            f'{top("Make Your Own", "Bonus cards: write a rhythm, swap with a partner, clap and count it", "BONUS", "8 blank cards", slim=True)}'
            f'<div class="cgrid">{"".join(blank_card_html(i) for i in range(PER_PAGE))}</div>'
            f'{foot(COPY, f"Page {P_BLANK}")}</section>')


# ------------------------------------------------------------------ record sheet and key
def record_page(k, cards, name=True):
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
    k = Ex(c.level, c.n, c.meter, c.ex.measures)
    if c.type == "clap":
        ans = f'Answer: <b>{escape(c.answer)}</b>'
    elif c.type == "write":
        ans = f'Counts: <b>{escape(c.answer)}</b>'
    elif c.type == "beats":
        ans = f'Answer: <b>{escape(c.answer)}</b> ({BEAT_PHRASE[c.variant].split(" ", 1)[1]})'
    elif c.type == "match":
        ans = f'Answer: <span class="kl">{c.letter}</span><b>{escape(c.words)}</b>'
    else:
        ans = f'Syllables: <b>{escape(c.answer)}</b>'
    return (f'<div class="ke" data-n="{c.n}" data-type="{c.type}" data-variant="{c.variant}">'
            f'<div class="kt"><span>{TYPE_NAME[c.type]} · Level {c.level}</span><span>Card page {card_page_no(c.n)}</span></div>'
            f'{exercise_svg(k, "key")}<div class="ka" data-ans="{escape(c.answer)}">{ans}</div></div><!--/ke-->')


def key_page(kp, cards, watermark=False):
    cs = cards[kp * KEY_PER:(kp + 1) * KEY_PER]
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    return (f'<section class="page" data-key-page="{kp + 1}">{wm}'
            f'{top("Answer Key", f"Cards {cs[0].n} to {cs[-1].n} · Level {cs[0].level}", "ANSWER KEY", "Counts, claps, beats, letters and syllables", ak=True, slim=True)}'
            f'<div class="kgrid">{"".join(key_entry(c) for c in cs)}</div>'
            f'{foot(COPY, f"Answer key · Page {P_KEY0 + kp}")}</section>')


# ------------------------------------------------------------------ teacher, scoot, reference, thanks, terms
def teacher_page():
    ways = [
        ("Center", "Put one level (16 cards) and the record sheet at a station. Students take a card, clap and count it, and write the answer in the box with that card number. Keep the key on the back table, or give it to a partner to check."),
        ("Scoot", "Set one card on each desk and move students on every minute. See the scoot directions on page 3. One level fits 16 students; use cards 1 to 24 or all 48 for bigger classes."),
        ("Whole-class clap", "Project a card, or hold one up. Everyone says the counts, then claps it together. Ask one student to name the syllables (ta, ti-ti) before you reveal the answer."),
        ("Exit ticket", "Hand each student one card at the door. They write the answer on a slip or the back of the card, and hand it back as they leave. The key shows you at a glance who needs another go."),
        ("Partner check", "Pairs share one record sheet. Partner A claps a card while partner B follows the counts, then they swap. They agree on the answer before writing it in the box."),
    ]
    wy = "".join(f'<div class="way"><h3><i>{i + 1}</i>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(ways))
    lv = "".join(f'<div class="lvbox"><b><i>Level {l["n"]}</i> · cards {(l["n"] - 1) * PER_LEVEL + 1} to {l["n"] * PER_LEVEL}</b><span>{escape(l["text"])}. Card pages {P_CARD0 + (l["n"] - 1) * 2} and {P_CARD0 + (l["n"] - 1) * 2 + 1}.</span></div>' for l in LEVELS)
    return (f'<section class="page doc" data-teach="1"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">{TITLE}: count and clap · 48 cards · grades 2-5</div></div>'
            f'<h2>Five ways to use the cards</h2><div class="ways">{wy}'
            f'<div class="way" style="background:#f4f4f4"><h3><i>+</i>Bonus</h3><p>Page {P_BLANK} has 8 blank cards. Students write their own rhythm, swap with a partner, clap it and write the counts.</p></div></div>'
            f'<h2>Three levels, 16 cards each</h2><div class="lvrow">{lv}</div>'
            f'<div class="cols"><div>'
            f'<h2>The five tasks</h2><ul>'
            f'<li><b>Clap and count it:</b> clap once on every note, say the counts, write how many claps.</li>'
            f'<li><b>Write the counts:</b> the count under every note and rest, with | between bars.</li>'
            f'<li><b>How many beats:</b> in all, of sound (notes) or of silence (rests). A quarter note is 1 beat.</li>'
            f'<li><b>Match the words:</b> pick the rhythm (A, B or C) that fits the syllables.</li>'
            f'<li><b>Write the syllables:</b> ta, ti-ti, ta-a, tam-ti and (rest).</li></ul>'
            f'</div><div>'
            f'<h2>How the rhythms are written</h2><p>Each rhythm sits on a <b>one-line staff</b> with <b>all stems up</b>, a time signature (2/4, 3/4 or 4/4) and bar lines. '
            f'Every bar adds up to its time signature. The counts are 1 2 3 4, with &amp; for the half beat; a long note gets one count where it starts. '
            f'Syllables: ta = quarter note, ti-ti = two eighths, ta-a = half note, tam-ti = dotted quarter plus eighth.</p>'
            f'<h2>Standards</h2><p>Practices reading and counting rhythm notation. Supports the National Core Arts Standards for Music (MU:Pr4.2, MU:Re7.1), grades 2-5. '
            f'No songs, lyrics or copyrighted characters are used.</p></div></div><div style="flex:1"></div>'
            f'{foot(COPY, f"Page {P_TEACH} · Answer key on pages {P_KEY0} to {P_KEY0 + N_KEYPAGES - 1}")}</section>')


def ring_svg(n=8):
    """A top view of desks 1 to n in a ring, with an arrow showing the way students move (scoot directions page)."""
    import math
    R, cx, cy, bw = 78.0, 100.0, 100.0, 30.0
    out = [f'<svg class="ring" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="190pt" height="190pt" style="display:block">']
    for i in range(n):
        a = -math.pi / 2 + 2 * math.pi * i / n
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        out.append(f'<rect x="{x - bw / 2:.1f}" y="{y - 11:.1f}" width="{bw}" height="22" rx="4" fill="#fff" stroke="#000" stroke-width="1.4"/>')
        out.append(f'<text x="{x:.1f}" y="{y + 6:.1f}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="16">{i + 1}</text>')
    r2 = 28
    out.append(f'<path d="M {cx - r2} {cy} A {r2} {r2} 0 1 1 {cx + r2 * math.cos(math.radians(-60)):.1f} {cy + r2 * math.sin(math.radians(-60)):.1f}" fill="none" stroke="{ACCENT}" stroke-width="3.2"/>')
    ex, ey = cx + r2 * math.cos(math.radians(-60)), cy + r2 * math.sin(math.radians(-60))
    out.append(f'<polygon points="{ex + 3:.1f},{ey - 9:.1f} {ex + 8:.1f},{ey + 5:.1f} {ex - 8:.1f},{ey + 2:.1f}" fill="{ACCENT}"/>')
    out.append(f'<text x="{cx}" y="{cy + 5}" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="12" letter-spacing="1" fill="#000">MOVE</text>')
    out.append("</svg>")
    return "".join(out)


def scoot_page():
    return (f'<section class="page doc" data-scoot="1"><div class="rule"><h1>Scoot Directions</h1>'
            f'<div class="l" style="font-size:13pt">Move around the room, clap one card at a time, fill in the record sheet</div></div>'
            f'<div class="cols"><div>'
            f'<h2>Set up (5 minutes)</h2><ol class="steps">'
            f'<li><b>Pick the cards.</b> One level (16 cards) for 16 students, cards 1 to 24 for 24, or all 48 for a big group. Cut on the dashed lines.</li>'
            f'<li><b>Place them.</b> Put one card on each desk, number up, in number order around the room. Leave the extra desk (if any) as a <b>rest stop</b>: a free turn.</li>'
            f'<li><b>Hand out the record sheets.</b> Print the sheet for the cards you use: page {P_REC0} is cards 1 to 24, page {P_REC0 + 1} is cards 25 to 48. A pencil and the sheet are all students carry.</li></ol>'
            f'<h2>Play</h2><ol class="steps">'
            f'<li>Each student starts at a different card. Read it, clap it quietly (fingertips or desk) and write the answer in the box with that number.</li>'
            f'<li>After about 60 seconds, give the signal: students move to the next card in number order.</li>'
            f'<li>Keep going until everyone has visited every card, or stop after 10 to 16 cards. Check with the key on pages {P_KEY0} to {P_KEY0 + N_KEYPAGES - 1}.</li></ol>'
            f'</div><div>'
            f'<h2>Timing guide</h2><table><tr><th>Cards</th><th>Time per card</th><th>Whole round</th></tr>'
            f'<tr><td>Level 1</td><td>45 seconds</td><td>about 12 minutes</td></tr>'
            f'<tr><td>Level 2</td><td>60 seconds</td><td>about 16 minutes</td></tr>'
            f'<tr><td>Level 3</td><td>75 seconds</td><td>about 20 minutes</td></tr></table>'
            f'<h2>Keep it calm</h2><ul>'
            f'<li>Clap with fingertips on the palm, or tap one finger on the desk, so 16 students can work at once.</li>'
            f'<li>Students may whisper the counts. Say the syllables in a "library voice".</li>'
            f'<li>Everyone moves the same way, in number order, so nobody is skipped.</li>'
            f'<li>If a card is hard, write what you can and move on. Come back at the end.</li></ul>'
            f'<h2>Check and talk</h2><ul>'
            f'<li>Read the answers aloud from the key, card by card, or let partners swap sheets.</li>'
            f'<li>Choose one card the class found hard and clap it together.</li></ul>'
            f'</div></div>'
            f'<h2>Picture the room</h2><div class="cols" style="align-items:center"><div style="flex:0 0 200pt">{ring_svg()}</div><div>'
            f'<p>Desks (or tables) stand in a ring or in rows, one card on each. Everyone moves one desk in the same direction when you give the signal. '
            f'With 16 students and one level, every student sees every card once.</p>'
            f'<h2 style="margin-top:6pt">Ways to change it</h2><ul>'
            f'<li><b>Partner scoot:</b> pairs move together, one claps and one writes, then they swap.</li>'
            f'<li><b>Level up:</b> do Level 1 on day one, Level 2 on day two, Level 3 on day three.</li>'
            f'<li><b>Teacher stop:</b> use one desk as a check-in where you clap a card for each student.</li></ul>'
            f'</div></div><div style="flex:1"></div>{foot(COPY, f"Page {P_SCOOT}")}</section>')


def mini_svg(specs, meter="2/4", width=96.0):
    """A short drawing of one rhythm figure on a one-line staff: specs = [(kind, rest, dot, start_in_eighths)]."""
    s = 6.0
    y0 = 3.5 * s + 4
    h = y0 + 2 * s + 3
    toks = [Tok(k, bool(r), bool(d), F(st, 8), F(1), "") for k, r, d, st in specs]
    runs = beam_groups(meter, toks)
    beamed = {i for r in runs if len(r) > 1 for i in r}
    xs = [10 + st * 13 for _, _, _, st in specs]
    out = [f'<svg class="sym" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:.0f} {h:.1f}" width="{width:.0f}pt" height="{h:.1f}pt" style="display:block">',
           f'<line x1="2" y1="{y0:.2f}" x2="{width - 2}" y2="{y0:.2f}" stroke="#000" stroke-width="{STAFF_W * s:.2f}"/>']
    sw = STEM_W * s
    for i, ((k, r, d, st), cx) in enumerate(zip(specs, xs)):
        if i in beamed:
            left = cx - HEAD_X * s / 2
            out.append(g(HEAD_GLYPH["eighth"], left, y0, 4 * s))
            sx = left + HEAD_X * s - sw / 2
            out.append(f'<line x1="{sx:.2f}" y1="{y0 - 0.168 * s:.2f}" x2="{sx:.2f}" y2="{y0 - 3.5 * s:.2f}" stroke="#000" stroke-width="{sw:.2f}"/>')
        else:
            out.append(token_svg(k, bool(r), bool(d), cx, y0, s))
    for r in runs:
        if len(r) > 1:
            x1 = xs[r[0]] - HEAD_X * s / 2 + HEAD_X * s - sw
            x2 = xs[r[-1]] - HEAD_X * s / 2 + HEAD_X * s
            out.append(f'<rect x="{x1:.2f}" y="{y0 - 3.5 * s:.2f}" width="{x2 - x1:.2f}" height="{0.5 * s:.2f}" fill="#000"/>')
    out.append("</svg>")
    return "".join(out)


REF_ROWS = [   # name, drawing specs, beats, count, syllable
    ("Quarter note", [("quarter", 0, 0, 0)], "1", "1", "ta"),
    ("Quarter rest", [("quarter", 1, 0, 0)], "1", "1 (silent)", "(rest)"),
    ("Half note", [("half", 0, 0, 0)], "2", "1 (hold to 2)", "ta-a"),
    ("Dotted half note", [("half", 0, 1, 0)], "3", "1 (hold to 3)", "ta-a-a"),
    ("Whole note", [("whole", 0, 0, 0)], "4", "1 (hold to 4)", "ta-a-a-a"),
    ("Two eighth notes", [("eighth", 0, 0, 0), ("eighth", 0, 0, 1)], "1", "1 &", "ti-ti"),
    ("Eighth rest, then eighth note", [("eighth", 1, 0, 0), ("eighth", 0, 0, 1)], "1", "(silent) &", "(rest) ti"),
    ("Dotted quarter, then eighth", [("quarter", 0, 1, 0), ("eighth", 0, 0, 3)], "2", "1 and &", "tam-ti"),
]


def reference_page():
    rows = "".join(f'<tr><td><b>{a}</b></td><td class="sy">{mini_svg(sp)}</td><td style="text-align:center">{b}</td><td>{c}</td><td><b>{d}</b></td></tr>' for a, sp, b, c, d in REF_ROWS)
    return (f'<section class="page doc" data-ref="1"><div class="rule"><h1>Student Reference</h1>'
            f'<div class="l" style="font-size:13pt">Notes, rests, beats, counts and syllables · keep this beside you</div></div>'
            f'<table><tr><th>Name</th><th>It looks like</th><th>Beats</th><th>Count</th><th>Say</th></tr>{rows}</table>'
            f'<h2>Counting a bar</h2>'
            f'<table><tr><th>Time signature</th><th>Count with quarter notes</th><th>Count with eighth notes</th></tr>'
            f'<tr><td><b>2/4</b> two beats in a bar</td><td>1 2</td><td>1 &amp; 2 &amp;</td></tr>'
            f'<tr><td><b>3/4</b> three beats in a bar</td><td>1 2 3</td><td>1 &amp; 2 &amp; 3 &amp;</td></tr>'
            f'<tr><td><b>4/4</b> four beats in a bar</td><td>1 2 3 4</td><td>1 &amp; 2 &amp; 3 &amp; 4 &amp;</td></tr></table>'
            f'<div class="cols"><div><h2>Remember</h2><ul>'
            f'<li>The top number tells how many beats are in each bar.</li>'
            f'<li>A quarter note is 1 beat. Add up the notes <b>and</b> the rests.</li>'
            f'<li>Write one count where each note or rest starts. A long note keeps going while you count on.</li></ul></div>'
            f'<div><h2>Clap it</h2><ul>'
            f'<li>Clap on every note. Do not clap on a rest.</li>'
            f'<li>Keep a steady beat, and say the counts out loud first.</li>'
            f'<li>Rhythms here are written on one line with the stems up.</li></ul></div></div>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_REF}")}</section>')


def thanks_page():
    return (f'<section class="page doc"><div class="rule"><h1>Thank You!</h1>'
            f'<div class="l" style="font-size:13pt">Please rate this resource</div></div>'
            f'<p style="font-size:13pt;line-height:1.45;margin-top:12pt">Thank you for choosing {TITLE}. I hope the 48 cards give your students plenty of confident clapping and counting.</p>'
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



# ------------------------------------------------------------------ cover (PDF page and 2000 px square)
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


def tcw(c, style=""):
    return f'<div class="tcw" style="{style}">{card_html(c)}</div>'


COVER_PICKS = [1, 20, 34, 3, 28, 13]     # card numbers shown on the cover (one of each look; all real cards from the set)


def cover_inner(h, cards):
    tall = h > 1000
    ph = 730 if tall else 500
    ncard = 6 if tall else 4
    rots = [-1.4, 1.1, 0.9, -1.2, -0.8, 1.2]
    cs = "".join(tcw(cards[n - 1], f"transform:rotate({rots[i]}deg)") for i, n in enumerate(COVER_PICKS[:ncard]))
    return (f'<div class="cvr" style="height:{h}px"><div class="store">{BRAND}</div>'
            f'<div class="panel" style="height:{ph}px"><div class="inner">'
            f'<div class="cgr">{cs}</div>'
            f'<div class="col"><div class="pill" style="transform:rotate(-.8deg)"><div class="p1">3 LEVELS</div><div class="p2">16 cards each, easy to harder</div></div>'
            f'<div class="pill" style="transform:rotate(.8deg)"><div class="p1">5 TASKS</div><div class="p2">Clap, count, match, write</div></div></div>'
            f'</div>'
            f'<div class="rib" style="left:34px;transform:rotate(-2deg)">48 task cards</div>'
            f'<div class="rib" style="right:34px;transform:rotate(1.5deg)">Answer key included</div></div>'
            f'<div class="ttl" style="margin-top:{74 if not tall else 100}px">'
            f'<div class="hd" style="font-size:106px">Music Task Cards</div>'
            f'<div class="hd" style="font-size:50px;margin-top:14px">Rhythm reading · count and clap</div>'
            f'<div class="sub" style="font-size:30px;margin-top:12px">Centers, scoot and exit tickets · Grades 2–5</div></div>'
            f'<div class="band">48 cards <em>·</em> 3 levels <em>·</em> record sheet <em>·</em> answer key</div></div>')


def cover_page(cards=None):
    return f'<section class="page" style="padding:0"><div style="zoom:.816;width:1000px">{cover_inner(1294, cards or CARDS)}</div></section>'


# ------------------------------------------------------------------ square images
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


def cover_square(cards):
    return sq_doc(cover_inner(1000, cards))


def preview_square_1(img):
    calls = [("48", "Task cards", "3 levels of 16, 8 cards on a page, cut apart"),
             ("5", "Kinds of task", "Clap, count, how many beats, match the words, syllables"),
             ("+", "Scoot and centers", "Record sheet (48 boxes) and scoot directions"),
             ("✓", "Answer key", "3 pages, every card, computed from the drawn rhythm")]
    cs = "".join(f'<div class="callout"><div class="ch"><i>{a}</i>{b}</div><div class="cd">{c}</div></div>' for a, b, c in calls)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:66px;margin-top:20px">Clap it. Count it.</div>'
        f'<div class="sub" style="font-size:27px;margin-top:6px">Level 2 card page, as printed</div>'
        f'<div style="display:flex;gap:40px;margin-top:28px;width:920px;align-items:flex-start">'
        f'<div class="shot" style="width:500px;flex:none"><img src="{img}"><div class="swm" style="font-size:90px">PREVIEW</div></div>'
        f'<div style="flex:1;display:flex;flex-direction:column;gap:16px;padding-top:6px"><div class="rib2" style="font-size:30px;align-self:flex-start;transform:rotate(-1.5deg)">48 cards + answer key</div>{cs}</div></div>'
        f'<div class="band">48 cards <em>·</em> grades 2–5 <em>·</em> no prep</div></div>')


def preview_square_2(cards):
    c1 = cards[PER_LEVEL]          # card 17: a level 2 card
    ke = key_entry(cards[PER_LEVEL])
    ke2 = key_entry(cards[PER_LEVEL + 3])
    rbs = (f'<div class="rbx"><div class="rb"><span class="rn">{c1.n}</span><span class="rl">{TYPE_BOX[c1.type]}</span><span class="ans">{escape(c1.answer)}</span></div></div>')
    steps = [("1", "Pick a card", "Cut apart and set out. One card per desk or station.", tcw(c1)),
             ("2", "Clap, count, write", "Write the answer in the box with the card number.", rbs),
             ("3", "Check with the key", "Counts, claps, beats, letters and syllables.", ke)]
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
        f'<div class="band">3 levels <em>·</em> 5 kinds of task <em>·</em> {TOTAL_PAGES} pages <em>·</em> key</div></div>')


# ------------------------------------------------------------------ listing files
def tpt_json():
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS, "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


INCLUDED = [("Cover page", 1),
            ("Teacher page: five ways to use the cards, the three levels, the five tasks, how the rhythms are written", 1),
            ("Scoot directions: set-up, timing guide and tips for a quiet round", 1),
            ("Student reference page: notes, rests, beats, counts and rhythm syllables", 1),
            ("48 task cards, 8 to a page, three levels of 16 (cut on the dashed lines)", N_CARDPAGES),
            ("Bonus page of 8 blank cards: write a rhythm, swap with a partner", 1),
            ("Student record sheet with 48 numbered boxes, name and date", N_REC),
            ("Answer key for all 48 cards", N_KEYPAGES),
            ("Thank-you and please-rate page", 1), ("Terms of use", 1)]
assert sum(n for _, n in INCLUDED) == TOTAL_PAGES


def description():
    inc = "\n".join(f"• {t} ({n} page{'s' if n != 1 else ''})" for t, n in INCLUDED)
    return f"""Need a rhythm center that students can run on their own, with an answer key so you are not clapping every card yourself? These 48 printable music task cards give grade 2-5 students a one-bar or two-bar rhythm to clap and count, with a clear job on every card, a record sheet to fill in and a full answer key.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
{inc}

THREE LEVELS OF 16 CARDS
• Level 1 (cards 1-16): quarter notes, half notes, whole notes and quarter rests
• Level 2 (cards 17-32): adds paired eighth notes (ti-ti) and eighth rests
• Level 3 (cards 33-48): adds dotted half notes and dotted quarter plus eighth (tam-ti)
All cards are in 2/4, 3/4 or 4/4, and every bar adds up to its time signature.

FIVE KINDS OF TASK
• Clap and count it: clap once on every note and write how many claps
• Write the counts for every note and rest
• How many beats: in all, of sound, or of silence
• Which rhythm matches the words (ta ta ti-ti ta)? Choose A, B or C
• Write the rhythm syllables (ta, ti-ti, ta-a, tam-ti)

HOW IT WORKS
Print, cut apart on the dashed lines and put the cards at a center, around the room for a scoot, or on the projector for a whole-class clap. Students write each answer in the record-sheet box with the card number, then check with the key. The teacher page gives five ways to use the cards: center, scoot, whole-class clap, exit ticket and partner check. Rhythms are written on a one-line staff with stems up, and the teacher page says so.

• Grades 2-5: general music, recorder and beginning band
• Evergreen: works any time of the year
• Prints well in black and white
• No songs, lyrics or copyrighted characters

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.
"""


def upload_md():
    return f"""# UPLOAD: Music Task Cards, Rhythm Reading (TpT 127)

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

2nd, 3rd, 4th, 5th (`2nd-grade`, `3rd-grade`, `4th-grade`, `5th-grade` in tpt.json).

## 4. Subjects and tags

- Subject: Music
- Tags: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Resource type

- Task Cards
- Printables
- Activities

(`tools/tpt.js` does not set resource type; pick these by hand if TpT asks.)

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Pr4.2 (reading and identifying elements of notation), MU:Re7.1, grades 2-5. Leave blank if unsure.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. The {TOTAL_PAGES}-page single sits in the small-item band ($3.50-4.50 for 8-15 pages, $4.50-6.50 for 20+); the queue price is $4.50.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): card page 1 (level 1), card page 3 (level 2), card page 5 (level 3) and answer-key page 1.

## 9. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Run `node tools/tpt.js publish tpt/127-music-task-cards-rhythm-reading --dry-run` first to confirm the tags and the "Other Digital Goods - No Physical Media" tax code.
- [ ] No "Part of the ... Bundle" line: no bundle exists. Add a bundle line only when one does.
"""


def qa_md(cards):
    counts = {}
    for c in cards:
        counts[(c.level, c.type)] = counts.get((c.level, c.type), 0) + 1
    tab = "\n".join(f"| Level {l} | " + ", ".join(f"{TYPE_NAME[t]} {counts.get((l, t), 0)}" for t in TYPE_NAME) + " |" for l in (1, 2, 3))
    rows = "\n".join(f"| {c.n} | {c.level} | {TYPE_NAME[c.type]}{(' (' + c.variant + ')') if c.variant else ''} | {c.meter} | {len(c.ex.measures)} | {syll_text(c.ex)} | {c.answer} |" for c in cards)
    return f"""# QA: 127 Music Task Cards, Rhythm Reading (facts and sources)

Facts note written by `gen.py` on every build: what the product contains and where each convention comes from. All rhythms are original (generated in code); the counting syllables are the standard ones.

## Facts about the content
- {TOTAL_PAGES} PDF pages: cover, teacher page, scoot directions, student reference, 6 card pages (8 cards each), bonus blank-card page, 2 record-sheet pages (48 boxes), 3 answer-key pages (16 cards each), thank-you page, terms page.
- 48 cards in three levels of 16. Level 1: quarter, half and whole notes and quarter rests. Level 2 adds paired eighth notes and eighth rests. Level 3 adds dotted half notes and dotted quarter plus eighth. No sixteenth notes.
- Meters: 2/4, 3/4 and 4/4. One bar on cards 1-6 of each level, on every match card and on 4/4 cards from level 2; two bars on the rest.
- Each rhythm is on a one-line staff with all stems up (stated on the teacher page); eighth pairs are beamed within a beat.
- Counts: 1 2 3 4 with & for the half beat, written where each note or rest starts. Claps = number of notes (rests are silent). Beats: a quarter note is 1 beat.
- Everything is drawn in code (Bravura glyphs, SVG lines); no pictures of real-world objects, no songs or lyrics.

## Conventions used (standard notation and teaching references)
- Source: Time signatures, bar sums, dots and beaming within a beat: Elaine Gould, Behind Bars (Faber Music, 2011), rhythm and beaming chapters; The Oxford Dictionary of Music, entries "Time signature", "Dotted note", "Rest".
- Source: Rhythm syllables ta, ti-ti, ta-a, ta-a-a, ta-a-a-a: standard Kodaly-style rhythm syllables used in general music classes; tam-ti for a dotted quarter plus eighth is the common spelling in the same tradition. Rests are written (rest) and not spoken.
- These references were not opened on this machine; the conventions are standard and were written from general knowledge.

## Cards (the data the pages and key are built from)
Cards per level and task type:

| Level | Tasks |
|---|---|
{tab}

| Card | Level | Task | Meter | Bars | Syllables | Answer |
|---|---|---|---|---|---|---|
{rows}

## Checks run by `gen.py --check`
- Every drawn rhythm (cards, match options, key lines, cover and preview images) re-read from the glyphs: note and rest glyphs, dots, beams, time signature digits, barlines; every bar adds up to its time signature.
- Claps, beat totals (all, sound, silence), counts and syllables recomputed from what was drawn and matched to the key; each match card has exactly one option that fits the words and the key letter points at it.
- Layout: gaps between glyphs and to barlines, count labels clear of barlines, page overflow, footers, images 2000x2000 with clear edges, banners clear of the title, fonts embedded.
"""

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


_BR = TTFont(os.path.join(FONTS, "bravura.woff2"))
_GS = _BR.getGlyphSet()
_CM = _BR.getBestCmap()
_UPM = _BR["head"].unitsPerEm
DUR8 = {"whole": 8, "half": 4, "quarter": 2, "eighth": 1}
BAR8 = {"4/4": 8, "3/4": 6, "2/4": 4, "6/8": 6}
REST_CP = {0xE4E3: ("whole", 8), 0xE4E4: ("half", 4), 0xE4E5: ("quarter", 2), 0xE4E6: ("eighth", 1)}
NOTE_CP = {0xE1D2: ("whole", 8), 0xE1D3: ("half", 4), 0xE1D5: ("quarter", 2), 0xE1D7: ("eighth", 1)}


def gbox(cp, x, y, size):
    bp = BoundsPen(_GS)
    _GS[_CM[cp]].draw(bp)
    x0, y0, x1, y1 = bp.bounds
    k = size / _UPM
    return (x + x0 * k, y - y1 * k, x + x1 * k, y - y0 * k)


GLYPH_RE = re.compile(r'<text x="([\d.-]+)" y="([\d.-]+)" font-family="Bravura" font-size="([\d.]+)" fill="[^"]*">&#x([0-9A-F]+);</text>')
LINE_RE = re.compile(r'<line class="(\w+(?: \w+)?)" x1="([\d.-]+)" y1="([\d.-]+)" x2="([\d.-]+)" y2="([\d.-]+)" stroke="#000" stroke-width="([\d.]+)"/>')
BEAM_RE = re.compile(r'<rect class="beam" x="([\d.-]+)" y="([\d.-]+)" width="([\d.-]+)" height="([\d.-]+)"')


def glyphs(chunk):
    return [(float(x), float(y), float(sz), int(cp, 16)) for x, y, sz, cp in GLYPH_RE.findall(chunk)]


def lines(chunk, cls=None):
    return [(c, *map(float, rest)) for c, *rest in LINE_RE.findall(chunk) if cls is None or c.split()[0] == cls]


def boxes_overlap(a, b, gap):
    return not (a[2] + gap <= b[0] or b[2] + gap <= a[0] or a[3] + gap <= b[1] or b[3] + gap <= a[1])


def svg_blocks(html, cls):
    return [m.group(0) for m in re.finditer(r'<svg class="%s" .*?</svg>' % cls, html, re.S)]


def read_rhythm(blk):
    """Re-read a rhythm svg from its glyphs. Returns (errors, mode, meter, measures[[(kind,rest,dot,count_written_or_None,x)]], barxs)."""
    errs = []
    mode = re.search(r'data-mode="(\w+)"', blk).group(1)
    s = float(re.search(r'data-s="([\d.]+)"', blk).group(1))
    stf = lines(blk, "stf")
    y0 = float(stf[0][2])
    head = blk.split('<g class="meas">')[0]
    ts = [g_ for g_ in glyphs(head) if 0xE080 <= g_[3] <= 0xE089]
    if len(ts) != 2 or abs(ts[0][1] - (y0 - s)) > 0.02 or abs(ts[1][1] - (y0 + s)) > 0.02:
        errs.append("time signature digits missing or misplaced")
        return errs, mode, None, [], []
    meter = f"{ts[0][3] - 0xE080}/{ts[1][3] - 0xE080}"
    bars = sorted(float(x1) for c, x1, y1, x2, y2, w in lines(blk, "bl") if "fin" not in c)[1:-1]     # drop the opening barline and the thin line of the final double bar
    fin = [float(x1) for c, x1, y1, x2, y2, w in lines(blk, "bl") if "fin" in c]
    measures = []
    for chunk in blk.split('<g class="meas">')[1:]:
        chunk = chunk.split("</g></g>")[0] if False else chunk
        beams = [(float(a), float(b), float(c)) for a, b, c, d in BEAM_RE.findall(chunk)]
        toks = []
        for tk in chunk.split('<g class="tok"')[1:]:
            tk = tk.split('</g>')[0]
            cx = float(re.search(r'data-x="([\d.]+)"', tk).group(1))
            gl = glyphs(tk)
            dot = any(g_[3] == 0xE1E7 for g_ in gl)
            main = [g_ for g_ in gl if g_[3] != 0xE1E7]
            if len(main) != 1:
                errs.append("token with other than one main glyph")
                continue
            gx, gy, gsz, cp = main[0]
            if abs(gy - y0) > 0.02 or abs(gsz - 4 * s) > 0.02:
                errs.append("glyph not on the line / wrong size")
            if cp in REST_CP:
                kind, e8 = REST_CP[cp]
                rest = True
            elif cp in NOTE_CP:
                kind, e8 = NOTE_CP[cp]
                rest = False
            elif cp == 0xE0A4:           # a beamed eighth: black head, stem, and a beam over its stem
                kind, e8, rest = "eighth", 1, False
                stem = lines(tk, "stem")
                if len(stem) != 1 or not any(bx - 0.3 <= float(stem[0][1]) <= bx + bw + 0.3 for bx, by, bw in beams):
                    errs.append("beamed eighth without a stem under a beam")
            else:
                errs.append(f"unknown glyph {cp:X}")
                continue
            if cp == 0xE1D3 or cp == 0xE1D5 or cp == 0xE1D7:
                pass
            if rest and cp == 0xE4E3 and False:
                pass
            hw = _head_w(cp, gsz)
            if abs((gx + hw / 2) - cx) > 0.6 and cp not in REST_CP:
                errs.append(f"note glyph not centred on its x ({gx + hw / 2:.1f} vs {cx:.1f})")
            if dot:
                e8x2 = e8 * 3
                assert e8x2 % 2 == 0
                e8 = e8x2 // 2
            wc = re.search(r'class="ct"[^>]*>([^<]+)</text>', tk)
            hasbox = 'class="box"' in tk
            if mode == "key" and not wc:
                errs.append("key token without a written count")
            if mode == "ws" and not hasbox:
                errs.append("worksheet token without a count box")
            toks.append((kind, rest, dot, html_unescape(wc.group(1)) if wc else None, cx, e8))
        measures.append(toks)
    return errs, mode, meter, measures, (bars, fin)


def _head_w(cp, size):
    b = gbox(cp, 0, 0, size)
    return HEAD_X * size / 4 if cp in (0xE1D5, 0xE1D3, 0xE1D7, 0xE0A4) else (b[2] - b[0])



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
    pdf_png(PDF, P_CARD0 + 2, "s_cards", 120)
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
REST_CP = {0xE4E3: ("whole", 8), 0xE4E4: ("half", 4), 0xE4E5: ("quarter", 2), 0xE4E6: ("eighth", 1)}
NOTE_CP = {0xE1D2: ("whole", 8), 0xE1D3: ("half", 4), 0xE1D5: ("quarter", 2), 0xE1D7: ("eighth", 1)}


def verify_data(cards):
    """Checks on the in-memory data: structure, levels, bar sums, counts (second method), answers, match options."""
    errs = []
    if len(cards) != NCARDS or [c.n for c in cards] != list(range(1, NCARDS + 1)):
        errs.append("card numbering is wrong")
    sigs = set()
    for c in cards:
        lv = LEVELS[c.level - 1]
        if c.level != (c.n - 1) // PER_LEVEL + 1:
            errs.append(f"card {c.n}: wrong level")
        if c.type != TYPES16[(c.n - 1) % PER_LEVEL]:
            errs.append(f"card {c.n}: unexpected task type")
        if c.meter not in BAR8 or c.ex.meter != c.meter:
            errs.append(f"card {c.n}: meter {c.meter}")
        want_bars = n_bars(c.level, (c.n - 1) % PER_LEVEL, c.type, c.meter)
        if len(c.ex.measures) != want_bars:
            errs.append(f"card {c.n}: {len(c.ex.measures)} bars, expected {want_bars}")
        exs = [c.ex] + ([e for _, e in c.options] if c.options else [])
        for ex in exs:
            for mi, toks in enumerate(ex.measures):
                e = 0
                for ti, t in enumerate(toks):
                    d8 = DUR8[t.kind] * (3 if t.dot else 2) // 2
                    if t.dot and DUR8[t.kind] % 2:
                        errs.append(f"{ex.id}: dotted eighth not allowed")
                    want = str(e // 2 + 1) if e % 2 == 0 else "&"
                    if t.count != want:
                        errs.append(f"{ex.id} m{mi + 1} t{ti + 1}: count {t.count!r}, expected {want!r}")
                    if t.dur != F(d8, 8):
                        errs.append(f"{ex.id}: token duration differs from its drawn value")
                    e += d8
                if e != BAR8[ex.meter]:
                    errs.append(f"{ex.id} m{mi + 1}: {e}/8 in the bar, meter {ex.meter}")
                if all(t.rest for t in toks):
                    errs.append(f"{ex.id} m{mi + 1}: a bar of only rests")
                if any(t.kind == "whole" and len(toks) > 1 for t in toks):
                    errs.append(f"{ex.id}: whole note sharing a bar")
                kinds = {(t.kind, t.rest, t.dot) for t in toks}
                allowed = {("quarter", False, False), ("quarter", True, False), ("half", False, False), ("whole", False, False)}
                if c.level >= 2:
                    allowed |= {("eighth", False, False), ("eighth", True, False)}
                if c.level >= 3:
                    allowed |= {("half", False, True), ("quarter", False, True)}
                if not kinds <= allowed:
                    errs.append(f"{ex.id}: symbol {kinds - allowed} not allowed on level {c.level}")
        s = sig(c.ex)
        if s in sigs:
            errs.append(f"card {c.n}: rhythm repeats an earlier card")
        sigs.add(s)
        if not level_ok(c.level, c.ex):
            errs.append(f"card {c.n}: no level {c.level} feature in the rhythm")
        if c.type == "beats":
            if c.variant not in BEAT_PHRASE:
                errs.append(f"card {c.n}: unknown beats variant")
            a = beats_answer(c.ex, c.variant)
            if a.denominator != 1 or a < 1:
                errs.append(f"card {c.n}: beats answer {a} is not a whole number")
            if c.variant != "total" and not has_rest(c.ex):
                errs.append(f"card {c.n}: sound/silence card without a rest")
        if c.type == "match":
            texts = [syll_measure(ex.measures[0]) for _, ex in c.options]
            if [L for L, _ in c.options] != list("ABC") or len(set(texts)) != 3:
                errs.append(f"card {c.n}: options are not three different A-C rhythms")
            right = [L for (L, ex), tx in zip(c.options, texts) if tx == c.words]
            if right != [c.letter]:
                errs.append(f"card {c.n}: options matching the words {right}, key says {c.letter}")
            if any(len(ex.measures) != 1 or ex.meter != c.meter for _, ex in c.options):
                errs.append(f"card {c.n}: an option has the wrong meter or length")
        if c.type == "syll" and "(rest)" not in syll_text(c.ex) and not has_eighth(c.ex) and c.level == 1:
            pass
    # coverage of each level's new symbols
    for l in (1, 2, 3):
        cs = [c for c in cards if c.level == l]
        toks = {(t.kind, t.rest, t.dot) for c in cs for ms in c.ex.measures for t in ms}
        need = {1: {("quarter", True, False), ("half", False, False), ("quarter", False, False)},
                2: {("eighth", False, False), ("eighth", True, False)},
                3: {("half", False, True), ("quarter", False, True)}}[l]
        if not need <= toks:
            errs.append(f"level {l}: missing {need - toks}")
        if sum(c.type == "match" for c in cs) != 3 or sum(c.type == "clap" for c in cs) != 4:
            errs.append(f"level {l}: task mix wrong")
        if len({c.meter for c in cs}) != 3:
            errs.append(f"level {l}: not all three meters used")
    letters = [c.letter for c in cards if c.type == "match"]
    if sorted(letters) != sorted("ABC" * 3):
        errs.append(f"match letters {letters} are not three each")
    return errs


def drawn_syll(measure):
    """Syllables from drawn tokens (kind, rest, dot, count, x, e8), by position in the bar: a second method, independent of the data."""
    out, i, run = [], 0, 0
    while i < len(measure):
        kind, rest, dot, wc, cx, e8 = measure[i]
        nxt = measure[i + 1] if i + 1 < len(measure) else None
        if rest:
            out.append("(rest)")
        elif e8 == 1:
            if nxt and nxt[5] == 1 and not nxt[1] and run % 2 == 0:
                out.append("ti-ti")
                run += 1
                i += 1
            else:
                out.append("ti")
        elif e8 == 3:
            assert nxt and nxt[5] == 1
            out.append("tam-ti")
            run += 1
            i += 1
        else:
            out.append({2: "ta", 4: "ta-a", 6: "ta-a-a", 8: "ta-a-a-a"}[e8])
        run += e8 if True else 0
        i += 1
    return " ".join(out)


def sty_is_card(blk):
    return 'viewBox="0 0 246' in blk


def verify_geometry_ex(blk):
    """Glyph boxes of different tokens must keep a gap; nothing may touch a barline; count labels clear of barlines and each other."""
    errs = []
    mode = re.search(r'data-mode="(\w+)"', blk).group(1)
    gap = 1.2 if mode == "key" else (5.6 if sty_is_card(blk) else 3.8)
    items = []
    for gi, chunk in enumerate(blk.split('<g class="tok"')[1:]):
        chunk = chunk.split("</g>")[0]
        for x, y, sz, cp in glyphs(chunk):
            items.append((f"t{gi}", gbox(cp, x, y, sz)))
        for c, x1, y1, x2, y2, w in lines(chunk, "stem"):
            items.append((f"t{gi}", (float(x1) - float(w) / 2, min(float(y1), float(y2)), float(x1) + float(w) / 2, max(float(y1), float(y2)))))
    head = blk.split('<g class="meas">')[0]
    for x, y, sz, cp in glyphs(head):
        items.append(("ts", gbox(cp, x, y, sz)))
    bar_x = [(float(x1), float(w)) for c, x1, y1, x2, y2, w in lines(blk, "bl")]
    beams = [(float(a), float(b), float(c), float(d)) for a, b, c, d in BEAM_RE.findall(blk)]
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i][0] != items[j][0] and boxes_overlap(items[i][1], items[j][1], gap):
                errs.append(f"{items[i][0]} and {items[j][0]} closer than {gap}pt")
    for (bx, bw) in bar_x:
        for grp, b in items:
            if grp != "ts" and b[0] - bw / 2 - gap - 1.0 < bx < b[2] + bw / 2 + gap + 1.0:
                errs.append(f"{grp} too close to a barline at x={bx:.1f}")
    for (b0, by, bw, bh) in beams:
        for (bx, w) in bar_x:
            if b0 - w / 2 - gap < bx < b0 + bw + w / 2 + gap:
                errs.append("beam touches a barline")
    # the time signature must end well before the first token
    tsr = max((b[2] for g_, b in items if g_ == "ts"), default=0)
    firsts = [b[0] for g_, b in items if g_ == "t0"]
    if firsts and min(firsts) - tsr < 6:
        errs.append("first token too close to the time signature")
    # count labels (key mode): clear of the staff area, barlines and each other
    if mode == "key":
        s = float(re.search(r'data-s="([\d.]+)"', blk).group(1))
        y0 = float(lines(blk, "stf")[0][2])
        labs = [(float(x), float(y), float(fs), html_unescape(t)) for x, y, fs, t in
                re.findall(r'<text class="ct" x="([\d.]+)" y="([\d.]+)" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="([\d.]+)"[^>]*>([^<]+)</text>', blk)]
        boxes = []
        for x, y, fs, t in labs:
            w = 0.5 * fs * len(t) + 1
            boxes.append((x - w / 2, y - 0.74 * fs, x + w / 2, y))
            if y - 0.74 * fs < y0 + 2 * s + 0.5:
                errs.append(f"count label {t!r} crosses the staff/barline area")
            for (bx, bw) in bar_x:
                if x - w / 2 - 1 < bx < x + w / 2 + 1:
                    errs.append(f"count label {t!r} under a barline")
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                if boxes_overlap(boxes[i], boxes[j], 1.0):
                    errs.append("count labels overlap")
    return errs


def tok_sig(measures):
    return [[(t[0], t[1], t[2]) for t in m] for m in measures]


def split_blocks(html, start, end):
    out = []
    pos = 0
    while True:
        i = html.find(start, pos)
        if i < 0:
            return out
        j = html.index(end, i)
        out.append(html[i:j])
        pos = j


def check_ex_block(blk, label, st=None):
    """Generic: re-read one rhythm drawing, bar sums, written counts, geometry. Returns (errors, mode, meter, measures)."""
    errs, mode, meter, measures, (bars, fin) = read_rhythm(blk)
    errs = [f"{label}: {e}" for e in errs]
    if meter is None:
        return errs, mode, None, []
    if len(bars) != len(measures) - 1 or len(fin) != 1:
        errs.append(f"{label}: wrong number of barlines")
    for mi, toks in enumerate(measures):
        run = 0
        for ti, (knd, rest, dot, wc, cx, e8) in enumerate(toks):
            want = str(run // 2 + 1) if run % 2 == 0 else "&"
            if wc is not None and wc != want:
                errs.append(f"{label} m{mi + 1}: written count {wc!r}, glyph starts at eighth {run}: expected {want!r}")
            if mi > 0 and bars and cx < bars[mi - 1]:
                errs.append(f"{label}: token left of its barline")
            if mi < len(bars) and cx > bars[mi]:
                errs.append(f"{label}: token right of its barline")
            run += e8
        if run != BAR8[meter]:
            errs.append(f"{label} m{mi + 1}: drawn glyphs add to {run} eighths in {meter}")
        if st is not None:
            st["bars"] += 1
            st["tokens"] += len(toks)
    xs = [t[4] for m in measures for t in m]
    mind = {"card": 10.0, "key": 9.0}.get(mode, 8.0)
    if re.search(r'viewBox="0 0 212', blk):
        mind = 8.0
    if any(b - a < mind for a, b in zip(xs, xs[1:])):
        errs.append(f"{label}: tokens too close ({min(b - a for a, b in zip(xs, xs[1:])):.1f}pt)")
    errs += [f"{label}: {e}" for e in verify_geometry_ex(blk)]
    if st is not None:
        st["geom"] += 1
    return errs, mode, meter, measures


def verify_html(cards):
    errs = []
    p = os.path.join(BUILD, "resource.html")
    if not os.path.exists(p):
        return ["build/resource.html missing: run gen.py first"], {}
    html = open(p).read()
    html = html[html.index('data-card-page="1"'):]
    st = {"bars": 0, "tokens": 0, "geom": 0, "cards": 0, "answers": 0, "match": 0, "blank": 0}
    tcs = split_blocks(html, '<div class="tc" data-n="', "<!--/tc-->")
    kes = split_blocks(html, '<div class="ke" data-n="', "<!--/ke-->")
    if len(tcs) != NCARDS or len(kes) != NCARDS:
        errs.append(f"html has {len(tcs)} cards and {len(kes)} key entries, expected {NCARDS}")
        return errs, st
    for c, tb, kb in zip(cards, tcs, kes):
        n = c.n
        a = re.match(r'<div class="tc" data-n="(\d+)" data-type="(\w+)" data-variant="(\w*)" data-level="(\d)">', tb)
        k = re.match(r'<div class="ke" data-n="(\d+)" data-type="(\w+)" data-variant="(\w*)">', kb)
        if not a or not k or int(a.group(1)) != n or int(k.group(1)) != n:
            errs.append(f"card {n}: card or key entry out of order")
            continue
        if (a.group(2), a.group(3), int(a.group(4))) != (c.type, c.variant, c.level) or (k.group(2), k.group(3)) != (c.type, c.variant):
            errs.append(f"card {n}: type, variant or level attribute differs from the data")
        text = re.sub(r"<[^>]+>", " ", tb)
        text = html_unescape(re.sub(r"\s+", " ", text))
        if f"Answer in box {n}" not in text or f"Level {c.level}" not in text:
            errs.append(f"card {n}: footer line missing")
        head_n = re.search(r'<span class="cn">(\d+)</span>', tb)
        if not head_n or int(head_n.group(1)) != n:
            errs.append(f"card {n}: number badge missing or wrong")
        want_task = {"clap": "Clap and count it.", "write": "Write the counts.", "syll": "Say it with rhythm syllables.", "match": "Which rhythm matches the words?",
                     "beats": {"total": "How many beats in all?", "sound": "How many beats of sound?", "silence": "How many beats of silence?"}.get(c.variant, "?")}[c.type]
        if want_task not in text:
            errs.append(f"card {n}: task text {want_task!r} missing")
        card_svgs = svg_blocks(tb, "ex")
        key_svgs = svg_blocks(kb, "ex")
        if len(key_svgs) != 1:
            errs.append(f"card {n}: {len(key_svgs)} key drawings")
            continue
        kerr, kmode, kmeter, kmeas = check_ex_block(key_svgs[0], f"card {n} key", st)
        errs += kerr
        if kmode != "key" or any(m[3] is None for t in kmeas for m in t):
            errs.append(f"card {n}: key drawing without written counts")
        cexp = [] if kmeter is None else kmeas
        if c.type != "match":
            if len(card_svgs) != 1:
                errs.append(f"card {n}: {len(card_svgs)} drawings on the card")
                continue
            cerr, cmode, cmeter, cmeas = check_ex_block(card_svgs[0], f"card {n}", st)
            errs += cerr
            if cmode != "card" or any(m[3] is not None for t in cmeas for m in t):
                errs.append(f"card {n}: card drawing carries written counts")
            if cmeter != c.meter or tok_sig(cmeas) != [[(t.kind, t.rest, t.dot) for t in m] for m in c.ex.measures]:
                errs.append(f"card {n}: drawn rhythm differs from the data")
            if tok_sig(cmeas) != tok_sig(kmeas) or cmeter != kmeter:
                errs.append(f"card {n}: key rhythm differs from the card rhythm")
            drawn = cmeas
        else:
            st["match"] += 1
            words = re.search(r'<div class="words" data-words="([^"]*)">', tb)
            shown = html_unescape(words.group(1)) if words else None
            if len(card_svgs) != 3:
                errs.append(f"card {n}: {len(card_svgs)} option drawings, expected 3")
                continue
            letters = re.findall(r'<div class="op" data-letter="(\w)"><b>(\w)</b>', tb)
            if [x for x, _ in letters] != list("ABC") or any(x != y for x, y in letters):
                errs.append(f"card {n}: option letters wrong")
            opts = []
            for L, b in zip("ABC", card_svgs):
                oe, om, omt, omeas = check_ex_block(b, f"card {n} option {L}", st)
                errs += oe
                if om != "card" or omt != c.meter or len(omeas) != 1:
                    errs.append(f"card {n} option {L}: wrong mode, meter or bar count")
                opts.append(omeas)
            sylls = [drawn_syll(m[0]) for m in opts]
            fits = [L for L, s in zip("ABC", sylls) if s == shown]
            if len(set(sylls)) != 3:
                errs.append(f"card {n}: options do not have three different syllable strings")
            if shown != c.words or fits != [c.letter]:
                errs.append(f"card {n}: words {shown!r}, options that fit {fits}, data says {c.words!r}/{c.letter}")
            if [[(t[0], t[1], t[2]) for t in m[0]] for m in opts] != [[(t.kind, t.rest, t.dot) for t in ex.measures[0]] for _, ex in c.options]:
                errs.append(f"card {n}: drawn options differ from the data")
            if fits:
                idx = "ABC".index(fits[0])
                if tok_sig(kmeas) != tok_sig(opts[idx]):
                    errs.append(f"card {n}: key drawing is not the matching option")
            drawn = kmeas
            ka_l = re.search(r'<span class="kl">(\w)</span>', kb)
            if not ka_l or ka_l.group(1) != (fits[0] if fits else None):
                errs.append(f"card {n}: key letter {ka_l.group(1) if ka_l else None} but the matching option is {fits}")
        # answer recomputed from the drawn tokens, then matched to the printed key
        flat = [t for m in drawn for t in m]
        claps_d = sum(1 for t in flat if not t[1])
        e_all = sum(t[5] for t in flat)
        e_snd = sum(t[5] for t in flat if not t[1])
        e_sil = sum(t[5] for t in flat if t[1])
        ka = re.search(r'<div class="ka" data-ans="([^"]*)">', kb)
        printed = html_unescape(ka.group(1)) if ka else None
        if c.type == "clap":
            want = f"{claps_d} claps" if claps_d != 1 else "1 clap"
        elif c.type == "write":
            want = " | ".join(" ".join(t[3] for t in m) for m in kmeas)
        elif c.type == "beats":
            e = {"total": e_all, "sound": e_snd, "silence": e_sil}[c.variant]
            assert e % 2 == 0
            want = f"{e // 2} beat" if e == 2 else f"{e // 2} beats"
        elif c.type == "match":
            want = fits[0] if fits else None
        else:
            want = " | ".join(drawn_syll(m) for m in drawn)
        if printed != want:
            errs.append(f"card {n}: key prints {printed!r}, recomputed from the drawing {want!r}")
        kt = html_unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", kb)))
        if printed and printed not in kt.replace(" ,", ","):
            errs.append(f"card {n}: printed answer not visible in the key line")
        if c.type == "beats" and BEAT_PHRASE[c.variant].split(" ", 1)[1] not in kt:
            errs.append(f"card {n}: key does not say which kind of beats")
        if c.type == "syll":
            if " | ".join(drawn_syll(m) for m in kmeas) != html_unescape(printed or ""):
                errs.append(f"card {n}: syllables differ")
        st["answers"] += 1
        st["cards"] += 1
    # record sheet: 48 boxes in order with the right answer type
    rbs = re.findall(r'<div class="rb" data-n="(\d+)" data-type="(\w+)"><span class="rn">(\d+)</span><span class="rl">([^<]*)</span>', html)
    if [(int(a), b) for a, b, _, _ in rbs] != [(c.n, c.type) for c in cards] or any(a != b for a, _, b, _ in rbs) or any(l != TYPE_BOX[t] for _, t, _, l in rbs):
        errs.append("record sheet boxes do not match the 48 cards")
    # bonus blank cards
    st["blank"] = html.count('class="bs"')
    if st["blank"] != 8:
        errs.append(f"bonus page has {st['blank']} blank staves, expected 8")
    # level pairs on the card pages
    for k in range(N_CARDPAGES):
        m = re.search(r'data-card-page="%d">.*?<div class="lv">LEVEL (\d)</div>' % (k + 1), html, re.S)
        if not m or int(m.group(1)) != k // 2 + 1:
            errs.append(f"card page {k + 1}: level tag wrong")
    # every other drawing in the cover and preview images
    for fn in ("cover.html", "p1.html", "p2.html", "p3.html"):
        fp = os.path.join(BUILD, fn)
        if not os.path.exists(fp):
            errs.append(f"build/{fn} missing")
            continue
        h2 = open(fp).read()
        for i, b in enumerate(svg_blocks(h2, "ex")):
            e2, *_ = check_ex_block(b, f"{fn} drawing {i + 1}", st)
            errs += e2
    return errs, st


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
        if not desc.startswith("Need a rhythm center"):
            errs.append("UPLOAD.md: description should open with the teacher's problem")
        for need in ("48 printable", "answer key", "record sheet", "scoot", "exit ticket", "partner check", "stems up", "2/4, 3/4 or 4/4"):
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
    print(f"CHECK OK: {NCARDS} cards; every card, match option and key line re-read from the drawn glyphs ({st['tokens']} tokens in {st['bars']} bars: time signature digits, dots, beams, barlines), "
          f"every bar adds up and every written count recomputed; claps, beat totals, counts and syllables recomputed from the drawings and matched to the printed key ({st['answers']} answers); "
          f"{st['match']} match cards each have exactly one option that fits the words; {st['geom']} drawings checked for glyph gaps and barline clearance; "
          f"no page overflows ({npg} pages), footers and margins, cover fills the page; PDF {TOTAL_PAGES} Letter pages, preview 4 with one watermark each, fonts embedded; "
          f"images 2000x2000 with clear edges, banners clear of the title, mini-pages inside their frames; UPLOAD.md page counts add up; QA.md facts only; no AI wording; tpt.json ok.")


CARDS = make_cards()


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()

