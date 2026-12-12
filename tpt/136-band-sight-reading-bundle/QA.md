# QA: Band Sight-Reading Bundle (five books)

Engineer self-inspection, 2026-12-12.

## Checked
- Validator: `python3 tools/tpt-validate.py tpt/136-band-sight-reading-bundle` returns OK.
- Members (repo copies, the reworked edition): 111 Foundation, 122 Book 1, 135 Book 2, 125 Book 3, 130 Book 4. Each member's zip is repacked unchanged into one folder per book, plus a 2-page START HERE guide. 500 examples, 5 scores, 150 part books.
- Price $85.00 against $124.95 for the five at $24.99 (32% off, saving $39.95); the description states the saving and that each book is also sold separately. Title is 76 characters.
- Cover (collage of the five member covers, 500 EXAMPLES, SAVE 32%), the three preview images and both guide pages were viewed at full size after fixes (the first cover had the headline overlapping the covers, and a preview caption wrapped; both fixed).
- Preview file is watermarked: the guide plus two member pages. No AI line; no audio or MusicXML claimed.

## Findings
- No required fixes.
- Non-blocking: the zip is about 132 MB. One third-party seller guide says TpT allows 200 MB per file; I could not confirm that against TpT's own help, so the first upload is a test of it.
- Non-blocking: the repo copies of Books 1, 3 and 4 are the reworked edition and differ from the listings currently live; the live Book 2 is a different build from 135. The bundle matches the repo, not the live listings.
- Non-blocking: grades are 6th, 8th, 10th and 12th (the validator allows at most four); the bundle spans grades 6 to 12.

**Verdict: APPROVED**

Required fixes: none.
