# Screen review, round 1: c12-eco-national-income-02 (Economics, "Two firms, equal GVA")

Runs looked at: `test/1280x720` (sheets 0-2, 36 screens), `test/390x844` (sheets 0-3, 38 screens), `test/360x640-wrong` (sheets 0-4, 51 screens), plus single shots `1280x720/34_4-0-end.png`.
All three `report.json`: finished, no errors, no overflow, no hidden, no size changes; all 4 asks found (8 taps in the wrong-first run).
This is round 1: there are no earlier rounds to check.

## What is fine

- Question card (s01) at 360x640: the stem and the five-row table fit in one screen above Sir's caption (`360x640-wrong/00_0-0-s01.png` to `06_0-0-s01.png`). The `eq` underline and the `ask` highlight land on the right words. The numbers column is right-aligned and level, and no number wraps. Item text wraps to two lines ("Value of Output of firm / Y") but is not cut off. It is the bank's wording, so leave it.
- Formulas (s03): both word formulas wrap cleanly at 360, and nobody shortened "Intermediate Consumption" (`11_0-2-s03.png`).
- Kunal's copy (s05 examine): all three lines fit on one row each at 360. The ✓/✗ boxes don't collide, and the wrong-first nudges read cleanly (`15_1-1-ask.png` to `21_1-1-s05-ok.png`).
- MCQ options (s07, s10) and tiles (s09) fit at 360. Option D of s10 wraps to two lines but stays tidy (`44_ask-s10.png`).
- No answer shows before its ask. The ₹ 150 / ₹ 550 lines come after s05, ₹ 750 after s07, ₹ 600 after s09 and ₹ 700 after s10.
- No Devanagari anywhere on screen. Figures are written as ₹, a space, the number, then "crore", and the minus is the − character.
- Known player issue, no lesson fix: the "Earlier boards · 3" pill sits on the sticky label "STEP 2: OUTPUT OF FIRM X" at 360 (`360x640-wrong/32_2-1-ask.png`). It is already in `pipeline/KNOWN-ISSUES.md` line 18.

## Problems

### 1. Step 3 opens on an empty board, and the tiles ask is set on an empty board (s08, s09)
- Screens: `360x640-wrong/33_3-0-s08.png`, `34_3-1-s09.png`, `35_3-1-s09.png`, `36_ask-s09.png` (sheet2/sheet3). Same at `390x844/25_3-0-s08.png` to `28_ask-s09.png` and `1280x720/24_3-0-s08.png` to `27_ask-s09.png`.
- Section "Sold at home" starts a fresh board. s08 writes only the heading "Step 3: Domestic sales" at 0.3. Then Sir speaks two more sentences with nothing written: the output went three ways, and Additions to Stock is the same as Change in Stock. Sir's "Look at the second formula" points at a formula that now sits on a collapsed earlier board.
- s09 then asks "What are the domestic sales of firm X (in ₹ crore)?" while the board shows only the heading. Output 750 is on an earlier board, and the exports and stock figures are inside the hidden question card.
- Fix: in s08, write the formula line when Sir says it, at about `"at": 1.1`: `Domestic sales of X = Output − Exports − Change in stock` (`write`, `wrap`). Take it out of the `ok:` lines of s09. Keep the figures line `= 750 − 100 − 50 = **₹ 600 crore**` at `ok:2.7`. The tiles ask then tests the figures and the stock sign, and no result shows early.
- If the planner wants the formula to stay the student's job: in s08 write at least the data lines Sir names, at about 1.1 and 2.1: `Output of X = ₹ 750 crore · Exports of X = ₹ 100 crore` and `Additions to stock (v) = Change in stock = ₹ 50 crore`.

### 2. "Both the firms" (s10) runs on an empty board for four sentences and the ask
- Screens: `360x640-wrong/42_4-0-s10.png`, `43_4-0-ask.png` to `48_after-s10.png` (sheet3/sheet4); `390x844/31_4-0-s10.png` to `35_after-s10.png`; `1280x720/30_4-0-s10.png` to `33_after-s10.png`.
- Section `firmy` opens a new board with no heading and no line. Sir talks through "many students stop here … no row for Y's exports or stock … second formula applies to Y", and then the MCQ opens over a blank board.
- The bank copy puts Y's two lines under the same "Step 3: Domestic sales" heading. Here they are cut off from X's working.
- Fix: move scene s10 into section `step3` (after s09) and delete the separate `firmy` section. The Step 3 heading and X's formula and ₹ 600 line then stay above, so the student sees the pattern to apply to Y.
- At 360 the Step 3 board would be at most about 8 short lines, which fits above the ask card. Also add one line at say 1 so the board moves while Sir talks, e.g. `heading`-style `write`: `Firm Y` (sm). Do not write anything that says Y's exports or stock are nil before the ask.

