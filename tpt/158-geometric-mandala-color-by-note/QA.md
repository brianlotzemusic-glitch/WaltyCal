# QA: 158 Geometric Mandala Color by Note

Independent review (did not build), 20 Dec 2026, against TPT-FACTORY.md "QA checklist".

## Findings

- `python3 gen.py --check`: CHECK OK (18 worksheets + 18 keys, 792 regions, 638 symbols + 154 letters/names, PDF 40 pages, preview 4 pages, images 2000x2000, fonts embedded).
- Rendered and looked at: all 40 pages (contact sheets), plus full-size looks at Level B p17 and Level C p29 (zoomed into the notation). Cover, preview-1..3 and the 4 preview-PDF pages also viewed. Front matter (cover, teacher notes, reference, terms) is clean: nothing clipped or overlapping, page references (4-9/10-15, 16-21/22-27, 28-33/34-39) are right.
- Answer keys recomputed by my own script, not gen.py's: all 18 sheets, every region. The printed symbol or letter maps through the key to the region's fill with 0 mismatches. Every sheet uses exactly 5 colours, and the key is one-to-one with the legend swatches. My own polygon-overlap test found 0 same-coloured touching spaces on all 18 sheets. Region counts are 56/42/40/42/43/41 for the six mandalas (40-56, matching the listing). Full manual recompute was done on Rings, Diamonds and Eight-Point Star at every level; the other mandalas were sampled at each level.
- Notation is correct. Treble range C4-A5 and bass range E2-C4. Stems are up below the middle line and down on or above it. Ledger lines appear only on C4, A5, E2 and C4 (bass), and the check enforces this. Clef helper lines ("E G B D F / F A C E"; "G B D F A / A C E G") are correct. Level A symbols (whole, half, quarter, eighth, quarter rest) match their names in the keys and the reference page.
- Cover notation, checked at full size: stems are attached and the clef is not overlapped. The cover and previews read at thumbnail size. The preview PDF is watermarked.
- Letter/name spaces: 154 of 792 (19%). By level that is A 30/264 (11%), B and C 62/264 each (23%). No Level A space uses an initial or a shrunk glyph; they show whole words. The smallest letter is 7.5 pt. The sheet instructions say "Small spaces show the letter: just color them", and UPLOAD.md says "most spaces show the note on a small staff... the few smallest spaces show the letter". This is disclosed and acceptable. "Few" understates it a little (up to 16 of 56 spaces on Rings), but nothing is hidden and "most" is accurate. Staves are small (about 30 pt wide, 2.7 pt staff space) but legible and well-formed at print size.
- Listing: title is 77 characters. The description matches the product: 40 pages, 6 mandalas, 18+18, five colours, B&W-printable, no AI disclosure line. Price is $4.50. `tpt.json` is valid: files exist, grades 3rd/5th/6th/7th (4 allowed), subjects Music and Coloring Pages are in SUBJECT-OPTIONS.json, tags are in TAG-OPTIONS.json. Pictures are geometry only, with no brands, songs or characters.
- Grade boxes: acceptable. 4th grade is not ticked even though it is core for levels A and B (3-4, 4-6). 7th is ticked because of the older-student pitch.
- No `release` or `uploaded` file exists yet.

## Non-blocking suggestions

- Consider ticking 4th-grade instead of 7th-grade. This is the builder's choice and does not break any rule.
- Optionally change "the few smallest spaces" to "some of the smallest spaces" in UPLOAD.md.
- The worksheet "how to play" line in Level A says "(or its first letter)", but no first letters are ever used. This is harmless.

**Verdict: APPROVED**

Required fixes: none.
