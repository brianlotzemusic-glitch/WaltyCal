# QA 103 Music Note Bingo, Treble and Bass Clef

Independent checks (own script, not gen.py, decoding the final build HTML from drawn coordinates: staff lines, notehead y, clef glyph, ledger lines, stem side/direction/length):
- Every drawn note on the cover hero, 32 calling cards, master list (32 rows) and all 30 boards (560 squares): letter+octave derived from clef and position (treble bottom line E4, bass G2, ledger lines incl. A3 B3 A5 B5, C2..D4) equals the stated answer. 0 mismatches. Stems and ledger lines correct.
- Card answer strips, master list, and verification page (letter, clef, position text, ledger count) agree for all 32.
- 30 boards distinct; 1-15 = all 16 treble notes (4x4), 16-20 = all 16 bass notes (4x4), 21-30 = 24 of 25 mixed notes + FREE (5x5), each missing a different note. Level labels and page refs (boards 11-40, cards 7-10, master 5, reference 4, blanks 41-42, recording 43) correct.
- Own simulation: first bingo is shared by two or more boards in ~34% (L1), ~27% (bass), ~21% (mixed) of games; mean first bingo 5.9 / 6.9 / 9.6 calls. Boards share no identical line, but ties do happen.
- All 44 pages, PREVIEW PDF (4 pp) and cover/preview-1..3 viewed at full size. No notation defects. Notes only: blank-board staves render with uneven line weights; recording sheet offers "row 1-5" on 4x4 levels; preview-2 has a blank band under its heading.
- Tunes: none. No brands or characters. tpt.json: title 69 chars, non-seasonal, subject Music, tags Games/Activities/Printables (all exact entries), 4 grades, $5.00, disclosure line present.

## Defects found and fixed (gen.py, rebuilt last; outputs newer than gen.py)
1. Over-claim: "no two boards share a winning row, column or diagonal, so two students cannot win on the very same line" (teacher notes p2, UPLOAD description) misleads, since ties on one call occur. Reworded to "every board is a different arrangement of its notes; Level 1 and bass boards use the same 16 notes in a different order; each mixed board leaves out a different note; two students can complete a line on the same call, so agree a tie rule first". Preview-1 text "different layout with no shared winning line" changed to "a different arrangement of the notes".
2. Cover: bottom amber strip "HUDSON BEAT · MUSIC GAMES SERIES" was clipped by the black band and named a series not in the product. Removed.

gen.py --check: OK. tools/tpt-validate.py: OK.

**Verdict: APPROVED**
