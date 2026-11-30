# QA: 099 Logic Pro Project Pack, Volume 1 (ZIP bundle of 8 Logic kits)

Independent review; nothing in gen.py or the outputs was edited, so no rebuild was needed.

## Checked and passed
- `gen.py --check` OK; `tools/tpt-validate.py` OK; git shows only the new 099 folder (members and tools untouched).
- **Members:** QUEUE.md "Holiday Logic kits" lists, in order: Carol Flip, Lo-Fi Holiday Beat, Trap Nutcracker, Winter Soundscape, Holiday Commercial Jingle, 8-Bit Holiday, Sleigh Bell Groove, Snow Day Film Score (8th), then Eight Nights (063, 9th, Hanukkah). 031 036 040 045 048 053 057 061 are exactly the first 8 and each has `uploaded` and `release`. 061 is the right 8th; 063 is correctly left for Volume 2 / Mega Pack (it is a Hanukkah kit, not "winter" in the same sense, and is 9th in queue order).
- **Prices recomputed from each tpt.json:** 9+8+9+8+8+8+7+9 = $66.00. 30% off = 46.20, 35% off = 42.90; $44.00 is in range, ends .00, saving $22.00 = 33.33% (rounded 33.3%), chip floor = 33%. ($44.50 would be 32.6%; $44.00 is the nearest .00/.50 to 33%.)
- **ZIP:** extracted to an empty directory: 25 files (guide + 8 x 3). Every member file sha256-equal to the member folder source AND to the file in that member's own ZIP (24 of 24); each member ZIP holds exactly those 3 files.
- **Counts:** PDF pages 26+27+27+28+28+27+24+25 = 212; slides (python-pptx and deck PDFs agree) 15x6+14x2 = 118; guide 4; total 334 = tpt.json pages. Class periods 6x4 + 2x3 = 30. Every deck slide has speaker notes; every kit PDF mentions a /25 rubric and a worked example.
- **Titles:** the 8 member titles in guide page 2 and UPLOAD.md equal the members' UPLOAD.md titles (members' tpt.json has no title field). Bundle title is 75 chars, "Logic Pro" at char 1, no seasonal word.
- **Claims vs members' UPLOAD.md:** Logic Pro on a Mac (all 8); no MIDI keyboard needed (031 036 040 053 057 061); Winter Soundscape mic and keyboard optional; Commercial Jingle headphones and mic (built-in mic works); Snow Day Film Score phone optional with printable storyboards; "students make" lines match each kit's description; grades 9-12; 4 kits use PD tunes as note charts, the other 4 none. All true.
- **Metadata:** grades 4 (9th-12th); subjects Music, Computer Science - Technology, Music Composition (in SUBJECT-OPTIONS.json, not headings); tags Winter, Christmas-Chanukah-Kwanzaa, Project-based Learning, Projects, Activities all exact non-heading entries of TAG-OPTIONS.json (5 of max 6). The Christmas-Chanukah-Kwanzaa tag is honest: Jingle Bells, Silent Night, Deck the Halls and O Come, All Ye Faithful are Christmas carols, the description says so and offers non-religious options, and members 036, 040 and 053 carry the same tag. No Hanukkah or Kwanzaa claim is made.
- **Disclosure line** present in UPLOAD description and on guide page 4 (new wording). Standard closing lines present (no "Part of bundle" line applies). No sales or award claims.
- **Visuals:** viewed cover.png (full size top half plus thumbnail at 200 px: titles legible, no clipping, 8 covers uncropped, ribbon "8 PROJECTS / BUNDLE / SAVE 33%" and "$22.00 OFF" strip), preview-1, -2, -3 (2000 x 2000, text legible, previews carry no unwatermarked copy of paid pages beyond guide/real pages that are watermarked in the PDF), all 4 guide pages and all 4 PREVIEW PDF pages (one diagonal watermark each; page 3 Carol Flip note chart and page 4 Snow Day storyboard render correctly). Cover contains member-cover notation only at collage size; the members' own QA covers it at full size.

## Defects fixed by QA
None needed.

## Notes for the owner
- Members' tpt.json files carry no `title`; titles live only in UPLOAD.md.
- Bundle remains a ZIP (not a native TpT Bundle) per the Bundles section; the saving is "33%" while the queue says "about 30-35%".

**Verdict: APPROVED**
