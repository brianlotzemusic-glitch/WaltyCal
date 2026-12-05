# Band sight-reading pilot: what is here, what is automated, what is not

## Contents
- `Score.pdf`: full score, 8 bars per page (4 pages per example, 24 pages): Year 1 #1, #25, #50, #75, #100 and Year 4 #100. Concert pitch, all 19 parts.
- `parts/*.pdf`: one PDF per player (18 books: the snare drum and the bass drum / aux percussion share one book, written as two voices on one staff like a school snare & bass drum book), **two examples per page** (as in the reference sight-reading book), 4 systems of 8 bars each, rehearsal marks, a bar number on every bar. Examples are numbered only ("No. 25") with a one- or two-sentence focus note; no titles. The pilot has 6 examples, so 4 pages (Year 1: 3, Year 4: 1); a full book of 100 would be 50 pages.
- `midi/` and `audio/`: General MIDI and MP3 renderings of each example (generic synthesized sounds).
- `RANGES.md`: draft written-range table per instrument per year, plus draft Year 1 and Year 4 rhythm / meter / key ladders.
- `CHECKS.md`: the automatic check report for these six examples (generated).
- `source/`: the LilyPond files the PDFs came from. `tpt/_sightread/gen.py` rebuilds everything (about 25 s); it refuses to engrave if any check fails.
- No `release` file: nothing here is queued for TpT.

## The eight examples (the printed focus note is in the part books)
| # | What it shows |
|---|---|
| Y1 No. 1 | slow chorale, four independent voices, whole/half/quarter notes only |
| Y1 No. 25 | waltz accompaniment, soft middle section in another key, tempo changes |
| Y1 No. 50 | march, 5 sections, trio with trombone/euphonium countermelody, snare and bass drum pattern |
| Y1 No. 75 | medium swing in C minor, walking-style bass, relative-major bridge |
| Y1 No. 100 | jig (6/8), hymn, maestoso in 2/2, four keys and four tempi |
| Y2 No. 60 | Latin groove (bossa/son-clave feel): tumbao bass, off-beat stabs, cross-stick clave, minor to relative major to a bright major tag |
| Y3 No. 80 | pop-rock anthem: eighth-note bass, backbeat, drum fills, chorus, key change up a step |
| Y4 No. 100 | 7/8 (2+2+3), 5/4 (3+2), concert B major finale (alto and baritone sax read it respelled in Ab, 4 flats, not G# with 8 sharps) |

## Engraver: LilyPond 2.24 (installed from apt, runs offline)
Chosen over MuseScore (GUI-first, scripting is fragile and version-dependent) and music21/Verovio (weaker layout of parts). LilyPond is plain text in, vector PDF out,
fully scriptable, free, and lets my code decide every pitch spelling and key signature per part (needed for the 7-accidental rule). Scores and parts are separate
runs from the same data, so they cannot disagree.

## Automated (checked by the code on every example)
- One source of truth: the tune and the chord plan are stored once in concert pitch; score and all 19 parts are generated from it.
- Measure sums for every part and every bar, whatever the meter; held notes that have no single note value are split and tied.
- Written ranges per instrument and year (RANGES.md); players are never given a note outside their range; low instruments are shifted by octaves automatically.
- Transposition for every part, re-verified by reading the engraved LilyPond pitches back and comparing with the source.
- Key signatures per part, 7 accidentals at most, with enharmonic respelling (shown in Crossroads).
- Chord rules: chord tones, no voice crossing, no parallel fifths or octaves within a section, third present, no doubled leading tone; the tune sits on chord tones at the beat unless flagged.
- No semitone/major-7th clashes between any two parts at chord changes unless both are chord tones.
- Playing time: every part plays at least 50% of the bars in Year 1 and never rests longer than 8 bars.
- Layout: page counts, no LilyPond warnings, nothing printed within 9 mm of a page edge (so no clipping).
- Percussion is phrase-aware, not one bar repeated: each style has several bar patterns by place in the 4-bar phrase, a fill at the end of each section, a crash at each new section, a cadence at the end; Year 1 uses eighths only, later years add sixteenths and syncopation. Check "percussion variety" fails the build if the snare or bass drum/cymbal part has fewer than 4 different bar patterns or more than 3 identical bars in a row.
- Rule-based accompaniments: waltz, march, swing, jig, 7/8 drive, chorale, rock, Latin; bass lines from chord tones; snare/bass drum/timpani patterns; breath marks for winds.

## Not automated yet (honest list)
- **The tunes.** All six melodies, their chord plans and their dynamics are hand-written for this pilot. The 400-example melody generator (rhythm and meter ladders, rotating styles,
  contrasting sections, a tune that "sings") is the main remaining work and the biggest risk to quality. The pilot shows the machinery, not yet the volume.
- Dynamic and articulation design per style is basic. Percussion fills are placed by the author, not generated.
- Ranges and ladders are my drafts and need the owner's or a band director's correction.
- No audio and no human playthrough. The checks catch notation and harmony errors, not whether a tune is interesting; someone should sight-read them.
- The `drive` style repeats chord tones in the inner voices (accents on every note), which is rhythmic but plain.
- The spec says 21 parts but lists 19 (14 winds/brass, string bass, 4 percussion). I built the 19 listed; the part table is data-driven, so adding two more is a table edit.

- **Styles after famous band repertoire**: the tunes are original and written in the manner of the genres (Sousa-style march, folk-song suite, big-band swing, Latin dance, pop-rock anthem, odd-meter contemporary band music). No melody is quoted from any existing piece, so nothing needs a licence.

- **Percussion focus notes**: the snare, bass drum/aux percussion, timpani and mallets books print their own focus note for each example (what that player is for, not how to phrase half notes). The texts are in `tpt/_sightread/perc_notes.py`.

- **Aux percussion**: the cymbal line of the bass drum voice is notated as generic aux percussion; the focus notes suggest crash or suspended cymbal, tambourine, triangle, shaker, etc. as fits the example. The conductor score still shows snare and bass drum/aux as two staves.
