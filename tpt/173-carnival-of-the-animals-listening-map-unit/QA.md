# QA: tpt/173 Carnival of the Animals Listening Map Unit

Independent review, 25 Dec 2026.

## Checks run
- `python3 gen.py --check`: CHECK OK (54 printed answers read back from the key pages, 8 maps re-classified from their stops, 27 Letter pages, fonts embedded, preview watermarked with no key page).
- `python3 tools/tpt-validate.py tpt/173-...`: OK.
- Rendered all 27 pages at 40 dpi and looked at every one. Also looked at the cover and previews 1-3 at full size, and at the 4-page PREVIEW PDF. Page 24, which the quiz key depends on, was rendered at 70 dpi. No clipping, overlap, blank page or artefact. Footers and page numbers are consistent. The cover reads at thumbnail size. No animal or instrument is drawn anywhere: the cover is headphones plus a path with three shapes.

## Facts (2 web searches, standard mode, against SOURCES.md)
- Composer Saint-Saëns (1835-1921), composed Feb 1886, 14 movements: confirmed. The order and names on page 4 match IMSLP and Wikipedia. Wild Donkeys (Swift Animals) and Characters with Long Ears are correct.
- Published 1922: confirmed (Durand, Paris, April 1922; he died Dec 1921). Only The Swan was published in his lifetime: confirmed.
- The searches did not return the "Listen for" details directly. They match the Wikipedia notes recorded in SOURCES.md and standard references, and I found no conflict:
  - Tortoises: slowed Offenbach can-can (Galop infernal), over pulsing piano chords.
  - The Elephant: double bass over a waltz-like piano part, with borrowed Mendelssohn and Berlioz tunes.
  - Kangaroos: hopping chords that get louder and faster going up, slower and softer coming down.
  - Aquarium: flute and piano runs, with a glass harmonica often replaced by a glockenspiel or celesta.
  - The Swan: solo cello over rippling pianos.
  - Lion: trembling pianos with a stately march and roaring low runs.
  - Hens and Roosters: pecking tune, clarinet solo, rooster-crow piano flourish.
- The product includes 8 of 14: Lion, Hens and Roosters, Wild Donkeys, Tortoises, Elephant, Kangaroos, Aquarium, Swan. The page 4 table, the maps on pages 6-20 and the listing all agree.

## Quiz key (recomputed from the pages)
| Q | Key | Check |
|---|---|---|
| 1 | A Saint-Saëns | correct |
| 2 | B 1886 | correct |
| 3 | B 14 | correct |
| 4 | A fast or slow | tempo |
| 5 | B loud or soft | dynamics |
| 6 | C high or low | pitch |
| 7 | B Tortoises | slow among the three options |
| 8 | A The Elephant | double bass |
| 9 | C The Swan | solo cello |
| 10 | A Kangaroos | louder and faster going up |
| 11 | A loud | big shape |
| 12 | B short and bouncy | triangle |
| 13 | F 6 | the square at stop 6 is the largest shape on p.24 |
| 14 | B an arch | low, up to stop 4, back down |

Each question has exactly one defensible answer. The response key for the 8 movements matches the maps I could see, e.g. Kangaroos loudest stop 4 and Tortoises stop 3.

## Honesty and legal wording
- The teacher notes (p.2) say in bold that the maps are "suggested shapes for the character of each movement, not a note-by-note drawing of one recording", and tell teachers to redraw a stop when their recording disagrees. UPLOAD.md says the same under "Good to know". SOURCES.md and the "Open question" checklist item are honest about it.
- No timestamps or recording-specific claims. The "Listen for" boxes use musical cues, and p.3 says "This unit gives no times".
- UPLOAD.md says "no audio is included" and tells teachers to source a public-domain recording. The cover, preview and p.3 say the same.
- Musopen, Internet Archive and IMSLP are described accurately. Musopen: "recordings released into the public domain or under open licenses". Internet Archive: "licenses vary item by item". IMSLP: a score library with links, "check the copyright notice on any recording". The text says a recording has its own copyright and must be checked, and never promises that a specific recording is public domain. The composition is correctly called public domain.

## Counts
27 pages, 8 movements, 8 maps (and 8 response pages), 14 questions, 8 vocabulary words, price $6.00, title 69 characters. All agree across the PDF, cover, previews, UPLOAD.md and tpt.json. No AI-disclosure line.

## Notes (non-blocking)
- The quiz Q13 loudest stop (square at 6 against circle at 4) is a close size call visually. The key is correct and the check reads sizes from the data. If a future edit is made, make stop 6 clearly larger.

**Verdict: APPROVED**

Required fixes: none.
