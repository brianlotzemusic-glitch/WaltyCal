# QA: 191 Orchestra Daily Bell-Ringers (re-review after the Day 20 retitle)

Independent review; reviewer did not build or fix it.

## Findings
- `python3 gen.py --check`: CHECK OK (old QA.md moved aside for the run, then replaced by this file). 41 pages, preview 4, UPLOAD.md page list totals 41, tpt.json ok.
- Retitle checked with pdftotext on product and preview PDFs, plus UPLOAD.md, tpt.json and gen.py:
  - Day 20 page header reads "Name the key: sharps and flats". Weekly overview reads "20 Name the key: sharps and flats". Teacher-notes entry and answer key read "NAME THE KEY: SHARPS AND FLATS". No "flats"-only Day 20 title remains anywhere.
  - UPLOAD.md Week 4 text ("naming a key from a signature with flats, then with sharps and flats mixed in") matches the content. tpt.json has no day titles and nothing stale.
  - Day 15 is still "Name the key: sharps", which is correct.
- Day 20 content recomputed from the rendered page: bass clef 1 flat = F; treble 2 flats = B-flat; alto clef 3 sharps = A; bass clef 2 sharps = D. The key on page 39 (F, B-flat, A, D) matches. Rhythm bars, term (Maestoso), theory (A after E-flat) and exit (B-flat major = 2 flats) are all correct.
- Day 26: the overview and teacher notes say "five keys". The six prompts use D, G, A, B-flat, F and D, which is five distinct keys, so the wording is right. Recomputed answers: D6 = B, G3 = B, A7 = G-sharp, B-flat3 = D, F2 = G, D2 = E. Key page 40 matches. Exit (D major, 3rd note = F-sharp) is correct.
- Rendered cover.png at full size, Day 20, Day 26 and answer-key page 40. Also viewed key pages and earlier renders. No clipping, overlap or notation errors; stems and accidentals are correct. Nothing else broke.

**Verdict: APPROVED**

Required fixes: none.
