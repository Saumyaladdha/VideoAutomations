# Screen review, round 1: c12-geo-primary-activities-01

Runs looked at: `test/360x640-wrong/` (sheet0 to sheet4, 59 screens, wrong answer first), `test/390x844/` (sheet0 to sheet3, 46 screens), `test/1280x720/` (sheet0 to sheet3, 45 screens), plus single screenshots where the sheet was too small. All three `report.json` files say finished, with no errors, no overflow, no hidden items and no size changes. Every ask was found, including the wrong-first taps at 360. This is the first round, so there are no earlier fixes to check.

Note: the lesson was built at 18:31. `pipeline/player/blocks.css` and `runtime.js` changed at 18:36, so these test runs come from the older player (see fix 3).

## What works

- **The long question card (s01) at 360x640.** The two cases, the question and the highlights fit on one screen with nothing cut off (00 to 11). The underlines on the clue words stay clear of the next line.
- **The asks keep their evidence in view.** s02 and s03 keep the Case 1 and Case 2 text above the card (14_ask-s02, 24_ask-s03 at 360; 14, 21 at 390). s04 keeps all six of Kabir's lines with their tick boxes above the card (35_ask-s04, 37_1-0-ask). s07 keeps the Animals row in view.
- **No answer comes before its ask.** The naming lines (`ok:1.55`, `ok:1.75`), the c2fence/c2export underlines and the Main areas row (`ok:1.45`) all wait for the answer. The table is drawn by row reveals and is never shown in full early.
- **The 5-row compare table with long cells at 360 px.** In the stacked layout each basis is a band across the table and the two sides sit under it at 50/50. Cells of 64 to 113 characters wrap to 3 to 5 lines with no clipped words, and no teacher wording is cut. When the table grows taller than the board, the newest row stays on screen (46, 47, 48 to 50).
- **The examine block (s04).** The ticks and crosses line up with their lines at every size, and the wrong-first run shows the red-outlined boxes clearly (36_after-s04 to 40).
- **Options.** The s07 options run to 3 or 4 lines at 360 (51 to 56). The letters stay centred and the card still fits above the controls, so it is acceptable, because the lists are NCERT's own wording and cannot be shortened.
- **Language.** There is no Devanagari anywhere on screen. The board, cards and options are all in English.

## Problems

### 1. s07: Sir reads out the nomadic "Main areas" cell, but the board does not change. Important (board does not show what Sir says)
- Screens: 360 `48_2-2-s07.png` ("Africa se Mongolia aur Central China tak,"), `49_2-2-s07.png`, `50_2-2-s07.png`. 390 `38_2-2-s07.png` to `40_2-2-s07.png`. 1280 `36_2-2-s07.png` to `38_2-2-s07.png`. On all of them the board stops at the Animals row.
- Scene: s07, say line 2 reads out the whole nomadic list (North Africa to Mongolia and Central China, tundra region of Eurasia, South-west Africa and Madagascar). The only board item is `reveal rows [4]` at `ok:1.45`, so the nomadic cell is written after the ask, while Sir is saying the commercial countries. The cell is never written while Sir says it. The row cannot be revealed earlier, because a `reveal` writes both cells and the commercial cell is the answer to the ask.
- Fix [lesson]: move the dictation of the nomadic list to the moment the row is written. Cut say line 2 to a short bridge with no list, for example "Nomadic side ki list hum row me likhenge, pehle commercial side decide karo." In the `ok` reply, after "Ekdum perfect!", add one line before the countries: "Nomadic side par North Africa se Mongolia aur Central China, tundra region of Eurasia, aur South-west Africa aur Madagascar." Move the reveal to `ok:1.0` so the row is written as Sir starts the lists.
- Better long-term [player]: let `reveal` on a stacked compare table write one cell, for example `"cells": [[4,1]]`, so the known side can be written before an ask about the other side. Add this to `pipeline/KNOWN-ISSUES.md`.

### 2. The header of the stacked compare table changes its column widths when the first row is written. Blocking (a visible jump) [player]
- Screens: 360 `42_2-0-s05.png` → `43_2-0-s05.png`. 390 `32_2-0-s05.png` → `33_2-0-s05.png`. 1280 `31_2-0-s05.png` → `32_2-0-s05.png`.
- Scene: s05. When the table is drawn empty (`hold`), the two headings get auto widths, about 35/65, and "COMMERCIAL LIVESTOCK REARING" sits on one line. When row 0 is revealed, the columns snap to 50/50 and that heading jumps to two lines, so the table and everything under it shift.
- Cause: `pipeline/player/blocks.css` sets `.tb.stkd td{width:50%}` only on `td`. While all body rows are hidden, nothing fixes the `th` widths.
- Fix [player]: add `.tb.stkd table{table-layout:fixed;width:100%} .tb.stkd th{width:50%}`. Add a case to `pipeline/tests/all-blocks/` (a held stacked compare table, first reveal at 360x640) and confirm the header does not move. No lesson change is needed.

