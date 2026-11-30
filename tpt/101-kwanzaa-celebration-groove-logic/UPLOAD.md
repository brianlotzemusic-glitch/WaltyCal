# UPLOAD: Layered Drum Groove, original Logic Pro project (TpT 101)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`. This file is written by `gen.py`; edit the text there. The same SOURCES section is also written to `SOURCES.md`.

**Files to attach**
- Resource (digital download): `layered-drum-groove.zip`. It holds three files in a folder "Layered Drum Groove - Hudson Beat":
  - `layered-drum-groove.pdf`: the teacher and student resource, 28 pages, US Letter portrait.
  - `layered-drum-groove-intro-deck.pptx`: the teacher-presented intro deck, 20 slides (16:9), speaker notes and a Class badge on every slide (the three-classes slide carries "Classes 1-3").
  - `layered-drum-groove-intro-deck.pdf`: a PDF copy of the deck, 20 pages.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `layered-drum-groove-PREVIEW.pdf`, 4 watermarked pages.

TpT takes one product file, so the PDF, the .pptx and the deck PDF go up together as the ZIP (`files.product` in tpt.json; `zip_contents` lists what is inside). **No audio, video, lyrics, notation, recordings, presets, screenshots, student work or Logic sessions are in the ZIP.**

**Page count, adding up to the PDF:** 1 cover + 10 teacher + 16 student + 1 terms page = 28 pages; plus 20 slides = 48 for TpT's "Number of pages or slides".

## 1. Title

```
Logic Pro Layered Drum Groove | Polyrhythm, Step Sequencer | High School
```
(72 characters; the limit is 80.) The title leaves out Kwanzaa, holiday, winter and December words because TpT's Seasonal Titles notice blocks holiday-named titles (see 027); the plain search phrases are "Layered Drum Groove", "Polyrhythm" and "Step Sequencer". "Logic Pro" is in the first 30 characters as a compatibility word.

## 2. Description

