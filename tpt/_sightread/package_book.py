"""Package one sight-reading book as a TpT item (everything except `release`, which is written by hand after the visual check).
   python3 package_book.py foundation|book1|book2|book3|book4
Writes into the book's item folder: <slug>.zip, READ-ME-FIRST.pdf (also inside the zip), <slug>-PREVIEW.pdf, cover.png, preview-1..3.png, tpt.json, UPLOAD.md.
Nothing here touches TpT."""
import os, sys, re, json, glob, shutil, subprocess, zipfile, tempfile, io
HERE = os.path.dirname(os.path.abspath(__file__)); TPT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
from sets import get_set

BOOKS = {
 "foundation": dict(set="foundation100", name="Foundation", short="Foundation", accent="#D9412F", level="Level 1.5 to 3", lv_lo="1.5", lv_hi="3.0", grades=["6th-grade", "7th-grade", "8th-grade", "9th-grade"],
                    slug="the-daily-read-band-sight-reading-foundation", price="24.99",
                    title="The Daily Read: Band Sight-Reading Foundation | 100 Examples | Full Band",
                    who="beginning and developing bands (middle school and first-year high school), Level 1.5 to 3",
                    hook="Your band can play its parts but freezes when the music is new? These 100 original full-band sight-reading examples take a young band from long tones and simple rhythms to sixteenth notes, 6/8, syncopation, swing, Latin and rock, one short example a day."),
 "book1": dict(set="book1", name="Book 1", short="Book 1", accent="#1F6FB5", level="Level 3 to 5", lv_lo="3.0", lv_hi="5.0", grades=["9th-grade", "10th-grade", "11th-grade", "12th-grade"],
               slug="the-daily-read-band-sight-reading-book-1", price="24.99",
               title="The Daily Read: Band Sight-Reading Book 1 | 100 Examples | Full Concert Band",
               who="upper concert bands (high school), Level 3 to 5, with the flat-side keys in the lead",
               hook="Your good band still stumbles on the first read of anything with five flats, triplets or 5/4? These 100 original full-band sight-reading examples build from Level 3 to Level 5: flat-side keys (Eb, Ab, Db, Gb and their minors) in the lead, then every key, triplets, sixteenth runs, 12/8, 5/4, seventh chords and key changes."),
 "book2": dict(set="book2", name="Book 2", short="Book 2", accent="#2E8B57", level="Level 3 to 5", lv_lo="3.0", lv_hi="5.0", grades=["9th-grade", "10th-grade", "11th-grade", "12th-grade"],
               slug="the-daily-read-band-sight-reading-book-2", price="24.99",
               title="The Daily Read: Band Sight-Reading Book 2 | 100 Examples | Full Concert Band",
               who="upper concert bands (high school), Level 3 to 5, with the sharp-side keys in the lead",
               hook="Does your band get nervous when the key signature fills up with sharps? These 100 original full-band sight-reading examples build from Level 3 to Level 5 with the sharp-side keys in the lead (D, A, E, B, F# and C# and their minors), then triplets, sixteenth runs, 12/8, 5/4, seventh chords and key changes."),
 "book3": dict(set="book3", name="Book 3", short="Book 3", accent="#7B3FA0", level="Level 3 to 5", lv_lo="3.0", lv_hi="5.0", grades=["9th-grade", "10th-grade", "11th-grade", "12th-grade"],
               slug="the-daily-read-band-sight-reading-book-3", price="24.99",
               title="The Daily Read: Band Sight-Reading Book 3 | 100 Examples | Full Concert Band",
               who="upper concert bands (high school), Level 3 to 5, with minor keys and the modes in the lead",
               hook="Does your good band read confidently in major but fall apart in minor, or in anything modal? These 100 original full-band sight-reading examples build from Level 3 to Level 5 with minor keys and the modes in the lead: all twelve minor keys, plus Dorian, Mixolydian, Phrygian and Lydian, then triplets, sixteenth runs, 12/8, 5/4, seventh chords and key changes."),
 "book4": dict(set="book4", name="Book 4", short="Book 4", accent="#D9731B", level="Level 3 to 5", lv_lo="3.0", lv_hi="5.0", grades=["9th-grade", "10th-grade", "11th-grade", "12th-grade"],
               slug="the-daily-read-band-sight-reading-book-4", price="24.99",
               title="The Daily Read: Band Sight-Reading Book 4 | 100 Examples | Full Concert Band",
               who="upper concert bands (high school), Level 3 to 5, with key changes and enharmonic spellings in the lead",
               hook="Does your band fall apart when the key changes mid-piece, or when a key signature suddenly switches from sharps to flats? These 100 original full-band sight-reading examples build from Level 3 to Level 5 with modulation in the lead: key changes to near and distant keys, a last section that lifts up a step, and enharmonic key signatures (F# and Gb, C# and Db, B and Cb), plus triplets, sixteenth runs, 12/8, 5/4 and seventh chords."),
}
NICE = {"Flute_1": "Flute 1", "Flute_2": "Flute 2", "Oboe_1": "Oboe 1", "Oboe_2": "Oboe 2", "Bassoon_1": "Bassoon 1", "Bassoon_2": "Bassoon 2", "Clarinet_in_Bb_1": "Clarinet in Bb 1", "Clarinet_in_Bb_2": "Clarinet in Bb 2",
        "Clarinet_in_Bb_3": "Clarinet in Bb 3", "Bass_Clarinet": "Bass Clarinet", "Alto_Saxophone_1": "Alto Saxophone 1", "Alto_Saxophone_2": "Alto Saxophone 2", "Tenor_Saxophone": "Tenor Saxophone",
        "Baritone_Saxophone": "Baritone Saxophone", "Trumpet_in_Bb_1": "Trumpet in Bb 1", "Trumpet_in_Bb_2": "Trumpet in Bb 2", "Trumpet_in_Bb_3": "Trumpet in Bb 3", "Horn_in_F_1": "Horn in F 1", "Horn_in_F_2": "Horn in F 2",
        "Trombone_1": "Trombone 1", "Trombone_2": "Trombone 2", "Trombone_3": "Trombone 3", "Euphonium_bass_clef": "Euphonium (bass clef)", "Euphonium_treble_clef_Bb": "Euphonium (treble clef, Bb)", "Tuba": "Tuba",
        "String_Bass": "String Bass", "Timpani": "Timpani", "Mallets_bells-xylophone": "Mallets (bells and xylophone)", "Snare_Drum-Bass_Drum": "Snare Drum and Bass Drum", "Auxiliary_Percussion": "Auxiliary Percussion"}
