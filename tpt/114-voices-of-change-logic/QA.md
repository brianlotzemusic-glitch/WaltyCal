# QA: 114 Voices of Change (Logic Pro spoken word project)

Status: independent QA review done (see Findings and Verdict at the end).

## Text sources (public domain: first published 1930 or earlier; none is reproduced in the kit, only listed on page 11)

Years and titles were written from general knowledge. QA (independent review) confirmed each from knowledge: all nine are first published in 1930 or earlier (Whitman's poem first appeared in the 1860 Leaves of Grass; Dunbar's "Sympathy" in Lyrics of the Hearthside, 1899). None is doubtful.

| Author | Text | First published | Where to find it |
| --- | --- | --- | --- |
| Thomas Jefferson and others | Declaration of Independence | 1776 | National Archives, Library of Congress |
| Elizabeth Cady Stanton and others | Declaration of Sentiments | 1848 | Library of Congress, Project Gutenberg |
| Frederick Douglass | "What to the Slave Is the Fourth of July?" (speech of 5 July 1852) | 1852 | Library of Congress, Project Gutenberg |
| Walt Whitman | "I Hear America Singing" | 1860 (Leaves of Grass) | Project Gutenberg |
| Abraham Lincoln | Gettysburg Address | 1863 | Library of Congress, National Archives |
| Abraham Lincoln | Second Inaugural Address | 1865 | Library of Congress, National Archives |
| Emma Lazarus | "The New Colossus" | 1883 | Project Gutenberg |
| Paul Laurence Dunbar | "Sympathy" (Lyrics of the Hearthside) | 1899 | Project Gutenberg |
| W. E. B. Du Bois | The Souls of Black Folk | 1903 | Project Gutenberg |

The worked example's 84 words are invented for this kit (student's own words, five phrases). No speech or quote by Dr. King appears anywhere; he is named only as the day's honoree and in the note that his speeches are copyrighted. No AI-disclosure line.

Hero art: tpt/_art/library/microphone.png (art/hero.png), logged in tpt/_art/USAGE.md.

## Findings (independent QA, 5 Dec 2026)

1. `gen.py --check` passes; `tools/tpt-validate.py` prints OK. Rubric: 5 categories x 1-5 = /25 (checked on page 21 and slide 18). Pacing: Class 1 = slides 1-8, Class 2 = slides 9-13, Class 3 = slides 14-20 (20 slides, each in one class; slide 4 carries "Classes 1-3"); student pages per class agree with the project sheet. Numbers recomputed by hand: beat 0.75 s, bar 3 s, 20 bars 60 s, voice window 48 s (6 s to 54 s); 100 words at 125 wpm = 48 s; high-pass -24.10/-12.30/-3.01/-0.26/-0.02 dB; compressor -6 dB peak at -18 dB threshold, 4:1 comes out at -15 dB; bed -12 to -18 dB = half the amplitude. All correct.
2. Rendered all 25 PDF pages, all 20 deck slides, the 4 preview pages' watermarks, cover.png and preview-1..3.png: no blank, clipped or overlapping text on any page or slide; footers and badges consistent. No music notation in this kit.
3. Public-domain titles/years (page 11 and table above) are all genuine and 1930 or earlier. No lyrics, no Dr. King quotation (named only as honoree and in the copyright note).
4. Logic Pro features named (Audio track, Record Enable, Cycle recording and take folders, Quick Swipe Comping, Command-T Split at Playhead, Channel EQ high-pass, Compressor with Threshold/Ratio/Auto Gain/Side Chain, DeEsser 2, Session Players, Loop Browser and Apple Loops, automation, Loudness Meter, File > Bounce > Project or Section / Command-B) are real, with version-specific ones hedged. Nothing invented.
5. Listing: title 73 characters; description page counts (25 + 20 = 45) match the PDF (25), deck (20) and tpt.json; tags and subjects are exact entries of TAG-OPTIONS.json and SUBJECT-OPTIONS.json; grades 9-12; no AI wording anywhere (PDF, deck, UPLOAD.md); zip holds the 3 listed files, no audio.
6. Notes (not blockers): on cover.png the tilted "3 CLASS PERIODS" banner lies close above the word "BED" in the blue tagline (nearly touching, no overlap); preview-2 and the preview-1 page images are deliberately cropped at the page's right edge.

**Verdict: APPROVED**
