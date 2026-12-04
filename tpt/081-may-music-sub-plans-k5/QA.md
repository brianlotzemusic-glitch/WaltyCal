# QA: 081 May Music Sub Plans K-5 (re-review of the label-box change)

Reviewed the uncommitted change on branch shop-factory. Product is LIVE, 48 pages.

1. Label boxes: KOTO, ERHU and SITAR boxes are identical (accent fill, black outline, rounded, black bold text) on pages 20, 22, 24 and 42, checked at 150 dpi. The earlier `{{S}}` bug is gone. Janggu, ukulele, flower, heart and sun drawings are unchanged. Pages 20, 22, 24 and 42 are the only pages with instrument pictures (the other pages that mention the instruments are text only).
2. Diff: `git diff --stat` shows gen.py, SOURCES.md, UPLOAD.md, QA.md, the regenerated PDFs, cover, previews and build files. pdftotext old vs new differs only in these places. (a) p2 month note: "labeled drawings" is now "labeled pictures", with a reflow. (b) p20, 22, 24 and 42: the label text KOTO/ERHU/SITAR appears where pictures were. (c) p24 instruction: "picture or label". (d) The right-column layout shifts on p24 and p42 are because the picture order is the same and only the images changed. 48 pages. Every changed sentence in UPLOAD.md and SOURCES.md is true:
   - Description: "each pictured and described on paper" is true for both drawings and labels.
   - Day 4 line: "janggu and ukulele drawings, koto, erhu and sitar name labels, flower, heart, sun" matches p22 exactly (8 cards).
   - Day 5 line: "match words to pictures or labels" matches p24.
   - SOURCES.md intro: accurately lists the two remaining drawings and the three labels.
   - SOURCES.md items 3 and 4: the drawing claims were removed. Koto and erhu facts are still sourced.
3. p24 match and p42 key agree. Word to picture: KOTO to the KOTO label, ERHU to the ERHU label, SITAR to the SITAR label, JANGGU to the drum, UKULELE to the ukulele, FLOWER to the flower. The lines on p42 end at the right targets.
4. `gen.py --check` fails only on "release exists" and "uploaded exists", as expected for a live product.
5. Cover.png and preview-1 and preview-2 are pixel-identical to HEAD; the cover has no sitar, erhu or koto drawing (it shows flowers, a fan and a drum). preview-3 differs only in the move-cards thumbnail (now labels) and the answer-key thumbnail. No old sitar, erhu or koto drawings remain anywhere. The PREVIEW PDF (4 pages: 13, 14, 15, 41) has no instrument pictures.
6. 50 dpi render of all 48 pages vs old: only pages 2, 20, 22, 24 and 42 differ. Nothing else shifted.

Advisory only (not a required fix): on p24, three of six matches are now a word matched to the identical word (KOTO, ERHU, SITAR), so those items are easier. This follows from the owner's requested change and the instruction wording is honest.

**Verdict: APPROVED**

Required fixes: none.