### 3. The "5 MARKS" label on the question card is cut off (390x844) or hidden (360x640). Blocking until the rebuild is checked
- Screens: 390 `00_0-0-s01.png` to `24_0-2-ask.png` show "5 M" past the card's right edge. At 360 (`00_0-0-s01.png` onward) the "COMPETENCY-BASED QUESTION · TEACHERS' BANK" chip fills the whole width and the marks are not visible at all.
- Cause: the long `source.label` chip pushes the marks text out. The shared player has had a fix since this build (`.qch .chip{max-width:64%;…ellipsis}`, blocks.css 18:36), but it is not in this `index.html`, which was built at 18:31.
- Fix [build/test]: run `build.py` and the three `test.js` runs again, then check that "5 MARKS" is fully visible at 360 and 390. If the chip now shows "COMPETENCY-BASED QUES…" cut off with an ellipsis, shorten the lesson's `source.label` to "CBQ · teachers' bank". This is a label, not bank wording.

### 4. s04: the board is nearly empty for the first three sentences. Important (empty board while Sir talks)
- Screens: 360 `31_1-0-s04.png`, `32_1-0-s04.png`. 390 `25_1-0-s04.png`, `26_1-0-s04.png`. 1280 `24_1-0-s04.png`, `25_1-0-s04.png`. Only the heading "WHICH SIDE?" is on the board while Sir explains the side test and introduces Kabir.
- Scene: s04. The only board item is the `copy` at `3.3` (the last sentence).
- Fix [lesson]: move the `copy` to `"at": 2.0`, so Kabir's lines appear as Sir says "Kabir ne nomadic herding ke column ke liye chhe phrases chune". It holds only Kabir's phrases, not the verdicts, so showing it earlier gives nothing away. Do not write the side test on the board: "old way / fixed place" would match Kabir's lines word for word.

### 5. s06: the "Earlier boards · 2" pill covers the two-line part heading (360x640). Minor
- Screen: 360 `45_2-1-s06.png`. The pill sits on "FIVE BASES, ONE ROW EACH · WRITE THE", and "ONE ROW" cannot be read. The heading wraps to two lines because the scene title is long (44_2-1-s06).
- Fix [lesson]: shorten the s06 title from "Write the three rows" to "Rows 2 to 4", so the heading is shorter. The pill overlap itself is already in `KNOWN-ISSUES.md` [player]; no new entry is needed.

## Notes (no change needed)
- The stacked layout puts each basis in a band row, so the header shows only "Nomadic herding | Commercial livestock rearing" and has no "Basis" column. This follows `schema.md` for long compare cells, and the basis is still written for every row, so the exam copy is complete.
- The row marks (✓1 ×5) collect in one strip at the foot of the table instead of beside each row. This is the shared `marksStrip` design, and the count is right (4 before s07, 5 after: 56_2-2-s07-ok at 360, 43 at 390). A tick in each band row would match "1 mark a row" better [player, optional].
- 360 `13_0-1-ask.png` and `23_0-2-ask.png` (390 `13_0-1-ask.png`, `24_0-2-ask.png`) show the ask card while it is still sliding in, with option C or B half hidden. The next screen shows it whole. This is only the animation.
- 360 `30_1-0-s04.png`: the pill sits on the last line of the question card for one frame, just before the board turns over. Known [player].
- End (`57_2-2-end`, `58_end`, 390 `44`, `45`): the end card opens while the trap list is still being written. This is already in `KNOWN-ISSUES.md` [player]; check it in the video.
- The 1280x720 run shows the usual phone-width column in the middle, the same as the other lessons.

Screen verdict: FIX

1. s07 [lesson]: Sir reads out the nomadic Main areas list over an unchanged board (360 48 to 50, 390 38 to 40), and the cell is written later, under the commercial line. Cut the list from say line 2. Say it in the `ok` reply as the row is revealed (move the reveal to `ok:1.0`). Long-term [player]: a single-cell `reveal` for stacked compare tables.
2. [player] The stacked compare table header jumps from about 35/65 to 50/50 when the first row is revealed (360 42→43, 390 32→33, 1280 31→32). Add `.tb.stkd table{table-layout:fixed;width:100%} .tb.stkd th{width:50%}` and an all-blocks test case.
3. [build/test] "5 MARKS" on the question card is cut off at 390 and hidden at 360. Rebuild with the 18:36 player and retest. If it is still cut off, shorten `source.label` to "CBQ · teachers' bank".
4. s04 [lesson]: the board is empty for three sentences (360 31 to 32, 390 25 to 26). Move the Kabir `copy` from 3.3 to 2.0.
5. s06 [lesson, minor]: shorten the title "Write the three rows" (for example "Rows 2 to 4"), so the two-line part heading is not covered by the "Earlier boards" pill at 360 (45_2-1-s06).
