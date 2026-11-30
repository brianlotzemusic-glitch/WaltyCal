# QA 100 Instrument Families Posters (independent)

## Findings
- gen.py --check and tools/tpt-validate.py pass (re-run after my fix; outputs newer than gen.py: PDFs and PNGs 11:19 vs gen.py 11:18).
- Keys recomputed from the family data: match 1C 2B 3A 4D 5B 6C 7A 8D; quiz 1A 2C 3D 4B 5B 6C 7A 8B 9D 10C (A2 B3 C3 D2 = 10); cards A viola/cello/violin, B flute/clarinet/oboe, C trumpet/tuba/trombone, D xylophone/timpani/snare. All match the page 18 key. Page refs (3,4-7,8,9,10-13,14,15,16,17,18) verified against rendered pages.
- Facts: families correct (saxophone woodwind, harp usually strings, piano not used in sorting and noted). How-it-makes-sound texts correct. Trumpet tubing ~1.48 m (4 ft 10 in) per Wikipedia "Trumpet", so "about 5 feet (1.5 m)" is fine; tenor trombone ~9 ft (2.7 m) per Wikipedia pitch-of-brass table and other sources, hedged "about". Seating (first violins audience-left, violas/cellos right, basses behind cellos, winds then brass then percussion at back) matches common sources; "common arrangement" and antiphonal note kept. 4 strings, 3 valves, slide, 2 sticks/mallets agree with drawings (checked in code and by eye at 130 dpi).
- All 19 pages and cover/preview-1..3 viewed at full size. Drawings recognizable: violin, cello, flute, clarinet, trumpet, trombone (slide with two braces, bell, mouthpiece: acceptable, plainest of the set), snare drum, xylophone. One clean PREVIEW watermark per preview thumbnail; cover hero legible at thumbnail size.
- tpt.json: title 78 chars, price 5.00, tags/subjects valid, 4 grades (3rd-6th); product is written for 2-6 and UPLOAD.md notes TpT's 4-grade limit; wording is honest. Disclosure line present, no seasonal words.
- NOTE (not blocking): on the cover the cello endpin runs behind the page mockup.

## Defects fixed
1. Page 10: the cello's BOW label was clipped under the instruction line. Moved the cello down 40 px in gen.py (SCENES strings), rebuilt last, re-viewed: clean.

**Verdict: APPROVED**

## Re-check after rescue round (fresh QA)
- Pages 8, 9, 10, 18 viewed at 80 dpi. Page 9 drawing (view from audience): first violins left front, second violins and violas centre, cellos right front, double basses right behind violas/cellos, woodwinds left behind the violins, brass then percussion in outer rings across the back. Page 8 and page 18 sentences match. Orchestral seating (Wikipedia "Orchestra": layout varies; concertmaster at conductor's left; strings firsts, seconds, violas, cellos) is consistent; the position of the basses behind the cellos is common.
- Page 8 wording tightened to "Woodwinds sit at the left, with brass and percussion behind them." (brass and percussion are drawn behind, not at the side). Hedge "Orchestras and conductors place their sections in different ways" stays on pages 8 and 9 footers; "Layouts vary." does not fit page 18 (check fails), so page 18 keeps "one common arrangement".
- Rebuilt last: gen.py --check OK, tpt-validate OK, outputs newer than gen.py.

**Verdict: APPROVED**
