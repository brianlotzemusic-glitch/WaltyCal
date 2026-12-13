# QA: 140 Valentine's Day Color by Note

Independent review. Nothing was fixed or rebuilt.

## Checks run
- `python3 gen.py --check`: OK (27 worksheets + 27 keys, 162 regions, 292 symbols, PDF 58 Letter pages, preview 4 pages, fonts embedded, images 2000x2000, UPLOAD.md ok).
- All 58 pages rendered and looked at (contact sheets of every page, then full-page and 300 dpi crops of sampled pages). Cover and the 3 preview images, and the 4 PREVIEW.pdf pages, also looked at. Preview PDF is watermarked.
- Page text scan: no AI mention, no handmade / hand-checked / classroom-tested wording in the PDF or UPLOAD.md.

## Independent decode (read from the picture, colour from the key, compared with the answer key page)
- Level A, 2. Envelope (p5 / key p14): heart = quarter rest = purple; top flap quarter notes = red; side triangles half notes = white; bottom triangle whole notes = yellow; outside eighth notes = pink. Key matches. Also 9. Gift Box (p12 / p21): all regions match (bow and ribbon half = yellow, band whole = purple, body rests = red, floor quarter notes = white, outside eighths = pink).
- Level B, 3. Candy Box (p24 / p33): ring notes A (ledger-free, space) = red, inner heart D below the staff = pink, circles B / E / E / B = brown / yellow / yellow / brown, outside G, G = white. Every head sits on the right line or space; stems up (right) below the middle line, down (left) on or above it; A5 ledger line present. Key matches.
- Level C, 7. Striped Heart (p46 / p55): E2 on its ledger line = red stripe, G2 and G3 = pink stripe, B2 and B3 = yellow stripe, D3 x3 = purple stripe, E3 x2 = red stripe, outside F2 / F2 / F3 = white. Bass clef correct, ledger line on E2, stems correct. Key matches (red, pink, yellow, purple, red).
- Boundaries: in every sampled sheet each staff block sits wholly inside one region, no note on a boundary line, each region has one answer. Each key colour maps to one symbol and no two symbols share a colour.
- Rhythm (Level A) is shown without a staff, so there are no bars to add up. Note and rest glyphs (whole, half, quarter, eighth with flag, quarter rest) are correct and match the key labels.

## Counts and listing
- 9 pictures, 3 levels, 27 worksheets, 27 keys, 58 pages agree across cover (27 worksheets / 27 keys), previews (27 + 27, 9 pictures, 58 pages, 54 pages), teacher page (page map 3 / 4-12 / 13-21 / 22-30 / 31-39 / 40-48 / 49-57 / 58), UPLOAD.md and tpt.json. UPLOAD bullets: 1+1+1+18+18+18+1 = 58.
- Title is 71 characters (limit 80).
- Tag "Valentine's Day", "Worksheets", "Activities", "Printables" are in TAG-OPTIONS.json; subject "Music" is in SUBJECT-OPTIONS.json. Grades 2nd-5th (four, as allowed; description says 2-6).
- Pictures are hearts, envelope, candy box, balloons, bunting, card, gift box: simple shapes only, no people, animals or instruments.
- "Growing Bundle" wording: points to the existing Color by Note Growing Bundle (093, live) and the UPLOAD checklist says not to promise a date. No false promise.
- Distinct from 035 (Hanukkah): different theme, pictures and colour set; same 58-page format as the series by design.

## Notes (not blocking)
- Treble and bass staves are small (about 0.5 in wide) on the worksheets; readable when printed, same as the rest of the series.

**Verdict: APPROVED**
