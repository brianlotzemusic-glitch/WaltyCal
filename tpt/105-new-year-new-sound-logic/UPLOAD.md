# UPLOAD: New Year, New Sound, original Logic Pro project (TpT 105)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`. This file is written by `gen.py`; edit the text there.

**Files to attach**
- Resource (digital download): `synth-patch-design.zip`. It holds three files in a folder "New Year New Sound - Hudson Beat":
  - `synth-patch-design.pdf`: the teacher and student resource, 26 pages, US Letter portrait.
  - `synth-patch-design-intro-deck.pptx`: the teacher-presented intro deck, 20 slides (16:9), speaker notes and a Class badge on every slide (the three-classes slide carries "Classes 1-3").
  - `synth-patch-design-intro-deck.pdf`: a PDF copy of the deck, 20 pages.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `synth-patch-design-PREVIEW.pdf`, 4 watermarked pages.

TpT takes one product file, so the PDF, the .pptx and the deck PDF go up together as the ZIP (`files.product` in tpt.json; `zip_contents` lists what is inside). **No audio, video, lyrics, notation, recordings, presets, screenshots, student work or Logic sessions are in the ZIP.**

**Page count, adding up to the PDF:** 1 cover + 9 teacher + 15 student + 1 terms page = 26 pages; plus 20 slides = 46 for TpT's "Number of pages or slides".

## 1. Title

```
Logic Pro Synth Patch Design Project | Alchemy Sound Design | Gr 9-12
```
(69 characters; the limit is 80.) The title leaves out New Year, holiday, winter and countdown words because TpT's Seasonal Titles notice blocked a holiday-named title once (see 027); the plain search phrases are "Synth Patch Design", "Alchemy" and "Sound Design". The season stays in the tags, the description and the cover. "Logic Pro" is in the first 30 characters as a compatibility word.

## 2. Description