```
Layered hand-drum polyrhythm project for high school music technology: students build a layered groove in Logic Pro from five layers of hand drum, bell and shaker whose loops are 16, 12, 8, 16 and 16 steps long, and use the least common multiple to find the cycle after which every loop starts together again: 48 steps, which is 8 seconds at 90 BPM. They work out the timing with simple arithmetic, draw each loop on a step grid (use the Step Sequencer or Drum Machine Designer, if your version has them), count the hits each layer plays and the steps where layers land together, split two layers into a call and an answer (call and response), choose a sound and a pan for each layer, and arrange 8 cycles, adding one layer at a time. Math runs through every step: one 16th-note step at 90 BPM = 15 ÷ 90 = 0.1666… seconds = 166.67 ms, one beat = 60 ÷ 90 = 0.6666… seconds, one cycle of 48 steps = 720 ÷ BPM = 8 seconds, 8 cycles = 64 seconds; a 4-against-3 page shows why gaps of 3 and 4 steps meet every 12; every table is computed in code. This Layered Drum Groove takes 3 class periods (the pacing guide also shows two and four) and is an original Hudson Beat project; the steps are written for Logic Pro, while the ideas (polyrhythm, loop lengths, the least common multiple, layering) carry over to GarageBand and other music software.

ABOUT THE OPTIONAL THEME. The project was written for late December and can be framed around Kwanzaa (created in 1966 and celebrated from December 26 to January 1), a cultural, secular celebration of African American culture and heritage. A teacher page gives a short, respectful set of facts with a source for every one, and a page of sources and notes; a student page lists the seven principles (the Nguzo Saba) as an optional idea. Students do not need to celebrate Kwanzaa, and another theme works just as well. The kit does not call any drum or rhythm Kwanzaa music, and the five patterns are original; rhythm ideas are described in general terms and hedged.

WHAT'S INCLUDED (ZIP: 28-page PDF = 1 cover + 10 teacher + 16 student + 1 terms page, plus 20-slide intro deck as .pptx and PDF)
• Teacher pages: how to use, project overview, culture notes and sources, setup, a 3-class pacing guide with the deck slides for each class, two pages of teacher notes (struggles, variations, resources, grading), a Logic quick reference and a two-page worked example (an invented groove at 90 BPM: 5 layers and their jobs, 91 hits in a cycle, the steps where layers coincide, the cycle at three tempos and an 8-cycle layer map = 64 seconds) (10 pages)
• Student pages: a timing page (milliseconds per step and per beat and seconds per loop and per cycle at five tempos, and the way back from seconds to steps), a 4-against-3 ratio page, a least common multiple page (prime factors, multiples, how often each loop plays, when each pair of layers meets again), the five loop grids with hit counts and a blank grid, a 48-step cycle map with a count of layers on every step and a call-and-answer plan, a layer table with sounds and pans, a layer map, a mix checklist, an optional page on the seven principles, the 3-page project sheet (overview, goals, vocabulary, requirements, steps, tips, submission checklist), the /25 rubric, a vocabulary page (polyrhythm, cross-rhythm, loop length, cycle, least common multiple, call and response, bell pattern, pan), a feedback planner and a reflection page (16 pages)
• Teacher-presented intro deck, 20 slides with speaker notes on every slide: a think-and-share hook, what the project is, the optional theme, polyrhythm, 4 against 3, the timing math, the least common multiple, the five loops, the 48-step cycle, call and response, setting up the loops in Logic, the layer table, the layer map, the mix, what to turn in and the rubric

THE THREE CLASS PERIODS
• Class 1: hook; polyrhythm and 4 against 3; the timing math and a tempo of 90 BPM; the least common multiple; build the five loops
• Class 2: map the 48-step cycle, find where layers land together, write the call and the answer; set up the sounds in Logic Pro
• Class 3: arrange 8 cycles, mix, bounce, present and reflect

WHAT STUDENTS LEARN
• Timing math: seconds per step = 15 ÷ BPM; a loop of n steps lasts n × 15 ÷ BPM seconds; the cycle = 720 ÷ BPM seconds; the way back from seconds to steps
• Number sense: prime factors, multiples and the least common multiple; how often each loop plays and how many hits a layer plays in a cycle
• Rhythm: loops of different lengths on a step grid, polyrhythm and cross-rhythm, a bell pattern, call and response, and the steps where layers land together
• Mixing: a sound and a pan for each layer, headroom, and layers that enter one at a time

GOOD TO KNOW
• There is no audio in this resource, no lyrics, no notation and no student work. Students make every sound themselves from the sounds in Logic Pro or ones they record
• Requires Logic Pro on a Mac; nobody has to read notation. Where a control may differ between versions, the pages say "if your version has it" and describe controls generically
• Rubric: 5 categories scored 1-5, /25; the final grade is the average of the student's and the teacher's score
• Grades 9-12; music technology or music production classes
• The deck uses the free Oswald and Source Sans 3 fonts (built into Google Slides); install them for PowerPoint or Keynote, or present the PDF copy, which shows the intended look
• Every student page prints well in black and white

Logic Pro is a product of Apple Inc., named only to describe compatibility. This resource is not affiliated with Apple.

Part of the Hudson Beat Logic Pro project series
Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this
Follow the Hudson Beat store for new music resources every week

Created with the help of digital and AI tools. Notation and answer keys are verified before release.
```

## 3. Grades

9th, 10th, 11th, 12th (`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade` in tpt.json), as tpt/METADATA-GUIDE.md prescribes for every music-production item.

## 4. Subjects and tags

- Subjects in tpt.json: Music; Music Composition; Computer Science - Technology (all are in `tpt/SUBJECT-OPTIONS.json` and none is a heading)
- Tags in tpt.json: Christmas-Chanukah-Kwanzaa, Winter, Project-based Learning, Projects, Activities (five exact entries of `tpt/TAG-OPTIONS.json`, checked with `tools/tpt-validate.py`; the limit is 6). "Holiday" and "Student Practice" are headings and are not used; "Christmas-Chanukah-Kwanzaa" and "Winter" are real entries. The kit's Kwanzaa framing is optional and secular, so the tag is accurate and the title stays plain.
- Formats: PDF (add PowerPoint or ZIP if TpT offers it)
- Answer key: left out of tpt.json (there is none; the worked example is a model)

