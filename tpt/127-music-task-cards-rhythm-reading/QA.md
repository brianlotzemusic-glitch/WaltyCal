# QA: 127 Music Task Cards, Rhythm Reading (facts and sources)

Facts note written by `gen.py` on every build: what the product contains and where each convention comes from. All rhythms are original (generated in code); the counting syllables are the standard ones.

## Facts about the content
- 18 PDF pages: cover, teacher page, scoot directions, student reference, 6 card pages (8 cards each), bonus blank-card page, 2 record-sheet pages (48 boxes), 3 answer-key pages (16 cards each), thank-you page, terms page.
- 48 cards in three levels of 16. Level 1: quarter, half and whole notes and quarter rests. Level 2 adds paired eighth notes and eighth rests. Level 3 adds dotted half notes and dotted quarter plus eighth. No sixteenth notes.
- Meters: 2/4, 3/4 and 4/4. One bar on cards 1-6 of each level, on every match card and on 4/4 cards from level 2; two bars on the rest.
- Each rhythm is on a one-line staff with all stems up (stated on the teacher page); eighth pairs are beamed within a beat.
- Counts: 1 2 3 4 with & for the half beat, written where each note or rest starts. Claps = number of notes (rests are silent). Beats: a quarter note is 1 beat.
- Everything is drawn in code (Bravura glyphs, SVG lines); no pictures of real-world objects, no songs or lyrics.

## Conventions used (standard notation and teaching references)
- Source: Time signatures, bar sums, dots and beaming within a beat: Elaine Gould, Behind Bars (Faber Music, 2011), rhythm and beaming chapters; The Oxford Dictionary of Music, entries "Time signature", "Dotted note", "Rest".
- Source: Rhythm syllables ta, ti-ti, ta-a, ta-a-a, ta-a-a-a: standard Kodaly-style rhythm syllables used in general music classes; tam-ti for a dotted quarter plus eighth is the common spelling in the same tradition. Rests are written (rest) and not spoken.
- These references were not opened on this machine; the conventions are standard and were written from general knowledge.

## Cards (the data the pages and key are built from)
Cards per level and task type:

| Level | Tasks |
|---|---|
| Level 1 | Clap and count 4, Write the counts 4, How many beats 3, Match the words 3, Write the syllables 2 |
| Level 2 | Clap and count 4, Write the counts 4, How many beats 3, Match the words 3, Write the syllables 2 |
| Level 3 | Clap and count 4, Write the counts 4, How many beats 3, Match the words 3, Write the syllables 2 |

