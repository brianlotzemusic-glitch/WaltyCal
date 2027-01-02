# QA: 192 Key Signature Task Cards

Independent review (did not build it).

## Findings
- `gen.py --check` passes (112 staves re-read, 40 cards, 15 keys, no placeholders, 14-page PDF, 4-page watermarked preview, 4 images 2000x2000).
- Rendered all 14 pages, the 4 preview-PDF pages and the 4 images; looked at card pages at 100-250 dpi.
- All 40 card answers recomputed from the drawn signatures (count of signs, clef, last sign, options) and matched on the card pages and on the answer-key pages 12-13. Choose-the-key slots: A2 B4 C2, each correct option is among one-sign neighbours; nothing ambiguous.
- Accidental positions correct in both clefs. Treble sharps F5 C5 G5 D5 A4 E5 B4, flats B4 E5 A4 D5 G4 C5 F4; bass sharps F3 C3 G3 D3 A2 E3 B2, flats B2 E3 A2 D3 G2 C3 F3. Student reference page and all cards agree.
- Level split 14/14/12 (cards 1-14, 15-28, 29-40) matches teacher notes, record sheets and images. Keys per level match the stated maximum sign count.
- Scoot: 5 rounds of 8 (cards 1-8 ... 33-40) match the card pages 5-9; table, arrows 1-8, "desk 8 to desk 1", record sheets (rows 1-20 and 21-40, labelled) and key page references (12, 12-13, 13) are consistent.
- pdftotext: no raw placeholders, no AI-disclosure or "handmade/classroom-tested" wording. Terms page and footer present.
- Listing: title 79 characters; price 4.50; tpt.json valid (4 grades 5th-8th, subject Music, tags all in TAG-OPTIONS); page count 14 and description match the PDF (counts 17/9/8/6 verified).

## Notes (non-blocking)
- UPLOAD.md section 8 and the "Files to attach" line say the preview PDF has "a Level 3 card page"; it actually holds the student reference, cards 1-8 (Level 1), cards 17-24 (Level 2) and the scoot directions. Internal text only; the PDF itself is fine.
- Cover mini-card 27 and preview-3 cards show "Major key: ____" / "Last sign: ____" / "Draw it, then write how many" lines; the real cards say "ANSWER ON YOUR RECORD SHEET". Illustrative only.
- Title says Gr 5-9 but TpT grade boxes are 5th-8th (four-grade limit; documented in UPLOAD.md).
- Answer-key entries 31 and 38 wrap to a second line; still readable.

**Verdict: APPROVED**
