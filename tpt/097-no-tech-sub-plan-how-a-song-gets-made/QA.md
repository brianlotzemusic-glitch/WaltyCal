# QA: 097 No-Tech Music Sub Plan, How a Song Gets Made (grades 6-8, $5.00)

## Checks passed
- `gen.py --check` and `tools/tpt-validate.py`: OK (re-run after final rebuild).
- All 25 questions (5 readings x 5; 15 MC + 10 SA) recomputed from the reading text: answer keys match. WS1 clues 5,1,7,3,6,2,4 and stops 1-7 correct; WS2 matches D G B I E H A J C F are one-to-one (10 jobs, 10 tasks); WS5 ten words one-to-one with the 10-word bank; WS3 has 6 slots and 6 tasks; counts in text equal drawings.
- Timing: 5+10+6+10+5(optional)+6+5+3 = 50 min; 45 without the share-out; start/end times consistent. Page references (readings 6-10, worksheets 11-15, exit 16, keys 17-18, report 19, chart 5, sub notes 4) correct.
- No device, recording, singing, playing or notation reading by the sub. The hands-up mixing bonus is a spoken counting chant (no singing) and optional. Sub notes page tells the sub everything needed; no hidden prerequisites.
- Facts fetched live (Wikipedia: Audio mastering, Audio mixing, Foley, Record producer, Session musician, Sound designer, Audio engineer; web search on mixing vs mastering and tracking engineer): mixing = levels, panning, EQ, reverb on multitrack; mastering = final step before manufacture, optimizes translation across playback systems, sequencing and gaps between songs; producer oversees project, coaches performers, schedules; session musician hired, not permanent member; foley = everyday sounds (footsteps, cloth) with props, in sync with picture; sound designer for film/games/theatre; live engineers set up and sound check; recording engineer places mics and sets levels. "Tracking engineer" is hedged as "sometimes called" (used as a credit/role in sources, not on Wikipedia). "Different people for mixing and mastering, fresh ears" is common industry advice and the text already hedges with "often". Reading 1 hedges that stages overlap and jobs vary.
- tpt.json: title 71 chars; subjects Music, Music Composition valid; all 5 tags valid in TAG-OPTIONS options; 3 grades; no seasonal words; price 5.00; disclosure line present in UPLOAD and last page.
- art/hero.png byte-identical to HEAD:tpt/_art/next/.../hero.png; USAGE.md line present (2026-11-29 | 097).
- Viewed all 20 pages, PREVIEW PDF (4 pages, watermarked), cover.png and preview-1..3: nothing clipped or overlapping. No music notation in this product.
- Hero on cover: roughly 65% of cover width and about half its height, with the sample worksheet tucked beside it; judged acceptable against STYLE 3b (60-65%).

## Defects found and fixed (gen.py, rebuilt last)
1. UPLOAD.md said "Part of the Hudson Beat music sub plan collection" though no bundle exists: now "From the Hudson Beat store, where each music sub plan stands on its own."
2. UPLOAD contents list said "pages 2", "pages 5" style for single pages: now "page N".
3. Bonus line claimed lowering the hand "is what mastering does for a whole album": hedged to "is a little like how mastering sets one overall level."

## Notes (not blocking)
- Worksheet 3 key assigns "Record the main parts" to the recording engineer; key says answers vary.

**Verdict: APPROVED**