ORDER = list(NICE)
FONTS = os.path.join(TPT, "fonts")

def sh(*a, **k): return subprocess.run(a, check=True, **k)

def chromium(jobs):
    tmp = tempfile.mkdtemp(); js = os.path.join(tmp, "r.js")
    open(js, "w").write('''const { chromium } = require("playwright"); const fs = require("fs");
(async () => { const jobs = JSON.parse(fs.readFileSync(process.argv[2])); const b = await chromium.launch();
 for (const j of jobs) { const p = await b.newPage({ viewport: j.png ? { width: 2000, height: 2000 } : { width: 816, height: 1056 } }); await p.goto("file://" + j.html); await p.waitForTimeout(400);
  if (j.pdf) await p.pdf({ path: j.pdf, width: "8.5in", height: "11in", printBackground: true });
  if (j.png) await p.screenshot({ path: j.png, clip: { x: 0, y: 0, width: 2000, height: 2000 } }); await p.close(); }
 await b.close(); })();''')
    jf = os.path.join(tmp, "jobs.json"); json.dump(jobs, open(jf, "w"))
    sh("node", js, jf, cwd=HERE)

CSS = f"""@font-face{{font-family:Oswald;font-weight:700;src:url(file://{FONTS}/oswald-latin-700-normal.woff2)}}
@font-face{{font-family:Oswald;font-weight:500;src:url(file://{FONTS}/oswald-latin-500-normal.woff2)}}
@font-face{{font-family:Oswald;font-weight:300;src:url(file://{FONTS}/oswald-latin-300-normal.woff2)}}
@font-face{{font-family:Src;font-weight:400;src:url(file://{FONTS}/source-sans-3-latin-400-normal.woff2)}}
@font-face{{font-family:Src;font-weight:400;font-style:italic;src:url(file://{FONTS}/source-sans-3-latin-400-italic.woff2)}}
@font-face{{font-family:Src;font-weight:600;src:url(file://{FONTS}/source-sans-3-latin-600-normal.woff2)}}
@font-face{{font-family:Src;font-weight:700;src:url(file://{FONTS}/source-sans-3-latin-700-normal.woff2)}}
*{{box-sizing:border-box;margin:0}}"""

