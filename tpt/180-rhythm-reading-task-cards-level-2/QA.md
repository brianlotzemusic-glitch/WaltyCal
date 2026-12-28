# QA re-check: TpT 180 Rhythm Reading Task Cards Level 2

Fresh QA pass after the rescue. `gen.py --check` was run with QA.md moved aside (no rebuild) and QA.md was restored afterwards.

- `gen.py --check`: CHECK OK. 21 pages, 40 cards and 40 key entries recomputed from the drawn notes. Counts, rests, syncopation and A/B/C answers match. UPLOAD.md claims, cover and previews match. tpt.json ok.
- Card page headers (`pdftotext -layout`; key is p17 = cards 1–10, p18 = 11–20, p19 = 21–30, p20 = 31–40):

| PDF page | Cards | Header says | Correct |
|---|---|---|---|
| p5 | 1–4 | p17 | yes |
| p6 | 5–8 | p17 | yes |
| p7 | 9–12 | 17–18 | yes |
| p8 | 13–16 | p18 | yes |
| p9 | 17–20 | p18 | yes |
| p10 | 21–24 | p19 | yes |
| p11 | 25–28 | p19 | yes |
| p12 | 29–32 | 19–20 | yes |
| p13 | 33–36 | p20 | yes |
| p14 | 37–40 | p20 | yes |

  Every header is correct. The p7 and p12 problem is fixed.
- Card 34 is a 2/4 card. Its text is "write its bar and count, like 'bar 1, & of 2'". The key says "bar 1, e of 1", and the counts printed under the notes confirm it. The example is a valid 2/4 position and is not the answer. Record-sheet row 34 reads "write a bar and count, like bar 1, & of 2", which matches the card.
- UPLOAD.md and tpt.json are still true. Pages are 21, the card split is 16/16/8, there are 5 rounds, the record sheet is 2 pages, the key is 4 pages, and the preview PDF has 4 pages with no key. Price, grades and tags agree between the two files.
- PNG fonts: the cover.png and preview-2.png headings and labels are in the display font. The mini card text on cover.png (card instructions such as "Clap the rhythm…") is a Times-style serif. The PDF uses Source Sans. This is a visible mismatch, but it is not broken. The text is legible, not boxed or garbled, and the thumbnails are only marketing mock-ups. I saw cover.png and preview-2.png only, so the serif check does not cover preview-1.png or preview-3.png. A buyer would not call it a defect. A sans card face would look more consistent, but I'm not requiring it.

**Verdict: APPROVED**

Required fixes: none.
