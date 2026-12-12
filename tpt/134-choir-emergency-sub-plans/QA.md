# QA: 134 Choir Emergency Sub Plans (independent re-review after the answer-letter fix)

## Checks run
- `python3 gen.py --check`: only error is "QA.md exists: not written by the builder" (expected). No other error.
- Answer-letter distribution, all 30 multiple-choice keys (read from the built data and from the key pages 30-34, which agree): A 9, B 6, C 7, D 8. Sequence in order 1A..5B: C A B | A C D | B D A | C A D | B A D | D B C | A B C | A A D | C D B | D C A. Longest run is 2 (D D across 3A Q3 and 3B Q1; A A in 4B Q1 and Q2); no run of 3. Each reading's three answers use at least two letters.
- Re-solved every multiple-choice question against its reading, for both levels (1A,1B,2A,2B,3A,3B,4A,4B,5A,5B): the starred key letter is the correct option in all 30, and each distractor is wrong. No "All of the above", "Both A and B" or "None of the above" options exist. The only ordered option sets (4A Q1 and 4B Q1: One, Two, Three, Four) were not reordered and still read in order. Printed question pages show the same option order as the keys.
- Re-solved every worksheet and key: 1A (order 3,1,4,2; match B,D,A,C; SSA/TTBB/divisi), 1B (map, beside = Soprano, behind = Bass, back row Tenor and Bass, 24/4 = 6, 36-12-10-6 = 8), 2A (path 4,1,5,3,2; words larynx, vibrate, pitch, resonance, diaphragm; 880), 2B (Helps/Hurts 8 items), 3A (3 a cappella, 2 piano, Stand Together, D. Pattern, Bright Day, 2/4/5), 3B (4 measures, measure 3, 4 voice and 2 piano staves, Allegro, open score), 4A (table, time order 3,1,4,2; 129; 27), 4B (B,D,A,C,D,A,C,B), 5A (C,F,D,A,E,B), 5B. All correct and answerable from the readings; the letter banks on worksheets match the key letters.
- Pages: rendered all 36 pages of the PDF (contact sheets at 45 dpi) plus the 4-page preview PDF and the four thumbnails. No clipping, overlap or blank pages. Preview is watermarked; cover has no notation.
- Worksheet 3B: zoomed at 300 dpi. The "p" dynamic now sits in the clear gap between staves 1 and 2 and touches no staff line.
- Counts: 36 pages (pdfinfo), 5 lessons, 10 worksheets agree across cover, teacher notes, overview, preview thumbnails, UPLOAD.md (pages, description, contents ranges) and tpt.json (`"pages": 36`). Preview PDF is 4 pages as UPLOAD says.
- Facts, sub-readiness, originality and distinctness from 133/041/097 unchanged from the previous QA and still hold.

## Problems
None found. The earlier rejection reason (23 of 30 answers in position A) is fixed: A is now 30 percent, a student who always picks one letter scores at most 30 percent, and the key pages no longer show a column of one letter.

**Verdict: APPROVED**

## Required fixes
None.
