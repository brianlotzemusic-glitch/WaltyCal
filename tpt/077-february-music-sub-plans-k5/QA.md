# QA: 077 February Music Sub Plans K-5 (re-review of the trumpet picture change)

Reviewed independently (QA agent). Change under review: the code-drawn `trumpet` picture in `gen.py` `pic()` replaced by a rounded blue label box reading TRUMPET; p24 instruction now "...to its picture or label."; cover, preview-1..3 and PREVIEW pdf rebuilt.

## Findings
1. Scope of diff: `gen.py` (7 lines: the trumpet branch and the p24 instruction), rebuilt PDF, PREVIEW pdf, cover, preview-1..3 and `build/` renders only. `UPLOAD.md`, `tpt.json`, `SOURCES.md` unchanged.
2. Text diff, old vs new PDF (`pdftotext -layout`): only the added TRUMPET label text (pp 8/11 thumbnails, 22, 23, 24, 35-37 style card/key thumbnails, 42), the p24 instruction wording, and column-spacing shifts from the wider label text. Page count 48 old and new. No other wording changed.
3. `python3 gen.py --check`: fails only on "release exists" and "uploaded exists" (live-product markers). Everything else passes, including word search (TRUMPET r3c2 diagonal), crossword (TRUMPET 5 across), bingo and the match key.
4. Pictures checked at 60 dpi on all 48 pages, 150 dpi on pp 22, 24, 42: the label is legible, centred in its footprint, not clipped, same visual size as its neighbours; black outline and blue fill match the other pictures.
5. K-2 match (p24): six words HEART, DRUM, LANTERN, TRUMPET, PIANO, GONG against heart, drum, lantern, gong, piano and the TRUMPET label (right column shuffled). All six match unambiguously (the trumpet is the only picture that is a label, and "picture or label" tells the sub so). Key on p42 draws heart-heart, drum-drum, lantern-lantern, trumpet-label, piano-piano, gong-gong; every line agrees.
6. Day 4 cards (p22): TRUMPET label above the word TRUMPET; redundant but harmless and consistent. Preview-3 thumbnail shows it correctly.
7. Cover: artwork is the heart drum, lantern and snowflake only; no trumpet ever on it and none now; reads well at full size. preview-1..3 at 2000 px: no old trumpet drawing. `grep` of the whole folder and `build/` for the old trumpet path data finds nothing.
8. Listing accuracy: UPLOAD.md says "picture cards" and "match words to pictures"; still true (heart, drum, lantern, piano, gong, cymbal, card remain drawn pictures; trumpet is a label card). No claim of a trumpet picture or "drawn instruments". Page count 48 everywhere. Optional, not required: no listing change needed.

**Verdict: APPROVED**

Required fixes: none.
