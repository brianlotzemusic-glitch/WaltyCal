# UPLOAD: Mixing Basics, original Logic Pro project (TpT 182)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`. This file is written by `gen.py`; edit the text there.

**Files to attach**
- Resource (digital download): `mixing-basics-in-logic-pro-project.zip`. It holds three files in a folder "Mixing Basics in Logic Pro - Hudson Beat":
  - `mixing-basics-in-logic-pro-project.pdf`: the teacher and student resource, 24 pages, US Letter portrait.
  - `mixing-basics-in-logic-pro-project-intro-deck.pptx`: the teacher-presented intro deck, 22 slides (16:9), speaker notes and a Class badge on every slide after the title slide (the three-classes slide carries "Classes 1-3"; the title slide has no badge).
  - `mixing-basics-in-logic-pro-project-intro-deck.pdf`: a PDF copy of the deck, 22 pages.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `mixing-basics-in-logic-pro-project-PREVIEW.pdf`, 4 watermarked pages.

TpT takes one product file, so the PDF, the .pptx and the deck PDF go up together as the ZIP (`files.product` in tpt.json; `zip_contents` lists what is inside). **No audio, video, lyrics, existing tunes, recordings, presets, screenshots, student work or Logic sessions are in the ZIP.**

**Page count, adding up to the PDF:** 1 cover + 8 teacher + 14 student + 1 terms page = 24 pages; plus 22 slides = 46 for TpT's "Number of pages or slides".

## 1. Title

```
Logic Pro Mixing Basics Project | Channel EQ, Compressor, ChromaVerb | Gr 9-12
```
(78 characters; the limit is 80.) "Logic Pro" opens the title (METADATA-GUIDE: in the first 30 characters). No season word: the product is evergreen. The plain search phrases are "mixing", "Channel EQ", "Compressor" and "before and after".

## 2. Description

```
Mixing project for high school music technology: students take a song they made earlier and mix it in Logic Pro, with a Before and an After to compare. They bounce the section as it is (Before), balance the volume faders and pan the tracks, shape tone with Channel EQ using a frequency map, even out a track with Compressor and read its gain reduction meter, add space with ChromaVerb on an aux channel strip, keep the output below 0 dBFS, bounce the After, and compare the two with a listening checklist and a classmate's checklist. Every setting is a starting idea, never one correct answer, so students learn to listen and decide.

The numbers are worked out, not guessed: a compression curve and two tables show how threshold and ratio give the output level and the gain reduction (a -8 dB peak over a -20 dB threshold at 4:1 comes out at -17 dB, 9 dB of gain reduction), and a frequency map from 20 Hz to 20,000 Hz marks about 10 octaves and six bands. A fix-it table turns what students hear (muddy, harsh, buried, spiky, dry) into something to try. The project takes 3 class periods (the pacing guide gives the minutes for 50-minute periods and also shows two and four) and is an original Hudson Beat project; the steps are written for Logic Pro, while the ideas (balance, pan, EQ, compression, reverb) carry over to GarageBand and other music software.

WHAT'S INCLUDED (ZIP: 24-page PDF = 1 cover + 8 teacher + 14 student + 1 terms page, plus 22-slide intro deck as .pptx and PDF)
• Teacher pages: how to use, project overview, setup, a 3-class pacing guide with minutes and the deck slides for each class, two pages of teacher notes (struggles, variations, resources, grading), a Logic quick reference and a worked example with a mix log and the compressor numbers (8 pages)
• Student pages: a listen page (Before checklist and mix plan), a balance page (a drawn channel strip, a stereo-picture diagram and a balance log), an EQ page (the frequency map, band table, octave practice and an EQ log), a compressor page (the compression curve, two worked tables, try-it questions and a log), a fix-it page (nine symptoms with a likely reason and a first thing to try), a space page (the signal path, sends, aux and ChromaVerb), an export page (level check, bounce, matched-loudness comparison, self and peer listening checklists), the 3-page project sheet, the /25 rubric, a vocabulary page, a feedback planner and a reflection page (14 pages)
• Teacher-presented intro deck, 22 slides with speaker notes on every slide: a think-and-share, what a mix is, the Before bounce, the channel strip, balance, pan, the frequency map, Channel EQ, Compressor, the fix-it table, sends and ChromaVerb, the output level and the rubric

THE THREE CLASS PERIODS
• Class 1: listen, bounce the Before, balance and pan
• Class 2: Channel EQ, Compressor and the fix-it table
• Class 3: ChromaVerb, set the level, bounce the After, compare, present and reflect

WHAT STUDENTS LEARN
• Balance and pan: faders, the stereo picture, solo and mute
• Tone: frequency, octaves, bands, Channel EQ and the high-pass filter
• Level: threshold, ratio, gain reduction and headroom below 0 dBFS
• Space: sends, an aux channel strip and ChromaVerb
• Judging a mix: comparing a Before with an After at the same loudness

GOOD TO KNOW
• There is no audio in this resource, no lyrics, no existing music, no presets and no student work. Students mix a song of their own; a student without one can build a short section from Logic's own loops. No artist, band or brand is named
• Requires Logic Pro on a Mac; nobody has to read notation. Channel EQ, Compressor and ChromaVerb come with Logic Pro. Where a control may differ between versions, the pages say "if your version has it" and describe controls generically
• Rubric: 5 categories scored 1-5, /25; the final grade is the average of the student's and the teacher's score
• Grades 9-12; music technology or music production classes; evergreen, any time of year
• The deck uses the free Oswald and Source Sans 3 fonts (built into Google Slides); install them for PowerPoint or Keynote, or present the PDF copy, which shows the intended look
• Every student page prints well in black and white

Logic Pro is a product of Apple Inc., named only to describe compatibility. This resource is not affiliated with Apple.

Part of the Hudson Beat Logic Pro project series
Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this
Follow the Hudson Beat store for new music resources every week
```

