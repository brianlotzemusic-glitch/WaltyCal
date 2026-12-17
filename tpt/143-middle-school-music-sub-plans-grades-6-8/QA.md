# QA: 143 Middle School Music Sub Plans Grades 6-8 (second review, after fixes)

Independent review. Ran `gen.py --check` (only failure: "QA.md exists: not written by the builder", expected) and `tools/tpt-validate.py` (OK). Looked at all 32 PDF pages at low resolution, the 4 preview pages, cover.png and preview-1..3, and read UPLOAD.md, tpt.json and the text of the PDF.

## Previous rejections re-verified at full size
1. Page 30 (exit tickets): all five dashed boxes now end above the footer rule; nothing crosses the footer or the "Page 30" label or is cut by the page edge. FIXED.
2. Page 2 "About the facts": no mention of SOURCES.md; reads "No recordings, lyrics or present-day artists are used" (true: Maple Leaf Rag is named as a 1899 publication only, no lyrics). FIXED. grep of the PDF text for SOURCES, AI, handmade, hand-checked, classroom-tested, QR, website, video, speaker, projector, computer: no hits.

## Rules
- Sub needs no device, recording, singing, playing or notation reading; every script says "Music skills: None". Day 5 listening is silent classroom sounds. No notation anywhere.
- Original or public domain; no brands, characters, lyrics. No AI-disclosure line. Title 68 chars. Subjects and tags are in the option files (checked). Price $8 is within the sub-plan range.
- Description matches the product: 32 pages = 1+1+1+1+20+5+1+1+1; the page map in UPLOAD.md section 9 matches the PDF; preview PDF pages (3, 9, 12, 28) match its description. Standard closing lines present (rating, follow). No bundle line, which is acceptable: this is not a monthly bundle and none is queued for it.

## Answer keys recomputed by hand (all match)
- Day 1: forms Song1 AABAB, Song2 ABCBCDCA (4 different), Song3 ABA, Song4 ABACA, Song5 AABBACCDD (A x3); rondo = Song 4, ternary = Song 3; 1B: B D F A E C; syllables 7, 5, 7, 7, odd line = 2; reading A/A/A.
- Day 2: reading A/A/A; cue lengths 35, 15, 75, 15, 20 = 160 s music, 20 s silence; 2A is marked as judgment.
- Day 3: reading B/A/C; 3A D G B E H A F C; Part B luthier, recording engineer, composer, stage manager, librarian; 84 x 5 = 420, +63 = 483, costs 110, profit 373, goal met by 23.
- Day 4: reading B/C/B; 4A I C M A I M A M C, counts 2/3/2/2 = 9; 4B D A E B C F C A C.
- Day 5: reading A/B/C; 5A C F E A D C B E A F; log answers: lights hum + truck far away (low), 2 long, hallway bell loud, pencil tapping high and soft.
- Timings: required steps 35/38/37/35/36, plus 5 optional = 40/43/42/40/41; match every script, the overview and the teacher notes.

## Facts
Hornbostel-Sachs 1914, steelpan (Trinidad and Tobago, 1930s-40s), gamelan (Java and Bali), taiko, djembe, tabla, sitar, koto, panpipes, shakuhachi; silent films with live musicians; late-1920s recorded sound; leitmotif and Wagner; Maple Leaf Rag 1899 (Joplin, public domain, AABBACCDD); R. Murray Schafer and the soundscape: all standard and correct.

## Visual
All 32 pages: no clipping, overlap, blank page or unreadable text. Cover reads at thumbnail size (music stand drawing is clean, NO PREP / NO TECH callouts, five day pills). Previews 1-3 and the 4-page preview PDF are watermarked and consistent with the product.

## Notes (non-blocking)
- Preview-2 says "five minutes of prep"; Teacher Notes say "about 10 minutes, once". Close enough to leave.
- Day 4 reading: "in the 1930s and 1940s" is accurate for the steelpan.

**Verdict: APPROVED**

## Re-check 2026-12-17 (cover hero replaced)
Change: the cover hero art was replaced (old art/hero image removed; cover.png, product and PREVIEW PDFs, gen.py and build files regenerated). New hero: a folder with five blue tabs numbered 1-5 (matching the five day pills Song Form, Film Music, Music Careers, World Music, Listening Log) and a pencil, replacing the music stand. Cover, preview-1..3, PDF page 1 and the PREVIEW PDF page 1 were viewed: no clipping or overlap, claims (5 days, 10 worksheets, 32 pages) match the product.
Checks run: `git diff --stat -- UPLOAD.md tpt.json` is empty, so listing text is unchanged. Product PDF compared with HEAD page by page (rendered): only page 1 (the cover) differs; every worksheet, key and teacher page is pixel-identical, same page count. PREVIEW PDF text is identical. The earlier content findings therefore still hold.

**Verdict: APPROVED**
