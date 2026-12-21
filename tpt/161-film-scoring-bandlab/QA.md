# QA: 161 Film Scoring in BandLab

Independent review, 21 Dec 2026.

## Checks run
- `python3 gen.py --check`: CHECK OK. `python3 tools/tpt-validate.py tpt/161-film-scoring-bandlab`: OK.
- Counts: product PDF 22 pages, deck PDF 18 pages, .pptx 18 slides, preview PDF 4 pages (watermarked). tpt.json `pages` is 40 (22 + 18), matching UPLOAD.md. Cover, preview-1..3 are 2000x2000.
- ZIP lists exactly the three files named in `tpt.json` `zip_contents` (PDF, .pptx, deck PDF) inside the "Film Scoring in BandLab - Hudson Beat" folder. The .pptx media is three PNG drawings only; no audio or video anywhere.
- Viewed all 22 product pages and all 18 slides at low resolution, plus the cover, the three previews and the preview PDF. No clipping, overlap or blank page. The cover mock-up is the scene card (page 10), as labelled.

## Numbers, recomputed by hand
- At 120 BPM a beat is 0.5 s and a bar 2 s. The scene is 4+6+4+2+3+2+3 = 24 bars = 96 beats = 48 s. Segments start at 0, 8, 20, 28, 32, 38 and 42 s.
- Hit points: 8 s = bar 5 beat 1; 21 s = bar 11 beat 3 (42 beats); 24 s = bar 13 beat 1; 28 s = bar 15 beat 1; 38 s = bar 20 beat 1; 46 s = bar 24 beat 1. All correct.
- Dialogue window: bars 20-21, 38-42 s. Correct.
- Tempo table: 90, 100, 120 and 140 BPM give 18, 20, 24 and 28 bars, and 5, 2, 6 and 2 hit points on a beat. Beat and bar lengths are right.
- Try-it answers: 31 s = bar 16 beat 3; a 100 BPM bar is 2.4 s and the scene is 20 bars; 14 s = bar 8 beat 1; 96 beats; the dialogue window is 38 to 42 s. All correct.
- Layer counts 1, 3, 4, 0, 2, 1, 4: the layer map agrees, with the fewest layers (1) in the dialogue window F; the "first 16 bars = 32 s ends in stillness" variation holds.
- Rubric 5 x 5 = /25. Pacing: 4 classes, slide ranges 1-7, 8-11, 12-16 and 17-18 cover all 18 slides once. Page references (pages 10-21 student, 18 rubric, 21 reflection) match the pages.

## Rules
- BandLab appears only as a compatibility word. No logos or screenshots; the terms page and quick reference carry the not-affiliated line. No audio, video, lyrics, film or score is named, and the scene, dialogue and motif are original.
- Unconfirmed features are not claimed:
  - Video track: the PDF says the help does not describe a picture track and the kit never needs one.
  - Markers: the kit uses Rename Region and the printed strip.
  - Tempo changes: none are asked for.
  - Time signature: the kit asks for 4/4 at the start only, hedged "if your version has it".
  - The Drum Machine and Sampler are optional or unused.
- SOURCES.md has a row for each BandLab feature named: tempo and metronome, time signature, loops, virtual instruments, MIDI editor, Drum Machine, track rename, snap, copy and loop regions, Cycle bar, Slice, Rename Region, volume and pan, automation, fades, save, Download and Mixdown As. A web search spot-check matched the Slice and the Supported Import and Export File Formats pages. It also confirmed that video import exists but no picture-track workflow is documented, which the kit says.
- Grades: the four boxes are 9th-12th and the text says 8-12. `tpt/METADATA-GUIDE.md` says "9th, 10th, 11th, 12th (4 is the limit). Do not add 8th." The mismatch is acceptable.

## Notes (not blocking)
- Slide 13 states "Rename each hit-point region", "Slice a region" and "Rehearse with the Cycle bar" without "if your version has it". The PDF hedges them and SOURCES.md supports them, so this is fine.
- The description calls BandLab's Studio "free" but also says some features can need a paid Membership. This is consistent enough.

**Verdict: APPROVED**

Required fixes: none.