## 3. Grades

9th, 10th, 11th, 12th (`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade` in tpt.json), as tpt/METADATA-GUIDE.md prescribes for every music-production item.

## 4. Subjects and tags

- Subjects in tpt.json: Music; Computer Science - Technology (both are in `tpt/SUBJECT-OPTIONS.json` and neither is a heading)
- Tags in tpt.json: Project-based Learning, Projects, Unit Plans, Career and Technical Education, Activities (exact entries of `tpt/TAG-OPTIONS.json`, checked with `tools/tpt-validate.py`; the limit is 6). No season or holiday tag: the product is evergreen.
- Formats: PDF (add PowerPoint or ZIP if TpT offers it)
- Answer key: left out of tpt.json (there is none; the worked example is a model, and the try-it answers sit on the pages)

## 5. Resource type

- Projects
- Unit Plans
- PowerPoint Presentations

## 6. Standards (optional)

National Core Arts Standards, Music (Music Technology, high school): MU:Cr2.1, MU:Cr3.1, MU:Pr6.1, MU:Re7.2. Tag only if it matches how the teacher uses it.

## 7. Price

**$8.00** (paid), multiple-license price $8.00, as the queue set it ("weekly Logic Pro units", $8, evergreen), for a kit with 24 pages + 22 slides, a compression curve with worked tables, a frequency map and a fix-it table. Build date 28 Dec 2026.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the 3-class pacing guide, the balance page, the compressor page and the fix-it page. "Number of pages or slides" is 46 (24 pages + 22 slides).

## 9. Before you click publish

- [ ] **Needs QA approval first.** This is a new kit (not yet on TpT); the Manager releases it only after a QA `**Verdict: APPROVED**`. No season rule: evergreen.
- [ ] Cover and previews show "HUDSON BEAT" in type; PDF footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] No school name, logo, student names or work, audio, video, lyrics, recording or Logic session anywhere (`gen.py --check` scans every output and every file in this folder).
- [ ] **No copyrighted music, no brand or product names beyond Logic's own tools.** The kit names only Logic Pro and its own Channel EQ, Compressor and ChromaVerb, as compatibility words. No artist, band, song or plug-in maker is named.
- [ ] **Art.** The cover, the deck and the PDF cover use the pre-made four-fader mixer drawing (`tpt/_art/next/mixing-basics-in-logic-pro/hero.png`, copied unchanged to `art/hero.png`, cropped to its drawn area; logged in `tpt/_art/USAGE.md`). It is a drawn device (four faders, four knobs), checked against the pictured hardware idea, with no text. The other drawings are made in code (channel strip, stereo picture, frequency map, compression curve, signal path): no people, animals or instruments.
- [ ] **Accent colour.** Leaf green (#2A8530): none of the covers 169-181 is green, and 148 (the previous Logic cover) is blue.
- [ ] **Numbers checked (all recomputed in `gen.py --check`).** Output = threshold + (input - threshold) / ratio above the threshold; gain reduction = input - output. The model: -20 dB threshold, 4:1, a -8 dB peak (12 dB over) comes out at -17 dB, 9 dB of gain reduction. 20 Hz to 20,000 Hz is 9.97 octaves (about 10). Every class's minutes add up to 50.
- [ ] **Original project.** Built with `ORIGINAL = True` in `tpt/_dmp2_common/dmp2.py`: no "what changed" page and no disclosure line. The reflection page is the shared Reflection element, scored in the rubric's "Listening & Reflection" row. `dmp2.py` is unchanged.
- [ ] **Sources (Logic Pro features, each checked against Apple's Logic Pro User Guide).** Listed in full, with the page consulted, in `SOURCES.md`.
- [ ] **Open questions for the owner:** (1) **Versions.** Compressor circuit types, the Channel EQ Analyzer and the Mixer key command differ between versions; the pages hedge with "if your version has it". QA should confirm on a Mac with current Logic. (2) **Starting ranges.** The ratio, gain reduction, headroom (-6 to -3 dBFS) and "a few dB" ranges are framed as starting points, not rules. (3) **Price.** $8.00 as the queue set it.
