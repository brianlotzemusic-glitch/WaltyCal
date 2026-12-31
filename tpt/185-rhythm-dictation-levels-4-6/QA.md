# QA: 185 Rhythm Dictation Levels 4-6

## Checks
- `python3 gen.py --check` passed. No file in the folder changed (mtimes identical before and after).
- I rendered all 25 pages at 75 dpi and looked at each one. I spot-checked pages 7, 18 and 19 at 250 dpi (sixteenth beams, partial beams, sixteenth rests, ties, 6/8 groups of three). I viewed cover.png and preview-1/2/3 at full size, and all 4 PREVIEW.pdf pages.
- Bar sums: I loaded the 30 exercises and checked all 104 bars against their time signatures; every bar adds up. The cover answer-key bars (4/4, two bars) and the reference-page bars add up when I count them by hand. The preview-3 sample bars are the first two bars of exercises 1, 11 and 21, and they match the scripts.
- 6/8 beaming is in groups of three eighths (six sixteenths per group), with correct partial beams and dotted-eighth plus sixteenth stubs. Every tie crosses a barline, joins notes of the same value and never crosses the line break. No tie lands on a rest.
- Level contents, recomputed from the notation and matched to the teacher-notes table, UPLOAD.md and the "Listen for" lines:
  - Level 4: sixteenths 10/10, quarter or half rests 6/10, no ties or syncopation.
  - Level 5: syncopation 10, ties 8, eighth rests 4, dotted rhythms 2, sixteenths 2.
  - Level 6: 6/8 7, sixteenth rests 4, ties 5, syncopation 3, sixteenths 7, eighth rests 5.
  - Each level has 10 exercises (30 in all). Two-bar and four-bar counts are 4/6, 2/8 and 2/8, as claimed.
- Student pages match their scripts and keys: same meter, same bar count, and the point total (/4 or /8) agrees. Every "page N" cross-reference in the footers is true for every item on the page (6-7/8-9/10-11, 12-13/14-15/16-17, 18-19/20-21/22-23). The page count is 25 and the preview is 4 pages.
- Scoring: Level 4 has 32 bars (64 points), Levels 5 and 6 have 36 bars each (72 points), total 208. The 90% and 70% thresholds are rounded correctly. The worked example, tracker totals (/64, /72, /72) and the "208" line all agree.
- tpt.json: files exist, 4 grades, subjects and tags are in the options lists. The title is 73 characters. There is no AI-disclosure line. The terms page and footer follow the brand style.

## Notes (do not block)
- preview-3.png: the first two lines on each level card are complete, but the second line has no unit and reads cut short ("Quarter or half rests in 6", "Ties across a barline in 8", "Sixteenth rests in 4"). Adding "of 10 exercises" would read better.
- preview-1.png and preview-2.png have a large blank band (about 35%) above the black footer.
- Level 4 exercise 3 uses a dotted half note and Level 6 6/8 uses dotted quarters. UPLOAD.md only lists dotted rhythms for Level 5. This is harmless.
- The student-page instruction "Ties go across the barline" also appears on Level 4, which has no ties. It is generic and harmless.

**Verdict: APPROVED**
