# QA: 140 Valentine's Day Color by Note (rebuild on the nine pictures)

Independent review. Nothing was fixed or rebuilt.

## Checks run
- `python3 gen.py --check`: OK (27 worksheets + 27 keys, 642 regions, 415 symbols + 227 letters/names, one per region, inside it, key colour = JSON colour; PDF 58 pages, preview 4 pages, UPLOAD ok).
- All 58 pages rendered at 40 dpi (3 contact sheets) and looked at; cover, preview-1..3 and the 4 preview PDF pages looked at.
- Decoded from the picture and compared with the key page: Level A teddy bear (p10/p19: whole=yellow, half=pink, quarter note=red, eighth=blue, rest=purple; every space incl. ears, muzzle, held heart matches), Level A hedgehogs (p11/p20: all matched, incl. mouths, feet, flowers), Level A owls (p12/p21: head quarter=purple, eyes/beaks half=yellow, bellies whole=pink, hearts eighth=red, leaves yellow), Level B teddy (p28/p37: sampled staves read G, E, G, C, D, G, A: colours match), Level B owls (p30/p39), Level C hedgehogs (p47/p56: feet F=yellow, mouths and petals G=pink, C heart=red). Clefs, ledger lines (middle C, A5), stem direction, letters and rhythm names are correct in every one I read.
- No space with two symbols or none in what I looked at; letters and names sit inside their space, none touches ink (tightest: owl eyes and beaks, tiny ear spaces, rotated labels on the bear feet; all legible).
- Tulips and owls leaves: yellow, distinct from the blue/pink neighbours; key reads unambiguously.
- How-to: A "Small spaces show the name: just color them."; B and C "Small spaces show the letter: just color them." Level A wording matches its sheets (names printed); teacher page matches.
- Slivers turned into ink (two grass blades in hedgehogs, two ribbon ends on gift box): no visible gap on worksheets or keys.
- Counts agree: 9 pictures, 27 worksheets, 27 keys, 58 pages, preview 4 pages across cover, previews, teacher page (page map), UPLOAD.md (1+1+1+18+18+18+1 = 58) and tpt.json (58). Title unchanged (71 chars). Product code does not reference tpt/_art (gen.py has only a function named cover_art, no path; pictures come from the local art/ folder).
- No AI / Higgsfield / "artificial" in any PDF text or UPLOAD.md.

## Findings
1. UPLOAD.md (HOW TO USE paragraph, buyer-facing description) says "every key is generated from the same data as its worksheet and verified in code". This uses the banned word "generated" in product text. (The preview image footer says "built from", which is fine.)

**Verdict: REJECTED**

Required fixes
1. In UPLOAD.md description, remove or reword "generated" (e.g. "every key is built from the same data as its worksheet"). Re-run `gen.py --check`.
