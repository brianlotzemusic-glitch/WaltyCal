#!/usr/bin/env python3
"""Remove the AI-disclosure line from one TpT product (owner decision, 4 Dec 2026), safely.

Usage:  python3 tools/remove-ai-line.py [--mark] NNN [NNN ...]
        python3 tools/remove-ai-line.py --list          (products that still mention it in gen.py)

For each product it
  1. edits tpt/NNN-*/gen.py (the source): disclosure constants become "", the sentence is removed from every other
     string (credit lines, art notes), nothing else changes;
  2. rebuilds with `python3 gen.py` and runs `python3 gen.py --check` (only the live-product marker lines may fail);
  3. proves nothing else changed: for every PDF the whitespace-normalised text must equal the OLD text (from git HEAD)
     with only the disclosure sentences deleted, every page that renders differently from HEAD (40 dpi) must be one
     whose text changed, cover.png / preview-N.png must be pixel-identical, and no file may still say 'AI tools';
  4. with --mark and when the product has an `uploaded` file, writes the `reupload` marker (the cloud writes it, never the Mac).
On any failure the product folder is restored to git HEAD and the reason is printed.  Nothing is committed.
"""
import glob, hashlib, io, os, re, shutil, subprocess, sys, tempfile, zipfile
from PIL import Image, ImageChops

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TPT = os.path.join(ROOT, "tpt")

DISC_PHRASES = [
    "Created with the help of digital and AI tools. Notation and answer keys are verified before release.",
    "Created with the help of digital and AI tools.",
    "Designed with the help of digital and AI tools, and checked by hand.",
]
# sentences removed from buyer-facing credit lines (applied to source text and to old PDF text)
SENT_RES = [
    r"The cover illustration was made with digital and AI tools\. ",
    r"(?<=<li>)[^<]*?made with AI tools\. ",                      # source only (inside <li>)
]
ART_NOTE_RE = re.compile(r"(- Art: )[^\n]*?made with AI tools[^\n]*?\); ")


def sh(cmd, cwd=None, timeout=3600):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def product_dir(n):
    g = glob.glob(os.path.join(TPT, f"{n}-*"))
    return g[0] if g else None


def transform_source(src):
    out = src
    # 0. description tails such as "...\\n\\n{D.DISCLOSURE_NEW}")
    out = re.sub(r'\\n\\n\{(?:D\.)?DISCLOSURE(?:_NEW)?\}', '', out)
    # 0b. same, when the tail sits on its own source line: "...\\n\\n"  newline  f"{D.DISCLOSURE_NEW}")
    out = re.sub(r'\\n\\n"\s*\n\s*f"\{(?:D\.)?DISCLOSURE(?:_NEW)?\}"', '"', out)
    # 1. constants
    out = re.sub(r'^(\s*(?:D\.)?DISCLOSURE(?:_NEW)?\s*=\s*)"[^"\n]*AI tools[^"\n]*"', r'\1""', out, flags=re.M)
    # 2. whole-phrase string literals (checks, tuples) -> empty strings
    for p in DISC_PHRASES:
        out = out.replace('"' + p + '"', '""').replace("'" + p + "'", "''")
    # 3. phrase inside a longer literal (e.g. <p class="small">...</p>)
    for p in DISC_PHRASES:
        out = out.replace(p, "")
    # 4. credit / art sentences
    out = out.replace("The cover illustration was made with digital and AI tools. ", "")
    out = re.sub(r"(?<=<li>)[^<\n]*?made with AI tools\. ", "", out)
    out = ART_NOTE_RE.sub(r"\1", out)
    return out


def clean_md(text):
    """UPLOAD.md-style text: remove the disclosure sentences and the art-credit sentences, tidy the blank lines they leave."""
    out_lines = []
    for line in text.split("\n"):
        orig = line
        for p in DISC_PHRASES:
            line = line.replace(p, "")
        line = line.replace("The cover illustration was made with digital and AI tools. ", "")
        line = re.sub(r"(?<=<li>)[^<\n]*?made with AI tools\. ", "", line)
        line = ART_NOTE_RE.sub(r"\1", line)
        line = re.sub(r"  +", " ", line) if line != orig else line
        line = line.rstrip() if line != orig else line
        if line != orig and not line.strip() and orig.strip():
            continue          # the whole line was the disclosure line: drop it
        out_lines.append(line)
    t = "\n".join(out_lines)
    return re.sub(r"\n{3,}(?=\S)", "\n\n", t) if t != text else t


def norm_text(pdf):
    rc, t = sh(["pdftotext", "-layout", pdf, "-"])
    return re.sub(r"\s+", " ", t)


def strip_old_text(t):
    for p in DISC_PHRASES:
        t = t.replace(re.sub(r"\s+", " ", p), "")
    t = t.replace("The cover illustration was made with digital and AI tools. ", "")
    t = re.sub(r"(?:Cover artwork: an illustration|The cover [a-z ]*?illustration|The cover artwork and the metronome picture are illustrations)[^.<]*made with AI tools\. ", "", t)
    return re.sub(r"\s+", " ", t)


