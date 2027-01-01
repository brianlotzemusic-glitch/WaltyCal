# QA: 190 Music Theory Quizzes and Unit Assessments

## Findings
- `python3 gen.py --check`: CHECK OK (12 quizzes x 2 versions, 31 pages, 270 questions recomputed from geometry; PDFs Letter, fonts embedded, preview 4 pages watermarked, no key in preview, images 2000x2000).
- Pages: rendered all 31 product pages and the 4 preview pages, and looked at cover.png and preview-1..3 at full size. Nothing clipped, overlapping, blank or too small. Stems, heads, beams, rests and barlines are correct. Every measure shown adds up (or is meant not to).
- Answer keys recomputed by me from the drawn staves and the questions:
  - Quizzes 1-2 (all 40 notes checked on sampled pages, rest via check).
  - Quiz 3 and Quiz 4: accidentals, bass and treble step questions (for example 4B Q13 E to F, half step). Correct.
  - Quiz 5-8: every beat total, measure check and count string. Correct.
  - Quiz 9 and the scale parts of 12: all 20 scale-degree questions and all missing-note staves (9A and 9B Q6-10, 12A and 12B Q14-15). Correct.
  - Quiz 10: all 20 key signatures (counts and clef positions). Correct.
  - Quiz 11 and Quiz 12 (keys, notes in a key, key facts): all correct.
  - I found no wrong answer.
- Cover and previews: cover notation is right (E, G, B-flat with correct stems; 3/4 half + quarter). Counts match the product (12 quizzes, 24 quiz pages, 3 unit tests, 31 pages, grades 5-8). Preview-1 is a watermarked real page, so it is fine.
- `UPLOAD.md`: title is under 80 characters. Description matches the product (31 pages, page breakdown 1+1+8+8+8+4+1, 10 and 15 question counts, no AI line). Price $5.50.
- `tpt.json`: valid. Files exist, grades 5th to 8th match the sibling products, subject Music and all four tags are in the options lists, 31 pages.
- Tunes, brands and characters: none used. Grade fit and instructions are fine for a substitute.

## Notes (not blocking)
- The cover shows no music-notation issue; the Unit 3 panel is a key signature with no note, which is fine.

**Verdict: APPROVED**

Required fixes: none.
