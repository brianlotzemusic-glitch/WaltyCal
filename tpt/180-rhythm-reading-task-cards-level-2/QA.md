# QA: 180 Rhythm Reading Task Cards, Level 2 (re-check after wording fix)

## Findings
- QA.md moved aside, `python3 gen.py --check` run (no rebuild), QA.md restored. Result: CHECK OK (21 pages, 40 cards 16/16/8, 40 key entries, counts/claps/rests/syncopation/A-B-C recomputed from drawn notes, UPLOAD.md/tpt.json claims match).
- Read all 40 card instructions in the PDF text: wording matches the card type and bar count. Cards 33/36 "with a / between the bars" (key has /); card 34 "bar and count" (key "bar 1, e of 1"); card 35 "both bars" (3 rests); card 40 "in this bar" (one 4/4 bar, 3 rests); card 38 and the Level 2 Find cards ask for a single count (keys "e of 2", "& of 1", "e of 1"). Level 3 mix (two 2/4 bars vs one 4/4 bar) is stated truthfully in teacher notes and UPLOAD.md.
- Record sheet: rows 1-40 match card types and hints ("write a number / count line / A, B or C / rest name / count like & of 2"). Row 34 hint omits the bar (card asks for bar and count). Not blocking: the card itself says "bar and count" and the key shows it.
- Card 34 example "bar 2, & of 3" is a format example on a 2/4 card with no beat 3. Not blocking: it is labelled "like", and a student answers from the drawn rhythm.
- Key pages: 17 = cards 1-10, 18 = 11-20, 19 = 21-30, 20 = 31-40. Headers "answer key on page N" are true for card pages 5, 6, 8, 9, 10, 11, 13, 14 but FALSE for two pages (see fix 1).
- UPLOAD.md and tpt.json claims (21 pages, 40 cards, 16/16/8, kinds 11/8/6/7/6/2, sixteenths 39, syncopation 15, rests 35, preview 4 pages) remain true.

## Required fixes
1. Card page 7 (cards 9-12) says "answer key on page 17", but cards 11 and 12 are on key page 18. Card page 12 (cards 29-32) says "page 19", but cards 31 and 32 are on key page 20. Make the header a range ("pages 17-18" / "pages 19-20"), or per-card page numbers, or re-split the key so each card page's four cards share one key page.

**Verdict: REJECTED**
