# QA: 123 Music Rules and Classroom Management Posters (facts only)

No factual claims beyond classroom procedures; all content is original text and drawings written for this product. No sources are needed.

## Facts that are computed in gen.py

- Rhythm echo pattern: ta ta ti ti ta written as quarter, quarter, two beamed eighths, quarter on a one-line staff in 4/4; 1 + 1 + 0.5 + 0.5 + 1 = 4 beats. The same pattern is drawn twice (teacher claps, class echoes).
- Voice levels 0-4: 0 silent, 1 whisper, 2 partner voice, 3 class voice, 4 singing voice; the meter beside each level fills 0%, 25%, 50%, 75%, 100%.
- 2-minute routine: tell 20s + show 40s + practice 40s + praise 20s = 120 seconds.
- Reward chart: 4 weeks x 5 days = 20 circles, and a reward path of 20 circles.
- Pages: 18 (cover, teacher page, 12 posters, class promise certificate, behavior tracker and reward chart, thank-you page, terms).
- Icons are drawn from circles, arrows, checkmarks, rings and bars; there are no pictures of people, instruments or animals, and no AI mention.
- Spelling is US English (behavior, color, practice).

## Independent QA review

- `gen.py --check` passed (run before this review was written) and `tools/tpt-validate.py` reports OK.
- All 18 pages rendered at 75 dpi and viewed; the rhythm echo staff viewed at 200 dpi; cover.png and preview-1..3.png viewed at full size.
- Rhythm Echo: 4/4, quarter, quarter, two beamed eighths, quarter = 1+1+0.5+0.5+1 = 4. Heads filled, stems on the right edge of each head, one beam, syllables and beat numbers sit under the correct notes, double barline at the end, the same pattern drawn twice. No label collisions. Note: stems point up on a one-line staff (usual rhythm-staff convention); not a defect.
- Voice Levels 0-4 (silent, whisper, partner, class, singing; meters 0/25/50/75/100%) is the same on the poster, the cover and the previews; the Raise Your Hand poster's "Level 3" matches "class voice". The teacher page refers to levels 0 to 4 without conflict.
- Page references agree: posters pages 3-14, promise 15, tracker 16, thank-you 17, terms 18; "write your own signal on page 8" is the Freeze Signal poster; 12 posters and 18 pages on cover, teacher page, UPLOAD.md, tpt.json and previews.
- Content suits K-6: short positive sentences, every procedure is numbered and a sub could run it from the teacher page (hang spot plus 2-minute tell/show/practice/praise, 120 s). Instrument care is neutral and words only. No unsafe advice. Spelling is clean US English.
- Certificate (name line, five checkboxes, three signature lines) and tracker (name, date, goal, reward, 4x5 grid, 20-step path) are usable. No people, instruments or animals pictured. No AI line, no "classroom-tested", no sale or bundle claims (searched the PDF text).
- Listing: title is 78 characters; description matches the product; grades K, 2nd, 4th, 6th are valid; subjects and tags are exact entries of the option files; price 3.50 accepted. Minor: UPLOAD.md says "8-19 page" band where the rules say 8-15; wording only.
- Notes (not blocking): the teacher page text is small; "12 POSTERS" appears three times on the cover.

**Verdict: APPROVED**
