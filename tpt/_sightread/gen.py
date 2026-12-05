"""Build the pilot folder: run every automatic check (refuse to engrave on any failure), engrave score + parts with LilyPond, then verify the PDFs
(page counts, no LilyPond warnings, ink clear of the page margins). Nothing here touches TpT.   python3 gen.py"""
import sys, os, shutil, glob, subprocess, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from checks import *
from sets import get_set
_SET = sys.argv[1] if len(sys.argv) > 1 else 'pilot2'
PIECES, _FOLDER = get_set(_SET)
import numpy as np
from PIL import Image

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", _FOLDER))
WORK = "/tmp/sr_gen"

def pdf_pages(p): return int(next(l.split()[1] for l in subprocess.run(["pdfinfo", p], capture_output=True, text=True).stdout.splitlines() if l.startswith("Pages:")))

def margin_problems(pdf, min_mm=9):
    """render each page, report any page whose ink comes closer than min_mm to an edge"""
    d = os.path.join(WORK, "px"); os.makedirs(d, exist_ok=True); base = os.path.join(d, os.path.basename(pdf)[:-4])
    subprocess.run(["pdftoppm", "-r", 50, "-gray", pdf, base], check=True) if False else subprocess.run(["pdftoppm", "-r", "50", "-gray", pdf, base], check=True)
    bad = []
    for f in sorted(glob.glob(base + "-*.pgm")) + sorted(glob.glob(base + "-*.png")):
        a = np.array(Image.open(f).convert("L")); h, w = a.shape; px = int(min_mm / 25.4 * 50)
        ink = a < 200
        for nm, sl in (("top", ink[:px, :]), ("bottom", ink[h - px:, :]), ("left", ink[:, :px]), ("right", ink[:, w - px:])):
            if sl.any(): bad.append(f"{os.path.basename(f)}: ink within {min_mm} mm of the {nm} edge")
        os.remove(f)
    return bad

PER_PAGE = 2
PART_PAGES = sum(-(-sum(1 for P in PIECES if P.book == y) // PER_PAGE) for y in sorted({P.book for P in PIECES}))

os.makedirs(OUT, exist_ok=True)

def main():
    shutil.rmtree(WORK, ignore_errors=True); os.makedirs(WORK)
    report = []; builts = []; asgs = []; fails = 0
    for P in PIECES:
        b = build(P); asg, errs = assign_all(b); res = run_all(b, asg)
        report.append(f"## #{P.num} {P.title}  ({P.book}, Level {P.level}, {len(b.bars)} bars)")
        for e in errs: report.append(f"- ASSIGN PROBLEM: {e}"); fails += 1
        for nm, bad in res:
            report.append(f"- {'PASS' if not bad else 'FAIL'}: {nm}")
            for x in bad[:10]: report.append(f"    - {x}"); fails += 1
        report.append(""); builts.append(b); asgs.append(asg)
    if fails: print("\n".join(report)); sys.exit(f"{fails} automatic-check failures: nothing engraved")
    jobs = []
    CH = 10                                                   # the score is engraved in chunks of 10 examples (one run of 100 examples runs out of memory) and joined
    chunks = [(i, builts[i:i + CH], asgs[i:i + CH]) for i in range(0, len(builts), CH)]
    for ci, (i, bs, as_) in enumerate(chunks):
        open(f"{WORK}/Score_{ci + 1:02d}.ly", "w").write(score_ly(bs, as_)); jobs.append(f"{WORK}/Score_{ci + 1:02d}.ly")
    PARTOF = {}; TL = {}
    for p in PARTS:
        if p.name.startswith("Bass Drum"): continue          # engraved together with the snare
        nm = "Snare_Drum-Bass_Drum" if p.name == "Snare Drum" else p.name.replace(' / ', '-').replace(' ', '_').replace('(', '').replace(')', '').replace(',', '')
        fn = f"{WORK}/{nm}.ly"
        open(fn, "w").write(part_ly(builts, asgs, p)); jobs.append(fn); PARTOF[fn] = p
    CHUNK_OF = {f"Score_{ci + 1:02d}": bs for ci, (i, bs, as_) in enumerate(chunks)}
    res = compile_all(jobs, WORK); layout = []; bad_n = 0
    import re
    for rnd in (1, 2, 3):                                       # pages LilyPond had to squeeze get tighter system spacing (two levels); every other page keeps the roomy spacing
        for j in jobs:
            if j in PARTOF and res[j][0] == 0:
                pg = {int(x) - 1 for x in re.findall(r"page (\d+) has been compressed", res[j][1])}
                if pg:
                    TL.setdefault(j, {}).update({x: rnd for x in pg}); open(j, "w").write(part_ly(builts, asgs, PARTOF[j], tight=TL[j])); res[j] = compile_all([j], WORK)[j]
                    print("tight pages", os.path.basename(j), rnd, sorted(x + 1 for x in pg))
    for j in jobs:
        rc, log = res[j]; pdf = j[:-3] + ".pdf"; nm = os.path.basename(j)[:-3]
        warns = [l for l in log.splitlines() if "warning" in l.lower() or "error" in l.lower()]
        want = 4 * len(CHUNK_OF[nm]) if nm.startswith("Score_") else PART_PAGES
        pages = pdf_pages(pdf) if os.path.exists(pdf) else -1
        mp = margin_problems(pdf) if pages > 0 else ["no pdf"]
        ok = rc == 0 and not warns and pages == want and not mp
        layout.append(f"- {'PASS' if ok else 'FAIL'}: {nm}: {pages} pages (expected {want}), lilypond warnings {len(warns)}, margin problems {len(mp)}")
        for x in (warns + mp)[:4]: layout.append(f"    - {x}")
        bad_n += (not ok)
    for d in ("parts", "source"): shutil.rmtree(os.path.join(OUT, d), ignore_errors=True); os.makedirs(os.path.join(OUT, d))     # NOTES.md, RANGES.md, midi/ and audio/ are kept
    for j in jobs:
        nm = os.path.basename(j)[:-3]; pdf = j[:-3] + ".pdf"
        if nm.startswith("Score_"): continue
        if os.path.exists(pdf): shutil.copy(pdf, os.path.join(OUT, f"parts/{nm}.pdf"))
        shutil.copy(j, os.path.join(OUT, "source", os.path.basename(j)))
    parts_pdf = sorted(j[:-3] + ".pdf" for j in jobs if os.path.basename(j).startswith("Score_"))
    if all(os.path.exists(x) for x in parts_pdf): subprocess.run(["pdfunite", *parts_pdf, os.path.join(OUT, "Score.pdf")], check=True)
    open(os.path.join(OUT, "CHECKS.md"), "w").write("# Automatic check report (generated by tpt/_sightread/gen.py)\n\nEvery check below ran on the data model before and after engraving. gen.py refuses to engrave if any check fails.\n\n"
        + "\n".join(report) + "\n## Layout checks on the engraved PDFs\n\n" + "\n".join(layout) + "\n")
    print("\n".join(layout)); print("layout failures:", bad_n)
main()
