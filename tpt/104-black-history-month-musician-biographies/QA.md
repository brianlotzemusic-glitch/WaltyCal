# QA: 104 Black History Month Music Biographies (second review)

## Findings
- `python3 gen.py --check` passes (8 readings, 48 questions with keys, 25 pages, preview 4, images 2000x2000, UPLOAD.md/tpt.json/FACTS.md ok).
- Joplin Q5 now reads "Besides piano pieces, what large work did Joplin write to show that ragtime could be serious music?" Key: "An opera called Treemonisha (published in 1911)." The reading says he "also wrote an opera called Treemonisha, published in 1911", so it is answerable from the text and no longer circular. Fixed.
- British spellings: grepped pdftotext of the product PDF, UPLOAD.md and tpt.json for travell/practis/colour/favour/honour/centre/theatre/-ise/-isation etc. None remain ("traveled", "Practice"-style US forms present; "Theater" used throughout). Fixed.
- All 25 product pages re-rendered at 70 dpi and viewed, including answer-key pages 20-23, thank-you and terms. Nothing blank, clipped or overlapping; page footers and cross-references (reading page, questions page, key page) are correct. No portraits, drawn instruments or notation anywhere.
- Answer keys recomputed: 1911-1899=12; 1927-1906=21; 1949-1930=19; 1955-1939=16; Ellington 1899-04-29 to 1974-05-24 = 75; 1964-1928=36; 1938-1934=4; 1965-1955=10. Timeline: first born Joplin; 7 alive in 1939; longest bar Anderson (96 yrs); 1890s births Still, Anderson, Ellington. Multiple-choice and short answers match the readings. All correct.
- Page counts in UPLOAD.md still match: 25 pages total, 8 readings, 8 question pages, 4 key pages, preview 4 watermarked pages. Cover says "25 PAGES".
- cover.png and preview-1..3.png viewed at full size, and the 4-page PREVIEW pdf viewed: legible, watermarked, no clipping. Notes only (not blocking): the two black badges on the cover overlap the red block's bottom edge and sit close under the Coltrane row; preview-1 has a large empty band below the cards.

**Verdict: APPROVED**

Required fixes: none.
