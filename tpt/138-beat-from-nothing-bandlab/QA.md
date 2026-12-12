# QA: 138 Beat From Nothing in BandLab (second review, independent)

## Findings
- Prior rejection (page 8 stating "metronome runs between 40 and 240 BPM" as fact) is fixed. Page 8 now says "BandLab may limit the tempo range, so check the range in your version; 96 BPM is well inside any usual range." It reads sensibly and is hedged.
- No numeric BPM limit remains. pdftotext of the product PDF, preview PDF, deck PDF, and the copies inside the product zip (byte-identical text to the loose files); text of all 18 slides and 18 notes in the unzipped pptx; UPLOAD.md; tpt.json. The only "240" hits are the formula "240 ÷ BPM" (bar length) on page 8-adjacent beat page, notes slide 7 and the preview, which is arithmetic and not a limit. UPLOAD.md and the notes describe the tempo as "the tempo and metronome settings" with no range. (QA.md's own old text quoted the limit; this file replaces it.)
- Other feature names: Add Track > Drum Machine, A-H selector, 1/2/4-bar Length, Swing slider applying to all patterns, kit shipping with patterns A and B, Download > Mixdown As, and the arrow beside the Metronome icon are confirmed by BandLab's public help/blog excerpts. Automation is hedged ("if your version has it"; the A key is confirmed in BandLab's keyboard shortcuts list, web only). Box count per bar, volume/pan location, copy/stretch region are hedged or sent to a teacher check. The phone "Settings icon" wording is not verified by me; it is scoped with "On a phone" and the version note, so acceptable.
- Counts agree: PDF 22 pages, pptx 18 slides (18 notes), deck PDF 18 pages, 22 + 18 = 40 in UPLOAD.md and tpt.json ("pages": 40); cover line "22 pages + 18-slide deck"; page numbers 1 to 22 run through the footers. Page references checked on page 8 (page 4), pacing guide and checklists (pages 13, 14, 18, 21) match the pages.
- `python3 gen.py --check` in the folder: CHECK OK (22 Letter pages, deck bounds, tpt.json, UPLOAD.md, zip current, no banned strings).
- Visual (low resolution): cover, preview-1/2/3 thumbnails, pages 1, 4, 8, 13, 14, 17, 20. No overflow, clipping or overlap seen; page 8 table clean; watermarked previews legible.

## Sources (what I verified myself)
- pdftotext on all three PDFs and the zip copies; unzip of the .pptx (slides and notesSlides XML text) and of the product zip; grep of UPLOAD.md, tpt.json.
- Web search excerpts: BandLab help "Using the Drum Machine" (patterns A-H via blog, Length 1/2/4 bars, Swing applies to all patterns, starts with Patterns A and B, Empty option); help "Using the Metronome" (arrow beside Metronome icon; 40-240 limit belongs to the standalone Metronome tool); help "Downloading Mixdowns and Tracks" (Project > Download > Mixdown As); help "Studio Keyboard Shortcuts" (A toggles automation, web only). help.bandlab.com was not fetched directly; I relied on search excerpts only.
- gen.py --check run; rendered pages 1, 4, 8, 13, 14, 17, 20 and the preview/cover PNGs.

## Required fixes
None.

**Verdict: APPROVED**
