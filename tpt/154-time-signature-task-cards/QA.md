# QA 154 Time Signature Task Cards

- `python3 gen.py --check`: CHECK OK (40 unique cards, bars add up, key/record sheets/PDF text agree, boxes end above footer, 14 pages, preview 4 pages watermarked).
- Rendered all 14 product pages and looked at them; looked at the preview pages (watermark present, nothing clipped). No box touches a footer; no card is clipped by a cut line.
- Read all 40 cards from the rendered images (card pages zoomed at 220 dpi where dense) and recomputed every bar:
  - Cards 1-10: 2,3,4,4,3 beats; marked note on beat 2,2,4,4,3. All match the key.
  - Cards 11-20 (one bar line): after 1,2,2,3,2,3,3,4,4,2. A beamed pair counts as one numbered group; each bar line has exactly one place where the beats reach the top number and no note is split. All match the key.
  - Cards 21-30 (two bar lines): 2&4, 2&4, 2&4, 2&4, 2&4, 2&3, 3&6, 2&3, 3&4, 3&6. All match; each answer is unambiguous.
  - Cards 31-40: C(2/4), B(2/4), A(2/4), C(3/4), B(3/4), A(3/4), A(4/4), C(4/4), B(4/4), B(4/4). Both bars agree in every card and exactly one of the three choices fits.
  - Notation: stems, beams, dotted halves, whole notes and quarter rests are right. Record sheets 10-12 (box counts 1/2/1 and score lines /10, /20, /10) match the cards and key.
- Cards 27-30 (dense 3-bar, 3/4) are legible at print size: note numbers are clear and notes do not collide. Cards 27 and 30 are the tightest, but a student can still count them. Note only.
- Teacher notes, scoot directions (timing, class-size tips) and reference pages 4-5 are accurate: top number = beats per bar, bottom number 4 = quarter note gets the beat, counting syllables (ta, ti-ti, 1 &), a dot adds half. The scoot is workable, and page references (3, 4-5, 6-9, 10-12, 13, 14) are right.
- `UPLOAD.md` and `tpt.json`: title is 79 characters; price 4.50; grades 4th-7th (four boxes; grade 8 appears in the title and text only); subject Music; all six tags are in TAG-OPTIONS.json; 14 pages everywhere. There is no mention of AI, handmade or classroom-tested, and no holiday word.
- Distinct from 149 (pitch on the treble staff) and 152 (rhythm syllables, grades K-3): the difference is explained in UPLOAD.md.
- Notes (not blocking): the cover's mock card 3 is drawn small; "Gr 4-8" in the title while the grade boxes stop at 7th (unavoidable).

**Verdict: APPROVED**
