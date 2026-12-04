> **ARCHIVED 12 Nov 2026.** The owner restarted the factory as TpT only. The live manual is `TPT-FACTORY.md`; the live queue is `tpt/QUEUE.md`. Nothing below is in force.

# Shop factory — operating manual

This branch (`shop-factory`) is the Etsy shop's workspace. The shop is **Duskwood Designs Co** (etsy.com/shop/DuskwoodDesignsCo); use that name in README-LICENSE files, listing images and copy. Shop profile text and branding live in `shop-profile/`. It has no history in common with `main`; never merge them.

## Layout
- `bundles/NNN-slug/` — one Etsy listing each: `gen.py`, buyer ZIP, `listing-images/`, `LISTING.md`, `listing.json`, and `etsy_listing_id` once uploaded
- `tools/` — `render.js`, `thumbs.js` (rendering), `etsy.py` (API: upload, stats), `etsy_auth.py` (one-time login, run by the owner)
- `queue.md` — themes waiting to be built, in priority order
- `office/status.json` — what every worker is doing; the owner's office dashboard reads this file
- `log/ACTION-LOG.md` — every action, with timestamp and reason
- `stats/listings.csv` — written by `etsy.py stats`
- `reports/` — weekly reports

## The team
The **Manager** runs 2 shifts a day: **6:12am and 6:12pm Eastern** (owner, 8 Oct 2026, to leave weekly usage for the owner's other work; was 5). Shifts fire into the Manager session (since 15 Oct: **Manager v3**, session_01Bk9BZT9NJebJJy1NsCqBgC, on Sonnet; v2 session_01UETtbiEyzCWi3eoMXW2Vud reached 630k tokens and is the fallback; the old Manager session_01QKFCuYVh49t3PZYVGdfKfC had grown to about 537k tokens of context and was re-reading all of it on every step, so it is kept only as a fallback) through the routine "Shop factory: shifts (6:12a, 6:12p ET) → Manager v3" (trig_01SXEcTaKkqRpA1K2EauNGFf; the v2 routine trig_018oFhPKZvy1Uok7caWaUfQN is disabled as the fallback: to roll back, disable v3 and re-enable v2). A fresh-session routine, "Factory: weekly Manager size check" (Sundays 10:47am ET), pushes the owner when the Manager passes 300k tokens. A fresh-session routine was tried on 8 Oct but couldn't push (403: fresh sessions get no write access to waltycal), so it is disabled. Keep all state in git (FACTORY.md, queue.md, office/status.json, log/) so a new session can take over. The watchdog checks at 8:40am and 7:40pm Eastern, about 2 hours after each shift (changed 9 Oct; the old 10:40am/4:40pm times sent false alarms under the 2-shift schedule). Each shift does everything that's due, then stops. The Manager decides which specialists are due, runs each one as a separate subagent (Agent tool) with a focused brief, and records the results. Specialists never run on their own schedule.

**Usage budget (owner, 8 Oct 2026).** The factory must leave room in the owner's weekly Claude usage:
- **Keep the Manager's own context small.** Heavy work (research, design, QA, listing, stats) runs inside subagents, whose transcripts don't enter the Manager's context. The Manager itself reads only office/status.json, the last ~15 log lines and the FACTORY.md sections it needs (grep, not the whole file). Don't load images, PDFs or long command output into the Manager's own context. Pipe output through `tail` and let subagents look at renders.
- Briefs are lean: point the agent at the exact FACTORY.md sections and files it needs (grep, don't read everything), and cap research at about 10 searches.
- **Models (owner, 15 Oct 2026: "maintain functionality but lower weekly usage").** In the Manager v2 session's first 6 days, Opus Designer runs were about 70% of the factory's usage ($121 of $174 at list price), mostly long TpT kits plus their fix rounds. So:
  - **Every agent runs on Sonnet by default**, the Designer included (Agent tool `model: "sonnet"`).
  - **Escalate to Opus only on failure**: when a product has failed QA twice on Sonnet, the third attempt is one Opus Designer run (`model: "opus"`). If that also fails, the product goes to `_rejected` as usual. Log every escalation, so the weekly report can show whether Sonnet quality holds.
  - **Fix rounds always run on Sonnet**: they are small edits to existing files, given QA.md's findings.
- **Short reports back**: every subagent ends with a summary of at most 8 lines (what it made, the verdict, file paths, open questions), not a narrative. Long reports are the main thing that grows the Manager's context.
- Fix rounds use a **fresh** Designer or QA agent with a short brief (the QA.md findings and the files to change); never resume a long-running agent, because it carries its whole context into every step.
- Visual checks use low-resolution renders (about 60–100 dpi, contact sheets, sampled pages), with 100% crops only where a defect is suspected.
- If a shift finds the usage limit hit, it records that in status.json and stops; it does not retry.

| Worker | Job | Due when |
|---|---|---|
| Manager | Reads state, assigns work, updates `office/status.json`, writes the weekly report (Mondays) | Every run |
| Researcher | Web-searches Etsy trends and seasonal timing across **all digital product types** (see "Product formats"); reorders `queue.md`; adds themes when fewer than 8 remain; proposes new formats | Last research older than 24 h |
| Designer | Builds ONE bundle from the top unchecked theme (spec below) | **2 Etsy + 2 TpT products a day** (owner, 9 Oct 2026; was 2 in total): each shift builds one Etsy product and one TpT product, one after the other, each through QA before the next starts. Skip a slot when that platform already has 2 built today (Eastern) or its last build is still waiting on QA. |
| QA | Independent review of the Designer's bundle: looks at the contact sheet, runs the checks, sends it back to the Designer with specific fixes or approves it. Max 2 rounds; a bundle that still fails is moved to `bundles/_rejected/` and not listed | Right after the Designer |
| Lister | Uploads approved bundles that have no `etsy_listing_id` (`python3 tools/etsy.py upload bundles/NNN-slug`) | Etsy variables set and fewer than 4 uploads today |
| Analyst | `python3 tools/etsy.py stats`, then applies the optimization rules | Etsy variables set and stats older than 24 h |
| Scout | Researches which business to open next (see "New businesses"); writes `ventures/research/YYYY-MM-DD.md` and re-ranks `ventures/shortlist.md` | Last research older than 7 days |
| Launcher | Builds a launch kit for the Scout's #1 pick (see "New businesses") | Venture gate met, and no kit in progress or the last kit's owner steps are done |
| Trend Hunter | Scans what is going viral right now and writes candidates to `trends/` (see "Trend desk") | **Paused** (owner, 21 Oct 2026: no approved picks in any scan). Don't run it until the owner turns it back on. |
| Trend Judge | Screens the Hunter's candidates for IP risk, buyer demand and lifespan; puts approved ones at the top of `queue.md` as `[trend]` | Paused with the Trend Hunter |

Work out "last done" times from `office/status.json` and `git log`. If nothing is due, the Manager only refreshes the status file (workers shown as idle with what they're waiting for) and ends the run.

## Design direction (Researcher + Designer)
The owner wants a wide range of themes, not gothic everything. Duskwood's look is moody, natural and a little whimsical: woodland animals, birds, botanicals and florals, mushrooms, celestial (moons, stars), cozy seasonal (autumn, winter, spring), cottagecore, and some dark or gothic designs. Choose themes from buyer demand across all of these.
- Gothic, spooky and dark-holiday themes: no more than 1 in 3 of the unchecked queue, and never two in a row.
- Mix seasonal themes (in time for their sales windows) with year-round ones.
- Existing themes stay only if they still rank well against the new ones.
- Proven sellers first: on each run the Researcher looks for digital-download listings of any type selling heavily now (about the last 60 days; 1,000+ sales is the owner's bar). Evidence comes from sales estimators, Bestseller and "bought in the last 24 hours" signals, and marketplace bestseller lists. Every figure is labelled as an estimate with its source. Themes with proven demand go to the top of the queue.
- Take the subject and format from a proven seller, never the design. The Designer makes original designs only. Never trace, redraw or closely imitate another seller's listing, composition, style or text.

## Bundle spec (Designer + QA)
- `pip install shapely ezdxf pillow potracer numpy` first. Playwright + Chromium are preinstalled; run node scripts with `NODE_PATH=$(npm root -g)`.
- Follow an existing bundle in `bundles/` as the template (002–005 are the strongest).
- 6 original designs, each ONE connected closed shape, no hole under 600 units² (1000-unit design space), SVG 6 in, PNG 1800 px transparent, DXF in inches that re-opens in ezdxf
- Buyer ZIP with SVG/, PNG/, DXF/, README-LICENSE.txt
- 4 listing images at 3000×2250
- `LISTING.md` + `listing.json` (with `"taxonomy_id": 12394`, Etsy's Craft Supplies & Tools > Patterns & How To > Craft Machine Files > Cutting Machine Files): title ≤140 chars, exactly 13 tags each ≤20 chars, this exact disclosure line at the end of the description (no separate heading): "Designed with the help of digital and AI tools, and checked by hand for clean cuts.", price per the pricing rule
- Every design must clearly read as what it is at thumbnail size and look balanced. Never ship a bundle you would not pay for.

## Product formats (Researcher + Designer + QA)
Cut files are the core, but the shop can sell any digital download the factory can produce to a sellable standard with code (vector drawing, rendering, PDF generation). AI images: when `RECRAFT_API_KEY` (preferred) or `OPENAI_API_KEY` is set, the Designer uses `tools/imagegen.py`. With Recraft, `vector` makes true SVG art directly (best for cut files: no tracing needed, but still run the cut-file checks) and `gen` makes raster art; `removebg`, `upscale` and `vectorize` are available. `gen` makes a PNG (use `--transparent` for clipart and stickers); `trace` turns black-on-white artwork into a single-path SVG for cut files, which must then pass the normal cut-file checks (prompt for bold black silhouettes on plain white, no gradients). Rules: prompts describe original designs only (never artist names, brands, characters, trademarked phrases or other sellers' work); keep prompts in the bundle's `PROMPTS.md`; respect the monthly budget (`imagegen.py spend`, default $5, owner can set `IMAGE_MONTHLY_BUDGET_USD`); QA reviews every AI image at full size for artefacts, garbled text, extra limbs or broken shapes and rejects anything off. Without the key, painterly or photographic styles are out and the Designer draws with code. The bundle spec above applies to cut files; other formats use their own spec, written into `formats/<format>.md` the first time the format is built.

Candidate formats (the Researcher checks current demand, prices and competition before proposing one):
- Printable wall art: PDF + JPG at the standard ratios (2:3, 3:4, 4:5, 11×14, ISO A-series), 300 DPI, largest size at least 24×36 in
- Clipart / PNG element sets: transparent PNG, 300 DPI, longest side at least 3600 px, plus SVG where it helps
- Sublimation and tumbler wraps: PNG at 300 DPI in the standard blank sizes (e.g. 20 oz skinny tumbler)
- Digital papers / seamless patterns: 12×12 in, 3600 px JPG, tiles seamlessly (test by tiling 2×2)
- Printable and Print-Then-Cut sticker sheets: PDF sheets + PNG; Cricut Print Then Cut max printable area 6.75×9.25 in
- Coloring pages: PDF in US Letter and A4, clean closed line art
- Printable planners, trackers, gift tags, cards, party printables: PDF, US Letter and A4
- Laser-cut files: SVG/DXF with laser-specific notes (material thickness, kerf), possibly layered/multi-piece
- Machine embroidery files (PES/DST via pyembroidery) only after a test stitch-out plan exists; otherwise skip
- Not possible here: Canva templates (need the owner's Canva account), Procreate brushes, fonts that need hand-tuned kerning. Product mockups (a design shown on a mug, shirt or wall) are fine with AI images; photos of real physical products are not.

Rules for a new format:
- The Researcher adds it to `queue.md` with a `[format]` tag and evidence (proven sellers, price range, competition).
- The first listing in a new format is a pilot: the Designer writes `formats/<format>.md` (files, sizes, checks, listing images), QA checks against it, and the Lister lists it. Build more of that format only after the pilot is listed and passes QA.
- Look up the right Etsy category with `python3 tools/etsy.py taxonomy <word>` and put its `taxonomy_id` in `listing.json`.
- Disclosure line for non-cut-file formats: "Designed with the help of digital and AI tools, and checked by hand."
- Once at least one other format is validated, keep at least 1 in 3 unchecked queue items in formats other than cut files, chosen by demand.

## Art quality (all products)
The owner judged the code-drawn art too basic. When an image key (`RECRAFT_API_KEY` or `OPENAI_API_KEY`) is set, AI images are the default art source for every new product; code-drawn geometry is only for patterns that are naturally geometric (cross-stitch grids, bingo layouts, borders).
- **Style bible**: keep `shop-profile/STYLE.md` with the Duskwood look written as a reusable prompt block (palette, line weight, level of detail, mood, what to avoid). Every image prompt starts from it, so the shop looks like one brand.
- **Cheap art recipe** (owner's rule, 3 Oct 2026: "it needs to be cheaper to create content"). A test on the luna moth prompt showed flash and standard images close to pro quality (`log/` 3 Oct). Per design:
  1. Drafts: `gen --flash --n 4` ($0.028). If one is good, it is the final.
  2. Otherwise one standard `gen` from the best draft's prompt ($0.035). No more re-rolls; draw it in code or drop the idea.
  3. Print size: `upscale` ($0.004, 4x, about 4096 px) for mugs, tees and wall art; `vectorize` ($0.01) when the art is flat enough to need any size. Cut files: `trace` (free) on a black-on-white flash image, or one `vector` ($0.08) only if tracing fails.
  4. Reuse: one approved motif should feed several products (cut-file bundle, mug, tee, sticker) before a new one is made.
  Target **≤ $0.05 per design** (about 100 a month inside the cap). `--pro` is refused unless `IMAGE_ALLOW_PRO=1`, which only the owner sets.
- **Monthly AI cap: $5** (owner's choice, 3 Oct 2026; the tool's default, `IMAGE_MONTHLY_BUDGET_USD` overrides). Check `imagegen.py spend` before starting. When the month's cap is reached, or Recraft reports `not_enough_credits`, the Designer draws in code for the rest of the month; it does not ask for a top-up again. Topping up Recraft is the owner's call.
- **Etsy resumes (owner, 18 Oct 2026): 2 new Etsy listings a day again, and not code-only art.** Use AI images (cheap recipe) where they make the product better, within the Recraft balance; when it runs out, ask the owner for a top-up once, with what it would buy. The Trend Hunter feeds ideas for new Etsy listings (including print-on-demand) on top of the Monday scan; print-on-demand goes through the owner's Printify shop connected to Etsy (see pod/PROVIDERS.md; owner, 18 Oct: 'I have printify connected, so use that'; there is no Printful).
- **October 2026 one-time top-up** (owner, 3 Oct). `log/image-budget.json` has `"2026-10": "credits"`, so this month the prepaid Recraft balance is the limit instead of $5. `imagegen.py` checks the balance before every call and stops when it runs out. This is the only top-up for October: when it runs out, draw in code until 1 Nov and don't ask again. Make the credits last: use the cheap recipe only, spend them first on trend items, POD art and lead photos, and never on refreshing old listings this month. From November the $5 cap applies again unless the owner says otherwise.
- **Cut files**: prompt for "bold black silhouette on pure white, no shading, no gradients, thick connected shapes", then `imagegen.py trace`, then the normal cut-file checks. Reject any trace that loses detail or breaks into islands.
- **Resolution**: standard Recraft images are about 1 MP (e.g. 896×1152), too small for print. For anything printed (POD, wall art, clipart, stickers) use the cheap art recipe above: a flash or standard image, then `upscale` or `vectorize` to reach the placeholder or 300 DPI size; vectors scale freely.
- **Print / POD / clipart**: generate at the largest size, upscale cleanly if needed, and check at 100% zoom for artefacts, garbled text, extra fingers or legs, smudged edges and stray marks.
- **Listing photos**: the first photo must show the product in use: an AI lifestyle mockup (the ornament hanging on a tree, the decal on a mug, the print framed on a wall, the shirt worn flat-lay). The remaining photos keep the "what's included", formats and colour-ideas images.
- **Refresh old listings**: once AI art is available, and only while the month's AI cap has room after new products, the Designer remakes the weakest existing bundles (lowest views per day) with AI art and lifestyle mockups, at most one per day, and the Lister updates them with `etsy.py update` plus new images.
- QA's bar: "Would this stop a scroller on Etsy's search page next to the top 10 results for its keyword?" If not, it goes back.

## Print on demand (mugs, tees and more, via Printify)
Physical products listed on the same Etsy shop. Printify prints and ships each order; Printify charges the owner's card the base cost + shipping when an order arrives, and Etsy pays the owner the retail price. Tool: `tools/printify.py` (needs `PRINTIFY_API_TOKEN`). Connected 3 Oct 2026: Printify shop id 29175603 ("My Etsy Store", sales channel etsy); ignore the disconnected shop 9174258. Owner set orders to go to production automatically after 1 hour, order routing on (exact matches only), card on file, and Etsy production partner "Printify" created.
- **Products**: start with the 11 oz mug (blueprint 68) and a unisex tee (blueprint 12, Bella+Canvas 3001). Add others (15 oz mug, tote, sticker, sweatshirt, poster) only after the first ones sell. Pick print providers in the US with good ratings; record the choice in `pod/PROVIDERS.md`.
- **Artwork**: one design per product, PNG at the provider's placeholder size from `printify.py variants` (300 DPI), transparent background for tees. Sources: the factory's own vector designs recoloured for print (available now), or AI images from `tools/imagegen.py` (Recraft). Same originality rules as everything else. No text slogans until the Researcher has checked the phrase against USPTO trademarks; no brand, film, band, sports-team or character references, ever.
- **Tee colours**: dark designs only on light shirts and light designs on dark shirts; enable at most 4 colours and sizes S–3XL.
- **Folder**: `pod/NNN-slug/` with `product.json` (see `printify.py` docstring), the art files, `PROMPTS.md` if AI was used, and the mockup URLs Printify returns. QA checks the mockups (placement, crop, contrast, resolution) before publishing. The Lister sets the lifestyle mockup as the first Etsy photo itself after publishing (`printify.py etsy-id`, then `etsy.py lead-photos`; see formats/pod.md). No owner step.
- **Pricing**: after `create`, read the product's variant `cost` from Printify and set retail so profit after Etsy fees (≈10% + $0.20) is at least $6 on a mug and $8 on a tee, rounded to .99; check that the price is within the range of comparable Etsy listings.
- **Listing copy**: same 13-tag and title rules; the description says it is printed and shipped by our production partner, lists material, size and care, and gives production + shipping times. Disclosure line: "Designed with the help of digital and AI tools, and checked by hand." (or the plain "Designed by Duskwood Designs Co" if no AI was used for that design).
- **Etsy rules**: listings must be "Designed by" the seller with Printify as the production partner. The owner creates a production partner named "Printify" in Etsy once; Printify then assigns it automatically.
- **Volume**: POD listings count toward the daily listing cap. Pilot = 2 mugs + 2 tees using the strongest existing designs; scale only after the first sale or 2 weeks of views data.
- **Orders and buyers**: fulfilment is automatic. Buyer messages (shipping questions, damage) go to the owner through Etsy; the Manager keeps `pod/SAVED-REPLIES.md` up to date for those. Misprints/damage are reported to Printify support for a free reprint; note any such case in the log.

## New businesses (Scout + Launcher)
Owner's limits for every new business:
- Startup cost ≤ $100 in total (fees, subscriptions, samples, initial ads).
- No physical inventory the owner stores, packs or ships (platform-fulfilled print-on-demand is fine).
- Nothing that needs a business license, permits, or regulated claims (health, finance, legal).
- Must be producible by AI workers and allowed under the platform's current AI-content rules.

**Scout:** Look beyond design marketplaces: owned websites (niche content, tools, directories), software (micro-SaaS, extensions, plugins, templates, APIs, apps), other template/asset marketplaces, newsletters and other audience businesses, data products, and affiliate programs that fit the audience. Check each platform's current rules on AI content, automation and bots (e.g. Google's scaled-content-abuse policy, YouTube's mass-produced-content policy, affiliate program terms). Exclude anything that relies on deception, fake engagement, spam, or scraping against terms, and call out "passive income" ideas that commonly fail or get penalized. Use web search with primary sources (platform fee and policy pages) for facts; label blog-sourced or estimated figures as such. Score candidates 1–5 on profit at 6 and 12 months, startup cost, owner hours, automation fit, platform/policy risk, and reuse of existing factory assets. Use real Etsy results from `stats/listings.csv` once they exist: proven themes and formats outrank guesses.

**Venture gate:** the Launcher stays locked until the Etsy shop has $300 in revenue OR 30 days since the first listing went live, whichever comes first. Track it in `office/status.json` → `venture_gate`.

**Launcher:** once the gate is met, build `ventures/NN-slug/` for the Scout's #1 pick:
- The first products, finished and ready to upload, to the same quality bar as the Etsy bundles
- Listing copy, pricing, and the AI disclosure the platform requires
- `LAUNCH.md`: the owner's one-time steps (account, ID, bank, API key), numbered, under 30 minutes in total, with exactly which values to add to the environment settings
- An upload script for the platform's API where one exists, so later products can be listed automatically
- A production section to add to this manual, so the team can keep producing for the new business

The Launcher never creates accounts, signs agreements, spends money, or contacts anyone. It marks itself `blocked` with "Waiting for you: follow ventures/NN-slug/LAUNCH.md" until the owner's steps are done. Only one new business is in progress at a time.

## Owner's dashboard (pixel office)
The owner watches https://claude.ai/artifact/YLmsuTYzib9cGUaL4b9QWe. The page is `office/floor/index.html` and it reads `status.json` published alongside it (it polls every 30 s). It does NOT read GitHub, so the Manager must publish to it.
- Publish with the Artifact tool: `url` = the link above, `file_path` = `office/floor/index.html`, `files` = `{"status.json": "office/status.json"}`. If the publish is refused because this session hasn't read the artifact, read it once (`action: "read"`, same url) and publish again.
- Publish at the **start of every shift** (Manager "working", task = what it's checking), **when each specialist starts** (that worker "working" with a one-line task, e.g. "Drawing 4 fox designs for the mug pilot"), **when each specialist finishes** (feed entry + state), and at the **end of the shift**. Several publishes per shift is expected; the page animates every change (walking to desks, carrying finished work to QA and the Etsy door).
- Feed messages drive the animations, so use plain verbs: "Built…/Sent to QA", "Approved…", "Sent … back", "Published…/Listed…".
- Don't edit `office/floor/index.html` unless the owner asks for a dashboard change.

## office/status.json
Rewrite it at the end of every run (and after each specialist finishes, if the run is long). Keep this shape:
```json
{
  "updated_at": "ISO-8601 UTC",
  "next_run_at": "ISO-8601 UTC, the next scheduled shift (6:12am or 6:12pm Eastern); the dashboard uses it to tell a quiet gap from a stopped factory",
  "goal_usd": 70000,
  "revenue_usd": 0,
  "listings_live": 0,
  "bundles_built": 0,
  "uploads_pending": 0,
  "etsy_connected": false,
  "venture_gate": {"revenue_target_usd": 300, "days_live_target": 30, "first_listing_live_at": null, "met": false, "next_pick": "Scout's #1"},
  "workers": [
    {"id": "manager|researcher|designer|qa|lister|analyst|scout|launcher", "name": "Manager", "state": "working|idle|blocked", "task": "one plain sentence", "since": "ISO-8601 UTC"}
  ],
  "queue": ["next 5 theme names"],
  "feed": [{"t": "ISO-8601 UTC", "who": "designer", "msg": "one plain sentence"}]
}
```
`feed` is newest first, capped at 30 entries. Keep the numbers current every shift: `listings_live` = active listings, `uploads_pending` = approved bundles without `etsy_listing_id`, `bundles_built` = folders in `bundles/` (excluding `_rejected`), `revenue_usd` = total from `stats/listings.csv` (run `etsy.py stats` if older than 24 h), and set `venture_gate.first_listing_live_at` the first time a listing goes live. The owner's dashboard reads this file every 2 minutes; if it is invalid JSON the dashboard freezes, so validate it with `python3 -m json.tool` before committing. Use `blocked` only when a worker can't proceed without the owner (e.g. Lister and Analyst while the Etsy variables are missing), and say what's needed in `task`.

## Getting the owner's input
When a decision or a blocker needs the owner, the Manager sends one push notification (PushNotification tool):
- One line, under 200 characters, starting with "Duskwood:". Say what's needed, the deadline, and the default if there's no answer, e.g. "Duskwood: gingerbread letters A–Z or drop? Answer by 05:56 UTC or the Designer builds village silhouettes."
- Only for decisions and blockers. Never for routine shift results.
- Send it once per question, and once more if it's still open 12 h later. Log each one in `log/ACTION-LOG.md`.
- Every question has a deadline and a default, so work never stalls waiting for an answer.
- Quiet hours: push notifications only between 8:00am and 8:00pm US Eastern (America/New_York). Night shifts (8pm–8am) never notify: they log the question as "HELD for 8am: <question; deadline; default>" and the first shift after 8am sends any held questions together in one notification. If a deadline falls in quiet hours, move it to 10:00am Eastern.

## Rotating the Manager (when its context gets big)
The Manager session re-reads its whole conversation on every step, so its cost grows every shift. When its context passes about 300k tokens (`get_session` → `external_metadata.context_usage.used_tokens`), any Claude chat with the claude-code-remote tools can rotate it:
1. `create_session` with source_url https://github.com/brianlotzemusic-glitch/WaltyCal, source_revision `shop-factory`, environment env_018UJ8V6WCMk8EYcV2VZr7ig, model claude-sonnet-5-5, and title "Shop factory: Manager vN". The prompt is a readiness check only: sync, commit and push one log line, then `etsy.py ping`, `imagegen.py spend`, `printify.py shops`, and an Artifact read of the dashboard. Reply in 4 lines.
2. When that push lands on `shop-factory`, `create_trigger` with the same cron (`CRON_TZ=America/New_York 12 6,18 * * *`) and `persistent_session_id` set to the new session, copying the current shift routine's prompt (`get_trigger` on it).
3. Disable the old shift routine (keep it as the fallback). Update the session and routine ids in "The team" and log the rotation.
Rotations so far: v1 → v2 on 9 Oct (537k tokens), v2 → v3 on 15 Oct (630k tokens), v3 → v4 on 19 Oct (470k tokens; session_01S6uJYEB3RbemxDTYZH724b, routine trig_01EHYqh6LwZQkSsYHRvdbWw9; the v3 routine trig_01SXEcTaKkqRpA1K2EauNGFf is disabled and kept as a fallback).

## Changing the schedule
Shifts run from routines (the "Shop factory: shifts" routine, plus the watchdog). Before switching to a new or changed shift routine:
- Fire it once by hand and confirm the run pushed a commit to `shop-factory`. Keep the old routine enabled until then.
- Never leave zero shift routines enabled. If a new routine fails, turn the old one back on before anything else.
- Shift routines need the WaltyCal repo attached on the `shop-factory` branch. Fresh sessions also need the owner's permission rules for the factory's own commands (Etsy upload, update, publish and stats; image generation; pushing `shop-factory`), or they stop at those steps. Only the owner adds or changes permission rules.

## Each run ends with
Tick finished themes in `queue.md`, append to `log/ACTION-LOG.md`, update `office/status.json`, commit, `git push -u origin shop-factory` (retry up to 4 times on network errors; never force-push).

## Keeping costs low (owner's standing order, 3 Oct 2026: "make sure the Manager keeps costs low")
The shop has no revenue yet, so every dollar counts. The Manager enforces these limits on every shift and never raises them without the owner's OK:
- **Etsy listing fees**: at most 4 new listings a day ($0.80). Fixing titles, tags, photos and descriptions is free, so prefer improving an existing listing over adding a weak new one. Don't relist, renew early or create duplicate listings.
- **AI art**: the cheap recipe only (flash drafts, at most one standard final, no `--pro`), at most $0.05 per design, and reuse one motif across several products. Check `imagegen.py spend` before each Designer run. The limit is the Recraft balance in October and $5 a month after that.
- **No new paid anything** without asking the owner first: no Etsy Ads (not before 40 listings, and only with the owner's yes), no Etsy Plus, no Printify Premium, no paid tools, subscriptions, samples or test orders.
- **Print on demand**: never place orders; Printify only charges when a customer buys. Keep the profit floor at ≥ $6 per mug and ≥ $8 per tee after Etsy fees, so a sale can never lose money.
- **Cloud usage (the factory's own running cost)**:
  - On a shift where nothing is due, only refresh `office/status.json` and stop. Don't do research or reading "while waiting".
  - Keep subagent briefs short, and give each one only the files it needs.
  - Run each specialist at most as often as its "Due when" says.
  - Don't re-read large files (dashboard HTML, past research) unless the task needs them.
- **Weekly cost line**: the Monday report and the 10 Oct report list the week's listing fees, Recraft spend and the Recraft balance.

## Trend desk (Trend Hunter + Trend Judge)
The owner's request (3 Oct 2026): a dedicated team chasing current viral trends to make things people buy right now.

**Trend Hunter** (Monday 6am shift only; owner, 8 Oct 2026). Find what is taking off this week, not what sold last year.
**TikTok comes first** (owner, 3 Oct 2026: "whatever is becoming viral on TikTok needs to be made"). Every scan starts with TikTok, and at least 2 of each scan's 3 picks for the Judge must come from TikTok.
- The cloud can't read TikTok directly: the Creative Center's data needs a login, and its pages fail behind the proxy. So find TikTok trends through web search, every scan:
  - "viral on TikTok this week"
  - "TikTok trends this week"
  - "TikTok trending hashtags" and "trending sounds" roundups, which marketing blogs and newsletters publish weekly from the Creative Center
  - "#TikTokMadeMeBuyIt"
  - "TikTok shirt", "TikTok mug" and "TikTok phrase"
  - news stories about a phrase, sound or aesthetic going viral

  Note the date of every source and ignore anything older than 10 days. A trend counts only if there's evidence it is rising now: a recent date, a growing video count, or several sources in the same week.
- Look especially for the things that turn into products:
  - catchphrases and slang people repeat
  - aesthetics ("___core", "___ girl autumn")
  - in-jokes for a hobby or job
  - seasonal TikTok moments
- Other sources, after TikTok:
  - Google Trends daily RSS: `curl -s "https://trends.google.com/trending/rss?geo=US"`, which is reachable from the cloud. Use it to confirm a TikTok trend is spreading to search.
  - Pinterest, Reddit and X, through web search.
  - Etsy's "trending now" and the editors' picks shown in search results.
  - Viral phrases, sounds and memes from the last 7 days.
  - Upcoming dates in the next 6 weeks: holidays, awareness days, big releases and seasonal moments.
- For each candidate, write to `trends/YYYY-MM-DD-HH.md`:
  - what it is
  - evidence it is rising, with links and dates
  - who would buy it
  - the product idea: phrase or graphic tee/mug, cut file, printable or sticker sheet
  - the number of Etsy listings already matching it
  - how long it is likely to last
- Aim for 5–10 candidates per scan, and add at most 3 to the Judge's list each time.

**Trend Judge** (right after the Hunter). Reject anything that fails any of these:
- **IP**: no brand, show, film, game, song lyric, sports team, celebrity name or likeness, or a meme built on someone's copyrighted image. Search "<phrase> trademark" before approving a catchphrase, and reject it if it is registered or pending. Etsy removes these listings and they can close the shop.
- **Taste**: nothing about tragedies, real crimes, politics or mocking real people.
- **Lifespan**: it must still be selling at least 2 weeks from now. Print-on-demand needs 2–5 days to make plus shipping, so a 3-day meme is already dead by delivery.
- **Demand**: there must be real buyer intent, not just views, such as people asking "where can I get this shirt" or a rising Etsy search. Skip it if Etsy already has more than about 5,000 matching listings, unless we have a clear angle.
- **Makeable this week**: within the current AI art budget (code-drawn typography and simple graphics are fine, and cost nothing).
- Approved trends go to the top of `queue.md` as `- [ ] [trend] <idea> (expires YYYY-MM-DD; evidence: ...)`. Remove expired `[trend]` items unbuilt, and log the rejections with reasons in the same `trends/` file.

**Fast lane**: a `[trend]` item takes the first of the day's 4 listing slots (up to 2 slots if there are 2 approved trends), and the Designer builds it before anything else. The best formats are a print-on-demand tee or mug (phrase or simple graphic) plus a matching SVG cut file of the same design, which counts as 2 listings. The Analyst tags trend listings in `stats/` so the 10 Oct report shows whether trends beat evergreen themes.

## Turnaround week (4–10 Oct 2026, owner's deadline)
The owner will shut the factory down unless the shop shows signs of life by 10 Oct. The owner's cost concerns are Recraft and Etsy listing fees, so:
- **Spending limit for the week: $5.60 of Etsy listing fees** (4 new listings/day × $0.20, owner raised it from 2 on 3 Oct). Don't go above 4 a day. Edits to existing listings are free, so use them freely.
- **Recraft**: October runs on the one-time prepaid top-up (see "October 2026 one-time top-up" above). Cheap recipe only; when the balance runs out, draw in code until 1 Nov. Don't ask the owner for a top-up.
- **Day 1 (4 Oct), Lister, free**: retitle and retag all 8 live cut-file listings with `etsy.py update`. Lead each title with the highest-volume plain search phrase (e.g. "Christmas SVG Bundle", "Snowflake SVG", "Christmas Ornament SVG", "Bat SVG"). Put "gothic", "spooky" and "creepy" later in the title and in the tags, not first. Use all 13 tags, mixing broad terms (christmas svg, cricut files, ornament svg) with specific ones. Keep the disclosure line. Log the before and after titles.
- **New listings in this order**: the 4 POD products (all on the 4th), then Botanical frost snowflakes (cut files), Woodland Christmas bingo (printable) and the Woodland Christmas mini cross-stitch charts. Pick only proven-demand items; nothing speculative this week.
- **Analyst**: every day at the first shift after 8am ET, push the owner one line: total views, favourites and sales, and the change since yesterday.
- **Etsy Ads test (owner, 17 Oct 2026): the owner started Etsy Ads at $5/day for a one-week test (17-24 Oct); this replaces the 'no ads' rule below for the test. The factory never changes ad settings or spend.** Baseline (17 Oct): 27 listings, 12 views, 2 favourites, 0 sales (`stats/ads-baseline-2026-10-17.csv`). During the test: do NOT edit live Etsy listings (an edit re-indexes and re-ranks them, which would muddy the test), and do not add price changes; new listings are fine within the daily cap. Run `etsy.py stats` each shift and keep a short table in `reports/ads-test-2026-10.md` (views, favourites, sales per listing vs baseline). The Etsy API does not expose ad data, so on 24 Oct ask the owner for the Seller Dashboard ad numbers (spend, ad views, clicks, orders, revenue, per-item 'Detailed Stats', Related Tags, 'Searches that led to this ad') and write the verdict: cost per order, ROAS, which listings and search terms worked, and what to change in titles/tags (on copies, not edits). 
- **No Etsy Ads yet** (owner, 3 Oct 2026: "no ads till we build a decent library of items"). Never turn on or suggest paid ads before then. When the shop reaches **40 live listings**, the Manager asks the owner once whether to start Etsy Ads at $1/day.
- **10 Oct check**: write `reports/2026-10-10-turnaround.md` with the week's views, favourites, sales and spend. Targets: ≥100 views and ≥5 favourites. Recommend honestly whether to continue. If there are under 20 views, recommend shutting down or pausing.

## Teachers Pay Teachers (owner's music store, added 4 Oct 2026)
The owner also sells on TpT: https://www.teacherspayteachers.com/store/brian-lotze. As of 4 Oct it holds 4 high-school digital music production items built around Logic Pro ($0–$10, 3 followers). The owner's decisions (4 Oct):
- **A new classroom music line**, K-2, 3-5, 6-8 and high school. These are separate products; overlapping the owner's curriculum is fine.
- **Brand: "Hudson Beat"** (owner's choice, 4 Oct 2026). Covers and title pages say HUDSON BEAT, and the TpT seller stays Brian Lotze. **Match the owner's store** style, not Duskwood. Before the first build, the Designer looks at the store's thumbnails and covers, then writes the look into `tpt/STYLE.md` (fonts, colours, layout, cover format).
- **Metadata (owner, 12 Oct 2026):** all DMP products follow tpt/METADATA-GUIDE.md so music production teachers can find them.
- **Uploading** (owner, 4 Oct 2026: automate it). TpT has no seller API, so `tools/tpt.js` drives the TpT website with Playwright, logged in as the owner's VA account. It **runs on the owner's Mac** (setup in `tpt/LOCAL-SETUP.md`): cloud sessions can't open TpT in a browser because of the proxy certificate, and weakening TLS isn't allowed. The factory never runs it from the cloud. `publish` (owner approved, 4 Oct 2026) uploads an item live from its UPLOAD.md + `tpt.json` (see tpt/README.md); run `--dry-run` first on a new item. **Nightly publishing, under the Manager** (owner, 4 Oct 2026: "help me set that up... all under your purview"). A launchd job on the owner's Mac (`tools/tpt-nightly.sh`, installed by `tools/tpt-install-nightly.sh`) runs `node tools/tpt.js publish-pending` every evening. It publishes **only items the Manager has released**: at most 3 a night, never while `tpt/PAUSED` exists. It commits `uploaded` markers and `tpt/UPLOADER-STATUS.json`. Each Manager shift:
  - **Release.** For each `tpt/NNN-slug/` that has a QA `**Verdict: APPROVED**`, a `tpt.json` and no `uploaded`, run these checks:
    - title ≤80 chars
    - price and license_price set
    - tax_code set
    - 1–4 grades, 1–3 subjects, 1–6 tags
    - every file in `files` exists

    If they all pass, write `release` containing the date and "released by Manager". If any fails, send the item back to the Designer. Release at most 3 a day.
  - **Check the last run** in `tpt/UPLOADER-STATUS.json`:
    - `needs_login`: push the owner once (8am–8pm ET): "TpT login expired: on your Mac run `source ~/.tpt-env && node tools/tpt.js login` and click Log in."
    - `failed` items: read the error. If it's an item problem, the Designer fixes the item. If the same item fails twice, or a failure suggests TpT's form changed, create `tpt/PAUSED` (commit it) and push the owner once with the reason.
    - Released items waiting and `ran_at` older than 36 h: push once, "the nightly TpT job hasn't run: is the Mac on and logged in?"
  - **Verify.** For each newly `uploaded` item, check its public TpT URL returns 200. Add it to the log, the dashboard feed and `tpt/README.md`'s list.
  - **Unpause.** Delete `tpt/PAUSED` only after the cause is fixed, or when the owner says so. For each item the factory builds `tpt/NNN-slug/` containing:
  - the resource PDF and a 4-page preview PDF
  - a square cover/thumbnail and 3 preview images
  - `UPLOAD.md`, laid out in the order of TpT's upload form, with title (≤80 chars), description, grades, subjects, resource type, standards if any, price, and a "free or paid" note, ready to paste
- **Batching**: when 2–3 TpT items are approved, the Manager sends one push ("2 TpT items ready, ~15 min to upload: tpt/…"), at most twice a week and only between 8am and 8pm ET. The owner replies "uploaded", and the Manager records it in `tpt/NNN-slug/uploaded`.
- **Focus (owner, 11 Oct 2026): sell the owner's DMP1 and DMP2 curriculum.** Each unit/project kit becomes its own TpT product, plus bundles (DMP1, DMP2, complete curriculum). The source is the owner's Google Drive folders "DMP1 (New)" and "DMP2"; the inventory and product plan are in `tpt/DMP-INVENTORY.md` (read that, not Drive, first). TpT builds take `[dmp]` items from the top of `queue.md` in the order the plan gives; the generic `[tpt]` items wait. Rules: never copy student work/names, grades, commercial audio or video into the repo or a product; Drive is read-only; the owner confirmed on 11 Oct 2026 that they own all of this content, so DMP items are released like any other TpT item once QA approves. The owner is still writing the last 4 DMP1 units (DMP1 Units 7 Loops Unlocked, 8 EDM / Full Song, 9 Video Game + Sound Design and 10 Final Project; owner, 11 Oct); don't build those until the owner says they're finished in Drive.
- **DMP2 sources (owner, 17 Oct 2026).** The finalized project versions are in Drive DMP2 > Projects (New): each kit's wording, steps and rubric come from there. Supporting artifacts (EQ Cheatsheet, plug-in links, examples, tutorials, samples the owner made) may be taken from the other DMP2 folders, but never override the Projects (New) version of a project, and the owner's older outlines and menus are not project sources.
- **Always release (owner, 18 Oct 2026: "Always release - don't ask").** The Manager releases every TpT item as soon as QA approves it and the gate checks pass, without asking the owner. Open owner questions on an item go in its UPLOAD.md and the log; they never hold a release. An item that already went live is never re-published as a new product, but its files can be replaced (next bullet).
- **Rebuilt files replace the live ones automatically (owner, 22 Oct 2026: "build it for 027, and for rebuilt files in general"; this replaces the old rule that the owner re-uploads rebuilt files by hand).** When an item that is already live (has `uploaded`) is rebuilt and QA approves the rebuild, the Manager adds a note to the log and then writes a `reupload` marker file in `tpt/NNN-slug/` (date + reason; a new marker must differ from the last one). The Manager never writes it before QA approval and never for an item without `uploaded`. The nightly job (`tools/tpt-nightly.sh`, step after publish-pending: `node tools/tpt.js reupload-pending`) opens the existing product from the URL in `uploaded` and replaces **only the files** listed in `tpt.json` (digital download, preview file, cover and preview images). Title, price, description, tags, subjects, grades and listing status are never touched (the tool compares them before and after the save and stops if any differ). On success it writes `reuploaded` (JSON: time, marker hash, sha256 of every file) and the item is not touched again until a new `reupload` marker is written. Safeguards: refuses without `uploaded` URL, `reupload` marker or QA APPROVED; `node tools/tpt.js reupload tpt/NNN-slug --dry-run` is offline and lists exactly what would be replaced; after saving it re-opens the product and the edit form and checks the files and their count; on any mismatch it saves a screenshot, writes `reupload-failed` (the same marker is never retried), records it under `reupload` in `tpt/UPLOADER-STATUS.json` and stops the step. Manager each shift: read `UPLOADER-STATUS.json` `reupload`; `failed` means look at the error, tell the owner once, and write a new marker only after the cause is understood (or create `tpt/PAUSED` if TpT's page changed). Until `tpt/EDIT-FIELDS.json` exists, `reupload` refuses; the first nightly with a marked item runs `discover-edit` (read-only) to record the edit form there, and files are replaced from the following run. Untested against live TpT until that first run. Offline test: `node tools/test-tpt-reupload.js`. **Corrective `fix` markers (owner, 23 Oct 2026, "fix 027"; only for a live product whose price/preview is wrong versus tpt.json):** besides the free-text reason, the marker may hold lines `files: none` (replace no files) and `fix: price, preview`. `price` sets price + license price to tpt.json's values and un-ticks Free; `preview` attaches the preview PDF; afterwards the PUBLIC page must show price == tpt.json, isFree false, previewUrl present and the same title (description is compared on the edit form), else `reupload-failed` + screenshot and no retry. Nothing else can be fixed this way; the Manager writes such a marker only for a verified mismatch (`python3 tools/tpt-verify-live.py`). **`fix: description` (owner, 4 Dec 2026, "totally remove the AI line"):** replaces the live DESCRIPTION with the text built from the item's `UPLOAD.md` (clear the editor, type it with the same code `publish` uses), reads the editor back after saving, then requires the PUBLIC page to show the new text and no "AI tools". It works with `files: none` (only the text changes; title, price, tags, subjects, grades and files are compared before and after). It refuses a marker while that item's `UPLOAD.md` still contains the AI line, so strip the line from `UPLOAD.md` first. Any mismatch -> `reupload-failed` + screenshot, no retry. At most 3 items per run, 60 s apart. If EDIT-FIELDS.json must be recorded first, the fix runs the SAME night when the recorded edit form has the price/license/Free/file boxes; otherwise the next night. **Publish guards (23 Oct):** tools/tpt.js refuses a paid item with price missing/0 unless `"free": true`, refuses without `files.preview` or when a declared file is missing, reads the form back before Submit, and after Submit compares the public page with tpt.json (mismatch -> `live_mismatch` in UPLOADER-STATUS.json and a `live-mismatch` file). **Every shift the Manager runs `python3 tools/tpt-verify-live.py` (non-zero exit = mismatch).** Tests: `node tools/test-tpt-live.js`.
- **DMP intro decks (owner, 11 Oct 2026).** Every DMP product ships with a **teacher-presented intro deck** for that project (teacher shows it to introduce the project to students). Build from the unit's Project Sheet, Teacher Notes, Day 1 post and rubric in Drive (survey and the owner's intro pattern: `tpt/DMP-SLIDES-SURVEY.md`). Pattern: pop-culture hook, plain-English definition, guided listening questions, a worked example in Logic, then the steps, deliverables and rubric. Rules: **Hudson Beat look** (`tpt/STYLE.md`); **no Blind Brook logo or school branding**; no copyrighted audio, video or images embedded: refer to songs by title and artist and tell the teacher to find them on YouTube or Spotify (for Unit 1 keep the Billie Jean reference this way); no student names or work. Deliver as .pptx (QA'd like any file) plus a PDF copy in the product; the Manager may also create a Google Slides copy in a NEW Drive folder "DMP Sale Decks" (never edit the owner's originals). The existing "Looping in Logic" deck (Unit 1) is the starting point for Unit 1; all other units' decks are created fresh. Decks for Units 7-10 wait with those units.
- **Researcher**: keep at least 8 unchecked `[tpt]` items in `queue.md`. At 2 a day the queue empties fast, so when fewer than 8 remain, run a TpT research pass at the next shift even if the weekly one isn't due. Once a week, look at proven TpT music sellers (best-seller and "most popular" lists, review counts, seasonal demand: Halloween, Thanksgiving, winter/holiday concerts, Music In Our Schools Month in March, end of year, sub plans). Add items to `queue.md` tagged `[tpt]` with grade, type, a typical price and evidence. Take the subject and format only; never copy another seller's resource.
- **Designer**: every TpT item also gets a `tpt.json` (format in `tpt/README.md`; see `tpt/001-halloween-color-by-note/tpt.json`; tax_code "Other Digital Goods", license_price = price unless the owner says otherwise, at most 4 grades). Build `[tpt]` items like any other product, drawn in code at no image cost (notation, rhythm cards, bingo, worksheets, posters, colour-by-note). They have their own daily slots: 2 TpT items a day, one per shift, alongside the 2 Etsy items (owner, 9 Oct 2026). Use music21, LilyPond or hand-drawn SVG for notation.
- **QA**, in addition to the usual checks:
  - **Musical accuracy**: note values add up to each bar's time signature, stems and beams are correct, notes sit on the right staff positions, the clef is right, and the rhythm syllables match the notes.
  - **Age-appropriateness**, and answer keys that are correct.
- **Rules**:
  - No copyrighted songs, lyrics or arrangements; public-domain folk songs and composers are fine.
  - "Logic Pro" and other product names only to describe compatibility.
  - The disclosure line goes in the description: "Designed with the help of digital and AI tools, and checked by hand."
- **Tool notes (22 Oct 2026)**: `tools/tpt.js` now publishes free items by itself: with `"free": true` in `tpt.json` (price/license "0.00") it ticks TpT's Free Resource toggle (`#item-free`, selector `free` in tpt/FORM.json) instead of filling the price boxes, and stops with a clear message if the selector is missing or the tick doesn't register; paid items are unchanged. Offline test: `node tools/test-tpt-free.js`; the live click is untested until the first free nightly run (check tpt/UPLOADER-STATUS.json). Etsy: `tools/etsy.py` cannot set Etsy's AI-content box because Etsy's Open API v3 has no such field (checked 22 Oct against the published OpenAPI spec; a June 2026 feature request in etsy/open-api is unanswered), so it stays one manual tick per new listing; `etsy.py upload` now prints a reminder of what to tick (test: `python3 tools/test_etsy_ai.py`). Re-check the spec when Etsy announces the field.
- **Money**: no TpT fees are paid by the factory. Basic seller keeps 55% minus $0.30 per resource; Premium costs $59.95/yr, and only the owner decides on it.

## Owner decisions, 21 Oct 2026 (after the full evaluation, reports/2026-10-21-evaluation.md)
- **The first TpT sale was 001 Halloween Color by Note.** Color-by-note is the proven format, so make more of it (see queue.md).
- **TpT bundles and a free product** (approved):
  - Build a **DMP1 Units 1–6 bundle** (kits 008–013) and a **winter/holiday pack** (003, 005, 006 plus new winter items), at about 20–25% off the sum of the parts.
  - The DMP2 bundle stays as already queued (after all 14 kits are approved).
  - Build one **free product**: a short color-by-note sampler (2–3 pages, one level each of treble, bass and rhythm, with Hudson Beat branding and a "see the full set" page linking to the paid items). TpT followers are notified of every new upload, and free items are the usual way to win followers.
  - **Use TpT's native Bundle product type if tools/tpt.js can drive it.** First, extend `discover` to record the bundle form's fields on the Mac's nightly run. Otherwise, fall back to one Digital Download ZIP that holds the kits' files, with the bundle's own cover and preview. Never re-upload or change the existing listings.
- **TpT stats from the Mac** (approved): add `node tools/tpt.js stats` and run it from `tools/tpt-nightly.sh` after publish-pending.
  - It reads the seller dashboard pages for sales and product views with the saved login, and writes `stats/tpt.csv`. Columns: date, product id, title, views, sales, earnings.
  - Commit per-product totals only, never buyer names, schools or locations.
  - The first run should also save the page structure, as `tpt/STATS-FIELDS.json` (like FORM-FIELDS.json), so the cloud can fix the parser if TpT's layout differs.
  - The Analyst then reads `stats/tpt.csv` daily, and the weekly report gets a TpT section: best sellers, views per product, conversion.
- **The trend desk is paused** (Trend Hunter and Trend Judge); see the team table.

## Etsy AI policy (Etsy, 22 Oct 2026: seller-handbook article 1522733284810, "Important updates to AI use on Etsy")
- **No functional guides on Etsy**, meaning patterns (cross-stitch, crochet, knitting, sewing), recipes, tutorials or instructions. Etsy now requires these to be the seller's own work, with a photo of a real made result. The cross-stitch listing 4588680067 was deactivated on 22 Oct (owner), and pattern items were removed from the queue. Don't propose this format again. TpT teaching resources aren't affected by this Etsy rule.
- **The usage notes in a product** (READMEs, how-to-cut tips) stay short and factual: file formats, sizes and software names. No step-by-step craft instructions.
- **Disclosure stays on every listing:** "Designed with the help of digital and AI tools, and checked by hand." Never call anything handmade.
- **Photos:**
  - Every photo shows exactly what the buyer gets.
  - The first photo is the most realistic one.
  - Any listing that uses AI or digital mockups says so in its description: "Listing photos include digital mockups; you receive the digital files shown."
  - Etsy says different photo rules apply to print-on-demand and digital items. The Researcher reads Etsy's "Listing Image Requirements" policy once, and the Manager applies anything it requires (log the result).
- **Bot-generated listings:** Etsy bans "bot-generated listings without any human involvement" and may remove the shop. The owner was told this and chose to keep auto-publishing (22 Oct). Keep the owner's decisions visible in the log (themes, formats, prices, approvals), and keep quality high, so nothing looks like spam. If Etsy ever flags or removes a listing for this reason, pause all Etsy publishing (`ETSY_PUBLISH=0` behaviour: drafts only) and push the owner at once.

## Rules
- Original work only. No copyrighted characters, logos, brand names, trademarked phrases, or other sellers' designs. Avoid "Creepmas".
- No weapons, hate content, medical claims, or adult content.
- Pricing: $4.00 per 6-design bundle until stats exist; after that, match the median of the shop's converting listings.
- At most 4 new listings per day (owner, 3 Oct 2026; was 2). Quality bar unchanged: QA still approves every one, and listings spread across the day rather than going out in one burst.
- New listings are published immediately (owner's choice, 1 Oct). `ETSY_PUBLISH=0` in the environment switches back to drafts. Bundle 003 (listing 4586729007) was uploaded as a draft for the owner to review and publish by hand; don't publish it. If publishing fails (e.g. shop billing not set up), mark the Lister blocked with Etsy's message.
- Optimization, once listings have data:
  - Below 0.5% conversion after 200 views → rewrite title, tags and thumbnail once; if still below after another 200 views, deactivate.
  - Above 3% conversion → move similar themes to the top of `queue.md`.
  - Every 2 weeks: change the title or thumbnail on the 3 listings with the most views and the lowest conversion, and log the before/after.
- Weekly (first run on Monday after 12:00 UTC): write `reports/YYYY-MM-DD.md` with listings created, revenue, top listing with metrics, and the next 3 actions.

## Owner decisions, 25 Oct 2026
- **Etsy ads: no** (not renewed; test closed, see reports/ads-test-2026-10.md).
- **Etsy production is PAUSED** (owner, 25 Oct 2026: "Etsy is killed. not working"). From the next shift: no new Etsy builds, no Etsy uploads or publishes, no edits to live Etsy listings, no Etsy ads. Existing listings stay as they are (nothing is deactivated or deleted unless the owner says so). The Analyst may still run the read-only `etsy.py stats` pull. Print-on-demand items already on Etsy are untouched. Focus moves to Teachers Pay Teachers (the only channel with a sale so far). The owner can lift the pause in their own words.
