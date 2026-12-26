# QA: 175 Orchestra Emergency Sub Plans, Strings (re-review, 26 Dec 2026)

Independent re-review after the fix round. Previous QA (REJECTED for one UPLOAD.md bullet) kept its verified keys, facts and 041 comparison; I did not repeat the facts searches.

## Checks run
- `gen.py --check`: CHECK OK. `tools/tpt-validate.py`: OK (QA.md moved aside to run them, then restored).
- Looked at: cover (full size), preview-1/2/3 (full size), 12 pages at 70 dpi (2, 4, 5, 10, 11, 14, 15, 18, 19, 22, 26, 31), plus Worksheets 2A, 3A, 3B and answer keys 27, 28 at 110 dpi. No blocking visual defect. Cover notation fine, no instrument pictures, hero is its own tuning page (not a repeated picture).

## The fix
- UPLOAD.md now reads "Notation drawn in treble, alto and bass clef, and rhythm lines in 2/4, 3/4 and 4/4". Literally true: pp. 5, 12, 13 (and cover) have staves in treble/alto/bass clef with no meter; pp. 16-17 have rhythm lines in 2/4, 3/4, 4/4 with no clef (3A Part A has no meter, which the sentence does not contradict). It no longer implies clef notation in those meters.

## Other claims checked (all literally true)
- 33 pages, 5 days, 25 questions (5 x 5), 10 worksheets, 5 key pages (26-30), exit tickets p31, note-back p32, terms p33; page breakdown 1+1+1+1+1+20+5+1+1+1 = 33; contents page ranges match; cover/preview "33 pages", "5 days", "10 worksheets" match; tpt.json pages 33.
- Time boxes: Day 2 = 4+5+10+9+9+3 = 40 (+5 optional), Day 3 = 4+5+10+10+8+3 = 40 (+5); printed ranges contiguous; days 1, 4, 5 same pattern (checker).
- "No tech / no instruments / no devices / no recordings / nothing sung or played": scripts say so; the mime and clap steps use no instruments. Sub reads only printed letters and count words (already noted as fine). Previews say "nothing to plug in, play or sing", true.
- "No pictures of instruments", "prints in black and white" (yellow accent prints grey), "every question answerable from its reading" (e.g. Allegro, Reading 5), 4 watermarked preview pages, no key in the preview.
- Preview-2 "about ten minutes of set-up" matches Teacher Notes.

## Keys re-checked
- Day 2 Worksheet 2A all 48 notes from the drawn staves (sampled rows visually, rest via check): treble E A C G E B F F / D F B F G C E E; alto C G E B G F D A / F A D F G B E G; bass B E G G C A A D / F A A C E G G B. 2B places EFG, GAB, BCD, CDE, EFG, FGA; matches A, C, B, C. Reading 2 Q1-Q5 correct.
- Day 3 Worksheet 3A: values 2, 1, 4, 1, 3; counts 1 2 3 | 1 2 and 3 4; 1 3 4 | 1 and 2 and 3; 1 4 | 1; 1 2 3 | 1 3; 1 | 1 2 and 3; 1 2 | 1 | 1 and 2, all correct. 3B gaps B A B C A B (bar 6 is 4/4), bars YES NO YES NO YES NO, all correct. Reading 3 key correct.

## Notes only
- None blocking.

**Verdict: APPROVED**
