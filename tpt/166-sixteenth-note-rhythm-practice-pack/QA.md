# QA: 166 Sixteenth Note Rhythm Practice Pack

Reviewer: independent (did not build it).

## Checks run
- `python3 gen.py --check`: CHECK OK (80 exercises, 112 measures). `tools/tpt-validate.py`: OK.
- Title is exactly 80 characters (counted). It leads with "Sixteenth Note Rhythm Practice Pack", which is true of the product, and the extra words (Count, Clap & Write; Grades 3-6; No Prep) are true too.
- tpt.json: grades 3rd-6th, subjects Music and Music Composition, tags Worksheets, Printables, Activities. All appear in SUBJECT-OPTIONS.json and TAG-OPTIONS.json. 20 pages, 4 watermarked preview pages and all 4 images are listed and exist. UPLOAD.md matches the product: page list, 3 levels, "ta-ka-di-mi mentioned once", no dotted notes or ties, no AI line.
- Own code: rebuilt all exercises from gen.py data. Every measure of every line (worksheets, examples, clap lines, compose samples) sums to 2/4, 3/4 or 4/4. Compared the green counts printed on all 4 key pages with the counts I recomputed (pdftotext word boxes, 32 rows): 0 mismatches.
- By eye at 110 dpi: all 10 worksheets and all 4 keys, the reference, clap-and-say, teacher notes, record sheet and terms pages, plus a 200 dpi zoom on a stub-beam line. Recomputed fully ws1, ws2, ws3, ws5, ws6, ws7, ws8 and ws9 against their key lines, and ws4 and ws10 in part (all lines read against the notation). All match.
- Beaming is correct: double beams on sixteenths, a full-length primary beam plus a short secondary beam over the two sixteenths in eighth+2 sixteenths and 2 sixteenths+eighth, and stub beams on the lone sixteenths in sixteenth+eighth+sixteenth. Stems are on the head's right edge and go up on the one-line staff. Half and quarter rests sit correctly. Half notes fall only on beats 1 and 3 in 4/4 and on beat 1 in 3/4.
- Ws8 "fill the missing beat": every blank beat's counts give exactly one possible pattern, and the key draws it. Ws9 "match the counts": all 5 count lines are valid rhythms with no rests, and the key agrees. Compose samples satisfy Tasks A, B and C. Task C's "end with a quarter" holds across the 4 bars, since C2 ends on a quarter.
- Page references are correct: level guide pp. 5-14, worksheet footers point to key pages 16-19, record sheet lists pages 5-14, and its totals (6, 8, 5, 12) match the worksheets. No grammar errors ("1 beats" etc.: none).
- Grade fit 3-6 is fine. Clap-and-say table (3 claps for the 3-note beats) is right.
- Overlap: 037 and 163 are band rhythm counting without sixteenth notes. This is new content for grades 3-6.
- Previews: cover shows type ("Practice Pack", worksheet sample), grade (3-6, 20 pages) and one benefit (No Prep). preview-1..3 and the preview PDF show real student pages (reference, ws1, ws6, ws8, ws10 first lines). No key page appears in any preview, and the preview PDF is watermarked.

## Notes (not blocking)
- Answer key cells are small, so counts on the sixteenth-heavy lines sit close together (e.g. ws9 lines 1 and 4). They are readable.
- The ws8 key does not highlight the beat that was missing. The note says "the drawn beat is the one that was missing", which is enough.

**Verdict: APPROVED**
