# Band sight-reading, revised pilot (five-book plan)

Built by `python3 tpt/_sightread/gen.py pilot2`. Nothing here is queued for TpT (no `release` file).

## What is here
- `Score.pdf`: conductor score, 8 bars per page (4 pages per example), concert pitch, 19 staves (snare and bass drum / aux are separate staves in the score).
- `parts/*.pdf`: 18 part books (snare drum and bass drum / aux share one book, two voices on one staff), two examples per page, numbered, each with a short focus note
  (percussion books have their own notes). Page header names the book.
- `midi/`, `audio/`: General MIDI and MP3 of each example (generic synthesized sounds).
- `RANGES.md`: draft written ranges at Levels 1.5, 3 and 5 (others interpolated), the Foundation and Upper ladders, and the proposed key emphasis for Upper Books 1-4.
- `CHECKS.md`: generated automatic-check report. `PLAN-500.md`: how I would generate the 500 examples, with time and usage.
- `source/`: the LilyPond files.

## The five examples
| Book | # | Level | What it shows |
|---|---|---|---|
| Foundation | 1 | 1.5 | slow chorale: four voices, whole/half/quarter notes only, Bb and Gm |
| Foundation | 100 | 3.0 | Latin groove: syncopation, cross-stick clave, tumbao bass, Dm, F and a bright D major finish |
| Upper Book 1 | 1 | 3.0 | medium swing in Cm and Eb (flat-side emphasis), walking bass, ride and comping percussion |
| Upper Book 1 | 100 | 5.0 | odd meters: 7/8 (2+2+3), 5/4 (3+2), a concert B major finale (alto and baritone sax read it respelled in Ab) |
| Upper Book 2 | 50 | 4.0 | pop-rock anthem in Em, G and A (sharp-side emphasis), backbeat, fills, key change up a step |

All five reuse examples from the first pilot, re-levelled; ranges now come from the example's Level, not from a school year.

## Automated, and not
Same as the first pilot (see `tpt/109-band-sight-reading-pilot/NOTES.md`): one data source for score and parts, measure sums, ranges per Level, transposition re-read from the engraved pitches,
7-accidental limit with respelling, chord and voice-leading rules, clashes, playing time, percussion variety, page layout. New: mallets play independent parts, and difficulty is a Level (1.5 to 5).
Not automated: the tunes themselves (hand-written here), and any judgement of whether a tune is musical. Nobody has listened to these. See `PLAN-500.md`.

## 30 numbered parts (owner, 5 Dec: "flutes 1,2, clarinet 1,2,3, etc.")
Flute 1-2, Oboe 1-2, Bassoon 1-2, Clarinet 1-3, Bass Clarinet, Alto Sax 1-2, Tenor, Bari, Trumpet 1-3, Horn 1-2, Trombone 1-3, Euphonium BC and TC, Tuba, String Bass, four percussion. Every number of a family plays a different line
(new check "numbered parts play different lines"); roles rotate between sections (a rotated section gives the 2nd and 3rd players the tune); 3rd clarinet and 3rd trombone sit lower. Level 1.5 windows for the harmony and bass
lines are narrower so horn 2 and trombone 3 stay inside the approved ranges. Score: 30 staves on 17 x 11 in landscape at a 8.2 pt staff, 8 bars per page (4 pages per example); print on 11 x 17. 29 part PDFs, because the snare and bass drum / aux share one book.
Sizes in this pilot (5 examples): score 20 pages 0.56 MB; a part book 3 pages about 0.1 MB. Estimated for a full 100-example book: each part book about 50 pages and 2 MB, the score about 400 pages and 11 MB, about 70 MB in all.

## Covers (US Letter, for the PDFs)
`covers/<Book>/Cover.pdf` (and `.png`) plus `Score-cover.pdf` and `parts/<instrument>.pdf` for each book. One design, five colours: Foundation red, Book 1 blue, Book 2 green, Book 3 purple, Book 4 orange. The TpT listing art is separate (`cover/`).
Regenerate with `python3 tpt/_sightread/covers.py`.
