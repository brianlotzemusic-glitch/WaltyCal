# UPLOAD: Voices of Change, original Logic Pro project (TpT 114)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`. This file is written by `gen.py`; edit the text there.

**Files to attach**
- Resource (digital download): `voices-of-change-spoken-word.zip`. It holds three files in a folder "Voices of Change - Hudson Beat":
  - `voices-of-change-spoken-word.pdf`: the teacher and student resource, 25 pages, US Letter portrait.
  - `voices-of-change-spoken-word-intro-deck.pptx`: the teacher-presented intro deck, 20 slides (16:9), speaker notes and a Class badge on every slide (the three-classes slide carries "Classes 1-3").
  - `voices-of-change-spoken-word-intro-deck.pdf`: a PDF copy of the deck, 20 pages.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `voices-of-change-spoken-word-PREVIEW.pdf`, 4 watermarked pages.

TpT takes one product file, so the PDF, the .pptx and the deck PDF go up together as the ZIP (`files.product` in tpt.json; `zip_contents` lists what is inside). **No audio, video, lyrics, notation, recordings, speeches, presets, screenshots, student work or Logic sessions are in the ZIP.**

**Page count, adding up to the PDF:** 1 cover + 9 teacher + 14 student + 1 terms page = 25 pages; plus 20 slides = 45 for TpT's "Number of pages or slides".

## 1. Title

```
Logic Pro Spoken Word Project | Voice, EQ, Compressor & Ducking | Gr 9-12
```
(73 characters; the limit is 80.) The title leaves out Martin Luther King, MLK, winter and other holiday words because TpT's Seasonal Titles notice blocked a holiday-named title once (see 027); the plain search phrases are "Spoken Word", "Voice" and "Ducking". The occasion stays in the tags, the description and the deck. "Logic Pro" is in the first 30 characters.

## 2. Description

