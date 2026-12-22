# QA: 164 Note Naming Speed Drills, Level 2 (independent review, 22 Dec 2026)

## Findings
- `python3 gen.py --check`: CHECK OK (15 drills x 40, 600 key entries, 24 pages, preview 4 pages). `tools/tpt-validate.py`: OK.
- All 24 pages rendered and viewed (contact sheet, then 110-200 dpi on treble 1/2/3/4/5, bass 1/3/4, alto 3/4/5 and all three key pages, ledger reference, progress chart, teacher notes, student guide, terms). cover.png, preview-1..3.png and all 4 preview-PDF pages viewed at full size.
- Independent letter check (own pixel code, not gen.py): for all 600 notes (every drill, 3 clefs) found the staff lines and notehead centre and converted to a letter with bottom lines E4 (treble), G2 (bass), F3 (alto); all 600 letters equal the key entry for that cell number, including ledger-line notes up to 3 lines (staff steps -6..14). Accidentals compared by eye against the key cell by cell for treble 3 and 4, bass 4 and alto 4 (160 notes): all match (F#, Bb etc. correct, accidental before its own note). Spot-checked ledger counts at 600 dpi (treble 2 #31 F3 on three ledger lines, #33 B3 hanging below its C4 ledger line, #35 B5, treble 4 #6 C#6 on two ledger lines): correct.
- Conventions: every note in its own bar; accidentals only on steps -4..12 (up to 2 ledger lines); no key signatures or naturals; all stated on teacher notes, guide and drill pages. Stems correct (down on or above the middle line, up below, on the right/left edge as appropriate). Fine.
- Alto clef: proper C clef, cusp centred on the middle line (also on the cover and previews).
- Ledger reference (p4): all three clef strips (3 below to 3 above) and the table are correct (treble below C A F, above A C E; bass below E C A, above C E G; alto below D B G, above B D F); student-guide landmarks and "middle C" statements are correct. Violet letters mark the outside-the-staff notes.
- Progress chart: 3 clefs x 5 drills x 3 tries, scale 0-40, 30 line marked. Timing routine adds up to about 5 minutes (0:30+1:00+0:10+2:00+1:00 = 4:40). Page references: drills 6-20, keys 21-23, footer "Answer key on page N" and key "page N" labels all correct. UPLOAD page list totals 24.
- Listing: title is exactly 80 characters (counted), leads with the true searched words "Note Naming Speed Drills". Description matches the PDF (15 drills, 40 notes, 24 pages, 3 key pages). No AI line. tpt.json valid; subjects/tags same as live 043.
- Grade boxes 6-9 vs text 5-9: acceptable. TpT's form takes at most 4 grades (tpt/README.md "1-4"); precedent: live 043 uses boxes 5th-8th with "grades 3-8" in its title, 154 puts grade 8 in the title only. UPLOAD.md states the reason.
- Cover: type ("one-minute drills", "speed drills"), grade ("Grades 5-9") and a clear benefit (one-minute drills, ledger lines, sharps and flats, 3 clefs) are readable at thumbnail size; the picture is a real drill excerpt, notation checked (cover alto bars 26-35 agree with key: Gb, C, A#, Bb, Ab, C#, Eb, C#, D#, B).
- Previews: real student pages (treble 2, bass 4, alto 5), the reference and guide pages, row excerpts; no answer key anywhere; preview PDF has watermark, no key.
- Overlap with live 043: same skill family (043 levels 5-10 already have ledger lines, sharps/flats, mixed), but Level 2 is new content: different notes, 5 drills per clef x 40 notes, up to three ledger lines with accidentals up to two, no staff-only levels, accidental convention and timing routine. Honest follow-on; description says what it is.

## Notes (not blocking)
- preview-3 tile says "a new draw on every drill" (slightly odd wording).
- Teacher notes and description do not mention 043, so a buyer of 043 may not realise the skill overlap; fine as a stand-alone.

**Verdict: APPROVED**

Required fixes: none.
