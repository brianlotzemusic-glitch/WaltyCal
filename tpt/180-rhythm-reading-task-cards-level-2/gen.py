#!/usr/bin/env python3
"""Rhythm Reading Task Cards, Level 2 (TpT 180): 40 cards with sixteenths, syncopation and rests. Build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify every drawn bar, every key answer, claims, layout, clearances, pages, fonts and files

Structure: card pages and key pages follow tpt/127-music-task-cards-rhythm-reading (the Level 1 cards); notation drawing, beams (incl. sixteenth beams and
stubs) and counting follow tpt/171-rhythm-reading-worksheets-level-3; the second render pass for the cover mock-up, the clearance boxes and the
countable-claims check follow tpt/179-compose-a-four-bar-rhythm.

Model: a card is an exercise of 1 or 2 bars, each bar a list of tokens (note or rest, kind, start and duration in SIXTEENTHS, quarter = 4). Cards use
2/4, 3/4 and 4/4 only (the beat is a quarter note, so every count is 1 e & a). Counts: beat number on the beat, e = second sixteenth, & = eighth off-beat,
a = fourth sixteenth. Rests are counted too; the count of a rest is written in (brackets). Syncopation here means ONE of: a note of a beat or longer that
starts on the & ("e q e", "er q e"), or an eighth note that starts on the e between two sixteenths ("s e s").
`--check` does not trust the data: it parses the rendered HTML/SVG of every page, cover and preview, re-adds every drawn bar with exact integers against
its own time signature, recomputes every count, claps, rest name, syncopation position and multiple-choice letter from the DRAWN notes, and tests the
clearance of every glyph, stem, beam, barline, numeral and label (>= 2.4 pt = 8 px at 250 dpi). Nothing is cached.
"""
import json
import os
import random
import re
import subprocess
import sys
from dataclasses import dataclass, field
from html import escape, unescape

from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "rhythm-reading-task-cards-level-2"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#7B2FD6"   # royal purple: not used by the covers 168-179 (fuchsia, teal, indigo, brown, orange-gold, rose, yellow, slate, sand, red, tangerine); white and black type sit on it
ACC_TXT = "#5B1FA8"  # darker shade of the same purple for small text on white
LIGHT = "#D2B6F6"    # light tint of the accent for dots on the black band
TITLE = "Rhythm Reading Task Cards"
LISTING_TITLE = "Rhythm Reading Task Cards Level 2 | Sixteenths, Syncopation, Rests | Gr 3-6"
PRICE = "4.50"
GRADES_TXT = "3\u20136"
EN = "\u2013"

# ------------------------------------------------------------------ music model (durations in sixteenths)
DUR = {"half": 8, "quarter": 4, "eighth": 2, "sixteenth": 1}
SHORT = {"h": "half", "q": "quarter", "e": "eighth", "s": "sixteenth"}
NOTE_GLYPH = {"half": 0xE1D3, "quarter": 0xE1D5, "eighth": 0xE1D7, "sixteenth": 0xE1D9}
REST_GLYPH = {"half": 0xE4E4, "quarter": 0xE4E5, "eighth": 0xE4E6, "sixteenth": 0xE4E7}
HEAD_GLYPH = 0xE0A4
DIGIT = 0xE080
DIGIT_W = 1.8
HEAD_W = 1.18
METERS = {"2/4": 8, "3/4": 12, "4/4": 16}     # sixteenths in a bar
HALF_STARTS = {"2/4": (0,), "3/4": (0, 1), "4/4": (0, 2)}
SYL = ["", "e", "&", "a"]
MIN_GAP = 2.4        # pt: 8 px at 250 dpi is 2.3 pt


@dataclass
class Tok:
    kind: str
    rest: bool
    start: int
    dur: int
    count: str = ""


@dataclass
class Ex:
    id: str
    meter: str
    bars: list            # list of list[Tok]
    cells: list = field(default_factory=list)


def parse_cell(p):
    out = []
    for w in p.split():
        rest = w.endswith("r")
        w = w[:-1] if rest else w
        out.append((SHORT[w], rest))
    return out


def cell_u(p):
    return sum(DUR[k] for k, _ in parse_cell(p))


def count_label(start):
    b, r = divmod(start, 4)
    return str(b + 1) if r == 0 else SYL[r]


def make_bar(meter, cells):
    pos, out = 0, []
    for c in cells:
        for kind, rest in parse_cell(c):
            lab = count_label(pos)
            out.append(Tok(kind, rest, pos, DUR[kind], f"({lab})" if rest else lab))
            pos += DUR[kind]
    assert pos == METERS[meter], (meter, cells, pos)
    return out


# every cell starts on a beat and fills whole beats
C1 = ["q", "qr", "e e", "e er", "er e", "s s s s", "e s s", "s s e"]            # Level 1: sixteenth notes, quarter and eighth rests
C1W = ["h"]
C2R = ["sr s s s", "s sr s s", "s s sr s", "s s s sr", "e sr s", "e s sr", "sr s e", "s sr e", "er s s", "s s er", "sr s sr s"]   # sixteenth rests
C2S = ["s e s"]                                                                  # syncopation inside a beat
C2L = ["e q e", "er q e"]                                                        # syncopation across a beat (two beats)
ALL_CELLS = C1 + C1W + C2R + C2S + C2L