```
Synth patch design project for high school music technology: students design three synth patches in Logic Pro, starting from an initialized patch in Alchemy (or Retro Synth): a warm pad, a pluck and a bass for a New Year countdown. They learn the four parts every synth sound is made of: the oscillator (sine, triangle, sawtooth and square waves), the filter (a low-pass cutoff), the envelope (attack, decay, sustain and release) and an LFO, and then use automation and a macro idea to move a control over time. Every setting is backed by a number the student works out and a table checks: one bar at 120 BPM = 240 ÷ 120 = 2 seconds, 16 bars = 32 seconds, A4 = 440 Hz and A1 = 55 Hz from the frequency formula, the pad's envelope times (0.8 s attack, 0.6 s decay, 70% sustain, 1.5 s release, silent at 5.5 s), a 1-bar LFO = 0.5 Hz, and a filter that opens from 600 Hz to 4800 Hz, which is 3 octaves. Then the three patches go into a 16-bar piece: a pad, a ten-to-one pluck countdown from bar 7 beat 3 and a bass that arrives at midnight, bar 10, 18 seconds in. New Year, New Sound takes 3 class periods (the pacing guide also shows two and four) and is an original Hudson Beat project; the steps are written for Logic Pro, while the ideas (oscillators, filters, envelopes, LFOs, automation) carry over to GarageBand and other music software.

WHAT'S INCLUDED (ZIP: 26-page PDF = 1 cover + 9 teacher + 15 student + 1 terms page, plus 20-slide intro deck as .pptx and PDF)
• Teacher pages: how to use, project overview, setup, a 3-class pacing guide with the deck slides for each class, two pages of teacher notes (struggles, variations, resources, grading), a Logic quick reference and a worked example (three invented patches with every setting, the numbers behind them and the 16 bars) (9 pages)
• Student pages: a timing page (a beat, a bar, the piece and the countdown at five tempos), an oscillator page (four waves, 8 note frequencies, the harmonics of each wave), a filter page (a low-pass curve, how much is turned down, octaves), an envelope page (three ADSR shapes drawn to scale and the pad's level at seven moments), an LFO page (period and rate for six note values at four tempos), three patch cards, a 16-bar map with the countdown table, an automation and mix page (a 3-octave cutoff sweep, a macro idea, mix, listening-test and bounce checklists), the 3-page project sheet (overview, goals, vocabulary, requirements, steps, tips, submission checklist), the /25 rubric, a vocabulary page (init patch, oscillator, waveform, filter and cutoff, envelope, LFO, macro, automation), a feedback planner and a reflection page (15 pages)
• Teacher-presented intro deck, 20 slides with speaker notes on every slide: a think-and-share hook, what the project is, the signal chain, the four waves, the pitch math, the filter, the envelope, the LFO, building a patch in Logic, the three patches, the 16-bar map, macro and automation, the mix, what to turn in and the rubric

THE THREE CLASS PERIODS
• Class 1: hook; the signal chain; set the tempo to 120 BPM; start from an init patch; the oscillator and the pitch math; the filter
• Class 2: the envelope and the LFO; build all three patches and fill in the patch cards
• Class 3: write the 16 bars, add automation, mix, bounce, present and reflect

WHAT STUDENTS LEARN
• Sound design: the oscillator, the filter, the envelope and the LFO, and what each one does to a sound
• Numbers: beats, bars and seconds; note frequencies and the octave; envelope times; LFO periods and rates; octaves of a filter sweep
• Arranging: a pad, a countdown and a bass in 16 bars, with a filter automation move and a macro idea
• Mixing: levels, headroom and parts that can all be heard

GOOD TO KNOW
• There is no audio in this resource, no lyrics, no notation, no presets and no student work. Students make every sound themselves from an init patch
• Requires Logic Pro on a Mac with Alchemy or Retro Synth; nobody has to read notation. Where a control may differ between versions, the pages say "if your version has it" and describe controls generically
• Rubric: 5 categories scored 1-5, /25; the final grade is the average of the student's and the teacher's score
• Grades 9-12; music technology or music production classes
• The deck uses the free Oswald and Source Sans 3 fonts (built into Google Slides); install them for PowerPoint or Keynote, or present the PDF copy, which shows the intended look
• Every student page prints well in black and white

Logic Pro, Alchemy and Retro Synth are products of Apple Inc., named only to describe compatibility. This resource is not affiliated with Apple.

Part of the Hudson Beat Logic Pro project series
Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this
Follow the Hudson Beat store for new music resources every week

Created with the help of digital and AI tools. Notation and answer keys are verified before release.
```

## 3. Grades

9th, 10th, 11th, 12th (`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade` in tpt.json), as tpt/METADATA-GUIDE.md prescribes for every music-production item.

## 4. Subjects and tags

- Subjects in tpt.json: Music; Music Composition; Computer Science - Technology (all are in `tpt/SUBJECT-OPTIONS.json` and none is a heading)
- Tags in tpt.json: New Year, Winter, Project-based Learning, Projects, Activities (five exact entries of `tpt/TAG-OPTIONS.json`, checked with `tools/tpt-validate.py`; the limit is 6). "Holiday" and "Seasonal" are headings and are not used; "New Year" and "Winter" are real entries.
- Formats: PDF (add PowerPoint or ZIP if TpT offers it)
- Answer key: left out of tpt.json (there is none; the worked example is a model)

## 5. Resource type

- Projects
- Unit Plans
- PowerPoint Presentations

## 6. Standards (optional)

National Core Arts Standards, Music (Music Technology, high school): MU:Cr1.1, MU:Cr2.1, MU:Pr6.1, MU:Re7.2. Tag only if it matches how the teacher uses it.

## 7. Price

**$8.00** (paid), multiple-license price $8.00. The price the queue set, at the low end of the $8-12 holiday Logic kit range, for a kit with 26 pages + 20 slides, a timing page, oscillator, filter, envelope and LFO pages, three patch cards, a 16-bar map, an automation and mix page and a worked example, listed for January.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the 3-class pacing guide, the envelope page, the patch cards and the 16-bar map. "Number of pages or slides" is 46 (26 pages + 20 slides).

