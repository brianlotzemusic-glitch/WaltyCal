# QA: 096 DMP2 Projects Bundle (ZIP of tpt/014..026)

Independent recomputation, not taken from gen.py.

- Prices from the 13 members' tpt.json: 12+12+10+12+10+10+10+9+11+10+10+10+10 = $136.00. Bundle $88.50; saving $47.50 = 34.93% (floor 34, chip "SAVE 34%"); 88.50 is 65.1% of the sum, inside 30-35%; $88.00 would be 35.3%, so .50 is right.
- ZIP unpacked into an empty directory: 40 files; all 39 member files (PDF, pptx, deck PDF x13) match the member sources by SHA-256, and each member's own ZIP ships exactly those three files. The guide in the ZIP equals bundle-guide.pdf.
- Pages recounted with pdfinfo and the pptx slide XML: 304 PDF pages + 242 slides + 4 guide = 550; per-member counts match the guide, the cover, preview-1, UPLOAD.md and the members' tpt.json "pages" (sum 546 + 4).
- Claims against the 13 member UPLOAD.md files: Logic Pro on a Mac (all), 7 class periods (13 x 7 = 91), grades 9-12, "students make" lines, Quick Sampler 10.5+ (015) all true. Members' titles/short names match.
- Title: 70 chars, "Logic Pro" at character 0, no seasonal word. Tags (4) and subjects (3) are exact entries of TAG-OPTIONS.json / SUBJECT-OPTIONS.json, none a heading; 4 grades. Disclosure line present in UPLOAD.md and on guide page 4. Trademark note for Apple and Billboard in the description.
- Viewed all 4 guide pages, all 4 PREVIEW pages (one watermark each), cover.png (all 13 covers legible, ribbon and banner not clipped), preview-1..3. Nothing clipped or overlapping. Folder numbering and project names correct.
- gen.py --check: OK. tools/tpt-validate.py: OK.
- Members 016/017/018 have `uploaded` (live 2026-10-17, URLs recorded) but no `release`: `git log` shows the `release` files were removed in ab5207b (Mac "TpT diagnostics" commit, 2026-10-23) after they were published and re-uploaded. The uploader publishes only items with `release` and no `uploaded`, so this is not a problem; no bundle impact.

## Defect fixed
1. preview-3.png subtitle said "A student page from 6 of the 13 projects", but 4 of the 6 pages are teacher worked examples. Changed to "A real page from 6 of the 13 projects" in gen.py and rebuilt LAST (gen.py is older than every output file; --check passes after the rebuild).

## Notes for the owner (not blocking)
- Found Sound and Anti-Music Manifesto need a phone or microphone to record; the bundle description and guide only say "Logic Pro on a Mac" (the members' own listings say it, and each setup page does). Consider adding one line.
- The bundle contains no audio, so nothing to clear; Billboard is named in the guide without a trademark line (it is in the description).

**Verdict: APPROVED**
