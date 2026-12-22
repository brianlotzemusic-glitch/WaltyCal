# QA 149 Treble Clef Note Name Task Cards

- `python3 gen.py --check`: CHECK OK (48 unique cards, key/record sheets/PDF text agree, boxes end above footer).
- Rendered all 15 PDF pages, the 4 preview pages and the 4 thumbnails and looked at each. No box touches a footer; nothing clipped; preview watermarked.
- All 48 cards read by eye from the rendered image and compared with the key (pp. 5-10 vs p. 14): every note position matches. Stems are on the correct side and direction (up below the middle line, down on or above it); C4 has its ledger line, A5 has its ledger line, D4 sits under the staff, G5 above it.
- Single-note cards (2,6,12,14,16,26,27,28,30,34,35,44,46): exactly one correct letter among three, distractors plausible. Counts 5/4/4 match the teacher table.
- Record sheets 11-13 numbering and 2/3-letter boxes match the cards (cards with 3 choices get 1 box); key numbering 1-48 matches.
- Scoot directions are workable (number order, timing, class-size tips); page references (3, 4, 5-10, 11-13, 14, 15) are right.
- UPLOAD.md vs tpt.json vs PDF: title is 70 chars; 15 pages; $4.50; grades 2-5; subject Music; all six tags are in TAG-OPTIONS.json; no mention of AI, handmade or classroom-tested.
- Distinct from 006 (winter, 72 clip cards), 103 bingo, 113 worksheets, 124 bell-ringers, 128 bass clef (title differs; the difference is explained in UPLOAD.md).
- Notes only (not blocking): the second staff line from the top looks slightly heavier at some zoom levels; the cover's mock card 7 has one note while the real card 7 has two.

**Verdict: APPROVED**

## Fix, 21 Dec 2026 (owner request)
free preview showed the whole answer key; now a blank record sheet, and the key in the third thumbnail is blurred. Rebuilt from gen.py; changed pages and images checked by the fixing session (no separate inspector agent).
