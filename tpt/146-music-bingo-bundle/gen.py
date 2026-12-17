#!/usr/bin/env python3
"""Music Bingo Bundle (TpT 146): GROWING ZIP bundle of bingo sets 103, 106, 107, 139, 144, with its own guide, cover, previews and listing files.

    python3 gen.py            build everything into this folder
    python3 gen.py --check    verify the ZIP (every member PDF byte-identical to its source), guide, previews, images, tpt.json

Member folders are only read, never written. Only the product PDF of each member goes in the ZIP (no previews, QA.md, gen.py or build dirs).
When a sixth set joins, add it to MEMBERS, raise PRICE (see PRICE note), rerun gen.py and --check, then edit UPLOAD.md's title/description lists.
"""
import hashlib, importlib.util, json, os, subprocess, sys, zipfile
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

_spec = importlib.util.spec_from_file_location("g8", os.path.join(TPT, "008-dmp1-beat-from-nothing", "gen.py"))
g8 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(g8)

STORE, BRAND, YEAR = "Brian Lotze", "Hudson Beat", 2026
ACCENT = "#7A3FA0"   # plum: this bundle's single accent (members use amber, teal, orange, icy blue)
TITLE = "Music Bingo Bundle"
FOLDER = "Music Bingo Bundle - Hudson Beat"
SLUG = "music-bingo-bundle"
GUIDE_NAME = "00 START HERE - Bundle Guide.pdf"
ZIP = os.path.join(HERE, f"{SLUG}.zip")
GUIDE = os.path.join(HERE, "bundle-guide.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
BANNED = ["Blind Brook", "BBHS", "blindbrook", "Google Classroom", " AI ", "artificial intelligence"]

# (number, folder, file stem, short name, price, grades text, what it drills, tab label)
MEMBERS = [
    (1, "103-music-note-bingo-treble-bass-clef", "music-note-bingo-treble-bass-clef", "Music Note Bingo: Treble and Bass Clef", 5.00, "3-6", "naming notes on the staff", "Notes"),
    (2, "106-music-symbols-and-terms-bingo", "music-symbols-and-terms-bingo", "Music Symbols and Terms Bingo", 5.25, "2-6", "dynamics, tempo words, repeat signs and notation symbols", "Symbols"),
    (3, "107-rhythm-bingo-quarter-eighth-half-notes", "rhythm-bingo-quarter-eighth-half-notes", "Rhythm Bingo: Quarter, Eighth and Half Notes", 4.50, "K-3", "clapping and reading simple rhythms and rests", "Rhythm"),
    (4, "139-valentines-day-music-bingo", "valentines-day-music-bingo", "Valentine's Day Music Bingo", 4.50, "2-5", "rhythms, symbols and tempo words (Valentine's Day theme)", "Valentine's"),
    (5, "144-instrument-families-bingo", "instrument-families-bingo", "Instrument Families Bingo", 5.00, "1-5", "sorting instruments into strings, woodwinds, brass and percussion", "Instruments"),
]
BOARDS_EACH = 30
SUM = round(sum(m[4] for m in MEMBERS), 2)       # 24.25
PRICE = 16.00                                    # 34.0% off. PRICE note: when a set joins, add that set's price x 0.66 (rounded to .00/.50)
OFF = round(100 * (1 - PRICE / SUM))             # 34
SAVE = round(SUM - PRICE, 2)                     # 8.25
BOARDS = BOARDS_EACH * len(MEMBERS)              # 150


def src_pdf(m): return os.path.join(TPT, m[1], f"{m[2]}.pdf")
def prev_pdf(m): return os.path.join(TPT, m[1], f"{m[2]}-PREVIEW.pdf")
def cover_png(m): return os.path.join(TPT, m[1], "cover.png")
def folder_name(m): return f"{m[0]} {m[3].replace(':', ' -')}"
def npages(p):
    from pypdf import PdfReader
    return len(PdfReader(p).pages)
def pages_of(m): return npages(src_pdf(m))
def money(x): return f"${x:.2f}"
def sha(p):
    with open(p, "rb") as f: return hashlib.sha256(f.read()).hexdigest()
def sources():
    return [(f"{folder_name(m)}/{m[2]}.pdf", src_pdf(m)) for m in MEMBERS]


CSS = g8.CSS.replace(g8.ACCENT, ACCENT) + """
.tiles { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14pt; width: 100%; }
.tiles img { width: 100%; height: auto; aspect-ratio: 1; border: 1.4pt solid #000; display: block; }
.tree { font-size: 9pt; line-height: 1.5; border: 1.4pt solid #000; border-radius: 8pt; padding: 8pt 12pt; }
.tree b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .02em; }
.tree .f { padding-left: 18pt; color: #222; }
.ribbon { display: inline-block; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 26pt; padding: 4pt 18pt 6pt; letter-spacing: .04em; }
""".replace("ACCENT", ACCENT)
COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"
def foot(n): return f'<div class="foot"><span>{COPY}</span><span>Page {n}</span></div>'
def wm(on): return '<div class="wm">PREVIEW</div>' if on else ""

def page(sub, tag, tagsub, inner, n, watermark=False):
    top = (f'<div class="top"><div class="t">{escape(TITLE)}<small>{sub}</small></div>'
           f'<div class="tag"><div class="lv">{tag}</div><div class="ln">{tagsub}</div></div></div>')
    return f'<section class="page">{wm(watermark)}{top}<div class="main">{inner}</div>{foot(n)}</section>'

def covers_row():
    return '<div class="tiles">' + "".join(f'<img src="{cover_png(m)}">' for m in MEMBERS) + '</div>'

def cover_page():
    return (f'<section class="page cover"><div class="store">{BRAND}</div><div style="width:100%;margin-top:.2in;flex:none">{covers_row()}</div>'
            f'<div class="ctitle"><div class="a">Music</div><div class="b">Bingo Bundle</div>'
            f'<div class="c">Bundle guide · {len(MEMBERS)} bingo sets · {BOARDS} boards</div></div>'
            f'<div class="cband">Grades K–6 <em>·</em> {len(MEMBERS)} sets <em>·</em> {sum(pages_of(m) for m in MEMBERS)} pages</div></section>')

def sets_page(n, watermark=False):
    rows = "".join(f'<tr><td><b>{m[0]}</b></td><td><b>{escape(m[3])}</b></td><td>{m[5]}</td><td>{escape(m[6])}</td><td>{BOARDS_EACH}</td><td>{pages_of(m)}</td></tr>' for m in MEMBERS)
    tot = sum(pages_of(m) for m in MEMBERS)
    inner = (f'<p>Five ready-to-print bingo games, one PDF each. Every set has {BOARDS_EACH} different boards, calling cards with the answers, teacher notes, a how-to-play page, blank boards and a tie rule. '
             f'Print, call, cover, repeat: nothing to prep but the printer.</p>'
             f'<table class="t"><tr><th>#</th><th>Game</th><th>Grades</th><th>Students practise</th><th>Boards</th><th>Pages</th></tr>{rows}'
             f'<tr><td></td><td><b>Total</b></td><td></td><td></td><td><b>{BOARDS}</b></td><td><b>{tot}</b></td></tr></table>'
             f'<h2 class="s">Which game when?</h2>'
             f'<ul><li><b>Kindergarten to Grade 3:</b> Rhythm Bingo (K-3) and Instrument Families Bingo (Level 1, grades 1-3).</li>'
             f'<li><b>Grades 2-5:</b> Music Symbols and Terms Bingo, Valentine\'s Day Music Bingo and Instrument Families Level 2.</li>'
             f'<li><b>Grades 3-6:</b> Music Note Bingo, for note names in treble and bass clef.</li>'
             f'<li>Valentine\'s Day Music Bingo is the only seasonal set; the other four work all year.</li></ul>'
             f'<h2 class="s">This bundle grows</h2><p>More bingo sets will be added to this bundle. The bundle price rises when a set is added, so the price you pay is the price for the sets listed here.</p>')
    return page("The five bingo sets", "GUIDE", "Teacher", inner, n, watermark)

def folder_page(n, watermark=False):
    tree = f'<b>{FOLDER}</b><br><span class="f">{GUIDE_NAME}</span><br>'
    for m in MEMBERS:
        tree += f'<b>&nbsp;&nbsp;{escape(folder_name(m))}</b><br><span class="f">&nbsp;&nbsp;{m[2]}.pdf</span><br>'
    inner = (f'<div class="cols"><div><div class="tree">{tree}</div></div><div>'
             f'<h2 class="s">In every game PDF</h2>'
             f'<ul><li><b>Teacher notes and How to Play:</b> ways to call, game variations and a tie rule.</li>'
             f'<li><b>Calling list and answer pages:</b> tick boxes as you call.</li>'
             f'<li><b>Calling cards:</b> print, cut and draw.</li>'
             f'<li><b>{BOARDS_EACH} bingo boards,</b> one per page, no two alike.</li>'
             f'<li><b>Blank boards</b> for students to make their own.</li></ul>'
             f'<h2 class="s">How to start</h2><ol><li>Open the folder for the game you want.</li>'
             f'<li>Read the teacher notes and How to Play pages.</li>'
             f'<li>Print the boards (one per student or pair) and the calling cards, and find something to use as markers.</li>'
             f'<li>Draw a card, read it or show it, and let students find and cover it.</li></ol>'
             f'<h2 class="s">What you supply</h2>'
             f'<ul><li>A printer and markers (paper squares, counters or crayons).</li><li>No devices, recordings or music reading by you are needed to run the games.</li>'
             f'<li>Everything prints well in black and white.</li></ul></div></div>')
    return page("What is in the ZIP", "GUIDE", "Folder map", inner, n, watermark)

def terms_page(n):
    return (f'<section class="page"><div class="top"><div class="t">Terms of Use<small>Thank you for your purchase!</small></div></div>'
            f'<div class="main"><p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use all the games in this bundle with their own students.</p>'
            f'<h2 class="s">You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Leave the pages for a substitute teacher who teaches your own students.</li></ul>'
            f'<h2 class="s">You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public website, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2 class="s">Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers.</p>'
            f'<h2 class="s">Credits</h2><ul><li>Games, boards, calling cards and notation: original work by {STORE}, {BRAND}. Each game\'s own terms page applies to its file.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li></ul>'
            f'<div style="flex:1"></div></div>{foot(n)}</section>')

def html_doc(pages, title):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title><style>{g8.font_css(BUILD)}{CSS}</style></head><body>{"".join(pages)}</body></html>')

SQ_CSS = g8.SQ_CSS.replace(g8.ACCENT, ACCENT) + """
.sq .blk { position: absolute; left: 0; right: 0; top: 330px; height: 330px; background: %ACC%; }
.sq .cv { position: absolute; border: 3px solid #000; box-shadow: 8px 8px 0 #000; background: #fff; }
.sq .cv img { display: block; width: 100%; }
.sq .rib { position: absolute; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .05em; text-align: center; }
.sq .rib.a { background: #fff; color: #000; border: 3px solid #000; }
""".replace("%ACC%", ACCENT)

def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{g8.font_css(BUILD)}html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{g8.FONT_PRIME}{body}</body></html>')

def cover_square():
    # collage: five member covers (3 + 2) over a plum block, SAVE ribbon, two count badges, title
    W = 235
    pos = [(70, 92, -3), (382, 80, 2), (695, 92, -2), (228, 338, 2), (538, 338, -3)]
    cv = "".join(f'<div class="cv" style="left:{x}px;top:{y}px;width:{W}px;transform:rotate({r}deg)"><img src="{cover_png(m)}"></div>' for m, (x, y, r) in zip(MEMBERS, pos))
    badge = lambda x, big, small, r: (f'<div class="rib a" style="left:{x}px;top:372px;width:150px;padding:10px 0 12px;transform:rotate({r}deg);z-index:5">'
                                      f'<div style="font-size:78px;line-height:.9">{big}</div><div style="font-size:30px;line-height:1.05">{small}</div></div>')
    return sq_doc(
        f'<div class="sq"><div class="store" style="margin-top:26px">{BRAND}</div><div class="blk" style="top:60px;height:540px"></div>{cv}'
        f'{badge(32, len(MEMBERS), "BINGO<br>SETS", -4)}{badge(818, BOARDS, "BOARDS", 4)}'
        f'<div class="rib" style="right:-34px;top:34px;width:290px;padding:6px 0 10px;font-size:42px;transform:rotate(12deg);z-index:6">SAVE {OFF}%</div>'
        f'<div class="hd" style="position:absolute;top:618px;font-size:136px;width:100%">Music Bingo</div>'
        f'<div class="hd" style="position:absolute;top:740px;font-size:136px;width:100%">Bundle</div>'
        f'<div class="sub" style="position:absolute;top:872px;font-size:27px;width:100%">Notes · Symbols · Rhythm · Instruments · Valentine\'s</div>'
        f'<div class="band">Grades K–6 <em>·</em> {len(MEMBERS)} games <em>·</em> {sum(pages_of(m) for m in MEMBERS)} pages</div></div>')

def shot(img, w, wmsize=60):
    return f'<div class="shot" style="width:{w}px"><img src="{img}"><div class="swm" style="font-size:{wmsize}px">PREVIEW</div></div>'

def preview_1():
    top = "".join(f'<div style="width:262px"><div class="shot" style="box-shadow:6px 6px 0 #000"><img src="{cover_png(m)}"></div>'
                  f'<div class="lbl" style="font-size:19px;margin-top:10px">{escape(m[7])}<span>Grades {m[5]} · {pages_of(m)} pp</span></div></div>' for m in MEMBERS[:3])
    bot = "".join(f'<div style="width:262px"><div class="shot" style="box-shadow:6px 6px 0 #000"><img src="{cover_png(m)}"></div>'
                  f'<div class="lbl" style="font-size:19px;margin-top:10px">{escape(m[7])}<span>Grades {m[5]} · {pages_of(m)} pp</span></div></div>' for m in MEMBERS[3:])
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:62px;margin-top:20px">Five bingo games, one download</div>'
        f'<div class="sub" style="font-size:26px;margin-top:6px">Each game is a print-and-play PDF with {BOARDS_EACH} boards</div>'
        f'<div style="display:flex;gap:42px;margin-top:24px">{top}</div><div style="display:flex;gap:42px;margin-top:16px">{bot}</div>'
        f'<div class="band">{BOARDS} boards <em>·</em> {sum(pages_of(m) for m in MEMBERS)} pages <em>·</em> save {OFF}%</div></div>')

