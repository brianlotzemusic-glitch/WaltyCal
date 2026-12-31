# TpT queue (top = next). Rules: TPT-FACTORY.md

Format: `- [ ] title (grades; what's in it; price; season)`. Tick when released. `[next year]` = season missed.

## Fixes from the 15 Nov visual audit: DONE 17 Nov: the fix crew finished and handed every item to the uploader (the `reupload` markers). The Mac is replacing the files; the engineer tracks it. Dispatcher: nothing to do here.
- [x] [fix] 043 (P1 ledger-line cards 5/6/7 in the PDF do not show what their titles say) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 043
- [x] [fix] 007 (P1 Composer example bar 2 = 3 beats but caption says 4; P2 cover overlap, YES/NO cards flush to border) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 007
- [x] [fix] 026 (P1 chord table numerals: II/III/VI hold minor chords, use ii/iii/vi) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 026
- [x] [fix] 002 (P1 (verify) preview banner '4 beats in 4/4' vs worksheet; P2 cover art touching card) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 002
- [x] [fix] 011 (P1 stray ninth '(8)' cell on the C major card) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 011
- [x] [fix] 012 (P1 same stray '(8)' cell; P2 cover kicker says 'Melody Writing' not 'Bass & Melody') — defects and tiers: tpt/AUDIT-2026-11-15.md, section 012
- [x] [fix] 014 (P1 (verify) rubric line 'Student + Teacher = / 25' vs the average) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 014
- [x] [fix] 034 (P1 caption says box 8 but the page has no boxes; P2 violin bow line, cut-off text) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 034
- [x] [fix] 042 (P1 cover stems/clef dot (source already fixed 15 Nov: rebuild); P2 two dots on the snow line) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 042
- [x] [fix] 027 (P2 doubled PREVIEW watermark: reference fix for the watermark family; apply the same patch to 028, 029, 032, 035, 037) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 027
- [x] [fix] 028 (P2 doubled watermark (use 027's patch); answer-key page mostly empty) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 028
- [x] [fix] 029 (P2 doubled watermark; snowman bottom ball cut by frame; black dots on tree tips) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 029
- [x] [fix] 039 (P2 snowman cut by frame (same drawing as 029); accent marks touch stems) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 039
- [x] [fix] 032 (P2 doubled watermark; star touches frame; stray ticks) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 032
- [x] [fix] 035 (P2 doubled watermark; dots fused to candles and lines) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 035
- [x] [fix] 037 (P2 doubled watermark; cover notation off-centre; rest touches count) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 037
- [x] [fix] 009 (P2 cover trees cut by hard edges; preview-2 slides cut by footer bar) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 009
- [x] [fix] 030 (P2 preview thumbnails cut by footer band, captions missing) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 030
- [x] [fix] 004 (P2 cover acorn touches card; answer-key sheet runs under the footer) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 004
- [x] [fix] 001 (P2 spider legs cut, stray dot on cauldron) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 001
- [x] [fix] 033 (P2 preview-2 K-2 sheet text cut off by the overlapping sheet) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 033
- [x] [fix] 005 (P2 cover snowflake touches clip; dashed line crosses the label) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 005
- [x] [fix] 003 (P2 cover snowflake arm touches the card) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 003
- [x] [fix] 017 (P2 preview-2 ruler missing bar 8 and hit numbers) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 017
- [x] [fix] 015 (P2 slide order 7,9,8 vs bar; cover text too small) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 015
- [x] [fix] 018 (P2 pacing callouts overlap the footer rule) — defects and tiers: tpt/AUDIT-2026-11-15.md, section 018

## Cover fixes (owner, 17 Dec 2026)
- [x] [fix] 145 Lunar New Year Pentatonic Composing (LIVE; owner, 17 Dec 2026, on 143, 144 and 145 sharing the music stand: "Why do these three have the same picture? Does it make sense contextually?", then "Yes, queue both"): new hero = a large close-up of piano keys drawn in code, the five black keys (C# D# F# G# A#, in their correct groups of 2 and 3 between the white keys C to B) filled in the accent colour, no note names needed, with `art/lantern.png` beside them, not touching. Do the 'Fixing a live product' steps: change the art in gen.py, rebuild, gen.py --check, QA and Visual inspector on cover.png, every preview image and page 1 of both PDFs, then write `reupload`. Replace the stand EVERYWHERE it appears (cover, PDF cover, previews); change no title, price, description or worksheet. Log the new picture in `tpt/_art/USAGE.md`.
- [x] [fix] 144 Instrument Families Bingo (LIVE; owner, 17 Dec 2026, on 143, 144 and 145 sharing the music stand: "Why do these three have the same picture? Does it make sense contextually?", then "Yes, queue both"): new hero = one real Level 1 board from the product, rendered large and readable, with 5 squares in a row covered by accent-colour counters (translucent or ring-shaped so the names still read). No instrument pictures. Do the 'Fixing a live product' steps: change the art in gen.py, rebuild, gen.py --check, QA and Visual inspector on cover.png, every preview image and page 1 of both PDFs, then write `reupload`. Replace the stand EVERYWHERE it appears (cover, PDF cover, previews); change no title, price, description or worksheet. Log the new picture in `tpt/_art/USAGE.md`. 144 is a member of 146 Music Bingo Bundle: in the same fix, if 146 shows 144's old cover or ships 144's old PDF, rebuild 146's images and zip and write `reupload` there too.
- [x] [fix] 143 Middle School Music Sub Plans (LIVE; owner, 17 Dec 2026, on 143, 144 and 145 sharing the music stand: "Why do these three have the same picture? Does it make sense contextually?", then "Yes, queue both"): new hero = `art/hero-folder.png` (a folder with five blank tabs); print 1 to 5 on the tabs in code only if they read cleanly at thumbnail size. Do the 'Fixing a live product' steps: change the art in gen.py, rebuild, gen.py --check, QA and Visual inspector on cover.png, every preview image and page 1 of both PDFs, then write `reupload`. Replace the stand EVERYWHERE it appears (cover, PDF cover, previews); change no title, price, description or worksheet. Log the new picture in `tpt/_art/USAGE.md`.

## Owner priorities (owner, 12 Dec 2026, after a sales and TpT Keywords review): build these FIRST, in this order, in the Proven slot, once any "build after" date has arrived. The Season rule does not apply to this section; dates in the lines are listing deadlines.
Why (no numbers here, the repo is public): sub plans and the core Logic Pro units earn the most per sale; music bingo and free sub plans are high-demand, low-competition searches; the holiday Logic kits have not sold. Owner approved this plan in chat: "Yes, queue it".
- [x] Valentine's Music Bingo: 30 boards with rhythms and music symbols, calling cards, 2 levels, hearts drawn in code (simple shapes only), title must start "Valentine's Day Music Bingo" (grades 2–5; $4.50; February, LIVE BY 15 JAN 2027)
- [x] REBUILD 140 Valentine's Day Color by Note WITH THE HIGGSFIELD PICTURES, then reupload (owner, 13 Dec 2026, after seeing mock-ups: "Yes, use it"; his reason: "the ones that are coded by claude don't look great"). 140 is LIVE (TpT 18756743). Keep everything else about 140 (levels, keys, title, price, page plan). Replace its code-drawn pictures with the nine in `tpt/_art/valentines-color-by-note/` (README there): print each `NN-name-lines.png` as the picture; read the spaces from `NN-name.json` (made by `tools/cbn_art.py`): load each region's WKT polygon as a layer {geom, color, cuts: []} and `ink_wkt` as ink, so gen.py's region code, answer keys and --check keep working. Palette: red #D6402F, pink #F48FB1, purple #9467C9, yellow #FFD94A, blue #74B9FF. SMALL SPACES (owner, 13 Dec 2026: "For the sections that are too small, maybe just use the letter and not the note on staff"): where place() finds no room for the level's symbol, print the letter name instead (treble and bass levels: the note's letter; rhythm level: skip the letter rule only if every space fits, otherwise print the colour's key symbol name), centred at the region's polylabel, in the sheet's sans font, sized to fit, and make --check confirm every region has one symbol or letter and that the key colour matches the JSON colour. You may use a staff space of 4.6 pt (not 5.4) for these pictures. Say on the worksheet's how-to line: "Small spaces show the letter: just color them." No AI line (owner decision). QA and inspector as usual; the animals here (bear, owls, hedgehogs) are cartoon art the owner asked for, not a breach of the real-objects rule. DO NOT write the `reupload` marker until LOG.md records the owner's OK on the nine pictures (the planning session logs it); then write `reupload` with `fix: pictures` so the Mac replaces the files, cover and previews.
- [x] Valentine's Day Color by Note: rhythm, treble and bass clef, 3 levels, answer keys; pictures from simple code-drawn shapes (hearts, envelope), no AI art needed; when live, add it to the 093 Color by Note Growing Bundle (grades 2–6; $4; February, LIVE BY 15 JAN 2027)
- [x] The Daily Read Five-Book Band Sight-Reading Bundle (ZIP bundle, rules in TPT-FACTORY.md "Bundles"; owner, 12 Dec 2026: "Yes, queue it"): 111 Foundation, 122 Book 1, Book 2, 125 Book 3, 130 Book 4 (all five live, owner 12 Dec), each with its score + 30 part books zip; 500 examples; $85.00 (32% off the five at $24.99); grades 6th-12th; title starts "Band Sight-Reading Bundle". Condition: Book 2 has no `tpt/NNN-*` folder in the repo (the owner posted it outside the factory); if its files are not in the repo when you reach this line, skip it, say so in LOG.md, and go on to the next item. Do not rebuild Book 2.
- [x] FREE Music Sub Plan K-5: one no-prep, no-tech day taken from the January or February monthly bundle, K-2 and 3-5 sheets; the last page and the description point to the monthly bundles and the Year-Long bundle; title starts "Free Music Sub Plan" (grades K–5; $0 (FREE); evergreen)
- [x] Middle School Music Sub Plans Grades 6-8: 5 no-prep, no-tech days a non-music sub can run (song form, film music, music careers, world music, listening log), readings, worksheets, keys; same rules as `tpt/SUB-PLAN-BUNDLES.md`; title starts "Middle School Music Sub Plans" (grades 6–8; $8; evergreen)
- [x] Instrument Families Bingo: 30 boards with instrument NAMES and family labels (no instrument pictures unless each is checked against a looked-at reference, per the 1 Dec quality rule), calling cards, strings, woodwinds, brass, percussion (grades 1–5; $5; evergreen)
- [x] Music Bingo Bundle (ZIP bundle, rules in TPT-FACTORY.md "Bundles"): 103 106 107 + Valentine's Music Bingo + Instrument Families Bingo, GROWING (the Summer bingo joins later), 30–35% off the sum. Condition: all five members are live
- [ ] Summer and End of Year Music Bingo: 30 boards, calling cards, 2 levels, summer shapes drawn in code; when live, add to the Music Bingo Bundle (grades 2–5; $4.50; May, LIVE BY 15 APR 2027; build after 1 Mar 2027)

## Proven (slot 1; owner, 21 Dec 2026: see "What gets built" in TPT-FACTORY.md)
- [x] Band Rhythm Counting Worksheets, Level 2: write in the counts, ties, syncopation, cut time and 6/8, 20 pages, answer keys (grades 6–9; $5; evergreen); why: follow-on
- [x] Note Naming Speed Drills, Level 2: one-minute drills with ledger lines and accidentals, treble, bass and alto clef, answer keys, progress chart (grades 5–9; $4; evergreen); why: follow-on
- [x] Beginning Band Daily Bell-Ringers: 30 warm-up pages on note names, rhythm, symbols and theory, answer keys (grades 5–8; $5; evergreen); why: follow-on (band reading)
- [x] Sixteenth Note Rhythm Practice Pack: count, clap and write, 20 pages, 3 levels, keys (grades 3–6; $4.50; evergreen); why: follow-on (rhythm counting)
- [x] Ledger Lines Note Reading Worksheets: above and below the staff, treble and bass clef, 20 pages, keys (grades 5–9; $4.50; evergreen); why: follow-on (note naming)
- [x] Rest Reading Worksheets: whole, half, quarter and eighth rests, count-and-write pages, 20 pages, keys (grades 2–5; $4.25; evergreen); why: follow-on (rhythm counting)
- [x] Rhythm Reading Worksheets, Level 3: 6/8 and compound meter, mixed meter, sixteenth-note rests and ties, count-and-write pages, 20 pages, keys (grades 5–9; $5; evergreen); why: follow-on (rhythm counting)
- [x] Beginning Band Daily Bell-Ringers, Set 2: 30 more warm-up pages on intervals, scales, key signatures, accidentals and terms, keys (grades 6–9; $5; evergreen); why: follow-on (band reading)
- [!] SHELVED Time Signature Worksheets (tpt/174-time-signature-worksheets; two rescues failed, no more attempts per the manual; state on 27 Dec: music, keys, questions and the 3/4-vs-6/8 rule are all verified correct by QA and two inspectors; cover is now dusty rose #B8446C and judged distinct; stale jade raster on PDF p1 fixed; ONE trivial blocker remains that a later inspection found: on PDF p17 (answer key for worksheets 4/5/6) the exercise numbers 1-8 sit on top of the time-signature numerals (touch on 2/4, 4/4, 6/8 staves): raise the number labels or move them left of the clef; owner may un-shelve by changing this line back to '[ ]' or '[!] HELD')
- [x] Orchestra Emergency Sub Plans, Strings: 5 no-instrument lessons a non-music sub can run, string family readings, clef and rhythm worksheets, keys (grades 6–12; $7; evergreen); why: follow-on (sub-friendly practice)
- [x] Alto Clef Note Reading Worksheets for Viola: alto, treble and bass clef side by side, ledger lines, secret words, 20 pages, keys (grades 5–9; $4.50; evergreen); why: follow-on (note naming)
- [x] Sharps, Flats and Naturals Note Naming Worksheets: accidentals and enharmonics on the treble and bass staff, 20 pages, keys (grades 4–8; $4.50; evergreen); why: follow-on (note naming)
- [x] Rhythm Reading Task Cards, Level 2: 40 cards with sixteenths, syncopation and rests in 3 levels, scoot directions, record sheets, key (grades 3–6; $4.50; evergreen); RESCUED and released 28 Dec
- [x] Music Intervals Worksheets: count the steps, write the interval above and below, 2nds to octaves, 20 pages, keys (grades 6–9; $4.75; evergreen); why: follow-on (theory worksheets)
- [x] Major Scales and Key Signatures, Level 2: circle of fifths, relative minors, build the scale, fill-in pages, keys (grades 6–10; $5; evergreen); why: follow-on (theory worksheets)
- [x] Middle School Music Sub Plans Grades 6-8, Set 2: 5 no-tech days a non-music sub can run, readings, worksheets, keys (grades 6–8; $8; evergreen); RESCUED and released 31 Dec (claim now '10-Min Set-Up')
- [x] Rhythm Dictation, Levels 4–6: teacher scripts, student pages with sixteenths, syncopation, ties and 6/8, answer keys, 30 exercises (grades 4–9; $4.50; evergreen); why: follow-on (Rhythm Dictation, Levels 1–3)
- [ ] Dotted Notes and Ties Worksheets: count, add the dot, tie across the bar line, count-and-write pages, 20 pages, keys (grades 4–8; $4.50; evergreen); why: follow-on (rhythm counting, Rhythm Reading Level 3)
- [ ] Solfege Sight-Singing Worksheets: do-re-mi to full major scale on the staff, write the syllables, name the key, 20 pages, keys (grades 3–8; $4.50; evergreen); why: follow-on (note naming, choir buyers)
- [ ] Choir Daily Bell-Ringers: 30 no-prep warm-up pages on solfege, rhythm, voice parts, terms and note names, answer keys (grades 5–9; $5; evergreen); why: follow-on (Beginning Band Daily Bell-Ringers, Choir Emergency Sub Plans)
- [ ] Orchestra Daily Bell-Ringers: 30 warm-up pages on treble, alto and bass clef, string-key scales, rhythm and terms, answer keys (grades 5–9; $5; evergreen); why: follow-on (Beginning Band Daily Bell-Ringers, Orchestra Emergency Sub Plans)
- [ ] Key Signature Task Cards: 40 cards, name the major key or write the signature, sharps and flats, record sheet, scoot directions, key (grades 5–9; $4.50; evergreen); why: follow-on (Major Scales and Key Signatures Level 2, task cards)
- [ ] Triads and Chords Worksheets: build major and minor triads on the staff, spell, name and identify roots, 20 pages, keys (grades 6–10; $5; evergreen); why: follow-on (Music Intervals Worksheets, theory worksheets)
- [ ] Music Sub Plans for the Non-Music Sub, Grades 3–5, Set 2: 5 more no-prep lessons, readings, worksheets, keys, no instruments (grades 3–5; $6.50; evergreen); why: follow-on (No-Tech Music Sub Plans Grades 3–5, sub plans)
- [ ] Band Second-Semester Goal Setting and Practice Plan: semester reflection, SMART goals, weekly practice plans, 10-week tracker, parent note (grades 5–9; $4; evergreen, best in January); why: follow-on (Music Goals and Practice Tracker, Practice Log)
- [ ] Choir Semester Goals and Vocal Practice Pages: reflection, vocal and sight-singing goals, weekly practice plans, rehearsal self-check (grades 5–12; $4; evergreen, best in January); why: follow-on (Music Goals and Practice Tracker, Choir Emergency Sub Plans)

## Seasonal (slot 2; take the first line whose "build from" date has arrived)
- [ ] Music In Our Schools Month Bell-Ringers: 20 daily warm-ups about why music matters, composers and instruments (grades 3–8; $4.50; March, list in February); build from 2027-01-04; why: season
- [ ] Spring Concert Planner and Program Kit: programs, seating charts, rehearsal tracker, parent letter (not grade specific; $4.50; spring, list in February); build from 2027-01-11; why: follow-on
- [ ] Spring Concert and Festival Reflection Rubric: student self-assessment, listening to other groups, goal sheet (grades 4–12; $3.50; spring, list in February); build from 2027-01-11; why: follow-on
- [ ] March Music Madness Bracket Review Game: bracket sheets, 32 rhythm and note-name matchups, score sheet, key (grades 4–8; $4.50; March, list in February); build from 2027-01-11; why: season
- [ ] Spring Xylophone Play-Along Charts: color-coded charts for 5 public-domain spring and folk tunes, tubes, bells and xylophone (grades 1–5; $4.50; spring); build from 2027-01-18; why: follow-on and search term
- [ ] St. Patrick's Day Color by Note: rhythm, treble and bass clef, 3 levels, answer keys (grades 2–6; $4; March, list in February); build from 2027-01-20; why: season; follow-on (color by note)
- [ ] Spring Rhythm Bingo: 30 boards, calling cards, quarter, eighth, half and rest levels, no pictures needed, clap-and-say key (grades 1–4; $5; spring, list in March); build from 2027-01-18; why: season
- [ ] Spring Music Worksheets, No Prep: 20 pages on note names, rhythm, symbols and listening, answer keys (grades 2–5; $5; spring, list in March); build from 2027-01-18; why: season
- [ ] Spring Color by Note: rhythm, treble and bass clef, 3 levels, flower, rain and butterfly pictures, answer keys (grades 2–6; $4; spring, list in March); build from 2027-01-25; why: follow-on
- [ ] End-of-Year Music Review Game Show: 5 categories, 30 question cards, team score sheets, answer key (grades 3–6; $5; late May, list in April); build from 2027-03-01; why: season
- [ ] Music Memories End-of-Year Reflection Pack: student reflection pages, goal setting for next year, rubric, certificate-style award pages without art (grades 2–8; $3.50; May); build from 2027-03-15; why: season

## Test (slot 3; new formats and topics)
- [x] Science of Sound with Music, Grade 1: 5 short lessons on vibration and sound (NGSS 1-PS4-1) for a classroom teacher with no music training, hands-on tests with classroom items, listening activities with public-domain music, student pages, keys, no instruments needed (grade 1; $7; evergreen); why: test; demand seen for sound units on TpT, owner wants music lessons for classroom teachers
- [x] Science of Sound with Music, Grade 4: 5 lessons on wave patterns (NGSS 4-PS4-1), amplitude and loudness, wavelength and pitch, simple models, listening activities with public-domain music, student pages, quiz and keys, for a classroom teacher with no music training (grade 4; $8; evergreen); why: test; demand seen for sound units on TpT, owner wants music lessons for classroom teachers
- [x] Carnival of the Animals Listening Map Unit: listening maps and response pages per movement, quiz with key, public-domain music (Saint-Saëns), no animal or instrument drawings unless checked against a reference (grades 2–5; $6; evergreen); why: search term (listening map) and market research
- [x] Music Centers Rotation Kit: 6 no-prep station cards for rhythm, note names, symbols, composing and listening, recording sheets, keys (grades 2–5; $6; evergreen); why: test
- [x] Compose a Four-Bar Rhythm: composing templates in 2/4, 3/4 and 4/4, checklist, sharing rubric (grades 3–6; $4; evergreen); why: test
- [ ] Music Listening Journal, Form and Mood: 12 response pages on form, tempo, dynamics and mood for any recording (grades 4–8; $4; evergreen); why: test
- [ ] Music Theory Quizzes and Unit Assessments: 12 quizzes on notes, rhythm, scales and key signatures with answer keys (grades 5–8; $5.50; evergreen); why: test
- [ ] Transportation Color by Note: rhythm, treble and bass clef, 3 levels, trains, planes, boats and cars, answer keys (grades 2–6; $4.50; evergreen); why: test
- [ ] Music Vocabulary Flashcards and Word Wall: 60 typographic term cards, definitions, matching game, quiz with key (grades 2–6; $4.50; evergreen); why: test
- [ ] Compose a Pentatonic Melody: staff-paper composing projects on C, G and F pentatonic scales, 3 levels, rubric (grades 3–6; $4; evergreen); why: test
- [ ] Music Sub Plans, Band Rehearsal Day Packets: 6 written rehearsal-day packets (theory, listening, goal setting, practice reflection), keys (grades 6–12; $6.50; evergreen); why: test
- [ ] Bass Clef I Have, Who Has: two 24-card loop games, note names on the staff, key (grades 4–8; $3.50; evergreen); why: test
- [ ] Dinosaur Color by Note: rhythm, treble and bass clef, 3 levels, dinosaur pictures, answer keys (grades K–4; $4.50; evergreen); why: test
- [ ] Music Symbols I Have, Who Has: 24-card loop games on dynamics, tempo terms and symbols, key (grades 3–6; $3.50; evergreen); why: test
- [ ] Stained Glass Color by Note: rhythm, treble and bass clef, 3 levels, geometric stained glass panels, answer keys (grades 3–8; $4.50; evergreen); why: test
- [ ] Rhythm I Have, Who Has: Animal Edition: two 24-card loop games, quarter, eighth and rest rhythms, animal art (grades K–3; $3.50; evergreen); why: test
- [ ] Patchwork Quilt Color by Note: rhythm and note names, 3 levels, squares and triangles quilt blocks, answer keys (grades 2–6; $4.50; evergreen); why: test
- [ ] Mosaic Tile Color by Music Symbol: dynamics, tempo and symbol review, tile patterns of squares and hexagons, answer keys (grades 3–8; $4; evergreen); why: test
- [ ] Ukulele Chord Charts and Strumming Pattern Cards: C, F, G7 and Am chord diagrams, 12 strum cards, 3 public-domain song sheets, practice checklist (grades 3–8; $5; evergreen); why: test (new topic)
- [ ] Music History Timeline Posters and Reading Pages: Medieval to modern in 8 eras, public-domain composers, typographic layouts, no portraits, quiz with key (grades 5–8; $5.50; evergreen); why: test (new topic)
- [ ] Music Choice Boards and Menus: 6 choice boards for early finishers and sub days on listening, composing, theory and research, rubric (grades 3–8; $4; evergreen); why: test (new format)
- [ ] Music Interactive Notebook Foldables: 12 cut-and-fold pages on note values, clefs, dynamics and tempo, templates and keys (grades 3–6; $5; evergreen); why: test (new format)
- [ ] Beginning Conducting Patterns Lesson Pack: 2, 3 and 4 beat patterns, diagrams drawn in code, practice sheets, student conductor rubric (grades 5–9; $4.50; evergreen); why: test (new topic)
- [ ] World Music Listening Maps: 6 listening pages on drums, scales and rhythm in music from around the world, sourced facts in QA.md, quiz with key (grades 3–6; $5; evergreen); why: test (new topic)

## Parked (do not build)
- Instrument Posters: 20 orchestra and band instrument posters in original line art, range and family labels, student reference sheet (grades 2–8; $5.50; evergreen); PARKED: a similar product was removed for poor instrument drawings; do not build without the owner approving the pictures first

## Classroom (already built)
- [x] [fix] 042 Winter Music Escape Room (LIVE): the cover art's two quarter notes were drawn wrong (stems floating a note-width to the right of the heads, one note on the middle line with its stem up, a snow dot on the clef). Source already fixed in tpt/042-winter-music-escape-room/gen.py (new stem_up() helper, notes moved below the middle line, dot moved). Do the 'Fixing a live product' steps: rebuild with python3 gen.py, gen.py --check, QA at full size on cover.png, the 4-page preview PDF and page 1 of the PDF (all contain the globe), then write the reupload marker. Owner reported it 15 Nov 2026.
- [x] Christmas Color by Note: rhythm, treble and bass clef, 3 levels, Christmas pictures, answer keys (grades 2–6; same format as 029; $4; Christmas)
- [x] Thanksgiving Music Sub Plan: 3 no-prep lessons, turkey rhythm reading, gratitude lyric-writing page, listening response sheet (K–5; $4; Thanksgiving)
- [x] Nutcracker Listening Unit: story summary, 6 movement listening maps and response pages, instrument spotting, quiz with key; Tchaikovsky 1892 (grades 2–6; $6; December)
- [x] Hanukkah Color by Note: rhythm, treble and bass clef, menorah, dreidel and star pictures, answer keys (grades 2–6; $3.50; Hanukkah, early December)
- [x] Beginning Band Rhythm Counting Worksheets: write in the counts, 20 pages from quarter notes to dotted rhythms and 6/8, answer keys (grades 5–8; $5; evergreen)
- [x] December Music Bell-Ringers: 20 no-prep daily warm-up pages, rhythm, note names, symbols, non-denominational, answer keys (grades 3–6; $4.50; December)
- [x] Winter Color by Music Symbol: colour by dynamics, tempo terms and symbols, 3 levels, answer keys (grades 2–5; $4; winter)
- [x] Band and Orchestra Emergency Sub Plans: 5 no-instrument lessons a non-music sub can run, readings, worksheets, keys (grades 6–12; $7; evergreen)
- [x] Winter Music Escape Room: print-and-go, 5 puzzles on note names, rhythms and symbols, teacher guide, answer key (grades 3–6; $5.50; winter)
- [x] Holiday Boomwhacker and Bells Play-Alongs: colour-coded note charts for 5 public-domain carols (Jingle Bells 1857, Deck the Halls, Up on the Housetop 1864, Jolly Old Saint Nicholas, We Wish You a Merry Christmas) (grades 1–5; $4.50; Christmas)
- [x] Winter Concert Reflection and Self-Assessment: student reflection pages, rubric, goal sheet, for band, choir and orchestra (grades 4–12; $3.50; December)
- [x] Note Naming Speed Drills: one-minute drills for treble, bass and alto clef, 30 pages, answer keys, progress chart (grades 3–8; $4; evergreen)
- [x] Winter Rhythm Math: add and compare note values, snow-themed, 3 levels, answer keys (grades 2–5; $3.50; winter)
- [x] Solfege Snowball Melody Cards: sol-mi-la-do-re pentatonic patterns to read and sing, build-a-melody mats, original patterns (grades 2–4; $4; winter)
- [x] Roll and Compose, Winter: dice composing for rhythm and melody, 3 levels, staff paper, sharing rubric (grades 2–5; $4; winter)
- [x] Practice Log and Practice Bingo: weekly logs, 30-day tracker, 4 bingo boards, parent note, instrument-neutral (grades 4–8; $3; evergreen)
- [x] Holiday Music Word Puzzles: 6 word searches and 4 crosswords, instruments, symbols and winter music words, answer keys (grades 3–6; $3.50; December)
- [x] Winter Recorder Songbook, B-A-G: 8 tunes (public-domain and original), fingering charts, practice checklist (grades 3–5; $4; winter)
- [x] Holiday Rhythm "I Have, Who Has": two 24-card loop games, level 1 quarter/eighth, level 2 sixteenths, holiday art (grades 2–5; $3.50; December)
- [x] Concert Etiquette Lesson and Posters: mini-lesson, 6 posters, audience and performer checklists, exit ticket (grades 3–8; $4; evergreen)
- [x] Winter Bucket Drumming: 6 original grooves, play-along charts, notation key, layering activity (grades 3–8; $4.50; winter)
- [x] Winter Note Speller: spell-the-word worksheets in treble and bass clef, winter riddles, answer keys (grades 3–6; $3.50; winter)
- [x] Winter Holidays Around the World, Music Edition: short readings and listening response pages for Christmas, Hanukkah, Kwanzaa, Las Posadas, Lunar New Year; facts sourced in QA.md (grades 3–6; $5; December)
- [x] Tempo and Dynamics Anchor Charts: 12 posters plus student reference sheet and quiz with key (grades 2–8; $4; evergreen)
- [x] Music Symbols Scavenger Hunt, Winter: find-and-colour symbols, tempo and dynamics review, answer keys (grades 3–5; $3.50; winter)
- [x] Beat vs Rhythm Winter Movement Cards: 24 steady-beat movement cards plus rhythm echo strips (K–2; $3.50; winter)
- [x] FREE Winter Rhythm Warm-Ups: 5 pages, with a "see the full sets" page linking the paid winter items ($0; follower magnet; December)
- [x] Rhythm Dictation, Levels 1–3: teacher scripts, student pages, answer keys, 30 exercises (grades 3–8; $4; evergreen)
- [x] Key Signature and Scale Worksheets for Band: by instrument transposition (C, B-flat, E-flat, F), concert pitch chart, answer keys (grades 6–12; $5; evergreen)
- [x] New Year Music Goals and Practice Tracker: reflection pages, goal setting, 30-day logs, instrument-neutral (grades 5–8; $3.50; January)
- [x] Music Production Vocabulary Posters and Word Wall: DAW-neutral terms (EQ, compression, loop, MIDI, BPM…), quiz with key (grades 9–12; $5; evergreen)
- [x] Listening Journal and Listening Glyphs: 10 reusable response pages, 4 glyphs, vocabulary bank (grades 2–8; $3.50; evergreen)
- [x] Black History Month Musician Biographies: 8 one-page readings with questions and keys (Joplin, Ellington, Price, Still, Fitzgerald, Armstrong, Anderson, Coltrane); facts sourced in QA.md; typographic layouts, no portraits (grades 4–8; $5; February, list in January)
- [x] No-Tech Music Sub Plan, How a Song Gets Made: reading plus worksheets on production and audio careers (grades 6–8; $5; evergreen)
- [x] Instrument Families Posters and Orchestra Lineup Colouring, original line art (grades 2–6; $5; evergreen)
- [x] Lunar New Year Pentatonic Composing: compose on the black-key pentatonic scale, 3 levels, sharing rubric (grades 3–6; $4; late January)
- [x] Animal Color by Note: rhythm, treble and bass clef, 3 levels, safari and farm animal pictures, answer keys (grades 2–6; $4.50; evergreen)
- [x] Space Color by Note: rhythm, treble and bass clef, 3 levels, planets, rocket and astronaut pictures, answer keys (grades 2–6; $4.50; evergreen)
- [x] Ocean Color by Note: rhythm, treble and bass clef, 3 levels, fish, whale, turtle and octopus pictures, answer keys (grades 2–6; $4.50; evergreen)
- [x] Sports Color by Note: rhythm, treble and bass clef, 3 levels, ball and trophy pictures, answer keys (grades 2–6; $4.50; evergreen)
- [x] Food Color by Note: rhythm, treble and bass clef, 3 levels, pizza, ice cream and fruit pictures, answer keys (grades 2–6; $4.50; evergreen)
- [x] Music Note Bingo, Treble and Bass Clef: 30 boards, calling cards, 2 levels, whole-class game (grades 3–6; $5.25; evergreen)
- [x] Music Symbols and Terms Bingo (106, rescued and released 4 Dec 2026)
- [x] Rhythm Bingo, Quarter, Eighth and Half Notes: 30 boards, calling cards, clap-and-say key (grades K–3; $4.50; evergreen)
- [x] Music Jeopardy-Style Review Game: printable game board, 5 categories, 25 question cards, score sheets (grades 3–6; $5; evergreen)
- [x] Rhythm Reading Worksheets, Level 1: quarter, eighth and half notes, clap, tap and write the counts, 20 pages, keys (grades 1–3; $4.50; evergreen)
- [x] Rhythm Reading Worksheets, Level 2: sixteenths, dotted notes and syncopation, count-and-write pages, 20 pages, keys (grades 3–6; $4.50; evergreen)
- [x] Treble Clef Note Reading Worksheets: lines and spaces, write the note names, mnemonics, 25 pages, keys (grades 2–5; $4.50; evergreen)
- [x] Bass Clef Note Reading Worksheets: lines and spaces, write the note names, mnemonics, 25 pages, keys (grades 3–8; $4.50; evergreen)
- [x] Missing Beats Worksheets: fill in the missing note or rest to complete each measure, 2/4, 3/4 and 4/4, keys (grades 3–6; $4; evergreen)
- [x] Music Theory Practice Set: intervals, scales, key signatures and time signatures, 30 pages with keys (grades 5–8; $5.50; evergreen)
- [x] Composer Posters: 12 classroom posters on public-domain composers, dates, facts sourced in QA.md, typographic layouts, no portraits (grades 3–8; $5; evergreen)
- [x] Elements of Music Posters and Anchor Charts: beat, rhythm, melody, harmony, form, timbre, dynamics, tempo, with quiz and key (grades 2–6; $4.50; evergreen)
- [x] Music Rules and Classroom Management Posters: 12 posters, behaviour expectations, procedures, attention signals (K–6; $3.50; evergreen)
- [x] No-Tech Music Sub Plans for the Non-Music Sub, Grades 3–5: 5 no-prep lessons, readings, worksheets, keys (grades 3–5; $6.50; evergreen)
- [x] Choir Emergency Sub Plans: 5 no-singing lessons a non-music sub can run, voice-part readings, worksheets, keys (grades 5–12; $6.50; evergreen)
- [x] Music Bell-Ringers, Note Names and Rhythm: 30 no-prep daily warm-up pages, answer keys (grades 3–8; $5; evergreen)
- [x] Music Task Cards, Rhythm Reading: 48 task cards, count and clap, record sheet, answer key (grades 2–5; $4.50; evergreen)
- [x] Bass Clef Note Name Task Cards: 48 cards, record sheet, answer key, scoot game directions (grades 4–8; $4.50; evergreen)
- [x] Music Exit Tickets: 40 quick check pages on rhythm, notes, symbols and listening, keys (grades 2–8; $4; evergreen)
- [x] Listening Journal, Instrument Spotting: 12 response pages for any recording, instrument checklist, mood words, compare-and-contrast (grades 2–6; $4; evergreen)
- [x] Music Sub Plans for the Non-Music Sub, Grades 1–2: 5 no-prep lessons, listening and rhythm worksheets, keys, no instruments needed (grades 1–2; $6.50; evergreen)
- [x] Music Sub Plans, Grades K–5, Emergency Folder: 3 flexible plans, seating-chart and routines pages, sub notes, exit tickets, keys (grades K–5; $6; evergreen)
- [x] Music Sub Plans for Middle School, Rhythm and Notation Edition: 5 no-tech days of reading and writing rhythms, keys (grades 6–8; $7; evergreen)
- [x] Geometric Mandala Color by Note: rhythm, treble and bass clef, 3 levels, circles, triangles and diamond patterns, answer keys (grades 3–8; $4.50; evergreen)
- [x] Rhythm I Have, Who Has: Quarter, Eighth and Rest, Plain Edition: two 24-card loop games, clap-and-say key (grades K–3; $3.50; evergreen)
- [x] Note Names I Have, Who Has, Treble Clef: two 24-card loop games, lines and spaces, key (grades 3–6; $3.50; evergreen)
- [x] Time Signature Task Cards: 40 cards, count the beats, add the bar line, pick the time signature, record sheet, key (grades 4–8; $4.50; evergreen)
- [x] Treble Clef Note Name Task Cards: 48 cards, record sheet, answer key, scoot game directions (grades 2–5; $4.50; evergreen)
- [x] Dynamics and Tempo Task Cards: 40 cards, matching terms to meanings and Italian terms, record sheet, key (grades 3–7; $4.25; evergreen)

## Holiday Logic kits (1 a day; high school; original Hudson Beat projects; see "Holiday Logic kits" in TPT-FACTORY.md)
PAUSED (owner, 12 Dec 2026): build NO more holiday Logic kits; they have not sold. Art routine: make no art for these lines. The daily Logic slot now goes to "Free music software projects" (next section). Leave the unchecked lines below unbuilt.
- [x] Carol Flip: remix a public-domain carol in any genre; melodies given as piano-roll note charts (Jingle Bells, Deck the Halls, Silent Night). First kit: add the ORIGINAL mode to dmp2.py ($9; winter)
- [x] Lo-Fi Holiday Beat: lo-fi hip-hop version of a public-domain carol; swing, tape and bitcrush effects, vinyl noise ($8; winter)
- [x] Trap Nutcracker: flip two Tchaikovsky themes (Sugar Plum Fairy, Trepak; 1892) with 808s and hi-hat rolls; note charts given ($9; December)
- [x] Winter Soundscape: design a snowstorm from scratch with Alchemy and automation, no melody required ($8; winter)
- [x] Holiday Commercial Jingle: 30-second jingle for an invented product, from a client brief, with voice-over ($8; winter)
- [x] 8-Bit Holiday: chiptune arrangement of a public-domain carol with square and triangle waves and arpeggios ($8; winter)
- [x] Sleigh Bell Groove: holiday percussion programming in Drum Machine Designer and Step Sequencer, straight versus swing ($7; winter)
- [x] Snow Day Film Score: score a 20-second winter scene the student films or storyboards; hit points and mood ($9; winter)
- [x] Eight Nights, Eight Layers: a Hanukkah-themed arrangement that adds one track per section; optional Maoz Tzur melody (traditional) ($8; Hanukkah)
- [x] New Year's Countdown: build-up and drop with risers, snare rolls, filter sweeps and a 10-second countdown ($8; late December)
- [x] Auld Lang Syne Reharmonized: new chords under a public-domain melody in pop, ballad or EDM style ($8; late December)
- [x] Holiday Mashup: match the tempo and key of two public-domain carols with Smart Tempo and Flex ($9; winter)
- [x] Holiday Radio Ident: voice, music bed and sound effects; recording, EQ, compression and ducking ($8; winter)
- [x] Winter Vocal Chop: record one hummed phrase and chop it into a hook in Quick Sampler ($8; winter)
- [x] Bell Ostinato Lab: build a piece from the four-note 1916 Leontovych motif; layering, dynamics, automation; melody only, no lyrics ($8; winter)
- [x] Gift Wrap Foley Beat: a found-sound beat from wrapping paper, tape, boxes and bells ($8; winter)
- [x] Silent Night Ambient: slow ambient rework with pads, reverb and sidechain; melody 1818 ($8; winter)
- [x] Holiday House Remix: a 128 BPM four-on-the-floor version of a public-domain carol with sidechain ($8; winter)
- [x] Write a Holiday Song: an original 32-bar AABA tune; form, chords and melody ($9; winter)
- [x] Kwanzaa Celebration Groove: layered hand-drum polyrhythms in Step Sequencer; cultural notes sourced in QA.md ($8; late December)
- [x] New Year, New Sound: design 3 synth patches from an initialised preset ($8; January)
- [x] Voices of Change: spoken word over a music bed, using the student's own words or a public-domain text (not Dr. King's speeches, which are copyrighted) ($8; MLK Day, list early January)
- [x] 12-Bar Blues in Logic Pro: a Black History Month genre study; form, shuffle feel, call and response ($9; February, list in January)
- [x] Valentine's Lo-Fi Love Song: seventh chords and a ii–V–I, with a short written dedication ($8; February, list in January)
- [x] Heartbeat: a Valentine's piece built on a heartbeat kick with tempo and automation changes ($8; February)
- [ ] Lunar New Year Pentatonic Beat: pentatonic melody writing over a modern beat ($8; late January)
- [ ] Second Line Groove: Mardi Gras parade rhythms, syncopated snare and bass drum programming ($8; February)
- [ ] Jig in 6/8: a St. Patrick's Day study in compound metre programming ($8; March, list in February)

## Weekly Logic Pro units (owner, 13 Dec 2026: one music tech product a week, alternating with "Free music software projects"; evergreen, not holiday; same rules as the core units that sell (008, 010, 015, 017, 025): real Logic Pro features only, sources in QA.md, grades 9–12, $8)
- [x] Video Game Music in Logic Pro: compose a looping level theme and a short victory cue; loop points, tempo, layering, Session Players (grades 9–12; $8; evergreen)
- [x] Mixing Basics in Logic Pro: balance, panning, Channel EQ, Compressor, ChromaVerb on a song the student made earlier; listening checklist, before/after bounce (grades 9–12; $8; evergreen)
- [ ] Podcast Intro and Sound Design in Logic Pro: record voice, build a 20-second intro with loops and effects, Quick Sampler hits, loudness check (grades 9–12; $8; evergreen)
- [ ] Songwriting with Session Players in Logic Pro: chord progression to full arrangement with Session Players (drums, bass, keyboard), verse/chorus contrast (grades 9–12; $8; evergreen)

## Free music software projects (owner, 12 Dec 2026; since 13 Dec one every OTHER week, alternating with "Weekly Logic Pro units"; in queue order)
Ports of the core units that sell, for software schools can use for free. Name the software only as a compatibility word (no logos, no screenshots of the app, no claim of endorsement); every step must be a real, current feature of that app: check its help pages and write the sources in QA.md, as with Logic kits. Same structure as the DMP units (teacher plan, student steps, rubric, reflection, reference page, intro deck).
- [x] Beat From Nothing in BandLab: drum programming unit, port of 008 (grades 7–12; $8; evergreen)
- [x] Song Structure in BandLab: pop song form unit, port of 010 (grades 7–12; $8; evergreen)
- [x] Film Scoring in BandLab: music for visual media project, port of 017 (grades 8–12; $8; evergreen)
- [ ] Sample Flipping in BandLab: sampler project, port of 015 (grades 9–12; $8; evergreen)
- [ ] Royalty Free Music in BandLab: compose to a creative brief, port of 025 (grades 8–12; $8; evergreen)
- [ ] Chrome Music Lab Song Maker Composing Projects: 6 short composing tasks (pentatonic, rhythm, ostinato, ABA form, chords, film cue), student steps, rubric, reflection; works on Chromebooks (grades 3–8; $5; evergreen)
- [ ] Chrome Music Lab Rhythm and Melody Activities: 10 station cards, exit tickets, rubric (grades 2–6; $4.50; evergreen)
- [ ] BandLab Music Production Bundle (ZIP bundle, rules in "Bundles"): the five BandLab units, 30–35% off the sum. Condition: all five are live

## Monthly Sub Plan Bundles: THE TOP PRIORITY (owner, 23 Nov 2026). Build these first, in this order. Spec: tpt/SUB-PLAN-BUNDLES.md. The Season rule does not apply to them
- [x] December Music Sub Plans K-5 (monthly sub plan bundle): Winter holidays around the world; 8 no-prep, no-tech days, K-2 and 3-5 sheets; spec `tpt/SUB-PLAN-BUNDLES.md`; $15.00; live by 1 Dec 2026
- [x] 2. Winter and Holiday Music Mega Bundle (build second, before the January bundle) (elementary): 23 resources: 003 005 006 034 038 042 044 046 047 050 051 052 055 056 059 060 064 066 069 and the winter sets 029 032 035 039 (not the free 072, not Logic kits). About 35% under the sum of their prices, rounded to .00 or .50 (sum about $100). Condition met. LIVE BY 1 DEC 2026.
- [x] January Music Sub Plans K-5 (monthly sub plan bundle): New Year goals, winter, MLK Day facts; 8 no-prep, no-tech days, K-2 and 3-5 sheets; spec `tpt/SUB-PLAN-BUNDLES.md`; $15.00; live by 1 Jan 2027
- [x] February Music Sub Plans K-5 (monthly sub plan bundle): Black History Month musicians, Valentine's, Lunar New Year; 8 no-prep, no-tech days, K-2 and 3-5 sheets; spec `tpt/SUB-PLAN-BUNDLES.md`; $15.00; live by 15 Jan 2027
- [x] March Music Sub Plans K-5 (monthly sub plan bundle): Music In Our Schools Month, Women's History Month, St. Patrick's, spring; 8 no-prep, no-tech days, K-2 and 3-5 sheets; spec `tpt/SUB-PLAN-BUNDLES.md`; $15.00; live by 15 Feb 2027
- [x] April Music Sub Plans K-5 (monthly sub plan bundle): Jazz Appreciation Month, Poetry Month, Earth Day, spring; 8 no-prep, no-tech days, K-2 and 3-5 sheets; spec `tpt/SUB-PLAN-BUNDLES.md`; $15.00; live by 15 Mar 2027
- [x] May Music Sub Plans K-5 (monthly sub plan bundle): AAPI Heritage Month, Mother's Day, Memorial Day, end of year; 8 no-prep, no-tech days, K-2 and 3-5 sheets; spec `tpt/SUB-PLAN-BUNDLES.md`; $15.00; live by 15 Apr 2027
- [x] June Music Sub Plans K-5 (monthly sub plan bundle): Juneteenth, summer, Father's Day, end of school; 8 no-prep, no-tech days, K-2 and 3-5 sheets; spec `tpt/SUB-PLAN-BUNDLES.md`; $15.00; live by 15 May 2027
- [x] September Music Sub Plans K-5 (monthly sub plan bundle): Hispanic Heritage Month, Labor Day, fall begins; 8 no-prep, no-tech days, K-2 and 3-5 sheets; spec `tpt/SUB-PLAN-BUNDLES.md`; $15.00; live by 15 Jul 2027
- [x] October Music Sub Plans K-5 (monthly sub plan bundle): Halloween, Day of the Dead, fall harvest; 8 no-prep, no-tech days, K-2 and 3-5 sheets; spec `tpt/SUB-PLAN-BUNDLES.md`; $15.00; live by 15 Aug 2027
- [x] November Music Sub Plans K-5 (monthly sub plan bundle): Veterans Day, Thanksgiving, Native American Heritage Month; 8 no-prep, no-tech days, K-2 and 3-5 sheets; spec `tpt/SUB-PLAN-BUNDLES.md`; $15.00; live by 15 Sep 2027
- [x] August Music Sub Plans K-5 (monthly sub plan bundle): Back to school; 8 no-prep, no-tech days, K-2 and 3-5 sheets; spec `tpt/SUB-PLAN-BUNDLES.md`; $15.00; live by 15 Jun 2027
- [x] July Music Sub Plans K-5 (monthly sub plan bundle): Summer, Independence Day; 8 no-prep, no-tech days, K-2 and 3-5 sheets; spec `tpt/SUB-PLAN-BUNDLES.md`; $15.00; live by 15 May 2027
- [x] Year-Long Music Sub Plans Bundle: all 12 monthly bundles (96 days), ZIP, $149 (owner's price; sum $180). Condition: all 12 monthly bundles are built; spec `tpt/SUB-PLAN-BUNDLES.md`

## Bundles (after the Monthly Sub Plan Bundles section is done; one per shift, in this order) (owner approved 23 Nov 2026; rules in TPT-FACTORY.md "Bundles"; each takes a classroom slot)
- [x] 1. Color by Note Growing Bundle: 001 027 029 032 035 039 (6 paid sets, not the free sampler 028), 35% off the sum (about $15 today). GROWING: the description says the price rises with every new set (Valentine's, St. Patrick's and later ones) and that buyers keep every future set at today's price. Condition met.
- [x] 2. DMP2 Projects Bundle: kits 014 to 026 (13 kits, sum about $136) in one ZIP, 35% off (about $88). Condition met (030 is live).
- [x] 3. Holiday Logic Pro Project Pack, Volume 1: the first 8 winter Logic kits (031 036 040 045 048 053 057 are live; build when the 8th holiday Logic kit is live), about 30-35% off. Condition: 8 holiday Logic kits have `uploaded`.
- [x] 4. Holiday Logic Pro Project Mega Pack: all holiday Logic kits (16 or more), about 35% off. Condition: 16 holiday Logic kits have `uploaded`

## Band Sight-Reading Books (owner order, 4 Dec 2026, revised to FIVE books 5 Dec; spec `tpt/SIGHTREADING-BOOKS.md`)
Not for the shift dispatcher: the engineer session builds the engraving pipeline and the pilots, the owner approves, then the books are generated in batches. Do not start these items from a shift.
- [x] REVISED PILOT: Foundation #1 and #100, Upper Book 1 #1 (Level 3) and #100 (Level 5), one Upper example at Level 4 (score + all 30 parts)
- [x] Foundation: Band Sight-Reading Foundation, 100 full-band examples (Level 1.5 to 3), for the low freshman group
- [x] Book 1: Upper Ensemble (Level 3 to 5), flat-side emphasis
- [x] Book 2: Upper Ensemble (Level 3 to 5), sharp-side emphasis
- [x] Book 3: Upper Ensemble (Level 3 to 5), minor and modal emphasis
- [x] Book 4: Upper Ensemble (Level 3 to 5), modulation and enharmonic emphasis
- [ ] ENGINEER: commit The Daily Read: Book 2 (already live; no release marker) as a `tpt/NNN-band-sight-reading-book-2/` folder laid out like 125, so the five-book bundle can be built (owner, 12 Dec 2026, on who has the files: "Engineer has them").
- [x] Five-Book Band Sight-Reading Bundle: moved to "Owner priorities" (owner, 12 Dec 2026: "Yes, queue it").
