# QA: 174 Time Signature Worksheets (re-review after fix)

## Checks run
- `python3 gen.py --check`: CHECK OK. `python3 tools/tpt-validate.py tpt/174-time-signature-worksheets`: OK.
- Independent clause test of the note-values claim. I parsed all 125 SVGs in `build/resource.html` (worksheets, keys, demos) and counted the drawn Bravura glyphs per time signature. Then I checked the item data from `gen.make_all()`.
  - Quarter and eighth notes: drawn in 2/4, 3/4 and 4/4. In 6/8 they appear as quarter+eighth, eighth+quarter and eighth groups on WS3, 6, 8, 9 and 10. TRUE.
  - Half note (E1D4): appears on WS1, 2, 4, 5, 7, 8 and 10 in 2/4, 3/4 and 4/4 only. It appears in no 6/8 item (WS3, WS6 6/8 lines, WS10 6/8 lines, the 6/8 demos). TRUE.
  - Dotted half: only WS1 item 7 (3/4, six eighths). In the item data it is only in 3/4. TRUE.
  - Whole note (E0A2): only WS2 item 8 and WS5 items 1 and 2, all 4/4. TRUE.
  - Dotted quarter: only in 6/8 items (WS3, WS6, WS8, WS9 and WS10 6/8 lines, the 6/8 demos, key X3). The data lists QD only under 6/8. TRUE.
  - No rests, ties or sixteenths are drawn.
- The claim wording is identical in the teacher notes (p2, "Good to know"), `UPLOAD.md` line 48 and `gen.py` `VALUES_TXT`. `--check` derives the sentence from the drawn notes and compares it with all three. `tpt.json` has no description text. The student guide table (p3) and quick reference (p5) agree: half "not used here" in 6/8, dotted half "3/4 only", whole "4/4 only", dotted quarter "6/8 only". The preview PDF and preview images contain no conflicting claim.
- Rendered all 20 pages at 70 dpi and looked at them. I read the cover and preview-1 at full size. Cover notation is correct: the 3/4 bars are 1+1+1 and 2+1, the 6/8 bar is three eighths plus a dotted quarter, and stems are down on the middle line. The previews were not changed. Counts match: 10 worksheets, 88 exercises, 20 pages, keys on pages 16-19.
- Nothing else changed: `git status` shows only the untracked product folder and the `tpt/_art/USAGE.md` entry (expected).

## Findings
None blocking. The previous finding 1 is fixed. Every clause of the new sentence is literally true of the drawn notes.
Note only (carried over): the red bar-line key lines are thin.

**Verdict: APPROVED**

Required fixes:
none
