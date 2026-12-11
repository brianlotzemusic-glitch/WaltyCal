"""Writes NOTES.md and CONTENTS.md for the full Foundation book from the built pieces."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sets import get_set
SET = sys.argv[1] if len(sys.argv) > 1 else "foundation100"
pieces, folder = get_set(SET)
BOOK = "Foundation" if SET.startswith("foundation") else {"book2": "Book 2", "book3": "Book 3", "book4": "Book 4"}.get(SET, "Book 1")
LV = "1.5 (#1) to 3.0 (#100)" if BOOK == "Foundation" else "3.0 (#1) to 5.0 (#100)"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", folder)
os.makedirs(out, exist_ok=True)
rows = ["| # | Level | Character | Key | Meter | Tempo | Phrase textures |", "|---|---|---|---|---|---|---|"]
for p in pieces:
    s = p.sections; ks = " > ".join(dict.fromkeys(x.key for x in s)); ms = " > ".join(dict.fromkeys(x.meter for x in s)); t = s[0].tempo
    rows.append(f"| {p.num} | {p.level:.2f} | {p.style} | {ks} | {ms} | {t[0]} {t[1]} | {', '.join(x.style for x in s)} |")
open(os.path.join(out, "CONTENTS.md"), "w").write(f"# {BOOK}: contents (generated)\n\nExamples are numbered, not titled. Level runs {LV}.\n\n" + "\n".join(rows) + "\n")
print(len(pieces), "pieces listed")