## 5. Resource type

- Projects
- Unit Plans
- PowerPoint Presentations

## 6. Standards (optional)

National Core Arts Standards, Music (Music Technology, high school): MU:Cr1.1, MU:Cr2.1, MU:Pr6.1, MU:Re7.2. Tag only if it matches how the teacher uses it.

## 7. Price

**$8.00** (paid), multiple-license price $8.00. The price the queue set, at the low end of the $8-12 holiday Logic kit range, for a kit with 28 pages + 20 slides, a timing page, a ratio page, an LCM page, five loop grids with a blank grid, a 48-step cycle map, a layer table, a layer map, a mix checklist, culture notes with sources and a two-page worked example, listed for late December.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the 3-class pacing guide, the loop grids, the cycle map and the layer map. "Number of pages or slides" is 48 (28 pages + 20 slides).

## 9. SOURCES (every cultural and rhythm claim and its URL)

Every cultural or rhythm claim in the kit, with the sources that state it. All sources were read live on 30 Nov 2026. Nothing about Kwanzaa or about any drumming tradition is stated from memory. The kit never calls a drum, a pattern or a rhythm “Kwanzaa music” (none of the sources does), describes Kwanzaa as an African American cultural celebration, and hedges every generalization about African and diasporic music.

**Sources read**

- **S1** National Geographic, “Kwanzaa” (history article): https://www.nationalgeographic.com/history/article/kwanzaa-history-traditions-information
  - What it said (as used): Karenga, 1966, after the Watts rebellion; “This secular holiday takes place every year from December 26 to January 1”; symbols (mat, fruit and vegetables, corn, candle holder, black, red and green candles, unity cup); karamu on December 31.
- **S2** National Geographic Kids, “Celebrating Kwanzaa”: https://kids.nationalgeographic.com/celebrations/article/kwanzaa
  - What it said (as used): “a week of festivities honoring African American culture and heritage”; “Kwanzaa is not an African holiday, but it’s inspired by many African cultural practices”; December 26 through January 1; Karenga, 1966; kinara with one black, three red and three green candles; mkeka; karamu on December 31; “first fruits” in Swahili; the page gives the principles in English only.
- **S3** HISTORY, “Kwanzaa”: https://www.history.com/topics/holidays/kwanzaa-history
  - What it said (as used): Dr. Maulana Karenga, 1966; 2026 dates: Saturday December 26, 2026 through Friday January 1, 2027; the name from the Swahili “matunda ya kwanza”, “first fruits”; the seven principles with Swahili names and descriptions; kinara, mishumaa saba (the seven candles), mkeka; karamu, an African feast on December 31. It does not say whether Kwanzaa is religious.
- **S4** The Official Kwanzaa Website: https://www.officialkwanzaawebsite.org/
  - What it said (as used): Dr. Maulana Karenga is the founder; the Nguzo Saba with Swahili names and English meanings (Umoja Unity, Kujichagulia Self-Determination, Ujima Collective Work and Responsibility, Ujamaa Cooperative Economics, Nia Purpose, Kuumba Creativity, Imani Faith); the celebrations include feasts (karamu), music, dance, poetry and narratives; it is called “an ancient and living cultural tradition”. The page does not give 1966, the dates, the symbols or a statement on religion.
- **S5** English Wikipedia, “Polyrhythm”: https://en.wikipedia.org/wiki/Polyrhythm
  - What it said (as used): Polyrhythm is “the simultaneous use of two or more rhythms that are not readily perceived as deriving from one another”; 3:2 and 4:3 are examples; cross-rhythm is described as central to West African and sub-Saharan traditions.
