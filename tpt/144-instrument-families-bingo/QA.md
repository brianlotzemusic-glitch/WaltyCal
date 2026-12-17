# QA: 144 Instrument Families Bingo

## Findings
1. `python3 gen.py --check` passes (no failures at all).
2. Classifications (48), checked independently: strings 12 (violin, viola, cello, double bass, harp, guitar, ukulele, banjo, mandolin, bass guitar, sitar, lute); woodwinds 12 (flute, piccolo, clarinet, oboe, bassoon, saxophone, recorder, pan flute, bass clarinet, English horn, contrabassoon, ocarina); brass 12 (trumpet, trombone, French horn, tuba, euphonium, cornet, bugle, sousaphone, flugelhorn, bass trombone, piccolo trumpet, alphorn); percussion 12 (snare, bass drum, timpani, xylophone, glockenspiel, triangle, tambourine, cymbals, maracas, marimba, claves, woodblock). All standard. Keyboards excluded and the convention is explained on p.4.
3. Clues: all 48 read, facts correct. A regex scan found no clue that names another instrument or itself. Generic words only ("drum", "horn", "bass line"); the English Horn clue says "neither English nor a horn" (a joke, not another instrument in the game). Clues for the near pairs (violin/viola, tuba/euphonium, trumpet/flugelhorn) refer to "the smallest/lowest one" without naming it. Fine.
4. Boards (recomputed from `BOARDS`): 30 boards, 24 instruments each plus centre FREE; exactly 6 per family on every board; 30 distinct item sets and layouts; no two boards share a winning line (0 duplicates over 12 lines each); no line has 4 of one family. Level 1 boards use only Level 1 items; each Level 1 item appears on exactly 10 boards; each Level 2 item appears on 7 or 8. Matches the description.
5. Pages: all 45 pages viewed (contact sheets) and cover, preview-1..3 and the 4-page watermarked PREVIEW PDF viewed. Nothing clipped, overlapping or blank; labels on Level 1 squares, none on Level 2; footers and page numbers present; the page map in Teacher notes matches the real pages (cards 8-13, boards 14-43, blank 44, terms 45). Fonts embedded. Cover reads at thumbnail size. Cover art is a music stand, not an instrument drawing. No notation in this product.
6. Listing: title 76 chars (limit 80); description matches contents (45 pages, 48 cards, 30 boards, levels); no AI mention anywhere in UPLOAD.md or tpt.json; no "handmade/classroom-tested"; price $5.00; tpt.json valid, files exist, grades 1st-4th (accepted TpT limit), subject and tag names exist in the option files.
7. No tunes, brands or characters. Brand art credit and footer are as required.

**Verdict: APPROVED**

Required fixes: none.

## Re-check 2026-12-17 (cover hero replaced)
Change: the cover hero art was replaced (old art/hero image removed; cover.png, product and PREVIEW PDFs, gen.py and build files regenerated). New hero: a drawn Level 1 bingo board with one covered row, replacing the old instrument-drawing hero.
Checks run: `git diff --stat -- UPLOAD.md tpt.json` is empty, so listing text is unchanged. Product PDF compared with HEAD page by page (rendered): only page 1 (the cover) differs; every worksheet, key and teacher page is pixel-identical, same page count. PREVIEW PDF text is identical. The earlier content findings therefore still hold.

**Verdict: APPROVED**
