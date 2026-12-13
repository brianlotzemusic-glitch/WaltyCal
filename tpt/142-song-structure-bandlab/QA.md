# QA review: Song Structure in BandLab (tpt/142)

Independent re-review after rejection for the unhedged name "Add Loop icon".

## Findings

1. Unhedged "Add Loop" removed everywhere. Case-insensitive search for "add loop" / "add.loop" across pdftotext of the product PDF (22 pp), PREVIEW PDF (4 pp), deck PDF (18 pp), the unzipped .pptx (all slide XML and all notesSlides XML), the product zip contents, UPLOAD.md and tpt.json found no "Add Loop icon" and no capitalised "Add Loop". Only generic lowercase "Add loops" remains (p.8 row label, slide 11 step 2: "Add loops from the loop library, or draw a Drum Machine beat"). Zip PDF, PPTX and deck PDF are byte-identical (md5) to the folder copies.
2. New wording reads sensibly and a student can finish the step. P.8 says the library is called BandLab Sounds with Loop Packs in the help pages, to open the loop library "if your version has it (for example BandLab Sounds or Browse Loops; the button's name and place vary by version)", browse Loop Packs, add the loop, drag or double-click on the web, look for Browse Loops on a phone. Slide 11 notes carry the same hedge and point to page 8, which is the quick reference page.
3. Other UI names checked. Verified in BandLab help or search excerpts: Download > Mixdown As (project menu); Drum Machine via Add Track, patterns A to H selector, click grid boxes; Rename Region (right-click or click the name, web only); Slice by right-click or S key, A key for Automation; BandLab Sounds, Loop Packs, Browse Loops (older/mobile name, hedged as version-dependent); Loop control at a region's top right (third-party sources plus BandLab web UI, hedged "if your version has it"). Names with weaker public sourcing (Metronome arrow, tempo box, three-dot track menu Rename, Mix View, Settings icon on phone) are all hedged "if your version has it" or "check yours", and the page carries a version note.
4. No numeric Studio limit stated: the only limit language is "BandLab may limit the tempo range, so check that your version accepts 120 BPM". No section-marker feature is claimed; sections are labeled by renaming regions or on the printed form map. Grep for marker, "up to N", maximum, "N tracks" found only the project's own 32-bar sums and class-period timings.
5. Counts agree: product PDF 22 pages (pdfinfo), deck 18 slides, 22 + 18 = 40 = tpt.json "pages". 32 bars x 4 beats = 128 beats at 120 BPM = 64 s (2 s a bar), consistent on p.8, slide 3 notes and the plan pages. "Page N" references (e.g. page 5, 8, 14) match the pages they point to, and gen.py --check validates them.
6. `python3 gen.py --check` printed "CHECK OK" with no errors and no QA.md complaint.
7. Minor, not blocking: tpt.json zip_contents lists bare filenames while the zip puts them in a folder "Song Structure in BandLab - Hudson Beat/". This does not affect upload.

## Sources (verified by me)

- Local: pdftotext -layout on the product PDF, PREVIEW PDF and deck PDF; unzipped .pptx slides and notesSlides; unzipped product zip (file list and md5 against folder copies); grep of UPLOAD.md, tpt.json, gen.py, dmp2.py; pdfinfo page counts; `python3 gen.py --check`.
- BandLab help center (via search excerpts, no bypass): Downloading Mixdowns and Tracks (help.bandlab.com article 115002959774); Using the Drum Machine (115002959894); Renaming and Deleting Regions (57253403645849); Slicing and Merging Regions (57252800910745); Using Automation (360021039314); BandLab Sounds (360018942593 and 55149984867097).
- BandLab blog and third-party guides: blog.bandlab.com how-to-use-loops and how-to-use-drum-machine; muzketier.nl Looping Regions in BandLab and Dropping Samples and Loops (Loop icon at region top right, Browse Loops naming).

**Verdict: APPROVED**

Required fixes: none.
