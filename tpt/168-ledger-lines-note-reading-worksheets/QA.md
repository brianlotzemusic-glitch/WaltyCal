# QA: 168 Ledger Lines Note Reading Worksheets

## Findings
- `python3 gen.py --check` passes (rc 0): 12 worksheets, 20-page PDF, 4-page watermarked preview, images 2000x2000, UPLOAD.md and tpt.json ok.
- Ledger-line model recomputed by hand. Treble bottom line E4: below 1/2/3 = C4/A3/F3, above 1/2/3 = A5/C6/E6. Bass bottom line G2: below = E2/C2/A1, above = C4/E4/G4. The code, the reference page tables and the student guide landmarks all agree.
- Worked examples are right: treble 2nd ledger above is C, bass 2nd ledger below is C. The cover notes (treble G-A-B-C-D-E above, bass F-E-D-C-B-A below) are correct, with stems on the right sides and in the right directions.
- Answer keys: spot-checked the page 17-19 keys against the drawn notes in both clefs, parts A and B and the draw-the-note keys. The `--check` run also recomputed all 348 entries from the drawn geometry. Secret words (BADGE, FACADE, DECAF, BEGGED, BAGGED, CAFE; DEFACE, FADED, CAGED, BEEF, DEAF, GAGGED) use only A-G and match their notes. Spot the mistake has a mix of OK and wrong, and the pair-height answers are 1 or 2.
- I looked at all 20 PDF pages, the 4 preview pages and the 4 images. I saw no clipping, overlaps, blank pages or unreadable text. Stems, ledger lines and clefs look correct. The preview carries one watermark per page and no key page.
- Listing: title is 77 characters. The description matches the product (20 pages, 12 worksheets, 3 key pages). There is no AI line. The price is $4.50. Subjects and tags are in the options files, grades 6-9 (the form allows 4, noted in UPLOAD.md), and the files exist.
- No tunes, lyrics or brands.
- Notes (non-blocking): worksheet pages are sparse at the bottom, and the cover says grades 5-9 while the grade tags are 6-9.

**Verdict: APPROVED**