def preview_2(a, b):
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:74px;margin-top:20px">Pick the right game fast</div>'
        f'<div class="sub" style="font-size:27px;margin-top:8px">A start-here guide with grades, pages and a folder per game</div>'
        f'<div style="display:flex;gap:40px;margin-top:50px;align-items:flex-start">{shot(a, 400, 54)}{shot(b, 400, 54)}</div>'
        f'<div class="band">Start-here guide <em>·</em> one folder per game</div></div>')

def preview_3(imgs):
    cells = "".join(f'<div style="width:226px">{shot(i, 226, 34)}<div class="lbl" style="font-size:18px;margin-top:8px">{lab}</div></div>' for i, lab in imgs)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:70px;margin-top:20px">Real pages from the games</div>'
        f'<div class="sub" style="font-size:27px;margin-top:8px">Boards and calling cards from the games</div>'
        f'<div style="display:grid;grid-template-columns:repeat(3,226px);gap:20px 60px;margin-top:26px">{cells}</div>'
        f'<div class="band">Boards <em>·</em> calling cards <em>·</em> answer pages</div></div>')

# ---------------------------------------------------------------- build
def node_env():
    env = dict(os.environ)
    if not env.get("NODE_PATH"):
        env["NODE_PATH"] = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    return env
def render(jobs):
    p = os.path.join(BUILD, "jobs.json")
    with open(p, "w") as f: json.dump(jobs, f)
    subprocess.run(["node", RENDER_JS, p], check=True, env=node_env())
