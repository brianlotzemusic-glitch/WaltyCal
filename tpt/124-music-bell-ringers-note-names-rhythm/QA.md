# QA: 124 Music Bell-Ringers, Note Names and Rhythm (facts and sources)

Facts note written by `gen.py` on every build: what the product contains and where each convention comes from.

## Facts about the content
- 30 daily pages, 39 PDF pages: cover, teacher page, tracker, 30 days, 4 answer-key pages (8, 8, 8 and 6 days), thank-you page, terms page.
- Each day: 7 notes on one staff (treble on 15 days, bass on 15), 2 rhythm lines, 1 multiple-choice question. Score per day: 7 + 2 + 1 = 10.
- Weeks: days 1-10 notes inside the staff and quarter, half and whole notes and rests; days 11-20 eighth pairs and eighth rests; days 21-30 one ledger line above and below, dotted half, dotted quarter plus eighth, simple 6/8.
- Note ranges: treble C4 to A5 (C4 and A5 on one ledger line), bass E2 to C4 (E2 and C4 on one ledger line); no note needs two ledger lines. Days 21-30 each contain 2 or 3 ledger-line notes.
- Meters: 4/4, 3/4, 2/4; 6/8 only on days 27-30, counted 1 to 6 (a dotted quarter gets one count, on 1 or 4).
- Everything is drawn in code (Bravura glyphs, SVG lines); no pictures of real-world objects, no songs or lyrics.

## Conventions used (source: standard notation references)
- Stem direction: stems down on or above the middle line, up below it; stem on the right of the head going up, on the left going down. Source: Elaine Gould, Behind Bars (Faber Music, 2011), stem direction chapter.
- Treble clef G clef on the second line (G4); bass clef dots around the F line (F3). Source: Behind Bars, clefs chapter.
- Ledger lines for C4 (below the treble staff) and A5 (above); E2 and C4 for bass. Source: Behind Bars, staff and ledger lines.
- Beaming: eighth notes beamed within a beat (a dotted quarter in 6/8). Counting 1 & 2 & in simple meters and 1 2 3 4 5 6 in 6/8. Source: Behind Bars, rhythm and beaming; The Oxford Dictionary of Music, entries "Time signature" and "Compound time".
- Terms (allegro, adagio, andante, presto, moderato, largo, ritardando, accelerando, crescendo, diminuendo, piano, forte, mezzo forte, pianissimo, fortissimo, fermata, staccato, accent, tie, natural, sharp, flat, repeat sign, double and final barline): meanings as in The Oxford Dictionary of Music and Grove Music Online. These references were not opened on this machine; the meanings are standard and were written from general knowledge, so a reviewer should confirm any term in doubt.

