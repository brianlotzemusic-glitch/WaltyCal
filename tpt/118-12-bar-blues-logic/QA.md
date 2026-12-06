# QA: 118 12-Bar Blues (Logic Pro genre study and project)

Status: independent QA done 6 Dec 2026 (reviewer did not build it). Findings and verdict are at the end of this file.

## Music: original only

Every melody (call A, responses 1-3, call B, the worked example's chorus 2), the chord chart, the drum shuffle and the bass pattern are original to this kit. The chord symbols (A7, D7, E7; E7, A7, B7 in E) and the 12-bar form are general music theory, not a copyrighted work. The boogie bass shape (1-3-5-6-b7-6-5-3) is a standard pattern, not a particular tune.
No existing tune is reproduced and no lyric appears. The only titles named are historical facts: "St. Louis Blues" (W. C. Handy, first published 1914, public domain in the U.S., named only, not reproduced) and "The Memphis Blues" (published 1912, public domain, named only). Bessie Smith's "Downhearted Blues" is not named in the kit (only the year of her first records). No recording is included or required.
Hero art: tpt/_art/next/12-bar-blues-in-logic-pro/hero.png (vinyl record and headphones, no instrument), moved to art/hero.png; the cover shows it cropped to its drawn area, unchanged. It is not crowded or clipped, so the library fallback was not needed. Logged in tpt/_art/USAGE.md.

## Genre-study facts and sources (page 10, one row each)

Facts are paraphrased. Sources were consulted by web search on 6 Dec 2026 (snippets, not full articles); each should be re-checked once by QA.

| Fact on the page | Source | Link |
| --- | --- | --- |
| Blues took shape in African American communities in the Deep South around 1900; the Mississippi Delta (between the Mississippi and Yazoo rivers) is often named as its birthplace | PBS, The Blues: Road Trip (Delta); Britannica, "blues" | https://www.pbs.org/theblues/roadtrip/deltahist.html ; https://www.britannica.com/art/blues-music/History-and-notable-musicians |
| Blues drew on work songs and church music; 12-bar is the best-known form, 8- and 16-bar blues exist | Britannica, "blues" (Kids and main entry) | https://kids.britannica.com/students/article/blues/317706 ; https://www.britannica.com/art/blues-music |
| Handy born 1873 in Florence, Alabama; cornet player and bandleader in the Delta and Memphis | National Park Service, Lower Mississippi Delta Region; Encyclopedia of Alabama | https://www.nps.gov/locations/lowermsdeltaregion/wc-handy.htm ; https://encyclopediaofalabama.org/article/william-w-c-handy/ |
| Handy wrote "The Memphis Blues" in 1909 as a campaign tune; it was published in 1912 | NPS; Mississippi Today | https://mississippitoday.org/2023/09/27/1912-w-c-handy-memphis-blues |
| 1914: "St. Louis Blues" published (first edition Pace & Handy Music Co., Memphis, 1914); public domain | IMSLP; Library of Congress (general holdings, not re-checked) | https://imslp.org/wiki/St._Louis_Blues_(Handy,_W._C.) |
| Bessie Smith, born in Chattanooga, Tennessee; first Columbia recording session February 1923 (Downhearted Blues was her first single); "Empress of the Blues" | NPS; Britannica; DAHR (UCSB); NMAAHC | https://www.nps.gov/locations/lowermsdeltaregion/bessie-smith.htm ; https://www.britannica.com/biography/Bessie-Smith ; https://adp.library.ucsb.edu/names/104231 |
| Robert Johnson, born in Mississippi; recorded 29 songs in sessions in San Antonio (Nov 1936) and Dallas (June 1937); died 1938 | NPS; Britannica | https://www.nps.gov/locations/lowermsdeltaregion/robert-johnson.htm ; https://www.britannica.com/biography/Robert-Johnson-American-musician |
| Negro History Week launched February 1926 by Carter G. Woodson and the Association for the Study of Negro Life and History | Library of Congress; Britannica | https://blogs.loc.gov/bhm2022/about/ ; https://www.britannica.com/question/When-was-Black-History-Month-first-celebrated |
| February 1976: President Gerald Ford's message recognizing Black History Month; every president since has named February Black History Month | Gerald R. Ford Presidential Library blog; Library of Congress | https://ford.blogs.archives.gov/2024/02/01/recognition-of-black-history-month/ |

Points where sources differ slightly (the kit avoids them): Bessie Smith's birth year (1892 or 1894, not stated), the exact day of her first recording (15 or 16 Feb 1923, only "February 1923" stated), Robert Johnson's death date (13 or 16 Aug 1938, only "1938" stated) and number of surviving alternate takes (not stated). Ford's 1975 Black History Week message is not mentioned; the kit says only that he issued a 1976 message recognizing Black History Month. "The Memphis Blues" is not claimed to be the first or a strict 12-bar blues. Call and response is described in the deck notes as a pattern found in African American work songs, church music and the blues; no claim is made about its African origins (not sourced here).
No claim in the kit says Handy invented the blues, and "Father of the Blues" is not used.

## Tunes and years

None used. The only public-domain titles named: "St. Louis Blues" (1914) and "The Memphis Blues" (1912), as facts only.

## Numbers recomputed in gen.py --check

Bar = 240/BPM, 12-bar chorus = 2880/BPM, 36 bars = 8640/BPM (90 BPM: 2.667 s, 32 s, 96 s). Shuffle: long note 2/3 beat, short 1/3, off-beat later than straight by 1/6 beat (90 BPM: 0.444, 0.222, 0.111 s). Form: 8 bars I, 3 IV, 1 V. Chords: A7 A C# E G; D7 D F# A C; E7 E G# B D; B7 B D# F# A. Boogie bass in A, D, E. All 50 chorus-1 melody notes are in the A blues scale (A C D Eb E G), inside their call or response window, no overlaps; every response ends on A.

## Logic Pro features named (all real; version-specific ones hedged "if your version has it")

Software Instrument track, Chord Track (Global Tracks), Drummer and the Drummer Editor (Swing control, hedged), Bass Player (Session Player), Piano Roll (Pencil tool, double-click to add, triplet Snap/Division, hedged), Region parameters (Quantize, Q-Swing, hedged), Drum Machine Designer and Step Sequencer (swing or triplet rate, hedged), Live Loops, Flex Time, Smart Tempo (optional, hedged), automation (key command A), Mixer (X), File > Bounce > Project or Section (Command-B). Logic shows MIDI note 60 as C3 (stated on the pages). To confirm on a Mac.

## Packaging notes

Title is 80 characters (limit 80) and has no seasonal word; "Logic Pro" opens it. Price $9.00. 25 PDF pages + 20 slides. Grades 9-12. No AI wording anywhere. Cover and preview images were viewed at full size; in preview-3 the three page images sit side by side, each whole, with a margin on all sides, and on the cover the ribbons clear the title block by more than 40 px.

## Independent QA findings (6 Dec 2026)

Checks run: `python3 gen.py --check` passes; `python3 tools/tpt-validate.py tpt/118-12-bar-blues-logic` prints OK. All 25 PDF pages, all 20 slides and the 4 images (cover, preview-1..3, viewed at full size) were looked at: nothing clipped, overlapping or blank; preview pages are watermarked; cover reads at thumbnail size; no AI wording anywhere (PDF text grep); title is 80 characters with no season word; tags and subjects are accepted by the validator; 25 pages (1+8+15+1) + 20 slides = 45 matches UPLOAD.md and the cover. Git: `tpt/_art/next/12-bar-blues-in-logic-pro/` deleted (NOTES.md, hero.png), the INDEX.md line removed, the USAGE.md 118 line added, art/hero.png present: consistent.

Music, recomputed by hand: 12-bar form I I I I / IV IV I I / V IV I I in A (A7 D7 E7, 8+3+1 bars) correct; spellings A7 A C# E G (57 61 64 67), D7 D F# A C (62 66 69 72), E7 E G# B D (64 68 71 74), B7 B D# F# A correct. Bar 240/90 = 2.667 s, chorus 32 s, 36 bars 96 s; long 2/3 beat = 0.444 s, short 0.222 s, off-beat later by 1/6 beat = 0.111 s; the five-tempo tables (80-120 BPM) agree. Boogie bass 0-4-7-9-10-9-7-4 gives A 45 49 52 54 55 54 52 49, D 50 54 57 59 60 59 57 54, E 52 56 59 61 62 61 59 56 with correct names. Note lists: every bar sums to 12 thirds (call A 9 notes, response 1 8, response 2 6, call B 11, response 3 7 = 41 listed; 50 with the repeat of call A, which is 48 thirds later), all notes in A C D Eb E G, each response ends on A, the Eb always resolves up to E. MIDI 60 = C3 is how Logic labels it. Fade-out from 90.667 s (bar 35) to 96 s correct. Pacing: 3 class periods with 8 / 6 / 6 slides and the same pages in pacing guide, deck badges and cover; Class 2 is heavy (shuffle, drums, bass and entering 41 notes) but the pacing page offers 2- and 4-period variants. Rubric: 5 categories x 1-5 = /25, student/teacher average stated consistently. Logic Pro features named (Chord Track, Session Players/Drummer and Drummer Editor Swing, Bass Player, Piano Roll Snap/Division, Region parameters Quantize and Q-Swing, Drum Machine Designer and Step Sequencer, Live Loops, Flex Time, Smart Tempo, automation A, Mixer X, Bounce Command-B) are real and hedged where version-specific; nothing invented. Original melody only; no lyrics, no recording.

Facts (from the reviewer's own knowledge, not the builder's snippets): 1 Deep South c. 1900 and the Delta between the Mississippi and Yazoo rivers as "often named" birthplace: fine. 2 work songs, church music, 12-bar best known with 8- and 16-bar forms: fine. 3 Handy born 1873 in Florence, Alabama, cornet, bandleader, Delta and Memphis: correct. 4 "The Memphis Blues" 1912, written 1909 as Crump campaign tune: dates correct but "Handy published" is doubtful, because Handy sold the rights and it was published in 1912 by another firm (Theron Bennett), and a 1912 "Dallas Blues" by Hart Wand also exists; reword to "wrote" (see fix 1). 5 "St. Louis Blues" 1914, public domain: correct. (The source row above says "Handy Bros. Music Co., New York"; the 1914 publisher was Pace & Handy in Memphis. The kit does not print a publisher, so only this row is wrong.) 6 Bessie Smith, Chattanooga, first Columbia records February 1923, "Empress of the Blues": correct. 7 Robert Johnson, Mississippi, 29 songs, San Antonio Nov 1936 and Dallas June 1937, died 1938: correct ("two sessions" is loose, since each trip was several days; acceptable). 8 Negro History Week, February 1926, Woodson and ASNLH: correct. 9 Ford, February 1976, Black History Month message, every president since: correct. Source lines name real institutions (NPS, Britannica, Encyclopedia of Alabama, IMSLP, DAHR, Library of Congress, Ford Library) and carry no URLs in the product; acceptable.

NOTES (do not block): the genre table on page 10 is not in date order (the 1926 row follows 1936-1937); call B ends at the end of bar 10 so response 3 follows with no gap, although page 14 says a response starts after a gap (the rule is about the call's last bar and is true for call A); deck slide 1 subtitle repeats "Logic Pro project ... genre study in Logic Pro"; Class 2 workload.

## Re-review (6 Dec 2026, second independent QA)

Re-ran `python3 gen.py --check` (CHECK OK) and `python3 tools/tpt-validate.py` (OK). Looked at all 25 pages and 20 slides at low resolution and at cover.png and preview-1..3.png at full size: nothing clipped, overlapping or blank; previews watermarked; no AI wording (PDF text grep 0); title 80 characters, no season word; description (25 pages + 20 slides = 45) matches the product.

Fix 1 verified: page 10 row 1912 reads "Handy wrote 'The Memphis Blues' in 1909 as a campaign tune for a Memphis election; it was published in 1912." Slide 6 notes say "wrote 'The Memphis Blues' in 1909 (it was published in 1912) and published 'St. Louis Blues' in 1914". Both true. The sources table row now credits Pace & Handy Music Co., Memphis (1914): true. Fix 2 NOT fully done: the rows now run 1890s-1900s, Influences, 1873, 1912, 1914, 1923, 1926, 1936-1937, 1976, so 1873 (Handy's birth) still follows 1890s-1900s. Everything from 1912 on is in order.

All 9 facts re-read against my own knowledge and true: Deep South c. 1900 and the Delta "often named"; work songs/church music, 8-, 12-, 16-bar forms; Handy b. 1873 Florence AL; Memphis Blues 1909/1912; St. Louis Blues 1914 (PD); Bessie Smith, Chattanooga, Columbia Feb 1923, Empress of the Blues; Woodson/ASNLH Feb 1926; Robert Johnson 29 songs, San Antonio Nov 1936 and Dallas June 1937, d. 1938; Ford Feb 1976 message, later presidents. Source lines name real institutions. Music re-spot-checked: 12-bar form I I I I / IV IV I I / V IV I I in A (A7 D7 E7; A C# E G, D F# A C, E G# B D), 36 bars = 8640/90 = 96 s, bar 2.667 s, charts and bar lengths fine, pacing 8/6/6 slides over 3 periods, rubric 5 x 5 = /25, Logic features real and hedged. Not blocking: 1912 row wording begins with the 1909 writing date.

**Verdict: REJECTED**
1. Page 10 fact table is still not chronological: the 1873 row (Handy's birth) comes after "1890s-1900s" and "Influences". Move the 1873 row above the 1890s-1900s row (or otherwise order WHEN column ascending, with Influences first), in `gen.py`; rebuild, `gen.py --check`, validate, refresh PREVIEW/zip. Nothing else needs changing.
