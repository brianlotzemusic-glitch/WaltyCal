# QA: 157 Middle School Music Sub Plans, Rhythm and Notation (independent review)

Reviewer did not build this item. Scope: TPT-FACTORY "QA checklist", SUB-PLAN-BUNDLES hard rules (no technology, no music skills for the sub, original or public domain only), the one-line-staff and Fruit Stand choices, timings, references, distinctness from 143 and 155, UPLOAD.md and tpt.json.

## Automated check
`python3 gen.py --check` printed `CHECK OK` (150 drawn rhythm lines re-read from the SVG, 72 printed key answers read back from the PDF, 5 scripts with CORE/OPTIONAL tags, 30 Letter pages, fonts embedded, 4 watermarked preview pages, 2000x2000 images, tpt.json and UPLOAD.md). No release gate line appeared.

## Answer keys, recomputed by hand from the data tables in gen.py
All match the printed keys.
- Day 1: Part A words and counts; Part B sounds 4/3, 4/1, 5/2, 5/3; silent beats 2/2, 1/1, 1/2, 2/1; matching B E D A C.
- Day 2: gaps 2, 1, 1, 2, 1, 3 and every sample fill; bar lines for the 4/4, 3/4 and 2/4 lines; all six recipe bars sum to their time signature; meters 2/4, 3/4, 4/4, 3/4.
- Day 3: the four written chants; matching B C A; mistakes (word 2 shh, word 2 wa-ter-mel-on, word 1 shh shh); the three two-bar chants.
- Day 4: beats counted 4, 4, 1, 3, 4, 2 with verdicts too many/too few/adds up; meter picks 3/4, 6/8, 3/4, 6/8, 6/8, 3/4; the three 6/8 chants; recipes sum to 3 quarter-beats (6 eighths); Part C is 2 and 6.
- Day 5: the sample composition (4, 4, 4, 4) meets all three rules. The score parts all total 16 beats. Part 2 bar 1 has 8 sounds. The rest is Part 2, bar 4. All three parts start together on beats 1, 5, 7, 9, 11 and 13, which is 6 moments.
- Extras: bar detective is bar 3; silent count is 8; two-beat words are plum –, (shh) (shh), or-ange, ba-NA-na; exit tickets are pear ap-ple (shh) pear, 2, sample, 6/8, 2, True.

## Notation (looked at all 30 pages, the 4 preview-PDF pages, cover.png and preview-1..3; cropped sheet A, the cover hero and the early-finisher page at 150-160 dpi)
- Every bar sums to its time signature, including 6/8 (dotted quarter = 3 eighths; quarter + eighth = 3 eighths). The intentionally wrong bars are only on Day 4 Sheet A Part A, early finisher 1 and Day 3 spot-the-mistake.
- Note type matches the chant word everywhere: pear = quarter, ap-ple = beamed eighth pair, plum – = half, wa-ter-mel-on = four beamed sixteenths, ap-ri-cot and ber-ry-pie = correct double/single beams, or-ange = dotted quarter + eighth, ba-NA-na = eighth, quarter, eighth, (shh) = quarter rest, ap-(sh) and (sh)-ple = eighth note with eighth rest.
- Stems attach to the right edge of the heads, going up. Beams, flags, dots and rests (quarter, half, eighth) are drawn correctly. Half rests sit on the line and whole notes are open ovals. The two-sixteenth-plus-eighth and eighth-plus-two-sixteenths beams are right.
- Count labels (1 e & a, 1 la li) sit under the correct notes, and grey numbers mark held or silent beats.
- Builder choices, judged:
  - **Neutral clef with stems up on a single line.** Accepted. It is the standard percussion/rhythm-staff look, used consistently on every page, the cover and the previews. A teacher will not find it wrong.
  - **Fruit Stand words (pear, ap-ple, plum, wa-ter-mel-on).** Accepted. Syllable counts match the note groups, the chart defines all 17 words, and the words are original.

## Hard rules and checklist
- No technology: no device, recording, QR code, link or speaker anywhere (only a clock with a second hand). The sub never sings, plays, names a pitch or reads notation. Every script gives the words to say, and the notation pages have printed keys. Rule met.
- Original content only: no songs, lyrics, characters or brands. Bravura, Oswald and Source Sans 3 are credited under the OFL. No AI-disclosure line.
- Step timings add up. CORE/OPTIONAL totals are Day 1 27/44, Day 2 25/44, Day 3 26/44, Day 4 27/44, Day 5 36/44, and these match the script footers, the glance page, teacher notes and UPLOAD.md.
- Page references checked: scripts 6, 9, 12, 15, 18; sheets 7-8, 10-11, 13-14, 16-17, 19-20; early finishers 21; tickets 22; report 23; keys 24-29; terms 30. The 30-page count and the Letter size are correct.
- Distinct from 143 (themes: song form, film music, careers, world music, listening log) and 155 (K-5 emergency folder). 157 is only rhythm reading and writing in notation, grades 6-8. The series claim in UPLOAD.md is accurate.
- tpt.json is valid: files exist, grades 6th-8th (the "grades 1-4" wording in the checklist means the boxes TpT offers, and these are three of them), subject Music and all 6 tags are in the option lists, $7.00, 30 pages. The title is 75 characters. The description matches the product (page counts, 17 words, 6 keys, timings 25-36 / 44).
- Cover and previews: no clipping, collisions or thumbnail illegibility found. Cover hero is the product's own Day 1 Sheet A, and all four lines are correct notation. The preview is watermarked, and the preview pages match UPLOAD.md.

## Non-blocking notes (buyer-visible polish, not required)
1. Answer keys print "gap = 1 beats" (Day 2 key A2, A3, A5) and "1 beats counted" (Day 4 key A3). gen.py has a `beats_name()` helper that was not used there.
2. Day 4 Sheet B Part B recipes use nested brackets: "straw-ber-ry (three eighth notes (6/8))".
3. Day 4 Sheet A Part B item 2 is two dotted quarters, which is also legal in 3/4. The key's "dotted quarters show 6/8" rule of thumb is acceptable for this level.
4. The capital "NA" in ba-NA-na (stress) is never explained to the sub. Day 5 Sheet A Part D repeats the "What I would change" label twice.
5. Preview-1 footer says "DRAWN IN CODE", which is odd marketing wording for buyers.

**Verdict: APPROVED**

Required fixes: none.

## Fix, 21 Dec 2026 (owner request)
answer keys said "1 beats"; now "1 beat". Rebuilt from gen.py; changed pages and images checked by the fixing session (no separate inspector agent).