### 3. The marked result lines are written in the last moment before the board turns, so they are hardly ever seen (s05, s07, s10)
- s05: `GVA of Y = 700 − 150 = **₹ 550 crore**` [1] is at `ok:3.6`, i.e. 60% into the last ok line. No screenshot at any size shows it whole. `360x640-wrong/21_1-1-s05-ok.png` and `390x844/18_1-1-s05-ok.png` show only the line before it, and `1280x720/17_1-1-s05-ok.png` shows it half-written. The next shot is the fresh Step 2 board (`22_2-0-s06.png`).
- s07: `= 550 + 200 = **₹ 750 crore**` [1] is at `ok:2.7`. `390x844/24_2-1-s07-ok.png` and `360x640-wrong/31_2-1-s07-ok.png` show the formula without the figures line.
- s10: `Domestic sales of Y = Output of Y = **₹ 700 crore**` [1] is at `ok:2.6`. At 390 and 360 the next screen is the end board (`390x844/36_4-0-end.png`, `360x640-wrong/49_4-0-end.png`, "Earlier boards · 5"). The fourth mark of the question is never on a phone screenshot. Only the desktop shot catches it, under the end card (`1280x720/34_4-0-end.png`).
- Fix:
  - Move each result to the start of the line that says it: s05 `ok:3.6` → `ok:3.05`, s07 `ok:2.7` → `ok:2.05`, s10 `ok:2.6` → `ok:2.05` (s10's sentence line `ok:1.5` → `ok:1.1`).
  - Add a one-line bridge at the end of each ok_say, so the green or marked result stays on screen about 2 to 3 s before the next board or the end card, e.g. s05: "Ab ye 550 crore le ke firm X par chalte hain."; s07: "X ka output mil gaya, ab dekhte hain ye kahan gaya."; s10: "Ye raha chautha mark."
  - Also helpful: let the end scene keep the last board instead of opening a fresh one, if the schema allows it. If not, put the two answers on the end board (e.g. end title "Two firms: X ₹ 600 crore, Y ₹ 700 crore").

### 4. Given block: every value breaks away from "crore", and the Given column is twice as tall as it needs to be (s02)
- Screens: `360x640-wrong/08_0-1-s02.png` to `11_0-2-s03.png`; `390x844/08_0-1-s02.png` to `11_0-2-s03.png`.
- At both phone sizes the Given column takes half the width, so each item breaks as "Output of Y = ₹ 700 / crore", "Exports of X = ₹ 100 / crore", "Addition to stock of X / = ₹ 50 crore". Six items take 13 lines (about 240 px at 360). The To find box beside it holds two short lines and is mostly empty yellow.
- The board's own rule: a figure keeps its unit on the same line.
- Fix (lesson): join each value and its unit with non-breaking spaces in the `given` strings, e.g. `"Output of Y = ₹ 700 crore"`, `"Addition to stock of X = ₹ 50 crore"`. The value then moves as one piece ("Output of Y = / ₹ 700 crore").
- [player] note for KNOWN-ISSUES (no edit for this lesson): at widths ≤ 390, the given/asked block should give Given about 65% of the width, or stack To find under Given, when the asked list is two short lines.

Screen verdict: FIX

1. s08/s09: Step 3 opens on an empty board, and the s09 tiles ask has no data on screen. Write `Domestic sales of X = Output − Exports − Change in stock` in s08 at about 1.1 (out of s09's ok-lines; the figures line stays at `ok:2.7`). If not, write the data lines Sir names (Output of X ₹ 750 crore, Exports ₹ 100 crore, Additions to stock = Change in stock ₹ 50 crore).
2. s10: move the scene into section `step3` and drop the separate `firmy` section, so Y's working sits under the Step 3 heading with X's working above it, as in the bank copy. Add a small `Firm Y` line at say 1. Nothing that reveals Y's exports or stock before the ask.
3. s05, s07, s10: the marked results (₹ 550 crore, ₹ 750 crore, ₹ 700 crore) appear at the very end of the ok-say and vanish when the next board or the end card opens. The fourth mark is never on a phone screen. Move them to `ok:3.05`, `ok:2.05`, `ok:2.05` (s10 sentence line to `ok:1.1`) and end each ok_say with a one-line bridge, so each result stays on screen 2 to 3 s.
4. s02: put non-breaking spaces in the Given values (`₹ 700 crore`, etc.) so no figure is split from "crore" at 360/390. Add the narrow Given/To find column split to `pipeline/KNOWN-ISSUES.md` as a [player] item.
