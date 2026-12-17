# UPLOAD: Music Bingo Bundle (TpT 146)

Fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`. This is a **ZIP bundle** sold as an ordinary Digital Download (as 030 was before its native upgrade). It is a **GROWING bundle**: the Summer and End of Year bingo sets join later. The five member listings are not touched, re-uploaded or changed.

**Files to attach**
- Resource (digital download): `music-bingo-bundle.zip` (about 3.8 MB, 6 files, folder "Music Bingo Bundle - Hudson Beat"): `00 START HERE - Bundle Guide.pdf` (4 pages, built here) plus one folder per game holding that game's PDF, copied unchanged from tpt/103, 106, 107, 139, 144 (`gen.py --check` proves them byte-identical by SHA-256).
- Thumbnails, in order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 x 2000).
- Preview file: `music-bingo-bundle-PREVIEW.pdf`, 4 watermarked pages (guide: the five sets and folder map; a real Music Note Bingo board; a real Instrument Families Bingo board).
- Small zip, so no `build-product.py` hook is needed.

## 1. Title

```
Music Bingo Bundle | 5 Games: Notes, Symbols, Rhythm, Instruments | Gr K-6
```
(74 characters; the limit is 80. No holiday word.)

## 2. Description

```
Looking for music games that make practice feel like play, in more than one skill? This music bingo bundle gives you five ready-to-print bingo games in one download: students listen to a clue, find the answer on their board and cover it, so every call is a quick check on notes, symbols, rhythm or instruments. 150 different boards, calling cards with the answers, and nothing to prep except printing.

THE FIVE GAMES (227 pages of games, plus a 4-page start-here guide)
1. Music Note Bingo: Treble & Bass Clef, 44 pages, grades 3-6. Name notes on the staff in treble, bass and mixed clefs.
2. Music Symbols and Terms Bingo, 45 pages, grades 2-6. Dynamics, tempo words, repeat signs, articulation and notation symbols.
3. Rhythm Bingo: Quarter, Eighth and Half Notes, 42 pages, grades K-3. Clap and say simple patterns and rests.
4. Valentine's Day Music Bingo, 51 pages, grades 2-5. Rhythms, symbols and tempo words.
5. Instrument Families Bingo, 45 pages, grades 1-5. Strings, woodwinds, brass and percussion.

WHAT'S INCLUDED (one ZIP, one folder per game)
• A 4-page start-here guide: the five games with grades and page counts, which game fits which grade, a folder map and how to start
• 5 print-and-play PDFs, 231 pages in all with the guide
• 150 bingo boards (30 per game), no two alike within a game
• Calling cards with the answers, calling lists, teacher notes, how-to-play pages with variations and a tie rule, and blank boards
• Prints well in black and white

SAVE $8.25
Bought separately these five games cost $24.25. The bundle is $16.00, 34% off.

GOOD TO KNOW
• Each game is also sold separately in the Hudson Beat store; the bundle holds the same files as the individual listings, so skip it if you already own them all.
• This bundle GROWS: more bingo sets will be added, and the bundle price rises when a set is added. Buy now at the current price.
• Nothing to play or record: you call, students cover.
• No songs, lyrics or copyrighted characters.

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.
```

## 3. Grades

2nd, 3rd, 4th, 5th (TpT allows four; K-6 is in the title and description). Members: 103 grades 3-6, 106 grades 2-6, 107 grades K-3, 139 grades 2-5, 144 grades 1-5.

## 4. Subjects and tags

- Subjects: Music, Instrumental Music
- Tags: Games, Activities, Centers, Printables (exact entries of `tpt/TAG-OPTIONS.json`)

## 5. Price (arithmetic)

103 $5.00 + 106 $5.25 + 107 $4.50 + 139 $4.50 + 144 $5.00 = **$24.25**.
Bundle price **$16.00**: $8.25 off, 34.0% (target 30-35%; $24.25 x 0.66 = $16.01). Multiple-license price $16.00.
**Growing bundle rule:** when a set joins, add that set's price x 0.66 (rounded to .00/.50) to the bundle price: e.g. a $5.00 set adds $3.50 (new price $19.50), a $4.50 set adds $3.00. Update `MEMBERS` and `PRICE` in gen.py, rerun `gen.py` and `--check`, then update this file and re-upload the bundle's own listing only.

## 6. Free preview and pages

Paid. Preview PDF 4 pages. "Number of pages or slides": 231 (4 guide + 227 game pages).

## 7. Before you click publish

- [ ] Run `node tools/tpt.js publish tpt/146-music-bingo-bundle --dry-run` on the Mac first.
- [ ] Release: no `release` file was written; the Manager releases after QA.
