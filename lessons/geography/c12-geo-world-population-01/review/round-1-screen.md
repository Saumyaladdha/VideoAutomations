# Screen review, round 1: c12-geo-world-population-01 (Country Z on the curve)

Runs looked at: `test/1280x720` (sheet0, 11 screens), `test/390x844` (sheet0-1, 13 screens), `test/360x640-wrong` (sheet0-1, 21 screens, wrong-first). All three report `finished: true`, no errors, no overflow, no hidden items, no size changes. No earlier review rounds exist (first round).

## What is fine

- **Question card (long case) at 360x640:** the card plus the curve fit; the card glides up when the figure arrives (03_0-0-s01, 04_0-1-s02). Nothing pushed off screen without Sir marking it. The underlines (`stb`, `fam`, `urb`) and the highlighted ask sit between lines without hitting the text below (10_0-2-s03).
- **Figure:** solid blue birth rate and dashed red death rate stay readable at 360 wide. Labels "Birth rate" and "Death rate" sit clear of the lines. P, Q, R, S sit above their dotted columns. Only 35 and 15 are on the axis. No stage names or bands show before the pick: they appear only after the correct pick (`ok:2.5`) and in s04 (17_1-0-s04).
- **Asks:** the MCQ options of s02 are each one line at 360 (05_ask-s02). The wrong-first nudges fit their bubbles (06/07, 13/14). The pick card leaves the whole curve visible above it, so the student can tap S (12_ask-s03). After the wrong P, the P letter greys out (13_after-s03). Neither ask has its answer on the board beforehand: the status "Look for: lines almost meet + low birth rate" restates the clues, not the letter.
- No Devanagari on screen. No jump between consecutive screens in part 1.

## Problems

1. **The mark line "Ans. (D) S" is never seen on any captured screen, and at 360x640 the end card covers the copy.** Scene s04, at 3.5 into the last sentence, "Answer: D, S.", which is about one second long. It is written half a second before the lesson ends, so the end card takes over immediately.
   - 390x844: 11_1-0-s04 has Sir saying "Answer: D, S." over a board that has no answer line yet. The next screen, 12_end, already shows the recap board, and the copy has gone into "Earlier boards · 2".
   - 360x640: in 19_1-0-end, the end card covers the board from "At S, both the birth rate and the death rate are low (near 15) and almost equal." downward. That line is cut in half, and the red R line and the green Ans line are both under the card. 20_end then replaces the copy with the recap.
   - **Fix:** write the Ans line at 3.0, as Sir starts the sentence. Lengthen that sentence so the line stays on screen for about 2 s before the end, for example "To answer hai option D, position S." Make sure the board has scrolled so that "Ans. (D) S" sits above the top edge of the end card at 360x640.
2. **s04 is crowded at 360x640: the copy slides under the pinned figure.** In 19_1-0-end, the first copy line "Country Z is in the last stage, where both fertility and mortality have declined" has gone under the figure. Only the orphan word "considerably" shows below it. Under the figure there is room for about 8 handwritten lines, and the copy needs about 11: 3 + 2 + 2 ("At S ...") + 3 (red R line) + 1 (Ans).
   - **Fix:** take the s04 write "At S, both the birth rate and the death rate are low (near 15) and almost equal." off the board. It is not in the teachers' model answer. Sir still says it, and the green ring at S already shows it. This leaves the model-answer line, its indent, the red trap line and the Ans line, which fit under the figure at 360.
   - If you keep it, shorten it to "At S, both rates are near 15 and almost equal." This is Sir's line, not the bank's.
3. **The figure grows and hits the "Earlier boards" pill at the end (360x640).** Between 18_1-0-s04 and 19_1-0-end, the s04 curve widens from about 435 px to about 540 px on the 720 px screenshot, which is a visible size jump. At the new size, the "Stage II" label sits under the "Earlier boards · 2" pill.
   - **Fix:** this looks like the player re-fitting the pinned figure when end mode starts, so it is not lesson data. Tag it `[player]`: keep the figure at its s04 size in end mode, or add it to `pipeline/KNOWN-ISSUES.md`.
   - Fixes 1 and 2 at lesson level (less copy, Ans line earlier) reduce how far the board has to re-fit. Check 19_1-0-end again after they land.

## Notes (no fix needed)

- 00 to 02 at every size show only the question card while Sir starts "Solid blue line birth rate hai". The figure comes at 0.1 of that sentence and is there by the next screen. This is just when the screenshots were taken, not an empty board.
- 20_end (360) and 12_end (390) catch the recap pen mid-word ("3. Thr", "3. Three stage"). This is screenshot timing; the recap lines fit above the end card.

Screen verdict: FIX

1. s04: write "Ans. (D) S" at 3.0 and keep it on screen for about 2 s before the end. At 360x640 it must sit above the end card (19_1-0-end shows the card covering the copy from "At S ..." down).
2. s04: take "At S, both the birth rate and the death rate are low (near 15) and almost equal." off the board (keep it in the voice), or shorten it, so the copy fits under the pinned figure at 360x640 without its first line sliding under the figure.
3. `[player]`: in end mode the pinned s04 figure grows (18 to 19 at 360x640) and its "Stage II" label goes under the "Earlier boards · 2" pill. Keep the figure size in end mode, or log it in KNOWN-ISSUES.md.
