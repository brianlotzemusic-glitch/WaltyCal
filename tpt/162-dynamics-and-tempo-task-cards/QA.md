# QA: 162 Dynamics and Tempo Task Cards (independent review)

## Checks run
- `gen.py --check`: CHECK OK (40 distinct cards, staves, hairpins, fermata, answers, boxes, cover/preview frames, 14 pages, preview 4 pages). `tools/tpt-validate.py`: OK.
- All 14 pages viewed at 40 dpi; card pages 6-9 at 110 dpi; cover.png, preview-1..3.png at full size; preview PDF at 60 dpi; key, reference pages at 80 dpi.

## Content
- Italian terms: spelling and meanings are standard (largo very slow, adagio slow, andante walking pace, moderato medium speed, allegro fast, vivace lively and fast, presto very fast, accelerando gradually faster, ritardando/rallentando gradually slower, a tempo back to the original speed, fermata hold longer, mezzo = medium, -issimo = very). Glossary is internally consistent.
- Ordering: largo < adagio < andante < moderato < allegro < vivace < presto. The ordering cards (34, 35) and compare cards (31-33) use only pairs/sets with no contested ties (vivace is never placed against allegro/presto). No BPM claims anywhere; the "no metronome numbers" note is accurate.
- Glyphs: cards 1-6, 9 show p, f, pp, mf, ff, mp, and pp among options; each matches its answer (card 5 is ff, not fff; cover card 5 also ff). Hairpins: card 7 `<` is crescendo, card 8 `>` is decrescendo; reference and cards 37/38 hairpins open the right way and sit under the staff. Fermata sits above the note (cards 10, 40, p5).
- Staff cards (36-40): 4/4 treble, quarter-note bars add to 4 (card 40: 1+1+2), stems on correct sides and directions, p/f under the right bars (card 39 gets louder), tempo word above bar (36 Presto).
- Key recomputed by hand for all 40: all match (e.g. 34 = B C A, 35 = B C D A, 36 C, 37 C, 38 B, 39 B, 40 A). Cards 8/18 use decrescendo / diminuendo; the teacher notes say each card uses only one name; acceptable.
- Record sheets: Level 1 = cards 1-10 (pp 10), Level 2 = 11-30 (p 11), Level 3 = 31-40 (p 12; 34 has 3 boxes, 35 has 4). Page references in footers, teacher notes, station directions, previews (key p13, scoot p3, refs p4-5) all correct.

## Listing
- Title is 79 characters (<= 80). Grades 3rd-6th = 4 boxes (README allows 1-4); grade 7 appears in title/description only, as UPLOAD.md states: acceptable. Subjects/tags/price/page count (14) agree with the PDF; no AI line.
- Cover: own-card drawing (logged in USAGE.md), reads at thumbnail size, nothing clipped. Previews watermarked, nothing clipped.

## Notes (non-blocking)
- Page 3 "Play it" suggests singing/playing a note, while the cover/preview say "no instruments" (it is an optional extra; singing needs none).

**Verdict: APPROVED**

Required fixes: none.
