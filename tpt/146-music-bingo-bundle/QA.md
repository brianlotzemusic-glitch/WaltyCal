# QA: 146 Music Bingo Bundle (independent review)

## Findings
- ZIP: 6 files only (guide PDF + 5 member PDFs in 5 numbered folders). No previews, QA, gen.py or build files. Guide PDF byte-identical to bundle-guide.pdf.
- Members match 103, 106, 107, 139, 144 tpt.json/UPLOAD.md: pages 44/45/42/51/45 (checked with pdfinfo inside the ZIP), grades 3-6 / 2-6 / K-3 / 2-5 / 1-5, prices 5.00/5.25/4.50/4.50/5.00.
- Sum $24.25; price $16.00 = $8.25 off = 34.0% (in the 30-35% band, ends .00). Boards 5 x 30 = 150. Game pages 227; with 4-page guide 231 = tpt.json "pages".
- Title (74 chars) has no holiday word, theme and "Bundle" first. Tags/subjects are valid per validator.
- Description: opens with the buyer's problem, numbered list with pages and grade, dollars saved, "each game also sold separately" (and "skip it if you already own them all"). Growing wording says the price rises when a set is added and "buy now at the current price"; it promises existing buyers nothing. No AI mention anywhere (description, guide, terms page, cover). Standard closing lines present.
- `tools/tpt-validate.py`: OK. `gen.py --check`: CHECK OK.
- Looked at all 4 guide pages and all 4 preview PDF pages (low res), plus cover.png and preview-1..3.png at full size. Nothing clipped, overlapping or unreadable; preview PDF is watermarked; cover reads at thumbnail size; counts and grades on the images match the listing. Notation on the images is the members' own art/pages (the cover has a few small stems and notes in the member mini-covers; nothing floating or misplaced).
- NOTES (not blocking): the SAVE 34% ribbon sits over the corner of the Rhythm mini-cover; guide pages 2-3 are half empty; the title says Gr K-6 while the TpT grade boxes are 2nd-5th (title and description say K-6, as UPLOAD.md explains).

**Verdict: APPROVED**