def write(name, txt):
    p = os.path.join(BUILD, name)
    with open(p, "w") as f: f.write(txt)
    return p
def pdf_png(src, n, out, res):
    subprocess.run(["pdftoppm", "-png", "-r", str(res), "-f", str(n), "-l", str(n), "-singlefile", src, os.path.join(BUILD, out)], check=True)

TOTAL_PAGES = None
def total_pages(): return 4 + sum(pages_of(m) for m in MEMBERS)

def tpt_json():
    return {
        "price": f"{PRICE:.2f}", "license_price": f"{PRICE:.2f}",
        "tax_code": "Other Digital Goods - No Physical Media",
        "grades": ["2nd-grade", "3rd-grade", "4th-grade", "5th-grade"],
        "subjects": ["Music", "Instrumental Music"],
        "tags": ["Games", "Activities", "Centers", "Printables"],
        "formats": ["PDF"],
        "pages": total_pages(),
        "zip_contents": [GUIDE_NAME] + [p for p, _ in sources()],
        "files": {"product": os.path.basename(ZIP), "preview": os.path.basename(PREVIEW_PDF), "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }

def make_zip():
    if os.path.exists(ZIP): os.remove(ZIP)
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for name, src in [(GUIDE_NAME, GUIDE)] + sources():
            zi = zipfile.ZipInfo(f"{FOLDER}/{name}", date_time=(2026, 12, 17, 12, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            with open(src, "rb") as fh: z.writestr(zi, fh.read())

def build():
    from pypdf import PdfReader, PdfWriter
    os.makedirs(BUILD, exist_ok=True)
    guide = write("guide.html", html_doc([cover_page(), sets_page(2), folder_page(3), terms_page(4)], TITLE + " Guide"))
    prev = write("guide-prev.html", html_doc([sets_page(2, True), folder_page(3, True)], "Preview"))
    gp = os.path.join(BUILD, "guide-prev.pdf")
    render([{"html": guide, "pdf": GUIDE}, {"html": prev, "pdf": gp}])
    w = PdfWriter()
    for p in PdfReader(gp).pages: w.add_page(p)
    for mi, pg in ((0, 1), (4, 1)):   # real, already-watermarked member pages: 103 board page, 144 board page
        w.add_page(PdfReader(prev_pdf(MEMBERS[mi])).pages[pg])
    with open(PREVIEW_PDF, "wb") as f: w.write(f)
    make_zip()
    pdf_png(GUIDE, 2, "g2", 100); pdf_png(GUIDE, 3, "g3", 100)
    shots = [(0, 1, "Notes · board"), (1, 1, "Symbols · board"), (2, 1, "Rhythm · cards"),
             (3, 2, "Valentine's · cards"), (4, 2, "Instruments · cards"), (1, 2, "Symbols · cards")]
    imgs = []
    for mi, pg, lab in shots:
        name = f"m{mi}p{pg}"
        pdf_png(prev_pdf(MEMBERS[mi]), pg + 1, name, 70)
        imgs.append((f"{name}.png", lab))
    sq = [write("cover.html", cover_square()), write("p1.html", preview_1()),
          write("p2.html", preview_2("g2.png", "g3.png")), write("p3.html", preview_3(imgs))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(os.path.join(HERE, "tpt.json"), "w") as f:
        json.dump(tpt_json(), f, indent=2, ensure_ascii=False); f.write("\n")
    print("built guide, preview PDF, ZIP, cover, 3 previews, tpt.json")

# ---------------------------------------------------------------- check
def pdf_text(p): return subprocess.run(["pdftotext", "-layout", p, "-"], capture_output=True, text=True).stdout

def check():
    from pypdf import PdfReader
    from PIL import Image
    errs = []
    with zipfile.ZipFile(ZIP) as z:
        names = z.namelist()
        want = {f"{FOLDER}/{GUIDE_NAME}": sha(GUIDE)}
        for name, src in sources(): want[f"{FOLDER}/{name}"] = sha(src)
        for n, h in want.items():
            if n not in names: errs.append(f"missing in ZIP: {n}")
            elif hashlib.sha256(z.read(n)).hexdigest() != h: errs.append(f"ZIP copy differs from source: {n}")
        if set(names) - set(want): errs.append(f"unexpected ZIP entries: {sorted(set(names) - set(want))}")
        if len(names) != 1 + len(MEMBERS): errs.append(f"ZIP has {len(names)} entries")
    for m in MEMBERS:
        kj = json.load(open(os.path.join(TPT, m[1], "tpt.json")))
        if abs(float(kj["price"]) - m[4]) > 1e-9: errs.append(f"{m[1]}: price {kj['price']} != {m[4]}")
        if kj["pages"] != pages_of(m): errs.append(f"{m[1]}: tpt.json pages {kj['pages']} != pdf {pages_of(m)}")
        up = open(os.path.join(TPT, m[1], "UPLOAD.md")).read()
        if "30 different boards" not in up and "30 bingo boards" not in up: errs.append(f"{m[1]}: cannot confirm {BOARDS_EACH} boards")
    if SUM != 24.25 or not (0.30 <= 1 - PRICE / SUM <= 0.35): errs.append(f"price {PRICE} not 30-35% under {SUM}")
    if PRICE != int(PRICE) and PRICE * 2 != int(PRICE * 2): errs.append("price must end .00 or .50")
    if len(PdfReader(GUIDE).pages) != 4: errs.append("guide must be 4 pages")
    if len(PdfReader(PREVIEW_PDF).pages) != 4: errs.append("preview PDF must be 4 pages")
    for p in (GUIDE, PREVIEW_PDF):
        for pg in PdfReader(p).pages:
            if abs(float(pg.mediabox.width) - 612) > 2 or abs(float(pg.mediabox.height) - 792) > 2: errs.append(f"{os.path.basename(p)}: not US Letter")
        for ln in subprocess.run(["pdffonts", p], capture_output=True, text=True).stdout.splitlines()[2:]:
            if ln.split() and "yes" not in ln: errs.append(f"{os.path.basename(p)}: font not embedded: {ln.strip()}")
    txt = " ".join(pdf_text(GUIDE).split()).lower()
    for m in MEMBERS:
        key = m[3].split(":")[0].lower()
        if key.replace("'", "’") not in txt and key not in txt: errs.append(f"guide lacks {m[3]}")
    for b in BANNED:
        for p in (GUIDE, PREVIEW_PDF, os.path.join(HERE, "UPLOAD.md"), os.path.join(HERE, "tpt.json")):
            if os.path.exists(p) and b.lower() in (" " + (pdf_text(p) if p.endswith(".pdf") else open(p).read()) + " ").lower(): errs.append(f"banned {b!r} in {os.path.basename(p)}")
    for p in [COVER_PNG] + PREVIEW_PNGS:
        if Image.open(p).size != (2000, 2000): errs.append(f"{os.path.basename(p)} not 2000x2000")
        if os.path.getsize(p) > 4 * 1024 * 1024: errs.append(f"{os.path.basename(p)} over 4 MB")
    tj = json.load(open(os.path.join(HERE, "tpt.json")))
    if tj["price"] != f"{PRICE:.2f}": errs.append("tpt.json price differs")
    if tj["pages"] != total_pages(): errs.append("tpt.json pages differ")
    for f in tj["files"].values():
        if not os.path.exists(os.path.join(HERE, f)): errs.append(f"tpt.json file missing: {f}")
    up = os.path.join(HERE, "UPLOAD.md")
    if os.path.exists(up):
        u = open(up).read()
        t = u.split("## 1. Title")[1].split("```")[1].strip()
        if len(t) > 80: errs.append(f"title {len(t)} chars")
        if "Valentine" in t: errs.append("title has a holiday word")
        for m in MEMBERS:
            if f"{pages_of(m)} pages" not in u: errs.append(f"UPLOAD.md lacks {m[1]} page count")
        for s in (money(SAVE), f"{OFF}%", money(PRICE), money(SUM)):
            if s not in u: errs.append(f"UPLOAD.md lacks {s}")
    st = subprocess.run(["git", "status", "--porcelain", "--"] + [os.path.join(TPT, m[1]) for m in MEMBERS], capture_output=True, text=True, cwd=TPT).stdout
    if st.strip(): errs.append("member folders have uncommitted changes:\n" + st)
    if errs:
        print("CHECK FAILED"); print("\n".join(" - " + e for e in errs)); sys.exit(1)
    print(f"CHECK OK: ZIP {1 + len(MEMBERS)} entries (guide + {len(MEMBERS)} member PDFs, SHA-256 identical to sources); ${PRICE:.2f} is {100 * (1 - PRICE / SUM):.1f}% under ${SUM:.2f}; "
          f"{total_pages()} pages; guide 4 pp, preview 4 pp, images 2000x2000; ZIP {os.path.getsize(ZIP) / 1048576:.1f} MB; member folders unchanged.")

if __name__ == "__main__":
    check() if "--check" in sys.argv else build()