def page_texts(pdf):
    rc, t = sh(["pdftotext", "-layout", pdf, "-"])
    return [re.sub(r"\s+", " ", x) for x in t.split("\f")][:-1] or [re.sub(r"\s+", " ", t)]


def frac_diff(a, b, thr=60):
    import numpy as np
    if a.size != b.size:
        return 1.0
    arr = np.array(ImageChops.difference(a, b)).sum(axis=2)
    return float((arr > thr).sum()) / arr.size


def has_removed(t):
    return bool(re.search(r"AI tools|digital and AI|made with AI", t))


def pages_png(pdf, dpi=40):
    d = tempfile.mkdtemp(prefix="rai_")
    sh(["pdftoppm", "-r", str(dpi), "-png", pdf, os.path.join(d, "p")])
    files = sorted(glob.glob(os.path.join(d, "p*.png")))
    imgs = [Image.open(f).convert("RGB") for f in files]
    shutil.rmtree(d, ignore_errors=True)
    return imgs


def git_show(path):
    r = subprocess.run(["git", "show", "HEAD:" + path], cwd=ROOT, capture_output=True)
    return r.stdout if r.returncode == 0 else None


def restore(pdir):
    rel = os.path.relpath(pdir, ROOT)
    subprocess.run(["git", "checkout", "--", rel], cwd=ROOT, capture_output=True)
    subprocess.run(["git", "clean", "-fdq", "--", rel], cwd=ROOT, capture_output=True)


ALLOWED_FAIL = re.compile(r"(release|uploaded|reupload|reuploaded|QA\.md|publish-unverified|publish-failed)[^\n]*exists")


