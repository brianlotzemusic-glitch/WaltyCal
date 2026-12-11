# QA: 129 Music Exit Tickets (independent review)

## Findings
- `python3 gen.py --check` passes (40 tickets, 17 pages, preview 4 pages).
- Looked at all 17 product pages, the 4 preview-PDF pages, cover and preview-1/2/3 at full size. Nothing clipped, overlapping or unreadable; preview is watermarked; cover reads at thumbnail size.
- Answer keys recomputed from the drawings, not from gen.py. Rhythm: #1, #5, #9, #13, #17, #21, #25, #29, #33, #37 (bar sums and count labels, including dotted notes, rests and 6/8) all correct; #17 and #37 Q3 "No" correct (2 beats vs 3; 9 eighths vs 6). Notes: all letters re-read from staves; between/before/after questions and higher-note questions correct. Symbols and word meanings correct. Listening tickets rightly have no single answer.
- Notation: clefs, stems, flags, beams, rests and time signatures correct on pages, cover and previews. No tunes are used, so no public-domain issue.
- Counts agree everywhere: 40 tickets, 10 sets of 4, 10 per kind, 17 pages (cover 1, teacher 1, guide 1, tickets 10, keys 2, thanks 1, terms 1), keys on pages 14-15, grade bands 2-3 (sets 1-3, #1-12), 4-5 (sets 4-7, #13-28), 6-8 (sets 8-10, #29-40) across cover, previews, teacher page, UPLOAD.md and tpt.json.
- Listing: title is exactly 80 characters; description matches the product; no AI-disclosure line; price 4.00; tpt.json files exist, grades 2nd/4th/6th/8th, subject Music and tags are in the option files.
- Notes only (not blocking): preview-2 has a blank band under the title; ticket pages leave open space on several tickets.

**Verdict: APPROVED**
No required fixes.