MODE_NAME = {"dor": "dorian", "mix": "mixolydian", "phr": "phrygian", "lyd": "lydian"}
def kd(k):
    """key name for the listing: Ddor -> D dorian, Bbmix -> Bb mixolydian"""
    m = re.fullmatch(r"([A-G][#b]?)(dor|mix|phr|lyd)", k)
    return f"{m[1]} {MODE_NAME[m[2]]}" if m else k

def stats(pieces):
    keys = [];
    for p in pieces:
        for s in p.sections:
            if s.key not in keys: keys.append(s.key)
    meters = sorted({s.meter.split(":")[0] for p in pieces for s in p.sections})
    return keys, meters

def zip_name(f): return NICE[os.path.splitext(os.path.basename(f))[0]]

# ------------------------------------------------------------------ pages that are images
def crop_page(pdf, page, out, r=130, box=None):
    base = out[:-4]
    sh("pdftoppm", "-f", str(page), "-l", str(page), "-r", str(r), "-png", pdf, base)
    got = glob.glob(base + "-*.png")[0]; os.replace(got, out)

# ------------------------------------------------------------------ listing text
def description(cfg, pieces):
    keys, meters = stats(pieces)
    lv = cfg["level"]
    return f"""{cfg['hook']}

WHAT'S INCLUDED (ZIP of 32 PDFs)
• Full conductor score, 17 x 11 in, 30 staves, 4 pages per example (400 pages)
• 30 student part books, US Letter, 50 pages each, two examples per page
• A read-me page set with the contents table (number, level, style, key, meter, tempo) and the terms of use
Parts: Flute 1-2, Oboe 1-2, Bassoon 1-2, Clarinet in Bb 1-3, Bass Clarinet, Alto Sax 1-2, Tenor Sax, Baritone Sax, Trumpet 1-3, Horn in F 1-2, Trombone 1-3, Euphonium (bass clef and treble clef), Tuba, String Bass, Timpani, Mallets, Snare Drum and Bass Drum, Auxiliary Percussion. Transposed parts are written in their own keys.

HOW THE EXAMPLES WORK
• 100 original examples, each about 32 bars with four contrasting sections (A to D) and rehearsal letters, bar numbers, tempo, dynamics and articulation
• Numbered, not titled: each one has a short "Focus" note on execution and musicality, and the percussion books have their own notes
• Difficulty rises in ten steps of ten, from {cfg['lv_lo']} at No. 1 to {cfg['lv_hi']} at No. 100 ({lv}); players stay inside a written range for the level
• Every numbered part (Flute 1 and 2, Clarinet 1, 2 and 3, and so on) plays its own line, and the tune moves around the band so second and third players lead too
• Styles: hymn, march, waltz, jig, swing, Latin, rock, dance, lullaby, fanfare, ground-bass and round. Keys and meters grow through the book.
• Percussion is written the way it is in real band music: rudiments with stickings, rolls, flams and drags, a drum-set style swing, snare and bass drum on one staff, and a separate auxiliary percussion book with its own instrument names

THE SIGHT-READING ROUTINE
Read one example a day, or two when you have time. Look it over for a minute (key, meter, tempo, the Focus note), then read it down once with no stopping. Talk about what went wrong, and read it again.

THE MUSIC
All of the music is original; nothing is copied from existing pieces. The examples are generated by rule-based code and checked automatically for measure sums, ranges, transposition, chord and voice-leading rules, playing time and layout. There is no audio and no MusicXML in this product.

Made for {cfg['who']}.
• Prints well in black and white
• Licensed for one director's own ensembles (see the terms page); not for other directors or resale"""

