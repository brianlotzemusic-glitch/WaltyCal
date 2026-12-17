# QA: 145 Pentatonic Composing (Lunar New Year)

Reviewed independently. Read TPT-FACTORY.md QA checklist and STYLE.md 3b.

## Findings
- `python3 gen.py --check`: CHECK OK (68 staves, 34 keyboards, 8 answer keys, rubric total, page counts, 2000x2000 images).
- Viewed all 18 PDF pages (60 dpi), cover, preview-1/2/3 at full size. No clipping, overlaps, blank pages or unreadable text found. Preview PDF is 4 pages, watermarked.
- Spelling: key signature is six sharps (F# major). The five black keys are F#, G#, A#, C#, D#, spelled as sharps everywhere, with Gb/Ab/Bb/Db/Eb only as keyboard sublabels. No accidentals on staves. Staff positions on p4 (F# first space, G# 2nd line, A# 2nd space, C# 3rd space, D# 4th line, F# top line) are right. Stems: up below the middle line, down on or above it; beams and rests look right.
- Bars: every bar I read adds to 4/4 (rhythm lines on pp7-8, menu M1-M9, Level A gap rhythms, sample answers). Matches the --check result.
- Answer keys: p15 warm-up keyboard highlights C#D# / F#G#A#, staff names A# D# F# C# G# F# match the printed notes, answers 5, C# and D#, F# G# A#, F# are right. Level A, B, C samples follow the stated rules (start F#/A#, 4+ notes, bar 4 not on F#, end on low F#; AABA and ABAC letters match the music).
- Keyboard diagrams (p4, p5, p15, preview-1/3, header icons) highlight exactly the five black keys.
- Rubric: five rows x 4 = 20; bands 18-20, 13-17, 8-12, 5-7 cover 5-20 without a gap.
- Lunar New Year facts: falls between 21 Jan and 20 Feb (correct); names Chinese New Year, Spring Festival, Tet, Seollal, Losar are correct; lunisolar calendars, so the date changes yearly (correct). Pentatonic degrees 1,2,3,5,6 of F# major and step pattern (W W m3 W m3) are correct. Framing is respectful: many cultures, no claim the scale belongs to one culture, no stereotyped art.
- No AI mention in the PDF text or UPLOAD.md; no "handmade / hand-checked / classroom-tested".
- Counts: PDF 18 pages, UPLOAD.md 18 (section table sums to 18), tpt.json 18, cover and preview band say 18. Preview PDF 4 pages in all places. Page cross-references (answers pp15-17, self-check p12, rubric p13) are correct.
- Title: "Pentatonic Composing Worksheets | Black Key Melody Writing | Music Gr 3-6" is 73 characters (limit 80). Holiday word left out of the title on purpose; theme is in the cover, description and tag.
- tpt.json: files exist, subjects and tags are as UPLOAD.md says, price $4.
- Original music, no tunes used, so no public-domain source is needed.
- Series bar (STYLE 3b): the rule is "for products in a series". This product is not in a series, so omitting it is within the rule. A made-up series line would be untrue, which 3b also forbids. Not a defect. The black grade/count band is present.
- Other 3b items: two ribbons (3 LEVELS, ANSWER KEYS INCLUDED) are true; one accent block; page mockup overlaps the hero corner; thumbs 2-4 each have one job and carry the store line.

## Notes (do not block)
- The cover hero circle is about 40% of the height (blue panel about 45%), under the 60-65% guideline. The square is filled and reads well at thumbnail size, so I would not block on this.
- "3 LEVELS" appears both as a ribbon and in the bottom band.

**Verdict: APPROVED**

Required fixes: none.

## Re-check 2026-12-17 (cover hero replaced)
Change: the cover hero art was replaced (old art/hero image removed; cover.png, product and PREVIEW PDFs, gen.py and build files regenerated). New hero: a drawn piano keyboard (seven white keys C D E F G A B; black keys grouped 2 then 3, all five filled blue) beside a blue-and-white lantern, replacing the old hero. Cover.png viewed at full size: keyboard layout correct, nothing clipped.
Checks run: `git diff --stat -- UPLOAD.md tpt.json` is empty, so listing text is unchanged. Product PDF compared with HEAD page by page (rendered): only page 1 (the cover) differs; every worksheet, key and teacher page is pixel-identical, same page count. PREVIEW PDF text is identical. The earlier content findings therefore still hold.

**Verdict: APPROVED**