## 9. Before you click publish

- [ ] **Needs QA approval first.** This is a new kit (not yet on TpT); the Manager releases it only after a QA `**Verdict: APPROVED**`. Season rule: a January kit; list it in the 2-8 week window before the New Year.
- [ ] Cover and previews show "HUDSON BEAT" in type; PDF footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] No school name, logo, student names or work, audio, video, lyrics, recording name or Logic session anywhere (`gen.py --check` scans every output and every file in this folder).
- [ ] **Art.** The cover, the deck and every page drawing are made in code (waveforms, ADSR envelopes, a starburst, a ten-dot countdown): no real-world objects, people or animals, and no generated pictures. The pre-made hero in `tpt/_art/next/new-year-new-sound/` was not used (it shows a keyboard, headphones, a laptop and speakers, and the owner's 1 Dec 2026 rule is geometric and typographic art only), so that folder and its INDEX line are untouched.
- [ ] **Numbers checked (all recomputed in `gen.py --check`).** Beat = 60 / BPM, bar = 240 / BPM, 16 bars = 3840 / BPM: at 120 BPM 0.5 s, 2 s and 32 s, midnight (bar 10 beat 1) at 18 s; the countdown is ten plucks on beats 26 to 35, bar 7 beat 3 (13 s) to bar 9 beat 4 (17.5 s). Frequencies 440 x 2^((n-69)/12): A1 55.00, E2 82.41, A2 110.00, E3 164.81, A3 220.00, C4 261.63, A4 440.00, E5 659.26 Hz. Waves checked by FFT. Envelopes: pad 0.8 s / 0.6 s / 70% / 1.5 s with key up at 4 s, peak 0.8 s, sustain at 1.4 s, silent at 5.5 s; pluck 2 ms / 200 ms / 0% / 120 ms, silent at 0.202 s; bass 5 ms / 200 ms / 80% / 100 ms, key up 0.5 s, ends 0.6 s. LFO periods and rates for six note values at four tempos. Example 2-pole low-pass: -0.26, -3.01, -12.30, -24.10, -36.12 dB at 0.5x, 1x, 2x, 4x, 8x the cutoff. Sweep 600 to 4800 Hz = 3 octaves.
- [ ] **Original project.** Built with `ORIGINAL = True` in `tpt/_dmp2_common/dmp2.py` (like 031 to 101): no "what changed" page and the new disclosure line. The reflection page is the shared Reflection element, scored in the rubric's "Plan & Reflection" row. `dmp2.py` is unchanged; the deck's three-classes badge and the terms-page thank-you note are applied inside `gen.py`.
- [ ] **Logic Pro names to confirm on a Mac with a current Logic.** Alchemy and Retro Synth in the Instrument slot; an init or default patch in the preset menu or Library (hedged: the pages say what to do if there is none); Alchemy's Virtual Analog source and macro or performance controls (hedged); the amplitude envelope, filter, LFO and modulation sections of both synths (described generically); the automation view and its toolbar button or A key (hedged); the Piano Roll's grid, the Mixer (X) and Bounce (Command-B). No Apple page could be read from this build machine, so no menu path is given beyond File > New and File > Bounce.
- [ ] **Open questions for the owner:** (1) **Hero art.** The pre-made hero in `tpt/_art/next/new-year-new-sound/` (keyboard, headphones, laptop, speakers, stars) was left unused under the 1 Dec rule; say if you want it used after all. (2) **Title.** The title has no seasonal word; the cover says "New Year, New Sound". (3) **Init patch.** Whether Logic's Alchemy and Retro Synth offer a preset literally called Init is not confirmed; the kit says "an init or default patch, if your version has one" and tells students what to do if not.
