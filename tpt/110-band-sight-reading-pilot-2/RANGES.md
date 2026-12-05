# Draft ranges, difficulty levels and key plan (five-book plan, for the owner to correct)

## The scale
Difficulty is the band **grade scale** (Level 5 = genuinely hard for a strong high-school band). There is no Year 1-4 ladder any more.
- **Foundation** (the low freshman group, reused every year): #1 is Level 1.5, #100 is Level 3. Level of #n = 1.5 + 1.5 x (n-1)/99.
- **Upper Books 1-4** (one per year of a student's four years, all about equal): #1 is Level 3, #100 is Level 5. Level of #n = 3 + 2 x (n-1)/99.
The Level of every example is stored with it; ranges, texture, percussion and register choices read it, and the checks fail the build if any note is outside its Level's range.

## Written ranges per instrument and Level (DRAFT; written pitch, middle C = C4)
Ranges are defined at the three bold anchors, 1.5, 3 and 5; every other Level is interpolated between them (Levels 2.25 and 4 are shown only as examples).
They are my first estimates from standard band-method ranges: Level 1.5 is a first-year range, Level 3 a solid middle-school / easy high-school range, Level 5 a strong high-school
range (top end 2 semitones above the old Year 4 table, low instruments 1 semitone lower, mallets 3 higher). `tpt/_sightread/core.py` (PARTS) holds the numbers; change one and everything re-checks.

| Part | Sounds | Level 1.5 | Level 2.25 | **Level 3** | Level 4 | **Level 5** |
|---|---|---|---|---|---|---|
| Flute | as written (concert) | **C4 – A5** | C4 – C6 | **C4 – D6** | C4 – E6 | **C4 – G6** |
| Oboe | as written (concert) | **C4 – E5** | B3 – F#5 | **Bb3 – A5** | Bb3 – C6 | **Bb3 – D6** |
| Bassoon | as written (concert) | **C2 – C4** | B1 – D4 | **Bb1 – F4** | Bb1 – Ab4 | **A1 – B4** |
| Clarinet in Bb | a major 2nd lower | **E3 – G5** | E3 – C6 | **E3 – E6** | E3 – F#6 | **E3 – A6** |
| Bass Clarinet | a major 9th lower | **E3 – C5** | E3 – E5 | **E3 – G5** | E3 – Bb5 | **Eb3 – D6** |
| Alto Saxophone | a major 6th lower | **C4 – G5** | B3 – Bb5 | **Bb3 – C6** | Bb3 – Eb6 | **Bb3 – F#6** |
| Tenor Saxophone | a major 9th lower | **C4 – F5** | B3 – Ab5 | **Bb3 – C6** | Bb3 – Eb6 | **Bb3 – F#6** |
| Baritone Saxophone | an octave + major 6th lower | **Bb3 – F5** | Bb3 – Ab5 | **Bb3 – C6** | Bb3 – D6 | **A3 – E6** |
| Trumpet in Bb | a major 2nd lower | **C4 – F5** | Bb3 – Ab5 | **A3 – Bb5** | Ab3 – C6 | **F#3 – D6** |
| Horn in F | a perfect 5th lower | **C4 – D5** | A3 – E5 | **F#3 – F5** | Eb3 – G5 | **C3 – A5** |
| Trombone | as written (concert) | **F2 – Bb3** | E2 – C4 | **E2 – Eb4** | E2 – F4 | **Eb2 – G4** |
| Euphonium (bass clef) | as written (concert) | **F2 – Bb3** | D2 – C4 | **Bb1 – Eb4** | F#1 – F4 | **Eb1 – G4** |
| Euphonium (treble clef, Bb) | a major 9th lower | **G3 – C5** | E3 – D5 | **C3 – F5** | Ab2 – G5 | **F2 – A5** |
| Tuba | as written (concert) | **Bb1 – F3** | F#1 – Ab3 | **Eb1 – Bb3** | D1 – C4 | **C#1 – D4** |
| String Bass | an octave lower | **E2 – C4** | E2 – D4 | **E2 – F4** | E2 – Ab4 | **Eb2 – B4** |
| Snare Drum / Aux | unpitched | rhythm only | rhythm only | rhythm only | rhythm only | rhythm only |
| Bass Drum / Aux | unpitched | rhythm only | rhythm only | rhythm only | rhythm only | rhythm only |
| Timpani | concert pitch | **F2 – F3** | E2 – G3 | **D2 – A3** | D2 – A3 | **D2 – A3** |
| Mallets (bells / xylophone) | concert pitch | **C4 – A5** | C4 – Bb5 | **C4 – C6** | C4 – D6 | **C4 – Eb6** |

- Euphonium treble clef (Bb) is the bass-clef part read a major 9th higher; both clefs are in the pack. String Bass sounds an octave lower than written (table is written pitch).
- Timpani play the key's tonic or dominant, whichever is a chord tone, inside the range shown. Snare and bass drum / aux percussion are unpitched (one book, two voices).
- Mallets get their own part (chimes, sparkle, ostinato), not a doubling of the tune.

## Foundation ladder (Level 1.5 to 3, ten steps of ten examples; DRAFT)
| Step | Examples | Level | Rhythm | Meter | Keys (concert) | Other |
|---|---|---|---|---|---|---|
| 1 | 1-10 | 1.5-1.65 | whole, half, quarter, rests | 4/4 | Bb, Eb, F | chorales and folk-song style, p to mf, tempo 66-92 |
| 2 | 11-20 | 1.65-1.8 | + dotted half, eighth pairs on the beat | + 3/4 | + relative minors Gm, Cm, Dm | waltz and hymn |
| 3 | 21-30 | 1.8-1.95 | eighth-note melodies, varied rests | + 2/4 march | + C, Ab (Am, Fm) | simple bass lines, march accents and staccato |
| 4 | 31-40 | 1.95-2.1 | + dotted quarter-eighth, ties over the barline, pickups | + 2/2 cut time | same | chromatic passing tones, raised 7th in minor |
| 5 | 41-50 | 2.1-2.25 | + simple syncopation | + easy 6/8 | key change between sections (to the relative or the dominant) | swing eighths introduced |
| 6 | 51-60 | 2.25-2.4 | + sixteenth pairs in marches and dances | same | same | tempo changes, legato / staccato contrasts, light countermelodies |
| 7 | 61-70 | 2.4-2.55 | + dotted eighth-sixteenth, simple triplets | + 3/8 | + G, Em | Latin and rock grooves |
| 8 | 71-80 | 2.55-2.7 | syncopation in all styles | meter changes between sections (4/4 to 3/4) | + modulation by step | fills and cadences in the percussion |
| 9 | 81-90 | 2.7-2.85 | combinations of the above | same | + D, Bm | short chromatic lines, 4-5 sections |
| 10 | 91-100 | 2.85-3.0 | all of the above together | up to three meters in a piece | G and D major and minor in the mix | key, tempo and meter all change inside one example |

## Upper ladder (Level 3 to 5 in every Upper book, ten steps of ten examples; DRAFT)
| Step | Examples | Level | Rhythm | Meter | Pitch and key | Other |
|---|---|---|---|---|---|---|
| 1 | 1-10 | 3.0-3.2 | sixteenth groups, dotted eighth-sixteenth, syncopation, triplets | 4/4, 3/4, 6/8, 2/2, 12/8 | up to 4 flats / 3 sharps, natural and harmonic minor | tempo to 144 |
| 2 | 11-20 | 3.2-3.4 | + syncopated sixteenths in accompaniment | + 3/8, 9/8 | secondary dominants, borrowed chords, chromatic scale fragments | styles rotate: swing, Latin, rock, march, waltz, hymn |
| 3 | 21-30 | 3.4-3.6 | ties across sections, off-beat accents | + 5/4 (3+2), meter changes between sections | up to 5 accidentals, melodic minor | contrasting textures, soli |
| 4 | 31-40 | 3.6-3.8 | mixed subdivisions, hemiola | + 7/8 (2+2+3, 3+2+2) | Dorian and Mixolydian sections | counter-lines and imitation |
| 5 | 41-50 | 3.8-4.0 | cross-rhythms between sections | 5/8, 7/8, 6/8 against 3/4 | up to 6 accidentals | fugato entrances |
| 6 | 51-60 | 4.0-4.2 | frequent meter and tempo changes, fermatas | all of the above | enharmonic key changes (concert F# to Gb) | wide dynamic contrast |
| 7 | 61-70 | 4.2-4.4 | complex syncopation, sixteenth syncopation | + 5/4 (2+3), 7/4 | whole-tone and octatonic passages | exposed lines for sections |
| 8 | 71-80 | 4.4-4.6 | + quintuplets, tuplets across the bar | + 9/8 (2+2+2+3) | 7 accidentals (C#, Cb, Gb), modulations by third | independent lines for every section |
| 9 | 81-90 | 4.6-4.8 | dense syncopation, mixed groupings | meter changes every few bars | any key, key changes mid-section | high-register leads |
| 10 | 91-100 | 4.8-5.0 | all of the above together | any, changing | any, changing | tempo to 176, extremes of dynamics and range, genuinely challenging for a strong HS band |

## Key emphasis for the four Upper books (PROPOSAL; the owner decides)
Each Upper book touches **all 12 major and all 12 minor keys** by #100 (an automatic key-coverage check will fail the build otherwise) but leans on a different set, so the four years feel different:

| Book | Emphasis | Roughly |
|---|---|---|
| 1 | flat side: Bb, Eb, Ab, Db, Gb and F (and Gm, Cm, Fm, Bbm, Ebm, Dm) | 60% of the examples in the flat set, 20% in C, G, D, A (neutral), 20% sharp side, spread over the book |
| 2 | sharp side: G, D, A, E, B, F# (and Em, Bm, F#m, C#m, G#m) | 60% sharp set, 20% neutral, 20% flat side |
| 3 | minor and modal in every key: natural, harmonic, melodic minor, Dorian, Mixolydian, Lydian, Phrygian | 60% minor or modal, 40% major |
| 4 | modulating and enharmonic: key changes inside the piece, F#/Gb, B/Cb, C#/Db respellings, transposed parts reading a different spelling | most examples change key at least twice |

The first 30 examples of each book stay in the book's home set; the rest widen. Because all four books are equally hard, the sharp-side book keeps its rhythms a half-step simpler at the same Level, since concert sharp keys already cost the Bb and Eb players extra accidentals.
