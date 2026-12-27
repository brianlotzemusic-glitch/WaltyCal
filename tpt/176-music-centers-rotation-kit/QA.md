# QA: 176 Music Centers Rotation Kit (third review)

## Checks run
- `gen.py --check` (QA.md moved aside first): CHECK OK. `tools/tpt-validate.py`: OK.
- All 20 pages viewed at 70 dpi. Pages 6, 7, 11, 19 were also viewed at 130-250 dpi. Cover and preview-1/2/3 viewed at full size. The preview PDF has 4 pages.

## Previous rejections: fixed
- Station 5 card 7 is now an open question ("Which part did you like best? Say why..."). Its sheet row is a write line and the key says "Answers vary".
- Station 6 cards 1-2 (p11), sheet 6 rows 1-2 (p17) and the key (p18) now agree. The card offers circled F D E / D E C. The sheet shows the same circled letters in the same order, labelled "circle the note name". The key says F and C.
- I solved both myself. Card 1 is a notehead on the top line of the treble staff, which is F5. Card 2 is a notehead on a ledger line below the staff, which is middle C. Both answers appear among the options, each exactly once. A 2nd-5th grader can follow it, and the reference page explains the ledger-line C.

## Full pass, 48 cards (solved from the drawn content, then compared with the key)
- Station 1: Ta Ta Ta-a; Ti-ti Ta Ti-ti Ta; Ta-a Ta rest; Ta Ti-ti rest Ta; then 5=A (4 vs 3 beats), 6=B (5 vs 4), 7=A (4 vs 5), 8=B (3 vs 4). All match the key, and the sheet rows match the card mechanisms (write lines for 1-4, A/B bubbles for 5-8).
- Station 2: G, D, A, E; C E A; D G F; FACE; BEAD. Staff positions were measured. All match. Sheet 2 has the right number of boxes per row.
- Station 3: loud, soft, gradually louder, repeat (play it again), fermata (hold it longer), staccato (short and detached), Allegro (fast), ritardando (gradually slower). All match, and the A/B/C bubbles match.
- Station 4: the 8 open rules each have a sheet line or staff with the right bars. Each key model satisfies its rule: beats add up, and the notes are as the rule says (E/F/G only, stepwise up, C A B then rest, 4 quarters + whole).
- Station 5: card 1-5 options match the sheet bubbles. The key says quiet, loud, gets faster, again and again, true. Cards 6-8 are open ("Answers vary"). The facts are true: Grieg, Peer Gynt Suite No. 1 (1875), pp start, ff end, accelerando, repeated theme, growing orchestration; he died in 1907, so it is public domain.
- Station 6: 1=F, 2=C, 3=B (3 vs 4 beats), 4=A (4 vs 5), 5=B medium loud (mf), 6=C gradually softer (decrescendo wedge), 7=Ta-a Ti-ti rest, 8=Ti-ti Ta Ti-ti Ti-ti. All match. Each closed card has exactly one defensible answer.
- I found no notation defects (stems, beams, bar sums) and no clipping or overlap.

## Claims
- The counts agree everywhere: 20 pages, 6 stations, 48 cards, 6 recording sheets, grades 2-5. This holds in UPLOAD.md, tpt.json (pages 20, four grades, tags and subjects valid), the cover, previews 1-3 and the page 20 contents list.
- The teacher notes say "PREP IS NEEDED", and there is no "no prep" claim. The product has no audio, and station 5 says so.
- Page references agree: sheets on pp 12-17, keys on pp 18-19.
- The rotation chart is a Latin square. The timing totals (47, 35, 32 min) are correct.

## Notes (not blocking)
- Sign 6 says "write the answers on your sheet", but rows 1-6 are circles. Cards 7-8 are written, so it is not wrong.
- The lower part of the cover is mostly white. Preview-2 crops pages on purpose.

**Verdict: APPROVED**

Required fixes: none.
