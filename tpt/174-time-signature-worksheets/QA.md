# QA: 174 Time Signature Worksheets (re-review after 3/4 vs 6/8 rescue)

## Checks run
- QA.md moved out; `python3 gen.py --check`: CHECK OK (10 worksheets, 88 exercises, 20 Letter pages, preview 4 pages, all keys recomputed from drawn glyphs). `python3 tools/tpt-validate.py tpt/174-time-signature-worksheets`: OK. QA.md restored (this file).
- Blind re-solve from the drawn notes (key not consulted until afterwards), listing every offered signature that could fit:
  - WS7 (options 2/4, 3/4, 4/4; no six-eighth bars): 1 2/4, 2 3/4, 3 2/4, 4 4/4, 5 3/4, 6 4/4, 7 2/4, 8 3/4. Exactly one fits each. Key p18 matches.
  - WS8 (all four): 1 2/4, 2 6/8 (beam of 3 + dotted quarter, dotted quarter + beam of 3), 3 3/4, 4 4/4, 5 6/8 (same), 6 2/4, 7 3/4, 8 4/4. Both 6/8 items contain a beam of three. The only six-eighth bars on WS7-9 are these dotted-quarter-plus-beam bars (plus WS9 Q3 and Q8), and none is a pair/quarter/pair or quarter/quarter/pair shape. A teacher would read all of them as 6/8, none as 3/4. Key matches.
  - WS9: Q1 pair-q-pair = 3 beats, B 3/4 (6/8 offered but grouping is 2+2+2, no beam of three). Q2 q-q-half, A 4/4. Q3 dotted quarter + beam of 3, B 6/8 (3 options, no 3/4). Q4 q-q = 2/4, B. Q5 q-q-pair, A 3/4 (6/8 offered, no beam of three). Q6 pair-q... two beats, B 2/4. Q7 pair-q-q-pair, D 4/4. Q8 beam of 3 + dotted quarter, C 6/8 (3 options). Exactly one fits each. Key B A B B A B D C is correct.
  - Cover: 3/4 count example (bars 1&2 3 | 1 3, three beats each) is correct. The choose example (dotted quarter + beamed three eighths = six eighths) fits only C 6/8 of 2/4, 4/4, 6/8. The highlight is C. Preview-3 items 7, 8, 9 and the preview PDF p1 (WS8 item 1 = 2/4) are unambiguous, and the highlights are right.
- WS10 recomputed by hand: 2/4 bar 2 too few; 4/4 bar 3 too many; 3/4 bar 3 too few; 6/8 bar 2 too many; 4/4 bar 2 too few; 6/8 bar 3 too many. Key matches. WS1-6 counts and bar-line keys are consistent with the glyph recompute in `--check`; the p16-17 key pages look right. Numerals and bar lines were not touched.
- Text verified against the drawn notes: p2 "3/4 or 6/8" rule and its "no eighth+quarter+dotted quarter / no two dotted quarters / WS9 leaves 3/4 out of its 6/8 questions" are literally true for WS7-9 and the cover. p3 table and "3/4 or 6/8?" box, p4 example 3, p5 quick reference, WS8 directions and WS9 directions all state the real rule. Counting and bar-line sheets are correctly described as also allowing quarter + eighth groups. "Choose from three or four" is true (WS9 Q3 and Q8 have 3). The counts 20 pages, 10 worksheets, 88 exercises, keys on pp16-19 are true.
- All 20 pages rendered at 75 dpi (pp12-15 at 110-130) and looked at. Cover and preview-1/2/3 read at full size. Nothing clipped, overlapping or blank. Notation is correct: stems, beams, dots, and every bar adds up.

## Findings
None blocking. Notes only: the WS8 directions line "6/8 and 3/4 both have six eighth notes" is loose (three quarter beats, not six eighth notes) but not misleading; the red bar-line key lines are thin.

**Verdict: APPROVED**

Required fixes:
none