def cell_ok(cell, meter, pos):
    u = cell_u(cell)
    if pos % 4 or u % 4 or pos + u > METERS[meter]:
        return False
    toks = parse_cell(cell)
    if toks[0][0] == "half" and (pos // 4) not in HALF_STARTS[meter]:
        return False
    return True


def is_sync(t):
    """A syncopated note: a note of a beat or longer that starts on the &, or an eighth that starts on the e."""
    if t.rest:
        return False
    return (t.dur >= 4 and t.start % 4 == 2) or (t.dur == 2 and t.start % 4 == 1)


def sync_pos(t, bar_i, nbars):
    s = f"{SYL[t.start % 4]} of {t.start // 4 + 1}"
    return s if nbars == 1 else f"bar {bar_i + 1}, {s}"


def all_toks(ex):
    return [t for b in ex.bars for t in b]


def counts_text(ex):
    return " / ".join(" ".join(t.count for t in b) for b in ex.bars)


def rest_names(ex):
    return sorted({t.kind for t in all_toks(ex) if t.rest}, key=lambda k: -DUR[k])


# ------------------------------------------------------------------ the 40 cards
LEVELS = {1: ("Level 1", "Sixteenth notes", "Cards 1\u201316"), 2: ("Level 2", "Syncopation and sixteenth rests", "Cards 17\u201332"),
          3: ("Level 3", "Mixed challenge", "Cards 33\u201340")}
TYPE_NAME = {"count": "Write the counts", "claps": "Clap and count", "match": "Match the counts", "rest": "Name the rest", "sync": "Find the syncopation", "nrest": "Count the rests"}
TYPE_SHORT_2BAR = "write a bar and count, like bar 1, & of 2"
TYPE_SHORT = {"count": "write a count line", "claps": "write a number", "match": "write A, B or C", "rest": "write a rest name", "sync": "write a count, like & of 2", "nrest": "write a number"}
SPEC = ([(1, "claps", None), (1, "count", None), (1, "match", None), (1, "claps", None), (1, "rest", "quarter"), (1, "count", None), (1, "claps", None), (1, "match", None),
         (1, "count", None), (1, "rest", "eighth"), (1, "claps", None), (1, "count", None), (1, "match", None), (1, "rest", "quarter"), (1, "claps", None), (1, "count", None)]
        + [(2, "sync", None), (2, "count", None), (2, "rest", "sixteenth"), (2, "claps", None), (2, "sync", None), (2, "match", None), (2, "count", None), (2, "rest", "eighth"),
           (2, "sync", None), (2, "claps", None), (2, "count", None), (2, "rest", "sixteenth"), (2, "sync", None), (2, "match", None), (2, "rest", "sixteenth"), (2, "count", None)]
        + [(3, "count", None), (3, "sync", None), (3, "nrest", None), (3, "count", None), (3, "match", None), (3, "sync", None), (3, "claps", None), (3, "nrest", None)])
NCARDS = len(SPEC)
PER_PAGE = 4
PER_ROUND = 8        # one scoot round = 8 cards = 2 card pages
PER_LEVEL = {lv: sum(1 for s in SPEC if s[0] == lv) for lv in (1, 2, 3)}
assert NCARDS == 40 and PER_LEVEL == {1: 16, 2: 16, 3: 8}

CARD_W = 510.0       # svg width on a card (pt)
KEY_W = 330.0
S_CARD = 7.0
S_KEY = 5.2
S_REF = 6.6
STAFF_X0 = 4.0
PADL, PADR = 7.0, 10.0
KMIN = 0.0           # set below from the staff size


def ts_w(S):
    return DIGIT_W * S


def spacing(meter, nbars, S, W):
    """-> (K = pt per sixteenth, first content x, bar width fixed part). Proportional spacing: every bar of a card has the same width."""
    first = STAFF_X0 + 5 + ts_w(S) + 6
    fixed = (PADL + PADR) * nbars
    K = (W - 1 - first - fixed) / (METERS[meter] * nbars)
    return K, first


def kmin(S):
    return 2.4 * S + 2.4


def card_fits(meter, nbars, S=S_CARD, W=CARD_W):
    return spacing(meter, nbars, S, W)[0] >= kmin(S)


def pick_cells(rng, meter, pool, weights, need_cell=None):
    for _ in range(300):
        pos, cells = 0, []
        if need_cell:
            opts0 = [pos0 for pos0 in range(0, METERS[meter], 4) if cell_ok(need_cell, meter, pos0)]
            if not opts0:
                return None
            p0 = rng.choice(opts0)
        else:
            p0 = None
        ok = True
        while pos < METERS[meter]:
            if p0 is not None and pos == p0:
                cells.append(need_cell)
                pos += cell_u(need_cell)
                continue
            opts = [c for c in pool if cell_ok(c, meter, pos) and (p0 is None or pos + cell_u(c) <= p0 or pos >= p0)]
            if p0 is not None and pos < p0:
                opts = [c for c in opts if pos + cell_u(c) <= p0]
            if not opts:
                ok = False
                break
            w = [weights.get(c, 1.0) for c in opts]
            c = rng.choices(opts, w)[0]
            cells.append(c)
            pos += cell_u(c)
        if ok and pos == METERS[meter]:
            return cells
    return None


def features(ex):
    ts = all_toks(ex)
    return dict(s16=sum(1 for t in ts if t.kind == "sixteenth" and not t.rest), rests=[t for t in ts if t.rest], kinds={t.kind for t in ts if t.rest},
                sync=[t for t in ts if is_sync(t)], n=len(ts), notes=sum(1 for t in ts if not t.rest))


def spec_ok(level, typ, want, ex):
    f = features(ex)
    nb = len(ex.bars)
    if level == 1:
        if f["s16"] < 1 or f["sync"] or not f["kinds"] <= {"quarter", "eighth"}:
            return False
    elif level == 2:
        if typ == "sync":
            if len(f["sync"]) != 1:
                return False
        elif typ == "rest":
            if f["sync"]:
                return False
        else:
            if not (f["sync"] or "sixteenth" in f["kinds"]) or len(f["sync"]) > 2:
                return False
    else:
        if f["s16"] < 1 or not f["rests"]:
            return False
        if typ == "sync":
            if len(f["sync"]) != 1:
                return False
        elif not f["sync"]:
            return False
        if typ == "nrest" and not 3 <= len(f["rests"]) <= 6:
            return False
    if typ == "rest" and (f["kinds"] != {want} or len(f["rests"]) < 1 or len(f["rests"]) > 3):
        return False
    if typ == "nrest" and len(f["rests"]) < 2:
        return False
    if typ in ("count",) and f["n"] > (14 if nb == 1 else 13):
        return False
    if typ == "match" and f["n"] > 11:
        return False
    if typ == "claps" and not 4 <= f["notes"] <= 13:
        return False
    if f["n"] < 4:
        return False
    return True


def make_options(rng, ex):
    """Three count lines (A, B, C): the true one and two that differ from it in exactly one count. -> (options, answer letter)"""
    true = [t.count for b in ex.bars for t in b]
    toks = all_toks(ex)
    opts = [list(true)]
    tries = 0
    while len(opts) < 3 and tries < 200:
        tries += 1
        i = rng.randrange(len(true))
        t = toks[i]
        rest = t.rest
        cur = true[i].strip("()")
        pool = [x for x in ["e", "&", "a"] if x != cur] if t.start % 4 == 0 else [x for x in ["e", "&", "a"] if x != cur] + ([str(t.start // 4 + 1)] if False else [])
        new = rng.choice(pool)
        if rest:
            new = f"({new})"
        cand = list(true)
        cand[i] = new
        if cand not in opts:
            opts.append(cand)
    rng.shuffle(opts)
    letters = "ABC"
    ans = letters[opts.index(true)]
    return [" ".join(o) for o in opts], ans


def make_card(n):
    level, typ, want = SPEC[n - 1]
    for attempt in range(4000):
        rng = random.Random(f"rt2-{n}-{attempt}")
        if level == 3 and n <= 36:
            meter, nbars = "2/4", 2
        elif level == 3:
            meter, nbars = "4/4", 1
        else:
            meter, nbars = ("4/4", "3/4", "2/4")[(n + attempt // 40) % 3], 1
        if not card_fits(meter, nbars) or not card_fits(meter, nbars, S_KEY, KEY_W):
            continue
        if level == 1:
            pool, wts = C1 + C1W, {"s s s s": 2, "e s s": 2.5, "s s e": 2.5, "q": 1.2, "h": 0.4, "qr": 0.7 if want is None else 1.5, "e er": 1.0, "er e": 1.0}
            if typ == "rest":
                pool = [c for c in pool if "r" not in c or want[0] + "r" in c.split()]
        elif level == 2:
            pool, wts = C1 + C1W + C2R + C2S, {"s s s s": 1, "e s s": 1.3, "s s e": 1.3, "q": 1.2, "h": 0.3}
            if typ == "rest":
                pool = [c for c in C1 + C1W + C2R if "r" not in c or any(w == want[0] + "r" for w in c.split())]
                wts = dict(wts)
                for c in pool:
                    if "r" in c:
                        wts[c] = 3
            elif typ != "sync":
                wts = dict(wts)
                for c in C2R + C2S:
                    wts[c] = 2.4
        else:
            pool, wts = C1 + C2R + C2S, {"s s s s": 0.8, "e s s": 1.2, "s s e": 1.2, "q": 1.0}
            if typ != "sync":
                wts = dict(wts)
                for c in C2R + C2S:
                    wts[c] = 2.0
        need = None
        if typ == "sync" or (level == 3 and typ != "sync") or (level == 2 and typ in ("count", "claps", "match") and rng.random() < 0.5):
            need = rng.choice(C2S + C2L)
        bars_cells = []
        okay = True
        for bi in range(nbars):
            nc = need if (bi == (n + attempt) % nbars and need) else None
            c = pick_cells(rng, meter, pool + ([x for x in C2L if nc] if False else []), wts, nc)
            if c is None:
                okay = False
                break
            bars_cells.append(c)
        if not okay:
            continue
        ex = Ex(f"{n}", meter, [make_bar(meter, c) for c in bars_cells], bars_cells)
        if not spec_ok(level, typ, want, ex):
            continue
        sig = (meter, tuple(tuple(c) for c in bars_cells))
        if sig in SEEN or ink_errors(ex):
            continue
        SEEN.add(sig)
        card = dict(n=n, level=level, typ=typ, want=want, ex=ex)
        if typ == "match":
            card["opts"], card["ans_letter"] = make_options(rng, ex)
        return card
    raise RuntimeError(f"no card {n}")


SEEN = set()


def ink_errors(ex):
    """Clearance and notation errors of this exercise drawn as a card and as a key entry (the generator only keeps cards that draw cleanly)."""
    out = []
    for mode, S, W in (("card", S_CARD, CARD_W), ("key", S_KEY, KEY_W)):
        out += verify_svg(exercise_svg(ex, mode, S, W, "ex"), "gen")[0]
    return out


def make_cards():
    SEEN.clear()
    return [make_card(n) for n in range(1, NCARDS + 1)]


def answer_of(c):
    ex, typ = c["ex"], c["typ"]
    f = features(ex)
    if typ == "count":
        return counts_text(ex)
    if typ == "claps":
        return str(f["notes"])
    if typ == "match":
        return c["ans_letter"]
    if typ == "rest":
        return f"{rest_names(ex)[0]} rest"
    if typ == "nrest":
        return str(len(f["rests"]))
    t = [(bi, t) for bi, b in enumerate(ex.bars) for t in b if is_sync(t)][0]
    return sync_pos(t[1], t[0], len(ex.bars))


def answer_html(c):
    a = answer_of(c)
    typ = c["typ"]
    if typ == "claps":
        return f"{a} claps"
    if typ == "match":
        return f"{a}: {escape(c['opts']['ABC'.index(a)])}"
    if typ == "nrest":
        return f"{a} rests"
    return escape(a)


def instr_text(c):
    typ, ex = c["typ"], c["ex"]
    two = len(ex.bars) == 2
    if typ == "count":
        return "Write the count for every note and rest, in order" + (", with a / between the bars" if two else "") + ". Put each rest count in (brackets)."
    if typ == "claps":
        return "Clap the rhythm. How many claps? A rest is silent: do not clap it."
    if typ == "match":
        return "Which line has the right counts for this rhythm? Write A, B or C."
    if typ == "rest":
        return "There is one kind of rest in this rhythm. What is its name? (quarter, eighth or sixteenth rest)"
    if typ == "nrest":
        return "How many rests are in this rhythm? Count every rest in " + ("both bars." if two else "this bar.")
    return ("Find the syncopated note: a long note that starts off the beat, or an eighth that starts on the e. Write its count, like \u201c& of 2\u201d."
            if not two else "Find the syncopated note. Write its bar and count, like \u201cbar 1, & of 2\u201d.")


# ------------------------------------------------------------------ glyph metrics (for exact ink boxes)
_BRAV = TTFont(os.path.join(FONTS, "bravura.woff2"))
_CMAP, _GS = _BRAV.getBestCmap(), _BRAV.getGlyphSet()
_UPM = _BRAV["head"].unitsPerEm
_BOUNDS = {}


def glyph_bounds(cp):
    if cp not in _BOUNDS:
        bp = BoundsPen(_GS)
        _GS[_CMAP[cp]].draw(bp)
        _BOUNDS[cp] = bp.bounds
    return _BOUNDS[cp]


def gbox(cp, x, y, size):
    x0, y0, x1, y1 = glyph_bounds(cp)
    k = size / _UPM
    return (x + x0 * k, y - y1 * k, x + x1 * k, y - y0 * k)


def _adv(fontfile, chars):
    f = TTFont(os.path.join(FONTS, fontfile))
    cm, hm, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    return {ch: hm[cm[ord(ch)]][0] / upm for ch in chars}


LAB_ADV = _adv("oswald-latin-700-normal.woff2", "0123456789&ea()")
CAP = 0.81


def label_box(txt, cx, base, fs):
    w = sum(LAB_ADV[ch] for ch in txt) * fs
    return (cx - w / 2, base - CAP * fs, cx + w / 2, base + 0.04 * fs)


# ------------------------------------------------------------------ drawing
def fx(v):
    return f"{v:.2f}"


def g(cp, x, y, size, grp, cls="gl", fill="#000"):
    return f'<text class="{cls}" data-g="{grp}" x="{fx(x)}" y="{fx(y)}" font-family="Bravura" font-size="{fx(size)}" fill="{fill}">&#x{cp:X};</text>'


def beat_groups(toks):
    """Runs of consecutive beamable notes (eighth, sixteenth; no rests between) inside one beat, as lists of token indices."""
    runs, cur = [], []
    for i, t in enumerate(toks):
        if t.kind in ("eighth", "sixteenth") and not t.rest:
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


def run_top(toks, run, y0, S):
    return y0 - (3.75 if any(toks[i].kind == "sixteenth" for i in run) else 3.5) * S


def beam_rects(toks, xs, y0, S):
    """(level, x, y, w, run index) of every beam: primary over each run, secondary over runs of sixteenths, stubs for a lone sixteenth in a run."""
    sw, pitch, stub = 0.13 * S, 0.75 * S, 1.25 * S
    out = []
    for ri, run in enumerate(beat_groups(toks)):
        if len(run) < 2:
            continue
        top = run_top(toks, run, y0, S)
        r = [xs[i] + HEAD_W * S / 2 for i in run]
        out.append((1, r[0] - sw, top, r[-1] - (r[0] - sw), ri))
        k = 0
        while k < len(run):
            if toks[run[k]].kind != "sixteenth":
                k += 1
                continue
            j = k
            while j + 1 < len(run) and toks[run[j + 1]].kind == "sixteenth":
                j += 1
            y2 = top + pitch
            if j > k:
                out.append((2, r[k] - sw, y2, r[j] - (r[k] - sw), ri))
            elif k == len(run) - 1:
                out.append((2, r[k] - stub, y2, stub, ri))
            else:
                out.append((2, r[k] - sw, y2, stub, ri))
            k = j + 1
    return out


def card_height(S, mode):
    return 2.0 * S + 3.9 * S + 1.0 * S + (2.0 * S + 18 if mode != "card" else 2.0 * S + 3) + (0 if mode != "card" else 0)


def y0_of(S):
    return 4.0 * S + 2.0


def svg_height(S, mode):
    y0 = y0_of(S)
    if mode == "card":
        return y0 + 2 * S + 4
    return y0 + 2 * S + 3 + 0.81 * (1.55 * S + 1.2) + 4


def exercise_svg(ex, mode, S, W, cls="ex"):
    """mode 'card' (notes only), 'key' (counts written in under every note and rest)."""
    nb = len(ex.bars)
    K, first = spacing(ex.meter, nb, S, W)
    y0 = y0_of(S)
    h = svg_height(S, mode)
    sw, beam_t = 0.13 * S, 0.5 * S
    hw = HEAD_W * S
    fs = 1.55 * S + 1.2
    out = [f'<svg class="{cls}" data-mode="{mode}" data-ex="{ex.id}" data-meter="{ex.meter}" data-nbars="{nb}" data-w="{W:.0f}" data-h="{h:.2f}" data-s="{S}" data-y0="{y0:.2f}" '
           f'xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {h:.2f}" width="{W:.0f}pt" height="{h:.2f}pt" style="display:block;overflow:hidden">']
    out.append(f'<line class="staff" x1="{STAFF_X0}" y1="{y0:.2f}" x2="{W - 1}" y2="{y0:.2f}" stroke="#000" stroke-width="{0.16 * S:.2f}"/>')
    out.append(f'<line class="bar0" data-g="bar0" x1="{STAFF_X0}" y1="{y0 - 2 * S:.2f}" x2="{STAFF_X0}" y2="{y0 + 2 * S:.2f}" stroke="#000" stroke-width="1.1"/>')
    n_, d_ = ex.meter.split("/")
    tx = STAFF_X0 + 5
    out.append(f'<g class="tsg" data-meter="{ex.meter}">' + "".join(g(DIGIT + int(txt), tx, y0 + dy, 4 * S, "ts", "ts") for txt, dy in ((n_, -S), (d_, S))) + "</g>")
    x = first
    for bi, toks in enumerate(ex.bars):
        m0 = x
        c0 = m0 + PADL
        xs = [c0 + t.start * K + hw / 2 for t in toks]
        runs = beat_groups(toks)
        run_of = {i: ri for ri, r in enumerate(runs) if len(r) > 1 for i in r}
        out.append(f'<g class="meas" data-bar="{bi}" data-meter="{ex.meter}">')
        for i, t in enumerate(toks):
            cx = xs[i]
            grp = f"b{bi}r{run_of[i]}" if i in run_of else f"b{bi}t{i}"
            out.append(f'<g class="tok" data-kind="{t.kind}" data-rest="{int(t.rest)}" data-start="{t.start}" data-x="{cx:.2f}" data-count="{escape(t.count)}" data-grp="{grp}">')
            if t.rest:
                w = {"half": 1.128, "quarter": 1.08, "eighth": 0.988, "sixteenth": 1.28}[t.kind] * S
                out.append(g(REST_GLYPH[t.kind], cx - w / 2, y0, 4 * S, grp))
            elif i in run_of:
                out.append(g(HEAD_GLYPH, cx - hw / 2, y0, 4 * S, grp))
                top = run_top(toks, runs[run_of[i]], y0, S)
                sx = cx + hw / 2 - sw / 2
                out.append(f'<line class="stem" data-g="{grp}" x1="{sx:.2f}" y1="{y0 - 0.168 * S:.2f}" x2="{sx:.2f}" y2="{top:.2f}" stroke="#000" stroke-width="{sw:.2f}"/>')
            else:
                out.append(g(NOTE_GLYPH[t.kind], cx - hw / 2, y0, 4 * S, grp))
            out.append("</g>")
            if mode in ("key", "ref"):
                cl = f'b{bi}c{i}'
                out.append(f'<text class="cnt" data-g="{cl}" x="{cx:.2f}" y="{y0 + 2 * S + 3 + CAP * fs:.2f}" text-anchor="middle" font-family="Oswald" font-weight="700" '
                           f'font-size="{fs:.2f}" fill="{ACC_TXT}">{escape(t.count)}</text>')
        for lvl, bx, by, bw, ri in beam_rects(toks, xs, y0, S):
            out.append(f'<rect class="beam" data-g="b{bi}r{ri}" data-lvl="{lvl}" x="{bx:.2f}" y="{by:.2f}" width="{bw:.2f}" height="{beam_t:.2f}" fill="#000"/>')
        out.append("</g>")
        x = m0 + PADL + METERS[ex.meter] * K + PADR
        if bi == nb - 1:
            out.append(f'<line class="barend1" data-g="barend" x1="{W - 6.5:.2f}" y1="{y0 - 2 * S:.2f}" x2="{W - 6.5:.2f}" y2="{y0 + 2 * S:.2f}" stroke="#000" stroke-width="1.1"/>')
            out.append(f'<line class="barend2" data-g="barend" x1="{W - 3.8:.2f}" y1="{y0 - 2 * S:.2f}" x2="{W - 3.8:.2f}" y2="{y0 + 2 * S:.2f}" stroke="#000" stroke-width="3"/>')
        else:
            out.append(f'<line class="bar" data-g="bar{bi + 1}" x1="{x:.2f}" y1="{y0 - 2 * S:.2f}" x2="{x:.2f}" y2="{y0 + 2 * S:.2f}" stroke="#000" stroke-width="1.1"/>')
    out.append("</svg>")
    return "".join(out)


def sym_svg(kind, rest, S=7.0, w=60.0):
    """One note or rest alone, centred in a small svg (reference page)."""
    h = 5.0 * S
    y0 = 3.8 * S
    hw = HEAD_W * S
    cx = w / 2
    if rest:
        rw = {"quarter": 1.08, "eighth": 0.988, "sixteenth": 1.28}[kind] * S
        body = g(REST_GLYPH[kind], cx - rw / 2, y0, 4 * S, "sym")
    else:
        body = g(NOTE_GLYPH[kind], cx - hw / 2, y0, 4 * S, "sym")
    return (f'<svg class="sym" data-kind="{kind}" data-rest="{int(rest)}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.1f}" width="{w:.0f}pt" height="{h:.1f}pt" '
            f'style="display:block;overflow:hidden"><line x1="6" y1="{y0}" x2="{w - 6}" y2="{y0}" stroke="#000" stroke-width="{0.16 * S:.2f}"/>{body}</svg>')


# ------------------------------------------------------------------ fonts, css
def font_css():
    f = os.path.relpath(FONTS, BUILD)
    faces = [("Oswald", 300, "normal", "oswald-latin-300-normal"), ("Oswald", 500, "normal", "oswald-latin-500-normal"),
             ("Oswald", 700, "normal", "oswald-latin-700-normal"),
             ("Source Sans 3", 400, "normal", "source-sans-3-latin-400-normal"), ("Source Sans 3", 400, "italic", "source-sans-3-latin-400-italic"),
             ("Source Sans 3", 600, "normal", "source-sans-3-latin-600-normal"), ("Source Sans 3", 700, "normal", "source-sans-3-latin-700-normal"),
             ("Bravura", 400, "normal", "bravura")]
    return "".join(f"@font-face{{font-family:'{n}';font-weight:{w};font-style:{s};src:url('{f}/{file}.woff2') format('woff2');}}" for n, w, s, file in faces)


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
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; margin-top: auto; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.cutnote { font-size: 9.5pt; font-style: italic; margin: 5pt 0 4pt; }
.grid { flex: 1; display: grid; grid-template-columns: 1fr; grid-template-rows: repeat(4, 1fr); margin-bottom: 5pt; }
.cd { border: 1pt dashed #444; padding: 9pt 14pt 7pt; display: flex; flex-direction: column; overflow: hidden; background: #fff; }
.cd .hd { display: flex; align-items: center; gap: 8pt; }
.cd .num { flex: 0 0 auto; min-width: 25pt; text-align: center; background: #fff; border: 1.6pt solid #000; border-radius: 6pt; font-family: 'Oswald'; font-weight: 700; font-size: 16pt; line-height: 1; padding: 3pt 6pt 3.5pt; }
.cd .ty { flex: 1; font-family: 'Oswald'; font-weight: 700; font-size: 13pt; text-transform: uppercase; letter-spacing: .02em; line-height: 1.2; white-space: nowrap; }
.cd .lvb { flex: 0 0 auto; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 500; font-size: 9.5pt; letter-spacing: .06em; text-transform: uppercase; padding: 2pt 6pt 2.5pt; border-radius: 3pt; line-height: 1; white-space: nowrap; }
.cd .ins { font-size: 10.5pt; line-height: 1.22; margin: 6pt 0 4pt; min-height: 26pt; }
.cd svg { flex-shrink: 0; margin-top: 2pt; }
.cd .opts { margin-top: 4pt; font-size: 10.5pt; line-height: 1.15; display: flex; gap: 26pt; }
.cd .opt { display: flex; gap: 6pt; align-items: baseline; }
.cd .opt b { font-family: 'Oswald'; font-weight: 700; font-size: 11pt; width: 11pt; }
.cd .opt span { font-family: 'Oswald'; font-weight: 500; font-size: 10.5pt; letter-spacing: .02em; }
.keys { flex: 1; display: grid; grid-template-columns: 1fr; gap: 0; align-content: start; margin-top: 4pt; }
.ke { border-bottom: .6pt solid #bbb; padding: 7pt 0 6pt; display: flex; gap: 14pt; align-items: center; }
.ke .kr { flex: 1; }
.ke .kt { display: flex; gap: 7pt; align-items: baseline; font-family: 'Oswald'; font-weight: 700; font-size: 11.5pt; text-transform: uppercase; }
.ke .kt b { background: #000; color: #fff; border-radius: 3pt; padding: 1pt 5pt 1.5pt; font-size: 9.5pt; }
.ke .kt span { font-weight: 300; font-size: 9pt; text-transform: none; }
.ke .ans { font-size: 11pt; margin-top: 4pt; line-height: 1.25; }
.ke .ans b { font-family: 'Oswald'; font-weight: 700; color: ACCTXT; }
.rr { display: flex; align-items: center; gap: 8pt; height: 29.5pt; border-bottom: .7pt solid #bbb; }
.rr .n { flex: 0 0 auto; min-width: 28pt; text-align: center; border: 1.6pt solid #000; border-radius: 6pt; font-family: 'Oswald'; font-weight: 700; font-size: 14pt; line-height: 1; padding: 3pt 4pt 3.5pt; }
.rr .tp { flex: 0 0 150pt; white-space: nowrap; font-family: 'Oswald'; font-weight: 500; font-size: 9pt; text-transform: uppercase; letter-spacing: .04em; }
.rr .tp i { display: block; font-style: normal; font-weight: 300; text-transform: none; font-size: 8.5pt; letter-spacing: 0; }
.rr .ln { flex: 1; border-bottom: 1pt solid #000; height: 18pt; }
.rr .lb { flex: 0 0 auto; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 500; font-size: 7.5pt; letter-spacing: .06em; text-transform: uppercase; padding: 2pt 5pt 2.5pt; border-radius: 3pt; line-height: 1; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13pt; margin: 8pt 0 3pt; letter-spacing: .02em; }
.doc h2 .acc { color: ACCENT; }
.doc p, .doc li { font-size: 10pt; line-height: 1.28; margin: 0 0 3.5pt; }
.doc ul, .doc ol { margin: 0 0 4pt; padding-left: 16pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 8pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 9.5pt; margin: 2pt 0 3pt; }
.doc td:first-child, .doc th:first-child, .doc td:nth-child(2) { white-space: nowrap; }
.doc td, .doc th { border: 1pt solid #000; padding: 2.5pt 6pt; text-align: left; vertical-align: top; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; }
.small { font-size: 9.5pt !important; color: #333; }
.refgrid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 7pt; margin: 3pt 0 4pt; }
.refcell { border: 1.3pt solid #000; border-radius: 6pt; text-align: center; padding: 3pt 2pt 4pt; }
.refcell svg { margin: 0 auto; }
.refcell b { display: block; font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9pt; }
.refcell span { font-size: 9.5pt; display: block; line-height: 1.2; }
.cline { font-family: 'Oswald'; font-weight: 700; font-size: 13pt; letter-spacing: .04em; margin: 3pt 0 5pt; }
.exb { margin: 3pt 0 6pt; }
.exb svg { margin-bottom: 1pt; }
.exb .exn { font-size: 10pt; }
.desks { display: flex; align-items: center; gap: 4pt; margin: 5pt 0 6pt; }
.desks .dk { border: 1.5pt solid #000; border-radius: 4pt; font-family: 'Oswald'; font-weight: 700; font-size: 12pt; width: 36pt; height: 30pt; display: flex; align-items: center; justify-content: center; }
.desks .ar { font-family: 'Oswald'; font-size: 12pt; }
""".replace("ACCENT", ACCENT).replace("ACCTXT", ACC_TXT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}{SQ_CSS}</style></head><body>{"".join(pages)}</body></html>')


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"

# ------------------------------------------------------------------ page numbers
N_CARDPAGES = NCARDS // PER_PAGE          # 10
ROUNDS = NCARDS // PER_ROUND            # 5
N_REC = 2
REC_PER = NCARDS // N_REC                 # 20
KEY_SPLIT = [(1, 10), (11, 20), (21, 30), (31, 40)]
N_KEY = len(KEY_SPLIT)
P_COVER, P_TEACH, P_REF, P_SCOOT = 1, 2, 3, 4
P_CARD0 = 5
P_REC0 = P_CARD0 + N_CARDPAGES            # 15
P_KEY0 = P_REC0 + N_REC                   # 17
P_TERMS = P_KEY0 + N_KEY                  # 21
TOTAL_PAGES = P_TERMS


def card_page_no(n):
    return P_CARD0 + (n - 1) // PER_PAGE


def key_page_no(n):
    for i, (a, b) in enumerate(KEY_SPLIT):
        if a <= n <= b:
            return P_KEY0 + i


def key_pages_for(a, b):
    """sorted key page numbers holding cards a..b"""
    return sorted({key_page_no(n) for n in range(a, b + 1)})


def key_ref_text(a, b):
    ps = key_pages_for(a, b)
    return f"page {ps[0]}" if len(ps) == 1 else f"pages {ps[0]}{EN}{ps[-1]}"


def rec_page_no(n):
    return P_REC0 + (n - 1) // REC_PER


def top(title, sub, tag, tagsub, ak=False):
    return (f'<div class="top"><div class="h t">{title}<small>{sub}</small></div>'
            f'<div class="tag"><div class="lv{" ak" if ak else ""}">{tag}</div><div class="ln">{tagsub}</div></div></div>')


# ------------------------------------------------------------------ cards
def card_html(c, key=False):
    ex, n = c["ex"], c["n"]
    lv = LEVELS[c["level"]][0]
    opts = ""
    if c["typ"] == "match":
        opts = '<div class="opts">' + "".join(f'<div class="opt" data-l="{l}"><b>{l}</b><span>{escape(o)}</span></div>' for l, o in zip("ABC", c["opts"])) + "</div>"
    return (f'<div class="cd" data-n="{n}" data-level="{c["level"]}" data-type="{c["typ"]}">'
            f'<div class="hd"><span class="num">{n}</span><span class="ty">{TYPE_NAME[c["typ"]]}</span><span class="lvb">{lv}</span></div>'
            f'<div class="ins">{escape(instr_text(c))}</div>{exercise_svg(ex, "card", S_CARD, CARD_W, "ex")}{opts}</div>')


def card_page(k, watermark=False):
    cards = CARDS[k * PER_PAGE:(k + 1) * PER_PAGE]
    lv = cards[0]["level"]
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    a, b = cards[0]["n"], cards[-1]["n"]
    return (f'<section class="page" data-kind="cards" data-page="{k + 1}">{wm}'
            f'{top("Rhythm Task Cards · Level 2", f"Cards {a}{EN}{b} · {LEVELS[lv][1]}", f"CARDS {a}{EN}{b}", f"{LEVELS[lv][0]} · cut on the dashed lines")}'
            f'<div class="cutnote">Cut along the dashed lines. Record answers on the record sheet (pages {P_REC0}{EN}{P_REC0 + N_REC - 1}); answer key on {key_ref_text(a, b)}.</div>'
            f'<div class="grid">{"".join(card_html(c) for c in cards)}</div>'
            f'{foot(COPY, f"Page {P_CARD0 + k}")}</section>')


def record_page(rp, watermark=False):
    a, b = rp * REC_PER + 1, (rp + 1) * REC_PER
    rows = []
    for c in CARDS[a - 1:b]:
        rows.append(f'<div class="rr" data-n="{c["n"]}" data-type="{c["typ"]}"><span class="n">{c["n"]}</span><span class="tp">{TYPE_NAME[c["typ"]]}<i>{escape(TYPE_SHORT_2BAR if (c["typ"] == "sync" and len(c["ex"].bars) == 2) else TYPE_SHORT[c["typ"]])}</i></span>'
                    f'<span class="ln"></span><span class="lb">{LEVELS[c["level"]][0]}</span></div>')
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    last = ('<div style="margin-top:8pt;font-family:Oswald;font-weight:500;font-size:12pt">Total correct: ______ / 40</div>' if rp == N_REC - 1 else "")
    return (f'<section class="page" data-kind="rec" data-page="{rp + 1}">{wm}'
            f'{top("Record Sheet", f"Rhythm Task Cards · Level 2 · cards {a}{EN}{b}", f"CARDS {a}{EN}{b}", f"Sheet {rp + 1} of {N_REC}")}'
            f'<div class="name">Name<span></span>Date<span class="d"></span></div>'
            f'<div>{"".join(rows)}</div>{last}'
            f'{foot(COPY, f"Page {P_REC0 + rp}")}</section>')


def key_entry(c):
    ex = c["ex"]
    return (f'<div class="ke" data-n="{c["n"]}" data-type="{c["typ"]}">{exercise_svg(ex, "key", S_KEY, KEY_W, "ex")}<div class="kr"><div class="kt"><b>{c["n"]}</b>{TYPE_NAME[c["typ"]]}<span>{LEVELS[c["level"]][0]} · {ex.meter}</span></div>'
            f'<div class="ans" data-ans="{escape(answer_of(c))}">Answer: <b>{answer_html(c)}</b></div></div></div>')


def key_page(i, watermark=False):
    a, b = KEY_SPLIT[i]
    return (f'<section class="page" data-kind="key" data-page="{i + 1}">'
            f'{top("Answer Key", f"Cards {a}{EN}{b}", "ANSWER KEY", "Counts are written under each note and rest", ak=True)}'
            f'<div class="keys">{"".join(key_entry(c) for c in CARDS[a - 1:b])}</div>'
            f'{foot(COPY, f"Answer key · Page {P_KEY0 + i}")}</section>')


# ------------------------------------------------------------------ teacher notes, reference, scoot, terms
def level_rows():
    rows = []
    for lv in (1, 2, 3):
        cs = [c for c in CARDS if c["level"] == lv]
        meters = ", ".join(sorted({c["ex"].meter for c in cs}))
        nb = sorted({len(c["ex"].bars) for c in cs})
        rows.append((lv, cs[0]["n"], cs[-1]["n"], len(cs), meters, nb))
    return rows


LEVEL_SKILL = {1: "Sixteenth notes in groups of four, or paired with eighth notes; quarter and eighth rests.",
               2: "Adds syncopation (a long note starting on the &, or an eighth starting on the e) and sixteenth rests.",
               3: "Everything together: sixteenth notes, syncopation and rests in the same rhythm."}


def teacher_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    lrows = "".join(f'<tr><td><b>Level {lv}</b></td><td>{a}{EN}{b} ({n} cards)</td><td>{LEVEL_SKILL[lv]}</td><td>{m}; {"1 bar" if nb == [1] else "2 bars or 1 bar" if nb == [1, 2] else "2 bars"}</td></tr>'
                    for lv, a, b, n, m, nb in level_rows())
    types = {}
    for c in CARDS:
        types.setdefault(c["typ"], []).append(c["n"])
    trows = "".join(f'<tr><td><b>{TYPE_NAME[t]}</b></td><td>{len(types[t])} card{"s" if len(types[t]) != 1 else ""}</td></tr>' for t in ("count", "claps", "match", "rest", "sync", "nrest"))
    return (f'<section class="page doc" data-kind="teach">{wm}<div class="rule"><h1>Teacher Notes</h1><div class="l" style="font-size:13pt">'
            f'{TITLE} · Level 2 · grades {GRADES_TXT}</div></div>'
            f'<p>{NCARDS} task cards that follow Music Task Cards: Rhythm Reading (Level 1). Students already read quarter, half and eighth notes and quarter rests; '
            f'these cards add sixteenth notes, syncopation and sixteenth rests. Every bar on every card adds up to its time signature and the answer key is recomputed from the notes.</p>'
            f'<h2>The three levels <span class="acc">·</span></h2>'
            f'<table><tr><th>Level</th><th>Cards</th><th>New skill</th><th>Meter and length</th></tr>{lrows}</table>'
            f'<h2>Six kinds of card <span class="acc">·</span></h2>'
            f'<table><tr><th>Task</th><th>How many</th></tr>{trows}</table>'
            f'<h2>How the rhythms are written <span class="acc">·</span></h2>'
            f'<ul><li>Cards are in 2/4, 3/4 or 4/4: the quarter note is the beat. Counts are <b>1 e &amp; a 2 e &amp; a</b>. Stems are drawn up on a one-line staff.</li>'
            f'<li>Rests are counted too. The count of a rest is written in (brackets), like 1 (e) &amp; a.</li>'
            f'<li><b>Syncopation</b> on these cards means one of two things: a note of a beat or longer that starts on the &amp; (an off-beat), or an eighth note that starts on the e between two sixteenth notes. '
            f'Each Find the syncopation card has exactly one.</li>'
            f'<li>Rests drawn: quarter, eighth and sixteenth rests.</li></ul>'
            f'<h2>Five ways to use the cards <span class="acc">·</span></h2>'
            f'<ol><li><b>Center:</b> a page of 4 cards, a pencil and a record sheet.</li><li><b>Scoot:</b> see the scoot directions on page {P_SCOOT}.</li>'
            f'<li><b>Whole-class clap:</b> show a card on the projector and clap and count together.</li>'
            f'<li><b>Exit ticket:</b> hand one card to each student on the way out.</li><li><b>Partner check:</b> partners swap record sheets and mark them with the key (pages {P_KEY0}{EN}{P_KEY0 + N_KEY - 1}).</li></ol>'
            f'<p class="small">National Core Arts Standards, Music: MU:Pr4.2 (analyzing notation to prepare a performance), grades {GRADES_TXT}. Optional alignment. '
            f'No songs, lyrics or copyrighted characters are used.</p>'
            f'{foot(COPY, f"Page {P_TEACH}")}</section>')


REF_EXAMPLES = [("Sixteenth notes", "4/4", ["s s s s", "e s s", "s s e", "q"], "Four sixteenth notes share one beat: count 1 e & a."),
                ("Rests are counted", "4/4", ["qr", "sr s s s", "e er", "q"], "A rest is silent but still takes its count. Write its count in (brackets)."),
                ("Syncopation: starts on the &", "4/4", ["e q e", "q", "q"], "The long note starts on the & of 1 and is held across beat 2."),
                ("Syncopation: starts on the e", "2/4", ["s e s", "e e"], "The eighth note starts on the e, between two sixteenth notes.")]


def ref_ex(i):
    title, meter, cells, _ = REF_EXAMPLES[i]
    return Ex(f"R{i + 1}", meter, [make_bar(meter, cells)], [cells])


def reference_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    cells = [("Quarter note", "quarter", False, "1 beat"), ("Eighth note", "eighth", False, "\u00bd beat"), ("Sixteenth note", "sixteenth", False, "\u00bc beat"),
             ("Quarter rest", "quarter", True, "1 beat of silence"), ("Eighth rest", "eighth", True, "\u00bd beat of silence"), ("Sixteenth rest", "sixteenth", True, "\u00bc beat of silence")]
    grid = "".join(f'<div class="refcell">{sym_svg(k, r)}<b>{nm}</b><span>{bt}</span></div>' for nm, k, r, bt in cells)
    exs = "".join(f'<div class="exb"><div class="h" style="font-size:11.5pt">{REF_EXAMPLES[i][0]}</div>{exercise_svg(ref_ex(i), "ref", S_REF, 520.0, "ex")}'
                  f'<div class="exn">{REF_EXAMPLES[i][3]}</div></div>' for i in range(len(REF_EXAMPLES)))
    return (f'<section class="page doc" data-kind="ref">{wm}<div class="rule"><h1>Student Reference</h1><div class="l" style="font-size:13pt">Sixteenth notes, rests and syncopation</div></div>'
            f'<div class="refgrid">{grid}</div><div class="cline">Counting one beat: 1 e &amp; a · 2 e &amp; a · 3 e &amp; a · 4 e &amp; a</div>{exs}'
            f'{foot(COPY, f"Page {P_REF}")}</section>')


def scoot_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    rows = "".join(f'<tr><td><b>Round {r + 1}</b></td><td>Cards {r * PER_ROUND + 1}{EN}{(r + 1) * PER_ROUND}</td><td>{LEVELS[CARDS[r * PER_ROUND]["level"]][0]}</td><td>Pages {P_CARD0 + 2 * r}{EN}{P_CARD0 + 2 * r + 1}</td></tr>' for r in range(ROUNDS))
    desks = '<span class="ar">\u2192</span>'.join(f'<span class="dk">{i}</span>' for i in range(1, PER_ROUND + 1))
    return (f'<section class="page doc" data-kind="scoot">{wm}<div class="rule"><h1>Scoot Directions</h1><div class="l" style="font-size:13pt">Two card pages (8 cards) are one round</div></div>'
            f'<h2>Set up <span class="acc">·</span></h2>'
            f'<ol><li>Print and cut the card pages (pages {P_CARD0}{EN}{P_CARD0 + N_CARDPAGES - 1}), 4 cards to a page. Choose a round from the table; each round uses 8 cards.</li>'
            f'<li>Put one card on each of 8 desks and number the desks 1 to 8. Card numbers do not need to match the desk numbers.</li>'
            f'<li>Give every student a record sheet (pages {P_REC0}{EN}{P_REC0 + N_REC - 1}) and a pencil.</li></ol>'
            f'<table><tr><th>Round</th><th>Cards</th><th>Level</th><th>Printed on</th></tr>{rows}</table>'
            f'<div class="desks">{desks}</div>'
            f'<h2>How to scoot <span class="acc">·</span></h2>'
            f'<ol><li>Each student starts at a different desk and reads the card there.</li>'
            f'<li>Students write the answer on the record sheet, in the row with the same number as the card.</li>'
            f'<li>When you call \u201cScoot!\u201d, everyone moves one desk forward, in the direction of the arrows. The student at desk 8 moves to desk 1.</li>'
            f'<li>Keep going until everyone has been to all 8 desks, then check the answers with the key (pages {P_KEY0}{EN}{P_KEY0 + N_KEY - 1}).</li></ol>'
            f'<h2>Timing and tips <span class="acc">·</span></h2>'
            f'<ul><li>Allow about 60 to 90 seconds a card on Level 1 and a little longer on Levels 2 and 3. A round of 8 takes about 10 to 12 minutes.</li>'
            f'<li>Fewer than 8 students: leave some desks empty with their cards in place and skip them. More than 8: print a second copy of the two pages and run two groups at once.</li>'
            f'<li>Clapping is allowed in a whisper: students tap the rhythm on the desk with one finger.</li>'
            f'<li>If time runs out, collect the record sheets and finish the round the next day.</li></ul>'
            f'{foot(COPY, f"Page {P_SCOOT}")}</section>')


def terms_page(watermark=False):
    return (f'<section class="page doc" data-kind="terms"><div class="rule"><h1>Thank You and Terms of Use</h1><div class="l" style="font-size:13pt">{TITLE} · Level 2</div></div>'
            f'<h2>Thank you and please rate this resource</h2><p>Thank you for choosing {BRAND}. Please leave a rating on Teachers Pay Teachers: you earn TpT credits for feedback, and it helps other teachers find this resource. '
            f'Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Terms of use</h2><p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. One teacher\u2019s licence for use with their own students.</p>'
            f'<p><b>You may:</b> copy for your own classes; post to a password-protected class site; use with your students when you have a sub.</p>'
            f'<p><b>You may not:</b></p>'
            f'<ul><li>Share with other teachers, schools or districts (additional licences are on TpT).</li><li>Post any part of it on a public website, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
                        f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. If something looks wrong, let me know there and I will fix it.</p>'
            f'<h2>Credits</h2><ul><li>Rhythms, layouts and answer keys: original work, {BRAND} by {STORE}.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'{foot(COPY, f"Page {P_TERMS}")}</section>')


# ------------------------------------------------------------------ cover and square previews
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
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 18px; }
.cover .panel { position: absolute; left: 40px; top: 76px; width: 424px; height: 734px; background: ACCENT; border-radius: 18px; }
.cover .t1 { position: absolute; left: 70px; top: 100px; font-family: 'Oswald'; font-weight: 700; font-size: 100px; line-height: 1; color: #fff; letter-spacing: .01em; white-space: nowrap; }
.cover .t2 { position: absolute; left: 70px; top: 204px; font-family: 'Oswald'; font-weight: 700; font-size: 128px; line-height: 1; color: #fff; letter-spacing: .01em; white-space: nowrap; }
.cover .t3 { position: absolute; left: 70px; top: 330px; font-family: 'Oswald'; font-weight: 700; font-size: 128px; line-height: 1; color: #fff; letter-spacing: .01em; white-space: nowrap; }
.cover .lvl { position: absolute; left: 70px; top: 486px; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 58px; padding: 8px 26px 10px; border-radius: 10px; line-height: 1; letter-spacing: .04em; white-space: nowrap; }
.cover .rib1 { position: absolute; left: 70px; top: 602px; background: #fff; color: #000; font-family: 'Oswald'; font-weight: 700; font-size: 40px; padding: 7px 20px 9px; border-radius: 8px; line-height: 1; letter-spacing: .03em; white-space: nowrap; }
.cover .rib2 { position: absolute; left: 70px; top: 676px; background: #fff; color: #000; font-family: 'Oswald'; font-weight: 700; font-size: 40px; padding: 7px 20px 9px; border-radius: 8px; line-height: 1; letter-spacing: .03em; white-space: nowrap; }
.cover .mock { position: absolute; left: 314px; top: 604px; width: 122px; height: auto; transform: rotate(5deg); border: 2px solid #000; box-shadow: 4px 4px 0 #000; background: #fff; }
.cover .cards { position: absolute; left: 496px; top: 76px; width: 464px; display: flex; flex-direction: column; gap: 18px; }
.cover .cc { border: 3px solid #000; border-radius: 14px; background: #fff; padding: 8px 16px 4px; height: 170px; overflow: hidden; }
.cover .cc .ch { display: flex; align-items: center; gap: 12px; margin-bottom: 2px; }
.cover .cc .cn { border: 3px solid #000; border-radius: 9px; font-family: 'Oswald'; font-weight: 700; font-size: 30px; line-height: 1; padding: 3px 10px 5px; }
.cover .cc .ct { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 24px; line-height: 1; white-space: nowrap; flex: 1; }
.cover .cc .cl { background: #000; color: #fff; font-family: 'Oswald'; font-weight: 500; font-size: 20px; text-transform: uppercase; padding: 4px 11px 5px; border-radius: 6px; line-height: 1; letter-spacing: .05em; white-space: nowrap; }
.cover .cc svg { display: block; margin-top: 9px; }
.cover .cc .ci { font-size: 14.5px; line-height: 1.15; margin-top: 2px; }
.cover .series { position: absolute; left: 40px; right: 40px; top: 842px; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 27px; letter-spacing: .1em; text-transform: uppercase; white-space: nowrap; }
.cover .series em { font-style: normal; color: ACCTXT; }
.card { box-sizing: border-box; border: 2px solid #000; border-radius: 8px; background: #fff; }
.sqcard { width: 436px; border: 2px solid #000; border-radius: 10px; padding: 12px 14px 10px; background: #fff; height: 214px; overflow: hidden; }
.sqcard .ch { display: flex; align-items: center; gap: 8px; margin-bottom: 4px; }
.sqcard .cn { border: 2.5px solid #000; border-radius: 7px; font-family: 'Oswald'; font-weight: 700; font-size: 22px; line-height: 1; padding: 2px 7px 3px; }
.sqcard .ct { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 17px; line-height: 1; white-space: nowrap; flex: 1; }
.sqcard .ci { font-size: 15px; line-height: 1.2; margin: 7px 0 0; min-height: 36px; }
.sqcard svg { display: block; margin-top: 12px; }
.sqcard .co { font-family: 'Oswald'; font-weight: 500; font-size: 13px; line-height: 1.25; margin-top: 12px; display: flex; gap: 16px; white-space: nowrap; }
""".replace("ACCENT", ACCENT).replace("LIGHT", LIGHT).replace("ACCTXT", ACC_TXT)

COVER_PICKS = ((1, "claps"), (2, "sync"), (2, "rest"), (3, "count"))     # the four cards shown on the cover (levels 1, 2, 2, 3)


def scaled(svg, px):
    """Same svg drawn at a pixel width (the viewBox keeps the proportions)."""
    w = float(re.search(r'data-w="([\d.]+)"', svg).group(1))
    h = float(re.search(r'data-h="([\d.]+)"', svg).group(1))
    svg = re.sub(r'width="[\d.]+pt" height="[\d.]+pt"', f'width="{px}px" height="{h * px / w:.1f}px"', svg, 1)
    return svg


def cover_cards():
    out = []
    for lv, want in COVER_PICKS:
        c = next(c for c in CARDS if c["level"] == lv and c["typ"] == want)
        out.append(f'<div class="cc chk"><div class="ch"><span class="cn">{c["n"]}</span><span class="ct">{TYPE_NAME[c["typ"]]}</span><span class="cl">{LEVELS[lv][0]}</span></div>'
                   f'<div class="ci">{escape(instr_text(c))}</div>{scaled(exercise_svg(c["ex"], "card", 9.0, 470.0, "cvx"), 420)}</div>')
    return out


def cover_body(mock_src):
    return (f'<div class="sq cover">'
            f'<div class="store chk" style="position:absolute;top:28px;left:0;right:0;margin:0 auto;width:max-content">{BRAND}</div>'
            f'<div class="panel" data-edge="1"></div>'
            f'<div class="t1">RHYTHM</div><div class="t2">TASK</div><div class="t3">CARDS</div>'
            f'<div class="lvl chk">LEVEL 2</div><div class="rib1 chk">{NCARDS} CARDS</div><div class="rib2 chk">3 LEVELS</div>'
            f'<img class="mock" src="{mock_src}">'
            f'<div class="cards">{"".join(cover_cards())}</div>'
            f'<div class="series chk">Rhythm reading series <em>\u00b7</em> sixteenths <em>\u00b7</em> syncopation <em>\u00b7</em> rests</div>'
            f'<div class="band chk" data-edge="1">GRADES {GRADES_TXT} <em>\u00b7</em> {TOTAL_PAGES} PAGES <em>\u00b7</em> SCOOT + KEYS</div></div>')


def cover_page(mock_src):
    return (f'<section class="page" data-kind="cover" style="padding:0"><div style="position:absolute;left:50%;top:50%;width:1000px;height:1000px;margin:-500px 0 0 -500px;'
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
    labs = [f"Level 1 \u00b7 cards 1{EN}16", f"Level 2 \u00b7 cards 17{EN}32", f"Level 3 \u00b7 cards 33{EN}40"]
    shots = "".join(shot(img[i], 290, labs[i]) for i in range(3))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:22px">3 levels of rhythm cards</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:10px">Sixteenths, then syncopation and rests, then all together</div>'
        f'<div style="display:flex;gap:36px;margin-top:34px">{shots}</div>'
        f'<div class="chk" style="margin-top:34px;font-family:Oswald;font-weight:300;font-size:27px;line-height:1.35;text-align:center;white-space:nowrap">'
        f'<b style="font-weight:700">Level 1</b> sixteenth notes · <b style="font-weight:700">Level 2</b> syncopation and sixteenth rests<br>'
        f'<b style="font-weight:700">Level 3</b> sixteenths, syncopation and rests together</div>'
        f'<div class="band chk" data-edge="1">{NCARDS} cards <em>·</em> {PER_LEVEL[1]} + {PER_LEVEL[2]} + {PER_LEVEL[3]} by level</div></div>')


def preview_square_2(img):
    pair = "".join(shot(img[i], 424, lab) for i, lab in ((0, "Scoot directions"), (1, "Record sheet")))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:66px;margin-top:22px">Scoot, record, check</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:10px">Directions, a numbered record sheet and an answer key are included</div>'
        f'<div style="display:flex;gap:64px;margin-top:34px">{pair}</div>'
        f'<div class="band chk" data-edge="1">{ROUNDS} scoot rounds <em>·</em> {N_REC} record sheets <em>·</em> keys</div></div>')


def sq_card(c):
    opts = ""
    if c["typ"] == "match":
        opts = '<div class="co">' + "".join(f"<span>{l}&nbsp; {escape(o)}</span>" for l, o in zip("ABC", c["opts"])) + "</div>"
    return (f'<div class="sqcard chk"><div class="ch"><span class="cn">{c["n"]}</span><span class="ct">{TYPE_NAME[c["typ"]]}</span></div>'
            f'<div class="ci">{escape(instr_text(c))}</div>{scaled(exercise_svg(c["ex"], "card", S_CARD, CARD_W, "sqx"), 398)}{opts}</div>')


PREVIEW3_NUMS = ((1, "claps"), (1, "match"), (2, "sync"), (2, "rest"), (3, "nrest"), (3, "count"))


def preview3_cards():
    out = []
    for lv, typ in PREVIEW3_NUMS:
        out.append(next(c for c in CARDS if c["level"] == lv and c["typ"] == typ))
    return out


def preview_square_3():
    cards = "".join(sq_card(c) for c in preview3_cards())
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:60px;margin-top:20px">Six of the {NCARDS} cards</div>'
        f'<div style="display:grid;grid-template-columns:repeat(2,436px);gap:20px 20px;margin-top:30px;justify-content:center">{cards}</div>'
        f'<div class="band chk" data-edge="1">2 from each level <em>·</em> {len(set(c["typ"] for c in CARDS))} kinds of task</div></div>')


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
    pages = [cover_page(mock_src), teacher_page(), reference_page(), scoot_page()]
    pages += [card_page(k) for k in range(N_CARDPAGES)]
    pages += [record_page(r) for r in range(N_REC)]
    pages += [key_page(i) for i in range(N_KEY)]
    pages.append(terms_page())
    return pages


SHOT_PAGES = [("card", 0), ("card", 4), ("card", 8), ("scoot", 0), ("rec", 0)]       # watermarked pages the square previews use
MOCK_PAGE = ("card", 3)
PREVIEW_PICKS = [("ref", 0), ("card", 0), ("card", 4), ("scoot", 0)]


def page_of(kind, i, wm):
    return {"card": lambda: card_page(i, wm), "scoot": lambda: scoot_page(wm), "rec": lambda: record_page(i, wm), "ref": lambda: reference_page(wm), "teach": lambda: teacher_page(wm)}[kind]()


def tally():
    """Countable facts about the cards, computed from the data (the check recomputes them from the drawn pages)."""
    fs = [features(c["ex"]) for c in CARDS]
    d = {}
    d["s16"] = sum(1 for f in fs if f["s16"] >= 1)
    d["sync"] = sum(1 for f in fs if f["sync"])
    d["rests"] = sum(1 for f in fs if f["rests"])
    d["restkinds"] = {k: sum(1 for f in fs if k in f["kinds"]) for k in ("quarter", "eighth", "sixteenth")}
    d["bars"] = sum(len(c["ex"].bars) for c in CARDS)
    d["types"] = {t: sum(1 for c in CARDS if c["typ"] == t) for t in TYPE_NAME}
    d["sync_cards_l2"] = sum(1 for c in CARDS if c["level"] == 2 and features(c["ex"])["sync"])
    d["l1_s16"] = sum(1 for c in CARDS if c["level"] == 1 and features(c["ex"])["s16"])
    d["l3_all"] = sum(1 for c in CARDS if c["level"] == 3 and features(c["ex"])["s16"] and features(c["ex"])["sync"] and features(c["ex"])["rests"])
    d["meters"] = {m: sum(1 for c in CARDS if c["ex"].meter == m) for m in METERS}
    return d


def listing_text():
    t = tally()
    ty = t["types"]
    desc = f"""Students can count eighth notes, but sixteenth notes, syncopation and rests make them freeze? These {NCARDS} printable rhythm task cards give grade {GRADES_TXT} students the next step: read a one-bar or two-bar rhythm, then count it, clap it, match it or find the syncopation. Scoot directions, a numbered record sheet and a full answer key are included, so the cards can run as a center without you clapping every one.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
• Cover and teacher notes: the 3 levels, the 6 kinds of card, how rhythms are written (2 pages)
• Student reference page: note and rest values, counting 1 e & a, and 4 worked examples (1 page)
• Scoot directions with a table of {ROUNDS} rounds (1 page)
• {NCARDS} task cards, 4 to a page, with dashed cutting lines ({N_CARDPAGES} pages)
• Student record sheet with {NCARDS} numbered rows, in {N_REC} pages ({N_REC} pages)
• Answer key for all {NCARDS} cards, with the counts written under every note and rest ({N_KEY} pages)
• Thank-you and terms of use page (1 page)

THREE LEVELS
• Level 1 (cards 1{EN}16, {PER_LEVEL[1]} cards): sixteenth notes in groups of four and with eighth notes; quarter and eighth rests
• Level 2 (cards 17{EN}32, {PER_LEVEL[2]} cards): adds syncopation and sixteenth rests
• Level 3 (cards 33{EN}40, {PER_LEVEL[3]} cards): sixteenth notes, syncopation and rests together, in two bars of 2/4 or one full bar of 4/4
All cards are in 2/4, 3/4 or 4/4 and every bar adds up to its time signature.

SIX KINDS OF CARD
• Write the counts ({ty['count']} cards): write 1 e & a counts for every note and rest
• Clap and count ({ty['claps']} cards): how many claps? Rests are silent
• Match the counts ({ty['match']} cards): choose A, B or C
• Name the rest ({ty['rest']} cards): quarter, eighth or sixteenth rest
• Find the syncopation ({ty['sync']} cards): write the count where the syncopated note starts, like & of 2
• Count the rests ({ty['nrest']} cards): how many rests?

COUNTABLE DETAILS
• Sixteenth notes appear on {t['s16']} of the {NCARDS} cards, syncopation on {t['sync']} cards and rests on {t['rests']} cards
• Rests drawn: quarter rests ({t['restkinds']['quarter']} cards), eighth rests ({t['restkinds']['eighth']} cards) and sixteenth rests ({t['restkinds']['sixteenth']} cards)
• Syncopation here means a note of a beat or longer that starts on the &, or an eighth note that starts on the e between two sixteenths
• Rhythms are written on a one-line staff with stems up; rests are counted and their counts written in (brackets)

HOW IT WORKS
Print, cut apart on the dashed lines and put the cards at a center, around the room for a scoot, or on the projector for a whole-class clap. Students write each answer in the record-sheet row with the card number, then check with the key. A scoot round uses 8 cards (two card pages) on 8 desks; the scoot page shows the {ROUNDS} rounds and which cards each uses.

GOOD TO KNOW
• Grades {GRADES_TXT}: general music, recorder, band and orchestra. Follows Music Task Cards: Rhythm Reading (Level 1); students should already read quarter, half and eighth notes and quarter rests
• Evergreen: works any time of the year
• Prints well in black and white
• No songs, lyrics or copyrighted characters

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.
"""
    up = f"""# UPLOAD: {TITLE}, Level 2 (TpT 180)

These fields follow the order of TpT's "Add a resource" form. Evergreen item: list any time. Follow-on to TpT 127 (Level 1 rhythm task cards).

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL_PAGES} pages, US Letter portrait.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages (student reference, a Level 1 card page, a Level 2 card page, scoot directions; no answer key page).

## 1. Title

```
{LISTING_TITLE}
```
({len(LISTING_TITLE)} characters; the limit is 80.)

## 2. Description

```
{desc}```

## 3. Grades

3, 4, 5, 6 (tpt.json: 3rd-grade to 6th-grade)

## 4. Subjects

- Music

## 5. Resource type

- Task Cards
- Centers
- Printables
- Activities
- Assessment

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Pr4.2 (analyzing notation to prepare a performance), grades {GRADES_TXT}. Optional.

## 7. Price

**${PRICE}** ({TOTAL_PAGES}-page classroom single).

## 8. Free or paid / preview

Paid. Preview PDF: student reference, a Level 1 card page, a Level 2 card page and the scoot directions, all watermarked. The images show real student pages only and no answer key page.

## 9. Before you publish

- [ ] Nothing seasonal in the listing; it can go live right away.
- Open owner question: logo beside HUDSON BEAT (see tpt/STYLE.md).
"""
    tj = {"price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
          "grades": ["3rd-grade", "4th-grade", "5th-grade", "6th-grade"], "subjects": ["Music"],
          "tags": ["Task Cards", "Centers", "Printables", "Activities", "Assessment"], "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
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
    shots_html = [page_of(k, i, True) for k, i in SHOT_PAGES] + [page_of(*MOCK_PAGE, False)]
    shots = write("shots.html", html_doc(shots_html, "shots"))
    prev = write("preview.html", html_doc([page_of(k, i, True) for k, i in PREVIEW_PICKS], "Preview"))
    render([{"html": shots, "pdf": os.path.join(BUILD, "shots.pdf")}, {"html": prev, "pdf": PREVIEW_PDF}])
    names = []
    for n in range(len(shots_html)):
        subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(n + 1), "-l", str(n + 1), "-singlefile", os.path.join(BUILD, "shots.pdf"),
                        os.path.join(BUILD, f"sh{n + 1}")], check=True)
        names.append(f"sh{n + 1}.png")
    full = write("resource.html", html_doc(full_pages(names[-1]), TITLE))
    render([{"html": full, "pdf": PDF}])     # second pass: page 1 now finds the mock-up image
    sq = [write("cover.html", cover_square(names[-1])), write("p1.html", preview_square_1([names[0], names[1], names[2]])),
          write("p2.html", preview_square_2([names[3], names[4]])), write("p3.html", preview_square_3())]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    up, tj = listing_text()
    with open(UPLOAD, "w") as f:
        f.write(up)
    with open(TPT_JSON, "w") as f:
        json.dump(tj, f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")


# ------------------------------------------------------------------ checks
def verify_data():
    errs = []
    if len(CARDS) != NCARDS:
        errs.append("card count")
    for c in CARDS:
        ex = c["ex"]
        for bi, b in enumerate(ex.bars):
            pos = 0
            for t in b:
                if t.start != pos or t.dur != DUR[t.kind]:
                    errs.append(f"card {c['n']} bar {bi + 1}: token start/duration")
                pos += t.dur
            if pos != METERS[ex.meter]:
                errs.append(f"card {c['n']} bar {bi + 1}: adds to {pos} sixteenths, {ex.meter} needs {METERS[ex.meter]}")
            if all(t.rest for t in b):
                errs.append(f"card {c['n']} bar {bi + 1}: only rests")
        if c["typ"] == "match":
            if sorted(c["opts"]) != sorted(set(c["opts"])) or len(c["opts"]) != 3:
                errs.append(f"card {c['n']}: options not distinct")
        if not card_fits(ex.meter, len(ex.bars)):
            errs.append(f"card {c['n']}: does not fit")
    return errs


def attr(tag, name):
    m = re.search(rf'\b{name}="([^"]*)"', tag)
    return m.group(1) if m else None


def svg_blocks(html):
    return re.findall(r'<svg class="(?:ex|cvx|sqx)"[^>]*>.*?</svg>', html, re.S)


def rect_gap(a, b):
    dx = max(b[0] - a[2], a[0] - b[2], 0)
    dy = max(b[1] - a[3], a[1] - b[3], 0)
    return (dx * dx + dy * dy) ** 0.5


def parse_svg(block):
    """-> dict: meter, nbars, bars [[tok dict]], ink boxes [(grp, kind, box)], counts shown."""
    head = re.match(r"<svg [^>]*>", block).group(0)
    S = float(attr(head, "data-s"))
    W, H = float(attr(head, "data-w")), float(attr(head, "data-h"))
    bars = []
    for chunk in re.split(r'(?=<g class="meas")', block)[1:]:
        mh = re.match(r'<g class="meas"[^>]*>', chunk).group(0)
        toks = []
        for t in re.finditer(r'<g class="tok"([^>]*)>(.*?)</g>', chunk, re.S):
            a, inner = t.group(1), t.group(2)
            cps = [int(x, 16) for x in re.findall(r"&#x([0-9A-F]+);", inner)]
            toks.append(dict(kind=attr(a, "data-kind"), rest=int(attr(a, "data-rest")), start=int(attr(a, "data-start")), x=float(attr(a, "data-x")),
                             count=unescape(attr(a, "data-count")), grp=attr(a, "data-g") or attr(a, "data-grp"), glyphs=cps, stems=len(re.findall(r'class="stem"', inner))))
        beams = [(int(attr(m.group(0), "data-lvl")), float(attr(m.group(0), "x")), float(attr(m.group(0), "y")), float(attr(m.group(0), "width")), float(attr(m.group(0), "height")),
                  attr(m.group(0), "data-g")) for m in re.finditer(r'<rect class="beam"[^>]*>', chunk)]
        bars.append(dict(meter=attr(mh, "data-meter"), toks=toks, beams=beams))
    boxes = []
    for m in re.finditer(r'<text class="(gl|ts)" data-g="([^"]+)" x="([-\d.]+)" y="([-\d.]+)" font-family="Bravura" font-size="([\d.]+)"[^>]*>&#x([0-9A-F]+);</text>', block):
        boxes.append((m.group(2), "ts" if m.group(1) == "ts" else "glyph", gbox(int(m.group(6), 16), float(m.group(3)), float(m.group(4)), float(m.group(5)))))
    for m in re.finditer(r'<line class="(stem|bar0|bar|barend1|barend2)" data-g="([^"]+)" x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)" stroke="#000" stroke-width="([\d.]+)"', block):
        kind, grp, x1, y1, x2, y2, sw = m.group(1), m.group(2), *(float(v) for v in m.groups()[2:])
        boxes.append((grp, kind, (min(x1, x2) - sw / 2, min(y1, y2), max(x1, x2) + sw / 2, max(y1, y2))))
    for m in re.finditer(r'<rect class="beam" data-g="([^"]+)" data-lvl="\d" x="([-\d.]+)" y="([-\d.]+)" width="([\d.]+)" height="([\d.]+)"', block):
        x, y, w, h = (float(v) for v in m.groups()[1:])
        boxes.append((m.group(1), "beam", (x, y, x + w, y + h)))
    shown = []
    for m in re.finditer(r'<text class="cnt" data-g="([^"]+)" x="([-\d.]+)" y="([-\d.]+)"[^>]*font-size="([\d.]+)"[^>]*>([^<]*)</text>', block):
        txt = unescape(m.group(5))
        shown.append(txt)
        boxes.append((m.group(1), "label", label_box(txt, float(m.group(2)), float(m.group(3)), float(m.group(4)))))
    return dict(head=head, S=S, W=W, H=H, meter=attr(head, "data-meter"), nbars=int(attr(head, "data-nbars")), mode=attr(head, "data-mode"), ex=attr(head, "data-ex"),
                bars=bars, boxes=boxes, shown=shown)


def recount(start):
    b, r = divmod(start, 4)
    return {0: str(b + 1), 1: "e", 2: "&", 3: "a"}[r]


GLYPH_KIND = {0xE1D3: ("half", 0), 0xE1D5: ("quarter", 0), 0xE1D7: ("eighth", 0), 0xE1D9: ("sixteenth", 0), 0xE4E4: ("half", 1), 0xE4E5: ("quarter", 1), 0xE4E6: ("eighth", 1), 0xE4E7: ("sixteenth", 1)}
SIXT = {"half": 8, "quarter": 4, "eighth": 2, "sixteenth": 1}


def verify_svg(block, where):
    """Re-derive everything from the drawn SVG. -> (errors, parsed)"""
    errs = []
    p = parse_svg(block)
    tag = f"{where} ex {p['ex']}"
    S, W, H = p["S"], p["W"], p["H"]
    meter = p["meter"]
    total = {"2/4": 8, "3/4": 12, "4/4": 16}[meter]
    if len(p["bars"]) != p["nbars"]:
        errs.append(f"{tag}: {len(p['bars'])} measure groups, expected {p['nbars']}")
    ts = [int(c, 16) - 0xE080 for c in re.findall(r'class="ts" data-g="ts"[^>]*>&#x([0-9A-F]+);', p["head"] + block)]
    if ts != [int(x) for x in meter.split("/")]:
        errs.append(f"{tag}: time signature digits {ts} differ from {meter}")
    if len(re.findall(r'class="staff"', block)) != 1 or len(re.findall(r'class="bar0"', block)) != 1 or len(re.findall(r'class="barend2"', block)) != 1:
        errs.append(f"{tag}: staff or end barlines")
    if len(re.findall(r'<line class="bar"', block)) != p["nbars"] - 1:
        errs.append(f"{tag}: inner barline count")
    for bi, bm in enumerate(p["bars"]):
        if bm["meter"] != meter:
            errs.append(f"{tag} bar {bi + 1}: meter attribute")
        pos = 0
        toks = bm["toks"]
        for t in toks:
            kind, rest = t["kind"], t["rest"]
            gl = [c for c in t["glyphs"]]
            if t["start"] != pos:
                errs.append(f"{tag} bar {bi + 1}: token starts at {t['start']}, expected {pos}")
            if kind not in SIXT:
                errs.append(f"{tag} bar {bi + 1}: unknown kind {kind}")
                continue
            if gl[0] != 0xE0A4 and GLYPH_KIND.get(gl[0]) != (kind, rest):
                errs.append(f"{tag} bar {bi + 1}: glyph {gl[0]:X} does not match {kind} rest={rest}")
            if rest and t["stems"]:
                errs.append(f"{tag} bar {bi + 1}: rest with a stem")
            if rest and kind in ("half",):
                errs.append(f"{tag} bar {bi + 1}: half rest not allowed")
            want = recount(t["start"])
            want = f"({want})" if rest else want
            if t["count"] != want:
                errs.append(f"{tag} bar {bi + 1}: count {t['count']} at start {t['start']}, recomputed {want}")
            if t["start"] % 4 == 0 and t["start"] // 4 + 1 > int(meter[0]):
                errs.append(f"{tag}: beat out of range")
            pos += SIXT[kind]
        if pos != total:
            errs.append(f"{tag} bar {bi + 1}: durations add to {pos} sixteenths, {meter} needs {total}")
        if all(t["rest"] for t in toks):
            errs.append(f"{tag} bar {bi + 1}: only rests")
        xs = [t["x"] for t in toks]
        if xs != sorted(xs):
            errs.append(f"{tag} bar {bi + 1}: tokens out of order")
        # beams recomputed: runs of notes (eighth, sixteenth) inside one beat
        runs, cur = [], []
        for i, t in enumerate(toks):
            if t["kind"] in ("eighth", "sixteenth") and not t["rest"]:
                if cur and toks[cur[-1]]["start"] // 4 != t["start"] // 4:
                    runs.append(cur)
                    cur = []
                cur.append(i)
            else:
                if cur:
                    runs.append(cur)
                cur = []
        if cur:
            runs.append(cur)
        multi = [r for r in runs if len(r) > 1]
        prim = [b for b in bm["beams"] if b[0] == 1]
        if len(prim) != len(multi):
            errs.append(f"{tag} bar {bi + 1}: {len(prim)} primary beams, expected {len(multi)}")
        hw = HEAD_W * S
        sw = 0.13 * S
        want2 = 0
        for r in multi:
            for i in r:
                if toks[i]["stems"] != 1 or toks[i]["glyphs"][0] != 0xE0A4:
                    errs.append(f"{tag} bar {bi + 1}: beamed note lacks stem or filled head")
            for b in prim:
                if b[5] == toks[r[0]]["grp"]:
                    if abs(b[1] - (toks[r[0]]["x"] + hw / 2 - sw)) > 0.06 or abs(b[1] + b[3] - (toks[r[-1]]["x"] + hw / 2)) > 0.06:
                        errs.append(f"{tag} bar {bi + 1}: beam does not run from first stem to last stem")
                    break
            else:
                errs.append(f"{tag} bar {bi + 1}: no beam for a run")
            k = 0
            while k < len(r):
                if toks[r[k]]["kind"] != "sixteenth":
                    k += 1
                    continue
                j = k
                while j + 1 < len(r) and toks[r[j + 1]]["kind"] == "sixteenth":
                    j += 1
                want2 += 1
                k = j + 1
        if len([b for b in bm["beams"] if b[0] == 2]) != want2:
            errs.append(f"{tag} bar {bi + 1}: secondary beams {len([b for b in bm['beams'] if b[0] == 2])}, expected {want2}")
        beamed = {i for r in multi for i in r}
        for i, t in enumerate(toks):
            if t["kind"] in ("eighth", "sixteenth") and not t["rest"] and i not in beamed and t["glyphs"][0] not in (0xE1D7, 0xE1D9):
                errs.append(f"{tag} bar {bi + 1}: a lone eighth or sixteenth without its flag glyph")
            if t["kind"] == "quarter" and not t["rest"] and t["glyphs"][0] != 0xE1D5:
                errs.append(f"{tag} bar {bi + 1}: quarter note glyph")
    if p["mode"] in ("key", "ref"):
        want_shown = [t["count"] for bm in p["bars"] for t in bm["toks"]]
        if p["shown"] != want_shown:
            errs.append(f"{tag}: written counts {p['shown']} differ from the drawn notes {want_shown}")
    elif p["shown"]:
        errs.append(f"{tag}: counts are shown on a card face")
    # clearance: every ink box against every other group (>= MIN_GAP), and inside the drawing
    boxes = p["boxes"]
    for grp, kind, b in boxes:
        if b[0] < 0.3 or b[2] > W - 0.3 or b[1] < 0.3 or b[3] > H - 0.3:
            errs.append(f"{tag}: {kind} {grp} leaves the drawing area ({[round(v, 1) for v in b]} in {W:.0f}x{H:.1f})")
    for i in range(len(boxes)):
        for k in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[k]
            if a[0] == b[0]:
                continue
            if {a[1], b[1]} <= {"bar0", "ts"} or (a[0] == "ts" and b[0] == "ts"):
                continue
            gp = rect_gap(a[2], b[2])
            if gp < MIN_GAP:
                errs.append(f"{tag}: {a[1]} {a[0]} and {b[1]} {b[0]} only {gp:.2f} pt apart")
    return errs, p


def beats_text(n):
    return n


def sync_of(p):
    return [(bi, t) for bi, bm in enumerate(p["bars"]) for t in bm["toks"] if not t["rest"] and ((SIXT[t["kind"]] >= 4 and t["start"] % 4 == 2) or (SIXT[t["kind"]] == 2 and t["start"] % 4 == 1))]


def derive_answer(typ, p, opts=None):
    """Recompute a key answer from the drawn SVG only."""
    toks = [t for bm in p["bars"] for t in bm["toks"]]
    if typ == "count":
        return " / ".join(" ".join(t["count"] for t in bm["toks"]) for bm in p["bars"])
    if typ == "claps":
        return str(sum(1 for t in toks if not t["rest"]))
    if typ == "nrest":
        return str(sum(1 for t in toks if t["rest"]))
    if typ == "rest":
        ks = {t["kind"] for t in toks if t["rest"]}
        return f"{ks.pop()} rest" if len(ks) == 1 else "?"
    if typ == "sync":
        s = sync_of(p)
        if len(s) != 1:
            return "?"
        bi, t = s[0]
        r = {1: "e", 2: "&", 3: "a"}[t["start"] % 4]
        return f"{r} of {t['start'] // 4 + 1}" if len(p["bars"]) == 1 else f"bar {bi + 1}, {r} of {t['start'] // 4 + 1}"
    if typ == "match":
        true = " ".join(t["count"] for t in toks)
        hits = [l for l, o in zip("ABC", opts) if o == true]
        return hits[0] if len(hits) == 1 else "?"
    return "?"


def pages_of(html):
    return re.split(r'(?=<section class="page)', html)[1:]


def text_of(html):
    t = re.sub(r"<style.*?</style>", " ", html, flags=re.S)
    t = re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", unescape(t))


def measure_cards(html):
    """From the rendered resource.html: per card number -> dict(level, type, svg parse, opts); per key entry -> (type, parse, answer)."""
    cards, keys, errs = {}, {}, []
    for pg in pages_of(html):
        kind = attr(pg[:200], "data-kind")
        if kind == "cards":
            for m in re.finditer(r'<div class="cd" data-n="(\d+)" data-level="(\d)" data-type="(\w+)">(.*?)</div></div>(?=<div class="cd"|</div>)', pg, re.S):
                pass
            for part in re.split(r'(?=<div class="cd" data-n=)', pg)[1:]:
                h = re.match(r'<div class="cd" data-n="(\d+)" data-level="(\d)" data-type="(\w+)">', part)
                n = int(h.group(1))
                svg = re.search(r'<svg class="ex".*?</svg>', part, re.S).group(0)
                e, p = verify_svg(svg, f"card {n}")
                errs += e
                opts = [unescape(re.sub(r"<[^>]+>", "", o)).strip() for o in re.findall(r'<div class="opt" data-l="[ABC]"><b>[ABC]</b><span>(.*?)</span></div>', part)]
                ins = re.search(r'<div class="ins">(.*?)</div>', part).group(1)
                num = re.search(r'<span class="num">(\d+)</span>', part).group(1)
                cards[n] = dict(level=int(h.group(2)), typ=h.group(3), p=p, opts=opts, ins=unescape(ins), shown_num=int(num), page=attr(pg[:200], "data-page"))
        elif kind == "key":
            for part in re.split(r'(?=<div class="ke" data-n=)', pg)[1:]:
                h = re.match(r'<div class="ke" data-n="(\d+)" data-type="(\w+)">', part)
                n = int(h.group(1))
                svg = re.search(r'<svg class="ex".*?</svg>', part, re.S).group(0)
                e, p = verify_svg(svg, f"key {n}")
                errs += e
                ans = unescape(attr(re.search(r'<div class="ans"[^>]*>', part).group(0), "data-ans"))
                keys[n] = dict(typ=h.group(2), p=p, ans=ans, text=text_of(re.search(r'<div class="ans".*?</div>', part, re.S).group(0)))
    return cards, keys, errs


def verify_html():
    errs = []
    p = os.path.join(BUILD, "resource.html")
    if not os.path.exists(p):
        return ["build/resource.html missing: run gen.py first"], None
    html = open(p).read()
    pages = pages_of(html)
    d = {"pages": len(pages)}
    cards, keys, e = measure_cards(html)
    errs += e
    d["cards"], d["keys"] = cards, keys
    if sorted(cards) != list(range(1, NCARDS + 1)):
        errs.append(f"card numbers on the pages: {sorted(cards)}")
    if sorted(keys) != list(range(1, NCARDS + 1)):
        errs.append(f"key numbers on the pages: {sorted(keys)}")
    for n, c in cards.items():
        if c["shown_num"] != n:
            errs.append(f"card {n}: printed number {c['shown_num']}")
        spec = SPEC[n - 1]
        if c["level"] != spec[0] or c["typ"] != spec[1]:
            errs.append(f"card {n}: level/type attributes differ from the plan")
        k = keys.get(n)
        if not k:
            continue
        if k["typ"] != c["typ"]:
            errs.append(f"card {n}: key type {k['typ']} differs from card type {c['typ']}")
        # card and key draw the same rhythm
        sig = lambda pp: [[(t["kind"], t["rest"], t["start"]) for t in bm["toks"]] for bm in pp["bars"]]
        if sig(c["p"]) != sig(k["p"]) or c["p"]["meter"] != k["p"]["meter"]:
            errs.append(f"card {n}: the key draws a different rhythm from the card")
        # recompute the answer from the DRAWN card and compare with the key
        want = derive_answer(c["typ"], c["p"], c["opts"])
        if want == "?" or want != k["ans"]:
            errs.append(f"card {n} ({c['typ']}): key says '{k['ans']}', recomputed from the drawn notes: '{want}'")
        if c["typ"] == "match":
            true = " ".join(t["count"] for bm in c["p"]["bars"] for t in bm["toks"])
            if len(c["opts"]) != 3 or len(set(c["opts"])) != 3 or c["opts"].count(true) != 1:
                errs.append(f"card {n}: options {c['opts']} are not three different lines with exactly one right")
            if f"{k['ans']}: {true}" not in k["text"]:
                errs.append(f"card {n}: key text '{k['text']}' does not show the right line")
        if c["typ"] == "rest":
            kinds = {t["kind"] for bm in c["p"]["bars"] for t in bm["toks"] if t["rest"]}
            if kinds != {SPEC[n - 1][2]}:
                errs.append(f"card {n}: rest kinds {kinds}, plan says {SPEC[n - 1][2]}")
        if c["typ"] == "sync":
            if len(sync_of(c["p"])) != 1:
                errs.append(f"card {n}: {len(sync_of(c['p']))} syncopated notes, needs exactly 1")
        nbr, low = len(c["p"]["bars"]), c["ins"].lower()
        if re.search(r"both bars|two bars|between the bars|\bbar 2\b", low) and nbr != 2:
            errs.append(f"card {n}: instruction talks about two bars but the card draws {nbr}")
        if re.search(r"\bthis bar\b|\bone bar\b", low) and nbr != 1:
            errs.append(f"card {n}: instruction says 'this bar' but the card draws {nbr}")
        if nbr == 2 and c["typ"] == "nrest" and "both bars" not in low:
            errs.append(f"card {n}: two-bar card does not say 'both bars'")
        if nbr == 1 and c["typ"] == "nrest" and "this bar" not in low:
            errs.append(f"card {n}: one-bar card does not say 'this bar'")
        if len(c["p"]["bars"]) == 2 and c["typ"] == "count" and "/ between the bars" not in c["ins"]:
            errs.append(f"card {n}: two-bar count card lacks the / instruction")
    # level claims, measured from the drawn cards
    def feat(n):
        toks = [t for bm in cards[n]["p"]["bars"] for t in bm["toks"]]
        return dict(s16=any(t["kind"] == "sixteenth" and not t["rest"] for t in toks), sync=len(sync_of(cards[n]["p"])), rests={t["kind"] for t in toks if t["rest"]}, any_rest=any(t["rest"] for t in toks))
    f_all = {n: feat(n) for n in cards}
    d["s16"] = sum(1 for f in f_all.values() if f["s16"])
    d["sync"] = sum(1 for f in f_all.values() if f["sync"])
    d["rests"] = sum(1 for f in f_all.values() if f["any_rest"])
    d["restkinds"] = {k: sum(1 for f in f_all.values() if k in f["rests"]) for k in ("quarter", "eighth", "sixteenth")}
    d["levels"] = {lv: sorted(n for n, c in cards.items() if c["level"] == lv) for lv in (1, 2, 3)}
    d["types"] = {t: sum(1 for c in cards.values() if c["typ"] == t) for t in TYPE_NAME}
    d["bars"] = sum(len(c["p"]["bars"]) for c in cards.values())
    d["meters"] = {m: sum(1 for c in cards.values() if c["p"]["meter"] == m) for m in METERS}
    for lv, ns in d["levels"].items():
        if ns != list(range(ns[0], ns[-1] + 1)):
            errs.append(f"level {lv} cards are not consecutive: {ns}")
    if [len(d["levels"][lv]) for lv in (1, 2, 3)] != [16, 16, 8] or (d["levels"][1][0], d["levels"][2][0], d["levels"][3][0]) != (1, 17, 33):
        errs.append(f"levels are {d['levels']}")
    for n in d["levels"][1]:
        if not f_all[n]["s16"] or f_all[n]["sync"] or "sixteenth" in f_all[n]["rests"]:
            errs.append(f"level 1 card {n} breaks the level 1 rules")
    for n in d["levels"][2]:
        if cards[n]["typ"] != "rest" and not (f_all[n]["sync"] or "sixteenth" in f_all[n]["rests"]):
            errs.append(f"level 2 card {n} has neither syncopation nor a sixteenth rest")
    for n in d["levels"][3]:
        f = f_all[n]
        if not (f["s16"] and f["sync"] and f["any_rest"]) or len(cards[n]["p"]["bars"]) * {"2/4": 8, "4/4": 16}.get(cards[n]["p"]["meter"], 99) != 16:
            errs.append(f"level 3 card {n} is not a mixed-challenge card")
    if d["restkinds"]["quarter"] < 1 or d["restkinds"]["eighth"] < 1 or d["restkinds"]["sixteenth"] < 1:
        errs.append(f"rest kinds drawn: {d['restkinds']}")
    allglyphs = set(c for ch in re.findall(r"&#x([0-9A-F]+);", html) for c in [int(ch, 16)])
    for banned, nm in ((0xE4E3, "whole rest"), (0xE4E4, "half rest"), (0xE1D2, "whole note"), (0xE1E7, "augmentation dot")):
        if banned in allglyphs:
            errs.append(f"the pages draw a {nm}, which the listing does not claim")
    # pages: kinds in order
    kinds = [attr(pg[:200], "data-kind") for pg in pages]
    want = ["cover", "teach", "ref", "scoot"] + ["cards"] * N_CARDPAGES + ["rec"] * N_REC + ["key"] * N_KEY + ["terms"]
    if kinds != want:
        errs.append(f"page kinds {kinds}")
    # reference page examples
    ref = pages[P_REF - 1]
    for i, b in enumerate(svg_blocks(ref)):
        e, pp = verify_svg(b, f"reference example {i + 1}")
        errs += e
    # scoot: rounds match card numbering
    sc = text_of(pages[P_SCOOT - 1])
    for r in range(ROUNDS):
        a, b = r * PER_ROUND + 1, (r + 1) * PER_ROUND
        p1_, p2_ = P_CARD0 + 2 * r, P_CARD0 + 2 * r + 1
        if f"Round {r + 1} Cards {a}{EN}{b} Level {cards[a]['level']} Pages {p1_}{EN}{p2_}" not in sc:
            errs.append(f"scoot page: row for round {r + 1} does not match cards {a}{EN}{b} on pages {p1_}{EN}{p2_}")
        got = []
        for pn_ in (p1_, p2_):
            got += [int(x) for x in re.findall(r'<span class="num">(\d+)</span>', pages[pn_ - 1])]
        if got != list(range(a, b + 1)):
            errs.append(f"card pages {p1_}{EN}{p2_} hold cards {got}, scoot says {a}{EN}{b}")
        if cards[a]["level"] != cards[b]["level"]:
            errs.append(f"scoot round {r + 1} mixes levels")
    if len(re.findall(r'<span class="dk">', pages[P_SCOOT - 1])) != PER_ROUND:
        errs.append("scoot desk diagram does not show 8 desks")
    # record sheets: rows match numbering, types
    rows = []
    for pg in pages[P_REC0 - 1:P_REC0 - 1 + N_REC]:
        rows += [(int(n), t) for n, t in re.findall(r'<div class="rr" data-n="(\d+)" data-type="(\w+)">', pg)]
        if len(re.findall(r'<div class="rr"', pg)) != REC_PER:
            errs.append("record sheet page does not have 20 rows")
        for n, name in re.findall(r'<span class="n">(\d+)</span><span class="tp">([^<]+)<i>', pg):
            if TYPE_NAME[cards[int(n)]["typ"]] != unescape(name):
                errs.append(f"record sheet row {n}: type label {name} differs from card type")
    if rows != [(n, cards[n]["typ"]) for n in range(1, NCARDS + 1)]:
        errs.append("record sheet rows do not match the card numbers and types")
    d["record_rows"] = len(rows)
    # key pages hold the right ranges
    for i, (a, b) in enumerate(KEY_SPLIT):
        got = [int(x) for x in re.findall(r'<div class="ke" data-n="(\d+)"', pages[P_KEY0 + i - 1])]
        if got != list(range(a, b + 1)):
            errs.append(f"key page {P_KEY0 + i} holds {got}, expected {a}{EN}{b}")
    # cutting guides on every card page
    for r in range(N_CARDPAGES):
        if "dashed" not in CSS or "Cut along the dashed lines" not in pages[P_CARD0 + r - 1]:
            errs.append(f"card page {P_CARD0 + r}: no cutting guide text")
    d["pages_list"] = pages
    return errs, d


GRAMMAR = [
    (r"(?<![\d½¼/.])1 (beats|counts|measures|bars|cards|rounds)\b", "plural after 1"),
    (r"(?<![/\d])(?<!Level )\b(?:[2-9]|[1-9]\d+) (beat|count|measure|note|rest|bar|card|round|level)(?![a-z])", "singular after a number above 1"),
    (r"\b([A-Za-z]{2,}) \1\b", "repeated word"),
]


def grammar_errors(text, where):
    errs = []
    for pat, why in GRAMMAR:
        for m in re.finditer(pat, text):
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
      const MINPX = 8 * 96 / 250 + 0.5;   // 8 px at 250 dpi plus a little
      if (mode === 'square') {
        const els = [...document.querySelectorAll('.chk')];
        for (const e of els) {
          const r = R(e); const edge = e.dataset.edge;
          if (!edge && (r.left < 24 || r.right > 976 || r.top < 12 || r.bottom > 976)) errs.push('too close to the image edge: ' + name(e) + ' ' + [r.left, r.top, r.right, r.bottom].map(v => Math.round(v)).join(','));
          if (e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).display !== 'inline') errs.push('text wider than its box: ' + name(e));
          if (e.scrollHeight > e.clientHeight + 1 && /(shot|card|cc|sqcard|panel)/.test(e.className)) errs.push('content taller than its box: ' + name(e));
        }
        for (let i = 0; i < els.length; i++) for (let k = i + 1; k < els.length; k++) {
          const a = els[i], b = els[k]; if (a.contains(b) || b.contains(a)) continue;
          const g = gap(R(a), R(b)); if (g < 10) errs.push('elements closer than 10px (' + Math.round(g) + '): ' + name(a) + ' | ' + name(b));
        }
        // text blocks that sit on the cover panel need 14px inside the panel; the cover mock-up and cards must not collide with the title text
        for (const e of document.querySelectorAll('.t1,.t2,.t3,.lvl,.rib1,.rib2,.mock')) {
          for (const f of document.querySelectorAll('.t1,.t2,.t3,.lvl,.rib1,.rib2,.mock,.cards,.series')) {
            if (e === f) continue; const g = gap(R(e), R(f)); if (g < 8 && !(e.matches('.t1,.t2,.t3') && f.matches('.t1,.t2,.t3'))) errs.push('cover elements closer than 8px (' + Math.round(g) + '): ' + name(e) + ' | ' + name(f));
          }
          const pn = document.querySelector('.panel'); if (pn) { const pr = R(pn), r = R(e); if (r.left < pr.left + 14 || r.right > pr.right - 14 || r.top < pr.top + 14 || r.bottom > pr.bottom - 14) errs.push('inside the panel with less than 14px: ' + name(e)); }
        }
        // tight text lines: cover title lines may not overlap each other's glyph boxes by more than line-height slack
        for (const box of document.querySelectorAll('.cc, .sqcard, .shot')) {
          const br = R(box);
          for (const k of box.querySelectorAll('*')) { if (k.closest('svg') && k.tagName !== 'svg') continue; const r = R(k); if (r.width === 0 && r.height === 0) continue; if (r.right > br.right + 0.5 || r.bottom > br.bottom + 0.5 || r.left < br.left - 0.5 || r.top < br.top - 0.5) errs.push('content leaves its box: ' + name(k) + ' in ' + name(box)); }
          const sv = box.querySelector('svg'); if (sv) { const sr = R(sv); for (const k of box.querySelectorAll('.cn,.ct,.cl,.ci,.co')) { const g2 = gap(sr, R(k)); if (g2 < 8) errs.push('label closer than 8px to the notation (' + Math.round(g2) + '): ' + name(k)); } }
        }
        for (const s of document.querySelectorAll('svg')) { const r = R(s); const par = s.parentElement ? R(s.parentElement) : r; if (r.right > par.right + 0.5 || r.left < par.left - 0.5) errs.push('svg wider than its parent'); }
      } else {
        const pages = [...document.querySelectorAll('.page')];
        for (const pg of pages) {
          const pn = 1 + pages.indexOf(pg); const pr = R(pg);
          if (pg.dataset.kind === 'cover') continue;
          if (pg.scrollHeight > pg.clientHeight + 1) errs.push('page content overflows (page ' + pn + ' ' + pg.dataset.kind + '): ' + (pg.scrollHeight - pg.clientHeight) + 'px');
          const kids = [...pg.children].filter(c => !c.classList.contains('wm'));
          for (let i = 1; i < kids.length; i++) if (R(kids[i]).top < R(kids[i - 1]).bottom - 0.5) errs.push('overlap between blocks on page ' + pn + ': ' + name(kids[i - 1]) + ' | ' + name(kids[i]));
          const f = pg.querySelector('.foot'); if (f && R(f).bottom > pr.bottom - 0.3 * 96 + 2) errs.push('footer too low on page ' + pn);
          for (const e of pg.querySelectorAll('td, th, li, p, .refcell, .ins, .ty, .tag, .ke .kt, .rr .tp')) { if (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 2) errs.push('text clipped in ' + name(e) + ' on page ' + pn); }
          for (const c of pg.querySelectorAll('.cd')) {
            const cr = R(c), sv = c.querySelector('svg'), sr = R(sv);
            if (c.scrollHeight > c.clientHeight + 1 || c.scrollWidth > c.clientWidth + 1) errs.push('card ' + c.dataset.n + ' content overflows its card');
            if (sr.left < cr.left + 8 || sr.right > cr.right - 8) errs.push('card ' + c.dataset.n + ' notation too close to the card edge');
            for (const k of c.querySelectorAll('.num,.ty,.lvb,.ins,.opts')) {
              const kr = R(k); if (kr.left < cr.left + 3 || kr.right > cr.right - 3 || kr.top < cr.top + 3 || kr.bottom > cr.bottom - 3) errs.push('card ' + c.dataset.n + ': ' + name(k) + ' within 3px of the cut line');
              if (!k.matches('.ins,.opts')) { const g1 = gap(kr, sr); if (g1 < MINPX) errs.push('card ' + c.dataset.n + ': ' + name(k) + ' only ' + g1.toFixed(1) + 'px from the notation box'); }
            }
            const hs = [...c.querySelectorAll('.num,.ty,.lvb')]; for (let i = 0; i < hs.length; i++) for (let k = i + 1; k < hs.length; k++) { const g3 = gap(R(hs[i]), R(hs[k])); if (g3 < MINPX) errs.push('card ' + c.dataset.n + ': header items only ' + g3.toFixed(1) + 'px apart'); }
            const ins = c.querySelector('.ins'), opts = c.querySelector('.opts'); if (opts && gap(R(sv), R(opts)) < MINPX) errs.push('card ' + c.dataset.n + ': options too close to the staff');
            if (R(ins).bottom > sr.top + 0.5) errs.push('card ' + c.dataset.n + ': instruction overlaps the staff box');
          }
          const grid = pg.querySelector('.grid'); if (grid) { const cs = [...grid.querySelectorAll('.cd')]; if (cs.length !== 4) errs.push('card page ' + pn + ' has ' + cs.length + ' cards'); const w0 = R(cs[0]).width, h0 = R(cs[0]).height; for (const c of cs) if (Math.abs(R(c).width - w0) > 1 || Math.abs(R(c).height - h0) > 1) errs.push('cards differ in size on page ' + pn); }
          for (const s of pg.querySelectorAll('.ke svg, .exb svg')) { const r = R(s); if (r.left < pr.left + 0.45 * 96 || r.right > pr.right - 0.45 * 96) errs.push('notation outside the page margins on page ' + pn); }
          for (const k of pg.querySelectorAll('.ke')) { const sv = k.querySelector('svg'), kt = k.querySelector('.kt'), an = k.querySelector('.ans'); if (gap(R(sv), R(kt)) < MINPX || gap(R(sv), R(an)) < 2) errs.push('key entry ' + k.dataset.n + ': label too close to the notation'); if (k.scrollWidth > k.clientWidth + 1) errs.push('key entry ' + k.dataset.n + ' too wide'); }
          if (pg.dataset.kind === 'key') { const ks = pg.querySelector('.keys'); if (ks && ks.scrollHeight > ks.clientHeight + 1) errs.push('key grid overflows on page ' + pn); }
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
        errs += [f"{os.path.basename(html)}: {e}" for e in es[:10]]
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
        tu = t.upper().replace("\n", " ")
        n = i + 1
        if P_CARD0 <= n < P_REC0:
            a, b = (n - P_CARD0) * PER_PAGE + 1, (n - P_CARD0 + 1) * PER_PAGE
            if f"CARDS {a}{EN}{b}" not in tu or "CUT ALONG THE DASHED LINES" not in tu:
                errs.append(f"PDF page {n}: heading 'CARDS {a}{EN}{b}' or cutting guide missing")
            m_ = re.search(r"ANSWER KEY ON PAGES? (\d+)(?:\s*[\u2013-]\s*(\d+))?", tu)
            want_ = set(key_pages_for(a, b))
            if not m_:
                errs.append(f"PDF page {n}: 'answer key on page(s) N' header missing")
            else:
                lo_, hi_ = int(m_.group(1)), int(m_.group(2) or m_.group(1))
                got_ = set(range(lo_, hi_ + 1))
                if got_ != want_:
                    errs.append(f"PDF page {n}: header says key pages {sorted(got_)} but cards {a}{EN}{b} are on key pages {sorted(want_)}")
                for kp_ in want_:
                    kt_ = (rd.pages[kp_ - 1].extract_text() or "")
                    if "ANSWER KEY" not in kt_.upper():
                        errs.append(f"PDF page {n}: referenced key page {kp_} is not an answer key page")
        if P_KEY0 <= n < P_TERMS and "ANSWER KEY" not in tu:
            errs.append(f"PDF page {n}: ANSWER KEY heading missing")
        if n == P_COVER:
            for need in (f"{NCARDS} CARDS", f"{TOTAL_PAGES} PAGES", "GRADES 3", "LEVEL 2", "3 LEVELS"):
                if need not in tu:
                    errs.append(f"PDF cover page: '{need}' missing")
        if n == P_TERMS and "THANK YOU AND PLEASE RATE" not in tu:
            errs.append("last page: thank-you and please-rate heading missing")
    prev = PdfReader(PREVIEW_PDF)
    # the card pages in the preview and in preview image 1 must be the levels the listing and labels say
    shot_levels = [CARDS[i * PER_PAGE]["level"] for k, i in SHOT_PAGES if k == "card"]
    if shot_levels != [1, 2, 3]:
        errs.append(f"preview image 1 shows card pages of levels {shot_levels}, labelled 1, 2, 3")
    pv = [CARDS[i * PER_PAGE]["level"] for k, i in PREVIEW_PICKS if k == "card"]
    if pv != [1, 2]:
        errs.append(f"preview PDF card pages are levels {pv}, UPLOAD.md says a Level 1 and a Level 2 card page")
    ptxt = [(prev.pages[i].extract_text() or "").upper().replace("\n", " ") for i in range(4)]
    for pi_, (k_, i_) in zip(range(4), PREVIEW_PICKS):
        if k_ == "card" and f"CARDS {i_ * PER_PAGE + 1}{EN}{(i_ + 1) * PER_PAGE}" not in ptxt[pi_]:
            errs.append(f"preview PDF page {pi_ + 1}: heading for cards {i_ * PER_PAGE + 1}{EN}{(i_ + 1) * PER_PAGE} missing")
    sh = open(os.path.join(BUILD, "shots.html")).read()
    for k_, i_ in SHOT_PAGES:
        if k_ == "card" and f'data-kind="cards" data-page="{i_ + 1}"' not in sh:
            errs.append(f"shots.html lacks card page {i_ + 1}")
    txt = " ".join(prev.pages[i].extract_text() for i in range(4))
    if txt.count("PREVIEW") < 4:
        errs.append("preview PDF: watermark missing on some pages")
    for i in range(4):
        if "COUNTS ARE WRITTEN UNDER EACH NOTE" in (prev.pages[i].extract_text() or "").upper().replace("\n", " "):
            errs.append(f"preview PDF page {i + 1}: is an answer key page")
    for pth in (os.path.join(BUILD, n) for n in ("preview.html", "shots.html", "p1.html", "p2.html", "p3.html", "cover.html")):
        if os.path.exists(pth):
            h_ = open(pth).read()
            if 'data-kind="key"' in h_ or 'class="ke"' in h_ or 'data-mode="key"' in h_:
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
            bad = next((y for y in range(0, band_top - 2) if any(c < 245 for c in px[x, y]) and not (p == COVER_PNG and x >= 60)), None)
            if bad is not None and p != COVER_PNG:
                errs.append(f"{os.path.basename(p)}: non-white pixel in the edge margin at ({x},{bad})")
                break
        for y in range(0, 20):
            if any(any(c < 245 for c in px[x, y]) for x in range(0, 2000, 4)):
                errs.append(f"{os.path.basename(p)}: non-white pixel in the top margin")
                break
    im = Image.open(COVER_PNG).convert("RGB")
    px = im.load()
    for x in list(range(0, 60)) + list(range(1940, 2000)):
        bad = next((y for y in range(0, 1830) if any(c < 245 for c in px[x, y])), None)
        if bad is not None:
            errs.append(f"cover.png: non-white pixel in the side margin at ({x},{bad})")
            break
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
        for w in ("Rhythm Reading Task Cards", "Level 2", "Gr 3-6"):
            if w not in title:
                errs.append(f"UPLOAD.md: title lacks '{w}'")
        if title != LISTING_TITLE:
            errs.append("UPLOAD.md title differs from LISTING_TITLE")
    lv = d["levels"]
    ty = d["types"]
    want_in = [f"{d['pages']} pages, PDF", f"`{os.path.basename(PDF)}`, {d['pages']} pages", f"({d['pages']}-page classroom single)",
               f"These {len(d['cards'])} printable rhythm task cards", f"{len(d['cards'])} task cards, 4 to a page", f"({N_CARDPAGES} pages)",
               f"Student record sheet with {d['record_rows']} numbered rows, in {N_REC} pages", f"Answer key for all {len(d['keys'])} cards", f"({N_KEY} pages)",
               f"Scoot directions with a table of {ROUNDS} rounds",
               f"Level 1 (cards {lv[1][0]}{EN}{lv[1][-1]}, {len(lv[1])} cards)", f"Level 2 (cards {lv[2][0]}{EN}{lv[2][-1]}, {len(lv[2])} cards)", f"Level 3 (cards {lv[3][0]}{EN}{lv[3][-1]}, {len(lv[3])} cards)",
               f"Write the counts ({ty['count']} cards)", f"Clap and count ({ty['claps']} cards)", f"Match the counts ({ty['match']} cards)", f"Name the rest ({ty['rest']} cards)",
               f"Find the syncopation ({ty['sync']} cards)", f"Count the rests ({ty['nrest']} cards)",
               f"Sixteenth notes appear on {d['s16']} of the {len(d['cards'])} cards, syncopation on {d['sync']} cards and rests on {d['rests']} cards",
               f"quarter rests ({d['restkinds']['quarter']} cards), eighth rests ({d['restkinds']['eighth']} cards) and sixteenth rests ({d['restkinds']['sixteenth']} cards)",
               f"**${PRICE}**", "leave a rating", "Follow the Hudson Beat store"]
    for s_ in want_in:
        if s_ not in up:
            errs.append(f"UPLOAD.md: expected text missing: '{s_}'")
    if sum(ty.values()) != NCARDS or len([1 for v in ty.values() if v]) != 6:
        errs.append(f"task type counts {ty}")
    for word, val in (("pages, PDF", d["pages"]), ("task cards", len(d["cards"]))):
        for n in re.findall(rf"(\d+) {word}", up):
            if int(n) not in (val, 8, 16, 40):
                errs.append(f"UPLOAD.md: says {n} {word}, measured {val}")
    low = up.lower()
    for bad in ("checked by hand", "handmade", "classroom-tested", "bestseller", "best-selling", "ai tools", "created with the help", "whole rest", "half rest", "dotted", "tied", "ties", "compound"):
        if re.search(rf"\b{bad}\b", low):
            errs.append(f"UPLOAD.md: says '{bad}', which the pages do not draw or claim")
    errs += grammar_errors(text_of(up), "UPLOAD.md")
    # teacher notes and cover claims
    tn = text_of(d["pages_list"][P_TEACH - 1])
    for s in (f"{NCARDS} task cards", "Rests drawn: quarter, eighth and sixteenth rests", "Each Find the syncopation card has exactly one"):
        if s not in tn:
            errs.append(f"teacher notes: '{s}' missing")
    for n_, need in (("cover.html", [f"{NCARDS} CARDS", f"{TOTAL_PAGES} PAGES", "GRADES 3\u20136", "3 LEVELS", "LEVEL 2", "SCOOT + KEYS"]),
                     ("p1.html", [f"{NCARDS} cards", "16 + 16 + 8 by level", "Level 1", "Level 3"]),
                     ("p2.html", [f"{ROUNDS} scoot rounds", f"{N_REC} record sheets"]),
                     ("p3.html", ["Six of the 40 cards", "2 from each level", "6 kinds of task"])):
        t = text_of(open(os.path.join(BUILD, n_)).read())
        for s in need:
            if s.lower() not in t.lower():
                errs.append(f"{n_}: claim '{s}' missing")
    p3 = open(os.path.join(BUILD, "p3.html")).read()
    nums = [int(x) for x in re.findall(r'<span class="cn">(\d+)</span>', p3)]
    if len(nums) != 6 or [d["cards"][n]["level"] for n in nums] != [1, 1, 2, 2, 3, 3] or len({d["cards"][n]["typ"] for n in nums}) != 6:
        errs.append(f"preview 3 shows cards {nums}: not 2 from each level, or not all 6 kinds of task")
    cv = open(os.path.join(BUILD, "cover.html")).read()
    cnums = [int(x) for x in re.findall(r'<span class="cn">(\d+)</span>', cv)]
    if [d["cards"][n]["level"] for n in cnums] != [1, 2, 2, 3] or [d["cards"][n]["typ"] for n in cnums] != [t for _, t in COVER_PICKS]:
        errs.append(f"cover shows cards {cnums}, expected the picks {COVER_PICKS}")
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
    if tj["price"] != PRICE or PRICE != "4.50":
        errs.append("price should be 4.50")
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
    nt = sum(len(bm["toks"]) for c in d["cards"].values() for bm in c["p"]["bars"])
    print(f"CHECK OK: {d['pages']} pages; {len(d['cards'])} cards ({d['levels'][1][-1]}/{len(d['levels'][2])}/{len(d['levels'][3])} by level; {d['bars']} bars, {nt} notes and rests) and {len(d['keys'])} key entries "
          f"re-added from the rendered SVG to their time signatures; counts, claps, rest names, syncopation positions and A/B/C answers recomputed from the drawn notes and matched to the key; "
          f"sixteenths on {d['s16']} cards, syncopation on {d['sync']}, rests on {d['rests']} (quarter {d['restkinds']['quarter']}, eighth {d['restkinds']['eighth']}, sixteenth {d['restkinds']['sixteenth']}); "
          f"{ROUNDS} scoot rounds and {d['record_rows']} record rows match the card numbers; clearances >= {MIN_GAP} pt; claims in UPLOAD.md, cover and previews match; "
          f"PDF {TOTAL_PAGES} Letter pages with the mock-up on page 1, preview 4 (no answer key), fonts embedded; images 2000x2000; tpt.json ok.")


CARDS = make_cards()


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
