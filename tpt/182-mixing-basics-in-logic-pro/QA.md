# QA: 182 Mixing Basics in Logic Pro

Independent re-review (did not build), 28 Dec 2026, against TPT-FACTORY.md "QA checklist" and tpt/METADATA-GUIDE.md. Previous verdict was REJECTED (3 fixes); all three re-checked.

## Checked and OK
- QA.md moved aside, `python3 gen.py --check` run (no rebuild): CHECK OK. Outputs unchanged (all 19:10). QA.md restored, then overwritten with this review.
- Fix 1 (RATIO label): student page 13 at 110 dpi, previews 2 and 3 and the preview PDF show "RATIO 4:1 / 4 dB in gives 1 dB out" to the right of the plot, clear of the axis and gridlines. Fixed.
- Fix 2 (title slide): slide 1 strap now reads "LOGIC PRO PROJECT · CLASSES 1-3 · TEACHER INTRO DECK", no badge. UPLOAD.md says a Class badge on every slide after the title slide, with slide 4 "Classes 1-3". Both true (slides 2-22 all carry a badge; slide 4 reads "CLASSES 1-3").
- Fix 3 (diagram labels): deck-only drawings on slides 7, 9, 10, 13 and 16 now have labels about 16-24 px on a 1067 px slide (roughly the size of the bullet text); all legible. No overlaps or clipping. Other 15 slides flipped through at low resolution: clean, badges match classes.
- Deck numbers: curve passes (-40,-40), knee (-20,-20), (0,-15); the -8 dB input point plots at -8 unprocessed and -17 compressed (9 dB bracket), matching PDF page 13. Frequency map positions measured on a log scale: 100, 1,000 and 10,000 ticks and the band edges 60 / 250 / 500 / 2,000 / 6,000 fall where they should; ten octave ticks double from 20 Hz. Bands read SUB 20-60, BASS 60-250, LOW MID 250-500, MID 500-2,000, PRESENCE 2,000-6,000, AIR 6,000-20,000, same as the PDF EQ page. The "20k" end label is unambiguous (AIR band says 6,000-20,000 and the caption says 20 Hz to 20,000 Hz). Pan slide order Pad, Keys, centre trio, Guitar, Shaker matches the PDF stereo plan. Signal path order matches the PDF.
- Shared `tpt/_dmp2_common/dmp2.py`: `git diff` is 2 added lines in `verify_files()`. They skip only the "Class N slot" check for a title slide, and only when the kit sets `TITLE_SLIDE_NO_CLASS` true. `getattr(K, ..., False)` defaults to off; the only definition in tpt/ is this kit's gen.py. No other kit's behaviour can change.
- tpt.json claims literally true (46 = 24 + 22, 3 files in the ZIP, tags, subjects, grades, price). Page and slide counts, pacing minutes, the compression and octave numbers and the earlier-verified Logic Pro facts are unchanged (checked by `--check` and spot-reads). Cover, preview-1/2/3 (2000x2000) read at full size; preview PDF shows the 4 named watermarked pages.
- Minor, not blocking: slides 3 and 10 have empty space below the graphic.

## Sources checked
- support.apple.com/guide/logicpro/ (Use the Channel EQ lgcpbc219e52; Channel EQ lgcef1edc1d7 via search: Band 1 high-pass, Analyzer button)
- help.apple.com/logicpro-effects/mac/10.2/en.lproj/lgcef1bec9f3.html (Use Compressor) and support.apple.com/guide/logicpro-ipad/lpip028f49b8 (Compressor parameters)
- support.apple.com/HT208923 and support.apple.com/guide/logicpro-ipad/lpipdc1fd692 (ChromaVerb main parameters)
- help.apple.com/logicpro/mac/10.2.1/en.lproj/lgcp785a41c3.html and support.apple.com/guide/logicpro/lgcp785a41c3 (Bounce a project to an audio file)
- The Mixer key and aux behaviour pages did not load in the fetch tool. Those items remain hedged in the kit, so they are acceptable.

## Findings
None that block the listing.

**Verdict: APPROVED**
