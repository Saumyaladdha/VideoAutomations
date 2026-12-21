# Screen review, round 1: c12-math-determinants-01

Runs checked: `test/360x640-wrong` (sheets 0–4, 49 screens), `test/390x844` (sheets 0–3, 38 screens), `test/1280x720` (sheets 0–3, 37 screens). All three `report.json`: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes; every ask found (360 run taps the wrong option first at s03, s05, s08, s09 and recovers). First review round, so there are no earlier fixes to check.

## What works

- **Question card (s01–s02).** The full case and all five sub-part lines fit on 360x640 without scrolling (00–06). Sir's underlines and highlights sit on the right words. The card folds into "Earlier boards · 1" when part (i) starts.
- **Matrix lines (s04).** The `\mat{5,3,1;…}\mat{x;y;z} = \mat{160;190;250}` line and the `A = …, X = …, B = …` line both fit at 360 with room to spare (360 17–18, 390 14–15). Brackets are matrix brackets, `|A|` uses bars, and nothing is mixed up.
- **Part (ii) and the cofactor lines (s05–s07).** These lines fit at 360. The small `(−1)^{2+1}\det{3,1;2,4}` line has a clean determinant (360 30–32). The validator's "three = on one line" warnings for s04[5], s06[3], s07[1], s07[2] cause no screen problem: each line fits on one row at 360.
- **The pick in s08 (adj figure).** The pick works. The dashed cells, the gold −5 in the cofactors and the green −5 after the answer are all clear. The ask card never covers either grid (360 35–39, 390 28–31).
- **Hidden answers.** No answer is on screen before its ask:
  - the `= −22` line waits for the tiles (s05);
  - the green −5 and the rest of adj A wait for the pick (s08);
  - the `{1/22}\mat{2,10,−8;…}` line waits for the s09 MCQ.
- **Other checks.** No Devanagari on screen. No option wraps badly: "160, 190, 250" just fits its tile at 360. Desktop is the same phone column, with nothing cut off.

## Problems

1. **s09 and the end: the A^{−1} working slides under the pinned `adj` figure, and the final 2-mark line disappears (360) or leaves a cut fragment (390).**
   - On 360x640:
     - `sheet3 / 46_after-s09.png`: the final line `= {1/22}\mat{2,10,−8;5,−19,13;−3,7,1}` is being written low on the board, under the figure and three earlier lines.
     - `sheet3 / 47_4-1-end.png`: once the end starts, none of the A^{−1} lines are visible. Only the two corner feet of a matrix bracket stick out under "Rows of cofactors → columns of adj A", then a gap, then "Three…".
     - The student never sees the finished answer of (iii)(a) at rest on a 360 screen.
   - On 390x844, `sheet3 / 36_4-1-end.png`: the bottom row `[3 −7 −1]` of the `−{1/22}` matrix shows on its own just under the green caption. It reads as a stray fourth row of the figure.
   - At both sizes the "Earlier boards · 5" chip sits on top of the figure's "Cofactors" label (360 47, 390 36).
   - **Fix [lesson]:** start s09 in a new section with no figure, e.g. `{"id":"inv","title":"A^{−1} and the sign of |A|","part":"iiia"}`. The adj figure then folds into Earlier boards, and s09 gets the whole board:
     - `adj A = \mat{…}` (move this write from the end of s08 to the top of s09, at 0.1);
     - `∴ A^{−1} = {1/|A|} adj A`;
     - the `−{1/22}` line;
     - the final `{1/22}` line, with its ✓.
   - All four lines fit on 360. The final answer stays in full view until the end card. The fragment and the chip collision also disappear.
   - **[player] note for KNOWN-ISSUES:** when the board glides under a pinned figure, it can leave one row of a multi-row block (a matrix) visible below the figure's caption. The glide should move whole blocks out of sight.

2. **s03: the board stays almost empty for the whole scene, and the voice gives the answer before the ask.**
   - On 360 `sheet1 / 08_1-0-s03.png` to `14_after-s03.png` (and 390 08–11), the board shows only "(i)" and "According to the given information," for all three sentences, about 15 s.
   - Meanwhile the question card has folded into "Earlier boards · 1". The student can't see the bills Sir is reading out, and the ask "Which three numbers make row 1 of A?" sits under a blank board.
   - Sentence 2 says "Gautam ke bill me 5, 3, 1 hain" just before the question asks for row 1 (5, 3, 1). This is the answer in voice before the ask (also for the content reviewer).
   - **Fix [lesson]:**
     - Add a short line at about 0.3, while sentence 1 plays: `write (sm)`: "A holds the numbers that multiply x, y and z." That is exactly what Sir says.
     - Rewrite sentence 2 so it does not recite Gautam's row. For example: "Har bill me pens, bags, boxes teeno hain, aur pens ka number teeno bills me alag hai." The 5, 2, 1 trap still has its reason, and the row is not given away.
     - Keep `5x+3y+z = 160` at `ok:`.

3. **Question card: the "4 marks" part of the tag runs past the card's right edge.**
   - On 390 `sheet0 / 00_0-0-s01.png` to `07`, a clipped "4 M" sticks out to the right of "COMPETENCY-BASED QUESTION · TEACHERS' BANK", outside the card border.
   - On 360 (`sheet0 / 00`–`06`) the marks are clipped off entirely. A 4-mark case shows no marks at all.
   - **Fix [lesson]:** give the `question` board item a shorter label so the tag and the marks fit on one line at 360, e.g. `"label": "Case-based question · teachers' bank"`.
   - **[player]:** `QHEAD` should wrap the marks under the tag instead of overflowing. Add this to KNOWN-ISSUES, since every bank lesson uses the same long label.

4. **Sub-part headings show in capitals: "(I)", "(II)", "(III) (A)".** For example, 360 `sheet2 / 27_3-0-s06.png` and 390 `sheet1 / 21_3-0-s06.png`.
   - The bank and the board text say (i), (ii), (iii) (a).
   - In a matrix lesson, "(A)" reads like the matrix A and "(I)" like the identity matrix I.
   - The cause is the shared `.slab` rule (`text-transform: uppercase`), which also styles section headings.
   - **Fix [player]:** add `.slab.sb span{text-transform:none}` in `pipeline/player/player.css` (a shared change, so for whoever owns the player), or log it in KNOWN-ISSUES. Nothing to change in the lesson.

Screen verdict: FIX

1. [lesson] s09 in its own section without the pinned adj figure, so the A^{−1} working and the final `{1/22}\mat{…}` line stay in full view to the end. This removes the half-hidden matrix row (390 36), the vanished final lines (360 47) and the chip covering "Cofactors". [player] Note the half-row glide in KNOWN-ISSUES.
2. [lesson] s03: write "A holds the numbers that multiply x, y and z." while sentence 1 plays, and drop "Gautam ke bill me 5, 3, 1 hain" from sentence 2 (it is the answer in voice before the ask).
3. [lesson] Shorten the question card's label so "4 marks" fits inside the card at 360 and 390. [player] Make QHEAD wrap.
4. [player] Keep sub-part headings lowercase: (i), (ii), (iii) (a), not "(I)", "(III) (A)".
