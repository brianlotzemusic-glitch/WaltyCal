# QA: 156 Sports Color by Note

**Checks run**
- `gen.py --check`: CHECK OK. 27 worksheets, 27 keys, 813 regions, 58 Letter pages, preview 4 pages, fonts embedded, images 2000x2000, UPLOAD.md ok.
- Rendered all 58 pages at 40 dpi and looked at all of them as contact sheets: cover, teacher notes, reference page, terms, and all 9 pictures at all 3 levels, worksheets and keys. Opened some pages at 90-130 dpi: A soccer (ws and key), B trophy, C soccer. Cover and all 3 preview images at full size. Preview PDF has 4 pages and its picks match UPLOAD.md.
- Answer keys recomputed with my own script, not `verify_data`. For every region of all 27 sheets, I took the printed symbol, letter or name, looked up its colour in that sheet's key, and compared it with the colour in the picture's JSON. There were 0 mismatches, 0 empty regions and 0 regions with mixed symbols. That covers every level and every picture, so the 3-picture full recompute is included.
- Colour list against regions used: each key lists exactly the colours present in the JSON. Four pictures use 5 colours (soccer, baseball, tennis, golf) and five use 4 (basketball, football, trophy, medal, volleyball). This matches "four of nine use all five, the other five use four" in UPLOAD.md and the teacher notes. I also sampled pixels in all 27 rendered key pages. The fill colours present equal the key colours, and the swatch names match the fills (orange #F28C28, yellow, red, green, blue).
- Notation: B treble range C4–A5 and C bass range E2–C4 match the descriptions and the reference page. The staves I opened had stems on the right side going up and on the left going down, correct clefs, and ledger-line notes where expected. The A key and worksheet symbols match (whole, half, quarter, eighth, quarter rest). Page numbers and answer-key references in the teacher notes, level guide and footers match the real layout (A 4–21, B 22–39, C 40–57, terms 58).
- UPLOAD.md and tpt.json: title is 66 characters. There is no AI line. Page count 58, price 4.50, grades and tags are valid and in the options files, and the files exist. The description matches the product.
- Cover: trophy is not the main picture on any other product's cover (USAGE.md lists it only for 156).

**Notes (do not block)**
- Levels B and C show a real staff in only 161 of 813 spaces. The other 652 (mostly tiny net, grid and band cells) show just the letter or name. The listing discloses this. The staves are also small, about 0.4 in wide.
- Cover banners "3 LEVELS" and "ANSWER KEYS" run to the right edge. This looks like the series layout.
- The cover's mini worksheet carries the PREVIEW watermark.
- Some tiny-space labels are very small, such as the 'eighth' text in the soccer net.

**Verdict: APPROVED**

Required fixes: none.
