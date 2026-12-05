# The Daily Read: Foundation — build notes

100 numbered examples, 32 bars each, two per page. Level 1.5 (No. 1) rising to 3.0 (No. 100).
29 part books x 50 pages + a 400-page conductor score (30 staves; snare and bass drum/aux share one book).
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
