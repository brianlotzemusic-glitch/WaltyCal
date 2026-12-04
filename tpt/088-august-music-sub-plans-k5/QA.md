# QA 088 August Music Sub Plans K-5 (instrument picture change)

Scope: uncommitted change replacing the code-drawn recorder and guitar with label boxes. Reviewed against HEAD.

## Findings
- Text diff old vs new PDF (pdftotext -layout): only the K-2 match line ("to its picture or label"), the RECORDER and GUITAR label text on p24 and the p42 key, and column-spacing shifts. 48 pages (preview PDF 4 pages, unchanged content). No other wording changed.
- p24 (170 dpi): RECORDER and GUITAR boxes are accent-yellow rounded boxes with black border and condensed bold text, centred, not clipped, legible; same style as sibling label boxes (tpt/086 p17 RATTLE/FLUTE). The match page and key (p42) agree: GUITAR->GUITAR box, RECORDER->RECORDER box, TRUMPET->trumpet, DRUM->drum, BELL->bell, PENCIL->pencil.
- Remaining drawings: drum (sticks, zigzag) and bell (handle, clapper) and pencil are clean and instantly recognisable. Trumpet (mouthpiece, three valves, loop, flared bell) is small (about 0.6 in), proportionate, clearly a trumpet; not oversized or clunky, not slop. Kept.
- All 48 pages viewed at 60 dpi; no clipped, overlapping or blank content. Other picture pages (Day 3 sound makers, Day 4 cards, thank-you) unchanged and fine.
- gen.py: diff limited to pic() recorder/guitar, K-2 match line, FACTS entry 13 and the sources_md line. No leftover claim that the recorder or guitar is drawn (grep clean). SOURCES.md wording is true: guitar and recorder are name label boxes, cover recorder is pre-made art. UPLOAD.md and tpt.json are unchanged; UPLOAD.md has no "Objects are shown as..." line, and every claim in it (48 pages, picture claims) still holds.
- `gen.py --check`: fails only on "release exists" and "uploaded exists" (expected).
- Cover (full size 2000 px): backpack, apple, books, ruler, pencil and recorder in clean thick-outline gold/white art. The recorder is convincing: beak mouthpiece with a window, a row of four finger holes, flared foot. A thumb hole is not visible (it is on the back, so acceptable). Not slop. Cover text and 48 PAGES badge correct; no music notation. preview-1..3 and PREVIEW pdf clean, watermarked.
- Nit (not required): UPLOAD.md line 38 "K-2 match words to pictures and trace" is now "pictures and labels" for two items; harmless.
- git status: no untracked files in the product folder.

**Verdict: APPROVED**

Required fixes: none.
