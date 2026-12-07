#!/usr/bin/env python3
"""Composer Posters (TpT 120): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json, QA.md) into this folder
    python3 gen.py --check   re-read the rendered pages and verify every name, date, era, order, quiz key, count, cross-reference and the layout

--check does not trust the tables in this file. It loads the rendered HTML in Chromium, reads back what is really on the pages and
compares it with a second, separately typed table (EXPECT) and recomputes every quiz answer and the timeline from the dates.
Typographic only: no portraits, no drawn people, no art files. Fonts: OFL files in ../fonts.
"""
import json
import os
import random
import re
import subprocess
import sys
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "composer-posters"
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
ACCENT = "#C2375B"       # raspberry (112 yellow, 113 teal, 115 amber, 116 coral, 117 violet, 119 green)
TINT = "#F6DCE3"
TITLE = "Composer Posters"
LISTING_TITLE = "Composer Posters | 12 Printable Music Classroom Posters, Timeline, Quiz Gr 3-8"
PRICE = "5.00"
TAGS = ["Posters", "Bulletin Board Ideas", "Printables", "Handouts", "Assessment"]
SUBJECTS = ["Music", "Instrumental Music", "Vocal Music"]
GRADES = ["4th-grade", "5th-grade", "6th-grade", "7th-grade"]

# ------------------------------------------------------------------ data (the single source of truth)
# eras: approximate, as most music textbooks give them. A composer's life must overlap each era listed.
ERAS = [("Baroque", 1600, 1750), ("Classical", 1750, 1820), ("Romantic", 1820, 1900), ("Early 1900s", 1900, 1920)]
ERA = {e[0]: e for e in ERAS}
AX0, AX1 = 1670, 1920           # axis of the lifespan bars
TICKS = [1700, 1750, 1800, 1850, 1900]

# Each fact is (text, source). Sources are encyclopedia / publisher names only (see QA.md); no URLs.
BRIT = "Encyclopaedia Britannica"
GROVE = "Grove Music Online (Oxford University Press)"
C = [
    dict(key="vivaldi", first="Antonio", last="Vivaldi", born=1678, died=1741, approx=False, country="Italy", home="Venice, Italy",
         eras=["Baroque"], era_label="Baroque era", short="Wrote The Four Seasons",
         facts=[("Vivaldi was a priest with bright red hair, so people called him “the Red Priest.”", f"{BRIT}, “Antonio Vivaldi”"),
                ("For many years he taught music and led the orchestra at the Ospedale della Pietà, a home and music school for girls in Venice.", f"{BRIT}, “Antonio Vivaldi”; {GROVE}, “Vivaldi, Antonio”"),
                ("He wrote more than 500 concertos. The Four Seasons is a set of four violin concertos, published in 1725.", f"{GROVE}, “Vivaldi, Antonio”; {BRIT}, “The Four Seasons”")],
         works=["The Four Seasons", "Gloria", "Concerto for Two Violins in A minor", "Mandolin Concerto in C major"],
         listen="Fast, sparkling violin lines. In “Spring,” the violins copy birdsong.",
         listen_src=f"{BRIT}, “The Four Seasons” (birdsong in “Spring”)", tags=[]),
    dict(key="bach", first="Johann Sebastian", last="Bach", born=1685, died=1750, approx=False, country="Germany", home="Germany",
         eras=["Baroque"], era_label="Baroque era", short="Wrote the Brandenburg Concertos",
         facts=[("Bach came from a big family of musicians in Germany. Several of his sons became composers too.", f"{BRIT}, “Johann Sebastian Bach”; {GROVE}, “Bach” (family article)"),
                ("From 1723 until he died in 1750, he worked in Leipzig, leading music for the town’s main churches and teaching at the St. Thomas School.", f"{BRIT}, “Johann Sebastian Bach”; {GROVE}, “Bach, Johann Sebastian”"),
                ("About 200 of his church cantatas still survive. He also wrote the six Brandenburg Concertos.", f"{GROVE}, “Bach, Johann Sebastian”; {BRIT}, “Brandenburg Concertos”")],
         works=["Brandenburg Concertos", "The Well-Tempered Clavier", "Cello Suites", "Mass in B minor", "Orchestral Suite No. 3"],
         listen="Two or more melodies chasing each other, like a round that never stops.",
         listen_src=f"{BRIT}, “Fugue” and “Counterpoint” (voices enter one after another)", tags=[]),
    dict(key="handel", first="George Frideric", last="Handel", born=1685, died=1759, approx=False, country="Germany (lived in England)", home="Germany and England",
         eras=["Baroque"], era_label="Baroque era", short="Wrote Messiah and Water Music",
         facts=[("Handel was born in Halle, Germany, in 1685, the same year as Bach. The two composers never met.", f"{BRIT}, “George Frideric Handel”; {GROVE}, “Handel, George Frideric”"),
                ("His oratorio Messiah was first performed in Dublin, Ireland, in 1742.", f"{BRIT}, “Messiah”"),
                ("He wrote Water Music for a royal boat party on the River Thames in London in 1717.", f"{BRIT}, “Water Music”; {GROVE}, “Handel, George Frideric”")],
         works=["Messiah", "Water Music", "Music for the Royal Fireworks", "Zadok the Priest"],
         listen="Grand, festive trumpets and drums, and big choruses that fill the room.",
         listen_src=f"{BRIT}, “George Frideric Handel” (ceremonial and choral music)", tags=[]),
    dict(key="haydn", first="Joseph", last="Haydn", born=1732, died=1809, approx=False, country="Austria", home="Austria",
         eras=["Classical"], era_label="Classical era", short="Wrote 104 symphonies",
         facts=[("Haydn was born in a small village in Austria in 1732.", f"{BRIT}, “Joseph Haydn”"),
                ("He worked for the rich Esterházy family for nearly 30 years, leading their orchestra and writing music for their palaces.", f"{BRIT}, “Joseph Haydn”; {GROVE}, “Haydn, Joseph”"),
                ("He wrote 104 numbered symphonies, so he is called the “Father of the Symphony.” He was a friend of Mozart and taught Beethoven.", f"{GROVE}, “Haydn, Joseph”; {BRIT}, “Joseph Haydn”")],
         works=["Symphony No. 94 “Surprise”", "Symphony No. 100 “Military”", "The Creation", "Trumpet Concerto in E-flat", "“Emperor” String Quartet"],
         listen="In the slow part of the “Surprise” Symphony, a quiet tune is followed by one sudden loud chord.",
         listen_src=f"{BRIT}, “Symphony No. 94 (Haydn)”", tags=[]),
    dict(key="mozart", first="Wolfgang Amadeus", last="Mozart", born=1756, died=1791, approx=False, country="Austria", home="Austria",
         eras=["Classical"], era_label="Classical era", short="Child prodigy from Salzburg",
         facts=[("Mozart was born in Salzburg, Austria, in 1756. He started composing when he was about five years old.", f"{BRIT}, “Wolfgang Amadeus Mozart”; {GROVE}, “Mozart, Wolfgang Amadeus”"),
                ("As a child he toured Europe with his sister Nannerl, playing for kings, queens and other royalty.", f"{BRIT}, “Wolfgang Amadeus Mozart”"),
                ("He died in Vienna at age 35, but he wrote more than 600 works, including 41 symphonies and many operas.", f"{GROVE}, “Mozart, Wolfgang Amadeus”; {BRIT}, “Wolfgang Amadeus Mozart”")],
         works=["Eine kleine Nachtmusik", "The Magic Flute", "Symphony No. 40 in G minor", "The Marriage of Figaro", "Piano Concerto No. 21"],
         listen="Clear, balanced phrases that sound like a question and an answer.",
         listen_src=f"{BRIT}, “Classical period (music)” (balanced phrases)", tags=[]),
    dict(key="beethoven", first="Ludwig van", last="Beethoven", born=1770, died=1827, approx=False, country="Germany (lived in Austria)", home="Germany and Austria",
         eras=["Classical", "Romantic"], era_label="Classical to Romantic", short="Kept composing as he lost his hearing",
         facts=[("Beethoven was born in Bonn, Germany, in 1770. He spent most of his adult life in Vienna, Austria.", f"{BRIT}, “Ludwig van Beethoven”; {GROVE}, “Beethoven, Ludwig van”"),
                ("He began to lose his hearing in his late twenties and later became almost totally deaf. He kept on composing.", f"{BRIT}, “Ludwig van Beethoven”"),
                ("He wrote nine symphonies. The last one adds a choir to its finale, which includes the “Ode to Joy.”", f"{BRIT}, “Symphony No. 9 (Beethoven)”; {GROVE}, “Beethoven, Ludwig van”")],
         works=["Symphony No. 5", "Symphony No. 9", "Für Elise", "Piano Sonata No. 14 (“Moonlight”)", "Piano Concerto No. 5 (“Emperor”)"],
         listen="The short-short-short-long opening of Symphony No. 5, and how a whole movement grows from it.",
         listen_src=f"{BRIT}, “Symphony No. 5 (Beethoven)”", tags=["hearing_loss"]),
    dict(key="schubert", first="Franz", last="Schubert", born=1797, died=1828, approx=False, country="Austria", home="Austria",
         eras=["Romantic"], era_label="Early Romantic era", short="Wrote more than 600 songs",
         facts=[("Schubert was born in Vienna in 1797 and lived there almost all his life. He died at age 31.", f"{BRIT}, “Franz Schubert”"),
                ("He wrote more than 600 songs for voice and piano, called lieder (LEE-der). One is “Erlkönig.”", f"{BRIT}, “Franz Schubert”; {GROVE}, “Schubert, Franz”"),
                ("His friends held evening music parties called Schubertiades. His “Unfinished” Symphony has only two complete movements.", f"{GROVE}, “Schubert, Franz”; {BRIT}, “Symphony No. 8 (Schubert)”")],
         works=["Ave Maria", "Trout Quintet", "Symphony No. 8 “Unfinished”", "Erlkönig", "Die schöne Müllerin"],
         listen="A song’s melody over a piano that helps tell the story, like the galloping horse in “Erlkönig.”",
         listen_src=f"{BRIT}, “Erlkönig” (galloping piano accompaniment)", tags=[]),
    dict(key="chopin", first="Frédéric", last="Chopin", born=1810, died=1849, approx=False, country="Poland (lived in France)", home="Poland and France",
         eras=["Romantic"], era_label="Romantic era", short="Wrote mostly for piano",
         facts=[("Chopin was born near Warsaw, Poland, in 1810. At age 20 he left Poland, and he spent most of the rest of his life in Paris, France.", f"{BRIT}, “Frédéric Chopin”; {GROVE}, “Chopin, Fryderyk Franciszek”"),
                ("Almost all of his music is written for solo piano.", f"{BRIT}, “Frédéric Chopin”"),
                ("He wrote mazurkas and polonaises, which are Polish dances, and also waltzes, nocturnes and études.", f"{BRIT}, “Frédéric Chopin”; {GROVE}, “Chopin, Fryderyk Franciszek”")],
         works=["Minute Waltz", "Nocturne in E-flat major, Op. 9 No. 2", "Fantaisie-Impromptu", "“Revolutionary” Étude", "“Heroic” Polonaise"],
         listen="Flowing, singing melodies in the right hand, and a beat that bends a little (called rubato).",
         listen_src=f"{BRIT}, “Frédéric Chopin” and “Rubato”", tags=[]),
    dict(key="clara", first="Clara", last="Schumann", born=1819, died=1896, approx=False, country="Germany", home="Germany",
         eras=["Romantic"], era_label="Romantic era", short="Concert pianist for over 60 years",
         facts=[("Clara Schumann was born Clara Wieck in Leipzig, Germany, in 1819. She was a child prodigy who played in public as a young girl.", f"{BRIT}, “Clara Schumann”; {GROVE}, “Schumann, Clara”"),
                ("She married the composer Robert Schumann in 1840. She raised eight children and kept on performing and composing.", f"{BRIT}, “Clara Schumann”"),
                ("Her career as a concert pianist lasted more than 60 years. She wrote her Piano Concerto as a teenager.", f"{GROVE}, “Schumann, Clara”; {BRIT}, “Clara Schumann”")],
         works=["Piano Concerto in A minor", "Piano Trio in G minor", "Three Romances for Violin and Piano", "Variations on a Theme by Robert Schumann"],
         listen="Warm, singing piano melodies, and in her concerto, a piano that trades phrases with the orchestra.",
         listen_src=f"{GROVE}, “Schumann, Clara” (works)", tags=[]),
    dict(key="tchaikovsky", first="Pyotr Ilyich", last="Tchaikovsky", born=1840, died=1893, approx=False, country="Russia", home="Russia",
         eras=["Romantic"], era_label="Romantic era", short="Wrote Swan Lake and The Nutcracker",
         facts=[("Tchaikovsky was born in Votkinsk, Russia, in 1840. He studied law and worked as a government clerk before he chose music.", f"{BRIT}, “Pyotr Ilyich Tchaikovsky”"),
                ("He wrote three famous ballets: Swan Lake, The Sleeping Beauty and The Nutcracker.", f"{BRIT}, “Pyotr Ilyich Tchaikovsky”; {GROVE}, “Tchaikovsky, Pyotr Il’yich”"),
                ("The score of his 1812 Overture calls for real cannon fire.", f"{BRIT}, “1812 Overture”")],
         works=["Swan Lake", "The Nutcracker", "The Sleeping Beauty", "1812 Overture", "Romeo and Juliet", "Symphony No. 6 “Pathétique”"],
         listen="Big, sweeping melodies and dance rhythms, with the whole orchestra joining in.",
         listen_src=f"{BRIT}, “Pyotr Ilyich Tchaikovsky” (melody, ballet music)", tags=[]),
    dict(key="dvorak", first="Antonin", last="Dvorak", born=1841, died=1904, approx=False, country="Bohemia (now Czech Republic)", home="Bohemia and the USA",
         eras=["Romantic"], era_label="Romantic era", short="Wrote the New World Symphony",
         facts=[("Dvorak was born in a village in Bohemia, now part of the Czech Republic, in 1841. He played viola in an orchestra before he became a full-time composer.", f"{BRIT}, “Antonín Dvořák”; {GROVE}, “Dvořák, Antonín”"),
                ("From 1892 to 1895 he led a music school in New York City, the National Conservatory of Music of America.", f"{BRIT}, “Antonín Dvořák”"),
                ("He wrote Symphony No. 9, “From the New World,” while he lived in the USA. It was first played at Carnegie Hall in New York in 1893.", f"{BRIT}, “Symphony No. 9 (Dvořák)”; {GROVE}, “Dvořák, Antonín”")],
         works=["Symphony No. 9 “From the New World”", "Slavonic Dances", "Humoresque No. 7", "Cello Concerto in B minor", "String Quartet No. 12 “American”"],
         listen="Folk-dance rhythms, and a slow, haunting English horn tune in the “New World” Symphony.",
         listen_src=f"{BRIT}, “Symphony No. 9 (Dvořák)” (English horn theme in the slow movement)", tags=[]),
    dict(key="joplin", first="Scott", last="Joplin", born=1868, died=1917, approx=True, country="United States", home="United States",
         eras=["Early 1900s"], era_label="Ragtime, early 1900s", short="Wrote the Maple Leaf Rag and The Entertainer",
         facts=[("Joplin grew up in Texarkana, Texas. His birth year is not certain, but it was about 1868.", f"{BRIT}, “Scott Joplin”; Library of Congress, Scott Joplin biography"),
                ("His Maple Leaf Rag was published in 1899 and became a best-selling piece of sheet music. The Entertainer came out in 1902.", f"{BRIT}, “Scott Joplin”; {GROVE}, “Joplin, Scott”"),
                ("He also wrote an opera, Treemonisha. In 1976 he received a special Pulitzer Prize citation for his contribution to American music.", f"{BRIT}, “Scott Joplin”; Pulitzer Prizes, 1976 Special Citations")],
         works=["Maple Leaf Rag", "The Entertainer", "Treemonisha", "Elite Syncopations"],
         listen="Syncopation: the tune lands between the beats while the left hand keeps a steady oom-pah.",
         listen_src=f"{BRIT}, “Ragtime” (syncopated melody over a steady bass)", tags=[]),
]
for _c in C:
    _c["name"] = f'{_c["first"]} {_c["last"]}'