## Day by day (the data the pages and keys are built from)
| Day | Week | Notes | Meters | Part C question | Part C answer |
|---|---|---|---|---|---|
| 1 | 1 | treble: G4 E4 B4 D5 F5 B4 F5 | 4/4 | name: treble clef | C (treble clef) |
| 2 | 1 | treble: E5 C5 A4 F4 A4 E5 C5 | 4/4 | name: bass clef | D (bass clef) |
| 3 | 1 | treble: B4 E5 A4 E5 B4 G4 D5 | 4/4 | name: piano | B (piano) |
| 4 | 1 | bass: A3 D3 F3 B2 D3 B2 G2 | 4/4 | name: forte | A (forte) |
| 5 | 1 | bass: A2 C3 A2 E3 G3 C3 E3 | 3/4 | name: quarter rest | D (quarter rest) |
| 6 | 1 | bass: G3 F3 B2 A2 E3 G3 C3 | 3/4 | name: half rest | C (half rest) |
| 7 | 1 | treble: G4 E4 G4 A4 D5 C5 F4 | 2/4 | name: repeat sign | B (repeat sign) |
| 8 | 1 | bass: F3 A3 E3 G3 F3 G3 C3 | 4/4 | name: final barline | A (final barline) |
| 9 | 1 | treble: F5 D5 E5 B4 E5 B4 C5 | 4/4, 3/4 | name: sharp | B (sharp) |
| 10 | 1 | bass: G3 E3 D3 G3 F3 A2 F3 | 4/4, 3/4 | name: flat | C (flat) |
| 11 | 2 | treble: E4 A4 C5 A4 B4 D5 B4 | 4/4 | term: allegro | B (Fast and lively) |
| 12 | 2 | bass: C3 E3 F3 D3 C3 F3 B2 | 3/4 | term: adagio | A (Slow) |
| 13 | 2 | treble: E4 A4 E5 D5 F5 D5 E5 | 2/4 | term: andante | B (A walking pace) |
| 14 | 2 | bass: G3 C3 F3 D3 B2 G2 C3 | 4/4 | term: presto | C (Very fast) |
| 15 | 2 | treble: F4 G4 E5 A4 F4 E4 C5 | 3/4, 4/4 | term: moderato | D (A medium speed) |
| 16 | 2 | bass: C3 G3 F3 D3 G2 D3 A3 | 4/4 | term: ritardando | A (Gradually slower) |
| 17 | 2 | treble: D5 A4 E4 A4 D5 E5 G4 | 4/4, 2/4 | term: crescendo | B (Gradually louder) |
| 18 | 2 | bass: B2 E3 G2 D3 E3 A3 F3 | 2/4, 3/4 | term: diminuendo | A (Gradually softer) |
| 19 | 2 | treble: F4 G4 B4 F5 D5 A4 B4 | 3/4, 4/4 | term: mezzo forte | B (Medium loud) |
| 20 | 2 | bass: G3 F3 D3 A2 C3 A3 G3 | 4/4, 2/4 | term: accelerando | C (Gradually faster) |
| 21 | 3 | treble: F5 A4 F5 A5 D5 G4 C4 | 4/4 | means: staccato | D (Play short and detached) |
| 22 | 3 | bass: E3 C3 F3 C4 B3 A3 C4 | 4/4 | means: accent | C (Play the note with extra stress) |
| 23 | 3 | treble: G5 A5 D5 C5 D5 G4 C4 | 3/4 | means: tie | D (Join two notes of the same pitch into one) |
| 24 | 3 | bass: C4 F3 D3 A2 E3 C3 E2 | 4/4 | means: fermata | A (Hold the note longer than written) |
| 25 | 3 | treble: A5 G5 E5 F5 A4 C4 G4 | 4/4 | means: whole rest | D (A whole measure of silence) |
| 26 | 3 | bass: A3 C4 B3 G3 B2 G2 E2 | 2/4, 4/4 | means: pianissimo | B (Play very softly) |
| 27 | 3 | treble: F5 A5 E5 A5 C5 D5 G4 | 6/8 | means: fortissimo | A (Play very loudly) |
| 28 | 3 | bass: C4 G3 D3 F3 A2 E2 C3 | 6/8 | means: natural | D (Cancel a sharp or a flat) |
| 29 | 3 | treble: E5 A4 C4 F4 D5 A5 F5 | 6/8, 4/4 | means: repeat sign | C (Go back and play again) |
| 30 | 3 | bass: B2 E3 C4 A3 B3 C4 F3 | 4/4, 6/8 | means: double barline | A (The end of a section) |

## Checks run by `gen.py --check`
- Staff re-read from the drawing: five staff lines, clef glyph, note head position, ledger lines, stem side and direction, then letter names recomputed by a walk up the alphabet from the bottom line.
- Rhythm re-read from the drawn glyphs: note and rest glyphs, dots, beams, time signature digits, barlines; every bar adds up and every count is recomputed.
- Part C: every option set has 4 different texts and the key letter points at the dictionary answer for the drawn symbol or word.
- Layout: no overlaps between heads, rests, dots and barlines; images 2000x2000 with clear edges; cover ribbons clear of the title; fonts embedded.

## Independent QA review
- `gen.py --check`: CHECK OK. `tools/tpt-validate.py`: OK.
- Decoded every day (1-30, not only the sample) straight from the PDF glyphs and line positions, not from gen.py: all 210 note letters match the key; every stem is on the correct side and in the correct direction; clef glyph and ledger-line notes as listed. Every rhythm line (60) re-read: every bar adds up to its time signature (4/4 two bars, 3/4 and 2/4 three bars, 6/8 two bars); every written count (1 & 2 &, dotted quarter plus eighth, 6/8 counted 1 to 6, rests counted) matches the key.
- All 39 pages viewed at 75 dpi, cover and preview-1..3 at full size: no clipping or overlaps; beams per beat (per dotted quarter in 6/8), whole rest hanging and half rest sitting, dots, flags, repeat/double/final barlines, accidentals, staccato, accent, tie, fermata all drawn correctly. Cover and preview staves have correct stems. Score 7 + 2 + 1 = 10 on every page; tracker and teacher page correct; difficulty rises week by week.
- Part C: every key letter points at the correct meaning for the drawn symbol or word, and no distractor is also correct. Definitions used (allegro fast and lively, adagio slow, andante walking pace, presto very fast, moderato medium speed, ritardando and accelerando, crescendo and diminuendo, mezzo forte, pp, ff, fermata, tie, accent, staccato, natural, whole rest, double barline end of a section, final barline end of the piece, repeat sign) are correct from general music knowledge. The cited references were not opened by the builder, but nothing cited is wrong.
- Listing: title 70 characters; description matches the product (39 pages, 30 days, 4 key pages); no AI line; no bundle claim; grades 3rd, 5th, 6th, 8th valid; subject and all 5 tags exactly in the options files; price 5.00 inside the band.

**Verdict: APPROVED**
