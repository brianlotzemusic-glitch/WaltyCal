# QA: 171 Rhythm Reading Worksheets, Level 3 (re-review after fix round)

## Findings
- `python3 gen.py --check` (run in the product folder) passes: 60 exercises, 126 measures, 671 tokens, 89 ties; every measure adds up; counts, stems, beams, ties, rests and time signatures are recomputed from the rendered SVG; PDF is 20 pages and the preview is 4. `tools/tpt-validate.py` reports OK for the folder.
- Previous rejection fixed. Every tie that crosses a time-signature change is now two arcs: the first ends at the barline, and the second starts after the new time-signature numerals and runs to the tied note. I looked at 220 dpi crops of p. 9 (worksheet 5 lines 1 and 5), p. 14 (worksheet 10 lines 2, 3 and 6) and the keys on pp. 17 and 19, and also at p. 10 (worksheet 6 lines 2, 3 and 6). No arc touches or strikes through any numeral. Same-bar-type ties across a plain barline (no time-signature change, e.g. pp. 6-8, 12, 13) are still a single arc through the barline, which is normal.
- A split tie still reads clearly as joining two same-pitch notes. Each arc is attached to a notehead, both notes sit on the same line, and the count in parentheses sits under the second note. The two arcs are the usual way to engrave a tie across a key or meter change.
- Nothing new broke. The counts, the bar sums, the key against the worksheet match, and nothing overlaps on pages 1-20. The cover's 3/4 measure is now three quarter notes counted 1 2 3, which adds up, and its count boxes no longer touch. preview-1, 2 and 3 look right: they are watermarked, preview-3's tile 2 now matches the worksheet title, and nothing is clipped.
- Notes (not blocking): worksheet 10 line 5 is crowded, and the second arc sits close under the numerals in some tight measures.

**Verdict: APPROVED**

Required fixes: none.
