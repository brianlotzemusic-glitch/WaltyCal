#!/usr/bin/env python3
"""Instrument Families Posters and Orchestra Lineup Coloring (TpT 100): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   re-read the rendered pages and verify every family count, drawn part, answer key, page reference and the layout

All instrument pictures are original line art drawn in this file from basic SVG shapes (no images are used anywhere).
--check loads the rendered HTML in Chromium and reads back what is really on the pages: it counts the drawn parts
(strings, valves, mallets, ...) and compares them with what the text claims, recomputes every answer key from the
family of each instrument, and measures padding, footer gaps and text-on-line collisions.

Rendering uses Playwright + Chromium (HTML/SVG -> PDF/PNG) with the OFL fonts in ../fonts.
"""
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

SLUG = "instrument-families-posters-and-orchestra-lineup-coloring"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#B5502D"      # one accent: warm terracotta
TINT = "#F7E4D9"        # pale tint of the accent (instrument fills)
DISCLOSURE = "Created with the help of digital and AI tools. Notation and answer keys are verified before release."
TITLE = "Instrument Families"
LISTING_TITLE = "Instrument Families Posters & Orchestra Lineup Coloring | Sorting, Quiz Gr 2-6"
PRICE = "5.00"
TAGS = ["Posters", "Printables", "Activities", "Worksheets", "Assessment", "Bulletin Board Ideas"]
SUBJECTS = ["Music", "Instrumental Music"]
GRADES = ["3rd-grade", "4th-grade", "5th-grade", "6th-grade"]

# ------------------------------------------------------------------ content (one source for every page, key and listing)
# claims: (words shown under the picture, part key, expected count or None = at least one drawn)
FAMILIES = [
    dict(key="strings", name="Strings", letter="A", colour="red", how="Strings shake when they are bowed or plucked.",
         head="Sound starts with a vibrating string.",
         body="Players draw a bow across the strings or pluck them with their fingers. The string shakes. The hollow wooden body makes the sound bigger.",
         others=["viola", "double bass"],
         fact="A bow is strung with hair, usually horsehair.", short="Bow or pluck"),
    dict(key="woodwinds", name="Woodwinds", letter="B", colour="blue", how="Moving air shakes inside the instrument.",
         head="Sound starts with moving air.",
         body="Players blow air into or across the instrument, and the air inside the tube shakes. Covering holes or pressing keys changes the notes. A flute player blows across a hole. A clarinet player blows against a thin reed.",
         others=["oboe", "bassoon", "piccolo", "saxophone"],
         fact="The saxophone is made of metal, but it is a woodwind because it makes sound with a reed.", short="Blow air, keys or holes"),
    dict(key="brass", name="Brass", letter="C", colour="yellow", how="Buzzing lips shake the air in a metal tube.",
         head="Sound starts with a buzzing lip.",
         body="Players buzz their lips into a cup-shaped mouthpiece. The buzz shakes the air inside a long metal tube, and the bell sends the sound out. A trumpet has 3 valves. A trombone has a slide.",
         others=["French horn", "tuba"],
         fact="Uncoiled, a trumpet's tubing would be about 5 feet (1.5 m) long. A trombone's would be about 9 feet (2.7 m).", short="Buzz your lips"),
    dict(key="percussion", name="Percussion", letter="D", colour="green", how="Hit it, shake it or scrape it.",
         head="Sound starts with a hit, a shake or a scrape.",
         body="Players strike instruments with sticks, mallets or hands, or they shake or scrape them. A snare drum has wires called snares under the bottom head, and they buzz when the drum is hit. On a xylophone, short bars sound higher and long bars sound lower.",
         others=["timpani", "cymbals", "triangle"],
         fact="The xylophone and timpani play notes. A snare drum has no exact pitch.", short="Hit, shake or scrape"),
]
FAM = {f["key"]: f for f in FAMILIES}
NFAM = len(FAMILIES)

INSTRUMENTS = [  # order = family order, two pictured instruments per family
    dict(key="violin", name="Violin", family="strings", claims=[("4 strings", "string", 4), ("a bow", "bow", 1), ("a scroll", "scroll", 1)]),
    dict(key="cello", name="Cello", family="strings", claims=[("4 strings", "string", 4), ("a bow", "bow", 1), ("an endpin", "endpin", 1)]),
    dict(key="flute", name="Flute", family="woodwinds", claims=[("keys", "key", None), ("a hole to blow across", "embouchure hole", 1)]),
    dict(key="clarinet", name="Clarinet", family="woodwinds", claims=[("a mouthpiece", "mouthpiece", 1), ("a reed", "reed", 1), ("keys", "key", None), ("a bell", "bell", 1)]),
    dict(key="trumpet", name="Trumpet", family="brass", claims=[("a mouthpiece", "mouthpiece", 1), ("3 valves", "valve", 3), ("a bell", "bell", 1)]),
    dict(key="trombone", name="Trombone", family="brass", claims=[("a mouthpiece", "mouthpiece", 1), ("a slide", "slide", 1), ("a bell", "bell", 1)]),
    dict(key="snare drum", name="Snare drum", family="percussion", claims=[("a drumhead", "drumhead", 1), ("snares", "snares", 1), ("2 drumsticks", "drumstick", 2)]),
    dict(key="xylophone", name="Xylophone", family="percussion", claims=[("a row of bars", "bar", None), ("2 mallets", "mallet", 2)]),
]
INST = {i["key"]: i for i in INSTRUMENTS}
NINST = len(INSTRUMENTS)
PER_FAM = {f["key"]: [i["key"] for i in INSTRUMENTS if i["family"] == f["key"]] for f in FAMILIES}
assert all(len(v) == 2 for v in PER_FAM.values())
PART_SEL = {"string": '[data-part="string"]', "valve": '[data-part="valves"] ellipse', "drumstick": '[data-part="drumsticks"] circle',
            "mallet": '[data-part="mallets"] circle', "bar": '[data-part="bars"] > rect',
            "key": '[data-part="keys"] > circle, [data-part="keys"] > ellipse'}
MIN_MANY = {"key": 6, "bar": 8}


def claim_text(k):
    return ", ".join(c[0] for c in INST[k]["claims"])


def caption(k):
    return " · ".join(c[0] for c in INST[k]["claims"])


# the 12 sorting cards: the 8 pictured instruments plus 4 word-only cards (3 per family)
WORD_CARDS = [("viola", "strings"), ("oboe", "woodwinds"), ("tuba", "brass"), ("timpani", "percussion")]
CARDS = [(i["key"], i["name"], i["family"], True) for i in INSTRUMENTS] + [(w, w.capitalize(), f, False) for w, f in WORD_CARDS]
CARD_ORDER = ["trumpet", "viola", "xylophone", "flute", "cello", "timpani", "clarinet", "tuba", "snare drum", "violin", "trombone", "oboe"]
CARDS = sorted(CARDS, key=lambda c: CARD_ORDER.index(c[0]))
NCARDS = len(CARDS)
NPIC_CARDS = sum(1 for c in CARDS if c[3])
NWORD_CARDS = NCARDS - NPIC_CARDS
for f in FAMILIES:
    assert sum(1 for c in CARDS if c[2] == f["key"]) == 3

MATCH_ORDER = ["trumpet", "clarinet", "cello", "xylophone", "flute", "trombone", "violin", "snare drum"]
assert sorted(MATCH_ORDER) == sorted(INST)
NMATCH = len(MATCH_ORDER)

QUIZ = [  # (question, family key, reason for the key)
    ("A player pulls a bow across the strings.", "strings", "Bowing makes a string shake."),
    ("A trumpet belongs to which family?", "brass", "Trumpet players buzz their lips in a mouthpiece."),
    ("A xylophone is played with mallets. Which family?", "percussion", "Mallets hit the bars."),
    ("A clarinet makes sound when air shakes a reed. Which family?", "woodwinds", "Air moves a reed inside the mouthpiece."),
    ("A saxophone is made of metal. Which family?", "woodwinds", "It makes sound with a reed, so it is a woodwind."),
    ("A trombone player moves a slide to change the notes. Which family?", "brass", "The slide makes the tube longer or shorter."),
    ("A cello rests on the floor on a spike called an endpin. Which family?", "strings", "A cello is a bowed string instrument."),
    ("A flute player blows across a hole in the tube. Which family?", "woodwinds", "A flute is a woodwind, even when it is made of metal."),
    ("A snare drum has wires called snares. Which family?", "percussion", "You hit a drum to make it sound."),
    ("A tuba is a very large metal instrument with a big bell. Which family?", "brass", "Tuba players buzz their lips into a mouthpiece."),
]
NQUIZ = len(QUIZ)
QCOUNT = {f["key"]: sum(1 for q in QUIZ if q[1] == f["key"]) for f in FAMILIES}

# orchestra lineup, as the audience sees the stage; one COMMON arrangement (layouts vary)
SECTIONS = [  # key, label lines, family, ring (0 = strings row, 1..3 = rows behind), angle from, angle to (degrees; 180 = audience left)
    dict(key="violins1", lines=["First", "violins"], family="strings", ring=0, a0=180, a1=135, ln=(172.0, 584.7), tc=(225.0, 546.7)),
    dict(key="violins2", lines=["Second", "violins"], family="strings", ring=0, a0=135, a1=90, ln=(233.5, 398.0), tc=(304.5, 404.0)),
    dict(key="violas", lines=["Violas"], family="strings", ring=0, a0=90, a1=45, ln=(370.0, 398.0), tc=(416.0, 405.0)),
    dict(key="cellos", lines=["Cellos"], family="strings", ring=0, a0=45, a1=0, ln=(432.7, 586.7), tc=(494.7, 547.7)),
    dict(key="basses", lines=["Double", "basses"], family="strings", ring=1, a0=90, a1=0, ln=(370.0, 260.0), tc=(515.0, 320.0)),
    dict(key="woodwinds", lines=["WOODWINDS"], sub=["flutes · oboes", "clarinets · bassoons"], family="woodwinds", ring=1, a0=180, a1=90, ln=(234.0, 260.0), tc=(295.0, 241.5)),
    dict(key="brass", lines=["BRASS"], sub=["trumpets · horns", "trombones · tuba"], family="brass", ring=2, a0=180, a1=0, ln=(302.0, 146.0), tc=(359.0, 131.5)),
    dict(key="percussion", lines=["PERCUSSION"], sub=["timpani · snare drum", "xylophone · cymbals"], family="percussion", ring=3, a0=180, a1=0, ln=(302.0, 73.6), tc=(359.0, 59.6)),
]
NSEC = len(SECTIONS)
# where the double basses sit, in words: page 8 (lineup), answer key and the drawing (sector angles above) must agree
LINEUP_ROWS = ("Strings sit in front, with the double basses at the right behind the violas and cellos. "
               "Woodwinds sit at the left, with brass and percussion behind them.")
KEY_ROWS = "double basses behind the violas and cellos, woodwinds behind the violins."
SEC_COUNT = {f["key"]: sum(1 for s in SECTIONS if s["family"] == f["key"]) for f in FAMILIES}

# ------------------------------------------------------------------ page map
PAGES = ["cover", "teacher", "chart"] + [f"poster{i}" for i in range(1, NFAM + 1)] + ["lineup", "lineup2"] + \
        [f"colour{i}" for i in range(1, NFAM + 1)] + ["match", "mat", "cards", "quiz", "key", "terms"]
PAGEOF = {k: i + 1 for i, k in enumerate(PAGES)}
TOTAL_PAGES = len(PAGES)
PAGE_NAMES = {"cover": "Cover", "teacher": "Teacher Notes", "chart": "Family Chart", "lineup": "Orchestra Lineup to Color",
              "lineup2": "Orchestra Lineup to Label", "match": "Match the Instrument", "mat": "Cut and Sort: Sorting Mat",
              "cards": "Cut and Sort: Cards", "quiz": "Which Family? Quiz", "key": "Answer Key", "terms": "Terms of Use"}
for _i, _f in enumerate(FAMILIES, 1):
    PAGE_NAMES[f"poster{_i}"] = f"Poster {_i} of {NFAM}: {_f['name']}"
    PAGE_NAMES[f"colour{_i}"] = f"Color the {_f['name']}"
POSTER_OF = {f["key"]: f"poster{i}" for i, f in enumerate(FAMILIES, 1)}
COLOUR_OF = {f["key"]: f"colour{i}" for i, f in enumerate(FAMILIES, 1)}


def R(kind, cap=False):
    return f'<span data-ref="{kind}" data-n="{PAGEOF[kind]}">{"Page" if cap else "page"} {PAGEOF[kind]}</span>'


def RR(k1, k2, cap=False):
    return (f'<span data-ref="{k1}" data-n="{PAGEOF[k1]}" data-ref2="{k2}" data-n2="{PAGEOF[k2]}">'
            f'{"Pages" if cap else "pages"} {PAGEOF[k1]}–{PAGEOF[k2]}</span>')


# ------------------------------------------------------------------ original line art (all drawn here from basic shapes)
def f1(v):
    return f"{v:.1f}"


def cr(pts, closed=False):
    """Catmull-Rom spline through pts, as an SVG cubic path."""
    n = len(pts)
    d = f"M{f1(pts[0][0])} {f1(pts[0][1])}"
    segs = n if closed else n - 1
    for i in range(segs):
        g = (lambda k: pts[k % n]) if closed else (lambda k: pts[max(0, min(n - 1, k))])
        p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2)
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{f1(c1[0])} {f1(c1[1])} {f1(c2[0])} {f1(c2[1])} {f1(p2[0])} {f1(p2[1])}"
    return d + (" Z" if closed else "")


class Inst:
    """One drawn instrument: svg body, its viewBox size, part anchors and counted parts."""
    def __init__(self, svg, w, h, anchors, parts):
        self.svg, self.w, self.h, self.anchors, self.parts = svg, w, h, anchors, parts


def tube(d, w, fill, sw, part=""):
    a = f' data-part="{part}"' if part else ""
    return (f'<g{a}><path d="{d}" fill="none" stroke="#000" stroke-width="{f1(w)}"/>'
            f'<path d="{d}" fill="none" stroke="{fill}" stroke-width="{f1(w - 2 * sw)}" stroke-linecap="butt"/></g>')


def P(part, inner):
    return f'<g data-part="{part}">{inner}</g>'


def bowed(kind, F, sw):
    cello = kind == "cello"
    if cello:
        W, H, cx, y0, L, bf, bw = 330, 640, 120, 18, 540, 0.56, 84
    else:
        W, H, cx, y0, L, bf, bw = 300, 470, 105, 18, 400, 0.56, 64
    bt = y0 + L * (1 - bf)
    bh = L * bf
    right = [(0.40, 0.012), (0.70, 0.07), (0.80, 0.20), (0.70, 0.33), (0.55, 0.44), (0.52, 0.5), (0.58, 0.58), (0.86, 0.70), (1.0, 0.83), (0.82, 0.96), (0.42, 0.995)]
    pts = [(cx, bt)] + [(cx + hw * bw, bt + u * bh) for hw, u in right] + [(cx, bt + bh)] + \
          [(cx - hw * bw, bt + u * bh) for hw, u in reversed(right)]
    out = [P("body", f'<path d="{cr(pts, True)}" fill="{F}"/>')]
    # neck + fingerboard
    ntop = y0 + L * 0.17
    fb_bot = bt + bh * 0.52
    nw0, nw1 = bw * 0.13, bw * 0.24
    out.append(P("neck", f'<path d="M{f1(cx - nw0)} {f1(ntop)} L{f1(cx - nw1)} {f1(fb_bot)} L{f1(cx + nw1)} {f1(fb_bot)} L{f1(cx + nw0)} {f1(ntop)} Z" fill="#fff"/>'))
    # pegbox, pegs and scroll
    sr = bw * 0.2
    pb_top = y0 + sr * 2 - 2
    out.append(P("pegs", f'<rect x="{f1(cx - sr * 0.8)}" y="{f1(pb_top)}" width="{f1(sr * 1.6)}" height="{f1(ntop - pb_top)}" rx="4" fill="{F}"/>' +
                 "".join(f'<ellipse cx="{f1(cx + s * (sr * 0.8 + 6))}" cy="{f1(pb_top + 14 + k * (ntop - pb_top - 24) / 3)}" rx="7" ry="3.6" fill="{F}"/>'
                         for s in (-1, 1) for k in range(2))))
    out.append(P("scroll", f'<circle cx="{f1(cx)}" cy="{f1(y0 + sr)}" r="{f1(sr)}" fill="{F}"/>'
                 f'<path d="M{f1(cx)} {f1(y0 + sr * 0.35)} A{f1(sr * 0.65)} {f1(sr * 0.65)} 0 1 0 {f1(cx + sr * 0.5)} {f1(y0 + sr * 1.3)} A{f1(sr * 0.3)} {f1(sr * 0.3)} 0 0 0 {f1(cx)} {f1(y0 + sr * 1.15)}" fill="none"/>'))
    # tailpiece, f-holes, bridge, strings
    tp_t, tp_b = bt + bh * 0.80, bt + bh * 0.97
    out.append(P("tailpiece", f'<path d="M{f1(cx - bw * 0.12)} {f1(tp_t)} L{f1(cx + bw * 0.12)} {f1(tp_t)} L{f1(cx + bw * 0.2)} {f1(tp_b - 6)} Q{f1(cx)} {f1(tp_b + 4)} {f1(cx - bw * 0.2)} {f1(tp_b - 6)} Z" fill="#fff"/>'))
    fh = []
    for s in (-1, 1):
        x = cx + s * bw * 0.40
        t, b = bt + bh * 0.46, bt + bh * 0.72
        fh.append(f'<path d="M{f1(x + s * 5)} {f1(t)} Q{f1(x - s * 5)} {f1(t + (b - t) * 0.3)} {f1(x)} {f1((t + b) / 2)} Q{f1(x + s * 5)} {f1(t + (b - t) * 0.75)} {f1(x - s * 4)} {f1(b)}" fill="none"/>'
                  f'<circle cx="{f1(x + s * 5)}" cy="{f1(t)}" r="2.6" fill="#000"/><circle cx="{f1(x - s * 4)}" cy="{f1(b)}" r="2.6" fill="#000"/>')
    out.append(P("f-holes", "".join(fh)))
    by = bt + bh * 0.60
    out.append(P("bridge", f'<path d="M{f1(cx - bw * 0.30)} {f1(by + 9)} L{f1(cx - bw * 0.26)} {f1(by + 3)} Q{f1(cx)} {f1(by - 7)} {f1(cx + bw * 0.26)} {f1(by + 3)} L{f1(cx + bw * 0.30)} {f1(by + 9)} Z" fill="#fff"/>'))
    strs = []
    for k in range(4):
        xt = cx + (k - 1.5) * bw * 0.055
        xb = cx + (k - 1.5) * bw * 0.115
        strs.append(f'<path data-part="string" d="M{f1(xt)} {f1(ntop - 2)} L{f1(xb)} {f1(tp_t + 2)}" fill="none" stroke-width="{f1(max(sw * 0.55, 0.8))}"/>')
    out.append("".join(strs))
    xs_ = lambda k, y: cx + (k - 1.5) * (bw * 0.055 + (bw * 0.06) * (y - ntop) / (tp_t - ntop))
    anchors = {"scroll": (cx - sr * 0.8, y0 + sr), "scroll@R": (cx + sr * 0.8, y0 + sr),
               "strings": (xs_(0, bt + bh * 0.2), bt + bh * 0.2), "strings@R": (xs_(3, bt + bh * 0.2), bt + bh * 0.2),
               "bridge": (cx - bw * 0.22, by + 2), "bridge@R": (cx + bw * 0.22, by + 2), "bridge@E": (cx + bw * 0.25, by + 4),
               "f-holes": (cx - bw * 0.40 - 1, bt + bh * 0.70), "f-holes@R": (cx + bw * 0.40 + 1, bt + bh * 0.70),
               "tailpiece": (cx - bw * 0.1, tp_t + 20), "tailpiece@R": (cx + bw * 0.1, tp_t + 20)}
    if cello:
        ey = bt + bh
        out.insert(0, P("endpin", f'<path d="M{f1(cx)} {f1(ey - 4)} L{f1(cx)} {f1(ey + 66)}" fill="none" stroke-width="{f1(sw * 2)}"/>'
                        f'<path d="M{f1(cx - 3)} {f1(ey + 62)} L{f1(cx)} {f1(ey + 78)} L{f1(cx + 3)} {f1(ey + 62)} Z" fill="#000"/>'))
        anchors["endpin"] = (cx, ey + 50)
        anchors["endpin@R"] = (cx, ey + 50)
    # bow, to the right of the instrument
    bx = cx + bw * 1.0 + (50 if cello else 44)
    bl = L * (0.98 if cello else 0.92)
    bx0 = bx + 8
    top, bot = y0 + 8, y0 + 8 + bl
    stick = f'M{f1(bx0)} {f1(top)} Q{f1(bx0 + 16)} {f1((top + bot) / 2)} {f1(bx + 2)} {f1(bot)}'
    out.append(P("bow", f'<path d="{stick}" fill="none" stroke-width="{f1(sw * 1.7)}"/>'
                 f'<path d="M{f1(bx0 - 4)} {f1(top + 16)} L{f1(bx + 2)} {f1(bot - 6)}" fill="none" stroke-width="{f1(sw * 1.1)}"/>'
                 f'<path d="M{f1(bx0 - 4)} {f1(top + 16)} L{f1(bx0 + 1)} {f1(top + 2)}" fill="none"/>'
                 f'<rect x="{f1(bx - 8)}" y="{f1(bot - 22)}" width="18" height="24" rx="5" fill="{F}"/>'
                 f'<circle cx="{f1(bx + 1)}" cy="{f1(bot + 7)}" r="4.5" fill="{F}"/>'))
    anchors["bow"] = (bx0 + 8, top + bl * 0.45)
    anchors["bow@T"] = (bx0 + 1, top + 4)
    return Inst("".join(out), W, H, anchors, {"string": 4, "bow": 1})


