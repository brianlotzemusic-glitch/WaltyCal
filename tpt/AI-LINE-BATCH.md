# AI-disclosure line removal: status (owner decision 4 Dec 2026: "Totally remove the AI line")

Tool: `python3 tools/remove-ai-line.py` (see its docstring). It edits gen.py, rebuilds, runs --check and proves every page of every PDF is
identical to the old build except the pages that carried the line (text equal after removing the sentence; pixel diff under 0.4%;
cover/preview PNGs pixel-identical). Nothing is committed by the tool.

## Done (committed, pushed 4 Dec 2026)
- Source and rebuilt files for 100 products + 6 ZIP bundles (030 074 091 093 096 099) + `tpt/_dmp2_common/dmp2.py` (constants now empty).
- Not done: **102** (Holiday Logic Pro Mega Pack): its own --check fails at HEAD because 095 is now live and must be added as a member
  (a content decision for the owner: member list, count, price); rebuild it with `python3 tools/remove-ai-line.py --force 102` afterwards.
- `tools/etsy.py` and the Etsy test mention AI: not touched (a different channel).
- The 'No AI art' / 'no AI-generated images' sentences in a few gen.py checklists and one credit line were left (they say there is NO AI art).

## Live listing descriptions (engineer's `fix: description`, 4 Dec 2026)
- CANARY RESULT (read 5 Dec 2026): PASSED 3 of 3. 001, 002, 003 show `reuploaded` (4 Dec 20:21-20:27 UTC): TpT answered each save (302) and
  `fix_verified.verified_on_public_page: true` (description 1550 / 1832 / 2123 chars, no AI line). 002's `reupload-failed` is the old 16 Nov file, not a failure.
- BATCH 2 queued 5 Dec 2026 (12): description-only (`files: none` + `fix: description`, their PDFs were already replaced with the AI-line-free versions on 4 Dec): 074 091 093 096 099 004 005 006;
  PDF + description: 077 081 007 008 (077/081 only had the picture fix replaced so far). Each next batch: 12, both lines.
  NOT possible: **030** (the Mac skips it: `tpt-bundle`, a native TpT bundle): its files and description need the owner or the engineer.
- (older) CANARY queued 4 Dec 2026: `fix: description` added to the markers of 001, 002, 003 only (all have a live `reuploaded` history; UPLOAD.md has no AI line).
  WAIT for the Mac's next run: read tpt/UPLOADER-STATUS.json (`reupload` replaced/failed) and tpt/_publish/*-fix-description.png and the items' `reuploaded` /
  `reupload-failed` files. If any canary fails: add no more `fix: description` markers and tell the planning session. If all three pass: add the directive
  to the next batches (never to 100, which is owner-removed), 12 per shift, and never write `reuploaded` yourself.

## Reupload queue (the Mac replaces 3 files per run; write markers in small batches; the cloud writes markers, never the Mac's files)
- Batch 1 queued 4 Dec 2026: the 6 bundles 030 074 091 093 096 099 and the products 001 002 003 004 005 006.
- Next batches (12 per shift, only when the previous batch shows `reuploaded`, never when `reupload-failed` is open):
  `python3 tools/remove-ai-line.py --mark-only <ids>`, then commit and push, one LOG line per batch.
  Remaining live products (91): 009 010 011 012 013 014 015 016 017 018 019 020 021 022 023 024 025 026 027 028 029 031 032 033 034 035 036 037 038 039 040 041 042 043 044 045 046 047 048 049 050 051 052 053 054 055 056 057 058 059 060 061 062 063 064 065 066 067 068 069 070 071 072 073 075 076 078 079 080 082 083 084 085 086 087 088 089 090 092 094 095 097 098 100 101 103 104 105 106 107 108
- Products not live yet (nothing to queue; their first upload uses the new files): 
- Live listing DESCRIPTIONS on TpT are edited by a separate uploader fix: do not rewrite release/reupload markers for that part until the planning session says it exists.
