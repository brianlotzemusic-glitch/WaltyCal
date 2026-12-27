# QA: 177 Alto Clef Note Reading Worksheets for Viola

Reviewer: independent (did not build). Run after `gen.py --check`.

## Checks run
- `python3 gen.py --check`: CHECK OK (12 worksheets, 572 notes recomputed from geometry, 348 key entries). `tools/tpt-validate.py`: OK.
- All 20 PDF pages rendered at 75 dpi and viewed; cover and preview-1/2/3 viewed at full size; 250 dpi crops of pages 14 and 16 (alto vs treble vs bass columns).
- Alto clef facts (web search, standard): middle line = middle C, lines F A C E G, spaces G B D F, so bottom line F and top line G; viola uses it. The product matches. Letters only, no octave numbers.

## Content
- WS1-6: spot-checked by eye against the staff (lines, spaces, ledger-line notes above and below, ledger-line counts 0-3); matches the key. Every note sits correctly on its line, space or ledger line. Stems: down on and above the middle line, up below it; stems are on the right side of the head going up and the left going down.
- WS7 and Parts B of WS1-6 (draw the note): each prompt has exactly one answer inside the alto range (e.g. "G below" can only be G2, "A above" only A4); the line/space qualifier fits a single letter every time. The drawn answer notes in the keys are on the right line or space for the letter in each clef (checked alto, treble and bass keys on p.17-19).
- WS8: words BADGE, FACADE, DECAF, BEGGED, CAGED, FADED are real; letter counts 5/6/5/6/5/6 match the cells.
- WS9: Part A has 8 wrong names out of 18 (keys 1,5,7,8,10,11,12,17), so the "8 of the 18" claim is true. Part B higher-note answers are unambiguous.
- WS10-12: "same pitch" is defined as same letter AND same octave, so each pair/column has one defensible answer (S or D; letter; odd clef out). Checked WS10 #1 (alto D5 vs treble C6, so D) and #6 (alto G3 vs treble D4, so D), plus WS12 column 1 (F4 in all three clefs).
- Claims in UPLOAD.md, tpt.json, cover, previews and teacher notes (20 pages, 12 worksheets, 3 clefs, up to 3 ledger lines, page numbers 5-16 for worksheets, keys 17-19) are all true. Preview PDF has 4 watermarked pages and no key page. Title says Gr 5-9 while the TpT form takes 6-9; UPLOAD.md explains this.

## Visual
- Nothing touches a clef, barline or notehead. Key-page number labels are clear of glyphs. No clipping, no blank pages, no overlaps found.

## Notes (not blocking)
- preview-3 rows 1, 4 and 7 print the solved letters under the notes (F E G A F G; C B F B A E; C G D A E B). Row 7 is the draw-the-note sample, and it shows the drawn notes plus their letters, which are the real WS7 items 1-6 answers (the qualifiers "on a staff line" etc. are dropped). This is a sample of solved items, not a whole key, so it does not break the "never a whole answer key" rule. I judge it acceptable as a marketing sample, but a buyer could notice that these are answers. Rows 8, 10 and 12 show no letters.
- The cover's "BADGE" is the real WS8 item 1 answer. A single sample, so accepted.

**Verdict: APPROVED**

Required fixes: none.