```
Spoken word project for high school music technology: students record their own spoken word over a music bed in Logic Pro. They choose about 100 words, either their own words or a public domain text first published in 1930 or earlier (nine are suggested, each with its year), time them, record several takes and comp the best phrases together. They then clean the voice with a high-pass filter and a compressor, build a simple bed from Session Players or Apple Loops, and use ducking, a side chain on a compressor or volume automation, so the music steps down under the voice and every word can be heard. Perfect for Martin Luther King Jr. Day or any time you want students to use their voices: the project uses no speech by Dr. King, because his speeches are protected by copyright, and nobody has to share anything personal.

Every setting is backed by a number the student works out and a table checks: one bar at 80 BPM = 240 ÷ 80 = 3 seconds, 20 bars = 60 seconds, the 16-bar voice window = 48 seconds, 100 words at 125 words per minute = 48 seconds, decibels to amplitude, a high-pass at 80 Hz (12 dB per octave), a compressor with a threshold of −18 dB and a ratio of 4:1 (a −6 dB peak comes out at −15 dB), and a bed ducked 6 dB, from −12 dB to −18 dB, which is half the amplitude. The finished piece is 20 bars at 80 BPM: two bars of bed, 16 bars of voice over bed and two bars fading out. Voices of Change takes 3 class periods (the pacing guide also shows two and four) and is an original Hudson Beat project; the steps are written for Logic Pro, while the ideas (recording, EQ, compression, ducking, mixing) carry over to GarageBand and other music software.

WHAT'S INCLUDED (ZIP: 25-page PDF = 1 cover + 9 teacher + 14 student + 1 terms page, plus 20-slide intro deck as .pptx and PDF)
• Teacher pages: how to use, project overview, setup, a 3-class pacing guide with the deck slides for each class, two pages of teacher notes (struggles, variations, resources, grading), a Logic quick reference and a worked example (an invented plan with 84 words in five phrases, the timeline, the settings and the 20 bars) (9 pages)
• Student pages: a text page (own words or public domain, the rules and nine texts with their years), a pace page (a beat, a bar, 20 bars, the voice window and the words that fit at five tempos; seconds, bars and words at five speaking speeds), a record page (the signal chain, a decibel table, a recording checklist and log), two voice pages (EQ with a high-pass curve; the compressor with its curve and tables), a music bed page (a 20-bar map), a ducking page (side chain and volume automation, a level plan, mix, listening-test and bounce checklists), the 3-page project sheet (overview, goals, vocabulary, requirements, steps, tips, submission checklist), the /25 rubric, a vocabulary page (spoken word, public domain, words per minute, comping, high-pass filter, compressor, ducking, decibel), a feedback planner and a reflection page (14 pages)
• Teacher-presented intro deck, 20 slides with speaker notes on every slide: a think-and-share hook, what the project is, choosing words, the pace math, the signal chain, recording, comping, EQ, the compressor, the music bed, the 20-bar map, ducking, the mix, what to turn in and the rubric

THE THREE CLASS PERIODS
• Class 1: hook; choose the words; the pace math; set the tempo to 80 BPM; the signal chain; record the voice
• Class 2: comp the takes; EQ and compressor on the voice; build the music bed
• Class 3: duck the bed, mix, bounce, present and reflect

WHAT STUDENTS LEARN
• Voice: choosing and timing words, recording clean takes and comping them
• Numbers: beats, bars and seconds; words per minute; decibels and amplitude; hertz and octaves; ratios
• Mixing: EQ, compression, a music bed that leaves room, ducking and a fade-out
• Responsible use of words: own words or public domain, with the author, title and year named

GOOD TO KNOW
• There is no audio in this resource, no lyrics, no notation, no presets and no student work, and no speech is reproduced. Students make every sound themselves
• Requires Logic Pro on a Mac and a microphone at one or more recording stations; nobody has to read notation. Where a control may differ between versions, the pages say "if your version has it" and describe controls generically
• Rubric: 5 categories scored 1-5, /25; the final grade is the average of the student's and the teacher's score
• Grades 9-12; music technology or music production classes
• The deck uses the free Oswald and Source Sans 3 fonts (built into Google Slides); install them for PowerPoint or Keynote, or present the PDF copy, which shows the intended look
• Every student page prints well in black and white

Logic Pro is a product of Apple Inc., named only to describe compatibility. This resource is not affiliated with Apple, and it is not affiliated with any organization or estate connected with Dr. King.

Part of the Hudson Beat Logic Pro project series
Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this
Follow the Hudson Beat store for new music resources every week
```

## 3. Grades

9th, 10th, 11th, 12th (`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade` in tpt.json), as tpt/METADATA-GUIDE.md prescribes for every music-production item.

## 4. Subjects and tags

- Subjects in tpt.json: Music; Music Composition; Computer Science - Technology (all are in `tpt/SUBJECT-OPTIONS.json` and none is a heading)
- Tags in tpt.json: Martin Luther King Day, Winter, Project-based Learning, Projects, Career and Technical Education, Activities (six exact entries of `tpt/TAG-OPTIONS.json`, checked with `tools/tpt-validate.py`; the limit is 6). "Holiday" and "Seasonal" are headings and are not used; "Martin Luther King Day" and "Winter" are real entries.
- Formats: PDF (add PowerPoint or ZIP if TpT offers it)
- Answer key: left out of tpt.json (there is none; the worked example is a model)

## 5. Resource type

- Projects
- Unit Plans
- PowerPoint Presentations

## 6. Standards (optional)

National Core Arts Standards, Music (Music Technology, high school): MU:Cr2.1, MU:Cr3.1, MU:Pr6.1, MU:Re7.2. Tag only if it matches how the teacher uses it.

## 7. Price

**$8.00** (paid), multiple-license price $8.00. The price the queue set, at the low end of the $8-12 holiday Logic kit range, for a kit with 25 pages + 20 slides, a text page, a pace page, record, voice, music bed and ducking pages, a worked example and a 20-bar map. List in early January for Martin Luther King Jr. Day (the third Monday in January).

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the 3-class pacing guide, the pace page, the voice page and the ducking page. "Number of pages or slides" is 45 (25 pages + 20 slides).