| Card | Level | Task | Meter | Bars | Syllables | Answer |
|---|---|---|---|---|---|---|
| 1 | 1 | Clap and count | 4/4 | 1 | ta-a-a-a | 1 clap |
| 2 | 1 | Write the counts | 3/4 | 1 | ta-a (rest) | 1 3 |
| 3 | 1 | How many beats (total) | 2/4 | 1 | ta (rest) | 2 beats |
| 4 | 1 | Match the words | 4/4 | 1 | ta-a ta ta | B |
| 5 | 1 | Clap and count | 3/4 | 1 | (rest) ta-a | 1 clap |
| 6 | 1 | Write the counts | 4/4 | 1 | ta-a (rest) ta | 1 3 4 |
| 7 | 1 | Write the syllables | 3/4 | 2 | ta-a ta | ta ta (rest) | ta-a ta | ta ta (rest) |
| 8 | 1 | Match the words | 3/4 | 1 | ta (rest) ta | C |
| 9 | 1 | Clap and count | 2/4 | 2 | ta ta | (rest) ta | 3 claps |
| 10 | 1 | Write the counts | 4/4 | 2 | ta-a ta ta | ta-a ta (rest) | 1 3 4 | 1 3 4 |
| 11 | 1 | How many beats (sound) | 4/4 | 2 | ta (rest) ta-a | ta-a ta ta | 7 beats |
| 12 | 1 | Write the syllables | 2/4 | 2 | ta (rest) | (rest) ta | ta (rest) | (rest) ta |
| 13 | 1 | Match the words | 4/4 | 1 | ta ta (rest) ta | A |
| 14 | 1 | Clap and count | 2/4 | 2 | ta ta | ta-a | 3 claps |
| 15 | 1 | Write the counts | 3/4 | 2 | (rest) ta-a | ta-a ta | 1 2 | 1 3 |
| 16 | 1 | How many beats (silence) | 4/4 | 2 | ta (rest) ta-a | ta ta ta-a | 1 beat |
| 17 | 2 | Clap and count | 4/4 | 1 | (rest) ti ti-ti ti-ti (rest) ti | 6 claps |
| 18 | 2 | Write the counts | 3/4 | 1 | ta-a ti (rest) | 1 3 & |
| 19 | 2 | How many beats (sound) | 2/4 | 1 | (rest) ti (rest) ti | 1 beat |
| 20 | 2 | Match the words | 4/4 | 1 | ta ti (rest) ta (rest) ti | A |
| 21 | 2 | Clap and count | 3/4 | 1 | (rest) ti-ti (rest) | 2 claps |
| 22 | 2 | Write the counts | 4/4 | 1 | ta (rest) ti ti-ti ti-ti | 1 2 & 3 & 4 & |
| 23 | 2 | Write the syllables | 3/4 | 2 | ta-a ti (rest) | (rest) ti ta ta | ta-a ti (rest) | (rest) ti ta ta |
| 24 | 2 | Match the words | 3/4 | 1 | ta ti-ti (rest) | C |
| 25 | 2 | Clap and count | 2/4 | 2 | (rest) ti (rest) ti | ti (rest) (rest) ti | 4 claps |
| 26 | 2 | Write the counts | 4/4 | 1 | ti (rest) ti-ti ti-ti ta | 1 & 2 & 3 & 4 |
| 27 | 2 | How many beats (silence) | 4/4 | 1 | ti-ti (rest) ti ti (rest) ta | 1 beat |
| 28 | 2 | Write the syllables | 2/4 | 2 | ta ti-ti | ti-ti (rest) ti | ta ti-ti | ti-ti (rest) ti |
| 29 | 2 | Match the words | 4/4 | 1 | ti-ti ti (rest) ti-ti (rest) ti | B |
| 30 | 2 | Clap and count | 2/4 | 2 | ti (rest) ta | ti-ti ti-ti | 6 claps |
| 31 | 2 | Write the counts | 3/4 | 2 | ta-a (rest) ti | (rest) ti ti-ti ti-ti | 1 3 & | 1 & 2 & 3 & |
| 32 | 2 | How many beats (total) | 4/4 | 1 | ti-ti ti (rest) ti-ti ti (rest) | 4 beats |
| 33 | 3 | Clap and count | 4/4 | 1 | ti-ti tam-ti ta | 5 claps |
| 34 | 3 | Write the counts | 3/4 | 1 | ta-a-a | 1 |
| 35 | 3 | How many beats (total) | 2/4 | 1 | tam-ti | 2 beats |
| 36 | 3 | Match the words | 4/4 | 1 | ti-ti ti (rest) tam-ti | C |
| 37 | 3 | Clap and count | 3/4 | 1 | tam-ti ti-ti | 4 claps |
| 38 | 3 | Write the counts | 4/4 | 1 | tam-ti tam-ti | 1 & 3 & |
| 39 | 3 | Write the syllables | 3/4 | 2 | ta-a-a | ti-ti (rest) ti ti-ti | ta-a-a | ti-ti (rest) ti ti-ti |
| 40 | 3 | Match the words | 3/4 | 1 | ta tam-ti | A |
| 41 | 3 | Clap and count | 2/4 | 2 | tam-ti | ti-ti ta | 5 claps |
| 42 | 3 | Write the counts | 4/4 | 1 | ta-a-a ti-ti | 1 4 & |
| 43 | 3 | How many beats (sound) | 4/4 | 1 | tam-ti ti (rest) ti (rest) | 3 beats |
| 44 | 3 | Write the syllables | 2/4 | 2 | tam-ti | ti-ti ti-ti | tam-ti | ti-ti ti-ti |
| 45 | 3 | Match the words | 4/4 | 1 | ta (rest) ti tam-ti | B |
| 46 | 3 | Clap and count | 2/4 | 2 | (rest) ti-ti | tam-ti | 4 claps |
| 47 | 3 | Write the counts | 3/4 | 2 | tam-ti ti-ti | tam-ti ta | 1 & 3 & | 1 & 3 |
| 48 | 3 | How many beats (silence) | 4/4 | 1 | (rest) ta-a-a | 1 beat |