- **S6** English Wikipedia, “African rhythm”: https://en.wikipedia.org/wiki/African_rhythm
  - What it said (as used): Key patterns, also called bell patterns, timeline patterns or guide patterns; “the seven-stroke figure known in ethnomusicology as the standard pattern” is the most common in sub-Saharan Africa; typically played on bells or a high-pitched drumhead; the article also records that scholars debate how to analyze these patterns and notes a narrow base of sources.
- **S7** English Wikipedia, “Call and response (music)”: https://en.wikipedia.org/wiki/Call_and_response_(music)
  - What it said (as used): “a succession of two distinct phrases that works like a conversation in music”; the practice appears in many African cultures.
- **S8** Apple, Logic Pro User Guide for Mac (Step Sequencer topics): https://support.apple.com/guide/logicpro/step-sequencer-overview-lgcp39acefc9/mac
  - What it said (as used): The Logic Pro User Guide page returned only its table of contents: topics “Step Sequencer overview”, “Use Step Sequencer with Drum Machine Designer”, “Change the musical length of a pattern”, “Edit rows” and “Step Sequencer inspector”. No body text was readable.

**Kwanzaa claims** (printed on page 4 of the PDF, the optional principles page 20 and the deck notes)

- **K1** Kwanzaa was created in 1966 by Maulana Karenga. Sources: S1, S3, S4. URLs: https://www.nationalgeographic.com/history/article/kwanzaa-history-traditions-information, https://www.history.com/topics/holidays/kwanzaa-history, https://www.officialkwanzaawebsite.org/
- **K2** It is celebrated from December 26 to January 1 (in 2026: December 26 to January 1, 2027). Sources: S1, S3. URLs: https://www.nationalgeographic.com/history/article/kwanzaa-history-traditions-information, https://www.history.com/topics/holidays/kwanzaa-history
- **K3** National Geographic calls it a secular holiday; the official Kwanzaa website calls it a cultural tradition; it honors African American culture and heritage. Sources: S1, S2, S4. URLs: https://www.nationalgeographic.com/history/article/kwanzaa-history-traditions-information, https://kids.nationalgeographic.com/celebrations/article/kwanzaa, https://www.officialkwanzaawebsite.org/
- **K4** The name comes from the Swahili phrase matunda ya kwanza, “first fruits”. Sources: S2, S3. URLs: https://kids.nationalgeographic.com/celebrations/article/kwanzaa, https://www.history.com/topics/holidays/kwanzaa-history
- **K5** The seven principles, the Nguzo Saba: Umoja (unity), Kujichagulia (self-determination), Ujima (collective work and responsibility), Ujamaa (cooperative economics), Nia (purpose), Kuumba (creativity), Imani (faith). Sources: S3, S4. URLs: https://www.history.com/topics/holidays/kwanzaa-history, https://www.officialkwanzaawebsite.org/
- **K6** Symbols include the kinara (candleholder), the mishumaa saba (seven candles: one black, three red, three green) and the mkeka (mat). Sources: S2, S3. URLs: https://kids.nationalgeographic.com/celebrations/article/kwanzaa, https://www.history.com/topics/holidays/kwanzaa-history
- **K7** A feast, the karamu, is held on December 31; the official website also lists music, dance, poetry and narratives among the celebrations. Sources: S2, S3, S4. URLs: https://kids.nationalgeographic.com/celebrations/article/kwanzaa, https://www.history.com/topics/holidays/kwanzaa-history, https://www.officialkwanzaawebsite.org/
- **K8** “Kwanzaa is not an African holiday, but it’s inspired by many African cultural practices.” Sources: S2. URLs: https://kids.nationalgeographic.com/celebrations/article/kwanzaa

**Rhythm and Logic Pro statements**

