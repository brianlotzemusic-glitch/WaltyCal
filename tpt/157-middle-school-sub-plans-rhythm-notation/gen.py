#!/usr/bin/env python3
"""Music Sub Plans for Middle School, Rhythm and Notation Edition (TpT 157): build the resource and verify it.

    python3 gen.py            build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --lowres   same, but square images at scale 1 (self-check only; --check rejects them)
    python3 gen.py --check    verify every rhythm (re-read from the drawn SVG), every answer, layout, fonts, images and files

Five no-tech days for grades 6-8, each built around reading and writing rhythms on paper:
    Day 1  Say It, Clap It      read rhythms, say them with the Fruit Stand word chants, count the sounds and the silence
    Day 2  Write It Right       fill the missing beats, add bar lines, write a bar that adds up, find the meter
    Day 3  Words to Notes       dictation by reading: turn a word chant into notation and notation into a chant, spot the mistake
    Day 4  Meter Makers         2/4, 3/4, 4/4 and 6/8: does the bar add up, group the beats, 6/8 versus 3/4
    Day 5  Rhythm Ensemble      compose a four-bar rhythm and read a three-part rhythm score
Each day has a timed sub script, two student sheets and an exit ticket; answer keys follow. The sub needs no music skills: the
rhythms are spoken as fruit words (pear, ap-ple, plum, ...) that students say and clap, and the pages say exactly what to read.

Every rhythm is drawn to SVG in code with Bravura on a one-line staff (neutral clef): stems on the right of the head going up,
beams for eighths and sixteenths inside one beat (or three eighths in 6/8), flags on single eighths, dotted notes, rests, bar lines.
--check parses every drawn SVG back (staff line, clef, time signature digits, heads, stems, flags, beams, dots, rests, gaps, bar
lines, counts, words) into exact durations: every bar of a normal line must add up to its time signature, positions must match the
time, the word under every token must be the token's word, nothing may touch the edge of its drawing box, and every printed answer
(key page text read back from the PDF) must equal what the picture says.
"""
import json
import os
import random
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from fractions import Fraction as F
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "middle-school-music-sub-plans-rhythm-notation"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")
NS = "{http://www.w3.org/2000/svg}"

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#8B2D6B"          # aubergine: this product's one accent (not used by 143 icy blue or 155 red-orange)
ACCENT_LIGHT = "#E6A9CF"    # light tint for text on black bands
TINT = "#F4E6EE"
TITLE = "Rhythm & Notation Sub Plans"
LISTING_TITLE = "Middle School Music Sub Plans Rhythm and Notation | 5 No-Tech Days | Gr 6-8"
PRICE = "7.00"
LOW_RES = "--lowres" in sys.argv

BANNED = ("christmas", "xmas", "santa", "hanukkah", "chanukah", "kwanzaa", "halloween", "thanksgiving", "easter", "holiday",
          "advent", "nativity", "valentine", "youtube", "spotify", "netflix", "qr code", "website")

# ================================================================ notation engine
G_HEAD, G_HALF, G_WHOLE = 0xE0A4, 0xE0A3, 0xE0A2
G_RQ, G_RH, G_RE = 0xE4E5, 0xE4E4, 0xE4E6
G_F8, G_F16, G_DOT, G_NEUTRAL, G_TS0 = 0xE240, 0xE242, 0xE1E7, 0xE069, 0xE080
STEM_X, STEM_LEN, BEAM_H, BEAM_STEP = 0.168, 3.5, 0.5, 0.75
KDUR = {"q": F(1), "e": F(1, 2), "s": F(1, 4), "h": F(2), "hd": F(3), "w": F(4), "dq": F(3, 2), "rq": F(1), "rh": F(2), "re": F(1, 2)}
RESTG = {"rq": G_RQ, "rh": G_RH, "re": G_RE}
_GB = {}


def gbox(cp):
    """(xmin, ymin, xmax, ymax, advance) of a Bravura glyph in staff spaces (1 em = 4 spaces), y up."""
    if not _GB:
        from fontTools.ttLib import TTFont
        from fontTools.pens.boundsPen import BoundsPen
        font = TTFont(os.path.join(FONTS, "bravura.woff2"))
        gs, cm, upm = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm
        for c in (G_HEAD, G_HALF, G_WHOLE, G_RQ, G_RH, G_RE, G_F8, G_F16, G_DOT, G_NEUTRAL, *(G_TS0 + i for i in range(10))):
            bp = BoundsPen(gs)
            gs[cm[c]].draw(bp)
            _GB[c] = tuple(v / upm * 4 for v in bp.bounds) + (font["hmtx"][cm[c]][0] / upm * 4,)
    return _GB[cp]


# A token is one counted group. ev = [(kind, beam group or None)], word = what the student says.
TOK = {
    "Q": dict(ev=[("q", None)], word="pear", name="quarter note"),
    "R": dict(ev=[("rq", None)], word="(shh)", name="quarter rest"),
    "H": dict(ev=[("h", None)], word="plum –", name="half note"),
    "HR": dict(ev=[("rh", None)], word="(shh) (shh)", name="half rest"),
    "D": dict(ev=[("hd", None)], word="peach – –", name="dotted half note"),
    "W": dict(ev=[("w", None)], word="melon – – –", name="whole note"),
    "P": dict(ev=[("e", 0), ("e", 0)], word="ap-ple", name="two eighth notes"),
    "S4": dict(ev=[("s", 0)] * 4, word="wa-ter-mel-on", name="four sixteenth notes"),
    "E16": dict(ev=[("e", 0), ("s", 0), ("s", 0)], word="ap-ri-cot", name="eighth and two sixteenths"),
    "S16E": dict(ev=[("s", 0), ("s", 0), ("e", 0)], word="ber-ry-pie", name="two sixteenths and eighth"),
    "DQE": dict(ev=[("dq", None), ("e", None)], word="or-ange", name="dotted quarter and eighth"),
    "SYN": dict(ev=[("e", None), ("q", None), ("e", None)], word="ba-NA-na", name="syncopation (eighth, quarter, eighth)"),
    "ER1": dict(ev=[("e", None), ("re", None)], word="ap-(sh)", name="eighth note and eighth rest"),
    "ER2": dict(ev=[("re", None), ("e", None)], word="(sh)-ple", name="eighth rest and eighth note"),
    "B1": dict(ev=[("dq", None)], word="pear", name="dotted quarter note (6/8)"),
    "B3": dict(ev=[("e", 0), ("e", 0), ("e", 0)], word="straw-ber-ry", name="three eighth notes (6/8)"),
    "BQE": dict(ev=[("q", None), ("e", None)], word="or-ange", name="quarter and eighth (6/8)"),
}
for _t in TOK.values():
    _t["dur"] = sum(KDUR[k] for k, _ in _t["ev"])
SIMPLE = ["Q", "R", "H", "HR", "D", "W", "P", "S4", "E16", "S16E", "DQE", "SYN", "ER1", "ER2"]
COMPOUND = ["B1", "B3", "BQE"]
TS_BEATS = {(2, 4): 2, (3, 4): 3, (4, 4): 4, (6, 8): 3}      # bar length in quarter notes


def tsname(ts):
    return f"{ts[0]}/{ts[1]}"


def bar_dur(bar):
    return sum((TOK[t]["dur"] if isinstance(t, str) else t[1]) for t in bar)


def chant(bar):
    return "  ".join(TOK[t]["word"] for t in bar)


def sounds(bar):
    """number of sounding notes in a bar (rests and held beats are silent)."""
    return sum(1 for t in bar for k, _ in TOK[t]["ev"] if not k.startswith("r"))


def silent_beats(bar):
    return sum(KDUR[k] for t in bar for k, _ in TOK[t]["ev"] if k.startswith("r"))


def fx(v):
    return f"{v:.2f}"


