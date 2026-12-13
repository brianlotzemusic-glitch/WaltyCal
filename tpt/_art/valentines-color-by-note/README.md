# Valentine's Color by Note art (for 140)

Made 13 Dec 2026 in the planning session at the owner's request ("see if using Higgsfield to create
the color-by- worksheets would look better"; after mock-ups: "Yes, use it"). Higgsfield, GPT Image 2.6,
medium quality, 2k, 4:3. About 37 credits for the whole set, including test drawings and rejects.

Per picture:
- `NN-name-lines.png`: black line art (1-bit). This is what the worksheet prints.
- `NN-name-coloured.png`: Higgsfield's colouring of that same drawing, snapped to the 5-colour palette.
  It is used only to read each space's colour; it is never printed.
- `NN-name.json`: regions from `python3 tools/cbn_art.py NN-name-lines.png NN-name-coloured.png NN-name.json
  --palette red=#D6402F,pink=#F48FB1,purple=#9467C9,yellow=#FFD94A,blue=#74B9FF` (540 x 500 pt).
  Each region has its polygon (WKT), colour, and `staff_fits` (whether a staff box of 34 x 41 pt fits).

| # | picture | spaces | staff fits | letter |
|---|---|---|---|---|
| 01 | love letter | 22 | 17 | 5 |
| 02 | heart balloon | 18 | 13 | 5 |
| 03 | cupcake | 23 | 14 | 9 |
| 04 | stained-glass heart (treble clef) | 25 | 17 | 8 |
| 05 | tulips | 23 | 15 | 8 |
| 06 | gift box | 27 | 15 | 12 |
| 07 | teddy bear | 27 | 13 | 14 |
| 08 | hedgehogs | 27 | 13 | 14 |
| 09 | owls | 26 | 12 | 14 |

Known: in 05 and 09 a leaf has the same colour (light blue) as the band behind it; give the leaf another
palette colour in the JSON (`"color"`) if the answer key reads badly. The treble clef in 04 was drawn by
the model; it was checked close up (loop, crossing, curl round the G line, tail) and reads as a treble clef.
