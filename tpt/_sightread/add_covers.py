"""Put the cover page in front of each finished PDF: python3 add_covers.py <book folder> <covers folder for that book>
   (run after gen.py; gen.py rebuilds the PDFs without covers)"""
import os, re, sys, subprocess, tempfile
norm = lambda f: re.sub(r"[^a-z0-9]", "", os.path.splitext(f)[0].lower().replace("♭", "b"))
book, cov = map(os.path.abspath, sys.argv[1:3]); done = 0
def put(pdf, cover):
    if subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout.count("Pages:") == 0: return
    n = lambda p: int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", p], capture_output=True, text=True).stdout).group(1))
    while True:
        first = subprocess.run(["pdftotext", "-f", "1", "-l", "1", pdf, "-"], capture_output=True, text=True).stdout.upper()
        if "SIGHT-READING" not in first or "NO. 1" in first: break    # no cover (or an old one) on page 1
        d = tempfile.mkdtemp(); subprocess.run(["pdfseparate", "-f", "2", pdf, os.path.join(d, "p%04d.pdf")], check=True)
        subprocess.run(["pdfunite"] + sorted(os.path.join(d, x) for x in os.listdir(d)) + [pdf + ".body"], check=True); os.replace(pdf + ".body", pdf)
    tmp = pdf + ".tmp"; subprocess.run(["pdfunite", cover, pdf, tmp], check=True); os.replace(tmp, pdf)
cv = {norm(f): os.path.join(cov, "parts", f) for f in os.listdir(os.path.join(cov, "parts")) if f.endswith(".pdf")}
for f in sorted(os.listdir(os.path.join(book, "parts"))):
    if norm(f) in cv: put(os.path.join(book, "parts", f), cv[norm(f)]); done += 1
    else: print("no cover for", f)
put(os.path.join(book, "Score.pdf"), os.path.join(cov, "Score-cover.pdf")); print(done, "part books + score covered")
