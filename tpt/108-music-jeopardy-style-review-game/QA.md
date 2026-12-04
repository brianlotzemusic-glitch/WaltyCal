# QA 108 Music Review Game Board

## Findings
- `gen.py --check` passes (25 questions + Final Round, 18 pages, preview 4 pages).
- Notation re-decoded by eye from 130 dpi renders: N100 G (2nd line), N200 C (3rd space, stem down at left), N300 E-G-B (bottom line, 2nd line, middle line), N400 middle C (1st ledger below), N500 F# (top line, sharp). Final = F-A-C-E (four spaces), spells FACE. All stems and sides correct.
- Rhythm re-counted: 100 half note = 2; 200 whole = 4; 300 half + quarter + quarter rest = 4; 400 dotted half = 3; 500 two beamed eighths (1) + quarter (1) + dotted half (3) = 5. All match the cards and key.
- Symbols: f = forte/loud; fermata over note; adagio = slow; start/end repeat signs drawn correctly; tie drawn between two same-pitch notes, curve on the side opposite the stems. All correct.
- Facts verified: strings/brass/percussion groupings, clarinet = woodwind, double bass largest and lowest bowed string, Tchaikovsky Nutcracker (1892), Beethoven Fifth (short-short-short-long), Vivaldi Four Seasons (born Venice), Joplin/ragtime, Bach born Eisenach 1685 (Bonn = Beethoven). All correct, one answer each, grade 3-6 appropriate, difficulty rises 100 to 500 in every category.
- Board 5 x 5 values 100-500 agree across board, tiles, blank board, score sheets, cards and key. Wager rule is clear (0 up to score, min 100 allowed, correct adds, wrong subtracts, floor 0, ties share). Page references (4, 5, 6-10, 11, 12-13, 14, 15, 16-17, 18) are correct.
- No "Jeopardy" or show name in the PDF text, preview PDF, UPLOAD.md, tpt.json or image metadata (grep clean); described as "quiz game show style".
- Listing: title 78 characters; subject Music and all 5 tags exist in the option files; 4 grades; price 5.00; disclosure line present on terms page and in description; US spelling; no brands. Description page counts sum to 18 including the cover. The `<this item folder>` text is in the internal "Before you click publish" checklist, not in the buyer-facing title or description, so it is fine.
- Cover and preview-1/3 look clean (cover note is G on the 2nd line with the stem up). Non-blocking nit: preview-2 ("How it works") has roughly the bottom quarter empty and the three steps at uneven heights.

**Verdict: APPROVED**
No required fixes. Optional: tighten preview-2 layout; "dotted bar lines" on card 400 could read "repeat signs".
