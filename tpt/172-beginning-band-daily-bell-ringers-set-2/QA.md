# QA (re-review): 172 Beginning Band Daily Bell-Ringers, Set 2

## Findings

**Automated checks**
- `python3 gen.py --check`: CHECK OK. `python3 tools/tpt-validate.py tpt/172-...`: OK.

**Previous rejection ("Scale degrees in six keys")**
- FIXED everywhere. `grep` of gen.py, UPLOAD.md and tpt.json finds no "six keys". pdftotext of the PDF (page 3 and the preview image preview-2.png) reads "Scale degrees in four keys". Day 26 prompts are Ab, Eb, Bb, Ab, C, Eb, which is four distinct keys. gen.py line 1312 and UPLOAD.md Week 6 agree.

**Pages and images**
- Rendered all 40 PDF pages at 60 dpi and looked at them in sheets. Looked at `cover.png` and `preview-1..3.png` at full size. Nothing clipped, overlapping, blank or unreadable. Cover notation is right: the Ab scale has 4 flats and its labels are right, and the six interval answers match the notes. The previews are watermarked and show no key page.
- Page count (40), 30 days, 6 weeks, week topics, the scale/key names, the intervals (2nd to octave) and the clef pattern all match the pages and the listing.

**NEW false claim introduced by the rhythm-bullet fix**
- `UPLOAD.md` "Good to know" (and gen.py line 1775, which generates it) says rhythm reviews use "quarter, half and **whole** rests". No whole rest is drawn anywhere. I counted the drawn rests in build/resource.html: 59 quarter, 23 eighth, 2 half and 0 whole. The plan never uses the `WR` cell. The same bullet also leaves out the eighth rests that appear 23 times. A teacher counting rest types would find the listing wrong, which is the same kind of error as the one just fixed.
- Whole *notes* are correctly no longer claimed. Quarter, half and eighth notes, the dotted half and the dotted quarter + eighth are all present (the dotted quarter + eighth appears on many days; the dotted half on Days 4, 9, 13 and others). The meters 4/4, 3/4 and 2/4 are correct.

Nothing else new was broken.

**Verdict: REJECTED**

Required fixes:
1. Correct the rhythm bullet in `UPLOAD.md` ("Good to know") and in gen.py line 1775, which generates it, so that it names only the rests that appear: "quarter, eighth and half rests" (or "quarter and eighth rests, and one half rest"). Remove "whole rests". Then rebuild and rerun `gen.py --check` and `tpt-validate.py`.
