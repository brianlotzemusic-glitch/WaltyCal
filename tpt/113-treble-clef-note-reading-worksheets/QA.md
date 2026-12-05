# QA: 113 Treble Clef Note Reading Worksheets (independent review, 5 Dec 2026)

**Checks run**
- `gen.py --check` passes (15 worksheets plus the 10-point check, 527 notes).
- Every drawn staff on pages 3-24 was re-decoded from the PDF itself (staff lines, Bravura clef and note-head positions, stem and ledger lines), not from gen.py data.
  - Every staff has a treble clef on line 2.
  - Every note is within C4-B5.
  - Stems are correct on every note: down on the left from B4 up, up on the right below B4, length about 3.3 spaces.
  - Ledger lines are correct: C4 has one below, A5 and B5 have one above, D4 and G5 have none. Ledger width is 1.7 head-widths on the worksheets, so not too long.
- All 68 answer rows on the keys (pages 21-23) match the decoded notes.
  - Page 7 L/S marks match.
  - The spell-the-word sheets are real words: CAB, BAG, FACE, BEAD, DEAF, EGG, ADD, CAGE, BADGE, FADE, FED, ACE.
  - The check key is BFCG, CA, FADE, BEG, plus drawn F5 and D4, which are right.
- The drawn notes on key page 23 are correct for every draw-the-note prompt with its hint.
- The write-the-word key spells FACE, BEAD, CAGE, BADGE and DEAF in correct notes. The key page and the student sheet both say any right letter in any octave counts.
- Mnemonics are correct (Every Good Boy Does Fine = E G B D F; FACE = F A C E). The range statement, middle C to B, matches the drawing everywhere. The cover mini-staves are also correct.
- Looked at all 25 pages at 70 dpi, the 4-page preview PDF, the cover and preview-1..3, and 110 dpi crops of the keys. Nothing is clipped or overlapping. Key staff space is 5.75 pt and key text is at least 8 pt (pass in gen.py). Fonts are embedded.
- No mention of AI or a disclosure line in the PDF text, UPLOAD.md or tpt.json. Spelling is US. There are no handmade or classroom-tested claims.
- Listing:
  - The title is 77 characters.
  - Tags (Worksheets, Printables, Activities, Assessment, Homework) are exact entries of TAG-OPTIONS.json. Subject Music is exact. 4 grades.
  - Price is $4.50.
  - The description matches the product: 25 pages, and the included list adds up to 25 (1+1+1+5+4+6+1+1+3+1+1). Level counts are 5, 4 and 6 sheets, and the preview is 4 pages.
- Grade fit (2-5) is fine. The teacher page gives a routine and scoring a sub can follow.

**Minor findings (not blocking)**
- Key page 1 says "In sheet 1D" and key page 3 says "In 3E". Sheets are labelled "Sheet 4 of 5" and so on, so these codes are unexplained. Better: "On page 7" and "On page 17".
- The cover says "3 LEVELS" twice (ribbon and footer bar).
- The ledger line on the A5 notes in the 70 dpi renders is faint, but it is present in the PDF.

**Verdict: APPROVED**

1. Optional: reword the "1D" and "3E" references on key pages 21 and 23 to page numbers.
