# The Daily Read: Foundation — build notes

100 numbered examples, 32 bars each, two per page. Level 1.5 (No. 1) rising to 3.0 (No. 100).
30 part books x 50 pages (+ a cover page each) and a 400-page conductor score. Snare drum and bass drum share one book ("Snare Drum & Bass Drum"); Auxiliary Percussion is its own book and its own staff in the score.
Ten steps of ten examples; each step adds features (keys, meters, textures, forms) per the approved range table.
Forms: one motive developed across 32 bars; chaconne (8-bar ground bass x4) and round (second entry after 4 bars) at fixed positions; some examples modulate in phrase B or change meter.

## Checked automatically
Measure sums, ranges at each level, transposition re-read from engraved pitches, harmony/voice-leading, melody on chord tones at strong beats, playing time (no rest over 8 bars), percussion variety, different lines in numbered parts, page layout (no LilyPond warnings, margins).

## Limits
- Nobody has listened. MIDI/MP3 are rough GM renderings; judge the writing by ear before printing.
- Example 61 uses a single key (modulation could not fit the ranges).
- `audio-samples/` holds only examples 1, 25, 50, 75, 100; full MIDI for all 100 is in `midi/`.
- Melodies are original; other scores were used for forms and textures only.
- Not built: call-and-response/imitation inside phrases, passing tones in counter-melodies.

## Covers
Title "The Daily Read" (subtitle "Band Sight-Reading"); cover page is page 1 of every part book (51 pages) and of the score (401). Covers for all five books are in `../covers-daily-read/`; `_sightread/add_covers.py` prepends them after `gen.py` (gen.py rebuilds PDFs without covers and expects 50 pages).

## Percussion
- Drum parts are rebuilt per example (`_sightread/drums.py`): snare and bass drum draw their bar patterns from banks per four-bar phrase, so every example has a different snare line (100 distinct of 100).
- Rudiments by level: buzz roll (from 1.5), flam (1.8), 5-stroke roll and drag (2.1), flam tap (2.4), paradiddle (2.6), 7-stroke roll (2.7), 9-stroke roll (2.9). Each example features the newest ones plus older ones; the first use in an example is labelled above the staff, and the focus note names only what is actually written.
- Auxiliary Percussion plays crash cymbals, suspended cymbal, triangle, tambourine, shaker or wood block (the instrument is named above the first note and wherever it changes).
- Wind, timpani and mallet parts are note-for-note unchanged from the version you approved.
- Still to listen to: nobody has heard the drum or aux parts; the MIDI renders them with General MIDI drum sounds only.

## Snare drum & bass drum notation (reviewed against published band percussion)
- Snare on the third space with stems up, bass drum on the bottom space with stems down, both on one five-line staff, as in published band method books; "S.D." and "B.D." are named at the start.
- Rests are written in both voices and sit inside the staff (snare rests high, bass drum rests low); a rest never straddles the middle of a bar and half rests sit only on beats 1 and 3 (beat 1 in 3/4).
- Rudiments carry stickings (R/L; small letters for grace notes) instead of printed names; flams and drags are slashed grace notes without slurs; rolls are three-slash stem tremolos.
- Drums carry no staccato or tenuto marks, the bass drum no accents; only the snare and aux accents remain.
- Dynamics sit below the staff, clear of the bass drum stems.
- Not done: multi-bar rests ("8") are not used. LilyPond 2.24 stretched whole systems whenever a rehearsal mark sat on or beside a skipped run of bars, so empty bars are written as single whole rests with their bar numbers.

## Swing (written like a drum-set part, after the Simpsons drum part)
- "Swing! (two eighths = quarter-eighth triplet)" marking at the start of a swing section; the notes are written straight, as in a drum-set chart.
- Snare: backbeat on 2 and 4; fills at the end of phrases are written in triplets. Bass drum: feathered quarter notes on every beat.
- Ride cymbal pattern (quarter, then a pair on 2, quarter, then a pair on 4) is in the Auxiliary Percussion book; the crash that replaces it on a downbeat is marked Cr.

## Rest collision check (snare and bass drum book)
`_sightread/check_rest_collisions.py` engraves every example and asks LilyPond for the exact outline of every rest, note head and stem, then reports any rest that touches or comes within 0.15 staff-spaces of one (0.4 also passes). Bass-drum-voice rests now sit below the staff, so they can no longer touch the snare hits above them. Result for all 100 examples: 0 collisions.

When one voice (snare or bass drum) is silent for a whole bar, its rest is omitted; only a bar where both are silent shows a bar rest.

Bass drum hits on beat 1 (or 3) followed by silent beats are written as half, dotted-half or whole notes instead of a quarter plus quarter rests (snare hits keep quarter notes and rests, because a long snare note would read as a roll).

In the snare/bass drum book the dynamics, hairpins and text sit in a voice of their own, written below the first hit of the bar whichever drum plays it, so one dynamic serves both instruments.

Flams are slashed grace notes slurred to the main note and drags are two small slurred grace notes, both with the slur below the heads as in published band method books; the slur is kept shallow and the bass-drum rests sit far enough below it that nothing touches (the collision checker covers slurs too). Rolls are three-slash tremolos on the note; nothing in the drum books needs a tie (no roll or hit crosses a barline).