## 9. Before you click publish

- [ ] **Needs QA approval first.** This is a new kit (not yet on TpT); the Manager releases it only after a QA `**Verdict: APPROVED**`. Season rule: a January kit (Martin Luther King Jr. Day, the third Monday in January); list it in the 2-8 week window before the day, in early January.
- [ ] Cover and previews show "HUDSON BEAT" in type; PDF footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] No school name, logo, student names or work, audio, video, lyrics, recording name or Logic session anywhere (`gen.py --check` scans every output and every file in this folder).
- [ ] **No copyrighted speech.** The kit never quotes Dr. King or any speech. Dr. King is named only as the honoree of the day and in the note that his speeches are protected by copyright. Students use their own words or a public-domain text first published in 1930 or earlier; the nine suggested texts are listed with their first-publication years on the text page and in QA.md, and none is reproduced.
- [ ] **Art.** The cover, the deck and the PDF cover use the pre-made microphone art from `tpt/_art/library/microphone.png` (`art/hero.png`, used whole and unchanged; logged in `tpt/_art/USAGE.md`). The other drawings are made in code (frequency and level curves, a signal chain and a 20-bar map): no people or animals. Needs no new art.
- [ ] **Numbers checked (all recomputed in `gen.py --check`).** Beat = 60 / BPM, bar = 240 / BPM, 20 bars = 4800 / BPM: at 80 BPM 0.75 s, 3 s and 60 s, the 16-bar voice window 48 s from 6 s to 54 s. 100 words at 125 words per minute = 48 s. The example's text is counted in code: 84 words in five phrases (17, 17, 17, 16, 17) = 40.32 s plus four pauses of 1.5 s, ending at 52.32 s. Amplitude = 10^(dB/20): 0.501 at −6 dB, 0.251 at −12 dB, 0.126 at −18 dB. The 80 Hz high-pass: −24.10, −12.30, −3.01, −0.26, −0.02 dB at 20, 40, 80, 160 and 320 Hz. Compressor, threshold −18 dB: a −6 dB peak is −15 dB out at 4:1 (9 dB gain reduction) and −12 dB at 2:1. Ducking 6 dB: −12 dB to −18 dB, half the amplitude.
- [ ] **Original project.** Built with `ORIGINAL = True` in `tpt/_dmp2_common/dmp2.py` (like 031 to 105): no "what changed" page and no disclosure line. The reflection page is the shared Reflection element, scored in the rubric's "Plan & Reflection" row. `dmp2.py` is unchanged.
- [ ] **Logic Pro names to confirm on a Mac with a current Logic.** The Audio track, Record Enable and level meter; Cycle recording, take folders and Quick Swipe Comping (hedged); Command-T for Split at Playhead; Channel EQ's lowest band as a high-pass filter and its analyzer (hedged); Compressor with its Threshold, Ratio, gain reduction meter, Auto Gain and Side Chain menu; DeEsser 2 (hedged); Session Players and the Loop Browser with Apple Loops (hedged); the automation view (A key, hedged); Loudness Meter (hedged); File > Bounce > Project or Section (Command-B). No menu path is given where unsure.
- [ ] **Open questions for the owner:** (1) **Texts.** The nine public-domain texts and their years were written from general knowledge and not checked against a source on this machine; QA or a Mac with a browser should confirm each year (QA.md lists them). Say if you want any dropped. (2) **Title.** The title has no Martin Luther King or holiday word, per the seasonal-title rule; the tag "Martin Luther King Day" carries the season. (3) **Price.** $8.00, as queued. (4) **Wording.** The kit says Dr. King's speeches are protected by copyright and are not used; say if you would rather the kit did not name him at all. (5) **Recording.** The kit needs a microphone at one or more stations; the setup page says so.
