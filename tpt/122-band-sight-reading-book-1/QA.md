# QA: The Daily Read, Band Sight-Reading Book 1

Engineer self-inspection, 2026-12-07.

## Checked
- Validator: `python3 tools/tpt-validate.py tpt/122-band-sight-reading-book-1` returns OK.
- Zip: one top folder with READ-ME-FIRST.pdf, the full score, and 30 part books (32 files, about 26 MB).
- Music: 100 examples, 32 bars each, Level 3 to 5. The automatic checks (ranges, rhythm, notation, layout, percussion variety) pass and the rest-collision check reports 0.
- Layout: all part books are 50 pages plus cover and the score is 400 pages plus cover, with no layout failures.
- Cover and preview images (2000 x 2000) were viewed: no clipped text, no overlap.
- READ-ME-FIRST.pdf (5 pages) was viewed: the contents tables and the parts list fit without overflow.
- Preview PDF is watermarked. The listing makes no claim of audio or MusicXML, and no AI line appears in the product.

## Findings
- No required fixes.
- Non-blocking: the music is rule-generated. It is checked automatically but has not been played through by a human.

**Verdict: APPROVED**

Required fixes: none.

## Re-check after the rework (2026-12-13)
New tunes from the phrase-grammar composer (varied phrase types, no tune shared with the other books); score and all 30 part books re-engraved. Checks re-run on this build: automatic music checks pass, layout failures 0, rest-collision check 0, all 30 part books 50 pages plus cover, score 400 pages plus cover. The zip, cover, three previews, preview PDF and read-me were rebuilt and the cover, previews and a part-book page were viewed at full size: no clipped text or overlap. Listing text, price, grades and tags are unchanged; only the files are replaced.

**Verdict: APPROVED**
