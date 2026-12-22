# QA: 163 Band Rhythm Counting Worksheets, Level 2 (22 Dec 2026)

Independent review; nothing was fixed.

## Checks run
- `python3 gen.py --check`: CHECK OK (60 exercises, 143 measures, 60 ties; 20 PDF pages, 4-page preview, images 2000x2000). `tools/tpt-validate.py`: OK.
- My own recompute (separate parser over `build/resource.html`, not gen.py's code) of every rhythm line: all 60 worksheet lines, the 60 key lines, the 6 worked examples and the reference-page examples. Every measure sums to its meter (4/4, 3/4, 2/4, 2/2, 6/8). Every written count equals the position of the note start under the stated system. Tied-to notes are in (parentheses) throughout. Zero mismatches.
- Worksheet tokens equal key tokens on all 60 lines (worksheet 1-10 line by line; keys on pp. 15-19 match their worksheets). I read key pages 15 and 19 and the sheet 7 page at 110 dpi.
- Ties: every tie joins two consecutive notes (never a rest, never a line start or end). The staff has one line, so all tied notes are the same pitch. The arcs are drawn between the heads, including over a barline (8.1, 8.6, 9.x).
- Syncopation: the examples (e-q-e, q-h-q, e-q.) really are syncopated; the notes land on the & and are held over the next beat.
- Counting choices: cut time as 1 & 2 & (half note = the beat, quarter = &) is a standard counting-in-two system and is applied consistently. There are no eighths in 2/2, so no 1 e & a problems. 6/8 as 1-6 matches 037. The teacher notes mention the common alternatives (1 2 3 4 in cut time; 1-la-li in 6/8). The (parentheses) for tied notes is a clear pedagogical convention explained on the reference page and on each tie worksheet.
- Page references: footers "Answer key on page 15/15/16/16/17/17/18/18/19/19" all correct. Key pages list worksheet pages 5-14 correctly. Unit guide pp. 5-14 and keys pp. 15-19 are correct. The page count of 20 and the description's per-section counts match the PDF.
- Previews: preview PDF = ref p.3, ws 3, ws 7, ws 9, watermarked, no key page. preview-1..3 and cover.png viewed at full size; no whole key page shown (preview-2 shows only the reference pages' own worked examples, and preview-3 shows unfilled first lines).
- Cover: "Band Rhythm Counting Worksheets", Level 2, "Write in the counts", grades 6-9, 20 pages, answer keys; legible at thumbnail size. The notation on the cover (stems, tie arcs, rests, the cut-time and 6/8 signatures) is correct. Nothing clipped.
- Listing: title is 74 characters, leads with the true searched words. tpt.json grades 6th-9th (four boxes), subjects/tags are valid options, price $5, no AI line. Description matches the product.
- Overlap with live 037: 037 has no ties, syncopation or cut time. Only worksheet 1 revisits dotted quarter + eighth (disclosed as a warm-up). 6/8 here is new (ties, rests, mixed). Level 2 is new content.

## Notes (not blocking)
- Line 9.2 (q q q~ | q~ q q) repeats as 10.3.
- Worksheet 5 line 2 (and a few lines on 5/6) contain no syncopation; the worksheet mixes plain and syncopated lines.
- Owner question on the logo beside HUDSON BEAT remains open per UPLOAD.md.

**Verdict: APPROVED**