def process(n, mark, force=False):
    pdir = product_dir(n)
    if not pdir:
        return "SKIP no such product"
    rel = os.path.relpath(pdir, ROOT)
    gen = os.path.join(pdir, "gen.py")
    src = open(gen, encoding="utf-8").read()
    new = transform_source(src)
    uses_dmp2 = "_dmp2_common" in src or re.search(r"^\s*(?:import|from)\s+dmp2", src, re.M) is not None
    if new == src and not uses_dmp2 and not force:
        return "SKIP nothing to change in gen.py"
    left = [l.strip()[:140] for l in new.splitlines() if re.search(r"AI tools|digital and AI", l)]
    old_pdfs = {}
    for f in glob.glob(os.path.join(pdir, "*.pdf")):
        b = git_show(os.path.join(rel, os.path.basename(f)))
        if b is not None:
            p = os.path.join(tempfile.mkdtemp(prefix="rai_old_"), os.path.basename(f))
            open(p, "wb").write(b)
            old_pdfs[os.path.basename(f)] = p
    open(gen, "w", encoding="utf-8").write(new)
    rc, out = sh([sys.executable, "gen.py"], cwd=pdir)
    if rc != 0:
        restore(pdir)
        return "FAIL gen.py build: " + out.strip().splitlines()[-1][:200]
    um = os.path.join(pdir, "UPLOAD.md")
    if os.path.exists(um):
        t0 = open(um, encoding="utf-8").read()
        t1 = clean_md(t0)
        if t1 != t0:
            open(um, "w", encoding="utf-8").write(t1)
    rc, out = sh([sys.executable, "gen.py", "--check"], cwd=pdir)
    bad = [l for l in out.splitlines() if l.strip().startswith("- ") and not ALLOWED_FAIL.search(l)]
    if bad or (rc != 0 and "CHECK OK" not in out and not [l for l in out.splitlines() if l.strip().startswith("- ")]):
        restore(pdir)
        return "FAIL --check: " + (" | ".join(x.strip()[:120] for x in bad[:3]) or out.strip().splitlines()[-1][:160])
    notes = []
    # 3a PDFs
    for name, oldp in old_pdfs.items():
        newp = os.path.join(pdir, name)
        if not os.path.exists(newp):
            restore(pdir)
            return f"FAIL {name} missing after build"
        ot, nt = strip_old_text(norm_text(oldp)), norm_text(newp)
        if ot != nt:
            # tolerate only whitespace/hyphenation differences around removed sentences
            if sorted(re.sub(r"[\s]+", "", ot)) == sorted(re.sub(r"[\s]+", "", nt)):
                notes.append(f"{name}: text order differs only (same characters)")
            elif re.sub(r"[\s]+", "", ot) != re.sub(r"[\s]+", "", nt):
                open(f"/tmp/rai_dbg_{n}_old.txt", "w").write(ot); open(f"/tmp/rai_dbg_{n}_new.txt", "w").write(nt)
                restore(pdir)
                import difflib
                sm = difflib.SequenceMatcher(None, ot, nt, autojunk=False)
                diffs = [(tag, ot[i1:i2][:60], nt[j1:j2][:60]) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"][:3]
                return f"FAIL {name} text differs beyond the removed sentences: {diffs}"
        oi, ni = pages_png(oldp), pages_png(newp)
        if len(oi) != len(ni):
            restore(pdir)
            return f"FAIL {name} page count {len(oi)} -> {len(ni)}"
        changed = [i + 1 for i, (a, b) in enumerate(zip(oi, ni)) if a.size != b.size or ImageChops.difference(a, b).getbbox()]
        notes.append(f"{name}: {len(ni)}pp, pages changed {changed}")
        opt = page_texts(oldp)
        allowed = {i + 1 for i, t in enumerate(opt) if has_removed(t)}
        stray = [c for c in changed if c not in allowed and frac_diff(oi[c - 1], ni[c - 1]) > 0.004]
        if stray:
            restore(pdir)
            return f"FAIL {name} pages render differently although they never carried the line: {stray} (changed {changed}, line on {sorted(allowed)})"
    # 3b images
    for f in ["cover.png", "preview-1.png", "preview-2.png", "preview-3.png"]:
        b = git_show(os.path.join(rel, f))
        if b is None or not os.path.exists(os.path.join(pdir, f)):
            continue
        a, c = Image.open(io.BytesIO(b)).convert("RGB"), Image.open(os.path.join(pdir, f)).convert("RGB")
        if a.size != c.size or frac_diff(a, c) > 0.004:
            restore(pdir)
            return f"FAIL {f} differs from HEAD ({frac_diff(a, c) * 100:.2f}% of pixels)"
    # 3c nothing left
    leftover = []
    for f in glob.glob(os.path.join(pdir, "*")):
        if os.path.isdir(f) or os.path.basename(f) in ("gen.py", "SOURCES.md") or os.path.basename(f).startswith("QA"):
            continue
        if f.endswith(".pdf"):
            t = subprocess.run(["pdftotext", f, "-"], capture_output=True, text=True).stdout
        elif f.endswith((".md", ".json")):
            t = open(f, encoding="utf-8", errors="ignore").read()
        elif f.endswith((".zip", ".pptx")):
            t = ""
            try:
                z = zipfile.ZipFile(f)
                for nme in z.namelist():
                    data = z.read(nme)
                    if nme.endswith(".pdf"):
                        pth = tempfile.mktemp(suffix=".pdf"); open(pth, "wb").write(data)
                        t += subprocess.run(["pdftotext", pth, "-"], capture_output=True, text=True).stdout
                        os.remove(pth)
                    elif nme.endswith((".xml", ".md", ".txt", ".rels")):
                        t += data.decode("utf-8", "ignore")
            except Exception as e:
                t = ""
        else:
            continue
        if re.search(r"AI tools|digital and AI|made with AI", re.sub(r"\s+", " ", t)):
            leftover.append(os.path.basename(f))
    if leftover:
        restore(pdir)
        return f"FAIL still mentions AI tools in {leftover} (gen.py leftovers: {left[:2]})"
    msg = "OK " + "; ".join(notes)
    if left:
        msg += f" (gen.py still has {len(left)} line(s) with the words, e.g. check code: {left[0][:90]})"
    if mark and os.path.exists(os.path.join(pdir, "uploaded")):
        open(os.path.join(pdir, "reupload"), "w").write("2026-12-04 reupload: AI-disclosure line removed from the terms page (owner decision 4 Dec 2026); page text otherwise identical\n")
        msg += " [reupload marker written]"
    return msg


def main():
    args = sys.argv[1:]
    mark = "--mark" in args
    force = "--force" in args
    args = [a for a in args if a not in ("--mark", "--force")]
    if args and args[0] == "--mark-only":
        fixdesc = "--fix-description" in args
        nofiles = "--files-none" in args
        for n in [a for a in args[1:] if not a.startswith("--")]:
            pdir = product_dir(n)
            if not pdir or not os.path.exists(os.path.join(pdir, "uploaded")):
                print(n, "SKIP not live (no uploaded file)")
                continue
            um = os.path.join(pdir, "UPLOAD.md")
            if fixdesc and os.path.exists(um) and re.search(r"AI tools|digital and AI", open(um, encoding="utf-8").read()):
                print(n, "SKIP UPLOAD.md still mentions AI tools (the uploader would refuse)")
                continue
            mk = os.path.join(pdir, "reupload")
            if os.path.exists(mk) and re.search(r"^\s*(fix|files)\s*:", open(mk, encoding="utf-8").read(), re.M | re.I):
                print(n, "SKIP marker already has a fix:/files: directive, check by hand")
                continue
            with open(mk, "a") as f:
                f.write("2026-12-05 reupload: AI-disclosure line removed (owner decision 4 Dec 2026); page text otherwise identical\n")
                if nofiles:
                    f.write("files: none\n")
                if fixdesc:
                    f.write("fix: description\n")
            print(n, "marker appended" + (" (+files: none)" if nofiles else "") + (" (+fix: description)" if fixdesc else ""))
        return
    if args == ["--list"]:
        out = []
        for g in sorted(glob.glob(os.path.join(TPT, "[0-9]*", "gen.py"))):
            if re.search(r"AI tools|digital and AI", open(g, encoding="utf-8", errors="ignore").read()):
                out.append(os.path.basename(os.path.dirname(g)).split("-")[0])
        print(" ".join(out))
        return
    for n in args:
        try:
            print(n, process(n, mark, force), flush=True)
        except Exception as e:
            print(n, "FAIL exception", repr(e)[:200], flush=True)


if __name__ == "__main__":
    main()
