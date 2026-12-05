"""Three layout variants of the book cover, for iteration: python3 cover_variants.py outdir"""
import os, sys, json, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from covers import BOOKS, BARS, FONTS
HERE = os.path.dirname(os.path.abspath(__file__))
CSS = lambda col: f"""@font-face{{font-family:Oswald;font-weight:700;src:url(file://{FONTS}/oswald-latin-700-normal.woff2)}}
@font-face{{font-family:Oswald;font-weight:500;src:url(file://{FONTS}/oswald-latin-500-normal.woff2)}}
@font-face{{font-family:Oswald;font-weight:300;src:url(file://{FONTS}/oswald-latin-300-normal.woff2)}}
@page{{size:8.5in 11in;margin:0}}*{{box-sizing:border-box;margin:0}}
body{{width:8.5in;height:11in;background:{col};color:#fff;font-family:Oswald;text-transform:uppercase;position:relative;overflow:hidden}}"""

def A(book, inst, kind):  # left-aligned, title top, name tab well below, bars bottom
    h, lvl, col, dark = BOOKS[book]; bars = "".join(f'<i style="height:{b}%"></i>' for b in BARS)
    return f"""<!doctype html><meta charset="utf-8"><style>{CSS(col)}
.inst{{position:absolute;right:.7in;top:.5in;font-weight:700;font-size:23pt;letter-spacing:3pt}}
.t{{position:absolute;left:.7in;top:1.2in;font-weight:700;line-height:.92;font-size:128pt;letter-spacing:-1pt}}
.t small{{display:block;font-size:84pt}}
.book{{position:absolute;left:.7in;top:6.2in;background:#fff;color:{col};font-weight:700;font-size:54pt;letter-spacing:7pt;padding:8pt 26pt 0;line-height:1.15}}
.lvl{{position:absolute;left:.7in;top:7.65in;font-weight:500;font-size:20pt;letter-spacing:5pt}}
.kind{{position:absolute;left:.7in;top:8.1in;font-weight:300;font-size:15pt;letter-spacing:5pt}}
.bars{{position:absolute;left:.7in;right:.7in;bottom:.9in;height:1.4in;display:flex;align-items:flex-end;gap:7pt}}.bars i{{flex:1;background:{dark};border-radius:2pt}}
.foot{{position:absolute;left:.7in;bottom:.45in;font-weight:300;font-size:10pt;letter-spacing:2pt}}</style>
<div class="inst">{inst}</div><div class="t">Band<small>Sight-</small><small>Reading</small></div>
<div class="book">{h}</div><div class="lvl">{lvl} &nbsp;·&nbsp; 100 examples</div><div class="kind">{kind} &nbsp;·&nbsp; Full concert band</div>
<div class="bars">{bars}</div><div class="foot">&copy; 2026 Brian Lotze</div>"""

def B(book, inst, kind):  # full-bleed rising bars behind; text stacked at top; big instrument name at the foot
    h, lvl, col, dark = BOOKS[book]; bars = "".join(f'<i style="height:{12+b*0.62}%"></i>' for b in BARS)
    return f"""<!doctype html><meta charset="utf-8"><style>{CSS(col)}
.bars{{position:absolute;left:0;right:0;bottom:0;height:100%;display:flex;align-items:flex-end;gap:0}}.bars i{{flex:1;background:{dark};opacity:.55;border-left:5pt solid {col}}}
.top{{position:absolute;left:.7in;top:.65in;font-weight:500;font-size:13pt;letter-spacing:4pt}}
.t{{position:absolute;left:.7in;top:1.15in;font-weight:700;line-height:.88;font-size:92pt;letter-spacing:-1pt}}
.t{{font-size:112pt !important}}.t small{{display:block;font-weight:300;font-size:112pt}}.t em{{display:block;font-style:normal;font-weight:500;font-size:34pt;letter-spacing:8pt;line-height:1.3}}.sub{{position:absolute;left:.7in;top:4.7in;font-weight:500;font-size:22pt;letter-spacing:6pt}}
.book{{position:absolute;left:.7in;top:5.4in;font-weight:700;font-size:62pt;letter-spacing:8pt;border-top:5pt solid #fff;padding-top:14pt}}
.lvl{{position:absolute;left:.7in;top:6.85in;font-weight:500;font-size:20pt;letter-spacing:5pt}}
.inst{{position:absolute;left:.7in;right:.7in;bottom:1.0in;font-weight:700;font-size:44pt;letter-spacing:4pt;background:#fff;color:{col};height:.95in;padding:0 22pt 3.6pt;display:flex;align-items:center;line-height:1}}
.foot{{position:absolute;left:.7in;bottom:.45in;font-weight:300;font-size:10pt;letter-spacing:2pt}}</style>
<div class="bars">{bars}</div><div class="top">100 examples · Full concert band</div>
<div class="t"><em>The</em>Daily<small>Read</small></div><div class="sub">Band Sight-Reading</div><div class="book">{h}</div><div class="lvl">{lvl}</div>
<div class="inst" style="{'font-size:26pt;white-space:nowrap;' if len(inst) > 17 else ''}">{inst}</div><div class="foot">&copy; 2026 Brian Lotze</div>"""

