# QA: 171 Rhythm Reading Worksheets, Level 3 (independent re-review after redraw)

## Findings
- `python3 gen.py --check` passes: 60 exercises, 126 measures, 674 tokens (576 notes, 98 rests, 75 ties), recomputed from the rendered SVG. `tools/tpt-validate.py` reports OK.
- Rendered all 20 pages at 80 dpi and looked at each. I read the key pages at 115-220 dpi and looked at cover.png, preview-1/2/3 and the 4-page PREVIEW pdf. Nothing is clipped, nothing collides, and the preview pages are watermarked.
- I recomputed the keys from the drawn notes. Keys 1-2, 3-4, 5-6, 7-8 and 9-10 (pp. 15-19) were checked line by line, and WS7 and WS8 were checked at 170 dpi. The following all match:
  - Counts in 6/8 (1 la li 2 la li), 9/8 and 12/8.
  - 2/4, 3/4 and 4/4 counts (1 e & a).
  - "&" for a sixteenth between two eighth positions.
  - Tied notes in parentheses.
  - Sixteenth-rest positions.
  - Every bar sum.
  I found no wrong count. The reference-page examples (pp. 3-4) and the cover's two lines also add up.
- Ties: none crosses a time-signature change anywhere (checked on the keys, pp. 15-19). Every tie that crosses a barline stays inside one meter.
- Mixed-meter worksheets still contain meter changes:
  - WS5 and WS6 have a change on every line.
  - WS10 has changes on all 6 lines and uses 2/4, 3/4, 4/4, 6/8, 9/8 and 12/8.
- Other titles hold up. WS7 has sixteenth rests in 2/4, 3/4 and 4/4. WS8 has ties in 2/4, 3/4 and 4/4. WS9 has rests and ties in 6/8 and 9/8. WS2 has rests, ties and dotted rhythms.
- Counts and claims confirmed:
  - 20 pages: cover and notes on pp. 1-2, reference on pp. 3-4, worksheets on pp. 5-14, keys on pp. 15-19, terms on p. 20.
  - 10 worksheets with 6 lines each = 60 lines, 7 units.
  - "9 of 10 worksheets start with an example" is true: WS1-9 have an Ex line and WS10 has none.
  - The teacher-notes unit/page table, UPLOAD.md and tpt.json (pages 20, grades, files) all match the product.
  - The PDF footers "Answer key on page N" are correct: WS1-2 p.15, WS3-4 p.16, WS5-6 p.17, WS7-8 p.18, WS9-10 p.19.
- Note, minor: the 4-page PREVIEW pdf has footers such as "Answer key on page 16" although it contains no key. UPLOAD.md already says the preview has no key page, so this is not misleading.
- Notes (not blocking): worksheet 10 line 5 and worksheet 7 line 2 are dense, and some tie arcs sit close under the notes.

**Verdict: APPROVED**

Required fixes: none.
