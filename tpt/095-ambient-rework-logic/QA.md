# QA: 095 Silent Night Ambient (Logic Pro kit)

QA agent, 29 Nov 2026. No files edited; gen.py not changed, so no rebuild needed (all outputs are newer than gen.py).

## Findings
- `gen.py --check` passes; `tools/tpt-validate.py` OK.
- **Melody (fetched live, recomputed independently with my own LilyPond parser, not gen.py's):** A = English Wikipedia "Silent Night" contemporary 6/8 score (raw wikitext, LilyPond, written in C, sounds in D); B = Mutopia "Stille Nacht (hymntune)" soprano, B-flat major (stille_nacht.ly, public domain by typesetter). Chart C major and B-flat major both have 46 notes, 12 bars, every bar sums to 12 sixteenths. Pitches and starts match A and B for all 46 notes (C major = A notation; B-flat = C moved down 2 semitones = B exactly). Lengths match B in all 46; vs A two notes differ (bar 10 last note, bar 12 last note), which the kit discloses and follows B. Piano-roll drawings on p13 agree with the tables on p14 (spot checked bars 1, 3, 5, 9-12).
- **Source/dates:** Gruber melody 1818, Mohr text 1816 (Wikipedia, Hymnary); no lyrics anywhere (grepped PDF, UPLOAD.md, gen.py). First-print date conflict (1832 IMSLP / 1833 Wikipedia) handled as "early 1830s". Public domain: 1818 melody.
- **Tempo math at 66 BPM (dotted-quarter counting):** pulse 909.09 ms, eighth 303.03 ms, bar 120/66 = 1.818 s, 12 bars 21.818 s, 16 bars 29.091 s; tables at 60/66/70 and six tempos agree. Tail/bounce, sidechain gain reduction (ratio 4:1, 0..15 dB), swell slopes (+4.40, 0, -6.05 dB/s), layer-map counts (2,4,5,3 layers; 66 layer-bars), chord counts (8 C, 2 F, 2 G), rubric 5x5=25 all recomputed and correct.
- **Logic Pro claims:** hedged ("if your version has it", "check which note your tempo field counts", middle C = C3 "by default"); reverb/pre-delay/decay/ratio values labeled the kit's own example settings, not Logic defaults. Only real features named.
- **Visuals:** viewed all 28 PDF pages, 20 deck slides, 4 PREVIEW pages, cover.png (full size) and preview-1..3. Counts in text equal drawings; page references (11-18, 24, 27) correct; footers clear; nothing clipped. Watermark: one clean diagonal PREVIEW per page, so each page tile in the previews shows one (preview-3 has eight tiny tiles); acceptable, note only.
- **tpt.json:** tags Winter, Project-based Learning, Projects, Activities and subjects Music, Music Composition, Computer Science - Technology all exact entries; 4 grades (9th-12th); title 76 chars, "Logic Pro" first; no seasonal word or song name in title; price $8.00 (holiday Logic kit range 8-12); disclosure line present in UPLOAD.md and on terms page; pages 48 = 28 + 20.
- **Art:** art/hero.png sha256 4e256e83...ca3ae7 identical to HEAD:tpt/_art/next/silent-night-ambient/hero.png; USAGE.md line "2026-11-29 | 095 | hero.png (silent-night-ambient)" present.

## Defects fixed
None needed.

## Notes for owner
- Library of Congress and IMSLP/Hymnary score files were unreachable for the builder; I used Wikipedia and Mutopia only (both fetched fine).
- preview-3 watermark repeats on each small page tile (stylistic).

**Verdict: APPROVED**
