# QA: 184 Middle School Music Sub Plans Grades 6-8, Set 2

## Findings
- `python3 gen.py --check` passes (CHECK OK). No generated file changed (mtimes unchanged). Product PDF has 32 pages, preview PDF 4 pages.
- All 32 pages rendered at low resolution and viewed. cover.png, preview-1/2/3 and all 4 preview-PDF pages viewed at full size. Worksheets 2B and 3B (the only notation-like art) checked at 110 dpi.
- No instrument is drawn. Only plain shapes and text. Dynamics are Bravura glyphs; the crescendo and decrescendo wedges open and close the right way. Road-map repeat signs and brackets are drawn correctly.
- Content, checked by hand against the printed keys:
  - Day 1: families, odd-one-out rows, 16-instrument sort and string order are right. Orchestra totals 27/10/11/4 = 52, largest family strings.
  - Day 2: tempo order largo, adagio, andante, moderato, allegro, presto is correct. Dynamics meanings are right. BPM answers 1, 20, 45 and 30 s are right. On the strip, p is in bar 1, the crescendo spans bars 2-3, f is in bar 4, ritardando is over bar 5 and pp is in bar 6, matching the key.
  - Day 3: the repeat, ending and D.C. al Fine rules are correct. Road maps give 12, 14, 9 and 9 measures, and each order matches the drawing. Piece I has no start sign, so it goes back to bar 1. Piece III stops at Fine over bar 3.
  - Day 4: job descriptions are correct. Schedule times 8:30 to 4:15, tuning 345 min, driving 75 min, span 7 h 45 min are all right.
  - Day 5: log arithmetic 28 and 82 is right. The chant is printed on the script and timed with a clock, so no recording is needed.
  - Each MC question has one defensible answer.
  - Every day's steps add to 45 (40 without the optional step), and the minute ranges are contiguous.
  - Answer-key page references (25-29), exit tickets (30) and note-back form (31) are true on every page.
  - "10 worksheets", "5 readings", "5 keys", "32 pages" and "4 watermarked preview pages" are all true. UPLOAD.md and tpt.json agree with the product: Music subject, grades 6-8, files exist.
  - Quibbles that do not block: Day 2 Say line "Four taps is the same as one count of fifteen seconds times four" is clumsy. Day 3 call-and-response step prints a double period (`quiet.”.`).
- **Buyer-visible contradiction:** preview-2.png (thumbnail 3) says "Three steps, five minutes of prep". Teacher notes (page 2, product and listing images) say "SET UP (ABOUT 10 MINUTES, ONCE)".

## Sources checked
- Piano strings: sources found (Yamaha piano structure page, Splice, Hyperphysics) put a grand at about 230 strings (10 single + 18 double + 60 triple = about 226). "More than two hundred" is true.
- The BLS Occupational Outlook Handbook entries for the job descriptions did not come up in search. The descriptions are generic, standard and accurate, so this does not block.
- Instrument families, tempo and dynamics terms, repeat signs and D.C. al Fine are standard, and I verified them from my own knowledge. SOURCES.md items marked CONFIRM are fine as worded. No facts depend on a number I could not confirm.

## Required fixes
1. Make the prep claim consistent. Change preview-2.png ("five minutes of prep") or the Teacher notes ("about 10 minutes") so that they agree. Rebuild, and re-check the preview image.

**Verdict: REJECTED**