C.sort(key=lambda c: (c["born"], c["died"]))          # poster order is computed from the dates
CK = {c["key"]: c for c in C}
NPOST = len(C)
NQ = 10


def years(c):
    return f'{"c. " if c["approx"] else ""}{c["born"]} – {c["died"]}'


def years_short(c):
    return f'{"c. " if c["approx"] else ""}{c["born"]}–{c["died"]}'


def pct(y):
    return (y - AX0) / (AX1 - AX0) * 100


def overlaps(c, era):
    _, s, e = ERA[era]
    return c["born"] <= e and c["died"] >= s


def alive_in(y):
    return [c for c in C if c["born"] <= y <= c["died"]]


# ------------------------------------------------------------------ quiz (everything computed from C)
LET = "ABCD"
rng = random.Random(1203)


def shuffled(items, avoid_first=None):
    for _ in range(50):
        x = list(items)
        rng.shuffle(x)
        if avoid_first is None or x != avoid_first:
            return x
    return x


def mc(n, text, keys, pred, label=None, fmt=None):
    """keys: the four option keys (or values). pred(key) says whether an option is right; exactly one must be."""
    opts = shuffled(keys)
    good = [o for o in opts if pred(o)]
    assert len(good) == 1, (n, good)
    return dict(n=n, type="mc", text=text, opts=opts, answer=LET[opts.index(good[0])], fmt=fmt or (lambda o: CK[o]["last"]))


def build_quiz():
    qs = []
    qs.append(mc(1, "Which composer was born first?", ["mozart", "schubert", "chopin", "dvorak"],
                 lambda k: CK[k]["born"] == min(CK[x]["born"] for x in ["mozart", "schubert", "chopin", "dvorak"])))
    grp = ["haydn", "mozart", "schubert", "chopin"]
    qs.append(mc(2, "Use the years on the posters. Which of these composers lived the longest?", grp,
                 lambda k: CK[k]["died"] - CK[k]["born"] == max(CK[x]["died"] - CK[x]["born"] for x in grp)))
    qs.append(mc(3, "Who wrote The Four Seasons?", ["vivaldi", "handel", "haydn", "schubert"], lambda k: "The Four Seasons" in CK[k]["works"]))
    qs.append(mc(4, "Who wrote The Nutcracker?", ["tchaikovsky", "dvorak", "chopin", "mozart"], lambda k: "The Nutcracker" in CK[k]["works"]))
    qs.append(mc(5, "Which composer kept writing music after losing his hearing?", ["beethoven", "schubert", "handel", "chopin"],
                 lambda k: "hearing_loss" in CK[k]["tags"]))
    pairs = [("bach", "handel"), ("haydn", "mozart"), ("mozart", "beethoven"), ("chopin", "clara")]
    qs.append(mc(6, "Two of these composers were born in the same year. Which pair?", [f"{a}+{b}" for a, b in pairs],
                 lambda p: CK[p.split("+")[0]]["born"] == CK[p.split("+")[1]]["born"],
                 fmt=lambda p: " and ".join((CK[x]["first"] + " " + CK[x]["last"]) if x == "clara" else CK[x]["last"] for x in p.split("+"))))
    gap = CK["beethoven"]["born"] - CK["mozart"]["born"]
    qs.append(mc(7, "Mozart was born in 1756 and Beethoven in 1770. How many years apart were their births?", [str(gap - 4), str(gap - 2), str(gap), str(gap + 2)],
                 lambda v: int(v) == gap, fmt=lambda v: f"{v} years"))
    order_keys = ["chopin", "bach", "tchaikovsky", "mozart"]
    expected = sorted(order_keys, key=lambda k: CK[k]["born"])
    shown = shuffled(order_keys, avoid_first=expected)
    qs.append(dict(n=8, type="order", text="Write 1 to 4 to put these composers in order of birth. 1 is the oldest.", items=shown,
                   answer={k: expected.index(k) + 1 for k in order_keys}))
    m_era = ["handel", "haydn", "chopin", "joplin"]
    eras_shown = shuffled([CK[k]["eras"][-1] if k != "beethoven" else "Classical" for k in m_era])
    qs.append(dict(n=9, type="match_era", text="Match each composer to the era he or she is known for. Write the letter.", items=m_era, options=eras_shown,
                   answer={k: LET[eras_shown.index(CK[k]["eras"][-1])] for k in m_era}))
    m_c = ["vivaldi", "mozart", "chopin", "tchaikovsky"]
    ctry = {k: CK[k]["country"].split(" (")[0] for k in m_c}
    c_shown = shuffled(list(ctry.values()))
    qs.append(dict(n=10, type="match_country", text="Match each composer to the country where he was born. Write the letter.", items=m_c, options=c_shown,
                   answer={k: LET[c_shown.index(ctry[k])] for k in m_c}))
    return qs


QUIZ = build_quiz()
QUIZ_POINTS = sum(len(q["items"]) if q["type"].startswith("match") else 1 for q in QUIZ)


def key_line(q):
    if q["type"] == "mc":
        i = LET.index(q["answer"])
        val = q["opts"][i]
        txt = q["fmt"](val)
        if q["n"] == 1:
            why = "born " + ", ".join(f'{CK[o]["last"]} {CK[o]["born"]}' for o in sorted(q["opts"], key=lambda k: CK[k]["born"]))
        elif q["n"] == 2:
            why = "lived " + ", ".join(f'{CK[o]["last"]} {CK[o]["died"] - CK[o]["born"]} years' for o in sorted(q["opts"], key=lambda k: CK[k]["born"]))
        elif q["n"] == 6:
            a, b = val.split("+")
            why = f'both born in {CK[a]["born"]}'
        elif q["n"] == 7:
            why = f'{CK["beethoven"]["born"]} − {CK["mozart"]["born"]} = {val}'
        else:
            why = {3: "poster 1", 4: "poster 11", 5: "poster 6"}.get(q["n"], "")
            why = ""
        return f'{q["answer"]}. {txt}', why
    if q["type"] == "order":
        ordered = sorted(q["items"], key=lambda k: q["answer"][k])
        return "", "1 " + ", ".join(f'{q["answer"][k]} = {CK[k]["last"]} ({CK[k]["born"]})' for k in ordered)
    return "", ""


# ------------------------------------------------------------------ pages and numbering
PLAN = ["cover", "teacher"] + [f"poster{i}" for i in range(1, NPOST + 1)] + ["timeline", "ref", "quiz1", "quiz2", "key", "thanks", "terms"]
PAGEOF = {k: i + 1 for i, k in enumerate(PLAN)}
TOTAL_PAGES = len(PLAN)
PAGE_NAMES = {"cover": "Cover", "teacher": "Teacher Notes", "timeline": "Timeline Poster", "ref": "Student Reference Sheet",
              "quiz1": "Quiz, Page 1 of 2", "quiz2": "Quiz, Page 2 of 2", "key": "Quiz Answer Key", "thanks": "Thank You and Please Rate", "terms": "Terms of Use"}
for _i, _c in enumerate(C, 1):
    PAGE_NAMES[f"poster{_i}"] = f'Poster {_i}: {_c["last"]}'
SHOT_PAGES = {k: v for k, v in PAGEOF.items() if k != "cover"}
PREVIEW_ORDER = ["poster5", "timeline", "ref", "key"]     # Mozart, the timeline, the reference sheet, the answer key


def R(kind, cap=False):
    return f'<span data-ref="{kind}" data-n="{PAGEOF[kind]}">{"Page" if cap else "page"} {PAGEOF[kind]}</span>'


def RR(k1, k2, cap=False):
    return f'<span data-ref="{k1}" data-n="{PAGEOF[k1]}" data-ref2="{k2}" data-n2="{PAGEOF[k2]}">{"Pages" if cap else "pages"} {PAGEOF[k1]}–{PAGEOF[k2]}</span>'