- **R1** A polyrhythm uses two or more rhythms at once that are “not readily perceived as deriving from one another”; 3 against 2 and 4 against 3 are standard examples. Sources: S5. URLs: https://en.wikipedia.org/wiki/Polyrhythm
- **R2** Cross-rhythm is described as central to many West African and sub-Saharan traditions, though scholars debate how to analyze it and traditions differ. Sources: S5, S6. URLs: https://en.wikipedia.org/wiki/Polyrhythm, https://en.wikipedia.org/wiki/African_rhythm
- **R3** Key patterns, also called bell or timeline patterns, are short repeating lines, often on a bell or a high drumhead, that organize a rhythm; a seven-stroke pattern is the most common in sub-Saharan Africa. Sources: S6. URLs: https://en.wikipedia.org/wiki/African_rhythm
- **R4** Call and response is “a succession of two distinct phrases that works like a conversation in music”; the article says it is found in many African cultures. Sources: S7. URLs: https://en.wikipedia.org/wiki/Call_and_response_(music)
- **R5** Logic Pro’s Step Sequencer has topics on using it with Drum Machine Designer, editing rows and changing the musical length of a pattern. Sources: S8. URLs: https://support.apple.com/guide/logicpro/step-sequencer-overview-lgcp39acefc9/mac

**Could not be read (not used)**

These pages could not be read from this machine, so nothing in the kit relies on them.

- https://www.britannica.com/topic/Kwanzaa and https://www.britannica.com/biography/Maulana-Karenga (HTTP 403)
- https://nmaahc.si.edu/explore/stories/our-history-kwanzaa (Smithsonian National Museum of African American History and Culture, HTTP 403) and https://www.si.edu/spotlight/kwanzaa (HTTP 403)
- https://www.loc.gov/item/prn-22-137/ (Library of Congress, HTTP 403); a search of loc.gov returned only photographs and congress.gov resolutions, no explanatory page
- https://www.officialkwanzaawebsite.org/origins_OfKwanzaa.shtml and /aboutKwanzaa.shtml (HTTP 404); only the home page could be read
- https://en.wikipedia.org/wiki/Standard_pattern_(music) and /Bell_pattern_(music) (HTTP 404); the “African rhythm” article was used instead

**Honest limits**

- The Kwanzaa dates, year, creator, principles and symbols each rest on two or more of S1 to S4, as listed above. The principles are given in English as S4 lists them; S3 gives longer descriptions that the kit does not print.
- “Secular” is National Geographic’s word (S1); the official website (S4) says “cultural tradition”. The kit uses both, attributed, and never calls Kwanzaa a religion or a substitute for one.
- Rhythm statements come from general reference articles (S5 to S7), not from scholarship read directly. The kit calls them broad statements, says traditions differ by place and people, and uses polyrhythm, cross-rhythm, bell patterns and call and response as music-technology ideas only.
- The five patterns (loops of 16, 12, 8, 16 and 16 steps) are original to this kit. The 7-hit bell loop is not claimed to be the standard pattern S6 describes, and no named recording, piece, artist or drum tradition is copied or named.
- No Logic Pro menu path was read (S8 was a table of contents), so every Logic step is hedged with “if your version has it”, except File › Bounce › Project or Section (Command-B), the Mixer key command (X) and Compress in Finder, carried over from earlier kits.
- Nothing in this kit is a claim about what any person or family does for Kwanzaa. The teacher page tells teachers not to ask.

## 10. Before you click publish

