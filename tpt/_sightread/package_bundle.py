"""Package the five-book Daily Read bundle (Foundation + Books 1-4) as one TpT item: tpt/136-band-sight-reading-bundle.
   python3 package_bundle.py
The ZIP holds each member's own files (taken from the member zips, unchanged) in one folder per book, plus a START HERE guide.
Writes everything except `release`. Nothing here touches TpT."""
import os, sys, json, zipfile, tempfile, io
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import package_book as pb
TPT = pb.TPT; ACC = "#0E7C86"
FOLDER = "136-band-sight-reading-bundle"; SLUG = "band-sight-reading-bundle"
MEMBERS = [  # key in package_book.BOOKS, folder, short label, key emphasis
    ("foundation", "111-band-sight-reading-foundation", "Foundation", "Level 1.5 to 3", "the first keys (Bb, Eb, F, C, G, D, A and the easy minors), long tones to sixteenth notes, 6/8, swing, Latin and rock"),
    ("book1", "122-band-sight-reading-book-1", "Book 1", "Level 3 to 5", "flat-side keys (Eb, Ab, Db, Gb and their minors), triplets, 12/8, 5/4, seventh chords"),
    ("book2", "135-band-sight-reading-book-2", "Book 2", "Level 3 to 5", "sharp-side keys (D, A, E, B, F# and C# and their minors), triplets, sixteenth runs, 12/8, 5/4"),
    ("book3", "125-band-sight-reading-book-3", "Book 3", "Level 3 to 5", "minor keys (all twelve) and the modes: Dorian, Mixolydian, Phrygian, Lydian"),
    ("book4", "130-band-sight-reading-book-4", "Book 4", "Level 3 to 5", "key changes, a last section that lifts up a step, and enharmonic key signatures (F# and Gb, C# and Db, B and Cb)"),
]
PRICE = "85.00"; SUM = 5 * 24.99; SAVE = SUM - float(PRICE)
TITLE = "Band Sight-Reading Bundle | 500 Examples, Foundation + Books 1-4 | Full Band"
GRADES = ["6th-grade", "8th-grade", "10th-grade", "12th-grade"]
CSS = pb.CSS

