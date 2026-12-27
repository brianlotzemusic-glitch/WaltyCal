# QA: 179 Compose a Four-Bar Rhythm

Independent review. No tunes are used (original rhythms), so there is no public-domain question.

## Checks run
- `python3 gen.py --check`: CHECK OK. File mtimes are unchanged by the run, and the only git changes are the new folder and the USAGE.md line.
- All 21 pages rendered at 60 dpi and looked at. Cover, preview-1/2/3 and the preview PDF looked at at full size. Pages 1 and 18 spot-checked at 250 dpi.
- Bar sums: I parsed all 96 "bar n: ... = N" lines on the sample-answer pages myself and each equals its meter (0 wrong). I also added up the drawn notes by eye for the cover (4/4: 1+1+1+1, 1½+½+1+1, ½×4+2, 1+1+2), the three worked examples (2/4, 3/4, 4/4) and every given bar on the templates, and all are right. The one-line staff has stems up on every note. Beams, the dotted quarter, the flagged eighth, rests and the whole and half notes look right.
- The worked examples and sample answers are musically correct. The printed beat sums match what is drawn, and the sample answers are orange with the given bars in black, as the teacher notes say.
- Counts match the pages: 21 pages, 12 templates (4 per meter), 24 lines, a 10-item checklist with Me and Partner boxes, a rubric with 5 rows × 4 levels and 20 points, and sample answers on pages 18, 19 and 20.
- Page references in the teacher notes (pages 3, 4, 5, 6–9, 10–13, 14–17, 18–20, 21) match the pages.
- The preview PDF has 4 pages (toolbox, 2/4 T1, 4/4 T3, rubric), all watermarked, with no answer key page. UPLOAD.md says the same.
- tpt.json: grades 3rd to 6th, subjects Music and Music Composition, and tags Worksheets, Printables, Activities, Rubrics and Projects are all in the option files. The title is under 80 characters, there is no AI line, and the price is $4.00 as in QUEUE.md.
- Cover: a 4/4 rhythm that reads at thumbnail size. USAGE.md logs it as "drawn in code", not a library picture. No collisions or clipping.
- Standards wording: MU:Cr2.1 is used the same way in UPLOAD.md and the teacher notes. Wording is acceptable.

## Notes (do not block)
- In the teacher notes table, "Pages 10–13" and "Pages 14–17" wrap across two lines.
- Sample-answer beat-sum text is small, though it is legible at 250 dpi.
- The price is $4 for 21 pages. The FACTORY range for 20+ pages is $4.50–6.50, but the QUEUE line specifies $4 for this test item.

No defects found that a buyer would notice or that break a rule.

**Verdict: APPROVED**
