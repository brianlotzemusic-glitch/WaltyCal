# QA (re-review 3): 172 Beginning Band Daily Bell-Ringers, Set 2

## Findings

**Automated checks**
- `python3 gen.py --check`: CHECK OK. `python3 tools/tpt-validate.py tpt/172-...`: OK.

**Changes since the last QA**
- Rhythm bullet in UPLOAD.md and gen.py (line 1775) now reads "quarter, half and eighth notes, quarter, eighth and half rests, the dotted half note and the dotted quarter with an eighth, in 4/4, 3/4 and 2/4". Checked against all 30 pages: quarter, eighth and half rests appear (half rests on Days 1, 18 and others); no whole rest and no whole note anywhere. The claim is true.
- The p.1 "B-flat" bullet now wraps after "F," and no longer splits.
- Distractor pools: "accent" is no longer an option for marcato. Subito and Molto no longer appear as options on dynamics questions.

**Pages and images**
- Rendered all 40 pages at 75 dpi and looked at every one. Looked at `cover.png` and `preview-1..3.png` at full size. The preview PDF has 4 pages. Nothing is clipped, overlapping, blank or unreadable. The previews are watermarked and show no key page. The cover Ab scale has 4 flats, its labels are right, and its six interval answers match the notes.

**Multiple-choice and term questions (re-answered by me)**
- I answered every 3a, 3b, 4 and exit question on Days 1 to 30 (about 120). I read the symbol images for the tenuto, marcato, D.S., coda, cut time, common time, double barline, sharp, flat and natural questions. Exactly one option is defensibly correct in each, and all match the key.
- No synonym clashes among options. Marcato now has only one "strong, sharp accent" option. Rallentando and Allargando each have one slowing option. "Subito" and "Molto" are not options for dynamics terms.
- Minor (not blocking): the "which notes are flat in Bb / Eb / Ab major?" questions (Days 17, 18, 19, 28) offer partial lists such as "Bb" or "Bb and Eb" beside the full list. These are true but incomplete, and the page says "circle the best answer".

**Keys and facts re-verified**
- Intervals and letter-name intervals (Days 6 to 10: G D C E A F; G D D D F C; B D G A C G; F A G C F A; octave 4th 6th 7th 4th 6th).
- The six major scales (F, Bb, Eb, Ab, G, C) and their step patterns.
- Key signatures: C none, G 1 sharp, F 1 flat, Bb 2, Eb 3, Ab 4. Day 20 answers F, Bb, Eb, Ab. Day 30 answers G, C, Eb, F. The flat order is correct.
- Enharmonics: F#/Gb, C#/Db, A#/Bb, G#/Ab.
- Scale degrees on Day 26: Bb D Eb Db B Ab.
- Bar sums are right on the check-the-measures pages and the one wrong measure is the keyed one.
- Teacher notes and listing claims all true: 40 pages; 30 days; 6 weeks (5 days a week); keys on pages 36 to 39, eight days a page; score-log maxima; clef pattern (odd treble, even bass, with the Day 27 and 28 swap stated); Task 1 day table; "four keys" on Day 26.
- Listing: title is 77 characters; page list totals 40; tpt.json grades, subjects and tags are valid; no AI line.

**Verdict: APPROVED**

Required fixes: none.