## Checks run by `gen.py --check`
- Every drawn rhythm (cards, match options, key lines, cover and preview images) re-read from the glyphs: note and rest glyphs, dots, beams, time signature digits, barlines; every bar adds up to its time signature.
- Claps, beat totals (all, sound, silence), counts and syllables recomputed from what was drawn and matched to the key; each match card has exactly one option that fits the words and the key letter points at it.
- Layout: gaps between glyphs and to barlines, count labels clear of barlines, page overflow, footers, images 2000x2000 with clear edges, banners clear of the title, fonts embedded.

## Independent QA review
- `gen.py --check` passed (48 cards, 18 pages, QA.md facts only); `tools/tpt-validate.py` printed OK.
- All 18 PDF pages rendered at 75-100 dpi and viewed; card pages and key pages at 100 dpi, tricky cards (29, 30, 33, 34) at 220 dpi; cover.png and preview-1..3.png viewed at full size. No clipping, overlaps or blank-page problems. Dots sit in the space above the line; stems and beams attach correctly; the PREVIEW watermark is on the preview images.
- Decoded all 48 cards from the drawings (time signature, every note and rest, bar sum, task answer) and compared them with the three key pages. All 48 agree: bars add to 2/4, 3/4 and 4/4; claps, beat totals (all, sound, silence), written counts, syllables and the A/B/C letters match. Record sheet boxes 1-48 and each card's "Answer in box N" match the numbering; pages 12 (1-24) and 13 (25-48) are as the scoot page says.
- Match-the-words cards 4, 8, 13, 20, 24, 29, 36, 40, 45: each has exactly one option that fits the words (B, C, A, A, C, B, C, A, B). The other options differ in note values or bar sum.
- Level progression is correct: Level 1 has only quarter, half, whole notes and quarter rests. Level 2 adds beamed eighth pairs and eighth rests. Level 3 adds dotted half and dotted quarter plus eighth. There are no sixteenth notes.
- Syllables (ta, ti-ti, ta-a, ta-a-a, ta-a-a-a, tam-ti, (rest)) and the counts (1 & 2 &) are explained on the Teacher and Student Reference pages and are used consistently. The teacher page and the reference page both state the one-line staff with all stems up.
- Page references are all correct: card pages 5-10, bonus page 11, record sheets 12-13, key 14-16, answer key pointers on the cards, and the teacher-page statements about card pages and the key.
- The teacher page and scoot directions are usable by a substitute: set-up, timing table, a rest stop and a variations list.
- Listing: title is 75 characters. The description matches the product (18 pages, 48 cards, 3 key pages, 2 record-sheet pages). There is no AI-disclosure line and no bundle claim. Grades 2nd-5th are valid. Subject "Music" and all 5 tags are in the option files. Price is 4.50. Files exist.
- Notes (do not block): the scoot picture shows 8 desks while the text speaks of 16 students; the "(rest)" word in the match cards has no stated length, but every option resolves to exactly one match.

**Verdict: APPROVED**
