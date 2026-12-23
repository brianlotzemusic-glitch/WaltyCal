# QA: 165 Beginning Band Daily Bell-Ringers (independent review, 23 Dec 2026)

## Checks run
- `python3 gen.py --check`: CHECK OK (30 day pages, 180 notes, 120 questions, 40-page PDF, 4-page preview, images 2000x2000). `tools/tpt-validate.py`: OK.
- Looked at all 40 pages at low resolution, and the notation part of all 30 day pages at 110 dpi. Also looked at cover.png, preview-1..3.png, the 4 preview-PDF pages and the four answer-key pages at 110 dpi. Zoomed in on the Eb key signatures.

## Answer key, recomputed for all 30 days
- **Note names:** all 180 match clef and staff position, including ledger-line notes (C4 and E2 in bass, C4, D4 and A5 in treble). Stems point the correct way. Key-signature days (18, 20-30) show the flat in the key, e.g. B♭, E♭, A♭.
- **Counts and bar sums:** every bar adds up to its meter. Counts match what is drawn, including eighth-note "&", rests, and half or dotted-half notes counted only at their start. Clap-and-write totals (days 3, 8, 13, 18, 19, 23, 27, 30) are right. Missing-beats answers are right.
- **Key signatures:**
  - Concert F: 1 flat (B♭). Concert B♭: 2 flats (B♭, E♭). Concert E♭: 3 flats (B♭, E♭, A♭).
  - Flats sit on the correct lines and spaces in treble and bass.
  - The ksig, "which notes are flat" and "how many flats" questions all match.
- **Symbols, terms and vocabulary:** every meaning is standard and correct. That covers dynamics, hairpins, repeat sign, fermata, breath mark, common time, accent, staccato, accidentals, Fine, D.C. al Fine, and all the tempo and style words. The key letters match the printed choices on every page (choices are shuffled, I matched each one).
- **Grammar:** no "1 beats" or "1 flats" errors. The key reads "1 beat" and "1 flat". "a/an" is correct.
- **Page references:** the weekly overview (day = page minus 5), key pages 36-39, the score-log page 5 and the footers are all correct. The teacher notes' odd-day treble and even-day bass rule is true. The day-18 key-signature start is true. The days listed per rhythm-task type are consistent.
- **Pacing:** 1+2+1+1 = 5 minutes, which matches the product. Days 18-30 (key signature and flats) are tight for 5 minutes, but this is a note only.

## Listing
- **Title:** 78 characters, under the 80 limit. It leads with "Beginning Band Bell Ringers", which is true. Description, 40-page list and tpt.json (price 5.00, grades 5-8, subjects) all agree with the product.
- **Tags:** "Handouts" is acceptable. The set is Bell Ringers, Worksheets, Printables, Handouts, Activities. Note: "Student Practice" appears in TAG-OPTIONS.json, so the validator rejection is odd, but this is not a blocker.
- **Overlap:** 037 (rhythm counting), 043 (note drills) and 163/164 (level 2) are single-skill drill books. This is a mixed daily 5-minute warm-up with symbols, terms, vocabulary and key signatures, so it is not a repeat. The description cross-links to them.
- **Cover:** reads at thumbnail size. It shows type (BELL RINGERS), "GRADES 5–8", the benefit "NO PREP" and a real page snippet. The cover notation is correct (matches day 11).
- **Previews:** show real student pages (days 1, 13, 24) plus the reference and overview pages, with a watermark. No key page appears anywhere. The preview PDF has 4 pages and no key. Nothing is clipped or overlapping.

## Notes (not blockers)
- The page says "Students should already know that the staff has five lines", yet day 30 asks "How many lines does a staff have?". It is harmless.
- The rhythm staff is a single line. This is standard.

**Verdict: APPROVED**

Required fixes: none.
