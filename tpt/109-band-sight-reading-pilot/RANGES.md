# Draft written-range table (for the owner to correct)

Ranges are **written** pitches (what the player sees), middle C = C4. They are DRAFTS: first estimates from standard band-method ranges,
chosen so a first-year player can read every page. `tpt/_sightread/core.py` (PARTS) holds the same numbers and the automatic check
"ranges per instrument and year" fails the build if any engraved note falls outside them. Change a number there and everything re-checks.

| Part | Sounds | Year 1 | Year 2 | Year 3 | Year 4 |
|---|---|---|---|---|---|
| Flute | as written (concert) | C4 – A5 | C4 – C6 | C4 – D6 | C4 – F6 |
| Oboe | as written (concert) | C4 – E5 | Bb3 – G5 | Bb3 – A5 | Bb3 – C6 |
| Bassoon | as written (concert) | C2 – C4 | Bb1 – D4 | Bb1 – F4 | Bb1 – A4 |
| Clarinet in Bb | a major 2nd lower | E3 – G5 | E3 – C6 | E3 – E6 | E3 – G6 |
| Bass Clarinet | a major 9th lower | E3 – C5 | E3 – E5 | E3 – G5 | E3 – C6 |
| Alto Saxophone | a major 6th lower | C4 – G5 | Bb3 – A5 | Bb3 – C6 | Bb3 – E6 |
| Tenor Saxophone | a major 9th lower | C4 – F5 | Bb3 – A5 | Bb3 – C6 | Bb3 – E6 |
| Baritone Saxophone | an octave + major 6th lower | Bb3 – F5 | Bb3 – A5 | Bb3 – C6 | Bb3 – D6 |
| Trumpet in Bb | a major 2nd lower | C4 – F5 | C4 – G5 | A3 – Bb5 | F#3 – C6 |
| Horn in F | a perfect 5th lower | C4 – D5 | A3 – E5 | F#3 – F5 | C3 – G5 |
| Trombone | as written (concert) | F2 – Bb3 | E2 – C4 | E2 – Eb4 | E2 – F4 |
| Euphonium (bass clef) | as written (concert) | F2 – Bb3 | Bb1 – C4 | Bb1 – Eb4 | E1 – F4 |
| Euphonium (treble clef, Bb) | a major 9th lower | G3 – C5 | C3 – D5 | C3 – F5 | F#2 – G5 |
| Tuba | as written (concert) | Bb1 – F3 | F1 – G3 | Eb1 – Bb3 | D1 – C4 |
| String Bass | an octave lower | E2 – C4 | E2 – D4 | E2 – F4 | E2 – A4 |
| Snare Drum / Aux | unpitched | rhythm only | rhythm only | rhythm only | rhythm only |
| Bass Drum / Cymbals | unpitched | rhythm only | rhythm only | rhythm only | rhythm only |
| Timpani | concert pitch | F2 – F3 | D2 – A3 | D2 – A3 | D2 – A3 |
| Mallets (bells / xylophone) | concert pitch (reads as written) | C4 – A5 | C4 – C6 | C4 – C6 | C4 – C6 |

Notes on the draft:
- Year 1 is deliberately narrow: no part leaves its first-year band (e.g. trumpet C4–F5, horn C4–D5, bass line one octave so Baritone Sax and
  String Bass can read it too). Years 2–4 widen by roughly a 2nd–3rd each, top end first.
- Euphonium treble clef (Bb) is the bass-clef part read a major 9th higher; same player, both clefs are in the pack.
- String Bass sounds an octave lower than written; the table is written pitch.
- Mallets are given the upper-harmony voice when the tune lies outside their range (Year 4 finale does this).
- Snare and bass drum are unpitched. Timpani play the key's tonic or dominant, whichever is a tone of the current chord (root preferred), inside the range shown.

## Year 1 ladder (draft)

| Step | Pieces | Rhythm | Meter | Key |
|---|---|---|---|---|
| 1 | 1–15 | whole, half, quarter, quarter rest; ties none | 4/4 | Concert F, Bb, Eb (≤ 3 flats) |
| 2 | 16–35 | dotted half; half rest | 3/4 added | + C, Ab |
| 3 | 36–55 | eighth pairs on beats; dotted quarter + eighth not yet | 2/4 (march) added | + G (1 sharp) |
| 4 | 56–75 | eighth/quarter syncopation introduced slowly; swing eighths | 4/4 swing | + minor: Cm, Gm, Dm |
| 5 | 76–90 | dotted quarter–eighth; pickup bars | 4/4, 3/4, 2/4 | all of the above |
| 6 | 91–100 | review plus first 6/8, cut time 2/2; key and tempo changes inside a piece | + 6/8, 2/2 | + Fm; changes between sections |

## Year 4 ladder (draft)

| Step | Pieces | Rhythm | Meter | Key |
|---|---|---|---|---|
| 1 | 1–20 | sixteenths in groups, dotted rhythms, syncopation | 4/4, 3/4, 2/2, 6/8 | up to 4 sharps/flats concert |
| 2 | 21–45 | ties over the barline, triplets, rests of any length | + 5/4 (3+2 and 2+3) | up to 5 flats / 5 sharps concert |
| 3 | 46–75 | mixed groupings, hemiola, accented off-beats | + 7/8 (2+2+3, 3+2+2), 5/8 | all 12 major, relative minors |
| 4 | 76–100 | meter changes inside a piece, tempo changes, soloistic lines | all of the above | key changes inside a piece, including keys that force enharmonic respelling in transposed parts (concert B major → alto/bari read Ab) |

Every concert key whose transposed signature would need more than 7 accidentals is respelled automatically for that part (`transpose_key` in core.py);
the check "transposition and key signatures" re-reads every engraved pitch to verify it.
