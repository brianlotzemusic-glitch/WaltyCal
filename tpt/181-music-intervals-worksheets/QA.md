# QA: 181 Music Intervals Worksheets

Independent review. `python3 gen.py --check` passed (run before QA.md existed; no generated file changed, all mtimes still 11:21:3x).

## Findings
- Rendered all 20 pages (50-80 dpi), cover, 3 thumbnails; 250 dpi crops of harmonic 2nds and ledger lines (pp. 8, 10): clean, no overlaps or clipping.
- Recomputed from the drawn note-head geometry in build/resource.html (own script, not gen.py): all 192 name-the-interval items (WS 1-6, 8, WS12 A: 24) match the key; 19 harmonic 2nds have the lower note on the left; no unisons; harmonic stacks are aligned.
- WS7 spot the mistake: all 24 verdicts and corrections correct; exactly 6 wrong per part as stated.
- WS9-12 draw-the-note: 80 items; key size and direction match the label, one unique answer, given note equals the worksheet's, at most one ledger line, key label equals worksheet label.
- "Answer key on page N": W1-7 -> 17, W8-10 -> 18, W11-12 -> 19; each true. Instruction wording (one note vs two, harmonic vs melodic, above/below, row clef/mode text in WS12) matches what is drawn.
- Student guide: four examples (C4-E4 3rd, G2-D3 5th, D5-A4 4th, F4-G4 2nd) correct. Reference page: all 4 staves and the table correct.
- UPLOAD.md / tpt.json: 12 worksheets, 20 pages (pdfinfo), 3 key pages, 2nd to octave, natural notes only, grades 6-9 vs 6th-9th-grade tags, title 72 chars, subjects/tags valid, no AI line. All literally true.
- Minor note (not blocking): the QA checklist's "grades 1-4" is generic; the 6-9 grades here are consistent everywhere.

**Verdict: APPROVED**
