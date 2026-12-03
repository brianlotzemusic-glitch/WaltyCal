# QA: 105 New Year, New Sound (Logic Pro synth patch design)

Independent review. Nothing was fixed by the reviewer.

## Findings

- `gen.py --check`: CHECK OK.
- Looked at all 26 PDF pages (70 dpi), all 20 deck slides, the 4-page preview, cover.png (full size) and preview-1..3 (800 px contact sheet). Nothing clipped, overlapping, blank or unreadable. Preview pages are watermarked. The cover reads at thumbnail size and contains no notation. The listing images are 2000x2000.
- Timing recomputed at 120 BPM: beat 0.5 s, bar 2 s, 16 bars 32 s. The five-tempo table is correct (90, 100, 110, 130 BPM spot-checked: 2.667/42.667/24.000; 2.4/38.4/21.6; 2.182/34.909/19.636; 1.846/29.538/16.615). Midnight is bar 10 beat 1 = beat index 36 = 18 s. The countdown is ten plucks on indexes 26-35 = bar 7 beat 3 (13 s) to bar 9 beat 4 (17.5 s). The 10-to-1 table matches (13, 13.5 ... 17.5). 33 patch-bars = 16 + 10 + 7. Bars 13-16 = 24 s to 32 s = 8 s.
- Frequencies (440 x 2^((n-69)/12)): A1 55.00, E2 82.41, A2 110, E3 164.81, A3 220, C4 261.63, A4 440, E5 659.26. MIDI numbers 33/40/45/52/57/60/69/76 and cycle lengths (18.18, 12.13, 9.09, 6.07, 4.55, 3.82, 2.27, 1.52 ms) are correct.
- Filter: 600 to 4800 Hz = log2(8) = 3 octaves, correct. The example low-pass values (-0.26, -3.01, -12.30, -24.10, -36.12 dB) match -10 log10(1 + (f/fc)^4).
- Envelopes: pad peak 0.8 s, sustain reached 1.4 s, level 85% at 1.1 s, 35% at 4.75 s, silent 5.5 s. These are correct. Pluck and bass end times are correct and the page explains them. LFO table: 1 bar = 2 s = 0.5 Hz, and the 1/8 triplet = 0.167 s = 6 Hz, both correct.
- Rubric: 5 rows x 1-5 = /25 on page 22, slide 18, the project sheet and the listing.
- Pacing: Class 1 = slides 1-8, Class 2 = 9-13, Class 3 = 14-20. Slide badges agree (slide 4 carries "Classes 1-3"). The pages named per class exist. The two- and four-period variants are given. 3 classes everywhere (cover, page 2, listing).
- Project sheet Steps 1-7 match pages 11-18 and 24 ("Step N" headers), the pacing page and the deck notes. Page references in the deck notes (pages 8, 9, 16, 17, 18, 25) are correct. Deck slide 12 has its own 5 build sub-steps, which agree with the quick reference.
- Logic Pro features: all real. These are Alchemy and Retro Synth in the Instrument slot, Alchemy's Virtual Analog source and performance (macro) controls, the amplitude envelope, filter and LFO sections, the automation view (A key), the Mixer (X), File > New and File > Bounce > Project or Section (Command-B). Retro Synth has sine, triangle, sawtooth and square. Everything version-specific is hedged ("if your version has it"). The Alchemy "init" wording is hedged on pages 4, 8 and in the deck notes ("an init or default patch, if your version has one"; "if none, open the simplest preset and switch off what you did not choose"). No invented menu paths. I did not run a web search; every name above is a standard Logic Pro feature, and UPLOAD.md already flags the hedged ones for the owner.
- Listing: title is 69 characters with "Logic Pro" at the start. All 3 subjects and 5 tags (New Year, Winter, Project-based Learning, Projects, Activities) are exact entries in the option files and none is a heading. Grades 9-12. Price $8.00 in tpt.json and UPLOAD.md. The description matches the product: 26 pages = 1 + 9 + 15 + 1, 20 slides, 4-page preview, ZIP of three files, 46 pages-or-slides. The disclosure line is present on the terms page and in the description. The three standard closing lines are present. There are no brands or characters; Apple is named only in a compatibility disclaimer. No audio, lyrics, notation or tunes ship, so the public-domain-tune rule does not apply.
- Season: January kit, listed in the 2-8 week window. The title avoids seasonal words, which is allowed and the reasoning is explained in UPLOAD.md.

Minor, not required: the cover does not say "Logic Pro" (the first line of the title and the deck badge do).

**Verdict: APPROVED**

Required fixes: none.
