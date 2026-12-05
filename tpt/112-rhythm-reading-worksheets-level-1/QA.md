# QA: 112 Rhythm Reading Worksheets, Level 1 (re-review)

Independent re-review, 5 Dec 2026. `python3 gen.py --check`: only "QA.md exists" line (harmless); no other failures.

## What I checked
- Rendered all 20 pages at 70 dpi (output in /tmp) and looked at every page; pp. 15-18 at 150-190 dpi; cover.png and preview-1..3.png at full size; all 4 PREVIEW pdf pages (watermarked).
- Key legibility (pp. 17-18, 190 dpi): notation now clearly readable; heads separate in the beamed pairs, time signatures and rests plain, text 10.5 pt. A teacher marking a printed copy would have no trouble. Both pages fit with free space, 20 pages.
- Answers: recomputed all of them against the worksheets. Step A/B (pp. 4,5,7,8,10,11) decoded from the drawn bars: every syllable and count matches the worksheet notation. Text-only keys recomputed from worksheet notation: 1C C,E,A,B,D, 2C C,D,E,A,B, 3C E,C,A,B,D; practice D (6 rows), E (beats 1 1 2 2 1; 2/4 4/4 2/4 4/4; missing 3 2 1), check (1.x syllables, 2.x counts, 3.1 B, 3.2 C, 4.1 4, 4.2 2; 3+3+2+2=10). All correct. Text-only keys are unambiguous (row number, answer text, bar line "|" explained in the key note, letters give the answer-word) and sufficient for a substitute to mark by.
- Wording: p15 now "Your teacher can clap..."; p16 "Color or tick". Grep of pdftotext (product and preview), UPLOAD.md, tpt.json and gen.py for colour/practise/centre/grey/favourite/caller and for any AI mention: none.
- Cover and previews at full size: notation on cover cards correct (stems attached right of heads, beams right, rest and counts right); preview-2 shows the new key; preview-3 reads "Color". Nothing clipped.
- Listing: title 72 chars (limit 80); 20 pages; price 4.50; included list sums to 20 (1+1+1+3+3+3+1+1+1+1+2+1+1); tpt.json files exist; grades/subject/tags as before.

## Findings
- No required fixes.
- Non-blocking: preview-1.png still has an empty band (about 25% of the image) under the three pages.
- Non-blocking: `build/` folder ships alongside the product (convention question, not a buyer issue).

**Verdict: APPROVED**

Required fixes: none.
