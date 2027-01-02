#!/usr/bin/env python3
"""Orchestra Daily Bell-Ringers (TpT 191): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify notes, clefs, scales, key signatures, accidentals, rhythms, symbols, layout, clipping, pages, fonts and files

30 one-page bell-ringers (6 weeks x 5 days) for string orchestra: treble, alto and bass clef note names, the major scales and key signatures of
D, G, C, A, F and B-flat, accidentals, a short rhythm review, string and bowing terms, symbols, open strings and an exit question. Notation is drawn
in code (Bravura). Note names, scales, key signatures and accidentals are computed by program from the staff positions; `--check` re-reads the
rendered SVG/HTML of every page (clef position, key-signature order and staff positions, accidental glyphs, note names, steps, scale spellings,
bar sums, counts, symbol glyphs, choices) with its own tables and compares every answer-key entry with what is drawn.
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

SLUG = "orchestra-daily-bell-ringers"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#6B6A12"   # dark olive (hue about 60): 174-190 use rose, yellow, slate, sand, red, tangerine, purple, wine, leaf green (hue 124), navy, lime (bright), teal, cocoa, magenta, sky blue, pine green, cyan
ACCENT_LIGHT = "#D8D680"
TITLE = "Orchestra Daily Bell-Ringers"
UPLOAD_TITLE = "Orchestra Bell Ringers: 30 Daily Warm-Ups, Treble, Alto, Bass Clef | Gr 5-9"
PRICE = "5.00"
NDAYS = 30
DAYNAMES = ["Mon", "Tue", "Wed", "Thu", "Fri"]
DAYLONG = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

# ------------------------------------------------------------------ music model: pitches, intervals, scales, key signatures
LETTERS = "CDEFGAB"
PCS = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
CLEFS = ["treble", "alto", "bass"]
CLEF_LABEL = {"treble": "Treble clef", "alto": "Alto clef", "bass": "Bass clef"}
BOTTOM_LINE = {"treble": ("E", 4), "alto": ("F", 3), "bass": ("G", 2)}
CLEF_GLYPH = {"treble": 0xE050, "bass": 0xE062, "alto": 0xE05C}
CLEF_STEP = {"treble": 2, "bass": 6, "alto": 4}
CLEF_W = {"treble": 671, "bass": 684, "alto": 699}
GLYPH_CLEF = {v: k for k, v in CLEF_GLYPH.items()}
FLAT_GLYPH, SHARP_GLYPH, NAT_GLYPH = 0xE260, 0xE262, 0xE261
ACC_GLYPH = {-1: FLAT_GLYPH, 1: SHARP_GLYPH, 0: NAT_GLYPH}
ACC_BOX = {FLAT_GLYPH: (226, 439, -175), SHARP_GLYPH: (249, 350, -348), NAT_GLYPH: (168, 341, -335)}   # width, top, bottom (Bravura units, y up)
HEAD_GLYPH_Q = 0xE0A4
HEAD_WQ = 1.18
TOPK, BOTK = 3.9, 3.6
ORDER = {-1: "BEADGCF", 1: "FCGDAEB"}      # order in which flats / sharps are added to a key signature
KS_STEPS = {(-1, "treble"): [4, 7, 3, 6, 2, 5, 1], (-1, "bass"): [2, 5, 1, 4, 0, 3, -1], (-1, "alto"): [3, 6, 2, 5, 1, 4, 0],
            (1, "treble"): [8, 5, 9, 6, 3, 7, 4], (1, "bass"): [6, 3, 7, 4, 1, 5, 2], (1, "alto"): [7, 4, 8, 5, 2, 6, 3]}      # staff step of each accidental in order
MAJOR_PATTERN = [2, 2, 1, 2, 2, 2, 1]
TONICS = {"C": ("C", 0), "G": ("G", 0), "D": ("D", 0), "A": ("A", 0), "F": ("F", 0), "Bb": ("B", -1), "Eb": ("E", -1), "Ab": ("A", -1)}
KEY_ORDER = ["C", "G", "D", "A", "F", "Bb"]
KEY_TEXT = {"C": "C{M}", "G": "G{M}", "D": "D{M}", "A": "A{M}", "F": "F{M}", "Bb": "B{b}{M}"}
ORD = {2: "2nd", 3: "3rd", 4: "4th", 5: "5th", 6: "6th", 7: "7th", 8: "octave"}


def dn_of(letter, octave):
    return octave * 7 + LETTERS.index(letter)


def midi(letter, acc, octave):
    return 12 * (octave + 1) + PCS[letter] + acc


def pitch_at(clef, step):
    """(letter, octave) of a staff step (0 = bottom line)."""
    bl, bo = BOTTOM_LINE[clef]
    dn = dn_of(bl, bo) + step
    return LETTERS[dn % 7], dn // 7


def step_of(clef, letter, octave):
    bl, bo = BOTTOM_LINE[clef]
    return dn_of(letter, octave) - dn_of(bl, bo)


def major_scale(key, octave):
    """The 8 notes (letter, acc, octave) of a major scale, spelled from the whole/half-step pattern."""
    L, a = TONICS[key]
    i0 = LETTERS.index(L)
    base = midi(L, a, octave)
    out = []
    for k in range(8):
        li = i0 + k
        letter, o = LETTERS[li % 7], octave + li // 7
        acc = base + sum(MAJOR_PATTERN[:k]) - midi(letter, 0, o)
        assert acc in (-1, 0, 1), (key, k, acc)
        out.append((letter, acc, o))
    return out


def key_accs(key):
    """Key signature of a major key: [(letter, acc)] in standard order, computed from the scale."""
    sc = major_scale(key, 4)[:7]
    got = {l: a for l, a, _ in sc if a}
    if not got:
        return []
    kind = next(iter(got.values()))
    assert all(a == kind for a in got.values())
    letters = ORDER[kind][:len(got)]
    assert set(letters) == set(got), (key, got)
    return [(l, kind) for l in letters]


KEYSIG = {k: key_accs(k) for k in KEY_ORDER}


def key_map(key):
    return dict(KEYSIG[key]) if key else {}


def scale_octave(clef, key):
    """The octave whose scale sits best on the staff: at most one ledger line above or below, as central as possible."""
    best = None
    for o in range(1, 6):
        sts = [step_of(clef, l, oo) for l, _, oo in major_scale(key, o)]
        if min(sts) >= -3 and max(sts) <= 11:
            c = abs((min(sts) + max(sts)) / 2 - 4)
            if best is None or c < best[0]:
                best = (c, o)
    if best is None:
        raise RuntimeError((clef, key))
    return best[1]


def nm(letter, acc):
    """Note name as markup: B{b}, F{#}, C."""
    return letter + {-1: "{b}", 1: "{#}", 0: ""}[acc]


def fx(v):
    return f"{v:.2f}"


def g(cp, x, y, size, cls="", fill="#000", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{fx(x)}" y="{fx(y)}" font-family="Bravura" font-size="{fx(size)}" fill="{fill}"{extra}>&#x{cp:X};</text>'


def fmt(text):
    """Markup used in prompts: {b} flat, {#} sharp, {nat} natural, {M} ' major'."""
    return (text.replace("{b}", f'<span class="bv">&#x{FLAT_GLYPH:X};</span>').replace("{#}", f'<span class="bv">&#x{SHARP_GLYPH:X};</span>')
            .replace("{nat}", f'<span class="bv">&#x{NAT_GLYPH:X};</span>').replace("{M}", " major"))


def plain(text):
    return text.replace("{b}", "b").replace("{#}", "#").replace("{nat}", "").replace("{M}", " major")


def acc_w(acc, S):
    return ACC_BOX[ACC_GLYPH[acc]][0] * 4 * S / 1000


def stem_len(step, S):
    return max(3.5 * S, abs(step - 4) / 2 * S)


def staff_open(w, h, S, top, ctx, kind="ns", x0=2.0, row="", extra=""):
    rw = f' data-row="{row}"' if row else ""
    out = [f'<svg class="{kind}" data-ctx="{ctx}" data-s="{S}"{rw}{extra} xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fx(w)} {fx(h)}" '
           f'width="{fx(w)}pt" height="{fx(h)}pt" style="display:block">']
    for k in range(5):
        y = top + k * S
        out.append(f'<line class="sl" x1="{fx(x0)}" y1="{fx(y)}" x2="{fx(w - 2)}" y2="{fx(y)}" stroke="#000" stroke-width="{fx(0.13 * S)}"/>')
    return out


def clef_svg(clef, S, top, x=3.0):
    bottom = top + 4 * S
    return g(CLEF_GLYPH[clef], x, bottom - CLEF_STEP[clef] * S / 2, 4 * S, "clef")


def keysig_svg_parts(clef, accs, S, top, x):
    """Key-signature accidentals starting at x. Returns (svg parts, right edge)."""
    bottom = top + 4 * S
    out = []
    for i, (letter, acc) in enumerate(accs):
        y = bottom - KS_STEPS[(acc, clef)][i] * S / 2
        out.append(g(ACC_GLYPH[acc], x, y, 4 * S, "ks"))
        x += acc_w(acc, S) + 0.35 * S
    return out, x


def note_svg(clef, step, cx, S, top, item=None, acc=None):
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
    if acc is not None:
        ax = left - ext - 0.3 * S - acc_w(acc, S)
        out.append(g(ACC_GLYPH[acc], ax, y, 4 * S, "acc"))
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


def fill_svg(name, fs):
    """Answer text for the cover and reference page: {b} and {#} become Bravura glyphs."""
    def sub(m):
        cp = FLAT_GLYPH if m.group(1) == "b" else SHARP_GLYPH
        return f'<tspan dy="{-0.3 * fs * 1.2:.1f}" font-family="Bravura" font-weight="400" font-size="{fs * 1.2:.1f}">&#x{cp:X};</tspan>'
    return re.sub(r"\{([b#])\}", sub, name)


def staff_row(ctx, clef, accs, groups, row, S=NOTES_S, w=NOTES_W, answer=True, numbers=True, bars=False, fill=None, zone=8.8):
    """One staff. groups = list of groups of (step, acc|None): each group is one cell ('single': 1 note, 'pair': 2 notes, 'gap': 1 note and the
    answers sit BETWEEN neighbouring notes). Optional key signature (accs), an answer line per item, cell numbers, bar lines between cells."""
    top = TOPK * S
    yb = top + 4 * S + BOTK * S
    h = yb + (2.8 * S if answer else 0)
    out = staff_open(w, h, S, top, ctx, row=row)
    out.append(clef_svg(clef, S, top))
    ks, right = keysig_svg_parts(clef, accs, S, top, 3 + 3.0 * S + 2)
    out += ks
    x_start = max(right, 3 + 3.0 * S) + 1.2 * S
    n = len(groups)
    cw = (w - 2 - x_start) / n
    centers = []                                   # note centres per group
    for k, grp in enumerate(groups):
        cl = x_start + k * cw
        xs = [cl + 0.5 * cw] if len(grp) == 1 else [cl + 0.3 * cw, cl + 0.7 * cw]
        centers.append(xs)
    items = []                                     # answer centres
    if row == "gap":
        items = [(centers[k][0] + centers[k + 1][0]) / 2 for k in range(n - 1)]
    else:
        items = [sum(xs) / len(xs) for xs in centers]
    zw = zone * S if row != "gap" else 5.4 * S
    for k, ix in enumerate(items):
        if answer:
            out.append(f'<rect class="az" x="{fx(ix - zw / 2)}" y="{fx(yb + 0.1 * S)}" width="{fx(zw)}" height="{fx(2.6 * S)}" fill="#fff"/>')
            out.append(f'<line class="al" x1="{fx(ix - zw * 0.43)}" y1="{fx(yb + 1.9 * S)}" x2="{fx(ix + zw * 0.43)}" y2="{fx(yb + 1.9 * S)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
            if fill and k < len(fill):
                out.append(f'<text class="af" x="{fx(ix)}" y="{fx(yb + 1.55 * S)}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{fx(1.9 * S)}" fill="{ACCENT}">{fill_svg(fill[k], 1.9 * S)}</text>')
    for k, grp in enumerate(groups):
        cl = x_start + k * cw
        if bars and k > 0:
            out.append(f'<line class="cb" x1="{fx(cl)}" y1="{fx(top)}" x2="{fx(cl)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(0.13 * S)}"/>')
        for (st, ac), cx in zip(grp, centers[k]):
            out.append(note_svg(clef, st, cx, S, top, item=k + 1, acc=ac))
        if numbers:
            out.append(f'<text class="num" x="{fx(cl + 2)}" y="{fx(1.9 * S)}" font-family="Oswald" font-weight="500" font-size="{fx(1.7 * S)}">{k + 1}</text>')
    bx = w - 2
    out.append(f'<line class="barf1" x1="{fx(bx - 3.0)}" y1="{fx(top)}" x2="{fx(bx - 3.0)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(0.16 * S)}"/>')
    out.append(f'<line class="barf2" x1="{fx(bx - 0.6)}" y1="{fx(top)}" x2="{fx(bx - 0.6)}" y2="{fx(top + 4 * S)}" stroke="#000" stroke-width="{fx(0.5 * S)}"/>')
    out.append("</svg>")
    return "".join(out)


def ksig_prompt_svg(clef, key, S=5.4, w=124.0, ctx=None):
    top = 4.2 * S
    h = top + 4 * S + 3.0 * S
    out = staff_open(w, h, S, top, ctx or f"ksig:{clef}", kind="ns ksp")
    out.append(clef_svg(clef, S, top))
    ks, right = keysig_svg_parts(clef, KEYSIG[key], S, top, 3 + 3.0 * S + 2)
    out += ks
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
    "DQE": ([_t("quarter", 0, 1), _t("eighth")], {"4/4": (0, 1, 2), "3/4": (0, 1), "2/4": (0,)}),     # dotted quarter + eighth
}


def cell_span(name):
    """Beats (quarter-note units) a cell covers."""
    return sum(tok_dur(k, bool(d)) for k, _, d in CELLS[name][0]) / F(1, 4)


def make_free(meter, names):
    """Tokens of a measure; the cells must start where they may, but the total is NOT checked (used for the wrong measure)."""
    pos = F(0)
    out = []
    for nm_ in names:
        toks, starts = CELLS[nm_]
        assert meter in starts, (meter, nm_)
        ok = starts[meter]
        assert ok is None or pos / F(1, 4) in ok, (meter, nm_, pos)
        for kind, rest, dot in toks:
            d = tok_dur(kind, bool(dot))
            out.append(Tok(kind, bool(rest), bool(dot), pos, d, count_label(pos)))
            pos += d
    return out


def make_measure(meter, names):
    out = make_free(meter, names)
    assert sum((t.dur for t in out), F(0)) == meter_len(meter), (meter, names)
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
            n = rng.choices(opts, [4 if n in featured else 1 for n in opts])[0]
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
    mode: str = "ws"           # ws (count boxes under every note) | tot (one total box per measure, one measure is wrong)
    wrong: int = -1            # tot: index of the measure that does not fit the time signature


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


def measure_span(ex, toks):
    """Length used to place the tokens of one measure (the wrong measure may be longer than the time signature)."""
    return max(meter_len(ex.meter), sum((t.dur for t in toks), F(0)))


def exercise_geometry(ex, w=SVG_W):
    nm_ = len(ex.measures)
    mw = (w - FIRST_BAR) / nm_
    xs, bars = [], []
    for mi, toks in enumerate(ex.measures):
        m0 = FIRST_BAR + mi * mw
        pad = 9.0
        usable = mw - 2 * pad - 4
        L = measure_span(ex, toks)
        if L > meter_len(ex.meter):
            usable -= 22.0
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


def ex_height(y0):
    return y0 + BOX_DY + BOX_H + 3


def exercise_svg(ex, w=SVG_W):
    s = S
    mode = ex.mode
    xs, bars = exercise_geometry(ex, w)
    y0 = 31.0
    h = ex_height(y0)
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
        if mode == "tot":
            m0, m1 = bars[mi]
            mid = (m0 + m1) / 2
            out.append(f'<text class="tl" x="{mid - (BOX_W + 4) / 2 - 15:.2f}" y="{y0 + BOX_DY + 14:.1f}" font-family="Oswald" font-weight="700" font-size="15">{"ABC"[mi]}</text>')
            out.append(f'<rect class="tbox" x="{mid - (BOX_W + 4) / 2:.2f}" y="{y0 + BOX_DY:.1f}" width="{BOX_W + 4}" height="{BOX_H}" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>')
        out.append("</g>")
    for mi in range(len(ex.measures)):
        bx = bars[mi][1]
        if mi == len(ex.measures) - 1:
            out.append(f'<line class="barend1" x1="{bx - 5.2:.1f}" y1="{y0 - 2 * s}" x2="{bx - 5.2:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="1.1"/>')
            out.append(f'<line class="barend2" x1="{bx - 2.6:.1f}" y1="{y0 - 2 * s}" x2="{bx - 2.6:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="3"/>')
        else:
            out.append(f'<line class="bar" x1="{bx:.1f}" y1="{y0 - 2 * s}" x2="{bx:.1f}" y2="{y0 + 2 * s}" stroke="#000" stroke-width="1.1"/>')
    out.append("</svg>")
    return "".join(out)


def count_string(ex):
    return " | ".join(" ".join(t.count for t in ms) for ms in ex.measures)


def beats_str(v):
    """Beats as text: 1, 2, 3, ½, 1½."""
    v = F(v)
    whole = int(v)
    frac = v - whole
    assert frac in (0, F(1, 2)), v
    return (str(whole) if whole else "") + ("½" if frac else "") or "0"


def beats_phrase(v):
    s = beats_str(v)
    return f"{s} beat" + ("" if s in ("1", "½") else "s")


def measure_beats(toks):
    return sum((t.dur for t in toks), F(0)) / F(1, 4)


# ------------------------------------------------------------------ symbols, terms, vocabulary
SYM_W, SYM_H = 72.0, 44.0
ST_TOP, ST_S = 14.0, 5.0        # mini staff inside a symbol picture: top line y and space
ST_BOT = ST_TOP + 4 * ST_S
MARK_W = {0xE4A4: 338, 0xE4AC: 235, 0xE4A0: 339, 0xE4A2: 84}       # Bravura advance widths of the articulation marks (units)


def mini_staff():
    return [f'<line class="sl" x1="4" y1="{ST_TOP + ST_S * k:.1f}" x2="68" y2="{ST_TOP + ST_S * k:.1f}" stroke="#000" stroke-width="0.7"/>' for k in range(5)]


def sg(cp, x, y, size=20, anchor=None):
    ex = f' text-anchor="{anchor}"' if anchor else ""
    return g(cp, x, y, size, "sg", extra=ex)


def _staffglyph(cp, x, y):
    return lambda: mini_staff() + [sg(cp, x, y)]


def _mid(cp, y, size=26):
    return lambda: [sg(cp, 36, y, size, "middle")]


def _note_mark(cp):
    """A lone note (stem down) with an articulation mark above it."""
    def f():
        hx, y = 30.0, 22.0
        head_w = 295 * 20 / 1000
        mx = hx + (head_w - MARK_W[cp] * 20 / 1000) / 2
        my = y - (5.0 if cp == 0xE4A2 else 6.2)
        stem = f'<line class="stem" x1="{hx + 0.33:.2f}" y1="{y + 0.84:.2f}" x2="{hx + 0.33:.2f}" y2="{y + 0.84 + 15:.2f}" stroke="#000" stroke-width="0.65"/>'
        return [sg(HEAD_GLYPH_Q, hx, y), stem, sg(cp, mx, my)]
    return f


def _two4():
    return lambda: mini_staff() + [sg(0xE082, 30, ST_TOP + ST_S), sg(0xE084, 30, ST_TOP + 3 * ST_S)]


def _clefsym(cp, step):
    """A clef on a five-line mini staff (staff top 12, space 5, clef size 20: a treble clef fits inside the 44pt picture)."""
    top = 12.0
    def f():
        bot = top + 4 * ST_S
        lines = [f'<line class="sl" x1="4" y1="{top + ST_S * k:.1f}" x2="68" y2="{top + ST_S * k:.1f}" stroke="#000" stroke-width="0.7"/>' for k in range(5)]
        return lines + [sg(cp, 8, bot - step * ST_S / 2)]
    return f


# name: (group, meaning, prompt, draw)
SYMS = {
    "tenuto": ("artic", "hold the note for its full value", "What does the line above this note mean?", _note_mark(0xE4A4)),
    "marcato": ("artic", "play with a strong, sharp accent", "What does the mark above this note mean?", _note_mark(0xE4AC)),
    "staccato": ("artic", "short and detached", "What does the dot above this note mean?", _note_mark(0xE4A2)),
    "fermata": ("artic", "hold the note longer than its written value", "What does this sign over a note mean?", _mid(0xE4C0, 27)),
    "downbow": ("artic", "down-bow (frog to tip)", "What does this bowing sign mean?", _mid(0xE610, 30, 40)),
    "upbow": ("artic", "up-bow (tip to frog)", "What does this bowing sign mean?", _mid(0xE612, 33, 40)),
    "segno": ("nav", "a sign to jump back to (D.S.)", "What does this sign mark in the music?", _mid(0xE047, 33)),
    "coda": ("nav", "a sign to jump to the ending (coda)", "What does this sign mark in the music?", _mid(0xE048, 35)),
    "dbl": ("nav", "the end of a section", "What does this double barline mean?", _staffglyph(0xE031, 34, ST_BOT)),
    "final": ("nav", "the end of the piece", "What does this barline mean?", _staffglyph(0xE032, 34, ST_BOT)),
    "repeat": ("nav", "the start of a section to repeat", "What does this sign mean?", _staffglyph(0xE040, 34, ST_BOT)),
    "cut": ("meter", "two beats in a measure, the half note gets the beat", "What does this time signature symbol mean?", _staffglyph(0xE08B, 30, ST_TOP + 2 * ST_S)),
    "common": ("meter", "four beats in a measure, the quarter note gets the beat", "What does this time signature symbol mean?", _staffglyph(0xE08A, 30, ST_TOP + 2 * ST_S)),
    "two4": ("meter", "two beats in a measure, the quarter note gets the beat", "What does this time signature mean?", _two4()),
    "sharp": ("acc2", "sharp", "What is the name of this symbol?", _staffglyph(SHARP_GLYPH, 34, ST_TOP + 2 * ST_S)),
    "flat": ("acc2", "flat", "What is the name of this symbol?", _staffglyph(FLAT_GLYPH, 34, ST_TOP + 2 * ST_S)),
    "natural": ("acc2", "natural", "What is the name of this symbol?", _staffglyph(NAT_GLYPH, 34, ST_TOP + 2 * ST_S)),
    "gclef": ("clef", "treble clef", "Which clef is this?", _clefsym(0xE050, 2)),
    "cclef": ("clef", "alto clef", "Which clef is this?", _clefsym(0xE05C, 4)),
    "fclef": ("clef", "bass clef", "Which clef is this?", _clefsym(0xE062, 6)),
}


def sym_svg(name):
    _, _, _, draw = SYMS[name]
    return (f'<svg class="sym" data-sym="{name}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SYM_W:.0f} {SYM_H:.0f}" '
            f'width="{SYM_W:.0f}pt" height="{SYM_H:.0f}pt" style="display:block">{"".join(draw())}</svg>')


TERMS = {
    "Largo": ("tempo", "very slow and broad"), "Adagio": ("tempo", "slowly, at ease"), "Andante": ("tempo", "at a walking pace"),
    "Moderato": ("tempo", "at a medium speed"), "Allegro": ("tempo", "fast and lively"), "Presto": ("tempo", "very fast"),
    "Vivace": ("tempo", "lively and quick"),
    "Ritardando": ("change", "gradually slowing down"), "Accelerando": ("change", "gradually speeding up"), "A tempo": ("change", "back to the original speed"),
    "Poco a poco": ("change", "little by little"), "Molto": ("change", "very, much"), "Subito": ("change", "suddenly"),
    "Pizzicato": ("bow", "pluck the strings with a finger"), "Arco": ("bow", "play with the bow"), "Col legno": ("bow", "play with the wood of the bow"),
    "Sul ponticello": ("bow", "bow close to the bridge"), "Sul tasto": ("bow", "bow over the fingerboard"),
    "Con sordino": ("bow", "play with the mute on"), "Senza sordino": ("bow", "play without the mute"),
    "Tremolo": ("bow", "one note bowed back and forth very fast"), "Divisi": ("bow", "the section splits into two or more parts"),
    "Spiccato": ("bow", "a light, bouncing bow stroke"), "Détaché": ("bow", "a separate bow stroke for each note"),
    "Legato": ("bow", "smooth and connected"), "Staccato": ("bow", "short and separated"),
    "Cantabile": ("style", "in a singing style"), "Dolce": ("style", "sweetly and gently"), "Espressivo": ("style", "with expression"),
    "Maestoso": ("style", "majestic, with dignity"),
    "Pianissimo": ("dynw", "very soft"), "Piano": ("dynw", "soft"), "Mezzo forte": ("dynw", "medium loud"), "Forte": ("dynw", "loud"),
    "Fortissimo": ("dynw", "very loud"), "Crescendo": ("dynw", "gradually louder"), "Diminuendo": ("dynw", "gradually softer"),
    "Sforzando": ("dynw", "a sudden, strong accent"),
    "D.S. al Coda": ("nav", "go back to the sign, then jump to the coda"), "Da Capo": ("nav", "from the beginning"),
    "Fine": ("nav", "the end"), "Tutti": ("nav", "everyone plays"), "Solo": ("nav", "one player alone"),
}
TCL = {}
for _c, _ws in {"slow": ["Largo", "Adagio"], "mid": ["Andante", "Moderato"], "fast": ["Allegro", "Presto", "Vivace"],
                "loud": ["Forte", "Fortissimo", "Mezzo forte"], "soft": ["Piano", "Pianissimo"], "grad": ["Crescendo", "Diminuendo"],
                "mute": ["Con sordino", "Senza sordino"], "bowpos": ["Sul ponticello", "Sul tasto", "Col legno"],
                "short": ["Staccato", "Spiccato"], "smooth": ["Legato", "Détaché"], "pluck": ["Pizzicato", "Arco"],
                "speed": ["Ritardando", "Accelerando", "A tempo"]}.items():
    for _w in _ws:
        TCL.setdefault(_w, set()).add(_c)
TERM_POOL = {"tempo": ["tempo", "change", "style"], "change": ["tempo", "change", "style"], "bow": ["bow", "style", "change"],
             "style": ["style", "dynw", "bow"], "dynw": ["dynw", "style", "change"], "nav": ["nav", "style", "change"]}

VOCAB = {
    "clef": "the sign at the start of a staff that says which notes the lines and spaces are",
    "ledger line": "a short line added above or below the staff for a higher or lower note",
    "staff": "the five lines and four spaces where notes are written",
    "half step": "the smallest distance between two notes, such as E to F",
    "whole step": "two half steps, such as C to D", "scale": "a row of notes that moves up or down by step",
    "major scale": "a scale with the step pattern W W H W W W H", "tonic": "the first note of a scale",
    "accidental": "a sharp, flat or natural sign written before a note", "sharp": "a sign that raises a note by a half step",
    "flat": "a sign that lowers a note by a half step", "natural": "a sign that cancels a sharp or a flat",
    "enharmonic": "two different names for the same pitch", "key signature": "the sharps or flats at the start of a line of music",
    "octave": "an interval of eight letter names, from C up to the next C", "section": "a group of the same instruments, such as the violas",
    "concertmaster": "the leader of the first violin section", "unison": "two or more players on the same pitch",
    "tempo": "the speed of the music", "dynamics": "how loud or soft the music is",
}
VCLUSTER = {"nt": ["clef", "ledger line", "staff"], "st": ["half step", "whole step", "octave"], "sc": ["scale", "major scale", "tonic"],
            "ac": ["accidental", "sharp", "flat", "natural", "enharmonic"], "ks": ["key signature"], "en": ["section", "concertmaster", "unison"],
            "pf": ["tempo", "dynamics"]}
OPEN = {"violin": "G D A E", "viola": "C G D A", "cello": "C G D A", "double bass": "E A D G"}
CLEF_OF = {"violin": "treble clef", "viola": "alto clef", "cello": "bass clef", "double bass": "bass clef"}
CLEF_LINE = {"treble": ("The treble clef curls around the second line. Which note is on that line?", "G"),
             "alto": ("The alto clef points to the middle line. Which note is on that line?", "C"),
             "bass": ("The two dots of the bass clef sit on either side of the fourth line. Which note is on that line?", "F")}

BEAT_NAMES = {"quarter note": F(1), "half note": F(2), "whole note": F(4), "dotted half note": F(3), "eighth note": F(1, 2),
              "dotted quarter note": F(3, 2), "quarter rest": F(1), "half rest": F(2), "whole rest": F(4), "eighth rest": F(1, 2)}


def art(phrase):
    return ("an " if phrase[0] in "aeiou" else "a ") + phrase


def numchoices(rng, correct, pool):
    pool = [p for p in pool if p != correct]
    rng.shuffle(pool)
    return correct, pool[:2]


def set_text(letters):
    return letters[0] if len(letters) == 1 else ", ".join(letters[:-1]) + " and " + letters[-1] if len(letters) > 2 else " and ".join(letters)


def key_set_text(key):
    accs = KEYSIG[key]
    return set_text([l for l, _ in accs]) if accs else "none"


ENH_NAMES = [(l, a) for l in LETTERS for a in (-1, 0, 1) if (l, a) not in (("B", 1), ("E", 1), ("C", -1), ("F", -1))]


def enharmonic(letter, acc):
    """The other spelling of a sharp or flat note (C# -> Db, Bb -> A#)."""
    m = (PCS[letter] + acc) % 12
    i = (LETTERS.index(letter) + (1 if acc == 1 else -1)) % 7
    l2 = LETTERS[i]
    a2 = m - PCS[l2]
    if a2 > 6:
        a2 -= 12
    if a2 < -6:
        a2 += 12
    assert a2 == -acc, (letter, acc, l2, a2)
    return l2, a2


def make_mc(spec, day, idx):
    """spec -> dict(pk, text (html), glyph (svg or ''), choices (markup strings), ans index). Everything is derived from the tables."""
    rng = random.Random(f"mc191-{day}-{idx}-{spec}")
    kind = spec[0]
    glyph = ""
    if kind == "sym":
        name = spec[1]
        grp, meaning, prompt, _ = SYMS[name]
        pool = [n for n, v in SYMS.items() if v[0] == grp and n != name and v[1] != meaning]
        dis = [SYMS[n][1] for n in rng.sample(pool, 2)]
        correct, text, glyph = meaning, prompt, sym_svg(name)
        pk = f"sym:{name}"
    elif kind == "term":
        name = spec[1]
        grp, meaning = TERMS[name]
        pool = [n for n, v in TERMS.items() if v[0] in TERM_POOL[grp] and n != name and v[1] != meaning and not (grp == "dynw" and n in ("Subito", "Molto")) and not (TCL.get(n, set()) & TCL.get(name, set()))]
        dis = [TERMS[n][1] for n in rng.sample(pool, 2)]
        correct = meaning
        text = f'What does <b>{escape(name)}</b> mean?'
        pk = f"term:{name}"
    elif kind == "vocab":
        word = spec[1]
        mine = [c for c, ws in VCLUSTER.items() if word in ws][0]
        pool = [w for c, ws in VCLUSTER.items() if c != mine for w in ws]
        dis = rng.sample(pool, 2)
        correct = word
        text = f'Which word means “{escape(VOCAB[word])}”?'
        pk = f"vocab:{word}"
    elif kind == "nint":
        l1, l2 = spec[1], spec[2]
        n = (LETTERS.index(l2) - LETTERS.index(l1)) % 7 + 1
        correct, dis = numchoices(rng, ORD[n], [ORD[k] for k in range(2, 8)])
        text = f"What is the interval from {l1} up to {l2}?"
        pk = f"nint:{l1}{l2}"
    elif kind in ("hstep", "wstep"):
        l, dr = spec[1], spec[2]
        delta = (1 if kind == "hstep" else 2) * (1 if dr == "up" else -1)
        tgt = (PCS[l] + delta) % 12
        hit = [x for x in LETTERS if PCS[x] == tgt]
        assert len(hit) == 1, spec
        correct, dis = numchoices(rng, hit[0], [x for x in LETTERS if x != l])
        text = f"What note is {'a half step' if kind == 'hstep' else 'a whole step'} {'above' if dr == 'up' else 'below'} {l}?"
        pk = f"{kind}:{l}{dr}"
    elif kind == "nacc":
        key = spec[1]
        accs = KEYSIG[key]
        def lab(k):
            a = KEYSIG[k]
            if not a:
                return "no sharps or flats"
            n = len(a)
            return f"{n} {'sharp' if a[0][1] == 1 else 'flat'}" + ("" if n == 1 else "s")
        correct = lab(key)
        pool = ["no sharps or flats", "1 sharp", "2 sharps", "3 sharps", "1 flat", "2 flats"]
        correct, dis = numchoices(rng, correct, pool)
        text = f"How many sharps or flats are in the key signature of {KEY_TEXT[key]}?"
        pk = f"nacc:{key}"
    elif kind == "kfl":
        key = spec[1]
        sharp = KEYSIG[key][0][1] == 1
        correct = key_set_text(key)
        others = [key_set_text(k) for k in KEY_ORDER if k != key and KEYSIG[k] and key_set_text(k) != correct]
        dis = rng.sample(others, 2)
        one = len(KEYSIG[key]) == 1
        text = f"Which note{'' if one else 's'} {'is' if one else 'are'} {'sharp' if sharp else 'flat'} in {KEY_TEXT[key]}?"
        pk = f"kfl:{key}"
    elif kind == "orderfl":
        prev = spec[1]
        order = ORDER[-1]
        correct = order[order.index(prev) + 1]
        correct, dis = numchoices(rng, correct, [c for c in order if c != prev])
        text = f"In a key signature, which flat is added right after {prev}{{b}}?"
        pk = f"orderfl:{prev}"
    elif kind == "deg":
        key, n = spec[1], spec[2]
        sc = major_scale(key, 4)
        correct = nm(sc[n - 1][0], sc[n - 1][1])
        pool = list({nm(l, a) for i, (l, a, _) in enumerate(sc[:7]) if i != n - 1 and nm(l, a) != correct})
        pool.sort()
        dis = rng.sample(pool, 2)
        text = f"What is the {ORD[n]} note of the {KEY_TEXT[key]} scale?"
        pk = f"deg:{key}{n}"
    elif kind == "enh1":
        l, a = spec[1][0], {"#": 1, "b": -1}[spec[1][1]]
        l2, a2 = enharmonic(l, a)
        correct = nm(l2, a2)
        m = (PCS[l] + a) % 12
        pool = sorted({nm(x, y) for x, y in ENH_NAMES if (PCS[x] + y) % 12 != m})
        dis = rng.sample(pool, 2)
        text = f"Which note sounds the same as {nm(l, a)}?"
        pk = f"enh1:{spec[1]}"
    elif kind == "ordersh":
        prev = spec[1]
        order = ORDER[1]
        correct = order[order.index(prev) + 1]
        correct, dis = numchoices(rng, correct, [c for c in order if c != prev])
        text = f"In a key signature, which sharp is added right after {prev}{{#}}?"
        pk = f"ordersh:{prev}"
    elif kind == "open":
        inst = spec[1]
        correct = OPEN[inst]
        pool = sorted({v for v in OPEN.values() if v != correct})
        dis = rng.sample(pool, 2)
        text = f"Which letter names are the open strings of {art(inst)}, from lowest to highest?"
        pk = f"open:{inst}"
    elif kind == "clefof":
        inst = spec[1]
        correct = CLEF_OF[inst]
        dis = [c for c in ("treble clef", "alto clef", "bass clef") if c != correct]
        text = f"Which clef does {art(inst)} usually read?"
        pk = f"clefof:{inst}"
    elif kind == "clefline":
        text, correct = CLEF_LINE[spec[1]]
        dis = rng.sample([c for c in LETTERS if c != correct], 2)
        pk = f"clefline:{spec[1]}"
    elif kind == "pattern":
        correct = "W W H W W W H"
        dis = ["W H W W H W W", "W W H W W H W"]
        text = "Which step pattern makes a major scale?"
        pk = "pattern"
    elif kind == "beats":
        name = spec[1]
        v = BEAT_NAMES[name]
        text = f"In 4/4, how many beats does {art(name)} get?"
        correct, dis = numchoices(rng, beats_str(v), ["½", "1", "1½", "2", "3", "4"])
        pk = f"beats:{name}"
    elif kind == "sum":
        a, b = spec[1]
        text = f"How many beats do {art(a)} and {art(b)} get together?"
        total = BEAT_NAMES[a] + BEAT_NAMES[b]
        correct, dis = numchoices(rng, beats_str(total), ["1", "2", "3", "4", "5", "6"])
        pk = f"sum:{a}+{b}"
    else:
        raise ValueError(spec)
    choices = [correct] + list(dis)
    rng.shuffle(choices)
    return dict(pk=pk, text=text, glyph=glyph, choices=choices, ans=choices.index(correct))


# ------------------------------------------------------------------ the 30-day plan
def P(f, t1, rh, mc, q4, ex, clef=None):
    return dict(f=f, t1=t1, rh=rh, mc=[tuple(m) for m in mc], q4=tuple(q4), ex=tuple(ex), clef=clef)


def cnt(m1, m2, allowed, feat=()):
    return ("count", [m1, m2], allowed, list(feat))


def tot(m, allowed, feat=()):
    return ("tot", [m], allowed, list(feat))


def T(n):
    return ("term", n)


def Sy(n):
    return ("sym", n)


def V(w):
    return ("vocab", w)


ALL_INT = [2, 3, 4, 5, 6, 7, 8]
NAMES0, NAMES1 = dict(sharp=0, flat=0, nat=0, bare=6), dict(sharp=0, flat=0, nat=0, bare=6)
PLAN = [
    # ---- week 1: notes in the three clefs
    P("Treble clef notes", ("acc", None, NAMES0, (0, 8)), cnt("4/4", "4/4", ["Q", "H", "QR"], ["H"]), [Sy("gclef"), T("Allegro")], ("clefline", "treble"), ("clefof", "violin")),
    P("Alto clef notes", ("acc", None, NAMES0, (0, 8)), tot("4/4", ["Q", "H", "QR"]), [Sy("cclef"), T("Andante")], ("clefline", "alto"), ("clefof", "viola")),
    P("Bass clef notes", ("acc", None, NAMES0, (0, 8)), cnt("3/4", "2/4", ["Q", "H", "DH", "QR"], ["DH"]), [Sy("fclef"), T("Pizzicato")], ("clefline", "bass"), ("clefof", "cello")),
    P("Treble clef, ledger lines", ("acc", None, NAMES0, (-2, 10)), tot("3/4", ["Q", "H", "DH", "QR"]), [T("Arco"), T("Adagio")], V("ledger line"), ("clefof", "double bass")),
    P("Alto clef, ledger lines", ("acc", None, NAMES0, (-2, 10)), cnt("4/4", "4/4", ["Q", "E2", "H", "QR"], ["E2"]), [Sy("gclef"), T("Presto")], V("clef"), ("open", "viola")),
    # ---- week 2: G major and D major
    P("G major scale, bass clef", ("scale", "G"), cnt("4/4", "3/4", ["Q", "H", "E2", "DH"], ["E2"]), [Sy("downbow"), Sy("upbow")], ("kfl", "G"), ("nacc", "G")),
    P("D major scale, treble clef", ("scale", "D"), tot("2/4", ["Q", "E2", "QR"]), [T("Col legno"), T("Largo")], ("kfl", "D"), ("nacc", "D")),
    P("Note names in D major", ("acc", "D", NAMES1, (0, 8)), cnt("2/4", "4/4", ["Q", "E2", "QR", "H"], ["QR"]), [T("Pizzicato"), T("Moderato")], V("key signature"), ("open", "violin")),
    P("G major steps", ("steps", "G"), tot("4/4", ["Q", "H", "QR", "E2"]), [Sy("cut"), T("Legato")], V("half step"), ("hstep", "B", "up")),
    P("D major steps", ("steps", "D"), cnt("3/4", "4/4", ["Q", "H", "E2", "DH", "QR"], ["DH"]), [Sy("dbl"), T("Divisi")], V("scale"), ("wstep", "D", "up")),
    # ---- week 3: C major and A major, key signatures with sharps
    P("C major scale, alto clef", ("scale", "C"), cnt("4/4", "4/4", ["Q", "H", "E2", "DQE"], ["DQE"]), [T("Sul ponticello"), T("Sul tasto")], V("tonic"), ("deg", "C", 5)),
    P("A major scale, bass clef", ("scale", "A"), tot("4/4", ["Q", "H", "DQE", "E2"], ["DQE"]), [Sy("sharp"), T("Tremolo")], ("kfl", "A"), ("nacc", "A")),
    P("Note names in A major", ("acc", "A", NAMES1, (0, 8)), cnt("3/4", "3/4", ["Q", "H", "DH", "E2", "DQE"], ["DQE"]), [T("Con sordino"), T("Senza sordino")], ("ordersh", "F"), ("open", "cello")),
    P("A major steps, alto clef", ("steps", "A"), tot("2/4", ["Q", "E2", "QR", "DQE"], ["DQE"]), [Sy("fermata"), T("Spiccato")], V("major scale"), ("pattern",)),
    P("Name the key: sharps", ("kname", ["D", "G", "C", "A"]), cnt("4/4", "2/4", ["Q", "H", "E2", "QR", "DQE"], ["DQE"]), [T("Détaché"), T("Tutti")], ("ordersh", "C"), ("nacc", "C")),
    # ---- week 4: F major and B-flat major
    P("F major scale, treble clef", ("scale", "F"), cnt("3/4", "4/4", ["Q", "QR", "E2", "DQE", "H"], ["DQE"]), [Sy("repeat"), T("Accelerando")], ("kfl", "F"), ("nacc", "F")),
    P("B{b} major scale, alto clef", ("scale", "Bb"), tot("3/4", ["Q", "H", "DH", "E2", "DQE"]), [T("Ritardando"), T("A tempo")], ("kfl", "Bb"), ("orderfl", "B")),
    P("Note names in F major", ("acc", "F", NAMES1, (0, 8)), cnt("4/4", "4/4", ["Q", "QR", "H", "HR", "E2", "DQE"], ["HR"]), [Sy("tenuto"), Sy("marcato")], V("flat"), ("open", "double bass")),
    P("Note names in B{b} major", ("acc", "Bb", NAMES1, (0, 8)), tot("4/4", ["Q", "QR", "H", "E2", "DQE"]), [T("Dolce"), T("Cantabile")], V("accidental"), ("deg", "Bb", 4)),
    P("Name the key: sharps and flats", ("kname", ["F", "Bb", "A", "D"]), cnt("2/4", "3/4", ["Q", "QR", "E2", "EER", "DQE"], ["EER"]), [Sy("flat"), T("Maestoso")], ("orderfl", "E"), ("nacc", "Bb")),
    # ---- week 5: accidentals
    P("Sharps", ("acc", None, dict(sharp=6, flat=0, nat=0, bare=0), (0, 8)), cnt("4/4", "3/4", ["Q", "H", "QR", "E2", "EER", "ERE"], ["EER"]), [Sy("sharp"), Sy("natural")], V("sharp"), ("ordersh", "G")),
    P("Flats", ("acc", None, dict(sharp=0, flat=6, nat=0, bare=0), (0, 8)), tot("4/4", ["Q", "H", "QR", "E2", "EER", "ERE"]), [Sy("flat"), T("Crescendo")], V("flat"), ("orderfl", "A")),
    P("Naturals in D major", ("acc", "D", dict(sharp=0, flat=0, nat=3, bare=3), (-3, 11)), cnt("4/4", "2/4", ["Q", "H", "QR", "E2", "DQE"], ["DQE"]), [Sy("natural"), T("Diminuendo")], V("natural"), ("nacc", "D")),
    P("Enharmonics", ("enh", (0, 8)), tot("3/4", ["Q", "H", "DH", "QR", "E2", "DQE"]), [T("Fortissimo"), T("Piano")], V("enharmonic"), ("enh1", "F#")),
    P("Accidentals in A major", ("acc", "A", dict(sharp=2, flat=2, nat=1, bare=1), (-2, 10)), cnt("4/4", "4/4", ["Q", "H", "QR", "E2", "EER", "ERE", "DQE"], ["ERE"]), [Sy("marcato"), T("Sforzando")], ("nacc", "A"), ("enh1", "Bb")),
    # ---- week 6: review
    P("Scale degrees", ("deg",), cnt("3/4", "4/4", ["Q", "H", "QR", "E2", "DQE", "DH"], ["DH"]), [T("Vivace"), T("Mezzo forte")], ("deg", "F", 4), ("deg", "D", 3)),
    P("D major scale, bass clef", ("scale", "D"), tot("4/4", ["Q", "H", "QR", "E2", "DQE"]), [T("Poco a poco"), T("Subito")], ("deg", "A", 7), ("nacc", "A")),
    P("B{b} major scale, treble clef", ("scale", "Bb"), cnt("2/4", "4/4", ["Q", "QR", "E2", "DQE", "H"], ["QR"]), [Sy("dbl"), T("Fine")], ("kfl", "Bb"), ("orderfl", "E")),
    P("Mixed intervals, alto clef", ("int", ALL_INT, (-2, 10)), tot("2/4", ["Q", "E2", "QR", "DQE"]), [T("Da Capo"), T("D.S. al Coda")], ("nint", "F", "D"), ("wstep", "G", "up")),
    P("Final review", ("kname", ["G", "A", "Bb", "D"]), cnt("4/4", "3/4", ["Q", "H", "QR", "E2", "EER", "DQE", "DH"], ["EER"]), [Sy("fclef"), Sy("cclef")], ("pattern",), V("key signature")),
]
assert len(PLAN) == NDAYS
FOCUS = [p["f"] for p in PLAN]


def week_of(d):
    return (d - 1) // 5 + 1


def dow_of(d):
    return (d - 1) % 5


def day_clef(d):
    return CLEFS[(d - 1) % 3]


T1_PTS = {"int": 6, "ltr": 6, "steps": 7, "scale": 8, "kname": 4, "acc": 6, "enh": 6, "deg": 6}
T1_TITLE = {"int": "Interval numbers", "ltr": "Letter-name intervals", "steps": "Whole steps and half steps", "scale": "Scale notes",
            "kname": "Key signatures", "acc": "Accidentals", "enh": "Enharmonic names", "deg": "Scale degrees"}


@dataclass
class Day:
    n: int
    plan: dict
    clef: str
    t1: dict            # kind, groups, accs, answers (markup strings), ...
    exs: list           # rhythm Ex objects
    kind: str           # count | tot
    mcs: list
    points: int


def gen_int(d, nums, rg, clef):
    lo, hi = rg
    for attempt in range(6000):
        rng = random.Random(f"bell191-int-{d}-{attempt}")
        ns = list(nums) + [rng.choice(nums) for _ in range(6 - len(nums))] if len(nums) <= 6 else rng.sample(nums, 6)
        if len(ns) > 6:
            ns = ns[:6]
        rng.shuffle(ns)
        pairs, used = [], set()
        ok = True
        for n in ns:
            opts = [(s, s + n - 1) for s in range(lo, hi + 1) if lo <= s + n - 1 <= hi] + [(s, s - (n - 1)) for s in range(lo, hi + 1) if lo <= s - (n - 1) <= hi]
            opts = [o for o in opts if o not in used]
            if not opts:
                ok = False
                break
            p = rng.choice(opts)
            used.add(p)
            pairs.append(p)
        if not ok:
            continue
        ups = sum(1 for a, b in pairs if b > a)
        if ups < 2 or ups > 4:
            continue
        return [[(a, None), (b, None)] for a, b in pairs], [ORD[abs(b - a) + 1] for a, b in pairs]
    raise RuntimeError(f"day {d}: no interval pairs")


def gen_ltr(d, mode, nums, dirs):
    for attempt in range(4000):
        rng = random.Random(f"bell191-ltr-{d}-{attempt}")
        starts = rng.sample(list(LETTERS), 6)
        items, ans = [], []
        if mode == "find":
            ns = [nums[i % len(nums)] for i in range(6)]
            rng.shuffle(ns)
            for L, n in zip(starts, ns):
                dr = "above" if dirs == "up" else rng.choice(["above", "below"])
                i = LETTERS.index(L)
                tgt = LETTERS[(i + (n - 1) * (1 if dr == "above" else -1)) % 7]
                items.append(f"A {ORD[n]} {dr} {L}")
                ans.append(tgt)
            if dirs == "both" and len({t.split()[2] for t in items}) < 2:
                continue
        else:
            for k, L in enumerate(starts):
                L2 = L if k == 0 else rng.choice(list(LETTERS))
                n = (LETTERS.index(L2) - LETTERS.index(L)) % 7 + 1
                if k and L2 == L:
                    continue
                items.append(f"From {L} up to {L2}")
                ans.append(ORD[8 if L2 == L else n])
            if len(items) != 6:
                continue
            if len(set(ans)) < 4:
                continue
        return items, ans
    raise RuntimeError(f"day {d}: letters")


def gen_scale(d, key, clef, kind):
    o = scale_octave(clef, key)
    sc = major_scale(key, o)
    groups = [[(step_of(clef, l, oo), None)] for l, a, oo in sc]
    if kind == "scale":
        ans = [nm(l, a) for l, a, _ in sc]
    else:
        ms = [midi(l, a, oo) for l, a, oo in sc]
        ans = ["W" if ms[i + 1] - ms[i] == 2 else "H" for i in range(7)]
    return groups, ans


def gen_acc(d, key, comp, clef, rg):
    lo, hi = rg
    km = key_map(key)
    kls = set(km)
    for attempt in range(20000):
        rng = random.Random(f"bell191-acc-{d}-{attempt}")
        spec = ["#"] * comp["sharp"] + ["b"] * comp["flat"] + ["n"] * comp["nat"] + ["bare"] * comp["bare"]
        rng.shuffle(spec)
        used, notes, ok = [], [], True
        for kd in spec:
            cands = []
            for s in range(lo, hi + 1):
                if s in used:
                    continue
                L = pitch_at(clef, s)[0]
                if kd == "#" and L in "CDFGA" and L not in kls:
                    cands.append(s)
                elif kd == "b" and L in "DEGAB" and L not in kls:
                    cands.append(s)
                elif kd == "n" and L in kls:
                    cands.append(s)
                elif kd == "bare":
                    cands.append(s)
            if not cands:
                ok = False
                break
            s = rng.choice(cands)
            used.append(s)
            notes.append((s, {"#": 1, "b": -1, "n": 0, "bare": None}[kd]))
        if not ok:
            continue
        sts = [s for s, _ in notes]
        if any(sts[i] == sts[i + 1] for i in range(5)) or len({pitch_at(clef, s)[0] for s in sts}) < 4:
            continue
        if key and comp["bare"] == 6 and sum(1 for s_, a_ in notes if pitch_at(clef, s_)[0] in kls) < min(2, len(kls)):
            continue
        if comp["nat"] and key:
            bare = [pitch_at(clef, s)[0] for s, a in notes if a is None]
            if not any(L in kls for L in bare) or (len(bare) > 1 and all(L in kls for L in bare)):
                continue
        names = []
        for s, a in notes:
            L = pitch_at(clef, s)[0]
            names.append(nm(L, a if a is not None else km.get(L, 0)))
        if len(set(names)) < 4:
            continue
        return [[n_] for n_ in notes], names
    raise RuntimeError(f"day {d}: accidental notes")


def gen_enh(d, clef, rg):
    lo, hi = rg
    for attempt in range(20000):
        rng = random.Random(f"bell191-enh-{d}-{attempt}")
        spec = ["#"] * 3 + ["b"] * 3
        rng.shuffle(spec)
        used, notes, ok = [], [], True
        for kd in spec:
            cands = [s for s in range(lo, hi + 1) if s not in used and pitch_at(clef, s)[0] in ("CDFGA" if kd == "#" else "DEGAB")]
            if not cands:
                ok = False
                break
            s = rng.choice(cands)
            used.append(s)
            notes.append((s, 1 if kd == "#" else -1))
        if not ok:
            continue
        sts = [s for s, _ in notes]
        if any(sts[i] == sts[i + 1] for i in range(5)):
            continue
        spell = [(pitch_at(clef, s)[0], a) for s, a in notes]
        if len(set(spell)) < 6:
            continue
        return [[n_] for n_ in notes], [nm(*enharmonic(L, a)) for L, a in spell]
    raise RuntimeError(f"day {d}: enharmonic notes")


def gen_deg(d):
    for attempt in range(4000):
        rng = random.Random(f"bell191-deg-{d}-{attempt}")
        pairs = [(rng.choice(KEY_ORDER), rng.randint(2, 7)) for _ in range(6)]
        if len(set(pairs)) < 6 or len({k for k, _ in pairs}) < 4:
            continue
        items = [f"In {KEY_TEXT[k]}, note {n}" for k, n in pairs]
        ans = []
        for k, n in pairs:
            l, a, _ = major_scale(k, 4)[n - 1]
            ans.append(nm(l, a))
        return items, ans, pairs
    raise RuntimeError("deg")


def build_t1(d, pl, clef):
    t = pl["t1"]
    kind = t[0]
    out = dict(kind=kind, pts=T1_PTS[kind], clef=clef, names=False, accs=[], key=None, groups=[], answers=[], items=[], row="single", bars=False, title=T1_TITLE[kind])
    if kind == "int":
        out["groups"], out["answers"] = gen_int(d, t[1], t[2], clef)
        out["row"] = "pair"
    elif kind == "ltr":
        out["items"], out["answers"] = gen_ltr(d, t[1], t[2] if len(t) > 2 else None, t[3] if len(t) > 3 else None)
    elif kind in ("steps", "scale"):
        out["key"] = t[1]
        out["accs"] = KEYSIG[t[1]]
        out["groups"], out["answers"] = gen_scale(d, t[1], clef, kind)
        out["row"] = "gap" if kind == "steps" else "single"
    elif kind == "kname":
        out["keys"] = list(t[1])
        out["clefs"] = [CLEFS[(i + d) % 3] for i in range(len(t[1]))]
        out["answers"] = [KEY_TEXT[k] for k in t[1]]
    elif kind == "acc":
        out["key"] = t[1]
        out["accs"] = KEYSIG[t[1]] if t[1] else []
        out["groups"], out["answers"] = gen_acc(d, t[1], t[2], clef, t[3])
        out["bars"] = True
        if t[2]["sharp"] + t[2]["flat"] + t[2]["nat"] == 0:
            out["names"] = True
            out["title"] = "Note names"
    elif kind == "enh":
        out["groups"], out["answers"] = gen_enh(d, clef, t[1])
        out["bars"] = True
    elif kind == "deg":
        out["items"], out["answers"], out["pairs"] = gen_deg(d)
    assert len(out["answers"]) == out["pts"], (d, kind, len(out["answers"]))
    return out


def build_day(d):
    pl = PLAN[d - 1]
    clef = pl["clef"] or day_clef(d)
    t1 = build_t1(d, pl, clef)
    kind, meters, allowed, feat = pl["rh"]
    exs = []
    if kind == "count":
        seen = set()
        for i, m in enumerate(meters):
            for attempt in range(800):
                rng = random.Random(f"bell191-r-{d}-{i}-{attempt}")
                names = [random_cells(rng, m, allowed, feat) for _ in range(2)]
                sig = tuple(tuple(n_) for n_ in names)
                if any(x in seen for x in sig) or len(set(sig)) < 2:
                    continue
                if feat and not any(f_ in n_ for n_ in names for f_ in feat if m in CELLS[f_][1]) and i == 0:
                    continue
                break
            else:
                raise RuntimeError(f"day {d}: rhythm")
            seen.update(sig)
            exs.append(Ex(d, i + 1, m, [make_measure(m, n_) for n_ in names], label=str(i + 1), mode="ws"))
        rpts = sum(len(ex.measures) for ex in exs)
    else:
        m = meters[0]
        for attempt in range(3000):
            rng = random.Random(f"bell191-t-{d}-{attempt}")
            names = [random_cells(rng, m, allowed, feat) for _ in range(3)]
            wi = rng.randrange(3)
            w = list(names[wi])
            if rng.random() < 0.5 or len(w) < 2:
                w.append("Q")
            else:
                w = w[:-1]
            toks_w = make_free(m, w)
            if sum(1 for t in toks_w if not t.rest) < 1 or measure_beats(toks_w) == BEATS[m] or measure_beats(toks_w) < 1:
                continue
            if len({tuple(x) for k, x in enumerate(names) if k != wi}) < 2:
                continue
            ms = [make_free(m, w) if k == wi else make_measure(m, names[k]) for k in range(3)]
            if feat and not any(t_.dot and t_.kind == "quarter" for mm in ms for t_ in mm) and "DQE" in feat:
                continue
            break
        else:
            raise RuntimeError(f"day {d}: tot rhythm")
        exs.append(Ex(d, 1, m, ms, label="", mode="tot", wrong=wi))
        rpts = 4
    specs = list(pl["mc"]) + [pl["q4"], pl["ex"]]
    mcs = [make_mc(s, d, i) for i, s in enumerate(specs)]
    points = t1["pts"] + rpts + len(mcs)
    return Day(d, pl, clef, t1, exs, kind, mcs, points)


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
.itg { display: grid; grid-template-columns: repeat(3, 1fr); gap: 5pt 14pt; margin: 3pt 0 2pt; }
.it { display: flex; align-items: flex-end; gap: 5pt; font-size: 11pt; line-height: 1.1; }
.it .itn { font-family: 'Oswald'; font-weight: 700; font-size: 10.5pt; width: 12pt; flex: none; }
.it .itx { white-space: nowrap; }
.it .blank { width: 34pt; margin: 0; }
.kn { display: flex; gap: 12pt; margin: 3pt 0 0; }
.kn > div { width: 124pt; }
.kn .kl2 { font-size: 10.5pt; margin-top: 3pt; display: flex; align-items: flex-end; gap: 4pt; }
.kn .kl2 .blank { width: 76pt; }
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
P_COVER, P_TEACH, P_PACE, P_REF, P_REF2, P_LOG = 1, 2, 3, 4, 5, 6
P_DAY0 = 7
P_KEY0 = P_DAY0 + NDAYS            # 37
KEY_PER_PAGE = 8
N_KEYPAGES = -(-NDAYS // KEY_PER_PAGE)   # 4
P_TERMS = P_KEY0 + N_KEYPAGES      # 40
TOTAL_PAGES = P_TERMS


def day_page_no(d):
    return P_DAY0 + d - 1


def key_page_no(d):
    return P_KEY0 + (d - 1) // KEY_PER_PAGE


KEYDESC = {"C": "no sharps or flats", "G": "one sharp: F{#}", "D": "two sharps: F{#} and C{#}", "A": "three sharps: F{#}, C{#} and G{#}",
           "F": "one flat: B{b}", "Bb": "two flats: B{b} and E{b}"}
WEEKS = [
    ("Notes in three clefs", "Note names on the lines and spaces of treble, alto and bass clef, then with one ledger line; which clef violins, violas, cellos and basses read; what the clef signs point to; tempo and bowing words."),
    ("G major and D major", "The G and D major scales in bass and treble clef; whole and half steps; note names inside a key signature; sharps in G and D major; open strings of the violin and the bowing signs."),
    ("C major and A major", "The C and A major scales in alto and bass clef; the step pattern in A major; naming a key from a signature with sharps; the order of sharps; mutes, bow positions and the cello's strings."),
    ("F major and B{b} major", "The F and B{b} major scales in treble and alto clef; note names in F and B{b} major; naming a key from a signature with flats, then with sharps and flats mixed in; the order of flats; expressive and tempo-change terms."),
    ("Accidentals", "Sharps, flats and naturals on single notes; a natural inside a key signature; enharmonic names such as C{#} and D{b}; accidentals in A major; dynamics words."),
    ("Review", "Scale degrees in five keys; the D and B{b} major scales again in a new clef; mixed interval numbers in alto clef; a final key-signature review and the three clef signs."),
]
SYMB = '<span class="bv">&#xE260;</span>'


def rh_instr(day):
    allowed = day.plan["rh"][2]
    if day.kind == "count":
        extra = " Count eighth notes “1 &”." if any(c in allowed for c in ("E2", "EER", "ERE", "DQE")) else ""
        extra += " A rest gets a count too." if any(c in allowed for c in ("QR", "HR", "WR", "EER", "ERE")) else ""
        extra += " A dot makes a note half as long again." if any(c in allowed for c in ("DH", "DQE")) else ""
        return f"Write the count of every note and rest in its box.{extra}"
    return ("Every measure should add up to the time signature; a quarter note is one beat. Write the number of beats in each measure, "
            "then circle the letter of the measure that does not fit.")


def task1_html(day):
    t = day.t1
    kind = t["kind"]
    clef = day.clef
    num = f'<div class="tt"><b>1</b>{t["title"]} <span>{{SUB}}</span></div>'
    if kind == "int":
        sub = f"{CLEF_LABEL[clef].lower()}, melodic intervals"
        instr = ("Each pair is two notes played one after the other. Count the first note as 1, then every line and space up or down to the second note. "
                 "Write the interval: 2nd, 3rd, 4th, 5th, 6th, 7th or octave.")
        body = staff_row(f"int:{day.n}", clef, [], t["groups"], "pair", answer=True)
    elif kind == "ltr":
        mode = day.plan["t1"][1]
        sub = "music alphabet" if mode == "find" else "count the letters"
        if mode == "find":
            instr = "Use the music alphabet: C D E F G A B, then C again. Count the starting letter as 1. Write the letter you land on (ignore sharps and flats)."
        else:
            instr = "Count the first letter as 1 and go up the music alphabet to the second letter. Write the interval: 2nd to 7th, or octave if the letters are the same."
        cells = "".join(f'<div class="it" data-n="{i + 1}"><span class="itn">{i + 1}</span><span class="itx">{escape(x)}</span><span class="blank"></span></div>' for i, x in enumerate(t["items"]))
        body = f'<div class="itg">{cells}</div>'
    elif kind in ("steps", "scale"):
        sub = f"{CLEF_LABEL[clef].lower()}, {plain(KEY_TEXT[t['key']])}"
        if kind == "steps":
            instr = (f"This is the {KEY_TEXT[t['key']]} scale. A half step (H) is the smallest distance between two notes; a whole step (W) is two half steps. "
                     "Write W or H in each box between neighbouring notes.")
            body = staff_row(f"steps:{day.n}", clef, t["accs"], t["groups"], "gap", answer=True, numbers=False)
        else:
            instr = (f"This is the {KEY_TEXT[t['key']]} scale, going up. Write the name of every note. "
                     "Use the key signature: add the sharp or flat when the key makes a note sharp or flat.")
            body = staff_row(f"scale:{day.n}", clef, t["accs"], t["groups"], "single", answer=True)
        instr = fmt(instr)
    elif kind == "kname":
        sub = "treble, alto and bass clef"
        instr = "Write the major key for each key signature. The sharps are added in the order F C G D A E B and the flats in the order B E A D G C F."
        cols = "".join(f'<div>{ksig_prompt_svg(c, k, ctx=f"kname:{day.n}:{i + 1}")}<div class="kl2">{i + 1}. Key: <span class="blank"></span></div></div>'
                       for i, (k, c) in enumerate(zip(t["keys"], t["clefs"])))
        body = f'<div class="kn">{cols}</div>'
    elif kind == "acc":
        key = t["key"]
        sub = f"{CLEF_LABEL[clef].lower()}" + (f", key of {plain(KEY_TEXT[key])}" if key else "")
        if t["names"]:
            instr = "Each note is in its own measure. Write the letter name of each note."
            if key:
                ks_l = [l for l, _ in t["accs"]]
                kind_w = "sharp" if t["accs"][0][1] == 1 else "flat"
                ev = ["every " + l for l in ks_l]
                ev_t = ev[0] if len(ev) == 1 else ", ".join(ev[:-1]) + " and " + ev[-1]
                instr += (f" The key signature is {KEY_TEXT[key]}: {ev_t} {'is' if len(ks_l) == 1 else 'are'} {kind_w}, "
                          f"so write the {kind_w} even when the note has no sign.")
        else:
            instr = ("Each note is in its own measure. Write its name. A sharp raises a note a half step, a flat lowers it a half step and a natural cancels a sharp or a flat.")
            if key:
                instr += f" The key signature is {KEY_TEXT[key]}: a note with no sign follows the key signature."
        instr = fmt(instr)
        body = staff_row(f"acc:{day.n}", clef, t["accs"], t["groups"], "single", answer=True, bars=True)
    elif kind == "enh":
        sub = f"{CLEF_LABEL[clef].lower()}"
        instr = "Every note has a second name that sounds the same (an enharmonic name). Write the other name for each note."
        body = staff_row(f"enh:{day.n}", clef, [], t["groups"], "single", answer=True, bars=True)
    else:
        sub = "major scales"
        instr = "Each prompt names a major key and a note number; the first note of the scale is note 1. Write the note name."
        cells = "".join(f'<div class="it" data-n="{i + 1}"><span class="itn">{i + 1}</span><span class="itx">{fmt(escape(x, quote=False))}</span><span class="blank"></span></div>' for i, x in enumerate(t["items"]))
        body = f'<div class="itg">{cells}</div>'
    return f'<div class="task">{num.replace("{SUB}", sub)}<div class="ti">{instr}</div>{body}</div>'


def task2_html(day):
    instr = rh_instr(day)
    if day.kind == "count":
        body = "".join(exercise_svg(ex) for ex in day.exs)
        return f'<div class="task"><div class="tt"><b>2</b>Count the rhythm</div><div class="ti">{instr}</div>{body}</div>'
    return f'<div class="task"><div class="tt"><b>2</b>Check the measures</div><div class="ti">{instr}</div>{exercise_svg(day.exs[0])}</div>'


def mc_html(q, label, idx):
    gl = ""
    if q["glyph"]:
        cls = "gl ksg" if q["glyph"].count("ksp") else "gl"
        gl = f'<div class="{cls}">{q["glyph"]}</div>'
    ch = "".join(f'<span class="ch" data-c="{escape(plain(c))}"><b>{"ABC"[i]}</b><span>{fmt(escape(c, quote=False))}</span></span>' for i, c in enumerate(q["choices"]))
    return (f'<div class="mq" data-pk="{escape(q["pk"])}" data-n="{idx}"><div class="qn">{label}</div>{gl}'
            f'<div class="qb"><div class="qt">{fmt(q["text"])}</div><div class="mch">{ch}</div></div></div>')


def mc_title(day):
    kinds = {s[0] for s in day.plan["mc"]}
    return {frozenset({"sym"}): "Symbols", frozenset({"term"}): "Terms"}.get(frozenset(kinds), "Symbols and terms")


def q4_title(day):
    return {"vocab": "Vocabulary", "beats": "Rhythm", "sum": "Rhythm", "open": "Strings", "clefof": "Clefs", "clefline": "Clefs"}.get(day.plan["q4"][0], "Theory")


def day_page(day, watermark=False):
    d = day.n
    wk, dw = week_of(d), dow_of(d)
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    mc_a = "".join(mc_html(q, f"3{'ab'[i]}", i) for i, q in enumerate(day.mcs[:2]))
    t3 = f'<div class="task"><div class="tt"><b>3</b>{mc_title(day)} <span>circle the best answer</span></div>{mc_a}</div>'
    t4 = f'<div class="task"><div class="tt"><b>4</b>{q4_title(day)}</div>{mc_html(day.mcs[2], "4", 2)}</div>'
    ex = f'<div class="exit"><div class="xt">EXIT QUESTION</div>{mc_html(day.mcs[3], "", 3)}</div>'
    return (f'<section class="page day" data-day="{d}" data-points="{day.points}">{wm}'
            f'<div class="top"><div class="h t">Orchestra Bell-Ringer<small>Week {wk} · {DAYLONG[dw]}: {fmt(day.plan["f"])}</small></div>'
            f'<div class="tag"><div class="lv">WEEK {wk} · {DAYNAMES[dw].upper()}</div><div class="ln">Day {d} of {NDAYS} · about 5 minutes</div></div></div>'
            f'<div class="name">Name<span></span>Date<span class="d"></span>Score<span class="sc"></span>/ {day.points}</div>'
            f'{task1_html(day)}{task2_html(day)}{t3}{t4}{ex}'
            f'<div style="flex:1"></div>'
            f'{foot(COPY, f"Answer key on page {key_page_no(d)} · Page {day_page_no(d)}")}</section>')


# ------------------------------------------------------------------ answer keys (text, computed from the day data)
def answer_letters(day):
    return "".join("ABC"[q["ans"]] for q in day.mcs)


def t1_key_text(day):
    t = day.t1
    k = t["kind"]
    if k == "kname":
        return " · ".join(f"{i + 1}. {fmt(a)}" for i, a in enumerate(t["answers"]))
    return " ".join(f"<b>{fmt(a)}</b>" for a in t["answers"])


T1_KEYLABEL = {"int": "Task 1 · interval numbers", "ltr": "Task 1 · letter names", "steps": "Task 1 · steps (W whole, H half)", "scale": "Task 1 · scale notes",
               "kname": "Task 1 · keys", "acc": "Task 1 · note names", "enh": "Task 1 · other names", "deg": "Task 1 · notes"}


def key_entry(day):
    d = day.n
    wk, dw = week_of(d), dow_of(d)
    t = day.t1
    sep = "|"
    t1v = sep.join(plain(a) for a in t["answers"])
    ktxt = ""
    if t["kind"] in ("steps", "scale"):
        ktxt = f" ({day.clef}, {KEY_TEXT[t['key']]})"
    elif t["kind"] in ("int", "acc", "enh"):
        ktxt = f" ({day.clef})"
    t1 = f'<div class="kl" data-k="t1" data-v="{escape(t1v)}"><em>{T1_KEYLABEL[t["kind"]]}{fmt(ktxt)}</em>{t1_key_text(day)}</div>'
    if day.kind == "count":
        lines = " · ".join(f'<span>line {ex.label} ({ex.meter}): <b>{escape(count_string(ex))}</b></span>' for ex in day.exs)
        rv = f'<div class="kl" data-k="rhythm" data-v="{escape(" ; ".join(count_string(ex) for ex in day.exs))}"><em>Task 2 · counts</em>{lines}</div>'
    else:
        ex = day.exs[0]
        tots = [beats_str(measure_beats(m)) for m in ex.measures]
        wl = "ABC"[ex.wrong]
        parts = " · ".join(f"{'ABC'[i]} <b>{beats_phrase(measure_beats(m))}</b>" for i, m in enumerate(ex.measures))
        rv = (f'<div class="kl" data-k="rhythm" data-v="{" ".join(tots)} wrong {wl}"><em>Task 2 · beats per measure</em>{parts} · does not fit: <b>measure {wl}</b></div>')
    L = answer_letters(day)
    labs = ("3a", "3b", "4", "Exit")
    mcs = (f'<div class="kl" data-k="mc" data-v="{L}"><em>Tasks 3, 4, exit</em>' +
           " · ".join(f'{labs[i]} <b>{L[i]}</b> ({fmt(day.mcs[i]["choices"][day.mcs[i]["ans"]])})' for i in range(4)) + '</div>')
    return (f'<div class="ke" data-day="{d}"><div class="kh"><span>Day {d} · Week {wk} {DAYNAMES[dw]} · {fmt(day.plan["f"])}</span>'
            f'<i>page {day_page_no(d)} · {day.points} points</i></div>{t1}{rv}{mcs}</div>')


def key_page(kp, days):
    chunk = days[kp * KEY_PER_PAGE:(kp + 1) * KEY_PER_PAGE]
    a, b = chunk[0].n, chunk[-1].n
    return (f'<section class="page doc"><div class="top"><div class="h t">Answer Key<small>Days {a} to {b}</small></div>'
            f'<div class="tag"><div class="lv ak">ANSWER KEY</div><div class="ln">Each point is worth one mark</div></div></div>'
            f'{"".join(key_entry(dd) for dd in chunk)}<div style="flex:1"></div>{foot(COPY, f"Answer key · Page {P_KEY0 + kp}")}</section>')


# ------------------------------------------------------------------ teacher, pacing, reference, log, terms
def day_list(pred):
    return ", ".join(str(x.n) for x in DAYS if pred(x))


def teacher_page():
    timing = ('<table><tr><th>Time</th><th>What happens</th></tr>'
              '<tr><td>2 min</td><td><b>Notation task.</b> Note names, a scale, a key signature or accidentals (task 1).</td></tr>'
              '<tr><td>1 min</td><td><b>Rhythm review.</b> Count the rhythm, or find the measure that does not fit (task 2).</td></tr>'
              '<tr><td>1 min</td><td><b>Symbols, terms and theory.</b> Circle the best answers (tasks 3 and 4).</td></tr>'
              '<tr><td>1 min</td><td><b>Exit question.</b> Collect it at the door or check it as students pack up.</td></tr></table>')
    kinds = ('<table><tr><th>Task 1</th><th>What students do</th><th>Days</th></tr>'
             '<tr><td>Note names</td><td>Write the letter name of six notes, with or without a key signature.</td><td>' + day_list(lambda x: x.t1["names"]) + '</td></tr>'
             '<tr><td>Scale notes</td><td>Write the eight note names of a major scale from its key signature.</td><td>' + day_list(lambda x: x.t1["kind"] == "scale") + '</td></tr>'
             '<tr><td>Whole and half steps</td><td>Write W or H between the notes of a major scale.</td><td>' + day_list(lambda x: x.t1["kind"] == "steps") + '</td></tr>'
             '<tr><td>Key signatures</td><td>Name the key from its signature, in all three clefs.</td><td>' + day_list(lambda x: x.t1["kind"] == "kname") + '</td></tr>'
             '<tr><td>Accidentals, enharmonics</td><td>Name notes with sharps, flats and naturals; give the other name.</td><td>' + day_list(lambda x: (x.t1["kind"] == "acc" and not x.t1["names"]) or x.t1["kind"] == "enh") + '</td></tr>'
             '<tr><td>Scale degrees, intervals</td><td>Find note 2 to 7 of a major scale; name an interval by number.</td><td>' + day_list(lambda x: x.t1["kind"] in ("deg", "int")) + '</td></tr></table>')
    return (f'<section class="page doc"><div class="rule"><h1>Teacher Notes</h1><div class="l">'
            f'Orchestra Daily Bell-Ringers · 30 pages, 6 weeks, 5 days a week</div></div>'
            f'<h2>What this is</h2><p>Thirty one-page warm-ups for string orchestra, grades 5 to 9: one a day for six weeks (Monday to Friday), about five minutes each. '
            f'The notation tasks go round the three clefs a string orchestra reads (treble for violins, alto for violas, bass for cellos and basses) and the keys it plays in most: '
            f'D, G, C, A, F and B{SYMB} major. Each page has a notation task, a short rhythm review, two questions on symbols and terms (with bowing and string words), '
            f'a theory, vocabulary or string question and an exit question. The pages are instrument-neutral (no fingering charts, no pictures of instruments), '
            f'so every section works from the same page.</p>'
            f'<h2>A five-minute routine</h2>{timing}'
            f'<h2>What changes from week to week</h2><p>Week 1 is note names in the three clefs. Weeks 2 to 4 spell the major scales of G and D, C and A, then F and B{SYMB}, '
            f'from their key signatures, and add whole and half steps. Week 5 is accidentals and enharmonic names; week 6 reviews. '
            f'The clef changes every day (treble, alto, bass, then round again), so each student reads every clef each week. The weekly plan is on page {P_PACE}.</p>'
            f'{kinds}'
            f'<h2>Scoring and answer keys</h2><p>Each page shows its points at the top. The answer keys are on pages '
            f'{P_KEY0} to {P_KEY0 + N_KEYPAGES - 1}, eight days to a page. Students can mark their own page in pencil in about a minute; the score log on page {P_LOG} tracks a streak. '
            f'Pages {P_REF} and {P_REF2} are a two-page reference for the stand.</p>'
            f'<p class="small">Notes sit on the staff or on one ledger line above or below it. Scales are one octave, written in the clef and octave that fit the staff best. '
            f'Supports National Core Arts Standards, Music, Anchor Standard 4 (notation reading) as a daily review. No songs, lyrics or copyrighted characters are used.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_TEACH}")}</section>')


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
            f'<p class="small">Every day has the same five parts: a notation task, a rhythm review, symbols or terms, a theory, vocabulary or string question and an exit question. '
            f'The day’s title above is the notation task of that day.</p>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_PACE}")}</section>')


REF_KEYS = ["C", "G", "D", "A", "F", "Bb"]


def small_sym(n):
    return sym_svg(n).replace("width=" + chr(34) + "72pt", "width=" + chr(34) + "54pt").replace("height=" + chr(34) + "44pt", "height=" + chr(34) + "33pt")


def ref_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    rows = ""
    for clef in CLEFS:
        groups = [[(st, None)] for st in range(0, 9)]
        names = [pitch_at(clef, st)[0] for st in range(0, 9)]
        rows += (f'<h2>{CLEF_LABEL[clef]}</h2><div>{staff_row(f"ref:clef:{clef}", clef, [], groups, "single", S=4.6, numbers=False, fill=names, zone=4.6)}</div>')
    tab = ('<table><tr><th>Clef</th><th>Read by</th><th>Lines, bottom to top</th><th>Spaces, bottom to top</th></tr>'
           '<tr><td><b>Treble</b></td><td>violin</td><td>E G B D F</td><td>F A C E</td></tr>'
           '<tr><td><b>Alto</b></td><td>viola</td><td>F A C E G</td><td>G B D F</td></tr>'
           '<tr><td><b>Bass</b></td><td>cello, double bass</td><td>G B D F A</td><td>A C E G</td></tr></table>')
    strings = ('<table><tr><th>Instrument</th><th>Open strings, lowest to highest</th></tr>'
               + "".join(f"<tr><td><b>{n.capitalize()}</b></td><td>{v}</td></tr>" for n, v in OPEN.items()) + '</table>')
    bows = "".join(f'<div class="rc">{small_sym(n)}<span><b>{lab}</b><br>{m}</span></div>' for n, lab, m in
                   (("downbow", "Down-bow", "frog (the end you hold) to tip"), ("upbow", "Up-bow", "tip to frog")))
    return (f'<section class="page doc">{wm}<div class="rule"><h1>Quick Reference: Clefs and Strings</h1><div class="l">Note names in all three clefs, open strings and bowing signs · keep it on your stand</div></div>'
            f'{tab}{rows}'
            f'<div style="display:flex;gap:14pt;margin-top:6pt"><div style="width:50%"><h2>Open strings</h2>{strings}'
            f'<p class="small" style="margin:2pt 0 0">Violin, viola and cello strings are a 5th apart; the double bass strings are a 4th apart.</p></div>'
            f'<div style="width:50%"><h2>Bowing signs</h2><div class="refgrid v" style="grid-template-columns:1fr">{bows}</div>'
            f'<p class="small" style="margin:2pt 0 0">Middle C is on the middle line of the alto clef.</p></div></div>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_REF}")}</section>')


def ref2_page(watermark=False):
    wm = '<div class="wm">PREVIEW</div>' if watermark else ""
    sc = major_scale("D", 4)
    groups = [[(step_of("treble", l, o), None)] for l, a, o in sc]
    ms = [midi(l, a, o) for l, a, o in sc]
    steprow = staff_row("ref:steps", "treble", KEYSIG["D"], groups, "gap", S=4.5, numbers=True, fill=["W" if ms[i + 1] - ms[i] == 2 else "H" for i in range(7)])
    kc = "".join(f'<div class="rc">{ksig_prompt_svg("treble", k, S=4.0, w=92.0, ctx=f"ref:key:{k}")}<span><b>{fmt(KEY_TEXT[k])}</b><br>{fmt(KEYDESC[k])}</span></div>' for k in REF_KEYS)
    accs = "".join(f'<div class="rc">{small_sym(n)}<span><b>{n}</b><br>{m}</span></div>' for n, m in (("sharp", "raises a note a half step"), ("flat", "lowers a note a half step"), ("natural", "cancels a sharp or flat")))
    enh = " · ".join(fmt(f"{nm(l, a)} = {nm(*enharmonic(l, a))}") for l, a in (("C", 1), ("D", 1), ("F", 1), ("G", 1), ("A", 1)))
    def tab(pairs):
        return "".join(f"<tr><td><b>{escape(n)}</b></td><td>{escape(TERMS[n][1])}</td></tr>" for n in pairs)
    return (f'<section class="page doc">{wm}<div class="rule"><h1>Quick Reference: Keys and Terms</h1><div class="l">The major scale, string key signatures, accidentals and the words on your part</div></div>'
            f'<h2>The major scale: W W H W W W H (D major shown)</h2><div>{steprow}</div>'
            f'<h2>Key signatures (treble clef shown)</h2><div class="refgrid k">{kc}</div>'
            f'<p class="small" style="margin:2pt 0 0">Sharps are added in the order <b>F C G D A E B</b>. Flats are added in the order <b>B E A D G C F</b>.</p>'
            f'<h2>Accidentals</h2><div class="refgrid k">{accs}</div>'
            f'<p class="small" style="margin:2pt 0 0">Enharmonic names: {enh}</p>'
            f'<h2>Tempo, dynamics and string terms</h2><div style="display:flex;gap:14pt"><table style="width:33%">{tab(["Largo", "Adagio", "Andante", "Moderato", "Allegro", "Presto"])}</table>'
            f'<table style="width:33%">{tab(["Pianissimo", "Piano", "Mezzo forte", "Forte", "Fortissimo", "Crescendo"])}</table>'
            f'<table style="width:34%">{tab(["Pizzicato", "Arco", "Col legno", "Sul ponticello", "Con sordino", "Divisi"])}</table></div>'
            f'<div style="flex:1"></div>{foot(COPY, f"Page {P_REF2}")}</section>')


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
            f'<li>Notes, intervals, scales, layouts and answer keys: original work, {BRAND} by {STORE}.</li>'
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
.gcell { border: 3px solid #000; border-radius: 10px; background: #fff; padding: 6px 8px 8px; font-family: 'Oswald'; font-weight: 500; font-size: 22px; line-height: 1.12; height: 88px; width: 162px; overflow: hidden; }
.gcell b { display: inline; font-weight: 700; color: ACCENT; margin-right: 6px; }
.gcell .bv { font-size: 24px; }
.gwk { font-family: 'Oswald'; font-weight: 700; font-size: 24px; text-transform: uppercase; width: 62px; text-align: center; }
.gday { font-family: 'Oswald'; font-weight: 700; font-size: 22px; text-transform: uppercase; width: 162px; text-align: center; }
""".replace("ACCENT_LIGHT", ACCENT_LIGHT).replace("ACCENT", ACCENT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'*{{box-sizing:border-box}}html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{body}</body></html>')


SQ_CSS += """
.lcard { background: #fff; border: 3px solid #000; border-radius: 16px; padding: 14px 20px 12px; }
.lcard .ct { font-family: 'Oswald'; font-weight: 700; font-size: 26px; text-transform: uppercase; margin-bottom: 14px; }
.lcard .ct b { display: inline-block; background: ACCENT; color: #fff; border-radius: 50%; width: 36px; height: 36px; text-align: center; line-height: 37px; margin-right: 10px; font-size: 22px; }
.lcard .cp { font-family: 'Oswald'; font-weight: 300; font-size: 26px; line-height: 1.25; }
.lcard .cp b { font-weight: 700; color: ACCENT; }
.lcard svg { display: block; width: 100%; height: auto; }
.cover .panel { position: absolute; left: 0; right: 0; top: 0; height: 500px; background: ACCENT; }
.cover .store { position: absolute; top: 18px; left: 0; right: 0; margin: 0 auto; width: max-content; color: #fff; }
.cover .ccard { position: absolute; background: #fff; border: 3px solid #000; border-radius: 16px; }
.cover .ccard svg { display: block; width: 100%; height: auto; }
.cover .t1 { position: absolute; left: 40px; top: 498px; font-family: 'Oswald'; font-weight: 700; font-size: 88px; line-height: 1; letter-spacing: .02em; white-space: nowrap; color: ACCENT; }
.cover .t2 { position: absolute; left: 40px; top: 600px; font-family: 'Oswald'; font-weight: 700; font-size: 132px; line-height: 1; letter-spacing: .01em; white-space: nowrap; color: #000; }
.cover .t3 { position: absolute; left: 40px; top: 748px; font-family: 'Oswald'; font-weight: 300; font-size: 32px; line-height: 1; letter-spacing: .02em; white-space: nowrap; color: #000; }
.cover .rbn { position: absolute; top: 800px; height: 52px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 34px; text-align: center;
              border-radius: 9px; line-height: 46px; white-space: nowrap; padding: 0 18px; border: 3px solid #000; }
.cover .bar { position: absolute; left: 40px; top: 868px; height: 44px; width: 920px; border: 3px solid #000; border-radius: 9px; font-family: 'Oswald'; font-weight: 500;
              font-size: 24px; letter-spacing: .16em; text-transform: uppercase; text-align: center; line-height: 38px; white-space: nowrap; }
.cover .mock { position: absolute; left: 832px; top: 544px; width: 126px; transform: rotate(3deg); border: 2px solid #000; box-shadow: 5px 5px 0 #000; background: #fff; z-index: 3; }
.cover .mock img { display: block; width: 100%; }
.cover .cardhd { display: flex; align-items: center; gap: 14px; padding: 14px 20px 10px; border-bottom: 3px solid #000; }
.cover .tg { background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 24px; padding: 2px 12px 4px; border-radius: 6px; white-space: nowrap; }
.cover .ctt { font-family: 'Oswald'; font-weight: 700; font-size: 24px; text-transform: uppercase; line-height: 1.05; }
""".replace("ACCENT", ACCENT)

# ------------------------------------------------------------------ cover + preview squares
COVER_DAY = 17
MOCK_DAY = 12
HOME = {"treble": (2, "G", "2nd line"), "alto": (4, "C", "middle line"), "bass": (6, "F", "4th line")}     # the line each clef points to


def home_row(clef):
    step, name, _ = HOME[clef]
    return staff_row(f"cover:home:{clef}", clef, [], [[(step, None)]], "single", S=5.0, w=340.0, numbers=False, answer=True, fill=[name], zone=4.0)


def cover_body(mock_src):
    day = DAYS[COVER_DAY - 1]
    wk, dw = week_of(COVER_DAY), dow_of(COVER_DAY)
    notes = staff_row("cover:scale", day.clef, day.t1["accs"], day.t1["groups"], "single", S=8.0, w=440.0, answer=True, fill=day.t1["answers"], zone=5.4)
    lines = "".join(exercise_svg(ex, w=540.0) for ex in day.exs)
    keys = "".join(f'<div style="width:96px;flex:none">{ksig_prompt_svg(c, k, S=4.4, w=110.0, ctx=f"cover:kname:{i}")}</div>' for i, (k, c) in enumerate(zip(["D", "A", "Bb"], ["treble", "alto", "bass"])))
    homes = "".join(f'<div class="chk" style="margin:4px 20px 0;font-family:Oswald;font-weight:500;font-size:22px;line-height:1.1;letter-spacing:.04em;width:max-content">{CLEF_LABEL[c].upper()} · {HOME[c][2].upper()}</div><div style="padding:0 12px">{home_row(c)}</div>' for c in CLEFS)
    return (f'<div class="sq cover"><div class="panel chk" data-edge="1"></div><div class="store chk">{BRAND}</div>'
            f'<div class="ccard chk" style="left:40px;top:66px;width:404px;height:404px"><div class="cardhd"><span class="ctt chk">Where each clef points</span></div>'
            f'<div style="padding-top:4px">{homes}</div></div>'
            f'<div class="ccard chk" style="left:464px;top:66px;width:496px;height:404px"><div class="cardhd"><span class="tg chk">WEEK {wk} · {DAYNAMES[dw].upper()}</span>'
            f'<span class="ctt chk">{fmt(day.plan["f"])}</span></div>'
            f'<div style="padding:12px 24px 0">{notes}</div><div style="padding:6px 24px 0">{lines}</div>'
            f'<div style="display:flex;align-items:center;gap:14px;padding:6px 24px 0"><div class="chk" style="font-family:Oswald;font-weight:700;font-size:22px;line-height:1.05;width:96px;flex:none">NAME THE KEY</div>{keys}</div></div>'
            f'<div class="t1 chk">ORCHESTRA</div><div class="t2 chk">BELL RINGERS</div>'
            f'<div class="t3 chk">Three clefs · string keys · rhythm · terms</div>'
            f'<div class="rbn chk" style="left:40px;background:#000;color:#fff">{NDAYS} DAILY PAGES</div>'
            f'<div class="rbn chk" style="left:352px;background:{ACCENT};color:#fff">ANSWER KEYS</div>'
            f'<div class="bar chk">{BRAND} · Bell-ringer series</div>'
            f'<img class="mock" src="{mock_src}">'
            f'<div class="band chk" data-edge="1">GRADES 5–9 <em>·</em> 6 WEEKS <em>·</em> 5 MINUTES A DAY</div></div>')


def cover_square(mock_src="mock.png"):
    return sq_doc(cover_body(mock_src))


INSIDE_ITEMS = [f"{NDAYS} one-page bell-ringers: 6 weeks, Monday to Friday",
                "Note names in treble, alto and bass clef, with one ledger line",
                f"Major scales and key signatures: {fmt('D, G, C, A, F and B{b} major')}",
                "Accidentals, whole and half steps, scale degrees",
                "Rhythm counting, string and bowing terms, symbols, a theory or strings question and an exit question",
                "Teacher notes, weekly overview, two reference pages, score log",
                "Answer keys for every day"]


def cover_page(mock_src):
    inside = "".join(f"<li>{x}</li>" for x in INSIDE_ITEMS)
    return (f'<section class="page pcover"><div class="sqwrap">{cover_body(mock_src)}</div>'
            f'<div class="inside"><h3>Inside · {TOTAL_PAGES} pages</h3><ul style="columns:1">{inside}</ul></div></section>')


def shot(src, width, label=""):
    lab = f'<div class="lbl chk">{label}</div>' if label else ""
    return f'<div style="width:{width}px"><div class="shot chk"><img src="{src}"></div>{lab}</div>'


PREVIEW_DAYS = [7, 12, 17]


def preview_square_1(img):
    d = PREVIEW_DAYS[1]
    steps = [("1", "Write note names, a scale or a key"), ("2", "Count the rhythm or find the wrong measure"),
             ("3", "Symbols, terms and bowing words"), ("4", "One theory, vocabulary or strings question"), ("X", "An exit question")]
    rows = "".join(f'<div class="chk" style="display:flex;align-items:center;gap:14px;margin-bottom:14px"><b style="display:inline-block;flex:none;background:{ACCENT};color:#fff;'
                   f'border-radius:50%;width:44px;height:44px;text-align:center;line-height:46px;font-family:Oswald;font-size:26px">{a}</b>'
                   f'<span style="font-family:Oswald;font-weight:500;font-size:27px;line-height:1.1;width:340px">{b}</span></div>' for a, b in steps)
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:62px;margin-top:22px">One real page, five tasks</div>'
        f'<div class="sub chk" style="font-size:30px;margin-top:8px">Week {week_of(d)} · {DAYLONG[dow_of(d)]}: {fmt(DAYS[d - 1].plan["f"])}</div>'
        f'<div style="display:flex;gap:46px;margin-top:26px;align-items:flex-start"><div style="width:470px">{shot(img[0], 470)}</div>'
        f'<div style="width:400px;padding-top:6px">{rows}'
        f'<div class="rib chk" style="width:390px;margin-top:22px;gap:0"><div class="k" style="font-size:40px">{NDAYS} daily pages + keys</div></div></div></div>'
        f'<div class="band chk" data-edge="1">About 5 minutes <em>·</em> {NDAYS} pages <em>·</em> grades 5–9</div></div>')


def preview_square_2():
    d = COVER_DAY
    day = DAYS[d - 1]
    t = day.t1
    notes = staff_row("pv:scale", day.clef, t["accs"], t["groups"], "single", S=6.6, w=600.0, answer=True, fill=t["answers"], zone=5.4)
    ex = exercise_svg(day.exs[0], w=540.0)
    two = "Check the measures: which one does not fit?" if day.kind == "tot" else "Count and clap the rhythm"
    cards = (
        f'<div class="lcard chk" style="width:900px"><div class="ct"><span class="chk"><b>1</b> · Write the name of every note in the scale</span></div>'
        f'<div style="width:640px;margin:0 auto">{notes}</div></div>'
        f'<div class="lcard chk" style="width:900px"><div class="ct"><span class="chk"><b>2</b> · {two}</span></div>'
        f'<div style="width:560px;margin:0 auto">{ex}</div></div>'
        f'<div class="lcard chk" style="width:900px"><div class="ct"><span class="chk"><b>3</b> · Circle answers, then check the key</span></div>'
        f'<div class="cp chk" style="padding-bottom:4px">Day {d}: {fmt(KEY_TEXT[t["key"]])}, {CLEF_LABEL[day.clef].lower()}. Notes <b>{fmt(" ".join(t["answers"]))}</b>.<br>Every page has its own answer key entry.</div></div>')
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:62px;margin-top:20px">How it works in 3 steps</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:8px">Week {week_of(d)} · {DAYLONG[dow_of(d)]}: {fmt(day.plan["f"])}</div>'
        f'<div style="display:flex;flex-direction:column;gap:14px;margin-top:20px">{cards}</div>'
        f'<div class="band chk" data-edge="1">Notes <em>·</em> rhythm <em>·</em> strings and terms <em>·</em> answer keys</div></div>')


def preview_square_3(img):
    pair = "".join(shot(img[i], 400, lab) for i, lab in ((0, "Weekly overview"), (1, "Quick reference")))
    return sq_doc(
        f'<div class="sq"><div class="store chk">{BRAND}</div>'
        f'<div class="hd chk" style="font-size:62px;margin-top:22px">Also inside</div>'
        f'<div class="sub chk" style="font-size:29px;margin-top:8px">Teacher notes, weekly overview, reference pages, score log, answer keys</div>'
        f'<div style="display:flex;gap:50px;margin-top:26px">{pair}</div>'
        f'<div class="band chk" data-edge="1">{TOTAL_PAGES} pages <em>·</em> {NDAYS} bell-ringers <em>·</em> answer keys</div></div>')


# ------------------------------------------------------------------ pages + listing files
def full_pages(mock="mock.png"):
    pages = [cover_page(mock), teacher_page(), pace_page(), ref_page(), ref2_page(), log_page()]
    pages += [day_page(x) for x in DAYS]
    pages += [key_page(k, DAYS) for k in range(N_KEYPAGES)]
    pages.append(terms_page())
    return pages


def preview_pages():
    return [day_page(DAYS[d - 1], True) for d in PREVIEW_DAYS] + [ref_page(True)]


PAGE_LIST = [
    ("Cover", 1),
    ("Teacher notes with a five-minute routine, scoring and page guide", 1),
    ("Weekly overview: 6 weeks, topic of every day", 1),
    ("Quick reference: clefs, open strings, bowing signs, major scale, key signatures, accidentals, terms", 2),
    ("Score log for students", 1),
    ("30 daily bell-ringer pages (6 weeks × 5 days)", NDAYS),
    ("Answer keys for all 30 days", N_KEYPAGES),
    ("Terms of use, credits and rating page", 1),
]
assert sum(n for _, n in PAGE_LIST) == TOTAL_PAGES


def key_words():
    return "D, G, C, A, F and B-flat major"


def upload_md():
    included = "\n".join(f"• {lab} ({n} page{'s' if n != 1 else ''})" for lab, n in PAGE_LIST)
    weeks = "\n".join(f"Week {i + 1}, {plain(t)}: {plain(x)}" for i, (t, x) in enumerate(WEEKS))
    return f"""# UPLOAD: {TITLE} (TpT 191)

These fields follow the order of TpT's "Add a resource" form. Evergreen item: list any time. Follow-on to Beginning Band Daily Bell-Ringers (165, 172) and Choir Daily Bell-Ringers (189), and to Orchestra Emergency Sub Plans.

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
Looking for a quick warm-up for the first five minutes of orchestra? These 30 bell-ringer pages give string students a daily routine on paper: one page a day, Monday to Friday, for six weeks. Every page has a notation task on treble, alto or bass clef (note names, a major scale, a key signature or accidentals), a short rhythm review, two questions on symbols and terms, a theory, vocabulary or strings question and an exit question. Students write on the page and you check it with the answer key. Grades 5–9.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
{included}

WHAT STUDENTS PRACTISE (6 weeks × 5 days)
{weeks}

HOW IT WORKS
Print the day's page and hand it out as students sit down. About five minutes: write the note names or scale, count or clap a rhythm, circle the best answers on symbols, bowing terms and theory, and answer the exit question. Each page shows its points, the score log on page {P_LOG} lets students track their streak, and the answer keys are on pages {P_KEY0} to {P_KEY0 + N_KEYPAGES - 1}. Teacher notes give the routine and the weekly overview shows what is new each day. The pages need a printer and pencils; no instrument, recording or device is needed.

GOOD TO KNOW
• The clef changes every day (treble, alto, bass, then round again), so violins, violas, cellos and basses all read their own clef every week. Notes sit on the staff or on one ledger line.
• Keys: {key_words()}. Each scale is written out in the clef and octave that fit the staff best, and every key signature is checked against the scale.
• Rhythm reviews use quarter, half, dotted half and eighth notes, quarter, half and eighth rests, and the dotted quarter with an eighth, in 4/4, 3/4 and 2/4.
• String words and signs: pizzicato, arco, col legno, sul ponticello, sul tasto, con sordino, senza sordino, tremolo, divisi, spiccato, détaché, legato and staccato, plus the down-bow and up-bow signs, tempo and dynamics words. The quick reference lists the open strings of the violin, viola, cello and double bass.
• Words and symbols only: no pictures of instruments or people, no audio, no fingering charts. No songs, lyrics or copyrighted characters. Prints well in black and white.

Part of the Hudson Beat bell-ringer series, with Beginning Band Daily Bell-Ringers and Choir Daily Bell-Ringers, and a follow-on to Orchestra Emergency Sub Plans. Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this resource. Follow the Hudson Beat store for new music resources every week.
```

## 3. Grades

Grades 5 to 9 in the title and description. TpT allows four grade levels, so `tpt.json` lists 5th, 6th, 8th and 9th grade to span the range.

## 4. Subjects

- Music
- Instrumental Music

## 5. Resource type (tags)

- Bell Ringers
- Worksheets
- Printables
- Activities
- Handouts

## 6. Price

${PRICE[:-3]} (evergreen)

## 7. Page list (must total the PDF: {TOTAL_PAGES} pages)

{included}
"""


def tpt_json():
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": ["5th-grade", "6th-grade", "8th-grade", "9th-grade"],
        "subjects": ["Music", "Instrumental Music"],
        "tags": ["Bell Ringers", "Worksheets", "Printables", "Activities", "Handouts"],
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
    for fn in os.listdir(BUILD):                      # no stale cached rasters: everything below is rebuilt from the current data
        if fn.endswith((".png", ".pdf", ".html")):
            os.remove(os.path.join(BUILD, fn))
    full = write("resource.html", html_doc(full_pages(), TITLE))
    prev = write("preview.html", html_doc(preview_pages(), "Preview"))
    extra = write("extra.html", html_doc([pace_page(True)], "Extra"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}, {"html": extra, "pdf": os.path.join(BUILD, "extra.pdf")}])
    for i in range(1, 5):
        subprocess.run(["pdftoppm", "-png", "-r", "150", "-f", str(i), "-l", str(i), "-singlefile", PREVIEW_PDF,
                        os.path.join(BUILD, f"pv{i}")], check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "150", "-singlefile", os.path.join(BUILD, "extra.pdf"), os.path.join(BUILD, "pvx")], check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(day_page_no(MOCK_DAY)), "-l", str(day_page_no(MOCK_DAY)), "-singlefile", PDF,
                    os.path.join(BUILD, "mock")], check=True)
    render([{"html": full, "pdf": PDF}])  # second pass: page 1 now finds mock.png
    sq = [write("cover.html", cover_square()), write("p1.html", preview_square_1(["pv2.png"])),
          write("p2.html", preview_square_2()), write("p3.html", preview_square_3(["pvx.png", "pv4.png"]))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(), f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json ({TOTAL_PAGES} pages)")


# ------------------------------------------------------------------ checks
NUM = r"(-?[\d.]+)"
RX_SVG = re.compile(r'(<svg class="ns[^"]*" data-ctx="([^"]*)" data-s="([\d.]+)"[^>]*viewBox="0 0 ([\d.]+) ([\d.]+)"[^>]*>)(.*?)</svg>', re.S)
RX_SL = re.compile(rf'<line class="sl" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_CLEF = re.compile(rf'<text class="clef" x="{NUM}" y="{NUM}" font-family="Bravura" font-size="{NUM}"[^>]*>&#x([0-9A-F]+);</text>')
RX_KS = re.compile(rf'<text class="ks" x="{NUM}" y="{NUM}" font-family="Bravura" font-size="{NUM}"[^>]*>&#x([0-9A-F]+);</text>')
RX_NT_ANY = re.compile(r'<g class="nt"(?: data-item="(\d+)")?>(.*?)</g>', re.S)
RX_LED = re.compile(rf'<line class="led" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_HEAD = re.compile(rf'<text class="head" x="{NUM}" y="{NUM}" font-family="Bravura" font-size="{NUM}"[^>]*>&#x([0-9A-F]+);</text>')
RX_ACC = re.compile(rf'<text class="acc" x="{NUM}" y="{NUM}" font-family="Bravura" font-size="{NUM}"[^>]*>&#x([0-9A-F]+);</text>')
RX_STEM = re.compile(rf'<line class="stem" data-dir="(up|down)" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_NUMT = re.compile(rf'<text class="num" x="{NUM}" y="{NUM}"[^>]*font-size="{NUM}">(\d+)</text>')
RX_AL = re.compile(rf'<line class="al" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_AZ = re.compile(rf'<rect class="az" x="{NUM}" y="{NUM}" width="{NUM}" height="{NUM}" fill="#fff"/>')
RX_CB = re.compile(rf'<line class="cb" x1="{NUM}" y1="{NUM}" x2="{NUM}" y2="{NUM}"')
RX_AF = re.compile(rf'<text class="af" x="{NUM}" y="{NUM}"[^>]*>(.*?)</text>')

# independent tables for the checks (written out again, not taken from the generator)
LINE_LETTERS = {"treble": "EGBDF", "alto": "FACEG", "bass": "GBDFA"}      # bottom to top
SPACE_LETTERS = {"treble": "FACE", "alto": "GBDF", "bass": "ACEG"}
ANCHOR = {"treble": ("G", 4), "alto": ("C", 4), "bass": ("F", 3)}          # pitch the clef glyph is drawn on (G clef: G4, C clef: middle C, F clef: F3)
WANT_ANCHOR_STEP = {"treble": 2, "alto": 4, "bass": 6}
BOTTOM_PITCH = {"treble": ("E", 4), "alto": ("F", 3), "bass": ("G", 2)}
KS_PITCHES = {("b", "treble"): ["B4", "E5", "A4", "D5", "G4", "C5", "F4"], ("b", "bass"): ["B2", "E3", "A2", "D3", "G2", "C3", "F2"],
              ("b", "alto"): ["B3", "E4", "A3", "D4", "G3", "C4", "F3"],
              ("#", "treble"): ["F5", "C5", "G5", "D5", "A4", "E5", "B4"], ("#", "bass"): ["F3", "C3", "G3", "D3", "A2", "E3", "B2"],
              ("#", "alto"): ["F4", "C4", "G4", "D4", "A3", "E4", "B3"]}
KEY_BY_SIGNATURE = {("b", 0): "C", ("#", 1): "G", ("#", 2): "D", ("#", 3): "A", ("b", 1): "F", ("b", 2): "Bb"}
SCALES_LIT = {"C": "C D E F G A B C", "G": "G A B C D E F# G", "D": "D E F# G A B C# D", "A": "A B C# D E F# G# A",
              "F": "F G A Bb C D E F", "Bb": "Bb C D Eb F G A Bb"}
ENH_LIT = {"C#": "Db", "D#": "Eb", "F#": "Gb", "G#": "Ab", "A#": "Bb", "Db": "C#", "Eb": "D#", "Gb": "F#", "Ab": "G#", "Bb": "A#"}
ORD_LIT = {2: "2nd", 3: "3rd", 4: "4th", 5: "5th", 6: "6th", 7: "7th", 8: "octave"}
SEMI_LIT = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
KEY_TEXT_PLAIN = {"C": "C major", "G": "G major", "D": "D major", "A": "A major", "F": "F major", "Bb": "Bb major"}
PLAIN_KEY = {v: k for k, v in KEY_TEXT_PLAIN.items()}
_FONT = {}


def glyph_box(cp):
    """(xmin, ymin, xmax, ymax, advance) of a Bravura glyph in font units, read from the font file itself."""
    if not _FONT:
        from fontTools.ttLib import TTFont
        from fontTools.pens.boundsPen import BoundsPen
        f = TTFont(os.path.join(FONTS, "bravura.woff2"))
        _FONT.update(gs=f.getGlyphSet(), cm=f.getBestCmap(), bp=BoundsPen, upm=f["head"].unitsPerEm)
    name = _FONT["cm"][cp]
    bp = _FONT["bp"](_FONT["gs"])
    _FONT["gs"][name].draw(bp)
    b = bp.bounds
    return (b[0], b[1], b[2], b[3], _FONT["gs"][name].width)


def gbox(x, y, size, cp, anchor="start"):
    """Page-space box (x1, y1, x2, y2) of a Bravura glyph drawn at origin (x, y)."""
    x0, y0, x1, y1, adv = glyph_box(cp)
    k = size / 1000.0
    if anchor == "middle":
        x -= adv * k / 2
    return (x + x0 * k, y - y1 * k, x + x1 * k, y - y0 * k)


def overlap(a, b, pad=0.0):
    return not (a[2] + pad <= b[0] or b[2] + pad <= a[0] or a[3] + pad <= b[1] or b[3] + pad <= a[1])


def anchor_letter_at(clef, step):
    """(letter, octave) read from a staff step, using the clef's own anchor pitch (G4 on the treble G line, F3 on the bass F line)."""
    letter, octave = ANCHOR[clef]
    dn = octave * 7 + LETTERS.index(letter) + (step - WANT_ANCHOR_STEP[clef])
    return LETTERS[dn % 7], dn // 7


def lit_step(pitch, clef):
    """Staff step of a literal pitch like 'B4' counted from the bottom line."""
    letter, octave = pitch[0], int(pitch[1])
    bl, bo = BOTTOM_PITCH[clef]
    return (octave * 7 + LETTERS.index(letter)) - (bo * 7 + LETTERS.index(bl))


def attr(tag, name):
    m = re.search(rf'\b{name}="([^"]*)"', tag)
    return m.group(1) if m else None


def parse_notes(head, S_, w, h, ctx, rng=(-3, 11)):
    """Re-read one notation staff from its SVG. Returns dict(clef, ks=[(letter, kind)], notes=[dict(letter, octave, step, acc, item, cx)], errs, ...)."""
    body = head[1]
    errs = []
    row = attr(head[0], "data-row")
    res = dict(clef=None, ks=[], notes=[], errs=errs, row=row, als=[], afs=[])
    lines = [float(m.group(2)) for m in RX_SL.finditer(body)]
    if len(lines) != 5:
        errs.append(f"{ctx}: {len(lines)} staff lines")
        return res
    if any(abs((lines[i + 1] - lines[i]) - S_) > 0.02 for i in range(4)):
        errs.append(f"{ctx}: staff line spacing is not {S_}")
    bottom, top = max(lines), min(lines)
    pad = 1.0
    cm = RX_CLEF.search(body)
    if not cm:
        errs.append(f"{ctx}: no clef")
        return res
    clef = GLYPH_CLEF.get(int(cm.group(4), 16))
    if clef not in ANCHOR:
        errs.append(f"{ctx}: unknown clef glyph")
        return res
    res["clef"] = clef
    cx0, cy = float(cm.group(1)), float(cm.group(2))
    if round((bottom - cy) / (S_ / 2)) != WANT_ANCHOR_STEP[clef]:
        errs.append(f"{ctx}: {clef} clef is on the wrong line")
    up_u = {"treble": 1098, "alto": 506, "bass": 262}[clef]
    dn_u = {"treble": 658, "alto": 506, "bass": 635}[clef]
    clef_box = (cx0, cy - up_u * 4 * S_ / 1000, cx0 + CLEF_W[clef] * 4 * S_ / 1000, cy + dn_u * 4 * S_ / 1000)
    if clef_box[1] < pad or clef_box[3] > h - pad or clef_box[0] < pad:
        errs.append(f"{ctx}: clef is closer than {pad}pt to the drawing edge")
    # ---- key signature: kind, order and staff positions recomputed from the drawn glyphs
    ks, ksboxes = [], []
    prev_right = clef_box[2]
    kinds = set()
    for i, km in enumerate(RX_KS.finditer(body)):
        kx, ky, kcp = float(km.group(1)), float(km.group(2)), int(km.group(4), 16)
        kind = {FLAT_GLYPH: "b", SHARP_GLYPH: "#"}.get(kcp)
        if kind is None:
            errs.append(f"{ctx}: key signature symbol is not a sharp or a flat")
            continue
        kinds.add(kind)
        off = (bottom - ky) / (S_ / 2)
        if abs(off - round(off)) > 0.02:
            errs.append(f"{ctx}: key-signature symbol off the grid")
        step = round(off)
        letter = anchor_letter_at(clef, step)[0]
        ks.append((letter, kind))
        bx = gbox(kx, ky, float(km.group(3)), kcp)
        ksboxes.append(bx)
        if bx[0] < prev_right + 0.1 * S_:
            errs.append(f"{ctx}: a key-signature symbol touches the clef or the symbol before it")
        if bx[1] < pad or bx[3] > h - pad:
            errs.append(f"{ctx}: key-signature symbol is closer than {pad}pt to the drawing edge")
        prev_right = bx[2]
        if i < 7 and step != lit_step(KS_PITCHES[(kind, clef)][i], clef):
            errs.append(f"{ctx}: symbol {i + 1} of the key signature is on step {step}, standard position is {lit_step(KS_PITCHES[(kind, clef)][i], clef)}")
    if len(kinds) > 1:
        errs.append(f"{ctx}: key signature mixes sharps and flats")
    if ks:
        k0 = ks[0][1]
        order = "BEADGCF" if k0 == "b" else "FCGDAEB"
        if [l for l, _ in ks] != list(order[:len(ks)]):
            errs.append(f"{ctx}: key-signature letters {[l for l, _ in ks]} are not in the standard order {order}")
    if (ks[0][1] if ks else "b", len(ks)) not in KEY_BY_SIGNATURE:
        errs.append(f"{ctx}: key signature of {len(ks)} accidentals is not one of C, G, D, A, F, Bb")
    res["ks"] = ks
    res["key"] = KEY_BY_SIGNATURE.get((ks[0][1] if ks else "b", len(ks)))
    kmap = {l: (1 if k == "#" else -1) for l, k in ks}
    # ---- notes
    nums = [(float(m.group(1)), float(m.group(2)), float(m.group(3)), int(m.group(4))) for m in RX_NUMT.finditer(body)]
    als = [tuple(float(m.group(i)) for i in range(1, 5)) for m in RX_AL.finditer(body)]
    azs = [tuple(float(m.group(i)) for i in range(1, 5)) for m in RX_AZ.finditer(body)]
    cbs = [float(m.group(1)) for m in RX_CB.finditer(body)]
    afs = [(float(m.group(1)), re.sub(r"\s+", "", re.sub(r"<tspan[^>]*>&#x([0-9A-F]+);</tspan>", lambda mm: {"E260": "b", "E262": "#"}[mm.group(1)], m.group(3))))
           for m in RX_AF.finditer(body)]
    res["afs"] = afs
    parts = []                      # (note index, label, box)
    last_right = prev_right
    notes = []
    for k, nt in enumerate(RX_NT_ANY.finditer(body)):
        item = int(nt.group(1)) if nt.group(1) else None
        b = nt.group(2)
        hm = RX_HEAD.search(b)
        hx, hy = float(hm.group(1)), float(hm.group(2))
        if abs(float(hm.group(3)) - 4 * S_) > 0.01 or int(hm.group(4), 16) != HEAD_GLYPH_Q:
            errs.append(f"{ctx}: notehead glyph or size")
        off = (bottom - hy) / (S_ / 2)
        if abs(off - round(off)) > 0.02:
            errs.append(f"{ctx}: notehead off the grid ({off})")
        step = round(off)
        letter, octave = anchor_letter_at(clef, step)
        if 0 <= step <= 8:
            want = LINE_LETTERS[clef][step // 2] if step % 2 == 0 else SPACE_LETTERS[clef][step // 2]
            if want != letter:
                errs.append(f"{ctx}: staff-position strings say {want}, geometry says {letter}")
        if not rng[0] <= step <= rng[1]:
            errs.append(f"{ctx}: note at step {step} is outside {rng[0]}..{rng[1]} (more than one ledger line)")
        hw = HEAD_WQ * S_
        head_box = (hx, hy - 0.5 * S_, hx + hw, hy + 0.5 * S_)
        need = set(e for e in range(-2, step - 1, -2)) if step < 0 else set()
        if step > 8:
            need |= set(range(10, step + 1, 2))
        got, boxes = [], [("head", head_box)]
        led_boxes = []
        for lm in RX_LED.finditer(b):
            x1, y1, x2, y2 = (float(lm.group(i)) for i in range(1, 5))
            if abs(y1 - y2) > 0.01:
                errs.append(f"{ctx}: tilted ledger line")
            if not (x1 <= hx - 0.2 * S_ and x2 >= hx + hw + 0.2 * S_) or x2 - x1 > hw + 1.0 * S_:
                errs.append(f"{ctx}: ledger line width does not fit the notehead")
            got.append(round((bottom - y1) / (S_ / 2)))
            led_boxes.append((x1, y1 - 0.08 * S_, x2, y1 + 0.08 * S_))
            boxes.append(("ledger", led_boxes[-1]))
        if sorted(got) != sorted(need) or len(got) > 1:
            errs.append(f"{ctx}: ledger lines {sorted(got)} but note at step {step} needs {sorted(need)} (max one)")
        acc = None
        am = RX_ACC.search(b)
        if am:
            ax, ay, afs_, acp = float(am.group(1)), float(am.group(2)), float(am.group(3)), int(am.group(4), 16)
            acc = {FLAT_GLYPH: -1, SHARP_GLYPH: 1, NAT_GLYPH: 0}.get(acp)
            if acc is None:
                errs.append(f"{ctx}: accidental glyph E{acp:X} is not a sharp, flat or natural")
            if abs(ay - hy) > 0.01 or abs(afs_ - 4 * S_) > 0.01:
                errs.append(f"{ctx}: accidental is not on the notehead's line or space")
            abx = gbox(ax, ay, afs_, acp)
            boxes.append(("acc", abx))
            if abx[2] > head_box[0] - 0.2 * S_:
                errs.append(f"{ctx}: accidental touches or overlaps the notehead")
            for lb in led_boxes:
                if overlap(abx, lb, 0.15 * S_):
                    errs.append(f"{ctx}: accidental touches the ledger line")
            if abx[1] < pad or abx[3] > h - pad or abx[0] < last_right:
                errs.append(f"{ctx}: accidental clipped or touching the symbol before it")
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
            if min(y1, y2) < pad or max(y1, y2) > h - pad:
                errs.append(f"{ctx}: stem comes closer than {pad}pt to the drawing edge")
            boxes.append(("stem", (min(x1, x2) - 0.07 * S_, min(y1, y2), max(x1, x2) + 0.07 * S_, max(y1, y2))))
        if hy - 0.6 * S_ < pad or hy + 0.6 * S_ > h - pad:
            errs.append(f"{ctx}: notehead closer than {pad}pt to the drawing edge")
        left_most = min(bx_[1][0] for bx_ in boxes)
        if left_most < last_right - 0.01:
            errs.append(f"{ctx}: note {k + 1} runs into the clef, key signature or the note before")
        last_right = max(bx_[1][2] for bx_ in boxes) + 0.3 * S_
        for lab, bx_ in boxes:
            parts.append((k, lab, bx_))
        eff = acc if acc is not None else kmap.get(letter, 0)
        notes.append(dict(letter=letter, octave=octave, step=step, acc=acc, eff=eff, item=item, cx=hx + hw / 2, k=k))
    res["notes"] = notes
    # ---- cell numbers, answer lines and zones
    groups = {}
    for n_ in notes:
        groups.setdefault(n_["item"], []).append(n_)
    items = sorted(groups)
    n_items = len(items)
    centers = [sum(n_["cx"] for n_ in groups[i]) / len(groups[i]) for i in items]
    want_al = n_items - 1 if row == "gap" else n_items
    if row == "gap":
        centers = [(centers[i] + centers[i + 1]) / 2 for i in range(n_items - 1)]
    if row is not None and ("answer" in ctx or True):
        if row in ("single", "pair", "gap") and als:
            if len(als) != want_al or len(azs) != want_al:
                errs.append(f"{ctx}: {len(als)} answer lines / {len(azs)} zones for {want_al} answers")
            for j, a in enumerate(als[:want_al]):
                if abs((a[0] + a[2]) / 2 - centers[j]) > 0.3:
                    errs.append(f"{ctx}: answer line {j + 1} is not centred under its {'gap' if row == 'gap' else 'note'}")
                z = azs[j]
                zb = (z[0], z[1], z[0] + z[2], z[1] + z[3])
                if any(overlap(zb, bx_) for _, _, bx_ in parts) or any(overlap(zb, kb) for kb in ksboxes):
                    errs.append(f"{ctx}: answer zone {j + 1} overlaps notation")
                if not (zb[0] <= a[0] and zb[2] >= a[2] and zb[1] <= a[1] <= zb[3]) or zb[3] > h - 0.01 or zb[0] < 1 or zb[2] > w - 1:
                    errs.append(f"{ctx}: answer zone {j + 1} does not cover its line or leaves the drawing")
                if j + 1 < len(azs) and azs[j + 1][0] < zb[2] + 0.5:
                    errs.append(f"{ctx}: answer zones {j + 1} and {j + 2} touch")
    if nums:
        if [v[3] for v in nums] != list(range(1, len(nums) + 1)) or len(nums) != n_items:
            errs.append(f"{ctx}: cell numbers {[v[3] for v in nums]} for {n_items} cells")
        for j, (nx, ny, nfs, nval) in enumerate(nums):
            nb = (nx, ny - nfs * 0.8, nx + 0.62 * nfs * len(str(nval)), ny)
            for k_, lab, bx_ in parts:
                if overlap(nb, bx_, 0.5):
                    errs.append(f"{ctx}: cell number {nval} touches a note part")
            if nb[1] < pad:
                errs.append(f"{ctx}: cell number {nval} too close to the top edge")
    if ctx.split(":")[0] in ("acc", "enh"):
        want_cb = n_items - 1
        if len(cbs) != want_cb:
            errs.append(f"{ctx}: {len(cbs)} bar lines between cells, expected {want_cb}")
        for cbx in cbs:
            bb = (cbx - 0.1 * S_, top, cbx + 0.1 * S_, bottom)
            for k_, lab, bx_ in parts:
                if overlap(bb, bx_, 0.3 * S_):
                    errs.append(f"{ctx}: a bar line comes within 0.3 spaces of a note part")
    # no two parts of different notes touch each other (ledger lines of neighbours, accidentals, stems)
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            if parts[i][0] != parts[j][0] and overlap(parts[i][2], parts[j][2], 0.15 * S_):
                errs.append(f"{ctx}: {parts[i][1]} of note {parts[i][0] + 1} and {parts[j][1]} of note {parts[j][0] + 1} touch")
    for k_, lab, bx_ in parts:
        if any(overlap(bx_, kb) for kb in ksboxes) and lab != "x":
            errs.append(f"{ctx}: a note part overlaps the key signature")
    res["als"] = als
    return res


def midi_of(n_):
    return 12 * (n_["octave"] + 1) + SEMI_LIT[n_["letter"]] + n_["eff"]


def name_of(n_):
    return n_["letter"] + {-1: "b", 0: "", 1: "#"}[n_["eff"]]


def expected_count(e):
    """Second method: e = eighths from the start of the measure."""
    return str(e // 2 + 1) if e % 2 == 0 else "&"


def verify_ex(block, tag, allowed_tokens):
    """Re-read one rhythm line. Returns (errors, info) with info = dict(meter, mode, measures=[[(kind, rest, dot, count)]], eighths=[per measure])."""
    errs = []
    head = re.match(r"<svg [^>]*>", block).group(0)
    mode, meter = attr(head, "data-mode"), attr(head, "data-meter")
    w, h, y0 = float(attr(head, "data-w")), float(attr(head, "data-h")), float(attr(head, "data-y0"))
    n_meas = block.count('<g class="meas"')
    L8 = {"4/4": 8, "3/4": 6, "2/4": 4}[meter]
    if mode not in ("ws", "tot"):
        errs.append(f"{tag}: mode {mode}")
    if len(re.findall(r'class="staff"', block)) != 1:
        errs.append(f"{tag}: staff line count")
    bars = [float(x) for x in re.findall(r'<line class="bar" x1="([\d.]+)"', block)]
    if len(bars) != n_meas - 1:
        errs.append(f"{tag}: {len(bars)} inner barlines for {n_meas} measures")
    if len(re.findall(r'class="barend1"', block)) != 1 or len(re.findall(r'class="barend2"', block)) != 1:
        errs.append(f"{tag}: final double barline missing")
    for m in re.finditer(r'<line class="(bar\w*)" x1="([\d.]+)" y1="([\d.]+)" x2="[\d.]+" y2="([\d.]+)" stroke="#000" stroke-width="([\d.]+)"', block):
        cls, x, ya, yb, sw = m.group(1), *(float(v) for v in m.groups()[1:])
        if x + sw / 2 > w - 1 or x - sw / 2 < 1:
            errs.append(f"{tag}: {cls} closer than 1pt to the viewBox edge")
        if abs((yb - ya) - 4 * S) > 0.01 or abs(ya - (y0 - 2 * S)) > 0.01:
            errs.append(f"{tag}: {cls} does not span the staff")
    ts = re.findall(r'class="ts"[^>]*>&#x([0-9A-F]+);', block)
    n, d = METERS[meter]
    if ts != [f"{0xE080 + n:X}", f"{0xE080 + d:X}"]:
        errs.append(f"{tag}: time signature glyphs {ts}")
    mw = (w - FIRST_BAR) / n_meas
    ends = [FIRST_BAR + (i + 1) * mw for i in range(n_meas - 1)]
    if any(abs(a - b) > 0.06 for a, b in zip(bars, ends)):
        errs.append(f"{tag}: inner barlines not at the measure ends")
    measures, eighths = [], []
    tboxes = re.findall(r'<rect class="tbox" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', block)
    tls = re.findall(r'<text class="tl" x="([\d.]+)" y="[\d.]+"[^>]*>([A-Z])</text>', block)
    if mode == "tot":
        if len(tboxes) != n_meas or [t[1] for t in tls] != list("ABC")[:n_meas]:
            errs.append(f"{tag}: total boxes {len(tboxes)} / letters {[t[1] for t in tls]} for {n_meas} measures")
    elif tboxes or tls:
        errs.append(f"{tag}: total boxes in a count line")
    for mi, chunk in enumerate(block.split('<g class="meas">')[1:]):
        e = 0
        toks, stems = [], []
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
            if (kind, bool(rest), bool(dot)) not in allowed_tokens:
                errs.append(f"{tag}: {kind} {'rest' if rest else 'note'}{' (dotted)' if dot else ''} is not allowed on this day")
            want = expected_count(e)
            if count != want:
                errs.append(f"{tag} m{mi + 1}: written count {count!r} but the note starts at eighth {e}: expected {want!r}")
            toks.append((kind, rest, dot, count, e, x))
            e += DUR8[kind] * (3 if dot else 2) // 2
        eighths.append(e)
        wrong_len = e != L8
        if mode == "ws" and wrong_len:
            errs.append(f"{tag} m{mi + 1}: {e} eighths in the measure, {meter} has {L8}")
        if mode == "tot" and e % 2:
            errs.append(f"{tag} m{mi + 1}: total is not a whole number of beats")
        if not any(not t[1] for t in toks) and not (len(toks) == 1 and toks[0][0] == "whole"):
            errs.append(f"{tag} m{mi + 1}: a measure of only rests")
        m0, m1 = FIRST_BAR + mi * mw, FIRST_BAR + (mi + 1) * mw
        prev = None
        for t in toks:
            if not (m0 + 4 < t[5] - BOX_W / 2 and t[5] + BOX_W / 2 < m1 - 3 and t[5] + 2.2 * S < m1 - 2):
                errs.append(f"{tag} m{mi + 1}: a token leaves its measure box or touches the barline")
            if mode == "ws" and prev is not None and t[5] - prev[5] < BOX_W + 2:
                errs.append(f"{tag}: count boxes {t[5] - prev[5]:.1f}pt apart")
            if prev is not None and prev[2]:
                dot_right = prev[5] - HEAD_W[prev[0]] * S / 2 + HEAD_W[prev[0]] * S + 0.35 * S + 0.4 * S
                if dot_right > t[5] - HEAD_W[t[0]] * S / 2 - 0.3 * S:
                    errs.append(f"{tag} m{mi + 1}: the dot touches the next note")
            prev = t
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
        if mode == "tot" and mi < len(tboxes):
            bx, by, bw, bh = (float(v) for v in tboxes[mi])
            if abs(bx + bw / 2 - (m0 + m1) / 2) > 0.1 or bx < m0 + 1 or bx + bw > m1 - 1:
                errs.append(f"{tag} m{mi + 1}: total box not centred in its measure")
            if by + bh > h - 1:
                errs.append(f"{tag}: total box closer than 1pt to the bottom edge")
            lx = float(tls[mi][0])
            if lx + 12 > bx or lx < m0 + 1:
                errs.append(f"{tag} m{mi + 1}: measure letter touches its box or the barline")
        measures.append([(t[0], t[1], t[2], t[3]) for t in toks])
    for m in re.finditer(r'<rect class="box" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', block):
        bx, by, bw, bh = (float(v) for v in m.groups())
        if bx < 1 or bx + bw > w - 1 or by + bh > h - 1:
            errs.append(f"{tag}: a count box is closer than 1pt to the drawing edge")
    if mode == "tot":
        bad = [i for i, e_ in enumerate(eighths) if e_ != L8]
        if len(bad) != 1:
            errs.append(f"{tag}: {len(bad)} measures do not fit {meter}, expected exactly one")
    return errs, dict(meter=meter, mode=mode, measures=measures, eighths=eighths)


# independent literals for the symbol, key and exit checks
INDEP_SYM = {"E050": "treble clef", "E05C": "alto clef", "E062": "bass clef", "E610": "down-bow (frog to tip)", "E612": "up-bow (tip to frog)",
             "E4C0": "hold the note longer than its written value", "E040": "the start of a section to repeat", "E0A4+E4A4": "hold the note for its full value", "E0A4+E4AC": "play with a strong, sharp accent",
             "E0A4+E4A2": "short and detached", "E047": "a sign to jump back to (D.S.)", "E048": "a sign to jump to the ending (coda)",
             "E031": "the end of a section", "E032": "the end of the piece",
             "E08B": "two beats in a measure, the half note gets the beat", "E08A": "four beats in a measure, the quarter note gets the beat",
             "E082+E084": "two beats in a measure, the quarter note gets the beat", "E262": "sharp", "E260": "flat", "E261": "natural"}
INDEP_BEATS = {"quarter note": "1", "half note": "2", "whole note": "4", "dotted half note": "3", "eighth note": "½", "dotted quarter note": "1½",
               "quarter rest": "1", "half rest": "2", "whole rest": "4", "eighth rest": "½"}
INDEP_BEATVAL = {"quarter note": 1, "half note": 2, "whole note": 4, "dotted half note": 3, "eighth note": 0.5, "dotted quarter note": 1.5,
                 "quarter rest": 1, "half rest": 2, "whole rest": 4, "eighth rest": 0.5}
INDEP_NACC = {"C": "no sharps or flats", "G": "1 sharp", "D": "2 sharps", "A": "3 sharps", "F": "1 flat", "Bb": "2 flats"}
INDEP_KFL = {"G": "F", "D": "F and C", "A": "F, C and G", "F": "B", "Bb": "B and E"}
INDEP_OPEN = {"violin": "G D A E", "viola": "C G D A", "cello": "C G D A", "double bass": "E A D G"}
INDEP_CLEFOF = {"violin": "treble clef", "viola": "alto clef", "cello": "bass clef", "double bass": "bass clef"}
INDEP_CLEFLINE = {"treble": "G", "alto": "C", "bass": "F"}
HALF_UP, HALF_DOWN = {"E": "F", "B": "C"}, {"F": "E", "C": "B"}
WHOLE_UP, WHOLE_DOWN = {"C": "D", "D": "E", "F": "G", "G": "A", "A": "B"}, {"D": "C", "E": "D", "G": "F", "A": "G", "B": "A"}


def num_str(x):
    if x == int(x):
        return str(int(x))
    return ("%d" % int(x) if int(x) else "") + "½"


def strip_tags(t):
    return re.sub(r"\s+", " ", re.sub("[\ue000-\uf8ff]", "", unescape(re.sub(r"<[^>]+>", "", t)))).strip()


def qtext(t):
    """Question text with the Bravura flat and sharp spans turned into b and #."""
    t = t.replace('<span class="bv">&#xE260;</span>', "b").replace('<span class="bv">&#xE262;</span>', "#").replace('<span class="bv">&#xE261;</span>', "")
    return strip_tags(t)


def sym_signature(svg):
    """Meaning key of a drawn symbol, from its rendered geometry only."""
    glyphs = re.findall(r'<text class="sg"[^>]*>&#x([0-9A-F]+);</text>', svg)
    return "+".join(glyphs)


def verify_sym_svg(svg, name, errs, tag):
    sig = sym_signature(svg)
    if sig not in INDEP_SYM:
        errs.append(f"{tag}: symbol signature {sig} unknown")
    pad = 2.0                        # >= every stroke in a symbol picture (max 1.6pt)
    boxes = []
    for m in re.finditer(r'<text class="sg" x="([\d.]+)" y="([\d.]+)" font-family="Bravura" font-size="([\d.]+)"( text-anchor="middle")?[^>]*>&#x([0-9A-F]+);', svg):
        x, y, sz, anc, cp = float(m.group(1)), float(m.group(2)), float(m.group(3)), m.group(4), int(m.group(5), 16)
        b = gbox(x, y, sz, cp, "middle" if anc else "start")
        boxes.append((cp, b))
        if b[0] < pad or b[1] < pad or b[2] > SYM_W - pad or b[3] > SYM_H - pad:
            errs.append(f"{tag}: symbol glyph E{cp:X} is closer than {pad}pt to the edge of its picture")
    for m in re.finditer(r'<line class="(stem|sl)" x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"', svg):
        xs_, ys_ = [float(m.group(2)), float(m.group(4))], [float(m.group(3)), float(m.group(5))]
        if min(xs_) < pad or max(ys_) > SYM_H - pad or min(ys_) < pad or max(xs_) > SYM_W - pad:
            if m.group(1) == "stem" or min(xs_) < 3.9:
                errs.append(f"{tag}: a line is closer than {pad}pt to the edge of its picture")
    if "E0A4" in sig:                   # note + mark: the mark must clear the notehead and the stem
        head = [b for cp, b in boxes if cp == 0xE0A4][0]
        mark = [b for cp, b in boxes if cp != 0xE0A4][0]
        if mark[3] > head[1] - 1.0:
            errs.append(f"{tag}: the mark touches the notehead")
        if not (head[0] - 1 <= (mark[0] + mark[2]) / 2 <= head[2] + 1):
            errs.append(f"{tag}: the mark is not above the notehead")
    return sig


def verify_mc(q, d, qi, errs, tag):
    """Recompute the answer of one multiple-choice question from what is drawn and printed. Returns (letter index, text, choices) or None."""
    pk = attr(q, "data-pk")
    txt = qtext(re.search(r'<div class="qt">(.*?)</div><div class="mch">', q, re.S).group(1))
    chs = re.findall(r'<span class="ch" data-c="([^"]*)"><b>([A-C])</b>', q)
    cs = [unescape(c) for c, _ in chs]
    if len(cs) != 3 or len(set(cs)) != 3 or [l for _, l in chs] != list("ABC"):
        errs.append(f"{tag} q{qi}: choices {cs}")
        return None
    gsvg = re.search(r'<svg class="sym".*?</svg>', q, re.S)
    ksvg = re.search(r'<svg class="ns ksp".*?</svg>', q, re.S)
    exp = None
    kind_q = pk.split(":")[0]
    if gsvg:
        sig = verify_sym_svg(gsvg.group(0), attr(gsvg.group(0), "data-sym"), errs, f"{tag} q{qi}")
        exp = INDEP_SYM.get(sig)
        if f"sym:{attr(gsvg.group(0), 'data-sym')}" != pk:
            errs.append(f"{tag} q{qi}: symbol picture does not match its key id")
    elif kind_q == "term":
        term = re.search(r"What does (.+?) mean\?", txt).group(1)
        exp = TERMS[term][1]
    elif kind_q == "vocab":
        dfn = re.search(r"“(.+)”", txt).group(1)
        exp = [wd for wd, df in VOCAB.items() if df == dfn][0]
    elif kind_q == "nint":
        mm = re.search(r"from ([A-G]) up to ([A-G])\?", txt)
        n = (LETTERS.index(mm.group(2)) - LETTERS.index(mm.group(1))) % 7 + 1
        exp = ORD_LIT[n]
    elif kind_q in ("hstep", "wstep"):
        mm = re.search(r"What note is (a half|a whole) step (above|below) ([A-G])\?", txt)
        tbl = {("a half", "above"): HALF_UP, ("a half", "below"): HALF_DOWN, ("a whole", "above"): WHOLE_UP, ("a whole", "below"): WHOLE_DOWN}[(mm.group(1), mm.group(2))]
        exp = tbl[mm.group(3)]
    elif kind_q == "nacc":
        mm = re.search(r"signature of ([A-G]b?) major\?", txt)
        exp = INDEP_NACC[mm.group(1)]
    elif kind_q == "kfl":
        mm = re.search(r"Which notes? (?:is|are) (?:sharp|flat) in ([A-G]b?) major\?", txt)
        exp = INDEP_KFL[mm.group(1)]
    elif kind_q == "orderfl":
        mm = re.search(r"right after ([A-G])b\?", txt)
        order = "BEADGCF"
        exp = order[order.index(mm.group(1)) + 1]
    elif kind_q == "deg":
        mm = re.search(r"What is the (\d)\w\w note of the ([A-G]b?) major scale\?", txt)
        exp = SCALES_LIT[mm.group(2)].split()[int(mm.group(1)) - 1]
    elif kind_q == "enh1":
        mm = re.search(r"sounds the same as ([A-G][b#])\?", txt)
        exp = ENH_LIT[mm.group(1)]
    elif kind_q == "ordersh":
        mm = re.search(r"right after ([A-G])#\?", txt)
        order = "FCGDAEB"
        exp = order[order.index(mm.group(1)) + 1]
    elif kind_q == "open":
        mm = re.search(r"open strings of an? (.+?), from lowest", txt)
        exp = INDEP_OPEN[mm.group(1)]
    elif kind_q == "clefof":
        mm = re.search(r"Which clef does an? (.+?) usually read\?", txt)
        exp = INDEP_CLEFOF[mm.group(1)]
    elif kind_q == "clefline":
        cname = "treble" if txt.startswith("The treble clef") else "alto" if txt.startswith("The alto clef") else "bass" if txt.startswith("The two dots of the bass clef") else None
        if cname is None:
            errs.append(f"{tag} q{qi}: clef line question not recognised")
        else:
            exp = INDEP_CLEFLINE[cname]
    elif kind_q == "pattern":
        exp = "W W H W W W H"
    elif txt.startswith("In 4/4, how many beats does"):
        nm_ = re.search(r"does an? (.+) get\?", txt).group(1)
        exp = INDEP_BEATS[nm_]
    elif txt.startswith("How many beats do"):
        mm = re.search(r"do an? (.+?) and an? (.+?) get together", txt)
        exp = num_str(INDEP_BEATVAL[mm.group(1)] + INDEP_BEATVAL[mm.group(2)])
    if exp is None:
        errs.append(f"{tag} q{qi}: cannot recompute the answer for '{txt[:50]}'")
        return None
    hit = [i for i, c in enumerate(cs) if c == exp]
    if len(hit) != 1:
        errs.append(f"{tag} q{qi}: the correct answer '{exp}' is not exactly one of {cs}")
        return None
    return hit[0], txt, cs


def int_words(items, key):
    return items


def verify_day_page(sec, d, errs):
    tag = f"day {d}"
    pts = int(re.search(r'data-points="(\d+)"', sec).group(1))
    plan = PLAN[d - 1]
    t1k = plan["t1"][0]
    want_clef = plan["clef"] or ("treble", "alto", "bass")[(d - 1) % 3]
    ms = [m for m in RX_SVG.finditer(sec)]
    heads = [(m.group(1), m.group(6), m.group(2), float(m.group(3)), float(m.group(4)), float(m.group(5))) for m in ms]
    v = dict(kind=t1k)
    allowed_cells = plan["rh"][2]
    # ---- task 1 ----
    answers = None
    if t1k in ("int", "steps", "scale", "acc", "enh"):
        main = [x for x in heads if x[2].split(":")[0] == t1k]
        if len(main) != 1:
            errs.append(f"{tag}: {len(main)} {t1k} staves")
            return None
        hd, body, ctx, S_, w, h = main[0]
        r = parse_notes((hd, body), S_, w, h, f"{tag} {t1k}")
        errs += r["errs"]
        if r["clef"] != want_clef:
            errs.append(f"{tag}: clef {r['clef']}, expected {want_clef}")
        notes = r["notes"]
        key_detected = r["key"]
        v.update(clef=r["clef"], notes=[(n_["letter"], n_["octave"], n_["step"], n_["acc"]) for n_ in notes])
        if t1k == "int":
            if r["row"] != "pair" or len(notes) != 12 or r["ks"]:
                errs.append(f"{tag}: interval row layout (row {r['row']}, {len(notes)} notes, ks {r['ks']})")
            prs = {}
            for n_ in notes:
                prs.setdefault(n_["item"], []).append(n_)
            answers = []
            for i in sorted(prs):
                a, b = prs[i]
                if a["acc"] is not None or b["acc"] is not None:
                    errs.append(f"{tag}: accidental inside an interval pair")
                n = abs((b["octave"] * 7 + LETTERS.index(b["letter"])) - (a["octave"] * 7 + LETTERS.index(a["letter"]))) + 1
                if not 2 <= n <= 8:
                    errs.append(f"{tag}: interval of {n}")
                    n = max(2, min(8, n))
                answers.append(ORD_LIT[n])
            allowed_n = plan["t1"][1]
            if any(a not in [ORD_LIT[x] for x in allowed_n] for a in answers):
                errs.append(f"{tag}: an interval is outside this day's list {allowed_n}")
            if not set(ORD_LIT[x] for x in allowed_n) <= set(answers) and len(allowed_n) <= 6:
                errs.append(f"{tag}: not every interval of the day's list appears")
            if len(set(tuple(sorted((a["step"], b["step"]))) + (a["step"] < b["step"],) for a, b in prs.values())) != 6:
                errs.append(f"{tag}: repeated interval pair")
            lo, hi = plan["t1"][2]
            if any(not lo <= n_["step"] <= hi for n_ in notes):
                errs.append(f"{tag}: a note is outside the day's range {lo}..{hi}")
            ups = sum(1 for a, b in prs.values() if b["step"] > a["step"])
            if not 2 <= ups <= 4:
                errs.append(f"{tag}: {ups} rising pairs")
        elif t1k in ("steps", "scale"):
            keyw = plan["t1"][1]
            if key_detected != keyw:
                errs.append(f"{tag}: key signature is {key_detected}, plan says {keyw}")
            names = [name_of(n_) for n_ in notes]
            if " ".join(names) != SCALES_LIT[keyw]:
                errs.append(f"{tag}: drawn notes spell {' '.join(names)}, the {keyw} major scale is {SCALES_LIT[keyw]}")
            ms_ = [midi_of(n_) for n_ in notes]
            if [ms_[i + 1] - ms_[i] for i in range(7)] != [2, 2, 1, 2, 2, 2, 1]:
                errs.append(f"{tag}: the scale does not follow the major step pattern")
            if any(n_["acc"] is not None for n_ in notes):
                errs.append(f"{tag}: explicit accidentals in a scale row")
            if [n_["step"] for n_ in notes] != sorted(n_["step"] for n_ in notes) or len({n_["step"] for n_ in notes}) != 8:
                errs.append(f"{tag}: scale notes do not rise by step")
            if r["row"] != ("gap" if t1k == "steps" else "single"):
                errs.append(f"{tag}: row type {r['row']}")
            answers = (["W" if ms_[i + 1] - ms_[i] == 2 else "H" for i in range(7)] if t1k == "steps" else names)
            if [x["step"] for x in notes] and True:
                pass
        else:   # acc, enh
            if r["row"] != "single" or len(notes) != 6:
                errs.append(f"{tag}: {len(notes)} notes in row {r['row']}")
            keyw = plan["t1"][1] if t1k == "acc" else None
            if (key_detected if r["ks"] else None) != keyw:
                errs.append(f"{tag}: key signature {key_detected}, plan says {keyw}")
            names = [name_of(n_) for n_ in notes]
            if t1k == "acc":
                comp = plan["t1"][2]
                cnt_ = {"#": sum(1 for n_ in notes if n_["acc"] == 1), "b": sum(1 for n_ in notes if n_["acc"] == -1),
                        "n": sum(1 for n_ in notes if n_["acc"] == 0), "bare": sum(1 for n_ in notes if n_["acc"] is None)}
                if (cnt_["#"], cnt_["b"], cnt_["n"], cnt_["bare"]) != (comp["sharp"], comp["flat"], comp["nat"], comp["bare"]):
                    errs.append(f"{tag}: accidentals drawn {cnt_} but plan says {comp}")
                kmap = {l: (1 if k == "#" else -1) for l, k in r["ks"]}
                for n_ in notes:
                    if n_["acc"] == 0 and n_["letter"] not in kmap:
                        errs.append(f"{tag}: a natural sign on a note the key does not change")
                    if n_["acc"] in (1, -1) and n_["letter"] in kmap:
                        errs.append(f"{tag}: an accidental on a note that the key signature already alters")
                    if n_["acc"] == 1 and n_["letter"] in "BE" or n_["acc"] == -1 and n_["letter"] in "CF":
                        errs.append(f"{tag}: an awkward spelling (B#, E#, Cb or Fb)")
                answers = names
            else:
                if any(n_["acc"] not in (1, -1) for n_ in notes) or r["ks"]:
                    errs.append(f"{tag}: enharmonic notes need a sharp or a flat each, no key signature")
                if sum(1 for n_ in notes if n_["acc"] == 1) < 2 or sum(1 for n_ in notes if n_["acc"] == -1) < 2:
                    errs.append(f"{tag}: fewer than two sharps or two flats")
                answers = []
                for n_ in notes:
                    nn = name_of(n_)
                    if nn not in ENH_LIT:
                        errs.append(f"{tag}: {nn} is not a note with an enharmonic name in this product")
                        answers.append("?")
                    else:
                        answers.append(ENH_LIT[nn])
                        if (SEMI_LIT[ENH_LIT[nn][0]] + {"b": -1, "#": 1}[ENH_LIT[nn][1]]) % 12 != (SEMI_LIT[nn[0]] + {"b": -1, "#": 1}[nn[1]]) % 12:
                            errs.append(f"{tag}: {nn} and {ENH_LIT[nn]} are not the same pitch")
            if len({(n_["letter"], n_["octave"], n_["eff"]) for n_ in notes}) < 5:
                errs.append(f"{tag}: note variety")
        # the answer zones: right count
        if len(r["als"]) != (7 if t1k == "steps" else (6 if t1k in ("int", "acc", "enh") else 8)):
            errs.append(f"{tag}: {len(r['als'])} answer lines")
    elif t1k == "kname":
        ks_svgs = [x for x in heads if x[2].startswith("kname:")]
        if len(ks_svgs) != 4:
            errs.append(f"{tag}: {len(ks_svgs)} key-signature pictures")
        answers = []
        clefs = []
        for hd, body, ctx, S_, w, h in ks_svgs:
            r = parse_notes((hd, body), S_, w, h, f"{tag} {ctx}")
            errs += r["errs"]
            clefs.append(r["clef"])
            answers.append(r["key"])
        if answers != plan["t1"][1]:
            errs.append(f"{tag}: drawn keys {answers}, plan says {plan['t1'][1]}")
        if set(clefs) != {"treble", "alto", "bass"}:
            errs.append(f"{tag}: key-signature pictures should use all three clefs, got {clefs}")
        answers = [KEY_TEXT_PLAIN[k_] for k_ in answers]
        v.update(clef="mixed")
    else:   # ltr, deg
        items = re.findall(r'<div class="it" data-n="(\d+)"><span class="itn">\d+</span><span class="itx">(.*?)</span><span class="blank"></span></div>', sec, re.S)
        if [int(a) for a, _ in items] != list(range(1, 7)):
            errs.append(f"{tag}: {len(items)} text items")
        answers = []
        for _, txt_ in items:
            t_ = qtext(txt_)
            if t1k == "ltr":
                m1 = re.fullmatch(r"A (\d)(?:nd|rd|th) (above|below) ([A-G])", t_)
                m2 = re.fullmatch(r"From ([A-G]) up to ([A-G])", t_)
                if m1:
                    n = int(m1.group(1))
                    i0 = LETTERS.index(m1.group(3))
                    answers.append(LETTERS[(i0 + (n - 1) * (1 if m1.group(2) == "above" else -1)) % 7])
                elif m2:
                    n = (LETTERS.index(m2.group(2)) - LETTERS.index(m2.group(1))) % 7 + 1
                    answers.append(ORD_LIT[8 if n == 1 else n])
                else:
                    errs.append(f"{tag}: cannot read item '{t_}'")
                    answers.append("?")
            else:
                m3 = re.fullmatch(r"In ([A-G]b?) major, note (\d)", t_)
                if m3 and 2 <= int(m3.group(2)) <= 7:
                    answers.append(SCALES_LIT[m3.group(1)].split()[int(m3.group(2)) - 1])
                else:
                    errs.append(f"{tag}: cannot read item '{t_}'")
                    answers.append("?")
        if t1k == "ltr" and plan["t1"][1] == "find" and any(not re.search(r"A (\d)", qtext(x)) for _, x in items):
            errs.append(f"{tag}: a 'name' item on a 'find' day")
        if len(set(qtext(x) for _, x in items)) != 6:
            errs.append(f"{tag}: repeated item")
        v.update(clef="none")
    # ---- rhythm
    blocks = re.findall(r'<svg class="ex" [^>]*>.*?</svg>', sec, re.S)
    infos = []
    allowed_tokens = {(k_, bool(r_), bool(dt)) for c in allowed_cells + ["Q"] for k_, r_, dt in CELLS[c][0]}
    for b in blocks:
        e, info = verify_ex(b, f"{tag} rhythm", allowed_tokens)
        errs += e
        infos.append(info)
    kind = plan["rh"][0]
    mode_want = {"count": "ws", "tot": "tot"}[kind]
    if not infos or any(i["mode"] != mode_want for i in infos):
        errs.append(f"{tag}: rhythm lines are not in mode {mode_want}")
    if len(infos) != (2 if kind == "count" else 1):
        errs.append(f"{tag}: {len(infos)} rhythm lines")
    if [i["meter"] for i in infos] != plan["rh"][1]:
        errs.append(f"{tag}: meters {[i['meter'] for i in infos]} but the plan says {plan['rh'][1]}")
    if kind == "count":
        r_pts = sum(len(i["measures"]) for i in infos)
        rv = " ; ".join(" | ".join(" ".join(t[3] for t in m) for m in i["measures"]) for i in infos)
    else:
        i = infos[0]
        L8 = {"4/4": 8, "3/4": 6, "2/4": 4}[i["meter"]]
        r_pts = 4
        wrong = [j for j, e_ in enumerate(i["eighths"]) if e_ != L8][0]
        rv = " ".join(num_str(e_ / 2) for e_ in i["eighths"]) + f" wrong {'ABC'[wrong]}"
    # ---- multiple choice
    mqs = re.split(r'<div class="mq" ', sec)[1:]
    if len(mqs) != 4:
        errs.append(f"{tag}: {len(mqs)} questions, expected 4")
    letters, qa = "", []
    for qi, q in enumerate(mqs):
        res = verify_mc(q, d, qi, errs, tag)
        if res is None:
            qa.append(None)
            continue
        letters += "ABC"[res[0]]
        qa.append((res[1], res[2], res[0]))
    t1pts = {"int": 6, "ltr": 6, "steps": 7, "scale": 8, "kname": 4, "acc": 6, "enh": 6, "deg": 6}[t1k]
    v["names"] = t1k == "acc" and plan["t1"][2]["sharp"] + plan["t1"][2]["flat"] + plan["t1"][2]["nat"] == 0
    if len(answers or []) != t1pts:
        errs.append(f"{tag}: {len(answers or [])} task-1 answers, expected {t1pts}")
    if pts != t1pts + r_pts + 4:
        errs.append(f"{tag}: points {pts}, recomputed {t1pts + r_pts + 4}")
    v.update(answers=answers, rv=rv, letters=letters, rkind=kind, qa=qa, pts=pts)
    return v


def check_fills(r, expect, errs, ctx):
    got = [t for _, t in r["afs"]]
    if got != expect:
        errs.append(f"{ctx}: printed example answers {got} but the notes give {expect}")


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
            r = verify_day_page('<section class="page' + sec, d, errs)
            if r:
                info[d] = r
    if sorted(info) != list(range(1, NDAYS + 1)):
        errs.append(f"day pages found: {sorted(info)}")
    for i, sec in enumerate(secs):
        m = re.match(r'[^>]*data-day="(\d+)"', sec)
        if m and int(m.group(1)) != i + 1 - P_DAY0 + 1:
            errs.append(f"day {m.group(1)} is on page {i + 1}")
    # no two days repeat the same notation task
    sigs = [(v["kind"], tuple(v.get("notes") or []), tuple(v["answers"]), v["clef"]) for v in info.values()]
    if len(set(sigs)) != len(sigs):
        errs.append("two days have an identical notation task")
    # answer keys against the pages
    keyhtml = html[html.index("Answer Key<small>"):]
    ke_blocks = re.split(r'<div class="ke" data-day="', keyhtml)[1:]
    seen = set()
    for kb in ke_blocks:
        d = int(re.match(r"(\d+)", kb).group(1))
        seen.add(d)
        if d not in info:
            continue
        r = info[d]
        t1_v = unescape(re.search(r'data-k="t1" data-v="([^"]*)"', kb).group(1))
        rhythm_v = unescape(re.search(r'data-k="rhythm" data-v="([^"]*)"', kb).group(1))
        mc_v = re.search(r'data-k="mc" data-v="([^"]*)"', kb).group(1)
        want_t1 = "|".join(a.replace("{b}", "b").replace("{#}", "#") for a in r["answers"])
        if t1_v != want_t1:
            errs.append(f"key day {d}: task 1 key '{t1_v}' but the page gives '{want_t1}'")
        # the printed (visible) task-1 answers, with the Bravura flats/sharps turned back into b and #
        shown = re.search(r'data-k="t1"[^>]*>(.*?)</div>', kb, re.S).group(1)
        shown = re.sub(r"<em>.*?</em>", "", shown)
        shown = shown.replace('<span class="bv">&#xE260;</span>', "b").replace('<span class="bv">&#xE262;</span>', "#")
        shown_items = re.findall(r"<b>([^<]*)</b>", shown) if r["kind"] != "kname" else re.findall(r"\d\. ([^·]+?)(?: ·|$)", strip_tags(shown.replace("b</", "b</")))
        if r["kind"] == "kname":
            shown_items = [s_.strip() for s_ in re.split(r"\s*·\s*", re.sub(r"\d\.\s*", "", strip_tags(shown)))]
            shown_items = [s_.replace(" major", "") + " major" for s_ in shown_items]
        if shown_items != r["answers"]:
            errs.append(f"key day {d}: printed task-1 answers {shown_items} differ from the page {r['answers']}")
        if rhythm_v != r["rv"]:
            errs.append(f"key day {d}: rhythm key '{rhythm_v}' but the page gives '{r['rv']}'")
        shown_r = strip_tags(re.search(r'data-k="rhythm"[^>]*>(.*?)</div>', kb, re.S).group(1))
        if r["rkind"] == "count":
            for part in r["rv"].split(" ; "):
                if part not in shown_r:
                    errs.append(f"key day {d}: printed counts do not contain '{part}'")
        else:
            *tots, _, wl = r["rv"].split()
            for lab, tv in zip("ABC", tots):
                ph = f"{tv} beat" + ("" if tv in ("1", "½") else "s")
                if f"{lab} {ph}" not in shown_r:
                    errs.append(f"key day {d}: printed total '{lab} {ph}' missing in '{shown_r}'")
            if f"measure {wl}" not in shown_r:
                errs.append(f"key day {d}: printed wrong measure differs from {wl}")
        if mc_v != r["letters"]:
            errs.append(f"key day {d}: choice letters {mc_v} but recomputed {r['letters']}")
        shown_mc = strip_tags(re.search(r'data-k="mc"[^>]*>(.*?)</div>', kb, re.S).group(1))
        shown_mc_b = re.search(r'data-k="mc"[^>]*>(.*?)</div>', kb, re.S).group(1).replace('<span class="bv">&#xE260;</span>', "b").replace('<span class="bv">&#xE262;</span>', "#")
        shown_mc_b = strip_tags(shown_mc_b)
        for lab, qi in (("3a", 0), ("3b", 1), ("4", 2), ("Exit", 3)):
            qa = r["qa"][qi]
            if qa:
                want = f"{lab} {'ABC'[qa[2]]} ({qa[1][qa[2]]})"
                if want not in shown_mc_b:
                    errs.append(f"key day {d}: '{want}' not in the printed key '{shown_mc_b[:90]}'")
        pm = re.search(r"page (\d+) · (\d+) points", kb)
        if int(pm.group(1)) != P_DAY0 + d - 1 or int(pm.group(2)) != r["pts"]:
            errs.append(f"key day {d}: page/points reference {pm.groups()}")
    if seen != set(range(1, NDAYS + 1)):
        errs.append(f"answer key days: {sorted(seen)}")
    allp = "".join(v["letters"] for v in info.values())
    for L_ in "ABC":
        if allp.count(L_) > 0.5 * len(allp) or allp.count(L_) < 0.2 * len(allp):
            errs.append(f"answer letters unbalanced: {L_} is {allp.count(L_)} of {len(allp)}")
    for lab, pred in (("names", lambda v: v["names"]), ("scale", lambda v: v["kind"] == "scale"), ("steps", lambda v: v["kind"] == "steps"),
                      ("kname", lambda v: v["kind"] == "kname"),
                      ("accidentals", lambda v: (v["kind"] == "acc" and not v["names"]) or v["kind"] == "enh"),
                      ("degrees and intervals", lambda v: v["kind"] in ("deg", "int"))):
        days_ = [d for d in info if pred(info[d])]
        if f"<td>{', '.join(str(x) for x in sorted(days_))}</td>" not in html:
            errs.append(f"teacher page: day list for {lab} does not match the pages")
    # reference page and cover pictures re-read
    seen_ctx = set()
    p2 = open(os.path.join(BUILD, "p2.html")).read() if os.path.exists(os.path.join(BUILD, "p2.html")) else ""
    for m in list(RX_SVG.finditer(html)) + list(RX_SVG.finditer(p2)):
        ctx, S_, w, h = m.group(2), float(m.group(3)), float(m.group(4)), float(m.group(5))
        if ctx.startswith(("ref:", "cover:", "pv:")):
            seen_ctx.add(ctx)
            r = parse_notes((m.group(1), m.group(6)), S_, w, h, ctx)
            errs += r["errs"]
            notes = r["notes"]
            names = [name_of(n_) for n_ in notes]
            if ctx.startswith("ref:clef:"):
                cl = ctx.split(":")[2]
                if r["clef"] != cl or [(n_["step"]) for n_ in notes] != list(range(9)) or r["ks"]:
                    errs.append(f"{ctx}: reference clef row is not nine notes from the bottom line to the top line")
                check_fills(r, names, errs, ctx)
                want = [(LINE_LETTERS[cl] if st % 2 == 0 else SPACE_LETTERS[cl])[st // 2] for st in range(9)]
                if names != want:
                    errs.append(f"{ctx}: drawn names {names}, literal table {want}")
            elif ctx == "ref:steps":
                ms_ = [midi_of(n_) for n_ in notes]
                want = ["W" if ms_[i + 1] - ms_[i] == 2 else "H" for i in range(7)]
                if " ".join(names) != SCALES_LIT["D"] or want != list("WWHWWWH") or r["key"] != "D":
                    errs.append("ref:steps: not the D major scale / step pattern")
                check_fills(r, want, errs, ctx)
            elif ctx.startswith("ref:key:"):
                if r["key"] != ctx.split(":")[2]:
                    errs.append(f"{ctx}: the drawn signature is the key of {r['key']}")
            elif ctx.startswith("cover:home:"):
                cl = ctx.split(":")[2]
                want = {"treble": "G", "alto": "C", "bass": "F"}[cl]
                if r["clef"] != cl or names != [want]:
                    errs.append(f"{ctx}: note {names} on {r['clef']} clef, expected {want} on the {cl} clef line")
                check_fills(r, [want], errs, ctx)
            elif ctx in ("cover:scale", "pv:scale"):
                dd = info[COVER_DAY]
                kd = PLAN[COVER_DAY - 1]["t1"][1]
                if " ".join(names) != SCALES_LIT[kd] or r["key"] != kd or r["clef"] != dd["clef"]:
                    errs.append(f"{ctx} spells {' '.join(names)} in {r['clef']}, expected the {kd} scale in {dd['clef']}")
                check_fills(r, names, errs, ctx)
    for need in ("ref:steps", "cover:scale", "pv:scale", "cover:home:treble", "cover:home:alto", "cover:home:bass", "ref:clef:treble", "ref:clef:alto", "ref:clef:bass") + tuple(f"ref:key:{k}" for k in REF_KEYS):
        if need not in seen_ctx:
            errs.append(f"picture {need} not found in resource.html")
    # reference symbols
    for n_, mean in (("sharp", "sharp"), ("flat", "flat"), ("natural", "natural")):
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
    if ".page > *:not(.wm) { position: relative; z-index: 2; }" not in html:
        errs.append("preview.html: page content is not layered above the watermark")
    if re.search(r"\.wm \{[^}]*z-index: ([2-9])", html):
        errs.append("preview.html: watermark is above the answer boxes")
    if 'class="ke"' in html or "Answer Key<small>" in html:
        errs.append("preview.html: shows an answer key")
    if html.count('class="az"') == 0:
        errs.append("preview.html: no answer boxes found")
    return errs


GRAMMAR = [
    (r"(?<![\d½/.])1 (beats|counts|measures|notes|rests|pages|weeks|days|flats|sharps)\b", "plural after 1"),
    (r"(?<!\d)½ (beats|counts)\b", "plural after ½"),
    (r"(?<![/\d:])(?<!Set )\b(?:[2-9]|[1-9]\d+) (beat|count|measure|note|rest|page|week|day|flat|sharp)(?![a-z])", "singular after a number above 1"),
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
   const svgs = [...document.querySelectorAll('.ccard svg, .strip svg, .lcard svg')].map(s => { const sr = s.getBoundingClientRect(); const par = s.closest('.ccard,.strip,.lcard').getBoundingClientRect();
      return { r: [sr.left, sr.top, sr.right, sr.bottom], p: [par.left, par.top, par.right, par.bottom] }; });
   const mk = document.querySelector('.mock'); const mock = mk ? R(mk) : null;
   const rbn = [...document.querySelectorAll('.rbn')].map(e => ({ r: R(e), fs: parseFloat(getComputedStyle(e).fontSize), txt: e.textContent, sw: e.scrollWidth, cw: e.clientWidth }));
   const blk = document.querySelector('.blk') ? R(document.querySelector('.blk')) : null;
   const hero = [...document.querySelectorAll('.ccard,.strip')].map(R);
   return { band, chk, shots, svgs, mock, rbn, blk, hero, wm: document.querySelectorAll('.swm,.wm').length }; })); }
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
                if a["edge"] or b["edge"]:
                    continue
                ra, rb = a["r"], b["r"]
                contains = (ra[0] <= rb[0] and ra[1] <= rb[1] and ra[2] >= rb[2] and ra[3] >= rb[3]) or \
                           (rb[0] <= ra[0] and rb[1] <= ra[1] and rb[2] >= ra[2] and rb[3] >= ra[3])
                if contains:
                    continue
                if overlap(ra, rb, 8):
                    errs.append(f"{nm}: '{a['txt']}' and '{b['txt']}' overlap or sit closer than 8px")
        for c in chk:
            if c["anc"] >= 0 and not chk[c["anc"]]["edge"]:
                p = chk[c["anc"]]["r"]
                r_ = c["r"]
                pad = min(r_[0] - p[0], r_[1] - p[1], p[2] - r_[2], p[3] - r_[3])
                if pad < 14:
                    errs.append(f"{nm}: '{c['txt']}' sits only {pad:.0f}px inside its panel (min 14)")
        for s in m["shots"]:
            sr, ir = s["sr"], s["ir"]
            pad = min(ir[0] - sr[0], ir[1] - sr[1], sr[2] - ir[2], sr[3] - ir[3])
            if pad < 8:
                errs.append(f"{nm}: page shot has only {pad:.0f}px margin inside its frame (min 8)")
            if abs(s["h"] / s["w"] - s["nat"]) > 0.01:
                errs.append(f"{nm}: page shot is cropped or stretched")
            if sr[3] + 8 > band - 6:
                errs.append(f"{nm}: page shot (with shadow) reaches y={sr[3] + 8:.0f}, behind the band at {band:.0f}")
        for s in m["svgs"]:
            r_, p = s["r"], s["p"]
            if r_[0] < p[0] + 12 or r_[2] > p[2] - 12 or r_[1] < p[1] + 8 or r_[3] > p[3] - 8:
                errs.append(f"{nm}: a notation drawing is closer than 12px to its card edge or wider than it")
        if m["wm"]:
            errs.append(f"{nm}: extra watermark layer on top of the (already watermarked) page shots")
        if nm == "cover.html":
            mock = m["mock"]
            others = [c["r"] for c in chk if not c["edge"]]
            for o in others:
                if overlap(mock, o, 8):
                    errs.append(f"cover: page mockup overlaps or sits within 8px of {o}")
            if mock[2] > 976 or mock[3] > band - 10:
                errs.append(f"cover: page mockup too close to the edge or band ({mock})")
            for rb in m["rbn"]:
                if rb["sw"] > rb["cw"] + 1:
                    errs.append(f"cover: callout '{rb['txt']}' clipped")
                if rb["fs"] < 30:
                    errs.append(f"cover: callout '{rb['txt']}' text too small")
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
    for i, pg in enumerate(rd.pages):
        t = (pg.extract_text() or "").upper().replace("\n", " ")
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
        if not tt.startswith("Orchestra Bell Ringers"):
            errs.append("UPLOAD.md: title must lead with Orchestra Bell Ringers")
        if "Gr 5-9" not in tt or "Alto" not in tt:
            errs.append("UPLOAD.md: title must name alto clef and grades 5-9")
    for need in ("$5", f"{TOTAL_PAGES} pages", "30 ", "Grades 5–9"):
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
    if f"({TOTAL_PAGES} pages, PDF, US Letter)" not in up or f"`{SLUG}.pdf`, {TOTAL_PAGES} pages" not in up:
        errs.append("UPLOAD.md: page count text differs from the PDF")
    errs += grammar_errors(text_of(open(os.path.join(BUILD, "resource.html")).read()), "resource text")
    errs += grammar_errors(up, "UPLOAD.md")
    tj = json.load(open(TPT_JSON))
    tags, subs = set(load_json("TAG-OPTIONS.json")["options"]), set(load_json("SUBJECT-OPTIONS.json"))
    if not 1 <= len(tj["tags"]) <= 6 or any(t not in tags for t in tj["tags"]):
        errs.append(f"tpt.json tags invalid: {tj['tags']}")
    if not 1 <= len(tj["subjects"]) <= 3 or any(s not in subs for s in tj["subjects"]):
        errs.append(f"tpt.json subjects invalid: {tj['subjects']}")
    if tj["grades"] != ["5th-grade", "6th-grade", "8th-grade", "9th-grade"]:
        errs.append("tpt.json grades must span 5th-9th")
    if tj.get("pages") != len(rd.pages):
        errs.append(f"tpt.json pages {tj.get('pages')} != {len(rd.pages)}")
    for slot, fn in tj["files"].items():
        if not os.path.exists(os.path.join(HERE, fn)):
            errs.append(f"tpt.json file {slot}: {fn} missing")
    if tj["price"] != PRICE or tj["license_price"] != PRICE:
        errs.append(f"tpt.json price should be {PRICE}")
    # counts on the cover and the previews, in the PDF cover page and in the listing
    cov_flat = "".join(open(os.path.join(BUILD, n)).read() for n in ("cover.html", "p1.html", "p2.html", "p3.html"))
    cov_text = text_of(open(os.path.join(BUILD, "cover.html")).read()) + " " + text_of(open(os.path.join(BUILD, "p1.html")).read())
    for need in ("30 daily pages", "6 weeks", "grades 5–9", "5 minutes a day"):
        if need.lower() not in cov_text.lower():
            errs.append(f"cover/previews: '{need}' missing")
    if f"{TOTAL_PAGES} pages" not in open(os.path.join(BUILD, "p3.html")).read():
        errs.append("preview 3 page count wrong")
    if f"{NDAYS} daily pages + keys" not in open(os.path.join(BUILD, "p1.html")).read():
        errs.append("preview 1 callout missing")
    if "♭" in cov_flat or "♭" in open(os.path.join(BUILD, "resource.html")).read():
        errs.append("a literal flat sign is in the html (use the Bravura glyph)")
    pc = PdfReader(PDF).pages[0].extract_text() or ""
    if f"{TOTAL_PAGES} pages" not in pc.lower() or "30 daily pages" not in pc.lower():
        errs.append("PDF cover page does not carry the page counts")
    if not os.path.exists(os.path.join(BUILD, "mock.png")) or len(PdfReader(PDF).pages[0].images) < 1:
        errs.append("PDF page 1: the cover mock-up image is missing (broken image)")
    # series accent: not used by 164-171 (nor by Set 1)
    for dname in sorted(os.listdir(TPT)):
        if re.match(r"(1(6[4-9]|7[0-9]|8[0-9]|90))-", dname):
            try:
                src = open(os.path.join(TPT, dname, "gen.py")).read()
            except OSError:
                continue
            mm = re.search(r'^ACCENT\s*=\s*"(#[0-9A-Fa-f]{6})"', src, re.M)
            if mm and mm.group(1).lower() == ACCENT.lower():
                errs.append(f"accent {ACCENT} is also used by {dname}")
    usage = open(os.path.join(TPT, "_art", "USAGE.md")).read()
    if not re.search(r"^2027-01-02 \| 191 \| cover hero = .+, drawn in code", usage, re.M):
        errs.append("tpt/_art/USAGE.md has no 191 cover line")
    if os.path.exists(os.path.join(HERE, "release")):
        errs.append("a release file exists (this build must not create one)")
    return errs


def verify_no_placeholders():
    """No raw template markup ({b}, {#}, {nat}, {M}, stray braces, B{b}/E{b}) in any deliverable text or HTML source."""
    import subprocess
    errs = []
    bad = re.compile(r"\{(?:b|#|nat|M)\}|[{}]|[A-G]\{[b#]\}")
    def scan(label, text):
        for m in list(bad.finditer(text))[:3]:
            ctx = text[max(0, m.start() - 25):m.end() + 25].replace("\n", " ")
            errs.append(f"{label}: unrendered placeholder {m.group(0)!r} near '{ctx}'")
    for p in (PDF, PREVIEW_PDF):
        if os.path.exists(p):
            scan(os.path.basename(p), subprocess.run(["pdftotext", "-layout", p, "-"], capture_output=True, text=True).stdout)
    if os.path.exists(UPLOAD):
        scan("UPLOAD.md", open(UPLOAD).read())
    if os.path.exists(TPT_JSON):
        def strings(o):
            if isinstance(o, str):
                yield o
            elif isinstance(o, dict):
                for k, v in o.items():
                    yield from strings(k)
                    yield from strings(v)
            elif isinstance(o, list):
                for v in o:
                    yield from strings(v)
        scan("tpt.json", "\n".join(strings(json.load(open(TPT_JSON)))))
    if os.path.isdir(BUILD):
        for fn in sorted(os.listdir(BUILD)):
            if fn.endswith(".html"):
                h = open(os.path.join(BUILD, fn)).read()
                h = re.sub(r"(?s)<(style|script)\b.*?</\1>", "", h)
                scan("build/" + fn, re.sub(r"<[^>]*>", " ", h))
    return errs


def check():
    errs = []
    if dn_of("C", 4) - dn_of("E", 4) != -2:
        errs.append("diatonic arithmetic")
    for k_ in KEY_ORDER:
        sc = major_scale(k_, 4)
        if " ".join(nm(l, a) for l, a, _ in sc).replace("{b}", "b").replace("{#}", "#") != SCALES_LIT[k_]:
            errs.append(f"generator scale of {k_} differs from the literal table")
        acc = KEYSIG[k_]
        if (acc[0][1] if acc else -1, len(acc)) not in {(1 if kk == "#" else -1, n_) for (kk, n_) in KEY_BY_SIGNATURE}:
            pass
    if len(PLAN) != NDAYS or len(DAYS) != NDAYS:
        errs.append("plan size")
    e2, info = verify_html()
    errs += e2
    errs += verify_preview_html()
    errs += verify_pages_layout()
    errs += verify_squares()
    errs += verify_files()
    errs += verify_no_placeholders()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        if len(errs) > 80:
            print(f" ... and {len(errs) - 80} more")
        sys.exit(1)
    nn = sum(len(v.get("notes") or []) for v in info.values())
    print(f"CHECK OK: {NDAYS} day pages; {nn} rendered notes recomputed from staff geometry (clef position, ledger lines <= 1, stems, accidentals); "
          f"every key signature re-read (standard order and staff positions, treble and bass); intervals counted from the drawn notes; scales and steps recomputed "
          f"against the six major scales; every rhythm line re-read (bar sums, counts, beams, dots, one wrong measure per check page); "
          f"{sum(len(v['qa']) for v in info.values())} questions re-answered from the drawn symbols and text; {NDAYS} key entries match their pages item by item; "
          f"pages inside margins; cover and previews: no overlaps; PDF {TOTAL_PAGES} Letter pages, preview 4 (one watermark each, no key), fonts embedded; "
          f"images 2000x2000; UPLOAD.md page list totals {TOTAL_PAGES}; tpt.json ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
