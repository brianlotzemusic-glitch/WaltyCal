"""Book covers for the PDFs (US Letter portrait): the same design in a different colour for each of the five books.
   python3 covers.py [outdir]  ->  <outdir>/<Book>/Cover.pdf and Cover.png for the book, plus one cover per part book and the score."""
import os, sys, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import PARTS

FONTS = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "fonts"))
BOOKS = {  # name: (heading, level text, colour, dark shade)
 "Foundation": ("Foundation", "Level 1.5 to 3", "#D9412F", "#9C2A1C"),
 "Book 1": ("Book 1", "Level 3 to 5", "#1F6FB5", "#134A7C"),
 "Book 2": ("Book 2", "Level 3 to 5", "#2E8B57", "#1D5E3A"),
 "Book 3": ("Book 3", "Level 3 to 5", "#7B3FA0", "#512A6B"),
 "Book 4": ("Book 4", "Level 3 to 5", "#D9731B", "#9A500F"),
}
# bars that grow from left to right with some variation (the students' growth over the year); heights in % of the strip
_J = [0, 6, -4, 8, -6, 3, -8, 5, -3, 7, -9, 4, -5, 6, -7, 3, -4, 5, -6, 0]
BARS = [max(14, min(100, round(16 + 84 * i / (len(_J) - 1) + _J[i]))) for i in range(len(_J))]

def html(book, subtitle, kind, inst=''):
    head, level, col, dark = BOOKS[book]
    bars = "".join(f'<i style="height:{h}%"></i>' for h in BARS)
    return f"""<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:Oswald;font-weight:700;src:url(file://{FONTS}/oswald-latin-700-normal.woff2)}}
@font-face{{font-family:Oswald;font-weight:500;src:url(file://{FONTS}/oswald-latin-500-normal.woff2)}}
@font-face{{font-family:Oswald;font-weight:300;src:url(file://{FONTS}/oswald-latin-300-normal.woff2)}}
@page{{size:8.5in 11in;margin:0}}*{{box-sizing:border-box;margin:0}}
body{{width:8.5in;height:11in;background:{col};color:#fff;font-family:Oswald;text-transform:uppercase;position:relative;overflow:hidden}}
.store{{position:absolute;left:.7in;right:.7in;top:.55in;display:flex;justify-content:space-between;align-items:flex-end;font-weight:500;font-size:13pt;letter-spacing:3pt;border-bottom:3pt solid #fff;padding-bottom:10pt}}.inst{{font-weight:700;font-size:21pt;letter-spacing:3pt;text-align:right}}
.t{{position:absolute;left:.7in;top:1.35in;font-weight:700;line-height:.9;font-size:112pt;letter-spacing:-1pt}}
.t small{{display:block;font-size:76pt;letter-spacing:-1pt}}
.book{{position:absolute;left:.7in;top:5.05in;background:#fff;color:{col};font-weight:700;font-size:58pt;letter-spacing:6pt;padding:6pt 26pt 0 26pt;line-height:1.15}}
.lvl{{position:absolute;left:.7in;top:6.25in;font-weight:500;font-size:22pt;letter-spacing:5pt}}
.sub{{position:absolute;left:.7in;right:.7in;top:6.95in;font-weight:700;font-size:{ '34pt' if len(subtitle) < 22 else '26pt' };letter-spacing:3pt;line-height:1.15;color:#fff;border-left:8pt solid #fff;padding-left:16pt}}
.sub span{{display:block;font-weight:300;font-size:15pt;letter-spacing:4pt;margin-top:6pt}}
.bars{{position:absolute;left:.7in;right:.7in;bottom:1.15in;height:1.3in;display:flex;align-items:flex-end;gap:7pt}}
.bars i{{flex:1;background:{dark};display:block;border-radius:2pt}}
.foot{{position:absolute;left:.7in;right:.7in;bottom:.5in;font-weight:300;font-size:10.5pt;letter-spacing:2pt;display:flex;justify-content:space-between;border-top:2pt solid #fff;padding-top:8pt}}
</style>
<div class="store"><span>100 examples &nbsp;·&nbsp; Full concert band</span><span class="inst">{inst}</span></div>
<div class="t">Band<small>Sight-</small><small>Reading</small></div>
<div class="book">{head}</div><div class="lvl">{level}</div>
<div class="sub">{subtitle}<span>{kind}</span></div>
<div class="bars">{bars}</div>
<div class="foot"><span>&copy; 2026 Brian Lotze</span><span>For one director's own ensembles</span></div>"""

def instrument_text(name):
    return name.replace(" in Bb", " in B♭").replace(", Bb)", ", B♭)")

def render(jobs, outdir):
    """jobs: list of (relative path without extension, book, subtitle, kind); HTML files are written, then Chromium (node) prints them to PDF"""
    import tempfile
    tmp = tempfile.mkdtemp(prefix="covers-"); todo = []
    for i, (rel, book, sub, kind) in enumerate(jobs):
        os.makedirs(os.path.dirname(os.path.join(outdir, rel)), exist_ok=True)
        inst = sub if kind == 'Student part book' and not sub.startswith('Student') else ('Conductor score' if sub.startswith('Conductor') else 'All instruments'); h = os.path.join(tmp, f"{i}.html"); open(h, "w").write(html(book, 'Conductor score' if inst == 'Conductor score' else 'Student part book', '', inst))
        todo.append({"html": h, "pdf": os.path.abspath(os.path.join(outdir, rel + ".pdf")), **({"png": os.path.abspath(os.path.join(outdir, rel + ".png"))} if rel.endswith("Cover") else {})})
    open(os.path.join(tmp, "jobs.json"), "w").write(json.dumps(todo))
    subprocess.run(["node", os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_covers.js"), os.path.join(tmp, "jobs.json")], check=True, cwd=os.path.dirname(os.path.abspath(__file__)))

def main(outdir):
    jobs = []
    for book in BOOKS:
        jobs.append((f"{book}/Cover", book, "Student part book", "Sight-reading for full concert band"))
        jobs.append((f"{book}/Score-cover", book, "Conductor score", "Full score, 30 staves"))
        for p in PARTS:
            if p.name.startswith("Bass Drum"): continue
            nm = "Snare Drum, Bass Drum &amp; Aux Percussion" if p.name.startswith("Snare") else instrument_text(p.name)
            jobs.append((f"{book}/parts/" + nm.replace(" &amp; ", "-").replace(", ", "-").replace(" ", "_").replace("(", "").replace(")", ""), book, nm, "Student part book"))
    render(jobs, outdir); print(len(jobs), "covers in", outdir)
if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "110-band-sight-reading-pilot-2", "covers"))
