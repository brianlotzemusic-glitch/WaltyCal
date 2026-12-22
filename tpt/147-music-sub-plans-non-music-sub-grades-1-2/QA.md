# QA: 147 Music Sub Plans for the Non-Music Sub, Grades 1-2 (independent review)

## Checks run
- `python3 gen.py --check`: CHECK OK (questions tied to evidence phrases, 16 stick rows add up, keys read back from the PDF, timings, 32 Letter pages, footers, fonts embedded, boxes end above the footer, preview watermarked, images 2000x2000). `tools/tpt-validate.py`: OK.
- All 32 PDF pages rendered (70 dpi) and viewed, plus cover, preview-1..3 and the 4-page PREVIEW.pdf. No box or table runs into the footer or off the page. Tightest are p.7 Part C and p.20 Part C (about 0.1 in above the footer rule), still clear. Pages 25-29 have a blank middle band; a note, not a defect.
- Answer keys recomputed by hand from the drawn pages: all match.
  - Day 1: dots 4/7/5/8; steady rows B/A/B; X on 4,8,12 and 2,4,6,8; sums 4,4,7,8,8.
  - Day 2: 2A rows C/B/A/A; sounds 5/7/8; 2B beats 2/3/4/3; fill-ins ta, ti-ti, ti-ti, ta each make 4 beats. Stick notation is correct: stems, beam for ti-ti, open head with stem for ta-a.
  - Day 3: high/low words; ladder pairs A/B/B/A; contours up/down/same/up/down/same.
  - Day 4: PPCC/PCPC/TTCP/CTPT; next shapes star/circle/triangle/star; words-to-shapes B/D/A/C; repeating row C; read-aloud drawing = star.
  - Day 5: all loud/soft, fast/slow and big/small answers are right; read-aloud answers are in the text.
  - Exit tickets 4, 2, squeak, clap, whisper: correct.
- Timings: each day 3+6+6+8+7 = 30 min, plus the 5-min optional step = 35. This matches "30-35 min" everywhere.
- Hard rules: no technology, no music skills (the sub only reads, times and pats or taps; the high-voice reading on Day 3 is optional and has a no-voices alternative). No singing, no lyrics, no songs, no copyrighted material. No mention of AI anywhere. The PDF text never refers to SOURCES.md (only the internal UPLOAD.md checklist does). No "hand-checked" or "classroom-tested" claims.
- Consistency: 32 pages in the PDF, UPLOAD.md, tpt.json, cover and previews. The description's page tally (1+1+1+1+20+5+1+1+1) = 32. The contents page ranges match the PDF. Title is 75 characters (limit 80). Subject Music, grades 1st and 2nd, and all 6 tags are in the option lists, spelled exactly. Price $6.50. Preview PDF has 4 watermarked pages as stated.
- Facts and sources (this is a concept product with no dates or people in the buyer text): Kodály (1882-1967) and Choksy, *The Kodály Method* (ta, ti-ti, ta-a), Orff/Keetman *Musik für Kinder* (Schott, 1950-54), Schafer *The Tuning of the World* (1977, not named in the product) are cited correctly in SOURCES.md. NCAS codes MU:Cr1.1, MU:Pr4.2 and MU:Re7.2 are real. Cover art is a library metronome, logged in `_art/USAGE.md`. No tune is used, so there is no public-domain tune issue.

## Findings (none blocking)
- Worksheet 1B Part B, p.8: "3 beats + 1 beats" is a small grammar slip (the exit ticket correctly says "1 beat"). Cosmetic.
- Day 4 read-aloud Q1 ("which body sound uses two hands together?") is answerable as clap; pat also uses both hands, but the text and key are consistent. Fine for grades 1-2.
- This is a grades 1-2, 5-day product, not a monthly 8-day bundle, so the bundle-specific page and day counts do not apply. Its listing claims match the product.
- The visual inspector still needs to check the cover and previews at full size.

**Verdict: APPROVED**

## Fix, 21 Dec 2026 (owner request)
worksheet 1B said "1 beats"; now "1 beat". Rebuilt from gen.py; changed pages and images checked by the fixing session (no separate inspector agent).
