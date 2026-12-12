# QA: 139 Valentine's Day Music Bingo (independent review)

## Checks run
- `python3 gen.py --check`: CHECK OK (70 items = 29 L1 + 41 L2, 38 rhythm patterns, 30 boards, 51 pages, 4-page watermarked preview, fonts embedded).
- Rendered all 51 pages (contact sheets plus full-size looks at pages 2-5, 9-10, 11-19, 20, 35, 42, 49-51) and all four 2000 px images. No clipping, overlaps, blank pages or broken art found.
- Calling cards decoded from the pictures: all 70 (#1-#70 on pages 11-19). Every pattern's syllables match the drawn heads/rests, stems attach to the right edge going up, beams (one for eighths, two for sixteenths), dots and rests are correct, and each bar adds to 4 beats. Symbols decoded: quarter/half/dotted half/whole notes, quarter/half/whole rests, two eighths, four sixteenths, pp-ff, crescendo/decrescendo, repeat, segno, coda, fermata, treble/bass clef, sharp/flat/natural, six tempo words. All correct (treble clef G line 2, bass clef F line 4; accidental cards have stems on the left, down, for notes above the middle line).
- Full boards decoded from the pictures: 1, 16, 23, 30 completely (25 squares each), board 5/10 spot-checked; every square matched a calling card and matched the board data (read only after decoding). Calling-list counts (1 2 & 3 4, e & a, brackets for rests/held beats) recomputed for 14 patterns: all right.
- Uniqueness (own script on the board data): 15 L1 + 15 L2 boards, no duplicate layouts, no duplicate item sets, no shared winning line in either level; L1 boards use only cards #1-#29, L2 only #30-#70; each L1 item on 12 or 13 boards, each L2 item on 8 or 9 (matches the verification pages 9-10, and the figures printed in teacher notes, How to Play, cover and UPLOAD).
- Counts agree everywhere: 30 boards, 70 cards, 51 pages, 2 levels, 15 + 15 boards across cover, previews, teacher notes page table (1+1+1+1+4+2+9+30+1+1 = 51), UPLOAD.md bullets (sum 51) and tpt.json (pages 51; four thumbnails + preview exist).
- Listing: title "Valentine's Day Music Bingo | ..." is 78 chars (<= 80). Tags Valentine's Day, Games, Activities, Centers, Printables are all in TAG-OPTIONS.json; subject Music valid; grades 2nd-5th; price set. No mention of AI, handmade, hand-checked or classroom-tested in PDFs, UPLOAD.md or tpt.json (grep). Terms page and footer correct.
- No hero art or real-world object drawings: only hearts, notation and type.
- Level 2 (dotted half, whole, sixteenths, dynamics, signs, clefs, accidentals, tempo words) is appropriate for grades 3-5. Distinct from 107 (K-3 rhythm only, 4x4), 106 (symbols/terms only, no rhythm, no Valentine theme) and 103 (note-name reading).
- Tunes: none used (no songs, no lyrics), so no public-domain issue.

## Notes (not blocking)
- Rhythm patterns sit on a one-line staff with every stem up; this is stated on page 4 and is the usual percussion convention, though the note on the line would take a stem down under the strict "on the middle line" rule used for five-line staves.
- Cover mock-board shows hearts on a diagonal of cells besides the FREE space (reads as covered squares); it is decorative and does not match a real board.

**Verdict: APPROVED**

Required fixes: none.