def C(book, inst, kind):  # centred inside a white keyline frame, bars along the bottom of the frame
    h, lvl, col, dark = BOOKS[book]; bars = "".join(f'<i style="height:{b}%"></i>' for b in BARS)
    return f"""<!doctype html><meta charset="utf-8"><style>{CSS(col)}
.f{{position:absolute;inset:.45in;border:3pt solid #fff}}
.c{{position:absolute;left:.45in;right:.45in;text-align:center}}
.inst{{top:.9in;font-weight:700;font-size:22pt;letter-spacing:6pt}}
.t{{top:1.8in;font-weight:700;line-height:.9;font-size:120pt}}.t small{{display:block;font-size:68pt;letter-spacing:6pt;line-height:1.05;font-weight:500}}
.book{{top:5.45in;font-weight:700;font-size:56pt;letter-spacing:12pt;padding-left:12pt}}
.rule{{top:6.75in;margin:0 auto;width:1.6in;border-top:4pt solid #fff;left:0;right:0}}
.lvl{{top:7.0in;font-weight:500;font-size:20pt;letter-spacing:6pt}}.kind{{top:7.45in;font-weight:300;font-size:14pt;letter-spacing:5pt}}
.bars{{position:absolute;left:1.0in;right:1.0in;bottom:1.0in;height:1.3in;display:flex;align-items:flex-end;gap:6pt}}.bars i{{flex:1;background:{dark};border-radius:2pt}}
.foot{{bottom:.62in;font-weight:300;font-size:9.5pt;letter-spacing:2pt}}</style>
<div class="f"></div><div class="c inst">{inst}</div><div class="c t">Band<small>Sight-Reading</small></div>
<div class="c book">{h}</div><div class="c rule"></div><div class="c lvl">{lvl} &nbsp;·&nbsp; 100 examples</div><div class="c kind">{kind} &nbsp;·&nbsp; Full concert band</div>
<div class="bars">{bars}</div><div class="c foot">&copy; 2026 Brian Lotze</div>"""

if __name__ == "__main__":
    out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True); tmp = tempfile.mkdtemp(); jobs = []
    for v, fn in (("A", A), ("B", B), ("C", C)):
        for nm, inst, kind in (("Flute_1", "Flute 1", "Student part book"), ("Score", "Conductor score", "Conductor score")):
            h = os.path.join(tmp, f"{v}{nm}.html"); open(h, "w").write(fn("Foundation", inst, kind))
            jobs.append({"html": h, "pdf": os.path.join(out, f"{nm}-cover-{v}.pdf")})
    open(os.path.join(tmp, "jobs.json"), "w").write(json.dumps(jobs))
    subprocess.run(["node", os.path.join(HERE, "render_covers.js"), os.path.join(tmp, "jobs.json")], check=True, cwd=HERE)

def all_books(outdir):
    """The chosen design (B) for every book: Score-cover.pdf and one cover per part book -> <outdir>/<Book>/..."""
    from covers import instrument_text
    from core import PARTS
    out = os.path.abspath(outdir); tmp = tempfile.mkdtemp(); jobs = []
    for book in BOOKS:
        d = os.path.join(out, book.replace(" ", "_")); os.makedirs(os.path.join(d, "parts"), exist_ok=True)
        h = os.path.join(tmp, f"{len(jobs)}.html"); open(h, "w").write(B(book, "Conductor score", "")); jobs.append({"html": h, "pdf": os.path.join(d, "Score-cover.pdf")})
        for p in PARTS:
            if p.name.startswith("Bass Drum"): continue
            nm = "Snare Drum &amp; Bass Drum" if p.name.startswith("Snare") else instrument_text(p.name)
            import re; fn = ("Snare_Drum_Bass_Drum" if p.name.startswith("Snare") else re.sub(r"[^A-Za-z0-9]+", "_", nm.replace("♭", "b")).strip("_")) + ".pdf"
            h = os.path.join(tmp, f"{len(jobs)}.html"); open(h, "w").write(B(book, nm, "")); jobs.append({"html": h, "pdf": os.path.join(d, "parts", fn)})
    open(os.path.join(tmp, "jobs.json"), "w").write(json.dumps(jobs))
    subprocess.run(["node", os.path.join(HERE, "render_covers.js"), os.path.join(tmp, "jobs.json")], check=True, cwd=HERE)
    print(len(jobs), "covers in", out)
