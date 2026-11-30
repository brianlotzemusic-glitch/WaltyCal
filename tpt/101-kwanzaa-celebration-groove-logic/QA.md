# QA: Layered Drum Groove (TpT 101), 30 Nov 2026

Independent QA (did not build). No defects needing a fix; nothing edited, gen.py untouched, outputs not rebuilt.

## Checks
- `gen.py --check`: OK. `tools/tpt-validate.py`: OK.
- Math recomputed with my own script from the grid steps printed in the PDF: loops 16, 12, 8, 16, 16; LCM 48 steps (a step = one 16th note, stated on the timing page); 48 x 15 / 90 = 8 s (12 beats = 3 bars); plays 3, 4, 6, 3, 3; hits per loop 3, 7, 5, 4, 4 = 23; per cycle 9, 28, 30, 12, 12 = 91; layers per step 0/1/2/3/4 on 5/13/16/10/4 steps; 14 steps with 3+ layers (1, 4, 7, 9, 11, 17, 20, 23, 25, 27, 28, 33, 39, 44); 4-against-3 hits 1, 4, 7, 10 and 1, 5, 9. All match grids, tables, slides and text. The kit has no answer key (the worked example is a model); page references (4, 9, 10-11, 12-27, 14, 20, 24, 27) match the page plan.
- Logic Pro: Apple's pages returned only a table of contents (Step Sequencer overview, Edit rows, Change the musical length of a pattern, Use Step Sequencer with Drum Machine Designer). Features named exist; controls are hedged "if your version has it". OK.
- tpt.json: title 72 chars, "Logic Pro" at start, no seasonal word or "Kwanzaa"; 5 tags and 3 subjects all exact entries; 4 grades; price 8.00; disclosure line present.
- Art: art/hero.png byte-identical to `git show HEAD:tpt/_art/next/kwanzaa-celebration-groove/hero.png`; USAGE.md line present. Zip contents byte-identical to the folder files.
- Viewed all 28 PDF pages, all 20 slides, the 4 PREVIEW pages, cover.png and preview-1..3 (reviewed in contact sheets, not as separate full-size images): no clipping, overlap or blanks; the preview is watermarked; the cover is legible at small size; no people or stereotypes in the art.

## Cultural and rhythm claims: Sources (verified live by QA, 30 Nov 2026)
Britannica returned 403 to me too, so I used Wikipedia and the others below.
- K1 Created in 1966 by Maulana Karenga: https://www.history.com/topics/holidays/kwanzaa-history ("created in 1966 by Dr. Maulana Karenga"); https://kids.nationalgeographic.com/celebrations/article/kwanzaa; https://www.nationalgeographic.com/history/article/kwanzaa-history-traditions-information; https://en.wikipedia.org/wiki/Kwanzaa; https://www.officialkwanzaawebsite.org/ (founder).
- K2 December 26 to January 1 (2026: Sat Dec 26 to Fri Jan 1, 2027): https://www.history.com/topics/holidays/kwanzaa-history; https://kids.nationalgeographic.com/celebrations/article/kwanzaa; https://en.wikipedia.org/wiki/Kwanzaa
- K3 Secular and cultural, African American culture and heritage: https://www.nationalgeographic.com/history/article/kwanzaa-history-traditions-information ("This secular holiday"); https://en.wikipedia.org/wiki/Kwanzaa ("annual celebration of African-American culture"; infobox "Cultural and ethnic"; Karenga: not created as an alternative to anyone's religion).
- K4 Name from Swahili matunda ya kwanza, "first fruits": https://en.wikipedia.org/wiki/Kwanzaa; https://kids.nationalgeographic.com/celebrations/article/kwanzaa
- K5 Nguzo Saba in order, exact spellings: Umoja (Unity), Kujichagulia (Self-determination), Ujima (Collective work and responsibility), Ujamaa (Cooperative economics), Nia (Purpose), Kuumba (Creativity), Imani (Faith): https://www.officialkwanzaawebsite.org/ ; https://en.wikipedia.org/wiki/Kwanzaa
- K6 Kinara, mishumaa saba (one black, three red, three green), mkeka: https://kids.nationalgeographic.com/celebrations/article/kwanzaa ("one black, three red, and three green"); https://www.nationalgeographic.com/history/article/kwanzaa-history-traditions-information (black in the center, red to its left, green to its right); https://en.wikipedia.org/wiki/Kwanzaa (Mishumaa Saba, kinara). The kit gives only the colors and counts, not a lighting order, which no source here fully specifies.
- K7 Karamu feast on December 31: https://www.history.com/topics/holidays/kwanzaa-history; https://en.wikipedia.org/wiki/Kwanzaa; https://kids.nationalgeographic.com/celebrations/article/kwanzaa. Music, dance and poetry: the official site as the builder recorded it. I did not re-verify that part, and the kit does not rely on it.
- K8 "Kwanzaa is not an African holiday, but it's inspired by many African cultural practices": https://kids.nationalgeographic.com/celebrations/article/kwanzaa
- R1 Polyrhythm, 3:2 and 4:3: https://en.wikipedia.org/wiki/Polyrhythm
- R2 Cross-rhythm central to West African and sub-Saharan traditions (hedged in the kit): https://en.wikipedia.org/wiki/Polyrhythm
- R3 Key, bell or timeline patterns; the seven-stroke figure is the most common in sub-Saharan Africa; bells or a high-pitched drumhead: https://en.wikipedia.org/wiki/African_rhythm
- R4 Call and response definition; found in many African cultures: https://en.wikipedia.org/wiki/Call_and_response_(music)
- R5 Step Sequencer topics: https://support.apple.com/guide/logicpro/step-sequencer-overview-lgcp39acefc9/mac (table of contents only)
- No claim anywhere that a drum or pattern is "Kwanzaa music"; patterns are stated to be original.

## Notes (not blocking)
- The Logic steps on slide 13 and page 9 (set the step rate to 16th notes, set per-row loop length) are hedged "if your version has it", and Apple's body text was unreadable. A Mac check before release would be a bonus.

**Verdict: APPROVED**