# ------------------------------------------------------------------ pieces of the build
def build(key):
    cfg = BOOKS[key]; pieces, folder = get_set(cfg["set"]); item = os.path.join(TPT, folder)
    assert os.path.isdir(os.path.join(item, "parts")), item
    work = tempfile.mkdtemp(prefix="pkg-"); acc = cfg["accent"]; slug = cfg["slug"]
    keys, meters = stats(pieces)
    parts = {os.path.splitext(f)[0]: os.path.join(item, "parts", f) for f in os.listdir(os.path.join(item, "parts")) if f.endswith(".pdf")}
    assert set(parts) == set(NICE), set(parts) ^ set(NICE)
    flute = parts["Trumpet_in_Bb_1"]; score = os.path.join(item, "Score.pdf"); snare = parts["Snare_Drum-Bass_Drum"]
    # --- page crops
    crop_page(flute, 2, os.path.join(work, "pg_part.png"), 150)
    crop_page(score, 2, os.path.join(work, "pg_score.png"), 110)
    crop_page(snare, 2, os.path.join(work, "pg_perc.png"), 120)
    from PIL import Image
    im = Image.open(os.path.join(work, "pg_part.png")); im.crop((0, int(im.height * 0.04), im.width, int(im.height * 0.62))).save(os.path.join(work, "crop_part.png"))
    # --- cover.png: house look (black bars, accent block, real page crop)
    sub = cfg["short"].upper()
    cover = f"""<!doctype html><meta charset=utf-8><style>{CSS}:root{{--accent:{acc}}}
body{{width:2000px;height:2000px;position:relative;overflow:hidden;background:#fff;font-family:Oswald;text-transform:uppercase}}
.top{{position:absolute;left:0;top:0;width:2000px;height:120px;background:#000;color:#fff;font-weight:500;font-size:54px;letter-spacing:10px;display:flex;align-items:center;justify-content:center}}
.block{{position:absolute;left:0;top:120px;width:2000px;height:800px;background:var(--accent)}}
.t{{position:absolute;left:0;top:140px;width:2000px;text-align:center;color:#fff;font-weight:700;line-height:.9}}.t1{{font-size:175px;letter-spacing:34px;font-weight:300}}.t2{{font-size:430px;letter-spacing:-4px;display:block;margin-top:-6px}}
.sub{{position:absolute;left:0;top:688px;width:2000px;text-align:center;color:#fff;font-weight:700;font-size:96px;letter-spacing:16px}}.sub b{{font-weight:300}}
.mock{{position:absolute;left:70px;top:1010px;width:900px;transform:rotate(-3deg);border:7px solid #000;box-shadow:18px 18px 0 #000;background:#fff;overflow:hidden;height:640px}}.mock img{{width:100%;display:block}}
.n{{position:absolute;left:1000px;top:960px;width:1000px;text-align:center;font-weight:700;font-size:520px;line-height:1;color:#fff;-webkit-text-stroke:14px #000;paint-order:stroke fill;text-shadow:18px 18px 0 #000}}
.ex{{position:absolute;left:1000px;top:1470px;width:1000px;text-align:center;font-weight:700;font-size:130px;letter-spacing:14px}}
.rib{{position:absolute;right:0;top:1640px;background:#000;color:#fff;font-weight:700;font-size:64px;letter-spacing:5px;padding:12px 50px 6px 80px;white-space:nowrap}}
.band{{position:absolute;left:0;top:1790px;width:2000px;height:120px;background:#000;color:#fff;font-weight:700;font-size:62px;letter-spacing:7px;display:flex;align-items:center;justify-content:center}}
.series{{position:absolute;left:0;top:1910px;width:2000px;height:90px;background:var(--accent);color:#fff;font-weight:500;font-size:44px;letter-spacing:10px;display:flex;align-items:center;justify-content:center}}</style>
<div class=block></div><div class=top>Hudson Beat</div>
<div class=t><span class=t1>The Daily</span><span class=t2>Read</span></div>
<div class=sub>Band Sight-Reading <b>·</b> {sub}</div>
<div class=mock><img src="{work}/crop_part.png"></div>
<div class=n>100</div><div class=ex>Examples</div><div class=rib>{cfg['level']}</div>
<div class=band>Full Concert Band &nbsp;·&nbsp; Score + 30 Part Books</div>
<div class=series>Hudson Beat &nbsp;·&nbsp; The Daily Read Series</div>"""
    open(os.path.join(work, "cover.html"), "w").write(cover)
    # --- preview images: pages (mock-ups) and the progression chart
    def mock(src, cap, sub_, wide=False):
        w = 1700 if wide else 1280
        return f"""<!doctype html><meta charset=utf-8><style>{CSS}:root{{--accent:{acc}}}
body{{width:2000px;height:2000px;position:relative;overflow:hidden;background:#fff;font-family:Oswald;text-transform:uppercase}}
.top{{position:absolute;left:0;top:0;width:2000px;height:110px;background:#000;color:#fff;font-weight:500;font-size:48px;letter-spacing:10px;display:flex;align-items:center;justify-content:center}}
.cap{{position:absolute;left:0;top:150px;width:2000px;text-align:center;font-weight:700;font-size:140px;letter-spacing:6px;color:#000}}.cap i{{font-style:normal;color:var(--accent)}}
.sub{{position:absolute;left:0;top:322px;width:2000px;text-align:center;font-weight:300;font-size:52px;letter-spacing:5px;white-space:nowrap}}
.pg{{position:absolute;left:{(2000 - w) // 2}px;top:440px;width:{w}px;border:8px solid #000;box-shadow:20px 20px 0 #000;max-height:1450px;overflow:hidden;background:#fff}}.pg img{{width:100%;display:block}}
.bot{{position:absolute;left:0;top:1920px;width:2000px;height:80px;background:var(--accent);color:#fff;font-weight:500;font-size:40px;letter-spacing:10px;display:flex;align-items:center;justify-content:center}}</style>
<div class=top>Hudson Beat</div><div class=cap>{cap}</div><div class=sub>{sub_}</div><div class=pg><img src="{src}"></div><div class=bot>The Daily Read &nbsp;·&nbsp; Band Sight-Reading {sub}</div>"""
    open(os.path.join(work, "p1.html"), "w").write(mock(f"{work}/pg_part.png", "A student <i>part</i> page", "Trumpet 1: two examples a page, a Focus note for each"))
    open(os.path.join(work, "p2.html"), "w").write(mock(f"{work}/pg_score.png", "The full <i>score</i>", "30 staves on 17 x 11 in pages, four pages per example", True))
    open(os.path.join(work, "p3.html"), "w").write(mock(f"{work}/pg_perc.png", "<i>Percussion</i> done right", "Snare and bass drum share a staff; aux percussion has its own book"))
    chromium([{"html": os.path.join(work, "cover.html"), "png": os.path.join(item, "cover.png")}] + [{"html": os.path.join(work, f"p{i}.html"), "png": os.path.join(item, f"preview-{i}.png")} for i in (1, 2, 3)])
    # --- read-me PDF
    rows = "".join(f"<tr><td>{p.num}</td><td>{p.level:.2f}</td><td>{p.style}</td><td>{' &rarr; '.join(dict.fromkeys(kd(x.key) for x in p.sections))}</td><td>{' &rarr; '.join(dict.fromkeys(x.meter.split(':')[0] for x in p.sections))}</td><td>{p.sections[0].tempo[0]} {p.sections[0].tempo[1]}</td></tr>" for p in pieces)
    half = len(pieces) // 2
    def tbl(rs): return "<table><tr><th>No.</th><th>Level</th><th>Style</th><th>Key</th><th>Meter</th><th>Tempo</th></tr>" + "".join(rs) + "</table>"
    rs = re.findall(r"<tr>.*?</tr>", rows)
    steps = [(f"{i * 10 - 9}-{i * 10}", pieces[i * 10 - 10].level, pieces[i * 10 - 1].level) for i in range(1, 11)]
    plist = "".join(f"<li>{NICE[k]}</li>" for k in ORDER)
    readme = f"""<!doctype html><meta charset=utf-8><style>{CSS}:root{{--accent:{acc}}}
@page{{size:8.5in 11in;margin:0}}body{{font-family:Src;font-size:11pt;color:#111}}
.pg{{width:8.5in;height:11in;padding:.6in .7in;position:relative;page-break-after:always;overflow:hidden}}
.bar{{position:absolute;left:0;top:0;width:100%;height:.42in;background:#000;color:#fff;font-family:Oswald;font-weight:500;letter-spacing:.3em;text-transform:uppercase;font-size:10pt;display:flex;align-items:center;justify-content:center}}
.foot{{position:absolute;left:.7in;right:.7in;bottom:.4in;border-top:2px solid #000;padding-top:6pt;font-size:8.5pt;color:#444;display:flex;justify-content:space-between}}
h1{{font-family:Oswald;font-weight:700;text-transform:uppercase;font-size:40pt;line-height:.95;margin-top:.3in}}h1 span{{color:var(--accent)}}
h2{{font-family:Oswald;font-weight:700;text-transform:uppercase;letter-spacing:.06em;font-size:15pt;margin:16pt 0 5pt;border-left:6pt solid var(--accent);padding-left:8pt}}
p,li{{line-height:1.3}}ul{{margin-left:16pt}}.cols{{columns:2;column-gap:.4in;font-size:10pt}}.cols3{{columns:3;column-gap:.3in}}
table{{width:100%;border-collapse:collapse;font-size:8.6pt;break-inside:avoid}}th{{background:#000;color:#fff;font-family:Oswald;font-weight:500;text-transform:uppercase;letter-spacing:.06em;text-align:left;padding:2pt 4pt}}td{{padding:2.4pt 5pt;border-bottom:.5pt solid #ccc}}tr:nth-child(even) td{{background:#f5f5f5}}
.tw{{display:flex;gap:.25in}}.tw>div{{flex:1}}</style>
<div class=pg><div class=bar>Hudson Beat</div><h1>The Daily<br><span>Read</span></h1><p style="font-family:Oswald;font-size:18pt;letter-spacing:.14em;text-transform:uppercase;margin-top:6pt">Band Sight-Reading &middot; {cfg['name']}</p>
<h2>What you have</h2><p>100 original full-band sight-reading examples, {cfg['level']}. A 400-page conductor score and 30 student part books (50 pages each, two examples per page), one PDF per part. Every example is about 32 bars in four sections (A to D), with rehearsal letters, bar numbers, tempo, dynamics and a short Focus note.</p>
<h2>How to use it</h2><ul><li>Hand each player their own part book. Players who sit together read different lines: numbered parts (Flute 1, 2; Clarinet 1, 2, 3; and so on) are separate lines, and the tune moves around the band.</li><li>Read one example a day. Give the band a minute to look it over (key, meter, tempo, Focus note), then read it down without stopping. Talk about it, and read it again.</li><li>The books run in order: No. 1 is the easiest, No. 100 the hardest. Start at No. 1 and go on, or jump to the level your band is at.</li><li>Percussion players have their own Focus notes. Snare and bass drum share one book (two voices on one staff); auxiliary percussion has its own book with the instrument named above the staff.</li></ul>
<h2>The {cfg['name']} plan</h2><div class=tw><div><table><tr><th>Step</th><th>Examples</th><th>Level</th></tr>{''.join(f'<tr><td>{i + 1}</td><td>{a}</td><td>{lo:.2f} to {hi:.2f}</td></tr>' for i, (a, lo, hi) in enumerate(steps))}</table></div>
<div><p style="font-size:9.5pt"><b>Keys in this book:</b> {', '.join(kd(k) for k in keys)}.</p><p style="font-size:9.5pt;margin-top:6pt"><b>Meters:</b> {', '.join(meters)}.</p></div></div>
<div class=foot><span>&copy; 2026 Brian Lotze &middot; Hudson Beat</span><span>Read-me, page 1</span></div></div>
<div class=pg><div class=bar>Hudson Beat</div><h2 style="margin-top:.3in">Contents: Nos. 1-34</h2>{tbl(rs[:34])}<div class=foot><span>The Daily Read &middot; {cfg['name']}</span><span>Read-me, page 2</span></div></div>
<div class=pg><div class=bar>Hudson Beat</div><h2 style="margin-top:.3in">Contents: Nos. 35-68</h2>{tbl(rs[34:68])}<div class=foot><span>The Daily Read &middot; {cfg['name']}</span><span>Read-me, page 3</span></div></div>
<div class=pg><div class=bar>Hudson Beat</div><h2 style="margin-top:.3in">Contents: Nos. 69-100</h2>{tbl(rs[68:])}<div class=foot><span>The Daily Read &middot; {cfg['name']}</span><span>Read-me, page 4</span></div></div>
<div class=pg><div class=bar>Hudson Beat</div><h2 style="margin-top:.3in">The 30 parts in the zip</h2><ul class=cols3 style="font-size:10pt">{plist}</ul><h2>Terms of use</h2>
<p>This product is licensed to one director for use with that director's own ensembles. You may print or project copies for every player and teacher in your own classes and ensembles, including more than one ensemble that you direct.</p>
<ul><li>Please do not share the files with other directors or schools, post them online, or resell or redistribute them, alone or in a bundle.</li><li>Please buy a copy for each director who will use it.</li></ul>
<h2>About the music</h2><p>All of the music is original and was written for this series. Nothing is taken from existing pieces. The examples were produced by rule-based code and checked automatically for measure lengths, written ranges, transposition, chord and voice-leading rules, playing time and page layout. This product has no audio and no MusicXML.</p>
<h2>Thank you</h2><p>Thank you for buying from Hudson Beat. If the books help your band, a rating on TpT helps other directors find them.</p>
<div class=foot><span>&copy; 2026 Brian Lotze &middot; Hudson Beat</span><span>Read-me, page 5</span></div></div>"""
    open(os.path.join(work, "readme.html"), "w").write(readme)
    rm_pdf = os.path.join(item, "READ-ME-FIRST.pdf")
    chromium([{"html": os.path.join(work, "readme.html"), "pdf": rm_pdf}])
    # --- zip
    zp = os.path.join(item, slug + ".zip"); top = f"The-Daily-Read-{cfg['name'].replace(' ', '-')}"
    if os.path.exists(zp): os.remove(zp)
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        z.write(rm_pdf, f"{top}/READ-ME-FIRST.pdf")
        z.write(score, f"{top}/Full-Score/The-Daily-Read-{cfg['name'].replace(' ', '-')}-Full-Score.pdf")
        for k in ORDER: z.write(parts[k], f"{top}/Part-Books/{NICE[k]}.pdf")
    # --- preview pdf: watermarked sample pages
    from pypdf import PdfReader, PdfWriter, Transformation
    from reportlab.pdfgen import canvas
    sel = [(parts["Flute_1"], [1, 2, 26]), (score, [2]), (snare, [2])]
    w = PdfWriter()
    for src, pgs in sel:
        r = PdfReader(src)
        for pg in pgs:
            page = r.pages[pg - 1]; W, H = float(page.mediabox.width), float(page.mediabox.height)
            buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=(W, H)); c.saveState(); c.setFillColorRGB(.55, .55, .55, alpha=.22) if hasattr(c, "setFillAlpha") is False else (c.setFillColorRGB(.4, .4, .4), c.setFillAlpha(.16))
            c.translate(W / 2, H / 2); c.rotate(35); c.setFont("Helvetica-Bold", min(W, H) / 5.2); c.drawCentredString(0, 0, "PREVIEW"); c.restoreState(); c.save(); buf.seek(0)
            page.merge_page(PdfReader(buf).pages[0]); w.add_page(page)
    pv = os.path.join(item, slug + "-PREVIEW.pdf"); w.write(open(pv, "wb"));
    # --- tpt.json and UPLOAD.md
    total = sum(len(PdfReader(f).pages) for f in list(parts.values()) + [score]) + len(PdfReader(rm_pdf).pages)
    tj = dict(price=cfg["price"], license_price=cfg["price"], tax_code="Other Digital Goods - No Physical Media", grades=cfg["grades"], subjects=["Music", "Instrumental Music"],
              tags=["Workbooks", "Printables", "Activities", "Assessment", "Lessons"], formats=["PDF"], pages=total,
              zip_contents=["READ-ME-FIRST.pdf", "Full-Score/ (1 PDF)", "Part-Books/ (30 PDFs)"],
              files=dict(product=slug + ".zip", preview=slug + "-PREVIEW.pdf", thumb1="cover.png", thumb2="preview-1.png", thumb3="preview-2.png", thumb4="preview-3.png"))
    json.dump(tj, open(os.path.join(item, "tpt.json"), "w"), indent=2)
    desc = description(cfg, pieces)
    up = f"""# UPLOAD: The Daily Read, Band Sight-Reading {cfg['name']} (TpT {os.path.basename(item)[:3]})

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`.

**Files to attach**
- Resource (digital download): `{slug}.zip`, 32 PDFs ({total} pages in all): READ-ME-FIRST, the full score, 30 part books.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 x 2000).
- Preview file: `{slug}-PREVIEW.pdf`, 5 watermarked pages (Flute 1 cover, two example pages, a score page, a percussion page).

## 1. Title

```
{cfg['title']}
```
({len(cfg['title'])} characters; the limit is 80.)

## 2. Description

```
{desc}
```

## 3. Price, grades, subjects, tags
$ {cfg['price']}; grades {', '.join(cfg['grades'])}; subjects Music, Instrumental Music; tags {', '.join(tj['tags'])}. See `tpt.json`.
"""
    open(os.path.join(item, "UPLOAD.md"), "w").write(up)
    print("built", item, "zip MB", round(os.path.getsize(zp) / 1e6, 1), "title chars", len(cfg["title"]), "pages", total)

if __name__ == "__main__":
    build(sys.argv[1])
