# QA: 170 Science of Sound with Music, Grade 4

Independent review (reviewer did not build it), 24 Dec 2026.

## Mechanical
- `python3 gen.py --check`: CHECK OK (95 printed answers read back from the key pages; 5 lessons 32-43 / 31-44 / 32-43 / 32-43 / 33-44 min; 36 pages; preview 4 watermarked pages with no key page; images 2000x2000).
- `python3 tools/tpt-validate.py tpt/170-science-of-sound-with-music-grade-4`: OK.
- Counts agree everywhere: 36 pages (PDF, tpt.json `pages`, UPLOAD.md, cover "36 pages", teacher notes), 5 lessons, preview 4 pages. The description's page bullets sum to 36 and the lesson page ranges in UPLOAD.md section 9 match the teacher-notes table (9-12, 13-16, 17-21, 22-25, 26-29, quiz and journal 30-32, keys 33-35, terms 36). The description's "31 to 44 minutes" matches the lesson times. The title is 75 characters. tpt.json grades, subjects, tags and files are present and valid, and the price is $8.
- No AI-disclosure line and no "handmade" or "classroom-tested" wording found.

## Visual
All 36 pages were rendered at 40 dpi and viewed in contact sheets. The cover was viewed at full size. The cover's picture is unique: USAGE.md logs hero.png only for 170. Nothing was clipped, overlapping or blank. Wave pictures, boxes and graphs sit on their grids, and the key pages show the drawn sample waves. This was a low-resolution look, so the Visual inspector still does the full-size check.

## Answer keys recomputed
- Lesson 2 amplitudes A2, B3, C1, D2. Loudest B, quietest C, equal A and D. This matches the wave pictures and the check's re-measurement.
- Lesson 3 wavelengths and counts: A 8 sq with 2 in the box, B 2 sq with 8, C 4 sq with 4, D 8 sq with 2. These agree with the 16-square box. B is highest, A and D share a pitch, D is the louder of those.
- Challenge: A3 = 220 Hz, A4 = 440 Hz, A5 = 880 Hz. The wavelengths are 343/110 = 3.1 m, 343/220 = 1.6 m, 343/440 = 0.78 m and 343/880 = 0.39 m. The key's 0.39 is correct and A2 is the longest.
- Lesson 5 loudness graph: loudest step 7, the jump from step 6 to step 7 is 3 squares, and 6 of the 8 steps are quiet.
- Quiz: Part A is 8 points and Part B is 4, so 12 in total. Bands 11-12 / 8-10 / 7 or fewer cover every score from 0 to 12 with no gaps.
- Lessons 1 and 4: dot heights, crest positions and the other keyed items are consistent with the data.

## Science and grade fit
- The unit states amplitude = height from the rest line and wavelength = crest to crest. It links bigger amplitude to louder and shorter wavelength to higher pitch.
- The "What to say" page and the unit overview say that air does not travel to the ear and that a sound wave is a pattern in the air. They also say a picture on paper is a model, not a photo of sound.
- The NGSS 4-PS4-1 performance expectation matches the official wording. The unit says linking amplitude and wavelength to loudness and pitch goes one step past the standard, and it carries the WestEd non-endorsement notice.
- Experiment claims are hedged ("if the rice does not move", the rope tip, "results vary", accept any answer a student can explain), and none is stated as a verified result.
- 343 m/s in 20 °C air is the standard value.
- Reading level and the CORE/OPTIONAL pacing suit grade 4. A substitute could teach from the scripts.

## Facts verified by WebSearch (standard mode)
| Claim in product | Result | Source |
|---|---|---|
| Haydn Symphony No. 94 "Surprise", composed 1791; the sudden loud chord is in the slow second movement | Correct. Composed 1791, premiered 23 Mar 1792 in London. The product says "composed", so it is fine. | https://en.wikipedia.org/wiki/Symphony_No._94_(Haydn) ; https://www.hollywoodbowl.com/works/symphony-no-94-surprise |
| Beethoven Piano Sonata No. 14, Op. 27 No. 2 "Moonlight", composed 1801 | Correct. Composed 1801 and published 1802. IMSLP and Mutopia list 1802, but 1801 is the better-attested composition date. | https://en.wikipedia.org/wiki/Piano_Sonatas_Nos._13_and_14_(Beethoven) ; https://imslp.org/wiki/Piano_Sonata_No.14_(Beethoven,_Ludwig_van) |
| Saint-Saëns, The Carnival of the Animals, composed 1886, published 1922; withheld by the composer except one movement ("The Swan") | Correct. Written Feb 1886; the full suite was published by Durand in 1922; only The Swan was published in his lifetime. | https://en.wikipedia.org/wiki/The_Carnival_of_the_Animals ; https://www.classicfm.com/composers/saint-saens/carnival-of-the-animals-guide |
| "The Elephant" is low and "Aviary" is high (both from The Carnival of the Animals) | Correct (double bass and flute) | same Carnival sources |
| "Moonlight" opening is quiet and steady | Correct, and the product hedges that recordings differ | Moonlight sources above |
| The composers named are Haydn, Saint-Saëns and Beethoven. The pieces are public domain. | Correct, all pre-1930. The product warns that recordings have their own copyright. | n/a |

No wrong fact was found.

## Notes (not blocking)
- UPLOAD.md section 10 has a stale "not yet checked by a QA pass" line. It is written by `gen.py`, so update it to say QA has passed.
- The Visual inspector (full-size pass) still has to run.

**Verdict: APPROVED**
