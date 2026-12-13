# QA: The Daily Read, Band Sight-Reading Book 4

Engineer self-inspection, 2026-12-11.

## Checked
- Validator: `python3 tools/tpt-validate.py tpt/130-band-sight-reading-book-4` returns OK.
- Zip: one top folder with READ-ME-FIRST.pdf, the full score, and 30 part books (32 files, about 27 MB).
- Music: 100 examples, 32 bars each, Level 3 to 5, with modulation in the lead: key changes to near keys, a final section that lifts up a step, and enharmonic respelling of the key signature (F# and Gb, C# and Db, B and Cb, and the minors). The automatic checks (ranges, rhythm, notation, chord and voice-leading, layout, percussion variety) pass, and the rest-collision check reports 0.
- Layout: all 30 part books are 50 pages plus cover, the score is 400 pages plus cover, and there are no LilyPond warnings or layout failures.
- A trumpet page with an enharmonic example was viewed. The cover, the three preview images (2000 x 2000) and all five read-me pages were viewed: no clipped text, no overlap.
- The listing makes no claim of audio or MusicXML, and no AI line appears in the product.

## Findings
- No required fixes.
- Non-blocking: the music is rule-generated and machine-checked but has not been played through by a human.
- Non-blocking: I did not look through every score page or every part book by eye. About 40 examples (ground-bass and round forms in keys with no enharmonic twin) stay in one key; their Focus notes do not mention a key change.
- Non-blocking: enharmonic keys with 6 to 7 accidentals are hard to read by design; transposed parts are respelled to at most 7 accidentals.

**Verdict: APPROVED**

Required fixes: none.

## Re-check after the rework (2026-12-13)
New tunes from the phrase-grammar composer (varied phrase types, no tune shared with the other books); score and all 30 part books re-engraved. Checks re-run on this build: automatic music checks pass, layout failures 0, rest-collision check 0, all 30 part books 50 pages plus cover, score 400 pages plus cover. The zip, cover, three previews, preview PDF and read-me were rebuilt and the cover, previews and a part-book page were viewed at full size: no clipped text or overlap. Listing text, price, grades and tags are unchanged; only the files are replaced.

**Verdict: APPROVED**
