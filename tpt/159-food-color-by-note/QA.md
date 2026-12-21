# QA: 159 Food Color by Note

Independent review (reviewer did not build it).

## Checks
- `python3 gen.py --check`: CHECK OK (27 worksheets + 27 keys, 58 pages, preview 4 pages, fonts embedded, images 2000x2000, UPLOAD ok).
- Viewed: PDF pages 1-3, 4, 13, 40, 49, 58, and for ALL 9 pictures a worksheet at each of Levels A, B, C plus the key (montages at 100 dpi, including the Level C pages and terms page); the 4-page PREVIEW PDF; cover.png and preview-1..3 at full size.
- Answer keys: recomputed from the sheet data for every picture and level (symbol -> key colour -> rendered fill). Fully recomputed by eye against rendered fills for pizza (A, C), ice cream (A, B, C), apple (A, B), cupcake (A, B, C), hamburger (A, B), watermelon (A), strawberry (A), banana (A), cookie (A). No mismatch. Every key name (orange/yellow/red/green/blue) matches the rendered fill.
- Notation: staff mapping in notation.py correct (treble bottom line E4, bass bottom line G2). Zoomed at 400 dpi: B4 (middle line, stem down on left), A4 (space, stem up right), G2 (bass bottom line), D3 (bass middle line, stem down): all correct. Rhythm glyphs (whole, half, quarter, eighth, quarter rest) match the key names on every Level A page. Reference page is right (treble C4-A5, bass E2-C4).
- "Up to five colors": five pictures use five (ice cream, apple, cupcake, hamburger, cookie), four use four (pizza, watermelon, strawberry, banana). Teacher notes and UPLOAD.md say exactly this. Correct.
- Merged small regions: pizza keeps 12 spaces (3 pepperoni, 3 cheese bubbles, crust, crust tip, cheese, background, 2 stars); the pictures all still look finished and complete in colour, and no listing claim gives a space count. Smallest label is 6 pt and still readable (R, W, Q, A on seeds and banana tips).
- Cover: mini worksheet sits clear of the hero frame (about 50 px gap). Ice cream hero is not used by another cover. Previews are watermarked; text is clear.
- Listing: title 65 chars; page counts, level page ranges (4-12/13-21, 22-30/31-39, 40-48/49-57) and answer-key pointers all agree; no AI line; price 4.50; tpt.json has the same fields as 156, 4 grades, subjects/tags are in the options files, files exist. Terms page and footers present.

## Notes (do not block)
- Strawberry: the leaf is the same colour as the background (merged into it), so it shows as a blue outline on blue in the key.
- Cookie chips are red, so the cookie looks a little like a pepperoni; still reads as a cookie beside the milk glass.
- Level A tiny spaces show "R/W/Q" initials (explained in the how-to line).

**Verdict: APPROVED**
