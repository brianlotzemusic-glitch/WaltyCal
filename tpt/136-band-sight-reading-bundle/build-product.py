#!/usr/bin/env python3
"""Builds band-sight-reading-bundle.zip (the product file, ~125 MB: over GitHub's 100 MB per-file limit, so it is not in git).
Standard library only. Run by tools/tpt-nightly.sh on the Mac just before publishing (and by tpt/_sightread/package_bundle.py).
The zip repacks each member's own zip, unchanged, into one folder per book, plus the START HERE guide in this folder."""
import os, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); TPT = os.path.dirname(HERE)
GUIDE = os.path.join(HERE, "00-START-HERE-Bundle-Guide.pdf"); OUT = os.path.join(HERE, "band-sight-reading-bundle.zip")
TOP = "The-Daily-Read-Five-Book-Bundle"
MEMBERS = [("111-band-sight-reading-foundation", "Foundation"), ("122-band-sight-reading-book-1", "Book 1"), ("135-band-sight-reading-book-2", "Book 2"),
           ("125-band-sight-reading-book-3", "Book 3"), ("130-band-sight-reading-book-4", "Book 4")]

def main():
    missing = [p for p in [GUIDE] + [os.path.join(TPT, f) for f, _ in MEMBERS] if not os.path.exists(p)]
    if missing: sys.exit("build-product.py: missing " + ", ".join(missing))
    tmp = OUT + ".part"
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        z.write(GUIDE, f"{TOP}/00 START HERE - Bundle Guide.pdf")
        for i, (folder, lab) in enumerate(MEMBERS):
            mz = [f for f in os.listdir(os.path.join(TPT, folder)) if f.endswith(".zip")]
            if len(mz) != 1: sys.exit(f"build-product.py: expected one zip in {folder}, found {mz}")
            with zipfile.ZipFile(os.path.join(TPT, folder, mz[0])) as src:
                for info in src.infolist():
                    if info.is_dir(): continue
                    z.writestr(f"{TOP}/{i + 1} {lab}/{info.filename.split('/', 1)[1]}", src.read(info))
    os.replace(tmp, OUT)
    print("built", OUT, round(os.path.getsize(OUT) / 1e6, 1), "MB")

if __name__ == "__main__": main()
