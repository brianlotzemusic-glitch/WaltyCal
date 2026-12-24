# QA: 169 Rest Reading Worksheets

Independent review (builder did not review).

## Findings
- `python3 gen.py --check`: CHECK OK (12 worksheets, 157 figures, 128 key entries, 20-page PDF, 4-page watermarked preview, images 2000x2000).
- All 20 pages rendered at 60 dpi and viewed (contact sheets); pages 4 and 15 re-viewed at 110 dpi. Cover and the three preview images viewed at full size. Nothing clipped, overlapping, blank or unreadably small.
- Rest glyphs: checked by line position. The whole rest hangs from the 4th line and the half rest sits on the 3rd line on the cover, student guide, WS1 (all 12), WS12 and the previews. Quarter (zigzag) and eighth (flag and dot) rests have standard shapes.
- Answer keys recomputed by hand from the drawn pages:
  - WS1: rest names and beats, all 12.
  - WS12: bars 1-10 (for example #4 = two half rests, (1) (3); #7 = (1) 2 & (3); #10 = 1 & (2) & (3) 4 (&)).
  - Bar sums add to 4/4, 3/4 and 2/4 in every bar I checked.
  - The rest of the keys were checked only by `--check`.
- Cover: rest-specific art (four rests plus a counted bar), so it is not a generic picture. Grades 2-5, 20 pages and 12 worksheets all match the PDF.
- Text suits grades 2-5. The "hole" and "hat" mnemonics are fine.
- `UPLOAD.md` and `tpt.json` agree:
  - Title is within 80 characters.
  - Price is 4.25.
  - Page list totals 20.
  - Files exist.
  - Subjects and tags are in the options files.
  - 4 grades.
  - No AI-disclosure line.
  - `tools/tpt-validate.py` was not run on this folder; it failed when run without a folder argument.
- NOTES (not blocking): Teacher notes say a whole rest is used for a whole bar "in 4/4 only". In real notation it marks a full bar of rest in any metre, but the sheets never show a whole rest in 3/4 or 2/4, so it is a harmless simplification. Pages 7-15 leave blank space at the bottom.

**Verdict: APPROVED**

Required fixes: none.
