# QA 086 re-review: flute and rattle as label boxes

- Text diff old vs new PDF: only the intended wording (p8 facts, p16 step 1 "pictures and labels", p24 "picture or label"), RATTLE/FLUTE label text on p17/p18, and small layout shifts on p24. 48 pages. Every changed sentence is true. "Rattle" appears only as a name or in "many Native nations use rattles" (gen.py, SOURCES.md, UPLOAD.md, PDF): no remaining claim that a rattle is drawn.
- All 48 pages rendered and viewed; pages 8, 16, 17, 18, 24 viewed at 170 dpi. RATTLE and FLUTE boxes are identical in style to each other (gold fill, black outline, bold condensed text) and to the label boxes in 084 p22 (GUIRO, MARIMBA, CAJON). Legible, centred, not clipped (p17 large, p18 table small but readable).
- Drum (round body, zigzag band, two sticks) and guitar (body, sound hole, neck, strings) are clean, simple, correct at page size; nothing crude or AI-sloppy. Guitar is small on p18 but fine.
- `gen.py --check`: fails only on "release exists" and "uploaded exists" (expected).
- cover.png, preview-1..3.png and the PREVIEW pdf were regenerated (bytes differ) but viewed at full layout: clean, watermarked, cover drum/cornucopia intact, no instrument label content changed.
- UPLOAD.md still true (48 pages, no claim about drawn rattle or flute). tpt.json has no relevant text.
- Nit, not required: p24 instruction says "picture or label" but that page has only pictures (no label boxes), so "or label" is superfluous.
- `git status` for the folder: no untracked files.

**Verdict: APPROVED**

Required fixes: none.
