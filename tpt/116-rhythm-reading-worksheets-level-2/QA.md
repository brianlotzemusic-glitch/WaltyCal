# QA: 116 Rhythm Reading Worksheets, Level 2

Reviewer did not build this product.

## Checks run
- `python3 gen.py --check`: CHECK OK (79 answered items re-derived from the drawing, 20 Letter pages, 4-page watermarked preview, fonts embedded, 2000x2000 images, no AI wording).
- `python3 tools/tpt-validate.py tpt/116-rhythm-reading-worksheets-level-2`: OK.
- Rendered all 20 pages at 70 dpi (page 11 at 130 dpi) and viewed them. Viewed cover.png, preview-1..3.png at full size. Cropped the cover staff to check its notes.

## Music
- Spot-recomputed against the drawn notation, bar by bar. Every bar adds to 2/4, 3/4 or 4/4: Step 1 A/B/C, Step 2 A/B/C, Step 3 A/B/C, Write the Syllables, Beats and Bars, the 10-point check and the cover staff.
- Syllables are consistent (ti-ka-ti-ka, ti-ti-ka, ti-ka-ti, tim-ka, tam-ti, syn-co-pa, ta-a-a, shh) and explained on the reference page.
- Counting convention: a held e/+ inside a dotted or held note is skipped, e.g. tam-ti = "1 (2) +". It is stated and consistent: reference page, key and box counts agree.
- Beams, flags, dots and rests are correct. Sixteenth beams are double. Dotted-eighth + sixteenth beam is correct. Rests sit at the right beats.
- Count-box numbers match the counts printed on the keys for every item I rechecked (Step 1 B, Step 2 B incl. #6 two-bar, Step 3 B #4/#5/#6).
- Match sheets: Step 1 C and Step 2 C letters match the drawings.
- Write-the-Measure (Step 3 C): every prompt adds to its bar. Key page draws the answers (4/4 ti-ka-ti syn-co-pa shh = 1+2+1).
- Check key: 3+3+2+2 = 10, consistent with the teacher page.
- Stems up on a one-line staff: ACCEPTABLE. The teacher page and reference page both state it ("the one-line staff convention"). Percussion one-line notation conventionally uses stems up.
- Page references: footers say "Answer key on page 17/18", which are correct. Teacher-page table pages (2, 3, 4-6, 7-9, 10-12, 13, 14, 15, 16, 17-18, 19-20) match the real layout. Key headings match printed sheet titles exactly.

## Artwork
- Cover, preview-1/2/3: nothing clipped or overlapping. The cover reads at thumbnail size. Cover notes: stems attached, beams correct, bars add to 4/4, syllables match.
- The preview is watermarked and shows the right pages.

## Listing
- Title: 75 characters (limit 80).
- Description: 20 pages, 12 worksheets; page breakdown adds to 20; no AI-disclosure line.
- tpt.json: grades 3rd-6th, Music, tags Worksheets/Printables/Activities/Assessment/Homework are all valid per the options files. Price $4.50. Files exist.

## Notes (non-blocking)
- Tune rule is n/a: there are no songs.

**Verdict: APPROVED**
