# QA: 140 Valentine's Day Color by Note (re-review after rebuild on the Higgsfield pictures)

Independent re-review. Nothing was fixed or rebuilt.

## Findings
1. `python3 gen.py --check`: CHECK OK. 27 worksheets + 27 keys, 642 regions, one symbol or letter per region, each inside its region, key colour = JSON colour. 58 PDF pages, preview 4 pages, fonts embedded, images 2000x2000, UPLOAD.md ok.
2. Banned words: pdftotext of both PDFs, UPLOAD.md, tpt.json and the .py sources contain no "generated", "AI" or "Higgsfield".
3. Level A initials: the map is W=whole, H=half, Q=quarter note, E=eighth, R=rest, with the in-picture word for the rest being "rest". Each initial belongs to one rhythm value, so two values on one sheet cannot share an initial. Q (quarter note) and the quarter rest (printed "rest" or "R") do not collide. The Level A how-to reads "Small spaces show the name (or its first letter): just color them." and the teacher page explains name or letter for level A. The reference page lists only the full names, which is fine because each initial is the first letter of a word printed elsewhere on the same sheet. Checked on hedgehogs (W in the two mouths = pink = whole, key pink) and owls (Q in the beaks = yellow = quarter, H in the gaps = blue = half), both matching the key picture and the `*-coloured.png`.
4. Decoded from the pictures, symbol/letter -> colour matches the key box and the key page, notation correct:
   - Tulips B (p26/35): A red, B pink, D purple, E blue, F yellow.
   - Gift box A (p9/18): whole purple, half yellow, eighth pink, quarter blue, rest red.
   - Hedgehogs A (p11/20).
   - Owls A (p12/21) and owls C (p48/57): purple, yellow, pink, blue and red all agree.
   - Stained-glass heart B (p25/34, zoomed): clef body F yellow, inner loops E red and A pink, C purple corner, all agree.
   - Heart balloon B (p23), cupcake C (preview): letters and clefs correct.
   The leaf and band colour clash in the source art is handled by a deliberate yellow recolour of tulip and owl leaves. The worksheet symbols and the key both use yellow.
5. Tulips foot: the lowest space (region 20) keeps its purple colour and key letter (D). Only the strip under the ellipse is printed black. All other region colours are unchanged versus `05-tulips-coloured.png`, apart from the yellow leaf recolour above. The key and preview thumbnail show the whole vase with a closed base.
6. Counts agree across cover ("27 WORKSHEETS"), preview-1 ("27 WORKSHEETS + 27 KEYS", "9 PICTURES, 58 PAGES"), preview-3 ("9 PICTURES", "54 pages of worksheets and keys" plus teacher, reference and terms), the teacher page, UPLOAD.md (1+1+1+18+18+18+1 = 58) and tpt.json (pages 58). The preview PDF has 4 pages and UPLOAD.md says 4.

## NOTES (not blocking)
- A blank band of about 1 inch sits between the key row and the picture on the worksheets.
- Level A key boxes say "quarter rest" while a rest space prints "rest" or "R". That is consistent on each sheet.

**Verdict: APPROVED**

Required fixes: none.