def flute(F, sw):
    W, H, cy = 640, 90, 50
    out = []
    out.append(P("body", f'<rect x="38" y="{cy - 12}" width="570" height="24" rx="5" fill="{F}"/>'
                 f'<rect x="18" y="{cy - 9}" width="22" height="18" rx="7" fill="{F}"/>'))
    out.append(P("joints", "".join(f'<rect x="{x}" y="{cy - 16}" width="9" height="32" rx="3" fill="#fff"/>' for x in (186, 428))))
    out.append(P("lip plate", f'<ellipse cx="112" cy="{cy - 13}" rx="27" ry="8" fill="{F}"/>'))
    out.append(P("embouchure hole", f'<ellipse cx="112" cy="{cy - 13}" rx="10" ry="3.8" fill="#fff"/>'))
    keys = []
    for x in (226, 256, 286, 326, 356, 386):
        keys.append(f'<path d="M{x} {cy + 12} V{cy + 20}" fill="none"/><circle cx="{x}" cy="{cy}" r="8.6" fill="{F}"/>')
    for x in (462, 490, 520):
        keys.append(f'<circle cx="{x}" cy="{cy}" r="7" fill="{F}"/>')
    for x in (300, 342):
        keys.append(f'<path d="M{x} {cy - 11} V{cy - 18}" fill="none"/><circle cx="{x}" cy="{cy - 23}" r="5.5" fill="{F}"/>')
    out.append(f'<path d="M214 {cy + 20} H540" fill="none"/>')
    out.append(P("keys", "".join(keys)))
    anchors = {"keys": (326, cy + 8), "embouchure hole": (112, cy - 15), "body": (560, cy + 8), "foot joint": (470, cy - 10)}
    return Inst("".join(out), W, H, anchors, {"key": len(keys)})


def clarinet(F, sw):
    W, H, cy = 640, 120, 62
    out = []
    # bell, joints, barrel
    out.append(P("bell", f'<path d="M482 {cy - 14} C510 {cy - 14} 536 {cy - 22} 560 {cy - 36} C576 {cy - 44} 592 {cy - 50} 606 {cy - 53} L606 {cy + 53} '
                 f'C592 {cy + 50} 576 {cy + 44} 560 {cy + 36} C536 {cy + 22} 510 {cy + 14} 482 {cy + 14} Z" fill="{F}"/>'
                 f'<ellipse cx="606" cy="{cy}" rx="6" ry="53" fill="{F}"/>'))
    out.append(P("body", f'<rect x="150" y="{cy - 14}" width="340" height="28" rx="3" fill="{F}"/>'
                 f'<rect x="326" y="{cy - 17}" width="10" height="34" rx="3" fill="#fff"/>'
                 f'<rect x="102" y="{cy - 19}" width="52" height="38" rx="6" fill="{F}"/>'
                 f'<path d="M120 {cy - 19} V{cy + 19} M136 {cy - 19} V{cy + 19}" fill="none"/>'))
    # mouthpiece, reed, ligature
    out.append(P("mouthpiece", f'<path d="M14 {cy + 4} L40 {cy - 8} L104 {cy - 17} L104 {cy + 17} L46 {cy + 15} Z" fill="{F}"/>'))
    out.append(P("reed", f'<path d="M30 {cy + 12} L100 {cy + 21} L100 {cy + 27} L24 {cy + 17} Z" fill="#fff"/>'))
    out.append(P("ligature", f'<rect x="64" y="{cy - 17}" width="22" height="46" rx="4" fill="#fff"/><path d="M75 {cy - 12} V{cy + 22}" fill="none"/>'))
    keys = []
    for x in (178, 206, 234):
        keys.append(f'<circle cx="{x}" cy="{cy}" r="7" fill="#fff"/>')
    for x in (262, 284, 306):
        keys.append(f'<circle cx="{x}" cy="{cy - 4}" r="5.4" fill="{F}"/>')
    for x in (352, 380, 408, 436):
        keys.append(f'<circle cx="{x}" cy="{cy}" r="7" fill="#fff"/>')
    for x, y in ((250, cy - 24), (278, cy - 24), (300, cy + 24), (336, cy - 25), (394, cy - 25), (448, cy + 24), (464, cy + 24)):
        keys.append(f'<path d="M{x} {y + (10 if y < cy else -10)} L{x} {cy + (-12 if y < cy else 12)}" fill="none"/><ellipse cx="{x}" cy="{y}" rx="9" ry="5.2" fill="{F}"/>')
    out.append(P("keys", "".join(keys)))
    anchors = {"mouthpiece": (40, cy - 6), "reed": (60, cy + 20), "ligature": (75, cy - 18), "keys": (394, cy - 26), "barrel": (127, cy - 19), "bell": (580, cy - 40)}
    return Inst("".join(out), W, H, anchors, {"key": len(keys)})


def trumpet(F, sw):
    W, H = 670, 250
    tw = 11
    out = []
    out.append(tube("M190 160 H430 A24 24 0 0 1 430 208 H190 A24 24 0 0 1 190 160 Z", tw, F, sw, "tubing"))
    out.append(tube("M48 112 H520", tw, F, sw))
    out.append(tube("M382 112 V84 A21 21 0 0 1 424 84 V112", tw, F, sw, "tuning slide"))
    out.append(P("bell", f'<path d="M500 105 C556 104 600 82 636 30 A10 82 0 0 1 636 194 C600 142 556 119 500 119 Z" fill="{F}"/>'))
    vs = []
    for x in (222, 258, 294):
        vs.append(f'<path d="M{x} 96 V76" fill="none"/><ellipse cx="{x}" cy="64" rx="12" ry="6" fill="{F}"/>'
                  f'<rect x="{x - 11}" y="96" width="22" height="82" rx="5" fill="{F}"/><rect x="{x - 14}" y="90" width="28" height="9" rx="3" fill="#fff"/>')
    out.append(P("valves", "".join(vs)))
    out.append(P("mouthpiece", f'<rect x="10" y="94" width="11" height="36" rx="5" fill="{F}"/><path d="M21 100 L50 107 V117 L21 124 Z" fill="{F}"/>'))
    anchors = {"mouthpiece": (16, 96), "valves": (258, 62), "bell": (600, 60), "tubing": (320, 210), "tuning slide": (403, 63)}
    return Inst("".join(out), W, H, anchors, {"valve": 3})


def trombone(F, sw):
    W, H = 720, 240
    tw = 11
    out = []
    out.append(tube("M110 188 A38 38 0 0 1 110 112 H530", tw, F, sw, "bell tube"))
    out.append(P("bell", f'<path d="M520 105 C580 104 630 84 676 30 A12 76 0 0 1 676 182 C630 130 580 119 520 119 Z" fill="{F}"/>'))
    out.append(tube("M40 150 H590 A19 19 0 0 1 590 188 H110", tw, F, sw, "slide"))
    out.append(P("slide brace", f'<rect x="522" y="140" width="14" height="56" rx="4" fill="{F}"/><rect x="180" y="140" width="12" height="56" rx="4" fill="{F}"/>'))
    out.append(P("mouthpiece", f'<rect x="8" y="132" width="11" height="36" rx="5" fill="{F}"/><path d="M19 138 L42 146 V154 L19 162 Z" fill="{F}"/>'))
    anchors = {"mouthpiece": (14, 130), "slide": (360, 189), "bell": (650, 50), "slide brace": (529, 138), "bell tube": (330, 104)}
    return Inst("".join(out), W, H, anchors, {})


def snare(F, sw):
    W, H = 390, 300
    cx, ty, rx, ry, dh = 150, 86, 112, 30, 96
    out = []
    # stand
    out.append(f'<path d="M{cx} {ty + dh + 34} L{cx - 78} 284 M{cx} {ty + dh + 34} L{cx + 78} 284 M{cx} {ty + dh + 34} L{cx} 288" fill="none"/>')
    out.append(f'<path d="M{cx - 18} {ty + dh + 30} L{cx - 18} {ty + dh + 44} L{cx + 18} {ty + dh + 44} L{cx + 18} {ty + dh + 30}" fill="#fff"/>')
    # shell
    out.append(P("shell", f'<path d="M{cx - rx} {ty} V{ty + dh} A{rx} {ry} 0 0 0 {cx + rx} {ty + dh} V{ty} Z" fill="{F}"/>'))
    # snares: wires along the bottom edge
    sn = "".join(f'<path d="M{cx - rx + 20 + k * (2 * rx - 40) / 8} {ty + dh + 20 + 0} v8" fill="none" stroke-width="{f1(max(sw * 0.9, 1.0))}"/>' for k in range(9))
    out.append(P("snares", f'<path d="M{cx - 90} {ty + dh + 12} Q{cx} {ty + dh + 40} {cx + 90} {ty + dh + 12}" fill="none" stroke-width="{f1(sw * 0.6)}"/>' + sn.replace("+ 0", "")))
    # lugs
    lugs = "".join(f'<rect x="{cx - rx + 22 + k * (2 * rx - 44) / 5 - 4}" y="{ty + 28}" width="8" height="{dh - 40}" rx="3" fill="#fff"/>' for k in range(6))
    out.append(P("lugs", lugs))
    out.append(P("hoop", f'<ellipse cx="{cx}" cy="{ty}" rx="{rx + 6}" ry="{ry + 4}" fill="{F}"/>'))
    out.append(P("drumhead", f'<ellipse cx="{cx}" cy="{ty}" rx="{rx - 6}" ry="{ry - 5}" fill="#fff"/>'))
    # sticks
    st = []
    for dx in (0, 34):
        x0, y0, x1, y1 = 300 + dx, 40, 342 + dx - 20, 250
        st.append(f'<path d="M{x0} {y0} L{x1 - 4} {y1}" fill="none" stroke-width="{f1(sw * 2.4)}"/><circle cx="{x0 - 1}" cy="{y0 + 4}" r="7" fill="{F}"/>')
    out.append(P("drumsticks", "".join(st)))
    anchors = {"drumhead": (cx - 30, ty - 4), "snares": (cx + 50, ty + dh + 24), "lugs": (cx - rx + 22 + 4, ty + 58), "drumsticks": (322, 150), "shell": (cx + rx - 10, ty + 40), "stand": (cx + 40, 258)}
    return Inst("".join(out), W, H, anchors, {"drumstick": 2})


def xylophone(F, sw):
    W, H = 660, 390
    n = 13
    bwid, gap, x0 = 38, 6, 52
    out = []
    # legs and frame
    xr = x0 + n * (bwid + gap)
    out.append(P("frame", f'<rect x="{x0 - 16}" y="96" width="{xr - x0 + 22}" height="14" rx="5" fill="{F}"/><rect x="{x0 - 16}" y="282" width="{xr - x0 + 22}" height="14" rx="5" fill="{F}"/>'
                 f'<path d="M{x0 + 10} 296 L{x0 - 10} 336 M{xr - 14} 296 L{xr + 6} 336" fill="none" stroke-width="{f1(sw * 2.2)}"/>'))
    bars = []
    for k in range(n):
        h = 176 - k * 8.4
        x = x0 + k * (bwid + gap)
        yt = 200 - h / 2 - 30 + 30
        yt = 195 - h / 2
        bars.append(f'<rect x="{x}" y="{f1(yt)}" width="{bwid}" height="{f1(h)}" rx="7" fill="{F}"/>'
                    f'<circle cx="{x + bwid / 2}" cy="{f1(yt + h * 0.16)}" r="2.6" fill="#000"/><circle cx="{x + bwid / 2}" cy="{f1(yt + h * 0.84)}" r="2.6" fill="#000"/>')
    out.append(P("bars", "".join(bars)))
    mal = [f'<path d="M{xa} 366 L{xa + 190} 344" fill="none" stroke-width="{f1(sw * 2.2)}"/><circle cx="{xa - 6}" cy="366.5" r="9" fill="{F}"/>' for xa in (130, 380)]
    out.append(P("mallets", "".join(mal)))
    anchors = {"bars": (x0 + 5 * (bwid + gap) + bwid / 2, 150), "mallets": (474, 355), "mallets@R": (500, 352), "bars@L": (x0 + bwid / 2, 195), "frame": (x0 + 200, 103), "long bars": (x0 + 20, 120), "short bars": (x0 + 12.5 * (bwid + gap) + 20, 150)}
    return Inst("".join(out), W, H, anchors, {"bar": n, "mallet": 2})


BUILDERS = {"violin": bowed, "cello": bowed, "flute": flute, "clarinet": clarinet, "trumpet": trumpet, "trombone": trombone,
            "snare drum": snare, "xylophone": xylophone}


def build_inst(kind, F, sw):
    return BUILDERS[kind](F if kind not in ("violin", "cello") else F, sw) if kind not in ("violin", "cello") else bowed(kind, F, sw)