- [ ] **Needs QA approval first.** This is a new kit (not yet on TpT); the Manager releases it only after a QA `**Verdict: APPROVED**`, and QA checks every claim in the SOURCES section against its URL. Season rule: Kwanzaa starts December 26, 2026, so list it in the 2-8 week window before that.
- [ ] Cover and previews show "HUDSON BEAT" in type; PDF footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] No school name, logo, student names or work, audio, video, lyrics, recording name or Logic session anywhere (`gen.py --check` scans every output and every file in this folder).
- [ ] **Respectful and secular.** Kwanzaa appears only as an optional theme on the teacher's culture page, the optional principles page, one deck slide and the description; students do not need to celebrate it; no person is shown in the art; the kit never calls any drum or rhythm "Kwanzaa music". `gen.py --check` prints every cultural fact whole with its sources and fails on stereotype and alcohol words.
- [ ] **Timing numbers (all recomputed in `gen.py --check`, exactly with fractions, with an independent float method and against hand-typed expectations).** Seconds per step = 15 / BPM; per beat = 60 / BPM; a loop of n steps = n x 15 / BPM; the cycle (48 steps) = 720 / BPM; 8 cycles = 5760 / BPM. At 90 BPM: 166.666… ms (printed 166.67) per step, 666.67 ms per beat, 2.667 s for 16 steps, 2 s for 12 steps, 1.333 s for 8 steps, 8 s per cycle, 64 s for 8 cycles. At 80, 100, 110 and 120 BPM the cycle lasts 9, 7.2, 6.545 and 6 s. Cycle grid step 23 at 90 BPM = 22 x 15 / 90 = 3.667 s. Rounding: milliseconds to 2 decimals, seconds to 3, half up.
- [ ] **Loop and cycle numbers (recomputed from the data, by simulation and from the drawings).** Loops 16, 12, 8, 16, 16 steps; LCM = 48 by prime factors (2x2x2x2x3), by counting and by math.lcm = 12 beats = 3 bars; plays per cycle 3, 4, 6, 3, 3; hits per loop 3, 7, 5, 4, 4 = 23; hits per cycle 9, 28, 30, 12, 12 = 91; layers on a cycle step: 0 on 5 steps, 1 on 13, 2 on 16, 3 on 10, 4 on 4 (48 steps, 91 hits); 14 steps with three or more layers; pairs that meet again after 48 steps (low drum and bell, bell and call, bell and answer), after 24 (bell and shaker) and after 16 (the other six pairs); 4 against 3 in 12 steps: hits on 1, 4, 7, 10 and 1, 5, 9. Layer map: 8 cycles, entrances at 0, 8, 16, 24 and 32 s, layers per cycle 1, 2, 3, 4, 5, 5, 5, 5 = 30. Drawings: loop grids 68 cells and 23 hits; cycle map 240 cells, 91 hits, 14 loop restarts; ratio drawing 36 cells and 8 hits; layer table 5 rows, 15 dots.
- [ ] **Original project.** Built with `ORIGINAL = True` in `tpt/_dmp2_common/dmp2.py` (like 031 to 098): no "what changed" page and the new disclosure line. The reflection page is the shared Reflection element, scored in the rubric's "Plan & Reflection" row. `dmp2.py` is unchanged; the deck's three-classes badge and the terms-page thank-you note are applied inside `gen.py`.
- [ ] **Logic Pro names to confirm on a Mac with a current Logic.** Drum Machine Designer (hedged), the Step Sequencer and how it sets pattern length and per-row length (hedged), Quick Sampler (hedged), the region Loop option (hedged), the Piano Roll's 16th-note grid, the Marker track (hedged), the Mixer (X), Bounce (Command-B) and Compress in Finder.
- [ ] **Open questions for the owner:** (1) **Sources.** The Britannica, Smithsonian NMAAHC and Library of Congress pages the brief suggested all returned HTTP 403 from this machine, so the Kwanzaa facts rest on National Geographic, National Geographic Kids, HISTORY and the official Kwanzaa website; QA or a Mac with a browser may want to confirm K1 to K8 against Britannica or NMAAHC. (2) **Rhythm sources.** Wikipedia (Polyrhythm, African rhythm, Call and response) is the only rhythm source that could be read; its statements are hedged and used only as general descriptions. (3) **Step Sequencer details.** Apple's pages returned only a table of contents, so row length control and pattern length are hedged; say if you want a Mac check before release. (4) **Title.** No Kwanzaa, holiday or winter word, per the seasonal-title rule; the queue's wording is in the description and tags. (5) **Price.** $8.00, as queued. (6) **Art.** The pre-made hero (a kinara, a hand drum, a laptop with a pad grid and headphones, no people) is used whole; the kinara is the only symbol. (7) **Classes.** Three periods; Class 2 holds the cycle and the sounds, so the pacing page shows how to use two or four.
