# QA: The Daily Read, Band Sight-Reading Book 2

Engineer self-inspection, 2026-12-13.

## Checked
- Validator: `python3 tools/tpt-validate.py tpt/135-band-sight-reading-book-2` returns OK.
- Zip: one top folder with READ-ME-FIRST.pdf, the full score, and 30 part books (32 files, about 27 MB).
- Music: 100 examples, 32 bars each, Level 3 to 5, with the sharp-side keys in the lead (D, A, E, B, F#, C# and their minors). New tunes from the phrase-grammar composer; no tune shared with Books 1, 3 or 4. The automatic checks (ranges, rhythm, notation, chord and voice-leading, layout, percussion variety) pass, the rest-collision check reports 0, and the build has 0 layout failures (30 part books at 50 pages plus cover, score at 400 pages plus cover).
- The cover, the three preview images (2000 x 2000), read-me page 1 and a trumpet part page were viewed at full size: no clipped text or overlap.
- The listing makes no claim of audio or MusicXML, and no AI line appears in the product. Price $24.99, same as the other four books.

## Findings
- No required fixes.
- Non-blocking: the music is rule-generated and machine-checked but has not been played through by a human.
- Non-blocking: I did not look through every score page or every part book by eye.
- Owner confirmed on 2026-12-13 that no Book 2 listing exists on TpT, so this is a new listing, not a duplicate.

**Verdict: APPROVED**

Required fixes: none.