def inst_svg(kind, width_px, F="#fff", rot=0, px=2.4, extra="", cls="inst"):
    """Self-contained <svg> of an instrument at width_px, rotated rot degrees; the line is px css pixels wide and the padding is 2 lines."""
    ins0 = build_inst(kind, F, 1)
    a = math.radians(rot)
    W = abs(ins0.w * math.cos(a)) + abs(ins0.h * math.sin(a))
    Hh = abs(ins0.w * math.sin(a)) + abs(ins0.h * math.cos(a))
    pad = 2.0 * px * W / (width_px - 4.0 * px)
    vw, vh = W + 2 * pad, Hh + 2 * pad
    s = width_px / vw
    sw = px / s
    ins = build_inst(kind, F, sw)
    tr = f'translate({f1(vw / 2)} {f1(vh / 2)}) rotate({rot}) translate({f1(-ins.w / 2)} {f1(-ins.h / 2)})'
    body = (f'<g class="art" transform="{tr}" fill="{F}" stroke="#000" stroke-width="{f1(sw)}" stroke-linecap="round" stroke-linejoin="round">{ins.svg}</g>')
    rotp = lambda x, y: ((x - ins.w / 2) * math.cos(a) - (y - ins.h / 2) * math.sin(a) + vw / 2, (x - ins.w / 2) * math.sin(a) + (y - ins.h / 2) * math.cos(a) + vh / 2)
    anchors = {k: tuple(c * s for c in rotp(*v)) for k, v in ins.anchors.items()}
    svg = (f'<svg class="{cls}" data-inst="{kind}" data-sw="{f1(sw)}" viewBox="0 0 {f1(vw)} {f1(vh)}" width="{f1(width_px)}" height="{f1(width_px * vh / vw)}" '
           f'xmlns="http://www.w3.org/2000/svg">{body}{extra}</svg>')
    return svg, vw, vh, anchors, ins.parts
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
.tag { text-align: right; flex: 0 0 auto; margin-left: 12pt; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag.key .lv { background: ACCENT; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.name { display: flex; gap: 14pt; font-size: 12pt; margin: 9pt 0 7pt; align-items: flex-end; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.s { flex: 0 0 1.3in; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.fill { flex: 1; }
.how { font-size: 11.5pt; margin: 2pt 0 6pt; line-height: 1.3; text-wrap: pretty; }
.row2 { display: flex; gap: 12pt; margin-top: 8pt; }
.box { border: 1.3pt solid #000; border-radius: 7pt; padding: 6pt 10pt 8pt; flex: 1; }
.box .bt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11.5pt; letter-spacing: .02em; margin-bottom: 2pt; }
.rl { border-bottom: 1pt solid #000; height: 21pt; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13.5pt; margin: 11pt 0 4pt; letter-spacing: .02em; }
.doc p, .doc li { font-size: 11pt; line-height: 1.36; margin: 0 0 5pt; text-wrap: pretty; }
.doc ul, .doc ol { margin: 0 0 4pt; padding-left: 16pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 8pt; padding-bottom: 6pt; }
.doc table.dt { border-collapse: collapse; width: 100%; table-layout: fixed; font-size: 10pt; margin: 2pt 0 4pt; }
.doc table.dt td, .doc table.dt th { border: 1pt solid #000; padding: 3pt 6pt; text-align: left; vertical-align: top; }
.doc table.dt th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; }
.cols { display: flex; gap: 20pt; }
.cols > div { flex: 1; min-width: 0; }
.small { font-size: 9.5pt !important; color: #333; }
/* lesson script */
.sh { display: flex; align-items: center; gap: 9pt; margin: 9pt 0 4pt; }
.sh .n { flex: 0 0 24pt; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 14pt; border-radius: 50%; width: 24pt; height: 24pt; line-height: 24pt; text-align: center; }
.sh .st { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14.5pt; letter-spacing: .02em; flex: 1; }
.sh .mn { font-family: 'Oswald'; font-weight: 500; font-size: 11pt; border: 1.2pt solid #000; border-radius: 10pt; padding: 1pt 8pt 2pt; }
.say { border-left: 3pt solid ACCENT; background: #F4F8FC; padding: 4pt 10pt 4pt 10pt; margin: 0 0 5pt; font-size: 11pt; line-height: 1.36; font-style: italic; }
.do { font-size: 11pt; line-height: 1.36; margin: 0 0 5pt; }
.do b, .say b { font-style: normal; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 9.5pt; letter-spacing: .06em; color: ACCENT; margin-right: 4pt; }
ol.dq { margin: 2pt 0 5pt; padding-left: 20pt; }
ol.dq li { font-size: 11pt; line-height: 1.34; margin: 0 0 3pt; }
.rolegrid { display: grid; grid-template-columns: 1fr 1fr; gap: 8pt; margin: 4pt 0 4pt; }
.rc { border: 1.3pt solid #000; border-radius: 7pt; padding: 5pt 9pt 6pt; display: flex; gap: 8pt; }
.rc .lt { flex: 0 0 22pt; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 13pt; width: 22pt; height: 22pt; line-height: 22pt; text-align: center; border-radius: 4pt; }
.rc p { margin: 0; font-size: 10.5pt; line-height: 1.3; }
.rc p b { font-weight: 700; }
.tps { display: flex; gap: 10pt; margin: 8pt 0 6pt; }
.tps .c { flex: 1; border: 1.3pt solid #000; border-radius: 7pt; padding: 6pt 10pt 8pt; }
.tps .c .bt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13pt; letter-spacing: .03em; }
.tps .c .bt small { font-weight: 300; text-transform: none; font-size: 11pt; margin-left: 4pt; }
.tps .c p { margin: 2pt 0 0; font-size: 10pt; line-height: 1.25; }
/* posters */
.poster { align-items: center; justify-content: space-between; text-align: center; padding: 0.42in 0.6in 0.38in; }
.poster .pk { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; letter-spacing: .26em; font-size: 12pt; }
.poster > * { flex-shrink: 0; }
.poster .pt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 72pt; line-height: 1.02; padding: .1em 0 .3em; letter-spacing: .005em; width: 100%; margin-top: 6pt; }
.poster .pt.long { font-size: 62pt; }
.poster .pico { width: 3.5in; height: 3.5in; display: flex; align-items: center; justify-content: center; }
.poster .pico svg { width: 3.5in; height: 3.5in; display: block; }
.poster .psub { font-size: 22pt; line-height: 1.28; width: 100%; font-weight: 600; text-wrap: balance; }
.poster .prem { width: 100%; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 500; font-size: 16pt; letter-spacing: .04em;
                text-transform: uppercase; padding: 9pt 14pt 10pt; border-radius: 5pt; line-height: 1.2; }
.poster .foot { width: 100%; margin-top: 10pt; }
/* checklists */
.ck { display: flex; align-items: center; gap: 12pt; border: 1.3pt solid #000; border-radius: 7pt; padding: 9pt 12pt; margin-bottom: 9pt; }
.ck .bx { flex: 0 0 22pt; width: 22pt; height: 22pt; border: 2pt solid #000; border-radius: 4pt; }
.ck .tx { flex: 1; font-size: 13pt; line-height: 1.25; font-weight: 600; }
.ck .rf { flex: 0 0 auto; font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9pt; letter-spacing: .05em; text-align: right; color: #222; line-height: 1.25; }
.ck .gp { flex: 0 0 auto; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 9.5pt; letter-spacing: .08em; border-radius: 10pt; padding: 1pt 8pt 2pt; min-width: 58pt; text-align: center; }
.ckh { display: flex; align-items: center; gap: 12pt; margin: 4pt 0 8pt; font-size: 12pt; line-height: 1.3; }
.ckh .sp { flex: 0 0 0.85in; height: 0.85in; display: flex; align-items: center; justify-content: center; padding: 0.06in; }
.ckh .sp img { max-width: 100%; max-height: 100%; display: block; }
/* exit ticket */
.tk { border: 1.6pt dashed #000; border-radius: 8pt; padding: 8pt 14pt 8pt; margin-bottom: 9pt; }
.tk .th { display: flex; justify-content: space-between; align-items: baseline; border-bottom: 1.6pt solid #000; padding-bottom: 3pt; }
.tk .th .h { font-size: 17pt; }
.tk .th .l { font-size: 10.5pt; }
.tk .q { font-size: 11.5pt; line-height: 1.3; margin: 6pt 0 2pt; font-weight: 600; }
.tk .q i { font-style: normal; font-family: 'Oswald'; font-weight: 700; color: ACCENT; margin-right: 3pt; }
.tk .op { font-size: 11pt; line-height: 1.25; margin: 1pt 0 1pt 14pt; display: flex; gap: 6pt; }
.tk .op b { flex: 0 0 14pt; font-family: 'Oswald'; font-weight: 700; }
.tk .nm { display: flex; gap: 14pt; font-size: 11pt; margin: 6pt 0 0; align-items: flex-end; }
.tk .nm span { flex: 1; border-bottom: 1pt solid #000; height: 13pt; }
.tk .nm span.s { flex: 0 0 1.1in; }
.tk .rl { height: 21pt; }
.kq { border: 1.3pt solid #000; border-radius: 7pt; padding: 7pt 12pt 8pt; margin-bottom: 9pt; }
.kq .kh { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13pt; letter-spacing: .02em; margin-bottom: 3pt; }
.kq .kh i { font-style: normal; color: ACCENT; }
.kq p { margin: 0 0 4pt; font-size: 10.8pt; line-height: 1.34; }
.kq .ko { display: flex; gap: 6pt; font-size: 10.8pt; line-height: 1.3; margin: 1pt 0 1pt 10pt; }
.kq .ko b { flex: 0 0 14pt; font-family: 'Oswald'; font-weight: 700; }
.kq .ko.ok { background: TINT; border-radius: 4pt; padding: 1pt 4pt; margin-left: 6pt; }
.doc.big .say, .doc.big .do, .doc.big ol.dq li, .doc.big li { font-size: 12.5pt; line-height: 1.4; }
.doc.big .say, .doc.big .do { margin-bottom: 8pt; }
.doc.big .sh { margin: 14pt 0 6pt; }
.doc.big .rc p { font-size: 11.5pt; }
.cover { align-items: center; justify-content: space-between; padding: 0.55in 0.6in 0.5in; }
.store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.ctitle { text-align: center; }
.ctitle .a { font-family: 'Oswald'; font-weight: 700; font-size: 50pt; line-height: 1; letter-spacing: .02em; }
.ctitle .b { font-family: 'Oswald'; font-weight: 700; white-space: nowrap; font-size: 76pt; line-height: .95; letter-spacing: .01em; }
.ctitle .c { font-family: 'Oswald'; font-weight: 300; font-size: 17pt; margin-top: 8pt; }
.cband { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 14pt;
         letter-spacing: .08em; text-transform: uppercase; padding: 8pt 0 9pt; border-radius: 4pt; }
.cband em { font-style: normal; color: #8FC3EC; }
""".replace("ACCENT", ACCENT).replace("TINT", TINT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}</style></head><body>{"".join(pages)}</body></html>')


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"


def foot(right):
    return f'<div class="foot"><span>{COPY}</span><span>{right}</span></div>'


def page(kind, inner, wm=False, cls="", right=None):
    n = PAGEOF[kind]
    w = '<div class="wm">PREVIEW</div>' if wm else ""
    return (f'<section class="page {cls}" data-page="{n}" data-kind="{kind}" data-name="{escape(PAGE_NAMES[kind])}">{w}{inner}'
            f'{foot(right or f"Page {n}")}</section>')


def top(title, sub, tag, tagline, cls=""):
    return (f'<div class="top"><div class="h t">{title}<small>{sub}</small></div>'
            f'<div class="tag {cls}"><div class="lv">{tag}</div><div class="ln">{tagline}</div></div></div>')


CSS2 = """
.page .foot { margin-top: auto; }
.poster { align-items: center; justify-content: space-between; text-align: center; padding: 0.42in 0.6in 0.38in; }
.poster > * { flex-shrink: 0; }
.poster .pk { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; letter-spacing: .26em; font-size: 12pt; }
.poster .pt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 86pt; line-height: 1; letter-spacing: .01em; width: 100%; padding: 0; margin: 0; }
.poster .pln { font-family: 'Oswald'; font-weight: 500; font-size: 21pt; line-height: 1.3; width: 100%; color: ACCENT; }
.pscene { display: flex; justify-content: center; align-items: flex-end; gap: 22pt; width: 100%; }
.pscene.col { flex-direction: column; align-items: center; gap: 8pt; }
figure.fg { margin: 0; text-align: center; }
figure.fg svg { display: block; margin: 0 auto; }
figure.fg figcaption { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 15pt; letter-spacing: .04em; margin-top: 4pt; line-height: 1.1; }
figure.fg figcaption small { display: block; font-family: 'Source Sans 3'; font-weight: 600; text-transform: none; font-size: 10.5pt; letter-spacing: 0; margin-top: 1pt; color: #222; }
.poster .psub { font-size: 20pt; line-height: 1.26; width: 100%; font-weight: 600; text-wrap: balance; }
.poster .plist { font-size: 15pt; line-height: 1.3; width: 100%; }
.poster .plist b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .05em; font-size: 12.5pt; color: ACCENT; }
.poster .prem { width: 100%; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 500; font-size: 15.5pt; letter-spacing: .03em; padding: 9pt 16pt 10pt; border-radius: 5pt; line-height: 1.25; }
.poster .prem b { color: #fff; font-weight: 700; text-transform: uppercase; letter-spacing: .08em; margin-right: 4pt; }
.poster .foot { width: 100%; margin-top: 8pt; }
.inst { overflow: visible; }
.sc { flex: 1; display: flex; align-items: flex-start; justify-content: center; min-height: 0; }
.sc svg { display: block; }
.ins { font-size: 11.5pt; line-height: 1.3; margin: 2pt 0 4pt; }
.leg { display: flex; gap: 8pt; margin: 4pt 0 6pt; }
.leg .lc { flex: 1; border: 1.3pt solid #000; border-radius: 7pt; padding: 6pt 9pt 7pt; display: flex; gap: 7pt; align-items: center; }
.leg .lt { flex: 0 0 24pt; width: 24pt; height: 24pt; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; line-height: 24pt; text-align: center; border-radius: 5pt; }
.leg .ln2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 10.5pt; line-height: 1.05; }
.leg .ln2 small { display: block; font-family: 'Source Sans 3'; font-weight: 600; text-transform: none; font-size: 9pt; color: #222; margin-top: 1pt; }
.mgrid { display: grid; grid-template-columns: 1fr 1fr; gap: 8pt 12pt; margin-top: 4pt; }
.mc { border: 1.3pt solid #000; border-radius: 8pt; padding: 5pt 10pt; display: flex; align-items: center; gap: 10pt; height: 1.8in; }
.mc .pic { flex: 0 0 2.0in; height: 1.5in; display: flex; align-items: center; justify-content: center; }
.mc .tx { flex: 1; }
.mc .nm2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 15pt; line-height: 1.05; }
.mc .num { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 11pt; width: 18pt; height: 18pt; line-height: 18pt; text-align: center; border-radius: 4pt; margin-right: 5pt; vertical-align: 2pt; }
.mc .ans { margin-top: 8pt; font-size: 11pt; font-weight: 600; display: flex; align-items: flex-end; gap: 5pt; }
.mc .ans i { display: inline-block; width: 34pt; height: 20pt; border: 1.6pt solid #000; border-radius: 4pt; }
.cgrid { display: grid; grid-template-columns: repeat(4, 1fr); grid-template-rows: repeat(3, 2.6in); margin-top: 4pt; }
.cd { border: 1.3pt dashed #000; padding: 6pt 6pt 6pt; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; gap: 6pt; margin: -.65pt; }
.cd .pic { width: 100%; height: 1.45in; display: flex; align-items: center; justify-content: center; }
.cd .cn { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 15pt; letter-spacing: .03em; line-height: 1; }
.cd .cw { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 24pt; line-height: 1; letter-spacing: .02em; }
.cd .cs { font-family: 'Oswald'; font-weight: 300; font-size: 10.5pt; }
.mats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 9pt; margin-top: 6pt; }
.mt { border: 1.6pt solid #000; border-radius: 9pt; overflow: hidden; display: flex; flex-direction: column; height: 7.85in; }
.mt .mh { background: #000; color: #fff; text-align: center; padding: 12pt 4pt 8pt; }
.mt .mh b { display: block; font-family: 'Oswald'; font-weight: 700; font-size: 26pt; line-height: 1; }
.mt .mh span { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; letter-spacing: .03em; margin-top: 3pt; }
.mt .mh small { display: block; font-family: 'Source Sans 3'; font-weight: 600; font-size: 9.5pt; margin-top: 3pt; line-height: 1.15; }
.mt .md { flex: 1; margin: 8pt; border: 1.6pt dashed #000; border-radius: 6pt; display: flex; align-items: center; justify-content: center; text-align: center; font-family: 'Oswald'; font-weight: 300; font-size: 13pt; padding: 8pt; }
.qgrid { display: grid; grid-template-columns: 1fr 1fr; gap: 8pt 12pt; margin-top: 4pt; }
.qq { border: 1.3pt solid #000; border-radius: 8pt; padding: 6pt 10pt 8pt; height: 1.43in; }
.qq .qt { text-wrap: balance; font-size: 11.5pt; line-height: 1.28; font-weight: 600; min-height: 3.2em; }
.qq .qt i { font-style: normal; font-family: 'Oswald'; font-weight: 700; color: ACCENT; margin-right: 4pt; font-size: 14pt; }
.qq .ch { display: flex; gap: 8pt; margin-top: 6pt; }
.qq .ch span { flex: 1; border: 1.6pt solid #000; border-radius: 15pt; text-align: center; font-family: 'Oswald'; font-weight: 700; font-size: 14pt; line-height: 24pt; height: 26pt; }
.cols3 { display: flex; gap: 14pt; }
.cols3 > div { flex: 1; min-width: 0; }
.kt { border-collapse: collapse; width: 100%; font-size: 10.5pt; margin: 2pt 0 4pt; }
.kt td, .kt th { border: 1pt solid #000; padding: 2.5pt 6pt; text-align: left; vertical-align: top; }
.kt th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; }
.kt td.l { font-family: 'Oswald'; font-weight: 700; text-align: center; color: ACCENT; font-size: 13pt; width: 22pt; }
.fr { min-height: 1.95in; display: flex; gap: 12pt; border: 1.3pt solid #000; border-radius: 9pt; padding: 8pt 12pt; margin-bottom: 8pt; align-items: center; }
.fr .fl { flex: 0 0 1.5in; text-align: center; }
.fr .fl b { display: block; font-family: 'Oswald'; font-weight: 700; font-size: 34pt; line-height: 1; color: ACCENT; }
.fr .fl span { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 17pt; line-height: 1.1; display: block; }
.fr .ft { flex: 1; font-size: 11pt; line-height: 1.3; }
.fr .ft p { margin: 0 0 4pt; }
.fr .fs { flex: 0 0 2.2in; display: flex; flex-direction: column; align-items: center; gap: 4pt; }
.fr .fs svg { display: block; }
.fr .fs div { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; letter-spacing: .05em; }
.lk { text-align: center; margin-top: 4pt; }
.ckey { display: flex; gap: 8pt; margin: 6pt 0 2pt; }
.ckey .ck2 { flex: 1; border: 1.3pt solid #000; border-radius: 7pt; padding: 4pt 8pt; display: flex; align-items: center; gap: 8pt; font-size: 11pt; font-weight: 600; }
.ckey .sw { flex: 0 0 22pt; width: 22pt; height: 22pt; border: 1.6pt solid #000; border-radius: 4pt; }
.wbank { display: flex; flex-wrap: wrap; gap: 5pt 8pt; margin: 3pt 0 3pt; }
.wbank span { border: 1.3pt solid #000; border-radius: 12pt; padding: 1pt 10pt 2pt; font-family: 'Oswald'; font-weight: 500; font-size: 11.5pt; text-transform: uppercase; letter-spacing: .03em; }
.ctitle .c { font-size: 16pt; }
""".replace("ACCENT", ACCENT).replace("TINT", TINT)


def html_doc2(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}{CSS2}</style></head><body>{"".join(pages)}</body></html>')


# ------------------------------------------------------------------ figures and scenes
def fit_svg(kind, maxw, maxh, F=TINT, rot=0, px=2.2):
    _, vw, vh, _, _ = inst_svg(kind, 100, F, rot, px)
    w = min(maxw, maxh * vw / vh)
    return inst_svg(kind, w, F, rot, px)


def fig(kind, maxw, maxh, F=TINT, rot=0, cap=True, px=2.4):
    svg = fit_svg(kind, maxw, maxh, F, rot, px)[0]
    c = f'<figcaption>{INST[kind]["name"]}<small>{caption(kind)}</small></figcaption>' if cap else ""
    return f'<figure class="fg blk" data-fig="{kind}" data-claims="{escape(json.dumps(INST[kind]["claims"]))}">{svg}{c}</figure>'


def top(title, sub, tag, tagline, cls=""):
    return (f'<div class="top"><div class="h t">{title}<small>{sub}</small></div>'
            f'<div class="tag {cls}"><div class="lv">{tag}</div><div class="ln">{tagline}</div></div></div>')


NAMELINE = '<div class="name"><b>Name</b><span></span><b>Date</b><span class="s"></span></div>'
# ------------------------------------------------------------------ orchestra lineup (audience view)
LCX, LCY, LKY = 360, 648, 1.8
RINGS = [(66, 210), (210, 270), (270, 310), (310, 348)]
BLANK_L, BLANK_H, BLANK_PAD = 116, 28, 7  # write-in line length (about 1.2 in), handwriting height above it, padding to the arcs


def lpt(r, deg):
    a = math.radians(deg)
    return LCX + r * math.cos(a), LCY - r * LKY * math.sin(a)


def wedge(r1, r2, a0, a1):
    x1, y1 = lpt(r1, a0)
    x2, y2 = lpt(r2, a0)
    x3, y3 = lpt(r2, a1)
    x4, y4 = lpt(r1, a1)
    return (f"M{f1(x1)} {f1(y1)} L{f1(x2)} {f1(y2)} A{r2} {f1(r2 * LKY)} 0 0 1 {f1(x3)} {f1(y3)} "
            f"L{f1(x4)} {f1(y4)} A{r1} {f1(r1 * LKY)} 0 0 0 {f1(x1)} {f1(y1)} Z")


def lineup_svg(mode):
    k = 0.94 if mode == "colour" else 1  # the colour page carries a longer instruction, so its drawing is a little smaller
    out = [f'<svg class="lineup" data-mode="{mode}" viewBox="0 0 720 686" width="{720 * k:.0f}" height="{686 * k:.0f}" xmlns="http://www.w3.org/2000/svg">'
           f'<g fill="none" stroke="#000" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round">']
    for s in SECTIONS:
        r1, r2 = RINGS[s["ring"]]
        out.append(f'<path class="sec" data-section="{s["key"]}" data-family="{s["family"]}" d="{wedge(r1, r2, s["a0"], s["a1"])}" fill="#fff"/>')
    # stage frame and the conductor's podium
    x1, y1 = lpt(RINGS[3][1] + 8, 180)
    x2, _ = lpt(RINGS[3][1] + 8, 0)
    out.append(f'<path d="M{f1(x1)} {f1(y1)} A{RINGS[3][1] + 8} {f1((RINGS[3][1] + 8) * LKY)} 0 0 1 {f1(x2)} {f1(y1)} Z" stroke-width="3.6" fill="none"/>')
    out.append(f'<path data-part="podium" d="M{LCX - 34} {LCY - 24} h68 v24 h-68 z" fill="#fff"/><path d="M{LCX - 24} {LCY - 24} v-8 h48 v8" fill="none"/>')
    out.append(f'<path d="M{f1(lpt(64, 180)[0])} {LCY} A64 {f1(64 * LKY)} 0 0 1 {f1(lpt(64, 0)[0])} {LCY}" fill="none" stroke-dasharray="6 6"/>')
    out.append('</g>')
    tx = 'font-family="Oswald" font-weight="700" fill="#000" text-anchor="middle"'
    out.append(f'<text data-lbl="conductor" x="{LCX}" y="{LCY - 46}" {tx} font-size="14.5" letter-spacing=".4">CONDUCTOR</text>')
    out.append(f'<text data-lbl="audience" x="{LCX}" y="{LCY + 30}" {tx} font-size="20" letter-spacing="5" fill="{ACCENT}">AUDIENCE</text>')
    for s in SECTIONS:
        r1, r2 = RINGS[s["ring"]]
        cx, cy = s["tc"]
        if mode == "colour":
            big = "sub" in s
            fs = 16.5 if big else 15.5
            n = len(s["lines"])
            y0 = (cy - 5.7) if big else cy - (n - 1) * fs * 0.55 + fs * 0.3
            t = "".join(f'<tspan x="{f1(cx)}" y="{f1(y0 + k * fs * 1.1)}">{escape(l)}</tspan>' for k, l in enumerate(s["lines"]))
            out.append(f'<text data-lbl="{s["key"]}" {tx} font-size="{fs}" letter-spacing="{".6" if big else ".2"}">{t}</text>')
            if big:
                for k, sl in enumerate(s["sub"]):
                    out.append(f'<text data-lbl="{s["key"]}-sub{k}" x="{f1(cx)}" y="{f1(y0 + 14 + k * 12.5)}" font-family="Source Sans 3" font-weight="600" font-size="11.5" text-anchor="middle" fill="#000">{escape(sl)}</text>')
        else:
            bx, by = s["ln"]
            out.append(f'<path data-blank="{s["key"]}" d="M{f1(bx)} {f1(by)} h{BLANK_L}" stroke="#000" stroke-width="1.6" fill="none"/>')
    out.append('</svg>')
    return "".join(out)


# ------------------------------------------------------------------ coloring scenes (instruments with leader-line labels)
def est_w(t, fs):
    return len(t) * fs * 0.54 + 6


def scene(W, H, items, labels, fs=17):
    parts, anc = [], []
    for kind, x, y, w, rot in items:
        svg, vw, vh, a, _ = inst_svg(kind, w, "#fff", rot, 2.4)
        svg = svg.replace('<svg class="inst"', f'<svg x="{x}" y="{y}" class="inst"', 1)
        parts.append(svg)
        anc.append({k: (x + v[0], y + v[1]) for k, v in a.items()})
    lab = []
    tgt = {}
    # place: left/right labels keep their anchor height but are spread to 30px apart
    for side in ("L", "R"):
        group = sorted([l for l in labels if l[3] == side], key=lambda l: anc[l[1]][l[2]][1])
        last = -99
        for l in group:
            text, idx, key, sd = l[:4]
            ax, ay = anc[idx][key]
            ty = max(ay, last + 34)
            last = ty
            w = est_w(text, fs)
            tx = 10 + w / 2 if side == "L" else W - 10 - w / 2
            lab.append((text, tx, ty, ax, ay, w, f"{items[idx][0]}:{key}"))
    # "M": labels in the gap to the left of one instrument (x centre given), so no leader has to cross a bow
    group = sorted([l for l in labels if l[3] == "M"], key=lambda l: anc[l[1]][l[2]][1])
    last = -99
    for l in group:
        text, idx, key, sd, mx = l[:5]
        ax, ay = anc[idx][key]
        ty = max(ay, last + 34)
        last = ty
        lab.append((text, mx, ty, ax, ay, est_w(text, fs), f"{items[idx][0]}:{key}"))
    for l in labels:
        if l[3] == "X":  # label above and beside the instrument, in a clear gap; the leader runs down the lane between f-hole and neck to the bridge
            text, idx, key, sd, dx, dy = l[:6]
            ax, ay = anc[idx][key]
            lab.append((text, ax + dx, ay + dy + fs * 0.32, ax, ay, est_w(text, fs), f"{items[idx][0]}:{key}"))
    for l in labels:
        if l[3] in ("T", "B"):
            text, idx, key, sd = l[:4]
            dx = l[4] if len(l) > 4 else 0
            dy = l[5] if len(l) > 5 else 0
            ax, ay = anc[idx][key]
            tx = ax + dx
            ty = (ay - 46 if sd == "T" else ay + 56) + dy
            lab.append((text, tx, ty, ax, ay, est_w(text, fs), f"{items[idx][0]}:{key}"))
    g = []
    for text, tx, ty, ax, ay, w, tg in lab:
        tg = tg.split('@')[0].replace(':strings', ':string')
        h = fs * 1.05
        cx0, cy0 = tx, ty - fs * 0.32
        hw, hh = w / 2 + 7, h / 2 + 6
        dxv, dyv = ax - cx0, ay - cy0
        if dyv < 0:
            hh += 5  # Oswald's line box is taller above the caps: keep an upward leader off the text
        tt = min(hw / abs(dxv) if dxv else 1e9, hh / abs(dyv) if dyv else 1e9)
        sx, sy = cx0 + dxv * tt, cy0 + dyv * tt
        g.append(f'<path data-leader="{escape(text)}" d="M{f1(sx)} {f1(sy)} L{f1(ax)} {f1(ay)}" stroke="#000" stroke-width="1.3" fill="none"/>'
                 f'<circle data-dot="{escape(text)}" data-target="{escape(tg)}" cx="{f1(ax)}" cy="{f1(ay)}" r="3.2" fill="#000"/>'
                 f'<text data-lbl="{escape(text)}" x="{f1(tx)}" y="{f1(ty)}" font-family="Oswald" font-weight="700" font-size="{fs}" letter-spacing=".5" text-anchor="middle" fill="#000">{escape(text.upper())}</text>')
    return (f'<svg class="scene blk" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">'
            + "".join(parts) + "".join(g) + '</svg>')


SCENES = {  # family -> (H, items, labels); items: (kind, x, y, width px, rotation)
    "strings": (630, [("violin", 70, 222, 250, 0), ("cello", 385, 54, 290, 0)],
                [("scroll", 0, "scroll", "L"), ("strings", 0, "strings", "L"), ("f-holes", 0, "f-holes", "L"), ("bridge", 0, "bridge@E", "X", 36, -181),
                 ("bow", 0, "bow@T", "T"),
                 ("scroll", 1, "scroll", "M", 338), ("strings", 1, "strings", "M", 338), ("bridge", 1, "bridge@E", "X", 38, -192), ("endpin", 1, "endpin", "M", 338),
                 ("bow", 1, "bow@T", "T", 0, 10)]),
    "woodwinds": (630, [("flute", 30, 50, 660, -11), ("clarinet", 30, 330, 660, -11)],
                  [("embouchure hole", 0, "embouchure hole", "T"), ("keys", 0, "keys", "B"),
                   ("mouthpiece", 1, "mouthpiece", "T"), ("reed", 1, "reed", "B", -60), ("keys", 1, "keys", "T"), ("bell", 1, "bell", "T")]),
    "brass": (630, [("trumpet", 30, 50, 660, 0), ("trombone", 30, 350, 660, 0)],
              [("mouthpiece", 0, "mouthpiece", "T"), ("valves", 0, "valves", "T"), ("bell", 0, "bell", "T"),
               ("mouthpiece", 1, "mouthpiece", "T"), ("slide", 1, "slide", "B"), ("bell", 1, "bell", "T")]),
    "percussion": (630, [("xylophone", 110, 10, 500, 0), ("snare drum", 170, 320, 370, 0)],
                   [("bars", 0, "bars@L", "L"), ("mallets", 0, "mallets@R", "R"),
                    ("drumhead", 1, "drumhead", "L"), ("snares", 1, "snares", "L"), ("lugs", 1, "lugs", "L"), ("drumsticks", 1, "drumsticks", "R")]),
}


def colour_page(i, wm=False):
    f = FAMILIES[i - 1]
    H, items, labels = SCENES[f["key"]]
    a, b = PER_FAM[f["key"]]
    inner = (top(TITLE, f"Color the {f['name']}", f["name"].upper(), f"Family {f['letter']}") + NAMELINE +
             f'<div class="ins blk">Read the labels. Then color every part of the {escape(INST[a]["name"].lower())} and the {escape(INST[b]["name"].lower())}. '
             f'{escape(f["how"])}</div>'
             f'<div class="sc">{scene(720, H, items, labels)}</div>'
             f'<div class="box blk" style="flex:none;margin-top:6pt;margin-bottom:14pt"><div class="bt">Think and write</div><div class="small" style="margin:0">Write one thing you learned about the {f["name"].lower()} family.</div>'
             f'<div class="rl"></div><div class="rl"></div></div>')
    return page(f"colour{i}", inner, wm, "")
# ------------------------------------------------------------------ pages
COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"
KEYREF = lambda: f'Answer key on {R("key")}'
ROT = {"flute": -32, "clarinet": -30}
POSTER_FIG = {  # family -> (layout class, [(kind, maxw, maxh, rot)])
    "strings": ("", [("violin", 250, 370, 0), ("cello", 270, 480, 0)]),
    "woodwinds": ("col", [("flute", 660, 230, -9), ("clarinet", 660, 250, -9)]),
    "brass": ("col", [("trumpet", 640, 230, 0), ("trombone", 660, 215, 0)]),
    "percussion": ("", [("snare drum", 290, 320, 0), ("xylophone", 380, 300, 0)]),
}


def poster_page(i, wm=False):
    f = FAMILIES[i - 1]
    lay, figs = POSTER_FIG[f["key"]]
    a, b = PER_FAM[f["key"]]
    assert [x[0] for x in figs] == [a, b]
    figh = "".join(fig(k, w, h, TINT, r) for k, w, h, r in figs)
    others = ", ".join(f["others"])
    inner = (f'<div class="pk blk">{TITLE} · Poster {i} of {NFAM}</div>'
             f'<div class="pt blk" data-poster="{i}" data-family="{f["key"]}">{f["name"]}</div>'
             f'<div class="pln blk">{escape(f["head"])}</div>'
             f'<div class="pscene blk {lay}">{figh}</div>'
             f'<div class="psub blk">{escape(f["body"])}</div>'
             f'<div class="plist blk"><b>Pictured:</b> {INST[a]["name"].lower()}, {INST[b]["name"].lower()}. <b>Also in the family:</b> {escape(others)}.</div>'
             f'<div class="prem blk"><b>Did you know?</b> {escape(f["fact"])}</div>')
    return page(f"poster{i}", inner, wm, "poster")


def chart_page(wm=False):
    rows = []
    for f in FAMILIES:
        a, b = PER_FAM[f["key"]]
        figs = "".join(f'<div class="blk" style="text-align:center">{fit_svg(k, 100, 100, TINT, ROT.get(k, 0), 2.0)[0]}<div>{INST[k]["name"]}</div></div>' for k in (a, b))
        rows.append(f'<div class="fr blk" data-fam="{f["key"]}"><div class="fl"><b>{f["letter"]}</b><span>{f["name"]}</span></div>'
                    f'<div class="ft"><p><b>How it makes sound:</b> {escape(f["how"])} ({escape(f["short"].lower())})</p>'
                    f'<p><b>Pictured:</b> {INST[a]["name"].lower()} and {INST[b]["name"].lower()} ({R(POSTER_OF[f["key"]])} has the poster)</p>'
                    f'<p><b>Also in the family:</b> {escape(", ".join(f["others"]))}</p></div>'
                    f'<div class="fs" style="flex-direction:row;gap:10pt;flex:0 0 2.35in;align-items:flex-end;justify-content:center">{figs}</div></div>')
    inner = (top(TITLE, f"The {NFAM} families of the orchestra", "CHART", "Reference") +
             f'<div class="ins blk" style="margin-top:8pt">Instruments are sorted into families by <b>how they make sound</b>, not by what they are made of. '
             f'Use this chart when you color, match and sort.</div>' + "".join(rows) + '<div class="fill"></div>')
    return page("chart", inner, wm, "")


def lineup_page(wm=False):
    ck = "".join(f'<div class="ck2 blk" data-colkey="{f["key"]}"><i class="sw"></i><span><b>{f["letter"]}</b> {f["name"]}: {f["colour"]}</span></div>' for f in FAMILIES)
    inner = (top(TITLE, "Orchestra lineup", "COLOR", "Stage plan") + NAMELINE +
             f'<div class="ins blk">This is a view of the stage from the audience. The conductor stands at the front. '
             f'Color each family with its color. {LINEUP_ROWS}</div>'
             f'<div class="blk" style="text-align:center">{lineup_svg("colour")}</div>'
             f'<div class="ckey">{ck}</div>'
             f'<div class="small blk" style="margin-top:4pt">This is one common arrangement. Orchestras and conductors place their sections in different ways.</div>')
    return page("lineup", inner, wm, "")


def lineup2_page(wm=False):
    names = ["First violins", "Second violins", "Violas", "Cellos", "Double basses", "Woodwinds", "Brass", "Percussion"]
    assert len(names) == NSEC
    bank = "".join(f"<span>{n}</span>" for n in names)
    inner = (top(TITLE, "Label the orchestra lineup", "LABEL", KEYREF()) + NAMELINE +
             f'<div class="ins blk">Write the name of each section on its line. Use the word bank. Then color each family.</div>'
             f'<div class="wbank blk" data-bank="{NSEC}">{bank}</div>'
             f'<div class="blk" style="text-align:center">{lineup_svg("label")}</div>'
             f'<div class="small blk" style="margin-top:4pt">This is one common arrangement. Orchestras and conductors place their sections in different ways.</div>')
    return page("lineup2", inner, wm, "", right=f"Page {PAGEOF['lineup2']} · {KEYREF()}")


def match_page(wm=False):
    leg = "".join(f'<div class="lc blk"><div class="lt">{f["letter"]}</div><div class="ln2">{f["name"]}<small>{escape(f["short"])}</small></div></div>' for f in FAMILIES)
    cards = []
    for n, k in enumerate(MATCH_ORDER, 1):
        cards.append(f'<div class="mc blk" data-match="{k}" data-n="{n}"><div class="pic">{fit_svg(k, 185, 118, TINT, ROT.get(k, 0), 2.2)[0]}</div>'
                     f'<div class="tx"><div class="nm2"><span class="num">{n}</span>{INST[k]["name"]}</div><div class="ans">Family: <i></i></div></div></div>')
    inner = (top(TITLE, "Match the instrument to its family", "MATCH", KEYREF()) + NAMELINE +
             '<div class="ins blk">Look at each instrument. Write the letter of its family in the box.</div>'
             f'<div class="leg">{leg}</div><div class="mgrid">{"".join(cards)}</div><div class="fill"></div>')
    return page("match", inner, wm, "", right=f"Page {PAGEOF['match']} · {KEYREF()}")


def mat_page(wm=False):
    mats = "".join(f'<div class="mt blk" data-mat="{f["key"]}"><div class="mh"><b>{f["letter"]}</b><span>{f["name"]}</span><small>{escape(f["short"])}</small></div>'
                   f'<div class="md">Put the {f["name"].lower()} cards here</div></div>' for f in FAMILIES)
    inner = (top(TITLE, "Cut and sort: sorting mat", "SORT", f"Cards on {R('cards')}") + NAMELINE +
             f'<div class="ins blk">Cut out the {NCARDS} cards on {R("cards")}. Put each card on the family mat where it belongs.</div>'
             f'<div class="mats">{mats}</div>')
    return page("mat", inner, wm, "", right=f"Page {PAGEOF['mat']} · {KEYREF()}")


def cards_page(wm=False):
    cs = []
    for k, name, fam, pic in CARDS:
        if pic:
            body = f'<div class="pic">{fit_svg(k, 150, 138, TINT, ROT.get(k, 0), 2.0)[0]}</div><div class="cn">{escape(name)}</div>'
        else:
            body = f'<div class="cw">{escape(name)}</div><div class="cs">word card</div>'
        cs.append(f'<div class="cd" data-card="{k}" data-family="{fam}" data-pic="{1 if pic else 0}">{body}</div>')
    inner = (top(TITLE, "Cut and sort: instrument cards", "CARDS", f"Mat on {R('mat')}") + NAMELINE +
             f'<div class="ins blk">Cut along the dashed lines. There are {NCARDS} cards: {NPIC_CARDS} with pictures and {NWORD_CARDS} with words only.</div>'
             f'<div class="cgrid">{"".join(cs)}</div>')
    return page("cards", inner, wm, "", right=f"Page {PAGEOF['cards']} · {KEYREF()}")


def quiz_page(wm=False):
    qs = []
    for n, (q, fam, why) in enumerate(QUIZ, 1):
        ch = "".join(f"<span>{f['letter']}</span>" for f in FAMILIES)
        qs.append(f'<div class="qq blk" data-q="{n}"><div class="qt"><i>{n}</i>{escape(q)}</div><div class="ch">{ch}</div></div>')
    leg = " &nbsp; ".join(f"<b>{f['letter']}</b> {f['name']}" for f in FAMILIES)
    inner = (top(TITLE, "Which family? Mini-quiz", "QUIZ", KEYREF()) + NAMELINE +
             f'<div class="ins blk">Circle the letter of the right family. &nbsp; {leg}</div>'
             f'<div class="qgrid">{"".join(qs)}</div><div class="fill"></div>')
    return page("quiz", inner, wm, "", right=f"Page {PAGEOF['quiz']} · {KEYREF()}")


def key_page(wm=False):
    mrows = "".join(f'<tr data-keymatch="{k}" data-letter="{FAM[INST[k]["family"]]["letter"]}"><td>{n}</td><td>{INST[k]["name"]}</td>'
                    f'<td class="l">{FAM[INST[k]["family"]]["letter"]}</td><td>{FAM[INST[k]["family"]]["name"]}</td></tr>' for n, k in enumerate(MATCH_ORDER, 1))
    srows = ""
    for f in FAMILIES:
        names = [c[1] for c in CARDS if c[2] == f["key"]]
        srows += (f'<tr data-keysort="{f["key"]}" data-n="{len(names)}"><td class="l">{f["letter"]}</td><td>{f["name"]}</td>'
                  f'<td>{escape(", ".join(names))} ({len(names)} cards)</td></tr>')
    qrows = "".join(f'<tr data-keyq="{n}" data-letter="{FAM[fam]["letter"]}"><td>{n}</td><td class="l">{FAM[fam]["letter"]}</td><td><b>{FAM[fam]["name"]}.</b> {escape(why)}</td></tr>'
                    for n, (q, fam, why) in enumerate(QUIZ, 1))
    cnt = " · ".join(f'<span data-keycount="{f["letter"]}" data-n="{QCOUNT[f["key"]]}">{f["letter"]} {f["name"]} {QCOUNT[f["key"]]}</span>' for f in FAMILIES)
    lrows = ""
    for f in FAMILIES:
        secs = [", ".join(l).lower() if False else " ".join(l) for l in [s["lines"] for s in SECTIONS if s["family"] == f["key"]]]
        secs = [s.capitalize() if f["key"] == "strings" else s.capitalize() for s in secs]
        lrows += f'<tr data-keysec="{f["key"]}" data-n="{SEC_COUNT[f["key"]]}"><td class="l">{f["letter"]}</td><td>{f["name"]}</td><td>{escape(", ".join(secs))}</td></tr>'
    inner = (f'<div class="rule"><h1>Answer Key</h1><div class="l" style="font-size:13pt">Match, cut and sort, quiz and lineup</div></div>'
             f'<div class="doc"><div class="cols"><div>'
             f'<h2>Match the instrument ({R("match")})</h2><table class="kt blk"><tr><th>#</th><th>Instrument</th><th>Letter</th><th>Family</th></tr>{mrows}</table>'
             f'<h2>Cut and sort ({RR("mat", "cards")})</h2><table class="kt blk"><tr><th>Letter</th><th>Family</th><th>Cards</th></tr>{srows}</table>'
             f'</div><div>'
             f'<h2>Which family? ({R("quiz")})</h2><table class="kt blk"><tr><th>#</th><th>Letter</th><th>Answer and reason</th></tr>{qrows}</table>'
             f'<h2>Orchestra lineup ({R("lineup2")})</h2><table class="kt blk"><tr><th>Letter</th><th>Family</th><th>Sections: {NSEC} in all</th></tr>{lrows}</table>'
             f'<p class="small">The lineup shows one common arrangement, as the audience sees it: first violins at the left, cellos at the right, {KEY_ROWS}</p>'
             f'<p class="small blk">Number of answers: {cnt}. Total {NQUIZ}.</p>'
             f'</div></div></div><div class="fill"></div>')
    return page("key", inner, wm, "doc", right=f"Page {PAGEOF['key']}")
def teacher_page(wm=False):
    tl = [("Before class", f"Print and post the {NFAM} posters ({RR('poster1', f'poster{NFAM}')}). Use them as a classroom wall display or a bulletin board."),
          ("Introduce", f"Read a poster aloud and show the family chart ({R('chart')}). Ask: how does this family make sound?"),
          ("Color", f"Students color the orchestra lineup ({R('lineup')}) and the {NFAM} instrument pages ({RR('colour1', f'colour{NFAM}')})."),
          ("Practice", f"Match ({R('match')}), cut and sort ({RR('mat', 'cards')}), then label the lineup ({R('lineup2')})."),
          ("Check", f"The {NQUIZ}-question quiz ({R('quiz')}). All keys are on {R('key')}.")]
    trow = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td></tr>" for a, b in tl)
    inner = (f'<div class="rule"><h1>Teacher Notes</h1><div class="l" style="font-size:13pt">{NFAM} family posters, {NINST} instrument drawings, an orchestra lineup, sorting activities and a quiz · grades 2–6</div></div>'
             f'<div class="cols"><div>'
             f'<h2>What is inside ({TOTAL_PAGES} pages)</h2><ul>'
             f'<li>{R("chart", True)}: family chart ({NFAM} families)</li>'
             f'<li>{RR("poster1", f"poster{NFAM}", True)}: {NFAM} classroom posters, one per family, each with {2} pictured instruments ({NINST} instruments in all)</li>'
             f'<li>{R("lineup", True)}: orchestra lineup to color ({NSEC} sections)</li>'
             f'<li>{R("lineup2", True)}: the same lineup to label with a word bank</li>'
             f'<li>{RR("colour1", f"colour{NFAM}", True)}: {NFAM} coloring pages with labeled parts</li>'
             f'<li>{R("match", True)}: match {NMATCH} instruments to their families</li>'
             f'<li>{RR("mat", "cards", True)}: cut and sort, a sorting mat and {NCARDS} cards</li>'
             f'<li>{R("quiz", True)}: "Which family?" quiz, {NQUIZ} questions</li>'
             f'<li>{R("key", True)}: answer key</li>'
             f'<li>{R("terms", True)}: terms of use</li></ul>'
             f'<h2>A short lesson plan</h2><table class="dt"><colgroup><col style="width:22%"><col style="width:78%"></colgroup>{trow}</table>'
             f'<h2>Extension ideas</h2><ul>'
             f'<li>Students sort the instruments in your music room into the {NFAM} families.</li>'
             f'<li>Students draw and label a lineup for a smaller group, such as a school band.</li></ul>'
             f'</div><div>'
             f'<h2>How we sort the instruments</h2>'
             f'<p>The orchestra is grouped into {NFAM} families by <b>how an instrument makes its sound</b>. The material does not decide the family. '
             f'The <b>saxophone</b> is made of metal but is a <b>woodwind</b>, because a reed makes the sound. Many flutes are metal too, and a flute is also a woodwind.</p>'
             f'<p>Two instruments need a note. The <b>harp</b> is usually grouped with the strings. The <b>piano</b> is sometimes called a string instrument, '
             f'a percussion instrument or a keyboard instrument, so it is not used in the sorting activities.</p>'
             f'<h2>The lineup is a common arrangement</h2>'
             f'<p>The stage plan shows one common seating plan, from the audience\'s view. Real orchestras vary with the music, the hall and the conductor. '
             f'Some put the second violins on the right, and the number of players in each section changes.</p>'
             f'<h2>Differentiation</h2>'
             f'<p><b>Grades 2–3:</b> read the posters aloud, sort the picture cards first and use the quiz as a spoken game.</p>'
             f'<p><b>Grades 4–6:</b> students write a reason for each answer, label the lineup from memory and research one more instrument for each family.</p>'
             f'<h2>Words to know</h2><ul>'
             f'<li><b>conductor:</b> the person who leads the orchestra</li>'
             f'<li><b>reed:</b> a thin strip of cane or plastic that shakes when air moves across it</li>'
             f'<li><b>valve:</b> a button on some brass instruments that sends air through extra tubing</li>'
             f'<li><b>mallet:</b> a stick with a round head, used to hit bars or drums</li></ul>'
             f'<p class="small">Prints well in black and white. No songs, lyrics or copyrighted characters are used. Standards: none cited. Match the activities to your own curriculum.</p>'
             f'</div></div><div class="fill"></div>')
    return page("teacher", inner, wm, "doc")


def terms_page(wm=False):
    inner = (f'<div class="rule"><h1>Terms of Use</h1><div class="l" style="font-size:13pt">Thank you for your purchase!</div></div>'
             f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use this resource with their own students.</p>'
             f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
             f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
             f'<li>Use the pages with your own students when you have a substitute teacher.</li></ul>'
             f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. '
             f'Additional licenses are available on Teachers Pay Teachers.</li>'
             f'<li>Post any part of it on a public website, shared drive or social media.</li>'
             f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
             f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. If something looks wrong, let me know there and I will fix it.</p>'
             f'<h2>Credits</h2><ul>'
             f'<li>Posters, lineup, worksheets, answer key and all instrument line art: original work, {BRAND} by {STORE}.</li>'
             f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
             f'<h2>Thank you, and please rate this resource</h2>'
             f'<p>Please leave a rating on Teachers Pay Teachers: you earn TpT credits for feedback, and it helps other teachers find this resource. '
             f'Follow the {BRAND} store for new music resources every week.</p>'
             f'<h2>Printing tips</h2><ul><li>Print at 100% (actual size) on US Letter paper.</li>'
             f'<li>Print the posters on heavier paper or laminate them, and print the cards on card stock. Black and white printing works for every page.</li></ul>'
             f'<h2>What is in this file</h2><p>This file has {TOTAL_PAGES} pages. The full list, with page numbers, is in the teacher notes on {R("teacher")}.</p>'
             f'<p class="small">{DISCLOSURE}</p><div class="fill"></div>')
    return page("terms", inner, wm, "doc")


# ------------------------------------------------------------------ cover
chip = 'background:#000;color:#fff;font-family:Oswald;font-weight:700;text-transform:uppercase;letter-spacing:.06em;font-size:13pt;padding:3pt 12pt 4pt;border-radius:12pt'
HERO_ITEMS = [("cello", 30, 26, 205, 0), ("violin", 250, 196, 200, 0), ("flute", 452, 6, 470, -9), ("clarinet", 452, 96, 470, -9),
              ("trumpet", 456, 206, 250, 0), ("trombone", 700, 204, 250, 0), ("xylophone", 452, 312, 280, 0), ("snare drum", 740, 300, 205, 0)]


def hero_svg(scale=1.0, vbh=590):
    parts = []
    for kind, x, y, w, rot in HERO_ITEMS:
        svg = inst_svg(kind, w, TINT, rot, 2.6)[0].replace('<svg class="inst"', f'<svg x="{x}" y="{y}" class="inst"', 1)
        parts.append(svg)
    return (f'<svg class="hero" viewBox="0 0 960 {vbh}" width="{f1(960 * scale)}" height="{f1(vbh * scale)}" xmlns="http://www.w3.org/2000/svg">{"".join(parts)}</svg>')


def chips():
    return "".join(f'<span style="{chip}">{f["name"]}</span>' for f in FAMILIES)


def cover_page():
    return (f'<section class="page cover" data-page="1" data-kind="cover" data-name="Cover"><div class="store">{BRAND}</div>'
            f'<div class="blk" style="display:flex;align-items:center;justify-content:center">{hero_svg(0.73, 530)}</div>'
            f'<div class="blk" style="display:flex;gap:8pt;justify-content:center">{chips()}</div>'
            f'<div class="ctitle" style="background:{ACCENT};color:#fff;width:100%;padding:14pt 0 16pt;border-radius:6pt">'
            f'<div class="a">INSTRUMENT FAMILIES</div><div class="b" style="font-size:50pt">POSTERS &amp; COLORING</div>'
            f'<div class="c">Orchestra lineup · match · cut and sort · quiz · answer keys</div></div>'
            f'<div class="cband">Grades 2–6 <em>·</em> {NFAM} posters <em>·</em> {TOTAL_PAGES} pages</div></section>')


def all_pages(wm=False):
    p = [cover_page(), teacher_page(wm), chart_page(wm)]
    p += [poster_page(i, wm) for i in range(1, NFAM + 1)]
    p += [lineup_page(wm), lineup2_page(wm)]
    p += [colour_page(i, wm) for i in range(1, NFAM + 1)]
    p += [match_page(wm), mat_page(wm), cards_page(wm), quiz_page(wm), key_page(wm), terms_page(wm)]
    assert len(p) == TOTAL_PAGES
    return p


SHOT_PAGES = {k: PAGEOF[k] for k in PAGES if k != "cover"}
PREVIEW_ORDER = ["poster1", "lineup", "match", "key"]

SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 34px; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; }
.sq .band em { font-style: normal; color: #F0B79C; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; overflow: hidden; }
.shot img { display: block; width: 100%; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 18px; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 19px; margin-top: 2px; }
.rib { position: absolute; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .06em; font-size: 30px; padding: 8px 22px 10px; box-shadow: 4px 4px 0 rgba(0,0,0,.25); }
.rib.a { background: ACCENT2; }
""".replace("ACCENT2", ACCENT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{body}</body></html>')


def cover_square():
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="blk" style="margin-top:14px;position:relative;z-index:3;width:960px;height:590px">{hero_svg(1.0)}'
        f'<div class="shot" style="position:absolute;left:14px;top:392px;width:172px;transform:rotate(-5deg)"><img src="shot-poster1.png"></div></div>'
        f'<div style="position:absolute;left:44px;right:44px;top:652px;height:262px;border-radius:14px;background:{ACCENT}"></div>'
        f'<div style="position:absolute;left:44px;right:44px;top:690px;text-align:center;color:#fff;white-space:nowrap">'
        f'<div class="hd" style="font-size:62px">Instrument Families</div>'
        f'<div class="hd" style="font-size:90px;margin-top:2px">Posters &amp; Coloring</div>'
        f'<div class="sub" style="font-size:27px;margin-top:10px">Orchestra lineup · match · cut and sort · quiz</div></div>'
        f'<div class="rib a" style="left:270px;top:612px;transform:rotate(-2deg);background:#000">No prep</div>'
        f'<div class="rib" style="right:56px;top:612px;transform:rotate(2deg);background:#fff;color:#000;border:3px solid #000">Answer keys included</div>'
        f'<div class="band">Grades 2–6 <em>·</em> {NFAM} posters <em>·</em> {TOTAL_PAGES} pages</div></div>')


def shots_row(headline, sub, items, band, w, gap=30):
    shots = "".join(f'<div style="width:{w}px"><div class="shot"><img src="{src}"></div><div class="lbl">{lab}</div></div>' for src, lab in items)
    return sq_doc(f'<div class="sq"><div class="store">{BRAND}</div>'
                  f'<div class="hd" style="font-size:66px;margin-top:24px">{headline}</div>'
                  f'<div class="sub" style="font-size:27px;margin-top:8px">{sub}</div>'
                  f'<div style="flex:1;display:flex;align-items:center;padding-bottom:74px"><div style="display:flex;gap:{gap}px;align-items:flex-start">{shots}</div></div>'
                  f'<div class="band">{band}</div></div>')


def shots_grid(headline, sub, items, band, w):
    shots = "".join(f'<div style="width:{w}px"><div class="shot"><img src="{src}"></div><div class="lbl" style="font-size:20px;margin-top:12px">{lab}</div></div>' for src, lab in items)
    return sq_doc(f'<div class="sq"><div class="store">{BRAND}</div>'
                  f'<div class="hd" style="font-size:66px;margin-top:24px">{headline}</div>'
                  f'<div class="sub" style="font-size:27px;margin-top:8px">{sub}</div>'
                  f'<div style="flex:1;display:flex;align-items:center;padding-bottom:74px"><div style="display:flex;flex-wrap:wrap;justify-content:center;gap:10px 36px;width:520px">{shots}</div></div>'
                  f'<div class="band">{band}</div></div>')


def label(kind, extra):
    return f'{PAGE_NAMES[kind].split(":")[0] if kind.startswith("poster") else PAGE_NAMES[kind]}<span>{extra}</span>'


def square_pages():
    return [
        shots_grid(f"{NFAM} classroom posters", "One per family, with real facts and original line art",
                   [(f"shot-poster{i}.png", label(f"poster{i}", FAMILIES[i - 1]["name"])) for i in range(1, NFAM + 1)],
                   f"{NFAM} posters <em>·</em> {NINST} instruments <em>·</em> grades 2–6", 205),
        shots_row("Orchestra lineup to color", f"{NSEC} sections, plus a version to label",
                  [("shot-lineup.png", label("lineup", f"{NSEC} sections to color")), ("shot-colour2.png", label("colour2", "labeled parts to color"))],
                  "Lineup <em>·</em> color pages <em>·</em> word bank", 420, 40),
        shots_row("Match, sort and quiz", "Hands-on practice, with answer keys",
                  [("shot-match.png", label("match", f"{NMATCH} instruments")), ("shot-cards.png", label("cards", f"{NCARDS} cards to cut"))],
                  f"{NQUIZ}-question quiz <em>·</em> answer key <em>·</em> {TOTAL_PAGES} pages", 420, 40),
    ]
# ------------------------------------------------------------------ render / build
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


def upload_md():
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 100)

These fields follow the order of TpT's "Add a resource" form. Evergreen: no season, sell all year (strongest at the start of a unit on the orchestra, and for substitute plans and music-room walls).

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL_PAGES} pages, US Letter.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages.

## 1. Title

```
{LISTING_TITLE}
```
({len(LISTING_TITLE)} characters; the limit is 80.) Plain search words first, no seasonal words.

## 2. Description

```
Teaching the orchestra and need something students can look at, color and sort? This print-and-go pack teaches the {NFAM} instrument families (strings, woodwinds, brass and percussion) with {NFAM} classroom posters, original line-art drawings of {NINST} instruments, an orchestra lineup to color and label, a match worksheet, a cut-and-sort activity and a {NQUIZ}-question "Which family?" quiz. Every activity has an answer key. It works for general music, band, orchestra and substitute plans in grades 2 to 6, and nothing in it is tied to a season or a holiday.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
• Cover (1 page)
• Teacher notes: a short lesson plan, how the instruments are sorted (saxophone, harp and piano explained) and differentiation (1 page)
• Family chart: how each family makes sound (1 page)
• {NFAM} classroom posters, one per family, each with {NFAM // 2} pictured instruments and a true "Did you know?" fact ({NFAM} pages)
• Orchestra lineup to color with {NSEC} sections, shown as one common arrangement (1 page)
• Orchestra lineup to label with a word bank (1 page)
• {NFAM} coloring pages with labeled parts: violin and cello, flute and clarinet, trumpet and trombone, snare drum and xylophone ({NFAM} pages)
• Match {NMATCH} instruments to their families (1 page)
• Cut and sort: a sorting mat with 4 family columns (1 page)
• Cut and sort: {NCARDS} cards, {NPIC_CARDS} with pictures and {NWORD_CARDS} with words only (1 page)
• "Which family?" quiz with {NQUIZ} questions (1 page)
• Answer key for every activity (1 page)
• Terms of use, credits and a thank-you page (1 page)
Total: {TOTAL_PAGES} pages.

HOW TO USE
Post the posters, introduce each family with the chart, then let students color the lineup and the instruments, match and sort the cards, label the lineup and finish with the quiz. The pack explains that instruments are sorted by how they make sound, and it notes that orchestra layouts vary.

• Grades 2–6 (differentiation notes for grades 2-3 and grades 4-6)
• Prints well in black and white; one accent color
• All instrument art is original line art; no songs, lyrics or copyrighted characters

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this resource.
Follow the Hudson Beat store for new music resources every week.

{DISCLOSURE}
```

## 3. Grades

3, 4, 5, 6 (TpT allows four; the product is written for grades 2 to 6).

## 4. Subjects and tags

- Subjects: {", ".join(SUBJECTS)}
- Tags: {", ".join(TAGS)}

## 5. Page count by section (totals {TOTAL_PAGES})

- Cover: 1
- Teacher notes: 1
- Family chart: 1
- Posters: {NFAM}
- Orchestra lineup to color: 1
- Orchestra lineup to label: 1
- Coloring pages: {NFAM}
- Match: 1
- Sorting mat: 1
- Cards: 1
- Quiz: 1
- Answer key: 1
- Terms of use: 1
- Total: {TOTAL_PAGES}

## 6. Standards

None cited. The teacher notes ask teachers to match the activities to their own curriculum.

## 7. Price

**${PRICE}**.

## 8. Preview

Paid. Preview PDF: poster 1, the orchestra lineup, the match worksheet and the answer key, all watermarked.

## 9. Before you click publish

- [ ] Evergreen: no season, no holiday words.
- All instrument pictures are original line art drawn in code (no AI-generated or copied images). This pack has no music notation.
- Open owner question: logo beside HUDSON BEAT (see tpt/STYLE.md).
"""


def tpt_json():
    return {
        "price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS, "formats": ["PDF"], "pages": TOTAL_PAGES,
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png", "thumb2": "preview-1.png",
                  "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


def build():
    os.makedirs(BUILD, exist_ok=True)
    full = write("resource.html", html_doc2(all_pages(False), TITLE))
    shots = write("shots.html", html_doc2(all_pages(True), "Preview shots"))
    render([{"html": full, "pdf": PDF}, {"html": shots, "pdf": os.path.join(BUILD, "shots.pdf")}])
    from pypdf import PdfReader, PdfWriter
    rd = PdfReader(os.path.join(BUILD, "shots.pdf"))
    wr = PdfWriter()
    for k in PREVIEW_ORDER:
        wr.add_page(rd.pages[SHOT_PAGES[k] - 1])
    with open(PREVIEW_PDF, "wb") as f:
        wr.write(f)
    for k, n in SHOT_PAGES.items():
        subprocess.run(["pdftoppm", "-png", "-r", "150", "-f", str(n), "-l", str(n), "-singlefile",
                        os.path.join(BUILD, "shots.pdf"), os.path.join(BUILD, f"shot-{k}")], check=True)
    sq = [write("cover.html", cover_square())]
    for i, h in enumerate(square_pages(), 1):
        sq.append(write(f"p{i}.html", h))
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(), f, indent=2)
        f.write("\n")
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")

# ------------------------------------------------------------------ checks
INSPECT_JS = r"""
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const out = {};
  for (const f of process.argv.slice(2)) {
    const p = await b.newPage({ viewport: { width: 816, height: 1056 } });
    await p.goto(url.pathToFileURL(f).href, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    out[f.split('/').pop()] = await p.evaluate(() => {
      const T = el => el ? el.innerText.replace(/\s+/g, ' ').trim() : '';
      const A = (sel, fn, root) => [...(root || document).querySelectorAll(sel)].map(fn);
      const pageNo = el => { const pg = el.closest('.page'); return pg ? +pg.dataset.page : 0; };
      const d = {};
      d.pages = A('.page', pg => ({ n: +pg.dataset.page, kind: pg.dataset.kind, name: pg.dataset.name, wms: pg.querySelectorAll('.wm').length }));
      d.pagetext = A('.page', pg => { const c = pg.cloneNode(true); c.querySelectorAll('.wm').forEach(x => x.remove()); return c.innerText.replace(/\s+/g, ' ').trim(); });
      d.posters = A('[data-poster]', e => ({ i: +e.dataset.poster, family: e.dataset.family, page: pageNo(e), text: T(e) }));
      d.posterText = A('.page.poster', pg => ({ page: +pg.dataset.page, text: T(pg).replace(/PREVIEW/g, '') }));
      // every drawn instrument, with the parts really present in its SVG
      const cnt = (svg, sel) => svg.querySelectorAll(sel).length;
      d.insts = A('svg[data-inst]', s => {
        const g = s.querySelector('g.art'); const gr = g.getBoundingClientRect(); const vb = s.viewBox.baseVal; const ct = s.getScreenCTM();
        const sr = { left: ct.e, top: ct.f, right: ct.e + vb.width * ct.a, bottom: ct.f + vb.height * ct.d, width: vb.width * ct.a }; const scale = ct.a; const sw = +s.dataset.sw * scale;
        const parts = {};
        s.querySelectorAll('[data-part]').forEach(e => { parts[e.dataset.part] = (parts[e.dataset.part] || 0) + 1; });
        return { kind: s.dataset.inst, page: pageNo(s), fig: !!s.closest('figure'), sw, w: sr.width,
                 margin: Math.min(gr.left - sr.left, gr.top - sr.top, sr.right - gr.right, sr.bottom - gr.bottom), parts,
                 sel: {
                   string: cnt(s, '[data-part="string"]'), bow: cnt(s, '[data-part="bow"]'), scroll: cnt(s, '[data-part="scroll"]'), endpin: cnt(s, '[data-part="endpin"]'),
                   key: cnt(s, '[data-part="keys"] > circle, [data-part="keys"] > ellipse'), 'embouchure hole': cnt(s, '[data-part="embouchure hole"]'),
                   mouthpiece: cnt(s, '[data-part="mouthpiece"]'), reed: cnt(s, '[data-part="reed"]'), bell: cnt(s, '[data-part="bell"]'),
                   valve: cnt(s, '[data-part="valves"] ellipse'), slide: cnt(s, '[data-part="slide"]'), drumhead: cnt(s, '[data-part="drumhead"]'),
                   snares: cnt(s, '[data-part="snares"]'), drumstick: cnt(s, '[data-part="drumsticks"] circle'), bar: cnt(s, '[data-part="bars"] > rect'),
                   mallet: cnt(s, '[data-part="mallets"] circle') } };
      });
      d.figs = A('figure[data-fig]', e => ({ kind: e.dataset.fig, page: pageNo(e), claims: JSON.parse(e.dataset.claims), cap: T(e.querySelector('figcaption')) }));
      d.chart = A('[data-fam]', e => ({ fam: e.dataset.fam, kinds: A('svg[data-inst]', s => s.dataset.inst, e), page: pageNo(e) }));
      d.match = A('[data-match]', e => ({ k: e.dataset.match, n: +e.dataset.n, page: pageNo(e), kinds: A('svg[data-inst]', s => s.dataset.inst, e), boxes: e.querySelectorAll('.ans i').length }));
      d.cards = A('[data-card]', e => ({ k: e.dataset.card, fam: e.dataset.family, pic: +e.dataset.pic, text: T(e), kinds: A('svg[data-inst]', s => s.dataset.inst, e), page: pageNo(e) }));
      d.mats = A('[data-mat]', e => ({ fam: e.dataset.mat, txt: T(e) }));
      d.quiz = A('[data-q]', e => ({ n: +e.dataset.q, text: T(e.querySelector('.qt')), letters: A('.ch span', s => T(s), e), page: pageNo(e) }));
      d.keymatch = A('[data-keymatch]', e => ({ k: e.dataset.keymatch, letter: e.dataset.letter, cells: A('td', c => T(c), e) }));
      d.keysort = A('[data-keysort]', e => ({ fam: e.dataset.keysort, n: +e.dataset.n, cells: A('td', c => T(c), e) }));
      d.keyq = A('[data-keyq]', e => ({ n: +e.dataset.keyq, letter: e.dataset.letter, cells: A('td', c => T(c), e) }));
      d.keycount = A('[data-keycount]', e => ({ l: e.dataset.keycount, n: +e.dataset.n, txt: T(e) }));
      d.keysec = A('[data-keysec]', e => ({ fam: e.dataset.keysec, n: +e.dataset.n, cells: A('td', c => T(c), e) }));
      d.bank = A('[data-bank]', e => ({ n: +e.dataset.bank, words: A('span', s => T(s), e) }));
      d.colkey = A('[data-colkey]', e => ({ fam: e.dataset.colkey, txt: T(e) }));
      d.lineups = A('svg.lineup', s => ({ mode: s.dataset.mode, page: pageNo(s),
        secs: A('path.sec', p => ({ key: p.dataset.section, fam: p.dataset.family }), s),
        labels: A('text[data-lbl]', t => ({ k: t.dataset.lbl, text: ([...t.querySelectorAll('tspan')].map(x => x.textContent).join(' ') || t.textContent).replace(/\s+/g, ' ').trim() }), s), blanks: s.querySelectorAll('[data-blank]').length, scale: s.getBoundingClientRect().width / 720,
        blankd: A('[data-blank]', b => ({ key: b.dataset.blank, d: b.getAttribute('d'), sw: +b.getAttribute('stroke-width') }), s),
        secd: A('path.sec', p => ({ key: p.dataset.section, d: p.getAttribute('d') }), s) }));
      d.refs = A('[data-ref]', e => ({ page: pageNo(e), kind: e.dataset.ref, n: +e.dataset.n, kind2: e.dataset.ref2 || '', n2: +(e.dataset.n2 || 0), txt: T(e) }));
      d.foots = A('.page', pg => T(pg.querySelector('.foot')));
      // dots of the coloring-page leaders must sit on the part they name
      d.dots = A('circle[data-dot]', c => {
        const sv = c.closest('svg.scene'); const [kind, part] = c.dataset.target.split(':'); const cr = c.getBoundingClientRect();
        const cx = cr.left + cr.width / 2, cy = cr.top + cr.height / 2;
        const ins = [...sv.querySelectorAll('svg[data-inst]')].find(s => s.dataset.inst === kind);
        let hit = false, exists = false;
        if (ins) ins.querySelectorAll('[data-part="' + part + '"]').forEach(e => { exists = true; const r = e.getBoundingClientRect(); if (cx >= r.left - 5 && cx <= r.right + 5 && cy >= r.top - 5 && cy <= r.bottom + 5) hit = true; });
        return { label: c.dataset.dot, target: c.dataset.target, page: pageNo(c), exists, hit };
      });
      // leaders: segments, dots, and any other labelled part a leader passes through
      d.scenes = A('svg.scene', sv => {
        const dots = A('circle[data-dot]', c => ({ label: c.dataset.dot, target: c.dataset.target, x: +c.getAttribute('cx'), y: +c.getAttribute('cy') }), sv);
        const allParts = new Set(); sv.querySelectorAll('svg[data-inst]').forEach(z => z.querySelectorAll('[data-part]').forEach(g => { if (g.dataset.part !== 'body') allParts.add(z.dataset.inst + ':' + g.dataset.part); }));
        const leaders = A('path[data-leader]', (p, i) => {
          const m = p.getAttribute('d').match(/-?[0-9.]+/g).map(Number);
          const own = dots[i].target;
          const ctm = p.getScreenCTM(), L = p.getTotalLength(), through = new Set();
          // a part that holds the leader's own dot (the neck under the strings, the shell under the lugs) is the part being named: not unrelated
          const dsp = new DOMPoint(dots[i].x, dots[i].y).matrixTransform(ctm), holds = new Set();
          sv.querySelectorAll('svg[data-inst] [data-part]').forEach(g => {
            [g, ...g.querySelectorAll('path,rect,circle,ellipse,line,polygon')].filter(e => e.isPointInStroke).forEach(e => {
              const lp = dsp.matrixTransform(e.getScreenCTM().inverse());
              if (e.isPointInStroke(lp) || (e.getAttribute('fill') !== 'none' && e.isPointInFill(lp))) holds.add(g.closest('svg[data-inst]').dataset.inst + ':' + g.dataset.part);
            });
          });
          for (let t = 0; t <= L - 4; t += 2) {
            const q = p.getPointAtLength(t), sp = new DOMPoint(q.x, q.y).matrixTransform(ctm);
            for (const tt of allParts) {
              if (tt === own || holds.has(tt)) continue;
              const [kind, part] = tt.split(':');
              const ins = [...sv.querySelectorAll('svg[data-inst]')].find(z => z.dataset.inst === kind); if (!ins) continue;
              ins.querySelectorAll('[data-part="' + part + '"]').forEach(g => {
                [g, ...g.querySelectorAll('path,rect,circle,ellipse,line,polygon')].filter(e => e.isPointInStroke).forEach(e => {
                  const lp = sp.matrixTransform(e.getScreenCTM().inverse());
                  if (e.isPointInStroke(lp) || (e.getAttribute('fill') !== 'none' && e.isPointInFill(lp))) through.add(tt);
                });
              });
            }
          }
          return { label: p.dataset.leader, x1: m[0], y1: m[1], x2: m[2], y2: m[3], through: [...through] };
        }, sv);
        return { page: pageNo(sv), dots, leaders };
      });
      // ---- layout
      const res = [];
      d.gaps = [];
      const GEOM = 'path,line,rect,circle,ellipse,polygon,polyline';
      document.querySelectorAll('.page').forEach((pg, i) => {
        const n = i + 1, pr = pg.getBoundingClientRect();
        const ft = pg.querySelector('.foot');
        const ftop = ft ? ft.getBoundingClientRect().top : pr.bottom;
        if (pg.scrollHeight > pg.clientHeight + 1) res.push(`page ${n}: content overflows the page`);
        let low = 0; const boxes = [];
        pg.querySelectorAll('.blk, .rl, .top, .name, .how, .doc p, .doc li, .doc table, .doc h2, .ck, .tk, .rc, .ctitle, .cband, .store').forEach(el => {
          if (ft && ft.contains(el)) return;
          const r = el.getBoundingClientRect();
          if (r.height === 0) return;
          low = Math.max(low, r.bottom);
          if (r.bottom > ftop - 9) res.push(`page ${n}: ${el.tagName}.${el.className} bottom ${(r.bottom - ftop).toFixed(1)}px vs footer rule (needs <= -9)`);
          if (r.right > pr.right - 0.35 * 96 + 0.5 || r.left < pr.left + 0.35 * 96 - 0.5) res.push(`page ${n}: ${el.tagName}.${el.className} too close to the page edge`);
          if (el.matches('.blk')) boxes.push([el, r]);
        });
        for (let a = 0; a < boxes.length; a++) for (let c = a + 1; c < boxes.length; c++) {
          const A_ = boxes[a][1], C = boxes[c][1];
          if (boxes[a][0].contains(boxes[c][0]) || boxes[c][0].contains(boxes[a][0])) continue;
          const gx = Math.max(A_.left, C.left) - Math.min(A_.right, C.right);
          const gy = Math.max(A_.top, C.top) - Math.min(A_.bottom, C.bottom);
          if (gx < 3 && gy < 3) res.push(`page ${n}: ${boxes[a][0].className} and ${boxes[c][0].className} touch or overlap`);
        }
        d.gaps.push(Math.round(ftop - low));
        // text clipped inside its box
        pg.querySelectorAll('.ck, .tk, .box, td, .rc, .say, .do, .how, .pt, .psub, .prem, .pk, .tx, .qt, .cn, .cw, .ln2, .mh, .md, .ins, .plist, .pln').forEach(el => {
          if (getComputedStyle(el).display === 'inline') return;
          const cs = getComputedStyle(el); const tol = /Oswald/.test(cs.fontFamily) ? 0.32 * parseFloat(cs.fontSize) : 2;
          if (el.scrollHeight > el.clientHeight + tol || el.scrollWidth > el.clientWidth + 2) res.push(`page ${n}: text clipped in ${el.tagName}.${el.className} ${el.innerText.slice(0, 30)}`);
        });
        // text must keep >= 5px from the border of the frame that holds it
        pg.querySelectorAll('.mc, .cd, .qq, .mt, .fr, .lc, .ck2, .prem, .leg .lc, .md').forEach(el => {
          const er = el.getBoundingClientRect(); const bw = parseFloat(getComputedStyle(el).borderLeftWidth) || 0;
          const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let nd;
          while ((nd = w.nextNode())) {
            if (!nd.textContent.trim()) continue;
            const rg = document.createRange(); rg.selectNodeContents(nd);
            for (const rc of rg.getClientRects()) {
              if (rc.width === 0) continue;
              const m = Math.min(rc.left - er.left, er.right - rc.right, rc.top - er.top, er.bottom - rc.bottom);
              if (m < 4 + bw) res.push(`page ${n}: text touches the frame of ${el.className} ("${nd.textContent.trim().slice(0, 24)}" margin ${m.toFixed(1)}px)`);
            }
          }
        });
        // one-word last lines
        pg.querySelectorAll('p, li, .ins, .psub, .prem, .qt').forEach(el => {
          const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
          const lines = {}; let node;
          while ((node = walker.nextNode())) {
            const re = /\S+/g; let m;
            while ((m = re.exec(node.textContent))) {
              const rg = document.createRange(); rg.setStart(node, m.index); rg.setEnd(node, m.index + m[0].length);
              const rc = rg.getClientRects()[0]; if (!rc) continue;
              const k = Math.round((rc.top + rc.bottom) / 8); (lines[k] = lines[k] || []).push(m[0]);
            }
          }
          const ks = Object.keys(lines).map(Number).sort((a, b) => a - b);
          if (ks.length > 2 && lines[ks[ks.length - 1]].length === 1)
            res.push(`page ${n}: one-word last line "${lines[ks[ks.length - 1]][0]}" in ${el.tagName}.${el.className}`);
        });
        pg.querySelectorAll('.pt, .psub, .prem, .pk, .plist, .pln').forEach(el => {
          const range = document.createRange(); range.selectNodeContents(el);
          for (const rc of range.getClientRects()) if (rc.left < pr.left + 0.35 * 96 || rc.right > pr.right - 0.35 * 96) res.push(`page ${n}: poster text reaches the page edge in ${el.className}`);
        });
        // text inside SVG drawings must not sit on a line
        pg.querySelectorAll('svg').forEach(sv => {
          const els = [...sv.querySelectorAll(GEOM)].filter(e => { const cs = getComputedStyle(e); return cs.stroke !== 'none' && parseFloat(cs.strokeWidth) > 0 && !e.closest('text'); });
          sv.querySelectorAll('text').forEach(t => {
            const r = t.getBoundingClientRect(); if (r.width === 0) return;
            const pts = [];
            for (let x = r.left - 2; x <= r.right + 2; x += 3) for (let y = r.top - 2; y <= r.bottom + 2; y += 3) pts.push([x, y]);
            let bad = null;
            for (const e of els) {
              const ctm = e.getScreenCTM(); if (!ctm) continue;
              const inv = ctm.inverse();
              for (const [x, y] of pts) {
                const q = new DOMPoint(x, y).matrixTransform(inv);
                if (e.isPointInStroke(q)) { bad = e; break; }
              }
              if (bad) break;
            }
            if (bad) res.push(`page ${n}: text "${t.textContent.trim().slice(0, 24)}" sits on a line (${bad.tagName} ${bad.getAttribute('data-leader') || bad.getAttribute('data-section') || bad.getAttribute('data-part') || ''})`);
          });
        });
      });
      d.layout = res;
      return d;
    });
    await p.close();
  }
  await b.close();
  console.log(JSON.stringify(out));
})().catch(e => { console.error(e); process.exit(1); });
"""


def inspect_html(files):
    js = os.path.join(BUILD, "inspect.js")
    with open(js, "w") as f:
        f.write(INSPECT_JS)
    r = subprocess.run(["node", js, *files], capture_output=True, text=True, env=node_env())
    if r.returncode != 0:
        sys.exit(f"inspect failed: {r.stderr[-800:]}")
    return json.loads(r.stdout.strip().splitlines()[-1])


UK_SPELLINGS = ["practise", "colour", "favourite", "centre", "metre", "recognise", "organise", "behaviour", "neighbour", "programme", "theatre", "licence"]
QA_WORDS = ["recomputed", "--check", "checked by hand", "handmade", "hand-checked", "classroom-tested", "verified by", "inspector"]
SEASONAL = r"winter|snow|holiday|christmas|\bfall\b|autumn|spring|summer|halloween|new year|thanksgiving|december"
PARTWORD = {"valves": "valve", "valve": "valve", "strings": "string", "bow": "bow", "keys": "key", "reed": "reed", "bell": "bell", "slide": "slide",
            "mouthpiece": "mouthpiece", "snares": "snares", "mallets": "mallet", "drumsticks": "drumstick", "bars": "bar", "endpin": "endpin",
            "scroll": "scroll", "hole": "embouchure hole", "drumhead": "drumhead"}
NUMCLAIM = {"posters?": NFAM, "families": NFAM, "instruments": NINST, "sections": NSEC, "cards": NCARDS, "questions": NQUIZ, "pages": None}


def count_claims(text, where):
    errs = []
    for m in re.finditer(r"(\d+)[ -](posters?|families|instruments|sections|cards|questions?|question)\b", text):
        n, w = int(m.group(1)), m.group(2)
        ok = {"poster": {NFAM}, "posters": {NFAM}, "families": {NFAM}, "instruments": {NINST}, "sections": {NSEC}, "cards": {NCARDS, 3},
              "questions": {NQUIZ}, "question": {NQUIZ}}[w]
        if n not in ok:
            errs.append(f"{where}: claims '{m.group(0)}', expected {sorted(ok)}")
    for m in re.finditer(r"(\d+) pages", text):
        if int(m.group(1)) not in (TOTAL_PAGES, NFAM, 1, 2, 4):
            errs.append(f"{where}: claims '{m.group(0)}'")
    return errs


def verify_content(d):
    errs = []
    n_of = {p["kind"]: p["n"] for p in d["pages"]}
    if len(d["pages"]) != TOTAL_PAGES:
        errs.append(f"{len(d['pages'])} pages rendered, expected {TOTAL_PAGES}")
    for k, n in PAGEOF.items():
        if n_of.get(k) != n:
            errs.append(f"page '{k}' is page {n_of.get(k)}, expected {n}")
    # page references: every span must name the page where its target really is
    for r in d["refs"]:
        if n_of.get(r["kind"]) != r["n"]:
            errs.append(f"page {r['page']}: reference '{r['txt']}' says {r['n']} but {r['kind']} is page {n_of.get(r['kind'])}")
        if r["kind2"] and n_of.get(r["kind2"]) != r["n2"]:
            errs.append(f"page {r['page']}: reference '{r['txt']}' ends at {r['n2']} but {r['kind2']} is page {n_of.get(r['kind2'])}")
        if str(r["n"]) not in r["txt"]:
            errs.append(f"page {r['page']}: reference text '{r['txt']}' does not show page {r['n']}")
    for i, ft in enumerate(d["foots"], 1):
        if i > 1 and f"Page {i}" not in ft:
            errs.append(f"page {i}: footer does not show its page number")
        m = re.search(r"Answer key on page (\d+)", ft)
        if m and int(m.group(1)) != n_of["key"]:
            errs.append(f"page {i}: footer points to answer key on page {m.group(1)}, key is page {n_of['key']}")
    # student pages with an answer must point to the key
    for k in ("lineup2", "match", "mat", "cards", "quiz"):
        if "Answer key on page" not in d["foots"][n_of[k] - 1] and "Answer key on page" not in d["pagetext"][n_of[k] - 1]:
            errs.append(f"page {n_of[k]} ({k}) does not say where its answer key is")
    # ---- posters: 4 families, each with its two drawn instruments
    if [p["family"] for p in d["posters"]] != [f["key"] for f in FAMILIES]:
        errs.append(f"posters are {[p['family'] for p in d['posters']]}")
    for p in d["posters"]:
        if p["page"] != PAGEOF[POSTER_OF[p["family"]]] or p["text"].lower() != FAM[p["family"]]["name"].lower():
            errs.append(f"poster {p['i']}: wrong page or heading {p['text']}")
    for k, name in ((k, i) for k, i in [("poster%d" % i, i) for i in range(1, NFAM + 1)]):
        pass
    figs_by_page = {}
    for fg in d["figs"]:
        figs_by_page.setdefault(fg["page"], []).append(fg)
    for i, f in enumerate(FAMILIES, 1):
        pg = PAGEOF[f"poster{i}"]
        kinds = [x["kind"] for x in figs_by_page.get(pg, [])]
        if kinds != PER_FAM[f["key"]]:
            errs.append(f"poster {i} ({f['name']}) shows {kinds}, expected {PER_FAM[f['key']]}")
        # parts named in the poster text must exist in one of its drawings
        text = [t for t in d["posterText"] if t["page"] == pg][0]["text"].lower()
        drawn = {}
        for ins in d["insts"]:
            if ins["page"] == pg:
                for kk, vv in ins["sel"].items():
                    drawn[kk] = max(drawn.get(kk, 0), vv)
        for w, part in PARTWORD.items():
            if re.search(rf"\b{w}\b", text) and not drawn.get(part):
                errs.append(f"poster {i}: text mentions '{w}' but no drawing on the page has a '{part}'")
        for m in re.finditer(r"\b(\d+) (valves|strings|drumsticks|mallets)\b", text):
            part = PARTWORD[m.group(2)]
            if int(m.group(1)) != max(v for v in [drawn.get(part, 0)]):
                errs.append(f"poster {i}: text says {m.group(0)} but the drawings have {drawn.get(part, 0)}")
        if f["name"].lower() not in text:
            errs.append(f"poster {i}: family name missing")
        for o in f["others"]:
            if o.lower() not in text:
                errs.append(f"poster {i}: 'also in the family' misses {o}")
    # ---- every drawing: claimed parts exist and the counts match
    d["insts"] = [x for x in d["insts"] if x["page"] != 1] + [dict(x, margin=9999) for x in d["insts"] if x["page"] == 1]
    d["insts"] = [x for x in d["insts"] if x["page"] != 1]
    for ins in d["insts"]:
        if ins["margin"] < ins["sw"] - 0.05:
            errs.append(f"page {ins['page']}: {ins['kind']} drawing has {ins['margin']:.2f}px padding, line is {ins['sw']:.2f}px wide")
    for fg in d["figs"]:
        ins = [i for i in d["insts"] if i["kind"] == fg["kind"] and i["fig"] and i["page"] == fg["page"]][0]
        for text, part, want in fg["claims"]:
            have = ins["sel"].get(part, 0)
            if want is not None and have != want:
                errs.append(f"{fg['kind']} on page {fg['page']}: claims {text} but {have} '{part}' drawn")
            if want is None and have < MIN_MANY.get(part, 1):
                errs.append(f"{fg['kind']} on page {fg['page']}: claims {text} but only {have} '{part}' drawn")
            if text not in fg["cap"]:
                errs.append(f"{fg['kind']}: caption lacks '{text}'")
    # each instrument appears once on its poster, coloring page, chart, match page and card
    pages_of = {}
    for ins in d["insts"]:
        pages_of.setdefault(ins["kind"], []).append(ins["page"])
    for i in INSTRUMENTS:
        k, fam = i["key"], i["family"]
        fi = [f["key"] for f in FAMILIES].index(fam) + 1
        want = sorted([PAGEOF[f"poster{fi}"], PAGEOF[f"colour{fi}"], PAGEOF["chart"], PAGEOF["match"], PAGEOF["cards"]])
        if sorted(pages_of.get(k, [])) != want:
            errs.append(f"{k}: drawn on pages {sorted(pages_of.get(k, []))}, expected {want}")
    for j, f in enumerate(FAMILIES, 1):
        kinds = sorted(i["kind"] for i in d["insts"] if i["page"] == PAGEOF[f"colour{j}"])
        if kinds != sorted(PER_FAM[f["key"]]):
            errs.append(f"coloring page {j}: shows {kinds}")
    for r in d["chart"]:
        if sorted(r["kinds"]) != sorted(PER_FAM[r["fam"]]):
            errs.append(f"chart row {r['fam']} shows {r['kinds']}")
    if len(d["chart"]) != NFAM:
        errs.append("chart does not have 4 family rows")
    # coloring page labels point at the part they name
    for dt in d["dots"]:
        if not dt["exists"]:
            errs.append(f"page {dt['page']}: label '{dt['label']}' targets {dt['target']} which is not drawn")
        elif not dt["hit"]:
            errs.append(f"page {dt['page']}: leader for '{dt['label']}' does not end on the {dt['target']}")
    if len(d["dots"]) < 22:
        errs.append(f"only {len(d['dots'])} labeled parts on the coloring pages")
    # ---- leaders: none crosses another leader, passes within 6 px of another label's dot, or runs through another labelled part
    def _sd(px, py, x1, y1, x2, y2):
        vx, vy = x2 - x1, y2 - y1
        t = 0 if vx == vy == 0 else max(0, min(1, ((px - x1) * vx + (py - y1) * vy) / (vx * vx + vy * vy)))
        return math.hypot(px - x1 - t * vx, py - y1 - t * vy)

    def _cross(a, b):
        def o(p, q, r):
            return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
        p1, p2, p3, p4 = (a["x1"], a["y1"]), (a["x2"], a["y2"]), (b["x1"], b["y1"]), (b["x2"], b["y2"])
        return o(p1, p2, p3) * o(p1, p2, p4) < 0 and o(p3, p4, p1) * o(p3, p4, p2) < 0
    for sc in d["scenes"]:
        for ia, a in enumerate(sc["leaders"]):
            for tt in a["through"]:
                errs.append(f"page {sc['page']}: leader '{a['label']}' runs through the labelled part {tt}")
            for ib, dt in enumerate(sc["dots"]):
                if ib != ia and _sd(dt["x"], dt["y"], a["x1"], a["y1"], a["x2"], a["y2"]) < 6:
                    errs.append(f"page {sc['page']}: leader '{a['label']}' passes within 6 px of the dot of '{dt['label']}'")
        for i, a in enumerate(sc["leaders"]):
            for b in sc["leaders"][i + 1:]:
                if _cross(a, b):
                    errs.append(f"page {sc['page']}: leaders '{a['label']}' and '{b['label']}' cross")
        for i, a in enumerate(sc["dots"]):
            for b in sc["dots"][i + 1:]:
                if math.hypot(a["x"] - b["x"], a["y"] - b["y"]) < 16:
                    errs.append(f"page {sc['page']}: dots of '{a['label']}' and '{b['label']}' are under 16 px apart")
    # ---- label lineup: every write-in line sits inside its own sector, with padding and at least 1.2 in long
    from shapely.geometry import Polygon, box as _box
    for x in d["lineups"]:
        if x["mode"] != "label":
            continue
        for s in SECTIONS:
            r1, r2 = RINGS[s["ring"]]
            sd = [q for q in x["secd"] if q["key"] == s["key"]]
            bl = [q for q in x["blankd"] if q["key"] == s["key"]]
            if len(sd) != 1 or len(bl) != 1:
                errs.append(f"lineup label: section {s['key']} has {len(bl)} write-in lines")
                continue
            if sd[0]["d"] != wedge(r1, r2, s["a0"], s["a1"]):
                errs.append(f"lineup label: drawn sector {s['key']} differs from the geometry")
            m = [float(v) for v in re.findall(r"-?[0-9.]+", bl[0]["d"])]
            bx, by, bL = m[0], m[1], m[2]
            n = 60
            pts = [lpt(r2, s["a0"] + (s["a1"] - s["a0"]) * i / n) for i in range(n + 1)] + [lpt(r1, s["a1"] + (s["a0"] - s["a1"]) * i / n) for i in range(n + 1)]
            poly = Polygon(pts)
            hw = bl[0]["sw"] / 2
            room = _box(bx - 5, by - BLANK_H - 5, bx + bL + 5, by + hw + 5)  # the line, its stroke and the handwriting above it, plus 5 px padding
            if not poly.contains(room):
                errs.append(f"lineup label: the write-in line for {s['key']} (and the handwriting space above it) is not inside its sector with 5 px padding")
            inches = bL * x["scale"] / 96
            if inches < 1.2:
                errs.append(f"lineup label: the write-in line for {s['key']} is {inches:.2f} in long (needs >= 1.2)")
    # ---- match worksheet, cards and quiz vs the key
    keymatch = {r["k"]: r for r in d["keymatch"]}
    if [m["k"] for m in sorted(d["match"], key=lambda m: m["n"])] != MATCH_ORDER or len(d["match"]) != NMATCH:
        errs.append("match worksheet items differ from MATCH_ORDER")
    for m in d["match"]:
        if m["kinds"] != [m["k"]] or m["boxes"] != 1:
            errs.append(f"match item {m['n']} {m['k']}: wrong picture or answer box")
        want = FAM[INST[m["k"]]["family"]]["letter"]
        got = keymatch.get(m["k"])
        if not got or got["letter"] != want or want not in got["cells"][2] or FAM[INST[m["k"]]["family"]]["name"] not in got["cells"][3]:
            errs.append(f"match key for {m['k']} is not {want}")
    if len(d["keymatch"]) != NMATCH:
        errs.append("match key has the wrong number of rows")
    fam_of_card = {}
    for c in d["cards"]:
        fam_of_card[c["k"]] = c["fam"]
        if c["fam"] != next(f for k, n, f, p in CARDS if k == c["k"]):
            errs.append(f"card {c['k']} has family {c['fam']}")
        if c["pic"] and c["kinds"] != [c["k"]]:
            errs.append(f"picture card {c['k']} shows {c['kinds']}")
        if not c["pic"] and c["kinds"]:
            errs.append(f"word card {c['k']} has a drawing")
    if len(d["cards"]) != NCARDS or sum(c["pic"] for c in d["cards"]) != NPIC_CARDS:
        errs.append(f"{len(d['cards'])} cards drawn, expected {NCARDS} ({NPIC_CARDS} with pictures)")
    for f in FAMILIES:
        names = sorted(c["text"].replace("word card", "").strip().lower() for c in d["cards"] if c["fam"] == f["key"])
        if len(names) != 3:
            errs.append(f"family {f['name']} has {len(names)} cards, expected 3")
        row = [r for r in d["keysort"] if r["fam"] == f["key"]]
        if not row or row[0]["n"] != len(names):
            errs.append(f"sort key for {f['name']}: wrong count")
        else:
            keynames = sorted(x.strip().lower() for x in re.sub(r"\(\d+ cards\)", "", row[0]["cells"][2]).split(","))
            if keynames != names:
                errs.append(f"sort key for {f['name']} lists {keynames}, cards are {names}")
        if not [m for m in d["mats"] if m["fam"] == f["key"] and f["name"].lower() in m["txt"].lower()]:
            errs.append(f"sorting mat for {f['name']} missing")
    if len(d["mats"]) != NFAM:
        errs.append("wrong number of sorting mats")
    allp = " ".join(d["pagetext"])
    if f"{NCARDS} cards: {NPIC_CARDS} with pictures and {NWORD_CARDS} with words only" not in allp:
        errs.append("cards page does not state its counts correctly")
    if len(d["quiz"]) != NQUIZ or len(d["keyq"]) != NQUIZ:
        errs.append("quiz or quiz key has the wrong number of questions")
    tally = {}
    for q, k in zip(d["quiz"], d["keyq"]):
        want = FAM[QUIZ[q["n"] - 1][1]]["letter"]
        tally[k["letter"]] = tally.get(k["letter"], 0) + 1
        if k["n"] != q["n"] or k["letter"] != want or q["letters"] != [f["letter"] for f in FAMILIES]:
            errs.append(f"quiz question {q['n']}: key letter {k['letter']}, expected {want}")
        if want not in k["cells"][1]:
            errs.append(f"quiz key row {k['n']}: letter cell wrong")
    for c in d["keycount"]:
        if tally.get(c["l"], 0) != c["n"] or str(c["n"]) not in c["txt"]:
            errs.append(f"quiz key count for {c['l']} says {c['n']}, rows give {tally.get(c['l'], 0)}")
    if sum(c["n"] for c in d["keycount"]) != NQUIZ or len(d["keycount"]) != NFAM:
        errs.append("quiz key counts do not add up to the number of questions")
    # ---- lineup
    lus = d["lineups"]
    if [(x["mode"], x["page"]) for x in lus] != [("colour", PAGEOF["lineup"]), ("label", PAGEOF["lineup2"])]:
        errs.append(f"lineup pages: {[(x['mode'], x['page']) for x in lus]}")
    for x in lus:
        if len(x["secs"]) != NSEC or [s["key"] for s in x["secs"]] != [s["key"] for s in SECTIONS]:
            errs.append(f"lineup {x['mode']}: sections {len(x['secs'])}")
        for f in FAMILIES:
            if sum(1 for s in x["secs"] if s["fam"] == f["key"]) != SEC_COUNT[f["key"]]:
                errs.append(f"lineup {x['mode']}: wrong number of {f['name']} sections")
        if x["mode"] == "label" and x["blanks"] != NSEC:
            errs.append(f"label lineup has {x['blanks']} blank lines, expected {NSEC}")
        if x["mode"] == "colour":
            texts = {l["k"]: l["text"] for l in x["labels"]}
            for s in SECTIONS:
                if " ".join(s["lines"]).lower() != texts.get(s["key"], "").lower():
                    errs.append(f"lineup label for {s['key']} is '{texts.get(s['key'])}'")
    bank = d["bank"][0]
    want_bank = sorted(" ".join(s["lines"]).lower() for s in SECTIONS)
    if bank["n"] != NSEC or sorted(w.lower() for w in bank["words"]) != want_bank:
        errs.append(f"word bank {bank['words']} differs from the lineup sections")
    for r in d["keysec"]:
        if r["n"] != SEC_COUNT[r["fam"]]:
            errs.append(f"lineup key for {r['fam']}: {r['n']} sections, lineup has {SEC_COUNT[r['fam']]}")
    if sum(r["n"] for r in d["keysec"]) != NSEC:
        errs.append("lineup key sections do not add up")
    if len(d["colkey"]) != NFAM:
        errs.append("lineup color key does not list 4 families")
    # ---- claims in the running text
    for i, t in enumerate(d["pagetext"], 1):
        errs += count_claims(t.replace("Page ", "p "), f"page {i}")
        for w in UK_SPELLINGS:
            if w in t.lower():
                errs.append(f"page {i}: non-US spelling {w}")
        if re.search(SEASONAL, t, re.I) and i != n_of["teacher"]:
            errs.append(f"page {i}: seasonal word")
        if re.search("|".join(QA_WORDS), t, re.I):
            errs.append(f"page {i}: internal QA wording")
    if "saxophone" not in d["pagetext"][n_of["poster2"] - 1].lower() or "woodwind" not in d["pagetext"][n_of["teacher"] - 1].lower():
        errs.append("saxophone convention missing")
    # double basses: wording on the lineup page and the key agrees with the drawn sectors (basses 90-0 deg right half, woodwinds 180-90 deg left half, same row)
    sec = {q["key"]: q for q in SECTIONS}
    if not (sec["basses"]["a0"] == 90 and sec["basses"]["a1"] == 0 and sec["woodwinds"]["a0"] == 180 and sec["woodwinds"]["a1"] == 90
            and sec["basses"]["ring"] == sec["woodwinds"]["ring"] == 1 and sec["violas"]["ring"] == sec["cellos"]["ring"] == sec["violins1"]["ring"] == 0
            and sec["brass"]["ring"] == 2 and sec["percussion"]["ring"] == 3):
        errs.append("lineup geometry changed: the wording about the double basses must be updated")
    if LINEUP_ROWS not in d["pagetext"][n_of["lineup"] - 1]:
        errs.append("lineup page: wording about where the double basses sit is missing")
    if KEY_ROWS not in d["pagetext"][n_of["key"] - 1]:
        errs.append("answer key: wording about where the double basses sit is missing")
    if "common arrangement" not in d["pagetext"][n_of["lineup"] - 1] or "common arrangement" not in d["pagetext"][n_of["lineup2"] - 1]:
        errs.append("lineup pages must say it is a common arrangement")
    return errs


def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(line.split()[0], line.split()[-5]) for line in out]


def load_json(name):
    return json.load(open(os.path.join(TPT, name)))


def verify_images():
    errs = []
    from PIL import Image
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        im = Image.open(p).convert("L")
        name = os.path.basename(p)
        if im.size != (2000, 2000):
            errs.append(f"{name}: not 2000x2000")
            continue
        px = im.load()
        rows = [sum(1 for x in range(0, 2000, 8) if px[x, y] < 200) for y in range(0, 2000, 2)]
        ytop = 2000
        while ytop > 1000 and px[2, ytop - 1] < 40:
            ytop -= 1
        run = best = 0
        for y in range(120, ytop, 2):
            if rows[y // 2] == 0 and not (name == "cover.png" and False):
                run += 2
                best = max(best, run)
            else:
                run = 0
        if best > 200:
            errs.append(f"{name}: blank band of {best}px (more than 10% of the image)")
        e = 4
        dark = sum(1 for y in range(0, ytop - 4) for x in list(range(0, e)) + list(range(2000 - e, 2000)) if px[x, y] < 235)
        dark += sum(1 for y in range(0, e) for x in range(2000) if px[x, y] < 235)
        if dark:
            errs.append(f"{name}: {dark} non-white pixels touch the top, left or right edge")
        for y in range(1996, 2000):
            if any(px[x, y] > 40 for x in range(2000)):
                errs.append(f"{name}: bottom edge row {y} is not solid black")
                break
        if name != "cover.png":
            gapdark = sum(1 for y in range(ytop - 14, ytop - 2) for x in range(0, 2000, 4) if px[x, y] < 200)
            if gapdark > 20:
                errs.append(f"{name}: page shots run into the black band")
        cols = [x for x in range(2000) if any(px[x, y] < 235 for y in range(0, ytop - 4, 4))]
        if cols and (min(cols) < 40 or max(cols) > 1959):
            errs.append(f"{name}: content comes within 40px of the left or right edge ({min(cols)}..{max(cols)})")
    return errs


def verify_pages_raster():
    """No blank band taller than 10% of the page, in the product PDF (rendered at 50 dpi)."""
    errs = []
    from PIL import Image
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["pdftoppm", "-png", "-r", "50", PDF, os.path.join(td, "p")], check=True)
        files = sorted(f for f in os.listdir(td) if f.endswith(".png"))
        for n, f in enumerate(files, 1):
            im = Image.open(os.path.join(td, f)).convert("L")
            w, h = im.size
            px = im.load()
            ink = [any(px[x, y] < 225 for x in range(0, w, 2)) for y in range(h)]
            first = ink.index(True)
            foot = max((y for y in range(h) if sum(1 for x in range(w) if px[x, y] < 120) > w * 0.6 and y < h - 3), default=h - 1) if n > 1 else h - 1
            run = best = 0
            for y in range(first, foot):
                run = 0 if ink[y] else run + 1
                best = max(best, run)
            if best > 0.10 * h:
                errs.append(f"page {n}: blank band of {best / h * 100:.0f}% of the page height")
    return errs


def verify_files():
    errs = []
    from pypdf import PdfReader
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON, os.path.join(TPT, "STYLE.md"), RENDER_JS]:
        if not os.path.exists(p):
            errs.append(f"missing {os.path.relpath(p, TPT)}")
    if errs:
        return errs
    gen = os.path.getmtime(os.path.join(HERE, "gen.py"))
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON]:
        if os.path.getmtime(p) < gen - 1:
            errs.append(f"{os.path.basename(p)} is older than gen.py: rebuild")
    for path, want in ((PDF, TOTAL_PAGES), (PREVIEW_PDF, 4)):
        rd = PdfReader(path)
        if len(rd.pages) != want:
            errs.append(f"{os.path.basename(path)}: {len(rd.pages)} pages, expected {want}")
        for i, pg in enumerate(rd.pages):
            w, h = float(pg.mediabox.width), float(pg.mediabox.height)
            if abs(w - 612) > 1 or abs(h - 792) > 1:
                errs.append(f"{os.path.basename(path)} p{i + 1}: not US Letter")
        fonts = pdf_fonts(path)
        for name, emb in fonts:
            if emb != "yes":
                errs.append(f"{os.path.basename(path)}: font {name} not embedded")
        names = " ".join(n for n, _ in fonts).lower().replace(" ", "")
        for fam in ("oswald", "sourcesans3"):
            if fam not in names:
                errs.append(f"{os.path.basename(path)}: {fam} not in PDF fonts")
    rd = PdfReader(PDF)
    for i, pg in enumerate(rd.pages):
        t = pg.extract_text() or ""
        if len(t.strip()) < 40:
            errs.append(f"PDF page {i + 1} looks blank")
        if "PREVIEW" in t.upper():
            errs.append(f"product PDF page {i + 1} carries a PREVIEW watermark")
    allpdf = " ".join((pg.extract_text() or "") for pg in rd.pages).replace("\n", " ")
    if f"{TOTAL_PAGES} pages" not in allpdf:
        errs.append("PDF never states its page count")
    prd = PdfReader(PREVIEW_PDF)
    for i, k in enumerate(PREVIEW_ORDER):
        t = (prd.pages[i].extract_text() or "").replace("\n", " ")
        if t.count("PREVIEW") != 1:
            errs.append(f"preview PDF page {i + 1}: expected exactly one PREVIEW watermark")
        if f"Page {PAGEOF[k]}" not in t:
            errs.append(f"preview PDF page {i + 1} is not page {PAGEOF[k]} of the product")
    errs += verify_images()
    errs += verify_pages_raster()
    for h in ("cover.html", "p1.html", "p2.html", "p3.html"):
        p = os.path.join(BUILD, h)
        if os.path.exists(p):
            s = open(p).read()
            txt = re.sub(r"<[^>]+>", " ", re.sub(r"<style>.*?</style>", "", s, flags=re.S))
            errs += count_claims(txt, h)
            if "PREVIEW" in s or "_art" in s:
                errs.append(f"{h}: own watermark layer or _art reference")
            if "<image" in s or "data:image" in s:
                errs.append(f"{h}: embeds a raster image other than the page shots")
            for m in re.finditer(r'<div class="lbl">([^<]*)<span>', s):
                if not any(v.startswith(m.group(1)) for v in PAGE_NAMES.values()):
                    errs.append(f"{h}: label '{m.group(1)}' is not a real page name")
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    else:
        title = m.group(1).strip()
        if len(title) > 80:
            errs.append(f"UPLOAD.md: title is {len(title)} chars (max 80)")
        if re.search(SEASONAL, title, re.I):
            errs.append("UPLOAD.md: seasonal word in the title")
        if title != LISTING_TITLE:
            errs.append("UPLOAD.md title differs from gen.py")
    for need in (DISCLOSURE, f"${PRICE}", f"{TOTAL_PAGES} pages", f"{NFAM} classroom posters", f"{NINST} instruments", f"{NSEC} sections", f"{NCARDS} cards",
                 f"{NQUIZ}-question", "Please leave a rating", "Follow the Hudson Beat store"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    errs += count_claims(up.split("## 3. Grades")[0].split("## 1. Title")[1], "UPLOAD.md")
    sec = up.split("## 5. Page count by section")[1].split("##")[0]
    nums = [int(x) for x in re.findall(r"^- (?!Total)[^\n]*: (\d+)$", sec, re.M)]
    if sum(nums) != TOTAL_PAGES:
        errs.append(f"UPLOAD.md page list sums to {sum(nums)}, PDF has {TOTAL_PAGES}")
    desc = up.split("## 2. Description")[1].split("## 3.")[0]
    bullets = [int(x) for x in re.findall(r"\((?:[^()]*? )?(\d+) pages?\)\s*$", desc, re.M)]
    if sum(bullets) != TOTAL_PAGES:
        errs.append(f"UPLOAD.md description bullets sum to {sum(bullets)} pages, PDF has {TOTAL_PAGES}")
    if re.search("|".join(QA_WORDS), up, re.I):
        errs.append("UPLOAD.md: forbidden claim or internal QA wording")
    for w in UK_SPELLINGS:
        if w in desc.lower():
            errs.append(f"UPLOAD.md: non-US spelling {w}")
    tj = json.load(open(TPT_JSON))
    tags, subs = set(load_json("TAG-OPTIONS.json")["options"]), set(load_json("SUBJECT-OPTIONS.json"))
    heads = {"Audience", "Language", "Programs & Methods", "Programs", "Resource Type", "Theme", "Holiday", "Seasonal", "Classroom Decor", "Forms",
             "Hands-on Activities", "Instruction", "Student Assessment", "Student Practice", "Teacher Tools", "Supports", "Special Education", "Specialty", "Speech Therapy"}
    if not 1 <= len(tj["tags"]) <= 6 or any(t not in tags or t in heads for t in tj["tags"]):
        errs.append(f"tpt.json tags invalid: {tj['tags']}")
    if not 1 <= len(tj["subjects"]) <= 3 or any(s not in subs or s.startswith("Other (") for s in tj["subjects"]):
        errs.append(f"tpt.json subjects invalid: {tj['subjects']}")
    if not 1 <= len(tj["grades"]) <= 4:
        errs.append("tpt.json grades must be 1-4")
    if tj.get("pages") != TOTAL_PAGES or tj["price"] != PRICE:
        errs.append("tpt.json pages or price mismatch")
    return errs


def check():
    files = [os.path.join(BUILD, "resource.html"), os.path.join(BUILD, "shots.html")]
    if not all(os.path.exists(x) for x in files):
        sys.exit("build html missing: run gen.py first")
    data = inspect_html(files)
    res, shots = data["resource.html"], data["shots.html"]
    errs = verify_content(res)
    errs += ["resource: " + e for e in res["layout"]]
    for p in shots["pages"]:
        if p["kind"] != "cover" and p["wms"] != 1:
            errs.append(f"shots: page {p['n']} has {p['wms']} watermarks, expected 1")
    for p in res["pages"]:
        if p["wms"] != 0:
            errs.append(f"resource: page {p['n']} has a watermark")
    for n, g in enumerate(res["gaps"], 1):
        if n > 1 and g < 8:
            errs.append(f"page {n}: content is only {g}px above the footer (needs >= 8)")
    errs += verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        sys.exit(1)
    print(f"CHECK OK: {NFAM} family posters, {NINST} drawn instruments (every claimed part counted in the SVG), {NSEC} lineup sections, {NCARDS} cards "
          f"({NPIC_CARDS} picture + {NWORD_CARDS} word), {NMATCH} match items and {NQUIZ} quiz questions agree with the key; page references read back; "
          f"write-in lines inside their sector (5 px padding, >= 1.2 in), no leader crossing another leader, dot or unrelated part outline; double basses wording matches the drawn sectors; padding >= line width, footer gap >= 8px, no text on lines, no blank band > 10%; PDF {TOTAL_PAGES} Letter pages, preview 4 (one watermark each), "
          f"fonts embedded; cover and previews 2000x2000; UPLOAD.md and tpt.json agree.")

if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
