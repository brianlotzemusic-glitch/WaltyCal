# QA: 107 Rhythm Bingo, Quarter, Eighth and Half Notes

Independent review. I did not build this product.

## Checks run
- `python3 gen.py --check`: CHECK OK.
- Rendered all 42 pages at 70 dpi and looked at each one. Looked at calling cards, boards and the key at 200 dpi. Looked at cover.png and preview-1..3.png at full size, and at all 4 pages of the PREVIEW pdf (watermarked, 4 pages).

## 1. Patterns and notation
- I decoded the glyphs and x-positions in the PDF itself, not gen.py's data, for all 480 board squares, the 24 calling cards, the calling list and the verification page.
- Every square and card adds to exactly 4 beats, with each event landing on the beat the previous one ends.
- There are 24 distinct patterns. Board, card, list and verification-page patterns all agree.
- The list syllables (ta, ti-ti, ta-a, shh, shh-shh) match the drawn glyphs on all 24 rows. The counts column is correct. The card syllables match what is drawn.
- Visible at 200 dpi: stems sit on the right edge of the heads, and the two beamed eighths share one beam with stems joined. The half note is open and the quarter note filled. The quarter rest has the correct shape. The half rest is a block sitting on top of the line.
- All stems point up. The key page states this as the one-line percussion-staff convention. I treat it as acceptable, not a defect.
- The clap-and-say key is correct. The patterns are suitable for K-3.

## 2. Boards
Recomputed from the printed boards:
- All 30 boards have 16 different patterns. 30 distinct sets and 30 distinct layouts.
- Each of the 24 patterns appears on exactly 20 boards, which matches the verification page. Each pattern lands in 16 different squares, on 1 or 2 boards per square.
- Across the 4 rows, 4 columns and 2 diagonals of every board, no pattern set is shared by two boards. That is 0 shared winning lines out of 180.
- The verification page counts match my recount for all 24 rows.

## 3. Simulation
10,000 games, all 30 boards in play, random order of the 24 calls, first line wins:
- Median 7 calls. 10th to 90th percentile is 5 to 9.
- Tie rate (two or more boards completing on the same call) is 28.3%.
- Both match the stated numbers (median 7; ties 28%; middle 80% 5 to 9).

## 4. Listing
- Title is 75 characters.
- Tags (Games, Activities, Centers, Printables) and subject (Music) are exact entries in the option files.
- Grades: 4 boxes (K to 3rd).
- Price $4.50.
- Page counts in the included list sum to 42: cover 1, teacher notes 1, how to play 1, key 1, list 1, verification 1, cards 3, boards 30, blanks 2, terms 1. The PDF has 42 Letter pages.
- Description matches the product, including the pages named in the printed index.
- Disclosure line present.
- US spelling. No brands or characters. Page and board page references in the text are correct.

## Non-blocking nits (not reasons to reject)
- Card #12 and #14: the rest or half rest starts very close to the 4/4 digits. It reads fine.
- Cover: the white edge of the rotated card at lower right is clipped flat, at the right side of card 2 and at the top of card 1. It is cosmetic.

**Verdict: APPROVED**

No required fixes.
