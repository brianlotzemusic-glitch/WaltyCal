# QA: The Daily Read, Band Sight-Reading Book 3

Engineer self-inspection, 2026-12-10.

## Checked
- Validator: `python3 tools/tpt-validate.py tpt/125-band-sight-reading-book-3` returns OK.
- Zip: one top folder with READ-ME-FIRST.pdf, the full score, and 30 part books (32 files, about 27 MB).
- Music: 100 examples, 32 bars each, Level 3 to 5. All 12 minor keys plus Dorian, Mixolydian, Phrygian and Lydian. The automatic checks (ranges, rhythm, notation, chord and voice-leading, layout, percussion variety) pass, and the rest-collision check reports 0.
- Layout: all 30 part books are 50 pages plus cover, the score is 400 pages plus cover, and there are no LilyPond warnings or layout failures.
- Modal key signatures were checked on a trumpet page (D Dorian reads as E Dorian, two sharps; D Mixolydian as E Mixolydian, three sharps). The cover, the three preview images (2000 x 2000) and read-me pages 1 and 2 were viewed: no clipped text, no overlap.
- The listing makes no claim of audio or MusicXML, and no AI line appears in the product.

## Findings
- No required fixes.
- Non-blocking: the music is rule-generated and machine-checked but has not been played through by a human.
- Non-blocking: I did not look through every score page or every part book by eye.

**Verdict: APPROVED**

Required fixes: none.