# ------------------------------------------------------------------ css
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
.tag { text-align: right; flex: 0 0 auto; margin-left: 12pt; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag.key .lv { background: ACCENT; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.name { display: flex; gap: 14pt; font-size: 12pt; margin: 9pt 0 7pt; align-items: flex-end; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.s { flex: 0 0 1.3in; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; margin-top: auto; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.fill { flex: 1; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13pt; margin: 9pt 0 3pt; letter-spacing: .02em; }
.doc p, .doc li { font-size: 10.6pt; line-height: 1.33; margin: 0 0 4pt; text-wrap: pretty; }
.doc ul, .doc ol { margin: 0 0 3pt; padding-left: 16pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 8pt; padding-bottom: 6pt; }
.doc .cols { display: flex; gap: 20pt; }
.page.tp p, .page.tp li { font-size: 12pt; line-height: 1.38; }
.page.tp h2 { font-size: 14.5pt; margin-top: 12pt; }
.doc .cols > div { flex: 1; min-width: 0; }
.small { font-size: 9.5pt !important; color: #333; }
/* composer posters */
.poster { padding: 0.42in 0.6in 0.38in; text-align: center; }
.poster .pk { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; letter-spacing: .26em; font-size: 11.5pt; }
.poster .first { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; letter-spacing: .24em; font-size: 22pt; margin-top: 10pt; }
.poster .last { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; line-height: 1.05; letter-spacing: .005em; white-space: nowrap; }
.poster .yrs { font-family: 'Oswald'; font-weight: 700; font-size: 42pt; line-height: 1.1; border-top: 3pt solid #000; border-bottom: 3pt solid ACCENT; padding: 2pt 0 4pt; margin-top: 8pt; }
.poster .chips { display: flex; gap: 9pt; justify-content: center; margin-top: 11pt; }
.poster .chip { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; letter-spacing: .06em; font-size: 14pt; padding: 3pt 12pt 4pt; border-radius: 5pt; background: #000; color: #fff; }
.poster .chip.era { background: TINT; color: #000; border: 1.4pt solid #000; }
.poster .sec { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .12em; font-size: 12pt; text-align: left; margin: 10pt 0 4pt; display: flex; justify-content: space-between; align-items: baseline; }
.poster .sec i { font-style: normal; color: ACCENT; }
.poster .fact { display: flex; gap: 11pt; align-items: center; text-align: left; border: 1.4pt solid #000; border-radius: 8pt; padding: 4pt 12pt 4pt 9pt; margin-bottom: 5pt; }
.poster .fact b { flex: 0 0 25pt; height: 25pt; border-radius: 50%; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; display: flex; align-items: center; justify-content: center; padding-top: 1pt; }
.poster .fact p { margin: 0; font-size: 14.5pt; line-height: 1.22; font-weight: 600; }
.poster .two { display: flex; gap: 12pt; text-align: left; align-items: stretch; margin-top: 4pt; }
.poster .works { flex: 0 0 54%; border: 1.4pt solid #000; border-radius: 8pt; padding: 7pt 12pt 6pt; }
.poster .works h3, .poster .listen h3 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .1em; font-size: 11.5pt; margin: 0 0 3pt; }
.poster .works ul { margin: 0; padding-left: 14pt; }
.poster .works li { font-size: 12pt; line-height: 1.25; font-weight: 600; margin: 0 0 1pt; }
.poster .listen { flex: 1; background: #000; color: #fff; border-radius: 8pt; padding: 7pt 12pt 8pt; }
.poster .listen h3 { color: #fff; }
.poster .listen p { margin: 0; font-size: 13pt; line-height: 1.27; font-weight: 600; }
.poster .eras { display: flex; gap: 6pt; margin-top: 4pt; }
.poster .es { flex: 1; border: 1.4pt solid #000; border-radius: 6pt; padding: 3pt 2pt 3pt; text-align: center; font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 11pt; letter-spacing: .03em; line-height: 1.15; }
.poster .es small { display: block; font-weight: 300; font-size: 9.5pt; text-transform: none; letter-spacing: 0; }
.poster .es.on { background: ACCENT; color: #fff; }
.trk { position: relative; height: 0.5in; margin: 3pt 0 0; }
.trk .base { position: absolute; left: 0; right: 0; top: 22pt; height: 2pt; background: #bbb; }
.trk .tk { position: absolute; top: 28pt; transform: translateX(-50%); font-family: 'Oswald'; font-weight: 300; font-size: 9.5pt; }
.trk .tkm { position: absolute; top: 18pt; width: 1pt; height: 10pt; background: #777; }
.trk .lb { position: absolute; top: 15pt; height: 12pt; background: #000; border-radius: 6pt; }
.trk .lt { position: absolute; top: 0; font-family: 'Oswald'; font-weight: 700; font-size: 11.5pt; white-space: nowrap; line-height: 1; }
.eranote { font-size: 9pt; color: #333; text-align: right; margin-top: 2pt; }
/* timeline poster */
.tlp { display: flex; flex-direction: column; flex: 1; padding-bottom: 12pt; }
.tlp .plot { position: relative; margin-left: 2.15in; flex: 1; margin-top: 4pt; }
.tlp .eh { position: absolute; top: 0; height: 24pt; display: flex; align-items: center; justify-content: center; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 11pt; letter-spacing: .05em; border-bottom: 2pt solid #000; }
.tlp .col { position: absolute; top: 24pt; bottom: 0; }
.tlp .row { position: absolute; left: -2.15in; right: 0; display: flex; align-items: center; }
.tlp .row .nm { width: 2.15in; flex: 0 0 2.15in; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12.5pt; line-height: 1.05; text-align: right; padding-right: 9pt; }
.tlp .row .nm small { display: block; font-weight: 300; text-transform: none; font-size: 9.5pt; letter-spacing: 0; }
.tlp .row .area { position: relative; flex: 1; height: 100%; }
.tlp .bar { position: absolute; top: 50%; margin-top: -8pt; height: 16pt; background: #000; border-radius: 8pt; }
.tlp .yl { position: absolute; top: 50%; margin-top: -8pt; line-height: 16pt; font-family: 'Oswald'; font-weight: 500; font-size: 11pt; white-space: nowrap; }
.tlp .gl { position: absolute; top: 24pt; bottom: 0; width: 0; border-left: 2pt dashed ACCENT; }
.tlp .gtx { position: absolute; bottom: 3pt; transform: translateX(-50%); background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 11pt; padding: 1pt 7pt 2pt; border-radius: 4pt; white-space: nowrap; }
.tlp .axis { position: relative; height: 18pt; margin-left: 2.15in; border-top: 1.4pt solid #000; }
.tlp .axis span { position: absolute; top: 3pt; transform: translateX(-50%); font-family: 'Oswald'; font-weight: 500; font-size: 10.5pt; }
.tlcap { font-size: 12pt; margin-top: 6pt; text-align: center; font-weight: 600; }
/* reference sheet and quiz */
table.rt { border-collapse: collapse; width: 100%; table-layout: fixed; margin: 3pt 0 6pt; }
table.rt th, table.rt td { border: 1pt solid #000; padding: 2pt 6pt; text-align: left; vertical-align: middle; font-size: 10.6pt; line-height: 1.15; }
table.rt th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 10pt; background: #000; color: #fff; letter-spacing: .04em; }
table.rt td.tm { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12.5pt; letter-spacing: .02em; }
table.rt tr { height: 0.56in; }
table.rt tr.hd { height: 0.3in; }
.q { border: 1.3pt solid #000; border-radius: 7pt; padding: 6pt 12pt 8pt; margin-bottom: 8pt; }
.q .qh { font-size: 12.5pt; line-height: 1.3; font-weight: 600; margin-bottom: 4pt; display: flex; gap: 8pt; align-items: baseline; }
.q .qh i { font-style: normal; font-family: 'Oswald'; font-weight: 700; color: ACCENT; font-size: 15pt; flex: 0 0 auto; }
.q .qh .pt1 { font-family: 'Oswald'; font-weight: 300; font-size: 10.5pt; margin-left: auto; flex: 0 0 auto; }
.q .opgrid { display: grid; grid-template-columns: 1fr 1fr; gap: 3pt 12pt; margin-left: 14pt; }
.q .op { display: flex; gap: 8pt; align-items: baseline; font-size: 12.5pt; }
.q .op b { flex: 0 0 16pt; font-family: 'Oswald'; font-weight: 700; }
.q .items { display: grid; grid-template-columns: 1fr 1fr; gap: 6pt 26pt; margin-left: 14pt; }
.q .it { display: flex; align-items: flex-end; gap: 8pt; font-size: 12.5pt; }
.q .it .bk { flex: 0 0 0.5in; border-bottom: 1pt solid #000; height: 17pt; }
.q .it .wd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12.5pt; }
.q .lt { display: flex; flex-wrap: wrap; gap: 3pt 18pt; margin: 6pt 0 0 14pt; font-size: 12.5pt; }
.q .lt span b { font-family: 'Oswald'; font-weight: 700; margin-right: 6pt; }
.kq { border: 1.3pt solid #000; border-radius: 7pt; padding: 5pt 12pt 6pt; margin-bottom: 6pt; }
.kq .kh { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12.5pt; letter-spacing: .02em; margin-bottom: 2pt; }
.kq .kh i { font-style: normal; color: ACCENT; }
.kq p { margin: 1pt 0 0; font-size: 11.5pt; line-height: 1.3; }
.kq .ok { background: TINT; border-radius: 4pt; padding: 0 5pt; font-weight: 700; }
.cover { align-items: center; justify-content: space-between; padding: 0.55in 0.6in 0.5in; }
.store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.cpanel { align-self: stretch; margin: 0 -0.6in; background: ACCENT; border-top: 2.5pt solid #000; border-bottom: 2.5pt solid #000; padding: 22pt 0.6in 24pt; }
.cgrid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 9pt; }
.cchip { background: #000; color: #fff; border-radius: 8pt; text-align: center; padding: 8pt 4pt 8pt; }
.cchip b { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 21pt; line-height: 1.1; letter-spacing: .02em; }
.cchip span { font-family: 'Oswald'; font-weight: 300; font-size: 12pt; }
.ctitle { text-align: center; }
.ctitle .a { font-family: 'Oswald'; font-weight: 700; font-size: 30pt; line-height: 1; letter-spacing: .02em; }
.ctitle .b { font-family: 'Oswald'; font-weight: 700; white-space: nowrap; font-size: 64pt; line-height: .95; letter-spacing: .01em; }
.ctitle .c { font-family: 'Oswald'; font-weight: 300; font-size: 17pt; margin-top: 8pt; }
.cband { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 14pt; letter-spacing: .08em; text-transform: uppercase; padding: 8pt 0 9pt; border-radius: 4pt; }
.cband em { font-style: normal; color: #F08AA4; }
""".replace("ACCENT", ACCENT).replace("TINT", TINT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title><style>{font_css()}{CSS}</style></head><body>{"".join(pages)}</body></html>')


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"


def foot(right):
    return f'<div class="foot"><span>{COPY}</span><span>{right}</span></div>'


def page(kind, inner, wm=False, cls="", right=None):
    n = PAGEOF[kind]
    w = '<div class="wm">PREVIEW</div>' if wm else ""
    return (f'<section class="page {cls}" data-page="{n}" data-kind="{kind}" data-name="{escape(PAGE_NAMES[kind])}">{w}{inner}{foot(right or f"Page {n}")}</section>')


def top(title, sub, tag, tagline, cls=""):
    return (f'<div class="top blk"><div class="h t">{title}<small>{sub}</small></div><div class="tag {cls}"><div class="lv">{tag}</div><div class="ln">{tagline}</div></div></div>')


def namebar():
    return '<div class="name blk">Name<span></span>Date<span class="s"></span></div>'


# ------------------------------------------------------------------ posters
def lifespan_track(c):
    ticks = "".join(f'<i class="tkm" style="left:{pct(t):.3f}%"></i><span class="tk" style="left:{pct(t):.3f}%">{t}</span>' for t in TICKS)
    left, width = pct(c["born"]), pct(c["died"]) - pct(c["born"])
    if pct(c["died"]) > 80:
        lab = f'<span class="lt" style="right:{100 - pct(c["died"]):.3f}%">{years_short(c)}</span>'
    else:
        lab = f'<span class="lt" style="left:{left:.3f}%">{years_short(c)}</span>'
    return (f'<div class="trk blk" data-ax0="{AX0}" data-ax1="{AX1}"><div class="base"></div>{ticks}'
            f'<div class="lb" data-b="{c["born"]}" data-d="{c["died"]}" style="left:{left:.3f}%;width:{width:.3f}%"></div>{lab}</div>')


def poster_page(i, wm=False):
    c = C[i - 1]
    n = len(c["last"])
    size = 108 if n <= 7 else 96 if n <= 9 else 86
    facts = "".join(f'<div class="fact blk" data-fact="{j}"><b>{j}</b><p>{escape(t)}</p></div>' for j, (t, _) in enumerate(c["facts"], 1))
    works = "".join(f"<li>{escape(w)}</li>" for w in c["works"])
    eras = "".join(f'<div class="es{" on" if e in c["eras"] else ""}" data-era="{e}">{e}<small>{s}–{en}</small></div>' for e, s, en in ERAS)
    inner = (f'<div class="pk blk">Composer Poster {i} of {NPOST}</div>'
             f'<div class="first blk">{escape(c["first"])}</div>'
             f'<div class="last blk" style="font-size:{size}pt">{escape(c["last"])}</div>'
             f'<div class="yrs blk" data-born="{c["born"]}" data-died="{c["died"]}">{years(c)}</div>'
             f'<div class="chips blk"><span class="chip">{escape(c["country"])}</span><span class="chip era">{escape(c["era_label"])}</span></div>'
             f'<div class="sec blk">Three things to know</div>{facts}'
             f'<div class="two blk"><div class="works"><h3>Famous works</h3><ul>{works}</ul></div>'
             f'<div class="listen"><h3>Listen for</h3><p>{escape(c["listen"])}</p></div></div>'
             f'<div class="sec blk"><span>Era and timeline</span><span style="font-family:Source Sans 3;font-weight:400;text-transform:none;letter-spacing:0;font-size:9pt;color:#333">Era dates are approximate.</span></div><div class="eras blk">{eras}</div>{lifespan_track(c)}')
    return page(f"poster{i}", f'<div data-composer="{c["key"]}" style="display:flex;flex-direction:column;flex:1;justify-content:space-between;padding-bottom:16pt">{inner}</div>', wm, "poster")


def timeline_page(wm=False):
    rowh = 0.57
    n = len(C)
    cols = "".join(f'<div class="col" style="left:{pct(max(s, AX0)):.3f}%;width:{pct(min(e, AX1)) - pct(max(s, AX0)):.3f}%;background:{TINT if k % 2 == 0 else "#fff"}"></div>'
                   for k, (_, s, e) in enumerate(ERAS))
    heads = "".join(f'<div class="eh" style="left:{pct(max(s, AX0)):.3f}%;width:{pct(min(e, AX1)) - pct(max(s, AX0)):.3f}%">{"1900s" if nm == "Early 1900s" else nm}</div>' for nm, s, e in ERAS)
    rows = ""
    for k, c in enumerate(C):
        l, w = pct(c["born"]), pct(c["died"]) - pct(c["born"])
        txt = years_short(c)
        if pct(c["died"]) > 82:
            yl = f'<span class="yl" style="right:{100 - l + 1:.3f}%">{txt}</span>'
        else:
            yl = f'<span class="yl" style="left:{pct(c["died"]) + 1:.3f}%">{txt}</span>'
        rows += (f'<div class="row" data-row="{c["key"]}" style="top:calc(24pt + {k * rowh:.3f}in);height:{rowh}in"><div class="nm">{escape(c["name"])}<small>{escape(c["country"])}</small></div>'
                 f'<div class="area"><div class="bar" data-b="{c["born"]}" data-d="{c["died"]}" style="left:{l:.3f}%;width:{w:.3f}%"></div>{yl}</div></div>')
    g = alive_in(1800)
    gl = f'<div class="gl" style="left:{pct(1800):.3f}%"></div><div class="gtx" style="left:{pct(1800):.3f}%">1800</div>'
    axis = "".join(f'<span style="left:{pct(t):.3f}%">{t}</span>' for t in TICKS)
    names = ", ".join(c["last"] for c in g)
    inner = (top("Composer Timeline", f"All {NPOST} composers, oldest to newest", "TIMELINE", "poster") +
             f'<div class="tlp"><div class="plot blk" data-ax0="{AX0}" data-ax1="{AX1}">{cols}{heads}{gl}{rows}</div>'
             f'<div class="axis blk">{axis}</div>'
             f'<div class="tlcap blk" data-alive="1800" data-names="{",".join(c["key"] for c in g)}">Alive in 1800: {names}. Find the bars that cross the dashed line.</div></div>')
    return page("timeline", inner, wm, "")


# ------------------------------------------------------------------ reference sheet, quiz, key
def reference_page(wm=False):
    rows = ""
    for c in C:
        rows += (f'<tr data-refrow="{c["key"]}" data-born="{c["born"]}" data-died="{c["died"]}"><td class="tm">{escape(c["name"])}</td><td>{years_short(c)}</td>'
                 f'<td>{escape(c["country"])}</td><td>{escape(c["era_label"])}</td><td>{escape(c["short"])}</td></tr>')
    eras = " · ".join(f"<b>{e}</b> {s}–{en}" for e, s, en in ERAS)
    inner = (top("Composer Posters", "Student reference sheet", "REFERENCE", f"{NPOST} composers") + namebar() +
             f'<table class="rt blk"><colgroup><col style="width:22%"><col style="width:13%"><col style="width:17%"><col style="width:15%"><col style="width:33%"></colgroup>'
             f'<tr class="hd"><th>Composer</th><th>Years</th><th>Country</th><th>Era</th><th>One thing to remember</th></tr>{rows}</table>'
             f'<p class="blk" style="font-size:10.5pt;margin:2pt 0 0">Eras (approximate): {eras}.</p>'
             f'<p class="blk small" style="margin:2pt 0 0">Composers are listed from the one born first to the one born last. The posters are on {RR("poster1", f"poster{NPOST}")}.</p>')
    return page("ref", inner, wm, "")


def fmt_opt(q, o):
    return escape(q["fmt"](o))


def quiz_block(q):
    n = q["n"]
    if q["type"] == "mc":
        opts = "".join(f'<div class="op" data-opt="{LET[i]}" data-val="{o}"><b>{LET[i]}</b><span>{fmt_opt(q, o)}</span></div>' for i, o in enumerate(q["opts"]))
        body = f'<div class="opgrid">{opts}</div>'
        pts = "1 point"
    elif q["type"] == "order":
        its = "".join(f'<div class="it" data-item="{k}"><span class="bk"></span><span class="wd">{escape(CK[k]["last"])}</span></div>' for k in q["items"])
        body = f'<div class="items">{its}</div>'
        pts = "1 point"
    else:
        its = "".join(f'<div class="it" data-item="{k}"><span class="bk"></span><span class="wd">{escape(CK[k]["last"])}</span></div>' for k in q["items"])
        lt = "".join(f'<span data-letter="{LET[i]}" data-val="{escape(o)}"><b>{LET[i]}</b>{escape(o)}</span>' for i, o in enumerate(q["options"]))
        body = f'<div class="items">{its}</div><div class="lt">{lt}</div>'
        pts = f'{len(q["items"])} points'
    return (f'<div class="q blk" data-qn="{n}" data-qtype="{q["type"]}"><div class="qh"><i>{n}</i><span>{escape(q["text"])}</span><span class="pt1">{pts}</span></div>{body}</div>')


def quiz_page(which, wm=False):
    qs = [q for q in QUIZ if (q["n"] <= 6) == (which == 1)]
    kind = f"quiz{which}"
    inner = (top("Composer Posters", f"Quiz, page {which} of 2", "QUIZ", f"{NQ} questions · {QUIZ_POINTS} points") + namebar() +
             '<div class="blk small" style="margin:0 0 6pt">Use the posters, the timeline and the reference sheet to find each answer.</div>' + "".join(quiz_block(q) for q in qs))
    return page(kind, inner, wm, "")


def key_page(wm=False):
    out = ""
    for q in QUIZ:
        n = q["n"]
        if q["type"] == "mc":
            a, why = key_line(q)
            body = f'<p>Answer: <span class="ok" data-answer="{q["answer"]}">{escape(a)}</span>{(" — " + escape(why)) if why else ""}</p>'
            attrs = f'data-keyq="{n}" data-answer="{q["answer"]}"'
        elif q["type"] == "order":
            ordered = sorted(q["items"], key=lambda k: q["answer"][k])
            body = "<p>" + "; ".join(f'<span data-keyitem="{k}" data-answer="{q["answer"][k]}">{escape(CK[k]["last"])} = {q["answer"][k]} ({CK[k]["born"]})</span>' for k in q["items"]) + "</p>" + \
                   f'<p>Oldest to newest: {", ".join(CK[k]["last"] for k in ordered)}.</p>'
            attrs = f'data-keyq="{n}" data-answer="" data-seq="{",".join(ordered)}"'
        else:
            letters = {LET[i]: o for i, o in enumerate(q["options"])}
            body = "<p>" + "; ".join(f'<span data-keyitem="{k}" data-answer="{q["answer"][k]}">{escape(CK[k]["last"])} = <span class="ok">{q["answer"][k]}</span> ({escape(letters[q["answer"][k]])})</span>' for k in q["items"]) + "</p>"
            attrs = f'data-keyq="{n}" data-answer=""'
        out += f'<div class="kq blk" {attrs}><div class="kh"><i>{n}</i> · {q["type"].replace("match_", "match ").replace("mc", "multiple choice")}</div>{body}</div>'
    inner = (top("Composer Posters", "Quiz answer key", "ANSWER KEY", f"{QUIZ_POINTS} points in all", "key") + out)
    return page("key", inner, wm, "")


# ------------------------------------------------------------------ teacher notes, thanks, terms
def teacher_page(wm=False):
    inner = (f'<div class="rule"><h1>Teacher Notes</h1><div class="l" style="font-size:13pt">{TITLE}: {NPOST} printable posters, a timeline, a student reference sheet and a quiz</div></div>'
             f'<div class="cols"><div>'
             f'<h2>What is inside</h2><p>{RR("poster1", f"poster{NPOST}", True)} hold {NPOST} posters, one composer per page, ordered by birth year from Vivaldi (1678) to Joplin (about 1868). '
             f'Each poster gives the name, years, country, era, three facts, famous works (titles only), a “listen for” line and a timeline strip. '
             f'The timeline poster is on {R("timeline")}, the reference sheet on {R("ref")}, the {NQ}-question quiz on {RR("quiz1", "quiz2")} and the key on {R("key")}.</p>'
             f'<h2>How to print and display</h2><ul><li>Print each poster on one US Letter page. Print in color if you can, but the posters read well in black and white.</li>'
             f'<li>Hang the posters in a row in page order so the timeline is part of the wall.</li>'
             f'<li>Or hang one or two at a time and swap them as you study each composer.</li>'
             f'<li>There are no portraits on purpose. Students focus on the dates, facts and music.</li></ul>'
             f'<h2>A note on dates and eras</h2><p>Era dates are approximate, and composers’ lives overlap them. Beethoven is shown as Classical to Romantic. Joplin’s birth year is not certain, so the poster says “c. 1868.” '
             f'Dvorak’s name is printed without the accent mark on the r so it prints cleanly in every font; his name is spelled Dvořák in Czech.</p>'
             f'</div><div>'
             f'<h2>Ideas for using the posters</h2><ul>'
             f'<li><b>Composer of the week.</b> Post one poster. Students read the facts aloud and add a sticky note with one new thing they learned.</li>'
             f'<li><b>Listen-for journal.</b> Play a recording of one of the famous works from your own library or school music service. Students write what they heard that matches the “listen for” line. No audio is included.</li>'
             f'<li><b>Mystery composer.</b> Cover the name. Read the three facts one at a time. Students guess after each one.</li>'
             f'<li><b>Who was alive?</b> On the timeline poster, find composers who were alive in 1800, or who could have met. (Bach and Handel were born in the same year but never met.)</li>'
             f'<li><b>Compare two.</b> Pick two posters, such as Mozart and Haydn, and list what the composers had in common.</li>'
             f'<li><b>Era sort.</b> Students group the posters under Baroque, Classical, Romantic and Early 1900s.</li></ul>'
             f'<h2>Grades 3 to 5</h2><ul><li>Use the posters orally. Read the facts together and find each birth year on the timeline.</li>'
             f'<li>Give the quiz in small groups, and read each question aloud.</li></ul>'
             f'<h2>Grades 6 to 8</h2><ul><li>Have students compare two composers in a paragraph, using the timeline to explain who influenced whom.</li>'
             f'<li>Use the quiz as an assessment. Score it out of {QUIZ_POINTS} points with the key on {R("key")}.</li></ul>'
             f'</div></div><div class="fill"></div>')
    return page("teacher", inner, wm, "doc tp")


def thanks_page(wm=False):
    inner = (f'<div class="rule"><h1>Thank You!</h1><div class="l" style="font-size:14pt">Please rate this resource</div></div>'
             f'<p>Thank you for choosing {TITLE}. I hope your students enjoy getting to know these {NPOST} composers.</p>'
             f'<h2>Please leave a rating</h2><p>Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.</p>'
             f'<ol><li>Open My Purchases on Teachers Pay Teachers.</li><li>Find this resource and choose Leave a Rating.</li>'
             f'<li>Choose your stars and add a sentence about how it went with your students.</li></ol>'
             f'<h2>Where to go next</h2><ul><li>Rotate in a new poster each week as a composer of the week.</li>'
             f'<li>Use the timeline poster on {R("timeline")} to review all {NPOST} composers in one look.</li>'
             f'<li>Give the quiz on {RR("quiz1", "quiz2")} again at the end of the unit, with the key on {R("key")}.</li></ul>'
             f'<h2>More from {BRAND}</h2><p>Follow the {BRAND} store for new music resources every week.</p>'
             f'<h2>Something not right?</h2><p>Use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. If something looks wrong, let me know there and I will fix it.</p>'
             f'<div class="fill"></div>')
    return page("thanks", inner, wm, "doc")


def terms_page(wm=False):
    inner = (f'<div class="rule"><h1>Terms of Use</h1><div class="l" style="font-size:13pt">License and credits</div></div>'
             f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use this resource with their own students.</p>'
             f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
             f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
             f'<li>Use the pages with your own students when you have a substitute teacher.</li></ul>'
             f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. Additional licenses are available on Teachers Pay Teachers.</li>'
             f'<li>Post any part of it on a public website, shared drive or social media.</li>'
             f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
             f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. If something looks wrong, let me know there and I will fix it.</p>'
             f'<h2>Credits</h2><ul><li>Posters, timeline, reference sheet, quiz and key: original layouts and text, {BRAND} by {STORE}. The posters use no portraits or pictures.</li>'
             f'<li>Composer names, dates and facts come from standard music reference works. The composers’ music is in the public domain; no recordings or scores are included.</li>'
             f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
             f'<h2>What is in this file</h2><p>{R("cover", True)} cover, {R("teacher")} teacher notes, {RR("poster1", f"poster{NPOST}")} the {NPOST} posters, {R("timeline")} timeline poster, '
             f'{R("ref")} student reference sheet, {RR("quiz1", "quiz2")} quiz, {R("key")} answer key, {R("thanks")} thank-you page and {R("terms")} these terms: {TOTAL_PAGES} pages in all.</p>'
             f'<div class="fill"></div>')
    return page("terms", inner, wm, "doc")


SUBTITLE = f"{NPOST} printable posters, a timeline, a reference sheet and a quiz with key"


def cover_page():
    chips = "".join(f'<div class="cchip"><b>{escape(c["last"])}</b><span>{years_short(c)}</span></div>' for c in C)
    return (f'<section class="page cover" data-page="1" data-kind="cover" data-name="Cover"><div class="store">{BRAND}</div>'
            f'<div class="cpanel"><div class="cgrid">{chips}</div></div>'
            f'<div class="ctitle"><div class="a">{NPOST} PRINTABLE POSTERS · GRADES 3–8</div><div class="b">COMPOSER POSTERS</div><div class="c">{SUBTITLE}</div></div>'
            f'<div class="cband">{NPOST} composers <em>·</em> timeline <em>·</em> quiz and key <em>·</em> {TOTAL_PAGES} pages</div></section>')


def render_item(kind, wm=False):
    if kind == "cover":
        return cover_page()
    if kind == "teacher":
        return teacher_page(wm)
    if kind.startswith("poster"):
        return poster_page(int(kind[6:]), wm)
    return {"timeline": timeline_page, "ref": reference_page, "quiz1": lambda w: quiz_page(1, w), "quiz2": lambda w: quiz_page(2, w),
            "key": key_page, "thanks": thanks_page, "terms": terms_page}[kind](wm)


def all_pages(wm=False):
    return [render_item(k, wm) for k in PLAN]


# ------------------------------------------------------------------ square images
SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 30px; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; }
.sq .band em { font-style: normal; color: #F08AA4; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; overflow: hidden; }
.shot img { display: block; width: 100%; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 16px; line-height: 1.05; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 18px; margin-top: 2px; }
.rib { position: absolute; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .05em;
       padding: 8px 18px 9px; font-size: 30px; line-height: 1; z-index: 5; white-space: nowrap; }
.panel2 { position: relative; width: 1000px; background: ACCENT; border-top: 3px solid #000; border-bottom: 3px solid #000; display: flex; justify-content: center; align-items: center; gap: 36px; }
.chipg { display: grid; grid-template-columns: repeat(3, 190px); gap: 12px; }
.chipg div { background: #000; color: #fff; border-radius: 10px; text-align: center; padding: 8px 4px 9px; }
.chipg b { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 28px; line-height: 1.1; }
.chipg span { font-family: 'Oswald'; font-weight: 300; font-size: 19px; }
""".replace("ACCENT", ACCENT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{body}</body></html>')


def cover_square():
    chips = "".join(f'<div class="cchip2"><b>{escape(c["last"])}</b><span>{years_short(c)}</span></div>' for c in C)
    chips = "".join(f'<div><b>{escape(c["last"])}</b><span>{years_short(c)}</span></div>' for c in C)
    return sq_doc(
        f'<div class="sq" data-cover="1"><div class="store">{BRAND}</div>'
        f'<div class="panel2" style="margin-top:14px;height:470px">'
        f'<div class="shot" style="width:252px;transform:rotate(-3deg);margin-top:-6px"><img src="res-poster{[c["key"] for c in C].index("beethoven") + 1}.png"></div>'
        f'<div class="chipg">{chips}</div>'
        f'<div class="rib" data-rib="1" style="left:26px;bottom:-16px;transform:rotate(-2deg)">{NPOST} posters</div>'
        f'<div class="rib" data-rib="1" style="right:26px;bottom:-16px;transform:rotate(1.5deg)">Print and go</div></div>'
        f'<div class="hd" data-title="1" style="font-size:41px;margin-top:70px">{NPOST} printable posters · Grades 3–8</div>'
        f'<div class="hd" style="font-size:92px;margin-top:14px;white-space:nowrap">Composer Posters</div>'
        f'<div class="hd" style="font-size:52px;margin-top:8px;white-space:nowrap">Baroque · Classical · Romantic</div>'
        f'<div class="sub" style="font-size:28px;margin-top:12px">Dates, facts, famous works and a listen-for line on every poster</div>'
        f'<div class="band">{NPOST} composers <em>·</em> timeline <em>·</em> quiz and key <em>·</em> {TOTAL_PAGES} pages</div></div>')


def shots_html(items, w, gapx):
    return "".join(f'<div style="width:{w}px"><div class="shot"><img src="{src}"></div><div class="lbl" style="font-size:{ls}px;margin-top:12px">{lab}</div></div>' for src, lab, ls in items)


def square_pages():
    grid = [(f"shot-poster{i}.png", f'{escape(c["last"])}<span style="font-size:15px">{years_short(c)}</span>', 17) for i, c in enumerate(C, 1)]
    p1 = sq_doc(f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:62px;margin-top:20px">{NPOST} composers, {NPOST} posters</div>'
                f'<div class="sub" style="font-size:26px;margin-top:6px">Name, years, country, era, three facts, famous works and a listen-for line</div>'
                f'<div style="flex:1;display:flex;align-items:center;justify-content:center;padding-bottom:94px"><div style="display:flex;flex-wrap:wrap;gap:12px 26px;width:760px;justify-content:center">{shots_html(grid, 136, 26)}</div></div>'
                f'<div class="band">{NPOST} posters <em>·</em> grades 3–8 <em>·</em> print and go</div></div>')
    m = [c["key"] for c in C].index("mozart") + 1
    p2 = sq_doc(f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:66px;margin-top:20px">A poster and a timeline</div>'
                f'<div class="sub" style="font-size:27px;margin-top:6px">Every composer has a poster, plus one poster with all {NPOST}</div>'
                f'<div style="flex:1;display:flex;align-items:center;justify-content:center;padding-bottom:70px"><div style="display:flex;gap:56px;align-items:flex-start">'
                f'{shots_html([(f"shot-poster{m}.png", "Composer poster<span>Mozart, 1756–1791</span>", 24), ("shot-timeline.png", "Timeline poster<span>all composers, dates computed</span>", 24)], 380, 56)}</div></div>'
                f'<div class="band">{NPOST} composers <em>·</em> era strips <em>·</em> timeline</div></div>')
    steps = "".join(f'<div style="width:262px;text-align:center"><div style="width:46px;height:46px;border-radius:50%;background:#000;color:#fff;font-family:Oswald;font-weight:700;font-size:28px;line-height:48px;margin:0 auto 6px">{n}</div>'
                    f'<div class="lbl" style="margin-top:0;font-size:22px">{a}<span>{b}</span></div></div>' for n, (a, b) in enumerate([("Review", "Students use the reference sheet"), ("Quiz", f"{NQ} questions, {QUIZ_POINTS} points"), ("Score", "Check with the answer key")], 1))
    p3 = sq_doc(f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:62px;margin-top:20px">Reference sheet, quiz and key</div>'
                f'<div class="sub" style="font-size:27px;margin-top:6px">Review, check and score in minutes</div>'
                f'<div style="display:flex;justify-content:center;margin-top:46px"><div style="display:flex;gap:36px;align-items:flex-start">'
                f'{shots_html([("shot-ref.png", "Reference sheet<span>one page, all composers</span>", 22), ("shot-quiz1.png", f"{NQ}-question quiz<span>2 pages</span>", 22), ("shot-key.png", "Answer key<span>" + str(QUIZ_POINTS) + " points</span>", 22)], 280, 44)}</div></div>'
                f'<div style="display:flex;justify-content:center;gap:34px;margin-top:70px">{steps}</div>'
                f'<div class="band">{NQ} questions <em>·</em> {QUIZ_POINTS} points <em>·</em> {TOTAL_PAGES} pages</div></div>')
    return [p1, p2, p3]


# ------------------------------------------------------------------ listing files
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


def description():
    names = ", ".join(f'{c["name"]} ({years_short(c)})' for c in C)
    return f"""Need composer posters that are accurate, readable from the back of the room and ready to print? These {NPOST} printable composer posters give grades 3-8 one clear page per composer: name, years, country, era, three kid-friendly facts, famous works, a "listen for" line and an era timeline strip. There are no portraits, so the page stays about the dates, facts and music. A timeline poster puts all {NPOST} composers in one view, and a student reference sheet and a {NQ}-question quiz with an answer key let you check what students remember.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
• Cover (1 page)
• Teacher notes: how to print and display, use ideas, and tips for grades 3-5 and grades 6-8 (1 page)
• {NPOST} composer posters, one per page ({NPOST} pages): {names}
• Timeline poster of all {NPOST} composers, with the dates drawn to scale (1 page)
• Student reference sheet: name, years, country, era and one thing to remember (1 page)
• Quiz with {NQ} questions worth {QUIZ_POINTS} points: multiple choice, ordering and matching (2 pages)
• Quiz answer key (1 page)
• Thank-you and please-rate page (1 page)
• Terms of use (1 page)
Total: {TOTAL_PAGES} pages.

HOW TO USE
Print the posters and hang them in order for a timeline wall, or post one composer of the week. Play a recording from your own library to go with the "listen for" line (no audio is included). Finish with the reference sheet and the quiz. Facts are drawn from standard music reference works, and era dates are given as approximate.

• Grades 3-8: general music, band, orchestra and choir
• Print and go; prints well in black and white
• Evergreen: use it any time of the year
• No portraits, no copyrighted songs or characters

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.
"""


def upload_md():
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 120)

These fields follow the order of TpT's "Add a resource" form. Evergreen: no season, sell all year (strongest at the start of the school year and during music history units).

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
{description()}
```

## 3. Grades

4th, 5th, 6th, 7th (`4th-grade` ... `7th-grade` in tpt.json; TpT allows four, the product is written for grades 3 to 8).

## 4. Subjects and tags

- Subjects: {", ".join(SUBJECTS)}
- Tags: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Page count by section (totals {TOTAL_PAGES})

- Cover: 1
- Teacher notes: 1
- Composer posters: {NPOST}
- Timeline poster: 1
- Student reference sheet: 1
- Quiz: 2
- Quiz answer key: 1
- Thank-you and rating page: 1
- Terms of use: 1
- Total: {TOTAL_PAGES}

## 6. Standards (optional)

National Core Arts Standards, Music: MU:Re7.2 and MU:Cn11.0 (connecting music to its historical context), grades 3-8. Leave blank if unsure.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. The {TOTAL_PAGES}-page single sits inside the $4.50-6.50 classroom-single band.

## 8. Preview

Paid. Preview PDF: the Mozart poster, the timeline poster, the student reference sheet and the quiz answer key, all watermarked.

## 9. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Run `node tools/tpt.js publish tpt/120-composer-posters --dry-run` first to confirm the tags and the tax code.
- [ ] No "Part of the ... Bundle" line: no bundle exists. Add one only when it does.
- [ ] Open question for the owner: the name is printed "Dvorak" (no accent) because the house fonts lack the r-with-caron.
"""


def qa_md():
    out = ["# QA: 120 Composer Posters (facts and sources)", "",
           "Facts are listed with the reference work each one is taken from. Sources are named as encyclopedia or publisher entries; no URLs are given. "
           "Nothing on any poster is an anecdote or a contested claim. Era boundaries (Baroque 1600-1750, Classical 1750-1820, Romantic 1820-1900, early 1900s 1900-1920) "
           "are the usual approximate textbook ranges and are labelled approximate on every poster.", ""]
    for i, c in enumerate(C, 1):
        out += [f"## Poster {i}: {c['name']} ({years_short(c)})", "",
                f"- Dates: born {c['born']}{' (about; birth year is uncertain)' if c['approx'] else ''}, died {c['died']}. Source: {BRIT}, “{c['name']}”; {GROVE}." if not c['approx'] else
                f"- Dates: born about {c['born']} (the exact birth year is uncertain; scholars give a range around 1867-1868), died {c['died']}. Source: {BRIT}, “Scott Joplin”; {GROVE}, “Joplin, Scott”.",
                f"- Country and era: {c['country']}; {c['era_label']} (era strip highlights: {', '.join(c['eras'])}). Source: {BRIT}; {GROVE}."]
        for j, (t, s) in enumerate(c["facts"], 1):
            out.append(f"- Fact {j}: {t}  Source: {s}.")
        out.append(f"- Famous works (titles only): {'; '.join(c['works'])}. Source: {GROVE} work list; {BRIT}.")
        out.append(f"- Listen for: {c['listen']}  Source: {c['listen_src']}.")
        out.append("")
    out += ["## Quiz and timeline", "",
            "All answers are computed from the dates and works above by `gen.py` and recomputed from a second table by `gen.py --check`.",
            f"- {NQ} questions, {QUIZ_POINTS} points. Q1 earliest birth; Q2 longest life by birth and death years; Q3 and Q4 composer of a named work; Q5 hearing loss (Beethoven only); "
            f"Q6 pair born in the same year (Bach and Handel, 1685); Q7 gap between Mozart (1756) and Beethoven (1770) births = {CK['beethoven']['born'] - CK['mozart']['born']} years; Q8 order by birth year; Q9 era matching; Q10 country matching.",
            f"- Timeline poster: bars drawn to scale from the birth and death years on an axis from {AX0} to {AX1}; alive in 1800: {', '.join(c['last'] for c in alive_in(1800))}.",
            "- Spelling note: Dvořák is printed as “Dvorak” because the house fonts (Oswald, Source Sans 3) do not contain the letter ř.", ""]
    return "\n".join(out)


def tpt_json():
    return {"price": PRICE, "license_price": PRICE, "tax_code": "Other Digital Goods - No Physical Media", "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS,
            "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
            "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png", "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"}}


def verify_data():
    errs = []
    for c in C:
        if len(c["facts"]) != 3:
            errs.append(f"{c['key']}: needs 3 facts")
        for e in c["eras"]:
            if not overlaps(c, e):
                errs.append(f"{c['key']}: life {c['born']}-{c['died']} does not overlap era {e}")
        if not c["born"] < c["died"]:
            errs.append(f"{c['key']}: dates")
    if len({c["key"] for c in C}) != NPOST:
        errs.append("duplicate keys")
    return errs


def build():
    os.makedirs(BUILD, exist_ok=True)
    problems = verify_data()
    if problems:
        sys.exit("data check failed: " + "; ".join(problems))
    full = write("resource.html", html_doc(all_pages(False), TITLE))
    shot = write("shots.html", html_doc(all_pages(True), "Preview shots"))
    render([{"html": full, "pdf": PDF}, {"html": shot, "pdf": os.path.join(BUILD, "shots.pdf")}])
    from pypdf import PdfReader, PdfWriter
    rd = PdfReader(os.path.join(BUILD, "shots.pdf"))
    wr = PdfWriter()
    for k in PREVIEW_ORDER:
        wr.add_page(rd.pages[SHOT_PAGES[k] - 1])
    with open(PREVIEW_PDF, "wb") as f:
        wr.write(f)
    for k, n in SHOT_PAGES.items():
        subprocess.run(["pdftoppm", "-png", "-r", "150", "-f", str(n), "-l", str(n), "-singlefile", os.path.join(BUILD, "shots.pdf"), os.path.join(BUILD, f"shot-{k}")], check=True)
        subprocess.run(["pdftoppm", "-png", "-r", "150", "-f", str(n), "-l", str(n), "-singlefile", PDF, os.path.join(BUILD, f"res-{k}")], check=True)
    sq = [write("cover.html", cover_square())] + [write(f"p{i}.html", h) for i, h in enumerate(square_pages(), 1)]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(), f, indent=2)
        f.write("\n")
    with open(QA_MD, "w") as f:
        f.write(qa_md())
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json, QA.md")


# ------------------------------------------------------------------ checks
# A second table, typed separately from the one above: key -> (born, died, country, eras).
EXPECT = {
    "vivaldi": (1678, 1741, "Italy", ["Baroque"]), "bach": (1685, 1750, "Germany", ["Baroque"]), "handel": (1685, 1759, "Germany (lived in England)", ["Baroque"]),
    "haydn": (1732, 1809, "Austria", ["Classical"]), "mozart": (1756, 1791, "Austria", ["Classical"]), "beethoven": (1770, 1827, "Germany (lived in Austria)", ["Classical", "Romantic"]),
    "schubert": (1797, 1828, "Austria", ["Romantic"]), "chopin": (1810, 1849, "Poland (lived in France)", ["Romantic"]), "clara": (1819, 1896, "Germany", ["Romantic"]),
    "tchaikovsky": (1840, 1893, "Russia", ["Romantic"]), "dvorak": (1841, 1904, "Bohemia (now Czech Republic)", ["Romantic"]), "joplin": (1868, 1917, "United States", ["Early 1900s"]),
}
EXPECT_ERAS = {"Baroque": (1600, 1750), "Classical": (1750, 1820), "Romantic": (1820, 1900), "Early 1900s": (1900, 1920)}
EXPECT_WORK_OWNER = {"The Four Seasons": "vivaldi", "The Nutcracker": "tchaikovsky"}
EXPECT_SURNAME = {"vivaldi": "Vivaldi", "bach": "Bach", "handel": "Handel", "haydn": "Haydn", "mozart": "Mozart", "beethoven": "Beethoven", "schubert": "Schubert",
                  "chopin": "Chopin", "clara": "Schumann", "tchaikovsky": "Tchaikovsky", "dvorak": "Dvorak", "joplin": "Joplin"}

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
      const A = (sel, fn) => [...document.querySelectorAll(sel)].map(fn);
      const pageNo = el => { const pg = el.closest('.page'); return pg ? +pg.dataset.page : 0; };
      const d = {};
      d.pages = A('.page', pg => ({ n: +pg.dataset.page, kind: pg.dataset.kind, name: pg.dataset.name, wms: pg.querySelectorAll('.wm').length }));
      d.posters = A('[data-composer]', e => {
        const pg = e.closest('.page');
        const track = e.querySelector('.trk'); const lb = e.querySelector('.lb');
        const tr = track.getBoundingClientRect(); const lr = lb.getBoundingClientRect();
        return { n: +pg.dataset.page, key: e.dataset.composer, text: T(e), first: T(e.querySelector('.first')), last: T(e.querySelector('.last')),
          born: +e.querySelector('.yrs').dataset.born, died: +e.querySelector('.yrs').dataset.died, yrs: T(e.querySelector('.yrs')),
          chips: A2(e.querySelectorAll('.chip'), T), facts: A2(e.querySelectorAll('[data-fact]'), T), works: A2(e.querySelectorAll('.works li'), T), listen: T(e.querySelector('.listen p')),
          eras: A2(e.querySelectorAll('.es'), x => ({ era: x.dataset.era, on: x.classList.contains('on'), txt: T(x) })),
          lb: { b: +lb.dataset.b, d: +lb.dataset.d, left: (lr.left - tr.left) / tr.width, width: lr.width / tr.width, ax0: +track.dataset.ax0, ax1: +track.dataset.ax1 },
          ticks: A2(e.querySelectorAll('.tk'), x => ({ t: +T(x), x: (x.getBoundingClientRect().left + x.getBoundingClientRect().width / 2 - tr.left) / tr.width })) };
      });
      function A2(l, fn) { return [...l].map(fn); }
      const pl = document.querySelector('.plot');
      if (pl) { const pr = pl.getBoundingClientRect();
        d.tl = { ax0: +pl.dataset.ax0, ax1: +pl.dataset.ax1, rows: A('[data-row]', r => { const bar = r.querySelector('.bar'); const br = bar.getBoundingClientRect();
          return { key: r.dataset.row, b: +bar.dataset.b, d: +bar.dataset.d, left: (br.left - pr.left) / pr.width, width: br.width / pr.width, top: r.getBoundingClientRect().top, name: T(r.querySelector('.nm')), yl: T(r.querySelector('.yl')) }; }),
          gl: (() => { const g = document.querySelector('.gl').getBoundingClientRect(); return (g.left - pr.left) / pr.width; })(),
          alive: A('[data-alive]', e => ({ y: +e.dataset.alive, names: e.dataset.names, txt: T(e) }))[0],
          axis: A('.axis span', s => ({ t: +T(s), x: (s.getBoundingClientRect().left + s.getBoundingClientRect().width / 2 - pr.left) / pr.width })) }; }
      d.refrows = A('[data-refrow]', e => ({ k: e.dataset.refrow, born: +e.dataset.born, died: +e.dataset.died, cells: A2(e.querySelectorAll('td'), T), page: pageNo(e) }));
      d.qs = A('[data-qn]', e => ({ n: +e.dataset.qn, type: e.dataset.qtype, text: T(e.querySelector('.qh span:nth-child(2)')), page: pageNo(e),
        opts: A2(e.querySelectorAll('[data-opt]'), o => ({ l: o.dataset.opt, val: o.dataset.val, txt: T(o).replace(/^[A-D]\s*/, '') })),
        items: A2(e.querySelectorAll('[data-item]'), o => ({ k: o.dataset.item, blanks: o.querySelectorAll('.bk').length })),
        letters: A2(e.querySelectorAll('[data-letter]'), o => ({ l: o.dataset.letter, val: o.dataset.val })), pts: T(e.querySelector('.pt1')) }));
      d.keys = A('[data-keyq]', e => ({ n: +e.dataset.keyq, answer: e.dataset.answer || '', seq: e.dataset.seq || '', page: pageNo(e),
        items: A2(e.querySelectorAll('[data-keyitem]'), o => ({ k: o.dataset.keyitem, a: o.dataset.answer })), txt: T(e) }));
      d.refs = A('[data-ref]', e => ({ page: pageNo(e), kind: e.dataset.ref, n: +e.dataset.n, kind2: e.dataset.ref2 || '', n2: +(e.dataset.n2 || 0), txt: T(e) }));
      d.pagetext = A('.page', pg => { const c = pg.cloneNode(true); c.querySelectorAll('.foot,.wm').forEach(x => x.remove()); return c.innerText.replace(/\s+/g, ' ').trim(); });
      const res = []; d.gaps = [];
      document.querySelectorAll('.page').forEach((pg, i) => {
        const n = i + 1, pr = pg.getBoundingClientRect();
        const ft = pg.querySelector('.foot');
        const ftop = ft ? ft.getBoundingClientRect().top : pr.bottom;
        if (pg.scrollHeight > pg.clientHeight + 1) res.push(`page ${n}: content overflows the page`);
        let low = 0; const boxes = [];
        pg.querySelectorAll('.blk, .doc p, .doc li, .doc h2').forEach(el => {
          if (ft && ft.contains(el)) return;
          const r = el.getBoundingClientRect();
          if (r.height === 0) return;
          low = Math.max(low, r.bottom);
          if (r.bottom > ftop - 9) res.push(`page ${n}: ${el.tagName}.${el.className} bottom ${(r.bottom - ftop).toFixed(1)}px vs footer rule (needs <= -9)`);
          if (r.right > pr.right - 0.35 * 96 + 0.5 || r.left < pr.left + 0.35 * 96 - 0.5) res.push(`page ${n}: ${el.tagName}.${el.className} too close to the page edge`);
          if (el.matches('.blk')) boxes.push([el, r]);
        });
        for (let a = 0; a < boxes.length; a++) for (let c = a + 1; c < boxes.length; c++) {
          const A1 = boxes[a][1], C1 = boxes[c][1];
          if (boxes[a][0].contains(boxes[c][0]) || boxes[c][0].contains(boxes[a][0])) continue;
          if (pg.classList.contains('doc') ) continue;
          const gx = Math.max(A1.left, C1.left) - Math.min(A1.right, C1.right);
          const gy = Math.max(A1.top, C1.top) - Math.min(A1.bottom, C1.bottom);
          if (gx < 0 && gy < -1 && !(boxes[a][0].closest('.plot') && boxes[c][0].closest('.plot'))) res.push(`page ${n}: ${boxes[a][0].className} and ${boxes[c][0].className} overlap`);
        }
        d.gaps.push(Math.round(ftop - low));
        pg.querySelectorAll('.last, .first, .yrs, .chip, .fact p, .works li, .listen p, .es, .cchip b, .ctitle .b, .ctitle .a, .nm, .yl, .lt, .tk, td, th, .q .op, .q .it, .kq p, .tag .lv').forEach(el => {
          if (el.scrollWidth > el.clientWidth + 2 && getComputedStyle(el).display !== 'inline') res.push(`page ${n}: text clipped horizontally in ${el.tagName}.${el.className} ${el.innerText.slice(0, 30)}`);
          const range = document.createRange(); range.selectNodeContents(el);
          for (const rc of range.getClientRects()) if (rc.left < pr.left + 0.35 * 96 || rc.right > pr.right - 0.35 * 96) { res.push(`page ${n}: text reaches the page edge in ${el.className}`); break; }
        });
        pg.querySelectorAll('.fact, .works, .listen, .es, .chip, .cchip').forEach(el => {
          if (el.scrollHeight > el.clientHeight + 2) res.push(`page ${n}: text clipped vertically in ${el.className}`);
        });
        pg.querySelectorAll('.trk .lt, .tlp .yl').forEach(el => {
          const r = el.getBoundingClientRect(); const par = el.parentElement.getBoundingClientRect();
          if (r.left < par.left - 1 || r.right > par.right + 1) res.push(`page ${n}: year label outside its track (${el.innerText})`);
        });
        // tick labels and year labels must not run into the bar of the same row
        pg.querySelectorAll('.tlp .row').forEach(row => {
          const bar = row.querySelector('.bar').getBoundingClientRect(), yl = row.querySelector('.yl').getBoundingClientRect();
          if (!(yl.right <= bar.left - 3 || yl.left >= bar.right + 3)) res.push(`page ${n}: year label touches its bar (${row.dataset.row})`);
        });
        pg.querySelectorAll('.trk').forEach(trk => {
          const lt = trk.querySelector('.lt').getBoundingClientRect(), lb = trk.querySelector('.lb').getBoundingClientRect();
          if (lt.bottom > lb.top - 1) res.push(`page ${n}: years label touches the lifespan bar`);
        });
      });
      d.layout = res;
      // cover square geometry (only present in cover.html)
      const cov = document.querySelector('[data-cover]');
      if (cov) {
        const ribs = A('[data-rib]', r => r.getBoundingClientRect());
        const title = document.querySelector('[data-title]').getBoundingClientRect();
        const panel = document.querySelector('.panel2').getBoundingClientRect();
        const shot = document.querySelector('.panel2 .shot').getBoundingClientRect();
        const chips = document.querySelector('.chipg').getBoundingClientRect();
        d.cover = { ribBottom: Math.max(...ribs.map(r => r.bottom)), titleTop: title.top, ribTops: ribs.map(r => r.top), panel: [panel.top, panel.bottom], shot: [shot.top, shot.bottom, shot.left, shot.right], chips: [chips.left, chips.right, chips.top, chips.bottom] };
      }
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
        sys.exit(f"inspect failed: {r.stderr[-600:]}")
    return json.loads(r.stdout.strip().splitlines()[-1])


UK_SPELLINGS = ["practise", "colour", "favourite", "centre", "metre", "recognise", "organise", "behaviour", "neighbour", "programme", "theatre", "licence"]
QA_WORDS = ["recomputed", "--check", "checked by hand", "handmade", "hand-checked", "classroom-tested", "verified by", "inspector", "QA"]
AI_WORDS = ["AI", "artificial intelligence", "digital and AI tools", "generated", "machine"]
SEASONAL = r"winter|snow|holiday|christmas|\bfall\b|autumn|halloween|new year|thanksgiving|december|valentine"


def count_claims(text, where):
    errs = []
    for m in re.finditer(r"(\d+)[ -](composer posters?|printable composer posters?|posters?)\b", text):
        if int(m.group(1)) not in (NPOST, 1):
            errs.append(f"{where}: claims '{m.group(0)}', expected {NPOST}")
    for m in re.finditer(r"(\d+)[ -](questions?)\b", text):
        if int(m.group(1)) not in (NQ, 1):
            errs.append(f"{where}: claims '{m.group(0)}', expected {NQ}")
    for m in re.finditer(r"(\d+) points in all", text):
        if int(m.group(1)) != QUIZ_POINTS:
            errs.append(f"{where}: claims '{m.group(0)}', expected {QUIZ_POINTS}")
    for m in re.finditer(r"(\d+) pages", text):
        if int(m.group(1)) not in (TOTAL_PAGES, NPOST, 2, 1, 4):
            errs.append(f"{where}: claims '{m.group(0)}'")
    return errs


def verify_content(d):
    errs = []
    ex_order = sorted(EXPECT, key=lambda k: (EXPECT[k][0], EXPECT[k][1]))
    # --- data table equals the independently typed one
    for c in C:
        e = EXPECT[c["key"]]
        if (c["born"], c["died"], c["country"], c["eras"]) != e:
            errs.append(f"table: {c['key']} differs from the expected table")
        if c["last"] != EXPECT_SURNAME[c["key"]]:
            errs.append(f"table: surname of {c['key']}")
    if [c["key"] for c in C] != ex_order:
        errs.append("poster order is not by birth year (then death year)")
    if ERAS != [(k, *v) for k, v in EXPECT_ERAS.items()]:
        errs.append("era table differs")
    # --- posters read back from the rendered page
    pp = d["posters"]
    if len(pp) != NPOST or NPOST != 12:
        errs.append(f"expected 12 posters, found {len(pp)}")
    for i, p in enumerate(pp):
        k = ex_order[i] if i < len(ex_order) else None
        b, dd, country, eras = EXPECT[k]
        if p["key"] != k or p["n"] != PAGEOF[f"poster{i + 1}"]:
            errs.append(f"poster {i + 1}: is {p['key']} on page {p['n']}, expected {k}")
        if (p["born"], p["died"]) != (b, dd):
            errs.append(f"poster {i + 1}: years data {p['born']}-{p['died']}")
        want_yrs = f'{"c. " if k == "joplin" else ""}{b} – {dd}'
        if p["yrs"] != want_yrs:
            errs.append(f"poster {i + 1}: printed years '{p['yrs']}' != '{want_yrs}'")
        if p["last"].lower() != EXPECT_SURNAME[k].lower():
            errs.append(f"poster {i + 1}: surname '{p['last']}'")
        if country.upper() not in [x.upper() for x in p["chips"]]:
            errs.append(f"poster {i + 1}: country chip {p['chips']}")
        if len(p["facts"]) != 3 or len(p["works"]) < 3 or not p["listen"]:
            errs.append(f"poster {i + 1}: needs 3 facts, 3+ works and a listen-for line")
        for fc in p["facts"]:
            if len(fc.split()) > 32:
                errs.append(f"poster {i + 1}: a fact is longer than 32 words")
        txt = p["text"]
        for need in ("FAMOUS WORKS", "LISTEN FOR", "ERA AND TIMELINE") if False else ():
            pass
        low = txt.lower()
        for need in ("famous works", "listen for", "three things to know", "era and timeline"):
            if need not in low:
                errs.append(f"poster {i + 1}: missing section '{need}'")
        # facts that carry a date must agree with the dates table
        if k in ("vivaldi",) and "1725" not in txt:
            errs.append("poster 1: Four Seasons 1725 missing")
        # era strip: highlighted eras = expected eras, and each overlaps the life
        on = [x["era"] for x in p["eras"] if x["on"]]
        if on != eras:
            errs.append(f"poster {i + 1}: highlighted eras {on}, expected {eras}")
        if [x["era"] for x in p["eras"]] != [e for e in EXPECT_ERAS]:
            errs.append(f"poster {i + 1}: era strip order")
        for e in on:
            s, en = EXPECT_ERAS[e]
            if not (b <= en and dd >= s):
                errs.append(f"poster {i + 1}: life {b}-{dd} does not overlap highlighted era {e}")
        for x in p["eras"]:
            s, en = EXPECT_ERAS[x["era"]]
            if f"{s}–{en}" not in x["txt"]:
                errs.append(f"poster {i + 1}: era box {x['era']} shows wrong years: {x['txt']}")
        # lifespan bar position and width computed from the years
        lb = p["lb"]
        want_l = (b - lb["ax0"]) / (lb["ax1"] - lb["ax0"])
        want_w = (dd - b) / (lb["ax1"] - lb["ax0"])
        if (lb["b"], lb["d"]) != (b, dd) or abs(lb["left"] - want_l) > 0.004 or abs(lb["width"] - want_w) > 0.004:
            errs.append(f"poster {i + 1}: lifespan bar at {lb['left']:.3f}/{lb['width']:.3f}, expected {want_l:.3f}/{want_w:.3f}")
        for t in p["ticks"]:
            if abs(t["x"] - (t["t"] - lb["ax0"]) / (lb["ax1"] - lb["ax0"])) > 0.01:
                errs.append(f"poster {i + 1}: tick {t['t']} is misplaced")
    # --- timeline poster
    tl = d.get("tl")
    if not tl or len(tl["rows"]) != NPOST:
        errs.append("timeline poster: wrong number of rows")
    else:
        keys = [r["key"] for r in tl["rows"]]
        if keys != ex_order:
            errs.append(f"timeline rows are not in birth order: {keys}")
        tops = [r["top"] for r in tl["rows"]]
        if tops != sorted(tops) or len(set(tops)) != NPOST:
            errs.append("timeline rows are not stacked top to bottom")
        for r in tl["rows"]:
            b, dd = EXPECT[r["key"]][:2]
            span = tl["ax1"] - tl["ax0"]
            if (r["b"], r["d"]) != (b, dd) or abs(r["left"] - (b - tl["ax0"]) / span) > 0.004 or abs(r["width"] - (dd - b) / span) > 0.004:
                errs.append(f"timeline: bar for {r['key']} is misplaced")
            if f"{b}–{dd}" not in r["yl"].replace("c. ", ""):
                errs.append(f"timeline: year label of {r['key']} is '{r['yl']}'")
        if abs(tl["gl"] - (1800 - tl["ax0"]) / (tl["ax1"] - tl["ax0"])) > 0.004:
            errs.append("timeline: 1800 line is misplaced")
        alive = [k for k in ex_order if EXPECT[k][0] <= 1800 <= EXPECT[k][1]]
        if not tl["alive"] or tl["alive"]["names"].split(",") != alive:
            errs.append(f"timeline: alive in 1800 should be {alive}, page says {tl['alive']}")
        for a in tl["axis"]:
            if abs(a["x"] - (a["t"] - tl["ax0"]) / (tl["ax1"] - tl["ax0"])) > 0.01:
                errs.append(f"timeline: axis label {a['t']} is misplaced")
    # --- reference sheet
    rows = d["refrows"]
    if [r["k"] for r in rows] != ex_order:
        errs.append("reference sheet rows are not in birth order")
    for r in rows:
        b, dd, country, eras = EXPECT[r["k"]]
        if (r["born"], r["died"]) != (b, dd) or f"{b}–{dd}" not in r["cells"][1] or r["cells"][2] != country:
            errs.append(f"reference sheet: row {r['k']} differs from the expected table: {r['cells']}")
        if EXPECT_SURNAME[r["k"]].lower() not in r["cells"][0].lower():
            errs.append(f"reference sheet: name cell of {r['k']}")
    # --- quiz: recompute every answer from the expected table
    qs = {q["n"]: q for q in d["qs"]}
    keys = {k["n"]: k for k in d["keys"]}
    if sorted(qs) != list(range(1, NQ + 1)) or sorted(keys) != list(range(1, NQ + 1)):
        errs.append(f"quiz/key question numbers {sorted(qs)} / {sorted(keys)}")
    age = lambda k: EXPECT[k][1] - EXPECT[k][0]
    born = lambda k: EXPECT[k][0]
    points = 0

    def one(n, good):
        q, kk = qs[n], keys[n]
        if len(good) != 1:
            errs.append(f"quiz {n}: {len(good)} correct options (must be exactly 1)")
            return
        if kk["answer"] != good[0]:
            errs.append(f"quiz {n}: key says {kk['answer']}, recomputed {good[0]}")
        if len(q["opts"]) != 4:
            errs.append(f"quiz {n}: needs 4 options")
    def mc_good(n, pred):
        return [o["l"] for o in qs[n]["opts"] if pred(o["val"])]
    if qs:
        one(1, mc_good(1, lambda v: born(v) == min(born(o["val"]) for o in qs[1]["opts"])))
        one(2, mc_good(2, lambda v: age(v) == max(age(o["val"]) for o in qs[2]["opts"])))
        one(3, mc_good(3, lambda v: v == EXPECT_WORK_OWNER["The Four Seasons"]))
        one(4, mc_good(4, lambda v: v == EXPECT_WORK_OWNER["The Nutcracker"]))
        one(5, mc_good(5, lambda v: v == "beethoven"))
        one(6, mc_good(6, lambda v: born(v.split("+")[0]) == born(v.split("+")[1])))
        one(7, mc_good(7, lambda v: int(v) == born("beethoven") - born("mozart")))
        points += 7
        # works named in the questions really belong to exactly one composer in the table
        for w, o in EXPECT_WORK_OWNER.items():
            owners = [c["key"] for c in C if w in c["works"]]
            if owners != [o]:
                errs.append(f"work '{w}' is listed on {owners}, expected only {o}")
        if [c["key"] for c in C if "hearing_loss" in c["tags"]] != ["beethoven"]:
            errs.append("hearing-loss tag is not unique to Beethoven")
        q8, k8 = qs[8], keys[8]
        items = [i["k"] for i in q8["items"]]
        want = sorted(items, key=born)
        if len(set(born(k) for k in items)) != 4:
            errs.append("quiz 8: two composers share a birth year")
        if k8["seq"] != ",".join(want) or items == want:
            errs.append(f"quiz 8: key order {k8['seq']} vs {want}, or the printed order is already sorted")
        for it in k8["items"]:
            if int(it["a"]) != want.index(it["k"]) + 1:
                errs.append(f"quiz 8: key position of {it['k']} is {it['a']}")
        if any(i["blanks"] != 1 for i in q8["items"]):
            errs.append("quiz 8: every composer needs an answer line")
        points += 1
        for n, fn in ((9, lambda k: EXPECT[k][3][-1]), (10, lambda k: EXPECT[k][2].split(" (")[0])):
            q, kk = qs[n], keys[n]
            letters = {x["l"]: x["val"] for x in q["letters"]}
            if len(letters) != 4 or len(set(letters.values())) != 4 or len(q["items"]) != 4:
                errs.append(f"quiz {n}: matching must be one-to-one with 4 items and 4 letters")
            ans = {x["k"]: x["a"] for x in kk["items"]}
            for it in q["items"]:
                want_val = fn(it["k"])
                got = [l for l, v in letters.items() if v == want_val]
                if len(got) != 1 or ans.get(it["k"]) != got[0]:
                    errs.append(f"quiz {n}: key for {it['k']} is {ans.get(it['k'])}, recomputed {got}")
                if it["blanks"] != 1:
                    errs.append(f"quiz {n}: {it['k']} has no answer line")
            points += 4
        if points != QUIZ_POINTS or QUIZ_POINTS != 16:
            errs.append(f"quiz points add to {points}, expected 16 (and QUIZ_POINTS={QUIZ_POINTS})")
        # answer letters should not all be the same
        letters_used = {keys[n]["answer"] for n in range(1, 8) if keys[n]["answer"]}
        if len(letters_used) < 3:
            errs.append(f"quiz: multiple-choice answers use only {sorted(letters_used)}")
    # --- cross references
    pn = {p["kind"]: p["n"] for p in d["pages"]}
    for r in d["refs"]:
        if pn.get(r["kind"]) != r["n"]:
            errs.append(f"page {r['page']}: reference '{r['txt']}' points to {r['n']}, page is {pn.get(r['kind'])}")
        if r["kind2"] and pn.get(r["kind2"]) != r["n2"]:
            errs.append(f"page {r['page']}: reference '{r['txt']}' ends at {r['n2']}, page is {pn.get(r['kind2'])}")
    if len(d["pages"]) != TOTAL_PAGES:
        errs.append(f"resource has {len(d['pages'])} pages, expected {TOTAL_PAGES}")
    for p in d["pages"]:
        if p["name"] != PAGE_NAMES[p["kind"]]:
            errs.append(f"page {p['n']} name")
    # --- wording
    alltext = " ".join(d["pagetext"])
    low = alltext.lower()
    for w in UK_SPELLINGS:
        if w in low:
            errs.append(f"non-US spelling: {w}")
    for w in QA_WORDS:
        if w.lower() in low.replace("q&a", ""):
            errs.append(f"internal wording on a page: {w}")
    for w in ("handmade", "hand-checked", "classroom-tested", "bulletin board kit"):
        if w in low:
            errs.append(f"forbidden claim: {w}")
    if re.search(r"\bAI\b|artificial intelligence|digital and AI", alltext):
        errs.append("an AI-disclosure or AI mention appears in the product")
    if re.search(SEASONAL, low):
        errs.append("a seasonal word appears in the product")
    if "portrait" in low and "no portraits" not in low:
        errs.append("portrait mentioned oddly")
    errs += count_claims(alltext, "pages")
    for i, pg in enumerate(d["pagetext"]):
        if len(pg) < 60:
            errs.append(f"page {i + 1} looks blank")
    return errs


def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(line.split()[0], line.split()[-5]) for line in out]


def load_json(name):
    return json.load(open(os.path.join(TPT, name)))


def verify_pixels():
    errs = []
    from PIL import Image
    out = os.path.join(BUILD, "px")
    os.makedirs(out, exist_ok=True)
    for f in os.listdir(out):
        os.remove(os.path.join(out, f))
    subprocess.run(["pdftoppm", "-png", "-r", "80", PDF, os.path.join(out, "pg")], check=True)
    files = sorted(f for f in os.listdir(out) if f.startswith("pg") and f.endswith(".png"))
    for n, f in enumerate(files, 1):
        im = Image.open(os.path.join(out, f)).convert("L")
        w, h = im.size
        m = int(0.3 * 80)
        px = im.load()
        dark = sum(1 for y in range(h) for x in list(range(0, m)) + list(range(w - m, w)) if px[x, y] < 200)
        dark += sum(1 for y in list(range(0, m)) + list(range(h - m, h)) for x in range(w) if px[x, y] < 200)
        if dark and n != 1:
            errs.append(f"PDF page {n}: {dark} printed pixels within 0.3 in of the page edge")
        if n == 1:
            # the cover may bleed its accent panel to the side edges but nothing dark but the panel rule may touch the top
            top_dark = sum(1 for y in range(0, m) for x in range(w) if px[x, y] < 200)
            if top_dark:
                errs.append(f"PDF cover: {top_dark} printed pixels in the top 0.3 in")
    return errs


def verify_images(d_cover):
    errs = []
    from PIL import Image
    import numpy as np
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        name = os.path.basename(p)
        im = Image.open(p).convert("RGB")
        if im.size != (2000, 2000):
            errs.append(f"{name}: not 2000x2000")
            continue
        a = np.array(im).astype(int)
        g = a.mean(axis=2)
        # solid black bottom band
        if not (a[1996:, :] < 40).all():
            errs.append(f"{name}: bottom rows are not solid black")
        ytop = 2000
        while ytop > 1000 and (a[ytop - 1, 2] < 40).all():
            ytop -= 1
        if name != "cover.png":
            # nothing but white on the left, right and top edge strips
            if (g[:ytop - 4, :6] < 235).any() or (g[:ytop - 4, -6:] < 235).any() or (g[:6, :] < 235).any():
                errs.append(f"{name}: ink touches the top, left or right edge")
            cols = np.where((g[:ytop - 4] < 235).any(axis=0))[0]
            if cols.min() < 40 or cols.max() > 1959:
                errs.append(f"{name}: content within 40px of a side edge ({cols.min()}..{cols.max()})")
            if abs(cols.min() - (1999 - cols.max())) > 70:
                errs.append(f"{name}: uneven side margins ({cols.min()} / {1999 - cols.max()})")
            gap = (g[ytop - 14:ytop - 2, ::4] < 200).sum()
            if gap > 20:
                errs.append(f"{name}: shots run into the black band")
            rows = (g[:ytop, ::8] < 200).sum(axis=1)
            run = best = 0
            for r in range(120, ytop):
                run = run + 1 if rows[r] == 0 else 0
                best = max(best, run)
            if best > 260:
                errs.append(f"{name}: blank band of {best}px")
        else:
            acc = np.array([int(ACCENT[i:i + 2], 16) for i in (1, 3, 5)])
            white = (a > 235).all(axis=2)
            isacc = np.abs(a - acc).max(axis=2) < 26
            ok = white | isacc
            for nm, sl in (("left", ok[:, :6]), ("right", ok[:, -6:])):
                bad = [y for y in range(ytop - 4) if not sl[y].all() and not (a[y, :6] < 60).all(axis=1).all() and not (a[y, -6:] < 60).all(axis=1).all()]
                # panel rule rows are black across the full width; allow them
                bad = [y for y in bad if not ((a[y] < 60).all(axis=1).mean() > 0.95)]
                if len(bad) > 12:
                    errs.append(f"{name}: ink on the {nm} edge ({len(bad)} rows)")
            if not (a[:6] > 235).all():
                errs.append(f"{name}: ink at the top edge")
            lower = g[1170:ytop - 4]
            cols = np.where((lower < 235).any(axis=0))[0]
            if cols.min() < 60 or cols.max() > 1939:
                errs.append(f"{name}: title block within 60px of a side edge ({cols.min()}..{cols.max()})")
    if d_cover:
        c = d_cover
        gap = c["titleTop"] - c["ribBottom"]
        if gap < 40:
            errs.append(f"cover: ribbons end only {gap:.0f}px above the title text (need 40)")
        if c["shot"][0] < c["panel"][0] + 20 or c["shot"][1] > c["panel"][1] - 20:
            errs.append(f"cover: page mockup is not inside the colour panel with padding ({c['shot']} in {c['panel']})")
        if c["shot"][3] > c["chips"][0] - 12:
            errs.append("cover: page mockup touches the name chips")
        if c["chips"][1] > 1000 - 40 or c["shot"][2] < 40:
            errs.append("cover: mockup or chips within 40px of a side edge")
    return errs


def verify_files():
    errs = []
    from pypdf import PdfReader
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON, QA_MD, os.path.join(TPT, "STYLE.md"), RENDER_JS]:
        if not os.path.exists(p):
            errs.append(f"missing {os.path.relpath(p, TPT)}")
    if errs:
        return errs
    for path, want in ((PDF, TOTAL_PAGES), (PREVIEW_PDF, 4)):
        rd = PdfReader(path)
        if len(rd.pages) != want:
            errs.append(f"{os.path.basename(path)}: {len(rd.pages)} pages, expected {want}")
        for i, pg in enumerate(rd.pages):
            w, h = float(pg.mediabox.width), float(pg.mediabox.height)
            if abs(w - 612) > 1 or abs(h - 792) > 1:
                errs.append(f"{os.path.basename(path)} p{i + 1}: {w:.0f}x{h:.0f}pt, not US Letter")
        for name, emb in pdf_fonts(path):
            if emb != "yes":
                errs.append(f"{os.path.basename(path)}: font {name} not embedded")
    rd = PdfReader(PDF)
    for i, pg in enumerate(rd.pages):
        t = pg.extract_text() or ""
        if len(t.strip()) < 20:
            errs.append(f"PDF page {i + 1} looks blank")
        if "PREVIEW" in t.upper():
            errs.append(f"product PDF page {i + 1} carries a PREVIEW watermark")
    allpdf = " ".join((pg.extract_text() or "") for pg in rd.pages).replace("\n", " ")
    if f"{TOTAL_PAGES} pages" not in allpdf:
        errs.append("PDF never states its page count")
    prd = PdfReader(PREVIEW_PDF)
    want_pages = [SHOT_PAGES[k] for k in PREVIEW_ORDER]
    for i in range(4):
        t = prd.pages[i].extract_text() or ""
        if t.count("PREVIEW") != 1:
            errs.append(f"preview PDF page {i + 1}: expected exactly one PREVIEW watermark")
        if f"Page {want_pages[i]}" not in t.replace("\n", " "):
            errs.append(f"preview PDF page {i + 1} is not page {want_pages[i]} of the product")
    errs += verify_pixels()
    for h in ("cover.html", "p1.html", "p2.html", "p3.html"):
        s = open(os.path.join(BUILD, h)).read()
        txt = re.sub(r"<[^>]+>", " ", re.sub(r"<style>.*?</style>", "", s, flags=re.S))
        errs += count_claims(txt, h)
        if "PREVIEW" in s or "swm" in s:
            errs.append(f"{h}: has its own watermark layer (the page shots already carry one)")
        if "_art" in s:
            errs.append(f"{h}: references tpt/_art")
        if h != "cover.html":
            for m in re.finditer(r'src="(shot-[a-z0-9]+\.png)"', s):
                if not os.path.exists(os.path.join(BUILD, m.group(1))):
                    errs.append(f"{h}: missing {m.group(1)}")
    p1 = open(os.path.join(BUILD, "p1.html")).read()
    if len(re.findall(r'src="shot-poster\d+\.png"', p1)) != NPOST:
        errs.append(f"preview-1 does not show all {NPOST} posters")
    cov = open(os.path.join(BUILD, "cover.html")).read()
    if f"{TOTAL_PAGES} pages" not in cov or f"{NPOST} posters" not in cov or "res-poster" not in cov:
        errs.append("cover disagrees with the PDF")
    if any(os.path.isdir(os.path.join(HERE, x)) for x in ("art",)):
        errs.append("an art folder exists: this product is typographic only")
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
            errs.append("UPLOAD.md: title differs from LISTING_TITLE")
    desc = up.split("## 2. Description")[1].split("## 3.")[0]
    for need in (f"${PRICE}", f"{TOTAL_PAGES} pages", f"{NPOST} printable composer posters", f"{NQ}-question quiz", f"{NQ} questions worth {QUIZ_POINTS} points",
                 "Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this", "Follow the Hudson Beat store for new music resources every week"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    if "Part of the" in up.split("## 9.")[0]:
        errs.append("UPLOAD.md claims a bundle")
    if re.search(r"\bAI\b|artificial intelligence", up):
        errs.append("UPLOAD.md mentions AI")
    if re.search("|".join(QA_WORDS[:7]), up.replace("Q&A", ""), re.I):
        errs.append("UPLOAD.md: forbidden claim or internal wording")
    errs += count_claims(up.split("## 3. Grades")[0].split("## 1. Title")[1], "UPLOAD.md")
    sec = up.split("## 5. Page count by section")[1].split("##")[0]
    nums = [int(x) for x in re.findall(r"^- (?!Total)[^\n]*: (\d+)$", sec, re.M)]
    if sum(nums) != TOTAL_PAGES:
        errs.append(f"UPLOAD.md page list sums to {sum(nums)}, PDF has {TOTAL_PAGES}")
    tot = sum(int(re.findall(r"\((?:[^()]*? )?(\d+) pages?\)", l)[-1]) for l in desc.splitlines() if l.startswith("• ") and re.search(r"\((?:[^()]*? )?(\d+) pages?\)", l))
    if tot != TOTAL_PAGES:
        errs.append(f"UPLOAD.md description bullets sum to {tot} pages, PDF has {TOTAL_PAGES}")
    for c in C:
        if f'{c["name"]} ({years_short(c)})' not in desc:
            errs.append(f"UPLOAD.md: {c['name']} with years missing from the description")
    for w in UK_SPELLINGS:
        if w in desc.lower():
            errs.append(f"UPLOAD.md: non-US spelling {w}")
    if not desc.strip().strip("`").strip().startswith("Need composer posters"):
        errs.append("description must open with the teacher's problem")
    tj = json.load(open(TPT_JSON))
    tags, subs = set(load_json("TAG-OPTIONS.json")["options"]), set(load_json("SUBJECT-OPTIONS.json"))
    if not 1 <= len(tj["tags"]) <= 6 or any(t not in tags for t in tj["tags"]):
        errs.append(f"tpt.json tags invalid: {tj['tags']}")
    if not 1 <= len(tj["subjects"]) <= 3 or any(s not in subs for s in tj["subjects"]):
        errs.append(f"tpt.json subjects invalid: {tj['subjects']}")
    if not 1 <= len(tj["grades"]) <= 4:
        errs.append("tpt.json grades must be 1-4")
    if tj.get("pages") != TOTAL_PAGES or tj["price"] != PRICE:
        errs.append("tpt.json pages or price mismatch")
    qa = open(QA_MD).read()
    if re.search(r"Verdict", qa):
        errs.append("QA.md must not carry a verdict")
    for c in C:
        for t, s in c["facts"]:
            if t not in qa:
                errs.append(f"QA.md: fact of {c['key']} missing")
    if qa.count("Source:") < NPOST * 6:
        errs.append("QA.md: every fact needs a source")
    return errs


def check():
    files = [os.path.join(BUILD, "resource.html"), os.path.join(BUILD, "shots.html"), os.path.join(BUILD, "cover.html")]
    if not all(os.path.exists(x) for x in files):
        sys.exit("build html missing: run gen.py first")
    data = inspect_html(files)
    res, shots, cov = data["resource.html"], data["shots.html"], data["cover.html"]
    errs = verify_data()
    errs += verify_content(res)
    errs += ["resource: " + e for e in res["layout"]] + ["shots: " + e for e in shots["layout"]]
    for p in shots["pages"]:
        if p["kind"] != "cover" and p["wms"] != 1:
            errs.append(f"shots: page {p['n']} has {p['wms']} watermarks, expected 1")
    for p in res["pages"]:
        if p["wms"] != 0:
            errs.append(f"resource: page {p['n']} has a watermark")
    for i in range(1, NPOST + 1):
        gap = res["gaps"][PAGEOF[f"poster{i}"] - 1]
        if gap > 70:
            errs.append(f"poster {i}: {gap}px of blank space above the footer (max 70)")
    errs += verify_files()
    errs += verify_images(cov.get("cover"))
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:80]))
        sys.exit(1)
    print(f"CHECK OK: {NPOST} posters read back against a second table (names, years, country, era strip, lifespan bar position computed from the dates), poster order by birth year, "
          f"timeline bars and the 1800 line recomputed; {NQ} quiz questions / {QUIZ_POINTS} points each with exactly one correct answer equal to the key; "
          f"no clipped text, 0.3 in clear margin on every PDF page; PDF {TOTAL_PAGES} Letter pages, preview 4 (one watermark each), fonts embedded; "
          f"cover and previews 2000x2000 with clear edges and 40px+ between ribbons and title; UPLOAD.md, QA.md and tpt.json agree; no AI line.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()
