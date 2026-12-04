# QA: 084 September Music Sub Plans K-5 (label-box change, re-review 4 Dec 2026)

## Scope check
- `git diff --stat`: gen.py, SOURCES.md, UPLOAD.md, cover/preview PNGs, PDFs, build/ files only. tpt.json unchanged in content.
- New PDF is 48 pages. At 60 dpi, only pages 16, 17, 18, 20, 22, 24 and 42 differ from the old PDF; every other page is pixel-identical.
- pdftotext diff old vs new: only (a) Day 3 step 1 "pictures and labels", (b) K-2 match "picture or label", (c) the GUIRO/MARIMBA/CAJON label text, (d) the layout shift of the match column on p24 and the key on p42. Nothing else changed.

## Wording (UPLOAD.md, SOURCES.md, PDF)
- "Point to the pictures and labels on the sheet": true (guitar and maracas are pictures; the other three are labels).
- "match words to pictures or labels and trace": true.
- SOURCES.md items 10 and 11 and the intro line: true; they now say the three are name label boxes and the guitar, maracas, leaf, hammer and apple are code drawings. The cajon wording about the sound hole in the back is a fact about the instrument and is still correct.
- Non-blocking: UPLOAD.md line 37 still says "8 picture cards" and p22 is headed "Picture cards" although 3 of the 8 are label cards. Wording not wrong enough to mislead (the cards are still cards with a picture or label), but "8 cards" would be cleaner.

## Visual (pages 16, 17, 18, 20, 22, 24, 42 at 100-300 dpi; others at 60 dpi)
- The GÜIRO, MARIMBA and CAJÓN boxes are identical in style (same rounded rect, accent fill, same black outline as the other pictures), centred, not clipped. Ü and Ó render correctly. MARIMBA is set smaller and slightly condensed than the other two (textLength) but is legible, also at p18 table size.
- p24 match: GUITAR/MARACAS/LEAF pictures plus CAJÓN, GÜIRO, MARIMBA labels, six rows, order shuffled; p42 key lines go to the right targets (guitar to guitar picture, maracas to maracas, the others to their own label). Agrees.
- GUITAR drawing: body, round sound hole, bridge, neck with frets, headstock; reads as a guitar (a bit ukulele-like and small-bodied, no string lines drawn, but not wrong). MARACAS: two round heads with zig-zag, handles; read as maracas. Both acceptable at real page size.

## Checks
- `python3 gen.py --check`: fails only on "release exists" and "uploaded exists" (expected for a live product). Word search, crossword, keys agree.
- cover.png (2000 px), preview-1..3.png and the 4-page PREVIEW pdf: no drawings of the replaced instruments. The cover's guitar and maracas are unchanged; preview-3 shows the move cards with label boxes and the key with the labels.
- Listing: 48 pages, 16 student sheets, 4 watermarked preview pages all match; picture claims are true.

**Verdict: APPROVED**

Required fixes: none.
