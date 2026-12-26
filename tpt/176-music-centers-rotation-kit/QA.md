# QA: 176 Music Centers Rotation Kit (re-review)

## Checks run
- `gen.py --check`: CHECK OK (run with QA.md moved aside, then replaced by this file). `tools/tpt-validate.py`: OK.
- Cover, preview-1/2/3 viewed at full size. 20 product pages rendered at 70 dpi (pp 1-4, 6-8, 10, 11, 14-20 viewed; p 6 also at 150 dpi). Preview PDF has 4 pages.

## Previous rejection: fixed
- Station 5 card 7 now reads "Which part did you like best? Say why in a short sentence." Card page, preview-1 and recording sheet 5 (row 7 is a plain "write answer" line) agree. The key says "Answers vary".
- Other instructions that refer to something not there: I found none for circle, underline, tick, colour or cut. Circle instructions: stations 1 and 3 have lettered options or A/B bubbles on the cards and matching bubbles on the sheets. Station 5 cards 1-5 have options and matching bubbles on sheet 5. Cut instructions are about the cards and signs, and they are dashed. "Cross out the 3 you skip" has numbered rows on sheet 6. "Match" appears only as a station-3 subtitle and in "Bar 2 must match bar 1", both fine.

## Independent solve: 24 closed cards (stations 1-3), all match the key
- Station 1: cards 1-4 are Ta Ta Ta-a / Ti-ti Ta Ti-ti Ta / Ta-a Ta rest / Ta Ti-ti rest Ta. Cards 5-8 are A, B, A, B (beat sums 4 vs 3, 5 vs 4, 4 vs 5, 3 vs 4).
- Station 2: G, D, A, E; C-E-A; D-G-F; FACE; BEAD.
- Station 3: loud, soft, gradually louder, play the part again, hold it longer, short and detached, fast, gradually slower.

## Claims: all consistent
- 20 pages, 6 stations, 48 cards, 6 recording sheets, grades 2-5 in UPLOAD.md, tpt.json, the cover and the previews.
- Teacher notes say "PREP IS NEEDED". There is no "no prep" claim anywhere.
- No audio: the notes, UPLOAD.md and the sign all say so.
- Title is 78 characters. The tags and subjects were validated.

## Findings
1. **Station 6 cards 1-2 (page 11) vs recording sheet 6 (page 17).** The cards offer circled note letters (F D E / D E C). Sheet 6 rows 1-2 show "A B C, circle the answer", and the key says "A F" and "C C". Neither the card nor the sheet says that A/B/C means first, second and third. A student or substitute will not know what to circle.

Notes only (not blocking):
- The lower part of the cover is largely white space.
- preview-2 crops the pages on purpose.
- Sheet 5 rows 6-8 say "write answer", which is fine.
- I found no notation, clipping or overlap defects.

**Verdict: REJECTED**

Required fixes:
1. Make station 6 cards 1-2 and recording sheet 6 rows 1-2 agree. For example, label the card options A, B, C with the note letters beside them, or give sheet rows 1-2 a "write the letter" line. Update the key to match, then re-run `--check`.
