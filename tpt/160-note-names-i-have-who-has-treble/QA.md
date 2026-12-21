# QA: 160 Note Names I Have, Who Has (treble)

**Checks run**
- `gen.py --check`: CHECK OK (only the release-gate line is excluded).
- I recomputed everything from the drawn SVG in `build/resource.html` rather than from the generator's data.
  - Notehead pitch comes from height above the bottom line. All 48 cards have exactly two notes, the clef sits on the G line, and each stem is on the correct side and points the correct way.
  - Game 1 uses only E G B D F, all on lines. Game 2 uses F A C E in spaces, plus 8 review cards (G A, A B, B C, C D, D E, E G, F D, B F). No ledger lines.
  - Each game has 24 distinct note pairs. Every "Who has" prompt matches exactly one card, and every card is asked by exactly one other card.
  - Following the prompts from card 1 gives one closed 24-cycle in both games.
  - The cycle I traced equals the printed key order and the loop line: G1 1,3,9,10,8,13,24,5,14,20,19,12,17,6,2,18,15,11,7,22,21,4,16,23 and G2 1,19,17,2,14,8,7,13,11,24,21,6,22,3,15,23,9,4,5,10,16,18,20,12.
  - START is card 1 and END is the last card of each cycle (G1 card 23, G2 card 12).
- Looked at all 16 pages, cover.png and preview-1..3. Nothing is clipped or overlapping, and the cover notes are correct at full size. The PREVIEW watermark is present.
  - On the cover, card 3 (E, D), card 9 (G, F) and card 10 (B, E) are correct. Card 3's prompt "G then F" leads to card 9, and card 9's prompt "B then E" leads to card 10, so the arrows match.
  - Minor note, not blocking: in preview-2 the key-table crop ends mid-row (row 6 is half cut by its frame). It reads as a deliberate crop.

**Design judgement:** sound and teachable.
- Only 5 line notes exist, so single-note cards cannot make 24 unique cards. Two-note cards make 25 pairs per game, and the generator uses 24 of them.
- The cards are read left to right, and the teacher notes and the how-to page both say so.
- Game 2 has 16 FACE pairs plus 8 labelled REVIEW cards, which gives a real progression: lines first, then spaces, then mixed.
- Some pairs repeat a note ("D then D"). That is fine, and the loop still works.
- The teacher notes and the listing both explain the two-note design honestly.

**Listing and tpt.json**
- UPLOAD.md is accurate. It says two notes per card, Game 1 is line notes only, Game 2 is space notes plus 8 review cards that mix a space note with a line note, and there are no ledger lines, sharps or flats.
- "Lines and Spaces" in the title is correct, because Game 1 is lines and Game 2 is spaces. No single-note promise is made.
- Page count 16, card count 48 and the preview page numbers match the product.
- The title is 72 characters. There is no AI line. Grades are 3–6, the subject is Music, and the tags are valid. The files listed exist.

**Versus 152 (rhythm):** 152 is a rhythm loop; this is pitch-name reading with different content, keys and cover. The layout is shared, which is allowed.

**Verdict: APPROVED**