def build():
    item = os.path.join(TPT, FOLDER); os.makedirs(item, exist_ok=True); work = tempfile.mkdtemp(prefix="bundle-")
    from PIL import Image
    pages = {m[0]: json.load(open(os.path.join(TPT, m[1], "tpt.json")))["pages"] for m in MEMBERS}
    # ---- guide PDF
    rows = "".join(f"<tr><td>{i + 1}</td><td><b>{lab}</b></td><td>{lv}</td><td>{em[0].upper() + em[1:]}</td></tr>" for i, (_, _, lab, lv, em) in enumerate(MEMBERS))
    folders = "".join(f"<li><b>{i + 1} {lab}/</b>: READ-ME-FIRST.pdf (contents table), Full-Score/ (1 PDF, 400 pages), Part-Books/ (30 PDFs, 50 pages each)</li>" for i, (_, _, lab, _, _) in enumerate(MEMBERS))
    parts_list = ", ".join(pb.NICE[k] for k in pb.ORDER)
    guide = f"""<!doctype html><meta charset=utf-8><style>{CSS}
@page{{size:8.5in 11in;margin:0}} body{{font-family:Src;color:#111;font-size:10.5pt;line-height:1.38}}
.pg{{width:8.5in;height:11in;position:relative;page-break-after:always;overflow:hidden}}.pg:last-child{{page-break-after:auto}}
.top{{background:#000;color:#fff;height:.42in;display:flex;align-items:center;justify-content:center;font-family:Oswald;font-weight:500;letter-spacing:5px;font-size:10pt;text-transform:uppercase}}
.in{{padding:.45in .7in}} h1{{font-family:Oswald;font-weight:700;font-size:40pt;line-height:.95;text-transform:uppercase}} h1 span{{color:{ACC}}}
.sub{{font-family:Oswald;font-weight:500;letter-spacing:4px;font-size:13pt;text-transform:uppercase;margin:6pt 0 12pt}}
h2{{font-family:Oswald;font-weight:700;font-size:14pt;text-transform:uppercase;border-left:7px solid {ACC};padding-left:9px;margin:15pt 0 7pt}}
table{{border-collapse:collapse;width:100%;font-size:9.5pt}}th{{background:#000;color:#fff;text-align:left;font-family:Oswald;font-weight:500;letter-spacing:1px;padding:4px 6px;font-size:8.5pt;text-transform:uppercase}}td{{padding:5px 6px;border-bottom:1px solid #ddd;vertical-align:top}}tr:nth-child(even) td{{background:#f5f5f5}}
ul{{margin:4pt 0 0 18pt}}li{{margin:3pt 0}} .foot{{position:absolute;left:.7in;right:.7in;bottom:.35in;border-top:2px solid #000;padding-top:4pt;display:flex;justify-content:space-between;font-size:8pt}}</style>
<div class=pg><div class=top>Hudson Beat</div><div class=in><h1>Band Sight-Reading<br><span>Bundle</span></h1><div class=sub>The Daily Read &middot; Foundation + Books 1-4</div>
<h2>What you have</h2><p>Five complete sight-reading books for a full concert band: 500 original examples (100 in each book), each with a conductor score and 30 part books, so every player has a book to read from. Examples run from Level 1.5 to Level 5. Every example is 32 bars in four sections (A to D), with rehearsal letters, bar numbers, tempo, dynamics and a short Focus note.</p>
<h2>The five books</h2><table><tr><th>#</th><th>Book</th><th>Level</th><th>What leads</th></tr>{rows}</table>
<h2>How to use the bundle</h2><ul><li>Start where your band is. A middle school band begins with Foundation and moves up; a strong high school band can start at Book 1.</li><li>Read one example a day, or two when you have time: a minute to look it over (key, meter, tempo, Focus note), one read-through with no stopping, then talk about it and read it again.</li><li>Books 1 to 4 are equal in difficulty (Level 3 to 5), so use them in any order, or rotate keys by season: flat-side keys, sharp-side keys, minor and modal, then modulation.</li><li>Within each book, No. 1 is the easiest and No. 100 the hardest.</li></ul>
<div class=foot><span>&copy; 2026 Brian Lotze &middot; Hudson Beat</span><span>Bundle guide, page 1</span></div></div></div>
<div class=pg><div class=top>Hudson Beat</div><div class=in>
<h2 style="margin-top:4pt">Where everything is in the zip</h2><ul>{folders}</ul>
<p style="margin-top:8pt">Each book folder is the same product that is sold separately, so a director can print one book without touching the others.</p>
<h2>The 30 part books in every book</h2><p>{parts_list}.</p>
<h2>Percussion</h2><p>Snare drum and bass drum share one book (two voices on one staff, written the way real band music is written: stickings, rolls, flams and drags, drum-set style swing). Auxiliary percussion has its own book with the instrument named above the staff. Timpani and mallets have their own parts.</p>
<h2>Terms of use</h2><p>This bundle is licensed to one director for use with that director's own ensembles. You may print or project copies for your players and teachers in your own classes and ensembles, including more than one ensemble that you direct.</p><ul><li>Please do not share the files with other directors or schools, post them online, or resell or redistribute them, alone or in a bundle.</li><li>Please buy a copy for each director who will use it.</li></ul>
<h2>About the music</h2><p>All of the music is original and was written for this series. Nothing is taken from existing pieces. The examples were produced by rule-based code and checked automatically for measure lengths, written ranges, transposition, chord and voice-leading rules, playing time and page layout. There is no audio and no MusicXML in this bundle.</p>
<h2>Thank you</h2><p>Thank you for buying from Hudson Beat. If the books help your band, a rating on TpT helps other directors find them.</p>
<div class=foot><span>&copy; 2026 Brian Lotze &middot; Hudson Beat</span><span>Bundle guide, page 2</span></div></div></div>"""
    open(os.path.join(work, "guide.html"), "w").write(guide)
    gpdf = os.path.join(item, "00-START-HERE-Bundle-Guide.pdf")
    pb.chromium([{"html": os.path.join(work, "guide.html"), "pdf": gpdf}])
    # ---- zip: member zips repacked unchanged into one folder per book
    zp = os.path.join(item, SLUG + ".zip"); top = "The-Daily-Read-Five-Book-Bundle"
    if os.path.exists(zp): os.remove(zp)
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        z.write(gpdf, f"{top}/00 START HERE - Bundle Guide.pdf")
        for i, (k, folder, lab, _, _) in enumerate(MEMBERS):
            mz = [f for f in os.listdir(os.path.join(TPT, folder)) if f.endswith(".zip")]; assert len(mz) == 1, (folder, mz)
            with zipfile.ZipFile(os.path.join(TPT, folder, mz[0])) as src:
                for info in src.infolist():
                    if info.is_dir(): continue
                    rel = info.filename.split("/", 1)[1]                # drop the member's own top folder
                    z.writestr(f"{top}/{i + 1} {lab}/{rel}", src.read(info))
    # ---- images: cover collage and two member pages
    covs = [os.path.join(TPT, m[1], "cover.png") for m in MEMBERS]
    for i, c in enumerate(covs): Image.open(c).convert("RGB").resize((500, 500), Image.LANCZOS).save(os.path.join(work, f"c{i}.png"))
    cover = f"""<!doctype html><meta charset=utf-8><style>{CSS}:root{{--accent:{ACC}}}
body{{width:2000px;height:2000px;position:relative;overflow:hidden;background:#fff;font-family:Oswald;text-transform:uppercase}}
.top{{position:absolute;left:0;top:0;width:2000px;height:120px;background:#000;color:#fff;font-weight:500;font-size:54px;letter-spacing:10px;display:flex;align-items:center;justify-content:center}}
.h{{position:absolute;left:0;top:140px;width:2000px;text-align:center;font-weight:700;font-size:165px;line-height:.95;letter-spacing:2px;white-space:nowrap}}.h span{{color:var(--accent);font-size:250px;display:block;line-height:.85}}
.sb{{position:absolute;left:0;top:590px;width:2000px;text-align:center;font-weight:300;font-size:62px;letter-spacing:12px}}
.c{{position:absolute;width:500px;height:500px;border:7px solid #000;box-shadow:14px 14px 0 #000;background:#fff}}.c img{{width:100%;display:block}}
.n{{position:absolute;left:1375px;top:1040px;width:500px;text-align:center;font-weight:700;font-size:270px;line-height:.9;color:#fff;-webkit-text-stroke:10px #000;paint-order:stroke fill;text-shadow:12px 12px 0 #000}}
.ex{{position:absolute;left:1375px;top:1330px;width:500px;text-align:center;font-weight:700;font-size:70px;letter-spacing:8px}}
.rib{{position:absolute;right:0;top:1480px;background:var(--accent);color:#fff;font-weight:700;font-size:78px;letter-spacing:6px;padding:14px 60px 8px 90px;white-space:nowrap}}
.band{{position:absolute;left:0;top:1790px;width:2000px;height:120px;background:#000;color:#fff;font-weight:700;font-size:56px;letter-spacing:6px;display:flex;align-items:center;justify-content:center}}
.series{{position:absolute;left:0;top:1910px;width:2000px;height:90px;background:var(--accent);color:#fff;font-weight:500;font-size:44px;letter-spacing:10px;display:flex;align-items:center;justify-content:center}}</style>
<div class=top>Hudson Beat</div><div class=h>Band Sight-Reading<span>Bundle</span></div>
<div class=sb>The Daily Read &middot; Foundation + Books 1-4</div>
<div class=c style="left:125px;top:690px"><img src="{work}/c0.png"></div><div class=c style="left:750px;top:690px"><img src="{work}/c1.png"></div><div class=c style="left:1375px;top:690px"><img src="{work}/c2.png"></div>
<div class=c style="left:125px;top:1240px"><img src="{work}/c3.png"></div><div class=c style="left:750px;top:1240px"><img src="{work}/c4.png"></div>
<div class=n style="top:1225px">500</div><div class=ex style="top:1490px">Examples</div>
<div class=band>500 Examples &nbsp;·&nbsp; 5 Scores &nbsp;·&nbsp; 150 Part Books</div>
<div class=rib style="top:1620px">Save {round(SAVE / SUM * 100)}%</div>
<div class=series>Hudson Beat &nbsp;·&nbsp; Save {round(SAVE / SUM * 100)}% vs buying each book</div>"""
    open(os.path.join(work, "cover.html"), "w").write(cover)
    # member pages for the previews
    fl = os.path.join(TPT, MEMBERS[0][1], "parts", "Trumpet_in_Bb_1.pdf"); b4 = os.path.join(TPT, MEMBERS[4][1], "parts", "Trumpet_in_Bb_1.pdf")
    pb.crop_page(fl, 2, os.path.join(work, "pg_f.png"), 150); pb.crop_page(b4, 2, os.path.join(work, "pg_b4.png"), 150)
    pb.sh("pdftoppm", "-f", "1", "-l", "1", "-r", "150", "-png", gpdf, os.path.join(work, "pg_guide")); gg = [f for f in os.listdir(work) if f.startswith("pg_guide")][0]
    def mock(src, cap, sub_):
        w = 1280
        return f"""<!doctype html><meta charset=utf-8><style>{CSS}:root{{--accent:{ACC}}}
body{{width:2000px;height:2000px;position:relative;overflow:hidden;background:#fff;font-family:Oswald;text-transform:uppercase}}
.top{{position:absolute;left:0;top:0;width:2000px;height:110px;background:#000;color:#fff;font-weight:500;font-size:48px;letter-spacing:10px;display:flex;align-items:center;justify-content:center}}
.cap{{position:absolute;left:0;top:150px;width:2000px;text-align:center;font-weight:700;font-size:140px;letter-spacing:6px}}.cap i{{font-style:normal;color:var(--accent)}}
.sub{{position:absolute;left:0;top:322px;width:2000px;text-align:center;font-weight:300;font-size:52px;letter-spacing:5px;white-space:nowrap}}
.pg{{position:absolute;left:{(2000 - w) // 2}px;top:440px;width:{w}px;border:8px solid #000;box-shadow:20px 20px 0 #000;max-height:1450px;overflow:hidden;background:#fff}}.pg img{{width:100%;display:block}}
.bot{{position:absolute;left:0;top:1920px;width:2000px;height:80px;background:var(--accent);color:#fff;font-weight:500;font-size:40px;letter-spacing:10px;display:flex;align-items:center;justify-content:center}}</style>
<div class=top>Hudson Beat</div><div class=cap>{cap}</div><div class=sub>{sub_}</div><div class=pg><img src="{src}"></div><div class=bot>The Daily Read &nbsp;·&nbsp; Band Sight-Reading Bundle</div>"""
    for i, (src, cap, sb) in enumerate([(f"{work}/{gg}", "Your <i>guide</i> inside", "What leads each book, and how to use them"),
                                        (f"{work}/pg_f.png", "<i>Foundation</i> part page", "Trumpet 1: Level 1.5, two examples a page with a Focus note each"),
                                        (f"{work}/pg_b4.png", "<i>Book 4</i> part page", "Trumpet 1: Level 3 to 5, with key changes in the lead")], 1):
        open(os.path.join(work, f"p{i}.html"), "w").write(mock(src, cap, sb))
    pb.chromium([{"html": os.path.join(work, "cover.html"), "png": os.path.join(item, "cover.png")}] + [{"html": os.path.join(work, f"p{i}.html"), "png": os.path.join(item, f"preview-{i}.png")} for i in (1, 2, 3)])
    # ---- preview PDF: guide + two member pages, watermarked
    from pypdf import PdfReader, PdfWriter
    from reportlab.pdfgen import canvas
    w = PdfWriter()
    for src, pgs in [(gpdf, [1, 2]), (fl, [1, 2]), (b4, [2])]:
        r = PdfReader(src)
        for pg in pgs:
            page = r.pages[pg - 1]; W, H = float(page.mediabox.width), float(page.mediabox.height)
            buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=(W, H)); c.saveState(); c.setFillColorRGB(.4, .4, .4); c.setFillAlpha(.16)
            c.translate(W / 2, H / 2); c.rotate(35); c.setFont("Helvetica-Bold", min(W, H) / 5.2); c.drawCentredString(0, 0, "PREVIEW"); c.restoreState(); c.save(); buf.seek(0)
            page.merge_page(PdfReader(buf).pages[0]); w.add_page(page)
    pv = os.path.join(item, SLUG + "-PREVIEW.pdf"); w.write(open(pv, "wb"))
    # ---- listing
    total = sum(pages.values()) + len(PdfReader(gpdf).pages)
    members_txt = "\n".join(f"{i + 1}. {lab} ({lv}): {pages[k]:,} pages; {em}" for i, (k, _, lab, lv, em) in enumerate(MEMBERS))
    desc = f"""Does your band freeze when the music is new? This bundle gives you five full-band sight-reading books, 500 original examples from Level 1.5 to Level 5, each with a conductor score and 30 part books, so a middle school band can start at the beginning and a strong high school band can read in every key, in minor and the modes, and through key changes.

WHAT'S IN THE BUNDLE (ZIP, one folder per book)
{members_txt}

EACH BOOK HAS
• 100 original examples of about 32 bars, four sections (A to D), rehearsal letters, bar numbers, tempo, dynamics and a short "Focus" note for each
• A full conductor score (17 x 11 in, 30 staves) and 30 student part books (US Letter, two examples per page): Flute 1-2, Oboe 1-2, Bassoon 1-2, Clarinet 1-3, Bass Clarinet, Alto Sax 1-2, Tenor Sax, Baritone Sax, Trumpet 1-3, Horn 1-2, Trombone 1-3, Euphonium (bass and treble clef), Tuba, String Bass, Timpani, Mallets, Snare Drum and Bass Drum, Auxiliary Percussion
• Percussion written the way real band music is written: rudiments with stickings, rolls, flams and drags, drum-set style swing
• A contents table (number, level, style, key, meter, tempo)

THE SAVING
Bought separately the five books are $24.99 each ($124.95). The bundle is $85.00, a saving of ${SAVE:.2f} (about {round(SAVE / SUM * 100)}%). Each book is also sold separately.

THE MUSIC
All of the music is original; nothing is copied from existing pieces. The examples are generated by rule-based code and checked automatically for measure sums, ranges, transposition, chord and voice-leading rules, playing time and layout. There is no audio and no MusicXML in this product.

Made for concert bands from middle school to high school. Prints well in black and white. Licensed for one director's own ensembles (see the terms page); not for other directors or resale."""
    tj = dict(price=PRICE, license_price=PRICE, tax_code="Other Digital Goods - No Physical Media", grades=GRADES, subjects=["Music", "Instrumental Music"],
              tags=["Workbooks", "Printables", "Activities", "Assessment", "Lessons"], formats=["PDF"], pages=total,
              zip_contents=["00 START HERE - Bundle Guide.pdf"] + [f"{i + 1} {m[2]}/ (read-me, full score, 30 part books)" for i, m in enumerate(MEMBERS)],
              files=dict(product=SLUG + ".zip", preview=SLUG + "-PREVIEW.pdf", thumb1="cover.png", thumb2="preview-1.png", thumb3="preview-2.png", thumb4="preview-3.png"))
    json.dump(tj, open(os.path.join(item, "tpt.json"), "w"), indent=2)
    up = f"""# UPLOAD: Band Sight-Reading Bundle (TpT {FOLDER[:3]})

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`.

**Files to attach**
- Resource (digital download): `{SLUG}.zip` ({round(os.path.getsize(zp) / 1e6)} MB): the bundle guide plus one folder per book (read-me, full score, 30 part books). Members: {', '.join(m[1][:3] for m in MEMBERS)}.
- Thumbnails, in order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 x 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 5 watermarked pages (guide, two member pages).

## 1. Title

```
{TITLE}
```
({len(TITLE)} characters; the limit is 80.)

## 2. Description

```
{desc}
```

## 3. Price, grades, subjects, tags
$ {PRICE}; grades {', '.join(GRADES)}; subjects Music, Instrumental Music; tags {', '.join(tj['tags'])}. See `tpt.json`.
"""
    open(os.path.join(item, "UPLOAD.md"), "w").write(up)
    print("built", item, "zip MB", round(os.path.getsize(zp) / 1e6, 1), "title chars", len(TITLE), "pages", total)

if __name__ == "__main__": build()