def gl(cp, x, y, size, cls="", fill="#000", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{fx(x)}" y="{fx(y)}" font-family="Bravura" font-size="{fx(size)}" fill="{fill}"{extra}>&#x{cp:X};</text>'


def count_label(ts, t):
    """what a student says on the onset t (quarter-note units) of a bar."""
    if ts[1] == 8:
        k = int(t * 2)
        return str(k // 3 + 1) if k % 3 == 0 else ("la" if k % 3 == 1 else "li")
    b = int(t)
    f = t - b
    return {F(0): str(b + 1), F(1, 4): "e", F(1, 2): "&", F(3, 4): "a"}[f]


def start_x_of(S, ts, clef=True):
    x = 3.0
    if clef:
        x += gbox(G_NEUTRAL)[2] * S + 0.6 * S
    if ts:
        x += max(gbox(G_TS0 + ts[0])[4], gbox(G_TS0 + ts[1])[4]) * S + 0.6 * S
    return x


def line_svg(bars, ts, uid, w=520.0, S=6.0, counts=False, words=False, barlines=True, final=True, clef=True, tint_gaps=False):
    """One rhythm line on a one-line staff. bars: list of bars; a bar is a list of token ids, ('gap', dur) or ('blank', dur).
    barlines=False draws the bars as one stretch with no inner bar lines (the student adds them)."""
    bars = [list(b) for b in bars]
    if not barlines:
        bars = [[x for b in bars for x in b]]
    nb = len(bars)
    dur = [bar_dur(b) for b in bars]
    xs = start_x_of(S, ts, clef)
    right = 0.81 * S + 3.0 if final else 3.0
    u = (w - xs - right) / (0.5 * nb + float(sum(dur)))
    lead = 0.5 * u
    y0 = 4.9 * S
    H = y0 + (6.4 * S if (counts and words) else 4.5 * S if words else 4.4 * S if counts else 2.8 * S)
    sw = 0.13 * S
    o = [f'<svg class="ns" data-kind="rline" data-id="{uid}" data-s="{fx(S)}" data-y0="{fx(y0)}" data-xs="{fx(xs)}" data-u="{u:.4f}" '
         f'data-clef="{int(clef)}" data-ts="{tsname(ts) if ts else ""}" data-counts="{int(counts)}" data-words="{int(words)}" data-barlines="{int(barlines)}" '
         f'xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {H:.2f}" width="{w:.2f}pt" height="{H:.2f}pt" style="display:block">']
    o.append(f'<line class="sl" x1="2" y1="{fx(y0)}" x2="{fx(w - 2)}" y2="{fx(y0)}" stroke="#000" stroke-width="{fx(sw)}"/>')
    if clef:
        o.append(gl(G_NEUTRAL, 3.0, y0, 4 * S, "clef"))
    if ts:
        x_ts = 3.0 + (gbox(G_NEUTRAL)[2] * S + 0.6 * S if clef else 0)
        wd = max(gbox(G_TS0 + ts[0])[4], gbox(G_TS0 + ts[1])[4]) * S
        for d, yy, cl in ((ts[0], y0 - 1.25 * S, "tsd"), (ts[1], y0 + 1.25 * S, "tsd")):
            o.append(gl(G_TS0 + d, x_ts + (wd - gbox(G_TS0 + d)[4] * S) / 2, yy, 4 * S, cl))
    tip = y0 - STEM_X * S - STEM_LEN * S
    xb = xs
    ev_all = []
    wlabels = []
    for bi, bar in enumerate(bars):
        t = F(0)
        for it in bar:
            if isinstance(it, tuple):
                kind, d = it
                if kind == "gap":
                    hw = gbox(G_HEAD)[2] * S
                    gx = xb + lead + float(t) * u - 0.5 * hw
                    o.append(f'<rect class="gap" data-dur="{d}" x="{fx(gx)}" y="{fx(y0 - 2.4 * S)}" width="{fx(float(d) * u - 0.25 * u)}" height="{fx(4.8 * S)}" '
                             f'rx="{fx(0.5 * S)}" fill="{TINT if tint_gaps else "none"}" stroke="#555" stroke-width="{fx(0.14 * S)}" stroke-dasharray="{fx(0.5 * S)} {fx(0.4 * S)}"/>')
                t += d
                continue
            tk = TOK[it]
            tx0 = t
            xcs = []
            groups = {}
            for kind, grp in tk["ev"]:
                xc = xb + lead + float(t) * u
                xcs.append(xc)
                if kind in RESTG:
                    cp = RESTG[kind]
                    bx = gbox(cp)
                    o.append(f'<g class="ev" data-k="{kind}">{gl(cp, xc - (bx[0] + bx[2]) * S / 2, y0, 4 * S, "rest")}</g>')
                else:
                    cp = {"h": G_HALF, "hd": G_HALF, "w": G_WHOLE}.get(kind, G_HEAD)
                    hw = gbox(cp)[2] * S
                    left = xc - hw / 2
                    parts = [gl(cp, left, y0, 4 * S, "head")]
                    if kind != "w":
                        sx = left + hw - sw / 2
                        parts.append(f'<line class="stem" x1="{fx(sx)}" y1="{fx(y0 - STEM_X * S)}" x2="{fx(sx)}" y2="{fx(tip)}" stroke="#000" stroke-width="{fx(sw)}"/>')
                        if grp is None and kind in ("e", "s"):
                            parts.append(gl(G_F8 if kind == "e" else G_F16, sx - sw / 2, tip, 4 * S, "flag"))
                        if grp is not None:
                            groups.setdefault(grp, []).append((kind, sx))
                    if kind in ("hd", "dq"):
                        parts.append(gl(G_DOT, left + hw + 0.45 * S, y0 - 0.5 * S, 4 * S, "dot"))
                    o.append(f'<g class="ev" data-k="{kind}">{"".join(parts)}</g>')
                t += KDUR[kind]
            for grp, notes in groups.items():
                x1, x2 = notes[0][1] - sw / 2, notes[-1][1] + sw / 2
                o.append(f'<rect class="beam" data-lv="1" x="{fx(x1)}" y="{fx(tip)}" width="{fx(x2 - x1)}" height="{fx(BEAM_H * S)}" fill="#000"/>')
                i = 0
                while i < len(notes):
                    if notes[i][0] == "s":
                        j = i
                        while j + 1 < len(notes) and notes[j + 1][0] == "s":
                            j += 1
                        if j > i:
                            a, b = notes[i][1] - sw / 2, notes[j][1] + sw / 2
                            o.append(f'<rect class="beam" data-lv="2" x="{fx(a)}" y="{fx(tip + BEAM_STEP * S)}" width="{fx(b - a)}" height="{fx(BEAM_H * S)}" fill="#000"/>')
                        i = j + 1
                    else:
                        i += 1
            ev_all.append((it, tx0, xcs, bi))
            if words:
                wlabels.append((it, sum(xcs) / len(xcs)))
        if barlines and bi < nb - 1:
            bx = xb + lead + float(dur[bi]) * u
            o.append(f'<line class="bar" x1="{fx(bx)}" y1="{fx(y0 - 2 * S)}" x2="{fx(bx)}" y2="{fx(y0 + 2 * S)}" stroke="#000" stroke-width="{fx(0.14 * S)}"/>')
        xb = xb + lead + float(dur[bi]) * u
    bx = xb
    o.append(f'<line class="barf" x1="{fx(bx)}" y1="{fx(y0 - 2 * S)}" x2="{fx(bx)}" y2="{fx(y0 + 2 * S)}" stroke="#000" stroke-width="{fx(0.14 * S)}"/>')
    if final:
        o.append(f'<rect class="fin" x="{fx(bx + 0.45 * S)}" y="{fx(y0 - 2 * S)}" width="{fx(0.36 * S)}" height="{fx(4 * S)}" fill="#000"/>')
    if counts:
        xb = xs
        for bi, bar in enumerate(bars):
            onsets = {}
            t = F(0)
            for it in bar:
                if isinstance(it, tuple):
                    t += it[1]
                    continue
                for kind, _ in TOK[it]["ev"]:
                    onsets[t] = True
                    t += KDUR[kind]
            step = F(3, 2) if ts and ts[1] == 8 else F(1)
            tt = F(0)
            while tt < dur[bi]:
                if tt not in onsets and not any(isinstance(it, tuple) for it in bar):
                    onsets[tt] = False
                tt += step
            for tt, on in sorted(onsets.items()):
                lab = count_label(ts or (4, 4), tt)
                o.append(f'<text class="cnt" x="{fx(xb + lead + float(tt) * u)}" y="{fx(y0 + 3.6 * S)}" text-anchor="middle" font-family="Oswald" font-weight="700" '
                         f'font-size="{fx(1.9 * S)}" fill="{"#000" if on else "#999"}">{escape(lab)}</text>')
            xb = xb + lead + float(dur[bi]) * u
    if words:
        wy = y0 + (5.8 * S if counts else 3.8 * S)
        for it, cx in wlabels:
            o.append(f'<text class="wd" x="{fx(cx)}" y="{fx(wy)}" text-anchor="middle" font-family="&quot;Source Sans 3&quot;" font-weight="600" font-size="{fx(1.55 * S)}" fill="{ACCENT}">{escape(TOK[it]["word"])}</text>')
    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------- reading a drawn line back (used by --check)
def f_(el, k, d=0.0):
    return float(el.get(k, d))


def cp_of(el):
    return ord((el.text or "?")[0])


def text_w(el):
    fs = f_(el, "font-size")
    fam = el.get("font-family", "")
    return len((el.text or "").strip()) * fs * (0.5 if "Source" in fam else 0.52)


def check_extent(root, label, errs):
    vb = [float(x) for x in root.get("viewBox").split()]
    W, H = vb[2], vb[3]
    for el in root.iter():
        tag = el.tag.replace(NS, "")
        sw = f_(el, "stroke-width") if el.get("stroke") not in (None, "none") else 0.0
        if tag == "line":
            if el.get("class") == "sl":
                continue
            xs, ys = [f_(el, "x1"), f_(el, "x2")], [f_(el, "y1"), f_(el, "y2")]
        elif tag == "rect":
            xs, ys = [f_(el, "x"), f_(el, "x") + f_(el, "width")], [f_(el, "y"), f_(el, "y") + f_(el, "height")]
        elif tag == "text":
            if el.get("font-family") == "Bravura":
                S = f_(el, "font-size") / 4
                x0, y0b, x1, y1b = gbox(cp_of(el))[:4]
                xs = [f_(el, "x") + x0 * S, f_(el, "x") + x1 * S]
                ys = [f_(el, "y") - y1b * S, f_(el, "y") - y0b * S]
            else:
                fs = f_(el, "font-size")
                wd = text_w(el)
                cx = f_(el, "x")
                xs, ys = [cx - wd / 2, cx + wd / 2], [f_(el, "y") - 0.75 * fs, f_(el, "y") + 0.25 * fs]
        else:
            continue
        pad = max(sw, 1.0)
        if min(xs) - sw / 2 < pad - 1e-6 or min(ys) - sw / 2 < pad - 1e-6 or max(xs) + sw / 2 > W - pad + 1e-6 or max(ys) + sw / 2 > H - pad + 1e-6:
            errs.append(f"{label}: a {tag} is closer to the viewBox edge than max(stroke, 1)")


def parse_tokens(events, allowed):
    """events: list of (kind, group). Returns all parses (lists of token ids) that use tokens from `allowed` exactly."""
    out = []

    def rec(i, acc, used):
        if i == len(events):
            out.append(list(acc))
            return
        for tid in allowed:
            pat = TOK[tid]["ev"]
            seg = events[i:i + len(pat)]
            if len(seg) != len(pat):
                continue
            ok = all(k == pk for (k, _), (pk, _) in zip(seg, pat))
            if not ok:
                continue
            gs = [g for g, (_, pg) in zip((s[1] for s in seg), pat)]
            pgs = [pg for _, pg in pat]
            if any((g is None) != (pg is None) for g, pg in zip(gs, pgs)):
                continue
            if any(g is not None for g in gs):
                if len(set(g for g in gs if g is not None)) != 1:
                    continue
                gid = next(g for g in gs if g is not None)
                if sum(1 for _, g in events if g == gid) != len(pat):
                    continue
            rec(i + len(pat), acc + [tid], used)

    rec(0, [], None)
    return out


def read_line(svgtxt, errs, allowed=None):
    """Re-read one drawn line from its geometry only. Returns dict with ts, bars (list of dict: dur from events, dur from width, tokens, gaps, blank)."""
    root = ET.fromstring(svgtxt)
    label = f'line {root.get("data-id")}'
    S, y0, xs, u = (f_(root, k) for k in ("data-s", "data-y0", "data-xs", "data-u"))
    lead = 0.5 * u
    sw = 0.13 * S
    tip_exp = y0 - STEM_X * S - STEM_LEN * S
    sls = [el for el in root.iter(NS + "line") if el.get("class") == "sl"]
    if len(sls) != 1 or abs(f_(sls[0], "y1") - y0) > 0.02 or abs(f_(sls[0], "y2") - y0) > 0.02:
        errs.append(f"{label}: expected exactly one horizontal staff line")
        return None
    clefs = [t for t in root.iter(NS + "text") if t.get("class") == "clef"]
    if root.get("data-clef") == "1" and (len(clefs) != 1 or cp_of(clefs[0]) != G_NEUTRAL or abs(f_(clefs[0], "y") - y0) > 0.02):
        errs.append(f"{label}: neutral clef missing or off the line")
    if root.get("data-clef") == "0" and clefs:
        errs.append(f"{label}: a clef is drawn on a clef-less line")
    tsd = sorted((f_(t, "y"), cp_of(t) - G_TS0) for t in root.iter(NS + "text") if t.get("class") == "tsd")
    ts = None
    if tsd:
        if len(tsd) != 2 or abs(tsd[0][0] - (y0 - 1.25 * S)) > 0.02 or abs(tsd[1][0] - (y0 + 1.25 * S)) > 0.02 or (tsd[0][1], tsd[1][1]) not in TS_BEATS:
            errs.append(f"{label}: time signature digits are not drawn as a stacked 2/4, 3/4, 4/4 or 6/8 around the line")
        else:
            ts = (tsd[0][1], tsd[1][1])
    if (tsname(ts) if ts else "") != root.get("data-ts"):
        errs.append(f"{label}: time signature drawn differs from its data tag")
    inner = sorted(f_(l, "x1") for l in root.iter(NS + "line") if l.get("class") == "bar")
    endl = [l for l in root.iter(NS + "line") if l.get("class") == "barf"]
    fins = [r for r in root.iter(NS + "rect") if r.get("class") == "fin"]
    if len(endl) != 1 or len(fins) > 1:
        errs.append(f"{label}: expected one end bar line (and at most one thick final bar line)")
        return None
    if fins and abs(f_(fins[0], "x") - (f_(endl[0], "x1") + 0.45 * S)) > 0.02:
        errs.append(f"{label}: thick final bar line is not next to the thin one")
    bounds = [xs] + inner + [f_(endl[0], "x1")]
    beams = [(f_(r, "x"), f_(r, "x") + f_(r, "width"), f_(r, "y"), f_(r, "height")) for r in root.iter(NS + "rect") if r.get("class") == "beam"]
    gaps = [(f_(r, "x"), f_(r, "width"), r.get("data-dur")) for r in root.iter(NS + "rect") if r.get("class") == "gap"]
    evs = []
    for gr in root.iter(NS + "g"):
        if gr.get("class") != "ev":
            continue
        head = next((t for t in gr.iter(NS + "text") if t.get("class") == "head"), None)
        rest = next((t for t in gr.iter(NS + "text") if t.get("class") == "rest"), None)
        dots = [t for t in gr.iter(NS + "text") if t.get("class") == "dot"]
        flags = [t for t in gr.iter(NS + "text") if t.get("class") == "flag"]
        stems = [l for l in gr.iter(NS + "line") if l.get("class") == "stem"]
        if rest is not None:
            cp = cp_of(rest)
            kind = {G_RQ: "rq", G_RH: "rh", G_RE: "re"}.get(cp)
            if kind is None or head is not None or stems or dots or flags:
                errs.append(f"{label}: a rest is malformed")
                continue
            bx = gbox(cp)
            if abs(f_(rest, "y") - y0) > 0.02:
                errs.append(f"{label}: a rest is not on the staff line")
            evs.append({"kind": kind, "x": f_(rest, "x") + (bx[0] + bx[2]) * S / 2, "grp": None, "dur": KDUR[kind]})
            continue
        if head is None:
            errs.append(f"{label}: an event without a head or rest")
            continue
        cp = cp_of(head)
        if cp not in (G_HEAD, G_HALF, G_WHOLE) or abs(f_(head, "y") - y0) > 0.02:
            errs.append(f"{label}: notehead glyph or position wrong")
            continue
        hw = gbox(cp)[2] * S
        left = f_(head, "x")
        e = {"x": left + hw / 2, "cp": cp, "ndots": len(dots), "flags": [cp_of(t) for t in flags], "sx": None}
        if cp == G_WHOLE:
            if stems or dots or flags:
                errs.append(f"{label}: a whole note has a stem, dot or flag")
        else:
            if len(stems) != 1:
                errs.append(f"{label}: a note without exactly one stem")
                continue
            sm = stems[0]
            sx, y1, y2 = f_(sm, "x1"), f_(sm, "y1"), f_(sm, "y2")
            if abs(f_(sm, "x2") - sx) > 1e-6 or abs(sx - (left + hw - sw / 2)) > 0.03 * S or abs(y1 - (y0 - STEM_X * S)) > 0.03 * S or abs(y2 - tip_exp) > 0.03 * S:
                errs.append(f"{label}: stem is not on the right edge of its head going up to full length")
            e["sx"] = sx
            for fl_ in flags:
                if abs(f_(fl_, "x") - (sx - sw / 2)) > 0.03 * S or abs(f_(fl_, "y") - tip_exp) > 0.03 * S:
                    errs.append(f"{label}: a flag is not on the stem tip")
        if len(dots) > 1:
            errs.append(f"{label}: more than one dot")
        for d in dots:
            if cp == G_WHOLE or not (left + hw < f_(d, "x") < left + hw + 1.0 * S) or abs(f_(d, "y") - (y0 - 0.5 * S)) > 0.02:
                errs.append(f"{label}: dot is not just right of the head in the space above the line")
        evs.append(e)
    # stems vs beams
    bids = []
    for bi_, (b1, b2, by, bh) in enumerate(beams):
        lv = round((by - tip_exp) / (BEAM_STEP * S)) + 1
        if lv not in (1, 2) or abs(by - (tip_exp + (lv - 1) * BEAM_STEP * S)) > 0.03 * S or abs(bh - BEAM_H * S) > 0.03 * S:
            errs.append(f"{label}: a beam is at an unexpected height or thickness")
        bids.append((bi_, lv, b1, b2))
    for e in evs:
        if "cp" not in e:
            continue
        cov = []
        if e["sx"] is not None:
            cov = [(bi_, lv) for bi_, lv, b1, b2 in bids if b1 - 0.02 <= e["sx"] - sw / 2 and e["sx"] + sw / 2 <= b2 + 0.02]
        lvs = sorted(lv for _, lv in cov)
        e["grp"] = next((bi_ for bi_, lv in cov if lv == 1), None)
        if lvs not in ([], [1], [1, 2]) or (e["flags"] and cov):
            errs.append(f"{label}: a stem has flags and beams or a wrong beam stack")
        nl = len(lvs) + len(e["flags"])
        if len(e["flags"]) > 1 or (e["flags"] and e["flags"][0] not in (G_F8, G_F16)):
            errs.append(f"{label}: a stem has more than one flag glyph")
        if e["flags"]:
            nl = 1 if e["flags"][0] == G_F8 else 2
        if e["cp"] == G_HEAD:
            base = F(1, 2 ** nl)
            kind = {0: "q", 1: "e", 2: "s"}.get(nl)
            if e["ndots"]:
                if nl != 0:
                    errs.append(f"{label}: a dotted note with beams or flags is not supported")
                kind = "dq"
                base = F(3, 2)
        elif e["cp"] == G_HALF:
            if nl:
                errs.append(f"{label}: a half note with a flag or beam")
            kind = "hd" if e["ndots"] else "h"
        else:
            kind = "w"
        if kind is None:
            errs.append(f"{label}: unsupported note value")
            kind = "q"
        e["kind"], e["dur"] = kind, KDUR[kind]
    for b1, b2, by, bh in beams:
        n_in = [e for e in evs if e.get("sx") is not None and b1 - 0.02 <= e["sx"] - sw / 2 and e["sx"] + sw / 2 <= b2 + 0.02]
        if len(n_in) < 2:
            errs.append(f"{label}: a beam joins fewer than two stems")
            continue
        if abs(b1 - (n_in[0]["sx"] - sw / 2)) > 0.03 or abs(b2 - (n_in[-1]["sx"] + sw / 2)) > 0.03:
            errs.append(f"{label}: a beam does not end exactly at its outer stems")
    evs.sort(key=lambda e: e["x"])
    # assign to bars, check positions
    kids = []
    for bi_ in range(len(bounds) - 1):
        a, b = bounds[bi_], bounds[bi_ + 1]
        items = [("ev", e["x"], e) for e in evs if a - 1e-6 <= e["x"] < b]
        hw = gbox(G_HEAD)[2] * S
        items += [("gap", gx + 0.5 * hw, (gx, gw, gd)) for gx, gw, gd in gaps if a <= gx + 0.5 * hw < b]
        items.sort(key=lambda it: it[1])
        t = F(0)
        bar = {"events": [], "gaps": [], "tokens": None, "bar_idx": bi_}
        for kind, x, obj in items:
            if abs(x - (a + lead + float(t) * u)) > 0.3:
                errs.append(f"{label}: bar {bi_ + 1}: an event is not where its time position puts it (x {x:.1f}, expected {a + lead + float(t) * u:.1f})")
            if kind == "ev":
                bar["events"].append(obj)
                t += obj["dur"]
            else:
                gx, gw, gd = obj
                d = F(gd)
                if abs(gw - (float(d) * u - 0.25 * u)) > 0.1:
                    errs.append(f"{label}: a gap box is not as wide as its beats")
                bar["gaps"].append((t, d))
                t += d
        bar["dur_events"] = t
        bar["dur_width"] = F((b - a - lead) / u).limit_denominator(64)
        if abs(float(bar["dur_width"]) - (b - a - lead) / u) > 0.01:
            errs.append(f"{label}: bar {bi_ + 1} width is not a whole number of sixteenths")
        if bar["events"] or bar["gaps"]:
            if bar["dur_events"] != bar["dur_width"]:
                errs.append(f"{label}: bar {bi_ + 1}: the notes add to {bar['dur_events']} but the bar line is drawn after {bar['dur_width']}")
        bar["blank"] = not bar["events"] and not bar["gaps"]
        # tokens, per stretch between gaps (a token never crosses a gap)
        if not bar["gaps"] and bar["events"]:
            al = allowed if allowed is not None else (COMPOUND if ts and ts[1] == 8 else SIMPLE if ts else SIMPLE + COMPOUND)
            ps = parse_tokens([(e["kind"], e["grp"]) for e in bar["events"]], al)
            if len(ps) != 1:
                errs.append(f"{label}: bar {bi_ + 1} reads as {len(ps)} different token sequences")
            else:
                bar["tokens"] = ps[0]
        elif bar["gaps"]:
            seq, cur = [], []
            tt = F(0)
            for e in bar["events"]:
                cur.append(e)
            # tokens before and after the gap are parsed separately
            gstart, gdur = bar["gaps"][0]
            pre, post, tcur = [], [], F(0)
            for e in bar["events"]:
                (pre if tcur < gstart else post).append(e)
                tcur += e["dur"]
            al = allowed if allowed is not None else SIMPLE
            pp = parse_tokens([(e["kind"], e["grp"]) for e in pre], al) if pre else [[]]
            pq = parse_tokens([(e["kind"], e["grp"]) for e in post], al) if post else [[]]
            if len(pp) != 1 or len(pq) != 1 or len(bar["gaps"]) != 1:
                errs.append(f"{label}: bar {bi_ + 1} around its gap does not read as tokens")
            else:
                bar["tokens"] = pp[0] + [("gap", gdur)] + pq[0]
        kids.append(bar)
    # spacing
    for a_, b_ in zip(evs, evs[1:]):
        need = gbox(G_HEAD)[2] * S + 1.0 if b_["x"] - a_["x"] > 0 else 0
        if a_.get("cp") is not None and b_.get("cp") is not None and b_["x"] - a_["x"] < need:
            errs.append(f"{label}: neighbouring noteheads crowd or overlap")
    res = {"ts": ts, "bars": kids, "root": root, "label": label, "S": S, "u": u, "xs": xs, "y0": y0, "lead": lead, "bounds": bounds}
    # counts
    cnts = sorted((round(f_(t, "x"), 1), (t.text or "").strip(), t.get("fill")) for t in root.iter(NS + "text") if t.get("class") == "cnt")
    if root.get("data-counts") == "1":
        want = []
        for bi_, bar in enumerate(kids):
            a = bounds[bi_]
            on = {}
            t = F(0)
            for e in bar["events"]:
                on[t] = True
                t += e["dur"]
            step = F(3, 2) if ts and ts[1] == 8 else F(1)
            tt = F(0)
            while tt < bar["dur_width"]:
                if tt not in on and not bar["gaps"]:
                    on[tt] = False
                tt += step
            for tt, o_ in on.items():
                want.append((round(a + lead + float(tt) * u, 1), count_label(ts or (4, 4), tt), "#000" if o_ else "#999"))
        want = sorted(want)
        if len(want) != len(cnts) or any(abs(a_[0] - b_[0]) > 0.15 or a_[1:] != b_[1:] for a_, b_ in zip(want, cnts)):
            errs.append(f"{label}: counts under the staff do not match the notation")
    elif cnts:
        errs.append(f"{label}: counts drawn but not announced")
    # words
    wds = sorted((f_(t, "x"), (t.text or "").strip(), text_w(t)) for t in root.iter(NS + "text") if t.get("class") == "wd")
    if root.get("data-words") == "1":
        want = []
        for bi_, bar in enumerate(kids):
            if bar["tokens"] is None or any(isinstance(t, tuple) for t in bar["tokens"]):
                continue
            i = 0
            for tid in bar["tokens"]:
                n = len(TOK[tid]["ev"])
                xs_ = [e["x"] for e in bar["events"][i:i + n]]
                want.append((sum(xs_) / n, TOK[tid]["word"]))
                i += n
        want.sort()
        if len(want) != len(wds) or any(abs(a_[0] - b_[0]) > 0.2 or a_[1] != b_[1] for a_, b_ in zip(want, wds)):
            errs.append(f"{label}: the words under the notation do not match the notes")
        for a_, b_ in zip(wds, wds[1:]):
            if a_[0] + a_[2] / 2 + 2 > b_[0] - b_[2] / 2:
                errs.append(f"{label}: words '{a_[1]}' and '{b_[1]}' run into each other")
    elif wds:
        errs.append(f"{label}: words drawn but not announced")
    check_extent(root, label, errs)
    return res


def line_tokens(res):
    """flat token list of a read line (bars joined, gaps kept)."""
    out = []
    for b in res["bars"]:
        out += b["tokens"] or []
    return out


def must_add(res, errs, ts=None):
    """every bar of a normal line adds up to the time signature."""
    ts = res["ts"] or ts
    if ts is None:
        errs.append(f"{res['label']}: no time signature to add up to")
        return
    T = F(TS_BEATS[ts])
    for b in res["bars"]:
        d = b["dur_events"] if (b["events"] or b["gaps"]) else b["dur_width"]
        if d != T:
            errs.append(f"{res['label']}: bar {b['bar_idx'] + 1} adds to {d}, not {T} for {tsname(ts)}")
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




# ---------------------------------------------------------------- extra CSS
# ================================================================ content data
DNAME = {1: "Say It, Clap It", 2: "Write It Right", 3: "Words to Notes", 4: "Meter Makers", 5: "Rhythm Ensemble"}
DTOPIC = {1: "Read rhythms, say them with fruit words, count sounds and silence",
          2: "Fill missing beats, add bar lines, write bars that add up, find the meter",
          3: "Dictation by reading: words to notes, notes to words, spot the mistake",
          4: "2/4, 3/4, 4/4 and 6/8: does the bar add up, and which meter is it?",
          5: "Compose a four-bar rhythm and read a three-part rhythm score"}
DGOAL = {1: "Students read rhythm notation, say it with the Fruit Stand words and count the sounds and the silence in a bar.",
         2: "Students make every bar add up: they fill gaps, add bar lines, write bars from a recipe and name the meter.",
         3: "Students turn word chants into notation and notation into chants, and find the one wrong note in a bar.",
         4: "Students check that bars add up in 2/4, 3/4 and 4/4, learn how 6/8 is counted and tell 3/4 from 6/8.",
         5: "Students compose a four-bar rhythm that follows rules and read a score where three parts play together."}

# step = (minutes, core?, heading, text); PG:key becomes "page N"
STEPS = {
    1: [(3, True, "Welcome and goal", "Say: <span class=say>“Today you will read rhythms the way you read words. Every rhythm has a word: pear, ap-ple, plum. Say the word and you have the rhythm.”</span> "
                                      "Hand out the Rhythm Chart (PG:ref) and Day 1 Sheet A (PG:d1a)."),
        (8, True, "Read the chart aloud", "Read the chart from the top left, one box at a time. Say the word once and let the class repeat it. Then count steadily: "
                                          "<span class=say>“1, 2, 3, 4”</span>, about one number a second (use the second hand of a clock), while everyone taps a finger on the desk for each number. "
                                          "If a student plays in band or choir, ask them to lead the taps; if not, you count and the class says the words."),
        (14, True, "Sheet A", "Read the directions aloud. Part A: students write the words under each bar (copy them from the chart) and say each line quietly to themselves. "
                              "Part B: they count the sounds in each bar. Answers: PG:k1."),
        (6, False, "Chant relay", "Choose four students. Each reads one line from Part A aloud, in words, while the class taps the beat on their desks and you count “1, 2, 3, 4” slowly. "
                                  "A rest is a silent beat: everyone holds still."),
        (11, False, "Sheet B", "Hand out Sheet B (PG:d1b). Part A counts silent beats. Part B matches five rhythms to five chants. Finishers check each other’s answers with the chart."),
        (2, True, "Exit ticket", "Hand out the exit tickets (PG:tix, cut apart) and collect one from each student at the door.")],
    2: [(3, True, "Warm-up: beats in a bar", "Say: <span class=say>“A time signature tells how many beats are in each bar. The top number is the beats: 4/4 has four, 3/4 has three, 2/4 has two.”</span> "
                                             "Ask: “How many beats in a bar of 3/4?” (three). Hand out Day 2 Sheet A (PG:d2a)."),
        (6, True, "Add it up", "Look at the Beats column of the Rhythm Chart (PG:ref). Call out a few notes and have the class say how many beats each is worth: pear (1), plum (2), peach (3), melon (4), ap-ple (1). "
                               "Say: <span class=say>“Every bar has to add up to the top number. That is the only rule today.”</span>"),
        (14, True, "Sheet A", "Part A: fill the gap in each line. Students first write how many beats the gap is, then write any rhythm that fits. Part B: add the missing bar lines. Answers: PG:k2."),
        (7, False, "Bar builders", "Students pair up. One partner says a time signature; the other says chart words that fill one bar (for 4/4: “plum, pear, pear”). Switch. Use the Beats column to settle any disagreement."),
        (12, False, "Sheet B", "Hand out Sheet B (PG:d2b). Part A: write one bar from a recipe. Part B: name the meter of each rhythm from its bar sums."),
        (2, True, "Exit ticket", "Hand out the exit tickets (PG:tix) and collect them at the door.")],
    3: [(3, True, "Warm-up: words are rhythms", "Say a few chart words and ask the class to clap them back: <i>pear, ap-ple, plum, wa-ter-mel-on</i>. "
                                                 "Say: <span class=say>“Today you take dictation by reading: a chant in words turns into notes, and notes turn back into words.”</span>"),
        (7, True, "How the words map", "Open the Rhythm Chart (PG:ref). Point out that one word is one box: “ap-ple” is two eighth notes, “plum –” is a half note (the dash means hold). "
                                       "Rests are in brackets: “(shh)” is a silent beat. Hand out Day 3 Sheet A (PG:d3a)."),
        (14, True, "Sheet A", "Part A: students read each chant and write the notes on the empty staff. Part B: they pick which of three rhythms matches the chant. Answers: PG:k3."),
        (8, False, "Partner dictation", "Partners sit side by side. One reads a chant from Sheet A aloud, slowly and in words; the other claps it back. Then they swap. Notice who needs the chart."),
        (10, False, "Sheet B", "Hand out Sheet B (PG:d3b). Part A: spot the one note that does not match its word. Part B: read two-bar chants and write them."),
        (2, True, "Exit ticket", "Hand out the exit tickets (PG:tix) and collect them at the door.")],
    4: [(3, True, "Warm-up: counting", "Count aloud together “1, 2, 3, 4” and then “1, 2, 3”. Say: <span class=say>“The top number of a time signature tells how many beats are in a bar.”</span> "
                                       "Hand out Day 4 Sheet A (PG:d4a)."),
        (8, True, "Two kinds of beat", "Read this aloud: <span class=say>“In 2/4, 3/4 and 4/4 the beat is a quarter note. In 6/8 there are six eighth notes in a bar, but we feel two big beats, each made of three eighths. "
                                       "We count 6/8 like this: 1 la li, 2 la li.”</span> Have the class say “1 la li, 2 la li” together three times, tapping on each number."),
        (14, True, "Sheet A", "Part A: decide if each bar adds up, is too full or is too empty. Part B: tell 3/4 from 6/8. Answers: PG:k4."),
        (6, False, "Walk the meter", "Students stand. Everyone steps once on each number while you count “1, 2, 3, 4”, then “1, 2, 3”, then “1 la li, 2 la li” (step only on 1 and 2). Sit down quietly."),
        (11, False, "Sheet B", "Hand out Sheet B (PG:d4b). Part A: read 6/8 rhythms and write their words. Part B: write 6/8 bars from a recipe."),
        (2, True, "Exit ticket", "Hand out the exit tickets (PG:tix) and collect them at the door.")],
    5: [(3, True, "Warm-up: round of words", "Go around the room: each student says one chart word aloud, in order, with no repeats until the class has said ten different ones. Hand out Day 5 Sheet A (PG:d5a)."),
        (5, True, "The rules of composing", "Read the rules box on Sheet A aloud. Say: <span class=say>“A composer is a person who writes music down. Your rhythm must follow the rules and add up to four beats in every bar.”</span>"),
        (15, True, "Sheet A: compose", "Students write a four-bar rhythm in 4/4, check each bar’s beats, write the words under it and trade with a neighbor to check the rules. Answers vary: use the checklist (PG:k5)."),
        (10, True, "Sheet B: the score", "Hand out Sheet B (PG:d5b). Students read the three-part score and answer the four questions. Answers: PG:k5."),
        (8, False, "Perform the ensemble", "Make three groups. Each group chants one part of the score (the words are printed under the notes) while you count “1, 2, 3, 4” slowly. Do it twice, then swap parts."),
        (3, True, "Exit ticket", "Hand out the exit tickets (PG:tix) and collect them at the door.")],
}
MIN_FULL = {d: sum(s[0] for s in STEPS[d]) for d in STEPS}
MIN_SHORT = {d: sum(s[0] for s in STEPS[d] if s[1]) for d in STEPS}
ALL_LO, ALL_HI = min(MIN_SHORT.values()), max(MIN_FULL.values())
NEED = {1: "Pencils, the Rhythm Chart, Day 1 sheets, exit tickets. A clock with a second hand.",
        2: "Pencils, the Rhythm Chart, Day 2 sheets, exit tickets.",
        3: "Pencils, the Rhythm Chart, Day 3 sheets, exit tickets.",
        4: "Pencils, the Rhythm Chart, Day 4 sheets, exit tickets.",
        5: "Pencils, the Rhythm Chart, Day 5 sheets, exit tickets."}

# ---------------------------------------------------------------- the rhythms on every sheet (bars of token ids)
T44, T34, T24, T68 = (4, 4), (3, 4), (2, 4), (6, 8)
EXP = {}          # uid -> dict(bars, ts, mode) what the drawn line must read back as
LINES = {}        # uid -> svg text


def mk(uid, bars, ts, mode="normal", **kw):
    """draw one line and register what it must read back as. mode: normal (every bar adds up), wrong (bars may not add up), blank, gap, cont (no inner bar lines)."""
    svgt = line_svg(bars, ts, uid, **kw)
    assert uid not in LINES or LINES[uid] == svgt, uid
    LINES[uid] = svgt
    EXP[uid] = {"bars": [list(b) for b in bars], "ts": ts, "mode": mode, "kw": kw}
    return svgt


def blank(uid, ts, nb, w=510.0, S=6.4):
    T = TS_BEATS[ts]
    return mk(uid, [[("blank", F(T))] for _ in range(nb)], ts, mode="blank", w=w, S=S)


# Day 1 ---------------------------------------------------------------
D1A = [([["Q", "P", "Q", "Q"], ["H", "Q", "R"]], T44),
       ([["P", "P", "H"], ["Q", "R", "P", "Q"]], T44),
       ([["S4", "Q", "H"], ["P", "S4", "Q", "Q"]], T44),
       ([["E16", "S16E", "H"], ["ER1", "ER2", "H"]], T44)]
D1A_B = [([["Q", "R", "P", "Q"], ["H", "P", "R"]], T44),
         ([["Q", "P", "Q"], ["D"]], T34),
         ([["S4", "Q"], ["P", "R"]], T24),
         ([["E16", "Q", "H"], ["SYN", "R", "R"]], T44)]
D1B_A = [([["Q", "R", "Q", "R"], ["HR", "Q", "Q"]], T44),
         ([["ER1", "ER2", "P", "Q"], ["Q", "R", "H"]], T44),
         ([["R", "P", "Q"], ["HR", "Q"]], T34),
         ([["P", "Q", "R", "R"], ["Q", "R", "P", "Q"]], T44)]
D1B_M = [["Q", "Q", "P", "Q"], ["P", "Q", "H"], ["S4", "Q", "R", "Q"], ["DQE", "Q", "Q"], ["Q", "SYN", "Q"]]
D1B_ORDER = [3, 0, 4, 2, 1]            # printed chant letters A-E are D1B_M indexes in this order

# Day 2 ---------------------------------------------------------------
D2A_GAP = [([["Q", "Q", ("gap", F(2))], ["H", "Q", "Q"]], T44, ["H"]),
           ([["P", ("gap", F(1)), "H"], ["Q", "Q", "P", "Q"]], T44, ["Q"]),
           ([["Q", "P", ("gap", F(1))], ["D"]], T34, ["R"]),
           ([[("gap", F(2)), "Q"], ["Q", "R", "Q"]], T34, ["P", "Q"]),
           ([["Q", ("gap", F(1))], ["P", "Q"], ["H"]], T24, ["S4"]),
           ([["S4", ("gap", F(3))], ["W"]], T44, ["D"])]
D2A_BARS = [([["Q", "Q", "H"], ["P", "Q", "R", "Q"], ["H", "H"]], T44),
            ([["Q", "P", "Q"], ["D"], ["H", "Q"], ["Q", "Q", "Q"]], T34),
            ([["P", "P"], ["Q", "R"], ["H"], ["P", "Q"]], T24)]
D2B_RECIPE = [(T44, ["H", "Q", "Q"], "a half note (plum) and two quarter notes (pear, pear)"),
              (T34, ["P", "R", "Q"], "a pair of eighths (ap-ple), a quarter rest and a quarter note"),
              (T24, ["S4", "Q"], "four sixteenth notes (wa-ter-mel-on) and a quarter note"),
              (T44, ["DQE", "H"], "a dotted quarter and eighth (or-ange) and a half note"),
              (T34, ["H", "R"], "a half note and a quarter rest"),
              (T44, ["SYN", "R", "Q"], "syncopation (ba-NA-na), a quarter rest and a quarter note")]
D2B_METER = [[["Q", "P"], ["H"]], [["Q", "Q", "Q"], ["H", "Q"]], [["P", "Q", "H"], ["Q", "R", "Q", "Q"]], [["D"], ["Q", "Q", "Q"]]]

# Day 3 ---------------------------------------------------------------
D3A_WRITE = [(T44, [["Q", "Q", "P", "Q"]]), (T44, [["P", "H", "R"]]), (T34, [["Q", "S4", "R"]]), (T44, [["SYN", "DQE"]])]
D3A_PICK = [(T44, ["Q", "P", "H"], [["Q", "Q", "H"], ["P", "Q", "H"]], 1),
            (T34, ["Q", "S4", "R"], [["Q", "P", "R"], ["R", "S4", "Q"]], 2),
            (T44, ["SYN", "Q", "Q"], [["P", "P", "Q", "Q"], ["DQE", "Q", "Q"]], 0)]
# (ts, correct bar, [wrong bar, wrong bar], position of the correct answer among A/B/C)
D3B_SPOT = [(T44, ["Q", "P", "H"], ["Q", "R", "H"]), (T34, ["P", "Q", "Q"], ["P", "S4", "Q"]), (T44, ["H", "Q", "R"], ["HR", "Q", "R"])]
D3B_WRITE = [(T44, [["P", "Q", "H"], ["Q", "R", "S4", "Q"]]), (T44, [["SYN", "H"], ["DQE", "P", "Q"]]), (T34, [["Q", "P", "Q"], ["H", "R"]])]

# Day 4 ---------------------------------------------------------------
D4A_ADD = [(T44, ["Q", "P", "H"]), (T34, ["Q", "Q", "Q", "Q"]), (T24, ["Q"]), (T44, ["H", "Q"]), (T34, ["D", "Q"]), (T24, ["P", "Q"])]
D4A_PICK = [["Q", "Q", "Q"], ["B1", "B1"], ["Q", "P", "Q"], ["B3", "BQE"], ["B3", "B1"], ["H", "Q"]]
D4B_READ = [(T68, [["B1", "B3"], ["BQE", "B1"]]), (T68, [["B3", "B3"], ["B1", "BQE"]]), (T68, [["BQE", "B3"], ["B1", "B1"]])]
D4B_WRITE = [(T68, ["B3", "B1"], 1), (T68, ["BQE", "B1"], 2)]      # recipe tokens, number of bars to write (the recipe fills the first of 2 bars; any order)

# Day 5 ---------------------------------------------------------------
D5_SAMPLE = [["Q", "P", "H"], ["SYN", "R", "Q"], ["S4", "Q", "H"], ["P", "Q", "R", "Q"]]
D5_RULES = "at least one rest, one pair or group of beamed notes (ap-ple or wa-ter-mel-on), and one note held for two beats or more (plum, peach or melon)"
ENS = {"Part 1 · Pears": [[["Q", "Q", "Q", "Q"], ["Q", "Q", "Q", "Q"]], [["Q", "Q", "Q", "Q"], ["Q", "Q", "Q", "Q"]]],
       "Part 2 · Apples": [[["P", "P", "P", "P"], ["P", "P", "H"]], [["P", "P", "P", "P"], ["P", "R", "H"]]],
       "Part 3 · Plums": [[["W"], ["H", "H"]], [["H", "H"], ["W"]]]}

# Early finishers and exit tickets ---------------------------------------
EF_WRONG = (T34, [["Q", "P", "Q"], ["H", "Q"], ["Q", "Q", "Q", "Q"], ["D"]])
EF_SILENT = (T44, [["Q", "R", "P", "R"], ["HR", "Q", "R"], ["R", "R", "H"], ["P", "Q", "R", "Q"]])
TIX = {1: (T44, ["Q", "P", "R", "Q"]), 2: (T34, ["Q", ("gap", F(2))]), 3: (T44, ["P", "H", "R"]), 4: (None, ["B3", "B1"]), 5: (T44, ["Q", "R", "P", "R"])}


# ---------------------------------------------------------------- derived answers (pure functions of the data)
def beats_name(n):
    return "beat" if n == 1 else "beats"


def meter_of(bars):
    """time signature a set of full bars is written in."""
    durs = {bar_dur(b) for b in bars}
    assert len(durs) == 1, bars
    d = int(next(iter(durs)))
    compound = any(t in COMPOUND for b in bars for t in b)
    if compound:
        return T68
    return {2: T24, 3: T34, 4: T44}[d]


def verdict(ts, bar):
    d, T = bar_dur(bar), F(TS_BEATS[ts])
    return ("adds up", d) if d == T else (("too many", d) if d > T else ("too few", d))


def gap_beats(bar):
    return next(t[1] for t in bar if isinstance(t, tuple))


def fill_bar(bar, sample):
    return [x for t in bar for x in (sample if isinstance(t, tuple) else [t])]


def tutti():
    """number of moments when all three ensemble parts start a note together, and the list of those beat positions (1-based, with the beat name)."""
    ons = []
    for part in ENS.values():
        s, t = set(), F(0)
        for system in part:
            for bar in system:
                for tid in bar:
                    for kind, _ in TOK[tid]["ev"]:
                        if not kind.startswith("r"):
                            s.add(t)
                        t += KDUR[kind]
        ons.append(s)
    common = sorted(set.intersection(*ons))
    return common


def ens_rests():
    out = []
    for name, part in ENS.items():
        t = F(0)
        for bi, bar in enumerate([b for sysm in part for b in sysm], 1):
            if any(k.startswith("r") for tid in bar for k, _ in TOK[tid]["ev"]):
                out.append((name.split(" · ")[0] + " " + name.split(" · ")[1], bi))
    return out


def beat_name(t):
    bar, rem = divmod(t, 4)
    return f"bar {int(bar) + 1}, beat {int(rem) + 1}"


# ---------------------------------------------------------------- html pieces
CSS_EXTRA = """
.it { display: flex; gap: 8pt; margin: 0 0 var(--ig, 7pt); align-items: flex-start; break-inside: avoid; }
.it .no { font-family: 'Oswald'; font-weight: 700; flex: 0 0 15pt; font-size: 13pt; color: ACCENT; line-height: 1.1; padding-top: 2pt; }
.it .bd { flex: 1; min-width: 0; }
.it .bd svg.ns { margin: 0 0 1pt; }
.part2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13pt; letter-spacing: .03em; margin: var(--pt, 8pt) 0 3pt; }
.part2 span { color: ACCENT; }
.part2 small { font-family: 'Source Sans 3'; font-weight: 400; text-transform: none; font-size: 10.5pt; letter-spacing: 0; margin-left: 6pt; }
.wr { display: flex; align-items: flex-end; gap: 5pt; font-size: 10.5pt; margin: 2pt 0 3pt; }
.wr b { font-weight: 600; white-space: nowrap; }
.wr span { flex: 1; border-bottom: 1pt solid #000; height: 13pt; }
.ans2 { display: flex; gap: 12pt; align-items: center; font-size: 10.8pt; margin: 1pt 0 0; flex-wrap: wrap; }
.ans2 .bx { display: inline-block; width: 30pt; height: 17pt; border: 1.3pt solid #000; border-radius: 4pt; vertical-align: middle; margin-left: 3pt; }
.ans2 .bw { display: inline-block; width: 62pt; height: 15pt; border-bottom: 1pt solid #000; vertical-align: bottom; margin-left: 3pt; }
.chantbox { border: 1.4pt solid #000; border-radius: 8pt; padding: 5pt 9pt; font-family: 'Source Sans 3'; font-weight: 600; font-size: 11.5pt; color: ACCENT; margin: 0 0 2pt; letter-spacing: .01em; }
.opts { display: flex; gap: 8pt; }
.opts > div { flex: 1; min-width: 0; border: 1.2pt solid #000; border-radius: 7pt; padding: 3pt 4pt 1pt; position: relative; }
.opts .lt { position: absolute; left: 4pt; top: 2pt; font-family: 'Oswald'; font-weight: 700; font-size: 10pt; color: ACCENT; }
.rule2 { border: 1.4pt solid #000; border-radius: 8pt; padding: 6pt 10pt; font-size: 10.6pt; line-height: 1.3; margin: 3pt 0 5pt; background: TINT; }
.rule2 b.k { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .05em; color: ACCENT; font-size: 10pt; }
.refg { display: grid; grid-template-columns: repeat(3, 1fr); gap: 7pt 8pt; margin-top: 4pt; }
.rc { border: 1.4pt solid #000; border-radius: 8pt; padding: 3pt 5pt 3pt; }
.rc .nm { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 8.6pt; letter-spacing: .04em; line-height: 1.1; }
.rc .wd2 { font-family: 'Source Sans 3'; font-weight: 700; font-size: 12pt; color: ACCENT; line-height: 1.1; }
.rc .bt { font-family: 'Oswald'; font-weight: 500; font-size: 9pt; text-transform: uppercase; letter-spacing: .05em; float: right; margin-top: 2pt; }
.kline { margin: 0 0 var(--kg, 5pt); break-inside: avoid; }
.kcol { display: grid; grid-template-columns: 1fr 1fr; gap: 3pt 16pt; }
.klab { font-family: 'Oswald'; font-weight: 700; font-size: 9.5pt; letter-spacing: .03em; margin: 0 0 1pt; }
.klab span { color: ACCENT; }
.kv2 { font-size: 10.2pt; display: flex; gap: 5pt; margin: 0 0 2pt; align-items: baseline; }
.kv2 b { font-family: 'Oswald'; font-weight: 700; flex: 0 0 auto; }
.kv2 span { color: ACCENT; font-weight: 700; }
.tkg { display: grid; grid-template-columns: 1fr 1fr; gap: 9pt 12pt; flex: 1; grid-auto-rows: 1fr; margin-top: 5pt; }
.tk { border: 1.6pt dashed #000; border-radius: 10pt; padding: 7pt 11pt 6pt; display: flex; flex-direction: column; min-height: 0; }
.tk .th { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; letter-spacing: .04em; margin: 0 0 3pt; }
.tk .th span { background: ACCENT; color: #fff; border-radius: 3pt; padding: 0 5pt 1pt; margin-left: 5pt; font-size: 9pt; }
.tk .qq { font-size: 11.2pt; line-height: 1.25; margin: 3pt 0 3pt; }
.tk .nm2 { display: flex; gap: 5pt; align-items: flex-end; font-size: 10.5pt; }
.tk .nm2 span { flex: 1; border-bottom: 1pt solid #000; height: 13pt; }
.cover .panel2 { width: 7.3in; background: ACCENT; border-radius: 14pt; padding: 0.3in; display: flex; align-items: center; justify-content: center; }
.cover .panel2 .card { background: #fff; border-radius: 10pt; width: 6.3in; padding: 0.1in 0.12in; }
.sp .steps li { font-size: 12.4pt; line-height: 1.36; margin-bottom: 12pt; }
.tagc{display:inline-block;font-family:Oswald;font-weight:700;font-size:8.5pt;letter-spacing:.08em;border-radius:3pt;padding:0 5pt 1pt;margin-left:6pt;vertical-align:1pt}
.tagc.core{background:#000;color:#fff}.tagc.op{border:1.2pt solid #000}
.main{padding-bottom:8pt}
.rm .it{margin-bottom:calc(var(--ig,7pt) + var(--x))} .rm .part2{margin-top:calc(8pt + var(--x))}
.rm .wr span{height:calc(13pt + var(--x)*.7)} .rm .fl{margin-bottom:calc(7pt + var(--x)*.8)} .rm .fl span{height:calc(14pt + var(--x)*.5)}
.rm .ln2{height:calc(22pt + var(--x))} .rm .ans2{margin-top:calc(var(--x)*.4)} .rm .doc li{margin-bottom:calc(var(--x)*.4)}
.rm .klab{margin-top:calc(var(--x)*.5)} .rm .kv2{font-size:12.5pt;margin-bottom:5pt}
.sp .meta > div { font-size: 11pt; }
.ln2 { border-bottom: 1pt solid #000; height: 22pt; }
.big p, .big li { font-size: 13pt !important; line-height: 1.45 !important; } .big h2 { font-size: 15pt; margin-top: 16pt; }
.gl table.t td { padding: 4pt 5pt; font-size: 10pt; }
""".replace("ACCENT", ACCENT).replace("TINT", TINT)
CSS = CSS + CSS_EXTRA

PLAN = ["cover", "teacher", "start", "glance", "ref",
        "d1s", "d1a", "d1b", "d2s", "d2a", "d2b", "d3s", "d3a", "d3b", "d4s", "d4a", "d4b", "d5s", "d5a", "d5b",
        "early", "tix", "report", "k1", "k2", "k3", "k4", "k5", "k6", "terms"]
IX = {k: i + 1 for i, k in enumerate(PLAN)}
TOTAL = len(PLAN)
PAGE_NAMES = {"start": "Sub start page", "glance": "Days at a glance", "ref": "Rhythm chart", "d1s": "Day 1 sub script", "d2a": "Day 2 Sheet A",
              "d3a": "Day 3 Sheet A", "d4s": "Day 4 sub script", "d5b": "Day 5 Sheet B", "tix": "Exit tickets", "k2": "Answer key, Day 2",
              "early": "Early finishers", "report": "Day report", "d1a": "Day 1 Sheet A", "k4": "Answer key, Day 4"}


def pg(k):
    return f"page {IX[k]}"


def fill_pages(t):
    return re.sub(r"PG:(\w+)", lambda m: pg(m.group(1)), t)


def pcls(h, c):
    return h.replace('<section class="page"', f'<section class="page {c}"', 1)


def prange(a, b):
    return f"{IX[a]}–{IX[b]}"


def ak_right(d):
    return f"Answer key on {pg(f'k{d}')}"


def sheet(d, sb, inner, n, watermark=False, cls=""):
    return pcls(page(f"Rhythm & Notation Sub Plans · Day {d} · Sheet {sb.upper()}", f"DAY {d}", f"Sheet {sb.upper()}", inner, n, watermark, name=True,
                     right=ak_right(d), title=DNAME[d]), cls)


def item(no, body, ig=None):
    st = f' style="--ig:{ig}pt"' if ig else ""
    return f'<div class="it"{st}><div class="no">{no}</div><div class="bd">{body}</div></div>'


def part(label, small=""):
    return f'<div class="part2">{label}<span> ·</span>{f"<small>{small}</small>" if small else ""}</div>'


def wr(label, n=1):
    return "".join(f'<div class="wr"><b>{label}</b><span></span></div>' for _ in range(n))


def ansbox(label):
    return f'<span>{label}<span class="bx"></span></span>'


def ruleb(k, text):
    return f'<div class="rule2"><b class="k">{k}</b> {text}</div>'


# ---------------------------------------------------------------- Rhythm chart (student reference)
BEATS_TXT = {"Q": "1 beat", "R": "1 beat of silence", "H": "2 beats", "HR": "2 beats of silence", "D": "3 beats", "W": "4 beats", "P": "1 beat", "S4": "1 beat",
             "E16": "1 beat", "S16E": "1 beat", "DQE": "2 beats", "SYN": "2 beats", "ER1": "1 beat", "ER2": "1 beat",
             "B1": "1 beat in 6/8", "B3": "1 beat in 6/8", "BQE": "1 beat in 6/8"}


def ref_page(n, watermark=False):
    cells = []
    for i, tid in enumerate(SIMPLE + COMPOUND):
        ts = T68 if tid in COMPOUND else None
        svgt = mk(f"ref-{tid}", [[tid]], ts, mode="free", w=162.0, S=4.7, counts=True, clef=False, final=False)
        cells.append(f'<div class="rc"><div class="nm">{TOK[tid]["name"]}</div>{svgt}'
                     f'<div><span class="bt">{BEATS_TXT[tid]}</span><span class="wd2">{escape(TOK[tid]["word"])}</span></div></div>')
    inner = (f'<div class="how">Say the word, tap the beat. Numbers under the notes are the counts. Grey numbers are beats that are held or silent. '
             f'In 2/4, 3/4 and 4/4 the beat is a quarter note; in 6/8 there are two beats of three eighths (1 la li, 2 la li).</div>'
             f'<div class="refg">{"".join(cells)}</div>'
             f'<div class="rule2" style="margin-top:6pt"><b class="k">Rules</b> A bar holds as many beats as the top number says. 4/4 = 4 beats, 3/4 = 3, 2/4 = 2, 6/8 = 2 big beats (6 eighths). '
             f'A dash after a word means hold. A word in brackets, (shh), is a silent beat: show it with a still hand.</div>')
    return page("Rhythm & Notation Sub Plans · The Fruit Stand rhythm words", "CHART", "keep it handy", inner, n, watermark, name=False, right="Use on every day", title="Rhythm Chart")


# ---------------------------------------------------------------- Day 1
def d1a_page(n, watermark=False):
    rows = [part("Part A · Say it, clap it", "Write the words from the chart under each bar. Then say the line quietly.")]
    for i, (bars, ts) in enumerate(D1A, 1):
        rows.append(item(i, mk(f"d1a-A{i}", bars, ts, w=505.0, S=5.6, counts=True) + f'<div class="wr"><b>Bar 1:</b><span></span><b>Bar 2:</b><span></span></div>', 4))
    rows.append(part("Part B · How many sounds?", "Count the notes you would clap in each bar. A rest or a held beat is not a sound."))
    for i, (bars, ts) in enumerate(D1A_B, 1):
        rows.append(item(i, mk(f"d1a-B{i}", bars, ts, w=400.0, S=5.2) + f'<div class="ans2">{ansbox("Bar 1: sounds")}{ansbox("Bar 2: sounds")}</div>', 5))
    return sheet(1, "a", "".join(rows), n, watermark)


def d1b_page(n, watermark=False):
    rows = [part("Part A · Sound and silence", "Count the beats of silence in each bar (rests only). Write the number.")]
    for i, (bars, ts) in enumerate(D1B_A, 1):
        rows.append(item(i, mk(f"d1b-A{i}", bars, ts, w=480.0, S=5.2) + f'<div class="ans2">{ansbox("Bar 1: silent beats")}{ansbox("Bar 2: silent beats")}</div>', 3))
    rows.append(part("Part B · Match the chant", "Write the letter of the chant that matches each rhythm."))
    chants = "".join(f'<div class="chantbox"><b style="color:#000;font-family:Oswald">{"ABCDE"[i]}</b> &nbsp;{escape(chant(D1B_M[j]))}</div>' for i, j in enumerate(D1B_ORDER))
    rows.append(f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:4pt 10pt;margin-bottom:5pt">{chants}</div>')
    for i, bar in enumerate(D1B_M, 1):
        rows.append(item(i, f'<div style="display:flex;gap:10pt;align-items:center">{mk(f"d1b-B{i}", [bar], T44, w=400.0, S=4.8)}<span>Chant: <span class="bx" style="display:inline-block;width:30pt;height:17pt;border:1.3pt solid #000;border-radius:4pt;vertical-align:middle"></span></span></div>', 1))
    return sheet(1, "b", "".join(rows), n, watermark)


# ---------------------------------------------------------------- Day 2
def d2a_page(n, watermark=False):
    rows = [part("Part A · Fill the gap", "Write how many beats the dashed box is worth. Then write any rhythm in it that makes the bar add up.")]
    for i, (bars, ts, _) in enumerate(D2A_GAP, 1):
        rows.append(item(i, mk(f"d2a-A{i}", bars, ts, mode="gap", w=500.0, S=5.6) + f'<div class="ans2">{ansbox("Beats in the gap")}</div>', 4))
    rows.append(part("Part B · Add the bar lines", "Draw the missing bar lines so every bar adds up to the time signature."))
    for i, (bars, ts) in enumerate(D2A_BARS, 1):
        rows.append(item(i, mk(f"d2a-B{i}", bars, ts, mode="cont", barlines=False, w=500.0, S=5.6), 3))
    return sheet(2, "a", "".join(rows), n, watermark)


def d2b_page(n, watermark=False):
    rows = [part("Part A · Write a bar that adds up", "Use ALL the notes in the recipe, in any order, in one bar.")]
    for i, (ts, toks, rec) in enumerate(D2B_RECIPE, 1):
        rows.append(item(i, f'<div style="font-size:10.8pt;margin:0 0 1pt">Write one bar of <b>{tsname(ts)}</b> with {rec}.</div>' + blank(f"d2b-A{i}", ts, 1, w=300.0, S=5.4), 3))
    rows.append(part("Part B · Name the meter", "Add up the beats in each bar. Circle 2/4, 3/4 or 4/4."))
    for i, bars in enumerate(D2B_METER, 1):
        rows.append(item(i, f'<div style="display:flex;gap:12pt;align-items:center">{mk(f"d2b-B{i}", bars, None, mode="free", w=330.0, S=5.2)}'
                            f'<span class="ch" style="display:flex;gap:6pt;font-size:12pt">{circ("2/4")}{circ("3/4")}{circ("4/4")}</span></div>', 4))
    return sheet(2, "b", "".join(rows), n, watermark)


# ---------------------------------------------------------------- Day 3
def d3a_page(n, watermark=False):
    rows = [part("Part A · Words to notes", "Read the chant. Write the rhythm on the staff. Each bar must add up.")]
    for i, (ts, bars) in enumerate(D3A_WRITE, 1):
        ch = "  |  ".join(chant(b) for b in bars)
        rows.append(item(i, f'<div class="chantbox">{tsname(ts)} &nbsp;{escape(ch)}</div>' + blank(f"d3a-A{i}", ts, len(bars), w=330.0 if len(bars) == 1 else 480.0, S=5.2), 3))
    rows.append(part("Part B · Which one matches?", "Read the chant. Circle the rhythm that matches it: A, B or C."))
    for i, (ts, good, bad, pos) in enumerate(D3A_PICK, 1):
        opts = list(bad)
        opts.insert(pos, good)
        cells = "".join(f'<div><span class="lt">{"ABC"[j]}</span>{mk(f"d3a-B{i}{"ABC"[j]}", [b], ts, w=158.0, S=4.2, clef=False)}</div>' for j, b in enumerate(opts))
        rows.append(item(i, f'<div class="chantbox" style="margin-bottom:3pt">{tsname(ts)} &nbsp;{escape(chant(good))}</div><div class="opts">{cells}</div>', 5))
    return sheet(3, "a", "".join(rows), n, watermark)


def d3b_page(n, watermark=False):
    rows = [part("Part A · Spot the mistake", "The chant is right, but the notes have one mistake. Write the number of the word that does not match, and the word the notes really show.")]
    for i, (ts, good, bad) in enumerate(D3B_SPOT, 1):
        rows.append(item(i, f'<div class="chantbox">{tsname(ts)} &nbsp;{escape(chant(good))}</div>' + mk(f"d3b-A{i}", [bad], ts, w=400.0, S=5.4)
                       + f'<div class="ans2">{ansbox("Word number")}<span>The notes show: <span class="bw"></span></span></div>', 4))
    rows.append(part("Part B · Read it, write it", "Read each two-bar chant twice, then write it on the staff."))
    for i, (ts, bars) in enumerate(D3B_WRITE, 1):
        ch = "  |  ".join(chant(b) for b in bars)
        rows.append(item(i, f'<div class="chantbox">{tsname(ts)} &nbsp;{escape(ch)}</div>' + blank(f"d3b-B{i}", ts, 2, w=480.0, S=5.2), 3))
    return sheet(3, "b", "".join(rows), n, watermark)


# ---------------------------------------------------------------- Day 4
def d4a_page(n, watermark=False):
    rows = [part("Part A · Does it add up?", "Count the beats in each bar. Circle what is true, and write how many beats you counted.")]
    cells = []
    for i, (ts, bar) in enumerate(D4A_ADD, 1):
        cells.append(item(i, mk(f"d4a-A{i}", [bar], ts, mode="wrong", w=245.0, S=4.9)
                          + f'<div style="font-size:10pt;display:flex;gap:3pt;flex-wrap:wrap">{circ("adds up")}{circ("too many")}{circ("too few")}</div>'
                          + f'<div class="ans2" style="font-size:10pt">{ansbox("Beats counted")}</div>', 4))
    rows.append(f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:6pt 10pt">{"".join(cells)}</div>')
    rows.append(part("Part B · 3/4 or 6/8?", "Both have the same length. Look at how the notes are grouped. Circle the time signature."))
    cells = []
    for i, bar in enumerate(D4A_PICK, 1):
        cells.append(item(i, mk(f"d4a-B{i}", [bar], None, mode="free", w=245.0, S=4.9) + f'<div style="display:flex;gap:8pt;font-size:11pt">{circ("3/4")}{circ("6/8")}</div>', 4))
    rows.append(f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:6pt 10pt">{"".join(cells)}</div>')
    return sheet(4, "a", "".join(rows), n, watermark)


def d4b_page(n, watermark=False):
    rows = [part("Part A · Read 6/8", "Count “1 la li, 2 la li”. Write the chant words under each bar.")]
    for i, (ts, bars) in enumerate(D4B_READ, 1):
        rows.append(item(i, mk(f"d4b-A{i}", bars, ts, w=505.0, S=5.8, counts=True) + '<div class="wr"><b>Bar 1:</b><span></span><b>Bar 2:</b><span></span></div>', 5))
    rows.append(part("Part B · Write 6/8", "Use ALL the words in the recipe in one bar of 6/8, in any order."))
    for i, (ts, toks, nbars) in enumerate(D4B_WRITE, 1):
        ws = " and ".join(f"<b>{TOK[t]['word']}</b> ({TOK[t]['name']})" for t in toks)
        rows.append(item(i, f'<div style="font-size:10.8pt;margin:0 0 1pt">Write one bar of <b>6/8</b> with {ws}.</div>' + blank(f"d4b-B{i}", ts, 1, w=300.0, S=5.4), 4))
    rows.append(part("Part C · Think it through"))
    rows.append('<div style="font-size:10.8pt;margin:2pt 0 2pt">1. How many beats does a bar of 6/8 have when you count “1 la li, 2 la li”? ' + ansbox("") + '</div>'
                '<div style="font-size:10.8pt;margin:4pt 0 2pt">2. How many eighth notes fit in one bar of 6/8? ' + ansbox("") + '</div>')
    return sheet(4, "b", "".join(rows), n, watermark)


# ---------------------------------------------------------------- Day 5
def d5a_page(n, watermark=False):
    rules = (f'<div class="rule2"><b class="k">Composer’s rules</b> Write four bars of 4/4. Your rhythm must have {D5_RULES}. Every bar must add up to 4 beats. '
             f'Then check each bar and write the beats below.</div>')
    rows = [rules, part("Part A · Write your rhythm")]
    rows.append(blank("d5a-A1", T44, 4, w=510.0, S=6.4))
    rows.append('<div class="ans2" style="margin-top:3pt">Beats in bar 1 ' + '<span class="bx"></span> bar 2 <span class="bx"></span> bar 3 <span class="bx"></span> bar 4 <span class="bx"></span> &nbsp; Total beats <span class="bx"></span></div>')
    rows.append(part("Part B · Write the words", "Write the chant words for each bar."))
    rows.append(wr("Bar 1:") + wr("Bar 2:") + wr("Bar 3:") + wr("Bar 4:"))
    rows.append(part("Part C · Trade and check", "Trade with a neighbor. Tick each rule your neighbor’s rhythm follows."))
    rows.append('<div style="font-size:10.8pt;line-height:1.7">' + checkbox(11) + ' It has at least one rest. &nbsp;&nbsp;' + checkbox(11) + ' It has a beamed group (ap-ple or wa-ter-mel-on).<br>'
                + checkbox(11) + ' It has a note held 2 beats or more. &nbsp;&nbsp;' + checkbox(11) + ' Every bar adds up to 4 beats.</div>')
    rows.append(part("Part D · Perform it", "Say your chant twice with a steady count of 1, 2, 3, 4. Did it sound like your notation?"))
    rows.append(wr("What I would change:", 2))
    return sheet(5, "a", "".join(rows), n, watermark)


def ens_lines(prefix, S=5.4, w=510.0, words=True):
    out = []
    for si in range(2):
        out.append(f'<div class="klab" style="margin:5pt 0 1pt">System {si + 1} · bars {2 * si + 1}–{2 * si + 2}</div>')
        for name, part_ in ENS.items():
            out.append(f'<div class="klab" style="margin:1pt 0 0">{name.split(" · ")[0]} <span>{name.split(" · ")[1]}</span></div>'
                       + mk(f"{prefix}-{name[5]}{si + 1}", part_[si], T44, w=w, S=S, words=words))
    return "".join(out)


def d5b_page(n, watermark=False):
    t = tutti()
    rows = [f'<div class="how">Three groups play together. Each group chants its own part, and all three start on beat 1. Read the score and answer the questions.</div>',
            ens_lines("d5b", S=5.8)]
    rows.append(part("Questions"))
    qs = ['1. In bar 1, how many sounds does <b>Part 2</b> make? ' + ansbox(""),
          '2. Which part has a rest, and in which bar? <span class="bw" style="width:150pt"></span>',
          '3. How many moments do all three parts start a note at the same time? ' + ansbox(""),
          '4. How many beats long is the whole piece? ' + ansbox("")]
    rows.append("".join(f'<div style="font-size:10.8pt;margin:0 0 5pt">{q}</div>' for q in qs))
    return sheet(5, "b", "".join(rows), n, watermark)


def fmt(v):
    v = F(v)
    return str(int(v)) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"


CB = checkbox(11)
CBL = lambda t: f'<div class="cb" style="font-size:11.2pt;margin:0 0 5pt">{CB} {t}</div>'


def lines(k, h=22):
    return "".join(f'<div class="ln2" style="height:{h}pt"></div>' for _ in range(k))


# ---------------------------------------------------------------- front pages
def script_page(d, n, watermark=False):
    steps = "".join(
        f'<li><div class="tm"><b>{m} min</b><span>Step {i + 1}</span></div><div class="tx"><b class="hd">{escape(h)}</b>'
        f'&nbsp;<span class="tagc {"core" if core else "op"}">{"CORE" if core else "OPTIONAL"}</span><br>{fill_pages(t)}</div></li>'
        for i, (m, core, h, t) in enumerate(STEPS[d]))
    inner = (f'<div class="meta"><div><b class="k">Goal</b>{DGOAL[d]}</div><div><b class="k">You need</b>{NEED[d]}</div>'
             f'<div style="flex:0 0 1.35in"><b class="k">Student pages</b>Sheet A: {pg(f"d{d}a")}<br>Sheet B: {pg(f"d{d}b")}<br>Key: {pg(f"k{d}")}</div></div>'
             f'<div class="part" style="margin-top:8pt">Step by step<span class="acc"> ·</span><small>Lines in italics are words you can say. No music skills needed.</small></div>'
             f'<ol class="steps">{steps}</ol>'
             f'<div class="box" style="margin-top:auto;font-size:10.8pt"><b>Short class?</b> Do the CORE steps only: <b>{MIN_SHORT[d]} minutes</b>. '
             f'<b>Full class?</b> Do every step: <b>{MIN_FULL[d]} minutes</b>. Rhythm chart: {pg("ref")}.</div>')
    return pcls(page(f"Rhythm & Notation Sub Plans · Day {d} · {DTOPIC[d]}", f"DAY {d}", "Sub script", inner, n, watermark, title=DNAME[d]), "sp")


PBEST = {1: "Any class: the easiest way in", 2: "Classes that know note values", 3: "Classes that like puzzles and partners",
         4: "Classes learning meter", 5: "Classes that like to create and perform"}


def teacher_page(n):
    parts = [("Front pages: sub start page, days at a glance, rhythm chart", "start", "ref", "Fill in the start page once; the chart goes with every day."),
             ("Day 1 · Say It, Clap It: script, Sheet A, Sheet B", "d1s", "d1b", "Reading rhythms with words."),
             ("Day 2 · Write It Right: script, Sheet A, Sheet B", "d2s", "d2b", "Making bars add up."),
             ("Day 3 · Words to Notes: script, Sheet A, Sheet B", "d3s", "d3b", "Dictation by reading."),
             ("Day 4 · Meter Makers: script, Sheet A, Sheet B", "d4s", "d4b", "2/4, 3/4, 4/4 and 6/8."),
             ("Day 5 · Rhythm Ensemble: script, Sheet A, Sheet B", "d5s", "d5b", "Compose and read a score."),
             ("Early finishers, exit tickets, day report", "early", "report", "Tickets are cut apart; the sub fills in the report."),
             ("Answer keys: one for each day and one for the extras", "k1", "k6", "Every rhythm is drawn again and every answer is printed."),
             ("Terms of use and thank you", "terms", "terms", "")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{prange(f, l) if f != l else IX[f]}</td><td>{u}</td></tr>" for a, f, l, u in parts)
    pl = "".join(f"<tr><td><b>{k}. {DNAME[k]}</b></td><td style='white-space:nowrap'>{MIN_SHORT[k]} / {MIN_FULL[k]} min</td><td>{DTOPIC[k]}</td></tr>" for k in range(1, 6))
    return (f'<section class="page doc tn"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">Music sub plans for middle school · Rhythm and notation edition · Grades 6–8 · 5 days · {TOTAL} pages</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2>'
            f'<p>Five days of music sub plans that put rhythm reading and writing on paper. A substitute with no music background, no instruments and no devices can run every day: '
            f'the rhythms are spoken as <b>Fruit Stand words</b> (pear, ap-ple, plum, wa-ter-mel-on) that students say and clap, and each script says exactly what to read and when.</p>'
            f'<h2>Set up (about 15 minutes)</h2><ol>'
            f'<li>Fill in the start page ({pg("start")}).</li>'
            f'<li>Choose which days to leave. The days work in any order; Day 1 is the easiest start. Copy one chart ({pg("ref")}) for each student, plus the sheets and the exit tickets ({pg("tix")}).</li>'
            f'<li>Put the day’s script on top. Keep the answer keys ({prange("k1", "k6")}) for yourself or leave them for the sub.</li></ol>'
            f'<h2>How each day works</h2>'
            f'<p>Every script has timed steps marked CORE or OPTIONAL: do the core steps only for a short class, every step for a full one. '
            f'Each day has two student sheets, a word-and-notation task for the whole class and an exit ticket. The sub only reads the page aloud, watches the clock and keeps the room working.</p>'
            f'<table class="t"><tr><th>Day</th><th>Short / full</th><th>Topic</th></tr>{pl}</table>'
            f'</div><div>'
            f'<h2>What’s inside</h2><table class="t"><tr><th>Part</th><th>Pages</th><th>Use</th></tr>{trs}</table>'
            f'<h2>Notation</h2><p>Rhythms are written on a one-line staff with a neutral clef, as in most rhythm-reading books: quarter, half, dotted half and whole notes, '
            f'eighths and sixteenths (beamed inside the beat), dotted quarter and eighth, syncopation, rests, and 2/4, 3/4, 4/4 and 6/8. '
            f'Every bar on every page adds up to its time signature (except the bars students are asked to judge).</p>'
            f'<h2>Standards</h2><p>Supports the National Core Arts Standards for Music in grades 6–8: Performing (MU:Pr4.2, structure of the music) and Creating (MU:Cr1.1 and Cr2.1, rhythmic ideas). '
            f'Claims are modest: these are one-period substitute plans.</p>'
            f'<h2>Good to know</h2><ul><li>No technology, no instruments, no recordings and no music reading for the sub.</li>'
            f'<li>Evergreen and black-and-white friendly.</li>'
            f'<li>All words, rhythms and tasks are original. No songs, lyrics or characters from any other work are used.</li></ul>'
            f'</div></div><div style="flex:1"></div>{foot(f"Page {n}")}</section>')


def start_page(n, watermark=False):
    inner = (f'<div class="how">Teacher: fill this in before you leave it in the folder. The substitute reads this page first, then the days-at-a-glance page ({pg("glance")}).</div>'
             + fl("Teacher name and room:") + fl("School office / who to call:") + fl("A teacher or neighbor who can help:")
             + fl("Where student copies and the folder are:") + fl("Where students turn in work:") + fl("Where the bathroom pass and water are:")
             + fl("Students who need extra help or a quiet spot:") + fl("Allergies or health notes the sub must know:")
             + '<div class="part2" style="--pt:12pt">Behavior plan <span>·</span><small>The steps I use in my room</small></div>'
             + "".join(fl(f"{i}. {lab}") for i, lab in enumerate(["Quiet signal I use", "First reminder (what to say)", "Next step", "Send for help to"], 1))
             + '<div class="part2" style="--pt:12pt">For the substitute <span>·</span></div>'
             f'<ul class="doc" style="font-size:11.4pt;margin:2pt 0 4pt;padding-left:16pt"><li>You do not need any music skills. You read the Say lines, watch the clock and keep the room working.</li>'
             f'<li>Pick the day the teacher marked, or any day: they work in any order. Open its script page and follow the steps.</li>'
             f'<li>Hand out the Rhythm Chart ({pg("ref")}) and the day’s sheets. Collect the exit tickets ({pg("tix")}) at the door.</li>'
             f'<li>Please fill in the day report ({pg("report")}) and leave it for the teacher.</li></ul>')
    return pcls(page("Sub · start here", "START HERE", "teacher fills in", inner, n, watermark), "pst")


def glance_page(n, watermark=False):
    rows = "".join(
        f'<tr><td><b>Day {k} · {DNAME[k]}</b><br><span class="small">{DTOPIC[k]}</span></td><td class="sm"><b>{MIN_SHORT[k]}</b> min</td><td class="sm"><b>{MIN_FULL[k]}</b> min</td>'
        f'<td class="sm">{pg(f"d{k}s")}</td><td class="sm">{IX[f"d{k}a"]}, {IX[f"d{k}b"]}</td><td>{PBEST[k]}</td></tr>' for k in range(1, 6))
    inner = (f'<div class="how">Substitute: pick one day, open its script page and follow the steps. Every step shows its minutes. <b>CORE</b> steps are always done; '
             f'<b>OPTIONAL</b> steps fill a longer class. The days work in any order.</div>'
             f'<table class="t" style="font-size:10.4pt"><tr><th>Day</th><th>Short</th><th>Full</th><th>Script</th><th>Sheets A, B</th><th>Best for</th></tr>{rows}</table>'
             '<div class="part2" style="--pt:5pt">How to choose <span>·</span></div>'
             f'<div class="meta"><div><b class="k">Class is 25–30 min</b>Do only the CORE steps ({ALL_LO} to {max(MIN_SHORT.values())} minutes, depending on the day).</div>'
             f'<div><b class="k">Class is 40–45 min</b>Do every step of one day (up to {ALL_HI} minutes).</div></div>'
             f'<div class="meta"><div><b class="k">Same class twice</b>Use two different days, or repeat one. Every day works for grades 6, 7 and 8.</div>'
             f'<div><b class="k">Not sure?</b>Start with Day 1: it needs the least explaining.</div></div>'
             '<div class="part2" style="--pt:5pt">Before you start <span>·</span></div>'
             + "".join(CBL(t) for t in [f"Read the start page ({pg('start')}).", f"Find the Rhythm Chart ({pg('ref')}) and one copy of the sheets for each student.",
                                       f"Keep the exit tickets ({pg('tix')}) for the last two minutes.",
                                       ])
             + '<div class="part2" style="--pt:5pt">If the day does not go to plan <span>·</span></div>'
             + "".join(CBL(t) for t in ["Running short of time? Skip to Sheet A and the exit ticket: both are CORE steps.",
                                        f"Class finishes early? Use the early-finisher page ({pg('early')}). Fill in the day report ({pg('report')}) at the end."]))
    return pcls(page("Days at a glance · sub reads this first", "AT A GLANCE", "five days", inner, n, watermark), "gl")


def early_page(n, watermark=False):
    ts, bars = EF_WRONG
    ts2, bars2 = EF_SILENT
    two = [TOK[t]["word"] for t in SIMPLE if TOK[t]["dur"] == 2]
    inner = (f'<div class="how">Finished early? Do these quietly at your seat. Use the Rhythm Chart ({pg("ref")}). Answers are on {pg("k6")}.</div>'
             + part("1 · Bar detective", "All the bars should add up to 3/4, but one does not. Circle it.")
             + mk("early-1", bars, ts, mode="wrong", w=505.0, S=5.8, barlines=True) + '<div class="ans2" style="margin-top:3pt">' + ansbox("The wrong bar is bar number") + '</div>'
             + part("2 · Silent count", "How many beats of silence are in this whole line? Count every rest.")
             + mk("early-2", bars2, ts2, w=505.0, S=5.8) + '<div class="ans2" style="margin-top:3pt">' + ansbox("Beats of silence") + '</div>'
             + part("3 · Words worth two beats", "Look at the chart. Write every chant word that lasts 2 beats in 2/4, 3/4 or 4/4.")
             + '<div class="ln2"></div><div class="ln2"></div>'
             + part("4 · Make your own", "Write a two-bar rhythm in 3/4 that has one rest and one beamed pair. Write its chant words below.")
             + blank("early-4", T34, 2, w=505.0, S=5.8) + wr("My chant:", 2))
    return page("Early finishers · four quiet challenges", "EARLY", "finishers", inner, n, watermark, name=True)


def tix_data():
    """six exit tickets: (day tag, question html, line svg or '', answer text)."""
    out = []
    ts, bar = TIX[1]
    out.append((1, "Say this bar in chant words. Write the words.", mk("tix-1", [bar], ts, w=225.0, S=4.8), chant(bar)))
    ts, bar = TIX[2]
    out.append((2, "How many beats is the dashed box worth? Write the number.", mk("tix-2", [bar], ts, mode="gap", w=225.0, S=4.8), fmt(gap_beats(bar))))
    ts, bar = TIX[3]
    out.append((3, f"Write this chant as notes: <b>{escape(chant(bar))}</b>", blank("tix-3", ts, 1, w=225.0, S=4.8), "sample drawn on the key"))
    ts, bar = TIX[4]
    out.append((4, "Is this bar in 3/4 or 6/8? Circle one: 3/4 &nbsp; 6/8", mk("tix-4", [bar], ts, mode="free", w=225.0, S=4.8), meter_of([bar]) and tsname(meter_of([bar]))))
    ts, bar = TIX[5]
    out.append((5, "How many beats of silence are in this bar?", mk("tix-5", [bar], ts, w=225.0, S=4.8), fmt(silent_beats(bar))))
    out.append((0, "True or false: a dotted half note lasts 3 beats. Circle one: True &nbsp; False", "", "True"))
    return out


def tix_page(n, watermark=False):
    tks = ""
    for i, (d, q, svgt, _) in enumerate(tix_data(), 1):
        tag = f"Day {d}" if d else "Any day"
        tks += (f'<div class="tk"><div class="th">{tag}<span>EXIT TICKET</span></div><div class="nm2">Name<span></span></div>'
                f'<div class="qq">{q}</div>{svgt}<div style="flex:1"></div>{"" if i in (3, 6) else lines(1, 19)}</div>')
    inner = (f'<div class="how">Cut apart along the dashed lines. Hand out the ticket for the day you used in the last two minutes of class and collect it at the door. '
             f'Answers are on {pg("k6")}.</div><div class="tkg">{tks}</div>')
    return page("Exit tickets · one for each day, plus one for any day", "EXIT TICKETS", "6 tickets", inner, n, watermark)


def report_page(n, watermark=False):
    boxes = "".join(f'<div style="margin:0 0 4pt;font-size:10.8pt">{CB} Day {k}: {DNAME[k]} (pages {prange(f"d{k}s", f"d{k}b")})</div>' for k in range(1, 6))
    inner = (f'<div class="how">Substitute: please complete this and leave it in the folder for the teacher.</div>'
             + fl("Date:") + fl("Substitute name and contact:") + fl("Classes taught (period and grade):") + fl("Students absent:")
             + '<div class="part2">What we used <span>·</span></div>' + boxes
             + f'<div style="font-size:10.8pt;margin:0 0 4pt">{CB} Exit tickets collected &nbsp; {CB} Sheets collected &nbsp; {CB} Early-finisher page used</div>'
             + '<div class="part2">How it went <span>·</span></div>' + lines(3, 30)
             + '<div class="part2">Students who were especially helpful <span>·</span></div>' + lines(2, 30)
             + '<div class="part2">Students who need a follow-up (behavior or help) <span>·</span></div>' + lines(2, 30)
             + '<div class="part2">Anything else I should know <span>·</span></div>' + lines(3, 30))
    return page("Day report · notes for the teacher", "DAY REPORT", "sub fills in", inner, n, watermark)


# ---------------------------------------------------------------- answer keys (every rhythm drawn again, every answer computed)
KEYTXT = {}


def kt(page_key, label, ans):
    KEYTXT.setdefault(page_key, []).append((label, ans))
    return f'<div class="kv2"><b>{escape(label)}</b><span>{escape(ans)}</span></div>'


def kline(label, svgt, extra=""):
    return f'<div class="kline"><div class="klab">{label}</div>{svgt}{extra}</div>'


def kpart(t):
    return f'<div class="part2" style="--pt:6pt;font-size:11.5pt;margin-bottom:2pt">{t}<span> ·</span></div>'


def key_d1():
    k = "k1"
    h = [kpart("Sheet A · Part A: words under each bar")]
    for i, (bars, ts) in enumerate(D1A, 1):
        h.append(kline(f"A{i}", mk(f"k1-A{i}", bars, ts, w=505.0, S=4.6, words=True)))
        h.append(kt(k, f"A{i} bar 1", chant(bars[0])) + kt(k, f"A{i} bar 2", chant(bars[1])))
    h.append(kpart("Sheet A · Part B: number of sounds"))
    h.append('<div class="kcol">' + "".join(kt(k, f"B{i}", f"bar 1 = {sounds(b[0])}, bar 2 = {sounds(b[1])}") for i, (b, _) in enumerate(D1A_B, 1)) + "</div>")
    h.append(kpart("Sheet B · Part A: beats of silence"))
    h.append('<div class="kcol">' + "".join(kt(k, f"A{i}", f"bar 1 = {fmt(silent_beats(b[0]))}, bar 2 = {fmt(silent_beats(b[1]))}") for i, (b, _) in enumerate(D1B_A, 1)) + "</div>")
    h.append(kpart("Sheet B · Part B: match the chant"))
    h.append('<div class="kcol">' + "".join(kt(k, f"B{i}", "ABCDE"[D1B_ORDER.index(i - 1)]) for i in range(1, 6)) + "</div>")
    return "".join(h)


def key_d2():
    k = "k2"
    h = [kpart("Sheet A · Part A: the gaps (sample answers drawn in)")]
    cells = []
    for i, (bars, ts, samp) in enumerate(D2A_GAP, 1):
        full = [fill_bar(b, samp) if any(isinstance(t, tuple) for t in b) else b for b in bars]
        g = gap_beats(next(b for b in bars if any(isinstance(t, tuple) for t in b)))
        cells.append(kline(f"A{i}: gap = {fmt(g)} {beats_name(g)}",
                           mk(f"k2-A{i}", full, ts, w=255.0, S=4.2)))
    h.append(f'<div class="kcol">{"".join(cells)}</div>')
    h.append('<div class="kcol">' + "".join(kt(k, f"A{i} beats in gap", fmt(gap_beats(next(b for b in bars if any(isinstance(t, tuple) for t in b))))) for i, (bars, ts, _) in enumerate(D2A_GAP, 1)) + "</div>")
    h.append('<div class="small" style="margin:0 0 2pt">Any rhythm worth exactly the gap’s beats earns the mark: the drawn rhythm is one sample.</div>')
    h.append(kpart("Sheet A · Part B: bar lines added"))
    h.append('<div class="kcol">' + "".join(kline(f"B{i} · {tsname(ts)}", mk(f"k2-B{i}", bars, ts, w=255.0, S=4.2)) for i, (bars, ts) in enumerate(D2A_BARS, 1)) + '</div>')
    h.append(kpart("Sheet B · Part A: sample bars (any order of the same notes)"))
    cells = [kline(f"A{i} · {tsname(ts)}", mk(f"k2-C{i}", [toks], ts, w=255.0, S=4.2)) for i, (ts, toks, _) in enumerate(D2B_RECIPE, 1)]
    h.append(f'<div class="kcol">{"".join(cells)}</div>')
    h.append(kpart("Sheet B · Part B: the meter"))
    h.append('<div class="kcol">' + "".join(kt(k, f"B{i}", tsname(meter_of(b))) for i, b in enumerate(D2B_METER, 1)) + "</div>")
    return "".join(h)


def d3_pick_letter(pos):
    return "ABC"[pos]


def d3_spot(good, bad):
    diff = [i for i, (a, b) in enumerate(zip(good, bad)) if a != b]
    assert len(diff) == 1 and TOK[good[diff[0]]]["dur"] == TOK[bad[diff[0]]]["dur"] and len(good) == len(bad)
    return diff[0] + 1, TOK[bad[diff[0]]]["word"]


def key_d3():
    k = "k3"
    h = [kpart("Sheet A · Part A: the notes for each chant")]
    cells = []
    for i, (ts, bars) in enumerate(D3A_WRITE, 1):
        cells.append(kline(f"A{i} · {tsname(ts)}", mk(f"k3-A{i}", bars, ts, w=250.0 if len(bars) == 1 else 505.0, S=4.4)))
    h.append("".join(cells))
    h.append(kpart("Sheet A · Part B: which one matches"))
    h.append('<div class="kcol">' + "".join(kt(k, f"B{i}", d3_pick_letter(pos)) for i, (_, _, _, pos) in enumerate(D3A_PICK, 1)) + "</div>")
    h.append(kpart("Sheet B · Part A: spot the mistake"))
    h.append('<div class="kcol">' + "".join(kt(k, f"A{i}", "word {} (the notes show {})".format(*d3_spot(g, b))) for i, (_, g, b) in enumerate(D3B_SPOT, 1)) + "</div>")
    h.append(kpart("Sheet B · Part B: two-bar chants written out"))
    for i, (ts, bars) in enumerate(D3B_WRITE, 1):
        h.append(kline(f"B{i} · {tsname(ts)}", mk(f"k3-B{i}", bars, ts, w=505.0, S=4.6)))
    return "".join(h)


def key_d4():
    k = "k4"
    h = [kpart("Sheet A · Part A: does it add up?")]
    items = []
    for i, (ts, bar) in enumerate(D4A_ADD, 1):
        v, d = verdict(ts, bar)
        items.append(kt(k, f"A{i} {tsname(ts)}", f"{v}, {fmt(d)} {beats_name(d)} counted"))
    h.append('<div class="kcol">' + "".join(items) + "</div>")
    h.append(kpart("Sheet A · Part B: 3/4 or 6/8"))
    h.append('<div class="kcol">' + "".join(kt(k, f"B{i}", tsname(meter_of([b]))) for i, b in enumerate(D4A_PICK, 1)) + "</div>")
    h.append('<div class="small">Groups of three eighths and dotted quarter notes show 6/8; quarter notes in a row, or a half note and a quarter, show 3/4.</div>')
    h.append(kpart("Sheet B · Part A: 6/8 chants"))
    for i, (ts, bars) in enumerate(D4B_READ, 1):
        h.append(kline(f"A{i}", mk(f"k4-A{i}", bars, ts, w=505.0, S=4.6, words=True)))
        h.append(kt(k, f"A{i} bar 1", chant(bars[0])) + kt(k, f"A{i} bar 2", chant(bars[1])))
    h.append(kpart("Sheet B · Part B: sample 6/8 bars"))
    h.append('<div class="kcol">' + "".join(kline(f"B{i}", mk(f"k4-B{i}", [toks[::-1] if i == 1 else toks], ts, w=255.0, S=4.2)) for i, (ts, toks, _) in enumerate(D4B_WRITE, 1)) + "</div>")
    h.append(kpart("Sheet B · Part C"))
    h.append('<div class="kcol">' + kt(k, "C1 beats in 6/8", "2") + kt(k, "C2 eighth notes in a bar", "6") + "</div>")
    return "".join(h)


def d5_rules_ok(bars):
    toks = [t for b in bars for t in b]
    return (len(bars) == 4 and all(bar_dur(b) == 4 for b in bars) and any(t in ("R", "HR", "ER1", "ER2") for t in toks)
            and any(t in ("P", "S4") for t in toks) and any(t in ("H", "D", "W") for t in toks))


def key_d5():
    k = "k5"
    h = [kpart("Sheet A · Sample composition (answers vary)")]
    h.append(mk("k5-A1", D5_SAMPLE[:2], T44, w=505.0, S=4.4, words=True) + mk("k5-A2", D5_SAMPLE[2:], T44, w=505.0, S=4.4, words=True))
    h.append(f'<div class="small" style="margin:2pt 0 3pt">Check: four bars of 4/4, each adding to 4 beats (4, 4, 4, 4; total 16), with {D5_RULES}.</div>')
    h.append(kt(k, "Beats in each bar", "4, 4, 4, 4") + kt(k, "Total beats", "16"))
    h.append(kpart("Sheet B · The score"))
    h.append(ens_lines("k5", S=4.4, w=505.0, words=False))
    t = tutti()
    rs = ens_rests()
    qa = [("1 Part 2, bar 1", f"{sounds(ENS['Part 2 · Apples'][0][0])} sounds"),
          ("2 rest", f"{rs[0][0]}, bar {rs[0][1]}"),
          ("3 start together", f"{len(t)} moments"),
          ("4 length", f"{fmt(sum(bar_dur(b) for s in ENS['Part 1 · Pears'] for b in s))} beats")]
    h.append('<div class="kcol" style="margin-top:3pt">' + "".join(kt(k, a, b) for a, b in qa) + "</div>")
    h.append('<div class="small">The three parts start together on ' + ", ".join(beat_name(x) for x in t) + ".</div>")
    return "".join(h)


def key_d6():
    k = "k6"
    ts, bars = EF_WRONG
    bad = [i + 1 for i, b in enumerate(bars) if bar_dur(b) != TS_BEATS[ts]]
    ts2, bars2 = EF_SILENT
    two = ", ".join(TOK[t]["word"] for t in SIMPLE if TOK[t]["dur"] == 2)
    h = [kpart("Early finishers")]
    h.append('<div class="kcol">' + kt(k, "1 wrong bar", f"bar {bad[0]}") + kt(k, "2 silent beats", fmt(sum(silent_beats(b) for b in bars2))) + "</div>")
    h.append(kt(k, "3 two-beat words", two))
    h.append('<div class="small" style="margin:0 0 3pt">4: answers vary. Any 3/4 rhythm with a rest, a beamed pair and bars that add to 3 beats.</div>')
    h.append(kline(f"1 · Bar detective: bar {bad[0]} is the wrong bar", mk("k6-1", bars, ts, mode="wrong", w=505.0, S=5.2, barlines=True)))
    h.append(kline("2 · Silent count", mk("k6-2", bars2, ts2, w=505.0, S=5.2)))
    h.append(kpart("Exit tickets"))
    for i, (d, q, svgt, a) in enumerate(tix_data(), 1):
        h.append(kt(k, f"Ticket {i}", a))
    h.append(kpart("Ticket 3 · sample"))
    ts3, bar3 = TIX[3]
    h.append(mk("k6-3", [bar3], ts3, w=400.0, S=5.8))
    return "".join(h)


def key_page(d, n, watermark=False):
    KEYTXT.pop(f"k{d}", None)
    inner = {1: key_d1, 2: key_d2, 3: key_d3, 4: key_d4, 5: key_d5, 6: key_d6}[d]()
    sub = f"Answer key · Day {d} · {DNAME[d]}" if d < 6 else "Answer key · early finishers and exit tickets"
    return pcls(page(sub, "ANSWER KEY", f"Day {d}" if d < 6 else "extras", inner, n, watermark, ak=True), "pk")


def terms_page(n):
    return (f'<section class="page doc big"><div class="rule"><h1>Terms of Use</h1>'
            f'<div class="l" style="font-size:13pt">Thank you and please rate this resource</div></div>'
            f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use this resource with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Leave the pages for a substitute teacher who teaches your own students.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. '
            f'Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public site, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Thank you</h2><p>Thank you for choosing this resource. Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find it. '
            f'Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. '
            f'If something looks wrong, let me know there and I will fix it.</p>'
            f'<h2>Credits</h2><ul>'
            f'<li>Plans, scripts, rhythms, word chants, sheets, charts and layouts: original work, {BRAND} by {STORE}.</li>'
            f'<li>Music notation font: Bravura © Steinberg Media Technologies GmbH, SIL Open Font License 1.1.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div>{foot(f"Page {n}")}</section>')


ROOMY = {"start": 12, "d4a": 5, "d4b": 12, "d5a": 21, "d5b": 18, "early": 20, "k6": 24, "k3": 5}


def render_page(key, watermark=False):
    h = render_page0(key, watermark)
    if key in ROOMY:
        h = h.replace('<section class="page', f'<section style="--x:{ROOMY[key]}pt" class="page rm', 1) if '<section class="page' in h else h
    return h


def render_page0(key, watermark=False):
    n = IX[key]
    m = re.fullmatch(r"d(\d)([sab])", key)
    if m:
        d = int(m.group(1))
        return {"s": lambda: script_page(d, n, watermark),
                "a": lambda: {1: d1a_page, 2: d2a_page, 3: d3a_page, 4: d4a_page, 5: d5a_page}[d](n, watermark),
                "b": lambda: {1: d1b_page, 2: d2b_page, 3: d3b_page, 4: d4b_page, 5: d5b_page}[d](n, watermark)}[m.group(2)]()
    mk_ = re.fullmatch(r"k(\d)", key)
    if mk_:
        return key_page(int(mk_.group(1)), n, watermark)
    return {"cover": lambda: cover_page(), "teacher": lambda: teacher_page(n), "start": lambda: start_page(n, watermark),
            "glance": lambda: glance_page(n, watermark), "ref": lambda: ref_page(n, watermark), "early": lambda: early_page(n, watermark),
            "tix": lambda: tix_page(n, watermark), "report": lambda: report_page(n, watermark), "terms": lambda: terms_page(n)}[key]()


def reset_registry():
    LINES.clear()
    EXP.clear()
    KEYTXT.clear()


def all_pages(watermark=False):
    reset_registry()
    return [render_page(p, watermark) for p in PLAN]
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
       color: rgba(0,0,0,.13); white-space: nowrap; letter-spacing: .06em; pointer-events: none; z-index: 5; }
.pill { border: 2px solid #000; border-radius: 30px; padding: 6px 22px; font-family: Oswald; font-weight: 500; font-size: 24px; letter-spacing: .06em; text-transform: uppercase; white-space: nowrap; }
.rib { position: absolute; background: #000; color: #fff; font-family: Oswald; font-weight: 700; text-transform: uppercase; letter-spacing: .04em; text-align: center; white-space: nowrap; padding: 6px 12px 8px; border-radius: 4px; }
.tg { display: grid; grid-template-columns: repeat(4, 196px); gap: 20px 26px; }
.sq .ser { position: absolute; left: 48px; right: 48px; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; letter-spacing: .14em; text-transform: uppercase; font-size: 21px; padding: 9px 0 11px; border-radius: 6px; }
.sq .dchip { background: #fff; border: 3px solid #000; border-radius: 30px; font-family: 'Oswald'; font-weight: 700; font-size: 21px; letter-spacing: .03em; padding: 5px 12px 7px; white-space: nowrap; text-transform: uppercase; display: flex; align-items: center; }
.sq .dchip i { font-style: normal; background: #000; color: #fff; border-radius: 50%; width: 30px; height: 30px; text-align: center; line-height: 30px; font-size: 19px; margin-right: 9px; flex: 0 0 30px; }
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


def swm_over(size=230):
    return f'<div class="swm" style="font-size:{size}px">PREVIEW</div>'


def shot(src, w):
    return f'<div class="shot" style="width:{w}px"><img src="{src}"></div>'




# ---------------------------------------------------------------- cover art: a large real excerpt of Day 1 Sheet A, drawn in code
HERO_ROWS = [(f"hero-{i}", bars, ts) for i, (bars, ts) in enumerate([D1A[0], D1A[1], D1A[2], D1A[3]], 1)]


def hero_card(width_css):
    rows = ""
    for i, (uid, bars, ts) in enumerate(HERO_ROWS, 1):
        rows += (f'<div class="hr"><div class="hn">{i}</div><div class="hs">'
                 + mk(uid, bars, ts, w=600.0, S=5.4, counts=True, words=True) + '</div></div>')
    return (f'<div class="hcard" style="width:{width_css}"><div class="hh"><span class="ht">DAY 1</span><span class="hl">SAY IT, CLAP IT</span>'
            f'<span class="hp">Part A · Say it, clap it</span></div>{rows}</div>')


HERO_CSS = """
.hcard { background: #fff; border: 3px solid #000; border-radius: 12px; padding: 14px 18px 8px; box-sizing: border-box; }
.hcard .hh { display: flex; align-items: center; gap: 12px; border-bottom: 3px solid #000; padding-bottom: 8px; margin-bottom: 6px; }
.hcard .ht { background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 22px; padding: 2px 12px 4px; border-radius: 4px; letter-spacing: .04em; }
.hcard .hl { font-family: 'Oswald'; font-weight: 700; font-size: 34px; letter-spacing: .01em; line-height: 1; }
.hcard .hp { font-family: 'Oswald'; font-weight: 300; font-size: 19px; margin-left: auto; }
.hcard .hr { display: flex; gap: 10px; align-items: flex-start; }
.hcard .hn { font-family: 'Oswald'; font-weight: 700; font-size: 26px; color: ACCENT; flex: 0 0 22px; padding-top: 6px; }
.hcard .hs { flex: 1; min-width: 0; }
.hcard .hs svg { width: 100%; height: auto; display: block; }
.cover .hcard { padding: 6pt 10pt 2pt; border-width: 2pt; }
.cover .hcard .hl { font-size: 19pt; } .cover .hcard .ht { font-size: 12pt; } .cover .hcard .hp { font-size: 10.5pt; }
.cover .hcard .hn { font-size: 15pt; flex: 0 0 13pt; }
.cover .hcard .hr { margin-bottom: 15pt; } .cover .hcard .hh { padding-bottom: 10pt; margin-bottom: 12pt; }
.cover .panel2 { padding: 0.42in 0.3in; }
""".replace("ACCENT", ACCENT)
CSS = CSS + HERO_CSS


def cover_page():
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div class="panel2"><div class="card" style="width:6.6in;padding:0">{hero_card("100%")}</div></div>'
            f'<div class="ctitle"><div class="a" style="font-size:30pt">MUSIC SUB PLANS · GRADES 6–8</div><div class="b" style="font-size:56pt">RHYTHM &amp; NOTATION</div>'
            f'<div class="c">5 no-tech days of reading and writing rhythms · timed sub scripts · exit tickets · answer keys</div></div>'
            f'<div class="cband">Grades 6–8 <em>·</em> 5 days <em>·</em> 10 student sheets <em>·</em> {TOTAL} pages</div></section>')


# ---------------------------------------------------------------- square images (2000 x 2000)
SQ_EXTRA = """
.sq .hcard { position: absolute; }
.sq .rib2 { position: absolute; background: #000; color: #fff; font-family: Oswald; font-weight: 700; text-transform: uppercase; letter-spacing: .04em; text-align: center; white-space: nowrap; padding: 7px 14px 9px; border-radius: 4px; font-size: 30px; line-height: 1; z-index: 6; border: 3px solid #fff; }
.sq .tt1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; white-space: nowrap; }
"""
SQ_CSS = SQ_CSS + SQ_EXTRA + HERO_CSS


def cover_square(mock):
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div style="position:absolute;left:40px;top:68px;width:920px;height:452px;background:{ACCENT};border-radius:16px"></div>'
        f'<div style="position:absolute;left:62px;top:92px;width:664px">{hero_card("664px")}</div>'
        f'<div class="rib2" style="left:748px;top:104px;width:172px;transform:rotate(3deg)">No tech</div>'
        f'<div class="rib2" style="left:748px;top:166px;width:172px;transform:rotate(-2deg);font-size:24px">Keys included</div>'
        f'<div class="shot" style="position:absolute;left:762px;top:232px;width:142px;transform:rotate(4deg);box-shadow:6px 6px 0 #000"><img src="{mock}"></div>'
        f'<div class="num2" style="position:absolute;left:748px;top:430px;width:172px;text-align:center;color:#fff;font-family:Oswald;font-weight:700;font-size:22px;line-height:1.05;text-transform:uppercase">5 days<br>10 sheets</div>'
        f'<div style="position:absolute;left:20px;width:960px;top:556px;text-align:center">'
        f'<div class="tt1" style="font-size:44px;letter-spacing:.01em;display:inline-block">Middle School Music Sub Plans</div>'
        f'<div></div><div class="tt1 hd" style="font-size:120px;letter-spacing:-.04em;margin-top:6px;display:inline-block">Rhythm &amp; Notation</div>'
        f'<div class="sub" style="font-size:28px;margin-top:10px;display:inline-block">5 no-tech days of reading and writing rhythms</div></div>'
        f'<div class="ser" style="top:850px">{BRAND} · No-Tech Sub Plan Series</div>'
        f'<div class="band">Grades 6–8 <em>·</em> 5 days <em>·</em> {TOTAL} pages</div></div>')


def preview_square_1(img):
    pts = [("Fill the gap", "Write the beats that make a bar add up."), ("Add bar lines", "Split a line of notes into bars."),
           ("Recipes", "Write a bar from a list of notes."), ("Name the meter", "Add the bars to find 2/4, 3/4 or 4/4.")]
    right = "".join(f'<div class="pt"><div class="num" style="flex:0 0 52px">{i + 1}</div><div><b>{a}</b><br>{b}</div></div>' for i, (a, b) in enumerate(pts))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:70px;margin-top:24px">Real rhythm pages</div>'
        f'<div class="sub" style="font-size:26px;margin-top:6px">Day 2 Sheet A, shown full size</div>'
        f'<div style="position:absolute;left:52px;top:196px">{shot(img, 536)}</div>'
        f'<div style="position:absolute;left:640px;top:210px;width:320px;display:flex;flex-direction:column;gap:20px">'
        f'<div class="call">10 student sheets<br>+ answer keys</div>{right}</div>'
        f'{swm_over(230)}<div class="band">Every bar adds up <em>·</em> drawn in code <em>·</em> no tech</div></div>')


def preview_square_2(imgs):
    steps = [("Hand out", "The Rhythm Chart and the day’s two sheets."), ("Read the script", "Timed steps with the words to say."),
             ("Check and collect", "Exit ticket at the door; keys for you.")]
    cols = "".join(f'<div style="width:272px;display:flex;flex-direction:column;align-items:center;gap:12px"><div class="num">{i + 1}</div>'
                   f'{shot(imgs[i], 272)}<div class="cap"><b>{steps[i][0]}</b>{steps[i][1]}</div></div>' for i in range(3))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:24px">How it works</div>'
        f'<div class="sub" style="font-size:26px;margin-top:6px">A sub with no music skills can run every day</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;padding-bottom:70px">'
        f'<div style="display:flex;gap:44px;align-items:flex-start">{cols}</div>'
        f'<div style="display:flex;gap:12px;flex-wrap:nowrap">' + "".join(f'<div class="pill">{t}</div>' for t in ["Say it", "Clap it", "Write it", "Compose it"]) + '</div></div>'
        f'{swm_over(230)}<div class="band">Nothing to plug in <em>·</em> nothing to play <em>·</em> nothing to sing</div></div>')


def preview_square_3(imgs):
    cells = "".join(f'<div style="width:196px">{shot(src, 196).replace("8px 8px 0 #000", "5px 5px 0 #000")}'
                    f'<div class="lbl" style="font-size:17px;margin-top:9px">{lab}</div></div>' for src, lab in imgs)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:26px">What’s included</div>'
        f'<div class="sub" style="font-size:27px;margin-top:8px">{TOTAL} printable pages with teacher notes</div>'
        f'<div style="flex:1;display:flex;align-items:center;padding-bottom:70px"><div class="tg">{cells}</div></div>'
        f'{swm_over(230)}<div class="band">{TOTAL} pages <em>·</em> US Letter PDF <em>·</em> prints in black &amp; white</div></div>')


SHOTS1 = ["d2a"]
SHOTS2 = ["ref", "d3s", "k3"]
SHOTS3 = ["glance", "d1a", "d3b", "d4a", "d5b", "tix", "early", "k5"]
SHOT_LABEL = {"glance": "Days at a glance", "d1a": "Day 1 Sheet A", "d3b": "Day 3 Sheet B", "d4a": "Day 4 Sheet A", "d5b": "Day 5 Sheet B", "tix": "Exit tickets",
              "early": "Early finishers", "k5": "Answer key, Day 5"}
PAGE_NAMES.update(SHOT_LABEL)
PAGE_NAMES.update({"ref": "Rhythm chart", "d3s": "Day 3 sub script", "k3": "Answer key, Day 3", "d2a": "Day 2 Sheet A"})
PREVIEW_PICKS = ["ref", "d2a", "d4s", "k3"]


def preview_pages():
    reset_registry()
    return [render_page(p, watermark=True) for p in PREVIEW_PICKS]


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


def pdf_png(src, page_no, out, res=110):
    subprocess.run(["pdftoppm", "-png", "-r", str(res), "-f", str(page_no), "-l", str(page_no), "-singlefile", src, os.path.join(BUILD, out)], check=True)


GRADES = ["6th-grade", "7th-grade", "8th-grade"]
SUBJECTS = ["Music"]
TAGS = ["Lessons", "Worksheets", "Printables", "Activities", "Independent Work Packet", "Handouts"]


def tpt_json(pages):
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS, "formats": ["PDF"], "pages": pages, "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png", "thumb2": "preview-1.png",
                  "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


def rng(f, l):
    return f"page {IX[f]}" if f == l else f"pages {IX[f]}–{IX[l]}"


PARTS = [("Cover and teacher notes", "cover", "teacher", "what it is, set-up, how each day works, standards"),
         ("Front pages", "start", "ref", "sub start page, days at a glance, the Rhythm Chart of 17 fruit words"),
         ("Day 1 · Say It, Clap It", "d1s", "d1b", "sub script, Sheet A, Sheet B"),
         ("Day 2 · Write It Right", "d2s", "d2b", "sub script, Sheet A, Sheet B"),
         ("Day 3 · Words to Notes", "d3s", "d3b", "sub script, Sheet A, Sheet B"),
         ("Day 4 · Meter Makers", "d4s", "d4b", "sub script, Sheet A, Sheet B"),
         ("Day 5 · Rhythm Ensemble", "d5s", "d5b", "sub script, Sheet A (compose), Sheet B (three-part score)"),
         ("Early finishers, exit tickets, day report", "early", "report", "4 challenges, 6 cut-apart exit tickets, the sub’s note-back form"),
         ("Answer keys", "k1", "k6", "one per day, plus the extras; every rhythm drawn again, every answer printed"),
         ("Terms of use and thank you", "terms", "terms", "")]


def desc():
    return f"""Need music sub plans for grades 6–8 that a substitute who is not a music teacher can run? These five no-tech days put reading and writing rhythms on paper: students say rhythms as fruit words (pear, ap-ple, plum, wa-ter-mel-on), count them, fill in missing beats, write bars that add up and compose their own. The sub needs no instruments, no devices, no recordings and no music reading: each script has timed steps and the exact words to say.

WHAT'S INCLUDED ({TOTAL} pages, PDF, US Letter)
• Cover (1 page)
• Teacher notes with set-up, timing and standards (1 page)
• Sub start page, days at a glance and the Rhythm Chart with all 17 rhythm words (3 pages)
• 5 days, each with a timed sub script and two student sheets (15 pages)
• Early finisher challenges (1 page)
• Exit tickets, six to cut apart (1 page)
• Day report for the sub to leave you (1 page)
• 6 answer keys, one per day plus the extras (6 pages)
• Terms of use and thank you (1 page)

THE FIVE DAYS
1. Say It, Clap It: read rhythms, say them with the chart words, count the sounds and the silence in a bar
2. Write It Right: fill the gap in a bar, add bar lines, write a bar from a recipe, name the meter
3. Words to Notes: dictation by reading. A chant in words becomes notation, notation becomes a chant, and students find the one wrong note
4. Meter Makers: does the bar add up in 2/4, 3/4 and 4/4, how 6/8 is counted (1 la li, 2 la li), and 3/4 or 6/8
5. Rhythm Ensemble: compose a four-bar rhythm that follows rules, then read a three-part rhythm score

THE NOTATION
Rhythms are written on a one-line staff with a neutral clef, the way most rhythm-reading books do it. They use quarter, half, dotted half and whole notes, eighths and sixteenths in beamed groups, a dotted quarter and an eighth, syncopation, quarter, half and eighth rests, and 2/4, 3/4, 4/4 and 6/8. Every bar adds up to its time signature, and every answer key redraws the rhythms with the answers.

WHY IT WORKS FOR SUBS
• Short and full versions: do the CORE steps in {ALL_LO} to {max(MIN_SHORT.values())} minutes, or every step in up to {ALL_HI} minutes
• Any day, any order, any grade from 6 to 8
• Nothing to play, sing or plug in
• Prints well in black and white
• Evergreen: no season or date

Part of the Hudson Beat No-Tech Sub Plan Series. Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this. Follow the Hudson Beat store for new music resources every week."""


def upload_md():
    contents = "\n".join(f"- {a}: {rng(f, l)}" + (f" ({u})" if u else "") for a, f, l, u in PARTS)
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 157)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`. This file is written by `gen.py`.

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL} pages, US Letter portrait.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages.

## 1. Title

```
{LISTING_TITLE}
```
({len(LISTING_TITLE)} characters; the limit is 80.) No seasonal word, so it can be listed and found all year.

## 2. Description

```
{desc()}
```

## 3. Grades

6th, 7th, 8th (`6th-grade`, `7th-grade`, `8th-grade` in tpt.json; three of TpT's four boxes).

## 4. Subjects

Music

## 5. Tags

{", ".join(TAGS)}

## 6. Format and answer key

PDF, {TOTAL} pages, answer key included.

## 7. Price

${PRICE} (single license; multiple-license price the same in tpt.json). Evergreen: no seasonal word, no date.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the Rhythm Chart, Day 2 Sheet A, the Day 4 sub script and the Day 3 answer key.

## 9. Contents

{contents}

## 10. Before you publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Cover picture is a large excerpt of the product's own Day 1 Sheet A, drawn in code (no library picture); see the 157 line in the art usage log.
- [ ] Series: part of the Hudson Beat No-Tech Sub Plan Series with 143 (middle school, five themes) and 155 (emergency folder, K-5). This item is the rhythm and notation edition: different content, grades 6-8.
- [ ] Run `python3 tools/tpt-validate.py tpt/157-middle-school-sub-plans-rhythm-notation` and `node tools/tpt.js publish tpt/157-middle-school-sub-plans-rhythm-notation --dry-run` first to confirm the tags and tax code.
"""


def build():
    os.makedirs(BUILD, exist_ok=True)
    full = write("resource.html", html_doc(all_pages(False), TITLE))
    prev = write("preview.html", html_doc(preview_pages(), "Preview"))
    reset_registry()
    sq = [write("cover.html", cover_square("mock.png")), write("p1.html", preview_square_1(f"{SHOTS1[0]}.png")),
          write("p2.html", preview_square_2([f"{k}.png" for k in SHOTS2])),
          write("p3.html", preview_square_3([(f"{k}.png", SHOT_LABEL[k]) for k in SHOTS3]))]
    errs = verify_data()
    if errs:
        print("\n".join(errs))
        sys.exit("data check failed; not rendering")
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}])
    for key in set(SHOTS1 + SHOTS2 + SHOTS3):
        big = key in SHOTS1
        pdf_png(PDF, IX[key], key, (50 if LOW_RES else 130) if big else ((50 if LOW_RES else 110) if key in SHOTS2 else (40 if LOW_RES else 80)))
    pdf_png(PDF, IX["d4a"], "mock", 60 if LOW_RES else 100)
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 1 if LOW_RES else 2}
            for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(TOTAL), f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"built {PDF} ({TOTAL} pages), {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json" + (" [LOW RES]" if LOW_RES else ""))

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


def verify_images():
    errs = []
    from PIL import Image
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        name = os.path.basename(p)
        im = Image.open(p).convert("L")
        if im.size != (2000, 2000):
            errs.append(f"{name}: not 2000x2000")
            continue
        px = im.load()
        rows = [sum(1 for x in range(0, 2000, 8) if px[x, y] < 200) for y in range(0, 2000, 2)]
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
        if t.count('class="swm"') != 1:
            errs.append(f"{hn}: expected exactly one PREVIEW watermark")
    cv = open(os.path.join(BUILD, "cover.html")).read()
    txt = re.sub(r"<[^>]+>", " ", cv)
    for need in ("Rhythm &amp; Notation", "Middle School Music Sub Plans", "5 days", f"{TOTAL} pages", "Grades 6–8", "No tech", "Keys included", "10 sheets"):
        if need not in txt:
            errs.append(f"cover lacks '{need}'")
    if "tpt/" + "_art" in open(os.path.join(HERE, "gen.py")).read():
        errs.append("gen.py references the art library")
    return errs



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
      const BOX = '.it, .kline, .rc, .opts, .chantbox, .rule2, .refg, .kcol, .drawbox, .two, .cells, .scl, .kvg, .tkg, .story, .wbox, .fb, .gk, .tile, .box, .top, .doc table, .doc p, .doc ul, .doc ol, .fbox, .draw, .ticket, .tk, .tempo, .chips, .scale, .cell, .tb, .bnote, .leg, .certf, .gsv, .pbar';
      const FILL = '.it, .kline, .rc, .opts, .chantbox, .rule2, .refg, .kcol, .kv2, .wr, .ans2, .cb, .opt, .row, .kv, .ln2, .drawbox, .two, .cells, .scl, .kvg, .tkg, .story, .tk, .seat, .seatgrid, .wbox, .fb, .gk, .tile, .box, .fbox, .draw, .ticket, .tempo, table, .wl, .chips, .scale, .fam, .cell, .tb, .bnote, .leg, .certf, .gsv, .pbar, .lgrid, .trow';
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
        pg.querySelectorAll('.wbox, .fb, .gk, .tile, .box, .ticket, .tk, .tempo, .fbox, .cell, .bnote, .certf, .tb').forEach(bx => {
          if (bx.scrollWidth > bx.clientWidth + 1 || bx.scrollHeight > bx.clientHeight + 1) res.push(`page ${i + 1}: content overflows a ${bx.className} box`);
          const br = bx.getBoundingClientRect();
          bx.querySelectorAll(':scope > *').forEach(ch => { const r = ch.getBoundingClientRect(); if (r.height && r.bottom > br.bottom + 0.5) res.push(`page ${i + 1}: a child spills out of a ${bx.className} box`); });
        });
        pg.querySelectorAll('.tile').forEach(c => {
          const cr = c.getBoundingClientRect();
          c.querySelectorAll('.tt, svg').forEach(e => { const r = e.getBoundingClientRect(); if (r.bottom > cr.bottom - 4 || r.right > cr.right - 4) res.push(`page ${i + 1}: stamp content too close to the cut line`); });
        });
        pg.querySelectorAll('svg.riser').forEach(sv => { const sr = sv.getBoundingClientRect(); const rs = sv.querySelectorAll('rect.rs'); if (rs.length !== 24) res.push(`page ${i + 1}: ${rs.length} riser seats drawn, need 24`); rs.forEach((e, j) => { const r = e.getBoundingClientRect(); if (r.left < sr.left + 4 || r.right > sr.right - 4 || r.top < sr.top + 4 || r.bottom > sr.bottom - 4) res.push(`page ${i + 1}: riser seat ${j + 1} clipped by the drawing box`); if (r.width > 80 || r.height > 80) res.push(`page ${i + 1}: riser seat ${j + 1} stretched (${r.width.toFixed(0)}x${r.height.toFixed(0)}px)`); }); });
        pg.querySelectorAll('.gk').forEach(g => { const s = g.querySelector('svg').getBoundingClientRect(), gr = g.getBoundingClientRect(); if (s.top < gr.top + 6 || s.bottom > gr.bottom - 6) res.push(`page ${i + 1}: glyph too close to its box edge`); });
        let maxb = 0;
        pg.querySelectorAll('*').forEach(el => { if (skip(el)) return; const r = el.getBoundingClientRect(); if (r.height > 0 && r.width > 0 && ((el.children.length === 0 && ((el.textContent || '').trim() || el.matches('svg, img'))) || el.matches(FILL))) maxb = Math.max(maxb, r.bottom); });
        if (i > 0 && ftop - maxb > 105) res.push(`page ${i + 1}: blank band of ${(ftop - maxb).toFixed(0)}px above the footer (over 10% of the page)`);
        const ys = [];
        pg.querySelectorAll('.rb > *, .lgrid > *, .doc > table, .doc > h2, .doc > p, .doc > ul, .doc > ol, .doc > .cols, .sg').forEach(e => { const r = e.getBoundingClientRect(); if (r.height) ys.push([r.top, r.bottom]); });
        ys.sort((a, c) => a[0] - c[0]);
        for (let k = 1; k < ys.length; k++) if (ys[k][0] - ys[k - 1][1] > 105) res.push(`page ${i + 1}: blank band of ${(ys[k][0] - ys[k - 1][1]).toFixed(0)}px between blocks`);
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
        });
        for (let a = 0; a < shots.length; a++) for (let c = a + 1; c < shots.length; c++) if (shots[a].right + 8 + 8 > shots[c].left && shots[a].left < shots[c].left && shots[a].bottom > shots[c].top) res.push(`square ${i + 1}: page shots lack a gutter`);
        sq.querySelectorAll('.lbl, .lbl span, .pill, .sub, .hd, .tg, .gtl').forEach(el => {
          const r = el.getBoundingClientRect();
          if (r.bottom > btop - 8) res.push(`square ${i + 1}: ${el.className} "${el.textContent.trim().slice(0, 24)}" within 8px of the band`);
          if (r.left < sr.left + 24 || r.right > sr.right - 24) res.push(`square ${i + 1}: text "${el.textContent.trim().slice(0, 24)}" too close to the side edge`);
        });
        sq.querySelectorAll('.tc').forEach(el => { if (el.scrollWidth > el.clientWidth + 1) res.push(`square ${i + 1}: a chip overflows`); });
        sq.querySelectorAll('img').forEach(im => { if (!im.complete || im.naturalWidth === 0) res.push(`square ${i + 1}: an image did not load`); });
        sq.querySelectorAll('svg').forEach(sv => { const r = sv.getBoundingClientRect(); if (r.left < sr.left + 24 || r.right > sr.right - 24) res.push(`square ${i + 1}: a glyph is too close to the side edge`); });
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


COVER_JS = r"""
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 1000 } });
  await p.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => {
    const out = [];
    const q = s => [...document.querySelectorAll(s)];
    q('.tt1').forEach(e => { const r = e.getBoundingClientRect(); if (r.left < 24 || r.right > 976) out.push('title line too wide: ' + e.innerText + ' ' + r.left.toFixed(0) + '-' + r.right.toFixed(0)); });
    const big = q('.tt1.hd')[0];
    if (big && parseFloat(getComputedStyle(big).fontSize) < 120) out.push('big title line is under 12% of the height');
    const blk = q('.hcard, .rib2, .shot, .num2').map(e => [e, e.getBoundingClientRect()]);
    blk.forEach(([e, r]) => { if (r.left < 40 || r.right > 960) out.push(e.className + ' outside the colour block sides'); });
    const rb = q('.rib2').map(e => e.getBoundingClientRect());
    const sh = q('.shot')[0];
    if (sh) { const s = sh.getBoundingClientRect(); rb.forEach(x => { if (!(x.right < s.left || x.left > s.right || x.bottom < s.top || x.top > s.bottom)) out.push('a ribbon covers the page mockup'); }); }
    const card = q('.hcard')[0].getBoundingClientRect();
    if (sh) { const s = sh.getBoundingClientRect(); if (s.left < card.right + 4) out.push('page mockup touches the excerpt card'); }
    rb.forEach(x => { if (x.left < card.right + 4) out.push('a ribbon touches the excerpt card'); });
    const titleTop = q('.tt1')[0].getBoundingClientRect().top;
    q('.hcard svg, .hcard').forEach(e => { if (e.getBoundingClientRect().bottom > titleTop - 8) out.push('excerpt card runs into the title'); });
    const ser = document.querySelector('.ser'), band = document.querySelector('.band');
    const sub = q('.sub')[0].getBoundingClientRect();
    if (ser && sub.bottom > ser.getBoundingClientRect().top - 6) out.push('subtitle touches the series bar');
    if (ser && ser.getBoundingClientRect().bottom > band.getBoundingClientRect().top - 6) out.push('series bar touches the band');
    return out;
  });
  console.log(JSON.stringify(r));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
"""


def verify_cover_dom():
    js = write("cover-check.js", COVER_JS)
    r = subprocess.run(["node", js, os.path.join(BUILD, "cover.html")], capture_output=True, text=True, env=node_env())
    if r.returncode != 0:
        return [f"cover check failed: {r.stderr[-300:]}"]
    return [f"cover.html: {x}" for x in json.loads(r.stdout.strip().splitlines()[-1])]


# ---------------------------------------------------------------- data checks (rhythms re-read from the drawn SVG)
SVG_RE = re.compile(r'<svg class="ns".*?</svg>', re.S)


def flat_bars(bars):
    return [t for b in bars for t in b]


def norm_tokens(toks):
    return [(t[0], F(t[1])) if isinstance(t, tuple) else t for t in toks]


def read_all(errs, htmls):
    """read every drawn line in the given html files and compare with what was registered."""
    RD = {}
    found = {}
    for h in htmls:
        for m in SVG_RE.finditer(open(h).read()):
            uid = re.search(r'data-id="([^"]+)"', m.group(0)).group(1)
            found.setdefault(uid, set()).add(m.group(0))
    for uid, txts in found.items():
        if len(txts) != 1:
            errs.append(f"line {uid} is drawn differently in different files")
        if uid not in LINES:
            errs.append(f"drawn line {uid} was not registered by the generator")
            continue
        if next(iter(txts)) != LINES[uid]:
            errs.append(f"line {uid}: the drawn svg differs from the generator's")
    for uid in LINES:
        if uid not in found:
            errs.append(f"registered line {uid} is not on any page")
    for uid, svgt in LINES.items():
        e0 = len(errs)
        res = read_line(svgt, errs)
        if res is None:
            continue
        exp = EXP[uid]
        ts = exp["ts"]
        mode = exp["mode"]
        if res["ts"] != ts:
            errs.append(f"{uid}: time signature drawn {res['ts']} but registered {ts}")
        if mode in ("normal", "gap"):
            must_add(res, errs, ts)
        if mode in ("normal", "wrong", "gap", "free"):
            got = [norm_tokens(b["tokens"]) if b["tokens"] is not None else None for b in res["bars"]]
            want = [norm_tokens(b) for b in exp["bars"]]
            if got != want:
                errs.append(f"{uid}: the notation reads as {got} but the data says {want}")
            for b, wb in zip(res["bars"], exp["bars"]):
                if b["dur_events"] != bar_dur(wb):
                    errs.append(f"{uid}: a bar's drawn length differs from the data")
        elif mode == "cont":
            if len(res["bars"]) != 1 or res["bars"][0]["tokens"] is None:
                errs.append(f"{uid}: a bar-line-less line must read as one stretch")
            else:
                toks = res["bars"][0]["tokens"]
                if toks != flat_bars(exp["bars"]):
                    errs.append(f"{uid}: the notes read as {toks}, data says {flat_bars(exp['bars'])}")
                T = F(TS_BEATS[ts])
                t, cuts, at = F(0), [], F(0)
                parts_, cur = [], []
                for tid in toks:
                    cur.append(tid)
                    t += TOK[tid]["dur"]
                    if t % T == 0:
                        parts_.append(cur)
                        cur = []
                    elif (t // T) != ((t - TOK[tid]["dur"]) // T) and (t % T) != 0:
                        errs.append(f"{uid}: a note crosses a bar line position")
                if cur or parts_ != exp["bars"]:
                    errs.append(f"{uid}: the notes do not split cleanly into bars of {tsname(ts)}")
        elif mode == "blank":
            if any(not b["blank"] for b in res["bars"]) or len(res["bars"]) != len(exp["bars"]):
                errs.append(f"{uid}: a blank staff has notes or the wrong number of bars")
            must_add(res, errs, ts)
        RD[uid] = res
    return RD


def verify_data():
    errs = []
    # steps and minutes
    for d, st in STEPS.items():
        cores = [s[2] for s in st if s[1]]
        if len(st) != 6 or cores.count("Exit ticket") != 1 or sum(1 for s in st if "Sheet A" in s[2]) != 1:
            errs.append(f"day {d}: needs 6 steps, one Sheet A step and the exit ticket as a core step")
        if not (24 <= MIN_SHORT[d] <= 37) or not (40 <= MIN_FULL[d] <= 46):
            errs.append(f"day {d}: short {MIN_SHORT[d]} / full {MIN_FULL[d]} minutes outside the target")
    if sorted(D1B_ORDER) != list(range(5)) or D1B_ORDER == list(range(5)):
        errs.append("day 1 sheet B chants must be a scrambled permutation")
    if len({tuple(b) for b in D1B_M}) != 5:
        errs.append("day 1 sheet B rhythms must be different")
    if len({tuple(map(tuple, b)) for b, _ in D1A}) != 4:
        errs.append("day 1 sheet A lines must differ")
    for (ts, good, bads, pos) in D3A_PICK:
        opts = [tuple(b) for b in bads] + [tuple(good)]
        if len(set(opts)) != 3 or any(bar_dur(b) != TS_BEATS[ts] for b in opts):
            errs.append(f"day 3 pick: options must be three different full bars: {good}")
    if sorted(p for *_, p in D3A_PICK) == [0, 0, 0, 0]:
        errs.append("day 3 picks: the right letter must vary")
    for ts, good, bad in D3B_SPOT:
        d3_spot(good, bad)
    for ts, toks, rec in D2B_RECIPE:
        if bar_dur(toks) != TS_BEATS[ts]:
            errs.append(f"recipe {toks} does not add to {tsname(ts)}")
    for bars, ts, samp in D2A_GAP:
        for b in bars:
            if any(isinstance(t, tuple) for t in b):
                if bar_dur(fill_bar(b, samp)) != TS_BEATS[ts] or bar_dur(samp) != gap_beats(b):
                    errs.append(f"gap sample {samp} does not fill its gap")
    if not d5_rules_ok(D5_SAMPLE):
        errs.append("day 5 sample composition breaks its own rules")
    t = tutti()
    if len(t) < 3 or len(ens_rests()) != 1:
        errs.append(f"day 5 ensemble: need at least 3 shared starts and exactly one part with a rest ({len(t)}, {ens_rests()})")
    for name, part_ in ENS.items():
        if len(part_) != 2 or any(len(s) != 2 or any(bar_dur(b) != 4 for b in s) for s in part_):
            errs.append(f"ensemble part {name} must be 2 systems of 2 full bars")
    if len({tsname(meter_of(b)) for b in D2B_METER}) != 3:
        errs.append("day 2 meter items must use 2/4, 3/4 and 4/4")
    if {tsname(meter_of([b])) for b in D4A_PICK} != {"3/4", "6/8"} or sum(1 for b in D4A_PICK if meter_of([b]) == T68) != 3:
        errs.append("day 4 part B needs three 3/4 and three 6/8 bars")
    if [verdict(ts, b)[0] for ts, b in D4A_ADD] != ["adds up", "too many", "too few", "too few", "too many", "adds up"]:
        errs.append("day 4 part A verdicts changed")
    # all drawn lines
    all_pages(False)
    html = os.path.join(BUILD, "resource.html")
    if not os.path.exists(html):
        errs.append("build/resource.html missing: run gen.py first")
        return errs
    RD = read_all(errs, [html, os.path.join(BUILD, "cover.html")])
    if errs:
        return errs
    # independent re-derivation of the answers from what the pictures show
    def evs(uid, bi):
        return RD[uid]["bars"][bi]["events"]

    for i, (bars, ts) in enumerate(D1A_B, 1):
        for bi, b in enumerate(bars):
            n = sum(1 for e in evs(f"d1a-B{i}", bi) if not e["kind"].startswith("r"))
            if n != sounds(b):
                errs.append(f"d1a-B{i} bar {bi + 1}: picture shows {n} sounds, key says {sounds(b)}")
    for i, (bars, ts) in enumerate(D1B_A, 1):
        for bi, b in enumerate(bars):
            n = sum(e["dur"] for e in evs(f"d1b-A{i}", bi) if e["kind"].startswith("r"))
            if n != silent_beats(b):
                errs.append(f"d1b-A{i} bar {bi + 1}: picture shows {n} beats of silence, key says {silent_beats(b)}")
    printed = [chant(D1B_M[j]) for j in D1B_ORDER]
    for i in range(1, 6):
        ch = " ".join(TOK[t]["word"] for t in RD[f"d1b-B{i}"]["bars"][0]["tokens"])
        mine = [k for k, c in enumerate(printed) if " ".join(c.split()) == ch]
        if mine != [D1B_ORDER.index(i - 1)]:
            errs.append(f"d1b-B{i}: the drawn rhythm matches chants {mine}, key says {D1B_ORDER.index(i - 1)}")
    for i, bars in enumerate(D2B_METER, 1):
        r = RD[f"d2b-B{i}"]
        d = {b["dur_events"] for b in r["bars"]}
        toks = flat_bars([b["tokens"] for b in r["bars"]])
        got = tsname(T68 if any(t in COMPOUND for t in toks) else {2: T24, 3: T34, 4: T44}[int(next(iter(d)))])
        if len(d) != 1 or got != tsname(meter_of(bars)):
            errs.append(f"d2b-B{i}: picture reads as {got}, key says {tsname(meter_of(bars))}")
    for i, (ts, good, bad) in enumerate(D3B_SPOT, 1):
        toks = RD[f"d3b-A{i}"]["bars"][0]["tokens"]
        diff = [k for k, (a, b) in enumerate(zip(good, toks)) if a != b]
        if diff != [d3_spot(good, bad)[0] - 1] or TOK[toks[diff[0]]]["word"] != d3_spot(good, bad)[1]:
            errs.append(f"d3b-A{i}: picture/chant mismatch is not the keyed one")
    for i, (ts, bar) in enumerate(D4A_ADD, 1):
        r = RD[f"d4a-A{i}"]["bars"][0]
        v = "adds up" if r["dur_events"] == TS_BEATS[ts] else ("too many" if r["dur_events"] > TS_BEATS[ts] else "too few")
        if (v, r["dur_events"]) != verdict(ts, bar):
            errs.append(f"d4a-A{i}: picture reads {v}, key says {verdict(ts, bar)}")
    for i, bar in enumerate(D4A_PICK, 1):
        toks = RD[f"d4a-B{i}"]["bars"][0]["tokens"]
        got = "6/8" if any(t in COMPOUND for t in toks) else "3/4"
        if got != tsname(meter_of([bar])):
            errs.append(f"d4a-B{i}: picture reads {got}")
    # ensemble: onsets read from the pictures
    ons, sound1 = [], None
    for pn in "123":
        s, t0 = set(), F(0)
        for si in (1, 2):
            r = RD[f"d5b-{pn}{si}"]
            for bi, b in enumerate(r["bars"]):
                t = t0
                for e in b["events"]:
                    if not e["kind"].startswith("r"):
                        s.add(t)
                    t += e["dur"]
                    if pn == "2" and si == 1 and bi == 0 and not e["kind"].startswith("r"):
                        sound1 = (sound1 or 0) + 1
                t0 += 4
        ons.append(s)
    if sorted(set.intersection(*ons)) != tutti() or sound1 != sounds(ENS["Part 2 · Apples"][0][0]):
        errs.append("ensemble: shared starts or bar-1 sounds read from the pictures differ from the key")
    for i, (bars, ts, samp) in enumerate(D2A_GAP, 1):
        gb = next(b for b in RD[f"d2a-A{i}"]["bars"] if b["gaps"])
        if gb["gaps"][0][1] != gap_beats(next(b for b in bars if any(isinstance(t, tuple) for t in b))):
            errs.append(f"d2a-A{i}: drawn gap width differs from the key")
    # ensemble parts line up: same bar edges in every part
    for si in (1, 2):
        xs = [RD[f"d5b-{pn}{si}"]["bounds"] for pn in "123"]
        if not (xs[0] == xs[1] == xs[2]):
            errs.append("ensemble: the three parts' bar lines do not line up")
    ef = RD["early-1"]
    bad = [i + 1 for i, b in enumerate(ef["bars"]) if b["dur_events"] != 3]
    if bad != [3]:
        errs.append(f"early finisher 1: wrong bar reads as {bad}")
    if sum(e["dur"] for b in RD["early-2"]["bars"] for e in b["events"] if e["kind"].startswith("r")) != 8:
        errs.append("early finisher 2: silent beats are not 8")
    r5 = RD["tix-5"]["bars"][0]
    if sum(e["dur"] for e in r5["events"] if e["kind"].startswith("r")) != silent_beats(TIX[5][1]):
        errs.append("ticket 5: silent beats differ")
    if RD["tix-2"]["bars"][0]["gaps"][0][1] != 2:
        errs.append("ticket 2: gap is not 2 beats")
    # sample composition and the three-way checks on the key sheet
    toks5 = [b["tokens"] for u_ in ("k5-A1", "k5-A2") for b in RD[u_]["bars"]]
    if not d5_rules_ok(toks5):
        errs.append("day 5 key sample, read from its picture, breaks the composer's rules")
    return errs


def verify_layout():
    js = write("layout.js", LAYOUT_JS)
    files = [os.path.join(BUILD, x) for x in ("resource.html", "preview.html", "cover.html", "p1.html", "p2.html", "p3.html")]
    if not all(os.path.exists(x) for x in files):
        return ["build html missing: run gen.py first"]
    r = subprocess.run(["node", js, *files], capture_output=True, text=True, env=node_env())
    if r.returncode != 0:
        return [f"layout script failed: {r.stderr[-300:]}"]
    return json.loads(r.stdout.strip().splitlines()[-1]) + verify_cover_dom()


def key_text_errors(flat):
    errs = []
    for kp_key, items in KEYTXT.items():
        kp = flat[IX[kp_key] - 1]
        for a, b in items:
            if norm(f"{a} {b}") not in kp:
                errs.append(f"{kp_key}: '{a} {b}' not printed on the key page")
    # chants and prompts printed on the sheets equal the data
    for i, (ts, bars) in enumerate(D3A_WRITE, 1):
        for b in bars:
            if norm(chant(b)) not in flat[IX["d3a"] - 1]:
                errs.append(f"d3a: chant '{chant(b)}' not printed")
    for ts, good, bad in D3B_SPOT:
        if norm(chant(good)) not in flat[IX["d3b"] - 1]:
            errs.append(f"d3b: chant '{chant(good)}' not printed")
    for ts, bars in D3B_WRITE:
        for b in bars:
            if norm(chant(b)) not in flat[IX["d3b"] - 1]:
                errs.append(f"d3b: chant '{chant(b)}' not printed")
    for j in D1B_ORDER:
        if norm(chant(D1B_M[j])) not in flat[IX["d1b"] - 1]:
            errs.append(f"d1b: chant '{chant(D1B_M[j])}' not printed")
    for tid in SIMPLE + COMPOUND:
        if norm(TOK[tid]["word"]) not in flat[IX["ref"] - 1]:
            errs.append(f"chart: word '{TOK[tid]['word']}' missing")
    return errs


def verify_files():
    errs = []
    from pypdf import PdfReader
    from PIL import Image
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON]:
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
                errs.append(f"{os.path.basename(path)} p{i + 1}: {w:.0f}x{h:.0f}pt, not US Letter")
        errs += footer_errors(path)
        fonts = pdf_fonts(path)
        for name, emb in fonts:
            if emb != "yes":
                errs.append(f"{os.path.basename(path)}: font {name} not embedded")
            if not re.search(r"oswald|sourcesans|bravura", name.lower()):
                errs.append(f"{os.path.basename(path)}: unexpected font {name}")
        names = " ".join(n for n, _ in fonts).lower().replace(" ", "")
        for fam in ("oswald", "sourcesans3", "bravura"):
            if fam not in names:
                errs.append(f"{os.path.basename(path)}: {fam} not found in PDF fonts")
    rd = PdfReader(PDF)
    txt = [subprocess.run(["pdftotext", "-f", str(i + 1), "-l", str(i + 1), PDF, "-"], capture_output=True, text=True, check=True).stdout for i in range(len(rd.pages))]
    flat = [norm(t) for t in txt]
    for i, t in enumerate(flat):
        if i > 0 and "Brian Lotze · Hudson Beat" not in t:
            errs.append(f"page {i + 1}: footer missing")
        if i > 0 and not re.search(rf"Page {i + 1}\s*$", t.strip()) and not re.search(rf"Page {i + 1}(?! \d)", t[-40:]):
            errs.append(f"page {i + 1}: page number in the footer is wrong")
    all_pages(False)
    errs += key_text_errors(flat)
    for d in range(1, 6):
        sp = flat[IX[f"d{d}s"] - 1]
        mins = [int(x) for x in re.findall(r"(\d+) min\b", sp)]
        if sum(mins) != MIN_FULL[d] or len(mins) != 6:
            errs.append(f"day {d} script minutes add to {sum(mins)} over {len(mins)} steps, not {MIN_FULL[d]}")
        if f"{MIN_SHORT[d]} minutes" not in sp or f"{MIN_FULL[d]} minutes" not in sp:
            errs.append(f"day {d} script lacks its short/full times")
        if len(re.findall(r"\bCORE\b", sp)) - 1 != sum(1 for s in STEPS[d] if s[1]) or sp.count("OPTIONAL") != sum(1 for s in STEPS[d] if not s[1]):
            errs.append(f"day {d} script: CORE/OPTIONAL tags do not match the data")
        for k in (f"d{d}a", f"d{d}b", f"k{d}", "tix", "ref"):
            if f"page {IX[k]}" not in sp:
                errs.append(f"day {d} script does not point to {k} (page {IX[k]})")
        for band in "ab":
            if f"Answer key on page {IX[f'k{d}']}" not in flat[IX[f'd{d}{band}'] - 1]:
                errs.append(f"day {d}{band}: answer key reference missing")
    gl = flat[IX["glance"] - 1]
    for d in range(1, 6):
        for need in (f"{MIN_SHORT[d]} min", f"{MIN_FULL[d]} min", f"page {IX[f'd{d}s']}", f"{IX[f'd{d}a']}, {IX[f'd{d}b']}"):
            if need not in gl:
                errs.append(f"days at a glance: day {d} lacks '{need}'")
    tn = flat[1]
    for f, l in [("start", "ref"), ("d1s", "d1b"), ("d2s", "d2b"), ("d3s", "d3b"), ("d4s", "d4b"), ("d5s", "d5b"), ("early", "report"), ("k1", "k6")]:
        if prange(f, l) not in tn:
            errs.append(f"teacher notes: pages {prange(f, l)} not found")
    if f"{TOTAL} pages" not in tn:
        errs.append("teacher notes: total page count missing")
    alltext = " ".join(flat).lower()
    for bad in BANNED:
        if re.search(rf"\b{bad}\b", alltext):
            errs.append(f"resource text mentions '{bad}'")
    if re.search(r"\bai\b", alltext) or "%" in alltext:
        errs.append("resource text mentions AI or a percentage")
    for m in re.finditer(r"\b[Pp]ages? (\d+)(?:–(\d+))?(?: and (\d+))?", " ".join(flat[1:])):
        for g in m.groups():
            if g and not 1 <= int(g) <= TOTAL:
                errs.append(f"cross-reference to page {g} does not exist")
    ptxt = [PdfReader(PREVIEW_PDF).pages[i].extract_text() for i in range(len(PREVIEW_PICKS))]
    if sum("PREVIEW" in t for t in ptxt) != len(PREVIEW_PICKS):
        errs.append("preview PDF: watermark missing on some pages")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        if Image.open(p).size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000 (low-res build?)")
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
    opts = json.load(open(os.path.join(TPT, "TAG-OPTIONS.json")))["options"]
    for tg in tj["tags"]:
        if tg not in opts:
            errs.append(f"tag '{tg}' not in TAG-OPTIONS.json")
    so = json.load(open(os.path.join(TPT, "SUBJECT-OPTIONS.json")))
    so = so if isinstance(so, list) else so.get("options", [])
    for sb in tj["subjects"]:
        if sb not in so:
            errs.append(f"subject '{sb}' not in SUBJECT-OPTIONS.json")
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```\n\((\d+) characters", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block or its character count not found")
    else:
        title = m.group(1).strip()
        if len(title) > 80 or int(m.group(2)) != len(title) or title != LISTING_TITLE:
            errs.append(f"UPLOAD.md: title length/count wrong ({len(title)})")
    m2 = re.search(r"^## 2\. Description\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m2:
        errs.append("UPLOAD.md: description block missing")
    else:
        d = m2.group(1)
        low = d.lower()
        if any(re.search(rf"\b{b}\b", low) for b in BANNED) or re.search(r"\bai\b", low):
            errs.append("UPLOAD.md: description uses a banned word")
        for need in (f"({TOTAL} pages", "leave a rating", "Follow the Hudson Beat store", "Part of the Hudson Beat", f"{ALL_LO} to {max(MIN_SHORT.values())} minutes", f"up to {ALL_HI} minutes"):
            if need not in d:
                errs.append(f"UPLOAD.md: description lacks '{need}'")
        pg_counts = [int(x) for x in re.findall(r"\((\d+) pages?\)", d.split("WHAT'S INCLUDED", 1)[1].split("THE FIVE DAYS")[0])]
        if sum(pg_counts) != TOTAL:
            errs.append(f"UPLOAD.md: described page counts add to {sum(pg_counts)}, not {TOTAL}")
    for need in (f"${PRICE}", f"{TOTAL} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    usage = open(os.path.join(TPT, "_art", "USAGE.md")).read()
    if not re.search(r"^\d{4}-\d\d-\d\d \| 157 \|", usage, re.M):
        errs.append("the art usage log has no line for 157")
    for f in ("release", "uploaded", "QA.md"):
        if os.path.exists(os.path.join(HERE, f)):
            errs.append(f"{f} exists: not written by the builder")
    errs += verify_images()
    errs += verify_layout()
    return errs


def check():
    errs = verify_data()
    if not errs:
        errs += verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs))
        sys.exit(1)
    nl = len(LINES)
    nk = sum(len(v) for v in KEYTXT.values())
    print(f"CHECK OK: {nl} drawn rhythm lines re-read from their SVG (clef, time signature, heads, stems, flags, beams, dots, rests, gaps, bar lines, counts, words); "
          f"every normal bar adds up to its time signature; {nk} printed key answers read back from the PDF; sounds, silent beats, meters, verdicts, mistakes, matches, "
          f"gap sizes and ensemble starts re-derived from the pictures; 5 scripts of {'/'.join(f'{MIN_SHORT[d]}-{MIN_FULL[d]}' for d in range(1, 6))} min with CORE/OPTIONAL tags checked; "
          f"{TOTAL} Letter pages, footers, page references ok; Oswald/Source Sans 3/Bravura embedded; preview {len(PREVIEW_PICKS)} watermarked pages; "
          f"images 2000x2000, edges ok; layout and clipping ok; tpt.json and UPLOAD.md ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
