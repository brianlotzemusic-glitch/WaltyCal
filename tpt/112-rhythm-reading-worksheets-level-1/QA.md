# QA: 112 Rhythm Reading Worksheets, Level 1

Independent review, 5 Dec 2026. `python3 gen.py --check` passes (CHECK OK, 81 answered items, 20 pages, preview 4).

## What I checked
- Rendered all 20 pages at 70 dpi, plus 120 dpi crops of pages 4-15 and 200 dpi crops of both answer-key pages. Looked at cover.png and preview-1..3.png at full size and all 4 PREVIEW pages.
- Decoded the DRAWN notation on every worksheet (pp. 4-15), cover cards and key pages: quarter (filled, stem), beamed eighth pair, half (open, stem), quarter rest, half rest (block on the line). All stems up; beams, bar lines, time-signature digits fine; every bar sums to 2/4 or 4/4 (two-bar patterns on pp. 10-12 add up bar by bar). Printed syllables and count boxes match the drawing on every row.
- Recomputed every answer-key entry: pp. 4-13 syllables and counts (all 81 match), match letters p. 6 C E A B D, p. 9 C D E A B, p. 12 E C A B D, practice p. 14 (beats 1 1 2 2 1; 2/4 4/4 2/4 4/4; missing 3 2 1) and the 10-point check (1.x syllables, 2.x counts, 3.1 B, 3.2 C, 4.1 = 4, 4.2 = 2; 3+3+2+2 = 10). All correct.
- Listing: title 72 characters; tags, subject and grades (1st-3rd, 3 boxes) exist exactly in the option files; price 4.50; 20 pages; included list adds to 20 with the cover; preview 4 pages; no brands or characters.
- AI wording: grep of pdftotext (product and preview), UPLOAD.md and tpt.json finds nothing. No SOURCES.md (not required; no tunes). Rule met.
- Cover and previews: notation on the cover cards is correct (4/4 ti-ti ti-ti ta ta; ti-ti ta + half rest with counts 1 + 2 (3) (4)); stems attached, nothing clipped.

## Findings
1. **UK spelling (US-spelling rule).** Page 16 reads "Colour or tick one box for each line." It also shows in the preview-3 thumbnail. Must be "Color".
2. **Answer-key notation is too small.** On pp. 17-18 the staff space is about 4 pt, so note heads are about 5 pt wide and the time-signature digits about 6 pt. In the beamed-eighth rows the heads nearly touch and read as a blob (for example Step 2 A row 3 "ti-ti ti-ti"; Step 3 key rows). The two-bar counts on p. 18 (Step 3 B rows 3 and 6) are about 6 pt text. A teacher checking a printed copy would struggle. Both key pages have free space at the bottom (about 10-15%).
3. Non-blocking: p. 15 intro says "The caller can clap any rhythm for Part 3". Part 3 is read, not clapped, and "the caller" is not defined; say "your teacher". preview-1.png has a large empty band under the three pages (about 25% of the image).
4. The `build/` folder (HTML sources, intermediate PNGs, jobs.json) sits in the product folder; the other products' convention decides whether it ships. Not a buyer issue.

**Verdict: REJECTED**

Required fixes:
1. Page 16: change "Colour" to "Color" (gen.py source), rebuild so product PDF, preview and preview-3.png carry it; re-run `--check`.
2. Answer keys (pp. 17-18): draw the key notation with a staff space of at least 5.5 pt (note heads at least 7 pt wide, time-signature digits at least 8 pt, count text at least 8 pt), with eighth-pair heads visibly separate. Keep 20 pages: use the free space at the bottom of each key page and, if the two columns no longer fit, put the practice and check keys as text-only answers (the syllables/counts/letters are the answers) or narrow the notation to the first bar. Update preview-2.png and the PREVIEW page 4 to match.
3. (Optional, recommended) Page 15 wording "The caller" to "Your teacher".
