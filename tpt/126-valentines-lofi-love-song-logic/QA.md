# QA: 126 Lo-Fi Love Song (Logic Pro seventh chords, ii-V-I and a dedication)

Sources and facts only. No verdict is recorded here.

## Music: original only
The chord charts, voicings, bass notes, drum groove, sentence starters and the worked example are original to this kit. The chords (Dm7, G7, Cmaj7, Gm7, C7, Fmaj7) and the ii-V-I are general music theory, not a copyrighted work. No song, tune, lyric or artist is named, and no recording is included or required. No tune is used, so there is no public-domain year to record.
Hero art: tpt/_art/next/valentines-lo-fi-love-song/hero.png (a heart with a cassette tape in front), copied unchanged to art/hero.png and shown cropped to its drawn area; it is not crowded or clipped, so the library fallback was not needed. The next/ folder and its INDEX line were removed and the use is logged in tpt/_art/USAGE.md.

## Theory facts printed in the kit (general music theory; to re-check against any harmony text)
| Fact | Where it appears |
| --- | --- |
| A seventh chord is root, third, fifth and seventh stacked in thirds, spelled with every second letter name | chords page, slide 5 |
| maj7 = major 3rd + minor 3rd + major 3rd = 0, 4, 7, 11 semitones; m7 = minor + major + minor = 0, 3, 7, 10; dominant 7 = major + minor + minor = 0, 4, 7, 10 | chords page, slide 6 |
| Cmaj7 = C E G B; Dm7 = D F A C; G7 = G B D F; Fmaj7 = F A C E; Gm7 = G Bb D F; C7 = C E G Bb; practice: Amaj7 A C# E G#, Em7 E G B D, A7 A C# E G, Am7 A C E G, D7 D F# A C, Gmaj7 G B D F# | chords and progression pages |
| In a major key the chord on the 1st note is maj7, on the 2nd m7 and on the 5th dominant 7 (using only the scale's notes); C major is C D E F G A B and F major is F G A Bb C D E | progression page, slide 7 |
| The 3rd and 7th of a dominant 7 chord are a tritone (6 semitones): B and F in G7, E and Bb in C7 | progression page, slide 10 |
| Voicings (MIDI, Logic labels 60 as C3): Dm7 62 65 69 72, G7 62 65 67 71, Cmaj7 60 64 67 71; Gm7 55 58 62 65, C7 55 58 60 64, Fmaj7 53 57 60 64 (key of F = key of C minus 7 semitones); at each change two notes stay and two fall, 3 semitones in all | voicing page, slides 9-10 |
| Bass roots: D 38, G 43, C 36 in C; G 43, C 36, F 41 in F | voicing page, slide 14 |
| Swing: first eighth takes s percent of the beat; 50 is straight; a triplet shuffle is about 67 percent | sound page, slide 12 |

## Numbers recomputed in gen.py --check
Beat 60/BPM, bar 240/BPM, 8-bar chorus 1920/BPM, 24 bars 5760/BPM. At 75 BPM: beat 0.8 s, bar 3.2 s, chorus 25.6 s, 24 bars 76.8 s; sections start at 0, 12.8, 38.4 and 64 s; fade over bars 23-24 from 70.4 s. Swing at 75 BPM (long, short, later than straight): 50: 0.400/0.400/0.000; 55: 0.440/0.360/0.040; 60: 0.480/0.320/0.080; 65: 0.520/0.280/0.120; 70: 0.560/0.240/0.160. Tempo table 70, 72, 75, 78, 80 BPM (bar 3.429, 3.333, 3.2, 3.077, 3.0 s; 24 bars 82.286, 80, 76.8, 73.846, 72 s). All chord spellings are built by stacked letters and compared with hand-typed spellings and a semitone count; every voicing note is a chord tone; every chord tone is in its major scale.

## Logic Pro features named (general descriptions; version-specific ones hedged "if your version has it")
Software Instrument track, Library electric piano sounds, Retro Synth and Alchemy (general mention), Chord Track in the Global Tracks, Session Players (Keyboard Player, Bass Player, Drummer) and the Drummer Editor's Swing control, Piano Roll (Pencil tool, grid/Snap, velocity), Region parameters (Quantize menu, Q-Swing slider), Step Sequencer, an EQ or filter with a low-pass or high-cut band and a synth's filter cutoff, tape/saturation effects (Distortion or Delay groups), modulation effects such as chorus, Bitcrusher, a noise-only synth sound or sampler, automation (key command A), Mixer (X), File > Bounce > Project or Section (Command-B). No plug-in preset names are given. Logic shows MIDI note 60 as C3 (stated on the pages). To confirm on a Mac.

## Standards
National Core Arts Standards, Music: MU:Cr2.1, MU:Cr3.1, MU:Pr6.1, MU:Cn10.0 (modest claim; the listing says tag only if it matches).

## Packaging notes
Title 78 characters, "Logic Pro" opens it, no seasonal word; "Valentine's Day" is a tag, in the description and on the cover. Price $8.00. 23 PDF pages + 20 slides = 43. Grades 9-12. Dedication is a printed card, no recording; written for a friend, family member, teacher, team or class, with no romantic pressure and a private-by-default rule. No AI wording anywhere.

## Independent review (Sonnet 5.5, did not build)
- `gen.py --check` CHECK OK; `tools/tpt-validate.py` OK. PDF 23 pages (cover fills page 1), deck 20 slides, all rendered and viewed; cover.png and preview-1..3 viewed at full size: no clipping, watermarks present, counts match.
- Theory recomputed by hand: Dm7 D F A C, G7 G B D F, Cmaj7 C E G B, Gm7 G Bb D F, C7 C E G Bb, Fmaj7 F A C E; qualities and third sizes right (0-3-7-10, 0-4-7-10, 0-4-7-11); ii-V-I numerals right in C and F; tritone B/F resolving F to E right. MIDI: 62 65 69 72, 62 65 67 71, 60 64 67 71 and 55 58 62 65, 55 58 60 64, 53 57 60 64 all match their chords; each change keeps 2 notes, moves 2 + 1 semitones (total 3); F set is 7 semitones below C; bass 38/43/36 and 43/36/41 are the roots. Logic's C3 = 60 convention is stated (pages 8, 12). Piano-roll charts: 4 bars x 4 beats, Cmaj7 spans bars 3-4, correct.
- Form 4+8+8+4 = 24 bars, 3.2 s bar, 76.8 s, fade from 70.4 s; swing 0.48/0.32/0.08 s; tempo table and all Try-it answers verified; rubric 5 x 5 = /25; pacing (slides 1-8, 9-14, 15-20 over 3 classes, with 2/4-period options) adds up.
- Logic features are real (Chord Track, Session Players, Drummer/Swing, Piano Roll, Q-Swing, Step Sequencer, A for automation, X mixer, Cmd-B bounce, Retro Synth/Alchemy) and version-specific ones are hedged; nothing invented.
- Dedication card: kid-safe, 1-3 sentences, first names only, optional to share, "does not have to be romantic".
- Listing: title 78 chars, no season word; tags/subjects exact in the option files; price 8.00; description matches 23 pages + 20 slides; no AI line; no tunes or lyrics.
- Git art move consistent: next/valentines-lo-fi-love-song removed, INDEX line removed, USAGE line added.
- Note (non-blocking): the stale files in my scratch folder are not part of the product.

## Re-review (after the Visual inspector's fixes; Sonnet 5.5, did not build)
- `gen.py --check` CHECK OK; `tools/tpt-validate.py` OK. PDF 23 Letter pages (cover fills p1), deck 20 slides; all pages and slides viewed at low resolution: no new overflow from the shortened "What plays" cells.
- Form map checked at 300 dpi (PDF p14), PREVIEW.pdf p4, deck slide 15 and preview-3.png: e-piano and noise bars 1-24; bass and drums only bars 5-20; chords row ii-V-I-I x6; master level full, then falls from bar 23 (70.4 s) to 76.8 s. The "FADE-OUT, bars 23-24" label sits left of and below the line start, no longer crossed. Lanes match the table (intro: e-piano and noise only, C; chorus 1 and 2: all four, C then F; outro: e-piano and noise, F, fade 23-24) and the p14 intro paragraph.
- All text grepped (pdftotext of PDF, PREVIEW and deck, deck speaker notes, UPLOAD.md, tpt.json, QA.md, teacher notes, project sheet, worked example, rubric): every statement of who plays when agrees (slide 15 notes: intro 4 bars e-piano and noise; choruses add bass and drums; outro 4 bars e-piano and noise, fade over bars 23-24; worked example, project sheet, "Easier" 16-bar option 4+8+4). Sections 4+8+8+4 = 24 bars; 75 BPM; 3.2 s bar; 76.8 s; starts 0, 12.8, 38.4, 64 s; fade from 70.4 s. No contradiction found, nothing regressed.
- Notes only: none.

**Verdict: APPROVED**
