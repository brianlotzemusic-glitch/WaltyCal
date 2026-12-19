# QA: 155 Music Sub Plans K-5 Emergency Folder

## Findings
- `python3 gen.py --check`: only complaint is "QA.md exists: not written by the builder", the release-gate rule that clears when this QA.md is written. No other check fails.
- Previous rejection (page 6 clipped seats): FIXED. Page 6 looked at 110 dpi: three curved rows of 6 + 8 + 10 = 24 complete, rounded seats, each with its name line; nothing cut off at the bottom, the sides or the margins; 6 floor-spot boxes below; the "24 seats + 6 floor spots = 30 places" caption is right.
- All 25 pages rendered at low resolution and looked at: no clipping, overlaps, blank pages or unreadable text. Cover and page 5 (30 seats, 5 rows of 6) are fine.
- Answer keys recomputed from the PDF text, all match page 24: Plan 1 K-2 (soft/loud/soft/loud/soft/loud, slow/fast/slow/fast); dynamics order pp1 p2 mp3 mf4 f5 ff6; beat math 10/60/30/10/20/6; tempo allegro F, adagio E, presto B, largo C, moderato D, andante A; syllables 1/2/3/2/3/1/4/3 and the sort box; 4 pattern continuations; body-percussion lines (claps 4/4/2/2, most stomps line 4, most shh line 3, 8 beats, beats 5-8 repeat the first four); story order KNOCK1 WHOOSH2 SPLASH3 BUZZ4 CRUNCH5 BOOM6, voices, KNOCK x3, K-2 ticks; all 12 exit tickets (p vs f, 8 beats, 4 stomps, piano = soft, KNOCK first).
- Step minutes add up to the 20/35, 20/35 and 22/36 printed on the scripts, the at-a-glance page and the teacher notes.
- `UPLOAD.md` page counts (2+2+2+2+1+9+1+2+2+1+1 = 25) and the page cross-references match the PDF. `tpt.json`: files exist; four grades, subject Music and the six tags are in the options files; price $6; no AI line; title 71 characters.
- Sub-plan rules: no device, singing, playing or notation reading by the sub; the story, games and sheets are original; no tunes, so no public-domain sourcing is needed.

**Verdict: APPROVED**

(No required fixes.)
