# Art session brief (daily, has the Higgsfield connector)

Owner, 17 Nov 2026: "Feel free to use Higgsfield for future builds. I want these to look as professional as possible."
This session makes the illustrations for the NEXT products so the builders (who cannot generate images) can place them.
It only makes art. It never builds, QAs, releases or touches markers. Never touch `main`. Credits are the owner's: stay inside the caps.

## Steps
1. `git fetch origin shop-factory && git checkout -B shop-factory origin/shop-factory`.
2. Read `tpt/_art/README.md` (rules) and `tpt/_art/next/INDEX.md` (what is already made). Credit guard: call Higgsfield `balance`.
   If under 60 credits, add one LOG line saying so and STOP. Never buy credits, change the plan, start a trial or turn on auto-refill.
3. Work list = ONLY what the next shifts will actually build: first the top unchecked lines of `tpt/QUEUE.md` "Monthly Sub Plan Bundles" (the current priority: 3 a day;
   hero art for a month is its theme: the month's holiday or season as simple friendly objects, no text), then Logic kits and classroom items: count today's builds in `tpt/LOG.md` and take the top unchecked queue lines for
   the build slots still to come in the next 24 hours (the day owes 3 classroom products and 1 Logic kit; at most 4 items). Skip lines
   marked `[!]` or `[~]` and items already in INDEX.md (slug = title lowercased, words joined by `-`, at most 40 characters). Add a held
   product that a rescue is about to rebuild only if its LOG line says "needs art". Nothing for later days, nothing speculative: the owner
   does not want a library of what-ifs.
4. For each item write a one-line CONCEPT: one scene or object group that says what the product is, friendly and classroom-safe
   (Logic kits: studio gear, headphones, a laptop with an abstract waveform, no readable screen text). One subject, centred.
   KEEP IT SIMPLE (owner, 5 Dec 2026: "they tend to get a little crowded"): at most ONE main object plus at most TWO small supporting objects (never a pile of 4 to 6 items), nothing overlapping or touching another object, big empty space around everything. A single clear object beats a scene. Logic kits: one piece of gear (a laptop with a waveform, or headphones), not a whole studio.
   Not music notation, no staff, no note symbols, no text, no numbers, no brand or character names, no real people.
5. Generate with `generate_image_batch` (jobs_wait, groups of at most 12), model `gpt_image_2_5` (owner's choice, 5 Dec 2026; leave `variant` at its default, flare; about 0.75 credit an image), aspect_ratio `1:1`, quality `medium`,
   resolution `2k`, background `transparent`. Per item: 3 variants of the HERO concept (about 2.25 credits). FALLBACK (owner: "if it fails qc too many times, use 2.6"): if all 3 variants of an item fail step 6 and the one regeneration also fails, make that item's last 3 variants with `gpt_image_2_6` (same settings, about 1.75 credit an image) and note in NOTES.md that 2.5 failed QC; if 2.6 is needed for most items in a run, say so in the LOG line. A SPOT image only when a builder wrote
   `needs art: <subject>` in LOG. Prompt = the STYLE line below + the concept.
   STYLE: "Clean black ink line art illustration in a flat sticker style, uniform bold black outline, <concept>; mostly black outlines with
   white fills, and exactly one accent colour, icy blue (#4FA3D9), on a few shapes; no shading, no gradients, no textures; no text, no
   letters, no numbers, no musical notation, no staff, no musical note symbols; single centered subject, few simple shapes, nothing overlapping, wide empty margin on all four sides (at least 15% of the image);
   transparent background". Other seasons: change only the accent colour and name the hex (Thanksgiving rust #B5522B, Halloween
   orange #E8731A); winter and everything else icy blue.
6. Download each result (`curl` the result_url), view EVERY image at full size with the Read tool on a mid-pink background
   (`convert in.png -background '#f4d9d9' -flatten out.png`) so transparency and edges show. Reject any image with: more than three objects or any objects overlapping (crowded), text or numbers or
   notation anywhere, a malformed or wrong object (extra limbs or fingers, an instrument that is the wrong shape, fused shapes), art cut
   off by the image edge, a second accent colour, shading or gradients. Pick the best hero. If all three are bad, regenerate once
   (max 3 more); if still bad, record `no usable hero` and move on. Total cap 40 credits per run.
7. Save into `tpt/_art/next/<slug>/`: `hero.png` (and `spot-1.png` only if requested) (convert each with `-resize 1400x1400 -strip`, keep alpha),
   and `NOTES.md` (concept, credits used, what was rejected and why). Add one line per item to `tpt/_art/next/INDEX.md`:
   `- <queue title, first 70 chars> -> tpt/_art/next/<slug>/ (hero)`.
8. USE IT OR LOSE IT, every run before step 3: for each folder in `tpt/_art/next/` (a) whose product has already been built (a
   `tpt/NNN-*` folder with the same title exists) or (b) that is more than 3 days old, `git rm -r` it, delete its INDEX line, and count
   it as "unused" if the built product's folder has no `art/` directory. Say how many were unused in the LOG line. Read `tpt/_art/USAGE.md`:
   if more than a third of the art made in the last 7 days went unused, make art for only 2 items per run until that improves. Never add
   images to `tpt/_art/library/`; that library was a one-time batch and only shrinks.
9. Add one line to `tpt/LOG.md` (items made, credits used, balance left, unused discarded). Commit only `tpt/_art/` and `tpt/LOG.md`, push (fetch,
   merge, push on rejection; never force). Reply in 3 lines: items made, credits used, balance.


## Original art is made with Higgsfield (owner, 17 Dec 2026)
Claude is good at organising and assembling existing pieces, not at creating originals. Every original picture
(heroes, spot art, colour-by-note pictures, banners, logos) comes from Higgsfield. Claude may only lay out, type-set
and compose pieces Higgsfield already made. Do not draw originals as code/SVG.

## Colour-by-note sets
When a Color by Note set is in the next 24 hours of builds (QUEUE.md), make its nine pictures to
`tpt/_art/<slug>-color-by-note/` following `tpt/_art/animal-color-by-note/README.md`:
1. Line art: `gpt_image_2_5`, 4:3, 2k, medium, 2 variants per picture. Prompt: colouring book page, thick clean black
   outlines on pure white, no shading/grey/text, ONE cute subject, big simple closed shapes, few large areas, thin black
   frame border. Pick the cleaner variant (all spaces closed, no tiny spaces, nothing crowded).
2. Coloured copy: same model, the chosen line image as `image_references`, "fill EVERY enclosed area, no white, ONLY
   these five colours", name the colour of each part. Sky blue, ground green.
3. Save lines threshold-to-1-bit, then run `python3 -I tools/cbn_art.py LINES COLOURED OUT.json --palette ... --preview P.png`.
4. QC the preview sheet; redo any picture with white leftovers, merged regions or a wrong-coloured big space.
Budget about 25 credits per set.
